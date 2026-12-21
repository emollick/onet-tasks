# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Fridley\_Network\_Diagram.pdf

[Open the file](output/26-0417_Fridley_Network_Diagram.pdf) · PDF, 45 KB

```
KESSEL-LIND
ELECTRIC COMPANY
Technology Systems
2915 Quarry Street NE
Minneapolis, MN 55413
BOTTINEAU PRESS
FRIDLEY PLANT
7640 Ashton Court NE
Fridley, MN 55432
LEGEND
10G uplink, OM4 fiber
10G uplink, twinax
WAN circuit, carrier Ethernet
1G server link, copper
Stack cables
Port-channel (LACP active)
Switch or stack member
Telecommunications room
VLANS
10
MGMT
10.24.0.0/24
15
AP
10.24.1.0/24
20
OFFICE
10.24.2.0/23
30
VOICE
10.24.4.0/24
40
PREPRESS
10.24.5.0/24
50
PRODUCTION
10.24.6.0/24
60
WLAN-STAFF
10.24.10.0/23
65
HANDHELD
10.24.12.0/24
70
SECURITY
10.24.8.0/24
90
FACILITIES
10.24.9.0/24
998
NATIVE-UNUSED, trunk native
999
PARKED, unused ports
REVISIONS
0   12/11/26   Issued for bench load
JOB
26-0417
DRAWN
CHECKED
DATE
12/11/2026
SCALE
None
NETWORK DIAGRAM
SHEET 1 OF 1
Built to NS-07 Rev 4, design basis
Rev 2, T-601 Rev 2 and CR-031
NETWORK DIAGRAM, FRIDLEY PLANT
NEM-MDF-CS01
Northeast plant MDF. 2 x C9300-24T. Loopback0 10.20.15.1. Existing
MDF, ROOM 116
IDF-A, ROOM 215
IDF-B, ROOM 313
MDF, ROOM 116
Gi1/0/23
PRIMARY WAN   MVF-EPL-204418
Mesabi Valley Fiber, 500 Mb/s, shaped to 475 Mb/s out
Northeast 10.20.255.9   Fridley 10.20.255.10   /30
OSPF area 0, cost 10, BFD 300 ms x 3
Fridley NID customer port 1, label MVF-204418
Gi2/0/23
SECONDARY WAN   TPT-31-EL-0772
Twin Ports Telecom, 100 Mb/s, shaped to 95 Mb/s out
Northeast 10.20.255.13   Fridley 10.20.255.14   /30
OSPF area 0, cost 100, BFD 300 ms x 3
Fridley NID customer port LAN1, label TPT-0772
FRD-MDF-CS01, member 1
C9300-24T with C9300-NM-8X
FRD-MDF-CS01, member 2
C9300-24T with C9300-NM-8X
CORE STACK
Loopback0
10.24.15.1/32
VLAN 10 10.24.0.1
2 x 50 cm
Gi1/0/24
Gi2/0/24
Gi1/0/1
Gi2/0/1
FRD-NAS01
Prepress storage
10.24.5.11  VLAN 40
Po11
Gi1/0/2
Gi2/0/2
FRD-APP01
Job tracking, RIP queue
10.24.5.12  VLAN 40
Po12
FRD-NVR01
Camera recorder
10.24.8.11  VLAN 70
Gi1/0/3
Te1/1/1
Te1/1/2
Te1/1/3
Te2/1/1
Te2/1/2
Te2/1/3
Te1/1/1
Te1/1/2
FRD-MDF-AS01
C9200L-48P-4X
Management 10.24.0.11
Gi1/0/1-36 drops   Gi1/0/41 UPS   Gi1/0/45-48 APs
Po1
Twinax, 3 m
Twinax, 3 m
VLANs
10, 15, 20, 30, 40, 60, 65, 70, 90
Drops
43 installed, 40 patched, 3 spare
APs
4 of the patched drops
Spare
M-014, M-032, M-038 (not patched)
UPS
10.24.0.21, Gi1/0/41
PoE
386 W of 592 W limit
Te1/1/1
Te2/1/1
FRD-IDFA-AS02
member 1, C9200L-48P-4X
Management 10.24.0.12
Gi1/0/1-40 drops
Gi1/0/41 UPS, 46-48 APs
FRD-IDFA-AS02
member 2, C9200L-48P-4X
Management 10.24.0.12
Gi2/0/1-16 drops
Gi2/0/46-48 APs
Po2
FB-1 strands 1-2
FP-1 p1 to FP-A p1
FB-1 strands 3-4
FP-1 p2 to FP-A p2
VLANs
10, 15, 20, 30, 50, 60, 65, 70, 90
Drops
65 installed, 62 patched, 3 spare
APs
6 of the patched drops
Spare
A-020, A-021, A-022 (not patched)
UPS
10.24.0.22, Gi1/0/41
PoE
Member 1 252 W, member 2 249 W, limit 592 W each
Te1/1/1
Te1/1/2
FRD-IDFB-AS03
C9200L-48P-4X
Management 10.24.0.13
Gi1/0/1-34 drops   Gi1/0/41 UPS   Gi1/0/44-48 APs
Po3
FB-2 strands 1-2
FP-1 p7 to FP-B p1
FB-2 strands 3-4
FP-1 p8 to FP-B p2
VLANs
10, 15, 20, 30, 50, 60, 65, 70
Drops
41 installed, 39 patched, 2 spare
APs
5 of the patched drops
Spare
B-015, B-040 (not patched)
UPS
10.24.0.23, Gi1/0/41
PoE
388 W of 592 W limit
DROPS AND ACCESS POINTS
Closet
Installed
Patched
Spare
Access points
MDF, AS01
43
40
3
4
IDF-A, AS02
65
62
3
6
IDF-B, AS03
41
39
2
5
Site total
149
141
8
15
NOTES
1. Every port on every switch is in the port and address schedule, Ports sheet. Ports not shown here are unused and shut down.
2. Trunks between switches use native VLAN 998. The allowed list at both ends is the VLAN list shown for the closet.
3. OM4 uplinks use an SFP-10G-SR-S at each end. Strands 5-12 of FB-1 and FB-2 are dark.
4. All gateways are on FRD-MDF-CS01, first address in each subnet. The default route comes from Northeast by OSPF.
5. Access points use native VLAN 15 and carry VLANs 60 and 65 tagged.
```

