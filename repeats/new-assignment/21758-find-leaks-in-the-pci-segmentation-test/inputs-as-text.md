# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PCI-SEG-2026\_scope.xlsx

[Open the file](inputs/PCI-SEG-2026_scope.xlsx) · Excel workbook, 14 KB

**Sheet: Scope**

| Stanwix Lumber &amp; Supply: PCI segmentation penetration test, 2026 cycle |   |
|---|---|
| Item | Detail |
| Document | PCI-SEG-2026, rev 3, 2026-09-04 |
| Owner | Angela Washington, PCI Program Manager |
| Testing | Offensive Security. Scans: Emeka Pruitt |
| Firewalls | Network Engineering, Ruben Banks |
| Why | PCI DSS v4.0.1 requirement 11.4.5, annual. Last cycle September 2025. Assessor: Fort Duquesne Assurance Group, fieldwork starts 2026-10-05. |
| What we are testing | That the segments outside PCI scope are isolated from the card data environment and the PCI support servers. Direction tested is inbound to the in-scope hosts. |
| Pass rule | No in-scope host should answer a test source at all, on any port, unless the flow is Active on the Approved flows tab. An approved flow covers only the source, destination and service written there. |
| Method | From a test machine in each source segment: all 65,535 TCP ports and the top 100 UDP ports against every in-scope host listed for that run. Confirm by hand where useful. No password guessing, no changes to hosts, no card data copied. |
| Yard sample | Yards 14 and 27, of 31 open yards. All yards are meant to run the same firewall build. Yard numbers 9, 19 and 22 are closed sites. |
| Yard addressing | 10.(100 + yard number).x.x. VLAN 10 office, VLAN 40 POS, VLAN 60 cameras/IoT, VLAN 70 guest Wi-Fi. |
| Traffic path | Yards reach the data center, and the data center reaches yards, through the tunnel between the yard FortiGate and PIT-FG01. Both firewalls filter. |

**Sheet: Segments**

| Source segments |   |   |   |   |   |
|---|---|---|---|---|---|
| Segment | Network | Firewall interface | Trust | Test address | Who and what is on it |
| HQ users | 10.20.100.0/22 | PIT-FG01 HQ-USERS | Internal | 10.20.101.77 | Office staff at HQ, service desk included. About 520 workstations. |
| General servers | 10.20.50.0/24 | PIT-FG01 SRV-GEN | Internal | 10.20.50.240 | ERP, file, print, monitoring, backup, vulnerability scanner |
| Dev/test | 10.20.60.0/24 | PIT-FG01 DEV-TEST | Internal | 10.20.60.240 | Developers' servers, UAT |
| Vendor VPN | 10.20.200.0/24 | PIT-FG01 VPN-VENDOR | Untrusted | 10.20.200.45 | Remote access for outside vendors: payment application, cameras, HVAC. Shared address pool. |
| Yard office | 10.1xx.10.0/24 | Yard FG OFFICE | Internal | 10.114.10.240, 10.127.10.240 | Yard managers, dispatch, contractor desk PCs |
| Yard guest Wi-Fi | 10.1xx.70.0/24 | Yard FG GUEST | Untrusted | 10.114.70.187, 10.127.70.187 | Contractors and visitors |
| Yard cameras/IoT | 10.1xx.60.0/24 | Yard FG IOT | Internal | 10.114.60.240, 10.127.60.240 | Camera recorder (NVR, at .10), cameras, truck scale, door controllers |
| IT admin | 10.20.104.0/26 | PIT-FG01 IT-ADMIN | In PCI scope | Not a test source | Admin workstations, already counted as in scope |

**Sheet: In-scope hosts**

| In-scope hosts (scan targets) |   |   |   |   |   |
|---|---|---|---|---|---|
| Location | Host | IP | Class | Role | Note |
| Data center, card data VLAN 310 | pit-payapp01 | 10.20.31.10 | Card data | Payment application / switch |   |
| Data center, card data VLAN 310 | pit-payapp02 | 10.20.31.11 | Card data | Payment application / switch (standby) |   |
| Data center, card data VLAN 310 | pit-paydb01 | 10.20.31.14 | Card data | Transaction DB (SQL Server, primary) |   |
| Data center, card data VLAN 310 | pit-paydb02 | 10.20.31.15 | Card data | Transaction DB (replica) |   |
| Data center, card data VLAN 310 | pit-tokens01 | 10.20.31.18 | Card data | Token vault |   |
| Data center, card data VLAN 310 | pit-hsm01 | 10.20.31.20 | Card data | Network HSM |   |
| Data center, PCI support VLAN 320 | pit-pcijump01 | 10.20.32.5 | Support | PAM portal and jump host |   |
| Data center, PCI support VLAN 320 | pit-pcilog01 | 10.20.32.8 | Support | Log collector |   |
| Data center, PCI support VLAN 320 | pit-pcipatch01 | 10.20.32.9 | Support | Patch server (WSUS) |   |
| Data center, PCI support VLAN 320 | pit-pcidc01 | 10.20.32.12 | Support | PCI domain controller |   |
| Data center, PCI support VLAN 320 | pit-pcidc02 | 10.20.32.13 | Support | PCI domain controller |   |
| Yard 14, POS VLAN 40 | yd14-posctl | 10.114.40.5 | Card data | POS controller |   |
| Yard 14, POS VLAN 40 | yd14-reg01 | 10.114.40.11 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-reg02 | 10.114.40.12 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-reg03 | 10.114.40.13 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-reg04 | 10.114.40.14 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-reg05 | 10.114.40.15 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-reg06 | 10.114.40.16 | Card data | Register |   |
| Yard 14, POS VLAN 40 | yd14-pin01 | 10.114.40.21 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-pin02 | 10.114.40.22 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-pin03 | 10.114.40.23 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-pin04 | 10.114.40.24 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-pin05 | 10.114.40.25 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-pin06 | 10.114.40.26 | Card data | PIN pad |   |
| Yard 14, POS VLAN 40 | yd14-lblprn01 | 10.114.40.30 | Support | Label / shelf tag printer |   |
| Yard 27, POS VLAN 40 | yd27-posctl | 10.127.40.5 | Card data | POS controller |   |
| Yard 27, POS VLAN 40 | yd27-reg01 | 10.127.40.11 | Card data | Register |   |
| Yard 27, POS VLAN 40 | yd27-reg02 | 10.127.40.12 | Card data | Register |   |
| Yard 27, POS VLAN 40 | yd27-reg03 | 10.127.40.13 | Card data | Register |   |
| Yard 27, POS VLAN 40 | yd27-reg04 | 10.127.40.14 | Card data | Register | Dead since 9/8, powered off during all scans. Replacement due 9/22. |
| Yard 27, POS VLAN 40 | yd27-reg05 | 10.127.40.15 | Card data | Register |   |
| Yard 27, POS VLAN 40 | yd27-pin01 | 10.127.40.21 | Card data | PIN pad |   |
| Yard 27, POS VLAN 40 | yd27-pin02 | 10.127.40.22 | Card data | PIN pad |   |
| Yard 27, POS VLAN 40 | yd27-pin03 | 10.127.40.23 | Card data | PIN pad |   |
| Yard 27, POS VLAN 40 | yd27-pin04 | 10.127.40.24 | Card data | PIN pad |   |
| Yard 27, POS VLAN 40 | yd27-pin05 | 10.127.40.25 | Card data | PIN pad |   |
| Yard 27, POS VLAN 40 | yd27-lblprn01 | 10.127.40.30 | Support | Label / shelf tag printer |   |

**Sheet: Approved flows**

| Approved flows touching out-of-scope segments |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | From | To | Service | Purpose | Owner | Approved | Status |
| BF-01 | HQ users 10.20.100.0/22 | pit-pcijump01 | TCP 443 | PAM web portal, MFA at login | Angela Washington | 2025-02-20 | Active |
| BF-02 | IT admin 10.20.104.0/26 | pit-pcijump01 | TCP 443 | PAM web portal, MFA at login | Angela Washington | 2025-02-20 | Active |
| BF-03 | pit-erp01 10.20.50.21 | pit-payapp01 | TCP 22 | Nightly settlement file pickup over SFTP, key login | Olga Burton, Treasury | 2023-06-12 | Active |
| BF-04 | pit-mon01 10.20.50.30 | All in-scope hosts | UDP 161, ICMP echo | Monitoring | Ruben Banks | 2022-09-08 | Active |
| BF-05 | General servers 10.20.50.0/24 and Dev/test 10.20.60.0/24 | pit-pcilog01 | UDP 514, TCP 6514 | Send logs to the collector | Angela Washington | 2024-01-17 | Active |
| BF-06 | pit-scan01 10.20.50.35 | All in-scope hosts | Any | Internal vulnerability scanner | Emeka Pruitt | 2022-09-08 | Active |
| BF-07 | Vendor VPN 10.20.200.0/24 | pit-pcijump01 | TCP 443 | Payment application vendor support through PAM, MFA at login | Angela Washington | 2025-03-04 | Active |
| BF-08 | pit-bkp01 10.20.50.41 | pit-paydb01, pit-paydb02 | TCP 6160, 6162 | Database backup agent | Ruben Banks | 2024-08-27 | Active |
| BF-09 | Yard office, own yard | Label printer (.40.30), own yard | TCP 9100 | Shelf tags | Malia Harvey, Yard Ops | 2023-04-03 | Active |
| BF-10 | Yard office, own yard | POS controller (.40.5), own yard | TCP 8443 | Price book maintenance | Malia Harvey, Yard Ops | 2023-04-03 | Active |
| BF-11 | HQ users 10.20.100.0/22 | pit-tokens01 | TCP 8444 | Token admin console | Olga Burton, Treasury | 2023-06-12 | Retired 2025-11-14, console gone with the v6 upgrade |
| BF-12 | POS controller (.40.5), own yard | Camera recorder (.60.10), own yard | TCP 9910 | Register text on camera video. Outbound from scope, the controller opens the connection. | Malia Harvey, Yard Ops | 2025-10-06 | Active |

**Sheet: Ratings**

| Ratings (use the highest that applies) |   |
|---|---|
| Rating | When |
| Critical | An untrusted segment can get to an open service on a card data host, either directly or by way of a machine we have shown can be taken over. |
| High | Any other segment can get to an open service on a card data host outside an approved flow, or an untrusted segment can get to an open service on a support host outside an approved flow. |
| Medium | An internal segment can get to an open service on a support host outside an approved flow. |
| Low | The firewall lets unapproved traffic through but nothing is listening. |

