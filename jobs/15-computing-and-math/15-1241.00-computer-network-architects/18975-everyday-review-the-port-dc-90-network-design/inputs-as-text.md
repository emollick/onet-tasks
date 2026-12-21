# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-12-08\_BMT\_90pct\_transmittal.eml

[Open the file](inputs/2026-12-08_BMT_90pct_transmittal.eml) · email, 2 KB

```
From: Josiah Kaplan <jkaplan@bigmaumelletech.com>
To: Bernice Salazar <bernice.salazar@pruittdelmar.com>
Cc: Deepa Diaz <ddiaz@bigmaumelletech.com>, Kavita Sullivan <kavita.sullivan@pruittdelmar.com>
Date: Tue, 08 Dec 2026 10:52:14 -0600
Subject: Port DC network: 90% design, Rev C, for your review

Bernice,

The 90% design package for the Port DC network is ready for your review:

  - PortDC_90pct_Design_Narrative_RevC.pdf (narrative, with drawing T-101 at the back)
  - PortDC_90pct_Schedules_RevC.xlsx (S-1 to S-7)
  - BMT_Quote_Q26-1187.xlsx (quote, circuits, adds and deducts)

Main changes since the 60% set:

  - Device counts and WAN traffic updated to your version 1.3 requirements.
  - Fleet shop and yard added on their own telecom room, IDF-6.
  - One AP model across all of the warehouse zones, to simplify spares.
  - Door access control now has its own VLAN, as David Vega asked.

Nothing has been ordered. Deepa can split the purchase order by line, so anything your review clears can go on December 21 and the rest can follow. Changes to the drawings take us about a week after we have your comments. The conditioned enclosures have the longest lead time, at 9 weeks.

Please send comments on your NA-104 form by Thursday, December 17, and we will answer in the response column.

Thanks,
Josiah Kaplan
Senior Design Engineer
Big Maumelle Technologies, LLC
North Little Rock, AR
```

## BMT\_Quote\_Q26-1187.xlsx

[Open the file](inputs/BMT_Quote_Q26-1187.xlsx) · Excel workbook, 14 KB

**Sheet: Quote**

| Quote Q26-1187: Port DC network, 90% design Rev C |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC, North Little Rock, AR   \|   Quote Q26-1187   \|   December 8, 2026   \|   Valid to January 29, 2027   \|   Prices include freight, exclude sales tax |   |   |   |   |   |   |   |
| To: Pruitt-Delmar Foodservice, Inc., attn. Bernice Salazar      From: Deepa Diaz, Account Manager |   |   |   |   |   |   |   |
| Line | Part | Description | Qty | Unit | Unit price | Extended | Lead time (weeks) |
| Network electronics |   |   |   |   |   |   |   |
| 1 | TN-C7024 | Core switch, 24 x 1/10/25G SFP28 + 4 x 100G, dual power supplies | 2 | ea | 21400 | 42800 | 6 |
| 2 | TN-S4548P | Access switch, 48 x 1/2.5G PoE, 2 x 10G uplink, two 1,100 W supplies | 16 | ea | 7480 | 119680 | 6 |
| 3 | TN-STK-1M | Stacking cable, 1 m | 16 | ea | 95 | 1520 | 6 |
| 4 | TN-SFP10-LR | 10GBASE-LR optic, single-mode | 24 | ea | 285 | 6840 | 4 |
| 5 | TN-DAC10-3M | 10G direct-attach cable, MDF access stack to core | 2 | ea | 85 | 170 | 4 |
| 6 | TN-DAC100-1M | 100G direct-attach cable, core peer link | 2 | ea | 240 | 480 | 4 |
| 7 | TN-R2100 | WAN router, 4 x 10G, IPsec | 2 | ea | 9850 | 19700 | 7 |
| 8 | TN-WC500 | Wireless controller, 250 AP | 2 | ea | 12600 | 25200 | 6 |
|   |   |   |   |   | Subtotal | 216390 |   |
| Wireless |   |   |   |   |   |   |   |
| 9 | TN-A650i | Indoor AP, internal antennas | 22 | ea | 1290 | 28380 | 5 |
| 10 | TN-A650e | Indoor AP, external antenna ports, with antenna set | 66 | ea | 1465 | 96690 | 6 |
| 11 | TN-ANT-D30 | Narrow-beam antenna kit, dry aisles | 30 | ea | 210 | 6300 | 6 |
| 12 | TN-A670x | Hardened AP, with antenna set | 5 | ea | 2405 | 12025 | 8 |
| 13 | TN-LIC-AP5 | AP license and support, 5 year | 93 | ea | 310 | 28830 | 1 |
|   |   |   |   |   | Subtotal | 172225 |   |
| Support |   |   |   |   |   |   |   |
| 14 | TN-SUP5-S45 | Access switch support, 5 year, next business day | 16 | ea | 1150 | 18400 | 1 |
| 15 | TN-SUP5-CORE | Core, router and controller support, 5 year, 4 hour | 1 | lot | 21600 | 21600 | 1 |
|   |   |   |   |   | Subtotal | 40000 |   |
| Power and enclosures |   |   |   |   |   |   |   |
| 16 | VR-3000 | Rack UPS, 3,000 VA / 2,700 W | 6 | ea | 2350 | 14100 | 4 |
| 17 | VR-5000 | Rack UPS, 5,000 VA / 4,500 W | 2 | ea | 4380 | 8760 | 4 |
| 18 | VR-5000-EBM | Battery module for VR-5000 | 2 | ea | 1480 | 2960 | 4 |
| 19 | VR-SNMP | UPS network card | 8 | ea | 265 | 2120 | 4 |
| 20 | RK-42U | Four-post rack, 42U, with PDU | 3 | ea | 1450 | 4350 | 3 |
| 21 | EN-COND-24 | Conditioned telecom enclosure, 24U, IDF-2 to IDF-5 | 4 | ea | 6900 | 27600 | 9 |
| 22 | CB-WALL-12 | Wall cabinet, 12U, IDF-6 | 1 | ea | 1180 | 1180 | 3 |
|   |   |   |   |   | Subtotal | 61070 |   |
| Cabling |   |   |   |   |   |   |   |
| 23 | CAB-6A-DROP | Category 6A drop, installed, tested and labeled | 549 | ea | 268 | 147132 | 3 |
| 24 | PP-6A-48 | Patch panel, 48 port | 15 | ea | 410 | 6150 | 3 |
| 25 | PC-6A | Patch cord, Category 6A | 1098 | ea | 7.5 | 8235 | 3 |
| 26 | FO-OS2-12 | 12-strand OS2 fiber, installed | 10630 | ft | 3.1 | 32953 | 4 |
| 27 | FO-TERM | Fiber termination and test, per cable, both ends | 12 | ea | 620 | 7440 | 4 |
| 28 | SP-OUT | Outdoor Ethernet surge protector, light poles | 5 | ea | 145 | 725 | 3 |
|   |   |   |   |   | Subtotal | 202635 |   |
| Services |   |   |   |   |   |   |   |
| 29 | SV-APMT | AP mounting, warehouse and yard, with lift | 71 | ea | 185 | 13135 | - |
| 30 | SV-CONF | Staging and configuration | 1 | lot | 38400 | 38400 | - |
| 31 | SV-SURV | Predictive design and post-install validation survey | 1 | lot | 16800 | 16800 | - |
| 32 | SV-CUT | Cutover and acceptance testing | 1 | lot | 14200 | 14200 | - |
| 33 | SV-PM | Project management | 1 | lot | 24500 | 24500 | - |
| 34 | SV-DOC | As-built drawings and handover | 1 | lot | 6400 | 6400 | - |
|   |   |   |   |   | Subtotal | 113435 |   |
|   |   |   |   |   | One-time total | 805755 |   |
| Lead time runs from purchase order release. Lines may be released separately at the prices shown. |   |   |   |   |   |   |   |
| Phones, cameras, recorders, door terminals, printers, workstations and handheld devices are furnished by others. |   |   |   |   |   |   |   |

**Sheet: Circuits**

