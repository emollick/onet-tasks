# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kessler\_quote\_KD-61847.pdf

[Open the file](inputs/Kessler_quote_KD-61847.pdf) · PDF, 4 KB

```
Kessler Data Supply
Network hardware and cabling products
Indianapolis, IN
QUOTE KD-61847
Date: December 9, 2026
Good through: January 8, 2027
Terms: Net 30, FOB destination
Prepared for
Betty Roberts, Purchasing
Maumee Magnet Wire Company
Fort Wayne, IN
Prepared by
Jessica Gibson, Account Manager
j.gibson@kesslerdatasupply.com
Ref
Plant 2 uplinks
Unit pricing only, quantities to
follow
#
Part number
Description
Unit price
Lead time*
1
C9300-NM-8X=
Catalyst 9300 8 x 10GE network module, spare
$1,585.00
5 days
2
C9300-NM-4G=
Catalyst 9300 4 x 1GE network module, spare
$612.00
5 days
3
PWR-C4-950WAC-R=
950W AC power supply for Catalyst 9500, front to back, incl.
NEMA 5-15 cord
$1,120.00
4 days
4
SFP-10G-SR=
10GBASE-SR SFP+, multimode, LC
$412.00
2 days
5
SFP-10G-LR=
10GBASE-LR SFP+, single-mode, LC
$1,240.00
2 days
6
GLC-SX-MMD=
1000BASE-SX SFP, multimode, LC, DOM
$168.00
2 days
7
GLC-LH-SMD=
1000BASE-LX/LH SFP, MM/SM, LC, DOM
$242.00
2 days
8
GLC-BX-D=
1000BASE-BX10-D SFP, single strand SM, Tx 1490 / Rx 1310
nm, LC
$318.00
6 days
9
GLC-BX-U=
1000BASE-BX10-U SFP, single strand SM, Tx 1310 / Rx 1490
nm, LC
$318.00
6 days
10
GLC-TE=
1000BASE-T SFP, RJ45
$146.00
2 days
11
SFP-H10GB-CU3M=
10GBASE-CU SFP+ cable, 3 m
$74.00
2 days
12
KD-LCLC-OM3-D3
Fiber jumper OM3 50/125 duplex LC-LC, 3 m, aqua
$14.50
2 days
13
KD-LCST-OM1-D3
Fiber jumper OM1 62.5/125 duplex LC-ST, 3 m, orange
$19.75
2 days
14
KD-LCSC-OS2-D3
Fiber jumper OS2 9/125 duplex LC-SC, 3 m, yellow
$17.50
2 days
15
KD-LCSC-OS2-S3
Fiber jumper OS2 9/125 simplex LC-SC, 3 m, yellow
$11.25
2 days
* Business days after receipt of order. We are closed December 25 and January 1.
Notes
Standard ground freight is included. Sales tax is not included.
All Cisco items are new, Cisco-branded, with standard limited warranty.
Compatibility: the SFP and SFP+ parts above were checked against the Cisco optics matrix for C9500-16X,
C9300-NM-8X, C9300-NM-4G, C9200L-48P-4X and C9200L-24P-4G on IOS XE 17.9. The SFP+ ports on the 9500,
9300 and 9200L-4X also take the 1G parts listed. The 9200L-4G and NM-4G ports are 1G only.
Single-strand BX parts are used in pairs, one D and one U per link.
```

## NET-P2-01\_one-line\_revF.pdf

[Open the file](inputs/NET-P2-01_one-line_revF.pdf) · PDF, 37 KB

```
MDF Rm 104
Te1/1/1
Te1/1/1
Te1/1/1
Te1/1/1
Gi1/1/1
Te1/1/4
Gi1/1/1
VLANs
10
MGMT
10.42.10.0/24
all
20
OFFICE
10.42.20.0/23
all
30
VOICE
10.42.30.0/23
all
40
CONTROLS
10.42.40.0/24
B, C, E
50
CAMERAS
10.42.50.0/24
D, F
60
WIFI
10.42.60.0/24
all but E
80
SCANNERS
10.42.80.0/24
D, F
999
NATIVE-PARK
none
Closets
Maumee Magnet Wire Company, Plant 2, Fort Wayne, IN
Network one-line, as built    Dwg NET-P2-01    Rev F
S. Harris    11/24/2026    Not to scale
P2-RTR-01  (C8200)
WAN to HQ, OSPF area 0
P2-DS-01
C9500-16X   Rack 1
10.42.10.2
P2-DS-02
C9500-16X   Rack 2
10.42.10.3
P2-ESX-01
vmnic2, vmnic3
P2-AS-A1
2 x C9300-48P stack
IDF-A Front office
10.42.10.11
P2-AS-B1
C9300-48P
IDF-B Wire drawing
10.42.10.12
P2-AS-C1
C9300-48P
IDF-C Enameling
10.42.10.13
P2-AS-D1
C9200L-48P-4X
IDF-D Packing/shipping
10.42.10.14
P2-AS-F1
C9300-24P
IDF-F Fin. goods whse
10.42.10.16
P2-AS-E1
C9200L-24P-4G
IDF-E Maintenance
10.42.10.15
Te1/0/16
Te1/0/16
Po1  Te1/0/1-2
Te1/0/9, 10
Te1/0/3
10G  FC-P2-01
Te1/0/4
10G  FC-P2-02
Te1/0/5
1G  FC-P2-03
Te1/0/6
10G  FC-P2-04
Te1/0/7
1G  FC-P2-06
1G  FC-P2-05
```

## NET-STD-04\_Plant\_Switching\_Standard\_r3.docx

[Open the file](inputs/NET-STD-04_Plant_Switching_Standard_r3.docx) · Word document, 39 KB

Applies to the distribution pair and access switches at Plants 1, 2 and 3 and the Coliseum Blvd warehouse. Approved exceptions are listed in section 8. Anything else that does not match gets fixed the next time we have a change window on that switch.

#### 1. Distribution pair

- Each plant has two distribution switches, DS-01 and DS-02, running as separate switches (no StackWise Virtual) joined by port-channel 1.

- Every VLAN in use at the plant exists on both switches, is carried on port-channel 1, and has an SVI on both.

- Both switches have two power supplies, A on UPS-1 and B on UPS-2.

- Hosts in the MDF with two network cards have one on each distribution switch, as ordinary trunk ports with no channel group.

#### 2. Gateways (HSRP)

- Addresses .1 to .9 in every VLAN are held for network gear. The HSRP address is .1, DS-01 is .2, DS-02 is .3.

- HSRP version 2, group number = VLAN number. DS-01 is active for every VLAN: priority 110, preempt delay minimum 180. DS-02 stays at the default priority of 100, with preempt.

