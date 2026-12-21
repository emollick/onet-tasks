# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_Season\_Start\_Plan.docx

[Open the file](inputs/2026_Season_Start_Plan.docx) · Word document, 38 KB

Tuan Willis, Watermaster. Issued April 6, 2026. Replaces the March 23 draft.

Water is turned in at the headworks at 06:00 on Wednesday, April 15. Barber Check should see water by about 08:30 and the tail flume by Friday evening. This plan covers the days before and the first days after.

##### Calendar

| **Date**   | **Field and controls**                                                                                              | **Office and people**                                                             |
|------------|---------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| Wed Apr 8  | Debris crew, miles 0 to 5. Bryan at Pump Plant 3 until noon                                                         | Normal hours, 07:30 to 16:30                                                      |
| Thu Apr 9  | Debris crew, miles 5 to 9                                                                                           | Payroll run, 08:00 to 17:00. Evening free                                         |
| Fri Apr 10 | Gate stroke test, all checks and laterals, 07:00 to 17:00. Two crews, Tuan on HMI-1, control screens needed all day | Payroll bank file by 14:00. Last day for water-order cards, counter busy to 16:30 |
| Sat Apr 11 | No field work. Canal dry, all gates on manual. Control screens not needed                                           | Office closed. Bryan and Arjun both on from 07:00 to 18:00                        |
| Sun Apr 12 | Bryan and Delia drive the main canal, 08:00 to 15:00                                                                | Office closed. Arjun off from noon, back Tuesday 08:00                            |
| Mon Apr 13 | Pump plants wet test, 08:00 to 17:00. Screens needed, pump trend pulled each evening                                | Tablets handed to riders at 07:00 in the riders room                              |
| Tue Apr 14 | Pump plants wet test, 07:00 to 12:00. Callout turned on at noon, then left on                                       | Board tour of headworks, 15:00                                                    |
| Wed Apr 15 | Water in, 06:00. Tuan and Bryan at headworks, Delia follows the head of water                                       | Phones open at 06:30                                                              |
| Thu Apr 16 | First timed rotation, 20:00, laterals off CK-03 and CK-05                                                           | Normal hours                                                                      |
| Sat Apr 18 | CK-08 and LH-12 join the rotation. Pump plants to automatic                                                         | Callout list only                                                                 |

##### Nights and weekends

There is nobody in dispatch between 18:00 and 06:00 or on weekends. Alarm callout is what tells us about high water after hours. On-call order for the first two weeks is Tuan, Bryan, Delia. At season flow, high water at Surprise Check reaches the backyards on Holcomb in about 40 minutes.

##### Ditch riders

Riders carry the tablets from April 15 to October 15. They connect over the cellular plan with the VPN, open the SCADA01 browser screens and set their own gates. Each rider signs in to SCADA01 with his or her own account. They have all been using the one VPN login since 2024.

| **Ride** | **Rider**      | **Reach**                             |
|----------|----------------|---------------------------------------|
| 1 (lead) | Delia Gonzales | Headworks to mile 3                   |
| 2        | Employee 0417  | Miles 3 to 6, Lateral 4               |
| 3        | Employee 0388  | Miles 6 to 8, Lateral 7, Pump Plant 2 |
| 4        | Employee 0452  | Miles 8 to 10, Lateral 9              |
| 5        | Employee 0460  | Mile 10 to tail, Pump Plant 3         |
| Relief   | Employee 0431  | Any                                   |

##### Office

Leticia will take 40 to 60 calls a day from water users in the first two weeks. She answers from the live screens on her own computer and cannot do the job on yesterday's numbers. Emily, Delia and the front counter look at the same screens a few times a week.

I run the first few days from my desk, with the canal map on one screen and the SCADA01 browser on the other, and change setpoints from there. HMI-1 is on the bench behind me.

Victoria's monthly delivery workbook reads the historian. Next needed May 1. The public flow map on the website stays up all season.

##### Outside parties

The Water Accounting Exchange expects our first daily report on April 16 for April 15. A missed day has to be explained in writing. Owyhee Telemetry is on call for controls. Bryan is the contact.

## BBID\_device\_register.xlsx

[Open the file](inputs/BBID_device_register.xlsx) · Excel workbook, 14 KB

**Sheet: Devices**

