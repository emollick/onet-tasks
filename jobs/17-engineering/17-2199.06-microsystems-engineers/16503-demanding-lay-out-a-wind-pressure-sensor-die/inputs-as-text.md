# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_TP5D\_gain\_and\_dates.eml

[Open the file](inputs/FW_TP5D_gain_and_dates.eml) · email, 1 KB

```
From: Dakota OBrien <dobrien@yellowhousewind.com>
To: Beverly Howard <bhoward@yellowhousewind.com>
Cc: Joseph Rodriguez <jrodriguez@yellowhousewind.com>
Date: Thu, 12 Feb 2026 09:37:41 -0600
Subject: FW: TP5D gain and dates

Beverly, forwarding this so it is in one place.

For the deployment I care about dates first. We have 212 taps going on eleven
buildings starting May 11 and the contract has no slack. If I get 13.5 mV/V the
TP4 gain table carries over and nobody touches the calibration software. If it
comes in lower I can live with it down to the number in the requirements sheet.
Below that we lose the 1 Pa steps that the university people are paying for.

Dakota

---------- Forwarded message ----------
From: Joseph Rodriguez
Date: Wed, Feb 11, 2026 at 5:12 PM
Subject: TP5D gain and dates
To: Dakota OBrien

A new gain table is half a day for me plus a day of checking, as long as I know
the number before the boards go out. Sign and pin order are different. Those are
in the record format and on the boards, so they have to stay.

Excitation switching stays on too. It took the zero drift on the roof units from
about 9 Pa to under 1 Pa last summer and I am not giving that back.

Joseph
```

## Manzano\_SP-PR12\_Design\_Manual\_rev4.pdf

[Open the file](inputs/Manzano_SP-PR12_Design_Manual_rev4.pdf) · PDF, 58 KB