- DHCP relay to 10.10.5.21 and 10.10.5.22 on both SVIs for OFFICE, VOICE, WIFI and SCANNERS. CONTROLS, CAMERAS and MGMT are static.

#### 3. Spanning tree

- Rapid PVST+ everywhere.

- DS-01 is root for all VLANs and DS-02 is the backup root. Access switches keep the default priority.

> DS-01: spanning-tree vlan 1-4094 priority 4096
>
> DS-02: spanning-tree vlan 1-4094 priority 8192

#### 4. Access switch uplinks

- Every access switch or stack has two uplinks, one to DS-01 and one to DS-02. Switches are not daisy-chained.

- Both uplinks from a closet run at the same speed.

- In a stack, the two uplinks land on different members.

- The downlink port number is the same on DS-01 and DS-02.

- Trunks: native VLAN 999 at both ends, allowed list limited to the VLANs used in that closet, nonegotiate.

#### 5. Access ports

- On every access switch:

> spanning-tree portfast default
>
> spanning-tree portfast bpduguard default
>
> errdisable recovery cause bpduguard
>
> errdisable recovery cause storm-control
>
> errdisable recovery interval 600

- On every live access port:

> storm-control broadcast level 1.00
>
> storm-control action shutdown
>
> spanning-tree portfast

- BPDU filter is not used on any port. Unused ports are shut down in VLAN 999.

#### 6. Management

- Management address in VLAN 10. Default gateway is the HSRP address, 10.x.10.1.

- SSH only on the VTY lines. HTTP and HTTPS servers off.

- Syslog to 10.10.5.40 from Vlan10, buffer 65536. NTP from 10.10.5.11 and 10.10.5.12.

#### 7. Optics and spares

- Cisco-coded optics only. Pick the optic from the fiber type, length and last test in the plant fiber schedule.

- Each plant keeps two spares of every optic type in service there. For BiDi pairs that means one of each end. DAC cables and jumpers do not count.

#### 8. Approved exceptions

| No.   | Where             | Exception                                                   | Expires    |
|-------|-------------------|-------------------------------------------------------------|------------|
| EX-11 | Plant 1, P1-AS-G1 | One uplink only, rented modular office                      | 6/30/2027  |
| EX-14 | Plant 3, P3-AS-B1 | Telnet allowed from 10.43.40.15 for the old spooler gateway | 12/31/2026 |

#### 9. Writing up a change

- For each change: what is there now and why it is changing, the lines going in, what people will notice while it happens, how we check it worked, and how to back it out.

- Save the running config off the switch before starting. Do not write memory until the check passes.

## P2\_fiber\_schedule.xlsx

[Open the file](inputs/P2_fiber_schedule.xlsx) · Excel workbook, 12 KB

**Sheet: Cables**

| Plant 2 fiber schedule - cables |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maumee Magnet Wire - Plant 2    Kept by: S. Harris    Last updated 12/4/2026 |   |   |   |   |   |   |   |   |   |
| Cable | From | To | Strands | Fiber | Length (m) | Year | Connector @ From | Connector @ To | Remarks |
| FC-P2-01 | MDF Rm 104 | IDF-A Front office | 12 | OM3 50/125 | 85 | 2014 | LC | LC | Office remodel |
| FC-P2-02 | MDF Rm 104 | IDF-B Wire drawing | 12 | OM3 50/125 | 210 | 2014 | LC | LC | Shares tray with fire alarm pull |
| FC-P2-03 | MDF Rm 104 | IDF-C Enameling mezz | 6 | OM1 62.5/125 | 190 | 1998 | ST | ST | Original plant fiber |
| FC-P2-04 | MDF Rm 104 | IDF-D Packing &amp; shipping | 12 | OM3 50/125 | 140 | 2014 | LC | LC |   |
| FC-P2-05 | IDF-D Packing &amp; shipping | IDF-E Maintenance | 6 | OM3 50/125 | 75 | 2014 | LC | LC |   |
| FC-P2-06 | MDF Rm 104 | IDF-F Fin. goods whse | 2 | OS2 9/125 | 640 | 2009 | SC | SC | Across yard in old phone conduit. 2 strands is all there is |
| FC-P2-07 | MDF Rm 104 | IDF-E Maintenance | 12 | OM3 50/125 | 265 | 2022 | LC | LC | Pulled w/ compressor room job, terminated + tested, never lit |

**Sheet: Strands**

