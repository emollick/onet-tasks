# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_Control\_Test\_2026-Q1.xlsx

[Open the file](inputs/BAS_Control_Test_2026-Q1.xlsx) · Excel workbook, 17 KB

**Sheet: Cover**

| Quarterly Control Test: BAS platform |   |   |   |
|---|---|---|---|
| Organization | Northeast Ohio Allied Trades Benefit Funds, Cleveland, OH |   |   |
| System | BAS (Benefit Administration System): contributions, eligibility, claims, pension |   |   |
| Test | 2026-Q1 |   |   |
| Test period | 12/01/2025 through 02/28/2026 |   |   |
| Point-in-time evidence as of | 03/02/2026 |   |   |
| Standard tested against | IS-07 BAS Platform Security and Processing Standard, rev 5 |   |   |
| Tested by |   |   |   |
| Date completed |   |   |   |
| Reviewed by | Gloria Elliott, Information Security Manager |   |   |
| Overall conclusion |   |   |   |
| Server | Role | Operating system | Exposure |
| BASAPP01 | Application and employer portal back end | Windows Server 2022 | Internal |
| BASBAT01 | Batch scheduler and interface processing | Windows Server 2022 | Internal |
| BASDB01 | SQL Server 2019 database | Windows Server 2019 | Internal |
| BASRPT01 | Reporting (SSRS) | Windows Server 2016 | Internal |
| BASFTP01 | SFTP gateway for partner files | Red Hat Enterprise Linux 9 | Internet-facing |
| Control owner | Title | Controls |   |
| Alan Scott | IT Operations Manager | Servers, backup, updates, configuration |   |
| Edward Jones | Batch Operations Lead | Batch schedule, run log, batch tickets |   |
| Brittany Lawrence | Contributions Manager | Contribution and lockbox interfaces, rejects |   |
| Cynthia Santos | Claims Director | Claims interfaces, rejects, claim payments |   |
| Tuan Rivera | Security Engineer | SIEM, alert rules, malware protection |   |

**Sheet: Test Plan**

| Test plan |   |   |   |   |
|---|---|---|---|---|
| Full population for every test. No sampling. |   |   |   |   |
| Test ID | IS-07 ref | Control | Procedure | Passes if |
| BAT-01 | 3.1 | Scheduled batch jobs run, finish on time and run in order. | Build the list of expected runs from the schedule and holiday list. Match every one to the run log. Confirm a good completion by the deadline and that no job started before its predecessors had completed. | Every expected run has a completion with return code 0 or 4 by its deadline (reruns count). No job starts before its predecessors complete. |
| BAT-02 | 3.2 | Failed and missed jobs are ticketed. | For every scheduled run that failed or did not run, find the incident ticket and compare the open time. | Ticket opened by 10:00 on the next business day after the batch date, with the cause recorded at closing. |
| INT-01 | 4.1 | Inbound files load completely. | For every load, compare trailer records and dollars to loaded plus rejected. | Records and dollars agree on every load. |
| INT-02 | 4.2 | No file is loaded twice. | Check all loads for repeated file name, hash or totals. | Each file is loaded once, or the repeat is reversed and ticketed. |
| INT-03 | 4.3 | Rejected records are cleared promptly. | For every load with rejects, count business days from batch date to cleared date. For items not cleared, age to 03/02/2026. | Cleared within 5 business days. |
| BKP-01 | 5.1, 5.2 | Every BAS server is backed up nightly and copied offsite. | Check all five servers for every night in the period. Measure offsite copy time from the end of the backup. | Good backup each night (Success, or Warning with Verify OK), or a good rerun within 24 hours of scheduled start. Offsite copy complete within 24 hours. |
| BKP-02 | 5.3 | Backups restore completely and intact. | Compare the restored manifest to the source manifest, and table row counts. Review the database check. | Every file that existed at the restore point is restored. Hashes agree for files not changed since the restore point. Row counts agree. No database errors. |
| BKP-03 | 5.4 | BAS can be recovered in the time allowed. | Measure restore start to usable system, and restore point to assumed outage. | Recovery time 8 hours or less. Data loss 24 hours or less. |
| CFG-01 | 6 | Servers are configured to the hardening standard. | Compare every captured setting, except Area = Malware, to IS-07 section 6. Check deviations against the approved exceptions. | Setting meets the standard, or an approved exception is in force on 03/02/2026. |
| MAL-01 | 7 | Malware protection is running and current. | Check the Area = Malware settings on all five servers. | Real-time protection on. Definitions no more than 3 days old at capture. |
| PAT-01 | 8 | Security updates are installed on time. | For every update on the list, measure days from release to install, or to 03/02/2026 if not installed. | Installed within the IS-07 section 8 limit. Not installed is acceptable only if the limit has not yet passed. |
| LOG-01 | 9.1 | All BAS servers send events to the SIEM every day. | Check daily event counts for all five servers for every day in the period. | No day with zero events. |
| LOG-02 | 9.2 | Attack and tamper events raise alerts. | Review the detection test results. | Alert within 15 minutes and acknowledged within 60 minutes of the alert, for every test event. |

**Sheet: Results**

| Results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Conclusion: Effective = no exceptions. Effective with exceptions = isolated exceptions, the control otherwise worked. Not effective = cannot be relied on as it stands. |   |   |   |   |   |   |   |
| Test ID | Control | Population and number tested | Number of exceptions | Conclusion | Work done and basis for conclusion | Evidence file(s) | Finding no.(s) |
| BAT-01 | Scheduled batch jobs run, finish on time and run in order. |   |   |   |   |   |   |
| BAT-02 | Failed and missed jobs are ticketed. |   |   |   |   |   |   |
| INT-01 | Inbound files load completely. |   |   |   |   |   |   |
| INT-02 | No file is loaded twice. |   |   |   |   |   |   |
| INT-03 | Rejected records are cleared promptly. |   |   |   |   |   |   |
| BKP-01 | Every BAS server is backed up nightly and copied offsite. |   |   |   |   |   |   |
| BKP-02 | Backups restore completely and intact. |   |   |   |   |   |   |
| BKP-03 | BAS can be recovered in the time allowed. |   |   |   |   |   |   |
| CFG-01 | Servers are configured to the hardening standard. |   |   |   |   |   |   |
| MAL-01 | Malware protection is running and current. |   |   |   |   |   |   |
| PAT-01 | Security updates are installed on time. |   |   |   |   |   |   |
| LOG-01 | All BAS servers send events to the SIEM every day. |   |   |   |   |   |   |
| LOG-02 | Attack and tamper events raise alerts. |   |   |   |   |   |   |

**Sheet: Exceptions**

| Exception log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per exception. Consecutive days with one cause may share a line if the dates and count are given. |   |   |   |   |   |   |   |
| No. | Test ID | Date(s) | Server, job, file or ticket | What was found | Required | Evidence reference | Finding no. |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Group exceptions that share a cause. Rate on the Rating Scale tab. Numbering continues from F-2026-01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Title | Test ID(s) | Condition | Cause (say if not known) | Risk to the Funds | Likelihood (1-5) | Impact (1-5) | Score | Rating | Recommended action | Owner | Due date |

**Sheet: Prior Findings**

| Open findings from the 2025-Q4 test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Retest each from this quarter's results. Status: Closed, Open, or Overdue. |   |   |   |   |   |   |   |   |
| Finding no. | Test ID | Finding | Rating | Agreed action | Owner | Due date | Retest result this quarter | Status |
| F-2025-11 | BAT-02 | 4 of 9 failed batch jobs had no incident ticket. | Moderate | Batch Operations to check the run log every morning and ticket every failure. | Edward Jones | 2026-01-31 |   |   |
| F-2025-12 | INT-03 | 9 of 37 loads with rejects took more than 5 business days to clear. | Moderate | Weekly reject queue review by Contributions and Claims. | Brittany Lawrence | 2025-12-31 |   |   |
| F-2025-13 | PAT-01 | 2 of 5 updates on BASDB01 were installed late. | High | Add a Sunday maintenance window for BASDB01. | Alan Scott | 2025-12-31 |   |   |
| F-2025-14 | CFG-01 | TLS 1.0 enabled on BASRPT01 for an old report client. Exception EX-2025-02 granted to allow time to replace it. | Moderate | Replace the client and turn TLS 1.0 off. | Alan Scott | 2026-01-31 |   |   |

**Sheet: Approved Exceptions**

| Approved exceptions to IS-07 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Exception no. | Server | Requirement | Deviation allowed | Reason | Compensating control | Approved by | Approved | Expires |
| EX-2024-07 | BASAPP01 | 6.4 SMB signing | Signing not required | Old document scanner | Scanner replaced 08/2025, exception closed | Gloria Elliott | 2024-09-16 | 2025-09-15 |
| EX-2025-02 | BASRPT01 | 6.1 TLS versions | TLS 1.0 enabled | Old report client used by Pension | Internal network only | Gloria Elliott | 2025-10-20 | 2026-01-31 |
| EX-2025-03 | BASFTP01 | 6.2 SSH ciphers | aes128-cbc offered | Lakeshore Commerce Bank lockbox client does not support newer ciphers | Files are PGP encrypted before transfer | Gloria Elliott | 2025-12-08 | 2026-06-30 |

**Sheet: Rating Scale**

| Rating scale |   |   |
|---|---|---|
| Score = likelihood x impact |   |   |
| Level | Likelihood over the next 12 months | Impact on the Funds |
| 5 | Almost certain. Happening now or every quarter. | Benefits or pensions stop for more than 3 days, or health data of more than 500 people is exposed |
| 4 | Likely. Has happened in the last year and nothing has changed. | Benefits stop for 1 to 3 days, unrecoverable loss of data, or an error over \$250,000 |
| 3 | Possible. Conditions are in place for it. | Wrong payments or balances needing rework, up to \$250,000, or one control lost that others depend on |
| 2 | Unlikely. Would need several things to go wrong. | Limited rework inside one department |
| 1 | Rare. | No noticeable effect |
| Rating | Score | Fix within, from report date |
| Critical | 20 to 25 | 15 days. Tell the Information Security Manager the same day. |
| High | 12 to 19 | 30 days |
| Moderate | 6 to 11 | 90 days |
| Low | 1 to 5 | 180 days |

## BAS\_backup\_and\_restore\_evidence.xlsx

[Open the file](inputs/BAS_backup_and_restore_evidence.xlsx) · Excel workbook, 42 KB

**Sheet: Job history**

