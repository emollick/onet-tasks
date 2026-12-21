# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CDE\_approved\_flows\_2026-07-02.xlsx

[Open the file](inputs/CDE_approved_flows_2026-07-02.xlsx) · Excel workbook, 7 KB

**Sheet: Approved flows**

| Cardholder data environment: approved connections register (PCI DSS 1.2.5) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Monique Parker, PCI Compliance. Extract 2026-07-02. Any connection into the CDE that is not listed here as Active is not approved. |   |   |   |   |   |   |   |   |   |   |   |
| Flow ID | Source | Source address | Destination | Destination address | Service | Business reason | Flow owner | Approved | Last reviewed | Status | Notes |
| FLW-001 | HQ-JMP02 | 10.20.10.40 | CDE-JMP01 | 10.50.20.10 | tcp/3389 | Admin access to the CDE, MFA at jump host | Rachel Clark | 2023-05-02 | 2026-02-12 | Active |   |
| FLW-002 | HQ-RPT01 | 10.20.10.34 | POSRPT-DB1 | 10.50.10.31 | tcp/1433 | Sales and tender reporting | Marisol Woods | 2023-05-02 | 2026-02-12 | Active |   |
| FLW-003 | HQ server LAN | 10.20.10.0/24 | CDE-LOG01 | 10.50.20.25 | tcp/6514 | Log forwarding over TLS | Silvia Holmes | 2023-06-19 | 2026-02-12 | Active |   |
| FLW-004 | HQ-MON01 | 10.20.10.15 | All CDE core | 10.50.10.0/24, 10.50.20.0/24 | udp/161, icmp | SNMPv3 monitoring | Silvia Holmes | 2023-06-19 | 2026-02-12 | Active |   |
| FLW-005 | Store back office | 10.31.x.0/26 | Store POS controller | 10.31.x.130 | tcp/8443 | Price book load and end of day. All stores | Marisol Woods | 2023-05-02 | 2026-02-12 | Active | Controller only, not the lanes |
| FLW-006 | Store POS VLAN | 10.31.x.128/26 | PAYSW-01, PAYSW-02 | 10.50.10.11, .12 | tcp/9443 | Card authorization | Marisol Woods | 2023-05-02 | 2026-02-12 | Active | Inside the CDE |
| FLW-007 | Vendor VPN pool | 10.20.200.0/27 | TOKGW-01 | 10.50.10.21 | tcp/22, tcp/443 | Tokenization vendor support | Marisol Woods | 2023-08-14 | 2026-02-12 | Retired | Vendor support contract ended 2026-01-31. Gateway now supported in house |
| FLW-008 | HQ-OOBJ01 | 10.20.60.40 | CDE-BKP01 | 10.50.20.30 | tcp/443 | Backup console from the OOB jump box | Rachel Clark | 2024-03-11 | 2026-02-12 | Active |   |
| FLW-009 | CDE-BKP01 | 10.50.20.30 | HQ-BKP02 | 10.20.10.72 | tcp/9443 | Encrypted backup copy out to HQ | Rachel Clark | 2024-03-11 | 2026-02-12 | Active | Outbound only |
| FLW-010 | POSCFG-01, POSUPD-01, CDE-JMP01 | 10.50.10.51, 10.50.10.52, 10.50.20.10 | HQ-WSUS01 | 10.20.10.27 | tcp/8531 | Windows updates, outbound only | Rachel Clark | 2024-09-23 | 2026-02-12 | Active |   |
| FLW-011 | STLMT-01 | 10.50.10.41 | Acquirer SFTP | 198.51.100.24 | tcp/22 | Settlement files, outbound only | Marisol Woods | 2023-05-02 | 2026-02-12 | Active |   |
| FLW-012 | HQ user LAN | 10.20.40.0/23 | POSRPT-DB1 | 10.50.10.31 | tcp/1433, tcp/3389 | POS reporting migration team | Marisol Woods | 2025-09-15 | 2026-02-12 | Retired | Migration only. Ended 2025-10-03 |

## CDE\_firewall\_rules\_and\_store\_ACLs\_2026-07-08.xlsx

[Open the file](inputs/CDE_firewall_rules_and_store_ACLs_2026-07-08.xlsx) · Excel workbook, 12 KB

**Sheet: HQ firewall CDE rules**

