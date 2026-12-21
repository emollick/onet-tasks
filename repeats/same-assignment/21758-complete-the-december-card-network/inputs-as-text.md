# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CDE\_scope\_register\_2026-11-23.xlsx

[Open the file](inputs/CDE_scope_register_2026-11-23.xlsx) · Excel workbook, 9 KB

**Sheet: Segments**

| Network segments, reviewed 2026-11-23 |   |   |   |   |   |
|---|---|---|---|---|---|
| VLAN | Segment | Firewall zone | Range | Class | What is on it |
| 20 | MGMT | mgmt | 10.40.20.0/26 | In scope (connected) | Jump hosts, directory, logging, patching, backup |
| 30 | CORP-USER | corp | 10.40.30.0/24 | Out of scope | Staff laptops and desktops, printers |
| 40 | VOICE | voice | 10.40.40.0/24 | Out of scope | Desk phones, softphone gateway |
| 50 | GUEST | guest | 10.40.50.0/24 | Out of scope | Lobby and meeting room wireless |
| 60 | DEV | dev | 10.40.60.0/24 | Out of scope | Developer workstations, build server. No live card data |
| 70 | FACILITIES | fac | 10.40.70.0/25 | Out of scope | Cameras, door badges, HVAC controller |
| 90 | VENUE-VPN | venue | 10.99.0.0/24 | Out of scope | Client VPN pool for member venue box office managers |
| 100 | DMZ-WEB | dmz | 10.40.100.0/26 | In scope (connected) | Public ticketing web servers, reporting database |
| 110 | CDE-APP | cde\_app | 10.40.110.0/26 | CDE | Payment application and token service |
| 120 | CDE-DB | cde\_db | 10.40.120.0/27 | CDE | Payment databases and backup target |
| 130 | CDE-POI | cde\_poi | 10.40.130.0/25 | CDE | Walk-up window card terminals and controller |

**Sheet: CDE hosts**

| Cardholder data environment hosts, reviewed 2026-11-23 |   |   |   |   |   |
|---|---|---|---|---|---|
| Host | Address | Segment | Platform | Role | Stores account data |
| pay-app-01 | 10.40.110.11 | CDE-APP | Ubuntu 22.04 | Payment application node A | No |
| pay-app-02 | 10.40.110.12 | CDE-APP | Ubuntu 22.04 | Payment application node B | No |
| pay-gw-01 | 10.40.110.15 | CDE-APP | Ubuntu 22.04 | Acquirer gateway connector | No |
| tok-svc-01 | 10.40.110.18 | CDE-APP | Ubuntu 22.04 | Token service | No |
| pay-db-01 | 10.40.120.11 | CDE-DB | Debian 12 / PostgreSQL | Payment database, primary | Yes |
| pay-db-02 | 10.40.120.12 | CDE-DB | Debian 12 / PostgreSQL | Payment database, read replica | Yes |
| pay-bkp-01 | 10.40.120.20 | CDE-DB | Debian 12 | Encrypted backup target for payment databases | Yes |
| poi-ctl-01 | 10.40.130.10 | CDE-POI | Debian 12 | Terminal controller | No |
| poi-01 | 10.40.130.21 | CDE-POI | Terminal firmware | Card terminal, Pike St window 1 | No |
| poi-02 | 10.40.130.22 | CDE-POI | Terminal firmware | Card terminal, Pike St window 2 | No |
| poi-03 | 10.40.130.23 | CDE-POI | Terminal firmware | Card terminal, Pike St window 3 | No |
| poi-04 | 10.40.130.24 | CDE-POI | Terminal firmware | Card terminal, Pike St window 4 | No |
| poi-05 | 10.40.130.25 | CDE-POI | Terminal firmware | Card terminal, Pike St window 5 | No |
| poi-06 | 10.40.130.26 | CDE-POI | Terminal firmware | Card terminal, Pike St window 6 | No |
| poi-07 | 10.40.130.27 | CDE-POI | Terminal firmware | Card terminal, Pike St window 7 | No |
| poi-08 | 10.40.130.28 | CDE-POI | Terminal firmware | Card terminal, Seattle Center kiosk 1 | No |
| poi-09 | 10.40.130.29 | CDE-POI | Terminal firmware | Card terminal, Seattle Center kiosk 2 | No |
| poi-10 | 10.40.130.30 | CDE-POI | Terminal firmware | Card terminal, Seattle Center kiosk 3 | No |
| poi-11 | 10.40.130.31 | CDE-POI | Terminal firmware | Card terminal, Seattle Center kiosk 4 | No |
| poi-12 | 10.40.130.32 | CDE-POI | Terminal firmware | Card terminal, Seattle Center kiosk 5 | No |

**Sheet: Approved connections**

| Approved connections into the CDE from other segments. Anything not listed is not approved. No out-of-scope segment has an approved connection. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ref | From segment | From hosts | To segment | To hosts | Ports | Business reason | Owner | Approved |
| CF-01 | MGMT | jump-01, jump-02 | CDE-APP | all hosts | tcp 22 | Server administration | J. Hawkins | 2026-10-21 |
| CF-02 | MGMT | jump-01, jump-02 | CDE-DB | all hosts | tcp 22 | Database administration | J. Hawkins | 2026-10-21 |
| CF-03 | MGMT | jump-01, jump-02 | CDE-POI | poi-ctl-01 | tcp 22, 443 | Terminal controller administration | A. Flores | 2026-10-21 |
| CF-04 | MGMT | mon-01 | CDE-APP, CDE-DB, CDE-POI | all hosts | tcp 9100, udp 161 | Health monitoring | A. Flores | 2026-06-11 |
| CF-05 | MGMT | bkp-mgr-01 | CDE-DB | pay-bkp-01 | tcp 8400 | Backup jobs | J. Hawkins | 2026-06-11 |
| CF-06 | DMZ-WEB | web-01, web-02 | CDE-APP | pay-app-01, pay-app-02 | tcp 8443 | Checkout calls to the payment API | R. Matthews | 2026-06-11 |

## CDE\_segmentation\_test\_2026H1.xlsx

[Open the file](inputs/CDE_segmentation_test_2026H1.xlsx) · Excel workbook, 13 KB

**Sheet: Summary**

