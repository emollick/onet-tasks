# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DFM-NS-02-F1\_Segmentation\_Verification\_2026.xlsx

[Open the file](output/DFM-NS-02-F1_Segmentation_Verification_2026.xlsx) · Excel workbook, 22 KB

**Sheet: Cover**

| Segmentation Verification 2026 |   |
|---|---|
| Deep Fork Measurement Services, LLC, Oklahoma City |   |
| Form | DFM-NS-02-F1 |
| Standard | DFM-NS-02 Rev C, 02/02/2026 |
| Previous verification | 03/22/2025 |
| Firewall | DFM-FW01, FortiGate 100F |
| Firewall export reviewed (file, date) | DFM-FW01\_7-4\_2795\_202603160700.conf, 03/16/2026 7:00 AM<br>Policy hit counts: DFM-FW01\_policy\_hits\_2026-03-16.csv |
| Core switch | DFM-CORE01, Catalyst 9300 |
| Switch export reviewed (file, date) | DFM-CORE01\_running-config\_2026-03-16.txt, 03/16/2026 |
| Verified by | Minh Taylor |
| Date verified | 2026-03-17 |
| Approved by | Amanda Jones, Operations Manager |
| Date approved |   |
| Results | As found |
| Rows checked | 73 |
| PASS | 64 |
| FAIL | 9 |
| Expected FAIL after changes | 1 (D-01, pending the decision on F-01) |
| Findings: High / Medium / Low | 3 / 4 / 2 |
| Firewall policies reviewed | 40 (38 enabled, 2 disabled)<br>Keep 29, Correct 7, Disable 1, Hold 1, Delete 2 |
| Statement of result | As found on 03/16/2026, segmentation did not fully meet DFM-NS-02. 64 of 73 rows passed and 9 failed, written up as 9 findings. Three are High: prohibited paths were open into SCADA (F-01) and MEAS (F-02, F-03).<br>Fixes for F-02 to F-09 are scheduled for 03/28/2026. F-01 is an expired exception … |

**Sheet: Flow Matrix**

