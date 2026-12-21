# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Equipment\_Received.xlsx

[Open the file](inputs/26-0417_Equipment_Received.xlsx) · Excel workbook, 7 KB

**Sheet: Received**

| Network Equipment Received |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kessel-Lind Electric Company     Job 26-0417     PO 26-0417-09     Held in Minneapolis shop, cage 3. Delivers to Northeast plant bench 12/30 |   |   |   |   |   |   |   |   |   |
| Checked in by Wayne Ruiz, 12/4/2026 |   |   |   |   |   |   |   |   |   |
| Line | Part number | Description | Qty | Serial | Hostname | Stack member | Location | Received | Notes |
| 1 | C9300-24T-A | Catalyst 9300 24-port data, Network Advantage | 1 | FJC2637V6PF | FRD-MDF-CS01 | 1 | MDF | 2026-11-19 |   |
| 2 | C9300-24T-A | Catalyst 9300 24-port data, Network Advantage | 1 | FJC2636FAT9 | FRD-MDF-CS01 | 2 | MDF | 2026-11-19 |   |
| 3 | C9300-NM-8X | 8 x 10G SFP+ network module | 1 | FJZ2637ZTKX | FRD-MDF-CS01 | 1 | MDF | 2026-11-19 | Slot 1 |
| 4 | C9300-NM-8X | 8 x 10G SFP+ network module | 1 | FJZ2631R5BS | FRD-MDF-CS01 | 2 | MDF | 2026-11-19 | Slot 1 |
| 5 | STACK-T1-50CM | StackWise cable, 50 cm | 2 |   | FRD-MDF-CS01 |   | MDF | 2026-11-19 |   |
| 6 | PWR-C1-350WAC-P | 350 W AC power supply, secondary | 2 |   | FRD-MDF-CS01 |   | MDF | 2026-11-19 |   |
| 7 | C9200L-48P-4X-E | Catalyst 9200L 48-port PoE+, 4 x 10G | 1 | JAE2636EK42 | FRD-MDF-AS01 | 1 | MDF | 2026-11-19 |   |
| 8 | C9200L-48P-4X-E | Catalyst 9200L 48-port PoE+, 4 x 10G | 1 | JAE2636ZSDA | FRD-IDFA-AS02 | 1 | IDF-A | 2026-11-19 |   |
| 9 | C9200L-48P-4X-E | Catalyst 9200L 48-port PoE+, 4 x 10G | 1 | JAE26441BPP | FRD-IDFA-AS02 | 2 | IDF-A | 2026-11-19 |   |
| 10 | C9200L-STACK-KIT | Stack module and cable kit | 2 |   | FRD-IDFA-AS02 |   | IDF-A | 2026-11-19 |   |
| 11 | C9200L-48P-4X-E | Catalyst 9200L 48-port PoE+, 4 x 10G | 1 | JAE263348NV | FRD-IDFB-AS03 | 1 | IDF-B | 2026-12-03 | Shipped separately |
| 12 | SFP-10G-SR-S | 10GBASE-SR SFP+, LC, multimode | 10 |   |   |   | MDF, IDF-A, IDF-B | 2026-11-19 | 8 for the closet uplinks, 2 shelf spares |
| 13 | SFP-H10GB-CU3M | 10G SFP+ twinax, 3 m | 2 |   |   |   | MDF | 2026-11-19 | Core to FRD-MDF-AS01 |
| 14 | C9120AXI-B | Wi-Fi 6 access point, internal antenna | 15 |   | FRD-AP-01 to FRD-AP-15 |   | See drop schedule | 2026-12-03 | Serials on carton list, to be scanned at install |
| 15 | LC-LC-OM4-2M | OM4 duplex patch cord, 2 m | 10 |   |   |   | All closets | 2026-11-19 |   |
| 16 | SMT1500RM2UC | Rack UPS 1500 VA with AP9640 network card | 3 |   |   |   | MDF, IDF-A, IDF-B | 2026-12-03 | One per closet |

## 26-0417\_Fridley\_Design\_Basis\_Rev2.docx

[Open the file](inputs/26-0417_Fridley_Design_Basis_Rev2.docx) · Word document, 38 KB

Prepared for Bottineau Press Company by Kessel-Lind Electric Company, Technology Systems  
Job 26-0417 Revision 2, November 20, 2026 Prepared by Jin Wang

#### 1. Site

The Fridley plant is a single-story building of about 92,000 square feet at 7640 Ashton Court NE. Bottineau Press will move its bindery and mailing work there, along with one press line and part of prepress. Two presses are new. The plant opens on Monday, January 11, 2027. There are three telecommunications rooms: the MDF (room 116), IDF-A (room 215) and IDF-B (room 313).

#### 2. Switches

| **Hostname**  | **Closet** | **Hardware**                                  | **Role**                            |
|---------------|------------|-----------------------------------------------|-------------------------------------|
| FRD-MDF-CS01  | MDF        | 2 x C9300-24T, each with C9300-NM-8X, stacked | Core. All gateways, routing and WAN |
| FRD-MDF-AS01  | MDF        | 1 x C9200L-48P-4X                             | Access, office and prepress         |
| FRD-IDFA-AS02 | IDF-A      | 2 x C9200L-48P-4X, stacked                    | Access, press hall and bindery      |
| FRD-IDFB-AS03 | IDF-B      | 1 x C9200L-48P-4X                             | Access, mailing and warehouse       |

All switches run IOS XE 17.12.4. Access switches are Layer 2 only. Uplinks, port-channels and trunks follow NS-07 section 7. The closet uplinks run on the OM4 backbone with SFP-10G-SR-S optics. FRD-MDF-AS01 connects to the core with twinax.

#### 3. VLANs and subnets

The site block is 10.24.0.0/20.

