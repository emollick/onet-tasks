# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PV26\_protection\_memo.pdf

[Open the file](output/PV26_protection_memo.pdf) · PDF, 9 KB

```
--- page 1 of 2 ---
PV-26 protection memo, page 1 of 2
Shawmut Bay Water Reclamation Authority, Energy Construction
To: Raymond Murray, P.E.    From: Keoni Walker    Cc: Astrid Lockhart, Nathan Bennett
Date: April 17, 2026    Subject: PV-26 Tenean Point, protection package for your stamp
The schedule and one-line are ready for your stamp. Two points differ from your April 10 note: 52-M has to come down to 0.90
(2,250 A), and the breaker can only go in cell 10. To buy: $34,810. From stores: $8,231. Grounding copper and fittings are extra,
because the approved list does not price them. The feeder disconnect sets the date: 8 weeks, June 12 if ordered today.
52-M and cell 10: the arithmetic
705.12(B)(2) limits the main setting plus 125 percent of every other source to 120 percent of the bus, and the sources must be at the
opposite end from the main. CHP-1 counts too.
52-M at 1.00
52-M at 0.95
52-M at 0.90
Main + PV 825 + CHP-1 470
3,795 A
3,670 A
3,545 A
Limit, 1.2 x 3,000 A
3,600 A, fails
3,600 A, fails
3,600 A, passes
Left over the 1,690 A peak
810 A
685 A
560 A (33 percent of peak)
Cell 2 is beside the main, so the limit there is 3,000 A. That would push 52-M to 1,625 A, below your peak. Short-time and
instantaneous stay as they are. 705.12(B)(6) would let you keep 2,500 A in cell 10 on a bus load study under your stamp. I
recommend 0.90: it needs no study and no parts.
What we decided, and what it costs
Item
Decision and reason
Cost
52-PV-F1,
SWBD-D cell 10
K08PX-TE, 800 A plug. It is the only breaker on the list that passes. Duty is 52.0 kA, so 50
kA is short. The board is resistance grounded, so 480Y/277 V ratings do not apply. Load is
660 A, so an 80 percent breaker (640 A) is short. TX-PV inrush is 9,020 A and the TM
version trips at 8,000 A. PV-F2 is good for 760 A; as a feeder it may go up to the next size,
800 A, 240.4(B).
$8,110, 7 weeks. Cell 10:
half a day and 14 ft more
conduit
52-PV-F3, PVP-1
main
K08NX-TE, 700 A plug, 100 percent rated. PV-F3 is transformer secondary wire good for
760 A. 240.21(C) does not allow rounding up to 800 A.
$5,280, 5 weeks
DS-PV-F1
HD800-NF-4X at L2. L2 is the only position that meets flood level, handle height, Harborline
access and the gas envelope. At L1 the handle is 8 ft 4 in up. L4 is in a Div 2 area. L3, L5
and L6 are locked. Its 65 kA rating depends on 52-PV-F1, so the two are a pair.
$11,400, 8 weeks
Canopy strings
Two strings per MPPT (2-2-2 and 2-2-1), solid links, no fuses. Rear light raises Isc to
20.41 A. A fuse would need to be 31.9 A or more, and the inverter holder stops at 30 A. With
two strings none is required.
$77 of links from stores.
Uses MPPT C
CB-3
Move 10 ft to (220, 78). As laid out it is 7 ft from vent V-2, inside the 10 ft Div 2 envelope.
The slack covers the move.
None
SPD-D1
Replace with SPD-480D-160. See below.
$1,686 with fuses
Roof dc surge
Type 1 in each combiner, Type 2 in INV-1 to INV-4. Bay State is bonding the racking to
the lightning conductors, so the combiners will carry part of a strike. The CVX-100s came
without surge modules.
$2,760, 5 weeks, plus
$960 from stores
Grounding
One neutral bond, at TX-PV, with 2/0 to the ground ring. The PVP-1 bonding screw stays
out. Canopy electrode is the pier rebar through the columns, so no rods. PV-F1 ground is
3/0 in each conduit and AC-5/6 is #4, because their phases were upsized.
Not priced on the list
Other devices
Four 175 A and two 100 A branch breakers, roof string fuses (25 A, 48), combiner switches,
two canopy ac switches, and surge devices on PVP-1 and the data runs. Nothing here was
a close choice.
$5,640 to buy, rest from
stores
Where I am not following advice
Ray, SPD-D1. The unit in cell 8, and the three in stores, are 480Y/277 V parts good for 320 V to ground. On SWBD-D a ground fault
puts 480 V on the two sound phases. The log matches: after the long ground alarms of 8/9/2022 (phase C), 11/14/2023 (A) and
7/21/2025 (B), the modules on the other two phases failed each time. The direct lightning strike of 7/6/2024 did no harm. One of the
three in stores goes on PVP-1, where it is the right part. Until the new one arrives, I suggest opening the SPD-D1 switch whenever
GFD-D alarms.
Anthony, K10N main from stores. A 1,000 A main does not protect 760 A wire. At 1,000 A, 215.10 would also require ground-fault
protection, which that breaker lacks. It saves no time, since the disconnect is 8 weeks out.
Anthony, MPPT C open. Three strings on one MPPT would need 35 A fuses in separate boxes, and 35 A is over the limit for the #10
already cut. The expansion is not funded or drawn. INV-6 can still take one more string.
Corvane, 30 A canopy fuses. Mr. Park used the front-only current (18.42 A). The module sheet says to use the bifacial value where
the rear is open to light. The 30 A fuses come out.

--- page 2 of 2 ---
PV-26 protection memo, page 2 of 2
What I need from others before we build
No.
Who
What
By
1
Raymond Murray
Stamp, with 52-M at 0.90. Check the code tables sheet against your book: there was no
code book in the folder, so sections and table values are from the 2023 edition as I know
it.
Friday, before the order
2
Raymond Murray
AC-5 and AC-6 neutrals are #6, smaller than the #4 grounding conductor. 215.2(A)(2) with
250.122(B) can be read to want #4. The inverters are balanced three-phase, so the #6
carries almost no current, and it stands a 1.2 kA fault for 2.6 s. I recommend you accept it.
Otherwise we pull 650 ft of #4.
Before AC-5/6 is pulled
3
Nathan Bennett
Get part numbers the list does not have: padlock attachments for the PVP-1 and cell 10
breakers; lugs for two 750 kcmil on 52-PV-F1 and the line side of DS-PV-F1, and for two
500 kcmil on its load side; grounding lugs and bushings. Confirm the DS-PV-F1 hasp
takes a 3/8 in shackle.
Before releasing those
items
4
Nathan Bennett
Bonding clip model and count per module, from manual PS-IM-07, for 1,095 modules.
Before racking starts
5
Terry Ruiz
DIN rail space for the data surge devices in DAS, INV-5, INV-6 and at WS-1. If there is
none, we need a small 4X box.
Before data is pulled
6
Anthony Peterson
Measure the L2 landing: 42 in clear in front of the switch, 32 in wide or more (110.26). The
survey does not give it.
Before the order
7
Aaron Reynolds
Accept our combiner bonds (LC-29) to his roof conductors, and finish the racking bonds
before strings are landed.
Before strings are
landed
8
Astrid Lockhart
One SWBD-D outage for cell 10, 52-M and SPD-D1; a testing contractor for the
time-current plots; ten business days of notice to Harborline, with the one-line.
After June 5 delivery
What I assumed
Running motors feed a fault at 4 times full load current, and the centrifuge and other drives feed nothing back. The CVX-60 fault
contribution is taken as 1.2 times rated, as for the CVX-100. PV-F1 is 310 ft plus the 14 ft to cell 10. Lengths for the ground ring tap,
column bonds and lightning bonds are my allowances, not surveyed. No spares are in the order. Surge rules for the lightning zone
follow NFPA 780 Chapter 12.
One check outside this job
SWBD-D duty is 52.0 kA, against the withdrawn 42 kA. PV-26 adds only 0.8 kA of that. The ratings of MCC-D1, MCC-D2 and DP-D7
are not in the folder and are worth checking.
```

## PV26\_protection\_one-line.pdf

[Open the file](output/PV26_protection_one-line.pdf) · PDF, 15 KB