| Monthly circuit charges, 36-month term |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC, North Little Rock, AR   \|   Quote Q26-1187   \|   December 8, 2026   \|   Valid to January 29, 2027   \|   Prices include freight, exclude sales tax |   |   |   |   |   |   |
| Item | Role | Carrier | Service | Down / up | Monthly | Status |
| C-1 | Primary | Rock River Fiber | Ethernet private line to HQ data center with internet | 2 Gbps / 2 Gbps | 3480 | Quoted in base design |
| C-2 | Primary | Rock River Fiber | Ethernet private line to HQ data center with internet | 1 Gbps / 1 Gbps | 2150 | Alternate |
| C-3 | Secondary | MidSouth Cable Business | Business broadband internet | 100 Mbps / 20 Mbps | 329 | Quoted in base design |
| C-4 | Secondary | MidSouth Cable Business | Dedicated fiber internet | 200 Mbps / 200 Mbps | 840 | Alternate |
| C-5 | Secondary | MidSouth Cable Business | Dedicated fiber internet | 300 Mbps / 300 Mbps | 1060 | Alternate |
| C-6 | Secondary | MidSouth Cable Business | Dedicated fiber internet | 500 Mbps / 500 Mbps | 1390 | Alternate |
| C-7 | Out of band | Any | Cellular data plan for console server | n/a | 45 | Alternate, with A-09 |
|   |   |   |   | Base design, monthly | 3809 |   |

**Sheet: Adds and deducts**

| Unit prices for changes before installation |   |   |   |   |
|---|---|---|---|---|
| Big Maumelle Technologies, LLC, North Little Rock, AR   \|   Quote Q26-1187   \|   December 8, 2026   \|   Valid to January 29, 2027   \|   Prices include freight, exclude sales tax |   |   |   |   |
| Item | Change | Unit | Add (deduct) | Lead time (weeks) |
| A-01 | Furnish TN-A670x in place of TN-A650e, with antenna set and mounting | each | 940 | 8 |
| A-02 | Add battery module VR-3000-EBM to a VR-3000 UPS | each | 1120 | 4 |
| A-03 | Furnish 1,900 W supply in place of 1,100 W supply in TN-S4548P | each | 410 | 6 |
| A-04 | Add one TN-S4548P with support, optics and patch panel | each | 9610 | 6 |
| A-05 | Delete one TN-S4548P with stacking cable and support | each | -8350 | - |
| A-06 | Delete one TN-A650i with license and Category 6A drop | each | -1780 | - |
| A-07 | Relocate a warehouse telecom enclosure by up to 80 ft before rough-in, with revised fiber and drop lengths | each | 4900 | 9 |
| A-08 | Remote 8-port hardened PoE switch in heated enclosure, with 2-strand fiber | each | 6850 | 9 |
| A-09 | Cellular out-of-band console server, 16 port, installed | each | 2140 | 4 |
| A-10 | Change of fiber pathway before installation, any warehouse tray | per cable | 0 | - |
| Adds and deducts cover material, labor, licenses, support and drawing changes. Address plan and configuration changes before staging are at no charge. |   |   |   |   |

## NA-104\_Design\_Review\_Form.xlsx

[Open the file](inputs/NA-104_Design_Review_Form.xlsx) · Excel workbook, 10 KB

**Sheet: Cover**

- Pruitt-Delmar Foodservice, Inc.
- NA-104  Network Design Review
- Project
- Design package and revision
- Submitted by
- Requirements document and version
- Reviewer
- Review date
- Disposition (A, B, C or D)
- Basis for disposition
- Number met / partly met / not met / not addressed
- One-time cost: quoted / after review changes / cap
- Monthly cost: quoted / after review changes / cap
- Quote lines that may be released now
- Quote lines to hold, and what clears each
- NA-104 Rev 5, March 2025. Network Architecture. Add tabs for calculations as needed.

**Sheet: Compliance**

| Requirements compliance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| NA-104 Rev 5 |   |   |   |   |   |   |
| Req. ID | Requirement (short form) | Required | Design provides | Status | Evidence (document, section, sheet) | Comment no. |

**Sheet: Comments**

| Review comments |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| NA-104 Rev 5 |   |   |   |   |   |   |   |   |   |   |
| No. | Req. ID | Reference (section, sheet, item) | Comment | Action required | Priority (1, 2, 3) | Quote lines affected | One-time cost effect | Monthly cost effect | Integrator response | Closed (date) |

**Sheet: Codes**

| Codes |   |   |
|---|---|---|
| NA-104 Rev 5 |   |   |
| Field | Code | Meaning |
| Status | Met | The design as submitted satisfies the requirement in full. |
| Status | Partly met | Satisfied for some of the rooms, zones or cases the requirement covers. |
| Status | Not met | The design as submitted does not satisfy the requirement. |
| Status | Not addressed | The package does not say. |
| Disposition | A | Approved. Order and build. |
| Disposition | B | Approved as noted. Order and build once the noted changes are made. No resubmittal. |
| Disposition | C | Revise and resubmit. Lines not affected by a priority 1 comment may be ordered. |
| Disposition | D | Rejected. Nothing may be ordered. |
| Priority | 1 | Requirement missed. Must be corrected before the affected equipment or circuit is ordered. |
| Priority | 2 | Requirement missed. Corrected on the drawings or in configuration; no order affected. |
| Priority | 3 | Saving or improvement. No performance requirement is missed. |

## PortDC\_90pct\_Design\_Narrative\_RevC.pdf

[Open the file](inputs/PortDC_90pct_Design_Narrative_RevC.pdf) · PDF, 344 KB

