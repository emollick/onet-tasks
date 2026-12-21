# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NS-14\_platforms\_and\_optics.pdf

[Open the file](inputs/NS-14_platforms_and_optics.pdf) · PDF, 4 KB

```
Kingsbury Run Forge Company   Corporate Network   NS-14 Rev 6   April 3, 2026
Page 1
NS-14 Approved platforms and optics
Owner: Brittany Novak. Applies to all sites. Equipment for the Cleveland Works replacement is already on order from this
list. Use it as it stands.
1. Platforms
Role
Model
Ports
Software features licensed
Core
C-7032
32 x 100G QSFP28; 48 x 1/10/25G
SFP28
Static, OSPFv2/v3, BGP, BFD (100 ms x 3), VRRP,
VRF-lite (up to 32), 802.1Q routed subinterfaces, PIM-SM,
RSTP/MST, LACP, DHCP relay, static and proxy ARP per
interface, QoS, NetFlow, PTP transparent clock
Building
A-4148
48 x 1G PoE+, 4 x 1/10/25G
SFP28. Stack to 8, two power
supplies
Same routing features as the core. 802.1X, LLDP-MED
Plant floor
IE-210
8 x 1G copper, 4 x 100M/1G SFP.
-40 to 70 C, 24 VDC
Layer 2 only. RSTP, MRP (200 ms ring), DLR, IGMP
snooping, PROFINET conformance class B, 1:1 address
translation per port (layer 2 NAT, 128 entries)
Wireless
W-9 controller, W-6
AP
One controller at each core
All client traffic is tunneled from the AP to the controller.
Client subnets live at the controller. APs take an address in
the building
Not licensed and not planned: VXLAN/EVPN, MPLS, multi-chassis link aggregation, zero-loss redundancy (PRP, HSR).
2. Optics
These are the only optics we buy and stock. Anything else needs a written exception and runs 14 weeks or more, and
Corporate Network has not approved passive or active wavelength multiplexers at any site. Vendor parts follow the IEEE
802.3 type named for reach and channel loss. The BX pair follows the 10GBASE-LR loss figure.
Part
IEEE type
Form
Strands
Fits
O-100-LR4
100GBASE-LR4
QSFP28
2
C-7032
O-100-SR4
100GBASE-SR4
QSFP28, MPO
8
C-7032
O-25-LR
25GBASE-LR
SFP28
2
C-7032, A-4148
O-25-SR
25GBASE-SR
SFP28
2
C-7032, A-4148
O-10-LR
10GBASE-LR
SFP+
2
C-7032, A-4148
O-10-SR
10GBASE-SR
SFP+
2
C-7032, A-4148
O-10-BXU / O-10-BXD
10G bidirectional, 1270/1330 nm, sold as
a pair
SFP+
1, single-mode
C-7032, A-4148
O-1-SX
1000BASE-SX
SFP
2
A-4148, IE-210
O-1-LX
1000BASE-LX
SFP
2
A-4148, IE-210
O-01-FX
100BASE-FX
SFP
2, multimode
IE-210
3. House rules
• Routed links between switches use /31 addresses. Loopbacks are /32.
• OSPF inside a site, BGP to the WAN. Site routes go to the WAN as a summary.
• The edge filter drops anything from a site that is not its assigned summary. The old Works route 10.2.0.0/16 stays
permitted until the old core is off.
• Switch management sits in the Office IT group.
• Subnet gateways are on the building switch.
• VLAN numbers are free to the site, 2 to 3999.
```

## U-101\_site\_utilities\_fiber.pdf

[Open the file](inputs/U-101_site_utilities_fiber.pdf) · PDF, 7 KB

```
PROPERTY LINE
RAIL SPUR
PROJ 27-003 PRESS FDN
LIMIT OF EXCAVATION
B1
Main Office
B3
Engineering
& Met Lab
B7
Die Shop
B10
Open-Die Forge
B12
35K Press Shop
B14
Ring Mill
B16
Heat Treat
B18
Billet Storage
& Saw
B21
Machining Center
B22
NDT &
Inspection
B25
Shipping & Receiving
B27
Powerhouse
B30
Maintenance
Garage
B33
Truck Gate
& Scale
DB-01
DB-02
DB-03
DB-04
DB-05
DB-06
DB-07
DB-08
DB-09
DB-10
DB-11
DB-12
DB-13
DB-14 (collapsed)
DB-15
EN-1N
EN-1S
EN-3
EN-7
EN-10W
EN-10S
EN-12N
EN-12S
EN-14N
EN-14S
EN-16N
EN-16S
EN-18
EN-21
EN-21S
EN-22
EN-25
EN-25N
EN-27
EN-30
EN-33
PB-1
MH-1
MH-2
MH-3
MH-4
MH-5
MH-6
MH-7
MH-8
MH-9
MH-10
MH-11
MH-12
MH-13
N
0
100
200
300
400
SCALE IN FEET (building outlines only, duct drawn diagrammatic)
Duct bank (DB)
Building entrance (EN)
Pipe bridge tray (PB)
Manhole (MH)
Section lengths, innerduct and cable routes are in the
outside plant fiber and duct records workbook.
KINGSBURY RUN FORGE COMPANY
Cleveland Works, Cleveland, Ohio
COMMUNICATIONS DUCT AND MANHOLES, SITE PLAN
DRAWING
REV / DATE
U-101
Rev 9   06/12/2026   D.F.
```

## begay\_controls\_notes.eml

[Open the file](inputs/begay_controls_notes.eml) · email, 2 KB

