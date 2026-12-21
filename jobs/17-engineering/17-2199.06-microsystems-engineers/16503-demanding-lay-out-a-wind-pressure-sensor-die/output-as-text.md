# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP5D\_revA\_drawing\_set.pdf

[Open the file](output/TP5D_revA_drawing_set.pdf) · PDF, 80 KB

```
--- page 1 of 4 ---
YELLOWHOUSE WIND INSTRUMENTS, INC.  LUBBOCK, TX
SCHEMATIC: DIE, PACKAGE, BOARD
TP5D  REV A   SHEET 1 OF 4
DRAWN M. OLSON  19 FEB 2026
CHECKED ________
APPROVED ________
NO SCALE
TP5D DIE IN PKG-0718, ON TP5-PCB-203 REV F (U1)
TP5D DIE
n-type device layer, one common layer, under every element
PKG-0718
1
wire
1
EXC_A
2
wire
2
SIG_P
3
wire
3
SIG_N
4
wire
4
EXC_B
5
wire
5
AVDD_T
6
wire
6
TEMP_P
7
wire
7
TEMP_N
8
AGND
no wire
R1  4.98k
left edge
I perpendicular
R2  4.98k
bottom edge
I parallel
R3  5.00k
top edge
I parallel
R4  5.00k
right edge
I perpendicular
P
N
n+ contacts (NPLUS)
p-n junctions of all p-type elements
R5  9.99k  temp element
on the rim, off the membrane
TP5-PCB-203 REV F (unchanged)
U5A  SPDT
D
IN = CHOP
S1
AVDD
S2
U5B  SPDT
D
IN = CHOP
S1
S2
AVDD
R11 1.00k
R12 1.00k
C11 100n
C12 10n
C13 10n
U3  24-bit ADC
AIN0
AIN1
counts = AIN0 - AIN1
REFP = AVDD, REFN = AGND
GPIO1 = CHOP
R17 0R, fitted
C17 100n
AVDD  3.30 V, highest supply on the board
U3 AIN2, IDAC1 (50 µA)
U3 AIN3
lid and seal ring only, grounded inside the package
Node
CHOP
EXC_A
EXC_B
SIG_P, SIG_N
TEMP_P
n-layer (AVDD_T)
Junctions
Phase A
low
3.30 V
0 V
about 1.65 V
0.50 V
3.30 V
0 to 3.3 V rev.
Phase B
high
0 V
3.30 V
about 1.65 V
0.50 V
3.30 V
0 to 3.3 V rev.
NOTES
1. Arrows by R1 to R4 show the resistance change when tap pressure (P1, cavity side) is above reference. The membrane bows up, so the front surface at the edge is
    in compression: R1 and R4 fall, R2 and R3 rise. In phase A, SIG_P rises and SIG_N falls. Counts go up with tap pressure, same as TP4.
2. Pin 5 gets a wire on TP5D. It had none on TP4. TP5D resistors are p-type regions in one common n-type layer. The layer has to sit at the highest voltage
    at all times or the junctions turn on. EXC_A and EXC_B each go to 0 V in one phase, so neither can hold it. AVDD_T can, with R17 fitted.
3. Do not remove R17. Do not tie pin 5 to EXC_A, EXC_B or AGND.
4. Arm values are pad to pad as drawn, nominal sheet resistance, 25 °C. R3 and R4 include a 22 ohm p+ crossunder in the SIG_N lead. It carries no bridge current.
5. Net names and pin numbers are those of TP5-PCB-203 rev F and tp5_adc_config.h (firmware v3.4).
6. Expected output at +5.0 kPa, 25 °C, nominal process: +12.3 mV/V in phase A (40.7 mV at 3.30 V). Same size, opposite sign in phase B.

--- page 2 of 4 ---
YELLOWHOUSE WIND INSTRUMENTS, INC.  LUBBOCK, TX
LAYOUT: WHOLE DIE, FRONT VIEW
TP5D  REV A   SHEET 2 OF 4
DRAWN M. OLSON  19 FEB 2026
CHECKED ________
APPROVED ________
DIM µm
FAB
FAB
1
2
3
4
5
6
7
R3
R2
R1
R4
R5
MEMBRANE  1647.5 SQ NOM
12 µm thick. No metal inside.
1647.5  membrane (result, not drawn)
2382  BSE window, drawn
3040  sawn die, nominal
2730  pad centers
2382  BSE window, drawn
700
700
700
350
3040  sawn die, nominal
3000  active area
pin 1 mark
SIG_N crossunder (sheet 3, detail C)
LAYERS
METAL
Al-1%Si, 1.0 µm
PPLUS
p+ links and leads
PIEZO
resistors
NPLUS
n+ contact to the device layer
CONT
contact
PASS
pad opening in nitride
BSE
backside nitride window
Membrane edge
nominal, calculated
PADS
Pad
1
2
3
4
5
6
7
Net
EXC_A
SIG_P
SIG_N
EXC_B
AVDD_T
TEMP_P
TEMP_N
X
-1365
-1365
-1365
-1365
1365
1365
1365
Y
1050
350
-350
-1050
-1050
-350
350
Metal 160 x 120. Opening 140 x 100, long side along X.
No pad 8. Finger 8 is the lid ground.
RESISTORS, AS DRAWN (nominal sheet resistance, 25 °C)
R1
R2
R3
R4
R5
Between
EXC_A, SIG_P
SIG_P, EXC_B
EXC_A, SIG_N
SIG_N, EXC_B
TEMP_P, TEMP_N
Edge
left
bottom
top
right
right rim
Current to edge
perpendicular
parallel
parallel
perpendicular
(off membrane)
PIEZO
4 x 54 x 10
4 x 54 x 10
4 x 54 x 10
4 x 54 x 10
446 x 10
Pad to pad
4976 ohm
4976 ohm
4999 ohm *
5001 ohm *
9988 ohm
* Includes the 22 ohm crossunder in the SIG_N lead and its metal. Between bridge nodes the four arms agree within 2 ohm.
KEY DISTANCES
Back land, sawn edge to cavity opening
Pad opening to cavity opening
METAL to membrane edge
R5 to membrane edge (PIEZO)
R1, R4 outer end inside membrane edge
R2, R3 outer side inside membrane edge
METAL to edge of active area
Pin 1 mark to pad 1 metal
Drawn / nom.
325
100
54
536
5.8
10.3
55
15
Worst case
302  (300 min)
92
39
521
-9.3 (over rim)
-4.8 (over rim)
(50 min)
(400 max)
NOTES
1. Origin is the site center. Wafer flat is parallel to X, +Y away from the flat. View is from the front for all layers.
2. Membrane = window + 2 x 4 undercut - 2 x 525 / tan 54.74°. Range 1629.4 to 1665.7 over handle and undercut limits.
3. Worst case stacks registration 6, undercut +2 (land also saw 15); on the membrane side handle ±10 µm as well.
4. The mask file governs: TP5D_revA_SP-PR12_mask.dxf. Do not scale this sheet.

--- page 3 of 4 ---
YELLOWHOUSE WIND INSTRUMENTS, INC.  LUBBOCK, TX
LAYOUT DETAILS AND SECTION
TP5D  REV A   SHEET 3 OF 4
DRAWN M. OLSON  19 FEB 2026
CHECKED ________
APPROVED ________
DIM µm
DETAIL A:  R1, LEFT EDGE (R4 is the mirror image)
membrane edge
EXC_A
SIG_P
54.0
5.8
54.2
28
28
28
PIEZO 10 wide, 4 legs
PPLUS turn 28 x 44
DETAIL B:  R3, TOP EDGE (R2 is the mirror image)
membrane edge
EXC_A
SIG_N
54.0
54.0
54.0
54.0
25.0
25.0
25.0
291.0
10.3
54.2
PIEZO 10 wide
PPLUS link 16 wide
DETAIL C:  SIG_N UNDER EXC_B
EXC_B
SIG_N
SIG_N
108
88  PPLUS
DETAIL D:  R5
7
6
446.0
10 wide
SECTION THROUGH CENTER, RIGHT HALF, AND THE BACK LAND (horizontal and vertical scales differ)
center line
handle 525 ±10
membrane 12 µm, tap pressure from below
cavity
54.74°
823.8
1191  window half width, drawn
325 land
1195  opening, nominal (undercut 4)
1520 ±15  sawn edge
pad
LAND, WORST CASE
Sawn edge, 1520 - 15
Window half width
Undercut, 4 + 2
Registration
Land
TBM-ASM-022, 2.2
µm
1505
-1191
-6
-6
302
300 min
An 1800 membrane on this handle
needs a 2534 window. Worst-case
land would be 226.
NOTES
1. PIEZO overlaps PPLUS by 7 at every end. CONT is 16 x 40 in the arm leads.
2. R1 to R4 use the same four PIEZO pieces and 3 p+ links,
    so end effects and p+ spread cancel in the bridge.
3. PPLUS lead and link lengths are set so the
    perpendicular and parallel arms match.

--- page 4 of 4 ---
YELLOWHOUSE WIND INSTRUMENTS, INC.  LUBBOCK, TX
BOND DIAGRAM, PKG-0718 REV C
TP5D  REV A   SHEET 4 OF 4
DRAWN M. OLSON  19 FEB 2026
CHECKED ________
APPROVED ________
DIM mm
TP5D DIE IN PKG-0718, TOP VIEW, LID REMOVED
MEMBRANE
do not touch
port Ø1.50 below
1
EXC_A
1
W1
2
SIG_P
2
W2
3
SIG_N
3
W3
4
EXC_B
4
W4
5
AVDD_T
5
W5
6
TEMP_P
6
W6
7
TEMP_N
7
W7
8
NC
NC
package index, pin 1 corner
die pin 1 mark (metal arrow, points at pad 1)
die marking TP5D REV A reads upright
cavity opening on die back, 2.390 sq nominal
sawn die 3.040 sq nominal, face up, centered, axes parallel to package
2.730 pad centers
4.200 finger centers
PKG-0718, 7.00 sq
WIRE TABLE
mm from package center, top view
Wire
W1
W2
W3
W4
W5
W6
W7
none
Net
EXC_A
SIG_P
SIG_N
EXC_B
AVDD_T
TEMP_P
TEMP_N
NC
Pad
1
2
3
4
5
6
7
none
Pad X
-1.365
-1.365
-1.365
-1.365
+1.365
+1.365
+1.365
Pad Y
+1.050
+0.350
-0.350
-1.050
-1.050
-0.350
+0.350
Finger
1
2
3
4
5
6
7
8
Finger X
-2.10
-2.10
-2.10
-2.10
+2.10
+2.10
+2.10
+2.10
Finger Y
+1.05
+0.35
-0.35
-1.05
-1.05
-0.35
+0.35
+1.05
Length
0.735
0.735
0.735
0.735
0.735
0.735
0.735
no wire
WIRE COUNT: 7     NC: FINGER 8
DIFFERENT FROM TP4: finger 5 gets a wire on TP5D (W5). TP4 has none there.
AGAINST TBM-ASM-022 REV F
Rule
2.1
2.2
2.5
3.2
3.3
3.4
3.5
3.6
3.8
Die to pocket wall, nominal die, 3.20 pocket
Base land, worst case
Port hole inside cavity opening
Pad opening
Pad pitch
Pad opening to cavity opening, worst case
Wire length
Angle from normal to die edge
Wires per pad and per finger
Limit
0.08 min
0.30 min
fully
0.090 x 0.130
0.200 min
over silicon
0.60 to 2.50
30° max
1
This die
0.080 (see note 6)
0.302
0.37 clear, worst case
0.100 x 0.140
0.700
0.092 clear
0.735, all wires
0°
1
NOTES
1. Wire Al-1%Si, 25 µm, ultrasonic wedge, room temperature. Long side of the pad opening lies along the wire.
2. Die attach filled RTV silicone, 60 µm bond line, on the 0.30 land. Keep RTV out of the cavity and the port.
3. W5 holds the silicon layer at AVDD. The part does not work properly without it.
4. Finger 8 is tied to the lid and seal ring inside the package. Do not wire it to the die. There is no pad 8.
5. No wire crosses another wire or the membrane. Wires leave the die at right angles.
6. At the saw limit (die edge at 1.535) the wall gap is 0.065 in the smallest pocket. Package and fab saw data fix this.
    Trinity Basin to confirm it is acceptable before the wedge program is released.
```

