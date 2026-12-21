# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-26\_Alvarez\_walk-down\_notes.eml

[Open the file](inputs/2026-03-26_Alvarez_walk-down_notes.eml) · email, 2 KB

```
From: Willie Alvarez <w.alvarez@springwellscar.com>
To: Tunde Thibodeaux <t.thibodeaux@springwellscar.com>
Cc: Walter Phillips <w.phillips@springwellscar.com>
Date: Thu, 26 Mar 2026 16:12:08 -0400
Subject: 4471 / SVHR 1907 - walk-down at Saginaw, 24-25 March

Tunde,

Back from Saginaw. As-built workbook, route survey and the marked-up rack
drawing (4471-E-12 rev F) are in the job folder. What I saw that isn't on
the sheets:

1. Routes. Taped from inside each sensor box to the floor entry under the
   middle of each rack, along the trunking. Call it good to 20 mm. The
   right-hand surface conduit still goes the long way round the brake
   reservoir. No shorter way without drilling.

2. Encoder line. One run out of the conditioner, in and out of the sync card
   in ACQ-1, then to the one in ACQ-2, where it stops. JP2 is off in ACQ-1
   and on in ACQ-2. Nothing goes to ACQ-3 today; the geometry box gets its
   distance over the serial link.

3. Opened all four computers for the labels. Numbers are in the workbook.
   All dry, filters dirty. Every one of them has both M.2 sticks in and
   nothing in the 2.5 bays.

4. ACQ-3 has not had a graphics card in it since they moved joint bar over
   to ACQ-2 in 2023. The aux leads are tied back by the PSU. Crew use
   it for geometry only.

5. Slides and cable arms are the same on all positions. A computer in the
   bottom of R1 clears the floor trunking lid; I tried it with the spare.
   Same goes for the UPS at any height you like; its output lead to the
   PDU is 1.2 m and the feed from the wall box has 2 m coiled behind it.

6. Glands. GP-A has ten used and eight blanked. GP-B one used. Roof has
   three blanks. Plates are full width, so no more to be had there.

7. The crew are fond of the KVM drawer where it is.

Walter has the isolator numbers and sent them to Mr. Novak in February.

Willie

Willie Alvarez
Field Service Lead, Passenger & Special Cars
Springwells Car & Equipment Company, Detroit
```

## 4471-E-12\_revF\_racks\_as\_found.dxf

[Open the file](inputs/4471-E-12_revF_racks_as_found.dxf) · CAD drawing (DXF), 65 KB

```
Drawing with 153 objects on the layers 0, Defpoints, RACK, EQUIP, TEXT, DIMS, TITLE, OPEN
Text in the drawing:
RACK R1  (front)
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
16
17
18
19
20
UPS-1
PDU-1
ACQ-1
SRV-4U
ACQ-2
SRV-4U
ENCODER CONDITIONER
KVM DRAWER
HELD FOR RAILWAY
RADIO / PTC
BLANK
recessed isolators
RACK R2  (front)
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
16
17
18
19
20
UPS-2
PDU-2
ACQ-3
SRV-4U
DATA SERVER AND DOCK
NETWORK SWITCH
GNSS / TIME SERVER
RIDE-QUALITY AMPLIFIER
BLANK
recessed isolators
COMPARTMENT FLOOR = DATUM 0.  ISOLATORS RECESSED BELOW FLOOR
NOTES
1. Datum for heights is the compartment floor.
2. Underside of U1 is 100 mm above datum. 1U = 44.45 mm.
3. Racks 800 deep. Usable equipment body depth 600.
4. Sensor cables enter each rack through the floor, centre.
5. Equipment as found 24 March 2026, W. Alvarez.
SPRINGWELLS CAR & EQUIPMENT COMPANY, DETROIT
INSTRUMENT COMPARTMENT RACKS, AS FOUND: CAR SVHR 1907
DWG 4471-E-12   REV F
SCALE 1:5 AT ANSI C   UNITS mm
DRAWN W. ALVAREZ   26 MAR 2026
CHECKED B. CRUZ   27 MAR 2026
```

## 4471-E-12\_revF\_racks\_as\_found.pdf

[Open the file](inputs/4471-E-12_revF_racks_as_found.pdf) · PDF, 184 KB

1 drawn or scanned page (184 KB).

## SVHR1907\_as-built\_record.xlsx

[Open the file](inputs/SVHR1907_as-built_record.xlsx) · Excel workbook, 12 KB

**Sheet: Computers**

| Computers |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Springwells job 4471, car SVHR 1907. Record as of 26 March 2026. W. Alvarez |   |   |   |   |   |   |   |   |   |   |   |
| Spare is held at SVHR Saginaw shop and is complete with power supplies, memory and slides; no cards. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Model | Chassis serial | Board | Board serial | Board rev. | Location | In service | System volume | SATA bays | Memory | Remarks |
| ACQ-1 | SRV-4U | TS4-22817 | TMB-620 | 620-03542 | B.02 | R1, U5-U8 | May 2023 | Mirrored pair, M.2\_1 + M.2\_2, 2 x 480 GB | empty | 128 GB | Replaced original computer after water damage |
| ACQ-2 | SRV-4U | TS4-20466 | TMB-620 | 620-02118 | A.04 | R1, U9-U12 | Aug 2021 | Mirrored pair, M.2\_1 + M.2\_2, 2 x 480 GB | empty | 128 GB |   |
| ACQ-3 | SRV-4U | TS4-22818 | TMB-620 | 620-03544 | B.02 | R2, U5-U8 | May 2023 | Mirrored pair, M.2\_1 + M.2\_2, 2 x 480 GB | empty | 128 GB |   |
| Spare | SRV-4U | TS4-24103 | TMB-620 | 620-04390 | B.03 | Saginaw shop, bay 6 | not in service | Mirrored pair, M.2\_1 + M.2\_2, 2 x 480 GB | empty | 128 GB | Powered and tested 12 January 2026 |

**Sheet: Slots as found**