| Barber Bench Irrigation District: device register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Canal sites are on the RTU schedule, not here. Last walk-through A. Dixon, March 4, 2026 |   |   |   |   |   |   |   |   |   |   |
| Tag | Name | Address | Type | Make / model | Serial | Location | Jack | Use / user | Bought | Notes |
| BB-1001 | FGT-EDGE | 192.168.10.1 | Firewall | FortiGate 60F | J0F923DRRYS | Server closet | — | Internet, VPN, guest Wi-Fi | 2022 | Support contract to Nov 2026 |
| BB-1002 | SW-CORE | 192.168.10.2 | Switch | Cisco WS-C2960X-48FPS-L | CVGFQVN74RR | Server closet | — | Only managed switch in service | 2019 |   |
| BB-1003 | DC01 | 192.168.10.10 | Server (VM) | Windows Server 2022 |   | VMHOST01 | — | Domain bbid.local, DNS, DHCP, time | 2022 | Only domain controller |
| BB-1004 | FS01 | 192.168.10.11 | Server (VM) | Windows Server 2022 |   | VMHOST01 | — | Shared drives, print queues | 2022 | Mapped by name through logon script. SCADA installation media kept in \\\\FS01\\IT\\SCADA |
| BB-1005 | ACCT01 | 192.168.10.12 | Server (VM) | Windows Server 2019 / SQL Server 2019 |   | VMHOST01 | — | Assessments, water orders, payroll | 2020 | PCs reach it by name. Collects the day's delivery volumes from HIST01 at 01:30 |
| BB-1006 | GIS01 | 192.168.10.13 | Server (VM) | Windows Server 2019 |   | VMHOST01 | — | Canal map, public flow map | 2020 | Gauge script (summer intern, 2023) reads HG-01, CK-09 and MS-13 every 15 min for the flow map. Read only. |
| BB-0874 | WSUS01 | 192.168.10.16 | Server (VM) | Windows Server 2012 R2 |   | VMHOST01 | — | Updates | 2014 | RETIRED Oct 2024. Deleted from host |
| BB-1007 | NAS01 | 192.168.10.14 | Storage | Synology RS1221+ | Q546NT8PN4R | Server closet | — | Backups | 2021 | Nightly: office servers. First Sunday of month, 02:00: collects full backups of SCADA01 and HIST01 over their admin shares |
| BB-1008 | VMHOST01 | 192.168.10.15 | Server | Dell PowerEdge R650xs, Hyper-V, Windows Server 2022 Datacenter | R024RLZ | Server closet | — | Runs DC01, FS01, ACCT01, GIS01, HIST01 | 2022 | One network cable in use. 96 GB free memory, 2.1 TB free disk. Domain joined |
| BB-1009 | SCADA01 | 192.168.10.20 | Server | Dell PowerEdge T350, Windows Server 2019 | QQ12V18 | Server closet | — | Canal control server | 2023 | Set up by Owyhee Telemetry. Address, gateway and DNS typed in by hand |
| BB-1010 | HIST01 | 192.168.10.21 | Server (VM) | Windows Server 2019 / SQL Server 2019 |   | VMHOST01 | — | Canal historian | 2023 | Set up by Owyhee Telemetry. Address, gateway and DNS typed in by hand |
| BB-1011 | HMI-1 | 192.168.10.22 | Workstation | Dell OptiPlex 7010 | GHYB4QB | Dispatch | D-1 | Canal control operator station | 2023 | Address and DNS typed in by hand. Prints shift log to PRN3 at 06:00, 14:00 and 22:00 by address |
| BB-1012 | HMI-2 | 192.168.10.23 | Workstation | Dell OptiPlex 7010 | WCM14R5 | Shop | S-1 | Canal control operator station | 2023 | Address and DNS typed in by hand |
| BB-1013 | ENG01 | 192.168.10.24 | Laptop | Dell Precision 3581 | 8ZN0H2M | Shop (dock) | S-1 | B. Green: controller and radio software, e-mail, web, documents | 2024 | Address and DNS on the dock typed in by hand. Controller software license is tied to this machine |
| BB-1014 | PRN1 | 192.168.10.50 | Printer | Brother MFC-L8905CDW | V8RW3QNSK7T | Front office | F-5 | Printing and scanning | 2021 | Scans to \\\\192.168.10.11\\scans |
| BB-1015 | PRN2 | 192.168.10.51 | Printer | HP LaserJet M480f | ZQCQHD0DPLD | Boardroom | B-2 | Printing and scanning | 2021 | Visitors print from guest Wi-Fi. Scans to \\\\192.168.10.11\\scans |
| BB-1016 | PRN3 | 192.168.10.52 | Printer | Brother MFC-L8905CDW | 937TCXZZGTD | Dispatch | D-1 | Printing and scanning | 2021 |   |
| BB-1017 | PRN4 | 192.168.10.53 | Printer | Brother MFC-L8905CDW | S8X65Y47Q20 | Shop | S-1 | Printing and scanning | 2021 |   |
| BB-1018 | TCLK1 | 192.168.10.55 | Time clock | uAttend BN6500 | 8GQQF5HXW3T | Back hall | H-1 | Punches | 2021 | Posts to ACCT01 at 192.168.10.12, set on front panel |
| BB-1019 | AP1 | 192.168.10.56 | Wi-Fi | UniFi U6-Pro | R789DGH1NRR | Front office ceiling | C-1 | Staff and guest Wi-Fi | 2023 | Static |
| BB-1020 | AP2 | 192.168.10.57 | Wi-Fi | UniFi U6-Pro | DHNR38HZTVW | Back hall ceiling | C-2 | Staff and guest Wi-Fi | 2023 | Static. Reaches the shop |
| BB-1021 | PBX01 | 192.168.10.60 | Phone system | Grandstream UCM6302 | WBGP82V06ZF | Server closet | — | All desk phones, outside lines | 2021 | Static. SIP 5060/udp, media 10000-10200/udp. Outside lines register out to carrier over internet |
| BB-1022 | RADIO-M | 192.168.10.254 | Radio | GE MDS Orbit, master | GZ3TJW9DNL6 | Server closet / roof mast | — | Link to all canal sites | 2021 |   |
| BB-1023 | OIT-PP2 | 192.168.10.131 | Operator panel | Red Lion CR3000-10 | TSY0PMKBV5H | Pump Plant 2 | — | Pump start/stop and status at PP-15 | 2025 | Replaced Aug 2025, B. Green |
| BB-1024 | PC-EDANIELS | 192.168.10.117 | PC | Dell OptiPlex 7020 | 7WSSGF4 | GM office | G-1 | Emily Daniels | 2023 |   |
| BB-1025 | PC-VGRAY | 192.168.10.127 | PC | Dell OptiPlex 7020 | T5DC37S | Finance | F-7 | Victoria Gray | 2021 |   |
| BB-1026 | PC-ADIXON | 192.168.10.114 | PC | Dell OptiPlex 5090 | 5BBLDQV | IT room | T-1 | Arjun Dixon | 2024 |   |
| BB-1027 | PC-LSTEWART | 192.168.10.122 | PC | Dell OptiPlex 7020 | KDK02WV | Front office | F-1 | Leticia Stewart | 2024 |   |
| BB-1028 | PC-TWILLIS | 192.168.10.101 | PC | Dell OptiPlex 7020 | Q1T7YX8 | Dispatch | D-1 | Tuan Willis | 2021 |   |
| BB-1029 | PC-KJOHNSTON | 192.168.10.106 | PC | Dell OptiPlex 7020 | T5C358N | Front office | F-3 | Kimberly Johnston | 2024 |   |
| BB-1030 | PC-DGONZALES | 192.168.10.109 | PC | Dell OptiPlex 5090 | TY6LYZ2 | Riders room | R-1 | Delia Gonzales | 2023 |   |
| BB-1031 | PC-FRONT1 | 192.168.10.123 | PC | Dell OptiPlex 7020 | PHPJ370 | Front counter | F-9 | Front counter | 2021 |   |
| BB-1032 | PC-FRONT2 | 192.168.10.120 | PC | Dell OptiPlex 5090 | PBZ6KH2 | Front counter | F-10 | Front counter | 2023 |   |
| BB-1033 | PC-SHOP1 | 192.168.10.130 | PC | Dell OptiPlex 7020 | Z9PDNBZ | Shop | S-1 | Shop crew | 2021 |   |
| BB-1034 | PC-SHOP2 | 192.168.10.126 | PC | Dell OptiPlex 7020 | SX76R1J | Shop | S-1 | Shop crew | 2024 |   |
| BB-1035 | PC-ASSESS1 | 192.168.10.102 | PC | Dell OptiPlex 7020 | 33WTHHR | Records | F-11 | Assessment records | 2021 |   |
| BB-1036 | PC-ASSESS2 | 192.168.10.113 | PC | Dell OptiPlex 7020 | 88F636G | Records | F-12 | Assessment records | 2021 |   |
| BB-1037 | PC-ENGR1 | 192.168.10.125 | PC | Dell OptiPlex 5090 | 2NMGWRV | Engineering | E-1 | Engineering / GIS | 2021 |   |
| BB-1038 | PC-ENGR2 | 192.168.10.115 | PC | Dell OptiPlex 7020 | RDD06BB | Engineering | E-2 | Engineering | 2023 |   |
| BB-1039 | PC-BOARD | 192.168.10.105 | PC | Dell OptiPlex 7020 | 0D3GR1T | Boardroom | B-1 | Boardroom display | 2024 |   |
| BB-1040 | PC-FIELD1 | 192.168.10.111 | PC | Dell OptiPlex 5090 | 445BZGV | Riders room | R-2 | Riders, shared | 2024 |   |
| BB-1041 | PHONE-401 | 192.168.10.140 | Phone | Yealink T46U | 1X4ZG72TGMW | GM office | G-1 | Ext 401 | 2021 |   |
| BB-1042 | PHONE-402 | 192.168.10.141 | Phone | Yealink T46U | SRPDW9S0BQT | Finance | F-7 | Ext 402 | 2021 |   |
| BB-1043 | PHONE-403 | 192.168.10.142 | Phone | Yealink T46U | FYBXR34M3PS | IT room | T-1 | Ext 403 | 2021 |   |
| BB-1044 | PHONE-404 | 192.168.10.143 | Phone | Yealink T46U | CG1DLLP96L4 | Front office | F-1 | Ext 404 | 2021 |   |
| BB-1045 | PHONE-405 | 192.168.10.144 | Phone | Yealink T46U | 1ZJK67L8PH7 | Dispatch | D-1 | Ext 405 | 2021 |   |
| BB-1046 | PHONE-406 | 192.168.10.145 | Phone | Yealink T46U | 7LHBYKW7GRT | Front office | F-3 | Ext 406 | 2021 |   |
| BB-1047 | PHONE-407 | 192.168.10.146 | Phone | Yealink T46U | 5NNYKVWDC2H | Riders room | R-1 | Ext 407 | 2021 |   |
| BB-1048 | PHONE-408 | 192.168.10.147 | Phone | Yealink T46U | LZ43GTLG6VT | Front counter | F-9 | Ext 408 | 2021 |   |
| BB-1049 | PHONE-409 | 192.168.10.148 | Phone | Yealink T46U | T9RPFJMP46K | Front counter | F-10 | Ext 409 | 2021 |   |
| BB-1050 | PHONE-410 | 192.168.10.149 | Phone | Yealink T46U | 303843S6H43 | Shop | S-1 | Ext 410 | 2021 |   |
| BB-1051 | PHONE-411 | 192.168.10.150 | Phone | Yealink T46U | SQ2H6KHZ0PL | Records | F-11 | Ext 411 | 2021 |   |
| BB-1052 | PHONE-412 | 192.168.10.151 | Phone | Yealink T46U | Z5VSQ8W8F5P | Records | F-12 | Ext 412 | 2021 |   |
| BB-1053 | PHONE-413 | 192.168.10.152 | Phone | Yealink T46U | QCMMV9H9VGW | Engineering | E-1 | Ext 413 | 2021 |   |
| BB-1054 | PHONE-414 | 192.168.10.153 | Phone | Yealink T46U | DY0LL6W3271 | Engineering | E-2 | Ext 414 | 2021 |   |
| BB-1055 | PHONE-415 | 192.168.10.154 | Phone | Yealink T46U | 6VY644ST67P | Riders room | R-2 | Ext 415 | 2021 |   |
| BB-1056 | RIDER-TAB-1 | Wi-Fi / cellular | Tablet | Samsung Tab Active5 | R58812040 | Riders room | — | Ditch riders | 2025 | Cellular plan Apr-Oct |

… (5 more rows in the original file)

**Sheet: Jacks**

| Wall jacks and patching |   |   |   |   |
|---|---|---|---|---|
| Server closet equipment is cabled straight to the switch and is not listed |   |   |   |   |
| Jack | Room | Patch panel | SW-CORE port | Notes |
| F-1 | Front office | PP-01 | Gi1/0/13 |   |
| F-2 | Front office | PP-02 | not patched |   |
| F-3 | Front office | PP-03 | Gi1/0/16 |   |
| F-4 | Front office | PP-04 | not patched |   |
| F-5 | Front office | PP-05 | Gi1/0/17 |   |
| F-6 | Front office | PP-06 | not patched | Failed test 2021 |
| F-7 | Front office | PP-07 | Gi1/0/11 |   |
| F-8 | Front office | PP-08 | not patched |   |
| F-9 | Front office | PP-09 | Gi1/0/20 |   |
| F-10 | Front office | PP-10 | Gi1/0/21 |   |
| F-11 | Front office | PP-11 | Gi1/0/25 |   |
| F-12 | Front office | PP-12 | Gi1/0/26 |   |
| G-1 | GM office | PP-13 | Gi1/0/10 |   |
| G-2 | GM office | PP-14 | not patched |   |
| T-1 | IT room | PP-15 | Gi1/0/12 |   |
| T-2 | IT room | PP-16 | not patched |   |
| D-1 | Dispatch | PP-17 | Gi1/0/14 |   |
| D-2 | Dispatch | PP-18 | not patched | Tested good Nov 2023 |
| D-3 | Dispatch | PP-19 | not patched | Tested good Nov 2023 |
| B-1 | Boardroom | PP-20 | Gi1/0/29 |   |
| B-2 | Boardroom | PP-21 | Gi1/0/19 |   |
| R-1 | Riders room | PP-22 | Gi1/0/18 |   |
| R-2 | Riders room | PP-23 | Gi1/0/30 |   |
| R-3 | Riders room | PP-24 | not patched |   |
| E-1 | Engineering | PP-25 | Gi1/0/27 |   |
| E-2 | Engineering | PP-26 | Gi1/0/28 |   |
| E-3 | Engineering | PP-27 | not patched |   |
| H-1 | Back hall | PP-28 | Gi1/0/24 |   |
| C-1 | Ceiling | PP-29 | Gi1/0/8 |   |
| C-2 | Ceiling | PP-30 | Gi1/0/9 |   |
| S-1 | Shop building | PP-31 | Gi1/0/22 | Only cable to the shop building. Cat6 direct burial, 2009, 240 ft. Enters at shop desk |

