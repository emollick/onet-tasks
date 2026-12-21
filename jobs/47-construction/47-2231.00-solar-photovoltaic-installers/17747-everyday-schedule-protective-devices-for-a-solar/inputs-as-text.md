# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2618\_Circuits\_and\_Survey.xlsx

[Open the file](inputs/2618_Circuits_and_Survey.xlsx) · Excel workbook, 13 KB

**Sheet: Job**

| JOB 2618 - BRIDESBURG LINEN SUPPLY - INVERTER REPOWER |   |
|---|---|
| Site | 4460 Almond Street, Philadelphia, PA 19137 |
| Customer contact | Gary Mensah, plant manager |
| Building | One-story masonry laundry plant, main roof and lower annex roof, both low-slope membrane. Non-dwelling. |
| Original system | Installed 2012 by others: 294 modules, three roof combiners, one 75 kW central inverter (INV-0) in the electrical room. INV-0 failed in the storm of 19 June 2025 and has been off since. Maker out of business. |
| What we are doing | Keep modules and ballasted racking. Remove INV-0 and its DC gear. Install three 20 kW string inverters on the roof, new AC panel on the roof, new AC feeder to the existing supply-side connection at the main switchboard. |
| Modules | Helmond HP245-60P (2012), 245 W. Voc 37.5 V, Isc 8.72 A, Vmp 30.3 V, Imp 8.09 A, Voc temp. coefficient -0.32 %/C. Max series fuse 15 A. Max system voltage 600 V. Type 2 fire class. |
| Array | 21 strings of 14 = 294 modules, 72.0 kW DC |
| Inverters | 3 x Kestrin KT20-208, 20 kW, 208Y/120 V, 3 ph 4 wire. 60 kW AC total. Functionally grounded, non-isolated. |
| Design low temperature | -13 C |
| Rapid shutdown | Module-level receivers, one per two modules, on order (D. Ortiz). Transmitters are inside the inverters and drop out when the inverter loses AC. All modules get lifted off their clamps to fit the receivers. |
| Service | 800 A, 208Y/120 V, 3 ph 4 wire, one main switch. PECO secondary. |
| Code | 2020 NEC |
| Drawings | E-1 one-line rev B, E-2 equipment plan rev B (PDF and DXF) |
| Job status | Circuits and routes settled 7 July 2026 (D. Ortiz). Protection schedule open. |

**Sheet: Circuits**

| Circuit list - Job 2618 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D. Ortiz, 7 July 2026. DC max current = 1.25 x Isc per string. AC max current = inverter nameplate continuous output. Conductor ampacity checked for rooftop temperature, conduit fill and 75 C terminations. |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | From / to | Circuits in run | Conductors | Conduit | Equipment grounding conductor | One-way length (ft) | Isc per string (A) | Max circuit current (A) | Max voltage (V) | Type | Notes |
| D1 | INV-1 strings 1-7, array to INV-1 (through old CB-1 box) | 7 | 2 x #10 Cu PV wire / THWN-2 per string | 1-1/4 EMT | by schedule | 28 | 8.72 | 10.9 | 588.8 | DC | Strings stay separate to the inverter |
| D2 | INV-2 strings 8-14, array to INV-2 (through old CB-2 box) | 7 | 2 x #10 Cu PV wire / THWN-2 per string | 1-1/4 EMT | by schedule | 31 | 8.72 | 10.9 | 588.8 | DC | Same |
| D3 | INV-3 strings 15-21, array to INV-3 (through old CB-3 box) | 7 | 2 x #10 Cu PV wire / THWN-2 per string | 1-1/4 EMT | by schedule | 24 | 8.72 | 10.9 | 588.8 | DC | Same |
| A1 | INV-1 to ACP-1 | 1 | 4 x #4 Cu THWN-2 (3 ph + N) | 1-1/4 EMT | by schedule | 10 |   | 55.5 | 208 | AC 3 ph | Length is an allowance |
| A2 | INV-2 to ACP-1 | 1 | 4 x #4 Cu THWN-2 (3 ph + N) | 1-1/4 EMT | by schedule | 10 |   | 55.5 | 208 | AC 3 ph | Length is an allowance |
| A3 | INV-3 to ACP-1 | 1 | 4 x #1 Cu THWN-2 (3 ph + N) | 1-1/2 EMT | by schedule | 218 |   | 55.5 | 208 | AC 3 ph | Went up from #4 to #1 for voltage drop. 1.6 % at full output |
| A4 | ACP-1 down the west wall to grade at the PECO meter | 1 | 4 x 4/0 Cu THWN-2 (3 ph + N) | 2-1/2 EMT | by schedule | 78 |   | 166.5 | 208 | AC 3 ph | No upsizing. 0.8 % drop for A4 + A5 |
| A5 | Grade at the PECO meter, through wall, to PVS-1 | 1 | 4 x 4/0 Cu THWN-2 (3 ph + N) | 2-1/2 EMT | by schedule | 14 |   | 166.5 | 208 | AC 3 ph |   |
| A6 | PVS-1 to tap ahead of main in MSB (existing) | 1 | 4 x 350 kcmil Cu THHN/THWN-2 (3 ph + N) | 3 RMC | existing, see survey | 9 |   | 166.5 | 208 | AC 3 ph | Existing, stays |
| Max DC voltage: 14 x 37.5 V x \[1 + 0.0032 x (25 + 13)\] = 588.8 V |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Strings**

