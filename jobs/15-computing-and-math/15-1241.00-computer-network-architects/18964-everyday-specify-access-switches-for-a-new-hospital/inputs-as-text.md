# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Berryessa\_Endpoint\_Data.xlsx

[Open the file](inputs/Berryessa_Endpoint_Data.xlsx) · Excel workbook, 7 KB

**Sheet: Endpoints**

| Arroyo Crest Veterinary Specialists IT - endpoint data, Berryessa Hospital |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Updated 03/12/2026. One network port per jack. PoE class is what the device requests at full operation. |   |   |   |   |   |   |   |
| Code | Device | NIC | Port speed required | PoE? | 802.3 class | Max draw at device (W) | Notes |
| AP-I | Wi-Fi 6E access point, indoor, 4x4 tri-radio | 100M/1G/2.5G/5GBASE-T | 5G | Yes | 5 | 37.5 | Below Class 5 it shuts down the 6 GHz radio and USB. |
| AP-O | Wi-Fi 6E access point, outdoor, heated | 100M/1G/2.5GBASE-T | 2.5G | Yes | 6 | 46 |   |
| PTZ | Parking / yard PTZ camera with IR and heater | 100M/1GBASE-T | 1G | Yes | 6 | 49 | Heater does not run below Class 6. |
| CAM | Fixed dome camera | 100M/1GBASE-T | 1G | Yes | 3 | 9.6 | H.265, 6 Mb/s average to recorder |
| DC | Door controller, 2-door, powers strike and readers | 100M/1GBASE-T | 1G | Yes | 4 | 22 |   |
| INT | Video intercom door station | 100M/1GBASE-T | 1G | Yes | 3 | 11.8 |   |
| TEL | Patient telemetry antenna | 100M/1GBASE-T | 1G | Yes | 3 | 9.2 |   |
| WP | Desk phone with PC on the phone's pass-through port | 1GBASE-T (phone) | 1G | Yes | 2 | 5.4 | Phone and PC share one jack. PC has its own power supply. |
| PH | Wall or desk phone, no PC | 1GBASE-T | 1G | Yes | 2 | 5.4 |   |
| WS | Workstation, no phone | 1GBASE-T | 1G | No |   |   |   |
| RAD | Diagnostic reading station (two 12 MP displays) | 1G/2.5G/5G/10GBASE-T | Set from imaging targets (Aisha) | No |   |   | 8 units, all in TR-1E area |
| CT | CT console | 1GBASE-T | Set from imaging targets (Aisha) | No |   |   | Sends to PACS |
| MR | MRI host | 1GBASE-T | Set from imaging targets (Aisha) | No |   |   | Sends to PACS |
| DR | Digital radiography acquisition PC | 1GBASE-T | Set from imaging targets (Aisha) | No |   |   | Sends to PACS |
| US | Ultrasound cart, docked | 1GBASE-T | Set from imaging targets (Aisha) | No |   |   | Sends to PACS |
| CARM | Surgical C-arm, docked | 1GBASE-T | Set from imaging targets (Aisha) | No |   |   | Sends to PACS |
| LAB | Benchtop analyzer (chemistry, CBC, coag) | 10/100BASE-TX | 100M | No |   |   | Auto-negotiates, full duplex |
| LBL | Label printer | 10/100BASE-TX | 100M | No |   |   |   |
| PTR | Multifunction printer | 1GBASE-T | 1G | No |   |   |   |
| SGN | Digital signage player | 1GBASE-T | 1G | No |   |   | Own power brick |
| BAS | Building automation controller | 10/100BASE-TX | 100M | No |   |   | 24 VAC from mechanical panel |

## GSC-25-1187\_Drop\_Schedule\_RevC.xlsx

[Open the file](inputs/GSC-25-1187_Drop_Schedule_RevC.xlsx) · Excel workbook, 25 KB

**Sheet: Cover**

