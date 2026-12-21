# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Boudreaux\_cell2\_ideas.eml

[Open the file](inputs/Boudreaux_cell2_ideas.eml) · email, 1 KB

```
From: Christopher Boudreaux <chris@copperbasinsurfaces.com>
To: Arjun Walsh <arjun@copperbasinsurfaces.com>
Date: Fri, 13 Nov 2026 15:36:40 -0800
Subject: Marisol slab - few thoughts before you program it

Arjun

Layla says you have the Marisol program. I looked at the layout over lunch and 37 is going to be tight. What I would do:

1. Saw everything first while the jet pump comes up to pressure, then change once to the jet and do sinks, holes and whatever corners the saw could not get. One head change that way.

2. Top of the vanity and top of the desk are on the same line. Run them in one pass. Same for bar top and leg along the back.

3. Sinks are the big one, near 5 min each at 12. Run them at 20. I timed that on the Henderson job at 2:54 a sink. The polish guys clean up the rest.

4. Start off the edge of the slab where you can. Plunging in air is nothing, plunging in stone is 11 seconds every time.

Reject slab is on the rack for Wednesday. It is full size, has a resin spot about the middle. I am on Cell 2 all week, so whatever you want me to watch for when we run it, write it down and I will do it.

Chris
```

## Cell2\_Calendar\_Nov-Dec.xlsx

[Open the file](inputs/Cell2_Calendar_Nov-Dec.xlsx) · Excel workbook, 6 KB

**Sheet: Cell 2**

| CELL 2 CALENDAR - cutting minutes after start-up, breaks and wash-down |   |   |   |
|---|---|---|---|
| Date | Day | Minutes for MR-2261 | Note |
| 2026-11-16 | Mon | 0 | CB-2254 sills, cell booked all day |
| 2026-11-17 | Tue | 0 | CB-2254 sills, cell booked all day |
| 2026-11-18 | Wed | 0 | AM: CB-2249 remakes. PM: cell free for MR-2261 prove-out on the reject slab |
| 2026-11-19 | Thu | 400 | MR-2261 |
| 2026-11-20 | Fri | 400 | MR-2261 |
| 2026-11-21 | Sat | 0 | Closed. 400 min could be opened on overtime if Layla signs it by noon Thu 11/19 |
| 2026-11-22 | Sun | 0 | Closed |
| 2026-11-23 | Mon | 400 | MR-2261 |
| 2026-11-24 | Tue | 400 | MR-2261 |
| 2026-11-25 | Wed | 240 | MR-2261, early close |
| 2026-11-26 | Thu | 0 | Closed, Thanksgiving |
| 2026-11-27 | Fri | 0 | Closed |
| 2026-11-28 | Sat | 0 | Closed. Crew off, no overtime |
| 2026-11-29 | Sun | 0 | Closed |
| 2026-11-30 | Mon | 400 | MR-2261 |
| 2026-12-01 | Tue | 400 | MR-2261 |
| 2026-12-02 | Wed | 400 | MR-2261 |
| 2026-12-03 | Thu | 320 | MR-2261 until 2:00, then pump service |
| 2026-12-04 | Fri | 0 | CB-2270 starts, deposit paid, will not move |
|   | Total | 3360 |   |
| Last MR-2261 slab has to be off the cell by close Thu 12/3 to make the polish line and the 12/11 truck. |   |   |   |
| Table swap between slabs is 3 min. Loading is done on the other table while the cell cuts. |   |   |   |
| A slab that cannot be finished before close is not started. Nothing sits half cut overnight. |   |   |   |

## Cell2\_Path\_Programming\_Guide\_PG-2.pdf

[Open the file](inputs/Cell2_Path_Programming_Guide_PG-2.pdf) · PDF, 51 KB

