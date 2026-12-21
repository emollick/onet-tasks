# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-06\_Jimenez\_H2\_pad\_cable.eml

[Open the file](inputs/2026-08-06_Jimenez_H2_pad_cable.eml) · email, 1 KB

```
From: Josiah Jimenez <jjimenez@kearsleyatmosphere.com>
To: Gary Pierce <gpierce@kearsleyatmosphere.com>
Cc: Ngozi Hunter <nhunter@kearsleyatmosphere.com>, Jesse Stallworth <jstallworth@kearsleyatmosphere.com>
Date: Thu, 06 Aug 2026 16:47:12 -0400
Subject: 26-118 site visit, hydrogen pad cable

Gary,

Back from Owosso. Pad cable:

- 4 pairs, 18 AWG stranded, each pair foil shielded with its own drain, black outer jacket. JB-5 end and panel end both look clean.
- Jacket print is gone at both ends. Beatriz has nothing in her files, it went in with the old ammonia dissociator around 2009. I can't give you a make or part number.
- TDR from the panel end to JB-5: 760 ft, all four pairs within 5 ft of each other. It takes the long way around the cooling tower, so the site plan is short.
- Megger 500 V, every core to core, core to shield and shield to shield: all over 500 Mohm.
- Conduit is packed. Two other owner cables in it and I could not get a fish tape past 40 ft. Owner will not dig. Four pairs is what we have.
- I did not have the LCR meter with me. Not back there before September 14.

New tails at the pad, about 30 ft each from JB-5, as Jesse drew it.

Josiah
```

## 2026-08-07\_Ward\_blend\_panel\_turndown.eml

[Open the file](inputs/2026-08-07_Ward_blend_panel_turndown.eml) · email, 1 KB

```
From: Beatriz Ward <bward@maplerapidsht.com>
To: Gary Pierce <gpierce@kearsleyatmosphere.com>
Cc: Vikram Evans <vevans@kearsleyatmosphere.com>, Ngozi Hunter <nhunter@kearsleyatmosphere.com>
Date: Fri, 07 Aug 2026 09:21:40 -0400
Subject: RE: Bay 3 blend panel, low fire case

Gary,

Confirming what I told Vikram on the phone. We are keeping the small bell furnace, so there will be weekends when it is the only user on the blend header. Please design the hydrogen meter for 150 scfh at the bottom end, still 3,000 at the top. Nitrogen stays 600 to 6,000. Same accuracy as listed on both, the recipe people use those numbers for the dew point and hardness records.

There is room for one 1/2 in. meter run on the hydrogen leg as the piping is drawn. If you need something different there tell me now, the piping fabricator starts on August 24.

Ratio range is still 10 to 50 percent hydrogen.

Beatriz Ward
Plant Engineering
Maple Rapids Heat Treating Co.

> From: Gary Pierce
> Sent: Thursday, August 6, 2026 3:05 PM
> To: Beatriz Ward
> Subject: Bay 3 blend panel, low fire case
>
> Beatriz, Vikram says you may want to run lower than the 300 scfh on our
> instrument list. What is the real minimum, and does the accuracy
> requirement still hold there?
>
> Gary
```

## 26-118-E-101\_Area\_Classification\_Plan.pdf

[Open the file](inputs/26-118-E-101_Area_Classification_Plan.pdf) · PDF, 43 KB

```
KEARSLEY ATMOSPHERE SYSTEMS, INC.   FLINT, MI
AREA CLASSIFICATION PLAN, GENERATOR AND BLEND AREA
DWG  26-118-E-101
REV  B  07/27/2026
JOB  26-118   MAPLE RAPIDS HT
DRAWN  J. STALLWORTH  07/27/26
HEAT TREAT BAY 3  (INDOORS, MEZZANINE EL. 12'-0")
A1  GAS TRAIN
Class I, Div 2
Stream NG
o  PIT-301
o  PDIT-303
A2  RX GAS COOLER / COMPRESSOR
Class I, Div 1
Stream RX
Instruments:
PIT-320  PIT-321
TE-322  TE-323
LSH-325
A4  BLEND PANEL
Class I, Div 2
Streams H2, N2, BL
Instruments:
FIT-510  FIT-511
PIT-512  PIT-513
ZSC-506  XV-507  AE-520
GENERATOR
RETORT
o  TE-310
o  TE-311
o  AE-312
Unclassified
ANALYZER CABINET
AIT-330
Unclassified
o  AE-340, operator aisle (unclassified)
LCP-1
Control panel
Unclassified
EXISTING UNDERGROUND CONDUIT 1 in.
Existing 4-pair cable, LCP-1 to JB-5
Scaled 690 ft (not to scale here)
OUTDOOR HYDROGEN PAD  A3
Inside fence: Class I, Div 1
within 3 ft of tube-trailer stanchion,
Div 2 to 15 ft. Stream H2
JB-5 and instruments (all inside Div 1):
PIT-501  PIT-502
ZSC-505  XV-504
NOTES
1. Extent of areas by Maple Rapids Heat Treating, drawing MR-B3-HAC-02.
2. Gas group by stream served. See stream table in 26-118 instrument and I/O list.
3. Dashed lines are cable tray or conduit. Lengths are in the cable schedule.
4. LCP-1 is in general air at the mezzanine, 113 F design.
LEGEND
Class I, Division 1
Class I, Division 2
Plan not to scale
```

## 26-118-E-201\_LCP-1\_Panel\_Layout.pdf

[Open the file](inputs/26-118-E-201_LCP-1_Panel_Layout.pdf) · PDF, 41 KB

```
KEARSLEY ATMOSPHERE SYSTEMS, INC.   FLINT, MI
LCP-1 PANEL LAYOUT AND FIXED LOADS
DWG  26-118-E-201
REV  C  07/27/2026
JOB  26-118   MAPLE RAPIDS HT
DRAWN  J. STALLWORTH  07/27/26
BACK PANEL, DOOR REMOVED
R1
PLC base LXB-8, CPU LX-30S, 8 free I/O slots
R2
Relays, fuses, switch, conditioners
R3
INTRINSICALLY SAFE MODULES ONLY
450 usable, end clamps allowed for
50 mm space to
non-IS wiring
R4
PS, UPS, battery, main terminals
800
1200
SIDE
300
Wall mounted on
back face
ENCLOSURE
Type 12, 14 ga. painted carbon steel, 1200 H x 800 W x 300 D mm
Surface mounted on wall, all other faces in free air
Purchased and on the floor (PO 61877). No cutouts can be added
Sealed. No fan, filter or cooler
All dimensions in millimeters
FIXED EQUIPMENT (already specified)
Item
Location
24 VDC, A
Heat in panel, W
PLC CPU LX-30S, base and comms
R1
0.60
12
HMI, 12 in., door
door
1.00
18
Managed Ethernet switch, 8 port
R2
0.35
8
Interposing relays, pilot lights, stack light
R2 / door
0.55
13
Control transformer, 120/24 VAC (burner package)
back panel
0.00
14
Terminals, fuses, SPD
R2 / R4
0.00
4
Total
2.50
69
NOTES
1. R3 is the only rail with IS wireway. No IS module on any other rail.
2. PLC I/O, IS modules, conditioners, power supply, UPS and battery are
    by selection schedule and are not in the table above.
3. Door cutouts provided: HMI, one 1/4 DIN, E-stop, reset, five pilot lights.
4. R4 length is enough for any PS, UPS and battery in the library.
5. All panel equipment, battery included, is inside LCP-1.
```

## 26-118\_DS-Set-1\_Field\_Instruments.pdf

[Open the file](inputs/26-118_DS-Set-1_Field_Instruments.pdf) · PDF, 60 KB

