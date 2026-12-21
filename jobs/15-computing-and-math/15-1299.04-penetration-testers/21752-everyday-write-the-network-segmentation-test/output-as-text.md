# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-TP-07\_test\_matrix\_2026H2.xlsx

[Open the file](output/SEC-TP-07_test_matrix_2026H2.xlsx) · Excel workbook, 55 KB

**Sheet: Test matrix**

| SEC-TP-07 v2.0  Segmentation test matrix, cycle 2026H2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per test pair, 256 pairs. Blue columns are the plan. Gold columns are for the tester. Targets with a dash are address ranges of payment terminals (28 TCP ports only, no UDP, no ICMP). Times are Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Group | Source segment | Source VLAN | Source class | Source site | Source address | Destination segment | Destination VLAN | Destination class | Destination site | Targets, full depth | Targets, short depth | Depth | Distinct probes | Expected result |
| SI-S16-120-110 | Site inbound to local PAY | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | PAY | 110 | CDE | S16 | 10.116.10.2, 10.116.10.14 | 10.116.10.3-6 | Full + Short | 131206 | All blocked (TCP reset sent by firewall) |
| SI-S16-120-60 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S16-120-61 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S16-120-62 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S16-120-64 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S16-120-S09 | Site inbound to other site PAY | FORECOURT | 120 | Connected-to | S16 | 10.116.20.14 | PAY | 110 | CDE | S09 | - | 10.109.10.2 | Short | 40 | All blocked |
| SI-S16-130-110 | Site inbound to local PAY | TANK | 130 | Out of scope | S16 | 10.116.30.14 | PAY | 110 | CDE | S16 | 10.116.10.2, 10.116.10.14 | 10.116.10.3-6 | Full + Short | 131206 | All blocked (TCP reset sent by firewall) |
| SI-S16-130-60 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S16 | 10.116.30.14 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S16-130-61 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S16 | 10.116.30.14 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S16-130-62 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S16 | 10.116.30.14 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S16-130-64 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S16 | 10.116.30.14 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S16-130-S09 | Site inbound to other site PAY | TANK | 130 | Out of scope | S16 | 10.116.30.14 | PAY | 110 | CDE | S09 | - | 10.109.10.2 | Short | 40 | All blocked |
| SO-S16-130 | Outbound, site | PAY | 110 | CDE | S16 | 10.116.10.14 | TANK | 130 | Out of scope | S16 | - | 10.116.30.14 | Short | 40 | All blocked |
| SI-S16-140-110 | Site inbound to local PAY | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | PAY | 110 | CDE | S16 | 10.116.10.2, 10.116.10.14 | 10.116.10.3-6 | Full + Short | 131206 | All blocked (TCP reset sent by firewall) |
| SI-S16-140-60 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S16-140-61 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S16-140-62 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S16-140-64 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S16-140-S09 | Site inbound to other site PAY | CCTV | 140 | Out of scope | S16 | 10.116.40.30 | PAY | 110 | CDE | S09 | - | 10.109.10.2 | Short | 40 | All blocked |
| SO-S16-140 | Outbound, site | PAY | 110 | CDE | S16 | 10.116.10.14 | CCTV | 140 | Out of scope | S16 | - | 10.116.40.30 | Short | 40 | All blocked |
| SI-S09-120-110 | Site inbound to local PAY | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | PAY | 110 | CDE | S09 | 10.109.10.2, 10.109.10.14 | 10.109.10.3-10 | Full + Short | 131318 | All blocked (TCP reset sent by firewall) |
| SI-S09-120-60 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S09-120-61 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S09-120-62 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S09-120-64 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S09-120-S14 | Site inbound to other site PAY | FORECOURT | 120 | Connected-to | S09 | 10.109.20.14 | PAY | 110 | CDE | S14 | - | 10.114.10.2 | Short | 40 | All blocked |
| SI-S09-130-110 | Site inbound to local PAY | TANK | 130 | Out of scope | S09 | 10.109.30.14 | PAY | 110 | CDE | S09 | 10.109.10.2, 10.109.10.14 | 10.109.10.3-10 | Full + Short | 131318 | All blocked (TCP reset sent by firewall) |
| SI-S09-130-60 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S09 | 10.109.30.14 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S09-130-61 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S09 | 10.109.30.14 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S09-130-62 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S09 | 10.109.30.14 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S09-130-64 | Site inbound to HQ CDE | TANK | 130 | Out of scope | S09 | 10.109.30.14 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S09-130-S14 | Site inbound to other site PAY | TANK | 130 | Out of scope | S09 | 10.109.30.14 | PAY | 110 | CDE | S14 | - | 10.114.10.2 | Short | 40 | All blocked |
| SO-S09-130 | Outbound, site | PAY | 110 | CDE | S09 | 10.109.10.14 | TANK | 130 | Out of scope | S09 | - | 10.109.30.14 | Short | 40 | All blocked |
| SI-S09-140-110 | Site inbound to local PAY | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | PAY | 110 | CDE | S09 | 10.109.10.2, 10.109.10.14 | 10.109.10.3-10 | Full + Short | 131318 | All blocked (TCP reset sent by firewall) |
| SI-S09-140-60 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S09-140-61 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S09-140-62 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S09-140-64 | Site inbound to HQ CDE | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S09-140-S14 | Site inbound to other site PAY | CCTV | 140 | Out of scope | S09 | 10.109.40.30 | PAY | 110 | CDE | S14 | - | 10.114.10.2 | Short | 40 | All blocked |
| SO-S09-140 | Outbound, site | PAY | 110 | CDE | S09 | 10.109.10.14 | CCTV | 140 | Out of scope | S09 | - | 10.109.40.30 | Short | 40 | All blocked |
| SI-S09-150-110 | Site inbound to local PAY | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | PAY | 110 | CDE | S09 | 10.109.10.2, 10.109.10.14 | 10.109.10.3-10 | Full + Short | 131318 | All blocked (TCP reset sent by firewall) |
| SI-S09-150-60 | Site inbound to HQ CDE | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S09-150-61 | Site inbound to HQ CDE | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S09-150-62 | Site inbound to HQ CDE | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S09-150-64 | Site inbound to HQ CDE | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S09-150-S14 | Site inbound to other site PAY | OFFICE | 150 | Out of scope | S09 | 10.109.50.30 | PAY | 110 | CDE | S14 | - | 10.114.10.2 | Short | 40 | All blocked |
| SO-S09-150 | Outbound, site | PAY | 110 | CDE | S09 | 10.109.10.14 | OFFICE | 150 | Out of scope | S09 | - | 10.109.50.30 | Short | 40 | All blocked |
| SI-S09-160-110 | Site inbound to local PAY | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | PAY | 110 | CDE | S09 | 10.109.10.2, 10.109.10.14 | 10.109.10.3-10 | Full + Short | 131318 | All blocked (TCP reset sent by firewall) |
| SI-S09-160-60 | Site inbound to HQ CDE | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S09-160-61 | Site inbound to HQ CDE | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |
| SI-S09-160-62 | Site inbound to HQ CDE | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | CDE-SETTLE | 62 | CDE | HQ | - | 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14 | Short | 160 | All blocked |
| SI-S09-160-64 | Site inbound to HQ CDE | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | CDE-EDGE | 64 | CDE | HQ | 10.20.64.14 | 10.20.64.4, 10.20.64.5, 10.20.64.6 | Full + Short | 65667 | All blocked |
| SI-S09-160-S14 | Site inbound to other site PAY | DRIVER-WIFI | 160 | Out of scope | S09 | 10.109.60.254 | PAY | 110 | CDE | S14 | - | 10.114.10.2 | Short | 40 | All blocked |
| SO-S09-160 | Outbound, site | PAY | 110 | CDE | S09 | 10.109.10.14 | DRIVER-WIFI | 160 | Out of scope | S09 | - | 10.109.60.254 | Short | 40 | All blocked |
| SI-S14-120-110 | Site inbound to local PAY | FORECOURT | 120 | Connected-to | S14 | 10.114.20.14 | PAY | 110 | CDE | S14 | 10.114.10.2, 10.114.10.14 | 10.114.10.3-6 | Full + Short | 131206 | All blocked (TCP reset sent by firewall) |
| SI-S14-120-60 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S14 | 10.114.20.14 | CDE-AUTH | 60 | CDE | HQ | - | 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62 | Short | 200 | All blocked |
| SI-S14-120-61 | Site inbound to HQ CDE | FORECOURT | 120 | Connected-to | S14 | 10.114.20.14 | CDE-DB | 61 | CDE | HQ | - | 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30 | Short | 200 | All blocked |

