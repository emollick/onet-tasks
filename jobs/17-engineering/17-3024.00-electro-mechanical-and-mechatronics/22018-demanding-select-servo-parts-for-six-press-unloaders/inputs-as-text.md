# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ardenne\_PLA\_gearheads.pdf

[Open the file](inputs/Ardenne_PLA_gearheads.pdf) · PDF, 3 KB

```
ARDENNE DRIVE TECHNOLOGY   |   PLA planetary gearheads
AG-2 rev 11. Data sheet extract.
Page 1
PLA planetary gearheads, single stage
Helical planetary, inline, clamp-hub input. Lubricated for life, any mounting position. Order code PLA-frame-ratio, for example
PLA-060-05.
PLA-060 (motor flange 60 mm)
Ratio
3
4
5
7
10
Nominal output torque, N·m
28
35
33
25
18
Maximum acceleration torque, N·m
45
56
53
40
29
Emergency stop torque (1000 times), N·m
90
112
106
80
58
Inertia at input, 10-4 kg·m²
0.16
0.14
0.13
0.13
0.12
Nominal input speed 4000 rpm, maximum 8000 rpm. Full-load efficiency 97 %. Backlash 7 arcmin. Mass 1.1 kg. Radial load at shaft center 1,250 N.
PLA-090 (motor flange 80 mm)
Ratio
3
4
5
7
10
Nominal output torque, N·m
80
110
110
75
52
Maximum acceleration torque, N·m
128
176
176
120
83
Emergency stop torque (1000 times), N·m
250
350
350
240
165
Inertia at input, 10-4 kg·m²
0.62
0.48
0.40
0.36
0.34
Nominal input speed 3500 rpm, maximum 6000 rpm. Full-load efficiency 97 %. Backlash 6 arcmin. Mass 3.2 kg. Radial load at shaft center 2,900 N.
PLA-115 (motor flange 100 mm)
Ratio
3
4
5
7
10
Nominal output torque, N·m
160
210
210
150
105
Maximum acceleration torque, N·m
256
336
336
240
168
Emergency stop torque (1000 times), N·m
500
660
660
470
330
Inertia at input, 10-4 kg·m²
2.10
1.60
1.40
1.30
1.25
Nominal input speed 3000 rpm, maximum 5500 rpm. Full-load efficiency 97 %. Backlash 6 arcmin. Mass 6.9 kg.
Notes
Nominal speed applies to the mean input speed over the cycle at 20 °C ambient and 90 °C case. Ratings are for S5 cyclic duty up to 1000 cycles per hour.
Two-stage units, ratios 16 to 100: see catalog AG-3.
```

## B-line\_formats\_and\_move\_chart.xlsx

[Open the file](inputs/B-line_formats_and_move_chart.xlsx) · Excel workbook, 8 KB

**Sheet: Formats**

| Format | Head | Presses | Cycle, s | Window, s | Disc as it leaves the mold, with flash, g | Disc trimmed, g | Pressed per year, Line B (2026 plan) | Discs per stack |
|---|---|---|---|---|---|---|---|---|
| 12-inch, 140 g | H12 | 7 to 12 | 24 | 2.27 | 170 | 140 | 1850000 | 100 |
| 12-inch, 180 g | H12 | 7 to 12 | 30 | 2.45 | 215 | 180 | 640000 | 100 |
| 10-inch | H10 | 9, 10 | 22 | 2.45 | 130 | 100 | 85000 | 100 |
| 7-inch | H7 | 7, 8 | 18 | 1.95 | 60 | 42 | 310000 | 150 |

**Sheet: Move chart**

| Step | Axis | Move | Distance, mm | 12-inch 140 g, s | 12-inch 180 g, s | 10-inch, s | 7-inch, s | In window? |
|---|---|---|---|---|---|---|---|---|
| 1 | X | T to P, head empty | 780 | 0.61 | 0.66 | 0.66 | 0.47 | yes |
| 2 |   | settle |   | 0.1 | 0.1 | 0.1 | 0.1 | yes |
| 3 | Z | down to disc | 110 | 0.32 | 0.35 | 0.36 | 0.32 | yes |
| 4 |   | vacuum on |   | 0.3 | 0.3 | 0.3 | 0.3 | yes |
| 5 | Z | up with disc | 110 | 0.32 | 0.35 | 0.36 | 0.32 | yes |
| 6 | X | P to T, with disc | 780 | 0.62 | 0.69 | 0.67 | 0.44 | yes |
|   |   | WINDOW TOTAL |   | 2.27 | 2.45 | 2.45 | 1.95 |   |
| 7 | Z | down, release, up at T | 60 | 1 | 1 | 1 | 1 | no |
| 8 | C | trim |   | 3 | 3 | 3 | 3 | no |
| 9 | Z | down, vacuum, up at T | 60 | 1.1 | 1.1 | 1.1 | 1.1 | no |
| 10 | X | T to S, with disc | 560 | 0.9 | 0.9 | 0.9 | 0.9 | no |
| 11 | Z | down, release, up at S | 150 | 1.4 | 1.4 | 1.4 | 1.4 | no |
| 12 | X | S to T, head empty | 560 | 0.9 | 0.9 | 0.9 | 0.9 | no |
| 13 | S | index |   | 0.4 | 0.4 | 0.4 | 0.4 | no |

**Sheet: Notes**

- Notes
- Chart drawn by Terrence Russell, October 2026, from swing-arm timings on presses 7 and 11.
- Z moves at T (steps 7 and 9) are 60 mm down and 60 mm up, 0.40 s each way plus valve time. At S (step 11) they are 150 mm, 0.60 s each way plus valve time.
- S indexes while the arm is returning.
- Any time added to the window is added to the press cycle one for one. The rest of the press cycle is heating and cooling and does not change.
- Line B is sold out through 2027. Planning value of press time: \$240 contribution per press-hour.
- 7-inch is booked only on presses 7 and 8, which have the small-hole dies.
- The same arm, and the same motion package, goes on all six presses.

## FS-0417\_Servo\_unloader\_spec\_revC.docx

[Open the file](inputs/FS-0417_Servo_unloader_spec_revC.docx) · Word document, 95 KB

Functional specification FS-0417, revision C. Fessler Record Pressing Company, Nashville. Owner: Rosemary White, Engineering. November 9, 2026.

#### 1. What this covers

Six identical servo unloaders replace the air-driven swing arms on presses 7 to 12 (Line B). Each takes the pressed disc off the lower mold, sets it on the trim table, and moves the trimmed disc to the stack. This specification covers motors, gearheads, drives, linear modules, mounting kits, clamps, braking resistors and motor cables. Frames, the take-off head, the trim platen, guarding, pneumatic valves, breakers and panel wiring are ours. Vendors were agreed in September: Kessling for servo, Ardenne for gearheads, Torvane for modules.