## 26-0417\_Fridley\_Port\_and\_Address\_Schedule.xlsx

[Open the file](output/26-0417_Fridley_Port_and_Address_Schedule.xlsx) · Excel workbook, 38 KB

**Sheet: Ports**

| Switch | Closet | Member | Port | Drop | Patch panel | Panel position | Room | Device | Profile | Access or native VLAN | Voice VLAN | Allowed VLANs | Speed and duplex | PoE watts | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/1 |   |   |   | 116 MDF | FRD-NAS01 | Server | 40 |   |   | Auto |   | SERVER FRD-NAS01 NIC1 |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/2 |   |   |   | 116 MDF | FRD-APP01 | Server | 40 |   |   | Auto |   | SERVER FRD-APP01 NIC1 |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/3 |   |   |   | 116 MDF | FRD-NVR01 | Server | 70 |   |   | Auto |   | SERVER FRD-NVR01 |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/4 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/5 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/6 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/7 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/8 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/9 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/10 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/11 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/12 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/13 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/14 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/15 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/16 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/17 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/18 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/19 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/20 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/21 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/22 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/23 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Gi1/0/24 |   |   |   | 116 MDF | NEM-MDF-CS01 | WAN | Routed |   |   | Auto |   | WAN PRI MVF-EPL-204418 TO NEM-MDF-CS01 Gi1/0/23 |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/1 |   |   |   | 116 MDF | FRD-MDF-AS01 | Downlink | 998 |   | 10,15,20,30,40,60,65,70,90 | 10G/Full |   | DOWNLINK FRD-MDF-AS01 Te1/1/1 |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/2 |   | FP-1 | 1 | 116 MDF | FRD-IDFA-AS02 | Downlink | 998 |   | 10,15,20,30,50,60,65,70,90 | 10G/Full |   | DOWNLINK FRD-IDFA-AS02 Te1/1/1 |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/3 |   | FP-1 | 7 | 116 MDF | FRD-IDFB-AS03 | Downlink | 998 |   | 10,15,20,30,50,60,65,70 | 10G/Full |   | DOWNLINK FRD-IDFB-AS03 Te1/1/1 |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/4 |   |   |   |   |   | X0 | 999 |   |   | 10G/Full |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/5 |   |   |   |   |   | X0 | 999 |   |   | 10G/Full |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/6 |   |   |   |   |   | X0 | 999 |   |   | 10G/Full |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/7 |   |   |   |   |   | X0 | 999 |   |   | 10G/Full |   | UNUSED |
| FRD-MDF-CS01 | MDF | 1 | Te1/1/8 |   |   |   |   |   | X0 | 999 |   |   | 10G/Full |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/1 |   |   |   | 116 MDF | FRD-NAS01 | Server | 40 |   |   | Auto |   | SERVER FRD-NAS01 NIC2 |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/2 |   |   |   | 116 MDF | FRD-APP01 | Server | 40 |   |   | Auto |   | SERVER FRD-APP01 NIC2 |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/3 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/4 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/5 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/6 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/7 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/8 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/9 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/10 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/11 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/12 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/13 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/14 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/15 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/16 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/17 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/18 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/19 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/20 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/21 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/22 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/23 |   |   |   |   |   | X0 | 999 |   |   | Auto |   | UNUSED |
| FRD-MDF-CS01 | MDF | 2 | Gi2/0/24 |   |   |   | 116 MDF | NEM-MDF-CS01 | WAN | Routed |   |   | Auto |   | WAN SEC TPT-31-EL-0772 TO NEM-MDF-CS01 Gi2/0/23 |
| FRD-MDF-CS01 | MDF | 2 | Te2/1/1 |   |   |   | 116 MDF | FRD-MDF-AS01 | Downlink | 998 |   | 10,15,20,30,40,60,65,70,90 | 10G/Full |   | DOWNLINK FRD-MDF-AS01 Te1/1/2 |
| FRD-MDF-CS01 | MDF | 2 | Te2/1/2 |   | FP-1 | 2 | 116 MDF | FRD-IDFA-AS02 | Downlink | 998 |   | 10,15,20,30,50,60,65,70,90 | 10G/Full |   | DOWNLINK FRD-IDFA-AS02 Te2/1/1 |
| FRD-MDF-CS01 | MDF | 2 | Te2/1/3 |   | FP-1 | 8 | 116 MDF | FRD-IDFB-AS03 | Downlink | 998 |   | 10,15,20,30,50,60,65,70 | 10G/Full |   | DOWNLINK FRD-IDFB-AS03 Te1/1/2 |