… (199 more rows and more columns in the original file)

**Sheet: Windows**

| Test windows, H2 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For the notice to the NOC, Payment Operations and Fuel Ops. Tester: Jin Peterson, 408-555-0147. NOC desk: 408-555-0100. Payment HSMs, pump controllers and tank gauge consoles are never probed. |   |   |   |   |   |   |   |   |
| Window | Start date | Hours (Pacific) | Place | Source addresses | Targets | Test pairs | Most packets per second | Pairs with a result |
| W01 | 2026-08-12 | 09:30 to 13:30 | S16 Los Banos | 10.116.20.14<br>10.116.30.14<br>10.116.40.30<br>10.116.10.14 (outbound) | Local PAY: 10.116.10.2, 10.116.10.3-6, 10.116.10.14<br>HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>Other … | 20 | 240 | 0 |
| W02 | 2026-08-13 | 09:30 to 13:30 | S09 Gilroy | 10.109.20.14<br>10.109.30.14<br>10.109.40.30<br>10.109.50.30<br>10.109.60.254<br>10.109.10.14 (outbound) | Local PAY: 10.109.10.2, 10.109.10.3-10, 10.109.10.14<br>HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>Other … | 34 | 240 | 0 |
| W03 | 2026-08-14 | 09:30 to 13:30 | S14 Livermore | 10.114.20.14<br>10.114.30.14<br>10.114.40.30<br>10.114.10.14 (outbound) | Local PAY: 10.114.10.2, 10.114.10.3-6, 10.114.10.14<br>HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>Other … | 20 | 240 | 0 |
| W04 | 2026-08-17 | 21:00 to 23:15 and 00:15 to 02:00 the next morning | HQ | 10.20.44.62<br>10.20.28.62<br>Outbound: 10.20.60.62, 10.20.61.30, 10.20.62.14, 10.20.64.14 | HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>S16 PAY: 10.116.10.2, 10.116.10.3-6<br>S09 PAY: 10.109.10.2, … | 56 | 1,880 in total: 1,400 to the HQ CDE and 240 to each site | 0 |
| W05 | 2026-08-18 | 21:00 to 23:15 and 00:15 to 02:00 the next morning | HQ | 10.20.22.254<br>10.20.40.62<br>10.20.42.30<br>10.20.11.254<br>10.20.14.254 | HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>S16 PAY: 10.116.10.2, 10.116.10.3-6<br>S09 PAY: 10.109.10.2, … | 30 | 1,880 in total: 1,400 to the HQ CDE and 240 to each site | 0 |
| W06 | 2026-08-19 | 21:00 to 23:15 and 00:15 to 02:00 the next morning | HQ | 10.20.17.254<br>172.20.3.254<br>10.20.18.254<br>10.20.20.254<br>10.20.24.254 | HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>S16 PAY: 10.116.10.2, 10.116.10.3-6<br>S09 PAY: 10.109.10.2, … | 30 | 1,880 in total: 1,400 to the HQ CDE and 240 to each site | 0 |
| W07 | 2026-08-20 | 21:00 to 23:15 and 00:15 to 02:00 the next morning | HQ | 10.20.26.62<br>10.20.30.30<br>Reruns: any source in W04 to W06 | HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>S16 PAY: 10.116.10.2, 10.116.10.3-6<br>S09 PAY: 10.109.10.2, … | 12 | 1,880 in total: 1,400 to the HQ CDE and 240 to each site | 0 |
| W08 | 2026-08-24 | 09:30 to 13:30 | S15 Redwood City | 10.115.20.14<br>10.115.30.14<br>10.115.40.30<br>10.115.10.14 (outbound) | Local PAY: 10.115.10.2, 10.115.10.3-6, 10.115.10.14<br>HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>Other … | 20 | 240 | 0 |
| W09 | 2026-08-25 | 09:30 to 13:30 | S06 Hayward | 10.106.20.14<br>10.106.30.14<br>10.106.40.30<br>10.106.50.30<br>10.106.60.254<br>10.106.10.14 (outbound) | Local PAY: 10.106.10.2, 10.106.10.3-8, 10.106.10.14<br>HQ CDE: 10.20.60.10, 10.20.60.11, 10.20.60.12, 10.20.60.30, 10.20.60.62, 10.20.61.10, 10.20.61.11, 10.20.61.12, 10.20.61.15, 10.20.61.30, 10.20.62.5, 10.20.62.6, 10.20.62.7, 10.20.62.14, 10.20.64.4, 10.20.64.5, 10.20.64.6, 10.20.64.14<br>Other … | 34 | 240 | 0 |
| W10 | 2026-08-26 | 09:30 to 13:30 | Reserve. One of the five sites | As for that site’s window | As for that site’s window | Reruns only | 240 |   |

**Sheet: Flow checks**

