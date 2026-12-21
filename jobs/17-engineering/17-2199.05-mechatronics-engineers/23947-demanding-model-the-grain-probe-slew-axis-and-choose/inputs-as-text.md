# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AN-31\_velocity\_command\_filters.pdf

[Open the file](inputs/AN-31_velocity_command_filters.pdf) · PDF, 3 KB

```
Halden Drives  |  AN-31 rev 4  |  extract
Page 1
Application note AN-31
Velocity command filters and the indexed motion table, HX servo drives, firmware 5.2
and later
1. Filters. The velocity command passes through two moving-average filters, F1 then F2, before it reaches the
position loop. Each output is the plain average of its input over the last T milliseconds. T is set from 0 (off) to 1000
in steps of 1. The distance moved is not changed. The commanded move ends later by the filter time, or by the
sum of the two times if both are on.
2. Motion table. Up to 32 rows. Each row is one move:
Field
Range
Note
Target position
±2³¹ counts
Velocity
0 to motor limit
Upper limit. A short move may not reach it
Acceleration
1 to 9999 rev/s²
Deceleration
as acceleration
May differ from acceleration
F1 time
0 to 1000 ms
F2 time
0 to 1000 ms
Next row / input
Wait for input, then run the row
3. When values take effect. New filter times are latched when a row starts. The filters must have run empty first,
so the axis has to be at commanded standstill. Filter times cannot change during a move.
4. Following. With feed-forward at factory default the motor follows the filtered command within a few degrees of
motor shaft. Position feedback is from the motor encoder. There is no second encoder input.
5. Limits. When demand passes the peak torque setting, the drive clamps the current, and it trips on following
error after 40 ms.
```

## EP40-CN-014\_slew\_concepts.docx

[Open the file](inputs/EP40-CN-014_slew_concepts.docx) · Word document, 37 KB

#### EP-40 slew axis: concepts for design review

L. Wood, 12 May 2026. EP40-CN-014. For the review on 21 May.

Column, slew ring, pinion, platform, motor, extension axis and probe head are the same in all four. Every concept is asked for the same slew motion: 0.55 rad/s and 0.90 rad/s² (parameter book, Motion sheet).

[TABLE]

**Concept 2.** The CX-40 bolts to the same pinion shaft. Purchasing has a quote in hand with a 14-week lead.

**Concept 3.** Heavier wall, same fabrication drawings otherwise. Same pads.

**Concept 4.** The drive has moving-average filters on the velocity command (see drive note AN-31). A moving average as long as one period of the boom takes that frequency out of the motion. Ngozi's T1 ring-down at full reach is 2.88 Hz, so one period is 347 ms. Full reach is where the sway is worst, so I set it there and left it the same for every move.

**Not considered here.** Dampers at the head, hydraulic slew, a third boom section. Customers would not accept a different hole order.

## EP40-GA-01\_revB\_general\_arrangement.pdf

[Open the file](inputs/EP40-GA-01_revB_general_arrangement.pdf) · PDF, 43 KB

```
BEVER-ELLIS MANUFACTURING CO.   CEDAR RAPIDS, IOWA
EP-40 SLEW AXIS, GENERAL ARRANGEMENT
DWG  EP40-GA-01    REV B
DRAWN  J. COOK  2026-03-20
SCALE NTS    SHEET 1 OF 1    A3
PLAN, PATTERN P7   (m, from slew axis)
trailer, hopper compartment shown dashed
1
2
3
4
5
6
7
PARK (2.90, 0)
slew +ve CCW
2.60
0.90
2.60
0.90
2.95
4.30
BOOM, SECTION ON SLEW AXIS, SHOWN AT EXTENSION READING 4900   (mm)
probe head
CG and probe
centreline
platform, gearbox and motor ride here
slew ring, fixed to column head
column 10 in Sch 40
3400 free height, grouted base plate to ring flange
400
2500  outer tube, open end and fixed pads
2900  inner tube, pads fixed at inboard end
extension reading, 2700 min to 4900 max (4900 shown)
200
pads
pads
TUBE SECTIONS  (in)
6.00 wide
8.00 deep
OUTER
4.00 wide
6.00 deep
INNER
Walls: parameter book, Sections sheet. Depth is vertical.
NOTES
1. Dimensions in mm unless stated. Pattern and sections as marked.
2. Outer tube is welded to the platform at the slew axis over its full width.
3. Inner tube slides on two pad sets, one at the open end of the outer tube,
    one at the inboard end of the inner tube. The tubes do not touch elsewhere.
4. Column head is strutted to the scale house on two sides. Struts stop sideways
    movement of the head. They do not stop it twisting.
5. Ring 110 T, pinion 17 T, module 6.
6. Head CG and probe centreline coincide, 200 outboard of the flange face.
```

