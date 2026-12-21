# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-1187\_site\_survey.xlsx

[Open the file](inputs/26-1187_site_survey.xlsx) · Excel workbook, 15 KB

**Sheet: EQUIPMENT**

| Equipment survey, existing radio shelter |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Harpeth Signal Systems, Inc.   Job 26-1187   Sycamore Bend Utility District   Surveyed 11/05/2026, B. Wagner   V = unit needs open space above, see IS-07 |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Description | Make / model | Serial | As-found RU | Height (RU) | Depth (in) | Weight (lb) | DC load max (A) | Vent note | Connectors | Disposition | Remarks |
| REP-1 | VHF repeater, 150-174 MHz, 100 W continuous | Tarrant TR-9100V | 9V1140882 | 19-22 | 4 | 17.5 | 46 | 22 | V | TX: N female (rear)<br>RX: N female (rear)<br>DC: 2-pole stud (rear)<br>Audio/E&amp;M: RJ45 (rear)<br>Alarm relay: 2-pin (rear) | MOVE | TX 155.8650 / RX 159.1050. Fans front to back plus top vent. |
| DUP-1 | VHF duplexer, 6-cavity band-reject | Wacomb WD-642 | 64207719 | 23-28 | 6 | 15 | 52 |   |   | ANT, TX, RX: N female (rear) | MOVE | Passive. Tuned to REP-1 pair, tuning sticker dated 03/2023. Keep upright. |
| SCD-1 | SCADA master radio, 900 MHz MAS, redundant (A/B with internal switch and duplexer) | Orrin MR-960R | MR96-20417 | 15-16 | 2 | 14 | 17 | 3.5 | V | ANT: N female (rear)<br>Ethernet: RJ45 (front)<br>COM1: DB9 female (rear)<br>DC: 2-pole plug (rear) | MOVE | Polls 31 remotes. One antenna port serves both radios. |
| TRG-1 | Radio-over-IP gateway for dispatch console | Lindqvist IG-4 | IG4-03388 | 14 | 1 | 9.5 | 6 | 1 |   | Ethernet: RJ45 (rear)<br>RADIO: RJ45 4-wire/E&amp;M (rear)<br>DC: 2-pole plug (rear) | MOVE |   |
| FEP-1 | SCADA front-end processor | Basin Controls FP-300 | FP3-1190264 | 10-12 | 3 | 12 | 21 | 4.2 |   | Ethernet: RJ45 (front)<br>COM2: DB9 male (front)<br>DC: terminal block (rear) | MOVE | Serial path to SCD-1 is the backup poll path. It is in use, not abandoned. |
| SW-1 | Ethernet switch, 24-port managed, DC input | Halden HX-2400D | HX24D77105 | 9 | 1 | 10.2 | 9 | 2.5 |   | 24x RJ45 (front)<br>DC: 2-pole plug (rear) | MOVE |   |
| FW-1 | Firewall / router | Corbin Gate 80 | CG80-55013 | 8 | 1 | 9 | 5 | 1.5 |   | WAN, LAN1-4: RJ45 (front)<br>DC: barrel w/ lock (rear) | MOVE |   |
| POE-1 | PoE injector, DC input, for 5 GHz link outdoor unit | Halden PI-60DC | PI60-2218 | zip-tied to rail | 1 | 7 | 2 | 3 |   | DATA IN, PoE OUT: shielded RJ45 (front)<br>DC: terminal block (front) | MOVE | Not a rack unit. Needs a 1 RU shelf, figured in the RU column. Shelf is on the truck list. |
| GPS-1 | Network time server, GPS | Meridian Tock NT-12 | NT12-6604 | 7 | 1 | 8 | 5 | 1 |   | GPS ANT: TNC female (rear)<br>Ethernet: RJ45 (rear)<br>DC: 2-pole plug (rear) | MOVE | Feeds 5 V to antenna on the coax. |
| ALM-1 | Site alarm unit, 8 dry-contact inputs | Tarrant SA-8 | SA8-12055 | 13 | 1 | 7.5 | 4 | 0.8 |   | Inputs 1-8: terminal block (rear)<br>Ethernet: RJ45 (rear)<br>DC: terminal block (rear) | MOVE |   |
| DCP-1 | DC distribution panel, 12 breaker positions, 125 A main | Voltaire DP-12 | DP12-4471 | 5-6 | 2 | 11 | 15 |   |   | Input studs, +/-: 3/8 in (rear)<br>Branch outputs 1-12: #10 screw, takes up to #4 lug (rear)<br>Negative bus ground stud: 3/8 in (rear) | MOVE | Breakers on DC PANEL tab. |
| RECT-1 | Rectifier / charger, 13.8 V nominal, 3x 30 A modules, 90 A rated output | Voltaire RS-390 | RS39-1027 | 2-4 | 3 | 15.5 | 38 |   | V | Output studs, +/-: 3/8 in (rear)<br>Alarm relays: AC FAIL, LOW VOLT (rear)<br>AC: 120 V, one cord, L5-20P, 6 ft (rear) | MOVE | Nameplate AC input 12.4 A max at 120 V. |
| BAT-A | Battery tray A: two 12 V 155 Ah front-terminal VRLA, in parallel | Stannard FT-155 (x2) on SB tray | date code 04/24 | floor | 8 | 22.5 | 252 |   |   | Tray leads, 3/8 in lugs (front). 125 A fuse in + lead at tray. | MOVE | Weight is batteries plus tray. Was on the floor beside the old rack. |
| BAT-B | Battery tray B: same as tray A | Stannard FT-155 (x2) on SB tray | date code 04/24 | floor | 8 | 22.5 | 252 |   |   | Tray leads, 3/8 in lugs (front). 125 A fuse in + lead at tray. | MOVE |   |
| PP-1 | Patch panel, 24-port Cat6, shielded | new, by Harpeth Signal | - | - | 1 | 4 | 4 |   |   | 24x RJ45 (front), punch-down (rear) | NEW | Building cabling contractor lands the two house cables on ports 1 and 2. |
| CTL-1 | VHF control station (old dispatch remote) | Tarrant TC-50 | - | 17-18 | 2 | 13 | 14 | 7 |   |   | DOES NOT MOVE | Retired. Replaced by TRG-1 in 2021, still powered. District is surplusing it. |
| MDM-1 | DSL modem | telephone company | - | on top of rack |   |   |   |   |   |   | DOES NOT MOVE | Line is cancelled 12/31. |