#### 2. Axes

(picture)

Figure 1. Arrangement, side view. Dimensions in mm. The C gearhead bolts to our own trim table casting and the platen runs on its own bearing.

| **Axis** | **What it does**                                                                     | **Travel needed**              |
|----------|--------------------------------------------------------------------------------------|--------------------------------|
| X        | Carries the Z axis and head between press P, trim T and stack S. Horizontal.         | 1,340 mm (780 + 560)           |
| Z        | Raises and lowers the take-off head. Vertical.                                       | 110 mm at P, up to 150 mm at S |
| C        | Turns the trim platen against the knife.                                             | Continuous                     |
| S        | Lowers the stack as it grows, and lowers and raises it for a stack change. Vertical. | 420 mm                         |

#### 3. Motion

**3.1** Cycle times, press windows and the move chart are in B-line_formats_and_move_chart.xlsx. The window is the time from "press open" to "head at T". The puck loader cannot start until it ends. The window for each format shall be met.

**3.2** The chart was laid out from the swing-arm timings. Windows, settle and vacuum times in the chart are fixed. Individual move times inside the window may be changed.

**3.3** All point-to-point moves use the Line A motion block: trapezoidal velocity with equal thirds of the time for acceleration, constant speed and deceleration. So peak acceleration = 4.5 · d / t², and peak speed = 1.5 · d / t.

**3.4** X shall not move unless Z is fully up. Flash hangs down when hot and catches on the mold ring.

**3.5** The X modules shall have at least 50 mm of overtravel at each end, Z and S at least 15 mm.

**3.6** C: bring the platen from rest to 120 rpm in 0.25 s, cut for 1.75 turns, stop. Worst case is the 12-inch disc, cutting at 302 mm diameter, with 95 N tangential knife force and 1.2 N·m bearing and seal drag. Platen and chuck inertia 0.048 kg·m² about the axis. Trim time in the chart is 3.0 s including the knife moving in and out.

**3.7** S: index down one disc (2.0 mm) or one disc and plate (5.0 mm) in 0.4 s in each cycle and hold position to ±0.2 mm in between. For a stack change, lower the full stack 420 mm in 6.0 s and raise the empty platform in 4.0 s. A full stack is 100 discs with 21 cooling plates, for every 12-inch format.

**3.8** After a power cut, no axis shall need a homing move. The head may be inside the press.

**3.9** Z and S shall not fall when power or drive enable is lost.

#### 4. Disc handling limits

From the March vacuum-cup trials. Above these the disc creeps on the cups, or comes off flat and dishes in the stack.

| **Format**     | **X acceleration with disc, max** | **Z acceleration, max (with or without disc)** |
|----------------|-----------------------------------|------------------------------------------------|
| 12-inch, 140 g | 6.5 m/s²                          | 5.0 m/s²                                       |
| 12-inch, 180 g | 5.5 m/s²                          | 5.0 m/s²                                       |
| 10-inch        | 8.0 m/s²                          | 5.0 m/s²                                       |
| 7-inch         | 10.0 m/s²                         | 5.0 m/s²                                       |

With no disc on the head, X is limited only by the module and the motor. The Z limit is set by the cup bellows, so it applies at all times.

#### 5. Sizing rules

**5.1** Peak motor torque available at the speed where it is needed shall be at least 1.2 times the torque required.

**5.2** RMS torque over the cycle, or steady torque where the axis holds a load, shall not exceed 80 % of the continuous torque available.

**5.3** Manufacturers' limits on load inertia ratio, speed, force, moment and gearhead torque shall be respected.

**5.4** The rules apply under the conditions recorded in the site survey, not only at catalog conditions.

**5.5** Use masses and centers of gravity from U104_mass_properties.xlsx and add the selected Z module, motor, mounting kit and carriage. Add 20 N to the X module friction for hoses and cable carrier, and 10 N to the Z module friction.

#### 6. Electrical

**6.1** Drives shall connect to the Line B PLCs over EtherNet/IP.

**6.2** Drives should fit the space freed in the existing panels. A second enclosure would need floor space we do not have on the operator side.

**6.3** Supply shall come from the existing spare breaker in each panel.

#### 7. Purchasing and spares

**7.1** Parts shall be on our dock by Monday, January 4, 2027, for installation in the January 11 to 22 shutdown. The next shutdown is in July.

**7.2** The purchase order will be placed on Monday, November 23, 2026.

**7.3** Order one spare of each motor part number, each drive part number, and one set of any cable that flexes.

**7.4** There should be no more than three motor part numbers on the unloader. Fewer is better.

**7.5** Approved amount for the parts in this specification, with spares, before tax and freight: \$79,000.

#### 8. If everything cannot be met

Order of importance: safety of people; disc handling limits; 12-inch windows; the January shutdown; the other windows; panel space; number of part numbers; cost. Any requirement not met needs to come back to Engineering with the size of the shortfall and what it costs us.

#### Revision history

| **Rev** | **Date**     | **Change**                                                            | **By**   |
|---------|--------------|-----------------------------------------------------------------------|----------|
| A       | Sep 14, 2026 | First issue                                                           | R. White |
| B       | Oct 12, 2026 | Section 4 added from cup trials. Trim force raised from 70 N to 95 N. | R. White |
| C       | Nov 9, 2026  | Sections 7 and 8 added. Stack height 420 mm.                          | R. White |

## Kessling\_KSM-KSD\_catalog\_extract.pdf

[Open the file](inputs/Kessling_KSM-KSD_catalog_extract.pdf) · PDF, 172 KB