```
--- page 1 of 3 ---
PG-2 rev 5   Cell 2 Path Programming Guide
page 1
Cell 2 Saw/Jet Robot
Path Programming Guide, document PG-2, revision 5, 14 September 2026
Prepared for Copper Basin Surfaces by Alexander Patterson, Sierra Vista Automation. Covers path files for Tables A
and B. Operation, lockout and maintenance are in separate manuals.
1. The cell
A six-axis robot on a pedestal behind two fixed tables carries a combined head: a 16 in bridge-type saw on one side
and an abrasive waterjet on the other. Only one tool works at a time. The head indexes to change tools. The robot
cuts on one table while the other is unloaded and loaded behind its own gate.
The controller runs a path file line by line and works out the joint motion itself. It checks travel limits and the file
format. It does not check the path against the slab, the parts, the stops or the clamps, and it applies no offset
for blade or jet width. The file is the path of the tool centre.
2. Coordinates and tool point
Inches. X runs along the 130 in side of the slab, Y along the 65 in side, 0,0 at the slab corner located by the stops
(see the table setup sheet). Z 0 is the top of the sacrificial board, so the underside of the slab is Z 0 and the top of a
3 cm slab is Z 1.18.
Word
Saw
Jet
X, Y
Point on the top face of the slab, on the centre plane of the
blade, directly under the arbor
Point on the top face of the slab, on the axis of the jet
Z
Lowest point of the blade
Nozzle tip
C
Direction of travel: 0 = +X, 90 = +Y, 180 = -X, -90 = -Y
Same. Matters only when B is not 0
B
0 to +47. Positive swings the bottom of the blade to the
LEFT of travel. The saw cannot tilt the other way, the motor
is in the road
-47 to +47. Positive swings the bottom of the jet to the
LEFT of travel
Figure 1. Looking along the direction of travel.
3. Limits
Item
Limit
X travel of tool point
-8 to 138
Y travel of tool point
-8 to 73 when cutting, 80 at HOME

--- page 2 of 3 ---
PG-2 rev 5   Cell 2 Path Programming Guide
page 2
Item
Limit
C axis
-95 to +185. Hoses wind up past this
RAPID height, both tools
Z 3.50 or higher
Saw depth for a through cut
Z -0.125, straight or tilted. Do not program lower, the board grid is below
Jet stand-off while cutting or piercing
Z 1.28 on 3 cm
Distance from any stop or clamp
Keep every part of the blade and the jet 0.5 in or more away, measured in plan
4. Path file
Comma separated text, one header row, 13 columns, one move per row:
SEQ,TOOL,MOVE,X,Y,Z,C,B,F,I,J,PART,NOTE
SEQ counts up in tens. TOOL is SAW or JET. F is feed in inches per minute and is given only on feed and arc
moves. PART and NOTE are free text without commas and are shown on the pendant. Leave a column empty when
it does not apply.
MOVE
What the cell does
TOOL
Parks the working tool and brings in the one named in TOOL. Needed for the first tool as well
RAPID
Moves over the slab at clearance height to X,Y. C and B may change on a RAPID and nowhere else
PLUNGE
Saw only. Takes the running blade straight down to Z at X,Y. Slows by itself for stone
FEED
Straight cut to X,Y at F. With the saw, the line has to run in the direction C
ARCCW, ARCCCW
Jet only. Arc to X,Y about centre I,J (absolute). End point equal to start point gives a full circle
RETRACT
Saw only. Straight up to Z
PIERCE
Jet only. Comes down, opens the jet and pierces. Every jet cut starts with one, including a cut that starts
off the slab or in an open kerf
JETOFF
Closes the jet and lifts to Z
HOME
Last line of the file. X 65, Y 80, Z 30
Water for both tools is interlocked and is not in the file. A sample file from cell acceptance,
Cell2_path_format_example.csv, shows the format. It has no other meaning.
5. Cycle time
Cycle time is from the first line to HOME. These figures were set against the stopwatch at acceptance and come
within about one percent of the real cell. Add them up line by line.
MOVE
Time
TOOL
25 s each
RAPID and HOME
Straight-line XY distance at 1200 in/min, plus 1 s. Add 2 s if C or B changes
PLUNGE
11 s. If the whole blade is at least 0.25 in clear of the slab at that point, 1 s
FEED, ARC
Length divided by F
RETRACT
1 s
PIERCE
14 s
JETOFF
2 s
Start position for the first RAPID is HOME with C 0 and B 0.

--- page 3 of 3 ---
PG-2 rev 5   Cell 2 Path Programming Guide
page 3
6. Modes
The cell is fully fenced with interlocked gates. AUTO runs only with both robot-side gates shut. T1 holds the tool
point to 250 mm/s (about 10 in/s) with the enabling switch held. The pendant can single-step a file, add a Z offset to
a whole file, and run it with saw and jet switched off. These are set on the pendant and not in the file.
7. Revisions
Rev
Date
Change
3
02/11/2026
Jet tilt opened to both sides after hose re-route
4
06/30/2026
Pierce time 11 s to 14 s, new low-pressure ramp
5
09/14/2026
Rapid height lowered from 5.00 to 3.50. Clamps changed to low profile
```