**Sheet: Run log**

| Scan run log (E. Pruitt) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run | Started (ET) | Source segment | Laptop / box address | Protocol | Target list | Output file | Note |
| R01 | 2026-09-08 19:16 | HQ users | 10.20.101.77 | TCP | targets\_all.txt | dc\_scans.nmap |   |
| R02 | 2026-09-08 19:33 | HQ users | 10.20.101.77 | UDP | targets\_all.txt | dc\_scans.nmap |   |
| R03 | 2026-09-08 19:45 | General servers | 10.20.50.240 | TCP | targets\_all.txt | dc\_scans.nmap |   |
| R04 | 2026-09-08 20:03 | General servers | 10.20.50.240 | UDP | targets\_all.txt | dc\_scans.nmap |   |
| R05 | 2026-09-08 20:18 | Dev/test | 10.20.60.240 | TCP | targets\_all.txt | dc\_scans.nmap |   |
| R06 | 2026-09-08 20:36 | Dev/test | 10.20.60.240 | UDP | targets\_all.txt | dc\_scans.nmap |   |
| R07 | 2026-09-08 20:49 | Vendor VPN | 10.20.200.45 | TCP | targets\_all.txt | dc\_scans.nmap |   |
| R08 | 2026-09-08 21:07 | Vendor VPN | 10.20.200.45 | UDP | targets\_all.txt | dc\_scans.nmap |   |
| R09 | 2026-09-09 18:42 | Yard 14 office | 10.114.10.240 | TCP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R10 | 2026-09-09 18:55 | Yard 14 office | 10.114.10.240 | UDP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R11 | 2026-09-09 19:06 | Yard 14 guest Wi-Fi | 10.114.70.187 | TCP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R12 | 2026-09-09 19:19 | Yard 14 guest Wi-Fi | 10.114.70.187 | UDP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R13 | 2026-09-09 19:30 | Yard 14 cameras/IoT | 10.114.60.240 | TCP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R14 | 2026-09-09 19:41 | Yard 14 cameras/IoT | 10.114.60.240 | UDP | targets\_yd14.txt | yd14\_scans.nmap |   |
| R15 | 2026-09-10 18:37 | Yard 27 office | 10.127.10.240 | TCP | targets\_yd27.txt | yd27\_scans.nmap |   |
| R16 | 2026-09-10 18:48 | Yard 27 office | 10.127.10.240 | UDP | targets\_yd27.txt | yd27\_scans.nmap |   |
| R17 | 2026-09-10 19:00 | Yard 27 guest Wi-Fi | 10.127.70.187 | TCP | targets\_yd27.txt | yd27\_scans.nmap |   |
| R18 | 2026-09-10 19:13 | Yard 27 guest Wi-Fi | 10.127.70.187 | UDP | targets\_yd27.txt | yd27\_scans.nmap |   |
| R19 | 2026-09-10 19:24 | Yard 27 cameras/IoT | 10.127.10.240 | TCP | targets\_yd27.txt | yd27\_scans.nmap | VOID. Switch port was still on VLAN 10, laptop had an office address. Moved to VLAN 60 and reran as R20. |
| R20 | 2026-09-10 19:46 | Yard 27 cameras/IoT | 10.127.60.240 | TCP | targets\_yd27.txt | yd27\_scans.nmap |   |
| R21 | 2026-09-10 19:58 | Yard 27 cameras/IoT | 10.127.60.240 | UDP | targets\_yd27.txt | yd27\_scans.nmap |   |

## PIT-FG01.conf

[Open the file](inputs/PIT-FG01.conf) · CONF file, 34 KB