```
--- page 1 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 1
Port Distribution Center
Network Design Narrative, 90%
Prepared for Pruitt-Delmar Foodservice, Inc., Little Rock, Arkansas
Prepared by Big Maumelle Technologies, LLC, North Little Rock, Arkansas
Project BMT-26-118   |   Document BMT-26-118-ND-03   |   Rev C   |   December 8, 2026
Rev
Date
Issue
By
Checked
A
Sep 11, 2026
30% concept
J. Kaplan
D. Diaz
B
Oct 14, 2026
60% design
J. Kaplan
D. Diaz
C
Dec 8, 2026
90% design for customer review
J. Kaplan
D. Diaz
Part of this package
File
This narrative, with drawing T-101
PortDC_90pct_Design_Narrative_RevC.pdf
Design schedules S-1 to S-7
PortDC_90pct_Schedules_RevC.xlsx
Quote, circuits, adds and deducts
BMT_Quote_Q26-1187.xlsx

--- page 2 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 2
1 Basis of design
This narrative describes the data network for the Port DC: telecom rooms, wired and wireless LAN, wide
area circuits, addressing and management. It follows Pruitt-Delmar requirements document PD-NET-026
version 1.3. Device counts and WAN traffic are taken from its appendices.
Phones, cameras, recorders, door terminals, door controllers and handheld devices are furnished by others.
We provide the drop, the switch port and the power.
2 Telecom rooms
Seven rooms serve the site. The MDF is on the first floor of the office and holds the core, routers and
wireless controllers. Schedule S-1 gives room positions, and drawing T-101 at the back shows them on the
plan.
Room
Location
Access
switches
Drops
MDF
Room 114, office 1st floor
3
113
IDF-1
Room 214, office 2nd floor
3
111
IDF-2
Dry west, mezzanine enclosure at col. C3
2
75
IDF-3
Dry east, mezzanine enclosure at col. C8
2
75
IDF-4
Conditioned enclosure, interstitial above cooler
2
76
IDF-5
Conditioned enclosure, interstitial above freezer
2
73
IDF-6
Fleet shop, parts room
2
26
IDF-2 to IDF-5 are conditioned enclosures held at 60 to 80 F. IDF-6 uses the standard two-switch stack, the
same as the warehouse rooms.
3 Wired network
3.1 Core and access
Two TN-C7024 switches in the MDF form a collapsed core, joined by a 2 x 100G peer link. They run as a
multi-chassis link aggregation pair and share a virtual gateway address on every VLAN. Each access stack
has one 10G uplink to each core switch, bundled as a single aggregation group. Both links carry traffic. The
measured recovery time for this arrangement in our lab is under 1 second for loss of a link or a core switch.

--- page 3 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 3
Figure 1. Logical layout.
Every core, access and router chassis has two power supplies. Each supply is fed from a separate strip on
the room UPS. Within each stack, APs and other devices are dealt out across the members in turn, so a
failed member leaves the rest of the stack working.
3.2 Power over Ethernet
Each TN-S4548P ships with two 1,100 W supplies. With both running, 1,440 W is available for PoE. The
heaviest loaded switch is in IDF-4 at 697.5 W, which is under half of that figure. Schedule S-2 shows the
power reserved at each port.
3.3 Uplinks and pathways
Uplinks are 10GBASE-LR over single-mode fiber. Each room has an A cable to CORE-1 and a B cable to
CORE-2, 12 strands each, two in use. The MDF access stack connects to the core with 10G direct-attach
cables. The building has two main cable trays, north and south. Schedule S-4 lists the tray for each cable.
IDF-6 is reached through one underground duct bank from the warehouse east wall.
3.4 Copper cabling
All drops are Category 6A, plenum rated where required. Lengths in schedule S-2 are the run along the
building grid in X and Y, plus 35 ft for vertical drops and slack. Each drop is certified after installation.
3.5 Room power
Each warehouse room, IDF-1 and IDF-6 have one VR-3000 UPS. The MDF has two VR-5000 units with one
battery module each, sharing the load. Units were selected for 20 minutes at switch base draw. Schedule
S-5 gives the basis load and runtime for each room, and the runtime table is on S-7.

--- page 4 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 4
4 Wireless network
4.1 Access points
Zone
Model
APs
Floor area per AP
Dry warehouse and dry dock
TN-A650e, narrow beam down the aisles
30
5,600 sq ft
Cooler
TN-A650e
12
5,167 sq ft
Freezer
TN-A650e
12
4,500 sq ft
Cold dock
TN-A650e
8
3,500 sq ft
Office, 1st floor
TN-A650i
11
1,000 sq ft
Office, 2nd floor
TN-A650i
11
1,000 sq ft
Fleet shop
TN-A650e
4
3,500 sq ft
Trailer yard
TN-A670x
5
2.2 acres
Total
93
The TN-A650e is used throughout the warehouse so that one model and one set of spares covers dry,
cooler, freezer and dock. It is rated to -20 C. The TN-A670x hardened model is used in the yard. Office APs
are spaced for strong signal in every room.
4.2 Predicted coverage
The model was run at 5 GHz with racks loaded and the antennas and heights in schedule S-3. Figures are
the share of floor area that meets each level.
Zone
Best AP at -67 dBm or better
Second AP at -70 dBm or better
Dry warehouse and dry dock
97.8%
96.1%
Cooler
98.4%
96.9%
Freezer
98.1%
96.4%
Cold dock
99.0%
97.2%
Office, 1st floor
100.0%
100.0%
Office, 2nd floor
100.0%
100.0%
Fleet shop
99.6%
95.8%
Trailer yard
95.7%
71.3%
4.3 Channels
The warehouse, dock, shop and yard use 20 MHz channels at 5 GHz. The office uses 40 MHz. Channels
120, 124 and 128 are excluded. The 2.4 GHz radios serve older yard tablets only and are off in the
warehouse.
4.4 Controllers and roaming
Two TN-WC500 controllers in the MDF run as an active and standby pair with shared session state. All
client traffic is tunneled from the AP to the active controller, and client VLANs end there. A device therefore
keeps its address anywhere on site. Fast roaming (802.11r, 802.11k and 802.11v) is enabled for handhelds,
voice headsets and lift terminals.

--- page 5 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 5
5 Wide area network
5.1 Circuits
Primary
Secondary
Carrier
Rock River Fiber
MidSouth Cable Business
Service
Ethernet private line to the HQ data center,
with internet
Business broadband, IPsec tunnel to the HQ
data center
Speed, down / up
2 Gbps / 2 Gbps
100 Mbps / 20 Mbps
Entrance
North wall of the office, buried
South wall of the office, buried
Round trip to HQ data
center
5 ms, carrier commitment
18 ms, measured at a nearby address
Term
36 months
36 months
Each circuit lands on its own TN-R2100 router. Both routers connect to both core switches.
5.2 Routing and failover
Both routers run BGP to the HQ data center, one session over the private line and one through the IPsec
tunnel. Local preference makes the primary path active for all traffic, with the secondary on standby. BGP
timers are at the router defaults: keepalive 60 seconds, hold time 180 seconds. If the local circuit link drops,
the route is withdrawn at once. Other failures on the path are detected when the BGP hold time runs out.
5.3 Quality of service
Traffic is marked at the access port or AP and trusted through the core. The same classes are used on both
circuits.
Class
Traffic
Marking
WAN treatment
1
Phone calls and voice picking
EF
Priority, up to 20% of the circuit
2
Warehouse system and lift terminals
AF31
35% guaranteed
3
Order entry, remote desktop, camera view
AF21
30% guaranteed
4
All other
Default
Remainder; updates and guest rate
limited
On Wi-Fi, class 1 uses the voice queue and class 2 uses the video queue.
6 Addressing and separation
Schedule S-6 lists every VLAN and subnet. VLAN numbers match the third octet of the subnet. Each subnet
uses three addresses for the gateway: one shared and one for each core switch.
Five routing domains (VRFs) keep traffic apart on the core and routers: CORP, VOICE, FACILITIES,
CONTROLS and GUEST. Traffic passes between domains only through the HQ firewalls. Guest traffic
leaves directly to the internet and has no route to any other domain.

--- page 6 of 7 ---
BMT-26-118-ND-03 Rev C   |   Port DC Network Design Narrative, 90%
Page 6
7 Management
All switches, routers, controllers and UPS units report to the HQ monitoring system by SNMPv3 and send
logs by syslog. Administrators sign on through the HQ TACACS+ servers, with one local emergency account
on each device. Configurations are backed up nightly to HQ. Staging templates are handed over with the
as-built documents.
8 Order and delivery
Lead times are in the quote and run from release of the purchase order. With release on December 21,
2026, the longest item is the conditioned enclosures at 9 weeks, arriving February 22, 2027. Installation runs
from February 1 to April 9, and acceptance testing from April 12 to April 23.
One-time cost is $805,755 and monthly circuit cost is $3,809. Details are in quote Q26-1187.

--- page 7 of 7 ---
NORTH TRAY
SOUTH TRAY
MDF / IDF-1
IDF-2
IDF-3
0
100
200
300
400
500
0
100
200
300
Rock River Fiber
entrance, north wall
MidSouth Cable
entrance, south wall
100 ft
N
001 002 003 004
005 006
007
008 009 010 011
023
024
025
026
027
028
029
030
031
032
033
034
035
036
037
038
039
040
041
042
043
044
045
046
047
048
049
050
051
052
DRY WAREHOUSE  168,000 sq ft
OFFICE, 2 floors
NORTH TRAY
SOUTH TRAY
IDF-4
IDF-5
IDF-6
600
700
800
900
1000
1100
1200
1300
0
100
200
300
TRAILER YARD
053
054
055
056
057
058
059
060
061
062
063
064
065
066
067
068
069
070
071
072
073
074
075
076
077
078
079
080
081
082
083
084
085
086
087
088
089
090
091
092
093
COOLER  62,000 sq ft
FREEZER  54,000 sq ft
COLD DOCK  28,000 sq ft
FLEET SHOP
TN-A650i indoor AP, 1st floor shown. 2nd floor (AP-012 to AP-022) has the same layout.
TN-A650e AP with external antennas
TN-A670x hardened AP
Telecom room. Grid figures are feet, X east and Y north. Grey marks are dock doors.
Big Maumelle Technologies, LLC
North Little Rock, Arkansas
Pruitt-Delmar Foodservice, Port DC
Telecom rooms, trays and APs
Drawn: J. Kaplan
Scale bar on drawing
Drawing T-101
Rev C, 90% design
December 8, 2026
WEST PART: office and dry warehouse
EAST PART: cold zones, fleet shop and yard
T-101   TELECOM ROOMS, CABLE TRAYS AND ACCESS POINTS
```

## PortDC\_90pct\_Schedules\_RevC.xlsx

[Open the file](inputs/PortDC_90pct_Schedules_RevC.xlsx) · Excel workbook, 52 KB

**Sheet: Index**