| Expansion slots as found |   |   |   |
|---|---|---|---|
| Springwells job 4471, car SVHR 1907. Record as of 26 March 2026. W. Alvarez |   |   |   |
| Blank = opening with blanking bracket, or covered by the card in the slot before it. |   |   |   |
| Computer | Slot | Card | Connections and settings |
| ACQ-1 | 1 | AX-4500B graphics processor | Covers Slot 2 |
| ACQ-1 | 2 |   |   |
| ACQ-1 | 3 | LG-CL2 frame grabber, s/n 30917 | CL1: RSI-LG; CL2: RSI-LF |
| ACQ-1 | 4 | LG-CL2 frame grabber, s/n 30921 | CL1: RSI-RG; CL2: RSI-RF |
| ACQ-1 | 5 | QM-4 drive carrier, s/n Q1106 | Set x4/x4/x4/x4 |
| ACQ-1 | 6 |   |   |
| ACQ-1 | 7 | LS-SYNC, s/n 7714 | Encoder in from conditioner; out to ACQ-2 |
| ACQ-2 | 1 | AX-4500B graphics processor | Covers Slot 2 |
| ACQ-2 | 2 |   |   |
| ACQ-2 | 3 | QM-4 drive carrier, s/n Q1093 | Set x4/x4/x4/x4 |
| ACQ-2 | 4 |   |   |
| ACQ-2 | 5 | LG-CXP4 frame grabber, s/n 41188 | Links 1-4: JB-L1, JB-L2, JB-R1, JB-R2 |
| ACQ-2 | 6 |   |   |
| ACQ-2 | 7 | LS-SYNC, s/n 7702 | Encoder in from ACQ-1 |
| ACQ-3 | 1 |   |   |
| ACQ-3 | 2 |   |   |
| ACQ-3 | 3 |   |   |
| ACQ-3 | 4 |   |   |
| ACQ-3 | 5 | QM-4 drive carrier, s/n Q1107 | Set x4/x4/x4/x4 |
| ACQ-3 | 6 |   |   |
| ACQ-3 | 7 | SR-422/4 serial card, s/n 0655 | Port 1 IMU; Port 2 TGM |

**Sheet: Racks**

| Rack contents, floor up |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Springwells job 4471, car SVHR 1907. Record as of 26 March 2026. W. Alvarez |   |   |   |   |   |   |
| Note 1. Computer mass: chassis and slides from TEC-620-TR section 2, plus cards. |   |   |   |   |   |   |
| Each rack: 20U, 800 mm deep, 600 mm usable body depth. Frame, side panels and isolator plate 36.0 kg with centre of gravity 0.55 m above compartment floor. Underside of U1 is 100 mm above compartment floor. 1U = 44.45 mm. |   |   |   |   |   |   |
| Rack | Position | Height, U | Equipment | Mass, kg | Body depth, mm | Remarks |
| R1 | U1-U3 | 3 | UPS-1, 3 kVA lithium | 47 | 600 | Output to PDU-1 |
| R1 | U4 | 1 | PDU-1 | 4.2 | 180 |   |
| R1 | U5-U8 | 4 | ACQ-1 |   | 530 | See note 1 |
| R1 | U9-U12 | 4 | ACQ-2 |   | 530 | See note 1 |
| R1 | U13 | 1 | Encoder conditioner | 3.1 | 250 |   |
| R1 | U14 | 1 | Keyboard, display and KVM drawer | 9.2 | 560 | Opens on to operator seat |
| R1 | U15-U17 | 3 | Open, held for railway radio and PTC equipment |   |   | Mass allowance in TI-26-014 |
| R1 | U18-U20 | 3 | Open, blank panels |   |   |   |
| R2 | U1-U3 | 3 | UPS-2, 3 kVA lithium | 47 | 600 | Output to PDU-2 |
| R2 | U4 | 1 | PDU-2 | 4.2 | 180 |   |
| R2 | U5-U8 | 4 | ACQ-3 |   | 530 | See note 1 |
| R2 | U9-U12 | 4 | Data server and dock | 31.5 | 580 |   |
| R2 | U13 | 1 | Network switch, 24-port with PoE | 5.4 | 330 | Forward video, crew Wi-Fi, all LAN1 |
| R2 | U14 | 1 | GNSS and time server | 3.2 | 300 | PTP to switch |
| R2 | U15-U16 | 2 | Ride-quality amplifier | 8.6 | 400 |   |
| R2 | U17-U20 | 4 | Open, blank panels |   |   |   |

**Sheet: Cables fitted**

| Cables fitted (sensor and trigger only) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Springwells job 4471, car SVHR 1907. Record as of 26 March 2026. W. Alvarez |   |   |   |   |   |   |   |
| Lengths are from assembly labels, connector to connector. |   |   |   |   |   |   |   |
| Cable | Route or circuit | Type | Length, m | Computer end | Car body entry | Label or test note | Year fitted |
| C-101 | RSI-LG | CVX-CL26 | 8 | ACQ-1 Slot 3 CL1 | GP-A port 1 | Label: Base, 85 MHz | 2023 |
| C-102 | RSI-LF | CVX-CL26 | 8 | ACQ-1 Slot 3 CL2 | GP-A port 2 | Label: Base, 85 MHz | 2023 |
| C-103 | RSI-RG | CVX-CL26 | 10 | ACQ-1 Slot 4 CL1 | GP-A port 3 | Label: Base, 85 MHz | 2023 |
| C-104 | RSI-RF | CVX-CL26 | 10 | ACQ-1 Slot 4 CL2 | GP-A port 4 | Label: Base, 85 MHz | 2023 |
| C-111 | JB-L1 | CVX-6B | 14 | ACQ-2 Slot 5 link 1 | GP-A port 5 | Continuity and eye test 2024, pass | 2024 |
| C-112 | JB-L2 | CVX-6B | 14 | ACQ-2 Slot 5 link 2 | GP-A port 6 | Continuity and eye test 2024, pass | 2024 |
| C-113 | JB-R1 | CVX-6B | 14 | ACQ-2 Slot 5 link 3 | GP-A port 7 | Continuity and eye test 2024, pass | 2024 |
| C-114 | JB-R2 | CVX-6B | 14 | ACQ-2 Slot 5 link 4 | GP-A port 8 | Continuity and eye test 2024, pass | 2024 |
| C-121 | IMU | RS-422 screened | 12 | ACQ-3 Slot 7 port 1 | GP-A port 9 |   | 2021 |
| C-122 | ENC | RS-422 screened | 9 | Encoder conditioner | GP-A port 10 |   | 2021 |
| C-123 | TGM | RS-422 screened | 13 | ACQ-3 Slot 7 port 2 | GP-B port 1 |   | 2021 |
| C-131 | Encoder, conditioner to ACQ-1 | RS-422 screened | 2 | ACQ-1 Slot 7 in | in rack |   | 2023 |
| C-132 | Encoder, ACQ-1 to ACQ-2 | RS-422 screened | 2 | ACQ-2 Slot 7 in | in rack |   | 2023 |

**Sheet: Car body entries**

