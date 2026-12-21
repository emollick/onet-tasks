# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-06-29\_Kowalski\_capacity\_check.eml

[Open the file](inputs/2026-06-29_Kowalski_capacity_check.eml) · email, 2 KB

```
From: William Kowalski <wkowalski@norrlandrobotics.example>
To: Alice Romero <aromero@cerromontoso.example>
Cc: Jason Kelley <jkelley@cerromontoso.example>, <>
Date: Mon, 29 Jun 2026 15:42:10 -0500
Subject: Questa palletizing - capacity check for three lines

Ms. Romero,

Thank you for the product list. I have run your nine items against our cycle
tables. In short, one NP-130 will carry all three lines.

What I assumed:

 - Halvorsen VG-1200 gripper, 2,490 N per Henry's data sheet
 - Rows of four on every item, three on HP-2416
 - The densest layer that fits a 48 x 40 for each item
 - Profile P1 throughout, 7.7 s per round trip
 - Two tier sheets per pallet, one round trip each

Worst case is SS-1608 with GB-1411 and HP-2014 all running at your target
rates: the robot is busy 84 % of the time. Every other mix is lower. As a
house rule we do not recommend a single-robot cell above 85 % of available
time on any mix, because the lines stop as soon as the robot has nothing left
to catch up with. You are inside that.

If you would like more in hand, the NP-220 with the VG-1200X is the step up.
Several customers in the Midwest have gone that way and been glad of it.

I have not been able to visit, so please treat this as a desk study. I have
not looked at your floor plan. Six pallet stations is our most common
arrangement with this arm.

Happy to turn a purchase order around inside a week once you are ready.

Regards,

William Kowalski
Applications Engineer
Norrland Robotics Inc., Aurora, Illinois
```

## Halvorsen\_VG\_gripper\_HV-210E.pdf

[Open the file](inputs/Halvorsen_VG_gripper_HV-210E.pdf) · PDF, 4 KB

```
HV-210 E 05/2025
1
Halvorsen Vacuum Handling
VG series area vacuum grippers for cartons
Data sheet HV-210 E, revision 05/2025
The VG is a light aluminium area gripper with a closed-cell foam face, check valves in every cell and integral multi-stage
compressed-air ejectors. It lifts a closed row of cartons by their top faces. Four suction cups on a folding bar handle tier sheets.
Technical data
VG-900
VG-1200
VG-1200X
Gripping face (mm)
900 x 400
1,200 x 400
1,200 x 500
Mass with flange adapter (kg)
41
57
86
Height, flange to foam face (mm)
330
330
395
Holding force on C-flute carton (N) ¹
1,850
2,490
3,300
Ejector stages
3
4
6
Compressed air at 6 bar (Nl/min)
640
860
1,290
Evacuation / release time (s)
0.35 / 0.20
0.35 / 0.20
0.40 / 0.25
Maximum cartons in a row
4
4
4
Maximum row, along x across the face (in.)
40 x 24
48 x 24
48 x 24
Filter, dust cup with 60 µm mesh
standard
standard
standard
¹ Static pull-off force with the row covering at least 60 % of the face, board leakage included. Working vacuum 59 % (600 mbar below atmosphere). Air
supply 6 bar gauge. Rating conditions 1,013 mbar, 20 °C. No safety factor applied.
Sizing a pick
With the face horizontal and the load moving sideways, the vacuum must carry the weight and also press the cartons to the
foam hard enough that friction resists the sideways acceleration:
F = S · m · (g + a / µ)
F required holding force (N); m mass of the whole row (kg); g = 9.81 m/s²; a peak horizontal acceleration of the load (m/s²); µ =
0.5 for dry carton on our foam; S safety factor, not less than 2.0 for carton.
Row rules
•
One pick is one closed row of 1 to 4 equal cartons, all turned the same way, standing on one level. The row is set down as it
was picked up; it cannot be split on the pallet.
•
Cartons may lie side by side or end to end. The row former on the infeed must deliver the row already closed.
•
A row must be at least 10 in. deep across the face. Narrower rows do not seal reliably.
•
Tier sheets: corrugated or solid board, 1.5 mm and thicker, lifted with the cup bar.
Choosing a size
VG-900 suits single cartons and short rows on light robots. VG-1200 is our standard for 48 x 40 in. pallets. VG-1200X adds a
wider face and two ejector stages for heavy cartons; check the robot wrist load and inertia before choosing it.
Maintenance
Foam face: inspect weekly, replace when torn or compressed below 12 mm (typically 4 to 6 months in clean plants). Empty
dust cups at each shift change where the product sheds dust.
Halvorsen Vacuum Handling, Inc., Greer, South Carolina. Technical contact: H. Pruitt, hpruitt@halvorsenvacuum.example
```

