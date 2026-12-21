# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 20716\_RevC\_SetupSheets\_26-0118.pdf

[Open the file](output/20716_RevC_SetupSheets_26-0118.pdf) · PDF, 498 KB

```
--- page 1 of 4 ---
Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET
Form SS-1 Rev 5
Part no. / rev
20716 Rev C
Part name
Housing, guide roll bearing - drive side
Job no. / qty
26-0118 / 24 pcs (25 blanks, 1 for setup)
Material
6061-T651 aluminum plate
Operation
OP10 - front side
Machine
Haas VF-2
Program no.
O07161
File name
20716_OP10_O07161.nc
Size going in
1.750 x 3.750 x 5.250 nominal, saw-cut
Est. cycle
7:55
Prepared by / date
OK by
WORKHOLDING
Vise / jaws
Vise 1 (left), hard jaws 1.735
Parallels
1.375 (Z0 comes out 3.025 up)
Work stop
Grip on part
.360 on saw-cut sides, 3.750 across the jaws
Jaw top at Z
-1.290
-1.180 (outside, T2 and T12) / .110 clear
How part sits
Either plate face up, that face becomes the FRONT. 5.250 length along the jaws, left end against the stop, one long sawn side on the fixed jaw.
PART ZERO
Work offset
G54
Distance
X0 is
Finished left end of part
.125 right
from stop
Y0 is
Finished rear edge of part (print top edge)
.125 toward operator
from fixed jaw
Z0 is
Finished front face. Raw stock top is at Z+.100
3.025
above vise bed
SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero)
SEQUENCE
Tool
What it does
Deepest Z
Comp
T1
Face front, 2 passes, .100 off
.000
-
T2
Rough outside, 3 depths. Rough bearing bore to 1.820. C'bore 2X .656 x .390 to size
-1.180
-
T3
Spot 4X 1/4-20 (leaves .28 chamfer), spot 2X .406 down in the c'bores
-.540
-
T4
Drill 4X #7, peck
-.750
-
T5
Tap 4X 1/4-20, rigid
-.600
-
T11
Drill 2X .406, peck. Stops about .020 short of the bottom
-1.630
-
T12
Finish 1.500 bore, then .560 seat floor, then outside 5.000 x 3.500
-1.530
D12
T13
Bore bearing bore 1.8504, one pass (G76)
-.557
-
T6
Break outside edges and bearing bore .020
-.120
-
CHECK AT THE MACHINE
Feature
Print size
Gage
Adjust with
Bearing bore dia
1.8504 +.0010 / -.0000
Dial bore gage
T13 dial, to 1.8509
Bearing seat depth
.560 ±.003
Depth mic
H12 (not H13)
Thru bore dia
1.500 ±.003
Dial bore gage
D12 wear
4X 1/4-20 UNC-2B
.50 min full thread (10 turns)
Plug 1/4-20
T5 (H5 for depth)
Thickness after OP10 (out of vise)
1.650 ref, finishes 1.500 in OP20
OD mic
G54 Z
NOTES TO SETUP
Left end of vise, on sawn 3.750 end. Rod top just under jaw top, rod 
about .75 in front of fixed jaw
Lowest cut outside part / 
clearance to jaws
1. 60 ft-lb on the vise, saw-cut stock. Blanks run 3.755-3.765 x 5.255-5.270; the extra is at the front and right, the program cleans it up.
2. Use the setup blank first, OPTIONAL STOP ON (M01 after every tool). D12: geometry 0.0000, wear +.0050. Setting 40 = DIAMETER.
3. T13 before loading: preset to 1.8454. Load it with the insert pointing X+ at M19, and Setting 27 at X-. Any other way it drags on the wall backing off.
4. M01 after T12: 1.500 bore should read about 1.495. Take whatever it is short of 1.500 out of D12 wear and rerun from N12. Same wear sizes the outside. Check .560 here too.
5. M01 after T13: gage the bore (set on the 1.8504 ring), dial out to 1.8509 (about 5-1/2 divisions, 1 div = .001 on dia), rerun from N13. Then let T6 run.
6. Normal when you turn it over: .120 skin closing the bore and .020 under the bolt holes. OP20 faces it off. Do not drill deeper to break through.
7. Deburr front face and finished sides before OP20; they sit on the parallels and jaws next. First piece goes to INSP after OP10.
8. Running: O07161 in Vise 1 and O07162 in Vise 2, part moves 1 to 2. BEARING BORE END GOES TO THE STOP IN ALL 3 OPS.

--- page 2 of 4 ---
Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET
Form SS-1 Rev 5
Part no. / rev
20716 Rev C
Part name
Housing, guide roll bearing - drive side
Job no. / qty
26-0118 / 24 pcs (25 blanks, 1 for setup)
Material
6061-T651 aluminum plate
Operation
OP20 - back side and keyway
Machine
Haas VF-2
Program no.
O07162
File name
20716_OP20_O07162.nc
Size going in
1.650 x 3.500 x 5.000, raw band at top
Est. cycle
3:50
Prepared by / date
OK by
WORKHOLDING
Vise / jaws
Vise 2 (right), hard jaws 1.735
Parallels
.750 (Z0 comes out 2.250 up)
Work stop
Grip on part
.985 on finished 3.500 width
Jaw top at Z
-.515
-.340 (outside, T12) / .175 clear
How part sits
PART ZERO
Work offset
G55
Distance
X0 is
Finished left end of part, bore end
0.000
from stop
Y0 is
Finished rear edge (print bottom edge), at fixed jaw
0.000
from fixed jaw
Z0 is
Finished back face. Raw stock top is at Z+.150
2.250
above vise bed
SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero)
SEQUENCE
Tool
What it does
Deepest Z
Comp
T1
Face back to 1.500 thick, 3 passes, .150 off. Opens the bore and bolt holes
.000
-
T2
Rough off the raw band all round
-.330
-
T12
Finish outside 5.000 x 3.500, meets OP10 cut
-.340
D12
T9
Keyway .500 wide x .188 deep, rough down center then both walls
-.188
D9
T6
Break outside edges, 1.500 bore and 2X .406 holes .020
-.120
-
CHECK AT THE MACHINE
Feature
Print size
Gage
Adjust with
Keyway width
.500 +.002 / -.000
D9 wear
Keyway depth
.188 ±.003
Depth mic
H9
Bore CL to keyway CL
1.625 ±.003
G55 X (reads big = more minus)
Overall thickness
1.500 (±.005)
OD mic
G55 Z
NOTES TO SETUP
Left end of vise, on finished bore end. Rod below jaw top so it misses 
the raw band
Lowest cut outside part / 
clearance to jaws
BACK up, front face (bearing bore) down on the parallels. Roll the part over front to back: bore end stays LEFT at the stop, the edge that was on the fixed jaw in OP10 
now faces the operator. Do not turn it end for end.
Gage blocks .500 
go, .502 no-go
Height gage on plate, 
bore end down
1. 35 ft-lb on the vise, finished sides. Wipe jaws and parallels; front face must sit down tight on both parallels.
2. The back is still solid, so you cannot see the bore from on top. Look underneath before you clamp: bore end at the stop.
3. The raw band (.470 tall, about 1/8 wide) hangs out over the jaws and stop all round. Its underside is .195 above the jaws. That is right.
4. D12: leave the wear where it ended up in OP10. Same cutter. Do NOT put +.0050 back in.
5. D9: geometry 0.0000, wear +.0050 for the first piece. M01 after T9: keyway should read about .495. Take whatever it is short of .501 out of D9 wear and rerun from N9.
6. Bore CL to keyway CL: with bore at 1.500 and keyway at .501, the wall between them is .6245. If it is off, check the stop and the bore end for chips before you move G55 X.
7. Facing opens the bore and a thin ring or disc can come loose. Clear it out at the M01 after T1.
8. Deburr the keyway and back face before OP30; that face goes on the fixed jaw. First piece goes to INSP after OP20.

--- page 3 of 4 ---
Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET
Form SS-1 Rev 5
Part no. / rev
20716 Rev C
Part name
Housing, guide roll bearing - drive side
Job no. / qty
26-0118 / 24 pcs (25 blanks, 1 for setup)
Material
6061-T651 aluminum plate
Operation
OP30 - top edge, lube port and jackscrew
Machine
Haas VF-2
Program no.
O07163
File name
20716_OP30_O07163.nc
Size going in
1.500 x 3.500 x 5.000, finished all over
Est. cycle
1:50
Prepared by / date
OK by
WORKHOLDING
Vise / jaws
Vise 1 (left), hard jaws 1.735
Parallels
.875 (Z0 comes out 4.375 up)
Work stop
Grip on part
.860 on finished faces, 1.500 across the jaws
Jaw top at Z
-2.640
None, all holes are inside the part. T14 is deepest at -1.070
How part sits
PART ZERO
Work offset
G56
Distance
X0 is
Finished left end of part, bore end
0.000
from stop
Y0 is
Back face of part, at fixed jaw
0.000
from fixed jaw
Z0 is
Top edge of part (already finished)
4.375
above vise bed
SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero)
SEQUENCE
Tool
What it does
Deepest Z
Comp
T3
Spot lube port and jackscrew. Leaves .375 dia, NOT full chamfer, see note 4
-.210
-
T7
Drill jackscrew 5/16, peck
-1.000
-
T15
Drill lube port 11/32, peck
-.600
-
T14
Drill lube port 1/8 thru to bore, peck, starts down in the 11/32 hole
-1.070
-
T8
Tap jackscrew 3/8-16, rigid
-.850
-
T16
Tap lube port 1/8-27 NPT, rigid
-.470
-
CHECK AT THE MACHINE
Feature
Print size
Gage
Adjust with
3/8-16 UNC-2B jackscrew
.75 min full thread (12 turns)
Plug 3/8-16
T8 (H8 for depth)
1/8-27 NPT lube port
L1 gage flush to notch, ±1 turn
NPT L1 plug 1/8-27
H16, deeper = plug goes in more
Chamfer, 3/8-16
.390 - .420 dia
Caliper
OP40 bench, see note 4
Chamfer, 1/8 NPT
.420 - .450 dia
Caliper
OP40 bench, see note 4
NOTES TO SETUP
Left end of vise, on finished bore end. Same spot as OP10: below jaw 
top, about .75 in front of fixed jaw
Lowest cut outside part / 
clearance to jaws
Standing on its print bottom edge, TOP edge up. BACK (keyway) on the fixed jaw, FRONT (bearing bore) toward the operator, bore end LEFT at the stop. Bolt hole 
nearer the edge (.625) is up.
1. Run after all of OP10/20 is done. Vise 1: take out the 1.375 parallels, put in .875. 35 ft-lb on the vise.
2. Check before you clamp: looking from the operator side the bearing bore faces you and is on the LEFT. If it is on the right, the part is upside down.
3. If the stop has not moved since OP10: G56 X = G54 X minus .125, G56 Y = G54 Y plus .125. Touch off the stop and jaw anyway to prove it. G56 Z is 4.375.
4. T3 is only a .375 dia cutter, so going deeper will not make the chamfer bigger. Finish both chamfers with a 90 deg countersink at OP40 to the sizes above.
5. NPT: gage it after it is blown out dry. 1 turn = .037 of depth. Do not go more than .025 deeper than posted; past about Z-.495 the tap hits the drill point in the 11/32 hole.
6. Run the first piece with OPTIONAL STOP ON. Clear chips at the M01 after T14, before the taps go in.
7. T14 breaks into the 1.500 bore. Deburr inside the bore and blow the lube port through before it leaves the bench.

--- page 4 of 4 ---
Sugar Creek Textile Machine Works, Inc. - CUTTER LIST
Form CL-1 Rev 5
Part no. / rev
20716 Rev C
Job no. / qty
26-0118 / 24 (25 blanks)
Machine
Haas VF-2
Programs
O07161, O07162, O07163
Prepared by / date
OK by
T
H
D
Used in op
Cutter
Dia
Fl
LOC / flute
Crib no.
Bin
Holder
Stickout set
Deepest Z
RPM
Feed IPM
Remarks
T1
H1
-
10, 20
Face mill 2.500, 45 deg, alum. inserts
2.500
5
-
FM-250
A3-5
Shell mill, 3/4 pilot
n/a
.000
.100
3000
60 / 45
Standing
Insert corners indexed 1/7
T2
H2
-
10, 20
End mill 1/2, 3FL carbide ZrN
.500
3
1.250
EM-0500S
A2-1
ER32
1.500
-1.180
1.280
7600
90
Standing
Rougher. Bearing bore 50 and 70, c'bores 25
T3
H3
-
10, 30
Spot drill 3/8 x 90 deg, cobalt
.375
2
.750
SD-0375
A3-2
ER32
1.250
-.540
.640
3000
12
Standing
.375 dia is the biggest chamfer it can leave
T4
H4
-
10
Drill #7, jobber
.201
2
2.4375
DJ-007
B1-6
ER16 ext.
2.500
-.750
.850
4500
27
Standing
T5
H5
-
10
Tap 1/4-20 spiral flute, H3, bott.
.250
3
1.000
TP-2520SF
C1-3
ER32 w/ tap collet
1.375
-.600
.700
800
40
Standing
Rigid tap
T6
H6
-
10, 20
Chamfer mill 1/2 x 90 deg, carbide
.500
4
.250
CM-0500
A3-1
ER32
1.250
-.120
.220
6000
40
Standing
Sharp point
T7
H7
-
30
Drill 5/16, stub
.3125
2
1.5625
DS-0312
B2-3
ER32
1.625
-1.000
1.100
3600
25
Standing
3/8-16 tap drill
T8
H8
-
30
Tap 3/8-16 spiral flute, H3, bott.
.375
3
1.250
TP-3716SF
C1-6
ER32 w/ tap collet
1.750
-.850
.950
640
40
Standing
Rigid tap
T9
H9
D9
20
End mill 3/8, 3FL carbide ZrN
.375
3
1.000
EM-0375S
A1-5
ER32
1.125
-.188
.288
8000
60 / 45
Standing
D9 geometry 0, wear +.0050 to start
T11
H11
-
10
Drill 13/32, stub
.4062
2
1.9375
DS-0406
B3-1
ER32
2.000
-1.630
1.730
2800
22
LOAD
T12
H12
D12
10, 20
End mill 1/2, 3FL carbide ZrN, long
.500
3
2.000
EM-0500L
A2-2
ER32
2.000
-1.530
1.630
6500
50 / 40-45
LOAD
T13
H13
-
10
Boring head 2 in., 3/4 carbide bar
1.8504
1
-
BH-2
D1
Own CAT40 arbor
2.500
-.557
.657
1000
3
LOAD
T14
H14
-
30
Drill 1/8, jobber
.125
2
1.625
DJ-0125
B1-3
ER16 ext.
1.625
-1.070
1.170
6000
18
LOAD
Jobber, not stub. Not in the drill chuck
T15
H15
-
30
Drill 11/32, stub
.3438
2
1.6875
DS-0344
B2-5
ER32
1.750
-.600
.700
3300
23
LOAD
1/8 NPT tap drill
T16
H16
-
30
Tap 1/8-27 NPT, 4FL
.4375
4
.750
TP-N125
C2-1
ER32 w/ tap collet
1.375
-.470
.570
300
11.111
LOAD
Rigid tap, 1/8 NPT tap collet, 7/16 shank
Pull before loading
Needs (Z 
+ .100)
Standing / 
Load
D12 geometry 0, wear +.0050 to start. The long one, 
finish only
Preset 1.8454, then dial to 1.8509. Insert X+ at M19, 
Setting 27 at X-
P11 (3/4 rougher EM-0750R, back to A2-6), P12 (5/8 drill DJ-0625, back to B3-5), P14 (1/4 ball EB-0250, back to A1-3). All three are marked done. P13, P15, P16 are empty. T10 stays in, not used.
Draw for T11-T16: 4 ER32 holders, 1 ER16 ext. holder, 1/8 NPT tap collet, BH-2 on its own arbor. Touch all six off on the vise bed with the 2.000 block.
```

