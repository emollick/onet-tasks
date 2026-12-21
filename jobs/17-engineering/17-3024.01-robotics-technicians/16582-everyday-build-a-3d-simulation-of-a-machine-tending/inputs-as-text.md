# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HV-4410\_housing\_and\_gripper.pdf

[Open the file](inputs/HV-4410_housing_and_gripper.pdf) · PDF, 41 KB

```
--- page 1 of 2 ---
HARMON-LEAKE FLUID POWER
Jackson Valve Plant   |   Units mm, kg
HOUSING, 4-WAY VALVE, 65-45-12 DI
Handling envelope only, not for machining
HV-4410
REV D  2026-03-17
SHEET 1 OF 2
STATE
CONDITION
MASS
RAW
As cast, rust-brown
12.4
OP10
Top and bores cut
10.9
FIN
OP20 done, all faces
10.3
1. Envelope stays 200 x 150 x 120 in all three states.
2. Bottom pads locate the part in both fixtures; part
    is loaded in the same attitude throughout.
3. L axis lies along the gripper approach heading
    at every station.
4. Center of gravity within 5 mm of envelope center.
5. Show RAW, OP10 and FIN in different colors on
    any cell graphic (plant std. ME-STD-022).
FRONT
TOP
RIGHT SIDE
200 (L)
150 (W)
120 (H)
150
GRIP LAND, BOTH SIDES
100 LONG, CENTERED ON L AND H

--- page 2 of 2 ---
HARMON-LEAKE FLUID POWER
Jackson Valve Plant   |   Units mm, kg
DUAL GRIPPER, VH-3 CELL
Handling envelope only, not for machining
EOAT-118
REV A  2026-05-20
SHEET 2 OF 2
ITEM
VALUE
Adapter plate
Ø160 x 40
Body block
120 x 120 x 180
Gripper head (2)
120 x 160 x 100
Jaw (2 per head)
100 x 40 x 100
Jaw opening per side
15
Gripper mass, no parts
13.5 kg
Flange face to TCP
160
J6 axis to TCP
230
1. TCP is the envelope center of the gripped part.
2. A and B are identical, 180° apart about J6.
3. Jaws close across part width W.
4. Index A/B by turning J6 180°. Only at the ready
    point or on a transfer move.
GRIPPER B
(HIGH)
GRIPPER A
(LOW)
J6 / flange axis
160
230
230
200 PART
SIDE VIEW (J6 = 0, GRIPPER A LOW)
150 PART
230 OVER JAWS, CLOSED
END VIEW, FROM PART SIDE
```

## Norvane\_NV45-1.8\_datasheet.pdf

[Open the file](inputs/Norvane_NV45-1.8_datasheet.pdf) · PDF, 37 KB

```
NV45-1.8
NORVANE ROBOTICS
Six-axis articulated robot for machine tending and material handling
General
Controlled axes
6
Wrist payload
45 kg
Reach, J1 axis to wrist center
1,790 mm
Repeatability
±0.04 mm
Robot mass
545 kg
Mounting
Floor
Protection
IP67 wrist, IP65 body
Controller
NC-4, 480 V 3 ph
Axis
Range
Max speed
J1
±185°
175°/s
J2
-60° to +135°
165°/s
J3
-78° to +180°
175°/s
J4
±360°
250°/s
J5
±125°
250°/s
J6
±450°
360°/s
Wrist load limits
J4 moment
206 N·m
J5 moment
206 N·m
J6 moment
127 N·m
Axis conventions
J1: zero with arm pointing to the front of the base; positive counterclockwise seen from above.
J2: zero with upper arm vertical; positive leans the arm forward.
J3: zero with forearm at 90° to the upper arm, as shown; positive raises the wrist. Angle is relative to the upper arm.
J4: zero as shown.   J5: zero with flange axis in line with forearm.   J6: zero with flange dowel hole up.
NV45-1.8 Product Data  |  Doc 7714-EN Rev 06  |  Specifications subject to change without notice.
150
836
100
500
790
155
J1
J2
J3
J4
J5
J6
Shown at zero position, side view.
All dimensions mm.
Flange: ISO 9409-1-100-6-M8
Upper arm body  Ø180
Forearm body  Ø160
Wrist housing  Ø160
Turret swing radius, rear  330
```

## VH3-LAY-001\_revB.dxf