| **VLAN** | **Name**   | **Subnet**    | **DHCP range**              |
|----------|------------|---------------|-----------------------------|
| 10       | MGMT       | 10.24.0.0/24  | None                        |
| 15       | AP         | 10.24.1.0/24  | 10.24.1.100 to 10.24.1.199  |
| 20       | OFFICE     | 10.24.2.0/23  | 10.24.2.100 to 10.24.3.249  |
| 30       | VOICE      | 10.24.4.0/24  | 10.24.4.50 to 10.24.4.249   |
| 40       | PREPRESS   | 10.24.5.0/24  | 10.24.5.100 to 10.24.5.199  |
| 50       | PRODUCTION | 10.24.6.0/24  | None                        |
| 60       | WLAN-STAFF | 10.24.10.0/23 | 10.24.10.50 to 10.24.11.249 |
| 65       | HANDHELD   | 10.24.12.0/24 | 10.24.12.50 to 10.24.12.249 |
| 70       | SECURITY   | 10.24.8.0/24  | None                        |
| 90       | FACILITIES | 10.24.9.0/24  | None                        |

10.24.7.0/24, 10.24.13.0/24 and 10.24.14.0/24 are held for growth. The core loopback is 10.24.15.1/32. Bottineau Press will build the DHCP scopes.

#### 4. Devices connected to the core

| **Device**    | **Use**                           | **VLAN** | **Core ports**   | **Connection** | **Address**   |
|---------------|-----------------------------------|----------|------------------|----------------|---------------|
| FRD-NAS01     | Prepress storage                  | 40       | Gi1/0/1, Gi2/0/1 | LACP, Po11     | 10.24.5.11    |
| FRD-APP01     | Job tracking and RIP queue server | 40       | Gi1/0/2, Gi2/0/2 | LACP, Po12     | 10.24.5.12    |
| FRD-NVR01     | Camera recorder                   | 70       | Gi1/0/3          | Single link    | 10.24.8.11    |
| Primary WAN   | Carrier NID                       | Routed   | Gi1/0/24         | Single link    | See section 5 |
| Secondary WAN | Carrier NID                       | Routed   | Gi2/0/24         | Single link    | See section 5 |

All core copper ports are 1 Gb/s. UPS network cards use 10.24.0.21 (MDF), 10.24.0.22 (IDF-A) and 10.24.0.23 (IDF-B), and patch to the access switch in the same closet.

#### 5. WAN and routing

| **Circuit**         | **Subnet**      | **Northeast end** | **Fridley end** | **OSPF cost** |
|---------------------|-----------------|-------------------|-----------------|---------------|
| Primary, 500 Mb/s   | 10.20.255.8/30  | 10.20.255.9       | 10.20.255.10    | 10            |
| Secondary, 100 Mb/s | 10.20.255.12/30 | 10.20.255.13      | 10.20.255.14    | 100           |

Both circuits stay up and the secondary carries traffic only when the primary is down. BFD is used because neither carrier drops the far-end link when the circuit fails. Internet access stays at the Northeast plant. There is no firewall, internet circuit or wireless controller at Fridley.

#### 6. Wireless

The 15 access points join the controller at Northeast and switch staff (VLAN 60) and handheld (VLAN 65) traffic locally. Guest traffic is tunneled to Northeast and needs no VLAN at Fridley. Access points use DHCP in VLAN 15, untagged.

#### 7. Approval

| **Name**    | **Title**                                     | **Date**                   |
|-------------|-----------------------------------------------|----------------------------|
| Opal Hunter | Director of IT, Bottineau Press Company       | Approved November 24, 2026 |
| Wayne Ruiz  | Project Manager, Kessel-Lind Electric Company | November 24, 2026          |

## 26-0417\_Fridley\_Drop\_Schedule.xlsx

[Open the file](inputs/26-0417_Fridley_Drop_Schedule.xlsx) · Excel workbook, 17 KB

**Sheet: Drops**

