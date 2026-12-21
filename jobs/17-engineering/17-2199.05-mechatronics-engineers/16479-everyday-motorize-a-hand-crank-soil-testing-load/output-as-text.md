# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 41-W-0107\_LF-10M\_wiring\_diagram\_RevA.pdf

[Open the file](output/41-W-0107_LF-10M_wiring_diagram_RevA.pdf) · PDF, 64 KB

```
INSIDE ENCLOSURE  EN-16128
41-0471. S1, S2 on the door, J1 in the side wall
ON THE MACHINE
J1  INLET
IN15-F, 15 A, EMC filter,
2-pole lighted switch
PE
L
N
120 VAC
60 Hz
12 A
W1 CS-515-14 cord,
NEMA 5-15P to C13
1
2
1
2
FU1 15 A
FU2 3 A
FB-CC2, class CC time delay
FU1 FCC-15T  FU2 FCC-03T
PS1
DP24-60
24 VDC 2.5 A
L
N
PE
-V
+V
KM1
CT18-24D
24 VDC coil,
built-in diode
3
1
4
2
MAIN
5
6
A1
A2
13
14
SEAL-IN
COIL
SON
S1  E-STOP
ES40-2NC
twist release
(door)
11
12
21
22
S2  DRIVE ON
PB22-GL24
green, momentary
(door)
13
14
X1
X2
G
DR1  DRIVE
HSD-075
Clear 50 mm above
and below, 10 mm
each side
TM1-L1
TM1-L2
TM1-PE screw 1
TM3-1  +24 V
TM3-2  0 V
CN1-6  COM+
CN1-7  SON
CN1-8  ARST (open)
CN1-9  ALM+
CN1-10  ALM-
CN1-1  PULS+
CN1-2  PULS-
CN1-3  SIGN+
CN1-4  SIGN-
CN1-5  SHLD
TM2-U
TM2-V
TM2-W
TM1-PE screw 2
CN2  encoder
CN1-11 to 15 not used
PE1
PE2
PE3
PE4
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
TS
LOT-P
20 to 24 spare
0 V BOND
BOX
DOOR
E1 FRAME
bracket bolt
A1
KTC-2 TEST CONSOLE
41-0500, on post arm
Firmware unchanged
1 +24 V
2 0 V
3 PE
1 
2 
3 
4 
1 UP LIMIT
2 DOWN LIMIT
3 E-STOP OK
4 DRIVE OK
5 FOOTSW. (open)
6 SPARE (open)
7 DCOM (open)
8 +24 V OUT
1 STEP+
2 STEP-
3 DIR+
4 DIR-
5 SHLD (open)
EXC+ 1
SEN+ 2
SIG+ 3
SIG- 4
SEN- 5
EXC- 6
SHLD 7
REF 1
WIPER 2
AGND 3
SHLD 4
TB1
TB6 RELAYS
TB4  24 V INPUTS
TB5 MOTION
TB2 LOAD CELL
TB3 DISPL.
K1 RUN ENABLE
K2 LOAD TRIP
W3
W2
11
12
LS1
LS-RP11
UP LIMIT, opens at 3.85 in
11
12
LS2
LS-RP11
DOWN LIMIT, opens at 0.15 in
W9
shield open
W4
W4 runs unbroken from console to drive, clear of 120 V and motor wiring
M1  MOTOR
HS-075 (no brake)
PG80-20-HS075
gearhead 20:1
U
V
W
PE
Encoder plug
W7
W8
HSC-3M cable set, 3 m, unbroken. W7 shield: clamp on DR1
Drives jack MJ5-24-U
through CJ095-H.
Platen UP = shaft CCW,
facing M1 shaft
LC1
LCS-10K
+ in tension
EXC+
SIG+
SIG-
EXC-
red
green
white
black
shield, this end only
W5
LP1
LP-25
5 k ohm
REF
brown
WIP
black
GND
blue
shield, this end only
W6
100
101
101
103
103
150
150
150
150
102
102
151
151
PE
PE
PE
PE
280
280
200
200
PE
PE
280
280
281
281
201
201
202
202
212
212
213
213
211
211
214
214
210
210
212
213
210
212
213
210
280
200
200
201
210
211
202
202
203
203
280
280
281
282
282
200
280
200
210
214
280
280
280
200
200
200
200
281
201
202
211
214
210
210
300
300
301
301
302
302
303
303
red
white
black
grn/yel
encoder
310
312
313
311
320
321
322
ELEMENTARY CONTROL DIAGRAM (same wires, shown by function)
200  +24 V
280  0 V
11
12
S1
E-stop
201
TB6-3
TB6-4
A1 K2
load trip*
202
13
14
S2
DRIVE ON
203
KM1
A1
A2
5
6
seal-in KM1
G
X1
X2
S2 lamp: drive power on
DR1 CN1-6  COM+ (200)
SON input
CN1-7282
14
13
KM1
aux
281
TB6-2
TB6-1
A1 K1
run enable
A1 TB4-8 (210)
* K2 is closed whenever the console is powered and healthy. It opens above 10,500 lbf, on a broken or shorted
  load cell circuit, or on loss of console power. Shown open here because everything is drawn unpowered.
S1 21-22 > 211 > TB4-3    LS1 11-12 > 212 > TB4-1    LS2 11-12 > 213 > TB4-2    DR1 ALM > 214 > TB4-4
CABLE LIST
No.
Type
Conductors
Runs
W1
CS-515-14 cord set, 8 ft
14 AWG 3-cond
Outlet to J1
W2
LOT-W power cable, plus single PE
18 AWG 2-cond; PE 14 AWG
TS to A1 TB1
W3
LOT-W control cable
20 AWG 12-cond, 9 used
TS to A1 TB4, TB6
W4
LOT-W shielded, twisted pairs
22 AWG 2-pair
A1 TB5 to DR1 CN1
W5
LC1 maker's cable, 10 ft
Shielded, colors as shown
LC1 to A1 TB2
W6
LP1 maker's cable, 6 ft
Shielded, colors as shown
LP1 to A1 TB3
W7
HSC-3M motor cable, 3 m
Maker's
DR1 TM2 to M1
W8
HSC-3M encoder cable, 3 m
Maker's
DR1 CN2 to M1
W9
LOT-W control cable
20 AWG 12-cond, 3 used
TS to LS1, LS2
WIRE SIZES AND COLORS (by wire number)
Wire
Circuit
Size
Color
100 to 103
120 VAC line
14 AWG
Black
150, 151
120 VAC neutral
14 AWG
White (drawn gray)
PE
Protective ground
14 AWG
Green/yellow
200 to 214
+24 VDC, switched 24 V
18 AWG; 20 in W3, W9
Blue
280 to 282
0 VDC, switched 0 V
18 AWG; 20 in W3
White/blue (drawn light)
NOTES
1. Drawn de-energized, E-stop released, limit switches clear. Lines that cross without a dot are not connected.
2. Before the first DRIVE ON, with the coupling open, set DR1: PA04 = 0, PA08 = 4000, PA09 = 1, PA13 = 64, PA14 = 64,
    PA17 = 1. The factory torque limit (300%) can overload the frame and the jack.
3. SON runs through KM1 13-14 as well as K1. When KM1 drops, the motor goes free at once and cannot keep pushing on
    the energy left in the drive. It also lets the load be backed off after a trip without a drive alarm.
4. Seal-in is on spare main pole 5-6 (0.18 A). The auxiliary contact 13-14 is kept for the small SON signal.
5. After a load trip: hold DOWN, press DRIVE ON, back the load off, then home again.
6. 0 VDC is bonded to ground at TS-1 / PE4 only. Do not fuse the neutral.
7. TS jumpers: 1 to 4, 5 to 8, 12-13, 14-15, 18-19. TS-20 to 24 are spare.
8. W4 to W8 run unbroken. Keep W4, W5, W6 out of the 120 V and motor duct, 4 in apart; cross at right angles.
9. Sleeve every core of W3 and W9 with its wire number at both ends. Cap the unused cores.
10. Open terminals: A1 TB4-5, TB4-6, TB4-7 (joined to TB1-2 inside), TB5-5; DR1 CN1-8, CN1-11 to 15.
11. LC1 output is negative in compression: set A1 P11 = INV. Do not swap the signal leads.
12. Wait 5 minutes after power-off before touching DR1 TM1 or TM2. KM1: no more than 20 closings an hour.
13. Mount the enclosure with its 16 in side vertical, or DR1 loses its 50 mm clearance.
14. Full-load inputs: DR1 10.2 A + PS1 1.3 A = 11.5 A at 120 VAC. 24 VDC load 1.34 A of 2.5 A.
KEARSLEY TESTING EQUIPMENT CO.
Flint, Michigan
LF-10M LOAD FRAME, MOTORIZED
WIRING DIAGRAM: 120 VAC, 12 A, 60 Hz, 1 PH
DWG NO.
41-W-0107
REV
A
DATE
08/18/26
SCALE
NONE
SHEET
1 OF 1
DRAWN BY
CHECKED
APPROVED
REV    DATE
DESCRIPTION
BY
A
08/18/26
First issue for review
SYMBOLS
NO contact
NC contact
Terminal
Joined
Cable
Shield
Ground
Dashed outlines: enclosure (left) and machine (right).  (door) = mounted on the enclosure door.
```