```
#config-version=FG200F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=rbanks
#hostname=PIT-FG01
#sections exported: system global, system interface, firewall address, firewall addrgrp, firewall service custom, firewall service group, firewall policy
config system global
    set hostname "PIT-FG01"
    set timezone "America/New_York"
end
config system interface
    edit "WAN1"
        set vdom "root"
        set ip 192.0.2.18 255.255.255.248
        set description "ISP handoff"
    next
    edit "CDE-PAY"
        set vdom "root"
        set ip 10.20.31.1 255.255.255.224
        set description "Card data environment"
        set interface "port5"
        set vlanid 310
    next
    edit "PCI-SUP"
        set vdom "root"
        set ip 10.20.32.1 255.255.255.224
        set description "PCI support services"
        set interface "port5"
        set vlanid 320
    next
    edit "SRV-GEN"
        set vdom "root"
        set ip 10.20.50.1 255.255.255.0
        set description "General servers"
        set interface "port6"
        set vlanid 50
    next
    edit "DEV-TEST"
        set vdom "root"
        set ip 10.20.60.1 255.255.255.0
        set description "Dev and test"
        set interface "port6"
        set vlanid 60
    next
    edit "HQ-USERS"
        set vdom "root"
        set ip 10.20.100.1 255.255.252.0
        set description "HQ workstations"
        set interface "port7"
        set vlanid 100
    next
    edit "IT-ADMIN"
        set vdom "root"
        set ip 10.20.104.1 255.255.255.192
        set description "IT admin workstations"
        set interface "port7"
        set vlanid 104
    next
    edit "VPN-VENDOR"
        set vdom "root"
        set ip 10.20.200.1 255.255.255.255
        set type tunnel
        set description "Vendor remote access"
        set interface "WAN1"
    next
    edit "SDW-YARDS"
        set vdom "root"
        set ip 10.20.254.1 255.255.255.255
        set type tunnel
        set description "Yard tunnels"
        set interface "WAN1"
    next
end
config firewall address
    edit "all"
        set uuid c8b94661-cd8d-47f9-8cdf-16830ed44bfe
    next
    edit "NET-CDE-PAY"
        set uuid 90e44eb5-d26a-477c-93a0-4787bd950d23
        set subnet 10.20.31.0 255.255.255.224
    next
    edit "NET-PCI-SUP"
        set uuid 26eae19d-5617-4239-b113-79292dbc5e6c
        set subnet 10.20.32.0 255.255.255.224
    next
    edit "NET-HQ-USERS"
        set uuid 7c43205a-a5ec-49b6-91be-25fc12f09d5b
        set subnet 10.20.100.0 255.255.252.0
    next
    edit "NET-IT-ADMIN"
        set uuid d3de06a4-aeaa-4e79-8b85-b28a5c2167e7
        set subnet 10.20.104.0 255.255.255.192
    next
    edit "NET-SRV-GEN"
        set uuid 2e2fe759-a8d3-4e55-9d58-da96adee6704
        set subnet 10.20.50.0 255.255.255.0
    next
    edit "NET-DEV-TEST"
        set uuid 0542dbe7-6f4b-4a07-9d4d-4b155886a3a3
        set subnet 10.20.60.0 255.255.255.0
    next
    edit "NET-VPN-VENDOR"
        set uuid 51957e9d-09eb-457d-95c1-d8625536719c
        set subnet 10.20.200.0 255.255.255.0
    next
    edit "NET-YARDS-ALL"
        set uuid 8046cff0-eb81-4fec-9be1-67f991e244a9
        set type iprange
        set start-ip 10.101.0.0
        set end-ip 10.134.255.255
    next
    edit "H-pit-payapp01"
        set uuid 94c5e36a-40eb-4873-b6ae-d8a18a148073
        set subnet 10.20.31.10 255.255.255.255
    next
    edit "H-pit-payapp02"
        set uuid b72ec7e6-4723-4392-aae2-2bd6f91bfdea
        set subnet 10.20.31.11 255.255.255.255
    next
    edit "H-pit-paydb01"
        set uuid 7fb794f5-4200-43bc-ac0d-76f79f369be4
        set subnet 10.20.31.14 255.255.255.255
    next
    edit "H-pit-paydb02"
        set uuid 7b5ce8a8-485e-4ae9-b099-62c1577625cb
        set subnet 10.20.31.15 255.255.255.255
    next
    edit "H-pit-tokens01"
        set uuid c8d4b3e6-fb9a-4b52-935e-d3a2bdae3aca
        set subnet 10.20.31.18 255.255.255.255
    next
    edit "H-pit-hsm01"
        set uuid 734d0f83-edf1-4956-b1c7-43ae82f6a16e
        set subnet 10.20.31.20 255.255.255.255
    next
    edit "H-pit-pcijump01"
        set uuid fbd5ff82-ab34-482e-b386-45c94c386356
        set subnet 10.20.32.5 255.255.255.255
    next
    edit "H-pit-pcilog01"
        set uuid cd83d777-f15d-407c-917d-a3ce18efc8c7
        set subnet 10.20.32.8 255.255.255.255
    next
    edit "H-pit-pcipatch01"
        set uuid 98170170-c6b2-4b95-8841-7be4505070d1
        set subnet 10.20.32.9 255.255.255.255
    next
    edit "H-pit-pcidc01"
        set uuid b6aac59d-4b4e-49aa-85ca-c4dbc0687521
        set subnet 10.20.32.12 255.255.255.255
    next
    edit "H-pit-pcidc02"
        set uuid 19d170a7-90d2-4e35-8de3-b2ad11e53912
        set subnet 10.20.32.13 255.255.255.255
    next
    edit "H-pit-erp01"
        set uuid bbe78144-7d9c-4e7d-9e01-fa13d51fc085
        set subnet 10.20.50.21 255.255.255.255
    next
    edit "H-pit-file02"
        set uuid 96b4f728-03dc-475e-aaf5-33eead70b09c
        set subnet 10.20.50.24 255.255.255.255
    next
    edit "H-pit-mon01"
        set uuid 2ffd722c-d276-4746-8b6e-0895506d0607
        set subnet 10.20.50.30 255.255.255.255
    next
    edit "H-pit-scan01"
        set uuid 765c95df-cda2-4eee-85c6-bc5cebe3c6c7
        set subnet 10.20.50.35 255.255.255.255
    next
    edit "H-pit-bkp01"
        set uuid 59b430bd-c0c1-4b86-8fc6-50ad9bb4860c
        set subnet 10.20.50.41 255.255.255.255
    next
    edit "H-processor-a"
        set uuid 31e69ce8-f3c2-498d-a2ae-4e179e2a74cc
        set subnet 198.51.100.36 255.255.255.255
    next
    edit "H-processor-b"
        set uuid 79143605-83ee-42ba-8d45-57eb555fce87
        set subnet 203.0.113.36 255.255.255.255
    next
    edit "YD01-OFFICE-NET"
        set uuid 8e1083e3-349c-4050-b6f0-5caef79f8154
        set subnet 10.101.10.0 255.255.255.0
    next
    edit "YD01-POS-NET"
        set uuid 4022c388-4866-42f1-91ef-ee657769b805
        set subnet 10.101.40.0 255.255.255.192
    next
    edit "YD01-IOT-NET"
        set uuid a786682f-f8ff-479b-b746-2a9599faddf7
        set subnet 10.101.60.0 255.255.255.0
    next
    edit "YD02-OFFICE-NET"
        set uuid 2765b1e5-35b7-4b86-8975-160296be5a65
        set subnet 10.102.10.0 255.255.255.0
    next
    edit "YD02-POS-NET"
        set uuid 84e1b532-10ab-400e-b637-3e3a5f40c7f7
        set subnet 10.102.40.0 255.255.255.192
    next
    edit "YD02-IOT-NET"
        set uuid 26cbfa5e-5573-4d72-b3cb-d2a6e3c132b0
        set subnet 10.102.60.0 255.255.255.0
    next
    edit "YD03-OFFICE-NET"
        set uuid f0fbc5d0-e05f-4522-92e1-53dcc2eb7386
        set subnet 10.103.10.0 255.255.255.0
    next
    edit "YD03-POS-NET"
        set uuid 36c73f71-837e-4291-9f67-745fa3ce2cb0
        set subnet 10.103.40.0 255.255.255.192
    next
    edit "YD03-IOT-NET"
        set uuid 097dc874-0624-4b94-ac90-9f2abebf6d62
        set subnet 10.103.60.0 255.255.255.0
    next
    edit "YD04-OFFICE-NET"
        set uuid 3584a42e-5d7a-4336-8a8a-d321bb900c99
        set subnet 10.104.10.0 255.255.255.0
    next
    edit "YD04-POS-NET"
        set uuid 4610feea-f0f2-4217-b673-5d49a4983227
        set subnet 10.104.40.0 255.255.255.192
    next
    edit "YD04-IOT-NET"
        set uuid 187721eb-8321-4936-8b5c-48496f24ab05
        set subnet 10.104.60.0 255.255.255.0
    next
    edit "YD05-OFFICE-NET"
        set uuid 3653d100-ad46-4a40-978a-115791dcb320
        set subnet 10.105.10.0 255.255.255.0
    next
    edit "YD05-POS-NET"
        set uuid ef173164-0994-40cc-9c39-6b3ebb92a9b8
        set subnet 10.105.40.0 255.255.255.192
    next
    edit "YD05-IOT-NET"
        set uuid 62d7fe6b-4b73-4c24-9003-0efa105ac1ed
        set subnet 10.105.60.0 255.255.255.0
    next
    edit "YD06-OFFICE-NET"
        set uuid 916ebc60-06b1-4bbb-a622-5b32cd8e891d
        set subnet 10.106.10.0 255.255.255.0
    next
    edit "YD06-POS-NET"
        set uuid 87564515-0b7b-468e-ac86-2c2ffdde46a5
        set subnet 10.106.40.0 255.255.255.192
    next
    edit "YD06-IOT-NET"
        set uuid 4ddd62eb-d33a-4e2c-b8fd-0c9bd34ee39a
        set subnet 10.106.60.0 255.255.255.0
    next
    edit "YD07-OFFICE-NET"
        set uuid 59c1e889-ae1d-4379-8017-7d85cf94d8b6
        set subnet 10.107.10.0 255.255.255.0
    next
    edit "YD07-POS-NET"
        set uuid 70ff836f-f5d3-44b8-96cd-44ef29592da9
        set subnet 10.107.40.0 255.255.255.192
    next
    edit "YD07-IOT-NET"
        set uuid 713a8fbf-be1c-4fe6-a7f4-d0e7ce8cc1fe
        set subnet 10.107.60.0 255.255.255.0
    next
    edit "YD08-OFFICE-NET"
        set uuid dd3ee685-a2c4-4ea7-9ca5-ef1fdbd33f48
        set subnet 10.108.10.0 255.255.255.0
    next
    edit "YD08-POS-NET"
        set uuid d5608df4-4545-4319-846e-98b3ef9a84f7
        set subnet 10.108.40.0 255.255.255.192
    next
    edit "YD08-IOT-NET"
        set uuid 767f7a7a-9906-4e50-9cb0-4312ca9021ff
        set subnet 10.108.60.0 255.255.255.0
    next
    edit "YD10-OFFICE-NET"
        set uuid 880f263d-bcfe-48cf-bc49-d56fe5038d57
        set subnet 10.110.10.0 255.255.255.0
    next
    edit "YD10-POS-NET"
        set uuid 25fa66a4-deb0-4792-82a2-d7b65b8cb981
        set subnet 10.110.40.0 255.255.255.192
    next
    edit "YD10-IOT-NET"
        set uuid aca99244-6132-4aea-9c79-20083c67d9a5
        set subnet 10.110.60.0 255.255.255.0
    next
    edit "YD11-OFFICE-NET"
        set uuid d6d4a8c9-6ef4-4d8b-9994-2abbdabdb25b
        set subnet 10.111.10.0 255.255.255.0
    next
    edit "YD11-POS-NET"
        set uuid b812d29f-df44-4a59-964e-f2e18de828bb
        set subnet 10.111.40.0 255.255.255.192
    next
    edit "YD11-IOT-NET"
        set uuid 320682ea-f180-4853-b273-3d736e7325ae
        set subnet 10.111.60.0 255.255.255.0
    next
    edit "YD12-OFFICE-NET"
        set uuid 0ab0ff07-be06-4b2e-9f88-b17f8ea4db9f
        set subnet 10.112.10.0 255.255.255.0
    next
    edit "YD12-POS-NET"
        set uuid c6dfa328-b5db-44b9-aea7-7ded5a081075
        set subnet 10.112.40.0 255.255.255.192
    next
    edit "YD12-IOT-NET"
        set uuid 2906ac07-fe56-481d-807c-b5fc237ca5dc
        set subnet 10.112.60.0 255.255.255.0
    next
    edit "YD13-OFFICE-NET"
        set uuid 23c00a02-ee67-48f1-a1bd-9ca975bbeb65
        set subnet 10.113.10.0 255.255.255.0
    next
    edit "YD13-POS-NET"
        set uuid 16ebd070-1171-4ebb-8680-9941e320f89b
        set subnet 10.113.40.0 255.255.255.192
    next
    edit "YD13-IOT-NET"
        set uuid 3a75ad7d-c417-4f80-a332-dea1ea2c7dca
        set subnet 10.113.60.0 255.255.255.0
    next
    edit "YD14-OFFICE-NET"
        set uuid ed713dc1-750f-45dc-a2eb-1959ff39a33a
        set subnet 10.114.10.0 255.255.255.0
    next
    edit "YD14-POS-NET"
        set uuid 4749cb42-84a7-4f7d-b729-7b236575ddaa
        set subnet 10.114.40.0 255.255.255.192
    next
    edit "YD14-IOT-NET"
        set uuid 5dd43878-bb0c-4643-93e6-7657ea0b51c6
        set subnet 10.114.60.0 255.255.255.0
    next
    edit "YD15-OFFICE-NET"
        set uuid 17464ef0-1895-4aad-8940-93604aa4ed0e
        set subnet 10.115.10.0 255.255.255.0
    next
    edit "YD15-POS-NET"
        set uuid 52002bc3-e235-4051-932e-dfa6c5771580
        set subnet 10.115.40.0 255.255.255.192
    next
    edit "YD15-IOT-NET"
        set uuid ca09e076-6257-4927-a2ac-d1d9e52397b7
        set subnet 10.115.60.0 255.255.255.0
    next
    edit "YD16-OFFICE-NET"
        set uuid 155cc69a-7929-4a3d-9938-47cda498fcb3
        set subnet 10.116.10.0 255.255.255.0
    next
    edit "YD16-POS-NET"
        set uuid d36840f1-bd3f-42f8-8940-224bc4fa07da
        set subnet 10.116.40.0 255.255.255.192
    next
    edit "YD16-IOT-NET"
        set uuid 6c53ab48-b5e0-4bb5-84d4-480fe9f5b59e
        set subnet 10.116.60.0 255.255.255.0
    next
    edit "YD17-OFFICE-NET"
        set uuid e111ad42-d818-4c0e-8fb5-85708628505f
        set subnet 10.117.10.0 255.255.255.0
    next
    edit "YD17-POS-NET"
        set uuid bbc6842f-f3dc-4303-a54a-4c87ee92a406
        set subnet 10.117.40.0 255.255.255.192
    next
    edit "YD17-IOT-NET"
        set uuid 2cd215b4-2e4e-4b51-9553-677aa1e3c370
        set subnet 10.117.60.0 255.255.255.0
    next
    edit "YD18-OFFICE-NET"
        set uuid 71fc86b3-4f72-4030-a9b0-b60b4a497c7f
        set subnet 10.118.10.0 255.255.255.0
    next
    edit "YD18-POS-NET"
        set uuid e614a848-f93c-45de-9a47-0112833e4b0d
        set subnet 10.118.40.0 255.255.255.192
    next
    edit "YD18-IOT-NET"
        set uuid 94b6ea0a-40cb-4932-9feb-d221fcbefbf9
        set subnet 10.118.60.0 255.255.255.0
    next
    edit "YD20-OFFICE-NET"
        set uuid 26902143-af08-4f37-b0eb-b6d2582087cf
        set subnet 10.120.10.0 255.255.255.0
    next
    edit "YD20-POS-NET"
        set uuid 6ff2b3e5-aa40-45d3-aaa6-da1d08144afc
        set subnet 10.120.40.0 255.255.255.192
    next
    edit "YD20-IOT-NET"
        set uuid 573d9756-4c84-4291-8b90-9efb3319f87b
        set subnet 10.120.60.0 255.255.255.0
    next
    edit "YD21-OFFICE-NET"
        set uuid 2ec68c58-0f24-427b-8792-756713a768bd
        set subnet 10.121.10.0 255.255.255.0
    next
    edit "YD21-POS-NET"
        set uuid bb8b34c0-b6ec-4326-840d-94a8f5f7b8f7
        set subnet 10.121.40.0 255.255.255.192
    next
    edit "YD21-IOT-NET"
        set uuid da275c9c-6ec9-43b9-8a86-b102ee9a35a4
        set subnet 10.121.60.0 255.255.255.0
    next
    edit "YD23-OFFICE-NET"
        set uuid bdced1eb-88b5-4976-bd84-a535a9ded8fb
        set subnet 10.123.10.0 255.255.255.0
    next
    edit "YD23-POS-NET"
        set uuid 8377ca71-3a7c-42a6-bece-15f7c43ffccb
        set subnet 10.123.40.0 255.255.255.192
    next
    edit "YD23-IOT-NET"
        set uuid 7dfd1cca-53bc-47a5-8cdb-3b41ebb2ec90
        set subnet 10.123.60.0 255.255.255.0
    next
    edit "YD24-OFFICE-NET"
        set uuid b684c58f-2872-4f78-9b9e-250edc3e830d
        set subnet 10.124.10.0 255.255.255.0
    next
    edit "YD24-POS-NET"
        set uuid 8a06e300-16ef-4e3e-a2a0-4ac57d528ae3
        set subnet 10.124.40.0 255.255.255.192
    next
    edit "YD24-IOT-NET"
        set uuid a9254583-c88c-4aeb-9ed0-538b67569262
        set subnet 10.124.60.0 255.255.255.0
    next
    edit "YD25-OFFICE-NET"
        set uuid b601c8ce-86ac-4f98-b264-f7bdee5e4a7d
        set subnet 10.125.10.0 255.255.255.0
    next
    edit "YD25-POS-NET"
        set uuid 8946bae7-0a09-4a30-8dd2-4561dac54eb3
        set subnet 10.125.40.0 255.255.255.192
    next
    edit "YD25-IOT-NET"
        set uuid 9dd922b3-a397-49c8-8499-e4227bc0b399
        set subnet 10.125.60.0 255.255.255.0
    next
    edit "YD26-OFFICE-NET"
        set uuid eced01ff-ac5b-46fc-88a0-422e71cdde99
        set subnet 10.126.10.0 255.255.255.0
    next
    edit "YD26-POS-NET"
        set uuid 39b7af52-5ec6-4efc-a552-c6d821934595
        set subnet 10.126.40.0 255.255.255.192
    next
    edit "YD26-IOT-NET"
        set uuid 839e2fcf-1e62-44b3-aa1d-bdea3e68b082
        set subnet 10.126.60.0 255.255.255.0
    next
    edit "YD27-OFFICE-NET"
        set uuid c8bbe5cf-9594-4e90-ae7b-be769a037272
        set subnet 10.127.10.0 255.255.255.0
    next
    edit "YD27-POS-NET"
        set uuid 2e7100fe-ad95-4254-b21c-ae368e7716aa
        set subnet 10.127.40.0 255.255.255.192
    next
    edit "YD27-IOT-NET"
        set uuid 380a6f4d-95d0-495a-8f59-88eaf7ca6e67
        set subnet 10.127.60.0 255.255.255.0
    next
    edit "YD28-OFFICE-NET"
        set uuid 51491e7f-003b-44a2-bbe2-504a6ea93053
        set subnet 10.128.10.0 255.255.255.0
    next
    edit "YD28-POS-NET"
        set uuid be79b78e-263d-4f33-ac04-e006206b06be
        set subnet 10.128.40.0 255.255.255.192
    next
    edit "YD28-IOT-NET"
        set uuid c612098b-6dc9-47bc-8b1e-1cfeabfc6b14
        set subnet 10.128.60.0 255.255.255.0
    next
    edit "YD29-OFFICE-NET"
        set uuid e2d4cce6-ad9d-4fd3-8f02-540d34d0c670
        set subnet 10.129.10.0 255.255.255.0
    next
    edit "YD29-POS-NET"
        set uuid dccbaeb9-d6df-45f5-a2fe-87ad4a1decac
        set subnet 10.129.40.0 255.255.255.192
    next
    edit "YD29-IOT-NET"
        set uuid 308f7253-1eef-4c15-a3bb-db863f24b09d
        set subnet 10.129.60.0 255.255.255.0
    next
    edit "YD30-OFFICE-NET"
        set uuid 2feecf1d-5eef-4574-a232-64d949f2c575
        set subnet 10.130.10.0 255.255.255.0
    next
    edit "YD30-POS-NET"
        set uuid 5856724e-0707-420d-a332-f8474f046e9e
        set subnet 10.130.40.0 255.255.255.192
    next
    edit "YD30-IOT-NET"
        set uuid e33c38db-aa81-4e71-9f10-2db98095ec7e
        set subnet 10.130.60.0 255.255.255.0
    next
    edit "YD31-OFFICE-NET"
        set uuid 36d96fda-b4c9-4b65-a4f1-b51631040f85
        set subnet 10.131.10.0 255.255.255.0
    next
    edit "YD31-POS-NET"
        set uuid 0c489871-3c3a-4eff-9c6a-98a293c04067
        set subnet 10.131.40.0 255.255.255.192
    next
    edit "YD31-IOT-NET"
        set uuid 83d2f76a-ce04-432b-bbcb-9a786396b1ea
        set subnet 10.131.60.0 255.255.255.0
    next
    edit "YD32-OFFICE-NET"
        set uuid eb91f296-c896-49db-8f9f-620feec89c75
        set subnet 10.132.10.0 255.255.255.0
    next
    edit "YD32-POS-NET"
        set uuid a76ff75b-3ba8-47da-b545-b308eb2dc532
        set subnet 10.132.40.0 255.255.255.192
    next
    edit "YD32-IOT-NET"
        set uuid cee3d34a-5107-4223-8256-ab536bfa5530
        set subnet 10.132.60.0 255.255.255.0
    next
    edit "YD33-OFFICE-NET"
        set uuid 2b0b3e30-cf43-4da2-904b-28e74f9cbcac
        set subnet 10.133.10.0 255.255.255.0
    next
    edit "YD33-POS-NET"
        set uuid d9034e25-6401-46e8-bc2e-cb2aed779a74
        set subnet 10.133.40.0 255.255.255.192
    next
    edit "YD33-IOT-NET"
        set uuid 4fdc306a-6625-43ff-a895-6ad77e3db2b4
        set subnet 10.133.60.0 255.255.255.0
    next
    edit "YD34-OFFICE-NET"
        set uuid ff30d682-56ce-4d80-bc0a-70f2dbe6ea5a
        set subnet 10.134.10.0 255.255.255.0
    next
    edit "YD34-POS-NET"
        set uuid b5700f38-f76f-4c6c-b00a-1744e11c4ea0
        set subnet 10.134.40.0 255.255.255.192
    next
    edit "YD34-IOT-NET"
        set uuid 6ea2af33-41be-4754-89a2-cb0578853bc1
        set subnet 10.134.60.0 255.255.255.0
    next
end
config firewall addrgrp
    edit "GRP-PAYAPP"
        set uuid 1f43f34c-4a82-4923-8543-c0046923e71c
        set member "H-pit-payapp01" "H-pit-payapp02"
    next
    edit "GRP-PAYDB"
        set uuid 02d69202-9be5-4827-8468-f88f52a2e85a
        set member "H-pit-paydb01" "H-pit-paydb02"
    next
    edit "GRP-PCI-DC"
        set uuid f9d24359-efdd-44df-b469-ab422b8bc865
        set member "H-pit-pcidc01" "H-pit-pcidc02"
    next
    edit "GRP-SERVER-NETS"
        set uuid 330c1b45-5863-40d0-80f9-be9adfd36056
        set member "NET-SRV-GEN" "NET-DEV-TEST"
    next
    edit "GRP-PROCESSOR"
        set uuid d622c78e-6002-48e3-9502-4e099fb52e4d
        set member "H-processor-a" "H-processor-b"
    next
    edit "GRP-YARD-OFFICE"
        set uuid c0175d38-047d-4257-a505-d623bbede235
        set member "YD01-OFFICE-NET" "YD02-OFFICE-NET" "YD03-OFFICE-NET" "YD04-OFFICE-NET" "YD05-OFFICE-NET" "YD06-OFFICE-NET" "YD07-OFFICE-NET" "YD08-OFFICE-NET" "YD10-OFFICE-NET" "YD11-OFFICE-NET" "YD12-OFFICE-NET" "YD13-OFFICE-NET" "YD14-OFFICE-NET" "YD15-OFFICE-NET" "YD16-OFFICE-NET" "YD17-OFFICE-NET" "YD18-OFFICE-NET" "YD20-OFFICE-NET" "YD21-OFFICE-NET" "YD23-OFFICE-NET" "YD24-OFFICE-NET" "YD25-OFFICE-NET" "YD26-OFFICE-NET" "YD27-OFFICE-NET" "YD28-OFFICE-NET" "YD29-OFFICE-NET" "YD30-OFFICE-NET" "YD31-OFFICE-NET" "YD32-OFFICE-NET" "YD33-OFFICE-NET" "YD34-OFFICE-NET"
    next
    edit "GRP-YARD-POS"
        set uuid 93fbea3d-0de0-4cbe-b27d-a509f39ac368

… (the rest is in the original file)
```