| Data Drop Schedule, As Installed |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kessel-Lind Electric Company, Technology Systems     Job 26-0417  Bottineau Press, Fridley plant |   |   |   |   |   |   |   |   |   |   |   |
| Field foreman: Robert Day     As of 12/8/2026     149 Cat 6A drops, all tested and passed |   |   |   |   |   |   |   |   |   |   |   |
| Closet patch panels are 48-port. Panel position follows the drop number. See Key sheet for device types. |   |   |   |   |   |   |   |   |   |   |   |
| Drop | Closet | Panel | Panel port | Room | Room name | Device type | Device | Length (ft) | Test date | Cert. | Notes |
| M-001 | MDF | PP-1 | 1 | 101 | Reception | PC+PHONE | Reception desk | 151 | 2026-11-17 | PASS |   |
| M-002 | MDF | PP-1 | 2 | 101 | Reception | DOOR CTRL | DC-01 front entry | 72 | 2026-11-17 | PASS | Controller above ceiling |
| M-003 | MDF | PP-1 | 3 | 101 | Reception | CAMERA | CAM-01 lobby | 70 | 2026-11-17 | PASS |   |
| M-004 | MDF | PP-1 | 4 | 102 | Plant manager | PC+PHONE | Plant manager | 86 | 2026-11-17 | PASS |   |
| M-005 | MDF | PP-1 | 5 | 103 | Office | PC+PHONE | HR / safety | 179 | 2026-11-17 | PASS |   |
| M-006 | MDF | PP-1 | 6 | 104 | Office | PC+PHONE | Controller | 85 | 2026-11-17 | PASS |   |
| M-007 | MDF | PP-1 | 7 | 105 | Open office | AP | FRD-AP-01 | 166 | 2026-11-17 | PASS |   |
| M-008 | MDF | PP-1 | 8 | 105 | Open office | PC+PHONE | WS 1 | 69 | 2026-11-17 | PASS |   |
| M-009 | MDF | PP-1 | 9 | 105 | Open office | PC+PHONE | WS 2 | 120 | 2026-11-17 | PASS |   |
| M-010 | MDF | PP-1 | 10 | 105 | Open office | PC+PHONE | WS 3 | 125 | 2026-11-17 | PASS |   |
| M-011 | MDF | PP-1 | 11 | 105 | Open office | PC+PHONE | WS 4 | 98 | 2026-11-17 | PASS |   |
| M-012 | MDF | PP-1 | 12 | 105 | Open office | PC+PHONE | WS 5 | 49 | 2026-11-17 | PASS |   |
| M-013 | MDF | PP-1 | 13 | 105 | Open office | PC+PHONE | WS 6 | 161 | 2026-11-17 | PASS |   |
| M-014 | MDF | PP-1 | 14 | 105 | Open office | SPARE |   | 56 | 2026-11-17 | PASS | Future WS 7. Terminated and tested, no furniture yet |
| M-015 | MDF | PP-1 | 15 | 105 | Open office | OFFICE DEV | MFP-01 office copier | 95 | 2026-11-17 | PASS | Leased unit, arrives 1/6 |
| M-016 | MDF | PP-1 | 16 | 106 | Conference | PHONE | Conference phone | 92 | 2026-11-17 | PASS |   |
| M-017 | MDF | PP-1 | 17 | 106 | Conference | OFFICE DEV | Conference room display | 138 | 2026-11-17 | PASS |   |
| M-018 | MDF | PP-1 | 18 | 106 | Conference | AP | FRD-AP-02 | 110 | 2026-11-18 | PASS |   |
| M-019 | MDF | PP-1 | 19 | 107 | Break room | PHONE | Wall phone | 48 | 2026-11-18 | PASS |   |
| M-020 | MDF | PP-1 | 20 | 107 | Break room | SFDC TERM | TERM-01 time clock | 95 | 2026-11-18 | PASS |   |
| M-021 | MDF | PP-1 | 21 | 108 | Corridor | CAMERA | CAM-02 corridor | 174 | 2026-11-18 | PASS |   |
| M-022 | MDF | PP-1 | 22 | 110 | Prepress | PREPRESS WS | Prepress 1 | 147 | 2026-11-18 | PASS |   |
| M-023 | MDF | PP-1 | 23 | 110 | Prepress | PREPRESS WS | Prepress 2 | 99 | 2026-11-18 | PASS |   |
| M-024 | MDF | PP-1 | 24 | 110 | Prepress | PREPRESS WS | Prepress 3 | 133 | 2026-11-18 | PASS |   |
| M-025 | MDF | PP-1 | 25 | 110 | Prepress | PREPRESS WS | Prepress 4 | 97 | 2026-11-18 | PASS |   |
| M-026 | MDF | PP-1 | 26 | 110 | Prepress | PREPRESS WS | Prepress 5 | 171 | 2026-11-18 | PASS | Relabelled 12/2, was M-024A |
| M-027 | MDF | PP-1 | 27 | 110 | Prepress | RIP | RIP-01 | 136 | 2026-11-18 | PASS |   |
| M-028 | MDF | PP-1 | 28 | 110 | Prepress | RIP | RIP-02 | 107 | 2026-11-18 | PASS |   |
| M-029 | MDF | PP-1 | 29 | 110 | Prepress | PROOFER | PRF-01 inkjet proofer | 126 | 2026-11-18 | PASS |   |
| M-030 | MDF | PP-1 | 30 | 110 | Prepress | PROOFER | PRF-02 inkjet proofer | 185 | 2026-11-18 | PASS |   |
| M-031 | MDF | PP-1 | 31 | 110 | Prepress | AP | FRD-AP-03 | 94 | 2026-11-18 | PASS |   |
| M-032 | MDF | PP-1 | 32 | 110 | Prepress | SPARE |   | 53 | 2026-11-18 | PASS | Future |
| M-033 | MDF | PP-1 | 33 | 111 | Plate room | CTP | CTP-01 platesetter | 121 | 2026-11-18 | PASS |   |
| M-034 | MDF | PP-1 | 34 | 111 | Plate room | CTP | CTP-02 plate processor | 147 | 2026-11-18 | PASS | Device NIC is 100/full fixed, no autoneg |
| M-035 | MDF | PP-1 | 35 | 111 | Plate room | PHONE | Wall phone | 99 | 2026-11-18 | PASS |   |
| M-036 | MDF | PP-1 | 36 | 111 | Plate room | CAMERA | CAM-03 plate room | 190 | 2026-11-19 | PASS |   |
| M-037 | MDF | PP-1 | 37 | 112 | Color viewing | PREPRESS WS | Color viewing station | 182 | 2026-11-19 | PASS |   |
| M-038 | MDF | PP-1 | 38 | 112 | Color viewing | SPARE |   | 148 | 2026-11-19 | PASS | Future |
| M-039 | MDF | PP-1 | 39 | 115 | Electrical | BAS | BAS-01 main panel | 166 | 2026-11-19 | PASS |   |
| M-040 | MDF | PP-1 | 40 | 115 | Electrical | BAS | BAS-02 electric meter gateway | 79 | 2026-11-19 | PASS |   |
| M-041 | MDF | PP-1 | 41 | 116 | MDF | DOOR CTRL | DC-02 MDF door | 147 | 2026-11-19 | PASS |   |
| M-042 | MDF | PP-1 | 42 | 108 | Corridor | AP | FRD-AP-04 | 52 | 2026-11-19 | PASS | At north end of corridor |
| M-043 | MDF | PP-1 | 43 | 108 | Corridor | DOOR CTRL | DC-03 plant entry | 148 | 2026-12-02 | PASS | Added by RFI 11, 11/30 |
| A-001 | IDF-A | PP-1 | 1 | 201 | Press supervisor | PC+PHONE | Press supervisor 1 | 198 | 2026-11-23 | PASS |   |
| A-002 | IDF-A | PP-1 | 2 | 201 | Press supervisor | PC+PHONE | Press supervisor 2 | 221 | 2026-11-23 | PASS |   |
| A-003 | IDF-A | PP-1 | 3 | 200 | Press hall | PRESS EQ | PRS-01 press 1 console | 162 | 2026-11-23 | PASS |   |
| A-004 | IDF-A | PP-1 | 4 | 200 | Press hall | PRESS EQ | PRS-02 press 1 feeder gateway | 206 | 2026-11-23 | PASS |   |
| A-005 | IDF-A | PP-1 | 5 | 200 | Press hall | PRESS EQ | PRS-03 press 1 color bar scanner | 177 | 2026-11-23 | PASS |   |
| A-006 | IDF-A | PP-1 | 6 | 200 | Press hall | SFDC TERM | TERM-02 press 1 | 174 | 2026-11-23 | PASS |   |
| A-007 | IDF-A | PP-1 | 7 | 200 | Press hall | PHONE | Press 1 column phone | 209 | 2026-11-23 | PASS |   |
| A-008 | IDF-A | PP-1 | 8 | 200 | Press hall | AP | FRD-AP-05 | 62 | 2026-11-23 | PASS | High bay, 24 ft |
| A-009 | IDF-A | PP-1 | 9 | 200 | Press hall | PRESS EQ | PRS-04 press 2 console | 172 | 2026-11-23 | PASS |   |
| A-010 | IDF-A | PP-1 | 10 | 200 | Press hall | PRESS EQ | PRS-05 press 2 feeder gateway | 171 | 2026-11-23 | PASS |   |
| A-011 | IDF-A | PP-1 | 11 | 200 | Press hall | PRESS EQ | PRS-06 press 2 color bar scanner | 260 | 2026-11-23 | PASS |   |
| A-012 | IDF-A | PP-1 | 12 | 200 | Press hall | SFDC TERM | TERM-03 press 2 | 190 | 2026-11-23 | PASS |   |