| GUADALUPE STRUCTURED CABLING, INC. |   |   |
|---|---|---|
| Data / voice drop schedule |   |   |
| Project | Arroyo Crest Veterinary Specialists - Berryessa Hospital tenant improvement |   |
| Location | San Jose, CA |   |
| GSC job no. | GSC-25-1187 |   |
| Revision | C |   |
| Issued | 2026-03-11 |   |
| Prepared by | Olivia Olson, project manager |   |
| Rev | Date | Change |
| A | 2025-12-04 | Issued for owner review |
| B | 2026-01-27 | Device codes added. Annex (TR-A) added. Surgery planning room 1.48 re-cabled Cat 6A. |
| C | 2026-03-11 | RF survey and owner comments incorporated. Three drops deleted (shown, not pulled). Issued for construction. |
| Status | Meaning |   |
| Active | Device connected on opening day |   |
| Spare | Pulled, terminated and tested. Nothing connected. |   |
| Future Ph 2 | Pulled to shell space for a later phase. Nothing connected. |   |
| Analog | Pulled and cross-connected to the 66 block for a POTS line. Not patched to data. |   |
| Deleted Rev C | Not pulled. Row kept for reference. |   |
| Room | Jacks pulled |   |
| TR-1W | 120 |   |
| TR-1E | 99 |   |
| TR-2 | 97 |   |
| TR-A | 18 |   |
| Total | 334 |   |

**Sheet: Drops**