| String map - Job 2618 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One string per racking row. Row numbers count from the south edge of each roof. |   |   |   |   |   |   |
| String | Racking row | Roof | Modules | Inverter | Inverter input | Passes through box |
| 1 | M1 | Main roof | 14 | INV-1 | MPPT 1 | CB-1 |
| 2 | M2 | Main roof | 14 | INV-1 | MPPT 1 | CB-1 |
| 3 | M3 | Main roof | 14 | INV-1 | MPPT 1 | CB-1 |
| 4 | M4 | Main roof | 14 | INV-1 | MPPT 2 | CB-1 |
| 5 | M5 | Main roof | 14 | INV-1 | MPPT 2 | CB-1 |
| 6 | M6 | Main roof | 14 | INV-1 | MPPT 3 | CB-1 |
| 7 | M7 | Main roof | 14 | INV-1 | MPPT 3 | CB-1 |
| 8 | M8 | Main roof | 14 | INV-2 | MPPT 1 | CB-2 |
| 9 | M9 | Main roof | 14 | INV-2 | MPPT 1 | CB-2 |
| 10 | M10 | Main roof | 14 | INV-2 | MPPT 1 | CB-2 |
| 11 | M11 | Main roof | 14 | INV-2 | MPPT 2 | CB-2 |
| 12 | M12 | Main roof | 14 | INV-2 | MPPT 2 | CB-2 |
| 13 | M13 | Main roof | 14 | INV-2 | MPPT 3 | CB-2 |
| 14 | M14 | Main roof | 14 | INV-2 | MPPT 3 | CB-2 |
| 15 | A1 | Annex roof | 14 | INV-3 | MPPT 1 | CB-3 |
| 16 | A2 | Annex roof | 14 | INV-3 | MPPT 1 | CB-3 |
| 17 | A3 | Annex roof | 14 | INV-3 | MPPT 1 | CB-3 |
| 18 | A4 | Annex roof | 14 | INV-3 | MPPT 2 | CB-3 |
| 19 | A5 | Annex roof | 14 | INV-3 | MPPT 2 | CB-3 |
| 20 | A6 | Annex roof | 14 | INV-3 | MPPT 3 | CB-3 |
| 21 | A7 | Annex roof | 14 | INV-3 | MPPT 3 | CB-3 |

**Sheet: Survey - gear**

| Field survey - existing gear |   |   |   |
|---|---|---|---|
| D. Gibson, 23 June 2026 |   |   |   |
| Tag | Where | What it is | Condition |
| MSB | Electrical room, east side | Main switchboard, 800 A bus, 208Y/120 V, 3 ph 4 W, 800 A fused main switch, 65 kA. Main bonding jumper in place. | Good. PV tap lugs are ahead of the main, torque marks intact. |
| PVS-1 | Electrical room, south wall | Talcott HF4003N fusible safety switch, 400 A, 3 pole, 240 V, heavy duty, NEMA 1, "suitable for use as service equipment". Class J fuse clips, 201-400 A size. SCCR 200 kA with Class J fuses. Neutral assembly installed. | Good. Worked the handle ten times, clean blades, clips tight. Line lugs to load lugs meggered over 500 Mohm. Door padlock hasp OK. |
| PVS-1 fuses | In PVS-1 | 3 x 300 A, Class J, time delay. Date code 2012. | One open, two good. |
| PVS-1 neutral bond | In PVS-1 | Factory bonding strap, neutral bar to enclosure, installed. | Tight. |
| Tap | MSB to PVS-1 | 4 x 350 kcmil Cu in 3 in. RMC, 9 ft. Supply-side bonding jumper #2 Cu, with bonding bushings both ends. | Good. |
| GEC, PVS-1 | PVS-1 neutral bar to GB-1 | #6 bare Cu, 9 ft, stapled along the block wall. | Tight both ends. |
| GB-1 | Electrical room, south wall | Copper ground bar, 1/4 x 4 x 20 in. 3/0 Cu to water main and building steel. | Good. Seven open holes. |
| INV-0 | Electrical room, north wall | 75 kW central inverter, dead. | Coming out. |
| GEC, INV-0 | INV-0 DC ground lug to GB-1 | #4 bare Cu. | Landed at GB-1. |
| DCD-0 | Electrical room, beside INV-0 | DC disconnect, 400 A, 600 VDC, 1 pole switched, solid negative. | Stiff. Rust at hinge. |
| Old AC run | INV-0 to PVS-1 | 3 x 350 kcmil Cu, flex. | Load lugs at PVS-1 free up once this is out. |
| CB-1, CB-2 | Main roof, west end of array | Fused string combiners, 600 VDC, NEMA 4 steel. 15 A midget fuses on positives, solid negative bus bar. No switch. | Boxes sound, gaskets fine. Fuse carriers brittle. |
| CB-3 | Annex roof, west end of array | Same as CB-1. | Box sound. Lint and green corrosion inside on the bus bar. |
| Roof grounding | Both roofs | #6 bare Cu, continuous, ties every racking row and the three CB boxes. Lay-in lug at each end of each row. | Wire good. Lug readings on next sheet. |
| Module bonding | Both roofs | Stainless bonding washers under the mid and end clamps, two per module. | Tight where not disturbed. |
| Roof exhausts | See E-2 | EF-1 boiler room exhaust fan, main roof. EF-2 dryer exhaust, annex roof, warm, wet, lint and bleach smell. | Everything bare steel near EF-2 is rusting. |

