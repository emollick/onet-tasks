# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## P2\_network\_design\_workbook.xlsx

[Open the file](output/P2_network_design_workbook.xlsx) · Excel workbook, 66 KB

**Sheet: Summary**

| Plant 2 network design: workbook behind drawings P2-N-101 to P2-N-103 |   |   |   |   |
|---|---|---|---|---|
| Rev 0, June 23, 2026. Designed to NET-02 rev 4 and endpoint schedule rev D. |   |   |   |   |
| Rooms |   |   |   |   |
| Room | Result | Switches | Ports day one | Why |
| MDF (109) | Used | 3 | 96 | Fixed by T-101. Core, firewalls, carriers, and the stack for nearby drops |
| TR-1 | Used | 2 | 61 | 15 devices on the soiled side are past 295 ft without it |
| TR-3 | Used | 2 | 68 | 6 devices at the clean dock are past 295 ft without it, even with TR-2 open |
| TR-2 | Goes back to Ryan Hart | 0 | 0 | With TR-1 and TR-3 open, 0 devices are past 295 ft. TR-2 is not needed |
| Checks |   |   |   |   |
| Check | Workbook | Should be | Result | Compared with |
| Schedule lines placed | 170 | 170 | OK | Endpoint schedule rev D, W001 to W170 |
| Devices placed | 218 | 218 | OK | Endpoint schedule rev D, sum of quantities |
| Access points | 22 | 22 | OK | Schedule, Codes sheet: 22 total |
| Control devices less engineering station | 70 | 70 | OK | B&amp;K sheet, total addresses day one |
| Longest route, ft | 290 | 295 | OK | NET-02 limit. W159, the southwest corner camera, has the least margin |
| Highest PoE share | 0.4426 | 0.8 | OK | NET-02 ceiling |
| Sheets |   |   |   |   |
| Subnet plan | Subnets, masks, gateways, sizing, free space and how the /20 was chosen |   |   |   |
| Host counts | What was counted for each subnet |   |   |   |
| Drops | Closet, route length, ports, PoE and VLAN for every schedule line |   |   |   |
| Closets | Ports, PoE and switches for each closet, and the room combinations tested |   |   |   |
| Links | Every link, with both ports, bundle, speed and media |   |   |   |
| Addresses | Loopbacks, WAN /31s, transit, public and fixed addresses |   |   |   |
| Inputs | NET-02 rules, rack positions and device codes the sheets calculate from |   |   |   |

**Sheet: Subnet plan**

| Subnet plan: Plant 2 site block 10.60.64.0/20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Size = day-one addresses x 1.5, rounded up, plus 5, then the smallest subnet that covers it, nothing smaller than a /27. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VLAN | Name | Day-one addresses | x 1.5, rounded up | Plus 5 | Smallest prefix | Usable | Subnet | Mask | Gateway | Host range | Broadcast | Gateway on | DHCP | Notes |
| 80 | GUEST | 210 | 315 | 320 | 23 | 510 | 10.60.64.0/23 | 255.255.254.0 | 10.60.64.1 | 10.60.64.1 to 10.60.65.254 | 10.60.65.255 | P2-FW | Relay on P2-FW | Layer 2 on the core. Reaches the internet only |
| 50 | FLOOR | 146 | 219 | 224 | 24 | 254 | 10.60.66.0/24 | 255.255.255.0 | 10.60.66.1 | 10.60.66.1 to 10.60.66.254 | 10.60.66.255 | P2-CORE | Relay on P2-CORE | Must keep working in every single-failure case |
| 40 | CONTROLS | 71 | 107 | 112 | 25 | 126 | 10.60.67.0/25 | 255.255.255.128 | 10.60.67.1 | 10.60.67.1 to 10.60.67.126 | 10.60.67.127 | P2-FW | None, static | B&amp;K block 10.60.67.21 to .100 (80 addresses). .2 is the IGMP querier source on the core, .11 the engineering station. Layer 2 on the core |
| 20 | STAFF | 61 | 92 | 97 | 25 | 126 | 10.60.67.128/25 | 255.255.255.128 | 10.60.67.129 | 10.60.67.129 to 10.60.67.254 | 10.60.67.255 | P2-CORE | Relay on P2-CORE |   |
| 60 | FACILITIES | 48 | 72 | 77 | 25 | 126 | 10.60.68.0/25 | 255.255.255.128 | 10.60.68.1 | 10.60.68.1 to 10.60.68.126 | 10.60.68.127 | P2-CORE | Relay on P2-CORE | Recorder is in the MDF, so video stays off the WAN |
| 10 | MGMT | 31 | 47 | 52 | 26 | 62 | 10.60.68.128/26 | 255.255.255.192 | 10.60.68.129 | 10.60.68.129 to 10.60.68.190 | 10.60.68.191 | P2-CORE | Relay for APs; other devices static | AP ports: VLAN 10 untagged, SSID VLANs tagged |
| 30 | VOICE | 35 | 53 | 58 | 26 | 62 | 10.60.68.192/26 | 255.255.255.192 | 10.60.68.193 | 10.60.68.193 to 10.60.68.254 | 10.60.68.255 | P2-CORE | Relay on P2-CORE | Hosted service over the internet |
| 900 | TRANSIT | 2 |   |   | 29 | 6 | 10.60.79.0/29 | 255.255.255.248 | None | 10.60.79.1 to 10.60.79.6 | 10.60.79.7 | Both | None, static | Size and place set by NET-02. P2-CORE 10.60.79.1, P2-FW 10.60.79.2 |
| 901-903 | WAN |   |   |   |   |   | None |   |   |   |   | None | None | One per circuit, layer 2 only, no address on the core. Not used as a subnet |
| What is left in the block |   |   |   |   |   |   | How the /20 was chosen |   |   |   |   |   |   |   |
| Free |   | /24s |   |   |   |   | Candidate /20 | In the way (IPAM export, June 8) |   |   |   | Result |   |   |
| 10.60.69.0/24 |   | 1 |   |   |   |   | 10.60.0.0/20 | Plant 1 site block |   |   |   | Taken |   |   |
| 10.60.70.0/23 |   | 2 |   |   |   |   | 10.60.16.0/20 | Colo, colo growth (reserved), depots, Florence (hold) |   |   |   | Taken |   |   |
| 10.60.72.0/22 |   | 4 |   |   |   |   | 10.60.32.0/20 | Remote access VPN pool, IT lab |   |   |   | Taken |   |   |
| 10.60.76.0/23 |   | 2 |   |   |   |   | 10.60.48.0/20 | 10.60.52.0/24 Plant 1 boiler panels (old BAS), active |   |   |   | Taken |   |   |
| 10.60.78.0/24 |   | 1 |   |   |   |   | 10.60.64.0/20 | Nothing active, held or reserved |   |   |   | Chosen |   |   |
| Total |   | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10.60.79.0/24 |   | Kept |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Host counts**