| Port DC network: design schedules |   |
|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |
| Sheet | Contents |
| S-1 Rooms | Telecom rooms and access switches |
| S-2 Drops | Every Category 6A drop, with switch port, length and PoE draw |
| S-3 APs | Access points, positions, models and channels |
| S-4 Fiber | Backbone fiber cables and pathways |
| S-5 UPS | UPS by room |
| S-6 Addressing | VLANs and IP subnets |
| S-7 Equipment data | Manufacturer data for the equipment quoted |

**Sheet: S-1 Rooms**

| S-1  Telecom rooms and access switches |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |   |   |   |   |   |   |
| Room | Location | X (ft) | Y (ft) | Access switches | Model | Access ports | Ports used | Zones served | Uplinks |
| MDF | Room 114, office 1st floor | -55 | 150 | 3 | TN-S4548P | 144 | 113 | Office 1F | CORE-1 and CORE-2, 1 x 10G each |
| IDF-1 | Room 214, office 2nd floor | -55 | 150 | 3 | TN-S4548P | 144 | 111 | Office 2F | CORE-1 and CORE-2, 1 x 10G each |
| IDF-2 | Dry west, mezzanine enclosure at col. C3 | 140 | 150 | 2 | TN-S4548P | 96 | 75 | Dry, Dry dock | CORE-1 and CORE-2, 1 x 10G each |
| IDF-3 | Dry east, mezzanine enclosure at col. C8 | 420 | 150 | 2 | TN-S4548P | 96 | 75 | Dry, Dry dock | CORE-1 and CORE-2, 1 x 10G each |
| IDF-4 | Conditioned enclosure, interstitial above cooler | 688 | 130 | 2 | TN-S4548P | 96 | 76 | Cooler, Cold dock | CORE-1 and CORE-2, 1 x 10G each |
| IDF-5 | Conditioned enclosure, interstitial above freezer | 928 | 70 | 2 | TN-S4548P | 96 | 73 | Cold dock, Freezer | CORE-1 and CORE-2, 1 x 10G each |
| IDF-6 | Fleet shop, parts room | 1200 | 150 | 2 | TN-S4548P | 96 | 26 | Fleet shop, Yard | CORE-1 and CORE-2, 1 x 10G each |
| X and Y are in feet from the southwest inside corner of the dry warehouse, X east and Y north. The office and fleet shop are outside the warehouse walls. |   |   |   |   |   |   |   |   |   |

**Sheet: S-2 Drops**

| S-2  Drop schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026   \|   Length is permanent link: X run + Y run + 35 ft for drops and slack. PoE is the power reserved at the switch port. |   |   |   |   |   |   |   |   |   |   |   |
| Drop ID | Room | Switch | Port | Device | Zone | X (ft) | Y (ft) | Link length (ft) | PoE (W) | VLAN | Remarks |
| MDF-AP-01 | MDF | MDF-SW1 | 1 | AP (A650i) | Office 1F | -98 | 116 | 112 | 25 | 20 |   |
| MDF-AP-02 | MDF | MDF-SW2 | 1 | AP (A650i) | Office 1F | -70 | 116 | 84 | 25 | 20 |   |
| MDF-AP-03 | MDF | MDF-SW3 | 1 | AP (A650i) | Office 1F | -42 | 116 | 82 | 25 | 20 |   |
| MDF-AP-04 | MDF | MDF-SW1 | 2 | AP (A650i) | Office 1F | -14 | 116 | 110 | 25 | 20 |   |
| MDF-AP-05 | MDF | MDF-SW2 | 2 | AP (A650i) | Office 1F | -98 | 150 | 78 | 25 | 20 |   |
| MDF-AP-06 | MDF | MDF-SW3 | 2 | AP (A650i) | Office 1F | -74 | 150 | 54 | 25 | 20 |   |
| MDF-AP-07 | MDF | MDF-SW1 | 3 | AP (A650i) | Office 1F | -14 | 150 | 76 | 25 | 20 |   |
| MDF-AP-08 | MDF | MDF-SW2 | 3 | AP (A650i) | Office 1F | -98 | 184 | 112 | 25 | 20 |   |
| MDF-AP-09 | MDF | MDF-SW3 | 3 | AP (A650i) | Office 1F | -70 | 184 | 84 | 25 | 20 |   |
| MDF-AP-10 | MDF | MDF-SW1 | 4 | AP (A650i) | Office 1F | -42 | 184 | 82 | 25 | 20 |   |
| MDF-AP-11 | MDF | MDF-SW2 | 4 | AP (A650i) | Office 1F | -14 | 184 | 110 | 25 | 20 |   |
| MDF-TEL-01 | MDF | MDF-SW3 | 4 | IP phone | Office 1F | -32 | 175 | 83 | 7 | 30 |   |
| MDF-TEL-02 | MDF | MDF-SW1 | 5 | IP phone | Office 1F | -85 | 176 | 91 | 7 | 30 |   |
| MDF-TEL-03 | MDF | MDF-SW2 | 5 | IP phone | Office 1F | -42 | 127 | 71 | 7 | 30 |   |
| MDF-TEL-04 | MDF | MDF-SW3 | 5 | IP phone | Office 1F | -11 | 138 | 91 | 7 | 30 |   |
| MDF-TEL-05 | MDF | MDF-SW1 | 6 | IP phone | Office 1F | -27 | 148 | 65 | 7 | 30 |   |
| MDF-TEL-06 | MDF | MDF-SW2 | 6 | IP phone | Office 1F | -60 | 124 | 66 | 7 | 30 |   |
| MDF-TEL-07 | MDF | MDF-SW3 | 6 | IP phone | Office 1F | -36 | 176 | 80 | 7 | 30 |   |
| MDF-TEL-08 | MDF | MDF-SW1 | 7 | IP phone | Office 1F | -72 | 158 | 60 | 7 | 30 |   |
| MDF-TEL-09 | MDF | MDF-SW2 | 7 | IP phone | Office 1F | -31 | 196 | 105 | 7 | 30 |   |
| MDF-TEL-10 | MDF | MDF-SW3 | 7 | IP phone | Office 1F | -88 | 114 | 104 | 7 | 30 |   |
| MDF-TEL-11 | MDF | MDF-SW1 | 8 | IP phone | Office 1F | -65 | 166 | 61 | 7 | 30 |   |
| MDF-TEL-12 | MDF | MDF-SW2 | 8 | IP phone | Office 1F | -26 | 167 | 81 | 7 | 30 |   |
| MDF-TEL-13 | MDF | MDF-SW3 | 8 | IP phone | Office 1F | -23 | 175 | 92 | 7 | 30 |   |
| MDF-TEL-14 | MDF | MDF-SW1 | 9 | IP phone | Office 1F | -46 | 158 | 52 | 7 | 30 |   |
| MDF-TEL-15 | MDF | MDF-SW2 | 9 | IP phone | Office 1F | -63 | 130 | 63 | 7 | 30 |   |
| MDF-TEL-16 | MDF | MDF-SW3 | 9 | IP phone | Office 1F | -49 | 116 | 75 | 7 | 30 |   |
| MDF-TEL-17 | MDF | MDF-SW1 | 10 | IP phone | Office 1F | -29 | 172 | 83 | 7 | 30 |   |
| MDF-TEL-18 | MDF | MDF-SW2 | 10 | IP phone | Office 1F | -49 | 113 | 78 | 7 | 30 |   |
| MDF-TEL-19 | MDF | MDF-SW3 | 10 | IP phone | Office 1F | -89 | 131 | 88 | 7 | 30 |   |
| MDF-TEL-20 | MDF | MDF-SW1 | 11 | IP phone | Office 1F | -83 | 140 | 73 | 7 | 30 |   |
| MDF-TEL-21 | MDF | MDF-SW2 | 11 | IP phone | Office 1F | -100 | 153 | 83 | 7 | 30 |   |
| MDF-TEL-22 | MDF | MDF-SW3 | 11 | IP phone | Office 1F | -102 | 180 | 112 | 7 | 30 |   |
| MDF-TEL-23 | MDF | MDF-SW1 | 12 | IP phone | Office 1F | -60 | 175 | 65 | 7 | 30 |   |
| MDF-TEL-24 | MDF | MDF-SW2 | 12 | IP phone | Office 1F | -104 | 142 | 92 | 7 | 30 |   |
| MDF-TEL-25 | MDF | MDF-SW3 | 12 | IP phone | Office 1F | -13 | 184 | 111 | 7 | 30 |   |
| MDF-TEL-26 | MDF | MDF-SW1 | 13 | IP phone | Office 1F | -89 | 167 | 86 | 7 | 30 |   |
| MDF-TEL-27 | MDF | MDF-SW2 | 13 | IP phone | Office 1F | -25 | 189 | 104 | 7 | 30 |   |
| MDF-TEL-28 | MDF | MDF-SW3 | 13 | IP phone | Office 1F | -79 | 116 | 93 | 7 | 30 |   |
| MDF-TEL-29 | MDF | MDF-SW1 | 14 | IP phone | Office 1F | -35 | 138 | 67 | 7 | 30 |   |
| MDF-TEL-30 | MDF | MDF-SW2 | 14 | IP phone | Office 1F | -58 | 125 | 63 | 7 | 30 |   |
| MDF-TEL-31 | MDF | MDF-SW3 | 14 | IP phone | Office 1F | -71 | 190 | 91 | 7 | 30 |   |
| MDF-TEL-32 | MDF | MDF-SW1 | 15 | IP phone | Office 1F | -6 | 172 | 106 | 7 | 30 |   |
| MDF-TEL-33 | MDF | MDF-SW2 | 15 | IP phone | Office 1F | -69 | 107 | 92 | 7 | 30 |   |
| MDF-TEL-34 | MDF | MDF-SW3 | 15 | IP phone | Office 1F | -16 | 145 | 79 | 7 | 30 |   |
| MDF-TEL-35 | MDF | MDF-SW1 | 16 | IP phone | Office 1F | -97 | 114 | 113 | 7 | 30 |   |
| MDF-TEL-36 | MDF | MDF-SW2 | 16 | IP phone | Office 1F | -48 | 151 | 43 | 7 | 30 |   |
| MDF-TEL-37 | MDF | MDF-SW3 | 16 | IP phone | Office 1F | -32 | 112 | 96 | 7 | 30 |   |
| MDF-TEL-38 | MDF | MDF-SW1 | 17 | IP phone | Office 1F | -102 | 118 | 114 | 7 | 30 |   |
| MDF-TEL-39 | MDF | MDF-SW2 | 17 | IP phone | Office 1F | -18 | 153 | 75 | 7 | 30 |   |
| MDF-TEL-40 | MDF | MDF-SW3 | 17 | IP phone | Office 1F | -89 | 156 | 75 | 7 | 30 |   |
| MDF-TEL-41 | MDF | MDF-SW1 | 18 | IP phone | Office 1F | -47 | 139 | 54 | 7 | 30 |   |
| MDF-TEL-42 | MDF | MDF-SW2 | 18 | IP phone | Office 1F | -34 | 117 | 89 | 7 | 30 |   |
| MDF-TEL-43 | MDF | MDF-SW3 | 18 | IP phone | Office 1F | -40 | 143 | 57 | 7 | 30 |   |
| MDF-TEL-44 | MDF | MDF-SW1 | 19 | IP phone | Office 1F | -72 | 128 | 74 | 7 | 30 |   |
| MDF-TEL-45 | MDF | MDF-SW2 | 19 | IP phone | Office 1F | -83 | 186 | 99 | 7 | 30 |   |
| MDF-TEL-46 | MDF | MDF-SW3 | 19 | IP phone | Office 1F | -84 | 123 | 91 | 7 | 30 |   |