… (217 more rows and more columns in the original file)

**Sheet: Addresses**

| Address | Device | Use | VLAN | VLAN name | Mask | Gateway | Switch | Port | Drop | Location | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.20.255.9 | NEM-MDF-CS01 | Primary WAN MVF-EPL-204418, Northeast end | Routed |   | 255.255.255.252 |   | NEM-MDF-CS01 | Gi1/0/23 |   | Northeast MDF | Already configured at Northeast |
| 10.20.255.10 | FRD-MDF-CS01 | Primary WAN MVF-EPL-204418, Fridley end | Routed |   | 255.255.255.252 |   | FRD-MDF-CS01 | Gi1/0/24 |   | 116 MDF |   |
| 10.20.255.13 | NEM-MDF-CS01 | Secondary WAN TPT-31-EL-0772, Northeast end | Routed |   | 255.255.255.252 |   | NEM-MDF-CS01 | Gi2/0/23 |   | Northeast MDF | Already configured at Northeast |
| 10.20.255.14 | FRD-MDF-CS01 | Secondary WAN TPT-31-EL-0772, Fridley end | Routed |   | 255.255.255.252 |   | FRD-MDF-CS01 | Gi2/0/24 |   | 116 MDF |   |
| 10.24.0.1 | FRD-MDF-CS01 | Gateway, VLAN 10 MGMT | 10 | MGMT | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan10 |   | 116 MDF |   |
| 10.24.0.11 | FRD-MDF-AS01 | Switch management | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-MDF-AS01 | Vlan10 |   | 116 MDF |   |
| 10.24.0.12 | FRD-IDFA-AS02 | Switch management | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-IDFA-AS02 | Vlan10 |   | 215 IDF-A |   |
| 10.24.0.13 | FRD-IDFB-AS03 | Switch management | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-IDFB-AS03 | Vlan10 |   | 313 IDF-B |   |
| 10.24.0.21 | UPS MDF | UPS network card | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-MDF-AS01 | Gi1/0/41 |   | 116 MDF |   |
| 10.24.0.22 | UPS IDF-A | UPS network card | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-IDFA-AS02 | Gi1/0/41 |   | 215 IDF-A |   |
| 10.24.0.23 | UPS IDF-B | UPS network card | 10 | MGMT | 255.255.255.0 | 10.24.0.1 | FRD-IDFB-AS03 | Gi1/0/41 |   | 313 IDF-B |   |
| 10.24.1.1 | FRD-MDF-CS01 | Gateway, VLAN 15 AP | 15 | AP | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan15 |   | 116 MDF |   |
| 10.24.2.1 | FRD-MDF-CS01 | Gateway, VLAN 20 OFFICE | 20 | OFFICE | 255.255.254.0 |   | FRD-MDF-CS01 | Vlan20 |   | 116 MDF |   |
| 10.24.4.1 | FRD-MDF-CS01 | Gateway, VLAN 30 VOICE | 30 | VOICE | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan30 |   | 116 MDF |   |
| 10.24.5.1 | FRD-MDF-CS01 | Gateway, VLAN 40 PREPRESS | 40 | PREPRESS | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan40 |   | 116 MDF |   |
| 10.24.5.11 | FRD-NAS01 | Prepress storage | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-CS01 | Gi1/0/1, Gi2/0/1 (Po11) |   | 116 MDF |   |
| 10.24.5.12 | FRD-APP01 | Job tracking and RIP queue server | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-CS01 | Gi1/0/2, Gi2/0/2 (Po12) |   | 116 MDF |   |
| 10.24.5.21 | RIP-01 | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/24 | M-027 | 110 Prepress |   |
| 10.24.5.22 | RIP-02 | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/25 | M-028 | 110 Prepress |   |
| 10.24.5.23 | PRF-01 inkjet proofer | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/26 | M-029 | 110 Prepress |   |
| 10.24.5.24 | PRF-02 inkjet proofer | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/27 | M-030 | 110 Prepress |   |
| 10.24.5.25 | CTP-01 platesetter | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/28 | M-033 | 111 Plate room |   |
| 10.24.5.26 | CTP-02 plate processor | Prepress device | 40 | PREPRESS | 255.255.255.0 | 10.24.5.1 | FRD-MDF-AS01 | Gi1/0/29 | M-034 | 111 Plate room |   |
| 10.24.6.1 | FRD-MDF-CS01 | Gateway, VLAN 50 PRODUCTION | 50 | PRODUCTION | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan50 |   | 116 MDF |   |
| 10.24.6.21 | PRS-01 press 1 console | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/3 | A-003 | 200 Press hall |   |
| 10.24.6.22 | PRS-02 press 1 feeder gateway | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/4 | A-004 | 200 Press hall |   |
| 10.24.6.23 | PRS-03 press 1 color bar scanner | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/5 | A-005 | 200 Press hall |   |
| 10.24.6.24 | PRS-04 press 2 console | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/8 | A-009 | 200 Press hall |   |
| 10.24.6.25 | PRS-05 press 2 feeder gateway | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/9 | A-010 | 200 Press hall |   |
| 10.24.6.26 | PRS-06 press 2 color bar scanner | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/10 | A-011 | 200 Press hall |   |
| 10.24.6.27 | PRS-07 press 3 console | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/15 | A-016 | 200 Press hall |   |
| 10.24.6.28 | PRS-08 ink dispenser | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/20 | A-025 | 202 Ink room |   |
| 10.24.6.29 | PRS-09 sheet scanner | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/26 | A-031 | 203 QC lab |   |
| 10.24.6.30 | BND-01 cutter 1 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/27 | A-033 | 210 Bindery |   |
| 10.24.6.31 | BND-02 cutter 2 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/28 | A-034 | 210 Bindery |   |
| 10.24.6.32 | BND-03 folder 1 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/29 | A-035 | 210 Bindery |   |
| 10.24.6.33 | BND-04 folder 2 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/30 | A-036 | 210 Bindery |   |
| 10.24.6.34 | BND-05 folder 3 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/31 | A-037 | 210 Bindery |   |
| 10.24.6.35 | BND-06 saddle stitcher | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/32 | A-038 | 210 Bindery |   |
| 10.24.6.36 | BND-07 perfect binder | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/33 | A-039 | 210 Bindery |   |
| 10.24.6.37 | BND-08 three-knife trimmer | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFA-AS02 | Gi1/0/34 | A-040 | 210 Bindery |   |
| 10.24.6.38 | MAL-01 inserter 1 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/6 | B-006 | 300 Mailing floor |   |
| 10.24.6.39 | MAL-02 inserter 2 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/7 | B-007 | 300 Mailing floor |   |
| 10.24.6.40 | MAL-03 inserter 3 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/8 | B-008 | 300 Mailing floor |   |
| 10.24.6.41 | MAL-04 inkjet line 1 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/9 | B-010 | 300 Mailing floor |   |
| 10.24.6.42 | MAL-05 inkjet line 2 | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/10 | B-011 | 300 Mailing floor |   |
| 10.24.6.43 | MAL-06 tabber | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/11 | B-012 | 300 Mailing floor |   |
| 10.24.6.44 | MAL-07 poly bagger | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/12 | B-013 | 300 Mailing floor |   |
| 10.24.6.45 | MAL-08 sorter | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/13 | B-014 | 300 Mailing floor |   |
| 10.24.6.46 | MAL-09 platform scale | Production equipment | 50 | PRODUCTION | 255.255.255.0 | 10.24.6.1 | FRD-IDFB-AS03 | Gi1/0/20 | B-023 | 302 Postal verification |   |
| 10.24.8.1 | FRD-MDF-CS01 | Gateway, VLAN 70 SECURITY | 70 | SECURITY | 255.255.255.0 |   | FRD-MDF-CS01 | Vlan70 |   | 116 MDF |   |
| 10.24.8.11 | FRD-NVR01 | Camera recorder | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-MDF-CS01 | Gi1/0/3 |   | 116 MDF |   |
| 10.24.8.51 | DC-01 front entry | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-MDF-AS01 | Gi1/0/2 | M-002 | 101 Reception |   |
| 10.24.8.52 | DC-02 MDF door | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-MDF-AS01 | Gi1/0/35 | M-041 | 116 MDF |   |
| 10.24.8.53 | DC-03 plant entry | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-MDF-AS01 | Gi1/0/36 | M-043 | 108 Corridor |   |
| 10.24.8.54 | DC-04 ink room | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-IDFA-AS02 | Gi1/0/23 | A-028 | 202 Ink room |   |
| 10.24.8.55 | DC-05 maintenance | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-IDFA-AS02 | Gi2/0/8 | A-056 | 212 Maintenance shop |   |
| 10.24.8.56 | DC-06 east dock man door | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-IDFA-AS02 | Gi2/0/11 | A-059 | 214 East dock |   |
| 10.24.8.57 | DC-07 IDF-A door | Door controller | 70 | SECURITY | 255.255.255.0 | 10.24.8.1 | FRD-IDFA-AS02 | Gi2/0/16 | A-065 | 215 IDF-A |   |