| Plant 2 fiber schedule - strands |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Maumee Magnet Wire - Plant 2    Kept by: S. Harris    Last updated 12/4/2026 |   |   |   |   |   |   |   |   |   |   |
| Cable | Strand | Color | From-side panel port | Status | Use | Test nm | Loss dB (short wl) | Loss dB (long wl) | Tested | Remarks |
| FC-P2-01 | 1 | Blue | P1-01 | In use | P2-DS-01 Te1/0/3 - P2-AS-A1 Te1/1/1 | 850/1300 | 0.93 | 0.54 | 9/22/2026 |   |
| FC-P2-01 | 2 | Orange | P1-02 | In use | P2-DS-01 Te1/0/3 - P2-AS-A1 Te1/1/1 | 850/1300 | 0.79 | 0.66 | 9/22/2026 |   |
| FC-P2-01 | 3 | Green | P1-03 | Dark |   | 850/1300 | 0.75 | 0.58 | 9/22/2026 |   |
| FC-P2-01 | 4 | Brown | P1-04 | Dark |   | 850/1300 | 0.87 | 0.61 | 9/22/2026 |   |
| FC-P2-01 | 5 | Slate | P1-05 | Dark |   | 850/1300 | 0.76 | 0.61 | 9/22/2026 |   |
| FC-P2-01 | 6 | White | P1-06 | Dark |   | 850/1300 | 0.86 | 0.66 | 9/22/2026 |   |
| FC-P2-01 | 7 | Red | P1-07 | Dark |   | 850/1300 | 0.73 | 0.69 | 9/22/2026 |   |
| FC-P2-01 | 8 | Black | P1-08 | Dark |   | 850/1300 | 0.77 | 0.65 | 9/22/2026 |   |
| FC-P2-01 | 9 | Yellow | P1-09 | Dark |   | 850/1300 | 0.86 | 0.66 | 9/22/2026 |   |
| FC-P2-01 | 10 | Violet | P1-10 | Dark |   | 850/1300 | 0.77 | 0.54 | 9/22/2026 |   |
| FC-P2-01 | 11 | Rose | P1-11 | Dark |   | 850/1300 | 0.75 | 0.65 | 9/22/2026 |   |
| FC-P2-01 | 12 | Aqua | P1-12 | Dark |   | 850/1300 | 0.86 | 0.51 | 9/22/2026 |   |
| FC-P2-02 | 1 | Blue | P1-13 | In use | P2-DS-01 Te1/0/4 - P2-AS-B1 Te1/1/1 | 850/1300 | 1.15 | 0.6 | 9/22/2026 |   |
| FC-P2-02 | 2 | Orange | P1-14 | In use | P2-DS-01 Te1/0/4 - P2-AS-B1 Te1/1/1 | 850/1300 | 1.15 | 0.71 | 9/22/2026 |   |
| FC-P2-02 | 3 | Green | P1-15 | In use | FIRE ALARM node loop - do not touch | 850/1300 |   |   |   | Siemens contractor owns the test on these |
| FC-P2-02 | 4 | Brown | P1-16 | In use | FIRE ALARM node loop - do not touch | 850/1300 |   |   |   | Siemens contractor owns the test on these |
| FC-P2-02 | 5 | Slate | P1-17 | Dark |   | 850/1300 | 1.36 | 0.75 | 9/22/2026 |   |
| FC-P2-02 | 6 | White | P1-18 | Dark |   | 850/1300 | 1.29 | 0.77 | 9/22/2026 |   |
| FC-P2-02 | 7 | Red | P1-19 | Dark |   | 850/1300 | 1.12 | 0.69 | 9/22/2026 |   |
| FC-P2-02 | 8 | Black | P1-20 | Dark |   | 850/1300 | 1.12 | 0.76 | 9/22/2026 |   |
| FC-P2-02 | 9 | Yellow | P1-21 | Dark |   | 850/1300 | 1.24 | 0.6 | 9/22/2026 |   |
| FC-P2-02 | 10 | Violet | P1-22 | Dark |   | 850/1300 | 1.22 | 0.76 | 9/22/2026 |   |
| FC-P2-02 | 11 | Rose | P1-23 | Dark |   | 850/1300 | 1.24 | 0.61 | 9/22/2026 |   |
| FC-P2-02 | 12 | Aqua | P1-24 | Dark |   | 850/1300 | 1.34 | 0.59 | 9/22/2026 |   |
| FC-P2-03 | 1 | Blue | P3-01 | In use | P2-DS-01 Te1/0/5 - P2-AS-C1 Te1/1/1 | 850/1300 | 1.61 | 1.14 | 9/22/2026 |   |
| FC-P2-03 | 2 | Orange | P3-02 | In use | P2-DS-01 Te1/0/5 - P2-AS-C1 Te1/1/1 | 850/1300 | 1.59 | 1.13 | 9/22/2026 |   |
| FC-P2-03 | 3 | Green | P3-03 | Dark |   | 850/1300 | 1.53 | 0.96 | 9/22/2026 | Good, but partner strand 4 is bad |
| FC-P2-03 | 4 | Brown | P3-04 | BAD |   | 850/1300 | 9.84 | 9.31 | 9/22/2026 | Fails. Break about 60 m out, inside conduit |
| FC-P2-03 | 5 | Slate | P3-05 | Dark |   | 850/1300 | 1.59 | 1 | 9/22/2026 |   |
| FC-P2-03 | 6 | White | P3-06 | Dark |   | 850/1300 | 1.64 | 0.92 | 9/22/2026 |   |
| FC-P2-04 | 1 | Blue | P2-01 | In use | P2-DS-01 Te1/0/6 - P2-AS-D1 Te1/1/1 | 850/1300 | 1.02 | 0.53 | 9/22/2026 |   |
| FC-P2-04 | 2 | Orange | P2-02 | In use | P2-DS-01 Te1/0/6 - P2-AS-D1 Te1/1/1 | 850/1300 | 0.98 | 0.74 | 9/22/2026 |   |
| FC-P2-04 | 3 | Green | P2-03 | Dark |   | 850/1300 | 0.92 | 0.74 | 9/22/2026 |   |
| FC-P2-04 | 4 | Brown | P2-04 | Dark |   | 850/1300 | 1.13 | 0.67 | 9/22/2026 |   |
| FC-P2-04 | 5 | Slate | P2-05 | Dark |   | 850/1300 | 0.9 | 0.62 | 9/22/2026 |   |
| FC-P2-04 | 6 | White | P2-06 | Dark |   | 850/1300 | 1.07 | 0.54 | 9/22/2026 |   |
| FC-P2-04 | 7 | Red | P2-07 | Dark |   | 850/1300 | 0.97 | 0.54 | 9/22/2026 |   |
| FC-P2-04 | 8 | Black | P2-08 | Dark |   | 850/1300 | 1.11 | 0.73 | 9/22/2026 |   |
| FC-P2-04 | 9 | Yellow | P2-09 | Dark |   | 850/1300 | 1.13 | 0.69 | 9/22/2026 |   |
| FC-P2-04 | 10 | Violet | P2-10 | Dark |   | 850/1300 | 1.04 | 0.53 | 9/22/2026 |   |
| FC-P2-04 | 11 | Rose | P2-11 | Dark |   | 850/1300 | 1.02 | 0.69 | 9/22/2026 |   |
| FC-P2-04 | 12 | Aqua | P2-12 | Dark |   | 850/1300 | 1.09 | 0.52 | 9/22/2026 |   |
| FC-P2-05 | 1 | Blue | D-P1-01 | In use | P2-AS-D1 Te1/1/4 - P2-AS-E1 Gi1/1/1 | 850/1300 | 0.7 | 0.48 | 9/22/2026 |   |
| FC-P2-05 | 2 | Orange | D-P1-02 | In use | P2-AS-D1 Te1/1/4 - P2-AS-E1 Gi1/1/1 | 850/1300 | 0.94 | 0.48 | 9/22/2026 |   |
| FC-P2-05 | 3 | Green | D-P1-03 | Dark |   | 850/1300 | 0.8 | 0.57 | 9/22/2026 |   |
| FC-P2-05 | 4 | Brown | D-P1-04 | Dark |   | 850/1300 | 0.92 | 0.49 | 9/22/2026 |   |
| FC-P2-05 | 5 | Slate | D-P1-05 | Dark |   | 850/1300 | 0.76 | 0.64 | 9/22/2026 |   |
| FC-P2-05 | 6 | White | D-P1-06 | Dark |   | 850/1300 | 0.72 | 0.5 | 9/22/2026 |   |
| FC-P2-06 | 1 | Blue | P4-01 | In use | P2-DS-01 Te1/0/7 - P2-AS-F1 Gi1/1/1 | 1310/1550 | 0.73 | 0.79 | 9/22/2026 |   |
| FC-P2-06 | 2 | Orange | P4-02 | In use | P2-DS-01 Te1/0/7 - P2-AS-F1 Gi1/1/1 | 1310/1550 | 0.79 | 0.68 | 9/22/2026 |   |
| FC-P2-07 | 1 | Blue | P2-13 | Dark |   | 850/1300 | 1.36 | 0.85 | 9/22/2026 |   |
| FC-P2-07 | 2 | Orange | P2-14 | Dark |   | 850/1300 | 1.45 | 0.77 | 9/22/2026 |   |
| FC-P2-07 | 3 | Green | P2-15 | Dark |   | 850/1300 | 1.39 | 0.69 | 9/22/2026 |   |
| FC-P2-07 | 4 | Brown | P2-16 | Dark |   | 850/1300 | 1.48 | 0.65 | 9/22/2026 |   |
| FC-P2-07 | 5 | Slate | P2-17 | Dark |   | 850/1300 | 1.43 | 0.7 | 9/22/2026 |   |
| FC-P2-07 | 6 | White | P2-18 | Dark |   | 850/1300 | 1.34 | 0.73 | 9/22/2026 |   |
| FC-P2-07 | 7 | Red | P2-19 | Dark |   | 850/1300 | 1.31 | 0.76 | 9/22/2026 |   |