… (492 more rows in the original file)

**Sheet: S-3 APs**

| S-3  Access point schedule |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |   |   |   |   |   |   |   |
| AP | Drop ID | Zone | Model | X (ft) | Y (ft) | Mounting | 5 GHz channel | Width (MHz) | Switch | Remarks |
| AP-001 | MDF-AP-01 | Office 1F | TN-A650i | -98 | 116 | Ceiling | 36+40 | 40 | MDF-SW1 |   |
| AP-002 | MDF-AP-02 | Office 1F | TN-A650i | -70 | 116 | Ceiling | 44+48 | 40 | MDF-SW2 |   |
| AP-003 | MDF-AP-03 | Office 1F | TN-A650i | -42 | 116 | Ceiling | 52+56 | 40 | MDF-SW3 |   |
| AP-004 | MDF-AP-04 | Office 1F | TN-A650i | -14 | 116 | Ceiling | 60+64 | 40 | MDF-SW1 |   |
| AP-005 | MDF-AP-05 | Office 1F | TN-A650i | -98 | 150 | Ceiling | 100+104 | 40 | MDF-SW2 |   |
| AP-006 | MDF-AP-06 | Office 1F | TN-A650i | -74 | 150 | Ceiling | 108+112 | 40 | MDF-SW3 |   |
| AP-007 | MDF-AP-07 | Office 1F | TN-A650i | -14 | 150 | Ceiling | 132+136 | 40 | MDF-SW1 |   |
| AP-008 | MDF-AP-08 | Office 1F | TN-A650i | -98 | 184 | Ceiling | 140+144 | 40 | MDF-SW2 |   |
| AP-009 | MDF-AP-09 | Office 1F | TN-A650i | -70 | 184 | Ceiling | 149+153 | 40 | MDF-SW3 |   |
| AP-010 | MDF-AP-10 | Office 1F | TN-A650i | -42 | 184 | Ceiling | 157+161 | 40 | MDF-SW1 |   |
| AP-011 | MDF-AP-11 | Office 1F | TN-A650i | -14 | 184 | Ceiling | 36+40 | 40 | MDF-SW2 |   |
| AP-012 | IDF1-AP-01 | Office 2F | TN-A650i | -98 | 116 | Ceiling | 44+48 | 40 | IDF1-SW1 |   |
| AP-013 | IDF1-AP-02 | Office 2F | TN-A650i | -70 | 116 | Ceiling | 52+56 | 40 | IDF1-SW2 |   |
| AP-014 | IDF1-AP-03 | Office 2F | TN-A650i | -42 | 116 | Ceiling | 60+64 | 40 | IDF1-SW3 |   |
| AP-015 | IDF1-AP-04 | Office 2F | TN-A650i | -14 | 116 | Ceiling | 100+104 | 40 | IDF1-SW1 |   |
| AP-016 | IDF1-AP-05 | Office 2F | TN-A650i | -98 | 150 | Ceiling | 108+112 | 40 | IDF1-SW2 |   |
| AP-017 | IDF1-AP-06 | Office 2F | TN-A650i | -74 | 150 | Ceiling | 132+136 | 40 | IDF1-SW3 |   |
| AP-018 | IDF1-AP-07 | Office 2F | TN-A650i | -14 | 150 | Ceiling | 140+144 | 40 | IDF1-SW1 |   |
| AP-019 | IDF1-AP-08 | Office 2F | TN-A650i | -98 | 184 | Ceiling | 149+153 | 40 | IDF1-SW2 |   |
| AP-020 | IDF1-AP-09 | Office 2F | TN-A650i | -70 | 184 | Ceiling | 157+161 | 40 | IDF1-SW3 |   |
| AP-021 | IDF1-AP-10 | Office 2F | TN-A650i | -42 | 184 | Ceiling | 36+40 | 40 | IDF1-SW1 |   |
| AP-022 | IDF1-AP-11 | Office 2F | TN-A650i | -14 | 184 | Ceiling | 44+48 | 40 | IDF1-SW2 |   |
| AP-023 | IDF2-AP-01 | Dry | TN-A650e | 28 | 50 | 34 ft, narrow beam | 56 | 20 | IDF2-SW1 |   |
| AP-024 | IDF2-AP-02 | Dry | TN-A650e | 84 | 50 | 34 ft, narrow beam | 149 | 20 | IDF2-SW2 |   |
| AP-025 | IDF2-AP-03 | Dry | TN-A650e | 140 | 50 | 34 ft, narrow beam | 64 | 20 | IDF2-SW1 |   |
| AP-026 | IDF2-AP-04 | Dry | TN-A650e | 196 | 50 | 34 ft, narrow beam | 165 | 20 | IDF2-SW2 |   |
| AP-027 | IDF2-AP-05 | Dry | TN-A650e | 252 | 50 | 34 ft, narrow beam | 52 | 20 | IDF2-SW1 |   |
| AP-028 | IDF2-AP-06 | Dry | TN-A650e | 28 | 150 | 34 ft, narrow beam | 112 | 20 | IDF2-SW2 |   |
| AP-029 | IDF2-AP-07 | Dry | TN-A650e | 84 | 150 | 34 ft, narrow beam | 144 | 20 | IDF2-SW1 |   |
| AP-030 | IDF2-AP-08 | Dry | TN-A650e | 140 | 150 | 34 ft, narrow beam | 100 | 20 | IDF2-SW2 |   |
| AP-031 | IDF2-AP-09 | Dry | TN-A650e | 196 | 150 | 34 ft, narrow beam | 140 | 20 | IDF2-SW1 |   |
| AP-032 | IDF2-AP-10 | Dry | TN-A650e | 252 | 150 | 34 ft, narrow beam | 60 | 20 | IDF2-SW2 |   |
| AP-033 | IDF2-AP-11 | Dry | TN-A650e | 28 | 250 | 34 ft, narrow beam | 161 | 20 | IDF2-SW1 |   |
| AP-034 | IDF2-AP-12 | Dry | TN-A650e | 84 | 250 | 34 ft, narrow beam | 56 | 20 | IDF2-SW2 |   |
| AP-035 | IDF2-AP-13 | Dry | TN-A650e | 140 | 250 | 34 ft, narrow beam | 44 | 20 | IDF2-SW1 |   |
| AP-036 | IDF2-AP-14 | Dry | TN-A650e | 196 | 250 | 34 ft, narrow beam | 112 | 20 | IDF2-SW2 |   |
| AP-037 | IDF2-AP-15 | Dry | TN-A650e | 252 | 250 | 34 ft, narrow beam | 36 | 20 | IDF2-SW1 |   |
| AP-038 | IDF3-AP-01 | Dry | TN-A650e | 308 | 50 | 34 ft, narrow beam | 132 | 20 | IDF3-SW1 |   |
| AP-039 | IDF3-AP-02 | Dry | TN-A650e | 364 | 50 | 34 ft, narrow beam | 48 | 20 | IDF3-SW2 |   |
| AP-040 | IDF3-AP-03 | Dry | TN-A650e | 420 | 50 | 34 ft, narrow beam | 157 | 20 | IDF3-SW1 |   |
| AP-041 | IDF3-AP-04 | Dry | TN-A650e | 476 | 50 | 34 ft, narrow beam | 44 | 20 | IDF3-SW2 |   |
| AP-042 | IDF3-AP-05 | Dry | TN-A650e | 532 | 50 | 34 ft, narrow beam | 104 | 20 | IDF3-SW1 |   |
| AP-043 | IDF3-AP-06 | Dry | TN-A650e | 308 | 150 | 34 ft, narrow beam | 44 | 20 | IDF3-SW2 |   |
| AP-044 | IDF3-AP-07 | Dry | TN-A650e | 364 | 150 | 34 ft, narrow beam | 136 | 20 | IDF3-SW1 |   |
| AP-045 | IDF3-AP-08 | Dry | TN-A650e | 420 | 150 | 34 ft, narrow beam | 149 | 20 | IDF3-SW2 |   |
| AP-046 | IDF3-AP-09 | Dry | TN-A650e | 476 | 150 | 34 ft, narrow beam | 36 | 20 | IDF3-SW1 |   |
| AP-047 | IDF3-AP-10 | Dry | TN-A650e | 532 | 150 | 34 ft, narrow beam | 64 | 20 | IDF3-SW2 |   |
| AP-048 | IDF3-AP-11 | Dry | TN-A650e | 308 | 250 | 34 ft, narrow beam | 157 | 20 | IDF3-SW1 |   |
| AP-049 | IDF3-AP-12 | Dry | TN-A650e | 364 | 250 | 34 ft, narrow beam | 52 | 20 | IDF3-SW2 |   |
| AP-050 | IDF3-AP-13 | Dry | TN-A650e | 420 | 250 | 34 ft, narrow beam | 112 | 20 | IDF3-SW1 |   |
| AP-051 | IDF3-AP-14 | Dry | TN-A650e | 476 | 250 | 34 ft, narrow beam | 161 | 20 | IDF3-SW2 |   |
| AP-052 | IDF3-AP-15 | Dry | TN-A650e | 532 | 250 | 34 ft, narrow beam | 40 | 20 | IDF3-SW1 |   |
| AP-053 | IDF4-AP-01 | Cooler | TN-A650e | 592 | 95 | 28 ft | 100 | 20 | IDF4-SW1 |   |
| AP-054 | IDF4-AP-02 | Cooler | TN-A650e | 656 | 95 | 28 ft | 149 | 20 | IDF4-SW2 |   |
| AP-055 | IDF4-AP-03 | Cooler | TN-A650e | 720 | 95 | 28 ft | 52 | 20 | IDF4-SW1 |   |
| AP-056 | IDF4-AP-04 | Cooler | TN-A650e | 784 | 95 | 28 ft | 108 | 20 | IDF4-SW2 |   |
| AP-057 | IDF4-AP-05 | Cooler | TN-A650e | 592 | 175 | 28 ft | 136 | 20 | IDF4-SW1 |   |