| Item | Jack ID | Telecom room | Room no. | Room name | Device code | Outlet location | Cable | Est. length (ft) | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1W-A01 | TR-1W | 1.01 | Main lobby / reception | AP-I | Ceiling | Cat 6A | 137 | Active |   |
| 2 | 1W-A02 | TR-1W | 1.01 | Main lobby / reception | PTR | 18" AFF | Cat 6 | 153 | Active |   |
| 3 | 1W-A03 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 131 | Active |   |
| 4 | 1W-A04 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 132 | Active |   |
| 5 | 1W-A05 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 162 | Active |   |
| 6 | 1W-A06 | TR-1W | 1.01 | Main lobby / reception | WP | 18" AFF | Cat 6 | 134 | Active |   |
| 7 | 1W-A07 | TR-1W | 1.01 | Main lobby / reception | SGN | Wall 72" | Cat 6 | 151 | Active |   |
| 8 | 1W-A08 | TR-1W | 1.01 | Main lobby / reception | SGN | Wall 72" | Cat 6 | 131 | Active |   |
| 9 | 1W-A09 | TR-1W | 1.01 | Main lobby / reception | CAM | Ceiling | Cat 6 | 160 | Active |   |
| 10 | 1W-A10 | TR-1W | 1.01 | Main lobby / reception | CAM | Ceiling | Cat 6 | 141 | Active |   |
| 11 | 1W-A11 | TR-1W | 1.01 | Main lobby / reception | INT | Wall 48" | Cat 6 | 130 | Active | Door station |
| 12 | 1W-A12 | TR-1W | 1.01 | Main lobby / reception | DC | Above door, secure side | Cat 6 | 133 | Active |   |
| 13 | 1W-A13 | TR-1W | 1.01 | Main lobby / reception | - | 18" AFF | Cat 6 | 155 | Spare |   |
| 14 | 1W-A14 | TR-1W | 1.01 | Main lobby / reception | - | 18" AFF | Cat 6 | 154 | Spare |   |
| 15 | 1W-A15 | TR-1W | 1.02 | Cat waiting | AP-I | Ceiling | Cat 6A | 78 | Active |   |
| 16 | 1W-A16 | TR-1W | 1.02 | Cat waiting | WP | 18" AFF | Cat 6 | 68 | Active |   |
| 17 | 1W-A17 | TR-1W | 1.02 | Cat waiting | CAM | Ceiling | Cat 6 | 98 | Active |   |
| 18 | 1W-A18 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 157 | Active |   |
| 19 | 1W-A19 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 190 | Active |   |
| 20 | 1W-A20 | TR-1W | 1.03 | Discharge &amp; billing | WP | 18" AFF | Cat 6 | 161 | Active |   |
| 21 | 1W-A21 | TR-1W | 1.03 | Discharge &amp; billing | PTR | 18" AFF | Cat 6 | 168 | Active |   |
| 22 | 1W-A22 | TR-1W | 1.03 | Discharge &amp; billing | - | 18" AFF | Cat 6 | 157 | Spare |   |
| 23 | 1W-A23 | TR-1W | 1.04 | Exam 1 | WP | 18" AFF | Cat 6 | 218 | Active |   |
| 24 | 1W-A24 | TR-1W | 1.04 | Exam 1 | WS | 18" AFF | Cat 6 | 196 | Active |   |
| 25 | 1W-A25 | TR-1W | 1.05 | Exam 2 | WP | 18" AFF | Cat 6 | 104 | Active |   |
| 26 | 1W-A26 | TR-1W | 1.05 | Exam 2 | WS | 18" AFF | Cat 6 | 137 | Active |   |
| 27 | 1W-A27 | TR-1W | 1.06 | Exam 3 | WP | 18" AFF | Cat 6 | 98 | Active |   |
| 28 | 1W-A28 | TR-1W | 1.06 | Exam 3 | WS | 18" AFF | Cat 6 | 106 | Active |   |
| 29 | 1W-A29 | TR-1W | 1.07 | Exam 4 | WP | 18" AFF | Cat 6 | 116 | Active |   |
| 30 | 1W-A30 | TR-1W | 1.07 | Exam 4 | WS | 18" AFF | Cat 6 | 89 | Active |   |
| 31 | 1W-A31 | TR-1W | 1.08 | Exam 5 | WP | 18" AFF | Cat 6 | 211 | Active |   |
| 32 | 1W-A32 | TR-1W | 1.08 | Exam 5 | WS | 18" AFF | Cat 6 | 227 | Active |   |
| 33 | 1W-A33 | TR-1W | 1.09 | Exam 6 | WP | 18" AFF | Cat 6 | 231 | Active |   |
| 34 | 1W-A34 | TR-1W | 1.09 | Exam 6 | WS | 18" AFF | Cat 6 | 226 | Active |   |
| 35 | 1W-A35 | TR-1W | 1.10 | Exam 7 | WP | 18" AFF | Cat 6 | 230 | Active |   |
| 36 | 1W-A36 | TR-1W | 1.10 | Exam 7 | WS | 18" AFF | Cat 6 | 206 | Active |   |
| 37 | 1W-A37 | TR-1W | 1.11 | Exam 8 | WP | 18" AFF | Cat 6 | 147 | Active |   |
| 38 | 1W-A38 | TR-1W | 1.11 | Exam 8 | WS | 18" AFF | Cat 6 | 176 | Active |   |
| 39 | 1W-A39 | TR-1W | 1.12 | TR-1W / main equipment room | CAM | Ceiling | Cat 6 | 47 | Active |   |
| 40 | 1W-A40 | TR-1W | 1.12 | TR-1W / main equipment room | BAS | In BAS panel | Cat 6 | 14 | Active | Controller by mechanical contractor |
| 41 | 1W-A41 | TR-1W | 1.12 | TR-1W / main equipment room | ANLG | Wall 48" | Cat 6 | 24 | Analog | Fire alarm dialer line 1 |
| 42 | 1W-A42 | TR-1W | 1.12 | TR-1W / main equipment room | ANLG | Wall 48" | Cat 6 | 42 | Analog | Fire alarm dialer line 2 |
| 43 | 1W-A43 | TR-1W | 1.13 | Corridor west | AP-I | Ceiling | Cat 6A | 254 | Active |   |
| 44 | 1W-A44 | TR-1W | 1.13 | Corridor west | AP-I | Ceiling | Cat 6A | 247 | Active |   |
| 45 | 1W-A45 | TR-1W | 1.13 | Corridor west | CAM | Ceiling | Cat 6 | 240 | Active |   |
| 46 | 1W-A46 | TR-1W | 1.13 | Corridor west | CAM | Ceiling | Cat 6 | 249 | Active |   |
| 47 | 1W-A47 | TR-1W | 1.13 | Corridor west | PH | Wall 48" | Cat 6 | 249 | Active |   |
| 48 | 1W-A48 | TR-1W | 1.13 | Corridor west | - | 18" AFF | Cat 6 | 243 | Spare |   |
| 49 | 1W-B01 | TR-1W | 1.14 | ER entrance &amp; triage | AP-I | Ceiling | Cat 6A | 137 | Active |   |
| 50 | 1W-B02 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 133 | Active |   |
| 51 | 1W-B03 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 137 | Active |   |
| 52 | 1W-B04 | TR-1W | 1.14 | ER entrance &amp; triage | WP | 18" AFF | Cat 6 | 127 | Active |   |
| 53 | 1W-B05 | TR-1W | 1.14 | ER entrance &amp; triage | PTR | 18" AFF | Cat 6 | 158 | Active |   |
| 54 | 1W-B06 | TR-1W | 1.14 | ER entrance &amp; triage | LBL | Counter 44" | Cat 6 | 141 | Active |   |
| 55 | 1W-B07 | TR-1W | 1.14 | ER entrance &amp; triage | CAM | Ceiling | Cat 6 | 155 | Active |   |
| 56 | 1W-B08 | TR-1W | 1.14 | ER entrance &amp; triage | DC | Above door, secure side | Cat 6 | 153 | Active |   |
| 57 | 1W-B09 | TR-1W | 1.14 | ER entrance &amp; triage | INT | Wall 48" | Cat 6 | 143 | Active | Door station |
| 58 | 1W-B10 | TR-1W | 1.14 | ER entrance &amp; triage | PH | Wall 48" | Cat 6 | 150 | Active |   |
| 59 | 1W-B11 | TR-1W | 1.14 | ER entrance &amp; triage | - | 18" AFF | Cat 6 | 140 | Spare | Triage 2nd position |