**Sheet: CONNECTIONS**

| As-found signal connections |   |   |   |   |   |
|---|---|---|---|---|---|
| Harpeth Signal Systems, Inc.   Job 26-1187   Sycamore Bend Utility District, radio room relocation |   |   |   |   |   |
| Line | From | To | Signal | As-found cable | Ends (From / To) |
| 1 | DUP-1 ANT | Wall bulkhead 1 (arrestor) | VHF antenna line | 1/2 in superflexible | N-M / N-M |
| 2 | DUP-1 TX | REP-1 TX | VHF transmit | RG-type double shield | N-M / N-M |
| 3 | DUP-1 RX | REP-1 RX | VHF receive | RG-type double shield | N-M / N-M |
| 4 | SCD-1 ANT | Wall bulkhead 2 (arrestor) | 900 MHz antenna line | 1/2 in superflexible | N-M / N-M |
| 5 | GPS-1 GPS ANT | Wall bulkhead 3 (arrestor) | GPS antenna line | 240-type coax | TNC-M / N-M |
| 6 | POE-1 PoE OUT | 5 GHz link outdoor unit | PoE and data, no arrestor at the wall | Cat5e outdoor | RJ45 / RJ45 |
| 7 | POE-1 DATA IN | SW-1 port 1 | 5 GHz link data | Cat5e | RJ45 / RJ45 |
| 8 | SCD-1 Ethernet | SW-1 port 2 | SCADA poll, primary | Cat5e | RJ45 / RJ45 |
| 9 | FEP-1 Ethernet | SW-1 port 3 | SCADA | Cat5e | RJ45 / RJ45 |
| 10 | FEP-1 COM2 | SCD-1 COM1 | SCADA poll, backup, RS-232 | Serial, straight through | DB9-F / DB9-M |
| 11 | TRG-1 Ethernet | SW-1 port 4 | Dispatch voice | Cat5e | RJ45 / RJ45 |
| 12 | TRG-1 RADIO | REP-1 Audio/E&amp;M | 4-wire audio, E&amp;M keying | Cat5e, pinned straight | RJ45 / RJ45 |
| 13 | GPS-1 Ethernet | SW-1 port 5 | Time | Cat5e | RJ45 / RJ45 |
| 14 | ALM-1 Ethernet | SW-1 port 6 | Site alarms | Cat5e | RJ45 / RJ45 |
| 15 | FW-1 LAN1 | SW-1 port 7 | LAN | Cat5e | RJ45 / RJ45 |
| 16 | FW-1 WAN | MDM-1 | Internet. Goes away with the modem | Cat5e | RJ45 / RJ45 |
| 17 | REP-1 Alarm relay | ALM-1 input 1 | Repeater fail, contact opens on alarm | 22 AWG pair | 2-pin / bare |
| 18 | RECT-1 AC FAIL | ALM-1 input 2 | AC power fail | 22 AWG pair | bare / bare |
| 19 | RECT-1 LOW VOLT | ALM-1 input 3 | DC low voltage | 22 AWG pair | bare / bare |
| 20 | Old shelter door switch | ALM-1 input 4 | Intrusion. Replaced by new room contact | 22 AWG pair | bare / bare |
| 21 | Old shelter thermostat | ALM-1 input 5 | High temp. Replaced by new room thermostat | 22 AWG pair | bare / bare |