… (31 more rows in the original file)

**Sheet: VLANs**

| VLAN | Name | Subnet | Gateway | DHCP range | DHCP relay | Switches that carry it | Notes |
|---|---|---|---|---|---|---|---|
| 10 | MGMT | 10.24.0.0/24 | 10.24.0.1 | None | None | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 15 | AP | 10.24.1.0/24 | 10.24.1.1 | 10.24.1.100 to 10.24.1.199 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 | Native VLAN on access point ports |
| 20 | OFFICE | 10.24.2.0/23 | 10.24.2.1 | 10.24.2.100 to 10.24.3.249 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 30 | VOICE | 10.24.4.0/24 | 10.24.4.1 | 10.24.4.50 to 10.24.4.249 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 40 | PREPRESS | 10.24.5.0/24 | 10.24.5.1 | 10.24.5.100 to 10.24.5.199 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01 |   |
| 50 | PRODUCTION | 10.24.6.0/24 | 10.24.6.1 | None | None | FRD-MDF-CS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 60 | WLAN-STAFF | 10.24.10.0/23 | 10.24.10.1 | 10.24.10.50 to 10.24.11.249 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 65 | HANDHELD | 10.24.12.0/24 | 10.24.12.1 | 10.24.12.50 to 10.24.12.249 | 10.20.14.11, 10.20.14.12 | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 70 | SECURITY | 10.24.8.0/24 | 10.24.8.1 | None | None | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 |   |
| 90 | FACILITIES | 10.24.9.0/24 | 10.24.9.1 | None | None | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02 |   |
| 998 | NATIVE-UNUSED | None | None | None | None | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 | Native VLAN on switch-to-switch trunks. Not in any allowed list |
| 999 | PARKED | None | None | None | None | FRD-MDF-CS01, FRD-MDF-AS01, FRD-IDFA-AS02, FRD-IDFB-AS03 | Local to each switch, for unused ports. Not in any allowed list |

