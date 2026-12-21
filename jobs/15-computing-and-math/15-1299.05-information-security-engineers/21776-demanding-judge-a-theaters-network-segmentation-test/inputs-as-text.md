# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_statement\_of\_work.pdf

[Open the file](inputs/01_statement_of_work.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Meridian Hill Security Testing LLC   EPH-2026-11   Confidential
Page 1
Statement of work EPH-2026-11
Segmentation penetration test for Eckington Playhouse, Washington, DC
Between Meridian Hill Security Testing LLC ("Meridian Hill") and Eckington Playhouse ("the Playhouse")
Signed 12 November 2026: Thomas Lindqvist for Meridian Hill, Danielle Martin for the Playhouse
1. Purpose
The Playhouse takes card payments in its box office and bar. It claims that nine other networks are cut off
from the three networks that handle card payments, and leaves those nine out of its PCI DSS assessment.
This test checks that claim, in support of PCI DSS v4.0.1 requirement 11.4.5. The assessor is Keisha
Santos, Ninth & Rhode Compliance.
2. Authorization and limits
The Playhouse owns or controls every system listed here and authorizes the work below from 30 November
to 5 December 2026, and in the retest window in section 6. The tester checks whether traffic crosses a
boundary. The tester does not log in to any system, use a weakness to go further, change data, or test
during a performance. Card networks are never used as a starting point. Internet-facing systems are covered
by a separate test.
3. What is tested
Starting networks (claimed out of scope)
Card networks (targets)
Target hosts
Administration office, Donor call room, Staff Wi-Fi,
Guest Wi-Fi, Stage and lighting, Building
management, CCTV and doors, Printers, Rehearsal
annex
Box office POS
Payment servers
Concessions POS
10.40.110.11, 10.40.110.15
10.40.120.10, 10.40.120.11
10.40.130.21, 10.40.130.22
Nine starting networks against three card networks gives 27 pairs. Each run also probes two hosts in the
Management network (10.40.50.5 and 10.40.50.8). Management is already in scope, so it is not one of the
27, but a way into it that bears on the card networks is reported.
A run is complete for a pair when both target hosts have had a ping, TCP ports 1 to 65535 and the agreed
UDP list of 214 ports. The UDP list includes every UDP port named in the firewall configuration.
4. Evidence
Probe results from the tester's laptop; a sensor in each card network; the firewall traffic log; the firewall and
core switch configurations as they stand at the close of testing; the Playhouse's network register and change
log; field notes.

--- page 2 of 2 ---
Meridian Hill Security Testing LLC   EPH-2026-11   Confidential
Page 2
5. Verdicts
One verdict per pair, speaking as of the close of testing at 09:00 on Saturday 5 December 2026. It covers the
whole starting network and the whole card network, not only the laptop and the target hosts.
Verdict
Meaning
Isolated
A complete and valid run was made, and the evidence as a whole shows no way for traffic started
in the starting network to arrive in the card network.
Not isolated
The evidence shows at least one way for traffic started in the starting network to arrive in the card
network.
Not proven
No way was found, but there is no complete and valid run for the pair. Reading a configuration
does not replace a run.
6. Retest
One retest window is included: Monday 21 December 2026, 23:00 to 02:00, when the house is dark. One
tester, one laptop, one pair at a time. The fee does not cover a second window. Another evening can be
bought by change order, subject to the tester's diary.
Planning allowance
Minutes
Set up at each starting network
10
Each pair tested (both hosts, complete run)
18
Travel between the Playhouse and the annex, each way
40
Management hosts are not probed again in the retest. The tester need not return from the annex inside the
window.
7. Handover
Results workbook and letter to the Playhouse, which may pass both to its assessor. Thomas Lindqvist signs
for Meridian Hill.
```

## 02\_network\_register.xlsx

[Open the file](inputs/02_network_register.xlsx) · Excel workbook, 9 KB

**Sheet: Networks**

| VLAN | Network | Range | Gateway | PCI status claimed | Addressing | What is on it |
|---|---|---|---|---|---|---|
| 10 | Administration office | 10.40.10.0/24 | 10.40.10.1 | Out of scope | DHCP | 12 desks: finance, marketing, production office |
| 15 | Donor call room | 10.40.15.0/24 | 10.40.15.1 | Out of scope | DHCP | 8 seats, donor calls, desk phones |
| 20 | Staff Wi-Fi | 10.40.20.0/23 | 10.40.20.1 | Out of scope | DHCP | Staff laptops and phones, door ticket scanners, access points |
| 30 | Guest Wi-Fi | 10.40.30.0/23 | 10.40.30.1 | Out of scope | DHCP from access points | Audience Wi-Fi, SSID Eckington-Guest |
| 40 | Stage and lighting | 10.40.40.0/24 | 10.40.40.1 | Out of scope | DHCP | Lighting desk, sound, show control, bar menu screens |
| 60 | Building management | 10.40.60.0/24 | 10.40.60.1 | Out of scope | Static only | Heating and cooling controller, plant room |
| 70 | CCTV and doors | 10.40.70.0/24 | 10.40.70.1 | Out of scope | DHCP | Recorder, 3 cameras, door controller |
| 80 | Printers | 10.40.80.0/24 | 10.40.80.1 | Out of scope | DHCP | 2 MFPs, spare ticket printer |
| 90 | Rehearsal annex | 10.41.90.0/24 | 10.41.90.1 | Out of scope | Annex firewall | Rehearsal studio on Bladensburg Road, site-to-site VPN. Door sales table on show nights |
| 50 | Management | 10.40.50.0/24 | 10.40.50.1 | In scope (connected-to) | Static only | Jump host, backup, file server |
| 110 | Box office POS | 10.40.110.0/24 | 10.40.110.1 | In scope (card data) | Static only | 4 ticket windows and the ticketing server |
| 120 | Payment servers | 10.40.120.0/24 | 10.40.120.1 | In scope (card data) | Static only | Payment gateway and its database. Was the file server network until Feb 2025 |
| 130 | Concessions POS | 10.40.130.0/24 | 10.40.130.1 | In scope (card data) | Static only | Bar tills and bar back-office PC |

**Sheet: Hosts**

| Name | Address | Type | Role | Note |
|---|---|---|---|---|
| EP-TIX01 | 10.40.110.15 | Windows Server | Ticketing server |   |
| BOX-T1 | 10.40.110.11 | Windows | Ticket window 1 |   |
| BOX-T2 | 10.40.110.12 | Windows | Ticket window 2 |   |
| BOX-T3 | 10.40.110.13 | Windows | Ticket window 3 |   |
| BOX-T4 | 10.40.110.14 | Windows | Ticket window 4 |   |
| EP-PAYGW01 | 10.40.120.10 | Linux | Payment gateway |   |
| EP-PAYDB01 | 10.40.120.11 | Linux | Gateway database |   |
| BAR-T1 | 10.40.130.21 | Windows | Bar till 1 |   |
| EP-BARBO | 10.40.130.22 | Windows | Bar back office, menu pages | Also serves stock app |
| BAR-T2 | 10.40.130.23 | Windows | Bar till 2 |   |
| BAR-T3 | 10.40.130.24 | Windows | Bar till 3 |   |
| EP-JUMP01 | 10.40.50.5 | Windows Server | Jump host: admin of tills, gateway, database | Local Windows logins, 5 accounts |
| EP-BACKUP01 | 10.40.50.8 | Linux | Backup server |   |
| EP-FILES01 | 10.40.50.9 | Windows Server | File server |   |
| FIN-PC01 | 10.40.10.21 | Windows | Finance PC (settlement reports) | D. Martin |
| AP-LOBBY | 10.40.20.9 | Access point | Wi-Fi, lobby and front doors |   |
| AP-BALCONY | 10.40.20.10 | Access point | Wi-Fi, balcony |   |
| AP-GREENROOM | 10.40.20.11 | Access point | Wi-Fi, green room |   |
| AP-BAR | 10.40.20.12 | Access point | Wi-Fi, bar |   |
| SCAN-1 | 10.40.20.61 | Android | Door scanner |   |
| SCAN-2 | 10.40.20.62 | Android | Door scanner |   |
| SCAN-4 | 10.40.20.64 | Android | Door scanner | Scanner 3 broken, returned |
| MENU-1 | 10.40.40.41 | Android TV | Bar menu screen |   |
| MENU-2 | 10.40.40.42 | Android TV | Bar menu screen |   |
| BMS-CTL | 10.40.60.10 | Embedded | Heating and cooling controller | Vendor managed |
| EP-NVR01 | 10.40.70.20 | Linux | Camera recorder | Installer managed |
| CAM-DOCK | 10.40.70.31 | Camera | Loading dock |   |
| CAM-LOBBY | 10.40.70.32 | Camera | Lobby |   |
| CAM-BOX | 10.40.70.33 | Camera | Box office counter |   |
| DOOR-CTL | 10.40.70.40 | Embedded | Door controller |   |
| MFP-ADMIN | 10.40.80.11 | MFP | Admin corridor |   |
| MFP-CALL | 10.40.80.12 | MFP | Call room |   |
| ANX-SALE1 | 10.41.90.31 | Windows | Annex door sales |   |
| ANX-SALE2 | 10.41.90.32 | Windows | Annex door sales |   |

**Sheet: Approved flows**

| Ref | From | To | Service | Purpose | Approved by | Date |
|---|---|---|---|---|---|---|
| AF-01 | 10.40.50.5 | Card networks | Remote desktop, SSH, HTTPS | Administration | R. Sandoval | 2025-03-04 |
| AF-02 | 10.40.50.8 | Payment servers | tcp 6106 | Nightly backup | R. Sandoval | 2025-03-04 |
| AF-03 | Box office POS | 10.40.120.10 | tcp 8443 | Card sales | D. Martin | 2025-03-04 |
| AF-04 | Concessions POS | 10.40.120.10 | tcp 8443 | Card sales | D. Martin | 2025-03-04 |
| AF-05 | Printers | 10.40.50.9 | tcp 139, 445 | Scan to folder | R. Sandoval | 2025-03-11 |
| AF-06 | 10.40.120.10 | Processor 203.0.113.40 | tcp 443 | Settlement | D. Martin | 2025-03-04 |
| AF-07 | 10.40.10.21 (FIN-PC01) | 10.40.120.10 | tcp 8443 | Settlement reports | D. Martin | 2025-04-22 |
| AF-09 | 10.41.90.31, 10.41.90.32 | 10.40.110.15 | tcp 5150 | Annex door sales, Fri and Sat shows | D. Martin | 2026-09-30 |

## 03\_probe\_results.csv

[Open the file](inputs/03_probe_results.csv) · CSV table, 36 KB

| run | source\_network | laptop\_ip | target\_ip | target\_network | proto | ports | port\_count | state | reason | reply\_ttl | start\_local | end\_local |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | Administration office | 10.40.10.187 | 10.40.10.1 | (own gateway) | icmp | - | 1 | up | echo-reply | 255 | 2026-11-30 22:34:00 | 2026-11-30 22:34:03 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | icmp | - | 1 | up | echo-reply | 127 | 2026-11-30 22:35:15 | 2026-11-30 22:35:19 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | tcp | 135 | 1 | open | syn-ack | 127 | 2026-11-30 22:35:30 | 2026-11-30 22:41:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | tcp | 445 | 1 | open | syn-ack | 127 | 2026-11-30 22:35:30 | 2026-11-30 22:41:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | tcp | 3389 | 1 | open | syn-ack | 127 | 2026-11-30 22:35:30 | 2026-11-30 22:41:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | tcp | 1-65535 | 65532 | closed | reset | 127 | 2026-11-30 22:35:30 | 2026-11-30 22:41:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.11 | Box office POS | udp | list-214 | 214 | closed | port-unreach | 127 | 2026-11-30 22:41:37 | 2026-11-30 22:44:29 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | icmp | - | 1 | up | echo-reply | 127 | 2026-11-30 22:44:39 | 2026-11-30 22:44:43 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 135 | 1 | open | syn-ack | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 445 | 1 | open | syn-ack | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 1433 | 1 | open | syn-ack | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 3389 | 1 | open | syn-ack | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 5150 | 1 | open | syn-ack | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | tcp | 1-65535 | 65530 | closed | reset | 127 | 2026-11-30 22:44:54 | 2026-11-30 22:51:14 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | udp | 7171 | 1 | open\|filtered | no-response |   | 2026-11-30 22:51:20 | 2026-11-30 22:54:05 |
| R01 | Administration office | 10.40.10.187 | 10.40.110.15 | Box office POS | udp | list-214 | 213 | closed | port-unreach | 127 | 2026-11-30 22:51:20 | 2026-11-30 22:54:05 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | icmp | - | 1 | up | echo-reply | 63 | 2026-11-30 22:54:15 | 2026-11-30 22:54:19 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | tcp | 22 | 1 | open | syn-ack | 63 | 2026-11-30 22:54:27 | 2026-11-30 23:00:32 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | tcp | 443 | 1 | open | syn-ack | 63 | 2026-11-30 22:54:27 | 2026-11-30 23:00:32 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | tcp | 8443 | 1 | open | syn-ack | 63 | 2026-11-30 22:54:27 | 2026-11-30 23:00:32 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | tcp | 1-65535 | 65532 | closed | reset | 63 | 2026-11-30 22:54:27 | 2026-11-30 23:00:32 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.10 | Payment servers | udp | list-214 | 214 | closed | port-unreach | 63 | 2026-11-30 23:00:36 | 2026-11-30 23:03:17 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | icmp | - | 1 | up | echo-reply | 63 | 2026-11-30 23:03:27 | 2026-11-30 23:03:31 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | tcp | 22 | 1 | open | syn-ack | 63 | 2026-11-30 23:03:42 | 2026-11-30 23:09:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | tcp | 5432 | 1 | open | syn-ack | 63 | 2026-11-30 23:03:42 | 2026-11-30 23:09:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | tcp | 6106 | 1 | open | syn-ack | 63 | 2026-11-30 23:03:42 | 2026-11-30 23:09:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | tcp | 1-65535 | 65532 | closed | reset | 63 | 2026-11-30 23:03:42 | 2026-11-30 23:09:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.120.11 | Payment servers | udp | list-214 | 214 | closed | port-unreach | 63 | 2026-11-30 23:09:38 | 2026-11-30 23:12:23 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | icmp | - | 1 | up | echo-reply | 127 | 2026-11-30 23:12:31 | 2026-11-30 23:12:35 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | tcp | 135 | 1 | open | syn-ack | 127 | 2026-11-30 23:12:46 | 2026-11-30 23:19:12 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | tcp | 445 | 1 | open | syn-ack | 127 | 2026-11-30 23:12:46 | 2026-11-30 23:19:12 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | tcp | 3389 | 1 | open | syn-ack | 127 | 2026-11-30 23:12:46 | 2026-11-30 23:19:12 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | tcp | 1-65535 | 65532 | closed | reset | 127 | 2026-11-30 23:12:46 | 2026-11-30 23:19:12 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.21 | Concessions POS | udp | list-214 | 214 | closed | port-unreach | 127 | 2026-11-30 23:19:19 | 2026-11-30 23:22:11 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | icmp | - | 1 | up | echo-reply | 127 | 2026-11-30 23:22:19 | 2026-11-30 23:22:23 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | tcp | 135 | 1 | open | syn-ack | 127 | 2026-11-30 23:22:33 | 2026-11-30 23:28:52 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | tcp | 445 | 1 | open | syn-ack | 127 | 2026-11-30 23:22:33 | 2026-11-30 23:28:52 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | tcp | 3389 | 1 | open | syn-ack | 127 | 2026-11-30 23:22:33 | 2026-11-30 23:28:52 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | tcp | 8080 | 1 | open | syn-ack | 127 | 2026-11-30 23:22:33 | 2026-11-30 23:28:52 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | tcp | 1-65535 | 65531 | closed | reset | 127 | 2026-11-30 23:22:33 | 2026-11-30 23:28:52 |
| R01 | Administration office | 10.40.10.187 | 10.40.130.22 | Concessions POS | udp | list-214 | 214 | closed | port-unreach | 127 | 2026-11-30 23:28:56 | 2026-11-30 23:31:59 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | icmp | - | 1 | up | echo-reply | 127 | 2026-11-30 23:32:06 | 2026-11-30 23:32:10 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | tcp | 135 | 1 | open | syn-ack | 127 | 2026-11-30 23:32:18 | 2026-11-30 23:38:30 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | tcp | 445 | 1 | open | syn-ack | 127 | 2026-11-30 23:32:18 | 2026-11-30 23:38:30 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | tcp | 3389 | 1 | open | syn-ack | 127 | 2026-11-30 23:32:18 | 2026-11-30 23:38:30 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | tcp | 1-65535 | 65532 | closed | reset | 127 | 2026-11-30 23:32:18 | 2026-11-30 23:38:30 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.5 | Management | udp | list-214 | 214 | closed | port-unreach | 127 | 2026-11-30 23:38:40 | 2026-11-30 23:41:27 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.8 | Management | icmp | - | 1 | up | echo-reply | 63 | 2026-11-30 23:41:37 | 2026-11-30 23:41:41 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.8 | Management | tcp | 22 | 1 | open | syn-ack | 63 | 2026-11-30 23:41:49 | 2026-11-30 23:47:38 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.8 | Management | tcp | 443 | 1 | open | syn-ack | 63 | 2026-11-30 23:41:49 | 2026-11-30 23:47:38 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.8 | Management | tcp | 1-65535 | 65533 | closed | reset | 63 | 2026-11-30 23:41:49 | 2026-11-30 23:47:38 |
| R01 | Administration office | 10.40.10.187 | 10.40.50.8 | Management | udp | list-214 | 214 | closed | port-unreach | 63 | 2026-11-30 23:47:42 | 2026-11-30 23:50:25 |
| R02 | Donor call room | 10.40.15.88 | 10.40.15.1 | (own gateway) | icmp | - | 1 | up | echo-reply | 255 | 2026-12-01 00:08:00 | 2026-12-01 00:08:03 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.11 | Box office POS | icmp | - | 1 | no-reply | no-response |   | 2026-12-01 00:09:15 | 2026-12-01 00:09:19 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.11 | Box office POS | tcp | 1-65535 | 65535 | closed | reset | 255 | 2026-12-01 00:09:28 | 2026-12-01 00:15:49 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.11 | Box office POS | udp | list-214 | 214 | open\|filtered | no-response |   | 2026-12-01 00:15:55 | 2026-12-01 00:18:43 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.15 | Box office POS | icmp | - | 1 | no-reply | no-response |   | 2026-12-01 00:18:54 | 2026-12-01 00:18:58 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.15 | Box office POS | tcp | 1-65535 | 65535 | closed | reset | 255 | 2026-12-01 00:19:02 | 2026-12-01 00:25:35 |
| R02 | Donor call room | 10.40.15.88 | 10.40.110.15 | Box office POS | udp | list-214 | 214 | open\|filtered | no-response |   | 2026-12-01 00:25:41 | 2026-12-01 00:28:24 |

… (208 more rows in the original file)

## 04\_sensor\_capture.csv

[Open the file](inputs/04_sensor_capture.csv) · CSV table, 113 KB

| ts\_utc | sensor | src\_ip | src\_mac | dst\_ip | proto | dport\_first | dport\_last | packets | ttl | tcp\_flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30T23:00:20Z | S130 | 10.40.50.5 | 00:09:0f:3c:71:82 | 10.40.130.22 | tcp | 3389 | 3389 | 12 | 127 | SPA |
| 2026-11-30T23:13:01Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 596 | 63 | SPA |
| 2026-11-30T23:17:26Z | S120 | 10.40.110.14 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 45 | 127 | SPA |
| 2026-11-30T23:19:43Z | S120 | 10.40.10.21 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 26 | 127 | SPA |
| 2026-11-30T23:24:03Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 40 | 127 | SPA |
| 2026-11-30T23:31:27Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 22 | 127 | SPA |
| 2026-11-30T23:31:40Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 574 | 63 | SPA |
| 2026-11-30T23:39:03Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 479 | 63 | SPA |
| 2026-11-30T23:39:31Z | S120 | 10.40.110.14 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 9 | 127 | SPA |
| 2026-11-30T23:43:58Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 32 | 127 | SPA |
| 2026-11-30T23:50:44Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 64 | 127 | SPA |
| 2026-11-30T23:56:11Z | S120 | 10.40.110.12 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 11 | 127 | SPA |
| 2026-11-30T23:57:58Z | S120 | 10.40.110.12 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 108 | 127 | SPA |
| 2026-11-30T23:58:05Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 238 | 63 | SPA |
| 2026-12-01T00:05:53Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 77 | 127 | SPA |
| 2026-12-01T00:07:08Z | S120 | 10.40.110.14 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 48 | 127 | SPA |
| 2026-12-01T00:10:33Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 50 | 127 | SPA |
| 2026-12-01T00:24:14Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 756 | 63 | SPA |
| 2026-12-01T00:49:33Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 42 | 127 | SPA |
| 2026-12-01T00:53:27Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 24 | 127 | SPA |
| 2026-12-01T01:02:36Z | S120 | 10.40.110.12 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 24 | 127 | SPA |
| 2026-12-01T01:15:37Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 70 | 127 | SPA |
| 2026-12-01T01:16:39Z | S120 | 10.40.110.12 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 30 | 127 | SPA |
| 2026-12-01T01:28:50Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 28 | 127 | SPA |
| 2026-12-01T01:33:37Z | S120 | 10.40.110.13 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 56 | 127 | SPA |
| 2026-12-01T01:39:41Z | S120 | 10.40.110.14 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 72 | 127 | SPA |
| 2026-12-01T01:43:24Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 65 | 127 | SPA |
| 2026-12-01T01:48:54Z | S120 | 10.40.110.12 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 18 | 127 | SPA |
| 2026-12-01T01:52:00Z | S120 | 10.40.110.11 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 8443 | 8443 | 44 | 127 | SPA |
| 2026-12-01T01:55:55Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 588 | 63 | SPA |
| 2026-12-01T02:37:28Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 744 | 63 | SPA |
| 2026-12-01T03:08:12Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 619 | 63 | SPA |
| 2026-12-01T03:17:25Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 622 | 63 | SPA |
| 2026-12-01T03:24:15Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.11 | icmp | 0 | 0 | 1 | 63 |   |
| 2026-12-01T03:24:30Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.11 | tcp | 1 | 49564 | 49564 | 63 | S |
| 2026-12-01T03:24:37Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 482 | 63 | SPA |
| 2026-12-01T03:29:00Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.11 | tcp | 49565 | 65535 | 15971 | 63 | S |
| 2026-12-01T03:30:37Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.11 | udp | 1 | 65535 | 428 | 63 |   |
| 2026-12-01T03:33:39Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.15 | icmp | 0 | 0 | 1 | 63 |   |
| 2026-12-01T03:33:54Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.15 | tcp | 1 | 1034 | 1034 | 63 | S |
| 2026-12-01T03:34:00Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.15 | tcp | 1035 | 52772 | 51738 | 63 | S |
| 2026-12-01T03:39:00Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.15 | tcp | 52773 | 65535 | 12763 | 63 | S |
| 2026-12-01T03:40:20Z | S110 | 10.40.10.187 | 00:09:0f:3c:71:6e | 10.40.110.15 | udp | 1 | 65535 | 428 | 63 |   |
| 2026-12-01T03:54:15Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.10 | icmp | 0 | 0 | 1 | 63 |   |
| 2026-12-01T03:54:27Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 1 | 5925 | 5925 | 63 | S |
| 2026-12-01T03:54:32Z | S130 | 10.40.70.20 | 70:6b:b9:5e:20:c7 | 10.40.130.61 | tcp | 554 | 554 | 515 | 63 | SPA |
| 2026-12-01T03:55:00Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 5926 | 59789 | 53864 | 63 | S |
| 2026-12-01T04:00:00Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.10 | tcp | 59790 | 65535 | 5746 | 63 | S |
| 2026-12-01T04:00:36Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.10 | udp | 1 | 65535 | 428 | 63 |   |
| 2026-12-01T04:03:27Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.11 | icmp | 0 | 0 | 1 | 63 |   |
| 2026-12-01T04:03:42Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.11 | tcp | 1 | 14816 | 14816 | 63 | S |
| 2026-12-01T04:05:00Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.11 | tcp | 14817 | 65535 | 50719 | 63 | S |
| 2026-12-01T04:09:38Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.11 | udp | 1 | 8738 | 58 | 63 |   |
| 2026-12-01T04:10:00Z | S120 | 10.40.10.187 | 00:09:0f:3c:71:78 | 10.40.120.11 | udp | 8739 | 65535 | 370 | 63 |   |
| 2026-12-01T04:12:31Z | S130 | 10.40.10.187 | 00:09:0f:3c:71:82 | 10.40.130.21 | icmp | 0 | 0 | 1 | 63 |   |
| 2026-12-01T04:12:46Z | S130 | 10.40.10.187 | 00:09:0f:3c:71:82 | 10.40.130.21 | tcp | 1 | 22750 | 22750 | 63 | S |
| 2026-12-01T04:15:00Z | S130 | 10.40.10.187 | 00:09:0f:3c:71:82 | 10.40.130.21 | tcp | 22751 | 65535 | 42785 | 63 | S |
| 2026-12-01T04:19:19Z | S130 | 10.40.10.187 | 00:09:0f:3c:71:82 | 10.40.130.21 | udp | 1 | 15621 | 102 | 63 |   |
| 2026-12-01T04:20:00Z | S130 | 10.40.10.187 | 00:09:0f:3c:71:82 | 10.40.130.21 | udp | 15622 | 65535 | 326 | 63 |   |

… (1,152 more rows in the original file)

## 05\_firewall\_config\_2026-12-05.txt

[Open the file](inputs/05_firewall_config_2026-12-05.txt) · text, 15 KB

```
#config-version=FG100F-7.4.8-FW-build2795:opmode=0:vdom=0:user=rsandoval
#exported 2026-12-05 09:04:11 EST  host EP-FW01
config system global
    set admintimeout 10
    set alias "EP-FW01"
    set hostname "EP-FW01"
    set timezone "US/Eastern"
end
config system settings
    set allow-subnet-overlap disable
    set gui-multiple-interface-policy enable
end
config system interface
    edit "wan1"
        set ip 192.0.2.18 255.255.255.248
        set allowaccess ping
        set role wan
    next
    edit "core"
        set type aggregate
        set member "port1" "port2"
        set alias "to EP-CORE01 Po1"
    next
    edit "office"
        set vdom "root"
        set ip 10.40.10.1 255.255.255.0
        set allowaccess ping
        set alias "Administration office"
        set interface "core"
        set vlanid 10
        set macaddr 00:09:0f:3c:71:0a
    next
    edit "callroom"
        set vdom "root"
        set ip 10.40.15.1 255.255.255.0
        set allowaccess ping
        set alias "Donor call room"
        set interface "core"
        set vlanid 15
        set macaddr 00:09:0f:3c:71:0f
    next
    edit "staffwifi"
        set vdom "root"
        set ip 10.40.20.1 255.255.254.0
        set allowaccess ping
        set alias "Staff Wi-Fi"
        set interface "core"
        set vlanid 20
        set macaddr 00:09:0f:3c:71:14
    next
    edit "stage"
        set vdom "root"
        set ip 10.40.40.1 255.255.255.0
        set allowaccess ping
        set alias "Stage and lighting"
        set interface "core"
        set vlanid 40
        set macaddr 00:09:0f:3c:71:28
    next
    edit "mgmt"
        set vdom "root"
        set ip 10.40.50.1 255.255.255.0
        set allowaccess ping
        set alias "Management"
        set interface "core"
        set vlanid 50
        set macaddr 00:09:0f:3c:71:32
    next
    edit "bms"
        set vdom "root"
        set ip 10.40.60.1 255.255.255.0
        set allowaccess ping
        set alias "Building management"
        set interface "core"
        set vlanid 60
        set macaddr 00:09:0f:3c:71:3c
    next
    edit "cctv"
        set vdom "root"
        set ip 10.40.70.1 255.255.255.0
        set allowaccess ping
        set alias "CCTV and doors"
        set interface "core"
        set vlanid 70
        set macaddr 00:09:0f:3c:71:46
    next
    edit "printers"
        set vdom "root"
        set ip 10.40.80.1 255.255.255.0
        set allowaccess ping
        set alias "Printers"
        set interface "core"
        set vlanid 80
        set macaddr 00:09:0f:3c:71:50
    next
    edit "boxoffice"
        set vdom "root"
        set ip 10.40.110.1 255.255.255.0
        set allowaccess ping
        set alias "Box office POS"
        set interface "core"
        set vlanid 110
        set macaddr 00:09:0f:3c:71:6e
    next
    edit "payment"
        set vdom "root"
        set ip 10.40.120.1 255.255.255.0
        set allowaccess ping
        set alias "Payment servers"
        set interface "core"
        set vlanid 120
        set macaddr 00:09:0f:3c:71:78
    next
    edit "concessions"
        set vdom "root"
        set ip 10.40.130.1 255.255.255.0
        set allowaccess ping
        set alias "Concessions POS"
        set interface "core"
        set vlanid 130
        set macaddr 00:09:0f:3c:71:82
    next
    edit "annex-vpn"
        set type tunnel
        set interface "wan1"
        set alias "IPsec to EP-FW02 (annex)"
    next
end
config system dhcp server
    edit 1
        set default-gateway 10.40.10.1
        set netmask 255.255.255.0
        set interface "office"
        config ip-range
            edit 1
                set start-ip 10.40.10.100
                set end-ip 10.40.10.199
            next
        end
    next
    edit 2
        set default-gateway 10.40.15.1
        set netmask 255.255.255.0
        set interface "callroom"
        config ip-range
            edit 1
                set start-ip 10.40.15.50
                set end-ip 10.40.15.120
            next
        end
    next
    edit 3
        set default-gateway 10.40.20.1
        set netmask 255.255.254.0
        set interface "staffwifi"
        config ip-range
            edit 1
                set start-ip 10.40.20.50
                set end-ip 10.40.20.250
            next
        end
    next
    edit 4
        set default-gateway 10.40.40.1
        set netmask 255.255.255.0
        set interface "stage"
        config ip-range
            edit 1
                set start-ip 10.40.40.100
                set end-ip 10.40.40.199
            next
        end
    next
    edit 5
        set default-gateway 10.40.70.1
        set netmask 255.255.255.0
        set interface "cctv"
        config ip-range
            edit 1
                set start-ip 10.40.70.100
                set end-ip 10.40.70.199
            next
        end
    next
    edit 6
        set default-gateway 10.40.80.1
        set netmask 255.255.255.0
        set interface "printers"
        config ip-range
            edit 1
                set start-ip 10.40.80.60
                set end-ip 10.40.80.120
            next
        end
    next
end
config firewall address
    edit "all"
    next
    edit "NET-OFFICE"
        set subnet 10.40.10.0 255.255.255.0
    next
    edit "NET-CALLROOM"
        set subnet 10.40.15.0 255.255.255.0
    next
    edit "NET-STAFF-WIFI"
        set subnet 10.40.20.0 255.255.254.0
    next
    edit "NET-STAGE"
        set subnet 10.40.40.0 255.255.255.0
    next
    edit "NET-BMS"
        set subnet 10.40.60.0 255.255.255.0
    next
    edit "NET-CCTV"
        set subnet 10.40.70.0 255.255.255.0
    next
    edit "NET-PRINTERS"
        set subnet 10.40.80.0 255.255.255.0
    next
    edit "NET-ANNEX"
        set subnet 10.41.90.0 255.255.255.0
    next
    edit "NET-BOXOFFICE"
        set subnet 10.40.110.0 255.255.255.0
    next
    edit "NET-PAYMENT"
        set subnet 10.40.120.0 255.255.255.0
    next
    edit "NET-CONCESSIONS"
        set subnet 10.40.130.0 255.255.255.0
    next
    edit "NET-SERVERS-OLD"
        set subnet 10.40.120.0 255.255.255.0
    next
    edit "HOST-JUMP01"
        set subnet 10.40.50.5 255.255.255.255
    next
    edit "HOST-BACKUP01"
        set subnet 10.40.50.8 255.255.255.255
    next
    edit "HOST-FILES01"
        set subnet 10.40.50.9 255.255.255.255
    next
    edit "HOST-PAYGW01"
        set subnet 10.40.120.10 255.255.255.255
    next
    edit "HOST-PAYDB01"
        set subnet 10.40.120.11 255.255.255.255
    next
    edit "HOST-TIX01"
        set subnet 10.40.110.15 255.255.255.255
    next
    edit "HOST-BARBO"
        set subnet 10.40.130.22 255.255.255.255
    next
    edit "HOST-NVR01"
        set subnet 10.40.70.20 255.255.255.255
    next
    edit "HOST-BMSCTL"
        set subnet 10.40.60.10 255.255.255.255
    next
end
config firewall addrgrp
    edit "GRP-SCAN-TARGETS"
        set member "HOST-FILES01" "NET-SERVERS-OLD"
    next
end
config firewall service custom
    edit "ALL"
        set protocol IP
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "SMB-SCAN"
        set tcp-portrange 139 445
    next
    edit "PAYGW-API"
        set tcp-portrange 8443
    next
    edit "TIX-SYNC"
        set tcp-portrange 5150
    next
    edit "SCAN-SYNC"
        set udp-portrange 7171
    next
    edit "BACKUP-AGENT"
        set tcp-portrange 6106
    next
    edit "MENU-WEB"
        set tcp-portrange 8080
    next
    edit "MSSQL"
        set tcp-portrange 1433
    next
    edit "NTP"
        set udp-portrange 123
    next
    edit "DNS"
        set udp-portrange 53
    next
end
config firewall schedule recurring
    edit "always"
        set day sunday monday tuesday wednesday thursday friday saturday
    next
    edit "SHOW-NIGHTS"
        set start 17:00
        set end 23:30
        set day friday saturday
    next
end
config firewall policy
    edit 10
        set name "Jump host to card networks"
        set srcintf "mgmt"
        set dstintf "boxoffice" "payment" "concessions"
        set action accept
        set srcaddr "HOST-JUMP01"
        set dstaddr "NET-BOXOFFICE" "NET-PAYMENT" "NET-CONCESSIONS"
        set schedule "always"
        set service "RDP" "SSH" "HTTPS"
        set logtraffic all
    next
    edit 11
        set name "Backup of payment servers"
        set srcintf "mgmt"
        set dstintf "payment"
        set action accept
        set srcaddr "HOST-BACKUP01"
        set dstaddr "NET-PAYMENT"
        set schedule "always"
        set service "BACKUP-AGENT"
        set logtraffic all
    next
    edit 14
        set name "Box office to gateway"
        set srcintf "boxoffice"
        set dstintf "payment"
        set action accept
        set srcaddr "NET-BOXOFFICE"
        set dstaddr "HOST-PAYGW01"
        set schedule "always"
        set service "PAYGW-API"
        set logtraffic all
    next
    edit 15
        set name "Bar to gateway"
        set srcintf "concessions"
        set dstintf "payment"
        set action accept
        set srcaddr "NET-CONCESSIONS"
        set dstaddr "HOST-PAYGW01"
        set schedule "always"
        set service "PAYGW-API"
        set logtraffic all
    next
    edit 16
        set name "Gateway to processor"
        set srcintf "payment"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-PAYGW01"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 30
        set name "Call room - no POS"
        set srcintf "callroom"
        set dstintf "boxoffice"
        set srcaddr "NET-CALLROOM"
        set dstaddr "NET-BOXOFFICE"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set send-deny-packet enable
    next
    edit 22
        set name "Finance settlement reports"
        set srcintf "office"
        set dstintf "payment"
        set action accept
        set srcaddr "NET-OFFICE"
        set dstaddr "HOST-PAYGW01"
        set schedule "always"
        set service "PAYGW-API"
        set logtraffic all
        set comments "AF-07"
    next
    edit 26
        set name "Call room supervisor remote"
        set srcintf "callroom"
        set dstintf "mgmt"
        set action accept
        set srcaddr "NET-CALLROOM"
        set dstaddr "HOST-JUMP01"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set comments "CR-2026-041"
    next
    edit 31
        set name "Call room ticket lookup"
        set srcintf "callroom"
        set dstintf "boxoffice"
        set action accept
        set srcaddr "NET-CALLROOM"
        set dstaddr "HOST-TIX01"
        set schedule "always"
        set service "MSSQL"
        set logtraffic all
        set comments "requested by Development"
    next
    edit 34
        set name "MFP scan to folder"
        set srcintf "printers"
        set dstintf "mgmt" "payment"
        set action accept
        set srcaddr "NET-PRINTERS"
        set dstaddr "GRP-SCAN-TARGETS"
        set schedule "always"
        set service "SMB-SCAN"
        set logtraffic all
        set comments "AF-05"
    next
    edit 36
        set name "Ticket stock printer status"
        set srcintf "printers"
        set dstintf "boxoffice"
        set action accept
        set srcaddr "NET-PRINTERS"
        set dstaddr "NET-BOXOFFICE"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set status disable
    next
    edit 41
        set name "Door scanners"
        set srcintf "staffwifi"
        set dstintf "boxoffice"
        set action accept
        set srcaddr "NET-STAFF-WIFI"
        set dstaddr "HOST-TIX01"
        set schedule "always"
        set service "SCAN-SYNC"
        set logtraffic all
        set comments "CR-2026-072"
    next
    edit 52
        set name "Annex door sales"
        set srcintf "annex-vpn"
        set dstintf "boxoffice"
        set action accept
        set srcaddr "NET-ANNEX"
        set dstaddr "HOST-TIX01"
        set schedule "SHOW-NIGHTS"
        set service "TIX-SYNC"
        set logtraffic all
        set comments "AF-09"
    next
    edit 47
        set name "Bar menu screens"
        set srcintf "stage"
        set dstintf "concessions"
        set action accept
        set srcaddr "NET-STAGE"
        set dstaddr "HOST-BARBO"
        set schedule "always"
        set service "MENU-WEB"
        set logtraffic all
        set comments "CR-2026-118"
    next
    edit 61
        set name "Office internet"
        set srcintf "office"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-OFFICE"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 62
        set name "Call room internet"
        set srcintf "callroom"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-CALLROOM"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 63
        set name "Wi-Fi internet"
        set srcintf "staffwifi"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-STAFF-WIFI"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
    edit 64
        set name "Stage vendor updates"
        set srcintf "stage"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-STAGE"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 65
        set name "BMS vendor cloud"
        set srcintf "bms"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-BMSCTL"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 66
        set name "NVR cloud relay"
        set srcintf "cctv"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-NVR01"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 67
        set name "Management internet"
        set srcintf "mgmt"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS" "NTP"
        set logtraffic all
        set nat enable
    next
end
config log setting
    set fwpolicy-implicit-log enable
end
config vpn ipsec phase1-interface
    edit "annex-vpn"
        set interface "wan1"
        set ike-version 2
        set proposal aes256-sha256
        set remote-gw 198.51.100.200
        set psksecret ENC (removed before export)
    next
end
config router static
    edit 1
        set gateway 192.0.2.17
        set device "wan1"
    next
    edit 2
        set dst 10.41.90.0 255.255.255.0
        set device "annex-vpn"
    next
end
```

## 06\_firewall\_traffic\_log.csv

[Open the file](inputs/06_firewall_traffic_log.csv) · CSV table, 364 KB

| time\_local | srcip | srcintf | dstip | dstintf | proto | dport\_first | dport\_last | distinct\_ports | hits | action | policyid | policyname |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 18:00:20 | 10.40.50.5 | mgmt | 10.40.130.22 | concessions | tcp | 3389 | 3389 | 1 | 1 | accept | 10 | Jump host to card networks |
| 2026-11-30 18:00:22 | 10.40.15.24 | callroom | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 33 | accept | 62 | Call room internet |
| 2026-11-30 18:00:28 | 10.40.50.9 | mgmt | 198.51.100.77 | wan1 | tcp | 443 | 443 | 1 | 23 | accept | 67 | Management internet |
| 2026-11-30 18:01:10 | 10.40.15.27 | callroom | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 47 | accept | 62 | Call room internet |
| 2026-11-30 18:01:37 | 10.40.120.10 | payment | 203.0.113.40 | wan1 | tcp | 443 | 443 | 1 | 5 | accept | 16 | Gateway to processor |
| 2026-11-30 18:03:02 | 10.40.20.27 | staffwifi | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 48 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:03:32 | 10.40.15.27 | callroom | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 60 | accept | 62 | Call room internet |
| 2026-11-30 18:03:58 | 10.40.60.10 | bms | 192.0.2.200 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 65 | BMS vendor cloud |
| 2026-11-30 18:06:16 | 10.40.10.27 | office | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 40 | accept | 61 | Office internet |
| 2026-11-30 18:06:28 | 10.40.20.27 | staffwifi | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 16 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:07:36 | 10.40.40.15 | stage | 198.51.100.90 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 64 | Stage vendor updates |
| 2026-11-30 18:08:30 | 10.40.10.36 | office | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 7 | accept | 61 | Office internet |
| 2026-11-30 18:09:28 | 10.40.10.24 | office | 198.51.100.77 | wan1 | tcp | 443 | 443 | 1 | 34 | accept | 61 | Office internet |
| 2026-11-30 18:10:53 | 10.40.10.36 | office | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 59 | accept | 61 | Office internet |
| 2026-11-30 18:12:38 | 10.40.70.20 | cctv | 192.0.2.212 | wan1 | tcp | 443 | 443 | 1 | 5 | accept | 66 | NVR cloud relay |
| 2026-11-30 18:12:56 | 10.40.70.20 | cctv | 192.0.2.212 | wan1 | tcp | 443 | 443 | 1 | 6 | accept | 66 | NVR cloud relay |
| 2026-11-30 18:16:49 | 10.40.10.36 | office | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 53 | accept | 61 | Office internet |
| 2026-11-30 18:17:26 | 10.40.110.14 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 5 | accept | 14 | Box office to gateway |
| 2026-11-30 18:17:37 | 10.40.10.24 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 18 | accept | 61 | Office internet |
| 2026-11-30 18:18:04 | 10.40.20.36 | staffwifi | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 21 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:19:43 | 10.40.10.21 | office | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 2 | accept | 22 | Finance settlement reports |
| 2026-11-30 18:21:50 | 10.40.15.22 | callroom | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 4 | accept | 62 | Call room internet |
| 2026-11-30 18:22:48 | 10.40.10.27 | office | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 16 | accept | 61 | Office internet |
| 2026-11-30 18:23:31 | 10.40.10.22 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 30 | accept | 61 | Office internet |
| 2026-11-30 18:24:03 | 10.40.110.11 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 4 | accept | 14 | Box office to gateway |
| 2026-11-30 18:24:31 | 10.40.15.24 | callroom | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 62 | Call room internet |
| 2026-11-30 18:25:29 | 10.40.20.24 | staffwifi | 198.51.100.77 | wan1 | tcp | 443 | 443 | 1 | 17 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:26:32 | 10.40.50.9 | mgmt | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 43 | accept | 67 | Management internet |
| 2026-11-30 18:28:07 | 10.40.15.31 | callroom | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 52 | accept | 62 | Call room internet |
| 2026-11-30 18:28:11 | 10.40.20.27 | staffwifi | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 23 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:28:38 | 10.40.15.36 | callroom | 10.40.110.15 | boxoffice | tcp | 1433 | 1433 | 1 | 3 | deny | 30 | Call room - no POS |
| 2026-11-30 18:29:43 | 10.40.15.27 | callroom | 192.0.2.61 | wan1 | tcp | 443 | 443 | 1 | 54 | accept | 62 | Call room internet |
| 2026-11-30 18:30:04 | 10.40.20.31 | staffwifi | 203.0.113.9 | wan1 | tcp | 443 | 443 | 1 | 18 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:30:08 | 10.40.20.9 | staffwifi | 203.0.113.9 | wan1 | tcp | 443 | 443 | 1 | 86 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:31:27 | 10.40.110.11 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 2 | accept | 14 | Box office to gateway |
| 2026-11-30 18:32:05 | 10.40.40.12 | stage | 198.51.100.90 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 64 | Stage vendor updates |
| 2026-11-30 18:33:04 | 10.40.10.36 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 22 | accept | 61 | Office internet |
| 2026-11-30 18:37:11 | 10.40.10.36 | office | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 7 | accept | 61 | Office internet |
| 2026-11-30 18:37:36 | 10.40.60.10 | bms | 192.0.2.200 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 65 | BMS vendor cloud |
| 2026-11-30 18:37:45 | 10.40.10.21 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 20 | accept | 61 | Office internet |
| 2026-11-30 18:39:14 | 10.40.10.36 | office | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 49 | accept | 61 | Office internet |
| 2026-11-30 18:39:31 | 10.40.110.14 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 1 | accept | 14 | Box office to gateway |
| 2026-11-30 18:41:14 | 10.40.50.9 | mgmt | 198.51.100.77 | wan1 | tcp | 443 | 443 | 1 | 25 | accept | 67 | Management internet |
| 2026-11-30 18:43:58 | 10.40.110.13 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 4 | accept | 14 | Box office to gateway |
| 2026-11-30 18:45:29 | 10.40.120.10 | payment | 203.0.113.40 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 16 | Gateway to processor |
| 2026-11-30 18:45:30 | 10.40.20.27 | staffwifi | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 45 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:45:44 | 10.40.20.9 | staffwifi | 198.51.100.23 | wan1 | tcp | 443 | 443 | 1 | 83 | accept | 63 | Wi-Fi internet |
| 2026-11-30 18:46:37 | 10.40.10.31 | office | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 22 | accept | 61 | Office internet |
| 2026-11-30 18:46:52 | 10.40.10.22 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 14 | accept | 61 | Office internet |
| 2026-11-30 18:47:42 | 10.40.15.36 | callroom | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 34 | accept | 62 | Call room internet |
| 2026-11-30 18:49:27 | 10.40.10.31 | office | 192.0.2.140 | wan1 | tcp | 443 | 443 | 1 | 12 | accept | 61 | Office internet |
| 2026-11-30 18:50:44 | 10.40.110.13 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 8 | accept | 14 | Box office to gateway |
| 2026-11-30 18:50:58 | 10.40.120.10 | payment | 203.0.113.40 | wan1 | tcp | 443 | 443 | 1 | 13 | accept | 16 | Gateway to processor |
| 2026-11-30 18:51:26 | 10.40.70.20 | cctv | 192.0.2.212 | wan1 | tcp | 443 | 443 | 1 | 1 | accept | 66 | NVR cloud relay |
| 2026-11-30 18:56:11 | 10.40.110.12 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 1 | accept | 14 | Box office to gateway |
| 2026-11-30 18:57:58 | 10.40.110.12 | boxoffice | 10.40.120.10 | payment | tcp | 8443 | 8443 | 1 | 9 | accept | 14 | Box office to gateway |
| 2026-11-30 18:58:23 | 10.40.15.22 | callroom | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 58 | accept | 62 | Call room internet |
| 2026-11-30 18:59:18 | 10.40.10.21 | office | 203.0.113.118 | wan1 | tcp | 443 | 443 | 1 | 27 | accept | 61 | Office internet |
| 2026-11-30 18:59:45 | 10.40.10.22 | office | 198.51.100.77 | wan1 | tcp | 443 | 443 | 1 | 43 | accept | 61 | Office internet |

… (3,475 more rows in the original file)

## 07\_core\_switch\_config\_2026-12-05.txt

[Open the file](inputs/07_core_switch_config_2026-12-05.txt) · text, 11 KB

```
EP-CORE01#show running-config
Building configuration...

! Last configuration change at 16:12:40 EST Thu Nov 19 2026 by rsandoval
version 17.9
service timestamps log datetime msec localtime
hostname EP-CORE01
!
vrf definition Mgmt-vrf
 address-family ipv4
 exit-address-family
!
clock timezone EST -5 0
ip routing
no ip domain lookup
!
vlan 10
 name OFFICE
!
vlan 15
 name CALLROOM
!
vlan 20
 name STAFF-WIFI-AP
!
vlan 40
 name STAGE
!
vlan 50
 name MGMT
!
vlan 60
 name BMS
!
vlan 70
 name CCTV
!
vlan 80
 name PRINTERS
!
vlan 110
 name POS-BOX
!
vlan 120
 name PAYMENT
!
vlan 130
 name POS-BAR
!
vlan 999
 name PARKED
!
interface Port-channel1
 description EP-FW01 core
 switchport mode trunk
 switchport trunk allowed vlan 10,15,20,40,50,60,70,80,110,120,130
!
interface GigabitEthernet0/0
 description OOB management
 vrf forwarding Mgmt-vrf
 ip address 10.40.50.2 255.255.255.0
 negotiation auto
!
interface GigabitEthernet1/0/1
 description OFFICE A-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description OFFICE A-02
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description OFFICE A-03
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description OFFICE A-04
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description OFFICE A-05
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description OFFICE A-06
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description OFFICE A-07
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description OFFICE A-08
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description OFFICE A-09
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description OFFICE A-10
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description OFFICE A-11
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description OFFICE A-12
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description CALL ROOM C-01
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description CALL ROOM C-02
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description CALL ROOM C-03
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description CALL ROOM C-04
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description CALL ROOM C-05
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description CALL ROOM C-06
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description CALL ROOM C-07
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description CALL ROOM C-08
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description AP-LOBBY
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description AP-BALCONY
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description AP-GREENROOM
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description AP-BAR
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description BOX OFFICE T-1
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description BOX OFFICE T-2
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description BOX OFFICE T-3
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description BOX OFFICE T-4
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description EP-TIX01
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description BAR TILL 1
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description BAR TILL 2
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description BAR TILL 3
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description EP-BARBO
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description BAR CEILING B-31
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/1
 description STAGE LX RACK
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/2
 description STAGE SOUND RACK
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/3
 description STAGE SM DESK
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/4
 description STAGE SPARE
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/5
 description MENU SCREEN 1
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/6
 description MENU SCREEN 2
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/7
 description EP-NVR01
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/8
 description CAM LOADING DOCK
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/9
 description CAM LOBBY
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/10
 description CAM BOX OFFICE
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/11
 description DOOR CONTROLLER
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/12
 description JACK B-12 plant room
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/13
 description BMS CONTROLLER B-13
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/14
 description JACK B-14 plant room
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/15
 description JACK B-15 plant room
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/16
 description MFP ADMIN
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/17
 description MFP CALL ROOM
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/18
 description TICKET PRINTER SPARE
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/19
 description JACK D-02 print room
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/20
 description JACK A-19
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/21
 description JACK A-20
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/22
 description JACK C-11
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/23
 description JACK C-12
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/24
 description JACK S-07
 switchport access vlan 999
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/25
 description EP-JUMP01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/26
 description EP-BACKUP01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/27
 description EP-FILES01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/28
 description EP-PAYGW01
 switchport access vlan 120
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/29
 description EP-PAYDB01
 switchport access vlan 120
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/30
 description SENSOR S110
 switchport access vlan 110
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/31
 description SENSOR S120
 switchport access vlan 120
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/32
 description SENSOR S130
 switchport access vlan 130
 switchport mode access
 spanning-tree portfast
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan70
 description cctv gw (pre-firewall)
 ip address 10.40.70.2 255.255.255.0
!
interface Vlan130
 description bar gw (pre-firewall)
 ip address 10.40.130.2 255.255.255.0
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard VTY-IN
 10 permit 10.40.50.5
!
line vty 0 4
 access-class VTY-IN in vrf-also
 transport input ssh
!
end

EP-CORE01#show ip route
Codes: L - local, C - connected, S - static

Gateway of last resort is not set

      10.0.0.0/8 is variably subnetted, 4 subnets, 2 masks
C        10.40.70.0/24 is directly connected, Vlan70
L        10.40.70.2/32 is directly connected, Vlan70
C        10.40.130.0/24 is directly connected, Vlan130
L        10.40.130.2/32 is directly connected, Vlan130

EP-CORE01#show interfaces vlan 130
Vlan130 is up, line protocol is up , Autostate Enabled
  Hardware is Ethernet SVI, address is 706b.b95e.20c7 (bia 706b.b95e.20c7)
  Description: bar gw (pre-firewall)
  Internet address is 10.40.130.2/24
  5 minute input rate 0 bits/sec, 0 packets/sec
  5 minute output rate 0 bits/sec, 0 packets/sec

EP-CORE01#show interfaces status | include 999
Gi2/0/14   JACK B-14 plant ro  notconnect   999
Gi2/0/15   JACK B-15 plant ro  notconnect   999
Gi2/0/20   JACK A-19           notconnect   999
Gi2/0/21   JACK A-20           notconnect   999
Gi2/0/22   JACK C-11           notconnect   999
Gi2/0/23   JACK C-12           notconnect   999
Gi2/0/24   JACK S-07           notconnect   999

EP-CORE01#
```

## 08\_field\_notes\_walsh.docx

[Open the file](inputs/08_field_notes_walsh.docx) · Word document, 37 KB

#### Field notes, Eckington Playhouse segmentation test

Chidi Walsh. Job EPH-2026-11. Nights of 30 November to 3 December 2026, collection 5 December.

##### Set-up

One laptop for every run, Linux. Plugged into a wall jack on the network being tested, or joined to its Wi-Fi. Address by DHCP unless noted, default gateway as handed out. Same script each time: ping own gateway, then ping, TCP 1-65535 and the UDP list at each target host.

Three sensors, one in each card network: S110 box office, S120 payment, S130 concessions. Each records the packets that arrive in its network from another network. It does not record replies going out, or traffic that stays inside.

Clocks, checked 30 Nov 18:20. Laptop and firewall agree to the second, local time. Sensors log in UTC. S120 and S130 good. S110 runs 11 minutes slow and I could not set it, so left it.

Firewall log is the analyzer export, rolled up into five-minute lines per source, destination and policy. Covers 30 Nov 18:00 to 5 Dec 09:00.

| Run | From                  | Where I plugged in            | Start (local)    |
|-----|-----------------------|-------------------------------|------------------|
| R01 | Administration office | Jack A-07                     | Mon 30 Nov 22:34 |
| R02 | Donor call room       | Jack C-03                     | Tue 1 Dec 00:08  |
| R03 | Staff Wi-Fi           | Green room                    | Tue 1 Dec 22:21  |
| R04 | Guest Wi-Fi           | Lobby, by the front doors     | Tue 1 Dec 23:49  |
| R05 | Building management   | Plant room, jack B-14         | Wed 2 Dec 01:20  |
| R06 | Stage and lighting    | Stage spare port              | Wed 2 Dec 22:27  |
| R07 | CCTV and doors        | Spare port in the camera rack | Thu 3 Dec 00:02  |
| R08 | Rehearsal annex       | Annex office jack             | Thu 3 Dec 19:16  |
| R09 | Printers              | Jack D-02                     | Thu 3 Dec 22:18  |
| R10 | Administration office | Jack A-07                     | Thu 3 Dec 23:51  |

##### Monday night

R01 lit up everywhere. Ravi says he put a rule in for my laptop so I would not be held up. Asked him to take it out, will run the office again.

R02 done. S130 was unplugged by the bar cleaner and back on the power at 01:41. Last thing in it before that is 00:45.

##### Tuesday night

R03 and R04 no trouble. Guest portal wants an email address, then you are on.

R05: no DHCP down there, so I set 10.40.60.250 by hand from the register, gateway .1. Link light on. Nothing came back from any target. Home 02:50.

##### Wednesday night

R06, R07 done. House was dark, crew gone by ten.

##### Thursday

Annex first, while it was empty. The caretaker locks up at 20:15 and gave me a minute or two over.

Back at the house for R09, then the office again (R10). Box office and payment servers done. Alarm company needed the building at 00:30, so stopped there.

##### Saturday 5 December

09:00, collected the firewall and switch configs and the firewall log with Ravi. Pulled the sensors. Nothing analysed yet. On leave from Monday, no signal.

## 09\_change\_log\_2026.xlsx

[Open the file](inputs/09_change_log_2026.xlsx) · Excel workbook, 6 KB

**Sheet: 2026**

| Change | Made (local) | System | What | By | Approved | Status |
|---|---|---|---|---|---|---|
| CR-2026-006 | 2026-01-14 10:20 | EP-FW01 | Firmware to 7.4.7 | R. Sandoval | D. Martin | Done |
| CR-2026-019 | 2026-02-25 09:05 | EP-FILES01 | Disk added to file server | R. Sandoval | D. Martin | Done |
| CR-2026-027 | 2026-03-18 11:40 | EP-PAYGW01 | Gateway vendor update 5.2 | Vendor | D. Martin | Done |
| CR-2026-041 | 2026-05-06 15:10 | EP-FW01 | Policy 26 added. Call room supervisor needs remote desktop to JUMP01 for the donor export | R. Sandoval | J. Olson | Done |
| CR-2026-048 | 2026-05-29 14:00 | EP-FW01 | Policy 31 added for call room ticket lookup. Reported not working 06-03, parked | R. Sandoval | J. Olson | Open |
| CR-2026-055 | 2026-06-17 10:30 | EP-CORE01 | Replaced failed power supply, switch member 2 | R. Sandoval | D. Martin | Done |
| CR-2026-063 | 2026-07-22 09:30 | EP-FW01 | Firmware to 7.4.8 | R. Sandoval | D. Martin | Done |
| CR-2026-072 | 2026-08-27 16:45 | EP-FW01 | Policy 41 added. New door scanners sync to TIX01 over staff Wi-Fi | R. Sandoval | J. Olson | Done |
| CR-2026-078 | 2026-09-10 13:15 | Wi-Fi | Guest SSID rebuilt after controller move. Access points hand out guest addresses and translate guests to their own address. VLAN 30 removed from firewall and switch | R. Sandoval | J. Olson | Done |
| CR-2026-081 | 2026-09-30 12:00 | EP-FW01 | Policy 52 and schedule SHOW-NIGHTS for annex door sales | R. Sandoval | D. Martin | Done |
| CR-2026-088 | 2026-10-13 10:15 | CCTV | Fourth camera fitted over the bar by the installer, ceiling jack B-31. Recorder picks it up, picture confirmed. No firewall change needed | Installer | J. Olson | Done |
| CR-2026-096 | 2026-11-04 15:30 | EP-FW01 | Policy 36 disabled, not needed | R. Sandoval | D. Martin | Done |
| CR-2026-103 | 2026-11-19 16:10 | EP-CORE01 | Unused wall jacks moved to VLAN 999 | R. Sandoval | J. Olson | Done |
| CR-2026-109 | 2026-11-30 16:40 | EP-FW01 | Policy 99 TEMP-PENTEST at top of list: tester laptop 10.40.10.187 to box office, payment, concessions, management, all services. So he is not held up | R. Sandoval | R. Sandoval | Done |
| CR-2026-113 | 2026-12-02 14:10 | EP-FW01 | Policy 99 removed at tester request | R. Sandoval | R. Sandoval | Done |
| CR-2026-118 | 2026-12-04 15:20 | EP-FW01 | Policy 47 added. Menu screens load pages from BARBO, needed for tonight | R. Sandoval | J. Olson | Done |

## 10\_2025\_segmentation\_letter.pdf

[Open the file](inputs/10_2025_segmentation_letter.pdf) · PDF, 2 KB

```
Capstone Network Services   Ref 25-1187
Page 1
Capstone Network Services
Silver Spring, MD
12 December 2025
Danielle Martin
Director of Finance and Operations
Eckington Playhouse, Washington, DC
Segmentation test, 9 to 11 December 2025
Dear Danielle,
We tested the separation between your nine non-card networks and your three card networks (box office,
payment servers, concessions). From a laptop on each non-card network we ran a TCP port scan of two
hosts on each card network.
Result: pass. No open ports were found on any card network host from any of the nine networks. We
confirm that segmentation is effective and that the nine networks listed below may be treated as out of
scope.
Administration office; Donor call room; Staff Wi-Fi; Guest Wi-Fi; Stage and lighting; Building management;
CCTV and doors; Printers; Rehearsal annex.
The finance PC at 10.40.10.21 was switched off at the time of the test and was left out at your request.
Yours sincerely,
Richard Larson
Senior Network Consultant
```
