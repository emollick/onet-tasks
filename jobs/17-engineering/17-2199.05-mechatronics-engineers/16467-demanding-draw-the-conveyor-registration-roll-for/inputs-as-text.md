# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR-4471\_design\_requirements.docx

[Open the file](inputs/DR-4471_design_requirements.docx) · Word document, 37 KB

#### DR-4471 Registration roll, pan conveyor

Design requirements, issue 2, 1 June 2026. Owner: Donna Barnes, Bakery Automation Engineering. Project: replace OEM registration rolls at Central Bakery, Los Angeles.

##### What it does

The roll sits under the carrying run of the pan conveyor and is turned by the belt. A slotted disc on the roll and a Hall sensor give the PLC belt travel, which places pans at the depanner, lidder and bagger. The shaft does not turn. Frames, belt and PLC stay as they are.

##### Requirements

| No. | Requirement                                                                                                                                                                                 | Source         |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| 1   | One assembly part number fits all 26 surveyed positions. No frame rework. Shims at the shaft shoulders, two thicknesses at most.                                                            | D. Barnes      |
| 2   | After shimming, total end float of the shaft between the frames is 0.2 to 1.0 mm. Roll face centred on the conveyor within 1.5 mm.                                                          | L. Smith       |
| 3   | Roll face 410 +/-0.5. Belt is 400 wide.                                                                                                                                                     | Conveyor print |
| 4   | Belt travel per roll revolution: see controls email of 4 June.                                                                                                                              | D. Hoffman     |
| 5   | 80 slots per revolution in the tone disc.                                                                                                                                                   | D. Hoffman     |
| 6   | Rotating inertia of everything that turns with the roll: 0.0085 kg m2 or less. Above this the belt slips on the roll at index.                                                              | D. Hoffman     |
| 7   | Design radial load 2.1 kN at mid-face, downward, from belt tension and pans. Maximum belt speed 0.9 m/s.                                                                                    | Conveyor print |
| 8   | Bearings 6205, sealed, H1 grease. Change with press and puller, no heat above 120 C. No retaining compound or adhesive in the bearing seats, it is not on the plant approved chemical list. | M. Moore       |
| 9   | Three years between bearing changes, 24 hours, 6 days.                                                                                                                                      | D. Barnes      |
| 10  | Sensor is KM-GT20F, carried by the assembly. Gap is set once on the bench. A fitter swaps the whole assembly in 15 minutes and does not touch the gap.                                      | M. Moore       |
| 11  | Total runout of roll OD to the bearing axis 0.10 or less.                                                                                                                                   | D. Hoffman     |
| 12  | Roll OD hard anodized, 0.050 mm total thickness. Pan scuff wears bare aluminium.                                                                                                            | M. Moore       |
| 13  | Frame plates are 10 thick. The shaft may stand out no more than 3 mm past the outside face of either frame, and must engage the full thickness of both plates to within 1 mm.               | L. Smith       |
| 14  | Top of the roll stands 3 to 6 mm above the slider bed.                                                                                                                                      | Conveyor print |

##### Quantity and numbers

30 assemblies: 26 positions and 4 spares. Drawing numbers 4471-100 for the assembly, 4471-101 upward for made parts.

##### Build

Made parts come from an outside shop. Bearings, sensor and hardware are bought or drawn from stores, and the reliability shop assembles. Stores and stocked material are in the stores extract.

## ES-210\_rev\_F\_fabrication\_drawings.pdf

[Open the file](inputs/ES-210_rev_F_fabrication_drawings.pdf) · PDF, 4 KB

```
ES-210 rev F
Page 1
ES-210   Fabrication drawings for outside purchase
Arroyo Crest Markets, Inc. Bakery and Dairy Engineering. Rev F, 14 October 2025. Owner: Noah Taylor
1. Purpose
The drawing set is the whole contract with an outside shop. A shop that has never seen the machine has to be able
to quote, make and inspect every part from the set alone.
2. Format
2.1 ANSI B (17 x 11 in), landscape, third angle, millimetres. Dimensioning and tolerancing to ASME Y14.5-2018.
2.2 One part per drawing number. Sheet 1 of the set is the assembly, with a section view, balloons and the parts list.
Sheets follow in drawing number order.
2.3 Title block: company, title, drawing number, revision, sheet, scale, units, projection symbol, material, finish,
drawn by and date, checked, approved, status. Leave checked and approved blank until those people sign.
2.4 First issue to an outside shop is rev A, status ISSUED FOR QUOTE.
3. Dimensions and tolerances
3.1 Dimension for function from stated datums. No dimension twice. Do not leave a dimension to be scaled or
worked out.
3.2 Block tolerance: no decimals +/-0.5, one decimal +/-0.2, two decimals +/-0.1, angles +/-0.5 degrees. Anything
tighter is toleranced at the feature.
3.3 Give a fit as the limits in millimetres. The ISO code may follow in brackets.
3.4 Mark each dimension that sets a bearing fit, count accuracy or sensor gap with a CC flag. The shop reports CC
dimensions on 100 % of parts. Keep CC flags to features that need them.
3.5 Surface texture Ra 3.2 micrometres unless stated. Break edges 0.2 to 0.5.
4. Materials and finish
4.1 Give alloy, temper or condition, and the ASTM or AMS specification.
4.2 State coating type, class, thickness and the surfaces covered.
4.3 Coated or plated carbon steel is allowed outside the product zone. The registration roll is outside the product
zone.
5. Parts list
5.1 Item, quantity per assembly, quantity per order, part or drawing number, description, material. Stores number for
stocked parts.
5.2 Fasteners with property class or grade, coating and installed torque.
6. Flat profiles
6.1 Laser or waterjet parts go out with a DXF, full size in millimetres, cut geometry on layer CUT as closed contours,
no border, no dimensions, no duplicate lines.
7. Outside shop limits
Process
Holds without special quote
CNC turning
Diameter +/-0.010, runout in one setting 0.01, Ra 0.8
CNC milling
Position 0.05, plane +/-0.05
Cylindrical grinding
Diameter +/-0.005, Ra 0.4
Laser, steel to 4 mm
Profile 0.10, slot width not less than half the thickness
Hard anodize, 100 x 600 max
Thickness +/-0.010
```