## Cell2\_TableB\_Setup\_SU-2B-07.pdf

[Open the file](inputs/Cell2_TableB_Setup_SU-2B-07.pdf) · PDF, 31 KB

```
S1
S2
S3
C1
C2
C3
C4
+X
+Y
0,0
SLAB 130 x 65
finished face up
operator gate side
robot side
ID
Type
Bears on
Position along edge
S1
Fixed stop
long edge, Y = 0
X 56.0 to 60.0
S2
Fixed stop
long edge, Y = 0
X 108.0 to 112.0
S3
Fixed stop
short edge, X = 0
Y 16.5 to 20.5
C1
Side clamp
long edge, Y = 65
X 28.0 to 32.0
C2
Side clamp
long edge, Y = 65
X 94.0 to 98.0
C3
Side clamp
short edge, X = 130
Y 8.0 to 12.0
C4
Side clamp
short edge, X = 130
Y 48.0 to 52.0
CELL 2 - TABLE B SETUP, JUMBO SLAB
Sheet SU-2B-07   Rev D   10/19/2026   W. Crabtree, maintenance        inches, not to scale
1. Stops and clamps are hardened steel. They bear on the slab edge
    and stand 1.00 above the board, 3.0 out from the slab edge.
2. Stops are bolted down and locate the slab. Clamps push it to the
    stops. All seven stay in place for the whole program.
3. Board is 1 in sacrificial, flat, runs 5 in past the slab all round.
    Top of board is Z 0.  Slab sits by its own weight, about 860 lb.
4. No vacuum hold-down and no part pick-off on this cell. Nothing
    comes off the table until the program ends and the gate opens.
5. Same setup on Table A, mirrored by the controller.
```

## Cell2\_Tooling\_Card.xlsx

[Open the file](inputs/Cell2_Tooling_Card.xlsx) · Excel workbook, 7 KB

**Sheet: Saw and jet**

| CELL 2 TOOLING CARD - 3 cm quartz        Rev 11/02/2026  C. Boudreaux |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Remarks |
| SAW |   |   |   |
| Blade | 16.00 | in dia | Silent core, continuous rim, quartz. Program for 16.00. |
| Blade change-out | 15.5 | in dia | Cell re-zeros arbor height at every touch-off, blade low point stays right. |
| Saw kerf | 0.16 | in | Measured square to the blade |
| Max depth in one pass | 2.25 | in | Along the blade. One pass for 3 cm, straight or 45. |
| Arbor speed | 1650 | rpm | Set on the head, not in the path file |
| Plunge into stone | 11 | s | From clearance to full depth |
| JET |   |   |   |
| Pressure / orifice / nozzle | 58 ksi / .014 / .040 |   |   |
| Jet kerf | 0.045 | in | Measured square to the jet |
| Abrasive | 80 mesh, 1.1 | lb/min |   |
| Pierce | 14 | s | Low-pressure ramp. Quartz will blow a chip about 3/8 across at the top face around a pierce. |

**Sheet: Feeds**

| Feeds, 3 cm quartz (inches per minute) |   |   |   |
|---|---|---|---|
| Cut | Saw | Jet | Remarks |
| Class A edge, square | 70 | 12 | Jet striation about .010 deep |
| Class B edge, square | 100 | 20 | Jet striation about .035 deep |
| Waste, no finished edge | 100 | 20 |   |
| Class A-45, mitre | 40 | 8 | Feed at the finished face |
| Pass touching edges of two classes: use the slower feed wherever the slower class is under the arbor. The feed can change during a pass. |   |   |   |