| Job ID | Server | Type | Scheduled start | Started | Ended | Status | Size GB | Verify | Offsite copy completed | Message |
|---|---|---|---|---|---|---|---|---|---|---|
| 903312 | BASDB01 | Incremental | 2025-12-01 00:30 | 2025-12-01 00:30 | 2025-12-01 01:24 | Success | 70.9 | OK | 2025-12-01 04:44 |   |
| 903313 | BASBAT01 | Incremental | 2025-12-01 01:30 | 2025-12-01 01:30 | 2025-12-01 01:53 | Success | 5.2 | OK | 2025-12-01 05:51 |   |
| 903314 | BASAPP01 | Incremental | 2025-12-01 02:00 | 2025-12-01 02:00 | 2025-12-01 02:17 | Success | 7.8 | OK | 2025-12-01 04:52 |   |
| 903315 | BASRPT01 | Incremental | 2025-12-01 02:30 | 2025-12-01 02:30 | 2025-12-01 02:48 | Success | 11.5 | OK | 2025-12-01 04:59 |   |
| 903316 | BASFTP01 | Incremental | 2025-12-01 03:00 | 2025-12-01 03:00 | 2025-12-01 03:05 | Success | 1.5 | OK | 2025-12-01 09:52 |   |
| 903317 | BASDB01 | Incremental | 2025-12-02 00:30 | 2025-12-02 00:30 | 2025-12-02 01:19 | Success | 68 | OK | 2025-12-02 04:00 |   |
| 903318 | BASBAT01 | Incremental | 2025-12-02 01:30 | 2025-12-02 01:30 | 2025-12-02 01:52 | Success | 7 | OK | 2025-12-02 08:20 |   |
| 903319 | BASAPP01 | Incremental | 2025-12-02 02:00 | 2025-12-02 02:00 | 2025-12-02 02:27 | Success | 9.2 | OK | 2025-12-02 08:11 |   |
| 903320 | BASRPT01 | Incremental | 2025-12-02 02:30 | 2025-12-02 02:30 | 2025-12-02 03:04 | Success | 10.1 | OK | 2025-12-02 09:46 |   |
| 903321 | BASFTP01 | Incremental | 2025-12-02 03:00 | 2025-12-02 03:00 | 2025-12-02 03:10 | Success | 1.4 | OK | 2025-12-02 05:11 |   |
| 903322 | BASDB01 | Incremental | 2025-12-03 00:30 | 2025-12-03 00:30 | 2025-12-03 01:18 | Success | 55.7 | OK | 2025-12-03 05:52 |   |
| 903323 | BASBAT01 | Incremental | 2025-12-03 01:30 | 2025-12-03 01:30 | 2025-12-03 01:46 | Success | 6.9 | OK | 2025-12-03 07:34 |   |
| 903324 | BASAPP01 | Incremental | 2025-12-03 02:00 | 2025-12-03 02:00 | 2025-12-03 02:17 | Success | 6.7 | OK | 2025-12-03 06:48 |   |
| 903325 | BASRPT01 | Incremental | 2025-12-03 02:30 | 2025-12-03 02:30 | 2025-12-03 02:54 | Success | 11.3 | OK | 2025-12-03 06:01 |   |
| 903326 | BASFTP01 | Incremental | 2025-12-03 03:00 | 2025-12-03 03:00 | 2025-12-03 03:09 | Success | 1.4 | OK | 2025-12-03 06:01 |   |
| 903327 | BASDB01 | Incremental | 2025-12-04 00:30 | 2025-12-04 00:30 | 2025-12-04 01:19 | Success | 79 | OK | 2025-12-04 04:05 |   |
| 903328 | BASBAT01 | Incremental | 2025-12-04 01:30 | 2025-12-04 01:30 | 2025-12-04 01:50 | Success | 5.9 | OK | 2025-12-04 04:28 |   |
| 903329 | BASAPP01 | Incremental | 2025-12-04 02:00 | 2025-12-04 02:00 | 2025-12-04 02:17 | Success | 7.2 | OK | 2025-12-04 07:22 |   |
| 903330 | BASRPT01 | Incremental | 2025-12-04 02:30 | 2025-12-04 02:30 | 2025-12-04 03:01 | Success | 12 | OK | 2025-12-04 06:52 |   |
| 903331 | BASFTP01 | Incremental | 2025-12-04 03:00 | 2025-12-04 03:00 | 2025-12-04 03:08 | Success | 1.3 | OK | 2025-12-04 06:35 |   |
| 903332 | BASDB01 | Incremental | 2025-12-05 00:30 | 2025-12-05 00:30 | 2025-12-05 01:19 | Success | 54.2 | OK | 2025-12-05 06:00 |   |
| 903333 | BASBAT01 | Incremental | 2025-12-05 01:30 | 2025-12-05 01:30 | 2025-12-05 01:50 | Success | 6 | OK | 2025-12-05 08:11 |   |
| 903334 | BASAPP01 | Incremental | 2025-12-05 02:00 | 2025-12-05 02:00 | 2025-12-05 02:20 | Success | 8.1 | OK | 2025-12-05 04:26 |   |
| 903335 | BASRPT01 | Incremental | 2025-12-05 02:30 | 2025-12-05 02:30 | 2025-12-05 03:02 | Success | 11.9 | OK | 2025-12-05 06:17 |   |
| 903336 | BASFTP01 | Incremental | 2025-12-05 03:00 | 2025-12-05 03:00 | 2025-12-05 03:10 | Success | 1.6 | OK | 2025-12-05 09:07 |   |
| 903337 | BASDB01 | Incremental | 2025-12-06 00:30 | 2025-12-06 00:30 | 2025-12-06 01:20 | Success | 63.3 | OK | 2025-12-06 04:54 |   |
| 903338 | BASBAT01 | Incremental | 2025-12-06 01:30 | 2025-12-06 01:30 | 2025-12-06 01:54 | Success | 6.8 | OK | 2025-12-06 08:38 |   |
| 903339 | BASAPP01 | Incremental | 2025-12-06 02:00 | 2025-12-06 02:00 | 2025-12-06 02:26 | Success | 9.2 | OK | 2025-12-06 04:56 |   |
| 903340 | BASRPT01 | Incremental | 2025-12-06 02:30 | 2025-12-06 02:30 | 2025-12-06 02:59 | Success | 8.2 | OK | 2025-12-06 05:58 |   |
| 903341 | BASFTP01 | Incremental | 2025-12-06 03:00 | 2025-12-06 03:00 | 2025-12-06 03:05 | Success | 2 | OK | 2025-12-06 07:29 |   |
| 903342 | BASDB01 | Full | 2025-12-07 00:30 | 2025-12-07 00:30 | 2025-12-07 04:10 | Success | 610 | OK | 2025-12-08 00:16 |   |
| 903343 | BASBAT01 | Full | 2025-12-07 01:30 | 2025-12-07 01:30 | 2025-12-07 02:46 | Success | 118 | OK | 2025-12-07 06:45 |   |
| 903344 | BASAPP01 | Full | 2025-12-07 02:00 | 2025-12-07 02:00 | 2025-12-07 03:23 | Success | 164 | OK | 2025-12-07 09:33 |   |
| 903345 | BASRPT01 | Full | 2025-12-07 02:30 | 2025-12-07 02:30 | 2025-12-07 04:05 | Success | 207 | OK | 2025-12-07 08:44 |   |
| 903346 | BASFTP01 | Full | 2025-12-07 03:00 | 2025-12-07 03:00 | 2025-12-07 03:33 | Success | 41 | OK | 2025-12-07 09:55 |   |
| 903347 | BASDB01 | Incremental | 2025-12-08 00:30 | 2025-12-08 00:30 | 2025-12-08 01:21 | Success | 48.6 | OK | 2025-12-08 07:47 |   |
| 903348 | BASBAT01 | Incremental | 2025-12-08 01:30 | 2025-12-08 01:30 | 2025-12-08 01:54 | Success | 5 | OK | 2025-12-08 04:02 |   |
| 903349 | BASAPP01 | Incremental | 2025-12-08 02:00 | 2025-12-08 02:00 | 2025-12-08 02:26 | Success | 5.8 | OK | 2025-12-08 06:39 |   |
| 903350 | BASRPT01 | Incremental | 2025-12-08 02:30 | 2025-12-08 02:30 | 2025-12-08 02:52 | Success | 7.4 | OK | 2025-12-08 07:59 |   |
| 903351 | BASFTP01 | Incremental | 2025-12-08 03:00 | 2025-12-08 03:00 | 2025-12-08 03:09 | Success | 1.3 | OK | 2025-12-08 05:16 |   |
| 903352 | BASDB01 | Incremental | 2025-12-09 00:30 | 2025-12-09 00:30 | 2025-12-09 01:22 | Success | 55.8 | OK | 2025-12-09 04:21 |   |
| 903353 | BASBAT01 | Incremental | 2025-12-09 01:30 | 2025-12-09 01:30 | 2025-12-09 01:47 | Success | 6.6 | OK | 2025-12-09 05:26 |   |
| 903354 | BASAPP01 | Incremental | 2025-12-09 02:00 | 2025-12-09 02:00 | 2025-12-09 02:25 | Success | 8.1 | OK | 2025-12-09 08:20 |   |
| 903355 | BASRPT01 | Incremental | 2025-12-09 02:30 | 2025-12-09 02:30 | 2025-12-09 02:53 | Success | 8.4 | OK | 2025-12-09 05:33 |   |
| 903356 | BASFTP01 | Incremental | 2025-12-09 03:00 | 2025-12-09 03:00 | 2025-12-09 03:09 | Success | 2 | OK | 2025-12-09 06:10 |   |
| 903357 | BASDB01 | Incremental | 2025-12-10 00:30 | 2025-12-10 00:30 | 2025-12-10 01:28 | Success | 60 | OK | 2025-12-10 05:31 |   |
| 903358 | BASBAT01 | Incremental | 2025-12-10 01:30 | 2025-12-10 01:30 | 2025-12-10 01:48 | Success | 5.5 | OK | 2025-12-10 05:38 |   |
| 903359 | BASAPP01 | Incremental | 2025-12-10 02:00 | 2025-12-10 02:00 | 2025-12-10 02:25 | Success | 6.7 | OK | 2025-12-10 08:01 |   |
| 903360 | BASRPT01 | Incremental | 2025-12-10 02:30 | 2025-12-10 02:30 | 2025-12-10 02:57 | Success | 9.7 | OK | 2025-12-10 06:22 |   |
| 903361 | BASFTP01 | Incremental | 2025-12-10 03:00 | 2025-12-10 03:00 | 2025-12-10 03:11 | Success | 1.8 | OK | 2025-12-10 06:06 |   |
| 903362 | BASDB01 | Incremental | 2025-12-11 00:30 | 2025-12-11 00:30 | 2025-12-11 01:27 | Success | 64.7 | OK | 2025-12-11 07:07 |   |
| 903363 | BASBAT01 | Incremental | 2025-12-11 01:30 | 2025-12-11 01:30 | 2025-12-11 01:48 | Success | 5.1 | OK | 2025-12-11 07:08 |   |
| 903364 | BASAPP01 | Incremental | 2025-12-11 02:00 | 2025-12-11 02:00 | 2025-12-11 02:16 | Success | 7.6 | OK | 2025-12-11 07:41 |   |
| 903365 | BASRPT01 | Incremental | 2025-12-11 02:30 | 2025-12-11 02:30 | 2025-12-11 02:55 | Success | 12.1 | OK | 2025-12-11 05:06 |   |
| 903366 | BASFTP01 | Incremental | 2025-12-11 03:00 | 2025-12-11 03:00 | 2025-12-11 03:10 | Success | 1.8 | OK | 2025-12-11 06:18 |   |
| 903367 | BASDB01 | Incremental | 2025-12-12 00:30 | 2025-12-12 00:30 | 2025-12-12 01:23 | Success | 46.8 | OK | 2025-12-12 05:03 |   |
| 903368 | BASBAT01 | Incremental | 2025-12-12 01:30 | 2025-12-12 01:30 | 2025-12-12 01:54 | Success | 4.4 | OK | 2025-12-12 06:19 |   |
| 903369 | BASAPP01 | Incremental | 2025-12-12 02:00 | 2025-12-12 02:00 | 2025-12-12 02:20 | Success | 6 | OK | 2025-12-12 04:28 |   |
| 903370 | BASRPT01 | Incremental | 2025-12-12 02:30 | 2025-12-12 02:30 | 2025-12-12 02:56 | Warning | 11.2 | OK | 2025-12-12 09:10 | VSS writer retry, completed on second attempt |

… (393 more rows in the original file)

**Sheet: Restore test record**

| Restore test record | BAS platform, Q1 2026 |
|---|---|
| Performed by | Thomas Begay, Systems Administrator |
| Servers restored | BASDB01 (database), BASBAT01 (batch server) |
| Restored to | Isolated lab network, no route to production |
| Assumed outage | 02/20/2026 17:00 |
| Restore point used, BASDB01 | Job 903719, ended 02/20/2026 01:26 (full of 02/15 plus incrementals) |
| Restore point used, BASBAT01 | Job 903720, ended 02/20/2026 01:44 (full of 02/15 plus incrementals) |
| Restore started | 02/21/2026 08:05 |
| BASBAT01 files restored | 02/21/2026 10:12 |
| Database online | 02/21/2026 12:40 |
| DBCC CHECKDB | 0 allocation errors, 0 consistency errors |
| BAS usable: login, member lookup, claim lookup | 02/21/2026 14:50 |
| Source manifest taken | 02/20/2026 17:00, production BASBAT01, D:\\BAS |
| Restored manifest taken | 02/21/2026 10:20, lab BASBAT01, D:\\BAS |
| Backup selection, BASBAT01 | Include C:\\ system state, D:\\BAS. Exclude \*.tmp, D:\\BAS\\Secure |
| Not tested | Batch cycle was not run in the lab (no partner connection) |

**Sheet: Source manifest**