| Car body cable entries |   |   |   |   |
|---|---|---|---|---|
| Springwells job 4471, car SVHR 1907. Record as of 26 March 2026. W. Alvarez |   |   |   |   |
| One cable per port. |   |   |   |   |
| Entry | Description | Ports | Ports in use | Remarks |
| GP-A | A-end floor gland plate | 18 | 10 | Split glands; accept assemblies with connectors fitted |
| GP-B | B-end floor gland plate | 8 | 1 | Split glands |
| RE-1 | Roof entry | 4 | 1 | Port 1 GNSS antenna |

## SVHR1907\_cable\_routes\_2026-03-25.csv

[Open the file](inputs/SVHR1907_cable_routes_2026-03-25.csv) · CSV table, 8 KB

| route\_id | device | segment | from | to | run\_in | length\_m | cable | status | remark |
|---|---|---|---|---|---|---|---|---|---|
| RSI-LG | Rail surface, left gauge | 1 | Device | Surface box L exit | inside box | 0.85 | Camera Link CVX-CL26 | in service |   |
| RSI-LG | Rail surface, left gauge | 2 | Surface box L exit | GP-A | underfloor conduit | 2.55 | Camera Link CVX-CL26 | in service |   |
| RSI-LG | Rail surface, left gauge | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Camera Link CVX-CL26 | in service |   |
| RSI-LG | Rail surface, left gauge | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Camera Link CVX-CL26 | in service |   |
| RSI-LF | Rail surface, left field | 1 | Device | Surface box L exit | inside box | 1.15 | Camera Link CVX-CL26 | in service |   |
| RSI-LF | Rail surface, left field | 2 | Surface box L exit | GP-A | underfloor conduit | 2.55 | Camera Link CVX-CL26 | in service |   |
| RSI-LF | Rail surface, left field | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Camera Link CVX-CL26 | in service |   |
| RSI-LF | Rail surface, left field | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Camera Link CVX-CL26 | in service |   |
| RSI-RG | Rail surface, right gauge | 1 | Device | Surface box R exit | inside box | 0.90 | Camera Link CVX-CL26 | in service | conduit passes round brake reservoir |
| RSI-RG | Rail surface, right gauge | 2 | Surface box R exit | GP-A | underfloor conduit | 4.25 | Camera Link CVX-CL26 | in service |   |
| RSI-RG | Rail surface, right gauge | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Camera Link CVX-CL26 | in service |   |
| RSI-RG | Rail surface, right gauge | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Camera Link CVX-CL26 | in service |   |
| RSI-RF | Rail surface, right field | 1 | Device | Surface box R exit | inside box | 1.25 | Camera Link CVX-CL26 | in service |   |
| RSI-RF | Rail surface, right field | 2 | Surface box R exit | GP-A | underfloor conduit | 4.25 | Camera Link CVX-CL26 | in service |   |
| RSI-RF | Rail surface, right field | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Camera Link CVX-CL26 | in service |   |
| RSI-RF | Rail surface, right field | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Camera Link CVX-CL26 | in service |   |
| JB-L1 | Joint bar, left 1 | 1 | Device | Joint-bar box L exit | inside box | 0.90 | Coax CVX-6B | in service |   |
| JB-L1 | Joint bar, left 1 | 2 | Joint-bar box L exit | GP-A | underfloor conduit | 8.10 | Coax CVX-6B | in service |   |
| JB-L1 | Joint bar, left 1 | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | in service |   |
| JB-L1 | Joint bar, left 1 | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | in service |   |
| JB-L2 | Joint bar, left 2 | 1 | Device | Joint-bar box L exit | inside box | 1.10 | Coax CVX-6B | in service |   |
| JB-L2 | Joint bar, left 2 | 2 | Joint-bar box L exit | GP-A | underfloor conduit | 8.10 | Coax CVX-6B | in service |   |
| JB-L2 | Joint bar, left 2 | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | in service |   |
| JB-L2 | Joint bar, left 2 | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | in service |   |
| JB-R1 | Joint bar, right 1 | 1 | Device | Joint-bar box R exit | inside box | 0.90 | Coax CVX-6B | in service |   |
| JB-R1 | Joint bar, right 1 | 2 | Joint-bar box R exit | GP-A | underfloor conduit | 8.40 | Coax CVX-6B | in service |   |
| JB-R1 | Joint bar, right 1 | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | in service |   |
| JB-R1 | Joint bar, right 1 | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | in service |   |
| JB-R2 | Joint bar, right 2 | 1 | Device | Joint-bar box R exit | inside box | 1.00 | Coax CVX-6B | in service |   |
| JB-R2 | Joint bar, right 2 | 2 | Joint-bar box R exit | GP-A | underfloor conduit | 8.40 | Coax CVX-6B | in service |   |
| JB-R2 | Joint bar, right 2 | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | in service |   |
| JB-R2 | Joint bar, right 2 | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | in service |   |
| TF-L | Tie and fastener, left | 1 | Device | Forward tie box L exit | inside box | 0.80 | Coax CVX-6B | proposed | two links, CH1 and CH2, same route |
| TF-L | Tie and fastener, left | 2 | Forward tie box L exit | GP-A | underfloor conduit | 7.90 | Coax CVX-6B | proposed |   |
| TF-L | Tie and fastener, left | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | proposed |   |
| TF-L | Tie and fastener, left | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | proposed |   |
| TF-R | Tie and fastener, right | 1 | Device | Forward tie box R exit | inside box | 0.90 | Coax CVX-6B | proposed | two links, CH1 and CH2, same route |
| TF-R | Tie and fastener, right | 2 | Forward tie box R exit | GP-A | underfloor conduit | 8.10 | Coax CVX-6B | proposed |   |
| TF-R | Tie and fastener, right | 3A | GP-A | Rack R1 floor entry | floor trunking | 2.80 | Coax CVX-6B | proposed |   |
| TF-R | Tie and fastener, right | 3B | GP-A | Rack R2 floor entry | floor trunking | 4.70 | Coax CVX-6B | proposed |   |
| GPR-L | Radar antenna, left | 1 | Device | Antenna sled, B end exit | inside box | 1.60 | Coax SUB-LMR | proposed |   |
| GPR-L | Radar antenna, left | 2 | Antenna sled, B end exit | GP-B | underfloor conduit | 6.60 | Coax SUB-LMR | proposed |   |
| GPR-L | Radar antenna, left | 3A | GP-B | Rack R1 floor entry | floor trunking | 7.50 | Coax SUB-LMR | proposed |   |
| GPR-L | Radar antenna, left | 3B | GP-B | Rack R2 floor entry | floor trunking | 3.80 | Coax SUB-LMR | proposed |   |
| GPR-C | Radar antenna, centre | 1 | Device | Antenna sled, B end exit | inside box | 1.80 | Coax SUB-LMR | proposed |   |
| GPR-C | Radar antenna, centre | 2 | Antenna sled, B end exit | GP-B | underfloor conduit | 6.60 | Coax SUB-LMR | proposed |   |
| GPR-C | Radar antenna, centre | 3A | GP-B | Rack R1 floor entry | floor trunking | 7.50 | Coax SUB-LMR | proposed |   |
| GPR-C | Radar antenna, centre | 3B | GP-B | Rack R2 floor entry | floor trunking | 3.80 | Coax SUB-LMR | proposed |   |
| GPR-R | Radar antenna, right | 1 | Device | Antenna sled, B end exit | inside box | 2.00 | Coax SUB-LMR | proposed |   |
| GPR-R | Radar antenna, right | 2 | Antenna sled, B end exit | GP-B | underfloor conduit | 6.60 | Coax SUB-LMR | proposed |   |
| GPR-R | Radar antenna, right | 3A | GP-B | Rack R1 floor entry | floor trunking | 7.50 | Coax SUB-LMR | proposed |   |
| GPR-R | Radar antenna, right | 3B | GP-B | Rack R2 floor entry | floor trunking | 3.80 | Coax SUB-LMR | proposed |   |
| LID-F | Roof lidar, front | 1 | Device | Roof mount A end exit | inside box | 0.60 | Category 6A | proposed |   |
| LID-F | Roof lidar, front | 2 | Roof mount A end exit | RE-1 | roof duct | 5.80 | Category 6A | proposed |   |
| LID-F | Roof lidar, front | 3A | RE-1 | Rack R1 floor entry | floor trunking | 3.20 | Category 6A | proposed |   |
| LID-F | Roof lidar, front | 3B | RE-1 | Rack R2 floor entry | floor trunking | 5.10 | Category 6A | proposed |   |
| LID-R | Roof lidar, rear | 1 | Device | Roof mount B end exit | inside box | 0.60 | Category 6A | proposed |   |
| LID-R | Roof lidar, rear | 2 | Roof mount B end exit | RE-1 | roof duct | 11.40 | Category 6A | proposed |   |
| LID-R | Roof lidar, rear | 3A | RE-1 | Rack R1 floor entry | floor trunking | 3.20 | Category 6A | proposed |   |