… (5 more rows in the original file)

**Sheet: Open items**

| Plant 2 fiber - open items |   |   |
|---|---|---|
| Maumee Magnet Wire - Plant 2    Kept by: S. Harris    Last updated 12/4/2026 |   |   |
| Date | Item | Status |
| 10/14/2026 | New 12-strand OS2, MDF to IDF-F across yard. Budget number from Hoagland Low Voltage: \$14,650 incl. new conduit, termination and test. Old phone conduit is full and crushed at one end. | Not approved. They will not trench until the ground thaws, April at the earliest |
| 10/14/2026 | Replace FC-P2-03 (1998 OM1) to IDF-C. Asked Hoagland for a number, needs lift rental over ovens 5-9. | Waiting on quote |
| 9/22/2026 | Retest all strands after summer tray work. | Done, results on Strands tab |
| 12/4/2026 | MDF panels are in Rack 1. DS-02 is in Rack 2 right beside it, 3 m jumpers reach either switch. 3 m is fine in the closets too. | FYI |

## P2\_incident\_tickets\_Nov2026.pdf

[Open the file](inputs/P2_incident_tickets_Nov2026.pdf) · PDF, 4 KB

```
Maumee Magnet Wire Company - Service Desk | Ticket export | Site = Plant 2, Category = Network, Priority = 1 | Run 12/9/2026
INC-20418 Plant 2 network down
Opened
Thu 11/19/2026 05:52 by Clyde Gonzales
Resolved
Thu 11/19/2026 09:31 (3 h 39 min)
Assigned
Sean Harris
Impact
Whole plant. No phones, scanners, label printing, traveler terminals or historian. Ovens kept running on local
control. First shift shipping started four hours late.
Cause
Power supply failure, P2-DS-01
Work notes
11/19 05:58
Service desk
Every Plant 2 switch red in monitoring except P2-DS-02.
11/19 06:40
Sean Harris
On site. DS-01 is dark. It only ever had the one power supply, slot B has a blank in it. DS-02 is
up and has been the whole time but nothing is plugged into it other than DS-01 and the router.
11/19 07:05
Deborah
Sanchez
No 9500 supply on the Plant 2 shelf. Plant 1 has one. Sean driving over.
11/19 09:31
Sean Harris
Plant 1 supply in, DS-01 booted, closets came back on their own.
11/19 11:15
Diane Reid
P2-ESX-01 lost both network cards because both go to DS-01. VMs (historian, label server,
badge controller) stayed up but nobody could reach them. vSwitch0 is on plain originating-port
teaming so I do not need anything special from the switch side, the two cards can go to
different switches whenever you like.
12/02 14:20
Sean Harris
Warranty replacement arrived and is now in DS-01 slot A. Plant 1 supply back on their shelf.
Slot B still blank.
INC-20467 Plant 2 network very slow / phones dropping
Opened
Mon 11/30/2026 13:17 by Kwame Lucas
Resolved
Mon 11/30/2026 13:40 (26 min from first log entry)
Assigned
Sean Harris
Impact
Whole plant. Calls dropped, scanners disconnecting, operator terminals freezing.
Cause
Loop at packing bench 5
Work notes
11/30 13:22
Service desk
CPU high on every Plant 2 switch. MAC flapping messages pointing at IDF-D.
11/30 13:40
Sean Harris
Found a little 5-port desktop switch on packing bench 5 plugged into both wall jacks (Gi1/0/29
and Gi1/0/30). Somebody tidying cables. Pulled one, everything settled right away.
11/30 15:05
Kwame Lucas
Why does one bench take out the ovens terminals? The little switch is gone now, benches
have enough jacks without it.
12/01 08:30
Sean Harris
Switch should have shut those ports by itself and did not. Leaving this note for whoever looks
at the config.
```

## P2\_running-configs\_2026-12-08.txt

[Open the file](inputs/P2_running-configs_2026-12-08.txt) · text, 78 KB

