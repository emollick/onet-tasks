# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC0048213\_evidence.xlsx

[Open the file](output/INC0048213_evidence.xlsx) · Excel workbook, 82 KB

**Sheet: README**

| INC0048213 evidence workbook |   |
|---|---|
| Confidential. Employees are shown by ID, as SEC-014 section 6 requires. |   |
| Topic | Note |
| What this is | Evidence behind INC0048213\_report.docx. Period: 30 October 2026 to the export cut-off, 07:00 Eastern on 16 November 2026. |
| Sheets | Timeline. Hosts. Accounts. Sessions (used by the intruder). Open\_sessions (to end now). Indicators. Transfers (volumes). Danbury\_outflow (route C, each transfer). Files (all 47 on FS03). People (by state). People\_by\_type. Not\_part (attempts and look-alikes). Ticket\_vs\_records. Notifications. Trace … |
| Row and line numbers | CSV and XLSX: row as shown in a spreadsheet, header is row 1. Logs and JSONL: line number in the file. Gateway session log: seq number. DHCP: line number. |
| Clocks | ra-gw01\_session.log, ra-gw01\_http.log and the DHCP log are in Eastern local time. The firewall, Windows and endpoint exports are in UTC. Source: network\_register.xlsx, Log sources. |
| 1 November, 01:00 to 02:00 | This hour happened twice. The gateway writes no offset. The takeover at 01:12:31 has seq 1180852, after 01:50:36 (seq 1180851), so it falls in the second hour: Eastern Standard Time, 06:12:31 UTC. The first firewall record of the intruder, 06:15:13 UTC, agrees. |
| Firewall records | action=accept (logid 0000000020) is a running total written every 5 minutes for an open connection. action=close (logid 0000000013) is the final total. Volumes here use only the close record of each sessionid. Adding accept and close rows counts the same bytes many times. |
| Tunnel addresses | 10.60.8.0/23 addresses are reused. 10.60.8.112 belonged to e113345 (Vulnerability Management Engineer) until shortly before the takeover. Traffic from it before 06:12:31 UTC on 1 November, including to the scanner on port 8834, is not the intruder. |
| Volumes | Decimal gigabytes, 1 GB = 1,000,000,000 bytes, on the wire, from sentbyte or rcvdbyte. |
| People | One person\_token is one person. Counts are distinct tokens. No tokens are copied into this workbook, because HR asked that the index stay inside Legal and the Director's team. The counts can be repeated from fs03\_person\_index.xlsx with the filters in Trace. |
| Grades | Confirmed, Probable, Possible, Attempt: as defined in SEC-014 section 2. |
| Public addresses | Replaced one-for-one with substitutes before export (note at the foot of the Public address lookup sheet). The real addresses must come from the log platform before any of these are given to the carrier, the police or a block list outside this network. |

**Sheet: Timeline**

| Timeline |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sorted by UTC. Context and Not part rows are included so that they are not mistaken for the intruder. |   |   |   |   |   |   |   |   |
| UTC | Eastern | Event | Host | Account | Grade | Part of incident? | Source file | Where in the file |
| 2026-10-30 03:00:00 | 2026-10-29 23:00:00 EDT | Gateway restarted for certificate renewal. All sessions cleared, so no earlier session token was still valid | RA-GW01 |   | Confirmed | Context | network\_register.xlsx | Changes, CHG0031820 |
| 2026-10-31 20:05:33 | 2026-10-31 16:05:33 EDT | e107733 signs in normally (password and TOTP). This session is later taken over | RA-GW01 | e107733 | Confirmed | Context | ra-gw01\_session.log | seq 1180783 to 1180785 |
| 2026-10-31 22:41:07 | 2026-10-31 18:41:07 EDT | First leak starts: 142 oversized replies to 203.0.113.61, 65,013 to 65,986 bytes each | RA-GW01 |   | Confirmed | Incident | ra-gw01\_http.log | lines 247 to 391, resp&gt;10000 |
| 2026-10-31 23:19:48 | 2026-10-31 19:19:48 EDT | First leak ends | RA-GW01 |   | Confirmed | Incident | ra-gw01\_http.log | line 391 |
| 2026-11-01 06:12:31 | 2026-11-01 01:12:31 EST | Session 5f9288c03df37ee4c74a resumed from 198.51.100.23 on a new device with a Linux client. No AUTH\_OK or MFA\_OK | RA-GW01 | e107733 | Confirmed | Incident | ra-gw01\_session.log | seq 1180852 |
| 2026-11-01 06:15:13 | 2026-11-01 01:15:13 EST | Probe of the server subnets starts: 318 denied connections to 164 addresses, until 06:40:58 UTC | 10.60.8.112 | e107733 | Confirmed | Incident | fw\_traffic\_export.csv | rows 877 to 1197, policyid 99, srcip 10.60.8.112 |
| 2026-11-01 06:47:12 | 2026-11-01 01:47:12 EST | Desktop opened on RDS02 through the gateway session | BPT-RDS02 | e107733 | Confirmed | Incident | winsec\_events.csv | row 656 |
| 2026-11-01 06:51:40 | 2026-11-01 01:51:40 EST | nltest: lists trusted domains | BPT-RDS02 | e107733 | Confirmed | Incident | edr\_telemetry.jsonl | line 128 |
| 2026-11-01 06:53:12 | 2026-11-01 01:53:12 EST | net group: lists domain administrators | BPT-RDS02 | e107733 | Confirmed | Incident | edr\_telemetry.jsonl | line 129 |
| 2026-11-01 06:55:33 | 2026-11-01 01:55:33 EST | setspn: lists service accounts | BPT-RDS02 | e107733 | Confirmed | Incident | edr\_telemetry.jsonl | line 130 |
| 2026-11-01 06:58:17 | 2026-11-01 01:58:17 EST | Hidden encoded PowerShell command | BPT-RDS02 | e107733 | Confirmed | Incident | edr\_telemetry.jsonl | line 131 |
| 2026-11-01 06:58:20 | 2026-11-01 01:58:20 EST | Kerberos tickets in the weak RC4 format requested for 14 service accounts in 8 seconds | BPT-DC02 | e107733 | Confirmed | Incident | winsec\_events.csv | rows 657 to 670, event 4769, ticket\_enc 0x17 |
| 2026-11-01 06:58:31 | 2026-11-01 01:58:31 EST | Output file t14.txt saved, 31,866 bytes | BPT-RDS02 | e107733 | Confirmed | Incident | edr\_telemetry.jsonl | line 132 |
| 2026-11-01 09:48:50 | 2026-11-01 04:48:50 EST | RDS02 desktop connection closes | BPT-RDS02 | e107733 | Confirmed | Incident | fw\_traffic\_export.csv | row 1245, sessionid 88234013 |
| 2026-11-01 09:50:44 | 2026-11-01 04:50:44 EST | First takeover disconnects | RA-GW01 | e107733 | Confirmed | Incident | ra-gw01\_session.log | seq 1180858 |
| 2026-11-02 04:10:04 | 2026-11-01 23:10:04 EST | Password guessing starts: 2,874 failures from 46 addresses, until 5 November 05:31 Eastern | RA-GW01 | 388 user names | Confirmed | Not part | ra-gw01\_session.log | AUTH\_FAIL, src 198.18.77.0/24 |
| 2026-11-03 20:05:33 | 2026-11-03 15:05:33 EST | First stolen session reaches the 72-hour limit and ends | RA-GW01 | e107733 | Confirmed | Incident | ra-gw01\_session.log | seq 1182970 |
| 2026-11-03 22:10:39 | 2026-11-03 17:10:39 EST | e121457 signs in normally (password and push). This session is later taken over | RA-GW01 | e121457 | Confirmed | Context | ra-gw01\_session.log | seq 1183080 to 1183083 |
| 2026-11-04 00:32:15 | 2026-11-03 19:32:15 EST | Second leak starts: 97 oversized replies to 203.0.113.118, 65,031 to 65,969 bytes each | RA-GW01 |   | Confirmed | Incident | ra-gw01\_http.log | lines 749 to 856, resp&gt;10000 |
| 2026-11-04 01:05:39 | 2026-11-03 20:05:39 EST | Second leak ends | RA-GW01 |   | Confirmed | Incident | ra-gw01\_http.log | line 856 |
| 2026-11-04 03:02:19 | 2026-11-03 22:02:19 EST | Approved vulnerability scan: 1,937 connections, until 08:48:35 UTC | BPT-SCAN01 |   | Confirmed | Not part | fw\_traffic\_export.csv | srcip 10.10.5.25; CHG0031877 |
| 2026-11-04 06:41:17 | 2026-11-04 01:41:17 EST | Guessed password accepted for e109518. Push refused 18 seconds later. No session | RA-GW01 | e109518 | Confirmed | Not part | ra-gw01\_session.log | seq 1183585, 1183587 |
| 2026-11-05 02:48:55 | 2026-11-04 21:48:55 EST | Session 7b49bd76973cbe0291b6 resumed from 192.0.2.144 on a new device with the same Linux client version. No AUTH\_OK or MFA\_OK | RA-GW01 | e121457 | Confirmed | Incident | ra-gw01\_session.log | seq 1184639 |
| 2026-11-05 03:14:02 | 2026-11-04 22:14:02 EST | Desktop sign-in to the RoutePlan server from the stolen session | BPT-APP14 | svc\_routeplan | Confirmed | Incident | winsec\_events.csv | row 2246 |
| 2026-11-05 03:21:06 | 2026-11-04 22:21:06 EST | Hidden encoded PowerShell command | BPT-APP14 | svc\_routeplan | Confirmed | Incident | edr\_telemetry.jsonl | line 399 |
| 2026-11-05 03:22:48 | 2026-11-04 22:22:48 EST | tilesync.exe written, 1,386,496 bytes | BPT-APP14 | svc\_routeplan | Confirmed | Incident | edr\_telemetry.jsonl | line 400 |
| 2026-11-05 03:24:15 | 2026-11-04 22:24:15 EST | Scheduled task \\RoutePlan\\TileCacheRefresh created. Runs tilesync.exe as SYSTEM at every start | BPT-APP14 | svc\_routeplan | Confirmed | Incident | edr\_telemetry.jsonl | line 401 |
| 2026-11-05 03:26:47 | 2026-11-04 22:26:47 EST | First outbound call to maps-tilecache.net (192.0.2.201) | BPT-APP14 | SYSTEM | Confirmed | Incident | fw\_traffic\_export.csv | first row with srcip 10.10.30.14, dstip 192.0.2.201 |
| 2026-11-05 04:36:07 | 2026-11-04 23:36:07 EST | rpdir.exe started by tilesync.exe | BPT-APP14 | svc\_routeplan | Confirmed | Incident | edr\_telemetry.jsonl | line 404 |
| 2026-11-05 04:36:18 | 2026-11-04 23:36:18 EST | Directory replication, including secret data, requested by an account that is not a domain controller | BPT-DC02 | svc\_routeplan | Confirmed | Incident | winsec\_events.csv | rows 2258 to 2261, events 4624 and 4662 (1131f6aa, 1131f6ad) |
| 2026-11-05 04:37:45 | 2026-11-04 23:37:45 EST | 41,880,316 bytes returned from DC02 to the RoutePlan server | BPT-DC02 | svc\_routeplan | Confirmed | Incident | fw\_traffic\_export.csv | row 5261, sessionid 88351261 |
| 2026-11-05 08:19:52 | 2026-11-05 03:19:52 EST | Guessed password accepted for e114957. Push not answered. No session | RA-GW01 | e114957 | Confirmed | Not part | ra-gw01\_session.log | seq 1184900, 1184903 |
| 2026-11-06 02:51:29 | 2026-11-05 21:51:29 EST | Second desktop sign-in to the RoutePlan server | BPT-APP14 | svc\_routeplan | Confirmed | Incident | winsec\_events.csv | event 4624, account svc\_routeplan, ip 10.60.9.27, second of 2 |
| 2026-11-06 03:05:01 | 2026-11-05 22:05:01 EST | First entry to FS03 from the RoutePlan server. NTLM sign-in, unlike this account's normal Kerberos | BPT-FS03 | a-cburns | Confirmed | Incident | winsec\_events.csv | row 2754 |
| 2026-11-06 03:07:35 | 2026-11-05 22:07:35 EST | 5 payroll files opened, until 04:36:06 UTC | BPT-FS03 | a-cburns | Confirmed | Incident | winsec\_events.csv | rows 2767 to 2784, event 5145, access\_mask 0x120089 |
| 2026-11-06 04:38:51 | 2026-11-05 23:38:51 EST | Archive 1, cache01.dat, finished: 1,874,336,204 bytes | BPT-APP14 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl | lines 483, 488 |
| 2026-11-06 05:10:33 | 2026-11-06 00:10:33 EST | Route A starts. Archive 1 read over the gateway session, 1,925,693,015 bytes by 06:38:31 UTC | BPT-APP14 | e121457 session | Confirmed (volume), Probable (archive 1) | Incident | fw\_traffic\_export.csv | row 6051, sessionid 88369305 |
| 2026-11-06 06:55:10 | 2026-11-06 01:55:10 EST | Second takeover disconnects | RA-GW01 | e121457 | Confirmed | Incident | ra-gw01\_session.log | seq 1185348 |
| 2026-11-06 22:10:39 | 2026-11-06 17:10:39 EST | Second stolen session reaches the 72-hour limit. Later commands come through tilesync.exe | RA-GW01 | e121457 | Confirmed | Incident | ra-gw01\_session.log | seq 1185559 |
| 2026-11-06 23:10:22 | 2026-11-06 18:10:22 EST | Approved permission clean-up on FS03 from BPT-PAW-04, until 00:05:08 UTC. 71 file events | BPT-FS03 | a-cburns | Confirmed | Not part | winsec\_events.csv | logon\_id 0x305aeea; CHG0031902 |
| 2026-11-07 02:10:14 | 2026-11-06 21:10:14 EST | Second entry to FS03. 9 driver files opened by 05:01:13 UTC | BPT-FS03 | a-cburns | Confirmed | Incident | winsec\_events.csv | row 3336; rows 3362 to 3389 |
| 2026-11-07 05:11:50 | 2026-11-07 00:11:50 EST | Archive 2, cache02.dat, finished: 5,418,902,771 bytes | BPT-APP14 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl | lines 564, 571 |
| 2026-11-08 05:10:38 | 2026-11-08 00:10:38 EST | Route B starts. Renamed rclone uploads cache02.dat to files.transfer-depot.net, 5,571,173,938 bytes by 11:41:43 UTC | BPT-APP14 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl; fw\_traffic\_export.csv | line 630; row 7128, sessionid 88394066 |
| 2026-11-08 12:04:50 | 2026-11-08 07:04:50 EST | Third entry to FS03. 3 driving record files opened by 12:23:40 UTC | BPT-FS03 | a-cburns | Confirmed | Incident | winsec\_events.csv | row 3608; rows 3614 to 3625 |
| 2026-11-08 12:50:09 | 2026-11-08 07:50:09 EST | Windows Remote Management stopped on FS03. Log forwarding stops | BPT-FS03 |   | Confirmed | Incident | winsec\_events.csv | row 3629 |
| 2026-11-08 13:06:08 | 2026-11-08 08:06:08 EST | Robocopy run with a saved job file named r. 641,207,733 bytes copied from FS03 by 13:40:30 UTC. File names not known | BPT-APP14 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl; fw\_traffic\_export.csv | line 652; row 7167, sessionid 88395749 |
| 2026-11-08 16:22:47 | 2026-11-08 11:22:47 EST | FS03 security log cleared | BPT-FS03 | a-cburns | Confirmed | Incident | winsec\_events.csv | row 3660, event 1102 |
| 2026-11-08 16:23:05 | 2026-11-08 11:23:05 EST | Log forwarding restarted | BPT-FS03 |   | Confirmed | Incident | winsec\_events.csv | row 3661 |
| 2026-11-09 07:11:40 | 2026-11-09 02:11:40 EST | tilesync.exe pushed to 10.20.15.41, which was BPT-WS-3306 | BPT-WS-3306 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl; winsec\_events.csv; dhcp\_audit\_BPT-DHCP01.log | line 694; rows 3778, 3779; line 803 |
| 2026-11-09 07:30:55 | 2026-11-09 02:30:55 EST | fsstatus.exe pushed to 10.42.7.31, which was DBY-DISP-07 | DBY-DISP-07 | a-cburns | Confirmed | Incident | edr\_telemetry.jsonl; winsec\_events.csv; dhcp\_audit\_BPT-DHCP01.log | line 696; rows 3780, 3781; lines 740, 1256 |
| 2026-11-09 07:36:14 | 2026-11-09 02:36:14 EST | First outbound call to status.fleetsync-cloud.net (203.0.113.190) | DBY-DISP-07 |   | Confirmed | Incident | fw\_traffic\_export.csv | row 7383 |
| 2026-11-10 13:49:17 | 2026-11-10 08:49:17 EST | BPT-WS-3306 is given 10.20.14.87 during switch work. It keeps it until 11:58:40 Eastern | BPT-WS-3306 |   | Confirmed | Incident | dhcp\_audit\_BPT-DHCP01.log | lines 924, 950; CHG0031915 |
| 2026-11-10 14:26:08 | 2026-11-10 09:26:08 EST | Detection. Event behind alert NW-C2-07 | BPT-WS-3306 |   | Confirmed | Incident | INC0048213\_ticket\_record.pdf; fw\_traffic\_export.csv | Alert payload; row 8259 |
| 2026-11-10 14:41:00 | 2026-11-10 09:41:00 EST | Ticket INC0048213 created |   |   | Confirmed | Incident | INC0048213\_ticket\_record.pdf | Header |
| 2026-11-10 21:38:00 | 2026-11-10 16:38:00 EST | 192.0.2.201 and 198.51.100.77 blocked (rule 97) | BPT-FW01/02 |   | Confirmed | Incident | network\_register.xlsx | Changes, CHG0031921 |
| 2026-11-10 21:50:00 | 2026-11-10 16:50:00 EST | Ticket marked contained, severity 3 |   |   | Confirmed | Incident | INC0048213\_ticket\_record.pdf | Work note 11-10 16:50 |
| 2026-11-10 22:00:56 | 2026-11-10 17:00:56 EST | First blocked call from the RoutePlan server | BPT-APP14 |   | Confirmed | Incident | fw\_traffic\_export.csv | policyid 97, first row |