## 20716\_RevC\_SetupSheets\_26-0118.xlsx

[Open the file](output/20716_RevC_SetupSheets_26-0118.xlsx) · Excel workbook, 673 KB

**Sheet: OP10**

| Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET |   |   |   | Form SS-1 Rev 5 |   |   |
|---|---|---|---|---|---|---|
| Part no. / rev | 20716 Rev C |   | Part name | Housing, guide roll bearing - drive side |   |   |
| Job no. / qty | 26-0118 / 24 pcs (25 blanks, 1 for setup) |   | Material | 6061-T651 aluminum plate |   |   |
| Operation | OP10 - front side |   | Machine | Haas VF-2 |   |   |
| Program no. | O07161 |   | File name | 20716\_OP10\_O07161.nc |   |   |
| Size going in | 1.750 x 3.750 x 5.250 nominal, saw-cut |   | Est. cycle | 7:55 |   |   |
| Prepared by / date |   |   | OK by |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |
| Vise / jaws | Vise 1 (left), hard jaws 1.735 |   | Parallels | 1.375 (Z0 comes out 3.025 up) |   |   |
| Work stop | Left end of vise, on sawn 3.750 end. Rod top just under jaw top, rod about .75 in front of fixed jaw |   | Grip on part | .360 on saw-cut sides, 3.750 across the jaws |   |   |
| Jaw top at Z | -1.29 |   | Lowest cut outside part / clearance to jaws | -1.180 (outside, T2 and T12) / .110 clear |   |   |
| How part sits | Either plate face up, that face becomes the FRONT. 5.250 length along the jaws, left end against the stop, one long sawn side on the fixed jaw. |   |   |   |   |   |
| PART ZERO |   |   |   |   |   |   |
| Work offset | G54 |   |   | Distance |   |   |
| X0 is | Finished left end of part |   |   | .125 right |   | from stop |
| Y0 is | Finished rear edge of part (print top edge) |   |   | .125 toward operator |   | from fixed jaw |
| Z0 is | Finished front face. Raw stock top is at Z+.100 |   |   | 3.025 |   | above vise bed |
| SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero) |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |
| Tool | What it does |   |   |   | Deepest Z | Comp |
| T1 | Face front, 2 passes, .100 off |   |   |   | 0 | - |
| T2 | Rough outside, 3 depths. Rough bearing bore to 1.820. C'bore 2X .656 x .390 to size |   |   |   | -1.18 | - |
| T3 | Spot 4X 1/4-20 (leaves .28 chamfer), spot 2X .406 down in the c'bores |   |   |   | -0.54 | - |
| T4 | Drill 4X #7, peck |   |   |   | -0.75 | - |
| T5 | Tap 4X 1/4-20, rigid |   |   |   | -0.6 | - |
| T11 | Drill 2X .406, peck. Stops about .020 short of the bottom |   |   |   | -1.63 | - |
| T12 | Finish 1.500 bore, then .560 seat floor, then outside 5.000 x 3.500 |   |   |   | -1.53 | D12 |
| T13 | Bore bearing bore 1.8504, one pass (G76) |   |   |   | -0.557 | - |
| T6 | Break outside edges and bearing bore .020 |   |   |   | -0.12 | - |
| CHECK AT THE MACHINE |   |   |   |   |   |   |
| Feature |   | Print size |   | Gage | Adjust with |   |
| Bearing bore dia |   | 1.8504 +.0010 / -.0000 |   | Dial bore gage | T13 dial, to 1.8509 |   |
| Bearing seat depth |   | .560 ±.003 |   | Depth mic | H12 (not H13) |   |
| Thru bore dia |   | 1.500 ±.003 |   | Dial bore gage | D12 wear |   |
| 4X 1/4-20 UNC-2B |   | .50 min full thread (10 turns) |   | Plug 1/4-20 | T5 (H5 for depth) |   |
| Thickness after OP10 (out of vise) |   | 1.650 ref, finishes 1.500 in OP20 |   | OD mic | G54 Z |   |
| NOTES TO SETUP |   |   |   |   |   |   |
| 1. 60 ft-lb on the vise, saw-cut stock. Blanks run 3.755-3.765 x 5.255-5.270; the extra is at the front and right, the program cleans it up.<br>2. Use the setup blank first, OPTIONAL STOP ON (M01 after every tool). D12: geometry 0.0000, wear +.0050. Setting 40 = DIAMETER.<br>3. T13 before loading: … |   |   |   |   |   |   |