```
! ---------------------------------------------------------------
! device: P2-DS-01   model: C9500-16X   location: MDF Rm 104 Rack 1
! pulled: 2026-12-08 06:15 EST   credentials stripped
! ---------------------------------------------------------------
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname P2-DS-01
!
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ MMW-TAC
 server name HQ-ISE1
 server name HQ-ISE2
aaa authentication login default group MMW-TAC local
aaa authorization exec default group MMW-TAC local if-authenticated
!
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9500-16x
!
ip routing
no ip domain lookup
ip domain name maumeemagnetwire.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username mmwlocal privilege 15 secret 9 <removed>
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name CONTROLS
!
vlan 50
 name CAMERAS
!
vlan 60
 name WIFI
!
vlan 80
 name SCANNERS
!
vlan 999
 name NATIVE-PARK
!
interface Port-channel1
 description P2-DS-02 Po1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TenGigabitEthernet1/0/1
 description P2-DS-02 Te1/0/1 (Po1)
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet1/0/2
 description P2-DS-02 Te1/0/2 (Po1)
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet1/0/3
 description P2-AS-A1 Te1/1/1
 switchport trunk native vlan 999
 switchport mode trunk
 switchport nonegotiate
!
interface TenGigabitEthernet1/0/4
 description P2-AS-B1 Te1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
!
interface TenGigabitEthernet1/0/5
 description P2-AS-C1 Te1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
!
interface TenGigabitEthernet1/0/6
 description P2-AS-D1 Te1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,80
 switchport mode trunk
 switchport nonegotiate
!
interface TenGigabitEthernet1/0/7
 description P2-AS-F1 Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,50,60,80
 switchport mode trunk
 switchport nonegotiate
!
interface TenGigabitEthernet1/0/8
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/9
 description P2-ESX-01 vmnic2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,40,80
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
!
interface TenGigabitEthernet1/0/10
 description P2-ESX-01 vmnic3
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,40,80
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
!
interface TenGigabitEthernet1/0/11
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/12
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/13
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/14
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/15
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/16
 description P2-RTR-01 Gi0/0/1
 no switchport
 ip address 10.42.255.2 255.255.255.252
 ip ospf network point-to-point
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.42.10.2 255.255.255.0
 standby version 2
 standby 10 ip 10.42.10.1
 standby 10 priority 110
 standby 10 preempt delay minimum 180
!
interface Vlan20
 description OFFICE
 ip address 10.42.20.2 255.255.254.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
 standby version 2
 standby 20 ip 10.42.20.1
 standby 20 priority 110
 standby 20 preempt delay minimum 180
!
interface Vlan30
 description VOICE
 ip address 10.42.30.2 255.255.254.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
 standby version 2
 standby 30 ip 10.42.30.1
 standby 30 priority 110
 standby 30 preempt delay minimum 180
!
interface Vlan40
 description CONTROLS
 ip address 10.42.40.2 255.255.255.0
 standby version 2
 standby 40 ip 10.42.40.1
 standby 40 priority 110
 standby 40 preempt delay minimum 180
!
interface Vlan50
 description CAMERAS
 ip address 10.42.50.2 255.255.255.0
 standby version 2
 standby 50 ip 10.42.50.1
 standby 50 priority 110
 standby 50 preempt delay minimum 180
!
interface Vlan60
 description WIFI
 ip address 10.42.60.2 255.255.255.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
 standby version 2
 standby 60 ip 10.42.60.1
 standby 60 priority 110
 standby 60 preempt delay minimum 180
!
interface Vlan80
 description SCANNERS
 ip address 10.42.80.1 255.255.255.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
!
router ospf 42
 router-id 10.42.10.2
 passive-interface default
 no passive-interface TenGigabitEthernet1/0/16
 no passive-interface Vlan10
 network 10.42.0.0 0.0.255.255 area 0
!
no ip http server
no ip http secure-server
ip ssh version 2
ip tacacs source-interface Vlan10
!
logging buffered 65536 informational
logging source-interface Vlan10
logging host 10.10.5.40
ip access-list standard VTY-MGMT
 10 permit 10.10.5.0 0.0.0.255
 20 permit 10.42.10.0 0.0.0.255
!
snmp-server group MMW-RO v3 priv access VTY-MGMT
snmp-server location MDF Rm 104 Rack 1
snmp-server contact netops@maumeemagnetwire.com
!
tacacs server HQ-ISE1
 address ipv4 10.10.5.31
 key 7 <removed>
tacacs server HQ-ISE2
 address ipv4 10.10.5.32
 key 7 <removed>
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class VTY-MGMT in
 exec-timeout 15 0
 logging synchronous
 transport input ssh
!
ntp source Vlan10
ntp server 10.10.5.11 prefer
ntp server 10.10.5.12
!
end


! ---------------------------------------------------------------
! device: P2-DS-02   model: C9500-16X   location: MDF Rm 104 Rack 2
! pulled: 2026-12-08 06:15 EST   credentials stripped
! ---------------------------------------------------------------
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname P2-DS-02
!
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ MMW-TAC
 server name HQ-ISE1
 server name HQ-ISE2
aaa authentication login default group MMW-TAC local
aaa authorization exec default group MMW-TAC local if-authenticated
!
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9500-16x
!
ip routing
no ip domain lookup
ip domain name maumeemagnetwire.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username mmwlocal privilege 15 secret 9 <removed>
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name CONTROLS
!
vlan 60
 name WIFI
!
vlan 999
 name NATIVE-PARK
!
interface Port-channel1
 description P2-DS-01 Po1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TenGigabitEthernet1/0/1
 description P2-DS-01 Te1/0/1 (Po1)
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet1/0/2
 description P2-DS-01 Te1/0/2 (Po1)
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,60
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface TenGigabitEthernet1/0/3
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/4
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/5
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/6
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/7
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/8
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/9
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/10
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/11
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/12
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/13
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/14
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/15
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/0/16
 description P2-RTR-01 Gi0/0/2
 no switchport
 ip address 10.42.255.6 255.255.255.252
 ip ospf network point-to-point
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.42.10.3 255.255.255.0
 standby version 2
 standby 10 ip 10.42.10.1
 standby 10 preempt
!
interface Vlan20
 description OFFICE
 ip address 10.42.20.3 255.255.254.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
 standby version 2
 standby 20 ip 10.42.20.1
 standby 20 preempt
!
interface Vlan30
 description VOICE
 ip address 10.42.30.3 255.255.254.0
 standby version 2
 standby 30 ip 10.42.30.1
 standby 30 preempt
!
interface Vlan40
 description CONTROLS
 ip address 10.42.40.3 255.255.255.0
 standby version 2
 standby 40 ip 10.42.40.1
 standby 40 priority 120
 standby 40 preempt
!
interface Vlan60
 description WIFI
 ip address 10.42.60.3 255.255.255.0
 ip helper-address 10.10.5.21
 ip helper-address 10.10.5.22
 standby version 2
 standby 60 ip 10.42.60.1
 standby 60 preempt
!
router ospf 42
 router-id 10.42.10.3
 passive-interface default
 no passive-interface TenGigabitEthernet1/0/16
 no passive-interface Vlan10
 network 10.42.0.0 0.0.255.255 area 0
!
no ip http server
no ip http secure-server
ip ssh version 2
ip tacacs source-interface Vlan10
!
logging buffered 65536 informational
logging source-interface Vlan10
logging host 10.10.5.40
ip access-list standard VTY-MGMT
 10 permit 10.10.5.0 0.0.0.255
 20 permit 10.42.10.0 0.0.0.255
!
snmp-server group MMW-RO v3 priv access VTY-MGMT
snmp-server location MDF Rm 104 Rack 2
snmp-server contact netops@maumeemagnetwire.com
!
tacacs server HQ-ISE1
 address ipv4 10.10.5.31
 key 7 <removed>
tacacs server HQ-ISE2
 address ipv4 10.10.5.32
 key 7 <removed>
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class VTY-MGMT in
 exec-timeout 15 0
 logging synchronous
 transport input ssh
!
ntp source Vlan10
ntp server 10.10.5.11 prefer
ntp server 10.10.5.12
!
end


! ---------------------------------------------------------------
! device: P2-AS-A1   model: C9300-48P   location: IDF-A Front office Rm 121
! pulled: 2026-12-08 06:15 EST   credentials stripped
! ---------------------------------------------------------------
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname P2-AS-A1
!
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ MMW-TAC
 server name HQ-ISE1
 server name HQ-ISE2
aaa authentication login default group MMW-TAC local
aaa authorization exec default group MMW-TAC local if-authenticated
!
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-48p
switch 2 provision c9300-48p
!
no ip domain lookup
ip domain name maumeemagnetwire.com
!
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree portfast default
spanning-tree portfast bpduguard default
spanning-tree extend system-id
errdisable recovery cause bpduguard
errdisable recovery cause storm-control
errdisable recovery interval 600
!
username mmwlocal privilege 15 secret 9 <removed>
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 60
 name WIFI
!
vlan 999
 name NATIVE-PARK
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description OFFICE RM 101
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description OFFICE RM 102
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description OFFICE RM 103
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description OFFICE RM 104
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description OFFICE RM 105
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description OFFICE RM 106
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description OFFICE RM 107
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description OFFICE RM 108
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description OFFICE RM 109
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description OFFICE RM 110
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description OFFICE RM 111
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description OFFICE RM 112
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description OFFICE RM 113
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description OFFICE RM 114
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description OFFICE RM 115
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description OFFICE RM 116
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description OFFICE RM 117
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description OFFICE RM 118
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description OFFICE RM 119
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description OFFICE RM 120
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description OFFICE RM 121
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description OFFICE RM 122
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description OFFICE RM 123
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description OFFICE RM 124
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description OFFICE RM 125
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description OFFICE RM 126
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description OFFICE RM 127
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description OFFICE RM 128
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description OFFICE RM 129
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description OFFICE RM 130
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description CONF RM 110 TABLE
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 storm-control broadcast level 1.00
 storm-control action shutdown

… (the rest is in the original file)
```