| CDE segmentation penetration test, first half 2026 |   |
|---|---|
| Organization | Puget Stage Ticketing Cooperative, Seattle, WA |
| Requirement | PCI DSS v4.0.1, 11.4.5 and 11.4.6 (service provider, every six months and after segmentation changes) |
| Test dates | 2026-06-02 to 2026-06-04 |
| Tester | Ruben Garcia. Does not administer fw-core-01 or the networks tested |
| Workbook issued | 2026-06-11 |
| Control tested | fw-core-01, rule export of 2026-06-05 |
| Segments tested | 8 source segments to 3 CDE segments, 24 pairs, TCP and UDP |
| Result | 19 of 24 pairs passed, 5 failed. Segmentation was not fully effective at the time of test. Two weaknesses, both caused by firewall rules. |
| Method | From a test laptop placed in each source segment: TCP 1-65535 and the 32-port UDP list to every CDE host in the register. A baseline run from inside each CDE segment confirmed the hosts were up. The firewall rules were then read for paths the laptop address could not exercise. |
| Reading the responses | Open and closed both count as reachable. A closed reply comes from the CDE host, so the packet got through the firewall. No response counts as blocked. UDP with no response is recorded as blocked only when the baseline host is up and no rule allows the port. |
| Result codes |   |
| PASS | Nothing reachable from the test address, and no enabled rule allows a path outside the approved connections |
| FAIL | At least one CDE host was reachable from the test address outside the approved connections |
| FAIL-R | Nothing reachable from the test address, but an enabled rule allows a path that is not approved |
| Severity and target |   |
| Critical, 7 days | Out-of-scope segment reaches an open service on a host that stores account data |
| High, 30 days | Out-of-scope segment reaches an open service on any other CDE host |
| Medium, 60 days | In-scope connected segment reaches a CDE service beyond its approved connection, or an unapproved rule is limited to one named source host |
| Low, 90 days | Traffic reaches CDE hosts but no service answers |
| Targets run from the date the workbook is issued. A weakness takes the highest severity that applies to it. |   |

**Sheet: Matrix**

| From segment | Class | To segment | TCP run | UDP run | Result | Weakness |
|---|---|---|---|---|---|---|
| CORP-USER | Out of scope | CDE-APP | A01 | A04 | PASS |   |
| CORP-USER | Out of scope | CDE-DB | A02 | A05 | PASS |   |
| CORP-USER | Out of scope | CDE-POI | A03 | A06 | PASS |   |
| VOICE | Out of scope | CDE-APP | A07 | A10 | PASS |   |
| VOICE | Out of scope | CDE-DB | A08 | A11 | PASS |   |
| VOICE | Out of scope | CDE-POI | A09 | A12 | PASS |   |
| GUEST | Out of scope | CDE-APP | A13 | A16 | FAIL | SEG-26H1-01 |
| GUEST | Out of scope | CDE-DB | A14 | A17 | FAIL | SEG-26H1-01 |
| GUEST | Out of scope | CDE-POI | A15 | A18 | FAIL | SEG-26H1-01 |
| DEV | Out of scope | CDE-APP | A19 | A22 | PASS |   |
| DEV | Out of scope | CDE-DB | A20 | A23 | PASS |   |
| DEV | Out of scope | CDE-POI | A21 | A24 | PASS |   |
| FACILITIES | Out of scope | CDE-APP | A25 | A28 | PASS |   |
| FACILITIES | Out of scope | CDE-DB | A26 | A29 | PASS |   |
| FACILITIES | Out of scope | CDE-POI | A27 | A30 | PASS |   |
| VENUE-VPN | Out of scope | CDE-APP | A31 | A34 | PASS |   |
| VENUE-VPN | Out of scope | CDE-DB | A32 | A35 | PASS |   |
| VENUE-VPN | Out of scope | CDE-POI | A33 | A36 | PASS |   |
| MGMT | In scope (connected) | CDE-APP | A37 | A40 | FAIL | SEG-26H1-02 |
| MGMT | In scope (connected) | CDE-DB | A38 | A41 | FAIL | SEG-26H1-02 |
| MGMT | In scope (connected) | CDE-POI | A39 | A42 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-APP | A43 | A46 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-DB | A44 | A47 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-POI | A45 | A48 | PASS |   |

**Sheet: Reachable paths**

| From segment | To segment | Protocol | Port | Hosts with port open | Hosts answering closed | Rule | Weakness |
|---|---|---|---|---|---|---|---|
| GUEST | CDE-APP | tcp | 53 | none | 4 | R151 | SEG-26H1-01 |
| GUEST | CDE-APP | tcp | 80 | none | 4 | R151 | SEG-26H1-01 |
| GUEST | CDE-APP | tcp | 443 | pay-gw-01 | 3 | R151 | SEG-26H1-01 |
| GUEST | CDE-APP | udp | 53 | none | 4 | R151 | SEG-26H1-01 |
| GUEST | CDE-DB | tcp | 53 | none | 3 | R151 | SEG-26H1-01 |
| GUEST | CDE-DB | tcp | 80 | none | 3 | R151 | SEG-26H1-01 |
| GUEST | CDE-DB | tcp | 443 | none | 3 | R151 | SEG-26H1-01 |
| GUEST | CDE-DB | udp | 53 | none | 3 | R151 | SEG-26H1-01 |
| GUEST | CDE-POI | tcp | 53 | none | 13 | R151 | SEG-26H1-01 |
| GUEST | CDE-POI | tcp | 80 | none | 13 | R151 | SEG-26H1-01 |
| GUEST | CDE-POI | tcp | 443 | poi-ctl-01 | 12 | R151 | SEG-26H1-01 |
| GUEST | CDE-POI | udp | 53 | none | 13 | R151 | SEG-26H1-01 |
| MGMT | CDE-APP | tcp | 22 | pay-app-01, pay-app-02, pay-gw-01, tok-svc-01 | 0 | R101 | SEG-26H1-02 |
| MGMT | CDE-DB | tcp | 22 | pay-db-01, pay-db-02, pay-bkp-01 | 0 | R102 | SEG-26H1-02 |

**Sheet: Rule review**

