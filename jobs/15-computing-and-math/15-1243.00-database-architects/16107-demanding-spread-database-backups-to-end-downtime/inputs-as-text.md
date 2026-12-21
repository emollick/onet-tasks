# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-10-09\_Griffin\_backup\_trials.eml

[Open the file](inputs/2026-10-09_Griffin_backup_trials.eml) · email, 2 KB

```
From: Hector Griffin <hgriffin@sinnissippicentral.com>
To: Russell Davis <rdavis@sinnissippicentral.com>
Cc: Andre Foster <afoster@sinnissippicentral.com>
Date: Fri, 09 Oct 2026 16:52:08 -0500
Subject: backup trials, where I got to

Russell,

Before I go on leave (back November 9), here is where the backup trials stand. All
of these are SignalCore, copy-only full, boards live. They are all in the msdb
export if you want exact times.

  Tue 9/22  21:00  RKF-SQL02  2 stripes   awful, evening shift complained
  Wed 9/23  21:00  RKF-SQL02  2 stripes   nobody noticed
  Fri 9/25  21:00  RKF-SQL02  4 stripes   complaints
  Mon 9/28  02:00  RKF-SQL02  2 stripes   complaints
  Tue 9/29  22:30  BEL-SQL03  8 stripes   floor fine, Belvidere fell way behind
  Wed 9/30  21:30  RKF-SQL02  3 stripes   fine
  Mon 10/5  22:30  BEL-SQL03  4 stripes   fine
  Wed 10/7  22:00  RKF-SQL02  3 stripes   fine
  Thu 10/8  09:30  BEL-SQL03  4 stripes   floor fine, dealer reports went stale

Read speed depends almost entirely on the number of stripes:

  stripes      1     2     3     4     8
  RKF-SQL02   110   215   305   390   640  MB/s
  BEL-SQL03    70   135   200   260   430  MB/s

I can't explain 9/22 against 9/23, same box, same settings, same hour. RKF-SQL02
looks like a coin flip to me, so I would stop using it.

What I'd do: send everything to Belvidere. It is sitting there all night. Set
AUTOMATED_BACKUP_PREFERENCE = SECONDARY_ONLY on both groups, priority 90 on
BEL-SQL03 and 10 on RKF-SQL02, and wrap each job step in
sys.fn_hadr_backup_is_preferred_replica. Keep the same rhythm we have now, weekly
full and nightly differential, starting at 02:00 when things are quiet, logs from
Belvidere too. One setting and the primaries never see a backup again. The job
code is nearly the same as today's, so a couple of days of work.

I haven't written any of that yet. The jobs running today are in
backup_jobs_current.sql.

Hector
```

## DBSTD-014\_rev6.docx

[Open the file](inputs/DBSTD-014_rev6.docx) · Word document, 38 KB

Sinnissippi Central Monitoring, Inc. Revision 6, effective March 2, 2026 Owner: Judith Lawson, Compliance

#### 1. Purpose

Sets what must be recoverable, how fast, and how much interference with the signal floor is allowed while protecting it. Applies to every SQL Server instance at Rockford and Belvidere. System databases and server-level settings on every instance must be recoverable to the previous day.

#### 2. Terms

RPO is the most data, in minutes, that may be lost. RTO is the longest allowed time from the decision to restore until the application can connect. Manual mode means the boards are off automation and operators work from paper cards and phones.

#### 3. Classes

| Class | Databases                                  | RPO    | RTO  |
|-------|--------------------------------------------|--------|------|
| S     | SignalCore, AccountMaster, ReceiverGateway | 5 min  | 4 h  |
| B     | DealerPortal, BillingGP, Workforce         | 15 min | 8 h  |
| C     | SignalHistory, VoiceLog, DocVault          | 60 min | 24 h |
| D     | DealerReports, MapCache                    | 24 h   | 48 h |

3.1 RTO is measured for each database on its own, restored at Rockford from backup files, with a failure at the worst moment of the backup cycle.

3.2 RTO applies to recovery to any point in the last 14 days. Recovery to an older point within retention must finish within 24 h for classes S and B and 48 h for class C.

3.3 The interval between log backups may not exceed the RPO. The age of the data in the newest log backup counts toward the RPO, so a source that is itself behind uses up part of the allowance.

3.4 Failover between servers does not count as recovery for this standard. It does not help with a bad update, deletion or corruption, which is what these limits are written for.

#### 4. Retention

Classes S, B and C must be recoverable to any point in the previous 35 days. Class D keeps the last two full backups. The standard does not say how many full backups are kept, only that the recovery can be done within section 3.

#### 5. Two sites

5.1 Each site must hold what it needs to recover every database by itself. Log backups must reach the other site within 30 minutes.

5.2 The newest full backup of a database at one site may not be more than 24 hours older than the newest full backup of the same database at the other site.

5.3 Repositories are kept at or below 85% of usable space.

#### 6. Interference with service

6.1 Signal acknowledgement, 95th percentile, stays at or under 800 ms in every hour of the day. No single stall over 5 seconds may be caused by maintenance.

6.2 Manual mode for maintenance is downtime and is reported as such to dealers.

6.3 Belvidere may not fall more than 15 minutes behind because of maintenance.

#### 7. Proof

All native backups are written with checksums. One database from each class is restored every quarter. Native SQL backups are the recovery path of record. Server images are for rebuilding the operating system and are required at least weekly for each server.

#### 8. Changes and exceptions

Moving another group's scheduled job needs that job's owner to agree. An exception to this standard needs a written reason, an end date, and approval from the VP of Operations.

#### Revision history

| Rev | Date       | Change                                                                          |
|-----|------------|---------------------------------------------------------------------------------|
| 4   | 2023-05-15 | Classes introduced                                                              |
| 5   | 2024-09-09 | Belvidere added, section 5                                                      |
| 6   | 2026-03-02 | Class S RPO from 15 to 5 min, class B from 30 to 15 min. Section 6 limits added |

## ERRORLOG\_RKF-SQL01\_extract.txt

[Open the file](inputs/ERRORLOG_RKF-SQL01_extract.txt) · text, 56 KB