## Norrland\_NP-series\_design\_data.pdf

[Open the file](inputs/Norrland_NP-series_design_data.pdf) · PDF, 86 KB

```
--- page 1 of 2 ---
NR-4417-EN issue 9
1
Norrland Robotics
NP series four-axis palletizers: product data for cell designers
Document NR-4417-EN, issue 9, February 2026. All values metric. The NP series has four driven axes with a parallel linkage
that keeps the wrist flange level through the whole envelope. Axis 1 is vertical.
1. Main data
NP-80
NP-130
NP-220
Rated wrist load, gripper included (kg)
80
130
220
Maximum reach (mm)
2,400
3,210
3,250
Permissible wrist inertia, axis 4 (kg·m²)
28
62
110
Axis 1 working range (deg)
±185
±185
±180
Highest point of arm, any pose, above base plate (mm)
2,890
3,480
3,920
Rear swing radius of arm and counterbalance (mm)
690
870
980
Base plate (mm)
800 x 800
900 x 900
1,050 x 1,050
Mass, robot only (kg)
890
1,270
1,840
Protection, body / wrist
IP54 / IP65
IP54 / IP67
IP54 / IP67
Connection, 3-phase
480 V, 14 kVA
480 V, 21 kVA
480 V, 33 kVA
Installation altitude, no derating
to 3,000 m
to 3,000 m
to 3,000 m
2. Working envelope
Minimum and maximum horizontal radius of the wrist flange centre, at the flange height shown. Interpolate between rows. The
gripper hangs below the flange; add its height to find the flange position. Heights are measured from the underside of the base
plate; a riser raises the whole envelope.
Flange height (mm)
NP-80 min
NP-80 max
NP-130 min
NP-130 max
NP-220 min
NP-220 max
0
900
2,010
1,250
2,760
1,380
2,810
300
800
2,190
1,100
2,960
1,230
3,010
600
740
2,320
1,000
3,110
1,120
3,160
900
700
2,400
950
3,210
1,060
3,250
1,200
700
2,400
950
3,210
1,060
3,250
1,500
760
2,350
1,000
3,170
1,110
3,215
1,800
880
2,230
1,100
3,060
1,210
3,110
2,100
1,050
2,040
1,300
2,890
1,400
2,950
2,400
1,300
1,760
1,600
2,620
1,700
2,700

--- page 2 of 2 ---
NR-4417-EN issue 9
2
3. Motion profiles and palletizing cycle
A motion profile sets the acceleration limits on every axis. The profile is an argument of each move instruction and may be
changed from one pick to the next. The cycle is one complete pick-and-place round trip: approach, gripper on, carry, set down,
gripper off, return. Times are averages from our simulation of three-infeed, six-station cells with rated load, on floor-mounted
robots, and include gripper switching time. The averages may be used for any infeed and station positions inside the envelope.
Profile
Peak horizontal accel. of load (m/s²)
NP-80 cycle (s)
NP-130 cycle (s)
NP-220 cycle (s)
P1
6.0
7.2
7.7
8.3
P2
5.0
7.5
8.1
8.8
P3
4.0
8.1
8.7
9.4
P4
3.0
8.8
9.5
10.3
P5
2.0
10.2
11.0
11.9
Tier sheets taken from a magazine inside the envelope with the product gripper are always run on P1 and take one P1 cycle
each.
4. Stopping time
Time from protective-stop signal at the controller safety input to standstill, stop category 1, axis 1 at full speed, arm at
maximum reach. Use the column for the heaviest wrist load the robot will carry. Intermediate loads: use the next higher
column.
Wrist load, % of rated
33 %
66 %
100 %
NP-80 (s)
0.25
0.31
0.37
NP-130 (s)
0.30
0.37
0.43
NP-220 (s)
0.39
0.47
0.56
Controller safety-input reaction time, to be added: 20 ms.
5. Safety-rated zone monitoring (option)
Monitors flange, gripper and load against up to 12 configured zones, PL d, category 3. Each zone can be switched by a
dual-channel safety input. If a zone is switched to excluded while the robot is in it, or the robot tries to enter an excluded zone,
a category 1 stop follows. Without this option the whole reach of the robot is the restricted space.
6. Foundation
NP-80
NP-130
NP-220
Dynamic overturning moment at base plate (kN·m)
24
46
71
Dynamic vertical force (kN)
16
27
39
Minimum reinforced concrete thickness (mm)
200
250
300
Minimum concrete strength, cylinder (MPa)
25
28
28
Anchors
8 x M20
8 x M24
12 x M24
7. Surroundings
Keep 150 mm free between the highest point of the arm and fixed structure or services above. Nothing fixed may stand inside
the rear swing radius. Ambient 0 to 45 °C, humidity to 95 % without condensation. In abrasive dust fit the cabinet filter kit
(standard on NP-130 and NP-220) and change filters monthly.
Norrland Robotics Inc., Applications Centre, Aurora, Illinois. Data may change without notice; the order confirmation governs.
```