… (36 more rows in the original file)

**Sheet: S-4 Fiber**

| S-4  Backbone fiber schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |   |   |   |   |   |
| Cable | From | To | Strands | Cable type | Strands used | Pathway | Length (ft) | Optics |
| F-1A | MDF, CORE-1 | IDF-1 | 12 | OS2 single-mode, plenum | 2 | Riser 1 | 65 | 10GBASE-LR |
| F-1B | MDF, CORE-2 | IDF-1 | 12 | OS2 single-mode, plenum | 2 | Riser 2 | 80 | 10GBASE-LR |
| F-2A | MDF, CORE-1 | IDF-2 | 12 | OS2 single-mode, plenum | 2 | North tray | 545 | 10GBASE-LR |
| F-2B | MDF, CORE-2 | IDF-2 | 12 | OS2 single-mode, plenum | 2 | South tray | 440 | 10GBASE-LR |
| F-3A | MDF, CORE-1 | IDF-3 | 12 | OS2 single-mode, plenum | 2 | North tray | 825 | 10GBASE-LR |
| F-3B | MDF, CORE-2 | IDF-3 | 12 | OS2 single-mode, plenum | 2 | North tray | 840 | 10GBASE-LR |
| F-4A | MDF, CORE-1 | IDF-4 | 12 | OS2 single-mode, plenum | 2 | North tray | 1115 | 10GBASE-LR |
| F-4B | MDF, CORE-2 | IDF-4 | 12 | OS2 single-mode, plenum | 2 | South tray | 970 | 10GBASE-LR |
| F-5A | MDF, CORE-1 | IDF-5 | 12 | OS2 single-mode, plenum | 2 | North tray | 1415 | 10GBASE-LR |
| F-5B | MDF, CORE-2 | IDF-5 | 12 | OS2 single-mode, plenum | 2 | South tray | 1150 | 10GBASE-LR |
| F-6A | MDF, CORE-1 | IDF-6 | 12 | OS2 single-mode, indoor/outdoor | 2 | North tray, duct bank DB-1 | 1645 | 10GBASE-LR |
| F-6B | MDF, CORE-2 | IDF-6 | 12 | OS2 single-mode, indoor/outdoor | 2 | South tray, duct bank DB-1 | 1540 | 10GBASE-LR |

**Sheet: S-5 UPS**

| S-5  UPS schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |   |   |   |
| Room | UPS model | Qty | Battery modules per UPS | Basis load (W) | Basis | Runtime at basis load (min) |
| MDF | VR-5000 | 2 | 1 | 2260 | 2 UPS share the load. Basis: 3 access, 2 core, 2 routers, 2 controllers, 2 camera recorders (380 W each, by others) | 79 |
| IDF-1 | VR-3000 | 1 | 0 | 450 | 3 access switches at base draw | 77 |
| IDF-2 | VR-3000 | 1 | 0 | 300 | 2 access switches at base draw | 109 |
| IDF-3 | VR-3000 | 1 | 0 | 300 | 2 access switches at base draw | 109 |
| IDF-4 | VR-3000 | 1 | 0 | 300 | 2 access switches at base draw | 109 |
| IDF-5 | VR-3000 | 1 | 0 | 300 | 2 access switches at base draw | 109 |
| IDF-6 | VR-3000 | 1 | 0 | 300 | 2 access switches at base draw | 109 |