**Sheet: OP20**

| Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET |   |   |   | Form SS-1 Rev 5 |   |   |
|---|---|---|---|---|---|---|
| Part no. / rev | 20716 Rev C |   | Part name | Housing, guide roll bearing - drive side |   |   |
| Job no. / qty | 26-0118 / 24 pcs (25 blanks, 1 for setup) |   | Material | 6061-T651 aluminum plate |   |   |
| Operation | OP20 - back side and keyway |   | Machine | Haas VF-2 |   |   |
| Program no. | O07162 |   | File name | 20716\_OP20\_O07162.nc |   |   |
| Size going in | 1.650 x 3.500 x 5.000, raw band at top |   | Est. cycle | 3:50 |   |   |
| Prepared by / date |   |   | OK by |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |
| Vise / jaws | Vise 2 (right), hard jaws 1.735 |   | Parallels | .750 (Z0 comes out 2.250 up) |   |   |
| Work stop | Left end of vise, on finished bore end. Rod below jaw top so it misses the raw band |   | Grip on part | .985 on finished 3.500 width |   |   |
| Jaw top at Z | -0.515 |   | Lowest cut outside part / clearance to jaws | -.340 (outside, T12) / .175 clear |   |   |
| How part sits | BACK up, front face (bearing bore) down on the parallels. Roll the part over front to back: bore end stays LEFT at the stop, the edge that was on the fixed jaw in OP10 now faces the operator. Do not turn it end for end. |   |   |   |   |   |
| PART ZERO |   |   |   |   |   |   |
| Work offset | G55 |   |   | Distance |   |   |
| X0 is | Finished left end of part, bore end |   |   | 0 |   | from stop |
| Y0 is | Finished rear edge (print bottom edge), at fixed jaw |   |   | 0 |   | from fixed jaw |
| Z0 is | Finished back face. Raw stock top is at Z+.150 |   |   | 2.25 |   | above vise bed |
| SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero) |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |
| Tool | What it does |   |   |   | Deepest Z | Comp |
| T1 | Face back to 1.500 thick, 3 passes, .150 off. Opens the bore and bolt holes |   |   |   | 0 | - |
| T2 | Rough off the raw band all round |   |   |   | -0.33 | - |
| T12 | Finish outside 5.000 x 3.500, meets OP10 cut |   |   |   | -0.34 | D12 |
| T9 | Keyway .500 wide x .188 deep, rough down center then both walls |   |   |   | -0.188 | D9 |
| T6 | Break outside edges, 1.500 bore and 2X .406 holes .020 |   |   |   | -0.12 | - |
| CHECK AT THE MACHINE |   |   |   |   |   |   |
| Feature |   | Print size |   | Gage | Adjust with |   |
| Keyway width |   | .500 +.002 / -.000 |   | Gage blocks .500 go, .502 no-go | D9 wear |   |
| Keyway depth |   | .188 ±.003 |   | Depth mic | H9 |   |
| Bore CL to keyway CL |   | 1.625 ±.003 |   | Height gage on plate, bore end down | G55 X (reads big = more minus) |   |
| Overall thickness |   | 1.500 (±.005) |   | OD mic | G55 Z |   |
| NOTES TO SETUP |   |   |   |   |   |   |
| 1. 35 ft-lb on the vise, finished sides. Wipe jaws and parallels; front face must sit down tight on both parallels.<br>2. The back is still solid, so you cannot see the bore from on top. Look underneath before you clamp: bore end at the stop.<br>3. The raw band (.470 tall, about 1/8 wide) hangs out … |   |   |   |   |   |   |

