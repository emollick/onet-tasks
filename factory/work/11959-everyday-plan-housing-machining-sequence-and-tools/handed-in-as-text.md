# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Operation\_Sheet\_SCS-2207-03.xlsx

[Open the file](output/Operation_Sheet_SCS-2207-03.xlsx) · Excel workbook, 15 KB

**Sheet: Operations**

| ARROYO TOOLPATH SERVICES |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| OPERATION SHEET |   |   |   |   |   |   |   |
| CUSTOMER |   | Sawtelle Camera Support, Inc. |   | PART NO / REV | SCS-2207-03 / C |   |   |
| PART NAME |   | Housing, Tilt Bearing |   | QTY | 24 |   |   |
| MATERIAL |   | 6061-T651 plate, 2.50 thk |   | MACHINE | Haas VF-2 |   |   |
| SAW SIZE (L x W x T) |   | 6.25 x 4.25 x 2.50 (2.50 = plate as is) |   | PREPARED BY / DATE | Hiroshi Hayes, 12/14/26 |   |   |
| First line of each setup: side up, workholding, what it locates on, work zero. |   |   |   |   | Stickout = deepest reach plus clearance, flutes or threads out of the collet. |   |   |
| SETUP | STEP | OPERATION / FEATURE | DEPTH OR FINAL SIZE | POCKET (T) | TOOL (CRIB NO + DESCRIPTION) | STICKOUT, MIN | REMARKS |
| 1 |   | SIDE UP: TOP. Vise 1.<br>HOLD: Serrated step jaws on the sawn 4.25 width, .250 grip. 6.25 length along X.<br>LOCATES ON: Bottom mill surface down on the jaw steps. Sawn ends and sides are not locators.<br>WORK ZERO (G54): X0 Y0 = C/L Bore B, which is 1.000 left of blank center in X and on blank … |   |   |   |   |   |
| 1 | 1 | Probe blank, set X and Y | Center of blank | 20 | Renishaw spindle probe | 4 | Finished outline is centered in the blank. Stock is .125 per side nominal, .095 at the small end of the saw tolerance. |
| 1 | 2 | Face top | 2.000 above Z0 | 1 | FM-201  Face mill 45 deg, 5 ins, 3.000 | As is | About .060 off. Any plate thickness variation comes off here. |
| 1 | 3 | Rough outside profile | 6.040 x 4.040, 2.020 dp | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 | .020 per side left. Goes .020 past face A and stays .17 above the jaws. |
| 1 | 4 | Rough Bore B | Ø2.380 x .880 dp | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 | Helix in from solid. .020 left on the floor. |
| 1 | 5 | Rough Ø1.875 thru bore | Ø1.800 x 2.140 dp | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 | Blind for now. Setup 2 facing opens it. |
| 1 | 6 | Finish outside profile, R.500 4X | 6.000 x 4.000, R.500, 2.020 dp | 3 | EM-118  End mill, alum, .750, sq | 2.35 | One full-depth pass, all four sides in this setup, so no step (note 6). Done before the pocket, while the .250 wall is still solid. |
| 1 | 7 | Rough connector pocket | 1.710 x 2.460 x 1.485 dp | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 | .020 per side and .015 on the floor left. Extra stock stays in the corners. |
| 1 | 8 | Finish connector pocket, walls and floor | 1.750 x 2.500 x 1.500 dp, R.313 corners, R.060 floor | 4 | EM-112  End mill, alum, necked, .500, .060R | 1.75 | Clear the corners first. Step down, light cuts on the .250 wall. EM-113 is also .060R but reaches only 1.00. |
| 1 | 9 | Spot H1-H4, S1-S6, V1-V4 | H Ø.20, S Ø.180, V Ø.125 | 6 | CH-252  Spot drill 90 deg, .500 | 1.1 | S and V spots leave the thread chamfer. |
| 1 | 10 | Drill H1-H4 | Ø.266 x 2.050 full dia | 8 | DR-314  Drill H (.266) | 2.95 | Peck. Stops in the stock under face A. Setup 2 opens it. |
| 1 | 11 | C'bore H1-H4 | Ø.438 x .250 dp | 5 | EM-107  End mill, alum, .375, sq | 1.1 | Interpolate. |
| 1 | 12 | Drill S1-S6 | Ø.136 x .490 full dia | 9 | DR-305  Drill #29 (.136) | 1.8 | .500 max on the print. |
| 1 | 13 | Drill V1-V4 | Ø.089 x .365 full dia | 11 | DR-302  Drill #43 (.089) | 1.3 | .375 max on the print. V3 and V4 are centered in the .250 wall, .080 each side. |
| 1 | 14 | Tap S1-S6 | #8-32 UNC-2B, .375 min full thd | 10 | TP-508  Tap #8-32 UNC, Spiral flute, mod. bottoming | 1 | Rigid tap, tip to .465. |
| 1 | 15 | Tap V1-V4 | #4-40 UNC-2B, .250 min full thd | 12 | TP-503  Tap #4-40 UNC, Spiral flute, mod. bottoming | 0.8 | Rigid tap, tip to .330. |
| 1 | 16 | Break edges: top outline, pocket, H c'bores | .010 x 45° | 7 | CH-254  Chamfer mill 90 deg, .500 | 1.15 | The top face is the seat in setup 2. Leave no burr on it. |
| 2 |   | SIDE UP: BOTTOM (face A). Vise 2. Turn the part over front to back: X keeps its direction, front face goes to the fixed jaw.<br>HOLD: Soft jaws, pair 1, on the finished 4.000 width. Jaw step: 4.000 wide, 1.00 deep, .40 ledge each side.<br>JAW SCREWS: Check before cutting. The step takes the front … |   |   |   |   |   |
| 2 | 1 | Face to boss height | .125 above face A, 2.125 overall | 1 | FM-201  Face mill 45 deg, 5 ins, 3.000 | As is | .315 off, 3 or more passes. Opens the thru bore. |
| 2 | 2 | Rough around boss and down to face A | Boss Ø3.040, .010 left on A | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 | Mills off the sawn flange. Run the cutter out past it so it comes off as chips, not a loose ring. .020 per side left on the boss. |
| 2 | 3 | Probe left end and both sides, reset X and Y | Every piece | 20 | Renishaw spindle probe | 4 | Flange is gone now. Blow off chips, then touch the finished sides about .30 below face A, above the jaws. Y signs reverse from the hole chart in this setup. P1 is at X+1.750 Y+1.650. |
| 2 | 4 | Rough seal bore | Ø2.010 x .275 dp from boss face | 2 | EM-119  Rougher, alum, chipbreaker, .750, .030R | 2.35 |   |
| 2 | 5 | Finish face A | 2.000 from top, flat .002, 63 Ra | 3 | EM-118  End mill, alum, .750, sq | 2.35 | Check flatness on the first piece after it is out of the vise. |
| 2 | 6 | Finish boss OD | Ø3.000 +.000/-.001 | 3 | EM-118  End mill, alum, .750, sq | 2.35 | Aim for 2.9995. |
| 2 | 7 | Finish Ø1.875 thru bore | Ø1.875, 1.265 dp from boss face | 3 | EM-118  End mill, alum, .750, sq | 2.35 | Breaks through into rough Bore B. Setup 5 picks up its center from this bore, so finish it here with the boss and P1. |
| 2 | 8 | Finish seal bore | Ø2.0472 +.0020/-.0000 x .285 dp from boss face | 3 | EM-118  End mill, alum, .750, sq | 2.35 | Aim for 2.0482. Interpolate. Keep BH-601 set for Bore B. |
| 2 | 9 | Spot P1; chamfer H1-H4 exits | P1 Ø.270, H Ø.286 | 6 | CH-252  Spot drill 90 deg, .500 | 1.1 | P1 spot leaves the edge break. H holes open when face A is cut. |
| 2 | 10 | Drill P1 | Ø.2344 x .610 full dia | 13 | DR-311  Drill 15/64 (.2344) | 2.7 | .625 max on the print. |
| 2 | 11 | True up P1 for location | Ø.242 x .550 dp | 14 | EM-102  End mill, alum, .1875, sq | 0.8 | Interpolate. Takes out drill wander ahead of the reamer. P1 is held to Ø.002 from Bore B. |
| 2 | 12 | Ream P1 | Ø.2500 +.0005/-.0000, .500 min dp | 15 | RM-404  Reamer 0.2500 | 1.75 | Reamer tip to .540. RM-404 cut .2501-.2503 on the last pin job. Check with pins. |
| 2 | 13 | Break edges: face A outline, boss, seal bore | .010 x 45° | 7 | CH-254  Chamfer mill 90 deg, .500 | 1.15 | Face A is the seat in setup 5. Leave no burr on it. |
| 3 |   | SIDE UP: RIGHT END. Vise 1. Part stands 6.0 tall, back face to the fixed jaw, face A to the right.<br>HOLD: Soft jaws, pair 2, on the 4.000 width. Jaws are flat, no step: skim the faces in place. They grip the straight sides from .50 to 1.25 above the left end. The boss hangs clear between the … |   |   |   |   |   |
| 3 | 1 | Probe face A, both sides and end face |   | 20 | Renishaw spindle probe | 4 | E1 is 1.250 from face A. |
| 3 | 2 | Mill E1 | Ø.625 +.005/-.000 thru to pocket | 5 | EM-107  End mill, alum, .375, sq | 1.1 | Interpolate, aim for .627. Wall is .250. Run .280 dp. Light cuts, the part stands 4.75 above the jaws. |
| 3 | 3 | Spot E2-E5 | Ø.125 | 6 | CH-252  Spot drill 90 deg, .500 | 1.1 | .719 x .719 square, centered on E1. |
| 3 | 4 | Drill E2-E5 | Ø.089 thru to pocket | 11 | DR-302  Drill #43 (.089) | 1.3 | .310 full dia. |
| 3 | 5 | Tap E2-E5 | #4-40 UNC-2B thru to pocket | 12 | TP-503  Tap #4-40 UNC, Spiral flute, mod. bottoming | 0.8 | Rigid tap, tip to .400. |
| 3 | 6 | Break edge E1 | .010 x 45° | 7 | CH-254  Chamfer mill 90 deg, .500 | 1.15 | Pocket side is done by hand at the bench. |
| 4 |   | SIDE UP: FRONT. Vise 2. Face A to the fixed jaw, so the right end points to the operator's left.<br>HOLD: Across the 2.000 thickness, light clamp. Fixed jaw: 1 soft jaw. Moving jaw: smooth hard jaw on the top face. Part sits on 3/4 tall x 1/8 thick parallels (the 1/4 pair is in setup 3).<br>SOFT … |   |   |   |   |   |
| 4 | 1 | Probe left end, face A and front face |   | 20 | Renishaw spindle probe | 4 | Touch face A above the jaw, on the pocket side of the boss. F1 is 1.415 from face A, on C/L Bore B. |
| 4 | 2 | Spot F1 | Ø.210 | 6 | CH-252  Spot drill 90 deg, .500 | 1.1 | Leaves the thread chamfer. |
| 4 | 3 | Drill F1 thru to Bore B | Ø.159 x .900 full dia | 16 | DR-307  Drill #21 (.159) | 2.05 | Breaks into rough Bore B. Setup 5 cuts that edge clean. |
| 4 | 4 | Tap F1 | #10-32 UNF-2B, .400 min full thd | 17 | TP-510  Tap #10-32 UNF, Spiral point plug | 1.05 | Rigid tap, tip to .560. Stays short of Bore B so there is no thread edge in the bore. |
| BENCH |   | Deburr, wash, blow out all holes | .005-.015 edge break |   |   |   | By hand: pocket side of E1-E5, F1 inside, bottom edge of the Ø1.875 (its top edge is done in setup 5). No tumbling needed. If you do tumble, it has to be here, with P1 plugged. |
| 5 |   | SIDE UP: TOP. Vise 1. Back face to the fixed jaw.<br>HOLD: Soft jaws, pair 3, on the 4.000 width, light clamp (start at 20 ft-lb, same on every piece). Jaw step: 4.000 wide, .75 deep, .40 ledge each side. Grip stays below Bore B.<br>JAW SCREWS: Check before cutting, as in setup 2. This step starts … |   |   |   |   |   |
| 5 | 1 | Probe Ø1.875 bore and top face |   | 20 | Renishaw spindle probe | 4 | Probe about 1.30 below the top. Puts Bore B on the same center as the boss and P1. |
| 5 | 2 | Semi-finish Bore B, finish floor | Ø2.425, floor .900 ±.003 dp | 3 | EM-118  End mill, alum, .750, sq | 2.35 | .008 per side left for boring. Square cutter keeps the floor corner under R.030. |
| 5 | 3 | Cut ring groove | Ø2.559 +.010/-.000, .086 +.004/-.000 wide | 18 | TO BUY  Keyseat cutter .750 dia x .0625 wide | 0.75 | Two passes in Z, aim for .088 wide. Lower edge .633 +.003/-.000 up from the bearing floor. |
| 5 | 4 | Chamfer Bore B | .030 x 45°, Ø2.501 at top face | 7 | CH-254  Chamfer mill 90 deg, .500 | 1.15 | Sized from finished Ø2.4409, not the semi-finish size. |
| 5 | 5 | Break top edge of Ø1.875 at the bearing floor | .010 x 45°, Ø1.895 at the floor | 7 | CH-254  Chamfer mill 90 deg, .500 | 1.15 | Takes off the burr from step 2 while Bore B still has stock on the wall. |
| 5 | 6 | Finish bore Bore B, last cut on the part | Ø2.4409 +.0006/-.0000 x .900 dp, 32 Ra, square to A Ø.001 | 19 | BH-601  Finish boring head, .0001 dial | 1.1 | Aim for 2.4412. Bring the head up to size in steps on the first piece, then one pass. Stop .001 off the floor, stop the spindle and shift off before pulling out. Cleans the edges at the groove and F1. |
| 5 | 7 | Probe Bore B against Ø1.875 | Centers within .0005 | 20 | Renishaw spindle probe | 4 | First piece, then every sixth. This is the check on boss and P1 location to B. |