```
PV-26 TENEAN POINT   PROTECTION ONE-LINE
520 kW ac / 612 kW dc, interconnection HE-DG-25-3391. Code of record NFPA 70-2023 with 527 CMR 12.00. Grid (x, y) in feet from south-west corner of Dewatering Building; elevations Boston City Base.
ARRAY
COMBINER (ROOF)
INVERTER
PVP-1 BREAKER
ARRAY R-1
12 strings x 18 type A
max 996 V, 17.4 A each
EGC-STR-R1
#4 bare CU to CB-1
FU-R1-01 to -12
PVF10-25, 25 A gPV
1000 V, 20 kA
DS-DC-1
DCS10-250, 250 A
1000 V, 10 kA
SPD-DC-1A
Type 1
12.5 kA
CB-1 grid (50, 20) El. 61.0
BJ-CB-1
LC-29 to roof LPS
BJ-SPD-1 #4 CU lead
DC-1  165 ft
2-300 kcmil
EGC-DC-1
#4 CU
DS-INV-1
SPD-DC-1B
300 A dc
integral
Type 2
1060 V
INV-1 CVX-100-480-NS, 127 A
gallery (126, -6) El. 20.8
AC-1  18 ft
3-2/0 + #2 N, RMC
EGC-AC-1
#6 CU
52-AC-1
J25N-175, 175 A 3P
480Y/277 V, 35 kA
INST 10x = 1,750 A
ARRAY R-2
12 strings x 18 type A
max 996 V, 17.4 A each
EGC-STR-R2
#4 bare CU to CB-2
FU-R2-01 to -12
PVF10-25, 25 A gPV
1000 V, 20 kA
DS-DC-2
DCS10-250, 250 A
1000 V, 10 kA
SPD-DC-2A
Type 1
12.5 kA
CB-2 grid (140, 20) El. 61.0
BJ-CB-2
LC-29 to roof LPS
BJ-SPD-2 #4 CU lead
DC-2  110 ft
2-300 kcmil
EGC-DC-2
#4 CU
DS-INV-2
SPD-DC-2B
300 A dc
integral
Type 2
1060 V
INV-2 CVX-100-480-NS, 127 A
gallery (132, -6) El. 20.8
AC-2  24 ft
3-2/0 + #2 N, RMC
EGC-AC-2
#6 CU
52-AC-2
J25N-175, 175 A 3P
480Y/277 V, 35 kA
INST 10x = 1,750 A
ARRAY R-3
13 strings x 18 type A
max 996 V, 17.4 A each
EGC-STR-R3
#4 bare CU to CB-3
FU-R3-01 to -13
PVF10-25, 25 A gPV
1000 V, 20 kA
DS-DC-3
DCS10-250, 250 A
1000 V, 10 kA
SPD-DC-3A
Type 1
12.5 kA
CB-3 grid (220, 78) El. 61.0  MOVED, see note 5
BJ-CB-3
LC-29 to roof LPS
BJ-SPD-3 #4 CU lead
DC-3  250 ft
2-300 kcmil
EGC-DC-3
#4 CU
DS-INV-3
SPD-DC-3B
300 A dc
integral
Type 2
1060 V
INV-3 CVX-100-480-NS, 127 A
gallery (138, -6) El. 20.8
AC-3  30 ft
3-2/0 + #2 N, RMC
EGC-AC-3
#6 CU
52-AC-3
J25N-175, 175 A 3P
480Y/277 V, 35 kA
INST 10x = 1,750 A
ARRAY R-4
11 strings x 18 type A
max 996 V, 17.4 A each
EGC-STR-R4
#4 bare CU to CB-4
FU-R4-01 to -11
PVF10-25, 25 A gPV
1000 V, 20 kA
DS-DC-4
DCS10-200, 200 A
1000 V, 10 kA
SPD-DC-4A
Type 1
12.5 kA
CB-4 grid (290, 20) El. 61.0
BJ-CB-4
LC-29 to roof LPS
BJ-SPD-4 #4 CU lead
DC-4  230 ft
2-300 kcmil
EGC-DC-4
#4 CU
DS-INV-4
SPD-DC-4B
300 A dc
integral
Type 2
1060 V
INV-4 CVX-100-480-NS, 127 A
gallery (144, -6) El. 20.8
AC-4  36 ft
3-2/0 + #2 N, RMC
EGC-AC-4
#6 CU
52-AC-4
J25N-175, 175 A 3P
480Y/277 V, 35 kA
INST 10x = 1,750 A
ARRAY C-1
6 strings x 21 type B
max 972 V, 25.5 A each
EGC-STR-C1
#6 bare CU to
INV-5
#10 PV wire
35-50 ft
free air
LK-C1-01 to -06
LK-10 solid links, no fuses
MPPT A 2, B 2, C 2 strings
DS-INV-5
3 x 100 A dc
integral
SPD-INV-5D
SPD-INV-5A
T2 dc
T2 ac
INV-5 CVX-60-480-S, 76 A. Canopy column C4, grid (360, 20) El. 21.0
SPD modules factory fitted, In 20 kA. Shipped 30 A fuses removed.
DS-AC-5
HD100-NF-4X
100 A 3P+N 600 V, 10 kA
column C4, beside INV-5
GEC-C4
#4 CU to column steel
AC-5  340 ft
3-1/0 + #6 N, PVC
EGC-AC-5
#4 CU
52-AC-5
F12N-100, 100 A 3P
480Y/277 V, 25 kA
INST fixed
ARRAY C-2
5 strings x 21 type B
max 972 V, 25.5 A each
EGC-STR-C2
#6 bare CU to
INV-6
#10 PV wire
35-45 ft
free air
LK-C2-01 to -05
LK-10 solid links, no fuses
MPPT A 2, B 2, C 1 strings
DS-INV-6
3 x 100 A dc
integral
SPD-INV-6D
SPD-INV-6A
T2 dc
T2 ac
INV-6 CVX-60-480-S, 76 A. Canopy column C11, grid (360, -40) El. 21.0
SPD modules factory fitted, In 20 kA. Shipped 30 A fuses removed.
DS-AC-6
HD100-NF-4X
100 A 3P+N 600 V, 10 kA
column C11, beside INV-6
GEC-C11
#4 CU to column steel
AC-6  310 ft
3-1/0 + #6 N, PVC
EGC-AC-6
#4 CU
52-AC-6
F12N-100, 100 A 3P
480Y/277 V, 25 kA
INST fixed
PVP-1
1000 A bus, SCCR 35 kA
480Y/277 V 3PH 4W
solidly grounded
gallery (118, -6)
El. 20.8
52-SPD-PVP1
F12N-60
60 A 3P
480Y/277
25 kA
SPD-PVP1
SPD-480Y-160
320 V L-G, 200 kA
BJ-PVP1
#6 CU lead
west face PVP-1
52-PV-F3
K08NX-TE
700 A PLUG, 100 %
480Y/277 V, 35 kA
PVP-1 main section
LT 1.0x, shortest
ST 4x, 0.1 s
INST 12x = 8,400 A
PV-F3  65 ft
2 sets 3-500 + N, RMC
SSBJ-PV-F3
1/0 CU each raceway
X
H
TX-PV
750 kVA, Z 5.1 %
480Y/277 V (X) - 480 V delta (H)
platform (90, -50)  El. 19.3
SBJ-TXPV
2/0 CU, X0 to ground pad
GEC-TXPV
2/0 CU to ring test well
PV-F2  20 ft
2 sets 3-500
EGC-PV-F2
1/0 CU each
DS-PV-F1
HD800-NF-4X
800 A 3P, 600 V
65 kA behind 52-PV-F1
UTILITY DISCONNECT
at L2, grid (84, -63)
15 in stand on platform
bottom El. 20.55
handle 59 in above
platform
PV-F1  324 ft
2 sets 3-750
EGC-PV-F1
3/0 CU each
52-PV-F1
K08PX-TE
800 A PLUG, 100 %
480 V, 65 kA
LT 1.0x, shortest
ST 4x, 0.2 s
INST 15x 12,000 A
T-D
2000 kVA, 13.8 kV - 480Y/277 V, 5.21 %
NGR-D 5 A, 55.4 ohm. Feeder 13-D, SF-D 100E
52-M  (cell 1)  SETTING CHANGE
2500 AF, 65 kA. LTPU 0.90 = 2,250 A
(was 1.00). ST 4x 0.3 s, INST 10x same
SWBD-D  480 V 3PH 3W, 3000 A bus, 65 kA
resistance grounded. Room D-104, El. 22.0
cell 2  SPARE
not usable for PV, note 2
cell 3  MCC-D1 800 A, existing
cell 4  MCC-D2 800 A, existing
cell 5  CENT-A 600 A, existing
cell 6  CENT-B 600 A, existing
cell 7  DP-D7
400 A, existing
cell 8  T-L8
225 A, existing
FU-SPD-D1
3 x CLJ-60
60 A cl. J
600 V
200 kA
SPD-D1  (cell 8)  REPLACE
SPD-480D-160, 3W, no N
550 V L-G, 200 kA
BJ-D1
#6 CU to cell ground bar
cell 9  CHP-1
500 A, existing source
cell 10  PV-26
far end of bus from 52-M
sign: do not relocate, note 2
SHORT-CIRCUIT DUTY, ALL SOURCES IN, kA
Bus
3-phase
Least rating
SWBD-D
52.0
65
DS-PV-F1 at L2
24.5
65 (pair, note 3)
TX-PV H
23.5
-
TX-PV X (L-G 12.4)
10.7
-
PVP-1
10.2
25
INV-1 ac
9.7
-
DS-AC-5 at INV-5
5.1
10
DS-AC-6 at INV-6
5.3
10
SWBD-D BUS, 705.12(B)(2)
Item
A
52-M at 0.90 x 2,500
2,250
PV 1.25 x 660
825
CHP-1 1.25 x 376
470
Sum
3,545
Limit, 1.2 x 3,000
3,600
Peak demand, 24 months
1,690
MAXIMUM AC OUTPUT, WHOLE FACILITY: 660 A at 480 V
Opening DS-PV-F1 removes ac from INV-1 to INV-4 and
starts rapid shutdown of the roof array, 690.12(C).
Canopy array is exempt, 690.12 Exception 2.
GROUND BAR AND NEUTRAL
The only neutral-to-ground bond on the 480Y/277 V side
is SBJ-TXPV. PVP-1 bonding screw is NOT fitted.
DATA SURGE DEVICES (RS-485: SPD-RS485-D, 15 V. 24 V LOOP: SPD-24-D, 30 V. ALL 10 kA, 8/20)
DAS cabinet
gallery (152, -6) El. 20.8
INV-5, column C4
INV-6, column C11
SPD-RS1-A
SPD-RS1-B
SPD-RS1-C
RS-485 loop 1, 345 ft underground
WS-1, roof, next to CB-2, El. 61.0
BJ-WS1 #6 CU, mast to CB-2 bar
SPD-WSR-A
SPD-WSL-A
SPD-WSL-B
SPD-WSR-B
WS-1 RS-485, 140 ft
WS-1 24 V loop, 140 ft
BJ-DATA #10 CU ground lead at each data surge device on the DAS cabinet, INV-5 and INV-6. RS-485 loop 2 (gallery, 30 ft) and DAS to SCADA (fiber) need none.
NOTES
1. New work except where marked existing. Schedule PV26_protection_schedule.xlsx governs catalog numbers and settings.
2. 52-PV-F1 is in cell 10 because the sources must be at the opposite end of the bus from 52-M. Sign at cell 10:
    WARNING - POWER SOURCE OUTPUT CONNECTION - DO NOT RELOCATE THIS OVERCURRENT DEVICE.
3. DS-PV-F1 is rated 65 kA only with breaker type K08PX ahead of it. Do not change either one alone.
4. SWBD-D side: a ground fault puts 480 V to ground on the sound phases. Use only 480 V breakers (not 480Y/277) and 550 V L-G surge devices.
5. CB-3 moves from (228, 84) to (220, 78). As laid out it was 7.2 ft from vent V-2, inside the 10 ft Class I Div 2 Group D envelope. Now 14.1 ft.
    Keep DC-3 raceway outside the envelope too.
6. No more than two strings on any MPPT of INV-5 or INV-6. A third string needs fuses that the inverter holders cannot take.
7. Signs at DS-PV-F1: PHOTOVOLTAIC SYSTEM UTILITY DISCONNECT (Harborline condition 2(d)); 
    PV SYSTEM DISCONNECT, 660 A, 480 V (690.13(B)); SOLAR PV SYSTEM EQUIPPED WITH RAPID SHUTDOWN (690.12(D)).
    Directory of sources at SWBD-D, CHP-1 and DS-PV-F1 (705.10).
8. Every disconnect and PV breaker is fitted to be locked open. DS-PV-F1 takes a Company padlock, 3/8 in shackle.
9. Grounding conductors are copper, run with their circuit. Bond both ends of every RMC run, 250.97.
10. PVP-1 branch breakers add to 960 A on a 1000 A bus, 705.12(B)(3). At most 40 A more may be added.
11. Electrodes: 4/0 ring and building steel (Dewatering Building); pier rebar through the bolted columns (canopy).
12. Final time-current plots by the testing contractor before energizing. TX-PV stays on its nominal tap.
LEGEND
circuit breaker (52)
fuse (FU)
disconnect (DS)
solid link (LK)
surge device (SPD)
EGC, SSBJ, SBJ, GEC, BJ:
grounding and bonding conductors
separate enclosure
VOLTAGE ZONES
Roof strings to INV-1 to INV-4: 1000 V dc. Canopy strings to INV-5, INV-6: 1000 V dc. INV ac terminals to TX-PV X: 480Y/277 V, solidly grounded at TX-PV.
TX-PV H to SWBD-D: 480 V, 3 wire, resistance grounded at T-D, alarm only.
SHAWMUT BAY WATER RECLAMATION AUTHORITY
Tenean Point Reclamation Plant, Dorchester, Boston MA
PV-26 protection one-line
Supersedes E-602 rev B for protective devices
Drawn: K. Walker
Checked:
Scale: none
Sheet: 11 x 17, 1 of 1
Engineer's stamp and date (R. Murray, P.E.):
REV 0
2026-04-17
For engineer review and stamp. Not for construction until stamped.
```

## PV26\_protection\_schedule.xlsx

[Open the file](output/PV26_protection_schedule.xlsx) · Excel workbook, 76 KB

**Sheet: Schedule**