## Ostrander\_guarding\_devices\_OSC-88.pdf

[Open the file](inputs/Ostrander_guarding_devices_OSC-88.pdf) · PDF, 3 KB

```
OSC-88 (2026)
1
Ostrander Safety Controls
Guarding devices: short-form data
Bulletin OSC-88, 2026 edition. Excerpt pages for light curtains, access grids, scanners and safety PLC.
LC30 light curtain
AG4 access grid
LS-55 laser scanner
Type / PL
Type 4, PL e
Type 4, PL e
Type 3, PL d
Resolution or beams
30 mm
4 beams: 300/600/900/1,200
70 mm, horizontal field
Protected height (mm)
150 to 1,960
300 to 1,200
scan plane
Operating range
0.3 to 12 m
0.5 to 25 m
5.5 m protective field, 275°
Response time (ms)
14
12
80
Housing depth x width (mm)
38 x 48
52 x 55
155 x 160
Mounting post, floor flange (mm)
120 x 120
150 x 150
bracket
Field sets
n/a
n/a
16, switched by safety PLC
Ingress protection
IP65
IP65
IP65
SP-4 safety PLC
PL e, category 4. 32 dual-channel inputs, 16 safe outputs. Input to output reaction time, worst case: 26 ms, output contactless.
Light curtain mounting
For upright mounting across an opening the lowest beam is 20 mm above the sole plate. Protected height 1,810 mm is stocked.
Muting sensors and lamp are ordered separately. The machine builder is responsible for the distance between the device and the
hazard.
Dust
Front windows have a dirt alarm output. In mineral dust, air-knife kit AK-2 is recommended for horizontal scanners mounted below
400 mm.
Ostrander Safety Controls, Erie, Pennsylvania. Order data on request.
```

## PB-101\_packout\_bay\_existing.dxf

[Open the file](inputs/PB-101_packout_bay_existing.dxf) · CAD drawing (DXF), 104 KB

```
Drawing with 205 objects on the layers 0, Defpoints, A-WALL, A-COLS, A-GRID, A-AISLE, E-POWR, P-GAS, M-CONV-EXIST, A-ANNO, A-DIMS, A-TTLB, A-SECT
Text in the drawing:
PACK LINE 1
DISCH. C/L
PACK LINE 2
DISCH. C/L
PACK LINE 3
DISCH. C/L
1
2
B
A
12'-0" LIFT TRUCK AISLE AND EGRESS - KEEP CLEAR
12'-0" LIFT TRUCK AISLE AND EGRESS - KEEP CLEAR
TO STRETCH WRAPPER AND DOCK
AREA AVAILABLE FOR
PALLETIZING CELL
(HAND STATIONS REMOVED)
PP-2
480Y/277 V, 400 A. EXISTING TO REMAIN
2" GAS MAIN (OVERHEAD) - SEE SECTION A-A
DATUM 0,0 - BRASS PIN, INSIDE FACE OF WEST WALL, SOUTH LIMIT OF BAY
N
PACK-OUT BAY - EXISTING PLAN
DO NOT SCALE PRINT. WORK FROM DIMENSIONS.
2" GAS MAIN, BOTTOM OF PIPE AT 12'-2" A.F.F. (RUNS E-W AT Y = 262)
BOTTOM OF BAR JOIST 14'-0" A.F.F.
LINE DISCHARGE, TOP OF ROLLER 30" A.F.F. (TYP. 3)
PP-2
F.F. EL. 7480'-0"
SECTION A-A, LOOKING NORTH
NOTES
1. DIMENSIONS IN INCHES TO FINISHED FACE OF WALL. FIELD VERIFIED BY C. GREEN 06/18/2026.
2. WEST AND NORTH WALLS 8" CMU, GROUTED SOLID, PAINTED.
3. FLOOR: 6" SLAB ON GRADE, 3,500 PSI, 6x6-W2.9xW2.9 WWF, 1997. LEVEL WITHIN 1/4" IN 10'-0".
4. GAS MAIN SERVES DRYER NO. 1 AND UNIT HEATERS. LIVE YEAR ROUND.
5. WALL OPENINGS FOR LINE DISCHARGES 30" W x 48" H, SILL 18" A.F.F. POSITIONS FIXED.
6. OPEN TO DOCK AND WRAP AREA ON SOUTH AND EAST SIDES. NO COLUMNS WITHIN BAY.
7. AISLE WIDTHS PER FIRE INSPECTION LETTER 03/11/2025.
CERRO MONTOSO PUMICE COMPANY
PACKING BUILDING - PACK-OUT BAY, EXISTING CONDITIONS
QUESTA, NEW MEXICO
DWG PB-101   REV 2
C. GREEN   06/19/2026
```