| Host counts behind each subnet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Wired quantities calculate from the Drops sheet. Wireless counts are the highest number on the air at one time, from endpoint schedule rev D. |   |   |   |   |   |   |
| VLAN | Name | What is counted | Quantity | Addresses each | Addresses | Source |
| 10 | MGMT | Access points | 22 | 1 | 22 | Drops, code AP |
| 10 | MGMT | Access stacks | 3 | 1 | 3 | One address per stack |
| 10 | MGMT | UPS management cards | 3 | 1 | 3 | One per closet in use |
| 10 | MGMT | Core | 1 | 1 | 1 | NET-02: one for the core. It is the VLAN 10 gateway |
| 10 | MGMT | Firewalls | 2 | 1 | 2 | NET-02: two for the firewalls |
| 20 | STAFF | PCs at desks, behind phones | 27 | 1 | 27 | Drops, code DESK. The phone is counted in VLAN 30 |
| 20 | STAFF | Fixed PCs and kiosks | 7 | 1 | 7 | Drops, code PC |
| 20 | STAFF | Copiers | 3 | 1 | 3 | Drops, code MFP |
| 20 | STAFF | Conference systems | 2 | 1 | 2 | Drops, code CONF |
| 20 | STAFF | Staff laptops, SCL-Staff | 22 | 1 | 22 | Schedule, Wireless sheet |
| 30 | VOICE | Phones at desks | 27 | 1 | 27 | Drops, code DESK |
| 30 | VOICE | Wall phones | 8 | 1 | 8 | Drops, code PHONE |
| 40 | CONTROLS | Line controllers | 11 | 1 | 11 | Drops, code PLC. Agrees with B&amp;K sheet: 11 |
| 40 | CONTROLS | Operator panels | 16 | 1 | 16 | Drops, code HMI. Agrees with B&amp;K sheet: 16 |
| 40 | CONTROLS | Remote I/O and machine controllers | 42 | 1 | 42 | Drops, code RIO. Agrees with B&amp;K sheet: 42 |
| 40 | CONTROLS | Line server | 1 | 1 | 1 | Two ports, one address (B&amp;K sheet) |
| 40 | CONTROLS | Controls engineering station | 1 | 1 | 1 | Plant device, not in B&amp;K's 70 |
| 50 | FLOOR | RFID readers | 10 | 1 | 10 | Drops, code RFID |
| 50 | FLOOR | Label printers | 11 | 1 | 11 | Drops, code LBL |
| 50 | FLOOR | Scales | 3 | 1 | 3 | Drops, code SCALE |
| 50 | FLOOR | Display boards | 6 | 1 | 6 | Drops, code BOARD |
| 50 | FLOOR | Handheld scanners, SCL-Scan | 70 | 1 | 70 | Schedule, Wireless sheet |
| 50 | FLOOR | Route driver handhelds, SCL-Scan | 34 | 1 | 34 | Schedule, Wireless sheet |
| 50 | FLOOR | Tugger and supervisor tablets, SCL-Scan | 12 | 1 | 12 | Schedule, Wireless sheet |
| 60 | FACILITIES | Cameras | 32 | 1 | 32 | Drops, code CAM |
| 60 | FACILITIES | Camera recorder | 1 | 1 | 1 | Two ports, counted as one address. Two addresses would still fit the /25 |
| 60 | FACILITIES | Door controllers | 7 | 1 | 7 | Drops, code DOOR |
| 60 | FACILITIES | Time clocks | 4 | 1 | 4 | Drops, code CLOCK |
| 60 | FACILITIES | Building automation panels | 4 | 1 | 4 | Drops, code BAS |
| 80 | GUEST | Visitor and personal devices, SCL-Guest | 210 | 1 | 210 | Schedule, Wireless sheet. Shift-change peak |
| Total |   |   |   |   | 602 |   |

**Sheet: Drops**