**Sheet: S-6 Addressing**

| S-6  VLAN and IP address plan |   |   |   |   |   |
|---|---|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |   |   |
| VLAN | Use | VRF | Subnet | Gateway addresses (3) | Notes |
| - | Loopbacks and point-to-point | CORP | 10.48.0.0/26 | n/a | Carved into /31 and /32 |
| 10 | Network management | CORP | 10.48.1.0/25 | 10.48.1.1 to .3 | First address is the shared gateway, next two are the core switches |
| 20 | Access points | CORP | 10.48.2.0/24 | 10.48.2.1 to .3 | First address is the shared gateway, next two are the core switches |
| 30 | Voice (IP phones) | VOICE | 10.48.3.0/24 | 10.48.3.1 to .3 | First address is the shared gateway, next two are the core switches |
| 40 | Office data, wired and wireless | CORP | 10.48.4.0/23 | 10.48.4.1 to .3 | First address is the shared gateway, next two are the core switches |
| 60 | RF handhelds and mobile printers | CORP | 10.48.6.0/24 | 10.48.6.1 to .3 | First address is the shared gateway, next two are the core switches |
| 70 | Voice picking | CORP | 10.48.7.0/24 | 10.48.7.1 to .3 | First address is the shared gateway, next two are the core switches |
| 80 | Lift-truck terminals | CORP | 10.48.8.0/25 | 10.48.8.1 to .3 | First address is the shared gateway, next two are the core switches |
| 90 | Printers, wired | CORP | 10.48.9.0/25 | 10.48.9.1 to .3 | First address is the shared gateway, next two are the core switches |
| 100 | Cameras and recorders | FACILITIES | 10.48.10.0/24 | 10.48.10.1 to .3 | First address is the shared gateway, next two are the core switches |
| 110 | Refrigeration and conveyor controls | CONTROLS | 10.48.11.0/25 | 10.48.11.1 to .3 | First address is the shared gateway, next two are the core switches |
| 120 | Door terminals and time clocks | CORP | 10.48.12.0/25 | 10.48.12.1 to .3 | First address is the shared gateway, next two are the core switches |
| 130 | Shop and yard tablets | CORP | 10.48.13.0/26 | 10.48.13.1 to .3 | First address is the shared gateway, next two are the core switches |
| 140 | Guest and driver Wi-Fi | GUEST | 10.48.14.0/23 | 10.48.14.1 to .3 | First address is the shared gateway, next two are the core switches |
| 160 | Door access control | FACILITIES | 10.48.16.0/26 | 10.48.16.1 to .3 | First address is the shared gateway, next two are the core switches |

**Sheet: S-7 Equipment data**

| S-7  Equipment data, from manufacturer data sheets |   |   |   |
|---|---|---|---|
| Big Maumelle Technologies, LLC   \|   Pruitt-Delmar Foodservice, Port DC   \|   Project BMT-26-118   \|   90% design, Rev C, December 8, 2026 |   |   |   |
| Model | Item | Value |   |
| TN-S4548P | Ports | 48 x 1/2.5G, up to 60 W each; 2 x 10G uplink |   |
| TN-S4548P | Base draw, no PoE | 150 W |   |
| TN-S4548P | PoE available, two 1,100 W supplies running | 1,440 W |   |
| TN-S4548P | PoE available, one 1,100 W supply running | 740 W |   |
| TN-S4548P | PoE available, one 1,900 W supply running | 1,440 W |   |
| TN-S4548P | Input power | Base draw + PoE load / 0.90 |   |
| TN-C7024 | Draw | 320 W each |   |
| TN-R2100 | Draw | 110 W each |   |
| TN-WC500 | Draw / capacity | 95 W each / 250 APs |   |
| TN-A650i | PoE reserved / operating range | 25 W / 32 to 122 F (0 to 50 C) |   |
| TN-A650e | PoE reserved / operating range | 27 W / -4 to 122 F (-20 to 50 C) |   |
| TN-A670x | PoE reserved / operating range | 38 W / -40 to 149 F (-40 to 65 C), heater built in |   |
| All APs | Radios | 2.4 GHz, 5 GHz and 6 GHz, 802.11ax |   |
| EN-COND-24 | Inside temperature | Held at 60 to 80 F, ambient -20 to 110 F |   |
| UPS runtime, minutes |   |   |   |
| Load per UPS (W) | VR-3000 | VR-3000 with 1 battery module | VR-5000 with 1 battery module |
| 250 | 120 | - | - |
| 500 | 66 | 172 | 190 |
| 750 | 44 | 121 | 124 |
| 1000 | 33 | 92 | 90 |
| 1250 | 27 | 74 | 70 |
| 1500 | 22 | 62 | 57 |
| 1750 | 17 | 52 | 48 |
| 2000 | 14 | 44 | 41 |
| 2250 | 12 | 38 | 35 |
| 2500 | 10 | 33 | 31 |
| 2700 | 9 | 30 | 28 |

## PortDC\_Network\_Requirements\_v1.3.docx

[Open the file](inputs/PortDC_Network_Requirements_v1.3.docx) · Word document, 42 KB

Pruitt-Delmar Foodservice, Inc.

**Port Distribution Center  
Network Requirements**

Document PD-NET-026 \| Version 1.3, final \| November 12, 2026

| **Version** | **Date**     | **Change**                                                                          | **By**      |
|-------------|--------------|-------------------------------------------------------------------------------------|-------------|
| 1.0         | Aug 19, 2026 | Issued to Big Maumelle Technologies with the design contract                        | B. Salazar  |
| 1.1         | Sep 22, 2026 | Shop and yard added; cold dock door count raised from 20 to 22                      | K. Sullivan |
| 1.2         | Oct 20, 2026 | Device counts updated after the 60% review; address block assigned                  | L. Cooper   |
| 1.3         | Nov 12, 2026 | Traffic table updated from October measurements at the Scott Hamilton DC; cap reset | B. Salazar  |

| **Approved by** | **Role**                             | **Date**     |
|-----------------|--------------------------------------|--------------|
| Kavita Sullivan | Port DC Project Manager              | Nov 12, 2026 |
| Linh Cooper     | Warehouse Systems Manager            | Nov 12, 2026 |
| David Vega      | Facilities and Refrigeration Manager | Nov 11, 2026 |
| Cheryl Hill     | Controller                           | Nov 12, 2026 |
| Bernice Salazar | Director of Infrastructure           | Nov 12, 2026 |

#### 1 Purpose

This document states what the network at the new Port Distribution Center has to do. Big Maumelle Technologies designs, furnishes and installs it. Each requirement has a number, and design reviews are recorded against those numbers on form NA-104.

The Port DC replaces the Scott Hamilton DC. It opens on May 3, 2027, with about 420 employees over two shifts. It ships to roughly 2,900 restaurant, school and hospital customers. Picking runs from 2 p.m. to 4 a.m. and stops within minutes if the warehouse system or the voice-picking system cannot be reached.

#### 2 The site

The Port DC is in the Little Rock Port industrial park. It has one main warehouse, an attached two-story office, and a separate fleet shop about 140 ft east of the warehouse.

| **Zone**                   | **Floor area (sq ft)** | **Temperature**                        | **Peak Wi-Fi clients, opening day** |
|----------------------------|------------------------|----------------------------------------|-------------------------------------|
| Dry warehouse and dry dock | 168,000                | 50 to 90 F                             | 183                                 |
| Cooler                     | 62,000                 | 34 to 38 F                             | 70                                  |
| Freezer                    | 54,000                 | -10 F set point, to -20 F in pull-down | 58                                  |
| Cold dock                  | 28,000                 | 38 F                                   | 52                                  |
| Office, 1st floor          | 11,000                 | Conditioned                            | 150                                 |
| Office, 2nd floor          | 11,000                 | Conditioned                            | 160                                 |
| Fleet shop                 | 14,000                 | Heated                                 | 18                                  |
| Trailer yard               | 11 acres               | Outdoor                                | 12                                  |

In this document "warehouse zones" means the dry warehouse, cooler, freezer and cold dock. "Warehouse rooms" means the telecom rooms that serve them: IDF-2, IDF-3, IDF-4 and IDF-5.

#### 3 Requirements