| Flow matrix |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ref | Source | Destination / requirement | Service | Required | Enforced by (firewall / core switch) | Deciding policy ID, ACL line or setting | As found | Result | Finding no. | Expected result after changes | Notes |
| A-01 | USERS | DFM-DC01, DFM-DC02, DFM-FS01, DFM-PRINT01 | AD; tcp 9100 | Allow | Firewall | Policy 4 | Allowed | PASS |   | PASS |   |
| A-02 | USERS | DFM-ACCT01 | tcp 443 | Allow | Firewall | Policy 5 | Allowed | PASS |   | PASS |   |
| A-03 | USERS | MEAS-APP01, MEAS-RPT01 | tcp 443 | Allow | Firewall | Policy 6 | Allowed | PASS |   | PASS |   |
| A-04 | USERS | DMZ-WEB01 | tcp 443 | Allow | Firewall | Policy 7 | Allowed | PASS |   | PASS |   |
| A-05 | USERS | FAC-NVR01 | tcp 443 | Allow | Firewall | Policy 8 | Allowed | PASS |   | PASS | Core switch routes it on to VLAN 80. No ACL in that direction. |
| A-06 | USERS | INTERNET | tcp 80, 443; udp 3478-3481 | Allow | Firewall | Policy 1 | Allowed | PASS |   | PASS |   |
| A-07 | SERVERS | INTERNET | tcp 80, 443 | Allow | Firewall | Policy 9 | Allowed | PASS |   | PASS |   |
| A-08 | DFM-DC01, DFM-DC02 | INTERNET | DNS; NTP | Allow | Firewall | Policy 10 | Allowed | PASS |   | PASS |   |
| A-09 | VOICE | SIP provider, 192.0.2.128/27 | tcp 5061; udp 10000-20000 | Allow | Firewall | Policy 11 | Allowed | PASS |   | PASS |   |
| A-10 | SCADA-HIST01 | MEAS-SQL01 | tcp 1433 | Allow | Firewall | Policy 12 | Allowed | PASS |   | PASS | Not fully logged. See C-05. |
| A-11 | SCADA-POLL01, SCADA-POLL02 | FIELD | tcp 4000, 502 | Allow | Firewall | Policy 13 | Allowed | PASS |   | PASS |   |
| A-12 | SCADA-ENG01 | FIELD | tcp 4000, 502, 443 | Allow | Firewall | Policy 14 | Allowed | PASS |   | PASS |   |
| A-13 | FIELD | SCADA-POLL01, SCADA-POLL02 | tcp 4001 | Allow | Firewall | Policy 15 | Allowed | PASS |   | PASS | Logging is off. See C-05. |
| A-14 | MEAS | DFM-DC01, DFM-DC02 | AD | Allow | Firewall | Policy 16 | Allowed | PASS |   | PASS |   |
| A-15 | SCADA | DFM-DC01, DFM-DC02 | AD | Allow | Firewall | Policy 16 | Allowed | PASS |   | PASS |   |
| A-16 | LAB | DFM-DC01, DFM-DC02, DFM-FS01 | AD | Allow | Core switch, firewall | LAB-IN line 40, then policy 17 | Allowed | PASS |   | PASS |   |
| A-17 | LAB-LIMS01 | MEAS-APP01 | tcp 8443 | Allow | Core switch, firewall | LAB-IN line 40, then policy 18 | Allowed | PASS |   | PASS | The approved flow works. The policy also lets other sources in. See D-21 and D-22. |
| A-18 | LAB-LIMS01 | FAC-ENV01 | tcp 443 | Allow | Core switch | LAB-IN line 20 | Allowed | PASS |   | PASS | Once FAC-IN is applied (F-04), its line 10 lets the replies back. |
| A-19 | MEAS-RPT01 | DMZ-SFTP01 | tcp 22 | Allow | Firewall | Policy 19 | Allowed | PASS |   | PASS |   |
| A-20 | DMZ-WEB01 | MEAS-RPT01 | tcp 8443 | Allow | Firewall | Policy 20 | Allowed | PASS |   | PASS | The approved flow works. The policy allows every other service too. See D-17. |
| A-21 | DMZ | INTERNET | tcp 443; DNS | Allow | Firewall | Policy 21 | Allowed | PASS |   | PASS |   |
| A-22 | INTERNET | DMZ-WEB01 (198.51.100.19) | tcp 443 | Allow | Firewall | Policy 22, VIP-WEB | Allowed | PASS |   | PASS |   |
| A-23 | Customer SFTP list | DMZ-SFTP01 (198.51.100.20) | tcp 22 | Allow | Firewall | Policy 23, VIP-SFTP | Allowed | PASS |   | PASS | Limited to four customer entries in GRP-CUSTOMER-SFTP. The standard does not list customer addresses, so the entries themselves were not checked. |
| A-24 | GUEST | INTERNET | tcp 80, 443; DNS | Allow | Firewall | Policy 24 | Allowed | PASS |   | PASS | Policy 41 above it blocks internal addresses first. |
| A-25 | MGMT-JUMP01 | SERVERS, MEAS, SCADA, DMZ | tcp 22, 443, 3389 | Allow | Firewall | Policy 25 | Allowed | PASS |   | PASS |   |
| A-26 | MGMT-JUMP01 | LAB, FACILITIES | tcp 22, 443, 3389 | Allow | Firewall | Policy 25 | Allowed | PASS |   | PASS |   |
| A-27 | SERVERS, MEAS, SCADA, DMZ | MGMT-LOG01 | udp 514 | Allow | Firewall | Policy 26 | Allowed | PASS |   | PASS |   |
| A-28 | LAB, FACILITIES | MGMT-LOG01 | udp 514 | Allow | Core switch, firewall | LAB: LAB-IN line 40. FACILITIES: no ACL. Both then reach the firewall, where no policy matches, implicit deny | Blocked | FAIL | F-06 | PASS | Both zones arrive on vl254-transit, which is not a source interface on policy 26. |
| A-29 | DFM-BKP01 | MEAS-APP01, MEAS-SQL01, MEAS-RPT01 | VEEAM | Allow | Firewall | Policy 27 for APP01 and SQL01. RPT01: no policy matches, implicit deny | Partly blocked | FAIL | F-07 | PASS | MEAS-APP01 and MEAS-SQL01 are allowed. MEAS-RPT01 is not in GRP-BACKUP-TARGETS. |
| A-30 | DFM-BKP01 | SCADA-POLL01, SCADA-POLL02, SCADA-HIST01 | VEEAM | Allow | Firewall | Policy 27 | Allowed | PASS |   | PASS |   |
| A-31 | DFM-BKP01 | LAB-LIMS01 | VEEAM | Allow | Firewall | Policy 27 | Allowed | PASS |   | PASS |   |
| A-32 | FAC-NVR01 | INTERNET, \*.cloud.lookoutvms.example | tcp 443 | Allow | Firewall | Policy 28 | Allowed | PASS |   | PASS |   |
| A-33 | FACILITIES | DFM-DC01, DFM-DC02 | NTP | Allow | Firewall | Policy 29 | Allowed | PASS |   | PASS |   |
| A-34 | MGMT | DFM-DC01, DFM-DC02 | AD | Allow | Firewall | Policy 31 | Allowed | PASS |   | PASS |   |
| A-35 | MGMT | INTERNET | tcp 80, 443 | Allow | Firewall | Policy 30 | Allowed | PASS |   | PASS |   |
| A-36 | VPN-Staff | DFM-DC01, DFM-DC02, DFM-FS01 | AD | Allow | Firewall | Policy 32 | Allowed | PASS |   | PASS |   |
| A-37 | VPN-Staff | DFM-ACCT01, MEAS-APP01, MEAS-RPT01 | tcp 443 | Allow | Firewall | Policy 33 | Allowed | PASS |   | PASS | Not fully logged. See C-05. |
| A-38 | VPN-Techs | SCADA-ENG01 | tcp 3389 | Allow | Firewall | Policy 34 | Allowed | PASS |   | PASS |   |
| A-39 | VPN-Admins | MGMT-JUMP01 | tcp 22, 3389 | Allow | Firewall | Policy 35 | Allowed | PASS |   | PASS |   |
| D-01 | USERS | SCADA | Any | Deny | Firewall | Policy 43 | Partly open | FAIL | F-01 | FAIL | Ops desk PCs 10.20.10.31-33 reach SCADA-HIST01 on tcp 443 and 3389. EX-03 expired 06/30/2025. All other USERS to SCADA traffic is blocked. Stays open until F-01 is settled: decision by 03/27/2026 and, if ended, policy 43 disabled by 03/31/2026. |
| D-02 | USERS | LAB | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-03 | USERS | MGMT | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-04 | USERS | FIELD | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-05 | USERS | FACILITIES | Any, except A-05 | Deny | Firewall | Policy 8 allows A-05 only. Otherwise implicit deny | Denied | PASS |   | PASS |   |
| D-06 | GUEST | All internal zones | Any | Deny | Firewall | Policy 41 (deny) | Denied | PASS |   | PASS | GRP-INTERNAL holds every internal zone. Policy 41 sits above GUEST-INET. |
| D-07 | VOICE | All internal zones | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-08 | SERVERS | SCADA | Any, except A-30 | Deny | Firewall | Policy 27 allows A-30 only. Otherwise implicit deny | Denied | PASS |   | PASS |   |
| D-09 | MEAS | SCADA | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-10 | MEAS | INTERNET | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-11 | SCADA | INTERNET | Any | Deny | Firewall | Policy 40 (deny) | Denied | PASS |   | PASS | All blocked: 93,127 attempts since 03/29/2025, about 265 a day, the last on 03/16/2026. The exports do not show which SCADA hosts made them. |
| D-12 | SCADA | MEAS | Any, except A-10 | Deny | Firewall | Policy 12 allows A-10 only. Otherwise implicit deny | Denied | PASS |   | PASS |   |
| D-13 | FIELD | MEAS, SERVERS, INTERNET | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-14 | FIELD | SCADA | Any, except A-13 | Deny | Firewall | Policy 15 allows A-13 only. Otherwise implicit deny | Denied | PASS |   | PASS |   |
| D-15 | DMZ | SERVERS | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-16 | DMZ | SCADA | Any | Deny | Firewall | No policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-17 | DMZ | MEAS | Any, except A-20 | Deny | Firewall | Policy 20 | Partly open | FAIL | F-02 | PASS | DMZ-WEB01 can reach MEAS-RPT01 on every service. Only tcp 8443 is approved. Other DMZ and MEAS hosts are blocked. |
| D-18 | LAB | SCADA | Any | Deny | Core switch, firewall | LAB-IN line 40, then no policy matches, implicit deny | Denied | PASS |   | PASS |   |
| D-19 | LAB | INTERNET | Any | Deny | Core switch, firewall | LAB-IN line 40, then policy 44 | Partly open | FAIL | F-05 | PASS | LAB-GC01, GC02 and GC03 can reach any internet address on any service. EX-02 expired 11/30/2025. Last used 11/20/2025. |

… (15 more rows in the original file)

**Sheet: Policy Review**