… (11 more rows in the original file)

**Sheet: Hosts**

| Hosts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| State at 07:00 Eastern on 16 November 2026. |   |   |   |   |   |   |   |
| Host | Address | Role | Grade | What happened | State at cut-off | Action | Evidence |
| RA-GW01 | vpn.stratfieldstudent.com | Remote access gateway, 11.4.2 build 3106 | Confirmed | Leaked memory on 31 Oct, 3 Nov and 15 Nov. Two sessions taken over | Still exposed. No change or fix recorded after 29 Oct | Close to the internet, end all sessions, vendor fix, replace keys (step 3) | ra-gw01\_http.log 327 lines with resp&gt;10000; ra-gw01\_session.log seq 1180852, 1184639 |
| DBY-DISP-07 | 10.42.7.31 | Danbury dispatch desk 7 | Confirmed | Service FleetSync Status Helper, C:\\ProgramData\\FleetSync\\fsstatus.exe. Way back in on 10 Nov. Sends data out nightly | ACTIVE. Last transfer 16 Nov 04:04 Eastern. Not blocked | Disconnect at switch port, leave on, capture memory and disk (steps 1, 9) | winsec\_events.csv rows 3780, 3781; fw\_traffic\_export.csv dstip 203.0.113.190 |
| BPT-APP14 | 10.10.30.14 | RoutePlan server | Confirmed | Intruder's base from 4 Nov. Task \\RoutePlan\\TileCacheRefresh runs tilesync.exe as SYSTEM. Archives built here | Running. 135 calls to 192.0.2.201 blocked since 10 Nov, last at 06:58 Eastern on 16 Nov | Limit to publishing now, replace on 17 to 18 Nov (steps 4, 12, 15) | edr\_telemetry.jsonl lines 399 to 840; winsec\_events.csv row 2246 |
| BPT-WS-3306 | 10.20.15.41, then 10.20.14.87, then 10.20.14.203 | Shared desktop, payroll print and scan room | Confirmed | Service RoutePlan Tile Sync, C:\\Windows\\Temp\\tilesync.exe | Running. 135 calls blocked since 10 Nov, last at 06:20 Eastern on 16 Nov | Disconnect at switch port, leave on, capture memory and disk (steps 2, 9) | winsec\_events.csv rows 3778, 3779; dhcp\_audit\_BPT-DHCP01.log lines 803, 920, 924, 950, 951 |
| BPT-FS03 | 10.10.40.13 | Restricted file shares | Confirmed | Entered four times by the intruder. 25 files opened. Log stopped and cleared on 8 Nov | In use | Image (step 14). Block the RoutePlan server from it | winsec\_events.csv rows 2754, 3336, 3608, 4678, 3660 |
| BPT-DC02 | 10.10.10.12 | Domain controller | Confirmed | Password store copied by replication. No sign of a program being run on it | In use | Image (step 14). Two krbtgt resets (steps 13, 16) | winsec\_events.csv rows 2258 to 2261; fw\_traffic\_export.csv row 5261, sessionid 88351261 |
| BPT-RDS02 | 10.10.20.32 | Published desktops | Confirmed | Used on 1 Nov to list accounts and request tickets | In use | Take out of service and image (step 14) | winsec\_events.csv row 656; edr\_telemetry.jsonl lines 128 to 132 |
| BPT-SQL04 | 10.10.30.24 | RoutePlan and fleet databases | Possible | svc\_routeplan is a local administrator here. Only its daily 04:00 Eastern sign-in is seen. On the same segment as the RoutePlan server, so the firewall would not show other traffic | In use | Image before relying on its data (step 14) | winsec\_events.csv 4624, BPT-SQL04, svc\_routeplan, 18 rows |
| BPT-PAW-04 | 10.10.5.41 | Privileged admin workstation | Possible | 12 a-cburns sign-ins to APP14, DC01 and DC02 after the ticket opened, against the 13 Nov email. May be routine | In use | Ask e111206, examine (step 14) | winsec\_events.csv 4624, ip 10.10.5.41, from 2026-11-10T14:41Z |
| BPT-LT-2231 | 10.20.14.87, 10.20.15.118 during the switch work | Laptop of e118204 | No sign of involvement | Had 10.20.15.118 when the alert fired. Wrongly matched to the alert | Powered off in the service desk cage. Reimage booked 17 Nov 10:00 | Cancel the reimage, take a disk image, Director releases (steps 6, 10) | dhcp\_audit\_BPT-DHCP01.log lines 917, 922, 924, 950, 953 |
| BPT-DC01, BPT-RDS01, BPT-RDS03, BPT-APP11, BPT-APP12, BPT-APP17 |   | Other servers | No sign of involvement | No intruder sign-in, command or traffic seen in the exports | In use | Include in the search (step 14) | All exports, searched by account, address, file name and fingerprint |

**Sheet: Accounts**

| Accounts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The 14 service accounts are svc\_routeplan and the 13 listed as Possible. |   |   |   |   |   |   |
| Account | Type | Grade | What happened | State at cut-off | Action | Evidence |
| svc\_routeplan | Service account, Domain Admins, local admin on APP14 and SQL04. Password set 2017-08-14 | Confirmed | Ticket requested 1 Nov. Used from 4 Nov for the RoutePlan server and the password store copy. How the password was learned is Probable (cracked ticket) | Enabled. Still runs RoutePlan daily | Remove from Domain Admins and deny remote sign-in now. Replace with new accounts on the clean server | winsec\_events.csv rows 657, 2246, 2258 to 2261; network\_register.xlsx Service and admin accounts |
| a-cburns | Domain Admins. Privileged account of e111206. Password set 2026-09-02 | Confirmed | Used by the intruder from the RoutePlan server by NTLM: FS03 four times, WS-3306, DBY-DISP-07. Used from DBY-DISP-07 to APP14 on 10 Nov. How it was obtained is Probable (password store copy) | Enabled. Also in normal use from BPT-PAW-04 | Disable now. Issue a new account from a clean computer | winsec\_events.csv auth\_package NTLM V2, 6 rows; row 4673 |
| e107733 | User. TOTP | Confirmed (session only) | Session taken over 1 Nov 01:12:31 to 04:50:44. No sign that the password was known | Enabled. Has an open session that was live during the 15 Nov leak | End session. New password and second factor | ra-gw01\_session.log seq 1180785 to 1182970 |
| e121457 | User. Push | Confirmed (session only) | Session taken over 4 Nov 21:48:55 to 6 Nov 01:55:10. No sign that the password was known | Enabled | New password and second factor | ra-gw01\_session.log seq 1183083 to 1185559 |
| e109518 | User. Push | Attempt | Password guessed on 4 Nov. Push refused. No session. Own sign-in on 5 Nov was normal. Not the way in | Disabled 10 Nov 11:05 | New password and second factor, then re-enable (step 10) | ra-gw01\_session.log seq 1183585, 1183587, 1185235 to 1185237 |
| e114957 | User. TOTP | Attempt | Password guessed on 5 Nov. Push not answered. No session. Not mentioned in the ticket | Enabled. Password unchanged as far as the records show | New password and second factor (step 10) | ra-gw01\_session.log seq 1184900, 1184903 |
| e118204 | User of BPT-LT-2231 | No sign of involvement | Laptop matched to the alert in error | Enabled | None, beyond the company-wide reset | dhcp\_audit\_BPT-DHCP01.log lines 917 to 953 |
| svc\_timeclock | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 657 |
| svc\_crystal | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 659 |
| svc\_gpsarchive | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 660 |
| svc\_fuelmaster | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13). Do this one at 19:00 and test the pumps | winsec\_events.csv row 661 |
| svc\_sharepoint | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 662 |
| svc\_dispatchq | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 663 |
| svc\_print | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 664 |
| svc\_faxgw | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 665 |
| svc\_sql\_hr | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 666 |
| svc\_wsus | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 667 |
| svc\_sql\_fleet | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 668 |
| svc\_badge | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 669 |
| svc\_backupexec | Service account | Possible | Weak-format ticket requested by the intruder on 1 Nov. No misuse seen | Enabled | Reset (step 13) | winsec\_events.csv row 670 |
| krbtgt, MSOL\_4c1f09be2d71 and all other domain accounts | Domain | Probable | Secrets were included in the directory copy of 4 Nov | Unchanged | krbtgt twice, MSOL and all accounts once (steps 13, 16) | winsec\_events.csv rows 2259 to 2261; fw\_traffic\_export.csv row 5261, sessionid 88351261 |