```
-- sp_readerrorlog, RKF-SQL01, current log, exported 2026-10-12 08:41 (hgriffin)
-- local time (Central)

2026-09-16 22:14:07.12 Server      Microsoft SQL Server 2022 (RTM-CU21) (KB5065865) - 16.0.4215.2 (X64) Enterprise Edition: Core-based Licensing (64-bit) on Windows Server 2022 Standard 10.0 <X64> (Build 20348: ) (Hypervisor)
2026-09-16 22:14:07.16 Server      Registry startup parameters: -d D:\MSSQL16\MSSQL\DATA\master.mdf -e D:\MSSQL16\MSSQL\Log\ERRORLOG -l D:\MSSQL16\MSSQL\DATA\mastlog.ldf -T 3226 -T 7745
2026-09-16 22:14:16.12 spid37s     The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'RESOLVING_NORMAL' to 'PRIMARY_PENDING'.
2026-09-16 22:14:17.12 spid37s     The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'PRIMARY_PENDING' to 'PRIMARY_NORMAL'.
2026-09-21 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-21 02:46:47.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-21 03:40:35.01 spid149     I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:35.04 spid149     I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:35.07 spid149     I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:35.10 spid149     I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:35.13 spid149     I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:35.16 spid149     I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-21 03:40:46.00 spid149     I/O was resumed on database SignalCore. No user action is required.
2026-09-21 03:40:46.02 spid149     I/O was resumed on database AccountMaster. No user action is required.
2026-09-21 03:40:46.05 spid149     I/O was resumed on database ReceiverGateway. No user action is required.
2026-09-21 03:40:46.07 spid149     I/O was resumed on database VoiceLog. No user action is required.
2026-09-21 03:40:46.10 spid149     I/O was resumed on database SignalHistory. No user action is required.
2026-09-21 03:40:46.12 spid149     I/O was resumed on database MapCache. No user action is required.
2026-09-21 03:57:45.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-21 21:32:55.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-22 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-22 03:40:37.01 spid125     I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:37.04 spid125     I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:37.07 spid125     I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:37.10 spid125     I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:37.13 spid125     I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:37.16 spid125     I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-22 03:40:50.00 spid125     I/O was resumed on database SignalCore. No user action is required.
2026-09-22 03:40:50.02 spid125     I/O was resumed on database AccountMaster. No user action is required.
2026-09-22 03:40:50.05 spid125     I/O was resumed on database ReceiverGateway. No user action is required.
2026-09-22 03:40:50.07 spid125     I/O was resumed on database VoiceLog. No user action is required.
2026-09-22 03:40:50.10 spid125     I/O was resumed on database SignalHistory. No user action is required.
2026-09-22 03:40:50.12 spid125     I/O was resumed on database MapCache. No user action is required.
2026-09-22 04:15:53.41 spid29s     A connection timeout has occurred on a previously established connection to availability replica 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9].  Either a networking or a firewall issue exists or the availability replica has transitioned to the resolving role.
2026-09-22 04:15:53.42 spid29s     Always On Availability Groups connection with secondary database terminated for primary database 'SignalCore' on the availability replica 'RKF-SQL02' with Replica ID: {6b1f0c5e-7d0a-4c43-9d57-0e2b6c18a4f9}. This is an informational message only. No user action is required.
2026-09-22 04:16:02.09 spid33s     A connection for availability group 'AG_SIGNAL' from availability replica 'RKF-SQL01' with id  [2D9A7E11-03B8-4B6E-8F0C-51B7A3E4D622] to 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9] has been successfully established.  This is an informational message only. No user action is required.
2026-09-22 19:24:30.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-23 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-23 03:40:38.01 spid137     I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:38.04 spid137     I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:38.07 spid137     I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:38.10 spid137     I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:38.13 spid137     I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:38.16 spid137     I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-23 03:40:47.00 spid137     I/O was resumed on database SignalCore. No user action is required.
2026-09-23 03:40:47.02 spid137     I/O was resumed on database AccountMaster. No user action is required.
2026-09-23 03:40:47.05 spid137     I/O was resumed on database ReceiverGateway. No user action is required.
2026-09-23 03:40:47.07 spid137     I/O was resumed on database VoiceLog. No user action is required.
2026-09-23 03:40:47.10 spid137     I/O was resumed on database SignalHistory. No user action is required.
2026-09-23 03:40:47.12 spid137     I/O was resumed on database MapCache. No user action is required.
2026-09-23 04:15:42.41 spid29s     A connection timeout has occurred on a previously established connection to availability replica 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9].  Either a networking or a firewall issue exists or the availability replica has transitioned to the resolving role.
2026-09-23 04:15:42.42 spid29s     Always On Availability Groups connection with secondary database terminated for primary database 'SignalCore' on the availability replica 'RKF-SQL02' with Replica ID: {6b1f0c5e-7d0a-4c43-9d57-0e2b6c18a4f9}. This is an informational message only. No user action is required.
2026-09-23 04:15:51.09 spid33s     A connection for availability group 'AG_SIGNAL' from availability replica 'RKF-SQL01' with id  [2D9A7E11-03B8-4B6E-8F0C-51B7A3E4D622] to 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9] has been successfully established.  This is an informational message only. No user action is required.
2026-09-23 20:06:40.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-23 20:43:25.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-24 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-24 00:12:40.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-24 03:40:39.01 spid90      I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:40:39.04 spid90      I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:40:39.07 spid90      I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:40:39.10 spid90      I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:40:39.13 spid90      I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:40:39.16 spid90      I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-24 03:41:03.00 spid12s     SQL Server has encountered 214 occurrence(s) of I/O requests taking longer than 15 seconds to complete on file [L:\SQLLog\SignalCore_log.ldf] in database id 7.  The OS file handle is 0x0000000000001A34.  The offset of the latest long I/O is: 0x000049c1e3a000.  The duration of the long I/O is: 19874 ms.
2026-09-24 03:41:12.00 Server      Error: 19421, Severity: 16, State: 1.
2026-09-24 03:41:12.00 Server      Windows Server Failover Cluster did not receive a process event signal from SQL Server hosting availability group 'AG_SIGNAL' within the lease timeout period.
2026-09-24 03:41:12.02 Server      Error: 19407, Severity: 16, State: 1.
2026-09-24 03:41:12.02 Server      The lease between availability group 'AG_SIGNAL' and the Windows Server Failover Cluster has expired. A connectivity issue occurred between the instance of SQL Server and the Windows Server Failover Cluster. To determine whether the availability group is failing over correctly, check the corresponding availability group resource in the Windows Server Failover Cluster.
2026-09-24 03:41:12.30 Server      The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'PRIMARY_NORMAL' to 'RESOLVING_NORMAL'.
2026-09-24 03:41:12.50 spid41s     The availability group database "SignalCore" is changing roles from "PRIMARY" to "RESOLVING" because the mirroring session or availability group failed over due to role synchronization. This is an informational message only. No user action is required.
2026-09-24 03:41:12.50 spid41s     The availability group database "AccountMaster" is changing roles from "PRIMARY" to "RESOLVING" because the mirroring session or availability group failed over due to role synchronization. This is an informational message only. No user action is required.
2026-09-24 03:41:12.50 spid41s     The availability group database "ReceiverGateway" is changing roles from "PRIMARY" to "RESOLVING" because the mirroring session or availability group failed over due to role synchronization. This is an informational message only. No user action is required.
2026-09-24 03:41:12.50 spid41s     The availability group database "VoiceLog" is changing roles from "PRIMARY" to "RESOLVING" because the mirroring session or availability group failed over due to role synchronization. This is an informational message only. No user action is required.
2026-09-24 03:41:12.50 spid41s     The availability group database "SignalHistory" is changing roles from "PRIMARY" to "RESOLVING" because the mirroring session or availability group failed over due to role synchronization. This is an informational message only. No user action is required.
2026-09-24 03:42:10.00 spid41s     The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'RESOLVING_NORMAL' to 'SECONDARY_NORMAL'.
2026-09-24 04:14:33.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-24 06:10:40.00 spid203     The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'RESOLVING_NORMAL' to 'PRIMARY_PENDING'.
2026-09-24 06:10:41.00 spid203     The state of the local availability replica in availability group 'AG_SIGNAL' has changed from 'PRIMARY_PENDING' to 'PRIMARY_NORMAL'.
2026-09-25 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-25 03:40:39.01 spid105     I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:39.04 spid105     I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:39.07 spid105     I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:39.10 spid105     I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:39.13 spid105     I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:39.16 spid105     I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-25 03:40:50.00 spid105     I/O was resumed on database SignalCore. No user action is required.
2026-09-25 03:40:50.02 spid105     I/O was resumed on database AccountMaster. No user action is required.
2026-09-25 03:40:50.05 spid105     I/O was resumed on database ReceiverGateway. No user action is required.
2026-09-25 03:40:50.07 spid105     I/O was resumed on database VoiceLog. No user action is required.
2026-09-25 03:40:50.10 spid105     I/O was resumed on database SignalHistory. No user action is required.
2026-09-25 03:40:50.12 spid105     I/O was resumed on database MapCache. No user action is required.
2026-09-25 06:13:51.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-25 22:47:47.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-26 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.
2026-09-26 03:40:35.01 spid124     I/O is frozen on database SignalCore. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:35.04 spid124     I/O is frozen on database AccountMaster. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:35.07 spid124     I/O is frozen on database ReceiverGateway. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:35.10 spid124     I/O is frozen on database VoiceLog. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:35.13 spid124     I/O is frozen on database SignalHistory. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:35.16 spid124     I/O is frozen on database MapCache. No user action is required. However, if I/O is not resumed promptly, you could cancel the backup.
2026-09-26 03:40:52.00 spid124     I/O was resumed on database SignalCore. No user action is required.
2026-09-26 03:40:52.02 spid124     I/O was resumed on database AccountMaster. No user action is required.
2026-09-26 03:40:52.05 spid124     I/O was resumed on database ReceiverGateway. No user action is required.
2026-09-26 03:40:52.07 spid124     I/O was resumed on database VoiceLog. No user action is required.
2026-09-26 03:40:52.10 spid124     I/O was resumed on database SignalHistory. No user action is required.
2026-09-26 03:40:52.12 spid124     I/O was resumed on database MapCache. No user action is required.
2026-09-26 04:15:42.41 spid29s     A connection timeout has occurred on a previously established connection to availability replica 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9].  Either a networking or a firewall issue exists or the availability replica has transitioned to the resolving role.
2026-09-26 04:15:42.42 spid29s     Always On Availability Groups connection with secondary database terminated for primary database 'SignalCore' on the availability replica 'RKF-SQL02' with Replica ID: {6b1f0c5e-7d0a-4c43-9d57-0e2b6c18a4f9}. This is an informational message only. No user action is required.
2026-09-26 04:15:51.09 spid33s     A connection for availability group 'AG_SIGNAL' from availability replica 'RKF-SQL01' with id  [2D9A7E11-03B8-4B6E-8F0C-51B7A3E4D622] to 'RKF-SQL02' with id [6B1F0C5E-7D0A-4C43-9D57-0E2B6C18A4F9] has been successfully established.  This is an informational message only. No user action is required.
2026-09-26 05:35:32.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-26 13:15:26.00 Logon       Login failed for user 'SINCENTRAL\kiosk04$'. Reason: Could not find a login matching the name provided. [CLIENT: 10.20.9.44]
2026-09-26 19:16:41.00 Logon       Login failed for user 'portal_ro'. Reason: Password did not match that for the login provided. [CLIENT: 10.20.14.31]
2026-09-27 00:00:14.00 spid22s     This instance of SQL Server has been using a process ID of 5312 since 9/16/2026 10:14:09 PM (local) 9/17/2026 3:14:09 AM (UTC). This is an informational message only; no user action is required.

… (the rest is in the original file)
```

