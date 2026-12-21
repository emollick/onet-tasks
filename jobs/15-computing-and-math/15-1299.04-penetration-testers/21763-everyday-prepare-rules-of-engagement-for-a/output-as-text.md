# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STR-2026-041\_Attachments\_A\_and\_B\_v1.0.xlsx

[Open the file](output/STR-2026-041_Attachments_A_and_B_v1.0.xlsx) · Excel workbook, 47 KB

**Sheet: Contents**

| Attachments A and B: Target list and test schedule |   |   |
|---|---|---|
| Q4 2026 internal and external penetration test, STR-2026-041 |   |   |
| Version 1.0, November 16, 2026. Issued with the rules of engagement (form IS-114) version 1.0. |   |   |
| Prepared by Austin Delgado, Senior Penetration Tester |   |   |
| Sheet | Count | What it shows |
| A1 Assets in test | 91 | Attachment A. Every asset in the test: address, type of test, restrictions, owner and planned day. |
| A2 Assets left out | 57 | Attachment A. Every other asset in the CMDB export, with the reason it was left out. |
| A3 Web apps in test | 6 | Attachment A. The web applications in the test, with the address and user roles. |
| A4 Web apps left out | 4 | Attachment A. The other applications in the register, with the reason. |
| B1 Schedule |   | Attachment B. Who tests what on each day. |
| B2 Hours by day |   | Attachment B. Planned hours against hours available, what is closed each day, and what happens if work runs over. |
| B3 Coverage |   | Attachment B. Check that every hour of work is in the schedule, and the planning rates. |
| Totals |   |   |
| Assets in the CMDB export | 148 | A1 and A2 together. Matches the November 6 export (148). |
| Hours planned | 175.25 | At the planning rates. |
| Hours available | 213 | Three testers, November 30 to December 17. |
| Hours left for other work | 29.5 | After taking off the hours left over on plant days. All of it falls on December 15, 16 and 17. |
| Sources: test request STR-2026-041 (November 4, 2026), CMDB export (November 6), web application register (November 5), operations calendar (November 6), |   |   |
| outside host permissions (November 9), tester availability and planning rates (July 2026). |   |   |

**Sheet: A1 Assets in test**