## PB-101\_packout\_bay\_existing.pdf

[Open the file](inputs/PB-101_packout_bay_existing.pdf) · PDF, 251 KB

1 drawn or scanned page (251 KB).

## SH-014\_unit\_load\_requirements.docx

[Open the file](inputs/SH-014_unit_load_requirements.docx) · Word document, 37 KB

#### Unit Load Requirements for Cased Goods

Document SH-014, Rev 3. Effective 04/01/2026. Issued by Jason Kelley, Purchasing and Shipping.

These are the terms common to the routing guides of our four largest accounts and the LTL carriers. A load that meets this sheet meets all of them.

| Subject       | Requirement                                                                                                                                                         |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pallet        | GMA 48 x 40 in., four-way notched stringer, grade A or B. Deck height 5.5 in. Tare 48 lb. The 48 in. stringers run front to back when entered from the 40 in. face. |
| Height        | 60 in. maximum, floor to top of load, pallet included.                                                                                                              |
| Gross weight  | 2,250 lb maximum, pallet included (rack beam limit at two accounts).                                                                                                |
| Overhang      | None on any side.                                                                                                                                                   |
| Deck coverage | Cases must cover at least 85 % of the 48 x 40 deck on every layer.                                                                                                  |
| Layers        | All layers complete, same case count. Layers may be turned or mirrored on one another.                                                                              |
| Tier sheets   | Two per load: one on the pallet deck, one beneath the top layer.                                                                                                    |
| Stretch wrap  | Every load, 3 top, 2 carrier and 5 bottom wraps, locked to the pallet. No load moves to the dock unwrapped.                                                         |
| Label         | One pallet tag, 40 in. face, upper right.                                                                                                                           |
| Ti-Hi changes | Cases per layer and layers per pallet may change on 30 days written notice to the accounts. Orders are placed in cases.                                             |

Mixed-item pallets are built by hand in Shipping and are not covered by this sheet.

## cell\_budget\_prices\_2026-07-02.xlsx

[Open the file](inputs/cell_budget_prices_2026-07-02.xlsx) · Excel workbook, 7 KB

**Sheet: Budget prices**

| Palletizing cell - budgetary equipment and services prices |   |   |   |   |   |
|---|---|---|---|---|---|
| Compiled by J. Kelley, Purchasing, 07/02/2026 from supplier budgetary letters. USD, FOB Questa. Good through 09/30/2026. New Mexico gross receipts tax excluded (manufacturing equipment, NTTC on file). |   |   |   |   |   |
| Ref | Item | Unit | Unit price (USD) | Lead time (wk) | Source / remark |
| R-1 | Norrland NP-80 palletizer with controller, teach pendant, base plate | ea | 71500 | 14 | Norrland |
| R-2 | Norrland NP-130 palletizer with controller, teach pendant, base plate | ea | 92400 | 14 | Norrland |
| R-3 | Norrland NP-220 palletizer with controller, teach pendant, base plate | ea | 128900 | 20 | Norrland |
| R-4 | Safety-rated zone monitoring option (up to 12 zones) | per robot | 7900 | 0 | Norrland; factory option |
| R-5 | Steel riser, 300 mm | ea | 2650 | 4 | Norrland; NP-80 / NP-130 only |
| G-1 | Halvorsen VG-900 vacuum gripper, tier-sheet cups included | ea | 14200 | 8 | Halvorsen |
| G-2 | Halvorsen VG-1200 vacuum gripper, tier-sheet cups included | ea | 19600 | 8 | Halvorsen |
| G-3 | Halvorsen VG-1200X vacuum gripper, tier-sheet cups included | ea | 28700 | 12 | Halvorsen |
| C-1 | Infeed conveyor with case turner and row former, per line | ea | 17800 | 10 | Any length to 12 ft |
| C-2 | Tier-sheet magazine | ea | 4900 | 6 | 52 x 44 in. footprint; sheets 18 to 40 in. above floor |
| S-1 | Perimeter guarding, 2.4 m welded mesh, one interlocked gate | cell | 21300 | 6 | Up to 110 ft run |
| S-2 | Station divider guard, 2 in. thick overall | ea | 950 | 6 |   |
| S-3 | Type 4 light curtain LC30, 1,810 mm, muting/blanking capable | set | 3150 | 3 | Opening to 39 ft |
| S-4 | Type 4 access grid AG4, 4-beam | set | 1720 | 3 | Opening to 82 ft |
| S-5 | Safety laser scanner LS-55, 5.5 m | ea | 4850 | 4 |   |
| S-6 | Safety PLC panel and field wiring | cell | 14600 | 6 |   |
| E-1 | Controls panel, HMI, robot programming and integration | per robot | 48000 | 10 | Integrator |
| E-2 | Mechanical and electrical installation | cell | 37500 | 0 | Add 60% for a second robot |
| E-3 | Isolated reinforced-concrete robot footing, 60 x 60 x 18 in. | ea | 9800 | 3 | Saw-cut, excavate, pour, 14-day cure |
| E-4 | Acceptance test, commissioning, operator training | cell | 16500 | 0 |   |
| E-5 | Freight and rigging | cell | 8200 | 0 |   |
| E-6 | Relocate 2 in. gas main, licensed contractor | ls | 11400 | 6 | Plant shutdown, 2 days |
| W-1 | Semi-automatic turntable stretch wrapper with ramp | ea | 27900 | 5 | Same model as existing |
| W-2 | Automatic in-line stretch wrapper with roller conveyor | ea | 96500 | 22 |   |