| Closet for every line in endpoint schedule rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Route = east-west + north-south + 40 ft (NET-02). Closet = shortest route among the closets in use. TR-2 length is shown for comparison only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Room | Room name | Grid | Code | Device | Qty | Ports each | Ports | VLAN | PoE W each | PoE W | East, ft | North, ft | MDF | TR-1 |
| W001 | 101 | Soiled Dock Office | B-1 | DESK | Desk: PC daisy-chained through phone | 2 | 1 | 2 | 20 + 30 | 8 | 16 | 0 | 30 | 302 | 260 |
| W002 | 101 | Soiled Dock Office | B-1 | LBL | Label printer | 1 | 1 | 1 | 50 | 0 | 0 | 0 | 30 | 302 | 260 |
| W003 | 101 | Soiled Dock Office | B-2 | CLOCK | Time clock | 1 | 1 | 1 | 60 | 15 | 15 | 30 | 30 | 272 | 230 |
| W004 | 102 | Maintenance Shop | B-3 | DESK | Desk: PC daisy-chained through phone | 3 | 1 | 3 | 20 + 30 | 8 | 24 | 60 | 30 | 242 | 200 |
| W005 | 102 | Maintenance Shop | B-3 | ENG | Controls engineering station | 1 | 1 | 1 | 40 | 0 | 0 | 60 | 30 | 242 | 200 |
| W006 | 102 | Maintenance Shop | A-4 | PC | Fixed PC or kiosk, no phone | 2 | 1 | 2 | 20 | 0 | 0 | 90 | 0 | 242 | 250 |
| W007 | 102 | Maintenance Shop | B-4 | PHONE | Wall phone | 1 | 1 | 1 | 30 | 8 | 8 | 90 | 30 | 212 | 220 |
| W008 | 102 | Maintenance Shop | B-4 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 90 | 30 | 212 | 220 |
| W009 | 103 | Parts | B-5 | PC | Fixed PC or kiosk, no phone | 1 | 1 | 1 | 20 | 0 | 0 | 120 | 30 | 182 | 250 |
| W010 | 103 | Parts | B-5 | LBL | Label printer | 1 | 1 | 1 | 50 | 0 | 0 | 120 | 30 | 182 | 250 |
| W011 | 104 | Reception | A-6 | DESK | Desk: PC daisy-chained through phone | 1 | 1 | 1 | 20 + 30 | 8 | 8 | 150 | 0 | 182 | 310 |
| W012 | 104 | Reception | A-6 | DOOR | Door controller | 1 | 1 | 1 | 60 | 30 | 30 | 150 | 0 | 182 | 310 |
| W013 | 104 | Reception | A-6 | CAM | IP camera | 1 | 1 | 1 | 60 | 15 | 15 | 150 | 0 | 182 | 310 |
| W014 | 105 | Open Office | A-7 | DESK | Desk: PC daisy-chained through phone | 6 | 1 | 6 | 20 + 30 | 8 | 48 | 180 | 0 | 152 | 340 |
| W015 | 105 | Open Office | B-8 | DESK | Desk: PC daisy-chained through phone | 5 | 1 | 5 | 20 + 30 | 8 | 40 | 210 | 30 | 92 | 340 |
| W016 | 105 | Open Office | B-7 | MFP | Copier/printer | 1 | 1 | 1 | 20 | 0 | 0 | 180 | 30 | 122 | 310 |
| W017 | 105 | Open Office | B-8 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 210 | 30 | 92 | 340 |
| W018 | 106 | GM | B-6 | DESK | Desk: PC daisy-chained through phone | 1 | 1 | 1 | 20 + 30 | 8 | 8 | 150 | 30 | 152 | 280 |
| W019 | 107 | HR | B-6 | DESK | Desk: PC daisy-chained through phone | 1 | 1 | 1 | 20 + 30 | 8 | 8 | 150 | 30 | 152 | 280 |
| W020 | 107 | HR | B-6 | MFP | Copier/printer | 1 | 1 | 1 | 20 | 0 | 0 | 150 | 30 | 152 | 280 |
| W021 | 108 | Prod Mgr | B-7 | DESK | Desk: PC daisy-chained through phone | 1 | 1 | 1 | 20 + 30 | 8 | 8 | 180 | 30 | 122 | 310 |
| W022 | 110 | Conf | B-7 | CONF | Conference room system | 1 | 1 | 1 | 20 | 15 | 15 | 180 | 30 | 122 | 310 |
| W023 | 110 | Conf | C-7 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 180 | 60 | 112 | 280 |
| W024 | 109 | MDF | C-9 | NVR | Camera recorder, rack mounted | 1 | 2 | 2 | 60 | 0 | 0 | 240 | 60 | 52 | 340 |
| W025 | 109 | MDF | C-9 | LSRV | Line server, rack mounted | 1 | 2 | 2 | 40 | 0 | 0 | 240 | 60 | 52 | 340 |
| W026 | 109 | MDF | C-9 | DOOR | Door controller | 1 | 1 | 1 | 60 | 30 | 30 | 240 | 60 | 52 | 340 |
| W027 | 111 | Training | B-10 | CONF | Conference room system | 1 | 1 | 1 | 20 | 15 | 15 | 270 | 30 | 88 | 400 |
| W028 | 111 | Training | B-10 | PC | Fixed PC or kiosk, no phone | 1 | 1 | 1 | 20 | 0 | 0 | 270 | 30 | 88 | 400 |
| W029 | 111 | Training | B-10 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 270 | 30 | 88 | 400 |
| W030 | 112 | Break Room | B-11 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 300 | 30 | 118 | 430 |
| W031 | 112 | Break Room | B-12 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 330 | 30 | 148 | 460 |
| W032 | 112 | Break Room | B-12 | CLOCK | Time clock | 2 | 1 | 2 | 60 | 15 | 30 | 330 | 30 | 148 | 460 |
| W033 | 112 | Break Room | B-11 | BOARD | Production display board | 1 | 1 | 1 | 50 | 0 | 0 | 300 | 30 | 118 | 430 |
| W034 | 112 | Break Room | B-12 | PHONE | Wall phone | 1 | 1 | 1 | 30 | 8 | 8 | 330 | 30 | 148 | 460 |
| W035 | 113 | Lockers / RR | B-13 | DOOR | Door controller | 1 | 1 | 1 | 60 | 30 | 30 | 360 | 30 | 178 | 490 |
| W036 | 113 | Lockers / RR | A-13 | CAM | IP camera | 1 | 1 | 1 | 60 | 15 | 15 | 360 | 0 | 208 | 520 |
| W037 | 114 | Dispatch | B-14 | DESK | Desk: PC daisy-chained through phone | 4 | 1 | 4 | 20 + 30 | 8 | 32 | 390 | 30 | 208 | 520 |
| W038 | 114 | Dispatch | B-14 | MFP | Copier/printer | 1 | 1 | 1 | 20 | 0 | 0 | 390 | 30 | 208 | 520 |
| W039 | 114 | Dispatch | B-15 | LBL | Label printer | 2 | 1 | 2 | 50 | 0 | 0 | 420 | 30 | 238 | 550 |
| W040 | 114 | Dispatch | B-14 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 390 | 30 | 208 | 520 |
| W041 | 114 | Dispatch | A-14 | DOOR | Door controller | 1 | 1 | 1 | 60 | 30 | 30 | 390 | 0 | 238 | 550 |
| W042 | 114 | Dispatch | B-15 | BOARD | Production display board | 1 | 1 | 1 | 50 | 0 | 0 | 420 | 30 | 238 | 550 |
| W043 | 120 | Soiled Dock | D-1 | RFID | RFID portal reader | 1 | 1 | 1 | 50 | 30 | 30 | 0 | 90 | 322 | 200 |
| W044 | 120 | Soiled Dock | F-1 | RFID | RFID portal reader | 1 | 1 | 1 | 50 | 30 | 30 | 0 | 150 | 382 | 140 |
| W045 | 120 | Soiled Dock | H-1 | RFID | RFID portal reader | 1 | 1 | 1 | 50 | 30 | 30 | 0 | 210 | 442 | 130 |
| W046 | 120 | Soiled Dock | E-2 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 30 | 120 | 322 | 140 |
| W047 | 120 | Soiled Dock | H-2 | AP | Wireless access point, ceiling | 1 | 1 | 1 | 10 | 30 | 30 | 30 | 210 | 412 | 100 |
| W048 | 120 | Soiled Dock | E-1 | CAM | IP camera | 1 | 1 | 1 | 60 | 15 | 15 | 0 | 120 | 352 | 170 |
| W049 | 120 | Soiled Dock | G-1 | CAM | IP camera | 1 | 1 | 1 | 60 | 15 | 15 | 0 | 180 | 412 | 110 |
| W050 | 120 | Soiled Dock | F-2 | SCALE | Cart scale indicator | 2 | 1 | 2 | 50 | 0 | 0 | 30 | 150 | 352 | 110 |
| W051 | 120 | Soiled Dock | D-1 | DOOR | Door controller | 1 | 1 | 1 | 60 | 30 | 30 | 0 | 90 | 322 | 200 |
| W052 | 120 | Soiled Dock | F-2 | PHONE | Wall phone | 1 | 1 | 1 | 30 | 8 | 8 | 30 | 150 | 352 | 110 |
| W053 | 120 | Soiled Dock | E-2 | DESK | Desk: PC daisy-chained through phone | 1 | 1 | 1 | 20 + 30 | 8 | 8 | 30 | 120 | 322 | 140 |
| W054 | 121 | Soiled Sort | F-3 | PLC | Line controller (PLC) | 1 | 1 | 1 | 40 | 0 | 0 | 60 | 150 | 322 | 80 |
| W055 | 121 | Soiled Sort | F-4 | PLC | Line controller (PLC) | 1 | 1 | 1 | 40 | 0 | 0 | 90 | 150 | 292 | 100 |
| W056 | 121 | Soiled Sort | E-4 | HMI | Operator panel | 2 | 1 | 2 | 40 | 0 | 0 | 90 | 120 | 262 | 130 |
| W057 | 121 | Soiled Sort | G-4 | HMI | Operator panel | 1 | 1 | 1 | 40 | 0 | 0 | 90 | 180 | 322 | 70 |

… (114 more rows and more columns in the original file)

**Sheet: Closets**