```
--- page 1 of 4 ---
KESSLING MOTION   |   KSM / KSD servo system
Catalog KM-210 extract, 06/2026. Subject to change.
Page 1
KSM series rotary servo motors
Brushless AC servo motors, 3000 rpm rated, for use with KSD drives. Class F insulation (155 °C). IP65 including shaft seal. Plain
shaft, 24-bit encoder.
Unit
KSM-02
KSM-04
KSM-08
KSM-10
KSM-15
Rated output
200 W
400 W
750 W
1.0 kW
1.5 kW
Flange (frame)
mm
60
60
80
80
100
Rated torque *
N·m
0.64
1.27
2.39
3.18
4.77
Peak torque *
N·m
1.91
3.82
7.16
9.55
14.30
Rated / maximum speed *
rpm
3000 / 6000
3000 / 6000
3000 / 6000
3000 / 6000
3000 / 6000
Peak torque at 6000 rpm *
N·m
0.45
0.85
1.40
2.10
3.40
Continuous torque at 6000 rpm *
N·m
0.40
0.75
1.25
1.80
2.90
Rated current
A rms
1.5
2.3
4.1
5.5
8.2
Peak current
A rms
4.7
7.2
12.8
17.1
25.5
Voltage constant (line-line)
V rms/krpm
26
34
35
35
35
Winding resistance (line-line)
ohm
9.4
4.6
1.55
0.98
0.58
Rotor inertia
10-4 kg·m²
0.26
0.42
1.30
2.30
4.10
  added by brake
10-4 kg·m²
0.03
0.03
0.20
0.20
0.50
Allowable load inertia ratio
x rotor
15
15
10
10
10
Mass
kg
0.9
1.3
2.4
3.3
4.9
  added by brake
kg
0.4
0.5
0.8
0.8
1.5
Brake static holding torque
N·m
1.5
1.5
3.2
3.2
6.5
Brake engage / release time
ms
35 / 25
35 / 25
50 / 80
50 / 80
60 / 100
Brake current at 24 VDC
A
0.3
0.3
0.42
0.42
0.55
* Values at 230 VAC 3-phase drive input, 40 °C ambient, motor mounted on the aluminum plate shown with the curves. Load inertia ratio is load inertia seen
at the motor shaft, including gearhead and coupling, divided by motor rotor inertia. Brake mechanical life 2 million operations at standstill.

--- page 2 of 4 ---
KESSLING MOTION   |   KSM / KSD servo system
Catalog KM-210 extract, 06/2026. Subject to change.
Page 2
Speed-torque curves
Lines are straight between the points tabulated on page 1: peak torque is flat to 3000 rpm and falls to the 6000 rpm value; continuous torque likewise.
Motor order code
Example
Size
Encoder
Brake
KSM-04-M-B
02, 04, 08, 10, 15
I = incremental, single turn; M = multi-turn
absolute, battery backed
blank = none; B = spring-applied holding
brake, 24 VDC

--- page 3 of 4 ---
KESSLING MOTION   |   KSM / KSD servo system
Catalog KM-210 extract, 06/2026. Subject to change.
Page 3
KSD series servo drives
Panel mounting, book style. Input 200 to 240 VAC, +10 / -15 %, 50/60 Hz. 3-phase input required above 400 W.
KSD-04
KSD-10
KSD-15
KSD-2X04
Motors
KSM-02, KSM-04
KSM-08, KSM-10
KSM-15
two of KSM-02 / KSM-04
Input current at rated output,
3-phase
2.8 A
6.9 A
10.3 A
5.3 A
Width x height x depth, mm
50 x 168 x 150
75 x 168 x 180
90 x 200 x 190
70 x 168 x 180
Loss at rated output / idle
24 W / 9 W
52 W / 13 W
74 W / 15 W
46 W / 14 W
Energy absorbed by DC link at 208
to 230 V input
18 J
32 J
44 J
36 J
Built-in braking resistor
none
20 W continuous
30 W continuous
20 W continuous
Minimum external resistor
40 ohm
20 ohm
15 ohm
25 ohm
Safe torque off (STO)
dual channel, SIL 3 / PL
e
dual channel, SIL 3 / PL
e
dual channel, SIL 3 / PL
e
dual channel, SIL 3 / PL e.
One STO input, acts on both
axes
Holding brake output
1, with adjustable delay
1, with adjustable delay
1, with adjustable delay
2, with adjustable delay
Mount upright. Leave 10 mm clear on both sides of every unit (10 mm between neighbors is enough) and 60 mm above and below. Operating temperature 0
to 50 °C; reduce output current 2 % per °C from 50 to 60 °C. In the KSD-2X04 both axes share one DC link, so energy returned by one axis is available to the
other.
The drive reports a DC-link overvoltage fault and drops torque if returned energy exceeds what the link and resistor can absorb.
Suffix
Network
-E
EtherNet/IP
-C
EtherCAT
External braking resistors
Part
Continuous
Resistance
Pulse, 1 s
Body, mm
RR-060-47
60 W
47 ohm
1.8 kW
165 x 40 x 30
RR-120-27
120 W
27 ohm
3.6 kW
215 x 60 x 30
RR-250-27
250 W
27 ohm
7.0 kW
335 x 60 x 30
Surface reaches 200 °C at continuous rating. 0.5 m leads, extendable to 3 m.

--- page 4 of 4 ---
KESSLING MOTION   |   KSM / KSD servo system
Catalog KM-210 extract, 06/2026. Subject to change.
Page 4
Cables
Code
Meaning
KSC-P6 / KSC-P8
Motor power, 60 frame / 80 and 100 frame
KSC-B6 / KSC-B8
Motor power with brake conductors, 60 frame / 80 and 100 frame
KSC-E
Encoder, all motors, battery holder fitted
-S-
Fixed installation. Minimum bend radius 5 x diameter
-F-
Continuous flex, 10 million cycles at 7.5 x diameter, up to 20 m/s² and 4 m/s
-05, -10
Length in metres. Other lengths to order, 8 weeks
One power (or power and brake) cable and one encoder cable per motor. Same cables for single and dual drives.
Commissioning notes
Stop category: STO removes motor torque at once. Where a controlled stop is wanted, program a ramp and then STO. The brake
output can be set to engage 0 to 500 ms before torque is removed.
Multi-turn encoders keep position without supply for the life of the battery (about 3 years).
```

## LP-3B\_log\_2026-08.csv

[Open the file](inputs/LP-3B_log_2026-08.csv) · CSV table, 112 KB