## YD14-FG60.conf

[Open the file](inputs/YD14-FG60.conf) · CONF file, 11 KB

```
#config-version=FGT60F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=rbanks
#hostname=YD14-FG60
#sections exported: system global, system interface, firewall address, firewall addrgrp, firewall service custom, firewall service group, firewall policy
config system global
    set hostname "YD14-FG60"
    set timezone "America/New_York"
end
config system interface
    edit "wan1"
        set vdom "root"
        set description "ISP handoff (DHCP)"
    next
    edit "OFFICE"
        set vdom "root"
        set ip 10.114.10.1 255.255.255.0
        set description "Yard office"
        set interface "internal"
        set vlanid 10
    next
    edit "POS"
        set vdom "root"
        set ip 10.114.40.1 255.255.255.192
        set description "Registers and PIN pads"
        set interface "internal"
        set vlanid 40
    next
    edit "IOT"
        set vdom "root"
        set ip 10.114.60.1 255.255.255.0
        set description "Cameras, scales, door controllers"
        set interface "internal"
        set vlanid 60
    next
    edit "GUEST"
        set vdom "root"
        set ip 10.114.70.1 255.255.255.0
        set description "Contractor / guest Wi-Fi"
        set interface "internal"
        set vlanid 70
    next
    edit "HUB-PIT"
        set vdom "root"
        set ip 10.20.254.114 255.255.255.255
        set type tunnel
        set description "Tunnel to PIT-FG01"
        set interface "wan1"
    next
end
config firewall address
    edit "all"
        set uuid a4f6113c-a35e-444e-8426-50d70c8a03e3
    next
    edit "NET-CDE-PAY"
        set uuid 662342ff-3a98-4adb-b770-cff02ac7c147
        set subnet 10.20.31.0 255.255.255.224
    next
    edit "NET-PCI-SUP"
        set uuid a44f1429-75b2-404b-b52b-5cc588a468ab
        set subnet 10.20.32.0 255.255.255.224
    next
    edit "NET-HQ-USERS"
        set uuid 9fc49d87-d18d-4bc7-b668-4acd3ee0d505
        set subnet 10.20.100.0 255.255.252.0
    next
    edit "NET-VPN-VENDOR"
        set uuid 7053251c-f2d7-4934-b099-0b5c8356b6fa
        set subnet 10.20.200.0 255.255.255.0
    next
    edit "H-pit-pcijump01"
        set uuid a1b7f736-8e7c-44aa-8057-24490c4500d7
        set subnet 10.20.32.5 255.255.255.255
    next
    edit "H-pit-mon01"
        set uuid a621468d-2138-4b15-9239-58baafea548a
        set subnet 10.20.50.30 255.255.255.255
    next
    edit "H-pit-scan01"
        set uuid 825a9dff-565a-4b1b-85e1-9630023f329d
        set subnet 10.20.50.35 255.255.255.255
    next
    edit "NET-PIT-DC"
        set uuid fbdab058-52de-4b57-8a4f-61305947aef2
        set subnet 10.20.0.0 255.255.0.0
    next
    edit "YD14-OFFICE-NET"
        set uuid 3e948cc2-f6de-45a4-9218-2e38e54a60bb
        set subnet 10.114.10.0 255.255.255.0
    next
    edit "YD14-POS-NET"
        set uuid c0109e1a-3f8c-466a-8391-ef27a28da58b
        set subnet 10.114.40.0 255.255.255.192
    next
    edit "YD14-IOT-NET"
        set uuid f8bb657e-9bb8-4c09-ad72-e728e7038f20
        set subnet 10.114.60.0 255.255.255.0
    next
    edit "YD14-GUEST-NET"
        set uuid 1c9695db-18dd-4e19-89c2-c15a4f057f80
        set subnet 10.114.70.0 255.255.255.0
    next
    edit "YD14-POSCTL"
        set uuid a62b6c51-3b8a-4e77-a850-a6927de0bf55
        set subnet 10.114.40.5 255.255.255.255
    next
    edit "YD14-LBLPRN"
        set uuid 895d589f-d773-4d58-9c23-d6b6e8e1699d
        set subnet 10.114.40.30 255.255.255.255
    next
    edit "YD14-NVR"
        set uuid ae163e78-5ad6-48b0-8104-5b7799639075
        set subnet 10.114.60.10 255.255.255.255
    next
end
config firewall service custom
    edit "ALL"
        set protocol IP
    next
    edit "PING"
        set protocol ICMP
        set icmptype 8
        unset icmpcode
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "DNS"
        set tcp-portrange 53
        set udp-portrange 53
    next
    edit "NTP"
        set tcp-portrange 123
        set udp-portrange 123
    next
    edit "SNMP"
        set tcp-portrange 161-162
        set udp-portrange 161-162
    next
    edit "SYSLOG"
        set udp-portrange 514
    next
    edit "VNC"
        set tcp-portrange 5900
    next
    edit "RTSP"
        set tcp-portrange 554 7070 8554
        set udp-portrange 554
    next
    edit "KERBEROS"
        set tcp-portrange 88 464
        set udp-portrange 88 464
    next
    edit "LDAP"
        set tcp-portrange 389
        set udp-portrange 389
    next
    edit "DCE-RPC"
        set tcp-portrange 135
        set udp-portrange 135
    next
    edit "SYSLOG-TLS"
        set tcp-portrange 6514
    next
    edit "ELASTIC"
        set tcp-portrange 9200
    next
    edit "TCP-8443"
        set tcp-portrange 8443
    next
    edit "TCP-8531"
        set tcp-portrange 8531
    next
    edit "TCP-9100"
        set tcp-portrange 9100
    next
    edit "TCP-9910"
        set tcp-portrange 9910
    next
end
config firewall service group
    edit "SG-DESKTOP-SUPPORT"
        set member "DCE-RPC" "SMB" "RDP" "VNC"
    next
    edit "SG-CAMERA"
        set member "HTTPS" "RTSP" "SSH"
    next
    edit "SG-POS-OUT"
        set member "HTTPS" "TCP-8443" "TCP-8531" "SYSLOG-TLS" "SYSLOG" "ELASTIC" "DNS" "KERBEROS" "LDAP" "SMB" "DCE-RPC" "NTP"
    next
end
config firewall policy
    edit 1
        set name "POS-to-DC"
        set uuid 1606a034-1300-485e-81cb-152cf0f0f848
        set srcintf "POS"
        set dstintf "HUB-PIT"
        set action accept
        set srcaddr "YD14-POS-NET"
        set dstaddr "NET-CDE-PAY" "NET-PCI-SUP"
        set schedule "always"
        set service "SG-POS-OUT"
        set logtraffic all
    next
    edit 2
        set name "OFFICE-to-DC"
        set uuid aa0aee93-a35e-4249-b095-fa9f3c14da37
        set srcintf "OFFICE"
        set dstintf "HUB-PIT"
        set action accept
        set srcaddr "YD14-OFFICE-NET"
        set dstaddr "NET-PIT-DC"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "hub does the filtering"
    next
    edit 3
        set name "HUB-VULNSCAN"
        set uuid 45010ed2-59de-4f7e-b2d7-9cde1ba65a2e
        set srcintf "HUB-PIT"
        set dstintf "OFFICE" "POS" "IOT"
        set action accept
        set srcaddr "H-pit-scan01"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "BF-06"
    next
    edit 4
        set name "HUB-MON"
        set uuid 28717b9f-727d-4938-b9fb-bda4b3180385
        set srcintf "HUB-PIT"
        set dstintf "OFFICE" "POS" "IOT"
        set action accept
        set srcaddr "H-pit-mon01"
        set dstaddr "all"
        set schedule "always"
        set service "SNMP" "PING"
        set logtraffic all
        set comments "BF-04"
    next
    edit 5
        set name "JUMP-POS"
        set uuid 9553a53b-b1c2-4737-b26e-2b865a6faec5
        set srcintf "HUB-PIT"
        set dstintf "POS"
        set action accept
        set srcaddr "H-pit-pcijump01"
        set dstaddr "YD14-POS-NET"
        set schedule "always"
        set service "RDP"
        set logtraffic all
    next
    edit 6
        set name "HQ-SUPPORT"
        set uuid ae04d3df-0608-4dd6-8402-7b2857c3644f
        set srcintf "HUB-PIT"
        set dstintf "OFFICE"
        set action accept
        set srcaddr "NET-HQ-USERS"
        set dstaddr "YD14-OFFICE-NET"
        set schedule "always"
        set service "SG-DESKTOP-SUPPORT" "PING"
        set logtraffic all
    next
    edit 7
        set name "PRICEBOOK"
        set uuid 8e58f40b-2815-487c-b3f1-e0413bc61e27
        set srcintf "OFFICE"
        set dstintf "POS"
        set action accept
        set srcaddr "YD14-OFFICE-NET"
        set dstaddr "YD14-POSCTL"
        set schedule "always"
        set service "TCP-8443" "SMB"
        set logtraffic all
        set comments "BF-10; SMB added for promo sign files 6/2/26"
    next
    edit 8
        set name "LABEL-PRINT"
        set uuid c6a52189-1022-4525-aba7-dd3dac67c5e4
        set srcintf "OFFICE"
        set dstintf "POS"
        set action accept
        set srcaddr "YD14-OFFICE-NET"
        set dstaddr "YD14-LBLPRN"
        set schedule "always"
        set service "TCP-9100"
        set logtraffic all
        set comments "BF-09"
    next
    edit 9
        set name "NVR-VIEW"
        set uuid dc07be18-f8c0-4d62-a705-b3e91b4bd93a
        set srcintf "OFFICE"
        set dstintf "IOT"
        set action accept
        set srcaddr "YD14-OFFICE-NET"
        set dstaddr "YD14-NVR"
        set schedule "always"
        set service "SG-CAMERA"
        set logtraffic all
    next
    edit 10
        set name "VENDOR-CAM"
        set uuid 2c2cc6c2-16ea-444b-8fa1-6367b30389e4
        set srcintf "HUB-PIT"
        set dstintf "IOT"
        set action accept
        set srcaddr "NET-VPN-VENDOR"
        set dstaddr "YD14-IOT-NET"
        set schedule "always"
        set service "SG-CAMERA"
        set logtraffic all
    next
    edit 11
        set name "POS-TEXT-OVERLAY"
        set uuid 1daa8d8b-3917-4107-ab97-2e4d07408683
        set srcintf "POS"
        set dstintf "IOT"
        set action accept
        set srcaddr "YD14-POSCTL"
        set dstaddr "YD14-NVR"
        set schedule "always"
        set service "TCP-9910"
        set logtraffic all
        set comments "BF-12 register text on camera video"
    next
    edit 12
        set name "OFFICE-INTERNET"
        set uuid 38eac039-b27f-4150-b334-98883a27a2cc
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD14-OFFICE-NET"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 13
        set name "IOT-NTP"
        set uuid fe249e18-f0c9-4da1-a79b-eab8046071bb
        set srcintf "IOT"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD14-IOT-NET"
        set dstaddr "all"
        set schedule "always"
        set service "NTP" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 14
        set name "GUEST-INTERNET"
        set uuid 3d956c85-947a-4167-a80f-5c82eb257ea0
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD14-GUEST-NET"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 99
        set name "DENY-LOG-ALL"
        set uuid 92c755d4-a751-48fd-9d94-63c0926bbc5f
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

## YD27-FG60.conf

[Open the file](inputs/YD27-FG60.conf) · CONF file, 11 KB

```
#config-version=FGT60F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=rbanks
#hostname=YD27-FG60
#sections exported: system global, system interface, firewall address, firewall addrgrp, firewall service custom, firewall service group, firewall policy
config system global
    set hostname "YD27-FG60"
    set timezone "America/New_York"