| Attachment A1: Assets in the test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every server, network device and appliance that may be tested. Nothing that is not on this sheet or on sheet A3 may be tested. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Internal = tested from inside the company network. External = tested from the internet. Discovery only = find open ports and versions, go no further. Yellow = hosted by an outside company. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Hostname | Internal address | Public address | Site | Class | What it is | System | Environment | Hosted by | Type of test | Restrictions | Owner | Internal hours | External hours | Planned for |
| SFV-10415 | HQDC01 | 10.10.10.11 |   | JBR-HQ | Server | Windows Server 2022 (Domain controller) | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). Test accounts only. Accounts lock after 5 failed sign-ins in 30 minutes. | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10416 | HQDC02 | 10.10.10.12 |   | JBR-HQ | Server | Windows Server 2022 (Domain controller) | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). Test accounts only. Accounts lock after 5 failed sign-ins in 30 minutes. | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10419 | HQFILE01 | 10.10.10.13 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 15, Austin Delgado |
| SFV-10426 | HQFILE02 | 10.10.10.14 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 15, Austin Delgado |
| SFV-10429 | HQPRINT01 | 10.10.10.15 |   | JBR-HQ | Server | Windows Server 2019 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 15, Austin Delgado |
| SFV-10430 | HQSCCM01 | 10.10.10.16 |   | JBR-HQ | Server | Windows Server 2019 (Patch distribution) | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 15, Austin Delgado |
| SFV-10433 | HQCA01 | 10.10.10.17 |   | JBR-HQ | Server | Windows Server 2022 (Internal certificate authority) | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10434 | HQRADIUS01 | 10.10.10.18 |   | JBR-HQ | Server | RHEL 9.4 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10435 | HQSYSLOG01 | 10.10.10.19 |   | JBR-HQ | Server | RHEL 9.4 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 4, Ngozi Simpson |
| SFV-10442 | HQVCENTER01 | 10.10.10.20 |   | JBR-HQ | Server | VMware vCenter 8 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10443 | HQJUMP01 | 10.10.10.21 |   | JBR-HQ | Server | Windows Server 2022 (Admin jump host) | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 0 | Internal: Dec 11, Ngozi Simpson |
| SFV-10449 | HQERPDB01 | 10.10.20.11 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10451 | HQERPDB02 | 10.10.20.12 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10452 | HQERPAPP01 | 10.10.20.13 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10453 | HQERPAPP02 | 10.10.20.14 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10454 | HQERPAPP03 | 10.10.20.15 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10455 | HQERPRPT01 | 10.10.20.16 |   | JBR-HQ | Server | Windows Server 2019 | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 8, Austin Delgado |
| SFV-10457 | HQERPTST01 | 10.10.20.17 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Test | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10464 | HQERPTST02 | 10.10.20.18 |   | JBR-HQ | Server | RHEL 8.10 | Finance / ERP | Test | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10471 | HQAPINV01 | 10.10.20.19 |   | JBR-HQ | Server | Windows Server 2019 (AP invoice scanning) | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10474 | HQTREAS01 | 10.10.20.20 |   | JBR-HQ | Server | Windows Server 2022 (Bank file transfer) | Finance / ERP | Production | On-prem | Internal | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10480 | HQTIMEDB01 | 10.10.30.11 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | On-prem | Internal | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 7, Ingrid Munoz |
| SFV-10481 | HQTIMEAPP01 | 10.10.30.12 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | On-prem | Internal | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 7, Ingrid Munoz |
| SFV-10482 | HQTIMEAPP02 | 10.10.30.13 |   | JBR-HQ | Server | Windows Server 2019 | HR / Time | Production | On-prem | Internal | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 7, Ingrid Munoz |
| SFV-10485 | HQHRFILE01 | 10.10.30.14 |   | JBR-HQ | Server | Windows Server 2022 | HR / Time | Production | On-prem | Internal | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). If payroll, bank or medical records are reached: one masked screenshot, copy nothing. | Astrid Rivera | 1 | 0 | Internal: Dec 7, Austin Delgado |
| SFV-10487 | HQWEBORD01 | 10.10.40.11 | 203.0.113.21 | JBR-HQ | Server | RHEL 9.4 (Customer Order Portal) | Order and shipping | Production | On-prem | Internal + external | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). Server test only. The web application is tested on the staging copy. | Astrid Rivera | 1 | 2 | Internal: Dec 4, Ngozi Simpson<br>External: Dec 3, Ngozi Simpson |
| SFV-10488 | HQWEBORD02 | 10.10.40.12 | 203.0.113.22 | JBR-HQ | Server | RHEL 9.4 (Customer Order Portal) | Order and shipping | Production | On-prem | Internal + external | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). Server test only. The web application is tested on the staging copy. | Astrid Rivera | 1 | 2 | Internal: Dec 4, Ngozi Simpson<br>External: Dec 3, Ngozi Simpson |
| SFV-10491 | HQWEBORDS1 | 10.10.40.13 |   | JBR-HQ | Server | RHEL 9.4 (Customer Order Portal staging) | Order and shipping | Staging | On-prem | Internal | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). | Astrid Rivera | 1 | 0 | Internal: Nov 30, Ingrid Munoz |
| SFV-10498 | HQORDDB01 | 10.10.40.14 |   | JBR-HQ | Server | RHEL 8.10 | Order and shipping | Production | On-prem | Internal | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). | Astrid Rivera | 1 | 0 | Internal: Dec 4, Ngozi Simpson |
| SFV-10505 | HQEDI01 | 10.10.40.15 | 203.0.113.25 | JBR-HQ | Server | Windows Server 2019 (AS2 gateway) | Order and shipping | Production | On-prem | Internal + external | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). | Astrid Rivera | 1 | 2 | Internal: Dec 4, Ngozi Simpson<br>External: Dec 3, Ngozi Simpson |
| SFV-10506 | HQWMS01 | 10.10.40.16 |   | JBR-HQ | Server | Windows Server 2019 (Warehouse management) | Order and shipping | Production | On-prem | Internal | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). | Astrid Rivera | 1 | 0 | Internal: Dec 4, Ngozi Simpson |
| SFV-10508 | HQWEBSUP01 | 10.10.40.21 | 203.0.113.23 | JBR-HQ | Server | RHEL 9.4 (Supplier Quality Portal) | Supplier quality | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Astrid Rivera | 1 | 2 | Internal: Dec 2, Ingrid Munoz<br>External: Dec 7, Ngozi Simpson |
| SFV-10509 | HQSUPDB01 | 10.10.40.22 |   | JBR-HQ | Server | RHEL 9.4 | Supplier quality | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Astrid Rivera | 1 | 0 | Internal: Dec 2, Ingrid Munoz |
| SFV-10510 | HQWEBCAR01 | 10.10.40.23 | 203.0.113.24 | JBR-HQ | Server | RHEL 9.4 (Careers site) | Careers site | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Astrid Rivera | 1 | 2 | Internal: Nov 30, Austin Delgado<br>External: Nov 30, Austin Delgado |
| SFV-10511 | HQINTRA01 | 10.10.40.31 |   | JBR-HQ | Server | Windows Server 2022 | Intranet | Production | On-prem | Internal | Not on Dec 9 (data center patching). Server test only. The Intranet application is not in this test. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10512 | HQINTRA02 | 10.10.40.32 |   | JBR-HQ | Server | Windows Server 2022 | Intranet | Production | On-prem | Internal | Not on Dec 9 (data center patching). Server test only. The Intranet application is not in this test. | Astrid Rivera | 1 | 0 | Internal: Dec 10, Austin Delgado |
| SFV-10519 | HQMAINT01 | 10.10.40.41 |   | JBR-HQ | Server | Windows Server 2019 (Work order application) | Plant maintenance | Production | On-prem | Internal | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). | Astrid Rivera | 1 | 0 | Internal: Dec 7, Austin Delgado |
| SFV-10520 | HQMAINTDB01 | 10.10.40.42 |   | JBR-HQ | Server | Windows Server 2019 | Plant maintenance | Production | On-prem | Internal | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). | Astrid Rivera | 1 | 0 | Internal: Dec 7, Austin Delgado |
| SFV-10523 | HQSFTP01 | 10.10.40.51 | 203.0.113.26 | JBR-HQ | Server | RHEL 9.4 (Partner file exchange) | Core infrastructure | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Bobby Mendoza | 1 | 2 | Internal: Dec 15, Austin Delgado<br>External: Dec 10, Ngozi Simpson |
| SFV-10529 | HQFW01 | 10.10.1.2 | 203.0.113.2 | JBR-HQ | Network | Palo Alto PA-3420 | Core infrastructure | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 2 | Internal: Dec 11, Austin Delgado<br>External: Nov 30, Ngozi Simpson |
| SFV-10530 | HQFW02 | 10.10.1.3 | 203.0.113.3 | JBR-HQ | Network | Palo Alto PA-3420 | Core infrastructure | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 2 | Internal: Dec 11, Austin Delgado<br>External: Nov 30, Ngozi Simpson |
| SFV-10537 | HQVPN01 | 10.10.1.4 | 203.0.113.10 | JBR-HQ | Network | Cisco ASA 5555-X (Remote access VPN) | Core infrastructure | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). Sign-in checks with test accounts only. | Bobby Mendoza | 0.5 | 2 | Internal: Dec 11, Austin Delgado<br>External: Nov 30, Ngozi Simpson |
| SFV-10538 | HQCORE01 | 10.10.1.5 |   | JBR-HQ | Network | Cisco Catalyst 9500 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10541 | HQCORE02 | 10.10.1.6 |   | JBR-HQ | Network | Cisco Catalyst 9500 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10548 | HQSW-1F-01 | 10.10.1.7 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10550 | HQSW-1F-02 | 10.10.1.8 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10551 | HQSW-2F-01 | 10.10.1.9 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10558 | HQSW-2F-02 | 10.10.1.10 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10559 | HQSW-3F-01 | 10.10.1.11 |   | JBR-HQ | Network | Cisco Catalyst 9300 | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10560 | HQWLC01 | 10.10.1.12 |   | JBR-HQ | Network | Cisco 9800-L | Core infrastructure | Production | On-prem | Internal | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 0 | Internal: Dec 11, Austin Delgado |
| SFV-10563 | HQRTR01 | 10.10.1.13 | 203.0.113.4 | JBR-HQ | Network | Cisco ISR 4451 | Core infrastructure | Production | On-prem | Internal + external | Not on Dec 9 (data center patching). | Bobby Mendoza | 0.5 | 2 | Internal: Dec 11, Austin Delgado<br>External: Dec 10, Ngozi Simpson |
| SFV-10565 | HQBKUP01 | 10.10.50.11 |   | JBR-HQ | Appliance | Dell PowerProtect DD6400 (Backup target) | Core infrastructure | Production | On-prem | Internal, discovery only | Not on Dec 9 (data center patching). From inside the network: discovery only, no sign-in attempts. | Bobby Mendoza | 0.25 | 0 | Internal: Dec 16, Austin Delgado |
| SFV-10568 | HQBKUP02 | 10.10.50.12 |   | JBR-HQ | Appliance | Dell PowerProtect DD6400 (Backup target) | Core infrastructure | Production | On-prem | Internal, discovery only | Not on Dec 9 (data center patching). From inside the network: discovery only, no sign-in attempts. | Bobby Mendoza | 0.25 | 0 | Internal: Dec 16, Austin Delgado |
| SFV-10569 | HQBADGE01 | 10.10.50.13 |   | JBR-HQ | Appliance | Lenel LNL-4420 (Door controller, main lobby) | Core infrastructure | Production | On-prem | Internal, discovery only | Not on Dec 9 (data center patching). From inside the network: discovery only, no sign-in attempts. | Bobby Mendoza | 0.25 | 0 | Internal: Dec 16, Austin Delgado |
| SFV-10572 | HQBADGE02 | 10.10.50.14 |   | JBR-HQ | Appliance | Lenel LNL-4420 (Door controller, data center) | Core infrastructure | Production | On-prem | Internal, discovery only | Not on Dec 9 (data center patching). From inside the network: discovery only, no sign-in attempts. | Bobby Mendoza | 0.25 | 0 | Internal: Dec 16, Austin Delgado |
| SFV-10575 | HQUPS01 | 10.10.50.15 |   | JBR-HQ | Appliance | APC Symmetra PX | Core infrastructure | Production | On-prem | Internal, discovery only | Not on Dec 9 (data center patching). From inside the network: discovery only, no sign-in attempts. | Bobby Mendoza | 0.25 | 0 | Internal: Dec 16, Austin Delgado |

… (36 more rows in the original file)

**Sheet: A2 Assets left out**

