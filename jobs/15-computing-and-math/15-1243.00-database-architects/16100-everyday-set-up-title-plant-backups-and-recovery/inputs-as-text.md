# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Schedule\_C\_Data\_Protection.pdf

[Open the file](inputs/Schedule_C_Data_Protection.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Agreement No. MST-2027-014   Schedule C
Page 1
SCHEDULE C
Data Protection and Recovery
to the Plant Access and Order Services Agreement No. MST-2027-014, between White River Title Plant,
LLC ("Provider") and Monon Settlement & Title, Inc. ("Client"), effective January 1, 2027
1. Meaning of terms
1.1   "First Site" is Provider's server room in Indianapolis, and "Second Site" is Provider's cage in Fort
Wayne. "Production Server" is WRP-SQL1, "Recovery Server" is WRP-SQLDR1 and "Vault" is the
file server FW-VAULT1.
1.2   "Month-End Copy" is the full backup described in 5.3.
2. Classes and limits
2.1   Each database on the Production Server belongs to one class:
Class
Databases
Most data that may be lost
Longest time to restore
A
PlantIndex, GeneralIndex, DocImages,
OrderDesk
15 minutes
4 hours, all of Class A
together
B
StarterFiles, ReportServer
26 hours
24 hours
C
PlantStage, ReportServerTempDB
No data backup. Re-created
empty
None
System
master, model, msdb
26 hours
Restored as needed
2.2   The limits in 2.1 assume that the First Site and everything in it is gone. Data counts as protected only
when it has reached the Second Site.
2.3   Time to restore runs from the moment Provider declares a disaster to the moment Client can search and
enter orders on the Recovery Server.
3. How backups are made
3.1   Backups are native SQL Server backups run by SQL Server Agent. Third-party backup software and
community maintenance procedures are not used. The xp_cmdshell option stays off.
3.2   Every backup is compressed and is written with checksums. Every full and differential backup is
verified after it is written.
3.3   Every backup is encrypted with AES-256. The certificate and its private key are kept at the Second
Site, apart from the backup files. No password appears in readable form in any script, job or document.
3.4   Each Class A and Class B database has a full integrity check (DBCC CHECKDB) every week, before
that week's full backup.
3.5   Each file name shows the server, the database, the type of backup, and the date and time.
4. When backups run
4.1   Full and differential backups, integrity checks and verification do not run during service hours: 06:30 to
18:30 Monday to Friday, and 07:30 to 13:00 Saturday. They also do not overlap the nightly county load
or index maintenance.

--- page 2 of 2 ---
Agreement No. MST-2027-014   Schedule C
Page 2
4.2   Transaction log backups run at all hours.
4.3   Transaction log backups are copied to the Vault as soon as they are taken. Full and differential backups
reach the Vault within 6 hours of being completed. Copying may go on during service hours. The
copying of a large file must not hold up the copying of log backups.
5. How long backups are kept
5.1   Each Class A database can be restored to any point in time within the preceding 14 days, from the files
at the First Site alone and equally from the files at the Second Site alone.
5.2   Class B and system databases can be restored as of any day in the preceding 14 days, at either site.
5.3   After the county load on the last calendar day of each month, a full backup is taken of every Class A
and Class B database. It is kept for 13 months at the Second Site and need not be kept at the First.
5.4   Files no longer needed under this section are deleted automatically.
6. Watching the process
6.1   If any backup, verification, copy, integrity check or deletion fails, Provider's on-call operator is told by
e-mail when it fails.
6.2   A backup that never ran must also be noticed. If the newest log backup of a Class A database at the
Vault is more than 15 minutes old, or the newest full or differential backup of a Class A or B database
is more than 26 hours old, the on-call operator is told by e-mail within 10 minutes. The check may be
made on the Production Server from its own records of what was taken and copied.
7. Recovery runbook
7.1   Provider keeps a written runbook covering two events:
(a)  loss of the First Site, with all Class A and then Class B databases brought into service on the
Recovery Server; and
(b)  recovery of one Class A database to a chosen point in time, under a different name, on the
Recovery Server, while the live database stays in use.
7.2   For each event the runbook gives every step in order, with the person who does it, the command in full
with real server, database, file and path names, the expected time, and how to tell that the step worked.
7.3   The runbook is written so that Provider's systems administrator can follow it alone, at night, without its
author.
7.4   The runbook opens with a table showing, for each database, its class, what runs and when, the most
data that could be lost, and the expected time to restore, with the space the backups will use at each site
over the first 12 months against the space there is.
8. Review
8.1   Client's reviewer may read the scripts and the runbook before they are put into use. A change to either
one afterwards is sent to Client within 10 days.
```

## WRP-SQL1\_inventory\_2026-12-08.xlsx

[Open the file](inputs/WRP-SQL1_inventory_2026-12-08.xlsx) · Excel workbook, 13 KB

**Sheet: Servers**

| White River Title Plant - SQL Server inventory, taken Tue 12/8/2026 09:00 (J. Hunter) |   |   |
|---|---|---|
| Setting | WRP-SQL1 (production) | WRP-SQLDR1 (recovery) |
| Location | Server room, Indianapolis office | Cage 14, Summit City Colo, Fort Wayne |
| Windows | Windows Server 2022 Standard | Windows Server 2022 Standard |
| Edition / build | SQL Server 2022 Standard, 16.0.4225.2 (CU22) | SQL Server 2022 Standard, 16.0.4225.2 (CU22) |
| Instance | Default (MSSQLSERVER), port 1433 | Default (MSSQLSERVER), port 1433 |
| Server collation | SQL\_Latin1\_General\_CP1\_CI\_AS | SQL\_Latin1\_General\_CP1\_CI\_AS |
| CPU / RAM | 16 cores / 128 GB | 16 cores / 128 GB |
| max server memory (MB) | 112640 | 112640 |
| xp\_cmdshell | 0 | 0 |
| Agent XPs | 1 | 1 |
| Database Mail XPs | 1 | 1 |
| backup compression default | 1 | 0 |
| backup checksum default | 0 | 0 |
| SQL Server service account | WRP\\svc\_sqlengine | WRP\\svc\_sqlengine |
| SQL Server Agent service account | WRP\\svc\_sqlagent (sysadmin in SQL) | WRP\\svc\_sqlagent (sysadmin in SQL) |
| Service Broker / CDC / replication | Not used | Not used |
| Master key in master | None | None |
| Certificates in master (user) | None | None |
| TDE | Off, all databases | n/a |
| Database Mail profile | WRP Alerts (public, default; tested 12/1) | WRP Alerts (public, default; tested 11/14) |
| Agent mail profile | WRP Alerts, enabled | WRP Alerts, enabled |
| Agent operator | WRP On-Call &lt;oncall@whiteriverplant.com&gt;, enabled | WRP On-Call &lt;oncall@whiteriverplant.com&gt;, enabled |
| User databases at time of inventory | See Databases sheet | None |

**Sheet: Databases**

| User databases on WRP-SQL1 (all ONLINE, READ\_WRITE, MULTI\_USER) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Database | database\_id | Created | Owner | Compat. level | Recovery model | Page verify | Data used (GB) | Data allocated (GB) | Log allocated (GB) | What it is |
| PlantIndex | 5 | 2012-03-18 | sa | 160 | FULL | CHECKSUM | 312.4 | 356 | 60 | Tract and grantor/grantee index, 9 counties, 1974 forward |
| GeneralIndex | 6 | 2012-03-18 | sa | 160 | FULL | CHECKSUM | 96.2 | 112 | 20 | Name index: judgments, liens, probate |
| DocImages | 7 | 2012-04-02 | sa | 160 | BULK\_LOGGED | CHECKSUM | 641 | 688 | 40 | Recorded document images (TIFF in varbinary). Inserts only; nothing is updated |
| OrderDesk | 8 | 2017-08-21 | WRP\\jhunter | 150 | SIMPLE | CHECKSUM | 47.8 | 56 | 16 | Client orders, order status, billing. Entered live all day |
| StarterFiles | 9 | 2014-06-09 | sa | 130 | SIMPLE | TORN\_PAGE\_DETECTION | 58.3 | 64 | 8 | Prior policies and starters |
| ReportServer | 10 | 2022-10-30 | sa | 160 | SIMPLE | CHECKSUM | 1.9 | 4 | 1 | SSRS catalog |
| ReportServerTempDB | 11 | 2022-10-30 | sa | 160 | SIMPLE | CHECKSUM | 0.2 | 1 | 0.5 | SSRS working data |
| PlantStage | 12 | 2019-02-11 | sa | 150 | SIMPLE | CHECKSUM | 88.4 | 140 | 30 | Landing tables for county feeds, truncated each night |

**Sheet: Files**

| Database files on WRP-SQL1 (sys.master\_files) |   |   |   |   |   |
|---|---|---|---|---|---|
| Database | Logical name | Type | Filegroup | Physical name | Allocated (GB) |
| PlantIndex | PlantIndex\_Data | ROWS | PRIMARY | D:\\SQLData\\PlantIndex.mdf | 146 |
| PlantIndex | PlantIndex\_Tract | ROWS | TRACT | D:\\SQLData\\PlantIndex\_Tract01.ndf | 210 |
| PlantIndex | PlantIndex\_log | LOG |   | L:\\SQLLog\\PlantIndex\_log.ldf | 60 |
| GeneralIndex | GeneralIndex\_Data | ROWS | PRIMARY | D:\\SQLData\\GeneralIndex.mdf | 112 |
| GeneralIndex | GeneralIndex\_log | LOG |   | L:\\SQLLog\\GeneralIndex\_log.ldf | 20 |
| DocImages | DocImages\_Data | ROWS | PRIMARY | D:\\SQLData\\DocImages.mdf | 8 |
| DocImages | IMG2012 | ROWS | FG\_IMG2012 | E:\\SQLImages\\DocImages\_2012.ndf | 118 |
| DocImages | IMG2015 | ROWS | FG\_IMG2015 | E:\\SQLImages\\DocImages\_2015.ndf | 132 |
| DocImages | IMG2018 | ROWS | FG\_IMG2018 | E:\\SQLImages\\DocImages\_2018.ndf | 146 |
| DocImages | IMG2021 | ROWS | FG\_IMG2021 | E:\\SQLImages\\DocImages\_2021.ndf | 160 |
| DocImages | IMG2024 | ROWS | FG\_IMG2024 | E:\\SQLImages\\DocImages\_2024.ndf | 124 |
| DocImages | DocImages\_log | LOG |   | L:\\SQLLog\\DocImages\_log.ldf | 40 |
| OrderDesk | OrdDesk\_Dat | ROWS | PRIMARY | D:\\SQLData\\OrderDesk.mdf | 56 |
| OrderDesk | OrdDesk\_log | LOG |   | L:\\SQLLog\\OrderDesk\_1.ldf | 16 |
| StarterFiles | SPF\_Data | ROWS | PRIMARY | D:\\SQLData\\StarterFiles.mdf | 64 |
| StarterFiles | SPF\_Log | LOG |   | L:\\SQLLog\\StarterFiles.ldf | 8 |
| ReportServer | ReportServer | ROWS | PRIMARY | D:\\SQLData\\ReportServer.mdf | 4 |
| ReportServer | ReportServer\_log | LOG |   | L:\\SQLLog\\ReportServer\_log.ldf | 1 |
| ReportServerTempDB | ReportServerTempDB | ROWS | PRIMARY | D:\\SQLData\\ReportServerTempDB.mdf | 1 |
| ReportServerTempDB | ReportServerTempDB\_log | LOG |   | L:\\SQLLog\\ReportServerTempDB\_log.ldf | 0.5 |
| PlantStage | PlantStage | ROWS | PRIMARY | D:\\SQLData\\PlantStage.mdf | 140 |
| PlantStage | PlantStage\_log | LOG |   | L:\\SQLLog\\PlantStage\_log.ldf | 30 |

**Sheet: Volumes**

| Volumes and shares, 12/8/2026 |   |   |   |   |
|---|---|---|---|---|
| Server | Volume / share | Use | Capacity (GB) | Free (GB) |
| WRP-SQL1 | C: | Windows, SQL binaries | 238 | 131 |
| WRP-SQL1 | D: | Data files | 1117 | 375 |
| WRP-SQL1 | E: | Image files | 1117 | 437 |
| WRP-SQL1 | L: | Log files | 279 | 103 |
| WRP-SQL1 | T: | tempdb | 279 | 212 |
| WRP-SQL1 | B: | Backups (own RAID set, same chassis) | 5588 | 1732 |
| WRP-SQLDR1 | C: | Windows, SQL binaries | 238 | 149 |
| WRP-SQLDR1 | R: | Data files, R:\\SQLData | 2235 | 2233 |
| WRP-SQLDR1 | S: | Log files, S:\\SQLLog | 447 | 446 |
| FW-VAULT1 | \\\\FW-VAULT1\\sqlvault | File server in the Fort Wayne cage, same rack and switch as WRP-SQLDR1. Backup copies | 18432 | 17657 |
| FW-VAULT1 | \\\\FW-VAULT1\\sqlkeys\$ | Same file server, separate volume. Key files only; restricted | 20 | 20 |

**Sheet: Agent jobs**

| SQL Server Agent jobs on WRP-SQL1. Run times h:mm, last 90 days |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job | Enabled | Schedule | Average run | Longest run | What it does | Copy on WRP-SQLDR1 |
| WRP Nightly Full Backup | Yes | Daily 23:00 | 1:11 | 1:14 | Full backup of everything to B:\\SQLBackup | n/a |
| WRP Hourly Log Backup | Yes | Every hour on the hour | 0:01 | 0:02 | PlantIndex, GeneralIndex, DocImages | n/a |
| WRP Backup Cleanup | Yes | Daily 22:00 | 0:01 | 0:01 | Deletes files on B: older than 5 days | n/a |
| WRP CheckDB | Yes | First Sunday of month 05:00 | 2:04 | 2:11 | DBCC CHECKDB, all user databases | n/a |
| WRP County Load | Yes | Mon-Fri 19:00 | 2:15 | 3:05 | Posts the day's recordings and images from the nine counties | Yes, disabled |
| WRP Index Maintenance | Yes | Sunday 01:00 | 2:33 | 2:48 | Rebuild / reorganize, PlantIndex, GeneralIndex, OrderDesk, DocImages (DocImages\_Data only) | Yes, disabled |
| WRP Order Export | Yes | Mon-Sat 05:15 | 0:06 | 0:09 | Order status file for Monon and two other clients | Yes, disabled |
| WRP Starter Purge | Yes | 1st of month 04:30 | 0:12 | 0:15 | Drops starters past the retention date | Yes, disabled |
| syspolicy\_purge\_history | Yes | Daily 02:00 | 0:00 | 0:00 | System | System |
| zz\_old tape copy | No | none |   |   | Left from the LTO drive, not run since 2021 | No |

**Sheet: Logins**

| Logins on WRP-SQL1 (last matched against WRP-SQLDR1 on 11/14/2026) |   |   |   |   |
|---|---|---|---|---|
| Login | Type | Databases | Roles | On WRP-SQLDR1 |
| WRP\\grp\_plant\_search | Windows group | PlantIndex, GeneralIndex, DocImages, StarterFiles | db\_datareader | Yes |
| WRP\\grp\_posting | Windows group | PlantIndex, GeneralIndex, DocImages, PlantStage | db\_datareader, db\_datawriter | Yes |
| WRP\\svc\_countyload | Windows account | PlantIndex, GeneralIndex, DocImages, PlantStage | db\_owner | Yes |
| WRP\\svc\_orderdesk | Windows account | OrderDesk, PlantIndex, DocImages | app\_orderdesk | Yes |
| monon\_search | SQL login | PlantIndex, GeneralIndex, DocImages, StarterFiles | client\_search | Yes, same SID |
| monon\_orders | SQL login | OrderDesk | client\_orders | Yes, same SID |
| WRP\\svc\_ssrs | Windows account | ReportServer, ReportServerTempDB | RSExecRole | Yes |
| WRP\\jhunter | Windows account | (server) | sysadmin | Yes |
| WRP\\sfreeman | Windows account | (server) | sysadmin | Yes |
| WRP\\ahunt | Windows account | (server) | sysadmin | Yes |

## backup\_history\_WRP-SQL1.csv

[Open the file](inputs/backup_history_WRP-SQL1.csv) · CSV table, 408 KB

| database\_name | type | backup\_start\_date | backup\_finish\_date | duration\_sec | backup\_size\_bytes | compressed\_backup\_size\_bytes | recovery\_model | is\_copy\_only | has\_backup\_checksums | physical\_device\_name |
|---|---|---|---|---|---|---|---|---|---|---|
| DocImages | L | 2026-11-02 01:00:01 | 2026-11-02 01:00:01 | 0 | 973824 | 245898 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0100.trn |
| GeneralIndex | L | 2026-11-02 01:00:01 | 2026-11-02 01:00:01 | 0 | 5099520 | 1123995 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0100.trn |
| PlantIndex | L | 2026-11-02 01:00:01 | 2026-11-02 01:00:01 | 0 | 4417536 | 987662 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0100.trn |
| DocImages | L | 2026-11-02 02:00:01 | 2026-11-02 02:00:01 | 0 | 1789952 | 442530 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0200.trn |
| GeneralIndex | L | 2026-11-02 02:00:01 | 2026-11-02 02:00:01 | 0 | 2373632 | 503089 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0200.trn |
| PlantIndex | L | 2026-11-02 02:00:01 | 2026-11-02 02:00:01 | 0 | 9565184 | 2125480 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0200.trn |
| DocImages | L | 2026-11-02 03:00:01 | 2026-11-02 03:00:01 | 0 | 2003968 | 510259 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0300.trn |
| GeneralIndex | L | 2026-11-02 03:00:01 | 2026-11-02 03:00:01 | 0 | 4339712 | 965661 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0300.trn |
| PlantIndex | L | 2026-11-02 03:00:01 | 2026-11-02 03:00:01 | 0 | 7277568 | 1552680 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0300.trn |
| DocImages | L | 2026-11-02 04:00:01 | 2026-11-02 04:00:01 | 0 | 2030592 | 511801 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0400.trn |
| GeneralIndex | L | 2026-11-02 04:00:01 | 2026-11-02 04:00:01 | 0 | 3978240 | 832596 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0400.trn |
| PlantIndex | L | 2026-11-02 04:00:01 | 2026-11-02 04:00:01 | 0 | 7660544 | 1672067 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0400.trn |
| DocImages | L | 2026-11-02 05:00:01 | 2026-11-02 05:00:01 | 0 | 1599488 | 401186 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0500.trn |
| GeneralIndex | L | 2026-11-02 05:00:01 | 2026-11-02 05:00:01 | 0 | 5192704 | 1144492 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0500.trn |
| PlantIndex | L | 2026-11-02 05:00:01 | 2026-11-02 05:00:01 | 0 | 6726656 | 1431346 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0500.trn |
| DocImages | L | 2026-11-02 06:00:01 | 2026-11-02 06:00:01 | 0 | 1817600 | 478021 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0600.trn |
| GeneralIndex | L | 2026-11-02 06:00:01 | 2026-11-02 06:00:01 | 0 | 2275328 | 512210 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0600.trn |
| PlantIndex | L | 2026-11-02 06:00:01 | 2026-11-02 06:00:01 | 0 | 7018496 | 1482399 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0600.trn |
| DocImages | L | 2026-11-02 07:00:01 | 2026-11-02 07:00:01 | 0 | 1414144 | 371835 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0700.trn |
| GeneralIndex | L | 2026-11-02 07:00:01 | 2026-11-02 07:00:01 | 0 | 3924992 | 855876 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0700.trn |
| PlantIndex | L | 2026-11-02 07:00:01 | 2026-11-02 07:00:01 | 0 | 8303616 | 1818851 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0700.trn |
| DocImages | L | 2026-11-02 08:00:01 | 2026-11-02 08:00:01 | 0 | 6224896 | 1581104 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0800.trn |
| GeneralIndex | L | 2026-11-02 08:00:01 | 2026-11-02 08:00:01 | 0 | 21091328 | 4570444 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0800.trn |
| PlantIndex | L | 2026-11-02 08:00:01 | 2026-11-02 08:00:01 | 0 | 77092864 | 16683140 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0800.trn |
| DocImages | L | 2026-11-02 09:00:01 | 2026-11-02 09:00:01 | 0 | 4922368 | 1253539 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_0900.trn |
| GeneralIndex | L | 2026-11-02 09:00:01 | 2026-11-02 09:00:01 | 0 | 30811136 | 6536687 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_0900.trn |
| PlantIndex | L | 2026-11-02 09:00:01 | 2026-11-02 09:00:01 | 0 | 143258624 | 31960164 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_0900.trn |
| DocImages | L | 2026-11-02 10:00:01 | 2026-11-02 10:00:01 | 0 | 5490688 | 1402124 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1000.trn |
| GeneralIndex | L | 2026-11-02 10:00:01 | 2026-11-02 10:00:01 | 0 | 25532416 | 5607591 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1000.trn |
| PlantIndex | L | 2026-11-02 10:00:01 | 2026-11-02 10:00:01 | 0 | 120942592 | 26722928 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1000.trn |
| DocImages | L | 2026-11-02 11:00:01 | 2026-11-02 11:00:01 | 0 | 8582144 | 2116928 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1100.trn |
| GeneralIndex | L | 2026-11-02 11:00:01 | 2026-11-02 11:00:01 | 0 | 32207872 | 7143395 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1100.trn |
| PlantIndex | L | 2026-11-02 11:00:01 | 2026-11-02 11:00:01 | 0 | 147813376 | 31441348 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1100.trn |
| DocImages | L | 2026-11-02 12:00:01 | 2026-11-02 12:00:01 | 0 | 7251968 | 1901058 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1200.trn |
| GeneralIndex | L | 2026-11-02 12:00:01 | 2026-11-02 12:00:01 | 0 | 41738240 | 8742208 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1200.trn |
| PlantIndex | L | 2026-11-02 12:00:01 | 2026-11-02 12:00:01 | 0 | 96805888 | 21556677 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1200.trn |
| DocImages | L | 2026-11-02 13:00:01 | 2026-11-02 13:00:01 | 0 | 6521856 | 1647162 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1300.trn |
| GeneralIndex | L | 2026-11-02 13:00:01 | 2026-11-02 13:00:01 | 0 | 34066432 | 7686528 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1300.trn |
| PlantIndex | L | 2026-11-02 13:00:01 | 2026-11-02 13:00:02 | 1 | 159431680 | 36072509 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1300.trn |
| DocImages | L | 2026-11-02 14:00:01 | 2026-11-02 14:00:01 | 0 | 4771840 | 1192649 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1400.trn |
| GeneralIndex | L | 2026-11-02 14:00:01 | 2026-11-02 14:00:01 | 0 | 38176768 | 8140926 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1400.trn |
| PlantIndex | L | 2026-11-02 14:00:01 | 2026-11-02 14:00:01 | 0 | 60519424 | 12659190 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1400.trn |
| DocImages | L | 2026-11-02 15:00:01 | 2026-11-02 15:00:01 | 0 | 4839424 | 1290559 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1500.trn |
| GeneralIndex | L | 2026-11-02 15:00:01 | 2026-11-02 15:00:01 | 0 | 24566784 | 5264157 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1500.trn |
| PlantIndex | L | 2026-11-02 15:00:01 | 2026-11-02 15:00:01 | 0 | 72935424 | 16073236 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1500.trn |
| DocImages | L | 2026-11-02 16:00:01 | 2026-11-02 16:00:01 | 0 | 6850560 | 1695598 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1600.trn |
| GeneralIndex | L | 2026-11-02 16:00:01 | 2026-11-02 16:00:01 | 0 | 29748224 | 6281973 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1600.trn |
| PlantIndex | L | 2026-11-02 16:00:01 | 2026-11-02 16:00:01 | 0 | 148971520 | 33117896 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1600.trn |
| DocImages | L | 2026-11-02 17:00:01 | 2026-11-02 17:00:01 | 0 | 5080064 | 1325898 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1700.trn |
| GeneralIndex | L | 2026-11-02 17:00:01 | 2026-11-02 17:00:01 | 0 | 32043008 | 6809668 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1700.trn |
| PlantIndex | L | 2026-11-02 17:00:01 | 2026-11-02 17:00:02 | 1 | 171262976 | 37283725 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1700.trn |
| DocImages | L | 2026-11-02 18:00:01 | 2026-11-02 18:00:01 | 0 | 5982208 | 1583772 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1800.trn |
| GeneralIndex | L | 2026-11-02 18:00:01 | 2026-11-02 18:00:01 | 0 | 31964160 | 6738499 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1800.trn |
| PlantIndex | L | 2026-11-02 18:00:01 | 2026-11-02 18:00:01 | 0 | 104204288 | 23232579 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1800.trn |
| DocImages | L | 2026-11-02 19:00:01 | 2026-11-02 19:00:01 | 0 | 1470464 | 387179 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_1900.trn |
| GeneralIndex | L | 2026-11-02 19:00:01 | 2026-11-02 19:00:01 | 0 | 4723712 | 1025218 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_1900.trn |
| PlantIndex | L | 2026-11-02 19:00:01 | 2026-11-02 19:00:01 | 0 | 31733760 | 6711281 | FULL | 0 | 0 | B:\\SQLBackup\\PlantIndex\\PlantIndex\_LOG\_20261102\_1900.trn |
| DocImages | L | 2026-11-02 20:00:01 | 2026-11-02 20:00:02 | 1 | 217740288 | 199251967 | BULK\_LOGGED | 0 | 0 | B:\\SQLBackup\\DocImages\\DocImages\_LOG\_20261102\_2000.trn |
| GeneralIndex | L | 2026-11-02 20:00:02 | 2026-11-02 20:00:05 | 3 | 959198208 | 215231704 | FULL | 0 | 0 | B:\\SQLBackup\\GeneralIndex\\GeneralIndex\_LOG\_20261102\_2000.trn |

… (2,881 more rows in the original file)

## changed\_extents\_daily.csv

[Open the file](inputs/changed_extents_daily.csv) · CSV table, 11 KB

| sampled\_at | database\_name | allocated\_pages | modified\_extent\_pages | modified\_GB |
|---|---|---|---|---|
| 2026-11-02 22:55 | PlantIndex | 40619033 | 1035040 | 7.90 |
| 2026-11-02 22:55 | GeneralIndex | 12516483 | 282408 | 2.15 |
| 2026-11-02 22:55 | DocImages | 82946549 | 71248 | 0.54 |
| 2026-11-02 22:55 | OrderDesk | 6153895 | 177024 | 1.35 |
| 2026-11-02 22:55 | StarterFiles | 7610539 | 42192 | 0.32 |
| 2026-11-02 22:55 | ReportServer | 242874 | 11616 | 0.09 |
| 2026-11-03 22:55 | PlantIndex | 40635585 | 993032 | 7.58 |
| 2026-11-03 22:55 | GeneralIndex | 12520943 | 227096 | 1.73 |
| 2026-11-03 22:55 | DocImages | 82991567 | 84048 | 0.64 |
| 2026-11-03 22:55 | OrderDesk | 6158352 | 167664 | 1.28 |
| 2026-11-03 22:55 | StarterFiles | 7611815 | 26352 | 0.20 |
| 2026-11-03 22:55 | ReportServer | 243094 | 10144 | 0.08 |
| 2026-11-04 22:55 | PlantIndex | 40650417 | 1047480 | 7.99 |
| 2026-11-04 22:55 | GeneralIndex | 12525442 | 221136 | 1.69 |
| 2026-11-04 22:55 | DocImages | 83043549 | 87832 | 0.67 |
| 2026-11-04 22:55 | OrderDesk | 6163675 | 192416 | 1.47 |
| 2026-11-04 22:55 | StarterFiles | 7613361 | 63368 | 0.48 |
| 2026-11-04 22:55 | ReportServer | 243398 | 8816 | 0.07 |
| 2026-11-05 22:55 | PlantIndex | 40666685 | 1056984 | 8.06 |
| 2026-11-05 22:55 | GeneralIndex | 12529301 | 263472 | 2.01 |
| 2026-11-05 22:55 | DocImages | 83093370 | 66792 | 0.51 |
| 2026-11-05 22:55 | OrderDesk | 6168907 | 204032 | 1.56 |
| 2026-11-05 22:55 | StarterFiles | 7614433 | 50160 | 0.38 |
| 2026-11-05 22:55 | ReportServer | 243684 | 9288 | 0.07 |
| 2026-11-06 22:55 | PlantIndex | 40679617 | 1076440 | 8.21 |
| 2026-11-06 22:55 | GeneralIndex | 12532606 | 205544 | 1.57 |
| 2026-11-06 22:55 | DocImages | 83142292 | 82136 | 0.63 |
| 2026-11-06 22:55 | OrderDesk | 6173332 | 203472 | 1.55 |
| 2026-11-06 22:55 | StarterFiles | 7615952 | 38288 | 0.29 |
| 2026-11-06 22:55 | ReportServer | 243915 | 8624 | 0.07 |
| 2026-11-07 22:55 | PlantIndex | 40680398 | 141648 | 1.08 |
| 2026-11-07 22:55 | GeneralIndex | 12532822 | 24960 | 0.19 |
| 2026-11-07 22:55 | DocImages | 83144504 | 10216 | 0.08 |
| 2026-11-07 22:55 | OrderDesk | 6173536 | 21472 | 0.16 |
| 2026-11-07 22:55 | StarterFiles | 7616028 | 3488 | 0.03 |
| 2026-11-07 22:55 | ReportServer | 243931 | 1096 | 0.01 |
| 2026-11-08 22:55 | PlantIndex | 40681128 | 12695640 | 96.86 |
| 2026-11-08 22:55 | GeneralIndex | 12533011 | 3583072 | 27.34 |
| 2026-11-08 22:55 | DocImages | 83146346 | 182504 | 1.39 |
| 2026-11-08 22:55 | OrderDesk | 6173758 | 1340240 | 10.23 |
| 2026-11-08 22:55 | StarterFiles | 7616087 | 110368 | 0.84 |
| 2026-11-08 22:55 | ReportServer | 243943 | 20656 | 0.16 |
| 2026-11-09 22:55 | PlantIndex | 40693393 | 934744 | 7.13 |
| 2026-11-09 22:55 | GeneralIndex | 12536897 | 277112 | 2.11 |
| 2026-11-09 22:55 | DocImages | 83184170 | 79304 | 0.61 |
| 2026-11-09 22:55 | OrderDesk | 6177735 | 159208 | 1.21 |
| 2026-11-09 22:55 | StarterFiles | 7617286 | 37152 | 0.28 |
| 2026-11-09 22:55 | ReportServer | 244229 | 11000 | 0.08 |
| 2026-11-10 22:55 | PlantIndex | 40706895 | 1164152 | 8.88 |
| 2026-11-10 22:55 | GeneralIndex | 12540356 | 295808 | 2.26 |
| 2026-11-10 22:55 | DocImages | 83229740 | 65960 | 0.50 |
| 2026-11-10 22:55 | OrderDesk | 6182037 | 234552 | 1.79 |
| 2026-11-10 22:55 | StarterFiles | 7618430 | 56344 | 0.43 |
| 2026-11-10 22:55 | ReportServer | 244483 | 6864 | 0.05 |
| 2026-11-11 22:55 | PlantIndex | 40707489 | 124320 | 0.95 |
| 2026-11-11 22:55 | GeneralIndex | 12540531 | 30512 | 0.23 |
| 2026-11-11 22:55 | DocImages | 83232452 | 5056 | 0.04 |
| 2026-11-11 22:55 | OrderDesk | 6182239 | 26576 | 0.20 |
| 2026-11-11 22:55 | StarterFiles | 7618504 | 5544 | 0.04 |

… (157 more rows in the original file)

## current\_backup\_jobs.sql

[Open the file](inputs/current_backup_jobs.sql) · SQL code, 7 KB

```
/*  WRP-SQL1  -  backup jobs as they stand 12/8/2026
    Scripted from SSMS (Script Job as > CREATE To).  J. Hunter
    Written 2017 by the previous administrator, log job added 2022.  */
USE [msdb]
GO

/****** Object:  Job [WRP Nightly Full Backup]    Script Date: 12/8/2026 9:22:41 AM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0
DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'WRP Nightly Full Backup',
        @enabled=1, @notify_level_eventlog=2, @notify_level_email=0,
        @description=N'Full backup of everything to B:. Nightly.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Backup all',
        @step_id=1, @cmdexec_success_code=0, @on_success_action=1, @on_fail_action=2,
        @retry_attempts=0, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname, @f nvarchar(400), @s varchar(20)
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases
  WHERE name NOT IN (''tempdb'',''PlantStage'',''ReportServerTempDB'') AND state = 0
  ORDER BY CASE WHEN database_id <= 4 THEN 0 WHEN name = ''DocImages'' THEN 2 ELSE 1 END, name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  SET @s = CONVERT(char(8),GETDATE(),112) + ''_'' + REPLACE(CONVERT(char(5),GETDATE(),108),'':'','''')
  SET @f = N''B:\SQLBackup\'' + @d + N''\'' + @d + N''_FULL_'' + @s + N''.bak''
  BACKUP DATABASE @d TO DISK = @f WITH INIT, COMPRESSION, STATS = 10
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Nightly 2300',
        @enabled=1, @freq_type=4, @freq_interval=1, @freq_subday_type=1,
        @active_start_date=20170904, @active_start_time=230000
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO

/****** Object:  Job [WRP Hourly Log Backup]    Script Date: 12/8/2026 9:23:05 AM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0
DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'WRP Hourly Log Backup',
        @enabled=1, @notify_level_eventlog=2, @notify_level_email=0,
        @description=N'Hourly log backup.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Log backup',
        @step_id=1, @cmdexec_success_code=0, @on_success_action=1, @on_fail_action=2,
        @retry_attempts=0, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname, @f nvarchar(400), @s varchar(20)
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases
  WHERE database_id > 4 AND recovery_model_desc <> ''SIMPLE'' AND state = 0 ORDER BY name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  SET @s = CONVERT(char(8),GETDATE(),112) + ''_'' + REPLACE(CONVERT(char(5),GETDATE(),108),'':'','''')
  SET @f = N''B:\SQLBackup\'' + @d + N''\'' + @d + N''_LOG_'' + @s + N''.trn''
  BACKUP LOG @d TO DISK = @f WITH INIT, COMPRESSION
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Hourly',
        @enabled=1, @freq_type=4, @freq_interval=1, @freq_subday_type=8, @freq_subday_interval=1,
        @active_start_date=20220314, @active_start_time=0, @active_end_time=235959
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO

/****** Object:  Job [WRP Backup Cleanup]    Script Date: 12/8/2026 9:23:30 AM ******/
DECLARE @jobId BINARY(16)
EXEC msdb.dbo.sp_add_job @job_name=N'WRP Backup Cleanup', @enabled=1, @notify_level_eventlog=2,
        @notify_level_email=0, @description=N'Delete .bak and .trn older than 5 days.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
EXEC msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Delete old files', @step_id=1,
        @on_success_action=1, @on_fail_action=2, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @cut datetime = DATEADD(day,-5,GETDATE())
EXEC master.dbo.xp_delete_file 0, N''B:\SQLBackup'', N''bak'', @cut, 1
EXEC master.dbo.xp_delete_file 0, N''B:\SQLBackup'', N''trn'', @cut, 1'
EXEC msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Nightly 2200', @enabled=1,
        @freq_type=4, @freq_interval=1, @freq_subday_type=1,
        @active_start_date=20170904, @active_start_time=220000
EXEC msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
GO

/****** Object:  Job [WRP CheckDB]    Script Date: 12/8/2026 9:23:52 AM ******/
DECLARE @jobId BINARY(16)
EXEC msdb.dbo.sp_add_job @job_name=N'WRP CheckDB', @enabled=1, @notify_level_eventlog=2,
        @notify_level_email=0, @description=N'Integrity check, first Sunday.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
EXEC msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'CheckDB all', @step_id=1,
        @on_success_action=1, @on_fail_action=2, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases WHERE database_id > 4 AND state = 0 ORDER BY name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  DBCC CHECKDB (@d) WITH NO_INFOMSGS, ALL_ERRORMSGS
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
EXEC msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'First Sunday 0500', @enabled=1,
        @freq_type=32, @freq_interval=1, @freq_relative_interval=1, @freq_recurrence_factor=1,
        @active_start_date=20170904, @active_start_time=50000
EXEC msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
GO
```

## log\_generated\_hourly.csv

[Open the file](inputs/log_generated_hourly.csv) · CSV table, 18 KB

| hour\_start | PlantIndex\_MB | GeneralIndex\_MB | DocImages\_MB | OrderDesk\_MB |
|---|---|---|---|---|
| 2026-11-16 00:00 | 11.0 | 2.4 | 1.6 | 3.0 |
| 2026-11-16 01:00 | 7.4 | 2.8 | 1.4 | 3.7 |
| 2026-11-16 02:00 | 6.4 | 4.7 | 1.5 | 5.0 |
| 2026-11-16 03:00 | 10.0 | 4.2 | 1.6 | 2.8 |
| 2026-11-16 04:00 | 6.3 | 3.6 | 1.1 | 2.8 |
| 2026-11-16 05:00 | 7.8 | 2.5 | 1.4 | 2.5 |
| 2026-11-16 06:00 | 8.0 | 3.0 | 1.0 | 4.5 |
| 2026-11-16 07:00 | 58.5 | 31.3 | 7.9 | 150.3 |
| 2026-11-16 08:00 | 134.9 | 34.8 | 5.4 | 206.3 |
| 2026-11-16 09:00 | 117.8 | 27.9 | 5.5 | 155.5 |
| 2026-11-16 10:00 | 72.1 | 25.3 | 4.7 | 190.2 |
| 2026-11-16 11:00 | 116.7 | 25.5 | 7.0 | 182.9 |
| 2026-11-16 12:00 | 59.4 | 28.1 | 4.4 | 64.0 |
| 2026-11-16 13:00 | 61.5 | 23.0 | 7.5 | 178.1 |
| 2026-11-16 14:00 | 146.0 | 27.2 | 8.2 | 128.3 |
| 2026-11-16 15:00 | 83.2 | 24.1 | 6.5 | 142.1 |
| 2026-11-16 16:00 | 127.1 | 39.5 | 5.6 | 197.2 |
| 2026-11-16 17:00 | 153.7 | 34.9 | 4.4 | 205.8 |
| 2026-11-16 18:00 | 20.6 | 3.7 | 1.6 | 38.0 |
| 2026-11-16 19:00 | 3232.1 | 815.5 | 37.8 | 4.6 |
| 2026-11-16 20:00 | 3832.0 | 966.8 | 44.8 | 5.1 |
| 2026-11-16 21:00 | 860.0 | 217.0 | 10.1 | 2.6 |
| 2026-11-16 22:00 | 10.6 | 2.1 | 0.6 | 3.5 |
| 2026-11-16 23:00 | 9.8 | 4.6 | 1.0 | 4.9 |
| 2026-11-17 00:00 | 9.5 | 2.6 | 1.5 | 3.6 |
| 2026-11-17 01:00 | 10.5 | 4.7 | 1.1 | 4.8 |
| 2026-11-17 02:00 | 7.7 | 4.2 | 1.8 | 5.8 |
| 2026-11-17 03:00 | 4.7 | 4.9 | 1.1 | 5.1 |
| 2026-11-17 04:00 | 8.7 | 3.1 | 1.9 | 4.3 |
| 2026-11-17 05:00 | 10.8 | 2.2 | 1.2 | 4.1 |
| 2026-11-17 06:00 | 6.9 | 2.2 | 1.6 | 3.1 |
| 2026-11-17 07:00 | 81.6 | 36.8 | 5.1 | 178.9 |
| 2026-11-17 08:00 | 68.6 | 25.6 | 5.9 | 208.5 |
| 2026-11-17 09:00 | 76.9 | 28.1 | 8.8 | 92.0 |
| 2026-11-17 10:00 | 61.9 | 33.1 | 8.8 | 187.8 |
| 2026-11-17 11:00 | 84.1 | 39.6 | 5.7 | 144.1 |
| 2026-11-17 12:00 | 82.7 | 24.6 | 5.4 | 56.7 |
| 2026-11-17 13:00 | 82.0 | 30.3 | 5.4 | 147.6 |
| 2026-11-17 14:00 | 95.4 | 32.5 | 6.9 | 221.4 |
| 2026-11-17 15:00 | 145.7 | 36.3 | 6.2 | 210.7 |
| 2026-11-17 16:00 | 72.8 | 35.5 | 4.0 | 156.5 |
| 2026-11-17 17:00 | 83.9 | 17.9 | 5.2 | 97.5 |
| 2026-11-17 18:00 | 23.3 | 2.7 | 0.8 | 52.8 |
| 2026-11-17 19:00 | 3018.8 | 761.7 | 35.3 | 3.7 |
| 2026-11-17 20:00 | 3996.1 | 1008.2 | 46.7 | 5.3 |
| 2026-11-17 21:00 | 1060.6 | 267.6 | 12.4 | 5.5 |
| 2026-11-17 22:00 | 9.3 | 3.8 | 0.9 | 5.9 |
| 2026-11-17 23:00 | 10.1 | 3.6 | 1.0 | 2.1 |
| 2026-11-18 00:00 | 8.4 | 2.4 | 0.9 | 3.8 |
| 2026-11-18 01:00 | 5.3 | 3.7 | 0.9 | 2.3 |
| 2026-11-18 02:00 | 9.4 | 4.6 | 1.5 | 5.5 |
| 2026-11-18 03:00 | 10.7 | 4.5 | 1.3 | 5.8 |
| 2026-11-18 04:00 | 5.5 | 2.6 | 1.0 | 5.8 |
| 2026-11-18 05:00 | 7.7 | 3.2 | 1.2 | 5.1 |
| 2026-11-18 06:00 | 7.8 | 3.6 | 1.4 | 2.0 |
| 2026-11-18 07:00 | 152.6 | 25.8 | 4.5 | 95.9 |
| 2026-11-18 08:00 | 56.2 | 28.4 | 8.3 | 190.5 |
| 2026-11-18 09:00 | 158.3 | 25.1 | 5.6 | 201.6 |
| 2026-11-18 10:00 | 82.3 | 28.3 | 6.6 | 208.7 |

… (445 more rows in the original file)

## restore\_test\_2026-11-14.txt

[Open the file](inputs/restore_test_2026-11-14.txt) · text, 12 KB

```
RESTORE TEST - WRP-SQLDR1 (Fort Wayne)                 Saturday, November 14, 2026
Run by: S. Freeman        Witness: J. Hunter
Source: nightly fulls of Thu 11/12 and the 24 hourly log backups after them,
        read from \\FW-VAULT1\sqlvault\test1114\ (copied over by hand Friday night / Saturday morning)
Restored one database at a time. Messages pasted from SSMS.
--------------------------------------------------------------------------------------

[09:12:00] RESTORE DATABASE GeneralIndex  (FULL 11/12 23:00, NORECOVERY)
Processed 12544594 pages for database 'GeneralIndex', file 'GeneralIndex_Data' on file 1.
Processed 3 pages for database 'GeneralIndex', file 'GeneralIndex_log' on file 1.
RESTORE DATABASE successfully processed 12544597 pages in 461.566 seconds (212.331 MB/sec).

[09:20:06] RESTORE LOG GeneralIndex  x 24  (11/13 00:00 through 11/13 23:00)
  GeneralIndex_LOG_20261113_0000.trn  RESTORE LOG successfully processed 352 pages in 0.048 seconds (56.740 MB/sec).
  GeneralIndex_LOG_20261113_0100.trn  RESTORE LOG successfully processed 318 pages in 0.045 seconds (54.694 MB/sec).
  GeneralIndex_LOG_20261113_0200.trn  RESTORE LOG successfully processed 542 pages in 0.063 seconds (67.099 MB/sec).
  GeneralIndex_LOG_20261113_0300.trn  RESTORE LOG successfully processed 518 pages in 0.064 seconds (63.496 MB/sec).
  GeneralIndex_LOG_20261113_0400.trn  RESTORE LOG successfully processed 396 pages in 0.053 seconds (57.845 MB/sec).
  GeneralIndex_LOG_20261113_0500.trn  RESTORE LOG successfully processed 410 pages in 0.052 seconds (61.393 MB/sec).
  GeneralIndex_LOG_20261113_0600.trn  RESTORE LOG successfully processed 628 pages in 0.070 seconds (70.136 MB/sec).
  GeneralIndex_LOG_20261113_0700.trn  RESTORE LOG successfully processed 464 pages in 0.057 seconds (64.108 MB/sec).
  GeneralIndex_LOG_20261113_0800.trn  RESTORE LOG successfully processed 2496 pages in 0.231 seconds (84.239 MB/sec).
  GeneralIndex_LOG_20261113_0900.trn  RESTORE LOG successfully processed 3577 pages in 0.300 seconds (93.200 MB/sec).
  GeneralIndex_LOG_20261113_1000.trn  RESTORE LOG successfully processed 4358 pages in 0.387 seconds (87.986 MB/sec).
  GeneralIndex_LOG_20261113_1100.trn  RESTORE LOG successfully processed 2998 pages in 0.265 seconds (88.382 MB/sec).
  GeneralIndex_LOG_20261113_1200.trn  RESTORE LOG successfully processed 3970 pages in 0.345 seconds (89.949 MB/sec).
  GeneralIndex_LOG_20261113_1300.trn  RESTORE LOG successfully processed 3950 pages in 0.353 seconds (87.385 MB/sec).
  GeneralIndex_LOG_20261113_1400.trn  RESTORE LOG successfully processed 4895 pages in 0.400 seconds (95.594 MB/sec).
  GeneralIndex_LOG_20261113_1500.trn  RESTORE LOG successfully processed 4410 pages in 0.388 seconds (88.865 MB/sec).
  GeneralIndex_LOG_20261113_1600.trn  RESTORE LOG successfully processed 4651 pages in 0.384 seconds (94.647 MB/sec).
  GeneralIndex_LOG_20261113_1700.trn  RESTORE LOG successfully processed 5032 pages in 0.437 seconds (90.036 MB/sec).
  GeneralIndex_LOG_20261113_1800.trn  RESTORE LOG successfully processed 5040 pages in 0.412 seconds (95.496 MB/sec).
  GeneralIndex_LOG_20261113_1900.trn  RESTORE LOG successfully processed 578 pages in 0.067 seconds (67.060 MB/sec).
  GeneralIndex_LOG_20261113_2000.trn  RESTORE LOG successfully processed 99069 pages in 8.141 seconds (95.069 MB/sec).
  GeneralIndex_LOG_20261113_2100.trn  RESTORE LOG successfully processed 103983 pages in 8.567 seconds (94.829 MB/sec).
  GeneralIndex_LOG_20261113_2200.trn  RESTORE LOG successfully processed 29123 pages in 2.392 seconds (95.126 MB/sec).
  GeneralIndex_LOG_20261113_2300.trn  RESTORE LOG successfully processed 287 pages in 0.043 seconds (51.620 MB/sec).
  GeneralIndex logs, clock time start to finish: 0:00:47

[09:21:34] RESTORE DATABASE OrderDesk  (FULL 11/12 23:00, NORECOVERY)
Processed 6187665 pages for database 'OrderDesk', file 'OrdDesk_Dat' on file 1.
Processed 3 pages for database 'OrderDesk', file 'OrdDesk_log' on file 1.
RESTORE DATABASE successfully processed 6187668 pages in 232.505 seconds (207.915 MB/sec).
(no log backups for OrderDesk - SIMPLE recovery)

[09:25:51] RESTORE DATABASE PlantIndex  (FULL 11/12 23:00, NORECOVERY)
Processed 16696072 pages for database 'PlantIndex', file 'PlantIndex_Data' on file 1.
Processed 24026061 pages for database 'PlantIndex', file 'PlantIndex_Tract' on file 1.
Processed 3 pages for database 'PlantIndex', file 'PlantIndex_log' on file 1.
RESTORE DATABASE successfully processed 40722136 pages in 1478.638 seconds (215.159 MB/sec).

[09:50:55] RESTORE LOG PlantIndex  x 24  (11/13 00:00 through 11/13 23:00)
  PlantIndex_LOG_20261113_0000.trn  RESTORE LOG successfully processed 716 pages in 0.079 seconds (70.600 MB/sec).
  PlantIndex_LOG_20261113_0100.trn  RESTORE LOG successfully processed 685 pages in 0.074 seconds (72.320 MB/sec).
  PlantIndex_LOG_20261113_0200.trn  RESTORE LOG successfully processed 898 pages in 0.094 seconds (74.950 MB/sec).
  PlantIndex_LOG_20261113_0300.trn  RESTORE LOG successfully processed 544 pages in 0.065 seconds (65.365 MB/sec).
  PlantIndex_LOG_20261113_0400.trn  RESTORE LOG successfully processed 1247 pages in 0.120 seconds (80.916 MB/sec).
  PlantIndex_LOG_20261113_0500.trn  RESTORE LOG successfully processed 1187 pages in 0.117 seconds (79.385 MB/sec).
  PlantIndex_LOG_20261113_0600.trn  RESTORE LOG successfully processed 941 pages in 0.098 seconds (75.114 MB/sec).
  PlantIndex_LOG_20261113_0700.trn  RESTORE LOG successfully processed 640 pages in 0.075 seconds (67.001 MB/sec).
  PlantIndex_LOG_20261113_0800.trn  RESTORE LOG successfully processed 7632 pages in 0.651 seconds (91.547 MB/sec).
  PlantIndex_LOG_20261113_0900.trn  RESTORE LOG successfully processed 7620 pages in 0.619 seconds (96.152 MB/sec).
  PlantIndex_LOG_20261113_1000.trn  RESTORE LOG successfully processed 14716 pages in 1.171 seconds (98.217 MB/sec).
  PlantIndex_LOG_20261113_1100.trn  RESTORE LOG successfully processed 19270 pages in 1.575 seconds (95.573 MB/sec).
  PlantIndex_LOG_20261113_1200.trn  RESTORE LOG successfully processed 19219 pages in 1.611 seconds (93.186 MB/sec).
  PlantIndex_LOG_20261113_1300.trn  RESTORE LOG successfully processed 16563 pages in 1.401 seconds (92.353 MB/sec).
  PlantIndex_LOG_20261113_1400.trn  RESTORE LOG successfully processed 9364 pages in 0.793 seconds (92.219 MB/sec).
  PlantIndex_LOG_20261113_1500.trn  RESTORE LOG successfully processed 14393 pages in 1.146 seconds (98.144 MB/sec).
  PlantIndex_LOG_20261113_1600.trn  RESTORE LOG successfully processed 10350 pages in 0.879 seconds (92.012 MB/sec).
  PlantIndex_LOG_20261113_1700.trn  RESTORE LOG successfully processed 16925 pages in 1.353 seconds (97.695 MB/sec).
  PlantIndex_LOG_20261113_1800.trn  RESTORE LOG successfully processed 20912 pages in 1.771 seconds (92.261 MB/sec).
  PlantIndex_LOG_20261113_1900.trn  RESTORE LOG successfully processed 3077 pages in 0.264 seconds (91.168 MB/sec).
  PlantIndex_LOG_20261113_2000.trn  RESTORE LOG successfully processed 392629 pages in 30.804 seconds (99.577 MB/sec).
  PlantIndex_LOG_20261113_2100.trn  RESTORE LOG successfully processed 412106 pages in 32.966 seconds (97.663 MB/sec).
  PlantIndex_LOG_20261113_2200.trn  RESTORE LOG successfully processed 115405 pages in 9.768 seconds (92.297 MB/sec).
  PlantIndex_LOG_20261113_2300.trn  RESTORE LOG successfully processed 1102 pages in 0.112 seconds (76.740 MB/sec).
  PlantIndex logs, clock time start to finish: 0:01:51

[09:53:26] RESTORE DATABASE DocImages  (FULL 11/12 23:00, NORECOVERY)
Processed 832832 pages for database 'DocImages', file 'DocImages_Data' on file 1.
Processed 14991112 pages for database 'DocImages', file 'IMG2012' on file 1.
Processed 16656784 pages for database 'DocImages', file 'IMG2015' on file 1.
Processed 18322464 pages for database 'DocImages', file 'IMG2018' on file 1.
Processed 19988144 pages for database 'DocImages', file 'IMG2021' on file 1.
Processed 12492618 pages for database 'DocImages', file 'IMG2024' on file 1.
Processed 3 pages for database 'DocImages', file 'DocImages_log' on file 1.
RESTORE DATABASE successfully processed 83283957 pages in 3140.754 seconds (207.165 MB/sec).

[10:46:12] RESTORE LOG DocImages  x 24  (11/13 00:00 through 11/13 23:00)
  DocImages_LOG_20261113_0000.trn  RESTORE LOG successfully processed 202 pages in 0.037 seconds (42.561 MB/sec).
  DocImages_LOG_20261113_0100.trn  RESTORE LOG successfully processed 113 pages in 0.029 seconds (30.174 MB/sec).
  DocImages_LOG_20261113_0200.trn  RESTORE LOG successfully processed 145 pages in 0.031 seconds (36.109 MB/sec).
  DocImages_LOG_20261113_0300.trn  RESTORE LOG successfully processed 182 pages in 0.035 seconds (40.727 MB/sec).
  DocImages_LOG_20261113_0400.trn  RESTORE LOG successfully processed 142 pages in 0.032 seconds (34.916 MB/sec).
  DocImages_LOG_20261113_0500.trn  RESTORE LOG successfully processed 173 pages in 0.034 seconds (40.190 MB/sec).
  DocImages_LOG_20261113_0600.trn  RESTORE LOG successfully processed 175 pages in 0.035 seconds (39.546 MB/sec).
  DocImages_LOG_20261113_0700.trn  RESTORE LOG successfully processed 241 pages in 0.040 seconds (46.631 MB/sec).
  DocImages_LOG_20261113_0800.trn  RESTORE LOG successfully processed 527 pages in 0.063 seconds (65.274 MB/sec).
  DocImages_LOG_20261113_0900.trn  RESTORE LOG successfully processed 850 pages in 0.091 seconds (73.152 MB/sec).
  DocImages_LOG_20261113_1000.trn  RESTORE LOG successfully processed 728 pages in 0.079 seconds (71.971 MB/sec).
  DocImages_LOG_20261113_1100.trn  RESTORE LOG successfully processed 655 pages in 0.071 seconds (72.245 MB/sec).
  DocImages_LOG_20261113_1200.trn  RESTORE LOG successfully processed 834 pages in 0.088 seconds (74.083 MB/sec).
  DocImages_LOG_20261113_1300.trn  RESTORE LOG successfully processed 564 pages in 0.066 seconds (67.091 MB/sec).
  DocImages_LOG_20261113_1400.trn  RESTORE LOG successfully processed 734 pages in 0.082 seconds (70.104 MB/sec).
  DocImages_LOG_20261113_1500.trn  RESTORE LOG successfully processed 1143 pages in 0.112 seconds (79.440 MB/sec).
  DocImages_LOG_20261113_1600.trn  RESTORE LOG successfully processed 873 pages in 0.094 seconds (72.868 MB/sec).
  DocImages_LOG_20261113_1700.trn  RESTORE LOG successfully processed 1121 pages in 0.110 seconds (79.689 MB/sec).
  DocImages_LOG_20261113_1800.trn  RESTORE LOG successfully processed 645 pages in 0.070 seconds (71.846 MB/sec).
  DocImages_LOG_20261113_1900.trn  RESTORE LOG successfully processed 262 pages in 0.042 seconds (48.389 MB/sec).
  DocImages_LOG_20261113_2000.trn  RESTORE LOG successfully processed 22490 pages in 1.923 seconds (91.358 MB/sec).
  DocImages_LOG_20261113_2100.trn  RESTORE LOG successfully processed 23605 pages in 1.859 seconds (99.194 MB/sec).
  DocImages_LOG_20261113_2200.trn  RESTORE LOG successfully processed 6615 pages in 0.569 seconds (90.794 MB/sec).
  DocImages_LOG_20261113_2300.trn  RESTORE LOG successfully processed 165 pages in 0.033 seconds (38.768 MB/sec).
  DocImages logs, clock time start to finish: 0:00:29

[10:47:22] All four recovered (WITH RECOVERY), row counts spot-checked against Friday's posting report: OK
--------------------------------------------------------------------------------------
Notes
- Every log file costs about 1 second to open and close on top of the processing time shown.
- Tried PlantIndex and GeneralIndex side by side afterwards. Together they took as long as one after the other;
  the R: array is the limit, so there is nothing to gain by running restores in parallel.
- Data files went to R:\SQLData and logs to S:\SQLLog (WRP-SQLDR1 has no D:, E: or L:).
- Databases dropped when finished. The test1114 folder on the vault has been left for now and can be deleted.
```

## site\_notes\_2026-12-08.docx

[Open the file](inputs/site_notes_2026-12-08.docx) · Word document, 38 KB

#### Site notes to go with the SQL inventory

White River Title Plant, LLC. Josiah Hunter, December 8, 2026

##### Week on the server

- County Load starts at 19:00 Monday to Friday. Normal finish is about 21:15. The longest run this quarter ended at 22:05. It does not run on county holidays.

- Index Maintenance is Sunday at 01:00 and is done before 04:00. It has to stay on Sunday, and it has to stay off the county load.

- Search and order entry are open 06:30 to 18:30 on weekdays and 07:30 to 13:00 on Saturday. Sunday is empty apart from our own jobs.

- On November 19 the image backup is missing because the server was restarted for Windows updates while it was running. There have been no other missed nights since October.

- The PlantIndex backup in B:\SQLBackup\tmp on November 18 was a one-off copy for the test box. It has been deleted.

##### Line to Fort Wayne

- Point-to-point fiber. A large robocopy from B: to the vault holds 88 MB/s. Copies of hourly log files go over in a second or two.

- WRP\svc_sqlengine and WRP\svc_sqlagent both have modify rights on B:\SQLBackup and on \\FW-VAULT1\sqlvault. On \\FW-VAULT1\sqlkeys\$ only svc_sqlengine, Sergio, Andrew and I have rights.

- The vault now holds the test1114 folder from the November restore test, which can be deleted. Besides that there are the county feed files, the build folder and some old installers, about 46 GB together and not growing.

- No database backup is copied to Fort Wayne on a schedule today.

##### Moving to the recovery server

- Every application and both client connections use the name plantsql.whiteriverplant.local, port 1433. It is a DNS alias (CNAME, 60-second TTL) that points at wrp-sql1.whiteriverplant.local. To move everyone, repoint it at wrp-sqldr1.whiteriverplant.local. WRP-DC2, in the Fort Wayne cage, is a domain controller and DNS server, so this can be done with Indianapolis dark.

- PlantStage is not restored. \\FW-VAULT1\sqlvault\build\PlantStage_create.sql makes it empty, and the county files are kept on the vault for 90 days.

- ReportServerTempDB is made by the script in the same build folder. The SSRS key backup is in the password safe.

- Passwords live in the office password safe (Bitwarden, collection "SQL"). It can be opened from anywhere. Please put any new ones there and refer to the entry by name.

##### People

| Name            | Role                                   | Part in a recovery                                         | Phone        |
|-----------------|----------------------------------------|------------------------------------------------------------|--------------|
| Emeka Evans     | Owner                                  | Declares a disaster if Josiah cannot be reached            | 317-555-0140 |
| Josiah Hunter   | Operations manager                     | Declares a disaster; speaks for us to clients              | 317-555-0141 |
| Sergio Freeman  | Systems administrator, on call         | Does the restore                                           | 317-555-0144 |
| Andrew Hunt     | Database architect                     | Second on call                                             | 317-555-0146 |
| Cheyenne Turner | Plant manager                          | Checks searches and posting before clients are let back in | 317-555-0143 |
| Joseph Sorensen | Summit City Colo, Fort Wayne           | Hands-on help in the cage, 24 hours                        | 260-555-0118 |
| Ruben Burns     | Monon Settlement & Title, service desk | Is told when Monon is moved and when it is open again      | 317-555-0172 |