end
config system interface
    edit "wan1"
        set vdom "root"
        set description "ISP handoff (DHCP)"
    next
    edit "OFFICE"
        set vdom "root"
        set ip 10.127.10.1 255.255.255.0
        set description "Yard office"
        set interface "internal"
        set vlanid 10
    next
    edit "POS"
        set vdom "root"
        set ip 10.127.40.1 255.255.255.192
        set description "Registers and PIN pads"
        set interface "internal"
        set vlanid 40
    next
    edit "IOT"
        set vdom "root"
        set ip 10.127.60.1 255.255.255.0
        set description "Cameras, scales, door controllers"
        set interface "internal"
        set vlanid 60
    next
    edit "GUEST"
        set vdom "root"
        set ip 10.127.70.1 255.255.255.0
        set description "Contractor / guest Wi-Fi"
        set interface "internal"
        set vlanid 70
    next
    edit "HUB-PIT"
        set vdom "root"
        set ip 10.20.254.127 255.255.255.255
        set type tunnel
        set description "Tunnel to PIT-FG01"
        set interface "wan1"
    next
end
config firewall address
    edit "all"
        set uuid 79c4ca71-fb53-42a7-b0ff-7a341362176a
    next
    edit "NET-CDE-PAY"
        set uuid 1b8370bf-4ae8-4107-a713-a70b94cb9c06
        set subnet 10.20.31.0 255.255.255.224
    next
    edit "NET-PCI-SUP"
        set uuid 9623e694-d161-4ef9-b08b-1e36a23d600a
        set subnet 10.20.32.0 255.255.255.224
    next
    edit "NET-HQ-USERS"
        set uuid 8b5e9a4d-0cb3-47d6-bb86-45c0b9b7b947
        set subnet 10.20.100.0 255.255.252.0
    next
    edit "NET-VPN-VENDOR"
        set uuid 809ffc96-301f-4ad2-b34f-a1cce6dabe93
        set subnet 10.20.200.0 255.255.255.0
    next
    edit "H-pit-pcijump01"
        set uuid 07953b5e-eb8b-4ccb-b8a6-8f2c0eed2701
        set subnet 10.20.32.5 255.255.255.255
    next
    edit "H-pit-mon01"
        set uuid e835b82a-2f49-4dd9-a8b1-87fcd50cd52b
        set subnet 10.20.50.30 255.255.255.255
    next
    edit "H-pit-scan01"
        set uuid ce663b2f-df41-4e5e-825d-6f5600ce5596
        set subnet 10.20.50.35 255.255.255.255
    next
    edit "NET-PIT-DC"
        set uuid ae80c097-3c6e-4aff-b7ea-046d6a903add
        set subnet 10.20.0.0 255.255.0.0
    next
    edit "YD27-OFFICE-NET"
        set uuid 3d0a619e-2c93-4a19-a9a0-1c93fcac3a61
        set subnet 10.127.10.0 255.255.255.0
    next
    edit "YD27-POS-NET"
        set uuid 69b06c31-45ef-42fc-ab1a-22ccc10c1cf3
        set subnet 10.127.40.0 255.255.255.192
    next
    edit "YD27-IOT-NET"
        set uuid a2c7da52-1b3d-4f09-8c7b-dde13575b85a
        set subnet 10.127.60.0 255.255.255.0
    next
    edit "YD27-GUEST-NET"
        set uuid 45818f64-bb2a-4717-8a1d-a9ca6dab41bd
        set subnet 10.127.70.0 255.255.255.0
    next
    edit "YD27-POSCTL"
        set uuid 4429b98b-30f8-4ecb-b83b-4548f576ee15
        set subnet 10.127.40.5 255.255.255.255
    next
    edit "YD27-LBLPRN"
        set uuid e60e74ce-394d-4173-8044-06c30df2025c
        set subnet 10.127.40.30 255.255.255.255
    next
    edit "YD27-NVR"
        set uuid 96b46158-8f4c-4935-a35c-7846a3d360c3
        set subnet 10.127.60.10 255.255.255.255
    next