## backup\_jobs\_current.sql

[Open the file](inputs/backup_jobs_current.sql) · SQL code, 4 KB

```
/* backup_jobs_current.sql
   Scripted from RKF-SQL01 and RKF-SQL02 2026-10-12. hgriffin
   Procedure lives in DBAdmin on each server (DBAdmin is local, 1 GB, SIMPLE, not in an AG).
   BEL-SQL03 has the DBAdmin database but no backup jobs.
*/
USE DBAdmin;
GO
CREATE OR ALTER PROCEDURE dbo.usp_BackupDb
    @DatabaseName sysname,
    @BackupType   char(4),            -- FULL, DIFF, LOG
    @Stripes      tinyint = 1,
    @Root         nvarchar(200) = N'\\rkf-repo1\sqlbak'
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @role tinyint, @stamp varchar(13), @ext varchar(4), @sql nvarchar(max), @files nvarchar(max) = N'', @i tinyint = 1;

    -- only run where the database is primary (NULL = not in an AG)
    SELECT @role = rs.role
    FROM sys.databases d
    LEFT JOIN sys.dm_hadr_availability_replica_states rs ON rs.replica_id = d.replica_id AND rs.is_local = 1
    WHERE d.name = @DatabaseName;
    IF @role = 2
    BEGIN
        PRINT @DatabaseName + N' is secondary here, skipping';
        RETURN 0;
    END;

    SET @stamp = CONVERT(char(8), GETDATE(), 112) + '_' + REPLACE(CONVERT(char(5), GETDATE(), 108), ':', '');
    SET @ext = CASE WHEN @BackupType = 'LOG' THEN '.trn' ELSE '.bak' END;
    WHILE @i <= @Stripes
    BEGIN
        SET @files += CASE WHEN @i > 1 THEN N', ' ELSE N'' END
            + N'DISK = N''' + @Root + N'\' + @DatabaseName + N'\' + RTRIM(@BackupType) + N'_' + @stamp
            + CASE WHEN @Stripes > 1 THEN N'_' + CAST(@i AS nvarchar(3)) ELSE N'' END + @ext + N'''';
        SET @i += 1;
    END;
    SET @sql = CASE WHEN @BackupType = 'LOG' THEN N'BACKUP LOG ' ELSE N'BACKUP DATABASE ' END
        + QUOTENAME(@DatabaseName) + N' TO ' + @files
        + N' WITH COMPRESSION, CHECKSUM, INIT, FORMAT'
        + CASE WHEN @BackupType = 'DIFF' THEN N', DIFFERENTIAL' ELSE N'' END + N';';
    EXEC sys.sp_executesql @sql;
END;
GO

/* ---------- Agent job steps, RKF-SQL01 ---------- */
-- BKP-FULL-SIGNAL   Sun 01:00
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'AccountMaster',   'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'ReceiverGateway', 'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'VoiceLog',        'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'MapCache',        'FULL', 8;
-- BKP-FULL-SIGNALHIST   Sat 01:00
EXEC DBAdmin.dbo.usp_BackupDb N'SignalHistory',   'FULL', 8;
-- BKP-DIFF   01:00 on the nights each database has no full, 4 stripes
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'AccountMaster',   'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'ReceiverGateway', 'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'VoiceLog',        'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'SignalHistory',   'DIFF', 4;
-- BKP-LOG-S   every 15 min: SignalCore, AccountMaster, ReceiverGateway
-- BKP-LOG-C   every 60 min: VoiceLog, SignalHistory
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'LOG';   -- and so on, one step per database
-- BKP-SYSTEM  daily 00:30
BACKUP DATABASE master TO DISK = N'\\rkf-repo1\sqlbak\_system\RKF-SQL01_master.bak' WITH COMPRESSION, CHECKSUM, INIT, FORMAT;
BACKUP DATABASE msdb   TO DISK = N'\\rkf-repo1\sqlbak\_system\RKF-SQL01_msdb.bak'   WITH COMPRESSION, CHECKSUM, INIT, FORMAT;

/* ---------- Agent job steps, RKF-SQL02 ---------- */
-- BKP-FULL-BIZ   Sun 01:00, 8 stripes: DealerPortal, BillingGP, Workforce, DocVault, DealerReports
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'FULL', 8;   -- and so on
-- BKP-DIFF   Mon-Sat 01:00, 4 stripes: same five
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'DIFF', 4;   -- and so on
-- BKP-LOG-B   every 30 min: DealerPortal, BillingGP, Workforce
-- BKP-LOG-CD  every 60 min: DocVault, DealerReports
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'LOG';   -- and so on

/* ---------- Availability group settings ---------- */
SELECT ag.name, ag.automated_backup_preference_desc, ar.replica_server_name, ar.availability_mode_desc,
       ar.failover_mode_desc, ar.backup_priority, ar.session_timeout, ar.secondary_role_allow_connections_desc
FROM sys.availability_groups ag JOIN sys.availability_replicas ar ON ar.group_id = ag.group_id;
/*
AG_SIGNAL  PRIMARY  RKF-SQL01  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_SIGNAL  PRIMARY  RKF-SQL02  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_SIGNAL  PRIMARY  BEL-SQL03  ASYNCHRONOUS_COMMIT  MANUAL     50  10  ALL
AG_BIZ     PRIMARY  RKF-SQL01  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_BIZ     PRIMARY  RKF-SQL02  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_BIZ     PRIMARY  BEL-SQL03  ASYNCHRONOUS_COMMIT  MANUAL     50  10  ALL
*/
```

## floor\_log\_overnight\_sept-oct.xlsx

[Open the file](inputs/floor_log_overnight_sept-oct.xlsx) · Excel workbook, 7 KB

**Sheet: Overnight**