## EP40-PB-01\_slew\_parameter\_book\_revC.xlsx

[Open the file](inputs/EP40-PB-01_slew_parameter_book_revC.xlsx) · Excel workbook, 35 KB

**Sheet: Cover**

| EP-40 electric-slew truck probe: slew axis parameter book, EP40-PB-01 rev C |   |   |   |
|---|---|---|---|
| Rev | Date | By | Change |
| A | 2026-02-11 | L. Wood | First issue, CAD masses |
| B | 2026-03-24 | N. Austin | Boom tubes, flange and head items weighed on Cell 2 floor scale (±0.2 kg) |
| C | 2026-05-04 | L. Wood | Slew friction from April mule runs added; motor nameplate data corrected to 230 V supply |
| Lengths and positions are on drawing EP40-GA-01. Duty and limits are in PS-118. |   |   |   |
| Mule = Cell 2 test machine: production column, ring, platform, boom and Concept 1 drive, no probe head. |   |   |   |

**Sheet: Mass**

| Moving masses (about or on the slew axis) |   |   |   |
|---|---|---|---|
| Item | Mass, kg | Source | Where it sits / remarks |
| Rotating platform, complete with motor, gearbox, extension drive | - | CAD | Inertia about slew axis 48 kg·m²; treat as one rigid body with the hub |
| Outer boom tube, 3/16 wall | 75 | weighed | Uniform tube, welded rigidly to the platform |
| Inner boom tube, 3/16 wall, without flange | 53 | weighed | Uniform tube, slides in outer |
| End flange on inner tube | 9 | weighed | At flange face |
| Head: Probe mast and slide | 61.5 | weighed | Production head |
| Head: Feed servo, gearbox and chain case | 17.5 | weighed | Production head |
| Head: Core probe tube and tip | 24 | weighed | Production head |
| Head: Vacuum hose, share carried by head (half of drape) | 14.5 | weighed | Production head |
| Head: Adapter bracket to flange | 12 | weighed | Production head |
| Head: Junction box, cable, guard | 12.5 | weighed | Production head |
| Head total | 142 |   | Head CG lies on the probe centreline within 10 mm. Yaw inertia of head about its own vertical axis 7.5 kg·m² |

**Sheet: Sections**

| Structure |   |   |   |   |
|---|---|---|---|---|
| Part | Depth (vertical), in | Width (horizontal), in | Wall, in | Construction / material |
| Outer boom tube | 8 | 6 | 0.1875 | Fabricated box from plate, square corners, A572 Gr 50; wall as measured |
| Inner boom tube | 6 | 4 | 0.1875 | Fabricated box from plate, square corners, A572 Gr 50; wall as measured |
| Column | 10.75 OD |   | 0.365 | 10 in Sch 40 pipe, A53 Gr B, base plate grouted and anchored; free height on GA |
| Wear pads |   |   |   | UHMW-PE, 8 off. One set fixed at the open end of the outer tube, one set fixed at the inboard end of the inner tube. Shimmed at build. No stiffness data held. |

**Sheet: Drive**

| Slew drive, mule and Concept 1 |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Remarks |
| Slew ring, fixed to column head | 110 | teeth | Module 6, external |
| Pinion, on gearbox output shaft | 17 | teeth | Gearbox and motor ride on the platform |
| Ring/pinion mesh efficiency | 0.95 |   |   |
| Ring/pinion mesh lash, as shimmed | 0.05 | mm | At pitch circle, max round the ring |
| Slew friction at ring | 90 | N·m | Running and breakaway within 10 %, shop at 68 °F |
| Gearbox | Marlow PG-115-70 |   | See vendor sheet |
| Servomotor | SMH-130-68B, with brake |   |   |
| Max speed on 230 V | 3000 | rpm | Drive trips above this |
| Continuous torque at 3000 rpm | 6.8 | N·m |   |
| Continuous stall torque | 8.3 | N·m |   |
| Peak torque | 22 | N·m | 2 s max |
| Rotor inertia incl. brake | 11.2 | kg·cm² |   |
| Encoder | 20 | bit |   |
| Transit lock pin: bolts platform directly to the column head, just above the ring. |   |   |   |