**Sheet: Sessions**

| Sessions used by the intruder |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Times in UTC. Subtract 5 hours for Eastern from 1 November 06:00 UTC. |   |   |   |   |   |   |   |   |   |   |
| Kind | Session | Account | Start (UTC) | End (UTC) | From | Tunnel address or host | Status | Grade | Notes | Evidence |
| Gateway | 5f9288c03df37ee4c74a | e107733 | 2026-11-01 06:12:31 | 2026-11-01 09:50:44 | 198.51.100.23 | 10.60.8.112 | Taken over | Confirmed | Original device D-a9c0a55ba0, intruder device D-f66b86ea6a, client StratConnect/5.6.2 (Linux x86\_64). Open during the first leak. Expired 3 Nov 15:05:33 Eastern | seq 1180785, 1180852, 1180858, 1182970 |
| Gateway | 7b49bd76973cbe0291b6 | e121457 | 2026-11-05 02:48:55 | 2026-11-06 06:55:10 | 192.0.2.144 | 10.60.9.27 | Taken over | Confirmed | Original device D-d041361811, intruder device D-4277498b26, same Linux client. Open during the second leak. Both tunnels up at once on 5 Nov. Expired 6 Nov 17:10:39 Eastern | seq 1183083, 1184639, 1185348, 1185559 |
| Desktop | RDP 88234013 | e107733 | 2026-11-01 06:47:12 | 2026-11-01 09:48:50 | 10.60.8.112 | BPT-RDS02 | Intruder | Confirmed | Recon and ticket requests | winsec\_events.csv row 656; fw\_traffic\_export.csv row 1245, sessionid 88234013 |
| Desktop | RDP 88350381 | svc\_routeplan | 2026-11-05 03:14:02 | 2026-11-05 05:34:03 | 10.60.9.27 | BPT-APP14 | Intruder | Confirmed | Hidden program installed, password store copied | winsec\_events.csv row 2246; fw\_traffic\_export.csv row 5301, sessionid 88350381 |
| Desktop | RDP 88368198 | svc\_routeplan | 2026-11-06 02:51:29 | 2026-11-06 06:50:07 | 10.60.9.27 | BPT-APP14 | Intruder | Confirmed | Archive 1 built and fetched | fw\_traffic\_export.csv row 6055, sessionid 88368198 |
| File server | 0x2c80faa | a-cburns | 2026-11-06 03:05:01 | 2026-11-06 04:36:06 | 10.10.30.14 | BPT-FS03 | Intruder | Confirmed | Entry 1: 5 files opened, 12 listed. End time is the last file event | winsec\_events.csv rows 2754 to 2784 |
| File server | 0xff1ceb4 | a-cburns | 2026-11-07 02:10:14 | 2026-11-07 05:01:13 | 10.10.30.14 | BPT-FS03 | Intruder | Confirmed | Entry 2: 9 files opened, 25 listed. End time is the last file event | winsec\_events.csv rows 3336 to 3389 |
| File server | 0xaac7920 | a-cburns | 2026-11-08 12:04:50 | 2026-11-08 12:23:40 | 10.10.30.14 | BPT-FS03 | Intruder | Confirmed | Entry 3: 3 files opened, 4 listed. End time is the last file event | winsec\_events.csv rows 3608 to 3625 |
| File server | 0x5661ce9 | a-cburns | 2026-11-11 02:04:41 | 2026-11-11 02:51:07 | 10.10.30.14 | BPT-FS03 | Intruder | Confirmed | Entry 4: 8 files opened, 9 listed. End time is the last file event | winsec\_events.csv rows 4678 to 4701 |
| Network | 0x4f0ef5e | a-cburns | 2026-11-09 07:11:49 |   | 10.10.30.14 | BPT-WS-3306 | Intruder | Confirmed | Hidden program installed | winsec\_events.csv rows 3778, 3779 |
| Network | 0x76ab028 | a-cburns | 2026-11-09 07:31:06 |   | 10.10.30.14 | DBY-DISP-07 | Intruder | Confirmed | Hidden program installed | winsec\_events.csv rows 3780, 3781 |
| Desktop | RDP 88437697 | a-cburns | 2026-11-11 01:51:58 | 2026-11-11 04:05:49 | 10.42.7.31 | BPT-APP14 | Intruder | Confirmed | Return through Danbury after the ticket was marked contained | winsec\_events.csv row 4673; fw\_traffic\_export.csv row 8733, sessionid 88437697 |

**Sheet: Open\_sessions**

| Gateway sessions open at 07:00 on 16 November |   |   |   |   |   |
|---|---|---|---|---|---|
| 40 sessions with a SESSION\_START and no SESSION\_END. 30 were open during the 15 November leak. End all 40. Grade: Possible. No takeover seen. |   |   |   |   |   |
| Session | User | Started (Eastern) | Would expire (Eastern) | Open during 15 Nov leak? | Evidence |
| 589b976e782f103ddbff | e104680 | 2026-11-13 07:10:31 | 2026-11-16 07:10:31 | Yes | ra-gw01\_session.log seq 1187511 |
| d149c8e8757495a86b03 | e113095 | 2026-11-13 07:44:20 | 2026-11-16 07:44:20 | Yes | ra-gw01\_session.log seq 1187532 |
| 7e46e0c9d865ed85f1d1 | e103162 | 2026-11-13 07:56:24 | 2026-11-16 07:56:24 | Yes | ra-gw01\_session.log seq 1187545 |
| e943ee463ac248db6c34 | e111627 | 2026-11-13 07:58:22 | 2026-11-16 07:58:22 | Yes | ra-gw01\_session.log seq 1187548 |
| a9fc60fc7879bdfe41b4 | e117926 | 2026-11-13 12:21:36 | 2026-11-16 12:21:36 | Yes | ra-gw01\_session.log seq 1187618 |
| 7ed95689f3bfebf43cec | e123606 | 2026-11-13 12:23:57 | 2026-11-16 12:23:57 | Yes | ra-gw01\_session.log seq 1187621 |
| 15575d47b7701573d4b3 | e112804 | 2026-11-13 17:05:27 | 2026-11-16 17:05:27 | Yes | ra-gw01\_session.log seq 1187675 |
| f12fd121458c75cf50f8 | e104401 | 2026-11-13 17:07:47 | 2026-11-16 17:07:47 | Yes | ra-gw01\_session.log seq 1187679 |
| ddbf5e3b671dbf78b03c | e112192 | 2026-11-13 17:20:54 | 2026-11-16 17:20:54 | Yes | ra-gw01\_session.log seq 1187684 |
| 35830084e20c4839e5cf | e120408 | 2026-11-13 17:30:43 | 2026-11-16 17:30:43 | Yes | ra-gw01\_session.log seq 1187688 |
| 11ed9432c9bd350dc240 | e106010 | 2026-11-13 17:33:32 | 2026-11-16 17:33:32 | Yes | ra-gw01\_session.log seq 1187691 |
| 6d69f28f5e8a371af555 | e111697 | 2026-11-13 17:36:44 | 2026-11-16 17:36:44 | Yes | ra-gw01\_session.log seq 1187697 |
| c732e2e02bfb8bc419b5 | e107885 | 2026-11-13 19:06:42 | 2026-11-16 19:06:42 | Yes | ra-gw01\_session.log seq 1187727 |
| aa72099e0bd9d3f70c76 | e107687 | 2026-11-13 19:57:10 | 2026-11-16 19:57:10 | Yes | ra-gw01\_session.log seq 1187756 |
| 9cd3e6864e776a4485c7 | e113762 | 2026-11-13 20:44:00 | 2026-11-16 20:44:00 | Yes | ra-gw01\_session.log seq 1187765 |
| 17372a2bf215d52dc779 | e117081 | 2026-11-13 21:01:35 | 2026-11-16 21:01:35 | Yes | ra-gw01\_session.log seq 1187773 |
| e28a924720c747514c2d | e121094 | 2026-11-14 07:42:39 | 2026-11-17 07:42:39 | Yes | ra-gw01\_session.log seq 1187843 |
| 9fe880536f3e704434e0 | e107733 | 2026-11-14 07:54:44 | 2026-11-17 07:54:44 | Yes | ra-gw01\_session.log seq 1187847 |
| a7fc57654034cf154c98 | e115369 | 2026-11-14 09:00:27 | 2026-11-17 09:00:27 | Yes | ra-gw01\_session.log seq 1187863 |
| e1afa8b74d1435fbd577 | e114524 | 2026-11-14 12:08:48 | 2026-11-17 12:08:48 | Yes | ra-gw01\_session.log seq 1187892 |
| 3273adbfa4c22a4e4d7e | e108705 | 2026-11-14 12:47:30 | 2026-11-17 12:47:30 | Yes | ra-gw01\_session.log seq 1187902 |
| 9e112e8e6133f0fa43f7 | e114957 | 2026-11-14 19:07:19 | 2026-11-17 19:07:19 | Yes | ra-gw01\_session.log seq 1187953 |
| af06abd5c2f86fd42683 | e119022 | 2026-11-14 19:28:33 | 2026-11-17 19:28:33 | Yes | ra-gw01\_session.log seq 1187962 |
| 892c1efc9601e8df1a15 | e104772 | 2026-11-14 20:14:22 | 2026-11-17 20:14:22 | Yes | ra-gw01\_session.log seq 1187972 |
| fd50f9848359ab9921dd | e112267 | 2026-11-14 20:16:12 | 2026-11-17 20:16:12 | Yes | ra-gw01\_session.log seq 1187975 |
| 3771e3a997f0e28330a0 | e113345 | 2026-11-15 05:54:48 | 2026-11-18 05:54:48 | Yes | ra-gw01\_session.log seq 1188004 |
| 3456fc9b4687a2f1d5f1 | e112382 | 2026-11-15 07:38:58 | 2026-11-18 07:38:58 | Yes | ra-gw01\_session.log seq 1188019 |
| e95ca95c53a041af742e | e120373 | 2026-11-15 07:40:01 | 2026-11-18 07:40:01 | Yes | ra-gw01\_session.log seq 1188022 |
| d230291d38da6d4e120d | e123319 | 2026-11-15 08:28:35 | 2026-11-18 08:28:35 | Yes | ra-gw01\_session.log seq 1188036 |
| e3697a9ce7e40cb149cd | e116840 | 2026-11-15 17:29:41 | 2026-11-18 17:29:41 | Yes | ra-gw01\_session.log seq 1188096 |
| e2f4b4f0286f52922040 | e122316 | 2026-11-15 19:35:10 | 2026-11-18 19:35:10 | No | ra-gw01\_session.log seq 1188116 |
| 94f133c46da1bb8d7f51 | e119470 | 2026-11-16 05:01:49 | 2026-11-19 05:01:49 | No | ra-gw01\_session.log seq 1188143 |
| eee3f7d9fc18c509bcd6 | e104943 | 2026-11-16 05:03:47 | 2026-11-19 05:03:47 | No | ra-gw01\_session.log seq 1188146 |
| e5a86bcbd2262177dad2 | e121224 | 2026-11-16 05:05:54 | 2026-11-19 05:05:54 | No | ra-gw01\_session.log seq 1188149 |
| 21548d02930d60258b4e | e121736 | 2026-11-16 05:36:22 | 2026-11-19 05:36:22 | No | ra-gw01\_session.log seq 1188155 |
| d6503c3c7f99476f9e8d | e114029 | 2026-11-16 06:03:18 | 2026-11-19 06:03:18 | No | ra-gw01\_session.log seq 1188166 |
| 61f9cf5d2b2d50bc7ac3 | e117675 | 2026-11-16 06:06:32 | 2026-11-19 06:06:32 | No | ra-gw01\_session.log seq 1188169 |
| 3fe3ae9795a7f07e7cdc | e117558 | 2026-11-16 06:09:05 | 2026-11-19 06:09:05 | No | ra-gw01\_session.log seq 1188172 |
| c91f6679851765d9978e | e121018 | 2026-11-16 06:19:07 | 2026-11-19 06:19:07 | No | ra-gw01\_session.log seq 1188177 |
| 0a22236a951c98bc339d | e109603 | 2026-11-16 06:19:56 | 2026-11-19 06:19:56 | No | ra-gw01\_session.log seq 1188180 |