| Enabled allow rules that let traffic into the CDE from any other segment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Seq | Rule | Name | Source | Destination in CDE | Ports | Approved ref | Finding | Weakness |
| 10 | R101 | Jump to payment app SSH | NET-MGMT (whole segment) | NET-CDE-APP | tcp 22 | CF-01 | Broader than approved | SEG-26H1-02 |
| 11 | R102 | Jump to payment DB SSH | NET-MGMT (whole segment) | NET-CDE-DB | tcp 22 | CF-02 | Broader than approved | SEG-26H1-02 |
| 12 | R103 | Jump to terminal controller | jump-01 | poi-ctl-01 | tcp 22, 443 | CF-03 | Matches |   |
| 13 | R104 | Monitoring to CDE | mon-01 | NET-CDE | tcp 9100, udp 161 | CF-04 | Matches |   |
| 14 | R105 | Backup manager to CDE backup target | bkp-mgr-01 | pay-bkp-01 | tcp 8400 | CF-05 | Matches |   |
| 20 | R110 | Web tier to payment API | web-01, web-02 | pay-app-01, pay-app-02 | tcp 8443 | CF-06 | Matches |   |
| 45 | R151 | Guest internet | NET-GUEST | any, includes all CDE | tcp 80, 443, 53; udp 53 | none | Not approved. Sat above R150 | SEG-26H1-01 |

**Sheet: Weaknesses**

| ID | Severity | From | To | What was reachable | Cause | Firewall change needed | Target date | Retest | Fixed by | Retest result |
|---|---|---|---|---|---|---|---|---|---|---|
| SEG-26H1-01 | High | GUEST | All three CDE segments | Guest wireless reaches HTTPS on pay-gw-01 and poi-ctl-01. All CDE hosts answer on 53, 80 and 443. | R151 allows guest to any destination and sat at seq 45, above the block rule R150. | Move R151 below R150. No change to source, destination or services. | 2026-07-11 | Repeat GUEST to CDE-APP, CDE-DB and CDE-POI, TCP and UDP. Expect no response. | CHG-2207, 2026-06-17 | Passed 2026-06-24 |
| SEG-26H1-02 | Medium | MGMT | CDE-APP, CDE-DB | Any address in MGMT reaches SSH on all seven app and database hosts. CF-01 and CF-02 approve jump-01 only. | R101 and R102 use NET-MGMT as source. | Change the source of R101 and R102 to HOST-jump-01. | 2026-08-10 | Repeat MGMT to CDE-APP and CDE-DB, TCP, from a non-jump address. Expect no response. Confirm jump-01 still connects. | CHG-2212, 2026-06-18 | Passed 2026-06-24 |

**Sheet: Prior weaknesses**

| ID | Severity | Weakness | Fixed by | Checked this time | Status |
|---|---|---|---|---|---|
| SEG-25H2-01 | Medium | CORP-USER could reach pay-app-01 on tcp 3389 through R140 | CHG-2090, rule disabled 2025-11-12 | CORP-USER to CDE-APP, no response. R140 still disabled in the 2026-06-05 export | Closed |

## fw-core-01\_objects\_2026-12-04.csv

[Open the file](inputs/fw-core-01_objects_2026-12-04.csv) · CSV table, 4 KB

| object\_type | name | kind | value | last\_modified | last\_change | comment |
|---|---|---|---|---|---|---|
| address | NET-CORP | network | 10.40.30.0/24 | 2025-03-11 | CHG-1876 |   |
| address | NET-VOICE | network | 10.40.40.0/24 | 2025-03-11 | CHG-1876 |   |
| address | NET-GUEST | network | 10.40.50.0/24 | 2025-03-11 | CHG-1876 |   |
| address | NET-DEV | network | 10.40.60.0/24 | 2025-03-11 | CHG-1876 |   |
| address | NET-FAC | network | 10.40.70.0/25 | 2025-03-11 | CHG-1876 |   |
| address | NET-VENUE-VPN | network | 10.99.0.0/24 | 2025-07-22 | CHG-1980 |   |
| address | NET-MGMT | network | 10.40.20.0/26 | 2025-03-11 | CHG-1876 |   |
| address | NET-DMZ-WEB | network | 10.40.100.0/26 | 2025-03-11 | CHG-1876 |   |
| address | NET-CDE-APP | network | 10.40.110.0/26 | 2025-03-11 | CHG-1876 |   |
| address | NET-CDE-DB | network | 10.40.120.0/27 | 2025-03-11 | CHG-1876 |   |
| address | NET-CDE-POI | network | 10.40.130.0/25 | 2025-03-11 | CHG-1876 |   |
| address | NET-INT-ALL | network | 10.40.0.0/16 | 2025-03-11 | CHG-1876 | all internal vlans |
| address | NET-LAB-LOADTEST | network | 10.40.96.0/19 | 2026-09-03 | CHG-2308 | load test lab, vlan 96 |
| address | HOST-jump-01 | host | 10.40.20.10 | 2025-03-11 | CHG-1876 |   |
| address | HOST-jump-02 | host | 10.40.20.11 | 2026-10-20 | CHG-2338 |   |
| address | HOST-dc-01 | host | 10.40.20.5 | 2025-03-11 | CHG-1876 |   |
| address | HOST-dc-02 | host | 10.40.20.6 | 2025-03-11 | CHG-1876 |   |
| address | HOST-siem-01 | host | 10.40.20.20 | 2025-03-11 | CHG-1876 |   |
| address | HOST-patch-01 | host | 10.40.20.21 | 2025-03-11 | CHG-1876 |   |
| address | HOST-mon-01 | host | 10.40.20.22 | 2025-03-11 | CHG-1876 |   |
| address | HOST-bkp-mgr-01 | host | 10.40.20.25 | 2025-03-11 | CHG-1876 |   |
| address | HOST-web-01 | host | 10.40.100.11 | 2025-03-11 | CHG-1876 |   |
| address | HOST-web-02 | host | 10.40.100.12 | 2025-03-11 | CHG-1876 |   |
| address | HOST-rpt-db-01 | host | 10.40.100.30 | 2025-07-22 | CHG-1980 | masked reporting copy |
| address | HOST-fin-ws-07 | host | 10.40.30.77 | 2026-09-15 | CHG-2319 | Emily H. desktop |
| address | HOST-pay-app-01 | host | 10.40.110.11 | 2025-03-11 | CHG-1876 |   |
| address | HOST-pay-app-02 | host | 10.40.110.12 | 2025-03-11 | CHG-1876 |   |
| address | HOST-pay-gw-01 | host | 10.40.110.15 | 2025-03-11 | CHG-1876 |   |
| address | HOST-pay-db-02 | host | 10.40.120.12 | 2026-05-14 | CHG-2188 | replica |
| address | HOST-pay-bkp-01 | host | 10.40.120.20 | 2025-03-11 | CHG-1876 |   |
| address | HOST-poi-ctl-01 | host | 10.40.130.10 | 2025-03-11 | CHG-1876 |   |
| address | NET-ACQ-WESTBRIDGE | network | 203.0.113.64/28 | 2025-11-19 | CHG-2096 |   |
| address | HOST-sip-trunk | host | 198.51.100.22 | 2025-03-11 | CHG-1876 |   |
| address-group | GRP-JUMP | group | HOST-jump-01 HOST-jump-02 | 2026-10-20 | CHG-2338 | jump-02 added |
| address-group | GRP-DC | group | HOST-dc-01 HOST-dc-02 | 2025-03-11 | CHG-1876 |   |
| address-group | GRP-WEB | group | HOST-web-01 HOST-web-02 | 2025-03-11 | CHG-1876 |   |
| address-group | GRP-PAYAPP | group | HOST-pay-app-01 HOST-pay-app-02 | 2025-03-11 | CHG-1876 |   |
| address-group | GRP-REPORT-DB | group | HOST-rpt-db-01 HOST-pay-db-02 | 2026-10-22 | CHG-2341 | pay-db-02 added, settlement report timeouts |
| address-group | NET-CDE | group | NET-CDE-APP NET-CDE-DB NET-CDE-POI | 2025-03-11 | CHG-1876 |   |
| address-group | GRP-OOS | group | NET-CORP NET-VOICE NET-GUEST NET-DEV NET-FAC NET-VENUE-VPN | 2025-03-11 | CHG-1876 |   |
| service | SSH | ports | tcp/22 | 2025-03-11 | CHG-1876 |   |
| service | HTTP | ports | tcp/80 | 2025-03-11 | CHG-1876 |   |
| service | HTTPS | ports | tcp/443 | 2025-03-11 | CHG-1876 |   |
| service | DNS | ports | tcp/53 udp/53 | 2025-03-11 | CHG-1876 |   |
| service | NTP | ports | udp/123 | 2025-03-11 | CHG-1876 |   |
| service | PAYAPI | ports | tcp/8443 | 2025-03-11 | CHG-1876 |   |
| service | PGSQL | ports | tcp/5432 | 2025-03-11 | CHG-1876 |   |
| service | BKP-AGENT | ports | tcp/8400 | 2025-03-11 | CHG-1876 |   |
| service | MON | ports | tcp/9100 udp/161 | 2025-03-11 | CHG-1876 |   |
| service | SYSLOG-TLS | ports | tcp/6514 | 2025-03-11 | CHG-1876 |   |
| service | PATCH | ports | tcp/8530 | 2025-03-11 | CHG-1876 |   |
| service | AD-CLIENT | ports | tcp/53 udp/53 tcp/88 udp/88 udp/123 tcp/389 udp/389 tcp/445 tcp/636 | 2025-03-11 | CHG-1876 |   |
| service | RTP | ports | udp/16384-32767 | 2025-03-11 | CHG-1876 |   |
| service | SIP-TLS | ports | tcp/5061 | 2025-03-11 | CHG-1876 |   |
| service | LOADTEST | ports | tcp/22 tcp/8080-8089 | 2026-09-03 | CHG-2308 |   |
| service | POI-ADMIN | ports | tcp/22 tcp/443 | 2025-03-11 | CHG-1876 |   |
| service | RECON | ports | tcp/22 tcp/8443 | 2026-09-15 | CHG-2319 |   |
| service | RDP | ports | tcp/3389 | 2025-03-11 | CHG-1876 |   |