| Ports, PoE and switches for each closet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Access switch is C9200L-48P-4X: 48 ports, 740 W. |   |   |   |   |   |   |
| Item | MDF | TR-1 | TR-3 | Total | TR-2 | Basis |
| Status | Used | Used | Used |   | Not used | TR-2 goes back to Ryan Hart |
| Schedule lines | 68 | 50 | 52 | 170 | 0 | Drops sheet |
| Devices | 91 | 60 | 67 | 218 | 0 | One drop each. MDF includes the recorder and line server, which are patched inside the rack row |
| Endpoint ports | 93 | 60 | 67 | 220 | 0 | Recorder and line server take two ports each |
| UPS management card | 1 | 1 | 1 | 3 | 0 | NET-02 section 2, one per closet in use |
| Firewall management ports | 2 | 0 | 0 | 2 | 0 | Choice: NET-02 gives the firewalls two VLAN 10 addresses but no port for them. Without these the MDF is 94 ports and still needs 3 switches |
| Ports in use on day one | 96 | 61 | 68 | 225 | 0 |   |
| Day one plus 20 percent | 116 | 74 | 82 |   |   | NET-02 section 2 |
| Switches in the stack | 3 | 2 | 2 | 7 | 0 | Rounded up to whole switches |
| Ports installed | 144 | 96 | 96 | 336 | 0 |   |
| Ports free on day one | 48 | 35 | 28 | 111 | 0 |   |
| PoE load, W | 776 | 589 | 655 | 2020 | 0 | 30 W AP, RFID, door; 15 W camera, clock, conference; 8 W phone, including the phone at each desk |
| PoE in the stack, W | 2220 | 1480 | 1480 | 5180 | 0 |   |
| PoE ceiling, W | 1776 | 1184 | 1184 |   |   | 80 percent of stack total |
| PoE load, share of stack total | 0.3495 | 0.398 | 0.4426 |   |   | Must stay under 80 percent |
| Ports and PoE inside the limits? | Yes | Yes | Yes |   |   |   |
| 10 Gb uplinks | 2 | 2 | 2 | 6 | 0 | Stack members 1 and 2, one to each core switch |
| Longest route, ft | 268 | 290 | 220 | 290 |   | Limit is 295 ft |
| Horizontal cable, ft, before waste | 13598 | 8980 | 8160 | 30738 | 0 | Sum of quantity times route length. Includes 2 rack-mounted devices in the MDF at 52 ft each |
| Backbone fiber from MDF, ft (estimate) | In room | 352 | 298 | 650 | 0 | 12-strand OS2. Same estimating rule as the drops |
| Devices by type |   |   |   |   |   |   |
| Device | MDF | TR-1 | TR-3 | Total |   |   |
| DESK: Desk: PC daisy-chained through phone | 19 | 6 | 2 | 27 |   |   |
| PC: Fixed PC or kiosk, no phone | 4 | 0 | 3 | 7 |   |   |
| PHONE: Wall phone | 3 | 2 | 3 | 8 |   |   |
| MFP: Copier/printer | 3 | 0 | 0 | 3 |   |   |
| CONF: Conference room system | 2 | 0 | 0 | 2 |   |   |
| AP: Wireless access point, ceiling | 10 | 6 | 6 | 22 |   |   |
| CAM: IP camera | 8 | 12 | 12 | 32 |   |   |
| NVR: Camera recorder, rack mounted | 1 | 0 | 0 | 1 |   |   |
| DOOR: Door controller | 4 | 2 | 1 | 7 |   |   |
| CLOCK: Time clock | 2 | 1 | 1 | 4 |   |   |
| BAS: Building automation panel | 1 | 2 | 1 | 4 |   |   |
| RFID: RFID portal reader | 0 | 3 | 7 | 10 |   |   |
| LBL: Label printer | 5 | 1 | 5 | 11 |   |   |
| SCALE: Cart scale indicator | 0 | 2 | 1 | 3 |   |   |
| BOARD: Production display board | 3 | 1 | 2 | 6 |   |   |
| PLC: Line controller (PLC) | 3 | 5 | 3 | 11 |   |   |
| HMI: Operator panel | 5 | 6 | 5 | 16 |   |   |
| RIO: Remote I/O or machine controller | 17 | 10 | 15 | 42 |   |   |
| LSRV: Line server, rack mounted | 1 | 0 | 0 | 1 |   |   |
| ENG: Controls engineering station | 0 | 1 | 0 | 1 |   |   |
| Total | 91 | 60 | 67 | 218 |   |   |
| Why TR-1 and TR-3: every combination of rooms tested against the 295 ft limit |   |   |   |   |   |   |
| Closets open | TR-1 | TR-2 | TR-3 | Devices over 295 ft | Longest route, ft | Result |
| MDF only |   |   |   | 50 | 472 | Fails |
| MDF + TR-1 | open |   |   | 21 | 408 | Fails |
| MDF + TR-2 |   | open |   | 21 | 352 | Fails |
| MDF + TR-3 |   |   | open | 29 | 460 | Fails |
| MDF + TR-1 + TR-2 | open | open |   | 6 | 318 | Fails |
| MDF + TR-1 + TR-3 | open |   | open | 0 | 290 | Chosen: fewest rooms that keep every drop inside the limit |
| MDF + TR-2 + TR-3 |   | open | open | 15 | 352 | Fails |
| MDF + TR-1 + TR-2 + TR-3 | open | open | open | 0 | 290 | Passes, but TR-2 is not needed |

**Sheet: Links**

| Every link on P2-N-102, with ports |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Port numbers are assigned here so that Billy can configure from the drawing set. Spares can be renumbered if a port is needed. |   |   |   |   |   |   |   |   |
| Link | From | Port | To | Port | Bundle | Speed | Media | Carries / notes |
| C1 | Catawba Lightwave 40/KQGN/118204/CLW | Carrier handoff | P2-CORE-MDF-01 | Twe1/0/17 | Single | 1 Gbps | 1000BASE-LX, OS2 patch, LC | VLAN 901 access port, untagged. Private line to colo cage 14, panel B, port 7. MTU 1600 |
| C2 | Catawba Lightwave 40/KRGN/118205/CLW | Carrier handoff | P2-CORE-MDF-02 | Twe2/0/17 | Single | 1 Gbps port, 500/500 Mbps service | 1000BASE-LX, OS2 patch, LC | VLAN 902 access port. Dedicated internet |
| C3 | Uptown Business Broadband modem, acct 8814-20937 | Modem LAN port | P2-CORE-MDF-01 | Twe1/0/18 | Single | 1 Gbps port, 500/35 Mbps service | 1000BASE-T, Cat 6A patch, RJ45 SFP in core | VLAN 903 access port. Cable internet |
| S1 | P2-CORE-MDF-01 | Hu1/0/25 | P2-CORE-MDF-02 | Hu2/0/25 | StackWise Virtual link | 100 Gbps | 100G direct-attach copper | Core pair link |
| S2 | P2-CORE-MDF-01 | Hu1/0/26 | P2-CORE-MDF-02 | Hu2/0/26 | StackWise Virtual link | 100 Gbps | 100G direct-attach copper | Core pair link |
| S3 | P2-CORE-MDF-01 | Twe1/0/24 | P2-CORE-MDF-02 | Twe2/0/24 | Single | 10 Gbps | 10G direct-attach copper | Dual-active detection only |
| U1 | P2-ACC-MDF-01 member 1 | Te1/1/1 | P2-CORE-MDF-01 | Twe1/0/1 | Po11 | 10 Gbps | 10GBASE-LR, OS2 patch | VLANs 10, 20, 30, 40, 50, 60, 80 |
| U2 | P2-ACC-MDF-01 member 2 | Te2/1/1 | P2-CORE-MDF-02 | Twe2/0/1 | Po11 | 10 Gbps | 10GBASE-LR, OS2 patch | Same as U1 |
| U3 | P2-ACC-TR1-01 member 1 | Te1/1/1 | P2-CORE-MDF-01 | Twe1/0/2 | Po12 | 10 Gbps | 10GBASE-LR, cable BF-TR1 strands 1-2 | VLANs 10, 20, 30, 40, 50, 60, 80 |
| U4 | P2-ACC-TR1-01 member 2 | Te2/1/1 | P2-CORE-MDF-02 | Twe2/0/2 | Po12 | 10 Gbps | 10GBASE-LR, cable BF-TR1 strands 3-4 | Same as U3 |
| U5 | P2-ACC-TR3-01 member 1 | Te1/1/1 | P2-CORE-MDF-01 | Twe1/0/3 | Po13 | 10 Gbps | 10GBASE-LR, cable BF-TR3 strands 1-2 | VLANs 10, 20, 30, 40, 50, 60, 80 |
| U6 | P2-ACC-TR3-01 member 2 | Te2/1/1 | P2-CORE-MDF-02 | Twe2/0/3 | Po13 | 10 Gbps | 10GBASE-LR, cable BF-TR3 strands 3-4 | Same as U5 |
| F1 | P2-FW-MDF-01 | x1 | P2-CORE-MDF-01 | Twe1/0/5 | Po21 | 10 Gbps | 10GBASE-LR, OS2 patch | VLANs 40, 80, 900, 901, 902, 903 |
| F2 | P2-FW-MDF-01 | x2 | P2-CORE-MDF-02 | Twe2/0/5 | Po21 | 10 Gbps | 10GBASE-LR, OS2 patch | Same as F1 |
| F3 | P2-FW-MDF-02 | x1 | P2-CORE-MDF-01 | Twe1/0/6 | Po22 | 10 Gbps | 10GBASE-LR, OS2 patch | VLANs 40, 80, 900, 901, 902, 903 |
| F4 | P2-FW-MDF-02 | x2 | P2-CORE-MDF-02 | Twe2/0/6 | Po22 | 10 Gbps | 10GBASE-LR, OS2 patch | Same as F3 |
| H1 | P2-FW-MDF-01 | ha | P2-FW-MDF-02 | ha | Single | 1 Gbps | 1000BASE-T, Cat 6A patch | Heartbeat and session sync |
| H2 | P2-FW-MDF-01 | port16 | P2-FW-MDF-02 | port16 | Single | 1 Gbps | 1000BASE-T, Cat 6A patch | Second heartbeat |
| M1 | P2-FW-MDF-01 | mgmt | P2-ACC-MDF-01 | Gi1/0/47 | Single | 1 Gbps | 1000BASE-T, Cat 6A patch | VLAN 10 access port |
| M2 | P2-FW-MDF-02 | mgmt | P2-ACC-MDF-01 | Gi2/0/47 | Single | 1 Gbps | 1000BASE-T, Cat 6A patch | VLAN 10 access port |
| E1 | Line server (B&amp;K) | NIC 1 | P2-ACC-MDF-01 | Gi1/0/45 | Po31 | 1 Gbps | 1000BASE-T, Cat 6A patch | VLAN 40. If B&amp;K teams the ports active/standby, leave Po31 out |
| E2 | Line server (B&amp;K) | NIC 2 | P2-ACC-MDF-01 | Gi2/0/45 | Po31 | 1 Gbps | 1000BASE-T, Cat 6A patch | Same as E1 |
| E3 | Camera recorder | NIC 1 | P2-ACC-MDF-01 | Gi1/0/46 | Po32 | 1 Gbps | 1000BASE-T, Cat 6A patch | VLAN 60. One address. Leave Po32 out if the recorder has no LACP |
| E4 | Camera recorder | NIC 2 | P2-ACC-MDF-01 | Gi2/0/46 | Po32 | 1 Gbps | 1000BASE-T, Cat 6A patch | Same as E3 |
| P1 | P2-UPS-MDF-01 | Mgmt card | P2-ACC-MDF-01 | Gi3/0/48 | Single | 1 Gbps or card maximum | Cat 6A patch | VLAN 10 access port |
| P2 | P2-UPS-TR1-01 | Mgmt card | P2-ACC-TR1-01 | Gi1/0/48 | Single | 1 Gbps or card maximum | Cat 6A patch | VLAN 10 access port |
| P3 | P2-UPS-TR3-01 | Mgmt card | P2-ACC-TR3-01 | Gi1/0/48 | Single | 1 Gbps or card maximum | Cat 6A patch | VLAN 10 access port |