## packout\_walkdown\_notes\_2026-06-25.docx

[Open the file](inputs/packout_walkdown_notes_2026-06-25.docx) · Word document, 37 KB

#### Pack-out walkdown notes

June 24 and 25, 2026. Guadalupe Jordan (Packaging), Charles Green (Maintenance), Terry Rios (lift truck), Christian Clark (Safety). Notes by G. Jordan.

##### How it runs now

- One shift, Monday to Thursday, 06:30 to 16:30, half-hour lunch at 11:30 when everything stops. 41 people on the payroll, 5 of them hand-palletizing across the three lines.

- Each line has one hand station. When a pallet is full the palletizer waits for Terry to take it and set an empty.

- Lines are running at roughly two thirds of target because people cannot keep up by hand. Guadalupe expects the cartoners to hold target once the cases have somewhere to go. Line efficiency after the rebuild: allow 85 % running time.

- Christian: nine recordable strains since January 2024, six of them on Line 3 pouch and bag cases.

##### Pallets and the lift truck

- One sit-down truck and Terry on it. A second driver is certified and works in Shipping.

- Terry enters a pallet from the 40 in. face only, and wants 6 in. clear on each side of the pallet from any guard or neighboring pallet.

- He takes the full one straight to the wrapper and sets an empty from the stack by the dock on the way back.

- There is one turntable wrapper, by the dock. Terry loads it, steps off, starts it, cuts the film and takes the load off when it is done. There is floor space and a spare 120 V circuit right beside it.

- Every movement is scanned on the pallet tag, so June is all in the tag file. First and last case are scanned at the line. A few scans get missed.

##### Bay

- Charles re-measured the bay on 6/18. PB-101 Rev 2 is right. The hand stations and the old table come out before the cell goes in.

- Nothing can stand in either of the two 12 ft aisles, not even a post. The fire inspector measured them last year.

- PP-2 feeds the cartoners and dryer fans. Charles is in it live about twice a month for readings. It stays where it is.

- The gas main stays unless somebody pays the contractor and we lose two days.

- There are 14 ft of zero-pressure accumulation on each line ahead of the wall opening, so a short pause does not reach the sealer. Infeeds pick up at the wall and run straight south. Infeed frame is 30 in. wide overall. The row former is the last 52 in. and the row stops centered in it.

- Spare compressed air at the bay: 1,500 Nl/min at 6.5 bar, dry. Charles logged it over two weeks.

- Spare 480 V capacity in PP-2 is 100 A.

##### Dust

- Pumice fines get on everything, worst at Line 3. Charles changes the sealer vacuum pads every five weeks and says the sharp dust cuts them up. Photo-eyes are wiped daily.

##### Things people asked for

- Terry: do not make me wait for the robot, and do not make the robot wait for me.

- Christian: the ANSI R15.06 risk assessment on file before anybody powers it up.

- Guadalupe: any item on any line at any time. We schedule to the orders.

- Charles: no pit and no building work he cannot do over the August shutdown, August 10 to 21.

## pallet\_tags\_2026-06.csv

[Open the file](inputs/pallet_tags_2026-06.csv) · CSV table, 108 KB