**Sheet: Motion**

| Axis motion, all concepts |   |   |   |
|---|---|---|---|
| Axis | Max velocity | Max acceleration | Remarks |
| Slew (requested) | 0.55 rad/s | 0.90 rad/s² | Trapezoid, triangular when the move is too short to reach speed; equal accel and decel |
| Extension | 0.60 m/s | 1.00 m/s² | FROZEN. Trapezoid, no filters. Screw critical speed and telescope bearing load, see EP40-CN-009 |
| Both axes are released together at the start of each move and run independently. |   |   |   |
| Extension reading = slew axis to flange face. |   |   |   |

## Marlow\_PG-115\_CX-40\_data.pdf

[Open the file](inputs/Marlow_PG-115_CX-40_data.pdf) · PDF, 3 KB

```
Marlow Gear  |  Data sheet 4107-EN  |  2025-09
Page 1
MARLOW GEAR
Servo gearheads: PG planetary and CX cycloidal, size data
Symbol
Unit
PG-115-70
CX-40-100
Ratio
i
70 : 1
100 : 1
Stages
2, planetary
1, cycloidal with input
stage
Nominal output torque
T2N
N·m
340
560
Max. acceleration torque, up to 1000 cycles/h
T2B
N·m
640
980
Emergency stop torque, 1000 times in life
T2Not
N·m
1 600
2 400
Max. input speed
n1max
rpm
6000
4500
Torsional lash, output side
jt
arcmin
≤ 4
≤ 1
Torsional rigidity, output side, input locked
Ct21
N·m/arcmin
24
96
Efficiency at full load
η
%
94
85
Inertia at input
J1
kg·cm²
2.6
3.1
Mass
m
kg
13.9
19.6
Ambient temperature
°C
−25 to +50
−10 to +40
T2B applies at the output shaft to the highest torque in each working cycle. T2Not is for unplanned stops only.
Rigidity is the slope of the hysteresis curve between 50 % and 100 % of T2N and covers the gearhead only: shaft
extensions, pinions, housings and mounting brackets are not included. Below 50 % of T2N rigidity is up to 15 %
lower.
Mounting. Four-bolt flange common to both types in this size. Output shaft 40 mm keyed or smooth. Use a bracket
at least 20 mm thick in steel.
Lubrication. PG: synthetic oil, filled for life, any position. CX: grease, filled for life. No-load torque rises at low
temperature; ask for curves.
```

## PS-118\_iss3\_sections\_4-5.docx

[Open the file](inputs/PS-118_iss3_sections_4-5.docx) · Word document, 37 KB

Bever-Ellis Manufacturing Co. \| Cedar Rapids, Iowa

#### PS-118 EP-40 Electric-Slew Truck Probe

Product specification, issue 3, 30 March 2026. Owner: E. Weaver. Sections 4 and 5 apply to the slew axis concept work. Other sections issued separately.

##### 4 Slew and reach performance

**4.1 Reach.** The probe centreline shall reach every hole of pattern P7 (section 5) and the park position with no truck movement.

**4.2 Pattern time.** Pattern P7 shall be completed in 75.0 s or less. The clock starts when the boom leaves park and stops when both axes reach their commanded stop back at park. Seven probe cycles of 7.0 s each are included. A probe cycle runs from start of down-feed until the probe is clear and the axes are released.

**4.3 Sway at probe entry.** Down-feed shall not start until both axes have reached commanded stop and sideways oscillation of the probe centreline has fallen inside ±6 mm and stays inside. Oscillation is measured about the position where the boom comes to rest. Steady offset from wind or pad slope is covered by 4.6 and does not count here.

**4.4 Drive loading.** In every move of the pattern: (a) peak torque at the gearbox output shall not exceed the gearbox maker's acceleration torque T2B; (b) peak motor torque shall not exceed the motor peak rating, and RMS motor torque over the whole pattern, probe cycles included, shall not exceed the continuous rating at 3000 rpm. Wind (4.5), pad slope (4.5) and slew friction shall be taken as acting together, opposing the motion, at the moment of peak torque.