… (278 more rows in the original file)

## Imaging\_transfer\_targets.eml

[Open the file](inputs/Imaging_transfer_targets.eml) · email, 2 KB

```
From: Aisha Miller <amiller@arroyocrestvet.com>
To: Wei Coleman <wcoleman@arroyocrestvet.com>
Cc: Latoya Kowalski <lkowalski@arroyocrestvet.com>
Date: Thu, 12 Mar 2026 14:37:00 -0700
Subject: Berryessa imaging - transfer targets

Hi Wei,

Here is what radiology agreed with me for Berryessa. Sizes are typical
large studies from Cambrian over the last quarter (MB = 1,000,000 bytes).

Sending from the modality to PACS:
  CT       1,600 MB   within 60 seconds
  MRI        650 MB   within 60 seconds
  DR         120 MB   within 10 seconds
  Echo/US    480 MB   within 30 seconds
  C-arm      900 MB   within 60 seconds

Opening a study on a reading station (all of it, not just the first image):
  CT       1,600 MB   within 10 seconds
  MRI        650 MB   within 10 seconds

At 7:30 rounds all eight reading stations open overnight CTs at about the
same moment. Six are in the reading room and two in surgery planning. The
10 seconds has to hold then too, that was the main complaint at Cambrian.

DICOM never fills the wire. At Cambrian we see about 70% of line rate on a
good day, so please allow for that when you pick port speeds.

The PACS server is on the Berryessa core at 2 x 25G, and the storage vendor
has confirmed it can feed all eight stations at that rate. You don't need to
size anything on that side.

Thanks!
Aisha

Aisha Miller
PACS and Imaging Systems Administrator
Arroyo Crest Veterinary Specialists
```

## NET-04\_Access\_Switching\_Standard\_v3.2.docx

[Open the file](inputs/NET-04_Access_Switching_Standard_v3.2.docx) · Word document, 38 KB

Applies to every telecom room at every hospital. Owner: Latoya Kowalski, Director of IT. Effective January 12, 2026.

#### 1. Platform

Access switches are the Norvane NV4300 series, bought on our purchasing agreement. Models and part numbers are in the current Norvane ordering guide. Each telecom room has one stack, or a single switch where one is enough. The stack connects to the hospital's core pair and runs Layer 2 only; routing is done on the core.

#### 2. Port count

Count the jacks that will have a device connected on opening day. Spare, future, and analog jacks do not count; growth covers them.

Count two port types separately. Multigig ports are for any device that needs more than 1 Gb/s or more than 30 W. Everything else is a 1 Gb/s port.

Add 20% growth to each type and round up to a whole port. A 1 Gb/s device may sit on a multigig port if there is one to spare.

Every access port must supply PoE, so that any jack can change use without a switch change.

#### 3. PoE budget

Budget every powered device at the full power the switch sets aside for its 802.3 class, not at the draw on its datasheet:

| Class          | 1   | 2   | 3    | 4   | 5   | 6   |
|----------------|-----|-----|------|-----|-----|-----|
| Watts per port | 4   | 7   | 15.4 | 30  | 45  | 60  |

Add 20% growth to the total for the room.

Each switch has two power supplies of the same size, one on feed A and one on feed B. Either one must be able to carry the switch and its full PoE load alone, so use the redundant PoE budget in the ordering guide. PoE is not shared between stack members.

Use one size of power supply throughout a stack, the smallest that meets the load and runs on the voltage in that room.

#### 4. Choosing the switches

Use the fewest switches that meet sections 2 and 3. Where more than one combination does, take the one with the fewest total ports, then the one with the fewest multigig ports.

In a stack, divide the access points between members so that no one switch serves more than half of them.

#### 5. Uplinks

Every stack has two uplinks, one to each core switch, in a single LACP bundle (the core pair presents itself as one switch). In a stack the two uplinks leave from different members. A single switch uses two ports on its one uplink module.