**Sheet: OP30**

| Sugar Creek Textile Machine Works, Inc. - CNC SETUP SHEET |   |   |   | Form SS-1 Rev 5 |   |   |
|---|---|---|---|---|---|---|
| Part no. / rev | 20716 Rev C |   | Part name | Housing, guide roll bearing - drive side |   |   |
| Job no. / qty | 26-0118 / 24 pcs (25 blanks, 1 for setup) |   | Material | 6061-T651 aluminum plate |   |   |
| Operation | OP30 - top edge, lube port and jackscrew |   | Machine | Haas VF-2 |   |   |
| Program no. | O07163 |   | File name | 20716\_OP30\_O07163.nc |   |   |
| Size going in | 1.500 x 3.500 x 5.000, finished all over |   | Est. cycle | 1:50 |   |   |
| Prepared by / date |   |   | OK by |   |   |   |
| WORKHOLDING |   |   |   |   |   |   |
| Vise / jaws | Vise 1 (left), hard jaws 1.735 |   | Parallels | .875 (Z0 comes out 4.375 up) |   |   |
| Work stop | Left end of vise, on finished bore end. Same spot as OP10: below jaw top, about .75 in front of fixed jaw |   | Grip on part | .860 on finished faces, 1.500 across the jaws |   |   |
| Jaw top at Z | -2.64 |   | Lowest cut outside part / clearance to jaws | None, all holes are inside the part. T14 is deepest at -1.070 |   |   |
| How part sits | Standing on its print bottom edge, TOP edge up. BACK (keyway) on the fixed jaw, FRONT (bearing bore) toward the operator, bore end LEFT at the stop. Bolt hole nearer the edge (.625) is up. |   |   |   |   |   |
| PART ZERO |   |   |   |   |   |   |
| Work offset | G56 |   |   | Distance |   |   |
| X0 is | Finished left end of part, bore end |   |   | 0 |   | from stop |
| Y0 is | Back face of part, at fixed jaw |   |   | 0 |   | from fixed jaw |
| Z0 is | Top edge of part (already finished) |   |   | 4.375 |   | above vise bed |
| SETUP SKETCH  (top view and end view: jaws, stop, parallels, stock, part zero) |   |   |   |   |   |   |
| SEQUENCE |   |   |   |   |   |   |
| Tool | What it does |   |   |   | Deepest Z | Comp |
| T3 | Spot lube port and jackscrew. Leaves .375 dia, NOT full chamfer, see note 4 |   |   |   | -0.21 | - |
| T7 | Drill jackscrew 5/16, peck |   |   |   | -1 | - |
| T15 | Drill lube port 11/32, peck |   |   |   | -0.6 | - |
| T14 | Drill lube port 1/8 thru to bore, peck, starts down in the 11/32 hole |   |   |   | -1.07 | - |
| T8 | Tap jackscrew 3/8-16, rigid |   |   |   | -0.85 | - |
| T16 | Tap lube port 1/8-27 NPT, rigid |   |   |   | -0.47 | - |
| CHECK AT THE MACHINE |   |   |   |   |   |   |
| Feature |   | Print size |   | Gage | Adjust with |   |
| 3/8-16 UNC-2B jackscrew |   | .75 min full thread (12 turns) |   | Plug 3/8-16 | T8 (H8 for depth) |   |
| 1/8-27 NPT lube port |   | L1 gage flush to notch, ±1 turn |   | NPT L1 plug 1/8-27 | H16, deeper = plug goes in more |   |
| Chamfer, 3/8-16 |   | .390 - .420 dia |   | Caliper | OP40 bench, see note 4 |   |
| Chamfer, 1/8 NPT |   | .420 - .450 dia |   | Caliper | OP40 bench, see note 4 |   |
| NOTES TO SETUP |   |   |   |   |   |   |
| 1. Run after all of OP10/20 is done. Vise 1: take out the 1.375 parallels, put in .875. 35 ft-lb on the vise.<br>2. Check before you clamp: looking from the operator side the bearing bore faces you and is on the LEFT. If it is on the right, the part is upside down.<br>3. If the stop has not moved … |   |   |   |   |   |   |