… (94 more rows in the original file)

**Sheet: Key**

| Device types |   |
|---|---|
| Types are the ones agreed with Bottineau IT on 10/29. |   |
| Type | Meaning |
| PC+PHONE | Desk with one drop: IP phone, PC plugged into the phone |
| PHONE | IP phone only (wall, column or conference) |
| OFFICE DEV | Copier, room display or similar on the office network |
| SFDC TERM | Shop-floor data collection terminal or time clock |
| LABEL PRT | Label printer |
| PREPRESS WS | Prepress workstation, plugged in through an IP phone |
| RIP | Raster image processor |
| CTP | Computer-to-plate equipment |
| PROOFER | Proofing printer |
| PRESS EQ | Press and bindery equipment controllers |
| MAIL EQ | Mailing equipment controllers |
| CAMERA | IP camera, PoE |
| DOOR CTRL | Door controller, PoE+ |
| BAS | Building automation |
| AP | Wireless access point, PoE+ |
| SPARE | Installed and tested, nothing connected yet |

**Sheet: Panels**

| Patch panel summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Closet | Panel | Positions | Positions used | First drop | Last drop |
| MDF | PP-1 | 48 | 43 | M-001 | M-043 |
| IDF-A | PP-1 | 48 | 48 | A-001 | A-048 |
| IDF-A | PP-2 | 48 | 17 | A-049 | A-065 |
| IDF-B | PP-1 | 48 | 41 | B-001 | B-041 |

## CR-031\_WAN\_Circuit\_Record.pdf

[Open the file](inputs/CR-031_WAN_Circuit_Record.pdf) · PDF, 3 KB

```
WAN Circuit Record CR-031
Bottineau Press Company, Information Technology. Prepared by Stephen Duncan, December 8, 2026.
Fridley plant, 7640 Ashton Court NE, Fridley, MN 55432
Item
Primary
Secondary
Carrier
Mesabi Valley Fiber
Twin Ports Telecom
Service
Ethernet Private Line, point to point
Ethernet Private Line, point to point
Circuit number
MVF-EPL-204418
TPT-31-EL-0772
Order
MVF order 88213, signed 9/22/2026
TPT order 26-5519, signed 9/29/2026
Contracted rate
500 Mb/s, both directions
100 Mb/s, both directions
A end
Northeast plant MDF, NEM-MDF-CS01
Gi1/0/23
Northeast plant MDF, NEM-MDF-CS01
Gi2/0/23
Z end
Fridley MDF
Fridley MDF
Z end demarc
NID on telco backboard, customer port 1, label
MVF-204418
NID on telco backboard, customer port LAN1,
label TPT-0772
Handoff
1000BASE-T, RJ-45, autonegotiate
1000BASE-T, RJ-45, autonegotiate
Frames
Untagged. All customer VLANs and control
frames passed
Untagged. All customer VLANs and control
frames passed
Maximum frame
1,600 bytes
1,600 bytes
Over-rate traffic
Dropped by the carrier, no buffering
Dropped by the carrier, no buffering
Link loss forwarding
Not offered
Not offered
Carrier test
12/3/2026, RFC 2544 passed at 500 Mb/s, 1.1
ms round trip
12/7/2026, RFC 2544 passed at 100 Mb/s, 2.6
ms round trip
Carrier support
612-555-0171
218-555-0126
Both circuits are accepted and billing starts January 1, 2027. The secondary enters the building by the west
conduit and shares no fiber route with the primary. The patch cords from each NID to the core rack are in place
and labeled.
```

## NEM-2FL-AS04\_running-config.txt

[Open the file](inputs/NEM-2FL-AS04_running-config.txt) · text, 17 KB