Both uplinks run at the same speed, 10 or 25 Gb/s. Use the lowest speed at which one surviving uplink meets both of these:

- Oversubscription of no more than 20:1. Add up the required port speeds of all opening-day devices and add 20% growth.

- Any known bulk transfer that runs at the same time across the room, such as image loading.

If one link is not fast enough, raise the speed. Do not add links. Use multimode fiber where the optic's reach allows and single-mode where it does not. In the same room as the core, use direct-attach copper.

#### 6. Software

All members of a stack carry the same license tier, on a five-year term. Required on every access switch: 802.1X with MAC authentication bypass, dynamic VLAN assignment, LLDP-MED, LACP, DHCP snooping, rapid spanning tree, and flow export.

Any uplink whose fiber leaves the building must also be encrypted with MACsec (256-bit) at both ends. Use the lowest license tier that covers what the room needs.

#### 7. Spares held on site

One power supply of each size in use, and one optic of each type in use. Direct-attach cables are not spared. Spare switches are held at the Cambrian hospital and are not bought per site.

#### Revision history

| Version | Date       | Change                                                     |
|---------|------------|------------------------------------------------------------|
| 3.0     | 06/02/2024 | Moved to Norvane NV4300.                                   |
| 3.1     | 03/17/2025 | Two power supplies required in every switch.               |
| 3.2     | 01/12/2026 | Class 5 access points. MACsec for fiber between buildings. |

## Norvane\_NV4300\_Ordering\_Guide.pdf