… (13 more rows in the original file)

## TEC-620-TR\_SRV-4U\_technical\_reference\_extract.pdf

[Open the file](inputs/TEC-620-TR_SRV-4U_technical_reference_extract.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
TEC-620-TR issue 7, extract. Copyright Tamarack Embedded Computing.
Page 1
SRV-4U / TMB-620
4U single-socket industrial computer: technical reference (extract)
Tamarack Embedded Computing  |  Document TEC-620-TR, issue 7  |  Sections 2, 3, 4, 6 and 9
2  Chassis
The SRV-4U is a 19-inch, 4U (177.8 mm) front-to-rear cooled chassis for the TMB-620 motherboard. It is supplied with
ball-bearing slides and a hinged cable-management arm.
Item
Value
Width x height x depth
430 x 177.8 x 530 mm (body); slides for 600 to 800 mm rack depth
Mass, chassis with board, PSUs, memory and
fans, no cards
23.5 kg
Slides and cable arm, per set
3.4 kg
Expansion openings
7 full-height; no eighth opening beyond Slot 7
Internal 2.5-inch bays
2, SATA, behind the front bezel (shipped empty)
Power supplies
2 x 1100 W redundant; two 8-pin PCIe auxiliary leads
Shock / vibration
EN 61373 Category 1, Class B, on slides with retention bracket fitted
Operating temperature
0 to 50 C at inlet, 8 to 90 % RH non-condensing
2.4  Rear view
PSU B
1100 W
hot-swap
PSU A
1100 W
hot-swap
Mgmt LAN (1GbE)
LAN1 / LAN2 (1GbE)
USB 3.2 x4
VGA / DP (BMC)
COM1
1
S1
2
S2
3
S3
4
S4
5
S5
6
S6
7
S7
Bracket pitch 20.32 mm. Seven openings. Slot 1 is nearest the processor; Slot 7 is nearest the chassis side wall.
Figure 2-3. Rear view of SRV-4U, expansion openings numbered as printed on the board.

--- page 2 of 4 ---
TEC-620-TR issue 7, extract. Copyright Tamarack Embedded Computing.
Page 2
3  Expansion slots and storage connections
Table 3-1. Expansion slots
Slot
Connector length
Lanes wired
Generation
Root
Max. card length
Notes
1
x16
x16
Gen4
CPU
340 mm
3
2
x1 (closed end)
x1
Gen3
PCH
340 mm
3
x16
x16 or x8
Gen4
CPU
340 mm
1, 3
4
x16
x8
Gen4
CPU
340 mm
1, 3
5
x16
x16
Gen4
CPU
340 mm
3, 4
6
x8
x1
Gen3
PCH
340 mm
2
7
x16
x8
Gen4
CPU
190 mm
5
1.  Slots 3 and 4 share sixteen lanes. With Slot 4 empty, Slot 3 has x16. With a card detected in Slot 4, each slot has x8.
2.  Slot 6 shares a PCH port with M.2_2. Slot 6 is disabled when a module is fitted in M.2_2.
3.  Double-width cards are accepted in Slots 1, 3 and 5 and cover the next higher slot and its opening.
4.  See Table 3-2 for lane division by board revision.
5.  Card length in Slot 7 is limited by the front fan wall bracket.
Table 3-2. Lane division (set in firmware, Advanced > PCIe > Slot Configuration)
Slot
Settings offered
Factory default
1
x16; x8/x8
x16
3 (Slot 4 empty)
x16; x8/x8; x4/x4/x4/x4
x16
3 (Slot 4 in use)
x8; x4/x4
x8
4
x8; x4/x4
x8
5, board revision B.00 and later
x16; x8/x8; x4/x4/x4/x4
x16
5, board revision A.xx
x16; x8/x8
x16
7
x8; x4/x4
x8
The revision is printed on the white label beside the battery. The revision A and revision B boards have different lane
strapping on Slot 5; the two cannot be interchanged by firmware update. All other functions are the same.

--- page 3 of 4 ---
TEC-620-TR issue 7, extract. Copyright Tamarack Embedded Computing.
Page 3
3.3  Block diagram
Processor (1 socket)
64 lanes PCIe Gen4
Platform controller hub
(PCH)
DMI: Gen3 x4
Slot 1   x16
Slot 5   x16
M.2_1   x4
x8 / x8
switch
Slot 3
Slot 4
x16
Slot 7   x8
Slot 2   x1 (Gen3)
LAN1 / LAN2 / USB / COM
port
select
Slot 6  x1
M.2_2  x4
SATA 6G  x6
Figure 3-4. TMB-620 I/O connections.
4  System volume
The operating system volume may be a single device or a firmware-mirrored pair. Mirrored pairs are formed from two devices
of one kind: M.2_1 with M.2_2, or two drives in the internal 2.5-inch SATA bays. A pair that mixes M.2 and SATA devices is
not supported. An existing volume can be moved between pairs by image copy; allow about 40 minutes per computer.
Connector
Type
Root
Remark
M.2_1
2280, PCIe x4 Gen4 or SATA
CPU
Under the Slot 1 heat shield
M.2_2
2280, PCIe x4 Gen3 or SATA
PCH
Between Slots 5 and 6; see Table 3-1 note 2. SATA modules
occupy the port in the same way
SATA 0 to 5
6 Gb/s
PCH
Bays use SATA 0 and 1; leads are supplied in the chassis
6  Cooling
Three 120 mm fans draw air through the front filter. Fit blanking brackets in every unused opening. Double-width cards with
their own blower exhaust through the bracket. A card in the slot next to a blower intake should leave at least 3 mm clear; all
standard single-width cards do.
9  Service notes
9.1  Moving cards between computers. Record the slot configuration before removing a card. After reassembly, load firmware
defaults, then set the slot configuration and the system-volume mode again: the settings are held on the board and do not
travel with the cards.
9.2  Retention. All cards over 200 mm require the rear-edge support comb (part 620-3317, one supplied with each chassis) in
mobile use.
9.3  Slides. Withdraw one computer at a time. With the computer fully withdrawn the cable arm needs the free loop given in
the installation drawing of the vehicle or building.

--- page 4 of 4 ---
TEC-620-TR issue 7, extract. Copyright Tamarack Embedded Computing.
Page 4
9.4  Revision history of the board
Revision
Serial numbers
Change
A.02
620-01100 to 620-01874
First production
A.04
620-01875 to 620-02690
BMC memory part changed
B.00
620-02691 to 620-03310
Slot 5 strapping; second fan-tach header
B.02
620-03311 to 620-04105
Audio header removed
B.03
620-04106 onward
TPM 2.0 part changed
```

## TI-26-014\_Encl\_B\_approved\_equipment.xlsx

[Open the file](inputs/TI-26-014_Encl_B_approved_equipment.xlsx) · Excel workbook, 8 KB

**Sheet: Equipment**

| Equipment approved for use on car SVHR 1907 |   |   |   |   |   |
|---|---|---|---|---|---|
| SVHR Track Inspection &amp; Testing. TI-26-014 Enclosure B. Issued 2 April 2026. |   |   |   |   |   |
| Delivery times are in calendar weeks from receipt of order to Springwells, Detroit. Confirmed by suppliers 30 March 2026. |   |   |   |   |   |
| Item | Description | Maker | On hand at Saginaw | Delivery, weeks | Remarks |
| E-01 | SRV-4U computer, TMB-620 board, single socket, 7 slots, 4U, 530 mm | Tamarack | 1 (the spare) | 22 | New computers are built with the current board |
| E-02 | SRV-4U/740D computer, dual socket, 11 slots, 4U, body depth 737 mm, 38.0 kg | Tamarack | 0 | 18 |   |
| E-03 | SRV-2U/315 computer, single socket, 2U, 3 full-height slots, body depth 480 mm, 15.6 kg + slides 2.8 kg | Tamarack | 0 | 9 |   |
| E-04 | TMB-620 motherboard, rev. B.03 | Tamarack | 0 | 20 |   |
| E-05 | AX-4500B graphics processor | Arcadia | 0 | 4 |   |
| E-06 | QM-4 drive carrier with cassette | Norwood | 0 | 3 | Three cassette sets in rotation |
| E-07 | LG-CL2 Camera Link frame grabber | Lindqvist | 0 | 5 |   |
| E-08 | LG-CXP4 CoaXPress frame grabber | Lindqvist | 0 | 4 |   |
| E-09 | LS-SYNC encoder and trigger card | Lindqvist | 0 | 3 |   |
| E-10 | GD-300 radar digitizer with antenna set and 15 m antenna cables | Subterra | 1 set |   | Purchased with radar |
| E-11 | N10-T2 network card | Norwood | 1 |   | Purchased with lidar |
| E-12 | SR-422/4 serial card | Norwood | 0 | 2 |   |
| E-13 | LX-4096C tie and fastener camera | Optreva | 2 |   | Purchased 2025 |
| E-14 | Factory conversion of LS-4096M camera head from Camera Link to CoaXPress, per camera | Optreva | n/a | 14 | Camera returned to maker |
| E-15 | SATA 2.5-inch solid-state drive, 480 GB, industrial | Norwood | 8 | 1 |   |

**Sheet: Cables**

| Cables approved for use on car SVHR 1907 |   |   |   |   |   |
|---|---|---|---|---|---|
| SVHR Track Inspection &amp; Testing. TI-26-014 Enclosure B. Issued 2 April 2026. |   |   |   |   |   |
| Delivery times are in calendar weeks from receipt of order to Springwells, Detroit. Confirmed by suppliers 30 March 2026. |   |   |   |   |   |
| Item | Description | Lengths offered | On hand at Saginaw | Delivery, weeks | Remarks |
| K-01 | CVX-CL26 Camera Link assembly | 0.5 m steps, 3.0 to 15.0 m | 0 | 6 | Made to order; not returnable |
| K-02 | CVX-6B coaxial assembly, BNC-BNC | 10, 12, 14, 16, 18, 20 m | 0 | 2 |   |
| K-03 | Category 6A, screened, field-terminated | reel | 1 reel |   |   |
| K-04 | RS-422 screened, DE-9 to DE-9 | 1, 2, 4, 6 m | 3 of each |   |   |

## TI-26-014\_Encl\_C\_card\_data\_sheets.pdf

[Open the file](inputs/TI-26-014_Encl_C_card_data_sheets.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
TI-26-014 Enclosure C. Manufacturers' data reproduced for use on car SVHR 1907.
Page 1
Interface and processing cards
Data sheets for cards fitted or offered on car SVHR 1907
Collected by A. Novak, SVHR Track Inspection & Testing, March 2026. Document TI-26-014,
Enclosure C
C1  LG-CL2 Camera Link frame grabber
Lindqvist Imaging AB, data sheet LG-CL2 rev. 9
Two-connector Camera Link receiver with hardware trigger input from the LS-SYNC ribbon.
Characteristic
Value
Bus
PCI Express Gen2 x4; needs all four lanes for rated throughput of 1.5 GB/s
Connectors
Two MDR-26
Configurations
Base: one or two cameras, one connector each. Medium or Full: one camera, both
connectors
Receiver clock
20 to 85 MHz
Size
Full height, single width, 175 mm long
Power / mass
14 W from slot; 0.25 kg
Trigger
Ribbon header to LS-SYNC, lead LS-RB7 reaches any slot in a 7-slot chassis
The two cables of a Medium or Full connection must be of one type and one length.
C2  LG-CXP4 CoaXPress frame grabber
Lindqvist Imaging AB, data sheet LG-CXP4 rev. 5
Four-link CoaXPress receiver. Links may be used one per camera or grouped for a faster camera.
Characteristic
Value
Bus
PCI Express Gen3 x8 (works at x4 with reduced throughput; x1 not supported)
Links
4 x CXP-6, 6.25 Gb/s line rate each, 75 ohm BNC, power over coax
Size
Full height, single width, 241 mm long
Power / mass
22 W from slot plus 6-pin lead (supplied, from SATA power); 0.35 kg
Trigger
Ribbon header to LS-SYNC
C3  LS-SYNC encoder and trigger card
Lindqvist Imaging AB, data sheet LS-SYNC rev. 4
Receives a quadrature encoder over RS-422 and issues line triggers to the grabbers in the same computer. A fractional
divider sets any trigger pitch from 0.1 to 10 mm.
Characteristic
Value
Bus
PCI Express Gen2 x1
Encoder input
A, B, Z differential, RS-422; 5 MHz maximum; DE-9 in and DE-9 through for onward
connection
Jumper JP2
120 ohm across each of the A, B and Z pairs. Supplied fitted
Receiver loading
One unit load
Size
Full height, single width, 120 mm long
Power / mass
4 W; 0.15 kg

--- page 2 of 3 ---
TI-26-014 Enclosure C. Manufacturers' data reproduced for use on car SVHR 1907.
Page 2
C4  AX-4500B graphics processor
Arcadia Compute, short-form data
Single-GPU compute card used by the railway's image software for detection and for compression of recorded images.
Characteristic
Value
Bus
PCI Express Gen4 x16; software qualified at x16 and x8
Memory
24 GB
Cooling
Own blower, exhausts at bracket
Size
Full height, double width, 267 mm long
Power / mass
230 W; one 8-pin lead; 1.70 kg
C5  QM-4 removable drive carrier
Norwood Storage, data sheet QM-4
Carries the four-drive image cassette. The cassette withdraws through the bracket.
Characteristic
Value
Bus
PCI Express Gen4, x16 connector, four independent x4 devices
Drives
4 x 7.68 TB NVMe in cassette QM-4C
Electronics
Passive. No switch or bridge device on the card
Size
Full height, single width, 167 mm long
Power / mass
45 W from slot; 0.60 kg with cassette
C6  GD-300 radar digitizer
Subterra Instruments, data sheet GD-300 rev. B
Three-channel digitizer and antenna controller for ground-penetrating radar.
Characteristic
Value
Bus
PCI Express Gen2 x8; needs x4 or wider
Antenna cable
SUB-LMR coaxial set, 15.0 m maximum from antenna to card; receiver gain is calibrated
only to this length
Encoder
Ribbon header to LS-SYNC
Size
Full height, full length, single width, 312 mm long
Power / mass
28 W; 0.45 kg
C7  N10-T2 network card
Norwood Storage, short-form data
Two-port 10GBASE-T adapter. Used here for the two roof lidar units, 1.4 Gb/s each.
Characteristic
Value
Bus
PCI Express Gen3 x8
Ports
2 x RJ45, 10GBASE-T, Category 6A to 100 m
Size
Full or low profile, single width, 167 mm long
Power / mass
11 W; 0.20 kg

--- page 3 of 3 ---
TI-26-014 Enclosure C. Manufacturers' data reproduced for use on car SVHR 1907.
Page 3
C8  SR-422/4 serial card
Norwood Storage, short-form data
Four isolated RS-422 ports. Serves the inertial unit and the track-geometry transducer unit.
Characteristic
Value
Bus
PCI Express Gen1 x1
Ports
4 x RS-422, isolated, 921.6 kbaud
Size
Full height, single width, 168 mm long
Power / mass
5 W; 0.20 kg
```

## TI-26-014\_Encl\_D\_cameras\_and\_cables.pdf

[Open the file](inputs/TI-26-014_Encl_D_cameras_and_cables.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TI-26-014 Enclosure D. Manufacturers' data reproduced for use on car SVHR 1907.
Page 1
Cameras and camera cables
Data sheets, car SVHR 1907. Document TI-26-014, Enclosure D
D1  Optreva LS-4096M monochrome line-scan camera (rail surface)
Four are mounted under the A truck and view the gauge and field sides of each rail head. The cameras have been in service
since 2021 and are in calibration to October 2026.
Characteristic
Value
Pixels per line
4096, 8 bit
Interface
Camera Link; two MDR-26 connectors, CL1 and CL2. Base uses CL1 only; Medium and Full use
CL1 and CL2
Pixel clock
40, 65 or 85 MHz, selectable
Line readout
(pixels per line / taps, rounded up) + 24 clocks line overhead
Trigger
External, one pulse per line
Settings
Stored in camera; changed over the serial channel of the link, no hardware change
Supply
12 to 24 V DC, separate M12 lead
Table D1-2. Output configurations
Configuration
Taps x bits
Pixel clock choices
Connectors used
Base
3 x 8
40 / 65 / 85 MHz
CL1
Medium
4 x 8
40 / 65 / 85 MHz
CL1 + CL2
Full
8 x 8
40 / 65 / 85 MHz
CL1 + CL2
D2  Optreva LX-6144M monochrome line-scan camera (joint bar)
Four, two per rail, in the joint-bar boxes. 6144 pixels per line, 8 bit. CoaXPress CXP-6, one link. Maximum 95,000 lines per
second.
D3  Optreva LX-4096C colour line-scan camera (tie and fastener)
Two, one per rail, in the forward tie boxes. 4096 pixels per line, 3 x 8 bit colour. CoaXPress CXP-6, two links per camera
(CH1 and CH2 to one grabber). Maximum 98,000 lines per second. Purchased by the railway; on the shelf at Saginaw.

--- page 2 of 2 ---
TI-26-014 Enclosure D. Manufacturers' data reproduced for use on car SVHR 1907.
Page 2
D4  Corvane CVX-CL26 Camera Link cable
High-flex MDR-26 to MDR-26 assembly, 13.1 mm jacket, rated for drag chain and vehicle use. Made to order in 0.5 m steps.
Minimum bend radius 79 mm moving, 53 mm fixed.
Table D4-1. Maximum length of assembly, metres
Pixel clock
Base
Medium
Full
40 MHz
15.0
13.0
13.0
65 MHz
12.0
9.5
9.5
85 MHz
10.0
7.5
7.5
Lengths are connector to connector, in one piece. Couplers and repeaters are not approved for use with this assembly. Every
assembly is tested at the length and clock on its label.
D5  Corvane CVX-6B coaxial assembly
75 ohm, 6.9 mm jacket (RG-6 class), BNC both ends, low-loss foam dielectric. For CoaXPress CXP-6 links. Stock lengths 10,
12, 14, 16, 18 and 20 m. Minimum bend radius 35 mm fixed.
D6  Encoder
Axle-end optical encoder, 2,500 pulses per revolution, A, B and Z differential outputs to RS-422, on the non-driven axle of the
A truck; 36-inch wheel. Output passes through the encoder conditioner in rack R1 (one isolated RS-422 output).
```

## TI-26-014\_Encl\_E\_graphics\_load\_runs.csv

[Open the file](inputs/TI-26-014_Encl_E_graphics_load_runs.csv) · CSV table, 6 KB

| run | date | time | stream | cameras | camera\_type | computer | speed\_mph | line\_pitch\_mm | gpu\_load\_pct\_1min\_mean | gpu\_memory\_gb | gpu\_temp\_c |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 311 | 2026-02-24 | 09:12 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.2 | 13.7 | 64 |
| 311 | 2026-02-24 | 09:13 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.7 | 13.5 | 63 |
| 311 | 2026-02-24 | 09:14 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 33.3 | 13.6 | 63 |
| 311 | 2026-02-24 | 09:15 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.6 | 13.6 | 63 |
| 311 | 2026-02-24 | 09:16 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 33.1 | 13.5 | 63 |
| 311 | 2026-02-24 | 09:17 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.5 | 13.7 | 64 |
| 311 | 2026-02-24 | 09:18 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 33.4 | 13.6 | 63 |
| 311 | 2026-02-24 | 09:19 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.3 | 13.5 | 63 |
| 311 | 2026-02-24 | 09:20 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 33.3 | 13.7 | 64 |
| 311 | 2026-02-24 | 09:21 | RSI | 4 | LS-4096M | ACQ-1 | 30 | 0.50 | 32.6 | 13.6 | 63 |
| 312 | 2026-02-24 | 10:12 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 49.7 | 13.6 | 66 |
| 312 | 2026-02-24 | 10:13 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 48.7 | 13.6 | 65 |
| 312 | 2026-02-24 | 10:14 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 50.0 | 13.6 | 67 |
| 312 | 2026-02-24 | 10:15 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 48.7 | 13.5 | 65 |
| 312 | 2026-02-24 | 10:16 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 49.5 | 13.6 | 67 |
| 312 | 2026-02-24 | 10:17 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 49.0 | 13.7 | 66 |
| 312 | 2026-02-24 | 10:18 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 48.9 | 13.6 | 66 |
| 312 | 2026-02-24 | 10:19 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 49.5 | 13.7 | 65 |
| 312 | 2026-02-24 | 10:20 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 49.4 | 13.5 | 66 |
| 312 | 2026-02-24 | 10:21 | RSI | 4 | LS-4096M | ACQ-1 | 45 | 0.50 | 48.6 | 13.6 | 66 |
| 313 | 2026-02-24 | 11:12 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.3 | 13.6 | 70 |
| 313 | 2026-02-24 | 11:13 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.1 | 13.6 | 68 |
| 313 | 2026-02-24 | 11:14 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.7 | 13.6 | 68 |
| 313 | 2026-02-24 | 11:15 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 64.8 | 13.6 | 70 |
| 313 | 2026-02-24 | 11:16 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.5 | 13.7 | 69 |
| 313 | 2026-02-24 | 11:17 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.8 | 13.6 | 68 |
| 313 | 2026-02-24 | 11:18 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.9 | 13.5 | 69 |
| 313 | 2026-02-24 | 11:19 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.9 | 13.6 | 68 |
| 313 | 2026-02-24 | 11:20 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 66.1 | 13.6 | 69 |
| 313 | 2026-02-24 | 11:21 | RSI | 4 | LS-4096M | ACQ-1 | 60 | 0.50 | 65.9 | 13.6 | 68 |
| 314 | 2026-02-25 | 09:12 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 29.7 | 13.1 | 63 |
| 314 | 2026-02-25 | 09:13 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 29.5 | 13.1 | 62 |
| 314 | 2026-02-25 | 09:14 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 30.3 | 13.1 | 63 |
| 314 | 2026-02-25 | 09:15 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 29.9 | 13.0 | 63 |
| 314 | 2026-02-25 | 09:16 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 30.5 | 13.1 | 63 |
| 314 | 2026-02-25 | 09:17 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 29.8 | 13.1 | 63 |
| 314 | 2026-02-25 | 09:18 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 30.4 | 13.2 | 64 |
| 314 | 2026-02-25 | 09:19 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 30.3 | 13.1 | 62 |
| 314 | 2026-02-25 | 09:20 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 29.2 | 13.2 | 63 |
| 314 | 2026-02-25 | 09:21 | JB | 4 | LX-6144M | ACQ-2 | 30 | 0.50 | 30.4 | 13.0 | 62 |
| 315 | 2026-02-25 | 10:12 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 45.7 | 13.2 | 65 |
| 315 | 2026-02-25 | 10:13 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 45.8 | 13.1 | 66 |
| 315 | 2026-02-25 | 10:14 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.4 | 13.2 | 65 |
| 315 | 2026-02-25 | 10:15 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.6 | 13.1 | 65 |
| 315 | 2026-02-25 | 10:16 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 45.7 | 13.0 | 65 |
| 315 | 2026-02-25 | 10:17 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 45.5 | 13.1 | 66 |
| 315 | 2026-02-25 | 10:18 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.3 | 13.0 | 65 |
| 315 | 2026-02-25 | 10:19 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.9 | 13.1 | 66 |
| 315 | 2026-02-25 | 10:20 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.7 | 13.1 | 66 |
| 315 | 2026-02-25 | 10:21 | JB | 4 | LX-6144M | ACQ-2 | 45 | 0.50 | 44.4 | 13.1 | 66 |
| 316 | 2026-02-25 | 11:12 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.1 | 13.2 | 69 |
| 316 | 2026-02-25 | 11:13 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 58.9 | 13.2 | 68 |
| 316 | 2026-02-25 | 11:14 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.5 | 13.2 | 68 |
| 316 | 2026-02-25 | 11:15 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.4 | 13.0 | 68 |
| 316 | 2026-02-25 | 11:16 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.3 | 13.0 | 68 |
| 316 | 2026-02-25 | 11:17 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.4 | 13.1 | 68 |
| 316 | 2026-02-25 | 11:18 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.3 | 13.2 | 69 |
| 316 | 2026-02-25 | 11:19 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 60.3 | 13.1 | 68 |
| 316 | 2026-02-25 | 11:20 | JB | 4 | LX-6144M | ACQ-2 | 60 | 0.50 | 59.3 | 13.2 | 68 |

… (31 more rows in the original file)

## TI-26-014\_Requirements\_issue\_2.docx

[Open the file](inputs/TI-26-014_Requirements_issue_2.docx) · Word document, 40 KB

**SAGINAW VALLEY & HURON RAILWAY**

Engineering Department, Track Inspection & Testing

**MEMORANDUM OF REQUIREMENTS TI-26-014**

| **Subject** | **Inspection car SVHR 1907: computers and sensors for 80 mph service**               |
|-------------|--------------------------------------------------------------------------------------|
| Prepared    | A. Novak, Instrumentation Engineer                                                   |
| Approved    | K. Cox, Manager, Track Inspection & Testing                                          |
| Issue       | 2, 2 April 2026 (replaces issue 1 of 6 March 2026)                                   |
| Enclosures  | B approved equipment; C card data sheets; D cameras and cables; E graphics load runs |

#### 1 Purpose

Car 1907 was built by Springwells Car & Equipment in 2014 under job 4471 and now inspects at up to 60 mph. From 1 August 2026 it is to run in passenger train paths at 80 mph. At the same time three systems are added. This memorandum states what the instrument compartment must do after the June 2026 shop visit.

#### 2 Systems to be carried

| **System**                       | **Sensors**                                         | **Line pitch at 80 mph** | **State**  |
|----------------------------------|-----------------------------------------------------|--------------------------|------------|
| Rail surface                     | 4 LS-4096M cameras: gauge and field side, each rail | 0.50 mm                  | In service |
| Joint bar                        | 4 LX-6144M cameras, two per rail                    | 0.50 mm                  | In service |
| Tie and fastener                 | 2 LX-4096C cameras, one per rail                    | 0.50 mm                  | New        |
| Ground-penetrating radar         | 3 antennas on B-end sled; GD-300 digitizer          | n/a                      | New        |
| Clearance lidar                  | 2 roof units; N10-T2 card                           | n/a                      | New        |
| Inertial unit and track geometry | 2 RS-422 units; SR-422/4 card                       | n/a                      | In service |

The line pitches are fixed by the detection agreement with the passenger operator. They are not open to change at any speed.

#### 3 Requirements

3.1 Speed. All systems shall work together at any speed to 80 mph.

3.2 Line-rate margin. Each line-scan camera, with its link, shall be capable of at least 10 % more lines per second than the required pitch demands at 80 mph. The margin covers wheel wear and overspeed. It applies to the camera and its link only.

3.3 Processing. Images are processed, compressed and recorded in the computer that receives them. Graphics load varies in proportion to line rate (Enclosure E). Sustained load on any graphics processor shall not be above 90 % at 80 mph. Radar, lidar, inertial and geometry data do not use the graphics processor.

3.4 Recording. Each computer shall carry one QM-4 carrier with its complete four-drive cassette, arranged as two mirrored pairs. Images are compressed 8:1. The crew exchanges cassettes once in a 10-hour day.

3.5 Triggering. Each computer shall have its own LS-SYNC card on the encoder line. The data of every system are referred to the encoder.

3.6 Loss of a computer. After the loss of any one computer, at least one rail-surface view of each rail shall still be recorded.

3.7 System volume. Every computer shall keep a mirrored system volume.

3.8 Connection of cards. Interface cards shall be fitted directly in the expansion slots of the computer. Risers, external expansion units, and USB or network converters in place of a card are not accepted on this car.

3.9 Number of computers. Three computers are carried. The budget authority for the June visit does not extend to a fourth, and the matter could not return to the Board before October. The type of each computer may be proposed from Enclosure B, or from those the railway already holds.

3.10 Railway radio and PTC equipment. Positions U15 to U17 of rack R1 are held for the railway and shall be left clear. Allow 14.0 kg there, at mid-height of the space, in all calculations.

3.11 Racks. Total mass of either rack, including frame and the allowance in 3.10, shall not be above 190 kg. The combined centre of gravity shall not be above 0.47 m from the compartment floor. These are the ratings of the isolators (W. Phillips, Springwells, letter of 18 February 2026). Treat each item as having its centre of gravity at its mid-height. Each rack keeps its own UPS and PDU, which supply that rack only.

3.12 Cable length. Minimum length is the surveyed route to the rack floor entry, plus the height from the compartment floor to the mid-height of the computer, plus 0.90 m for the loop in the cable arm. The computers are to be withdrawn on their slides for service without any cable being disconnected.

3.13 Car body. No new holes are to be made in the floor or roof.

#### 4 Preferences

The railway would also like the following. They carry less weight than section 3.

4.1 One open, usable expansion slot in each computer for later growth.

4.2 Equipment other than the computers left in its present rack position.

4.3 Cables now in the car re-used.

4.4 A spare computer at Saginaw which can take the place of any of the three on the car without loss of function.

#### 5 Dates

| **Event**                                      | **Date**                             |
|------------------------------------------------|--------------------------------------|
| Layout proposal received by SVHR               | Friday 17 April 2026                 |
| Earliest date on which SVHR can release orders | Monday 20 April 2026                 |
| All material at Springwells, Detroit           | Monday 1 June 2026                   |
| Car in shop                                    | Monday 8 June to Friday 26 June 2026 |
| Trials at 80 mph                               | Week of 13 July 2026                 |

#### 6 Notes from suppliers

Optreva's field representative (telephone, 19 March) suggested changing the rail surface cameras to Medium configuration, four taps at 85 MHz, for the higher speed. Optreva can also convert the camera heads to CoaXPress at its works; see Enclosure B. The railway has not studied either proposal.