## TP5D\_revA\_layout\_note.docx

[Open the file](output/TP5D_revA_layout_note.docx) · Word document, 40 KB

**To:** Beverly Howard **From:** Maxine Olson **Date:** February 19, 2026

The die is drawn for the March run, with no change to the package or the board. **Expected output is 12.3 mV/V at +5.0 kPa.** That is above the 10.8 must and below the 13.5 target, so the TP4 gain table does not carry over and Joseph has to make a new one. Pin 5 also needs a bond wire, which TP4 did not have and our requirements sheet lists as open.

#### What I settled on, and why

**Membrane 1647.5 µm square, not the 1800 in TP5-AN-031.** The cavity walls slope at 54.74°, so on the 525 µm handle the hole in the back is 742 µm wider than the membrane. Trinity Basin needs 0.30 mm of flat silicon around that hole in the worst case, and they do not waive it. An 1800 membrane leaves 0.226 mm and a 1700 leaves 0.276. I drew a 2382 µm window, which leaves 0.302 mm with saw, registration and etch all at their limits.

**Pin 5 is wired to the silicon layer (AVDD_T).** TP4 resistors sit on oxide. TP5D resistors are p-type areas in one shared n-type layer, and that layer must stay at the highest voltage or the junctions turn on. With excitation switching, EXC_A and EXC_B each spend half the time at 0 V, so neither can hold it. Pin 5 can: the rev F board already feeds it 3.30 V through R17. Switching stays on and the firmware sign and pin order stay as they are.