**Sheet: Spares and licenses**

| Spares and licenses |   |   |   |
|---|---|---|---|
| March 4, 2026 |   |   |   |
| Item | Qty | Where | Detail |
| Cisco WS-C2960CX-8TC-L switch | 1 | Server closet shelf | New in box, never configured. IOS 15.2. Bought for boardroom project 2024, not used |
| Dell Latitude 5450 laptop | 1 | IT room | Standard office build, domain joined, name SPARE-LT1. Not assigned |
| Cat6 patch cords, 7 ft and 15 ft | 14 | Server closet | Blue |
| UniFi U6-Pro | 1 | IT room | Spare access point |
| Desk switch, 8-port, unmanaged | 2 | IT room | TP-Link TL-SG108 |
| FortiToken Mobile, 10-user pack | 1 | FGT-EDGE | Bought Jan 2026, PO 26-0117. None assigned |
| Windows Server 2022 Datacenter | 1 | VMHOST01 | 16 cores, covers all virtual machines on the host |
| UPS battery set, APC SMT1500 | 1 | Server closet shelf | For replacement in 2027 |
| Yealink T46U phone | 2 | IT room | Spare |

## DC01\_dhcp\_export\_20260406.txt

[Open the file](inputs/DC01_dhcp_export_20260406.txt) · text, 7 KB

```
PS C:\Users\adixon.BBID> Get-DhcpServerv4Scope | Format-List

ScopeId       : 192.168.10.0
Name          : BBID LAN
Description   :
SubnetMask    : 255.255.255.0
StartRange    : 192.168.10.50
EndRange      : 192.168.10.199
LeaseDuration : 8.00:00:00
State         : Active
Type          : Dhcp

PS C:\Users\adixon.BBID> Get-DhcpServerv4OptionValue -ScopeId 192.168.10.0

OptionId   Name                 Type         Value
--------   ----                 ----         -----
66         Boot Server Host ... String       {http://192.168.10.60:8089/zccgi}
3          Router               IPv4Address  {192.168.10.1}
15         DNS Domain Name      String       {bbid.local}
6          DNS Servers          IPv4Address  {192.168.10.10}

PS C:\Users\adixon.BBID> Get-DhcpServerv4ExclusionRange -ScopeId 192.168.10.0

ScopeId        StartRange       EndRange
-------        ----------       --------
192.168.10.0   192.168.10.56    192.168.10.60

PS C:\Users\adixon.BBID> Get-DhcpServerv4Reservation -ScopeId 192.168.10.0

IPAddress        ScopeId         ClientId             Name            Type  Description
---------        -------         --------             ----            ----  -----------
192.168.10.50    192.168.10.0    30-05-5c-38-99-2e    PRN1            Dhcp
192.168.10.51    192.168.10.0    3c-52-82-9d-1f-9a    PRN2            Dhcp
192.168.10.52    192.168.10.0    30-05-5c-e1-5b-7d    PRN3            Dhcp
192.168.10.53    192.168.10.0    30-05-5c-e9-30-38    PRN4            Dhcp
192.168.10.55    192.168.10.0    00-40-8c-9a-d1-7c    TCLK1           Dhcp
192.168.10.131   192.168.10.0    00-05-e4-f0-8c-f7    OIT-PP2         Dhcp

PS C:\Users\adixon.BBID> Get-DhcpServerv4Lease -ScopeId 192.168.10.0

IPAddress        ScopeId         ClientId             HostName                   AddressState        LeaseExpiryTime
---------        -------         --------             --------                   ------------        ---------------
192.168.10.50    192.168.10.0    30-05-5c-38-99-2e    PRN1                       ActiveReservation   4/12/2026 2:10:37 AM
192.168.10.51    192.168.10.0    3c-52-82-9d-1f-9a    PRN2                       ActiveReservation   4/12/2026 7:08:30 AM
192.168.10.52    192.168.10.0    30-05-5c-e1-5b-7d    PRN3                       ActiveReservation   4/12/2026 9:10:14 PM
192.168.10.53    192.168.10.0    30-05-5c-e9-30-38    PRN4                       ActiveReservation   4/11/2026 2:27:39 AM
192.168.10.55    192.168.10.0    00-40-8c-9a-d1-7c    TCLK1                      ActiveReservation   4/11/2026 3:30:47 AM
192.168.10.101   192.168.10.0    b8-cb-29-12-b1-fe    PC-TWILLIS.bbid.local      Active              4/11/2026 11:16:10 AM
192.168.10.102   192.168.10.0    b8-cb-29-82-63-96    PC-ASSESS1.bbid.local      Active              4/11/2026 4:33:14 PM
192.168.10.105   192.168.10.0    b8-cb-29-5a-07-f4    PC-BOARD.bbid.local        Active              4/12/2026 9:35:04 AM
192.168.10.106   192.168.10.0    b8-cb-29-3e-ce-56    PC-KJOHNSTON.bbid.local    Active              4/12/2026 6:49:36 PM
192.168.10.109   192.168.10.0    b8-cb-29-43-37-e9    PC-DGONZALES.bbid.local    Active              4/12/2026 4:06:50 AM
192.168.10.111   192.168.10.0    b8-cb-29-8d-18-a4    PC-FIELD1.bbid.local       Active              4/11/2026 7:03:20 AM
192.168.10.113   192.168.10.0    b8-cb-29-42-42-df    PC-ASSESS2.bbid.local      Active              4/11/2026 11:18:11 PM
192.168.10.114   192.168.10.0    b8-cb-29-ad-72-46    PC-ADIXON.bbid.local       Active              4/13/2026 5:00:36 PM
192.168.10.115   192.168.10.0    b8-cb-29-5b-63-4f    PC-ENGR2.bbid.local        Active              4/11/2026 6:07:10 PM
192.168.10.117   192.168.10.0    b8-cb-29-e5-ef-91    PC-EDANIELS.bbid.local     Active              4/12/2026 3:44:19 PM
192.168.10.118   192.168.10.0    a4-c3-f0-32-35-69    ENG01.bbid.local           Active              4/11/2026 8:03:01 PM
192.168.10.120   192.168.10.0    b8-cb-29-81-86-d9    PC-FRONT2.bbid.local       Active              4/11/2026 3:38:05 PM
192.168.10.122   192.168.10.0    b8-cb-29-13-4f-b2    PC-LSTEWART.bbid.local     Active              4/11/2026 6:20:56 PM
192.168.10.123   192.168.10.0    b8-cb-29-72-bd-95    PC-FRONT1.bbid.local       Active              4/11/2026 9:09:49 AM
192.168.10.125   192.168.10.0    b8-cb-29-0c-b7-a8    PC-ENGR1.bbid.local        Active              4/11/2026 1:11:13 AM
192.168.10.126   192.168.10.0    b8-cb-29-08-41-e7    PC-SHOP2.bbid.local        Active              4/12/2026 10:16:48 AM
192.168.10.127   192.168.10.0    b8-cb-29-39-be-78    PC-VGRAY.bbid.local        Active              4/13/2026 1:27:07 PM
192.168.10.130   192.168.10.0    b8-cb-29-bf-6b-c7    PC-SHOP1.bbid.local        Active              4/11/2026 6:31:27 PM
192.168.10.131   192.168.10.0    00-05-e4-f0-8c-f7    OIT-PP2                    ActiveReservation   4/14/2026 3:12:40 AM
192.168.10.140   192.168.10.0    80-5e-c0-63-b5-28    PHONE-401                  Active              4/13/2026 11:16:20 PM
192.168.10.141   192.168.10.0    80-5e-c0-e3-e1-01    PHONE-402                  Active              4/11/2026 5:33:15 AM
192.168.10.142   192.168.10.0    80-5e-c0-36-ce-25    PHONE-403                  Active              4/11/2026 4:17:20 AM
192.168.10.143   192.168.10.0    80-5e-c0-21-9d-e2    PHONE-404                  Active              4/12/2026 5:39:39 AM
192.168.10.144   192.168.10.0    80-5e-c0-aa-74-2b    PHONE-405                  Active              4/11/2026 8:42:28 AM
192.168.10.145   192.168.10.0    80-5e-c0-a2-e7-b0    PHONE-406                  Active              4/13/2026 5:04:49 PM
192.168.10.146   192.168.10.0    80-5e-c0-7d-34-81    PHONE-407                  Active              4/11/2026 1:18:31 PM
192.168.10.147   192.168.10.0    80-5e-c0-f1-74-f5    PHONE-408                  Active              4/12/2026 6:32:15 AM
192.168.10.148   192.168.10.0    80-5e-c0-8d-7c-bb    PHONE-409                  Active              4/12/2026 7:49:13 AM
192.168.10.149   192.168.10.0    80-5e-c0-8d-b6-23    PHONE-410                  Active              4/13/2026 5:29:47 PM
192.168.10.150   192.168.10.0    80-5e-c0-52-a0-ef    PHONE-411                  Active              4/12/2026 10:05:44 AM
192.168.10.151   192.168.10.0    80-5e-c0-c6-7c-9b    PHONE-412                  Active              4/11/2026 10:05:40 AM
192.168.10.152   192.168.10.0    80-5e-c0-85-11-9b    PHONE-413                  Active              4/12/2026 4:27:56 AM
192.168.10.153   192.168.10.0    80-5e-c0-2c-ff-ad    PHONE-414                  Active              4/11/2026 2:51:20 AM
192.168.10.154   192.168.10.0    80-5e-c0-6e-9d-5c    PHONE-415                  Active              4/11/2026 11:40:06 AM
192.168.10.170   192.168.10.0    5c-f6-dc-85-00-ca    RIDER-TAB-1                Active              4/12/2026 5:11:53 AM
192.168.10.171   192.168.10.0    5c-f6-dc-94-94-a5    RIDER-TAB-2                Active              4/13/2026 5:11:45 PM
192.168.10.172   192.168.10.0    5c-f6-dc-26-17-6b    RIDER-TAB-3                Active              4/11/2026 5:53:11 PM
192.168.10.173   192.168.10.0    5c-f6-dc-df-b3-b4    RIDER-TAB-4                Active              4/12/2026 11:06:04 PM
192.168.10.174   192.168.10.0    5c-f6-dc-7d-df-6c    RIDER-TAB-5                Active              4/13/2026 5:16:54 AM
192.168.10.175   192.168.10.0    5c-f6-dc-51-3e-92    RIDER-TAB-6                Active              4/12/2026 2:02:47 AM

PS C:\Users\adixon.BBID>
```