**4.5 Site conditions for drive loading.** Steady wind of 30 mph square to the side of the boom, air density 1.225 kg/m³. Boom: projected depth 0.20 m from slew axis to flange, force coefficient 2.0. Head: projected area 0.55 m², acting on the probe centreline, force coefficient 1.3. Pad out of level by 1.0° in the worst direction. Operating temperature −10 °F to 110 °F.

**4.6 Position.** Steady position of the probe centreline shall be within ±25 mm of the hole centre, wind and slope included.

**4.7 Holding.** The slew drive stays enabled and holds position during the probe cycle. The motor brake is for parking and power loss.

##### 5 Pattern P7, one hopper compartment

Coordinates of the probe centreline from the slew axis. X runs along the trailer, Y across it. Angles are taken counter-clockwise from +X, and the boom does not pass behind the column. Holes are probed in number order because the sample tubes are racked in that order for the grading room.

| **Stop** | **X, m** | **Y, m** |
|----------|----------|----------|
| Park     | 2.90     | 0.00     |
| 1        | 2.60     | 2.95     |
| 2        | 2.60     | 4.30     |
| 3        | 0.90     | 4.30     |
| 4        | 0.00     | 2.95     |
| 5        | -0.90    | 4.30     |
| 6        | -2.60    | 4.30     |
| 7        | -2.60    | 2.95     |
| Park     | 2.90     | 0.00     |

## RE\_CX-40\_gearboxes\_for\_EP-40.eml

[Open the file](inputs/RE_CX-40_gearboxes_for_EP-40.eml) · email, 2 KB

```
From: Joyce Patel <jpatel@beverellismfg.com>
To: Mary Andrews <mandrews@beverellismfg.com>
Cc: Liam Wood <lwood@beverellismfg.com>, Earl Weaver <eweaver@beverellismfg.com>, Alan Pruitt <apruitt@beverellismfg.com>
Date: Fri, 15 May 2026 15:48:12 -0500
Subject: RE: CX-40 gearboxes for EP-40, need a decision by Friday

Mary,

Requisition R-26-0388 is written and sitting on my desk. Three CX-40-100 for the pilot machines at $4,870 each, $14,610 total. Non-cancellable once it goes. Marlow holds the price to Friday 22 May and the lead is 14 weeks, so if we miss the window the pilots slip into October.

I can also get PG-115-70 in three weeks at $1,730 from stock.

I need a yes or no. I do not need the reasons, but Finance will ask you for them.

Joyce Patel
Purchasing


-----Original Message-----
From: Liam Wood
Sent: Thursday, May 14, 2026 4:20 PM
To: Earl Weaver; Joyce Patel; Mary Andrews
Subject: RE: CX-40 gearboxes for EP-40, need a decision by Friday

I don't think we need the gearbox. It's a timing problem. F1 at 347 ms kills 2.88 Hz dead, I showed it on paper. No hardware, no PO. If the boom still moves after that we can look at Earl's heavier tube.

Liam


-----Original Message-----
From: Earl Weaver
Sent: Thursday, May 14, 2026 1:05 PM
To: Joyce Patel; Mary Andrews
Cc: Liam Wood
Subject: RE: CX-40 gearboxes for EP-40, need a decision by Friday

I stood next to the mule. That boom is a fishing rod. Put 5/16 wall on it and the problem goes away, and customers like a boom that looks like it means business. But if the gearbox people say they can double it I'm not going to stand in the way.

Earl


-----Original Message-----
From: Joyce Patel
Sent: Thursday, May 14, 2026 10:31 AM
To: Mary Andrews; Earl Weaver; Liam Wood
Subject: CX-40 gearboxes for EP-40, need a decision by Friday

All, this is what Nathan Franklin at Marlow sent with the quote:

  "The sway you describe is classic drive wind-up. CX-40 is four times as
  stiff as the PG-115 you have on the mule, 96 against 24 N.m/arcmin.
  Natural frequency goes with the square root of stiffness, so you can
  expect your first mode to double, and settling time to come down with
  it. The CX-40 also has under 1 arcmin of lash against 4. It drops onto
  the same flange. We have fixed exactly this on two palletizer arms."

Quote is Marlow Q-118824. Tell me what you want to do.

Joyce
```