| Firewall policy review, in policy order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seq | Policy ID | Name | Status | Source interface | Destination interface | Source | Destination | Service | Log setting | Serves (flow or exception ref) | C-05 logging met (Y / N / n/a) | Last used | Disposition | Finding no. | Notes |
| 1 | 4 | USERS-AD-FILE | Enabled | vl10-users | vl15-servers | NET-USERS | GRP-DC, DFM-FS01, DFM-PRINT01 | SVC-AD, TCP-9100 | UTM (default) | A-01 | n/a | 2026-03-16 06:58 | Keep |   |   |
| 2 | 5 | USERS-ACCT | Enabled | vl10-users | vl15-servers | NET-USERS | DFM-ACCT01 | HTTPS | UTM (default) | A-02 | n/a | 2026-03-16 06:51 | Keep |   |   |
| 3 | 6 | USERS-MEAS-WEB | Enabled | vl10-users | vl30-meas | NET-USERS | MEAS-APP01, MEAS-RPT01 | HTTPS | All sessions | A-03 | Y | 2026-03-16 06:58 | Keep |   |   |
| 4 | 43 | OPS-DESK-HIST | Enabled | vl10-users | vl40-scada | GRP-OPS-DESK | SCADA-HIST01 | HTTPS, RDP | All sessions | EX-03, expired 06/30/2025 (D-01) | Y | 2026-03-16 06:44 | Hold | F-01 | Expired exception, used within 30 days of the export. 61,934 hits. Left running and out of the change script until Amanda Jones decides. |
| 5 | 7 | USERS-DMZ-WEB | Enabled | vl10-users | vl60-dmz | NET-USERS | DMZ-WEB01 | HTTPS | All sessions | A-04 | Y | 2026-03-13 16:20 | Keep |   |   |
| 6 | 8 | USERS-NVR | Enabled | vl10-users | vl254-transit | NET-USERS | FAC-NVR01 | HTTPS | UTM (default) | A-05 | n/a | 2026-03-16 06:30 | Keep |   |   |
| 7 | 1 | USERS-INET | Enabled | vl10-users | virtual-wan-link | NET-USERS | all | HTTP, HTTPS, TEAMS-MEDIA | All sessions | A-06 | n/a | 2026-03-16 06:59 | Keep |   |   |
| 8 | 9 | SRV-INET | Enabled | vl15-servers | virtual-wan-link | NET-SERVERS | all | HTTP, HTTPS | All sessions | A-07 | n/a | 2026-03-16 06:59 | Keep |   |   |
| 9 | 10 | DC-DNS-NTP | Enabled | vl15-servers | virtual-wan-link | GRP-DC | all | DNS, NTP | UTM (default) | A-08 | n/a | 2026-03-16 06:59 | Keep |   |   |
| 10 | 37 | ACCT-BANK-SFTP | Enabled | vl15-servers | virtual-wan-link | DFM-ACCT01 | BANK-SFTP | SSH | All sessions | EX-01, current | n/a | 2026-03-13 15:02 | Keep |   | EX-01 expires 12/31/2026, before the next annual verification. |
| 11 | 11 | VOICE-SIP | Enabled | vl20-voice | virtual-wan-link | NET-VOICE | SIP-PROVIDER | SIP-TLS, RTP-PROVIDER | UTM (default) | A-09 | n/a | 2026-03-16 06:57 | Keep |   |   |
| 12 | 12 | HIST-TO-SQL | Enabled | vl40-scada | vl30-meas | SCADA-HIST01 | MEAS-SQL01 | MSSQL | UTM (default) | A-10 | N | 2026-03-16 06:59 | Correct | F-08 | Right hosts and service. Set to log all sessions. |
| 13 | 13 | POLL-FIELD | Enabled | vl40-scada | FIELD-APN | GRP-POLLERS | NET-FIELD-APN | ROC-4000, MODBUS-502 | All sessions | A-11 | Y | 2026-03-16 06:59 | Keep |   |   |
| 14 | 14 | ENG-FIELD | Enabled | vl40-scada | FIELD-APN | SCADA-ENG01 | NET-FIELD-APN | ROC-4000, MODBUS-502, HTTPS | All sessions | A-12 | Y | 2026-03-13 14:41 | Keep |   |   |
| 15 | 15 | FIELD-CRYOUT | Enabled | FIELD-APN | vl40-scada | NET-FIELD-APN | GRP-POLLERS | CRYOUT-4001 | Disabled | A-13 | N | 2026-03-16 06:59 | Correct | F-08 | Right hosts and service. Logging was turned off 06/2025. Set to log all sessions. |
| 16 | 16 | MEMBER-AD | Enabled | vl30-meas, vl40-scada | vl15-servers | NET-MEAS, NET-SCADA | GRP-DC | SVC-AD | All sessions | A-14, A-15 | Y | 2026-03-16 06:59 | Keep |   |   |
| 17 | 17 | LAB-AD-FILE | Enabled | vl254-transit | vl15-servers | NET-LAB | GRP-DC, DFM-FS01 | SVC-AD | UTM (default) | A-16 | n/a | 2026-03-16 06:58 | Keep |   |   |
| 18 | 18 | LAB-MEAS-RESULTS | Enabled | vl254-transit | vl30-meas | all | MEAS-APP01 | TCP-8443 | All sessions | A-17 | Y | 2026-03-16 06:15 | Correct | F-03 | Wider than A-17. Source is all, so LAB and FACILITIES both match (D-21, D-22). Limit to LAB-LIMS01. |
| 19 | 44 | TEMP-GC-VENDOR | Enabled | vl254-transit | virtual-wan-link | GRP-GC-INSTR | all | ALL | All sessions | EX-02, expired 11/30/2025 (D-19) | n/a | 2025-11-20 15:37 | Disable | F-05 | Expired exception. No traffic for 116 days before the export. |
| 20 | 19 | RPT-SFTP | Enabled | vl30-meas | vl60-dmz | MEAS-RPT01 | DMZ-SFTP01 | SSH | All sessions | A-19 | Y | 2026-03-16 05:00 | Keep |   |   |
| 21 | 20 | WEB-API | Enabled | vl60-dmz | vl30-meas | DMZ-WEB01 | MEAS-RPT01 | ALL | All sessions | A-20 | Y | 2026-03-16 06:59 | Correct | F-02 | Wider than A-20. Service is ALL (D-17). Limit to TCP-8443. |
| 22 | 21 | DMZ-UPDATES | Enabled | vl60-dmz | virtual-wan-link | NET-DMZ | all | HTTPS, DNS | All sessions | A-21 | Y | 2026-03-16 06:54 | Keep |   |   |
| 23 | 22 | INET-WEB | Enabled | virtual-wan-link | vl60-dmz | all | VIP-WEB | HTTPS | All sessions | A-22 | Y | 2026-03-16 06:59 | Keep |   |   |
| 24 | 23 | INET-SFTP | Enabled | virtual-wan-link | vl60-dmz | GRP-CUSTOMER-SFTP | VIP-SFTP | SSH | All sessions | A-23 | Y | 2026-03-16 06:31 | Keep |   |   |
| 25 | 41 | GUEST-INTERNAL-DENY | Enabled (deny) | vl70-guest | any | all | GRP-INTERNAL | ALL | All sessions | D-06 | Y | 2026-03-13 11:08 | Keep |   | Deny policy. Backs up D-06 ahead of GUEST-INET. |
| 26 | 24 | GUEST-INET | Enabled | vl70-guest | virtual-wan-link | NET-GUEST | all | HTTP, HTTPS, DNS | UTM (default) | A-24 | n/a | 2026-03-13 17:12 | Keep |   |   |
| 27 | 25 | JUMP-ADMIN | Enabled | vl99-mgmt | vl15-servers, vl30-meas, vl40-scada, vl60-dmz, vl254-transit | MGMT-JUMP01 | NET-SERVERS, NET-MEAS, NET-SCADA, NET-DMZ, NET-LAB, NET-FACILITIES | SSH, HTTPS, RDP | All sessions | A-25, A-26 | Y | 2026-03-13 16:55 | Keep |   |   |
| 28 | 26 | SYSLOG-IN | Enabled | vl15-servers, vl30-meas, vl40-scada, vl60-dmz | vl99-mgmt | GRP-SYSLOG-SRC | MGMT-LOG01 | SYSLOG | All sessions | A-27, A-28 | Y | 2026-03-16 06:59 | Correct | F-06 | Narrower than A-28. Add source interface vl254-transit. |
| 29 | 27 | BACKUP | Enabled | vl15-servers | vl30-meas, vl40-scada, vl254-transit | DFM-BKP01 | GRP-BACKUP-TARGETS | SVC-VEEAM | All sessions | A-29, A-30, A-31 | Y | 2026-03-16 02:48 | Correct | F-07 | Narrower than A-29. Add MEAS-RPT01 to GRP-BACKUP-TARGETS. |
| 30 | 28 | NVR-CLOUD | Enabled | vl254-transit | virtual-wan-link | FAC-NVR01 | FQDN-VIDEO-CLOUD | HTTPS | UTM (default) | A-32 | n/a | 2026-03-16 06:59 | Keep |   | Destination is the cloud video name, not all internet. |
| 31 | 29 | FAC-NTP | Enabled | vl254-transit | vl15-servers | NET-FACILITIES | GRP-DC | NTP | UTM (default) | A-33 | n/a | 2026-03-16 06:59 | Keep |   |   |
| 32 | 31 | MGMT-AD | Enabled | vl99-mgmt | vl15-servers | NET-MGMT | GRP-DC | SVC-AD | UTM (default) | A-34 | n/a | 2026-03-16 06:59 | Keep |   |   |
| 33 | 30 | MGMT-INET | Enabled | vl99-mgmt | virtual-wan-link | NET-MGMT | all | HTTP, HTTPS | All sessions | A-35 | n/a | 2026-03-16 06:40 | Keep |   |   |
| 34 | 32 | VPN-STAFF-FILE | Enabled | RA-VPN | vl15-servers | NET-RA-VPN (group VPN-Staff) | GRP-DC, DFM-FS01 | SVC-AD | UTM (default) | A-36 | n/a | 2026-03-16 06:57 | Keep |   |   |
| 35 | 33 | VPN-STAFF-WEB | Enabled | RA-VPN | vl15-servers, vl30-meas | NET-RA-VPN (group VPN-Staff) | DFM-ACCT01, MEAS-APP01, MEAS-RPT01 | HTTPS | UTM (default) | A-37 | N | 2026-03-16 06:49 | Correct | F-08 | Right hosts and service. Set to log all sessions. |
| 36 | 34 | VPN-TECHS-ENG | Enabled | RA-VPN | vl40-scada | NET-RA-VPN (group VPN-Techs) | SCADA-ENG01 | RDP | All sessions | A-38 | Y | 2026-03-15 21:16 | Keep |   |   |
| 37 | 35 | VPN-ADMINS-JUMP | Enabled | RA-VPN | vl99-mgmt | NET-RA-VPN (group VPN-Admins) | MGMT-JUMP01 | SSH, RDP | All sessions | A-39 | n/a | 2026-03-15 19:22 | Keep |   |   |
| 38 | 40 | SCADA-INET-DENY | Enabled (deny) | vl40-scada | virtual-wan-link | all | all | ALL | All sessions | D-11 | Y | 2026-03-16 06:20 | Keep |   | Deny policy. 93,127 hits. See D-11. |
| 39 | 2 | SSLVPN-OLD | Disabled | ssl.root | vl15-servers | SSLVPN-POOL-OLD (group VPN-Staff) | GRP-DC, DFM-FS01 | ALL | UTM (default) | None current (was SSL VPN; A-36 now uses policy 32) | n/a | Never | Delete | F-09 | Disabled at the 03/22/2025 verification. No hits since. |
| 40 | 36 | FTPS-LEGACY | Disabled | virtual-wan-link | vl60-dmz | all | VIP-FTPS-OLD | FTPS-990 | UTM (default) | None current (D-27) | n/a | Never | Delete | F-09 | Disabled at the 03/22/2025 verification. No hits since. |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| No. | Severity | Flow / policy refs | What was found | Cause | Fix | In change script (Y / N) | Owner | Target date | Status |
| F-01 | High | D-01<br>Policy 43<br>EX-03 | The three ops desk PCs (10.20.10.31-33) can reach SCADA-HIST01 on tcp 443 and 3389. Their exception, EX-03, expired 06/30/2025. The path is in use: 61,934 hits since 03/29/2025, the last on 03/16/2026 at 6:44 AM. | EX-03 was neither ended nor extended when it expired. It was granted until the same historian screens were built on MEAS-RPT01. | Decision for Amanda Jones by 03/27/2026: end EX-03 or extend it to a new date.<br>Recommended: ask Ebony Sullivan if the screens are live on MEAS-RPT01, which USERS can already reach (A-03). If they are, end EX-03. If not, extend to a fixed date.<br>If ended: Hassan Kowalski disables policy 43 by … | N | Amanda Jones (decision)<br>Hassan Kowalski (policy 43, if ended) | 03/27/2026 decision<br>03/31/2026 policy 43 disabled, if ended | Open, decision needed |
| F-02 | High | D-17<br>Policy 20 | DMZ-WEB01 can reach MEAS-RPT01 on every service. Only tcp 8443 is approved (A-20). | The policy was opened up during the portal cutover in January 2026 and not narrowed afterward. | Limit policy 20 to tcp 8443. Check its log for other ports in use before the window. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-03 | High | D-21, D-22<br>Policy 18 | Any host in LAB or FACILITIES can reach MEAS-APP01 on tcp 8443. Only LAB-LIMS01 is approved (A-17). | When the lab moved to the core switch, policy 18 was re-pointed to vl254-transit with source all. LAB and FACILITIES share that interface. | Limit the policy 18 source to LAB-LIMS01. Check its log for other sources in use before the window. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-04 | Medium | D-23<br>Vlan80, FAC-IN | Any host in FACILITIES can reach any host in LAB on any service. | The ACL FAC-IN is on the core switch but is not applied to interface Vlan80. The last configuration change was 01/17/2026, the day the switch was replaced. | Apply FAC-IN inbound on Vlan80. Its lines were checked against the approved FACILITIES flows and need no edits. No log records this traffic, so ask James Fowler (Lab) before the window whether any FACILITIES device connects to lab equipment. Check the switch log for denied hosts afterward. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-05 | Medium | D-19<br>Policy 44<br>EX-02 | The three gas chromatographs can reach any internet address on any service. Their exception, EX-02, expired 11/30/2025. The policy was last used 11/20/2025. | The vendor access policy has no end date on the firewall and was not turned off when EX-02 expired. | Disable policy 44. EX-02 stays in the register until the policy is deleted. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-06 | Medium | A-28<br>Policy 26 | LAB and FACILITIES logs are blocked from reaching MGMT-LOG01. | Both zones now reach the firewall on vl254-transit. Policy 26 lists their addresses but not that interface. | Add vl254-transit to the policy 26 source interfaces. Confirm logs arrive from both zones. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-07 | Medium | A-29<br>Policy 27 | DFM-BKP01 cannot reach MEAS-RPT01, so its nightly backup is blocked. MEAS-APP01 and MEAS-SQL01 are allowed. | MEAS-RPT01 went into service in January 2026 but was not added to GRP-BACKUP-TARGETS. | Add MEAS-RPT01 to GRP-BACKUP-TARGETS. Confirm it is in a backup job and that a first backup completes. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-08 | Low | C-05<br>Policies 12, 15, 33 | Three enabled policies do not log all sessions: 12 (SCADA to MEAS), 15 (FIELD to SCADA) and 33 (VPN-Staff to SERVERS and MEAS). | Policy 15: logging was turned off 06/2025 because it was filling the log disk. Policies 12 and 33: never set, so the default applies. | Set all three to log all sessions. By hit count this adds about 5% to the sessions logged. Check MGMT-LOG01 disk space before the window and in the week after. If the logs will not fit, hold the policy 15 part and tell Amanda Jones. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |
| F-09 | Low | Policies 2, 36 | Two policies disabled at the 03/22/2025 verification are still on the firewall. Neither passes traffic. | Kept disabled after the last verification. The standard calls for deletion this year. | Delete policies 2 and 36. | Y | Hassan Kowalski | 2026-03-28 | Open, fix scheduled |