**Sheet: DC PANEL**

| DCP-1 breakers as found |   |   |   |   |
|---|---|---|---|---|
| Job 26-1187   Plug-in breakers made by Voltaire for this panel: 5, 10, 15, 20, 30, 40, 50 A   Main breaker 125 A |   |   |   |   |
| Position | Breaker (A) | Feeds | Max load (A) | Remarks |
| 1 | 30 | REP-1 | 22 | #8, looks warm at the lug |
| 2 | 5 | SCD-1 | 3.5 |   |
| 3 | 10 | CTL-1 | 7 | Comes free with CTL-1 |
| 4 | 10 | FEP-1 | 4.2 |   |
| 5 | 5 | SW-1, and POE-1 tapped off at the SW-1 plug (2021) | 2.5 + 3.0 | Give POE-1 its own position |
| 6 | 5 | FW-1 | 1.5 |   |
| 7 | 5 | TRG-1 and ALM-1 doubled under one screw | 1.0 + 0.8 | Split these |
| 8 | 5 | GPS-1 | 1 |   |
| 9 | blank |   |   |   |
| 10 | blank |   |   |   |
| 11 | blank |   |   |   |
| 12 | blank |   |   |   |

**Sheet: TOWER LINES**

| Lines on the 120 ft tower |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-1187   Antennas stay where they are. All four lines are replaced from the antenna to the new entry plate. Heights match the field sketch. |   |   |   |   |   |   |
| Line | Antenna | Attachment height above grade (ft) | As-found line | New line | Antenna end | At new entry plate (inside face) |
| 1 | VHF repeater antenna, omni, 6 dBd | 112 | 7/8 in foam | 7/8 in foam | N female at pigtail | Arrestor SA-1, N female both sides |
| 2 | SCADA master antenna, 900 MHz omni, 10 dBd | 96 | 7/8 in foam | 7/8 in foam | N female at pigtail | Arrestor SA-2, N female both sides |
| 3 | GPS antenna (timing) | 18 | 1/4 in, sun-cracked | 400-type low-loss coax | N female | Arrestor SA-3, N female both sides, passes 5 V DC |
| 4 | 5 GHz link outdoor unit to Dry Fork plant | 84 | Cat5e outdoor | Cat6 shielded, outdoor, gel filled | RJ45, outdoor unit has its own protector | Arrestor SA-4, shielded RJ45 both sides, PoE rated |

**Sheet: NOTES**

