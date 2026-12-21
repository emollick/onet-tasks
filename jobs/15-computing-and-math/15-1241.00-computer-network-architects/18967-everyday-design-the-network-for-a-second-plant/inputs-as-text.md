# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BrandtKeller\_network\_requirements\_SCHL-P2.pdf

[Open the file](inputs/BrandtKeller_network_requirements_SCHL-P2.pdf) · PDF, 4 KB

```
Brandt & Keller Laundry Systems   |   26-0417-E-12 rev B   |   Page 1
Brandt & Keller Laundry Systems
Customer network requirements
Project 26-0417, Sugar Creek Healthcare Linen, Plant 2, Charlotte NC
Document 26-0417-E-12, revision B, June 2, 2026
1. Equipment with an Ethernet connection
Equipment
PLC
Operator
panel
Remote I/O,
machine controller
Total
Tunnel washers 1 and 2, with presses and shuttles
2
4
10
16
Dryers 1 to 10
0
2
10
12
Soiled rail and sort stations
2
3
4
9
Clean rail
2
2
4
8
Ironer lines 1 to 4, with feeders and folders
4
4
8
16
Small-piece folders 1 to 6
0
0
6
6
Chemical dosing
1
1
0
2
Line server (rack mounted in MDF, 2 x 1 Gb, one
address)
1
Total addresses, day one
11
16
42
70
2. What the network has to provide
• One layer 2 segment for everything in the table, on both sides of the barrier wall. The rail and dosing
controllers exchange I/O data directly with the washers, and that traffic does not pass through a router.
• IGMP snooping on that segment with an active querier. The I/O data is multicast.
• One wired 100/1000 Mb port per device. No wireless on the control segment.
• Round trip between any two controllers under 5 ms, with no more than three switches in the path.
• An interruption of more than 2 seconds on the segment stops the line and calls for a manual restart.
3. Addressing
All devices are statically addressed by our commissioning team. Please reserve 80 consecutive addresses
for us in the control subnet, starting at host 21 (for example x.x.x.21 to x.x.x.100). We need the subnet,
mask and gateway before panel build starts on July 13. Any private range is acceptable.
4. Traffic to other systems
Only the line server talks outside the segment. It writes production counts to the customer's linen tracking
database, about 2 Mbps at peak. If that connection is lost the line keeps running and the server stores
counts for up to 72 hours.
5. Contact
William Kelly, Controls Project Engineer, w.kelly@brandtkeller.com
```

## NET-02\_Site\_Network\_Design\_Standard\_rev4.docx

[Open the file](inputs/NET-02_Site_Network_Design_Standard_rev4.docx) · Word document, 39 KB

Applies to plants and any other site with more than one wiring closet. Depots follow NET-03. Owner: Andrea Washington, IT Infrastructure.

#### 1. Site topology

- Plants are built as a collapsed core in the MDF with one access stack in each closet, including one in the MDF for nearby drops.

- The core is two switches run as one logical switch. The WAN edge is two firewalls run active/standby.

- Every access stack has two 10 Gb fiber uplinks in one LACP bundle, one to each core switch, from different stack members.

- Each firewall has two 10 Gb links in one LACP bundle, one to each core switch.

- Access stacks are layer 2 only. Spanning tree root is the core.

| **Role** | **Standard model**                         | **Ports we use**                                  |
|----------|--------------------------------------------|---------------------------------------------------|
| Core     | Cisco C9500-24Y4C, pair, StackWise Virtual | 24 x 1/10/25G SFP28; 100G ports for the pair link |
| Access   | Cisco C9200L-48P-4X, stacked               | 48 x 1G PoE+, 740 W PoE per switch; 4 x 10G SFP+  |
| WAN edge | FortiGate 120G, HA pair                    | 10G SFP+ to core; dedicated HA links              |

#### 2. Closets and cabling

- Cat 6A, with no channel over 295 ft from rack to device.

- Estimate route length as the east-west distance plus the north-south distance from the rack to the device, because tray and hooks follow the column lines. Add 40 ft for the rise, the drop and service loops.

- Each drop goes to the closet with the shortest route. Open only the closets needed to keep every drop inside the limit.

- Each closet in use has a UPS with a management card, which takes one port.

- Size each access stack for the ports in use on day one plus 20 percent, rounded up to whole switches.