| time | V\_AB\_avg | V\_BC\_avg | V\_CA\_avg | V\_min\_LL\_200ms | T\_arm\_park\_C | T\_stack\_area\_C | T\_inside\_CP9\_C |
|---|---|---|---|---|---|---|---|
| 2026-08-10 00:00 | 209.6 | 208.7 | 209.4 | 208.1 | 33.0 | 31.0 | 32.5 |
| 2026-08-10 00:10 | 209.5 | 208.3 | 209.0 | 207.8 | 33.0 | 31.3 | 32.8 |
| 2026-08-10 00:20 | 209.7 | 208.5 | 209.2 | 207.8 | 33.0 | 30.8 | 32.7 |
| 2026-08-10 00:30 | 209.5 | 208.2 | 208.7 | 207.6 | 33.5 | 31.2 | 33.5 |
| 2026-08-10 00:40 | 210.0 | 208.8 | 209.2 | 208.3 | 32.6 | 31.3 | 33.1 |
| 2026-08-10 00:50 | 210.0 | 207.9 | 208.9 | 207.0 | 32.3 | 31.4 | 33.3 |
| 2026-08-10 01:00 | 209.4 | 207.6 | 208.4 | 206.7 | 33.1 | 30.9 | 33.0 |
| 2026-08-10 01:10 | 209.4 | 208.5 | 209.2 | 207.7 | 33.2 | 30.9 | 33.1 |
| 2026-08-10 01:20 | 209.4 | 207.8 | 208.9 | 206.8 | 32.4 | 30.9 | 32.6 |
| 2026-08-10 01:30 | 209.3 | 207.7 | 208.9 | 207.2 | 33.1 | 30.6 | 32.8 |
| 2026-08-10 01:40 | 209.5 | 208.3 | 208.9 | 207.6 | 33.0 | 30.9 | 33.1 |
| 2026-08-10 01:50 | 209.7 | 208.5 | 209.2 | 207.5 | 33.1 | 30.7 | 33.4 |
| 2026-08-10 02:00 | 209.8 | 209.0 | 210.2 | 208.1 | 32.8 | 31.1 | 32.9 |
| 2026-08-10 02:10 | 209.2 | 207.8 | 208.5 | 207.0 | 32.9 | 31.4 | 33.0 |
| 2026-08-10 02:20 | 208.6 | 207.7 | 207.9 | 207.2 | 33.6 | 31.2 | 32.8 |
| 2026-08-10 02:30 | 209.7 | 208.6 | 209.4 | 208.3 | 32.6 | 31.1 | 33.1 |
| 2026-08-10 02:40 | 209.2 | 208.7 | 209.2 | 207.6 | 33.4 | 30.5 | 33.0 |
| 2026-08-10 02:50 | 209.6 | 208.1 | 209.3 | 207.0 | 32.9 | 31.1 | 33.2 |
| 2026-08-10 03:00 | 209.5 | 208.0 | 208.8 | 207.3 | 33.0 | 30.9 | 33.5 |
| 2026-08-10 03:10 | 209.2 | 207.9 | 208.8 | 207.0 | 32.8 | 31.5 | 33.5 |
| 2026-08-10 03:20 | 209.1 | 208.1 | 208.4 | 207.2 | 32.8 | 31.0 | 33.1 |
| 2026-08-10 03:30 | 209.4 | 208.0 | 208.3 | 207.5 | 33.5 | 30.4 | 33.4 |
| 2026-08-10 03:40 | 209.1 | 208.3 | 208.4 | 207.5 | 33.2 | 30.9 | 32.8 |
| 2026-08-10 03:50 | 208.3 | 207.6 | 208.4 | 206.6 | 32.6 | 30.5 | 33.0 |
| 2026-08-10 04:00 | 210.0 | 208.3 | 209.1 | 207.6 | 32.9 | 31.0 | 33.1 |
| 2026-08-10 04:10 | 209.8 | 208.6 | 209.4 | 208.0 | 32.7 | 30.8 | 33.5 |
| 2026-08-10 04:20 | 209.3 | 208.2 | 208.8 | 207.8 | 33.2 | 31.0 | 33.2 |
| 2026-08-10 04:30 | 209.2 | 208.3 | 209.2 | 207.6 | 32.9 | 30.8 | 33.4 |
| 2026-08-10 04:40 | 208.8 | 207.6 | 208.8 | 206.8 | 33.5 | 31.0 | 33.4 |
| 2026-08-10 04:50 | 208.8 | 207.7 | 208.7 | 207.2 | 32.9 | 30.7 | 32.7 |
| 2026-08-10 05:00 | 203.7 | 202.4 | 203.4 | 199.2 | 43.2 | 39.2 | 41.3 |
| 2026-08-10 05:10 | 203.7 | 202.9 | 203.0 | 199.5 | 43.3 | 39.6 | 41.0 |
| 2026-08-10 05:20 | 203.5 | 202.0 | 202.9 | 197.4 | 43.4 | 39.8 | 41.1 |
| 2026-08-10 05:30 | 202.5 | 201.7 | 202.4 | 199.3 | 43.6 | 40.0 | 41.3 |
| 2026-08-10 05:40 | 203.1 | 202.0 | 203.0 | 199.7 | 43.9 | 40.0 | 41.0 |
| 2026-08-10 05:50 | 202.0 | 200.9 | 201.7 | 197.5 | 43.1 | 39.9 | 40.9 |
| 2026-08-10 06:00 | 203.0 | 202.0 | 203.0 | 199.2 | 43.5 | 39.8 | 41.4 |
| 2026-08-10 06:10 | 202.9 | 202.0 | 203.0 | 198.4 | 43.0 | 39.3 | 40.7 |
| 2026-08-10 06:20 | 203.5 | 202.4 | 202.9 | 198.0 | 43.3 | 39.6 | 41.1 |
| 2026-08-10 06:30 | 203.5 | 202.5 | 203.0 | 199.3 | 43.8 | 40.4 | 40.8 |
| 2026-08-10 06:40 | 202.7 | 201.9 | 202.3 | 198.0 | 43.6 | 39.8 | 41.1 |
| 2026-08-10 06:50 | 203.0 | 202.2 | 202.5 | 199.8 | 43.0 | 39.5 | 40.8 |
| 2026-08-10 07:00 | 202.9 | 201.8 | 202.2 | 198.4 | 43.0 | 39.6 | 41.2 |
| 2026-08-10 07:10 | 202.4 | 201.7 | 202.6 | 198.2 | 43.7 | 39.4 | 40.5 |
| 2026-08-10 07:20 | 203.4 | 202.6 | 203.1 | 199.1 | 42.9 | 39.4 | 41.2 |
| 2026-08-10 07:30 | 202.2 | 200.9 | 202.0 | 198.0 | 43.8 | 39.9 | 40.7 |
| 2026-08-10 07:40 | 203.0 | 201.9 | 203.0 | 199.2 | 43.9 | 39.5 | 40.8 |
| 2026-08-10 07:50 | 202.6 | 202.0 | 202.9 | 198.1 | 43.2 | 40.0 | 40.6 |
| 2026-08-10 08:00 | 202.8 | 201.7 | 202.4 | 198.9 | 43.1 | 40.1 | 41.0 |
| 2026-08-10 08:10 | 204.2 | 202.8 | 203.3 | 199.3 | 43.3 | 39.9 | 41.2 |
| 2026-08-10 08:20 | 203.9 | 202.7 | 203.4 | 199.4 | 44.2 | 40.2 | 41.4 |
| 2026-08-10 08:30 | 203.1 | 202.5 | 202.7 | 200.1 | 43.9 | 40.1 | 41.6 |
| 2026-08-10 08:40 | 203.1 | 202.1 | 202.7 | 199.4 | 44.6 | 40.5 | 41.7 |
| 2026-08-10 08:50 | 203.0 | 201.6 | 202.5 | 198.0 | 44.5 | 41.4 | 42.0 |
| 2026-08-10 09:00 | 202.7 | 201.7 | 202.0 | 198.8 | 45.0 | 40.8 | 42.3 |
| 2026-08-10 09:10 | 203.4 | 202.5 | 202.7 | 200.2 | 45.5 | 41.6 | 43.1 |
| 2026-08-10 09:20 | 202.1 | 200.3 | 201.4 | 196.3 | 45.5 | 41.3 | 42.7 |
| 2026-08-10 09:30 | 202.3 | 201.6 | 202.2 | 198.4 | 46.1 | 41.7 | 43.1 |
| 2026-08-10 09:40 | 203.0 | 201.4 | 201.9 | 199.0 | 46.0 | 41.9 | 43.6 |