```
--- page 1 of 5 ---
MMF-DM-112 rev 4  |  SP-PR12 Design Manual  |  Issued 14 Oct 2025
Page 1
SP-PR12
Shared-run piezoresistive bulk process on 12 µm SOI
Design Manual, revision 4
Manzano Microfabrication, Inc.
Albuquerque, New Mexico
Document MMF-DM-112   Issued 14 October 2025   Supersedes rev 3 (March 2024)
Process contact: Susan Powell, shared-run coordinator
Rev
Date
Change
2
Aug 2022
METAL changed from pure Al to Al-1%Si. Backside aligner replaced.
3
Mar 2024
45 degree edges accepted on front layers. PIEZO lateral diffusion re-measured (4.2).
4
Oct 2025
Saw position data added (2.4). Optional 400 µm handle added (2.3). Rule BSE.4 added.
Registration marks moved to two corners.

--- page 2 of 5 ---
MMF-DM-112 rev 4  |  SP-PR12 Design Manual  |  Issued 14 Oct 2025
Page 2
1. Process summary
SP-PR12 makes junction-isolated p-type piezoresistors in an n-type silicon device layer, with one metal level, and a
wet-etched cavity from the back that stops on the buried oxide. It is run as a shared run four times a year. Each
customer buys one or more sites, and every site is stepped across the wafer. All customers on a run get the same
starting material, implants, film thicknesses and cavity etch.
Figure 1. Cross-section, not to scale. Front side is up.
1.1 Sequence
Step
Operation
Mask layer
1
Field oxidation, 0.6 µm
2
Boron implant, resistor level; partial drive
PIEZO
3
Boron implant, high dose
PPLUS
4
Phosphorus implant, high dose
NPLUS
5
Final drive and re-oxidation (junction depths: PIEZO 1.4 µm, PPLUS 2.2 µm, NPLUS 1.8 µm)
6
Contact etch through field oxide
CONT
7
Sputter 1.0 µm Al-1%Si, wet etch, sinter 450 °C
METAL
8
PECVD nitride 0.4 µm over metal, opened at pads; nitride is then cleared from inside the
membrane area by the fab
PASS
9
Backside nitride patterned, aligned to front through double-side aligner
BSE
10
30% KOH at 80 °C, front side in a sealed chuck, stop on BOX
11
BOX stripped from cavity in buffered HF
12
Saw
(street)
The device layer is continuous across the whole site. There is no trench or mesa etch in this process; devices in one
die share the same n-type layer. The BOX separates that layer from the handle, and the handle has no contact from
the front.

--- page 3 of 5 ---
MMF-DM-112 rev 4  |  SP-PR12 Design Manual  |  Issued 14 Oct 2025
Page 3
2. Starting material and geometry
Item
Value
Notes
Device layer
12.0 ± 0.5 µm, n-type (P), 3 to 5 ohm·cm, (100)
Membrane thickness after steps 10 and 11
Buried oxide
1.0 ± 0.05 µm
Handle
525 ± 10 µm, n-type, (100)
Shared-run standard
Primary flat
<110>
Parallel to site X axis. BSE is referenced to an
etched fan pattern, residual rotation under
0.05°
Wafer diameter
100 mm
2.1 Site
Site pitch is 3100 µm in X and Y. The active area is 3000 x 3000 µm centered on the site; the remaining 100 µm is
street. Nothing may be drawn in the street. Site origin (0,0) is the center. Site +Y is away from the flat.
2.2 Registration marks
The fab puts its marks in two 150 x 150 µm boxes at the upper right and lower left corners of the active area. They are
shown on layer FAB_KEEPOUT in the template. Keep all layers out of them. BSE is excepted if it has to pass below.
2.3 Handle options
Option
Handle
Availability
Cost basis
R12-525
525 ± 10 µm
All shared runs (March, June, September, December)
Site price
R12-400
400 ± 10 µm
June and September shared runs only, when at least
three customers ask for it, or as a dedicated lot
Site price plus 35%. Dedicated
lot: quote
2.4 Saw
Diced with a nominal 60 µm kerf. Measured over 22 lots, each sawn edge lies 1520 ± 15 µm from the site center
(limits, including kerf width and blade placement). Sawn die size is 3040 µm nominal.
2.5 Backside registration and etch
BSE to front-side layers: ± 6 µm in X and in Y (limits). At full etch depth the silicon opening at the back surface is larger
than the drawn BSE window by 4 ± 2 µm on every side because the nitride mask is undercut. Etch depth equals the
handle thickness of the individual wafer.
BSE is drawn as the window in the backside nitride. The fab does not bias or resize it. The membrane size that results
is the designer's responsibility.

--- page 4 of 5 ---
MMF-DM-112 rev 4  |  SP-PR12 Design Manual  |  Issued 14 Oct 2025
Page 4
3. Layers and data format
Layer name
Drawn area means
Color in template
PIEZO
Resistor implant
7
PPLUS
p+ implant: low-resistance links and contact areas to PIEZO
1
NPLUS
n+ implant: contact areas to the n-type device layer
3
CONT
Contact hole
2
METAL
Metal stays
5
PASS
Nitride is removed (pad openings)
4
BSE
Backside nitride is removed
6
ACTIVE, STREET, FAB_KEEPOUT
Reference only. Leave as supplied. Not made into masks
8
3.1 DXF submission
AutoCAD R2000 or later, ASCII, units of 1 µm. Closed polylines only on mask layers, no arcs, splines, hatches, blocks
or text entities. Labels have to be drawn as polygons. Overlapping shapes on one layer are merged. Grid is 0.5 µm.
Edges on front layers may be at 0, 45 or 90 degrees; BSE edges at 0 or 90 degrees only. All layers, including BSE,
are drawn as seen from the front of the wafer. The mask shop does the mirroring. Construction geometry may stay in
the file on other layers if the names start with X_; these are ignored.
Draw one site. The fab does the step and repeat.
3.2 Release
A submission is released when the fab's rule check is clean. There are no waivers on shared runs. The rule check is
geometric. The fab does not review circuit function, bias or mechanical performance.
4. Electrical data
4.1 Sheet and contact resistance, 25 °C
Layer
Nominal
Range
Temperature
coefficient
PIEZO
250 ohm/sq
± 8% lot to lot, ± 0.5% within a die
+0.14 %/°C
PPLUS
15 ohm/sq
± 10%
+0.10 %/°C
NPLUS
12 ohm/sq
± 10%
METAL
0.03 ohm/sq
± 10%
+0.38 %/°C
Contact, METAL to PPLUS or NPLUS
3 ohm for a 400 µm² hole
Scales with 1/area
4.2 Lateral diffusion
The conducting width of PIEZO is the drawn width plus 1.2 µm (0.6 µm per side). Length is set by the gap between
PPLUS edges and is taken as drawn. PPLUS may be taken at drawn width for leads of 15 µm and wider.
4.3 Junctions and crossings
PIEZO and PPLUS to device layer: breakdown above 14 V, leakage below 2 nA/mm² at 60 °C and 3 V reverse.
METAL over field oxide to any silicon: 5.8 nF/cm², breakdown above 80 V. METAL may cross PPLUS or PIEZO over
field oxide without limit on overlap area.

--- page 5 of 5 ---
MMF-DM-112 rev 4  |  SP-PR12 Design Manual  |  Issued 14 Oct 2025
Page 5
5. Layout rules
All dimensions in µm, as drawn. "Space" applies between separate shapes on the same layer unless another layer is
named.
Rule
Description
Min
PZ.1
PIEZO width
8
PZ.2
PIEZO space
10
PZ.3
PIEZO overlap into PPLUS at each end
5
PZ.4
PIEZO to NPLUS space
20
PP.1
PPLUS width
10
PP.2
PPLUS space
12
PP.3
PPLUS to NPLUS space
15
PP.4
PPLUS to unrelated PIEZO space
12
NP.1
NPLUS width
20
CT.1
CONT width and length
8 x 8
CT.2
CONT space
8
CT.3
CONT enclosure by PPLUS or NPLUS. CONT is not allowed on PIEZO alone or on undoped
device layer
4
CT.4
CONT enclosure by METAL
4
MT.1
METAL width
10
MT.2
METAL space
10
MT.3
METAL to edge of active area
50
MT.4
METAL stroke width in labels
8
PA.1
PASS enclosed by METAL
5
PA.2
PASS to CONT space
10
AA.1
PIEZO, PPLUS, NPLUS to edge of active area
30
BSE.1
Number of windows per site
1 (max)
BSE.2
Window width, each axis
900
BSE.3
Window edge to edge of active area
120
BSE.4
Window shape: rectangle without notches or added corner shapes
KO.1
Any mask layer except BSE to FAB_KEEPOUT
0 (no overlap)
Note on METAL. METAL may be drawn anywhere in the active area subject to MT.1 to MT.4. The process has no
exclusion over the cavity or the membrane.
Note on BSE.3. This is the fab's handling limit for an unsawn wafer. Assembly houses normally want more.
6. Shared-run calendar
Run
Data due
Wafers start
Sawn dies ship
SR-26-1
Fri 27 Feb 2026, 5 pm MT
9 Mar 2026
24 Apr 2026
SR-26-2
Fri 29 May 2026
8 Jun 2026
24 Jul 2026
SR-26-3
Fri 28 Aug 2026
7 Sep 2026
23 Oct 2026
SR-26-4
Fri 20 Nov 2026
30 Nov 2026
22 Jan 2027
```