end
config firewall service custom
    edit "ALL"
        set protocol IP
    next
    edit "PING"
        set protocol ICMP
        set icmptype 8
        unset icmpcode
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "DNS"
        set tcp-portrange 53
        set udp-portrange 53
    next
    edit "NTP"
        set tcp-portrange 123
        set udp-portrange 123
    next
    edit "SNMP"
        set tcp-portrange 161-162
        set udp-portrange 161-162
    next
    edit "SYSLOG"
        set udp-portrange 514
    next
    edit "VNC"
        set tcp-portrange 5900
    next
    edit "RTSP"
        set tcp-portrange 554 7070 8554
        set udp-portrange 554
    next
    edit "KERBEROS"
        set tcp-portrange 88 464
        set udp-portrange 88 464
    next
    edit "LDAP"
        set tcp-portrange 389
        set udp-portrange 389
    next
    edit "DCE-RPC"
        set tcp-portrange 135
        set udp-portrange 135
    next
    edit "SYSLOG-TLS"
        set tcp-portrange 6514
    next
    edit "ELASTIC"
        set tcp-portrange 9200
    next
    edit "TCP-8443"
        set tcp-portrange 8443
    next
    edit "TCP-8531"
        set tcp-portrange 8531
    next
    edit "TCP-9100"
        set tcp-portrange 9100
    next
    edit "TCP-9910"
        set tcp-portrange 9910
    next
end
config firewall service group
    edit "SG-DESKTOP-SUPPORT"
        set member "DCE-RPC" "SMB" "RDP" "VNC"
    next
    edit "SG-CAMERA"
        set member "HTTPS" "RTSP" "SSH"
    next
    edit "SG-POS-OUT"
        set member "HTTPS" "TCP-8443" "TCP-8531" "SYSLOG-TLS" "SYSLOG" "ELASTIC" "DNS" "KERBEROS" "LDAP" "SMB" "DCE-RPC" "NTP"
    next
end
config firewall policy
    edit 1
        set name "POS-to-DC"
        set uuid afdc2c44-fa27-443e-9278-8225e6aef9a5
        set srcintf "POS"
        set dstintf "HUB-PIT"
        set action accept
        set srcaddr "YD27-POS-NET"
        set dstaddr "NET-CDE-PAY" "NET-PCI-SUP"
        set schedule "always"
        set service "SG-POS-OUT"
        set logtraffic all
    next
    edit 2
        set name "OFFICE-to-DC"
        set uuid b89299be-3e55-439e-bce4-bf28747b2ce1
        set srcintf "OFFICE"
        set dstintf "HUB-PIT"
        set action accept
        set srcaddr "YD27-OFFICE-NET"
        set dstaddr "NET-PIT-DC"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "hub does the filtering"
    next
    edit 3
        set name "HUB-VULNSCAN"
        set uuid 4c1670c9-11f5-4130-ae48-7ac67d0060e0
        set srcintf "HUB-PIT"
        set dstintf "OFFICE" "POS" "IOT"
        set action accept
        set srcaddr "H-pit-scan01"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "BF-06"
    next
    edit 4
        set name "HUB-MON"
        set uuid c2aba2a1-cfe9-4620-b1e4-92f5e07c7a27
        set srcintf "HUB-PIT"
        set dstintf "OFFICE" "POS" "IOT"
        set action accept
        set srcaddr "H-pit-mon01"
        set dstaddr "all"
        set schedule "always"
        set service "SNMP" "PING"
        set logtraffic all
        set comments "BF-04"
    next
    edit 5
        set name "JUMP-POS"
        set uuid 998a13d8-88e7-4799-91ed-b5fb09a690f8
        set srcintf "HUB-PIT"
        set dstintf "POS"
        set action accept
        set srcaddr "H-pit-pcijump01"
        set dstaddr "YD27-POS-NET"
        set schedule "always"
        set service "RDP"
        set logtraffic all
    next
    edit 6
        set name "HQ-SUPPORT"
        set uuid d7637d5a-2c75-4646-8511-1650d4df4c11
        set srcintf "HUB-PIT"
        set dstintf "OFFICE" "POS" "IOT"
        set action accept
        set srcaddr "NET-HQ-USERS"
        set dstaddr "all"
        set schedule "always"
        set service "SG-DESKTOP-SUPPORT" "PING"
        set logtraffic all
        set comments "opened up during 5/11 reg outage INC0093350"
    next
    edit 7
        set name "PRICEBOOK"
        set uuid e7d2ca7a-edc8-4c57-bb81-dad89b23e225
        set srcintf "OFFICE"
        set dstintf "POS"
        set action accept
        set srcaddr "YD27-OFFICE-NET"
        set dstaddr "YD27-POSCTL"
        set schedule "always"
        set service "TCP-8443"
        set logtraffic all
        set comments "BF-10"
    next
    edit 8
        set name "LABEL-PRINT"
        set uuid 499b072e-c581-4db4-abb0-a1bd833998ef
        set srcintf "OFFICE"
        set dstintf "POS"
        set action accept
        set srcaddr "YD27-OFFICE-NET"
        set dstaddr "YD27-LBLPRN"
        set schedule "always"
        set service "TCP-9100"
        set logtraffic all
        set comments "BF-09"
    next
    edit 9
        set name "NVR-VIEW"
        set uuid 84b03a22-78e8-4c5f-8d23-54c308dddc46
        set srcintf "OFFICE"
        set dstintf "IOT"
        set action accept
        set srcaddr "YD27-OFFICE-NET"
        set dstaddr "YD27-NVR"
        set schedule "always"
        set service "SG-CAMERA"
        set logtraffic all
    next
    edit 10
        set name "VENDOR-CAM"
        set uuid fc0bb96a-aa36-410a-ad23-239951b3237e
        set srcintf "HUB-PIT"
        set dstintf "IOT"
        set action accept
        set srcaddr "NET-VPN-VENDOR"
        set dstaddr "YD27-IOT-NET"
        set schedule "always"
        set service "SG-CAMERA"
        set logtraffic all
    next
    edit 11
        set name "POS-TEXT-OVERLAY"
        set uuid c84c0a9f-1adc-4746-a361-d70ad489ebc3
        set srcintf "POS"
        set dstintf "IOT"
        set action accept
        set srcaddr "YD27-POSCTL"
        set dstaddr "YD27-NVR"
        set schedule "always"
        set service "TCP-9910"
        set logtraffic all
        set comments "BF-12 register text on camera video"
    next
    edit 15
        set name "NVR-OVERLAY-RTN"
        set uuid 59dc7607-e921-4278-ad6f-d3e0f672eac8
        set srcintf "IOT"
        set dstintf "POS"
        set action accept
        set srcaddr "YD27-IOT-NET"
        set dstaddr "YD27-POSCTL"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "return traffic for text overlay per camera installer 4/22/26"
    next
    edit 12
        set name "OFFICE-INTERNET"
        set uuid 46e9faec-ea7a-4ba5-9dc1-c534e587ebda
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD27-OFFICE-NET"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 13
        set name "IOT-NTP"
        set uuid b0c05945-72aa-4553-9811-45e0ab7a7d5e
        set srcintf "IOT"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD27-IOT-NET"
        set dstaddr "all"
        set schedule "always"
        set service "NTP" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 14
        set name "GUEST-INTERNET"
        set uuid 52c44510-e3e5-4968-b997-75a05682fb0b
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "YD27-GUEST-NET"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 99
        set name "DENY-LOG-ALL"
        set uuid f32b5c4c-ebed-4ac1-b069-2a41d06b0cb0
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

