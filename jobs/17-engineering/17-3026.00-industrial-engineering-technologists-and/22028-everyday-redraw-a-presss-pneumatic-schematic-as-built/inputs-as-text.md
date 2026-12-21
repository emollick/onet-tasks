# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HS-2\_sequence\_and\_timing.xlsx

[Open the file](inputs/HS-2_sequence_and_timing.xlsx) · Excel workbook, 9 KB

**Sheet: IO list**

| HS-2 handle set press  PLC outputs, steps and cycle timing |   |   |
|---|---|---|
| From the program in the PLC, K. Schmidt, 7/9/2026 |   |   |
| Address | Tag | Function |
| I:0/0 | PB1 | Left palm button |
| I:0/1 | PB2 | Right palm button |
| I:0/2 | ESR | E-stop relay OK |
| I:0/3 | PS1 | Air pressure OK |
| I:0/4 | LS1 | CYL-1 clamp out (closed) |
| I:0/5 | LS2 | CYL-2 push out (handle seated) |
| I:0/6 | LS3 | CYL-2 push back |
| I:0/7 | LS4 | CYL-3 crimp down |
| I:0/8 | LS5 | CYL-3 crimp up |
| I:0/9 | LS6 | CYL-1 clamp back (open) |
| O:0/0 | SV1-14 | Clamp close |
| O:0/1 | SV1-12 | Clamp open |
| O:0/2 | SV2-14 | Push out |
| O:0/3 | SV2-12 | Push back |
| O:0/4 | SV3-14 | Crimp down |
| O:0/5 | SV4-14 | Eject out |
| O:0/6 | SV5-14 | Blow-off |
| O:0/7 |   | Spare |
| O:0/8 | PL1 | Cycle light |

**Sheet: Steps**

| HS-2 handle set press  PLC outputs, steps and cycle timing |   |   |   |   |
|---|---|---|---|---|
| Outputs not listed for a step are off in that step. |   |   |   |   |
| Step | Name | Outputs on | Step ends when | Remarks |
| 0 | Home | none | Both palm buttons, with LS3, LS5, LS6, PS1 and ESR made | All cylinders back |
| 1 | Clamp | SV1-14 | LS1 |   |
| 2 | Push handle | SV2-14 | LS2 |   |
| 3 | Crimp | SV2-14, SV3-14 | LS4, then T1 = 0.30 s | Buttons can be let go after LS4 |
| 4 | Crimp up | SV2-14 | LS5 | Push stays on to hold the handle |
| 5 | Push back | SV2-12 | LS3 |   |
| 6 | Unclamp | SV1-12 | LS6 |   |
| 7 | Eject and blow off | SV4-14, SV5-14 | T2 = 0.50 s |   |
| 8 | Blow off | SV5-14 | T3 = 0.40 s, then step 0 | CYL-4 springs back |

**Sheet: Timing**