## PKG-0718\_rev\_C.pdf

[Open the file](inputs/PKG-0718_rev_C.pdf) · PDF, 36 KB

```
1
2
3
4
5
6
7
8
INDEX
7.00 ±0.10 SQ
POCKET 3.20 +0.10 / -0.00 SQ
FINGER CENTERS 4.20
Ø1.50 THRU
TOP VIEW, LID REMOVED
DIE, FACE UP
PORT P1 (BASE)  "TAP"
open to wall tap fitting
PORT P2 (LID TUBE)  "REF"
to reference manifold, via desiccant
BASE 0.70
SHELF 0.55
RING 0.90
SECTION THROUGH CENTER (NOT TO SCALE)
FINGER
X
Y
USE IN TP5
1
-2.10
+1.05
Sensor
2
-2.10
+0.35
Sensor
3
-2.10
-0.35
Sensor
4
-2.10
-1.05
Sensor
5
+2.10
-1.05
Spare on TP4 die, taken to PCB
6
+2.10
-0.35
Temp element
7
+2.10
+0.35
Temp element
8
+2.10
+1.05
Tied inside to lid and seal ring
NOTES
1. Dimensions mm. Finger coordinates are finger centers from package center, top view. Finger 0.60 x 0.35, gold flash over nickel.
2. 96% alumina, three layer. Castellations connect straight out from fingers, same number as PCB pin.
3. Wet side is P1. Rain and wash water reach the tap line. P2 side is dry air only, so wires, pads and metal stay on P2 side.
4. Die axes parallel to package axes. Die center on package center ±0.05.
5. Finger 8 grounds lid. Do not wire to die.
YELLOWHOUSE WIND INSTRUMENTS, INC.   LUBBOCK, TX
PACKAGE, 8 FINGER, DIFFERENTIAL, CERAMIC      PKG-0718   REV C   SHEET 1 OF 1
DRAWN L. HAYES  19 JUN 2024    REV C: FINGER 8 TIED TO LID  08 JAN 2025    1,650 PCS IN STOCK
```