```
From: Jerry Begay <jbegay@kingsburyrunforge.com>
To: Ryan Jensen <rjensen@kingsburyrunforge.com>
Date: Thu, 09 Jul 2026 15:08:17 -0400
Subject: Controls stuff for the network design

Ryan, you asked what on the plant floor is going to give your designer trouble. Here it is, in no order.

1. The 35K press line. The line controller is in B12. It runs the discharge end of the rotary furnace in B16, 14 stations over there, drives and remote I/O. That's PROFINET, the real-time kind, all on one VLAN that goes B12 to the core in B1 and back out to B16. Update time is 8 ms and it gives up after 3 missed updates. Those numbers are the press builder's and we are not changing them. When it gives up, the manipulator stops where it is and we've got a hot billet sitting in it. May 9 it did that both times the core restarted, and it has done it twice more this year when somebody only moved an uplink. I do not care how it gets there but I want that to quit happening. Traffic is nothing, maybe 10 Mb.

2. Machining cells in B21. Five cells, and the builders used the same addresses in every one. They're on Austin's survey. MES has to reach every device in there directly and the PCs doing that job now are on Windows 7.

3. What happened in each building on May 9, since I expect that'll come up:
 - B10 open-die pulls the recipe from MES for every heat. Stopped inside ten minutes, six ingots back in the furnace.
 - B12, see above.
 - B14 ring mill loses its sizing program between rings. Stopped at the next ring.
 - B16 heat treat kept heat but loads in process went to Dana for review because the recorders couldn't write to the server.
 - B27 powerhouse never noticed. Compressor sequencer, boilers and hydraulic pumps all talk to each other on their own switch inside the building and the HMI is right there. We lost trends and the remote alarm page. The operator did rounds with a clipboard. Went all shift like that.

4. Everything else is ordinary EtherNet/IP and Modbus that stays inside its own building and reads up to MES. A second or two of outage is nothing to it.

Jerry Begay
Controls Engineering
```

## building\_survey\_2026-06.xlsx

[Open the file](inputs/building_survey_2026-06.xlsx) · Excel workbook, 10 KB

**Sheet: Rooms and power**

| Cleveland Works - comm rooms and power, walked June 9-24, 2026 (A. Mendez) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bldg | Name | Comm space | Size ft | Rack space | Cooling | 13.8 kV feeder | Backup | Notes |
| B1 | Main Office | 1-B04 data room | 24 x 30 | 6 racks free | Two CRAC units | F-1 | 30 min UPS, no generator | Present core switch and servers. Entrances: MH-1 side and MH-5 side. |
| B3 | Engineering &amp; Met Lab | 3-112 lab closet | 8 x 10 | 1 rack free, tight | Wall unit | F-1 | None | Humid when the etch room runs. |
| B7 | Die Shop | 7-02 tool crib | 5 x 6 | None, wall cabinet only | None | F-1 | None | Cabinet is over the crib counter. |
| B10 | Open-Die Forge | 10-MCC mezzanine | 6 x 12 | None, wall cabinet only | None | F-2 | None | Scale and vibration. Sealed cabinet stays. |
| B12 | 35K Press Shop | 12-201 press electrical | 10 x 14 | Half a rack | Room AC | F-2 | 10 min UPS | Drive cabinets took the rest of the room in 2024. |
| B14 | Ring Mill | 14-107 | 8 x 10 | Half a rack | Room AC | F-3 | 10 min UPS |   |
| B16 | Heat Treat | 16-03 recorder room | 8 x 12 | Half a rack | Room AC | F-2 | 10 min UPS | Furnace recorders along one wall. |
| B18 | Billet Storage &amp; Saw | 18-01 | Cabinet | None | None | F-2 | None | Saw fines everywhere. |
| B21 | Machining Center | 21-104 network room | 14 x 16 | 2 racks free | Mini-split, 2019 | F-1 | 20 min UPS | Best room on the site. Feeder was F-3 until cell 5 went in (Nov 2023), then swung to F-1. |
| B22 | NDT &amp; Inspection | 22-110 | 10 x 12 | 2 racks free | Building HVAC | F-3 | None | One fiber entrance, from MH-9. |
| B25 | Shipping &amp; Receiving | 25-01 old dispatch office | 12 x 14 | Empty, 2 racks fit | None | F-3 | None | Dry, locks, new panelboard 2022. Baseboard heat only. Full of pallets of binders right now. Two fiber entrances, MH-13 and MH-9. |
| B27 | Powerhouse | 27 MCC aisle | n/a | None | None | F-2 | None | Logged 112 F on 6/24. No floor space. Cabinet on the column stays. |
| B30 | Maintenance Garage | 30-office | Cabinet | None | None | F-2 | None |   |
| B33 | Truck Gate &amp; Scale | 33-booth | Cabinet | None | Booth AC | F-2 | None |   |

**Sheet: Devices by building**

| Wired device count, June 2026. Counted ports with something live on them. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bldg | Name | Office PCs / printers | Desk phones | Plant terminals, scanner docks, test stations | Controls (PLC, drive, HMI, robot) | Cameras, doors, clocks | Building systems (HVAC, meters) | Wireless APs |
| B1 | Main Office | 210 | 240 | 0 | 0 | 28 | 36 | 22 |
| B3 | Engineering &amp; Met Lab | 84 | 60 | 38 | 22 | 10 | 14 | 10 |
| B7 | Die Shop | 26 | 18 | 30 | 46 | 14 | 10 | 9 |
| B10 | Open-Die Forge | 14 | 12 | 34 | 148 | 22 | 16 | 14 |
| B12 | 35K Press Shop | 22 | 20 | 58 | 384 | 36 | 28 | 22 |
| B14 | Ring Mill | 20 | 18 | 46 | 236 | 30 | 22 | 18 |
| B16 | Heat Treat | 8 | 8 | 28 | 142 | 20 | 26 | 12 |
| B18 | Billet Storage &amp; Saw | 10 | 10 | 26 | 64 | 16 | 8 | 12 |
| B21 | Machining Center | 38 | 30 | 72 | 168 | 34 | 24 | 20 |
| B22 | NDT &amp; Inspection | 24 | 16 | 64 | 38 | 14 | 12 | 8 |
| B25 | Shipping &amp; Receiving | 36 | 28 | 48 | 30 | 30 | 14 | 16 |
| B27 | Powerhouse | 4 | 6 | 8 | 120 | 10 | 58 | 4 |
| B30 | Maintenance Garage | 12 | 8 | 6 | 10 | 6 | 8 | 4 |
| B33 | Truck Gate &amp; Scale | 4 | 4 | 4 | 6 | 12 | 4 | 2 |
| Total |   | 512 | 478 | 462 | 1414 | 282 | 280 | 173 |
| B16 and B3 controls counts do not include the furnace recorders. Dana has that list. |   |   |   |   |   |   |   |   |
| B21 controls count does not include what is inside the five machine cells. See next tab. |   |   |   |   |   |   |   |   |
| Wireless, plant-wide, walks from building to building: 320 handhelds, 48 crane and truck tablets. |   |   |   |   |   |   |   |   |
| Servers in B1 data room: 62. Half of them go to the second core room when there is one. |   |   |   |   |   |   |   |   |