- Plan PoE at 30 W for an access point, RFID reader or door controller, 15 W for a camera, time clock or conference system, and 8 W for a phone. Stay under 80 percent of the stack total.

- Backbone is one 12-strand OS2 single-mode cable from the MDF to each closet. Uplinks run 10GBASE-LR.

#### 3. VLANs

VLAN numbers are the same at every plant. Use all of them at a new plant.

| **VLAN** | **Name**   | **What goes in it**                                                                                       | **Gateway** |
|----------|------------|-----------------------------------------------------------------------------------------------------------|-------------|
| 10       | MGMT       | Switch, firewall and UPS management addresses; access points                                              | Core        |
| 20       | STAFF      | PCs, kiosks, copiers, conference systems, staff laptops (SCL-Staff)                                       | Core        |
| 30       | VOICE      | Phones. Service is hosted, reached over the internet                                                      | Core        |
| 40       | CONTROLS   | Laundry line controllers, operator panels, remote I/O, line server, controls engineering station          | Firewall    |
| 50       | FLOOR      | Scanners, tablets and route handhelds (SCL-Scan); RFID readers, label printers, scales, display boards    | Core        |
| 60       | FACILITIES | Cameras and recorder, door controllers, time clocks, building automation                                  | Core        |
| 80       | GUEST      | Visitor and personal devices (SCL-Guest)                                                                  | Firewall    |
| 900      | TRANSIT    | Core to firewall routed link                                                                              | Both        |
| 901-903  | WAN        | One per circuit, layer 2 only, no address on the core. Carries a single carrier handoff to both firewalls | None        |

Access points bridge each SSID to its VLAN at the access switch. AP ports are trunks with VLAN 10 untagged.

#### 4. Addressing

- Each plant gets one /20 from 10.60.0.0/16: the lowest /20, on a /20 boundary, with nothing in use, held or reserved inside it.

- Subnet size: take the day-one addresses (wired plus wireless), multiply by 1.5 and round up, add 5, and use the smallest subnet whose usable addresses cover that. Nothing smaller than a /27.

- For VLAN 10 count one address for each access point, access stack and UPS card, one for the core and two for the firewalls.

- The last /24 of the site block is kept for site infrastructure. VLAN 900 is a /29 from it.

- Keep the subnets together so the rest of the block stays in large free pieces.

- The gateway is the first usable address. DHCP comes from the colo servers by relay, except VLAN 40, which is static.

- Loopbacks and WAN /31s come from 10.60.252.0/24 and 10.60.253.0/24. Take the next free address or pair. The core pair counts as one device, and so does the firewall pair.

#### 5. Routing and WAN

- Inside a site: OSPF area 0 between core and firewall over VLAN 900. The firewall originates the default route.

- Between sites: eBGP from the site firewall to the colo firewall, with BFD. All sites home to the colo, and plant-to-plant traffic passes through it.

- Plants have a private line to the colo, plus an IPsec tunnel to the colo over each internet circuit.

- Each plant advertises its /20 and its loopbacks, nothing longer.

- Plant order of preference for colo traffic: private line, tunnel over dedicated internet, tunnel over broadband.

- Internet traffic leaves locally.

| **Site** | **AS number**                     |
|----------|-----------------------------------|
| Colo     | 65001                             |
| Plants   | 65010 upward, in order of opening |
| Depots   | 65021 to 65039                    |

#### 6. Names and drawings

- Devices: site, role, closet, number. Examples: P1-CORE-MDF-01, P1-ACC-TR1-01, P1-FW-MDF-02. Plant 2 is P2.

- Drawings are 11x17 with a title block: site, drawing title, number (P2-N-101, P2-N-102 and so on), revision, date, drawn by.

- Label every link with both ports or the bundle number, speed and media. Label every subnet with VLAN, name, prefix and gateway.

## P2\_circuits\_confirmed.eml

[Open the file](inputs/P2_circuits_confirmed.eml) · email, 2 KB