| Path | Bytes | Modified | SHA-256 |
|---|---|---|---|
| D:\\BAS\\Secure\\bank\_ach\_public.asc | 3166 | 2025-03-18 16:51 | 8690a6fae77b797c8131f46895880c1a10ba195e51caedce5f5ec77fe6e4e16b |
| D:\\BAS\\Secure\\funds\_inbound\_private.asc | 6714 | 2025-03-18 14:46 | 73b66ef98997643f547b60899050fbf56791eeee46f59b00781449063afe048e |
| D:\\BAS\\Secure\\keystore\_passphrase.dpapi | 518 | 2025-03-18 12:25 | d9f4179700325ad7bcf0d8cb2ee463820c9832f87fc028d8c81d5d88da90e9aa |
| D:\\BAS\\archive\\2026-02\\CLM837\_202602180040.x12 | 643126 | 2026-02-18 19:55 | 5fc38b28305b22f85157f1d2bb7b1b056b05b9e04354447107c458e70c614e51 |
| D:\\BAS\\archive\\2026-02\\CLM837\_202602191523.x12 | 424747 | 2026-02-19 19:11 | e3f69f5c9f9d426ad1d5a961fcb6b006913cd7d678aebb8732339b17dc94f4e7 |
| D:\\BAS\\archive\\2026-02\\LBX\_4471\_20260218.txt | 827632 | 2026-02-18 19:11 | 374051b0978705f7f3997b1601c6af6d5553b462d76f54eff8509ad2ad2cb011 |
| D:\\BAS\\archive\\2026-02\\LBX\_4471\_20260219.txt | 454032 | 2026-02-19 19:42 | eb8895265e78e274899306e07de20819e168af042150f542df07637fa65d2473 |
| D:\\BAS\\archive\\2026-02\\PORTAL\_CONTR\_20260218.txt | 871177 | 2026-02-18 19:28 | d8eaa5f3444fe08a51eca4fc33576920e959fc536c25a3f1f82ae1d46ce77c61 |
| D:\\BAS\\archive\\2026-02\\PORTAL\_CONTR\_20260219.txt | 398488 | 2026-02-19 19:37 | 04554a262280d9abb48b307db58ec7ebba7715e274e7ab43d4d6a1999afa0c72 |
| D:\\BAS\\bin\\Newtonsoft.Json.dll | 1096066 | 2025-09-14 15:02 | 0f87d37bbacb2b8442bf62f85250303c4c0bdf5f950272578bf52914bb14454d |
| D:\\BAS\\bin\\basach.dll | 2915631 | 2025-09-14 13:11 | 2ef7d8838951921f86c02df603601678c00e542f3369888808d16e02beef8aea |
| D:\\BAS\\bin\\basbatch.exe | 885306 | 2025-09-14 10:55 | d9fd654c5b1d416eee317f8363a37e36fc63dc67efb86128db8cf47a28a3bf52 |
| D:\\BAS\\bin\\bascore.dll | 5778870 | 2025-09-14 15:51 | 6ce5d19104e1170175cfc6515da967f048f3408ff035601586a9afdb8281ca4b |
| D:\\BAS\\bin\\basedi834.dll | 505561 | 2025-09-14 12:20 | 724086949fb262dd16ff3dd5f11ff220208c75a635a9ded71343b6f44af7cac0 |
| D:\\BAS\\bin\\baselig.dll | 1922686 | 2025-09-14 13:51 | e052fe7eae52ccb8aeedf2d347a6a8d110c04d8b0e56debd83f86283585f4e25 |
| D:\\BAS\\bin\\baslog.dll | 6845131 | 2025-09-14 15:18 | adbb0a2a0359294d1ecbd2d61b60c705b87bdb0ad71a390d3ed1937918fac066 |
| D:\\BAS\\bin\\baspost.dll | 2030381 | 2025-09-14 11:45 | 5d37112ff6901572039fda2c717acb04e394a86a13f95f047d9c6369aa597f46 |
| D:\\BAS\\bin\\basx12.dll | 1498011 | 2025-09-14 13:12 | 7b3757da9ffc4b0c7318a9f1b5794d0d751980f888b2a59eb3c707c635718811 |
| D:\\BAS\\bin\\gpg.exe | 1508698 | 2025-09-14 13:47 | 2a61f94389ae87137190184d33321124b6dca54b3e2eacf5a5b1a7d87c488f37 |
| D:\\BAS\\bin\\libgcrypt-20.dll | 8011558 | 2025-09-14 09:47 | dba7dd781046ca50ca987481e129ebba583c0da27f17b71370ef6713f7630181 |
| D:\\BAS\\bin\\libgpg-error-0.dll | 4321859 | 2025-09-14 15:18 | 9e06f303e60b85e2f56889dffed988470a7aac68b603a818f406eb14aaa410fd |
| D:\\BAS\\config\\ach\_header.cfg | 32004 | 2025-10-06 16:01 | 986cf4424978338d6b6306f0bb10fadb16dc6762eead094743d9c0029745c418 |
| D:\\BAS\\config\\connections.config | 37519 | 2025-10-06 14:24 | 688798706a0ee3d359dc90e374ae5389e57edfc1e9ba6404484ad26979691bdd |
| D:\\BAS\\config\\gl\_map.csv | 20861 | 2025-10-06 16:21 | 88c511548e0f35d8dc9e0be49aa41538343fc83ad952de7dc6965b99ebfad45e |
| D:\\BAS\\config\\holiday.csv | 2688 | 2025-10-06 11:53 | c07553f58365cc1c1edc97bcc6d5e32e8f0164c1ae746c11aa112834ea388edc |
| D:\\BAS\\config\\logging.config | 1330 | 2025-10-06 09:25 | 84113aee198b820350515ecdcc8e2394ee4c63722f7c0e484cb65aa0c25091e8 |
| D:\\BAS\\config\\partners.xml | 30910 | 2025-10-06 16:58 | 09e6985fdb70772c42a470098387ea559fd0a3d1c8929922fa9a1c669e5825b6 |
| D:\\BAS\\config\\reject\_codes.csv | 33036 | 2025-10-06 11:28 | 238d6452489d32fcba719bcece67addf6ecbe3bcd840a5b8077772cd665f9369 |
| D:\\BAS\\config\\schedule.xml | 25121 | 2025-10-06 16:10 | a586924c9424ee1c326fb3ac5a335c54c4f9d374b4b2e21125ce4ea18a6e748d |
| D:\\BAS\\config\\x12\_834\_map.xml | 25431 | 2025-10-06 14:47 | 53a5742cf4b4209e20d0b9986bc05c5eed93235642a3a7d636cd2480b2a3b305 |
| D:\\BAS\\config\\x12\_837\_map.xml | 18728 | 2025-10-06 11:25 | c764c5086f212a4b0b50c8bef28b187357b3298a26bc15b2e982bf3f3997d777 |
| D:\\BAS\\logs\\basbatch.log | 4822310 | 2026-02-20 16:58 | fb4993917c058285bc13ace2ea82467da3e30393d0c7bed825a3fa6fdc48b8f7 |
| D:\\BAS\\logs\\basbatch\_202601.log | 18230114 | 2026-01-31 23:59 | 996c42769f8d90ae07dd71e7cb5d552919bf83a441ff2af36dddb384d817ab8b |
| D:\\BAS\\logs\\scheduler.log | 911204 | 2026-02-20 16:55 | 9e936e8ac2de78cb5fd6ee454462729bafee9c6f44c50a00e8324f099484ae5e |
| D:\\BAS\\scripts\\adjudicate.ps1 | 14829 | 2025-05-11 13:04 | 281f1e4d03ebeece227e4dc369841a7cc2acf666b043b4227f5e437a47beebf6 |
| D:\\BAS\\scripts\\archive\_inbound.ps1 | 18137 | 2025-10-13 13:32 | 289c95439d675a6e810f32ef089a1516b2413dac5808aa7d060ef1f95257bda6 |
| D:\\BAS\\scripts\\decrypt.ps1 | 6051 | 2025-05-18 13:17 | 9accf38fe7cff8ff992769e61f20b1e5c2613a7a2cdc9f291108a77bd1d38921 |
| D:\\BAS\\scripts\\elig\_update.ps1 | 17260 | 2025-06-22 10:08 | fd24a5f37479229ea1ababca976a2ddac835d9851ab20cd1938efb824e2a29d6 |
| D:\\BAS\\scripts\\gl\_post.ps1 | 8141 | 2025-08-17 12:21 | 769be318520a93831aca6dc5a436900ccf026cf896cab508c1d1ab7e3df217db |
| D:\\BAS\\scripts\\index\_maint.ps1 | 4507 | 2025-05-23 10:11 | eeda923e87c87f8c5c3ff00b8a44837615e3b7171cf40ed09f985e559ed23ed5 |
| D:\\BAS\\scripts\\load\_claims.ps1 | 9616 | 2025-11-27 09:01 | fb7f2bb19e4bc4a6146936ffffe25c40358dfd465aa9fbffb7543ad972948986 |
| D:\\BAS\\scripts\\load\_contr.ps1 | 8173 | 2025-11-04 15:20 | 98065b079adbea5954834add0b7ae184bf7f909ac6e21a8bfb28ef5c880f6050 |
| D:\\BAS\\scripts\\pay\_run.ps1 | 17590 | 2025-07-10 15:47 | 7ea34764554f4e7a7dc59745c9d4a7f40d5f4f7c45f01e64d1f0a59f8337d230 |
| D:\\BAS\\scripts\\pbm\_export.ps1 | 18076 | 2025-10-14 16:35 | 7e8657c4526f5a0cea5831b8777d2a4d3daeccc7eca784ec511daa6c41ec6562 |
| D:\\BAS\\scripts\\pension\_ach.ps1 | 15171 | 2025-09-02 11:13 | be019d71378fe5ff78821ebae2d746f49e260ae8cdbb563c684e667469e95f1b |
| D:\\BAS\\scripts\\pickup.ps1 | 2059 | 2025-07-06 16:32 | 131e51ddfb8136aff81f5669d9e71278bab2384493982084349353ac0a78bcbb |

**Sheet: Restored manifest**

| Path | Bytes | Modified | SHA-256 |
|---|---|---|---|
| D:\\BAS\\archive\\2026-02\\CLM837\_202602180040.x12 | 643126 | 2026-02-18 19:55 | 5fc38b28305b22f85157f1d2bb7b1b056b05b9e04354447107c458e70c614e51 |
| D:\\BAS\\archive\\2026-02\\CLM837\_202602191523.x12 | 424747 | 2026-02-19 19:11 | e3f69f5c9f9d426ad1d5a961fcb6b006913cd7d678aebb8732339b17dc94f4e7 |
| D:\\BAS\\archive\\2026-02\\LBX\_4471\_20260218.txt | 827632 | 2026-02-18 19:11 | 374051b0978705f7f3997b1601c6af6d5553b462d76f54eff8509ad2ad2cb011 |
| D:\\BAS\\archive\\2026-02\\LBX\_4471\_20260219.txt | 454032 | 2026-02-19 19:42 | eb8895265e78e274899306e07de20819e168af042150f542df07637fa65d2473 |
| D:\\BAS\\archive\\2026-02\\PORTAL\_CONTR\_20260218.txt | 871177 | 2026-02-18 19:28 | d8eaa5f3444fe08a51eca4fc33576920e959fc536c25a3f1f82ae1d46ce77c61 |
| D:\\BAS\\archive\\2026-02\\PORTAL\_CONTR\_20260219.txt | 398488 | 2026-02-19 19:37 | 04554a262280d9abb48b307db58ec7ebba7715e274e7ab43d4d6a1999afa0c72 |
| D:\\BAS\\bin\\Newtonsoft.Json.dll | 1096066 | 2025-09-14 15:02 | 0f87d37bbacb2b8442bf62f85250303c4c0bdf5f950272578bf52914bb14454d |
| D:\\BAS\\bin\\basach.dll | 2915631 | 2025-09-14 13:11 | 2ef7d8838951921f86c02df603601678c00e542f3369888808d16e02beef8aea |
| D:\\BAS\\bin\\basbatch.exe | 885306 | 2025-09-14 10:55 | d9fd654c5b1d416eee317f8363a37e36fc63dc67efb86128db8cf47a28a3bf52 |
| D:\\BAS\\bin\\bascore.dll | 5778870 | 2025-09-14 15:51 | 6ce5d19104e1170175cfc6515da967f048f3408ff035601586a9afdb8281ca4b |
| D:\\BAS\\bin\\basedi834.dll | 505561 | 2025-09-14 12:20 | 724086949fb262dd16ff3dd5f11ff220208c75a635a9ded71343b6f44af7cac0 |
| D:\\BAS\\bin\\baselig.dll | 1922686 | 2025-09-14 13:51 | e052fe7eae52ccb8aeedf2d347a6a8d110c04d8b0e56debd83f86283585f4e25 |
| D:\\BAS\\bin\\baslog.dll | 6845131 | 2025-09-14 15:18 | adbb0a2a0359294d1ecbd2d61b60c705b87bdb0ad71a390d3ed1937918fac066 |
| D:\\BAS\\bin\\baspost.dll | 2030381 | 2025-09-14 11:45 | 5d37112ff6901572039fda2c717acb04e394a86a13f95f047d9c6369aa597f46 |
| D:\\BAS\\bin\\basx12.dll | 1498011 | 2025-09-14 13:12 | 7b3757da9ffc4b0c7318a9f1b5794d0d751980f888b2a59eb3c707c635718811 |
| D:\\BAS\\bin\\gpg.exe | 1508698 | 2025-09-14 13:47 | 2a61f94389ae87137190184d33321124b6dca54b3e2eacf5a5b1a7d87c488f37 |
| D:\\BAS\\bin\\libgcrypt-20.dll | 8011558 | 2025-09-14 09:47 | dba7dd781046ca50ca987481e129ebba583c0da27f17b71370ef6713f7630181 |
| D:\\BAS\\bin\\libgpg-error-0.dll | 4321859 | 2025-09-14 15:18 | 9e06f303e60b85e2f56889dffed988470a7aac68b603a818f406eb14aaa410fd |
| D:\\BAS\\config\\ach\_header.cfg | 32004 | 2025-10-06 16:01 | 986cf4424978338d6b6306f0bb10fadb16dc6762eead094743d9c0029745c418 |
| D:\\BAS\\config\\connections.config | 37519 | 2025-10-06 14:24 | 688798706a0ee3d359dc90e374ae5389e57edfc1e9ba6404484ad26979691bdd |
| D:\\BAS\\config\\gl\_map.csv | 20861 | 2025-10-06 16:21 | 88c511548e0f35d8dc9e0be49aa41538343fc83ad952de7dc6965b99ebfad45e |
| D:\\BAS\\config\\holiday.csv | 2688 | 2025-10-06 11:53 | c07553f58365cc1c1edc97bcc6d5e32e8f0164c1ae746c11aa112834ea388edc |
| D:\\BAS\\config\\logging.config | 1330 | 2025-10-06 09:25 | 84113aee198b820350515ecdcc8e2394ee4c63722f7c0e484cb65aa0c25091e8 |
| D:\\BAS\\config\\partners.xml | 30910 | 2025-10-06 16:58 | 09e6985fdb70772c42a470098387ea559fd0a3d1c8929922fa9a1c669e5825b6 |
| D:\\BAS\\config\\reject\_codes.csv | 33036 | 2025-10-06 11:28 | 238d6452489d32fcba719bcece67addf6ecbe3bcd840a5b8077772cd665f9369 |
| D:\\BAS\\config\\schedule.xml | 25121 | 2025-10-06 16:10 | a586924c9424ee1c326fb3ac5a335c54c4f9d374b4b2e21125ce4ea18a6e748d |
| D:\\BAS\\config\\x12\_834\_map.xml | 25431 | 2025-10-06 14:47 | 53a5742cf4b4209e20d0b9986bc05c5eed93235642a3a7d636cd2480b2a3b305 |
| D:\\BAS\\config\\x12\_837\_map.xml | 18728 | 2025-10-06 11:25 | c764c5086f212a4b0b50c8bef28b187357b3298a26bc15b2e982bf3f3997d777 |
| D:\\BAS\\logs\\basbatch.log | 4796663 | 2026-02-20 01:22 | e96acaccbadffde1e1d01526fa47980e3edfe9b7a37691339e56ddd1303a9d45 |
| D:\\BAS\\logs\\basbatch\_202601.log | 18230114 | 2026-01-31 23:59 | 996c42769f8d90ae07dd71e7cb5d552919bf83a441ff2af36dddb384d817ab8b |
| D:\\BAS\\logs\\scheduler.log | 894123 | 2026-02-20 01:15 | c211ea314b27807638476281d3698555690185418704aeef2663576c2686eafe |
| D:\\BAS\\scripts\\adjudicate.ps1 | 14829 | 2025-05-11 13:04 | 281f1e4d03ebeece227e4dc369841a7cc2acf666b043b4227f5e437a47beebf6 |
| D:\\BAS\\scripts\\archive\_inbound.ps1 | 18137 | 2025-10-13 13:32 | 289c95439d675a6e810f32ef089a1516b2413dac5808aa7d060ef1f95257bda6 |
| D:\\BAS\\scripts\\decrypt.ps1 | 6051 | 2025-05-18 13:17 | 9accf38fe7cff8ff992769e61f20b1e5c2613a7a2cdc9f291108a77bd1d38921 |
| D:\\BAS\\scripts\\elig\_update.ps1 | 17260 | 2025-06-22 10:08 | fd24a5f37479229ea1ababca976a2ddac835d9851ab20cd1938efb824e2a29d6 |
| D:\\BAS\\scripts\\gl\_post.ps1 | 8141 | 2025-08-17 12:21 | 769be318520a93831aca6dc5a436900ccf026cf896cab508c1d1ab7e3df217db |
| D:\\BAS\\scripts\\index\_maint.ps1 | 4507 | 2025-05-23 10:11 | eeda923e87c87f8c5c3ff00b8a44837615e3b7171cf40ed09f985e559ed23ed5 |
| D:\\BAS\\scripts\\load\_claims.ps1 | 9616 | 2025-11-27 09:01 | fb7f2bb19e4bc4a6146936ffffe25c40358dfd465aa9fbffb7543ad972948986 |
| D:\\BAS\\scripts\\load\_contr.ps1 | 8173 | 2025-11-04 15:20 | 98065b079adbea5954834add0b7ae184bf7f909ac6e21a8bfb28ef5c880f6050 |
| D:\\BAS\\scripts\\pay\_run.ps1 | 17590 | 2025-07-10 15:47 | 7ea34764554f4e7a7dc59745c9d4a7f40d5f4f7c45f01e64d1f0a59f8337d230 |
| D:\\BAS\\scripts\\pbm\_export.ps1 | 18076 | 2025-10-14 16:35 | 7e8657c4526f5a0cea5831b8777d2a4d3daeccc7eca784ec511daa6c41ec6562 |
| D:\\BAS\\scripts\\pension\_ach.ps1 | 15171 | 2025-09-02 11:13 | be019d71378fe5ff78821ebae2d746f49e260ae8cdbb563c684e667469e95f1b |
| D:\\BAS\\scripts\\pickup.ps1 | 2059 | 2025-07-06 16:32 | 131e51ddfb8136aff81f5669d9e71278bab2384493982084349353ac0a78bcbb |

