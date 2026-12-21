# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MFP-0318-01\_plate\_rev\_A.dxf

[Open the file](output/MFP-0318-01_plate_rev_A.dxf) · CAD drawing (DXF), 20 KB

```
Drawing with 39 objects on the layers 0, CUT, ETCH, Defpoints
Text in the drawing:
HOOK EDGE THIS WAY
ROBOT SIDE
MFP-0318-01 REV A
WRIST CONNECTOR SIDE
1
2
3
4
5
6
```

## MFP-0318\_numbers\_rev\_A.pdf

[Open the file](output/MFP-0318_numbers_rev_A.pdf) · PDF, 45 KB

```
Vacuum tool MFP-0318 rev A: the numbers
Manzano Fluid Power & Automation for Alameda Cooler Works, powder line 1, station HS-04. PO 26-0318. 02/12/2026
Result
CHECK
RESULT
LIMIT
Safety factor against slip, blank vertical
3.33  (EC-2201)
2.5 minimum
OK
Safety factor, blank flat
9.5  (EC-2201)
2.0 minimum
OK
Grip time, cups touching to "vacuum OK"
0.29 s
0.5 s maximum
OK
Tool weight
7.5 lb  (3.39 kg)
Tool plus heaviest blank
20.6 lb  (9.36 kg)
10.8 kg (90% of 12.0)
OK, 78% of rating
Side load on one level compensator
12.8 N  (EC-2201)
30 N (LC-15)
OK
Moment at the flange, static, worst attitude
6.4 Nm  (EC-2214)
24 Nm
OK
Inertia about the flange axis
0.87 kg·m²  (EC-2201)
1.2 kg·m²
OK to 120°/s
Holding force
BLANK
MASS
kg
FORCE NEEDED
VERTICAL, N
FORCE FITTED
N
FACTOR
VERTICAL
FACTOR
FLAT
VERTICAL IF
WET OIL
EC-2201
5.97
547
729
3.33
9.5
2.38
EC-2214
5.23
479
729
3.81
10.9
2.72
EC-2226
3.20
293
729
6.22
17.8
4.44
EC-2240
2.40
220
729
8.30
23.7
5.93
Needed, vertical: F = m (g + a) S / µ with a = 3.0 m/s², S = 2.5, µ = 0.35 (OG cup, light oil). EC-2201: 5.97 x 12.81 x 2.5 / 0.35 = 547 N.
Fitted: six OG-60-N, 144 N each at 60 kPa. At 4,990 ft the atmosphere is 84.3 kPa and the switch is set at 60% of it, 50.6 kPa,
so each cup gives 144 x 50.6 / 60 = 121.4 N and six give 729 N. All six cups are on the metal on every blank.
Grip time, VE-10 ejector
6 CUPS
cm³
6 LC-15
cm³
MB-6
cm³
PU-6, 2.45 m
cm³
PU-8, 0.10 m
cm³
TOTAL
cm³
AT 2.4 s PER LITER
66
12
8
31
2
119
0.29 s
The 0.21 s left has to cover the valve, switch and robot input delays, which the catalog does not give. Time it on the first pick.
Weight and payload
PLATE
6 CUPS
6 LC-15
VE-10
MB-6
HOSE, CABLE,
HARDWARE
TOOL, kg
1.93
0.31
0.62
0.20
0.07
0.26
3.39
BLANK
TOOL + BLANK
kg
CENTER OF MASS
OFFSET, mm
R12 RATING
THERE, kg
90% LIMIT
kg
USED
OF RATING
INERTIA
kg·m²
EC-2201
9.36
41
12.0
10.8
78%
0.87
EC-2214
8.62
75
11.6
10.4
74%
0.82
EC-2226
6.59
32
12.0
10.8
55%
0.48
EC-2240
5.79
29
12.0
10.8
48%
0.29
Offset is straight-line from the flange face center, springs extended. Fastener, disc and union weights are estimates (about 0.15 kg in all).
For the risk assessment
•  The slip factor depends on light oil. On wet oil (µ = 0.25) EC-2201 drops to 2.38, below 2.5. Keep pooled oil off that stack.
•  Power or air loss: the ejector holds its vacuum and the blank stays up. A torn cup or a leak is not covered, and all six cups share one circuit,
    so the blank can fall. Have the robot stop and alarm if "vacuum OK" (TI0) drops while carrying, and keep people out from under the path.
•  Everything here is at 3.0 m/s², protective stops included, and joint 6 at no more than 120°/s. Faster motion needs a new check.
•  "Vacuum OK" shows the cups are sealed. It does not show one blank from two; that check stays at the cart.
```

## MFP-0318\_vacuum\_tool\_rev\_A.pdf

[Open the file](output/MFP-0318_vacuum_tool_rev_A.pdf) · PDF, 93 KB