```
From: Luis Chapman <lchapman@sugarcreekhl.com>
To: Andrea Washington <awashington@sugarcreekhl.com>
Cc: Ryan Hart <rhart@sugarcreekhl.com>
Date: Mon, 08 Jun 2026 14:22:10 -0400
Subject: Plant 2 circuits - confirmed orders

Andrea,

All three Plant 2 circuits are confirmed. Details below, straight off the orders. Everything is handed off in the MDF (room 109).

1. Catawba Lightwave, order CL-260418-01
   Ethernet Private Line, 1 Gbps, Plant 2 to our colo cage (cage 14, panel B, port 7)
   Circuit ID 40/KQGN/118204/CLW
   Handoff: one port, single-mode LC, 1000BASE-LX, untagged, MTU 1600
   Due August 21

2. Catawba Lightwave, order CL-260418-02
   Dedicated internet, 500/500 Mbps
   Circuit ID 40/KRGN/118205/CLW
   Handoff: one port, single-mode LC, 1000BASE-LX
   Static block 198.51.100.48/29, carrier gateway 198.51.100.49
   Due August 21

3. Uptown Business Broadband, account 8814-20937
   Cable internet, 500/35 Mbps
   Handoff: one port on their modem, RJ45 1000BASE-T
   Static 203.0.113.116/30, carrier gateway 203.0.113.117
   Due September 4

Circuits 1 and 2 come in on the same Catawba fiber through the south conduit. Uptown comes in on coax from the pole at column line 11, separate route and separate carrier office.

Cage 14 already has the cross connect and a free port on the firewall switch for circuit 1, so nothing more is needed at the colo end besides config.

Luis Chapman
Telecom and Facilities Services
Sugar Creek Healthcare Linen
```

## P2\_endpoint\_schedule\_revD.xlsx

[Open the file](inputs/P2_endpoint_schedule_revD.xlsx) · Excel workbook, 15 KB

**Sheet: Wired**