## dc\_scans.nmap

[Open the file](inputs/dc_scans.nmap) · NMAP file, 56 KB

```
# Nmap 7.95 scan initiated Tue Sep  8 19:16:00 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_all.txt -oN dc_scans.nmap --append-output
Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set (0.0007s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE     REASON
8444/tcp closed pcsync-http reset ttl 63

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set (0.0007s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT    STATE SERVICE REASON
443/tcp open  https   syn-ack ttl 127

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.30 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.5
Host is up, received user-set (0.028s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  open   msrpc         syn-ack ttl 126
445/tcp  open   microsoft-ds  syn-ack ttl 126
3389/tcp open   ms-wbt-server syn-ack ttl 126
5900/tcp closed vnc           reset ttl 126

Nmap scan report for 10.127.40.11
Host is up, received user-set (0.018s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  open   msrpc         syn-ack ttl 126
445/tcp  open   microsoft-ds  syn-ack ttl 126
3389/tcp open   ms-wbt-server syn-ack ttl 126
5900/tcp closed vnc           reset ttl 126

Nmap scan report for 10.127.40.12
Host is up, received user-set (0.028s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  open   msrpc         syn-ack ttl 126
445/tcp  open   microsoft-ds  syn-ack ttl 126
3389/tcp open   ms-wbt-server syn-ack ttl 126
5900/tcp closed vnc           reset ttl 126

Nmap scan report for 10.127.40.13
Host is up, received user-set (0.029s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  open   msrpc         syn-ack ttl 126
445/tcp  open   microsoft-ds  syn-ack ttl 126
3389/tcp open   ms-wbt-server syn-ack ttl 126
5900/tcp closed vnc           reset ttl 126

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set (0.018s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  open   msrpc         syn-ack ttl 126
445/tcp  open   microsoft-ds  syn-ack ttl 126
3389/tcp open   ms-wbt-server syn-ack ttl 126
5900/tcp closed vnc           reset ttl 126

Nmap scan report for 10.127.40.21
Host is up, received user-set (0.022s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

Nmap scan report for 10.127.40.22
Host is up, received user-set (0.024s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

Nmap scan report for 10.127.40.23
Host is up, received user-set (0.014s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

Nmap scan report for 10.127.40.24
Host is up, received user-set (0.018s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

Nmap scan report for 10.127.40.25
Host is up, received user-set (0.027s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

Nmap scan report for 10.127.40.30
Host is up, received user-set (0.021s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
135/tcp  closed msrpc         reset ttl 62
445/tcp  closed microsoft-ds  reset ttl 62
3389/tcp closed ms-wbt-server reset ttl 62
5900/tcp closed vnc           reset ttl 62

# Nmap done at Tue Sep  8 19:32:19 2026 -- 37 IP addresses (37 hosts up) scanned in 979.45 seconds
# Nmap 7.95 scan initiated Tue Sep  8 19:33:47 2026 as: /usr/lib/nmap/nmap --privileged -sU -Pn -n --top-ports 100 --reason --max-retries 2 -iL targets_all.txt -oN dc_scans.nmap --append-output
Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 100 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 100 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 100 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 100 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 100 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 100 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 100 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 100 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 100 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 100 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 100 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 100 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 100 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 100 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 100 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 100 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 100 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 100 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 100 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 100 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 100 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 100 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 100 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 100 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set.
All 100 scanned ports on 10.114.40.30 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.5
Host is up, received user-set (0.027s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 126

Nmap scan report for 10.127.40.11
Host is up, received user-set (0.017s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 126

Nmap scan report for 10.127.40.12
Host is up, received user-set (0.019s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 126

Nmap scan report for 10.127.40.13
Host is up, received user-set (0.015s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 126

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 100 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set (0.026s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 126

Nmap scan report for 10.127.40.21
Host is up, received user-set (0.022s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

Nmap scan report for 10.127.40.22
Host is up, received user-set (0.017s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

Nmap scan report for 10.127.40.23
Host is up, received user-set (0.017s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

Nmap scan report for 10.127.40.24
Host is up, received user-set (0.015s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

Nmap scan report for 10.127.40.25
Host is up, received user-set (0.017s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

Nmap scan report for 10.127.40.30
Host is up, received user-set (0.022s latency).
Not shown: 99 open|filtered udp ports (no-response)
PORT    STATE  SERVICE REASON
135/udp closed unknown port-unreach ttl 62

# Nmap done at Tue Sep  8 19:34:43 2026 -- 37 IP addresses (37 hosts up) scanned in 55.91 seconds
# Nmap 7.95 scan initiated Tue Sep  8 19:45:27 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_all.txt -oN dc_scans.nmap --append-output
Nmap scan report for 10.20.31.10
Host is up, received user-set (0.0012s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT   STATE SERVICE REASON
22/tcp open  ssh     syn-ack ttl 63

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set (0.0005s latency).
Not shown: 65533 filtered tcp ports (no-response)
PORT     STATE SERVICE    REASON
6514/tcp open  syslog-tls syn-ack ttl 63
9200/tcp open  wap-wsp    syn-ack ttl 63

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.23 are in ignored states.

… (the rest is in the original file)
```

## followup\_notes.txt

[Open the file](inputs/followup_notes.txt) · text, 5 KB

```
PCI-SEG-2026 hands-on follow-up
E. Pruitt, 9/9 to 9/11/26
Just poking at things that answered so we know what they are. Haven't matched
anything to approved flows or looked at the firewall rules.

========================================================================
9/9  20:05  yard 14, office VLAN, laptop 10.114.10.240
========================================================================
$ smbclient -N -L //10.114.40.5
session setup failed: NT_STATUS_ACCESS_DENIED

$ nmap -Pn -n -p445 --script smb2-security-mode 10.114.40.5
PORT    STATE SERVICE
445/tcp open  microsoft-ds
Host script results:
| smb2-security-mode:
|   3:1:1:
|_    Message signing enabled but not required

Yard manager says corporate copies promo sign files to the controller over a
mapped drive now. She has it as P: on her PC.

========================================================================
9/10  20:10  yard 27, cameras/IoT VLAN, laptop 10.127.60.240
========================================================================
Looked at the camera recorder while I was plugged in next to it.

$ nmap -Pn -n -sV -p22,443,554 10.127.60.10
PORT    STATE SERVICE  VERSION
22/tcp  open  ssh      Dropbear sshd 2019.78 (protocol 2.0)
443/tcp open  ssl/http nginx
554/tcp open  rtsp

Factory login from the sticker still works on the web page AND on ssh.

$ ssh admin@10.127.60.10
admin@10.127.60.10's password:
BusyBox v1.31.1 built-in shell (ash)
~ # id
uid=0(root) gid=0(root)
~ # nc -w 3 10.127.40.5 445 </dev/null; echo $?
0
~ # nc -w 3 10.127.40.5 1433 </dev/null; echo $?
0
~ # exit

So that's root on the recorder, and from the recorder to the POS controller.
Logged out, changed nothing. Didn't get to the yard 14 recorder.

$ smbclient -N -L //10.127.40.5
        Sharename       Type      Comment
        ---------       ----      -------
        ADMIN$          Disk      Remote Admin
        C$              Disk      Default share
        EJARCHIVE       Disk      Electronic journal archive
        IPC$            IPC       Remote IPC

$ smbclient -N //10.127.40.5/EJARCHIVE -c 'ls'
  EJ_20260907.txt                     A   418832  Mon Sep  7 21:14:02 2026
  EJ_20260908.txt                     A   452107  Tue Sep  8 21:13:47 2026
  EJ_20260909.txt                     A   437590  Wed Sep  9 21:15:20 2026

Opened one journal on screen to see what's in it. Card numbers are last four
only. Kept no copy. Guest read works on that share, no login.

========================================================================
9/11  09:20  HQ users, 10.20.101.77
========================================================================
$ nc -vz 10.20.31.18 8444
(UNKNOWN) [10.20.31.18] 8444 (?) : Connection refused

$ nmap -Pn -n -p445,3389 --script smb2-security-mode,rdp-enum-encryption 10.127.40.11
PORT     STATE SERVICE
445/tcp  open  microsoft-ds
3389/tcp open  ms-wbt-server
| rdp-enum-encryption:
|   Security layer
|     CredSSP (NLA): SUCCESS
|     CredSSP with Early User Auth: SUCCESS
|_    RDSTLS: SUCCESS
Host script results:
| smb2-security-mode:
|   3:1:1:
|_    Message signing enabled but not required

$ smbclient -N -L //10.127.40.11
session setup failed: NT_STATUS_ACCESS_DENIED

========================================================================
9/11  10:05  general servers, 10.20.50.240
========================================================================
$ ssh -v -o BatchMode=yes sftptest@10.20.31.10 2>&1 | grep -E 'remote software|can continue'
debug1: Remote protocol version 2.0, remote software version OpenSSH_8.7
debug1: Authentications that can continue: publickey,password

$ curl -s 'http://10.20.32.8:9200/_cat/indices?h=index,docs.count,store.size'
winlogbeat-pci-2026.09.09  1184220 1.1gb
winlogbeat-pci-2026.09.10  1201764 1.1gb
fortigate-2026.09.10       6630418 3.9gb
payapp-audit-2026.09        884102 612mb

No login asked for. Listed the indexes and stopped there. Same answer from dev/test.

========================================================================
9/11  10:40  dev/test, 10.20.60.240
========================================================================
$ nmap -Pn -n -sV -p1433 10.20.31.14
PORT     STATE SERVICE  VERSION
1433/tcp open  ms-sql-s Microsoft SQL Server 2019 15.00.4430

Login prompt only. Didn't try any accounts.

========================================================================
9/11  11:15  vendor VPN test account, 10.20.200.45
========================================================================
$ nmap -Pn -n -sV -p443,3389,5985 10.20.32.5
PORT     STATE SERVICE       VERSION
443/tcp  open  ssl/http      Microsoft IIS httpd 10.0
3389/tcp open  ms-wbt-server Microsoft Terminal Services
5985/tcp open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)

443 is the PAM login and prompts for MFA. 3389 goes straight to a Windows
login (NLA), no MFA prompt that I could see. Only tested jump01 from here.
```

