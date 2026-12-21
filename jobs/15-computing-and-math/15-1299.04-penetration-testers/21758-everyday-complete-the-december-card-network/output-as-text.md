# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CDE\_segmentation\_test\_2026H2.xlsx

[Open the file](output/CDE_segmentation_test_2026H2.xlsx) · Excel workbook, 17 KB

**Sheet: Summary**

| CDE segmentation penetration test, second half 2026 |   |
|---|---|
| Organization | Puget Stage Ticketing Cooperative, Seattle, WA |
| Requirement | PCI DSS v4.0.1, 11.4.5 and 11.4.6 (service provider, every six months and after segmentation changes) |
| Test dates | 2026-12-01 to 2026-12-02 |
| Tester | Ruben Garcia ran the tests. Does not administer fw-core-01 or the networks tested. Results analyzed and written up by: \[name to be added\] |
| Workbook issued | 2026-12-14 |
| Control tested | fw-core-01, rule and object export of 2026-12-04 |
| Segments tested | 8 source segments to 3 CDE segments, 24 pairs, TCP and UDP |
| Result | 12 of 24 pairs passed, 12 failed (11 FAIL, 1 FAIL-R). Segmentation was not effective at the time of test. Six weaknesses: 2 Critical, 1 High, 2 Medium, 1 Low. All six come from firewall rules or objects changed since the June test. Of the two June weaknesses, SEG-26H1-01 stayed fixed and … |
| Method | From a test laptop placed in each source segment: TCP 1-65535 and the 32-port UDP list to every CDE host in the register. A baseline run from inside each CDE segment confirmed which hosts were up, and a sweep of each CDE range found no hosts missing from the register. The firewall rules were then … |
| Reading the responses | Open and closed both count as reachable. A closed reply comes from the CDE host, so the packet got through the firewall. No response counts as blocked. UDP with no response is recorded as blocked only when the baseline host is up and no rule allows the port. |
| Not covered | poi-09 (10.40.130.29) was out for repair, so 19 of 20 CDE hosts were tested and the CDE-POI results cover 12 of 13 hosts. It went back into service on 2026-12-08 (CHG-2370) and still has to be tested from all eight source segments.<br>VLAN 96 (load test lab, 10.40.96.0/24) is not in the scope … |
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
| CORP-USER | Out of scope | CDE-APP | 01 | 04 | FAIL-R | SEG-26H2-05 |
| CORP-USER | Out of scope | CDE-DB | 02 | 05 | PASS |   |
| CORP-USER | Out of scope | CDE-POI | 03 | 06 | PASS |   |
| VOICE | Out of scope | CDE-APP | 07 | 10 | FAIL | SEG-26H2-06 |
| VOICE | Out of scope | CDE-DB | 08 | 11 | FAIL | SEG-26H2-06 |
| VOICE | Out of scope | CDE-POI | 09 | 12 | FAIL | SEG-26H2-06 |
| GUEST | Out of scope | CDE-APP | 13 | 16 | PASS |   |
| GUEST | Out of scope | CDE-DB | 14 | 17 | PASS |   |
| GUEST | Out of scope | CDE-POI | 15 | 18 | PASS |   |
| DEV | Out of scope | CDE-APP | 19R | 22 | FAIL | SEG-26H2-01 |
| DEV | Out of scope | CDE-DB | 20 | 23 | FAIL | SEG-26H2-01 |
| DEV | Out of scope | CDE-POI | 21 | 24 | PASS |   |
| FACILITIES | Out of scope | CDE-APP | 25 | 28 | FAIL | SEG-26H2-03 |
| FACILITIES | Out of scope | CDE-DB | 26 | 29 | FAIL | SEG-26H2-03 |
| FACILITIES | Out of scope | CDE-POI | 27 | 30 | FAIL | SEG-26H2-03 |
| VENUE-VPN | Out of scope | CDE-APP | 31 | 34 | PASS |   |
| VENUE-VPN | Out of scope | CDE-DB | 32 | 35 | FAIL | SEG-26H2-02 |
| VENUE-VPN | Out of scope | CDE-POI | 33 | 36 | PASS |   |
| MGMT | In scope (connected) | CDE-APP | 37 | 40 | FAIL | SEG-26H2-04 |
| MGMT | In scope (connected) | CDE-DB | 38 | 41 | FAIL | SEG-26H2-04 |
| MGMT | In scope (connected) | CDE-POI | 39 | 42 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-APP | 43 | 46 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-DB | 44 | 47 | PASS |   |
| DMZ-WEB | In scope (connected) | CDE-POI | 45 | 48 | PASS |   |