| Plant 2 endpoint schedule: wired devices |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev D, June 5, 2026. R. Hart. Grid is the nearest column intersection on T-101. Day-one equipment, agreed with L. Day and Brandt &amp; Keller. |   |   |   |   |   |   |   |
| Line | Room | Room name | Grid | Code | Device | Qty | Notes |
| W001 | 101 | Soiled Dock Office | B-1 | DESK | Desk: PC daisy-chained through phone | 2 |   |
| W002 | 101 | Soiled Dock Office | B-1 | LBL | Label printer | 1 |   |
| W003 | 101 | Soiled Dock Office | B-2 | CLOCK | Time clock | 1 | Soiled side crew |
| W004 | 102 | Maintenance Shop | B-3 | DESK | Desk: PC daisy-chained through phone | 3 | Lars + 2 planners |
| W005 | 102 | Maintenance Shop | B-3 | ENG | Controls engineering station | 1 | Shop bench |
| W006 | 102 | Maintenance Shop | A-4 | PC | Fixed PC or kiosk, no phone | 2 | Work order kiosks |
| W007 | 102 | Maintenance Shop | B-4 | PHONE | Wall phone | 1 |   |
| W008 | 102 | Maintenance Shop | B-4 | AP | Wireless access point, ceiling | 1 |   |
| W009 | 103 | Parts | B-5 | PC | Fixed PC or kiosk, no phone | 1 | Parts window |
| W010 | 103 | Parts | B-5 | LBL | Label printer | 1 | Bin labels |
| W011 | 104 | Reception | A-6 | DESK | Desk: PC daisy-chained through phone | 1 |   |
| W012 | 104 | Reception | A-6 | DOOR | Door controller | 1 | Front entry |
| W013 | 104 | Reception | A-6 | CAM | IP camera | 1 | Lobby |
| W014 | 105 | Open Office | A-7 | DESK | Desk: PC daisy-chained through phone | 6 | Customer service |
| W015 | 105 | Open Office | B-8 | DESK | Desk: PC daisy-chained through phone | 5 | Routing + accounting |
| W016 | 105 | Open Office | B-7 | MFP | Copier/printer | 1 |   |
| W017 | 105 | Open Office | B-8 | AP | Wireless access point, ceiling | 1 |   |
| W018 | 106 | GM | B-6 | DESK | Desk: PC daisy-chained through phone | 1 |   |
| W019 | 107 | HR | B-6 | DESK | Desk: PC daisy-chained through phone | 1 |   |
| W020 | 107 | HR | B-6 | MFP | Copier/printer | 1 | HR only |
| W021 | 108 | Prod Mgr | B-7 | DESK | Desk: PC daisy-chained through phone | 1 |   |
| W022 | 110 | Conf | B-7 | CONF | Conference room system | 1 |   |
| W023 | 110 | Conf | C-7 | AP | Wireless access point, ceiling | 1 |   |
| W024 | 109 | MDF | C-9 | NVR | Camera recorder, rack mounted | 1 |   |
| W025 | 109 | MDF | C-9 | LSRV | Line server, rack mounted | 1 | By B&amp;K, see their sheet |
| W026 | 109 | MDF | C-9 | DOOR | Door controller | 1 | MDF door |
| W027 | 111 | Training | B-10 | CONF | Conference room system | 1 |   |
| W028 | 111 | Training | B-10 | PC | Fixed PC or kiosk, no phone | 1 | Instructor PC |
| W029 | 111 | Training | B-10 | AP | Wireless access point, ceiling | 1 |   |
| W030 | 112 | Break Room | B-11 | AP | Wireless access point, ceiling | 1 |   |
| W031 | 112 | Break Room | B-12 | AP | Wireless access point, ceiling | 1 |   |
| W032 | 112 | Break Room | B-12 | CLOCK | Time clock | 2 | Main clocks |
| W033 | 112 | Break Room | B-11 | BOARD | Production display board | 1 |   |
| W034 | 112 | Break Room | B-12 | PHONE | Wall phone | 1 |   |
| W035 | 113 | Lockers / RR | B-13 | DOOR | Door controller | 1 | Employee entry |
| W036 | 113 | Lockers / RR | A-13 | CAM | IP camera | 1 | Employee entry |
| W037 | 114 | Dispatch | B-14 | DESK | Desk: PC daisy-chained through phone | 4 | Dispatch |
| W038 | 114 | Dispatch | B-14 | MFP | Copier/printer | 1 |   |
| W039 | 114 | Dispatch | B-15 | LBL | Label printer | 2 | Route manifests |
| W040 | 114 | Dispatch | B-14 | AP | Wireless access point, ceiling | 1 |   |
| W041 | 114 | Dispatch | A-14 | DOOR | Door controller | 1 | Driver entry |
| W042 | 114 | Dispatch | B-15 | BOARD | Production display board | 1 | Route board |
| W043 | 120 | Soiled Dock | D-1 | RFID | RFID portal reader | 1 | Dock door portal |
| W044 | 120 | Soiled Dock | F-1 | RFID | RFID portal reader | 1 | Dock door portal |
| W045 | 120 | Soiled Dock | H-1 | RFID | RFID portal reader | 1 | Dock door portal |
| W046 | 120 | Soiled Dock | E-2 | AP | Wireless access point, ceiling | 1 |   |
| W047 | 120 | Soiled Dock | H-2 | AP | Wireless access point, ceiling | 1 |   |
| W048 | 120 | Soiled Dock | E-1 | CAM | IP camera | 1 |   |
| W049 | 120 | Soiled Dock | G-1 | CAM | IP camera | 1 |   |
| W050 | 120 | Soiled Dock | F-2 | SCALE | Cart scale indicator | 2 |   |
| W051 | 120 | Soiled Dock | D-1 | DOOR | Door controller | 1 | Soiled dock |
| W052 | 120 | Soiled Dock | F-2 | PHONE | Wall phone | 1 |   |
| W053 | 120 | Soiled Dock | E-2 | DESK | Desk: PC daisy-chained through phone | 1 | Receiving stand |
| W054 | 121 | Soiled Sort | F-3 | PLC | Line controller (PLC) | 1 | Soiled rail A |
| W055 | 121 | Soiled Sort | F-4 | PLC | Line controller (PLC) | 1 | Soiled rail B |
| W056 | 121 | Soiled Sort | E-4 | HMI | Operator panel | 2 | Sort stations |
| W057 | 121 | Soiled Sort | G-4 | HMI | Operator panel | 1 | Sort stations |

… (113 more rows in the original file)

**Sheet: Wireless**

| Plant 2 endpoint schedule: wireless clients |   |   |   |   |
|---|---|---|---|---|
| Rev D, June 5, 2026. Highest number on the air at one time. |   |   |   |   |
| Device group | Count | SSID | Source | Notes |
| Office and supervisor laptops | 22 | SCL-Staff | Andrea | Assigned laptops, all shifts |
| Handheld scanners | 70 | SCL-Scan | Ryan | Two shifts, counted as units not users |
| Route driver handhelds | 34 | SCL-Scan | Luis | On charge and syncing at Plant 2 overnight |
| Tugger and supervisor tablets | 12 | SCL-Scan | Ryan |   |
| Visitors and employee phones | 210 | SCL-Guest | Ryan | Highest count expected, at shift change |