[Open the file](inputs/VH3-LAY-001_revB.dxf) · CAD drawing (DXF), 115 KB

```
Drawing with 281 objects on the layers 0, Defpoints, MACHINE, DOOR, FIXTURE, CONVEYOR, ROBOT, REACH, GUARD, BUILDING, PART, CENTER, DIM, TEXT, AUX
Text in the drawing:
M-101 (OP10A)
VT-500
M-102 (OP10B)
VT-500
M-103 (OP20)
VT-500
R-101
NV45-1.8
R1790 WRIST CENTER
R900 TRANSFER (TCP)
C-101 INFEED
12 POS @ 300
C-102 OUTFEED
14 POS @ 300
FLOW
FLOW
Q-101
SPC DRAWER
B-101 BLOW-OFF
GATE G-1
TUNNEL GUARD
TUNNEL GUARD
R-101 CTRL
HMI-1
COL J-7
COL K-7
AISLE LINE (4 IN. YELLOW)  -  AISLE B-12
X+
Y+
A
A
SECTION A-A  (M-103 SHOWN, M-101 AND M-102 SAME)
PART SEATED AT LOAD, BOTH GRIPPERS FULL. DRAWN OFFSET X+20000, Y-2000 FROM CELL DATUM.
FIN. FLOOR Z=0
M-103
SPINDLE TOOL NOSE,
DOOR-OPEN POSITION
HARMON-LEAKE FLUID POWER  -  JACKSON VALVE PLANT
VH-3 VALVE HOUSING CELL, GENERAL ARRANGEMENT
DWG VH3-LAY-001  REV B  2026-05-28
UNITS mm.  DATUM = ROBOT J1 AXIS AT FINISHED FLOOR.  X+ EAST, Y+ NORTH.
```

## VH3-LAY-001\_revB.pdf

[Open the file](inputs/VH3-LAY-001_revB.pdf) · PDF, 418 KB

```
--- page 1 of 2 ---
HARMON-LEAKE FLUID POWER
Jackson Valve Plant, Jackson, MS
Manufacturing Engineering
VH-3 VALVE HOUSING CELL
GENERAL ARRANGEMENT, PLAN
Units mm. Datum = robot J1 axis at finished floor.
DWG NO.
VH3-LAY-001
REV / DATE
B   2026-05-28
DRAWN / CHECKED
J. Zhou / D. Yoshida
SHEET
1 OF 2
NTS ON 11x17
REV B 2026-05-28: outfeed lengthened to 14 positions;
SPC drawer moved to south fence; blow-off booth added.
REV A 2026-04-30: first issue.
TAG
ITEM
R-101
Robot NV45-1.8, 500 mm riser
M-101
VT-500 drill/tap center, OP10A
M-102
VT-500 drill/tap center, OP10B
M-103
VT-500 drill/tap center, OP20
C-101
Infeed conveyor, 12 pos, top 850
C-102
Outfeed conveyor, 14 pos, top 850
B-101
Blow-off booth, opens NW
Q-101
SPC drawer, nest top 900
G-1
Interlocked gate, 900 clear, swings out
HMI-1
Operator station
R-101 CTRL
Robot controller
1. Guard fence 2000 high, 40 x 40 posts, bottom gap 150.
2. Dashed circles: R1790 = robot reach at wrist center,
    R900 = tool center radius for swings between stations.
3. Fence closes to machine enclosures at all corners.
4. Section A-A on sheet 2 applies to all three machines.
NOTES
N

--- page 2 of 2 ---
HARMON-LEAKE FLUID POWER
Jackson Valve Plant, Jackson, MS
Manufacturing Engineering
VH-3 VALVE HOUSING CELL
SECTION A-A
Units mm. Datum = robot J1 axis at finished floor.
DWG NO.
VH3-LAY-001
REV / DATE
B   2026-05-28
DRAWN / CHECKED
J. Zhou / D. Yoshida
SHEET
2 OF 2
NTS ON 11x17
```

## VH3-SOO-001\_rev2.docx

[Open the file](inputs/VH3-SOO-001_rev2.docx) · Word document, 39 KB

#### VH-3 Valve Housing Cell: Sequence of Operation