**Sheet: B21 machine cells**

| Each cell sits behind its own little router today and MES reaches it through a PC. Jerry wants the PCs gone. |   |   |   |   |
|---|---|---|---|---|
| Cell | What it is | Devices MES has to reach | Addresses inside the cell | Notes |
| Cell 1 | Grob 5-axis, landing gear | 18 | 192.168.1.0/24 | Builder set the addresses. Will not change them under warranty. |
| Cell 2 | Grob 5-axis, landing gear | 22 | 192.168.1.0/24 | Builder set the addresses. Will not change them under warranty. |
| Cell 3 | Mazak turn-mill, rings | 14 | 192.168.1.0/24 | Builder set the addresses. Will not change them under warranty. |
| Cell 4 | Deburr robots | 27 | 192.168.1.0/24 | Integrator out of business, no project file. |
| Cell 5 | Hermle + pallet pool | 19 | 192.168.1.0/24 | Builder set the addresses. Will not change them under warranty. |

## clev-wan-01\_routes.txt

[Open the file](inputs/clev-wan-01_routes.txt) · text, 2 KB

```
clev-wan-01#terminal length 0
clev-wan-01#show clock
14:17:52.204 EDT Mon Jul 6 2026
clev-wan-01#show ip route
Codes: L - local, C - connected, S - static, B - BGP, O - OSPF, * - candidate default

Gateway of last resort is 10.0.255.1 to network 0.0.0.0

B*    0.0.0.0/0          [20/0] via 10.0.255.1, 3w2d
B     10.0.0.0/16        [20/0] via 10.0.255.1, 3w2d
B     10.1.0.0/16        [20/0] via 10.0.255.1, 3w2d
S     10.2.0.0/16        [1/0] via 10.2.0.1
B     10.3.0.0/20        [20/0] via 10.0.255.9, 5w1d
B     10.4.0.0/19        [20/0] via 10.0.255.13, 2w6d
B     10.4.32.0/22       [20/0] via 10.0.255.13, 2w6d
B     10.5.0.0/21        [20/0] via 10.0.255.17, 11w0d
B     10.6.0.0/24        [20/0] via 10.0.255.21, 1w3d
B     10.6.1.0/24        [20/0] via 10.0.255.21, 1w3d
B     10.6.2.0/24        [20/0] via 10.0.255.25, 6d04h
B     10.6.4.0/24        [20/0] via 10.0.255.25, 6d04h
B     10.10.0.0/16       [20/0] via 10.0.255.1, 3w2d
B     10.20.0.0/14       [20/0] via 10.0.255.1, 3w2d
B     10.40.0.0/16       [20/0] via 10.0.255.1, 3w2d
B     10.41.0.0/20       [20/0] via 10.0.255.9, 5w1d
B     10.41.16.0/20      [20/0] via 10.0.255.9, 5w1d
B     10.41.32.0/21      [20/0] via 10.0.255.9, 5w1d
B     10.41.40.0/24      [20/0] via 10.0.255.9, 4w4d
B     10.41.104.0/21     [20/0] via 10.0.255.13, 2w6d
B     10.42.0.0/16       [20/0] via 10.0.255.1, 3w2d
B     10.43.0.0/16       [20/0] via 10.0.255.1, 3w2d
B     10.44.0.0/16       [20/0] via 10.0.255.1, 3w2d
B     10.64.0.0/12       [20/0] via 10.0.255.17, 11w0d
B     172.16.0.0/16      [20/0] via 10.0.255.1, 3w2d
B     172.20.0.0/16      [20/0] via 10.0.255.1, 3w2d
C     10.0.255.0/30      is directly connected, TenGigabitEthernet0/0/0
L     10.0.255.2/32      is directly connected, TenGigabitEthernet0/0/0
C     10.2.0.0/29        is directly connected, TenGigabitEthernet0/0/1

clev-wan-01#show ip bgp neighbors | include Description|remote AS
 Description: HQ-IND-WAN01
 BGP neighbor is 10.0.255.1,  remote AS 65000, internal MPLS
 Description: ASHTABULA via HQ
 BGP neighbor is 10.0.255.9,  remote AS 65003
 Description: ERIE via HQ
 BGP neighbor is 10.0.255.13,  remote AS 65004
 Description: WADSWORTH via HQ
 BGP neighbor is 10.0.255.17,  remote AS 65005
clev-wan-01#
```

## cruz\_recorder\_list.eml

[Open the file](inputs/cruz_recorder_list.eml) · email, 1 KB

```
From: Dana Cruz <dcruz@kingsburyrunforge.com>
To: Ryan Jensen <rjensen@kingsburyrunforge.com>
Date: Fri, 10 Jul 2026 08:41:03 -0400
Subject: Furnace recorder list

Hi Ryan,

The recorder list is in the share next to Austin's survey, furnace_recorders.csv. That is a straight export from the recorder software. It has 46 recorders in Heat Treat, 4 in the Met Lab, and the server they write to in the B1 data room.

Two things your designer needs to know.

The IP settings on the recorders are part of the validated setup. If anybody changes an address, a mask or a gateway on one, I have to do a system accuracy test and reissue the paperwork on that furnace before it can run aerospace work. I will not do that before the audit, and after the audit I can only get through a few a week. Count on the last one being done around the end of April 2027. The same goes for the server.

Moving the cable to a different switch is fine. That isn't a settings change.

If a recorder can't reach its server it buffers for four hours and then we have a gap. A gap means a review of every load in that furnace.

Thanks,
Dana
```

## fiber\_plant\_records.xlsx

[Open the file](inputs/fiber_plant_records.xlsx) · Excel workbook, 27 KB

**Sheet: Read me**