… (1,957 more rows in the original file)

## Requisition\_form.xlsx

[Open the file](inputs/Requisition_form.xlsx) · Excel workbook, 7 KB

**Sheet: Requisition**

| Fessler Record Pressing Company |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Purchase requisition |   |   |   |   |   |   |   |   |   |   |
| Project: | FS-0417 servo unloaders, presses 7 to 12 |   | Requested by: |   |   |   | Date: |   |   |   |
| Line | Part number | Description | Vendor | Axis / use | Qty per press | Spares | Total qty | Unit price, USD | Extended, USD | Expected on dock |
| 1 |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | TOTAL |   |   |

**Sheet: How to fill in**

- How to fill in
- One line per part number. If a part is used on two axes, add it up on one line.
- Use the part numbers exactly as quoted.
- Parts we already own go on their own line at \$0.00 with "stores" as vendor.
- Expected on dock: "stock" or the date.

## Site\_survey\_CP-7\_to\_CP-12.pdf

[Open the file](inputs/Site_survey_CP-7_to_CP-12.pdf) · PDF, 74 KB

```
--- page 1 of 2 ---
FESSLER RECORD PRESSING COMPANY   |   Site survey
Plant Electrical, 10/30/2026
Page 1
Press unloader retrofit, presses 7 to 12: what is there today
Walked 10/27 to 10/29/2026. Bryan Lee, plant electrical. For Rosemary White, cc Hiroshi Bennett.
1. Supply
All six panels (CP-7 to CP-12) are fed from LP-3B, 208Y/120 V, 3-phase. Each panel has a spare 3-pole 20 A breaker, #12 copper
already pulled to a terminal strip. Nothing else will fit on LP-3B without a service upgrade.
The logger was on LP-3B from August 10 to 23, all six presses and both extruders running. File: LP-3B_log_2026-08.csv. The utility
recloser operated early on Sunday August 16. The plant was down at the time.
2. Panel space
With the old valve bank out, the clear width is 240 mm, between the left wireway and the PLC rack. One row only. The PLC is
EtherNet/IP. The 24 V supply has 2.5 A to spare. The filter fan stays.

--- page 2 of 2 ---
FESSLER RECORD PRESSING COMPANY   |   Site survey
Plant Electrical, 10/30/2026
Page 2
3. Temperatures (from the same log, highest 10-minute values)
Where
Highest
Notes
Arm park, at Z motor height
51 °C
Beside the open platens. Presses 9 and 10 the hottest.
Trim and stack area
46 °C
C and S motors will sit here
Inside CP-9
47 °C
Filter fan on, valve bank still in
4. Cable routes
Measured with a rope from the clear space in the panel to where each motor will sit, with slack and drops included. All six presses are
within 0.2 m of these.
Motor
Route
Length, m
X
Tray, fixed at end of beam. Does not move.
4.3
Z
Tray to middle of beam 4.1 m, then cable carrier along X to the Z motor 3.4 m
7.5
C
Under-floor trunking. Does not move.
3.6
S
Under-floor trunking, around the pit. Does not move.
5.7
5. Air
6.1 bar at each press, filtered. Drops to about 5.6 bar when all the cylinders on presses 1 to 6 fire together. Drop valves and tubing are
on the shelf.
6. Mechanical
Existing beam lugs line up with an 80 or 110 size module. Pit under the stack station is 560 mm deep below the platform at its lowest,
clean except for flash. Floor anchors are good.
7. Not in the survey
Breakers, contactors, terminals and wire for the new drives: I will draw those from panel stock once I know the drives.
```

## Stack\_change\_Grace\_Freeman\_2026-11-05.eml

[Open the file](inputs/Stack_change_Grace_Freeman_2026-11-05.eml) · email, 2 KB

```
From: Grace Freeman <gfreeman@fesslerpressing.com>
To: Rosemary White <rwhite@fesslerpressing.com>
Cc: Hiroshi Bennett <hbennett@fesslerpressing.com>, Earl Kealoha <ekealoha@fesslerpressing.com>
Date: Thu, 05 Nov 2026 09:38:12 -0600
Subject: New unloaders: how stack changes really go

Hi Rosemary,

Thank you for asking me in early on this one. Earl and I stood at Line A for two stack changes on Tuesday, and here is what I saw.

The operator opens the stack door while the press keeps running. Earl is firm about that: the arm, the trim table and the press all carry on behind the inner guard, with discs parked on the buffer spindle for the two or three minutes it takes. If we make people stop the press for every stack they will find a way round it. So on the new machines only the stack elevator should be dead when that door is open.

With the door open they hook up the hoist. Nearly every time, before lifting, they also reach in under the platform to pull out the flash that has dropped into the pit. The whole stack is still on the platform at that point, plates and all. I watched Earl do it with his arm in to the shoulder. We have talked about a rake. I will keep at it, but I am not going to count on it.

What I need from the design is simple to say. With the door open that platform must not come down on somebody, and that has to stay true if any one part gives out. I would like to see in your write-up what is holding it up.

Everything else is inside the fixed guard, with a key exchange to get in, and nobody is in there with the machine live.

The door switch and the safety relay are in the guarding package, so no need to pick those.

Warmly,
Grace

Grace Freeman
Environment, Health and Safety
Fessler Record Pressing Company
```

## Stores\_on\_hand\_2026-11-09.csv

[Open the file](inputs/Stores_on_hand_2026-11-09.csv) · CSV table, 2 KB