**Sheet: Survey - row bonds**

| Field survey - row bonding readings |   |   |   |
|---|---|---|---|
| D. Gibson, 23 June 2026. Low-resistance ohmmeter, rail to #6 copper, worse of the two ends of each row. |   |   |   |
| Row | Roof | Reading (ohm) | Remark |
| M1 | Main roof | 0.02 |   |
| M2 | Main roof | 0.03 |   |
| M3 | Main roof | 0.02 |   |
| M4 | Main roof | 0.04 |   |
| M5 | Main roof | 0.03 |   |
| M6 | Main roof | 0.02 |   |
| M7 | Main roof | 0.05 |   |
| M8 | Main roof | 0.03 |   |
| M9 | Main roof | 0.14 | Lug loose on west end |
| M10 | Main roof | 0.04 |   |
| M11 | Main roof | 0.03 |   |
| M12 | Main roof | 0.08 | Slow to settle |
| M13 | Main roof | 0.02 |   |
| M14 | Main roof | 0.03 |   |
| A1 | Annex roof | 0.06 |   |
| A2 | Annex roof | 0.22 | Green on both lugs |
| A3 | Annex roof | 0.31 | West lug cracked |
| A4 | Annex roof | 0.07 |   |
| A5 | Annex roof | 0.18 | Lug loose on east end |
| A6 | Annex roof | 0.12 | Green on west lug |
| A7 | Annex roof | 0.05 |   |

## 2618\_E-1\_One\_Line\_revB.pdf

[Open the file](inputs/2618_E-1_One_Line_revB.pdf) · PDF, 4 KB

```
ARRAY 1 (existing)
Strings 1-7, rows M1-M7
7 strings x 14 = 98 modules
24.0 kW DC, 588.8 V max
Main roof
CB-1
Existing box,
strings pass
straight through
D1: 7 x 2 #10 Cu
1-1/4 EMT
INV-1
Kestrin KT20-208, 20 kW
208Y/120 V, 55.5 A max
MPPT 1: 3 strings
MPPT 2: 2   MPPT 3: 2
A1: 4 x #4 Cu, 1-1/4 EMT
10 ft
ARRAY 2 (existing)
Strings 8-14, rows M8-M14
7 strings x 14 = 98 modules
24.0 kW DC, 588.8 V max
Main roof
CB-2
Existing box,
strings pass
straight through
D2: 7 x 2 #10 Cu
1-1/4 EMT
INV-2
Kestrin KT20-208, 20 kW
208Y/120 V, 55.5 A max
MPPT 1: 3 strings
MPPT 2: 2   MPPT 3: 2
A2: 4 x #4 Cu, 1-1/4 EMT
10 ft
ARRAY 3 (existing)
Strings 15-21, rows A1-A7
7 strings x 14 = 98 modules
24.0 kW DC, 588.8 V max
Annex roof
CB-3
Existing box,
strings pass
straight through
D3: 7 x 2 #10 Cu
1-1/4 EMT
INV-3
Kestrin KT20-208, 20 kW
208Y/120 V, 55.5 A max
MPPT 1: 3 strings
MPPT 2: 2   MPPT 3: 2
A3: 4 x #1 Cu, 1-1/2 EMT
218 ft
ACP-1
Rooftop AC panel
208Y/120 V, 3 ph 4 W
At penthouse south wall
A4: 4 x 4/0 Cu, 2-1/2 EMT, 78 ft
to grade at PECO meter
166.5 A max
A5: 4 x 4/0 Cu, 2-1/2 EMT, 14 ft
grade at meter to electrical room
PVS-1 (existing)
Fusible switch, 400 A, 240 V
Electrical room, south wall
Service-rated
A6: existing tap, 4 x 350 kcmil Cu
3 RMC, 9 ft, ahead of main
MSB (existing)
Main switchboard, 800 A, 208Y/120 V, 3 ph 4 W
800 A fused main switch
PV tap on line side of main
To laundry loads
M
PECO service, revenue meter
36,400 A available at MSB line side
NOTES
1. Modules Helmond HP245-60P: Voc 37.5 V, Isc 8.72 A, max series fuse 15 A.
2. Strings stay separate from array to inverter. Old combiner fuses and bus bars are not used.
3. Module-level shutdown receivers at array, one per two modules. Transmitters in inverters.
4. INV-0, DCD-0 and their wiring are removed (not shown).
5. Overcurrent, disconnect, grounding and surge devices are not shown.
    See protection schedule.
6. Code: 2020 NEC.
FRANKFORD CREEK SOLAR SERVICE
Bridesburg Linen Supply, 4460 Almond Street, Philadelphia PA 19137
Job 2618   Inverter repower, 60 kW AC / 72.0 kW DC
E-1   ONE-LINE DIAGRAM
Rev B   7 July 2026   Drawn D. Ortiz
Grey = existing to remain.  Red = new.
```