## P2\_shelf\_count.csv

[Open the file](inputs/P2_shelf_count.csv) · CSV table, 1 KB

| Item | Part no | Qty good | Bin | Counted | Note |
|---|---|---|---|---|---|
| 10G SR optic | SFP-10G-SR | 3 | B-1 | 12/9/2026 | one still in bag |
| 1G SX optic | GLC-SX-MMD | 1 | B-1 | 12/9/2026 |   |
| 1G LX/LH optic | GLC-LH-SMD | 2 | B-1 | 12/9/2026 |   |
| 1G copper SFP | GLC-TE | 2 | B-1 | 12/9/2026 |   |
| 10G DAC 3m | SFP-H10GB-CU3M | 2 | B-2 | 12/9/2026 |   |
| 9500 power supply | PWR-C4-950WAC-R | 0 | B-4 | 12/9/2026 | borrowed Plt 1s in Nov, theirs went back 12/2 |
| 9300 uplink module |   | 0 | B-4 | 12/9/2026 | none |
| Fiber jumper OM3 LC-LC dup 3m |   | 4 | C-1 | 12/9/2026 | aqua |
| Fiber jumper OM1 LC-ST dup |   | 0 | C-1 | 12/9/2026 | threw out the last one, broken ferrule |
| Fiber jumper SM LC-SC dup 3m |   | 1 | C-1 | 12/9/2026 | yellow |
| Fiber jumper SM LC-SC simplex |   | 0 | C-1 | 12/9/2026 |   |
| Cat6 patch 7ft blue |   | 31 | C-3 | 12/9/2026 |   |
| Cat6 patch 14ft blue |   | 12 | C-3 | 12/9/2026 |   |
| 9120 AP | C9120AXI-B | 2 | D-1 | 12/9/2026 | + brackets |
| Console cable USB-C |   | 2 | C-3 | 12/9/2026 |   |

## P2\_show-output\_2026-12-08.txt

[Open the file](inputs/P2_show-output_2026-12-08.txt) · text, 54 KB