**Sheet: Cutter List**

| Sugar Creek Textile Machine Works, Inc. - CUTTER LIST |   |   |   |   |   |   |   |   |   |   |   |   |   | Form CL-1 Rev 5 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no. / rev |   |   | 20716 Rev C |   |   | Job no. / qty |   |   | 26-0118 / 24 (25 blanks) |   |   | Machine |   | Haas VF-2 |   |
| Programs |   |   | O07161, O07162, O07163 |   |   | Prepared by / date |   |   |   |   |   | OK by |   |   |   |
| T | H | D | Used in op | Cutter | Dia | Fl | LOC / flute | Crib no. | Bin | Holder | Stickout set | Deepest Z | Needs (Z + .100) | RPM | Feed IPM |
| T1 | H1 | - | 10, 20 | Face mill 2.500, 45 deg, alum. inserts | 2.5 | 5 | - | FM-250 | A3-5 | Shell mill, 3/4 pilot | n/a | 0 | 0.1 | 3000 | 60 / 45 |
| T2 | H2 | - | 10, 20 | End mill 1/2, 3FL carbide ZrN | 0.5 | 3 | 1.25 | EM-0500S | A2-1 | ER32 | 1.5 | -1.18 | 1.28 | 7600 | 90 |
| T3 | H3 | - | 10, 30 | Spot drill 3/8 x 90 deg, cobalt | 0.375 | 2 | 0.75 | SD-0375 | A3-2 | ER32 | 1.25 | -0.54 | 0.64 | 3000 | 12 |
| T4 | H4 | - | 10 | Drill #7, jobber | 0.201 | 2 | 2.4375 | DJ-007 | B1-6 | ER16 ext. | 2.5 | -0.75 | 0.85 | 4500 | 27 |
| T5 | H5 | - | 10 | Tap 1/4-20 spiral flute, H3, bott. | 0.25 | 3 | 1 | TP-2520SF | C1-3 | ER32 w/ tap collet | 1.375 | -0.6 | 0.7 | 800 | 40 |
| T6 | H6 | - | 10, 20 | Chamfer mill 1/2 x 90 deg, carbide | 0.5 | 4 | 0.25 | CM-0500 | A3-1 | ER32 | 1.25 | -0.12 | 0.22 | 6000 | 40 |
| T7 | H7 | - | 30 | Drill 5/16, stub | 0.3125 | 2 | 1.5625 | DS-0312 | B2-3 | ER32 | 1.625 | -1 | 1.1 | 3600 | 25 |
| T8 | H8 | - | 30 | Tap 3/8-16 spiral flute, H3, bott. | 0.375 | 3 | 1.25 | TP-3716SF | C1-6 | ER32 w/ tap collet | 1.75 | -0.85 | 0.95 | 640 | 40 |
| T9 | H9 | D9 | 20 | End mill 3/8, 3FL carbide ZrN | 0.375 | 3 | 1 | EM-0375S | A1-5 | ER32 | 1.125 | -0.188 | 0.288 | 8000 | 60 / 45 |
| T11 | H11 | - | 10 | Drill 13/32, stub | 0.4062 | 2 | 1.9375 | DS-0406 | B3-1 | ER32 | 2 | -1.63 | 1.73 | 2800 | 22 |
| T12 | H12 | D12 | 10, 20 | End mill 1/2, 3FL carbide ZrN, long | 0.5 | 3 | 2 | EM-0500L | A2-2 | ER32 | 2 | -1.53 | 1.63 | 6500 | 50 / 40-45 |
| T13 | H13 | - | 10 | Boring head 2 in., 3/4 carbide bar | 1.8504 | 1 | - | BH-2 | D1 | Own CAT40 arbor | 2.5 | -0.557 | 0.657 | 1000 | 3 |
| T14 | H14 | - | 30 | Drill 1/8, jobber | 0.125 | 2 | 1.625 | DJ-0125 | B1-3 | ER16 ext. | 1.625 | -1.07 | 1.17 | 6000 | 18 |
| T15 | H15 | - | 30 | Drill 11/32, stub | 0.3438 | 2 | 1.6875 | DS-0344 | B2-5 | ER32 | 1.75 | -0.6 | 0.7 | 3300 | 23 |
| T16 | H16 | - | 30 | Tap 1/8-27 NPT, 4FL | 0.4375 | 4 | 0.75 | TP-N125 | C2-1 | ER32 w/ tap collet | 1.375 | -0.47 | 0.57 | 300 | 11.111 |
| Pull before loading |   |   | P11 (3/4 rougher EM-0750R, back to A2-6), P12 (5/8 drill DJ-0625, back to B3-5), P14 (1/4 ball EB-0250, back to A1-3). All three are marked done. P13, P15, P16 are empty. T10 stays in, not used.<br>Draw for T11-T16: 4 ER32 holders, 1 ER16 ext. holder, 1/8 NPT tap collet, BH-2 on its own arbor. … |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fill-In Notes**

