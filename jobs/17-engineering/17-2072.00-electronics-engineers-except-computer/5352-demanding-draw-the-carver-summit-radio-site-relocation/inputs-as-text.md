# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-05\_Smith\_train\_control\_at\_Carver.eml

[Open the file](inputs/2026-05-05_Smith_train_control_at_Carver.eml) · email, 1 KB

```
From: Dmitri Smith <dmitri.smith@gbprailroad.com>
To: Yuki Spencer <yuki.spencer@gbprailroad.com>
Cc: Nancy Wheeler <nancy.wheeler@gbprailroad.com>
Date: Tue, 05 May 2026 10:42:18 -0700
Subject: Train control at Carver Summit, room for 2027

Yuki,

Nancy says you are drawing up the Carver move. Two things from the train control side.

PT-1 and PT-2 cover opposite sides of the summit, so they are not spares for each other. Both have to come back up after the move, and both have to ride through a power failure like they do now. We had them drop off at Emigrant Hill last winter while the rest of the site was still running on battery, and I spent a week explaining it.

We plan to add a second pair of base radios at Carver in 2027, same model as PT-1 and PT-2, with a second filter panel like PF-1. Please leave me an empty rack for them, and two positions in the power bay so each radio has its own breaker. I would like to be able to roll them in and turn them on without anyone touching the plant or the batteries. The money is in my 2027 request. It goes to the capital committee in October.

If you can't do all of that, tell me what I do get so I can put the rest in the request.

Dmitri Smith
Manager, Train Control Networks
Great Basin & Pacific Railroad
```

## 2026-05-07\_Medina\_what\_we\_have\_and\_need.eml

[Open the file](inputs/2026-05-07_Medina_what_we_have_and_need.eml) · email, 2 KB

```
From: Pedro Medina <pedro.medina@medinacomm.com>
To: Yuki Spencer <yuki.spencer@gbprailroad.com>
Cc: Hassan Austin <hassan.austin@gbprailroad.com>, Nancy Wheeler <nancy.wheeler@gbprailroad.com>
Date: Thu, 07 May 2026 15:16:40 -0700
Subject: Carver Summit: material on hand and what we need on the drawings

Yuki,

We start at Carver on June 22. This is what is in our Auburn yard for the job:

 3  relay racks, 84 in., 45U, base 20.25 in. wide x 15 in. deep
 4  vertical cable managers, 6 in. wide
 1  DeltaVolt power bay with batteries (railroad furnished)
 1  DC-DC converter shelf with two modules, CV-1 and CV-2
 1  dual-feed fuse panel, FP-1, with a box of GMT fuses
 1  fiber panel FO-1 and one DSX panel DX-1
    No. 10, 8, 6, 4 and 2 DC cable, black, red and blue
    No. 6 and No. 2 green, No. 2 bare tinned, exothermic molds
    arrestors, port boots, ground kits, wedge anchors, blank panels

I still have to order breakers for the power bay and any new antenna line, so I need the breaker list and the exact line lengths off your drawings. Coax is three weeks and waveguide is four, so there is no second try before the start date.

My crew lead for this one is new to us and has never been on the hill. He will build from the sheets. If it is on the sheet it gets done that way, and if it isn't he will call me and I will call you.

After cutover is signed off my excavator goes straight to the old site. We take the building, the slab and all the copper in the ground around it, then backfill. One day, then the machine moves to another job.

Pedro Medina
Project Manager
Medina Communications Contractors
Auburn, California
```

## Carver\_Summit\_Equipment\_List.xlsx