##### 3.1 Availability

| **ID** | **Requirement**                                                                                                                                                                    | **Owner**  |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| R-01   | Failure of one core switch, one uplink or one switch power supply does not take any telecom room off the network.                                                                  | B. Salazar |
| R-02   | The two uplinks from each warehouse room follow physically separate pathways for their full length inside the warehouse.                                                           | B. Salazar |
| R-03   | After a core switch or uplink failure, traffic recovers within 3 seconds.                                                                                                          | L. Cooper  |
| R-04   | Loss of one access switch takes out no more than half of the access points in any warehouse zone.                                                                                  | L. Cooper  |
| R-05   | The UPS in every telecom room carries its full load for at least 20 minutes. Full load is the base draw of all equipment in the room plus the power for all connected PoE devices. | D. Vega    |

##### 3.2 Wired network

| **ID** | **Requirement**                                                                                                    | **Owner**  |
|--------|--------------------------------------------------------------------------------------------------------------------|------------|
| R-06   | Every copper permanent link is 90 m (295 ft) or shorter.                                                           | B. Salazar |
| R-07   | At least 20% of the access ports in each telecom room are unused on opening day.                                   | B. Salazar |
| R-08   | Each access switch can supply its connected PoE load plus 20% with one of its power supplies failed.               | B. Salazar |
| R-09   | Access-to-uplink oversubscription is no worse than 15:1 with one uplink failed, counted at 1 Gbps per access port. | B. Salazar |
| R-10   | At least half of the strands in each backbone fiber cable are spare.                                               | B. Salazar |

##### 3.3 Wireless

| **ID** | **Requirement**                                                                                                                                                                                 | **Owner** |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| R-11   | Predicted 5 GHz signal with racks loaded: -67 dBm or better over at least 95% of each zone. In the warehouse zones, a second AP at -70 dBm or better over at least 95% of the zone.             | L. Cooper |
| R-12   | No more than 25 clients per AP, on average across each zone, at peak client count plus 20% growth.                                                                                              | L. Cooper |
| R-13   | Warehouse zones use 20 MHz channels at 5 GHz. Channels 120, 124 and 128 are not used anywhere on site (airport weather radar). No 5 GHz channel is reused within 150 ft in the warehouse zones. | L. Cooper |
| R-14   | Handhelds, voice headsets and lift terminals keep the same IP address and their sessions while moving between any two warehouse zones.                                                          | L. Cooper |
| R-15   | Network equipment is rated by its manufacturer for the full temperature range of the zone where it is mounted.                                                                                  | D. Vega   |

##### 3.4 Wide area network

| **ID** | **Requirement**                                                                                                                                                         | **Owner**  |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| R-16   | Two circuits from different carriers, entering the building at different points.                                                                                        | B. Salazar |
| R-17   | The primary circuit carries all traffic in Appendix A, plus 30% growth, at no more than 80% utilization in either direction.                                            | B. Salazar |
| R-18   | The secondary circuit alone carries the critical traffic in Appendix A, plus 30% growth, at no more than 80% utilization in either direction.                           | B. Salazar |
| R-19   | Critical traffic moves to the other circuit within 30 seconds of a failure anywhere on the path to the HQ data center, including failures that leave the local link up. | L. Cooper  |
| R-20   | Round-trip time to the HQ data center is 25 ms or less on either circuit.                                                                                               | L. Cooper  |
| R-21   | Voice, voice picking and warehouse system traffic are marked and given priority on the LAN, Wi-Fi and WAN.                                                              | L. Cooper  |

##### 3.5 Addressing and separation

| **ID** | **Requirement**                                                                                         | **Owner**  |
|--------|---------------------------------------------------------------------------------------------------------|------------|
| R-22   | All subnets come from the block assigned to the Port DC in Appendix C and overlap no other site.        | B. Salazar |
| R-23   | Each subnet holds the opening-day device count in Appendix B plus 40%, after gateway addresses.         | L. Cooper  |
| R-24   | Corporate, voice, facilities, refrigeration controls and guest traffic are in separate routing domains. | D. Vega    |

##### 3.6 Management

| **ID** | **Requirement**                                                                                                     | **Owner**  |
|--------|---------------------------------------------------------------------------------------------------------------------|------------|
| R-25   | All network devices report to the HQ monitoring system by SNMPv3 and syslog, and use central administrator sign-on. | B. Salazar |
| R-26   | Console ports in the MDF can be reached remotely by a path that uses neither WAN circuit.                           | B. Salazar |

##### 3.7 Cost and schedule

| **ID** | **Requirement**                                                                                                                                                                   | **Owner**   |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| R-27   | One-time cost is within \$825,000 before sales tax. Monthly circuit and service charges are within \$4,500.                                                                       | C. Hill     |
| R-28   | All equipment is on site by March 1, 2027, with the purchase order released on December 21, 2026.                                                                                 | K. Sullivan |
| R-29   | Right-sizing. Where the design provides clearly more than these requirements call for, growth included, the integrator gives the operational reason or offers the smaller option. | C. Hill     |

#### Appendix A WAN traffic at the busy hour

Opening-day figures, Mbps. Plan for each figure in both directions. Voice is G.711 at 100 kbps per call including overhead.

| **Traffic**                             | **Basis**                                         | **Mbps**  |
|-----------------------------------------|---------------------------------------------------|-----------|
| Critical                                |                                                   |           |
| Warehouse system, RF and lift terminals | Measured, Scott Hamilton DC, October 2026, scaled | 18.0      |
| Voice picking                           | 120 users x 100 kbps                              | 12.0      |
| Phone calls to HQ and PSTN              | 45 calls x 100 kbps                               | 4.5       |
| Order entry and route planning          | Measured                                          | 35.0      |
| Remote desktop, office                  | 60 sessions x 500 kbps                            | 30.0      |
| EDI and label printing                  | Measured                                          | 8.5       |
| Refrigeration alarms and telemetry      | Vendor figure                                     | 2.0       |
| Live camera view at HQ security         | 6 streams x 4 Mbps                                | 24.0      |
| **Total critical**                      |                                                   | **134.0** |
| Other                                   |                                                   |           |
| Microsoft 365 and web applications      | Measured, scaled                                  | 110.0     |
| Video meetings                          | 20 sessions x 3 Mbps                              | 60.0      |
| Guest and driver Wi-Fi                  | Rate limited                                      | 100.0     |
| Software updates and images             | Rate limited                                      | 100.0     |
| Truck telematics offload                | Vendor figure                                     | 40.0      |
| Off-site copy of camera alarms          | Vendor figure                                     | 50.0      |
| **Total other**                         |                                                   | **460.0** |
| **Total all traffic**                   |                                                   | **594.0** |

#### Appendix B Devices that need an address, opening day

| **Device class**                                              | **Count** |
|---------------------------------------------------------------|-----------|
| Network equipment and UPS                                     | 38        |
| Access points                                                 | 93        |
| IP phones                                                     | 129       |
| Office data devices, wired and wireless                       | 340       |
| RF handhelds (190) and mobile printers (10), including spares | 200       |
| Voice-picking headsets, including spares                      | 140       |
| Lift-truck terminals, including spares                        | 84        |
| Printers, wired                                               | 44        |
| Cameras (112) and recorders (2)                               | 114       |
| Refrigeration, conveyor and charger controllers               | 48        |
| Door terminals and time clocks                                | 52        |
| Shop and yard tablets and tractor terminals                   | 30        |
| Guest and driver devices                                      | 180       |
| Door access controllers                                       | 27        |

#### Appendix C Address blocks in use

| **Site**                    | **Block**     | **Status**               |
|-----------------------------|---------------|--------------------------|
| HQ campus, Little Rock      | 10.10.0.0/16  | In use                   |
| HQ data center, Little Rock | 10.20.0.0/16  | In use                   |
| Scott Hamilton DC           | 10.44.0.0/20  | In use until closing     |
| Port DC                     | 10.48.0.0/20  | Assigned to this project |
| Springdale cross-dock       | 10.48.16.0/21 | In use                   |
| Texarkana cross-dock        | 10.48.24.0/21 | In use                   |
| Jonesboro cross-dock        | 10.48.32.0/21 | In use                   |
| Monroe, LA DC               | 10.52.0.0/20  | In use                   |