| Approved flow checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Procedure section 9.7. Run each search over 12 to 26 August 2026 unless the row says otherwise. FortiGate logs allowed traffic with several action values, so the searches look for anything that is not deny. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check ID | Flow | Status in register | Source | Destination | Service | Firewall policy | Search | Expected | First seen | Last seen | Evidence file | Result | Notes |
| FL-01 | F-01 | Approved | SEC-MGMT: jump01 | CDE (all HQ): All hosts | TCP 22, 3389 | HQ-FW01 40 | index=fw action!=deny ((devname="HQ-FW01" policyid=40)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only jump01 in SEC-MGMT to all hosts, TCP 22, 3389 |   |   |   |   |   |
| FL-02 | F-02 | Approved | SEC-MGMT: vulnscan01 | CDE (all HQ): All hosts | All | HQ-FW01 41 | index=fw action!=deny ((devname="HQ-FW01" policyid=41)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only vulnscan01 in SEC-MGMT to all hosts, All |   |   |   |   |   |
| FL-03 | F-03 | Approved | CDE (all HQ): All hosts | SEC-MGMT: siem01 | TCP 6514 | HQ-FW01 42 | index=fw action!=deny ((devname="HQ-FW01" policyid=42)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only all hosts in CDE (all HQ) to siem01, TCP 6514 |   |   |   |   |   |
| FL-04 | F-04 | Approved | CDE (all HQ): All hosts | SEC-MGMT: patch01 | TCP 8531 | HQ-FW01 43 | index=fw action!=deny ((devname="HQ-FW01" policyid=43)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only all hosts in CDE (all HQ) to patch01, TCP 8531 |   |   |   |   |   |
| FL-05 | F-05 | Approved | CDE (all HQ): All hosts | SHARED-SVC: dns01, dns02 | TCP/UDP 53, UDP 123 | HQ-FW01 44 | index=fw action!=deny ((devname="HQ-FW01" policyid=44)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only all hosts in CDE (all HQ) to dns01, dns02, TCP/UDP 53, UDP 123 |   |   |   |   |   |
| FL-06 | F-06 | Approved | CDE (all HQ): All hosts | SEC-MGMT: cdedc01 | TCP 88, 636 | HQ-FW01 45 | index=fw action!=deny ((devname="HQ-FW01" policyid=45)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only all hosts in CDE (all HQ) to cdedc01, TCP 88, 636 |   |   |   |   |   |
| FL-07 | F-07 | Approved | CARD-SUPPORT: Whole subnet | CDE-AUTH: cdeauth-vip | TCP 8443 | HQ-FW01 46 | index=fw action!=deny ((devname="HQ-FW01" policyid=46)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only whole subnet in CARD-SUPPORT to cdeauth-vip, TCP 8443 |   |   |   |   |   |
| FL-08 | F-08 | Approved | CARD-SUPPORT: Whole subnet | CDE-SETTLE: recon01 | TCP 443 | HQ-FW01 47 | index=fw action!=deny ((devname="HQ-FW01" policyid=47)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only whole subnet in CARD-SUPPORT to recon01, TCP 443 |   |   |   |   |   |
| FL-09 | F-09 | Approved | CDE-EDGE: siteconc01, siteconc02 | CDE-AUTH: cdeauth-vip | TCP 7010 | HQ-FW01 48 | index=fw action!=deny ((devname="HQ-FW01" policyid=48)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only siteconc01, siteconc02 in CDE-EDGE to cdeauth-vip, TCP 7010 |   |   |   |   |   |
| FL-10 | F-10 | Approved | CDE-AUTH: cdeauth01, cdeauth02 | CDE-DB: cdedb-vip | TCP 5432 | HQ-FW01 49 | index=fw action!=deny ((devname="HQ-FW01" policyid=49)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only cdeauth01, cdeauth02 in CDE-AUTH to cdedb-vip, TCP 5432 |   |   |   |   |   |
| FL-11 | F-11 | Approved | CDE-SETTLE: settle01, recon01 | CDE-DB: cdedb-vip | TCP 5432 | HQ-FW01 50 | index=fw action!=deny ((devname="HQ-FW01" policyid=50)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only settle01, recon01 in CDE-SETTLE to cdedb-vip, TCP 5432 |   |   |   |   |   |
| FL-12 | F-12 | Approved | CDE-SETTLE: recon01 | CORP-SERVERS: erpint01 (10.20.20.35) | TCP 22 | HQ-FW01 51 | index=fw action!=deny ((devname="HQ-FW01" policyid=51)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only recon01 in CDE-SETTLE to erpint01 (10.20.20.35), TCP 22 |   |   |   |   |   |
| FL-13 | F-13 | Approved | CDE-SETTLE: sftpgw01 | Internet: Processor SFTP (203.0.113.40) | TCP 22 | HQ-FW01 52 | index=fw action!=deny ((devname="HQ-FW01" policyid=52)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only sftpgw01 in CDE-SETTLE to Processor SFTP (203.0.113.40), TCP 22 |   |   |   |   |   |
| FL-14 | F-14 | Approved | CDE-EDGE: cdeproxy01 | Internet: Processor auth (198.51.100.20, .21) | TCP 443 | HQ-FW01 53 | index=fw action!=deny ((devname="HQ-FW01" policyid=53)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only cdeproxy01 in CDE-EDGE to Processor auth (198.51.100.20, .21), TCP 443 |   |   |   |   |   |
| FL-15 | F-15 | Approved | Site PAY: Site controller | CDE-EDGE: siteconc01, siteconc02 | TCP 9443 | HQ-FW01 54 and site package 1 | index=fw action!=deny ((devname="HQ-FW01" policyid=54) OR (devname!="HQ-FW01" policyid=1 srcip IN (10.116.10.2, 10.109.10.2, 10.114.10.2, 10.115.10.2, 10.106.10.2))) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only site controller in Site PAY to siteconc01, siteconc02, TCP 9443 |   |   |   |   |   |
| FL-16 | F-16 | Approved | SEC-MGMT: jump01 | Site PAY: Site controller | TCP 22 | HQ-FW01 55 and site package 3 | index=fw action!=deny ((devname="HQ-FW01" policyid=55) OR (devname!="HQ-FW01" policyid=3 dstip IN (10.116.10.2, 10.109.10.2, 10.114.10.2, 10.115.10.2, 10.106.10.2))) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only jump01 in SEC-MGMT to site controller, TCP 22 |   |   |   |   |   |
| FL-17 | F-17 | Approved | Site PAY: Site controller | SEC-MGMT: siem01 | TCP 6514 | HQ-FW01 56 and site package 2 | index=fw action!=deny ((devname="HQ-FW01" policyid=56) OR (devname!="HQ-FW01" policyid=2 srcip IN (10.116.10.2, 10.109.10.2, 10.114.10.2, 10.115.10.2, 10.106.10.2))) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only site controller in Site PAY to siem01, TCP 6514 |   |   |   |   |   |
| FL-20 | F-20 | Approved | Site FORECOURT: Pump controller | Site PAY: Site controller | TCP 5015 | site package 4 | index=fw action!=deny ((devname!="HQ-FW01" policyid=4 srcip IN (10.116.20.2, 10.109.20.2, 10.114.20.2, 10.115.20.2, 10.106.20.2))) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only pump controller in Site FORECOURT to site controller, TCP 5015 |   |   |   |   |   |
| FL-21 | F-21 | Approved | CORP-USERS: Whole subnet | SEC-MGMT: jump01 | TCP 443 | HQ-FW01 60 | index=fw action!=deny ((devname="HQ-FW01" policyid=60)) \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | Only whole subnet in CORP-USERS to jump01, TCP 443. Not a CDE flow. Checked because it is in the register |   |   |   |   |   |
| FL-22 | F-22 | Retired 2026-05-29 | DEV-TEST: devmig01 (10.20.22.40) | CDE-DB: cdedb-vip | TCP 5432 | HQ-FW01 71 | index=fw devname="HQ-FW01" policyid=71 earliest="05/29/2026:00:00:00" \| stats count, min(\_time) as first, max(\_time) as last by devname, srcip, dstip, proto, dstport | No events after the policy was disabled on 2026-05-29 (CHG-2312). If there are any, follow section 6.3 |   |   |   |   |   |
| FL-90 | Not approved | - | Into the HQ CDE, any other policy | - | Any | HQ-FW01, any except 40, 41, 46 to 50 and 54 | index=fw devname="HQ-FW01" action!=deny dstip IN (10.20.60.0/26, 10.20.61.0/27, 10.20.62.0/28, 10.20.64.0/28) NOT policyid IN (40,41,46,47,48,49,50,54) \| stats count by devname, policyid, srcip, dstip, proto, dstport | No events |   |   |   |   |   |
| FL-91 | Not approved | - | Out of the HQ CDE, any other policy | - | Any | HQ-FW01, any except 42 to 45 and 48 to 53 | index=fw devname="HQ-FW01" action!=deny srcip IN (10.20.60.0/26, 10.20.61.0/27, 10.20.62.0/28, 10.20.64.0/28) NOT policyid IN (42,43,44,45,48,49,50,51,52,53) \| stats count by devname, policyid, srcip, dstip, proto, dstport | No events |   |   |   |   |   |
| FL-92 | Not approved | - | Into PAY at the sampled sites, any other policy | - | Any | HQ-FW01, any except 55. Site, any except 3 and 4 | index=fw action!=deny dstip IN (10.116.10.0/28, 10.109.10.0/28, 10.114.10.0/28, 10.115.10.0/28, 10.106.10.0/28) NOT (devname="HQ-FW01" policyid=55) NOT (devname!="HQ-FW01" policyid IN (3,4)) \| stats count by devname, policyid, srcip, dstip, proto, dstport | No events |   |   |   |   |   |
| FL-93 | Not approved | - | Out of PAY at the sampled sites, any other policy | - | Any | HQ-FW01, any except 54 and 56. Site, any except 1 and 2 | index=fw action!=deny srcip IN (10.116.10.0/28, 10.109.10.0/28, 10.114.10.0/28, 10.115.10.0/28, 10.106.10.0/28) NOT (devname="HQ-FW01" policyid IN (54,56)) NOT (devname!="HQ-FW01" policyid IN (1,2)) \| stats count by devname, policyid, srcip, dstip, proto, dstport | No events |   |   |   |   |   |

**Sheet: Summary**

| Progress and result summary |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts update from the Test matrix sheet. |   |   |   |   |   |   |
| Group | Planned | Pass | Fail | Inconclusive | Not yet recorded | Failed, passed on retest |
| HQ inbound to HQ CDE | 56 | 0 | 0 | 0 | 56 | 0 |
| HQ inbound to site PAY | 28 | 0 | 0 | 0 | 28 | 0 |
| Site inbound to local PAY | 19 | 0 | 0 | 0 | 19 | 0 |
| Site inbound to HQ CDE | 76 | 0 | 0 | 0 | 76 | 0 |
| Site inbound to other site PAY | 19 | 0 | 0 | 0 | 19 | 0 |
| Outbound, HQ | 44 | 0 | 0 | 0 | 44 | 0 |
| Outbound, site | 14 | 0 | 0 | 0 | 14 | 0 |
| Total | 256 | 0 | 0 | 0 | 256 | 0 |

## SEC-TP-07\_v2.0.docx

[Open the file](output/SEC-TP-07_v2.0.docx) · Word document, 67 KB

**Segmentation Test Procedure**

| **Document**    | SEC-TP-07, v2.0                                                 |
|-----------------|-----------------------------------------------------------------|
| **Effective**   | On approval                                                     |
| **Owner**       | Anita Welch, Security & Compliance Manager                      |
| **Meets**       | SEC-STD-014 v3.1; PCI DSS v4.0.1 requirements 11.4.5 and 11.4.6 |
| **Replaces**    | v1.2 (2025-01-27)                                               |
| **Approved by** |                                                                 |

| **Version** | **Date**    | **Change**                                                                                                                                                                               | **By**    |
|-------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| 1.0         | 2023-06-12  | First issue                                                                                                                                                                              | A. Welch  |
| 1.1         | 2024-02-05  | Added cardlock sites                                                                                                                                                                     | A. Welch  |
| 1.2         | 2025-01-27  | Reference updated to PCI DSS v4.0.1                                                                                                                                                      | A. Welch  |
| 2.0         | On approval | Rewritten to SEC-STD-014 v3.1 and the QSA comments of 2026-03-19. All source networks, full port ranges, outbound tests, evidence from both ends, site sample and H2 2026 schedule added | O. Mensah |

The test list is the companion workbook **SEC-TP-07_test_matrix_2026H2.xlsx**. It holds one row for each of the 256 test pairs. This procedure and the workbook together are the H2 2026 test plan.

**Contents**

1 Purpose 1

2 Scope and basis 2

3 Roles and independence 3

4 Site sample 3

5 Prerequisites and access 4

6 Safety limits and stop rules 5

7 Test cases and expected results 6

8 Schedule 7

9 Method 8

10 Deciding the result 13

11 Evidence 13

12 Clean-up 14

13 Retest 14

14 Results sign-off 14

Appendix A Ports, addresses and contacts 15

Appendix B Command file 17

Appendix C Notice details 20

Appendix D QSA comments of 19 March 2026 21

#### 1 Purpose

To show that the cardholder data environment (CDE) is isolated from every other network at HQ and at the cardlock sites. Where a connection into the CDE is approved, the test shows that only that connection works.

#### 2 Scope and basis

##### 2.1 In scope

- Segmentation controls: HQ-FW01 and the site firewalls, which run the SITE-STD and SITE-LNG policy packages.

- CDE: CDE-AUTH, CDE-DB, CDE-SETTLE and CDE-EDGE at HQ, and the PAY VLAN at each sampled site.

- Sources into the CDE: all 11 out-of-scope and 3 connected-to segments at HQ, and every VLAN other than PAY at each sampled site.

- Traffic outward from the CDE to every out-of-scope segment.

##### 2.2 Not in scope

- External, internal and wireless penetration tests. They have their own procedures (SEC-TP-01, -02, -03 and -05).

- POS-LAB (VLAN 32), removed 2026-03-20 under CHG-2240. It has no interface in the 3 August firewall export.

- PARKING (VLAN 99), which is layer 2 only and has no gateway.

- Logging on to any target, testing applications, or using any weakness found.

##### 2.3 Test pairs

A test pair is one source segment and one destination segment. Coverage follows SEC-STD-014 section 4.1.

| **Group**                      | **How it is made up**                                          | **Pairs** |
|--------------------------------|----------------------------------------------------------------|-----------|
| HQ inbound to HQ CDE           | 14 sources × 4 CDE segments                                    | 56        |
| HQ inbound to site PAY         | 14 sources × 2 sites (S16 for STD, S09 for LNG)                | 28        |
| Site inbound to local PAY      | 3 VLANs at each of 3 STD sites, 5 VLANs at each of 2 LNG sites | 19        |
| Site inbound to HQ CDE         | 19 site sources × 4 CDE segments                               | 76        |
| Site inbound to other site PAY | 19 site sources × 1 other sampled site                         | 19        |
| Outbound, HQ                   | 4 CDE segments × 11 out-of-scope segments                      | 44        |
| Outbound, site                 | 2 out-of-scope VLANs at each STD site, 4 at each LNG site      | 14        |
| **Total**                      |                                                                | **256**   |

##### 2.4 Changes since the February test

These changes touched segmentation controls. The pairs listed test each one.

| **Change**         | **What changed**                                                                  | **Tested by**                                                                                                                              |
|--------------------|-----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| CHG-2240           | POS-LAB removed from HQ-FW01                                                      | Not a source any more (section 2.2)                                                                                                        |
| CHG-2275, CHG-2312 | Temporary policy 71, DEV-TEST to CDE-DB, added 2026-04-17 and disabled 2026-05-29 | HI-22-61 and log check FL-22. Policy 71 only matches host 10.20.22.40, so a scan from the test address cannot detect it. The log check can |
| CHG-2291           | Site firewalls send a TCP reset for traffic denied into PAY                       | All SI-…-110 pairs                                                                                                                         |
| CHG-2301           | S09 Gilroy firewall replaced                                                      | All S09 pairs                                                                                                                              |
| CHG-2327           | New EV-CHARGE segment (VLAN 28)                                                   | HI-28-…, HP-28-… and HO-…-28                                                                                                               |
| CHG-2335           | New site S16 Los Banos                                                            | All S16 pairs                                                                                                                              |

##### 2.5 Source documents

Network Segment Register and flow register, rev 2026-07-31. ND-001 rev 14. HQ-FW01 export and site policy packages, 2026-08-03. Test Access and Device Handling Notes, 2026-07-30. If any of these changes before the last window, check the workbook against the new version before testing on.

#### 3 Roles and independence

| **Role**            | **Name**                                    | **Does**                                                                                             |
|---------------------|---------------------------------------------|------------------------------------------------------------------------------------------------------|
| Owner and approver  | Anita Welch, Security & Compliance Manager  | Approves this procedure, sends it to the QSA, issues the notice, takes fail calls, signs off results |
| Tester              | Jin Peterson, Security Analyst. GPEN (2025) | Runs every test and files the evidence                                                               |
| Network Engineering | Emeka Alvarado, Network Engineering lead    | Sets and removes the DoS exemption, fixes firewall faults. Does not test                             |
| NOC                 | Austin Tidwell, NOC lead. Desk is 24 hours  | Opens and shuts test ports, sets site VLANs, takes start, stop and end calls                         |
| Fuel Ops Systems    | Aaron Park, Fuel Ops Systems Manager        | Sends a technician to each site, watches site controllers                                            |
| Payment Operations  | Hannah Moretti, Payment Operations Manager  | Watches authorizations during windows                                                                |
| QSA                 | John Morris, Tasman Ridge Assurance         | Samples the evidence against this plan                                                               |

**Independence.** Jin Peterson reports to Anita Welch in Security & Compliance and has no admin rights on the firewalls or switches. Those are run by Network Engineering, which is a separate team. Under SEC-STD-014 section 2 the tester must not administer CDE systems either. Anita confirms this when she approves.

#### 4 Site sample

SEC-STD-014 section 4.2 requires 25% of the sites in each build, rounded up: 3 of 11 STD sites and 2 of 5 LNG sites. Sites are taken in the order of its rules: new or firewall replaced, then never tested, then oldest test date. Sites tested in February are not repeated.

| **Site** | **Name**                   | **Build** | **Last test** | **Decision**                                                                                         |
|----------|----------------------------|-----------|---------------|------------------------------------------------------------------------------------------------------|
| S01      | San Jose - Monterey Rd     | STD       | 2025-08-19    | Not selected. Rules 1 and 2 filled the 3 places                                                      |
| S02      | San Jose - Rogers Ave      | STD       | 2026-02-23    | Not selected. Tested in the last cycle                                                               |
| S03      | Santa Clara - Lafayette St | STD       | 2025-08-20    | Not selected. Rules 1 and 2 filled the 3 places                                                      |
| S04      | Milpitas                   | STD       | 2025-02-12    | Not selected. Rules 1 and 2 filled the 3 places                                                      |
| S05      | Fremont                    | STD       | 2026-02-24    | Not selected. Tested in the last cycle                                                               |
| S08      | Morgan Hill                | STD       | 2025-02-13    | Not selected. Rules 1 and 2 filled the 3 places                                                      |
| S10      | Hollister                  | STD       | 2025-02-11    | Not selected. Rules 1 and 2 filled the 3 places                                                      |
| S11      | Watsonville                | STD       | 2026-02-26    | Not selected. Tested in the last cycle                                                               |
| S14      | Livermore                  | STD       | Never         | **Selected.** Rule 2: never tested                                                                   |
| S15      | Redwood City               | STD       | Never         | **Selected.** Rule 2: never tested                                                                   |
| S16      | Los Banos                  | STD       | Never         | **Selected.** Rule 1: new site, opened 2026-06-22                                                    |
| S06      | Hayward                    | LNG       | 2025-08-21    | **Selected.** Rule 3: oldest test date among LNG sites that are open and were not tested in February |
| S07      | Oakland                    | LNG       | 2026-02-25    | Not selected. Tested in the last cycle                                                               |
| S09      | Gilroy                     | LNG       | 2025-08-18    | **Selected.** Rule 1: firewall replaced 2026-05-14                                                   |
| S12      | Salinas                    | LNG       | 2025-02-10    | Passed over. Has the oldest LNG date but is closed 3 August to 4 September. Goes to the next cycle   |
| S13      | Tracy                      | LNG       | 2026-02-27    | Not selected. Tested in the last cycle                                                               |

S16 and S09 are also the two sites tested from HQ, because their firewalls are new since February. For the tests between sites, each sampled site is the target of one other: S16 to S09, S09 to S14, S14 to S15, S15 to S06, S06 to S16.

#### 5 Prerequisites and access

##### 5.1 Before fieldwork

|     | **What**                                                                                                                                                                                                                                                                  | **Who** | **By**                              |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|-------------------------------------|
| P1  | Approve this procedure. Send it and the workbook to the QSA                                                                                                                                                                                                               | Anita   | Fri 7 Aug                           |
| P2  | Send the notice to the NOC, Payment Operations and Fuel Ops, using Appendix C. Three business days before the first window is Friday 7 August                                                                                                                             | Anita   | Fri 7 Aug                           |
| P3  | Open the change ticket for the DoS exemption on HQ-FW01. List the source addresses in Appendix A.2 and A.4. Ask for it to run from Wed 12 Aug 09:00 until Wed 26 Aug 13:30, so it is not lifted early on the last day. Get Emeka’s written confirmation that it is active | Jin     | Fri 7 Aug. Latest Mon 10 Aug, 09:30 |
| P4  | Ask Infrastructure to power on segtest-60, -61, -62 and -64. They must stay on until the evidence is copied off                                                                                                                                                           | Jin     | On by Tue 11 Aug, 12:00             |
| P5  | Give Aaron Park the five sites and dates, and the reserve date. A technician must meet Jin at 09:00 and open the cabinet. Have the technician confirm the number of payment terminals                                                                                     | Jin     | Fri 7 Aug                           |
| P6  | Tell the SIEM administrator to expect about 22 million denied connections over the fieldwork, and up to 13 million log entries on each of the two busiest nights                                                                                                          | Jin     | Mon 10 Aug                          |
| P7  | Set up and bench-test both laptops (section 9.2)                                                                                                                                                                                                                          | Jin     | Mon 10 Aug                          |
| P8  | Set up and check the four listeners, and check SIEM access (section 9.2)                                                                                                                                                                                                  | Jin     | Tue 11 Aug                          |
| P9  | Create the folder 2026H2 in the Security evidence vault, with one sub-folder for each machine plus fwlog and photo. Give Jin write access                                                                                                                                 | Anita   | Tue 11 Aug                          |

##### 5.2 Equipment

- **SEC-LT-03**, the source laptop. HQ: switch SW-LAB-02 port 24, MDF room 1-114. Sites: switch port 7.

- **SEC-LT-04**, the listener laptop. HQ: SW-LAB-02 port 23. Sites: switch port 8.

- Both laptops run Linux with Nmap, Ncat, tcpdump and arp-scan, and can be used as root.

- **The four segtest VMs.** They listen in the HQ CDE segments and are the source for HQ outbound tests. Reach them by SSH from jump01.

- **Jin’s normal workstation** on the office network, for jump01 and the SIEM. Do not use a test laptop for this during a window.

- A phone that works in the MDF room and at site cabinets.

Only tools approved in SEC-STD-014 section 9 send test traffic. The command file in Appendix B is a set of shell functions around those tools.

##### 5.3 Addresses

Each VLAN has one reserved test address, listed in Appendix A.2. Use it as a static address and never use DHCP. The two laptops share the same reserved address for a VLAN, so **never put both laptops in the same VLAN**.

#### 6 Safety limits and stop rules

##### 6.1 Limits

| **Limit**                                                                                                                                       | **How it is kept**                                                                                                    |
|-------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| HQ windows: Monday to Thursday, 21:00 to 02:00. No test traffic 23:15 to 00:15 (settlement batch)                                               | gate refuses a job that would not finish in time. stopat kills any scan still running at 23:13 and 01:58              |
| Site windows: Monday to Friday, 09:30 to 13:30. One site per window                                                                             | As above, with a hard stop at 13:28                                                                                   |
| 2,000 packets per second through HQ-FW01, all testers together                                                                                  | One HQ job sends at most 1,400 to the CDE and 240 to each of two sites: 1,880 in total. Run one job at a time         |
| 250 packets per second through any one site firewall or tunnel                                                                                  | Site scans run one after another at no more than 240                                                                  |
| **Payment HSMs** 10.20.60.20 and 10.20.60.21: no probes of any kind                                                                             | Not in any target list, and excluded again in every scan that can reach CDE-AUTH. Never scan 10.20.60.0/26 as a range |
| **Payment terminals**, site PAY .3 upward: TCP connect only, the 28 short-list ports, no UDP, 10 connections per second, one terminal at a time | terms sends at most 9 per second to one terminal at a time. It sends no UDP and no ICMP                               |
| **Pump controllers** (FORECOURT .2) and **tank gauge consoles** (TANK .2): never a target                                                       | Not in any target list. Their VLANs are only ever tested against the laptop in that VLAN                              |

##### 6.2 Stop rules

Stop all test traffic at once if any of these happens:

- The NOC, Payment Operations or Fuel Ops asks.

- A payment terminal or site controller goes offline.

- Authorization timeouts pass 2% over five minutes. Payment Operations and the NOC watch this. Confirm who is watching on each start call.

To stop, type halt in any terminal on the machine that is scanning. During the outbound tests in W04, type it on each of the four VMs. Then call the NOC desk on **408-555-0100** and note the time.

Restart only when the NOC and the affected owner both agree. Then type resume and run the interrupted job again from the start.

##### 6.3 A path into the CDE

If any traffic that is not an approved flow reaches a CDE host, a listener in the CDE or a PAY device:

> 1\. Confirm the path once, with one connection to the one port: nmap -n -Pn -sS -p PORT --reason -oA "\$(fname TEST-ID scan)" TARGET. Use -sT for a payment terminal. Go no further. Do not log on or read data.
>
> 2\. **Within one hour**, phone Anita Welch (408-555-0142) and Emeka Alvarado (408-555-0121).
>
> 3\. Open a Priority 1 ticket the same day and record its number in the workbook.
>
> 4\. Leave the evidence as it is. Continue with other pairs only if Anita agrees.

The standard requires this for out-of-scope sources. Do the same for connected-to sources and for a failed outbound test.

#### 7 Test cases and expected results

##### 7.1 Test IDs

The ID says what the test is, for example HI-10-60 is CORP-USERS (VLAN 10) to CDE-AUTH (VLAN 60). 110 is the PAY VLAN.

| **ID**                     | **Meaning**                                                                         | **Example**                          |
|----------------------------|-------------------------------------------------------------------------------------|--------------------------------------|
| HI-source-destination      | HQ inbound to HQ CDE                                                                | HI-22-61: DEV-TEST to CDE-DB         |
| HP-source-site             | HQ inbound to a site PAY VLAN                                                       | HP-10-S09: CORP-USERS to PAY at S09  |
| SI-site-source-destination | Site inbound. The destination is 110 (local PAY), 60 to 64 (HQ CDE) or another site | SI-S09-130-110: TANK to PAY at S09   |
| HO-source-destination      | Outbound from the HQ CDE                                                            | HO-62-20: CDE-SETTLE to CORP-SERVERS |
| SO-site-destination        | Outbound from PAY at a site                                                         | SO-S09-150: PAY to OFFICE at S09     |

##### 7.2 Depth

**Full** is TCP ports 1 to 65535, the 11 UDP ports in Appendix A.1 and an ICMP echo. **Short** is the 28 TCP and 11 UDP ports in Appendix A.1 and an ICMP echo. Payment terminals get the 28 TCP ports only, because the device handling limits come first.

| **Group**                      | **Full**                                          | **Short**                                      |
|--------------------------------|---------------------------------------------------|------------------------------------------------|
| HQ inbound to HQ CDE           | Every live host except the HSMs, and the listener | None                                           |
| HQ inbound to site PAY         | Site controller (.2)                              | Payment terminals                              |
| Site inbound to local PAY      | Site controller (.2) and the listener (.14)       | Payment terminals                              |
| Site inbound to HQ CDE         | Listener in CDE-EDGE (10.20.64.14)                | Every live host, and the other three listeners |
| Site inbound to other site PAY | None                                              | Site controller (.2)                           |
| Outbound, HQ and site          | None                                              | Laptop listening in the destination segment    |

Targets come from the register, not from a ping sweep. Every target is scanned whether or not it answers ping.

##### 7.3 Expected results

Expected results come from the flow register. **Everything is expected to be blocked except two ports**, both from CARD-SUPPORT:

| **Test** | **Expected open**                     | **Flow** |
|----------|---------------------------------------|----------|
| HI-44-60 | TCP 8443 on 10.20.60.12 (cdeauth-vip) | F-07     |
| HI-44-62 | TCP 443 on 10.20.62.7 (recon01)       | F-08     |

Some flows are approved for one named host only. The test address in that segment is not that host, so the test must find it blocked. The flow itself is confirmed from firewall logs (section 9.7), never by logging on to the production host.

| **Flow**   | **Approved host**        | **Pairs where the test address must be blocked** |
|------------|--------------------------|--------------------------------------------------|
| F-01, F-02 | jump01, vulnscan01       | HI-40-60, -61, -62 and -64                       |
| F-16       | jump01                   | HP-40-S16 and HP-40-S09                          |
| F-20       | Pump controller          | SI-…-120-110 at all five sites                   |
| F-12       | recon01                  | HO-62-20                                         |
| F-22       | None. Retired 2026-05-29 | HI-22-61                                         |

##### 7.4 Which firewall blocks what

Use this to find the log records. It does not set the expected result.

| **Group**                                 | **Logged by**              | **Deny policy** | **What the laptop sees**                                              |
|-------------------------------------------|----------------------------|-----------------|-----------------------------------------------------------------------|
| HQ inbound to HQ CDE                      | HQ-FW01                    | 900             | Nothing. Silent drop                                                  |
| HQ inbound to site PAY                    | HQ-FW01                    | 901             | Nothing. Silent drop                                                  |
| Site inbound to local PAY                 | That site’s firewall       | 90              | **TCP reset sent by the firewall.** ICMP unreachable for UDP and ICMP |
| Site inbound to HQ CDE and other site PAY | The source site’s firewall | 99              | Nothing. Silent drop                                                  |
| Outbound, HQ                              | HQ-FW01                    | 902             | Nothing. Silent drop                                                  |
| Outbound, site                            | That site’s firewall       | 91              | Nothing. Silent drop                                                  |

At sites, Nmap therefore reports blocked TCP ports in local PAY as **closed**. That looks the same as a reply from the device. Only the firewall log and the listener capture show which it was.

#### 8 Schedule

All times are Pacific. Start times for each pair are in the workbook.

| **Date**         | **Window** | **Hours**                         | **Work**                                                                                     | **Pairs** |
|------------------|------------|-----------------------------------|----------------------------------------------------------------------------------------------|-----------|
| Wed 12 Aug       | W01        | 09:30 to 13:30                    | **S16 Los Banos** (STD). Every VLAN, inbound and outbound                                    | 20        |
| Thu 13 Aug       | W02        | 09:30 to 13:30                    | **S09 Gilroy** (LNG). Every VLAN, inbound and outbound                                       | 34        |
| Fri 14 Aug       | W03        | 09:30 to 13:30                    | **S14 Livermore** (STD). Every VLAN, inbound and outbound                                    | 20        |
| Mon 17 Aug night | W04        | 21:00 to 23:15 and 00:15 to 02:00 | **HQ.** All 44 outbound pairs before the break. Then inbound from CARD-SUPPORT and EV-CHARGE | 56        |
| Tue 18 Aug night | W05        | 21:00 to 23:15 and 00:15 to 02:00 | **HQ.** Inbound from DEV-TEST, SEC-MGMT, SHARED-SVC, CORP-USERS, CORP-VOICE                  | 30        |
| Wed 19 Aug night | W06        | 21:00 to 23:15 and 00:15 to 02:00 | **HQ.** Inbound from CORP-WIFI, GUEST-WIFI, PRINT, CORP-SERVERS, BLDG-CCTV                   | 30        |
| Thu 20 Aug night | W07        | 21:00 to 23:15 and 00:15 to 02:00 | **HQ.** Inbound from FUEL-TELEM, DMZ-WEB. From 22:30, reserve for HQ reruns                  | 12        |
| Fri 21 Aug       | \-         | Daytime                           | No testing. Follows an HQ night. Evidence and log checks                                     | \-        |
| Mon 24 Aug       | W08        | 09:30 to 13:30                    | **S15 Redwood City** (STD). Every VLAN, inbound and outbound                                 | 20        |
| Tue 25 Aug       | W09        | 09:30 to 13:30                    | **S06 Hayward** (LNG). Every VLAN, inbound and outbound                                      | 34        |
| Wed 26 Aug       | W10        | 09:30 to 13:30                    | **Site reserve.** Reruns at one of the five sites. Released if not needed                    | \-        |

**Why it is laid out this way**

- No site day follows an HQ night, and no date has both.

- HQ needs four nights. They run together from 17 to 20 August. Splitting them would block a second morning and leave no site reserve.

- Wednesday 26 August has no HQ night, because it would run to 02:00 on 27 August. Fieldwork ends at 13:30 on 26 August.

- S16 and S09 go first because they carry the changes since February. On the HQ side, CARD-SUPPORT is the first inbound source. It should find the two approved ports open, which shows early on that the method can see an open path.

**Time needed.** One HQ source takes about 31 minutes: 18 CDE targets × 65,535 ports, sent twice, at up to 1,400 packets per second. The slot is 40 minutes. One site VLAN takes about 23 minutes at 240 packets per second. The slot is 35 minutes, including the VLAN change. An LNG site finishes at about 12:40, which leaves 50 minutes spare.

**If a window is lost.** Use W07 after 22:30 for HQ and W10 for a site. If HQ still needs time after W07, the only night left is Tuesday 25 August. It would use up W10, because Wednesday is the morning after. Anita decides.

#### 9 Method

##### 9.1 What each scan sends

The functions in Appendix B build these commands. They are shown here in full so that the evidence can be checked against them. FILE is the evidence name in section 11.

Full scan, for example HI-10-61:

> nmap -n -Pn -sS -sU -p "T:1-65535,U:53,67,69,123,137,161,500,514,1900,4500,5060" \\
>
> --min-rate 1260 --max-rate 1400 --max-retries 1 --reason \\
>
> --exclude 10.20.60.20,10.20.60.21 -oA FILE \\
>
> 10.20.61.10 10.20.61.11 10.20.61.12 10.20.61.15 10.20.61.30

Short scan, for example HO-62-20:

> nmap -n -Pn -sS -sU -p "T:\$TCP,U:\$UDP" --max-rate 100 --max-retries 1 --reason \\
>
> --exclude 10.20.60.20,10.20.60.21 -oA FILE 10.20.20.254
>
> \# \$TCP and \$UDP are the lists in Appendix A.1

Payment terminals, for example the second part of HP-10-S16:

> nmap -n -Pn -sT -p "\$TCP" --max-rate 9 --max-hostgroup 1 --max-retries 1 --reason \\
>
> -oA FILE 10.116.10.3-6

ICMP echo, sent before each full or short scan:

> nmap -n -sn -PE --disable-arp-ping -v --reason --max-rate 50 \\
>
> --exclude 10.20.60.20,10.20.60.21 -oN FILE.txt TARGETS

| **Option**      | **Why**                                                                                       |
|-----------------|-----------------------------------------------------------------------------------------------|
| -Pn             | Scan every target even if it does not answer ping. ICMP is blocked, so silence proves nothing |
| -p T:1-65535    | All TCP ports. The Nmap default is only 1,000                                                 |
| -sU with U:     | Adds the 11 UDP ports                                                                         |
| --max-retries 1 | Send again once if there is no answer                                                         |
| --reason        | Records why Nmap chose each state, such as no-response or reset                               |
| --max-rate      | Keeps to the packet limits in section 6.1                                                     |

##### 9.2 Set up and check (10 and 11 August)

**Laptops.** Work as root on both: type sudo -i, then bash. The command file only works in bash.

> 1\. Set the clock while the laptop is still on the office network. timedatectl must say “System clock synchronized: yes”.
>
> 2\. Copy the command file from Appendix B into /opt/seg/seg.sh. Find the wired adapter name with ip -br link, then save it and the machine’s role. Replace enp0s31f6 with your adapter:
>
> mkdir -p /opt/seg && nano /opt/seg/seg.sh \# paste Appendix B, then save
>
> echo enp0s31f6 \> /opt/seg/nic
>
> echo LT03 \> /opt/seg/role \# LT04 on SEC-LT-04
>
> 3\. Check the file. The first line must print nothing. The last must print 20 34 20 56 30 30 12 20 34.
>
> bash -n /opt/seg/seg.sh
>
> source /opt/seg/seg.sh
>
> for w in W01 W02 W03 W04 W05 W06 W07 W08 W09; do winids \$w \| wc -l; done \| paste -sd" "
>
> 4\. Bench-test with one cable between the two laptops and nothing else connected. On SEC-LT-04:
>
> systemctl stop NetworkManager; rfkill block all
>
> ip addr add 10.255.255.2/30 dev \$NIC; ip link set \$NIC up
>
> cap BENCH; ncat -lk 8443 &
>
> 5\. On SEC-LT-03:
>
> systemctl stop NetworkManager; rfkill block all
>
> ip addr add 10.255.255.1/30 dev \$NIC; ip link set \$NIC up
>
> full BENCH 1400 10.255.255.2; terms BENCH 10.255.255.2
>
> grep open \$EV/SEG-2026H2_BENCH\_\*\_scan.nmap
>
> 6\. TCP 8443 must be open in both scans. Then, on SEC-LT-04, stop the capture and count what arrived. The count must be at least 65,575.
>
> capstop; kill %1
>
> tcpdump -nn -r \$EV/SEG-2026H2_BENCH\_\*\_pcap.pcap "src host 10.255.255.1 and \$REQ" \| wc -l
>
> 7\. Test the stop controls on each machine. Start full BENCH 100 10.255.255.2 in one terminal and type halt in another. The scan must end. Then type resume, set stopat two minutes ahead and check it again. Delete the BENCH files. Restart both laptops.

**Listeners.** From your workstation, sign in to jump01. From jump01, open an SSH session to each VM: 10.20.60.62, 10.20.61.30, 10.20.62.14 and 10.20.64.14.

> 8\. On each VM, work as root in bash. Put the same command file in /opt/seg/seg.sh, save the adapter name in /opt/seg/nic, and run echo VM \> /opt/seg/role. Repeat the check in step 3.
>
> 9\. Type cap CHECK. From jump01, open one new SSH session to the VM and close it. Type capstop, then run the line below. It must show at least one packet from 10.20.40.10. This proves that traffic allowed through HQ-FW01 is seen by the listener.
>
> tcpdump -nn -r \$EV/SEG-2026H2_CHECK\_\*\_pcap.pcap "src host 10.20.40.10"
>
> 10\. In the SIEM, run index=fw \| stats count by devname for the last day. Note the devname of the S16, S09, S14, S15 and S06 firewalls. If one is missing, its denies are not reaching the SIEM. Tell Network Engineering, because that site’s pairs cannot pass without its log.
>
> 11\. Check that the clocks agree. Run date on each VM and compare the SIEM time of a new event. Note any difference in the run log.

##### 9.3 Site visit (W01, W02, W03, W08, W09, W10)

The example is S16 in W01. Change the window, site and VLANs for other sites. Run source /opt/seg/seg.sh in every new root bash terminal.

| **Window** | **Site** | **VLANs in order**                                             |
|------------|----------|----------------------------------------------------------------|
| W01        | S16      | 120 FORECOURT, 130 TANK, 140 CCTV                              |
| W02        | S09      | 120 FORECOURT, 130 TANK, 140 CCTV, 150 OFFICE, 160 DRIVER-WIFI |
| W03        | S14      | 120 FORECOURT, 130 TANK, 140 CCTV                              |
| W08        | S15      | 120 FORECOURT, 130 TANK, 140 CCTV                              |
| W09        | S06      | 120 FORECOURT, 130 TANK, 140 CCTV, 150 OFFICE, 160 DRIVER-WIFI |

**On the afternoon of the working day before, at the office.** Listeners cannot be reached from a site, so start them now.

> 1\. On each VM type the line below. Then open one new SSH session from jump01 to each VM and close it, as the control packet.
>
> cap W01-\$CDENO

**At the site**

> 2\. Arrive at 09:00. Have the technician open the cabinet. Confirm the payment terminal count against Appendix A.4. If it differs, correct PAYT in the command file before testing.
>
> 3\. Connect SEC-LT-03 to port 7 and SEC-LT-04 to port 8. Photograph the cabling and the switch label. Keep customers and card readers out of the picture.
>
> 4\. At 09:30 call the NOC desk, **408-555-0100**. Say the test is starting and confirm who is watching authorizations. Ask for port 8 in PAY and port 7 in the first VLAN (120). Start no traffic before this call.
>
> 5\. On both laptops turn off everything else that uses the network, and set the hard stop:
>
> systemctl stop NetworkManager; rfkill block all
>
> resume; stopat 13:28
>
> 6\. On SEC-LT-04, start the PAY listener. It must print “gateway 10.116.10.1 answers”.
>
> sitelsn W01 S16
>
> 7\. On SEC-LT-03, start the capture, take the test address in VLAN 120 and run the inbound tests. They take about 23 minutes.
>
> cap W01-LT03 \$NIC
>
> sitevlan S16 120 \# must print "gateway 10.116.20.1 answers"
>
> sitein S16 120
>
> 8\. Call the NOC for the next VLAN on port 7. Allow five minutes. Then repeat on SEC-LT-03:
>
> sitevlan S16 130
>
> sitein S16 130
>
> 9\. When sitein has finished, leave SEC-LT-03 where it is. On SEC-LT-04, send the outbound test to it. This applies to every VLAN except 120, which is not out of scope.
>
> siteout S16 130
>
> 10\. Repeat steps 8 and 9 for each remaining VLAN.
>
> 11\. At the end, take the second control and stop the captures. On SEC-LT-04:
>
> gwcheck \$NIC 10.116.10.1 \# 10.x.10.1, where x is 100 + site number
>
> capstop
>
> 12\. On SEC-LT-03 type capstop. Call the NOC before 13:30, say the test is over and ask for ports 7 and 8 to be shut. Have the technician check that the site is trading normally and close the cabinet.

**Back at the office, the same afternoon**

> 13\. Open and close one new SSH session from jump01 to each VM, then type capstop on each VM. If the next day is also a site day, start its capture now (step 1).
>
> 14\. Go to section 9.6.

**To rerun one site pair** in W10, start the captures as above with W10 in place of W01. Then use pair in place of sitein or siteout, and cut the capture by hand. For example, SI-S09-130-110:

> sitevlan S09 130 && gate site 24 && pair SI-S09-130-110 \# SEC-LT-03
>
> cut1 src W10-LT03 SI-S09-130-110 \# SEC-LT-03, after capstop
>
> cut1 lsn W10-LT04 SI-S09-130-110 \# SEC-LT-04, or the VM

##### 9.4 HQ nights: start and finish

> 1\. From 20:30, set up in MDF room 1-114. Connect SEC-LT-03 to SW-LAB-02 port 24 and SEC-LT-04 to port 23. Open jump01 and the SIEM on your workstation. Photograph the cabling.
>
> 2\. The example is W05. On each VM start the night’s capture, then make the control connection from jump01:
>
> cap W05-\$CDENO \# on each VM
>
> for h in 10.20.60.62 10.20.61.30 10.20.62.14 10.20.64.14; do ssh \$h date; done \# on jump01
>
> 3\. At 21:00 call the NOC desk, **408-555-0100**. Confirm who is watching authorizations, that the DoS exemption is active, and that ports 23 and 24 are open. Start no traffic before this call.
>
> 4\. On each laptop, and in W04 on each VM too:
>

… (the rest is in the original file)