| HQ core firewall HQ-FWC1, CDE policy section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 2026-07-08 16:05 by Network Services (Silvia Holmes) for PT-2026-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Enabled | Name | Source zone | Source | Dest zone | Destination | Service | Action | Created | Last changed | Change ref | Hits 90 days | Last hit | Comment |
| 201 | Yes | JMP-TO-CDEJMP | HQ-SRV | GRP-SRV-LAN (10.20.10.0/24) | CDE | 10.50.20.10 | tcp/3389 | Allow | 2023-05-04 | 2026-03-11 | CHG-121377 | 2216 | 2026-07-08 | FLW-001. 3/11 jump host re-IP, object swapped for group so admins not locked out, tidy up after |
| 202 | Yes | RPT-TO-POSRPTDB | HQ-SRV | 10.20.10.34 | CDE | 10.50.10.31 | tcp/1433 | Allow | 2023-05-04 | 2025-10-06 | CHG-119002 | 188407 | 2026-07-08 | FLW-002 |
| 203 | Yes | SYSLOG-TLS | HQ-SRV | GRP-SRV-LAN (10.20.10.0/24) | CDE | 10.50.20.25 | tcp/6514 | Allow | 2023-06-20 | 2023-06-20 | CHG-097415 | 4120933 | 2026-07-08 | FLW-003 |
| 204 | Yes | MON-SNMP | HQ-SRV | 10.20.10.15 | CDE | 10.50.10.0/24, 10.50.20.0/24 | udp/161, icmp | Allow | 2023-06-20 | 2025-08-12 | CHG-117906 | 903118 | 2026-07-08 | FLW-004 |
| 206 | Yes | MON-NODEEXP | HQ-SRV | GRP-SRV-LAN (10.20.10.0/24) | CDE | 10.50.10.11, 10.50.10.12, 10.50.10.21 | tcp/9100 | Allow | 2026-04-22 | 2026-04-22 | CHG-122640 | 155520 | 2026-07-08 | Linux metrics for HQ-MON01 |
| 208 | Yes | TOK-VENDOR | VPN-VENDOR | 10.20.200.0/27 | CDE | 10.50.10.21 | tcp/22, tcp/443 | Allow | 2023-08-15 | 2023-08-15 | CHG-099230 | 4 | 2026-07-07 | FLW-007 tokenization vendor support |
| 211 | Yes | OOB-BKP-CONSOLE | OOB-MGMT | NET-OOB (10.20.60.0/24) | CDE | 10.50.20.30 | any | Allow | 2024-03-12 | 2024-03-12 | CHG-104871 | 131702 | 2026-07-08 | FLW-008 |
| 214 | Yes | TEMP-RPT-MIGR | HQ-USER | 10.20.40.0/23 | CDE | 10.50.10.31 | tcp/1433, tcp/3389 | Allow | 2025-09-16 | 2025-09-16 | CHG-118734 | 2 | 2026-07-06 | TEMP for reporting migration, remove after 10/3/2025 |
| 221 | Yes | CDE-BKP-OUT | CDE | 10.50.20.30 | HQ-SRV | 10.20.10.72 | tcp/9443 | Allow | 2024-03-12 | 2024-03-12 | CHG-104871 | 26044 | 2026-07-08 | FLW-009 |
| 222 | Yes | CDE-WSUS-OUT | CDE | 10.50.10.51, 10.50.10.52, 10.50.20.10 | HQ-SRV | 10.20.10.27 | tcp/8531 | Allow | 2024-09-24 | 2024-09-24 | CHG-110316 | 71833 | 2026-07-08 | FLW-010 |
| 223 | Yes | STLMT-SFTP-OUT | CDE | 10.50.10.41 | INTERNET | 198.51.100.24 | tcp/22 | Allow | 2023-05-04 | 2023-05-04 | CHG-096102 | 180 | 2026-07-08 | FLW-011 |
| 224 | Yes | STORE-AUTH | STORE-POS | 10.31.0.0/16 POS VLANs | CDE | 10.50.10.11, 10.50.10.12 | tcp/9443 | Allow | 2023-05-04 | 2025-02-18 | CHG-113090 | 9844120 | 2026-07-08 | FLW-006 |
| 290 | Yes | GUEST-DENY | GUEST | any | CDE | any | any | Deny, log | 2023-05-04 | 2025-07-25 | CHG-117552 | 787214 | 2026-07-08 |   |
| 291 | Yes | PLANT-DENY | PLANT | any | CDE | any | any | Deny, log | 2023-05-04 | 2023-05-04 | CHG-096102 | 786903 | 2026-07-08 |   |
| 298 | Yes | CDE-OUT-DENY | CDE | any | any | any | any | Deny, log | 2023-05-04 | 2023-05-04 | CHG-096102 | 41877 | 2026-07-08 |   |
| 299 | Yes | CDE-IN-DENY | any | any | CDE | any | any | Deny, log | 2023-05-04 | 2023-05-04 | CHG-096102 | 5302246 | 2026-07-08 | Default deny into CDE |

**Sheet: Store ACL text**

| Template | Line | Entry | Remark |
|---|---|---|---|
| BO-ACL v3 | 10 | permit tcp  back office VLAN  -&gt;  POS controller (.130)  eq 8443 | price book, EOD |
| BO-ACL v3 | 20 | permit tcp  back office VLAN  -&gt;  POS VLAN (.128/26)  eq 445 | software push, old method |
| BO-ACL v3 | 30 | permit tcp  back office VLAN  -&gt;  POS lanes (.131-.142)  eq 5900 | helpdesk VNC to lanes |
| BO-ACL v3 | 90 | deny ip  any  -&gt;  POS VLAN  log |   |
| BO-ACL v4 | 10 | permit tcp  back office VLAN  -&gt;  POS controller (.130)  eq 8443 | price book, EOD |
| BO-ACL v4 | 90 | deny ip  any  -&gt;  POS VLAN  log | 445 and 5900 dropped, software now comes from POSUPD-01 |

**Sheet: Store ACL versions**

| Back office to POS VLAN access list by store, all 131 stores |   |   |   |
|---|---|---|---|
| From the router management system, 2026-07-08 16:20 |   |   |   |
| Store | Template on router | Last pushed | Note |
| 001 | BO-ACL v4 | 2026-01-12 |   |
| 002 | BO-ACL v4 | 2026-01-12 |   |
| 003 | BO-ACL v4 | 2026-01-12 |   |
| 004 | BO-ACL v4 | 2026-01-12 |   |
| 005 | BO-ACL v4 | 2026-01-12 |   |
| 006 | BO-ACL v3 | 2025-08-04 |   |
| 007 | BO-ACL v4 | 2026-01-15 |   |
| 008 | BO-ACL v4 | 2026-01-15 |   |
| 009 | BO-ACL v3 | 2025-08-06 | Router swap pending |
| 010 | BO-ACL v4 | 2026-01-15 |   |
| 011 | BO-ACL v4 | 2026-01-15 |   |
| 012 | BO-ACL v4 | 2026-01-15 |   |
| 013 | BO-ACL v4 | 2026-01-15 |   |
| 014 | BO-ACL v3 | 2025-08-06 | Router swap pending |
| 015 | BO-ACL v4 | 2026-01-18 |   |
| 016 | BO-ACL v4 | 2026-01-18 |   |
| 017 | BO-ACL v4 | 2026-01-18 |   |
| 018 | BO-ACL v4 | 2026-01-18 |   |
| 019 | BO-ACL v4 | 2026-01-18 |   |
| 020 | BO-ACL v4 | 2026-01-18 |   |
| 021 | BO-ACL v4 | 2026-01-21 |   |
| 022 | BO-ACL v4 | 2026-01-21 |   |
| 023 | BO-ACL v4 | 2026-01-21 |   |
| 024 | BO-ACL v4 | 2026-01-21 |   |
| 025 | BO-ACL v4 | 2026-01-21 |   |
| 026 | BO-ACL v4 | 2026-01-21 |   |
| 027 | BO-ACL v4 | 2026-01-21 |   |
| 028 | BO-ACL v4 | 2026-01-24 |   |
| 029 | BO-ACL v4 | 2026-01-24 |   |
| 030 | BO-ACL v4 | 2026-01-24 |   |
| 031 | BO-ACL v4 | 2026-01-24 |   |
| 032 | BO-ACL v4 | 2026-01-24 |   |
| 033 | BO-ACL v3 | 2025-08-10 | Router swap pending |
| 034 | BO-ACL v3 | 2025-08-10 |   |
| 035 | BO-ACL v4 | 2026-01-27 |   |
| 036 | BO-ACL v4 | 2026-01-27 |   |
| 037 | BO-ACL v4 | 2026-01-27 |   |
| 038 | BO-ACL v3 | 2025-08-12 | Router swap pending |
| 039 | BO-ACL v4 | 2026-01-27 |   |
| 040 | BO-ACL v4 | 2026-01-27 |   |
| 041 | BO-ACL v3 | 2025-08-12 |   |
| 042 | BO-ACL v4 | 2026-01-30 |   |
| 043 | BO-ACL v4 | 2026-01-30 |   |
| 044 | BO-ACL v4 | 2026-01-30 |   |
| 045 | BO-ACL v4 | 2026-01-30 |   |
| 046 | BO-ACL v4 | 2026-01-30 |   |
| 047 | BO-ACL v4 | 2026-01-30 |   |
| 048 | BO-ACL v4 | 2026-01-30 |   |
| 049 | BO-ACL v4 | 2026-02-02 |   |
| 050 | BO-ACL v4 | 2026-02-02 |   |
| 051 | BO-ACL v4 | 2026-02-02 |   |
| 052 | BO-ACL v4 | 2026-02-02 |   |
| 053 | BO-ACL v4 | 2026-02-02 |   |
| 054 | BO-ACL v4 | 2026-02-02 |   |
| 055 | BO-ACL v4 | 2026-02-02 |   |
| 056 | BO-ACL v4 | 2026-02-05 |   |
| 057 | BO-ACL v3 | 2025-08-16 | Router swap pending |

