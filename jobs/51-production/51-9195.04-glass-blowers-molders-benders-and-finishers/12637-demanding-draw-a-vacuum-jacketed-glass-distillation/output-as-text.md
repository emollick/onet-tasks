# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CD-15C\_glass\_changes\_note.docx

[Open the file](output/CD-15C_glass_changes_note.docx) · Word document, 38 KB

SO 26-1187, drawings G-26-1187-1 to -3, Rev A. For Chidi, Gerald and Luis. Everything in the contract is drawn as asked: 704 mm of packing, no joint between the packing and the divider, clear strips front and back, and a divider that lifts out. Three of the “like to have” items could not be built as sketched. They are the first, third and sixth rows below.

| **Asked for**                                                  | **Drawn**                                                                               | **Why**                                                                                                                                                                                                                                                                             |
|----------------------------------------------------------------|-----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One piece, pot to vent                                         | Two pieces. The condenser lifts off above the divider.                                  | It would be 1375 mm long and our oven takes 1138. Jacketed glass has to be annealed whole. Sealed up, the divider could never come out for cleaning either.                                                                                                                         |
| 45/50 if another joint is needed                               | 55/50                                                                                   | The divider cup is 42 mm across. A 45/50 socket narrows to 40, so the cup would not pass.                                                                                                                                                                                           |
| Vacuum jacket up round the head                                | Jacket stops just below the divider. It covers all the packing and the thermometer tip. | The magnet must be within 14 mm of the divider’s iron. A jacket would hold it about 23 mm off and the divider would not swing. The one jacketed head we made also cracked where the arm came out through the jacket, on its second run. A loose wrap on the neck will keep it warm. |
| Thermowell and arm through the jacket                          | Both go in just above the jacket. The thermowell bends down to the same spot.           | Same crack as above. Nothing passes through this jacket except its own pump stem.                                                                                                                                                                                                   |
| Straight, heavy-wall jacket                                    | Heavy wall kept, with a three-ring bellows near the top                                 | Hot, the inner tube grows about 0.6 mm more than the jacket. Something has to give, and so far it has been the end seals.                                                                                                                                                           |
| Vent straight up                                               | Vent out to the left, sloping up                                                        | Luis’s tie bar is welded right across the top of the column. The condenser also has to lift 71 mm to come off, and this leaves 9 mm under the bar.                                                                                                                                  |
| Small closed drip tip; glycol in at the bottom, out at the top | Wide, open-sided drip tip. Both glycol connections at the top.                          | Vapor going up and liquid coming down share that tip, and a small one would choke at 2 torr. There is no room for a lower connection. Cold glycol still enters the coil at the bottom.                                                                                              |

#### Gerald: your signature is needed before we cut the column

The bellows goes against CAR-24-031 and GSP-07, so the column drawing is on hold until you sign a deviation. The rest of the CAR is kept: 3.2 wall and the doubled soak. The repair log is why I am asking:

- **Heavy wall has not cured it.** Two 3.2 wall jackets have since cracked at an end seal the same way: 0436 on its third heat-up and 0441 on its first run to 310 °C. The one that is fine, 0429, never goes over 150 °C.

- **A bellows can last.** 0374 has one and was still holding after about 130 runs. It stands in one ring at the bottom, with a loose loop at the top.

- **0417’s bellows could not move.** It sat between our two frame clamps, and they held the jacket still on both sides of it. Here both clamps grip below the bellows, so the top is free.

One caution: I believe our earlier bellows jackets were 2.4 wall. The first step on the drawing is therefore a practice bellows in 3.2. I also ask for four full heat-ups on the test stand before shipping, because most of the old ones cracked within four.

#### Luis: nothing on the frame has to move

Both clamps stay where they are. Please set the solenoid face at X +30, centered at Z +945, and keep anything rigid off the glass above Z +650. The vent hose comes in from the left. The assembly sheet in the DXF uses your F-2207 coordinates, so it lands on your frame.

#### What I assumed

GSP-07 gives no oven temperatures, so the annealing and bake-out figures are mine; Alan should check them against our oven program. I read the coil mandrel sizes as the inside of the coil. The top joint uses a PTFE sleeve from stores. DV-3 is used as printed.

## G-26-1187\_revA\_CD-15C\_glass.dxf