| PV-26 Tenean Point: protection schedule, rev 0, April 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Devices from the string terminals to SWBD-D. For engineer's review and stamp. Shaded columns are live from the Calc sheets. Nathan: place the order from the Order list sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Catalog no. | Rating | Rating A | Least allowed A | Most allowed A | Voltage rating | Volts held, L-G or dc | Volts it can see | kA rating | kA available | Check | Settings | Qty | Supply |
| DC, roof array |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FU-R1-01 to -12 | gPV string fuse, 10x38, positive pole | PVF10-25 | 25 A gPV, UL 248-19 | 25 | 21.7656 | 25 | 1000 Vdc | 1000 | 996.454 | 20 | 0.2264 | OK | None | 12 | Order |
| FU-R2-01 to -12 | gPV string fuse, 10x38, positive pole | PVF10-25 | 25 A gPV, UL 248-19 | 25 | 21.7656 | 25 | 1000 Vdc | 1000 | 996.454 | 20 | 0.2264 | OK | None | 12 | Order |
| FU-R3-01 to -13 | gPV string fuse, 10x38, positive pole | PVF10-25 | 25 A gPV, UL 248-19 | 25 | 21.7656 | 25 | 1000 Vdc | 1000 | 996.454 | 20 | 0.2264 | OK | None | 13 | Order |
| FU-R4-01 to -11 | gPV string fuse, 10x38, positive pole | PVF10-25 | 25 A gPV, UL 248-19 | 25 | 21.7656 | 25 | 1000 Vdc | 1000 | 996.454 | 20 | 0.2264 | OK | None | 11 | Order |
| DS-DC-1 | Combiner output disconnect, 2-pole, load break, door handle | DCS10-250 | 250 A, 100 % duty | 250 | 208.95 |   | 1000 Vdc | 1000 | 996.454 | 10 | 0.2264 | OK | None. Lock open for service | 1 | Order |
| DS-DC-2 | Combiner output disconnect, 2-pole, load break, door handle | DCS10-250 | 250 A, 100 % duty | 250 | 208.95 |   | 1000 Vdc | 1000 | 996.454 | 10 | 0.2264 | OK | None. Lock open for service | 1 | Order |
| DS-DC-3 | Combiner output disconnect, 2-pole, load break, door handle | DCS10-250 | 250 A, 100 % duty | 250 | 226.363 |   | 1000 Vdc | 1000 | 996.454 | 10 | 0.2264 | OK | None. Lock open for service | 1 | Order |
| DS-DC-4 | Combiner output disconnect, 2-pole, load break, door handle | DCS10-200 | 200 A, 100 % duty | 200 | 191.537 |   | 1000 Vdc | 1000 | 996.454 | 10 | 0.2264 | OK | None. Lock open for service | 1 | Order |
| SPD-DC-1A | DC surge device, Type 1 and 2, + / - / G | SPD-DC10-T1 | Iimp 12.5 kA (10/350), In 20 kA |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-2A | DC surge device, Type 1 and 2, + / - / G | SPD-DC10-T1 | Iimp 12.5 kA (10/350), In 20 kA |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-3A | DC surge device, Type 1 and 2, + / - / G | SPD-DC10-T1 | Iimp 12.5 kA (10/350), In 20 kA |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-4A | DC surge device, Type 1 and 2, + / - / G | SPD-DC10-T1 | Iimp 12.5 kA (10/350), In 20 kA |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-1B | DC surge module, Type 2, inverter input | SPD-DC10-T2 | In 20 kA (8/20) |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-2B | DC surge module, Type 2, inverter input | SPD-DC10-T2 | In 20 kA (8/20) |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-3B | DC surge module, Type 2, inverter input | SPD-DC10-T2 | In 20 kA (8/20) |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| SPD-DC-4B | DC surge module, Type 2, inverter input | SPD-DC10-T2 | In 20 kA (8/20) |   |   |   | 1000 Vdc, MCOV 1060 V | 1060 | 996.454 | 50 | 0.2264 | OK | None. No fuse needed | 1 | Order |
| DS-INV-1 | Inverter dc disconnect, integral, load break | CVX-100-480-NS | 300 A | 300 | 208.95 |   | 1000 Vdc | 1000 | 996.454 |   |   | OK | None. Lockable | 1 | With inverter |
| DS-INV-2 | Inverter dc disconnect, integral, load break | CVX-100-480-NS | 300 A | 300 | 208.95 |   | 1000 Vdc | 1000 | 996.454 |   |   | OK | None. Lockable | 1 | With inverter |
| DS-INV-3 | Inverter dc disconnect, integral, load break | CVX-100-480-NS | 300 A | 300 | 226.363 |   | 1000 Vdc | 1000 | 996.454 |   |   | OK | None. Lockable | 1 | With inverter |
| DS-INV-4 | Inverter dc disconnect, integral, load break | CVX-100-480-NS | 300 A | 300 | 191.537 |   | 1000 Vdc | 1000 | 996.454 |   |   | OK | None. Lockable | 1 | With inverter |
| DC, canopy array |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LK-C1-01 to -06 | Solid link 10x38 in place of the 30 A fuses shipped. Not an overcurrent device | LK-10 | 40 A link in 30 A holder | 30 | 25.5125 |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None. Two strings at most on any MPPT | 6 | Order |
| LK-C2-01 to -05 | Solid link 10x38 in place of the 30 A fuses shipped. Not an overcurrent device | LK-10 | 40 A link in 30 A holder | 30 | 25.5125 |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None. Two strings at most on any MPPT | 5 | Order |
| DS-INV-5 | Inverter dc disconnect, integral, load break | CVX-60-480-S | 3 x 100 A | 100 | 51.025 |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None. Lockable | 1 | With inverter |
| DS-INV-6 | Inverter dc disconnect, integral, load break | CVX-60-480-S | 3 x 100 A | 100 | 51.025 |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None. Lockable | 1 | With inverter |
| SPD-INV-5D | DC surge modules, Type 2, one per MPPT | CVX-60-480-S | In 20 kA |   |   |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None | 1 | With inverter |
| SPD-INV-6D | DC surge modules, Type 2, one per MPPT | CVX-60-480-S | In 20 kA |   |   |   | 1000 Vdc | 1000 | 971.698 |   |   | OK | None | 1 | With inverter |
| SPD-INV-5A | AC surge modules, Type 2 | CVX-60-480-S | In 20 kA |   |   |   | 480Y/277 V | 277 | 277 |   |   | OK | None | 1 | With inverter |
| SPD-INV-6A | AC surge modules, Type 2 | CVX-60-480-S | In 20 kA |   |   |   | 480Y/277 V | 277 | 277 |   |   | OK | None | 1 | With inverter |
| AC, PVP-1 and canopy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-AC-1 | Breaker, INV-1 output. Also the ac disconnect for INV-1 | J25N-175 | 175 A trip, 250 AF, 3P, TM, 80 % duty | 175 | 158.75 | 175 | 480Y/277 | 277 | 277 | 35 | 12.4372 | OK | Trip 175 A. INST 10 x (1,750 A) | 1 | Order |
| 52-AC-2 | Breaker, INV-2 output. Also the ac disconnect for INV-2 | J25N-175 | 175 A trip, 250 AF, 3P, TM, 80 % duty | 175 | 158.75 | 175 | 480Y/277 | 277 | 277 | 35 | 12.4372 | OK | Trip 175 A. INST 10 x (1,750 A) | 1 | Order |
| 52-AC-3 | Breaker, INV-3 output. Also the ac disconnect for INV-3 | J25N-175 | 175 A trip, 250 AF, 3P, TM, 80 % duty | 175 | 158.75 | 175 | 480Y/277 | 277 | 277 | 35 | 12.4372 | OK | Trip 175 A. INST 10 x (1,750 A) | 1 | Order |
| 52-AC-4 | Breaker, INV-4 output. Also the ac disconnect for INV-4 | J25N-175 | 175 A trip, 250 AF, 3P, TM, 80 % duty | 175 | 158.75 | 175 | 480Y/277 | 277 | 277 | 35 | 12.4372 | OK | Trip 175 A. INST 10 x (1,750 A) | 1 | Order |
| 52-AC-5 | Breaker, INV-5 output | F12N-100 | 100 A trip, 125 AF, 3P, TM, 80 % duty | 100 | 95 | 125 | 480Y/277 | 277 | 277 | 25 | 12.4372 | OK | Trip 100 A. INST fixed | 1 | Order |
| 52-AC-6 | Breaker, INV-6 output | F12N-100 | 100 A trip, 125 AF, 3P, TM, 80 % duty | 100 | 95 | 125 | 480Y/277 | 277 | 277 | 25 | 12.4372 | OK | Trip 100 A. INST fixed | 1 | Order |
| DS-AC-5 | Safety switch, non-fused, 3P + N kit, visible blade. INV-5 ac and canopy disconnect | HD100-NF-4X | 100 A, 100 % duty | 100 | 76 |   | 600 Vac | 600 | 480 | 10 | 5.0582 | OK | None. Neutral bar stays isolated from the enclosure | 1 | Order |
| DS-AC-6 | Safety switch, non-fused, 3P + N kit, visible blade. INV-6 ac and canopy disconnect | HD100-NF-4X | 100 A, 100 % duty | 100 | 76 |   | 600 Vac | 600 | 480 | 10 | 5.3038 | OK | None. Neutral bar stays isolated from the enclosure | 1 | Order |
| 52-SPD-PVP1 | Breaker for SPD-PVP1 | F12N-60 | 60 A trip, 125 AF, 3P, TM | 60 | 60 | 60 | 480Y/277 | 277 | 277 | 25 | 12.4372 | OK | Trip 60 A. INST fixed | 1 | Order |
| SPD-PVP1 | AC surge device, 3 PH 4 W + G | SPD-480Y-160 | In 20 kA, 160 kA per phase, Type 1 or 2 |   |   |   | 480Y/277 V, MCOV 320 V L-G | 320 | 277 | 200 | 12.4372 | OK | None | 1 | Order |
| 52-PV-F3 | PVP-1 main breaker | K08NX-TE, 700 A plug | 700 A plug, 800 AF, 3P, electronic LSI, 100 % duty | 700 | 660 | 760 | 480Y/277 | 277 | 277 | 35 | 12.4372 | OK | Plug 700 A. LT 1.0 x, shortest delay. ST 4 x (2,800 A), 0.1 s. INST 12 x (8,400 A) | 1 | Order |
| Feeder and SWBD-D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DS-PV-F1 | Utility and PV system disconnect, safety switch, non-fused, 3P, visible blade. Also starts rapid shutdown | HD800-NF-4X | 800 A, 100 % duty | 800 | 660 |   | 600 Vac | 600 | 480 | 65 | 24.5291 | OK | None. SCCR is 65 kA only behind 52-PV-F1 as listed | 1 | Order |
| 52-PV-F1 | PV feeder breaker | K08PX-TE, 800 A plug | 800 A plug, 800 AF, 3P, electronic LSI, 100 % duty | 800 | 660 | 800 | 480 (not slash rated) | 480 | 480 | 65 | 52.0421 | OK | Plug 800 A. LT 1.0 x, shortest delay. ST 4 x (3,200 A), 0.2 s. INST 15 x (12,000 A) | 1 | Order |
| 52-M | SWBD-D main, existing. Setting change only | Existing | 2500 AF, reset to 2,250 A | 2250 | 1690 | 2305.15 | 480 | 480 | 480 | 65 | 42.881 | OK | LTPU 0.90 (was 1.00). ST 4 x, 0.3 s and INST 10 x unchanged. Reseal cover | 1 | Existing |
| SPD-D1 | SWBD-D surge device, 3 PH 3 W + G. Replaces the 480Y/277 V unit | SPD-480D-160 | In 20 kA, 160 kA per phase, Type 1 or 2 |   |   |   | 480 V, MCOV 550 V L-G | 550 | 480 | 200 | 52.0421 | OK | No neutral connection. Remove the old N lead | 1 | Order |
| FU-SPD-D1 | Class J fuses in the existing 60 A switch for SPD-D1, new set | CLJ-60 | 60 A class J, time delay | 60 | 60 | 60 | 600 Vac | 600 | 480 | 200 | 52.0421 | OK | None | 3 | Order |
| Data circuits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SPD-RS1-A | Data surge device, 2-wire + shield | SPD-RS485-D | 10 kA (8/20), UL 497B |   |   |   | RS-485, 15 Vdc | 15 | 12 |   |   | OK | None | 1 | Order |
| SPD-RS1-B | Data surge device, 2-wire + shield | SPD-RS485-D | 10 kA (8/20), UL 497B |   |   |   | RS-485, 15 Vdc | 15 | 12 |   |   | OK | None | 1 | Order |
| SPD-RS1-C | Data surge device, 2-wire + shield | SPD-RS485-D | 10 kA (8/20), UL 497B |   |   |   | RS-485, 15 Vdc | 15 | 12 |   |   | OK | None | 1 | Order |
| SPD-WSR-A | Data surge device, 2-wire + shield | SPD-RS485-D | 10 kA (8/20), UL 497B |   |   |   | RS-485, 15 Vdc | 15 | 12 |   |   | OK | None | 1 | Order |
| SPD-WSR-B | Data surge device, 2-wire + shield | SPD-RS485-D | 10 kA (8/20), UL 497B |   |   |   | RS-485, 15 Vdc | 15 | 12 |   |   | OK | None | 1 | Order |
| SPD-WSL-A | Data surge device, 2-wire signal | SPD-24-D | 10 kA (8/20), UL 497B |   |   |   | 24 Vdc loop, 30 Vdc | 30 | 24 |   |   | OK | None | 1 | Order |
| SPD-WSL-B | Data surge device, 2-wire signal | SPD-24-D | 10 kA (8/20), UL 497B |   |   |   | 24 Vdc loop, 30 Vdc | 30 | 24 |   |   | OK | None | 1 | Order |
| Supply: "Order" = stores stock first, then purchase. "With inverter" = arrives in the unit, do not buy. "Existing" = in place. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows and more columns in the original file)