[Open the file](inputs/Norvane_NV4300_Ordering_Guide.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Norvane Networks   NV4300 Ordering Guide   OG-4300-11   January 2026
Page 1
Norvane NV4300 Series
Stackable access switches: ordering guide
All models are 1 RU with two field-replaceable power supply bays, one uplink module slot, and two rear stacking ports. Power
supplies, uplink modules, stacking cables, optics, and software licenses are ordered separately. Switches ship with NVOS
10.4. An AC cord (C13 to C14) ships with each power supply.
1. Switch models
Part number
1 Gb/s ports
Multigig ports
PoE per port
System power,
no PoE (max)
NV4300-24P
24 x 10/100/1000
None
PoE+, up to 30 W
140 W
NV4300-48P
48 x 10/100/1000
None
PoE+, up to 30 W
165 W
NV4300-48T
48 x 10/100/1000
None
None
120 W
NV4300-24M
None
24 x 100M/1G/2.5G/5G
802.3bt, up to 60 W (Class 6)
180 W
NV4300-48M
36 x 10/100/1000
12 x 100M/1G/2.5G/5G
1 Gb/s ports: PoE+, up to 30 W
Multigig ports: 802.3bt, up to 60 W
(Class 6)
190 W
2. Power supplies and PoE budget
Part number
Output
Input
NV-PWR-715AC
715 W
100-240 VAC
NV-PWR-1100AC
1100 W
100-240 VAC
NV-PWR-1600AC
1600 W
200-240 VAC only
PoE available per switch, in watts. Redundant: two supplies fitted, full budget kept if either fails. Combined: two supplies
fitted and sharing load, budget falls to the redundant figure if one fails.
Switch
2 x 715 W
redundant
2 x 715 W
combined
2 x 1100 W
redundant
2 x 1100 W
combined
2 x 1600 W
redundant
2 x 1600 W
combined
NV4300-24P
445
720
720
720
720
720
NV4300-48P
437
1080
800
1440
1260
1440
NV4300-24M
430
1040
790
1440
1250
1440
NV4300-48M
420
1030
785
1800
1240
1800
Both supplies in a switch must be the same part. Supply efficiency is 92% at typical load. Stacking cables do not carry power.
3. Uplink modules
Part number
Ports
Notes
NV-UM-4X
4 x SFP+ (1/10 Gb/s)
MACsec capable
NV-UM-2Y
2 x SFP28 (10/25 Gb/s)
MACsec capable
One module per switch, optional. An empty slot ships with a blank. Switches in a stack can be uplinked through any member
with a module.
4. Stacking
Up to eight members, any mix of NV4300 models, cabled as a ring. A ring needs one cable per member. A single switch
needs none.
Part number
Description
NV-STK-50CM
Stacking cable, 0.5 m, for switches next to each other in one rack (up to four members)
NV-STK-3M
Stacking cable, 3 m, for stacks across racks

--- page 2 of 2 ---
Norvane Networks   NV4300 Ordering Guide   OG-4300-11   January 2026
Page 2
5. Optics and direct-attach cables
Part number
Speed
Media
Reach
SFP-10G-SR
10 Gb/s
Multimode, duplex LC
300 m OM3, 400 m OM4
SFP-10G-LR
10 Gb/s
Single-mode, duplex LC
10 km OS2
SFP-25G-SR
25 Gb/s
Multimode, duplex LC
70 m OM3, 100 m OM4
SFP-25G-LR
25 Gb/s
Single-mode, duplex LC
10 km OS2
DAC-10G-1M / DAC-10G-3M
10 Gb/s
Twinax, SFP+ both ends
1 m / 3 m
DAC-25G-1M / DAC-25G-3M
25 Gb/s
Twinax, SFP28 both ends
1 m / 3 m
SFP28 ports on the NV-UM-2Y and on the NV6500 core switches also take the 10 Gb/s optics and cables above. Optics at the
two ends of a link must match. Optics are sold individually.
6. Software licenses
One license per switch, matched to its port count. Terms of three or five years; replace xY with 3Y or 5Y.
Tier
24-port switch
48-port switch
Includes
Base
LIC-NV43-24-BASE-xY
LIC-NV43-48-BASE-xY
Layer 2 switching, rapid/multiple spanning tree, LACP, static
routes, 802.1X, MAC authentication bypass, dynamic VLAN,
DHCP snooping, dynamic ARP inspection, LLDP-MED,
QoS, flow export
Plus
LIC-NV43-24-PLUS-xY
LIC-NV43-48-PLUS-xY
Everything in Base, and OSPF, BGP, VRF, VXLAN, PIM,
MACsec 256-bit on uplinks
```

## T-601\_Telecom\_Rooms\_and\_Backbone\_RevC.pdf

[Open the file](inputs/T-601_Telecom_Rooms_and_Backbone_RevC.pdf) · PDF, 4 KB

```
Guadalupe Structured Cabling, Inc.   T-601 Rev C
Page 1
Telecom rooms and fiber backbone
GSC job GSC-25-1187, Arroyo Crest Berryessa Hospital, San Jose, CA. Sheet T-601, Rev C, 03/11/2026. Prepared by Olivia Olson, Guadalupe Structured Cabling, Inc.
Telecom rooms
Room
Location
Serves
Rack space free for access
switches
Feed A (UPS)
Feed B (generator-backed
panel)
PDU
outlets
TR-1W
Room 1.12, building A, floor 1
west (main equipment room)
Floor 1 west
Rack R2, 8 RU. Core switches
are in rack R1 beside it.
208 V, 30 A (L6-30)
UPS 5000 VA / 4500 W
208 V, 30 A (L6-30)
C13
TR-1E
Room 1.47, building A, floor 1
east
Floor 1 east
Rack R1, 10 RU
120 V, 30 A (L5-30)
UPS 3000 VA / 2700 W
120 V, 30 A (L5-30)
C13
TR-2
Room 2.15, building A, floor 2
Floor 2
Rack R1, 12 RU
208 V, 30 A (L6-30)
UPS 3000 VA / 2700 W
208 V, 30 A (L6-30)
C13
TR-A
Room A.04, rehab and
boarding annex
Annex
Wall cabinet, 3 RU
120 V, 20 A (5-20)
UPS 1500 VA / 1350 W
120 V, 20 A (5-20)
C13
Fiber backbone
Cable
From
To
Route
Fiber
Connectors at
panel
Link length (m), incl. patch
cords
F-01
TR-1W R1
TR-1E R1
Ceiling tray, corridor 1.13 to 1.58
12 strands OM4
Duplex LC
118
F-02
TR-1W R1
TR-1E R1
Ceiling tray, corridor 1.13 to 1.58
12 strands OS2
Duplex LC
118
F-03
TR-1W R1
TR-2 R1
Riser sleeve at 1.12, floor 2 tray
12 strands OM4
Duplex LC
64
F-04
TR-1W R1
TR-A cabinet
Underground conduit across rear parking
lot
12 strands OS2, outdoor
rated
Duplex LC
210
Notes
1. All strands are unused and available to the owner.
2. Cable path between R1 and R2 in TR-1W, switch port to switch port, is 2.4 m.
3. GSC supplies fiber and copper patch cords. Owner supplies switches, optics, direct-attach cables, and stacking cables.
4. UPS ratings are for the whole room. In TR-1W the two core switches take up to 900 W of the UPS in total.
```