**Sheet: Codes**

| Device codes |   |   |   |
|---|---|---|---|
| Ports = switch ports needed for each unit. |   |   |   |
| Code | Device | Ports each | PoE |
| DESK | Desk: PC daisy-chained through phone | 1 | Y |
| PC | Fixed PC or kiosk, no phone | 1 | N |
| PHONE | Wall phone | 1 | Y |
| MFP | Copier/printer | 1 | N |
| CONF | Conference room system | 1 | Y |
| AP | Wireless access point, ceiling | 1 | Y |
| CAM | IP camera | 1 | Y |
| NVR | Camera recorder, rack mounted | 2 | N |
| DOOR | Door controller | 1 | Y |
| CLOCK | Time clock | 1 | Y |
| BAS | Building automation panel | 1 | N |
| RFID | RFID portal reader | 1 | Y |
| LBL | Label printer | 1 | N |
| SCALE | Cart scale indicator | 1 | N |
| BOARD | Production display board | 1 | N |
| PLC | Line controller (PLC) | 1 | N |
| HMI | Operator panel | 1 | N |
| RIO | Remote I/O or machine controller | 1 | N |
| LSRV | Line server, rack mounted | 2 | N |
| ENG | Controls engineering station | 1 | N |
| DESK: one drop and one port. The phone and the PC each take an address. |   |   |   |
| AP positions are from the May 20 predictive survey (R. Hart has the report). 22 total. |   |   |   |

## P2\_floor\_plan\_T-101.dxf

[Open the file](inputs/P2_floor_plan_T-101.dxf) · CAD drawing (DXF), 64 KB

```
Drawing with 192 objects on the layers 0, Defpoints, A-GRID, A-WALL, A-BARRIER, A-ROOM-TEXT, T-ROOM, T-RACK, E-EQUIP, A-DOOR, T-ENTRANCE
Text in the drawing:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
A
B
C
D
E
F
G
H
I
SOILED DOCK OFFICE
101
MAINTENANCE SHOP
102
PARTS
103
RECEPTION
104
OPEN OFFICE
105
GM
106
HR
107
PROD MGR
108
CONF
110
MDF
109
TRAINING
111
BREAK ROOM
112
LOCKERS / RR
113
DISPATCH
114
SOILED DOCK
120
SOILED SORT
121
WASH AISLE
130
CHEMICAL
131
BOILER / COMPRESSOR
132
DRYERS
140
FINISHING
150
PACKOUT AND CART STAGING
160
CLEAN DOCK
170
TR-1
TR-2
TR-3
TUNNEL WASHER 1
TUNNEL WASHER 2
IRONER 1
IRONER 2
IRONER 3
IRONER 4
FIBER ENTRANCE
COAX ENTRANCE
```

## P2\_floor\_plan\_T-101.pdf

[Open the file](inputs/P2_floor_plan_T-101.pdf) · PDF, 7 KB