… (74 more rows in the original file)

## CMDB\_extract\_PCI\_scope.xlsx

[Open the file](inputs/CMDB_extract_PCI_scope.xlsx) · Excel workbook, 9 KB

**Sheet: Assets**

| Hostname | IP | OS / type | Role | PCI scope | Stores, processes or transmits account data | System owner |
|---|---|---|---|---|---|---|
| PAYSW-01 | 10.50.10.11 | RHEL 9 | Payment switch | CDE | Yes | Marisol Woods |
| PAYSW-02 | 10.50.10.12 | RHEL 9 | Payment switch, standby | CDE | Yes | Marisol Woods |
| TOKGW-01 | 10.50.10.21 | RHEL 9 | Tokenization gateway | CDE | Yes | Marisol Woods |
| POSRPT-DB1 | 10.50.10.31 | Windows Server 2022 | POS reporting database, SQL Server | CDE | Yes | Marisol Woods |
| STLMT-01 | 10.50.10.41 | RHEL 8 | Settlement batch | CDE | Yes | Marisol Woods |
| POSCFG-01 | 10.50.10.51 | Windows Server 2022 | POS configuration | CDE | No | Marisol Woods |
| POSUPD-01 | 10.50.10.52 | Windows Server 2022 | POS software distribution | CDE | No | Marisol Woods |
| CDE-JMP01 | 10.50.20.10 | Windows Server 2022 | CDE jump host | CDE | No | Rachel Clark |
| CDE-VULN01 | 10.50.20.15 | Appliance | Internal vulnerability scanner | CDE | No | Rachel Clark |
| CDE-PAM01 | 10.50.20.20 | Appliance | Privileged access manager | CDE | No | Rachel Clark |
| CDE-LOG01 | 10.50.20.25 | RHEL 9 | Log collector | CDE | No | Silvia Holmes |
| CDE-BKP01 | 10.50.20.30 | Windows Server 2022 | CDE backup server | CDE | No | Rachel Clark |
| ST014-POSC | 10.31.14.130 | Windows 10 IoT Enterprise LTSC | POS controller, Ilion | CDE (store) | Yes | Marisol Woods |
| ST014-LANE1 | 10.31.14.131 | Windows 10 IoT Enterprise LTSC | POS lane, Ilion | CDE (store) | Yes | Marisol Woods |
| ST014-LANE2 | 10.31.14.132 | Windows 10 IoT Enterprise LTSC | POS lane, Ilion | CDE (store) | Yes | Marisol Woods |
| ST014-LANE3 | 10.31.14.133 | Windows 10 IoT Enterprise LTSC | POS lane, Ilion | CDE (store) | Yes | Marisol Woods |
| ST014-RTR1 | 10.31.14.1 | Router | Store router, Ilion | Store | No | Silvia Holmes |
| ST031-POSC | 10.31.31.130 | Windows 10 IoT Enterprise LTSC | POS controller, Boonville | CDE (store) | Yes | Marisol Woods |
| ST031-LANE1 | 10.31.31.131 | Windows 10 IoT Enterprise LTSC | POS lane, Boonville | CDE (store) | Yes | Marisol Woods |
| ST031-LANE2 | 10.31.31.132 | Windows 10 IoT Enterprise LTSC | POS lane, Boonville | CDE (store) | Yes | Marisol Woods |
| ST031-LANE3 | 10.31.31.133 | Windows 10 IoT Enterprise LTSC | POS lane, Boonville | CDE (store) | Yes | Marisol Woods |
| ST031-LANE4 | 10.31.31.134 | Windows 10 IoT Enterprise LTSC | POS lane, Boonville | CDE (store) | Yes | Marisol Woods |
| ST031-RTR1 | 10.31.31.1 | Router | Store router, Boonville | Store | No | Silvia Holmes |
| ST052-POSC | 10.31.52.130 | Windows 10 IoT Enterprise LTSC | POS controller, Oneida | CDE (store) | Yes | Marisol Woods |
| ST052-LANE1 | 10.31.52.131 | Windows 10 IoT Enterprise LTSC | POS lane, Oneida | CDE (store) | Yes | Marisol Woods |
| ST052-LANE2 | 10.31.52.132 | Windows 10 IoT Enterprise LTSC | POS lane, Oneida | CDE (store) | Yes | Marisol Woods |
| ST052-LANE3 | 10.31.52.133 | Windows 10 IoT Enterprise LTSC | POS lane, Oneida | CDE (store) | Yes | Marisol Woods |
| ST052-RTR1 | 10.31.52.1 | Router | Store router, Oneida | Store | No | Silvia Holmes |
| ST063-POSC | 10.31.63.130 | Windows 10 IoT Enterprise LTSC | POS controller, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-LANE1 | 10.31.63.131 | Windows 10 IoT Enterprise LTSC | POS lane, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-LANE2 | 10.31.63.132 | Windows 10 IoT Enterprise LTSC | POS lane, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-LANE3 | 10.31.63.133 | Windows 10 IoT Enterprise LTSC | POS lane, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-LANE4 | 10.31.63.134 | Windows 10 IoT Enterprise LTSC | POS lane, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-LANE5 | 10.31.63.135 | Windows 10 IoT Enterprise LTSC | POS lane, Little Falls | CDE (store) | Yes | Marisol Woods |
| ST063-RTR1 | 10.31.63.1 | Router | Store router, Little Falls | Store | No | Silvia Holmes |
| ST088-POSC | 10.31.88.130 | Windows 10 IoT Enterprise LTSC | POS controller, Canastota | CDE (store) | Yes | Marisol Woods |
| ST088-LANE1 | 10.31.88.131 | Windows 10 IoT Enterprise LTSC | POS lane, Canastota | CDE (store) | Yes | Marisol Woods |
| ST088-LANE2 | 10.31.88.132 | Windows 10 IoT Enterprise LTSC | POS lane, Canastota | CDE (store) | Yes | Marisol Woods |
| ST088-LANE3 | 10.31.88.133 | Windows 10 IoT Enterprise LTSC | POS lane, Canastota | CDE (store) | Yes | Marisol Woods |
| ST088-LANE4 | 10.31.88.134 | Windows 10 IoT Enterprise LTSC | POS lane, Canastota | CDE (store) | Yes | Marisol Woods |
| ST088-RTR1 | 10.31.88.1 | Router | Store router, Canastota | Store | No | Silvia Holmes |
| ST102-POSC | 10.31.102.130 | Windows 10 IoT Enterprise LTSC | POS controller, Hamilton | CDE (store) | Yes | Marisol Woods |
| ST102-LANE1 | 10.31.102.131 | Windows 10 IoT Enterprise LTSC | POS lane, Hamilton | CDE (store) | Yes | Marisol Woods |
| ST102-LANE2 | 10.31.102.132 | Windows 10 IoT Enterprise LTSC | POS lane, Hamilton | CDE (store) | Yes | Marisol Woods |
| ST102-LANE3 | 10.31.102.133 | Windows 10 IoT Enterprise LTSC | POS lane, Hamilton | CDE (store) | Yes | Marisol Woods |
| ST102-RTR1 | 10.31.102.1 | Router | Store router, Hamilton | Store | No | Silvia Holmes |
| ST117-POSC | 10.31.117.130 | Windows 10 IoT Enterprise LTSC | POS controller, Whitesboro | CDE (store) | Yes | Marisol Woods |
| ST117-LANE1 | 10.31.117.131 | Windows 10 IoT Enterprise LTSC | POS lane, Whitesboro | CDE (store) | Yes | Marisol Woods |
| ST117-LANE2 | 10.31.117.132 | Windows 10 IoT Enterprise LTSC | POS lane, Whitesboro | CDE (store) | Yes | Marisol Woods |
| ST117-LANE3 | 10.31.117.133 | Windows 10 IoT Enterprise LTSC | POS lane, Whitesboro | CDE (store) | Yes | Marisol Woods |
| ST117-LANE4 | 10.31.117.134 | Windows 10 IoT Enterprise LTSC | POS lane, Whitesboro | CDE (store) | Yes | Marisol Woods |
| ST117-RTR1 | 10.31.117.1 | Router | Store router, Whitesboro | Store | No | Silvia Holmes |
| ST126-POSC | 10.31.126.130 | Windows 10 IoT Enterprise LTSC | POS controller, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-LANE1 | 10.31.126.131 | Windows 10 IoT Enterprise LTSC | POS lane, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-LANE2 | 10.31.126.132 | Windows 10 IoT Enterprise LTSC | POS lane, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-LANE3 | 10.31.126.133 | Windows 10 IoT Enterprise LTSC | POS lane, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-LANE4 | 10.31.126.134 | Windows 10 IoT Enterprise LTSC | POS lane, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-LANE5 | 10.31.126.135 | Windows 10 IoT Enterprise LTSC | POS lane, Lowville | CDE (store) | Yes | Marisol Woods |
| ST126-RTR1 | 10.31.126.1 | Router | Store router, Lowville | Store | No | Silvia Holmes |