| stock\_no | part\_number | description | on\_hand | bin | last\_movement | unit\_cost\_usd | note |
|---|---|---|---|---|---|---|---|
| E-0877 | PSU-24-10 | Power supply 24 VDC 10 A DIN | 2 | B2-11 | 2026-06-02 | 141 |   |
| E-0891 | CB-3P-20 | Breaker 3P 20 A | 5 | B2-07 | 2026-08-19 | 88 |   |
| E-0892 | CB-3P-15 | Breaker 3P 15 A | 3 | B2-07 | 2026-01-27 | 88 |   |
| E-0904 | CT-09-24 | Contactor 9 A, 24 V coil | 7 | B2-08 | 2026-09-30 | 36 |   |
| E-0911 | SR-PNOZ-type | Safety relay, 2 channel, 24 V | 3 | B2-09 | 2026-03-11 | 212 |   |
| E-0915 | DS-RF-NC | Guard switch, coded RF | 4 | B2-09 | 2026-07-08 | 164 |   |
| E-0930 | TB-2.5 | Terminal block 2.5 mm² | 340 | B2-01 | 2026-10-02 | 0.62 |   |
| E-0931 | TB-PE | Terminal block ground | 85 | B2-01 | 2026-10-02 | 1.4 |   |
| E-0977 | PX-M12-PNP | Proximity switch M12 PNP NO | 23 | B2-10 | 2026-10-30 | 27 |   |
| E-0981 | ENC-TTL-1024 | Encoder 1024 TTL, hollow shaft | 1 | B3-01 | 2023-09-06 | 255 | Old cutter |
| E-0990 | VFD-2HP-208 | VFD 2 hp 208 V | 1 | B3-04 | 2025-07-15 | 338 | Granulator spare |
| E-1120 | KSM-08-M | Servo motor 750 W, absolute, new in box | 6 | B4-02 | 2024-05-14 | 471 | Label cutter project, canceled |
| E-1121 | PLA-090-07 | Gearhead 90 frame 7:1, new in box | 6 | B4-02 | 2024-05-14 | 438 | Label cutter project, canceled |
| E-1122 | KSC-P8-S-03 | Motor power cable 80 frame 3 m | 6 | B4-03 | 2024-05-14 | 44 | Label cutter project, canceled |
| E-1123 | KSC-E-S-03 | Encoder cable 3 m | 6 | B4-03 | 2024-05-14 | 43 | Label cutter project, canceled |
| M-0405 | KNF-TRM-R | Trim knife, right | 14 | D2-01 | 2026-10-31 | 48 |   |
| M-0410 | CPL-12-ST | Cooling plate 12 in, steel | 160 | D2-06 | 2026-09-03 | 19 |   |
| M-0418 | BRG-6208 | Bearing 6208-2RS | 12 | D1-03 | 2026-05-22 | 14 |   |
| M-0422 | BELT-5M-900 | Timing belt HTD 5M-900 | 6 | D1-05 | 2025-11-17 | 21 |   |
| M-0437 | STM-SEAL-12 | Mold steam seal, 12 in | 36 | D2-09 | 2026-10-26 | 11.8 |   |
| M-0440 | HTR-EXT-1K | Extruder heater band 1 kW | 10 | D3-02 | 2026-10-08 | 67 |   |
| M-0452 | SPN-STK-12 | Stack spindle, 12 in | 9 | D2-07 | 2026-02-19 | 38 |   |
| P-0210 | CYL-63-320 | Cylinder 63 x 320, swing arm | 4 | C1-04 | 2026-09-12 | 186 | Line B arms |
| P-0211 | CYL-40-120 | Cylinder 40 x 120, swing arm lift | 5 | C1-04 | 2026-10-20 | 118 | Line B arms |
| P-0214 | RK-63 | Seal kit, 63 bore | 11 | C1-05 | 2026-10-20 | 22.5 |   |
| P-0230 | VLV-52-24 | Valve 5/2, 24 V | 9 | C1-07 | 2026-08-28 | 71 |   |
| P-0231 | VLV-32-24 | Valve 3/2 NC, 24 V | 8 | C1-07 | 2026-04-03 | 58 | Drop valves |
| P-0244 | VAC-GEN-20 | Vacuum generator | 3 | C1-09 | 2026-06-25 | 94 |   |
| P-0251 | CUP-38-SI | Vacuum cup 38 mm silicone, 1.5 bellows | 62 | C1-09 | 2026-10-29 | 6.4 |   |
| P-0260 | TUBE-8 | Tubing 8 mm, per ft | 410 | C1-12 | 2026-10-14 | 0.35 |   |

## Torvane\_linear\_modules.pdf