## T1\_ringdown\_4900\_lockpin.csv

[Open the file](inputs/T1_ringdown_4900_lockpin.csv) · CSV table, 132 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T1 |   |   |   |
|---|---|---|---|
| # Pull-and-release | transit lock pin IN |   |   |
| # extension reading 4900 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 09:42 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0143 |   |   |
| 0.005 | 0.0162 |   |   |
| 0.010 | 0.0188 |   |   |
| 0.015 | 0.0099 |   |   |
| 0.020 | 0.0133 |   |   |
| 0.025 | 0.0139 |   |   |
| 0.030 | 0.0157 |   |   |
| 0.035 | 0.0173 |   |   |
| 0.040 | 0.0105 |   |   |
| 0.045 | 0.0206 |   |   |
| 0.050 | 0.0084 |   |   |
| 0.055 | 0.0123 |   |   |
| 0.060 | 0.0153 |   |   |
| 0.065 | 0.0080 |   |   |
| 0.070 | 0.0147 |   |   |
| 0.075 | -0.0027 |   |   |
| 0.080 | 0.0151 |   |   |
| 0.085 | 0.0017 |   |   |
| 0.090 | 0.0112 |   |   |
| 0.095 | 0.0203 |   |   |
| 0.100 | 0.0153 |   |   |
| 0.105 | 0.0144 |   |   |
| 0.110 | 0.0092 |   |   |
| 0.115 | 0.0094 |   |   |
| 0.120 | 0.0255 |   |   |
| 0.125 | 0.0079 |   |   |
| 0.130 | 0.0067 |   |   |
| 0.135 | 0.0186 |   |   |
| 0.140 | 0.0100 |   |   |
| 0.145 | 0.0155 |   |   |
| 0.150 | 0.0152 |   |   |
| 0.155 | 0.0150 |   |   |
| 0.160 | 0.0118 |   |   |
| 0.165 | 0.0061 |   |   |
| 0.170 | 0.0090 |   |   |
| 0.175 | 0.0062 |   |   |
| 0.180 | 0.0151 |   |   |
| 0.185 | 0.0180 |   |   |
| 0.190 | 0.0086 |   |   |
| 0.195 | 0.0156 |   |   |
| 0.200 | 0.0075 |   |   |
| 0.205 | 0.0012 |   |   |
| 0.210 | 0.0151 |   |   |
| 0.215 | 0.0127 |   |   |
| 0.220 | 0.0145 |   |   |
| 0.225 | 0.0128 |   |   |
| 0.230 | 0.0056 |   |   |
| 0.235 | 0.0223 |   |   |
| 0.240 | 0.0147 |   |   |
| 0.245 | 0.0112 |   |   |
| 0.250 | 0.0069 |   |   |
| 0.255 | 0.0076 |   |   |
| 0.260 | 0.0096 |   |   |
| 0.265 | 0.0134 |   |   |

… (8,946 more rows in the original file)

## T2\_ringdown\_4900\_brake.csv

