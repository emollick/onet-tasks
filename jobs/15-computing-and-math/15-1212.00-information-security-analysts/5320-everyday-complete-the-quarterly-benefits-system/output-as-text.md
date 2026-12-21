# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_Control\_Test\_2026-Q1.xlsx

[Open the file](output/BAS_Control_Test_2026-Q1.xlsx) · Excel workbook, 65 KB

**Sheet: Cover**

| Quarterly Control Test: BAS platform |   |   |   |
|---|---|---|---|
| Organization | Northeast Ohio Allied Trades Benefit Funds, Cleveland, OH |   |   |
| System | BAS (Benefit Administration System): contributions, eligibility, claims, pension |   |   |
| Test | 2026-Q1 |   |   |
| Test period | 12/01/2025 through 02/28/2026 |   |   |
| Point-in-time evidence as of | 03/02/2026 |   |   |
| Standard tested against | IS-07 BAS Platform Security and Processing Standard, rev 5 |   |   |
| Tested by | Austin Hollis |   |   |
| Date completed | 03/06/2026 |   |   |
| Reviewed by | Gloria Elliott, Information Security Manager |   |   |
| Overall conclusion | We tested 13 controls on BAS for December through February: 4 worked fully, 4 worked with isolated exceptions, and 5 cannot be relied on as they stand. The three pension files went out on time, every partner file balanced, and a test restore had BAS usable in under 7 hours. However, claims were … |   |   |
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
| BAT-01 | Scheduled batch jobs run, finish on time and run in order. | 349 expected runs, all tested (61 business days, 12 Sundays, 10 jobs) | 4 | Not effective | Built the expected runs from schedule rev 14 and the holiday list: five daily jobs x 61 business days = 305, BAS060 13, BAS070 13, BAS080 3 (12/24, 1/23, 2/25), BAS090 3, BAS095 12. Matched each to the run log by batch date and job, then compared the first good completion (RC 0 or 4) to the … | BAS\_batch\_schedule\_rev14.xlsx (Schedule, Holidays)<br>BAS\_batch\_run\_log\_Dec25-Feb26.csv | F-2026-01 |
| BAT-02 | Failed and missed jobs are ticketed. | 8 scheduled runs that failed (7) or did not run (1), all tested | 3 | Not effective | Took every scheduled run with RC 8 or higher, plus the one expected run missing from the log. Searched all tickets by job, server and date and compared the open time to 10:00 on the next business day.<br>On time with cause recorded (5): BAS040 12/9 INC0040353; BAS020 12/22 INC0040407; BAS010 1/6 … | BAS\_batch\_run\_log\_Dec25-Feb26.csv<br>BAS\_tickets\_Dec25-Feb26.csv<br>BAS\_batch\_schedule\_rev14.xlsx | F-2025-11 (carried forward) |
| INT-01 | Inbound files load completely. | 197 loads, all tested (44,382 trailer records, \$39,779,094.62) | 0 | Effective | For each load, recalculated trailer less loaded less rejected for records and for dollars. All 197 differences are zero on both.<br>Also confirmed that portal, lockbox and 837 files loaded on all 61 business days and the PPO file on the first business day of all 13 weeks, and that load totals agree … | BAS\_interface\_control\_totals\_Dec25-Feb26.csv<br>BAS\_batch\_run\_log\_Dec25-Feb26.csv | None |
| INT-02 | No file is loaded twice. | 197 loads, all tested | 1 | Effective with exceptions | Searched all loads for a repeated file name, SHA-256 hash, or records-and-dollars pair. All three checks find the same single pair: LBX\_4471\_20260203.txt.pgp, load 58385 (2/3) and load 58387 (2/4), 50 records and \$105,195.37 each. Searched the tickets for a reversal and found none. INC0040572 … | BAS\_interface\_control\_totals\_Dec25-Feb26.csv<br>BAS\_tickets\_Dec25-Feb26.csv | F-2026-02 |
| INT-03 | Rejected records are cleared promptly. | 43 loads with rejects, all tested (162 records, \$161,371.54) | 0 | Effective | Counted business days from batch date (day zero) to cleared date, skipping weekends and the four holidays. Line by line on WP INT-03.<br>41 loads cleared in 1 to 5 business days. Two loads from 2/26 (58444 and 58445, 7 records, \$3,866.57) were not cleared at 3/2; they were 2 business days old, with … | BAS\_interface\_control\_totals\_Dec25-Feb26.csv<br>BAS\_batch\_schedule\_rev14.xlsx (Holidays) | None |
| BKP-01 | Every BAS server is backed up nightly and copied offsite. | 450 server-nights (5 servers x 90 nights), 452 jobs, all tested | 12 | Not effective | Matched a job to every server and night; none missing. Then tested status, verification, reruns and hours from backup end to offsite copy. Working on WP BKP-01.<br>440 nights good first time (four ended in Warning with Verify OK). Two nights good on a rerun inside 24 hours: BASDB01 12/18 and … | BAS\_backup\_and\_restore\_evidence.xlsx (Job history)<br>BAS\_tickets\_Dec25-Feb26.csv | F-2026-07<br>F-2026-08 |
| BKP-02 | Backups restore completely and intact. | 46 source files, 12 tables, 1 database check, all tested | 3 | Not effective | Matched the two manifests on path and compared hashes; compared all 12 row counts; read the CHECKDB result.<br>43 of 46 files restored and 41 hashes agree. The two that differ, basbatch.log and scheduler.log, were written to on 2/20 after the restore point, so they are not exceptions. All 12 row … | BAS\_backup\_and\_restore\_evidence.xlsx (Restore test record, Source manifest, Restored manifest, Table row counts) | F-2026-03 |
| BKP-03 | BAS can be recovered in the time allowed. | 1 restore test, 2 servers (BASDB01, BASBAT01) | 0 | Effective | Recovery time: restore started 2/21 08:05, BAS usable 14:50 = 6h 45m (limit 8h).<br>Data loss: oldest restore point used ended 2/20 01:26, assumed outage 2/20 17:00 = 15h 34m (limit 24h). BASBAT01 was 15h 16m.<br>Limits of this test: the batch cycle was not run in the lab, and could not have opened … | BAS\_backup\_and\_restore\_evidence.xlsx (Restore test record) | None |
| CFG-01 | Servers are configured to the hardening standard. | 70 settings on 5 servers, all tested (the other 10 are in MAL-01) | 4 | Effective with exceptions | Compared each captured setting to the IS-07 section 6 limit, then checked each deviation against Approved Exceptions at 3/2/2026. Line by line on WP CFG-01.<br>65 meet the standard. aes128-cbc on BASFTP01 deviates but is covered by EX-2025-03 until 6/30/2026. Four deviations have no exception in … | BAS\_server\_evidence\_2026-03-02.xlsx (Config capture)<br>Approved Exceptions tab | F-2026-05<br>F-2026-11<br>F-2025-14 (carried forward) |
| MAL-01 | Malware protection is running and current. | 10 settings, 5 servers, all tested | 0 | Effective | Real-time protection is on at all five servers. Compared definition time to capture time. The oldest is BASRPT01, 2/28 21:50 against capture 3/2 08:13, about 1.4 days. The other four were updated within 10 hours of capture.<br>This shows 3/2/2026 only. It does not show the rest of the quarter. | BAS\_server\_evidence\_2026-03-02.xlsx (Config capture, Area = Malware) | None |
| PAT-01 | Security updates are installed on time. | 30 updates on 5 servers, all tested | 3 | Effective with exceptions | Counted calendar days from release to install, or to 3/2/2026 if not installed, against the section 8 limit. BASFTP01 is the only internet-facing server. Line by line on WP PAT-01.<br>27 pass. Two of those are not installed but still in time: BASRPT01 February .NET (High, limit 3/12) and BASFTP01 … | BAS\_server\_evidence\_2026-03-02.xlsx (Updates)<br>BAS\_tickets\_Dec25-Feb26.csv | F-2026-06<br>F-2026-10 |
| LOG-01 | All BAS servers send events to the SIEM every day. | 450 server-days (5 servers x 90 days), all tested | 12 | Effective with exceptions | Checked every daily count for zero or blank. All 12 zero days are BASBAT01, 1/25 to 2/5. INC0040551 says the log forwarder was on Manual start and did not come back after the 1/24 patch reboot. It was found on 2/6 while building a report.<br>The 2/6 count (14,312, against about 22,000 on a normal … | BAS\_server\_evidence\_2026-03-02.xlsx (SIEM daily events)<br>BAS\_tickets\_Dec25-Feb26.csv | F-2026-04 |
| LOG-02 | Attack and tamper events raise alerts. | 8 test events on 2/25/2026, all reviewed | 2 | Not effective | Measured fired to alert (limit 15 min) and alert to acknowledgement (limit 60 min) from Tuan Rivera's record.<br>Six passed. Alert times for events 1, 2, 4, 5, 6, 7 were 1, 4, 2, 6, 2 and 13 minutes; acknowledgement took 18, 21, 22, 25, 16 and 29 minutes.<br>No alert for event 3 (account added to … | BAS\_server\_evidence\_2026-03-02.xlsx (Detection test) | F-2026-04<br>F-2026-09 |

**Sheet: Exceptions**

| Exception log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per exception. Consecutive days with one cause may share a line if the dates and count are given. |   |   |   |   |   |   |   |
| No. | Test ID | Date(s) | Server, job, file or ticket | What was found | Required | Evidence reference | Finding no. |
| 1 | BAT-01 | 01/27/2026 | BASBAT01, BAS030 | Eligibility update failed at 20:05 (RC 12, tempdb full). The rerun completed 1/28 at 09:42:34, 3h 42m after the deadline. | Good completion by 06:00 next calendar day (IS-07 3.1, schedule rev 14) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, run\_id 771592 and 771602<br>INC0040538 | F-2026-01 |
| 2 | BAT-01 | 01/27/2026 | BASBAT01, BAS050 | Claims adjudication started at 21:30:04 and processed 339 records, before BAS030 had completed. It was not rerun. The next payment run was 1/28 at 23:00. | BAS050 starts only after BAS030 and BAS040 complete (IS-07 3.1) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, run\_id 771599, 771602, 771616 | F-2026-01 |
| 3 | BAT-01 | 02/11/2026 | BASBAT01, BAS030 | Eligibility update did not run. There is no start, failure or rerun in the log for this batch date. | Runs every business day, good completion by 06:00 next calendar day (IS-07 3.1) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, no row for batch\_date 2026-02-11 and BAS030 (next BAS030 is run\_id 771763, 2/12) | F-2026-01 |
| 4 | BAT-01 | 02/11/2026 | BASBAT01, BAS050 | Claims adjudication started at 21:30:06 and processed 495 records with no BAS030 that night. Claim payments ran at 23:00 the same night. | BAS050 starts only after BAS030 and BAS040 complete (IS-07 3.1) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, run\_id 771753 and 771755 | F-2026-01 |
| 5 | BAT-02 | 01/14/2026 | BASBAT01, BAS070 | No incident ticket. Claim payments failed at 23:04 (RC 8, EFT output share not available). On-call reran it and it completed 1/15 at 05:11. | Ticket by 10:00 on 01/15/2026, with cause (IS-07 3.2) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, run\_id 771488 and 771490<br>BAS\_tickets\_Dec25-Feb26.csv, no matching ticket | F-2025-11 |
| 6 | BAT-02 | 02/11/2026 | BASBAT01, BAS030 | No incident ticket for the eligibility update that did not run. | Ticket by 10:00 on 02/12/2026, with cause (IS-07 3.2) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, no row for this run<br>BAS\_tickets\_Dec25-Feb26.csv, no matching ticket | F-2025-11 |
| 7 | BAT-02 | 02/17/2026 | BASBAT01, BAS050<br>INC0040603 | Ticket opened 2/19 at 13:22, about 27 hours late. The job failed 2/17 at 21:32 and on-call reran it by 00:51. | Ticket by 10:00 on 02/18/2026 (IS-07 3.2) | BAS\_batch\_run\_log\_Dec25-Feb26.csv, run\_id 771792 and 771794<br>BAS\_tickets\_Dec25-Feb26.csv, INC0040603 | F-2025-11 |
| 8 | INT-02 | 02/04/2026<br>(first load 02/03/2026) | LBX\_4471\_20260203.txt.pgp<br>Loads 58385 and 58387 | Same lockbox file loaded on 2/3 and again on 2/4: same name, same hash, 50 records, \$105,195.37 each time. No reversal found. INC0040572 (2/12) corrected employer 4417 by hand; nothing shows the rest of the file was corrected. | Loaded once, or the repeat reversed and ticketed (IS-07 4.2) | BAS\_interface\_control\_totals\_Dec25-Feb26.csv, load\_id 58385 and 58387<br>BAS\_tickets\_Dec25-Feb26.csv, INC0040572 | F-2026-02 |
| 9 | BKP-01 | 02/10/2026 to 02/17/2026<br>(8 nights) | BASFTP01<br>Jobs 903673, 903678, 903683, 903688, 903693, 903698, 903703, 903708 | Eight nightly backups in a row failed, "Agent not responding", with no rerun. Last good backup was 2/9; the next was the full on 2/18. Ticket opened 2/17. | Good backup each night, or a good rerun within 24 hours (IS-07 5.1) | BAS\_backup\_and\_restore\_evidence.xlsx, Job history, jobs listed<br>INC0040584 | F-2026-08 |
| 10 | BKP-01 | 02/01/2026 | BASDB01<br>Job 903624 (weekly full, 663.7 GB) | Offsite copy completed 02/02/2026 04:39, 24h 35m after the backup ended at 04:03. | Offsite copy within 24 hours of the backup ending (IS-07 5.2) | BAS\_backup\_and\_restore\_evidence.xlsx, Job history, job 903624 | F-2026-07 |
| 11 | BKP-01 | 02/08/2026 | BASDB01<br>Job 903659 (weekly full, 670.4 GB) | Offsite copy completed 02/09/2026 04:53, 25h 11m after the backup ended at 03:41. | Offsite copy within 24 hours of the backup ending (IS-07 5.2) | BAS\_backup\_and\_restore\_evidence.xlsx, Job history, job 903659 | F-2026-07 |
| 12 | BKP-01 | 02/15/2026 | BASDB01<br>Job 903694 (weekly full, 677.1 GB) | Offsite copy completed 02/16/2026 05:18, 25h 53m after the backup ended at 03:24. | Offsite copy within 24 hours of the backup ending (IS-07 5.2) | BAS\_backup\_and\_restore\_evidence.xlsx, Job history, job 903694 | F-2026-07 |
| 13 | BKP-01 | 02/22/2026 | BASDB01<br>Job 903729 (weekly full, 683.8 GB) | Offsite copy completed 02/23/2026 05:57, 26h 29m after the backup ended at 03:27. | Offsite copy within 24 hours of the backup ending (IS-07 5.2) | BAS\_backup\_and\_restore\_evidence.xlsx, Job history, job 903729 | F-2026-07 |
| 14 | BKP-02 | 02/21/2026 | BASBAT01<br>D:\\BAS\\Secure\\funds\_inbound\_private.asc | Not restored. By its name, the Funds' private key used to open partner files. On the source server at 2/20, unchanged since 3/18/2025, but missing from the restore. D:\\BAS\\Secure is excluded from the backup. | Every file that existed at the restore point is restored (IS-07 5.3) | BAS\_backup\_and\_restore\_evidence.xlsx, Source manifest (no match on Restored manifest); Restore test record, "Backup selection, BASBAT01" | F-2026-03 |
| 15 | BKP-02 | 02/21/2026 | BASBAT01<br>D:\\BAS\\Secure\\keystore\_passphrase.dpapi | Not restored. By its name, the stored key passphrase. On the source server at 2/20, unchanged since 3/18/2025, but missing from the restore. D:\\BAS\\Secure is excluded from the backup. | Every file that existed at the restore point is restored (IS-07 5.3) | BAS\_backup\_and\_restore\_evidence.xlsx, Source manifest (no match on Restored manifest); Restore test record, "Backup selection, BASBAT01" | F-2026-03 |
| 16 | BKP-02 | 02/21/2026 | BASBAT01<br>D:\\BAS\\Secure\\bank\_ach\_public.asc | Not restored. By its name, the bank's public key for ACH files. On the source server at 2/20, unchanged since 3/18/2025, but missing from the restore. D:\\BAS\\Secure is excluded from the backup. | Every file that existed at the restore point is restored (IS-07 5.3) | BAS\_backup\_and\_restore\_evidence.xlsx, Source manifest (no match on Restored manifest); Restore test record, "Backup selection, BASBAT01" | F-2026-03 |
| 17 | CFG-01 | 03/02/2026 | BASFTP01 (internet-facing)<br>sshd PermitRootLogin | Set to "yes". Root can log on directly by SSH. No exception. | No direct root logon by SSH (IS-07 6.5) | BAS\_server\_evidence\_2026-03-02.xlsx, Config capture row 66 | F-2026-05 |
| 18 | CFG-01 | 03/02/2026 | BASAPP01<br>InactivityTimeoutSecs | Set to 1800 seconds (30 minutes). No exception. | 15 minutes (900 seconds) or less (IS-07 6.9) | BAS\_server\_evidence\_2026-03-02.xlsx, Config capture row 12 | F-2026-11 |
| 19 | CFG-01 | 03/02/2026 | BASBAT01<br>Security log MaximumSizeInBytes | Set to 20,971,520 bytes (20 MB). No exception. | 1 GB or larger (IS-07 6.10) | BAS\_server\_evidence\_2026-03-02.xlsx, Config capture row 29 | F-2026-11 |
| 20 | CFG-01 | 03/02/2026 | BASRPT01<br>TLS 1.0 Server Enabled | Set to 1 (on). Exception EX-2025-02 expired 1/31/2026 and has not been renewed. | TLS 1.0 off (IS-07 6.1). An expired exception is a deviation. | BAS\_server\_evidence\_2026-03-02.xlsx, Config capture row 50<br>Approved Exceptions, EX-2025-02 | F-2025-14 |
| 21 | PAT-01 | 03/02/2026<br>(limit 02/24/2026) | BASRPT01<br>2026-02 Cumulative Update for Windows Server 2016 | Critical. Released 2/10. Install failed 2/21 and the update is still missing at 20 days, 6 over the limit. | Critical, internal: 14 days (IS-07 8) | BAS\_server\_evidence\_2026-03-02.xlsx, Updates row 31<br>INC0040633 (open) | F-2026-06 |
| 22 | PAT-01 | 02/21/2026<br>(limit 02/12/2026) | BASRPT01<br>Security update for SQL Server Reporting Services | High. Released 1/13, installed 2/21. 39 days, 9 over the limit. | High: 30 days (IS-07 8) | BAS\_server\_evidence\_2026-03-02.xlsx, Updates row 29 | F-2026-10 |
| 23 | PAT-01 | 02/09/2026<br>(limit 02/03/2026) | BASFTP01 (internet-facing)<br>openssl security update | Critical. Released 1/27, installed 2/9. 13 days, 6 over the limit. | Critical, internet-facing: 7 days (IS-07 8) | BAS\_server\_evidence\_2026-03-02.xlsx, Updates row 24<br>CHG0040567 | F-2026-10 |
| 24 | LOG-01 | 01/25/2026 to 02/05/2026<br>(12 days) | BASBAT01 | Zero events in the SIEM on 12 days in a row. Log forwarder did not restart after the 1/24 patch reboot. Found by chance on 2/6. | Events to the SIEM every day (IS-07 9.1) | BAS\_server\_evidence\_2026-03-02.xlsx, SIEM daily events, rows 57 to 68<br>INC0040551 | F-2026-04 |
| 25 | LOG-02 | 02/25/2026 10:30 | BASBAT01<br>Test event 3: test account added to local Administrators | No alert raised. Event 4732 was in the SIEM at 10:31. | Alert within 15 minutes, acknowledged within 60 (IS-07 9.2) | BAS\_server\_evidence\_2026-03-02.xlsx, Detection test, event 3 | F-2026-09 |
| 26 | LOG-02 | 02/25/2026 13:30 | BASRPT01<br>Test event 8: log forwarder service stopped | No alert raised by 16:00, when the watch ended, 2.5 hours later. | Alert within 15 minutes, acknowledged within 60 (IS-07 9.2) | BAS\_server\_evidence\_2026-03-02.xlsx, Detection test, event 8 | F-2026-04 |
| 44 exceptions on 26 lines: BAT-01 4, BAT-02 3, INT-02 1, BKP-01 12, BKP-02 3, CFG-01 4, PAT-01 3, LOG-01 12, LOG-02 2. |   |   |   |   |   |   |   |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Group exceptions that share a cause. Rate on the Rating Scale tab. Numbering continues from F-2026-01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding no. | Title | Test ID(s) | Condition | Cause (say if not known) | Risk to the Funds | Likelihood (1-5) | Impact (1-5) | Score | Rating | Recommended action | Owner | Due date |
| F-2026-01 | Claims decided before the eligibility update finished | BAT-01 | On two of 61 nights claims adjudication (BAS050) ran without that night's eligibility update (BAS030).<br>1/27: BAS030 failed and was not good until 9:42 the next morning. 339 claim records had already been processed.<br>2/11: BAS030 never ran. 495 claim records were processed and the weekly … | BAS050 starts at its clock time whether or not BAS030 has finished. The log shows this both times; confirm in the scheduler setup.<br>1/27 failure: tempdb was full (INC0040538), and the rerun waited for approval the next morning.<br>2/11: NOT KNOWN why BAS030 did not run. No log entry, no ticket. | Claims may have been paid for people whose coverage had lapsed, or denied for people who were covered. The amount is not known. For scale, the claim files received those two nights came to \$358,635.58 in billed charges.<br>Likelihood 4: happened twice, nothing changed. Impact 3: wrong payments … | 4 | 3 | 12 | High | 1. Recheck the 834 claim records from 1/27 and 2/11 against current eligibility and correct any errors (with Cynthia Santos, Claims). Start now; aim for 3/20.<br>2. Make BAS050 wait for BAS030 and BAS040 to complete, and make every other job wait for its predecessors on the schedule.<br>3. Alert … | Edward Jones | 2026-04-05 |
| F-2026-02 | Lockbox file posted twice and not shown as reversed | INT-02 | The 2/3 lockbox file (50 records, \$105,195.37) was loaded on 2/3 and again on 2/4. BAS did not stop it. Employer 4417 reported a double payment on 2/12 and that one account was fixed by hand (INC0040572). Nothing shows the rest of the file was reversed or that anyone looked for it. (Exception 8) | NOT KNOWN why the file was picked up again. The bank may have sent it twice, or it may not have been cleared from the pickup folder. No check stopped a file that had already been loaded. | Employer accounts may be overstated by up to \$105,195.37, less whatever was corrected for employer 4417 (amount not in the ticket). That can hide unpaid contributions and may be in the February ledger posting of 2/27.<br>Likelihood 4: happened, nothing changed. Impact 3: wrong balances, under … | 4 | 3 | 12 | High | 1. Reverse the rest of load 58387. Leave out what was already corrected for employer 4417 so it is not reversed twice. Aim for 3/13.<br>2. Check the February ledger, employer statements and any hours posted from the second load.<br>3. Reject any file whose name or hash has been loaded before … | Brittany Lawrence | 2026-04-05 |
| F-2026-03 | Keys that open partner files are not backed up | BKP-02 | The Q1 restore brought back all data but not the three files in D:\\BAS\\Secure: the Funds' private key, its passphrase, and the bank's public key. That folder is excluded from the BASBAT01 backup. (Exceptions 14 to 16) | The backup job for BASBAT01 is set to exclude D:\\BAS\\Secure.<br>NOT KNOWN whether this was done on purpose to protect the keys, or whether another copy exists. | If BASBAT01 is lost and there is no other copy, the Funds cannot open contribution, lockbox or claims files until new keys are made and each partner switches over. Claims would stop, probably for days.<br>Likelihood 3: conditions are in place. Impact 4: benefits stop 1 to 3 days. | 3 | 4 | 12 | High | 1. Find out by 3/13 whether a second copy of the keys and passphrase exists.<br>2. Keep an encrypted copy of all three off BASBAT01, under two-person control. Do not just remove the exclusion, which would put the private key in every backup.<br>3. Store the passphrase itself as well. A .dpapi file … | Alan Scott | 2026-04-05 |
| F-2026-04 | A server can stop logging and nobody is told | LOG-01, LOG-02 | BASBAT01 sent nothing to the SIEM for 12 days, 1/25 to 2/5. It was found by chance on 2/6. On 2/25, after that was fixed, Tuan stopped the forwarder on BASRPT01 and again no alert was raised in 2.5 hours. (Exceptions 24 and 26) | The forwarder on BASBAT01 was set to Manual start and did not restart after the 1/24 patch reboot (INC0040551).<br>It went unseen because no working SIEM alert covers a server that goes quiet.<br>NOT KNOWN who set it to Manual, or when. | An intruder could switch off logging and work unseen. The 12 days of BASBAT01 security events did not reach the SIEM and may be gone for good, because the local log is only 20 MB (F-2026-11).<br>Likelihood 4: happened, still no alert. Impact 3: a control others depend on is lost. | 4 | 3 | 12 | High | 1. Add an alert, within 15 minutes, when a BAS server stops sending or its forwarder stops.<br>2. Confirm the forwarder is on Automatic start on all five servers (with Alan Scott).<br>3. Add "events arriving in the SIEM" to the checks before a patch change is closed.<br>4. Save whatever is left of … | Tuan Rivera | 2026-04-05 |
| F-2026-05 | Root can log on directly to the internet-facing server | CFG-01 | BASFTP01, the only BAS server facing the internet, allows root to log on directly by SSH. IS-07 6.5 forbids it and there is no exception. In the 2/25 test, root logon attempts from an outside address reached the server (stopped by a wrong password, and alerted in 6 minutes). (Exception 17) | NOT KNOWN. No ticket or exception mentions it. It is not among the open Q4 findings, so it may have changed since then. | Anyone on the internet can try passwords against the most powerful account on the server. Success would give control of the gateway and could stop partner files, and claims with them. Partner files are PGP encrypted, which limits exposure of health data.<br>Likelihood 3: conditions are in place. … | 3 | 4 | 12 | High | 1. Set PermitRootLogin to no and reload sshd. First confirm a named administrator can log on and use sudo. This is quick; aim for 3/13.<br>2. Search BASFTP01 logons in the SIEM for any successful root logon from outside (Tuan Rivera). All 90 days are there.<br>3. Find out when and why it was set to … | Alan Scott | 2026-04-05 |
| F-2026-06 | Critical February update missing on BASRPT01 | PAT-01 | The February Windows cumulative update (Critical) failed on 2/21 and was still missing on 3/2, 20 days after release against a limit of 14. INC0040633 is open. Disk space was cleared by 2/26 (INC0040652), but nothing shows a retry. (Exception 21) | Low disk space on C: (INC0040633).<br>NOT KNOWN why it was not retried after space was cleared. | Known holes stay open on a server that reports on participant data. The same server also still runs TLS 1.0 (F-2025-14). The next monthly update will fail too if the disk fills again.<br>Likelihood 4: happened, nothing changed. Impact 3: a control others depend on is lost. | 4 | 3 | 12 | High | 1. Retry now, with the February .NET update, which reaches its own limit on 3/12.<br>2. Give C: enough room to last, not just a one-time cleanup.<br>3. Check free space before each patch night, and reschedule a failed update inside its limit rather than waiting for the next month. | Alan Scott | 2026-04-05 |
| F-2026-07 | Weekly database copy reaches offsite storage late | BKP-01 | The offsite copy of the BASDB01 Sunday full backup missed the 24-hour limit on the last four Sundays tested: 24h 35m, 25h 11m, 25h 53m, 26h 29m. It has slowed every week since 12/7, when it took 20h 05m. All other offsite copies finished within 7 hours. (Exceptions 10 to 13) | The backup is growing: 610.0 GB on 12/7, 683.8 GB on 2/22. But size is up 12% and copy time 32%, so the copy is also running slower.<br>NOT KNOWN what is slowing it. | If the building or storage were lost before the copy finished, the newest full copy offsite would be a week old, and recovery would lean on a longer chain of daily backups. At about 35 minutes more each week it will keep missing.<br>Likelihood 5: every week now. Impact 2: copies do arrive, 35 … | 5 | 2 | 10 | Moderate | 1. Find out why the copy has slowed (line speed, throttling, other jobs on the same link).<br>2. Get the Sunday copy under 24 hours with room for growth: faster link, compression, or starting the copy sooner.<br>3. Alert when any offsite copy passes 20 hours. | Alan Scott | 2026-06-04 |
| F-2026-08 | BASFTP01 not backed up for eight nights | BKP-01 | Every BASFTP01 backup from 2/10 to 2/17 failed, with no rerun. The ticket was opened on 2/17, after the eighth failure. Good backups resumed 2/18 and have run every night since. (Exception 9) | The backup agent stopped working after the 2/9 openssl update (INC0040584). The change was closed after testing SFTP, not the backup (CHG0040567).<br>NOT KNOWN why it took a week to notice. Failures on BASDB01 (12/18) and BASAPP01 (1/22) were ticketed the same morning. | Had the gateway failed on 2/17, the newest copy would have been eight days old, so later changes and files would have to be redone or sent again.<br>Likelihood 3: agent repaired, but the next update could do it again. Impact 3: a control recovery depends on was lost. | 3 | 3 | 9 | Moderate | 1. Send an alert for any failed backup to a person each morning, and ticket it that day.<br>2. Run a test backup before closing a patch change on BASFTP01.<br>3. Find out where the failure notices for 2/10 to 2/16 went. | Alan Scott | 2026-06-04 |
| F-2026-09 | No alert when someone is made an administrator | LOG-02 | Tuan added a test account to local Administrators on BASBAT01 on 2/25. The event reached the SIEM in 1 minute but no alert was raised. The account was removed after 20 minutes. (Exception 25) | NOT KNOWN. Logging worked, so the gap is in the alert rule: missing, switched off, or not matching this server or group. | An intruder or insider could take full control of a BAS server without the security desk knowing.<br>Likelihood 3: conditions are in place. Impact 3: a control others depend on is lost. | 3 | 3 | 9 | Moderate | 1. Find and fix the rule for event 4732, and cover the same change on BASFTP01 (Linux). Do this with F-2026-04; it should not need the full 90 days.<br>2. Repeat test event 3 on all five servers.<br>3. Review 4732 events for BAS servers since 12/1 for changes nobody approved. BASBAT01 has no SIEM … | Tuan Rivera | 2026-06-04 |
| F-2026-10 | Two updates installed after their limit | PAT-01 | BASFTP01 openssl (Critical, internet-facing) took 13 days against a limit of 7. BASRPT01 Reporting Services (High) took 39 days against 30. Both are now installed. (Exceptions 22 and 23) | Both went in on a regular monthly patch night (2/9 and 2/21). That rhythm cannot meet the 7-day limit that came in with IS-07 rev 5 in November. Likely cause; confirm with Alan.<br>NOT KNOWN why Reporting Services was missed on 1/24, when the other January updates went onto the same server. | Known holes stay open longer than the Funds allow, including on the server facing the internet.<br>Likelihood 4: happened, nothing changed. Impact 2: both are now installed, 6 and 9 days over. | 4 | 2 | 8 | Moderate | 1. Patch Critical updates on BASFTP01 within 7 days of release, outside the monthly night.<br>2. Each week, compare open updates to their limit dates. Next up: BASFTP01 curl, limit 4/13.<br>3. After each patch night, reconcile what was installed to the list. | Alan Scott | 2026-06-04 |
| F-2026-11 | Two server settings are weaker than the standard | CFG-01 | BASAPP01 locks an idle session after 30 minutes; the limit is 15.<br>BASBAT01 keeps a 20 MB security log; the minimum is 1 GB. (Exceptions 18 and 19) | NOT KNOWN for either. 20 MB is the Windows default, so that setting may never have been applied or may have been reset. Neither is among the open Q4 findings. | An unattended session on the application server stays open longer. On BASBAT01, 20 MB holds only a short history, so when the SIEM feed stopped (F-2026-04) there was little local backup.<br>Likelihood 3: conditions are in place. Impact 3: the log is a backstop others depend on. | 3 | 3 | 9 | Moderate | 1. Set BASAPP01 InactivityTimeoutSecs to 900 and the BASBAT01 security log to 1 GB or more. Do the log first.<br>2. Set both by group policy so they hold.<br>3. Compare all five servers to IS-07 section 6 each month, not only at the quarterly test. | Alan Scott | 2026-06-04 |
| F-2025-11 | Failed batch jobs still not ticketed (carried forward, overdue) | BAT-02 | 3 of 8 failed or missed runs were not ticketed as required. BAS070 1/14 and BAS030 2/11 have no ticket; BAS050 2/17 was ticketed about 27 hours late. Last quarter it was 4 of 9. The fix was due 1/31, and two of the three are after that date. (Exceptions 5 to 7) | Two of the three (1/14, 2/17) were fixed overnight by on-call with no timely ticket. The agreed fix, checking the run log each morning, cannot show a job that never started, as on 2/11.<br>NOT KNOWN: why the EFT share was down on 1/14, and whether the morning check is being done. | Problems are fixed or missed without anyone looking into them. No record shows anyone noticed the 2/11 miss, and claims were paid that night.<br>Likelihood 5: both quarters. Impact 3: other controls depend on it.<br>Was Moderate in Q4. Scored High now because it repeated and hid the 2/11 miss. | 5 | 3 | 15 | High | 1. Open the two missing tickets now and record the causes.<br>2. Each morning, compare the schedule to the run log, so a job that never ran shows up. Sign and keep the check.<br>3. On-call opens the ticket when they rerun a job, not the next day.<br>4. If the scheduler can do it, create the ticket … | Edward Jones | 2026-04-05 |
| F-2025-14 | TLS 1.0 still on at BASRPT01 (carried forward, overdue) | CFG-01 | TLS 1.0 was still on at 3/2/2026. The fix was due 1/31/2026, and exception EX-2025-02 expired the same day. There is no approval for it now. (Exception 20) | It was left on for an old report client used by Pension.<br>NOT KNOWN whether the client has been replaced. No ticket or change mentions it. | Report traffic with participant data can use outdated encryption that could be broken by someone on the internal network.<br>Likelihood 3: conditions are in place. Impact 3: a control others depend on is weakened. Rating unchanged from Q4. | 3 | 3 | 9 | Moderate | 1. Confirm with Pension whether the old client is still in use. If not, turn TLS 1.0 off now.<br>2. If it is, replace it, then turn TLS 1.0 off and test the reports.<br>3. If that will take time, ask Gloria Elliott for a new dated exception by 3/20. Do not leave it uncovered. | Alan Scott | 2026-06-04 |
| Score, rating and due date are formulas. Due date = report date 03/06/2026 plus 30 days (High) or 90 days (Moderate). April 5 is a Sunday and April 3 a holiday, so the last working day for High items is Thursday, April 2. Earlier dates inside an action are suggested targets.<br>F-2025-11 and … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Prior Findings**

| Open findings from the 2025-Q4 test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Retest each from this quarter's results. Status: Closed, Open, or Overdue. |   |   |   |   |   |   |   |   |
| Finding no. | Test ID | Finding | Rating | Agreed action | Owner | Due date | Retest result this quarter | Status |
| F-2025-11 | BAT-02 | 4 of 9 failed batch jobs had no incident ticket. | Moderate | Batch Operations to check the run log every morning and ticket every failure. | Edward Jones | 2026-01-31 | Not fixed. 3 of 8 failed or missed runs were not ticketed as required: no ticket for BAS070 1/14 or BAS030 2/11, late ticket for BAS050 2/17. Two of the three are after the 1/31 due date. Carried forward on Findings, now scored High. | Overdue |
| F-2025-12 | INT-03 | 9 of 37 loads with rejects took more than 5 business days to clear. | Moderate | Weekly reject queue review by Contributions and Claims. | Brittany Lawrence | 2025-12-31 | Fixed. All 43 loads with rejects were within the limit: 41 cleared in 1 to 5 business days, and 2 loads from 2/26 were 2 business days old at 3/2. No exceptions in INT-03. | Closed |
| F-2025-13 | PAT-01 | 2 of 5 updates on BASDB01 were installed late. | High | Add a Sunday maintenance window for BASDB01. | Alan Scott | 2025-12-31 | Fixed. All 6 BASDB01 updates were installed on a Sunday, 12 days after release (12/21, 1/25, 2/22), inside the 14- and 30-day limits. Late updates on BASRPT01 and BASFTP01 are separate new findings, F-2026-06 and F-2026-10. | Closed |
| F-2025-14 | CFG-01 | TLS 1.0 enabled on BASRPT01 for an old report client. Exception EX-2025-02 granted to allow time to replace it. | Moderate | Replace the client and turn TLS 1.0 off. | Alan Scott | 2026-01-31 | Not fixed. TLS 1.0 was still on at 3/2/2026. EX-2025-02 expired 1/31/2026 and was not renewed, so nothing covers it. Carried forward on Findings. | Overdue |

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

**Sheet: WP BAT-01**

| Workpaper: BAT-01 expected runs matched to the run log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 349 expected runs. Return codes are listed in run order where there was a rerun. |   |   |   |   |   |   |   |   |
| Batch date | Job | First start | Return code(s) | First good completion | Deadline | Predecessor(s) and good completion | Run ID(s) | Result |
| 2025-12-01 | BAS010 | 2025-12-01 18:30 | 0 | 2025-12-01 18:34 | 2025-12-02 06:00 | None | 771038 | Pass |
| 2025-12-01 | BAS020 | 2025-12-01 19:00 | 0 | 2025-12-01 19:13 | 2025-12-02 06:00 | BAS010 12/01 18:34:04 | 771041 | Pass |
| 2025-12-01 | BAS030 | 2025-12-01 20:00 | 0 | 2025-12-01 20:18 | 2025-12-02 06:00 | BAS020 12/01 19:13:20 | 771043 | Pass |
| 2025-12-01 | BAS040 | 2025-12-01 20:30 | 0 | 2025-12-01 20:54 | 2025-12-02 06:00 | BAS010 12/01 18:34:04 | 771044 | Pass |
| 2025-12-01 | BAS050 | 2025-12-01 21:30 | 0 | 2025-12-01 22:14 | 2025-12-02 06:00 | BAS030 12/01 20:18:32; BAS040 12/01 20:54:13 | 771047 | Pass |
| 2025-12-02 | BAS010 | 2025-12-02 18:30 | 0 | 2025-12-02 18:35 | 2025-12-03 06:00 | None | 771048 | Pass |
| 2025-12-02 | BAS020 | 2025-12-02 19:00 | 0 | 2025-12-02 19:15 | 2025-12-03 06:00 | BAS010 12/02 18:35:08 | 771050 | Pass |
| 2025-12-02 | BAS030 | 2025-12-02 20:00 | 0 | 2025-12-02 20:17 | 2025-12-03 06:00 | BAS020 12/02 19:15:30 | 771054 | Pass |
| 2025-12-02 | BAS040 | 2025-12-02 20:30 | 0 | 2025-12-02 20:52 | 2025-12-03 06:00 | BAS010 12/02 18:35:08 | 771058 | Pass |
| 2025-12-02 | BAS050 | 2025-12-02 21:30 | 0 | 2025-12-02 22:23 | 2025-12-03 06:00 | BAS030 12/02 20:17:50; BAS040 12/02 20:52:11 | 771059 | Pass |
| 2025-12-03 | BAS010 | 2025-12-03 18:30 | 0 | 2025-12-03 18:38 | 2025-12-04 06:00 | None | 771063 | Pass |
| 2025-12-03 | BAS020 | 2025-12-03 19:00 | 0 | 2025-12-03 19:20 | 2025-12-04 06:00 | BAS010 12/03 18:38:14 | 771064 | Pass |
| 2025-12-03 | BAS030 | 2025-12-03 20:00 | 0 | 2025-12-03 20:23 | 2025-12-04 06:00 | BAS020 12/03 19:20:03 | 771068 | Pass |
| 2025-12-03 | BAS040 | 2025-12-03 20:30 | 0 | 2025-12-03 20:55 | 2025-12-04 06:00 | BAS010 12/03 18:38:14 | 771072 | Pass |
| 2025-12-03 | BAS050 | 2025-12-03 21:30 | 0 | 2025-12-03 22:15 | 2025-12-04 06:00 | BAS030 12/03 20:23:37; BAS040 12/03 20:55:35 | 771075 | Pass |
| 2025-12-03 | BAS070 | 2025-12-03 23:00 | 0 | 2025-12-03 23:26 | 2025-12-04 06:00 | BAS050 12/03 22:15:14 | 771078 | Pass |
| 2025-12-04 | BAS010 | 2025-12-04 18:30 | 0 | 2025-12-04 18:39 | 2025-12-05 06:00 | None | 771079 | Pass |
| 2025-12-04 | BAS020 | 2025-12-04 19:00 | 4 | 2025-12-04 19:14 | 2025-12-05 06:00 | BAS010 12/04 18:39:36 | 771080 | Pass |
| 2025-12-04 | BAS030 | 2025-12-04 20:00 | 0 | 2025-12-04 20:16 | 2025-12-05 06:00 | BAS020 12/04 19:14:36 | 771082 | Pass |
| 2025-12-04 | BAS040 | 2025-12-04 20:30 | 0 | 2025-12-04 20:44 | 2025-12-05 06:00 | BAS010 12/04 18:39:36 | 771083 | Pass |
| 2025-12-04 | BAS050 | 2025-12-04 21:30 | 0 | 2025-12-04 22:06 | 2025-12-05 06:00 | BAS030 12/04 20:16:08; BAS040 12/04 20:44:32 | 771087 | Pass |
| 2025-12-05 | BAS010 | 2025-12-05 18:30 | 0 | 2025-12-05 18:39 | 2025-12-06 06:00 | None | 771089 | Pass |
| 2025-12-05 | BAS020 | 2025-12-05 19:00 | 0 | 2025-12-05 19:22 | 2025-12-06 06:00 | BAS010 12/05 18:39:28 | 771093 | Pass |
| 2025-12-05 | BAS030 | 2025-12-05 20:00 | 0 | 2025-12-05 20:16 | 2025-12-06 06:00 | BAS020 12/05 19:22:15 | 771094 | Pass |
| 2025-12-05 | BAS040 | 2025-12-05 20:30 | 0 | 2025-12-05 20:43 | 2025-12-06 06:00 | BAS010 12/05 18:39:28 | 771097 | Pass |
| 2025-12-05 | BAS050 | 2025-12-05 21:30 | 0 | 2025-12-05 22:29 | 2025-12-06 06:00 | BAS030 12/05 20:16:48; BAS040 12/05 20:43:22 | 771100 | Pass |
| 2025-12-05 | BAS060 | 2025-12-05 22:30 | 0 | 2025-12-05 22:38 | 2025-12-06 06:00 | BAS030 12/05 20:16:48 | 771102 | Pass |
| 2025-12-07 | BAS095 | 2025-12-07 12:00 | 0 | 2025-12-07 13:45 | 2025-12-07 18:00 | None | 771103 | Pass |
| 2025-12-08 | BAS010 | 2025-12-08 18:30 | 0 | 2025-12-08 18:39 | 2025-12-09 06:00 | None | 771107 | Pass |
| 2025-12-08 | BAS020 | 2025-12-08 19:00 | 0 | 2025-12-08 19:19 | 2025-12-09 06:00 | BAS010 12/08 18:39:00 | 771109 | Pass |
| 2025-12-08 | BAS030 | 2025-12-08 20:00 | 0 | 2025-12-08 20:19 | 2025-12-09 06:00 | BAS020 12/08 19:19:26 | 771111 | Pass |
| 2025-12-08 | BAS040 | 2025-12-08 20:30 | 0 | 2025-12-08 20:49 | 2025-12-09 06:00 | BAS010 12/08 18:39:00 | 771113 | Pass |
| 2025-12-08 | BAS050 | 2025-12-08 21:30 | 0 | 2025-12-08 22:20 | 2025-12-09 06:00 | BAS030 12/08 20:19:49; BAS040 12/08 20:49:54 | 771115 | Pass |
| 2025-12-09 | BAS010 | 2025-12-09 18:30 | 0 | 2025-12-09 18:37 | 2025-12-10 06:00 | None | 771116 | Pass |
| 2025-12-09 | BAS020 | 2025-12-09 19:00 | 4 | 2025-12-09 19:12 | 2025-12-10 06:00 | BAS010 12/09 18:37:48 | 771120 | Pass |
| 2025-12-09 | BAS030 | 2025-12-09 20:00 | 0 | 2025-12-09 20:15 | 2025-12-10 06:00 | BAS020 12/09 19:12:09 | 771123 | Pass |
| 2025-12-09 | BAS040 | 2025-12-09 20:30 | 12, 4 | 2025-12-09 21:13 | 2025-12-10 06:00 | BAS010 12/09 18:37:48 | 771126, 771130 | Pass |
| 2025-12-09 | BAS050 | 2025-12-09 21:30 | 0 | 2025-12-09 22:08 | 2025-12-10 06:00 | BAS030 12/09 20:15:16; BAS040 12/09 21:13:18 | 771132 | Pass |
| 2025-12-10 | BAS010 | 2025-12-10 18:30 | 0 | 2025-12-10 18:34 | 2025-12-11 06:00 | None | 771136 | Pass |
| 2025-12-10 | BAS020 | 2025-12-10 19:00 | 0 | 2025-12-10 19:12 | 2025-12-11 06:00 | BAS010 12/10 18:34:48 | 771140 | Pass |
| 2025-12-10 | BAS030 | 2025-12-10 20:00 | 0 | 2025-12-10 20:21 | 2025-12-11 06:00 | BAS020 12/10 19:12:12 | 771144 | Pass |
| 2025-12-10 | BAS040 | 2025-12-10 20:30 | 0 | 2025-12-10 20:45 | 2025-12-11 06:00 | BAS010 12/10 18:34:48 | 771145 | Pass |
| 2025-12-10 | BAS050 | 2025-12-10 21:30 | 0 | 2025-12-10 22:18 | 2025-12-11 06:00 | BAS030 12/10 20:21:48; BAS040 12/10 20:45:59 | 771149 | Pass |
| 2025-12-10 | BAS070 | 2025-12-10 23:00 | 0 | 2025-12-10 23:26 | 2025-12-11 06:00 | BAS050 12/10 22:18:28 | 771150 | Pass |
| 2025-12-11 | BAS010 | 2025-12-11 18:30 | 0 | 2025-12-11 18:37 | 2025-12-12 06:00 | None | 771154 | Pass |
| 2025-12-11 | BAS020 | 2025-12-11 19:00 | 0 | 2025-12-11 19:24 | 2025-12-12 06:00 | BAS010 12/11 18:37:57 | 771158 | Pass |
| 2025-12-11 | BAS030 | 2025-12-11 20:00 | 0 | 2025-12-11 20:23 | 2025-12-12 06:00 | BAS020 12/11 19:24:56 | 771161 | Pass |
| 2025-12-11 | BAS040 | 2025-12-11 20:30 | 4 | 2025-12-11 20:45 | 2025-12-12 06:00 | BAS010 12/11 18:37:57 | 771163 | Pass |
| 2025-12-11 | BAS050 | 2025-12-11 21:30 | 0 | 2025-12-11 22:28 | 2025-12-12 06:00 | BAS030 12/11 20:23:52; BAS040 12/11 20:45:40 | 771167 | Pass |
| 2025-12-12 | BAS010 | 2025-12-12 18:30 | 0 | 2025-12-12 18:36 | 2025-12-13 06:00 | None | 771169 | Pass |
| 2025-12-12 | BAS020 | 2025-12-12 19:00 | 0 | 2025-12-12 19:11 | 2025-12-13 06:00 | BAS010 12/12 18:36:53 | 771173 | Pass |
| 2025-12-12 | BAS030 | 2025-12-12 20:00 | 0 | 2025-12-12 20:22 | 2025-12-13 06:00 | BAS020 12/12 19:11:14 | 771176 | Pass |
| 2025-12-12 | BAS040 | 2025-12-12 20:30 | 0 | 2025-12-12 20:43 | 2025-12-13 06:00 | BAS010 12/12 18:36:53 | 771178 | Pass |
| 2025-12-12 | BAS050 | 2025-12-12 21:30 | 0 | 2025-12-12 22:04 | 2025-12-13 06:00 | BAS030 12/12 20:22:30; BAS040 12/12 20:43:04 | 771180 | Pass |
| 2025-12-12 | BAS060 | 2025-12-12 22:30 | 0 | 2025-12-12 22:39 | 2025-12-13 06:00 | BAS030 12/12 20:22:30 | 771182 | Pass |
| 2025-12-14 | BAS095 | 2025-12-14 12:00 | 0 | 2025-12-14 14:24 | 2025-12-14 18:00 | None | 771183 | Pass |
| 2025-12-15 | BAS010 | 2025-12-15 18:30 | 0 | 2025-12-15 18:34 | 2025-12-16 06:00 | None | 771184 | Pass |

… (292 more rows in the original file)

**Sheet: WP INT-03**

| Workpaper: INT-03 age of rejected records |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 43 loads with rejects. Batch date is day zero. Holidays skipped: 12/25, 1/1, 1/19, 2/16. Limit is 5 business days. |   |   |   |   |   |   |   |   |
| Load ID | Batch date | File | Source | Rejected records | Rejected amount | Cleared | Business days | Result |
| 58227 | 2025-12-04 | LBX\_4471\_20251204.txt.pgp | Lakeshore Commerce Bank lockbox | 1 | 1521.21 | 2025-12-05 | 1 | Pass |
| 58239 | 2025-12-09 | PORTAL\_CONTR\_20251209.txt.pgp | Employer portal | 4 | 8503.6 | 2025-12-10 | 1 | Pass |
| 58241 | 2025-12-09 | CLM837\_202512090511.x12.pgp | Claims clearinghouse | 5 | 3720.82 | 2025-12-15 | 4 | Pass |
| 58248 | 2025-12-11 | CLM837\_202512110451.x12.pgp | Claims clearinghouse | 3 | 1349.69 | 2025-12-12 | 1 | Pass |
| 58256 | 2025-12-15 | CLM837\_202512150136.x12.pgp | Claims clearinghouse | 3 | 1297.53 | 2025-12-22 | 5 | Pass |
| 58261 | 2025-12-16 | CLM837\_202512161810.x12.pgp | Claims clearinghouse | 2 | 954.35 | 2025-12-18 | 2 | Pass |
| 58265 | 2025-12-18 | PORTAL\_CONTR\_20251218.txt.pgp | Employer portal | 4 | 6306.28 | 2025-12-23 | 3 | Pass |
| 58268 | 2025-12-18 | CLM837\_202512181748.x12.pgp | Claims clearinghouse | 2 | 1259.93 | 2025-12-19 | 1 | Pass |
| 58270 | 2025-12-19 | LBX\_4471\_20251219.txt.pgp | Lakeshore Commerce Bank lockbox | 1 | 2146.41 | 2025-12-22 | 1 | Pass |
| 58272 | 2025-12-19 | CLM837\_202512191024.x12.pgp | Claims clearinghouse | 4 | 1058.51 | 2025-12-24 | 3 | Pass |
| 58273 | 2025-12-22 | PORTAL\_CONTR\_20251222.txt.pgp | Employer portal | 4 | 5579.69 | 2025-12-26 | 3 | Pass |
| 58281 | 2025-12-23 | CLM837\_202512231342.x12.pgp | Claims clearinghouse | 6 | 3725.88 | 2025-12-24 | 1 | Pass |
| 58284 | 2025-12-24 | CLM837\_202512240759.x12.pgp | Claims clearinghouse | 5 | 2991.83 | 2025-12-29 | 2 | Pass |
| 58285 | 2025-12-26 | PORTAL\_CONTR\_20251226.txt.pgp | Employer portal | 2 | 2084.22 | 2025-12-30 | 2 | Pass |
| 58287 | 2025-12-26 | CLM837\_202512260631.x12.pgp | Claims clearinghouse | 2 | 1186.88 | 2026-01-02 | 4 | Pass |
| 58316 | 2026-01-07 | CLM837\_202601070248.x12.pgp | Claims clearinghouse | 6 | 2084.31 | 2026-01-13 | 4 | Pass |
| 58318 | 2026-01-08 | LBX\_4471\_20260108.txt.pgp | Lakeshore Commerce Bank lockbox | 4 | 7379.58 | 2026-01-09 | 1 | Pass |
| 58319 | 2026-01-08 | CLM837\_202601080329.x12.pgp | Claims clearinghouse | 9 | 6276.72 | 2026-01-12 | 2 | Pass |
| 58330 | 2026-01-13 | PORTAL\_CONTR\_20260113.txt.pgp | Employer portal | 1 | 1455.09 | 2026-01-14 | 1 | Pass |
| 58334 | 2026-01-14 | PORTAL\_CONTR\_20260114.txt.pgp | Employer portal | 3 | 4840.29 | 2026-01-22 | 5 | Pass |
| 58337 | 2026-01-15 | PORTAL\_CONTR\_20260115.txt.pgp | Employer portal | 4 | 3251.76 | 2026-01-16 | 1 | Pass |
| 58339 | 2026-01-15 | CLM837\_202601150818.x12.pgp | Claims clearinghouse | 3 | 965.61 | 2026-01-20 | 2 | Pass |
| 58341 | 2026-01-16 | PORTAL\_CONTR\_20260116.txt.pgp | Employer portal | 4 | 6851.15 | 2026-01-20 | 1 | Pass |
| 58342 | 2026-01-16 | LBX\_4471\_20260116.txt.pgp | Lakeshore Commerce Bank lockbox | 3 | 6354.53 | 2026-01-20 | 1 | Pass |
| 58348 | 2026-01-20 | CLM837\_202601200516.x12.pgp | Claims clearinghouse | 5 | 3607.12 | 2026-01-21 | 1 | Pass |
| 58357 | 2026-01-23 | PORTAL\_CONTR\_20260123.txt.pgp | Employer portal | 3 | 6055.24 | 2026-01-27 | 2 | Pass |
| 58361 | 2026-01-26 | LBX\_4471\_20260126.txt.pgp | Lakeshore Commerce Bank lockbox | 4 | 5847.9 | 2026-01-27 | 1 | Pass |
| 58378 | 2026-01-30 | CLM837\_202601301111.x12.pgp | Claims clearinghouse | 8 | 4397.16 | 2026-02-02 | 1 | Pass |
| 58386 | 2026-02-03 | CLM837\_202602031828.x12.pgp | Claims clearinghouse | 1 | 253.36 | 2026-02-09 | 4 | Pass |
| 58392 | 2026-02-05 | LBX\_4471\_20260205.txt.pgp | Lakeshore Commerce Bank lockbox | 4 | 7268.3 | 2026-02-09 | 2 | Pass |
| 58398 | 2026-02-06 | CLM837\_202602060321.x12.pgp | Claims clearinghouse | 1 | 392.27 | 2026-02-13 | 5 | Pass |
| 58399 | 2026-02-09 | PORTAL\_CONTR\_20260209.txt.pgp | Employer portal | 4 | 11060.9 | 2026-02-10 | 1 | Pass |
| 58409 | 2026-02-11 | CLM837\_202602110123.x12.pgp | Claims clearinghouse | 5 | 2661.52 | 2026-02-12 | 1 | Pass |
| 58410 | 2026-02-12 | PORTAL\_CONTR\_20260212.txt.pgp | Employer portal | 4 | 6246.54 | 2026-02-17 | 2 | Pass |
| 58413 | 2026-02-12 | CLM837\_202602120714.x12.pgp | Claims clearinghouse | 7 | 4246.91 | 2026-02-17 | 2 | Pass |
| 58415 | 2026-02-13 | LBX\_4471\_20260213.txt.pgp | Lakeshore Commerce Bank lockbox | 3 | 8293.3 | 2026-02-18 | 2 | Pass |
| 58423 | 2026-02-18 | CLM837\_202602180040.x12.pgp | Claims clearinghouse | 1 | 185.42 | 2026-02-23 | 3 | Pass |
| 58427 | 2026-02-19 | CLM837\_202602191523.x12.pgp | Claims clearinghouse | 9 | 5052.21 | 2026-02-24 | 3 | Pass |
| 58434 | 2026-02-23 | CLM837\_202602231955.x12.pgp | Claims clearinghouse | 8 | 5108.6 | 2026-02-25 | 2 | Pass |
| 58444 | 2026-02-26 | LBX\_4471\_20260226.txt.pgp | Lakeshore Commerce Bank lockbox | 1 | 1465.86 | Not cleared | 2 | Pass: still inside the limit at 03/02/2026 |
| 58445 | 2026-02-26 | CLM837\_202602260338.x12.pgp | Claims clearinghouse | 6 | 2400.71 | Not cleared | 2 | Pass: still inside the limit at 03/02/2026 |
| 58447 | 2026-02-27 | LBX\_4471\_20260227.txt.pgp | Lakeshore Commerce Bank lockbox | 2 | 2755.34 | 2026-03-02 | 1 | Pass |
| 58448 | 2026-02-27 | CLM837\_202602271240.x12.pgp | Claims clearinghouse | 1 | 927.01 | 2026-03-02 | 1 | Pass |

**Sheet: WP BKP-01**

| Workpaper: BKP-01 jobs that needed a closer look |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every failed, rerun or warning job, plus all 12 BASDB01 weekly fulls. The other jobs in the history were Success, Verify OK, and copied offsite within 7 hours. |   |   |   |   |   |   |   |   |   |   |
| Job ID | Server | Type | Scheduled start | Ended | Status | Size GB | Offsite copy completed | Hours to offsite | Message | Result |
| 903342 | BASDB01 | Full | 2025-12-07 00:30 | 2025-12-07 04:10 | Success | 610 | 2025-12-08 00:16 | 20.09 |   | Pass |
| 903370 | BASRPT01 | Incremental | 2025-12-12 02:30 | 2025-12-12 02:56 | Warning | 11.2 | 2025-12-12 09:10 | 6.23 | VSS writer retry, completed on second attempt | Pass: warning with Verify OK |
| 903377 | BASDB01 | Full | 2025-12-14 00:30 | 2025-12-14 03:23 | Success | 616.7 | 2025-12-14 23:59 | 20.59 |   | Pass |
| 903397 | BASDB01 | Incremental | 2025-12-18 00:30 | 2025-12-18 00:33 | Failed |   |   |   | Repository free space below minimum | Pass: good rerun within 24 hours |
| 903398 | BASDB01 | Incremental | 2025-12-18 00:30 | 2025-12-18 07:06 | Success | 70.3 | 2025-12-18 10:02 | 2.92 | Rerun | Pass |
| 903413 | BASDB01 | Full | 2025-12-21 00:30 | 2025-12-21 04:02 | Success | 623.4 | 2025-12-22 01:02 | 20.98 |   | Pass |
| 903448 | BASDB01 | Full | 2025-12-28 00:30 | 2025-12-28 03:49 | Success | 630.1 | 2025-12-29 01:37 | 21.8 |   | Pass |
| 903483 | BASDB01 | Full | 2026-01-04 00:30 | 2026-01-04 03:56 | Success | 636.8 | 2026-01-05 02:14 | 22.3 |   | Pass |
| 903510 | BASAPP01 | Incremental | 2026-01-09 02:00 | 2026-01-09 02:17 | Warning | 9.2 | 2026-01-09 05:37 | 3.33 | VSS writer retry, completed on second attempt | Pass: warning with Verify OK |
| 903518 | BASDB01 | Full | 2026-01-11 00:30 | 2026-01-11 04:00 | Success | 643.5 | 2026-01-12 02:54 | 22.9 |   | Pass |
| 903553 | BASDB01 | Full | 2026-01-18 00:30 | 2026-01-18 04:03 | Success | 650.3 | 2026-01-19 03:15 | 23.2 |   | Pass |
| 903575 | BASAPP01 | Incremental | 2026-01-22 02:00 | 2026-01-22 02:01 | Failed |   |   |   | VSS snapshot creation failed | Pass: good rerun within 24 hours |
| 903576 | BASAPP01 | Incremental | 2026-01-22 02:00 | 2026-01-22 08:01 | Success | 8.8 | 2026-01-22 10:24 | 2.38 | Rerun | Pass |
| 903589 | BASDB01 | Full | 2026-01-25 00:30 | 2026-01-25 03:59 | Success | 657 | 2026-01-26 03:41 | 23.69 |   | Pass |
| 903624 | BASDB01 | Full | 2026-02-01 00:30 | 2026-02-01 04:03 | Success | 663.7 | 2026-02-02 04:39 | 24.6 |   | Exception: offsite copy late |
| 903637 | BASRPT01 | Incremental | 2026-02-03 02:30 | 2026-02-03 03:01 | Warning | 8.6 | 2026-02-03 09:40 | 6.64 | VSS writer retry, completed on second attempt | Pass: warning with Verify OK |
| 903659 | BASDB01 | Full | 2026-02-08 00:30 | 2026-02-08 03:41 | Success | 670.4 | 2026-02-09 04:53 | 25.19 |   | Exception: offsite copy late |
| 903673 | BASFTP01 | Incremental | 2026-02-10 03:00 | 2026-02-10 03:04 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903678 | BASFTP01 | Incremental | 2026-02-11 03:00 | 2026-02-11 03:04 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903683 | BASFTP01 | Incremental | 2026-02-12 03:00 | 2026-02-12 03:01 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903688 | BASFTP01 | Incremental | 2026-02-13 03:00 | 2026-02-13 03:01 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903693 | BASFTP01 | Incremental | 2026-02-14 03:00 | 2026-02-14 03:01 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903694 | BASDB01 | Full | 2026-02-15 00:30 | 2026-02-15 03:24 | Success | 677.1 | 2026-02-16 05:18 | 25.9 |   | Exception: offsite copy late |
| 903698 | BASFTP01 | Full | 2026-02-15 03:00 | 2026-02-15 03:03 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903703 | BASFTP01 | Incremental | 2026-02-16 03:00 | 2026-02-16 03:03 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903708 | BASFTP01 | Incremental | 2026-02-17 03:00 | 2026-02-17 03:02 | Failed |   |   |   | Agent not responding on BASFTP01 | Exception: failed, no good rerun within 24 hours |
| 903729 | BASDB01 | Full | 2026-02-22 00:30 | 2026-02-22 03:27 | Success | 683.8 | 2026-02-23 05:57 | 26.49 |   | Exception: offsite copy late |
| 903742 | BASRPT01 | Incremental | 2026-02-24 02:30 | 2026-02-24 02:57 | Warning | 10 | 2026-02-24 05:41 | 2.73 | VSS writer retry, completed on second attempt | Pass: warning with Verify OK |

**Sheet: WP CFG-01**

| Workpaper: CFG-01 settings compared to IS-07 section 6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 70 settings captured 03/02/2026. Row is the line on the Config capture tab of the server evidence file. |   |   |   |   |   |   |
| Row | Server | Setting | Value found | IS-07 ref | Required | Result |
| 2 | BASAPP01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 3 | BASAPP01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 4 | BASAPP01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 6.1 | 1 (on) | Pass |
| 5 | BASAPP01 | SmbServerConfiguration EnableSMB1Protocol | False | 6.3 | False (off) | Pass |
| 6 | BASAPP01 | SmbServerConfiguration RequireSecuritySignature | True | 6.4 | True | Pass |
| 7 | BASAPP01 | RDP-Tcp UserAuthentication (NLA) | 1 | 6.5 | 1 (on) | Pass |
| 8 | BASAPP01 | LockoutBadCount | 5 | 6.6 | 5 or fewer | Pass |
| 9 | BASAPP01 | LockoutDuration (minutes) | 30 | 6.6 | 30 or more | Pass |
| 10 | BASAPP01 | MinimumPasswordLength | 16 | 6.7 | 14 or more | Pass |
| 11 | BASAPP01 | Guest account enabled | False | 6.8 | False | Pass |
| 12 | BASAPP01 | InactivityTimeoutSecs | 1800 | 6.9 | 900 or less | Exception: no approved exception |
| 13 | BASAPP01 | Security log MaximumSizeInBytes | 1073741824 | 6.10 | 1,073,741,824 or more | Pass |
| 14 | BASAPP01 | NetFirewallProfile Domain Enabled | True | 6.11 | True (on) | Pass |
| 15 | BASAPP01 | BitLocker D: ProtectionStatus | On | 6.12 | On | Pass |
| 18 | BASBAT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 19 | BASBAT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 20 | BASBAT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 6.1 | 1 (on) | Pass |
| 21 | BASBAT01 | SmbServerConfiguration EnableSMB1Protocol | False | 6.3 | False (off) | Pass |
| 22 | BASBAT01 | SmbServerConfiguration RequireSecuritySignature | True | 6.4 | True | Pass |
| 23 | BASBAT01 | RDP-Tcp UserAuthentication (NLA) | 1 | 6.5 | 1 (on) | Pass |
| 24 | BASBAT01 | LockoutBadCount | 5 | 6.6 | 5 or fewer | Pass |
| 25 | BASBAT01 | LockoutDuration (minutes) | 30 | 6.6 | 30 or more | Pass |
| 26 | BASBAT01 | MinimumPasswordLength | 14 | 6.7 | 14 or more | Pass |
| 27 | BASBAT01 | Guest account enabled | False | 6.8 | False | Pass |
| 28 | BASBAT01 | InactivityTimeoutSecs | 900 | 6.9 | 900 or less | Pass |
| 29 | BASBAT01 | Security log MaximumSizeInBytes | 20971520 | 6.10 | 1,073,741,824 or more | Exception: no approved exception |
| 30 | BASBAT01 | NetFirewallProfile Domain Enabled | True | 6.11 | True (on) | Pass |
| 31 | BASBAT01 | BitLocker D: ProtectionStatus | On | 6.12 | On | Pass |
| 34 | BASDB01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 35 | BASDB01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 36 | BASDB01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 6.1 | 1 (on) | Pass |
| 37 | BASDB01 | SmbServerConfiguration EnableSMB1Protocol | False | 6.3 | False (off) | Pass |
| 38 | BASDB01 | SmbServerConfiguration RequireSecuritySignature | True | 6.4 | True | Pass |
| 39 | BASDB01 | RDP-Tcp UserAuthentication (NLA) | 1 | 6.5 | 1 (on) | Pass |
| 40 | BASDB01 | LockoutBadCount | 3 | 6.6 | 5 or fewer | Pass |
| 41 | BASDB01 | LockoutDuration (minutes) | 30 | 6.6 | 30 or more | Pass |
| 42 | BASDB01 | MinimumPasswordLength | 14 | 6.7 | 14 or more | Pass |
| 43 | BASDB01 | Guest account enabled | False | 6.8 | False | Pass |
| 44 | BASDB01 | InactivityTimeoutSecs | 900 | 6.9 | 900 or less | Pass |
| 45 | BASDB01 | Security log MaximumSizeInBytes | 4294967296 | 6.10 | 1,073,741,824 or more | Pass |
| 46 | BASDB01 | NetFirewallProfile Domain Enabled | True | 6.11 | True (on) | Pass |
| 47 | BASDB01 | BitLocker D: ProtectionStatus | On | 6.12 | On | Pass |
| 50 | BASRPT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.0\\Server\\Enabled | 1 | 6.1 | 0 (off) | Exception: EX-2025-02 expired 01/31/2026 |
| 51 | BASRPT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.1\\Server\\Enabled | 0 | 6.1 | 0 (off) | Pass |
| 52 | BASRPT01 | HKLM\\SYSTEM\\CurrentControlSet\\Control\\SecurityProviders\\SCHANNEL\\Protocols\\TLS 1.2\\Server\\Enabled | 1 | 6.1 | 1 (on) | Pass |
| 53 | BASRPT01 | SmbServerConfiguration EnableSMB1Protocol | False | 6.3 | False (off) | Pass |
| 54 | BASRPT01 | SmbServerConfiguration RequireSecuritySignature | True | 6.4 | True | Pass |
| 55 | BASRPT01 | RDP-Tcp UserAuthentication (NLA) | 1 | 6.5 | 1 (on) | Pass |
| 56 | BASRPT01 | LockoutBadCount | 5 | 6.6 | 5 or fewer | Pass |
| 57 | BASRPT01 | LockoutDuration (minutes) | 30 | 6.6 | 30 or more | Pass |
| 58 | BASRPT01 | MinimumPasswordLength | 14 | 6.7 | 14 or more | Pass |
| 59 | BASRPT01 | Guest account enabled | False | 6.8 | False | Pass |
| 60 | BASRPT01 | InactivityTimeoutSecs | 900 | 6.9 | 900 or less | Pass |
| 61 | BASRPT01 | Security log MaximumSizeInBytes | 1073741824 | 6.10 | 1,073,741,824 or more | Pass |
| 62 | BASRPT01 | NetFirewallProfile Domain Enabled | True | 6.11 | True (on) | Pass |
| 63 | BASRPT01 | BitLocker D: ProtectionStatus | On | 6.12 | On | Pass |
| 66 | BASFTP01 | sshd PermitRootLogin | yes | 6.5 | no | Exception: no approved exception |

… (13 more rows in the original file)

… (1 more sheets in the original file: WP PAT-01)