| Kingsbury Run Forge - Cleveland Works |   |
|---|---|
| Outside plant fiber and duct records (working copy) |   |
| Kept by: Austin Mendez, Plant Engineering |   |
| Last updated: 06/30/2026 |   |
| Cables | One row per cable. Route is the list of duct sections in order from the A end. Record length includes slack coils. |
| Strands | One row per strand. Loss is end to end, patch panel to patch panel, one-cord reference, so the connection at each end is in the number. Single-mode tested at 1310 nm, multimode at 850 nm. I kept the worse of the two directions. |
|   | PASS/FAIL is against our own acceptance number for that cable, nothing more. |
|   | In-service strands were not unpatched for the 2026 test, so they carry the last reading we had, if any. |
| Ducts | One row per section. "Vacant" is empty innerduct we could actually get a rope through in May. |
|   | All dark strands are LC/UPC at both panels. MH = manhole, B = building, EN = building entrance, DB = duct bank, PB = pipe bridge. |
| LAN strands come free once the old switches are pulled out. |   |
| New OS2 pulls on this site have tested 1.0 to 1.5 dB panel to panel at 1310. Use 1.5 for anything not built yet. |   |

**Sheet: Cables**

| Cable | Type | Strands | Year | A end | B end | Route (A to B) | Record length ft | Accept at or under dB | Notes |
|---|---|---|---|---|---|---|---|---|---|
| F-101 | Single-mode OS2 | 24 | 2004 | B1  (Main Office) | B7  (Die Shop) | EN-1N, DB-01, EN-7 | 725 | 3 |   |
| F-102 | Single-mode OS2 | 12 | 2004 | B1  (Main Office) | B10  (Open-Die Forge) | EN-1N, DB-01, EN-10W | 715 | 3 |   |
| F-103 | Single-mode OS2 | 24 | 2006 | B1  (Main Office) | B12  (35K Press Shop) | EN-1N, DB-01, DB-02, EN-12N | 1265 | 3 | DNC = old serial-over-fiber to the press controls. |
| F-104 | Single-mode OS2 | 12 | 2006 | B1  (Main Office) | B14  (Ring Mill) | EN-1N, DB-01, DB-02, DB-03, EN-14N | 1870 | 3 |   |
| F-105 | Multimode 50/125 OM3 | 24 | 2009 | B1  (Main Office) | B3  (Engineering &amp; Met Lab) | EN-1S, EN-3 | 405 | 3 | 50/125 laser-optimized. |
| F-106 | Single-mode OS2 | 24 | 2004 | B1  (Main Office) | B18  (Billet Storage &amp; Saw) | EN-1S, DB-04, EN-18 | 970 | 3 |   |
| F-107 | Multimode 62.5/125 | 24 | 1998 | B1  (Main Office) | B16  (Heat Treat) | EN-1S, DB-04, DB-05, EN-16N | 1440 | 3 | 62.5/125, FDDI-era (200/500 MHz·km). Carries old LAN at 1G. |
| F-108 | Single-mode OS2 | 48 | 2019 | B1  (Main Office) | B21  (Machining Center) | EN-1S, DB-04, DB-05, DB-06, EN-21 | 2015 | 3 | Six strands held for the power company (line relaying to the B21 switchgear). Not ours. |
| F-109 | Single-mode OS2 | 12 | 2007 | B1  (Main Office) | B33  (Truck Gate &amp; Scale) | EN-1S, DB-13, EN-33 | 990 | 3 |   |
| F-110 | Single-mode OS2 | 12 | 2007 | B33  (Truck Gate &amp; Scale) | B30  (Maintenance Garage) | EN-33, DB-08, EN-30 | 845 | 4 | Retested twice. Spliced twice at MH-10, no better. See D. Franklin. |
| F-111 | Single-mode OS2 | 12 | 2007 | B30  (Maintenance Garage) | B27  (Powerhouse) | EN-30, DB-09, EN-27 | 925 | 3 |   |
| F-112 | Multimode 62.5/125 | 12 | 1998 | B12  (35K Press Shop) | B16  (Heat Treat) | EN-12S, DB-06, EN-16N | 870 | 3 | 62.5/125 (200/500 MHz·km). Furnace/press interlock plus spares. |
| F-113 | Single-mode OS2 | 12 | 2012 | B21  (Machining Center) | B22  (NDT &amp; Inspection) | EN-21, DB-07, EN-22 | 845 | 3 |   |
| F-114 | Single-mode OS2 | 24 | 2019 | B21  (Machining Center) | B25  (Shipping &amp; Receiving) | EN-21S, EN-25 | 265 | 3 | Installed with the machining cells. |
| F-115 | Single-mode OS2 | 12 | 2012 | B14  (Ring Mill) | B22  (NDT &amp; Inspection) | EN-14S, EN-22 | 295 | 3 |   |
| F-116 | Single-mode OS2 | 12 | 2012 | B12  (35K Press Shop) | B21  (Machining Center) | EN-12S, EN-21 | 295 | 3 |   |
| F-117 | Multimode 50/125 OM3 | 12 | 2011 | B22  (NDT &amp; Inspection) | B25  (Shipping &amp; Receiving) | EN-22, EN-25N | 605 | 3 | 50/125 laser-optimized. |
| F-118 | Single-mode OS2 | 12 | 2014 | B25  (Shipping &amp; Receiving) | B27  (Powerhouse) | EN-25, DB-10, EN-27 | 1000 | 3 | SCADA = compressor/boiler trends to Shipping office HMI. |
| F-119 | Single-mode OS2 | 12 | 2014 | B27  (Powerhouse) | B16  (Heat Treat) | EN-27, EN-16S | 255 | 3 |   |

**Sheet: Strands**