**Sheet: Table row counts**

| Table | Rows at backup | Rows after restore |
|---|---|---|
| dbo.Member | 38412 | 38412 |
| dbo.Dependent | 29077 | 29077 |
| dbo.Employer | 611 | 611 |
| dbo.HoursPosted | 9184220 | 9184220 |
| dbo.Contribution | 1402518 | 1402518 |
| dbo.ClaimHeader | 2218904 | 2218904 |
| dbo.ClaimLine | 6730119 | 6730119 |
| dbo.Payment | 884310 | 884310 |
| dbo.Pensioner | 6503 | 6503 |
| dbo.RejectQueue | 1846 | 1846 |
| dbo.GLPosting | 517722 | 517722 |
| dbo.AuditTrail | 12905571 | 12905571 |

## BAS\_batch\_run\_log\_Dec25-Feb26.csv

[Open the file](inputs/BAS_batch_run_log_Dec25-Feb26.csv) · CSV table, 45 KB

| run\_id | batch\_date | job\_id | job\_name | host | start\_time | end\_time | return\_code | status | run\_type | started\_by | records | message |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 771038 | 2025-12-01 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-01 18:30:04 | 2025-12-01 18:34:04 | 0 | OK | SCHED | SYSTEM | 4 |   |
| 771041 | 2025-12-01 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-01 19:00:05 | 2025-12-01 19:13:20 | 0 | OK | SCHED | SYSTEM | 88 |   |
| 771043 | 2025-12-01 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-01 20:00:08 | 2025-12-01 20:18:32 | 0 | OK | SCHED | SYSTEM | 14312 |   |
| 771044 | 2025-12-01 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-01 20:30:07 | 2025-12-01 20:54:13 | 0 | OK | SCHED | SYSTEM | 1221 |   |
| 771047 | 2025-12-01 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-01 21:30:04 | 2025-12-01 22:14:24 | 0 | OK | SCHED | SYSTEM | 1287 |   |
| 771048 | 2025-12-02 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-02 18:30:09 | 2025-12-02 18:35:08 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771050 | 2025-12-02 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-02 19:00:08 | 2025-12-02 19:15:30 | 0 | OK | SCHED | SYSTEM | 114 |   |
| 771054 | 2025-12-02 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-02 20:00:06 | 2025-12-02 20:17:50 | 0 | OK | SCHED | SYSTEM | 14122 |   |
| 771058 | 2025-12-02 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-02 20:30:01 | 2025-12-02 20:52:11 | 0 | OK | SCHED | SYSTEM | 328 |   |
| 771059 | 2025-12-02 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-02 21:30:06 | 2025-12-02 22:23:29 | 0 | OK | SCHED | SYSTEM | 414 |   |
| 771063 | 2025-12-03 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-03 18:30:09 | 2025-12-03 18:38:14 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771064 | 2025-12-03 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-03 19:00:01 | 2025-12-03 19:20:03 | 0 | OK | SCHED | SYSTEM | 96 |   |
| 771068 | 2025-12-03 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-03 20:00:08 | 2025-12-03 20:23:37 | 0 | OK | SCHED | SYSTEM | 14104 |   |
| 771072 | 2025-12-03 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-03 20:30:05 | 2025-12-03 20:55:35 | 0 | OK | SCHED | SYSTEM | 404 |   |
| 771075 | 2025-12-03 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-03 21:30:01 | 2025-12-03 22:15:14 | 0 | OK | SCHED | SYSTEM | 604 |   |
| 771078 | 2025-12-03 | BAS070 | Claim payments, checks and EFT | BASBAT01 | 2025-12-03 23:00:01 | 2025-12-03 23:26:04 | 0 | OK | SCHED | SYSTEM | 1809 |   |
| 771079 | 2025-12-04 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-04 18:30:05 | 2025-12-04 18:39:36 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771080 | 2025-12-04 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-04 19:00:06 | 2025-12-04 19:14:36 | 4 | WARN | SCHED | SYSTEM | 84 | 1 rejected, see reject queue |
| 771082 | 2025-12-04 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-04 20:00:02 | 2025-12-04 20:16:08 | 0 | OK | SCHED | SYSTEM | 14410 |   |
| 771083 | 2025-12-04 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-04 20:30:03 | 2025-12-04 20:44:32 | 0 | OK | SCHED | SYSTEM | 537 |   |
| 771087 | 2025-12-04 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-04 21:30:08 | 2025-12-04 22:06:41 | 0 | OK | SCHED | SYSTEM | 590 |   |
| 771089 | 2025-12-05 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-05 18:30:01 | 2025-12-05 18:39:28 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771093 | 2025-12-05 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-05 19:00:02 | 2025-12-05 19:22:15 | 0 | OK | SCHED | SYSTEM | 111 |   |
| 771094 | 2025-12-05 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-05 20:00:03 | 2025-12-05 20:16:48 | 0 | OK | SCHED | SYSTEM | 14000 |   |
| 771097 | 2025-12-05 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-05 20:30:09 | 2025-12-05 20:43:22 | 0 | OK | SCHED | SYSTEM | 548 |   |
| 771100 | 2025-12-05 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-05 21:30:03 | 2025-12-05 22:29:12 | 0 | OK | SCHED | SYSTEM | 732 |   |
| 771102 | 2025-12-05 | BAS060 | Eligibility file to PBM (834) | BASBAT01 | 2025-12-05 22:30:09 | 2025-12-05 22:38:55 | 0 | OK | SCHED | SYSTEM | 21451 |   |
| 771103 | 2025-12-07 | BAS095 | Database index maintenance | BASBAT01 | 2025-12-07 12:00:07 | 2025-12-07 13:45:06 | 0 | OK | SCHED | SYSTEM | 0 |   |
| 771107 | 2025-12-08 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-08 18:30:09 | 2025-12-08 18:39:00 | 0 | OK | SCHED | SYSTEM | 4 |   |
| 771109 | 2025-12-08 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-08 19:00:05 | 2025-12-08 19:19:26 | 0 | OK | SCHED | SYSTEM | 98 |   |
| 771111 | 2025-12-08 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-08 20:00:01 | 2025-12-08 20:19:49 | 0 | OK | SCHED | SYSTEM | 14208 |   |
| 771113 | 2025-12-08 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-08 20:30:01 | 2025-12-08 20:49:54 | 0 | OK | SCHED | SYSTEM | 760 |   |
| 771115 | 2025-12-08 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-08 21:30:09 | 2025-12-08 22:20:33 | 0 | OK | SCHED | SYSTEM | 914 |   |
| 771116 | 2025-12-09 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-09 18:30:05 | 2025-12-09 18:37:48 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771120 | 2025-12-09 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-09 19:00:02 | 2025-12-09 19:12:09 | 4 | WARN | SCHED | SYSTEM | 129 | 4 rejected, see reject queue |
| 771123 | 2025-12-09 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-09 20:00:01 | 2025-12-09 20:15:16 | 0 | OK | SCHED | SYSTEM | 14131 |   |
| 771126 | 2025-12-09 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-09 20:30:07 | 2025-12-09 20:33:32 | 12 | FAIL | SCHED | SYSTEM | 0 | X12 parse error, segment CLM line 1187 |
| 771130 | 2025-12-09 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-09 20:58:34 | 2025-12-09 21:13:18 | 4 | WARN | RERUN | EJONES | 381 | 5 rejected, see reject queue |
| 771132 | 2025-12-09 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-09 21:30:07 | 2025-12-09 22:08:45 | 0 | OK | SCHED | SYSTEM | 477 |   |
| 771136 | 2025-12-10 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-10 18:30:01 | 2025-12-10 18:34:48 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771140 | 2025-12-10 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-10 19:00:05 | 2025-12-10 19:12:12 | 0 | OK | SCHED | SYSTEM | 177 |   |
| 771144 | 2025-12-10 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-10 20:00:09 | 2025-12-10 20:21:48 | 0 | OK | SCHED | SYSTEM | 14013 |   |
| 771145 | 2025-12-10 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-10 20:30:01 | 2025-12-10 20:45:59 | 0 | OK | SCHED | SYSTEM | 473 |   |
| 771149 | 2025-12-10 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-10 21:30:08 | 2025-12-10 22:18:28 | 0 | OK | SCHED | SYSTEM | 544 |   |
| 771150 | 2025-12-10 | BAS070 | Claim payments, checks and EFT | BASBAT01 | 2025-12-10 23:00:05 | 2025-12-10 23:26:02 | 0 | OK | SCHED | SYSTEM | 1822 |   |
| 771154 | 2025-12-11 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-11 18:30:08 | 2025-12-11 18:37:57 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771158 | 2025-12-11 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-11 19:00:05 | 2025-12-11 19:24:56 | 0 | OK | SCHED | SYSTEM | 261 |   |
| 771161 | 2025-12-11 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-11 20:00:01 | 2025-12-11 20:23:52 | 0 | OK | SCHED | SYSTEM | 14053 |   |
| 771163 | 2025-12-11 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-11 20:30:04 | 2025-12-11 20:45:40 | 4 | WARN | SCHED | SYSTEM | 365 | 3 rejected, see reject queue |
| 771167 | 2025-12-11 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-11 21:30:05 | 2025-12-11 22:28:18 | 0 | OK | SCHED | SYSTEM | 464 |   |
| 771169 | 2025-12-12 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-12 18:30:08 | 2025-12-12 18:36:53 | 0 | OK | SCHED | SYSTEM | 3 |   |
| 771173 | 2025-12-12 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-12 19:00:05 | 2025-12-12 19:11:14 | 0 | OK | SCHED | SYSTEM | 203 |   |
| 771176 | 2025-12-12 | BAS030 | Eligibility (hours bank) update | BASBAT01 | 2025-12-12 20:00:04 | 2025-12-12 20:22:30 | 0 | OK | SCHED | SYSTEM | 14381 |   |
| 771178 | 2025-12-12 | BAS040 | Claims and repricing load | BASBAT01 | 2025-12-12 20:30:08 | 2025-12-12 20:43:04 | 0 | OK | SCHED | SYSTEM | 302 |   |
| 771180 | 2025-12-12 | BAS050 | Claims adjudication | BASBAT01 | 2025-12-12 21:30:05 | 2025-12-12 22:04:43 | 0 | OK | SCHED | SYSTEM | 411 |   |
| 771182 | 2025-12-12 | BAS060 | Eligibility file to PBM (834) | BASBAT01 | 2025-12-12 22:30:07 | 2025-12-12 22:39:51 | 0 | OK | SCHED | SYSTEM | 21455 |   |
| 771183 | 2025-12-14 | BAS095 | Database index maintenance | BASBAT01 | 2025-12-14 12:00:01 | 2025-12-14 14:24:26 | 0 | OK | SCHED | SYSTEM | 0 |   |
| 771184 | 2025-12-15 | BAS010 | Inbound file pickup and decrypt | BASBAT01 | 2025-12-15 18:30:01 | 2025-12-15 18:34:34 | 0 | OK | SCHED | SYSTEM | 4 |   |
| 771186 | 2025-12-15 | BAS020 | Employer contribution load | BASBAT01 | 2025-12-15 19:00:02 | 2025-12-15 19:10:06 | 0 | OK | SCHED | SYSTEM | 220 |   |

