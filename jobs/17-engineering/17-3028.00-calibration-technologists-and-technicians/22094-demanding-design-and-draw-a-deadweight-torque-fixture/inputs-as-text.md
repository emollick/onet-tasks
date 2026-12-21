# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-02\_rev\_C\_drawing\_practice.docx

[Open the file](inputs/DS-02_rev_C_drawing_practice.docx) · Word document, 38 KB

#### DS-02 Tool and fixture drawing practice

| Rev C | Effective 04/22/2024 | Owner: Kyle Foster | Approved: Gerald Duncan |
|-------|----------------------|--------------------|-------------------------|

##### 1. Sheets

1.1 B size, 17 x 11 in landscape, inches, third angle, ASME Y14.5-2018. Border is TF-BORDER-B.dxf. Fill in every box of the title block.

1.2 One drawing number per made part, one sheet or more each. The assembly gets the lowest number.

1.3 Metric hardware and metric bolt circles are called out in mm with the inch value in brackets.

##### 2. Assembly drawing

2.1 Show every part in place with item balloons and a parts list: item, quantity, drawing or crib number, description, material.

2.2 Show the overall size, the position relative to the floor and anything it has to clear.

2.3 Give fastener tightening torques and any setup or adjustment steps as notes.

##### 3. Part drawings

3.1 Enough views, dimensions and tolerances to make and inspect the part without asking. Dimension function from a datum, not from a raw edge.

3.2 Features that need better than the title block tolerance carry their own. Do not tighten what does not need it.

3.3 Call material by alloy, temper and rack stock number. Give calculated mass.

3.4 Mark features that get a CMM report with a C in a hexagon.

##### 4. DXF

4.1 Full size, 1 drawing unit = 1 inch. Geometry only on layer OUTLINE: closed profiles and holes, no duplicates.

4.2 One DXF per milled or sawn profile, named by drawing number.

##### 5. Issue

5.1 New drawings are Rev A. Drawn and checked are different people; leave CHECKED blank for the checker.

5.2 PDF of the full set in one file, in drawing number order.

## FAC-0412\_metrology\_annex\_plan.pdf

[Open the file](inputs/FAC-0412_metrology_annex_plan.pdf) · PDF, 137 KB

1 drawn or scanned page (137 KB).

## MP-14\_rev\_F\_torque\_transducer\_calibration.docx

[Open the file](inputs/MP-14_rev_F_torque_transducer_calibration.docx) · Word document, 38 KB

#### MP-14 Calibration of reaction torque transducers

| Rev F | Effective 09/14/2026 | Owner: Stephen Wilson | Approved: Gerald Duncan |
|-------|----------------------|-----------------------|-------------------------|

##### 1. Scope

1.1 Covers flange-mount reaction torque transducers used on the actuator test stands, 100 to 1000 lbf·ft.

1.2 Until an in-house reference is released, transducers are calibrated outside to the same points and tolerance.

##### 2. Equipment

2.1 Torque reference, with a current certificate or a released fixture drawing and dimensional report.

2.2 Indicator, 6 digit, calibrated with the transducer as a system. Stands 1 to 6 each have their own.

2.3 Class F weights, current certificate.

##### 3. Conditions

3.1 Calibrate in the metrology annex. Let the transducer, weights and fixture stand in the annex at least 4 hours.

3.2 Record temperature at the start and end of each run.

##### 4. Mounting

4.1 Mount the transducer to the manufacturer's torque and engagement limits.

4.2 Clockwise and counterclockwise are run in one mounting. The fixed flange is not unbolted between directions.

4.3 Stay inside every load limit on the manufacturer's datasheet at every point of the run, including preload.

##### 5. Run

5.1 Preload three times to 100 % of capacity in the direction to be run. Zero.

5.2 Points are 10, 20, 40, 60, 80 and 100 % of capacity, ascending, then the same points descending, then zero.

5.3 On the ascending leg weights are only added. Nothing comes off until the 100 % reading has been taken. Torque never overshoots a point. Descending is the reverse.

5.4 Wait 30 seconds after the load is still, then read.

5.5 Run clockwise three times, then counterclockwise three times.

5.6 Applied torque is taken from the loading table posted at the fixture. The technician does no arithmetic at the bench.

##### 6. Acceptance

| **Point, % of capacity** | **Tolerance on the reading** |
|--------------------------|------------------------------|
| 10                       | ± 0.04 % of capacity         |
| 20 to 100                | ± 0.20 % of applied torque   |

6.1 The expanded uncertainty (k = 2) of the applied torque shall be no more than one quarter of the tolerance at each point from 20 % to 100 %.

6.2 A new reference is released on its drawing, its uncertainty calculation and a dimensional report from the CMM.