[Open the file](output/G-26-1187_revA_CD-15C_glass.dxf) · CAD drawing (DXF), 2.2 MB

```
Drawing with 4,336 objects on the layers 0, Defpoints, GLASS, GLASS_HIDDEN, CENTER, DIM, TEXT, HATCH, METAL, BORDER, TITLE
Text in the drawing:
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
CD-15C GLASS - ASSEMBLY
SO 26-1187
Borosilicate 3.3
G-26-1187-1
1:3
A / 1 of 3
FRONT (looking along +Y), in section
-70  drip tip
0  datum, pot neck face
+35  lower jacket seal
+58  packing support
+120  clamp B
+620  clamp C
+670  pump stem
+726  bellows, mid
+762  top of packing
+787  thermowell tip
+816  upper jacket seal
+945  solenoid, iron core
+1052  joint 55/50, top
+1269  coolant in / out
+1296  vent ball
+1385  tie bar
A
B
C
D
E
F
G
G
H
CONDENSER, G-26-1187-3
lifts off at the 55/50 joint
COLUMN, G-26-1187-2
one fused piece, -70 to +1052
DIVIDER DV-3 rev D
lifts out from above
BELLOWS
keep it free,
see note 3
1376 = top of condenser when
lifted 71 to clear the joint
12 x 1.2 arm, 30°
ball on cooler at +800
SIDE (looking along -X), in section
hooks, 2 pl
HEAD SET-UP, 1:1
front, divider at rest, swung position dashed
+878.5 well
+899 arm lip
+905 spout
+957 pivot
+973 cup rim
+983 drip tip
+1002
+1052
SM-2 pole face
at X +30
ST 55/50, PTFE sleeve,
no grease
HEAD SET-UP, 1:1
side, looking along -X
hook seat
+955.5
HOW THE GLASS MEETS THE FRAME (F-2207 rev C)
REF
FRAME
GLASS
REMARKS
A
Pot cradle, spring
45/50 ground zone Z -50 to 0
Pot comes up to the column. Column does not move
down.
B
Clamp, Z +120 ±5
Plain jacket, 64 dia
Nearest glass feature: lower jacket seal at +35.
C
Clamp, Z +620 ±5
Plain jacket, 64 dia
Pump stem guard starts at +658, bellows at +705.
Leave C where it is.
D
Cooler, X +165, Z +800
S 18/9 ball, same center, 30°
Arm rises 0.7 when hot. The spring bracket takes it.
E
Solenoid, slot +920 to +980
Iron core at Z +945, X +17
Set pole face at X +30: 13 to core (14 max), 1.5 clear
of glass.
F
Vent hose, X -190, Z +1300
S 18/9 ball, X -77, Z +1296
Hose comes in from the left, under the tie bar.
G
Coolant, Z +1060 / +1320
Two 10 barbs, Z +1269
IN at left rear, OUT at left front. 500 tails reach both.
H
Tie bar underside, +1385
Highest glass +1305
Lift to clear the joint is 71. Top then at 1376, 9 under
the bar.
NOTES
1.
Z heights are the frame datum: Z 0 = top face of pot neck with the joint home. X + is
toward the cooler, Y + toward the back plate. On this sheet both views sit on the
same coordinates as F-2207, so the DXF drops straight onto the frame. Frame parts
and the solenoid are on layer METAL.
2.
HOLD. The jacket has a bellows, which departs from CAR-24-031 section 4 and
GSP-07 section 6. Cut no glass for G-26-1187-2 until QA has signed the deviation.
QD no. ____________ The condenser, -3, is not held.
3.
Use both clamps, B and C, as F-2207 shows. Both grip the plain jacket below the
bellows. Above Z +650 put nothing rigid on the glass: no third ring, no guard bearing
on it. If the top needs steadying, use a loose loop round the condenser. The bellows
takes up about 0.6 each run.
4.
55/50 joint: PTFE sleeve from stores (good to 250 °C, vapor is 210). No sleeve on
the 45/50 pot joint, it runs at about 300.
5.
To clean the divider: pot cool, vacuum let up. Take off the vent hose and coolant tails.
Lift the condenser 71 straight up, bring it forward from under the tie bar, then lift DV-3
out by the rim. The rest stays in the frame.
6.
Neck from +822 to +1000 has no vacuum jacket. Wrap it loosely with a removable
glass-wool sleeve. Leave a window for the solenoid, and stop it above the bellows.
7.
Mesh guard on before any vacuum or heat, standing clear of the glass.
TEST STAND, BEFORE IT SHIPS
1.
Whole assembly at 2 torr, cold: rise no more than 0.5 torr in 10 min.
2.
Divider: at rest every drop goes down the column. Energized, every drop goes to the
arm. Try it 20 times.
3.
Four full heat-ups, cold to 310 °C in the pot in 40 min, in this frame, both clamps at 4
N·m. Cool to room temperature between. Most of the old jackets cracked within four.
Look at both jacket seals and the arm seal after each.
4.
Pass: no cracks, jacket vacuum still good (outside stays near 50 °C), same leak rate
as the first test.
PIECES
G-26-1187-2 Column: pot joint, packed tube, vacuum jacket, divider housing, thermowell,
arm. One piece.
G-26-1187-3 Condenser: coil, drip tip, vent. One piece.
DV-3 rev D Divider insert. Existing print, not redrawn here.
TOLERANCES UNLESS GIVEN
Overall length ±2. Seal position ±1.5, to the center of the seal. Ball center ±1 each way.
Side arm ±1°. Runout joint to joint 1.5 per m. Bends and hooks ±1 in a jig. Coil height ±3.
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
COLUMN, JACKETED, WITH HOUSING
SO 26-1187
Borosilicate 3.3
G-26-1187-2
1:2.5
A / 2 of 3
-70  drip tip, long side
-50  ground zone, bottom
0  ground zone, top (datum)
+35  LOWER JACKET SEAL
+58  support, packing sits here
+80  shank to column tube
+670 ±3  pump stem
+705  bellows, start
+747  bellows, end
+762  packing fill line
+787 ±2  thermowell tip
+816  UPPER JACKET SEAL
+846  housing to column tube
+878.5  well through wall
+962  hooks to wall
+1002  ground zone, bottom
+1052  top of joint
S 18/9 ball, at
X +165, Z +800
±1 each way
arm seal, X +28.5
Z +878.8, 30° ±1
JACKET
64 x 3.2
COLUMN TUBE
41 x 2.0
(37 bore)
HOUSING
57 x 2.4
(52.2 bore)
clamp C
zone
clamp B
zone
SECTION ON XZ, looking along +Y, 1:2.5
CLEAR STRIP
10 wide, +50 to
+765. Same at
the back (+Y)
silvered
both walls
fill line
on glass
FRONT, OUTSIDE
DETAIL A, HEAD, 1:1
LIP, high side to the axis,
Z +899 ±1, low side 4 lower
+787 tip
+816
+846
+850 bend
+878.5
+910 end
+962 hook
+1002
+1052
well 8 x 1.0
45°, bend R20
arm 12 x 1.2
ball shank joins here,
45 from the wall seal
ST 55/50 outer, its own
57 x 2.4 shank makes
the housing
DETAIL B, LOWER END, 1:1
-70
0
+35
+58
+80
8.3 gap
(8.0 min)
ST 45/50
inner
DETAIL C, BELLOWS AND STEM, 1:1
guard cap, soft
silicone bed
+670
+705
+747
+816
Bellows travel: 3 x 0.25 = 0.75. Needed: 0.54 hot, 0.61 at worst.
SECTION AT PACKING, 1:1
seen from above, front at bottom
heavy line = silver
PACKING SUPPORT, Z +54, 1:1
4 indents at 45° to the strips
9 wide, 9 deep, tops level at +58 within 1.
About 70% of the bore stays open.
HOOKS AT Z +957, 1:1
seen from above
3 rod. Seats at +955.5, level within 1.
Arm is at +X, well at -X.
HOOK, 2:1
on YZ, +Y side
HOLD: BELLOWS NEEDS A SIGNED QA DEVIATION BEFORE GLASS IS CUT
(CAR-24-031, GSP-07 section 6). QD no. ______________
ORDER OF WORK
1.
Try-out. Roll three convolutions on an offcut of 64 x 3.2 first. 14 pitch, 8 proud, no wall under 1.6. If
it will not roll clean, stop and ask. Do not change the wall or the count.
2.
Jacket. 64 x 3.2. Gauge it: at least 8.0 gap all round over the 41 tube. Roll the bellows. Seal on the
8 x 1.0 stem, leave it 70 long. Tool both ends in round to 42 bore so they slide on the 41 tube.
3.
Pot end. 45/50 inner blank, shank cut at +80 and joined to 41 x 2.0. Blow the seal flush so the
jacket will pass over it. Form the drip tip, 20 below the ground zone, cut at an angle. Push in the
four indents at +54.
4.
Housing. 55/50 outer blank. Working from the open bottom: arm stub with its turned-up lip (bend
R12 to center), cut 45 outside the wall; then the thermowell; then both hooks, with a DV-3 in as the
gauge. Last, draw the bottom in round the well from 57 to 41.
5.
Slide the jacket on from the plain top of the column tube, bottom end first. Rest it just above the
45/50, padded.
6.
Join housing to column tube at +846. Well tip at +787, on axis within 1. If it is off, let it be toward
-X, so drips off the divider pass it on the arm side. Arm to +X, hooks on ±Y, indents at 45°.
7.
Bring the jacket up. Stem to -X. Close +35 first, then +816. Let the bellows sit at its own free length
while the last seal sets: no push, no pull.
8.
Off the lathe. The finished arm swings 174 and the big lathe clears 160. In the jig, join the ball
shank to the stub, ball center X +165, Z +800.
9.
Anneal whole (see below), same shift as steps 5 to 8.
10.
Check: polariscope, helium on every seal through the stem, dimensions, then DV-3 in place with
water. At rest all of it goes down the column, swung all of it goes out the arm.
11.
Silver in two halves through the stem, so the strips come out clear. First half: lay the column flat,
+X down, stem up. Fill to 5 below the centerline, about 450 ml, and note the volume. Silver, pour
out, rinse. Second half: put in the same volume with the stem up, cork the stem, and roll the
column over in one move so +X is up. Silver, pour out, rinse. That leaves 10 wide unsilvered, front
and back, on both walls.
12.
Dry, pump, bake at 330 °C for 4 h (the inner wall sees 300 in use). Seal off at 0.00001 torr (1E-5)
or better. Leave the tip 20 proud. Fit the guard cap.
13.
Mark the fill line at +762 on the front of the jacket, and the drawing and serial number just above
the lower jacket seal.
IF ALAN HANDS OVER TO KYLE
Good places to stop: after 3, after 4, after 9. Parts left overnight go through the oven first, whole. Do
not stop between 5 and 9. Initial each step on this print.
HEAT TREATMENT
Oven no. 2, whole, straight along the V-blocks, arm flat, stem open. Finished length 1122 in 1138
usable: center it, 15 or more off each end wall. Blocks under the jacket either side of the bellows and
under the housing, none under the bellows. 560 °C, soak 60 min (or double the normal soak if longer,
per the CAR). Then 1 °C a min to 490, 3 °C a min to 300, door shut to 50. No flame annealing. Nothing
but the stem tip is worked after this.
TOLERANCES AND FINISH
Overall 1122 ±2. Seals ±1.5 to the center of the seal. Ball center ±1. Arm ±1°. Hooks and lip ±1 in the
jig. Runout joint to joint 1.5 per m. Housing round within 1. Fire polish all open ends. Cover ground
zones when working, no flame seal within 30 of one.
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
CONDENSER
SO 26-1187
Borosilicate 3.3
G-26-1187-3
1:1
A / 3 of 3
+983  drip tip
+1002  ground zone, bottom
+1052  ground zone, top
+1058  coil, bottom
+1160  shank to body tube
+1262  coil, top
+1269  COOLANT IN / OUT
+1283  VENT SEAL
+1296  vent ball center
+1301  top of dome
BODY 57 x 2.4
(55/50 shank, then
57 tube above +1160)
COIL 8 x 1.0, 14 turns,
14 pitch, 30 bore, 46 OD,
wound on the 30 mandrel
CENTER TUBE 8 x 1.0
takes cold glycol
to the bottom turn
ST 55/50 inner
VENT 12 x 1.2, rises 15° ±1
S 18/9 ball, 50 to ball center
10 barb x 60, two,
45° either side of the vent
SECTION ON XZ, looking along +Y, 1:1
glycol OUT barb shown in front, IN barb is behind it
PLAN, 1:1
seen from above, front at bottom
GLYCOL IN, left rear
GLYCOL OUT, left front
VENT
45°
45°
DRIP TIP, 2:1
drip point on axis
within 3
open side: vapor goes up here.
Do not close it to a small tip.
condensate runs
down the long side
When it sits in the column the point must be 8 to 12 above the divider cup.
ORDER OF WORK
1.
Drip tip. 55/50 inner blank. Below the ground zone draw the tube in to a 28 throat. Cut it at an angle,
long side at -X, and sweep the long side in so the point comes to the axis, 19 below the ground zone.
Leave it 2 long for now. Keep the open side as drawn: vapor and drips share this hole, and a small
closed tip would choke at 2 torr.
2.
Body. Cut the shank at +1160 and join on 57 x 2.4 for the top. Leave the top open.
3.
Coil. 8 x 1.0 on the 30 mandrel, 14 turns at 14 pitch. If two lengths are needed, put the join in the

… (the rest is in the original file)
```