## FGT-EDGE\_7-2\_1639\_202604061712.conf

[Open the file](inputs/FGT-EDGE_7-2_1639_202604061712.conf) · CONF file, 10 KB

```
#config-version=FGT60F-7.2.8-FW-build1639-240313:opmode=0:vdom=0:user=adixon
#conf_file_ver=1187460220914353
#buildno=1639
#global_vdom=1
config system global
    set admin-sport 8443
    set admintimeout 15
    set alias "FortiGate-60F"
    set hostname "FGT-EDGE"
    set timezone 06
end
config system virtual-switch
    edit "internal"
        set physical-switch "sw0"
        config port
            edit "internal1"
            next
            edit "internal2"
            next
            edit "internal3"
            next
            edit "internal4"
            next
            edit "internal5"
            next
        end
    next
end
config system interface
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.18 255.255.255.248
        set allowaccess ping
        set type physical
        set role wan
        set snmp-index 1
        set description "Fiber, static /29"
    next
    edit "wan2"
        set vdom "root"
        set status down
        set type physical
        set role wan
        set snmp-index 2
    next
    edit "dmz"
        set vdom "root"
        set ip 10.10.10.1 255.255.255.0
        set status down
        set type physical
        set role dmz
        set snmp-index 3
    next
    edit "ssl.root"
        set vdom "root"
        set type tunnel
        set alias "SSL VPN interface"
        set snmp-index 8
    next
    edit "internal"
        set vdom "root"
        set ip 192.168.10.1 255.255.255.0
        set allowaccess ping https ssh
        set type hard-switch
        set role lan
        set snmp-index 9
        set description "To SW-CORE Gi1/0/1 (cable in internal1)"
    next
    edit "guest50"
        set vdom "root"
        set ip 192.168.50.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 12
        set interface "internal"
        set vlanid 50
    next
end
config system admin
    edit "adixon"
        set accprofile "super_admin"
        set vdom "root"
        set password ENC zsJmW3V/RCyAxC36Ztduv8ZsTexbrSos8KHOFYkD2Wi5Kexl7Bq3Qm5S4lpaEjgL
    next
end
config system dns
    set primary 96.45.45.45
    set secondary 96.45.46.46
end
config system ntp
    set ntpsync enable
    set type fortiguard
    set syncinterval 60
end
config system dhcp server
    edit 2
        set dns-service default
        set default-gateway 192.168.50.1
        set netmask 255.255.255.0
        set interface "guest50"
        config ip-range
            edit 1
                set start-ip 192.168.50.20
                set end-ip 192.168.50.199
            next
        end
        set lease-time 14400
    next
end
config firewall address
    edit "all"
        set uuid d1d5c42f-af11-41e7-b946-2a342bd2ed1c
        set subnet 0.0.0.0 0.0.0.0
    next
    edit "SSLVPN_TUNNEL_ADDR1"
        set uuid 6ce8571b-efca-4c3a-94c6-e95e6b451936
        set type iprange
        set start-ip 10.212.134.200
        set end-ip 10.212.134.210
    next
    edit "LAN_192.168.10.0"
        set uuid 4f4f81b0-2495-4a17-9605-5583a1cbb723
        set subnet 192.168.10.0 255.255.255.0
    next
    edit "DC01"
        set uuid 5467115b-618d-4f43-8173-745f9e0d5425
        set subnet 192.168.10.10 255.255.255.255
    next
    edit "FS01"
        set uuid 33674334-67c3-49fe-85fd-adc422c4d84f
        set subnet 192.168.10.11 255.255.255.255
    next
    edit "PBX01"
        set uuid 0e2eb028-f94c-46b0-8986-fa9fe6647183
        set subnet 192.168.10.60 255.255.255.255
    next
    edit "PRN2-Boardroom"
        set uuid 41f089dc-7166-49f5-b620-9dbca3f3760f
        set subnet 192.168.10.51 255.255.255.255
    next
    edit "ENG01"
        set uuid c3881083-d33b-4820-a770-fa788ba3fb80
        set subnet 192.168.10.24 255.255.255.255
    next
    edit "SCADA01"
        set uuid b1eb72c8-f0fc-495a-9a93-31f620588857
        set subnet 192.168.10.20 255.255.255.255
    next
    edit "RadioMgmt"
        set uuid 21846d9e-0e4a-4175-ac15-426979e48824
        set comment "Radio units, behind RADIO-M"
        set subnet 192.168.20.0 255.255.255.0
    next
    edit "Guest_WiFi"
        set uuid 9983d819-b7e6-4ce5-9d2a-7afebd11e14f
        set subnet 192.168.50.0 255.255.255.0
    next
end
config firewall service custom
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "HTTPS"
        set tcp-portrange 443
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
        set udp-portrange 123
    next
    edit "SIP"
        set tcp-portrange 5060
        set udp-portrange 5060
    next
    edit "LDAP"
        set tcp-portrange 389
    next
    edit "JetDirect-9100"
        set tcp-portrange 9100
    next
    edit "ALL"
        set category "General"
        set protocol IP
    next
end
config user ldap
    edit "BBID-AD"
        set server "192.168.10.10"
        set cnid "sAMAccountName"
        set dn "dc=bbid,dc=local"
        set type regular
        set username "BBID\\svc_fgtldap"
        set password ENC TdE/MTxJl1la0Upqo/93gzy5XyWTBRisbsHMrMzF1L0vXBO+zON1n3OfNqBvf8SX
    next
end
config user fortitoken
    edit "FTKMOBE2ED829AF4"
        set license "EFTM0419882716"
    next
    edit "FTKMOB8D9D59CE6C"
        set license "EFTM0419882716"
    next
    edit "FTKMOBA6B0B9658D"
        set license "EFTM0419882716"
    next
    edit "FTKMOB7DBC036095"
        set license "EFTM0419882716"
    next
    edit "FTKMOBE68DE96039"
        set license "EFTM0419882716"
    next
    edit "FTKMOB211D9B963C"
        set license "EFTM0419882716"
    next
    edit "FTKMOBC58EA44ECD"
        set license "EFTM0419882716"
    next
    edit "FTKMOB5B868EC5FF"
        set license "EFTM0419882716"
    next
    edit "FTKMOB527E03AF2A"
        set license "EFTM0419882716"
    next
    edit "FTKMOB080AD8541C"
        set license "EFTM0419882716"
    next
end
config user local
    edit "ditchrider"
        set type password
        set passwd-time 2024-04-11 10:12:08
        set passwd ENC GK91lVHgHdV1YDv4V4uNuiRlWLUpOkBGTCwQwlW1dlKuG6/fYJ1bOEv+BnbAMXjj
    next
    edit "owyhee"
        set type password
        set passwd-time 2023-05-30 10:56:08
        set passwd ENC KVJV47+BoBfLCplRQwWSl5Q//NolFLVToqunEcCKdE0Jk8zWdFnQG2x7hVMw3gIO
    next
end
config user group
    edit "VPN-Office"
        set member "BBID-AD"
        config match
            edit 1
                set server-name "BBID-AD"
                set group-name "CN=VPN Users,OU=Groups,DC=bbid,DC=local"
            next
        end
    next
    edit "VPN-Riders"
        set member "ditchrider"
    next
    edit "VPN-Owyhee"
        set member "owyhee"
    next
end
config vpn ssl web portal
    edit "full-access"
        set tunnel-mode enable
        set ip-pools "SSLVPN_TUNNEL_ADDR1"
        set split-tunneling enable
        set split-tunneling-routing-address "LAN_192.168.10.0"
    next
end
config vpn ssl settings
    set servercert "Fortinet_Factory"
    set tunnel-ip-pools "SSLVPN_TUNNEL_ADDR1"
    set dns-suffix "bbid.local"
    set dns-server1 192.168.10.10
    set port 10443
    set source-interface "wan1"
    set source-address "all"
    set default-portal "full-access"
    config authentication-rule
        edit 1
            set groups "VPN-Office" "VPN-Riders" "VPN-Owyhee"
            set portal "full-access"
        next
    end
end
config firewall vip
    edit "VIP-ENG01-RDP"
        set uuid e68bc7c1-21ba-4640-b3b8-a38bd6708c38
        set comment "pump plant 2 panel job"
        set extip 203.0.113.18
        set mappedip "192.168.10.24"
        set extintf "wan1"
        set portforward enable
        set extport 33890
        set mappedport 3389
    next
end
config firewall policy
    edit 1
        set name "LAN-to-WAN"
        set uuid 4cebb0f1-a117-467f-ae03-f029f40fd3f6
        set srcintf "internal"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "default"
        set logtraffic utm
        set nat enable
    next
    edit 2
        set name "Guest-to-WAN"
        set uuid 412d6471-e152-4740-bd3c-54940faf7f43
        set srcintf "guest50"
        set dstintf "wan1"
        set action accept
        set srcaddr "Guest_WiFi"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
    next
    edit 5
        set name "Guest-to-Boardroom-Print"
        set uuid 6e3db117-c3a2-472c-946a-c53b2ee89017
        set srcintf "guest50"
        set dstintf "internal"
        set action accept
        set srcaddr "Guest_WiFi"
        set dstaddr "PRN2-Boardroom"
        set schedule "always"
        set service "JetDirect-9100"
        set logtraffic utm
        set comments "Board packets / visitors. KJ request 2023-01"
    next
    edit 3
        set name "SSLVPN-to-LAN"
        set uuid a4c114ba-eec3-4112-80d3-0089261acf3b
        set srcintf "ssl.root"
        set dstintf "internal"
        set action accept
        set srcaddr "SSLVPN_TUNNEL_ADDR1"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set groups "VPN-Office" "VPN-Riders" "VPN-Owyhee"
    next
    edit 7
        set name "Ext-RDP-ENG01"
        set uuid efdb9246-6554-4190-80c3-2bfa091d1bbc
        set srcintf "wan1"
        set dstintf "internal"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-ENG01-RDP"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set comments "Aug 2025"
    next
end
config router static
    edit 1
        set gateway 203.0.113.17
        set device "wan1"
    next
    edit 2
        set dst 192.168.20.0 255.255.255.0
        set gateway 192.168.10.254
        set device "internal"
        set comment "Radio unit management"
    next
end
```