## LF-10M\_drive\_and\_electrical\_design.xlsx

[Open the file](output/LF-10M_drive_and_electrical_design.xlsx) · Excel workbook, 248 KB

**Sheet: Summary**

| LF-10M motor version: drive, sensor and electrical selection |   |   |   |
|---|---|---|---|
| Kearsley Testing Equipment Co.   Issued for the August 18, 2026 order. Companion drawing: 41-W-0107 Rev A, wiring diagram. All figures on this page are live from the other tabs. |   |   |   |
| Selection |   |   |   |
| Function | Part | Basis |   |
| Motor, gearhead, drive | HS-075, PG80-20-HS075, HSD-075 | Only combination in the quote that meets both tests on 120 V |   |
| Coupling | CJ095-H | 561 in-lb nominal |   |
| Load cell | LCS-10K with two STUD-34 | Replaces ring 40-0140 |   |
| Displacement sensor | LP-25 | Replaces dial 40-0146 in the same bracket |   |
| Travel limits | LS-RP11 x 2 | NC contacts at 0.15 and 3.85 in |   |
| Power and stop | DP24-60, CT18-24D, ES40-2NC, PB22-GL24, IN15-F | DS-07 sections 2 and 3 |   |
| Enclosure | EN-16128, 16 in side vertical | Drive depth and clearance |   |
| Requirement and result |   |   |   |
| Requirement | Result | Limit or need | Status |
| CBR: 0.05 in/min to 10,000 lbf | 381 in-lb continuous at the jack | 307.5 in-lb (1.5 x 205 measured) | PASS |
| Marshall: 2 in/min to 6,000 lbf | 381 in-lb at 2,560 motor rpm | 190.5 in-lb, 3,000 rpm maximum | PASS |
| Load: 1% of reading from 500 lbf | 0.90% at 500 lbf, errors added straight | 1.00% | PASS |
| Displacement: within 0.002 in | 0.0012 in | 0.0020 in | PASS |
| Ordinary 120 V outlet | 11.5 A nameplate total | 12 A (DS-07 2.1) | PASS |
| Stalled drive stays under proof load | 13,674 lbf at PA14 = 64% | 15,000 lbf | PASS |
| Restarts at rated load | 243.7 in-lb available | 234 in-lb highest breakaway | PASS |
| Running into a solid stop at 2 in/min | Not proven. Depends on frame stiffness | 15,000 lbf | TEST |
| Net parts cost increase | \$2,029.08 a frame | \$2,200 | PASS |
| Open points |   |   |   |
| Point | What is needed | Why it matters | Who |
| Solid stop at 2 in/min | Stall test on the first frame, or approval to set jog at 1.00 in/min | Rotor energy could carry the load past 15,000 lbf if the frame is stiff. Torque limit tab, section 3 | Tunde, Curtis |
| Gearhead pilot depth | Certified print from Saginaw Valley | Sets the bracket face position | Duane, Jerry |
| Jack shaft extension and hole depth | Measure one frame | The GA and the jack data sheet disagree on the 2.00 in, and 0.62 deep holes do not fit a 3/8 wall | Jerry |
| Homing offset | Ask how the console knows the DOWN switch is at 0.15 in | Soft limits could sit 0.15 in high. Limits tab has the fallback values | Y. Fontenot |
| Enclosure location | Assumed beside the frame on the bench, door facing the operator | E-stop reach, and 3 m motor cable | Tunde |
| LF-10M assembly number | Assign | BOM header | Tunde |

**Sheet: Drive sizing**

| Drive sizing and selection |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Method: KT-DS-07 Rev 4 section 1. Torque is the August 6 crank readings, not the jack catalog. Blue = input, black = formula. |   |   |   |   |   |   |   |   |   |   |
| 1. Crank torque readings, raising, in-lb at the jack shaft (C. Ray, 8/6/2026) |   |   |   |   |   |   |   |   |   |   |
| Load, lbf |   | SN 1187 running | SN 1162 running | SN 0958 running | Highest running | SN 1187 breakaway | SN 1162 breakaway | SN 0958 breakaway | Highest breakaway | Jack catalog running (not used for sizing) |
| 0 |   | 9 | 8 | 10 | 10 | 10 | 9 | 11 | 11 | 8 |
| 2000 |   | 45 | 41 | 49 | 49 | 50 | 47 | 55 | 55 | 43 |
| 4000 |   | 80 | 78 | 88 | 88 | 91 | 88 | 100 | 100 | 78 |
| 6000 |   | 118 | 111 | 127 | 127 | 134 | 127 | 145 | 145 | 113 |
| 8000 |   | 153 | 146 | 166 | 166 | 175 | 166 | 189 | 189 | 148 |
| 10000 |   | 189 | 180 | 205 | 205 | 216 | 206 | 234 | 234 | 183 |
| 2. What the drive has to do |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | Soil CBR | Marshall | Jog | Source / formula |   |   |   |   |   |
| Platen rate | in/min | 0.05 | 2 | 2 | Meeting notes 8/11/2026 |   |   |   |   |   |
| Maximum load | lbf | 10000 | 6000 | 0 | Meeting notes 8/11/2026; jog runs unloaded or backing off |   |   |   |   |   |
| Jack input turns per inch | rev/in | 64 | 64 | 64 | MJ5-24-U data sheet and GA note 4 |   |   |   |   |   |
| Jack shaft speed | rpm | 3.2 | 128 | 128 | Rate x turns per inch. Jack limit is 1,800 rpm |   |   |   |   |   |
| Highest measured running torque | in-lb | 205 | 127 | 10 | DS-07 1.1. All from SN 0958 |   |   |   |   |   |
| Sizing factor | x | 1.5 | 1.5 | 1.5 | DS-07 1.2 |   |   |   |   |   |
| Required torque at jack shaft | in-lb | 307.5 | 190.5 | 15 | Gearhead and coupling ratings must also meet the CBR figure (DS-07 1.3) |   |   |   |   |   |
| in-lb per N-m |   | 8.8507 |   |   | Conversion |   |   |   |   |   |
| Required torque at jack shaft | N-m | 34.7428 | 21.5236 | 1.6948 |   |   |   |   |   |   |
| 3. Every motor and gearhead combination offered in Q-26-3318, tested against both rates |   |   |   |   |   |   |   |   |   |   |
| Servo torque is the continuous rating, flat to 3,000 rpm on 120 VAC (Bulletin 260-E). Stepper torque is interpolated from the usable-torque table in section 4, with no extra derating because the table already carries 10%. 0.0 means the motor cannot run at that speed. Supply limit: drive input plus … |   |   |   |   |   |   |   |   |   |   |
| Combination | Ratio | Gearhead efficiency | Motor rpm, CBR | Motor rpm, Marshall | Output N-m at CBR speed | Output N-m at Marshall speed | Gearhead rated N-m | Supply at 120 VAC, A | Result | Why it fails |
| HS-020 + PG60-05 | 5 | 0.95 | 16 | 640 | 3.04 | 3.04 | 35 | 4.4 | FAIL | CBR torque. Marshall torque. |
| HS-020 + PG60-10 | 10 | 0.95 | 32 | 1280 | 6.08 | 6.08 | 35 | 4.4 | FAIL | CBR torque. Marshall torque. |
| HS-020 + PG60-15 | 15 | 0.9 | 48 | 1920 | 8.64 | 8.64 | 40 | 4.4 | FAIL | CBR torque. Marshall torque. |
| HS-020 + PG60-20 | 20 | 0.9 | 64 | 2560 | 11.52 | 11.52 | 40 | 4.4 | FAIL | CBR torque. Marshall torque. |
| HS-020 + PG60-25 | 25 | 0.9 | 80 | 3200 | 14.4 | 0 | 40 | 4.4 | FAIL | over 3,000 rpm at Marshall. CBR torque. |
| HS-040 + PG60-05 | 5 | 0.95 | 16 | 640 | 6.0325 | 6.0325 | 35 | 6.9 | FAIL | CBR torque. Marshall torque. |
| HS-040 + PG60-10 | 10 | 0.95 | 32 | 1280 | 12.065 | 12.065 | 35 | 6.9 | FAIL | CBR torque. Marshall torque. |
| HS-040 + PG60-15 | 15 | 0.9 | 48 | 1920 | 17.145 | 17.145 | 40 | 6.9 | FAIL | CBR torque. Marshall torque. |
| HS-040 + PG60-20 | 20 | 0.9 | 64 | 2560 | 22.86 | 22.86 | 40 | 6.9 | FAIL | CBR torque. |
| HS-040 + PG60-25 | 25 | 0.9 | 80 | 3200 | 28.575 | 0 | 40 | 6.9 | FAIL | over 3,000 rpm at Marshall. CBR torque. |
| HS-075 + PG80-03 | 3 | 0.95 | 9.6 | 384 | 6.8115 | 6.8115 | 85 | 11.5 | FAIL | CBR torque. Marshall torque. |
| HS-075 + PG80-05 | 5 | 0.95 | 16 | 640 | 11.3525 | 11.3525 | 85 | 11.5 | FAIL | CBR torque. Marshall torque. |
| HS-075 + PG80-10 | 10 | 0.95 | 32 | 1280 | 22.705 | 22.705 | 85 | 11.5 | FAIL | CBR torque. |
| HS-075 + PG80-15 | 15 | 0.9 | 48 | 1920 | 32.265 | 32.265 | 110 | 11.5 | FAIL | CBR torque. |
| HS-075 + PG80-20 | 20 | 0.9 | 64 | 2560 | 43.02 | 43.02 | 110 | 11.5 | PASS |   |
| HS-075 + PG80-25 | 25 | 0.9 | 80 | 3200 | 53.775 | 0 | 110 | 11.5 | FAIL | over 3,000 rpm at Marshall. |
| HS-075 + PG80-30 | 30 | 0.9 | 96 | 3840 | 64.53 | 0 | 110 | 11.5 | FAIL | over 3,000 rpm at Marshall. |
| HS-100 + PG80-20 | 20 | 0.9 | 64 | 2560 | 57.24 | 57.24 | 110 | 240 V only | FAIL | needs 240 VAC. |
| ST34-085 + PG80-03 | 3 | 0.95 | 9.6 | 384 | 23.3153 | 14.5806 | 85 | 8.3 | FAIL | CBR torque. Marshall torque. |
| ST34-085 + PG80-05 | 5 | 0.95 | 16 | 640 | 38.798 | 15.2633 | 85 | 8.3 | FAIL | Marshall torque. |
| ST34-085 + PG80-10 | 10 | 0.95 | 32 | 1280 | 77.292 | 12.9833 | 85 | 8.3 | FAIL | Marshall torque. |
| ST34-085 + PG80-15 | 15 | 0.9 | 48 | 1920 | 109.404 | 0 | 110 | 8.3 | FAIL | over 1,500 rpm at Marshall. |
| ST34-120 + PG80-03 | 3 | 0.95 | 9.6 | 384 | 33.0053 | 18.6276 | 85 | 8.3 | FAIL | CBR torque. Marshall torque. |
| ST34-120 + PG80-05 | 5 | 0.95 | 16 | 640 | 54.948 | 19.285 | 85 | 8.3 | FAIL | Marshall torque. |
| ST34-120 + PG80-10 | 10 | 0.95 | 32 | 1280 | 109.592 | 16.53 | 85 | 8.3 | FAIL | Marshall torque. |
| ST34-120 + PG80-15 | 15 | 0.9 | 48 | 1920 | 155.304 | 0 | 110 | 8.3 | FAIL | over 1,500 rpm at Marshall. |
| 4. Stepper usable torque, N-m (Bulletin 260-E page 3) |   |   |   |   |   |   |   |   |   |   |
| Motor speed, rpm |   | 0 | 100 | 300 | 450 | 600 | 750 | 900 | 1200 | 1500 |
| ST34-085 |   | 8.2 | 8 | 5.9 | 4.5 | 3.4 | 2.7 | 2.2 | 1.5 | 1 |
| ST34-120 |   | 11.6 | 11.4 | 7.6 | 5.7 | 4.3 | 3.4 | 2.8 | 1.9 | 1.3 |
| 5. Selected drive: HS-075 motor, PG80-20-HS075 gearhead, HSD-075 drive |   |   |   |   |   |   |   |   |   |   |
| Check | Unit | Have | Need / limit | Margin | Result | Note |   |   |   |   |
| Continuous torque at CBR | in-lb | 380.759 | 307.5 | 0.2382 | PASS | DS-07 1.2. 2.39 N-m x 20 x 90% |   |   |   |   |
| Continuous torque at Marshall | in-lb | 380.759 | 190.5 | 0.9987 | PASS | Same torque; servo is flat to 3,000 rpm |   |   |   |   |
| Motor speed at 2 in/min | rpm | 2560 | 3000 | 0.1467 | PASS | 120 VAC speed limit |   |   |   |   |
| Gearhead rated torque | N-m | 110 | 34.7428 | 2.1661 | PASS | DS-07 1.3 |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Torque limit**