```
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
A
B
C
D
E
F
G
H
I
TUNNEL WASHER 1
TUNNEL WASHER 2
IRONER 1
IRONER 2
IRONER 3
IRONER 4
DRYERS 1-10
SMALL-PIECE FOLDERS 1-6
SOILED
DOCK OFF.
101
MAINTENANCE
SHOP
102
PARTS
103
RECEPTION
104
OPEN OFFICE
105
GM
106
HR
107
PROD
MGR
108
CONF
110
TRAINING
111
BREAK
ROOM
112
LOCKERS
/ RR
113
DISPATCH
114
SOILED
DOCK
120
SOILED SORT
121
WASH AISLE
130
CHEMICAL
131
BOILER /
COMPRESSOR
132
DRYERS
140
FINISHING
150
PACKOUT AND
CART STAGING
160
CLEAN
DOCK
170
TR-1
TR-2
TR-3
MDF 109
FIBER ENTRANCE, SOUTH CONDUIT
COAX ENTRANCE, POLE AT LINE 11
NOTES
1. COLUMN GRID IS 30 FT EACH WAY. COLUMN 1 / ROW A IS THE SOUTHWEST CORNER OF THE BUILDING.
2. MDF (109) IS FIXED: BOTH CARRIER ENTRANCES TERMINATE THERE. TR-1, TR-2 AND TR-3 ARE HELD FOR IT; FINAL NEED TO BE CONFIRMED.
3. RACK POSITIONS BELOW ARE TO CENTER OF RACK (BOX WITH X), MEASURED FROM COLUMN 1 AND ROW A.
4. OVERHEAD CABLE TRAY AND J-HOOK ROUTES FOLLOW THE COLUMN LINES. TRAY ELEVATION 18 FT AFF IN PRODUCTION.
5. WALL ON LINE 5 NORTH OF ROW C IS THE SOILED/CLEAN BARRIER WALL. SEAL ALL PENETRATIONS.
RACK POSITIONS
ROOM
EAST OF COL 1
NORTH OF ROW A
MDF
242 FT
50 FT
TR-1
65 FT
185 FT
TR-2
215 FT
235 FT
TR-3
365 FT
185 FT
SUGAR CREEK HEALTHCARE LINEN - PLANT 2
7310 Shopton Road West, Charlotte, NC
T-101  FLOOR PLAN, TELECOM ROOMS
Scale 1" = 30'-0" at 11x17     Issue 3     May 29, 2026     Job 2533
Tryon Street Design Group, Architects
N
```

## WAN-N-100\_current\_WAN.pdf

[Open the file](inputs/WAN-N-100_current_WAN.pdf) · PDF, 4 KB

```
PLANT 1 / HQ   10.60.0.0/20   AS 65010
COLO, CAGE 14   10.60.16.0/22   AS 65001
VLAN 900
10.60.15.0/29
VLAN 900
10.60.19.0/29
P1-CORE
C9500 pair, SVL
Lo 10.60.252.3
COLO-CORE
Lo 10.60.252.1
Private line 1 Gbps, primary
10.60.253.0/31
P1-FW
HA pair, active/standby
Lo 10.60.252.4
COLO-FW
HA pair, active/standby
Lo 10.60.252.2
INTERNET
Dedicated internet 500 Mbps
Broadband 500/35 Mbps
Dedicated internet 1 Gbps
IPsec over dedicated internet, 10.60.253.2/31, 2nd choice
IPsec over broadband, 10.60.253.4/31, 3rd choice
COLUMBIA SC DEPOT
10.60.24.0/23   AS 65021   Lo 10.60.252.5
Tunnels to colo: 10.60.253.6/31 broadband,
10.60.253.8/31 LTE
GREENSBORO DEPOT
10.60.26.0/23   AS 65022   Lo 10.60.252.6
Tunnels to colo: 10.60.253.10/31 broadband,
10.60.253.12/31 LTE
ASHEVILLE DEPOT
10.60.28.0/23   AS 65023   Lo 10.60.252.7
Tunnels to colo: 10.60.253.14/31 broadband,
10.60.253.16/31 LTE
LEGEND
Private line
Internet circuit
IPsec tunnel, plant to colo
LTE
NOTES
1. eBGP runs on the private line and on every tunnel, firewall to firewall, with BFD.
2. All sites home to the colo. No site-to-site tunnels.
3. P1 private line (VLAN 901) and broadband (VLAN 903) land on core switch 1. Dedicated
    internet (VLAN 902) lands on core switch 2.
4. Applications, linen tracking, ERP, DHCP and DNS are in the colo.
SUGAR CREEK HEALTHCARE LINEN
WAN-N-100   CURRENT WAN, ALL SITES
Rev 7     March 24, 2026     Drawn by B. Alvarez
Plant 2 not shown
```

## ipam\_export\_2026-06-08.csv

[Open the file](inputs/ipam_export_2026-06-08.csv) · CSV table, 2 KB