**Sheet: Reachable paths**

| From segment | To segment | Protocol | Port | Hosts with port open | Hosts answering closed | Rule | Weakness |
|---|---|---|---|---|---|---|---|
| VOICE | CDE-APP | udp | 16384 | none | 4 | R134 | SEG-26H2-06 |
| VOICE | CDE-APP | udp | 20000 | none | 4 | R134 | SEG-26H2-06 |
| VOICE | CDE-APP | udp | 30718 | none | 4 | R134 | SEG-26H2-06 |
| VOICE | CDE-DB | udp | 16384 | none | 3 | R134 | SEG-26H2-06 |
| VOICE | CDE-DB | udp | 20000 | none | 3 | R134 | SEG-26H2-06 |
| VOICE | CDE-DB | udp | 30718 | none | 3 | R134 | SEG-26H2-06 |
| VOICE | CDE-POI | udp | 16384 | none | 12 | R134 | SEG-26H2-06 |
| VOICE | CDE-POI | udp | 20000 | none | 12 | R134 | SEG-26H2-06 |
| VOICE | CDE-POI | udp | 30718 | none | 12 | R134 | SEG-26H2-06 |
| DEV | CDE-APP | tcp | 22 | pay-app-01, pay-app-02, pay-gw-01, tok-svc-01 | 0 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8080 | tok-svc-01 | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8081 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8082 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8083 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8084 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8085 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8086 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8087 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8088 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-APP | tcp | 8089 | none | 4 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 22 | pay-db-01, pay-db-02, pay-bkp-01 | 0 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8080 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8081 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8082 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8083 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8084 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8085 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8086 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8087 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8088 | none | 3 | R133 | SEG-26H2-01 |
| DEV | CDE-DB | tcp | 8089 | none | 3 | R133 | SEG-26H2-01 |
| FACILITIES | CDE-APP | tcp | 443 | pay-gw-01 | 3 | R132 | SEG-26H2-03 |
| FACILITIES | CDE-DB | tcp | 443 | none | 3 | R132 | SEG-26H2-03 |
| FACILITIES | CDE-POI | tcp | 443 | poi-ctl-01 | 11 | R132 | SEG-26H2-03 |
| VENUE-VPN | CDE-DB | tcp | 5432 | pay-db-02 | 0 | R131 | SEG-26H2-02 |
| MGMT | CDE-APP | tcp | 22 | pay-app-01, pay-app-02, pay-gw-01, tok-svc-01 | 0 | R101 | SEG-26H2-04 |
| MGMT | CDE-DB | tcp | 22 | pay-db-01, pay-db-02, pay-bkp-01 | 0 | R102 | SEG-26H2-04 |

**Sheet: Rule review**