| Date | Time | What happened | How long | Told IT? | Init | Started writing the 3:40 and 4:15 ones down in September. They began some time in August. |
|---|---|---|---|---|---|---|
| 2026-09-21 | 01:05 | Boards dragging, usual backup lag | 10-15 min | no | BP |   |
| 2026-09-21 | 03:40 | Freeze, all 14 boards | 10 sec or so | no | BP |   |
| 2026-09-22 | 01:04 | Dragging again | 12 min | no | KM |   |
| 2026-09-22 | 21:10 | Boards really slow, right up to shift change. Not the usual time for this | almost 2 hrs | yes, Hector | DR |   |
| 2026-09-23 | 03:40 | Freeze | 9 sec | no | BP |   |
| 2026-09-23 | 04:16 | Little freeze again after 4 | 10 sec | no | BP |   |
| 2026-09-24 | 01:02 | Slow | 15 min | no | BP |   |
| 2026-09-24 | 03:41 | Everybody kicked out, had to log back in. 9 signals worked late, none were alarms | a minute and a half | yes, called Andre | BP |   |
| 2026-09-24 | 06:10 | Kicked out again when Andre moved it back | under a min | yes | BP |   |
| 2026-09-25 | 21:05 | Slow boards | hour or so | yes, Hector | DR |   |
| 2026-09-26 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | KM |   |
| 2026-09-26 | 04:15 | 4:15 freeze | 10 sec | no | BP |   |
| 2026-09-27 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | KM |   |
| 2026-09-27 | 15:20 | Storms, Winnebago and Ogle. Volume way up, boards kept up fine | til about 7 | no | DR |   |
| 2026-09-28 | 02:10 | Slow, longer than usual | couple hours off and on | yes, Hector | KM |   |
| 2026-09-28 | 03:41 | Freeze, all boards | 9 sec | no | BP |   |
| 2026-09-29 | 01:02 | Boards slow | 10 min | no | KM |   |
| 2026-09-29 | 14:40 | Phone carrier trunk down, rolled to backup trunk. Not a board problem | 25 min | n/a | SC |   |
| 2026-09-30 | 03:41 | Boards locked then caught up | 8 sec | no | BP |   |
| 2026-10-01 | 01:07 | Boards slow | 10 min | no | BP |   |
| 2026-10-02 | 03:41 | Boards locked then caught up | 17 sec | no | BP |   |
| 2026-10-03 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | BP |   |
| 2026-10-03 | 23:15 | Receiver 3 line card failed over to spare. Vendor ticket 88214 | none | yes | KM |   |
| 2026-10-04 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | KM |   |
| 2026-10-05 | 01:07 | Backup lag | 13 min | no | KM |   |
| 2026-10-05 | 04:16 | 4:15 freeze | 10 sec | no | BP |   |
| 2026-10-06 | 03:41 | Freeze, all boards | 18 sec | no | BP |   |
| 2026-10-07 | 01:08 | Backup lag | 13 min | no | BP |   |
| 2026-10-08 | 01:07 | Slow, normal for 1am | 13 min | no | BP |   |
| 2026-10-08 | 04:16 | 4:15 freeze | 10 sec | no | BP |   |
| 2026-10-08 | 10:20 | Two dealers called, reports on the portal are old. Passed to Samantha | morning | yes | SC |   |
| 2026-10-09 | 02:30 | AC out in the break room | all night | facilities | BP |   |
| 2026-10-09 | 03:40 | The 3:40 freeze | 7 sec | no | BP |   |
| 2026-10-10 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | BP |   |
| 2026-10-11 | 01:00 | Planned manual mode for backups. Paper cards and phones | 2 hrs | planned | BP |   |
| 2026-10-11 | 04:16 | Second hiccup, the 4:15 one | 10 sec | no | BP |   |

## image\_backup\_jobs.json

[Open the file](inputs/image_backup_jobs.json) · JSON data, 4 KB

```
{
  "exportedBy": "afoster",
  "exportedAt": "2026-10-12T10:17:44-05:00",
  "product": "Halyard Image Backup 11.2",
  "jobs": [
    {
      "jobId": 31,
      "name": "IMG-RKF-SQL01",
      "vm": "RKF-SQL01",
      "enabled": true,
      "schedule": {
        "type": "daily",
        "time": "03:40",
        "timezone": "America/Chicago"
      },
      "method": "hypervisor snapshot, changed-block incremental",
      "syntheticFull": "Saturday",
      "guestProcessing": {
        "applicationAware": true,
        "quiesceWriters": [
          "SqlServerWriter",
          "System Writer",
          "Registry Writer"
        ],
        "sqlBackupType": "full",
        "sqlCopyOnly": false,
        "sqlLogHandling": "truncate",
        "guestAccount": "SINCENTRAL\\svc_image"
      },
      "excludedDisks": [],
      "target": "rkf-img1",
      "retentionPoints": 14,
      "lastModified": "2026-08-19T16:05:12-05:00",
      "history": [
        {
          "date": "2025-02-11",
          "by": "afoster",
          "change": "job created, C: only, crash-consistent"
        },
        {
          "date": "2026-08-19",
          "by": "afoster",
          "change": "all disks included, application-aware turned on (audit request AR-2026-17: 'servers fully imaged')"
        }
      ]
    },
    {
      "jobId": 32,
      "name": "IMG-RKF-SQL02",
      "vm": "RKF-SQL02",
      "enabled": true,
      "schedule": {
        "type": "daily",
        "time": "04:15",
        "timezone": "America/Chicago"
      },
      "method": "hypervisor snapshot, changed-block incremental",
      "syntheticFull": "Saturday",
      "guestProcessing": {
        "applicationAware": true,
        "quiesceWriters": [
          "SqlServerWriter",
          "System Writer",
          "Registry Writer"
        ],
        "sqlBackupType": "full",
        "sqlCopyOnly": false,
        "sqlLogHandling": "truncate",
        "guestAccount": "SINCENTRAL\\svc_image"
      },
      "excludedDisks": [],
      "target": "rkf-img1",
      "retentionPoints": 14,
      "lastModified": "2026-08-19T16:11:40-05:00",
      "history": [
        {
          "date": "2025-02-11",
          "by": "afoster",
          "change": "job created, C: only, crash-consistent"
        },
        {
          "date": "2026-08-19",
          "by": "afoster",
          "change": "same as job 31"
        }
      ]
    },
    {
      "jobId": 33,
      "name": "IMG-BEL-SQL03",
      "vm": "BEL-SQL03",
      "enabled": true,
      "schedule": {
        "type": "daily",
        "time": "02:30",
        "timezone": "America/Chicago"
      },
      "method": "hypervisor snapshot, changed-block incremental",
      "syntheticFull": "Saturday",
      "guestProcessing": {
        "applicationAware": false,
        "quiesceWriters": [],
        "sqlBackupType": null,
        "sqlCopyOnly": null,
        "sqlLogHandling": "leaveAlone",
        "guestAccount": null
      },
      "excludedDisks": [
        "D",
        "L"
      ],
      "target": "rkf-img1",
      "retentionPoints": 14,
      "lastModified": "2025-02-11T09:30:02-06:00",
      "history": [
        {
          "date": "2025-02-11",
          "by": "afoster",
          "change": "job created, C: only, crash-consistent"
        }
      ]
    },
    {
      "jobId": 40,
      "name": "IMG-RKF-APP04",
      "vm": "RKF-APP04",
      "enabled": true,
      "schedule": {
        "type": "daily",
        "time": "23:00",
        "timezone": "America/Chicago"
      },
      "method": "hypervisor snapshot, changed-block incremental",
      "syntheticFull": "Saturday",
      "guestProcessing": {
        "applicationAware": false,
        "quiesceWriters": [],
        "sqlBackupType": null,
        "sqlCopyOnly": null,
        "sqlLogHandling": "leaveAlone",
        "guestAccount": null
      },
      "excludedDisks": [],
      "target": "rkf-img1",
      "retentionPoints": 14,
      "lastModified": "2025-03-04T11:20:55-06:00",
      "history": [
        {
          "date": "2025-03-04",
          "by": "afoster",
          "change": "job created"
        }
      ]
    }
  ]
}
```

## msdb\_backupset\_export\_2026-09-21\_to\_10-11.csv

[Open the file](inputs/msdb_backupset_export_2026-09-21_to_10-11.csv) · CSV table, 2.5 MB