| HS-2 handle set press  PLC outputs, steps and cycle timing |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Seconds from both palm buttons down. PLC trend on the laptop, except CYL-4 back, which is off phone video. K. Schmidt, 7/9/2026, 2 in. flat sash brush, B. Patterson running. |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | LS1 on (clamped) | LS2 on (seated) | LS4 on (crimp down) | SV3-14 off | LS5 on (crimp up) | LS3 on (push back) | LS6 on (unclamped) | SV4-14 off | CYL-4 back | SV5-14 off | Remarks |
| 1 | 0.41 | 1.14 | 1.81 | 2.11 | 2.46 | 3.09 | 3.47 | 3.97 | 4.25 | 4.37 |   |
| 2 | 0.41 | 1.14 | 1.78 | 2.08 | 2.4 | 2.97 | 3.35 | 3.85 | 4.13 | 4.25 |   |
| 3 | 0.42 | 1.13 | 1.79 | 2.09 | 2.43 | 3.04 | 3.41 | 3.91 | 4.2 | 4.31 |   |
| 4 | 0.42 | 1.19 | 1.81 | 2.11 | 2.44 | 3.07 | 3.47 | 3.97 | 4.26 | 4.37 |   |
| 5 | 0.41 | 1.17 | 1.83 | 2.13 | 2.47 | 3.09 | 3.46 | 3.96 | 4.22 | 4.36 |   |
| 6 | 0.4 |   |   |   |   |   |   |   |   |   | Handle cocked in the V, hit E-stop. Not a good cycle. |
| 7 | 0.42 | 1.15 | 1.79 | 2.09 | 2.44 | 3.05 | 3.42 | 3.92 | 4.18 | 4.32 |   |
| 8 | 0.4 | 1.16 | 1.83 | 2.13 | 2.46 | 3.08 | 3.46 | 3.96 | 4.24 | 4.36 |   |
| 9 | 0.4 | 1.14 | 1.81 | 2.11 | 2.43 | 3.02 | 3.37 | 3.87 | 4.16 | 4.27 |   |
| 10 | 0.41 | 1.15 | 1.82 | 2.12 | 2.48 | 3.11 | 3.46 | 3.96 | 4.26 | 4.36 |   |
| 11 | 0.41 | 1.12 | 1.8 | 2.1 | 2.43 | 3.02 | 3.4 | 3.9 | 4.18 | 4.3 |   |
| 12 | 0.41 | 1.17 | 1.84 | 2.14 | 2.45 | 3.04 | 3.39 | 3.89 | 4.15 | 4.29 |   |

## HS-2\_walkdown\_2026-07-08.xlsx

[Open the file](inputs/HS-2_walkdown_2026-07-08.xlsx) · Excel workbook, 9 KB

**Sheet: Components**