| Attachment A2: Assets left out of the test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every asset in the November 6, 2026 CMDB export that is not on sheet A1. No test traffic may be sent to any of these. |   |   |   |   |   |   |   |   |   |   |   |
| Where more than one reason applies, the first one in section 3 of the test request is shown. |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Hostname | Internal address | Public address | Site | Class | System | Status | Hosted by | Rule | Category | Reason left out |
| SFV-10728 | BLY-DC01 | 10.40.10.11 |   | BLY-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10730 | BLY-FILE01 | 10.40.10.12 |   | BLY-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10732 | BLY-MES01 | 10.40.10.13 |   | BLY-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10733 | BLY-CORE01 | 10.40.1.2 |   | BLY-PLANT | Network | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10736 | BLY-RTR01 | 10.40.1.3 |   | BLY-PLANT | Network | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10737 | BLY-LBLPRT01 | 10.40.50.11 |   | BLY-PLANT | Appliance | Plant office | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10739 | BLY-OTFW01 | 10.40.1.40 |   | BLY-PLANT | Network | Plant controls | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10741 | BLY-HIST01 | 10.40.200.12 |   | BLY-PLANT | Server | Plant controls | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10744 | BLY-HMI01 | 10.40.200.13 |   | BLY-PLANT | OT | Plant controls | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10747 | BLY-HMI02 | 10.40.200.14 |   | BLY-PLANT | OT | Plant controls | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10754 | BLY-OFFICE-PCS | 10.40.100.0/23 |   | BLY-PLANT | Endpoint pool | Workstations | In Service | On-prem | 1 | Other site | Blytheville is not in this test. It was tested in May. |
| SFV-10761 | SIK-DC01 | 10.60.10.11 |   | SIK-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10762 | SIK-FILE01 | 10.60.10.12 |   | SIK-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10764 | SIK-MES01 | 10.60.10.13 |   | SIK-PLANT | Server | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10765 | SIK-CORE01 | 10.60.1.2 |   | SIK-PLANT | Network | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10767 | SIK-RTR01 | 10.60.1.3 |   | SIK-PLANT | Network | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10769 | SIK-LBLPRT01 | 10.60.50.11 |   | SIK-PLANT | Appliance | Plant office | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10771 | SIK-OTFW01 | 10.60.1.40 |   | SIK-PLANT | Network | Plant controls | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10772 | SIK-HIST01 | 10.60.200.12 |   | SIK-PLANT | Server | Plant controls | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10774 | SIK-HMI01 | 10.60.200.13 |   | SIK-PLANT | OT | Plant controls | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10775 | SIK-HMI02 | 10.60.200.14 |   | SIK-PLANT | OT | Plant controls | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10782 | SIK-OFFICE-PCS | 10.60.100.0/23 |   | SIK-PLANT | Endpoint pool | Workstations | In Service | On-prem | 1 | Other site | Sikeston is not in this test. It was tested in May. |
| SFV-10784 | MEM-DC01 | 10.50.10.11 |   | MEM-DC | Server | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10786 | MEM-FILE01 | 10.50.10.12 |   | MEM-DC | Server | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10793 | MEM-WMS01 | 10.50.10.13 |   | MEM-DC | Server | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10796 | MEM-CORE01 | 10.50.1.2 |   | MEM-DC | Network | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10797 | MEM-SW-DOCK01 | 10.50.1.3 |   | MEM-DC | Network | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10798 | MEM-RTR01 | 10.50.1.4 |   | MEM-DC | Network | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10805 | MEM-LBLPRT01 | 10.50.50.11 |   | MEM-DC | Appliance | Plant office | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10806 | MEM-OFFICE-PCS | 10.50.100.0/23 |   | MEM-DC | Endpoint pool | Workstations | In Service | On-prem | 1 | Other site | Memphis is not in this test. It was tested in May. |
| SFV-10446 | HQFILE00 | 10.10.10.30 |   | JBR-HQ | Server | Core infrastructure | Retired | On-prem | 2 | Not In Service | The CMDB shows it as retired. |
| SFV-10448 | HQWSUS01 | 10.10.10.31 |   | JBR-HQ | Server | Core infrastructure | Retired | On-prem | 2 | Not In Service | The CMDB shows it as retired. |
| SFV-10476 | HQERPDR01 | 10.10.20.41 |   | JBR-HQ | Server | Finance / ERP | Standby | On-prem | 2 | Not In Service | The CMDB shows it as standby. |
| SFV-10479 | HQERPDR02 | 10.10.20.42 |   | JBR-HQ | Server | Finance / ERP | Standby | On-prem | 2 | Not In Service | The CMDB shows it as standby. |
| SFV-10486 | HQTIMEOLD | 10.10.30.25 |   | JBR-HQ | Server | HR / Time | Retired | On-prem | 2 | Not In Service | The CMDB shows it as retired. |
| SFV-10526 | HQRECIPE01 | 10.10.40.61 |   | JBR-HQ | Server | Recipe viewer | Retired | On-prem | 2 | Not In Service | The CMDB shows it as retired. |
| SFV-10564 | HQSW-3F-02 | 10.10.1.20 |   | JBR-HQ | Network | Core infrastructure | Retired | On-prem | 2 | Not In Service | The CMDB shows it as retired. |
| SFV-10646 | JBP-OTFW01 | 10.20.1.40 |   | JBR-PLANT | Network | Plant controls | In Service | On-prem | 3 | Plant controls | Plant controls firewall. Nothing is to be sent to it. |
| SFV-10647 | JBP-HIST01 | 10.20.200.12 |   | JBR-PLANT | Server | Plant controls | In Service | On-prem | 3 | Plant controls | Its address is in 10.20.200.0/22, the plant controls range. Nothing is to be sent to it. |
| SFV-10654 | JBP-HMI01 | 10.20.200.13 |   | JBR-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.20.200.0/22. Nothing is to be sent to it. |
| SFV-10655 | JBP-HMI02 | 10.20.200.14 |   | JBR-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.20.200.0/22. Nothing is to be sent to it. |
| SFV-10662 | JBP-PLC-PK01 | 10.20.201.15 |   | JBR-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.20.200.0/22. Nothing is to be sent to it. |
| SFV-10663 | JBP-PLC-PK02 | 10.20.201.16 |   | JBR-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.20.200.0/22. Nothing is to be sent to it. |
| SFV-10665 | JBP-PLC-NH3 | 10.20.202.17 |   | JBR-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.20.200.0/22. Nothing is to be sent to it. |
| SFV-10716 | PGD-OTFW01 | 10.30.1.40 |   | PGD-PLANT | Network | Plant controls | In Service | On-prem | 3 | Plant controls | Plant controls firewall. Nothing is to be sent to it. |
| SFV-10717 | PGD-HIST01 | 10.30.200.12 |   | PGD-PLANT | Server | Plant controls | In Service | On-prem | 3 | Plant controls | Its address is in 10.30.200.0/22, the plant controls range. Nothing is to be sent to it. |
| SFV-10719 | PGD-HMI01 | 10.30.200.13 |   | PGD-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.30.200.0/22. Nothing is to be sent to it. |
| SFV-10721 | PGD-HMI02 | 10.30.200.14 |   | PGD-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.30.200.0/22. Nothing is to be sent to it. |
| SFV-10724 | PGD-PLC-PK01 | 10.30.201.15 |   | PGD-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.30.200.0/22. Nothing is to be sent to it. |
| SFV-10726 | PGD-PLC-NH3 | 10.30.202.16 |   | PGD-PLANT | OT | Plant controls | In Service | On-prem | 3 | Plant controls | Classed OT, and its address is in 10.30.200.0/22. Nothing is to be sent to it. |
| SFV-10596 | SFVHRSS01 | (none) | 198.51.100.140 | JBR-HQ | Server | HR self-service | In Service | BrightLedger HR | 4 | No permission from host | BrightLedger HR refused permission on October 20, 2026 (case 771904). |
| SFV-10599 | SFVDOCK01 | (none) | 198.51.100.201 | JBR-HQ | Server | Carrier dock scheduling | In Service | Meridian Freight Systems | 4 | No permission from host | Meridian Freight Systems has not decided (ticket 48213). Can be added by amendment if it gives signed permission. |
| SFV-10600 | SFVDOCK02 | (none) | 198.51.100.202 | JBR-HQ | Server | Carrier dock scheduling | In Service | Meridian Freight Systems | 4 | No permission from host | Meridian Freight Systems has not decided (ticket 48213). Can be added by amendment if it gives signed permission. |
| SFV-10585 | HQ-DESKTOPS | 10.10.100.0/22 |   | JBR-HQ | Endpoint pool | Workstations | In Service | On-prem | 5 | Endpoint pool | Desktops and phones are covered by the workstation test in February. |
| SFV-10587 | HQ-PHONES | 10.10.108.0/22 |   | JBR-HQ | Endpoint pool | Voice | In Service | On-prem | 5 | Endpoint pool | Desktops and phones are covered by the workstation test in February. |
| SFV-10672 | JBP-OFFICE-PCS | 10.20.100.0/23 |   | JBR-PLANT | Endpoint pool | Workstations | In Service | On-prem | 5 | Endpoint pool | Desktops and phones are covered by the workstation test in February. |

… (1 more rows in the original file)

**Sheet: A3 Web apps in test**