**Sheet: Links and PoE**

| Switch-to-switch links |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Link | Core end | Core end panel | Access end | Access end panel | Port-channel, both ends | Cable | Rate | Medium | Optic, each end | Fiber strands | Native VLAN | Allowed VLANs | Notes |
| FRD-MDF-AS01 link 1 | FRD-MDF-CS01 Te1/1/1 | None, direct | FRD-MDF-AS01 Te1/1/1 | None, direct | Po1, LACP active | SFP-H10GB-CU3M | 10 Gb/s | Twinax, 3 m | Built into cable | None | 998 | 10,15,20,30,40,60,65,70,90 | Same rack |
| FRD-MDF-AS01 link 2 | FRD-MDF-CS01 Te2/1/1 | None, direct | FRD-MDF-AS01 Te1/1/2 | None, direct | Po1, LACP active | SFP-H10GB-CU3M | 10 Gb/s | Twinax, 3 m | Built into cable | None | 998 | 10,15,20,30,40,60,65,70,90 | Same rack |
| FRD-IDFA-AS02 link 1 | FRD-MDF-CS01 Te1/1/2 | FP-1 port 1 | FRD-IDFA-AS02 Te1/1/1 | FP-A port 1 | Po2, LACP active | FB-1 | 10 Gb/s | OM4 multimode | SFP-10G-SR-S | 1-2 | 998 | 10,15,20,30,50,60,65,70,90 | 148 ft. LC-LC OM4 cord at each end |
| FRD-IDFA-AS02 link 2 | FRD-MDF-CS01 Te2/1/2 | FP-1 port 2 | FRD-IDFA-AS02 Te2/1/1 | FP-A port 2 | Po2, LACP active | FB-1 | 10 Gb/s | OM4 multimode | SFP-10G-SR-S | 3-4 | 998 | 10,15,20,30,50,60,65,70,90 | 148 ft. LC-LC OM4 cord at each end |
| FRD-IDFB-AS03 link 1 | FRD-MDF-CS01 Te1/1/3 | FP-1 port 7 | FRD-IDFB-AS03 Te1/1/1 | FP-B port 1 | Po3, LACP active | FB-2 | 10 Gb/s | OM4 multimode | SFP-10G-SR-S | 1-2 | 998 | 10,15,20,30,50,60,65,70 | 236 ft. LC-LC OM4 cord at each end |
| FRD-IDFB-AS03 link 2 | FRD-MDF-CS01 Te2/1/3 | FP-1 port 8 | FRD-IDFB-AS03 Te1/1/2 | FP-B port 2 | Po3, LACP active | FB-2 | 10 Gb/s | OM4 multimode | SFP-10G-SR-S | 3-4 | 998 | 10,15,20,30,50,60,65,70 | 236 ft. LC-LC OM4 cord at each end |
| WAN links |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Fridley end | Fridley NID | Northeast end | Circuit number | Carrier | Subnet | Rate | Medium | Optic | Outbound shaper | OSPF cost | Fridley address | Northeast address |
| Primary | FRD-MDF-CS01 Gi1/0/24 | Customer port 1, label MVF-204418 | NEM-MDF-CS01 Gi1/0/23 | MVF-EPL-204418 | Mesabi Valley Fiber | 10.20.255.8/30 | 500 Mb/s | 1000BASE-T copper, autonegotiate | None, RJ-45 | 475 Mb/s | 10 | 10.20.255.10 | 10.20.255.9 |
| Secondary | FRD-MDF-CS01 Gi2/0/24 | Customer port LAN1, label TPT-0772 | NEM-MDF-CS01 Gi2/0/23 | TPT-31-EL-0772 | Twin Ports Telecom | 10.20.255.12/30 | 100 Mb/s | 1000BASE-T copper, autonegotiate | None, RJ-45 | 95 Mb/s | 100 | 10.20.255.14 | 10.20.255.13 |
| PoE load per switch member |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch | Member | IP phones, 8 W | Cameras, 13 W | Door controllers, 25 W | Access points, 30 W | Load, W | Budget, W | Limit, 80% of budget, W | Margin to limit, W | Load, % of budget | Result |   |   |
| FRD-MDF-AS01 | 1 | 19 | 3 | 3 | 4 | 386 | 740 | 592 | 206 | 0.5216 | Within limit |   |   |
| FRD-IDFA-AS02 | 1 | 9 | 5 | 1 | 3 | 252 | 740 | 592 | 340 | 0.3405 | Within limit |   |   |
| FRD-IDFA-AS02 | 2 | 4 | 4 | 3 | 3 | 249 | 740 | 592 | 343 | 0.3365 | Within limit |   |   |
| FRD-IDFB-AS03 | 1 | 9 | 7 | 3 | 5 | 388 | 740 | 592 | 204 | 0.5243 | Within limit |   |   |
| Planning watts and the 80 percent limit are from NS-07 section 10. FRD-MDF-CS01 is the C9300-24T data model and supplies no PoE. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Strands 5-12 of FB-1 and FB-2 are dark and capped (drawing T-601). |   |   |   |   |   |   |   |   |   |   |   |   |   |

## FRD-IDFA-AS02.txt

[Open the file](output/FRD-IDFA-AS02.txt) · text, 29 KB