| Document    | VH3-SOO-001                                           |
|-------------|-------------------------------------------------------|
| Revision    | 2, June 5, 2026                                       |
| Prepared by | Juan Zhou, Manufacturing Engineering                  |
| Reviewed by | Dennis Yoshida, Controls; Hannah Abebe, EHS           |
| Related     | VH3-LAY-001 Rev B; VH3_cell_data.xlsx; EOAT-118 Rev A |

##### 1. What the cell does

One robot (R-101) tends three VT-500 drill/tap centers. Castings (HV-4410) arrive on infeed conveyor C-101. Each part gets OP10 on either M-101 or M-102, then OP20 on M-103. The robot blows off the finished part in B-101 and places it on outfeed conveyor C-102. Every tenth finished part goes to SPC drawer Q-101 instead.

The robot carries a dual gripper. Gripper A handles raw castings and finished parts. Gripper B handles OP10 parts. The gripper that is working is always the low one.

##### 2. Start condition

- All three machines empty, doors open, spindles up.

- Robot at the infeed ready point, gripper A low, both grippers empty.

- Infeed full, 12 castings. The operator keeps it topped up while the cell runs.

- Outfeed and SPC drawer empty. Finished parts are taken away before either fills.

##### 3. Normal cycle

The robot repeats these steps. It serves M-101 and M-102 in strict turn, M-101 first. It does not change the order if the other machine finishes early.

> 1\. Pick a casting at the infeed with gripper A.
>
> 2\. Go to the ready point of the OP10 machine whose turn it is. If it is still running, wait there until the door is fully open.
>
> 3\. Unload the OP10 part with B, back out, index, go in and load the casting with A, back out.
>
> 4\. Go to the M-103 ready point. If it is still running, wait there until the door is fully open.
>
> 5\. Unload the finished part with A, back out, index, go in and load the OP10 part with B, back out.
>
> 6\. Go to B-101 and blow off the finished part.
>
> 7\. Place the finished part on the outfeed with A. On every tenth finished part, place it in the SPC drawer instead.
>
> 8\. Return to the infeed.

A part counts as finished when step 7 is complete and the robot is back at the ready point.

##### 4. Start-up from empty

- If the OP10 machine is empty, the robot only loads it, then goes straight back to the infeed for the next casting. This happens once on each OP10 machine.

- On the first trip to M-103 there is nothing to unload. The robot loads the OP10 part, then goes straight back to the infeed.

- After that every trip is the normal cycle.

##### 5. Machine cycle

When the robot is back at the ready point the door closes, the program runs, and the door opens. The machine is ready for the robot when the door is fully open. Fixture clamp and unclamp are inside the robot load and unload times.

| State   | Meaning                                  | Stack light |
|---------|------------------------------------------|-------------|
| EMPTY   | No part in fixture, door open            | Off         |
| RUNNING | Door closing, machining, or door opening | Green       |
| READY   | Cycle done, door open, waiting for robot | Amber       |
| LOADING | Robot unloading or loading               | Amber       |

##### 6. Interlocks

- Robot does not pass the ready point of a machine until its door-open switch is made.

- Machine door does not close until the robot reports clear at the ready point.

- Spindle is at its door-open height before the door opens.

- C-101 and C-102 do not index while the robot is between the ready point and the work point.

- Gate G-1 open stops the robot and drops power to both conveyors. Machines finish their cycle with doors closed.

##### 7. Revision record

| Rev | Date       | Change                                                                                                                                  | By      |
|-----|------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1   | 2026-05-06 | First issue                                                                                                                             | J. Zhou |
| 2   | 2026-06-05 | SPC check changed from every 20th to every 10th part at request of Quality (T. Sorensen). Blow-off moved out of the machine into B-101. | J. Zhou |

## VH3\_cell\_data.xlsx

[Open the file](inputs/VH3_cell_data.xlsx) · Excel workbook, 11 KB

**Sheet: Equipment**