```
--- page 1 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 1
NORVANE
FI-1  |  PDS 3150 rev 14
3150 Series pressure and differential pressure transmitter
Two-wire capacitance-cell transmitter for gauge and differential service. HART 7, local display, SIL 2 capable (IEC 61508
certificate on request).
Performance
Item
Value
Total probable error, incl. ambient -20 to 60 C
±(0.025 + 0.015 × URL / span) % of calibrated span
Maximum turndown
100:1
Output
4-20 mA two-wire, HART. Saturation 3.8 / 20.8 mA. Fault output 3.6 mA (Low) or 22.5 mA
(High), jumper selected
Minimum voltage at terminals
14.5 V at any output current, HART and display active
Response time
110 ms
Electronics temperature
-40 to 85 C; display readable to -30 C
Ranges and wetted parts
Model
Upper range limit (URL)
Type
Diaphragm
Other wetted parts
3150-1S
25 inWC
DP / gauge
316L SST
316 SST
3150-1H
25 inWC
DP / gauge
Alloy C-276
Alloy C-276
3150-2S
250 inWC
DP / gauge
316L SST
316 SST
3150-3S
300 psi
Gauge
316L SST
316 SST
3150-3G
300 psi
Gauge
Gold-plated 316L SST
316 SST
Fill fluid DC-200 silicone. Ranges 1 and 2 may be calibrated across zero.
Hazardous location approvals
Approval
Detail
cFMus intrinsically safe
Class I, Div 1, Groups A, B, C, D; T4. Entity concept, control drawing 3150-1023
cFMus nonincendive
Class I, Div 2, Groups A, B, C, D
Entity parameters
Vmax 30 V   Imax 200 mA   Pmax 1.0 W   Ci 10 nF   Li 0.10 mH
Mechanical
Housing
Process connection
Weight
Conduit
Aluminum, polyurethane paint, Type 4X
1/4-18 NPT on 2.126 in. centers; 1/2 NPT adapter
6.1 lb
Two 1/2-14 NPT

--- page 2 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 2
HALLMONT
FI-2  |  Data sheet HP40-E, 03/2025
HP40 pressure transmitter
Piezoresistive two-wire transmitter for gauge, low-range differential and tank-gas service. HART 7. SIL 2 capable.
Specifications
Item
Value
Total probable error, incl. ambient -20 to 60 C
±(0.05 + 0.05 × URL / span) % of calibrated span
Maximum turndown
30:1
Output
4-20 mA two-wire, HART. Saturation 3.8 / 20.8 mA. Fault output 3.6 mA (Low) or 22.5 mA
(High), software selected
Minimum voltage at terminals
12.0 V at any output current, HART and display active
Response time
60 ms
Electronics temperature
-40 to 85 C
Housing
316L stainless, Type 4X, single 1/2-14 NPT entry, 3.4 lb
Ordering
Model
Upper range limit (URL)
Diaphragm
HP40-1S
100 inWC (DP or gauge)
316L SST
HP40-2S
30 psi gauge
316L SST
HP40-3S
300 psi gauge
316L SST
HP40-3H
300 psi gauge
Alloy C-276
HP40-3G
300 psi gauge
Gold-plated 316L SST
Approvals
cULus intrinsically safe
Class I, Div 1, Groups A, B, C, D; T4. Control drawing HP40-CD-02
cULus nonincendive
Class I, Div 2, Groups A, B, C, D
Entity parameters
Vmax 30 V   Imax 300 mA   Pmax 1.0 W   Ci 22 nF   Li 0 (negligible)
DESSEL
FI-3  |  Leaflet D10, issue 6
D10 compact pressure transmitter
Item
Value
Range
0-300 psi fixed, 316L diaphragm
Accuracy
±0.5 % of full scale incl. nonlinearity; ±1.2 % FS total over 0 to 60 C
Output
4-20 mA two-wire, 10-30 V; no HART, no defined fault current
Approval
cULus Class I, Div 1, Groups C, D intrinsically safe: Vmax 28 V, Imax 100 mA, Pmax 0.7 W, Ci 33 nF, Li 0
Ambient
-20 to 80 C

--- page 3 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 3
FERRITER
FI-4  |  Cat. section 4, rev K
Resistance thermometers and head transmitters
RT series Pt100 assemblies
Model
Class (IEC 60751)
Tolerance at t C
Leads
Range
RT-A3
A
±(0.15 + 0.002 |t|) C
3-wire
-50 to 300 C
RT-B3
B
±(0.30 + 0.005 |t|) C
3-wire
-50 to 450 C
Passive sensing element, no stored energy. Aluminum connection head accepts one TTH puck.
TTH head-mount transmitter
Item
TTH-1
TTH-2
Input
Pt100 2/3/4-wire; TC B E J K N R S T
Same
Total error with Pt100, ambient -40 to
85 C
±0.25 C
±0.25 C
Output
4-20 mA two-wire, HART. Fault 3.6 mA (Low) or 22.5 mA
(High)
Same
Minimum voltage at terminals
11.5 V at any output current
11.5 V at any output current
Functional safety
None
SIL 2 capable
Approval
cFMus IS Class I, Div 1, Groups A, B, C, D, T4
Same
Entity parameters
Vmax 30 V, Imax 120 mA, Pmax 0.8 W, Ci 2.4 nF, Li 0
Same
Ambient
-40 to 85 C
Same

--- page 4 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 4
FERRITER
FI-5  |  Cat. section 5, rev M
Industrial thermocouple assemblies
Ceramic- and alloy-protected assemblies for furnace and retort use, with screw-cover head. Elements are supplied to ASTM
E230 limits of error.
Model
Type
ASTM E230
limits
Elements
Wire
Protection
Max. continuous
TCK-S
K
Standard
1
8 AWG
Alloy 601 tube, closed end
2,200 F
TCK-X
K
Special
1
8 AWG
Alloy 601 tube, closed end
2,200 F
TCN-X
N
Special
1
8 AWG
Alloy 601 tube, closed end
2,200 F
TCS-S
S
Standard
1
24 AWG
Gas-tight 99.7% alumina tube and double bore
2,600 F
TCS-X
S
Special
1
24 AWG
Gas-tight 99.7% alumina tube and double bore
2,600 F
TCS-XD
S
Special
2, isolated
24 AWG
Both elements in one 99.7% alumina tube,
four-bore
2,600 F
Immersion 18 to 36 in. State hot length with order. Alumina tubes: insert no faster than 2 in. per minute above 1,500 F.
OP-9 oxygen probe (supplied by KAS process group with each generator)
Item
Value
Sensor
Yttria-stabilized zirconia, platinum electrodes
Output
0 to 1,250 mV DC. Typical 1,120 mV in 40% H2 endothermic gas at 1,950 F
Internal impedance
3 kohm new, rising to 25 kohm at end of probe life, at 1,950 F
Reference air
0.5 scfh
Head temperature
120 C maximum

--- page 5 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 5
BRIGHTWATER
FI-6  |  PS-CM25 rev 8
CM-25 Coriolis mass flowmeter
Two-wire loop-powered Coriolis meter for liquids and gases. Mass or standard-volume output.
Item
Value
Line size
1/4 in.
Maximum flow
600 lb/h
Accuracy, gas
±0.5 % of rate ± (zero stability / mass flow rate) × 100 %
Zero stability
0.12 lb/h
Output
4-20 mA two-wire, HART. Saturation 3.8 / 20.8 mA. Fault 3.6 mA (Low) or 22.5 mA (High)
Minimum voltage at terminals
15.5 V at any output current
Approval
cULus IS Class I, Div 1, Groups A, B, C, D, T4: Vmax 30 V, Imax 300 mA, Pmax 1.0 W, Ci 5 nF, Li 0
Wetted parts
316L SST
Ambient
-40 to 60 C
Pressure drop
See sizing program; 1.1 psi at 450 lb/h N2, 45 psig
ALDINE
FI-7  |  TM bulletin 310-B
TM-20 / TM-30 inline thermal mass flowmeters
Item
TM-20
TM-30
Line size
1/2 in.
1/2 in.
Calibration
Actual gas, full scale 600, 1,500, 3,000 or 6,000 scfh
Same
Accuracy
±0.75 % of reading ±0.1 % of full scale
±0.75 % of reading ±0.1 % of full scale
Usable range
2 to 100 % of full scale
2 to 100 % of full scale
Supply
24 VDC ±15 %, 350 mA, separate from signal
Same
Output
4-20 mA, powered by the meter, 500 ohm max., HART;
fault 3.6 mA
Same
Approval
cULus Class I, Div 2, Groups C, D, T4
cULus Class I, Div 2, Groups B, C, D, T4
Ambient
-20 to 60 C
-20 to 60 C
Calibration gas must be stated on the order. Not for mixtures whose composition varies in service.

--- page 6 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 6
ALDINE
FI-8a  |  VA bulletin 118-D
VA-50 metal-tube variable-area meter
Item
Value
Accuracy
±1.6 % of full scale
Range
10:1
Output
4-20 mA two-wire, HART, 14 V minimum; fault 3.6 mA
Approval
cULus IS Class I, Div 1, Groups A, B, C, D: Vmax 30 V, Imax 130 mA, Pmax 1.0 W, Ci 10 nF, Li 0.01 mH
NORVANE
FI-8b  |  PDS IO-15 rev 3
IO-15 integral orifice assembly
Item
Value
Use with
3150-2S, 0 to 250 inWC maximum at full flow
Discharge coefficient uncertainty
±0.75 % of rate
Usable flow range
4:1 with one transmitter
Wetted parts
316 SST

--- page 7 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 7
STURGIS
FI-9  |  Selection guide 22, 2025
Proximity sensors and fork level switches
PX-12 inductive sensors, NAMUR (EN 60947-5-6), M12, 4 mm, stainless
Item
PX-12N
PX-12L
PX-12E
Ambient
-25 to 70 C
-40 to 70 C
-40 to 70 C
Approval
cFMus IS Class I, Div 1, Groups A, B, C,
D, T5
cFMus IS Class I, Div 1, Groups A,
B, C, D, T5
ATEX II 1 G Ex ia IIC T6 Ga / IECEx
Entity
Vmax 16 V, Imax 52 mA, Pmax 169 mW,
Ci 90 nF, Li 0.10 mH
Same
Ui 16 V, Ii 52 mA, Pi 169 mW, Ci 90
nF, Li 0.10 mH
Functional safety
SIL 2
SIL 2
SIL 2
Cable
6 ft PUR
6 ft silicone
6 ft PUR
LF vibrating-fork level switches, NAMUR output
Item
LF-10
LF-20
Fork and connection
316L, 3/4 NPT
316L, 3/4 NPT
Minimum liquid density
0.7
0.7
Process temperature
-40 to 150 C
-40 to 150 C
Approval
cULus IS Class I, Div 1, Groups C, D, T4
cULus IS Class I, Div 1, Groups A, B, C, D, T4
Entity
Vmax 16 V, Imax 52 mA, Pmax 170 mW, Ci 30 nF, Li
0.20 mH
Same
Functional safety
SIL 2
SIL 2
CORVANE
FI-10  |  SV8 rev C
SV-8 intrinsically safe pilot solenoids
Item
SV-8L
SV-8S
Function
3/2 spring return, NAMUR interface, 30-150 psig air
Same
Coil resistance at 20 C
295 ohm, copper winding
340 ohm, copper winding
Current to operate
35 mA minimum
30 mA minimum
Coil temperature rise, energized
20 K
18 K
Ambient
-40 to 60 C
-20 to 60 C
Approval
cULus IS Class I, Div 1, Groups A, B, C, D, T4
Same
Entity
Vmax 28 V, Imax 125 mA, Pmax 0.9 W, Ci 0, Li 0
(suppressed)
Vmax 28 V, Imax 100 mA, Pmax 0.7 W, Ci 0, Li 0
(suppressed)
Functional safety
SIL 3 (de-energize to vent)
SIL 3 (de-energize to vent)

--- page 8 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 8
KESTREL
FI-11  |  GD range brochure, 09/2025
GD series fixed gas detectors
All GD detectors: 18 to 30 VDC three-wire, 4-20 mA output powered by the detector (500 ohm max.), 3.0 mA on fault, SIL 2
capable, cULus listed Class I, Div 1, Groups B, C, D, explosion-proof stainless housing, -40 to 60 C.
Item
GD-IR
GD-CAT
Principle
Dual-beam infrared absorption
Catalytic bead (pellistor)
Range
0-100 % LEL
0-100 % LEL
Supply at 24 V
0.14 A
0.22 A
Response T60
6 s
10 s
Calibration gases listed
Methane, ethane, propane, butane, pentane, ethylene,
ethanol
Methane, propane, hydrogen, carbon monoxide,
methanol, ethanol
Service
Immune to poisons, works without oxygen, 5-year
factory interval
Needs oxygen; silicones, lead and H2S shorten bead
life; calibrate every 90 days
Accuracy
±3 % LEL
±3 % LEL
Toxic detectors, carbon monoxide
Item
GD-CO
GD-COX
Cell
Three-electrode electrochemical
Four-electrode electrochemical with filter
Range
0-300 ppm
0-300 ppm
Supply at 24 V
0.06 A
0.06 A
Accuracy
±5 % of reading or ±2 ppm
±5 % of reading or ±3 ppm
Cell life
36 months
24 months
Typical response of CO cells to other gases at 20 C (ppm CO indicated)
Gas applied
GD-CO
GD-COX
Hydrogen sulfide, 15 ppm
< 1 (filtered)
< 1 (filtered)
Sulfur dioxide, 5 ppm
0
0
Nitric oxide, 35 ppm
< 8
< 8
Hydrogen, 100 ppm
45
< 3
Ethylene, 100 ppm
90
70
Ammonia, 20 ppm
0
0
Methane, 5,000 ppm
0
0

--- page 9 of 9 ---
KAS job 26-118  |  Data sheet set 1: field instruments  |  Compiled 08/03/2026 W. Carlson
Page 9
KAS
FI-12  |  Extract from MRHT asset file AN-07
Owner-furnished analyzer AIT-330: interface data
Three-gas NDIR analyzer (CO, CO2, CH4), relocated from MRHT generator 2. Rack mounted in the analyzer cabinet, 120 VAC.
The cabinet is unclassified; the sample line has a flame arrestor and flow restrictor at the cabinet wall.
Item
Value
Analog outputs
Two used: output 1 = CO, 0-25 %; output 2 = CO2, 0-1 %
Output type
4-20 mA, driven by the analyzer from its internal 24 V supply, 600 ohm max. load
Isolation
None between outputs. Both output negatives are common and are bonded to the analyzer chassis and the
cabinet ground bar
HART
No
Accuracy
±1 % of full scale
```