```
! FRD-IDFA-AS02
! 2 x C9200L-48P-4X, stacked, IOS XE 17.12.4
! Bottineau Press Company, Fridley plant, IDF-A, room 215
! Job 26-0417. Issued 2026-12-11. Built to NS-07 Rev 4 and design basis Rev 2
! Complete configuration for a factory-reset switch. Replace the double-angle-bracket tokens at load.
! Set on the bench first: software image, license, stack numbering and priority, SSH keys, SNMPv3 user.
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname FRD-IDFA-AS02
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
switch 2 provision c9200l-48p-4x
!
ip dhcp snooping vlan 15,20,30,60,65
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
interface Port-channel2
 description UPLINK FRD-MDF-CS01 Po2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 description UNUSED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description A-001 Press supervisor 1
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
 description A-002 Press supervisor 2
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
 description A-003 PRS-01 press 1 console
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/4
 description A-004 PRS-02 press 1 feeder gateway
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/5
 description A-005 PRS-03 press 1 color bar scanner
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/6
 description A-006 TERM-02 press 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/7
 description A-007 Press 1 column phone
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
 description A-009 PRS-04 press 2 console
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/9
 description A-010 PRS-05 press 2 feeder gateway
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/10
 description A-011 PRS-06 press 2 color bar scanner
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/11
 description A-012 TERM-03 press 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/12
 description A-013 Press 2 column phone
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
 description A-014 CAM-04 press hall NE
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/14
 description A-015 CAM-05 press hall SE
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/15
 description A-016 PRS-07 press 3 console
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/16
 description A-017 TERM-04 press 3
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/17
 description A-018 Press 3 column phone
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
interface GigabitEthernet1/0/18
 description A-023 CAM-06 press hall NW
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/19
 description A-024 CAM-07 press hall SW
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/20
 description A-025 PRS-08 ink dispenser
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/21
 description A-026 TERM-05 ink room
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/22
 description A-027 CAM-08 ink room
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/23
 description A-028 DC-04 ink room
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/24
 description A-029 QC bench 1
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
interface GigabitEthernet1/0/25
 description A-030 QC bench 2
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
interface GigabitEthernet1/0/26
 description A-031 PRS-09 sheet scanner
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
 description A-033 BND-01 cutter 1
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
 description A-034 BND-02 cutter 2
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/29
 description A-035 BND-03 folder 1
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/30
 description A-036 BND-04 folder 2
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/31
 description A-037 BND-05 folder 3
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/32
 description A-038 BND-06 saddle stitcher
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/33
 description A-039 BND-07 perfect binder
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/34
 description A-040 BND-08 three-knife trimmer
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/35
 description A-041 TERM-06 cutters
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/36
 description A-042 TERM-07 folders
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/37
 description A-043 TERM-08 stitcher
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/38
 description A-044 TERM-09 binder
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/39
 description A-046 Bindery column phone E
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
interface GigabitEthernet1/0/40
 description A-047 Bindery column phone W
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
interface GigabitEthernet1/0/41
 description UPS IDF-A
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
 description A-050 FRD-AP-09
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
 description A-032 FRD-AP-07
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
 description A-008 FRD-AP-05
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
 description UPLINK FRD-MDF-CS01 Te1/1/2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet1/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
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
interface GigabitEthernet2/0/1
 description A-048 CAM-09 bindery N
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/2
 description A-049 CAM-10 bindery S
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/3
 description A-051 Bindery supervisor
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
interface GigabitEthernet2/0/4
 description A-052 LBL-01 skid label printer
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/5
 description A-053 Maintenance lead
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
interface GigabitEthernet2/0/6
 description A-054 Maintenance bench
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
interface GigabitEthernet2/0/7
 description A-055 BAS-03 compressor controller
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/8
 description A-056 DC-05 maintenance
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/9
 description A-057 BAS-04 RTU controller
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/10
 description A-058 BAS-05 press hall humidity
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/11
 description A-059 DC-06 east dock man door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/12
 description A-060 CAM-11 east dock inside
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/13
 description A-061 CAM-12 east yard
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/14
 description A-062 Paper receiving desk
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
interface GigabitEthernet2/0/15
 description A-063 LBL-02 roll label printer
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/16
 description A-065 DC-07 IDF-A door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet2/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/25
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/26
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/27
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/28
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/29
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/30
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/31
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/32
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/33
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/34
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/35
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/37
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/38
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/39
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/40
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/41
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/42
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/43
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/44
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/45
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/46
 description A-064 FRD-AP-10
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
interface GigabitEthernet2/0/47
 description A-045 FRD-AP-08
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
interface GigabitEthernet2/0/48
 description A-019 FRD-AP-06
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
interface TenGigabitEthernet2/1/1
 description UPLINK FRD-MDF-CS01 Te2/1/2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet2/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/4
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
 ip address 10.24.0.12 255.255.255.0
!
ip default-gateway 10.24.0.1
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
snmp-server location Fridley, IDF-A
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
banner login #
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
#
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
```

## FRD-IDFB-AS03.txt

[Open the file](output/FRD-IDFB-AS03.txt) · text, 18 KB

