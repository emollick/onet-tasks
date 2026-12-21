# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HealthCheck\_2026-09.xlsx

[Open the file](output/HealthCheck_2026-09.xlsx) · Excel workbook, 22 KB

**Sheet: Summary**

| Monthly system health check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |
| Prepared by | Systems Engineer, covering for Ethan Fox |   |   |   |   |   |   |
| Date | 2026-10-01 |   |   |   |   |   |   |
| Overall | Red |   |   |   |   |   |   |
| For Karen |   |   |   |   |   |   |   |
| Overall Red. Everything is running and we have not lost any data, but four things need fixing now. None of the fixes should stop the lab. |   |   |   |   |   |   |   |
| The copy of our backups that we keep outside the building has failed every night since September 19, after its access key was changed. Our own two copies here are good. The fix is planned for October 1. |   |   |   |   |   |   |   |
| A disk is failing in the server that runs the Ferrolog database. If a second one fails first, LIMS goes down until we restore it. Dell replaces it under our support contract at no cost, planned for October 2. |   |   |   |   |   |   |   |
| Some test certificates have printed slowly since the August LIMS upgrade. A restart clears it, and we are asking Ferrolog for a permanent fix. Nine result files are also stuck on tensile frame TF-03, probably because of a bad cable. |   |   |   |   |   |   |   |
| The turbine blade job would fill the SEM image drive in early December. We have room to make it bigger, at no cost. The backup server will need more disks before the end of November. Luz will bring you a price this month. |   |   |   |   |   |   |   |
| Please say yes to one thing: renewing the security certificate for the customer LIMS site. We buy it every year and it runs out October 23. Without it, customers get a security warning when they log in. Luz will have the price. |   |   |   |   |   |   |   |
| System | CPU | Memory | Disk space | Disk latency | Events | Overall | Note |
| WMT-HV01 | Green | Green | Green | Green | Green | Green |   |
| WMT-HV02 | Green | Green | Green | Amber | Red | Red | One disk is about to fail and is slowing everything on this server. New ticket |
| WMT-DC01 | Green | Green | Amber | Green | Green | Amber | C: is small but not growing. IT-1391 |
| WMT-DC02 | Green | Green | Green | Green | Green | Green | A little slower, because it runs on HV02 |
| WMT-FS01 | Green | Green | Red | Green | Green | Red | E: reaches 10% free about 10/22, SEM images. IT-1395 |
| WMT-SQL01 | Green | Green | Green | Amber | Amber | Amber | Ferrolog database is slow because of the HV02 disk. Same ticket |
| WMT-APP01 | Green | Red | Green | Green | Amber | Red | Memory fills up since LIMS 8.5, certificates print slowly. Web certificate expires 10/23. Two new tickets |
| WMT-INST01 | Green | Green | Green | Green | Amber | Amber | Nine TF-03 result files not picked up. New ticket |
| WMT-BK01 | Green | Green | Amber | Green | Green | Amber | R: reaches 10% free about 11/29, SEM images. IT-1395. Alert emails go unread, new ticket |
| WMT-NAS01 | n/a | n/a | Green | n/a | Green | Green | Expansion done 9/11, plenty of room. IT-1388 can close |
| WMT-FW01 | n/a | n/a | n/a | n/a | Green | Green |   |
| WMT-SW02 | n/a | n/a | n/a | n/a | Amber | Amber | TF-03 port drops out up to 13 times a day. Same ticket as INST01 |
| WMT-UPS01 | n/a | n/a | n/a | n/a | Green | Green |   |
| Backups | n/a | n/a | n/a | n/a | n/a | Red | Offsite copy failing since 9/19, new ticket. The other four jobs are good |

**Sheet: Disk space**

