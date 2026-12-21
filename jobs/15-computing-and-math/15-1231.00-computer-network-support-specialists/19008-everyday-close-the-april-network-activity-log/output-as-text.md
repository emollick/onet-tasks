# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Network\_Activity\_Log\_2026.xlsx

[Open the file](output/Network_Activity_Log_2026.xlsx) · Excel workbook, 32 KB

**Sheet: Event Log**

| Beekman Row Reporting, Inc. – Network Activity Log 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept under procedure NET-04. Times are New York local time, 24-hour. Durations in h:mm:ss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry No. | Type | Item | Start | End | Drops | Duration | Business hours | Cause | Also affected | Reference | Source (file:line) | Remarks | Status | Follow-up | Entered by |
| NAL-2026-001 | WAN | BR-WAN2 | 2026-01-02 03:14 | 2026-01-02 04:02 | 1 | 0:48:24 | 0:00:00 | U |   |   | firewall:93 | Backup circuit only | Closed |   | TH |
| NAL-2026-002 | CFG | BR-FW01 | 2026-01-05 09:12 | 2026-01-05 09:31 |   |   |   | P |   | CHG-2026-001 | firewall:316 | VPN user group renamed Reporters-Remote (thoward) | Closed |   | TH |
| NAL-2026-003 | VPN | BR-VPN1 | 2026-01-06 14:22 | 2026-01-06 14:29 | 1 | 0:07:31 | 0:07:31 | U |   |   | firewall:404 | Both WAN circuits up; recovered without intervention | Closed |   | TH |
| NAL-2026-004 | CFG | BR-SW01 | 2026-01-07 12:05 | 2026-01-07 12:18 |   |   |   | P |   | CHG-2026-002 | switches:971 | Access ports labeled after desk moves (thoward) | Closed |   | TH |
| NAL-2026-005 | WAN | BR-WAN1 | 2026-01-08 10:47 | 2026-01-08 11:09 | 1 | 0:21:43 | 0:21:43 | C | BR-VPN1 | HF-537714 | firewall:533 | Harborline card fault; traffic carried on BR-WAN2 | Closed |   | TH |
| NAL-2026-006 | LNK | BR-SW01 Te1/1/2 (uplink to BR-SW03) | 2026-01-09 19:41 | 2026-01-09 19:43 | 1 | 0:02:33 | 0:00:00 | P | BR-SW03, BR-AP05, BR-AP06 | CHG-2026-003 | switches:1315 | Fiber patch re-dressed in 10th floor closet | Closed |   | TH |
| NAL-2026-007 | DEV | BR-SW02 | 2026-01-10 06:30 | 2026-01-10 06:35 | 1 | 0:05:43 | 0:00:00 | P | BR-AP03, BR-AP04 | CHG-2026-004 | switches:1392 | Restart to apply stack license | Closed |   | TH |
| NAL-2026-008 | DEV | BR-SW03 | 2026-01-10 06:48 | 2026-01-10 06:55 | 1 | 0:06:32 | 0:00:00 | P | BR-AP05, BR-AP06 | CHG-2026-004 | switches:1382 | Restart to apply stack license | Closed |   | TH |
| NAL-2026-009 | PWR | BR-UPS01 | 2026-01-12 16:08 | 2026-01-12 16:10 | 1 | 0:02:35 | 0:02:35 | E |   |   | infra:3178 | Input voltage low; load carried throughout | Closed |   | TH |
| NAL-2026-010 | CFG | BR-FW01 | 2026-01-13 15:20 | 2026-01-13 15:24 |   |   |   | P |   | CHG-2026-005 | firewall:906 | DHCP reservation for BR-NAS01 replacement NIC (thoward) | Closed |   | TH |
| NAL-2026-011 | VPN | BR-VPN1 | 2026-01-14 03:00 | 2026-01-14 03:39 | 1 | 0:38:31 | 0:00:00 | P |   | PAL-2140 | firewall:942 | Palisade maintenance at Secaucus | Closed |   | TH |
| NAL-2026-012 | SVC | BR-FW01 DHCP (guest\_wifi) | 2026-01-15 09:02 | 2026-01-15 10:11 | 1 | 1:09:34 | 1:09:34 | S | Guest wireless clients |   | firewall:1032 | Guest range full, 100 of 100 leases; cleared as leases expired | Closed |   | TH |
| NAL-2026-013 | DEV | BR-AP02 | 2026-01-16 08:31 | 2026-01-16 08:36 | 1 | 0:04:29 | 0:04:29 | S |   |   | infra:4178 | Watchdog restart | Closed |   | TH |
| NAL-2026-014 | WAN | BR-WAN1 | 2026-01-18 02:06 | 2026-01-18 03:58 | 3 | 1:31:22 | 0:00:00 | P | BR-VPN1 | MNT-86902 | firewall:1217 | Harborline scheduled maintenance, three drops | Closed |   | TH |
| NAL-2026-015 | LOG | BR-LOG01 | 2026-01-20 05:10 | 2026-01-20 06:04 | 1 | 0:54:45 | 0:00:00 | S | All devices: no syslog received in this period | CHG-2026-006 | infra:5232 | rsyslog service hung; restarted on arrival. No monitor alerts in the period | Closed |   | TH |
| NAL-2026-016 | CFG | BR-SW02 | 2026-01-21 12:31 | 2026-01-21 12:33 |   |   |   | P |   | CHG-2026-007 | switches:3063 | Gi1/0/9 to VLAN 30, Suite C (thoward) | Closed |   | TH |
| NAL-2026-017 | LNK | BR-SW01 Gi1/0/3 (BR-NAS01 port 1) | 2026-01-22 13:15 | 2026-01-22 13:19 | 1 | 0:04:33 | 0:04:33 | P |   | CHG-2026-008 | switches:3216 | NAS network card port swapped; NAS stayed reachable on port 2 | Closed |   | TH |
| NAL-2026-018 | VPN | BR-VPN1 | 2026-01-23 17:40 | 2026-01-23 18:02 | 4 | 0:06:27 | 0:06:27 | U |   |   | firewall:1625 | Dropped four times; Palisade reported nothing their side | Closed |   | TH |
| NAL-2026-019 | DEV | BR-NAS01 | 2026-01-24 06:00 | 2026-01-24 06:07 | 1 | 0:07:31 | 0:00:00 | P |   | CHG-2026-009 | infra:6321 | DSM update | Closed |   | TH |
| NAL-2026-020 | CFG | BR-FW01 | 2026-01-27 10:09 | 2026-01-27 10:40 |   |   |   | P |   | CHG-2026-010 | firewall:1892 | Wildcard policy objects tidied (thoward) | Closed |   | TH |
| NAL-2026-021 | WAN | BR-WAN2 | 2026-01-28 21:17 | 2026-01-28 23:05 | 1 | 1:47:22 | 0:00:00 | C |   | CC-77120 | firewall:1987 | Crosstown Cable node work, notice received next day | Closed |   | TH |
| NAL-2026-022 | CFG | BR-SW03 | 2026-01-29 16:02 | 2026-01-29 16:09 |   |   |   | P |   | CHG-2026-011 | switches:4265 | Scanner VLAN added to Gi1/0/12 (thoward) | Closed |   | TH |
| NAL-2026-023 | VPN | BR-VPN1 | 2026-02-02 08:51 | 2026-02-02 08:58 | 1 | 0:06:44 | 0:06:44 | U |   |   | firewall:111 | Both WAN circuits up; recovered without intervention | Closed |   | TH |
| NAL-2026-024 | CFG | BR-FW01 | 2026-02-03 09:44 | 2026-02-03 09:52 |   |   |   | P |   | CHG-2026-012 | firewall:178 | Static route to Palisade backup subnet (thoward) | Closed |   | TH |
| NAL-2026-025 | DEV | BR-AP06 | 2026-02-04 11:20 | 2026-02-04 13:47 | 1 | 2:26:42 | 2:26:42 | H |   | CHG-2026-013 | switches:522 | PoE injector lead failed; unit moved to switch PoE | Closed |   | TH |
| NAL-2026-026 | CFG | BR-SW03 | 2026-02-04 13:36 | 2026-02-04 13:38 |   |   |   | P |   | CHG-2026-013 | switches:546 | PoE enabled on Gi1/0/22 for BR-AP06 (rfox) | Closed |   | RF |
| NAL-2026-027 | WAN | BR-WAN1 | 2026-02-05 15:33 | 2026-02-05 15:41 | 1 | 0:07:33 | 0:07:33 | C | BR-VPN1 | HF-541038 | firewall:343 | Harborline routing fault | Closed |   | RF |
| NAL-2026-028 | DEV | BR-FW01 | 2026-02-07 06:30 | 2026-02-07 06:36 | 1 | 0:06:14 | 0:00:00 | P | BR-WAN1, BR-WAN2, BR-VPN1 | CHG-2026-014 | firewall:449 | FortiOS upgrade to 7.2.11 | Closed |   | TH |
| NAL-2026-029 | CFG | BR-FW01 | 2026-02-09 18:12 | 2026-02-09 18:19 |   |   |   | P |   | CHG-2026-015 | firewall:630 | Management policy order changed (thoward) | Closed |   | TH |
| NAL-2026-030 | SVC | BR-SW02 NTP | 2026-02-09 18:20 | 2026-02-09 20:03 | 1 | 1:42:34 | 0:39:16 | S |   |   | switches:1324 | Time source unreachable after firewall policy edit; recovered | Closed |   | TH |
| NAL-2026-031 | VPN | BR-VPN1 | 2026-02-11 03:01 | 2026-02-11 03:27 | 1 | 0:26:37 | 0:00:00 | P |   | PAL-2168 | firewall:725 | Palisade maintenance at Secaucus | Closed |   | TH |
| NAL-2026-032 | LNK | BR-SW01 Gi1/0/6 (BR-NAS01 port 2) | 2026-02-12 10:04 | 2026-02-12 10:07 | 1 | 0:02:25 | 0:02:25 | U |   |   | switches:1711 | One of two bonded links; NAS stayed reachable | Closed |   | TH |
| NAL-2026-033 | CFG | BR-SW01 | 2026-02-13 12:15 | 2026-02-13 12:29 |   |   |   | P |   | CHG-2026-016 | switches:1877 | Gi1/0/31 to 34 set for Suite A hearing loop (thoward) | Closed |   | TH |
| NAL-2026-034 | WAN | BR-WAN2 | 2026-02-15 04:40 | 2026-02-15 05:22 | 1 | 0:42:26 | 0:00:00 | U |   |   | firewall:1013 | Backup circuit only | Closed |   | TH |
| NAL-2026-035 | PWR | BR-UPS01 | 2026-02-17 09:27 | 2026-02-17 09:29 | 1 | 0:02:48 | 0:02:48 | E |   |   | infra:4445 | Input voltage disturbance; load carried throughout | Closed |   | TH |
| NAL-2026-036 | WAN | BR-WAN1 | 2026-02-18 13:08 | 2026-02-18 13:50 | 3 | 0:17:09 | 0:17:09 | C | BR-VPN1 | HF-542690 | firewall:1247 | Three drops; Harborline replaced optic at hub | Closed |   | TH |
| NAL-2026-037 | CFG | BR-SW02 | 2026-02-19 12:40 | 2026-02-19 12:44 |   |   |   | P |   | CHG-2026-017 | switches:2780 | Voice VLAN removed from suite ports (rfox) | Closed |   | RF |
| NAL-2026-038 | DEV | BR-UPS01 | 2026-02-21 07:15 | 2026-02-21 07:21 | 1 | 0:05:42 | 0:00:00 | P |   | CHG-2026-018 | infra:5516 | UPS network card firmware; load not affected | Closed |   | TH |
| NAL-2026-039 | VPN | BR-VPN1 | 2026-02-23 16:35 | 2026-02-23 16:40 | 1 | 0:04:13 | 0:04:13 | U |   |   | firewall:1615 | Both WAN circuits up; recovered without intervention | Closed |   | TH |
| NAL-2026-040 | CFG | BR-FW01 | 2026-02-24 14:02 | 2026-02-24 14:08 |   |   |   | P |   | CHG-2026-019 | firewall:1682 | Guest lease time cut to 24 hours (thoward) | Closed |   | TH |
| NAL-2026-041 | LNK | BR-SW01 Te1/1/1 (uplink to BR-SW02) | 2026-02-25 12:33 | 2026-02-25 12:35 | 1 | 0:01:52 | 0:01:52 | P | BR-SW02, BR-AP03, BR-AP04 | CHG-2026-020 | switches:3675 | Fiber jumper replaced | Closed |   | TH |
| NAL-2026-042 | DEV | BR-AP01 | 2026-02-26 07:48 | 2026-02-26 07:52 | 1 | 0:04:21 | 0:00:00 | S |   |   | infra:6868 | Watchdog restart | Closed |   | TH |
| NAL-2026-043 | LOG | BR-AP02 | 2026-03-02 10:14 | 2026-03-02 15:26 | 1 | 5:11:48 | 5:11:48 | S |   | CHG-2026-021 | infra:395 | No syslog from BR-AP02 although monitor shows it up; logging re-enabled | Closed |   | TH |
| NAL-2026-044 | CFG | BR-SW01 | 2026-03-03 09:31 | 2026-03-03 09:47 |   |   |   | P |   | CHG-2026-022 | switches:375 | Gi1/0/29 set up for remote deposition encoder 1 (thoward) | Closed |   | TH |
| NAL-2026-045 | WAN | BR-WAN1 | 2026-03-04 11:52 | 2026-03-04 12:03 | 1 | 0:11:33 | 0:11:33 | C | BR-VPN1 | HF-546215 | firewall:254 | Harborline hub power fault | Closed |   | RF |
| NAL-2026-046 | VPN | BR-VPN1 | 2026-03-05 09:16 | 2026-03-05 09:21 | 1 | 0:04:43 | 0:04:43 | U |   |   | firewall:318 | Both WAN circuits up; recovered without intervention | Closed | Y | RF |
| NAL-2026-047 | DEV | BR-NAS01 | 2026-03-07 06:00 | 2026-03-07 06:08 | 1 | 0:07:48 | 0:00:00 | P |   | CHG-2026-023 | infra:1728 | DSM update | Closed |   | TH |
| NAL-2026-048 | CFG | BR-FW01 | 2026-03-10 10:22 | 2026-03-10 10:37 |   |   |   | P |   | CHG-2026-024 | firewall:684 | DHCP and DNS entries for new transcript portal host (thoward) | Closed |   | TH |
| NAL-2026-049 | VPN | BR-VPN1 | 2026-03-11 03:02 | 2026-03-11 03:51 | 1 | 0:48:44 | 0:00:00 | P |   | PAL-2191 | firewall:742 | Palisade maintenance at Secaucus | Closed |   | TH |
| NAL-2026-050 | SVC | BR-FW01 DHCP (guest\_wifi) | 2026-03-12 13:05 | 2026-03-12 13:49 | 1 | 0:43:34 | 0:43:34 | S | Guest wireless clients |   | firewall:841 | Guest range full, 100 of 100 leases; cleared as leases expired. Range to be reviewed | Closed |   | TH |
| NAL-2026-051 | WAN | BR-WAN2 | 2026-03-13 22:08 | 2026-03-13 23:31 | 1 | 1:22:15 | 0:00:00 | U |   |   | firewall:940 | Backup circuit only | Closed | Y | TH |
| NAL-2026-052 | WAN | BR-WAN1 | 2026-03-15 02:04 | 2026-03-15 02:51 | 1 | 0:46:35 | 0:00:00 | P | BR-VPN1 | MNT-87655 | firewall:1026 | Harborline scheduled maintenance | Closed |   | TH |
| NAL-2026-053 | CFG | BR-SW02 | 2026-03-16 12:20 | 2026-03-16 12:26 |   |   |   | P |   | CHG-2026-025 | switches:2415 | Suite D ports to VLAN 30 (rfox) | Closed |   | RF |
| NAL-2026-054 | PWR | BR-UPS01 | 2026-03-17 14:44 | 2026-03-17 14:46 | 1 | 0:01:36 | 0:01:36 | E |   |   | infra:4565 | Input voltage low; load carried throughout | Closed |   | TH |
| NAL-2026-055 | VPN | BR-VPN1 | 2026-03-18 15:27 | 2026-03-18 15:43 | 3 | 0:03:41 | 0:03:41 | U |   |   | firewall:1274 | Dropped three times; both WAN circuits up | Closed | Y | TH |
| NAL-2026-056 | CFG | BR-SW01 | 2026-03-19 19:26 | 2026-03-19 19:29 |   |   |   | P |   | CHG-2026-026 | switches:2916 | Gi1/0/5 set up for UPS card (thoward) | Closed |   | TH |
| NAL-2026-057 | DEV | BR-UPS01 | 2026-03-19 19:30 | 2026-03-19 20:14 | 1 | 0:44:46 | 0:00:00 | P |   | CHG-2026-026 | infra:5173 | UPS network card moved to Gi1/0/5; load not affected | Closed |   | TH |