[Open the file](inputs/T2_ringdown_4900_brake.csv) · CSV table, 132 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T2 |   |   |   |
|---|---|---|---|
| # Pull-and-release | lock pin OUT | motor brake ON |   |
| # extension reading 4900 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 10:26 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0186 |   |   |
| 0.005 | 0.0146 |   |   |
| 0.010 | 0.0080 |   |   |
| 0.015 | 0.0070 |   |   |
| 0.020 | 0.0043 |   |   |
| 0.025 | 0.0211 |   |   |
| 0.030 | 0.0186 |   |   |
| 0.035 | 0.0119 |   |   |
| 0.040 | 0.0208 |   |   |
| 0.045 | 0.0059 |   |   |
| 0.050 | 0.0151 |   |   |
| 0.055 | 0.0110 |   |   |
| 0.060 | 0.0116 |   |   |
| 0.065 | 0.0174 |   |   |
| 0.070 | 0.0248 |   |   |
| 0.075 | 0.0155 |   |   |
| 0.080 | 0.0163 |   |   |
| 0.085 | 0.0074 |   |   |
| 0.090 | 0.0103 |   |   |
| 0.095 | 0.0032 |   |   |
| 0.100 | 0.0124 |   |   |
| 0.105 | 0.0073 |   |   |
| 0.110 | 0.0036 |   |   |
| 0.115 | 0.0101 |   |   |
| 0.120 | 0.0134 |   |   |
| 0.125 | 0.0118 |   |   |
| 0.130 | 0.0140 |   |   |
| 0.135 | 0.0180 |   |   |
| 0.140 | 0.0162 |   |   |
| 0.145 | 0.0106 |   |   |
| 0.150 | 0.0107 |   |   |
| 0.155 | 0.0090 |   |   |
| 0.160 | 0.0106 |   |   |
| 0.165 | 0.0218 |   |   |
| 0.170 | 0.0117 |   |   |
| 0.175 | 0.0144 |   |   |
| 0.180 | 0.0165 |   |   |
| 0.185 | 0.0112 |   |   |
| 0.190 | 0.0108 |   |   |
| 0.195 | 0.0168 |   |   |
| 0.200 | 0.0067 |   |   |
| 0.205 | 0.0076 |   |   |
| 0.210 | 0.0126 |   |   |
| 0.215 | 0.0078 |   |   |
| 0.220 | 0.0115 |   |   |
| 0.225 | 0.0122 |   |   |
| 0.230 | 0.0118 |   |   |
| 0.235 | 0.0040 |   |   |
| 0.240 | 0.0096 |   |   |
| 0.245 | 0.0132 |   |   |
| 0.250 | 0.0124 |   |   |
| 0.255 | 0.0146 |   |   |
| 0.260 | 0.0021 |   |   |
| 0.265 | 0.0130 |   |   |

… (8,946 more rows in the original file)

## T3\_ringdown\_3600\_lockpin.csv

[Open the file](inputs/T3_ringdown_3600_lockpin.csv) · CSV table, 87 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T3 |   |   |   |
|---|---|---|---|
| # Pull-and-release | transit lock pin IN |   |   |
| # extension reading 3600 mm | plates 48.0 kg |   |   |
| # recorded 2026-04-28 13:15 |   |   |   |
| # ACC-2217 tangential at flange face | +ve = CCW from above | 100 Hz 4-pole low-pass | zero not trimmed |
| time\_s | acc\_flange\_g |   |   |
| 0.000 | 0.0205 |   |   |
| 0.005 | 0.0218 |   |   |
| 0.010 | 0.0041 |   |   |
| 0.015 | 0.0210 |   |   |
| 0.020 | 0.0271 |   |   |
| 0.025 | 0.0181 |   |   |
| 0.030 | 0.0149 |   |   |
| 0.035 | 0.0154 |   |   |
| 0.040 | 0.0127 |   |   |
| 0.045 | 0.0057 |   |   |
| 0.050 | 0.0132 |   |   |
| 0.055 | 0.0133 |   |   |
| 0.060 | 0.0093 |   |   |
| 0.065 | 0.0067 |   |   |
| 0.070 | 0.0165 |   |   |
| 0.075 | 0.0168 |   |   |
| 0.080 | 0.0198 |   |   |
| 0.085 | 0.0176 |   |   |
| 0.090 | 0.0188 |   |   |
| 0.095 | 0.0153 |   |   |
| 0.100 | 0.0150 |   |   |
| 0.105 | 0.0313 |   |   |
| 0.110 | 0.0111 |   |   |
| 0.115 | 0.0208 |   |   |
| 0.120 | 0.0093 |   |   |
| 0.125 | 0.0206 |   |   |
| 0.130 | 0.0183 |   |   |
| 0.135 | 0.0082 |   |   |
| 0.140 | 0.0125 |   |   |
| 0.145 | 0.0132 |   |   |
| 0.150 | 0.0216 |   |   |
| 0.155 | 0.0186 |   |   |
| 0.160 | 0.0101 |   |   |
| 0.165 | 0.0164 |   |   |
| 0.170 | 0.0231 |   |   |
| 0.175 | 0.0191 |   |   |
| 0.180 | 0.0052 |   |   |
| 0.185 | 0.0234 |   |   |
| 0.190 | 0.0224 |   |   |
| 0.195 | 0.0156 |   |   |
| 0.200 | 0.0217 |   |   |
| 0.205 | 0.0204 |   |   |
| 0.210 | 0.0177 |   |   |
| 0.215 | 0.0135 |   |   |
| 0.220 | 0.0141 |   |   |
| 0.225 | 0.0265 |   |   |
| 0.230 | 0.0206 |   |   |
| 0.235 | 0.0148 |   |   |
| 0.240 | 0.0165 |   |   |
| 0.245 | 0.0202 |   |   |
| 0.250 | 0.0132 |   |   |
| 0.255 | 0.0187 |   |   |
| 0.260 | 0.0111 |   |   |
| 0.265 | 0.0092 |   |   |