## PKG-0718\_rev\_C\_cavity.dxf

[Open the file](inputs/PKG-0718_rev_C_cavity.dxf) · CAD drawing (DXF), 21 KB

```
Drawing with 29 objects on the layers 0, Defpoints, BODY, POCKET, SHELF, BOND_FINGER, PORT_HOLE, CASTELLATION, TEXT
Text in the drawing:
1
2
3
4
5
6
7
8
PKG-0718 REV C  TOP VIEW, LID REMOVED  MM
```

## RE\_March\_shared\_run\_site.eml

[Open the file](inputs/RE_March_shared_run_site.eml) · email, 1 KB

```
From: Marilyn Vargas <mvargas@yellowhousewind.com>
To: Beverly Howard <bhoward@yellowhousewind.com>
Cc: Dakota OBrien <dobrien@yellowhousewind.com>
Date: Tue, 10 Feb 2026 14:22:08 -0600
Subject: RE: March shared run, our site

Beverly,

Site is paid. One site on SR-26-1, PO 26-0117, $11,400. Susan Powell at Manzano
says about 640 sawn dies from our site, shipped April 24. Data goes to her by
5 pm Mountain on Friday the 27th. She was clear that a late file rolls to the
next run and we pay a $2,500 move fee.

I asked her about the thinner wafers you mentioned. Not on the March run. June
at the earliest and only if two other customers want them too, so far nobody
does. A lot of our own would be $46,000 and eleven weeks.

Lisa Tidwell at Trinity Basin has us down for assembly the week of April 27.
She wants the bond diagram by March 6 so she can make the wedge program.

Marilyn

> From: Beverly Howard
> Sent: Monday, February 9, 2026 4:51 PM
> To: Marilyn Vargas
> Subject: March shared run, our site
>
> Hi Marilyn, did the Manzano PO go through? And can you ask Susan whether the
> 400 micron wafers are an option for us, and what that does to the date?
> Thanks! B
```

## SP-PR12\_site\_template.dxf

[Open the file](inputs/SP-PR12_site_template.dxf) · CAD drawing (DXF), 15 KB

```
Drawing with 4 objects on the layers 0, Defpoints, PIEZO, PPLUS, NPLUS, CONT, METAL, PASS, BSE, ACTIVE, STREET, FAB_KEEPOUT
Text in the drawing:
```

## TBM-ASM-022\_rev\_F\_die\_attach\_wirebond.pdf