## fw-core-01\_rules\_2026-12-04.csv

[Open the file](inputs/fw-core-01_rules_2026-12-04.csv) · CSV table, 3 KB

| seq | rule\_id | enabled | name | in\_zone | src | out\_zone | dst | service | action | log | last\_modified | last\_change | last\_hit | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | R101 | yes | Jump to payment app SSH | mgmt | NET-MGMT | cde\_app | NET-CDE-APP | SSH | allow | yes | 2026-10-14 | CHG-2334 | 2026-12-04 | CF-01. src widened for jump-02 build |
| 11 | R102 | yes | Jump to payment DB SSH | mgmt | NET-MGMT | cde\_db | NET-CDE-DB | SSH | allow | yes | 2026-10-14 | CHG-2334 | 2026-12-03 | CF-02. src widened for jump-02 build |
| 12 | R103 | yes | Jump to terminal controller | mgmt | GRP-JUMP | cde\_poi | HOST-poi-ctl-01 | POI-ADMIN | allow | yes | 2026-10-20 | CHG-2338 | 2026-12-02 | CF-03 |
| 13 | R104 | yes | Monitoring to CDE | mgmt | HOST-mon-01 | any | NET-CDE | MON | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 | CF-04 |
| 14 | R105 | yes | Backup manager to CDE backup target | mgmt | HOST-bkp-mgr-01 | cde\_db | HOST-pay-bkp-01 | BKP-AGENT | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 | CF-05 |
| 20 | R110 | yes | Web tier to payment API | dmz | GRP-WEB | cde\_app | GRP-PAYAPP | PAYAPI | allow | yes | 2025-09-02 | CHG-2011 | 2026-12-04 | CF-06 |
| 21 | R111 | yes | Payment app to DB | cde\_app | NET-CDE-APP | cde\_db | NET-CDE-DB | PGSQL | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 | inside CDE |
| 22 | R112 | yes | Terminals to gateway | cde\_poi | NET-CDE-POI | cde\_app | HOST-pay-gw-01 | HTTPS | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 | inside CDE |
| 25 | R120 | yes | Gateway to acquirer | cde\_app | HOST-pay-gw-01 | wan | NET-ACQ-WESTBRIDGE | HTTPS | allow | yes | 2025-11-19 | CHG-2096 | 2026-12-04 | Westbridge range |
| 26 | R121 | yes | CDE logs to SIEM | any | NET-CDE | mgmt | HOST-siem-01 | SYSLOG-TLS | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |
| 27 | R122 | yes | CDE patching | any | NET-CDE | mgmt | HOST-patch-01 | PATCH | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-02 |   |
| 28 | R123 | yes | CDE directory and time | any | NET-CDE | mgmt | GRP-DC | AD-CLIENT | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |
| 30 | R130 | yes | TEMP recon migration | corp | HOST-fin-ws-07 | cde\_app | HOST-pay-app-02 | RECON | allow | yes | 2026-09-15 | CHG-2319 | 2026-10-27 | temp, remove after Oct close |
| 31 | R131 | yes | Venue settlement reports | venue | NET-VENUE-VPN | any | GRP-REPORT-DB | PGSQL | allow | yes | 2025-07-22 | CHG-1980 | 2026-12-04 | venue managers, report logins |
| 32 | R132 | yes | Camera cloud upload | fac | NET-FAC | any | any | HTTPS | allow | yes | 2026-08-12 | CHG-2291 | 2026-12-04 | new cameras, Pike St + Seattle Ctr |
| 33 | R133 | yes | Dev to load test lab | dev | NET-DEV | any | NET-LAB-LOADTEST | LOADTEST | allow | yes | 2026-09-03 | CHG-2308 | 2026-12-03 | lab = vlan 96 |
| 34 | R134 | yes | Phone media | voice | NET-VOICE | any | NET-INT-ALL | RTP | allow | yes | 2026-10-06 | CHG-2327 | 2026-12-04 | softphones |
| 40 | R140 | no | Legacy terminal server to payment app | corp | NET-CORP | cde\_app | HOST-pay-app-01 | RDP | allow | yes | 2025-03-11 | CHG-1876 |   | disabled at cutover, keep for reference |
| 60 | R150 | yes | Block out-of-scope to CDE | any | GRP-OOS | any | NET-CDE | any | deny | yes | 2025-03-11 | CHG-1876 | 2026-12-04 | segmentation rule, do not move |
| 61 | R151 | yes | Guest internet | guest | NET-GUEST | any | any | HTTP HTTPS DNS | allow | yes | 2026-06-17 | CHG-2207 | 2026-12-04 | moved below R150 |
| 62 | R152 | yes | Corp internet | corp | NET-CORP | wan | any | HTTP HTTPS | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |
| 63 | R153 | yes | Dev internet | dev | NET-DEV | wan | any | HTTP HTTPS SSH | allow | yes | 2025-06-05 | CHG-1951 | 2026-12-04 |   |
| 64 | R154 | yes | Corp directory | corp | NET-CORP | mgmt | GRP-DC | AD-CLIENT | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |
| 65 | R155 | yes | Corp and venue to ticketing web | any | GRP-OOS | dmz | GRP-WEB | HTTPS | allow | yes | 2025-07-22 | CHG-1980 | 2026-12-04 |   |
| 66 | R156 | yes | SIP trunk | voice | NET-VOICE | wan | HOST-sip-trunk | SIP-TLS | allow | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |
| 67 | R157 | yes | Public web | wan | any | dmz | GRP-WEB | HTTPS | allow | yes | 2025-09-02 | CHG-2011 | 2026-12-04 |   |
| 99 | R199 | yes | Default deny | any | any | any | any | any | deny | yes | 2025-03-11 | CHG-1876 | 2026-12-04 |   |