**Sheet: Indicators**

| Indicators: addresses, domains, files and other signs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Addresses are the substitutes used in the exports. Get the real ones from the log platform before sharing. |   |   |   |   |   |   |   |
| Type | Indicator | Detail | What it is | Grade | State | Action | Evidence |
| Address | 203.0.113.61 | Bluefjord Cloud AS, SE | First gateway leak, 31 Oct | Confirmed | Not blocked | Block | ra-gw01\_http.log lines 247 to 391 |
| Address | 203.0.113.118 | Bluefjord Cloud AS, SE | Second and third gateway leaks, 3 and 15 Nov | Confirmed | Not blocked | Block | ra-gw01\_http.log lines 749 to 856, 2306 to 2393 |
| Address | 198.51.100.23 | Norrlake Hosting BV, NL | Took over the session of e107733 | Confirmed | Not blocked | Block | ra-gw01\_session.log seq 1180852 |
| Address | 192.0.2.144 | Cascadia Virtual Servers, US | Took over the session of e121457. Received route A | Confirmed | Not blocked | Block | ra-gw01\_session.log seq 1184639 |
| Address | 192.0.2.201 | Cascadia Virtual Servers, US | Control address for tilesync.exe | Confirmed | Blocked 10 Nov, CHG0031921 | Keep | fw\_traffic\_export.csv dstip filter, 176 closed and 270 denied |
| Address | 198.51.100.77 | Norrlake Hosting BV, NL | Received route B | Confirmed | Blocked 10 Nov, CHG0031921 | Keep | fw\_traffic\_export.csv row 7128, sessionid 88394066 |
| Address | 203.0.113.190 | Oriel Datacenter Ltd, GB | Control address for fsstatus.exe. Receiving route C | Confirmed | NOT BLOCKED, IN USE | Block now | fw\_traffic\_export.csv dstip filter, 70 rows |
| Domain | maps-tilecache.net | 192.0.2.201 | Imitates the RoutePlan map service. The real one is routetiles.com | Confirmed | Address blocked | Block by name | fw\_traffic\_export.csv hostname |
| Domain | files.transfer-depot.net | 198.51.100.77 | File drop | Confirmed | Address blocked | Block by name | fw\_traffic\_export.csv hostname |
| Domain | status.fleetsync-cloud.net | 203.0.113.190 | Imitates FleetSync. The real one is fleetsync.com | Confirmed | NOT BLOCKED, IN USE | Block by name now | fw\_traffic\_export.csv hostname |
| File | tilesync.exe | sha256 (first 24): a6fad2f3d0e842bb9b45762d | C:\\ProgramData\\RoutePlan\\ on APP14; C:\\Windows\\Temp\\ on WS-3306. Hidden access program. 1,386,496 bytes | Confirmed | On disk when last seen | Search all computers | edr\_telemetry.jsonl lines 400, 402, 694 |
| File | rpdir.exe | sha256 (first 24): ebd6cca1e2fc0f9320662f5a | C:\\ProgramData\\RoutePlan\\cache\\. Used for the password store copy (Probable) | Confirmed | On disk when last seen | Search all computers | edr\_telemetry.jsonl line 404 |
| File | rpcache.exe | sha256 (first 24): 7a7cc82e8bf67559e4a8d5df | C:\\ProgramData\\RoutePlan\\cache\\. 7-Zip, renamed. Same fingerprint as the company's own 7z.exe, so do not block by fingerprint | Confirmed | On disk when last seen | Search all computers | edr\_telemetry.jsonl lines 483, 564, 836 |
| File | rpsync.exe | sha256 (first 24): cb11f98190895a58470b1e83 | C:\\ProgramData\\RoutePlan\\cache\\. rclone upload tool, renamed | Confirmed | On disk when last seen | Search all computers | edr\_telemetry.jsonl lines 630, 840 |
| File | rpx.exe | sha256 (first 24): 621880ea152c7270fcfaca73 | C:\\ProgramData\\RoutePlan\\cache\\. Runs programs on other computers | Confirmed | On disk when last seen | Search all computers | edr\_telemetry.jsonl lines 694, 696 |
| File | fsstatus.exe | No fingerprint. No agent on this host | C:\\ProgramData\\FleetSync\\ on DBY-DISP-07. Hidden access program | Confirmed | Running | Search all computers. The genuine agent is C:\\Program Files\\FleetSync\\fsagent.exe | winsec\_events.csv row 3781; edr\_telemetry.jsonl line 696 |
| File | cache01.dat, cache02.dat, cache03.dat | 1,874,336,204; 5,418,902,771; 3,121,447,930 bytes | Encrypted archives in C:\\ProgramData\\RoutePlan\\cache\\ | Confirmed | Deletion not seen | Preserve | edr\_telemetry.jsonl lines 488, 571, 839 |
| File | l1.txt, l2.txt, l3.txt, rp.ini, job file r |   | File lists, upload settings and copy list. These would settle the open questions | Confirmed | Deletion not seen | Preserve | edr\_telemetry.jsonl lines 483, 564, 836, 630, 652 |
| File | t14.txt | 31,866 bytes | C:\\Users\\e107733\\AppData\\Local\\Temp\\ on RDS02. Likely the ticket output | Confirmed | Deletion not seen | Preserve | edr\_telemetry.jsonl line 132 |
| Task | \\RoutePlan\\TileCacheRefresh |   | Starts tilesync.exe as SYSTEM at every start of APP14 | Confirmed | Present | Preserve, then discard with the old server | edr\_telemetry.jsonl line 401 |
| Service | RoutePlan Tile Sync |   | On BPT-WS-3306, installed 9 Nov 02:12 Eastern | Confirmed | Present | Search all computers | winsec\_events.csv row 3779 |
| Service | FleetSync Status Helper |   | On DBY-DISP-07, installed 9 Nov 02:31 Eastern | Confirmed | Present | Search all computers | winsec\_events.csv row 3781 |
| Client | StratConnect/5.6.2 (Linux x86\_64) | Devices D-f66b86ea6a, D-4277498b26 | Gateway client seen only in the two takeovers | Confirmed |   | Alert on it | ra-gw01\_session.log seq 1180852, 1184639 |
| Pattern | GET /vpn/idp/discovery with req above 24,000 bytes and resp near 65,000 |   | The gateway leak. Normal requests are 470 bytes or less and replies 1,163 bytes or less | Confirmed |   | Alert on it | ra-gw01\_http.log 327 lines |

**Sheet: Transfers**

| Transfers and volumes |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bytes from the final (close) firewall record of each connection. GB and ratio are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Transfer | From | To | Start (UTC) | End (UTC) | Start (Eastern) | Bytes on the wire | GB on the wire | Bytes at rest | Wire / rest | What | Left the network? | Grade | Evidence |
| Entry 1 | BPT-FS03 | BPT-APP14 | 2026-11-06 03:05:12 | 2026-11-06 04:40:02 | 2026-11-05 22:05:12 EST | 2155331000 | 2.1553 | 2111000000 | 1.021 | 5 files opened (sizes from the index, MB) | No | Confirmed | fw\_traffic\_export.csv row 5974, sessionid 88368369, rcvdbyte |
| Entry 2 | BPT-FS03 | BPT-APP14 | 2026-11-07 02:10:20 | 2026-11-07 05:12:30 | 2026-11-06 21:10:20 EST | 6308758999 | 6.3088 | 6179000000 | 1.021 | 9 files opened | No | Confirmed | fw\_traffic\_export.csv row 6724, sessionid 88385631, rcvdbyte |
| Entry 3 | BPT-FS03 | BPT-APP14 | 2026-11-08 12:04:51 | 2026-11-08 12:29:41 | 2026-11-08 07:04:51 EST | 216451999 | 0.2165 | 212000000 | 1.021 | 3 files opened | No | Confirmed | fw\_traffic\_export.csv row 7141, sessionid 88395384, rcvdbyte |
| Unlogged copy | BPT-FS03 | BPT-APP14 | 2026-11-08 13:06:10 | 2026-11-08 13:40:30 | 2026-11-08 08:06:10 EST | 641207733 | 0.6412 |   |   | Files not known. About 628 MB at rest if the usual 1.021 ratio holds. More than a million combinations of the 47 files add to 628 MB, so size does not identify them | No sign of it | Confirmed (volume) | fw\_traffic\_export.csv row 7167, sessionid 88395749, rcvdbyte |
| Entry 4 | BPT-FS03 | BPT-APP14 | 2026-11-11 02:04:40 | 2026-11-11 03:00:30 | 2026-11-10 21:04:40 EST | 3711334999 | 3.7113 | 3635000000 | 1.021 | 8 files opened | No | Confirmed | fw\_traffic\_export.csv row 8681, sessionid 88437907, rcvdbyte |
| Password store | BPT-DC02 | BPT-APP14 | 2026-11-05 04:36:11 | 2026-11-05 04:37:45 | 2026-11-04 23:36:11 EST | 41880316 | 0.0419 |   |   | Directory replication | Not seen separately | Confirmed (volume) | fw\_traffic\_export.csv row 5261, sessionid 88351261, rcvdbyte |
| Archive 3 to Danbury | BPT-APP14 | DBY-DISP-07 | 2026-11-11 04:12:08 | 2026-11-11 05:20:33 | 2026-11-10 23:12:08 EST | 3208536327 | 3.2085 | 3121447930 | 1.0279 | Matches cache03.dat by size | No | Probable (contents) | fw\_traffic\_export.csv row 8782, sessionid 88439721, rcvdbyte |
| ROUTE A | BPT-APP14 | 192.0.2.144 through the gateway | 2026-11-06 05:10:33 | 2026-11-06 06:38:31 | 2026-11-06 00:10:33 EST | 1925693015 | 1.9257 | 1874336204 | 1.0274 | Matches cache01.dat by size | YES | Confirmed (volume), Probable (archive 1) | fw\_traffic\_export.csv row 6051, sessionid 88369305, rcvdbyte |
| ROUTE B | BPT-APP14 | 198.51.100.77 | 2026-11-08 05:10:41 | 2026-11-08 11:41:43 | 2026-11-08 00:10:41 EST | 5571173938 | 5.5712 | 5418902771 | 1.0281 | cache02.dat, named in the command line | YES | Confirmed | fw\_traffic\_export.csv row 7128, sessionid 88394066, sentbyte |
| ROUTE C | DBY-DISP-07 | 203.0.113.190 | 2026-11-09 07:36:09 | 2026-11-16 09:04:21 | 2026-11-09 02:36:09 EST | 1389044892 | 1.389 |   |   | Part of cache03.dat by timing. 42 large transfers and 28 small check-ins | YES, STILL OPEN | Confirmed (volume), Probable (archive 3) | fw\_traffic\_export.csv dstip 203.0.113.190, 70 close rows, sentbyte; see Danbury\_outflow |
| Total that left the network |   |   |   |   |   | 8885911845 | 8.8859 |   |   |   |   |   |   |
| Ticket figure for route B: all 79 rows added |   |   |   |   |   | 225144064124 | 225.144 |   |   |   |   |   |   |
| Share of archive 3 sent |   |   |   |   |   | 0.4328 |   |   |   | Large transfers, divided by the route B wire/rest ratio, divided by the size of cache03.dat |   |   |   |
| Desktop traffic, not counted above |   |   |   |   |   | 538413501 |   |   |   | Screen traffic of the four intruder desktops. It could carry what was on screen or in the clipboard. The records cannot show that |   |   |   |

**Sheet: Danbury\_outflow**