| HS-2 handle set press (asset M-114)  air system walkdown |   |   |   |   |   |
|---|---|---|---|---|---|
| K. Schmidt, 7/8/2026. Traced with air off, then checked by jogging each valve by hand override. |   |   |   |   |   |
| Tag | What it is | Make / model on plate | Where | Size / setting | Remarks |
| V1 | Lockout valve, main | Kestrel KLV-12 | On the drop, left rear post | 1/2 NPT | Original. Exhausts out the bottom port. |
| F1 | Filter | Kestrel KF-12-A | FRL bracket | 5 micron, auto drain | Drain works. |
| R1 | Regulator, main, w/ gauge G1 | Kestrel KR-12-G | FRL bracket | Reads 85 psi | Print says 80. It has been run at 85 for years. |
| L1 | Lubricator | (gone) | FRL bracket |   | Taken out 2016. Straight spacer in its place. |
| DB1 | Distribution block, 1 in, 4 out | Alum. block, no plate | Below FRL | In 1/2 NPT | Added 2014. Outlet 4 is plugged. |
| PS1 | Pressure switch | Kestrel KPS-1 | Gauge port on DB1 | Set 65 psi falling | Added 2014. Wired to PLC. |
| R2 | Regulator, clamp, w/ gauge G2 | Kestrel KR-14-G | Next to SV1, inside left guard | Reads 45 psi | Added 2014, was denting ferrules. |
| SV1 | Clamp valve | Kestrel K4-D-24D-38 | Own sub-base inside left guard | 24 VDC | Changed 2014. Used to be on M1 sta 1. Mufflers MF3 in port 3, MF4 in port 5. |
| M1 | Manifold, 4 station | Kestrel K4M-4 | Rear panel |   | Original. Sta 1 has a blank plate (K4M-BLK). Muffler MF1 on the 3 gallery, MF2 on the 5 gallery. |
| SV2 | Handle push valve, M1 sta 2 | Kestrel K4-E-24D-38M | Rear panel | 24 VDC | Changed 2018. |
| SV3 | Crimp valve, M1 sta 3 | Kestrel K4-S-24D-38M | Rear panel | 24 VDC | Same type as original. |
| SV4 | Eject valve, M1 sta 4 | Kestrel K4-S-24D-38M | Rear panel | 24 VDC | Port 2 plugged, same as print. |
| SV5 | Blow-off valve | Kestrel K2-NC-24D-14 | Under nest | 24 VDC | Added 2019, blows loose bristle off the nest. |
| POC1 | Pilot check, clamp | Kestrel KPC-38-B | Inside left guard | 3/8 NPT | Added 2014 with the clamp valve. Bleed button faces the operator side. |
| FC1 | Speed control, CYL-1 cap end | Kestrel KFC-O-14 | In cyl port |   |   |
| FC2 | Speed control, CYL-1 rod end | Kestrel KFC-O-14 | In cyl port |   |   |
| FC3 | Speed control, CYL-2 cap end | Kestrel KFC-O-14 | In cyl port |   |   |
| FC4 | Speed control, CYL-2 rod end | Kestrel KFC-O-14 | In cyl port |   |   |
| FC5 | Speed control, CYL-3 rod end | Kestrel KFC-O-38 | In cyl port |   |   |
| FC6 | Speed control, CYL-3 cap end | (gone) |   |   | Came off when QE1 went on. |
| FC7 | Speed control, CYL-4 cap end | Kestrel KFC-I-18 | In cyl port |   |   |
| QE1 | Quick exhaust, CYL-3 cap end | Kestrel KQE-38 | Nippled right on the cyl port |   | Added 2018 to speed up the ram return. Muffler MF5 on EXH. |
| NV1 | Needle valve, blow-off | Kestrel KNV-14 | Under nest | About 2 turns open | Added 2019. |
| NZ1 | Blow-off nozzle | 1/8 copper, flattened end | At nest |   | Added 2019. |
| CYL-1 | Ferrule clamp | Kestrel KC-200-1.00-DM | Left side of nest |   | LS6 at cap end, LS1 at rod end |
| CYL-2 | Handle push | Kestrel KC-150-6.00-DM | Front rail |   | LS3 at cap end, LS2 at rod end |
| CYL-3 | Crimp ram | Kestrel KC-400-2.00-DM | Top plate, rod down |   | LS5 at cap end, LS4 at rod end |
| CYL-4 | Eject | Kestrel KC-075-3.00-SR | Right side of nest |   | No switches. Breather in rod end port. |
| MF1 to MF5 | Mufflers | Kestrel KM | See SV1, M1, QE1 |   |   |

**Sheet: Tubing**

| HS-2 handle set press (asset M-114)  air system walkdown |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| K. Schmidt, 7/8/2026. Traced with air off, then checked by jogging each valve by hand override. |   |   |   |   |   |   |
| Size is nylon tube OD, inches. Marker is the number on the old yellow tag, if there is one. |   |   |   |   |   |   |
| Line | From | To | Size | Color | Marker | Remarks |
| a | Shop air drop | V1 port 1 | 1/2 pipe |   |   | Pipe |
| b | V1 port 2 | F1 in | 1/2 nipple |   |   |   |
| c | F1 out | R1 in | Modular |   |   | Bolted together |
| d | R1 out | DB1 in | 1/2 nipple |   |   | Through spacer where L1 was |
| 1 | DB1 outlet 1 | M1 port 1 | 1/2 | Black | 1 | Left end of manifold |
| 2 | DB1 outlet 2 | R2 in | 3/8 | Blue | none |   |
| 3 | DB1 outlet 3 | SV5 port 1 | 3/8 | Blue | none |   |
|   | DB1 outlet 4 | Plug |   |   |   |   |
| 4 | R2 out | SV1 port 1 | 3/8 | Blue | none |   |
| 5 | SV1 port 4 | POC1 IN | 3/8 | Yellow | 2 | Old tube 2, cut and reused |
| 6 | POC1 OUT | FC1 at CYL-1 cap | 3/8 | Yellow | 2 |   |
| 7 | SV1 port 2 | FC2 at CYL-1 rod | 3/8 | Green | 3 | Tee about 4 in from SV1 |
| 8 | Tee in line 7 | POC1 P | 1/4 | Clear | none |   |
| 9 | SV2 port 4 | FC3 at CYL-2 cap | 3/8 | Yellow | 4 |   |
| 10 | SV2 port 2 | FC4 at CYL-2 rod | 3/8 | Green | 5 |   |
| 11 | SV3 port 4 | QE1 IN | 1/2 | Yellow | none | Bigger tube went in with QE1. Marker 6 is gone. |
| 12 | SV3 port 2 | FC5 at CYL-3 rod | 3/8 | Green | 7 |   |
| 13 | SV4 port 4 | FC7 at CYL-4 cap | 1/4 | Yellow | 8 |   |
|   | SV4 port 2 | Plug |   |   |   |   |
| 14 | SV5 port 2 | NV1 | 1/4 | Clear | none |   |
| 15 | NV1 | NZ1 | 1/4 | Clear | none |   |