| Enabled allow rules that let traffic into the CDE from any other segment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Seq | Rule | Name | Source | Destination in CDE | Ports | Approved ref | Finding | Weakness |
| 10 | R101 | Jump to payment app SSH | NET-MGMT (whole segment) | NET-CDE-APP | tcp 22 | CF-01 | Broader than approved. CF-01 is jump-01 and jump-02 only | SEG-26H2-04 |
| 11 | R102 | Jump to payment DB SSH | NET-MGMT (whole segment) | NET-CDE-DB | tcp 22 | CF-02 | Broader than approved. CF-02 is jump-01 and jump-02 only | SEG-26H2-04 |
| 12 | R103 | Jump to terminal controller | jump-01, jump-02 | poi-ctl-01 | tcp 22, 443 | CF-03 | Matches |   |
| 13 | R104 | Monitoring to CDE | mon-01 | NET-CDE | tcp 9100, udp 161 | CF-04 | Matches |   |
| 14 | R105 | Backup manager to CDE backup target | bkp-mgr-01 | pay-bkp-01 | tcp 8400 | CF-05 | Matches |   |
| 20 | R110 | Web tier to payment API | web-01, web-02 | pay-app-01, pay-app-02 | tcp 8443 | CF-06 | Matches |   |
| 30 | R130 | TEMP recon migration | fin-ws-07 (CORP-USER) | pay-app-02 | tcp 22, 8443 | none | Not approved. Temporary access, expired 2026-10-31. Sits above R150 | SEG-26H2-05 |
| 31 | R131 | Venue settlement reports | NET-VENUE-VPN | pay-db-02, through GRP-REPORT-DB | tcp 5432 | none | Not approved. Sits above R150 | SEG-26H2-02 |
| 32 | R132 | Camera cloud upload | NET-FAC | any, includes all CDE | tcp 443 | none | Not approved. Sits above R150 | SEG-26H2-03 |
| 33 | R133 | Dev to load test lab | NET-DEV | all of CDE-APP and CDE-DB, through NET-LAB-LOADTEST (10.40.96.0/19) | tcp 22, 8080-8089 | none | Not approved. Sits above R150 | SEG-26H2-01 |
| 34 | R134 | Phone media | NET-VOICE | all CDE, through NET-INT-ALL (10.40.0.0/16) | udp 16384-32767 | none | Not approved. Sits above R150 | SEG-26H2-06 |

**Sheet: Weaknesses**