## Cell2\_path\_format\_example.csv

[Open the file](inputs/Cell2_path_format_example.csv) · CSV table, 1 KB

| SEQ | TOOL | MOVE | X | Y | Z | C | B | F | I | J | PART | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | SAW | TOOL |   |   |   |   |   |   |   |   |   | acceptance coupon - saw slot |
| 20 | SAW | RAPID | 10.0000 | 20.0000 | 3.5000 | 0 | 0 |   |   |   | TEST |   |
| 30 | SAW | PLUNGE | 10.0000 | 20.0000 | -0.1250 | 0 | 0 |   |   |   | TEST |   |
| 40 | SAW | FEED | 34.0000 | 20.0000 | -0.1250 | 0 | 0 | 100 |   |   | TEST |   |
| 50 | SAW | RETRACT | 34.0000 | 20.0000 | 3.5000 | 0 | 0 |   |   |   | TEST |   |
| 60 | JET | TOOL |   |   |   |   |   |   |   |   |   | acceptance coupon - 4 in disc |
| 70 | JET | RAPID | 52.0000 | 17.0000 | 3.5000 | 0 | 0 |   |   |   | TEST |   |
| 80 | JET | PIERCE | 52.0000 | 17.0000 | 1.2800 | 0 | 0 |   |   |   | TEST |   |
| 90 | JET | FEED | 52.0000 | 17.9775 | 1.2800 | 0 | 0 | 20 |   |   | TEST |   |
| 100 | JET | ARCCW | 52.0000 | 17.9775 | 1.2800 | 0 | 0 | 20 | 52.0000 | 20.0000 | TEST | full circle |
| 110 | JET | JETOFF | 52.0000 | 17.9775 | 3.5000 | 0 | 0 |   |   |   | TEST |   |
| 120 | JET | HOME | 65.0000 | 80.0000 | 30.0000 |   |   |   |   |   |   |   |

## FW\_Marisol\_T2\_layout\_approval.eml

[Open the file](inputs/FW_Marisol_T2_layout_approval.eml) · email, 2 KB

```
From: Bernice Contreras <bernice@copperbasinsurfaces.com>
To: Arjun Walsh <arjun@copperbasinsurfaces.com>
Date: Wed, 11 Nov 2026 08:47:12 -0800
Subject: FW: Marisol Tower 2 - king suite slab layout R3

Morning Arjun,

R3 is signed, so this is the one to program from. DXF and the signed PDF are in the job folder. Thread below for what Gabriel cares about.

If anything on it has to change, even by an eighth, it becomes R4 and goes back to him for initials. He has been turning these around in two working days.

Bernice


-----Original Message-----
From: Maxine Lopez <mlopez@larkspurinteriors.com>
Sent: Tuesday, November 10, 2026 4:21 PM
To: Bernice Contreras
Cc: Layla Murphy
Subject: RE: Marisol Tower 2 - king suite slab layout R3

Bernice,

Gabriel signed R3 this afternoon, scan attached. He is happy with the nightstand moving over and with the side splashes turned 90 to the vein, nobody will read it on a 4 inch piece.

Dates have not moved on our side. All 84 suites on the truck Friday December 11. The hotel has the floor crews booked behind you, so please hold it.

Maxine Lopez
Project Manager, Larkspur Hospitality Interiors


-----Original Message-----
From: Gabriel Collins <gcollins@larkspurinteriors.com>
Sent: Tuesday, November 10, 2026 3:58 PM
To: Maxine Lopez
Subject: RE: Marisol Tower 2 - king suite slab layout R3

Approved. Two things I look at: the vein has to run off the bar top and down the leg without a break (P2 to P3), and the backsplash has to come from right under the vanity (P4 to P1). Keep those pairs exactly as they are. The rest is filler to me, but I do want to see any change before it is cut.

G.


-----Original Message-----
From: Bernice Contreras
Sent: Friday, November 6, 2026 2:15 PM
To: Maxine Lopez
Cc: Layla Murphy
Subject: Marisol Tower 2 - king suite slab layout R3

Hi Maxine,

R3 attached. The nightstand is now over by the side splashes as you asked, and everything for one suite comes out of one slab. R2 needed a second slab for the sills, so this saves about 14 slabs on the job.

Best,
Bernice
```