| prefix | vlan | description | site | parent | status | comment |
|---|---|---|---|---|---|---|
| 10.60.0.0/16 |   | Corporate supernet | ALL |   | Container |   |
| 10.60.0.0/20 |   | Plant 1 site block | P1 |   | Active | Statesville Ave, opened 2011 |
| 10.60.0.0/24 | 20 | Staff data | P1 | 10.60.0.0/20 | Active |   |
| 10.60.1.0/25 | 30 | Voice | P1 | 10.60.0.0/20 | Active |   |
| 10.60.1.128/26 | 10 | Management | P1 | 10.60.0.0/20 | Active |   |
| 10.60.2.0/23 | 80 | Guest | P1 | 10.60.0.0/20 | Active |   |
| 10.60.4.0/24 | 40 | Plant controls | P1 | 10.60.0.0/20 | Active |   |
| 10.60.5.0/24 | 50 | Floor systems | P1 | 10.60.0.0/20 | Active |   |
| 10.60.6.0/24 | 60 | Facilities | P1 | 10.60.0.0/20 | Active |   |
| 10.60.15.0/29 | 900 | Core to firewall transit | P1 | 10.60.0.0/20 | Active |   |
| 10.60.16.0/22 |   | Colo site block | COLO |   | Active | Cage 14 |
| 10.60.16.0/24 | 110 | Application servers | COLO | 10.60.16.0/22 | Active | DHCP/DNS at .10 and .11 |
| 10.60.17.0/24 | 120 | Database servers | COLO | 10.60.16.0/22 | Active | Linen tracking + ERP |
| 10.60.19.0/29 | 900 | Core to firewall transit | COLO | 10.60.16.0/22 | Active |   |
| 10.60.20.0/22 |   | Colo growth | COLO |   | Reserved |   |
| 10.60.24.0/23 |   | Columbia SC depot | CAE |   | Active |   |
| 10.60.26.0/23 |   | Greensboro depot | GSO |   | Active |   |
| 10.60.28.0/23 |   | Asheville depot | AVL |   | Active |   |
| 10.60.30.0/23 |   | Florence SC depot | FLO |   | Hold | Closed Nov 2023 |
| 10.60.32.0/22 |   | Remote access VPN pool | COLO |   | Active |   |
| 10.60.36.0/23 |   | IT lab | P1 |   | Active |   |
| 10.60.52.0/24 | 65 | P1 boiler panels (old BAS) | P1 |   | Active | Static in panels, stays until panels are replaced |
| 10.60.252.0/24 |   | Loopbacks, one /32 per device | ALL |   | Active |   |
| 10.60.252.1/32 |   | COLO-CORE | COLO | 10.60.252.0/24 | Active |   |
| 10.60.252.2/32 |   | COLO-FW | COLO | 10.60.252.0/24 | Active |   |
| 10.60.252.3/32 |   | P1-CORE | P1 | 10.60.252.0/24 | Active |   |
| 10.60.252.4/32 |   | P1-FW | P1 | 10.60.252.0/24 | Active |   |
| 10.60.252.5/32 |   | CAE-FW | CAE | 10.60.252.0/24 | Active |   |
| 10.60.252.6/32 |   | GSO-FW | GSO | 10.60.252.0/24 | Active |   |
| 10.60.252.7/32 |   | AVL-FW | AVL | 10.60.252.0/24 | Active |   |
| 10.60.253.0/24 |   | WAN point-to-point, one /31 per link | ALL |   | Active | Colo end takes the even address |
| 10.60.253.0/31 |   | COLO-P1 EPL | P1 | 10.60.253.0/24 | Active |   |
| 10.60.253.2/31 |   | COLO-P1 tunnel over DIA | P1 | 10.60.253.0/24 | Active |   |
| 10.60.253.4/31 |   | COLO-P1 tunnel over broadband | P1 | 10.60.253.0/24 | Active |   |
| 10.60.253.6/31 |   | COLO-CAE tunnel over broadband | CAE | 10.60.253.0/24 | Active |   |
| 10.60.253.8/31 |   | COLO-CAE tunnel over LTE | CAE | 10.60.253.0/24 | Active |   |
| 10.60.253.10/31 |   | COLO-GSO tunnel over broadband | GSO | 10.60.253.0/24 | Active |   |
| 10.60.253.12/31 |   | COLO-GSO tunnel over LTE | GSO | 10.60.253.0/24 | Active |   |
| 10.60.253.14/31 |   | COLO-AVL tunnel over broadband | AVL | 10.60.253.0/24 | Active |   |
| 10.60.253.16/31 |   | COLO-AVL tunnel over LTE | AVL | 10.60.253.0/24 | Active |   |