| backup\_set\_id | server\_name | database\_name | type | backup\_start\_date | backup\_finish\_date | backup\_size\_mb | compressed\_mb | first\_lsn | last\_lsn | checkpoint\_lsn | differential\_base\_lsn | is\_copy\_only | is\_snapshot | user\_name | physical\_device\_name |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418823 | RKF-SQL01 | SignalCore | L | 2026-09-21 00:00:02 | 2026-09-21 00:00:08 | 1500.3 | 623.1 | 1200007893620400001 | 1200008191124900001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0000.trn |
| 302118 | RKF-SQL02 | DealerPortal | L | 2026-09-21 00:00:02 | 2026-09-21 00:00:03 | 28.1 | 10.9 | 4855006414647500001 | 4855006420281900001 | 4855005914647500001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\LOG\_20260921\_0000.trn |
| 418824 | RKF-SQL01 | AccountMaster | L | 2026-09-21 00:00:03 | 2026-09-21 00:00:04 | 170.5 | 67.2 | 1931004342543900001 | 1931004377050500001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0000.trn |
| 302119 | RKF-SQL02 | BillingGP | L | 2026-09-21 00:00:03 | 2026-09-21 00:00:04 | 18.3 | 7.4 | 5586000683387900001 | 5586000687017600001 | 5586000183387900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\LOG\_20260921\_0000.trn |
| 418825 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 00:00:04 | 2026-09-21 00:00:05 | 470.8 | 185.0 | 2662008866345600001 | 2662008960614900001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0000.trn |
| 302120 | RKF-SQL02 | Workforce | L | 2026-09-21 00:00:04 | 2026-09-21 00:00:05 | 4.0 | 1.6 | 6317003036221400001 | 6317003037029700001 | 6317002536221400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\Workforce\\LOG\_20260921\_0000.trn |
| 418826 | RKF-SQL01 | VoiceLog | L | 2026-09-21 00:00:05 | 2026-09-21 00:00:06 | 220.5 | 90.5 | 3393001210468900001 | 3393001254536000001 | 3393000710468900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\VoiceLog\\LOG\_20260921\_0000.trn |
| 302121 | RKF-SQL02 | DocVault | L | 2026-09-21 00:00:05 | 2026-09-21 00:00:06 | 24.3 | 9.8 | 7048007386012900001 | 7048007390872900001 | 7048006886012900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DocVault\\LOG\_20260921\_0000.trn |
| 418827 | RKF-SQL01 | SignalHistory | L | 2026-09-21 00:00:06 | 2026-09-21 00:00:07 | 467.1 | 190.2 | 4124008769432300001 | 4124008863807300001 | 4124008269432300001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalHistory\\LOG\_20260921\_0000.trn |
| 302122 | RKF-SQL02 | DealerReports | L | 2026-09-21 00:00:06 | 2026-09-21 00:00:07 | 18.3 | 7.1 | 7779006515521400001 | 7779006519182000001 | 7779006015521400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerReports\\LOG\_20260921\_0000.trn |
| 418828 | RKF-SQL01 | SignalCore | L | 2026-09-21 00:15:02 | 2026-09-21 00:15:11 | 2288.4 | 888.2 | 1200008191124900001 | 1200008647855700001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0015.trn |
| 418829 | RKF-SQL01 | AccountMaster | L | 2026-09-21 00:15:03 | 2026-09-21 00:15:04 | 268.3 | 103.5 | 1931004377050500001 | 1931004429935100001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0015.trn |
| 418830 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 00:15:04 | 2026-09-21 00:15:06 | 719.7 | 280.0 | 2662008960614900001 | 2662009104845600001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0015.trn |
| 418831 | RKF-SQL01 | SignalCore | L | 2026-09-21 00:30:02 | 2026-09-21 00:30:11 | 2257.4 | 882.4 | 1200008647855700001 | 1200009104586400001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0030.trn |
| 302123 | RKF-SQL02 | DealerPortal | L | 2026-09-21 00:30:02 | 2026-09-21 00:30:03 | 105.4 | 40.5 | 4855006420281900001 | 4855006441655900001 | 4855005914647500001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\LOG\_20260921\_0030.trn |
| 418832 | RKF-SQL01 | AccountMaster | L | 2026-09-21 00:30:03 | 2026-09-21 00:30:04 | 266.3 | 105.4 | 1931004429935100001 | 1931004482819700001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0030.trn |
| 302124 | RKF-SQL02 | BillingGP | L | 2026-09-21 00:30:03 | 2026-09-21 00:30:04 | 68.3 | 27.3 | 5586000687017600001 | 5586000700758100001 | 5586000183387900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\LOG\_20260921\_0030.trn |
| 418833 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 00:30:04 | 2026-09-21 00:30:07 | 726.5 | 287.5 | 2662009104845600001 | 2662009249076400001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0030.trn |
| 302125 | RKF-SQL02 | Workforce | L | 2026-09-21 00:30:04 | 2026-09-21 00:30:05 | 15.3 | 5.9 | 6317003037029700001 | 6317003040083100001 | 6317002536221400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\Workforce\\LOG\_20260921\_0030.trn |
| 418834 | RKF-SQL01 | SignalCore | L | 2026-09-21 00:45:02 | 2026-09-21 00:45:11 | 2268.1 | 928.7 | 1200009104586400001 | 1200009561317200001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0045.trn |
| 418835 | RKF-SQL01 | AccountMaster | L | 2026-09-21 00:45:03 | 2026-09-21 00:45:04 | 265.4 | 103.9 | 1931004482819700001 | 1931004535704400001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0045.trn |
| 418836 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 00:45:04 | 2026-09-21 00:45:07 | 723.3 | 298.1 | 2662009249076400001 | 2662009393307200001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0045.trn |
| 418837 | RKF-SQL01 | SignalCore | L | 2026-09-21 01:00:02 | 2026-09-21 01:00:11 | 2264.9 | 930.7 | 1200009561317200001 | 1200010018571800001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0100.trn |
| 302126 | RKF-SQL02 | DealerPortal | L | 2026-09-21 01:00:02 | 2026-09-21 01:00:03 | 105.7 | 42.2 | 4855006441655900001 | 4855006463030000001 | 4855005914647500001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\LOG\_20260921\_0100.trn |
| 418838 | RKF-SQL01 | SignalCore | I | 2026-09-21 01:00:03 | 2026-09-21 01:06:30 | 116203.7 | 41292.4 | 1200010019341200001 | 1200010317100200001 | 1200010019341200001 | 1200007393620400001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\DIFF\_20260921\_0100.bak |
| 418839 | RKF-SQL01 | AccountMaster | L | 2026-09-21 01:00:03 | 2026-09-21 01:00:04 | 264.2 | 101.9 | 1931004535704400001 | 1931004588680000001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0100.trn |
| 302127 | RKF-SQL02 | DealerPortal | I | 2026-09-21 01:00:03 | 2026-09-21 01:00:30 | 10744.1 | 3803.5 | 4855006463041900001 | 4855006463362500001 | 4855006463041900001 | 4855005914647500001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\DIFF\_20260921\_0100.bak |
| 302128 | RKF-SQL02 | BillingGP | L | 2026-09-21 01:00:03 | 2026-09-21 01:00:04 | 69.1 | 28.0 | 5586000700758100001 | 5586000714498500001 | 5586000183387900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\LOG\_20260921\_0100.trn |
| 418840 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 01:00:04 | 2026-09-21 01:00:06 | 712.0 | 292.1 | 2662009393307200001 | 2662009537868800001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0100.trn |
| 302129 | RKF-SQL02 | Workforce | L | 2026-09-21 01:00:04 | 2026-09-21 01:00:05 | 15.0 | 6.2 | 6317003040083100001 | 6317003043136500001 | 6317002536221400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\Workforce\\LOG\_20260921\_0100.trn |
| 418841 | RKF-SQL01 | VoiceLog | L | 2026-09-21 01:00:05 | 2026-09-21 01:00:10 | 1361.2 | 546.5 | 3393001254536000001 | 3393001523959700001 | 3393000710468900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\VoiceLog\\LOG\_20260921\_0100.trn |
| 302130 | RKF-SQL02 | DocVault | L | 2026-09-21 01:00:05 | 2026-09-21 01:00:06 | 182.8 | 71.0 | 7048007390872900001 | 7048007427514100001 | 7048006886012900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DocVault\\LOG\_20260921\_0100.trn |
| 418842 | RKF-SQL01 | SignalHistory | L | 2026-09-21 01:00:06 | 2026-09-21 01:00:13 | 1870.9 | 767.5 | 4124008863807300001 | 4124009238807300001 | 4124008269432300001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalHistory\\LOG\_20260921\_0100.trn |
| 302131 | RKF-SQL02 | DealerReports | L | 2026-09-21 01:00:06 | 2026-09-21 01:00:07 | 73.0 | 29.5 | 7779006519182000001 | 7779006533727400001 | 7779006015521400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerReports\\LOG\_20260921\_0100.trn |
| 302132 | RKF-SQL02 | BillingGP | I | 2026-09-21 01:00:34 | 2026-09-21 01:00:53 | 7508.3 | 2124.4 | 5586000714735200001 | 5586000714880200001 | 5586000714735200001 | 5586000183387900001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\DIFF\_20260921\_0100.bak |
| 302133 | RKF-SQL02 | Workforce | I | 2026-09-21 01:00:57 | 2026-09-21 01:01:02 | 2087.2 | 696.4 | 6317003043226400001 | 6317003043234900001 | 6317003043226400001 | 6317002536221400001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\Workforce\\DIFF\_20260921\_0100.bak |
| 302134 | RKF-SQL02 | DocVault | I | 2026-09-21 01:01:06 | 2026-09-21 01:01:39 | 12873.1 | 11062.8 | 7048007428135000001 | 7048007428470900001 | 7048007428135000001 | 7048006886012900001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DocVault\\DIFF\_20260921\_0101.bak |
| 302135 | RKF-SQL02 | DealerReports | I | 2026-09-21 01:01:43 | 2026-09-21 01:03:06 | 32563.6 | 8070.4 | 7779006534119300001 | 7779006534454700001 | 7779006534119300001 | 7779006015521400001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerReports\\DIFF\_20260921\_0101.bak |
| 418843 | RKF-SQL01 | AccountMaster | I | 2026-09-21 01:06:34 | 2026-09-21 01:07:19 | 13734.7 | 4125.1 | 1931004623513700001 | 1931004627522700001 | 1931004623513700001 | 1931003842543900001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\DIFF\_20260921\_0106.bak |
| 418844 | RKF-SQL01 | ReceiverGateway | I | 2026-09-21 01:07:23 | 2026-09-21 01:09:11 | 32451.8 | 12768.2 | 2662009644532400001 | 2662009670773100001 | 2662009644532400001 | 2662008366345600001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\DIFF\_20260921\_0107.bak |
| 418845 | RKF-SQL01 | VoiceLog | I | 2026-09-21 01:09:15 | 2026-09-21 01:10:50 | 28546.5 | 27619.5 | 3393001586321900001 | 3393001597093500001 | 3393001586321900001 | 3393000710468900001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\VoiceLog\\DIFF\_20260921\_0109.bak |
| 418846 | RKF-SQL01 | SignalHistory | I | 2026-09-21 01:10:54 | 2026-09-21 01:12:55 | 36519.9 | 10993.4 | 4124009306307300001 | 4124009318911400001 | 4124009306307300001 | 4124008269432300001 | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalHistory\\DIFF\_20260921\_0110.bak |
| 418847 | RKF-SQL01 | SignalCore | L | 2026-09-21 01:15:02 | 2026-09-21 01:15:16 | 3442.9 | 1347.1 | 1200010018571800001 | 1200010711034600001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0115.trn |
| 418848 | RKF-SQL01 | AccountMaster | L | 2026-09-21 01:15:03 | 2026-09-21 01:15:04 | 397.1 | 153.1 | 1931004588680000001 | 1931004668859900001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0115.trn |
| 418849 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 01:15:04 | 2026-09-21 01:15:08 | 1079.9 | 444.8 | 2662009537868800001 | 2662009756541200001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0115.trn |
| 418850 | RKF-SQL01 | SignalCore | L | 2026-09-21 01:30:02 | 2026-09-21 01:30:16 | 3430.8 | 1401.6 | 1200010711034600001 | 1200011403497400001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0130.trn |
| 302136 | RKF-SQL02 | DealerPortal | L | 2026-09-21 01:30:02 | 2026-09-21 01:30:03 | 107.8 | 43.9 | 4855006463030000001 | 4855006484404000001 | 4855005914647500001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\LOG\_20260921\_0130.trn |
| 418851 | RKF-SQL01 | AccountMaster | L | 2026-09-21 01:30:03 | 2026-09-21 01:30:04 | 398.3 | 158.4 | 1931004668859900001 | 1931004749039800001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0130.trn |
| 302137 | RKF-SQL02 | BillingGP | L | 2026-09-21 01:30:03 | 2026-09-21 01:30:04 | 68.3 | 28.2 | 5586000714498500001 | 5586000728239000001 | 5586000183387900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\LOG\_20260921\_0130.trn |
| 418852 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 01:30:04 | 2026-09-21 01:30:08 | 1086.2 | 421.0 | 2662009756541200001 | 2662009975213700001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0130.trn |
| 302138 | RKF-SQL02 | Workforce | L | 2026-09-21 01:30:04 | 2026-09-21 01:30:05 | 15.1 | 6.0 | 6317003043136500001 | 6317003046190000001 | 6317002536221400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\Workforce\\LOG\_20260921\_0130.trn |
| 418853 | RKF-SQL01 | SignalCore | L | 2026-09-21 01:45:02 | 2026-09-21 01:45:16 | 3435.3 | 1346.8 | 1200011403497400001 | 1200012095960200001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0145.trn |
| 418854 | RKF-SQL01 | AccountMaster | L | 2026-09-21 01:45:03 | 2026-09-21 01:45:04 | 397.7 | 162.8 | 1931004749039800001 | 1931004829219700001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0145.trn |
| 418855 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 01:45:04 | 2026-09-21 01:45:08 | 1100.1 | 437.3 | 2662009975213700001 | 2662010193886200001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0145.trn |
| 418856 | RKF-SQL01 | SignalCore | L | 2026-09-21 02:00:02 | 2026-09-21 02:00:16 | 3435.0 | 1369.5 | 1200012095960200001 | 1200012788599700001 | 1200007393620400001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\SignalCore\\LOG\_20260921\_0200.trn |
| 302139 | RKF-SQL02 | DealerPortal | L | 2026-09-21 02:00:02 | 2026-09-21 02:00:03 | 106.3 | 43.5 | 4855006484404000001 | 4855006505778100001 | 4855005914647500001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\DealerPortal\\LOG\_20260921\_0200.trn |
| 418857 | RKF-SQL01 | AccountMaster | L | 2026-09-21 02:00:03 | 2026-09-21 02:00:04 | 398.3 | 155.1 | 1931004829219700001 | 1931004909430300001 | 1931003842543900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\AccountMaster\\LOG\_20260921\_0200.trn |
| 302140 | RKF-SQL02 | BillingGP | L | 2026-09-21 02:00:03 | 2026-09-21 02:00:04 | 68.8 | 27.9 | 5586000728239000001 | 5586000741979500001 | 5586000183387900001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\BillingGP\\LOG\_20260921\_0200.trn |
| 418858 | RKF-SQL01 | ReceiverGateway | L | 2026-09-21 02:00:04 | 2026-09-21 02:00:08 | 1104.3 | 452.8 | 2662010193886200001 | 2662010412670300001 | 2662008366345600001 |   | 0 | 0 | SINCENTRAL\\svc\_sqlagent | \\\\rkf-repo1\\sqlbak\\ReceiverGateway\\LOG\_20260921\_0200.trn |