6.3 Transducers out of tolerance are adjusted at the indicator and rerun. Out of tolerance as found goes to Quality on form QF-31.

##### 7. Records

7.1 Data sheet MP-14-1. Keep seven years.

7.2 Interval 12 months. Stand 6, 12 months.

##### Revision history

| **Rev** | **Date**   | **Change**                                                             |
|---------|------------|------------------------------------------------------------------------|
| D       | 03/02/2021 | Tolerance changed from ±0.5 % of capacity to percent of applied torque |
| E       | 10/18/2023 | Added 5.6                                                              |
| F       | 09/14/2026 | Added 6.1 and 6.2 ahead of in-house fixture                            |

## RFX\_reaction\_torque\_transducers.pdf

[Open the file](inputs/RFX_reaction_torque_transducers.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
DS-RFX-11  03/25
Page 1
TAMARACK TRANSDUCER CO.
RFX Series flange-mount reaction torque transducers
The RFX is a low-profile, shear-web reaction torque sensor for actuator, gearbox and fastening test stands. Both flanges are
tapped and piloted, so the sensor can be built into a stand without a shaft coupling. Output is proportional to torque in both
directions. Datasheet DS-RFX-11, March 2025.
1. Dimensions
MID-HEIGHT PLANE
H
FIXED
LIVE
BOSS .10 HIGH
SIDE
FIXED FACE (viewed from fixed end)
4X T, 45° TO CL
P (pilot)
C (B.C.)
LIVE FACE (viewed from live end)
4X T, 45° TO CL
P (pilot)
C (B.C.)
RFX-100
RFX-500
RFX-1000
Rated capacity, lbf·ft
100
500
1000
H, face to face, in
2.25
3.25
4.00
Flange OD, in
3.50
5.75
6.75
C, bolt circle, mm
70.0
125.0
140.0
T, thread (4 places each face)
M8 x 1.25
M12 x 1.75
M16 x 2
Full thread depth, in
.50
.75
1.00
P, pilot boss dia, in
1.4995 +.0000/-.0005
2.4995 +.0000/-.0005
3.4995 +.0000/-.0005
Pilot boss height, in
.10
.10
.10
Pilot runout to torque axis, in TIR
.0005
.0005
.0008
Body OD, in
2.40
4.00
4.75
Weight, lb
3.9
12.6
20.5
Bolt holes on both faces are at 45° to the connector centerline. Faces are flat within .0005 in. Connector: PT02E-10-6P, projects 1.1 in from the body.

--- page 2 of 2 ---
DS-RFX-11  03/25
Page 2
2. Ratings
RFX-100
RFX-500
RFX-1000
Rated output, mV/V nom.
2.0
2.0
2.0
Nonlinearity, % FS
±0.05
±0.05
±0.05
Hysteresis, % FS
±0.05
±0.05
±0.05
Repeatability, % FS
±0.02
±0.02
±0.02
Torsional stiffness, lbf·in/rad
160,000
1,100,000
2,600,000
Safe torque overload, % of capacity
150
150
150
Max radial load Fr, lbf
80
360
600
Max axial load Fa, lbf
200
800
1,500
Max bending moment Mb, lbf·in
360
2,000
4,000
Compensated range, °F
30 to 130
30 to 130
30 to 130
Zero shift, % FS/°F
±0.002
±0.002
±0.002
Excitation, V
10 (15 max)
10 (15 max)
10 (15 max)
Fr, Fa and Mb are each for that load acting alone. Where more than one is present, the sum of (applied / maximum) over Fr, Fa and Mb shall not
exceed 1.00. Fr is taken at the mid-height plane; a radial load applied away from that plane also counts as Mb = load x distance from the mid-height
plane. Everything carried by the live flange counts, including the weight of arms, couplings and tooling. Operation beyond these limits voids the
calibration and can permanently shift zero.
3. Mounting
RFX-100
RFX-500
RFX-1000
Screw, property class 10.9 or better
M8
M12
M16
Tightening torque, lbf·ft
20
70
160
Minimum thread engagement, in
.31
.47
.63
• Mount the fixed flange to a flat, rigid surface. Screws must not bottom in the tapped holes.
• The fixed flange is the one on the same side as the serial plate. Reversing the sensor reverses the sign of the output.
• Tighten in a cross pattern in three passes. Use hardened flat washers under screw heads on aluminum.
• Support the cable so that it does not pull on the live flange.
• Let the sensor come to room temperature before zeroing. Allow 30 minutes warm-up with excitation applied.
4. Wiring
Pin
Function
Color
A
+ Excitation
Red
B
+ Excitation sense
Orange
C
- Excitation
Black
D
- Excitation sense
Blue
E
- Signal
White
F
+ Signal
Green
Positive output is clockwise torque on the live flange viewed from the live end. Shunt calibration resistor 100 k ohm across - Signal and - Excitation.
5. Ordering
RFX-[capacity]-[connector]-[option]. Options: H high temperature, W washdown, D dual bridge. Standard sensors ship with
an 11-point clockwise and counterclockwise calibration. Specifications subject to change without notice.
```

## TF-1187\_angle\_plate\_stand.dxf

[Open the file](inputs/TF-1187_angle_plate_stand.dxf) · CAD drawing (DXF), 111 KB

```
Drawing with 387 objects on the layers 0, Defpoints, OUTLINE, HIDDEN, CENTER, DIM, TEXT, BORDER
Text in the drawing:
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
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE
STAND, ANGLE PLATE
DRAWING NO.
TF-1187
REV
B
SCALE
1:8
SIZE
B
SHEET
1 OF 1
UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN
M. SIMPSON  03/14/17
CHECKED
K. FOSTER  03/16/17
MATL
A36 HR, WELDMENT
MASS
176 LB (SCALE WT)

78X 1/2-13 UNC-2B THRU
6 COL X 13 ROWS
POS .030 DIA TO CL & FLOOR
FRONT VIEW
.50
2X GUSSET .25 THK

WORKING FACE
FLAT .005
SQ TO FLOOR .010
RIGHT SIDE VIEW
4X .69 DIA THRU
FRONT
TOP VIEW (BASE)
NOTES
1. WELD ALL AROUND, .19 FILLET. STRESS RELIEVE BEFORE MACHINING WORKING FACE.
2. BASE SITS DIRECT ON FLOOR. NO FEET FITTED.
3. FREE STANDING. FLOOR HOLES (.69 DIA) NEVER USED.
4. PAINT GRAY EXCEPT WORKING FACE AND UNDERSIDE OF BASE.
REV B  08/02/19  ADDED TOP TWO ROWS OF HOLES. ECO 19-221. KF
```

## TF-1187\_angle\_plate\_stand.pdf

[Open the file](inputs/TF-1187_angle_plate_stand.pdf) · PDF, 186 KB

1 drawn or scanned page (186 KB).

## TF-BORDER-B.dxf

[Open the file](inputs/TF-BORDER-B.dxf) · CAD drawing (DXF), 48 KB

```
Drawing with 85 objects on the layers 0, Defpoints, OUTLINE, HIDDEN, CENTER, DIM, TEXT, BORDER
Text in the drawing:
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
SINNISSIPPI VALVE AUTOMATION, INC.
ROCKFORD, ILLINOIS     TOOL & FIXTURE DRAWING
THIRD ANGLE PROJECTION   INTERPRET PER ASME Y14.5-2018
TITLE

DRAWING NO.

REV

SCALE

SIZE
B
SHEET

UNLESS OTHERWISE SPECIFIED
DIMENSIONS ARE IN INCHES
.XX  ±.01     .XXX  ±.005
ANGLES ±.5°
BREAK EDGES .010-.020
MACHINED SURFACES 125 µin Ra
DRAWN

CHECKED

MATL

MASS
```

## annex\_nook\_temp\_log.csv

[Open the file](inputs/annex_nook_temp_log.csv) · CSV table, 17 KB

| Logger | TH-07 | Metrology annex, nook, 40 in above floor |
|---|---|---|
| Export | 12/07/2026 08:14 | G. Jordan |
| Date/time | Temp\_F | RH\_pct |
| 10/12/2026 00:00 | 71.1 | 46 |
| 10/12/2026 02:00 | 71.7 | 47 |
| 10/12/2026 04:00 | 71.2 | 49 |
| 10/12/2026 06:00 | 71.6 | 47 |
| 10/12/2026 08:00 | 71.4 | 47 |
| 10/12/2026 10:00 | 71.7 | 43 |
| 10/12/2026 12:00 | 71.6 | 45 |
| 10/12/2026 14:00 | 71.8 | 47 |
| 10/12/2026 16:00 | 71.8 | 48 |
| 10/12/2026 18:00 | 72.6 | 50 |
| 10/12/2026 20:00 | 71.8 | 50 |
| 10/12/2026 22:00 | 71.9 | 44 |
| 10/13/2026 00:00 | 72.4 | 46 |
| 10/13/2026 02:00 | 72.0 | 48 |
| 10/13/2026 04:00 | 71.9 | 47 |
| 10/13/2026 06:00 | 72.4 | 47 |
| 10/13/2026 08:00 | 71.1 | 46 |
| 10/13/2026 10:00 | 70.6 | 45 |
| 10/13/2026 12:00 | 70.3 | 47 |
| 10/13/2026 14:00 | 70.8 | 46 |
| 10/13/2026 16:00 | 71.5 | 47 |
| 10/13/2026 18:00 | 71.4 | 48 |
| 10/13/2026 20:00 | 71.8 | 47 |
| 10/13/2026 22:00 | 72.3 | 48 |
| 10/14/2026 00:00 | 72.3 | 47 |
| 10/14/2026 02:00 | 71.9 | 45 |
| 10/14/2026 04:00 | 73.0 | 47 |
| 10/14/2026 06:00 | 71.6 | 47 |
| 10/14/2026 08:00 | 71.3 | 45 |
| 10/14/2026 10:00 | 71.3 | 47 |
| 10/14/2026 12:00 | 71.9 | 46 |
| 10/14/2026 14:00 | 71.8 | 47 |
| 10/14/2026 16:00 | 70.7 | 44 |
| 10/14/2026 18:00 | 70.3 | 48 |
| 10/14/2026 20:00 | 70.5 | 45 |
| 10/14/2026 22:00 | 70.4 | 45 |
| 10/15/2026 00:00 | 70.9 | 46 |
| 10/15/2026 02:00 | 71.3 | 47 |
| 10/15/2026 04:00 | 71.8 | 47 |
| 10/15/2026 06:00 | 71.5 | 47 |
| 10/15/2026 08:00 | 71.5 | 46 |
| 10/15/2026 10:00 | 72.2 | 45 |
| 10/15/2026 12:00 | 72.3 | 47 |
| 10/15/2026 14:00 | 72.2 | 46 |
| 10/15/2026 16:00 | 72.1 | 46 |
| 10/15/2026 18:00 | 71.5 | 45 |
| 10/15/2026 20:00 | 70.8 | 46 |
| 10/15/2026 22:00 | 72.3 | 45 |
| 10/16/2026 00:00 | 72.7 | 47 |
| 10/16/2026 02:00 | 73.0 | 48 |
| 10/16/2026 04:00 | 72.8 | 47 |
| 10/16/2026 06:00 | 72.6 | 46 |
| 10/16/2026 08:00 | 72.4 | 47 |
| 10/16/2026 10:00 | 71.4 | 46 |
| 10/16/2026 12:00 | 71.4 | 45 |
| 10/16/2026 14:00 | 71.5 | 49 |
| 10/16/2026 16:00 | 71.5 | 48 |

… (600 more rows in the original file)

## email\_thread\_torque\_fixture.eml

[Open the file](inputs/email_thread_torque_fixture.eml) · email, 3 KB

```
From: Kyle Foster <kfoster@sinnissippivalve.com>
To: Stephen Wilson <swilson@sinnissippivalve.com>
Cc: Gary Jordan <gjordan@sinnissippivalve.com>, Liam Rose <lrose@sinnissippivalve.com>
Date: Wed, 09 Dec 2026 16:52:10 -0600
Subject: RE: RE: RE: torque fixture - what I need from everybody

Steve,

Rack and crib count attached to the tool request, Monday's numbers. What is on it is what we
have. Steel service is closed 12/21 to 1/4 and the bearing house is running two weeks, so
build it from the list.

I can give it about 40 hours over shutdown between two guys. I would love one beam instead of
three. Every beam is a setup and the long one hangs off both ends of the Haas table as it is.

Make the prints so they stand by themselves. I will be in Arizona the first week and Marvin is
running the job. He will make what is on the paper.

Kyle

________________________________
From: Frank Dean <fdean@sinnissippivalve.com>
Sent: Tuesday, December 8, 2026 11:20 AM
To: Stephen Wilson
Subject: RE: RE: torque fixture - what I need from everybody

Nook is yours. Plan is FAC-0412, still rev C. Only thing that changed since is the convector we
hung on the east wall in October because the slab loop could not keep up. Cover is the full
depth of the nook, sticks out 6 in, 28 in high off the floor. I have not redrawn it.

Same rule as everywhere in the annex, nobody puts a hole in that floor.

Frank

________________________________
From: Gary Jordan <gjordan@sinnissippivalve.com>
Sent: Monday, December 7, 2026 8:31 AM
To: Stephen Wilson
Subject: RE: torque fixture - what I need from everybody

Weights are measured, sheet is in the folder with the new cert. The four 50s belong to the
receiving floor scale and get used every week so don't count on them. They have no slots anyway.

TF-1187 is in the annex already, empty, nothing bolted to it. I pulled the logger too.

Transducers on the list right now:
  RFX-100   serials 4471, 4472, 4490, 4518   (Stands 1, 2, 3 and spare)
  RFX-500   serials 4602, 4603, 4655         (Stands 4, 5 and spare)
  RFX-1000  serial 4710                      (Stand 6)

All of them were bought from Tamarack, datasheet is in the folder.

Gary

________________________________
From: Liam Rose <lrose@sinnissippivalve.com>
Sent: Friday, December 4, 2026 3:07 PM
To: Stephen Wilson
Cc: Alan Henderson
Subject: RE: torque fixture - what I need from everybody

Stand 6 is the one I care about. 4710 is due January 29 and the last two times it was gone five
weeks at Great Lakes Torque Lab. If it goes on your fixture I keep the stand. It gets used the
whole way up, Alan's big spring returns are breaking out around 900.

The 100s and 500s are due in February and March, less of a panic.

Liam

________________________________
From: Stephen Wilson
Sent: Thursday, December 3, 2026 5:48 PM
To: Kyle Foster; Frank Dean; Gary Jordan; Liam Rose
Cc: Gerald Duncan
Subject: torque fixture - what I need from everybody

All,

Gerald signed the request. We are building our own deadweight torque fixture for the RFX
transducers. Kyle: rack, crib, machines. Frank: the nook. Gary: weights, stand, temperature,
list of transducers. Liam: what you need out of it and when.

Steve
```

## toolroom\_rack\_crib\_machines.xlsx

[Open the file](inputs/toolroom_rack_crib_machines.xlsx) · Excel workbook, 10 KB

**Sheet: Bar and plate**

| Toolroom rack, count of 12/07/2026, K. Foster |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stock no. | Alloy | Form | Section, in | Length, in (each) | Qty | Rack |
| RS-0102 | 6061-T651 | Flat bar | .250 x 1.500 | 84 | 2 | A1 |
| RS-0104 | 6061-T651 | Flat bar | .375 x 2.000 | 60 | 1 | A1 |
| RS-0107 | 6061-T651 | Flat bar | .500 x 4.000 | 62 | 2 | A1 |
| RS-0109 | 6061-T651 | Flat bar | .750 x 3.000 | 66 | 1 | A1 |
| RS-0112 | 6061-T651 | Flat bar | 1.000 x 6.000 | 74 | 1 | A2 |
| RS-0113 | 6061-T651 | Plate | 1.000 x 12.000 | 26 | 1 | A2 |
| RS-0114 | 6061-T651 | Plate | .375 x 8.500 | 40 | 1 | A2 |
| RS-0116 | 6061-T651 | Plate | .250 x 12.000 | 24 | 1 | A2 |
| RS-0121 | 6061-T6511 | Round | .500 dia | 72 | 1 | A3 |
| RS-0122 | 6061-T6511 | Round | 1.500 dia | 30 | 1 | A3 |
| RS-0124 | 6061-T6511 | Round | 3.000 dia | 18 | 1 | A3 |
| RS-0127 | 7075-T651 | Plate | .500 x 6.000 | 22 | 1 | A3 |
| RS-0203 | A36 | Flat bar | .250 x 1.250 | 120 | 2 | B1 |
| RS-0205 | A36 | Flat bar | .250 x 2.000 | 96 | 1 | B1 |
| RS-0208 | A36 | Flat bar | .500 x 4.000 | 72 | 1 | B1 |
| RS-0210 | A36 | Flat bar | 1.000 x 6.000 | 72 | 1 | B2 |
| RS-0212 | A36 | Plate | .750 x 12.000 | 30 | 1 | B2 |
| RS-0215 | A36 | Angle | 2 x 2 x .250 | 110 | 1 | B2 |
| RS-0221 | A500 Gr B | Square tube | 2 x 2 x .250 | 144 | 1 | B3 |
| RS-0222 | A500 Gr B | Square tube | 1.5 x 1.5 x .120 | 96 | 1 | B3 |
| RS-0231 | 1018 CF | Round | .500 dia | 72 | 2 | B4 |
| RS-0233 | 1018 CF | Round | .625 dia | 72 | 2 | B4 |
| RS-0234 | 1018 CF | Round | .750 dia | 48 | 1 | B4 |
| RS-0236 | 1018 CF | Flat bar | .500 x 1.500 | 48 | 1 | B4 |
| RS-0238 | 1018 CF | Flat bar | .750 x 1.500 | 36 | 1 | B4 |
| RS-0241 | 4140 HT (28-32 HRC) | Flat bar | 1.000 x 6.000 | 70 | 1 | B5 |
| RS-0243 | 4140 HT (28-32 HRC) | Round | 1.000 dia | 40 | 1 | B5 |
| RS-0245 | 4140 HT (28-32 HRC) | Round | 2.500 dia | 14 | 1 | B5 |
| RS-0301 | O-1 | Ground flat | .250 x 1.000 | 18 | 2 | C1 |
| RS-0302 | O-1 | Ground flat | .375 x 1.000 | 18 | 1 | C1 |
| RS-0304 | O-1 | Drill rod | .375 dia | 36 | 2 | C1 |
| RS-0305 | O-1 | Drill rod | .500 dia | 36 | 2 | C1 |
| RS-0311 | A-2 | Ground flat | .500 x 2.000 | 18 | 1 | C1 |
| RS-0321 | 304 SS | Round | .500 dia | 36 | 1 | C2 |
| RS-0322 | 304 SS | Sheet | .060 x 12.000 | 24 | 1 | C2 |
| RS-0331 | 660 bronze | Round, cored | 1.000 OD x .500 ID | 13 | 1 | C2 |
| RS-0341 | UHMW | Sheet | .500 x 12.000 | 24 | 1 | C3 |

**Sheet: Hardware**

| Toolroom crib, count of 12/07/2026 |   |   |   |   |
|---|---|---|---|---|
| Item | Description | Size | Qty | Remarks |
| HW-1102 | Ball bearing R6-ZZ, metal shields, light oil | .375 bore x .875 OD x .281 wide | 4 | static load rating 270 lbf |
| HW-1104 | Ball bearing R8-ZZ, metal shields, light oil | .500 bore x 1.125 OD x .313 wide | 6 | static load rating 530 lbf |
| HW-1105 | Ball bearing R8-2RS, rubber contact seals, grease | .500 bore x 1.125 OD x .313 wide | 10 | static load rating 530 lbf |
| HW-1107 | Ball bearing R12-2RS, rubber contact seals, grease | .750 bore x 1.625 OD x .438 wide | 4 |   |
| HW-1112 | Needle bearing, drawn cup, B-88 | .500 bore x .688 OD x .500 wide | 6 | grease packed |
| HW-1120 | Flanged bronze bushing | .500 ID x .625 OD x .750 lg | 12 | oil impregnated |
| HW-1131 | Retaining ring, internal | for .875 bore | 10 |   |
| HW-1132 | Retaining ring, internal | for 1.125 bore | 14 |   |
| HW-1141 | Shim washer, bearing | .375 ID x .500 OD x .032 | 25 |   |
| HW-1142 | Shim washer, bearing | .500 ID x .688 OD x .032 | 25 |   |
| HW-1201 | Clevis pin, zinc, with cotter | .500 x 2.00 | 20 |   |
| HW-1202 | Clevis pin, zinc, with cotter | .375 x 1.50 | 20 |   |
| HW-1204 | Shackle, screw pin, 3/8, WLL 1 ton |   | 8 |   |
| HW-1205 | Eye bolt, shouldered | 1/2-13 x 1.50 | 10 |   |
| HW-1206 | S-hook, 3/8 | WLL 250 lb | 6 |   |
| HW-1211 | Shoulder screw, alloy | .500 dia x 1.750, 3/8-16 | 6 |   |
| HW-1212 | Shoulder screw, alloy | .500 dia x 2.000, 3/8-16 | 4 |   |
| HW-1213 | Shoulder screw, alloy | .375 dia x 1.000, 5/16-18 | 6 |   |
| HW-1214 | Shoulder screw, alloy | .375 dia x 1.250, 5/16-18 | 6 |   |
| HW-1221 | Dowel pin, hardened | .2500 x 1.00 | 30 |   |
| HW-1222 | Dowel pin, hardened | .3750 x 1.50 | 20 |   |
| HW-1223 | Dowel pin, hardened | .5000 x 2.00 | 20 |   |
| HW-1302 | SHCS M8 x 1.25, class 12.9 | x 20 | 40 |   |
| HW-1303 | SHCS M8 x 1.25, class 12.9 | x 25 | 40 |   |
| HW-1304 | SHCS M8 x 1.25, class 12.9 | x 30 | 25 |   |
| HW-1311 | SHCS M12 x 1.75, class 12.9 | x 30 | 24 |   |
| HW-1312 | SHCS M12 x 1.75, class 12.9 | x 40 | 24 |   |
| HW-1313 | SHCS M12 x 1.75, class 12.9 | x 45 | 24 |   |
| HW-1314 | SHCS M12 x 1.75, class 12.9 | x 60 | 12 |   |
| HW-1321 | SHCS M16 x 2, class 12.9 | x 45 | 12 |   |
| HW-1331 | Hardened flat washer M8 | .063 thick | 80 |   |
| HW-1332 | Hardened flat washer M12 | .098 thick | 60 |   |
| HW-1401 | SHCS 1/2-13 | x 1.25 | 30 |   |
| HW-1402 | SHCS 1/2-13 | x 1.50 | 30 |   |
| HW-1403 | SHCS 1/2-13 | x 1.75 | 20 |   |
| HW-1405 | HHCS 5/8-11 Gr 5 | x 3.50 | 12 |   |
| HW-1406 | Hex nut 5/8-11 |   | 30 |   |
| HW-1407 | Flat washer 5/8 |   | 40 |   |
| HW-1411 | Hardened flat washer 1/2 | .095 thick | 50 |   |
| HW-1415 | SHCS 1/4-20 | x .75 | 60 |   |
| HW-1416 | SHCS 3/8-16 | x 1.00 | 40 |   |
| HW-1421 | Hex nut 1/2-13 |   | 60 |   |
| HW-1422 | Hex nut 5/8-11, jam |   | 20 |   |
| HW-1431 | Leveling foot, swivel | 1/2-13 x 3.00 stud, 2.5 in pad | 8 | 800 lb each |
| HW-1441 | Machinist level, 8 in, .0005 in/ft |   | 1 | Kyle's. Ask. |
| HW-1442 | Bullseye level, 10 arc min | 1.0 dia | 3 |   |
| HW-1443 | Cross-test level vial, 5 arc min/div, screw-on | 3.0 x .75 base | 4 |   |

**Sheet: Machines**

| What the toolroom can hold |   |   |   |   |
|---|---|---|---|---|
| Machine | Travel / capacity | Accuracy | In house | Remarks |
| VMC, Haas VF-3 | 40 x 20 x 25 in | ±.0008 in positioning over full X | Yes | Bores by boring head hold ±.0003 on diameter |
| Knee mill, Bridgeport w/ DRO | 32 x 12 in | ±.002 in | Yes |   |
| Engine lathe, 14 x 40 | 14 in swing, 40 in centers | ±.001 in on diameter | Yes |   |
| Surface grinder | 6 x 18 in | ±.0002 in | Yes | Chuck only |
| Horizontal band saw | 12 in | ±.06 in | Yes |   |
| Heat treat oven | 12 x 12 x 18 in | O-1, A-2 to 60 HRC | Yes | One load a week |
| TIG / MIG weld | - | - | Yes | Steel and aluminum |
| Wire EDM | - | - | No | Out of house, 3 weeks |
| Cylindrical grinder | - | - | No | Out of house, 2 weeks |
| CMM (Metrology annex) | 28 x 47 x 24 in | U (k=2) = .0003 in over 36 in, at 68 °F | Yes | Metrology runs it |
| Horizontal boring mill | - | - | No | Sold 2022 |

## weights\_certificate\_26-08817.pdf

[Open the file](inputs/weights_certificate_26-08817.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Certificate 26-08817
Page 1
KETTLE MORAINE MASS LABORATORY
Certificate of Calibration 26-08817
Customer
Sinnissippi Valve Automation, Inc., Rockford, IL
Items
20 slotted cast iron weights; 4 grip-handle cast iron weights
Received / calibrated
August 11, 2026 / August 18, 2026
Next due (customer interval)
August 2027
Procedure
Modified substitution, KM-SOP-7
Environment
68.4 to 69.1 °F, 47 to 51 % RH, air density 1.17 kg/m³
Class
NIST Handbook 105-1, Class F
Values are deviations of conventional mass from nominal. Conventional mass is the mass of a reference of density 8.0
g/cm³ that balances the weight in air of density 1.2 mg/cm³ at 20 °C. 1 lb = 453.59237 g.
Slotted weights
ID
Nominal, lb
As found, mg
As left, mg
Tolerance, ± mg
U (k=2), mg
As left, lb
SW-01
20
+326
+326
910
250
20.00072
SW-02
20
-442
-442
910
250
19.99903
SW-03
20
-439
-439
910
250
19.99903
SW-04
20
+119
+119
910
250
20.00026
SW-05
20
-648
+151
910
250
20.00033
SW-06
20
+350
+350
910
250
20.00077
SW-07
20
-669
+100
910
250
20.00022
SW-08
20
-19
-19
910
250
19.99996
SW-09
20
+168
+168
910
250
20.00037
SW-10
10
+305
+131
450
120
10.00029
SW-11
10
-75
-75
450
120
9.99983
SW-12
10
+229
+77
450
120
10.00017
SW-13
10
+318
-127
450
120
9.99972
SW-14
5
+150
-38
230
60
4.99992
SW-15
5
-138
+13
230
60
5.00003
SW-16
2
+46
+25
91
25
2.00006
SW-17
2
-21
-21
91
25
1.99995
SW-18
1
+34
+34
70
18
1.00007
SW-19
1
-53
+20
70
18
1.00004
SW-20
0.5
-16
-16
45
12
0.49996

--- page 2 of 2 ---
Certificate 26-08817
Page 2
Grip-handle weights
ID
Nominal, lb
As found, mg
As left, mg
Tolerance, ± mg
U (k=2), mg
As left, lb
GH-01
50
+140
+140
2300
600
50.00031
GH-02
50
-1210
-1210
2300
600
49.99733
GH-03
50
-1469
-1469
2300
600
49.99676
GH-04
50
-1585
-1585
2300
600
49.99651
Weights found outside half the tolerance were adjusted by adding or removing lead in the cavity. All items are within Class F
tolerance as left.
Measurements are traceable to the SI through NIST. Uncertainties are expanded with coverage factor k = 2. Results relate
only to the items listed. This certificate shall not be reproduced except in full.
Approved: Joan Hall, Technical Manager August 19, 2026
```

## weights\_on\_hand.xlsx

[Open the file](inputs/weights_on_hand.xlsx) · Excel workbook, 7 KB

**Sheet: Slotted**

| Metrology weights, slotted. Dimensions by G. Jordan, 12/04/2026, 6 in caliper and scale |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ID | Nominal, lb | Type | OD, in | Thickness, in | Slot width, in | Slot length from edge, in | Location | Cert | Remarks |
| SW-01 | 20 | Cast iron, slotted, round | 8 | 1.64 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-02 | 20 | Cast iron, slotted, round | 8 | 1.64 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-03 | 20 | Cast iron, slotted, round | 8 | 1.66 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-04 | 20 | Cast iron, slotted, round | 8 | 1.66 | 0.75 | 4.6 | Cabinet 1 | 26-08817 | chip in paint |
| SW-05 | 20 | Cast iron, slotted, round | 8 | 1.65 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-06 | 20 | Cast iron, slotted, round | 8 | 1.65 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-07 | 20 | Cast iron, slotted, round | 8 | 1.66 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-08 | 20 | Cast iron, slotted, round | 8 | 1.66 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-09 | 20 | Cast iron, slotted, round | 8 | 1.66 | 0.75 | 4.6 | Cabinet 1 | 26-08817 |   |
| SW-10 | 10 | Cast iron, slotted, round | 6.5 | 1.25 | 0.75 | 3.8 | Cabinet 1 | 26-08817 |   |
| SW-11 | 10 | Cast iron, slotted, round | 6.5 | 1.23 | 0.75 | 3.8 | Cabinet 1 | 26-08817 |   |
| SW-12 | 10 | Cast iron, slotted, round | 6.5 | 1.24 | 0.75 | 3.8 | Cabinet 1 | 26-08817 | handle with gloves, sharp slot |
| SW-13 | 10 | Cast iron, slotted, round | 6.5 | 1.24 | 0.75 | 3.8 | Cabinet 1 | 26-08817 |   |
| SW-14 | 5 | Cast iron, slotted, round | 5 | 1.04 | 0.56 | 3 | Cabinet 2 | 26-08817 |   |
| SW-15 | 5 | Cast iron, slotted, round | 5 | 1.04 | 0.56 | 3 | Cabinet 2 | 26-08817 |   |
| SW-16 | 2 | Cast iron, slotted, round | 3.5 | 0.88 | 0.5 | 2.2 | Cabinet 2 | 26-08817 |   |
| SW-17 | 2 | Cast iron, slotted, round | 3.5 | 0.88 | 0.5 | 2.2 | Cabinet 2 | 26-08817 | stamped 2 LB, old asset tag 0417 |
| SW-18 | 1 | Cast iron, slotted, round | 2.75 | 0.72 | 0.38 | 1.8 | Cabinet 2 | 26-08817 |   |
| SW-19 | 1 | Cast iron, slotted, round | 2.75 | 0.72 | 0.38 | 1.8 | Cabinet 2 | 26-08817 |   |
| SW-20 | 0.5 | Cast iron, slotted, round | 2.25 | 0.55 | 0.38 | 1.5 | Cabinet 2 | 26-08817 |   |

**Sheet: Grip handle**

| Metrology weights, grip handle |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ID | Nominal, lb | Type | L x W x H, in | Location | Cert | Remarks |
| GH-01 | 50 | Cast iron, rectangular, grip handle, no slot | 9.0 x 4.6 x 5.2 | Receiving, floor scale cart | 26-08817 | Stays with receiving floor scale, weekly check |
| GH-02 | 50 | Cast iron, rectangular, grip handle, no slot | 9.0 x 4.6 x 5.2 | Receiving, floor scale cart | 26-08817 | Stays with receiving floor scale, weekly check |
| GH-03 | 50 | Cast iron, rectangular, grip handle, no slot | 9.0 x 4.6 x 5.2 | Receiving, floor scale cart | 26-08817 | Stays with receiving floor scale, weekly check |
| GH-04 | 50 | Cast iron, rectangular, grip handle, no slot | 9.0 x 4.6 x 5.2 | Receiving, floor scale cart | 26-08817 | Stays with receiving floor scale, weekly check |