| Attachment A3: Web applications in the test |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each application is tested at the address shown here, once for each user role. The servers behind it are tested separately and are on sheet A1. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| App ID | Application | Address to test | Environment | User roles to test | Servers | Number of roles | System | Last tested | Last major release | Why it is in | Restrictions | Hours | Planned for |
| APP-01 | Grower Portal | https://growers.stfrancisvalleyfoods.com | Production | Grower<br>Field representative<br>Portal administrator | SFVGROW01<br>SFVGROW02 | 3 | Grower portal | 2025-08-21 | 2026-02-12 | Last tested more than 12 months before November 30, 2026 | Only Dec 7–11, 08:00–18:00 Central, from 203.0.113.250 and 203.0.113.251 (Tallgrass permission TCH-PT-26-0388). From the internet only. No load testing. Change only records that belong to the test accounts. | 15 | Austin Delgado: Dec 7, Dec 9<br>Ingrid Munoz: Dec 9 |
| APP-02 | Customer Order Portal | https://orders-stg.stfrancisvalleyfoods.com | Staging (same build as production) | Buyer<br>Customer administrator<br>Customer service | HQWEBORDS1 | 3 | Order and shipping | 2025-10-09 | 2026-07-19 | Last tested more than 12 months before November 30, 2026 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). Test at the staging address only, not the production site. | 15 | Ingrid Munoz: Nov 30, Dec 1, Dec 2 |
| APP-03 | Supplier Quality Portal | https://suppliers.stfrancisvalleyfoods.com | Production | Supplier<br>QA reviewer | HQWEBSUP01<br>HQSUPDB01 | 2 | Supplier quality | 2025-09-18 | 2025-06-08 | Last tested more than 12 months before November 30, 2026 | Not on Dec 9 (data center patching). Production system: change only records that belong to the test accounts. | 12 | Ingrid Munoz: Dec 3, Dec 4 |
| APP-04 | Careers Site | https://careers.stfrancisvalleyfoods.com | Production | Applicant<br>Recruiter | HQWEBCAR01 | 2 | Careers site | 2026-02-26 | 2026-08-16 | Tested less than 12 months ago, but has had a major release since | Not on Dec 9 (data center patching). Production system: change only records that belong to the test accounts. | 12 | Austin Delgado: Dec 1, Dec 2, Dec 3, Dec 4 |
| APP-05 | Time and Attendance | https://time.sfvf.internal | Production | Employee<br>Supervisor<br>Payroll clerk | HQTIMEAPP01<br>HQTIMEAPP02<br>HQTIMEDB01 | 3 | HR / Time | 2025-05-14 | 2025-11-02 | Last tested more than 12 months before November 30, 2026 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). Production system: change only records that belong to the test accounts. If payroll records are reached: one masked screenshot, copy nothing. | 15 | Ingrid Munoz: Dec 7, Dec 8, Dec 10 |
| APP-09 | Plant Maintenance Work Orders | https://maint.sfvf.internal | Production | Technician<br>Planner | HQMAINT01<br>HQMAINTDB01 | 2 | Plant maintenance | 2024-11-13 | 2025-03-30 | Last tested more than 12 months before November 30, 2026 | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). Production system: change only records that belong to the test accounts. | 12 | Ingrid Munoz: Dec 15, Dec 16 |
| Total | 6 |   |   |   |   | 15 |   |   |   |   |   | 81 |   |

**Sheet: A4 Web apps left out**

| Attachment A4: Web applications left out of the test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The other applications in the register. These addresses are not to be tested. |   |   |   |   |   |   |   |   |
| App ID | Application | Address | Servers | Hosted by | Last tested | Last major release | Status | Reason left out |
| APP-06 | HR Self-Service | https://sfvf.brightledger-hr.example | SFVHRSS01 | BrightLedger HR | Never | 2026-09-01 | In use | BrightLedger HR refused permission on October 20, 2026 (case 771904). Its server is out too. |
| APP-07 | Carrier Dock Scheduling | https://sfvf.meridianfreight.example | SFVDOCK01, SFVDOCK02 | Meridian Freight Systems | Never | 2026-06-28 | In use | Meridian Freight Systems has not decided (ticket 48213). Its servers are out too. Can be added by amendment if it gives signed permission. |
| APP-08 | Intranet | https://home.sfvf.internal | HQINTRA01, HQINTRA02 | On-prem | 2026-04-23 | 2025-12-07 | In use | Tested April 23, 2026, which is less than 12 months before November 30, and no major release since. Its two servers, HQINTRA01 and HQINTRA02, are still tested. |
| APP-10 | Recipe Viewer | http://recipes.sfvf.internal | HQRECIPE01 | On-prem | 2023-10-04 | 2021-04-11 | Retired 2026-01-30 | Retired on January 30, 2026. Its server is retired too. |

**Sheet: B1 Schedule**