… (11,655 more rows in the original file)

## perf\_hourly\_2026-09-21\_to\_10-11.csv

[Open the file](inputs/perf_hourly_2026-09-21_to_10-11.csv) · CSV table, 79 KB

| sample\_hour | replica | role\_ag\_signal | role\_ag\_biz | pool\_mbps | backup\_mbps | log\_write\_ms | cpu\_pct | signals\_per\_min | ack\_p95\_ms | ack\_max\_ms | send\_lag\_min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-21 00:00 | RKF-SQL01 | P | S | 849 | 0 | 2.3 | 45 | 1549 | 382 | 668 |   |
| 2026-09-21 00:00 | RKF-SQL02 | S | P | 329 | 0 | 1.9 | 30 |   |   |   |   |
| 2026-09-21 00:00 | BEL-SQL03 | S | S | 178 | 0 | 1.9 | 22 |   |   |   | 5.0 |
| 2026-09-21 01:00 | RKF-SQL01 | P | S | 1177 | 299 | 93.3 | 53 | 2332 | 4486 | 6820 |   |
| 2026-09-21 01:00 | RKF-SQL02 | S | P | 383 | 0 | 2.0 | 30 |   |   |   |   |
| 2026-09-21 01:00 | BEL-SQL03 | S | S | 196 | 0 | 1.7 | 21 |   |   |   | 9.9 |
| 2026-09-21 02:00 | RKF-SQL01 | P | S | 880 | 0 | 2.3 | 50 | 2556 | 445 | 703 |   |
| 2026-09-21 02:00 | RKF-SQL02 | S | P | 399 | 0 | 2.1 | 31 |   |   |   |   |
| 2026-09-21 02:00 | BEL-SQL03 | S | S | 202 | 0 | 1.9 | 22 |   |   |   | 9.9 |
| 2026-09-21 03:00 | RKF-SQL01 | P | S | 878 | 0 | 2.2 | 48 | 2514 | 454 | 11414 |   |
| 2026-09-21 03:00 | RKF-SQL02 | S | P | 384 | 0 | 2.1 | 29 |   |   |   |   |
| 2026-09-21 03:00 | BEL-SQL03 | S | S | 195 | 0 | 1.8 | 21 |   |   |   | 10.5 |
| 2026-09-21 04:00 | RKF-SQL01 | P | S | 854 | 0 | 2.3 | 44 | 1692 | 402 | 8206 |   |
| 2026-09-21 04:00 | RKF-SQL02 | S | P | 325 | 0 | 2.0 | 28 |   |   |   |   |
| 2026-09-21 04:00 | BEL-SQL03 | S | S | 286 | 0 | 2.0 | 22 |   |   |   | 4.3 |
| 2026-09-21 05:00 | RKF-SQL01 | P | S | 822 | 0 | 2.2 | 37 | 1156 | 366 | 709 |   |
| 2026-09-21 05:00 | RKF-SQL02 | S | P | 270 | 0 | 1.8 | 29 |   |   |   |   |
| 2026-09-21 05:00 | BEL-SQL03 | S | S | 275 | 0 | 2.0 | 21 |   |   |   | 1.6 |
| 2026-09-21 06:00 | RKF-SQL01 | P | S | 833 | 0 | 2.3 | 43 | 1265 | 370 | 709 |   |
| 2026-09-21 06:00 | RKF-SQL02 | S | P | 335 | 0 | 2.0 | 30 |   |   |   |   |
| 2026-09-21 06:00 | BEL-SQL03 | S | S | 321 | 0 | 2.0 | 21 |   |   |   | 1.2 |
| 2026-09-21 07:00 | RKF-SQL01 | P | S | 846 | 0 | 2.3 | 43 | 1410 | 388 | 583 |   |
| 2026-09-21 07:00 | RKF-SQL02 | S | P | 387 | 0 | 2.1 | 29 |   |   |   |   |
| 2026-09-21 07:00 | BEL-SQL03 | S | S | 328 | 0 | 2.1 | 20 |   |   |   | 1.2 |
| 2026-09-21 08:00 | RKF-SQL01 | P | S | 858 | 0 | 2.3 | 43 | 1137 | 377 | 588 |   |
| 2026-09-21 08:00 | RKF-SQL02 | S | P | 428 | 0 | 2.1 | 27 |   |   |   |   |
| 2026-09-21 08:00 | BEL-SQL03 | S | S | 338 | 0 | 2.0 | 23 |   |   |   | 1.2 |
| 2026-09-21 09:00 | RKF-SQL01 | P | S | 863 | 0 | 2.2 | 40 | 952 | 351 | 724 |   |
| 2026-09-21 09:00 | RKF-SQL02 | S | P | 446 | 0 | 2.1 | 30 |   |   |   |   |
| 2026-09-21 09:00 | BEL-SQL03 | S | S | 346 | 0 | 2.0 | 19 |   |   |   | 1.2 |
| 2026-09-21 10:00 | RKF-SQL01 | P | S | 848 | 0 | 2.3 | 38 | 896 | 342 | 552 |   |
| 2026-09-21 10:00 | RKF-SQL02 | S | P | 442 | 0 | 2.0 | 26 |   |   |   |   |
| 2026-09-21 10:00 | BEL-SQL03 | S | S | 338 | 0 | 2.0 | 22 |   |   |   | 1.2 |
| 2026-09-21 11:00 | RKF-SQL01 | P | S | 858 | 0 | 2.2 | 40 | 886 | 361 | 558 |   |
| 2026-09-21 11:00 | RKF-SQL02 | S | P | 428 | 0 | 2.1 | 30 |   |   |   |   |
| 2026-09-21 11:00 | BEL-SQL03 | S | S | 333 | 0 | 2.0 | 21 |   |   |   | 1.2 |
| 2026-09-21 12:00 | RKF-SQL01 | P | S | 860 | 0 | 2.2 | 41 | 918 | 354 | 548 |   |
| 2026-09-21 12:00 | RKF-SQL02 | S | P | 406 | 0 | 2.2 | 28 |   |   |   |   |
| 2026-09-21 12:00 | BEL-SQL03 | S | S | 329 | 0 | 2.1 | 22 |   |   |   | 1.2 |
| 2026-09-21 13:00 | RKF-SQL01 | P | S | 862 | 0 | 2.2 | 41 | 908 | 346 | 658 |   |
| 2026-09-21 13:00 | RKF-SQL02 | S | P | 440 | 0 | 2.1 | 26 |   |   |   |   |
| 2026-09-21 13:00 | BEL-SQL03 | S | S | 334 | 0 | 2.2 | 23 |   |   |   | 1.0 |
| 2026-09-21 14:00 | RKF-SQL01 | P | S | 852 | 0 | 2.3 | 37 | 905 | 370 | 743 |   |
| 2026-09-21 14:00 | RKF-SQL02 | S | P | 434 | 0 | 2.2 | 28 |   |   |   |   |
| 2026-09-21 14:00 | BEL-SQL03 | S | S | 339 | 0 | 2.0 | 22 |   |   |   | 1.4 |
| 2026-09-21 15:00 | RKF-SQL01 | P | S | 852 | 0 | 2.3 | 40 | 925 | 350 | 615 |   |
| 2026-09-21 15:00 | RKF-SQL02 | S | P | 428 | 0 | 2.0 | 31 |   |   |   |   |
| 2026-09-21 15:00 | BEL-SQL03 | S | S | 336 | 0 | 2.1 | 23 |   |   |   | 1.5 |
| 2026-09-21 16:00 | RKF-SQL01 | P | S | 856 | 0 | 2.3 | 39 | 1165 | 376 | 744 |   |
| 2026-09-21 16:00 | RKF-SQL02 | S | P | 421 | 0 | 2.0 | 28 |   |   |   |   |
| 2026-09-21 16:00 | BEL-SQL03 | S | S | 326 | 0 | 2.1 | 22 |   |   |   | 1.3 |
| 2026-09-21 17:00 | RKF-SQL01 | P | S | 867 | 0 | 2.4 | 43 | 1634 | 396 | 695 |   |
| 2026-09-21 17:00 | RKF-SQL02 | S | P | 445 | 0 | 2.0 | 28 |   |   |   |   |
| 2026-09-21 17:00 | BEL-SQL03 | S | S | 317 | 0 | 2.0 | 23 |   |   |   | 1.0 |
| 2026-09-21 18:00 | RKF-SQL01 | P | S | 865 | 0 | 2.2 | 46 | 1730 | 404 | 716 |   |
| 2026-09-21 18:00 | RKF-SQL02 | S | P | 435 | 0 | 2.1 | 27 |   |   |   |   |
| 2026-09-21 18:00 | BEL-SQL03 | S | S | 312 | 0 | 2.0 | 21 |   |   |   | 1.6 |
| 2026-09-21 19:00 | RKF-SQL01 | P | S | 849 | 0 | 2.3 | 43 | 1521 | 385 | 693 |   |
| 2026-09-21 19:00 | RKF-SQL02 | S | P | 380 | 0 | 2.1 | 29 |   |   |   |   |