… (297 more rows in the original file)

## BAS\_batch\_schedule\_rev14.xlsx

[Open the file](inputs/BAS_batch_schedule_rev14.xlsx) · Excel workbook, 7 KB

**Sheet: Schedule**

| BAS Batch Schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Revision 14, effective 10/06/2025. Owner: Edward Jones, Batch Operations Lead. Scheduler host: BASBAT01. All times Eastern. |   |   |   |   |   |   |
| Job ID | Job name | Runs on | Scheduled start | Must complete by | Predecessor(s) | Notes |
| BAS010 | Inbound file pickup and decrypt | Every business day | 18:30 | 06:00 next calendar day | None | Pulls partner files from BASFTP01, decrypts with the Funds PGP key, stages for load |
| BAS020 | Employer contribution load | Every business day | 19:00 | 06:00 next calendar day | BAS010 | Employer portal and lockbox files |
| BAS030 | Eligibility (hours bank) update | Every business day | 20:00 | 06:00 next calendar day | BAS020 | Posts hours and sets coverage status used by claims |
| BAS040 | Claims and repricing load | Every business day | 20:30 | 06:00 next calendar day | BAS010 | 837 claims; PPO repricing on the first business day of the week |
| BAS050 | Claims adjudication | Every business day | 21:30 | 06:00 next calendar day | BAS030, BAS040 | Checks coverage status before pricing and approving |
| BAS060 | Eligibility file to PBM (834) | Fridays | 22:30 | 06:00 next calendar day | BAS030 |   |
| BAS070 | Claim payments, checks and EFT | Wednesdays | 23:00 | 06:00 next calendar day | BAS050 | Pays everything approved since the last payment run |
| BAS080 | Pension benefit ACH file | 25th of the month, or the business day before if the 25th is not a business day | 22:00 | 14:00 next business day | None | Bank cutoff is 14:30 |
| BAS090 | Month-end GL posting | Last business day of the month | 23:30 | 06:00 next calendar day | BAS020 |   |
| BAS095 | Database index maintenance | Sundays | 12:00 | 18:00 same day | None |   |
| Return codes: 0 = normal. 4 = completed with warnings or rejects (counts as complete). 8 or higher = failed, output not usable, rerun required. |   |   |   |   |   |   |
| Batch date is the date the cycle starts. Work that runs past midnight keeps the batch date it started with. |   |   |   |   |   |   |

**Sheet: Holidays**

| Date | Holiday (office closed, no business-day batch) |
|---|---|
| 2025-11-27 | Thanksgiving Day |
| 2025-11-28 | Day after Thanksgiving |
| 2025-12-25 | Christmas Day |
| 2026-01-01 | New Year's Day |
| 2026-01-19 | Martin Luther King Jr. Day |
| 2026-02-16 | Presidents' Day |
| 2026-04-03 | Good Friday |
| 2026-05-25 | Memorial Day |

## BAS\_interface\_control\_totals\_Dec25-Feb26.csv

[Open the file](inputs/BAS_interface_control_totals_Dec25-Feb26.csv) · CSV table, 34 KB

| load\_id | batch\_date | source | file\_type | file\_name | file\_sha256 | trailer\_records | trailer\_amount | loaded\_records | loaded\_amount | rejected\_records | rejected\_amount | rejects\_cleared\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 58211 | 2025-12-01 | Employer portal | CONTR | PORTAL\_CONTR\_20251201.txt.pgp | 429f1f772f5a66953360cb64857edf80f0ea341a204c6f2c5a5b6444cd073f8c | 39 | 87642.06 | 39 | 87642.06 | 0 | 0.00 |   |
| 58212 | 2025-12-01 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251201.txt.pgp | 6cdd9a68456dabfbf66abe2ff34e70a14b4287eac3f912290715e5fa6264eb3b | 49 | 125763.57 | 49 | 125763.57 | 0 | 0.00 |   |
| 58213 | 2025-12-01 | Claims clearinghouse | 837 | CLM837\_202512010714.x12.pgp | d62c54849af2b1d0e15a95ab93f68d53e1d3a2408b92544c9e5130618c61cd6b | 840 | 595067.90 | 840 | 595067.90 | 0 | 0.00 |   |
| 58215 | 2025-12-01 | PPO network repricing | RPR | PPO\_RPR\_20251201.csv.pgp | 76613876be63887e7318b4d842707453cee7f6dd28d9236e44b88addf1a7db60 | 381 | 87939.41 | 381 | 87939.41 | 0 | 0.00 |   |
| 58216 | 2025-12-02 | Employer portal | CONTR | PORTAL\_CONTR\_20251202.txt.pgp | d1a8bb6bd6d5dde64e96c37d2ce8a9f0f5d549877da1568709475427325a882c | 61 | 117724.60 | 61 | 117724.60 | 0 | 0.00 |   |
| 58217 | 2025-12-02 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251202.txt.pgp | 6cae3141b52d96ed50989b8ff3a7bdfc2f234459465b7c826c4961881e174fc4 | 53 | 125798.25 | 53 | 125798.25 | 0 | 0.00 |   |
| 58218 | 2025-12-02 | Claims clearinghouse | 837 | CLM837\_202512020527.x12.pgp | 3e01d4402e3a9d275be0efb10cd46a605411ed305722e5b5388c364bcce5d2ce | 328 | 174839.19 | 328 | 174839.19 | 0 | 0.00 |   |
| 58220 | 2025-12-03 | Employer portal | CONTR | PORTAL\_CONTR\_20251203.txt.pgp | c63652328373d393fb541b86fb2d66f504e895d2084896c880d1c1e968a18075 | 51 | 131359.69 | 51 | 131359.69 | 0 | 0.00 |   |
| 58222 | 2025-12-03 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251203.txt.pgp | ad35471c146b2b76664e3d29bc4ae945d846893d88371727311c4aedafe4077c | 45 | 102455.43 | 45 | 102455.43 | 0 | 0.00 |   |
| 58223 | 2025-12-03 | Claims clearinghouse | 837 | CLM837\_202512031040.x12.pgp | 5b412f3325994ff3a10f15dbb6b0282b0a850922ae10513fd4c77238b89017e3 | 404 | 181953.97 | 404 | 181953.97 | 0 | 0.00 |   |
| 58225 | 2025-12-04 | Employer portal | CONTR | PORTAL\_CONTR\_20251204.txt.pgp | 60f20e3297bea0ef33408afba3af9c7d04368268ee89fb99efa0877aeb8a38b9 | 45 | 96268.44 | 45 | 96268.44 | 0 | 0.00 |   |
| 58227 | 2025-12-04 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251204.txt.pgp | 770fffeeaa875b5c86e6254ac2f075f2ada12d30fe5c4ee645ad1868b4f06742 | 39 | 96426.22 | 38 | 94905.01 | 1 | 1521.21 | 2025-12-05 |
| 58228 | 2025-12-04 | Claims clearinghouse | 837 | CLM837\_202512041324.x12.pgp | d36827599367f752247f4dec90b52d5b739106ae594528da5b6de34c6c5a1707 | 537 | 332864.62 | 537 | 332864.62 | 0 | 0.00 |   |
| 58229 | 2025-12-05 | Employer portal | CONTR | PORTAL\_CONTR\_20251205.txt.pgp | 8d2890ee2bf4da7a090a3443786756b682ba8163272f7fa4ce8bdb309e54afe1 | 51 | 126494.93 | 51 | 126494.93 | 0 | 0.00 |   |
| 58230 | 2025-12-05 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251205.txt.pgp | 49503407c720c7f778767b65ead39617710583079523e5f94801ce4b9a5ca15f | 60 | 134076.87 | 60 | 134076.87 | 0 | 0.00 |   |
| 58232 | 2025-12-05 | Claims clearinghouse | 837 | CLM837\_202512051842.x12.pgp | 71cfbe126ee4909f94f67b9ad6bb31c6ff9a70081d1e3b0010e0de0ef26610df | 548 | 223421.22 | 548 | 223421.22 | 0 | 0.00 |   |
| 58233 | 2025-12-08 | Employer portal | CONTR | PORTAL\_CONTR\_20251208.txt.pgp | 0020f7f8adf684572a3a55a2cc2f6d5999a74ebfe146e6ab7f5baaa07eb63315 | 61 | 143545.30 | 61 | 143545.30 | 0 | 0.00 |   |
| 58234 | 2025-12-08 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251208.txt.pgp | e1e9d0b574ea4fd906c0949e8880438a8d7466b90c050deb14ec0f10710ce68d | 37 | 83665.10 | 37 | 83665.10 | 0 | 0.00 |   |
| 58236 | 2025-12-08 | Claims clearinghouse | 837 | CLM837\_202512080110.x12.pgp | c716d06c4c1f7236cdd7508e8bf9c8e89841db80f339ba0758cf921b63e0df9d | 429 | 237794.31 | 429 | 237794.31 | 0 | 0.00 |   |
| 58237 | 2025-12-08 | PPO network repricing | RPR | PPO\_RPR\_20251208.csv.pgp | 47b03f19078fc14d1c0f64fc2cd45ffee552a943b745b0afa368ea064608bdec | 331 | 84810.14 | 331 | 84810.14 | 0 | 0.00 |   |
| 58239 | 2025-12-09 | Employer portal | CONTR | PORTAL\_CONTR\_20251209.txt.pgp | 129e4b000f1c37277ebe6bdc474cf51231d7cb63c268f9cc68a1624f1b89b75e | 51 | 110392.28 | 47 | 101888.68 | 4 | 8503.60 | 2025-12-10 |
| 58240 | 2025-12-09 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251209.txt.pgp | 7a47432a2918ce633e4dcee94faa3cb922fcb361123f769a766bf024e2869fc5 | 78 | 180506.53 | 78 | 180506.53 | 0 | 0.00 |   |
| 58241 | 2025-12-09 | Claims clearinghouse | 837 | CLM837\_202512090511.x12.pgp | f346a94a3f0da4b65ffcae56631c7be3394565e17d673d496eaa88eb565c9f7e | 381 | 266733.85 | 376 | 263013.03 | 5 | 3720.82 | 2025-12-15 |
| 58242 | 2025-12-10 | Employer portal | CONTR | PORTAL\_CONTR\_20251210.txt.pgp | 3e73ec70de7009797f9d935b4c4b1cabf7e1e9a3c7a70a6832242bdc693a053a | 84 | 156446.67 | 84 | 156446.67 | 0 | 0.00 |   |
| 58243 | 2025-12-10 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251210.txt.pgp | c735629f541274098a28c8c605e0e4e409ff344339c8a5273ab739360f23f392 | 93 | 216607.17 | 93 | 216607.17 | 0 | 0.00 |   |
| 58245 | 2025-12-10 | Claims clearinghouse | 837 | CLM837\_202512101055.x12.pgp | d4e1acbc9f8fa0b16cbd9b274e8f07fd5cfef80152944284401300ccbaaffeea | 473 | 319775.64 | 473 | 319775.64 | 0 | 0.00 |   |
| 58246 | 2025-12-11 | Employer portal | CONTR | PORTAL\_CONTR\_20251211.txt.pgp | e112a217c70f9dee6724c79807b463fc0287cf4974d22003981025bc49252cc9 | 120 | 272256.12 | 120 | 272256.12 | 0 | 0.00 |   |
| 58247 | 2025-12-11 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251211.txt.pgp | 2a000b7af2a731264f10ec729db131cf691eee72df82aedc458c3c5068d78622 | 141 | 305492.69 | 141 | 305492.69 | 0 | 0.00 |   |
| 58248 | 2025-12-11 | Claims clearinghouse | 837 | CLM837\_202512110451.x12.pgp | 6b9a945342edb0bb570a783eecc3ea38fa59cd768e50866818b9fa0bcac02cb1 | 365 | 175942.99 | 362 | 174593.30 | 3 | 1349.69 | 2025-12-12 |
| 58250 | 2025-12-12 | Employer portal | CONTR | PORTAL\_CONTR\_20251212.txt.pgp | 75865fc87c418545fd3610d2c8ff82881860c4fa659da8c9c77c9c5201cec8dd | 91 | 187700.65 | 91 | 187700.65 | 0 | 0.00 |   |
| 58251 | 2025-12-12 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251212.txt.pgp | 87642946af6346d61c1525b38a11fb49471ed046231d2c666950e261972bced4 | 112 | 226720.82 | 112 | 226720.82 | 0 | 0.00 |   |
| 58252 | 2025-12-12 | Claims clearinghouse | 837 | CLM837\_202512121432.x12.pgp | c959b4e899a8c25321fe95735ad548d571021c44f1a3628444634416f099f1a9 | 302 | 150964.12 | 302 | 150964.12 | 0 | 0.00 |   |
| 58253 | 2025-12-15 | Employer portal | CONTR | PORTAL\_CONTR\_20251215.txt.pgp | 72c64ce4b5b6faca62aa8b4a7dbf1f5a3933cf1a63c5a1f078ffdc0b386792d1 | 124 | 268492.90 | 124 | 268492.90 | 0 | 0.00 |   |
| 58255 | 2025-12-15 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251215.txt.pgp | 4bab8e128906af893348782d5533ad6f0c525bd0b0a69e99b888ab69d1f0bb85 | 96 | 168923.29 | 96 | 168923.29 | 0 | 0.00 |   |
| 58256 | 2025-12-15 | Claims clearinghouse | 837 | CLM837\_202512150136.x12.pgp | fedd790c0046a30b679f99d1ff9fefe377dd9f903c786e799cfed6b1f6c0aa16 | 418 | 178246.52 | 415 | 176948.99 | 3 | 1297.53 | 2025-12-22 |
| 58258 | 2025-12-15 | PPO network repricing | RPR | PPO\_RPR\_20251215.csv.pgp | a50748fa26bdb7db43b3d78ff31ce8cac7c69851b19a36682de184e0728594ec | 519 | 130274.22 | 519 | 130274.22 | 0 | 0.00 |   |
| 58259 | 2025-12-16 | Employer portal | CONTR | PORTAL\_CONTR\_20251216.txt.pgp | 9ab6c5b066d7f872ed930407fc5acf53a36ee35eb16da9c196809b4e9a9331bd | 134 | 212465.02 | 134 | 212465.02 | 0 | 0.00 |   |
| 58260 | 2025-12-16 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251216.txt.pgp | ac55dc572ef1d1b95145498f57d21d7469799acc3b1650e80ffe1b5a3d451092 | 122 | 347130.20 | 122 | 347130.20 | 0 | 0.00 |   |
| 58261 | 2025-12-16 | Claims clearinghouse | 837 | CLM837\_202512161810.x12.pgp | 697479b0fbe7120e248daea4c14fe0f6c88bbec1506631f08e4d367090ebd9e3 | 430 | 197875.18 | 428 | 196920.83 | 2 | 954.35 | 2025-12-18 |
| 58262 | 2025-12-17 | Employer portal | CONTR | PORTAL\_CONTR\_20251217.txt.pgp | 33b604fee8a65d66b8ac5cb0f0b5838b756fb57cc99dd7ebb74a435bf1973774 | 144 | 306819.97 | 144 | 306819.97 | 0 | 0.00 |   |
| 58263 | 2025-12-17 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251217.txt.pgp | 86508eb57e246984fdc69bb3657276b95397c44771ec7014a6672e641acc146f | 120 | 218378.47 | 120 | 218378.47 | 0 | 0.00 |   |
| 58264 | 2025-12-17 | Claims clearinghouse | 837 | CLM837\_202512170948.x12.pgp | a4c9492b2f2988789c94c29523a005600c292c594577a6544d89299b2f5cc8d0 | 557 | 382583.89 | 557 | 382583.89 | 0 | 0.00 |   |
| 58265 | 2025-12-18 | Employer portal | CONTR | PORTAL\_CONTR\_20251218.txt.pgp | 1adfa996868b03fac7a51029f2c3442e5fd135290aaa67f9922daaf90ab8fbd0 | 81 | 126264.19 | 77 | 119957.91 | 4 | 6306.28 | 2025-12-23 |
| 58267 | 2025-12-18 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251218.txt.pgp | 741b6972caa5f8d7c9ce3a6c1f864c61333ab96ecaa5ec730d4569932b2960e5 | 189 | 447247.03 | 189 | 447247.03 | 0 | 0.00 |   |
| 58268 | 2025-12-18 | Claims clearinghouse | 837 | CLM837\_202512181748.x12.pgp | d210b7c2cfb552b336840370abcf1d05e86c3bec7f1bb4464b0d52f29323b978 | 295 | 153812.83 | 293 | 152552.90 | 2 | 1259.93 | 2025-12-19 |
| 58269 | 2025-12-19 | Employer portal | CONTR | PORTAL\_CONTR\_20251219.txt.pgp | 42c02fb0478b05632115a62657f9f9b509421c6f806ea07dbeef2edd758baebc | 112 | 202610.10 | 112 | 202610.10 | 0 | 0.00 |   |
| 58270 | 2025-12-19 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251219.txt.pgp | 2c899349113cef0e7a41437e39227aab2792c250fd4e342a26e5598ee110e94d | 175 | 418726.25 | 174 | 416579.84 | 1 | 2146.41 | 2025-12-22 |
| 58272 | 2025-12-19 | Claims clearinghouse | 837 | CLM837\_202512191024.x12.pgp | 79672f7a04194307a67bc9812bb0fb9cd0103f35f7e52443c55613a59f0e887b | 587 | 332779.77 | 583 | 331721.26 | 4 | 1058.51 | 2025-12-24 |
| 58273 | 2025-12-22 | Employer portal | CONTR | PORTAL\_CONTR\_20251222.txt.pgp | 9ebc2e3a38e7728984f3c7153778c49367f7e18d9b8f98d3f392fe7ac003d9ab | 63 | 99186.17 | 59 | 93606.48 | 4 | 5579.69 | 2025-12-26 |
| 58274 | 2025-12-22 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251222.txt.pgp | 25c091cf5bf287a522203c17aea2a7ffe1965ba7304841bd185d1a621cb1d212 | 53 | 151751.62 | 53 | 151751.62 | 0 | 0.00 |   |
| 58276 | 2025-12-22 | Claims clearinghouse | 837 | CLM837\_202512220751.x12.pgp | be76699c150927f9b51b95437f091a6d0913350446129984a6a545eab31bcc93 | 421 | 277466.45 | 421 | 277466.45 | 0 | 0.00 |   |
| 58277 | 2025-12-22 | PPO network repricing | RPR | PPO\_RPR\_20251222.csv.pgp | 1bfda2e429d62bf55fe85fe7775315a6399ff58451d7607b414eff15a390451f | 333 | 91181.75 | 333 | 91181.75 | 0 | 0.00 |   |
| 58279 | 2025-12-23 | Employer portal | CONTR | PORTAL\_CONTR\_20251223.txt.pgp | 3a7c65de63e36fc90dc3547a86d3cb4f83d2a79336e25d33cb8d67ee48bc8b86 | 57 | 142831.89 | 57 | 142831.89 | 0 | 0.00 |   |
| 58280 | 2025-12-23 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251223.txt.pgp | 49ed6fd668e2292efb9a87f58e8f5e58842e90f96662986b73982c58567176f5 | 37 | 106269.12 | 37 | 106269.12 | 0 | 0.00 |   |
| 58281 | 2025-12-23 | Claims clearinghouse | 837 | CLM837\_202512231342.x12.pgp | 3b63406d8bfb1a1e12251d811fa85a1ae729540cc8290cfeee5d095b671928b5 | 364 | 218831.37 | 358 | 215105.49 | 6 | 3725.88 | 2025-12-24 |
| 58282 | 2025-12-24 | Employer portal | CONTR | PORTAL\_CONTR\_20251224.txt.pgp | 5172b801dd064277fa9b4a0ee3ac2194d8920af6d7ef70bc3e42ca7e4011b09d | 55 | 137768.61 | 55 | 137768.61 | 0 | 0.00 |   |
| 58283 | 2025-12-24 | Lakeshore Commerce Bank lockbox | LBX | LBX\_4471\_20251224.txt.pgp | ee09994fa5ca38984f9f058e58feb99cdebd19c205ab3138b6156637bbb04998 | 66 | 147215.54 | 66 | 147215.54 | 0 | 0.00 |   |
| 58284 | 2025-12-24 | Claims clearinghouse | 837 | CLM837\_202512240759.x12.pgp | 2deb0883b551d89cb33fe22def4c86f7e44cac4b6ab644a73a3f538124497528 | 442 | 289050.00 | 437 | 286058.17 | 5 | 2991.83 | 2025-12-29 |
| 58285 | 2025-12-26 | Employer portal | CONTR | PORTAL\_CONTR\_20251226.txt.pgp | 1c70a00f9a00d713e445cbad5f11667b9dcfc5c204706dabd4cbe5589101e9a6 | 50 | 112999.48 | 48 | 110915.26 | 2 | 2084.22 | 2025-12-30 |