## MR-2261\_Layout\_R3.dxf

[Open the file](inputs/MR-2261_Layout_R3.dxf) · CAD drawing (DXF), 86 KB

```
Drawing with 58 objects on the layers 0, Defpoints, SLAB, PARTS, MITRE, CUTOUTS, PART_TEXT, EDGE_ID, DIMS, TITLE
Text in the drawing:
P1  VANITY TOP, DOUBLE BOWL
P2  WET BAR TOP
P3  WET BAR WATERFALL LEG
P4  VANITY BACKSPLASH
P5  WET BAR BACKSPLASH
P7  DESK TOP
P8  WINDOW SILL
P9  VANITY SIDE SPLASH, LEFT
P10  VANITY SIDE SPLASH, RIGHT
P11  NIGHTSTAND TOP
MR-2261  THE MARISOL, TOWER 2 - KING SUITE STONE, ONE SLAB PER SUITE
LAYOUT R3   11/06/2026   DRAWN B. CONTRERAS   UNITS INCHES   FINISHED FACE UP
SLAB 3 CM QUARTZ "PALE MESA VEIN"  130 x 65 NOMINAL.  0,0 = LOWER LEFT CORNER OF SLAB AS LAID ON TABLE B.
PART OUTLINES ARE CUT SIZE AT THE FINISHED FACE.  EDGE CLASSES: SEE PART SCHEDULE.   NO P6 ON THIS JOB.
```

## MR-2261\_Layout\_R3\_signed.pdf

[Open the file](inputs/MR-2261_Layout_R3_signed.pdf) · PDF, 120 KB

```
APPROVED FOR CUTTING
G. Collins   11/10/26
vein P2 > P3 and P1 / P4 as shown
```

## MR-2261\_Part\_Schedule.xlsx

[Open the file](inputs/MR-2261_Part_Schedule.xlsx) · Excel workbook, 10 KB

**Sheet: Parts**

| MR-2261  The Marisol, Tower 2 - king suite stone.  Part schedule, matches layout R3 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part | Description | Location | Length X (in) | Width Y (in) | Lower left X | Lower left Y | Qty per slab | Qty total | Weight (lb) |
| P1 | Vanity top, double bowl | Bath | 72 | 22.5 | 1.5 | 41.5 | 1 | 84 | 166 |
| P2 | Wet bar top | Wet bar | 56 | 26 | 1.5 | 1.5 | 1 | 84 | 138 |
| P3 | Wet bar waterfall leg | Wet bar | 35 | 26 | 58 | 1.5 | 1 | 84 | 93 |
| P4 | Vanity backsplash | Bath | 72 | 4 | 1.5 | 37.34 | 1 | 84 | 29 |
| P5 | Wet bar backsplash | Wet bar | 44 | 4 | 26 | 30.75 | 1 | 84 | 18 |
| P7 | Desk top | Living | 50 | 24 | 76 | 40 | 1 | 84 | 123 |
| P8 | Window sill | Bedroom | 32 | 8 | 96.5 | 1.5 | 1 | 84 | 26 |
| P9 | Vanity side splash, left | Bath | 4 | 22.5 | 97 | 12 | 1 | 84 | 9 |
| P10 | Vanity side splash, right | Bath | 4 | 22.5 | 101.16 | 12 | 1 | 84 | 9 |
| P11 | Nightstand top | Bedroom | 17 | 18 | 109 | 12 | 1 | 84 | 31 |
| Sizes are cut sizes at the finished face. Polishing stock is already in them. |   |   |   |   |   |   |   |   |   |
| P2 is overall size. It has a 12 x 9 notch at its upper left for the column. Finished column casing is 11-1/2 x 8-1/2. |   |   |   |   |   |   |   |   |   |
| P3 drops to the floor off the right end of P2. |   |   |   |   |   |   |   |   |   |
| 84 suites, one slab per suite. 3 cm quartz, 1.18 in. Mill tolerance on thickness is inside what the saw setting allows for. |   |   |   |   |   |   |   |   |   |