| Route C: each large transfer from DBY-DISP-07 to 203.0.113.190 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 42 connections above 1 MB. Another 28 small check-ins bring the route total to the figure in Transfers. |   |   |   |   |   |   |   |   |   |
| Start (UTC) | End (UTC) | Start (Eastern) | Night of | Seconds | Bytes sent | Evidence: fw\_traffic\_export.csv | Night of | Transfers | Bytes sent |
| 2026-11-11 06:07:40 | 2026-11-11 06:11:06 | 2026-11-11 01:07:40 EST | Tue 10 Nov | 206 | 30381753 | row 8800, sessionid 88440722 | Tue 10 Nov | 5 | 162308857 |
| 2026-11-11 07:06:34 | 2026-11-11 07:11:14 | 2026-11-11 02:06:34 EST | Tue 10 Nov | 280 | 31591532 | row 8823, sessionid 88441087 | Wed 11 Nov | 8 | 264168971 |
| 2026-11-11 07:43:43 | 2026-11-11 07:49:51 | 2026-11-11 02:43:43 EST | Tue 10 Nov | 368 | 30136667 | row 8827, sessionid 88441252 | Thu 12 Nov | 7 | 242226683 |
| 2026-11-11 08:18:17 | 2026-11-11 08:22:34 | 2026-11-11 03:18:17 EST | Tue 10 Nov | 257 | 33492639 | row 8834, sessionid 88441480 | Fri 13 Nov | 8 | 260976266 |
| 2026-11-11 09:26:41 | 2026-11-11 09:30:53 | 2026-11-11 04:26:41 EST | Tue 10 Nov | 252 | 36706266 | row 8850, sessionid 88441989 | Sat 14 Nov | 7 | 235786367 |
| 2026-11-12 03:06:25 | 2026-11-12 03:10:17 | 2026-11-11 22:06:25 EST | Wed 11 Nov | 232 | 31613384 | row 9454, sessionid 88459652 | Sun 15 Nov | 7 | 223529046 |
| 2026-11-12 04:05:37 | 2026-11-12 04:10:49 | 2026-11-11 23:05:37 EST | Wed 11 Nov | 312 | 34589348 | row 9471, sessionid 88460126 |   |   |   |
| 2026-11-12 05:11:52 | 2026-11-12 05:16:46 | 2026-11-12 00:11:52 EST | Wed 11 Nov | 294 | 34726680 | row 9508, sessionid 88460568 | Average, last five nights |   | 245,337,466.60 |
| 2026-11-12 05:46:58 | 2026-11-12 05:52:20 | 2026-11-12 00:46:58 EST | Wed 11 Nov | 322 | 28430182 | row 9524, sessionid 88460855 |   |   |   |
| 2026-11-12 06:36:26 | 2026-11-12 06:41:16 | 2026-11-12 01:36:26 EST | Wed 11 Nov | 290 | 36437097 | row 9533, sessionid 88461206 |   |   |   |
| 2026-11-12 07:41:56 | 2026-11-12 07:45:30 | 2026-11-12 02:41:56 EST | Wed 11 Nov | 214 | 36439542 | row 9543, sessionid 88461455 |   |   |   |
| 2026-11-12 08:36:51 | 2026-11-12 08:40:01 | 2026-11-12 03:36:51 EST | Wed 11 Nov | 190 | 28752027 | row 9549, sessionid 88461701 |   |   |   |
| 2026-11-12 09:27:34 | 2026-11-12 09:30:51 | 2026-11-12 04:27:34 EST | Wed 11 Nov | 197 | 33180711 | row 9558, sessionid 88461966 |   |   |   |
| 2026-11-13 03:34:36 | 2026-11-13 03:39:08 | 2026-11-12 22:34:36 EST | Thu 12 Nov | 272 | 36860132 | row 10171, sessionid 88479441 |   |   |   |
| 2026-11-13 04:35:02 | 2026-11-13 04:38:16 | 2026-11-12 23:35:02 EST | Thu 12 Nov | 194 | 36623348 | row 10196, sessionid 88479947 |   |   |   |
| 2026-11-13 05:02:37 | 2026-11-13 05:09:27 | 2026-11-13 00:02:37 EST | Thu 12 Nov | 410 | 36486129 | row 10206, sessionid 88480055 |   |   |   |
| 2026-11-13 06:20:40 | 2026-11-13 06:24:28 | 2026-11-13 01:20:40 EST | Thu 12 Nov | 228 | 34385960 | row 10234, sessionid 88480436 |   |   |   |
| 2026-11-13 07:18:56 | 2026-11-13 07:25:19 | 2026-11-13 02:18:56 EST | Thu 12 Nov | 383 | 35137131 | row 10245, sessionid 88480613 |   |   |   |
| 2026-11-13 08:26:40 | 2026-11-13 08:30:27 | 2026-11-13 03:26:40 EST | Thu 12 Nov | 227 | 29043891 | row 10256, sessionid 88481026 |   |   |   |
| 2026-11-13 09:25:07 | 2026-11-13 09:28:30 | 2026-11-13 04:25:07 EST | Thu 12 Nov | 203 | 33690092 | row 10268, sessionid 88481484 |   |   |   |
| 2026-11-14 03:11:26 | 2026-11-14 03:17:36 | 2026-11-13 22:11:26 EST | Fri 13 Nov | 370 | 31944074 | row 10836, sessionid 88499134 |   |   |   |
| 2026-11-14 04:10:41 | 2026-11-14 04:17:19 | 2026-11-13 23:10:41 EST | Fri 13 Nov | 398 | 36308213 | row 10849, sessionid 88499468 |   |   |   |
| 2026-11-14 04:51:33 | 2026-11-14 04:54:53 | 2026-11-13 23:51:33 EST | Fri 13 Nov | 200 | 34325261 | row 10860, sessionid 88499533 |   |   |   |
| 2026-11-14 05:50:31 | 2026-11-14 05:57:33 | 2026-11-14 00:50:31 EST | Fri 13 Nov | 422 | 30209044 | row 10879, sessionid 88499800 |   |   |   |
| 2026-11-14 06:56:44 | 2026-11-14 07:03:46 | 2026-11-14 01:56:44 EST | Fri 13 Nov | 422 | 31659470 | row 10889, sessionid 88500161 |   |   |   |
| 2026-11-14 07:46:54 | 2026-11-14 07:50:14 | 2026-11-14 02:46:54 EST | Fri 13 Nov | 200 | 28567738 | row 10894, sessionid 88500276 |   |   |   |
| 2026-11-14 08:15:05 | 2026-11-14 08:19:15 | 2026-11-14 03:15:05 EST | Fri 13 Nov | 250 | 34611320 | row 10898, sessionid 88500324 |   |   |   |
| 2026-11-14 09:10:44 | 2026-11-14 09:15:14 | 2026-11-14 04:10:44 EST | Fri 13 Nov | 270 | 33351146 | row 10902, sessionid 88500455 |   |   |   |
| 2026-11-15 03:32:23 | 2026-11-15 03:39:27 | 2026-11-14 22:32:23 EST | Sat 14 Nov | 424 | 36877185 | row 11144, sessionid 88508028 |   |   |   |
| 2026-11-15 04:12:17 | 2026-11-15 04:15:52 | 2026-11-14 23:12:17 EST | Sat 14 Nov | 215 | 33808379 | row 11153, sessionid 88508306 |   |   |   |
| 2026-11-15 05:07:42 | 2026-11-15 05:12:00 | 2026-11-15 00:07:42 EST | Sat 14 Nov | 258 | 33154258 | row 11173, sessionid 88508645 |   |   |   |
| 2026-11-15 06:25:11 | 2026-11-15 06:32:15 | 2026-11-15 01:25:11 EST | Sat 14 Nov | 424 | 35825441 | row 11197, sessionid 88509105 |   |   |   |
| 2026-11-15 07:18:36 | 2026-11-15 07:22:03 | 2026-11-15 02:18:36 EST | Sat 14 Nov | 207 | 31876899 | row 11202, sessionid 88509205 |   |   |   |
| 2026-11-15 08:07:36 | 2026-11-15 08:14:18 | 2026-11-15 03:07:36 EST | Sat 14 Nov | 402 | 34616109 | row 11208, sessionid 88509359 |   |   |   |
| 2026-11-15 09:05:11 | 2026-11-15 09:08:26 | 2026-11-15 04:05:11 EST | Sat 14 Nov | 195 | 29628096 | row 11216, sessionid 88509663 |   |   |   |
| 2026-11-16 03:15:36 | 2026-11-16 03:22:24 | 2026-11-15 22:15:36 EST | Sun 15 Nov | 408 | 35951407 | row 11435, sessionid 88515869 |   |   |   |
| 2026-11-16 04:07:18 | 2026-11-16 04:10:44 | 2026-11-15 23:07:18 EST | Sun 15 Nov | 206 | 35031666 | row 11448, sessionid 88516384 |   |   |   |
| 2026-11-16 05:32:50 | 2026-11-16 05:36:28 | 2026-11-16 00:32:50 EST | Sun 15 Nov | 218 | 31677841 | row 11474, sessionid 88516676 |   |   |   |
| 2026-11-16 06:15:41 | 2026-11-16 06:19:17 | 2026-11-16 01:15:41 EST | Sun 15 Nov | 216 | 29287291 | row 11484, sessionid 88516733 |   |   |   |
| 2026-11-16 07:23:11 | 2026-11-16 07:27:56 | 2026-11-16 02:23:11 EST | Sun 15 Nov | 285 | 29775682 | row 11494, sessionid 88516970 |   |   |   |
| 2026-11-16 08:27:01 | 2026-11-16 08:31:42 | 2026-11-16 03:27:01 EST | Sun 15 Nov | 281 | 32213912 | row 11503, sessionid 88517301 |   |   |   |
| 2026-11-16 08:59:51 | 2026-11-16 09:04:21 | 2026-11-16 03:59:51 EST | Sun 15 Nov | 270 | 29591247 | row 11507, sessionid 88517358 |   |   |   |
| Large transfers |   |   |   |   | 1388996190 |   |   |   |   |
| 28 small check-ins |   |   |   |   | 48702 |   |   |   |   |
| Route C total |   |   |   |   | 1389044892 |   |   |   |   |

**Sheet: Files**