## yd14\_scans.nmap

[Open the file](inputs/yd14_scans.nmap) · NMAP file, 28 KB

```
# Nmap 7.95 scan initiated Wed Sep  9 18:42:36 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd14.txt -oN yd14_scans.nmap --append-output
Nmap scan report for 10.114.40.5
Host is up, received user-set (0.0017s latency).
Not shown: 65533 filtered tcp ports (no-response)
PORT     STATE SERVICE      REASON
445/tcp  open  microsoft-ds syn-ack ttl 127
8443/tcp open  https-alt    syn-ack ttl 127

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set (0.0019s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE SERVICE   REASON
9100/tcp open  jetdirect syn-ack ttl 63

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

# Nmap done at Wed Sep  9 18:53:34 2026 -- 25 IP addresses (25 hosts up) scanned in 658.31 seconds
# Nmap 7.95 scan initiated Wed Sep  9 18:55:17 2026 as: /usr/lib/nmap/nmap --privileged -sU -Pn -n --top-ports 100 --reason --max-retries 2 -iL targets_yd14.txt -oN yd14_scans.nmap --append-output
Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 100 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 100 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 100 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 100 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 100 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 100 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 100 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 100 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 100 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 100 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 100 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 100 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 100 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set.
All 100 scanned ports on 10.114.40.30 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 100 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 100 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 100 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 100 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 100 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 100 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 100 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 100 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 100 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 100 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 100 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

# Nmap done at Wed Sep  9 18:55:53 2026 -- 25 IP addresses (25 hosts up) scanned in 36.19 seconds
# Nmap 7.95 scan initiated Wed Sep  9 19:06:54 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd14.txt -oN yd14_scans.nmap --append-output
Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.30 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

# Nmap done at Wed Sep  9 19:17:58 2026 -- 25 IP addresses (25 hosts up) scanned in 664.44 seconds
# Nmap 7.95 scan initiated Wed Sep  9 19:19:13 2026 as: /usr/lib/nmap/nmap --privileged -sU -Pn -n --top-ports 100 --reason --max-retries 2 -iL targets_yd14.txt -oN yd14_scans.nmap --append-output
Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 100 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 100 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 100 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 100 scanned ports on 10.114.40.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.14
Host is up, received user-set.
All 100 scanned ports on 10.114.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.15
Host is up, received user-set.
All 100 scanned ports on 10.114.40.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.16
Host is up, received user-set.
All 100 scanned ports on 10.114.40.16 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.21
Host is up, received user-set.
All 100 scanned ports on 10.114.40.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.22
Host is up, received user-set.
All 100 scanned ports on 10.114.40.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.23
Host is up, received user-set.
All 100 scanned ports on 10.114.40.23 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.24
Host is up, received user-set.
All 100 scanned ports on 10.114.40.24 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.25
Host is up, received user-set.
All 100 scanned ports on 10.114.40.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.26
Host is up, received user-set.
All 100 scanned ports on 10.114.40.26 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.114.40.30
Host is up, received user-set.
All 100 scanned ports on 10.114.40.30 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 100 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 100 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 100 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 100 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 100 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 100 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 100 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 100 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 100 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 100 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 100 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

# Nmap done at Wed Sep  9 19:19:55 2026 -- 25 IP addresses (25 hosts up) scanned in 41.69 seconds
# Nmap 7.95 scan initiated Wed Sep  9 19:30:11 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd14.txt -oN yd14_scans.nmap --append-output
Nmap scan report for 10.114.40.5
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.114.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.114.40.13 are in ignored states.

… (the rest is in the original file)
```

## yd27\_scans.nmap

[Open the file](inputs/yd27_scans.nmap) · NMAP file, 31 KB

```
# Nmap 7.95 scan initiated Thu Sep 10 18:37:03 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd27.txt -oN yd27_scans.nmap --append-output
Nmap scan report for 10.127.40.5
Host is up, received user-set (0.0009s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE SERVICE   REASON
8443/tcp open  https-alt syn-ack ttl 127

Nmap scan report for 10.127.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.30
Host is up, received user-set (0.0019s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE SERVICE   REASON
9100/tcp open  jetdirect syn-ack ttl 63

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

# Nmap done at Thu Sep 10 18:47:08 2026 -- 23 IP addresses (23 hosts up) scanned in 605.37 seconds
# Nmap 7.95 scan initiated Thu Sep 10 18:48:18 2026 as: /usr/lib/nmap/nmap --privileged -sU -Pn -n --top-ports 100 --reason --max-retries 2 -iL targets_yd27.txt -oN yd27_scans.nmap --append-output
Nmap scan report for 10.127.40.5
Host is up, received user-set.
All 100 scanned ports on 10.127.40.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.11
Host is up, received user-set.
All 100 scanned ports on 10.127.40.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.12
Host is up, received user-set.
All 100 scanned ports on 10.127.40.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.13
Host is up, received user-set.
All 100 scanned ports on 10.127.40.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 100 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set.
All 100 scanned ports on 10.127.40.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.21
Host is up, received user-set.
All 100 scanned ports on 10.127.40.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.22
Host is up, received user-set.
All 100 scanned ports on 10.127.40.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.23
Host is up, received user-set.
All 100 scanned ports on 10.127.40.23 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.24
Host is up, received user-set.
All 100 scanned ports on 10.127.40.24 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.25
Host is up, received user-set.
All 100 scanned ports on 10.127.40.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.30
Host is up, received user-set.
All 100 scanned ports on 10.127.40.30 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 100 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 100 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 100 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 100 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 100 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 100 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 100 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 100 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 100 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 100 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 100 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

# Nmap done at Thu Sep 10 18:48:52 2026 -- 23 IP addresses (23 hosts up) scanned in 33.96 seconds
# Nmap 7.95 scan initiated Thu Sep 10 19:00:10 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd27.txt -oN yd27_scans.nmap --append-output
Nmap scan report for 10.127.40.5
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.30
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.30 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 65535 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 65535 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

# Nmap done at Thu Sep 10 19:10:29 2026 -- 23 IP addresses (23 hosts up) scanned in 619.47 seconds
# Nmap 7.95 scan initiated Thu Sep 10 19:13:14 2026 as: /usr/lib/nmap/nmap --privileged -sU -Pn -n --top-ports 100 --reason --max-retries 2 -iL targets_yd27.txt -oN yd27_scans.nmap --append-output
Nmap scan report for 10.127.40.5
Host is up, received user-set.
All 100 scanned ports on 10.127.40.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.11
Host is up, received user-set.
All 100 scanned ports on 10.127.40.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.12
Host is up, received user-set.
All 100 scanned ports on 10.127.40.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.13
Host is up, received user-set.
All 100 scanned ports on 10.127.40.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 100 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set.
All 100 scanned ports on 10.127.40.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.21
Host is up, received user-set.
All 100 scanned ports on 10.127.40.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.22
Host is up, received user-set.
All 100 scanned ports on 10.127.40.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.23
Host is up, received user-set.
All 100 scanned ports on 10.127.40.23 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.24
Host is up, received user-set.
All 100 scanned ports on 10.127.40.24 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.25
Host is up, received user-set.
All 100 scanned ports on 10.127.40.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.127.40.30
Host is up, received user-set.
All 100 scanned ports on 10.127.40.30 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.10
Host is up, received user-set.
All 100 scanned ports on 10.20.31.10 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.11
Host is up, received user-set.
All 100 scanned ports on 10.20.31.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.14
Host is up, received user-set.
All 100 scanned ports on 10.20.31.14 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.15
Host is up, received user-set.
All 100 scanned ports on 10.20.31.15 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.18
Host is up, received user-set.
All 100 scanned ports on 10.20.31.18 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.31.20
Host is up, received user-set.
All 100 scanned ports on 10.20.31.20 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.5
Host is up, received user-set.
All 100 scanned ports on 10.20.32.5 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.8
Host is up, received user-set.
All 100 scanned ports on 10.20.32.8 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.9
Host is up, received user-set.
All 100 scanned ports on 10.20.32.9 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.12
Host is up, received user-set.
All 100 scanned ports on 10.20.32.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.32.13
Host is up, received user-set.
All 100 scanned ports on 10.20.32.13 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

# Nmap done at Thu Sep 10 19:13:46 2026 -- 23 IP addresses (23 hosts up) scanned in 32.11 seconds
# Nmap 7.95 scan initiated Thu Sep 10 19:24:47 2026 as: /usr/lib/nmap/nmap --privileged -sS -Pn -n -p- --reason --min-rate 5000 --max-retries 1 -iL targets_yd27.txt -oN yd27_scans.nmap --append-output
Nmap scan report for 10.127.40.5
Host is up, received user-set (0.0014s latency).
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE SERVICE   REASON
8443/tcp open  https-alt syn-ack ttl 127

Nmap scan report for 10.127.40.11
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.12
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.13
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.13 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.14
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.14 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.15
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.15 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.21
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.22
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.23
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.23 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.24
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.24 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.25
Host is up, received user-set.
All 65535 scanned ports on 10.127.40.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.127.40.30
Host is up, received user-set (0.0006s latency).
Not shown: 65534 filtered tcp ports (no-response)

… (the rest is in the original file)
```