## 26-118\_DS-Set-2\_IS\_Interfaces.pdf

[Open the file](inputs/26-118_DS-Set-2_IS_Interfaces.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
KAS job 26-118  |  Data sheet set 2: intrinsically safe interfaces  |  Compiled 08/03/2026 W. Carlson
Page 1
PALLISTER
IS-1  |  Technical data P-IA rev 11
IA series transmitter power-supply isolators
Galvanically isolated associated apparatus. Each channel powers a two-wire transmitter in the hazardous location and repeats
the 4-20 mA signal, with HART passed through both ways. Output to the safe area: 4-20 mA source, 500 ohm maximum, isolated
from supply and from other channels. The output follows input current from 0 to 23 mA.
Item
IA-128S
IA-125S
IA-125D
Channels
1
1
2
Field supply, open circuit V0
24.0 V
22.0 V
21.0 V
Field supply, source resistance Ri (HART
resistor included)
335 ohm
340 ohm
340 ohm
Field supply at 20 mA
17.3 V
15.2 V
14.2 V
Error incl. ambient 0 to 60 C
±0.05 % of span
±0.05 % of span
±0.10 % of span
Supply
19-30 VDC, 65 mA
19-30 VDC, 55 mA
19-30 VDC, 105 mA
Heat dissipated
1.6 W
1.3 W
2.3 W
Functional safety
SIL 2
SIL 2
SIL 2, each channel
Field supply voltage against loop current (at isolator terminals)
0
4
8
12
16
20
24
10
12
14
16
18
20
22
24
26
Loop current, mA
V
IA-128S
IA-125S
IA-125D
ZB-128 shunt-diode barrier
One channel, 28 V, 300 ohm nominal (327 ohm end to end), working voltage 25.5 V at 10 µA. Voc 28 V, Isc 93 mA. Requires an
intrinsic-safety ground of less than 1 ohm. Width 12.5 mm.

--- page 2 of 3 ---
KAS job 26-118  |  Data sheet set 2: intrinsically safe interfaces  |  Compiled 08/03/2026 W. Carlson
Page 2
PALLISTER
IS-2  |  Technical data P-IT/ID rev 9
IT and ID series: temperature and switch interfaces
Item
IT-1
IT-2
Channels
1
2, shared processor
Input
Pt100 2/3/4-wire; TC B E J K N R S T
Same
Error with Pt100, ambient 0 to 60 C
±0.4 C
±0.5 C
Output
4-20 mA source, 500 ohm; burnout to 3.6 or 22
mA
Same
Supply
24 VDC, 50 mA
24 VDC, 80 mA
Heat dissipated
1.2 W
1.9 W
Functional safety
SIL 2
SIL 2
Item
ID-1
ID-2
Channels
1
2, independent
Input
NAMUR, 8.2 V / 8 mA; line break and short
detection
Same
Output
Relay, 1 form C, 2 A at 30 VDC
One form A relay per channel
Supply
24 VDC, 35 mA
24 VDC, 50 mA
Heat dissipated
0.8 W
1.1 W
Functional safety
SIL 2
SIL 2, each channel
PALLISTER
IS-3  |  Technical data P-IV rev 6
IV series solenoid drivers
Item
IV-1
IV-1H
IV-2D
Channels
1
1
2
Output, open circuit V0
21.5 V
23.8 V
21.0 V
Output, source resistance Ri
290 ohm
235 ohm
340 ohm
Input
24 VDC from PLC output;
output off below 5 V
Same
Same
Supply current, energized
60 mA
85 mA
105 mA
Heat dissipated
1.2 W
1.5 W
2.1 W
Functional safety
SIL 3
SIL 3
SIL 2, each channel

--- page 3 of 3 ---
KAS job 26-118  |  Data sheet set 2: intrinsically safe interfaces  |  Compiled 08/03/2026 W. Carlson
Page 3
PALLISTER
IS-4  |  Installation sheet P-GEN rev 5
Mounting and environment, all 20 mm modules
All IA, IT, ID and IV modules: 20 mm wide, 118 mm high, 114 mm deep, for 35 mm DIN rail. Install in an unclassified location or a
suitable enclosure.
Item
Value
Ambient around the modules, mounted side by side
-20 to 50 C
Ambient around the modules, 10 mm clear between adjacent modules
-20 to 60 C
Storage
-40 to 80 C
Orientation
Vertical terminals, horizontal rail. Other orientations reduce
both limits by 10 K
Humidity
5 to 95 %, noncondensing
Field wiring
Blue terminals. Keep 50 mm from nonintrinsically safe wiring
PALLISTER
CD 116-0410  |  Sheet 2 of 3, rev F
Control drawing 116-0410: entity parameters
Model (per
channel)
Voc V
Isc mA
Po mW
Ca µF, Gr
A, B
Ca µF, Gr
C
Ca µF, Gr
D
La mH, Gr
A, B
La mH, Gr
C
La mH,
Gr D
IA-128S
28.0
93
651
0.083
0.65
2.15
4.1
16
32
IA-125S
25.2
93
586
0.107
0.82
2.9
4.1
16
32
IA-125D
25.2
93
586
0.107
0.82
2.9
4.1
16
32
IT-1
6.5
24
39
22
500
1000
60
240
480
IT-2
6.5
24
39
22
500
1000
60
240
480
ID-1
10.5
13
34
2.41
16.8
75
210
840
1000
ID-2
10.5
13
34
2.41
16.8
75
210
840
1000
IV-1
25.2
110
693
0.107
0.82
2.9
2.9
11
23
IV-1H
28.0
120
840
0.083
0.65
2.15
2.4
9.5
19
IV-2D
25.2
93
586
0.107
0.82
2.9
4.1
16
32
1. Associated apparatus cFMus approved for connection to Class I, Div 1, Groups A, B, C, D circuits. Uo = Voc, Io = Isc.
2. The entity concept allows connection of approved intrinsically safe apparatus where Voc ≤ Vmax, Isc ≤ Imax, Po ≤ Pmax, Ca ≥ Ci + Ccable, La ≥ Li
+ Lcable.
3. Ca and La are tabulated individually, each for a circuit in which the other lumped quantity is absent. For circuits containing both, see UL 60079-25.
4. Ccable is taken from one core to the other core connected to the shield.
5. Channels of multichannel modules are separate intrinsically safe circuits and shall not be interconnected in the field.
6. Installation shall be in accordance with NFPA 70 Article 504 and ANSI/ISA-RP12.06.01.
7. Equipment connected to the nonhazardous terminals shall not use or generate more than 250 Vrms.
8. No revision to this drawing without FM Approvals authorization.
```

## 26-118\_DS-Set-3\_IO\_Panel\_and\_DC\_Power.pdf

[Open the file](inputs/26-118_DS-Set-3_IO_Panel_and_DC_Power.pdf) · PDF, 50 KB

```
--- page 1 of 4 ---
KAS job 26-118  |  Data sheet set 3: PLC I/O, panel devices, DC power  |  Compiled 08/03/2026 W. Carlson
Page 1
LOCKHART
PD-1  |  LX-30 I/O manual ch. 5 (extract)
LX-30 analog input modules, 4-20 mA
Item
AI8-S
AI8-G
AI8-H
AI8-HI
Channels
8
8
8
8
Input circuit
Two-wire. Module puts 24 V
on every channel and
measures the return
250 ohm, unpowered
250 ohm, unpowered
250 ohm, unpowered
Reference
All channels to module 24 V
supply
Single-ended, negatives
common to 0 V DC bus
Single-ended, negatives
common to 0 V DC bus
Differential; 250 V isolation
channel to channel and to
bus
HART pass-through
No
No
Yes
Yes
Error, 0 to 60 C
±0.10 % of span
±0.10 % of span
±0.05 % of span
±0.05 % of span
Current at 24 V
0.24 A (loops loaded)
0.10 A
0.12 A
0.13 A
Heat dissipated
4.6 W
2.4 W
2.9 W
3.2 W
Each module takes one slot. Base LXB-8 has eight slots for I/O. Module ambient 0 to 60 C in free air within the enclosure.
LOCKHART
PD-2  |  LX-30 I/O manual ch. 6 (extract)
LX-30 thermocouple, millivolt and voltage input modules
Item
TC4
TC4-X
UV4
Channels
4, isolated
4, isolated
4, isolated
Ranges
TC B E J K N R S T; ±80 mV
TC as TC4; ±80 mV; ±1,250 mV
±2.5 V; 0-10 V
Error, 0 to 60 C
Type K, N ±2.5 F; Type R, S ±2.2 F,
cold junction included
As TC4; ±0.04 % on ±1,250 mV
±0.05 % of range
Input resistance
> 10 Mohm
10 Mohm
1 Mohm
Open-circuit detection
0.4 µA through the source, continuous;
drives upscale
0.4 µA through the source, continuous
on all ranges; drives upscale
None
Current at 24 V
0.085 A
0.095 A
0.08 A
Heat dissipated
2.0 W
2.3 W
1.9 W

--- page 2 of 4 ---
KAS job 26-118  |  Data sheet set 3: PLC I/O, panel devices, DC power  |  Compiled 08/03/2026 W. Carlson
Page 2
LOCKHART
PD-3  |  LX-30 I/O manual ch. 7, 9 (extract)
LX-30 safety and discrete modules
Module
Channels
Circuit
Functional safety
Error
Current
Heat
SAI8
8 analog
4-20 mA, 250 ohm, unpowered, differential
and isolated, HART pass-through
SIL 2
±0.10 % of
span
0.17 A
4.1 W
DI16
16 discrete in
24 VDC sink/source, 6 mA
None
0.10 A
2.4 W
SDI8
8 discrete in
24 VDC, pulse tested
SIL 2 (SIL 3 paired)
0.125 A
3.0 W
DO8
8 discrete out
24 VDC, 0.5 A
None
0.09 A
2.2 W
SDO4
4 discrete out
24 VDC, 2 A, 0.4 ms off-pulse test
SIL 2 (SIL 3 paired)
0.14 A
3.4 W
CPU LX-30S accepts safety and standard modules on the same base.
FERRITER
PD-4  |  Cat. section 9, rev C
SC series millivolt signal conditioners
Item
SC-MV
SC-HZ
Input range
0-100 mV to 0-2 V, configurable
0-100 mV to 0-2 V, configurable
Input resistance
1 Mohm
> 1,000 Mohm
Input bias current
50 nA
< 1 nA
Error, 0 to 60 C
±0.05 % of span
±0.05 % of span
Output
4-20 mA source, 500 ohm, isolated
4-20 mA source, 500 ohm, isolated
Open-circuit detection
Upscale, selectable on or off
By timed impedance test, 1 s every 4 h, output held
Supply
24 VDC, 45 mA, 1 W
24 VDC, 45 mA, 1 W
Width
17.5 mm
17.5 mm
TORRANCE
PD-5  |  TI-40/50 series rev 4
LT-41, LM-50 and LM-53 door-mount temperature instruments
Item
LT-41
LM-50
LM-53
Type
PID controller, two alarm relays
(latching or nonlatching)
High or low limit
High or low limit
Inputs
TC B E J K N R S T; Pt100
TC J (to 1,400 F), K (to 1,800 F)
TC J K N R S; K to 2,300 F, R and S
to 3,000 F
Open thermocouple
Upscale
Output opens
Output opens
Reset
From keypad or input
Manual, after condition clears
Manual, after condition clears
Error
±0.1 % of span
±3 F
±4 F
Approval
UL 61010-1
FM Approved, Class 3545; UL
61010-1
FM Approved, Class 3545; UL
61010-1
Supply
120 VAC
120 VAC
120 VAC

--- page 3 of 4 ---
KAS job 26-118  |  Data sheet set 3: PLC I/O, panel devices, DC power  |  Compiled 08/03/2026 W. Carlson
Page 3
VOLTERA
DC-1  |  VS-PS rev 7
PS series DIN-rail power supplies
Item
PS-5
PS-10
PS-20
Rated output at 24 V
5 A
10 A
20 A
Efficiency
92 %
94 %
94 %
Width
40 mm
50 mm
75 mm
Ambient
-25 to 70 C, see curve
Same
Same
Approval
cULus listed, UL 61010-2-201
Same
Same
Output derating with ambient temperature around the supply
0
10
20
30
40
50
60
70
0
20
40
60
80
100
120
Ambient, C  (2.5 % per K above 50 C)
% of rated current
All models
VOLTERA
DC-2  |  VS-UPS rev 5
UPS-10 series DC UPS controllers
Item
UPS-10V
UPS-10M
Batteries
BV modules only
BV or BL modules, selector switch
Output current, mains and buffer
10 A
10 A
Output in buffer mode
Battery voltage less 0.5 V (27.0 to 20.5 V)
Battery voltage less 0.5 V (28.0 to 21.0 V)
Efficiency in buffer mode
96 %
96 %
Charging current, drawn from the 24 V supply
1.5 A
BV 1.5 A; BL 3.5 A (fixed)
Own heat
5 W
5 W
Ambient
-25 to 60 C
-25 to 60 C
Width
60 mm
60 mm

--- page 4 of 4 ---
KAS job 26-118  |  Data sheet set 3: PLC I/O, panel devices, DC power  |  Compiled 08/03/2026 W. Carlson
Page 4
VOLTERA
DC-3  |  VS-BAT rev 9
BV and BL battery modules
Item
BV-7
BV-12
BL-6
BL-10
Chemistry
VRLA AGM
VRLA AGM
LiFePO4 with BMS
LiFePO4 with BMS
Nominal
24 V, 7.2 Ah (20 h)
24 V, 12 Ah (20 h)
25.6 V, 6 Ah
25.6 V, 10 Ah
Operating ambient
0 to 40 C
0 to 40 C
-20 to 60 C discharge, 0 to
60 C charge
-20 to 60 C discharge, 0 to
60 C charge
Design life at 25 C
5 years
5 years
12 years
12 years
Size W × H × D, mm
165 × 110 × 160
205 × 110 × 165
110 × 130 × 125
140 × 130 × 125
Approval
UL 1989
UL 1989
UL 1973
UL 1973
Discharge current available at the battery for a given time, new module, 25 C (A)
Time
BV-7
BV-12
BL-6
BL-10
30 min
7.8
12.6
11.0
15.0
45 min
5.8
9.6
7.5
12.6
60 min
4.6
7.6
5.7
9.5
90 min
3.4
5.6
3.8
6.4
2 h
2.7
4.5
2.8
4.8
One battery module per UPS controller. Modules shall not be paralleled.
```

## 26-118\_Instrument\_and\_IO\_List\_RevC.xlsx

[Open the file](inputs/26-118_Instrument_and_IO_List_RevC.xlsx) · Excel workbook, 11 KB

**Sheet: Loop list**

| 26-118  Instrument and I/O list |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev C, 07/29/2026, G. Pierce.  Maple Rapids Heat Treating, EG-6000 generator and H2/N2 blend panel.  Scope KAS = select. Scope other = shown for reference only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | Stream | Area | Signal | Class (C control, S safety interlock) | Range | Alarm / trip | Fault output | Max. error (spec 4.1) | Check point | Scope | P&amp;ID | Remarks |
| PIT-301 | Natural gas supply pressure | NG | A1 | Analog in | C | 0-10 psig | Low alarm 3 psig | Low | ±0.5 % span |   | KAS | P-101 |   |
| PDIT-303 | Reaction gas flow element DP | NG | A1 | Analog in | C | 0-25 inWC |   | High | ±0.15 % span |   | KAS | P-101 | Ratio control, air/gas |
| BE-306 | Burner flame scanner | NG |   |   | S |   |   |   |   |   | Burner package | P-101 | Wired to burner control |
| XV-307 A/B | Burner gas safety shutoff valves | NG |   |   | S |   |   |   |   |   | Burner package | P-101 | Wired to burner control |
| PSL-308 | Burner gas low pressure switch | NG |   |   | S |   |   |   |   |   | Burner package | P-101 | Wired to burner control |
| TE-310 | Retort temperature, control | RX | Unclassified | Thermocouple | C | 0-2,200 F | Setpoint 1,950 F | Upscale | ±4.5 F | 1,950 F | KAS | P-102 | Catalyst bed |
| TE-311 / TSHH-311 | Retort excess temperature | RX | Unclassified | Thermocouple to door device, contact to safety string | S | 0-2,200 F | Trip 2,025 F | Trip | ±10 F | 2,025 F | KAS | P-102 | Contact also to safety DI. Trips burner |
| AE-312 | Generator oxygen probe OP-9 | RX | Unclassified | mV | C | 0-1,250 mV |   |   | ±2.0 mV | 1,120 mV | KAS (interface only) | P-102 | Probe by process group. Dew point calculated in PLC |
| PIT-320 | RX header pressure | RX | A2 | Analog in | C | 0-20 inWC |   | High | ±0.15 % span |   | KAS | P-103 | Header control |
| PIT-321 | RX header pressure, high-high | RX | A2 | Analog in | S | 0-30 inWC | HH trip 24 inWC | High | ±1.0 % span |   | KAS | P-103 | Trips compressor |
| TE-322 | RX cooler outlet temperature | RX | A2 | RTD | C | 0-250 F | High alarm 120 F | High | ±2.0 F | 120 F | KAS | P-103 |   |
| TE-323 | RX compressor discharge temperature | RX | A2 | RTD | S | 0-250 F | HH trip 180 F | High | ±2.0 F | 180 F | KAS | P-103 | Trips compressor |
| LSH-325 | RX cooler condensate pot level | RX | A2 | NAMUR switch | C |   | High alarm |   |   |   | KAS | P-103 | Fork, 3/4 NPT |
| AIT-330A | RX gas CO | RX | Unclassified | Analog in | C | 0-25 % |   |   |   |   | KAS (input only) | P-103 | Analyzer by owner |
| AIT-330B | RX gas CO2 | RX | Unclassified | Analog in | C | 0-1 % |   |   |   |   | KAS (input only) | P-103 | Analyzer by owner |
| AE-340 | Ambient CO, generator operator aisle | Air | Unclassified | Analog in | S | 0-300 ppm | Alarm 35, trip 100 ppm | Low | ±10 % reading | 35 ppm | KAS | P-103 | Source of release: RX header and compressor |
| M-345 | RX compressor motor starter |   | MCC |   | S |   |   |   |   |   | Electrical contractor | P-103 |   |
| PIT-501 | Hydrogen supply pressure | H2 | A3 | Analog in | C | 0-250 psig | Low alarm 60 psig | Low | ±0.5 % span |   | KAS | P-105 | Existing pad cable, pair 1 |
| PIT-502 | Hydrogen supply pressure, high-high | H2 | A3 | Analog in | S | 0-250 psig | HH trip 220 psig | High | ±0.5 % span |   | KAS | P-105 | Existing pad cable, pair 2. Closes XV-504 |
| XV-504 | Hydrogen pad isolation valve pilot | H2 | A3 | Discrete out | S |   | De-energize to close |   |   |   | KAS (solenoid) | P-105 | Existing pad cable, pair 4 |
| ZSC-505 | XV-504 closed | H2 | A3 | NAMUR switch | S |   |   |   |   |   | KAS | P-105 | Existing pad cable, pair 3 |
| FIT-510 | Hydrogen flow to blend | H2 | A4 | Analog in | C | 0-3,000 scfh |   | Low | ±2.0 % reading | 300 to 3,000 scfh | KAS | P-106 | 45 psig, 1/2 in. line |
| FIT-511 | Nitrogen flow to blend | N2 | A4 | Analog in | C | 0-6,000 scfh |   | Low | ±2.0 % reading | 600 to 6,000 scfh | KAS | P-106 | 45 psig, 1/2 in. line |
| PIT-512 | Blend header pressure | BL | A4 | Analog in | C | 0-100 psig |   | Low | ±0.5 % span |   | KAS | P-106 |   |
| PIT-513 | Blend header pressure, low-low | BL | A4 | Analog in | S | 0-100 psig | LL trip 15 psig | Low | ±0.5 % span |   | KAS | P-106 | Closes XV-507 |
| ZSC-506 | XV-507 closed | H2 | A4 | NAMUR switch | S |   |   |   |   |   | KAS | P-106 |   |
| XV-507 | Blend panel hydrogen shutoff valve pilot | H2 | A4 | Discrete out | S |   | De-energize to close |   |   |   | KAS (solenoid) | P-106 |   |
| AE-520 | Combustible gas at blend panel | Air | A4 | Analog in | S | 0-100 % LEL | Alarm 20, trip 40 % LEL | Low | ±5 % LEL | 40 % LEL | KAS | P-106 | 12 in. above panel hood. Closes XV-504 and XV-507 |
| PI-514 | Blend header gauge | BL | A4 | Local |   | 0-160 psig |   |   |   |   | Mechanical | P-106 |   |

**Sheet: Streams**

| Process streams |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From V. Evans heat and material balance, 07/20/2026. Volume %, dry. |   |   |   |   |   |   |   |   |   |
| Stream | Description | CH4 | C2H6 and heavier | CO | CO2 | H2 | N2 | Pressure | Temperature |
| NG | Natural gas | 94.1 | 4.2 | 0 | 0.7 | 0 | 1 | 5 psig | 60 F |
| RX | Endothermic gas, after cooler | 0.4 | 0 | 19.8 | 0.3 | 40.2 | 39.3 | 12 inWC | 95 F |
| H2 | Hydrogen, tube trailer, after pad regulator | 0 | 0 | 0 | 0 | 99.995 | 0.005 | 200 psig max. at pad, 45 psig at blend panel | -22 to 104 F |
| N2 | Nitrogen, plant liquid supply | 0 | 0 | 0 | 0 | 0 | 99.998 | 45 psig | 70 F |
| BL | Blend to annealing furnaces | 0 | 0 | 0 | 0 | 10 to 50 | balance | 40 psig | 70 F |
| scfh at 70 F and 14.7 psia. |   |   |   |   |   |   |   |   |   |

**Sheet: Cable schedule**

| Cable schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Lengths LCP-1 terminal to instrument, from routing on 26-118-E-101 |   |   |   |   |   |   |
| Tags | From | To | Route | Length, ft | Cable | Remarks |
| PIT-501, PIT-502, ZSC-505, XV-504 | LCP-1 | JB-5 | Underground conduit, existing | 690 | Existing 4 pair, 18 AWG | Scaled from site plan |
| PIT-501, PIT-502, ZSC-505, XV-504 | JB-5 | Instrument | Pad, new | 30 | By selection |   |
| FIT-510, FIT-511, PIT-512, PIT-513, ZSC-506, XV-507, AE-520 | LCP-1 | A4 | Tray T2, new | 130 | By selection |   |
| PIT-320, PIT-321, TE-322, TE-323, LSH-325 | LCP-1 | A2 | Tray T2, new | 95 | By selection |   |
| PIT-301, PDIT-303 | LCP-1 | A1 | Tray T1, new | 70 | By selection |   |
| TE-310, TE-311, AE-312 | LCP-1 | Generator | Tray T1, new | 110 | By selection |   |
| AIT-330A/B, AE-340 | LCP-1 | Analyzer cabinet / aisle | Tray T1, new | 120 | By selection |   |

**Sheet: Rev log**

| Revision log |   |   |   |
|---|---|---|---|
| Rev | Date | By | Change |
| A | 06/15/2026 | G. Pierce | First issue for quote |
| B | 07/09/2026 | G. Pierce | Blend panel added. PIT-513, ZSC-506, XV-507 added |
| C | 07/29/2026 | G. Pierce | PIT-502 trip 220 psig was 235. AE-340 moved to operator aisle. Pad cable pairs assigned |

## KAS\_Approved\_Component\_Library\_2026-07.xlsx

[Open the file](inputs/KAS_Approved_Component_Library_2026-07.xlsx) · Excel workbook, 11 KB

**Sheet: Library**

| KAS Approved Component Library |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Extract for job 26-118, July 2026 issue, W. Carlson. Stock = held at Flint. Order = approved, bought per job. Data sheet numbers refer to the 26-118 data sheet sets. |   |   |   |   |   |   |   |   |
| KAS P/N | Manufacturer | Model | Category | Description | Supply | Data sheet | Last job | Note |
| 40-1101 | Norvane | 3150-1S | Pressure / DP | DP/gauge transmitter, range 1 (URL 25 inWC), 316L diaphragm | Stock | FI-1 | 25-204 | EG-series standard |
| 40-1102 | Norvane | 3150-1H | Pressure / DP | DP/gauge transmitter, range 1 (URL 25 inWC), alloy C-276 diaphragm | Order | FI-1 | 23-087 |   |
| 40-1104 | Norvane | 3150-2S | Pressure / DP | DP/gauge transmitter, range 2 (URL 250 inWC), 316L diaphragm | Stock | FI-1 | 26-031 | EG-series standard |
| 40-1107 | Norvane | 3150-3S | Pressure / DP | Gauge transmitter, range 3 (URL 300 psi), 316L diaphragm | Stock | FI-1 | 26-031 | EG-series standard |
| 40-1109 | Norvane | 3150-3G | Pressure / DP | Gauge transmitter, range 3 (URL 300 psi), gold-plated 316L diaphragm | Order | FI-1 | 22-140 |   |
| 40-1121 | Hallmont | HP40-1S | Pressure / DP | DP/gauge transmitter, range 1 (URL 100 inWC), 316L diaphragm | Order | FI-2 | 25-166 |   |
| 40-1122 | Hallmont | HP40-2S | Pressure / DP | Gauge transmitter, range 2 (URL 30 psi), 316L diaphragm | Order | FI-2 | 25-166 |   |
| 40-1123 | Hallmont | HP40-3S | Pressure / DP | Gauge transmitter, range 3 (URL 300 psi), 316L diaphragm | Stock | FI-2 | 26-009 |   |
| 40-1124 | Hallmont | HP40-3H | Pressure / DP | Gauge transmitter, range 3 (URL 300 psi), alloy C-276 diaphragm | Order | FI-2 | 24-051 |   |
| 40-1125 | Hallmont | HP40-3G | Pressure / DP | Gauge transmitter, range 3 (URL 300 psi), gold-plated 316L diaphragm | Order | FI-2 | 24-118 |   |
| 40-1140 | Dessel | D10-300 | Pressure / DP | Compact gauge transmitter, 0-300 psi, 4-20 mA only | Stock | FI-3 | 26-044 | Utility air and water |
| 40-1201 | Ferriter | RT-A3 | Temperature | Pt100 Class A, 3-wire, 1/4 in. 316 sheath, connection head | Stock | FI-4 | 26-031 |   |
| 40-1202 | Ferriter | RT-B3 | Temperature | Pt100 Class B, 3-wire, 1/4 in. 316 sheath, connection head | Stock | FI-4 | 26-044 |   |
| 40-1210 | Ferriter | TTH-1 | Temperature | Head-mount RTD/TC transmitter, 2-wire, HART | Stock | FI-4 | 26-009 |   |
| 40-1212 | Ferriter | TTH-2 | Temperature | Head-mount RTD/TC transmitter, 2-wire, HART, SIL 2 | Order | FI-4 | 25-118 |   |
| 40-1231 | Ferriter | TCK-S | Temperature | Type K simplex, standard limits, 8 AWG, alloy protection tube | Stock | FI-5 | 26-031 |   |
| 40-1232 | Ferriter | TCK-X | Temperature | Type K simplex, special limits, 8 AWG, alloy protection tube | Stock | FI-5 | 26-031 | EG-series standard to 1,900 F |
| 40-1235 | Ferriter | TCN-X | Temperature | Type N simplex, special limits, 8 AWG, alloy protection tube | Order | FI-5 | 24-118 |   |
| 40-1241 | Ferriter | TCS-S | Temperature | Type S simplex, standard limits, 24 AWG, 99.7% alumina double bore and tube | Stock | FI-5 | 25-166 |   |
| 40-1242 | Ferriter | TCS-X | Temperature | Type S simplex, special limits, 24 AWG, 99.7% alumina double bore and tube | Order | FI-5 | 25-204 |   |
| 40-1243 | Ferriter | TCS-XD | Temperature | Type S duplex, special limits, 24 AWG, two elements in one 99.7% alumina tube | Stock | FI-5 | 25-204 |   |
| 40-1301 | Brightwater | CM-25 | Flow | Coriolis mass flowmeter, 1/4 in., 2-wire loop powered | Stock | FI-6 | 26-009 | Used on both gases on last two blend panels |
| 40-1305 | Aldine | TM-20 | Flow | Inline thermal mass flowmeter, 4-wire 24 VDC | Stock | FI-7 | 25-118 |   |
| 40-1306 | Aldine | TM-30 | Flow | Inline thermal mass flowmeter, 4-wire 24 VDC, Group B version | Order | FI-7 | 22-140 |   |
| 40-1310 | Aldine | VA-50 | Flow | Metal-tube variable-area flowmeter, 2-wire transmitter | Stock | FI-8 | 26-044 |   |
| 40-1315 | Norvane | IO-15 | Flow | Integral orifice assembly, 1/2 in., close-coupled to 3150-2S | Order | FI-8 | 23-087 |   |
| 40-1401 | Sturgis | PX-12N | Switch / valve | Inductive proximity sensor, NAMUR, M12 | Stock | FI-9 | 26-031 | Valve-position standard |
| 40-1402 | Sturgis | PX-12L | Switch / valve | Inductive proximity sensor, NAMUR, M12, low temperature | Order | FI-9 | 24-118 |   |
| 40-1403 | Sturgis | PX-12E | Switch / valve | Inductive proximity sensor, NAMUR, M12, export version | Stock | FI-9 | 25-090 | Left over from 25-090 (Monterrey) |
| 40-1411 | Sturgis | LF-10 | Switch / valve | Vibrating-fork level switch, NAMUR | Stock | FI-9 | 26-031 |   |
| 40-1412 | Sturgis | LF-20 | Switch / valve | Vibrating-fork level switch, NAMUR, extended approval | Order | FI-9 | 22-140 |   |
| 40-1421 | Corvane | SV-8L | Switch / valve | 3/2 NAMUR-mount pilot solenoid, intrinsically safe coil | Stock | FI-10 | 26-009 |   |
| 40-1422 | Corvane | SV-8S | Switch / valve | 3/2 NAMUR-mount pilot solenoid, intrinsically safe coil, low current | Order | FI-10 | 23-087 |   |
| 40-1501 | Kestrel | GD-IR | Gas detection | Infrared point combustible gas detector, 0-100% LEL | Stock | FI-11 | 26-044 | House standard for natural gas |
| 40-1502 | Kestrel | GD-CAT | Gas detection | Catalytic bead combustible gas detector, 0-100% LEL | Order | FI-11 | 24-118 |   |
| 40-1511 | Kestrel | GD-CO | Gas detection | Electrochemical CO detector, 0-300 ppm | Stock | FI-11 | 26-031 | EG-series standard |
| 40-1512 | Kestrel | GD-COX | Gas detection | Electrochemical CO detector, 0-300 ppm, filtered four-electrode cell | Order | FI-11 | 23-012 |   |
| 40-2101 | Pallister | IA-128S | IS interface | Transmitter power-supply isolator, 1 channel, HART | Stock | IS-1 | 26-031 | EG-series standard |
| 40-2102 | Pallister | IA-125S | IS interface | Transmitter power-supply isolator, 1 channel, HART | Stock | IS-1 | 26-044 |   |
| 40-2103 | Pallister | IA-125D | IS interface | Transmitter power-supply isolator, 2 channels, HART | Stock | IS-1 | 26-009 |   |
| 40-2108 | Pallister | ZB-128 | IS interface | Shunt-diode safety barrier, 28 V, 300 ohm | Stock | IS-1 | 25-090 |   |
| 40-2111 | Pallister | IT-1 | IS interface | RTD/TC temperature converter, 1 channel, 4-20 mA out | Stock | IS-2 | 26-031 |   |
| 40-2112 | Pallister | IT-2 | IS interface | RTD/TC temperature converter, 2 channels, 4-20 mA out | Stock | IS-2 | 26-009 |   |
| 40-2121 | Pallister | ID-1 | IS interface | NAMUR switch amplifier, 1 channel | Stock | IS-2 | 26-031 |   |
| 40-2122 | Pallister | ID-2 | IS interface | NAMUR switch amplifier, 2 channels | Stock | IS-2 | 26-031 |   |
| 40-2131 | Pallister | IV-1 | IS interface | Solenoid driver, 1 channel | Stock | IS-3 | 26-009 |   |
| 40-2132 | Pallister | IV-1H | IS interface | Solenoid driver, 1 channel, high output | Order | IS-3 | 24-118 |   |
| 40-2134 | Pallister | IV-2D | IS interface | Solenoid driver, 2 channels | Stock | IS-3 | 26-031 |   |
| 40-3101 | Lockhart | AI8-S | PLC I/O | Analog input, 8 ch, 4-20 mA, powers the loop | Stock | PD-1 | 26-044 | KAS standard AI |
| 40-3102 | Lockhart | AI8-G | PLC I/O | Analog input, 8 ch, 4-20 mA / 0-10 V | Stock | PD-1 | 26-031 |   |
| 40-3105 | Lockhart | AI8-H | PLC I/O | Analog input, 8 ch, 4-20 mA, HART | Stock | PD-1 | 26-009 |   |
| 40-3106 | Lockhart | AI8-HI | PLC I/O | Analog input, 8 ch, 4-20 mA, HART, isolated | Order | PD-1 | 25-204 |   |
| 40-3111 | Lockhart | TC4 | PLC I/O | Thermocouple input, 4 ch | Stock | PD-2 | 26-031 |   |
| 40-3112 | Lockhart | TC4-X | PLC I/O | Thermocouple / millivolt input, 4 ch, extended range | Stock | PD-2 | 26-009 |   |
| 40-3115 | Lockhart | UV4 | PLC I/O | Voltage input, 4 ch | Stock | PD-2 | 26-044 |   |
| 40-3121 | Lockhart | SAI8 | PLC I/O | Safety analog input, 8 ch, 4-20 mA | Order | PD-3 | 26-009 |   |
| 40-3131 | Lockhart | DI16 | PLC I/O | Discrete input, 16 ch, 24 VDC | Stock | PD-3 | 26-044 |   |

… (23 more rows in the original file)

**Sheet: Cable data**

| Note 1. Cable electrical data |   |   |   |   |   |
|---|---|---|---|---|---|
| Wabash Wire, per foot unless stated |   |   |   |   |   |
| Model | Core to core, pF/ft | Core to other core and shield, pF/ft | Inductance, µH/ft | Loop conductor resistance at 20 C, ohm/1,000 ft per core | Temperature |
| C18-1P | 29 | 52 | 0.17 | 6.5 | -40 to 105 C |
| C18-1T | 29 | 54 | 0.17 | 6.5 | -40 to 105 C |
| C16-2P | 31 | 56 | 0.16 | 4.1 | -40 to 105 C |

## MR-40-9100\_Rev2\_Instrumentation\_Spec.docx

[Open the file](inputs/MR-40-9100_Rev2_Instrumentation_Spec.docx) · Word document, 40 KB

**MAPLE RAPIDS HEAT TREATING CO.**

**Specification MR-40-9100  
Instrumentation and Control for Atmosphere Equipment**

Revision 2, June 8, 2026 Bay 3 atmosphere project Issued by: B. Ward, Plant Engineering

#### 1 General

1.1 This specification covers instruments, control panel components and their interconnection for the endothermic gas generator and the hydrogen/nitrogen blend panel in Bay 3.

1.2 Codes and standards, in the editions adopted in Michigan or latest where none is adopted:

| **Document**        | **Subject**                                                |
|---------------------|------------------------------------------------------------|
| NFPA 70             | National Electrical Code                                   |
| NFPA 86             | Ovens and furnaces                                         |
| NFPA 55             | Compressed gases                                           |
| UL 508A             | Industrial control panels                                  |
| UL 60079-25         | Intrinsically safe electrical systems                      |
| ANSI/ISA-RP12.06.01 | Wiring practices for hazardous locations, intrinsic safety |
| NAMUR NE 43         | Signal level for fault information                         |

1.3 Where requirements differ the more stringent applies. The Supplier shall list any requirement not met, with the reason and the value achieved. An unlisted departure will be treated as a defect.

1.4 Precedence: written instruction from the Owner’s engineer, then the instrument list, then this specification.

#### 2 Site conditions

| **Location**                     | **Ambient**                | **Notes**                                                       |
|----------------------------------|----------------------------|-----------------------------------------------------------------|
| Bay 3 mezzanine, including LCP-1 | 50 to 113 F (10 to 45 C)   | Quench oil mist and dust. Panel enclosures NEMA Type 12, sealed |
| Hydrogen pad, outdoors           | -22 to 104 F (-30 to 40 C) | Equipment in direct sun: design to 122 F (50 C)                 |
| Analyzer cabinet                 | 65 to 85 F (18 to 29 C)    | Conditioned                                                     |

2.1 Panel fans, vents, filters, air conditioners and compressed-air coolers are not accepted in Bay 3.

#### 3 Hazardous locations

3.1 The Owner sets the extent and division of classified areas. The Supplier sets the gas group from the stream served and the stream composition.

3.2 Field circuits entering a Class I location shall be intrinsically safe under the entity concept, with calculations for each circuit.

3.3 Exceptions: (a) fixed gas detectors may be explosion-proof; (b) in Division 2 only, where no approved intrinsically safe instrument performs the duty, equipment listed for Class I, Division 2 and the gas group may be used. Each use of (b) shall be identified to the Owner.

3.4 Interfaces shall be galvanically isolated. Shunt-diode barriers are not accepted. The plant has no dedicated intrinsic-safety ground.

3.5 Equipment in classified locations shall be listed or approved by a Nationally Recognized Testing Laboratory for the class, division and group.

3.6 Existing cable may be reused where the Supplier shows it is suitable.

#### 4 Measurement

4.1 Maximum error in the instrument list is for the sensor or transmitter, the interface and the PLC input together, combined as root sum of squares of the stated limits, at the check point where one is given. Where a limit has two terms, such as percent of reading and percent of full scale, add the two terms first. Extension wire and process effects are excluded.

4.2 Analog transmission shall be 4-20 mA. Transmitter fault output shall be set as listed, and the PLC shall tell a failed transmitter from a process value out of range.

4.3 HART data from HART instruments shall be readable through the PLC input modules. Multiplexers are not accepted.

4.4 Wetted materials shall suit the stream at the stated pressure and temperature for a 15-year life.

4.5 Transmitters shall be rated for the site conditions in Section 2 without heaters.

#### 5 Safety interlocks

5.1 Interlocks for the generator shall comply with NFPA 86.

5.2 Safety interlock signals shall share no sensor, interface module or PLC I/O module with control signals. Safety signals may share modules with each other.

5.3 Devices in PLC-based safety interlocks shall be suitable for SIL 2. PLC inputs and outputs for these interlocks shall be safety-rated modules.

5.4 Interlocks shall be de-energize to trip. Loss of signal shall trip.

5.5 Final element pilots shall operate reliably over the full range of ambient and supply conditions.

#### 6 PLC inputs and outputs

6.1 PLC family: Lockhart LX-30, CPU LX-30S. At least one spare channel on each module installed.

6.2 Thermocouples shall connect to the PLC or limit device in matching extension wire.

#### 7 Control panel

7.1 At least 20 percent of the length of the intrinsically safe rail shall be free after installation, counting the clearances the module manufacturer requires.

7.2 Components shall be used within their ratings at the temperature inside the closed panel at maximum ambient. The Supplier shall calculate that temperature.

7.3 The 24 VDC supply shall not exceed 80 percent of its rating at panel internal temperature with all loads on and the battery charging.

7.4 On loss of mains, all 24 VDC loads shall run for at least 60 minutes. This applies throughout a five-year battery replacement interval.

7.5 Battery and charger shall be inside LCP-1.

#### 8 Submittals

8.1 Component selection schedule by tag, with manufacturer and model.

8.2 Intrinsic safety, loop voltage, measurement error, panel temperature, DC load and battery calculations.

8.3 List of departures under 1.3 and exceptions under 3.3(b).