| Attachment B1: Test schedule, November 30 to December 18, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One line for each tester, day and block of work. Testing is between 08:00 and 17:00 Central. Hours are hands-on testing hours. |   |   |   |   |   |   |   |   |   |   |
| Yellow = tester on site at a plant all day. Gray = no testing planned (time kept in reserve, or clean-up). |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Tester | Site | Working from | System | Type of work | What is tested | Number of targets | Hours | Limits that apply |
| 2026-11-30 | Mon | Austin Delgado | JBR-HQ | HQ, inside the network | Careers site | Internal, servers | HQWEBCAR01 | 1 | 1 | Not on Dec 9 (data center patching). |
| 2026-11-30 | Mon | Austin Delgado | JBR-HQ | Test circuit, internet side | Careers site | External | HQWEBCAR01 | 1 | 2 | Not on Dec 9 (data center patching). |
| 2026-11-30 | Mon | Ngozi Simpson | JBR-HQ | Test circuit, internet side | Core infrastructure | External | HQFW01, HQFW02, HQVPN01 | 3 | 6 | Not on Dec 9 (data center patching). |
| 2026-11-30 | Mon | Ingrid Munoz | JBR-HQ | HQ, inside the network | Order and shipping | Internal, servers | HQWEBORDS1 | 1 | 1 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-11-30 | Mon | Ingrid Munoz | JBR-HQ | HQ, inside the network | Order and shipping | Web application | Customer Order Portal (APP-02) on staging | 1 | 5 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-12-01 | Tue | Austin Delgado | JBR-HQ | HQ, inside the network | Careers site | Web application | Careers Site (APP-04) | 1 | 3 | Not on Dec 9 (data center patching). |
| 2026-12-01 | Tue | Ingrid Munoz | JBR-HQ | HQ, inside the network | Order and shipping | Web application | Customer Order Portal (APP-02) on staging | 1 | 6 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-12-02 | Wed | Austin Delgado | JBR-HQ | HQ, inside the network | Careers site | Web application | Careers Site (APP-04) | 1 | 3 | Not on Dec 9 (data center patching). |
| 2026-12-02 | Wed | Ingrid Munoz | JBR-HQ | HQ, inside the network | Order and shipping | Web application | Customer Order Portal (APP-02) on staging | 1 | 4 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-12-02 | Wed | Ingrid Munoz | JBR-HQ | HQ, inside the network | Supplier quality | Internal, servers | HQWEBSUP01, HQSUPDB01 | 2 | 2 | Not on Dec 9 (data center patching). |
| 2026-12-03 | Thu | Austin Delgado | JBR-HQ | HQ, inside the network | Careers site | Web application | Careers Site (APP-04) | 1 | 3 | Not on Dec 9 (data center patching). |
| 2026-12-03 | Thu | Ngozi Simpson | JBR-HQ | Test circuit, internet side | Order and shipping | External | HQWEBORD01, HQWEBORD02, HQEDI01 | 3 | 6 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-12-03 | Thu | Ingrid Munoz | JBR-HQ | HQ, inside the network | Supplier quality | Web application | Supplier Quality Portal (APP-03) | 1 | 6 | Not on Dec 9 (data center patching). |
| 2026-12-04 | Fri | Austin Delgado | JBR-HQ | HQ, inside the network | Careers site | Web application | Careers Site (APP-04) | 1 | 3 | Not on Dec 9 (data center patching). |
| 2026-12-04 | Fri | Ngozi Simpson | JBR-HQ | HQ, inside the network | Order and shipping | Internal, servers | HQWEBORD01, HQWEBORD02, HQORDDB01, HQEDI01, HQWMS01 | 5 | 5 | Not on Dec 9 (data center patching) and not from Dec 14 on (holiday shipping peak). |
| 2026-12-04 | Fri | Ngozi Simpson | JBR-HQ | HQ, inside the network | Core infrastructure | Internal, servers | HQSYSLOG01 | 1 | 1 | Not on Dec 9 (data center patching). |
| 2026-12-04 | Fri | Ingrid Munoz | JBR-HQ | HQ, inside the network | Supplier quality | Web application | Supplier Quality Portal (APP-03) | 1 | 6 | Not on Dec 9 (data center patching). |
| 2026-12-07 | Mon | Austin Delgado | JBR-HQ | Test circuit, internet side | Grower portal | Web application | Grower Portal (APP-01) | 1 | 3 | Only Dec 7–11, 08:00–18:00 Central, from 203.0.113.250 and 203.0.113.251 (Tallgrass permission TCH-PT-26-0388). |
| 2026-12-07 | Mon | Austin Delgado | JBR-HQ | HQ, inside the network | Plant maintenance | Internal, servers | HQMAINT01, HQMAINTDB01 | 2 | 2 | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). |
| 2026-12-07 | Mon | Austin Delgado | JBR-HQ | HQ, inside the network | HR / Time | Internal, servers | HQHRFILE01 | 1 | 1 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). |
| 2026-12-07 | Mon | Ngozi Simpson | JBR-HQ | Test circuit, internet side | Grower portal | External | SFVGROW01, SFVGROW02 | 2 | 4 | Only Dec 7–11, 08:00–18:00 Central, from 203.0.113.250 and 203.0.113.251 (Tallgrass permission TCH-PT-26-0388). |
| 2026-12-07 | Mon | Ngozi Simpson | JBR-HQ | Test circuit, internet side | Supplier quality | External | HQWEBSUP01 | 1 | 2 | Not on Dec 9 (data center patching). |
| 2026-12-07 | Mon | Ingrid Munoz | JBR-HQ | HQ, inside the network | HR / Time | Internal, servers | HQTIMEDB01, HQTIMEAPP01, HQTIMEAPP02 | 3 | 3 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). |
| 2026-12-07 | Mon | Ingrid Munoz | JBR-HQ | HQ, inside the network | HR / Time | Web application | Time and Attendance (APP-05) | 1 | 3 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). |
| 2026-12-08 | Tue | Austin Delgado | JBR-HQ | HQ, inside the network | Finance / ERP | Internal, servers | HQERPDB01, HQERPDB02, HQERPAPP01, HQERPAPP02, HQERPAPP03, HQERPRPT01 | 6 | 6 | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). |
| 2026-12-08 | Tue | Ngozi Simpson | PGD-PLANT | On site, Paragould plant | Plant office | Internal, servers | PGD-DC01, PGD-FILE01, PGD-MES01, PGD-LIMS01, PGD-LABEL01, PGD-SCALE01 | 6 | 6 | Only Dec 8–10, with the tester on site. |
| 2026-12-08 | Tue | Ingrid Munoz | JBR-HQ | HQ, inside the network | HR / Time | Web application | Time and Attendance (APP-05) | 1 | 6 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). |
| 2026-12-09 | Wed | Austin Delgado | JBR-HQ | Test circuit, internet side | Grower portal | Web application | Grower Portal (APP-01) | 1 | 6 | Only Dec 7–11, 08:00–18:00 Central, from 203.0.113.250 and 203.0.113.251 (Tallgrass permission TCH-PT-26-0388). |
| 2026-12-09 | Wed | Ngozi Simpson | PGD-PLANT | On site, Paragould plant | Plant office | Internal, network devices | PGD-CORE01, PGD-SW-OFF01, PGD-SW-DOCK01, PGD-RTR01 | 4 | 2 | Only Dec 8–10, with the tester on site. |
| 2026-12-09 | Wed | Ngozi Simpson | PGD-PLANT | On site, Paragould plant | Plant office | Internal, discovery only | PGD-LBLPRT01, PGD-BADGE01, PGD-CLOCK01 | 3 | 0.75 | Only Dec 8–10, with the tester on site. |
| 2026-12-09 | Wed | Ingrid Munoz | JBR-HQ | Test circuit, internet side | Grower portal | Web application | Grower Portal (APP-01) | 1 | 6 | Only Dec 7–11, 08:00–18:00 Central, from 203.0.113.250 and 203.0.113.251 (Tallgrass permission TCH-PT-26-0388). |
| 2026-12-10 | Thu | Austin Delgado | JBR-HQ | HQ, inside the network | Finance / ERP | Internal, servers | HQERPTST01, HQERPTST02, HQAPINV01, HQTREAS01 | 4 | 4 | Not Nov 30–Dec 4 (month-end close) or Dec 9 (data center patching). |
| 2026-12-10 | Thu | Austin Delgado | JBR-HQ | HQ, inside the network | Intranet | Internal, servers | HQINTRA01, HQINTRA02 | 2 | 2 | Not on Dec 9 (data center patching). |
| 2026-12-10 | Thu | Ngozi Simpson | JBR-HQ | Test circuit, internet side | Core infrastructure | External | HQRTR01, HQSFTP01, HQ-MAILGW01 | 3 | 6 | Not on Dec 9 (data center patching). |
| 2026-12-10 | Thu | Ingrid Munoz | JBR-HQ | HQ, inside the network | HR / Time | Web application | Time and Attendance (APP-05) | 1 | 6 | Not Dec 2–3 or Dec 16–17 (payroll runs) or Dec 9 (data center patching). |
| 2026-12-11 | Fri | Austin Delgado | JBR-HQ | HQ, inside the network | Core infrastructure | Internal, network devices | HQFW01, HQFW02, HQVPN01, HQRTR01, HQCORE01, HQCORE02, HQSW-1F-01, HQSW-1F-02, HQSW-2F-01, HQSW-2F-02, HQSW-3F-01, HQWLC01 | 12 | 6 | Not on Dec 9 (data center patching). |
| 2026-12-11 | Fri | Ngozi Simpson | JBR-HQ | HQ, inside the network | Core infrastructure | Internal, servers | HQDC01, HQDC02, HQCA01, HQRADIUS01, HQVCENTER01, HQJUMP01 | 6 | 6 | Not on Dec 9 (data center patching). |
| 2026-12-14 | Mon | Austin Delgado | JBR-PLANT | On site, Jonesboro plant | Plant office | Internal, servers | JBP-SCALE01, JBP-CAM01 | 2 | 2 | Only Dec 14–16, with the tester on site. |
| 2026-12-14 | Mon | Austin Delgado | JBR-PLANT | On site, Jonesboro plant | Plant office | Internal, network devices | JBP-CORE01, JBP-SW-OFF01, JBP-SW-OFF02, JBP-SW-DOCK01, JBP-SW-LAB01, JBP-RTR01 | 6 | 3 | Only Dec 14–16, with the tester on site. |
| 2026-12-14 | Mon | Ngozi Simpson | JBR-PLANT | On site, Jonesboro plant | Plant office | Internal, servers | JBP-DC01, JBP-FILE01, JBP-MES01, JBP-MESDB01, JBP-LABEL01 | 5 | 5 | Only Dec 14–16, with the tester on site. |
| 2026-12-15 | Tue | Austin Delgado | JBR-HQ | HQ, inside the network | Core infrastructure | Internal, servers | HQFILE01, HQFILE02, HQPRINT01, HQSCCM01, HQSFTP01 | 5 | 5 | Not on Dec 9 (data center patching). |
| 2026-12-15 | Tue | Ngozi Simpson | JBR-PLANT | On site, Jonesboro plant | Plant office | Internal, servers | JBP-LIMS01, JBP-LIMSDB01 | 2 | 2 | Only Dec 14–16, with the tester on site. |
| 2026-12-15 | Tue | Ngozi Simpson | JBR-PLANT | On site, Jonesboro plant | Plant office | Internal, discovery only | JBP-LBLPRT01, JBP-LBLPRT02, JBP-BADGE01, JBP-CLOCK01 | 4 | 1 | Only Dec 14–16, with the tester on site. |
| 2026-12-15 | Tue | Ingrid Munoz | JBR-HQ | HQ, inside the network | Plant maintenance | Web application | Plant Maintenance Work Orders (APP-09) | 1 | 6 | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). |
| 2026-12-16 | Wed | Austin Delgado | JBR-HQ | HQ, inside the network | Core infrastructure | Internal, discovery only | HQBKUP01, HQBKUP02, HQBADGE01, HQBADGE02, HQUPS01, HQ-MAILGW01 | 6 | 1.5 | Not on Dec 9 (data center patching). |
| 2026-12-16 | Wed | Ngozi Simpson |   |   |   | Reserve | Reserve. First call: Jonesboro plant, last day it may be tested |   | 0 | Only work on sheet A1 or A3 that is allowed on this day. |
| 2026-12-16 | Wed | Ingrid Munoz | JBR-HQ | HQ, inside the network | Plant maintenance | Web application | Plant Maintenance Work Orders (APP-09) | 1 | 6 | Not Dec 8–11 (Paragould maintenance work) or Dec 9 (data center patching). |
| 2026-12-17 | Thu | Austin Delgado |   |   |   | Reserve | Reserve for work that has run over |   | 0 | Only work on sheet A1 or A3 that is allowed on this day. |
| 2026-12-17 | Thu | Ngozi Simpson |   |   |   | Reserve | Reserve for work that has run over |   | 0 | Only work on sheet A1 or A3 that is allowed on this day. |
| 2026-12-17 | Thu | Ingrid Munoz |   |   |   | Reserve | Reserve for work that has run over |   | 0 | Only work on sheet A1 or A3 that is allowed on this day. |
| 2026-12-18 | Fri | Austin Delgado |   |   |   | Clean-up, no testing | Remove tools, confirm test accounts are disabled, file evidence |   | 0 | No testing. |
| 2026-12-18 | Fri | Ngozi Simpson |   |   |   | Clean-up, no testing | Remove tools, confirm test accounts are disabled, file evidence |   | 0 | No testing. |
| 2026-12-18 | Fri | Ingrid Munoz |   |   |   | Clean-up, no testing | Remove tools, confirm test accounts are disabled, file evidence |   | 0 | No testing. |
| Total |   |   |   |   |   |   |   |   | 175.25 |   |