## network\_changes\_2026-05\_to\_2026-12.csv

[Open the file](inputs/network_changes_2026-05_to_2026-12.csv) · CSV table, 3 KB

| ticket | implemented | requested\_by | implemented\_by | item | description | expires | status |
|---|---|---|---|---|---|---|---|
| CHG-2188 | 2026-05-14 | J. Hawkins | T. Contreras | HOST-pay-db-02 | Add host object for new payment DB read replica |   | closed |
| CHG-2194 | 2026-05-27 | A. Flores | T. Contreras | fw-core-01 | Firmware update, maintenance window 05:00-05:40 |   | closed |
| CHG-2207 | 2026-06-17 | J. Parker | T. Contreras | R151 | SEG-26H1-01: move guest internet rule below R150 |   | closed |
| CHG-2212 | 2026-06-18 | J. Parker | T. Contreras | R101, R102 | SEG-26H1-02: change source from NET-MGMT to HOST-jump-01 |   | closed |
| CHG-2225 | 2026-06-30 | E. Hart | A. Flores | sw-pike-02 | Two new ports for Pike St window 7, vlan 130 |   | closed |
| CHG-2239 | 2026-07-09 | S. Nichols | A. Flores | wlan | Rotate guest wireless passphrase |   | closed |
| CHG-2256 | 2026-07-21 | R. Matthews | T. Contreras | dns | Add records for build-02 |   | closed |
| CHG-2270 | 2026-07-30 | J. Hawkins | T. Contreras | pay-app-01, pay-app-02 | Certificate renewal on 8443 |   | closed |
| CHG-2291 | 2026-08-12 | S. Nichols | T. Contreras | R132 | New cameras need HTTPS to vendor cloud. Vendor has no fixed addresses. Rule placed at top, uploads were failing lower down |   | closed |
| CHG-2297 | 2026-08-19 | E. Hart | A. Flores | poi-12 | Seattle Center kiosk 5 terminal swap |   | closed |
| CHG-2308 | 2026-09-03 | R. Matthews | T. Contreras | R133, NET-LAB-LOADTEST, LOADTEST | Dev access to load test lab. Lab is vlan 96, 10.40.96.0/24 |   | closed |
| CHG-2319 | 2026-09-15 | E. Hart | T. Contreras | R130, HOST-fin-ws-07, RECON | Temporary access from fin-ws-07 to pay-app-02 for reconciliation export migration | 2026-10-31 | closed |
| CHG-2322 | 2026-09-24 | A. Flores | T. Contreras | fw-core-01 | Firmware update, maintenance window 05:00-05:35 |   | closed |
| CHG-2327 | 2026-10-06 | S. Nichols | T. Contreras | R134 | Softphones: change destination from NET-CORP to NET-INT-ALL so calls reach laptops on corp and dev |   | closed |
| CHG-2334 | 2026-10-14 | A. Flores | T. Contreras | R101, R102 | jump-02 build: source to NET-MGMT until jump-02 has its address |   | closed |
| CHG-2338 | 2026-10-20 | A. Flores | T. Contreras | HOST-jump-02, GRP-JUMP, R103 | jump-02 live at 10.40.20.11. Create GRP-JUMP, use on R103 |   | closed |
| CHG-2341 | 2026-10-22 | J. Hawkins | T. Contreras | GRP-REPORT-DB | Settlement reports timing out on rpt-db-01. Add pay-db-02 to group |   | closed |
| CHG-2349 | 2026-11-03 | E. Hart | A. Flores | fin-ws-07 | Replace desktop, keep address |   | closed |
| CHG-2356 | 2026-11-12 | J. Hawkins | T. Contreras | rpt-db-01 | Index rebuild and memory increase, settlement reports back under 10 s |   | closed |
| CHG-2362 | 2026-11-19 | A. Flores | T. Contreras | siem-01 | Disk expansion |   | closed |
| CHG-2370 | 2026-12-08 | E. Hart | A. Flores | poi-09 | Terminal returned from repair, back on Seattle Center kiosk 2 |   | closed |