## Frame\_survey\_reg\_roll\_positions.xlsx

[Open the file](inputs/Frame_survey_reg_roll_positions.xlsx) · Excel workbook, 8 KB

**Sheet: Lines 1-5 (mm)**

| Registration roll positions - side frame survey |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lori Smith, Maintenance Planning   \|   Lines 1-5 taken 12-14 May 2026 with inside mic + depth gauge, rolls out, frames bolted up   \|   millimetres |   |   |   |   |   |   |   |   |   |
| Width = inside face to inside face at slot floor level. Front and rear = the two edges of the slot. Bed height = slider bed surface above slot floor. |   |   |   |   |   |   |   |   |   |
| Position | Location | Width front | Width rear | Slot width DS | Slot width OS | Bed ht DS | Bed ht OS | Date | Notes |
| L1-P1 | Oven discharge | 460.2 | 460.3 | 18.22 | 18.07 | 57.6 | 57.6 | 2026-05-12 |   |
| L1-P2 | Cooler infeed | 459.8 | 459.9 | 18.23 | 18.29 | 57.3 | 57.1 | 2026-05-12 |   |
| L1-P3 | Depanner infeed | 460.6 | 460.5 | 18.23 | 18.24 | 57.2 | 57.4 | 2026-05-12 |   |
| L1-P4 | Pan return | 459.5 | 459.4 | 18.21 | 18.12 | 57 | 57 | 2026-05-12 | Guard bracket 5 mm off outside face OS |
| L2-P1 | Oven discharge | 460.1 | 460 | 18.36 | 18.22 | 57.8 | 57.7 | 2026-05-12 |   |
| L2-P2 | Cooler infeed | 458.7 | 458.8 | 18.2 | 18.13 | 58 | 58.2 | 2026-05-12 | Frame repaired 2023, doubler inside OS |
| L2-P3 | Depanner infeed | 460.9 | 461 | 18.19 | 18.23 | 57.9 | 57.7 | 2026-05-12 |   |
| L2-P4 | Pan return | 460.4 | 460.4 | 18.3 | 18.3 | 57.9 | 57.8 | 2026-05-12 |   |
| L3-P1 | Lidder | 459.9 | 460 | 18.35 | 18.33 | 57.9 | 58 | 2026-05-13 |   |
| L3-P2 | Oven discharge | 461.4 | 461.5 | 18.35 | 18.28 | 57.8 | 57.8 | 2026-05-13 | Logger was fitted here 19 May |
| L3-P3 | Cooler infeed | 460.7 | 460.7 | 18.2 | 18.29 | 57.1 | 57.1 | 2026-05-13 |   |
| L3-P4 | Depanner infeed | 459.2 | 459.3 | 18.3 | 18.33 | 57.2 | 57.2 | 2026-05-13 | Slot floor had weld spatter, cleaned before measuring |
| L3-P5 | Pan return | 460.3 | 460.1 | 18.17 | 18.2 | 57.6 | 57.6 | 2026-05-13 |   |
| L4-P1 | Oven discharge | 458.3 | 458.4 | 18.12 | 18.25 | 58.1 | 57.9 | 2026-05-13 | Spreader bar replaced, frame pulls in. Not going to move. |
| L4-P2 | Cooler infeed | 460 | 460.1 | 18.28 | 18.09 | 57.9 | 57.8 | 2026-05-13 |   |
| L4-P3 | Depanner infeed | 459.6 | 459.7 | 18.35 | 18.22 | 57.7 | 57.8 | 2026-05-13 |   |
| L4-P4 | Pan return | 461.1 | 461 | 18.19 | 18.13 | 57.4 | 57.4 | 2026-05-14 |   |
| L5-P1 | Oven discharge | 460.5 | 460.5 | 18.3 | 18.34 | 57.7 | 57.7 | 2026-05-14 |   |
| L5-P2 | Cooler infeed | 459 | 458.9 | 18.15 | 18.27 | 57 | 57.1 | 2026-05-14 | Keeper plate bolt DS seized |
| L5-P3 | Depanner infeed | 460.8 | 460.8 | 18.19 | 18.3 | 58 | 58 | 2026-05-14 |   |
| L5-P4 | Pan return | 459.9 | 460 | 18.32 | 18.17 | 58 | 58 | 2026-05-14 |   |

**Sheet: Line 6 (inch)**