## OT-2311\_OM\_Section4\_AsBuilt\_revC.pdf

[Open the file](inputs/OT-2311_OM_Section4_AsBuilt_revC.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Owyhee Telemetry LLC  |  Job 2311  |  O&M Manual, Section 4, rev C, November 21, 2025
4-1
Canal Control System: As-Built Description
Barber Bench Irrigation District, Boise, Idaho
Operation and Maintenance Manual, Section 4: Servers, Communications and Services
4.1 General
The system monitors and operates 16 sites on the Barber Main Canal: the headworks, eight checks, three
lateral headings, the tail measuring flume and three pump plants. Operators work from two stations at the
District building and yard. Site addresses and peer assignments are on the RTU schedule (rev 7).
Item
Function
Address
SCADA01
Control server. Polls all sites, serves screens, alarms, callout
192.168.10.20
HIST01
Historian. Levels, flows, gate positions, pump run time
192.168.10.21
HMI-1, HMI-2
Operator stations, dispatch and shop
192.168.10.22, .23
ENG01
District laptop with controller and radio configuration software
192.168.10.24
RADIO-M
Master radio, roof mast
192.168.10.254
OIT-PP2
Operator panel at Pump Plant 2. Added Aug 2025
See District records
Operator stations, the panel at Pump Plant 2 and the controller tag database refer to SCADA01 and to each
controller by numeric address.
4.2 Controllers
Controllers are SCADAPack 334E and 350E. Each site runs its own level or flow control and continues to do so
if SCADA01 or the radio link is lost. SCADA01 sends setpoints and gate commands and reads status over
Modbus/TCP, every 5 seconds for checks and pump plants and every 15 seconds for laterals and the flume.
The Ethernet address, mask, gateway, clock server and peer addresses are constants in the controller
program. A change to any of them is a program edit and a download at the site panel. The controller stops
during a download, gates hold position and pumps trip. After a download the site is proved against the staff
gauge before it is returned to automatic. Allow two to three hours per site plus travel. Program source and
panel passwords are held by Owyhee Telemetry.
Where the RTU schedule shows "Reads level from", the controller reads the neighboring site directly over the
radio network every 10 seconds and uses that level in its gate calculation.
4.3 Radio network
The GE MDS Orbit radios are set as a bridge. All sites and the District building share one Ethernet segment.
Each radio also has a management address in 192.168.20.0/24, reached through RADIO-M (192.168.10.254).
SCADA01 and ENG01 carry their own routes to it.
4.4 Clocks and timed rotation
Each controller asks its clock server for the time once an hour. Four controllers (CK-03, CK-05, CK-08 and
LH-12) open and close on a rotation timetable held in the controller, so that deliveries continue if the radio link
is down. A controller that has had no answer from its clock server for 72 hours posts CLOCK FAULT, leaves
timed rotation and holds its last gate position until the clock is restored and the fault is cleared at the panel.

--- page 2 of 3 ---
Owyhee Telemetry LLC  |  Job 2311  |  O&M Manual, Section 4, rev C, November 21, 2025
4-2
4.5 SCADA01
Windows Server 2019, member of bbid.local. The data server service runs as BBID\svc_scada. Operators sign
in with their own domain accounts; the domain groups SCADA-View, SCADA-Operate and SCADA-Engineer
set what each may do. The signed-in account is written to the event record with every gate and pump
command.
Service
Port on SCADA01
Use
Operator client
TCP 8300
HMI-1, HMI-2, OIT-PP2. Full screens and commands
Browser client
TCP 443
Any browser. View or operate, according to the account signed in
Alarm callout
—
See 4.7
View mirror
—
See 4.8
Remote Desktop
TCP 3389
Server administration
OPC DA server
Windows COM
Historian collection, see 4.6
4.6 HIST01
Windows Server 2019 with SQL Server 2019, member of bbid.local. The historian service runs as
BBID\svc_hist. The collector on HIST01 subscribes to the OPC DA 2.05a server on SCADA01 and stores
changes as they are reported. Users and programs read the historian through SQL Server on TCP 1433 with
Windows accounts.
Scheduled export is included and not in use. HIST01 writes selected tags or daily totals to a table on another
SQL Server, or to a file, at any interval of 5 minutes or longer. The destination is entered on the Export page.
Local disk holds 90 days of historian backup files and a monthly export of the SCADA01 configuration.
4.7 Alarm callout
SCADA01 is registered as extension 480 on the District telephone system at 192.168.10.60, SIP over UDP. On
an unacknowledged priority 1 alarm it telephones the on-call list, speaks the alarm and waits for the person to
press 1. If no one does, it calls the next number after 3 minutes and goes on until someone answers. Priority 1
alarms are high water at CK-05, CK-06 and CK-09, loss of any pump plant, and loss of communication with
HG-01. Callout is the only alarm path away from the operator stations. It is turned off for the winter (November
1 to mid-April) on the Callout page, and extension 480 drops off the telephone system while it is off. The
telephone system address is entered on the same page.
4.8 View mirror
Included in the license and not installed. The mirror is a copy of the browser screens with all command
functions removed. It runs on its own Windows Server machine (4 processors, 8 GB). SCADA01 opens a
connection to the mirror on TCP 8090 and sends current values every 30 seconds. Users browse to the mirror
on TCP 443. Set-up from the installation media takes District staff about half a day, plus a restart of the
publishing service on SCADA01, which does not interrupt polling.
4.9 Daily report to the Water Accounting Exchange
From April 15 to October 15 HIST01 sends the previous day's diversion and wasteway flows to the Lower
Boise Water Accounting Exchange at 06:15. SFTP with key, user bbid-auto, host 198.51.100.40, port 22. The
host is entered by number. The job was last run on October 15, 2025.

--- page 3 of 3 ---
Owyhee Telemetry LLC  |  Job 2311  |  O&M Manual, Section 4, rev C, November 21, 2025
4-3
4.10 Revisions
Rev
Date
Change
By
A
May 12, 2023
First issue
NS
B
April 2, 2024
Browser client, ditch rider access
NS
C
November 21, 2025
Panel at Pump Plant 2. RTU values read back
NS
```

## RE\_Separating\_the\_canal\_control\_network.eml

[Open the file](inputs/RE_Separating_the_canal_control_network.eml) · email, 3 KB

```
From: Nathan Snyder <nsnyder@owyheetelemetryllc.com>
To: Bryan Green <bgreen@barberbenchirrigation.org>
Cc: Emily Daniels <edaniels@barberbenchirrigation.org>, Arjun Dixon <adixon@barberbenchirrigation.org>
Date: Mon, 30 Mar 2026 19:42:16 -0600
Subject: RE: Separating the canal control network

Bryan,

Thank you for sending the resolution. My answers are below.

1. Addresses. Our standard is to give the controls their own new range and
leave the office alone. We would move the sixteen controllers, the servers
and the stations to 10.50.0.0/24. The office has three times the devices,
so this is the smaller job on paper. Our price is $11,800 for sixteen site
visits. The first week I can offer starts April 27, as I am commissioning
a plant in Twin Falls until then. I can answer the telephone in the
evening, but I cannot be on site and I cannot change programs remotely.

2. Programs. Please do not download to the controllers yourselves. The
system is under warranty to October 31, 2026, and a site changed by others
comes out of it.

3. Domain. You asked about taking SCADA01 and HIST01 out of bbid.local.
Both services are installed under domain accounts and the licenses are
tied to them. It means reinstalling both, two days with the screens down,
and one of us on site. I would put it in November. Nothing stops it being
done then, and it is covered by the service agreement.

4. Our access. Please leave it in place. Our desk gets on to SCADA01 at
any hour without troubling anyone at the District, and that is how we met
the two-hour response last July when Pump Plant 2 dropped out. The
agreement says two hours from your call, "given access." We also have the
VPN login "owyhee" and the one you opened for the panel job, which we use
for ENG01.

5. Mirror. The license is already yours. The installer and guide are in
the media folder we left you, under 2311\Mirror. Arjun could do it without
us.

Regards,

Nathan Snyder
Project Engineer
Owyhee Telemetry LLC
Nampa, Idaho


On Thu, Mar 26, 2026 at 11:04 AM Bryan Green
<bgreen@barberbenchirrigation.org> wrote:
> Nathan,
>
> The Board passed the attached on Tuesday. They want the office and the
> canal controls separated before water goes in on April 15. Can you tell us:
>
> - what you would do about addresses, what it costs and when you could come
> - whether we can change anything in the controllers ourselves
> - whether the two servers can come out of the office domain
> - what you need left open for your own support
> - whether the view-only screens need you here to set up
>
> Emily would like to keep this inside the $5,000 if it can be done.
>
> Bryan Green
> Controls Technician
> Barber Bench Irrigation District
```

## RTU\_schedule\_rev7.xlsx

[Open the file](inputs/RTU_schedule_rev7.xlsx) · Excel workbook, 7 KB

**Sheet: RTU schedule**

| Barber Bench Irrigation District: RTU schedule, rev 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Owyhee Telemetry LLC, job 2311. All values read back from controllers Nov 18-20, 2025. Modbus/TCP, port 502, unit ID 1, all sites |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Site | Canal mile | Controller | Serial | Firmware | Program rev | Address | Mask | Gateway | Clock server | Reads level from | Timed rotation | Remarks |
| HG-01 | Headworks, main canal head gates | 0 | SCADAPack 350E | SP226021 | 8.16.2 | 7.2 | 192.168.10.201 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-02 | No | Two gates. Panel key with watermaster |
| CK-02 | Barber Check | 1.4 | SCADAPack 334E | SP137989 | 8.18.4 | 7.3 | 192.168.10.202 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | HG-01, CK-03 | No |   |
| CK-03 | Holcomb Check | 3.1 | SCADAPack 334E | SP904603 | 8.16.2 | 7.3 | 192.168.10.203 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-04 | Yes |   |
| CK-04 | Amity Check | 4.8 | SCADAPack 334E | SP532162 | 8.18.4 | 7.3 | 192.168.10.204 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | CK-05 | No |   |
| CK-05 | Surprise Check | 6.2 | SCADAPack 334E | SP774341 | 8.16.2 | 7.2 | 192.168.10.205 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-06 | Yes | High-water alarm HWA-05 |
| CK-06 | Gowen Siphon Inlet | 7.7 | SCADAPack 334E | SP767363 | 8.18.4 | 7.3 | 192.168.10.206 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | CK-07 | No | High-water alarm HWA-06 |
| CK-07 | Gowen Siphon Outlet | 8 | SCADAPack 334E | SP522060 | 8.16.2 | 7.3 | 192.168.10.207 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | CK-06, CK-08 | No |   |
| CK-08 | Pleasant Check | 9.6 | SCADAPack 334E | SP490876 | 8.18.4 | 7.2 | 192.168.10.208 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-09 | Yes |   |
| CK-09 | Wasteway Check | 11.3 | SCADAPack 334E | SP533132 | 8.18.4 | 7.3 | 192.168.10.209 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | — | No | High-water alarm HWA-09. Spill gate to drain |
| LH-10 | Lateral 4 Heading | 4.9 | SCADAPack 334E | SP552933 | 8.18.4 | 7.3 | 192.168.10.210 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-04 | No |   |
| LH-11 | Lateral 7 Heading | 7.1 | SCADAPack 334E | SP844928 | 8.18.4 | 7.2 | 192.168.10.211 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | — | No | Panel door gasket replaced Feb 2026 |
| LH-12 | Lateral 9 Heading | 9.7 | SCADAPack 334E | SP206810 | 8.18.4 | 7.3 | 192.168.10.212 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-08 | Yes |   |
| MS-13 | Tail Measuring Flume | 13.2 | SCADAPack 334E | SP375254 | 8.18.4 | 7.3 | 192.168.10.213 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | — | No | Ramp flume, no gate |
| PP-14 | Pump Plant 1 (2 x 75 hp) | 3.2 | SCADAPack 350E | SP752296 | 8.18.4 | 7.3 | 192.168.10.214 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | CK-03 | No |   |
| PP-15 | Pump Plant 2 (3 x 100 hp) | 8.1 | SCADAPack 350E | SP130249 | 8.18.4 | 7.3 | 192.168.10.215 | 255.255.255.0 | 0.0.0.0 | 192.168.10.10 | CK-07 | No | Operator panel OIT-PP2 (Aug 2025) on site switch |
| PP-16 | Pump Plant 3 (2 x 60 hp) | 11.4 | SCADAPack 350E | SP359944 | 8.16.2 | 7.3 | 192.168.10.216 | 255.255.255.0 | 192.168.10.1 | 192.168.10.10 | CK-09 | No |   |

## Resolution\_2026-07\_signed.pdf

[Open the file](inputs/Resolution_2026-07_signed.pdf) · PDF, 4 KB

```
BARBER BENCH IRRIGATION DISTRICT
RESOLUTION NO. 2026-07
Separation of the Canal Control Network
WHEREAS, on March 19, 2026, a printer set-up program run on an office computer reached
the controllers at canal sites and three of them stopped answering for eleven minutes; and
WHEREAS, the canal was out of service on that date, and the same event with water in the
canal could have flooded homes below the main canal; and
WHEREAS, the Board finds that office equipment and canal control equipment must not share
an open network;
NOW, THEREFORE, BE IT RESOLVED by the Board of Directors as follows:
1. Before water is turned in for the 2026 season, no computer, telephone, printer or other device
on the office network or guest wireless shall be able to open a connection to any device on the
canal control network, for any purpose.
2. Information may pass from the canal control network to the office. The connection shall be
opened from the canal control side, and only to the machines that need the information.
3. Gates and pumps may be operated away from the operator stations only by the watermaster,
the controls technician and the ditch riders, each under an individual account with a second
means of proving identity.
4. A contractor may connect from outside only after a District employee has turned the
connection on for a particular job, and the employee shall turn it off when the job is finished.
5. The canal control network shall have no other connection to or from the internet, except the
daily report to the Water Accounting Exchange.
6. Where any of the above cannot be met in full by the date water is turned in, the General
Manager shall be told in writing what remains, why, and the date by which it will be closed.
7. Expenditure under this resolution above $5,000 shall return to the Board.
ADOPTED at the regular meeting of the Board of Directors held March 24, 2026, by a vote of 4
in favor, 0 opposed, 1 absent.
_____________________________
_____________________________
Chair, Board of Directors
Kimberly Johnston, Secretary
```

## SW-CORE\_show\_20260406.txt

[Open the file](inputs/SW-CORE_show_20260406.txt) · text, 14 KB

```
SW-CORE#show running-config
Building configuration...

Current configuration : 7214 bytes
!
! Last configuration change at 16:41:07 MST Fri Mar 6 2026 by adixon
!
version 15.2
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname SW-CORE
!
boot-start-marker
boot-end-marker
!
enable secret 9 $9$hT2nQv7wLkR1eU$0xZPq3mVbN8rTYcJdW5sFgHkLaE7iOuB2yKt6XnMzDs
!
username adixon privilege 15 secret 9 $9$Vb7KpXe2RmTq9c$eQ4tLw8ZyHnUo3DaJr6GsFiCxBk1MvP5YdNgThK0WuE
no aaa new-model
clock timezone MST -7 0
clock summer-time MDT recurring
switch 1 provision ws-c2960x-48fps-l
no ip routing
ip domain-name bbid.local
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
vlan 50
 name GUEST-WIFI
!
interface GigabitEthernet1/0/1
 description FGT-EDGE internal1
 switchport trunk allowed vlan 1,50
 switchport mode trunk
!
interface GigabitEthernet1/0/2
 description VMHOST01 NIC1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/3
 description VMHOST01 iDRAC (not cabled)
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/4
 description NAS01
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/5
 description PBX01
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/6
 description SCADA01
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/7
 description RADIO-M
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/8
 description AP1
 switchport trunk allowed vlan 1,50
 switchport mode trunk
!
interface GigabitEthernet1/0/9
 description AP2
 switchport trunk allowed vlan 1,50
 switchport mode trunk
!
interface GigabitEthernet1/0/10
 description G-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/11
 description F-7
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/12
 description T-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/13
 description F-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/14
 description Dispatch D-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/15
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/16
 description F-3
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/17
 description F-5
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/18
 description R-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/19
 description B-2
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/20
 description F-9
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/21
 description F-10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/22
 description Shop S-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/23
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/24
 description TCLK1 H-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/25
 description F-11
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/26
 description F-12
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/27
 description E-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/28
 description E-2
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/29
 description B-1
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/30
 description R-2
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/31
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/32
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/33
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/34
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/35
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/36
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/37
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/38
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/39
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/40
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/41
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/42
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/43
 switchport mode access
 spanning-tree portfast edge
 shutdown
!
interface GigabitEthernet1/0/44
 switchport mode access
 spanning-tree portfast edge
 shutdown
!
interface GigabitEthernet1/0/45
 switchport mode access
 spanning-tree portfast edge
 shutdown
!
interface GigabitEthernet1/0/46
 switchport mode access
 spanning-tree portfast edge
 shutdown
!
interface GigabitEthernet1/0/47
 description SPAN to collector laptop
!
interface GigabitEthernet1/0/48
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet1/0/49
!
interface GigabitEthernet1/0/50
!
interface GigabitEthernet1/0/51
!
interface GigabitEthernet1/0/52
!
interface Vlan1
 ip address 192.168.10.2 255.255.255.0
!
ip default-gateway 192.168.10.1
no ip http server
ip http secure-server
ip ssh version 2
!
ntp server 192.168.10.10
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
monitor session 1 source vlan 1
monitor session 1 destination interface Gi1/0/47
end

SW-CORE#show interfaces status

Port      Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1   FGT-EDGE internal1 connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/2   VMHOST01 NIC1      connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/3   VMHOST01 iDRAC (no notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/4   NAS01              connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/5   PBX01              connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/6   SCADA01            connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/7   RADIO-M            connected    1          a-full  a-100 10/100/1000BaseTX
Gi1/0/8   AP1                connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/9   AP2                connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/10  G-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/11  F-7                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/12  T-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/13  F-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/14  Dispatch D-1       connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/15                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/16  F-3                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/17  F-5                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/18  R-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/19  B-2                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/20  F-9                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/21  F-10               connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/22  Shop S-1           connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/23                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/24  TCLK1 H-1          connected    1          a-full  a-100 10/100/1000BaseTX
Gi1/0/25  F-11               connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/26  F-12               connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/27  E-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/28  E-2                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/29  B-1                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/30  R-2                connected    1          a-full a-1000 10/100/1000BaseTX
Gi1/0/31                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/32                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/33                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/34                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/35                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/36                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/37                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/38                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/39                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/40                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/41                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/42                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/43                     disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/44                     disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/45                     disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/46                     disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/47  SPAN to collector  monitoring   1          a-full a-1000 10/100/1000BaseTX
Gi1/0/48                     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/49                     notconnect   1            auto   auto Not Present
Gi1/0/50                     notconnect   1            auto   auto Not Present
Gi1/0/51                     notconnect   1            auto   auto Not Present
Gi1/0/52                     notconnect   1            auto   auto Not Present

SW-CORE#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
   1    0004.5e56.8c1a    DYNAMIC     Gi1/0/7
   1    0005.e4f0.8cf7    DYNAMIC     Gi1/0/7
   1    000b.82e4.0e5c    DYNAMIC     Gi1/0/5
   1    0010.3200.fbf7    DYNAMIC     Gi1/0/7
   1    0010.3210.e95e    DYNAMIC     Gi1/0/7
   1    0010.322b.3f38    DYNAMIC     Gi1/0/7
   1    0010.3231.9ff5    DYNAMIC     Gi1/0/7
   1    0010.3280.e4c5    DYNAMIC     Gi1/0/7
   1    0010.3292.8c79    DYNAMIC     Gi1/0/7
   1    0010.3299.ff87    DYNAMIC     Gi1/0/7
   1    0010.329f.c656    DYNAMIC     Gi1/0/7
   1    0010.32a4.c2db    DYNAMIC     Gi1/0/7
   1    0010.32bd.5c58    DYNAMIC     Gi1/0/7
   1    0010.32cd.c5f3    DYNAMIC     Gi1/0/7
   1    0010.32d7.b03a    DYNAMIC     Gi1/0/7
   1    0010.32f3.5ae1    DYNAMIC     Gi1/0/7
   1    0010.32f4.0366    DYNAMIC     Gi1/0/7
   1    0010.32f6.e2ed    DYNAMIC     Gi1/0/7
   1    0010.32f7.f193    DYNAMIC     Gi1/0/7
   1    0011.3210.338a    DYNAMIC     Gi1/0/4
   1    0015.5d02.4a32    DYNAMIC     Gi1/0/2
   1    0015.5d05.367d    DYNAMIC     Gi1/0/2
   1    0015.5d5f.5d4e    DYNAMIC     Gi1/0/2
   1    0015.5dc4.fddd    DYNAMIC     Gi1/0/2
   1    0015.5dca.87d9    DYNAMIC     Gi1/0/2
   1    0040.8c9a.d17c    DYNAMIC     Gi1/0/24
   1    3005.5c38.992e    DYNAMIC     Gi1/0/17
   1    3005.5ce1.5b7d    DYNAMIC     Gi1/0/14
   1    3005.5ce9.3038    DYNAMIC     Gi1/0/22
  50    3a3d.7b44.588e    DYNAMIC     Gi1/0/8
  50    3a6a.7a1a.d346    DYNAMIC     Gi1/0/9
  50    3a72.3bc9.c0b4    DYNAMIC     Gi1/0/8
   1    3c52.829d.1f9a    DYNAMIC     Gi1/0/19
   1    5cf6.dc26.176b    DYNAMIC     Gi1/0/8
   1    5cf6.dc85.00ca    DYNAMIC     Gi1/0/8
   1    5cf6.dc94.94a5    DYNAMIC     Gi1/0/9
   1    5cf6.dcdf.b3b4    DYNAMIC     Gi1/0/9
  50    5e04.a7c5.b946    DYNAMIC     Gi1/0/8
   1    7483.c204.21ee    DYNAMIC     Gi1/0/9
   1    7483.c2fa.acc7    DYNAMIC     Gi1/0/8
   1    805e.c021.9de2    DYNAMIC     Gi1/0/13
   1    805e.c02c.ffad    DYNAMIC     Gi1/0/28
   1    805e.c036.ce25    DYNAMIC     Gi1/0/12
   1    805e.c052.a0ef    DYNAMIC     Gi1/0/25
   1    805e.c063.b528    DYNAMIC     Gi1/0/10
   1    805e.c06e.9d5c    DYNAMIC     Gi1/0/30
   1    805e.c07d.3481    DYNAMIC     Gi1/0/18
   1    805e.c085.119b    DYNAMIC     Gi1/0/27
   1    805e.c08d.7cbb    DYNAMIC     Gi1/0/21
   1    805e.c08d.b623    DYNAMIC     Gi1/0/22
   1    805e.c0a2.e7b0    DYNAMIC     Gi1/0/16
   1    805e.c0aa.742b    DYNAMIC     Gi1/0/14
   1    805e.c0c6.7c9b    DYNAMIC     Gi1/0/26
   1    805e.c0e3.e101    DYNAMIC     Gi1/0/11
   1    805e.c0f1.74f5    DYNAMIC     Gi1/0/20
   1    a4c3.f032.3569    DYNAMIC     Gi1/0/9
  50    a63c.9981.3dbd    DYNAMIC     Gi1/0/8
   1    b8cb.2908.41e7    DYNAMIC     Gi1/0/22
   1    b8cb.290c.b7a8    DYNAMIC     Gi1/0/27
   1    b8cb.2912.b1fe    DYNAMIC     Gi1/0/14
   1    b8cb.2913.4fb2    DYNAMIC     Gi1/0/13
   1    b8cb.2939.be78    DYNAMIC     Gi1/0/11
   1    b8cb.293e.ce56    DYNAMIC     Gi1/0/16
   1    b8cb.2942.42df    DYNAMIC     Gi1/0/26
   1    b8cb.2943.37e9    DYNAMIC     Gi1/0/18
   1    b8cb.294b.f6ee    DYNAMIC     Gi1/0/6
   1    b8cb.295a.07f4    DYNAMIC     Gi1/0/29
   1    b8cb.295b.634f    DYNAMIC     Gi1/0/28
   1    b8cb.2966.2e1a    DYNAMIC     Gi1/0/22
   1    b8cb.2967.219c    DYNAMIC     Gi1/0/14
   1    b8cb.2972.bd95    DYNAMIC     Gi1/0/20
   1    b8cb.2981.86d9    DYNAMIC     Gi1/0/21
   1    b8cb.2982.6396    DYNAMIC     Gi1/0/25
   1    b8cb.298d.18a4    DYNAMIC     Gi1/0/30
   1    b8cb.29a0.1688    DYNAMIC     Gi1/0/2
   1    b8cb.29ad.7246    DYNAMIC     Gi1/0/12
   1    b8cb.29b3.94cb    DYNAMIC     Gi1/0/22
   1    b8cb.29bf.6bc7    DYNAMIC     Gi1/0/22
   1    b8cb.29e5.ef91    DYNAMIC     Gi1/0/10
   1    e81c.bab4.1250    DYNAMIC     Gi1/0/1
  50    e81c.bab4.1250    DYNAMIC     Gi1/0/1
Total Mac Addresses for this criterion: 81

SW-CORE#
```

## flows\_VLAN1\_2026-03-09\_2026-04-05.csv

[Open the file](inputs/flows_VLAN1_2026-03-09_2026-04-05.csv) · CSV table, 683 KB

| date | first | last | proto | src\_ip | dst\_ip | dst\_port | flows | packets | bytes |
|---|---|---|---|---|---|---|---|---|---|
| 2026-03-09 | 00:00:01 | 23:55:39 | TCP | 192.168.10.23 | 192.168.10.10 | 88 | 7 | 58 | 21136 |
| 2026-03-09 | 00:00:20 | 23:57:39 | TCP | 192.168.10.13 | 192.168.10.213 | 502 | 96 | 96 | 55914 |
| 2026-03-09 | 00:00:20 | 23:59:47 | UDP | 192.168.10.150 | 192.168.10.60 | 5060 | 56 | 96 | 41513 |
| 2026-03-09 | 00:00:22 | 23:52:20 | UDP | 192.168.10.210 | 192.168.10.10 | 123 | 24 | 24 | 2271 |
| 2026-03-09 | 00:00:28 | 23:58:56 | TCP | 192.168.10.20 | 192.168.10.207 | 502 | 3 | 94255 | 26885926 |
| 2026-03-09 | 00:00:30 | 23:54:07 | TCP | 192.168.10.20 | 192.168.10.208 | 502 | 3 | 48856 | 21679303 |
| 2026-03-09 | 00:00:30 | 23:52:51 | UDP | 192.168.10.23 | 192.168.10.10 | 53 | 244 | 244 | 53038 |
| 2026-03-09 | 00:00:38 | 23:57:11 | TCP | 192.168.10.13 | 192.168.10.10 | 389 | 17 | 361 | 143122 |
| 2026-03-09 | 00:00:55 | 23:54:47 | TCP | 192.168.10.23 | 192.168.10.20 | 8300 | 2 | 44993 | 25059009 |
| 2026-03-09 | 00:01:04 | 23:58:14 | UDP | 192.168.10.23 | 192.168.10.10 | 389 | 6 | 12 | 2712 |
| 2026-03-09 | 00:01:27 | 23:56:56 | TCP | 192.168.10.21 | 192.168.10.10 | 49668 | 3 | 60 | 19155 |
| 2026-03-09 | 00:01:33 | 23:54:47 | UDP | 192.168.10.20 | 192.168.10.10 | 53 | 315 | 315 | 69589 |
| 2026-03-09 | 00:01:36 | 23:53:41 | UDP | 192.168.10.141 | 192.168.10.60 | 5060 | 31 | 121 | 29527 |
| 2026-03-09 | 00:01:39 | 23:58:58 | TCP | 192.168.10.20 | 192.168.10.21 | 50112 | 2 | 357269 | 90257428 |
| 2026-03-09 | 00:01:46 | 00:02:24 | TCP | 192.168.10.20 | 192.168.10.201 | 502 | 1 | 28341 | 10685609 |
| 2026-03-09 | 00:01:46 | 23:51:37 | UDP | 192.168.10.204 | 192.168.10.10 | 123 | 24 | 24 | 1659 |
| 2026-03-09 | 00:01:50 | 23:53:35 | UDP | 192.168.10.202 | 192.168.10.10 | 123 | 24 | 24 | 1942 |
| 2026-03-09 | 00:01:58 | 23:51:44 | TCP | 192.168.10.22 | 192.168.10.10 | 88 | 24 | 243 | 90463 |
| 2026-03-09 | 00:01:59 | 23:50:50 | TCP | 192.168.10.21 | 192.168.10.10 | 389 | 14 | 337 | 126665 |
| 2026-03-09 | 00:02:02 | 23:56:25 | UDP | 192.168.10.60 | 198.51.100.205 | 5060 | 81 | 365 | 80432 |
| 2026-03-09 | 00:02:03 | 23:56:02 | UDP | 192.168.10.208 | 192.168.10.10 | 123 | 24 | 24 | 2344 |
| 2026-03-09 | 00:02:10 | 23:50:49 | TCP | 192.168.10.23 | 192.168.10.10 | 389 | 13 | 583 | 110791 |
| 2026-03-09 | 00:02:11 | 23:59:33 | UDP | 192.168.10.20 | 192.168.10.10 | 123 | 15 | 15 | 964 |
| 2026-03-09 | 00:02:12 | 00:02:16 | TCP | 192.168.10.20 | 192.168.10.215 | 502 | 1 | 13217 | 6918489 |
| 2026-03-09 | 00:02:13 | 23:51:08 | TCP | 192.168.10.21 | 192.168.10.10 | 88 | 24 | 353 | 84819 |
| 2026-03-09 | 00:02:15 | 23:53:27 | UDP | 192.168.10.203 | 192.168.10.10 | 123 | 24 | 24 | 1464 |
| 2026-03-09 | 00:02:22 | 23:59:21 | TCP | 192.168.10.20 | 192.168.10.10 | 389 | 6 | 143 | 46625 |
| 2026-03-09 | 00:02:36 | 00:04:21 | TCP | 192.168.10.20 | 192.168.10.214 | 502 | 1 | 20602 | 10457505 |
| 2026-03-09 | 00:02:38 | 23:58:04 | UDP | 192.168.10.212 | 192.168.10.10 | 123 | 24 | 24 | 1862 |
| 2026-03-09 | 00:02:40 | 23:51:47 | UDP | 192.168.10.12 | 192.168.10.10 | 53 | 371 | 387 | 75948 |
| 2026-03-09 | 00:02:43 | 23:58:45 | UDP | 192.168.10.21 | 192.168.10.10 | 389 | 5 | 5 | 1963 |
| 2026-03-09 | 00:02:43 | 23:56:01 | TCP | 192.168.10.23 | 192.168.10.10 | 135 | 4 | 18 | 7001 |
| 2026-03-09 | 00:02:48 | 23:57:27 | TCP | 192.168.10.20 | 192.168.10.213 | 502 | 2 | 30796 | 18280125 |
| 2026-03-09 | 00:02:56 | 23:59:40 | UDP | 192.168.10.22 | 192.168.10.10 | 389 | 12 | 15 | 6297 |
| 2026-03-09 | 00:02:59 | 23:59:31 | TCP | 192.168.10.23 | 192.168.10.10 | 49668 | 4 | 40 | 21777 |
| 2026-03-09 | 00:03:00 | 23:50:15 | UDP | 192.168.10.23 | 192.168.10.10 | 123 | 11 | 11 | 935 |
| 2026-03-09 | 00:03:03 | 23:50:02 | UDP | 192.168.10.22 | 192.168.10.10 | 123 | 13 | 13 | 979 |
| 2026-03-09 | 00:03:07 | 23:58:28 | TCP | 192.168.10.21 | 192.168.10.10 | 445 | 10 | 664 | 269990 |
| 2026-03-09 | 00:03:11 | 23:56:46 | UDP | 192.168.10.153 | 192.168.10.60 | 5060 | 55 | 201 | 61459 |
| 2026-03-09 | 00:03:18 | 23:54:10 | UDP | 192.168.10.154 | 192.168.10.60 | 5060 | 39 | 69 | 39261 |
| 2026-03-09 | 00:03:25 | 23:54:10 | UDP | 192.168.10.215 | 192.168.10.10 | 123 | 24 | 24 | 1381 |
| 2026-03-09 | 00:03:31 | 23:52:09 | TCP | 192.168.10.22 | 192.168.10.10 | 445 | 9 | 456 | 195358 |
| 2026-03-09 | 00:03:34 | 00:05:06 | TCP | 192.168.10.20 | 192.168.10.206 | 502 | 1 | 19870 | 8468579 |
| 2026-03-09 | 00:03:36 | 23:58:26 | UDP | 192.168.10.11 | 192.168.10.10 | 53 | 179 | 179 | 40569 |
| 2026-03-09 | 00:03:39 | 23:58:26 | TCP | 192.168.10.20 | 192.168.10.10 | 135 | 2 | 8 | 3803 |
| 2026-03-09 | 00:03:41 | 23:50:52 | TCP | 192.168.10.13 | 192.168.10.10 | 88 | 22 | 132 | 54987 |
| 2026-03-09 | 00:03:48 | 23:55:32 | UDP | 192.168.10.149 | 192.168.10.60 | 5060 | 32 | 64 | 36442 |
| 2026-03-09 | 00:03:48 | 23:51:49 | TCP | 192.168.10.21 | 192.168.10.20 | 135 | 4 | 28 | 9880 |
| 2026-03-09 | 00:03:58 | 23:55:36 | UDP | 192.168.10.148 | 192.168.10.60 | 5060 | 29 | 79 | 23260 |
| 2026-03-09 | 00:04:04 | 23:59:57 | TCP | 192.168.10.11 | 192.168.10.10 | 389 | 19 | 512 | 172759 |
| 2026-03-09 | 00:04:36 | 23:59:53 | TCP | 192.168.10.23 | 192.168.10.10 | 445 | 10 | 404 | 239838 |
| 2026-03-09 | 00:04:39 | 23:55:18 | UDP | 192.168.10.147 | 192.168.10.60 | 5060 | 49 | 108 | 52404 |
| 2026-03-09 | 00:04:39 | 23:57:33 | UDP | 192.168.10.151 | 192.168.10.60 | 5060 | 55 | 83 | 46146 |
| 2026-03-09 | 00:04:41 | 23:51:51 | TCP | 192.168.10.20 | 192.168.10.216 | 502 | 3 | 36887 | 20598205 |
| 2026-03-09 | 00:04:43 | 23:50:39 | TCP | 192.168.10.20 | 192.168.10.10 | 445 | 10 | 306 | 179371 |
| 2026-03-09 | 00:04:51 | 23:53:03 | UDP | 192.168.10.143 | 192.168.10.60 | 5060 | 48 | 74 | 34383 |
| 2026-03-09 | 00:05:11 | 23:59:08 | UDP | 192.168.10.207 | 192.168.10.10 | 123 | 24 | 24 | 2176 |
| 2026-03-09 | 00:05:14 | 23:51:18 | UDP | 192.168.10.20 | 192.168.10.10 | 389 | 6 | 7 | 3147 |
| 2026-03-09 | 00:05:19 | 23:54:38 | TCP | 192.168.10.21 | 192.168.10.20 | 49703 | 2 | 343168 | 76376182 |

… (8,610 more rows in the original file)

## network\_diagram\_2024-06.png

[Open the file](inputs/network_diagram_2024-06.png) · picture, 83 KB

Picture, 1130 x 733 pixels (83 KB).