… (138 more rows in the original file)

## BAS\_server\_evidence\_2026-03-02.xlsx

[Open the file](inputs/BAS_server_evidence_2026-03-02.xlsx) · Excel workbook, 15 KB

**Sheet: Config capture**

| Server | Area | Setting | Value | Captured |
|---|---|---|---|---|
| BASAPP01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 2026-03-02 08:04 |
| BASAPP01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 2026-03-02 08:04 |
| BASAPP01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 2026-03-02 08:04 |
| BASAPP01 | File sharing | SmbServerConfiguration EnableSMB1Protocol | False | 2026-03-02 08:04 |
| BASAPP01 | File sharing | SmbServerConfiguration RequireSecuritySignature | True | 2026-03-02 08:04 |
| BASAPP01 | Remote access | RDP-Tcp UserAuthentication (NLA) | 1 | 2026-03-02 08:04 |
| BASAPP01 | Accounts | LockoutBadCount | 5 | 2026-03-02 08:04 |
| BASAPP01 | Accounts | LockoutDuration (minutes) | 30 | 2026-03-02 08:04 |
| BASAPP01 | Accounts | MinimumPasswordLength | 16 | 2026-03-02 08:04 |
| BASAPP01 | Accounts | Guest account enabled | False | 2026-03-02 08:04 |
| BASAPP01 | Session | InactivityTimeoutSecs | 1800 | 2026-03-02 08:04 |
| BASAPP01 | Event log | Security log MaximumSizeInBytes | 1073741824 | 2026-03-02 08:04 |
| BASAPP01 | Firewall | NetFirewallProfile Domain Enabled | True | 2026-03-02 08:04 |
| BASAPP01 | Encryption | BitLocker D: ProtectionStatus | On | 2026-03-02 08:04 |
| BASAPP01 | Malware | MpComputerStatus RealTimeProtectionEnabled | True | 2026-03-02 08:04 |
| BASAPP01 | Malware | MpComputerStatus AntivirusSignatureLastUpdated | 2026-03-02 04:11 | 2026-03-02 08:04 |
| BASBAT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 2026-03-02 08:07 |
| BASBAT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 2026-03-02 08:07 |
| BASBAT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 2026-03-02 08:07 |
| BASBAT01 | File sharing | SmbServerConfiguration EnableSMB1Protocol | False | 2026-03-02 08:07 |
| BASBAT01 | File sharing | SmbServerConfiguration RequireSecuritySignature | True | 2026-03-02 08:07 |
| BASBAT01 | Remote access | RDP-Tcp UserAuthentication (NLA) | 1 | 2026-03-02 08:07 |
| BASBAT01 | Accounts | LockoutBadCount | 5 | 2026-03-02 08:07 |
| BASBAT01 | Accounts | LockoutDuration (minutes) | 30 | 2026-03-02 08:07 |
| BASBAT01 | Accounts | MinimumPasswordLength | 14 | 2026-03-02 08:07 |
| BASBAT01 | Accounts | Guest account enabled | False | 2026-03-02 08:07 |
| BASBAT01 | Session | InactivityTimeoutSecs | 900 | 2026-03-02 08:07 |
| BASBAT01 | Event log | Security log MaximumSizeInBytes | 20971520 | 2026-03-02 08:07 |
| BASBAT01 | Firewall | NetFirewallProfile Domain Enabled | True | 2026-03-02 08:07 |
| BASBAT01 | Encryption | BitLocker D: ProtectionStatus | On | 2026-03-02 08:07 |
| BASBAT01 | Malware | MpComputerStatus RealTimeProtectionEnabled | True | 2026-03-02 08:07 |
| BASBAT01 | Malware | MpComputerStatus AntivirusSignatureLastUpdated | 2026-03-02 04:09 | 2026-03-02 08:07 |
| BASDB01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 2026-03-02 08:10 |
| BASDB01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 2026-03-02 08:10 |
| BASDB01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 2026-03-02 08:10 |
| BASDB01 | File sharing | SmbServerConfiguration EnableSMB1Protocol | False | 2026-03-02 08:10 |
| BASDB01 | File sharing | SmbServerConfiguration RequireSecuritySignature | True | 2026-03-02 08:10 |
| BASDB01 | Remote access | RDP-Tcp UserAuthentication (NLA) | 1 | 2026-03-02 08:10 |
| BASDB01 | Accounts | LockoutBadCount | 3 | 2026-03-02 08:10 |
| BASDB01 | Accounts | LockoutDuration (minutes) | 30 | 2026-03-02 08:10 |
| BASDB01 | Accounts | MinimumPasswordLength | 14 | 2026-03-02 08:10 |
| BASDB01 | Accounts | Guest account enabled | False | 2026-03-02 08:10 |
| BASDB01 | Session | InactivityTimeoutSecs | 900 | 2026-03-02 08:10 |
| BASDB01 | Event log | Security log MaximumSizeInBytes | 4294967296 | 2026-03-02 08:10 |
| BASDB01 | Firewall | NetFirewallProfile Domain Enabled | True | 2026-03-02 08:10 |
| BASDB01 | Encryption | BitLocker D: ProtectionStatus | On | 2026-03-02 08:10 |
| BASDB01 | Malware | MpComputerStatus RealTimeProtectionEnabled | True | 2026-03-02 08:10 |
| BASDB01 | Malware | MpComputerStatus AntivirusSignatureLastUpdated | 2026-03-01 22:37 | 2026-03-02 08:10 |
| BASRPT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 1 | 2026-03-02 08:13 |
| BASRPT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 2026-03-02 08:13 |
| BASRPT01 | Protocols | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 2026-03-02 08:13 |
| BASRPT01 | File sharing | SmbServerConfiguration EnableSMB1Protocol | False | 2026-03-02 08:13 |
| BASRPT01 | File sharing | SmbServerConfiguration RequireSecuritySignature | True | 2026-03-02 08:13 |
| BASRPT01 | Remote access | RDP-Tcp UserAuthentication (NLA) | 1 | 2026-03-02 08:13 |
| BASRPT01 | Accounts | LockoutBadCount | 5 | 2026-03-02 08:13 |
| BASRPT01 | Accounts | LockoutDuration (minutes) | 30 | 2026-03-02 08:13 |
| BASRPT01 | Accounts | MinimumPasswordLength | 14 | 2026-03-02 08:13 |
| BASRPT01 | Accounts | Guest account enabled | False | 2026-03-02 08:13 |
| BASRPT01 | Session | InactivityTimeoutSecs | 900 | 2026-03-02 08:13 |