| Line 6 (bun line) - side frame survey |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Lori Smith   \|   2 June 2026, borrowed the toolroom inch mics   \|   INCHES. Same measuring points as Lines 1-5. |   |   |   |   |   |   |   |   |   |
| Position | Location | Width front | Width rear | Slot width DS | Slot width OS | Bed ht DS | Bed ht OS | Date | Notes |
| L6-P1 | Oven discharge | 18.028 | 18.031 | 0.714 | 0.72 | 2.277 | 2.277 | 2026-06-02 |   |
| L6-P2 | Cooler infeed | 18 | 18.004 | 0.714 | 0.72 | 2.245 | 2.241 | 2026-06-02 | Frames are cast on this section, no adjustment |
| L6-P3 | Depanner infeed | 18.051 | 18.047 | 0.722 | 0.713 | 2.244 | 2.24 | 2026-06-02 |   |
| L6-P4 | Pan return | 18.012 | 18.016 | 0.723 | 0.72 | 2.29 | 2.294 | 2026-06-02 |   |
| L6-P5 | Bagger infeed | 18.083 | 18.079 | 0.714 | 0.718 | 2.264 | 2.268 | 2026-06-02 | New position, no roll fitted today |

## HGB\_quote\_88417\_bearings.pdf

[Open the file](inputs/HGB_quote_88417_bearings.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harbor Gateway Bearing & Drive  Quote 88417
Page 1
HARBOR GATEWAY BEARING & DRIVE
Torrance, CA  |  Quotation 88417  |  June 3, 2026  |  Valid 45 days
To: Arroyo Crest Markets, Bakery Automation Engineering. Attn: Matthew Fernandez, cc Donna Barnes
Matthew,
Thanks for the photos of the registration roll bearings. Pricing is below. We can hold all of it in Torrance against a release.
Item
Description
Qty
Each
Extended
1
6205-2RS/C3, food-grade H1 grease, sealed
60
$14.85
$891.00
2
6205-2RS, normal clearance, H1 grease
60
$13.90
$834.00 (alternate to item 1)
3
Retaining ring, shaft 25, stainless
90
$0.62
$55.80
4
Retaining ring, bore 52, stainless
60
$1.45
$87.00
On the fits: at about 1 kN per bearing you are in the normal load range. Our chart for a rotating load gives an interference fit on
the shaft and a sliding fit in the housing. Since you have had movement in there, I would go one step tighter on the shaft, 25 m6
in place of k6, use the C3 bearing to make room for it, and leave the housing at H7 so the far end can still slide when the roll
warms up. That is what we do on most conveyor head shafts and it works well.
Happy to come by and look at one on the bench.
Jordan Montgomery
Applications, Harbor Gateway Bearing & Drive

--- page 2 of 2 ---
Harbor Gateway Bearing & Drive  Quote 88417
Page 2
Technical data, 6205-2RS
Item
Value
Unit
Bore d / outside diameter D / width B
25 / 52 / 15
mm
Dynamic rating C / static rating C0
14.0 / 7.8
kN
Corner radius r, min
1.0
mm
Shaft shoulder diameter
30.6 min, 33.0 max
mm
Housing shoulder diameter
46.4 max
mm
Fillet radius at shaft or housing, max
1.0
mm
Balls
9 x 7.94
Seal limit temperature
100
C
Limiting speed, contact seals
8 500
r/min
Ring tolerances, normal class, micrometres
Dimension
Upper
Lower
Bore 25
0
-10
Outside diameter 52
0
-13
Ring width 15
0
-120
Radial internal clearance before mounting, bore over 24 to 30 mm, micrometres
Group
Min
Max
C2
1
11
Normal
5
20
C3
13
28
C4
23
41
Rings and balls are through-hardened bearing steel. C4 in this size is factory order only, 14 weeks.
```

## Halden\_HB32A\_belt\_datasheet.pdf

[Open the file](inputs/Halden_HB32A_belt_datasheet.pdf) · PDF, 3 KB

```
Halden Belting  HB-32A issue 4
Page 1
HALDEN BELTING   HB-32A oven discharge belt
Product sheet, issue 4, January 2026. Fitted at Arroyo Crest Central Bakery since November 2025 (order
HB-88213), replacing HB-08.
Top cover, silicone
Tension ply, aramid. Neutral layer 1.2 mm from pulley side
Pulley side, coated fabric
Property
HB-32A
HB-08 (superseded)
Unit
Total thickness
3.2
0.8
mm
Neutral layer, from pulley side
1.2
0.4
mm
Mass
3.6
1.0
kg/m2
Tension at 1 % elongation
38
16
N/mm width
Max working tension
16
8
N/mm width
Min pulley diameter, plain bend
60
25
mm
Min pulley diameter, back bend
80
40
mm
Continuous temperature, pulley side
-20 to +200
-20 to +180
C
Friction, pulley side on steel or anodized aluminium
0.25
0.20
-
FDA 21 CFR 177 top cover
Yes
Yes
Splice and handling
Finger splice, 80 x 20 mm, hot pressed. The splice has the same thickness as the belt. Store on the roll below 35 C.
Do not fold.
Belt width at this customer: 400 mm. Endless lengths on file with Halden customer service.
```

## Hoffman\_email\_2026-06-04\_roll\_scale.eml

[Open the file](inputs/Hoffman_email_2026-06-04_roll_scale.eml) · email, 2 KB

```
From: Darnell Hoffman <darnell.hoffman@arroyocrestmarkets.com>
To: Donna Barnes <donna.barnes@arroyocrestmarkets.com>
Cc: Matthew Fernandez <matthew.fernandez@arroyocrestmarkets.com>
Date: Thu, 04 Jun 2026 15:42:10 -0700
Subject: RE: RE: registration roll - what controls needs

Donna,

What I need from the new roll:

- 320.00 mm of belt per roll revolution, at running temperature, within
  0.15 % at any position. 80 slots, quadrature, so 1 count = 1 mm. That
  number is fixed in the motion program on all six lines and the food
  safety people validated it with the metal detector reject timing, so it
  is not a thing I can tune per line.
- Cold doesn't matter. The first pans after a start are scrap anyway.
- Inertia as in the DR.

Background, since Matthew asked. All lines have needed a trim of about
0.976 in the HMI since last winter (it was 0.99 before that), and I want
that gone with these rolls.
Everyone says the belt is slipping. Lori and I ran a tape test on L3-P2 on
19 May with the line hot and loaded: 50 roll revolutions by the index
mark, 16.40 m of belt past a fixed point, steel tape. Did it three times,
16.39, 16.40, 16.40. Same at half speed.

The trim comes out the day the new rolls go in.

Darnell

> On Jun 4, 2026, at 1:15 PM, Donna Barnes wrote:
> Darnell, can you give me the scale number in writing so it goes with the
> roll package? And is the trim thing a roll problem or a belt problem?
```

## KM-GT20F\_sensor\_datasheet.pdf

[Open the file](inputs/KM-GT20F_sensor_datasheet.pdf) · PDF, 4 KB

```
Kestrel Motion  DS-GT20F rev 7
Page 1
KESTREL MOTION   KM-GT20F
Flat-pack Hall quadrature sensor for slotted ferromagnetic discs. Data sheet DS-GT20F rev 7, 02/2025
26 wide.  2 x 4.3 thru, 16 apart, 7 from lead end
active point: on centreline,
8 from tip end
30 long
TIP END
LEAD END (M8 pigtail)
12 thick
target disc
air gap
side view
Operating data
Parameter
Value
Remarks
Output
A/B quadrature, push-pull, 10 to 30 VDC
One A cycle per slot
Max frequency
15 kHz
Target
Ferromagnetic steel, 2.5 mm thick or more
Low-carbon steel gives the data
below
Slot pitch at read circle
3.0 to 8.0 mm
Pitch = pi x read dia / number of slots
Slot width
45 to 55 % of pitch at the read circle
Through slots
Slot length (radial)
8 mm or more, centred on the read circle
Full-depth, open or closed ends
Radial position of active point
read circle +/-1.0 mm
Minimum air gap
0.3 mm
Mechanical clearance in every
condition
Maximum air gap
see table 2
Sensor body temperature
-25 to +100 C
Housing
316L, IP69K
Mounting: 2 x M4, 1.8 N m max
Table 2. Maximum air gap for both channels to switch reliably
Sensor body temperature
Maximum air gap
up to 60 C
1.0 mm
above 60 to 80 C
0.8 mm
above 80 to 100 C
0.6 mm
Air gap is the distance between sensor face and disc face at any point of the rotation. Outside the limits one channel
drops first, and the counter sees missed or reversed counts.
Order codes: KM-GT20F-2M (2 m lead), KM-GT20F-M8 (0.3 m pigtail). Figures in mm, not to scale.
```

## L3\_P2\_roll\_temp\_log\_2026-05-19.csv

[Open the file](inputs/L3_P2_roll_temp_log_2026-05-19.csv) · CSV table, 29 KB

| # Arroyo Crest Central Bakery - portable logger DL-07 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Line 3 position L3-P2 (oven discharge). Logged by M. Moore for WO 26-0988 |   |   |   |   |   |   |   |
| # TC2 under roll shell mid-face via slip ring; TC3 on roll hub next to DS bearing outer ring; TC4 on dead shaft between bearing and DS frame; TC5 on sensor body |   |   |   |   |   |   |   |
| # All temps deg C. Pan stop 09:12-09:31 (divider jam) |   |   |   |   |   |   |   |
| timestamp | line\_state | TC0\_ambient | TC1\_belt\_underside | TC2\_roll\_shell | TC3\_roll\_hub\_DS | TC4\_shaft\_DS | TC5\_sensor\_body |
| 2026-05-19 04:40 | STOP | 23.8 | 25.4 | 22.0 | 21.6 | 20.6 | 21.4 |
| 2026-05-19 04:41 | STOP | 23.8 | 23.1 | 21.4 | 20.8 | 21.1 | 21.5 |
| 2026-05-19 04:42 | STOP | 24.1 | 25.4 | 22.6 | 21.2 | 21.1 | 21.3 |
| 2026-05-19 04:43 | STOP | 24.0 | 25.3 | 21.6 | 21.5 | 21.2 | 21.3 |
| 2026-05-19 04:44 | STOP | 24.4 | 24.2 | 22.0 | 21.4 | 21.0 | 22.4 |
| 2026-05-19 04:45 | STOP | 23.9 | 22.6 | 22.0 | 21.2 | 21.1 | 21.3 |
| 2026-05-19 04:46 | STOP | 23.8 | 21.5 | 21.9 | 21.6 | 21.6 | 21.2 |
| 2026-05-19 04:47 | STOP | 24.0 | 23.9 | 21.9 | 21.6 | 21.4 | 21.4 |
| 2026-05-19 04:48 | STOP | 24.0 | 22.5 | 22.4 | 21.4 | 21.3 | 22.4 |
| 2026-05-19 04:49 | STOP | 23.5 | 25.3 | 22.9 | 21.8 | 21.4 | 22.2 |
| 2026-05-19 04:50 | STOP | 24.0 | 24.7 | 22.8 | 21.8 | 21.2 | 21.8 |
| 2026-05-19 04:51 | STOP | 24.6 | 22.9 | 22.5 | 22.0 | 21.3 | 22.7 |
| 2026-05-19 04:52 | STOP | 24.1 | 23.2 | 23.1 | 21.3 | 21.2 | 22.5 |
| 2026-05-19 04:53 | STOP | 23.7 | 24.5 | 22.7 | 21.1 | 21.6 | 22.1 |
| 2026-05-19 04:54 | STOP | 23.7 | 22.6 | 22.8 | 21.1 | 21.4 | 22.2 |
| 2026-05-19 04:55 | STOP | 24.1 | 23.9 | 23.0 | 22.1 | 21.6 | 22.6 |
| 2026-05-19 04:56 | STOP | 24.3 | 23.9 | 22.5 | 22.1 | 21.6 | 22.0 |
| 2026-05-19 04:57 | STOP | 24.0 | 23.5 | 23.1 | 21.5 | 21.6 | 22.0 |
| 2026-05-19 04:58 | STOP | 24.0 | 25.0 | 23.1 | 21.0 | 21.8 | 22.8 |
| 2026-05-19 04:59 | STOP | 24.0 | 25.2 | 23.1 | 21.4 | 21.2 | 23.0 |
| 2026-05-19 05:00 | STOP | 24.3 | 25.9 | 22.8 | 21.9 | 21.7 | 22.0 |
| 2026-05-19 05:01 | STOP | 23.6 | 24.9 | 23.7 | 21.7 | 22.1 | 22.3 |
| 2026-05-19 05:02 | STOP | 24.6 | 24.5 | 22.4 | 22.1 | 21.1 | 22.6 |
| 2026-05-19 05:03 | STOP | 23.8 | 23.8 | 23.5 | 21.5 | 21.5 | 23.0 |
| 2026-05-19 05:04 | STOP | 24.7 | 24.0 | 23.2 | 21.5 | 22.0 | 22.2 |
| 2026-05-19 05:05 | RUN | 24.1 | 93.6 | 27.5 | 23.4 | 21.4 | 22.5 |
| 2026-05-19 05:06 | RUN | 23.8 | 92.5 | 30.0 | 25.9 | 21.4 | 23.0 |
| 2026-05-19 05:07 | RUN | 24.2 | 90.8 | 32.4 | 27.8 | 22.2 | 23.2 |
| 2026-05-19 05:08 | RUN | 24.3 | 95.8 | 35.6 | 29.3 | 22.2 | 23.2 |
| 2026-05-19 05:09 | RUN | 24.5 | 93.3 | 37.7 | 31.2 | 22.2 | 23.9 |
| 2026-05-19 05:10 | RUN | 24.5 | 92.9 | 40.5 | 33.5 | 22.0 | 24.9 |
| 2026-05-19 05:11 | RUN | 25.2 | 94.1 | 42.3 | 36.3 | 22.9 | 25.5 |
| 2026-05-19 05:12 | RUN | 25.2 | 92.8 | 44.9 | 37.0 | 22.9 | 25.3 |
| 2026-05-19 05:13 | RUN | 25.5 | 93.2 | 47.2 | 38.9 | 22.8 | 26.1 |
| 2026-05-19 05:14 | RUN | 25.5 | 92.1 | 48.7 | 40.0 | 23.3 | 27.6 |
| 2026-05-19 05:15 | RUN | 25.1 | 91.6 | 50.5 | 41.6 | 23.4 | 27.8 |
| 2026-05-19 05:16 | RUN | 25.5 | 94.0 | 52.6 | 43.3 | 23.1 | 27.6 |
| 2026-05-19 05:17 | RUN | 25.9 | 92.9 | 53.8 | 44.2 | 24.0 | 29.1 |
| 2026-05-19 05:18 | RUN | 26.0 | 93.8 | 55.9 | 45.3 | 24.1 | 30.2 |
| 2026-05-19 05:19 | RUN | 26.6 | 93.1 | 57.0 | 46.8 | 25.1 | 30.6 |
| 2026-05-19 05:20 | RUN | 26.5 | 92.9 | 59.0 | 48.7 | 24.4 | 31.0 |
| 2026-05-19 05:21 | RUN | 26.7 | 93.7 | 59.0 | 48.9 | 24.8 | 32.6 |
| 2026-05-19 05:22 | RUN | 26.7 | 93.4 | 61.3 | 50.2 | 25.3 | 33.3 |
| 2026-05-19 05:23 | RUN | 26.5 | 95.8 | 62.9 | 51.7 | 25.6 | 33.0 |
| 2026-05-19 05:24 | RUN | 27.0 | 93.9 | 62.6 | 52.2 | 25.6 | 34.7 |
| 2026-05-19 05:25 | RUN | 26.3 | 93.1 | 64.5 | 52.6 | 25.6 | 35.0 |
| 2026-05-19 05:26 | RUN | 27.1 | 93.0 | 65.1 | 54.2 | 26.6 | 36.4 |
| 2026-05-19 05:27 | RUN | 27.5 | 93.9 | 66.1 | 55.7 | 26.4 | 37.2 |
| 2026-05-19 05:28 | RUN | 27.1 | 91.4 | 66.9 | 55.8 | 27.5 | 37.8 |
| 2026-05-19 05:29 | RUN | 27.4 | 92.1 | 67.8 | 56.5 | 27.5 | 38.3 |
| 2026-05-19 05:30 | RUN | 27.7 | 93.1 | 68.5 | 57.7 | 27.9 | 39.3 |
| 2026-05-19 05:31 | RUN | 27.7 | 93.9 | 69.1 | 58.2 | 28.5 | 39.6 |
| 2026-05-19 05:32 | RUN | 27.7 | 93.5 | 70.0 | 59.1 | 28.7 | 40.6 |
| 2026-05-19 05:33 | RUN | 27.7 | 93.9 | 71.2 | 60.0 | 28.7 | 41.9 |
| 2026-05-19 05:34 | RUN | 27.8 | 93.4 | 71.1 | 60.6 | 29.5 | 42.4 |

… (506 more rows in the original file)

## SK-4471-01\_P2\_concept\_layout.dxf

[Open the file](inputs/SK-4471-01_P2_concept_layout.dxf) · CAD drawing (DXF), 74 KB

```
Drawing with 133 objects on the layers 0, Defpoints, OBJECT, HATCH, CENTER, DIM, NOTES, BORDER, FRAME_REF, BELT_REF, HIDDEN
Text in the drawing:
SIDE FRAME (REF)
SIDE FRAME (REF)
BELT 400 WIDE (REF), ROLL FACE IN CONTACT WITH UNDERSIDE
CONVEYOR
C/L
OS BRG 6205, LOCATED
RINGED BOTH SIDES
DS BRG 6205, OUTER FLOATS
IN BORE 1 mm EACH WAY
END VIEW AT FRAME SLOT  
18 A/F
DIA25
SHAFT SITS ON SLOT FLOOR, OPEN TOP
SECTION THRU ROLL
OS
DS
LAYOUT NOTES  (M. FERNANDEZ)
1.  ROLL O.D. 101.86 = 320 / PI, FOR 320 mm PER REV.
2.  SHELL AND HUBS 6061-T6. HUBS SHRUNK INTO SHELL, THEN BORE BOTH 52 H7 IN ONE SETTING.
3.  SHAFT SEATS 25 k6, 1045 OR BETTER. 2 X 6205 SEALED.
4.  OS BEARING LOCATES THE ROLL. DS OUTER RING FREE TO SLIDE FOR EXPANSION.
5.  TONE DISC 3 mm, 80 SLOTS, READ AT DIA84. MATERIAL AND FIXING TBD.
6.  SENSOR KM-GT20F ON BRACKET FIXED TO SHAFT SO IT TRAVELS WITH THE ROLL. GAP TBD.
7.  HARD ANODIZE ROLL O.D. PER DESIGN REQUIREMENTS.
8.  SHIM AT SHOULDERS TO SUIT FRAMES.

ARROYO CREST MARKETS, INC.  -  BAKERY AUTOMATION ENGINEERING
TITLE
REGISTRATION ROLL, PAN CONVEYOR  -  CONCEPT LAYOUT
DRAWN
M. FERNANDEZ   21 MAY 2026
CHECKED / APPROVED

STATUS
CONCEPT - NOT FOR FABRICATION
DWG NO.
SK-4471-01
SCALE
1:2
UNITS / PROJECTION
mm / 3RD ANGLE
SIZE  REV  SHEET
B    P2    1 OF 1
```

## SK-4471-01\_P2\_concept\_layout.pdf

[Open the file](inputs/SK-4471-01_P2_concept_layout.pdf) · PDF, 206 KB

1 drawn or scanned page (206 KB).

## Stores\_extract\_4471\_2026-06-05.xlsx

[Open the file](inputs/Stores_extract_4471_2026-06-05.xlsx) · Excel workbook, 9 KB

**Sheet: Stores extract**

| Stores extract for project 4471 - run 5 Jun 2026 07:10, warehouse CB-LA |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Stores no. | Description | Size / spec | UoM | On hand | Lead, days | Unit cost | Bin |
| BRG-06205-2RS | Bearing, ball, sealed, normal clearance, H1 | 6205-2RS | EA | 22 | 3 | 13.9 | A-03-1 |
| BRG-06205-2RSC3 | Bearing, ball, sealed, C3, H1 | 6205-2RS/C3 | EA | 8 | 3 | 14.85 | B-10-2 |
| BRG-06206-2RS | Bearing, ball, sealed | 6206-2RS | EA | 11 | 3 | 17.2 | C-17-3 |
| BRG-06005-2RS | Bearing, ball, sealed | 6005-2RS | EA | 6 | 3 | 12.1 | D-24-4 |
| RR-S20 | Retaining ring, external, DIN 471, stainless | 20 x 1.2 | EA | 140 | 5 | 0.41 | E-31-1 |
| RR-S25 | Retaining ring, external, DIN 471, stainless | 25 x 1.2 | EA | 96 | 5 | 0.62 | F-07-2 |
| RR-S30 | Retaining ring, external, DIN 471, stainless | 30 x 1.5 | EA | 55 | 5 | 0.7 | A-14-3 |
| RR-S32 | Retaining ring, external, DIN 471, stainless | 32 x 1.5 | EA | 20 | 5 | 0.75 | B-21-4 |
| RR-B47 | Retaining ring, internal, DIN 472, stainless | 47 x 1.75 | EA | 30 | 5 | 1.3 | C-28-1 |
| RR-B52 | Retaining ring, internal, DIN 472, stainless | 52 x 2.0 | EA | 44 | 5 | 1.45 | D-04-2 |
| RR-B55 | Retaining ring, internal, DIN 472, stainless | 55 x 2.0 | EA | 18 | 5 | 1.6 | E-11-3 |
| LN-KM5 | Lock nut, bearing | KM5, M25 x 1.5, OD 38, 7 thick | EA | 12 | 5 | 6.3 | F-18-4 |
| LW-MB5 | Lock washer, tab | MB5, 1.25 thick | EA | 14 | 5 | 1.1 | A-25-1 |
| LN-KM4 | Lock nut, bearing | KM4, M20 x 1.5 | EA | 9 | 5 | 5.1 | B-32-2 |
| COL-25-S | Shaft collar, split, stainless | 25 bore, 45 OD, 15 wide | EA | 10 | 7 | 18.4 | C-08-3 |
| SHC-M3-6 | Screw, socket head cap, ISO 4762, A2-70 | M3 x 6 | EA | 226 | 4 | 0.17 | D-15-4 |
| SHC-M3-8 | Screw, socket head cap, ISO 4762, A2-70 | M3 x 8 | EA | 268 | 4 | 0.18 | E-22-1 |
| SHC-M3-10 | Screw, socket head cap, ISO 4762, A2-70 | M3 x 10 | EA | 310 | 4 | 0.19 | F-29-2 |
| SHC-M3-12 | Screw, socket head cap, ISO 4762, A2-70 | M3 x 12 | EA | 352 | 4 | 0.2 | A-05-3 |
| SHC-M4-8 | Screw, socket head cap, ISO 4762, A2-70 | M4 x 8 | EA | 324 | 4 | 0.23 | B-12-4 |
| SHC-M4-10 | Screw, socket head cap, ISO 4762, A2-70 | M4 x 10 | EA | 120 | 4 | 0.24 | C-19-1 |
| SHC-M4-12 | Screw, socket head cap, ISO 4762, A2-70 | M4 x 12 | EA | 176 | 4 | 0.25 | D-26-2 |
| SHC-M4-16 | Screw, socket head cap, ISO 4762, A2-70 | M4 x 16 | EA | 288 | 4 | 0.26 | E-33-3 |
| SHC-M4-20 | Screw, socket head cap, ISO 4762, A2-70 | M4 x 20 | EA | 140 | 4 | 0.28 | F-09-4 |
| SHC-M5-10 | Screw, socket head cap, ISO 4762, A2-70 | M5 x 10 | EA | 190 | 4 | 0.29 | A-16-1 |
| SHC-M5-12 | Screw, socket head cap, ISO 4762, A2-70 | M5 x 12 | EA | 260 | 4 | 0.3 | B-23-2 |
| SHC-M5-16 | Screw, socket head cap, ISO 4762, A2-70 | M5 x 16 | EA | 140 | 4 | 0.31 | C-30-3 |
| SHC-M5-20 | Screw, socket head cap, ISO 4762, A2-70 | M5 x 20 | EA | 280 | 4 | 0.33 | D-06-4 |
| SHC-M5-25 | Screw, socket head cap, ISO 4762, A2-70 | M5 x 25 | EA | 195 | 4 | 0.35 | E-13-1 |
| SHC-M6-12 | Screw, socket head cap, ISO 4762, A2-70 | M6 x 12 | EA | 344 | 4 | 0.35 | F-20-2 |
| SHC-M6-16 | Screw, socket head cap, ISO 4762, A2-70 | M6 x 16 | EA | 252 | 4 | 0.36 | A-27-3 |
| SHC-M6-20 | Screw, socket head cap, ISO 4762, A2-70 | M6 x 20 | EA | 160 | 4 | 0.38 | B-03-4 |
| FHC-M4-8 | Screw, socket countersunk, ISO 10642, A2-70 | M4 x 8 | EA | 222 | 4 | 0.27 | C-10-1 |
| FHC-M4-10 | Screw, socket countersunk, ISO 10642, A2-70 | M4 x 10 | EA | 120 | 4 | 0.28 | D-17-2 |
| FHC-M4-12 | Screw, socket countersunk, ISO 10642, A2-70 | M4 x 12 | EA | 208 | 4 | 0.29 | E-24-3 |
| FHC-M4-16 | Screw, socket countersunk, ISO 10642, A2-70 | M4 x 16 | EA | 194 | 4 | 0.3 | F-31-4 |
| FHC-M5-10 | Screw, socket countersunk, ISO 10642, A2-70 | M5 x 10 | EA | 230 | 4 | 0.34 | A-07-1 |
| FHC-M5-12 | Screw, socket countersunk, ISO 10642, A2-70 | M5 x 12 | EA | 150 | 4 | 0.35 | B-14-2 |
| FHC-M5-16 | Screw, socket countersunk, ISO 10642, A2-70 | M5 x 16 | EA | 180 | 4 | 0.36 | C-21-3 |
| WLW-M4 | Washer, wedge locking, 316L | M4 | PR | 300 | 6 | 0.48 | D-28-4 |
| WLW-M5 | Washer, wedge locking, 316L | M5 | PR | 300 | 6 | 0.48 | E-04-1 |
| WLW-M6 | Washer, wedge locking, 316L | M6 | PR | 300 | 6 | 0.48 | F-11-2 |
| DWL-3-10 | Dowel pin, ISO 8734, hardened | 3 m6 x 10 | EA | 50 | 6 | 0.55 | A-18-3 |
| DWL-4-12 | Dowel pin, ISO 8734, hardened | 4 m6 x 12 | EA | 44 | 6 | 0.55 | B-25-4 |
| DWL-4-16 | Dowel pin, ISO 8734, hardened | 4 m6 x 16 | EA | 36 | 6 | 0.55 | C-32-1 |
| DWL-5-16 | Dowel pin, ISO 8734, hardened | 5 m6 x 16 | EA | 20 | 6 | 0.55 | D-08-2 |
| SEN-KMGT20F-M8 | Sensor, Hall quadrature | KM-GT20F-M8 | EA | 6 | 21 | 186 | E-15-3 |
| CBL-M8-4-5 | Cable, M8 4-pole, washdown | 5 m | EA | 15 | 7 | 24.5 | F-22-4 |
| TUB-6061-400-250 | Tube, 6061-T6, ASTM B241 | 4.000 OD x 0.250 wall in | FT | 40 | 4 | 19.2 | A-29-1 |
| TUB-6061-400-375 | Tube, 6061-T6, ASTM B241 | 4.000 OD x 0.375 wall in (ID 82.55 mm) | FT | 60 | 4 | 26.7 | B-05-2 |
| TUB-6061-400-500 | Tube, 6061-T6, ASTM B241 | 4.000 OD x 0.500 wall in (ID 76.20 mm) | FT | 24 | 6 | 33.9 | C-12-3 |
| TUB-A513-400-250 | Tube, 1020 DOM, ASTM A513 | 4.000 OD x 0.250 wall in | FT | 20 | 6 | 31 | D-19-4 |
| BAR-6061-350 | Bar, round, 6061-T6, ASTM B221 | 3.500 dia in | FT | 10 | 4 | 48 | E-26-1 |
| BAR-1045-35 | Bar, round, 1045, turned and polished | 35 dia mm | M | 60 | 5 | 21.5 | F-33-2 |
| BAR-1045-38 | Bar, round, 1045, hot rolled | 38 dia mm | M | 18 | 5 | 17.3 | A-09-3 |
| BAR-4140-350 | Bar, round, 4140 PH, ASTM A193 B7 chem | 3.500 dia in | FT | 12 | 6 | 74 | B-16-4 |
| BAR-1018-350 | Bar, round, 1018, ASTM A108 | 3.500 dia in | FT | 16 | 5 | 52 | C-23-1 |
| BAR-304-350 | Bar, round, 304, ASTM A276 | 3.500 dia in | FT | 12 | 6 | 96 | D-30-2 |

… (7 more rows in the original file)

## WO26-0988\_roll\_teardown\_report.pdf

[Open the file](inputs/WO26-0988_roll_teardown_report.pdf) · PDF, 74 KB

```
--- page 1 of 2 ---
WO 26-0988  M. Moore  27 May 2026
Page 1
Roll teardown report   WO 26-0988
Arroyo Crest Central Bakery, Reliability. Monique Moore, 27 May 2026. Three registration rolls pulled from service
after "bearing noise" or count complaints.
Roll
Position
Run time
Reason pulled
A
L1-P1
21 weeks
Noise, lost counts
B
L3-P2
19 weeks
Noise, lost counts
C
L4-P1
24 weeks
Planned swap, no complaint logged
Construction as found
OEM roll. 6061 body in one piece with bearing bores cut straight in it, dead 1045 shaft held by flats in the frame
slots, 2 x 6205-2RS. Both bearings have snap rings on the shaft. OS outer ring is held by a snap ring in the bore, DS
outer ring has room to slide. Tone disc on the DS end of the body. Sensor is on a separate bracket off the DS side
frame. Print calls 25 k6 and 52 H7. Belt pulls down on the roll at all times, shaft never turns.
Measurements at 20 C, mm (average of 4 readings)
Feature
New print
Roll A
Roll B
Roll C
Roll OD, mid-face
101.86
101.83
101.84
101.85
Bore, OS
52.000 to 52.030
52.074
52.081
52.066
Bore, DS
52.000 to 52.030
52.085
52.090
52.079
Shaft seat, OS
25.002 to 25.015
25.011
25.009
25.012
Shaft seat, DS
25.002 to 25.015
25.008
25.010
25.007
Bearing OD, OS / DS
51.987 to 52.000
51.985 / 51.984
51.984 / 51.983
51.986 / 51.985
Total runout, roll OD to seats
0.10
0.19
0.23
0.16
What it looked like
Bores. Bright, burnished band the width of the bearing in all six, black paste at both edges. No pitting.
Outer rings. Polished all round on the OD, even, no one patch darker than another. Race track on the outer ring is
the full 360 degrees.
Inner rings. Needed the puller, 8 to 11 kN. Seats clean with light brown dust. Race track on the inner ring covers
about a third of the way round, on the belt side.
Grease and seals. Grease brown but soft, seals fine. Bearings spin, rough on Roll B.
Tone disc, DS. Rolls A and B have a rubbed ring on the outside face at the read circle, 0.1 deep at the worst. Roll C
none. Sensor faces on A and B are scored to match.

--- page 2 of 2 ---
WO 26-0988  M. Moore  27 May 2026
Page 2
History from the shift log
Date
Position
Entry
11 Feb
L3-P2
Counts lost about an hour after start. Disc touching sensor. Gap was 0.5, reset to 0.9 cold.
12 Feb
L3-P2
Counts dropping at start-up since the gap was opened, comes good when hot. Left it.
3 Mar
L1-P1
Disc touching, reset 0.5 to 0.8.
9 Apr
L4-P1
Gap checked 0.7 cold, OK.
6 May
L3-P2
Disc touching again, roll has end play you can feel. Booked for swap.
Temperatures on L3-P2 were logged on 19 May, file is with Engineering. Parts are bagged and tagged in the
reliability cage, bin 14.
```