**Sheet: Grounding**

| PV-26 grounding and bonding conductors |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copper. Catalog numbers from the approved list, Grounding sheet. Cut lengths are for ordering; the list gives no prices or stock for these. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Function | Catalog no. | Size | Calculated size | Check | Qty | Run ft each | Make-up ft each | Order ft | From | To | Code section | Basis / notes |
| EGC-STR-R1 | EGC, string circuits and racking | GC-4 | #4 CU, bare | #10 | OK | 1 | 145 | 15 | 160 | Array R-1 racking, far end. Bond each tray section | CB-1 ground bar | 690.43, 690.45, 392.10(B)(1)(c) | Module frames to rail by listed clip; length = longest homerun |
| EGC-STR-R2 | EGC, string circuits and racking | GC-4 | #4 CU, bare | #10 | OK | 1 | 135 | 15 | 150 | Array R-2 racking, far end. Bond each tray section | CB-2 ground bar | 690.43, 690.45, 392.10(B)(1)(c) | Module frames to rail by listed clip; length = longest homerun |
| EGC-STR-R3 | EGC, string circuits and racking | GC-4 | #4 CU, bare | #10 | OK | 1 | 155 | 15 | 170 | Array R-3 racking, far end. Bond each tray section | CB-3 ground bar | 690.43, 690.45, 392.10(B)(1)(c) | Module frames to rail by listed clip; length = longest homerun |
| EGC-STR-R4 | EGC, string circuits and racking | GC-4 | #4 CU, bare | #10 | OK | 1 | 150 | 15 | 165 | Array R-4 racking, far end. Bond each tray section | CB-4 ground bar | 690.43, 690.45, 392.10(B)(1)(c) | Module frames to rail by listed clip; length = longest homerun |
| EGC-STR-C1 | EGC, string circuits and module rails | GC-6 | #6 CU, bare | #10 | OK | 1 | 50 | 10 | 60 | Array C-1 rails and purlins | INV-5 ground terminal | 690.43, 690.45, 250.120(C) | Length = longest homerun |
| EGC-STR-C2 | EGC, string circuits and module rails | GC-6 | #6 CU, bare | #10 | OK | 1 | 45 | 10 | 55 | Array C-2 rails and purlins | INV-6 ground terminal | 690.43, 690.45, 250.120(C) | Length = longest homerun |
| EGC-DC-1 | EGC, combiner output | GC-4 | #4 CU, green | #4 | OK | 1 | 165 | 10 | 175 | CB-1 ground bar | INV-1 ground terminal | 690.45, Table 250.122 | In the 3 in RMC. Bond the RMC at both ends, 250.97 |
| EGC-DC-2 | EGC, combiner output | GC-4 | #4 CU, green | #4 | OK | 1 | 110 | 10 | 120 | CB-2 ground bar | INV-2 ground terminal | 690.45, Table 250.122 | In the 3 in RMC. Bond the RMC at both ends, 250.97 |
| EGC-DC-3 | EGC, combiner output | GC-4 | #4 CU, green | #4 | OK | 1 | 250 | 10 | 260 | CB-3 ground bar | INV-3 ground terminal | 690.45, Table 250.122 | In the 3 in RMC. Bond the RMC at both ends, 250.97 |
| EGC-DC-4 | EGC, combiner output | GC-4 | #4 CU, green | #4 | OK | 1 | 230 | 10 | 240 | CB-4 ground bar | INV-4 ground terminal | 690.45, Table 250.122 | In the 3 in RMC. Bond the RMC at both ends, 250.97 |
| EGC-AC-1 | EGC, inverter output | GC-6 | #6 CU, green | #6 | OK | 1 | 18 | 10 | 28 | INV-1 ground terminal | PVP-1 ground bar | 250.122 | In the 2-1/2 in RMC |
| EGC-AC-2 | EGC, inverter output | GC-6 | #6 CU, green | #6 | OK | 1 | 24 | 10 | 34 | INV-2 ground terminal | PVP-1 ground bar | 250.122 | In the 2-1/2 in RMC |
| EGC-AC-3 | EGC, inverter output | GC-6 | #6 CU, green | #6 | OK | 1 | 30 | 10 | 40 | INV-3 ground terminal | PVP-1 ground bar | 250.122 | In the 2-1/2 in RMC |
| EGC-AC-4 | EGC, inverter output | GC-6 | #6 CU, green | #6 | OK | 1 | 36 | 10 | 46 | INV-4 ground terminal | PVP-1 ground bar | 250.122 | In the 2-1/2 in RMC |
| EGC-AC-5 | EGC, inverter output | GC-4 | #4 CU, green | #4 | OK | 1 | 340 | 10 | 350 | INV-5 ground terminal, through DS-AC-5 | PVP-1 ground bar | 250.122(B), 250.32(B) | In the PVC. Raised from #8 because the phases were raised from #3 to 1/0 |
| EGC-AC-6 | EGC, inverter output | GC-4 | #4 CU, green | #4 | OK | 1 | 310 | 10 | 320 | INV-6 ground terminal, through DS-AC-6 | PVP-1 ground bar | 250.122(B), 250.32(B) | In the PVC. Raised from #8 because the phases were raised from #3 to 1/0 |
| SSBJ-PV-F3 | Supply-side bonding jumper, one per raceway | GC-1/0 | 1/0 CU, green | 1/0 | OK | 2 | 65 | 10 | 150 | TX-PV ground pad | PVP-1 ground bar | 250.30(A)(2), 250.102(C)(2) | Ahead of the first overcurrent device, so not sized by 250.122 |
| SBJ-TXPV | System bonding jumper, the only neutral-to-ground bond | GC-2/0 | 2/0 CU | 2/0 | OK | 1 | 3 | 2 | 5 | TX-PV X0 bushing | TX-PV ground pad, inside case | 250.30(A)(1), 250.28(D) | PVP-1 bonding screw stays out and its neutral bar stays insulated |
| GEC-TXPV | Grounding electrode conductor | GC-2/0 | 2/0 CU, bare | 2/0 | OK | 1 | 25 | 5 | 30 | TX-PV ground pad | 4/0 ground ring at the test well, 6 ft from the platform | 250.30(A)(4), (A)(5), 250.64(C), 250.66 | Tap with IC-2/0. Length allowed, not surveyed |
| EGC-PV-F2 | EGC, one per raceway | GC-1/0 | 1/0 CU, green | 1/0 | OK | 2 | 20 | 10 | 60 | DS-PV-F1 ground bar | TX-PV ground pad | 250.122, 250.122(F) | In each 4 in RMC |
| EGC-PV-F1 | EGC, one per conduit | GC-3/0 | 3/0 CU, green | 3/0 | OK | 2 | 324 | 10 | 668 | SWBD-D ground bar, cell 10 | DS-PV-F1 ground bar | 250.122(B), 250.122(F) | In each DB-12 conduit. Raised from 1/0 because the phases were raised from 500 to 750 kcmil. 310 + 14 ft |
| GEC-C4 | Grounding electrode conductor, canopy | GC-4 | #4 CU, bare | #6 | OK | 1 | 12 | 3 | 15 | DS-AC-5 ground bar | Canopy column C4 steel near the base plate | 250.32(A), 250.50, 250.52(A)(3), 250.66(B), 250.68(C), 690.47(A) | Pier rebar is the electrode. Length allowed, not surveyed |
| GEC-C11 | Grounding electrode conductor, canopy | GC-4 | #4 CU, bare | #6 | OK | 1 | 12 | 3 | 15 | DS-AC-6 ground bar | Canopy column C11 steel near the base plate | 250.32(A), 250.50, 250.52(A)(3), 250.66(B), 250.68(C), 690.47(A) | Pier rebar is the electrode. Length allowed, not surveyed |
| BJ-CB-1 | Lightning bond, combiner | LC-29 | 57,400 cmil CU, Class I | n/a | By rule | 1 | 15 | 5 | 20 | CB-1 ground bar and stand | Nearest Class I roof conductor | 250.106; NFPA 780 Ch. 12 | Short and straight. Length allowed, not surveyed |
| BJ-CB-2 | Lightning bond, combiner | LC-29 | 57,400 cmil CU, Class I | n/a | By rule | 1 | 15 | 5 | 20 | CB-2 ground bar and stand | Nearest Class I roof conductor | 250.106; NFPA 780 Ch. 12 | Short and straight. Length allowed, not surveyed |
| BJ-CB-3 | Lightning bond, combiner | LC-29 | 57,400 cmil CU, Class I | n/a | By rule | 1 | 15 | 5 | 20 | CB-3 ground bar and stand | Nearest Class I roof conductor | 250.106; NFPA 780 Ch. 12 | Short and straight. Length allowed, not surveyed |
| BJ-CB-4 | Lightning bond, combiner | LC-29 | 57,400 cmil CU, Class I | n/a | By rule | 1 | 15 | 5 | 20 | CB-4 ground bar and stand | Nearest Class I roof conductor | 250.106; NFPA 780 Ch. 12 | Short and straight. Length allowed, not surveyed |
| BJ-SPD-1 | Surge ground lead | GC-4 | #4 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-DC-1A ground terminal | CB-1 ground bar | 242.24; NFPA 780 Ch. 12 | 18 in or less |
| BJ-SPD-2 | Surge ground lead | GC-4 | #4 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-DC-2A ground terminal | CB-2 ground bar | 242.24; NFPA 780 Ch. 12 | 18 in or less |
| BJ-SPD-3 | Surge ground lead | GC-4 | #4 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-DC-3A ground terminal | CB-3 ground bar | 242.24; NFPA 780 Ch. 12 | 18 in or less |
| BJ-SPD-4 | Surge ground lead | GC-4 | #4 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-DC-4A ground terminal | CB-4 ground bar | 242.24; NFPA 780 Ch. 12 | 18 in or less |
| BJ-WS1 | Bond, weather station mast | GC-6 | #6 CU, bare | n/a | By rule | 1 | 15 | 5 | 20 | WS-1 mast and data surge ground | CB-2 ground bar | 250.106; NFPA 780 Ch. 12 | WS-1 stands next to CB-2 |
| BJ-PVP1 | Surge ground lead | GC-6 | #6 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-PVP1 ground terminal | PVP-1 ground bar | 242.24 | 18 in or less |
| BJ-D1 | Surge ground lead | GC-6 | #6 CU, green | n/a | By rule | 1 | 2 | 1 | 3 | SPD-D1 ground terminal | SWBD-D cell 8 ground bar | 242.24 | 18 in or less. Existing #6 phase leads are used again |
| BJ-DATA | Data surge ground leads | GC-10 | #10 CU, green | n/a | By rule | 5 | 3 | 0 | 15 | SPD-RS1-A, -B, -C, SPD-WSR-A, SPD-WSL-A ground terminals | Ground stud of the same enclosure | NFPA 780 Ch. 12 | One short lead each. The two devices at WS-1 ground through BJ-WS1 |
| Module frames: listed WEEB-style bonding clips, UL 2703, on all 1,095 modules (864 roof, 231 canopy). 690.43(A). Quantity: see memo. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixed electrodes: 4/0 ground ring and building steel (Dewatering Building); pier rebar (canopy). No ground rods are ordered. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Order list**