```
! FRD-IDFB-AS03
! C9200L-48P-4X, IOS XE 17.12.4
! Bottineau Press Company, Fridley plant, IDF-B, room 313
! Job 26-0417. Issued 2026-12-11. Built to NS-07 Rev 4 and design basis Rev 2
! Complete configuration for a factory-reset switch. Replace the double-angle-bracket tokens at load.
! Set on the bench first: software image, license, stack numbering and priority, SSH keys, SNMPv3 user.
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname FRD-IDFB-AS03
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
ip dhcp snooping vlan 15,20,30,60,65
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
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKED
!
interface Port-channel3
 description UPLINK FRD-MDF-CS01 Po3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 description UNUSED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description B-001 Mailing manager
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
 description B-002 Postal clerk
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
 description B-003 Data processing 1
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
 description B-004 Data processing 2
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
 description B-005 MFP-02 mailing copier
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
 description B-006 MAL-01 inserter 1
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
interface GigabitEthernet1/0/7
 description B-007 MAL-02 inserter 2
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/8
 description B-008 MAL-03 inserter 3
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/9
 description B-010 MAL-04 inkjet line 1
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/10
 description B-011 MAL-05 inkjet line 2
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/11
 description B-012 MAL-06 tabber
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/12
 description B-013 MAL-07 poly bagger
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/13
 description B-014 MAL-08 sorter
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/14
 description B-016 TERM-10 inserters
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
 description B-017 TERM-11 inkjet
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/16
 description B-018 Mailing column phone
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
interface GigabitEthernet1/0/17
 description B-019 CAM-13 mailing E
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/18
 description B-020 CAM-14 mailing W
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/19
 description B-022 USPS clerk desk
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
interface GigabitEthernet1/0/20
 description B-023 MAL-09 platform scale
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/21
 description B-024 DC-08 postal cage
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/22
 description B-025 CAM-15 postal cage
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/23
 description B-028 CAM-16 warehouse N
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/24
 description B-029 CAM-17 warehouse S
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/25
 description B-030 Warehouse column phone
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
interface GigabitEthernet1/0/26
 description B-031 Shipping lead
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
interface GigabitEthernet1/0/27
 description B-032 Dispatch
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
interface GigabitEthernet1/0/28
 description B-033 LBL-03 carton labels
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
 description B-034 LBL-04 carton labels
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/30
 description B-036 TERM-12 dock
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/31
 description B-037 DC-09 west dock man door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/32
 description B-038 CAM-18 west dock inside
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/33
 description B-039 CAM-19 truck court
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/34
 description B-041 DC-10 IDF-B door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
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
 description UPS IDF-B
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
 description B-035 FRD-AP-15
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
interface GigabitEthernet1/0/45
 description B-027 FRD-AP-14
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
interface GigabitEthernet1/0/46
 description B-026 FRD-AP-13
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
 description B-021 FRD-AP-12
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
 description B-009 FRD-AP-11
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
 description UPLINK FRD-MDF-CS01 Te1/1/3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet1/1/2
 description UPLINK FRD-MDF-CS01 Te2/1/3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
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
 ip address 10.24.0.13 255.255.255.0
!
ip default-gateway 10.24.0.1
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
snmp-server location Fridley, IDF-B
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
banner login #
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
#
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
```

## FRD-MDF-AS01.txt

[Open the file](output/FRD-MDF-AS01.txt) · text, 18 KB

```
! FRD-MDF-AS01
! C9200L-48P-4X, IOS XE 17.12.4
! Bottineau Press Company, Fridley plant, MDF, room 116
! Job 26-0417. Issued 2026-12-11. Built to NS-07 Rev 4 and design basis Rev 2
! Complete configuration for a factory-reset switch. Replace the double-angle-bracket tokens at load.
! Set on the bench first: software image, license, stack numbering and priority, SSH keys, SNMPv3 user.
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname FRD-MDF-AS01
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
interface Port-channel1
 description UPLINK FRD-MDF-CS01 Po1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 description UNUSED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description M-001 Reception desk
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
 description M-002 DC-01 front entry
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/3
 description M-003 CAM-01 lobby
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/4
 description M-004 Plant manager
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
 description M-005 HR / safety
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
interface GigabitEthernet1/0/6
 description M-006 Controller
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
 description M-008 WS 1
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
 description M-009 WS 2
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
 description M-010 WS 3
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
 description M-011 WS 4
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
 description M-012 WS 5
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
 description M-013 WS 6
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
 description M-015 MFP-01 office copier
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/14
 description M-016 Conference phone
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
interface GigabitEthernet1/0/15
 description M-017 Conference room display
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/16
 description M-019 Wall phone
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
interface GigabitEthernet1/0/17
 description M-020 TERM-01 time clock
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/18
 description M-021 CAM-02 corridor
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/19
 description M-022 Prepress 1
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
 description M-023 Prepress 2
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
 description M-024 Prepress 3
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
interface GigabitEthernet1/0/22
 description M-025 Prepress 4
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
interface GigabitEthernet1/0/23
 description M-026 Prepress 5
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
interface GigabitEthernet1/0/24
 description M-027 RIP-01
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
 description M-028 RIP-02
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/26
 description M-029 PRF-01 inkjet proofer
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/27
 description M-030 PRF-02 inkjet proofer
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/28
 description M-033 CTP-01 platesetter
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/29
 description M-034 CTP-02 plate processor
 switchport access vlan 40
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
interface GigabitEthernet1/0/30
 description M-035 Wall phone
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
interface GigabitEthernet1/0/31
 description M-036 CAM-03 plate room
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/32
 description M-037 Color viewing station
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
interface GigabitEthernet1/0/33
 description M-039 BAS-01 main panel
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/34
 description M-040 BAS-02 electric meter gateway
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/35
 description M-041 DC-02 MDF door
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
!
interface GigabitEthernet1/0/36
 description M-043 DC-03 plant entry
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 storm-control broadcast level 2.00
 storm-control action trap
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 30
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
 description UPS MDF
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
 description M-042 FRD-AP-04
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
interface GigabitEthernet1/0/46
 description M-031 FRD-AP-03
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
 description M-018 FRD-AP-02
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
 description M-007 FRD-AP-01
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
 description UPLINK FRD-MDF-CS01 Te1/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
 ip dhcp snooping trust
!
interface TenGigabitEthernet1/1/2
 description UPLINK FRD-MDF-CS01 Te2/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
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
 ip address 10.24.0.11 255.255.255.0
!
ip default-gateway 10.24.0.1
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
snmp-server location Fridley, MDF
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
banner login #
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
#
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
```