[Open the file](inputs/TBM-ASM-022_rev_F_die_attach_wirebond.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
TBM-ASM-022 rev F  |  Die attach and wirebond rules, open-cavity sensors
Page 1
Trinity Basin Microassembly LLC
Richardson, Texas
TBM-ASM-022 rev F, 3 November 2025. Customer design rules: die attach and wirebond, open-cavity ceramic
sensor packages. Contact: Lisa Tidwell, applications
1. Scope
For silicon pressure and flow dies attached over a ported base and bonded with aluminum wedge wire. These are the
limits we quote and build to. Anything outside them comes back to you before we start.
2. Die attach over a port
No.
Rule
Limit
2.1
Sawn die to pocket wall, each side, at nominal placement and smallest pocket
0.08 mm min
2.2
Base land: flat silicon on the back of the die from the sawn edge to the edge of the cavity
opening, on all four sides. This is an as-built limit at the worst combination of saw position,
backside mask registration and etch, not an average. The adhesive is screened to fit a 0.30 mm
land
0.30 mm min
2.3
Adhesive
Filled RTV silicone, 60
µm bond line, cured
150 °C
2.4
Tilt
1.0° max
2.5
Port hole in package base
Must be fully inside the
cavity opening
Background to 2.2: dies built for another customer at 0.25 to 0.28 mm land in 2024 leaked across the attach at 9 of 60
after 200 temperature cycles. Dies at 0.30 mm and above had 0 of 240. We do not take waivers on this one.
3. Wirebond
No.
Rule
Limit
3.1
Wire
Al-1%Si, 25 µm,
ultrasonic wedge,
room temperature
3.2
Pad opening in passivation
90 x 130 µm min, long
side along the wire
3.3
Pad pitch
200 µm min
3.4
Whole pad opening must be over attached silicon, not over the cavity opening, at the same worst
combination as 2.2. The wedge needs a supported die underneath
3.5
Wire length, pad center to finger center, plan view
0.60 to 2.50 mm
3.6
Wire direction from the normal to the die edge it leaves
30° max
3.7
Wires may not cross each other in plan view, and may not pass over the membrane
3.8
Wires per pad and per package finger
1
3.9
Pad count per side
No limit other than 3.3
4. Marking
A pin 1 mark in metal, next to pad 1 and within 0.40 mm of it, that the operator cannot take for a pad. Customer part
number and revision in metal somewhere on the die, readable at 50x.
5. Bond diagram
One sheet, top view, showing package outline with pin 1, die outline and orientation, every pad and finger numbered,
every wire drawn, and fingers that get no wire marked NC. Include a wire table: wire number, net, pad center X and Y,
finger center X and Y, length. Coordinates in mm from package center. State the wire count.

--- page 2 of 2 ---
TBM-ASM-022 rev F  |  Die attach and wirebond rules, open-cavity sensors
Page 2
6. Lead time
Ten working days from receipt of dies, packages and a released bond diagram.
```

## TP5-AN-031\_membrane\_stress\_memo.docx

[Open the file](inputs/TP5-AN-031_membrane_stress_memo.docx) · Word document, 37 KB

#### TP5D membrane stress memo

From: Evelyn Rios  
To: Beverly Howard  
Date: January 22, 2026  
Ref: TP5-AN-031

This is the plate model for the TP5D differential die. The job was to pick a membrane for ±5.0 kPa in the 12 µm device layer and give you enough stress data to place resistors.

##### Model

Square silicon membrane, clamped on all four edges, 12.0 µm thick, edges along \<110\>. E = 169 GPa and Poisson ratio 0.064 in that direction. Load is 5.0 kPa on the device side (top surface). Stresses are top surface values, tension positive. I checked the center deflection by hand against the textbook plate coefficient and it agrees within 1%.

| Membrane side (µm) | Peak edge stress at 5 kPa (MPa) | Center deflection (µm) | Nonlinearity (± % FSO, best fit) |
|--------------------|---------------------------------|------------------------|----------------------------------|
| 1500               | 24.1                            | 1.31                   | 0.12                             |
| 1600               | 27.4                            | 1.70                   | 0.20                             |
| 1700               | 30.9                            | 2.16                   | 0.32                             |
| 1800               | 34.6                            | 2.72                   | 0.50                             |
| 1900               | 38.6                            | 3.37                   | 0.77                             |

Stress at other loads is linear to within the last column. For other sizes between these, scale with the square of the side. The profile from the middle of an edge inward is in edge_stress_5kPa.csv, for both directions: perpendicular to the edge and parallel to it. Distances are from the actual membrane edge. Negative distances are over the rim, where the stress dies out within a few tens of microns.

##### Output estimate

For the fab's PIEZO implant I used these magnitudes, taken from their doping and with the parallel stress already included, for resistors that lie along the X or Y axis next to the middle of an edge:

- Current perpendicular to the edge: 0.527 x 10⁻³ per MPa of perpendicular stress.

- Current parallel to the edge: 0.481 x 10⁻³ per MPa of perpendicular stress.

Average the stress over the PIEZO part of the resistor only. With four active arms the output in mV/V is the mean of the four magnitudes times 1000. My baseline is an 1800 µm membrane with two-leg resistors, 10 µm wide and 112 µm per leg, with a 10 µm gap between legs, starting on the membrane edge. That gives 13.9 for the perpendicular pair and 15.5 for the parallel pair, so 14.7 mV/V at 5 kPa.

I recommend 1800 µm. It clears the 13.5 target with some room and nonlinearity stays inside 0.6%. 1900 does not. Membrane burst is not a concern at any of these sizes for the 35 kPa proof load.

##### Not covered

I modeled the silicon only. Metal, films, the die rim, the attach and the package are not in here. Resistor folding is open; I used two legs because it was easy to average.

## TP5-PCB-203\_rev\_F\_sheet2.pdf

[Open the file](inputs/TP5-PCB-203_rev_F_sheet2.pdf) · PDF, 33 KB

```
U1  PKG-0718
pressure sensor, 8 pin
1
2
3
4
5
6
7
8
EXC_A
SIG_P
SIG_N
EXC_B
AVDD_T
TEMP_P
TEMP_N
AGND
U5A  SPDT
U5B  SPDT
D
S1
S2
D
S1
S2
AVDD
AVDD
IN = CHOP
IN = CHOP
CHOP low: S1 closed.  CHOP high: S2 closed.
U3  24-bit ADC
PGA, input bias ±2 nA max
R11  1.00k
R12  1.00k
AIN0
AIN1
C11 100n
C12 10n
C13 10n
REFP = AVDD   REFN = AGND
GPIO1 = CHOP
R17  0R  fitted
C17 100n
AVDD
U3 AIN2, IDAC1 (50 µA)
U3 AIN3
NOTES
1. AVDD = 3.30 V from LDO U2. It is the highest supply on this board. AGND = 0 V.
2. SIG_P / SIG_N go to high-impedance ADC inputs. Board nets fixed since rev D. 1,400 boards rev F assembled, U1 not placed.
3. R17/C17 were added at rev E for a trial part. Left fitted. TP4 sensor die has no wire on pin 5.
4. Shown for firmware v3.2 and later.
YELLOWHOUSE WIND INSTRUMENTS, INC.   LUBBOCK, TX
TP5 TAP LOGGER, SENSOR FRONT END     TP5-PCB-203  REV F
L. HAYES   03 NOV 2025   SHEET 2 OF 5
```

## TP5-REQ-014\_rev\_C\_die\_requirements.xlsx

[Open the file](inputs/TP5-REQ-014_rev_C_die_requirements.xlsx) · Excel workbook, 8 KB

**Sheet: Requirements**

| TP5-REQ-014 rev C   TP5D differential pressure die |   |   |   |   |   |
|---|---|---|---|---|---|
| Owner: B. Howard   Last change: 2 Feb 2026 |   |   |   |   |   |
| No. | Item | Must | Target | Conditions | Basis |
| 1 | Pressure range | -5.0 to +5.0 kPa |   | Tap minus reference | Field data, 2024 and 2025 storms |
| 2 | Full-scale output | 10.8 mV/V min | 13.5 mV/V | At +5.0 kPa, 25 °C, nominal process and nominal registration | Must: noise floor for 1 Pa resolution. Target: matches TP4 gain table |
| 3 | Output polarity | SIG\_P - SIG\_N rises when tap pressure rises above reference, phase A |   | Phase A per tp5\_adc\_config.h | Fielded TP4 data format |
| 4 | Nonlinearity | ±0.6 % FSO | ±0.4 % FSO | Best fit line |   |
| 5 | Zero offset caused by the layout | 1.0 mV/V max | 0.5 mV/V | Calculated from drawn geometry, nominal sheet resistances | Process mismatch is budgeted elsewhere |
| 6 | Zero return after thermal cycle | 0.1 % FSO max |   | One cycle, -20 to +60 °C | Roof taps see this daily |
| 7 | Bridge arm resistance | 5.0 kohm ±5 % |   | Each arm as drawn, pad to pad, 25 °C | Self-heating and noise |
| 8 | Temperature element | 10.0 kohm ±5 % |   | As drawn. Same die. p-type resistor is fine | Used to correct span and zero |
| 9 | Temperature element, pressure response | 0.02 % of its resistance max |   | 0 to 5 kPa |   |
| 10 | Leakage, any element to the silicon layer it sits in | 20 nA max |   | -20 to +60 °C, all excitation phases | Shows up as drift |
| 11 | Proof pressure | 35 kPa |   | Either direction |   |
| 12 | Package | PKG-0718 rev C |   | No changes. 1,650 in stock |   |
| 13 | Circuit board | TP5-PCB-203 rev F |   | No changes. 1,400 assembled |   |
| 14 | Dies in hand | By 1 May 2026 |   | For the South Plains spring deployment, 11 May | Contract date |
| 15 | Media | Moist air and rain on the tap side. Dry air on the reference side |   |   |   |

**Sheet: Pins**

| PKG-0718 pin | Net | TP4 die (current product) | TP5D die |
|---|---|---|---|
| 1 | EXC\_A | Bridge | Same net |
| 2 | SIG\_P | Bridge | Same net |
| 3 | SIG\_N | Bridge | Same net |
| 4 | EXC\_B | Bridge | Same net |
| 5 | see TP5-PCB-203 | No wire. TP4 is polysilicon on oxide | Open |
| 6 | TEMP\_P | Temp element | Same net |
| 7 | TEMP\_N | Temp element | Same net |
| 8 | AGND | No wire, lid ground in package | No wire |

**Sheet: Changes**

| Rev | Date | By | Change |
|---|---|---|---|
| A | 12 Nov 2025 | B. Howard | First issue |
| B | 19 Dec 2025 | D. OBrien | Range cut from ±7.5 to ±5.0 kPa after review of 2025 storms |
| C | 2 Feb 2026 | B. Howard | Split full-scale output into must and target. Added items 5, 9 and 10 |

## edge\_stress\_5kPa.csv

[Open the file](inputs/edge_stress_5kPa.csv) · CSV table, 8 KB

| side\_um | thickness\_um | dist\_inward\_from\_edge\_um | sigma\_perp\_MPa | sigma\_par\_MPa |
|---|---|---|---|---|
| 1500 | 12 | -25 | 1.06 | 0.07 |
| 1500 | 12 | -20 | 1.98 | 0.13 |
| 1500 | 12 | -15 | 3.69 | 0.24 |
| 1500 | 12 | -10 | 6.89 | 0.44 |
| 1500 | 12 | -5 | 12.88 | 0.82 |
| 1500 | 12 | 0 | 24.06 | 1.54 |
| 1500 | 12 | 5 | 23.38 | 1.49 |
| 1500 | 12 | 10 | 22.71 | 1.45 |
| 1500 | 12 | 15 | 22.05 | 1.40 |
| 1500 | 12 | 20 | 21.39 | 1.34 |
| 1500 | 12 | 25 | 20.75 | 1.29 |
| 1500 | 12 | 30 | 20.13 | 1.23 |
| 1500 | 12 | 35 | 19.51 | 1.17 |
| 1500 | 12 | 40 | 18.90 | 1.11 |
| 1500 | 12 | 45 | 18.31 | 1.05 |
| 1500 | 12 | 50 | 17.72 | 0.98 |
| 1500 | 12 | 55 | 17.14 | 0.92 |
| 1500 | 12 | 60 | 16.58 | 0.85 |
| 1500 | 12 | 65 | 16.02 | 0.78 |
| 1500 | 12 | 70 | 15.47 | 0.70 |
| 1500 | 12 | 75 | 14.94 | 0.63 |
| 1500 | 12 | 80 | 14.41 | 0.55 |
| 1500 | 12 | 85 | 13.89 | 0.48 |
| 1500 | 12 | 90 | 13.38 | 0.40 |
| 1500 | 12 | 95 | 12.88 | 0.32 |
| 1500 | 12 | 100 | 12.39 | 0.24 |
| 1500 | 12 | 105 | 11.91 | 0.15 |
| 1500 | 12 | 110 | 11.44 | 0.07 |
| 1500 | 12 | 115 | 10.97 | -0.01 |
| 1500 | 12 | 120 | 10.52 | -0.10 |
| 1500 | 12 | 125 | 10.07 | -0.19 |
| 1500 | 12 | 130 | 9.63 | -0.28 |
| 1500 | 12 | 135 | 9.20 | -0.37 |
| 1500 | 12 | 140 | 8.77 | -0.46 |
| 1500 | 12 | 145 | 8.36 | -0.55 |
| 1500 | 12 | 150 | 7.95 | -0.64 |
| 1500 | 12 | 155 | 7.55 | -0.74 |
| 1500 | 12 | 160 | 7.16 | -0.83 |
| 1500 | 12 | 165 | 6.77 | -0.92 |
| 1500 | 12 | 170 | 6.40 | -1.02 |
| 1500 | 12 | 175 | 6.03 | -1.12 |
| 1500 | 12 | 180 | 5.66 | -1.21 |
| 1500 | 12 | 185 | 5.31 | -1.31 |
| 1500 | 12 | 190 | 4.96 | -1.41 |
| 1500 | 12 | 195 | 4.62 | -1.51 |
| 1500 | 12 | 200 | 4.28 | -1.61 |
| 1500 | 12 | 205 | 3.95 | -1.70 |
| 1500 | 12 | 210 | 3.63 | -1.80 |
| 1500 | 12 | 215 | 3.31 | -1.90 |
| 1500 | 12 | 220 | 3.00 | -2.00 |
| 1500 | 12 | 225 | 2.70 | -2.10 |
| 1500 | 12 | 230 | 2.40 | -2.20 |
| 1500 | 12 | 235 | 2.11 | -2.30 |
| 1500 | 12 | 240 | 1.82 | -2.41 |
| 1500 | 12 | 245 | 1.54 | -2.51 |
| 1500 | 12 | 250 | 1.27 | -2.61 |
| 1500 | 12 | 255 | 1.00 | -2.71 |
| 1500 | 12 | 260 | 0.74 | -2.81 |
| 1500 | 12 | 265 | 0.48 | -2.91 |

… (271 more rows in the original file)

## tp5\_adc\_config.h

[Open the file](inputs/tp5_adc_config.h) · H file, 1 KB

```
/* tp5_adc_config.h
 * TP5 tap logger, sensor front end. Firmware v3.4
 * J. Rodriguez   2026-01-15
 * Board: TP5-PCB-203 rev F
 */
#ifndef TP5_ADC_CONFIG_H
#define TP5_ADC_CONFIG_H

#define ADC_GAIN              64
#define ADC_RATE_SPS          400
#define ADC_REF_MV            3300      /* AVDD, ratiometric */

/* Bridge excitation, through U5A / U5B.
 *   phase A: CHOP low,  EXC_A = AVDD, EXC_B = AGND
 *   phase B: CHOP high, EXC_A = AGND, EXC_B = AVDD
 * One pressure reading = (phase A - phase B) / 2.
 * Removes thermocouple offsets in the wires and PGA drift.
 */
#define EXC_CHOP_ENABLE       1
#define EXC_CHOP_HZ           50
#define EXC_SETTLE_US         900       /* after each CHOP edge */

/* Sign is fixed in the record format. Do not invert here. v1 to v3 loggers share it. */
#define PRESS_SIGN            (+1)      /* counts = AIN0 - AIN1 in phase A */

/* Temperature element, pins 6 and 7 */
#define TEMP_IDAC_UA          50
#define TEMP_R25_OHM          10000
#define TEMP_RATE_DIV         200       /* one reading every 200 pressure readings */

#define AVDD_T_PRESENT        1         /* rev E and later, unused on TP4 */

#endif
```