| Order list |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities add up live from the Schedule and Grounding sheets. Use stores stock first, then buy. Dates count from an order on Friday, April 17, 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Catalog no. | Order as | Need | In stock | From stock | To buy | Unit \$ | Buy \$ | Stock value \$ | Lead wk | On site by | Used for |
| HD800-NF-4X | Safety switch, 800 A, non-fused, 4X SS | 1 | 0 | 0 | 1 | 11400 | 11400 | 0 | 8 | 2026-06-12 | DS-PV-F1 |
| K08PX-TE | Breaker, 800 A PLUG, 100 %, LSI, 480 V, 65 kA. TE, not TM | 1 | 0 | 0 | 1 | 8110 | 8110 | 0 | 7 | 2026-06-05 | 52-PV-F1 |
| K08NX-TE | Breaker, 700 A PLUG, 100 %, LSI, 480Y/277 V, 35 kA | 1 | 0 | 0 | 1 | 5280 | 5280 | 0 | 5 | 2026-05-22 | 52-PV-F3 |
| SPD-DC10-T1 | DC surge device, Type 1 and 2, DIN | 4 | 0 | 0 | 4 | 690 | 2760 | 0 | 5 | 2026-05-22 | Combiners |
| SPD-480D-160 | AC surge device, 480 V, 3 W, no neutral | 1 | 0 | 0 | 1 | 1620 | 1620 | 0 | 4 | 2026-05-15 | SPD-D1 |
| DCS10-200 | DC switch, 200 A, 1000 Vdc, door handle | 1 | 4 | 1 | 0 | 610 | 0 | 610 | 3 | In stock | CB-4 |
| DCS10-250 | DC switch, 250 A, 1000 Vdc, door handle | 3 | 1 | 1 | 2 | 720 | 1440 | 720 | 3 | 2026-05-08 | CB-1, CB-2, CB-3 |
| HD100-NF-4X | Safety switch, 100 A, non-fused, 4X SS, with N kit | 2 | 2 | 2 | 0 | 1180 | 0 | 2360 | 2 | In stock | DS-AC-5, DS-AC-6 |
| J25N-175 | Breaker, 175 A, 3P, 480Y/277 V, 35 kA | 4 | 0 | 0 | 4 | 980 | 3920 | 0 | 2 | 2026-05-01 | 52-AC-1 to 52-AC-4 |
| SPD-24-D | Data surge device, 24 V loop | 2 | 10 | 2 | 0 | 84 | 0 | 168 | 2 | In stock | WS-1 |
| SPD-480Y-160 | AC surge device, 480Y/277 V, 4 W | 1 | 3 | 1 | 0 | 1450 | 0 | 1450 | 2 | In stock | SPD-PVP1 only. Never in SWBD-D |
| SPD-DC10-T2 | DC surge module, Type 2 | 4 | 12 | 4 | 0 | 240 | 0 | 960 | 2 | In stock | INV-1 to INV-4 dc sockets |
| SPD-RS485-D | Data surge device, RS-485 | 5 | 6 | 5 | 0 | 88 | 0 | 440 | 2 | In stock | RS-485 loop 1 and WS-1 |
| CLJ-60 | Class J fuse, 60 A | 3 | 12 | 3 | 0 | 22 | 0 | 66 | 1 | In stock | FU-SPD-D1 |
| F12N-100 | Breaker, 100 A, 3P, 480Y/277 V, 25 kA | 2 | 6 | 2 | 0 | 410 | 0 | 820 | 1 | In stock | 52-AC-5, 52-AC-6 |
| F12N-60 | Breaker, 60 A, 3P, 480Y/277 V, 25 kA | 1 | 9 | 1 | 0 | 360 | 0 | 360 | 1 | In stock | 52-SPD-PVP1 |
| LK-10 | Solid link 10x38 | 11 | 30 | 11 | 0 | 7 | 0 | 77 | 1 | In stock | Canopy strings in INV-5, INV-6 |
| PVF10-25 | gPV fuse 10x38, 25 A, 1000 Vdc | 48 | 20 | 20 | 28 | 10 | 280 | 200 | 1 | 2026-04-24 | Roof string fuses |
| Total |   |   |   |   |   |   | 34810 | 8231 |   |   |   |
| Grounding and bonding copper. The approved list gives no stock or price for these. |   |   |   |   |   |   |   |   |   |   |   |
| Catalog no. | Order as | Need | Unit |   |   |   |   |   |   |   |   |
| GC-3/0 | 3/0 CU, green | 668 | ft |   |   |   |   |   |   |   |   |
| GC-2/0 | 2/0 CU, bare | 35 | ft |   |   |   |   |   |   |   |   |
| GC-1/0 | 1/0 CU, green | 210 | ft |   |   |   |   |   |   |   |   |
| GC-4 | #4 CU, green | 1477 | ft |   |   |   |   |   |   |   |   |
| GC-4 | #4 CU, bare | 675 | ft |   |   |   |   |   |   |   |   |
| GC-6 | #6 CU, green | 154 | ft |   |   |   |   |   |   |   |   |
| GC-6 | #6 CU, bare | 135 | ft |   |   |   |   |   |   |   |   |
| GC-10 | #10 CU, green | 15 | ft |   |   |   |   |   |   |   |   |
| LC-29 | Class I lightning conductor, 29 strand | 80 | ft |   |   |   |   |   |   |   |   |
| IC-2/0 | Irreversible compression tap, to 4/0 (GEC-TXPV to ring) | 1 | ea |   |   |   |   |   |   |   |   |
| Do not buy: K10N-TE from stores for the main, K08PX-TM, any 480Y/277 V breaker for SWBD-D, PVF10-30, HD800-NF-3R. |   |   |   |   |   |   |   |   |   |   |   |
| HD800-NF-4X and K08PX-TE must be ordered as a pair. The switch is 65 kA only behind that breaker. |   |   |   |   |   |   |   |   |   |   |   |
| Grounding conductor colors: bare where the Grounding sheet says bare, green in raceway. |   |   |   |   |   |   |   |   |   |   |   |
| Lugs and padlock attachments: see item 3 in the memo before releasing the two type K breakers and the HD800 switch. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: String terminals**