## 2618\_E-2\_Equipment\_Plan\_revB.dxf

[Open the file](inputs/2618_E-2_Equipment_Plan_revB.dxf) · CAD drawing (DXF), 109 KB

```
Drawing with 470 objects on the layers 0, Defpoints, WALL, EQUIP-EXIST, EQUIP-NEW, ARRAY, ROUTE, TEXT, DIM
Text in the drawing:
MAIN ROOF  EL. +24 ft
ANNEX ROOF  EL. +14 ft
PENTHOUSE
(stair, boiler flue)
M1
M2
M3
M4
M5
M6
M7
M8
M9
M10
M11
M12
M13
M14
A1
A2
A3
A4
A5
A6
A7
CB-1
CB-2
CB-3
INV-1
INV-2
INV-3 on strut rack, 8 ft long, facing south
EF-1 boiler room exhaust
EF-2 dryer exhaust
RTU-1
CKT A3  #1 Cu in 1-1/2 EMT, INV-3 to ACP-1, 218 ft incl. drop to annex
CKT A4  4/0 Cu in 2-1/2 EMT
ACP-1 to grade, 78 ft incl. drop
ACP-1 goes on this wall or near it
ELECTRICAL ROOM BELOW
(detail 2)
PECO M
130'-0"
90'-0"
60'-0"
9'-0"
6'
1   ROOF PLAN
1/8" = 1'-0"    Parapet 12 in. all sides. Main roof edge to first row 8 ft.
N
ALMOND STREET
Locked door
MSB
800 A
PVS-1
GB-1
INV-0 (remove)
DCD-0 (remove)
CKT A5, 14 ft
Tap, 9 ft
PECO M
2   ELECTRICAL ROOM, GRADE LEVEL
3/8" = 1'-0"    North is up. Room is kept locked. Laundry holds the key.
19'-0"
Elec. room door
PECO
M
Gas regulator
and vent
Dock door
CKT A4 drop, 4/0 Cu
in 2-1/2 EMT
CKT A5 through wall
4'-0"
12'-0"
6'-0"
3   WEST WALL AT METER, LOOKING EAST
1/4" = 1'-0"    Sidewalk side, no fence. North is to the left.
Parapet / main roof +24 ft
Stair door
INV-1
INV-2
10'-0"
7'-9" clear wall
9'-0"
3'-0"
4   PENTHOUSE SOUTH WALL, LOOKING NORTH
3/8" = 1'-0"    CMU wall. Roof in front is clear for 48 ft south to the parapet, RTU-1 excepted.
JOB 2618  BRIDESBURG LINEN SUPPLY  E-2 EQUIPMENT PLAN REV B  7 JULY 2026  FRANKFORD CREEK SOLAR SERVICE
```

## 2618\_E-2\_Equipment\_Plan\_revB.pdf

[Open the file](inputs/2618_E-2_Equipment_Plan_revB.pdf) · PDF, 10 KB

```
MAIN ROOF  EL. +24 ft
ANNEX ROOF  EL. +14 ft
PENTHOUSE
(stair, boiler flue)
M1
M2
M3
M4
M5
M6
M7
M8
M9
M10
M11
M12
M13
M14
A1
A2
A3
A4
A5
A6
A7
CB-1
CB-2
CB-3
INV-1
INV-2
INV-3 on strut rack, 8 ft long, facing south
EF-1 boiler room exhaust
EF-2 dryer exhaust
RTU-1
CKT A3  #1 Cu in 1-1/2 EMT, INV-3 to ACP-1, 218 ft incl. drop to annex
CKT A4  4/0 Cu in 2-1/2 EMT
ACP-1 to grade, 78 ft incl. drop
ACP-1 goes on this wall or near it
ELECTRICAL ROOM BELOW
(detail 2)
PECO M
130'-0"
90'-0"
60'-0"
9'-0"
6'
1   ROOF PLAN
1/8" = 1'-0"    Parapet 12 in. all sides. Main roof edge to first row 8 ft.
N
ALMOND STREET
Locked door
MSB
800 A
PVS-1
GB-1
INV-0 (remove)
DCD-0 (remove)
CKT A5, 14 ft
Tap, 9 ft
PECO M
2   ELECTRICAL ROOM, GRADE LEVEL
3/8" = 1'-0"    North is up. Room is kept locked. Laundry holds the key.
19'-0"
Elec. room door
PECO
M
Gas regulator
and vent
Dock door
CKT A4 drop, 4/0 Cu
in 2-1/2 EMT
CKT A5 through wall
4'-0"
12'-0"
6'-0"
3   WEST WALL AT METER, LOOKING EAST
1/4" = 1'-0"    Sidewalk side, no fence. North is to the left.
Parapet / main roof +24 ft
Stair door
INV-1
INV-2
10'-0"
7'-9" clear wall
9'-0"
3'-0"
4   PENTHOUSE SOUTH WALL, LOOKING NORTH
3/8" = 1'-0"    CMU wall. Roof in front is clear for 48 ft south to the parapet, RTU-1 excepted.
FRANKFORD CREEK SOLAR SERVICE
Repair and repower, Philadelphia PA
BRIDESBURG LINEN SUPPLY
4460 Almond Street, Philadelphia PA 19137
Job 2618   Inverter repower, 60 kW AC
E-2   EQUIPMENT PLAN
Rev B   7 July 2026   Drawn D. Ortiz
Sheet 36 x 24 in.
LEGEND
Existing equipment
New equipment, placed
New conduit route
Existing modules
Overcurrent devices, disconnects, grounding and surge
protection are not shown. See protection schedule.
```

