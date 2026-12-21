# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CDE\_segmentation\_test\_2026H2.xlsx

[Open the file](output/CDE_segmentation_test_2026H2.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| CDE segmentation penetration test, second half 2026 |   |
|---|---|
| Organization | Puget Stage Ticketing Cooperative, Seattle, WA |
| Requirement | PCI DSS v4.0.1, 11.4.5 and 11.4.6 (service provider, every six months and after segmentation changes) |
| Test dates | 2026-12-01 to 2026-12-02 |
| Tester | Ruben Garcia ran all the tests. Does not administer fw-core-01 or the networks tested. The results were worked up from his scan files, the firewall export and his notes. |
| Workbook issued | 2026-12-14 |
| Control tested | fw-core-01, rule and object export of 2026-12-04. Nothing in it changed after the test |
| Segments tested | 8 source segments to 3 CDE segments, 24 pairs, TCP and UDP |
| Result | 12 of 24 pairs passed, 12 failed (11 FAIL, 1 FAIL-R). Segmentation was not effective at the time of test. Six weaknesses, all caused by firewall rules or the objects they use: 2 Critical, 1 High, 2 Medium, 1 Low. Of June's two weaknesses, SEG-26H1-01 stayed fixed and SEG-26H1-02 came back as … |
| Method | From a test laptop placed in each source segment: TCP 1-65535 and the 32-port UDP list to every CDE host in the register that was up, 19 of 20. A baseline run from inside each CDE segment confirmed the hosts were up. The firewall rules were then read for paths the laptop address could not exercise. |
| Reading the responses | Open and closed both count as reachable. A closed reply comes from the CDE host, so the packet got through the firewall. No response counts as blocked. UDP with no response is recorded as blocked only when the baseline host is up and no rule allows the port. |
| Not covered | poi-09 (10.40.130.29) was out for repair during the test and went back into use on 2026-12-08. It still has to be tested from all eight segments, at the retest. The load test lab, vlan 96 (10.40.96.0/24), is not in the scope register of 2026-11-23 and was not tested as a source. No allow rule names … |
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
| DEV | Out of scope | CDE-APP | 19R | 22 | FAIL | SEG-26H2-02 |
| DEV | Out of scope | CDE-DB | 20 | 23 | FAIL | SEG-26H2-02 |
| DEV | Out of scope | CDE-POI | 21 | 24 | PASS |   |
| FACILITIES | Out of scope | CDE-APP | 25 | 28 | FAIL | SEG-26H2-03 |
| FACILITIES | Out of scope | CDE-DB | 26 | 29 | FAIL | SEG-26H2-03 |
| FACILITIES | Out of scope | CDE-POI | 27 | 30 | FAIL | SEG-26H2-03 |
| VENUE-VPN | Out of scope | CDE-APP | 31 | 34 | PASS |   |
| VENUE-VPN | Out of scope | CDE-DB | 32 | 35 | FAIL | SEG-26H2-01 |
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
| DEV | CDE-APP | tcp | 22 | pay-app-01, pay-app-02, pay-gw-01, tok-svc-01 | 0 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8080 | tok-svc-01 | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8081 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8082 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8083 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8084 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8085 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8086 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8087 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8088 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-APP | tcp | 8089 | none | 4 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 22 | pay-db-01, pay-db-02, pay-bkp-01 | 0 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8080 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8081 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8082 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8083 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8084 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8085 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8086 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8087 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8088 | none | 3 | R133 | SEG-26H2-02 |
| DEV | CDE-DB | tcp | 8089 | none | 3 | R133 | SEG-26H2-02 |
| FACILITIES | CDE-APP | tcp | 443 | pay-gw-01 | 3 | R132 | SEG-26H2-03 |
| FACILITIES | CDE-DB | tcp | 443 | none | 3 | R132 | SEG-26H2-03 |
| FACILITIES | CDE-POI | tcp | 443 | poi-ctl-01 | 11 | R132 | SEG-26H2-03 |
| VENUE-VPN | CDE-DB | tcp | 5432 | pay-db-02 | 0 | R131 | SEG-26H2-01 |
| MGMT | CDE-APP | tcp | 22 | pay-app-01, pay-app-02, pay-gw-01, tok-svc-01 | 0 | R101 | SEG-26H2-04 |
| MGMT | CDE-DB | tcp | 22 | pay-db-01, pay-db-02, pay-bkp-01 | 0 | R102 | SEG-26H2-04 |

**Sheet: Rule review**

| Enabled allow rules that let traffic into the CDE from any other segment |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Seq | Rule | Name | Source | Destination in CDE | Ports | Approved ref | Finding | Weakness |
| 10 | R101 | Jump to payment app SSH | NET-MGMT (whole segment) | NET-CDE-APP | tcp 22 | CF-01 | Broader than approved | SEG-26H2-04 |
| 11 | R102 | Jump to payment DB SSH | NET-MGMT (whole segment) | NET-CDE-DB | tcp 22 | CF-02 | Broader than approved | SEG-26H2-04 |
| 12 | R103 | Jump to terminal controller | jump-01, jump-02 | poi-ctl-01 | tcp 22, 443 | CF-03 | Matches |   |
| 13 | R104 | Monitoring to CDE | mon-01 | NET-CDE | tcp 9100, udp 161 | CF-04 | Matches |   |
| 14 | R105 | Backup manager to CDE backup target | bkp-mgr-01 | pay-bkp-01 | tcp 8400 | CF-05 | Matches |   |
| 20 | R110 | Web tier to payment API | web-01, web-02 | pay-app-01, pay-app-02 | tcp 8443 | CF-06 | Matches |   |
| 30 | R130 | TEMP recon migration | fin-ws-07 (CORP-USER) | pay-app-02 | tcp 22, 8443 | none | Not approved. Temporary, expired 2026-10-31 | SEG-26H2-05 |
| 31 | R131 | Venue settlement reports | NET-VENUE-VPN | pay-db-02, through GRP-REPORT-DB | tcp 5432 | none | Not approved. Sits above R150 | SEG-26H2-01 |
| 32 | R132 | Camera cloud upload | NET-FAC | any, includes all CDE | tcp 443 | none | Not approved. Sits above R150 | SEG-26H2-03 |
| 33 | R133 | Dev to load test lab | NET-DEV | NET-CDE-APP and NET-CDE-DB, inside 10.40.96.0/19 | tcp 22, 8080-8089 | none | Not approved. Sits above R150 | SEG-26H2-02 |
| 34 | R134 | Phone media | NET-VOICE | NET-CDE, inside NET-INT-ALL (10.40.0.0/16) | udp 16384-32767 | none | Not approved. Sits above R150 | SEG-26H2-06 |

**Sheet: Weaknesses**

| ID | Severity | From | To | What was reachable | Cause | Firewall change needed | Target date | Retest | Fixed by | Retest result |
|---|---|---|---|---|---|---|---|---|---|---|
| SEG-26H2-01 | Critical | VENUE-VPN | CDE-DB | The venue VPN pool reaches PostgreSQL (tcp 5432) on pay-db-02, the payment database read replica, which stores account data. | R131 allows NET-VENUE-VPN to GRP-REPORT-DB and sits above the block rule R150. CHG-2341 (2026-10-22) added pay-db-02 to the group because settlement reports were timing out on rpt-db-01. CHG-2356 (2026-11-12) has since fixed the slow reports on rpt-db-01 itself. | Rule R131, members of destination group GRP-REPORT-DB<br>Now: HOST-rpt-db-01 HOST-pay-db-02<br>Change to: HOST-rpt-db-01<br>R131 itself does not change. Settlement reports stay on rpt-db-01 (10.40.100.30). | 2026-12-21 | Repeat VENUE-VPN to CDE-DB, TCP. Expect no response. Confirm a settlement report still runs from rpt-db-01. |   |   |
| SEG-26H2-02 | Critical | DEV | CDE-APP, CDE-DB | Dev reaches SSH on all seven app and database hosts. Three of them store account data: pay-db-01, pay-db-02 and pay-bkp-01. Dev also reaches tok-svc-01 on tcp 8080. The other ports in 8080-8089 answer closed on all seven. | R133 allows NET-DEV to NET-LAB-LOADTEST and sits above the block rule R150. CHG-2308 (2026-09-03) created the object as 10.40.96.0/19, which runs to 10.40.127.255 and takes in CDE-APP and CDE-DB. The lab is 10.40.96.0/24. | Rule R133, value of destination object NET-LAB-LOADTEST<br>Now: 10.40.96.0/19<br>Change to: 10.40.96.0/24<br>R133 itself does not change. Dev keeps the lab on tcp 22 and 8080-8089. | 2026-12-21 | Repeat DEV to CDE-APP and CDE-DB, TCP. Expect no response. Confirm dev still reaches the lab on tcp 22 and 8080-8089. |   |   |
| SEG-26H2-03 | High | FACILITIES | All three CDE segments | Facilities reaches HTTPS on pay-gw-01 and poi-ctl-01. All 19 live CDE hosts answer on 443. | R132 allows NET-FAC to any destination in any zone and sits at seq 32, above the block rule R150. CHG-2291 (2026-08-12) added it for camera uploads to the vendor cloud. Same kind of fault as SEG-26H1-01, on a new rule. | Rule R132, out\_zone<br>Now: any<br>Change to: wan<br>Keep seq 32, source NET-FAC, destination any and service HTTPS. Camera uploads go out through wan. | 2027-01-13 | Repeat FACILITIES to CDE-APP, CDE-DB and CDE-POI, TCP, with poi-09 included. Expect no response. Confirm cameras still upload. |   |   |
| SEG-26H2-04 | Medium | MGMT | CDE-APP, CDE-DB | A MGMT address that is not a jump host reaches SSH on all seven app and database hosts. CF-01 and CF-02 approve jump-01 and jump-02 only. This is SEG-26H1-02 come back. | R101 and R102 use NET-MGMT as source. CHG-2334 (2026-10-14) widened them until jump-02 had its address. jump-02 went live under CHG-2338 (2026-10-20), but only R103 was moved to GRP-JUMP. | Rule R101, source<br>Now: NET-MGMT<br>Change to: GRP-JUMP<br>Rule R102, source<br>Now: NET-MGMT<br>Change to: GRP-JUMP<br>GRP-JUMP already holds jump-01 and jump-02. | 2027-02-12 | Repeat MGMT to CDE-APP and CDE-DB, TCP, from a non-jump address. Expect no response. Confirm jump-01 and jump-02 still connect. |   |   |
| SEG-26H2-05 | Medium | CORP-USER | CDE-APP | Nothing answered the test address. Read from the rules: one corp desktop, fin-ws-07 (10.40.30.77), is allowed to pay-app-02 on tcp 22 and 8443. Both ports were open in baseline run B1. Not tested from fin-ws-07. | R130 is a temporary rule from CHG-2319 (2026-09-15). It expired on 2026-10-31 and was not removed. Last hit 2026-10-27. | Rule R130, whole rule<br>Now: enabled, HOST-fin-ws-07 to HOST-pay-app-02, service RECON (tcp 22, 8443), allow<br>Change to: rule deleted | 2027-02-12 | Confirm in a fresh export that R130 is gone. From fin-ws-07, try pay-app-02 on tcp 22 and 8443. Expect no response. |   |   |
| SEG-26H2-06 | Low | VOICE | All three CDE segments | All 19 live CDE hosts answer closed on udp 16384, 20000 and 30718, the three tested ports inside the rule. The rule opens udp 16384-32767. No service answered. | R134 allows NET-VOICE to NET-INT-ALL and sits above the block rule R150. CHG-2327 (2026-10-06) changed the destination from NET-CORP so that calls reach laptops on corp and dev. NET-INT-ALL is 10.40.0.0/16, which includes all three CDE segments. | Rule R134, destination<br>Now: NET-INT-ALL<br>Change to: NET-CORP NET-DEV<br>Keep source NET-VOICE and service RTP. Softphone calls still reach laptops on corp and dev. | 2027-03-14 | Repeat VOICE to CDE-APP, CDE-DB and CDE-POI, UDP, with poi-09 included. Expect no response. Confirm a softphone call to a corp laptop and a dev laptop. |   |   |

**Sheet: Prior weaknesses**

| ID | Severity | Weakness | Fixed by | Checked this time | Status |
|---|---|---|---|---|---|
| SEG-26H1-01 | High | GUEST could reach all three CDE segments on tcp 53, 80, 443 and udp 53 through R151 | CHG-2207, R151 moved below R150 2026-06-17. Retest passed 2026-06-24 | GUEST to CDE-APP, CDE-DB and CDE-POI, TCP and UDP (runs 13 to 18), no response. In the 2026-12-04 export R151 is at seq 61, below R150 at seq 60, and has not changed since CHG-2207 | Closed |
| SEG-26H1-02 | Medium | Any address in MGMT could reach SSH on all seven app and database hosts through R101 and R102 | CHG-2212, source changed to HOST-jump-01 2026-06-18. Retest passed 2026-06-24 | MGMT to CDE-APP and CDE-DB, TCP, from 10.40.20.50, not a jump host (runs 37 and 38). SSH open on all seven hosts. The fix held until 2026-10-14, when CHG-2334 set the source of both rules back to NET-MGMT for the jump-02 build. It was not reversed when jump-02 went live on 2026-10-20 | Reopened as SEG-26H2-04 |