| Site notes, 11/05/2026, Bobby Wagner |   |
|---|---|
| Harpeth Signal Systems, Inc.   Job 26-1187   Sycamore Bend Utility District, radio room relocation |   |
| Subject | Note |
| Racks | Two new 4-post open racks, delivered 10/28, still on pallets in the new garage bay. 45 RU, 84 in high, 21 in wide, 30 in deep. Two 6 in wide vertical cable managers came with them. Rack is 118 lb empty, manager 22 lb. Rated 2,000 lb each. Four 5/8 in anchor holes per rack at 18 in (width) x 26-1/2 … |
| Rack ground bars | One 19 in copper bar per rack, 1 RU and 4 lb each, on the truck list. Tag them RGB-1 and RGB-2. |
| Ladder rack | 12 in wide cable ladder, 20 ft in 10 ft lengths, with wall angle, rack-top standoffs and a 90 degree flat bend. Ours to install. Nothing is hung in the new room yet. |
| New room: what is in | Entry plate, MGB, panelboard LP-R, wall HVAC unit, lights and two duplex receptacles are all installed as shown on A-2.1. Slab is 6 in on grade, sealed. I measured the room: 14-0 x 10-0 clear, matches A-2.1. |
| New room: grounding | Building contractor tied the MGB to the building ground ring with two #2 bare tinned solid and to the LP-R ground bus with #4. Exterior ground bar (EGB) is under the entry plate outside, tied to the same ring. Those are finished and tested. Everything from our equipment to the MGB is ours. |
| New room: door contact and thermostat | Both are in. Contractor left a 22 AWG pair from each coiled at the ceiling over the middle of the room, 15 ft of slack on each, tagged DOOR and HI TEMP. They land on ALM-1 inputs 4 and 5. |
| Network | Alice Fox (District IT) is giving us two house cables. FW-1 WAN goes to PP-1 port 1, which is the District fiber. SW-1 port 24 goes to PP-1 port 2, which is the dispatch console. She asked that the equipment stay on the same SW-1 port numbers as today because the port rules are already written. |
| AC | LP-R has two spare 20 A single poles, circuits 7 and 8. The electrician is holding them for us and needs to know what we want and where. |
| Reuse | Battery trays keep their own 125 A fuses. No jumpers or DC wire get reused, per IS-07. |
| Old shelter | Comes down in January. Tower crew takes the old lines off after we are up. |

## 26-1187\_tower\_field\_sketch.png

[Open the file](inputs/26-1187_tower_field_sketch.png) · picture, 227 KB

Picture, 1105 x 1430 pixels (227 KB).

## A-2.1\_radio\_room.dxf

[Open the file](inputs/A-2.1_radio_room.dxf) · CAD drawing (DXF), 105 KB

```
Drawing with 185 objects on the layers 0, Defpoints, A-WALL, A-WALL-PATT, A-DOOR, A-EQPM, E-POWR, E-GRND, A-DIMS, A-ANNO, A-TTLB, A-HIDN
Text in the drawing:
S
RADIO ROOM 114
CLG 9'-6" AFF
SLAB ON GRADE, SEALED
CORRIDOR 110
OFFICE 113
GARAGE BAY 2
EXTERIOR, TOWER SIDE
1
2
3
4
5
6
6
7
8
1
PLAN, RADIO ROOM 114
SCALE: 1/2" = 1'-0"
N
1
2
2
ELEVATION, NORTH WALL (INSIDE FACE)
SCALE: 1/4" = 1'-0"
KEYNOTES
1  FEED-LINE ENTRY PLATE, ALUMINUM, 16 x 16, FOUR 5 IN PORTS WITH BOOTS.
    CL 8'-6" AFF. PORTS NUMBERED 1-2 TOP, 3-4 BOTTOM, LEFT TO RIGHT FROM INSIDE.
2  MASTER GROUND BAR (MGB), COPPER, 1/4 x 4 x 24, INSULATED STANDOFFS.
    CL 6'-6" AFF. BONDED TO BUILDING RING AND TO LP-R.
3  PANELBOARD LP-R, SURFACE, 20 W x 5-3/4 D. TOP 6'-0" AFF.
4  WALL-MOUNT HVAC UNIT, 36 W x 9 D, BOTTOM 7'-6" AFF.
5  ICE BRIDGE TO TOWER, BY OWNER. 24'-0" FROM TOWER LEG TO ENTRY PLATE.
6  DUPLEX RECEPTACLE, 120 V, 18 IN AFF.
7  LIGHT SWITCH.
8  DOOR 114A, 3'-0" x 7'-0", SWINGS OUT. CONTACT BY SECURITY SUB.
FINISH FLOOR IS 6 IN ABOVE GRADE AT NORTH WALL.
PANELBOARD LP-R
120/208 V, 3 PH, 4 W, 100 A MLO, 12 CKT
CKT
LOAD
BKR
BKR
LOAD
CKT
1
LIGHTS, RM 114
20/1
20/1
RECEPTACLES
2
3
HVAC UNIT
30/2
20/1
DOOR ACCESS
4
5
HVAC UNIT
-
20/1
TOWER LIGHT
6
7
SPARE
20/1
20/1
SPARE
8
9
SPACE
-
-
SPACE
10
11
SPACE
-
-
SPACE
12
ELLIS CREEK ARCHITECTS
NASHVILLE, TENNESSEE
RECORD SET 10/09/2026
SYCAMORE BEND UTILITY DISTRICT
NEW OPERATIONS BUILDING
RADIO ROOM PLAN AND ELEVATION
A-2.1
PROJ. 2503
```