## 2618\_Email\_PECO\_LI\_insurance\_08Jul2026.eml

[Open the file](inputs/2618_Email_PECO_LI_insurance_08Jul2026.eml) · email, 2 KB

```
From: Bernice Ray <bernice@frankfordcreeksolar.com>
To: Kimberly Carter <kim@frankfordcreeksolar.com>
Cc: Dylan Ortiz <dylan@frankfordcreeksolar.com>
Date: Wed, 08 Jul 2026 14:37:12 -0400
Subject: 2618 Bridesburg Linen - PECO, L&I and insurance points for the electrical set

Kim,

PECO gave us conditional approval this morning on application 26-04471 (60
kW AC, reuse of the existing supply-side connection). Here is what touches
the electrical set:

1. Available fault current at the line side of the main switchboard is
36,400 A, 3-phase, symmetrical, at 208 V.

2. They want an isolation switch for the PV system outdoors, with a
visible break, that they can lock open. It has to be within 10 ft of the
revenue meter and reachable by their people at any hour without going
through the building. The old system never had one. The meter is on the
Almond Street wall.

3. Nothing further from them on inverter settings. The KT20 is on their
accepted list.

L&I: the electrical permit is reviewed under the 2020 NEC. The reviewer
(same one we had on the Torresdale job) wants the rating, location and
code section for each overcurrent device, disconnect and grounding
conductor, all in one schedule, plus the plan showing where they go.
Filing slot is Thursday the 16th.

Insurance: Gary Mensah at the laundry sent over the loss-control letter
from his carrier, signed Jacqueline Dixon. They paid on the June 2025
storm claim for the old inverter and will only cover the new ones with
surge protection on both the AC and the DC side. She does not ask for a
particular product or rating. Our Shop Standard 4 goes further than what
she wrote, so following it covers us.

Bernice

Bernice Ray
Permits and interconnection
Frankford Creek Solar Service
```

## Erie\_Avenue\_price\_sheet\_Jul2026.xlsx

[Open the file](inputs/Erie_Avenue_price_sheet_Jul2026.xlsx) · Excel workbook, 10 KB

**Sheet: Solar &amp; safety**