… (21 more rows in the original file)

**Sheet: Updates**

| Server | Update | Funds severity | Released | Installed | State at 03/02/2026 |
|---|---|---|---|---|---|
| BASAPP01 | 2025-12 Cumulative Update for Windows Server 2022 | Critical | 2025-12-09 | 2025-12-20 | Installed |
| BASAPP01 | Apache Tomcat 9 security release | High | 2025-12-16 | 2026-01-10 | Installed |
| BASAPP01 | 2026-01 Cumulative Update for .NET Framework | High | 2026-01-13 | 2026-01-24 | Installed |
| BASAPP01 | 2026-01 Cumulative Update for Windows Server 2022 | Critical | 2026-01-13 | 2026-01-24 | Installed |
| BASAPP01 | Java 17 quarterly security update | High | 2026-01-20 | 2026-02-07 | Installed |
| BASAPP01 | 2026-02 Cumulative Update for .NET Framework | High | 2026-02-10 | 2026-02-21 | Installed |
| BASAPP01 | 2026-02 Cumulative Update for Windows Server 2022 | Critical | 2026-02-10 | 2026-02-21 | Installed |
| BASBAT01 | 2025-12 Cumulative Update for Windows Server 2022 | Critical | 2025-12-09 | 2025-12-20 | Installed |
| BASBAT01 | 2026-01 Cumulative Update for .NET Framework | High | 2026-01-13 | 2026-01-24 | Installed |
| BASBAT01 | 2026-01 Cumulative Update for Windows Server 2022 | Critical | 2026-01-13 | 2026-01-24 | Installed |
| BASBAT01 | Java 17 quarterly security update | High | 2026-01-20 | 2026-02-07 | Installed |
| BASBAT01 | 2026-02 Cumulative Update for .NET Framework | High | 2026-02-10 | 2026-02-21 | Installed |
| BASBAT01 | 2026-02 Cumulative Update for Windows Server 2022 | Critical | 2026-02-10 | 2026-02-21 | Installed |
| BASDB01 | 2025-12 Cumulative Update for Windows Server 2019 | Critical | 2025-12-09 | 2025-12-21 | Installed |
| BASDB01 | 2026-01 Cumulative Update for .NET Framework | High | 2026-01-13 | 2026-01-25 | Installed |
| BASDB01 | 2026-01 Cumulative Update for Windows Server 2019 | Critical | 2026-01-13 | 2026-01-25 | Installed |
| BASDB01 | Security update for SQL Server 2019 | High | 2026-01-13 | 2026-01-25 | Installed |
| BASDB01 | 2026-02 Cumulative Update for .NET Framework | High | 2026-02-10 | 2026-02-22 | Installed |
| BASDB01 | 2026-02 Cumulative Update for Windows Server 2019 | Critical | 2026-02-10 | 2026-02-22 | Installed |
| BASFTP01 | glibc security update | Moderate | 2025-12-10 | 2026-01-12 | Installed |
| BASFTP01 | openssh security update | High | 2025-12-16 | 2026-01-12 | Installed |
| BASFTP01 | kernel security update | High | 2026-01-20 | 2026-02-09 | Installed |
| BASFTP01 | openssl security update | Critical | 2026-01-27 | 2026-02-09 | Installed |
| BASFTP01 | curl security update | Moderate | 2026-02-12 |   | Not installed |
| BASRPT01 | 2025-12 Cumulative Update for Windows Server 2016 | Critical | 2025-12-09 | 2025-12-20 | Installed |
| BASRPT01 | 2026-01 Cumulative Update for .NET Framework | High | 2026-01-13 | 2026-01-24 | Installed |
| BASRPT01 | 2026-01 Cumulative Update for Windows Server 2016 | Critical | 2026-01-13 | 2026-01-24 | Installed |
| BASRPT01 | Security update for SQL Server Reporting Services | High | 2026-01-13 | 2026-02-21 | Installed |
| BASRPT01 | 2026-02 Cumulative Update for .NET Framework | High | 2026-02-10 |   | Not installed |
| BASRPT01 | 2026-02 Cumulative Update for Windows Server 2016 | Critical | 2026-02-10 |   | Install failed 02/21/2026 |

**Sheet: SIEM daily events**

| Date | BASAPP01 | BASBAT01 | BASDB01 | BASRPT01 | BASFTP01 |
|---|---|---|---|---|---|
| 2025-12-01 | 51641 | 21069 | 71689 | 16578 | 33142 |
| 2025-12-02 | 48167 | 23261 | 59666 | 16760 | 32277 |
| 2025-12-03 | 49288 | 21769 | 66335 | 20389 | 32144 |
| 2025-12-04 | 52613 | 22676 | 71984 | 16265 | 27025 |
| 2025-12-05 | 43249 | 22352 | 74594 | 19165 | 34850 |
| 2025-12-06 | 20159 | 8183 | 26056 | 7678 | 10931 |
| 2025-12-07 | 20447 | 7712 | 23337 | 7012 | 13088 |
| 2025-12-08 | 43991 | 18973 | 61201 | 19085 | 33012 |
| 2025-12-09 | 53447 | 23696 | 65908 | 17568 | 29978 |
| 2025-12-10 | 49818 | 21298 | 69324 | 16657 | 28398 |
| 2025-12-11 | 54713 | 21955 | 60966 | 19581 | 33071 |
| 2025-12-12 | 50701 | 24212 | 75069 | 18026 | 33933 |
| 2025-12-13 | 19228 | 8390 | 22682 | 7351 | 11100 |
| 2025-12-14 | 16206 | 9348 | 23486 | 6387 | 12516 |
| 2025-12-15 | 46438 | 19186 | 59413 | 15837 | 34604 |
| 2025-12-16 | 51951 | 20183 | 69333 | 16165 | 30120 |
| 2025-12-17 | 49663 | 18806 | 70143 | 15483 | 27864 |
| 2025-12-18 | 46714 | 20068 | 61444 | 16043 | 27129 |
| 2025-12-19 | 47806 | 19099 | 73547 | 18861 | 33720 |
| 2025-12-20 | 17004 | 8026 | 23436 | 6046 | 11173 |
| 2025-12-21 | 20389 | 8265 | 24505 | 7700 | 13399 |
| 2025-12-22 | 41781 | 24799 | 57208 | 18714 | 29256 |
| 2025-12-23 | 47097 | 24880 | 74704 | 19248 | 33883 |
| 2025-12-24 | 53088 | 19292 | 57539 | 18864 | 28673 |
| 2025-12-25 | 20602 | 8755 | 28997 | 5930 | 12116 |
| 2025-12-26 | 52488 | 23403 | 71947 | 19366 | 34675 |
| 2025-12-27 | 17784 | 8206 | 28321 | 6471 | 11427 |
| 2025-12-28 | 17988 | 9135 | 26692 | 7462 | 12629 |
| 2025-12-29 | 45465 | 19472 | 67801 | 20502 | 34621 |
| 2025-12-30 | 49897 | 21934 | 62476 | 17101 | 28198 |
| 2025-12-31 | 43642 | 23991 | 65895 | 15551 | 33162 |
| 2026-01-01 | 20633 | 8602 | 24429 | 7557 | 12932 |
| 2026-01-02 | 48495 | 18788 | 68690 | 16353 | 30838 |
| 2026-01-03 | 20326 | 7893 | 23059 | 7419 | 10495 |
| 2026-01-04 | 18883 | 7850 | 27057 | 6099 | 11275 |
| 2026-01-05 | 42796 | 21206 | 65442 | 15433 | 29946 |
| 2026-01-06 | 50303 | 22036 | 62685 | 19814 | 32825 |
| 2026-01-07 | 46188 | 19377 | 62359 | 20553 | 33072 |
| 2026-01-08 | 44632 | 23757 | 72454 | 19665 | 27064 |
| 2026-01-09 | 42213 | 22134 | 63802 | 19628 | 32016 |
| 2026-01-10 | 18060 | 9340 | 28706 | 5917 | 12991 |
| 2026-01-11 | 16393 | 8723 | 25831 | 7156 | 12250 |
| 2026-01-12 | 53527 | 22373 | 74242 | 19425 | 33927 |
| 2026-01-13 | 54434 | 24034 | 66342 | 17766 | 34203 |
| 2026-01-14 | 54210 | 23218 | 59766 | 18987 | 33935 |
| 2026-01-15 | 50807 | 18858 | 68995 | 16720 | 32587 |
| 2026-01-16 | 50373 | 22560 | 57614 | 18737 | 30565 |
| 2026-01-17 | 20131 | 8556 | 27312 | 7107 | 10615 |
| 2026-01-18 | 19198 | 9308 | 24962 | 6485 | 11302 |
| 2026-01-19 | 16258 | 8365 | 26879 | 5860 | 10505 |
| 2026-01-20 | 45679 | 23031 | 66687 | 17382 | 27594 |
| 2026-01-21 | 52929 | 23670 | 69529 | 19136 | 30503 |
| 2026-01-22 | 45923 | 20648 | 75060 | 17197 | 28459 |
| 2026-01-23 | 47112 | 23919 | 61517 | 18250 | 27153 |
| 2026-01-24 | 18015 | 7151 | 26522 | 6812 | 10998 |
| 2026-01-25 | 19838 | 0 | 26318 | 6187 | 13357 |
| 2026-01-26 | 53966 | 0 | 58839 | 19968 | 29579 |
| 2026-01-27 | 43498 | 0 | 72915 | 16916 | 32308 |
| 2026-01-28 | 42081 | 0 | 72809 | 18531 | 32694 |

… (31 more rows in the original file)

**Sheet: Detection test**

| SIEM detection test, Wednesday 02/25/2026. Run by Tuan Rivera. Security desk not told in advance. Watch ended 16:00. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Test event | Server | Fired | Alert raised | Acknowledged | Tester note |
| 1 | EICAR test file written to D:\\ | BASAPP01 | 10:02 | 10:03 | 10:21 | File quarantined |
| 2 | 12 failed logons in 2 minutes, one account | BASDB01 | 10:15 | 10:19 | 10:40 | Account locked after 3 |
| 3 | Test account added to local Administrators | BASBAT01 | 10:30 |   |   | Event 4732 is in the SIEM at 10:31. No alert raised. Account removed 10:50. |
| 4 | Security event log cleared | BASRPT01 | 10:45 | 10:47 | 11:09 | Event 1102. Log saved first. |
| 5 | SSH logon attempts as root from outside test address | BASFTP01 | 11:00 | 11:06 | 11:31 | 20 attempts with wrong password |
| 6 | Real-time malware protection turned off | BASAPP01 | 11:20 | 11:22 | 11:38 | Turned back on 11:40 |
| 7 | 2 GB outbound transfer to unlisted address | BASFTP01 | 13:10 | 13:23 | 13:52 | Dummy data |
| 8 | Log forwarder service stopped | BASRPT01 | 13:30 |   |   | No alert by end of watch. Service restarted 16:02, held events then came through. |

## BAS\_tickets\_Dec25-Feb26.csv

[Open the file](inputs/BAS_tickets_Dec25-Feb26.csv) · CSV table, 8 KB