## A-2.1\_radio\_room.pdf

[Open the file](inputs/A-2.1_radio_room.pdf) · PDF, 228 KB

1 drawn or scanned page (228 KB).

## IS-07\_rev\_D\_installation\_standard.docx

[Open the file](inputs/IS-07_rev_D_installation_standard.docx) · Word document, 41 KB

IS-07 Rev D Effective 02/16/2026 Owner: Jean Franklin, Engineering Manager

#### 1 Scope

This standard covers radio, SCADA and network equipment we install or relocate in customer radio rooms with 13.8 VDC, negative ground power. Where it is stricter than the manufacturer or the code minimum, follow this standard. The National Electrical Code and the customer's building permit govern the AC work.

#### 2 Drawing set

A room installation or relocation goes out as one PDF, ANSI B (11 x 17) landscape, all text readable at full size (3/32 in minimum). The set is:

| **Sheet** | **Content**                                                                                                                                                                                                             |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| E-1       | Room plan to scale: racks, cable ladder, entry plate, ground bar, panelboard, clearances dimensioned, rack anchor locations dimensioned to finished walls. Line entry detail with port assignments. Tower line lengths. |
| E-2       | Rack elevations, front view, to scale, with RU numbers, equipment tags and blanks. Weight of each loaded rack.                                                                                                          |
| E-3       | Signal interconnect: RF, network, serial, audio and alarm, showing device ports and cable numbers.                                                                                                                      |
| E-4       | Power and grounding one-line: AC circuit, rectifier, batteries, DC panel positions, breaker sizes, wire sizes, all bonds to the MGB.                                                                                    |
| E-5       | Cable schedule covering every cable on E-1, E-3 and E-4, and general notes.                                                                                                                                             |

Drawing numbers are the job number and sheet, for example 26-0000-E1. The title block carries customer, site, sheet title, drawing number, scale, date, revision, drawn by and checked by. A set leaves the drafter at Rev A, "Issued for customer review", with the checker's initials open.

#### 3 Rack location and clearance

- 36 in clear in front of racks. 30 in clear behind racks. Measure from the rack frame to the nearest wall or fixed obstruction.

- At least one end of the row open 30 in or more as a walkway to the rear.

- 36 in deep by 30 in wide clear working space in front of every panelboard, floor to 6 ft 6 in.

- No rack under an HVAC unit, condensate line or water pipe. Keep the face of a wall HVAC unit 36 in clear.

- Bolt adjacent racks together with one 6 in vertical cable manager between them. The second manager goes on the outside of the RF rack.

- Anchor each rack to the slab at all four holes, 1/2 in wedge anchors, 2-3/4 in minimum embedment.

#### 4 Rack layout

- RU are numbered from the bottom. RU 1 is the lowest. Equipment is called out by the RU it occupies, for example RU 12-14.

- RF equipment goes in one rack, R1. Power, batteries and network equipment go in the other, R2. With two racks facing you, R1 is on the left.

- Batteries sit at the bottom of R2, rectifier directly above the batteries, DC panel above the rectifier.

- Leave 1 RU open directly above every unit marked V in the survey.

- The duplexer mounts next to its repeater, above or below, so the TX and RX jumpers stay at 4 ft or less. The open RU for the repeater vent may fall between them.

- Rack ground bar at RU 45 of each rack. Patch panel at the top of R2 below the ground bar.

- Reserved space is shown on the elevation as RESERVED with the purpose. All other open RU get blank panels, except vent spaces.

#### 5 Cable ladder and routing

- Bottom of ladder 7 ft 6 in AFF, supported at the wall and at each rack. Run the ladder from below the entry plate to a run along the racks.

- RF and ground on one side of the ladder, DC and network on the other. AC is in conduit and does not share the ladder.