| Cable | Strand | Tube | Color | Status | Used by | Test date | Wavelength nm | Loss dB | Result | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| F-101 | 1 | 1 | Blue | In service | Fire alarm |   |   |   |   |   |
| F-101 | 2 | 1 | Orange | In service | Fire alarm | 2005-04-11 | 1310 | 0.95 | PASS |   |
| F-101 | 3 | 1 | Green | Broken |   | 2026-05-08 | 1310 |   | FAIL | No light |
| F-101 | 4 | 1 | Brown | Broken |   | 2026-05-14 | 1310 |   | FAIL | No light |
| F-101 | 5 | 1 | Slate | Dark |   | 2026-04-08 | 1310 | 0.87 | PASS |   |
| F-101 | 6 | 1 | White | Dark |   | 2026-05-12 | 1310 | 0.92 | PASS |   |
| F-101 | 7 | 1 | Red | In service | CCTV | 2005-06-08 | 1310 | 0.9 | PASS |   |
| F-101 | 8 | 1 | Black | In service | CCTV | 2005-04-03 | 1310 | 0.86 | PASS |   |
| F-101 | 9 | 1 | Yellow | In service | LAN | 2005-02-21 | 1310 | 0.92 | PASS |   |
| F-101 | 10 | 1 | Violet | In service | LAN |   |   |   |   |   |
| F-101 | 11 | 1 | Rose | In service | Door access / clocks |   |   |   |   |   |
| F-101 | 12 | 1 | Aqua | In service | Door access / clocks |   |   |   |   |   |
| F-101 | 13 | 2 | Blue | In service | LAN | 2005-07-08 | 1310 | 0.86 | PASS |   |
| F-101 | 14 | 2 | Orange | In service | LAN | 2005-11-14 | 1310 | 0.8 | PASS |   |
| F-101 | 15 | 2 | Green | Dark |   | 2026-04-23 | 1310 | 0.92 | PASS |   |
| F-101 | 16 | 2 | Brown | Dark |   | 2026-05-06 | 1310 | 0.85 | PASS |   |
| F-101 | 17 | 2 | Slate | In service | Door access / clocks | 2005-06-01 | 1310 | 0.84 | PASS |   |
| F-101 | 18 | 2 | White | In service | Door access / clocks |   |   |   |   |   |
| F-101 | 19 | 2 | Red | Dark |   | 2026-05-11 | 1310 | 0.85 | PASS |   |
| F-101 | 20 | 2 | Black | Dark |   | 2026-04-10 | 1310 | 0.9 | PASS |   |
| F-101 | 21 | 2 | Yellow | In service | CCTV | 2005-12-27 | 1310 | 0.85 | PASS |   |
| F-101 | 22 | 2 | Violet | In service | CCTV |   |   |   |   |   |
| F-101 | 23 | 2 | Rose | Dark |   | 2026-04-21 | 1310 | 0.92 | PASS |   |
| F-101 | 24 | 2 | Aqua | Dark |   | 2026-05-11 | 1310 | 0.94 | PASS |   |
| F-102 | 1 | 1 | Blue | In service | Fire alarm | 2005-10-14 | 1310 | 0.98 | PASS |   |
| F-102 | 2 | 1 | Orange | In service | Fire alarm | 2005-09-18 | 1310 | 0.99 | PASS |   |
| F-102 | 3 | 1 | Green | Dark |   | 2026-04-29 | 1310 | 1.04 | PASS |   |
| F-102 | 4 | 1 | Brown | Dark |   | 2026-05-13 | 1310 | 1.02 | PASS |   |
| F-102 | 5 | 1 | Slate | Dark |   | 2026-04-08 | 1310 | 1.04 | PASS |   |
| F-102 | 6 | 1 | White | Dark |   | 2026-04-25 | 1310 | 0.95 | PASS |   |
| F-102 | 7 | 1 | Red | In service | LAN | 2005-09-27 | 1310 | 0.93 | PASS |   |
| F-102 | 8 | 1 | Black | In service | LAN | 2005-03-16 | 1310 | 0.99 | PASS |   |
| F-102 | 9 | 1 | Yellow | In service | CCTV |   |   |   |   |   |
| F-102 | 10 | 1 | Violet | In service | CCTV |   |   |   |   |   |
| F-102 | 11 | 1 | Rose | In service | LAN | 2005-02-27 | 1310 | 0.95 | PASS |   |
| F-102 | 12 | 1 | Aqua | In service | LAN |   |   |   |   |   |
| F-103 | 1 | 1 | Blue | In service | Fire alarm | 2007-03-08 | 1310 | 1.29 | PASS |   |
| F-103 | 2 | 1 | Orange | In service | Fire alarm |   |   |   |   |   |
| F-103 | 3 | 1 | Green | Dark |   | 2026-04-09 | 1310 | 1.25 | PASS |   |
| F-103 | 4 | 1 | Brown | Dark |   | 2026-04-25 | 1310 | 1.35 | PASS |   |
| F-103 | 5 | 1 | Slate | In service | LAN | 2007-03-24 | 1310 | 1.26 | PASS |   |
| F-103 | 6 | 1 | White | In service | LAN |   |   |   |   |   |
| F-103 | 7 | 1 | Red | In service | CCTV |   |   |   |   |   |
| F-103 | 8 | 1 | Black | In service | CCTV | 2007-11-19 | 1310 | 1.32 | PASS |   |
| F-103 | 9 | 1 | Yellow | In service | LAN |   |   |   |   |   |
| F-103 | 10 | 1 | Violet | In service | LAN | 2007-04-19 | 1310 | 1.23 | PASS |   |
| F-103 | 11 | 1 | Rose | In service | DNC |   |   |   |   |   |
| F-103 | 12 | 1 | Aqua | In service | DNC | 2007-05-23 | 1310 | 1.24 | PASS |   |
| F-103 | 13 | 2 | Blue | Dark |   | 2026-05-22 | 1310 | 1.27 | PASS |   |
| F-103 | 14 | 2 | Orange | Dark |   | 2026-05-07 | 1310 | 1.27 | PASS |   |
| F-103 | 15 | 2 | Green | In service | CCTV | 2007-03-05 | 1310 | 1.26 | PASS |   |
| F-103 | 16 | 2 | Brown | In service | CCTV | 2007-02-16 | 1310 | 1.34 | PASS |   |
| F-103 | 17 | 2 | Slate | Dark |   | 2026-04-15 | 1310 | 1.25 | PASS |   |
| F-103 | 18 | 2 | White | Dark |   | 2026-04-24 | 1310 | 1.32 | PASS |   |
| F-103 | 19 | 2 | Red | In service | LAN |   |   |   |   |   |
| F-103 | 20 | 2 | Black | In service | LAN | 2007-07-10 | 1310 | 1.2 | PASS |   |
| F-103 | 21 | 2 | Yellow | In service | LAN | 2007-10-13 | 1310 | 1.26 | PASS |   |
| F-103 | 22 | 2 | Violet | In service | LAN |   |   |   |   |   |
| F-103 | 23 | 2 | Rose | In service | DNC | 2007-02-06 | 1310 | 1.27 | PASS |   |

… (277 more rows in the original file)

**Sheet: Ducts**