… (47 more rows in the original file)

**Sheet: Monthly Summary**

| Monthly Summary 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entries count in the month in which they start. White cells are formulas on the Event Log; shaded cells are typed in when the month is closed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 |
| Entries |   |   |   |   |   |   |   |   |   |   |   |   |
| WAN | 4 | 3 | 3 | 6 |   |   |   |   |   |   |   |   |
| VPN | 3 | 3 | 3 | 4 |   |   |   |   |   |   |   |   |
| LNK | 2 | 2 | 1 | 3 |   |   |   |   |   |   |   |   |
| DEV | 4 | 4 | 4 | 13 |   |   |   |   |   |   |   |   |
| PWR | 1 | 1 | 1 | 2 |   |   |   |   |   |   |   |   |
| CFG | 6 | 6 | 6 | 9 |   |   |   |   |   |   |   |   |
| SVC | 1 | 1 | 2 | 2 |   |   |   |   |   |   |   |   |
| LOG | 1 | 0 | 1 | 2 |   |   |   |   |   |   |   |   |
| All entries | 22 | 20 | 21 | 41 |   |   |   |   |   |   |   |   |
| Duration |   |   |   |   |   |   |   |   |   |   |   |   |
| WAN duration | 4:28:51 | 1:07:08 | 2:20:23 | 4:37:37 |   |   |   |   |   |   |   |   |
| VPN duration | 0:52:29 | 0:37:34 | 0:57:08 | 1:07:18 |   |   |   |   |   |   |   |   |
| LNK duration | 0:07:06 | 0:04:17 | 0:01:43 | 0:40:12 |   |   |   |   |   |   |   |   |
| DEV duration | 0:24:15 | 2:42:59 | 2 days, 18:41:47 | 1:07:57 |   |   |   |   |   |   |   |   |
| PWR duration | 0:02:35 | 0:02:48 | 0:01:36 | 0:24:47 |   |   |   |   |   |   |   |   |
| SVC duration | 1:09:34 | 1:42:34 | 1:20:59 | 10:45:44 |   |   |   |   |   |   |   |   |
| LOG duration | 0:54:45 | 0:00:00 | 5:11:48 | 1 day, 12:55:41 |   |   |   |   |   |   |   |   |
| Duration within business hours |   |   |   |   |   |   |   |   |   |   |   |   |
| WAN business hours | 0:21:43 | 0:24:42 | 0:11:33 | 2:36:53 |   |   |   |   |   |   |   |   |
| VPN business hours | 0:13:58 | 0:10:57 | 0:08:24 | 0:08:34 |   |   |   |   |   |   |   |   |
| LNK business hours | 0:04:33 | 0:04:17 | 0:01:43 | 0:36:38 |   |   |   |   |   |   |   |   |
| DEV business hours | 0:04:29 | 2:26:42 | 1 day, 2:49:13 | 0:03:17 |   |   |   |   |   |   |   |   |
| PWR business hours | 0:02:35 | 0:02:48 | 0:01:36 | 0:02:34 |   |   |   |   |   |   |   |   |
| SVC business hours | 1:09:34 | 0:39:16 | 0:43:34 | 0:59:53 |   |   |   |   |   |   |   |   |
| LOG business hours | 0:00:00 | 0:00:00 | 5:11:48 | 12:12:36 |   |   |   |   |   |   |   |   |
| By circuit |   |   |   |   |   |   |   |   |   |   |   |   |
| BR-WAN1 duration | 1:53:05 | 0:24:42 | 0:58:08 | 2:55:17 |   |   |   |   |   |   |   |   |
| BR-WAN1 business hours | 0:21:43 | 0:24:42 | 0:11:33 | 1:06:42 |   |   |   |   |   |   |   |   |
| BR-WAN2 duration | 2:35:46 | 0:42:26 | 1:22:15 | 1:42:20 |   |   |   |   |   |   |   |   |
| BR-WAN2 business hours | 0:00:00 | 0:00:00 | 0:00:00 | 1:30:11 |   |   |   |   |   |   |   |   |
| BR-VPN1 duration | 0:52:29 | 0:37:34 | 0:57:08 | 1:07:18 |   |   |   |   |   |   |   |   |
| BR-VPN1 business hours | 0:13:58 | 0:10:57 | 0:08:24 | 0:08:34 |   |   |   |   |   |   |   |   |
| Brief drops not entered (number of drops) |   |   |   |   |   |   |   |   |   |   |   |   |
| BR-WAN1 brief | 2 | 4 | 1 | 3 |   |   |   |   |   |   |   |   |
| BR-WAN2 brief | 3 | 1 | 2 | 3 |   |   |   |   |   |   |   |   |
| BR-VPN1 brief | 6 | 3 | 5 | 5 |   |   |   |   |   |   |   |   |
| LNK brief | 0 | 1 | 2 | 2 |   |   |   |   |   |   |   |   |
| PWR brief | 1 | 0 | 2 | 1 |   |   |   |   |   |   |   |   |
| At close of month |   |   |   |   |   |   |   |   |   |   |   |   |
| Entries from the month still open | 0 | 0 | 1 | 1 |   |   |   |   |   |   |   |   |
| Entries from the month marked for follow-up | 3 | 4 | 6 | 8 |   |   |   |   |   |   |   |   |
| Closed by | TH | TH | RF | RF |   |   |   |   |   |   |   |   |
| Date closed | 2026-02-04 | 2026-03-04 | 2026-04-02 | 2026-05-04 |   |   |   |   |   |   |   |   |