**Sheet: B2 Hours by day**

| Attachment B2: Planned hours against hours available |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Available hours are from the tester availability file. Planned hours are added up from sheet B1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Austin Delgado |   |   | Ngozi Simpson |   |   | Ingrid Munoz |   |   | All testers |   |   | Plant days |   |
| Date | Day | Available | Planned | Left | Available | Planned | Left | Available | Planned | Left | Available | Planned | Left | Left over at a plant\* | What is closed, or open only on certain days |
| 2026-11-30 | Mon | 3 | 3 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 15 | 15 | 0 | 0 | Finance / ERP closed (month-end close). |
| 2026-12-01 | Tue | 3 | 3 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 9 | 9 | 0 | 0 | Finance / ERP closed. Simpson at training. |
| 2026-12-02 | Wed | 3 | 3 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 9 | 9 | 0 | 0 | Finance / ERP and HR / Time closed (payroll). Simpson at training. |
| 2026-12-03 | Thu | 3 | 3 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 15 | 15 | 0 | 0 | Finance / ERP and HR / Time closed (payroll). |
| 2026-12-04 | Fri | 3 | 3 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 15 | 15 | 0 | 0 | Finance / ERP closed. Send the 24-hour notice to Tallgrass today. |
| 2026-12-07 | Mon | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 18 | 18 | 0 | 0 | Grower portal opens (Dec 7–11 only). |
| 2026-12-08 | Tue | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 18 | 18 | 0 | 0 | Paragould plant opens (Dec 8–10 only). Plant maintenance system closed. |
| 2026-12-09 | Wed | 6 | 6 | 0 | 6 | 2.75 | 3.25 | 6 | 6 | 0 | 18 | 14.75 | 3.25 | 3.25 | All HQ systems except the grower portal closed (data center patching). Only the grower portal and Paragould can be tested. Plant maintenance system closed. |
| 2026-12-10 | Thu | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 18 | 18 | 0 | 0 | Last day for Paragould. Plant maintenance system closed. |
| 2026-12-11 | Fri | 6 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 12 | 12 | 0 | 0 | Last day for the grower portal and for Order and shipping. Plant maintenance system closed. Munoz on leave. |
| 2026-12-14 | Mon | 6 | 5 | 1 | 6 | 5 | 1 | 0 | 0 | 0 | 12 | 10 | 2 | 2 | Jonesboro plant opens (Dec 14–16 only). Order and shipping closed until after the test. Munoz on leave. |
| 2026-12-15 | Tue | 6 | 5 | 1 | 6 | 3 | 3 | 6 | 6 | 0 | 18 | 14 | 4 | 3 | Order and shipping closed. |
| 2026-12-16 | Wed | 6 | 1.5 | 4.5 | 6 | 0 | 6 | 6 | 6 | 0 | 18 | 7.5 | 10.5 | 0 | Last day for the Jonesboro plant. HR / Time closed (payroll). Order and shipping closed. |
| 2026-12-17 | Thu | 6 | 0 | 6 | 6 | 0 | 6 | 6 | 0 | 6 | 18 | 0 | 18 | 0 | HR / Time and Order and shipping closed. Last day of testing. |
| 2026-12-18 | Fri | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No testing. Clean-up. |
| Total |   | 69 | 56.5 | 12.5 | 72 | 52.75 | 19.25 | 72 | 66 | 6 | 213 | 175.25 | 37.75 | 8.25 |   |
| Hours left that other work can use |   |   |   |   |   |   |   |   |   |   |   |   | 29.5 |   | Total left, less the hours left over at a plant. |
| \* Yellow = on site at a plant. A tester at a plant is there all day and tests nothing else, so these hours cannot be used for other work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If work runs over |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work |   |   |   | Time to finish it |   |   |   | What moves to make room |   |   |   |   |   |   |   |
| Grower portal |   |   |   | Dec 10 or 11, Austin |   |   |   | Austin takes it, and his HQ work that day moves to Dec 15–17. After Dec 11 a new Tallgrass request would be needed. |   |   |   |   |   |   |   |
| Paragould plant |   |   |   | Dec 10, Ngozi on site |   |   |   | Her external tests (HQRTR01, HQSFTP01, HQ-MAILGW01) move to Dec 16 or 17. |   |   |   |   |   |   |   |
| Order and shipping |   |   |   | By Dec 11 |   |   |   | Already planned to finish by Dec 4. Austin takes any overrun on Dec 8, 10 or 11; his work moves to Dec 15–17. |   |   |   |   |   |   |   |
| Time and Attendance, HR / Time |   |   |   | Dec 11 or Dec 15 |   |   |   | Planned to finish by Dec 10. Austin takes it on Dec 11, or Ingrid on Dec 15; her Plant Maintenance test then runs to Dec 17. |   |   |   |   |   |   |   |
| Jonesboro plant |   |   |   | Dec 16, Ngozi on site |   |   |   | Nothing. She is in reserve that day. |   |   |   |   |   |   |   |
| Everything else |   |   |   | Dec 15–17 |   |   |   | Nothing. Reserve time is used. |   |   |   |   |   |   |   |

**Sheet: B3 Coverage**