| Section | Kind | From | To | Length ft | Innerducts | Occupied | Vacant | Condition |
|---|---|---|---|---|---|---|---|---|
| DB-01 | Duct bank | MH-1 | MH-2 | 450 | 5 | 4 | 1 | Good |
| DB-02 | Duct bank | MH-2 | MH-3 | 480 | 4 | 3 | 1 | Good |
| DB-03 | Duct bank | MH-3 | MH-4 | 550 | 4 | 2 | 2 | Good |
| DB-04 | Duct bank | MH-5 | MH-6 | 470 | 4 | 3 | 1 | Good |
| DB-05 | Duct bank | MH-6 | MH-7 | 440 | 4 | 3 | 1 | Good |
| DB-06 | Duct bank | MH-7 | MH-8 | 520 | 4 | 3 | 1 | Good |
| DB-07 | Duct bank | MH-8 | MH-9 | 540 | 4 | 3 | 1 | Good |
| DB-08 | Duct bank | MH-10 | MH-11 | 490 | 4 | 3 | 1 | One 4-inch duct flattened about 140 ft east of MH-10. F-110 is in it. |
| DB-09 | Duct bank | MH-11 | MH-12 | 590 | 4 | 3 | 1 | Good |
| DB-10 | Duct bank | MH-12 | MH-13 | 680 | 4 | 3 | 1 | Good |
| DB-11 | Duct bank | MH-1 | MH-5 | 380 | 4 | 4 | 0 | Full. Steam main over it. |
| DB-12 | Duct bank | MH-4 | MH-9 | 710 | 4 | 4 | 0 | Full |
| DB-13 | Duct bank | MH-5 | MH-10 | 470 | 4 | 3 | 1 | Good |
| DB-14 | Duct bank | MH-7 | MH-12 | 500 | 2 | 0 | 0 | COLLAPSED 2021 at the old turntable pit. No cable in it, no rope through it. |
| DB-15 | Duct bank | MH-9 | MH-13 | 500 | 4 | 3 | 1 | Silted, one innerduct cleared May 2026 |
| EN-1N | Building entrance | B1 | MH-1 | 90 | 5 | 4 | 1 |   |
| EN-1S | Building entrance | B1 | MH-5 | 280 | 6 | 5 | 1 |   |
| EN-3 | Building entrance | B3 | MH-5 | 90 | 3 | 2 | 1 |   |
| EN-7 | Building entrance | B7 | MH-2 | 120 | 3 | 2 | 1 |   |
| EN-10W | Building entrance | B10 | MH-2 | 110 | 3 | 2 | 1 |   |
| EN-10S | Building entrance | B10 | MH-7 | 170 | 3 | 2 | 1 |   |
| EN-12N | Building entrance | B12 | MH-3 | 130 | 3 | 2 | 1 |   |
| EN-12S | Building entrance | B12 | MH-8 | 150 | 3 | 2 | 1 |   |
| EN-14N | Building entrance | B14 | MH-4 | 130 | 3 | 2 | 1 |   |
| EN-14S | Building entrance | B14 | MH-9 | 160 | 3 | 2 | 1 |   |
| EN-16N | Building entrance | B16 | MH-7 | 120 | 3 | 2 | 1 |   |
| EN-16S | Building entrance | B16 | MH-12 | 110 | 3 | 2 | 1 |   |
| EN-18 | Building entrance | B18 | MH-6 | 130 | 3 | 2 | 1 |   |
| EN-21 | Building entrance | B21 | MH-8 | 120 | 4 | 3 | 1 |   |
| EN-21S | Building entrance | B21 | MH-13 | 130 | 3 | 2 | 1 |   |
| EN-22 | Building entrance | B22 | MH-9 | 110 | 4 | 3 | 1 |   |
| EN-25 | Building entrance | B25 | MH-13 | 110 | 3 | 2 | 1 |   |
| EN-25N | Building entrance | B25 | MH-9 | 440 | 3 | 2 | 1 |   |
| EN-27 | Building entrance | B27 | MH-12 | 120 | 4 | 3 | 1 |   |
| EN-30 | Building entrance | B30 | MH-11 | 130 | 3 | 2 | 1 |   |
| EN-33 | Building entrance | B33 | MH-10 | 150 | 3 | 2 | 1 |   |
| PB-1 | Pipe bridge | B27 | B16 | 240 | 1 | 0 | 1 | Air and condensate bridge, cable tray on the south side. Nothing in it today. |

## franklin\_fiber\_work\_and\_ducts.eml

[Open the file](inputs/franklin_fiber_work_and_ducts.eml) · email, 2 KB

```
From: Dmitri Franklin <dfranklin@kingsburyrunforge.com>
To: Ryan Jensen <rjensen@kingsburyrunforge.com>
Date: Wed, 08 Jul 2026 10:26:41 -0400
Subject: RE: what can you pull in August

Ryan,

Here is what I can give you.

I have the cable crew for the August shutdown and a PO that covers three pulls. Not four. The same crew goes to the substation job on the 24th and the next time I can get them is spring. Each pull is one 48-strand single-mode cable, one building panel to another building panel. Each one takes one empty innerduct in every section it goes through. They won't run a pull through the middle of a building and out the other side, and we don't splice in manholes any more, so no branching off halfway. Cable is on 2,500 ft reels. Take the section lengths off the duct tab and add 10 percent for slack and risers, and it has to fit on one reel.

No digging. There's no trench money this year. Use what's on the duct tab. Austin ran a rope through everything in May, so if it says zero, it's zero.

The pipe bridge between the Powerhouse and Heat Treat can take one cable in the tray. That counts as one of your three.

Things going on underground:

- DB-14 fell in at the old turntable pit in 2021. It isn't coming back.
- DB-08 has one flattened duct and the old B33 to B30 cable is in it. We spliced that cable twice and it still tests the same. It's crushed, so leave it as it is. The other duct in DB-08 is fine.
- Project 27-003, the new press foundation north of B12. Excavation starts March 1, 2027 and goes right through DB-03. Everything in DB-03 gets cut and abandoned that morning. The civil drawings don't put any duct back. Drawings freeze September 30, after that it's a change order and you don't want to see the number. MH-3 and MH-4 themselves stay.

Anything in the ducts that says fire alarm belongs to the alarm company. Tell me if you think one of those is going to be affected and I'll call them.

Dmitri

-----Original Message-----
From: Ryan Jensen
Sent: Monday, July 6, 2026 4:52 PM
To: Dmitri Franklin
Subject: what can you pull in August

Hey Dmitri, when you get a sec, how much new fiber can we get in the ground during shutdown, and is anybody digging anywhere in the next year or so? Want it in writing before we start drawing. Thanks man. RJ
```