| String terminals and devices, one line per string |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From PV26\_string\_map.csv. Roof strings do not move. Canopy strings change so that no MPPT has more than two. |   |   |   |   |   |   |   |   |   |
| String | Module | In series | Device tag | Catalog no. | Lands at | Terminal | Terminal on old map | Homerun ft | Changed |
| R1-01 | A | 18 | FU-R1-01 | PVF10-25 | CB-1 | input 01 | input 01 | 95 | No |
| R1-02 | A | 18 | FU-R1-02 | PVF10-25 | CB-1 | input 02 | input 02 | 105 | No |
| R1-03 | A | 18 | FU-R1-03 | PVF10-25 | CB-1 | input 03 | input 03 | 75 | No |
| R1-04 | A | 18 | FU-R1-04 | PVF10-25 | CB-1 | input 04 | input 04 | 120 | No |
| R1-05 | A | 18 | FU-R1-05 | PVF10-25 | CB-1 | input 05 | input 05 | 135 | No |
| R1-06 | A | 18 | FU-R1-06 | PVF10-25 | CB-1 | input 06 | input 06 | 80 | No |
| R1-07 | A | 18 | FU-R1-07 | PVF10-25 | CB-1 | input 07 | input 07 | 70 | No |
| R1-08 | A | 18 | FU-R1-08 | PVF10-25 | CB-1 | input 08 | input 08 | 70 | No |
| R1-09 | A | 18 | FU-R1-09 | PVF10-25 | CB-1 | input 09 | input 09 | 60 | No |
| R1-10 | A | 18 | FU-R1-10 | PVF10-25 | CB-1 | input 10 | input 10 | 120 | No |
| R1-11 | A | 18 | FU-R1-11 | PVF10-25 | CB-1 | input 11 | input 11 | 145 | No |
| R1-12 | A | 18 | FU-R1-12 | PVF10-25 | CB-1 | input 12 | input 12 | 105 | No |
| R2-01 | A | 18 | FU-R2-01 | PVF10-25 | CB-2 | input 01 | input 01 | 60 | No |
| R2-02 | A | 18 | FU-R2-02 | PVF10-25 | CB-2 | input 02 | input 02 | 90 | No |
| R2-03 | A | 18 | FU-R2-03 | PVF10-25 | CB-2 | input 03 | input 03 | 135 | No |
| R2-04 | A | 18 | FU-R2-04 | PVF10-25 | CB-2 | input 04 | input 04 | 110 | No |
| R2-05 | A | 18 | FU-R2-05 | PVF10-25 | CB-2 | input 05 | input 05 | 95 | No |
| R2-06 | A | 18 | FU-R2-06 | PVF10-25 | CB-2 | input 06 | input 06 | 80 | No |
| R2-07 | A | 18 | FU-R2-07 | PVF10-25 | CB-2 | input 07 | input 07 | 70 | No |
| R2-08 | A | 18 | FU-R2-08 | PVF10-25 | CB-2 | input 08 | input 08 | 95 | No |
| R2-09 | A | 18 | FU-R2-09 | PVF10-25 | CB-2 | input 09 | input 09 | 85 | No |
| R2-10 | A | 18 | FU-R2-10 | PVF10-25 | CB-2 | input 10 | input 10 | 55 | No |
| R2-11 | A | 18 | FU-R2-11 | PVF10-25 | CB-2 | input 11 | input 11 | 95 | No |
| R2-12 | A | 18 | FU-R2-12 | PVF10-25 | CB-2 | input 12 | input 12 | 95 | No |
| R3-01 | A | 18 | FU-R3-01 | PVF10-25 | CB-3 | input 01 | input 01 | 80 | No |
| R3-02 | A | 18 | FU-R3-02 | PVF10-25 | CB-3 | input 02 | input 02 | 75 | No |
| R3-03 | A | 18 | FU-R3-03 | PVF10-25 | CB-3 | input 03 | input 03 | 95 | No |
| R3-04 | A | 18 | FU-R3-04 | PVF10-25 | CB-3 | input 04 | input 04 | 95 | No |
| R3-05 | A | 18 | FU-R3-05 | PVF10-25 | CB-3 | input 05 | input 05 | 150 | No |
| R3-06 | A | 18 | FU-R3-06 | PVF10-25 | CB-3 | input 06 | input 06 | 105 | No |
| R3-07 | A | 18 | FU-R3-07 | PVF10-25 | CB-3 | input 07 | input 07 | 60 | No |
| R3-08 | A | 18 | FU-R3-08 | PVF10-25 | CB-3 | input 08 | input 08 | 145 | No |
| R3-09 | A | 18 | FU-R3-09 | PVF10-25 | CB-3 | input 09 | input 09 | 100 | No |
| R3-10 | A | 18 | FU-R3-10 | PVF10-25 | CB-3 | input 10 | input 10 | 155 | No |
| R3-11 | A | 18 | FU-R3-11 | PVF10-25 | CB-3 | input 11 | input 11 | 110 | No |
| R3-12 | A | 18 | FU-R3-12 | PVF10-25 | CB-3 | input 12 | input 12 | 130 | No |
| R3-13 | A | 18 | FU-R3-13 | PVF10-25 | CB-3 | input 13 | input 13 | 85 | No |
| R4-01 | A | 18 | FU-R4-01 | PVF10-25 | CB-4 | input 01 | input 01 | 85 | No |
| R4-02 | A | 18 | FU-R4-02 | PVF10-25 | CB-4 | input 02 | input 02 | 95 | No |
| R4-03 | A | 18 | FU-R4-03 | PVF10-25 | CB-4 | input 03 | input 03 | 135 | No |
| R4-04 | A | 18 | FU-R4-04 | PVF10-25 | CB-4 | input 04 | input 04 | 100 | No |
| R4-05 | A | 18 | FU-R4-05 | PVF10-25 | CB-4 | input 05 | input 05 | 70 | No |
| R4-06 | A | 18 | FU-R4-06 | PVF10-25 | CB-4 | input 06 | input 06 | 145 | No |
| R4-07 | A | 18 | FU-R4-07 | PVF10-25 | CB-4 | input 07 | input 07 | 105 | No |
| R4-08 | A | 18 | FU-R4-08 | PVF10-25 | CB-4 | input 08 | input 08 | 60 | No |
| R4-09 | A | 18 | FU-R4-09 | PVF10-25 | CB-4 | input 09 | input 09 | 105 | No |
| R4-10 | A | 18 | FU-R4-10 | PVF10-25 | CB-4 | input 10 | input 10 | 150 | No |
| R4-11 | A | 18 | FU-R4-11 | PVF10-25 | CB-4 | input 11 | input 11 | 105 | No |
| C1-01 | B | 21 | LK-C1-01 | LK-10 | INV-5 | MPPT A input 1 | MPPT A input 1 | 50 | No |
| C1-02 | B | 21 | LK-C1-02 | LK-10 | INV-5 | MPPT A input 2 | MPPT A input 2 | 35 | No |
| C1-03 | B | 21 | LK-C1-03 | LK-10 | INV-5 | MPPT C input 1 | MPPT A input 3 | 45 | Yes |
| C1-04 | B | 21 | LK-C1-04 | LK-10 | INV-5 | MPPT B input 1 | MPPT B input 1 | 45 | No |
| C1-05 | B | 21 | LK-C1-05 | LK-10 | INV-5 | MPPT B input 2 | MPPT B input 2 | 50 | No |
| C1-06 | B | 21 | LK-C1-06 | LK-10 | INV-5 | MPPT C input 2 | MPPT B input 3 | 40 | Yes |
| C2-01 | B | 21 | LK-C2-01 | LK-10 | INV-6 | MPPT A input 1 | MPPT A input 1 | 45 | No |
| C2-02 | B | 21 | LK-C2-02 | LK-10 | INV-6 | MPPT A input 2 | MPPT A input 2 | 45 | No |
| C2-03 | B | 21 | LK-C2-03 | LK-10 | INV-6 | MPPT C input 1 | MPPT A input 3 | 35 | Yes |