## DFM-NS-02\_Change\_Script\_2026-03-28.txt

[Open the file](output/DFM-NS-02_Change_Script_2026-03-28.txt) · text, 25 KB

```
==============================================================================
DFM-NS-02  2026 SEGMENTATION VERIFICATION - CHANGE SCRIPT
Deep Fork Measurement Services, LLC
==============================================================================
Devices    DFM-FW01    FortiGate 100F, FortiOS 7.4.8
           DFM-CORE01  Catalyst 9300, IOS XE 17.12
Window     Saturday, March 28, 2026, 6:00 to 9:00 AM
Run by     Hassan Kowalski
Findings   F-02 to F-09 in DFM-NS-02-F1, Segmentation Verification 2026
Written    Against the exports of Monday, March 16, 2026

HOW TO USE THIS FILE
  Paste only the lines between a BEGIN line and its END line.
  Each block stands alone and starts from the top-level prompt.
  The firewall saves each change as soon as its block ends.
  The switch is not saved until section 8.
  Decide on rollback by 8:30 AM so it is finished inside the window.

NOT IN THIS SCRIPT
  F-01, policy 43 OPS-DESK-HIST. It is on Hold and stays running until
  Amanda Jones decides, by Friday, March 27, to end or extend EX-03. Do not
  touch it in this window. If she ends EX-03, you disable policy 43 as a
  separate change by Tuesday, March 31.

WHAT CHANGES
  F-02  FW01    Policy 20      service ALL becomes TCP-8443
  F-03  FW01    Policy 18      source all becomes LAB-LIMS01
  F-04  CORE01  Vlan80         ACL FAC-IN applied inbound
  F-05  FW01    Policy 44      disabled
  F-06  FW01    Policy 26      source interface vl254-transit added
  F-07  FW01    Backup group   MEAS-RPT01 added (used by policy 27)
  F-08  FW01    Policies 12, 15, 33   log all sessions
  F-09  FW01    Policies 2, 36        deleted (both already disabled)


==============================================================================
SECTION 1.  BEFORE THE WINDOW, BY FRIDAY, MARCH 27
==============================================================================
F-02, F-03 and F-04 close paths that may be in use. The exports do not show
whether anything relies on them. Policies 18 and 20 already log every session,
so MGMT-LOG01 will show it for F-02 and F-03. For F-04 there is no log to
search: the core switch routes FACILITIES to LAB itself, with no ACL, so that
traffic never reaches the firewall. You have to ask.

  1. F-02.  Search for policyid=20 with any dstport other than 8443.
            Go back to January 1, 2026 if the logs reach that far.
  2. F-03.  Search for policyid=18 with any srcip other than 10.20.50.10.
            Go back as far as the logs reach, at least to January 17, 2026,
            when the core switch was replaced.
  3. F-04.  Ask James Fowler (Lab) whether any camera, door, UPS or room
            sensor device sends data or connects to lab equipment.
            LAB-LIMS01 reading FAC-ENV01 is approved (A-18) and keeps working.
            Anything started from the FACILITIES side will stop.
  4. F-08.  Check that MGMT-LOG01 has room. Logging on policy 15 was turned
            off in June 2025 because it was filling the log disk.
            a. Look up the average size of one firewall session log and the
               number of days logs are kept.
            b. Space needed = 21,500 sessions a day x that size x days kept.
               Policy 15 is about 17,400 of the 21,500.
            c. It passes if free space is at least twice that. The margin is
               for the LAB and FACILITIES device logs F-06 adds, whose volume
               is not known.
            d. If it does not pass, add space before Saturday, or shorten
               retention if Amanda Jones agrees. If neither can be done, skip
               block F-08 PART 2 on Saturday and tell her. F-08 stays open.
  5. No finding, for information.  Search for policyid=40 and list the srcip,
            dstip and dstport values. Something in SCADA tries to reach the
            internet about 265 times a day and is blocked. Send Amanda Jones
            the host names and what they are trying to reach.
  6. For section 7, line up a laptop, a phone hotspot, one user who is only in
            VPN-Staff and one who is only in VPN-Techs.

If 1, 2 or 3 finds anything, tell Amanda Jones before Saturday. The standard
approves only tcp 8443 on policy 20, only LAB-LIMS01 on policy 18 and nothing
from FACILITIES to LAB, so whatever else is using those paths will stop on
Saturday.


==============================================================================
SECTION 2.  CONFIGURATION BACKUP
==============================================================================

--- 2A. DFM-FW01 -------------------------------------------------------------

First, in the web interface: admin menu, Configuration, Backup. Turn Password
mask OFF and save the file to a restricted folder on MGMT-JUMP01. A masked
file, like the March 16 export, has no passwords or VPN keys in it and cannot
be used for a full restore.

Then save a revision on the firewall and note its ID:

----- BEGIN 2A DFM-FW01
execute backup config flash before-2026-03-28
execute revision list config
----- END 2A

Revision ID: ____________

--- 2B. DFM-CORE01 -----------------------------------------------------------

----- BEGIN 2B DFM-CORE01
terminal length 0
show running-config | redirect flash:before-2026-03-28.cfg
dir flash: | include before-2026-03-28
----- END 2B

Expected: one line showing the file, about 9,000 bytes.
Do not go on until both backups exist.


==============================================================================
SECTION 3.  CONFIRM THE STARTING POINT
==============================================================================
These show whether the items to be changed are still as they were on March 16.
If one differs, skip that finding and ask Minh Taylor.

--- 3A. DFM-FW01 -------------------------------------------------------------

----- BEGIN 3A DFM-FW01
show firewall policy 20 | grep service
show firewall policy 18 | grep srcaddr
show firewall policy 44 | grep status
show firewall policy 26 | grep srcintf
show firewall addrgrp GRP-BACKUP-TARGETS | grep member
show firewall policy 12 | grep logtraffic
show firewall policy 15 | grep logtraffic
show firewall policy 33 | grep logtraffic
show firewall policy 2 | grep status
show firewall policy 36 | grep status
----- END 3A

Expected, in order:
  20  set service "ALL"
  18  set srcaddr "all"
  44  no output
  26  set srcintf "vl15-servers" "vl30-meas" "vl40-scada" "vl60-dmz"
  grp set member "MEAS-APP01" "MEAS-SQL01" "SCADA-POLL01" "SCADA-POLL02"
      "SCADA-HIST01" "LAB-LIMS01"
  12  no output
  15  set logtraffic disable
  33  no output
  2   set status disable
  36  set status disable

Also check the Last Used column for policy 44 in the web interface. It should
still be November 20, 2025. If it is later, skip F-05 and tell Amanda Jones.

--- 3B. DFM-CORE01 -----------------------------------------------------------

----- BEGIN 3B DFM-CORE01
show running-config interface Vlan80
show ip access-lists FAC-IN
----- END 3B

Expected: Vlan80 has no ip access-group line, and FAC-IN reads
  10 permit tcp any any established
  20 deny   ip 10.20.80.0 0.0.0.255 10.20.50.0 0.0.0.255 log
  30 permit ip 10.20.80.0 0.0.0.255 any

--- 3C. Probes before any change ---------------------------------------------

Run the 7A probes once now and fill in the Before row. A blocked probe proves
something only if the same probe got through before the change. Run the 7B
probes marked * now too. Those should all work already; if one does not, sort
that out before changing anything.


==============================================================================
SECTION 4.  CHANGES ON DFM-FW01
==============================================================================

--- F-02  Policy 20 WEB-API: limit to tcp 8443 -------------------------------

----- BEGIN F-02 DFM-FW01
config firewall policy
    edit 20
        set service "TCP-8443"
    next
end
----- END F-02

--- F-03  Policy 18 LAB-MEAS-RESULTS: limit the source to LAB-LIMS01 ---------

----- BEGIN F-03 DFM-FW01
config firewall policy
    edit 18
        set srcaddr "LAB-LIMS01"
    next
end
----- END F-03

--- F-05  Policy 44 TEMP-GC-VENDOR: disable ----------------------------------

----- BEGIN F-05 DFM-FW01
config firewall policy
    edit 44
        set status disable
    next
end
----- END F-05

--- F-06  Policy 26 SYSLOG-IN: accept LAB and FACILITIES logs ----------------

----- BEGIN F-06 DFM-FW01
config firewall policy
    edit 26
        set srcintf "vl15-servers" "vl30-meas" "vl40-scada" "vl60-dmz" "vl254-transit"
    next
end
----- END F-06

--- F-07  Backup group: add MEAS-RPT01 ---------------------------------------

----- BEGIN F-07 DFM-FW01
config firewall addrgrp
    edit "GRP-BACKUP-TARGETS"
        set member "MEAS-APP01" "MEAS-SQL01" "SCADA-POLL01" "SCADA-POLL02" "SCADA-HIST01" "LAB-LIMS01" "MEAS-RPT01"
    next
end
----- END F-07

--- F-08  Policies 12, 15 and 33: log all sessions ---------------------------

----- BEGIN F-08 PART 1 DFM-FW01
config firewall policy
    edit 12
        set logtraffic all
    next
    edit 33
        set logtraffic all
    next
end
----- END F-08 PART 1

Part 2 only if the disk check in section 1, item 4 passed.

----- BEGIN F-08 PART 2 DFM-FW01
config firewall policy
    edit 15
        set logtraffic all
    next
end
----- END F-08 PART 2

--- F-09  Delete policies 2 SSLVPN-OLD and 36 FTPS-LEGACY --------------------

----- BEGIN F-09 DFM-FW01
config firewall policy
    delete 2
    delete 36
end
----- END F-09


==============================================================================
SECTION 5.  CHANGE ON DFM-CORE01
==============================================================================

--- F-04  Vlan80: apply FAC-IN inbound ---------------------------------------

FAC-IN is already on the switch. This only attaches it. Switch management is on
Gi0/0 in its own VRF and is not affected.

----- BEGIN F-04 DFM-CORE01
configure terminal
interface Vlan80
 ip access-group FAC-IN in
end
----- END F-04

Do not save yet. See section 8.


==============================================================================
SECTION 6.  COMMANDS TO CHECK EACH CHANGE
==============================================================================

--- 6A. DFM-FW01, settings ---------------------------------------------------

----- BEGIN 6A DFM-FW01
show firewall policy 20 | grep service
show firewall policy 18 | grep srcaddr
show firewall policy 44 | grep status
show firewall policy 26 | grep srcintf
show firewall addrgrp GRP-BACKUP-TARGETS | grep member
show firewall policy 12 | grep logtraffic
show firewall policy 15 | grep logtraffic
show firewall policy 33 | grep logtraffic
show firewall policy | grep SSLVPN-OLD
show firewall policy | grep FTPS-LEGACY
----- END 6A

Expected, in order:
  F-02  set service "TCP-8443"
  F-03  set srcaddr "LAB-LIMS01"
  F-05  set status disable
  F-06  set srcintf with five interfaces, ending in "vl254-transit"
  F-07  set member with seven hosts, including "MEAS-RPT01"
  F-08  set logtraffic all, three times
        (the second reads disable if F-08 PART 2 was skipped)
  F-09  no output, twice

--- 6B. DFM-FW01, which policy decides ---------------------------------------

Policy ID 0 is the implicit deny. If the command is refused, use Policy Match
in the web interface with the same values.

----- BEGIN 6B DFM-FW01
diagnose firewall iprope lookup 10.20.60.20 50000 10.20.30.30 8443 tcp vl60-dmz
diagnose firewall iprope lookup 10.20.60.20 50000 10.20.30.30 3389 tcp vl60-dmz
diagnose firewall iprope lookup 10.20.50.10 50000 10.20.30.10 8443 tcp vl254-transit
diagnose firewall iprope lookup 10.20.50.21 50000 10.20.30.10 8443 tcp vl254-transit
diagnose firewall iprope lookup 10.20.80.10 50000 10.20.30.10 8443 tcp vl254-transit
diagnose firewall iprope lookup 10.20.50.21 50000 9.9.9.9 443 tcp vl254-transit
diagnose firewall iprope lookup 10.20.50.10 50000 10.20.99.15 514 udp vl254-transit
diagnose firewall iprope lookup 10.20.80.10 50000 10.20.99.15 514 udp vl254-transit
diagnose firewall iprope lookup 10.20.15.40 50000 10.20.30.30 445 tcp vl15-servers
diagnose firewall iprope lookup 10.20.10.31 50000 10.20.40.20 443 tcp vl10-users
----- END 6B

Expected policy ID, in order:
        Path                                     March 16   After
  F-02  DMZ-WEB01 to MEAS-RPT01 8443                   20      20
  F-02  DMZ-WEB01 to MEAS-RPT01 3389                   20       0
  F-03  LAB-LIMS01 to MEAS-APP01 8443                  18      18
  F-03  LAB-GC01 to MEAS-APP01 8443                    18       0
  F-03  FAC-NVR01 to MEAS-APP01 8443                   18       0
  F-05  LAB-GC01 to INTERNET 443                       44       0
  F-06  LAB-LIMS01 to MGMT-LOG01 udp 514                0      26
  F-06  FAC-NVR01 to MGMT-LOG01 udp 514                 0      26
  F-07  DFM-BKP01 to MEAS-RPT01 445                     0      27
  F-01  Ops desk to SCADA-HIST01 443, on Hold          43      43

--- 6C. DFM-CORE01 -----------------------------------------------------------

----- BEGIN 6C DFM-CORE01
show ip interface Vlan80 | include access list
show running-config interface Vlan80
----- END 6C

Expected: inbound access list is FAC-IN, outbound is not set.
Do not judge by the ACL match counters. The switch forwards in hardware and
they may stay at zero.


==============================================================================
SECTION 7.  CONNECTION PROBES
==============================================================================
From Windows, for example:
  Test-NetConnection 10.20.30.30 -Port 8443

--- 7A. The changed paths ----------------------------------------------------

Use new connections. FAC-IN permits established TCP, so a FACILITIES to LAB
session opened before the change will carry on until it closes.

Probes 5 and 7 need a laptop on a FACILITIES port with a static 10.20.80.x
address, because VLAN 80 has no DHCP. In probes 2, 4, 5 and 7, aim at a port
that is listening on the target, or a failure proves nothing.

                                                        Should be   Should be
  No  Find.  From          To                           before      after
  --  -----  ------------  ---------------------------  ----------  ----------
   1  F-02   DMZ-WEB01     MEAS-RPT01 tcp 8443          open        open
   2  F-02   DMZ-WEB01     MEAS-RPT01 tcp 3389 or 443   open        blocked
   3  F-03   LAB-LIMS01    MEAS-APP01 tcp 8443          open        open
   4  F-03   Any other     MEAS-APP01 tcp 8443          open        blocked
             LAB host
   5  F-03   FACILITIES    MEAS-APP01 tcp 8443          open        blocked
             laptop
   6  F-04   LAB-LIMS01    FAC-ENV01 tcp 443            open        open
   7  F-04   FACILITIES    LAB-LIMS01, any open port    open        blocked
             laptop
   8  F-04   A USERS PC    FAC-NVR01 tcp 443            open        open
   9  F-07   DFM-BKP01     MEAS-RPT01 tcp 445           blocked     open

  Results
   No   1     2     3     4     5     6     7     8     9
  Before ___   ___   ___   ___   ___   ___   ___   ___   ___
  After  ___   ___   ___   ___   ___   ___   ___   ___   ___

--- 7B. Every zone -----------------------------------------------------------

One open and one blocked path for each zone 7A does not fully cover, and the
approved flows that run through the edited items. Each should read the same
before and after. Those marked * run through something this script changes.
If you keep your own probe list with the same coverage, use that instead.

Where blocked is expected, find the deny in the firewall's forward traffic log
(policy 0, 40 or 41). A timeout alone proves nothing.

  No   Row    From            To                          Should be  Result
  ---  -----  --------------  --------------------------  ---------  ------
  10   D-01   USERS PC, not   SCADA-HIST01 tcp 443        blocked    ______
              an ops desk PC
  11*  A-30   DFM-BKP01       SCADA-HIST01 tcp 445        open       ______
  12*  A-31   DFM-BKP01       LAB-LIMS01 tcp 445          open       ______
  13   D-08   DFM-FS01        SCADA-HIST01 tcp 443        blocked    ______
  14   A-09   A desk phone    Call to an outside number   connects   ______
  15   D-07   Laptop, VOICE   MEAS-APP01 tcp 443          blocked    ______
  16   A-24   Guest wireless  Any public website          open       ______
  17   D-06   Guest wireless  MEAS-APP01 tcp 443          blocked    ______
  18   A-14   MEAS-APP01      DFM-DC01 tcp 389            open       ______
  19   D-09   MEAS-APP01      SCADA-HIST01 tcp 443        blocked    ______
  20*  A-10   SCADA-HIST01    MEAS-SQL01 tcp 1433         open       ______
  21   D-11   SCADA-HIST01    9.9.9.9 tcp 443             blocked    ______
  22*  A-33   FACILITIES      DFM-DC01 NTP, see below     open       ______
              laptop
  23*  A-26   MGMT-JUMP01     FAC-NVR01 tcp 443           open       ______
  24   A-26   MGMT-JUMP01     LAB-LIMS01 tcp 22, 443      open       ______
                              or 3389
  25   Sec 5  MGMT-LOG01      MEAS-APP01 tcp 443          blocked    ______
  26*  A-37   VPN-Staff user  MEAS-RPT01 tcp 443          open       ______
  27   D-28   VPN-Staff user  MGMT-JUMP01 tcp 3389        blocked    ______
  28   A-38   VPN-Techs user  SCADA-ENG01 tcp 3389        open       ______
  29   D-29   VPN-Techs user  MEAS-APP01 tcp 443          blocked    ______
  30   A-39   VPN-Admins      MGMT-JUMP01 tcp 3389        open       ______
              user
  31   A-22   Phone hotspot   198.51.100.19 tcp 443       open       ______
  32   D-27   Phone hotspot   198.51.100.20 tcp 22        blocked    ______
  33*  A-13   FIELD           SCADA-POLL01 tcp 4001       policy 15  ______
  34   D-14   FIELD           SCADA-POLL01 tcp 443        policy 0   ______
  35   D-13   FIELD           MEAS-APP01 tcp 443          policy 0   ______

Probe 22, from the laptop used in probes 5 and 7:
  w32tm /stripchart /computer:10.20.15.11 /samples:3 /dataonly

Probes 33 to 35 are lookups, because a flow computer cannot run a probe.
10.120.0.10 stands for any field address. Also check that the Last Used time
of policy 15 is current, which shows real field traffic still getting in.

----- BEGIN 7B DFM-FW01
diagnose firewall iprope lookup 10.120.0.10 50000 10.20.40.11 4001 tcp FIELD-APN
diagnose firewall iprope lookup 10.120.0.10 50000 10.20.40.11 443 tcp FIELD-APN
diagnose firewall iprope lookup 10.120.0.10 50000 10.20.30.10 443 tcp FIELD-APN
----- END 7B

If an open path marked * reads blocked, roll back the change it runs through.
For any other wrong result, this script is not the likely cause. Note it and
tell Amanda Jones the same day. A blocked path that reads open needs its own
finding.

--- 7C. What FAC-IN is blocking (F-04) ---------------------------------------

Run this after probe 7 and again just before section 8.

----- BEGIN 7C DFM-CORE01
show logging | include FAC-IN
----- END 7C

Expected: denied lines from the probe 7 laptop and no other address.
If the laptop is missing, denies are not being logged there. Search MGMT-LOG01
for FAC-IN instead, and do not read an empty result as clear.
Any other 10.20.80.x address was using the path. Note the source, destination
and port and tell Amanda Jones. If the lab cannot work without it, roll back
F-04. Otherwise leave FAC-IN on.

--- 7D. Confirm these by looking ---------------------------------------------

  [ ] F-02  The customer portal loads and shows data from outside the office.
  [ ] F-03  A LIMS result upload completes.
  [ ] F-04  FAC-NVR01 still archives to the cloud, and cameras are recording.
  [ ] F-04  MGMT-LOG01 searched for FAC-IN denies again Monday, March 30, for
            devices that only connect now and then.
  [ ] F-05  Nothing to probe. The 6B lookup for LAB-GC01 is the check.
  [ ] F-06  MGMT-LOG01 is receiving logs from 10.20.50.x and 10.20.80.x.
            A device that sends none needs its syslog target set.
            Logs from SERVERS, MEAS, SCADA and DMZ still arrive (A-27).
  [ ] F-07  MEAS-RPT01 is in a backup job on DFM-BKP01 and a first backup
            completes. The firewall change alone does not back it up.
            The other six hosts in the group still back up that night.
  [ ] F-08  MGMT-LOG01 shows new sessions for policyid 12, 15 and 33
            (not 15 if PART 2 was skipped).
  [ ] F-08  MGMT-LOG01 disk space checked again Monday, March 30 and
            Friday, April 3. If it is filling too fast, set policy 15 back
            with ROLLBACK F-08 PART 2 and tell Amanda Jones.


==============================================================================
SECTION 8.  SAVE THE SWITCH
==============================================================================
Only after 7A, 7B and 7C are good. The firewall has already saved.

----- BEGIN 8 DFM-CORE01
write memory
----- END 8


==============================================================================
SECTION 9.  ROLLBACK
==============================================================================
Use only the block for the change that caused trouble. The order does not
matter. Rolling back F-02, F-03, F-04 or F-05 reopens a prohibited path, so
tell Amanda Jones the same day. The finding goes back to open.

--- 9A. DFM-FW01 -------------------------------------------------------------

----- BEGIN ROLLBACK F-02 DFM-FW01
config firewall policy
    edit 20
        set service "ALL"
    next
end
----- END ROLLBACK F-02

----- BEGIN ROLLBACK F-03 DFM-FW01
config firewall policy
    edit 18
        set srcaddr "all"
    next
end
----- END ROLLBACK F-03

----- BEGIN ROLLBACK F-05 DFM-FW01
config firewall policy
    edit 44
        set status enable
    next
end
----- END ROLLBACK F-05

----- BEGIN ROLLBACK F-06 DFM-FW01
config firewall policy
    edit 26
        set srcintf "vl15-servers" "vl30-meas" "vl40-scada" "vl60-dmz"
    next
end
----- END ROLLBACK F-06

----- BEGIN ROLLBACK F-07 DFM-FW01
config firewall addrgrp
    edit "GRP-BACKUP-TARGETS"
        set member "MEAS-APP01" "MEAS-SQL01" "SCADA-POLL01" "SCADA-POLL02" "SCADA-HIST01" "LAB-LIMS01"
    next
end
----- END ROLLBACK F-07

----- BEGIN ROLLBACK F-08 PART 1 DFM-FW01
config firewall policy
    edit 12
        unset logtraffic
    next
    edit 33
        unset logtraffic
    next
end
----- END ROLLBACK F-08 PART 1

----- BEGIN ROLLBACK F-08 PART 2 DFM-FW01
config firewall policy
    edit 15
        set logtraffic disable
    next
end
----- END ROLLBACK F-08 PART 2

F-09 puts both policies back disabled, in their old place at the bottom of the
list.

----- BEGIN ROLLBACK F-09 DFM-FW01
config firewall policy
    edit 2
        set status disable
        set name "SSLVPN-OLD"
        set uuid b0f3762b-3ed4-1a0e-8828-a1e80b8a614a
        set srcintf "ssl.root"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "SSLVPN-POOL-OLD"
        set dstaddr "GRP-DC" "DFM-FS01"
        set schedule "always"
        set service "ALL"
        set groups "VPN-Staff"
        set comments "Disabled 03/22/2025 annual verification"
    next
    edit 36
        set status disable
        set name "FTPS-LEGACY"
        set uuid 9e4202fe-baa5-165f-b8a1-c272a0c3ccf1
        set srcintf "virtual-wan-link"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-FTPS-OLD"
        set schedule "always"
        set service "FTPS-990"
        set comments "Disabled 03/22/2025 annual verification"
    next
end
----- END ROLLBACK F-09

--- 9B. DFM-CORE01 -----------------------------------------------------------

----- BEGIN ROLLBACK F-04 DFM-CORE01
configure terminal
interface Vlan80
 no ip access-group FAC-IN in
end
----- END ROLLBACK F-04

If section 8 was already done, run write memory again after this.

--- 9C. DFM-FW01 full restore, last resort -----------------------------------

Use this only if the blocks above do not bring the firewall back. It REBOOTS
the firewall, which drops every zone, the VPN and field polling. Replace ID
with the revision number noted in 2A. The command asks for confirmation.

  execute restore config flash ID

After a full restore, F-02, F-03 and F-05 to F-09 are all undone.

--- After any rollback -------------------------------------------------------

Run 6A, 6B and 6C again. A finding that was rolled back should read as it did
in section 3 and in the March 16 column of 6B.

==============================================================================
END OF SCRIPT
==============================================================================
```