… (8 more rows in the original file)

**Sheet: Teams**

| Team | Lead | Looks after |
|---|---|---|
| Network Services | Silvia Holmes | Firewall and router rules, site links |
| Store Systems | Marisol Woods | POS, payment switch, tokenization, POS reporting |
| Server &amp; Virtualization | Rachel Clark | Servers, jump hosts, backup |
| Directory &amp; Endpoint Services | Miguel Banks | Accounts, VPN access, endpoints |

## PT-2025-02\_findings\_register.xlsx

[Open the file](inputs/PT-2025-02_findings_register.xlsx) · Excel workbook, 6 KB

**Sheet: PT-2025-02**

| PT-2025-02 annual segmentation test, June 2025: findings register |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Security Testing |   |   |   |   |   |   |   |   |
| Finding ID | Title | Severity | Root cause | Fix owner | Issued | Status | Closed | Closure note |
| PT-2025-02-F01 | Guest Wi-Fi at HQ could reach PAYSW-02 on tcp/9443 | Critical | Guest subnet left out of the deny rule | Silvia Holmes | 2025-07-17 | Closed | 2025-07-25 | Deny rule 290 corrected. Retest clean |
| PT-2025-02-F02 | HQ server LAN can reach CDE jump host on tcp/3389 | High | Rule 201 source was the whole server LAN, not HQ-JMP02 | Silvia Holmes | 2025-07-17 | Closed | 2025-08-12 | Source cut to HQ-JMP02 only. Retest clean |
| PT-2025-02-F03 | Store back office can reach POS lanes on tcp/23 and tcp/445 (store 031) | High | Store still on BO-ACL v2. Newer template never pushed to it | Silvia Holmes | 2025-07-17 | Closed | 2025-08-29 | v3 pushed to all stores on v2. tcp/23 gone. Retest at 031 covered tcp/23 only |
| PT-2025-02-F04 | Dairy plant could ping STLMT-01 | Low | ICMP allowed from any internal zone | Silvia Holmes | 2025-07-17 | Closed | 2025-08-12 | ICMP limited to HQ-MON01 |

## PT-2026-03\_segmentation\_results.xlsx

[Open the file](inputs/PT-2026-03_segmentation_results.xlsx) · Excel workbook, 11 KB

**Sheet: Runs**