**Sheet: Archive Register**

| Log Archive Register |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each raw file kept under NET-04 section 8. First and last record in New York local time. |   |   |   |   |   |   |   |   |   |   |   |
| Month | File | Contents | Lines | First record | Last record | Size (bytes) | SHA-256 | Gap or silence (entry no.) | Keep until | Entered by | Date entered |
| 2026-01-01 | BR-syslog-firewall-2026-01.log | BR-FW01 | 2204 | 2026-01-01 00:34 | 2026-01-31 23:36 | 892688 | 3b3c6fe4a1212e6f7c0246c77b758d9877e7677790bf7558490a077991d85f12 | NAL-2026-015 | 2028-01-31 | TH | 2026-02-04 |
| 2026-01-01 | BR-syslog-switches-2026-01.log | BR-SW01, BR-SW02, BR-SW03 | 4611 | 2026-01-01 00:05 | 2026-01-31 23:19 | 594431 | 635ede94eab7daf6f2f658a4164e91656495311c5a501c058fe42ae3cfe90ff8 | NAL-2026-015 | 2028-01-31 | TH | 2026-02-04 |
| 2026-01-01 | BR-syslog-infra-2026-01.log | BR-AP01 to AP06, BR-NAS01, BR-UPS01, BR-LOG01 | 8427 | 2026-01-01 | 2026-01-31 23:49 | 632947 | 9ae2c479906ae7d72e2244657283e37e4ef213bf6c887362f8d47982718b450b | NAL-2026-015 | 2028-01-31 | TH | 2026-02-04 |
| 2026-01-01 | PingDeck\_alerts\_2026-01.csv | PingDeck alert export | 88 | 2026-01-03 03:00 | 2026-01-30 01:59 | 7744 | 5ac2f79a3989245ef0bd22820d17ac515d8fa73b858813e99d0ffe6b35669a15 | None | 2028-01-31 | TH | 2026-02-04 |
| 2026-02-01 | BR-syslog-firewall-2026-02.log | BR-FW01 | 1987 | 2026-02-01 00:21 | 2026-02-28 23:36 | 804796 | d8aa2bd085af19808ddd13ed7e42dc21197504ec4252b468946bd3efbe4358ff | None | 2028-02-29 | TH | 2026-03-04 |
| 2026-02-01 | BR-syslog-switches-2026-02.log | BR-SW01, BR-SW02, BR-SW03 | 4188 | 2026-02-01 00:04 | 2026-02-28 23:19 | 539846 | 9c103f12a48762be50713aa508bfc057f3dd782d4198237609bd5ccf6cca8357 | None | 2028-02-29 | TH | 2026-03-04 |
| 2026-02-01 | BR-syslog-infra-2026-02.log | BR-AP01 to AP06, BR-NAS01, BR-UPS01, BR-LOG01 | 7590 | 2026-02-01 | 2026-02-28 23:49 | 570038 | c3aaee6ae354bedf2607b7c0de15ea10041bcfafce8689d23b9ee076fcd202b2 | None | 2028-02-29 | TH | 2026-03-04 |
| 2026-02-01 | PingDeck\_alerts\_2026-02.csv | PingDeck alert export | 74 | 2026-02-02 22:00 | 2026-02-27 08:59 | 6451 | d8245c6cf80afd4ba3801d27fb67bcb62dd10c9f66db4394a79bb4a9eb89e63f | None | 2028-02-29 | TH | 2026-03-04 |
| 2026-03-01 | BR-syslog-firewall-2026-03.log | BR-FW01 | 2236 | 2026-03-01 00:34 | 2026-03-31 23:36 | 905582 | d8c0e3027991f066ced2d022a0141f8ae277ca1bf488ab8e56e9209e33602ac3 | None | 2028-03-31 | RF | 2026-04-02 |
| 2026-03-01 | BR-syslog-switches-2026-03.log | BR-SW01, BR-SW02, BR-SW03 | 4803 | 2026-03-01 00:04 | 2026-03-31 23:20 | 619142 | fd3c7da82c70b614c6ad996c3ea990937a53c7a305bc8cd342e18be5fce79524 | None | 2028-03-31 | RF | 2026-04-02 |
| 2026-03-01 | BR-syslog-infra-2026-03.log | BR-AP01 to AP06, BR-NAS01, BR-UPS01, BR-LOG01 | 8502 | 2026-03-01 | 2026-03-31 23:49 | 638567 | f7aec412cb8620aa6700c169adf5de06405d2263cf30574b0ddd78db1be0e2cb | NAL-2026-043 | 2028-03-31 | RF | 2026-04-02 |
| 2026-03-01 | PingDeck\_alerts\_2026-03.csv | PingDeck alert export | 80 | 2026-03-03 05:00 | 2026-03-30 15:59 | 6992 | 880ffa9797c9b66acb73cb3f9d0ec00e1e8b9804ae19bbcf375110a82c64d0ea | None | 2028-03-31 | RF | 2026-04-02 |
| 2026-04-01 | BR-syslog-firewall-2026-04.log | BR-FW01 | 2176 | 2026-04-01 00:37 | 2026-04-30 23:37 | 880911 | d0c4ac5b64bd8f6e4d64bec5a0d231ed92a85c32019019ffdb76eeb67344150b | NAL-2026-087 | 2028-04-30 | RF | 2026-05-04 |
| 2026-04-01 | BR-syslog-switches-2026-04.log | BR-SW01, BR-SW02, BR-SW03 | 4729 | 2026-04-01 00:05 | 2026-04-30 23:19 | 609334 | 28cb3658d9d013bdc815d597d26a88d5e0ca2b203fc312f04875093ff79df1c3 | NAL-2026-087 | 2028-04-30 | RF | 2026-05-04 |
| 2026-04-01 | BR-syslog-infra-2026-04.log | BR-AP01 to AP06, BR-NAS01, BR-UPS01, BR-LOG01 | 8394 | 2026-04-01 | 2026-04-30 23:49 | 629935 | 39adc818e052a79336845843e58c6f7190d8f229904bc7cbc73dbbc4ae661a78 | NAL-2026-080, NAL-2026-087 | 2028-04-30 | RF | 2026-05-04 |
| 2026-04-01 | PingDeck\_alerts\_2026-04.csv | PingDeck alert export | 126 | 2026-04-02 10:27 | 2026-04-30 19:12 | 10923 | 368d757b928656fd2f1731cfdb1f76388cd17f098047b25e7c6590231d83ddc8 | None | 2028-04-30 | RF | 2026-05-04 |