**Resistor positions set for the correct sign.** Evelyn’s stresses are for pressure on the front. Our tap pressure comes from the back, so every stress changes sign. With that included, SIG_P minus SIG_N rises with tap pressure in phase A. R1 and R4 (current perpendicular to the edge) are on the left and right edges, R2 and R3 (parallel) on the bottom and top. They start 6 and 10 µm inside the edge, so registration error costs almost nothing.

**No metal on the membrane.** The fab allows it, but aluminum there would not return to zero after a temperature cycle. The leads cross the edge in p+ silicon and the nearest metal is 54 µm outside it (39 in the worst case). The temperature element is on the solid rim between pads 6 and 7.

#### Numbers to expect from the die as drawn (25 °C, nominal process)

| **Item (TP5-REQ-014)**    | **Required**                 | **As drawn**                                                                                                           |
|---------------------------|------------------------------|------------------------------------------------------------------------------------------------------------------------|
| 2 Output at +5.0 kPa      | 10.8 min, 13.5 target        | **12.3 mV/V** (40.7 mV at 3.30 V). Device layer at 12.5 or 11.5 µm: 11.4 or 13.4. All fab limits stacked: 11.0 to 13.7 |
| 3 Polarity                | SIG_P - SIG_N rises, phase A | Met                                                                                                                    |
| 4 Nonlinearity            | ±0.6 %, target ±0.4 %        | ±0.25 % FSO, interpolated from Evelyn’s table                                                                          |
| 5 Zero offset from layout | 1.0 max, 0.5 target          | -0.1 mV/V                                                                                                              |
| 6 Zero return after cycle | 0.1 % FSO max                | **Not calculated.** Handled by keeping metal off the membrane; needs a test on first parts                             |
| 7 Bridge arms             | 5.0 kohm ±5 %                | 4.98, 4.98, 5.00, 5.00 kohm, pad to pad. The fab’s ±8 % lot spread comes on top                                        |
| 8 Temperature element     | 10.0 kohm ±5 %               | 9.99 kohm                                                                                                              |
| 9 Its pressure response   | 0.02 % max                   | About 0.002 % (hand estimate of rim bending)                                                                           |
| 10 Leakage to the layer   | 20 nA max                    | Under 0.2 nA for the whole die at 60 °C, with pin 5 wired                                                              |
| 11 Proof, 35 kPa          | Either direction             | Evelyn: not a concern at any size she ran                                                                              |
| 14 Dies in hand           | By May 1                     | Ship April 24, about 640                                                                                               |