| All 47 files on the restricted shares |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Opened = access\_mask 0x120089 (content read) by a-cburns from 10.10.30.14. Listed = 0x100080 (name, size and dates only). The last two columns are rows in winsec\_events.csv. |   |   |   |   |   |   |   |   |   |   |
| File | Share | Path | Size MB | Data found | People in file | Intruder access | Taken? | Opened (UTC) | Listed, row | Opened, row |
| F01 | Payroll\$ | W2\\W2\_2025\_employee\_copies.pdf | 702 | SSN | 7226 | Opened | Archive 1: left by route A | 2026-11-06T03:07:35Z | 2755 | 2767 |
| F02 | Payroll\$ | W2\\W2\_2024\_employee\_copies.pdf | 688 | SSN | 6558 | Opened | Archive 1: left by route A | 2026-11-06T03:36:49Z | 2756 | 2770 |
| F03 | Payroll\$ | W2\\W2\_2023\_employee\_copies.pdf | 671 | SSN | 5670 | Listed only | No |   | 2757 |   |
| F04 | Payroll\$ | Archive\\W2\_2022\_employee\_copies.pdf | 655 | SSN | 4773 | Listed only | No |   | 2758 |   |
| F05 | Payroll\$ | Archive\\W2\_2021\_employee\_copies.pdf | 640 | SSN | 3920 | Listed only | No |   | 2759 |   |
| F06 | Payroll\$ | Archive\\W2\_2020\_employee\_copies.pdf | 588 | SSN | 3333 | Listed only | No |   | 2760 |   |
| F07 | Payroll\$ | DirectDeposit\\DD\_enrollment\_current.xlsx | 96 | BANK | 6719 | Opened | Archive 1: left by route A | 2026-11-06T04:05:29Z | 2761 | 2772 |
| F08 | Payroll\$ | DirectDeposit\\DD\_forms\_scanned\_2025.pdf | 611 | BANK | 1517 | Opened | Archive 1: left by route A | 2026-11-06T04:10:30Z | 2762 | 2779 |
| F09 | Payroll\$ | Contractors\\1099\_2025.xlsx | 14 | TIN | 186 | Opened | Archive 1: left by route A | 2026-11-06T04:36:06Z | 2763 | 2784 |
| F10 | Payroll\$ | Garnishments\\garnish\_register\_2026.xlsx | 6 | SSN | 285 | Listed only | No |   | 2764 |   |
| F11 | Payroll\$ | Schedules\\pay\_calendar\_2027.xlsx | 1 | NONE | 0 | Listed only | No |   | 2765 |   |
| F12 | Payroll\$ | UnionDues\\dues\_remit\_2026.xlsx | 9 | NAME | 4863 | Listed only | No |   | 2766 |   |
| F13 | DriverQual\$ | Active\\DQ\_master\_active.accdb | 412 | SSN; DL | 4863 | Opened | Archive 2: left by route B | 2026-11-07T02:12:48Z | 3337 | 3362 |
| F14 | DriverQual\$ | Active\\DQ\_files\_A-F.pdf | 1480 | SSN; DL | 1290 | Opened | Archive 2: left by route B | 2026-11-07T02:25:00Z | 3338 | 3363 |
| F15 | DriverQual\$ | Active\\DQ\_files\_G-L.pdf | 1390 | SSN; DL | 1190 | Opened | Archive 2: left by route B | 2026-11-07T03:06:41Z | 3339 | 3369 |
| F16 | DriverQual\$ | Active\\DQ\_files\_M-R.pdf | 1322 | SSN; DL | 1220 | Opened | Archive 2: left by route B | 2026-11-07T03:45:53Z | 3340 | 3373 |
| F17 | DriverQual\$ | Active\\DQ\_files\_S-Z.pdf | 1207 | SSN; DL | 1163 | Opened | Archive 2: left by route B | 2026-11-07T04:23:13Z | 3341 | 3383 |
| F18 | DriverQual\$ | Active\\Roster\_by\_terminal.xlsx | 3 | NAME | 5195 | Opened | Archive 2: left by route B | 2026-11-07T04:57:22Z | 3342 | 3386 |
| F19 | DriverQual\$ | MedCert\\MedCert\_log\_2026.xlsx | 25 | DL; MED | 4863 | Opened | Archive 2: left by route B | 2026-11-07T04:58:16Z | 3343 | 3387 |
| F20 | DriverQual\$ | MedCert\\MedCert\_log\_2025.xlsx | 22 | DL; MED | 4992 | Opened | Archive 2: left by route B | 2026-11-07T04:59:47Z | 3344 | 3388 |
| F21 | DriverQual\$ | MedCert\\MedCert\_log\_2024.xlsx | 21 | DL; MED | 4536 | Listed only | No |   | 3345 |   |
| F22 | DriverQual\$ | MedCert\\scan\_batch\_2026Q3.zip | 318 | Not indexed. Scanned medical certificates |   | Opened | Archive 2: left by route B | 2026-11-07T05:01:13Z | 3346 | 3389 |
| F23 | DriverQual\$ | Terminated\\DQ\_term\_2021-2023.pdf | 1610 | SSN; DL | 987 | Opened | Archive 3: partly left by route C | 2026-11-11T02:07:15Z | 3347, 4679 | 4688 |
| F24 | DriverQual\$ | Terminated\\DQ\_term\_2024-2026.pdf | 1350 | SSN; DL | 1141 | Opened | Archive 3: partly left by route C | 2026-11-11T02:29:02Z | 3348, 4680 | 4692 |
| F25 | DriverQual\$ | Terminated\\DQ\_term\_2017-2020.pdf | 1488 | SSN; DL | 924 | Listed only | No |   | 3349, 4681 |   |
| F26 | DriverQual\$ | DrugAlcohol\\DA\_results\_2023.xlsx | 31 | SSN; MED | 1664 | Opened | Archive 3: partly left by route C | 2026-11-11T02:47:22Z | 3350, 4682 | 4695 |
| F27 | DriverQual\$ | DrugAlcohol\\DA\_results\_2024.xlsx | 32 | SSN; MED | 1859 | Opened | Archive 3: partly left by route C | 2026-11-11T02:48:10Z | 3351, 4683 | 4696 |
| F28 | DriverQual\$ | DrugAlcohol\\DA\_results\_2025.xlsx | 33 | SSN; MED | 2196 | Opened | Archive 3: partly left by route C | 2026-11-11T02:48:59Z | 3352, 4684 | 4697 |
| F29 | DriverQual\$ | DrugAlcohol\\DA\_results\_2026.xlsx | 35 | SSN; MED | 1822 | Opened | Archive 3: partly left by route C | 2026-11-11T02:49:49Z | 3353, 4685 | 4699 |
| F30 | DriverQual\$ | DrugAlcohol\\DA\_followup\_SAP.xlsx | 4 | SSN; MED | 99 | Opened | Archive 3: partly left by route C | 2026-11-11T02:50:40Z | 3354, 4686 | 4700 |
| F31 | DriverQual\$ | DrugAlcohol\\COC\_scans\_2026.pdf | 540 | SSN | 1822 | Opened | Archive 3: partly left by route C | 2026-11-11T02:51:07Z | 3355, 4687 | 4701 |
| F32 | DriverQual\$ | MVR\\MVR\_batch\_2026.xlsx | 94 | DL | 4863 | Opened | Copied to APP14. No sign it left | 2026-11-08T12:07:24Z | 3356, 3609 | 3614 |
| F33 | DriverQual\$ | MVR\\MVR\_batch\_2025.xlsx | 88 | DL | 4992 | Opened | Copied to APP14. No sign it left | 2026-11-08T12:15:44Z | 3357, 3610 | 3621 |
| F34 | DriverQual\$ | MVR\\MVR\_applicants\_2026.xlsx | 30 | DL | 640 | Opened | Copied to APP14. No sign it left | 2026-11-08T12:23:40Z | 3358, 3611 | 3625 |
| F35 | DriverQual\$ | MVR\\MVR\_batch\_2024.xlsx | 81 | DL | 4536 | Listed only | No |   | 3359, 3612 |   |
| F36 | DriverQual\$ | Applications\\App\_packets\_2026.pdf | 760 | SSN; DL | 640 | Listed only | No |   | 3360 |   |
| F37 | DriverQual\$ | Applications\\App\_packets\_2025.pdf | 905 | SSN; DL | 630 | Listed only | No |   | 3361 |   |
| F38 | Safety\$ | Claims\\WC\_claims\_2022-2026.xlsx | 58 | SSN; MED | 1075 | No record | No |   |   |   |
| F39 | Safety\$ | Accidents\\Accident\_register\_2026.xlsx | 17 | DL | 340 | No record | No |   |   |   |
| F40 | Safety\$ | Training\\training\_status\_2026.xlsx | 7 | NAME | 7148 | No record | No |   |   |   |
| F41 | Safety\$ | Training\\trainer\_certs.xlsx | 2 | DL | 97 | No record | No |   |   |   |
| F42 | HRBenefits\$ | Enrollment\\enrollment\_2026.xlsx | 44 | SSN; MED | 5075 | No record | No |   |   |   |
| F43 | HRBenefits\$ | Enrollment\\enrollment\_2025.xlsx | 43 | SSN; MED | 4985 | No record | No |   |   |   |
| F44 | HRBenefits\$ | COBRA\\cobra\_2024-2026.xlsx | 12 | SSN | 463 | No record | No |   |   |   |
| F45 | HRBenefits\$ | Leave\\fmla\_2026.xlsx | 8 | MED | 357 | No record | No |   |   |   |
| F46 | Legal\$ | Matters\\claimants\_open.xlsx | 4 | SSN; MED | 74 | No record | No |   |   |   |
| F47 | Legal\$ | Matters\\subpoena\_log.xlsx | 1 | NONE | 0 | No record | No |   |   |   |
| Do not add the People in file column. The same person is in many files. Use the People sheet. |   |   |   |   |   |   |   |   |   |   |

**Sheet: People**

| People by state of residence, each counted once |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Distinct person\_token in fs03\_person\_index.xlsx, Persons sheet. Filters are in Trace, P01 to P13. |   |   |   |   |   |   |   |   |   |   |   |   |
| State | Archives 1 and 2 (left) | Added by archive 3 (partly left) | Taken | Added by files opened only | Total opened or taken | Of total: with Restricted data | Of total: name, ID and location only | Taken, with Restricted data | Of total: SSN or taxpayer number | Of total: SSN | Rest of the index | Ceiling: everyone in the index |
| Connecticut | 5027 | 720 | 5747 | 297 | 6044 | 6014 | 30 | 5717 | 5559 | 5455 | 1109 | 7153 |
| New York | 2197 | 278 | 2475 | 141 | 2616 | 2603 | 13 | 2462 | 2406 | 2361 | 482 | 3098 |
| Massachusetts | 898 | 129 | 1027 | 51 | 1078 | 1068 | 10 | 1017 | 997 | 977 | 220 | 1298 |
| New Jersey | 624 | 82 | 706 | 35 | 741 | 736 | 5 | 701 | 677 | 662 | 140 | 881 |
| No address on file | 47 | 8 | 55 | 0 | 55 | 55 | 0 | 55 | 52 | 50 | 6 | 61 |
| Total | 8793 | 1217 | 10010 | 524 | 10534 | 10476 | 58 | 9952 | 9691 | 9505 | 1957 | 12491 |
| Floor: 10,534. Every file the log shows the intruder opened. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ceiling: 12,491. Reached only if the unlogged 0.641 GB copy on 8 November included everyone else in the index. That copy is too small to hold every remaining file, so the true number is probably lower. |   |   |   |   |   |   |   |   |   |   |   |   |
| Not in either number: people in scan\_batch\_2026Q3.zip (F22), about 1,140 scanned pages, taken in archive 2. HR expects drivers hired or recertified in July to September 2026, so most are probably in F13 and F19 already. |   |   |   |   |   |   |   |   |   |   |   |   |
| Why archive columns do not repeat people: archive 3 holds 5,969 people, but 4,752 of them are already in archives 1 and 2. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: People\_by\_type**

| People by file group and by type of data |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Distinct people among the 25 opened files. Rows overlap, so do not add them. Bank-only people matter to Legal: some state laws cover an account number only with its access code. |   |   |   |   |   |   |   |
| Group | Files | CT | NY | MA | NJ | No address | Total |
| Archive 1 | F01, F02, F07, F08, F09 | 4984 | 2174 | 886 | 615 | 47 | 8706 |
| Archive 2 (without F22) | F13, F14, F15, F16, F17, F18, F19, F20, F22 | 3343 | 1475 | 587 | 433 | 28 | 5866 |
| Archive 3 | F23, F24, F26, F27, F28, F29, F30, F31 | 3402 | 1488 | 607 | 440 | 32 | 5969 |
| Opened only | F32, F33, F34 | 3514 | 1564 | 616 | 453 | 27 | 6174 |
| Social Security number | F01, F02, F13, F14, F15, F16, F17, F23, F24, F26, F27, F28, F29, F30, F31 | 5455 | 2361 | 977 | 662 | 50 | 9505 |
| Taxpayer number (1099) | F09 | 104 | 45 | 20 | 15 | 2 | 186 |
| Driver's license number | F13, F14, F15, F16, F17, F19, F20, F23, F24, F32, F33, F34 | 4361 | 1909 | 769 | 557 | 35 | 7631 |
| Bank account and routing number | F07, F08 | 3985 | 1741 | 705 | 487 | 41 | 6959 |
| Medical, drug or alcohol test record | F19, F20, F26, F27, F28, F29, F30 | 3488 | 1546 | 616 | 452 | 29 | 6131 |
| Social Security or taxpayer number | F09 and the SSN files above | 5559 | 2406 | 997 | 677 | 52 | 9691 |
| Bank details and nothing else restricted | F07, F08 only | 158 | 56 | 20 | 24 | 3 | 261 |

… (5 more sheets in the original file: Not\_part, Ticket\_vs\_records, Notifications, Trace, Trace\_firewall)

## INC0048213\_report.docx

[Open the file](output/INC0048213_report.docx) · Word document, 204 KB

To: Opal Sullivan, Director, Network Operations and Security; Luz Foster, Legal. From: Network Support. 16 November 2026. Period: 30 October to 07:00 on 16 November 2026. Times are Eastern unless marked UTC.

[TABLE]

**What happened.** On 1 November an intruder used a fault in our remote access gateway to take over a session an employee had already signed in to. That needed no password and no phone approval. By 4 November they controlled the RoutePlan server and had copied the company password store. They then opened personnel and driver files on file server FS03. **8.886 GB has left the network by three routes, and one route is still open.** The ticket's 225.1 GB counts the same data many times over.

**How sure.** The stolen sessions, the accounts used, the files opened and the amounts sent are all shown directly in the logs. How the sessions were obtained, and what is inside the encrypted archives that left, are best explanations supported by the logs.

**Who is affected.** Files the intruder opened name **10,534 people**. They hold Social Security numbers, license numbers, bank details, and medical and drug test records.

| **People, each counted once**           | **CT**    | **NY**    | **MA**    | **NJ**  | **No address** | **Total**  |
|-----------------------------------------|-----------|-----------|-----------|---------|----------------|------------|
| In files that have left or are leaving  | 5,747     | 2,475     | 1,027     | 706     | 55             | 10,010     |
| In files opened, with no sign they left | 297       | 141       | 51        | 35      | 0              | 524        |
| **Total**                               | **6,044** | **2,616** | **1,078** | **741** | **55**         | **10,534** |