| Number | Type | Opened | Opened by | Configuration item | Category | Short description | Status | Resolved | Resolution notes |
|---|---|---|---|---|---|---|---|---|---|
| INC0040328 | Incident | 12/1/2025 13:29 | B. Lawrence | BAS application | Contributions | Employer portal upload rejected, wrong column order | Closed | 12/1/2025 14:41 | Sent employer the current template. |
| INC0040335 | Incident | 12/3/2025 09:08 | Help desk | BASFTP01 | Network | Lockbox bank asking for new public key fingerprint | Closed | 12/4/2025 07:08 | Fingerprint sent by phone to bank contact. |
| INC0040339 | Incident | 12/4/2025 08:07 | T. Begay | BASRPT01 | Reporting | Trustee report missing November page footer | Closed | 12/5/2025 06:07 | Template corrected. |
| INC0040343 | Incident | 12/9/2025 10:14 | C. Santos | BASAPP01 | Application | BAS client shortcut missing on new laptop | Closed | 12/10/2025 08:14 | Reinstalled client. |
| INC0040353 | Incident | 12/9/2025 20:49 | E. Jones | BASBAT01 | Batch | BAS040 failed RC 12, bad CLM segment in 837 file | Closed | 12/10/2025 11:01 | Removed bad segment, reran, completed. Clearinghouse told. |
| INC0040364 | Incident | 12/11/2025 11:31 | Help desk | Printers | Hardware | Check printer jam, mail room | Closed | 12/11/2025 13:49 | Replaced rollers. |
| INC0040366 | Incident | 12/15/2025 08:23 | B. Lawrence | BAS application | Application | Scanned EOB opens sideways | Closed | 12/17/2025 09:23 | Scanner profile corrected. |
| INC0040377 | Incident | 12/16/2025 11:54 | T. Begay | BAS application | Contributions | Rate table for new CBA needs loading by 1/1 | Closed | 12/16/2025 13:06 | Loaded and checked by Contributions. |
| INC0040380 | Incident | 12/17/2025 14:29 | C. Santos | BASDB01 | Database | Disk space alert, log volume at 81% | Closed | 12/18/2025 12:29 | Log backup interval shortened. |
| INC0040390 | Incident | 12/18/2025 05:52 | T. Begay | BASDB01 | Backup | Nightly backup of BASDB01 failed, repository out of space | Closed | 12/18/2025 08:58 | Expired old restore points, reran backup, verified. |
| INC0040399 | Incident | 12/19/2025 10:58 | Help desk | BAS application | Application | Training copy of BAS needs refresh | Closed | 12/22/2025 08:58 | Refreshed with masked data. |
| CHG0040403 | Change | 12/20/2025 20:00 | T. Begay | BAS servers | Patching | Dec Windows updates, APP/BAT/RPT Sat, DB Sun | Closed | 12/22/2025 02:00 | Completed as planned. |
| INC0040407 | Incident | 12/23/2025 08:12 | E. Jones | BASBAT01 | Batch | BAS020 failed 12/22, SQL deadlock | Closed | 12/23/2025 14:42 | Report query was holding a lock. Reran same night OK. Report moved to 05:00. |
| INC0040416 | Incident | 12/23/2025 15:28 | T. Begay | BASRPT01 | Reporting | Scheduled report emailed twice | Closed | 12/23/2025 17:46 | Duplicate subscription removed. |
| INC0040422 | Incident | 12/30/2025 11:09 | B. Lawrence | Printers | Hardware | EOB folder inserter out of alignment | Closed | 12/31/2025 09:09 | Vendor service call. |
| INC0040433 | Incident | 1/2/2026 11:56 | B. Lawrence | BASRPT01 | Reporting | Aging report totals do not foot on page 3 | Closed | 1/2/2026 13:08 | Hidden filter removed. |
| INC0040442 | Incident | 1/5/2026 15:06 | B. Lawrence | BAS application | Claims | New procedure codes for 2026 not found | Closed | 1/6/2026 13:06 | Code set loaded. |
| INC0040444 | Incident | 1/6/2026 14:14 | Help desk | BASDB01 | Database | Long-running query from reporting server | Closed | 1/7/2026 12:14 | Query tuned. |
| INC0040448 | Incident | 1/6/2026 18:41 | E. Jones | BASFTP01 | Batch | BAS010 failed, SFTP timeout | Closed | 1/6/2026 20:05 | sshd hung on BASFTP01. Restarted service and reran pickup. |
| INC0040457 | Incident | 1/8/2026 11:10 | B. Lawrence | BAS application | Contributions | Employer cannot see December invoice in portal | Closed | 1/12/2026 12:10 | Invoice was in draft. Released. |
| INC0040461 | Incident | 1/8/2026 13:31 | B. Lawrence | BAS application | Claims | COB flag not carrying to second line | Closed | 1/12/2026 14:31 | Vendor patch noted for spring release. |
| INC0040472 | Incident | 1/12/2026 14:36 | T. Begay | BASAPP01 | Application | Claims screen slow after lunch | Closed | 1/13/2026 12:36 | Cleared hung sessions. |
| CHG0040483 | Change | 1/12/2026 20:00 | T. Begay | BASFTP01 | Patching | Linux updates on BASFTP01 (openssh, glibc) | Closed | 1/12/2026 22:00 | Completed as planned. |
| INC0040491 | Incident | 1/13/2026 09:47 | C. Santos | BAS application | Pension | 1099-R print run needs second signature image | Closed | 1/13/2026 12:05 | Image loaded and test page approved. |
| INC0040501 | Incident | 1/14/2026 09:59 | C. Santos | BASRPT01 | Reporting | Need claims lag report by trade | Closed | 1/14/2026 11:11 | Report built and delivered. |
| INC0040511 | Incident | 1/16/2026 11:17 | E. Jones | BAS application | Application | Member search returns blank for hyphenated last names | Closed | 1/16/2026 16:17 | Known issue, vendor case open. Workaround given. |
| INC0040517 | Incident | 1/21/2026 12:33 | C. Santos | BAS application | Pension | 1099-R address file returned 14 bad ZIP codes | Closed | 1/23/2026 13:33 | Corrected by Pension staff. |
| INC0040525 | Incident | 1/22/2026 07:20 | T. Begay | BASAPP01 | Backup | BASAPP01 backup failed, snapshot error | Closed | 1/22/2026 09:20 | Restarted VSS writer, reran OK. |
| CHG0040527 | Change | 1/24/2026 20:00 | T. Begay | BAS servers | Patching | Jan Windows updates, APP/BAT/RPT Sat, DB Sun | Closed | 1/26/2026 02:00 | Completed as planned. |
| INC0040535 | Incident | 1/27/2026 14:56 | Help desk | BASAPP01 | Application | Error 500 on employer portal for about 5 minutes | Closed | 1/27/2026 16:08 | Service restarted, no recurrence. |
| INC0040538 | Incident | 1/28/2026 07:55 | E. Jones | BASBAT01 | Batch | BAS030 failed 1/27, tempdb full | Closed | 1/28/2026 13:31 | Grew tempdb on BASDB01 and reran after approval from Alan. Finished after office open. |
| INC0040548 | Incident | 2/4/2026 09:02 | Help desk | BASAPP01 | Application | Examiner locked out of claim left open by coworker | Closed | 2/5/2026 07:02 | Released record lock. |
| INC0040551 | Incident | 2/6/2026 08:50 | T. Rivera | BASBAT01 | Logging | No BASBAT01 events in SIEM since the 1/24 patch reboot | Closed | 2/6/2026 09:56 | Log forwarder service was set to Manual start. Started it and set to Automatic. Found while building a report. |
| INC0040559 | Incident | 2/6/2026 15:32 | T. Begay | BASAPP01 | Application | Claims examiner gets timeout saving note | Closed | 2/9/2026 16:32 | Network switch port replaced. |
| CHG0040567 | Change | 2/9/2026 20:30 | T. Begay | BASFTP01 | Patching | Linux updates on BASFTP01 (openssl, kernel) | Closed | 2/9/2026 22:30 | Completed, rebooted, SFTP tested. |
| INC0040570 | Incident | 2/10/2026 13:35 | Help desk | BASRPT01 | Reporting | Delinquency report will not export to Excel | Closed | 2/10/2026 15:53 | Reset report cache. |
| INC0040572 | Incident | 2/12/2026 10:34 | B. Lawrence | BAS application | Contributions | Employer 4417 says statement shows its 2/3 lockbox payment twice | Closed | 2/12/2026 14:52 | Corrected employer 4417 account by hand. Closed. |
| INC0040581 | Incident | 2/12/2026 10:36 | B. Lawrence | BAS application | Contributions | Hours entered under wrong local for two members | Closed | 2/17/2026 11:36 | Corrected with approval from Contributions. |
| INC0040584 | Incident | 2/17/2026 09:05 | T. Begay | BASFTP01 | Backup | BASFTP01 backup agent not starting since 2/9 openssl update | Closed | 2/17/2026 14:17 | Reinstalled agent. Job runs tonight, will check. |
| INC0040586 | Incident | 2/17/2026 14:25 | B. Lawrence | BASRPT01 | Reporting | Pension estimate letter shows wrong logo | Closed | 2/18/2026 17:25 | Old template in use, replaced. |
| INC0040597 | Incident | 2/19/2026 13:12 | Help desk | BAS application | Claims | Duplicate claim warning on secondary coverage claim | Closed | 2/20/2026 16:12 | Working as designed. Explained to examiner. |
| INC0040603 | Incident | 2/19/2026 13:22 | E. Jones | BASBAT01 | Batch | BAS050 failed on 2/17 cycle, app pool recycled | Closed | 2/19/2026 16:22 | Reran overnight by on-call. Recycle time moved out of the batch window. |
| CHG0040614 | Change | 2/20/2026 11:15 | T. Begay | BASDB01 | Recovery | Q1 restore test, BASDB01 and BASBAT01 to isolated lab | Closed | 2/21/2026 15:15 | Restored 2/21. Results in restore test record. |
| CHG0040623 | Change | 2/21/2026 20:00 | T. Begay | BAS servers | Patching | Feb Windows updates, APP/BAT/RPT Sat, DB Sun | Closed | 2/23/2026 02:00 | APP, BAT, DB done. RPT failed, see incident. |
| INC0040633 | Incident | 2/21/2026 23:18 | T. Begay | BASRPT01 | Patching | Feb cumulative update failed to install on BASRPT01 | Open |   | Rolled back by itself. Low disk space on C:. Need to clear space and retry. |
| INC0040643 | Incident | 2/23/2026 08:40 | E. Jones | BASBAT01 | Batch | BAS060 failed 2/20, PBM side refusing connections | Closed | 2/23/2026 10:22 | PBM had a firewall change. Second rerun went through. |
| INC0040646 | Incident | 2/23/2026 12:51 | B. Lawrence | BAS application | Pension | Direct deposit change form did not attach | Closed | 2/23/2026 13:21 | Re-scanned. |
| INC0040652 | Incident | 2/25/2026 08:20 | T. Begay | BASRPT01 | Server | Disk space alert, C: at 92% | Closed | 2/26/2026 11:20 | Deleted old dump files. |

## IS-07\_BAS\_Platform\_Standard\_rev5.docx

[Open the file](inputs/IS-07_BAS_Platform_Standard_rev5.docx) · Word document, 39 KB

**Northeast Ohio Allied Trades Benefit Funds**

**IS-07 BAS Platform Security and Processing Standard**

| **Revision** | **Effective** | **Approved by**                              | **Change**                                                                 |
|--------------|---------------|----------------------------------------------|----------------------------------------------------------------------------|
| 5            | 11/03/2025    | Gloria Elliott, Information Security Manager | Update limits shortened for internet-facing servers. Detection test added. |
| 4            | 04/14/2025    | Gloria Elliott, Information Security Manager | Offsite copy limit set at 24 hours.                                        |
| 3            | 06/10/2024    | Gloria Elliott, Information Security Manager | BASFTP01 moved to Linux.                                                   |

#### 1. Purpose

BAS holds the work history, health claims and pension records of about 14,000 participants and their families. It pays claims weekly and pensions monthly. This standard sets the minimum processing and security controls for the platform. It supports the Funds' duties under the HIPAA Security Rule and as fiduciary of the plans.

#### 2. Scope

Servers BASAPP01, BASBAT01, BASDB01, BASRPT01 and BASFTP01, the nightly batch cycle, and all partner files. User access is covered by IS-04 and reviewed separately.

#### 3. Batch processing

3.1 All jobs run as shown in the BAS Batch Schedule, complete by the deadline shown there, and start only after their predecessors have completed. A rerun that completes by the deadline meets this requirement.

3.2 Any job that fails or does not run is ticketed by 10:00 on the next business day after the batch date. The ticket records the cause.

#### 4. Partner files

4.1 Each load is balanced to the file trailer. Trailer records and dollars equal loaded plus rejected.

4.2 A file is loaded once. A repeat load is reversed and ticketed.

4.3 Rejected records are corrected or returned to the sender within 5 business days of the batch date. The batch date is day zero.

#### 5. Backup and recovery

5.1 Each server is backed up every night, weekends and holidays included. A failed backup is rerun successfully within 24 hours of its scheduled start. A backup that ends with a warning is good if verification is OK.

5.2 A copy of each backup reaches the offsite immutable store within 24 hours of the backup ending.

5.3 A restore test is done each quarter. All files and data needed to run BAS are restored and agree with the source.

5.4 Recovery time objective: 8 hours. Recovery point objective: 24 hours.

#### 6. Server configuration

| **Ref** | **Requirement**                 | **Windows**                                   | **Linux**                                                                         |
|---------|---------------------------------|-----------------------------------------------|-----------------------------------------------------------------------------------|
| 6.1     | TLS versions                    | TLS 1.0 and 1.1 off, TLS 1.2 on               | Not applicable (no web service)                                                   |
| 6.2     | SSH ciphers and MACs            | Not applicable                                | CTR or GCM ciphers only, no CBC. SHA-2 MACs only.                                 |
| 6.3     | SMB version 1                   | Off                                           | Not applicable                                                                    |
| 6.4     | SMB signing                     | Required                                      | Not applicable                                                                    |
| 6.5     | Remote administration           | Network Level Authentication on               | No direct root logon by SSH. No empty passwords. 4 or fewer tries per connection. |
| 6.6     | Account lockout                 | 5 or fewer bad attempts, 30 minutes or longer | Same                                                                              |
| 6.7     | Password length                 | 14 or more characters                         | Same                                                                              |
| 6.8     | Guest account                   | Disabled                                      | Not applicable                                                                    |
| 6.9     | Idle session lock or disconnect | 15 minutes or less                            | Same                                                                              |
| 6.10    | Local security log              | 1 GB or larger                                | auditd active                                                                     |
| 6.11    | Host firewall                   | On                                            | On                                                                                |
| 6.12    | Data volume encryption          | On                                            | On                                                                                |
| 6.13    | Mandatory access control        | Not applicable                                | SELinux enforcing                                                                 |

Exceptions are approved in writing by the Information Security Manager, with an end date. An exception that has passed its end date is a deviation.

#### 7. Malware protection

Real-time protection is on at all times on every server. Definitions are no more than 3 days old.

#### 8. Security updates

| **Funds severity** | **Internal servers** | **Internet-facing servers** |
|--------------------|----------------------|-----------------------------|
| Critical           | 14 days              | 7 days                      |
| High               | 30 days              | 30 days                     |
| Moderate           | 60 days              | 60 days                     |

Days are calendar days from the vendor's release date.

#### 9. Logging and detection

9.1 Every server sends its security events to the SIEM every day.

9.2 Attack and tamper events raise a SIEM alert within 15 minutes. The security desk acknowledges within 60 minutes of the alert. This is tested each quarter.

#### 10. Testing

Information Security tests these controls each quarter over the full population and reports findings to the Administrator and the trustees' Audit Committee.