## FRD-MDF-CS01.txt

[Open the file](output/FRD-MDF-CS01.txt) · text, 17 KB

```
! FRD-MDF-CS01
! 2 x C9300-24T, each with C9300-NM-8X, stacked, IOS XE 17.12.4
! Bottineau Press Company, Fridley plant, MDF, room 116
! Job 26-0417. Issued 2026-12-11. Built to NS-07 Rev 4 and design basis Rev 2
! Complete configuration for a factory-reset switch. Replace the double-angle-bracket tokens at load.
! Set on the bench first: software image, license, stack numbering and priority, SSH keys, SNMPv3 user.
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no service pad
!
hostname FRD-MDF-CS01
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
 ip address 10.24.15.1 255.255.255.255
!
interface Port-channel1
 description DOWNLINK FRD-MDF-AS01 Po1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel2
 description DOWNLINK FRD-IDFA-AS02 Po2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel3
 description DOWNLINK FRD-IDFB-AS03 Po3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel11
 description SERVER FRD-NAS01
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface Port-channel12
 description SERVER FRD-APP01
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet0/0
 description UNUSED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description SERVER FRD-NAS01 NIC1
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 channel-group 11 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description SERVER FRD-APP01 NIC1
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 channel-group 12 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description SERVER FRD-NVR01
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/5
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/6
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/9
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/10
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/11
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/12
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/13
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/14
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/24
 description WAN PRI MVF-EPL-204418 TO NEM-MDF-CS01 Gi1/0/23
 no switchport
 ip address 10.20.255.10 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf authentication key-chain OSPF-WAN
 ip ospf network point-to-point
 ip ospf bfd
 ip ospf cost 10
 bfd interval 300 min_rx 300 multiplier 3
 service-policy output WAN-SHAPE-PRI
!
interface TenGigabitEthernet1/1/1
 description DOWNLINK FRD-MDF-AS01 Te1/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/2
 description DOWNLINK FRD-IDFA-AS02 Te1/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
!
interface TenGigabitEthernet1/1/3
 description DOWNLINK FRD-IDFB-AS03 Te1/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/5
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/6
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/1
 description SERVER FRD-NAS01 NIC2
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 channel-group 11 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/2
 description SERVER FRD-APP01 NIC2
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 channel-group 12 mode active
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/5
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/6
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/9
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/10
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/11
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/12
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/13
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/14
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet2/0/24
 description WAN SEC TPT-31-EL-0772 TO NEM-MDF-CS01 Gi2/0/23
 no switchport
 ip address 10.20.255.14 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip ospf authentication key-chain OSPF-WAN
 ip ospf network point-to-point
 ip ospf bfd
 ip ospf cost 100
 bfd interval 300 min_rx 300 multiplier 3
 service-policy output WAN-SHAPE-SEC
!
interface TenGigabitEthernet2/1/1
 description DOWNLINK FRD-MDF-AS01 Te1/1/2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,40,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet2/1/2
 description DOWNLINK FRD-IDFA-AS02 Te2/1/1
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
!
interface TenGigabitEthernet2/1/3
 description DOWNLINK FRD-IDFB-AS03 Te1/1/2
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,15,20,30,50,60,65,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
!
interface TenGigabitEthernet2/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/5
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/6
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet2/1/8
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
 ip address 10.24.0.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan15
 description AP
 ip address 10.24.1.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan20
 description OFFICE
 ip address 10.24.2.1 255.255.254.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan30
 description VOICE
 ip address 10.24.4.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan40
 description PREPRESS
 ip address 10.24.5.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan50
 description PRODUCTION
 ip address 10.24.6.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan60
 description WLAN-STAFF
 ip address 10.24.10.1 255.255.254.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan65
 description HANDHELD
 ip address 10.24.12.1 255.255.255.0
 ip helper-address 10.20.14.11
 ip helper-address 10.20.14.12
 no ip redirects
 no ip proxy-arp
!
interface Vlan70
 description SECURITY
 ip address 10.24.8.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan90
 description FACILITIES
 ip address 10.24.9.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
router ospf 1
 router-id 10.24.15.1
 auto-cost reference-bandwidth 100000
 passive-interface default
 no passive-interface GigabitEthernet1/0/24
 no passive-interface GigabitEthernet2/0/24
 network 10.20.255.8 0.0.0.3 area 0
 network 10.20.255.12 0.0.0.3 area 0
 network 10.24.0.0 0.0.15.255 area 0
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
snmp-server location Fridley, MDF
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
banner login #
  Property of Bottineau Press Company. Authorized users only.
  Activity on this device is logged.
#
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