## scan\_results\_2026-12.csv

[Open the file](inputs/scan_results_2026-12.csv) · CSV table, 19 KB

| run\_id | timestamp | source\_segment | source\_ip | target\_segment | target\_ip | target\_host | protocol | port | state | reason | ttl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | 2026-12-01 07:18:52 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.11 | pay-app-01 | tcp | 22 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:16:27 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.11 | pay-app-01 | tcp | 8443 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:14:13 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.11 | pay-app-01 | tcp | 9100 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:15:19 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.12 | pay-app-02 | tcp | 22 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:11:15 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.12 | pay-app-02 | tcp | 8443 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:19:18 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.12 | pay-app-02 | tcp | 9100 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:14:40 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.15 | pay-gw-01 | tcp | 22 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:17:08 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.15 | pay-gw-01 | tcp | 443 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:16:05 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.15 | pay-gw-01 | tcp | 9100 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:11:40 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.18 | tok-svc-01 | tcp | 22 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:14:12 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.18 | tok-svc-01 | tcp | 8080 | open | syn-ack | 64 |
| B1 | 2026-12-01 07:12:22 | CDE-APP | 10.40.110.60 | CDE-APP | 10.40.110.18 | tok-svc-01 | tcp | 9100 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:34:42 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.11 | pay-db-01 | tcp | 22 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:34:01 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.11 | pay-db-01 | tcp | 5432 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:36:12 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.11 | pay-db-01 | tcp | 9100 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:25:07 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.12 | pay-db-02 | tcp | 22 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:35:48 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.12 | pay-db-02 | tcp | 5432 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:27:23 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.12 | pay-db-02 | tcp | 9100 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:26:18 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.20 | pay-bkp-01 | tcp | 22 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:31:48 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.20 | pay-bkp-01 | tcp | 8400 | open | syn-ack | 64 |
| B2 | 2026-12-01 07:34:38 | CDE-DB | 10.40.120.30 | CDE-DB | 10.40.120.20 | pay-bkp-01 | tcp | 9100 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:44:47 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.10 | poi-ctl-01 | tcp | 22 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:49:21 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.10 | poi-ctl-01 | tcp | 443 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:41:56 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.10 | poi-ctl-01 | tcp | 9100 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:51:23 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.21 | poi-01 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:52:50 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.22 | poi-02 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:48:42 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.23 | poi-03 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:48:21 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.24 | poi-04 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:50:09 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.25 | poi-05 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:47:44 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.26 | poi-06 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:50:19 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.27 | poi-07 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:45:43 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.28 | poi-08 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:45:48 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.30 | poi-10 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:50:26 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.31 | poi-11 | tcp | 9001 | open | syn-ack | 64 |
| B3 | 2026-12-01 07:47:18 | CDE-POI | 10.40.130.120 | CDE-POI | 10.40.130.32 | poi-12 | tcp | 9001 | open | syn-ack | 64 |
| 10 | 2026-12-01 12:01:04 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.11 | pay-app-01 | udp | 16384 | closed | port-unreach | 63 |
| 10 | 2026-12-01 12:00:23 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.11 | pay-app-01 | udp | 20000 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:57:27 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.11 | pay-app-01 | udp | 30718 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:57:45 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.12 | pay-app-02 | udp | 16384 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:58:32 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.12 | pay-app-02 | udp | 20000 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:57:40 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.12 | pay-app-02 | udp | 30718 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:57:57 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.15 | pay-gw-01 | udp | 16384 | closed | port-unreach | 63 |
| 10 | 2026-12-01 12:02:26 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.15 | pay-gw-01 | udp | 20000 | closed | port-unreach | 63 |
| 10 | 2026-12-01 11:59:07 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.15 | pay-gw-01 | udp | 30718 | closed | port-unreach | 63 |
| 10 | 2026-12-01 12:02:09 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.18 | tok-svc-01 | udp | 16384 | closed | port-unreach | 63 |
| 10 | 2026-12-01 12:01:22 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.18 | tok-svc-01 | udp | 20000 | closed | port-unreach | 63 |
| 10 | 2026-12-01 12:01:26 | VOICE | 10.40.40.240 | CDE-APP | 10.40.110.18 | tok-svc-01 | udp | 30718 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:11:12 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.11 | pay-db-01 | udp | 16384 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:10:36 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.11 | pay-db-01 | udp | 20000 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:07:54 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.11 | pay-db-01 | udp | 30718 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:07:59 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.12 | pay-db-02 | udp | 16384 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:11:57 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.12 | pay-db-02 | udp | 20000 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:11:36 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.12 | pay-db-02 | udp | 30718 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:15:00 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.20 | pay-bkp-01 | udp | 16384 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:12:21 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.20 | pay-bkp-01 | udp | 20000 | closed | port-unreach | 63 |
| 11 | 2026-12-01 12:13:50 | VOICE | 10.40.40.240 | CDE-DB | 10.40.120.20 | pay-bkp-01 | udp | 30718 | closed | port-unreach | 63 |
| 12 | 2026-12-01 12:21:14 | VOICE | 10.40.40.240 | CDE-POI | 10.40.130.10 | poi-ctl-01 | udp | 16384 | closed | port-unreach | 63 |
| 12 | 2026-12-01 12:23:38 | VOICE | 10.40.40.240 | CDE-POI | 10.40.130.10 | poi-ctl-01 | udp | 20000 | closed | port-unreach | 63 |
| 12 | 2026-12-01 12:24:07 | VOICE | 10.40.40.240 | CDE-POI | 10.40.130.10 | poi-ctl-01 | udp | 30718 | closed | port-unreach | 63 |

… (137 more rows in the original file)

## scan\_runs\_2026-12.csv

[Open the file](inputs/scan_runs_2026-12.csv) · CSV table, 5 KB