```
NEM-2FL-AS04#show running-config
Building configuration...

Current configuration : 17119 bytes
!
! Last configuration change at 16:42:08 CST Tue Dec 1 2026 by ohunter-adm
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname NEM-2FL-AS04
!
logging buffered 64000 informational
no logging console
enable secret <<ENABLE-SECRET>>
!
aaa new-model
!
aaa group server tacacs+ BP-TAC
 server name NEM-TAC1
 server name NEM-TAC2
 ip tacacs source-interface Vlan10
!
aaa authentication login default group BP-TAC local
aaa authentication enable default group BP-TAC enable
aaa authorization exec default group BP-TAC local if-authenticated
aaa authorization commands 15 default group BP-TAC local if-authenticated
aaa accounting exec default start-stop group BP-TAC
aaa accounting commands 15 default start-stop group BP-TAC
aaa session-id common
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
no ip domain lookup
ip domain name bottineaupress.com
!
login on-failure log
vtp domain BOTTINEAU
vtp mode transparent
udld enable
lldp run
!
username localadmin privilege 15 secret <<LOCALADMIN-SECRET>>
!
switch 1 provision c9200l-48p-4x
!
ip dhcp snooping vlan 15,20,30,40,60,65
no ip dhcp snooping information option
ip dhcp snooping
!
spanning-tree mode rapid-pvst
spanning-tree loopguard default
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 61440
!
errdisable recovery cause bpduguard
errdisable recovery interval 600
!
vlan 10
 name MGMT
!
vlan 15
 name AP
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PREPRESS
!
vlan 50
 name PRODUCTION
!
vlan 60
 name WLAN-STAFF
!
vlan 65
 name HANDHELD
!
vlan 70
 name SECURITY
!
vlan 90
 name FACILITIES
!
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKED
!
interface Port-channel4
 description UPLINK NEM-MDF-CS01 Po4
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description 2-001 Estimating 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/2
 description 2-002 Estimating 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/3
 description 2-003 Estimating 3
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/4
 description 2-004 Estimating 4
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/5
 description 2-005 MFP-11 estimating copier
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/6
 description 2-006 Sales 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/7
 description 2-007 Sales 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/8
 description 2-009 Sales 4
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/9
 description 2-010 Customer service 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/10
 description 2-011 Customer service 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/11
 description 2-012 Customer service 3
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/12
 description 2-013 Customer service 4
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/13
 description 2-014 Conference 2A phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/14
 description 2-015 Conference 2A display
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/15
 description 2-016 DC-21 stair door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/16
 description 2-017 CAM-31 corridor 2
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/17
 description 2-018 Prepress 11
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/18
 description 2-019 Prepress 12
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/19
 description 2-020 Prepress 13
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/20
 description 2-021 Prepress 14
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/21
 description 2-022 RIP-11
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/22
 description 2-023 RIP-12
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/23
 description 2-024 PRF-11 proofer
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/24
 description 2-025 CTP-11 platesetter
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/25
 description 2-028 PRS-21 digital press console
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/26
 description 2-029 PRS-22 digital press DFE
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/27
 description 2-030 BND-21 slitter creaser
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/28
 description 2-031 TERM-21 digital press
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/29
 description 2-032 BAS-21 AHU-3
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/30
 description 2-033 DC-22 IDF door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/31
 description 2-034 Training room phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 30
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/32
 description 2-036 LBL-21 sample room
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/33
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/34
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/35
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/37
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/38
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/39
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/40
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/41
 description UPS IDF 2FL
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/42
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/43
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/44
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/45
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/46
 description 2-035 NEM-AP-23
 switchport trunk native vlan 15
 switchport trunk allowed vlan 15,60,65
 switchport mode trunk
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
!
interface GigabitEthernet1/0/47
 description 2-026 NEM-AP-22
 switchport trunk native vlan 15
 switchport trunk allowed vlan 15,60,65
 switchport mode trunk
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
!
interface GigabitEthernet1/0/48
 description 2-008 NEM-AP-21
 switchport trunk native vlan 15
 switchport trunk allowed vlan 15,60,65
 switchport mode trunk
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 100
!
interface TenGigabitEthernet1/1/1
 description UPLINK NEM-MDF-CS01 Te1/1/4
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet1/1/2
 description UPLINK NEM-MDF-CS01 Te2/1/4
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.20.0.14 255.255.255.0
!
ip default-gateway 10.20.0.1
!
ip ssh version 2
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-IN
 10 permit 10.20.0.0 0.0.0.255
 20 permit 10.20.2.64 0.0.0.31
 30 permit 10.20.14.0 0.0.0.255
 99 deny   any log
!
logging source-interface Vlan10
logging trap informational
logging host 10.20.14.30
!
snmp-server view BP-VIEW iso included
snmp-server group BP-NMS v3 priv read BP-VIEW
snmp-server trap-source Vlan10
snmp-server location Northeast, IDF 2FL
snmp-server contact Bottineau IT 612-555-0140
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps stack-member
snmp-server enable traps errdisable
snmp-server host 10.20.14.30 version 3 priv bpnms
!
tacacs server NEM-TAC1
 address ipv4 10.20.14.21
 key <<TACACS-KEY>>
 timeout 4
tacacs server NEM-TAC2
 address ipv4 10.20.14.22
 key <<TACACS-KEY>>
 timeout 4
!
banner login ^C
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 logging synchronous
 transport input ssh
!
ntp source Vlan10
ntp server 10.20.14.5 prefer
ntp server 10.20.14.6
!
end

NEM-2FL-AS04#
```

## NEM-MDF-CS01\_running-config\_excerpt.txt

[Open the file](inputs/NEM-MDF-CS01_running-config_excerpt.txt) · text, 9 KB