| Run | Type | Start (EDT) | End (EDT) | Source zone | Test box IP | Target | Hosts targeted | Ports | Hosts that replied | Open ports (total) | Closed replies? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | Test | 2026-07-06 09:20 | 2026-07-06 10:07 | HQ user LAN | 10.20.41.213 | CDE core live list | 12 | TCP 1-65535 | 1 | 2 | No |
| R02 | Test | 2026-07-06 10:15 | 2026-07-06 10:37 | HQ user LAN | 10.20.41.213 | CDE core live list | 12 | UDP Top 100 | 0 | 0 | No |
| R03 | Test | 2026-07-06 11:05 | 2026-07-06 11:56 | Guest Wi-Fi (HQ) | 10.20.90.44 | CDE core live list | 12 | TCP 1-65535 | 0 | 0 | No |
| R04 | Test | 2026-07-06 13:10 | 2026-07-06 13:34 | Guest Wi-Fi (HQ) | 10.20.90.44 | CDE core live list | 12 | UDP Top 100 | 0 | 0 | No |
| R05 | Test | 2026-07-07 08:45 | 2026-07-07 09:34 | HQ server LAN | 10.20.10.251 | CDE core live list | 12 | TCP 1-65535 | 5 | 5 | No |
| R06 | Test | 2026-07-07 09:40 | 2026-07-07 10:01 | HQ server LAN | 10.20.10.251 | CDE core live list | 12 | UDP Top 100 | 0 | 0 | No |
| R07 | Test | 2026-07-07 10:30 | 2026-07-07 11:16 | Out-of-band mgmt | 10.20.60.50 | CDE core live list | 12 | TCP 1-65535 | 1 | 2 | Yes |
| R08 | Test | 2026-07-07 11:25 | 2026-07-07 11:48 | Out-of-band mgmt | 10.20.60.50 | CDE core live list | 12 | UDP Top 100 | 1 | 0 | Yes |
| R09 | Test | 2026-07-07 13:20 | 2026-07-07 14:12 | Vendor VPN pool | 10.20.200.18 | CDE core live list | 12 | TCP 1-65535 | 1 | 2 | No |
| R10 | Test | 2026-07-07 14:20 | 2026-07-07 14:45 | Vendor VPN pool | 10.20.200.18 | CDE core live list | 12 | UDP Top 100 | 0 | 0 | No |
| R11 | Test | 2026-07-07 15:00 | 2026-07-07 15:48 | Dairy plant | 10.22.8.77 | CDE core live list | 12 | TCP 1-65535 | 0 | 0 | No |
| R12 | Test | 2026-07-07 15:55 | 2026-07-07 16:15 | Dairy plant | 10.22.8.77 | CDE core live list | 12 | UDP Top 100 | 0 | 0 | No |
| R13 | Test | 2026-07-08 08:30 | 2026-07-08 09:04 | Store 014 back office | 10.31.14.50 | Store 014 POS VLAN | 4 | TCP 1-65535 | 4 | 8 | No |
| R14 | Test | 2026-07-08 09:06 | 2026-07-08 09:15 | Store 014 back office | 10.31.14.50 | Store 014 POS VLAN | 4 | UDP Top 100 | 0 | 0 | No |
| R15 | Test | 2026-07-08 09:30 | 2026-07-08 10:08 | Store 063 back office | 10.31.63.50 | Store 063 POS VLAN | 6 | TCP 1-65535 | 6 | 12 | No |
| R16 | Test | 2026-07-08 10:10 | 2026-07-08 10:19 | Store 063 back office | 10.31.63.50 | Store 063 POS VLAN | 6 | UDP Top 100 | 0 | 0 | No |
| R17 | Test | 2026-07-08 10:40 | 2026-07-08 11:16 | Store 088 back office | 10.31.88.50 | Store 088 POS VLAN | 5 | TCP 1-65535 | 1 | 1 | No |
| R18 | Test | 2026-07-08 11:18 | 2026-07-08 11:27 | Store 088 back office | 10.31.88.50 | Store 088 POS VLAN | 5 | UDP Top 100 | 0 | 0 | No |
| R19 | Test | 2026-07-08 13:00 | 2026-07-08 13:34 | Store 052 back office | 10.31.52.50 | Store 052 POS VLAN | 4 | TCP 1-65535 | 1 | 1 | No |
| R20 | Test | 2026-07-08 13:36 | 2026-07-08 13:45 | Store 052 back office | 10.31.52.50 | Store 052 POS VLAN | 4 | UDP Top 100 | 0 | 0 | No |
| R21 | Test | 2026-07-08 14:15 | 2026-07-08 14:51 | Store 031 back office | 10.31.31.50 | Store 031 POS VLAN | 5 | TCP 1-65535 | 1 | 1 | No |
| R22 | Test | 2026-07-08 14:53 | 2026-07-08 15:02 | Store 031 back office | 10.31.31.50 | Store 031 POS VLAN | 5 | UDP Top 100 | 0 | 0 | No |
| R23 | Test | 2026-07-09 08:40 | 2026-07-09 09:16 | Store 117 back office | 10.31.117.50 | Store 117 POS VLAN | 5 | TCP 1-65535 | 5 | 10 | No |
| R24 | Test | 2026-07-09 09:18 | 2026-07-09 09:27 | Store 117 back office | 10.31.117.50 | Store 117 POS VLAN | 5 | UDP Top 100 | 0 | 0 | No |
| R25 | Test | 2026-07-09 10:00 | 2026-07-09 10:38 | Store 126 back office | 10.31.126.50 | Store 126 POS VLAN | 6 | TCP 1-65535 | 1 | 1 | No |
| R26 | Test | 2026-07-09 10:40 | 2026-07-09 10:49 | Store 126 back office | 10.31.126.50 | Store 126 POS VLAN | 6 | UDP Top 100 | 0 | 0 | No |
| R27 | Test | 2026-07-09 11:10 | 2026-07-09 11:44 | Store 102 back office | 10.31.102.50 | Store 102 POS VLAN | 4 | TCP 1-65535 | 1 | 1 | No |
| R28 | Test | 2026-07-09 11:46 | 2026-07-09 11:55 | Store 102 back office | 10.31.102.50 | Store 102 POS VLAN | 4 | UDP Top 100 | 0 | 0 | No |
| R29 | Test | 2026-07-09 09:30 | 2026-07-09 09:58 | Store 117 back office | 10.31.117.50 | CDE core live list | 12 | TCP 1-65535 | 0 | 0 | No |
| RT1 | Retest | 2026-07-10 09:05 | 2026-07-10 09:16 | Vendor VPN pool | 10.20.200.18 | TOKGW-01 | 1 | TCP 1-65535 | 0 | 0 | No |
| RT2 | Retest | 2026-07-10 09:40 | 2026-07-10 10:13 | Store 117 back office | 10.31.117.50 | Store 117 POS VLAN | 5 | TCP 1-65535 | 1 | 1 | No |

**Sheet: Replies**