The total could rise. On 8 November 0.641 GB was copied from FS03 while its log was off, and we cannot see which files. The ceiling is 12,491, everyone in the FS03 index. One stolen batch of scanned medical certificates has also not been counted.

| **Step** | **Do this**                                                                                                                                      | **Who**                                    | **When**              |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-----------------------|
| 1        | Disconnect **DBY-DISP-07** (Danbury) at its switch port. Leave it powered on. Block 203.0.113.190.                                               | Network Operations                         | Now. Before 22:00 Mon |
| 2        | Disconnect **BPT-WS-3306** (HQ payroll print room) the same way. This is the infected HQ computer. Laptop BPT-LT-2231 is not.                    | Network Operations                         | Now                   |
| 3        | Close the remote access gateway to the internet and end every session. The fault was used again on Sunday 15 November.                           | Director approves, Network Operations      | Now                   |
| 4        | Limit the RoutePlan server to sending route sheets. Disable administrator account a-cburns. Take domain administrator rights from svc_routeplan. | Network Operations, Systems Administration | Now                   |
| 5        | Call the insurance carrier. **The 72-hour deadline passed on Friday 13 November at 09:26.**                                                      | Legal                                      | Today                 |
| 6        | Cancel the reimage of BPT-LT-2231.                                                                                                               | Director                                   | Before 10:00 Tue      |
| 7        | Approve the move of RoutePlan to a clean server.                                                                                                 | Director                                   | 09:15 call            |
| 8        | Approve a company-wide password reset from 13:30 Tuesday.                                                                                        | Director                                   | 09:15 call            |

**The buses keep their route sheets.** The old server sends the 12:45 sheets on Tuesday and is disconnected at 13:15. Those sheets are good to the end of Wednesday. The clean server is due at 03:15 Wednesday and is not needed until the 04:15 run on Thursday, 25 hours later.

**Legal dates.** New York letters are due by **10 December 2026** and Connecticut by **9 January 2027**. Massachusetts and New Jersey set no day but expect no delay. No student records were involved. Section 6 has the detail for Legal to confirm.

I have taken the 09:15 call to be on Tuesday 17 November. Steps 1 to 5 should not wait for it.

#### 1. How they got in and what they did

Findings carry the SEC-014 grades. **Confirmed**: a record shows it directly. **Probable**: the best explanation, with two or more independent signs and nothing against it. **Possible**: fits the records, but so do other explanations.

(picture: Diagram of the intruder path: gateway, desktop server, RoutePlan server, domain controller, file server, Danbury desk and HQ shared PC, with three routes by which data left.)

Figure 1. The path through the network and the three routes out.

**The way in.** The gateway is the server staff use to work remotely. On 31 October, 3 November and 15 November, outside addresses sent its sign-in page requests about 50 times the normal size. It answered 327 of them with about 65 KB each instead of the usual 1.2 KB. \[Confirmed\] The extra content was most likely a piece of the gateway's memory, including the tokens that keep signed-in staff connected. \[Probable: both sessions later stolen were open during a leak, and neither was picked up with a password\]

The intruder used two of those sessions, belonging to e107733 (1 November, 01:12) and e121457 (4 November, 21:48). Each was picked up from a rented server, on a different device, with no new sign-in. \[Confirmed\] Nothing in the records suggests either employee did anything wrong.

**Looking around, 1 November.** The intruder tried 164 internal addresses and opened a desktop on server RDS02. From there they asked for sign-in tickets for 14 service accounts, the accounts that programs run under. The tickets came in an old, weak format that can be cracked away from our network. \[Confirmed\]

**Taking control, 4 November.** At 22:14 they signed in to the RoutePlan server, BPT-APP14, as svc_routeplan. \[Confirmed\] That account has been a domain administrator since RoutePlan was installed, and its password dates from 2017. They probably cracked it from the ticket. \[Probable\] They installed a hidden program, tilesync.exe, which starts with the server and takes instructions from outside. At 23:36 they used the account to copy the password store from domain controller BPT-DC02. \[Confirmed\] **Every company password should be treated as stolen.** \[Probable\]

**Collecting and sending, 5 to 10 November.** Working from the RoutePlan server with the administrator account a-cburns, the intruder opened 25 files on FS03, packed 22 of them into three encrypted archives and began sending them out. \[Confirmed\] On 8 November they also stopped FS03 from forwarding its log, then cleared it. \[Confirmed\] The a-cburns sign-in most likely came from the copied password store. \[Probable\]

**Keeping a way back, 9 November.** They put hidden programs on BPT-WS-3306 and DBY-DISP-07. \[Confirmed\] The block placed on 10 November at 16:38 covered two outside addresses. The Danbury computer used a third. Four hours later the intruder came back through Danbury, collected more files and has been sending them out each night since. \[Confirmed\]

#### 2. Timeline

The gateway keeps Eastern time and the other logs keep UTC, so the two columns below come from different sources. Clocks went back on 1 November. All events are Confirmed. The workbook gives the source for each, and more events.

| **Eastern**  | **UTC**      | **Event**                                                                         |
|--------------|--------------|-----------------------------------------------------------------------------------|
| 31 Oct 18:41 | 31 Oct 22:41 | First leak from the gateway, 142 oversized replies to 203.0.113.61                |
| 1 Nov 01:12  | 1 Nov 06:12  | Session of e107733 taken over. Held until 04:50                                   |
| 1 Nov 01:58  | 1 Nov 06:58  | Tickets requested for 14 service accounts from RDS02                              |
| 3 Nov 19:32  | 4 Nov 00:32  | Second leak, 97 replies to 203.0.113.118                                          |
| 4 Nov 21:48  | 5 Nov 02:48  | Session of e121457 taken over. Held until 6 Nov 01:55                             |
| 4 Nov 22:14  | 5 Nov 03:14  | Sign-in to the RoutePlan server as svc_routeplan. Hidden program running by 22:26 |
| 4 Nov 23:36  | 5 Nov 04:36  | Password store copied from domain controller DC02                                 |
| 5 Nov 22:05  | 6 Nov 03:05  | First entry to FS03 as a-cburns. Five payroll files opened                        |
| 6 Nov 00:10  | 6 Nov 05:10  | **Route A.** Archive 1 leaves through the stolen gateway session, until 01:38     |
| 6 Nov 21:10  | 7 Nov 02:10  | Second entry to FS03. Nine driver files opened                                    |
| 8 Nov 00:10  | 8 Nov 05:10  | **Route B.** Archive 2 uploaded to 198.51.100.77, until 06:41                     |
| 8 Nov 07:04  | 8 Nov 12:04  | Third entry to FS03. Three driving record files opened                            |
| 8 Nov 07:50  | 8 Nov 12:50  | FS03 log forwarding stopped. 0.641 GB copied from 08:06. Log cleared at 11:22     |
| 9 Nov 02:11  | 9 Nov 07:11  | Hidden programs placed on WS-3306, then on DBY-DISP-07 at 02:31                   |
| 10 Nov 09:26 | 10 Nov 14:26 | **Detection.** Alert NW-C2-07. Ticket opened at 09:41                             |
| 10 Nov 16:38 | 10 Nov 21:38 | Two outside addresses blocked. Ticket marked contained at 16:50                   |
| 10 Nov 20:51 | 11 Nov 01:51 | Intruder returns through Danbury. Fourth entry to FS03, eight driver files opened |
| 10 Nov 22:05 | 11 Nov 03:05 | Upload of archive 3 blocked 22 times. Archive copied to Danbury at 23:12          |
| 11 Nov 01:07 | 11 Nov 06:07 | **Route C.** Data starts leaving from Danbury, then every night                   |
| 15 Nov 18:04 | 15 Nov 23:04 | Third leak from the gateway, 88 replies                                           |
| 16 Nov 04:04 | 16 Nov 09:04 | Latest transfer from Danbury in the records                                       |

#### 3. Systems, accounts and sessions, and where they stand

State is as of 07:00 on 16 November. None of the affected computers shows as isolated in the records.

| **System**  | **What happened**                                                                                | **Grade** | **State now**                        |
|-------------|--------------------------------------------------------------------------------------------------|-----------|--------------------------------------|
| RA-GW01     | Remote access gateway. Leaked memory three times                                                 | Confirmed | **Still exposed.** No fix recorded   |
| DBY-DISP-07 | Danbury dispatch desk 7. Hidden program fsstatus.exe                                             | Confirmed | **Active.** Sending data out nightly |
| BPT-APP14   | RoutePlan server. Intruder's base, hidden program tilesync.exe                                   | Confirmed | Running. Outbound calls blocked      |
| BPT-WS-3306 | Shared HQ desktop. Hidden program tilesync.exe                                                   | Confirmed | Running. Outbound calls blocked      |
| BPT-FS03    | File server. Files opened, log cleared                                                           | Confirmed | In use                               |
| BPT-DC02    | Domain controller. Password store copied                                                         | Confirmed | In use                               |
| BPT-RDS02   | Desktop server. Used on 1 November only                                                          | Confirmed | In use                               |
| BPT-SQL04   | RoutePlan database. svc_routeplan has full rights here, but only its usual daily sign-in is seen | Possible  | In use                               |
| BPT-PAW-04  | Administrator workstation. See section 8                                                         | Possible  | In use                               |

| **Account or session**     | **What happened**                                                                           | **Grade** | **State now**                               |
|----------------------------|---------------------------------------------------------------------------------------------|-----------|---------------------------------------------|
| svc_routeplan              | Domain administrator. Used to take the RoutePlan server and the password store              | Confirmed | Enabled                                     |
| a-cburns                   | Domain administrator. Used for the FS03 entries and the spread on 9 and 10 November         | Confirmed | Enabled                                     |
| 13 other service accounts  | Crackable tickets requested. No misuse seen                                                 | Possible  | Enabled                                     |
| All other domain accounts  | Included in the copied password store                                                       | Probable  | Passwords unchanged                         |
| e107733, session 5f9288c0… | Taken over 1 November, 01:12 to 04:50. May explain the sign-outs this user reported         | Confirmed | Ended 3 November                            |
| e121457, session 7b49bd76… | Taken over 4 November 21:48 to 6 November 01:55, while the user was also connected          | Confirmed | Ended 6 November                            |
| 40 gateway sessions        | Open at 07:00. 30 of them were also open during the 15 November leak. No misuse seen so far | Possible  | **Open**                                    |
| e109518 and e114957        | An outsider guessed their passwords. The phone approval stopped both                        | Attempt   | e109518 disabled, can be restored (step 10) |

#### 4. What was opened, what left and how many people

Volumes are decimal gigabytes measured at the firewall. “At rest” is the size on disk of the archive or, where there is none, of the files.

| **Data**                                                                                                                                       | **People** | **At rest** | **Left**     | **Route and time**                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------|------------|-------------|--------------|----------------------------------------------------------------------|
| **Archive 1.** 5 payroll files: W-2s for 2024 and 2025, direct deposit list and forms, 1099s                                                   | 8,706      | 1.874       | 1.926        | **A.** Stolen gateway session to 192.0.2.144. 6 Nov, 00:10 to 01:38  |
| **Archive 2.** 9 driver files: all current driver files, master list, roster, medical certificate logs for 2025 and 2026, scanned certificates | 5,866      | 5.419       | 5.571        | **B.** Upload to a file drop at 198.51.100.77. 8 Nov, 00:10 to 06:41 |
| **Archive 3.** 8 driver files: former drivers 2021 to 2026, drug and alcohol tests 2023 to 2026                                                | 5,969      | 3.121       | 1.389 so far | **C.** Danbury to 203.0.113.190. Nightly from 11 Nov, **still open** |
| **Opened only.** 3 driving record files: 2025, 2026 and applicants                                                                             | 6,174      | 0.212       | None seen    | Copied to the RoutePlan server, 8 Nov                                |
| **Not known.** Files copied while the FS03 log was off                                                                                         | Not known  | 0.628 est.  | None seen    | 0.641 GB to the RoutePlan server, 8 Nov, 08:06 to 08:40              |
| **Total that left**                                                                                                                            |            |             | **8.886**    |                                                                      |

**How sure.** The files opened and the volumes are Confirmed. What is inside the archives is Probable: they are encrypted, but the files opened match each archive in time and in volume. The upload command for route B names archive 2. Routes A and C are matched to archives 1 and 3 by size and time. \[Probable\] About 43% of archive 3 has gone. At the recent rate of 0.245 GB a night the rest would take about a week, so step 1 tonight still saves more than half of it. We cannot tell whether a part-archive can be read, so everyone in it is counted as taken.