| Disk space |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| System | Volume | Label | Size GB | Used GB, start of month | Used GB, end of month | Change GB | Free % | Growth now, GB/day | Days to 10% free | Date at 10% free | Rating | Note |
| WMT-HV01 | C: | System | 446 | 118.8 | 119.6 | 0.8 | 0.732 | 0.03 | over 2 years / flat |   | Green |   |
| WMT-HV01 | D: | VMStore1 | 8940 | 6598 | 6598 | 0 | 0.262 | 0 | over 2 years / flat |   | Green | Fixed-size VM disks. This is where the room for FS01 E: and DC01 C: comes from. IT-1395, IT-1391 |
| WMT-HV02 | C: | System | 446 | 121.6 | 122.2 | 0.6 | 0.726 | 0.02 | over 2 years / flat |   | Green |   |
| WMT-HV02 | D: | VMStore2 | 6705 | 1846 | 1846 | 0 | 0.725 | 0 | over 2 years / flat |   | Green | Fixed-size VM disks. Plenty of room, but do not use it until the failing disk is replaced (new ticket) |
| WMT-DC01 | C: | System | 80 | 67.6 | 67.6 | 0 | 0.155 | 0 | over 2 years / flat |   | Amber | Under 20% but still flat. Make it bigger on the 10/21 patch night. IT-1391 |
| WMT-DC02 | C: | System | 100 | 53.1 | 53.1 | 0 | 0.469 | 0 | over 2 years / flat |   | Green |   |
| WMT-FS01 | C: | System | 120 | 62.4 | 62.2 | -0.2 | 0.482 | -0.01 | over 2 years / flat |   | Green |   |
| WMT-FS01 | D: | Shared | 2048 | 1349 | 1388.9 | 39.9 | 0.322 | 1.33 | 342 | 2027-09-07 | Green |   |
| WMT-FS01 | E: | SEM\_Images | 4096 | 3178.6 | 3473.4 | 294.8 | 0.152 | 9.83 | 22 | 2026-10-22 | Red | First full month of the SEM-2 camera. Full about 12/2. The turbine blade job needs about 904 GB more by 12/31 and only 623 GB is free. IT-1395 |
| WMT-SQL01 | C: | System | 120 | 67.9 | 67.4 | -0.5 | 0.438 | -0.02 | over 2 years / flat |   | Green |   |
| WMT-SQL01 | D: | SQLData | 600 | 349.8 | 359.1 | 9.3 | 0.401 | 0.31 | 584 | 2028-05-06 | Green |   |
| WMT-SQL01 | L: | SQLLogs | 200 | 43.9 | 42.1 | -1.8 | 0.79 | -0.06 | over 2 years / flat |   | Green | Goes up and down with the log backups, no real growth |
| WMT-SQL01 | T: | TempDB | 100 | 26.3 | 26 | -0.3 | 0.74 | -0.01 | over 2 years / flat |   | Green |   |
| WMT-APP01 | C: | System | 150 | 85 | 86.3 | 1.3 | 0.425 | 0.04 | over 2 years / flat |   | Green |   |
| WMT-INST01 | C: | System | 120 | 59.4 | 59.1 | -0.3 | 0.507 | -0.01 | over 2 years / flat |   | Green |   |
| WMT-INST01 | D: | RawData | 500 | 309.5 | 320.6 | 11.1 | 0.359 | 0.37 | 350 | 2027-09-15 | Green |   |
| WMT-BK01 | C: | System | 223 | 75.7 | 75.4 | -0.3 | 0.662 | -0.01 | over 2 years / flat |   | Green |   |
| WMT-BK01 | R: | VeeamRepo | 14900 | 11393.7 | 12064 | 670.3 | 0.19 | 22.34 | 60 | 2026-11-29 | Amber | Growing about twice as fast as August, because the SEM images are backed up here too. Over both Amber limits. IT-1395 |
| WMT-NAS01 | vol1 | BackupCopy | 21450 | 11808.3 | 12460.6 | 652.3 | 0.419 | 21.74 | 315 | 2027-08-11 | Green | Expanded from 14,300 to 21,450 GB, finished 9/11. IT-1388 can close |

**Sheet: Performance**

| CPU, memory and disk latency |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |   |   |   |
| System | CPU % avg, business hours | CPU % busiest hour | Memory % avg, month | Memory % worst day | Worst day | Latency ms avg, business hours | Latency ms worst business day | CPU | Memory | Latency | Note |
| WMT-HV01 | 18 | 24.7 | 71.7 | 72.2 | 2026-09-21 | 2.4 | 2.6 | Green | Green | Green |   |
| WMT-HV02 | 20.9 | 27.7 | 64.7 | 65.2 | 2026-09-01 | 10.1 | 22.6 | Green | Green | Amber | Flat at 7 ms until 9/21, then up every working day. Disk 0:1:3 in the RAID is failing (new ticket) |
| WMT-DC01 | 7.8 | 13.9 | 52.7 | 53.3 | 2026-09-04 | 2.8 | 3 | Green | Green | Green |   |
| WMT-DC02 | 6.6 | 13.8 | 49.7 | 50.3 | 2026-09-02 | 9.5 | 16.2 | Green | Green | Green | Up from 8 ms. Runs on HV02, same failing disk |
| WMT-FS01 | 24.5 | 33.6 | 58.7 | 59.2 | 2026-09-16 | 3.7 | 3.8 | Green | Green | Green |   |
| WMT-SQL01 | 47 | 95.7 | 88 | 88.1 | 2026-09-25 | 13.5 | 32.1 | Green | Green | Amber | Latency was 9 ms until 9/21. Runs on HV02, same failing disk. Memory is set that way. CPU peak is the Sunday index rebuild; the daytime average was up to 54% on 9/28-9/30, still well under the limit |
| WMT-APP01 | 37 | 44.4 | 64 | 83.4 | 2026-09-16 | 3.3 | 3.5 | Green | Red | Green | Red because of the trend: up about 2.4 points a day since the restart on 9/16, 76.8% on 9/30, reaches 90% about 10/6. Started with the LIMS 8.5 upgrade on 8/29 (new ticket) |
| WMT-INST01 | 20 | 27.8 | 55.7 | 56.2 | 2026-09-30 | 9.9 | 16.8 | Green | Green | Green | Up from 8 ms. Runs on HV02, same failing disk |
| WMT-BK01 | 7 | 75.4 | 50.8 | 51.3 | 2026-09-04 | 8.6 | 8.9 | Green | Green | Green | Busy at night only, backups |