**Sheet: Addresses**

| Link, loopback, WAN and fixed addresses |   |   |   |   |   |
|---|---|---|---|---|---|
| New entries for IPAM. Next free values after the June 8 export. |   |   |   |   |   |
| Site identity and loopbacks |   |   |   |   |   |
| Item | Value | Notes |   |   |   |
| Plant 2 AS number | 65011 | Next plant number after Plant 1 (65010) |   |   |   |
| Plant 2 site block | 10.60.64.0/20 | Advertised to the colo |   |   |   |
| P2-CORE loopback | 10.60.252.8/32 | Core pair counts as one device. Advertised to the colo |   |   |   |
| P2-FW loopback | 10.60.252.9/32 | Firewall pair counts as one device. BGP router ID. Advertised to the colo |   |   |   |
| WAN point-to-point |   |   |   |   |   |
| Link | Prefix | COLO-FW (even) | P2-FW (odd) | Preference to colo | Notes |
| COLO-P2 EPL | 10.60.253.18/31 | 10.60.253.18 | 10.60.253.19 | 1st, local pref 300 | VLAN 901. eBGP 65011 to 65001 with BFD |
| COLO-P2 tunnel over DIA | 10.60.253.20/31 | 10.60.253.20 | 10.60.253.21 | 2nd, local pref 200 | IPsec over VLAN 902. eBGP with BFD |
| COLO-P2 tunnel over broadband | 10.60.253.22/31 | 10.60.253.22 | 10.60.253.23 | 3rd, local pref 100 | IPsec over VLAN 903. eBGP with BFD |
| Core to firewall transit, VLAN 900 |   |   |   |   |   |
| Link | Prefix | P2-CORE | P2-FW | Routing | Notes |
| P2 core to firewall transit | 10.60.79.0/29 | 10.60.79.1 | 10.60.79.2 | OSPF area 0 | P2-FW originates the default route |
| Circuits and public addresses |   |   |   |   |   |
| Circuit | Public block | Carrier gateway | P2-FW | Lands on | Notes |
| 1. Catawba private line, 40/KQGN/118204/CLW | None | None | 10.60.253.19 | P2-CORE-MDF-01 Twe1/0/17 | VLAN 901. Order CL-260418-01. 1 Gbps. Due August 21 |
| 2. Catawba dedicated internet, 40/KRGN/118205/CLW | 198.51.100.48/29 | 198.51.100.49 | 198.51.100.50 | P2-CORE-MDF-02 Twe2/0/17 | VLAN 902. Order CL-260418-02. 500/500 Mbps. Due August 21. .51 to .54 free |
| 3. Uptown broadband, acct 8814-20937 | 203.0.113.116/30 | 203.0.113.117 | 203.0.113.118 | P2-CORE-MDF-01 Twe1/0/18 | VLAN 903. 500/35 Mbps. Due September 4. Only usable address; the firewall pair shares it |
| VLAN 10 fixed addresses, 10.60.68.128/26 |   |   |   |   |   |
| Device | Address | Notes |   |   |   |
| P2-CORE (gateway) | 10.60.68.129 | One for the core pair |   |   |   |
| P2-FW-MDF-01 | 10.60.68.130 | Own address on the mgmt port, so each unit can be reached |   |   |   |
| P2-FW-MDF-02 | 10.60.68.131 |   |   |   |   |
| P2-ACC-MDF-01 | 10.60.68.132 | One address per stack |   |   |   |
| P2-ACC-TR1-01 | 10.60.68.133 |   |   |   |   |
| P2-ACC-TR3-01 | 10.60.68.134 |   |   |   |   |
| P2-UPS-MDF-01 | 10.60.68.135 |   |   |   |   |
| P2-UPS-TR1-01 | 10.60.68.136 |   |   |   |   |
| P2-UPS-TR3-01 | 10.60.68.137 |   |   |   |   |
| Access points, DHCP pool | 10.60.68.144 to .190 | 47 addresses for 22 APs. .138 to .143 left for more fixed devices |   |   |   |
| VLAN 40 CONTROLS, 10.60.67.0/25, mask 255.255.255.128. Brandt &amp; Keller need this before July 13 |   |   |   |   |   |
| Use | Address | Notes |   |   |   |
| Gateway, on P2-FW | 10.60.67.1 | One shared address for the firewall pair |   |   |   |
| IGMP querier source, on P2-CORE | 10.60.67.2 | Source for querier packets only. The core does not route this VLAN |   |   |   |
| Kept for infrastructure | 10.60.67.3 to .10 |   |   |   |   |
| Controls engineering station | 10.60.67.11 | Plant device, outside B&amp;K's block |   |   |   |
| Kept for plant devices | 10.60.67.12 to .20 |   |   |   |   |
| Brandt &amp; Keller block | 10.60.67.21 to .100 | 80 consecutive addresses, host 21 to host 100. 70 used on day one, line server included |   |   |   |
| Free | 10.60.67.101 to .126 |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue values are typed from the source named beside them. Everything else in the workbook calculates from these and the Drops sheet. |   |   |   |
| NET-02 rule | Value | Unit | Source |
| Longest channel, rack to device | 295 | ft | NET-02 section 2 |
| Allowance for rise, drop and service loops | 40 | ft | NET-02 section 2 |
| Port growth | 0.2 |   | NET-02 section 2 |
| Ports per access switch | 48 | ports | NET-02 section 1, C9200L-48P-4X |
| PoE per access switch | 740 | W | NET-02 section 1 |
| PoE ceiling, share of stack total | 0.8 |   | NET-02 section 2 |
| Address growth multiplier | 1.5 |   | NET-02 section 4 |
| Addresses added after growth | 5 |   | NET-02 section 4 |
| Smallest subnet allowed | 27 | prefix | NET-02 section 4 |
| Column grid spacing | 30 | ft | T-101 note 1 |
| Rack position (T-101) | East of col 1 | North of row A | Status |
| MDF | 242 | 50 | Used (fixed) |
| TR-1 | 65 | 185 | Used |
| TR-2 | 215 | 235 | Not used. Goes back to Ryan Hart |
| TR-3 | 365 | 185 | Used |
| Device code | Ports each | PoE W each | VLAN. Ports are from the schedule, watts from NET-02 section 2, VLAN from NET-02 section 3 |
| DESK | 1 | 8 | 20 + 30 |
| PC | 1 | 0 | 20 |
| PHONE | 1 | 8 | 30 |
| MFP | 1 | 0 | 20 |
| CONF | 1 | 15 | 20 |
| AP | 1 | 30 | 10 |
| CAM | 1 | 15 | 60 |
| NVR | 2 | 0 | 60 |
| DOOR | 1 | 30 | 60 |
| CLOCK | 1 | 15 | 60 |
| BAS | 1 | 0 | 60 |
| RFID | 1 | 30 | 50 |
| LBL | 1 | 0 | 50 |
| SCALE | 1 | 0 | 50 |
| BOARD | 1 | 0 | 50 |
| PLC | 1 | 0 | 40 |
| HMI | 1 | 0 | 40 |
| RIO | 1 | 0 | 40 |
| LSRV | 2 | 0 | 40 |
| ENG | 1 | 0 | 40 |