**Sheet: Edges**

| Edges, named by side as the part lies on the layout |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Part | Edge | From X | From Y | To X | To Y | Length (in) | Class (QS-07) | Where it goes / finish |
| P1 | lower | 1.5 | 41.5 | 73.5 | 41.5 | 72 | A | Front, flat polish 1/8 ease |
| P1 | right | 73.5 | 41.5 | 73.5 | 64 | 22.5 | B | To wall, caulked |
| P1 | upper | 1.5 | 64 | 73.5 | 64 | 72 | B | To wall, under backsplash |
| P1 | left | 1.5 | 41.5 | 1.5 | 64 | 22.5 | A | Open end, flat polish |
| P2 | lower | 1.5 | 1.5 | 57.5 | 1.5 | 56 | A | Guest side, flat polish |
| P2 | right | 57.5 | 1.5 | 57.5 | 27.5 | 26 | A-45 | 45° undercut, waterfall joint to P3 |
| P2 | upper | 13.5 | 27.5 | 57.5 | 27.5 | 44 | B | To wall, under backsplash |
| P2 | left | 1.5 | 1.5 | 1.5 | 18.5 | 17 | A | Open end, flat polish |
| P2 | notch vert. | 13.5 | 18.5 | 13.5 | 27.5 | 9 | B | Column casing, caulked |
| P2 | notch horiz. | 1.5 | 18.5 | 13.5 | 18.5 | 12 | B | Column casing, caulked |
| P3 | lower | 58 | 1.5 | 93 | 1.5 | 35 | A | Guest side, flat polish |
| P3 | right | 93 | 1.5 | 93 | 27.5 | 26 | B | Floor, on shims |
| P3 | upper | 58 | 27.5 | 93 | 27.5 | 35 | A | Service side, flat polish |
| P3 | left | 58 | 1.5 | 58 | 27.5 | 26 | A-45 | 45° undercut, waterfall joint to P2 |
| P4 | lower | 1.5 | 37.34 | 73.5 | 37.34 | 72 | A | Exposed top edge, polish |
| P4 | right | 73.5 | 37.34 | 73.5 | 41.34 | 4 | B | Butts side splash |
| P4 | upper | 1.5 | 41.34 | 73.5 | 41.34 | 72 | B | Sits on vanity |
| P4 | left | 1.5 | 37.34 | 1.5 | 41.34 | 4 | A | Open end, polish |
| P5 | lower | 26 | 30.75 | 70 | 30.75 | 44 | B | Sits on bar top |
| P5 | right | 70 | 30.75 | 70 | 34.75 | 4 | A | Open end, polish |
| P5 | upper | 26 | 34.75 | 70 | 34.75 | 44 | A | Exposed top edge, polish |
| P5 | left | 26 | 30.75 | 26 | 34.75 | 4 | B | To column casing |
| P7 | lower | 76 | 40 | 126 | 40 | 50 | A | Front, flat polish |
| P7 | right | 126 | 40 | 126 | 64 | 24 | B | To wall |
| P7 | upper | 76 | 64 | 126 | 64 | 50 | B | To wall |
| P7 | left | 76 | 40 | 76 | 64 | 24 | A | Open end, flat polish |
| P8 | lower | 96.5 | 1.5 | 128.5 | 1.5 | 32 | A | Room side, flat polish |
| P8 | right | 128.5 | 1.5 | 128.5 | 9.5 | 8 | B | To jamb |
| P8 | upper | 96.5 | 9.5 | 128.5 | 9.5 | 32 | B | To window frame |
| P8 | left | 96.5 | 1.5 | 96.5 | 9.5 | 8 | B | To jamb |
| P9 | lower | 97 | 12 | 101 | 12 | 4 | B | To wall |
| P9 | right | 101 | 12 | 101 | 34.5 | 22.5 | B | Sits on vanity |
| P9 | upper | 97 | 34.5 | 101 | 34.5 | 4 | A | Front end, polish |
| P9 | left | 97 | 12 | 97 | 34.5 | 22.5 | A | Exposed top edge, polish |
| P10 | lower | 101.16 | 12 | 105.16 | 12 | 4 | B | To wall |
| P10 | right | 105.16 | 12 | 105.16 | 34.5 | 22.5 | A | Exposed top edge, polish |
| P10 | upper | 101.16 | 34.5 | 105.16 | 34.5 | 4 | A | Front end, polish |
| P10 | left | 101.16 | 12 | 101.16 | 34.5 | 22.5 | B | Sits on vanity |
| P11 | lower | 109 | 12 | 126 | 12 | 17 | A | Front, flat polish |
| P11 | right | 126 | 12 | 126 | 30 | 18 | A | Side, flat polish |
| P11 | upper | 109 | 30 | 126 | 30 | 17 | B | To wall |
| P11 | left | 109 | 12 | 109 | 30 | 18 | A | Side, flat polish |
| A-45: 45° undercut mitre. The finished face is the long point and is the size shown. Cut runs back under the part. |   |   |   |   |   |   |   |   |