```
==============================================================================
=== P2-DS-01   C9500-16X   MDF Rm 104 Rack 1
=== session log 2026-12-08, 10:12-10:58 EST  (sharris)
==============================================================================

P2-DS-01#show version | include uptime|Software, Version|bytes of memory
Cisco IOS XE Software, Version 17.09.05
P2-DS-01 uptime is 2 weeks, 5 days, 0 hours, 41 minutes

P2-DS-01#show inventory

NAME: "Chassis", DESCR: "Cisco Catalyst C9500-16X Switch"
PID: C9500-16X         , VID: V02  , SN: FCW2441L0QF

NAME: "Power Supply Module A", DESCR: "950W AC Power Supply"
PID: PWR-C4-950WAC-R   , VID: V01  , SN: APS2640K5V63

NAME: "TenGigabitEthernet1/0/1", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V02  , SN: LCC2433TTRG

NAME: "TenGigabitEthernet1/0/2", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V03  , SN: LCC2433A4S2

NAME: "TenGigabitEthernet1/0/3", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V01  , SN: AVD2431P3X7

NAME: "TenGigabitEthernet1/0/4", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V03  , SN: AVD2431H0EX

NAME: "TenGigabitEthernet1/0/5", DESCR: "1000BaseSX SFP"
PID: GLC-SX-MMD        , VID: V02  , SN: FNS2420K02W

NAME: "TenGigabitEthernet1/0/6", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V01  , SN: AVD2431S6J5

NAME: "TenGigabitEthernet1/0/7", DESCR: "1000BaseLX/LH SFP"
PID: GLC-LH-SMD        , VID: V01  , SN: FNS2425879G

NAME: "TenGigabitEthernet1/0/9", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V03  , SN: LCC2433P0E8

NAME: "TenGigabitEthernet1/0/10", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V02  , SN: LCC2433SKNF

NAME: "TenGigabitEthernet1/0/16", DESCR: "1000BaseT SFP"
PID: GLC-TE            , VID: V02  , SN: MTC2410E2WA

P2-DS-01#show environment power
Switch  Slot  PID                 Serial#      Status     Sys Pwr  PoE Pwr  Watts
------  ----  ------------------  -----------  ---------  -------  -------  -----
1       A     PWR-C4-950WAC-R     APS2640K5V63 OK         Good     n/a      950
1       B     Not Present

P2-DS-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Te1/0/1      P2-DS-02 Te1/0/1 ( connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/2      P2-DS-02 Te1/0/2 ( connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/3      P2-AS-A1 Te1/1/1   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/4      P2-AS-B1 Te1/1/1   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/5      P2-AS-C1 Te1/1/1   connected    trunk      a-full a-1000 1000BaseSX SFP
Te1/0/6      P2-AS-D1 Te1/1/1   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/7      P2-AS-F1 Gi1/1/1   connected    trunk      a-full a-1000 1000BaseLX/LH SFP
Te1/0/8                         disabled     999          auto   auto Not Present
Te1/0/9      P2-ESX-01 vmnic2   connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/10     P2-ESX-01 vmnic3   connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/11                        disabled     999          auto   auto Not Present
Te1/0/12                        disabled     999          auto   auto Not Present
Te1/0/13                        disabled     999          auto   auto Not Present
Te1/0/14                        disabled     999          auto   auto Not Present
Te1/0/15                        disabled     999          auto   auto Not Present
Te1/0/16     P2-RTR-01 Gi0/0/1  connected    routed     a-full a-1000 1000BaseT SFP
Po1          P2-DS-02 Po1       connected    trunk      a-full  a-10G 

P2-DS-01#show cdp neighbors
Capability Codes: R - Router, S - Switch, T - Trans Bridge, H - Host, I - IGMP, P - Phone

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
P2-DS-02         Ten 1/0/1         154        R S I       C9500-16X Ten 1/0/1
P2-DS-02         Ten 1/0/2         145        R S I       C9500-16X Ten 1/0/2
P2-AS-A1         Ten 1/0/3         167        S I         C9300-48P Ten 1/1/1
P2-AS-B1         Ten 1/0/4         144        S I         C9300-48P Ten 1/1/1
P2-AS-C1         Ten 1/0/5         167        S I         C9300-48P Ten 1/1/1
P2-AS-D1         Ten 1/0/6         159        S I         C9200L-48 Ten 1/1/1
P2-AS-F1         Ten 1/0/7         126        S I         C9300-24P Gig 1/1/1
P2-ESX-01        Ten 1/0/9         149        S           VMware ES vmnic2
P2-ESX-01        Ten 1/0/10        150        S           VMware ES vmnic3
P2-RTR-01        Ten 1/0/16        151        R S I       C8200-1N- Gig 0/0/1

Total cdp entries displayed : 10

P2-DS-01#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0001         32769 2c5a.0f3e.8800         2    2   20  15  Te1/0/3
VLAN0010         32778 046c.9d1a.4e00         4    2   20  15  Te1/0/5
VLAN0020         32788 046c.9d1a.4e00         4    2   20  15  Te1/0/5
VLAN0030         32798 046c.9d1a.4e00         4    2   20  15  Te1/0/5
VLAN0040         32808 046c.9d1a.4e00         4    2   20  15  Te1/0/5
VLAN0050         32818 084f.f912.2b80         2    2   20  15  Te1/0/6
VLAN0060         32828 046c.9d1a.4e00         4    2   20  15  Te1/0/5
VLAN0080         32848 084f.f912.2b80         2    2   20  15  Te1/0/6
VLAN0999         33767 2c5a.0f3e.8800         2    2   20  15  Te1/0/3

P2-DS-01#show etherchannel summary | begin Group
Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP        Te1/0/1(P)      Te1/0/2(P)

P2-DS-01#show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State   Active          Standby         Virtual IP
Vl10        10   110 P Active  local           10.42.10.3      10.42.10.1
Vl20        20   110 P Active  local           10.42.20.3      10.42.20.1
Vl30        30   110 P Active  local           10.42.30.3      10.42.30.1
Vl40        40   110 P Standby 10.42.40.3      local           10.42.40.1
Vl50        50   110 P Active  local           unknown         10.42.50.1
Vl60        60   110 P Active  local           10.42.60.3      10.42.60.1

P2-DS-01#show ip ospf neighbor

Neighbor ID     Pri   State           Dead Time   Address         Interface
10.42.255.254   0     FULL/  -        00:00:36    10.42.255.1     TenGigabitEthernet1/0/16
10.42.10.3      1     FULL/DR         00:00:36    10.42.10.3      Vlan10

P2-DS-01#show logging | include MACFLAP|NATIVE
Nov 30 13:14:22.417 EST: %SW_MATM-4-MACFLAP_NOTIF: Host a4bb.6d20.71ce in vlan 20 is flapping between port Te1/0/6 and port Te1/0/3
Nov 30 13:14:22.981 EST: %SW_MATM-4-MACFLAP_NOTIF: Host 0008.5d4c.1190 in vlan 20 is flapping between port Te1/0/6 and port Te1/0/4
Nov 30 13:14:37.604 EST: %SW_MATM-4-MACFLAP_NOTIF: Host a4bb.6d20.71ce in vlan 20 is flapping between port Te1/0/6 and port Te1/0/4
Nov 30 13:15:02.118 EST: %SW_MATM-4-MACFLAP_NOTIF: Host 3cd9.2b61.0f42 in vlan 20 is flapping between port Te1/0/6 and port Te1/0/3
Dec  8 10:11:40.226 EST: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on TenGigabitEthernet1/0/4 (999), with P2-AS-B1 TenGigabitEthernet1/1/1 (1).

==============================================================================
=== P2-DS-02   C9500-16X   MDF Rm 104 Rack 2
=== session log 2026-12-08, 10:12-10:58 EST  (sharris)
==============================================================================

P2-DS-02#show version | include uptime|Software, Version|bytes of memory
Cisco IOS XE Software, Version 17.09.05
P2-DS-02 uptime is 1 year, 14 weeks, 2 days, 6 hours

P2-DS-02#show inventory

NAME: "Chassis", DESCR: "Cisco Catalyst C9500-16X Switch"
PID: C9500-16X         , VID: V02  , SN: FCW2716G0RT

NAME: "Power Supply Module A", DESCR: "950W AC Power Supply"
PID: PWR-C4-950WAC-R   , VID: V01  , SN: APS2718MP4LT

NAME: "Power Supply Module B", DESCR: "950W AC Power Supply"
PID: PWR-C4-950WAC-R   , VID: V01  , SN: APS2718MKZS5

NAME: "TenGigabitEthernet1/0/1", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V01  , SN: LCC2433X0LF

NAME: "TenGigabitEthernet1/0/2", DESCR: "SFP-10GBase-CX1"
PID: SFP-H10GB-CU3M    , VID: V01  , SN: LCC2433NAY3

NAME: "TenGigabitEthernet1/0/16", DESCR: "1000BaseT SFP"
PID: GLC-TE            , VID: V01  , SN: MTC24104Y08

P2-DS-02#show environment power
Switch  Slot  PID                 Serial#      Status     Sys Pwr  PoE Pwr  Watts
------  ----  ------------------  -----------  ---------  -------  -------  -----
1       A     PWR-C4-950WAC-R     APS2718MP4LT OK         Good     n/a      950
1       B     PWR-C4-950WAC-R     APS2718MKZS5 OK         Good     n/a      950

P2-DS-02#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Te1/0/1      P2-DS-01 Te1/0/1 ( connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/2      P2-DS-01 Te1/0/2 ( connected    trunk        full    10G SFP-10GBase-CX1
Te1/0/3                         disabled     999          auto   auto Not Present
Te1/0/4                         disabled     999          auto   auto Not Present
Te1/0/5                         disabled     999          auto   auto Not Present
Te1/0/6                         disabled     999          auto   auto Not Present
Te1/0/7                         disabled     999          auto   auto Not Present
Te1/0/8                         disabled     999          auto   auto Not Present
Te1/0/9                         disabled     999          auto   auto Not Present
Te1/0/10                        disabled     999          auto   auto Not Present
Te1/0/11                        disabled     999          auto   auto Not Present
Te1/0/12                        disabled     999          auto   auto Not Present
Te1/0/13                        disabled     999          auto   auto Not Present
Te1/0/14                        disabled     999          auto   auto Not Present
Te1/0/15                        disabled     999          auto   auto Not Present
Te1/0/16     P2-RTR-01 Gi0/0/2  connected    routed     a-full a-1000 1000BaseT SFP
Po1          P2-DS-01 Po1       connected    trunk      a-full  a-10G 

P2-DS-02#show cdp neighbors
Capability Codes: R - Router, S - Switch, T - Trans Bridge, H - Host, I - IGMP, P - Phone

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
P2-DS-01         Ten 1/0/1         131        R S I       C9500-16X Ten 1/0/1
P2-DS-01         Ten 1/0/2         129        R S I       C9500-16X Ten 1/0/2
P2-RTR-01        Ten 1/0/16        151        R S I       C8200-1N- Gig 0/0/2

Total cdp entries displayed : 3

P2-DS-02#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0010         32778 046c.9d1a.4e00         5    2   20  15  Po1
VLAN0020         32788 046c.9d1a.4e00         5    2   20  15  Po1
VLAN0030         32798 046c.9d1a.4e00         5    2   20  15  Po1
VLAN0040         32808 046c.9d1a.4e00         5    2   20  15  Po1
VLAN0060         32828 046c.9d1a.4e00         5    2   20  15  Po1

P2-DS-02#show etherchannel summary | begin Group
Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP        Te1/0/1(P)      Te1/0/2(P)

P2-DS-02#show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State   Active          Standby         Virtual IP
Vl10        10   100 P Standby 10.42.10.2      local           10.42.10.1
Vl20        20   100 P Standby 10.42.20.2      local           10.42.20.1
Vl30        30   100 P Standby 10.42.30.2      local           10.42.30.1
Vl40        40   120 P Active  local           10.42.40.2      10.42.40.1
Vl60        60   100 P Standby 10.42.60.2      local           10.42.60.1

P2-DS-02#show ip ospf neighbor

Neighbor ID     Pri   State           Dead Time   Address         Interface
10.42.255.254   0     FULL/  -        00:00:38    10.42.255.5     TenGigabitEthernet1/0/16
10.42.10.2      1     FULL/BDR        00:00:39    10.42.10.2      Vlan10

==============================================================================
=== P2-AS-A1   C9300-48P   IDF-A Front office Rm 121
=== session log 2026-12-08, 10:12-10:58 EST  (sharris)
==============================================================================

P2-AS-A1#show version | include uptime|Software, Version|bytes of memory
Cisco IOS XE Software, Version 17.09.05
P2-AS-A1 uptime is 41 weeks, 3 days, 2 hours, 8 minutes

P2-AS-A1#show inventory

NAME: "c93xx Stack", DESCR: "c93xx Stack"
PID: C9300-48P         , VID: V03  , SN: FOC2438X1B7

NAME: "Switch 1", DESCR: "C9300-48P"
PID: C9300-48P         , VID: V02  , SN: FOC2438X1B7

NAME: "Switch 1 - Power Supply A", DESCR: "Switch 1 - Power Supply A"
PID: PWR-C1-715WAC-P   , VID: V03  , SN: DCC2436BF74Z

NAME: "Switch 1 FRU Uplink Module 1", DESCR: "8x10G Uplink Module"
PID: C9300-NM-8X       , VID: V01  , SN: FOC2437QYUHP

NAME: "Switch 2", DESCR: "C9300-48P"
PID: C9300-48P         , VID: V03  , SN: FOC2438XF2FH

NAME: "Switch 2 - Power Supply A", DESCR: "Switch 2 - Power Supply A"
PID: PWR-C1-715WAC-P   , VID: V02  , SN: DCC2436BRG21

NAME: "TenGigabitEthernet1/1/1", DESCR: "SFP-10GBase-SR"
PID: SFP-10G-SR        , VID: V02  , SN: AVD2431XF7M

P2-AS-A1#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      OFFICE RM 101      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      OFFICE RM 102      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      OFFICE RM 103      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      OFFICE RM 104      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      OFFICE RM 105      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      OFFICE RM 106      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      OFFICE RM 107      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      OFFICE RM 108      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      OFFICE RM 109      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     OFFICE RM 110      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     OFFICE RM 111      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     OFFICE RM 112      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     OFFICE RM 113      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     OFFICE RM 114      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     OFFICE RM 115      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/16     OFFICE RM 116      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     OFFICE RM 117      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     OFFICE RM 118      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     OFFICE RM 119      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     OFFICE RM 120      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     OFFICE RM 121      notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/22     OFFICE RM 122      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     OFFICE RM 123      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/24     OFFICE RM 124      notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/25     OFFICE RM 125      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     OFFICE RM 126      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     OFFICE RM 127      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     OFFICE RM 128      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     OFFICE RM 129      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/30     OFFICE RM 130      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     CONF RM 110 TABLE  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/32     CONF RM 110 WALL   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/33     LOBBY KIOSK        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/34     HR TRAINING 1      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/35     HR TRAINING 2      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/36     HR TRAINING 3      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/37     HR TRAINING 4      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/38                        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/39     MFP FRONT OFFICE   connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/40     MFP HR             connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/41     MFP PLANT ACCTG    connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/42     P2-AP-01           connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/43     P2-AP-02           connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/44     P2-AP-03           connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/45     P2-AP-04           connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/46                        disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47                        disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/1      CUBE A-01          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/2      CUBE A-02          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/3      CUBE A-03          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/4      CUBE A-04          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/5      CUBE A-05          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/6      CUBE A-06          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/7      CUBE A-07          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/8      CUBE A-08          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/9      CUBE A-09          notconnect   20           auto   auto 10/100/1000BaseTX
Gi2/0/10     CUBE A-10          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/11     CUBE A-11          notconnect   20           auto   auto 10/100/1000BaseTX
Gi2/0/12     CUBE A-12          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/13     CUBE A-13          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/14     CUBE A-14          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/15     CUBE A-15          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/16     CUBE A-16          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/17     CUBE A-17          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/18     CUBE A-18          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/19     CUBE A-19          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/20     CUBE A-20          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/21     CUBE A-21          connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/22     CUBE A-22          connected    20         a-full a-1000 10/100/1000BaseTX

… (the rest is in the original file)
```