```
! NEM-MDF-CS01  C9300-24T stack of 2  IOS XE 17.12.4
! Export for Kessel-Lind, 4 Dec 2026, O. Hunter
! Trimmed: downlinks Po1-Po3 and Po5-Po6, ports Gi1/0/3-21 and Gi2/0/3-21, firewall ports.
! The two Fridley WAN ports were configured 3 Dec and are waiting on the far end.
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname NEM-MDF-CS01
!
logging buffered 64000 informational
no logging console
enable secret <<ENABLE-SECRET>>
!
aaa new-model
!
aaa group server tacacs+ BP-TAC
 server name NEM-TAC1
 server name NEM-TAC2
 ip tacacs source-interface Loopback0
!
aaa authentication login default group BP-TAC local
aaa authentication enable default group BP-TAC enable
aaa authorization exec default group BP-TAC local if-authenticated
aaa authorization commands 15 default group BP-TAC local if-authenticated
aaa accounting exec default start-stop group BP-TAC
aaa accounting commands 15 default start-stop group BP-TAC
aaa session-id common
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
no ip domain lookup
ip domain name bottineaupress.com
!
login on-failure log
vtp domain BOTTINEAU
vtp mode transparent
udld enable
lldp run
!
username localadmin privilege 15 secret <<LOCALADMIN-SECRET>>
!
ip routing
!
switch 1 provision c9300-24t
switch 2 provision c9300-24t
!
key chain OSPF-WAN
 key 1
  key-string <<OSPF-KEY>>
  cryptographic-algorithm hmac-sha-256
!
spanning-tree mode rapid-pvst
spanning-tree loopguard default
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
errdisable recovery cause bpduguard
errdisable recovery interval 600
!
vlan 10
 name MGMT
!
vlan 15
 name AP
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PREPRESS
!
vlan 50
 name PRODUCTION
!
vlan 60
 name WLAN-STAFF
!
vlan 65
 name HANDHELD
!
vlan 70
 name SECURITY
!
vlan 80
 name SERVERS
!
vlan 85
 name FW-INSIDE
!
vlan 90
 name FACILITIES
!
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKED
!
class-map match-any VOICE-EF
 match dscp ef
class-map match-any CALL-SIG
 match dscp cs3
 match dscp af31
!
policy-map WAN-QUEUE
 class VOICE-EF
  priority level 1 percent 20
 class CALL-SIG
  bandwidth remaining percent 5
 class class-default
  bandwidth remaining percent 95
policy-map WAN-SHAPE-PRI
 class class-default
  shape average 475000000
  service-policy WAN-QUEUE
policy-map WAN-SHAPE-SEC
 class class-default
  shape average 95000000
  service-policy WAN-QUEUE
!
interface Loopback0
 description ROUTER-ID / MGMT SOURCE
 ip address 10.20.15.1 255.255.255.255
!
interface Port-channel4
 description DOWNLINK NEM-2FL-AS04 Po4
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel11
 description SERVER NEM-NAS01
 switchport access vlan 80
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description SERVER NEM-NAS01 NIC1
 switchport access vlan 80
 switchport mode access
 switchport nonegotiate
 channel-group 11 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/23
 description WAN PRI MVF-EPL-204418 TO FRD-MDF-CS01 Gi1/0/24
 no switchport
 ip address 10.20.255.9 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf authentication key-chain OSPF-WAN
 ip ospf network point-to-point
 ip ospf bfd
 ip ospf cost 10
 bfd interval 300 min_rx 300 multiplier 3
 service-policy output WAN-SHAPE-PRI
!
interface GigabitEthernet1/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description DOWNLINK NEM-2FL-AS04 Te1/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
!
interface TenGigabitEthernet1/1/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/1
 description SERVER NEM-NAS01 NIC2
 switchport access vlan 80
 switchport mode access
 switchport nonegotiate
 channel-group 11 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/23
 description WAN SEC TPT-31-EL-0772 TO FRD-MDF-CS01 Gi2/0/24
 no switchport
 ip address 10.20.255.13 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf authentication key-chain OSPF-WAN
 ip ospf network point-to-point
 ip ospf bfd
 ip ospf cost 100
 bfd interval 300 min_rx 300 multiplier 3
 service-policy output WAN-SHAPE-SEC
!
interface GigabitEthernet2/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/4
 description DOWNLINK NEM-2FL-AS04 Te1/1/2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
!
interface TenGigabitEthernet2/1/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.20.0.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan15
 description AP
 ip address 10.20.1.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan20
 description OFFICE
 ip address 10.20.2.1 255.255.254.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan30
 description VOICE
 ip address 10.20.4.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan40
 description PREPRESS
 ip address 10.20.5.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan50
 description PRODUCTION
 ip address 10.20.6.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan60
 description WLAN-STAFF
 ip address 10.20.10.1 255.255.254.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan65
 description HANDHELD
 ip address 10.20.12.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan70
 description SECURITY
 ip address 10.20.8.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan80
 description SERVERS
 ip address 10.20.14.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan85
 description FW-INSIDE
 ip address 10.20.13.1 255.255.255.248
 no ip redirects
 no ip proxy-arp
!
interface Vlan90
 description FACILITIES
 ip address 10.20.9.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
router ospf 1
 router-id 10.20.15.1
 auto-cost reference-bandwidth 100000
 passive-interface default
 no passive-interface GigabitEthernet1/0/23
 no passive-interface GigabitEthernet2/0/23
 network 10.20.0.0 0.0.15.255 area 0
 network 10.20.255.0 0.0.0.255 area 0
 default-information originate
!
ip route 0.0.0.0 0.0.0.0 10.20.13.2 name FW-INSIDE
!
ip ssh version 2
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-IN
 10 permit 10.20.0.0 0.0.0.255
 20 permit 10.20.2.64 0.0.0.31
 30 permit 10.20.14.0 0.0.0.255
 99 deny   any log
!
logging source-interface Loopback0
logging trap informational
logging host 10.20.14.30
!
snmp-server view BP-VIEW iso included
snmp-server group BP-NMS v3 priv read BP-VIEW
snmp-server trap-source Loopback0
snmp-server location Northeast, MDF
snmp-server contact Bottineau IT 612-555-0140
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps stack-member
snmp-server enable traps errdisable
snmp-server host 10.20.14.30 version 3 priv bpnms
!
tacacs server NEM-TAC1
 address ipv4 10.20.14.21
 key <<TACACS-KEY>>
 timeout 4
tacacs server NEM-TAC2
 address ipv4 10.20.14.22
 key <<TACACS-KEY>>
 timeout 4
!
banner login ^C
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 logging synchronous
 transport input ssh
!
ntp source Loopback0
ntp server 10.20.14.5 prefer
ntp server 10.20.14.6
!
end
```