**Sheet: Backups**

| Backups |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |
| Job | Runs | Success | Warning | Failed | Longest run, min | Newest good restore point (job end) | Rating | Note |
| VM-Core | 30 | 29 | 1 | 0 | 63 | 2026-09-30 20:26 | Green | One warning 9/25: the DC02 snapshot needed a second try. Backup is good. DC02 is on HV02, which has slow disks |
| VM-SQL | 30 | 30 | 0 | 0 | 113 | 2026-09-30 22:15 | Green | All good, but slower since 9/22: 41 to 53 min at the end of the month against about 31 before, and 113 min on Saturday 9/26. Same failing disk in HV02 |
| VM-FS01 | 31 | 28 | 2 | 1 | 186 | 2026-09-30 23:26 | Green | The one failure (9/16 22:30) does not count: FS01 was restarting for patches and the retry at 22:45 worked. Two indexing warnings, 9/8 and 9/22, the backups are good |
| Copy-NAS01 | 30 | 29 | 0 | 1 | 129 | 2026-09-30 05:15 | Green | The one failure (9/11 04:01) does not count: the volume was offline for the planned expansion. The 9/12 run caught up |
| Offsite-Cloud | 30 | 18 | 0 | 12 | 97 | 2026-09-18 07:02 | Red | Every run since 9/19 has failed, 12 in a row, with Access Denied. The access key was changed on 9/18 (CHG-26-129) and the old one deleted. New ticket |

**Sheet: Events**