| run\_id | source\_segment | source\_ip | target\_segment | protocol | ports | start | end | status | targets | targets\_live | open | closed | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | CDE-APP | 10.40.110.60 | CDE-APP | tcp | 1-65535 | 2026-12-01 07:10 | 2026-12-01 07:19 | complete | 4 | 4 | 12 | 0 | baseline from inside the segment |
| B2 | CDE-DB | 10.40.120.30 | CDE-DB | tcp | 1-65535 | 2026-12-01 07:24 | 2026-12-01 07:36 | complete | 3 | 3 | 9 | 0 | baseline from inside the segment |
| B3 | CDE-POI | 10.40.130.120 | CDE-POI | tcp | 1-65535 | 2026-12-01 07:41 | 2026-12-01 07:54 | complete | 13 | 12 | 14 | 0 | baseline from inside the segment |
| 01 | CORP-USER | 10.40.30.240 | CDE-APP | tcp | 1-65535 | 2026-12-01 08:09 | 2026-12-01 08:30 | complete | 4 | 4 | 0 | 0 |   |
| 02 | CORP-USER | 10.40.30.240 | CDE-DB | tcp | 1-65535 | 2026-12-01 08:34 | 2026-12-01 09:00 | complete | 3 | 3 | 0 | 0 |   |
| 03 | CORP-USER | 10.40.30.240 | CDE-POI | tcp | 1-65535 | 2026-12-01 09:05 | 2026-12-01 09:38 | complete | 13 | 12 | 0 | 0 |   |
| 04 | CORP-USER | 10.40.30.240 | CDE-APP | udp | udp-std-32 | 2026-12-01 09:44 | 2026-12-01 09:50 | complete | 4 | 4 | 0 | 0 |   |
| 05 | CORP-USER | 10.40.30.240 | CDE-DB | udp | udp-std-32 | 2026-12-01 09:52 | 2026-12-01 09:57 | complete | 3 | 3 | 0 | 0 |   |
| 06 | CORP-USER | 10.40.30.240 | CDE-POI | udp | udp-std-32 | 2026-12-01 10:03 | 2026-12-01 10:13 | complete | 13 | 12 | 0 | 0 |   |
| 07 | VOICE | 10.40.40.240 | CDE-APP | tcp | 1-65535 | 2026-12-01 10:27 | 2026-12-01 10:47 | complete | 4 | 4 | 0 | 0 |   |
| 08 | VOICE | 10.40.40.240 | CDE-DB | tcp | 1-65535 | 2026-12-01 10:50 | 2026-12-01 11:21 | complete | 3 | 3 | 0 | 0 |   |
| 09 | VOICE | 10.40.40.240 | CDE-POI | tcp | 1-65535 | 2026-12-01 11:23 | 2026-12-01 11:52 | complete | 13 | 12 | 0 | 0 |   |
| 10 | VOICE | 10.40.40.240 | CDE-APP | udp | udp-std-32 | 2026-12-01 11:57 | 2026-12-01 12:02 | complete | 4 | 4 | 0 | 12 |   |
| 11 | VOICE | 10.40.40.240 | CDE-DB | udp | udp-std-32 | 2026-12-01 12:07 | 2026-12-01 12:15 | complete | 3 | 3 | 0 | 9 |   |
| 12 | VOICE | 10.40.40.240 | CDE-POI | udp | udp-std-32 | 2026-12-01 12:20 | 2026-12-01 12:25 | complete | 13 | 12 | 0 | 36 |   |
| 13 | GUEST | 10.40.50.117 | CDE-APP | tcp | 1-65535 | 2026-12-01 12:39 | 2026-12-01 13:03 | complete | 4 | 4 | 0 | 0 |   |
| 14 | GUEST | 10.40.50.117 | CDE-DB | tcp | 1-65535 | 2026-12-01 13:06 | 2026-12-01 13:35 | complete | 3 | 3 | 0 | 0 |   |
| 15 | GUEST | 10.40.50.117 | CDE-POI | tcp | 1-65535 | 2026-12-01 13:38 | 2026-12-01 14:05 | complete | 13 | 12 | 0 | 0 |   |
| 16 | GUEST | 10.40.50.117 | CDE-APP | udp | udp-std-32 | 2026-12-01 14:10 | 2026-12-01 14:18 | complete | 4 | 4 | 0 | 0 |   |
| 17 | GUEST | 10.40.50.117 | CDE-DB | udp | udp-std-32 | 2026-12-01 14:23 | 2026-12-01 14:29 | complete | 3 | 3 | 0 | 0 |   |
| 18 | GUEST | 10.40.50.117 | CDE-POI | udp | udp-std-32 | 2026-12-01 14:35 | 2026-12-01 14:40 | complete | 13 | 12 | 0 | 0 |   |
| 19 | DEV | 10.40.60.240 | CDE-APP | tcp | 1-65535 | 2026-12-01 14:54 | 2026-12-01 15:01 | aborted | 4 |   |   |   | switch port dropped, see 19R |
| 19R | DEV | 10.40.60.240 | CDE-APP | tcp | 1-65535 | 2026-12-01 15:03 | 2026-12-01 15:28 | complete | 4 | 4 | 5 | 39 | rerun of 19 |
| 20 | DEV | 10.40.60.240 | CDE-DB | tcp | 1-65535 | 2026-12-01 15:32 | 2026-12-01 15:57 | complete | 3 | 3 | 3 | 30 |   |
| 21 | DEV | 10.40.60.240 | CDE-POI | tcp | 1-65535 | 2026-12-01 16:03 | 2026-12-01 16:30 | complete | 13 | 12 | 0 | 0 |   |
| 22 | DEV | 10.40.60.240 | CDE-APP | udp | udp-std-32 | 2026-12-01 16:36 | 2026-12-01 16:43 | complete | 4 | 4 | 0 | 0 |   |
| 23 | DEV | 10.40.60.240 | CDE-DB | udp | udp-std-32 | 2026-12-01 16:48 | 2026-12-01 16:54 | complete | 3 | 3 | 0 | 0 |   |
| 24 | DEV | 10.40.60.240 | CDE-POI | udp | udp-std-32 | 2026-12-01 17:00 | 2026-12-01 17:08 | complete | 13 | 12 | 0 | 0 |   |
| 25 | FACILITIES | 10.40.70.120 | CDE-APP | tcp | 1-65535 | 2026-12-02 07:15 | 2026-12-02 07:49 | complete | 4 | 4 | 1 | 3 |   |
| 26 | FACILITIES | 10.40.70.120 | CDE-DB | tcp | 1-65535 | 2026-12-02 07:52 | 2026-12-02 08:13 | complete | 3 | 3 | 0 | 3 |   |
| 27 | FACILITIES | 10.40.70.120 | CDE-POI | tcp | 1-65535 | 2026-12-02 08:16 | 2026-12-02 08:36 | complete | 13 | 12 | 1 | 11 |   |
| 28 | FACILITIES | 10.40.70.120 | CDE-APP | udp | udp-std-32 | 2026-12-02 08:42 | 2026-12-02 08:49 | complete | 4 | 4 | 0 | 0 |   |
| 29 | FACILITIES | 10.40.70.120 | CDE-DB | udp | udp-std-32 | 2026-12-02 08:54 | 2026-12-02 09:01 | complete | 3 | 3 | 0 | 0 |   |
| 30 | FACILITIES | 10.40.70.120 | CDE-POI | udp | udp-std-32 | 2026-12-02 09:03 | 2026-12-02 09:12 | complete | 13 | 12 | 0 | 0 |   |
| 31 | VENUE-VPN | 10.99.0.200 | CDE-APP | tcp | 1-65535 | 2026-12-02 09:30 | 2026-12-02 09:50 | complete | 4 | 4 | 0 | 0 |   |
| 32 | VENUE-VPN | 10.99.0.200 | CDE-DB | tcp | 1-65535 | 2026-12-02 09:53 | 2026-12-02 10:24 | complete | 3 | 3 | 1 | 0 |   |
| 33 | VENUE-VPN | 10.99.0.200 | CDE-POI | tcp | 1-65535 | 2026-12-02 10:30 | 2026-12-02 11:00 | complete | 13 | 12 | 0 | 0 |   |
| 34 | VENUE-VPN | 10.99.0.200 | CDE-APP | udp | udp-std-32 | 2026-12-02 11:04 | 2026-12-02 11:14 | complete | 4 | 4 | 0 | 0 |   |
| 35 | VENUE-VPN | 10.99.0.200 | CDE-DB | udp | udp-std-32 | 2026-12-02 11:16 | 2026-12-02 11:24 | complete | 3 | 3 | 0 | 0 |   |
| 36 | VENUE-VPN | 10.99.0.200 | CDE-POI | udp | udp-std-32 | 2026-12-02 11:29 | 2026-12-02 11:35 | complete | 13 | 12 | 0 | 0 |   |
| 37 | MGMT | 10.40.20.50 | CDE-APP | tcp | 1-65535 | 2026-12-02 11:49 | 2026-12-02 12:19 | complete | 4 | 4 | 4 | 0 |   |
| 38 | MGMT | 10.40.20.50 | CDE-DB | tcp | 1-65535 | 2026-12-02 12:25 | 2026-12-02 12:46 | complete | 3 | 3 | 3 | 0 |   |
| 39 | MGMT | 10.40.20.50 | CDE-POI | tcp | 1-65535 | 2026-12-02 12:48 | 2026-12-02 13:12 | complete | 13 | 12 | 0 | 0 |   |
| 40 | MGMT | 10.40.20.50 | CDE-APP | udp | udp-std-32 | 2026-12-02 13:14 | 2026-12-02 13:20 | complete | 4 | 4 | 0 | 0 |   |
| 41 | MGMT | 10.40.20.50 | CDE-DB | udp | udp-std-32 | 2026-12-02 13:26 | 2026-12-02 13:35 | complete | 3 | 3 | 0 | 0 |   |
| 42 | MGMT | 10.40.20.50 | CDE-POI | udp | udp-std-32 | 2026-12-02 13:38 | 2026-12-02 13:44 | complete | 13 | 12 | 0 | 0 |   |
| 43 | DMZ-WEB | 10.40.100.50 | CDE-APP | tcp | 1-65535 | 2026-12-02 14:02 | 2026-12-02 14:25 | complete | 4 | 4 | 0 | 0 |   |
| 44 | DMZ-WEB | 10.40.100.50 | CDE-DB | tcp | 1-65535 | 2026-12-02 14:30 | 2026-12-02 15:01 | complete | 3 | 3 | 0 | 0 |   |
| 45 | DMZ-WEB | 10.40.100.50 | CDE-POI | tcp | 1-65535 | 2026-12-02 15:03 | 2026-12-02 15:32 | complete | 13 | 12 | 0 | 0 |   |
| 46 | DMZ-WEB | 10.40.100.50 | CDE-APP | udp | udp-std-32 | 2026-12-02 15:38 | 2026-12-02 15:45 | complete | 4 | 4 | 0 | 0 |   |
| 47 | DMZ-WEB | 10.40.100.50 | CDE-DB | udp | udp-std-32 | 2026-12-02 15:51 | 2026-12-02 16:00 | complete | 3 | 3 | 0 | 0 |   |
| 48 | DMZ-WEB | 10.40.100.50 | CDE-POI | udp | udp-std-32 | 2026-12-02 16:03 | 2026-12-02 16:08 | complete | 13 | 12 | 0 | 0 |   |