## NS-07\_Site\_Network\_Standard\_Rev4.pdf

[Open the file](inputs/NS-07_Site_Network_Standard_Rev4.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Bottineau Press Company   NS-07 Site Network Standard   Rev 4
Page 1
NS-07 Site Network Standard
Bottineau Press Company, Information Technology. Revision 4, effective March 3, 2025. Owner: Opal Hunter,
Director of IT.
1. Use
This standard applies to the wired network at every Bottineau Press site. Where an approved design basis for a
site is more specific, the design basis governs.
2. Names and descriptions
Switches are named SITE-CLOSET-ROLEnn. Site codes are NEM (Northeast Minneapolis) and FRD (Fridley).
The closet code has no hyphen, so IDF-A is written IDFA. CS is a core switch and AS is an access switch.
Every port has a description. Access ports carry the drop number, a space, then the device name from the drop
schedule (2-001 Estimating 1). Devices with no drop carry the device name. Uplinks, downlinks and WAN
ports name the far device and far port. Unused ports say UNUSED.
3. VLANs
VLAN numbers and names are the same at all sites. A site creates only the VLANs it uses. An access switch
creates only those used in its own closet, plus 998 and 999.
VLAN
Name
Use
10
MGMT
Switch management, UPS cards
15
AP
Access point management
20
OFFICE
PCs, copiers, terminals, label printers
30
VOICE
IP phones
40
PREPRESS
Prepress workstations, RIPs, platesetters, proofers, prepress storage
50
PRODUCTION
Press, bindery and mailing equipment
60
WLAN-STAFF
Staff wireless
65
HANDHELD
Warehouse and bindery scanners
70
SECURITY
Cameras, door controllers, recorders
80
SERVERS
Northeast only
85
FW-INSIDE
Northeast only
90
FACILITIES
Building automation, meters, compressors
998
NATIVE-UNUSED
Native VLAN on switch-to-switch trunks. No SVI
999
PARKED
Unused ports. No SVI
4. Addresses
The gateway is the first address in each subnet and sits on the core switch. Access switches use 10 plus the
switch number as the host part in VLAN 10 (AS04 is .14). Fixed addresses below are given out in drop order,
taking closets in the order MDF, IDF-A, IDF-B, with no gaps.
VLAN
Device
Fixed addresses start at
40
RIPs, platesetters and other plate equipment, proofers (one run)
.21
50
Press, bindery and mailing equipment (one run)
.21
70
Door controllers
.51

--- page 2 of 4 ---
Bottineau Press Company   NS-07 Site Network Standard   Rev 4
Page 2
VLAN
Device
Fixed addresses start at
70
Cameras
.101
90
Building automation
.21
Servers, recorders and UPS cards have their addresses set in the site design basis. Everything else uses DHCP
from the two servers at Northeast, relayed by the core. VLANs 10, 50, 70 and 90 have no DHCP scope and no
helper address.
5. Port profiles
Profile
Mode
VLANs
Drop schedule types
A1 User
Access
20, voice 30
PC+PHONE, PHONE
A2 Office device
Access
20
OFFICE DEV, SFDC TERM, LABEL
PRT
A3 Prepress user
Access
40, voice 30
PREPRESS WS
A4 Prepress device
Access
40
RIP, CTP, PROOFER
A5 Production
Access
50
PRESS EQ, MAIL EQ
A6 Security
Access
70
CAMERA, DOOR CTRL
A7 Facilities
Access
90
BAS
A8 Management
Access
10
UPS card
T1 Access point
Trunk
Native 15, allowed 15, 60, 65
AP
X0 Unused
Access, shut down
999
None
NEM-2FL-AS04 is the reference build for all ten profiles. It shows the portfast, BPDU guard, storm control and
DHCP snooping settings we expect. If the drop schedule gives a fixed speed and duplex for a device, the switch
port is set to match. All other copper ports autonegotiate.
DHCP snooping runs on access switches only, for the DHCP VLANs present on that switch. Uplinks are trusted.
6. Port assignment
Access points are patched from port 48 downward in drop order. In a two-member stack they alternate, starting
with member 1: 1/0/48, 2/0/48, 1/0/47, 2/0/47 and so on.
All other connected drops are patched in drop order from port 1 upward, without gaps. Ports 1 to 40 of
member 1 are filled first, then member 2 from port 1.
The UPS card in each closet goes to port 41 of member 1 on that closet's access switch. SPARE drops are not
patched and get no switch port. All remaining ports are profile X0.
7. Trunks, uplinks and spanning tree
Each access switch has two 10 Gb/s uplinks in one LACP port-channel (mode active), one to each core
member. The port-channel number at both ends is the access switch number. On core members 1 and 2 the
uplink lands on TenGigabit port 1/1/n and 2/1/n, where n is the access switch number.
A single access switch uses Te1/1/1 to core member 1 and Te1/1/2 to core member 2. A two-member stack
uses Te1/1/1 to core member 1 and Te2/1/1 to core member 2.
Switch-to-switch trunks use native VLAN 998 and allow only VLANs in use on that access switch, including
VLAN 10. VLAN 998 is not in the allowed list. Both ends carry the same list.
Rapid PVST+ everywhere. The core has priority 4096 for all VLANs and access switches have 61440.

--- page 3 of 4 ---
Bottineau Press Company   NS-07 Site Network Standard   Rev 4
Page 3
8. Common services
Service
Setting at every site
DHCP
10.20.14.11, 10.20.14.12
TACACS+
10.20.14.21, 10.20.14.22, local account as fallback
NTP
10.20.14.5 (preferred), 10.20.14.6. US Central time
Syslog and SNMPv3 traps
10.20.14.30
Management access
SSH only, limited by list MGMT-IN, which is identical at every site
Source interface
Loopback0 on the core, Vlan10 on access switches
SNMP location
Site name, closet (Northeast, IDF 2FL)
9. WAN ports and routing
Sites join Northeast over carrier Ethernet with OSPF area 0. Only WAN ports form neighbors. Both ends of a
circuit use the same cost, authentication, network type and BFD timers. Sites take the default route from
Northeast. The site loopback is the router ID.
Outbound traffic is shaped to 95 percent of the contracted rate, with priority queuing for voice inside the shaper.
10. PoE planning
PoE load is planned per switch member and may not exceed 80 percent of the power supply's PoE budget. A
C9200L-48P with its standard supply has 740 W. Planning values are:
Device
Watts per port
IP phone, any type
8
Camera
13
Door controller
25
Access point
30
11. Secrets and bench work
Configuration files never hold real secrets. Use these tokens, which our staff replace at load:
<<ENABLE-SECRET>>, <<LOCALADMIN-SECRET>>, <<TACACS-KEY>>, <<OSPF-KEY>>.
Our staff set the following on the bench before loading, so they are left out of the files: software image, license,
stack numbering and priority, SSH keys, and the SNMPv3 user.
12. Site specification package
Configuration files. One plain-text file per switch or stack, named hostname.txt. Each is a complete
configuration for a factory-reset switch and lists every installed port, used or not.
Port and address schedule. One Excel workbook with these sheets:
Sheet
Content
Ports
One row for every installed port on every switch, used or not: switch, port, drop, patch panel and panel
position, room, device, profile, access or native VLAN, voice VLAN, allowed VLANs, speed and duplex,
PoE watts, description
Addresses
Every fixed address at the site with device, VLAN, mask, gateway, switch and port. Includes switches,
gateways, loopback and WAN links

--- page 4 of 4 ---
Bottineau Press Company   NS-07 Site Network Standard   Rev 4
Page 4
Sheet
Content
VLANs
VLAN, name, subnet, gateway, DHCP range, and the switches that carry it
Links and PoE
Every switch-to-switch and WAN link with both end ports, port-channel, medium, optic and fiber
strands. PoE load per switch member against the limit
Network diagram. One sheet, 11 x 17 landscape, PDF. It shows every switch with hostname, model, closet and
management address; every uplink with both port numbers, port-channel and medium; the WAN circuits with
circuit number, rate, ports and addresses; core-connected servers; the VLANs carried to each closet; and
access point and drop counts by closet. Include a title block and legend.
```

## T-601\_Backbone\_Plan\_and\_Fiber\_Schedule.pdf

[Open the file](inputs/T-601_Backbone_Plan_and_Fiber_Schedule.pdf) · PDF, 5 KB

```
310
WAREHOUSE
312
WEST DOCK
311
SHIPPING OFFICE
302
POSTAL VERIFICATION
301
MAILING OFFICE
300
MAILING FLOOR
101
RECEPTION
102
PLANT MGR
103
OFFICE
104
OFFICE
105
OPEN OFFICE
106
CONF
107
BREAK
110
PREPRESS
111
PLATE RM
112
COLOR VIEW
115
ELEC
108  CORRIDOR
200
PRESS HALL
STORAGE (NO DROPS)
210
BINDERY
201
PRESS SUPV
211
BIND SUPV
214
EAST DOCK
213
MECH
202
INK ROOM
203
QC LAB
212
MAINT. SHOP
MDF
116
IDF-A
215
IDF-B
313
FB-1
EQUIPMENT AISLE (NO DROPS)
FB-2
FIRST FLOOR BACKBONE PLAN
SCALE: 1 IN = 41 FT (APPROX).  FIBER IN CABLE TRAY AT 18 FT, SLEEVED AT RATED WALLS.
N
FIBER BACKBONE SCHEDULE
CABLE
FROM
TO
TYPE
LENGTH
MAX LOSS 850 nm
FB-1
MDF, panel FP-1, ports 1-6
IDF-A, panel FP-A, ports 1-6
12-strand OM4
148 ft
1.1 dB
FB-2
MDF, panel FP-1, ports 7-12
IDF-B, panel FP-B, ports 1-6
12-strand OM4
236 ft
1.2 dB
STRAND ASSIGNMENT (BOTH CABLES)
STRANDS
DUPLEX PORT
USE
1-2
1st pair of the cable
10G uplink to core member 1
3-4
2nd pair of the cable
10G uplink to core member 2
5-12
3rd to 6th pair
Dark, capped
NOTES
1. Panels are duplex LC. Each port is two strands.
2. Polarity A-B, verified at test 12/4/2026.
3. FRD-MDF-AS01 is in the core rack and connects with twinax, not fiber.
4. Carrier NIDs are on the telco backboard in the MDF, north wall.
5. One 2-post rack per closet, plus one 4-post server rack in the MDF.
LEGEND
FB-1, MDF to IDF-A
FB-2, MDF to IDF-B
Telecommunications room
KESSEL-LIND
ELECTRIC COMPANY
Technology Systems
2915 Quarry Street NE
Minneapolis, MN 55413
BOTTINEAU PRESS
FRIDLEY PLANT
7640 Ashton Court NE
Fridley, MN 55432
REVISIONS
0   10/02/26   Issued for construction
1   11/06/26   IDF-B moved to 313
2   12/08/26   As-built
JOB
26-0417
DRAWN
R. Day
CHECKED
W. Ruiz
DATE
12/08/2026
SCALE
As noted
BACKBONE PLAN AND
FIBER SCHEDULE
T-601
```