… (3 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue on yellow = value taken from the PV-26 folder. Everything else in this workbook is calculated from these cells or from the Code tables sheet. |   |   |   |   |
| Site |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Lowest expected ambient | -18 | C | Basis of design rev 4, s.3 |   |
| High ambient, 2 % | 33 | C | Basis of design s.3 |   |
| Air in canopy steel, summer | 40 | C | Basis of design s.3 |   |
| Design flood elevation | 20.5 | ft BCB | Basis of design s.3 |   |
| Module type A, PS-545M-144 (roof) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Voc, STC | 49.6 | V | Vendor data book p.2 |   |
| Isc, STC | 13.93 | A | Vendor data book p.2 (monofacial) |   |
| Temperature coefficient Voc | -0.0027 | per C | Vendor data book p.2 |   |
| Maximum series fuse | 25 | A | Vendor data book p.2 |   |
| Modules in series | 18 |   | String map; fixed, BOD s.4 |   |
| Module type B, PS-610B-132 (canopy, bifacial, rear open to light) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Voc, BNPI | 41.78 | V | Vendor data book p.3, BNPI column. The module maker says to use BNPI where the rear face is open to light |   |
| Isc, BNPI | 20.41 | A | Vendor data book p.3, BNPI column |   |
| Isc, STC front only (not used for sizing) | 18.42 | A | Vendor data book p.3; value used in the Corvane e-mail of 04/07/2026 |   |
| Imp, BNPI | 19.37 | A | Vendor data book p.3 |   |
| Pmax, BNPI | 676 | W | Vendor data book p.3 |   |
| Temperature coefficient Voc | -0.0025 | per C | Vendor data book p.3 |   |
| Maximum series fuse | 35 | A | Vendor data book p.3 |   |
| Modules in series | 21 |   | String map; fixed |   |
| Strings per combiner or inverter |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| CB-1 | 12 | strings | String map, E-602 |   |
| CB-2 | 12 | strings | String map, E-602 |   |
| CB-3 | 13 | strings | String map, E-602 |   |
| CB-4 | 11 | strings | String map, E-602 |   |
| INV-5 | 6 | strings | String map |   |
| INV-6 | 5 | strings | String map |   |
| Inverters |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| CVX-100 maximum continuous output | 127 | A | Vendor data book p.4 |   |
| CVX-100 maximum output overcurrent device | 200 | A | Vendor data book p.4 |   |
| CVX-100 maximum PV short-circuit current | 280 | A | Vendor data book p.4 |   |
| CVX-60 maximum continuous output | 76 | A | Vendor data book p.5 |   |
| CVX-60 maximum output overcurrent device | 125 | A | Vendor data book p.5 |   |
| CVX-60 maximum operating current per MPPT | 60 | A | Vendor data book p.5 |   |
| CVX-60 maximum PV short-circuit current per MPPT | 90 | A | Vendor data book p.5 |   |
| CVX-60 fuse holder limit | 30 | A | Vendor data book p.5, 10x38 holder |   |
| CVX-60 maximum dc power per MPPT | 45 | kW | Vendor data book p.5 |   |
| Maximum dc input, both inverters | 1000 | V | Vendor data book pp.4, 5 |   |
| Inverter backfeed to array | 0 | A | Vendor data book pp.4, 5 (blocked) |   |
| Inverter fault contribution | 1.2 | x rated | Vendor data book p.4 for CVX-100. Assumed the same for CVX-60, for which none is stated; effect is 0.2 kA at most |   |
| TX-PV |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Rating | 750 | kVA | Vendor data book p.6 |   |
| Impedance | 0.051 | pu | Vendor data book p.6, tested |   |
| X/R | 4.9 |   | Vendor data book p.6 |   |
| Full load current, each side | 902 | A | Vendor data book p.6 |   |
| Energizing inrush, H side | 10 | x full load | Vendor data book p.6: rms, first 0.1 s, nominal tap |   |
| Utility and SWBD-D |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Utility short circuit, maximum | 500 | MVA | Harborline letter 02/24/2026, condition 1 |   |
| Utility short circuit, minimum | 310 | MVA | Harborline letter, condition 1 |   |
| T-D rating | 2000 | kVA | E-601 rev F |   |
| T-D impedance | 0.0521 | pu | E-601 rev F, nameplate, test 06/2017 |   |

… (38 more rows in the original file)

**Sheet: Calc DC**

| DC circuits |   |   |   |   |
|---|---|---|---|---|
| String fuses, combiner output, canopy strings. NEC 690.7, 690.8, 690.9, 690.15. |   |   |   |   |
| Maximum dc voltage, 690.7(A) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Roof string | 996.454 | V | n x Voc x (1 + coefficient x (Tmin - 25)). Maker coefficient, 690.7(A) | OK |
| Canopy string | 971.698 | V | As above, BNPI Voc | OK |
| 600 V parts (DCS06-400, SPD-DC06-T2) are ruled out. All dc parts ordered are 1000 V; surge MCOV is 1060 V. |   |   |   |   |
| Roof string fuse, FU-R1-01 to FU-R4-11 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Maximum string current | 17.4125 | A | 690.8(A)(1) |   |
| Smallest fuse rating | 21.7656 | A | 690.9(B)(1) |   |
| Next standard size | 25 | A | 240.6(A) | OK |
| Largest fuse allowed | 25 | A | Module maximum series fuse 25 A; #10 wire 30 A, 240.4(D)(7) |   |
| Air inside combiner, summer sun | 60 | C | Vendor data book p.6 |   |
| 25 A fuse carries, at 60 C | 21.75 | A | Vendor data book p.7. Factor applies to continuous current, so it is compared with the maximum string current, not with the 1.56 figure | OK |
| 20 A fuse carries, at 60 C | 17.4 | A | 20 A fails twice: below the smallest rating and below the string current | Too small |
| Fault current into one string, smallest combiner | 139.3 | A | A 25 A fuse needs at least 75 A to break (data book p.7) | OK |
| Combiner outputs, DC-1 to DC-4 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| DC-1 maximum current | 208.95 | A | 690.8(A)(1) | OK |
| DS-DC-1 next switch size | 250 | A | DCS10 is made in 200, 250 and 400 A, 100 % duty. 690.15(C): rated for the maximum circuit current |   |
| DC-2 maximum current | 208.95 | A | 690.8(A)(1) | OK |
| DS-DC-2 next switch size | 250 | A | DCS10 is made in 200, 250 and 400 A, 100 % duty. 690.15(C): rated for the maximum circuit current |   |
| DC-3 maximum current | 226.363 | A | 690.8(A)(1) | OK |
| DS-DC-3 next switch size | 250 | A | DCS10 is made in 200, 250 and 400 A, 100 % duty. 690.15(C): rated for the maximum circuit current |   |
| DC-4 maximum current | 191.537 | A | 690.8(A)(1) | OK |
| DS-DC-4 next switch size | 200 | A | DCS10 is made in 200, 250 and 400 A, 100 % duty. 690.15(C): rated for the maximum circuit current |   |
| 300 kcmil ampacity | 285 | A | Table 310.16, 75 C |   |
| 1.25 x largest output (DC-3) | 282.953 | A | 690.8(B)(1). Wire carries every source that can feed it and the inverter backfeed is 0 A, so no NH1 output fuse is needed, 690.9(A)(1) | OK |
| Canopy strings, LK-C1-01 to LK-C2-05 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Maximum string current | 25.5125 | A | 690.8(A)(1), BNPI Isc |   |
| Smallest fuse, if fuses are used | 31.8906 | A | 690.9(B)(1). Over the 30 A limit of the inverter holder | 30 A fails |
| Same figure from the Corvane e-mail | 28.7812 | A | Uses front-only Isc. That is why it came out under 30 A | Not valid |
| Three strings on one MPPT: fault current into one string | 51.025 | A | 690.9(A)(1). Above the 35 A module limit, so fuses would be required | Fuse needed |
| Two strings on one MPPT: fault current into one string | 25.5125 | A | 690.9(A)(1). Below the 35 A module limit and the #10 ampacity (35 A), so no fuse is required. Solid links are allowed in the holders, data book p.5 | No fuse needed |
| Current per link against 30 A holder | 25.5125 | A | LK-10 is 40 A; holder is 30 A | OK |
| Two strings: operating current per MPPT | 38.74 | A | Limit 60 A | OK |
| Two strings: short-circuit current per MPPT | 51.025 | A | Limit 90 A | OK |
| Two strings: dc power per MPPT | 28.392 | kW | Limit 45 kW | OK |
| #10 ampacity against 1.25 x string current | 31.8906 | A | 690.8(B)(1), Table 310.16 75 C column, 35 A | OK |
| Fuses with three strings on one MPPT would have to be | 35 | A | 14x51 fuse in a separate FH14 box, 4 weeks. 35 A is also above the 30 A limit for #10 wire, 240.4(D)(7), and the #10 is already bought |   |
| Assumed device for sizing dc equipment grounding conductors, 690.45 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| DC-1 | 300 | A | 690.45 and 690.9(B): next standard size above 1.25 x maximum current |   |
| DC-2 | 300 | A | 690.45 and 690.9(B): next standard size above 1.25 x maximum current |   |
| DC-3 | 300 | A | 690.45 and 690.9(B): next standard size above 1.25 x maximum current |   |
| DC-4 | 250 | A | 690.45 and 690.9(B): next standard size above 1.25 x maximum current |   |
| Canopy strings | 35 | A | As above |   |

**Sheet: Calc AC**

| AC circuits |   |   |   |   |
|---|---|---|---|---|
| Breaker and switch ratings. NEC 690.8, 690.9, 705.28, 705.30, 240.4, 240.21. |   |   |   |   |
| AC-1 to AC-4 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Smallest 80 % breaker | 158.75 | A | 690.9(B)(1), 705.30(B) |   |
| 2/0 ampacity | 175 | A | Table 310.16, 75 C |   |
| Next standard size at or above 2/0 ampacity | 175 | A | 240.6(A) |   |
| Largest breaker | 175 | A | Inverter limit 200 A; wire limit 2/0, 240.4 | 175 A OK |
| AC-5 and AC-6 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Smallest 80 % breaker | 95 | A | 690.9(B)(1), 705.30(B) |   |
| Largest breaker | 125 | A | Inverter limit 125 A; 1/0 is 150 A | 100 A OK |
| Canopy switch, maximum current | 76 | A | 690.15(C). Switch is 100 A, 100 % duty | OK |
| PV-F3, PVP-1 main 52-PV-F3 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Sum of inverter outputs | 660 | A | 705.28(A) |   |
| 1.25 x sum | 825 | A | 705.30(B), 80 % breaker |   |
| PV-F3 ampacity, 2 sets 500 kcmil | 760 | A | Table 310.16, 75 C |   |
| Largest main | 760 | A | Transformer secondary conductors. 240.21(C) does not allow the next-size-up rule of 240.4(B), and 240.21(C)(4) wants the one breaker to hold the load to the wire ampacity. 800 A is too large for 760 A wire | 700 A OK |
| 80 % breaker, 1000 A plug (stores K10N) | 1000 | A | Passes 825 A but is above 760 A wire. Also, a 1000 A main on 480Y/277 would need ground-fault protection, 215.10, and K10N-TE has none | Fails |
| 100 % breaker, 700 A plug: continuous load allowed | 700 | A | 705.30(B) exception. 90 C wire used at 75 C ampacity (XHHW-2), as the listing asks | OK |
| PVP-1 bus, 705.12(B)(3) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Sum of all branch breakers, main not counted | 960 | A | Includes the 60 A surge breaker. Bus 1000 A. The one spare F space left can take 40 A at most | OK |
| PV-F1 and PV-F2, 52-PV-F1 and DS-PV-F1 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| PV-F1 ampacity, 2 sets 750 kcmil | 950 | A | Table 310.16, 75 C |   |
| PV-F2 ampacity, 2 sets 500 kcmil | 760 | A | Table 310.16, 75 C |   |
| Next standard size above PV-F2 ampacity | 800 | A | 240.6(A) |   |
| Largest feeder breaker | 800 | A | 240.4(B) next size up applies here: PV-F2 is a feeder fed from the SWBD-D side, the larger fault source, 705.30(F). Cell limit 800 AF | 800 A OK |
| 80 % breaker or switch, 800 A: continuous load allowed | 640 | A | Rules out K08P and HD800-F (80 % parts) | Fails |
| TX-PV primary protection limit | 1127.5 | A | Table 450.3(B), primary only. No separate secondary device needed for TX-PV itself | OK |

**Sheet: Calc Fault**

| Short-circuit duty at each bus |   |   |   |   |
|---|---|---|---|---|
| Three-phase bolted, first cycle, all sources in service. Sources added arithmetically at SWBD-D (conservative). Beyond SWBD-D, R + jX. |   |   |   |   |
| SWBD-D, 480 V |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| T-D full load current | 2405.63 | A |   |   |
| Utility impedance on T-D base | 0.004 | pu | Harborline maximum, all sources in |   |
| Through T-D | 42.881 | kA |   |   |
| From CHP-1 | 3.4171 | kA | Rated current / X"d |   |
| From running motors | 4.952 | kA | 4 x full load current |   |
| From inverters | 0.792 | kA | 1.2 x rated |   |
| SWBD-D duty | 52.0421 | kA | 50 kA breakers are ruled out (K08SX). Bus and existing devices are 65 kA | OK |
| Breaker test X/R allowance, if bus X/R were as high as 10 | 58.9863 | kA | UL 489 test X/R is 4.9. T-D X/R is not in the file; even at 10 the 65 kA rating holds | OK |
| Toward the array (milliohm, per phase) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Line to neutral | 277.128 | V |   |   |
| Source X at SWBD-D, without inverters | 5.4074 | mohm | Taken as pure reactance, which gives the higher downstream figure |   |
| DS-PV-F1 at L2, total R | 2.945 | mohm | PV-F1, 2 sets 750 kcmil, PVC |   |
| DS-PV-F1 at L2, total X | 11.2974 | mohm |   |   |
| DS-PV-F1 at L2, duty | 24.5291 | kA | Plus inverter contribution |   |
| TX-PV H terminals, total R | 3.235 | mohm | PV-F2, 2 sets 500 kcmil, RMC |   |
| TX-PV H terminals, total X | 11.7774 | mohm |   |   |
| TX-PV H terminals, duty | 23.4822 | kA | Plus inverter contribution |   |
| TX-PV impedance | 15.6672 | mohm | Z x V^2 / kVA |   |
| TX-PV X terminals, total R | 6.3678 | mohm |   |   |
| TX-PV X terminals, total X | 27.1282 | mohm |   |   |
| TX-PV X terminals, duty | 10.7372 | kA |   |   |
| TX-PV X terminals, line to ground | 12.4372 | kA | Solidly grounded X winding; Z0 = TX-PV only. Highest figure on the 480Y/277 V side. Used as the duty at PVP-1, which is conservative |   |
| PVP-1 bus, total R | 7.3103 | mohm | PV-F3, 2 sets 500 kcmil, RMC |   |
| PVP-1 bus, total X | 28.6882 | mohm |   |   |
| PVP-1 bus, duty | 10.1529 | kA | Plus inverter contribution | OK |
| INV-1 (nearest inverter), total R | 9.1103 | mohm | AC-1, 2/0, RMC |   |
| INV-1 (nearest inverter), total X | 29.6602 | mohm |   |   |
| INV-1 (nearest inverter), duty | 9.7236 | kA | Plus inverter contribution |   |
| DS-AC-5 at INV-5, total R | 48.1103 | mohm | AC-5, 1/0, PVC |   |
| DS-AC-5 at INV-5, total X | 43.6482 | mohm |   |   |
| DS-AC-5 at INV-5, duty | 5.0582 | kA | Plus inverter contribution | OK |
| DS-AC-6 at INV-6, total R | 44.5103 | mohm | AC-6, 1/0, PVC |   |
| DS-AC-6 at INV-6, total X | 42.3282 | mohm |   |   |
| DS-AC-6 at INV-6, duty | 5.3038 | kA | Plus inverter contribution | OK |
| Minimum fault, for trip settings (utility 310 MVA, no CHP-1, no motors, no inverters) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Source X at SWBD-D | 6.7451 | mohm |   |   |
| Line to line at DS-PV-F1 | 18.4988 | kA | Must be above the 52-PV-F1 instantaneous setting | OK |
| DC side |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Largest combiner fault current | 0.2264 | kA | Array current only; inverter backfeed 0 A. Switches 10 kA, fuses 20 kA | OK |
| The 2004 figure of 42 kA is withdrawn (E-601 note 3). PV-26 adds only the inverter contribution. The rest of the increase was already there after the T-D rewind and CHP-1. |   |   |   |   |

**Sheet: Calc SWBD-D bus**

| SWBD-D bus, 705.12(B) |   |   |   |   |
|---|---|---|---|---|
| Why the breaker goes in cell 10 and 52-M comes down to 0.90. |   |   |   |   |
| Sources |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| PV, 1.25 x output | 825 | A | 705.12(B) |   |
| CHP-1 rated current | 375.879 | A | 312.5 kVA at 480 V |   |
| CHP-1, 1.25 x output | 469.849 | A | CHP-1 is also a source on this bus and has to be counted |   |
| Rule (2): sources at the opposite end from the main, cell 10, limit 120 % |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| 120 % of bus | 3600 | A | Cell 1 is one end, cell 10 the other. CHP-1 is in cell 9 with no load between it and cell 10, so both sources are at the far end |   |
| Main at 1.00 (2,500 A) + sources | 3794.85 | A | As it stands today | Fails |
| Largest main setting allowed | 2305.15 | A |   |   |
| LTPU to set | 0.9 | x 2500 | Next step down. 0.95 gives 2,375 A and fails |   |
| 52-M setting | 2250 | A | Adjustable trip counts at its setting where the cover is sealed, 240.6(C). Reseal after the change |   |
| New main setting + sources | 3544.85 | A |   | OK |
| Margin over peak |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Setting less peak demand | 560 | A | Peak 1,690 A on 02/11/2025 with CHP-1 off and no PV, so it is the true import peak | OK |
| Margin as share of peak | 0.3314 |   |   |   |
| Peak as share of setting | 0.7511 |   |   |   |
| Cell 2, next to the main: rule (1), limit 100 % |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Largest main setting | 1705.15 | A | Cell 2 is not at the opposite end, so there is no 120 % allowance |   |
| Next LTPU step down | 1625 | A | Below the 1,690 A peak, so cell 2 cannot be used | Fails |
| Bus current past cell 2 with main at 2,500 A | 3160 | A | Physical reason: both sources would feed the same end of a 3,000 A bus | Over bus |
| Other rules |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Rule (3): sum of breakers, main not counted | 4785 | A | Cell schedule plus 52-PV-F1 | Fails |
| Alternative for the Engineer: 705.12(B)(6) allows other arrangements under engineering supervision with a bus load study. With the PV in cell 10 no bus section carries more than the 52-M setting. 0.90 is recommended because it meets rule (2) as written and needs no study. |   |   |   |   |

**Sheet: Calc Settings**

| Breaker settings |   |   |   |   |
|---|---|---|---|---|
| Plug, long-time, short-time, instantaneous (BOD s.6). Final time-current plots are by the testing contractor before energizing. |   |   |   |   |
| 52-PV-F1, K08PX-TE, 800 A plug |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| TX-PV inrush | 9020 | A | rms, first 0.1 s |   |
| INST 15 x plug | 12000 | A | Above inrush by at least 20 % to cover trip-unit tolerance. Keep TX-PV on its nominal tap, where the inrush was tested | OK |
| Top INST of the thermal-magnetic version, 10 x 800 | 8000 | A | K08PX-TM would trip on energizing | Trips |
| INST against fault at PVP-1 | 10152.9 | A | 12,000 A is above this, so a PVP-1 fault is left to 52-PV-F3 | Selective |
| STPU 4 x plug, delay 0.2 s | 3200 | A | Delay outlasts the 0.1 s inrush and is shorter than 52-M at 0.3 s. Picks up any bolted fault through TX-PV | OK |
| LTPU | 800 | A | Follows the plug, fixed and sealed. LT delay on the shortest band: nothing on this feeder has to start |   |
| 52-PV-F3, K08NX-TE, 700 A plug |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| LTPU | 700 | A | Follows the plug. LT delay on the shortest band | OK |
| STPU 4 x plug, delay 0.1 s | 2800 | A | One step faster than 52-PV-F1 |   |
| INST 12 x plug | 8400 | A | Top of range. Canopy faults (about 5 kA) are left to the 100 A branch breakers |   |
| 52-AC-1 to 52-AC-4, J25N-175 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| INST 10 x 175 | 1750 | A | Top of range 5 to 10. Well below the fault current at the inverters, so it still trips at once | OK |
| 52-M, existing |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| LTPU | 2250 | A | 0.90 x 2,500. See Calc SWBD-D bus |   |
| STPU 4 x, 0.3 s; INST 10 x | No change |   | Delay outlasts the TX-PV inrush. Dials stay where they are |   |
| T-D share of a fault just past 52-PV-F1 | 42.881 | kA | Above the 52-M instantaneous (25 kA), so both can trip for a fault at cell 10 itself. That is true of every feeder on this board today |   |
| SPD-D1 failure record, from the maintenance log |   |   |   |   |
| Date | Phase to ground |   | What the log shows | Modules lost |
| 08/09/2022 | C, 5.5 h |   | Work order 220333, ground alarm 14:12 to 19:40. Next morning two modules out, logged as lightning (220350) | A and B |
| 05/22/2023 | B, 6 min |   | 220632, cleared at once. No surge device damage logged | None |
| 11/14/2023 | A, 6.5 h |   | 220833, 03:48 to 10:15. Modules failed, one case split, soot on the door, clear weather (220837) | B and C |
| 07/06/2024 | No ground fault |   | 221069, direct lightning strike to the stack. Device checked | None |
| 07/21/2025 | B, 7.3 h |   | 221526, 22:10 to 05:30. Modules failed (221543). Maker refused warranty (221590) | A and C |
| Every long ground fault destroyed the modules on the two sound phases. Those phases rise to 480 V to ground; the unit is built for 320 V. Lightning did no harm. The same part will fail again, so it is replaced with SPD-480D-160 (550 V to ground), 242.12. |   |   |   |   |

**Sheet: Calc Grounding**

| Grounding and bonding sizes |   |   |   |   |
|---|---|---|---|---|
| Copper throughout. NEC Article 250, 690.43 to 690.47. |   |   |   |   |
| Equipment grounding conductors |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Roof strings, 25 A fuse | #10 |   | Table 250.122, 690.45. Run bare in cable tray, so 392.10(B)(1)(c) sets #4 as the smallest. #4 used | #4 used |
| Canopy strings, 35 A assumed | #10 |   | 690.45. Run exposed, so #6 used: smaller needs raceway protection, 250.120(C) | #6 used |
| DC-1 | #4 |   | Table 250.122 on the assumed device (Calc DC). No voltage-drop increase for dc, 690.45 |   |
| DC-2 | #4 |   | Table 250.122 on the assumed device (Calc DC). No voltage-drop increase for dc, 690.45 |   |
| DC-3 | #4 |   | Table 250.122 on the assumed device (Calc DC). No voltage-drop increase for dc, 690.45 |   |
| DC-4 | #4 |   | Table 250.122 on the assumed device (Calc DC). No voltage-drop increase for dc, 690.45 |   |
| AC-1 to AC-4, 175 A | #6 |   | Table 250.122 |   |
| AC-5, AC-6, 100 A, before increase | #8 |   | Table 250.122 |   |
| Increase: 1/0 fitted, #3 needed | 33133 | cmil | 250.122(B), in proportion to phase area |   |
| AC-5, AC-6 EGC | #4 |   | Next size up in Ch. 9 Table 8 |   |
| PV-F2, 800 A | 1/0 |   | Table 250.122. Full size in each of two raceways, 250.122(F) |   |
| Increase: 750 fitted, 500 needed | 158400 | cmil | 250.122(B) |   |
| PV-F1 EGC | 3/0 |   | In each of two conduits |   |
| TX-PV, separately derived system, 480Y/277 V, 250.30 |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Derived phase conductor, total | 1000000 | cmil | PV-F3, 2 sets 500 kcmil |   |
| System bonding jumper | 2/0 |   | 250.28(D), Table 250.102(C)(1). One point only, at TX-PV. PVP-1 bonding screw is not fitted, 250.30(A)(1) |   |
| Grounding electrode conductor | 2/0 |   | 250.30(A)(5), Table 250.66. To the 4/0 ground ring at the test well; the ring is tied to building steel and water |   |
| Supply-side bonding jumper, each raceway | 1/0 |   | 250.30(A)(2), 250.102(C)(2): by the 500 kcmil in that raceway |   |
| Parking canopy, 250.32, 690.47(A) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| Electrode conductor, by table | #6 |   | Table 250.66, 1/0 phase. #4 used: the largest ever needed to a concrete-encased electrode, 250.66(B), and the size already being pulled | #4 used |
| Canopy electrode: each pier holds eight 25 ft bars of #5 uncoated rebar tied to the anchor bolts. That is a concrete-encased electrode, 250.52(A)(3), and it must be used, 250.50. The bolted column is the path to it, 250.68(C). No ground rods are needed. |   |   |   |   |
| Lightning and surge bonds |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| The roof racking is inside the 3.4 ft sideflash distance and will be bonded to the Class I roof conductors (Bay State, 04/09/2026). Combiners then carry part of a strike. Each is bonded to the roof conductor with Class I main conductor LC-29 (57,400 cmil) and holds a Type 1 surge device with a #4 … |   |   |   |   |
| AC-5, AC-6 neutral #6 against EGC #4 | 0.6287 | x | 215.2(A)(2) read with 250.122(B) would want the neutral no smaller than the EGC. The #6 is bought and carries no load current. Engineer to rule, see memo | Memo item 2 |
| Line-to-neutral fault current at INV-5 | 1.2416 | kA | #6 in PVC: 0.49 + j0.051 ohm per 1000 ft, Table 9. Within what the #6 can carry for the time below |   |
| #6 neutral withstands that current for | 2.5853 | s | 75 C to 250 C short-circuit heating formula for copper. The fault is 12 times the 100 A breaker rating | OK |

**Sheet: Calc Location**

| Locations |   |   |   |   |
|---|---|---|---|---|
| Feeder disconnect positions and combiners near classified vents. Location register 03/04/2026; switch data from the approved device list. |   |   |   |   |
| Feeder disconnect: handle height with the enclosure bottom at flood level. Limit 79 in (6 ft 7 in), 404.8(A) |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| HD800 handle above enclosure bottom | 44 | in | Approved list, HD800-NF-4X |   |
| Highest handle allowed | 79 | in | 404.8(A) |   |
| L1 standing surface | 15.8 | ft | Location register |   |
| L1 handle height, bottom at El. 20.5 | 100.4 | in | Bottom of enclosure at or above the DFE, BOD s.3 | Too high |
| L2 standing surface | 19.3 | ft | Location register |   |
| L2 handle height, bottom at El. 20.5 | 58.4 | in | Bottom of enclosure at or above the DFE, BOD s.3 | OK |
| Stand height chosen at L2 | 15 | in | Puts the enclosure bottom just above El. 20.5 |   |
| Enclosure bottom | 20.55 | ft BCB |   | OK |
| Handle above L2 platform | 59 | in |   | OK |
| Feeder disconnect: other tests |   |   |   |   |
| Position | Result |   | Reason |   |
| L1, west side of platform | Rejected |   | Handle 8 ft 4 in above grade with the enclosure at flood level |   |
| L2, south face of platform | Chosen |   | Public stair from Tenean Point Road, no gate. TX-PV in view at 8 ft, 450.14. Clear of vents and gas |   |
| L3, Room D-104 | Rejected |   | Card, key and escort. Fails Harborline 2(c) |   |
| L4, retaining wall | Rejected |   | Inside the Class I Div 2 envelope of DGV-1 (below). 115 ft from TX-PV; the tails allow 15 ft |   |
| L5, inverter gallery | Rejected |   | Authority padlock on the gate. Fails Harborline 2(c) |   |
| L6, lobby | Rejected |   | Locked 18:00 to 06:00. Fails Harborline 2(c) |   |
| Distance to classified points |   |   |   |   |
| Item | Value | Unit | Source / method / code section | Check |
| L4 to DGV-1 | 7.2111 | ft | Envelope 15 ft, Group D | In Div 2 |
| L2 to DGV-1 | 125.004 | ft | Envelope 15 ft | Clear |
| CB-3 as laid out (228, 84) to V-2 | 7.2111 | ft | Envelope 10 ft, Group D. A switch and fuses here would need explosionproof gear, 501.115. Plan distance; the vent is at combiner height | In Div 2 |
| CB-3 moved to (220, 78) to V-2 | 14.1421 | ft | Envelope 10 ft plus 2.5 ft for the enclosure and its stand | Clear |
| Move, measured square (x + y) | 14 | ft | DC-3 has 15 ft of slack, string homeruns 15 ft at the combiner end. Conductor schedule | OK |
| CB-1 to V-2 | 193.536 | ft | Stays as laid out | Clear |
| CB-2 to V-2 | 111.517 | ft | Stays as laid out | Clear |
| CB-4 to V-2 | 82.0731 | ft | Stays as laid out | Clear |

… (3 more sheets in the original file: Calc Selection, Code tables, Approved list)