## HS2-P-001\_RevA\_2009.pdf

[Open the file](inputs/HS2-P-001_RevA_2009.pdf) · PDF, 187 KB

1 drawn or scanned page (187 KB).

## Kestrel\_catalog\_pages.pdf

[Open the file](inputs/Kestrel_catalog_pages.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
K4 and K2 Solenoid Valves
KESTREL PNEUMATICS
Kestrel Pneumatics  Stock Catalog 24
Page 41
How to read the model number
K4 - D - 24D - 38
K4   series          D   function, see table          24D   24 VDC coil (120A = 120 VAC)
38   body ports: 14 = 1/4 NPT, 38 = 3/8 NPT
Suffix M = manifold mount, ports 1, 3 and 5 in the base
Function codes
Code
Function
Coils off
14 on
12 on
S
5/2 single solenoid, spring return
1>2, 4>5, 3 blocked
1>4, 2>3, 5 blocked
no coil
D
5/2 double solenoid, detented
stays in last position
1>4, 2>3, 5 blocked
1>2, 4>5, 3 blocked
C
5/3 double solenoid, spring centered, closed center
all ports blocked
1>4, 2>3, 5 blocked
1>2, 4>5, 3 blocked
E
5/3 double solenoid, spring centered, exhaust center
4>5, 2>3, 1 blocked
1>4, 2>3, 5 blocked
1>2, 4>5, 3 blocked
P
5/3 double solenoid, spring centered, pressure center
1>4, 1>2, 3 and 5 blocked
1>4, 2>3, 5 blocked
1>2, 4>5, 3 blocked
S
14
4
2
5
1
3
D
14
12
4
2
5
1
3
C
14
12
4
2
5
1
3
E
14
12
4
2
5
1
3
P
14
12
4
2
5
1
3
Two position valves are drawn with the piping on
the position reached with 12 (or the spring) acting.
Three position valves are drawn at center.
K4 data
Item
Value
Pilot
Internal, air piloted. Non-locking manual override on each coil.
Working pressure
S and D: 25 to 150 psi.   C, E, P: 35 to 150 psi.
Flow
14 body Cv 1.0.   38 body Cv 1.8.
Lubrication
Not required.
Manifolds
K4M-n, n = number of stations. Common 1, common 3, common 5. Blank station: K4M-BLK.
K2 two port valves
Model
Function
K2-NC-24D-14
2/2 normally closed, single solenoid, spring return, direct acting. Coil off: 1 blocked. Coil on: 1>2. 1/4 NPT.
K2-NO-24D-14
2/2 normally open, single solenoid, spring return, direct acting. Coil off: 1>2. Coil on: 1 blocked. 1/4 NPT.

--- page 2 of 3 ---
Flow Controls, Checks and Air Preparation
KESTREL PNEUMATICS
Kestrel Pneumatics  Stock Catalog 24
Page 58
Speed controls and needle valves
Model
Type
Function
KFC-O-xx
Speed control, meter-out
Free flow tube to cylinder. Metered flow cylinder to tube. Screws into cylinder port.
KFC-I-xx
Speed control, meter-in
Metered flow tube to cylinder. Free flow cylinder to tube. Screws into cylinder port.
KNV-xx
Needle valve, in line
Metered flow both directions. No check.
xx = port size: 14 = 1/4 NPT, 38 = 3/8 NPT, 12 = 1/2 NPT, 18 = 1/8 NPT. Use meter-in on single acting cylinders.
KFC-O, cylinder at top
KFC-I, cylinder at top
KNV
Pilot operated check, KPC
Ports: IN (valve side), OUT (cylinder side), P (pilot).
Free flow IN to OUT.
OUT to IN is blocked until P is pressurized. Pilot ratio 4:1.
Suffix B: push button bleed. Pressing the button vents the
OUT side to atmosphere.
KPC-38-B = 3/8 NPT with bleed button.
OUT
IN
P
Quick exhaust, KQE
Ports: IN (valve side), CYL, EXH.
Pressure at IN: IN to CYL open, EXH closed.
IN vented: CYL to EXH open, IN closed.
Mount directly on the cylinder port.
IN
EXH
CYL
Air preparation and safety
Model
Description
KLV-12
Lockout valve, 3 port 2 position manual slide, detented, padlock in closed position. Open 1>2. Closed 2>3, 1 blocked.
KF-12-A
Filter, 5 micron, automatic drain, 1/2 NPT
KR-12-G
Regulator, relieving, reverse flow, with gauge, 1/2 NPT, 5 to 125 psi
KR-14-G
Regulator, relieving, reverse flow, with gauge, 1/4 NPT, 5 to 125 psi
KPS-1
Pressure switch, SPDT, adjustable 15 to 145 psi, set point read on falling pressure
KM-xx
Sintered bronze exhaust muffler

--- page 3 of 3 ---
KC Series Round Body Cylinders
KESTREL PNEUMATICS
Kestrel Pneumatics  Stock Catalog 24
Page 73
How to read the model number
KC - 200 - 1.00 - DM
200   bore code, see table        1.00   stroke in inches
DM   double acting, magnet piston for reed switches
SR   single acting, spring return, rod normally in
Bores, rods and ports
Bore code
Bore, in
Rod dia., in
Port, NPT
Max. psi
Types
075
3/4
1/4
1/8
200
DM, SR
106
1-1/16
5/16
1/8
200
DM, SR
150
1-1/2
7/16
1/4
200
DM, SR
200
2
5/8
1/4
200
DM, SR
250
2-1/2
5/8
1/4
200
DM
400
4
1
3/8
200
DM
Return spring force, type SR
Bore code
Rod in (preload), lbf
Rod fully out, lbf
075
3
6
106
5
10
150
6
12
200
10
20
Subtract the spring force from the pressure force when sizing a spring return cylinder.
Type SR: rod end port is a breather and stays open to atmosphere.
Reed switches
KRS-24: band mounted, normally open, 24 VDC, 3 wire. One switch for each position to be sensed.
```

## SBC\_B-size\_border.dxf

[Open the file](inputs/SBC_B-size_border.dxf) · CAD drawing (DXF), 46 KB

```
Drawing with 72 objects on the layers 0, Defpoints, BORDER, TITLE, COMPONENT, AIR-SUPPLY, AIR-WORK, AIR-PILOT, EXHAUST, ELEC, TEXT, TABLE
Text in the drawing:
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
DRAWN

DATE

CHECKED

DATE

APPROVED

DATE

ECN

SEAVIEW BRUSH COMPANY, INC.   BRIDGEPORT, CT
TITLE
[TITLE LINE 1]
[TITLE LINE 2]
SIZE
B
DWG NO.
[DWG NO.]
REV
[-]
SHEET
[ ] OF [ ]
REV
DESCRIPTION
ECN
DATE
BY
```