| Drive torque limit and frame protection |   |   |   |   |   |
|---|---|---|---|---|---|
| DS-07 1.5: a stalled drive must not pass 15,000 lbf on the easiest-running frame, and the machine must still restart at 10,000 lbf on the stiffest. This protection does not use the load cell, so it holds when the load reading is wrong. |   |   |   |   |   |
| 1. Two bounds |   |   |   |   |   |
| Quantity | Value | Unit | Source |   |   |
| Stiffest frame breakaway at 10,000 lbf | 234 | in-lb | SN 0958. The limit must deliver more than this |   |   |
| Frame proof load | 15000 | lbf | GA note 1. Below the jack overload rating (16,000) and equal to the load cell safe overload (150%) |   |   |
| Easiest frame running torque at 15,000 lbf | 266.571 | in-lb | SN 1162. Straight-line fit of its six readings, extended to proof load. The limit must deliver less than this |   |   |
| Slope of that line | 0.0173 | in-lb/lbf | SN 1162 |   |   |
| Intercept of that line | 7.7143 | in-lb | SN 1162 |   |   |
| Jack torque at 100% motor torque, gearhead at 90% | 380.759 | in-lb | Drive sizing tab |   |   |
| Lowest whole setting that restarts | 62 | % | PA13 / PA14 are set in 1% steps of motor rated torque |   |   |
| Highest whole setting that protects the frame | 70 | % | 70 clears by only 2 lbf, so treat 69 as the practical top |   |   |
| SETTING, PA13 and PA14 | 64 | % | Chosen in the lower half of the window because proof load is the limit that must not be crossed |   |   |
| Jack torque at the setting | 243.686 | in-lb | Jack input limit is 400 in-lb |   |   |
| Restart margin over highest breakaway | 0.0414 |   | With the gearhead at its rated 90% |   |   |
| Stall load, easiest frame | 13673.9 | lbf | Drive stopped at its limit |   |   |
| Margin below proof load | 0.0884 |   |   |   |   |
| Gearhead efficiency at which stall reaches proof | 0.9845 |   | The bulletin gives 90%. A two-stage gearhead will not reach this figure |   |   |
| Stall load if left at 100% motor torque | 21616.8 | lbf | Factory setting is 300%. PA13 and PA14 must be set before the motor is coupled to the jack |   |   |
| 2. Choice of setting |   |   |   |   |   |
| PA13 / PA14, % | Jack torque, in-lb | Restart margin | Stall load, SN 1162, lbf | Margin to proof | Both met? |
| 61 | 232.263 | -0.0074 | 13011.9 | 0.1325 | FAIL |
| 62 | 236.071 | 0.0088 | 13232.6 | 0.1178 | PASS |
| 63 | 239.878 | 0.0251 | 13453.2 | 0.1031 | PASS |
| 64 | 243.686 | 0.0414 | 13673.9 | 0.0884 | PASS |
| 65 | 247.494 | 0.0577 | 13894.5 | 0.0737 | PASS |
| 66 | 251.301 | 0.0739 | 14115.1 | 0.059 | PASS |
| 68 | 258.916 | 0.1065 | 14556.4 | 0.0296 | PASS |
| 69 | 262.724 | 0.1228 | 14777 | 0.0149 | PASS |
| 70 | 266.531 | 0.139 | 14997.7 | 0.0002 | PASS |
| 3. Extra push from the spinning motor (estimate, needs a test) |   |   |   |   |   |
| DS-07 1.5 covers a drive that has stopped. If the platen runs into something solid at 2 in/min with a false load reading, the rotor energy carries the load past the stall figure before it stops. The amount depends on frame stiffness, which nobody has measured. Formula: added load = SQRT(2 x energy … |   |   |   |   |   |
| Quantity | Jog 2 in/min | Jog 1 in/min |   | Source |   |
| Rate into the stop, in/min | 2 | 1 |   | P04 as agreed, and half of it |   |
| Rotor energy, in-lb | 30.5322 | 7.6331 |   | HS-075 rotor inertia 0.96 kg-cm2 |   |
| Stiffness at which peak load reaches proof, lbf/in | 199859 | 799435 |   | Stiffer than this goes past 15,000 lbf |   |
| Same, as movement at 10,000 lbf steel to steel, in | 0.05 | 0.0125 |   | Easy to read with the new displacement sensor |   |
| Assumed stiffness of loaded frame, lbf/in | Peak load, jog 2 | Peak load, jog 1 |   | Result at jog 2 | Result at jog 1 |
| 100000 | 14611.9 | 14142.9 |   | PASS | PASS |
| 200000 | 15000.5 | 14337.2 |   | FAIL | PASS |
| 300000 | 15298.6 | 14486.2 |   | FAIL | PASS |
| 450000 | 15663.8 | 14668.8 |   | FAIL | PASS |
| Columns, crosshead, jack screw and load cell alone work out to roughly 450,000 lbf/in (cell taken at 1,000,000); the base weldment brings the real figure down by an unknown amount. Run the stall test on the Build checks tab before the first frame ships. If the peak passes 14,500 lbf, set jog (P04) … |   |   |   |   |   |

**Sheet: Part choices**

| Sensor and other part choices |   |   |   |   |   |
|---|---|---|---|---|---|
| Every option in the August 11 price book that could do each job. Picked rows are shaded. |   |   |   |   |   |
| Load cell: 1% of reading from 500 lbf up |   |   |   |   |   |
| Model | Cell error + console error + half a display count, lbf | Error at 500 lbf | Fits 3/4-16 crosshead stud | Result | Reason |
| LCS-10K | 4.5 | 0.009 | Yes | PASS | PICKED. Errors added straight, not averaged. Cell 3.0 lbf, console 1.0, half a count 0.5. Thread and bridge suit the frame and KTC-2. 7.00 in high; the crosshead nuts take up the change from the ring |
| LCS-20K | 9 | 0.018 | No, 1-1/4-12 | FAIL | Too coarse at 500 lbf |
| LCP-10K | 6.75 | 0.0135 | No, 1-1/4-12 | FAIL | Too coarse at 500 lbf, and \$209 dearer |
| LCS-5K |   |   | No, 1/2-20 | FAIL | Half the needed capacity |
| LCC-10K-MA | 10 | 0.02 | Load button | FAIL | 4 to 20 mA output; the KTC-2 reads a strain gauge bridge only |
| Displacement sensor: 1 inch of travel, within 0.002 in overall |   |   |   |   |   |
| Model | Sensor + console error, in | Limit, in | Fits 3/8 stem clamp | Result | Reason |
| LP-25 | 0.0012 | 0.002 | Yes | PASS | PICKED. Wires straight to TB3 and drops into dial bracket 20-0155, which stays |
| LP-50 | 0.0034 | 0.002 | Yes | FAIL | Error is a share of 2 in stroke |
| LV-05D | 0.0027 | 0.002 | No, 3/4 body | FAIL | Also needs +/-15 VDC and gives +/-10 V; KTC-2 input is 0 to 5 V |
| DI-1USB |   | 0.002 | Yes | FAIL | Serial/USB output; the KTC-2 has no input for it |
| Everything else |   |   |   |   |   |
| Function | Picked | Passed over | Governing rule |   | Reason |
| Coupling | CJ095-H, Hytrel spider, bored 0.750 in and 20 mm | CJ075-N, CJ095-N, CJ095-U, CJ100-N | DS-07 1.3 |   | 561 in-lb nominal against 307.5 needed. The urethane 095 looks right against the jack catalog torque (274.5) but not against the measured torque |
| Travel limits | LS-RP11 x 2, NC contact 11-12 | PX12-PNO, PX12-NPNC | DS-07 3.4; KTC-2 TB4 |   | Switch with a true NC contact. PX12-PNO is normally open; PX12-NPNC is NPN and the console needs +24 V sourcing |
| Contactor | CT18-24D | CT18-120A | DS-07 4.1 |   | 24 VDC coil with built-in diode, which the KTC-2 relay needs |
| 24 VDC supply | DP24-60 | DP24-30, DP24-120 | DS-07 2.3 |   | See Supply tab. DP24-30 is overloaded; DP24-120 pushes nameplate current past 12 A |
| Inlet and cord | IN15-F, CS-515-14 | IN10-F | DS-07 2.1, 2.2 |   | 11.5 A nameplate is over the 10 A inlet rating |
| Fuses | FCC-15T (drive), FCC-03T (24 VDC supply), one FB-CC2 | FCC-10T | DS-07 2.2; Bulletin 260-E |   | Bulletin calls for 15 A time delay on the HSD-075. One 2-pole holder carries both line fuses; neutral is not fused |
| E-stop | ES40-2NC |   | DS-07 3.1 |   | One NC contact drops the contactor, the other tells the console |
| Drive-on button | PB22-GL24 | PB22-BK | DS-07 3.2 |   | Momentary with lamp. 24 VDC lamp across the contactor coil |
| Enclosure | EN-16128, mounted with the 16 in side vertical | EN-12106 | Bulletin 260-E clearances |   | Drive is 175 mm deep; a 6 in box is 152 mm. Drive plus clearances is 270 mm high; the subpanel gives 361 mm upright but only 259 mm on its side. See Panel layout tab |
| Cable set | HSC-3M | HSC-3M-B |   |   | No brake |
| Console | KTC-2, firmware unchanged |   | Meeting notes |   | One spare input and the footswitch input stay open |

**Sheet: Supply**

| Supply and 24 VDC load |   |   |   |   |   |
|---|---|---|---|---|---|
| DS-07 section 2. One 120 VAC, 15 A receptacle. |   |   |   |   |   |
| 1. 24 VDC load, everything on |   |   |   |   |   |
| Load | Model | Qty | Amps each | Amps | Source |
| Console, with everything fed from TB4-8 | KTC-2 | 1 | 0.65 | 0.65 | KT-TS-31 |
| Drive control power | HSD-075 | 1 | 0.5 | 0.5 | Bulletin 260-E |
| Contactor coil | CT18-24D | 1 | 0.1667 | 0.1667 | 4 W at 24 VDC |
| DRIVE ON lamp | PB22-GL24 | 1 | 0.015 | 0.015 | Price book |
| Drive digital input (SON) | HSD-075 | 1 | 0.01 | 0.01 | Allowance; not in the bulletin |
| Total |   |   |   | 1.3417 |   |
| Supply | Rated, A | Load | 80% rule | Input, A | Nameplate total with HSD-075 (10.2 A) |
| DP24-30 | 1.25 | 1.0733 | FAIL | 0.7 | PASS  10.9 A |
| DP24-60  PICKED | 2.5 | 0.5367 | PASS | 1.3 | PASS  11.5 A |
| DP24-120 | 5 | 0.2683 | PASS | 2.6 | FAIL  12.8 A |
| 2. Nameplate current at 120 VAC |   |   |   |   |   |
| Item | Model |   |   | Amps | Source |
| Drive, full rated output | HSD-075 |   |   | 10.2 | Bulletin 260-E |
| 24 VDC supply, full load | DP24-60 |   |   | 1.3 | Price book |
| Total |   |   |   | 11.5 | Limit 12 A (DS-07 2.1). Nameplate 60-0021 already reads 12 A |
| Result |   |   |   | PASS |   |

**Sheet: Settings**

| Drive and console settings |   |   |   |   |   |
|---|---|---|---|---|---|
| Record these on the frame build card. Torque and step settings go in before the motor is coupled to the jack. |   |   |   |   |   |
| 1. Drive, HSD-075 |   |   |   |   |   |
| No. | Setting | Value | Units | Factory | Basis |
| PA01 | Control mode | 0 |   | 0 | Position mode |
| PA04 | Pulse input type | 0 |   | 2 | Step and direction, as the KTC-2 sends. Factory setting is quadrature |
| PA08 | Command pulses per motor rev | 4000 | pulse/rev | 10,000 | The factory 10,000 will not work: P01 would be 12,800,000, past the console limit of 9,999,999, and 2 in/min would need 427 kHz against 200 kHz available. At 4,000 the console step limit and the motor 3,000 rpm limit fall at the same platen rate, 2.34 in/min |
| PA09 | Direction sense | 1 |   | 0 | Console DIR is ON for platen UP. The jack rises with CW input seen at its right-hand shaft end. The motor faces that end, so it must turn CCW seen facing its own shaft. The gearhead does not reverse. Prove it at jog before coupling |
| PA13 | Torque limit, CW (platen down) | 64 | % of rated | 300 | Highest lowering torque read was 156 in-lb, well under the limit |
| PA14 | Torque limit, CCW (platen up) | 64 | % of rated | 300 | This is the one that protects the frame. See Torque limit tab |
| PA17 | At torque limit longer than 0.5 s | 1 |   | 0 | Alarm and stop, so a stall ends the test and shows DRIVE FAULT instead of pushing on |
| PA20 | Position error alarm | 5 | motor rev | 5.0 | Factory. Equals 0.004 in of platen |
| 2. Console, KTC-2 |   |   |   |   |   |
| No. | Setting | Value | Units | Range | Basis |
| P01 | Step scale | 5120000 | pulse/in | to 9,999,999 | PA08 x 20:1 gearhead x 64 turns per inch. Exact whole number |
| P02 | Test rate A | 0.05 | in/min | 0.0010 to 5 | Soil CBR, ASTM D1883 |
| P03 | Test rate B | 2 | in/min | 0.0010 to 5 | Marshall, ASTM D6927 |
| P04 | Jog rate | 2 | in/min | 0.01 to 5 | As agreed 8/11. See Torque limit section 3: may drop to 1.00 after the stall test |
| P05 | Load cell capacity | 10000 | lbf |   | LCS-10K nameplate |
| P06 | Load cell output | 3 | mV/V |   | Nominal to start. Replace with the calibration value |
| P07 | Load trip | 10500 | lbf |   | DS-07 3.3: 105% of 10,000 lbf rated |
| P08 | Displacement stroke | 1 | in |   | LP-25 |
| P09 | Soft limit, upper | 3.75 | in |   | Limits tab. 0.10 in inside the UP switch |
| P10 | Soft limit, lower | 0.25 | in |   | Limits tab. 0.10 in inside the DOWN switch |
| P11 | Load polarity | INV |   | NORM / INV | LCS-10K output is positive in tension; the frame loads it in compression |
| P12 | Acceleration | 5 | in/min per s | 0.1 to 50 | Default. Reaches 2 in/min in 0.4 s |
| 3. Step rate check |   |   |   |   |   |
|   | Rate, in/min | Step rate, kHz | Limit, kHz | Result | Note |
|   | 2 | 170.667 | 200 | PASS | Marshall and jog |
|   | 2.15 | 183.467 | 200 | PASS | Top of the Marshall tolerance band |
|   | 0.05 | 4.2667 | 200 | PASS | CBR; smooth at this rate |

**Sheet: Limits**

| Limit switch positions |   |   |   |   |
|---|---|---|---|---|
| Platen travel in inches, 0 = jack lower stop, full travel 4.00. Collar moves 1:1 with the platen (GA note 5). |   |   |   |   |
| Event, bottom to top | Reference | Position, in | Distance to stop | Basis |
| Jack lower stop | Jack stop nut | 0 | 0 | GA note 2 |
| DOWN limit LS2 opens | DOWN switch | 0.15 | 0.15 | DS-07 3.4 allows no closer than 0.10. Set to +/-0.03, so never closer than 0.12. This is also the homing point |
| Soft limit, lower (P10) | 0.10 above LS2 | 0.25 | 0.25 | DS-07 3.4. LS2 resets 0.04 in after tripping, so it is closed again here |
| Soft limit, upper (P09) | 0.10 below LS1 | 3.75 | 0.25 | DS-07 3.4 |
| UP limit LS1 opens | UP switch | 3.85 | 0.15 | Same as LS2 |
| Jack upper stop | Jack stop nut | 4 | 0 | GA note 2 |
| Checks |   |   |   |   |
| Check | Value | Limit | Result | Note |
| Closest switch to a stop, worst setting | 0.118 | 0.1 | PASS | 0.03 setting tolerance and 0.002 trip repeat taken off |
| Overrun after a switch opens at 2 in/min | 0.0073 | 0.118 | PASS | 0.02 s response assumed, then ramp at P12. Stops well short of the jack stop |
| Usable travel between soft limits | 3.5 |   |   | CBR needs 0.5 in of penetration plus approach |
| For the switch brackets (J. Adams) |   |   |   |   |
| -  The collar operates both switches. Trip points are 3.70 in apart plus the height of the collar: LS2 sees the lower edge on the way down, LS1 the upper edge on the way up. |   |   |   |   |
| -  The collar must keep each plunger pressed from the trip point to the jack stop (0.15 in plus setting tolerance), or the console will see a clear limit with the platen on the stop. |   |   |   |   |
| -  The 10-32 strip is on 1/2 in pitch. Slot the brackets at least 3/4 in so any trip height can be reached, with a fine adjustment and a lock. LS-RP11 mounts on M4. |   |   |   |   |
| -  GA 10-0100 does not give the collar height, its diameter or its position at platen 0. Measure them on a frame. |   |   |   |   |
| To settle with Y. Fontenot |   |   |   |   |
| KT-TS-31 says the console takes platen position from the DOWN switch, but no setting tells it that switch is at 0.15 in and not 0. After homing, read the displayed position with the platen on LS2. If it shows 0.00, enter P09 = 3.60 and P10 = 0.10 so the physical soft limits stay at 3.75 and 0.25. |   |   |   |   |

**Sheet: Mounting (Jerry)**

| Motor, gearhead and coupling mounting dimensions |   |   |   |
|---|---|---|---|
| For bracket and guard set 20-0190. Metric parts: inches are converted. Distances marked x are from the outside face of the right wall of the base, along the jack shaft. |   |   |   |
| 1. Frame side (GA 10-0100 Rev D, MJ5-24-U Rev 6) |   |   |   |
| Feature | mm | inch | Note |
| Shaft centerline above floor | 241.3 | 9.5 |   |
| Bracket holes: square pattern | 127 | 5 | 4 x 3/8-16 UNC x 0.62 deep, centered on the shaft (GA item 11) |
| Jack shaft extension beyond wall | 50.8 | 2 | GA front view |
| Jack shaft diameter | 19.05 | 0.75 | +0.000/-0.001 |
| Jack shaft keyway length | 31.75 | 1.25 | 3/16 wide x 3/32 deep. Key 30-0507 stays and drives the new hub |
| Right wall thickness at the holes | 9.525 | 0.375 | GA note 8. See question 2 below |
| 2. Gearhead PG80-20-HS075, output end |   |   |   |
| Feature | mm | inch | Note |
| Flange, square | 80 | 3.1496 |   |
| Pilot diameter | 60 | 2.3622 | h7: 60.000 / 59.970. Bore bracket 60 H8 |
| Bolt circle | 70 | 2.7559 | 4 x M6 x 12 deep, at 45 degrees |
| Same holes as a square | 49.497 | 1.9487 | 70 / sqrt 2 |
| Clearance hole for M6 | 6.6 | 0.2598 | Bracket plate thickness plus no more than 12 mm of thread |
| Output shaft length | 36 | 1.4173 | Measured from the pilot face in the bulletin figure |
| Output shaft diameter | 20 | 0.7874 | h7. Key 6 x 6 x 28 mm |
| Gearhead length with motor adaptor | 150 | 5.9055 | Pilot face to motor joint |
| 3. Motor HS-075 |   |   |   |
| Feature | mm | inch | Note |
| Flange, square | 80 | 3.1496 |   |
| Motor length A | 131 | 5.1575 | No brake. Leave access to the two connectors and bend room for the cables behind them |
| Motor flange (inside the adaptor; not needed for the bracket) |   |   | Pilot 70 h7, 4 x 6.6 thru on 90 mm bolt circle, shaft 19 h6 x 35, key 6 x 6 x 25 |
| 4. Coupling CJ095-H |   |   |   |
| Feature | mm | inch | Note |
| Hub outside diameter | 53.594 | 2.11 | Passes through the 2.362 pilot bore, so the gearhead can go in with its hub on |
| Overall length | 63.5 | 2.5 |   |
| Each hub, length through bore | 25.4 | 1 | ASSUMED, standard for a size 095. Confirm with Wolverine |
| Gap between shaft ends | 12.7 | 0.5 | Overall length less two hubs |
| Bores |   |   | Hub 1: 0.750 in, 3/16 keyway (jack). Hub 2: 20 mm, 6 mm keyway (gearhead) |
| 5. Stack along the shaft, x from wall |   |   |   |
| Feature | mm | inch | Note |
| Jack hub, inboard face | 25.4 | 1 | Hub face flush with the shaft end |
| Jack shaft end | 50.8 | 2 |   |
| Gearhead shaft tip | 63.5 | 2.5 |   |
| Gearhead hub, outboard face | 88.9 | 3.5 |   |
| PILOT FACE | 99.5 | 3.9173 | Gearhead mounting face = this + pilot depth P (question 1). Slot or shim for +/-1/16 in to set the coupling gap |
| Clear gap, hub to pilot face | 10.6 | 0.4173 |   |
| Gearhead to motor joint | 249.5 | 9.8228 |   |
| Back of motor | 380.5 | 14.9803 | Plus cable bend room. The crank handle reached about 5 in |
| 6. Loads on the bracket |   |   |   |
| Load | Value | Unit | Note |
| Motor and gearhead weight | 13.2276 | lb | 2.7 kg + 3.3 kg |
| Center of gravity, x | 9.3593 | in | Taking each at mid-length |
| Overhung moment at the wall | 123.8 | in-lb |   |
| Torque reaction at the drive limit | 243.686 | in-lb | About the shaft. Platen raising: the motor tries to turn CCW as you face the right side of the frame |
| Shear per 3/8-16 screw from torque | 17.2312 | lbf | Light. Stiffness and alignment govern the bracket, not strength |
| Alignment at the coupling | 0.015 | in | ASSUMED typical for a size 095 (parallel offset, with 1/2 degree angular). Confirm with Wolverine |
| 7. Guard |   |   |   |
| Cover the coupling and both shafts from the wall to the bracket plate, with tool access to both hub set screws. The left-hand jack shaft end keeps cap 40-0129. |   |   |   |
| 8. Get these before cutting metal |   |   |   |
| 1.  Pilot depth P. Bulletin 260-E does not give it, and its figure is not to scale. Ask Saginaw Valley for the certified print of PG80-20-HS075. |   |   |   |
| 2.  Hole depth. GA item 11 says 0.62 deep, but note 8 gives a 3/8 wall there. Both cannot be right unless there is a boss or pad behind. Check a base before choosing screw length. |   |   |   |
| 3.  Shaft extension. The GA shows 2.00 in beyond the base wall; the jack data sheet gives 2.00 in beyond the jack housing, which sits well inside the base. Measure x to the shaft end on a frame. |   |   |   |
| 4.  Crate 70-0008. The motor stands 15 in out from the right wall. Check that it still fits, or plan to ship the motor and bracket off the frame. |   |   |   |

**Sheet: LF-10M BOM**

| LF-10M load frame, motorized: bill of materials |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Starts from assembly 10-0100 Rev D, costs of 07/06/2026. Added parts at price book 08/11/2026 and quote Q-26-3318, 1 to 4 pieces. Final assembly and panel wiring labor are not included, as in the LF-10 BOM. LF-10M assembly number not yet assigned. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part no. | Description | Status | LF-10 qty | LF-10M qty | UOM | Unit cost, \$ | LF-10 cost, \$ | LF-10M cost, \$ | Source | Notes |
| 1 | 10-0110 | Base weldment, LF-10 | KEPT | 1 | 1 | EA | 186 | 186 | 186 | Shop | Unchanged. Bracket uses the existing 3/8-16 holes |
| 2 | 10-0114 | Cover, rear, base | KEPT | 1 | 1 | EA | 21.5 | 21.5 | 21.5 | Shop |   |
| 3 | 40-0105 | Screw jack MJ5-24-U, 5 ton, 24:1 | KEPT | 1 | 1 | EA | 418 | 418 | 418 | Brandt-Leland |   |
| 4 | 30-0231 | SHCS 1/2-13 x 1-3/4, jack to base | KEPT | 4 | 4 | EA | 0.62 | 2.48 | 2.48 | Genesee Fastener |   |
| 5 | 30-0318 | Lockwasher 1/2 | KEPT | 4 | 4 | EA | 0.06 | 0.24 | 0.24 | Genesee Fastener |   |
| 6 | 20-0121 | Column, 1.250 dia x 46.0, TGP, threaded one end | KEPT | 2 | 2 | EA | 58.4 | 116.8 | 116.8 | Shop |   |
| 7 | 30-0412 | Nut, 1-1/4-12, column base | KEPT | 4 | 4 | EA | 3.85 | 15.4 | 15.4 | Genesee Fastener |   |
| 8 | 20-0127 | Crosshead, 18 x 3.5 x 2.5, tapped 3/4-16 | KEPT | 1 | 1 | EA | 96 | 96 | 96 | Shop |   |
| 9 | 20-0129 | Nut, crosshead adjusting, knurled | KEPT | 4 | 4 | EA | 11.2 | 44.8 | 44.8 | Shop |   |
| 10 | 20-0133 | Platen, 8.00 dia, ground | KEPT | 1 | 1 | EA | 44.75 | 44.75 | 44.75 | Shop |   |
| 11 | 20-0136 | Platen screw adaptor | KEPT | 1 | 1 | EA | 19.3 | 19.3 | 19.3 | Shop |   |
| 12 | 20-0138 | Guide rod, 5/8 dia, with collar | KEPT | 1 | 1 | EA | 16.9 | 16.9 | 16.9 | Shop | Collar operates LS1 and LS2 |
| 13 | 40-0121 | Bushing, guide rod, bronze, 5/8 | KEPT | 1 | 1 | EA | 4.15 | 4.15 | 4.15 | Genesee Fastener |   |
| 14 | 20-0141 | Crank arm, 8.00 R | REMOVED | 1 | 0 | EA | 38 | 38 | 0 | Shop | Crank comes off for good |
| 15 | 40-0126 | Handle, revolving, crank | REMOVED | 1 | 0 | EA | 11.4 | 11.4 | 0 | Genesee Fastener | Crank |
| 16 | 30-0507 | Key, 3/16 sq x 1-1/4 | KEPT | 1 | 1 | EA | 0.35 | 0.35 | 0.35 | Genesee Fastener | Stays: drives the coupling hub |
| 17 | 30-0511 | Set screw, 1/4-20 x 3/8, crank arm | REMOVED | 1 | 0 | EA | 0.12 | 0.12 | 0 | Genesee Fastener | Crank arm set screw |
| 18 | 40-0129 | Cap, jack shaft, left end | KEPT | 1 | 1 | EA | 1.1 | 1.1 | 1.1 | Brandt-Leland | Left shaft end still capped |
| 19 | 40-0140 | Proving ring, 10,000 lbf, with 0.0001 dial and cert | REMOVED | 1 | 0 | EA | 742 | 742 | 0 | Tri-County Metrology | Replaced by load cell |
| 20 | 20-0150 | Piston adaptor, 3/4-16 UNF female | KEPT | 1 | 1 | EA | 22.6 | 22.6 | 22.6 | Shop | Threads onto lower load cell stud |
| 21 | 20-0152 | CBR penetration piston, 1.954 dia | KEPT | 1 | 1 | EA | 47.5 | 47.5 | 47.5 | Shop | 3.000 sq in |
| 22 | 40-0146 | Dial indicator, 1.000 in x 0.001 | REMOVED | 1 | 0 | EA | 68 | 68 | 0 | Tri-County Metrology | Replaced by displacement sensor |
| 23 | 20-0155 | Bracket, dial, 3/8 split stem clamp | KEPT | 1 | 1 | EA | 18.25 | 18.25 | 18.25 | Shop | Now holds the LP-25 by its 3/8 stem |
| 24 | 40-0151 | Level, bullseye | KEPT | 1 | 1 | EA | 3.9 | 3.9 | 3.9 | Genesee Fastener |   |
| 25 | 40-0153 | Foot, leveling, 3/8-16 | KEPT | 4 | 4 | EA | 4.1 | 16.4 | 16.4 | Genesee Fastener |   |
| 26 | 50-0020 | Paint, gray, and masking | KEPT | 1 | 1 | LOT | 14 | 14 | 14 | Shop |   |
| 27 | 60-0011 | Nameplate, LF-10 | REMOVED | 1 | 0 | EA | 7 | 7 | 0 | Flushing Nameplate | Replaced by 60-0021 |
| 28 | 60-0014 | Decal, crank direction and rate | REMOVED | 1 | 0 | EA | 3.2 | 3.2 | 0 | Flushing Nameplate | No crank |
| 29 | 60-0016 | Decal, pinch point | KEPT | 2 | 2 | EA | 1.4 | 2.8 | 2.8 | Flushing Nameplate |   |
| 30 | 90-0010 | Operator manual, LF-10 | REMOVED | 1 | 0 | EA | 9 | 9 | 0 | Office | Replaced by 90-0012 |
| 31 | 90-0031 | Calibration certificate and folder | KEPT | 1 | 1 | EA | 6 | 6 | 6 | Cal lab | Now covers load cell and displacement sensor with the console |
| 32 | 70-0008 | Crate, LF series | KEPT | 1 | 1 | EA | 64 | 64 | 64 | Lapeer Pallet | Check fit: motor stands 15 in out from the wall |
| 33 | 41-0620 | Servo motor, 750 W, 120/240 VAC (HS-075) | ADDED | 0 | 1 | EA | 318 | 0 | 318 | Saginaw Valley | M1 |
| 34 | 41-0621 | Gearhead, 80 mm, two stage, 20:1 (PG80-20-HS075) | ADDED | 0 | 1 | EA | 336 | 0 | 336 | Saginaw Valley | Order as PG80-20-HS075 |
| 35 | 41-0622 | Servo drive for HS-075 (HSD-075) | ADDED | 0 | 1 | EA | 402 | 0 | 402 | Saginaw Valley | DR1 |
| 36 | 41-0623 | Motor and encoder cable set, 3 m, HS-020 to HS-100 (HSC-3M) | ADDED | 0 | 1 | EA | 68 | 0 | 68 | Saginaw Valley | W7, W8 |
| 37 | 41-0624 | Jaw coupling, complete, size 095, Hytrel spider (CJ095-H) | ADDED | 0 | 1 | EA | 46 | 0 | 46 | Wolverine Controls Supply | Bore one hub 0.750 in x 3/16 key, other 20 mm x 6 mm key |
| 38 | 41-0625 | Load cell, S-beam, 10,000 lbf (LCS-10K) | ADDED | 0 | 1 | EA | 286 | 0 | 286 | Tri-County Metrology | LC1 |
| 39 | 41-0626 | Stud, 3/4-16 UNF x 2.50, grade 8, with jam nut (STUD-34) | ADDED | 0 | 2 | EA | 6.5 | 0 | 13 | Tri-County Metrology | Cell to crosshead, cell to piston adaptor. Replace the ring studs |
| 40 | 41-0627 | Linear potentiometer, spring return, 1.000 in (LP-25) | ADDED | 0 | 1 | EA | 164 | 0 | 164 | Tri-County Metrology | LP1 |
| 41 | 41-0410 | Limit switch, roller plunger, snap action (LS-RP11) | ADDED | 0 | 2 | EA | 27.5 | 0 | 55 | Wolverine Controls Supply | LS1, LS2 |
| 42 | 41-0420 | E-stop, 40 mm red mushroom, twist release (ES40-2NC) | ADDED | 0 | 1 | EA | 29 | 0 | 29 | Wolverine Controls Supply | S1 |
| 43 | 41-0423 | Pushbutton, green, illuminated, momentary (PB22-GL24) | ADDED | 0 | 1 | EA | 19 | 0 | 19 | Wolverine Controls Supply | S2 |
| 44 | 41-0430 | Contactor, 3 pole, 24 VDC coil (CT18-24D) | ADDED | 0 | 1 | EA | 46 | 0 | 46 | Wolverine Controls Supply | KM1 |
| 45 | 41-0441 | Power supply, DIN rail, 24 VDC 2.5 A (DP24-60) | ADDED | 0 | 1 | EA | 47 | 0 | 47 | Wolverine Controls Supply | PS1 |
| 46 | 41-0450 | Power inlet, C14, with EMC filter and 2-pole lighted switch (IN15-F) | ADDED | 0 | 1 | EA | 31 | 0 | 31 | Wolverine Controls Supply | J1 |
| 47 | 41-0453 | Cord set, NEMA 5-15P to C13, 8 ft, 14 AWG (CS-515-14) | ADDED | 0 | 1 | EA | 9 | 0 | 9 | Wolverine Controls Supply | W1 |
| 48 | 41-0460 | Fuse holder, class CC, 2 pole, DIN rail (FB-CC2) | ADDED | 0 | 1 | EA | 18 | 0 | 18 | Wolverine Controls Supply | FU1 and FU2, one 2-pole holder |
| 49 | 41-0463 | Fuse, class CC, time delay, 3 A (FCC-03T) | ADDED | 0 | 1 | EA | 6.8 | 0 | 6.8 | Wolverine Controls Supply | FU2 |
| 50 | 41-0466 | Fuse, class CC, time delay, 15 A (FCC-15T) | ADDED | 0 | 1 | EA | 7.5 | 0 | 7.5 | Wolverine Controls Supply | FU1 |
| 51 | 41-0471 | Enclosure, steel, 16 x 12 x 8, with subpanel (EN-16128) | ADDED | 0 | 1 | EA | 124 | 0 | 124 | Wolverine Controls Supply | Mount with 16 in side vertical |
| 52 | 41-0475 | Panel hardware lot (LOT-P) | ADDED | 0 | 1 | LOT | 42 | 0 | 42 | Wolverine Controls Supply |   |
| 53 | 41-0476 | Wire and cable lot (LOT-W) | ADDED | 0 | 1 | LOT | 46 | 0 | 46 | Wolverine Controls Supply |   |
| 54 | 41-0500 | KTC-2 test console with post arm (KTC-2) | ADDED | 0 | 1 | EA | 585 | 0 | 585 | Kearsley electronics bench | A1 |
| 55 | 20-0190 | Motor bracket, coupling guard and switch bracket set, LF-10M | ADDED | 0 | 1 | SET | 185 | 0 | 185 | Shop | Estimate. Assumed to include its screws |
| 56 | 60-0021 | Nameplate, LF-10M, with electrical rating | ADDED | 0 | 1 | EA | 9 | 0 | 9 | Flushing Nameplate | Replaces 60-0011. 12 A covers the 11.5 A total |
| 57 | 60-0017 | Decal, electrical hazard | ADDED | 0 | 1 | EA | 1.5 | 0 | 1.5 | Flushing Nameplate | On enclosure door |

… (9 more rows in the original file)

**Sheet: Order list (Duane)**

| Order list, added parts only |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Set the number of frames. Lead times run from the order date. Quote Q-26-3318 is valid 60 days from 08/07/2026, to 10/06/2026; its prices cover 1 to 4 pieces, the price book 1 to 9. |   |   |   |   |   |   |   |   |   |   |
| Frames to order for | 1 |   | Order date | 2026-08-18 |   |   |   |   |   |   |
| Supplier | Order as | Our part no. | Description | Per frame | Total qty | Each, \$ | Extended, \$ | Lead, weeks | Expected | Notes |
| Saginaw Valley | HS-075 | 41-0620 | Servo motor, 750 W, 120/240 VAC | 1 | 1 | 318 | 318 | 1 | 2026-08-25 | M1 |
| Saginaw Valley | PG80-20-HS075 | 41-0621 | Gearhead, 80 mm, two stage, 20:1 | 1 | 1 | 336 | 336 | 3 | 2026-09-08 | Order as PG80-20-HS075 |
| Saginaw Valley | HSD-075 | 41-0622 | Servo drive for HS-075 | 1 | 1 | 402 | 402 | 1 | 2026-08-25 | DR1 |
| Saginaw Valley | HSC-3M | 41-0623 | Motor and encoder cable set, 3 m, HS-020 to HS-100 | 1 | 1 | 68 | 68 | 0 | 2026-08-18 | W7, W8 |
| Tri-County Metrology | LCS-10K | 41-0625 | Load cell, S-beam, 10,000 lbf | 1 | 1 | 286 | 286 | 2 | 2026-09-01 | LC1 |
| Tri-County Metrology | STUD-34 | 41-0626 | Stud, 3/4-16 UNF x 2.50, grade 8, with jam nut | 2 | 2 | 6.5 | 13 | 0 | 2026-08-18 | Cell to crosshead, cell to piston adaptor. Replace the ring studs |
| Tri-County Metrology | LP-25 | 41-0627 | Linear potentiometer, spring return, 1.000 in | 1 | 1 | 164 | 164 | 1 | 2026-08-25 | LP1 |
| Wolverine Controls Supply | CJ095-H | 41-0624 | Jaw coupling, complete, size 095, Hytrel spider | 1 | 1 | 46 | 46 | 0 | 2026-08-18 | Bore one hub 0.750 in x 3/16 key, other 20 mm x 6 mm key |
| Wolverine Controls Supply | LS-RP11 | 41-0410 | Limit switch, roller plunger, snap action | 2 | 2 | 27.5 | 55 | 0 | 2026-08-18 | LS1, LS2 |
| Wolverine Controls Supply | ES40-2NC | 41-0420 | E-stop, 40 mm red mushroom, twist release | 1 | 1 | 29 | 29 | 0 | 2026-08-18 | S1 |
| Wolverine Controls Supply | PB22-GL24 | 41-0423 | Pushbutton, green, illuminated, momentary | 1 | 1 | 19 | 19 | 0 | 2026-08-18 | S2 |
| Wolverine Controls Supply | CT18-24D | 41-0430 | Contactor, 3 pole, 24 VDC coil | 1 | 1 | 46 | 46 | 0 | 2026-08-18 | KM1 |
| Wolverine Controls Supply | DP24-60 | 41-0441 | Power supply, DIN rail, 24 VDC 2.5 A | 1 | 1 | 47 | 47 | 0 | 2026-08-18 | PS1 |
| Wolverine Controls Supply | IN15-F | 41-0450 | Power inlet, C14, with EMC filter and 2-pole lighted switch | 1 | 1 | 31 | 31 | 0 | 2026-08-18 | J1 |
| Wolverine Controls Supply | CS-515-14 | 41-0453 | Cord set, NEMA 5-15P to C13, 8 ft, 14 AWG | 1 | 1 | 9 | 9 | 0 | 2026-08-18 | W1 |
| Wolverine Controls Supply | FB-CC2 | 41-0460 | Fuse holder, class CC, 2 pole, DIN rail | 1 | 1 | 18 | 18 | 0 | 2026-08-18 | FU1 and FU2, one 2-pole holder |
| Wolverine Controls Supply | FCC-03T | 41-0463 | Fuse, class CC, time delay, 3 A | 1 | 1 | 6.8 | 6.8 | 0 | 2026-08-18 | FU2 |
| Wolverine Controls Supply | FCC-15T | 41-0466 | Fuse, class CC, time delay, 15 A | 1 | 1 | 7.5 | 7.5 | 0 | 2026-08-18 | FU1 |
| Wolverine Controls Supply | EN-16128 | 41-0471 | Enclosure, steel, 16 x 12 x 8, with subpanel | 1 | 1 | 124 | 124 | 1 | 2026-08-25 | Mount with 16 in side vertical |
| Wolverine Controls Supply | LOT-P | 41-0475 | Panel hardware lot | 1 | 1 | 42 | 42 | 0 | 2026-08-18 |   |
| Wolverine Controls Supply | LOT-W | 41-0476 | Wire and cable lot | 1 | 1 | 46 | 46 | 0 | 2026-08-18 |   |
| Flushing Nameplate | 60-0021 | 60-0021 | Nameplate, LF-10M, with electrical rating | 1 | 1 | 9 | 9 | 2 | 2026-09-01 | Replaces 60-0011. 12 A covers the 11.5 A total |
| Flushing Nameplate | 60-0017 | 60-0017 | Decal, electrical hazard | 1 | 1 | 1.5 | 1.5 | 0 | 2026-08-18 | On enclosure door |
| Kearsley electronics bench | KTC-2 | 41-0500 | KTC-2 test console with post arm | 1 | 1 | 585 | 585 | 0 | 2026-08-18 | A1 |
| Shop | 20-0190 | 20-0190 | Motor bracket, coupling guard and switch bracket set, LF-10M | 1 | 1 | 185 | 185 | 3 | 2026-09-08 | Estimate. Assumed to include its screws |
| Office | 90-0012 | 90-0012 | Operator manual, LF-10M | 1 | 1 | 14 | 14 | 0 | 2026-08-18 | Replaces 90-0010 |
| Total |   |   |   |   |   |   | 2907.8 | 3 | 2026-09-08 | Three weeks is the longest lead. The bracket clock starts when the drawing is released, so it likely sets the date |

**Sheet: Wire list (Curtis)**

| Wire list for drawing 41-W-0107 Rev A |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per wire. Same numbers and terminals as the drawing; the drawing governs. Colors and sizes to DS-07 4.1. |   |   |   |   |   |   |
| Wire | From | To | Size, AWG | Color | Cable | Function |
| 100 | J1 L | FU1 1 | 14 | Black | Panel | Line, switched and filtered |
| 100 | FU1 1 | FU2 1 | 14 | Black | Panel | Line to second pole |
| 101 | FU1 2 | KM1 1 | 14 | Black | Panel | Drive line, fused 15 A |
| 102 | KM1 2 | DR1 TM1-L1 | 14 | Black | Panel | Drive main power, line |
| 103 | FU2 2 | PS1 L | 14 | Black | Panel | 24 VDC supply line, fused 3 A |
| 150 | J1 N | KM1 3 | 14 | White | Panel | Neutral |
| 150 | KM1 3 | PS1 N | 14 | White | Panel | Neutral to 24 VDC supply |
| 151 | KM1 4 | DR1 TM1-L2 | 14 | White | Panel | Drive main power, neutral |
| 200 | TS-5 (field side) | A1 TB1-1 | 18 | Blue | W2 | Console +24 V |
| 200 | PS1 +V | TS-5 (panel side) | 18 | Blue | Panel | +24 VDC supply |
| 200 | S1 11 | TS-8 (panel side) | 18 | Blue | Panel | +24 V to E-stop |
| 200 | DR1 TM3-1 | TS-6 (panel side) | 18 | Blue | Panel | Drive control power +24 V |
| 200 | DR1 CN1-6 | TS-7 (panel side) | 18 | Blue | Panel | Drive input common |
| 201 | TS-10 (field side) | A1 TB6-3 | 20 | Blue | W3 | Coil circuit after E-stop, to load trip contact |
| 201 | S1 12 | TS-10 (panel side) | 18 | Blue | Panel | Coil circuit after E-stop |
| 202 | TS-11 (field side) | A1 TB6-4 | 20 | Blue | W3 | Coil circuit after load trip |
| 202 | TS-11 (panel side) | KM1 5 | 18 | Blue | Panel | Coil circuit after load trip |
| 202 | KM1 5 | S2 13 | 18 | Blue | Panel | To DRIVE ON button |
| 203 | KM1 6 | S2 14 | 18 | Blue | Panel | Seal-in to button |
| 203 | KM1 A1 | S2 X1 | 18 | Blue | Panel | Coil and lamp |
| 203 | S2 14 | S2 X1 | 18 | Blue | Panel | Link at the button |
| 210 | TS-18 (field side) | A1 TB4-8 | 20 | Blue | W3 | +24 V from console for switches and contacts |
| 210 | TS-19 (field side) | LS1 11 | 20 | Blue | W9 | +24 V to limit switches |
| 210 | LS1 11 | LS2 11 | 20 | Blue | W9 core | Link at the switches |
| 210 | S1 21 | TS-18 (panel side) | 18 | Blue | Panel | +24 V to E-stop signal contact |
| 210 | DR1 CN1-9 | TS-19 (panel side) | 18 | Blue | Panel | +24 V to drive healthy output |
| 211 | TS-16 (field side) | A1 TB4-3 | 20 | Blue | W3 | E-stop released |
| 211 | S1 22 | TS-16 (panel side) | 18 | Blue | Panel | E-stop released |
| 212 | TS-12 (field side) | A1 TB4-1 | 20 | Blue | W3 | UP limit clear |
| 212 | TS-13 (field side) | LS1 12 | 20 | Blue | W9 | UP limit, NC contact |
| 213 | TS-14 (field side) | A1 TB4-2 | 20 | Blue | W3 | DOWN limit clear |
| 213 | TS-15 (field side) | LS2 12 | 20 | Blue | W9 | DOWN limit, NC contact |
| 214 | TS-17 (field side) | A1 TB4-4 | 20 | Blue | W3 | Drive healthy |
| 214 | DR1 CN1-10 | TS-17 (panel side) | 18 | Blue | Panel | Drive healthy |
| 280 | TS-1 (field side) | A1 TB1-2 | 18 | White/blue | W2 | Console 0 V |
| 280 | TS-2 (field side) | A1 TB6-1 | 20 | White/blue | W3 | 0 V to run enable contact |
| 280 | PS1 -V | TS-2 (panel side) | 18 | White/blue | Panel | 0 VDC supply |
| 280 | KM1 A2 | TS-4 (panel side) | 18 | White/blue | Panel | Coil 0 V |
| 280 | S2 X2 | TS-4 (panel side) | 18 | White/blue | Panel | Lamp 0 V |
| 280 | DR1 TM3-2 | TS-3 (panel side) | 18 | White/blue | Panel | Drive control power 0 V |
| 281 | TS-9 (field side) | A1 TB6-2 | 20 | White/blue | W3 | Run enable, to SON interlock |
| 281 | TS-9 (panel side) | KM1 13 | 18 | White/blue | Panel | Run enable to contactor auxiliary |
| 282 | KM1 14 | DR1 CN1-7 | 18 | White/blue | Panel | Servo on. Closed only with K1 and KM1 both closed |
| 300 | A1 TB5-1 | DR1 CN1-1 | 22 | Pair 1 | W4 | Step + |
| 301 | A1 TB5-2 | DR1 CN1-2 | 22 | Pair 1 | W4 | Step - |
| 302 | A1 TB5-3 | DR1 CN1-3 | 22 | Pair 2 | W4 | Direction + |
| 303 | A1 TB5-4 | DR1 CN1-4 | 22 | Pair 2 | W4 | Direction - |
| 310 | LC1 EXC+ | A1 TB2-1 | Maker | Red | W5 | Excitation + |
| 311 | LC1 EXC- | A1 TB2-6 | Maker | Black | W5 | Excitation - |
| 312 | LC1 SIG+ | A1 TB2-3 | Maker | Green | W5 | Signal + |
| 313 | LC1 SIG- | A1 TB2-4 | Maker | White | W5 | Signal - |
| 320 | LP1 REF | A1 TB3-1 | Maker | Brown | W6 | Reference +5 V |
| 321 | LP1 WIP | A1 TB3-2 | Maker | Black | W6 | Wiper |
| 322 | LP1 GND | A1 TB3-3 | Maker | Blue | W6 | Sensor ground |
| W7-U | DR1 TM2-U | M1 U | Maker | Red | W7 | Motor phase U |
| W7-V | DR1 TM2-V | M1 V | Maker | White | W7 | Motor phase V |
| W7-W | DR1 TM2-W | M1 W | Maker | Black | W7 | Motor phase W |

… (16 more rows in the original file)

**Sheet: Panel layout (Curtis)**

| Panel layout, EN-16128 with the 16 in side vertical |   |
|---|---|
| Suggested. Drive size and clearances are from Bulletin 260-E. Sizes of the other parts are typical allowances; lay them out on the subpanel before drilling. |   |
| Check | Result |
| Drive height with 50 mm above and below: 270 mm | Fits 361 mm upright. Does not fit 259 mm on its side |
| Drive depth 175 mm (6.9 in) in an 8.0 in deep box | Fits, about 28 mm to spare less the subpanel standoff. Check connector and cable room in front of the drive |
| Door devices | Keep S1 and S2 off the area in front of the drive |
| 120 V and motor wiring against signal wiring | W4 enters at the drive end and stays out of the 120 V duct, 4 in apart, crossing at right angles (KT-TS-31) |

… (1 more sheets in the original file: Build checks)