**Sheet: Devices and Circuits**

| Devices and Circuits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Everything covered by the log. |   |   |   |   |   |   |
| Item | Description | Location | Address | Connected to | Writes to | Monitor sensor |
| BR-WAN1 | Harborline Fiber, 500/500 Mb, circuit HBL-NY-40718 (primary) | 11th floor | 203.0.113.66 | BR-FW01 wan1 | firewall | BR-WAN1 gateway |
| BR-WAN2 | Crosstown Cable, 300/30 Mb, acct 8812-4407 (backup) | 11th floor | 198.51.100.130 | BR-FW01 wan2 | firewall | BR-WAN2 gateway |
| BR-VPN1 | IPsec tunnel BR-to-PALISADE, hosted transcript repository, Secaucus. Runs over BR-WAN1 only | BR-FW01 | 10.20.0.0/24 | BR-FW01 | firewall | BR-VPN1 far end |
| BR-FW01 | FortiGate 80F, firewall, DHCP and time source | 11th floor network room | 10.10.1.1 | BR-SW01 Gi1/0/1 | firewall | BR-FW01 |
| BR-SW01 | Catalyst 9200L-48P, core | 11th floor network room | 10.10.1.11 | Te1/1/1 to BR-SW02, Te1/1/2 to BR-SW03 | switches | BR-SW01 |
| BR-SW02 | Catalyst 9200L-24P, deposition suites | 11th floor AV closet (fed from BR-UPS01) | 10.10.1.12 | BR-SW01 Te1/1/1 | switches | BR-SW02 |
| BR-SW03 | Catalyst 9200L-24P, production | 10th floor closet (no UPS) | 10.10.1.13 | BR-SW01 Te1/1/2 | switches | BR-SW03 |
| BR-AP01 | UniFi U6 Pro access point | Reception | 10.10.1.51 | BR-SW01 Gi1/0/41 | infra | BR-AP01 |
| BR-AP02 | UniFi U6 Pro access point | 11th floor offices | 10.10.1.52 | BR-SW01 Gi1/0/42 | infra | BR-AP02 |
| BR-AP03 | UniFi U6 Pro access point | Suites A and B | 10.10.1.53 | BR-SW02 Gi1/0/21 | infra | BR-AP03 |
| BR-AP04 | UniFi U6 Pro access point | Suites C and D | 10.10.1.54 | BR-SW02 Gi1/0/22 | infra | BR-AP04 |
| BR-AP05 | UniFi U6 Pro access point | 10th floor production | 10.10.1.55 | BR-SW03 Gi1/0/21 | infra | BR-AP05 |
| BR-AP06 | UniFi U6 Pro access point | 10th floor scoping room | 10.10.1.56 | BR-SW03 Gi1/0/22 | infra | BR-AP06 |
| BR-NAS01 | Synology RS1221+, deposition video archive | 11th floor network room | 10.10.1.20 | BR-SW01 Gi1/0/3 and Gi1/0/6 (bonded) | infra | BR-NAS01 |
| BR-UPS01 | APC Smart-UPS SMT2200 with network card | 11th floor network room | 10.10.1.30 | BR-SW01 Gi1/0/5 | infra | BR-UPS01 |
| BR-LOG01 | Ubuntu server, rsyslog | 11th floor network room | 10.10.1.40 | BR-SW01 Gi1/0/2 | infra | BR-LOG01 |
| BR-MON01 | PingDeck probe (on-site), polls every 60 s | 11th floor network room | 10.10.1.41 | BR-SW01 Gi1/0/4 | monitor | – |
| Administrator accounts |   |   |   |   |   |   |
| thoward | Tamika Howard, Network Administrator |   |   |   |   |   |
| rfox | Rosa Fox, Network Support Specialist |   |   |   |   |   |
| wdubois | Willie Dubois, Palisade Hosted Systems (remote support) |   |   |   |   |   |
