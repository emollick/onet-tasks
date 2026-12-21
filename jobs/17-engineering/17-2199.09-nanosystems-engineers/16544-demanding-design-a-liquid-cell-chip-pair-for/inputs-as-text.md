# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-12\_Esposito\_RE\_HC-20\_chips.eml

[Open the file](inputs/2026-01-12_Esposito_RE_HC-20_chips.eml) · email, 4 KB

```
From: Julie Esposito <j.esposito@tacony-imr.org>
To: Kwame Spencer <k.spencer@passyunkmembrane.com>
Cc: Mei Webb <m.webb@passyunkmembrane.com>, Caleb Hansen <c.hansen@tacony-imr.org>
Date: Mon, 12 Jan 2026 16:41:08 -0500
Subject: RE: Liquid cell chips for the HC-20 holder: what we need

Dear Kwame,

Thank you for the questions. My answers are in order.

1. Field of view. You are right that 40 x 40 um was a wish. What I will not go below is 20 x 20 um, clear through both windows, on every chip pair we pay for. Larger is welcome if the liquid stays thin.

2. Flow. We have moved to 5 uL/min since I first wrote. The bubbles clear faster. It runs for the whole session, so please treat that as the normal condition.

3. The 1.2 um figure is the liquid itself, on the beam axis at the middle of the window, with the flow running. It does not include your membranes. Above that we lose the 5 nm clusters, so it is a limit and not a target. Last time the supplier quoted us the dry gap, which was no use to anyone.

4. Tilt. Caleb says we can work at up to 10 degrees with the lines attached. Beyond that they pull on the rod. I would still prefer to collect EDS at zero.

5. Quantity is 700 accepted pairs, in one delivery. We are sharing them with two other groups.

On loading: with the old chips, two of my students put a top chip in as a base, and one had a chip turned end for end. Please make it obvious which is which and which way round it goes, looking at the chip as it sits in the holder.

Caleb has sent you his configuration sheet. The pump, lines and detector are all on it.

Regards,
Julie

Dr. Julie Esposito
Interfacial Electrochemistry Group
Tacony Institute for Materials Research, Philadelphia


-----Original Message-----
From: Kwame Spencer <k.spencer@passyunkmembrane.com>
Sent: Friday, January 9, 2026 10:22 AM
To: Julie Esposito <j.esposito@tacony-imr.org>
Cc: Mei Webb <m.webb@passyunkmembrane.com>
Subject: RE: Liquid cell chips for the HC-20 holder: what we need

Dear Julie,

Thank you for this. Before we design anything:

1. Is the 40 x 40 um field a requirement or a preference?
2. Is 2 uL/min still the flow rate you expect to use?
3. Is the 1.2 um limit the liquid alone, and is it dry or running?
4. How far can you tilt in practice with the lines connected?
5. How many pairs, and may we split the delivery?

We hold both 30 nm and 50 nm nitride in stock, on the same silicon. I will have the choice of film settled as part of the design.

Regards,
Kwame

Kwame Spencer
Technical Director, Passyunk Membrane Works LLC


-----Original Message-----
From: Julie Esposito <j.esposito@tacony-imr.org>
Sent: Tuesday, January 6, 2026 2:05 PM
To: Kwame Spencer <k.spencer@passyunkmembrane.com>
Subject: Liquid cell chips for the HC-20 holder: what we need

Dear Kwame,

We have taken delivery of a Halvorsen HC-20 flow holder and need chips for it. The work is platinum and nickel-platinum growth from solution, followed by STEM and EDS on the same particles.

What we would like:

- A square field of 40 x 40 um through both windows.
- Liquid no thicker than 1.2 um where we image.
- 30 nm nitride, please. Every nanometre of membrane we can remove helps the image, and 50 nm feels thick to us.
- EDS from the same area without tilting. The nickel K line at 7.5 keV is the one that matters.
- Seed particles are 60 to 90 nm. They jam in gaps much below 150 nm, so please do not set the chips closer than 150 nm.
- Flow at about 2 uL/min, water based, room temperature.

We used 250 nm rails before, with another supplier's chips as well as your LC-6, and the liquid was always thicker than we were told.

Regards,
Julie
```

## GFMC-DG-07\_revF\_membrane\_design\_guide.pdf

