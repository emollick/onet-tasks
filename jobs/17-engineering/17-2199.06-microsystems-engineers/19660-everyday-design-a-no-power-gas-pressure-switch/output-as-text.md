# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WO-26-0738\_GM6\_device\_definition\_sheet.pdf

[Open the file](output/WO-26-0738_GM6_device_definition_sheet.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
LOUP VALLEY MEASUREMENT CO.
Grand Island, Nebraska
TITLE
GM-6 pressure switch die, device definition sheet
WORK ORDER
WO-26-0738
DESIGN
Ravi Robinson
CHECKED / DATE
SHEET
1 of 2
PLAN, seen from the gas side, silicon up
Drawn (mask) dimensions in µm unless noted. Origin at lower left die corner. Plan is in proportion; work from the figures, not by scaling.
LOW
element
cavity R 1,558
recess R 1,588
HIGH
element
cavity R 1,145
recess R 1,175
LOW
COM
HIGH
Pad shelf (glass)
Silicon edge
Common contact
100 × 100
412
3,176  (LOW recess Ø)
400
2,350  (HIGH recess Ø)
412
6,750   finished die, 6.75 mm
0
2,000
3,788
5,163
6,750
X
1,788 pad pitch
1,375 pad pitch
0
300
600
900
2,600
4,600
Y
600
412
3,176  (LOW recess Ø)
412
4,600   finished die, 4.60 mm
Channel 100 wide, vents to shelf
Lead 40 wide
Pads 150 × 150, three
Cavity edge, handle etch (drawn)
Recess edge and channels, glass (hidden)
AuNi5 metal on glass
SECTION through one element and its pad, not to scale
Cut along the lead, far die edge at left. LOW figures first, HIGH in [ ].
gas side
cavity Ø 3,116 [2,290]
recess Ø 3,176 [2,350]
412 [825]
412 [825]
600
4,600
Handle, 400
Buried oxide, 1
Device layer, 15
Glass, 500
Pad
DETAIL at the contact, no pressure, not to scale
Silicon, 15 ± 0.4
Recess floor
moving contact disc Ø 60
fixed contact bump Ø 40
gap 2.0 ± 0.15
0.6
Recess depth =
2.0 + 0.6 + moving
metal thickness.
Cedar Mesa sets it
(open point 2).
Lead, 0.2
LOW
HIGH
Drawn cavity radius
1,558
1,145
Drawn recess radius
1,588
1,175
Center X, Y
2,000, 2,600
5,163, 2,600

--- page 2 of 2 ---
LOUP VALLEY MEASUREMENT CO.
Grand Island, Nebraska
TITLE
GM-6 pressure switch die, device definition sheet
WORK ORDER
WO-26-0738
DESIGN
Ravi Robinson
CHECKED / DATE
SHEET
2 of 2
DIMENSIONS FOR LAYOUT
All in µm unless noted. Drawn = what goes on the mask. Built = what the wafer should measure. Tolerances are Cedar Mesa 3-sigma limits (CM-SG1 Rev 4.1).
1. Wafer and gap
Item
Value
Tolerance
Source
SOI device layer thickness
15
± 0.4
Stock
Contact gap, metal to metal
2.0
± 0.15
Stock
Handle thickness
400
± 10
Stock
Buried oxide
1
Guide fig. 1
Glass thickness
500
Guide fig. 1
Fixed contact top above recess floor
0.6
Guide sec. 3
Lead thickness
0.2
SG.5
2. Elements
Item
LOW
HIGH
Tolerance
Cavity radius, drawn
1,558
1,145
1 µm grid
Cavity radius, built (drawn + 5 etch
bias)
1,563
1,150
± 6
Recess radius, drawn (cavity drawn
+ 30)
1,588
1,175
± 3
Moving contact disc diameter
60
60
Guide
Fixed contact bump diameter
40
40
Guide
Contact center
On element
center
On element
center
± 5 alignment
3. Bond frames and die
Item
Value
Rule
Finished die, X × Y
6,750 × 4,600
7.00 × 5.00 mm max
Pad shelf, full 6,750 edge, Y = 0 to 600
600
SG.3
Silicon outline, X × Y
6,750 × 4,000
Y = 600 to 4,600
LOW recess to left edge
412
400 min
LOW recess to HIGH recess
400
400 min
HIGH recess to right edge
412
400 min
LOW recess to shelf side / far side
412 / 412
400 min
HIGH recess to shelf side / far side
825 / 825
400 min
4. Centers and pads, from lower left die corner
Feature
X
Y
Size
LOW element
2,000
2,600
See table 2
HIGH element
5,163
2,600
See table 2
Pad LOW
2,000
300
150 × 150
Pad COM
3,788
300
150 × 150
Pad HIGH
5,163
300
150 × 150
Common contact to silicon
3,788
900
100 × 100
5. Leads and vents
Run
From
To
Width
LOW lead
2,000, 2,600
2,000, 300
40
HIGH lead
5,163, 2,600
5,163, 300
40
COM lead
3,788, 900
3,788, 300
40
LOW channel and vent
LOW recess
Pad shelf
100
HIGH channel and vent
HIGH recess
Pad shelf
100
COM channel
Common contact
Pad shelf
100
All runs are straight in Y, with the lead centered in its channel at recess depth.
6. What these dimensions give
Result
LOW
HIGH
Closes on rising pressure, nominal (inWC)
4.11
14.01
Opens after a long closed spell, nominal
(inWC)
4.00
not specified
Required setpoint (inWC)
opens 4.0 ± 0.5
closes 14.0 ± 1.75
Expected 3-sigma range (inWC)
3.53 to 4.48
12.43 to 15.65
Contact with no pressure
Open
Open
Pull-up on each line (off die)
10 MΩ, 1%
10 MΩ, 1%
Notes
1.  The +5 µm cavity bias is already taken out. Do not compensate the cavity again.
2.  The recess needs no bias from us. Cedar Mesa compensates it at the mask (guide sec.
4).
3.  The gap is metal to metal, after both metals are down. It is not the glass etch depth.
4.  All X, Y positions are as seen from the gas side with silicon up. The moving contact
disc is on the bond face of the silicon, so check which masks need mirroring.
5.  Silicon and glass edges are flush on three sides. The silicon stops at Y = 600 on the
pad shelf side.
6.  The die is 12 µm a side over the SG.2 minimum frames, as saw margin.
7.  The floor carries Cedar Mesa’s standard stop dimples. Their pattern is not set here.
8.  The COM lead rises from its channel to the bond plane at the common contact. Use
Cedar Mesa’s standard SG.7 detail.
9.  Every setpoint moves with the fourth power of cavity radius: 1 µm more on the drawn
LOW radius lowers it by about 0.01 inWC, and on HIGH by about 0.05 inWC. Please do not
round the radii.
Open points
1.  Header lands (Joseph), before the pads are frozen. GM6-ICD-03 Rev C puts the
shelf along the 7.00 mm edge but the LOW, COM and HIGH lands beside the 5.00 mm
edge. Straight wires to COM and LOW would cross the silicon corner, where the gas boss
seals. This sheet assumes the lands move to face the shelf. Radii, wafer and gap do not
depend on the answer; pads, leads, centers and die outline could.
2.  Recess depth (Cedar Mesa). The guide does not give the moving contact metal
thickness, so the glass etch depth is theirs to set from the 2.0 µm gap.
3.  Dicing tolerance (Cedar Mesa). Not in the guide. The envelope leaves 0.25 mm in
X and 0.40 mm in Y.
Reference documents
PRS-0417 Rev B, pressure switch requirements
CM-SG1 Rev 4.1, Cedar Mesa design guide
GM6-ICD-03 Rev C, header and sense lines
LVM-T-2291, contact coupon data
WO-26-0738 design workbook, source of every figure here
```

## WO-26-0738\_GM6\_die\_design\_workbook.xlsx

[Open the file](output/WO-26-0738_GM6_die_design_workbook.xlsx) · Excel workbook, 78 KB

**Sheet: Summary**

| GM-6 pressure switch die: design workbook |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| WO-26-0738. Requirements PRS-0417 Rev B. Process CM-SG1 Rev 4.1. Header GM6-ICD-03 Rev C. Contact data LVM-T-2291. |   |   |   |   |   |   |   |   |
| Chosen design |   |   |   |   |   |   |   |   |
|   | Item | LOW | HIGH | Unit |   | Die outline | 6.75 × 4.60 mm |   |
|   | SOI device layer thickness | 15 | 15 | µm |   | Selection | PASS: 1 of 16 stock pairs qualify; chosen pair is the smallest |   |
|   | Contact gap, metal to metal | 2 | 2 | µm |   | Pull-up | PASS: R7 and R8 allow 9.6 to 12.7 MΩ |   |
|   | Cavity radius, drawn | 1558 | 1145 | µm |   | Layout rules | PASS |   |
|   | Cavity radius, built nominal | 1563 | 1150 | µm |   |   |   |   |
|   | Recess radius, drawn | 1588 | 1175 | µm |   | To try other setpoints: edit the yellow cells on Inputs, then return here. |   |   |
|   | Center from die corner, X | 2000 | 5163 | µm |   | If Selection turns red, set t and g on Inputs to the pair it names. |   |   |
|   | Center from die corner, Y | 2600 | 2600 | µm |   |   |   |   |
|   | Closing pressure, rising, nominal | 4.1069 | 14.0138 | inWC |   |   |   |   |
|   | Opening pressure after long closed spell, nominal | 3.9981 | n/a | inWC |   |   |   |   |
|   | Pull-up resistor, each line | 10 | 10 | MΩ |   |   |   |   |
| Check against PRS-0417 Rev B |   |   |   |   |   |   |   |   |
| No. | Requirement | Result, low or only | Result, high | Limit, low | Limit, high | Unit | Status | Basis |
| R1 | LOW opens on falling pressure, after a long closed spell | 3.5264 | 4.4827 | 3.5 | 4.5 | inWC | PASS | Nominal 4.00, 3-sigma limits. Least margin 0.017 inWC |
| R2 | HIGH closes on rising pressure | 12.4266 | 15.6466 | 12.25 | 15.75 | inWC | PASS | Nominal 14.01, 3-sigma limits. Least margin 0.10 inWC |
| R3 | Contact force 0.5 inWC past closing | 128.022 | 237.143 | 80 |   | µN | PASS | First figure HIGH element, second LOW; both at the smallest cavity |
| R4 | Closing minus opening, including after proof | 0.2809 | 0.4812 |   | 1 | inWC | PASS | First figure LOW, second HIGH. Worst coupon pull-off; up to 0.71 if a long hold added to it |
| R5 | Diaphragm edge stress at proof pressure | 162.597 | 299.111 |   | 350 | MPa | PASS | First figure HIGH, second LOW. Thin diaphragm, large cavity, no credit for the floor |
| R6 | Setpoint change from orientation and vibration | 0.0055 |   |   | 0.05 | inWC | PASS | Turned over (2 g) plus 2 g vibration |
| R7 | Average current, both lines, worst case | 0.4836 |   |   | 0.5 | µA | PASS | 0.434 µA before the LOW pin leakage is added |
| R8 | Open line voltage over VBAT | 0.7643 |   | 0.7 |   | ×VBAT | PASS | 3.0 to 3.6 V, worst at 3.0 V |
| R9 | Die outline fits header envelope | 4.6 | 6.75 | 5 | 7 | mm | PASS | Envelope 7.00 × 5.00 mm, shelf along the long edge. See open item 1 on wire bonds |
| Also checked |   |   |   |   |   |   |   |   |
|   | LOW has closed again by the lowest normal delivery pressure |   |   | PASS: latest closing 4.59 inWC, lowest delivery 6.0 |   |   |   |   |
|   | HIGH stays open, and reopens, at the highest normal delivery |   |   | PASS: earliest opening 11.95 inWC, highest delivery 8.5 |   |   |   |   |
| Open items |   |   |   |   |   |   |   |   |
| 1. Header lands (Joseph). The ICD plan puts the pad shelf along the 7.00 mm edge but the LOW, COM and HIGH lands beside the 5.00 mm edge, and its section shows the shelf facing them. Straight wires to COM and LOW would cross the silicon corner where the gas boss seals. The lands should move to face … |   |   |   |   |   |   |   |   |
| 2. R1 margin is 0.017 inWC. It passes the 3-sigma rule but with almost nothing spare. The first opening after an overpressure could be as low as 3.44 inWC. The 14-day coupon hold also stands in for months or years closed; longer adhesion growth would lower opening further. |   |   |   |   |   |   |   |   |
| 3. Electrostatic pull-in (Kathryn). With 3.6 V across a perfectly smooth bump, HIGH could close up to 0.45 inWC early, with a low limit of 11.97 against 12.25, and LOW could open up to 0.05 inWC lower. Surface roughness should reduce this. Measure closing on first parts at 3.6 V and at 0.1 V. |   |   |   |   |   |   |   |   |
| 4. Cedar Mesa (Raymond Hunter) to confirm: thickness of the moving contact metal, which sets the etched recess depth; dicing tolerance; cavity to moving contact alignment. None is in the guide. |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = typed input from the source named. Yellow = design choice you can change. Every other sheet reads from here. |   |   |   |   |
| Design choices |   |   |   |   |
| Item | Value | Unit | Source | Note |
| SOI device layer thickness, t | 15 | µm | CM-SG1 sec. 3 stock list | Screen sheet shows which stock pair it recommends; Summary flags a mismatch. |
| Contact gap, metal to metal, g | 2 | µm | CM-SG1 sec. 3 stock list |   |
| Pull-up resistor, both lines | 10 | MΩ | GM6-ICD-03 stock list | Pull-up sheet shows which values pass. |
| Die outline rounds up to the next | 50 | µm | Design choice | Puts the spare width into the outer bond frames as saw margin. |
| Setpoints and requirements (change R1 and R2 here to try others) |   |   |   |   |
| Item | Value | Unit | Source | Note |
| R1  LOW opens, nominal | 4 | inWC | PRS-0417 Rev B, R1 | Opening pressure, falling, after a long closed spell |
| R1  tolerance ± | 0.5 | inWC | PRS-0417 Rev B, R1 |   |
| R2  HIGH closes, nominal | 14 | inWC | PRS-0417 Rev B, R2 | Closing pressure, rising. Rev A value was 12.0. |
| R2  tolerance ± | 1.75 | inWC | PRS-0417 Rev B, R2 |   |
| R3  overpressure beyond closing | 0.5 | inWC | PRS-0417 Rev B, R3 |   |
| R4  closing minus opening, maximum | 1 | inWC | PRS-0417 Rev B, R4 | Also applies after proof pressure |
| R6  orientation and vibration, maximum | 0.05 | inWC | PRS-0417 Rev B, R6 |   |
| R7  average current, maximum | 0.5 | µA | PRS-0417 Rev B, R7 |   |
| Service conditions |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Normal delivery, nominal | 7 | inWC | PRS-0417 sec. 2 |   |
| Normal delivery, minimum | 6 | inWC | PRS-0417 sec. 2 |   |
| Normal delivery, maximum | 8.5 | inWC | PRS-0417 sec. 2 |   |
| Proof pressure | 5 | psi | PRS-0417 sec. 2 |   |
| Temperature, low | -40 | °C | PRS-0417 sec. 2 |   |
| Temperature, high | 60 | °C | PRS-0417 sec. 2 |   |
| Vibration | 2 | g | PRS-0417 sec. 2 |   |
| 1 inWC | 249.1 | Pa | PRS-0417 sec. 4 |   |
| 1 psi | 6895 | Pa | PRS-0417 sec. 4 |   |
| Contact-made resistance limit | 10 | ohm | PRS-0417 sec. 4 |   |
| Foundry process, CM-SG1 Rev 4.1 (all tolerances are 3-sigma) |   |   |   |   |
| Item | Value | Unit | Source | Note |
| Young's modulus, E | 160 | GPa | CM-SG1 sec. 5 |   |
| E tolerance ± | 0.02 |   | CM-SG1 sec. 5 |   |
| Poisson's ratio | 0.22 |   | CM-SG1 sec. 5 |   |
| Silicon density | 2330 | kg/m³ | CM-SG1 sec. 5 |   |
| Residual stress ± | 0.5 | MPa | CM-SG1 sec. 5 | Nominal 0. Includes glass mismatch over temperature. |
| Modulus drift | -60 | ppm/K | CM-SG1 sec. 5 |   |
| Modulus reference temperature | 23 | °C | CM-SG1 sec. 5 |   |
| Working stress limit | 350 | MPa | CM-SG1 sec. 5 | Clamped edge, deep-etched surface |
| Device layer thickness tolerance ± | 0.4 | µm | CM-SG1 sec. 3 |   |
| Contact gap tolerance ± | 0.15 | µm | CM-SG1 sec. 3 |   |
| Fixed contact top above recess floor | 0.6 | µm | CM-SG1 sec. 3 |   |
| Cavity radius bias, built minus drawn | 5 | µm | CM-SG1 sec. 4 |   |
| Cavity radius tolerance ± | 6 | µm | CM-SG1 sec. 4 |   |
| Recess radius tolerance ± | 3 | µm | CM-SG1 sec. 4 |   |
| Alignment, silicon to glass ± | 5 | µm | CM-SG1 sec. 4 |   |
| SG.1 recess radius over drawn cavity radius | 30 | µm | CM-SG1 sec. 6 |   |
| SG.2 bond frame, minimum | 400 | µm | CM-SG1 sec. 6 | From recess edge |
| SG.3 pad shelf width | 600 | µm | CM-SG1 sec. 6 |   |
| SG.4 pad side | 150 | µm | CM-SG1 sec. 6 |   |
| SG.4 pad pitch, minimum | 300 | µm | CM-SG1 sec. 6 |   |
| SG.4 pad to die edge, minimum | 100 | µm | CM-SG1 sec. 6 |   |
| SG.5 lead width | 40 | µm | CM-SG1 sec. 6 |   |
| SG.5 lead channel width | 100 | µm | CM-SG1 sec. 6 |   |
| SG.7 common contact side | 100 | µm | CM-SG1 sec. 6 |   |
| SG.8 mask grid | 1 | µm | CM-SG1 sec. 6 |   |
| Fixed contact bump diameter | 40 | µm | CM-SG1 sec. 2 step 4 |   |
| Moving contact disc diameter | 60 | µm | CM-SG1 sec. 2 step 2 |   |
| Header and sense line, GM6-ICD-03 Rev C |   |   |   |   |

… (13 more rows in the original file)

**Sheet: Contact**

| Contact force and pull-off from LVM-T-2291 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Contact-made force = lowest coupon force at which every contact, at every cycle count, reads 10 ohm or less (PRS-0417 sec. 4). |   |   |   |   |   |   |   |   |   |
| Peak force (µN) | Readings used | Max R, cycle 1 (ohm) | Max R, 1,000 (ohm) | Max R, 10,000 (ohm) | Max R, all (ohm) | Readings above limit | Made at this force and above? | Mean pull-off (µN) | Max pull-off (µN) |
| 10 | 30 | 1000000000 | 1000000000 | 1000000000 | 1000000000 | 30 | no | 5.62 | 7.6 |
| 20 | 30 | 115 | 107 | 144 | 144 | 30 | no | 9.51 | 12.3 |
| 40 | 30 | 22.15 | 22.78 | 27.78 | 27.78 | 28 | no | 11.86 | 14.5 |
| 60 | 30 | 22.39 | 19.76 | 18.82 | 22.39 | 11 | no | 13.2967 | 16.7 |
| 80 | 30 | 6.29 | 6.56 | 6.75 | 6.75 | 0 | yes | 14.6267 | 18.1 |
| 100 | 30 | 3.6 | 3.58 | 3.69 | 3.69 | 0 | yes | 15.5967 | 19.4 |
| 200 | 30 | 2.13 | 2.05 | 2.08 | 2.13 | 0 | yes | 19.0533 | 23.9 |
| 500 | 30 | 1.14 | 1.19 | 1.25 | 1.25 | 0 | yes | 24.84 | 32.3 |
| 1000 | 30 | 0.85 | 0.86 | 0.88 | 0.88 | 0 | yes | 31.1067 | 40.9 |
| 2000 | 30 | 0.7 | 0.72 | 0.72 | 0.72 | 0 | yes | 38.2367 | 46 |
| 5000 | 30 | 0.61 | 0.61 | 0.62 | 0.62 | 0 | yes | 50.2933 | 61.1 |
| 10000 | 30 | 0.58 | 0.58 | 0.58 | 0.58 | 0 | yes | 60.6767 | 76.6 |
| 20000 | 30 | 0.57 | 0.56 | 0.57 | 0.57 | 0 | yes | 75.1733 | 94.4 |
| 50000 | 30 | 0.56 | 0.56 | 0.56 | 0.56 | 0 | yes | 100.657 | 124.5 |
| Results used in the design |   |   |   |   |   |   |   |   |   |
| Contact-made force |   |   |   |   | 80 | µN | 60 µN fails: readings up to 22 ohm |   |   |
| Pull-off after long hold, mean of D01 to D08 |   |   |   |   | 52 | µN | Offsets LOW closing above LOW opening (R1) |   |   |
| Pull-off after long hold, 3 standard deviations |   |   |   |   | 17.4929 | µN | Enters the R1 spread; n = 8 |   |   |
| Pull-off after long hold, largest |   |   |   |   | 61 | µN |   |   |   |
| Mean pull-off at 1,500 µN without hold, interpolated |   |   |   |   | 35.0979 | µN |   |   |   |
| Hold factor (long hold over no hold) |   |   |   |   | 1.4816 | × | Fourteen days is the only hold time tested |   |   |
| Growth exponent of max pull-off with force |   |   |   |   | 0.3018 |   | Only used above 50,000 µN, the top of the coupon data |   |   |
| Pull-off tracks the last peak force, not earlier history: at 1,000 and 10,000 cycles the low-force rows return to their cycle 1 values although each contact had already seen 50,000 µN. |   |   |   |   |   |   |   |   |   |

**Sheet: Screen**

| Wafer and gap selection: all 16 stock pairs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each pair is sized for the R1 and R2 nominals, then tested. Rule: if more than one passes, take the smaller die (PRS-0417 sec. 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| t (µm) | g (µm) | D (N·m) | Stiffening factor | HIGH radius (µm) | LOW radius, pass 1 (µm) | LOW closing (inWC) | LOW radius (µm) | LOW spread (% of closing) | LOW spread R1 (± inWC) | HIGH spread (% of closing) | HIGH spread R2 (± inWC) | Least force R3 (µN) | Largest closing minus opening R4 (inWC) | Edge stress bound R5 (MPa) | LOW recess radius (µm) |
| 5 | 1 | 0 | 1.0195 | 425.468 | 581.948 | 4.7848 | 556.458 | 0.3053 | 1.4893 | 0.3067 | 4.2944 | 17.7079 | 1.7252 | 386.572 | 581 |
| 5 | 1.5 | 0 | 1.0439 | 473.65 | 647.85 | 4.6333 | 624.479 | 0.2843 | 1.3373 | 0.2847 | 3.9864 | 21.9457 | 1.7452 | 485.726 | 649 |
| 5 | 2 | 0 | 1.0781 | 513.084 | 701.787 | 4.5397 | 679.93 | 0.2772 | 1.273 | 0.2765 | 3.8713 | 25.752 | 1.4873 | 574.923 | 705 |
| 5 | 3 | 0 | 1.1757 | 580.258 | 793.666 | 4.422 | 774.015 | 0.2734 | 1.2182 | 0.2706 | 3.7888 | 32.9363 | 1.1629 | 743.456 | 799 |
| 10 | 1 | 0 | 1.0049 | 712.967 | 975.183 | 4.2795 | 958.856 | 0.1991 | 0.8577 | 0.1996 | 2.7944 | 49.7247 | 0.9492 | 261.185 | 984 |
| 10 | 1.5 | 0 | 1.011 | 790.222 | 1080.85 | 4.2275 | 1066.01 | 0.1652 | 0.7028 | 0.1649 | 2.3087 | 61.0846 | 0.7727 | 322.417 | 1091 |
| 10 | 2 | 0 | 1.0195 | 850.936 | 1163.9 | 4.1962 | 1150.05 | 0.152 | 0.6415 | 0.1509 | 2.1123 | 70.8317 | 0.6664 | 374.949 | 1175 |
| 10 | 3 | 0 | 1.0439 | 947.301 | 1295.7 | 4.1583 | 1283.19 | 0.1431 | 0.5974 | 0.1402 | 1.9622 | 87.7827 | 0.7091 | 466.289 | 1308 |
| 15 | 1 | 0 | 1.0022 | 965.705 | 1320.87 | 4.1523 | 1308.59 | 0.1742 | 0.7253 | 0.1744 | 2.4411 | 91.2268 | 0.6824 | 209.623 | 1334 |
| 15 | 1.5 | 0 | 1.0049 | 1069.45 | 1462.77 | 4.1242 | 1451.63 | 0.134 | 0.5543 | 0.1335 | 1.8696 | 111.88 | 0.5564 | 257.725 | 1477 |
| 15 | 2 | 0 | 1.0087 | 1150.28 | 1573.34 | 4.1074 | 1562.95 | 0.1172 | 0.4826 | 0.1159 | 1.623 | 129.432 | 0.4809 | 298.592 | 1588 |
| 15 | 3 | 0 | 1.0195 | 1276.4 | 1745.84 | 4.0872 | 1736.46 | 0.1045 | 0.4281 | 0.1017 | 1.4233 | 159.371 | 0.3906 | 368.284 | 1761 |
| 25 | 1 | 0.0002 | 1.0008 | 1416.06 | 1936.86 | 4.0709 | 1928.37 | 0.1602 | 0.6525 | 0.1601 | 2.2421 | 196.153 | 0.3174 | 159.873 | 1953 |
| 25 | 1.5 | 0.0002 | 1.0018 | 1567.51 | 2144.01 | 4.0578 | 2136.33 | 0.115 | 0.4673 | 0.1146 | 1.6038 | 240.354 | 0.2734 | 196.095 | 2161 |
| 25 | 2 | 0.0002 | 1.0031 | 1684.97 | 2304.67 | 4.05 | 2297.52 | 0.0946 | 0.3835 | 0.0935 | 1.3093 | 277.726 | 0.2471 | 226.714 | 2323 |
| 25 | 3 | 0.0002 | 1.007 | 1866.54 | 2553.01 | 4.0408 | 2546.55 | 0.0776 | 0.3138 | 0.0751 | 1.0518 | 340.805 | 0.2142 | 278.383 | 2572 |
| Screen recommends |   |   |   | Pairs that pass |   |   | 1 |   |   |   |   |   |   |   |   |
|   |   |   |   | t (µm) |   |   | 15 |   |   |   |   |   |   |   |   |
|   |   |   |   | g (µm) |   |   | 2 |   |   |   |   |   |   |   |   |
|   |   |   |   | Smallest passing die (mm²) |   |   | 31.05 |   |   |   |   |   |   |   |   |
| How to read it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spreads are 3-sigma, root sum of squares of thickness, gap, cavity radius, modulus, residual stress and temperature. LOW adds pull-off scatter. The Spread sheet repeats this case by case for the chosen pair. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R5\* uses a diaphragm with no floor or bump under it. That overstates the stress, so R5\* alone would not rule a pair out. In the first-issue screen every R5\* pair also fails R1, R2 or R9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R4 takes the largest coupon pull-off at the force the bump would carry at proof if the floor gave no support. That also overstates it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shelf length if staggered: the shortest 7 mm side possible if HIGH moves up or down inside the 5.00 mm side. For t = 15, g = 3 it is still over 7.00 mm, so staggering does not rescue that pair. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R7 and R8 do not depend on the wafer or gap. R6 is far below its limit for all pairs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sizing**

| Diaphragm sizing for the chosen wafer and gap |   |   |   |   |
|---|---|---|---|---|
| Clamped circular plate. Center deflection w = P·a⁴/(64D). Contact closes when w = g. After closing, bump force F = (πa²/4)·(P − P\_close). |   |   |   |   |
| Quantity | LOW | HIGH | Unit | Formula or basis |
| Plate |   |   |   |   |
| Flexural rigidity, D | 0 | 0 | N·m | E·t³ / 12(1 − ν²) |
| Stiffening at contact | 1.0087 | 1.0087 | × | 1 + 0.488 (g/t)² |
| Target closing pressure and radius |   |   |   |   |
| Pass 1 closing pressure | 4 | 14 | inWC | HIGH is specified on closing, so it needs no pull-off correction |
| Pass 1 radius | 1573.34 | 1150.28 | µm | a = (64·D·g·stiffening / P)^¼ |
| Pass 2 closing pressure | 4.1074 | 14 | inWC | LOW is specified on opening: closing = opening + pull-off/(πa²/4), pull-off after 336 h hold |
| Pass 2 radius | 1562.95 | 1150.28 | µm |   |
| Pass 3 closing pressure | 4.1088 | 14 | inWC | LOW is specified on opening: closing = opening + pull-off/(πa²/4), pull-off after 336 h hold |
| Pass 3 radius | 1562.82 | 1150.28 | µm |   |
| Built cavity radius needed | 1562.82 | 1150.28 | µm |   |
| Mask dimensions |   |   |   |   |
| Cavity radius, DRAWN | 1558 | 1145 | µm | Built radius less the +5 µm etch bias, on the 1 µm grid |
| Recess radius, DRAWN | 1588 | 1175 | µm | Drawn cavity radius + 30 µm (SG.1) |
| Cavity radius, built nominal | 1563 | 1150 | µm | Drawn + 5 µm. All results below use this. |
| Performance at nominal dimensions |   |   |   |   |
| Effective contact area, πa²/4 | 0 | 0 | m² | Bump force per unit of pressure beyond closing |
| Closing pressure, rising | 4.1069 | 14.0138 | inWC |   |
| Bump force held at normal delivery | 1382.77 | 0 | µN | LOW sits near the 1,500 µN of the dwell coupons. HIGH is open. |
| Opening pressure after a long closed spell | 3.9981 | n/a | inWC | R1 nominal |
| R3  Bump force 0.5 inWC past closing | 238.975 | 129.369 | µN |   |
| R3  Same, smallest cavity | 237.143 | 128.022 | µN | Radius at −6 µm |
| After proof pressure |   |   |   |   |
| Bump force at proof, upper bound | 64184.4 | 32182.9 | µN | No credit for the recess floor. See Cross-check for the supported value. |
| Largest pull-off at that force | 134.246 | 124.5 | µN | Worst coupon at the next tested force up; extrapolated above 50,000 µN |
| R4  Closing minus opening after proof | 0.2809 | 0.4812 | inWC | Pull-off / (πa²/4) |
| R4  Same, if a long hold also raised it by the hold factor | 0.4161 | 0.7129 | inWC | Margin check only. The coupons did not test proof and hold together. |
| R5  Edge stress at proof, upper bound | 280.738 | 151.977 | MPa | ¾·P·(a/t)², no bump or floor support |
| R5  Same, thinnest diaphragm and largest cavity | 299.111 | 162.597 | MPa | t −0.4 µm, a +6 µm, plus residual stress |
| Orientation, vibration and dynamics |   |   |   |   |
| R6  Setpoint change | 0.0055 | 0.0055 | inWC | Diaphragm weight per area × (2 g for turning over + 2 g vibration) |
| First resonance | 24.4911 | 45.2409 | kHz | Far above meter vibration, so no amplification |

**Sheet: Spread**

| Setpoint spread, one tolerance at a time |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row moves one parameter to its 3-sigma limit and recomputes the setpoint. Upward and downward shifts are then combined separately by root sum of squares. |   |   |   |   |   |   |   |   |   |   |   |
| Low/high limits at the foot of each block: for closing read columns I and K, for opening J and L. |   |   |   |   |   |   |   |   |   |   |   |
| LOW element: R1 is judged on opening |   |   |   |   |   |   |   |   |   |   |   |
| Case | t (µm) | g (µm) | a (µm) | E (GPa) | σ res (MPa) | Pull-off (µN) | Weight (inWC) | Closing (inWC) | Opening (inWC) | Closing shift | Opening shift |
| Nominal | 15 | 2 | 1563 | 160 | 0 | 52 | 0 | 4.1069 | 3.9981 | 0 | 0 |
| Thickness + | 15.4 | 2 | 1563 | 160 | 0 | 52 | 0 | 4.4423 | 4.3335 | 0.3354 | 0.3354 |
| Thickness − | 14.6 | 2 | 1563 | 160 | 0 | 52 | 0 | 3.7888 | 3.68 | -0.3181 | -0.3181 |
| Gap + | 15 | 2.15 | 1563 | 160 | 0 | 52 | 0 | 4.4208 | 4.312 | 0.3139 | 0.3139 |
| Gap − | 15 | 1.85 | 1563 | 160 | 0 | 52 | 0 | 3.7941 | 3.6853 | -0.3127 | -0.3127 |
| Cavity radius + | 15 | 2 | 1569 | 160 | 0 | 52 | 0 | 4.0444 | 3.9364 | -0.0625 | -0.0616 |
| Cavity radius − | 15 | 2 | 1557 | 160 | 0 | 52 | 0 | 4.1705 | 4.0609 | 0.0637 | 0.0628 |
| Modulus + | 15 | 2 | 1563 | 163.2 | 0 | 52 | 0 | 4.189 | 4.0802 | 0.0821 | 0.0821 |
| Modulus − | 15 | 2 | 1563 | 156.8 | 0 | 52 | 0 | 4.0247 | 3.9159 | -0.0821 | -0.0821 |
| Residual stress, tensile | 15 | 2 | 1563 | 160 | 0.5 | 52 | 0 | 4.2143 | 4.1055 | 0.1075 | 0.1075 |
| Residual stress, compressive | 15 | 2 | 1563 | 160 | -0.5 | 52 | 0 | 3.9994 | 3.8906 | -0.1075 | -0.1075 |
| Cold, modulus drift | 15 | 2 | 1563 | 160.605 | 0 | 52 | 0 | 4.1224 | 4.0136 | 0.0155 | 0.0155 |
| Hot, modulus drift | 15 | 2 | 1563 | 159.645 | 0 | 52 | 0 | 4.0977 | 3.9889 | -0.0091 | -0.0091 |
| Pull-off + | 15 | 2 | 1563 | 160 | 0 | 69.4929 | 0 | 4.1069 | 3.9615 | 0 | -0.0366 |
| Pull-off − | 15 | 2 | 1563 | 160 | 0 | 34.5071 | 0 | 4.1069 | 4.0347 | 0 | 0.0366 |
| Orientation and vibration + | 15 | 2 | 1563 | 160 | 0 | 52 | 0.0055 | 4.1124 | 4.0036 | 0.0055 | 0.0055 |
| Orientation and vibration − | 15 | 2 | 1563 | 160 | 0 | 52 | -0.0055 | 4.1014 | 3.9926 | -0.0055 | -0.0055 |
| Combined, upward |   |   |   |   |   |   |   |   |   | 0.4834 | 0.4847 |
| Combined, downward |   |   |   |   |   |   |   |   |   | -0.4704 | -0.4717 |
| Limits of setpoint, low / high |   |   |   |   |   |   |   | 3.6365 | 3.5264 | 4.5903 | 4.4827 |
| HIGH element: R2 is judged on closing |   |   |   |   |   |   |   |   |   |   |   |
| Case | t (µm) | g (µm) | a (µm) | E (GPa) | σ res (MPa) | Pull-off (µN) | Weight (inWC) | Closing (inWC) | Opening (inWC) | Closing shift | Opening shift |
| Nominal | 15 | 2 | 1150 | 160 | 0 | n/a | 0 | 14.0138 | n/a | 0 | n/a |
| Thickness + | 15.4 | 2 | 1150 | 160 | 0 | n/a | 0 | 15.1583 | n/a | 1.1446 | n/a |
| Thickness − | 14.6 | 2 | 1150 | 160 | 0 | n/a | 0 | 12.9285 | n/a | -1.0853 | n/a |
| Gap + | 15 | 2.15 | 1150 | 160 | 0 | n/a | 0 | 15.0849 | n/a | 1.0712 | n/a |
| Gap − | 15 | 1.85 | 1150 | 160 | 0 | n/a | 0 | 12.9466 | n/a | -1.0671 | n/a |
| Cavity radius + | 15 | 2 | 1156 | 160 | 0 | n/a | 0 | 13.7251 | n/a | -0.2887 | n/a |
| Cavity radius − | 15 | 2 | 1144 | 160 | 0 | n/a | 0 | 14.3101 | n/a | 0.2963 | n/a |
| Modulus + | 15 | 2 | 1150 | 163.2 | 0 | n/a | 0 | 14.294 | n/a | 0.2803 | n/a |
| Modulus − | 15 | 2 | 1150 | 156.8 | 0 | n/a | 0 | 13.7335 | n/a | -0.2803 | n/a |
| Residual stress, tensile | 15 | 2 | 1150 | 160 | 0.5 | n/a | 0 | 14.2123 | n/a | 0.1985 | n/a |
| Residual stress, compressive | 15 | 2 | 1150 | 160 | -0.5 | n/a | 0 | 13.8152 | n/a | -0.1985 | n/a |
| Cold, modulus drift | 15 | 2 | 1150 | 160.605 | 0 | n/a | 0 | 14.0667 | n/a | 0.053 | n/a |
| Hot, modulus drift | 15 | 2 | 1150 | 159.645 | 0 | n/a | 0 | 13.9826 | n/a | -0.0311 | n/a |
| Pull-off + | 15 | 2 | 1150 | 160 | 0 | n/a | 0 | 14.0138 | n/a | 0 | n/a |
| Pull-off − | 15 | 2 | 1150 | 160 | 0 | n/a | 0 | 14.0138 | n/a | 0 | n/a |
| Orientation and vibration + | 15 | 2 | 1150 | 160 | 0 | n/a | 0.0055 | 14.0193 | n/a | 0.0055 | n/a |
| Orientation and vibration − | 15 | 2 | 1150 | 160 | 0 | n/a | -0.0055 | 14.0082 | n/a | -0.0055 | n/a |
| Combined, upward |   |   |   |   |   |   |   |   |   | 1.6328 |   |
| Combined, downward |   |   |   |   |   |   |   |   |   | -1.5871 |   |
| Limits of setpoint, low / high |   |   |   |   |   |   |   | 12.4266 |   | 15.6466 |   |
| Temperature is worst at cold; both ends are carried because only one can act upward and one downward. Alignment of ±5 µm moves the bump off center by too little to matter (shift in deflection about 0.002%). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pull-up**

| Pull-up resistor |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Worst case at normal delivery: LOW closed, HIGH open. R7 at 3.6 V with R low. R8 with every leakage pulling the open line down and R high. |   |   |   |   |   |   |   |   |   |
| R pull-up (MΩ) | LOW line, closed: VBAT/R (µA) | HIGH line, open: leakage (µA) | LOW pin leakage (µA) | Total worst case, R7 (µA) | Open line at 3.0 V (V) | Needed at 3.0 V (V) | Open line / VBAT, worst | R7 and R8 | Open line at 3.6 V (V) |
| 4.7 | 0.7737 | 0.07 | 0.05 | 0.8937 | 2.6677 | 2.1 | 0.8892 | FAIL R7 | 3.2677 |
| 6.8 | 0.5348 | 0.07 | 0.05 | 0.6548 | 2.5192 | 2.1 | 0.8397 | FAIL R7 | 3.1192 |
| 8.2 | 0.4435 | 0.07 | 0.05 | 0.5635 | 2.4203 | 2.1 | 0.8068 | FAIL R7 | 3.0203 |
| 10 | 0.3636 | 0.07 | 0.05 | 0.4836 | 2.293 | 2.1 | 0.7643 | PASS | 2.893 |
| 15 | 0.2424 | 0.07 | 0.05 | 0.3624 | 1.9395 | 2.1 | 0.6465 | FAIL R8 | 2.5395 |
| 22 | 0.1653 | 0.07 | 0.05 | 0.2853 | 1.4446 | 2.1 | 0.4815 | FAIL R8 | 2.0446 |
| Chosen value |   |   |   |   |   |   |   |   |   |
| Total worst-case current, R7 |   |   |   | 0.4836 | µA |   |   |   |   |
| Same without the LOW pin leakage |   |   |   | 0.4336 | µA |   |   |   |   |
| Open line / VBAT, worst, R8 |   |   |   | 0.7643 |   |   |   |   |   |
| Lowest R allowed by R7 |   |   |   | 9.5694 | MΩ |   |   |   |   |
| Highest R allowed by R8 |   |   |   | 12.7298 | MΩ |   |   |   |   |
| LOW pin leakage is included because the pin can source it from the cell through the closed contact. 8.2 MΩ fails R7 with or without it. |   |   |   |   |   |   |   |   |   |
| A closed contact reads low with room to spare: even 1,000 ohm in the contact and silicon path gives under 1 mV at the pin. |   |   |   |   |   |   |   |   |   |

**Sheet: Layout**

| Die layout |   |   |   |   |
|---|---|---|---|---|
| Origin is the lower left corner of the die, seen from the gas side with silicon up and the pad shelf at the bottom (y = 0). Drawn dimensions, µm. |   |   |   |   |
| Outline |   |   |   |   |
| Item | X or value | Y | Unit | Basis |
| Least die size allowed by the rules | 6726 | 4576 | µm | Elements side by side; shelf along the long edge |
| Finished die outline | 6750 | 4600 | µm | Rounded up; spare goes to the outer bond frames |
| Silicon edge above pad shelf |   | 600 | µm | SG.3 |
| Centers |   |   |   |   |
| Item | X or value | Y | Unit | Basis |
| LOW element | 2000 | 2600 | µm |   |
| HIGH element | 5163 | 2600 | µm | On the LOW centerline |
| Pad LOW | 2000 | 300 | µm | Straight below its element, so leads do not cross |
| Pad COM | 3788 | 300 | µm | Below the frame between the recesses |
| Pad HIGH | 5163 | 300 | µm |   |
| Common contact to silicon | 3788 | 900 | µm | In the bond frame above pad COM; 100 × 100 µm |
| Layout rule check |   |   |   |   |
| Rule | Value | Limit | Unit | Result |
| SG.2 frame, LOW recess to left silicon edge | 412 | 400 | µm | PASS |
| SG.2 frame, LOW recess to HIGH recess | 400 | 400 | µm | PASS |
| SG.2 frame, HIGH recess to right silicon edge | 412 | 400 | µm | PASS |
| SG.2 frame, larger recess to shelf-side silicon edge | 412 | 400 | µm | PASS |
| SG.2 frame, larger recess to far silicon edge | 412 | 400 | µm | PASS |
| SG.4 least pad pitch | 1375 | 300 | µm | PASS |
| SG.4 least pad edge to die edge | 225 | 100 | µm | PASS |
| Common contact edge to nearest recess | 808.463 | 100 | µm | PASS |
| Handle edge inside recess edge, all tolerances adverse | 11 | 0 | µm | PASS |
| Bump stays on 60 µm disc, radial room against alignment | 10 | 5 | µm | PASS |
| R9 die along shelf edge | 6.75 | 7 | mm | PASS |
| R9 die, other side | 4.6 | 5 | mm | PASS |
| All layout rules |   |   |   | PASS |
| Fallback: shelf on the short edge, facing the header lands |   |   |   |   |
| Item | Along 7.00 | Along 5.00 | Unit | Basis |
| Elements side by side | 7.326 | 3.976 | mm | Too long for 7.00 mm |
| Elements staggered to use the full 5.00 mm | 6.9807 | 5 | mm | Same diaphragms, all frames at the 400 µm minimum. Only needed if the header lands cannot move (Summary, open item 1). |

**Sheet: Cross-check**

| Cross-check of the closed-form results |   |   |   |   |
|---|---|---|---|---|
| Independent finite element model of the chosen design: axisymmetric large-deflection plate with contact on the bump and the recess floor. Typed values; they do NOT update if you change the inputs. |   |   |   |   |
| Quantity | LOW | HIGH | Unit | Comment |
| Closing pressure, finite element | 4.11 | 14.025 | inWC | Nominal built radii 1,563 and 1,150 µm, t = 15, g = 2.0 |
| Closing pressure, closed form, first issue | 4.107 | 14.014 | inWC | Agrees within 0.2% |
| Shift for +0.5 MPa residual stress, finite element | 0.11 | 0.202 | inWC | Closed form on Spread: +0.107 and +0.199 |
| Bump force 0.5 inWC past closing, finite element | 238 | 128 | µN | Closed form: 239 and 129 |
| Pressure at which the diaphragm first rests on the floor | 20 | 60 | inWC | Well above normal delivery, so the floor plays no part in R1, R2 or R3 |
| Bump force at proof, moving metal 0 µm thick | 12300 | 12500 | µN | Closed-form bounds were 64,200 and 32,200 |
| Bump force at proof, moving metal 1 µm thick | 20200 | 24600 | µN | The guide does not give this thickness, so both ends of a likely range are shown |
| Edge stress at proof, worse of the two | 80 | 77 | MPa | Closed-form bounds were 281 and 152. R5 limit is 350 |
| Stress over the bump, gas side, moving metal 0 µm thick | 85 | 88 | MPa | Local bending over the bump at any pressure up to proof |
| Stress over the bump, gas side, moving metal 1 µm thick | 153 | 185 | MPa | Below 350 MPa, which the guide sets for the clamped edge |
| Electrostatic pull-in at the bump, upper bound (live) |   |   |   |   |
| Not in any source document. An open contact has the full cell voltage across it. A perfectly smooth, flat bump would be pulled in just before it touches. |   |   |   |   |
| Quantity | LOW | HIGH | Unit | Basis |
| Center stiffness | 972.994 | 1797.35 | N/m | 16πD/a² |
| Gap at which 3.6 V pulls the bump in | 79.3791 | 64.6942 | nm | 1.5·(ε₀·A·V²/k)^⅓ |
| Closing pressure lower by, at most | 0.163 | 0.4533 | inWC | Roughness of the metal keeps the surfaces apart and reduces this, possibly to nothing |
| Opening pressure lower by, at most | 0.0528 | 0 | inWC | The diaphragm must spring past the pull-in gap to stay open. LOW after a long hold; HIGH after proof. |
| Lowest closing pressure if that applied in full | 3.4735 | 11.9733 | inWC | Compare HIGH with the low limit of R2. This is why open item 3 asks for a test. |
| First opening of LOW after an overpressure (live) |   |   |   |   |
| Quantity | LOW |   | Unit | Basis |
| Largest pull-off with floor support | 94.4 |   | µN | 20,000 µN coupon row, which covers the 12,000 to 20,000 µN LOW bump force found above |
| First opening, nominal | 3.9093 |   | inWC | If pressure returns to normal without LOW opening, the next opening carries the proof pull-off |
| First opening, low limit | 3.4376 |   | inWC | One event. After LOW has opened once the coupons show pull-off goes back to normal. |

**Sheet: Coupon data**

| Coupon data, copied from LVM-T-2291 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are as received. Column I = 1 if used. C07 cycle 1 is replaced by C07R, as the report asks. Column J reads OPEN as 1E+09 ohm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Dwell, 336 h at 1,500 µN |   |   |   |   |   |
| Run | Contact | Cycle | Date | Peak force (uN) | R closed (ohm) | Pull-off (uN) | Remark | Use | R, numeric | Contact | Hold force (µN) | Hold start | Hold time (h) | R at release (ohm) | Pull-off after hold (µN) |
| 1 | C01 | 1 | 2026-05-18 | 10 | 122 | 4.6 |   | 1 | 122 | D01 | 1500 | 2026-06-01 | 336 | 0.75 | 49 |
| 1 | C01 | 1 | 2026-05-18 | 20 | 86.49 | 8.5 |   | 1 | 86.49 | D02 | 1500 | 2026-06-01 | 336 | 0.73 | 55 |
| 1 | C01 | 1 | 2026-05-18 | 40 | 16.12 | 11.4 |   | 1 | 16.12 | D03 | 1500 | 2026-06-01 | 336 | 0.81 | 43 |
| 1 | C01 | 1 | 2026-05-18 | 60 | 5.13 | 11.4 |   | 1 | 5.13 | D04 | 1500 | 2026-06-01 | 336 | 0.94 | 57 |
| 1 | C01 | 1 | 2026-05-18 | 80 | 4.32 | 13.8 |   | 1 | 4.32 | D05 | 1500 | 2026-06-01 | 336 | 0.97 | 61 |
| 1 | C01 | 1 | 2026-05-18 | 100 | 2.49 | 13.6 |   | 1 | 2.49 | D06 | 1500 | 2026-06-01 | 336 | 0.86 | 47 |
| 1 | C01 | 1 | 2026-05-18 | 200 | 1.58 | 15.5 |   | 1 | 1.58 | D07 | 1500 | 2026-06-01 | 336 | 0.92 | 54 |
| 1 | C01 | 1 | 2026-05-18 | 500 | 1.06 | 21.9 |   | 1 | 1.06 | D08 | 1500 | 2026-06-01 | 336 | 1.02 | 50 |
| 1 | C01 | 1 | 2026-05-18 | 1000 | 0.75 | 28.3 |   | 1 | 0.75 |   |   |   |   |   |   |
| 1 | C01 | 1 | 2026-05-18 | 2000 | 0.65 | 36.4 |   | 1 | 0.65 |   |   |   |   |   |   |
| 1 | C01 | 1 | 2026-05-18 | 5000 | 0.59 | 40.2 |   | 1 | 0.59 |   |   |   |   |   |   |
| 1 | C01 | 1 | 2026-05-18 | 10000 | 0.57 | 52.9 |   | 1 | 0.57 |   |   |   |   |   |   |
| 1 | C01 | 1 | 2026-05-18 | 20000 | 0.56 | 72.7 |   | 1 | 0.56 |   |   |   |   |   |   |
| 1 | C01 | 1 | 2026-05-18 | 50000 | 0.55 | 85.6 |   | 1 | 0.55 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 10 | 66.07 | 6.8 |   | 1 | 66.07 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 20 | 24.7 | 10.1 |   | 1 | 24.7 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 40 | 12.38 | 11.2 |   | 1 | 12.38 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 60 | 6.45 | 11.9 |   | 1 | 6.45 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 80 | 5.68 | 15 |   | 1 | 5.68 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 100 | 2.77 | 13.9 |   | 1 | 2.77 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 200 | 1.84 | 20.3 |   | 1 | 1.84 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 500 | 0.96 | 26.2 |   | 1 | 0.96 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 1000 | 0.77 | 28 |   | 1 | 0.77 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 2000 | 0.65 | 35.9 |   | 1 | 0.65 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 5000 | 0.6 | 49.3 |   | 1 | 0.6 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 10000 | 0.58 | 57.3 |   | 1 | 0.58 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 20000 | 0.56 | 71.2 |   | 1 | 0.56 |   |   |   |   |   |   |
| 2 | C02 | 1 | 2026-05-18 | 50000 | 0.56 | 107.2 |   | 1 | 0.56 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 10 | OPEN | 4.2 |   | 1 | 1000000000 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 20 | 54.99 | 9.2 |   | 1 | 54.99 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 40 | 22.15 | 12 |   | 1 | 22.15 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 60 | 22.39 | 14.6 |   | 1 | 22.39 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 80 | 5.06 | 14.5 |   | 1 | 5.06 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 100 | 3.38 | 16.9 |   | 1 | 3.38 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 200 | 1.95 | 17.5 |   | 1 | 1.95 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 500 | 1.04 | 23.7 |   | 1 | 1.04 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 1000 | 0.85 | 29.1 |   | 1 | 0.85 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 2000 | 0.67 | 37.4 |   | 1 | 0.67 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 5000 | 0.59 | 54.5 |   | 1 | 0.59 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 10000 | 0.58 | 58.2 |   | 1 | 0.58 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 20000 | 0.56 | 70.4 |   | 1 | 0.56 |   |   |   |   |   |   |
| 3 | C03 | 1 | 2026-05-18 | 50000 | 0.56 | 95.8 |   | 1 | 0.56 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 10 | 52.46 | 5.3 |   | 1 | 52.46 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 20 | 53.49 | 7.6 |   | 1 | 53.49 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 40 | 11.18 | 10.9 |   | 1 | 11.18 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 60 | 10.41 | 11.5 |   | 1 | 10.41 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 80 | 6.29 | 11.4 |   | 1 | 6.29 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 100 | 2.96 | 13.8 |   | 1 | 2.96 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 200 | 1.5 | 16.3 |   | 1 | 1.5 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 500 | 0.91 | 22.8 |   | 1 | 0.91 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 1000 | 0.78 | 28.1 |   | 1 | 0.78 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 2000 | 0.67 | 31.1 |   | 1 | 0.67 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 5000 | 0.6 | 40.8 |   | 1 | 0.6 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 10000 | 0.57 | 51.8 |   | 1 | 0.57 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 20000 | 0.56 | 62.4 |   | 1 | 0.56 |   |   |   |   |   |   |
| 4 | C04 | 1 | 2026-05-18 | 50000 | 0.55 | 87.5 |   | 1 | 0.55 |   |   |   |   |   |   |

… (378 more rows in the original file)