| Attachment B3: Check that all the work is in the schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours needed come from sheets A1 and A3 at the planning rates below. Hours planned come from sheet B1. The difference should be zero on every line. |   |   |   |   |   |   |   |   |   |   |   |
| System | Site | Internal needed | Internal planned | External needed | External planned | Web app needed | Web app planned | Total needed | Difference | First day tested | Last day tested |
| Core infrastructure | JBR-HQ | 19.5 | 19.5 | 12 | 12 | 0 | 0 | 31.5 | 0 | 2026-11-30 | 2026-12-16 |
| Finance / ERP | JBR-HQ | 10 | 10 | 0 | 0 | 0 | 0 | 10 | 0 | 2026-12-08 | 2026-12-10 |
| HR / Time | JBR-HQ | 4 | 4 | 0 | 0 | 15 | 15 | 19 | 0 | 2026-12-07 | 2026-12-10 |
| Order and shipping | JBR-HQ | 6 | 6 | 6 | 6 | 15 | 15 | 27 | 0 | 2026-11-30 | 2026-12-04 |
| Supplier quality | JBR-HQ | 2 | 2 | 2 | 2 | 12 | 12 | 16 | 0 | 2026-12-02 | 2026-12-07 |
| Careers site | JBR-HQ | 1 | 1 | 2 | 2 | 12 | 12 | 15 | 0 | 2026-11-30 | 2026-12-04 |
| Intranet | JBR-HQ | 2 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 2026-12-10 | 2026-12-10 |
| Plant maintenance | JBR-HQ | 2 | 2 | 0 | 0 | 12 | 12 | 14 | 0 | 2026-12-07 | 2026-12-16 |
| Grower portal | JBR-HQ | 0 | 0 | 4 | 4 | 15 | 15 | 19 | 0 | 2026-12-07 | 2026-12-09 |
| Plant office | PGD-PLANT | 8.75 | 8.75 | 0 | 0 | 0 | 0 | 8.75 | 0 | 2026-12-08 | 2026-12-09 |
| Plant office | JBR-PLANT | 13 | 13 | 0 | 0 | 0 | 0 | 13 | 0 | 2026-12-14 | 2026-12-15 |
| Total |   | 68.25 | 68.25 | 26 | 26 | 81 | 81 | 175.25 | 0 |   |   |
| Hours needed |   | 175.25 |   |   |   |   |   |   |   |   |   |
| Hours available |   | 213 |   |   |   |   |   |   |   |   |   |
| Hours left that other work can use |   | 29.5 |   |   |   |   |   |   |   |   |   |
| Planning rate (revised July 2026) | Per | Hours |   |   |   |   |   |   |   |   |   |
| Internal test, server | server | 1 |   |   |   |   |   |   |   |   |   |
| Internal test, network device | device | 0.5 |   |   |   |   |   |   |   |   |   |
| Internal discovery only, appliance | appliance | 0.25 |   |   |   |   |   |   |   |   |   |
| External test | public address | 2 |   |   |   |   |   |   |   |   |   |
| Web application test, base | application | 6 |   |   |   |   |   |   |   |   |   |
| Web application test, per user role | role | 3 |   |   |   |   |   |   |   |   |   |

## STR-2026-041\_IS-114\_Rules\_of\_Engagement\_v1.0.docx

[Open the file](output/STR-2026-041_IS-114_Rules_of_Engagement_v1.0.docx) · Word document, 45 KB

**Rules of Engagement: Penetration Test**

| Test name                 | Q4 2026 internal and external penetration test                                                        |
|---------------------------|-------------------------------------------------------------------------------------------------------|
| Request number            | STR-2026-041                                                                                          |
| Document version and date | Version 1.0, November 16, 2026                                                                        |
| Prepared by               | Austin Delgado, Senior Penetration Tester                                                             |
| Test dates                | November 30, 2026 to December 18, 2026 (last day of testing December 17; December 18 is for clean-up) |

#### 1. Purpose

The audit committee asks for a penetration test of headquarters and at least two plants every year. In a penetration test, our own testers try to break in, under agreed limits, so that weaknesses can be fixed before someone else uses them. Blytheville, Sikeston and Memphis were tested in May 2026. This test covers headquarters and the two remaining plants, Jonesboro and Paragould. It has to answer three questions:

- Can someone on the internet get past our public-facing systems?

- Can someone with an ordinary network connection at headquarters or a plant office reach finance, payroll or order data they should not see?

- Can a user of one of our web applications see or change records that belong to someone else?

#### 2. Authorization

By signing section 12, the Chief Information Security Officer authorizes the testers named in section 6 to attempt to gain access to the systems listed in Attachment A, on the dates and within the limits in this document. Nothing outside Attachment A is authorized. Any change to the systems, dates, testers or methods needs a written amendment signed by the same people before work starts on it.

#### 3. Systems in the test

The test covers 91 assets at three sites, and 6 web applications. Attachment A is the full list (sheet A1 for assets, sheet A3 for web applications). “Internal” means tested from inside the company network. “External” means tested from the internet. “Discovery only” means finding open ports and software versions and going no further.

| **Site**                                         | **Servers, internal** | **Network devices, internal** | **Appliances, discovery only** | **Hosted outside, external only** | **Total assets** | **Also tested externally** |
|--------------------------------------------------|-----------------------|-------------------------------|--------------------------------|-----------------------------------|------------------|----------------------------|
| Headquarters and data center, Jonesboro (JBR-HQ) | 39                    | 12                            | 6                              | 2                                 | 59               | 11                         |
| Jonesboro plant (JBR-PLANT)                      | 9                     | 6                             | 4                              | 0                                 | 19               | 0                          |
| Paragould plant (PGD-PLANT)                      | 6                     | 4                             | 3                              | 0                                 | 13               | 0                          |
| **Total**                                        | **54**                | **22**                        | **13**                         | **2**                             | **91**           | **11**                     |

Thirteen assets have a public address and are tested from the internet: the 11 in the last column and the 2 grower portal servers, which Tallgrass Cloud Hosting runs for us and the CMDB lists under headquarters.

Web applications in the test:

| **Application**                        | **Address to test**                         | **Environment**                    | **User roles to test**                             |
|----------------------------------------|---------------------------------------------|------------------------------------|----------------------------------------------------|
| Grower Portal (APP-01)                 | https://growers.stfrancisvalleyfoods.com    | Production, hosted by Tallgrass    | Grower; Field representative; Portal administrator |
| Customer Order Portal (APP-02)         | https://orders-stg.stfrancisvalleyfoods.com | Staging (same build as production) | Buyer; Customer administrator; Customer service    |
| Supplier Quality Portal (APP-03)       | https://suppliers.stfrancisvalleyfoods.com  | Production                         | Supplier; QA reviewer                              |
| Careers Site (APP-04)                  | https://careers.stfrancisvalleyfoods.com    | Production                         | Applicant; Recruiter                               |
| Time and Attendance (APP-05)           | https://time.sfvf.internal                  | Production                         | Employee; Supervisor; Payroll clerk                |
| Plant Maintenance Work Orders (APP-09) | https://maint.sfvf.internal                 | Production                         | Technician; Planner                                |

#### 4. Systems not in the test

The other 57 assets in the November 6 CMDB export are out. Sheet A2 lists each one. Where more than one reason applies, the asset is counted under the first.

| **Left out**                                        | **Assets** | **Reason**                                                                                                                                                                                                   |
|-----------------------------------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Other sites: Blytheville 11, Sikeston 11, Memphis 8 | 30         | Not part of this test. They were tested in May 2026.                                                                                                                                                         |
| Not in service: 5 retired, 2 standby                | 7          | Not in use.                                                                                                                                                                                                  |
| Plant controls: Jonesboro 7, Paragould 6            | 13         | The refrigeration systems run on ammonia and no risk to them is accepted. This covers everything classed OT (plant control equipment), everything in the two ranges below, and the plant controls firewalls. |
| Outside hosts without permission                    | 3          | BrightLedger HR refused (SFVHRSS01). Meridian Freight Systems has not decided (SFVDOCK01, SFVDOCK02).                                                                                                        |
| Endpoint pools: desktops and phones                 | 4          | Covered by the workstation test in February.                                                                                                                                                                 |
| **Total**                                           | **57**     |                                                                                                                                                                                                              |

No test traffic may ever be sent to:

- 10.20.200.0/22 (10.20.200.0 to 10.20.203.255), Jonesboro plant controls

- 10.30.200.0/22 (10.30.200.0 to 10.30.203.255), Paragould plant controls

- 10.20.1.40 (JBP-OTFW01) and 10.30.1.40 (PGD-OTFW01), the plant controls firewalls. They sit among office addresses, so testers work from the list of single addresses in Attachment A and never scan a whole range.

- 198.51.100.140 (BrightLedger HR) and 198.51.100.201 and 198.51.100.202 (Meridian Freight Systems)

Permission still open: Meridian Freight Systems (ticket 48213). Its legal department had given no decision and no date as of November 5. Its two servers and the Carrier Dock Scheduling application stay out unless it sends a signed letter and this document is amended.

Web applications left out:

- HR Self-Service (APP-06): BrightLedger HR refused permission on October 20, 2026.