… (5,946 more rows in the original file)

## T4\_slew40deg\_4300.csv

[Open the file](inputs/T4_slew40deg_4300.csv) · CSV table, 145 KB

| # Bever-Ellis Test Cell 2 / DAQ-04 / T4 |   |   |   |   |
|---|---|---|---|---|
| # Powered slew 40 deg CCW | drive enabled and holding after stop | lock pin OUT |   |   |
| # extension reading 4300 mm (not moving) | plates 48.0 kg |   |   |   |
| # recorded 2026-04-29 08:55 |   |   |   |   |
| # motor channels from drive trace; ACC-2217 tangential at flange face | zero not trimmed |   |   |   |
| time\_s | motor\_pos\_deg | motor\_speed\_rpm | motor\_torque\_Nm | acc\_flange\_g |
| 0.000 | -0.06 | -0.8 | -0.03 | 0.0131 |
| 0.005 | -0.03 | -2.2 | 0.09 | 0.0136 |
| 0.010 | -0.00 | -0.9 | -0.02 | 0.0145 |
| 0.015 | -0.05 | 0.6 | 0.08 | 0.0034 |
| 0.020 | -0.00 | -0.8 | 0.09 | 0.0127 |
| 0.025 | -0.03 | -0.5 | 0.04 | 0.0309 |
| 0.030 | -0.02 | 0.2 | 0.07 | 0.0135 |
| 0.035 | -0.10 | 0.1 | -0.01 | 0.0243 |
| 0.040 | 0.00 | 1.7 | -0.09 | 0.0137 |
| 0.045 | 0.01 | -0.9 | -0.15 | 0.0130 |
| 0.050 | 0.03 | 0.3 | 0.03 | 0.0090 |
| 0.055 | 0.04 | 2.0 | -0.04 | 0.0312 |
| 0.060 | 0.05 | 0.1 | 0.02 | 0.0110 |
| 0.065 | 0.07 | 0.7 | 0.08 | 0.0203 |
| 0.070 | -0.06 | -2.2 | 0.06 | 0.0035 |
| 0.075 | 0.01 | 0.0 | -0.03 | 0.0135 |
| 0.080 | -0.02 | -2.4 | 0.10 | 0.0122 |
| 0.085 | -0.03 | 0.4 | 0.20 | 0.0127 |
| 0.090 | -0.02 | -1.5 | 0.03 | 0.0146 |
| 0.095 | -0.03 | 1.2 | 0.06 | 0.0163 |
| 0.100 | -0.04 | -1.6 | -0.09 | 0.0043 |
| 0.105 | 0.04 | 0.4 | 0.09 | 0.0171 |
| 0.110 | 0.02 | 1.6 | -0.04 | 0.0121 |
| 0.115 | -0.00 | 1.3 | -0.02 | 0.0115 |
| 0.120 | -0.03 | -0.7 | 0.09 | 0.0009 |
| 0.125 | -0.01 | 0.4 | -0.07 | 0.0015 |
| 0.130 | -0.02 | 0.5 | 0.07 | 0.0034 |
| 0.135 | -0.02 | -1.8 | 0.10 | 0.0094 |
| 0.140 | -0.04 | 1.2 | 0.03 | 0.0081 |
| 0.145 | 0.09 | -2.0 | 0.11 | 0.0149 |
| 0.150 | -0.04 | 0.8 | 0.04 | 0.0159 |
| 0.155 | 0.10 | -0.6 | 0.04 | 0.0082 |
| 0.160 | 0.08 | 0.9 | 0.16 | 0.0084 |
| 0.165 | -0.03 | 1.6 | 0.16 | 0.0230 |
| 0.170 | 0.04 | -3.4 | 0.09 | 0.0186 |
| 0.175 | 0.07 | 1.8 | 0.17 | 0.0084 |
| 0.180 | 0.00 | -2.1 | -0.06 | 0.0130 |
| 0.185 | -0.01 | -1.6 | 0.16 | 0.0161 |
| 0.190 | 0.01 | 0.2 | -0.14 | 0.0067 |
| 0.195 | -0.03 | -1.1 | 0.13 | 0.0158 |
| 0.200 | 0.06 | -0.9 | 0.12 | 0.0111 |
| 0.205 | -0.05 | 2.4 | 0.09 | 0.0050 |
| 0.210 | -0.03 | -0.5 | 0.09 | 0.0144 |
| 0.215 | 0.02 | 0.7 | 0.23 | 0.0052 |
| 0.220 | -0.01 | 0.7 | 0.04 | 0.0079 |
| 0.225 | -0.04 | 0.6 | 0.14 | 0.0229 |
| 0.230 | 0.03 | -1.7 | 0.09 | 0.0120 |
| 0.235 | 0.04 | 0.7 | -0.00 | 0.0172 |
| 0.240 | 0.06 | 0.5 | -0.01 | 0.0007 |
| 0.245 | -0.09 | -1.4 | 0.11 | 0.0078 |
| 0.250 | 0.08 | 0.1 | 0.14 | 0.0142 |
| 0.255 | -0.01 | 0.1 | 0.11 | 0.0146 |
| 0.260 | 0.07 | 1.4 | 0.04 | 0.0058 |
| 0.265 | 0.00 | 3.1 | 0.21 | -0.0024 |