**Seen but not opened.** The intruder listed 12 more files in the Payroll and DriverQual shares, including W-2s for 2020 to 2023. There is no record of them touching the Safety, HRBenefits or Legal shares.

**The ticket's 225.1 GB is wrong.** For a long transfer the firewall writes a running total every five minutes. The dashboard added all 79 lines together. The last line is the true figure, 5.571 GB.

**FS03's disk encryption does not help us.** It protects a stolen disk. The intruder read the files through a signed-in account, which receives them decrypted. The state exemptions for encrypted data should not be relied on.

| **State**          | **Archives 1, 2 (all gone)** | **Added by archive 3** | **Taken**  | **Opened only** | **Total**  | **Of these, with Restricted data** |
|--------------------|------------------------------|------------------------|------------|-----------------|------------|------------------------------------|
| Connecticut        | 5,027                        | 720                    | 5,747      | 297             | 6,044      | 6,014                              |
| New York           | 2,197                        | 278                    | 2,475      | 141             | 2,616      | 2,603                              |
| Massachusetts      | 898                          | 129                    | 1,027      | 51              | 1,078      | 1,068                              |
| New Jersey         | 624                          | 82                     | 706        | 35              | 741        | 736                                |
| No address on file | 47                           | 8                      | 55         | 0               | 55         | 55                                 |
| **Total**          | **8,793**                    | **1,217**              | **10,010** | **524**         | **10,534** | **10,476**                         |

A person in several files is counted once, so the people columns in the first table do not add up to 10,534. The 58 people without Restricted data appear only in a roster with name, employee ID and location.

**By type of data:** Social Security or taxpayer number, 9,691 people. Driver's license number, 7,631. Bank account, 6,959. Medical, drug or alcohol test record, 6,131. Most people have more than one.

**Two things could change the count.** (1) The unlogged copy on 8 November. If it added nobody, the total is 10,534. If it included everyone else in the index, it is 12,491, made up of CT 7,153, NY 3,098, MA 1,298, NJ 881 and 61 with no address. (2) The scanned certificates, about 1,140 pages in archive 2. They should show drivers hired or recertified from July to September, most of whom are probably counted already. Somebody has to open the scans to be certain.

#### 5. Failed attempts, and activity that was not part of this

| **What the logs show**                                                                                     | **Finding**                                                                                                                                                                                                 |
|------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Password guessing at the gateway.** 2,874 failures from 46 addresses, 1 to 5 November                    | **Attempt.** Two guesses were right (e109518 on 4 November, e114957 on 5 November). Phone approval was refused or ignored and no session opened. This was not the way in. No link to the intruder was found |
| **Blocked by our firewall.** 318 probes on 1 November, 22 uploads on 10 November, 270 outbound calls since | **Attempt.** All by the intruder. The calls show the hidden programs on APP14 and WS-3306 are still running                                                                                                 |
| **Scanning of the public sign-in page.** 620 requests from 34 addresses                                    | **Attempt.** Routine internet scanning. Only public pages were returned                                                                                                                                     |
| **1,937 connections from 10.10.5.25**, 3 to 4 November                                                     | **Not part.** Our own vulnerability scanner, inside its approved window (CHG0031877)                                                                                                                        |
| **Laptop BPT-LT-2231** (e118204), collected on 10 November                                                 | **Not part.** At 09:26, when the alert fired, its usual address was on BPT-WS-3306 because of switch work (CHG0031915). The check used 14:26, which was the alert's UTC time                                |
| **a-cburns on FS03, 6 November, 18:10 to 19:05**                                                           | **Not part.** Approved permission clean-up from BPT-PAW-04 (CHG0031902). The account's four other visits that week and the next came from the RoutePlan server, at other hours, and were the intruder       |
| **Four sessions resumed from a hosting company** (e111366, e121102, e111745, e115011)                      | **Probably not part.** Same device and software as before, back within 30 seconds, ordinary use. A personal VPN would explain it. Ask the four users                                                        |
| **61.529 GB from BPT-FS02** over 17 nights                                                                 | **Not part.** Contracted nightly backup to Northeast Offsite                                                                                                                                                |

#### 6. Who has to be told, and by when

**Insurance carrier (Long Wharf Specialty, policy CY-44-208163): deadline missed.** Detection was the alert on Tuesday 10 November at 09:26, so the 72 hours ended on Friday 13 November at 09:26. The ticket still showed no notice at 07:58 today. Call the claims line today, and ask which outside investigators the policy accepts before hiring any.

**People and state agencies.** Dates run from 10 November, the cautious choice. They come from working knowledge of the state laws, without access to the current text. **Legal confirms.**

| **State**     | **People** | **Latest date**                                       | **Trigger**                                             | **Agencies**                                                         | **Must be offered**                                                                            |
|---------------|------------|-------------------------------------------------------|---------------------------------------------------------|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| Connecticut   | 6,014      | **9 Jan 2027**, 60 days. A Saturday, so work to 8 Jan | Access or taking                                        | Attorney General, no later than the letters                          | 24 months of identity theft protection if an SSN or taxpayer number is involved (5,559 people) |
| New York      | 2,603      | **10 Dec 2026**, 30 days                              | Access or taking                                        | Attorney General, Department of State, State Police                  | Nothing set by law                                                                             |
| Massachusetts | 1,068      | No fixed day. As soon as practicable                  | Taking or misuse. Legal to decide on the 51 opened only | Attorney General, Office of Consumer Affairs and Business Regulation | 18 months of credit monitoring if an SSN is involved (977 people)                              |
| New Jersey    | 736        | No fixed day. Most expedient time possible            | Access                                                  | State Police, **before** the letters                                 | Nothing set by law                                                                             |
| No address    | 55         | As the state, once known                              |                                                         |                                                                      | HR to search for addresses                                                                     |

I suggest one mailing for every state on **Friday 4 December**, six days inside the New York date. Massachusetts needs its own letter, because it may not describe the breach or give the number of residents. Legal should also check the federal rules on drug and alcohol test records.

**School districts: not triggered.** FS03 holds no student records, and RoutePlan holds only vehicle, stop and road data. Legal may wish to check the contracts for wider duties. **Law enforcement: Legal decides.** We can hand over the log exports, the addresses, file fingerprints and timeline in the workbook, and the disk and memory images once taken.

#### 7. What to do, in order

Steps 1 to 8 are on page one. SEC-014 gives one hour to isolate a Severity 1 computer, so steps 1 and 2 need no further approval. Steps 1 to 5 should not stop a bus or a route sheet. If step 4 upsets a run, terminals still hold their last sheets.

| **Step** | **When**          | **Action**                                                                                                                                                                                                                                                                                                                                                                                         | **Owner**                                  |
|----------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| 1, 2     | Now               | Also block 203.0.113.61, 203.0.113.118, 198.51.100.23, 192.0.2.144 and the three domains in the workbook. Danbury uses its other dispatch desks                                                                                                                                                                                                                                                    | Network Operations                         |
| 3        | Now               | Keep the gateway closed until the vendor confirms a fixed version and its keys are replaced. 412 registered remote users lose access. Terminals reach RoutePlan without it                                                                                                                                                                                                                         | Director, Network Operations               |
| 4        | Now               | Allow BPT-APP14 only what publishing needs: terminals in on 443, SQL04, and the map service. SQL04 is on the same network segment, where the firewall has no effect, so filter at the switch port too. The firewall log shows no terminal traffic to it on 443, so test with one terminal before applying it to all. Make the account changes from a new administrator account on a clean computer | Network Operations, Systems Administration |
| 9        | Tue 09:30         | Capture memory, then disk: DBY-DISP-07 first, then BPT-WS-3306. Capture memory on BPT-APP14 while it runs. Finish Danbury before the power test there on Thu 19 Nov at 19:00                                                                                                                                                                                                                       | Network Support                            |
| 10       | Tue 10:00         | New passwords and second factor for e109518, e114957, e107733 and e121457. Re-enable e109518. Take a disk image of BPT-LT-2231, then the Director can release it                                                                                                                                                                                                                                   | Service Desk, Network Support              |
| 11       | Tue 12:45         | Last run from the old server. All 64 terminals confirm by 13:15 that they hold the sheets                                                                                                                                                                                                                                                                                                          | Operations                                 |
| 12       | Tue 13:15         | Disconnect BPT-APP14, leave it on and take its disk image. Start the 14-hour build on separate hardware: vendor image, data from SQL04, new accounts without domain rights. Compare the route data with a backup from before 1 November if there is one. Copy nothing from the old server                                                                                                          | Systems Administration, Routing            |
| 13       | Tue 13:30         | First reset of the domain master key (krbtgt). Reset all administrator, directory sync and service accounts. Do the fuel island account at 19:00 and test the pumps. Two people present                                                                                                                                                                                                            | Systems Administration                     |
| 14       | Tue 14:00         | Memory and disk images of FS03, RDS02, DC02, SQL04 and BPT-PAW-04. Keep RDS02 and BPT-PAW-04 off the network. Search every computer for the files in the workbook                                                                                                                                                                                                                                  | Network Support                            |
| 15       | Wed 03:15         | Clean server ready. Routing checks the sheets. First run 04:15, second chance 12:45                                                                                                                                                                                                                                                                                                                | Systems Administration, Routing            |
| 16       | Wed 14:00         | Second krbtgt reset. Every staff password changed by 17:00                                                                                                                                                                                                                                                                                                                                         | Systems Administration                     |
| 17       | Wed 18:00         | Go or no-go. If neither run worked, print paper sheets for Thursday                                                                                                                                                                                                                                                                                                                                | Director, Operations                       |
| 18       | Fri 20 Nov, 12:00 | Second report from the disk images: the 8 November copy, the archive lists, what left Danbury                                                                                                                                                                                                                                                                                                      | Network Support                            |
| 19       | Tue 24 Nov        | List the people in the scanned certificates and search for the 55 addresses                                                                                                                                                                                                                                                                                                                        | HR Records                                 |
| 20       | Fri 4 Dec         | Letters out, agencies told in the order each state requires                                                                                                                                                                                                                                                                                                                                        | Legal                                      |

##### How the buses keep their route sheets

RoutePlan sends sheets to 64 terminals at 04:15 and 12:45 on school days. A terminal that loses contact keeps its last sheets, and Operations accepts them to the end of the next school day.

| **School day** | **Sheets in use**                                              | **If the build is late**                     |
|----------------|----------------------------------------------------------------|----------------------------------------------|
| Tue 17 Nov     | 04:15 and 12:45 runs from the old server, limited as in step 4 | No effect                                    |
| Wed 18 Nov     | Tuesday 12:45 sheets, or new ones if the 04:15 run works       | No effect. Tuesday's sheets are good all day |
| Thu 19 Nov     | 04:15 run from the clean server. **This run must work**        | Paper sheets, printed on Wednesday evening   |

The build has 25 hours of slack. If there is no separate hardware, the disk image has to come first and the Wednesday runs will probably be missed, but Thursday still holds. If you approve on Monday, the whole plan can run one day earlier. **Leaving the server running until Tuesday is a risk for the Director to accept or refuse.** Step 4 limits it. The alternative is to disconnect it after the 12:45 run today.

**When this can be called contained:** steps 1 to 4, 12, 13 and 16 are done, and 24 hours pass with no traffic to the listed addresses from any computer.

#### 8. What the records cannot show

| **Gap**                                                                                                                                                                | **Effect on this report**                                                                                                             | **What would settle it**                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| FS03 log is blank from 07:50 to 11:22 on 8 November                                                                                                                    | Contents of the 0.641 GB copy are unknown. The people count has a floor and a ceiling                                                 | Copy list r and the copied files on the BPT-APP14 disk. FS03 disk image    |
| The archives are encrypted                                                                                                                                             | Their contents are Probable, not Confirmed                                                                                            | File lists l1.txt to l3.txt on the BPT-APP14 disk                          |
| How much of archive 3 left in usable form                                                                                                                              | Everyone in it is counted as taken                                                                                                    | DBY-DISP-07 disk and memory                                                |
| The gateway did not record what it leaked                                                                                                                              | 36, 63 and 38 sessions were open during the three leaks. Other tokens or keys may be out                                              | Vendor analysis of the gateway. Until then, replace all keys and passwords |
| a-cburns signed in 12 times from BPT-PAW-04 to BPT-APP14 and the domain controllers after the ticket opened. Our 13 November email says those servers were not touched | Possible. It may be routine work that was overlooked, or somebody else using the workstation. No conclusion is drawn about any person | Ask e111206. Examine BPT-PAW-04                                            |
| Most desktops, FS03, the domain controllers and BPT-PAW-04 have no monitoring agent. Traffic inside one network segment is not logged                                  | More hidden programs cannot be ruled out                                                                                              | The search in step 14                                                      |

… (the rest is in the original file)