- Minimum bend radius: 1/2 in superflexible 1-1/4 in, 7/8 in foam 10 in, 400-type 1 in, 240-type 3/4 in.

#### 6 Cable types

| **Use**                                               | **Cable**                                            |
|-------------------------------------------------------|------------------------------------------------------|
| Outside antenna line, transmit or 900 MHz, over 50 ft | 7/8 in foam                                          |
| Outside GPS line                                      | 400-type low-loss, outdoor jacket                    |
| Entry arrestor to radio or duplexer                   | 1/2 in superflexible                                 |
| Entry arrestor to GPS receiver                        | 240-type                                             |
| Repeater to duplexer                                  | RG-400 (double shield)                               |
| Outside PoE link                                      | Cat6 shielded, outdoor                               |
| Network, audio and PoE inside the room                | Cat6 shielded                                        |
| Serial RS-232                                         | Shielded 9-conductor, molded DB9                     |
| Alarm contacts                                        | 22 AWG shielded pair                                 |
| DC                                                    | Stranded copper, red and black, sized by section 8   |
| Ground                                                | Stranded copper, green insulated, sized by section 9 |

Jumpers and DC conductors are made or bought new on a relocation.

#### 7 Cable numbers and lengths

Each cable has one number, marked at both ends: RF, NET, SER, AUD, ALM, DC, AC or GND, then a two-digit number, such as RF-03. A red and black DC pair is one number. The cable schedule lists number, from (device and port), to (device and port), type, end connectors, and cut length.

- Inside cables: measure the route on the drawing, including the drop from the ladder, add 10 percent, and round up to the next whole foot.

- Outside lines: vertical drop from the antenna attachment to the bridge, plus bridge length to the entry plate, plus 10 ft for drip loop and ends, rounded up to the next 5 ft.

#### 8 DC power

- One load per breaker. Breaker is 125 percent of the maximum load, rounded up to the next size made for the panel.

- Branch wire: voltage drop 3 percent of 13.8 V or less at maximum load, figured on the round trip. \#12 minimum. Wire ampacity must be at least the breaker rating: \#12 20 A, \#10 30 A, \#8 50 A, \#6 65 A.

- Rectifier and battery feeders: 1/0 minimum, voltage drop 2 percent or less at rectifier rated output. Leads for parallel battery trays are cut to the same length.

- Each battery string or tray has its own fuse at the battery.

- Bond the DC negative bus to the MGB at one point only, at the DC panel.

Conductor resistance, stranded copper, ohms per 1,000 ft:

| **\#12** | **\#10** | **\#8** | **\#6** | **\#4** | **\#2** | **1/0** | **2/0** |
|----------|----------|---------|---------|---------|---------|---------|---------|
| 1.98     | 1.24     | 0.778   | 0.491   | 0.308   | 0.194   | 0.122   | 0.0967  |

AC for rectifiers: a dedicated circuit for each input cord, breaker 125 percent of nameplate input rounded up to a standard size, conductors per code, with a locking receptacle to match the cord cap. Mount the receptacle on the ladder or rack within reach of the cord.

#### 9 Grounding

| **From**                                              | **To**                          | **Conductor** |
|-------------------------------------------------------|---------------------------------|---------------|
| Rack ground bar, one per rack                         | MGB, separate run for each rack | \#2           |
| Each equipment chassis                                | Its rack ground bar             | \#6           |
| Entry plate and arrestors                             | MGB                             | \#2           |
| DC negative bus at the DC panel                       | MGB                             | \#2           |
| Cable ladder, with bonding jumpers across every joint | MGB                             | \#6           |

- Use two-hole compression lugs at the MGB and rack bars. No daisy chains between racks.

- Tower coax lines: ground kits at the antenna, at the bottom of the vertical run before the bend to the bridge, and outside the entry plate to the exterior ground bar. A line attached below 30 ft needs only the last two. Shielded Cat6 is grounded through its protectors and takes no kits.

#### Revision record

| **Rev** | **Date** | **Change**                                                       |
|---------|----------|------------------------------------------------------------------|
| B       | 05/2019  | Added shielded Cat6 for PoE links                                |
| C       | 08/2022  | One load per breaker                                             |
| D       | 02/2026  | Branch voltage drop changed from 5 to 3 percent. Sheet E-5 added |