| ERIE AVENUE ELECTRICAL SUPPLY - contractor price sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account: Frankford Creek Solar Service. Prices good through 31 July 2026. Stock is Hunting Park counter as of 6 July. Counter contact: Wanda Greene. |   |   |   |   |   |   |
| Group | Cat. no. | Description | Ratings and notes | Unit | Net price (\$) | In stock |
| Safety switches | HN0303R | Safety switch, heavy duty, non-fused, 3 pole, 30 A, 240 V, NEMA 3R, visible blades, padlock off | Lugs #14-#8. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 98 | 6 |
| Safety switches | HN0304X | Safety switch, heavy duty, non-fused, 3 pole, 30 A, 240 V, NEMA 4X stainless, visible blades, padlock off | Lugs #14-#8. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 312 | 2 |
| Safety switches | HN0603R | Safety switch, heavy duty, non-fused, 3 pole, 60 A, 240 V, NEMA 3R, visible blades, padlock off | Lugs #14-#3. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 148 | 6 |
| Safety switches | HN0604X | Safety switch, heavy duty, non-fused, 3 pole, 60 A, 240 V, NEMA 4X stainless, visible blades, padlock off | Lugs #14-#3. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 466 | 2 |
| Safety switches | HN1003R | Safety switch, heavy duty, non-fused, 3 pole, 100 A, 240 V, NEMA 3R, visible blades, padlock off | Lugs #14-1/0. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 236 | 6 |
| Safety switches | HN1004X | Safety switch, heavy duty, non-fused, 3 pole, 100 A, 240 V, NEMA 4X stainless, visible blades, padlock off | Lugs #14-1/0. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 702 | 2 |
| Safety switches | HN2003R | Safety switch, heavy duty, non-fused, 3 pole, 200 A, 240 V, NEMA 3R, visible blades, padlock off | Lugs #6-250 kcmil. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 428 | 3 |
| Safety switches | HN4003R | Safety switch, heavy duty, non-fused, 3 pole, 400 A, 240 V, NEMA 3R, visible blades, padlock off | Lugs 1/0-750 kcmil. SCCR 10 kA; 200 kA with Class J or R fuses upstream | ea | 1065 | 2 |
| Safety switches | GN2003R | Safety switch, general duty, non-fused, 3 pole, 200 A, 240 V, NEMA 3R | Lugs #6-250 kcmil. SCCR 10 kA | ea | 262 | 5 |
| Safety switches | GN4003R | Safety switch, general duty, non-fused, 3 pole, 400 A, 240 V, NEMA 3R | Lugs 1/0-750 kcmil. SCCR 10 kA | ea | 690 | 1 |
| Safety switches | HF2003R | Safety switch, heavy duty, fusible Class J, 3 pole, 200 A, 240 V, NEMA 3R | Lugs #6-250 kcmil. SCCR 200 kA with Class J | ea | 655 | 2 |
| Safety switches | HF4003R | Safety switch, heavy duty, fusible Class J, 3 pole, 400 A, 240 V, NEMA 3R | Lugs 1/0-750 kcmil. SCCR 200 kA with Class J | ea | 1490 | 1 |
| Safety switches | NK100 | Neutral kit, insulated, for 30-100 A HN/HF switches | #14-1/0 | ea | 29 | 10 |
| Safety switches | NK200 | Neutral kit, insulated, for 200 A HN/HF switches | #6-250 kcmil | ea | 46 | 6 |
| Safety switches | NK400 | Neutral kit, insulated, for 400 A HN/HF switches | 1/0-750 kcmil | ea | 92 | 4 |
| Safety switches | GK100 | Equipment ground kit, 30-100 A switches | #14-#4 | ea | 11 | 20 |
| Safety switches | GK400 | Equipment ground kit, 200-400 A switches | #14-1/0 | ea | 19 | 12 |
| Fuses, AC | J100TD | Fuse, Class J, time delay, 100 A, 600 VAC | 300 kA interrupting. Case size 61-100 A | ea | 31 | 12 |
| Fuses, AC | J150TD | Fuse, Class J, time delay, 150 A, 600 VAC | 300 kA interrupting. Case size 101-200 A | ea | 64 | 12 |
| Fuses, AC | J175TD | Fuse, Class J, time delay, 175 A, 600 VAC | 300 kA interrupting. Case size 101-200 A | ea | 66 | 12 |
| Fuses, AC | J200TD | Fuse, Class J, time delay, 200 A, 600 VAC | 300 kA interrupting. Case size 101-200 A | ea | 68 | 12 |
| Fuses, AC | J225TD | Fuse, Class J, time delay, 225 A, 600 VAC | 300 kA interrupting. Case size 201-400 A | ea | 131 | 12 |
| Fuses, AC | J250TD | Fuse, Class J, time delay, 250 A, 600 VAC | 300 kA interrupting. Case size 201-400 A | ea | 134 | 12 |
| Fuses, AC | J300TD | Fuse, Class J, time delay, 300 A, 600 VAC | 300 kA interrupting. Case size 201-400 A | ea | 139 | 12 |
| Fuses, AC | J350TD | Fuse, Class J, time delay, 350 A, 600 VAC | 300 kA interrupting. Case size 201-400 A | ea | 143 | 3 |
| Fuses, AC | J400TD | Fuse, Class J, time delay, 400 A, 600 VAC | 300 kA interrupting. Case size 201-400 A | ea | 147 | 12 |
| Fuses, DC | PV10-10 | Fuse, gPV, 10 x 38 mm, 10 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 60 |
| Fuses, DC | PV10-12 | Fuse, gPV, 10 x 38 mm, 12 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 20 |
| Fuses, DC | PV10-15 | Fuse, gPV, 10 x 38 mm, 15 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 60 |
| Fuses, DC | PV10-20 | Fuse, gPV, 10 x 38 mm, 20 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 60 |
| Fuses, DC | PV10-25 | Fuse, gPV, 10 x 38 mm, 25 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 60 |
| Fuses, DC | PV10-30 | Fuse, gPV, 10 x 38 mm, 30 A, 1000 VDC | Listed for PV (UL 248-19). 30 kA DC | ea | 7.85 | 60 |
| Fuses, DC | MK-15 | Fuse, midget 10 x 38 mm, fast acting, 15 A, 600 V AC/DC | Control and branch use. UL 248-14 | ea | 6.1 | 40 |
| Panelboards | TP125-3R | Panelboard with enclosure, 3 ph 4 W, 208Y/120 V, 125 A copper bus, main lugs, 12 spaces, NEMA 3R, lockable door | Takes TB10 and TB22 breakers. Panel rated at lowest breaker installed, up to 22 kA. Insulated neutral bar included | ea | 385 | 2 |
| Panelboards | TP250-3R | Panelboard with enclosure, 3 ph 4 W, 208Y/120 V, 250 A copper bus, main lugs, 18 spaces, NEMA 3R, lockable door | Takes TB10 and TB22 breakers. Panel rated at lowest breaker installed, up to 22 kA. Insulated neutral bar included | ea | 912 | 2 |
| Panelboards | TP400-3R | Panelboard with enclosure, 3 ph 4 W, 208Y/120 V, 400 A copper bus, main lugs, 30 spaces, NEMA 3R, lockable door | Takes TB10 and TB22 breakers. Panel rated at lowest breaker installed, up to 22 kA. Insulated neutral bar included | ea | 1780 | 2 |
| Panelboards | TPG-18 | Ground bar kit for TP panels | 18 positions, #14-#4, plus two to 2/0 | ea | 24 | 9 |
| Breakers | TB10-330 | Circuit breaker, bolt-on, 3 pole, 30 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #14-#8 | ea | 98 | 8 |
| Breakers | TB10-360 | Circuit breaker, bolt-on, 3 pole, 60 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 112 | 8 |
| Breakers | TB10-370 | Circuit breaker, bolt-on, 3 pole, 70 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 134 | 8 |
| Breakers | TB10-380 | Circuit breaker, bolt-on, 3 pole, 80 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 139 | 8 |
| Breakers | TB10-390 | Circuit breaker, bolt-on, 3 pole, 90 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 143 | 8 |
| Breakers | TB10-3100 | Circuit breaker, bolt-on, 3 pole, 100 A, 240 V, 10 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 149 | 8 |
| Breakers | TB22-330 | Circuit breaker, bolt-on, 3 pole, 30 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #14-#8 | ea | 151.9 | 8 |
| Breakers | TB22-360 | Circuit breaker, bolt-on, 3 pole, 60 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 173.6 | 8 |
| Breakers | TB22-370 | Circuit breaker, bolt-on, 3 pole, 70 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 207.7 | 8 |
| Breakers | TB22-380 | Circuit breaker, bolt-on, 3 pole, 80 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 215.45 | 8 |
| Breakers | TB22-390 | Circuit breaker, bolt-on, 3 pole, 90 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 221.65 | 8 |
| Breakers | TB22-3100 | Circuit breaker, bolt-on, 3 pole, 100 A, 240 V, 22 kA | Suitable for reverse feed. 75 C. Lugs #8-1/0 | ea | 230.95 | 8 |
| Surge protection | SA1-120S | SPD, AC, Type 1, 120/240 V single phase 3 W + G | MCOV 150 V L-N. In 20 kA. SCCR 200 kA. NEMA 4X | ea | 168 | 6 |
| Surge protection | SA1-208Y | SPD, AC, Type 1, 208Y/120 V, 3 ph 4 W + G | MCOV 150 V L-N. In 20 kA. SCCR 200 kA, no separate overcurrent device needed. NEMA 4X, 3/4 in. nipple, status lights | ea | 246 | 7 |
| Surge protection | SA1-240D | SPD, AC, Type 1, 240 V delta 3 W + G | MCOV 320 V L-G. In 20 kA. SCCR 200 kA. NEMA 4X | ea | 251 | 2 |
| Surge protection | SA1-480Y | SPD, AC, Type 1, 480Y/277 V, 3 ph 4 W + G | MCOV 320 V L-N. In 20 kA. SCCR 200 kA. NEMA 4X | ea | 264 | 5 |
| Surge protection | SA2-208Y | SPD, AC, Type 2, 208Y/120 V, 3 ph 4 W + G | MCOV 150 V L-N. In 10 kA. SCCR 10 kA, needs 30 A 3 pole breaker. NEMA 1 | ea | 139 | 4 |
| Surge protection | SDP-300 | SPD, DC, Type 2 PV, pluggable DIN, 300 VDC class, + / - / PE | Max continuous 360 VDC. Protection level 1.6 kV. In 20 kA. Fits Kestrin KT inverter slot | ea | 88 | 20 |
| Surge protection | SDP-600 | SPD, DC, Type 2 PV, pluggable DIN, 600 VDC class, + / - / PE | Max continuous 720 VDC. Protection level 2.8 kV. In 20 kA. Fits Kestrin KT inverter slot | ea | 96 | 20 |
| Surge protection | SDP-1000 | SPD, DC, Type 2 PV, pluggable DIN, 1000 VDC class, + / - / PE | Max continuous 1170 VDC. Protection level 4.0 kV. In 20 kA. Fits Kestrin KT inverter slot | ea | 118 | 20 |