## furnace\_recorders.csv

[Open the file](inputs/furnace_recorders.csv) · CSV table, 4 KB

| tag | furnace | bldg | ip\_address | subnet\_mask | gateway | writes\_to | last\_SAT | fw |
|---|---|---|---|---|---|---|---|---|
| PR-101 | RF-1 | B16 | 10.2.16.11 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-21 | 2.11 |
| PR-102 | RF-1 | B16 | 10.2.16.12 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-13 | 2.11 |
| PR-103 | RF-1 | B16 | 10.2.16.13 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-20 | 2.14 |
| PR-104 | CF-2 | B16 | 10.2.16.14 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-02 | 2.11 |
| PR-105 | CF-2 | B16 | 10.2.16.15 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-30 | 2.14 |
| PR-106 | CF-2 | B16 | 10.2.16.16 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-16 | 2.14 |
| PR-107 | CF-3 | B16 | 10.2.16.17 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-17 | 2.14 |
| PR-108 | CF-3 | B16 | 10.2.16.18 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-23 | 2.14 |
| PR-109 | CF-3 | B16 | 10.2.16.19 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-26 | 2.14 |
| PR-110 | CF-4 | B16 | 10.2.16.20 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-21 | 2.14 |
| PR-111 | CF-4 | B16 | 10.2.16.21 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-14 | 2.14 |
| PR-112 | CF-4 | B16 | 10.2.16.22 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-02 | 2.14 |
| PR-113 | CF-5 | B16 | 10.2.16.23 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-26 | 2.14 |
| PR-114 | CF-5 | B16 | 10.2.16.24 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-02 | 2.11 |
| PR-115 | CF-5 | B16 | 10.2.16.25 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-22 | 2.14 |
| PR-116 | VF-1 | B16 | 10.2.16.26 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-29 | 2.14 |
| PR-117 | VF-1 | B16 | 10.2.16.27 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-04 | 2.14 |
| PR-118 | VF-1 | B16 | 10.2.16.28 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-19 | 2.14 |
| PR-119 | VF-2 | B16 | 10.2.16.29 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-31 | 2.14 |
| PR-120 | VF-2 | B16 | 10.2.16.30 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-02 | 2.14 |
| PR-121 | VF-2 | B16 | 10.2.16.34 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-02 | 2.14 |
| PR-122 | AGE-1 | B16 | 10.2.16.35 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-25 | 2.11 |
| PR-123 | AGE-1 | B16 | 10.2.16.36 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-22 | 2.14 |
| PR-124 | AGE-1 | B16 | 10.2.16.37 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-18 | 2.14 |
| PR-125 | AGE-2 | B16 | 10.2.16.38 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-06 | 2.14 |
| PR-126 | AGE-2 | B16 | 10.2.16.39 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-07 | 2.14 |
| PR-127 | AGE-2 | B16 | 10.2.16.40 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-28 | 2.11 |
| PR-128 | AGE-3 | B16 | 10.2.16.41 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-17 | 2.14 |
| PR-129 | AGE-3 | B16 | 10.2.16.42 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-30 | 2.14 |
| PR-130 | AGE-3 | B16 | 10.2.16.43 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-13 | 2.14 |
| PR-131 | TMP-1 | B16 | 10.2.16.44 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-19 | 2.14 |
| PR-132 | TMP-1 | B16 | 10.2.16.45 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-21 | 2.14 |
| PR-133 | TMP-1 | B16 | 10.2.16.46 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-25 | 2.14 |
| PR-134 | TMP-2 | B16 | 10.2.16.47 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-13 | 2.14 |
| PR-135 | TMP-2 | B16 | 10.2.16.48 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-23 | 2.14 |
| PR-136 | TMP-2 | B16 | 10.2.16.49 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-20 | 2.14 |
| PR-137 | SOL-1 | B16 | 10.2.16.50 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-26 | 2.14 |
| PR-138 | SOL-1 | B16 | 10.2.16.51 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-23 | 2.14 |
| PR-139 | SOL-1 | B16 | 10.2.16.52 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-05 | 2.14 |
| PR-140 | SOL-2 | B16 | 10.2.16.53 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-01 | 2.14 |
| PR-141 | SOL-2 | B16 | 10.2.16.54 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-07 | 2.14 |
| PR-142 | SOL-2 | B16 | 10.2.16.55 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-07 | 2.14 |
| PR-143 | QUENCH | B16 | 10.2.16.56 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-19 | 2.14 |
| PR-144 | QUENCH | B16 | 10.2.16.57 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-11 | 2.11 |
| PR-145 | QUENCH | B16 | 10.2.16.58 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-06-24 | 2.14 |
| PR-146 | QUENCH | B16 | 10.2.16.59 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-04-03 | 2.14 |
| PR-160 | LAB-1 | B3 | 10.2.16.130 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-04 | 2.14 |
| PR-161 | LAB-2 | B3 | 10.2.16.131 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-07 | 2.14 |
| PR-162 | LAB-3 | B3 | 10.2.16.132 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-10 | 2.14 |
| PR-163 | LAB-4 | B3 | 10.2.16.133 | 255.255.0.0 | 0.0.0.0 | 10.2.1.40 | 2026-05-13 | 2.14 |
| PYROSRV | (server) | B1 | 10.2.1.40 | 255.255.0.0 | 0.0.0.0 |   |   |   |

## ipam\_export\_2026-07-06.csv

[Open the file](inputs/ipam_export_2026-07-06.csv) · CSV table, 1 KB