**Sheet: Cutouts**

| Cutouts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Part | Cutout | Centre X | Centre Y | Size | Corner radius (in) | Class (QS-07) | Note |
| P1 | Sink 1, undermount | 19.5 | 51.25 | 17.50 x 12.50 | 2 | A | Edge shows above bowl, polished |
| P1 | Sink 2, undermount | 55.5 | 51.25 | 17.50 x 12.50 | 2 | A | Edge shows above bowl, polished |
| P1 | Faucet 1 | 19.5 | 60.5 | 1.375 dia |   | B | Under escutcheon |
| P1 | Faucet 2 | 55.5 | 60.5 | 1.375 dia |   | B | Under escutcheon |
| P7 | Cable grommet | 101 | 61 | 2.000 dia |   | B | Under grommet flange |

## QS-07\_Cut\_Edge\_Standard.docx

[Open the file](inputs/QS-07_Cut_Edge_Standard.docx) · Word document, 37 KB

#### QS-07 Cut edge standard, quartz and natural stone

Copper Basin Surfaces Issue 4 August 3, 2026 Owner: John Baker, quality

##### 1. Scope

Applies to every part cut on Cells 1 and 2 and on the bridge saw, from cutting to the polish line. Customer drawings govern where they ask for more.

##### 2. Edge classes

| Class | Use                                                                     | Requirement off the cell                                                                                         |
|-------|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| A     | Any edge that will be seen, including sink cutouts for undermount bowls | Straight within 1/32. No chip over 1/32. Leave no mark deeper than .015, which is all the polish line takes off. |
| A-45  | Mitred edge of a waterfall or apron joint                               | As class A. Angle within 1/4 degree. Long point sharp and unbroken.                                              |
| B     | Edge to a wall, casing or frame, or covered by a flange                 | Straight within 1/16. No chip over 1/8.                                                                          |

##### 3. Cutting

3.1 Every edge is cut through to the underside for its whole length. Parts are never snapped, broken or ground free.

3.2 A saw kerf or jet path stays at least 0.25 in from any finished part except along the edge it is making. This covers the top face and the underside.

3.3 Where a jet cut and a saw cut meet on one edge, they overlap by 0.25 in or more, measured where both are through the stone.

3.4 Pierce points are in waste, at least 0.5 in from any finished edge. This includes holes and cutouts.

3.5 Sink cutouts are jet only, one pierce and one continuous cut, closing over the start by 0.25 in.

3.6 Size at the finished face is within 1/32 of the part schedule.

##### 4. Checks

The first part of each kind is measured and signed off by quality before a run continues. After that, one slab in ten. Record on form QF-12.

##### 5. Rejects

A saw mark in a face or a chip over the limit on a class A edge is a reject. Repair with resin needs the customer's agreement in writing.