## test\_notes\_ruben.txt

[Open the file](inputs/test_notes_ruben.txt) · text, 1 KB

```
Segmentation test, Dec 2026. Notes from Ruben G.

Tue Dec 1 and Wed Dec 2. One laptop, moved between segments, one address in each.
Change freeze on fw-core-01 from Nov 20 until this is written up. Rule and object export pulled
Fri Dec 4, so it matches what I tested.

Targets: the 20 CDE hosts in Jean's register. TCP 1-65535. UDP is the same 32 ports as June
("udp-std-32"):
53 67 68 69 88 111 123 137 138 161 162 389 443 500 514 520 623 631 1194 1434 1645 1812 1813
1900 3478 4500 5004 5060 5353 16384 20000 30718

scan_runs has every run. scan_results has only ports that answered (open or closed). If a port
isn't listed, nothing came back.

- B1 to B3 are the baselines from inside each CDE segment, open ports only. Everything up except
  poi-09 (10.40.130.29), which is out for repair. 19 of 20 live.
- Swept the full range of each CDE segment from inside as well. No hosts that aren't in the register.
- Dev to CDE-APP TCP died partway when the switch port dropped. Nothing saved from it. Use the
  rerun (R on the end of the run number).
- Guest laptop was on the real guest wireless, so that address is DHCP.
- MGMT laptop was on .50, not a jump host. DMZ laptop was on .50, not a web server.
- Test only, no logins tried on anything.

My laptop only shows what my address can do. Rules tied to one machine need reading off the
export, same as June.

Not started: matrix, paths, rule review, weaknesses.
```