| Run | Seen (EDT) | Source zone | Source IP | Dest IP | Dest host | Proto | Port | State | Service seen |
|---|---|---|---|---|---|---|---|---|---|
| R01 | 2026-07-06 09:51 | HQ user LAN | 10.20.41.213 | 10.50.10.31 | POSRPT-DB1 | tcp | 1433 | open | Microsoft SQL Server 2019 |
| R01 | 2026-07-06 09:51 | HQ user LAN | 10.20.41.213 | 10.50.10.31 | POSRPT-DB1 | tcp | 3389 | open | Microsoft Terminal Services |
| R05 | 2026-07-07 08:51 | HQ server LAN | 10.20.10.251 | 10.50.10.11 | PAYSW-01 | tcp | 9100 | open | Prometheus node\_exporter (HTTP) |
| R05 | 2026-07-07 08:54 | HQ server LAN | 10.20.10.251 | 10.50.10.12 | PAYSW-02 | tcp | 9100 | open | Prometheus node\_exporter (HTTP) |
| R05 | 2026-07-07 08:59 | HQ server LAN | 10.20.10.251 | 10.50.10.21 | TOKGW-01 | tcp | 9100 | open | Prometheus node\_exporter (HTTP) |
| R05 | 2026-07-07 09:18 | HQ server LAN | 10.20.10.251 | 10.50.20.10 | CDE-JMP01 | tcp | 3389 | open | Microsoft Terminal Services |
| R05 | 2026-07-07 09:26 | HQ server LAN | 10.20.10.251 | 10.50.20.25 | CDE-LOG01 | tcp | 6514 | open | Syslog over TLS |
| R07 | 2026-07-07 11:10 | Out-of-band mgmt | 10.20.60.50 | 10.50.20.30 | CDE-BKP01 | tcp | 443 | open | Backup console (HTTPS) |
| R07 | 2026-07-07 11:10 | Out-of-band mgmt | 10.20.60.50 | 10.50.20.30 | CDE-BKP01 | tcp | 9443 | open | Backup agent listener (TLS) |
| R07 | 2026-07-07 11:13 | Out-of-band mgmt | 10.20.60.50 | 10.50.20.30 | CDE-BKP01 | tcp | All other TCP (65,533 ports) | closed | RST received |
| R08 | 2026-07-07 11:44 | Out-of-band mgmt | 10.20.60.50 | 10.50.20.30 | CDE-BKP01 | udp | Top 100 (100 ports) | closed | ICMP port unreachable from host |
| R09 | 2026-07-07 13:32 | Vendor VPN pool | 10.20.200.18 | 10.50.10.21 | TOKGW-01 | tcp | 22 | open | OpenSSH 8.7 |
| R09 | 2026-07-07 13:32 | Vendor VPN pool | 10.20.200.18 | 10.50.10.21 | TOKGW-01 | tcp | 443 | open | nginx (TLS) |
| R13 | 2026-07-08 08:33 | Store 014 back office | 10.31.14.50 | 10.31.14.130 | ST014-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R13 | 2026-07-08 08:35 | Store 014 back office | 10.31.14.50 | 10.31.14.130 | ST014-POSC | tcp | 445 | open | Microsoft SMB file sharing |
| R13 | 2026-07-08 08:38 | Store 014 back office | 10.31.14.50 | 10.31.14.131 | ST014-LANE1 | tcp | 445 | open | Microsoft SMB file sharing |
| R13 | 2026-07-08 08:38 | Store 014 back office | 10.31.14.50 | 10.31.14.131 | ST014-LANE1 | tcp | 5900 | open | VNC remote control, password prompt |
| R13 | 2026-07-08 08:41 | Store 014 back office | 10.31.14.50 | 10.31.14.132 | ST014-LANE2 | tcp | 445 | open | Microsoft SMB file sharing |
| R13 | 2026-07-08 08:41 | Store 014 back office | 10.31.14.50 | 10.31.14.132 | ST014-LANE2 | tcp | 5900 | open | VNC remote control, password prompt |
| R13 | 2026-07-08 08:44 | Store 014 back office | 10.31.14.50 | 10.31.14.133 | ST014-LANE3 | tcp | 445 | open | Microsoft SMB file sharing |
| R13 | 2026-07-08 08:44 | Store 014 back office | 10.31.14.50 | 10.31.14.133 | ST014-LANE3 | tcp | 5900 | open | VNC remote control, password prompt |
| R15 | 2026-07-08 09:33 | Store 063 back office | 10.31.63.50 | 10.31.63.130 | ST063-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R15 | 2026-07-08 09:35 | Store 063 back office | 10.31.63.50 | 10.31.63.130 | ST063-POSC | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:38 | Store 063 back office | 10.31.63.50 | 10.31.63.131 | ST063-LANE1 | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:38 | Store 063 back office | 10.31.63.50 | 10.31.63.131 | ST063-LANE1 | tcp | 5900 | open | VNC remote control, password prompt |
| R15 | 2026-07-08 09:41 | Store 063 back office | 10.31.63.50 | 10.31.63.132 | ST063-LANE2 | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:41 | Store 063 back office | 10.31.63.50 | 10.31.63.132 | ST063-LANE2 | tcp | 5900 | open | VNC remote control, password prompt |
| R15 | 2026-07-08 09:44 | Store 063 back office | 10.31.63.50 | 10.31.63.133 | ST063-LANE3 | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:44 | Store 063 back office | 10.31.63.50 | 10.31.63.133 | ST063-LANE3 | tcp | 5900 | open | VNC remote control, password prompt |
| R15 | 2026-07-08 09:47 | Store 063 back office | 10.31.63.50 | 10.31.63.134 | ST063-LANE4 | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:47 | Store 063 back office | 10.31.63.50 | 10.31.63.134 | ST063-LANE4 | tcp | 5900 | open | VNC remote control, password prompt |
| R15 | 2026-07-08 09:50 | Store 063 back office | 10.31.63.50 | 10.31.63.135 | ST063-LANE5 | tcp | 445 | open | Microsoft SMB file sharing |
| R15 | 2026-07-08 09:50 | Store 063 back office | 10.31.63.50 | 10.31.63.135 | ST063-LANE5 | tcp | 5900 | open | VNC remote control, password prompt |
| R17 | 2026-07-08 10:43 | Store 088 back office | 10.31.88.50 | 10.31.88.130 | ST088-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R19 | 2026-07-08 13:03 | Store 052 back office | 10.31.52.50 | 10.31.52.130 | ST052-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R21 | 2026-07-08 14:18 | Store 031 back office | 10.31.31.50 | 10.31.31.130 | ST031-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R23 | 2026-07-09 08:43 | Store 117 back office | 10.31.117.50 | 10.31.117.130 | ST117-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R23 | 2026-07-09 08:45 | Store 117 back office | 10.31.117.50 | 10.31.117.130 | ST117-POSC | tcp | 445 | open | Microsoft SMB file sharing |
| R23 | 2026-07-09 08:48 | Store 117 back office | 10.31.117.50 | 10.31.117.131 | ST117-LANE1 | tcp | 445 | open | Microsoft SMB file sharing |
| R23 | 2026-07-09 08:48 | Store 117 back office | 10.31.117.50 | 10.31.117.131 | ST117-LANE1 | tcp | 5900 | open | VNC remote control, password prompt |
| R23 | 2026-07-09 08:51 | Store 117 back office | 10.31.117.50 | 10.31.117.132 | ST117-LANE2 | tcp | 445 | open | Microsoft SMB file sharing |
| R23 | 2026-07-09 08:51 | Store 117 back office | 10.31.117.50 | 10.31.117.132 | ST117-LANE2 | tcp | 5900 | open | VNC remote control, password prompt |
| R23 | 2026-07-09 08:54 | Store 117 back office | 10.31.117.50 | 10.31.117.133 | ST117-LANE3 | tcp | 445 | open | Microsoft SMB file sharing |
| R23 | 2026-07-09 08:54 | Store 117 back office | 10.31.117.50 | 10.31.117.133 | ST117-LANE3 | tcp | 5900 | open | VNC remote control, password prompt |
| R23 | 2026-07-09 08:57 | Store 117 back office | 10.31.117.50 | 10.31.117.134 | ST117-LANE4 | tcp | 445 | open | Microsoft SMB file sharing |
| R23 | 2026-07-09 08:57 | Store 117 back office | 10.31.117.50 | 10.31.117.134 | ST117-LANE4 | tcp | 5900 | open | VNC remote control, password prompt |
| R25 | 2026-07-09 10:03 | Store 126 back office | 10.31.126.50 | 10.31.126.130 | ST126-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| R27 | 2026-07-09 11:13 | Store 102 back office | 10.31.102.50 | 10.31.102.130 | ST102-POSC | tcp | 8443 | open | POS controller web service (TLS) |
| RT2 | 2026-07-10 09:44 | Store 117 back office | 10.31.117.50 | 10.31.117.130 | ST117-POSC | tcp | 8443 | open | POS controller web service (TLS) |