| VH-3 CELL EQUIPMENT LIST |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Units mm and degrees. X, Y = center of footprint from robot J1 axis at finished floor. X+ east, Y+ north, Z+ up. Matches VH3-LAY-001 Rev B. |   |   |   |   |   |   |   |   |   |
| W is across the front before rotation, D is front to back. Rotation is counterclockwise from above. |   |   |   |   |   |   |   |   |   |
| Tag | Item | X | Y | Rot | W | D | H | Base Z | Remarks |
| R-101 | Robot, Norvane NV45-1.8 | 0 | 0 | 0 |   |   |   | 500 | On riser. J1 zero faces north (Y+) |
| R-101R | Robot riser, steel | 0 | 0 | 0 | 600 | 600 | 500 | 0 | Anchored |
| M-101 | VT-500 drill/tap center, OP10A | -2350 | 0 | 90 | 1640 | 2400 | 2350 | 0 | Door faces east |
| M-102 | VT-500 drill/tap center, OP10B | 0 | 2350 | 0 | 1640 | 2400 | 2350 | 0 | Door faces south |
| M-103 | VT-500 drill/tap center, OP20 | 2350 | 0 | -90 | 1640 | 2400 | 2350 | 0 | Door faces west |
| C-101 | Infeed roller conveyor, powered | -650 | -2850 | 0 | 400 | 3700 | 850 | 0 | 12 positions at 300 pitch, runs north, pick at north end |
| C-102 | Outfeed roller conveyor, powered | 650 | -3150 | 0 | 400 | 4300 | 850 | 0 | 14 positions at 300 pitch, runs south, place at north end |
| B-101 | Blow-off booth | 1250 | -1250 | 45 | 480 | 480 | 1900 | 0 | Open to NW, opening 440 wide, Z 700 to 1750 |
| Q-101 | SPC drawer cabinet | 0 | -1500 | 0 | 600 | 800 | 900 | 0 | Nest on top of drawer, drawer pulls south |
| G-1 | Access gate | -1800 | -1350 | 90 | 900 | 40 | 2000 | 0 | Hinge at north post, swings out, interlocked |
| HMI-1 | Operator station | 1750 | -2350 | 0 | 300 | 300 | 1500 | 0 |   |
| R-101C | Robot controller NC-4 | 1900 | 1700 | 0 | 800 | 600 | 1400 | 0 | Outside fence |
| FNC | Guard fence |   |   |   |   |   | 2000 | 0 | Run per VH3-LAY-001. 40 x 40 posts, mesh panels |
| TNL | Conveyor tunnel guards (2) |   |   |   | 460 | 400 | 1250 | 0 | Y -1900 to -2300 over C-101 and C-102. Open ends |
| VT-500 machine detail (M-101, M-102, M-103 alike) |   |   |   |   |   |   |   |   |   |
| No. | Feature | Value |   |   |   |   |   |   |   |
| 1 | Enclosure, W x D x H | 1640 x 2400 x 2350 |   |   |   |   |   |   |   |
| 2 | Front face to fixture center, measured into machine | 600 |   |   |   |   |   |   |   |
| 3 | Door opening, width | 760, on machine centerline |   |   |   |   |   |   |   |
| 4 | Door opening, sill to header | Z 850 to Z 1800 |   |   |   |   |   |   |   |
| 5 | Door type | Two leaves, 380 wide each, slide apart behind front panel |   |   |   |   |   |   |   |
| 6 | Work chamber, W x D | 1200 x 1240, from 60 behind front face |   |   |   |   |   |   |   |
| 7 | Table, W x D, top at | 700 x 420, top Z 820 |   |   |   |   |   |   |   |
| 8 | Fixture base, W x D x H | 360 x 320 x 130, Z 820 to 950 |   |   |   |   |   |   |   |
| 9 | Locating pads (4) | 50 x 50 x 50, top Z 1000 |   |   |   |   |   |   |   |
| 10 | Spindle / tool, door-open position | Ø120, lowest point Z 1780, on fixture center |   |   |   |   |   |   |   |
| 11 | Stack light | Rear left corner of roof. Green = in cycle, amber = waiting for robot |   |   |   |   |   |   |   |

**Sheet: Stations**