| tag\_no | date | line | item | cases | first\_case | last\_case | lift\_pickup | empty\_pallet\_set | wrap\_on | wrap\_off | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 48211 | 06/01/2026 | 1 | SS-1612 | 80 | 06:35:53 | 06:51:30 | 06:52:13 | 06:53:04 | 06:52:47 | 06:57:04 |   |
| 48212 | 06/01/2026 | 2 | GB-1411 | 66 | 06:41:37 | 06:56:53 | 06:59:33 | 07:01:09 | 07:00:21 | 07:04:53 |   |
| 48213 | 06/01/2026 | 3 | HP-2012 | 48 | 06:39:47 | 07:01:38 | 07:05:42 | 07:06:57 | 07:06:35 | 07:10:36 |   |
| 48214 | 06/01/2026 | 2 | GB-1411 | 66 | 07:01:09 | 07:16:24 | 07:17:05 | 07:18:36 | 07:17:44 | 07:22:02 |   |
| 48215 | 06/01/2026 | 1 | SS-1612 | 80 | 06:53:04 | 07:22:15 | 07:23:33 | 07:25:20 | 07:24:13 | 07:28:30 | waiting on palletizer |
| 48216 | 06/01/2026 | 3 | HP-2012 | 48 | 07:06:57 | 07:28:00 | 07:28:44 | 07:30:35 | 07:29:37 | 07:33:37 |   |
| 48217 | 06/01/2026 | 2 | GB-1411 | 66 | 07:18:36 | 07:34:00 | 07:36:06 | 07:37:25 | 07:36:57 | 07:41:13 |   |
| 48218 | 06/01/2026 | 1 | SS-1612 | 80 | 07:25:20 | 07:40:54 | 07:42:08 | 07:43:27 | 07:43:01 | 07:47:18 |   |
| 48219 | 06/01/2026 | 3 | HP-2012 | 48 | 07:30:35 | 07:52:18 | 07:54:03 | 07:55:23 | 07:54:41 | 07:58:46 |   |
| 48220 | 06/01/2026 | 2 | GB-1411 | 66 | 07:37:25 | 07:55:20 | 07:58:44 | 08:00:15 | 07:59:37 | 08:03:44 |   |
| 48221 | 06/01/2026 | 2 | GB-1411 | 66 | 08:00:15 | 08:15:55 | 08:17:17 | 08:18:33 | 08:18:09 | 08:22:23 |   |
| 48222 | 06/01/2026 | 3 | HP-2012 | 48 | 07:55:23 | 08:18:52 | 08:20:30 | 08:21:51 | 08:23:10 | 08:27:27 |   |
| 48223 | 06/01/2026 | 1 | SS-1612 | 80 | 07:43:27 | 08:19:18 | 08:20:57 | 08:22:26 | 08:28:20 | 08:32:26 | sealer tape change |
| 48224 | 06/01/2026 | 2 | GB-1411 | 66 | 08:18:33 | 08:33:47 | 08:37:02 | 08:38:15 | 08:37:47 | 08:41:47 |   |
| 48225 | 06/01/2026 | 1 | SS-1612 | 80 | 08:22:26 | 08:36:25 | 08:38:54 | 08:40:45 | 08:42:29 | 08:46:52 |   |
| 48226 | 06/01/2026 | 3 | HP-2012 | 48 | 08:21:51 | 08:43:52 | 08:45:40 | 08:47:16 | 08:47:39 | 08:51:34 |   |
| 48227 | 06/01/2026 | 2 | GB-1411 | 66 | 08:38:15 | 08:53:25 | 08:55:12 | 08:56:50 | 08:55:59 | 09:00:19 |   |
| 48228 | 06/01/2026 | 1 | SS-1612 | 80 | 08:40:45 | 08:54:54 | 08:56:33 | 08:57:35 | 09:00:58 | 09:05:01 |   |
| 48229 | 06/01/2026 | 3 | HP-2012 | 48 | 08:47:16 | 09:09:52 | 09:11:06 | 09:12:45 | 09:11:59 | 09:16:08 |   |
| 48230 | 06/01/2026 | 2 | GB-1411 | 66 | 08:56:50 | 09:12:26 | 09:15:10 | 09:16:07 | 09:16:57 | 09:21:20 |   |
| 48231 | 06/01/2026 | 1 | SS-1612 | 80 | 08:57:35 | 09:12:41 | 09:15:38 | 09:16:38 | 09:22:03 | 09:26:21 |   |
| 48232 | 06/01/2026 | 2 | GB-1411 | 66 | 09:16:07 | 09:31:37 | 09:32:48 | 09:33:44 | 09:33:35 | 09:37:37 |   |
| 48233 | 06/01/2026 | 1 | SS-1612 | 80 | 09:16:38 | 09:33:06 | 09:35:15 | 09:37:00 | 09:38:37 | 09:42:41 |   |
| 48234 | 06/01/2026 | 3 | HP-2012 | 48 | 09:12:45 | 09:35:08 | 09:37:07 | 09:38:51 | 09:43:28 | 09:47:36 |   |
| 48235 | 06/01/2026 | 1 | SS-1612 | 80 | 09:37:00 | 09:50:41 | 09:52:19 | 09:53:58 | 09:53:11 | 09:57:19 |   |
| 48236 | 06/01/2026 | 2 | GB-1411 | 66 | 09:33:44 | 09:50:59 | 09:53:18 | 09:54:23 | 09:57:52 | 10:01:55 |   |
| 48237 | 06/01/2026 | 1 | SS-1612 | 80 | 09:53:58 | 10:08:42 | 10:10:31 | 10:11:47 | 10:11:22 | 10:15:48 |   |
| 48238 | 06/01/2026 | 2 | GB-1411 | 66 | 09:54:23 | 10:09:41 | 10:10:36 | 10:12:04 | 10:16:26 | 10:20:56 |   |
| 48239 | 06/01/2026 | 3 | HP-2012 | 48 | 09:38:51 | 10:21:22 | 10:23:00 | 10:24:03 | 10:23:40 | 10:27:50 | short on cases |
| 48240 | 06/01/2026 | 1 | SS-1612 | 80 | 10:11:47 | 10:25:13 | 10:28:38 | 10:30:10 | 10:29:10 | 10:33:45 |   |
| 48241 | 06/01/2026 | 2 | GB-1411 | 66 | 10:12:04 | 10:27:47 | 10:29:05 | 10:30:05 | 10:34:28 | 10:38:41 |   |
| 48242 | 06/01/2026 | 1 | SS-1612 | 80 | 10:30:10 | 10:43:08 | 10:44:17 | 10:45:15 | 10:44:50 | 10:49:06 |   |
| 48243 | 06/01/2026 | 3 | HP-2012 | 48 | 10:24:03 | 10:44:17 | 10:46:29 | 10:48:14 | 10:49:46 | 10:54:12 |   |
| 48244 | 06/01/2026 | 1 | SS-1612 | 80 | 10:45:15 | 10:59:22 | 11:01:15 | 11:02:33 | 11:01:52 | 11:06:04 |   |
| 48245 | 06/01/2026 | 3 | HP-2012 | 48 | 10:48:14 | 11:11:40 | 11:13:12 | 11:14:02 | 11:13:44 | 11:17:51 |   |
| 48246 | 06/01/2026 | 2 | GB-1411 | 66 | 10:30:05 | 11:09:48 | 11:13:32 | 11:14:33 | 11:18:53 | 11:23:07 | sealer tape change |
| 48247 | 06/01/2026 | 1 | SS-1612 | 80 | 11:02:33 | 11:16:16 | 11:18:31 | 11:20:05 | 11:23:46 | 11:27:56 |   |
| 48248 | 06/01/2026 | 2 | GB-1411 | 66 | 11:14:33 | 12:00:50 | 12:02:26 | 12:03:56 | 12:03:05 | 12:07:14 |   |
| 48249 | 06/01/2026 | 1 | SS-1612 | 80 | 11:20:05 | 12:03:37 | 12:04:17 | 12:05:24 | 12:07:50 | 12:12:19 |   |
| 48250 | 06/01/2026 | 3 | HP-2012 | 48 | 11:14:02 | 12:05:17 | 12:10:30 | 12:12:20 | 12:12:51 | 12:17:09 |   |
| 48251 | 06/01/2026 | 1 | SS-1612 | 80 | 12:05:24 | 12:21:24 | 12:23:13 | 12:24:18 | 12:23:46 | 12:27:56 |   |
| 48252 | 06/01/2026 | 3 | HP-2012 | 48 | 12:12:20 | 12:34:08 | 12:35:46 | 12:36:34 | 12:36:39 | 12:40:47 |   |
| 48253 | 06/01/2026 | 2 | GB-1411 | 66 | 12:03:56 | 12:37:06 | 12:39:01 | 12:40:02 | 12:41:35 | 12:45:48 | short on cases |
| 48254 | 06/01/2026 | 1 | SS-1612 | 80 | 12:24:18 | 12:38:17 | 12:40:19 | 12:41:09 | 12:46:26 | 12:50:21 |   |
| 48255 | 06/01/2026 | 1 | SS-1612 | 80 | 12:41:09 | 12:54:00 | 12:56:02 | 12:57:32 | 12:56:41 | 13:00:45 |   |
| 48256 | 06/01/2026 | 2 | GB-1411 | 66 | 12:40:02 | 12:55:24 | 12:57:34 | 12:58:44 | 13:01:43 | 13:05:52 |   |
| 48257 | 06/01/2026 | 3 | HP-2012 | 48 | 12:36:34 | 12:59:05 | 13:00:34 | 13:01:42 | 13:06:34 | 13:10:42 |   |
| 48258 | 06/01/2026 | 2 | GB-1411 | 66 | 12:58:44 | 13:13:28 | 13:14:36 | 13:15:48 | 13:15:27 | 13:19:30 |   |
| 48259 | 06/01/2026 | 1 | SS-1612 | 80 | 12:57:32 | 13:12:10 | 13:16:23 | 13:17:30 | 13:20:13 | 13:24:29 |   |
| 48260 | 06/01/2026 | 3 | HP-2012 | 48 | 13:01:42 | 13:22:58 | 13:26:21 | 13:27:47 | 13:27:00 | 13:31:15 |   |
| 48261 | 06/01/2026 | 1 | SS-1612 | 80 | 13:17:30 | 13:31:24 | 13:33:56 | 13:35:15 | 13:34:30 | 13:38:29 |   |
| 48262 | 06/01/2026 | 2 | GB-1411 | 66 | 13:15:48 | 13:31:31 | 13:34:11 | 13:35:07 | 13:39:24 | 13:43:32 |   |
| 48263 | 06/01/2026 | 1 | SS-1612 | 80 | 13:35:15 | 13:50:22 | 13:52:38 | 13:53:53 | 13:53:28 | 13:57:44 |   |
| 48264 | 06/01/2026 | 2 | GB-1411 | 66 | 13:35:07 | 13:52:26 | 13:55:32 | 13:57:11 | 13:58:37 | 14:02:34 |   |
| 48265 | 06/01/2026 | 3 | HP-2012 | 48 | 13:27:47 | 13:48:50 | 13:56:20 | 13:57:17 | 14:03:22 | 14:07:36 |   |
| 48266 | 06/01/2026 | 1 | SS-1612 | 80 | 13:53:53 | 14:07:21 | 14:10:12 | 14:12:00 | 14:10:57 | 14:15:12 |   |
| 48267 | 06/01/2026 | 2 | GB-1411 | 66 | 13:57:11 | 14:12:43 | 14:13:46 | 14:14:53 | 14:15:57 | 14:20:26 |   |
| 48268 | 06/01/2026 | 3 | HP-2012 | 48 | 13:57:17 | 14:20:01 | 14:24:55 | 14:26:02 | 14:25:40 | 14:29:51 |   |
| 48269 | 06/01/2026 | 1 | SS-1612 | 80 | 14:12:00 | 14:25:53 | 14:27:27 | 14:28:33 | 14:30:36 | 14:34:48 |   |