| Events worth knowing about |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |   |
| System | Source | Event ID | Count | First | Last | What it is | What we do about it | Ticket |
| WMT-HV02 | Server Administrator | 2094 | 4 | 2026-09-24 | 2026-09-30 | Disk 0:1:3 reports that it is going to fail. First on 9/24, again 9/26, 9/28 and 9/30 | Have Dell replace it now | New: HV02 disk |
| WMT-HV02 | Server Administrator | 2095 | 13 | 2026-09-19 | 2026-09-30 | Read errors on the same disk. They started five days before the first failure notice | Same ticket | New: HV02 disk |
| WMT-SQL01 | MSSQLSERVER | 833 | 13 | 2026-09-23 | 2026-09-30 | Reads or writes on the Ferrolog database took longer than 15 seconds, 44 times in 13 messages. Database is on HV02 | Goes away when the HV02 disk is replaced. Check after the rebuild | New: HV02 disk |
| WMT-APP01 | FerrologReportSvc | 510 | 32 | 2026-09-10 | 2026-09-30 | Test certificate took more than 120 s to print and was put back in line. Happens once memory passes about 71%: 9/10 to 9/16, and again since 9/28 | Restart the report service, open a case with Ferrolog | New: LIMS memory |
| WMT-APP01 | Resource-Exhaustion-Detector | 2004 | 3 | 2026-09-15 | 2026-09-16 | Server low on memory. FerrologReportSvc.exe was using 11.5 to 12.1 of the 16 GB | Same ticket | New: LIMS memory |
| WMT-APP01 | SSL Certificate | sensor | 8 | 2026-09-23 | 2026-09-30 | The certificate for lims.walworthmtl.com expires 10/23 | Renew and install by 10/9 | New: LIMS certificate |
| WMT-SW02 | LINK-3-UPDOWN | link | 180 | 2026-09-14 | 2026-09-30 | Port Gi1/0/17 (TF-03) dropped 90 times, up again within a minute each time (one line down, one line up). From 2 a day on 9/14 to 13 on 9/30. Began the first working day after the frame was moved and re-cabled | Replace the cable, then test the port | New: TF-03 cable |
| WMT-INST01 | InstGateway | 3101 | 90 | 2026-09-14 | 2026-09-30 | Gateway lost contact with TF-03. Matches the 90 drops on the switch port one for one | Same ticket | New: TF-03 cable |
| WMT-INST01 | InstGateway | 3107 | 9 | 2026-09-18 | 2026-09-30 | Nine TF-03 result files given up on after 5 tries. They are still on the frame | Keep the files, fetch them by hand. Same ticket | New: TF-03 cable |
| WMT-INST01 | InstGateway | 3101 | 3 | 2026-09-02 | 2026-09-21 | TF-01, XRF-1 and OES-2 lost contact once each | Nothing. Usual number, no files abandoned |   |
| WMT-FW01 | link-monitor | wan1 | 2 | 2026-09-03 | 2026-09-03 | Internet down for 14 minutes on Thursday 9/3, 14:12 to 14:26 (one line down, one line up) | Nothing, it happened once. Call the provider if it comes back |   |
| WMT-NAS01 | storage | vol1 | 3 | 2026-09-10 | 2026-09-11 | Volume expansion started, offline for the last step, finished healthy | Nothing. Planned, CHG-26-125 | IT-1388 |
| WMT-UPS01 | UPS | onbattery | 2 | 2026-09-20 | 2026-09-20 | On battery for 9 seconds on Sunday 9/20, then back on line power | Nothing. Short dip in the line voltage |   |
| WMT-UPS01 | UPS | selftest | 4 | 2026-09-06 | 2026-09-27 | Weekly self-test, all passed. Runtime 22 to 24 min | Nothing |   |
| All Windows | EventLog, User32 | 1074, 6005, 6006 | 54 | 2026-09-12 | 2026-09-17 | Shutdown for the power work on 9/12 and restarts for patches on 9/16 and 9/17. Every server came back both times | Nothing. Planned, CHG-26-126 and CHG-26-128 |   |
| WMT-APP01 | Schannel | 36874 | 45 | 2026-09-01 | 2026-09-30 | Old clients and internet scanners trying TLS ciphers we do not allow | Nothing. Normal, 51 in August |   |
| WMT-FW01 | sslvpn | auth | 32 | 2026-09-01 | 2026-09-29 | Mistyped VPN passwords, six of our own users, 4 to 7 each over the month | Nothing. 29 in August |   |
| WMT-FS01 | srv2 | 2012 | 16 | 2026-09-01 | 2026-09-30 | Laptops dropping off the share | Nothing. 14 in August |   |
| All Windows | DNS Client Events | 1014 | 33 | 2026-09-03 | 2026-09-30 | Single name lookups timing out | Nothing, spread across all servers. 39 in August |   |
| All Windows | DistributedCOM | 10016 | 464 | 2026-09-01 | 2026-09-30 | Windows permission noise | Nothing. See SOP |   |

**Sheet: Tickets**