- Carrier Dock Scheduling (APP-07): Meridian Freight Systems has not given permission.

- Intranet (APP-08): tested on April 23, 2026, less than 12 months before this test, with no major release since. Its two servers are still in the test.

- Recipe Viewer (APP-10): retired on January 30, 2026.

#### 5. Dates and hours

Testing takes place Monday through Friday, 08:00 to 17:00 Central, from November 30 through December 17, 2026. Attachment B shows who is testing what on each day. These periods apply. “No testing” covers internal, external and web application testing.

| **Dates**               | **System or site**                                | **Rule**                                        | **Reason**                                                                |
|-------------------------|---------------------------------------------------|-------------------------------------------------|---------------------------------------------------------------------------|
| Nov 30 – Dec 4          | Finance / ERP                                     | No testing                                      | November month-end close                                                  |
| Dec 2 – 3               | HR / Time                                         | No testing                                      | Payroll run                                                               |
| Dec 7 – 11              | Grower portal (Tallgrass)                         | Test only on these days, 08:00 to 18:00 Central | Tallgrass permission                                                      |
| Dec 8 – 10              | Paragould plant office network                    | Test only on these days, with testers on site   | Annual maintenance, all lines down                                        |
| Dec 8 – 11              | Plant maintenance (work orders)                   | No testing                                      | Heavy use during the Paragould maintenance                                |
| Dec 9                   | All headquarters systems except the grower portal | No testing                                      | Data center patching                                                      |
| Dec 14 – 16             | Jonesboro plant office network                    | Test only on these days, with testers on site   | Plant is on one shift                                                     |
| Dec 14 – 17 (to Dec 31) | Order and shipping, production and staging        | No testing                                      | Holiday shipping peak                                                     |
| Dec 16 – 17             | HR / Time                                         | No testing                                      | Payroll run                                                               |
| Dec 18                  | Everything                                        | No testing                                      | Clean-up: remove tools, confirm test accounts are disabled, file evidence |

#### 6. Testers and test addresses

Only these three people test, and only from these laptops and addresses.

[TABLE]

External tests, and the web test of the grower portal, come only from 203.0.113.250 and 203.0.113.251. Web applications in our own data center are tested from inside headquarters.

#### 7. Methods

Allowed, on systems in Attachment A only:

- Discovery of hosts, ports, services and versions

- Vulnerability scanning with safe checks

- Manual attempts to gain access through a weakness found, to the point needed to prove it

- Use of the issued test accounts to check what each role can reach

- Creating and changing records that belong to the test accounts, to check whether one user can see or change another user’s records

Not allowed:

- Denial-of-service, load or stress testing

- Changing, deleting or encrypting company data

- Leaving any tool, account or remote access in place after the test

- Phishing, or phone calls under a false identity

- Trying passwords against employee accounts

- Scanning whole address ranges instead of the single addresses in Attachment A

Limits on equipment, accounts and data:

- Appliances (backup units, door controllers, label printers, time clocks, UPS and mail gateway): from the internal network, discovery only and no sign-in attempts. Two label printers at Jonesboro locked up during a scan in 2024 and stopped a packing line for 40 minutes. The mail gateway also has a public address, so it gets an external test as well.

- Accounts: domain accounts lock after 5 failed sign-ins in 30 minutes. Testers use only the test accounts: two for each role in each web application (30 in all) and two ordinary domain accounts. The Business Applications team creates them by November 23 and they are disabled on December 18.

- Payroll, bank and employee medical records: if testers reach them, they stop at proof of access, which is one masked screenshot, and copy nothing.

- Customer Order Portal: the application is tested on staging only. The production servers behind the live portal get server tests, not the web application test.

#### 8. Outside hosts

One outside company’s systems are in the test: Tallgrass Cloud Hosting.

| **Item**                             | **Terms**                                                                                                                                               |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Permission                           | TCH-PT-26-0388, dated October 27, 2026 (account 20931)                                                                                                  |
| Systems                              | 198.51.100.20 (SFVGROW01), 198.51.100.21 (SFVGROW02) and the grower portal application running on them                                                  |
| Dates and hours                      | December 7 through December 11, 2026, 08:00 to 18:00 Central. We plan to test on December 7 and 9, between 08:00 and 17:00.                             |
| Source addresses                     | 203.0.113.250 and 203.0.113.251 only. Tallgrass will treat anything else as an attack and block it.                                                     |
| Notice                               | Email soc@tallgrasscloud.example at least 24 hours before the first test, quoting the permission number. Austin Delgado sends it on Friday, December 4. |
| Not allowed                          | Denial-of-service or load testing. Any test of the Tallgrass customer console, hypervisors, storage or other customers’ addresses.                      |
| If something goes wrong              | Stop and call the Tallgrass operations desk, 888-555-0119, at any hour.                                                                                 |
| Weaknesses in the Tallgrass platform | Send to Tallgrass within 5 business days. Do not share with others until Tallgrass has fixed them.                                                      |
| Changes                              | Any change to these terms needs a new request with ten business days’ notice.                                                                           |

#### 9. Communication

The tester on duty emails the SOC before the first test activity of the day and after the last. Austin Delgado is the tester on duty each day, or names one of the other two if he is away.

| **Call about**                                                 | **Who**                                                                       | **Phone**               |
|----------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------|
| Anything at a plant: call first                                | Lisa Cooper, Director, Plant Engineering                                      | 870-555-0137            |
| An alert that may be ours, signs of a real break-in, or a stop | Jennifer Santos, Manager, Security Operations Center (SOC), or the shift lead | 870-555-0155 (24 hours) |
| Headquarters servers, network and appliances                   | Bobby Mendoza, VP Infrastructure and Operations                               | 870-555-0124            |
| Finance, HR / time, order and web applications; test accounts  | Astrid Rivera, Director, Business Applications                                | 870-555-0142            |
| Trouble with the grower portal                                 | Tallgrass operations desk, then Astrid Rivera                                 | 888-555-0119 (24 hours) |
| What is being tested right now                                 | Austin Delgado, test lead                                                     | 870-555-0172            |
| A serious weakness, or any question about the test             | Theresa Hussain, Manager, Security Testing                                    | 870-555-0161            |
| The authorization                                              | Janet Lawson, Chief Information Security Officer                              | 870-555-0110            |

A weakness that an outsider could use now to reach sensitive data is reported by phone to the manager of security testing and the system owner within one hour of being confirmed, without waiting for the report.

The SOC knows about the test and keeps monitoring as usual. It does not block the test addresses unless Jennifer Santos or her shift lead calls a stop.

#### 10. Stopping the test

Testers stop at once, and call the SOC and the system owner, if:

- a system in the test slows down, restarts or stops responding

- there are signs that someone other than the testers has broken in

- test traffic reaches a system that is not in Attachment A

- anyone who signed this document, or the SOC shift lead, asks for a stop

- anything at a plant is disturbed, such as a line, a label printer or a door, even if the cause is not clear

- an employee account is locked out and the test may be the cause

- Tallgrass asks for a stop, or anything goes wrong on the grower portal (also call Tallgrass, 888-555-0119)

Testing resumes only when Theresa Hussain, Manager, Security Testing, says so in writing. She does this after the owner of the affected system agrees.

#### 11. Data

Test notes, screenshots and output are kept on the encrypted test share, not on laptops or in email. Screenshots that show personal, payroll or bank data are masked. Everything except the final report is destroyed 90 days after the report is issued. Payroll, bank and employee medical records are never copied. Weaknesses in the Tallgrass platform go to Tallgrass within 5 business days and stay out of the report until Tallgrass has fixed them; until then, outside the test team, only Theresa Hussain and Astrid Rivera are told.

#### 12. Signatures

Janet Lawson signs last, after the other four. Testing does not start until all five have signed.

[TABLE]

#### Attachments

Attachment A, Target list, and Attachment B, Test schedule, are issued together as one Excel workbook. Attachment A lists every asset in the test with its asset tag, hostname, address, type of test and restrictions, and has a second sheet listing every CMDB asset that was left out with the reason. Attachment B has one line for each tester, day and block of work, and shows planned hours against hours available. The workbook is STR-2026-041_Attachments_A_and_B_v1.0.xlsx, version 1.0.