… (4,347 more rows in the original file)

## TR-0426\_mule\_slew\_tests.pdf

[Open the file](inputs/TR-0426_mule_slew_tests.pdf) · PDF, 4 KB

```
Bever-Ellis Manufacturing Co.  |  TR-0426  |  issued 1 May 2026
Page 1
Test report TR-0426
EP-40 slew mule, ring-down and powered slew, Cell 2, 28 and 29 April 2026. Run by N.
Austin.
Purpose. Record how the boom rings so the concept model has something to be checked against. Data only. No
fitting has been done.
Set-up. Mule is the production column, ring, platform and boom with the Concept 1 drive. The probe head was not
built yet. Steel plates, 48.0 kg with bolts, were bolted to the outboard side of the flange, centre of mass 50 mm
outboard of the flange face. Plate yaw inertia is about 0.9 kg·m². The accelerometer is on the flange face and reads
sideways (tangential). Indoors, still air, floor level, 66 to 69 °F.
transit lock pin, platform to column head (T1, T3 only)
ACC-2217
plates 48.0 kg
column
outer tube
inner tube
slew axis
Run
File
Extension reading
State
How excited
T1
T1_ringdown_4900_lockpin.csv
4900 mm
Lock pin in, so platform fixed to
column head. Drive off.
Flange pulled 70 mm
sideways with a come-along,
cut loose
T2
T2_ringdown_4900_brake.csv
4900 mm
Lock pin out. Motor brake on.
As T1, 70 mm
T3
T3_ringdown_3600_lockpin.csv
3600 mm
Lock pin in. Drive off.
Flange pulled 22 mm, cut
loose
T4
T4_slew40deg_4300.csv
4300 mm,
extension not
moving
Lock pin out, brake released,
drive enabled and holding after
the stop.
Powered slew, 40° CCW,
0.40 rad/s, 0.55 rad/s², filters
off
Files. 200 samples/s. Five header lines start with #. Acceleration in g, zero not trimmed. T4 also has motor
position, speed and torque from the drive trace, same clock. Motor position is at the motor shaft, zero at the start.
Notes from the day.
1. Strongest line on the analyser was 2.9 Hz in T1, 2.6 Hz in T2 and 5.3 Hz in T3.
2. There is a short buzz at release in T1 to T3, gone inside about two seconds. Sounds like the tube walls and
plates.
3. Column head strutted to the cell wall as it will be to the scale house on site (EP40-GA-01 note 4). Dial gauge on
the column head in T2 showed sideways movement under 0.3 mm. Twist not measured.
4. In T4 the motor stopped clean and stayed within 3° of command at the motor shaft all the way through. The
boom carried on ringing after it.
5. Pads checked after the runs. No slack to be felt by hand, 0.2 mm feeler would not go in.
6. No run was made with the brake on at a shorter reach, and none with anything heavier than the plates. The mule
was stripped on 4 May to free the column for EP-38 repairs.
```