[Open the file](inputs/Carver_Summit_Equipment_List.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| Carver Summit, MP 168.4: equipment in existing shelter. Asset system export April 22, 2026, field columns by H. Austin |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tag | Rack | Bottom U | Height, U | Description | Supply | Weight, lb | Breaker / source | Asset system status | Field remark |
| AL-1 | A | 44 | 1 | Site alarm remote (RTU) | -48 V | 4 | A-07 | In service |   |
| MW-1 | A | 37 | 6 | 6 GHz microwave radio, 1+1 hot standby, with branching unit | -48 V | 98 | A-01, B-01 | In service | Waveguide enters from above |
| DX-0 | A | 34 | 3 | DSX-1 panel | none | 12 |   | In service | Old wire-wrap type, replaced by DX-1 |
| MX-1 | A | 29 | 4 | Packet/TDM multiplexer | -48 V | 42 | A-02, B-02 | In service |   |
| CB-1 | A | 22 | 6 | D4 channel bank | -48 V | 55 | A-05 | In service | Powered, lamps lit |
| FO-0 | A | 20 | 1 | Fiber patch panel | none | 5 |   | In service | Replaced by FO-1 |
| VB-1 | A | 9 | 2 | 4-wire voice bridge | -48 V | 14 | A-08 | Spare | Tag on front reads SPARE. Powered |
| VH-1 | B | 36 | 5 | VHF base station, road channel | 13.8 V | 52 | 12V-1 | In service |   |
| VH-2 | B | 30 | 5 | VHF base station, maintenance-of-way channel | 13.8 V | 52 | 12V-2 | In service |   |
| CF-1 | B | 18 | 9 | VHF duplexer and cavity filter assembly | none | 92 |   | In service | Do not retune |
| PG-1 | B | 10 | 4 | Paging transmitter, 152 MHz | 13.8 V | 44 | 12V-3 | In service | Breaker found off |
| PT-1 | C | 38 | 5 | 220 MHz train control base radio | -48 V | 61 | A-03 | In service |   |
| PT-2 | C | 32 | 5 | 220 MHz train control base radio | -48 V | 61 | B-03 | In service |   |
| PF-1 | C | 27 | 4 | 220 MHz filter and antenna switch panel | none | 24 |   | In service |   |
| GP-1 | C | 26 | 1 | GPS splitter, powered from PT-1 | none | 3 |   | In service | Velcroed to rack upright, takes no rack units in the new bay |
| RT-1 | C | 22 | 2 | IP/MPLS router | -48 V | 36 | A-04, B-04 | In service |   |
| SW-1 | C | 20 | 1 | Managed Ethernet switch | -48 V | 11 | A-06, B-06 | In service |   |
| GW-1 | C | 18 | 1 | Dispatch voice gateway | -48 V | 7 | A-09 | In service |   |
| WF-1 | D | 40 | 2 | Yard Wi-Fi controller and access point power shelf | -48 V | 24 | A-10 | In service | Summit siding locomotive data offload |
| NV-1 | D | 36 | 2 | Video recorder and camera PoE unit | 120 V AC | 31 | IV-1 | In service |   |
| IV-1 | D | 32 | 3 | Inverter, 1 kW | -48 V | 38 | A-11 | In service |   |
| DH-1 | D | 27 | 3 | Waveguide dehydrator | 120 V AC | 29 | Wall receptacle | In service |   |
| RP-1 | D | 20 | 6 | -48 V rectifier shelf, 50 A, and breaker panel | 240 V AC | 140 | Old panel 5/7 | In service | Replaced by new power bay |
| RP-2 | D | 14 | 4 | 13.8 V rectifier and breaker panel, negative ground | 240 V AC | 85 | Old panel 9/11 | In service | Replaced by CV-1 and CV-2 |
| BT-1 | Floor |   |   | Battery string, -48 V, 2016 |   | 1180 |   | In service | Two jars swollen |
| BT-2 | Floor |   |   | Battery string, 12 V, 2017 |   | 410 |   | In service |   |
| Equipment depth and input data are in the manufacturers' extracts. |   |   |   |   |   |   |   |   |   |

**Sheet: DC readings**

| 24-hour average input current, clamp logger, April 20 to 21, 2026. Plant at -54.2 V |   |   |   |
|---|---|---|---|
| Breaker | Tag | Feed | Average, A |
| A-01 | MW-1 | A | 2.6 |
| B-01 | MW-1 | B | 2.5 |
| A-02 | MX-1 | A | 1.6 |
| B-02 | MX-1 | B | 1.4 |
| A-03 | PT-1 |   | 3.6 |
| B-03 | PT-2 |   | 3.6 |
| A-04 | RT-1 | A | 1.2 |
| B-04 | RT-1 | B | 1.1 |
| A-05 | CB-1 |   | 1.6 |
| A-06 | SW-1 | A | 0.6 |
| B-06 | SW-1 | B | 0.5 |
| A-07 | AL-1 |   | 0.3 |
| A-08 | VB-1 |   | 0.6 |
| A-09 | GW-1 |   | 0.55 |
| A-10 | WF-1 |   | 4.1 |
| A-11 | IV-1 |   | 5.2 |
| Sum of the readings above: 31.05 A. Plant shunt over the same 24 hours: 31.1 A. |   |   |   |
| 13.8 V plant: readings not logged. Use the radio data sheet currents with the transmit time below. |   |   |   |
| Transmit time, share of 24 hours, from the dispatch voice recorder for April 2026: |   |   |   |
| VH-1 road channel: 20 percent |   |   |   |
| VH-2 maintenance-of-way channel: 10 percent |   |   |   |
| PG-1 paging: none |   |   |   |

**Sheet: Circuits**

| Circuits terminating at Carver Summit. Circuit database, April 27, 2026 |   |   |   |   |
|---|---|---|---|---|
| Circuit | Service | Equipment | Status | Disconnected |
| GBP-MW-0412 | 6 GHz path, Carver Summit to Emigrant Hill | MW-1 | Active |   |
| GBP-ET-1180 | Ring transport, east side | MX-1 | Active |   |
| GBP-ET-1181 | Ring transport, west side (fiber) | MX-1 | Active |   |
| GBP-IP-2207 | Train control backhaul, primary | RT-1 | Active |   |
| GBP-IP-2208 | Train control backhaul, alternate | RT-1 | Active |   |
| PTC-B-0168A | 220 MHz train control base, sector east | PT-1 | Active |   |
| PTC-B-0168B | 220 MHz train control base, sector west | PT-2 | Active |   |
| DS-RD-31 | Road channel dispatch audio, Desk 31 | GW-1 / VH-1 | Active |   |
| DS-MW-08 | Maintenance-of-way channel audio | GW-1 / VH-2 | Active |   |
| GBP-VG-0933 | Tunnel 31 emergency telephones, east portal, 4-wire | VB-1 | Active |   |
| GBP-VG-0934 | Tunnel 31 emergency telephones, west portal, 4-wire | VB-1 | Active |   |
| GBP-VG-0841 | Hot box detector MP 161.2 data, 4-wire | CB-1 | Disconnected | 2022-11-09 |
| GBP-VG-0842 | Hot box detector MP 176.8 data, 4-wire | CB-1 | Disconnected | 2022-11-09 |
| GBP-VG-0843 | Signal maintainer phone, Summit siding | CB-1 | Disconnected | 2023-02-14 |
| GBP-VG-0844 | Section house phone | CB-1 | Disconnected | 2023-02-14 |
| GBP-VG-0845 | Code line, east | CB-1 | Disconnected | 2021-08-30 |
| GBP-VG-0846 | Code line, west | CB-1 | Disconnected | 2021-08-30 |
| GBP-VG-0847 | Yard office tie line | CB-1 | Disconnected | 2023-06-01 |
| GBP-PG-0007 | Crew paging, 152 MHz | PG-1 | Disconnected | 2021-03-31 |
| GBP-AL-0168 | Site alarms to network operations | AL-1 | Active |   |
| GBP-WF-0052 | Summit siding Wi-Fi, locomotive data offload | WF-1 | Active |   |
| GBP-VD-0052 | Site cameras, 4 | NV-1 | Active |   |
| GBP-LN-0168 | Site local network | SW-1 | Active |   |

## Carver\_Summit\_Site\_Survey\_2026-04-21.docx

[Open the file](inputs/Carver_Summit_Site_Survey_2026-04-21.docx) · Word document, 102 KB

#### Carver Summit site survey

MP 168.4, Sierra Subdivision  
Visited April 20 and 21, 2026  
Hassan Austin, Telecom Field Supervisor, with two from the Auburn crew

##### New shelter as set

Set on its pad April 14, level, anchored, doors and HVAC working. The door faces north to the access road. The entry plate end faces east, looking straight at the tower. I checked the inside against the Feather River drawing with a tape:

| Item                                             | Drawing         | Measured        |
|--------------------------------------------------|-----------------|-----------------|
| Inside length, entry plate wall to HVAC wall     | 11'-6"          | 11'-6"          |
| Inside width, door wall to rear wall             | 7'-10"          | 7'-10"          |
| Ceiling                                          | 9'-0"           | 9'-0"           |
| Door opening, from entry plate wall              | 8'-2" to 11'-2" | 8'-2" to 11'-2" |
| Panel LP, entry plate wall to near edge of panel | 3'-4"           | 5'-2"           |
| Panel LP, depth off rear wall                    | 5 3/4"          | 5 3/4"          |
| Entry plate center, above floor                  | 8'-2"           | 8'-2"           |
| Main ground bar center, above floor              | 86"             | 86"             |
| HVAC grilles                                     | both units      | as drawn        |

Nothing on the floor yet. The ladder sections are leaning in the corner.

##### Power

The utility set a new meter pedestal south of the shelter with a 100 A main disconnect in it and a ground rod at its foot. The electrician pulled four wires from there to LP: two hots, a white and a green, No. 1 copper, 62 ft of conduit. He landed all four in LP and left the panel otherwise the way it came from Feather River. Voltage at LP 121/242. HVAC, lights and receptacles are on and working. Spaces 9 through 20 are open.

##### Grounding

The site contractor put in the new shelter ring in April: No. 2 bare tinned, four rods, two tails up to the main ground bar. It is not tied to anything outside the shelter. By itself it measures 11 ohms. The rock is close to the surface up there.

The tower has its own ring. The only tie I could find from it runs to the northwest corner of the old shelter ring, and the old service rod is on that ring as well. Tower ring and old shelter ring together measure 3.2 ohms. Closest point between the tower ring and the new shelter ring is about 25 ft, along the line of the new ice bridge, soft digging.

##### Tower and lines

The new ice bridge is up: 33'-0" from the tower leg to the face of the new entry plate, 9'-0" above grade. The old bridge was 14 ft. I read the footage marks off every jacket and they are in the line records file. All lines come off the same tower leg. The three kits at the top, bottom and old plate on each line are fine but stay with the old jackets, so count on new ground kits at the new plate.

The GPS antenna for the train control radios is on the roof of the old shelter, not on the tower. Its bracket fits the last bridge post beside the new entry plate, and there is open sky there.

##### Old shelter

Four racks, A to D, listed in the equipment workbook. Batteries are on the floor along the back wall. Roof leaks over Rack D. The old shelter stays in service until we cut over. Everything I could see powered is in the DC readings tab.

Sketch, not to scale:

(picture)

## Concept\_Layout\_2024-10-09.png

[Open the file](inputs/Concept_Layout_2024-10-09.png) · picture, 61 KB

Picture, 1430 x 1040 pixels (61 KB).

## DC\_Power\_Bay\_PB48-120\_Data.pdf

[Open the file](inputs/DC_Power_Bay_PB48-120_Data.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DeltaVolt Power Systems   |   PB-48/120 order data sheet   |   PO 4500718832
Page 1
DeltaVolt PB-48/120 Power Bay
Order data sheet DV-PB48-120-S4, configuration as shipped on GB&P purchase order 4500718832, ship date
April 3, 2026, serial 26-0417
1. Description
Factory-assembled seismic power bay: rectifier shelf, controller, two-bus distribution panel and two strings of
front-terminal batteries in one welded frame. The bay is shipped with batteries separately crated. All access is
from the front.
Item
As shipped
Frame
24 in. wide x 25 in. deep x 84 in. high
Weight with batteries
1,390 lb
Output
-48 V nominal, float set at -54.2 V
Rectifiers
Three 2,000 W modules, 240 V AC. Two 20 A, 2-pole branch circuits
Batteries
Two strings, each four 12 V front-terminal VRLA blocks (24 cells per string), model FT190
Space for batteries
Two trays, both filled. A third string needs the side cabinet BC-1 (24 in. x 25 in. footprint), not
ordered
Breakers available
5, 10, 15, 20, 25, 30, 40, 50, 60 A plug-in, any position. Breakers to suit the job are supplied
against the customer's schedule
Terminals
Breaker studs and return bus at 72 in. above floor, front. Studs accept No. 14 to No. 2
2. Distribution panel
The panel has sixteen breaker positions on two buses. Breakers are in the -48 V side. Return conductors land
on the common return bus.
Bus
Positions
Disconnect
P, row A
P1 to P5
Low voltage disconnect LVD-P
P, row B
P6 to P10
Low voltage disconnect LVD-P
N
N1 to N6
Timer disconnect TD-N, and LVD-P
Rows A and B of bus P are separate bus bars fed through separate links from the battery bus.
The return bus is mounted on insulators. It is shipped with no connection to the frame or to ground; this is done
on site to the customer's practice. Two spare 3/8 in. holes are provided.
3. Controller settings
Setting
Choices
Factory setting
LVD-P, volts at the battery terminals
42.0, 43.2, 44.4, 45.6
42.0
LVD-P reconnect
48.0 to 53.0
51.0
TD-N, minutes after loss of AC
Off (never opens on time), 15, 30, 60, 120, 240
Off
Float, volts
52.0 to 56.0
54.2
Alarm contacts
AC fail, rectifier fail, LVD-P open, TD-N open, breaker
trip, battery temperature
All enabled
Voltage lost between the battery terminals and the breaker studs, loop, with the bay at full rated load: 0.25 V.

--- page 2 of 2 ---
DeltaVolt Power Systems   |   PB-48/120 order data sheet   |   PO 4500718832
Page 2
4. FT190 battery, constant power discharge
Watts per cell to the end voltage shown, 77 degrees F, new battery. One string is 24 cells in series.
End voltage, V per
cell
1 h
2 h
3 h
4 h
5 h
6 h
7 h
8 h
10 h
12 h
1.75
214
131
96.0
76.5
64.0
55.1
48.6
43.4
36.1
30.9
1.80
201
125
92.5
73.6
61.4
52.6
46.2
41.2
34.2
29.3
1.85
181
114
85.0
68.3
57.1
48.9
43.1
38.5
32.0
27.4
1.90
152
98.0
74.0
60.0
50.2
43.1
38.0
34.0
28.3
24.3
Nominal capacity 190 Ah at the 10-hour rate to 1.80 V per cell. Block weight 124 lb. Straight-line interpolation
between hours is acceptable.
5. Receiving and setting
Set the empty frame, anchor it, then load batteries, lower tray first. Do not close the battery breakers until the
controller has been programmed. Front working clearance and ventilation are the installer's responsibility.
```

## Equipment\_Data\_Extracts.pdf

[Open the file](inputs/Equipment_Data_Extracts.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
GB&P Telecommunications Engineering   |   Carver Summit MP 168.4   |   Equipment data extracts
Page 1
Equipment Data Extracts
Carver Summit, MP 168.4. Pulled from the manufacturers' installation manuals on file in Telecommunications
Engineering. Compiled by V. Wood, April 28, 2026. Tags match the site equipment list.
1. Equipment on -48 V
Tag
Equipment
Input range (V
DC,
magnitude)
Max input, W
Inputs
Depth,
in.
Height
MW-1
6 GHz microwave radio, 1+1
hot standby, with branching
unit
40.5 to 60
370
2 (A, B), OR-ed
inside
12.0
6U
MX-1
Packet/TDM multiplexer
40 to 60
240
2 (A, B), OR-ed
inside
11.0
4U
RT-1
IP/MPLS router
40 to 72
200
2 (A, B),
hot-swap
supplies
15.5
2U
SW-1
Managed Ethernet switch
40 to 60
100
2 (A, B), OR-ed
inside
13.0
1U
GW-1
Dispatch voice gateway
40 to 60
35
1
10.0
1U
VB-1
4-wire voice bridge
42 to 56
36
1
11.0
2U
AL-1
Site alarm remote (RTU)
20 to 60
18
1
9.0
1U
PT-1,
PT-2
220 MHz train control base
radio, each
43.5 to 57
550 (transmit,
full power)
1 each
21.0
5U each
CV-1,
CV-2
DC-DC converter, 48 V to 13.8
V, 60 A, each, new, contractor
furnished. Two modules in one
shelf, outputs paralleled
42 to 60
950 each
1 per module
15.0
2U shelf
IV-1
Inverter, 1 kW, 120 V AC out,
with bypass switch
42 to 60
1,140
1
17.5
3U
WF-1
Yard Wi-Fi controller and
access point power shelf
42 to 57
260
1
18.0
2U
CB-1
D4 channel bank
42 to 56
105
1
12.0
6U
2. Equipment on 13.8 V
Tag
Equipment
Supply
Current
Depth
, in.
Height
VH-1
VHF base station, road channel, 100 W
12.5 to 15.5 V
25 A transmit, 1.2 A
receive
17.5
5U
VH-2
VHF base station, maintenance-of-way
channel, 100 W
12.5 to 15.5 V
25 A transmit, 1.2 A
receive
17.5
5U
PG-1
Paging transmitter, 152 MHz
12 to 15 V
14 A transmit
16.0
4U

--- page 2 of 2 ---
GB&P Telecommunications Engineering   |   Carver Summit MP 168.4   |   Equipment data extracts
Page 2
3. Equipment with no DC input
Tag
Equipment
Notes
Depth,
in.
Height
CF-1
VHF duplexer and cavity filter assembly
Two sets on one panel, one per VHF station
14.0
9U
PF-1
220 MHz filter and antenna switch panel
Serves PT-1 and PT-2
14.0
4U
DH-1
Waveguide dehydrator, 3 psi, 120 V AC,
1.5 A
Membrane type. Waveguide holds pressure
for about 36 hours after power loss
14.0
3U
NV-1
Video recorder and camera PoE unit,
120 V AC
Plugs into IV-1
24.0
2U
FO-1 / DX-1
Fiber patch panel / DSX-1
cross-connect
New, contractor furnished
9.0
1U / 2U
FP-1
Dual-feed fuse panel
New, contractor furnished. See 4.5
7.5
1U
4. Installation notes from the manuals
4.1  PT-1, PT-2. Leave 1U open above and below each radio. Adjacent radios may share the open space. The
transmitter shuts down below 43.5 V at its input terminals and restarts at 47 V after a 4-minute boot.
PF-1 is mounted in the same rack as the radios it serves; the harness is 5 ft.
4.2  VH-1, VH-2. Leave 1U open above each station. The chassis is common to supply negative. CF-1 is
mounted in the same rack as the stations; the harness is factory cut to 4 ft and phase matched.
4.3  CV-1, CV-2. Input and output are isolated from each other and from the chassis to 500 V. Either output
pole may be grounded. The modules share load when both are running, and either module alone can
carry the full 60 A shelf rating. Efficiency is 87 percent. The shelf has four 40 A output breakers.
4.4  MX-1, RT-1, SW-1, GW-1, VB-1, AL-1, MW-1, PT-1, PT-2, WF-1, IV-1. Power inputs are isolated from the
chassis. Chassis ground stud at rear, No. 6 lug.
4.5  FP-1. Two independent sides, A and B, 10 GMT positions per side, 60 A maximum per side. Bus bar and
return bar isolated from the chassis. GMT fuse sizes on hand: 0.5, 1, 1-1/3, 2, 3, 5, 7.5, 10 and 15 A.
4.6  MW-1. Waveguide flange on top of the branching unit, CPR137G. A 24 in. flexible waveguide section is in
the relocation kit. Elliptical waveguide for 6 GHz, minimum bend radius: 7 in. E plane and 20 in. H plane
for a single bend; 10 in. and 29 in. for repeated bends.
4.7  Coaxial line. Minimum bend radius, repeated bends: 10 in. for 7/8 in. cable, 15 in. for 1-1/4 in. cable, 5 in.
for 1/2 in. cable.
```

## GBP\_Border\_11x17.dxf

[Open the file](inputs/GBP_Border_11x17.dxf) · CAD drawing (DXF), 42 KB

```
Drawing with 1 objects on the layers 0, Defpoints, BORDER, TITLE-TEXT
Text in the drawing:
```

## Shelter\_FRS-2471\_RevB.pdf

[Open the file](inputs/Shelter_FRS-2471_RevB.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
FEATHER RIVER SHELTERS
Marysville, California
FLOOR PLAN, 12'-2" x 8'-6" SHELTER
DWG FRS-2471   Job 26-118   GB&P RR
REV B  02/19/26
SHEET 1 OF 2
Scale: 3/4" = 1'-0"
DOOR 36" x 84"
SWINGS OUT
LP
3'-4"
20"
HVAC-1
HVAC-2
ENTRY PLATE, TWELVE 4" PORTS
MGB BELOW PLATE (INSIDE)
SUPPLY AND RETURN GRILLES, TYP 2
EQUIPMENT AREA
BAYS BY OWNER
11'-6" INSIDE
7'-10" INSIDE
22"
3'-0"
8'-2"
4"
ENTRY PLATE WALL (LEFT)   DOOR WALL (BOTTOM)   HVAC WALL (RIGHT)   REAR WALL (TOP)
Orientation on the pad is by owner. No compass direction is implied by this drawing.
NOTES
1. Floor: 5" reinforced concrete slab, 4,000 psi, rated 250 psf.
    No conduit or heating in slab.
2. Floor surface is 1'-0" above finished grade.
3. Walls: 4" insulated precast. Inside faces finished
    with 3/4" painted plywood.
4. Ceiling 9'-0" above floor. Roof rated 60 psf snow.
5. Cable ladder, 12" wide, shipped loose, 24 ft total.
    Owner locates.
6. LP: 100 A main breaker, 120/240 V, 1-phase, 3-wire,
    20 circuits, 20" W x 32" H x 5 3/4" D, surface mounted,
    center 4'-6" above floor. Hinged door 20" wide. Listed for
    use as service equipment. Neutral bonding strap installed.
7. MGB: 1/4" x 4" x 20" copper on insulators, 30 holes.
8. Shelter ring: No. 2 bare tinned copper, four rods, by
    Owner's site contractor. Two tails to MGB.
9. Two wall-mount HVAC units, 24,000 BTU/h each, lead/lag.
10. Weight 31,500 lb.
PANEL LP AS SHIPPED
CKT
LOAD
BKR
1, 3
HVAC-1
40 A 2P
2, 4
HVAC-2
40 A 2P
5
Lights, inside and outside
20 A
6
Receptacles, rear wall
20 A
7
Receptacles, door wall
20 A
8
Smoke and entry alarm
15 A
9 to 20
Spaces

--- page 2 of 2 ---
FEATHER RIVER SHELTERS
Marysville, California
INSIDE WALL ELEVATIONS
DWG FRS-2471   Job 26-118   GB&P RR
REV B  02/19/26
SHEET 2 OF 2
Scale: 1/2" = 1'-0"
ENTRY PLATE WALL, FROM INSIDE
7'-10"
A
B
C
1
1
1
2
2
2
3
3
3
4
4
4
MGB C/L 86" AFF
PLATE C/L 8'-2"
DOOR WALL
REAR WALL
9'-0" CEILING
REAR WALL, FROM INSIDE
11'-6"
LP
3'-4"
20"
54"
RECEPTACLE, TYP
ENTRY WALL
HVAC WALL
HVAC WALL, FROM INSIDE
7'-10"
SUPPLY
RETURN
HVAC-2
SUPPLY
RETURN
HVAC-1
DOOR WALL, FROM INSIDE
11'-6"
DOOR
LIGHT SWITCH, THERMOSTAT
HVAC WALL SIDE AT LEFT
ENTRY WALL
Elevations are drawn as seen standing in the
shelter facing the wall.
```

## TS-410\_Shelter\_Installations\_Rev6.pdf

[Open the file](inputs/TS-410_Shelter_Installations_Rev6.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Great Basin & Pacific Railroad   |   TS-410 Rev 6   |   Communications Shelter Installations
Page 1
Communications Shelter Installations
Telecommunications Standard TS-410, Revision 6, effective January 12, 2026
Owner: Telecommunications Engineering, Sacramento. Replaces Revision 5 (March 2021). Revision 6 adopts
the 2025 California Electrical Code for California sites, adds the two load classes in Section 5, and shortens the
cable stock list.
1. Scope
1.1  This standard covers the fit-out of railroad communications shelters and the relocation of equipment into
them: floor layout, equipment bays, DC distribution, grounding, antenna feedlines, and the drawings that
describe the work.
1.2  Shelters in California are built to the current California Electrical Code (CEC). The railroad does not use
the CEC Article 90 exclusion for railway communications installations.
1.3  Tower structures, foundations, antenna mounts and FCC licensing are covered by TS-420 and TS-431 and
are not part of a shelter drawing set. Antennas that stay where they are need no license action.
2. Drawings
2.1  Drawings are issued on 11 x 17 in. sheets in the department border. Every sheet carries the site name,
milepost, sheet title, drawing number, revision, scale and date. First issue to a contractor is Revision 0.
2.2  Floor plans are drawn at 1/2 in. = 1 ft or larger and show a north arrow. Bay elevations are drawn at 1 in. =
1 ft or larger with rack units marked. One-line, grounding and schedule sheets may be not to scale and
shall say so. Lettering is at least 0.08 in. high on the printed sheet.
2.3  Drawings distinguish equipment that is new, relocated, future, and existing to be left in place. A legend on
the sheet or on the first sheet of the set explains how.
2.4  The contractor works from the drawings only. He is not given this standard, survey notes or manufacturers'
data. Anything he needs from them goes on a sheet.
2.5  The "Approved" block is signed by the Manager, Telecommunications Engineering, and is left blank by the
engineer.
3. Floor layout
3.1  Bays stand in a single line with fronts aligned and facing the door wall. Bays are numbered from the entry
plate wall, starting at Bay 1.
3.2  Clearances inside the shelter:
Location
Minimum
Front aisle, bay fronts to door wall
36 in. clear
Rear aisle, rearmost point of any bay or its equipment to rear wall
30 in. clear
End of the line to a side wall
3 in.
In front of HVAC return and supply grilles
30 in. clear, full width of the wall
Between two relay racks (vertical cable manager)
6 in.
Between the DC power bay and a relay rack
3 in.
Electrical panels
Working space as required by the CEC
3.3  Every bay is bolted to the slab at four points with the 1/2 in. x 5 1/2 in. wedge anchors furnished by the
contractor, minimum 3 1/4 in. embedment, and is braced at the top to the cable ladder. Torque to the
anchor maker's value.

--- page 2 of 3 ---
Great Basin & Pacific Railroad   |   TS-410 Rev 6   |   Communications Shelter Installations
Page 2
3.4  Cable ladder runs at 7 ft 6 in. above finished floor, 12 in. wide, along the full line of bays and to the entry
plate. Feedlines and DC cables run on opposite sides of the ladder.
4. Equipment bays
4.1  Relay racks are 84 in. high with 45 rack units (U), numbered from the bottom. U1 and U2 are left open for
access to the anchors and U45 is taken by the rack ground bar. U3 through U44 are available for
equipment.
4.2  The front mounting face is flush with the front of the base. Equipment depth is measured from the
mounting face to the back of its connectors.
4.3  Heavy items go low in the bay. No relay rack is loaded above 600 lb.
4.4  Unused openings are closed with blank panels except where a manufacturer calls for open space.
5. DC power
5.1  New shelters have one -48 V plant. Equipment that needs 13.8 V is fed through DC-DC converters.
5.2  Loads are in two classes. Class 1 is train control, train dispatch, roadway worker and emergency voice,
and the transport, power conversion and alarm equipment that carries or supervises them. Class 2 is
everything else.
5.3  Class 1 load is supported for 8 hours after loss of AC power. Class 2 load has no minimum reserve, but is
carried for as long as the Class 1 reserve allows.
5.4  Battery reserve is figured on the 24-hour average load, at end of battery life and at 60 degrees F. Multiply
the load by 1.25 for aging and by 1.11 for temperature before entering the manufacturer's table. Future
load is not included unless it is funded.
5.5  Breakers and fuses are rated at not less than 125 percent of the maximum input current of the load, at the
next standard size. Converters and inverters are taken at their maximum rated input, not at the present
load.
5.6  DC cable is sized so that the voltage lost in the loop from the plant breaker to the equipment terminals, or
to the fuse panel that serves the equipment, is not more than 0.50 V at maximum input current. The
same limit applies to 13.8 V cable from the converter shelf to the radio.
5.7  Cable lengths are taken along the route: from the plant or panel terminal up to the ladder, along the ladder,
and down to the equipment terminal, plus 2 ft at each end for make-up.
5.8  Stock DC cable is flexible copper, RHH/RHW-2. Nothing smaller than No. 10 is used between the plant
and a bay.
AWG
DC resistance, ohms per 1,000 ft
Largest breaker
10
1.24
30 A
8
0.778
40 A
6
0.491
55 A
4
0.308
70 A
2
0.194
95 A
5.9  Each breaker position is labeled with the equipment tag, feed letter and breaker size. Positions held for
future use are labeled "RESERVED" with the purpose.

--- page 3 of 3 ---
Great Basin & Pacific Railroad   |   TS-410 Rev 6   |   Communications Shelter Installations
Page 3
6. Grounding
6.1  Each shelter has one main ground bar (MGB), on the inside of the entry plate wall below the plate. Coaxial
arrestors are mounted on the entry plate. Conductor sizes:
Conductor
Size and type
Buried conductors
No. 2 bare tinned solid copper, 30 in. deep, exothermic welds
MGB to shelter ring
Two, No. 2 bare tinned solid copper, in PVC sleeve through the wall
DC plant ground
No. 2 green insulated stranded
Bay frames and power bay frame
No. 6 green insulated stranded, two-hole lugs
Entry plate, cable ladder, HVAC frames, door
frame
No. 6 green insulated stranded
Feedline ground kits
Maker's kit at the antenna, at the foot of the vertical run, and outside the
entry plate
6.2  Inside bends in ground conductors have a radius of 8 in. or more and run toward the ground bar.
6.3  Measured resistance of the completed ground system is 5 ohms or less by the fall-of-potential method.
7. Antenna feedlines
7.1  A feedline is one continuous length from the antenna to its arrestor, or to the radio in the case of
waveguide. Splices are not used.
7.2  An existing line is reused when it is long enough for the new route and has no damage on record.
Otherwise it is replaced with the same type and size.
7.3  Length needed is the sum of: antenna connector height less bridge height; 2 ft at the antenna; the bridge
run to the entry plate; 3 ft for the drip loop; and 2 ft inside to the arrestor. Waveguide has no arrestor; in
place of the last 2 ft, add the inside route from the entry plate to the radio flange.
7.4  Each line has its own 4 in. boot in the entry plate. Ports are lettered by row from the top and numbered
from the left as seen from inside the shelter (A1 to C4). Unused ports are capped.
7.5  Every line is tagged at the antenna, at the entry plate inside and outside, and at the radio or arrestor.
```

## antenna\_line\_records.csv

[Open the file](inputs/antenna_line_records.csv) · CSV table, 1 KB

| line | type | size | service | antenna | antenna\_connector\_height\_ft\_agl | year\_installed | jacket\_ft\_mark\_at\_antenna | jacket\_ft\_mark\_at\_old\_entry\_plate | jacket\_ft\_mark\_at\_inside\_end | condition | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W1 | elliptical waveguide | 6 GHz | Microwave to Emigrant Hill | 6 ft dish | 68 | 2018 | 312 | 232 | 218 | good, holds 3 psi | runs across ceiling to MW-1 |
| C1 | foam coax | 7/8 in | VHF road channel | DB-4 | 84 | 2015 | 1406 | 1310 | 1285 | good | extra coiled on ceiling hooks |
| C2 | foam coax | 7/8 in | VHF maintenance of way | DB-2 | 60 | 2015 | 884 | 812 | 796 | good | extra coiled on ceiling hooks |
| C3 | foam coax | 1-1/4 in | 220 MHz train control, PT-1 | PTC-E | 96 | 2014 | 2215 | 2107 | 2084 | good | extra coiled on ceiling hooks |
| C4 | foam coax | 1-1/4 in | 220 MHz train control, PT-2 | PTC-W | 96 | 2014 | 640 | 533 | 521 | good | extra coiled on ceiling hooks |
| C5 | foam coax | 7/8 in | Crew paging 152 MHz | DB-1 | 72 | 2009 | 1977 | 1893 | 1886 | jacket cracked at 30 ft level | circuit GBP-PG-0007 |
| C6 | foam coax | 1/2 in | GPS for PT-1 and PT-2 | GPS-1 | roof | 2014 | 22 | 6 | 0 | good | antenna on old shelter roof bracket |