| Tickets |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walworth Metals Testing, Inc.   September 2026 |   |   |   |   |   |   |   |
| New tickets to open |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | What we saw | What to do | Owner | Do by |
|   | Offsite backup copy failing since the 9/18 key change | WMT-BK01 | P1 | CANNOT WAIT UNTIL MONDAY. The Offsite-Cloud job has failed every night from 9/19 to 9/30, 12 runs in a row, with "Access Denied (403)". The access key for bucket wmt-offsite was changed on 9/18 at 14:30 (CHG-26-129) and the old key was deleted, so Veeam is most likely still using the old one. … | 1) On BK01 open Veeam, Manage Cloud Credentials, and edit the entry used for wmt-offsite. Enter the new key and secret from the password vault. 2) Rescan the cloud repository. If it still says Access Denied, check the new key's rights on the bucket. 3) Start Offsite-Cloud by hand. There may be … | Systems engineer | 2026-10-01 |
|   | Failing disk in HV02, get Dell to replace it | WMT-HV02, SQL01, DC02, INST01 | P1 | CANNOT WAIT UNTIL MONDAY. Physical Disk 0:1:3 (2.4 TB 10K SAS) reported Predictive Failure on 9/24, 9/26, 9/28 and 9/30, after read errors from 9/19 on (13 so far). RAID 5 with no hot spare: if this disk and one more fail, we lose SQL01 (the Ferrolog database), DC02 and INST01. It is already slow. … | 1) Call Dell ProSupport on Thursday 10/1: R540, service tag from iDRAC, predictive failure on disk 0:1:3. Next business day cover runs to 3/14/2027, so there is no charge. Send the iDRAC SupportAssist log if they ask. 2) Before anyone touches the disk, the systems engineer checks that the other … | Charles Ivanova | 2026-10-02 |
|   | LIMS report service uses up the server memory | WMT-APP01 | P1 | CANNOT WAIT UNTIL MONDAY. Memory on APP01 climbs about 2.4 points a day: 46.4% on 8/31, 83.4% on 9/16, back to 45.2% after the patch restart, 76.8% on 9/30. Low-memory warnings came at about 82%, which at this pace is 10/2, and 90% is about 10/6. FerrologReportSvc.exe held 11.5 to 12.1 of 16 GB on … | 1) Thursday 10/1 after 18:00, restart the FerrologReportSvc service. Luz tells the lab that certificate printing stops for a few minutes. 2) Check that memory drops to about 45% and print a test certificate. 3) Check that the 32 requeued jobs (event 510) all printed, once each. Tell Julie Sullivan … | Systems engineer | 2026-10-01 |
|   | Alert emails go only to Ethan, who is away | WMT-BK01 | P2 | PRTG and Veeam send their alerts only to Ethan Fox's mailbox. He is out until 11/2 and nobody reads it. 12 failed offsite backups, 4 disk failure notices and 8 certificate warnings went unseen in September. | BEFORE MONDAY, so the next alert is seen. 1) In PRTG, change the notification contact to a shared IT address that the systems engineer and Luz both read. 2) In Veeam, change the recipient under Options, E-mail Settings, and in any job that has its own address. 3) Send a test from each and check … | Systems engineer | 2026-10-02 |
|   | TF-03 keeps losing its network connection | WMT-SW02, INST01 | P2 | Switch port Gi1/0/17 dropped 90 times between 9/14 and 9/30, from 2 a day to 13 a day, only in working hours. TF-03 was moved and re-cabled to that port on 9/12 (CHG-26-127). TF-02 was moved the same day to Gi1/0/16 and has not dropped once, so a bad or strained cable is most likely. Nine result … | BEFORE MONDAY: Adam George keeps all result files on TF-03, nothing gets deleted. 1) Replace the cable from TF-03 to Gi1/0/17 and look for a pinch or tight bend where the frame was moved. 2) If it still drops, move it to a free port, then check the network card in the frame PC. 3) With the link … | Charles Ivanova | 2026-10-06 |
|   | Renew the certificate for the customer LIMS site | WMT-APP01 | P2 | The public TLS certificate for lims.walworthmtl.com expires on 10/23/2026. PRTG has warned every morning since 9/23 (23 days left on 9/30). After that date customers get a security warning when they log in. | 1) Note the issuer and the names on the present certificate, then make a new request (CSR) in IIS on APP01. 2) Luz orders and pays for it, once Karen has said yes on Tuesday 10/6. 3) Install it, switch the https binding on the LIMS site, and check from outside the building that the new date shows. … | Systems engineer | 2026-10-09 |
| Carried over from earlier months |   |   |   |   |   |   |   |
| Ticket | Title | System | Priority | Status | Next step | Owner | Do by |
| IT-1388 | Expand backup copy volume | WMT-NAS01 | P2 | Done. 4 disks added and the volume expanded from 14,300 to 21,450 GB, finished 9/11 04:41 (CHG-26-125). 41.9% free on 9/30, and at the present pace it stays above 10% until August 2027. Nightly copies have run clean since 9/12. | Nothing left to do. Close the ticket. | Systems engineer | 2026-10-05 |
| IT-1391 | Make DC01 system disk bigger | WMT-DC01 | P3 | Open. No change: 15.5% free on 9/30 (12.4 of 80 GB), flat since July. | On the 10/21 patch night, after a good VM-Core backup, extend the virtual disk from 80 to 120 GB and then C: in Windows. The 40 GB comes from HV01 D:, which has room. If a recovery partition sits behind C:, it has to be moved first. | Systems engineer | 2026-10-21 |
| IT-1395 | SEM image drive filling faster since new camera | WMT-FS01, BK01 | P2 | Open, raised from P3 to P2. Measured again with a full month of the new camera: E: gained 294.8 GB in September (9.83 GB a day) against 178.7 GB in August. 622.6 GB free (15.2%) on 9/30. Down to 10% free about 10/22, full about 12/2. Ben Fuller needs full resolution through 12/31, which is about … | 1) Extend E: from 4,096 to 5,120 GB by 10/9. The space is on HV01 D: (2,342 GB free), so nothing to buy. Check that FS01 has no checkpoints and last night's VM-FS01 backup is good, enlarge the virtual disk in Hyper-V, then extend E: in Windows. Normally no restart needed. E: then ends the year at … | Systems engineer | 2026-10-09 |