… (1,453 more rows in the original file)

## platform\_inventory\_2026-10.xlsx

[Open the file](inputs/platform_inventory_2026-10.xlsx) · Excel workbook, 12 KB

**Sheet: Replicas**

| All three are VMs, fully core-licensed. A. Foster, checked 2026-10-12 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Server | Site | Normal role | Commit mode | Failover | vCPU / RAM | Array | SQL Server | Notes |
| RKF-SQL01 | Rockford ops center | Primary AG\_SIGNAL; secondary AG\_BIZ | Synchronous | Automatic (with RKF-SQL02) | 32 / 512 GB | ARR-1 | 2022 Enterprise CU21 | Carries the receivers and the operator boards |
| RKF-SQL02 | Rockford ops center | Primary AG\_BIZ; secondary AG\_SIGNAL | Synchronous | Automatic (with RKF-SQL01) | 32 / 512 GB | ARR-2 | 2022 Enterprise CU21 | Carries billing, portal, documents, SSIS |
| BEL-SQL03 | Belvidere recovery site | Secondary for both groups, readable | Asynchronous | Manual | 24 / 384 GB | ARR-3 | 2022 Enterprise CU21 | Dealer reports read from here 06:00-20:00 |

**Sheet: Databases**

| Used GB as of 2026-10-11. None use TDE. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Database | Availability group | Class (DBSTD-014) | Used GB | Allocated GB | Recovery model | What it is | Notes |
| SignalCore | AG\_SIGNAL | S | 1480 | 1760 | FULL | Live signals, dispatch actions, zones |   |
| AccountMaster | AG\_SIGNAL | S | 340 | 420 | FULL | Subscriber accounts, call lists, passcodes |   |
| ReceiverGateway | AG\_SIGNAL | S | 45 | 120 | FULL | Receiver intake queue, high churn |   |
| VoiceLog | AG\_SIGNAL | C | 2300 | 2550 | FULL | Operator call audio (stored in the database) |   |
| SignalHistory | AG\_SIGNAL | C | 3900 | 4300 | FULL | Closed signals, 2019 to date |   |
| DealerPortal | AG\_BIZ | B | 260 | 330 | FULL | Dealer web portal |   |
| BillingGP | AG\_BIZ | B | 210 | 280 | FULL | Billing and GL |   |
| Workforce | AG\_BIZ | B | 35 | 60 | FULL | Operator scheduling |   |
| DocVault | AG\_BIZ | C | 1150 | 1300 | FULL | Contracts, permits, scanned certificates |   |
| DealerReports | AG\_BIZ | D | 620 | 800 | FULL | Report mart, can be rebuilt from ETL in about a day |   |
| MapCache | none, RKF-SQL01 only | D | 6 | 10 | SIMPLE | Map tiles for dispatch | Re-downloads from vendor in about a day |
| SSISDB | none, RKF-SQL02 only |   | 14 | 20 | SIMPLE | SSIS catalog: report ETL, billing import packages |   |
| DBAdmin | each server has its own |   | 1 | 2 | SIMPLE | Backup procedure and job helpers |   |
| master, model, msdb | each server has its own |   | 3 | 5 |   | Logins, Agent jobs, linked servers, history |   |