[Open the file](inputs/Torvane_linear_modules.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TORVANE LINEAR   |   LB and LS modules
Product data TL-LM-26, English, rev C.
Page 1
LB belt-driven modules
Toothed-belt axis with profiled rail. The table is for one carriage.
Unit
LB-65
LB-80
LB-110
Travel per pulley revolution
mm
150
200
280
Maximum belt force
N
450
1050
2600
Maximum speed
m/s
3.0
3.0
5.0
Maximum acceleration
m/s²
15
15
15
Idle friction force
N
22
40
75
Carriage mass
kg
1.4
2.6
5.9
Belt and pulleys, as equivalent moving mass, 1500 mm stroke
kg
1.2
2.1
5.8
Roll moment Mx
N·m
45
180
480
Pitch moment My
N·m
130
420
1150
Yaw moment Mz
N·m
130
420
1150
Repeatability
mm
± 0.05
± 0.05
± 0.05
Where moments act together: Mx/Mx,max + My/My,max + Mz/Mz,max must not exceed 1. Mx acts about the direction of travel. Pulley radius = travel per
revolution / 2π. Belt force must cover acceleration, friction and process force. Strokes in 50 mm steps; allow at least 50 mm overtravel at each end.
LB-80 is driven through a PLA-090 gearhead with kit GK-80-090; LB-110 through PLA-090 (GK-110-090) or PLA-115 (GK-110-115). LB-65 is driven through
PLA-060 (GK-65-060).
LS ball-screw modules
Unit
LS-65
LS-80
LS-110
Leads available
mm
5, 10
5, 10, 20
5, 10, 25
Screw diameter
mm
12
16
25
Maximum axial load
N
700
1900
4200
Dynamic load rating of screw (5 / 10 mm lead)
kN
3.8 / 2.5
9.3 / 7.2
15.9 / 14.4
Maximum screw speed, stroke up to 300 / 500 / 800 mm
rpm
4000 / 3000 / 1400
4500 / 3600 / 1900
3500 / 3000 / 2300
Screw efficiency
0.9
0.9
0.9
Friction force incl. seals
N
12
15
20
Carriage mass
kg
0.5
0.9
3.1
Complete module mass, 200 mm stroke
kg
4.3
7.4
13.8
add per 100 mm stroke
kg
0.5
0.75
1.25
Screw inertia, zero stroke
10-4 kg·m²
0.03
0.07
0.35
add per 100 mm stroke
10-4 kg·m²
0.02
0.05
0.3
Roll moment Mx
N·m
22
75
310
Pitch moment My
N·m
60
190
640
Yaw moment Mz
N·m
60
190
640
Combined moments as for LB. Complete module mass includes the carriage. Allow at least 15 mm overtravel at each end. Order code LS-size-lead-stroke.

--- page 2 of 2 ---
TORVANE LINEAR   |   LB and LS modules
Product data TL-LM-26, English, rev C.
Page 2
Motor mounting kits for LS modules
Kit
Module
Motor frame
Coupling inertia, 10-4 kg·m²
Mass, kg
MK-65-060
LS-65
60
0.05
0.5
MK-80-060
LS-80
60
0.06
0.7
MK-80-080
LS-80
80
0.16
1.0
MK-110-060
LS-110
60
0.06
0.9
MK-110-080
LS-110
80
0.18
1.3
LC rail clamps
Spring-applied, air-released clamp acting directly on the guide rail of an LS module. Mounts on the carriage, one per carriage. Clamps
on loss of air. With position switch (clamped / released).
Unit
LC-20
LC-25
Fits
LS-80
LS-110
Holding force, rail lightly oiled
N
700
1500
Release pressure
bar
4.5 to 8
4.5 to 8
Time to clamp
ms
60
70
Life, static clamping
cycles
1 million
1 million
B10d, static clamping
cycles
2 million
2 million
Mass, moves with carriage
kg
1.0
1.6
LC clamps are not available for LS-65 or LB modules. The clamp adds no length to LS-110 strokes of 300 mm and above.
Formulas
Screw torque, driving: T = F · p / (2π · η). Load inertia at the screw: J = m · (p / 2π)². F includes weight on vertical axes.
```

## U104\_mass\_properties.xlsx

[Open the file](inputs/U104_mass_properties.xlsx) · Excel workbook, 8 KB

**Sheet: Moving on X**

| Item | Description | Qty | Mass, kg | Moves with | Notes |
|---|---|---|---|---|---|
| U104-010 | X-Z bracket, steel weldment | 1 | 9.6 | X | Travels on X only |
| U104-014 | Vacuum generator, valves and manifold | 1 | 2.3 | X |   |
| U104-017 | Cable carrier, moving share | 1 | 1.9 | X |   |
| U104-018 | Chilled water hoses, filled, moving share | 1 | 1.4 | X |   |
| U104-101 | Take-off head H12, filled | 1 | 12.8 | X and Z | 12-inch formats |
| U104-102 | Take-off head H10, filled | 1 | 11.6 | X and Z | 10-inch |
| U104-103 | Take-off head H7, filled | 1 | 10.3 | X and Z | 7-inch |
|   | One head is fitted at a time. Not in the model yet: Z module, Z motor, mounting kit, X carriage, belt. Add once selected. |   |   |   |   |

**Sheet: Moving on S**

| Item | Description | Qty | Mass each, kg | Mass, kg | Notes |
|---|---|---|---|---|---|
| U104-201 | Stack platform with center spindle base | 1 | 13.5 | 13.5 |   |
| U104-204 | Guide bushes and lift bracket | 1 | 8.2 | 8.2 | Two fixed guide shafts take the overhung moment. The module sees axial load only. |
| U104-207 | Stack spindle, removable | 1 | 4.6 | 4.6 |   |
| U104-210 | Cooling plate, steel | 21 | 1.72 | 36.12 | One under the stack and one after every 5 discs |
|   | Discs: see format sheet. Not in the model yet: module carriage, clamp if used. |   |   |   |   |

**Sheet: Centers of gravity**

| Assembly | Reference | Along travel, mm | Sideways, mm | Below, mm | Notes |
|---|---|---|---|---|---|
| Everything carried by the X carriage, 12-inch head, Z up | X carriage face center | 0 | 165 | 210 | Estimated with a 7 kg Z module and 2 kg motor. Within 10 mm for any of the Z sizes. |
| Take-off head H12 on the Z carriage | Z carriage face center | 0 | 185 | 120 | Sideways means out from the Z rail face, across X |

## Vendor\_quotes\_2026-11-10.xlsx

[Open the file](inputs/Vendor_quotes_2026-11-10.xlsx) · Excel workbook, 9 KB

**Sheet: Quotes**

| Part number | Description | Vendor | Quote no. | Net unit price, USD | In stock now | Lead time if not in stock, weeks | Comment |
|---|---|---|---|---|---|---|---|
| KSM-02-M-B | Servo motor 200 W, absolute, holding brake | Kessling | KM-Q-26-11873 | 392 | 3 | 10 |   |
| KSM-04-M | Servo motor 400 W, absolute | Kessling | KM-Q-26-11873 | 366 | 22 | 10 |   |
| KSM-04-I | Servo motor 400 W, incremental | Kessling | KM-Q-26-11873 | 318 | 31 | 6 |   |
| KSM-04-M-B | Servo motor 400 W, absolute, holding brake | Kessling | KM-Q-26-11873 | 438 | 14 | 12 | Balance of any larger order follows at lead time |
| KSM-08-M | Servo motor 750 W, absolute | Kessling | KM-Q-26-11873 | 498 | 17 | 8 |   |
| KSM-08-M-B | Servo motor 750 W, absolute, holding brake | Kessling | KM-Q-26-11873 | 592 | 9 | 12 |   |
| KSM-10-M | Servo motor 1.0 kW, absolute | Kessling | KM-Q-26-11873 | 612 | 8 | 12 |   |
| KSM-10-I | Servo motor 1.0 kW, incremental | Kessling | KM-Q-26-11873 | 549 | 12 | 8 |   |
| KSM-10-M-B | Servo motor 1.0 kW, absolute, holding brake | Kessling | KM-Q-26-11873 | 706 | 0 | 14 |   |
| KSM-15-M | Servo motor 1.5 kW, absolute | Kessling | KM-Q-26-11873 | 845 | 5 | 12 |   |
| KSD-04-E | Servo drive 400 W, EtherNet/IP | Kessling | KM-Q-26-11873 | 528 | 26 | 6 |   |
| KSD-04-C | Servo drive 400 W, EtherCAT | Kessling | KM-Q-26-11873 | 497 | 40 | 6 |   |
| KSD-2X04-E | Dual-axis servo drive 2 x 400 W, EtherNet/IP | Kessling | KM-Q-26-11873 | 868 | 9 | 10 |   |
| KSD-10-E | Servo drive 1.0 kW, EtherNet/IP | Kessling | KM-Q-26-11873 | 742 | 16 | 6 |   |
| KSD-10-C | Servo drive 1.0 kW, EtherCAT | Kessling | KM-Q-26-11873 | 704 | 21 | 6 |   |
| KSD-15-E | Servo drive 1.5 kW, EtherNet/IP | Kessling | KM-Q-26-11873 | 985 | 7 | 8 |   |
| RR-060-47 | Braking resistor 60 W, 47 ohm | Kessling | KM-Q-26-11873 | 74 | 30 | 3 |   |
| RR-120-27 | Braking resistor 120 W, 27 ohm | Kessling | KM-Q-26-11873 | 112 | 18 | 3 |   |
| RR-250-27 | Braking resistor 250 W, 27 ohm | Kessling | KM-Q-26-11873 | 168 | 6 | 4 |   |
| KSC-P6-S-05 | Power cable, 60 frame, fixed, 5 m | Kessling | KM-Q-26-11873 | 46 | 60 | 3 |   |
| KSC-P6-S-10 | Power cable, 60 frame, fixed, 10 m | Kessling | KM-Q-26-11873 | 71 | 44 | 3 |   |
| KSC-P8-S-05 | Power cable, 80/100 frame, fixed, 5 m | Kessling | KM-Q-26-11873 | 58 | 38 | 3 |   |
| KSC-P8-S-10 | Power cable, 80/100 frame, fixed, 10 m | Kessling | KM-Q-26-11873 | 89 | 25 | 3 |   |
| KSC-B6-S-05 | Power + brake cable, 60 frame, fixed, 5 m | Kessling | KM-Q-26-11873 | 57 | 33 | 3 |   |
| KSC-B6-S-10 | Power + brake cable, 60 frame, fixed, 10 m | Kessling | KM-Q-26-11873 | 88 | 29 | 3 |   |
| KSC-B6-F-05 | Power + brake cable, 60 frame, flex, 5 m | Kessling | KM-Q-26-11873 | 98 | 12 | 4 |   |
| KSC-B6-F-10 | Power + brake cable, 60 frame, flex, 10 m | Kessling | KM-Q-26-11873 | 156 | 11 | 4 |   |
| KSC-E-S-05 | Encoder cable with battery, fixed, 5 m | Kessling | KM-Q-26-11873 | 52 | 70 | 3 |   |
| KSC-E-S-10 | Encoder cable with battery, fixed, 10 m | Kessling | KM-Q-26-11873 | 78 | 51 | 3 |   |
| KSC-E-F-05 | Encoder cable with battery, flex, 5 m | Kessling | KM-Q-26-11873 | 91 | 15 | 4 |   |
| KSC-E-F-10 | Encoder cable with battery, flex, 10 m | Kessling | KM-Q-26-11873 | 142 | 12 | 4 |   |
| PLA-060-05 | Planetary gearhead, 60 frame, 5:1 | Ardenne | AG44190 | 298 | 10 | 5 |   |
| PLA-060-07 | Planetary gearhead, 60 frame, 7:1 | Ardenne | AG44190 | 298 | 9 | 5 |   |
| PLA-060-10 | Planetary gearhead, 60 frame, 10:1 | Ardenne | AG44190 | 312 | 15 | 5 |   |
| PLA-090-04 | Planetary gearhead, 90 frame, 4:1 | Ardenne | AG44190 | 465 | 4 | 5 |   |
| PLA-090-05 | Planetary gearhead, 90 frame, 5:1 | Ardenne | AG44190 | 465 | 8 | 5 |   |
| PLA-090-07 | Planetary gearhead, 90 frame, 7:1 | Ardenne | AG44190 | 465 | 11 | 5 |   |
| PLA-090-10 | Planetary gearhead, 90 frame, 10:1 | Ardenne | AG44190 | 489 | 6 | 5 |   |
| LB-65-1500 | Belt module 65, 1500 mm stroke | Torvane | TL-260618-2 | 1640 | n/a | 4 | Made to order |
| LB-80-1500 | Belt module 80, 1500 mm stroke | Torvane | TL-260618-2 | 2180 | n/a | 4 | Made to order |
| LB-110-1500 | Belt module 110, 1500 mm stroke | Torvane | TL-260618-2 | 3275 | n/a | 10 | Made to order |
| LS-65-10-200 | Screw module 65, 10 mm lead, 200 mm stroke | Torvane | TL-260618-2 | 1080 | n/a | 4 | Made to order |
| LS-80-05-200 | Screw module 80, 5 mm lead, 200 mm stroke | Torvane | TL-260618-2 | 1395 | n/a | 4 | Made to order |
| LS-80-10-200 | Screw module 80, 10 mm lead, 200 mm stroke | Torvane | TL-260618-2 | 1395 | n/a | 4 | Made to order |
| LS-80-20-200 | Screw module 80, 20 mm lead, 200 mm stroke | Torvane | TL-260618-2 | 1445 | n/a | 4 | Made to order |
| LS-80-05-500 | Screw module 80, 5 mm lead, 500 mm stroke | Torvane | TL-260618-2 | 1620 | n/a | 4 | Made to order |
| LS-80-10-500 | Screw module 80, 10 mm lead, 500 mm stroke | Torvane | TL-260618-2 | 1620 | n/a | 4 | Made to order |
| LS-110-05-500 | Screw module 110, 5 mm lead, 500 mm stroke | Torvane | TL-260618-2 | 2240 | n/a | 5 | Made to order |
| LS-110-10-500 | Screw module 110, 10 mm lead, 500 mm stroke | Torvane | TL-260618-2 | 2240 | n/a | 5 | Made to order |
| LC-20 | Rail clamp, fits LS-80 | Torvane | TL-260618-2 | 468 | 6 | 4 |   |
| LC-25 | Rail clamp, fits LS-110 | Torvane | TL-260618-2 | 585 | 2 | 5 |   |
| GK-80-090 | Gearhead mounting kit, LB-80 to PLA-090 | Torvane | TL-260618-2 | 148 | n/a | 3 | Made to order |
| GK-110-090 | Gearhead mounting kit, LB-110 to PLA-090 | Torvane | TL-260618-2 | 182 | n/a | 4 | Made to order |
| MK-65-060 | Motor mount and coupling kit, LS-65 to 60 frame | Torvane | TL-260618-2 | 88 | n/a | 3 | Made to order |
| MK-80-060 | Motor mount and coupling kit, LS-80 to 60 frame | Torvane | TL-260618-2 | 96 | n/a | 3 | Made to order |
| MK-80-080 | Motor mount and coupling kit, LS-80 to 80 frame | Torvane | TL-260618-2 | 104 | n/a | 3 | Made to order |
| MK-110-060 | Motor mount and coupling kit, LS-110 to 60 frame | Torvane | TL-260618-2 | 118 | n/a | 3 | Made to order |
| MK-110-080 | Motor mount and coupling kit, LS-110 to 80 frame | Torvane | TL-260618-2 | 126 | n/a | 3 | Made to order |

**Sheet: Terms**

- Terms
- Quotes collected by Kevin Ramirez, November 10, 2026. Valid 30 days. Same terms from all three vendors.
- In-stock parts ship within 3 working days of the order. They can hold stock for us until November 24 and no longer.
- Lead times run from the order date to our dock, and include the vendors' holiday closures.
- No quantity breaks at these volumes. The prices are already net.
- Only the parts listed are quoted. Anything else has to be quoted again, allow a week.
- Tax exempt certificate on file. Freight quoted separately.