| prefix | status | assigned\_to | owner | comment |
|---|---|---|---|---|
| 10.0.0.0/16 | In use | Corporate HQ, Independence | Novak |   |
| 10.1.0.0/16 | In use | Corporate data center, Columbus colo | Novak |   |
| 10.2.0.0/16 | In use | Cleveland Works (flat) | Jensen | Retire after replacement |
| 10.3.0.0/20 | In use | Ashtabula ring rolling | Novak |   |
| 10.4.0.0/19 | In use | Erie PA Works | Novak |   |
| 10.5.0.0/21 | In use | Wadsworth fasteners | Novak |   |
| 10.6.0.0/21 | In use | Sales offices | Novak |   |
| 10.10.0.0/16 | In use | Remote access pools | Marshall |   |
| 10.20.0.0/14 | Reserved | Not usable, customer VPN NAT | Marshall |   |
| 10.40.0.0/16 | In use | Lab and test, HQ | Novak |   |
| 10.41.0.0/16 | Allocated | Cleveland Works replacement | Jensen | Parent. Children below as of 5/2026 |
| 10.41.0.0/18 | In use | Ashtabula expansion, phase 1 and 2 | Novak | Borrowed from Cleveland block 2024 |
| 10.41.64.0/19 | Free |   |   |   |
| 10.41.96.0/19 | Free |   |   |   |
| 10.41.128.0/18 | Free |   |   |   |
| 10.41.192.0/19 | Free |   |   |   |
| 10.41.224.0/20 | Free |   |   |   |
| 10.41.240.0/20 | Reserved | ERP cloud landing zone | Mendoza | Go-live 9/2026. Built, not yet advertised |
| 10.42.0.0/15 | In use | Cloud, production | Mendoza |   |
| 10.44.0.0/16 | In use | Cloud, non-production | Mendoza |   |
| 10.50.0.0/16 | Reserved | Possible acquisition | Novak | Do not use |
| 10.64.0.0/12 | In use | Wadsworth legacy NAT | Novak |   |
| 172.16.0.0/16 | In use | DMZ, HQ | Marshall |   |
| 172.20.0.0/16 | In use | Partner extranet | Marshall |   |
| 192.168.0.0/16 | Not managed | Machine builders and home routers |   | Never route this |

## steering\_notes\_2026-06-18.docx

[Open the file](inputs/steering_notes_2026-06-18.docx) · Word document, 38 KB

#### Works network replacement: steering notes and ground rules

Cleveland Works, Thursday June 18, 2026, 1:30 to 3:10, room 1-210. Notes by Ryan Jensen. Corrections in by June 22 are included.

There: Agnieszka Kennedy (VP Operations, chair), Dmitri Franklin (Plant Engineering), Jerry Begay (Controls), Brittany Novak (Corporate Network), Dana Cruz (Quality), Charlotte Marshall (Security), Ryan Jensen (IT Infrastructure).

##### Why we are here

The Works still runs as one flat network, 10.2.0.0/16, hung off a single core switch in the B1 data room. On Saturday May 9 that switch restarted twice and every production building lost something. Agnieszka wants it replaced with two cores and wants to know exactly what one dig or one fire can still take down when we are done.

##### Ground rules agreed

1.  Two cores. Core A stays in the B1 data room. Core B goes in a different building on a different 13.8 kV feeder. A UPS does not count as a second feeder. Feeder F-1 was down five hours in February.

2.  Every building switch uplinks straight to the cores at layer 3. Patching through another building's fiber panel is fine. Running an uplink through another building's switch is not.

3.  Tier A buildings get two uplinks, one to each core. No single thing outside the building may take out both: not a manhole, a duct section, a pipe bridge or another building.

4.  Tier B buildings get two uplinks, one to each core. They can share a route.

5.  Tier C buildings get one uplink, to either core.

6.  The two cores get two links between them, kept apart the same way as Tier A.

7.  Speeds: 25G for each Tier A uplink, 10G for each Tier B and C uplink, 100G for each core-to-core link.

8.  The new network is built next to the old one and proven before anything moves. Anything in service stays patched as it is until its own building cuts over, and the old core stays up until the last building is across.

9.  The design has to still stand up after the known construction work, not just on day one.

10. If a Tier A building cannot meet rule 3, name it, say what it is exposed to and why it was the one left out. Steering will sign a written exception. Nobody finds out from an outage.

11. Office IT, plant floor and building systems stay separate from each other across the whole site. Charlotte puts the firewall between them. Where it goes is her design.

12. Size for 30 percent more devices than the June count. No subnet bigger than a /23. No subnet spans two buildings unless there is a written reason.

13. The corporate WAN sees the Works as one summary route. Brittany does not want a list.

##### Building tiers

| Building | Name                  | Tier   | Finance estimate, first hour down |
|----------|-----------------------|--------|-----------------------------------|
| B1       | Main Office           | Core A |                                   |
| B3       | Engineering & Met Lab | C      |                                   |
| B7       | Die Shop              | B      |                                   |
| B10      | Open-Die Forge        | A      | \$19,000                          |
| B12      | 35K Press Shop        | A      | \$41,000                          |
| B14      | Ring Mill             | A      | \$27,000                          |
| B16      | Heat Treat            | A      | \$23,000                          |
| B18      | Billet Storage & Saw  | B      |                                   |
| B21      | Machining Center      | B      | \$6,500                           |
| B22      | NDT & Inspection      | B      |                                   |
| B25      | Shipping & Receiving  | B      | \$4,000                           |
| B27      | Powerhouse            | A      | Not worked out                    |
| B30      | Maintenance Garage    | C      |                                   |
| B33      | Truck Gate & Scale    | C      |                                   |

##### Discussion worth keeping

- Agnieszka: the Powerhouse is top of the list. No air and no hydraulics means no forge. It goes in Tier A. Nobody argued.

- Brittany: the MES database will run as a pair, one half at each core. If the two halves lose sight of each other they both stop taking writes until someone sorts it out by hand. In the test at Erie that took three hours, and it stops every building, not one.

- Brittany: each core gets its own WAN circuit, different carriers. The second carrier can land in any building on the site. She needs the Core B building number to place the order.

- Dana: the Nadcap pyrometry audit is November 16 to 20. Nothing that touches a furnace recorder changes before then, and she would rather explain the rest in writing. She will send a list.

- Dmitri: there is a small amount of fiber work he can fit in this summer. He will send what he can do and what else is going on underground.

- Charlotte: asked that nobody draw her firewall for her.

- Agnieszka asked for the design to be explained in words she can repeat to the board. She will not read a port list.

##### Dates

- Thursday July 23: design review with steering.

- August 10 to 21: summer shutdown.

- October 10 and 11, October 24 and 25: cutover weekends, two buildings each at most.

- December 24 to January 3: holiday shutdown. Last chance for the big buildings.