## G-26-1187\_revA\_CD-15C\_glass.pdf

[Open the file](output/G-26-1187_revA_CD-15C_glass.pdf) · PDF, 3.2 MB

```
--- page 1 of 3 ---
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
CD-15C GLASS - ASSEMBLY
SO 26-1187
Borosilicate 3.3
G-26-1187-1
1:3
A / 1 of 3
FRONT (looking along +Y), in section
-70  drip tip
0  datum, pot neck face
+35  lower jacket seal
+58  packing support
+120  clamp B
+620  clamp C
+670  pump stem
+726  bellows, mid
+762  top of packing
+787  thermowell tip
+816  upper jacket seal
+945  solenoid, iron core
+1052  joint 55/50, top
+1269  coolant in / out
+1296  vent ball
+1385  tie bar
A
B
C
D
E
F
G
G
H
CONDENSER, G-26-1187-3
lifts off at the 55/50 joint
COLUMN, G-26-1187-2
one fused piece, -70 to +1052
DIVIDER DV-3 rev D
lifts out from above
BELLOWS
keep it free,
see note 3
1376 = top of condenser when
lifted 71 to clear the joint
12 x 1.2 arm, 30°
ball on cooler at +800
SIDE (looking along -X), in section
hooks, 2 pl
HEAD SET-UP, 1:1
front, divider at rest, swung position dashed
+878.5 well
+899 arm lip
+905 spout
+957 pivot
+973 cup rim
+983 drip tip
+1002
+1052
SM-2 pole face
at X +30
ST 55/50, PTFE sleeve,
no grease
HEAD SET-UP, 1:1
side, looking along -X
hook seat
+955.5
HOW THE GLASS MEETS THE FRAME (F-2207 rev C)
REF FRAME
GLASS
REMARKS
A
Pot cradle, spring
45/50 ground zone Z -50 to 0
Pot comes up to the column. Column does not move
down.
B
Clamp, Z +120 ±5
Plain jacket, 64 dia
Nearest glass feature: lower jacket seal at +35.
C
Clamp, Z +620 ±5
Plain jacket, 64 dia
Pump stem guard starts at +658, bellows at +705.
Leave C where it is.
D
Cooler, X +165, Z +800
S 18/9 ball, same center, 30°
Arm rises 0.7 when hot. The spring bracket takes it.
E
Solenoid, slot +920 to +980
Iron core at Z +945, X +17
Set pole face at X +30: 13 to core (14 max), 1.5 clear
of glass.
F
Vent hose, X -190, Z +1300
S 18/9 ball, X -77, Z +1296
Hose comes in from the left, under the tie bar.
G
Coolant, Z +1060 / +1320
Two 10 barbs, Z +1269
IN at left rear, OUT at left front. 500 tails reach both.
H
Tie bar underside, +1385
Highest glass +1305
Lift to clear the joint is 71. Top then at 1376, 9 under
the bar.
NOTES
1.
Z heights are the frame datum: Z 0 = top face of pot neck with the joint home. X + is
toward the cooler, Y + toward the back plate. On this sheet both views sit on the
same coordinates as F-2207, so the DXF drops straight onto the frame. Frame parts
and the solenoid are on layer METAL.
2.
HOLD. The jacket has a bellows, which departs from CAR-24-031 section 4 and
GSP-07 section 6. Cut no glass for G-26-1187-2 until QA has signed the deviation.
QD no. ____________ The condenser, -3, is not held.
3.
Use both clamps, B and C, as F-2207 shows. Both grip the plain jacket below the
bellows. Above Z +650 put nothing rigid on the glass: no third ring, no guard bearing
on it. If the top needs steadying, use a loose loop round the condenser. The bellows
takes up about 0.6 each run.
4.
55/50 joint: PTFE sleeve from stores (good to 250 °C, vapor is 210). No sleeve on
the 45/50 pot joint, it runs at about 300.
5.
To clean the divider: pot cool, vacuum let up. Take off the vent hose and coolant tails.
Lift the condenser 71 straight up, bring it forward from under the tie bar, then lift DV-3
out by the rim. The rest stays in the frame.
6.
Neck from +822 to +1000 has no vacuum jacket. Wrap it loosely with a removable
glass-wool sleeve. Leave a window for the solenoid, and stop it above the bellows.
7.
Mesh guard on before any vacuum or heat, standing clear of the glass.
TEST STAND, BEFORE IT SHIPS
1.
Whole assembly at 2 torr, cold: rise no more than 0.5 torr in 10 min.
2.
Divider: at rest every drop goes down the column. Energized, every drop goes to the
arm. Try it 20 times.
3.
Four full heat-ups, cold to 310 °C in the pot in 40 min, in this frame, both clamps at 4
N·m. Cool to room temperature between. Most of the old jackets cracked within four.
Look at both jacket seals and the arm seal after each.
4.
Pass: no cracks, jacket vacuum still good (outside stays near 50 °C), same leak rate
as the first test.
PIECES
G-26-1187-2 Column: pot joint, packed tube, vacuum jacket, divider housing, thermowell,
arm. One piece.
G-26-1187-3 Condenser: coil, drip tip, vent. One piece.
DV-3 rev D Divider insert. Existing print, not redrawn here.
TOLERANCES UNLESS GIVEN
Overall length ±2. Seal position ±1.5, to the center of the seal. Ball center ±1 each way.
Side arm ±1°. Runout joint to joint 1.5 per m. Bends and hooks ±1 in a jig. Coil height ±3.

--- page 2 of 3 ---
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
COLUMN, JACKETED, WITH HOUSING
SO 26-1187
Borosilicate 3.3
G-26-1187-2
1:2.5
A / 2 of 3
-70  drip tip, long side
-50  ground zone, bottom
0  ground zone, top (datum)
+35  LOWER JACKET SEAL
+58  support, packing sits here
+80  shank to column tube
+670 ±3  pump stem
+705  bellows, start
+747  bellows, end
+762  packing fill line
+787 ±2  thermowell tip
+816  UPPER JACKET SEAL
+846  housing to column tube
+878.5  well through wall
+962  hooks to wall
+1002  ground zone, bottom
+1052  top of joint
S 18/9 ball, at
X +165, Z +800
±1 each way
arm seal, X +28.5
Z +878.8, 30° ±1
JACKET
64 x 3.2
COLUMN TUBE
41 x 2.0
(37 bore)
HOUSING
57 x 2.4
(52.2 bore)
clamp C
zone
clamp B
zone
SECTION ON XZ, looking along +Y, 1:2.5
CLEAR STRIP
10 wide, +50 to
+765. Same at
the back (+Y)
silvered
both walls
fill line
on glass
FRONT, OUTSIDE
DETAIL A, HEAD, 1:1
LIP, high side to the axis,
Z +899 ±1, low side 4 lower
+787 tip
+816
+846
+850 bend
+878.5
+910 end
+962 hook
+1002
+1052
well 8 x 1.0
45°, bend R20
arm 12 x 1.2
ball shank joins here,
45 from the wall seal
ST 55/50 outer, its own
57 x 2.4 shank makes
the housing
DETAIL B, LOWER END, 1:1
-70
0
+35
+58
+80
8.3 gap
(8.0 min)
ST 45/50
inner
DETAIL C, BELLOWS AND STEM, 1:1
guard cap, soft
silicone bed
+670
+705
+747
+816
Bellows travel: 3 x 0.25 = 0.75. Needed: 0.54 hot, 0.61 at worst.
SECTION AT PACKING, 1:1
seen from above, front at bottom
heavy line = silver
PACKING SUPPORT, Z +54, 1:1
4 indents at 45° to the strips
9 wide, 9 deep, tops level at +58 within 1.
About 70% of the bore stays open.
HOOKS AT Z +957, 1:1
seen from above
3 rod. Seats at +955.5, level within 1.
Arm is at +X, well at -X.
HOOK, 2:1
on YZ, +Y side
HOLD: BELLOWS NEEDS A SIGNED QA DEVIATION BEFORE GLASS IS CUT
(CAR-24-031, GSP-07 section 6). QD no. ______________
ORDER OF WORK
1.
Try-out. Roll three convolutions on an offcut of 64 x 3.2 first. 14 pitch, 8 proud, no wall under 1.6. If
it will not roll clean, stop and ask. Do not change the wall or the count.
2.
Jacket. 64 x 3.2. Gauge it: at least 8.0 gap all round over the 41 tube. Roll the bellows. Seal on the
8 x 1.0 stem, leave it 70 long. Tool both ends in round to 42 bore so they slide on the 41 tube.
3.
Pot end. 45/50 inner blank, shank cut at +80 and joined to 41 x 2.0. Blow the seal flush so the
jacket will pass over it. Form the drip tip, 20 below the ground zone, cut at an angle. Push in the
four indents at +54.
4.
Housing. 55/50 outer blank. Working from the open bottom: arm stub with its turned-up lip (bend
R12 to center), cut 45 outside the wall; then the thermowell; then both hooks, with a DV-3 in as the
gauge. Last, draw the bottom in round the well from 57 to 41.
5.
Slide the jacket on from the plain top of the column tube, bottom end first. Rest it just above the
45/50, padded.
6.
Join housing to column tube at +846. Well tip at +787, on axis within 1. If it is off, let it be toward
-X, so drips off the divider pass it on the arm side. Arm to +X, hooks on ±Y, indents at 45°.
7.
Bring the jacket up. Stem to -X. Close +35 first, then +816. Let the bellows sit at its own free length
while the last seal sets: no push, no pull.
8.
Off the lathe. The finished arm swings 174 and the big lathe clears 160. In the jig, join the ball
shank to the stub, ball center X +165, Z +800.
9.
Anneal whole (see below), same shift as steps 5 to 8.
10. Check: polariscope, helium on every seal through the stem, dimensions, then DV-3 in place with
water. At rest all of it goes down the column, swung all of it goes out the arm.
11. Silver in two halves through the stem, so the strips come out clear. First half: lay the column flat,
+X down, stem up. Fill to 5 below the centerline, about 450 ml, and note the volume. Silver, pour
out, rinse. Second half: put in the same volume with the stem up, cork the stem, and roll the
column over in one move so +X is up. Silver, pour out, rinse. That leaves 10 wide unsilvered, front
and back, on both walls.
12. Dry, pump, bake at 330 °C for 4 h (the inner wall sees 300 in use). Seal off at 0.00001 torr (1E-5)
or better. Leave the tip 20 proud. Fit the guard cap.
13. Mark the fill line at +762 on the front of the jacket, and the drawing and serial number just above
the lower jacket seal.
IF ALAN HANDS OVER TO KYLE
Good places to stop: after 3, after 4, after 9. Parts left overnight go through the oven first, whole. Do
not stop between 5 and 9. Initial each step on this print.
HEAT TREATMENT
Oven no. 2, whole, straight along the V-blocks, arm flat, stem open. Finished length 1122 in 1138
usable: center it, 15 or more off each end wall. Blocks under the jacket either side of the bellows and
under the housing, none under the bellows. 560 °C, soak 60 min (or double the normal soak if longer,
per the CAR). Then 1 °C a min to 490, 3 °C a min to 300, door shut to 50. No flame annealing. Nothing
but the stem tip is worked after this.
TOLERANCES AND FINISH
Overall 1122 ±2. Seals ±1.5 to the center of the seal. Ball center ±1. Arm ±1°. Hooks and lip ±1 in the
jig. Runout joint to joint 1.5 per m. Housing round within 1. Fire polish all open ends. Cover ground
zones when working, no flame seal within 30 of one.

--- page 3 of 3 ---
BLACKLAND PETROLEUM INSTRUMENTS, INC.
2740 Manor Way, Dallas, TX 75235      dimensions in mm unless stated
DRAWN BY / DATE
TITLE
CHECKED BY / DATE
PROJECT / SO
MATERIAL
QA RELEASE / DATE
DRAWING NO.
SCALE
REV / SHEET
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
CONDENSER
SO 26-1187
Borosilicate 3.3
G-26-1187-3
1:1
A / 3 of 3
+983  drip tip
+1002  ground zone, bottom
+1052  ground zone, top
+1058  coil, bottom
+1160  shank to body tube
+1262  coil, top
+1269  COOLANT IN / OUT
+1283  VENT SEAL
+1296  vent ball center
+1301  top of dome
BODY 57 x 2.4
(55/50 shank, then
57 tube above +1160)
COIL 8 x 1.0, 14 turns,
14 pitch, 30 bore, 46 OD,
wound on the 30 mandrel
CENTER TUBE 8 x 1.0
takes cold glycol
to the bottom turn
ST 55/50 inner
VENT 12 x 1.2, rises 15° ±1
S 18/9 ball, 50 to ball center
10 barb x 60, two,
45° either side of the vent
SECTION ON XZ, looking along +Y, 1:1
glycol OUT barb shown in front, IN barb is behind it
PLAN, 1:1
seen from above, front at bottom
GLYCOL IN, left rear
GLYCOL OUT, left front
VENT
45°
45°
DRIP TIP, 2:1
drip point on axis
within 3
open side: vapor goes up here.
Do not close it to a small tip.
condensate runs
down the long side
When it sits in the column the point must be 8 to 12 above the divider cup.
ORDER OF WORK
1.
Drip tip. 55/50 inner blank. Below the ground zone draw the tube in to a 28 throat. Cut it at an angle,
long side at -X, and sweep the long side in so the point comes to the axis, 19 below the ground zone.
Leave it 2 long for now. Keep the open side as drawn: vapor and drips share this hole, and a small
closed tip would choke at 2 torr.
2.
Body. Cut the shank at +1160 and join on 57 x 2.4 for the top. Leave the top open.
3.
Coil. 8 x 1.0 on the 30 mandrel, 14 turns at 14 pitch. If two lengths are needed, put the join in the
center tube or the third turn up, full bore. Bring the bottom turn in to the axis and up the center. Turn
both ends outward, level, to stop just inside the body wall. Test the coil at 1 bar air, under water and
behind a shield, before it goes in.
4.
Lower the coil in from the top. It hangs by its two tails only. Keep 2 or more clear of the wall all round.
Shim it with cork, taken out later.
5.
Blow out at +1269, 45° each side of -X, seal the tails in and put on the two 10 barbs. Center tube
goes to the LEFT REAR barb, marked IN. Top turn goes to LEFT FRONT, marked OUT.
6.
Pull the dome closed at the top. Coil stays 10 or more below it (drawn 29).
7.
Vent. Seal the 12 x 1.2 ball shank in the dome shoulder at +1283, toward -X, rising 15° so drips run
back.
8.
Anneal whole. Then fit it to its column with sleeve and DV-3 in, and trim the point to sit 10 above the
cup (8 to 12). Fire polish the point with a small flame and put the piece through the oven again.
9.
Check under the polariscope. Coil at 1 bar air again. Body at 2 torr, rise no more than 0.5 torr in 10
min.
HEAT TREATMENT
Oven no. 1 or no. 2, whole, coil and vent open. 560 °C, soak 30 min. Then 1 °C a min to 490, 3 °C a min
to 300, door shut to 50.
TOLERANCES AND FINISH
Overall 318 ±2. Seals ±1.5. Vent ball center ±1 each way. Vent angle ±1°. Coil height ±3, never under
200. Fire polish open ends. Cover ground zones when working, no flame seal within 30 of one (the drip
tip is the exception, GSP-07 section 3). Nothing may stand above Z +1305, or it will not clear the tie bar.
WHY IT COMES APART HERE
The divider has to lift out past this joint. Its cup is 42 across and a 45/50 socket is only 40 at the small
end, so this joint is 55/50.
```