… (1,206 more rows in the original file)

## product\_master\_RevF.xlsx

[Open the file](inputs/product_master_RevF.xlsx) · Excel workbook, 6 KB

**Sheet: Products**

| Cerro Montoso Pumice Company - Cased Product Master |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev F   06/22/2026   Maintained by G. Jordan, Packaging   \|   Case dimensions are outside, taped, as filled (in.) |   |   |   |   |   |   |   |   |   |
| Pack line | Item | Description | Case L (in.) | Case W (in.) | Case H (in.) | Gross case wt (lb) | Target line rate (cases/min) | Status | Remarks |
| 1 | SS-1612 | Scouring stick, 4-pack hang card, 24/cs | 16 | 12 | 6 | 27 | 8.5 | Active |   |
| 1 | SS-1210 | Scouring stick, single, 36/cs | 12 | 10 | 7 | 18.5 | 10.5 | Active | Highest-volume item |
| 1 | SS-1608 | Pool &amp; tile stone, 12/cs | 16 | 8 | 6.5 | 22 | 9.5 | Active |   |
| 1 | SS-1006 | Toilet ring stick, 24/cs | 10 | 6 | 6 | 9.5 |   | Discontinued | Last run Nov 2025; die scrapped |
| 2 | GB-1610 | Griddle brick 8 x 4 x 3.5, 12/cs | 16 | 10 | 8 | 30.5 | 6 | Active |   |
| 2 | GB-1812 | Griddle brick heavy duty, 12/cs | 18 | 12 | 7 | 36.5 | 5 | Active | Case weight re-checked 5/19/26 |
| 2 | GB-1411 | Grill block w/ handle, 10/cs | 14 | 11 | 8 | 27.5 | 6.5 | Active |   |
| 3 | HP-2012 | Horticultural pumice 3/8 in., 7 x 5 lb pouch | 20 | 12 | 9 | 36 | 3.5 | Active |   |
| 3 | HP-2416 | Horticultural pumice 1/4 in., 4 x 11 lb bag | 24 | 16 | 8 | 45 | 2.5 | Active | Heaviest case in the building |
| 3 | HP-2014 | Cactus &amp; succulent mix, 13 x 3 lb pouch | 20 | 14 | 10 | 40 | 3 | Active | Mix carries added sand |
| 3 | HP-1612 | Bonsai top dress, 8/cs | 16 | 12 | 8 | 24 |   | Discontinued | Sold through Mar 2026 |
| Target line rate is the rate each line is to hold while running, after the 2025 cartoner rebuilds. Each line runs one item at a time; lines are scheduled independently. |   |   |   |   |   |   |   |   |   |
| Cases are RSC, C-flute, full-overlap tape top and bottom. Cases stay upright (tape seam up) at all times. |   |   |   |   |   |   |   |   |   |
| Items not listed as Active are kept for order history only. |   |   |   |   |   |   |   |   |   |