The 12.3 uses Evelyn’s stress file and coefficients scaled to 1647.5 µm. Her averaging alone gives 12.9. I then took off 3 % for the p+ leads, which add resistance but little signal, and 1 % because stress falls away from the middle of each edge. The second correction comes from my own plate calculation, not her file.

#### What we are giving up

**The 13.5 target, and with it the TP4 gain table.** I looked at two ways to keep it. An 1800 membrane would fit on the 400 µm handle, but that is June at the earliest and only if two other customers join, or \$46,000 and eleven weeks for our own lot. Minimum-size resistors exactly on the membrane edge reach 13.5 on paper and drop to 12.4 at the registration limit, so real dies would not hold it. Neither is worth losing March over.

#### Who has to act

| **Who**                    | **What**                                                                                                                                                                                                                                                                                    | **By**                         |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| Beverly                    | Sign, and send the DXF to Susan Powell. A late file rolls to the next run and costs \$2,500. Change pin 5 on the Pins sheet of TP5-REQ-014 from “Open” to AVDD_T.                                                                                                                           | Fri Feb 27, 5 pm Mountain      |
| Beverly, Marilyn           | **The May 11 date does not close as planned.** Dies ship Friday April 24. Trinity Basin’s ten working days from Monday April 27 end about May 8 to 11, before we have mounted U1, calibrated or installed anything. Ask Lisa for an early partial lot that covers the 212 taps plus spares. | March 6, with the bond diagram |
| Joseph                     | New gain table: start from 12.3 mV/V and set the final value from the first assembled parts, measured on the board.                                                                                                                                                                         | Before boards go out           |
| Joseph                     | Check settling. With 5 kohm arms, R11, R12 and C11 give a time constant near 0.74 ms, so EXC_SETTLE_US = 900 is only 1.2 time constants and early samples can read low. If TP4 arms are also 5 kohm, this is already in how TP4 behaves.                                                    | With the gain table            |
| Luz                        | Confirm R17 (0R) is on the 1,400 built boards and pin 5 reads 3.30 V. Do not remove it on a later revision.                                                                                                                                                                                 | March 6                        |
| Lisa Tidwell (via Beverly) | Bond diagram, sheet 4: seven wires, not six. Ask her to accept the pocket gap. It is exactly her 0.08 mm minimum at nominal die size and 0.065 if the saw runs to its limit. The package and the fab’s saw set this, not the layout.                                                        | March 6                        |
| Beverly                    | Name someone to run one -20 to +60 °C cycle on the first assembled parts and check zero return (item 6).                                                                                                                                                                                    | First parts, May               |
| Evelyn                     | Look over the 1 % edge correction and the scaled 12.3.                                                                                                                                                                                                                                      | Feb 26                         |

#### Checks on the mask file

I checked the saved DXF against every Manzano section 5 rule and the section 3.1 format, with no violations, and traced the connections from the file back to the schematic. Manzano’s own check is the one that releases it. Their template layers are untouched. Three outline layers named X\_ show the membrane, back opening and sawn die; the fab ignores them.

## TP5D\_revA\_SP-PR12\_mask.dxf

[Open the file](output/TP5D_revA_SP-PR12_mask.dxf) · CAD drawing (DXF), 37 KB

```
Drawing with 115 objects on the layers 0, Defpoints, PIEZO, PPLUS, NPLUS, CONT, METAL, PASS, BSE, ACTIVE, STREET, FAB_KEEPOUT, X_MEMBRANE_NOM, X_BACK_OPENING_NOM, X_SAWN_DIE_NOM
Text in the drawing:
```