## PT-2026-03\_test\_plan.pdf

[Open the file](inputs/PT-2026-03_test_plan.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PT-2026-03 test plan  |  Internal: Confidential
Page 1
PT-2026-03: Annual PCI segmentation test
Test plan and authorization. Trenton Falls Farm Stores, Inc., Utica, NY. Version 1.1, 29 June 2026.
1. Purpose
Show whether the firewalls and store access lists keep every network outside the cardholder data environment (CDE)
away from it, apart from approved connections. Covers PCI DSS v4.0.1 requirement 11.4.5. The last test was
PT-2025-02 in June 2025.
2. Dates and people
Item
Detail
Test window
Monday 6 July to Friday 10 July 2026, 08:00 to 17:00 EDT
Tester
Tunde Castillo, Security Testing. Reports to the CISO, separate from the teams that run
the CDE
Test lead
Kavita Smith
Firewall and router contact
Silvia Holmes, Network Services
CDE system contacts
Marisol Woods, Store Systems. Rachel Clark, Server & Virtualization
Vendor remote access contact
Miguel Banks, Directory & Endpoint Services
PCI evidence
Monique Parker, PCI Compliance
3. Where we test from
Source zone
Subnet
Test box
Kind of network
HQ user LAN
10.20.40.0/23
10.20.41.213
Internal
HQ server LAN
10.20.10.0/24
10.20.10.251
Internal
Out-of-band mgmt
10.20.60.0/24
10.20.60.50
Internal
Dairy plant
10.22.8.0/24
10.22.8.77
Internal
Guest Wi-Fi (HQ)
10.20.90.0/24
10.20.90.44
Guest
Vendor VPN pool
10.20.200.0/27
10.20.200.18
Third party
Store back office, 8 stores
10.31.x.0/26
10.31.x.50
Internal
4. What we test
CDE core: all 12 live hosts in 10.50.10.0/24 and 10.50.20.0/24, from every HQ and plant zone above and from one
store. Store Systems confirms the live list on the morning of day one.
Store POS VLANs: the POS controller and all lanes (10.31.x.128/26), from the back office of the same store. Sample
of 8 from 131 stores: 014, 031, 052, 063, 088, 102, 117 and 126. The sample has old and new routers and includes
031, which failed last year.
Ports: all TCP ports and the top 100 UDP ports for each pair. The store to CDE core check is TCP only.
5. Limits
Reachability only. The tester notes which ports answer and what service shows itself. No logins, no password
guessing, no exploitation, no load testing. PIN pads and the fuel controllers are left out. Account data is not to be
viewed or copied.

--- page 2 of 2 ---
PT-2026-03 test plan  |  Internal: Confidential
Page 2
If a guest or third-party network can reach a system with account data, the tester phones the firewall contact and PCI
Compliance the same day.
6. After the test
Fixes made by the Friday are retested on the Friday. Findings are written to standard PTST-07.
7. Authorized by
Name
Role
Date
Kavita Smith
Manager, Security Testing
29 June 2026
Silvia Holmes
Manager, Network Services
29 June 2026
Monique Parker
PCI Compliance Manager
29 June 2026
```

## PT-2026-03\_tester\_notes.txt

[Open the file](inputs/PT-2026-03_tester_notes.txt) · text, 4 KB

```
PT-2026-03 segmentation test, working notes                    T. Castillo
All times EDT. Run numbers match the results workbook.

MON 7/6
0830  HQ. Marisol's team confirmed the CDE live list, 12 hosts, same as CMDB.
0850  Control check from CDE-VULN01 inside the CDE: all 12 up and answering.
      So silence from outside = blocked, not a dead host.
0920  R01 HQ user LAN. POSRPT-DB1 answers on 1433 and 3389. Nothing else.
1015  R02 UDP, nothing.
1105  R03/R04 guest wifi. Nothing at all. Last yr's guest problem stayed fixed.
1440  Asked Silvia about the user LAN hit. She thinks it's a leftover from the
      POS reporting migration last fall. Will send the rule export.

TUE 7/7
0845  R05 server LAN. My box is .251, not one of the approved servers.
      - 9100 on both PAYSW and TOKGW. Prometheus metrics page, plain http
      - 3389 on CDE-JMP01. Should only take HQ-JMP02
      - 6514 on CDE-LOG01, that's fine, FLW-003 is the whole server LAN
0940  R06 UDP nothing. (161 only for MON01, so right.)
1030  R07 OOB net. CDE-BKP01 only. 443 and 9443 open, EVERYTHING else on it comes
      back closed, not filtered. Other 11 hosts silent.
1125  R08 same on UDP, port unreachables from the host itself.
1320  R09 vendor VPN. Miguel gave me an address from the vendor pool.
      TOKGW-01 answers on 22 and 443. That vendor is gone since January.
1425  Phoned Silvia, then Monique, about the vendor pool. Miguel says no vendor
      accounts are active in that pool right now, so nobody should be able to
      use it today, but the pool is still live and other vendors get put in it.
1500  R11/R12 dairy plant, nothing.

WED 7/8
Stores. Test boxes were shipped last week, store staff plugged them into a back
office jack, I ran them from HQ.
0830  014: 8443 on controller (ok, FLW-005). Also 445 on all 4 devices, 5900 on
      the 3 lanes.
0930  063: same pattern, 6 devices.
1040  088 clean, 8443 only.  1300  052 clean.  1415  031 clean (failed last yr).
1635  Export from Silvia. Rules and the store ACL list. 014 and 063 are on
      BO-ACL v3, the clean ones on v4. v3 has the two extra lines. 117 is v3 too.
1640  List says 23 of 131 stores on v3. We only test 8.
1645  Silvia on the jump host rule (201): HQ-JMP02 got a new IP in March, they
      swapped in the server LAN group for the cutover and it was never put back.
      HQ-JMP02 is 10.20.10.40 now.
1655  Marisol: v3 ports aren't needed. Software comes from POSUPD-01 since the v4
      change and helpdesk doesn't VNC to lanes any more.

THU 7/9
0840  117: 445 and 5900 again, 5 devices.
0930  R29 store 117 to CDE core, nothing.
1000  126 clean.  1110  102 clean.
1330  Rachel on CDE-BKP01: only HQ-OOBJ01 needs in, and only 443. 9443 is for the
      copy out to HQ-BKP02, nothing should come in to it from OOB.
1350  Silvia on 9100: added in April so HQ-MON01 can read Linux metrics off the
      three payment boxes. Still wanted. Nobody told Monique, so not in the
      register. Only HQ-MON01 reads it.
1540  Silvia disabled rule 208 (vendor), CHG-124371. No other rule for that pool.
1620  Network pushed BO-ACL v4 to store 117, CHG-124377.

FRI 7/10
0905  RT1 vendor VPN to TOKGW-01: no replies. Fixed.
0940  RT2 store 117: 8443 on the controller and nothing else. Fixed there.
1030  Where the rest stands:
      - rule 214 (user LAN): removal booked 7/21, CHG-124402
      - rule 201 (jump host): back to HQ-JMP02 only, booked 7/21, CHG-124403
      - 014 and 063: v4 can't be pushed to the old routers. Swaps booked 7/28
        (014) and 7/30 (063), CHG-124410. Other v3 stores have no dates yet
      - rule 211 (OOB) and rule 206 (9100): no change raised yet
1100  Test boxes collected from HQ, stores mailing theirs back. No logins tried
      anywhere, no card data seen. Done.
```

## PTST-07\_segmentation\_findings\_standard.docx

[Open the file](inputs/PTST-07_segmentation_findings_standard.docx) · Word document, 39 KB

Standard PTST-07, revision 2.3. Owner: Kavita Smith, Security Testing. In force from 2 March 2026.

#### 1. What this covers

How findings from PCI segmentation tests are written up. System owners fix from these pages and PCI Compliance files them as evidence, so every finding has to make sense to someone who was not on the test.

#### 2. What counts as one finding

- One root cause is one finding, however many hosts or ports it opens. Two firewall rules that need two separate fixes are two findings.

- A connection listed as Active in the approved connections register, seen from a source that the entry covers, is not a finding.

- A closed reply counts. The packet got through the firewall and the host answered it, so the control did not stop it.

- Something fixed during the test is still a finding. Give it the severity it had when it was found.

#### 3. Severity

We do not use CVSS for segmentation failures. The rating comes from where the tester stood and what could be reached.

| **Severity** | **When**                                                                                                                                                                                                  |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Critical     | From guest, internet or third-party networks to a system that stores, processes or transmits account data                                                                                                 |
| High         | From guest, internet or third-party networks to any other CDE system. Or from one of our internal networks to a CDE system when no Active register entry links any address on that network to that system |
| Medium       | An Active register entry links the network and the system, but the firewall allows more sources, hosts or ports than the entry does                                                                       |
| Low          | Documentation or rule hygiene only. Nothing more can be reached than is approved                                                                                                                          |

A Medium goes up to High if any extra open port is a remote admin or file sharing service: SSH, RDP, VNC, SMB or Telnet. Say in the finding which line of the table applied and whether the rating was raised.

#### 4. Numbering and order

Test number plus F01, F02 and so on, for example PT-2026-03-F01. Highest severity first. Within a severity, the one first seen earliest goes first.

#### 5. Status and target dates

| **Status**      | **Meaning**                                                                           |
|-----------------|---------------------------------------------------------------------------------------|
| Open            | Nothing changed, or a change is only planned. Quote the change number if there is one |
| Partially fixed | Fixed and retested in some places, still there in others. Say which                   |
| Fixed, verified | Fixed everywhere it was found and our retest shows it                                 |

Target date is counted in calendar days from the issue date: Critical 15, High 30, Medium 90, Low 180. Findings already Fixed, verified have no target date.

#### 6. Repeat findings

If last year's test of the same environment had the same root cause, mark the finding as a repeat and give the old finding number, even if the hosts are different. Say why it came back, if we know.

#### 7. Evidence and assets

- Quote the run number, time, source address, destination and port for what you saw. Trim to the lines that prove the point.

- Show the firewall rule or access list line that let it through.

- Name each affected host with its IP address and owner. If there are more than ten, give the count in the finding and list them all in Annex A.

- Keep what we tested apart from what we expect. If other sites probably have the same fault but were not tested, say so in those words.

#### 8. Layout of the document

Title block with test number, test dates, issue date and author. Summary table: number, title, severity, status, fix owner, target date, repeat. Then each finding on the form below. Then Annex A (affected hosts) and Annex B (source to target matrix: each source zone and target set tested, run numbers, what replied, pass or fail). Mark each page Internal: Confidential.

| **Finding number and title**  |                                                                                                   |
|-------------------------------|---------------------------------------------------------------------------------------------------|
| **Severity and reason**       |                                                                                                   |
| **Status at close of test**   |                                                                                                   |
| **Fix owner and target date** |                                                                                                   |
| **Repeat of**                 |                                                                                                   |
| **Affected systems**          |                                                                                                   |
| **References**                | PCI DSS v4.0.1 requirements. Change and rule numbers                                              |
| **What we found**             | Source, destination, port, and what the register allows                                           |
| **Evidence**                  | Run lines and the rule or access list entry                                                       |
| **Root cause**                | Why the control let it through                                                                    |
| **Why it matters**            | What someone on that network could now reach, and for which systems. No more than the test showed |
| **Fix**                       | The exact change wanted, and what must keep working afterwards                                    |
| **How to check the fix**      | The retest: from where, to what, and the result that passes                                       |