[Open the file](inputs/GFMC-DG-07_revF_membrane_design_guide.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Gray's Ferry Microfabrication Commons    GFMC-DG-07 rev F
Page 1
Design guide for bulk-etched nitride membrane jobs
Gray's Ferry Microfabrication Commons, document GFMC-DG-07, revision F, 1 October 2025. Owner: Luis
Duncan. It applies to mask data sent to us for double-side nitride wafers etched in KOH.
1. What we run
Wafers are 100 mm, (100), double-side polished, with nitride on both faces. The standard flow is below. Steps may
be repeated or added, and each repeat of steps 1 to 3 with a new pattern needs its own plate.
Step
Module
What happens
1
Back lithography
Resist on the back face, exposed through a contact plate
2
Back RIE
Nitride is removed where the plate is open, down to silicon
3
KOH
Silicon is etched from the back. The front film stops the etch and becomes
the window
4
Clean
Metal ion clean, rinse, spin dry
5
Front lithography and lift-off
Evaporated oxide, patterned on the front face
6
Break
Chips are broken out along the etched streets by hand
Step 5 may be run before step 3 if the oxide is under 300 nm. The front face is then held in a sealed chuck during
KOH. A KOH step may be run short, from 15 to 60 minutes, as a separate booking.
2. Mask data
Item
Rule
File
One DXF for the whole plate set, R2010 or later. Blocks and arrays are accepted, nested no
more than two deep
Units
Micrometres, with the wafer centre at 0,0
View
Every layer is drawn as seen looking at the front (device) face, with the primary flat at the bottom.
We mirror the back plates when the data are fractured. Do not mirror them yourself
Layer names
Ln_BACK or Ln_FRONT for plates, where n is the plate number. Reference geometry goes on
layers that do not start with L
Polarity
BACK plates: drawn shape = nitride removed. FRONT plates: drawn shape = oxide stays
Shapes
Closed polylines or circles. No open lines, zero-width lines, splines, hatches or text entities on
plate layers. Shapes on one plate may touch or overlap
Grid
0.1 µm on all plates. Angled edges are allowed
Smallest feature
4 µm on BACK plates, 5 µm on FRONT plates
3. Wafer map
Patterned chips must lie wholly inside a circle of 45 mm radius, and at least 5 mm above the primary flat. The flat is
32.5 mm long and sits 47.3 mm from the wafer centre. Keep a clear area of 4 × 4 mm at X = ±40 mm, Y = 0 for our
front-to-back marks. Put your own cross of at least 300 µm at each of those points on every plate.

--- page 2 of 2 ---
Gray's Ferry Microfabrication Commons    GFMC-DG-07 rev F
Page 2
4. Registration
Plate
Registered to
Position
Rotation
First plate on the wafer
Primary flat, against the aligner stops
±200 µm
±0.1° to the flat itself
Any later plate, same face
Any etched or deposited mark you
nominate
±2 µm
±0.03° to the mark
Any later plate, other face
Marks at X = ±40 mm
±3 µm
±0.03° to the marks
The angle between the flat and the crystal is the wafer supplier’s figure. We do not measure it.
5. RIE
Finished nitride openings are within ±0.5 µm of the drawn size for shapes over 5 µm. Wafer mean is normally
within 0.2 µm.
6. KOH
Item
Value
Bath
30 wt% KOH in water, 80 ± 1 °C, nitrogen bubbled, no alcohol
Etch rate, (100) silicon
1.10 µm/min, ±2%
End point
Until all windows are open, plus 10% of that time
Nitride loss
Under 1 nm in 200 minutes
Wafers per basket
Up to 6. All wafers in a basket have the same time
Break streets
Silicon left under the finished street: 55 to 85 µm. With less, wafers are lost in the spin
dryer. With more, chips do not break cleanly
Opening sizes are the designer’s responsibility. We etch what is drawn.
7. Front oxide
Evaporated silicon dioxide, 100 to 500 nm, within ±10 nm of the thickness ordered. Keep it at least 20 µm from the
edge of a window. There is one thickness per plate.
8. Handling
Films on windows up to 100 µm wide survive our rinse and dry steps. Windows over 500 µm long need the
slow-pull dryer, which we will book for you. The spin dryer is used for everything else.
9. What we need with the data
Send a drawing of each chip with the finished sizes you expect, a list of the wafers to be used by identification
number, and the order of plates. We start no job until wafers and data agree.
10. Revision record
Rev
Date
Change
D
9 January 2025
Break street rule widened from 60 to 80 µm
E
22 May 2025
Bath lowered from 85 to 80 °C. Rate updated
F
1 October 2025
RIE tolerance updated. Shape rules clarified
```

## HC-20-ICD\_revC.pdf

[Open the file](inputs/HC-20-ICD_revC.pdf) · PDF, 66 KB

```
--- page 1 of 3 ---
Halvorsen Stage Works    HC-20-ICD rev C
Page 1
HC-20 liquid flow holder: chip interface drawing
Halvorsen Stage Works, document HC-20-ICD, revision C, 3 November 2025. Issued by Sophia Freeman,
applications. For chip makers. Dimensions are in millimetres unless stated.
1. Frame
All positions are given in the holder frame, looking down on the pocket from the gun side. The origin is the centre of
the pocket, X runs along the rod with +X toward the tip, Y runs across it, and Z is up toward the gun. Positive alpha
is a rotation about X that lowers the +Y edge of the pocket and raises the –Y edge.
The optical axis does not pass through the centre of the pocket. It is at X = +0.50, Y = +0.10. This is a change from
the HC-10, in which the two coincide.
0.50
0.10
6.04 pocket
2.04
chip outline 6.00 × 2.00
INLET (–X)
OUTLET (+X)
+X (tip)
+Y
+Z toward the gun, out of the page
optical axis
Figure 1. Pocket from above, with the sealing zones shown on the chip in position.
2. Chips
The holder takes two chips, film to film, with the base chip below and the top chip above. Each is supported on an
O-ring that seals on its back face. Liquid fills the pocket around the chips and reaches the windows through the gap
between them, entering from the –X end and leaving at the +X end. The space inside each O-ring is open to the
column vacuum.
Item
Value
Note
Chip outline
6.00 × 2.00, +0.00 / –0.03
Both chips
Chip thickness
0.190 to 0.212
Each chip. Sets O-ring squeeze
Pocket
6.04 × 2.04
Relieved along the sides. Each chip is located by its
four corners, over the last 0.3 mm of each edge
Chip position in pocket
within 0.04 of centre in X and in Y
Each chip moves independently of the other
Chip rotation in pocket
within 0.4°
Clamp load
3 N
Passes through the O-rings, so it acts on the sealing
band
Gap between chips
set by the chip maker
Rails or posts must not close the path from the –X
end to the +X end

--- page 2 of 3 ---
Halvorsen Stage Works    HC-20-ICD rev C
Page 2
beam
lid
body
top chip
base chip
liquid
O-ring, one per chip
vacuum
vacuum
Figure 2. Section across the rod at the optical axis. Not to scale.
3. Back face zones
The seal needs a flat, unetched back face over the whole sealing band. Cuts, grooves or marks that cross the band
will leak. An etched opening must stay inside the keep-in circle at every point, measured on the finished chip. The
circles in Figure 3 already allow for chip position in the pocket and for O-ring creep, so nothing need be added for
them.
Ø1.56  outside of sealing band
Ø1.10  inside of sealing band
Ø1.02  keep-in circle for any etched opening
All three centred on the optical axis.
Same on the back of the top chip and the base chip.
Figure 3. Back face zones, around the optical axis.

--- page 3 of 3 ---
Halvorsen Stage Works    HC-20-ICD rev C
Page 3
4. Pressure in the cell
The table gives the pressure in the pocket above the outlet pressure, for water at 20 °C with 3 m of line on the
outlet side. The outlet is taken as open to the room.
Flow (µL/min)
100 µm bore line (kPa)
150 µm bore line (kPa)
250 µm bore line (kPa)
1
20
4
under 1
2
41
8
1
5
102
20
3
10
204
40
5
20
not advised
80
10
Before a loaded holder goes into a column it is leak checked for five minutes in the pump station, with vacuum in
both O-ring spaces and 200 kPa absolute in the pocket. Chips must survive this with margin.
5. Tilt and line of sight
With the HC-20 fitted, alpha is limited to ±20° by the pole piece. The lid and body are cut back so that they stay
below a cone at 15° to the chip plane, with its point on the optical axis at the film, in every direction. They do not
limit the view from any detector placed higher than that. Shadowing by the chips themselves is a matter for the chip
maker.
6. Revision record
Rev
Date
Change
A
14 March 2025
First issue
B
30 June 2025
Optical axis moved from pocket centre
C
3 November 2025
Keep-in circle reduced from Ø1.06 to Ø1.02 after seal creep tests. 250 µm line
added to the pressure table
```

## LC-6\_maskset\_revB.dxf

[Open the file](inputs/LC-6_maskset_revB.dxf) · CAD drawing (DXF), 126 KB

```
Drawing with 519 objects on the layers 0, Defpoints, L1_BACK, L2_FRONT, WAFER_REF, DIE_REF, NOTES
Text in the drawing:
LC-6 A/B/C CHIP PAIRS, HOLDER HC-10   PMW DRAWING LC-6-M REV B   18 SEP 2025   DRAWN K. SPENCER
UNITS MICROMETRES. ALL LAYERS VIEWED FROM THE FRONT (DEVICE) FACE, PRIMARY FLAT DOWN.
L1_BACK: DRAWN = NITRIDE REMOVED, BACK FACE.  L2_FRONT: DRAWN = OXIDE STAYS, FRONT FACE, 250 NM.
CHIP 6000 X 2000. STREETS 172. 223 PAIRS PER WAFER.
TOP (T) CHIP IS LOADED FRONT FACE DOWN ONTO BASE (B) CHIP, TURNED OVER ABOUT ITS LONG AXIS.
```

## LC-6\_run\_closeout.docx

[Open the file](inputs/LC-6_run_closeout.docx) · Word document, 38 KB

#### LC-6 run close-out

Gray's Ferry Microfabrication Commons, job GF-25-0388  
To: Kwame Spencer, Mei Webb (Passyunk Membrane Works)  
From: Luis Duncan, process engineer  
Date: 17 November 2025  
Metrology: Cynthia Stewart

##### 1. What was run

Four wafers from lot PW-2506, mask set LC-6-M rev B, two plates. L1_BACK was registered to the primary flat in the usual way. All four wafers went through the same KOH bath on 21 and 22 October.

| **Wafer**  | **Mean thickness (µm)** | **KOH time (min)** | **End point**              | **Remark**                              |
|------------|-------------------------|--------------------|----------------------------|-----------------------------------------|
| PW-2506-03 | 198.4                   | 199                | All windows open, plus 10% |                                         |
| PW-2506-07 | 201.7                   | 202                | All windows open, plus 10% | Reloaded once at 40 min, basket slipped |
| PW-2506-08 | 199.6                   | 200                | All windows open, plus 10% |                                         |
| PW-2506-11 | 203.2                   | 203                | All windows open, plus 10% |                                         |

##### 2. Window size

Design was 50 µm wide, with 60 µm as the upper limit, from a 333 µm opening. Measured width averaged 57.7 µm. The full table is in LC-6_window_metrology.csv: five sites per wafer, all three variants, both chips.

After allowing for thickness, the windows are wider than the opening should give by 8.5 µm on average, with a range of 5 to 14 µm. Openings after RIE were on size, so it is not the plate or the etch. I read this as undercut at the nitride edge, worse where the film adhesion is poorer. The C variant looks worst, which fits, as it has the most edge.

Recommendation: on the next set, take 8.5 µm off every window opening. That is an average, but it centres the process.

##### 3. Break streets and chip corners

Silicon left under the streets was 73 to 80 µm on the two wafers sectioned, inside the 55 to 85 µm rule. Chips broke cleanly along the streets.

Every chip has lost its four corners on the back face. The loss is 160 to 230 µm along each edge, with two flat facets at each corner that are not the usual sloping wall. Photographs taken before breaking already show it at the street crossings. 91 pairs were rejected because the chips would not sit square in the pocket.

We have asked operators to take more care at the break step and will try a softer mat.

##### 4. Dry gap

Cynthia clamped six pairs dry and measured the gap by reflectance at the window centre. Design gap is the 250 nm oxide rail height; the rails themselves measured 248 to 253 nm by profilometer.

| **Pair** | **Variant** | **Gap (nm)** |
|----------|-------------|--------------|
| 1        | A           | 496          |
| 2        | A           | 505          |
| 3        | B           | 511          |
| 4        | B           | 498          |
| 5        | C           | 502          |
| 6        | C           | 509          |

We put this down to particles. Both chips will get an extra solvent rinse next time.

##### 5. Yield

| **Item**                                | **Pairs** |
|-----------------------------------------|-----------|
| Gross, four wafers at 223 pairs         | 892       |
| Window over 60 µm on either chip        | 208       |
| Corner loss, will not sit in the pocket | 91        |
| Broken in handling                      | 43        |
| Film defect                             | 33        |
| Accepted                                | 517 (58%) |

##### 6. Other points

- Two users loaded a top chip where a base chip should go. The front labels are not visible once the chip is face down.

- Burst test: three spare C chips held 300 kPa for ten minutes. None failed.

- Nitride loss in KOH was below what the ellipsometer can see.

- No change is asked for on the oxide lift-off step. Edges were clean.

L. Duncan

## LC-6\_window\_metrology.csv

[Open the file](inputs/LC-6_window_metrology.csv) · CSV table, 10 KB

| wafer\_id | site | die\_x\_mm | die\_y\_mm | variant | chip | long\_axis | open\_w\_drawn\_um | open\_l\_drawn\_um | open\_w\_after\_rie\_um | open\_l\_after\_rie\_um | si\_thickness\_um | window\_w\_um | window\_l\_um | remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PW-2506-03 | C | 3.6 | 2.0 | LC-6A | T | along Y | 333.0 | 383.0 | 332.7 | 383.0 | 198.2 | 57.9 | 108.0 |   |
| PW-2506-03 | C | -0.5 | -1.3 | LC-6A | B | along X | 333.0 | 383.0 | 333.0 | 383.2 | 198.5 | 58.0 | 107.6 |   |
| PW-2506-03 | C | 0.5 | -4.4 | LC-6B | T | along Y | 333.0 | 683.0 | 333.0 | 683.0 | 198.5 | 58.8 | 408.1 |   |
| PW-2506-03 | C | 3.9 | 2.8 | LC-6B | B | along X | 333.0 | 683.0 | 333.1 | 683.1 | 198.4 | 59.4 | 408.0 |   |
| PW-2506-03 | C | 2.4 | 4.7 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.8 | 1083.1 | 198.4 | 60.9 | 807.9 |   |
| PW-2506-03 | C | -0.2 | -2.7 | LC-6C | B | along X | 333.0 | 1083.0 | 333.1 | 1083.1 | 198.5 | 60.5 | 807.9 |   |
| PW-2506-03 | L | -33.1 | -2.1 | LC-6A | T | along Y | 333.0 | 383.0 | 333.0 | 383.1 | 198.2 | 58.4 | 108.4 |   |
| PW-2506-03 | L | -30.4 | 2.1 | LC-6A | B | along X | 333.0 | 383.0 | 332.9 | 382.9 | 198.1 | 58.3 | 108.7 |   |
| PW-2506-03 | L | -30.3 | -0.3 | LC-6B | T | along Y | 333.0 | 683.0 | 332.9 | 683.0 | 197.9 | 59.9 | 408.8 |   |
| PW-2506-03 | L | -34.0 | -4.7 | LC-6B | B | along X | 333.0 | 683.0 | 333.2 | 683.0 | 198.0 | 59.5 | 407.8 |   |
| PW-2506-03 | L | -36.4 | -2.2 | LC-6C | T | along Y | 333.0 | 1083.0 | 333.1 | 1082.9 | 198.1 | 61.3 | 808.4 |   |
| PW-2506-03 | L | -32.9 | 3.1 | LC-6C | B | along X | 333.0 | 1083.0 | 332.9 | 1082.9 | 198.0 | 60.8 | 808.5 |   |
| PW-2506-03 | R | 28.6 | 0.0 | LC-6A | T | along Y | 333.0 | 383.0 | 333.1 | 383.1 | 198.7 | 57.6 | 107.3 |   |
| PW-2506-03 | R | 33.3 | -1.4 | LC-6A | B | along X | 333.0 | 383.0 | 332.7 | 382.8 | 198.6 | 57.6 | 107.0 |   |
| PW-2506-03 | R | 29.7 | 4.7 | LC-6B | T | along Y | 333.0 | 683.0 | 333.1 | 682.8 | 198.6 | 58.9 | 406.9 |   |
| PW-2506-03 | R | 36.0 | -0.4 | LC-6B | B | along X | 333.0 | 683.0 | 333.1 | 683.0 | 198.6 | 58.8 | 407.0 |   |
| PW-2506-03 | R | 34.6 | 2.2 | LC-6C | T | along Y | 333.0 | 1083.0 | 333.0 | 1083.3 | 198.8 | 60.1 | 807.2 |   |
| PW-2506-03 | R | 31.2 | -4.6 | LC-6C | B | along X | 333.0 | 1083.0 | 333.2 | 1083.1 | 198.9 | 60.6 | 806.8 |   |
| PW-2506-03 | B | -3.3 | -27.7 | LC-6A | T | along Y | 333.0 | 383.0 | 332.7 | 383.1 | 198.4 | 57.7 | 107.4 |   |
| PW-2506-03 | B | -0.2 | -29.2 | LC-6A | B | along X | 333.0 | 383.0 | 333.4 | 383.6 | 198.5 | 58.3 | 107.8 |   |
| PW-2506-03 | B | -0.3 | -34.3 | LC-6B | T | along Y | 333.0 | 683.0 | 332.9 | 682.9 | 198.4 | 59.0 | 408.1 |   |
| PW-2506-03 | B | 4.0 | -35.6 | LC-6B | B | along X | 333.0 | 683.0 | 332.7 | 682.9 | 198.4 | 58.8 | 408.4 |   |
| PW-2506-03 | B | 2.7 | -35.9 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.8 | 1082.8 | 198.5 | 60.1 | 808.4 |   |
| PW-2506-03 | B | 3.3 | -28.9 | LC-6C | B | along X | 333.0 | 1083.0 | 333.2 | 1083.1 | 198.4 | 60.8 | 807.9 |   |
| PW-2506-03 | T | 4.4 | 28.6 | LC-6A | T | along Y | 333.0 | 383.0 | 332.8 | 382.7 | 198.3 | 57.9 | 108.3 |   |
| PW-2506-03 | T | 3.9 | 35.9 | LC-6A | B | along X | 333.0 | 383.0 | 333.3 | 383.0 | 198.4 | 58.1 | 108.3 |   |
| PW-2506-03 | T | -4.1 | 34.5 | LC-6B | T | along Y | 333.0 | 683.0 | 332.8 | 682.7 | 198.3 | 59.5 | 408.4 |   |
| PW-2506-03 | T | -3.5 | 28.8 | LC-6B | B | along X | 333.0 | 683.0 | 332.8 | 682.8 | 198.4 | 59.0 | 407.4 |   |
| PW-2506-03 | T | 0.0 | 28.4 | LC-6C | T | along Y | 333.0 | 1083.0 | 333.3 | 1083.0 | 198.4 | 61.2 | 807.0 |   |
| PW-2506-03 | T | 0.1 | 33.9 | LC-6C | B | along X | 333.0 | 1083.0 | 332.8 | 1082.9 | 198.2 | 61.1 | 807.5 |   |
| PW-2506-07 | C | 4.3 | -1.0 | LC-6A | T | along Y | 333.0 | 383.0 | 333.2 | 383.1 | 201.6 | 56.0 | 105.0 |   |
| PW-2506-07 | C | 4.2 | -4.8 | LC-6A | B | along X | 333.0 | 383.0 | 333.0 | 382.8 | 201.7 | 55.3 | 104.7 |   |
| PW-2506-07 | C | 4.7 | 1.0 | LC-6B | T | along Y | 333.0 | 683.0 | 332.9 | 682.7 | 201.5 | 57.7 | 404.9 |   |
| PW-2506-07 | C | -3.9 | 3.3 | LC-6B | B | along X | 333.0 | 683.0 | 332.6 | 683.0 | 201.6 | 57.1 | 404.7 |   |
| PW-2506-07 | C | -1.3 | -0.7 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.6 | 1082.7 | 201.7 | 61.3 | 804.0 |   |
| PW-2506-07 | C | 2.5 | 3.2 | LC-6C | B | along X | 333.0 | 1083.0 | 332.8 | 1082.9 | 201.9 | 60.6 | 805.2 |   |
| PW-2506-07 | L | -33.9 | -3.6 | LC-6A | T | along Y | 333.0 | 383.0 | 333.1 | 382.9 | 202.3 | 54.5 | 103.4 |   |
| PW-2506-07 | L | -36.8 | -4.4 | LC-6A | B | along X | 333.0 | 383.0 | 332.9 | 383.1 | 202.3 | 54.7 | 104.2 | re-measured 5 Nov |
| PW-2506-07 | L | -33.8 | 0.0 | LC-6B | T | along Y | 333.0 | 683.0 | 332.9 | 683.1 | 202.1 | 56.9 | 405.1 |   |
| PW-2506-07 | L | -31.3 | -0.8 | LC-6B | B | along X | 333.0 | 683.0 | 332.8 | 683.2 | 202.1 | 57.1 | 404.8 |   |
| PW-2506-07 | L | -36.0 | 3.4 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.8 | 1082.9 | 202.2 | 60.2 | 804.1 |   |
| PW-2506-07 | L | -29.2 | -3.7 | LC-6C | B | along X | 333.0 | 1083.0 | 333.0 | 1083.3 | 202.1 | 59.7 | 804.5 |   |
| PW-2506-07 | R | 33.4 | -2.3 | LC-6A | T | along Y | 333.0 | 383.0 | 332.6 | 383.1 | 201.3 | 56.1 | 105.0 |   |
| PW-2506-07 | R | 30.7 | -1.7 | LC-6A | B | along X | 333.0 | 383.0 | 332.8 | 382.9 | 201.3 | 56.0 | 105.6 |   |
| PW-2506-07 | R | 31.8 | -1.7 | LC-6B | T | along Y | 333.0 | 683.0 | 333.3 | 683.1 | 201.3 | 58.9 | 405.4 |   |
| PW-2506-07 | R | 33.3 | -2.1 | LC-6B | B | along X | 333.0 | 683.0 | 332.8 | 683.2 | 201.4 | 57.9 | 406.0 |   |
| PW-2506-07 | R | 28.0 | 2.3 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.7 | 1083.0 | 201.4 | 60.8 | 805.1 |   |
| PW-2506-07 | R | 32.9 | 2.8 | LC-6C | B | along X | 333.0 | 1083.0 | 332.8 | 1083.0 | 201.2 | 61.2 | 805.4 |   |
| PW-2506-07 | B | 1.2 | -35.3 | LC-6A | T | along Y | 333.0 | 383.0 | 333.1 | 382.5 | 202.3 | 54.7 | 103.6 |   |
| PW-2506-07 | B | 3.0 | -32.1 | LC-6A | B | along X | 333.0 | 383.0 | 332.9 | 383.1 | 201.9 | 54.4 | 105.3 |   |
| PW-2506-07 | B | 1.6 | -32.8 | LC-6B | T | along Y | 333.0 | 683.0 | 333.2 | 683.2 | 202.1 | 57.5 | 404.7 |   |
| PW-2506-07 | B | -2.3 | -33.4 | LC-6B | B | along X | 333.0 | 683.0 | 333.0 | 683.1 | 202.2 | 57.4 | 403.9 |   |
| PW-2506-07 | B | -1.2 | -29.7 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.8 | 1083.0 | 202.0 | 60.6 | 804.4 |   |
| PW-2506-07 | B | 4.9 | -29.8 | LC-6C | B | along X | 333.0 | 1083.0 | 333.1 | 1083.5 | 202.1 | 60.5 | 804.0 |   |
| PW-2506-07 | T | 0.9 | 33.9 | LC-6A | T | along Y | 333.0 | 383.0 | 333.3 | 382.7 | 201.2 | 55.8 | 104.6 |   |
| PW-2506-07 | T | -0.6 | 30.0 | LC-6A | B | along X | 333.0 | 383.0 | 333.1 | 382.7 | 201.4 | 55.1 | 105.1 |   |
| PW-2506-07 | T | -2.2 | 35.4 | LC-6B | T | along Y | 333.0 | 683.0 | 333.0 | 683.2 | 201.3 | 58.4 | 405.8 |   |
| PW-2506-07 | T | -2.6 | 28.4 | LC-6B | B | along X | 333.0 | 683.0 | 333.2 | 682.9 | 201.4 | 58.5 | 405.2 |   |
| PW-2506-07 | T | -4.9 | 27.5 | LC-6C | T | along Y | 333.0 | 1083.0 | 332.7 | 1082.7 | 201.2 | 60.8 | 805.0 |   |

… (61 more rows in the original file)

## TIMR\_microscope\_configuration.txt

[Open the file](inputs/TIMR_microscope_configuration.txt) · text, 2 KB

```
TACONY INSTITUTE FOR MATERIALS RESEARCH, ELECTRON MICROSCOPY FACILITY
Microscope configuration sheet, column 2 (S/TEM)
Maintained by C. Hansen.  Last changed 2025-12-02

GENERAL
  Accelerating voltage ............ 300 kV (80 and 200 kV aligned, not used for liquid work)
  Source .......................... Schottky FEG
  Objective pole piece gap ........ 5.4 mm
  Column vacuum at specimen ....... 2e-5 Pa typical
  STEM convergence semi-angle ..... 21 mrad standard, 10 mrad for liquid cells
  HAADF inner angle ............... 63 mrad at 115 mm camera length

STAGE AND HOLDER FRAME
  Axes ............................ as marked on the Halvorsen HC-20 holder drawing:
                                    X along the rod, Y across it, Z up toward the gun
  Alpha (rotation about X) ........ +/-20 deg with HC-20 fitted (+/-35 deg standard holder)
  Beta ............................ not available with HC-20
  X, Y travel ..................... +/-1.0 mm

EDS
  Detector ........................ one windowless SDD, 60 mm2 crystal
  Position ........................ gun side of the specimen, on the +Y side of the rod
  Azimuth ......................... 90 deg from the rod axis
  Elevation, crystal centre ....... 18 deg above the specimen plane at alpha = 0
  Crystal to specimen ............. 11.5 mm
  Collection angle ................ 0.45 sr, unshadowed
  Notes ........................... Any line from the specimen to the crystal centre that meets silicon
                                    counts as blocked. A 200 um silicon wall passes nothing useful
                                    below about 10 keV.

EELS
  Spectrometer .................... post-column, 5 mm entrance aperture
  Practical limit, liquid cells ... about 1.5 um water at 300 kV for plasmon thickness maps

LIQUID WORK
  Syringe pump .................... 0.1 to 20 uL/min
  Line to HC-20 ................... 150 um bore PEEK, both sides
  Outlet .......................... open beaker on the bench, room pressure (101.3 kPa used)
  Leak check ...................... every assembled cell, per the HC-20 drawing, before column entry
  Training ........................ see C. Hansen before first use. Bring chips in their gel box.
```

## wafer\_stock\_2026-01-09.xlsx

[Open the file](inputs/wafer_stock_2026-01-09.xlsx) · Excel workbook, 9 KB

**Sheet: Stock**

| Passyunk Membrane Works LLC: nitride wafer stock |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted 9 January 2026, C. Stewart. Thickness by dual-probe capacitance gauge, 0.1 µm resolution, gauge repeatability 0.1 µm. |   |   |   |   |   |   |   |   |   |   |   |
| Points L, R, B, T are 40 mm from centre with the primary flat at the bottom. Film is the same on both faces. |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Slot | Wafer ID | C (µm) | L (µm) | R (µm) | B (µm) | T (µm) | Film thickness (nm) | Film stress, tensile (MPa) | Status | Note |
| PW-2511 | 1 | PW-2511-01 | 199.7 | 200.2 | 198.6 | 198 | 199.8 | 50.5 | 307 | Available |   |
| PW-2511 | 2 | PW-2511-02 | 203 | 203.9 | 201.3 | 202.9 | 201.9 | 50 | 317 | Available |   |
| PW-2511 | 3 | PW-2511-03 | 204.8 | 205.3 | 207.2 | 206.5 | 207.2 | 49.9 | 314 | Available |   |
| PW-2511 | 4 | PW-2511-04 | 195 | 196.4 | 195.1 | 197.8 | 195.7 | 50.2 | 313 | Available |   |
| PW-2511 | 5 | PW-2511-05 | 201.3 | 201.6 | 200.6 | 199.9 | 202 | 49.5 | 312 | Used | LC-6 repeat wafer, 18 Nov |
| PW-2511 | 6 | PW-2511-06 | 207.5 | 207.8 | 206.7 | 206.9 | 205.6 | 49.7 | 308 | Available |   |
| PW-2511 | 7 | PW-2511-07 | 193.4 | 195.9 | 194.4 | 194.9 | 195.4 | 50.2 | 315 | Available |   |
| PW-2511 | 8 | PW-2511-08 | 203.4 | 209.6 | 208.2 | 206.7 | 207.6 | 50 | 304 | Available |   |
| PW-2511 | 9 | PW-2511-09 | 209.2 | 207.8 | 210.1 | 210.4 | 209.9 | 49.9 | 311 | Available |   |
| PW-2511 | 10 | PW-2511-10 | 207.7 | 206.8 | 207.1 | 204.9 | 206.7 | 49.9 | 314 | Available |   |
| PW-2511 | 11 | PW-2511-11 | 198.1 | 197.4 | 197.7 | 199.2 | 196.8 | 50 | 309 | Available |   |
| PW-2511 | 12 | PW-2511-12 | 207.3 | 207.4 | 207.3 | 205.4 | 206.1 | 49.3 | 314 | Hold | Front film scratch across centre, 34 mm. CS |
| PW-2511 | 13 | PW-2511-13 | 191.7 | 192.1 | 191.6 | 194 | 193.9 | 50.2 | 307 | Available |   |
| PW-2511 | 14 | PW-2511-14 | 208.1 | 207.1 | 206.7 | 205.7 | 206.2 | 49.8 | 307 | Available |   |
| PW-2511 | 15 | PW-2511-15 | 201.7 | 200.4 | 200.2 | 199.8 | 198.7 | 50.4 | 309 | Available |   |
| PW-2511 | 16 | PW-2511-16 | 204 | 201.7 | 203.4 | 205.1 | 202.1 | 50.2 | 307 | Available |   |
| PW-2511 | 17 | PW-2511-17 | 196.2 | 195.8 | 195.9 | 194.5 | 196.7 | 49.9 | 310 | Available |   |
| PW-2511 | 18 | PW-2511-18 | 206.8 | 206.6 | 204.6 | 207.2 | 206.5 | 50 | 313 | Available |   |
| PW-2511 | 19 | PW-2511-19 | 198.7 | 197.6 | 198.5 | 196 | 196.5 | 49.6 | 311 | Available |   |
| PW-2511 | 20 | PW-2511-20 | 199.8 | 198.5 | 197.4 | 198.9 | 198.6 | 50 | 309 | Available |   |
| PW-2511 | 21 | PW-2511-21 |   |   |   |   |   |   |   | Broken | Broken in transit, scrapped 4 Dec |
| PW-2511 | 22 | PW-2511-22 | 205.6 | 208.1 | 207.9 | 207.7 | 205.2 | 49.9 | 313 | Available |   |
| PW-2511 | 23 | PW-2511-23 | 203.1 | 199.8 | 200.8 | 202.2 | 201.4 | 50.2 | 308 | Available |   |
| PW-2511 | 24 | PW-2511-24 | 193.7 | 192.2 | 194.3 | 193.1 | 194.8 | 50.1 | 312 | Available |   |
| PW-2511 | 25 | PW-2511-25 | 201.2 | 199.7 | 198.7 | 200.2 | 200.9 | 49.8 | 314 | Used | Etch rate monitor, 2 Dec |
| PW-2509 | 1 | PW-2509-01 | 199.8 | 198.3 | 197.4 | 198.6 | 198 | 30 | 267 | Available |   |
| PW-2509 | 2 | PW-2509-02 | 202.4 | 203.2 | 202.4 | 202.3 | 200.6 | 30.4 | 262 | Available |   |
| PW-2509 | 3 | PW-2509-03 | 195.1 | 195.4 | 195.7 | 197.3 | 197.3 | 30.2 | 268 | Available |   |
| PW-2509 | 4 | PW-2509-04 | 203 | 202.4 | 204.9 | 204 | 204.4 | 29.9 | 263 | Available |   |
| PW-2509 | 5 | PW-2509-05 | 200.4 | 198.1 | 201 | 199.8 | 199.1 | 29.7 | 263 | Available |   |
| PW-2509 | 6 | PW-2509-06 | 205.8 | 206.3 | 204 | 205.2 | 206.1 | 30.3 | 272 | Available |   |
| PW-2509 | 7 | PW-2509-07 | 201.4 | 199.9 | 201.8 | 199.8 | 201.4 | 30.3 | 262 | Available |   |
| PW-2509 | 8 | PW-2509-08 | 198.7 | 196.9 | 197.4 | 196.1 | 197.6 | 29.8 | 265 | Available |   |
| PW-2509 | 9 | PW-2509-09 | 203.8 | 201.5 | 202 | 203.5 | 201.4 | 30.4 | 260 | Available |   |
| PW-2509 | 10 | PW-2509-10 | 201.6 | 201.5 | 199.6 | 198.5 | 198.7 | 30.2 | 266 | Available |   |
| PW-2509 | 11 | PW-2509-11 | 196.2 | 195.6 | 195 | 194.6 | 193.7 | 29.9 | 267 | Available |   |
| PW-2509 | 12 | PW-2509-12 | 206.9 | 207.7 | 205 | 207.3 | 205.8 | 30.1 | 264 | Available |   |

**Sheet: Supplier certificate**

| Supplier certificate, transcribed by C. Stewart from Allard Thin Films certs 88213 (PW-2509) and 88467 (PW-2511) |   |   |
|---|---|---|
| Item | PW-2509 | PW-2511 |
| Received | 22 September 2025 | 20 November 2025 |
| Quantity | 12 | 25 |
| Substrate | CZ silicon, p-type, boron | CZ silicon, p-type, boron |
| Diameter | 100.0 ± 0.3 mm | 100.0 ± 0.3 mm |
| Surface orientation | (100) ± 0.5° | (100) ± 0.5° |
| Primary flat | 32.5 ± 2.5 mm, &lt;110&gt; ± 0.5° | 32.5 ± 2.5 mm, &lt;110&gt; ± 0.5° |
| Thickness, ordered | 200 ± 10 µm | 200 ± 10 µm |
| Finish | Double-side polished | Double-side polished |
| Film | LPCVD silicon-rich nitride, both faces | LPCVD silicon-rich nitride, both faces |
| Film thickness, nominal | 30 nm | 50 nm |
| Film Young's modulus | 250 GPa | 250 GPa |
| Film Poisson's ratio | 0.23 | 0.23 |
| Film density | 3.1 g/cm³ | 3.1 g/cm³ |
| Tensile fracture strength, film coupons | 6 GPa, typical | 6 GPa, typical |
| Pinholes | None seen at 50× | None seen at 50× |