… (14 more rows in the original file)

## Kestrin\_KT20-208\_manual\_extract.pdf

[Open the file](inputs/Kestrin_KT20-208_manual_extract.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Kestrin KT20-208 / KT25-208   Installation manual, extract   Doc. KT-IM-0317 Rev. D
Page 14
KT-208 series three-phase string inverters
3.1 Technical data
KT20-208
KT25-208
DC input
Maximum DC voltage
1000 V
1000 V
MPPT range
200 - 850 V
200 - 850 V
MPPT inputs
3
3
Fused string positions per MPPT
3
3
Maximum short-circuit current per MPPT
(including 1.25)
45 A
45 A
Fuse holders, positive pole
10 x 38 mm, 1000 VDC, 30 A max
10 x 38 mm, 1000 VDC, 30 A
max
DC input impulse withstand
4.0 kV
4.0 kV
Backfeed current to array
0 A
0 A
Integral DC disconnect
Load-break, all MPPTs, both poles,
1000 VDC, 45 A per input, lockable
off
Same
AC output
Rated power
20 kW
25 kW
Connection
208Y/120 V, 3 ph, 4 W + ground
208Y/120 V, 3 ph, 4 W + ground
Maximum continuous output current
55.5 A
69.4 A
Contribution to fault current
1.2 x rated, 1 cycle
1.2 x rated, 1 cycle
Maximum AC overcurrent device
100 A
125 A
AC terminals
#8 - 1/0 Cu, 75 C
#8 - 1/0 Cu, 75 C
Neutral
Required for voltage sensing
Required for voltage sensing
General
Topology
Transformerless, functionally
grounded array
Same
Enclosure
NEMA 4X
NEMA 4X
Dimensions (W x H x D)
27 x 36 x 11 in
27 x 36 x 11 in
Listing
UL 1741, UL 1741 SB, UL 1998, UL
1699B
Same

--- page 2 of 3 ---
Kestrin KT20-208 / KT25-208   Installation manual, extract   Doc. KT-IM-0317 Rev. D
Page 15
4.4 DC wirebox
The wirebox is the lower section of the inverter. Each MPPT has its own fused positive bus, its own negative bus and
its own pole pair of the integral DC disconnect.
DC WIREBOX, front cover removed
MPPT 1
+A
+B
+C
(+) bus
(-) bus
-A
-B
-C
SPD
slot
MPPT 2
+A
+B
+C
(+) bus
(-) bus
-A
-B
-C
SPD
slot
MPPT 3
+A
+B
+C
(+) bus
(-) bus
-A
-B
-C
SPD
slot
DC
disconnect
OFF / ON
PE bar
#14 - #4
Figure 4-3. String positions, fuses and surge protector slots.
String fuses. The inverter ships with a 20 A gPV fuse in every position. Fit fuses that suit the module and the
installation. Use fuses listed for PV. Fuse in the positive pole only.
Surge protection, DC. The inverter ships with the SPD slots empty. Each slot takes one pluggable Type 2 PV surge
protector, two pole plus PE. The maximum continuous voltage of the protector must be at or above the maximum
system voltage. The protection level must be 3.2 kV or lower.
Surge protection, AC. The AC side has internal varistors only. They are not a listed surge protective device. Where
AC surge protection is wanted, fit an external listed device.
Integral disconnect. The DC disconnect opens both poles of all inputs under load and can be padlocked. It is listed
with the inverter as an equipment disconnect for the DC inputs. There is no AC disconnect in the inverter.

--- page 3 of 3 ---
Kestrin KT20-208 / KT25-208   Installation manual, extract   Doc. KT-IM-0317 Rev. D
Page 16
4.6 AC connection
Connect L1, L2, L3, N and PE. The neutral carries sensing current only. Do not bond the neutral to ground at the
inverter.
The inverter does not limit the AC overcurrent device below the value the installation code gives. Do not exceed the
maximum in table 3.1.
The inverter has no separate DC grounding electrode terminal and needs none. Array frames and racking are
grounded through the equipment grounding conductor.
4.7 Rapid shutdown
The built-in transmitter signals module-level receivers while AC is present. When AC is lost at the inverter terminals
the signal stops and the receivers open within 15 seconds. Opening any AC switch upstream of the inverter therefore
starts rapid shutdown for the strings on that inverter.
4.8 Mounting clearances and torque
Item
Value
Clearance, each side
12 in
Clearance, above and below
20 in
Clearance, front
36 in
Torque, AC terminals #8 - #4
50 lb-in
Torque, AC terminals #3 - 1/0
110 lb-in
Torque, DC string terminals
16 lb-in
Torque, PE bar
35 lb-in
```

## Shop\_Standard\_4\_Protection\_and\_Grounding.docx

[Open the file](inputs/Shop_Standard_4_Protection_and_Grounding.docx) · Word document, 37 KB

#### Shop Standard 4: Protection, disconnects, grounding, surge

Frankford Creek Solar Service. Revision 6, March 2026. K. Carter.

These are our own habits on top of the NEC. Where the code or a manufacturer asks for more, do that instead.

##### Old gear

- An old switch can stay if its nameplate fits the new job, it works freely and it meggers clean.

- Old fuses never go back in, AC or DC. Combiner fuse carriers and bus bars come out when strings pass straight through; a sound box can stay as a splice box.

- Anything that no longer has a job comes out, grounding conductors included.

##### Enclosures and mounting

- Outdoors, NEMA 3R at least.

- Use NEMA 4X within 15 ft of a kitchen, laundry or chemical exhaust.

- Centre of the handle 5 ft above grade or roof.

##### Fuses and spares

- Fuse every string position in an inverter wirebox, whether or not that input needs it.

- Leave three spares of every fuse type on site, in the spare clip box by the main PV switch. Breakers get no spares.

##### Grounding

- Equipment grounding conductors are copper and run in the conduit with the circuit. Conduit is never our only ground.

- In DC conduits the grounding conductor matches the string wire.

- Exposed grounding copper on a roof is \#6 or larger.

- Any racking row that reads over 0.10 ohm gets a new tin-plated lug at both ends.

- Bonding washers are used once. If a module is lifted, its washers are replaced, two per module. Buy full bags.

##### Surge protection

- One AC surge protector where the PV system connects to the service, on the load side of the PV switch.

- One AC surge protector at the rooftop AC panel.

- One more at any inverter with over 33 ft of wire between it and that panel, at the inverter end.

- One DC surge protector for every MPPT input in use, in the inverter slot where there is one.

- Type 1 on the AC side. Keep leads as short as the box allows.