… (2 more rows in the original file)

**Sheet: Tool Load**

| ARROYO TOOLPATH SERVICES |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TOOL LOAD |   |   |   |   |   |   |   |
| CUSTOMER |   | Sawtelle Camera Support, Inc. |   | PART NO / REV | SCS-2207-03 / C |   |   |
| PART NAME |   | Housing, Tilt Bearing |   | QTY | 24 |   |   |
| MATERIAL |   | 6061-T651 plate, 2.50 thk |   | MACHINE | Haas VF-2 |   |   |
| SAW SIZE (L x W x T) |   | 6.25 x 4.25 x 2.50 (2.50 = plate as is) |   | PREPARED BY / DATE | Hiroshi Hayes, 12/14/26 |   |   |
| POCKET (T) | CRIB NO | DESCRIPTION | DIA | CORNER | HOLDER | STICKOUT, MIN | USED IN SETUPS |
| 1 | FM-201 | Face mill 45 deg, 5 ins | 3.000 | 45 deg | Shell mill arbor 1.0 pilot (stays in T1) | As is | 1, 2 |
| 2 | EM-119 | Rougher, alum, chipbreaker | .750 | .030R | Side lock 3/4 (ER32 if shank has no flat) | 2.35 | 1, 2 |
| 3 | EM-118 | End mill, alum | .750 | sq | Side lock 3/4 (ER32 if shank has no flat) | 2.35 | 1, 2, 5 |
| 4 | EM-112 | End mill, alum, necked | .500 | .060R | ER32, 1/2 collet | 1.75 | 1 |
| 5 | EM-107 | End mill, alum | .375 | sq | ER32, 3/8 collet | 1.1 | 1, 3 |
| 6 | CH-252 | Spot drill 90 deg | .500 | 90 deg pt | ER32, 1/2 collet | 1.1 | 1, 2, 3, 4 |
| 7 | CH-254 | Chamfer mill 90 deg | .500 | 90 deg pt | ER32, 1/2 collet | 1.15 | 1, 2, 3, 5 |
| 8 | DR-314 | Drill H | .266 |   | ER32, 9/32 collet | 2.95 | 1 |
| 9 | DR-305 | Drill #29 | .136 |   | ER16, 5/32 collet | 1.8 | 1 |
| 10 | TP-508 | Tap #8-32 UNC, Spiral flute, mod. bottoming | #8-32 |   | ER16, #8 tap collet | 1 | 1 |
| 11 | DR-302 | Drill #43 | .089 |   | ER16, 3/32 collet | 1.3 | 1, 3 |
| 12 | TP-503 | Tap #4-40 UNC, Spiral flute, mod. bottoming | #4-40 |   | ER16, #4 tap collet | 0.8 | 1, 3 |
| 13 | DR-311 | Drill 15/64 | .2344 |   | ER16, 1/4 collet | 2.7 | 2 |
| 14 | EM-102 | End mill, alum | .1875 | sq | ER16, 3/16 collet | 0.8 | 2 |
| 15 | RM-404 | Reamer 0.2500 | .2500 |   | ER32, 1/4 collet | 1.75 | 2 |
| 16 | DR-307 | Drill #21 | .159 |   | ER16, 3/16 collet | 2.05 | 4 |
| 17 | TP-510 | Tap #10-32 UNF, Spiral point plug | #10-32 |   | ER16, #10 tap collet | 1.05 | 4 |
| 18 | TO BUY | Keyseat cutter, .0625 wide, 1/2 shank | .750 | sq | ER32, 1/2 collet | 0.75 | 5 |
| 19 | BH-601 | Finish boring head, .0001 dial | 2.4412 set | .016R | Own CAT40 shank | 1.1 | 5 |
| 20 |   | Renishaw spindle probe | 6 mm ball |   | Renishaw (stays in T20) | 4 | 1, 2, 3, 4, 5 |
| TO BUY (not in crib) |   |   |   |   |   |   |   |
| QTY |   | DESCRIPTION / SIZE | DIA | WIDTH / CORNER | USED FOR |   |   |
| 1 |   | Keyseat (Woodruff type) cutter, .750 dia x .0625 (1/16) wide, 1/2 shank, square corners. HSS is fine. Sold as #206 in some catalogs. Order by the size. | .750 | .0625 wide, sq corners | Ring groove in Bore B, .086-.090 wide, Ø2.559. Pocket 18, setup 5 only. Thinnest cutter in the crib is .094, too wide. |   |   |