## P2\_network\_drawings\_P2-N-101\_to\_103.pdf

[Open the file](output/P2_network_drawings_P2-N-101_to_103.pdf) · PDF, 79 KB

```
--- page 1 of 3 ---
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
FINISHING 150
PACKOUT AND
CART STAGING
160
CLEAN
DOCK
170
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
FIBER ENTRANCE, SOUTH CONDUIT
Circuit 1 private line, circuit 2 dedicated internet (Catawba)
COAX ENTRANCE, POLE AT LINE 11
Circuit 3 broadband (Uptown)
3
1
4
2
2
2
3
6
6
3
3
1
1
3
2
4
1
1
6
3
1
2
2
1
2
1
1
1
3
2
3
3
3
2
1
1
1
1
2
3
3
2
3
3
1
1
3
1
2
1
3
1
4
4
4
3
2
3
2
2
2
2
2
2
4
5
3
3
2
2
4
1
2
1
2
1
3
1
3
4
1
1
3
2
3
3
4
1
1
1
1
1
1
1
1
1
TR-1: USED
P2-ACC-TR1-01
2 switches, 61 ports
TR-3: USED
P2-ACC-TR3-01
2 switches, 68 ports
MDF 109: USED
P2-ACC-MDF-01
3 sw, 96 ports
TR-2: NOT USED. ROOM GOES BACK TO RYAN HART
BF-TR1, 12-STRAND OS2, 352 FT
BF-TR3, 12-STRAND OS2, 298 FT
SOILED / CLEAN BARRIER WALL
TR-1 AREA
MDF AREA
TR-3 AREA
A
B
C
N
0
20
40
60 ft
CLOSETS
Room
Status
Access stack
Switches
Drops to pull
Ports in use, day
one
Longest route
PoE load / 80 percent ceiling
Fiber from MDF
MDF 109
Used. Fixed by T-101
P2-ACC-MDF-01
3
89
96
268 ft
776 W / 1,776 W
In room
TR-1
Used
P2-ACC-TR1-01
2
60
61
290 ft
589 W / 1,184 W
BF-TR1, 352 ft
TR-3
Used
P2-ACC-TR3-01
2
67
68
220 ft
655 W / 1,184 W
BF-TR3, 298 ft
TR-2
NOT USED. Back to Ryan Hart
None
0
0
0
None
Total
7
216
225
WALL CROSSINGS TO COORDINATE
Mark
Where
What goes through
Why here
A
Barrier wall, line 5 at row G
19 drops from TR-1 to rooms 130, 131 and 132
One sleeve keeps the barrier to a single opening. Size it for 20 percent more cables. Seal it (T-101 note 5).
B
Row C wall at line 3
BF-TR1, and 9 drops: TR-1 to rooms 101 and 102 and camera W159
BF-TR1 follows row C on the office side and turns north here, so it stays out of the barrier wall. Seal it.
C
Row C wall at line 9
BF-TR3, and 35 drops: MDF to rooms 130, 140 and 150
Shortest way out of the MDF into production. BF-TR3 then crosses the 140/150 and 150/160 walls along row C.
LEGEND
Backbone fiber, MDF to closet
Edge of the area each closet serves (routes are equal here)
Copper from TR-1 through the barrier wall
4
Cat 6A drops to pull at this column. Color is the closet
Rack, position from T-101
Carrier fiber (solid) and carrier coax (dashed)
A
Wall crossing, see table
CHOICES NET-02 LEAVES OPEN
1. TR-1 and TR-3 are used; TR-2 is not. With the MDF, they are the
fewest rooms that keep every drop inside 295 ft. Without TR-1, 15
devices are too far, even with TR-2 and TR-3 open. Without TR-3, 6 are
too far, even with TR-1 and TR-2 open. With both open, the longest drop
is 290 ft.
2. BF-TR1 runs on the office side of row C, so it reaches TR-1 without
opening the barrier wall.
3. BF-TR3 runs on the production side of row C, then up line 13. It
shares no route with BF-TR1 outside the MDF.
4. One cable to each closet, as NET-02 requires. Both uplinks are in it,
so a cut cable takes the whole closet down. A second cable on a different
route would cover that. It is not drawn.
FOR THE CABLING CONTRACTOR
1. Route lengths are estimates from NET-02: east-west plus north-south
plus 40 ft. Device positions are to the nearest column. Measure each
route before pulling.
2. Measure W159 first (camera, southwest corner, A-1). It is estimated at
290 ft from TR-1, 5 ft inside the limit, and no other closet reaches it.
Every other drop has at least 27 ft to spare.
3. Pull Cat 6A to every drop. No channel over 295 ft from rack to device.
4. The line server and camera recorder are in the MDF rack and are
patched there. They are not in the drop counts.
5. Room, length and closet for each schedule line are on the Drops sheet of
the workbook.
6. Use strands 1 to 4 of each backbone cable for uplinks. Strands 5 to 12
are spare.
SUGAR CREEK HEALTHCARE LINEN, PLANT 2
7310 Shopton Road West, Charlotte, NC
SITE LAYOUT, CLOSETS AND BACKBONE
DRAWING NO.
P2-N-101
REV
0
DATE
June 23, 2026
DRAWN BY
Sheet 1 of 3
Scale 1" = 40'-0" at 11x17
Base: T-101 issue 3

--- page 2 of 3 ---
CIRCUITS 1 AND 2 SHARE ONE CATAWBA FIBER, SOUTH CONDUIT
CIRCUIT 3: BROADBAND
Uptown, acct 8814-20937
500/35 Mbps, coax from pole at line 11
Handoff: RJ45 on the modem
1000BASE-T. Due September 4
CIRCUIT 1: PRIVATE LINE
Catawba, 40/KQGN/118204/CLW
1 Gbps to colo cage 14, panel B, port 7
Handoff: one LC port, untagged, MTU 1600
1000BASE-LX. Due August 21
CIRCUIT 2: DEDICATED INTERNET
Catawba, 40/KRGN/118205/CLW
500/500 Mbps
Handoff: one LC port
1000BASE-LX. Due August 21
VLAN 903
1 Gbps port, 1000BASE-T, Cat 6A
Twe1/0/18 (RJ45 SFP)
VLAN 901
1 Gbps, 1000BASE-LX, OS2
Twe1/0/17
VLAN 902
1 Gbps port, 1000BASE-LX, OS2
Twe2/0/17
P2-CORE-MDF-01
C9500-24Y4C, switch 1 of the StackWise Virtual pair
One logical switch, P2-CORE, loopback 10.60.252.8
P2-CORE-MDF-02
C9500-24Y4C, switch 2 of the StackWise Virtual pair
One logical switch, P2-CORE, loopback 10.60.252.8
Hu1/0/25
Hu2/0/25
Hu1/0/26
Hu2/0/26
StackWise Virtual link
2 x 100 Gbps, copper DAC
Twe1/0/24
Twe2/0/24
Dual-active detection
10 Gbps, copper DAC
Twe1/0/5
Twe1/0/6
Twe1/0/1
Twe1/0/2
Twe1/0/3
Twe2/0/5
Twe2/0/6
Twe2/0/1
Twe2/0/2
Twe2/0/3
x1
x2
Po21, LACP
2 x 10 Gbps, 10GBASE-LR
OS2 patch cords
x1
x2
Po22, LACP
2 x 10 Gbps, 10GBASE-LR
OS2 patch cords
Te1/1/1
Te2/1/1
Po11, LACP
2 x 10 Gbps, 10GBASE-LR
OS2 patch cords
Te1/1/1
Te2/1/1
Po12, LACP
2 x 10 Gbps, 10GBASE-LR
BF-TR1, strands 1-4
Te1/1/1
Te2/1/1
Po13, LACP
2 x 10 Gbps, 10GBASE-LR
BF-TR3, strands 1-4
P2-FW-MDF-01
FortiGate 120G
HA pair P2-FW, active unit
Loopback 10.60.252.9
mgmt 10.60.68.130
P2-FW-MDF-02
FortiGate 120G
HA pair P2-FW, standby unit
Loopback 10.60.252.9
mgmt 10.60.68.131
P2-ACC-MDF-01
MDF 109, 3 x C9200L-48P-4X, mgmt 10.60.68.132
Member 1
48 x 1G PoE+
uplink to core 01
Member 2
48 x 1G PoE+
uplink to core 02
Member 3
48 x 1G PoE+
no uplink
96 ports in use, stack cables in a ring
P2-ACC-TR1-01
TR-1, 2 x C9200L-48P-4X, mgmt 10.60.68.133
Member 1
48 x 1G PoE+
uplink to core 01
Member 2
48 x 1G PoE+
uplink to core 02
61 ports in use, stack cables
P2-ACC-TR3-01
TR-3, 2 x C9200L-48P-4X, mgmt 10.60.68.134
Member 1
48 x 1G PoE+
uplink to core 01
Member 2
48 x 1G PoE+
uplink to core 02
68 ports in use, stack cables
ha
ha
Heartbeat, sync
1 Gbps, Cat 6A
port16
port16
2nd heartbeat
1 Gbps, Cat 6A
mgmt
mgmt
VLAN 10, 1 Gbps, Cat 6A, to P2-ACC-MDF-01 Gi1/0/47
1 Gbps, Cat 6A
Gi2/0/47
Gi1/0/47
Line server
Po31, 2 x 1 Gbps
Gi1/0/45, Gi2/0/45
Camera recorder
Po32, 2 x 1 Gbps
Gi1/0/46, Gi2/0/46
UPS-MDF-01
1 Gbps
Gi3/0/48
UPS-TR1-01
1 Gbps, Cat 6A
Gi1/0/48
UPS-TR3-01
1 Gbps, Cat 6A
Gi1/0/48
LEGEND
10 Gb link to core switch 01
10 Gb link to core switch 02
Carrier circuit, or core pair link
Firewall HA link
1 Gb copper to the MDF stack
Detection link, no user traffic
LACP bundle
VLANS ON EACH LINK
Link
VLANs carried
Po11-Po13
10, 20, 30, 40, 50, 60, 80, tagged
Po21, Po22
40, 80, 900, 901, 902, 903, tagged
901-903
One circuit each. Core switch passes
it to both firewalls and has no address
in it
AP ports
10 untagged; 20, 50, 80 tagged
GUADALUPE'S CONDITION: LOSE ANY ONE OF THESE
If this is lost
Washing
Scanning, and what carries it
Circuit 1, private line
Keeps running
Keeps running. Colo traffic moves to the tunnel over circuit 2
Circuit 2, dedicated
internet
Keeps running
Keeps running on circuit 1. Internet and phones move to circuit 3
Circuit 3, broadband
Keeps running
Keeps running on circuit 1. Nothing moves
Circuits 1 and 2, cut fiber
Keeps running
Keeps running. Colo and internet both use circuit 3, 35 Mbps up
Core switch 01
Keeps running
Keeps running. Circuits 1 and 3 go with it. Circuit 2 carries colo and
internet
Core switch 02
Keeps running
Keeps running on circuit 1. Circuit 2 goes with it. Internet moves to
circuit 3
Either firewall
Keeps running
Keeps running. The other unit sees all three circuits through the core
One closet uplink
Keeps running
Keeps running on the other link in the bundle
CHOICES NET-02 LEAVES OPEN
1. Circuits 1 and 3 on core 01, circuit 2 on core 02,
as at Plant 1. Whichever core switch fails, one path
to the colo and one to the internet remain.
2. LR optics inside the MDF too, so every 10 Gb link
uses the same part.
3. Detection link between the core switches, so they
do not both act as master if the pair link fails.
4. Each firewall mgmt port goes to the MDF stack,
so each unit can be reached on its own.
5. A stack is one device and one name. Members are
numbered 1 up.
LIMITS AND TESTS
1.
B&K's 2-second limit. VLAN 40 is layer 2 and never
needs a firewall or a circuit. Prove the limit before
opening: with the line running, pull each uplink and
power off each core switch.
2.
Not covered: one access switch. Wired devices on
it go down. Put neighboring APs on different members
so scanners keep a signal.
3.
Not covered: a cut backbone cable. Both uplinks to
a closet are in it. See P2-N-101, choice 4.
4.
Scanners may pause for a few seconds while traffic
moves to another circuit or firewall.
5.
Confirm firewall port names (x1, x2, ha, mgmt) on the
delivered 120G.
SUGAR CREEK HEALTHCARE LINEN, PLANT 2
7310 Shopton Road West, Charlotte, NC
PHYSICAL TOPOLOGY
DRAWING NO.
P2-N-102
REV
0
DATE
June 23, 2026
DRAWN BY
Sheet 2 of 3
Not to scale
Ports: Links sheet
WHERE EACH DEVICE SITS
1.
Both core switches, both firewalls, the MDF stack and all three carrier handoffs are
in room 109.
2.
TR-1 and TR-3 hold one access stack and one UPS each.
3.
TR-2 is not used. The room goes back to Ryan Hart.

--- page 3 of 3 ---
PLANT 2     10.60.64.0/20     AS 65011
COLO, CAGE 14
10.60.16.0/22     AS 65001
VLAN 10  MGMT
10.60.68.128/26
Gateway 10.60.68.129 on P2-CORE
31 of 62
Switches, firewalls, UPS cards, access points
DHCP relay for APs; everything else static
VLAN 20  STAFF
10.60.67.128/25
Gateway 10.60.67.129 on P2-CORE
61 of 126
PCs, kiosks, copiers, conference systems, SCL-Staff laptops
DHCP from the colo, relay on P2-CORE
VLAN 30  VOICE
10.60.68.192/26
Gateway 10.60.68.193 on P2-CORE
35 of 62
Phones. Hosted service over the internet
DHCP from the colo, relay on P2-CORE
VLAN 50  FLOOR
10.60.66.0/24
Gateway 10.60.66.1 on P2-CORE
146 of 254
RFID, printers, scales, boards, SCL-Scan scanners and tablets
DHCP from the colo, relay on P2-CORE
VLAN 60  FACILITIES
10.60.68.0/25
Gateway 10.60.68.1 on P2-CORE
48 of 126
Cameras, recorder, doors, time clocks, building automation
DHCP from the colo, relay on P2-CORE
Counts are day-one addresses of usable addresses.
P2-CORE
C9500 pair, one switch
Lo 10.60.252.8/32
Gateway for VLANs
10, 20, 30, 50 and 60
Spanning tree root
IGMP querier, VLAN 40
P2-FW
FortiGate 120G, HA pair
Lo 10.60.252.9/32
Gateway for VLANs 40 and 80
Originates default route
BGP and IPsec to the colo
NAT to the internet
VLAN 900 TRANSIT
10.60.79.0/29
.1
.2
OSPF area 0
VLAN 40  CONTROLS
10.60.67.0/25
Gateway 10.60.67.1 on P2-FW
71 of 126
All Brandt & Keller laundry controls, engineering station
Static only. No wireless
VLAN 80  GUEST
10.60.64.0/23
Gateway 10.60.64.1 on P2-FW
210 of 510
SCL-Guest visitor and personal devices
DHCP from the colo, relay on P2-FW
B&K block 10.60.67.21 to .100, mask 255.255.255.128
How VLANs 40 and 80 reach P2-FW. They cross P2-CORE
at layer 2 and have no gateway there. Controllers talk to each
other through access stack, core, access stack: three switches
at most, counting a stack or the core pair as one. No router is in
that path. The core is the IGMP querier, with source address
10.60.67.2.
layer 2 via
P2-CORE
layer 2 via
P2-CORE
Circuit 2
Circuit 3
Firewall policy these drawings assume. VLAN 40: only the line server leaves the segment, to the linen tracking database in 10.60.17.0/24. Everything else in or out is blocked.
VLAN 80: internet only, plus DHCP relay to the colo; no access to any 10.60.0.0/16 address. Nothing from the internet or guest reaches VLANs 40, 50 or 60.
COLO-FW
HA pair
Lo 10.60.252.2/32
BGP hub for all sites
Learns 10.60.64.0/20,
10.60.252.8/32, 10.60.252.9/32
COLO-CORE
Applications 10.60.16.0/24
Databases 10.60.17.0/24
VLAN 900 10.60.19.0/29
DHCP and DNS: 10.60.16.10, .11
Plant 1 and the depots are reached through the
colo. There are no tunnels between plants.
1st: private line, circuit 1
10.60.253.18/31, VLAN 901, 1 Gbps
.19
.18
2nd: IPsec over circuit 2
10.60.253.20/31, dedicated internet
.21
.20
3rd: IPsec over circuit 3
10.60.253.22/31, broadband
.23
.22
PATHS TO THE COLO
eBGP with BFD on all three, 65011 to 65001
INTERNET
Leaves locally, not through the colo
Hosted phone service is here
Colo dedicated internet, 1 Gbps
INTERNET CIRCUITS
Circuit 2, dedicated internet (solid), first choice.
VLAN 902, 500/500 Mbps. P2-FW 198.51.100.50/29,
carrier 198.51.100.49.
Circuit 3, broadband (dashed), standby. VLAN 903,
500/35 Mbps. P2-FW 203.0.113.118/30, carrier
203.0.113.117.
WAN ADDRESSES AND PREFERENCE
Order
Path to colo
VLAN
P2-FW
COLO-FW
Local pref
Prefix
1st
Private line
901
10.60.253.19
10.60.253.18
300
10.60.253.18/31
2nd
IPsec, circuit 2
902
10.60.253.21
10.60.253.20
200
10.60.253.20/31
3rd
IPsec, circuit 3
903
10.60.253.23
10.60.253.22
100
10.60.253.22/31
LEGEND
Private line
IPsec tunnel
Dedicated internet
Broadband internet
Routed link, VLAN 900
VLAN to its gateway
VLANs 901 to 903 are layer 2 only. The core
has no address in them.
CHOICES: ADDRESSING AND CONTROLS
1. Site block 10.60.64.0/20. It is the lowest /20 with nothing in it. 10.60.48.0/20
looks free but holds 10.60.52.0/24, the active Plant 1 boiler panels.
2. Subnets run from the bottom of the block, largest first. That leaves
10.60.69.0 to 10.60.78.255 free in one run. 10.60.79.0/24 is site infrastructure.
3. VLAN 40 starts at .0, so B&K's hosts 21 to 100 are 10.60.67.21 to .100, as
they asked. The engineering station is .11, outside their block.
4. IGMP querier is on the core, not the firewall. Every path between closets
crosses the core, and the querier then keeps running if a firewall fails.
CHOICES: ROUTING AND WAN
1. Local preference 300, 200, 100. Set the same order on COLO-FW for Plant 2
routes. If only one end is set, replies can return on a different path and the
firewalls will drop them.
2. Advertise 10.60.64.0/20 and the two loopbacks only. Each is allowed on all
three sessions. Nothing longer.
3. Circuit 2 is first for internet because it has the same speed both ways. Circuit 3
takes over if it fails.
4. Guest is limited on circuit 3 to 5 Mbps up. If the Catawba fiber is cut,
everything shares 35 Mbps up, and scanning and voice go first.
REFERENCES
1. NET-02 rev 4, IPAM export of June 8, WAN-N-100 rev 7, and L. Chapman
circuit orders of June 8.
2. Address counts and sizing are on the Subnet plan sheet of the workbook.
Fixed device addresses are on the Addresses sheet.
SUGAR CREEK HEALTHCARE LINEN, PLANT 2
7310 Shopton Road West, Charlotte, NC
LOGICAL DESIGN
DRAWING NO.
P2-N-103
REV
0
DATE
June 23, 2026
DRAWN BY
Sheet 3 of 3
Not to scale
```