| HOW WE FILL THESE OUT  (SS-1 / CL-1 Rev 5, C. Jenkins 8-Sep-25) |   |
|---|---|
| 1 | One Setup page per operation (copy the tab, name it OP10, OP20 ...). One Cutter List for the whole job. Don't print this tab. |
| 2 | Fixed jaw is at the rear (Y+). Work stop is always at the left end of the vise, and stays below the jaw tops. |
| 3 | X0 and Y0: say what they are on the part, then give the distance from the stop face and from the fixed jaw face, with direction (right of stop, toward operator). Zero if they are the same. |
| 4 | Z0: give the height above the vise bed. Setup touches tools off on the bed with the 2.000 block, so that height is exactly what gets keyed into the G54 / G55 / G56 Z. |
| 5 | Grip: at least .350 on saw-cut stock, at least .750 on finished sides. Keep every cut that goes outside the part at least .100 above the jaws. Pick a parallel we own that does both. |
| 6 | Stickout for tools we load: deepest Z below the finished top, plus .100. Never less than the flute length (no chucking on flutes). Round up to the next 1/8. Taps and boring bars: use the figure on the crib list. |
| 7 | Standing tools T1-T10: copy what the carousel sheet says is in there and check it reaches. Don't re-set a standing tool. Job tools go in T11-T20. |
| 8 | H number = T number. Put a D number only on tools the program really comps; dash for the rest. |
| 9 | Comp is posted as WEAR (tool path already has the cutter radius in it). D geometry stays 0.0000. For the first piece put +.0050 in D wear, measure, then bring it in. Setting 40 is DIAMETER on our Haas. |
| 10 | Boring heads: preset .005 under low limit for the first pass, then dial to the middle of the tolerance. Give both numbers. |
| 11 | RPM and feed come from the posted program. If a tool has several feeds, give the main cutting feeds (rough / finish), not the plunge. |
| 12 | Check at the machine: every toleranced size on the print that this op makes (anything with its own tolerance, not title-block), plus overall thickness and every tapped hole. Say which offset or tool moves it. |
| 13 | Notes: load direction, deburr between ops, what to do on the first piece, vise torque, anything that bites. |