```
--- page 1 of 4 ---
MANZANO FLUID POWER & AUTOMATION
For Alameda Cooler Works, powder line 1, station HS-04. PO 26-0318
VACUUM TOOL, ASSEMBLY
DWG NO.
MFP-0318
REV
A
DATE
02/12/2026
SCALE
1:3 / NOTED
SHEET
1 OF 4
DRAWN
CHECKED
UNITS
INCHES, 11 x 17 SHEET
CUP 1
CUP 2
CUP 3
CUP 4
CUP 5
CUP 6
FLANGE +X
FLANGE +Y
HOOK EDGE THIS SIDE
20.200
18.200 CUPS
15.500
13.500 CUPS
1
2
3
4
5
10
14
12
13
WRIST CLEARANCE
R 75 mm (2.95)
VIEW FROM ROBOT SIDE
Same way round as the blank DXFs. Hoses and cable on sheet 2. Wrist connector (flange -X) is on the right.
ROBOT
75 mm
16
15
BLANK
2.376
2.28
2
3
1
4
SIDE VIEW
Seen from the wrist connector side. Springs extended.
PARTS LIST
ITEM
QTY
ORDER CODE / DESCRIPTION
SUPPLY
1
1
Tool plate, 0.250 5052-H32
MFP-0318-01, sheet 3
Alameda
2
6
OG-60-N
Cup, cleated oil-grip, NBR, G1/8
Kolbrand
3
6
LC-15
Level compensator, 15 mm stroke, with nuts and elbow
Kolbrand
4
1
VE-10
Compact ejector, 1.0 mm nozzle
Kolbrand
5
1
MB-6
Vacuum manifold, 6 outlets
Kolbrand
6
3 m
PU-6
Tube, 6 OD x 4 ID. 2.4 m used, cut per sheet 2
Kolbrand
7
1 m
PU-8
Tube, 8 OD x 5.5 ID. 0.4 m used, cut per sheet 2
Kolbrand
8
1
UN-8
Union, 8 mm to 8 mm, joins the robot air tube
Kolbrand
9
1
KC-5-8
Cable, M12 5-pole to M8 8-pole, 0.6 m
Kolbrand
10
4
Screw, M6 x 16, ISO 4762, class 8.8, zinc
Flange to plate, 9 Nm
Manzano
11
4
Washer, M6, ISO 7089, zinc
Under item 10
Manzano
12
2
Screw, M4 x 80, ISO 4762, class 8.8, zinc
Ejector
Manzano
13
2
Screw, M4 x 35, ISO 4762, class 8.8, zinc
Manifold
Manzano
14
1 set
Centering disc, M5 screw and 6 m6 x 14 dowel
Robot accessory bag R12-ACC-04
With robot
15
8
Washer, M4, ISO 7089, zinc
Both ends of items 12 and 13
Manzano
16
4
Lock nut, M4, nylon insert, DIN 985
Front face of plate
Manzano
17
8
Cable tie, nylon, 3.6 mm (0.14) wide max.
Holes G
Manzano
NOTES
1. Assembled tool weighs 7.5 lb (3.39 kg) with items 1 to 17.
2. Screws 10 go in from the cup side. Nuts 16 go on the cup side.
3. No silicone anywhere: no silicone cups, grease, sealant or tube. If a cup thread needs sealing, use PTFE tape only.
4. Plate etch "HOOK EDGE" goes toward flange +Y, and etch "WRIST CONNECTOR SIDE" toward flange -X. The plate also fits back to front, so check that the etch faces the robot.
5. One vacuum circuit, no check valves. All six cups seal on all four blanks, so a cup that misses keeps "vacuum OK" off.
6. Set the ejector switch to 50.6 kPa below atmosphere (60% of local atmosphere at 4,990 ft), about 14.9 inHg.
7. Teach the pick with the flange face 2.06 in. above the top sheet. That presses the springs about 8 of their 15 mm, which covers the 3/8 in. out-of-level.
    The tool does not sense stack height. The robot has to know the top of the stack to within about 1/8 in.
8. Limit joint 6 to 120°/s with a blank on. The robot maker's inertia limit is stated at that speed.

--- page 2 of 4 ---
MANZANO FLUID POWER & AUTOMATION
For Alameda Cooler Works, powder line 1, station HS-04. PO 26-0318
HOSES, CABLE AND STACK-UP
DWG NO.
MFP-0318
REV
A
DATE
02/12/2026
SCALE
1:2 / NOTED
SHEET
2 OF 4
DRAWN
CHECKED
UNITS
INCHES, 11 x 17 SHEET
ITEM 17
1
2
3
4
5
6
ROBOT AIR TUBE, 8 mm
(comes down the arm)
ITEM 8, UNION
ITEM 7, AIR 0.3 m
ITEM 9, CABLE
WRIST CONNECTOR, M8
ITEM 7, VACUUM 0.1 m
ITEM 6, SIX TUBES, MANIFOLD TO CUPS
MB-6
VE-10
ITEM 17, TIE, 7 PLACES ON TUBES
HOOK EDGE THIS SIDE
HOSE AND CABLE ROUTING, FROM ROBOT SIDE
Paths are approximate. Keep everything on the plate and out of the red 75 mm circle behind the flange. The cable enters it only at the wrist connector.
The catalog does not show which face of the VE-10 each port is on. If a port is not where it is drawn, re-route on the plate; there is length to spare.
Coil the spare cable (about 0.35 m) to the right of the circle and tie it at the two G holes there. The eighth tie is for that.
Cut item 6 to the table lengths. They include 10% for slack.
STACK-UP, FLANGE TO BLANK (1:1)
1.496
0.630
2.376 SPRINGS EXTENDED
1.890
0.250
ITEM 14: DISC 31.5 mm
6 in flange, 6 in plate
ITEM 14: DOWEL 6 m6 x 14
ITEMS 10, 11: M6 x 16
8.0 mm of thread engaged
FLANGE
BLANK
LC-15
OG-60-N
CUP
1
2
3
4
5
6
ITEM 6, mm
425
630
275
480
225
430
TUBE CUT LENGTHS
SIGNALS (ONE EJECTOR, ONE CIRCUIT)
R12 M8 PIN
SIGNAL
ON THE TOOL
1, 2
24 V DC, 0 V
Ejector supply, 0.15 A of the 1.0 A available
3
TO0
Vacuum on
4
TO1
Blow-off (release)
5
TI0
Vacuum OK, PNP
6
TI1
Spare
7, 8
Not used
The catalog does not give the KC-5-8 core-to-pin map. Check it against this table
with a meter before the robot supply is switched on.
Vacuum on stays energized from pick to release. The ejector holds its vacuum if
power or air is lost.

--- page 3 of 4 ---
MANZANO FLUID POWER & AUTOMATION
For Alameda Cooler Works, powder line 1, station HS-04. PO 26-0318
TOOL PLATE, MFP-0318-01
DWG NO.
MFP-0318
REV
A
DATE
02/12/2026
SCALE
1:2 / NOTED
SHEET
3 OF 4
DRAWN
CHECKED
UNITS
INCHES, 11 x 17 SHEET
D1
D2
D3
D4
D5
D6
E1
E2
F1
F2
G1
G2
G3
G4
G5
G6
G7
G8
G9
A1
HOOK EDGE THIS WAY
ROBOT SIDE
MFP-0318-01 REV A
WRIST CONNECTOR SIDE
1
2
3
4
5
6
20.200
10.100
10.100
9.100
9.100
2.000
BOTH RAILS
16.200
15.500
7.750
7.750
6.750
6.750
2.200
5.000
R.500, 8 OUTSIDE
R.500, 4 INSIDE
VIEW FROM ROBOT SIDE. ETCH THIS FACE.
NOTES
1. Material: 5052-H32 aluminum, 0.250 sheet (Alameda stock). Finished weight 4.2 lb.
2. Laser cut to the DXF, +/-0.005 on size and position. Deburr both faces and all edges.
3. Hole C: the DXF has a Ø0.219 pilot. After cutting, ream to 6 mm H7,
    Ø0.2362 +0.0005/-0.0000, through and square. It is the only hole finished by hand.
4. No milling and no tapped holes. Smallest laser hole is Ø0.177.
5. Origin 0,0 is the robot flange center, in the DXF and in the table.
6. Etch (green) is on layer ETCH, cuts on layer CUT. Do not mirror the part.
HOLE TABLE
HOLE
X
Y
SIZE
FOR
A1
0.000
0.000
Ø1.255
CENTERING DISC
B1
0.696
0.696
Ø0.266
M6 FLANGE SCREWS
B2
-0.696
0.696
Ø0.266
M6 FLANGE SCREWS
B3
-0.696
-0.696
Ø0.266
M6 FLANGE SCREWS
B4
0.696
-0.696
Ø0.266
M6 FLANGE SCREWS
C1
0.000
0.984
Ø0.219
DOWEL. REAM, NOTE 3
D1
-9.100
6.750
Ø0.571
LEVEL COMPENSATORS
D2
9.100
6.750
Ø0.571
LEVEL COMPENSATORS
D3
-9.100
0.000
Ø0.571
LEVEL COMPENSATORS
D4
9.100
0.000
Ø0.571
LEVEL COMPENSATORS
D5
-9.100
-6.750
Ø0.571
LEVEL COMPENSATORS
D6
9.100
-6.750
Ø0.571
LEVEL COMPENSATORS
E1
1.789
-3.600
Ø0.177
EJECTOR, M4
E2
4.151
-3.600
Ø0.177
EJECTOR, M4
F1
-5.275
-3.600
Ø0.177
MANIFOLD, M4
F2
-2.125
-3.600
Ø0.177
MANIFOLD, M4
G1
-8.750
3.400
Ø0.200
CABLE TIES
G2
8.750
3.400
Ø0.200
CABLE TIES
G3
-8.750
-2.000
Ø0.200
CABLE TIES
G4
8.750
-2.000
Ø0.200
CABLE TIES
G5
-6.700
-4.000
Ø0.200
CABLE TIES
G6
0.000
-4.000
Ø0.200
CABLE TIES
G7
6.300
-4.000
Ø0.200
CABLE TIES
G8
5.950
0.000
Ø0.200
CABLE TIES
G9
6.450
0.000
Ø0.200
CABLE TIES
B1
B2
B3
B4
C1
A1
1.392
1.392
0.984
Ø1.255
4x Ø0.266
Ø0.219, REAM 6 H7
FLANGE HOLES (1:1). B holes on Ø1.969 (50 mm) circle at 45°.

--- page 4 of 4 ---
MANZANO FLUID POWER & AUTOMATION
For Alameda Cooler Works, powder line 1, station HS-04. PO 26-0318
CUP POSITIONS AND PICK POSITIONS
DWG NO.
MFP-0318
REV
A
DATE
02/12/2026
SCALE
1:8
SHEET
4 OF 4
DRAWN
CHECKED
UNITS
INCHES, 11 x 17 SHEET
X 17.000
Y 17.000
1
2
3
4
5
6
EC-2201 REV C
20 GA, 34 x 34
HOOK EDGE UP
X 15.250
Y 19.700
1
2
3
4
5
6
EC-2214 REV F
18 GA, 30 x 32
HOOK EDGE UP
X 14.000
Y 15.375
1
2
3
4
5
6
EC-2226 REV D
22 GA, 28 x 32
HOOK EDGE UP
X 12.350
Y 9.300
1
2
3
4
5
6
EC-2240 REV B
22 GA, 24 x 23
HOOK EDGE UP
PICK POSITION, FLANGE CENTER (TEACH THESE)
BLANK
X, in.
Y, in.
HOLD WITHIN
EC-2201 C
17.000
17.000
±0.12
EC-2214 F
15.250
19.700
±0.12
EC-2226 D
14.000
15.375
±0.12
EC-2240 B
12.350
9.300
±0.12
X and Y are from the lower left corner of the blank, hook edge up, seen from
the tool side (looking down on the cart). Same as the DXF origin.
The corners are notched, so the lower left corner is where the left and bottom
edge lines meet (red mark), not a point on the metal.
Flange +Y points to the hook edge. Flange +X points LEFT in these views: to
move the cups right on the blank, jog flange -X.
EC-2214 and EC-2240 are picked off center on purpose, to miss their holes.
Height: flange face 2.06 in. above the top sheet (springs pressed about 8 mm),
following the stack down to within about 1/8 in. The tool has no height sensor.
CUP CENTERS ON THE BLANK, in.
CUP
EC-2201
EC-2214
EC-2226
EC-2240
1
7.900, 23.750
6.150, 26.450
4.900, 22.125
3.250, 16.050
2
26.100, 23.750
24.350, 26.450
23.100, 22.125
21.450, 16.050
3
7.900, 17.000
6.150, 19.700
4.900, 15.375
3.250, 9.300
4
26.100, 17.000
24.350, 19.700
23.100, 15.375
21.450, 9.300
5
7.900, 10.250
6.150, 12.950
4.900, 8.625
3.250, 2.550
6
26.100, 10.250
24.350, 12.950
23.100, 8.625
21.450, 2.550
CLEARANCES, in.
CHECK
LIMIT
EC-2201
EC-2214
EC-2226
EC-2240
Loaded lip to nearest feature
0.315 min
2.03
0.57
0.55
0.54
   the feature
hole
hole
slot
bend line
Lip to dashed keep-out line
0 min
4.99
0.29
2.64
0.29
Widest overhang, cup to edge
by gauge
10.25
12.95
9.88
6.95
   largest allowed
12
14
10
10
Widest cup spacing
2x overhang
18.20
18.20
18.20
18.20
Blue: cup lip, gripped, 64 mm. Blue dots: 8 mm clear ring. Red dashes: HS-04 rev B
limit (4.0 hook strip, 1.0 other sides). Gray: tool plate and 75 mm wrist circle.
Bend lines are taken at the corner notch depth; the DXFs do not show them.
```