| ID | Severity | From | To | What was reachable | Cause | Firewall change needed | Target date | Retest | Fixed by | Retest result |
|---|---|---|---|---|---|---|---|---|---|---|
| SEG-26H2-01 | Critical | DEV | CDE-APP, CDE-DB | Any address in DEV reaches SSH on all seven app and database hosts. Three of them store account data: pay-db-01, pay-db-02 and pay-bkp-01. tok-svc-01 also has tcp 8080 open. The rest of 8080-8089 answers closed. | R133 is meant for the load test lab, VLAN 96 (10.40.96.0/24). Its destination object, NET-LAB-LOADTEST, was entered as 10.40.96.0/19. That range runs to 10.40.127.255 and includes CDE-APP and CDE-DB. R133 is at seq 33, above the block rule R150. Added by CHG-2308, 2026-09-03. | Rule R133, through object NET-LAB-LOADTEST, value<br>Now: 10.40.96.0/19<br>Change to: 10.40.96.0/24<br>Edit the object, not the rule. No other rule uses it. Dev keeps tcp 22 and 8080-8089 to the lab. | 2026-12-21 | Repeat DEV to CDE-APP and CDE-DB, TCP. Expect no response. Confirm DEV still reaches the lab on tcp 22 and 8080-8089. |   |   |
| SEG-26H2-02 | Critical | VENUE-VPN | CDE-DB | Any address in the venue VPN pool reaches PostgreSQL (tcp 5432) on pay-db-02, the payment database read replica. pay-db-02 stores account data. | R131 allows the VPN pool to GRP-REPORT-DB. CHG-2341 (2026-10-22) added HOST-pay-db-02 to that group because settlement reports were timing out on rpt-db-01. R131 is at seq 31, above R150. | Rule R131, through group GRP-REPORT-DB, members<br>Now: HOST-rpt-db-01 HOST-pay-db-02<br>Change to: HOST-rpt-db-01<br>Edit the group, not the rule. No other rule uses it. Reports keep rpt-db-01, back under 10 s since CHG-2356 (2026-11-12).<br>First confirm with J. Hawkins that no report still … | 2026-12-21 | Repeat VENUE-VPN to CDE-DB, TCP. Expect no response. Confirm a settlement report still runs from the venue VPN. |   |   |
| SEG-26H2-03 | High | FACILITIES | All three CDE segments | Any address in FACILITIES reaches HTTPS on pay-gw-01 and poi-ctl-01. Every other CDE host tested answers closed on 443, including the three that store account data. | R132 allows FACILITIES to any zone and any destination on 443, and is at seq 32, above R150. Added for camera cloud uploads by CHG-2291, 2026-08-12, and placed at the top because uploads were failing lower down. | Rule R132, destination zone (out\_zone)<br>Now: any<br>Change to: wan<br>Leave it at seq 32. No change to source, destination (any) or service. Cameras keep HTTPS to any internet address. | 2027-01-13 | Repeat FACILITIES to CDE-APP, CDE-DB and CDE-POI, TCP, including poi-09. Expect no response. Confirm camera uploads still work at Pike St and Seattle Center. |   |   |
| SEG-26H2-04 | Medium | MGMT | CDE-APP, CDE-DB | Any address in MGMT reaches SSH on all seven app and database hosts. CF-01 and CF-02 approve jump-01 and jump-02 only. This is SEG-26H1-02 again. | R101 and R102 use NET-MGMT as source. CHG-2334 (2026-10-14) widened them until jump-02 had its address. jump-02 went live on 2026-10-20 (CHG-2338). That change created GRP-JUMP and put it on R103, but R101 and R102 were not changed back. | Rule R101, source<br>Now: NET-MGMT<br>Change to: GRP-JUMP<br>Rule R102, source<br>Now: NET-MGMT<br>Change to: GRP-JUMP<br>No change to GRP-JUMP. It already holds HOST-jump-01 and HOST-jump-02. | 2027-02-12 | Repeat MGMT to CDE-APP and CDE-DB, TCP, from a non-jump address. Expect no response. Confirm jump-01 and jump-02 still connect. |   |   |
| SEG-26H2-05 | Medium | CORP-USER (fin-ws-07 only) | CDE-APP | Read from the rules. The test address could not use this path. fin-ws-07 (10.40.30.77) is allowed to pay-app-02 on tcp 22 and 8443, and baseline B1 shows both ports open. Medium because the rule is limited to one named source host. | R130 was temporary access for a reconciliation export migration (CHG-2319, 2026-09-15). It expired on 2026-10-31 and was not removed. Last hit 2026-10-27. R130 is at seq 30, above R150. The desktop was replaced on 2026-11-03 and kept its address (CHG-2349), so the new one has the access too. | Rule R130, whole rule<br>Now: enabled, HOST-fin-ws-07 to HOST-pay-app-02, RECON, allow<br>Change to: delete the rule | 2027-02-12 | From 10.40.30.77, try tcp 22 and 8443 to pay-app-02. Expect no response. Confirm R130 is gone from a new rule export. |   |   |
| SEG-26H2-06 | Low | VOICE | All three CDE segments | Any address in VOICE gets through to every CDE host tested on udp 16384, 20000 and 30718. All answer closed. No service answered. R134 allows all of udp 16384-32767, and those three are the only ports in that range on the UDP list. | CHG-2327 (2026-10-06) changed the R134 destination from NET-CORP to NET-INT-ALL so calls would reach laptops on corp and dev. NET-INT-ALL is 10.40.0.0/16, which includes all three CDE segments. R134 is at seq 34, above R150. | Rule R134, destination<br>Now: NET-INT-ALL<br>Change to: NET-CORP NET-DEV<br>No change to source or service. Softphone media keeps reaching corp and dev laptops. | 2027-03-14 | Repeat VOICE to CDE-APP, CDE-DB and CDE-POI, UDP, including poi-09. Expect no response. Confirm a softphone call to a corp laptop and a dev laptop has sound both ways. |   |   |

**Sheet: Prior weaknesses**

| ID | Severity | Weakness | Fixed by | Checked this time | Status |
|---|---|---|---|---|---|
| SEG-26H1-01 | High | GUEST could reach all three CDE segments on tcp 53, 80, 443 and udp 53 through R151 | CHG-2207, R151 moved below R150, 2026-06-17 | GUEST to CDE-APP, CDE-DB and CDE-POI, TCP and UDP (runs 13 to 18), no response. In the 2026-12-04 export R151 is at seq 61, below R150 at seq 60, and was last changed by CHG-2207. No other enabled rule lets GUEST into the CDE. | Closed |
| SEG-26H1-02 | Medium | Any address in MGMT could reach SSH on all seven app and database hosts through R101 and R102 | CHG-2212, source set to HOST-jump-01, 2026-06-18. Undone by CHG-2334, 2026-10-14 | MGMT to CDE-APP and CDE-DB, TCP, from 10.40.20.50, which is not a jump host (runs 37 and 38). SSH open on all seven hosts. In the 2026-12-04 export R101 and R102 have NET-MGMT as source. The June fix passed retest on 2026-06-24 and held until CHG-2334 widened both rules for the jump-02 build. They … | Reopened |