**Sheet: Storage**

| Array | Server | Disks | Nameplate | Notes |
|---|---|---|---|---|
| ARR-1 | RKF-SQL01 | All-flash, dedicated | 1,600 MB/s sequential read | Installed 2024 |
| ARR-2 | RKF-SQL02 | Hybrid: 7.2K disk, RAID-6, SSD read cache, dedicated | 1,100 MB/s sequential read | Installed 2019. Data and log LUNs come out of one pool. Replacement asked for in FY28 |
| ARR-3 | BEL-SQL03 | Hybrid: 7.2K disk, RAID-6, dedicated | 750 MB/s sequential read | Moved from Rockford in 2024 |

**Sheet: Repositories and network**

| Item | Value | Notes |
|---|---|---|
| rkf-repo1, Rockford | 64 TB usable | 43.6 TB used 2026-10-12. Immutable for 35 days, then purge runs per file |
| bel-repo1, Belvidere | 72 TB usable | 44.1 TB used 2026-10-12. Same settings |
| Repository growth | none budgeted before FY28 | T. Stevens, August budget meeting |
| WAN circuit Rockford to Belvidere | 300 Mbps | Shared: phones, VPN, replication, backup copies |
| WAN class: AG replication | 120 Mbps guaranteed | Cannot borrow from other classes |
| WAN class: backup copy | 160 Mbps, all hours | Total for both directions, works out to 20 MB/s. Files go as they sit on disk, the copier does not compress further |
| Repository copy job | Continuous, oldest file first | Copies every new file to the other site |
| Backup file paths | \\\\rkf-repo1\\sqlbak and \\\\bel-repo1\\sqlbak | All three service accounts can write to both |

**Sheet: Scheduled jobs**

| Job | Server | Schedule (local time) | Usual length | Owner | Notes |
|---|---|---|---|---|---|
| BKP-FULL-SIGNAL | RKF-SQL01 | Sun 01:00 (SignalHistory Sat 01:00) | about 2 h | Hector Griffin | Boards go to manual mode 01:00-03:00 both nights |
| BKP-FULL-BIZ | RKF-SQL02 | Sun 01:00 | about 1 h | Hector Griffin |   |
| BKP-DIFF | RKF-SQL01, RKF-SQL02 | Other nights 01:00 | 15 min | Hector Griffin |   |
| BKP-LOG | RKF-SQL01, RKF-SQL02 | Every 15 / 30 / 60 min by database | seconds | Hector Griffin | See backup\_jobs\_current.sql |
| BKP-SYSTEM | RKF-SQL01 | Daily 00:30 | 1 min | Hector Griffin | master, msdb |
| SC-INDEX-MAINT | RKF-SQL01 (current primary) | Tue and Thu 21:00 | about 2 h each | Hector Griffin | Online rebuild. Set A on Tuesday, set B on Thursday, each set needs doing once a week, any day |
| BILL-MONTHLY | RKF-SQL02 (current primary) | 1st of the month 20:00 | about 5 h | Cheyenne Cooper | Statement file has to be at the printer by 07:00 on the 2nd |
| RPT-ETL | reads BEL-SQL03, loads RKF-SQL02 | Daily 04:00 | about 2 h | Samantha Castro | Dealers expect fresh numbers by 06:30 |
| CHECKDB-WEEKLY | BEL-SQL03 | Sun 06:00 | about 5 h | Hector Griffin | All AG databases |
| IMG-RKF-SQL01, IMG-RKF-SQL02, IMG-BEL-SQL03 | VM host | see image\_backup\_jobs.json |   | Andre Foster | Server images |
| Patching | all | Third Wednesday, overnight | 2-3 h | Andre Foster | AG\_SIGNAL and AG\_BIZ are moved off each Rockford server in turn. Roles sometimes stay swapped for a day or two |

**Sheet: Perf export columns**

| Column | Meaning |
|---|---|
| pool\_mbps | Back-end traffic on that server's array, all sources, including RAID overhead. 95th percentile of one-minute samples in the hour |
| backup\_mbps | The part of pool\_mbps that is SQL backup reads, for hours with more than 3 minutes of backup |
| log\_write\_ms | Average transaction log write on that server |
| role\_ag\_signal, role\_ag\_biz | P primary, S secondary at the end of the hour |
| signals\_per\_min | Signals received, hourly average |
| ack\_p95\_ms, ack\_max\_ms | Time from signal arriving to acknowledgement sent. Reported on the AG\_SIGNAL primary. Blank while boards are in manual mode |
| send\_lag\_min | Minutes BEL-SQL03 is behind, worst of the hour |

## restore\_drill\_RD-2026-2.pdf

[Open the file](inputs/restore_drill_RD-2026-2.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Restore drill report, June 10-11, 2026
Sinnissippi Central Monitoring  |  Drill RD-2026-2  |  Run by Hector Griffin, observed by Judith Lawson
Scope
Quarterly drill under DBSTD-014 section 7. Databases were restored one at a time to the spare volume on
RKF-SQL01 hardware with the boards running on RKF-SQL02. For SignalCore and AccountMaster we used
copy-only fulls taken for the drill the evening before; DealerPortal used the regular Sunday full. Each was then
rolled forward with logs to a chosen minute. Differentials were not used.
Scenario 1: SignalCore, from rkf-repo1
Step
Start
End
Amount
Remarks
Decision to restore, people on the
bridge
Wed 13:02
13:17
Find files, read headers, build
restore list
13:17
13:25
Script worked
Restore full WITH NORECOVERY
13:25
15:29
1,452 GB of data
8 files. Limit was the repository, not the array
Restore logs
15:29
16:30
168 GB of log
Single-threaded, about what we expected
Tail, recovery, orphan check, first
board connected
16:30
16:42
Total 3 h 40 min against the 4 h limit. Passed.
Scenario 2: DealerPortal, from rkf-repo1
Step
Minutes
Amount
Fixed steps (decision, files, recovery)
34
Restore full
21
246 GB of data
Restore logs
16
44 GB of log
Total 1 h 11 min against 8 h. Passed.
Scenario 3: AccountMaster, from the Belvidere copy
Step
Minutes
Amount
Fixed steps
35
Pull backup file over the WAN to Rockford
82
98 GB file
Restore full
28
328 GB of data
Pull and restore logs
17
16 GB of log
Total 2 h 42 min against 4 h. Passed. The copy class was otherwise idle during the test.
Remarks
1. All three restores were checked with DBCC CHECKDB afterwards, clean. CHECKDB time is not counted.
2. Scenario 1 was rolled forward to Wednesday 11:45. The log chain was complete from the full onward.
3. Restoring from both repositories at once was not tested.
4. Next drill due in September, moved to November because of staffing.

--- page 2 of 2 ---
Filed 2026-06-15. J. Lawson, Compliance
```