| STATION POINTS FOR TOOL CENTER (TCP) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Units mm. TCP = center of the part in whichever gripper is low. Flange axis is level at every point and points along the heading. |   |   |   |   |   |   |   |   |   |   |   |
| Heading in degrees, 0 = east (X+), 90 = north (Y+). Swings between stations are made ready point to ready point at about R900, Z 1160. |   |   |   |   |   |   |   |   |   |   |   |
| From ready go to approach, then down to work. Leave by the same way. |   |   |   |   |   |   |   |   |   |   |   |
| Code | Station | Ready X | Ready Y | Ready Z | Approach X | Approach Y | Approach Z | Work X | Work Y | Work Z | Heading |
| IN | C-101 pick position | -400 | -800 | 1160 | -650 | -1200 | 1160 | -650 | -1200 | 910 | 270 |
| 10A | M-101 fixture | -900 | 0 | 1160 | -1750 | 0 | 1160 | -1750 | 0 | 1060 | 180 |
| 10B | M-102 fixture | 0 | 900 | 1160 | 0 | 1750 | 1160 | 0 | 1750 | 1060 | 90 |
| 20 | M-103 fixture | 900 | 0 | 1160 | 1750 | 0 | 1160 | 1750 | 0 | 1060 | 0 |
| BO | B-101 blow-off point | 636 | -636 | 1160 | 1200 | -1200 | 1160 | 1200 | -1200 | 1160 | 315 |
| OUT | C-102 place position | 400 | -800 | 1160 | 650 | -1200 | 1160 | 650 | -1200 | 910 | 270 |
| SPC | Q-101 drawer nest | 0 | -900 | 1160 | 0 | -1350 | 1160 | 0 | -1350 | 960 | 270 |

**Sheet: Timing**

| SEQUENCE TIMES, SECONDS |   |   |   |   |
|---|---|---|---|---|
| Robot times: study on VH-1 cell, 2026-05-19, D. Yoshida, adjusted for VH-3 distances. Machine times: tooling trials. |   |   |   |   |
| Robot transfer moves, ready point to ready point |   |   |   |   |
| Step | Move | Seconds | Gripper index |   |
| T01 | Infeed to M-101 | 1.8 | Index to B low on the way if machine holds a part; stay A low on first load |   |
| T02 | Infeed to M-102 | 2.4 | Index to B low on the way if machine holds a part; stay A low on first load |   |
| T03 | M-101 to Infeed | 1.8 | Start-up only |   |
| T04 | M-102 to Infeed | 2.4 | Start-up only |   |
| T05 | M-101 to M-103 | 2.8 | Stay A low if M-103 holds a part; index to B low on first load |   |
| T06 | M-102 to M-103 | 2 | Stay A low if M-103 holds a part; index to B low on first load |   |
| T07 | M-103 to Blow-off | 1.8 | Index to A low on the way |   |
| T08 | Blow-off to Outfeed | 1.5 |   |   |
| T09 | Blow-off to SPC drawer | 2 | Every 10th part |   |
| T10 | Outfeed to Infeed | 3.2 | J1 goes the long way round by the north |   |
| T11 | SPC drawer to Infeed | 3.4 | Every 10th part |   |
| T12 | M-103 to Infeed | 2.8 | Start-up only. Index to A low on the way |   |
| Robot work at stations |   |   |   |   |
| Step | Work | Seconds | Remarks |   |
| W01 | Pick casting at infeed, gripper A | 4 | Ready point back to ready point |   |
| W02 | Enter machine, ready to approach | 1.8 |   |   |
| W03 | Unload: down, grip, fixture unclamp, up | 3.6 |   |   |
| W04 | Back out to ready point | 1.8 |   |   |
| W05 | Index J6 180° at ready point | 1.2 |   |   |
| W06 | Load: down, fixture clamp, release, up | 4.6 |   |   |
| W07 | Blow-off, in, blow and out | 10 | Ready to ready. 8.0 s air |   |
| W08 | Place at outfeed, gripper A | 3.8 | Ready to ready |   |
| W09 | Place in SPC drawer, gripper A | 5 | Ready to ready |   |
| Machine visit totals |   |   |   |   |
| Code | Visit | Seconds | Steps |   |
| EX | Full exchange, machine holds a part | 16.6 | W02+W03+W04+W05+W02+W06+W04 |   |
| LO | First load, machine empty | 8.2 | W02+W06+W04 |   |
| Machine times |   |   |   |   |
| Tag | Program | Door close | Machining | Door open |
| M-101 | OP10, tooling trial 2026-05-14 | 2 | 186 | 2 |
| M-102 | OP10, same program | 2 | 186 | 2 |
| M-103 | OP20, tooling trial 2026-05-15 | 2 | 74 | 2 |
| Conveyors |   |   |   |   |
| Tag | Event | Seconds | Remarks |   |
| C-101 | Index one position | 3 | Starts when robot is back at ready point after a pick |   |
| C-102 | Index one position | 3 | Starts when robot is back at ready point after a place |   |
