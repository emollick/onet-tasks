# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DVPR\_SM-60D.xlsx

[Open the file](inputs/DVPR_SM-60D.xlsx) · Excel workbook, 9 KB

**Sheet: Articles**

| DVP&amp;R articles, as built |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Compiled by Dana Stephens, Test Laboratory, 30 January 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Article | Type | Plate cavity | Groove G mean, mm | Recess R mean, mm | Gasket lot | MEA lot | Compression pack | Shut-off valve | Manifold | Collectors | Built |
| DV-07 | Full stack, 60 cells | 1 (tool trial) | 0.604 | 0.1404 | 2538, E60P, H 0.829 | 5490, NG-25, T 0.481, t 0.230 | Rev A | -1 | Rev B | Rev B | October 2025 |
| DV-08 | Full stack, 60 cells | 1 (tool trial) | 0.603 | 0.1401 | 2538, E60P, H 0.829 | 5490, NG-25, T 0.481, t 0.230 | Rev A | -1 | Rev B | Rev B | October 2025 |
| DV-09 | Full stack, 60 cells | 2 (tool trial) | 0.636 | 0.1578 | 2538, E60P, H 0.829 | 5497, NG-25, T 0.509, t 0.245 | Rev A | -1 | Rev B | Rev B | November 2025 |
| DV-10 | Component bench |   |   |   |   |   | Rev B (3 packs) | -2 (4 valves) |   |   | January 2026 |

**Sheet: Results**

| DVP&amp;R results, SM-60 Rev D |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Test | Description | Method | Articles | Requirement | Result | Status | Note |
| T1 | Beginning-of-life performance | TP-119 | DV-07, DV-08, DV-09 | 38.4 V minimum at 140 A | 39.9 / 40.0 / 39.7 V | Pass |   |
| T2 | Durability, 2,500 h with 600 start/stops | DVP 4.2 | DV-07 | Voltage loss ≤ 10 % at 140 A | 4.1 % at 2,500 h | Pass | Completed 26 January 2026 |
| T3a | Freeze/thaw, −40 °C, 50 cycles, with cold starts | DVP 4.3 | DV-08 | No external leak over limit, voltage loss ≤ 3 % | Decay 0.16 kPa after, loss 0.9 % | Pass |   |
| T3b | Freeze/thaw, −25 °C, 50 cycles, with cold starts | DVP 4.3 | DV-09 | As T3a | Decay 0.19 kPa after, loss 1.1 % | Pass |   |
| T4 | Vibration and shock, wayside profile | AREMA C&amp;S 11.5.1 | DV-08, DV-09 | No leak, no loose hardware | None | Pass | Run after T3 |
| T5 | Leakage over temperature, −25 to +80 °C | TP-118 | DV-07, DV-09 | 0.40 kPa maximum at each step | 0.21 kPa worst | Pass | In chamber, 4 h soak at each step |
| T6 | Insulation with coolant | TP-121 | DV-07, DV-08 | 1 MΩ minimum | 3.8 MΩ worst | Pass | Coolant 2.2 µS/cm |
| T7 | Proof pressure, 150 kPa, all circuits | DVP 4.7 | DV-07, DV-09 | No rupture, no permanent set | None | Pass |   |
| T8 | Compression pack load hold | DVP 4.8 | DV-10 | Load loss ≤ 3 % after 24 h at working height | 0.6 % | Pass | 3 packs Rev B |
| T9 | Shut-off valve endurance | DVP 4.9 | DV-10 | 100,000 cycles, seat leakage ≤ 5 mL/h | 1.2 mL/h worst | Pass | 4 valves SOV-3105-2, run on hydrogen |

**Sheet: Coverage**

| Tests required by item and laboratory remark |   |   |   |   |
|---|---|---|---|---|
| Item | Part | Tests that apply | Articles | Laboratory remark |
| 1 | BPP-2100 D | T1 to T7 | DV-07, DV-08, DV-09 | Tested |
| 2 | GSK-2210 C, compound E60P | T1 to T5, T7 | DV-07, DV-08, DV-09 | Tested |
| 2 | GSK-2210 C, compound E60S | T1 to T5, T7 | None | Covered by similarity: same hardness, same ASTM D2000 callout. Two pilot modules passed end of line. |
| 3 | MEA-2300 C | T1 to T5 | DV-07, DV-08, DV-09 | Tested |
| 4 | CMP-2410 B | T2, T3, T4, T8 | DV-10 for T8 | T2 to T4 covered by similarity: same load curve as Rev A |
| 5 | SOV-3105-2 | T3, T4, T9 | DV-10 for T9 | T3 and T4 covered by data sheet |
| 6 | MNF-2520 B | T2 to T7 | DV-07, DV-08, DV-09 | Tested |
| 7 | CCP-2610 B | T1, T2, T6 | DV-07, DV-08, DV-09 | Tested |

## ECO-25-118\_SM-60\_RevD.pdf

[Open the file](inputs/ECO-25-118_SM-60_RevD.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
ECO-25-118  |  SM-60 Rev D  |  Bay de Noc Signal & Power Company
Page 1
Bay de Noc Signal & Power Company
Engineering Change Order ECO-25-118
SM-60 stack module, Revision C to Revision D
Opened
17 September 2025
Package issued
30 January 2026
Program
TSP-5 cabinet, 2026 production
Program manager
Carmen Franklin
Reason
Move plates from machined to molded, add capacity,
remove cost ahead of the 2026 orders
Status
Awaiting PRA-26-004
Section 1   Items in the change
Item
Part number
Rev
Description
What changed
Interchange
1
BPP-2100
C → D
Bipolar plate, bonded
pair
Machined graphite replaced by
compression-molded graphite/vinyl ester.
Two-cavity tool.
No. Rev C stock is
exhausted.
2
GSK-2210
B → C
Cell gasket, molded
EPDM
New bead profile for the molded groove. Lots
2547 and 2551 in compound E60P. Lot 2603 in
compound E60S, which the supplier proposes
for volume production.
No
3
MEA-2300
B → C
Framed MEA
Frame outline to suit plate Rev D. Membrane,
catalyst and GDL grade unchanged.
No
4
CMP-2410
A → B
Compression pack: 8
tie rods, 32 disc springs
Disc springs zinc plated in place of phosphate
and oil, for appearance and corrosion
resistance. Second source. Cost −31 %.
Yes, A and B
5
SOV-3105
-1 → -2
Anode shut-off valve,
normally closed
Second source: Tri-Lakes TF-220 in place of
Halvorsen HX-12. Cost −38 %.
Yes, -1 and -2
6
MNF-2520
A → B
Coolant and gas
manifold
Machined PPS replaced by molded PPS, 40 %
glass.
Yes, A and B (A
exhausted)
7
CCP-2610
A → B
Current collector, pair
Terminal tab widened from 25 to 32 mm. Same
base metal and plating.
Yes, A and B
Section 2   Drawing requirements (extract)
Item
Requirement
Crit.
1
Groove depth G 0.620 ± 0.040 mm
●
1
Recess depth R 0.1490 ± 0.0150 mm, mean of both faces
●
1
Area-specific resistance ≤ 15 mΩ·cm² at 1.4 MPa; flexural strength ≥ 40 MPa; hydrogen permeation ≤ 2 × 10−6
cm³/(cm²·s)
2
Bead free height H 0.800 ± 0.060 mm
●
2
EPDM, 60 ± 5 Shore A; compression set ≤ 25 % (22 h, 100 °C, ASTM D395 B); TR10 ≤ −40 °C; ASTM D2000
M3BA 610
3
Thickness over active area T 0.495 ± 0.030 mm
●
3
Frame thickness F 0.1000 ± 0.0050 mm
●
3
GDL free thickness t, one layer: report by lot
4
Load at working height 33 to 36 kN per pack; springs 51CrV4, 44 to 49 HRC; finish per ECO
●
5
24 V DC, normally closed; Class I, Division 2; −40 to +60 °C ambient; seat leakage ≤ 5 mL/h at 60 kPa
●
6
Port face flatness ≤ 0.15 mm; length 312.0 ± 0.5 mm; proof 300 kPa, 5 min, no leak
●
7
Copper C110, nickel strike, gold 1.0 µm minimum; contact resistance ≤ 5 mΩ·cm²

--- page 2 of 2 ---
ECO-25-118  |  SM-60 Rev D  |  Bay de Noc Signal & Power Company
Page 2
Section 3   Kit quantities, one SM-60 module
Item
Needed in stack
Kit quantity including spares
1 BPP-2100
61
62
2 GSK-2210
60
62
3 MEA-2300
60
61
4 CMP-2410
1 pack
1
5 SOV-3105
1
1
6 MNF-2520
1
1
7 CCP-2610
1 pair
1
Section 4   Service and rework notes
SOV-3105 is on the outside of the end plate and can be exchanged in about 20 minutes; repeat TP-118 afterwards.
CMP-2410 can be changed only in the press with the stack unloaded. Once a stack has been unloaded its gaskets
and MEAs are scrapped. Plates may be used again after cleaning and inspection.
Section 5   Product certification
The TSP-5 cabinet is listed to ANSI/CSA FC 1. Extract from the listing report, table of critical components:
Component
Maker and model
Ratings shown in the report
Fuel shut-off valve
Halvorsen Controls HX-12
24 V DC, NC, 100 kPa, Class I Div 2 Groups A, B, C, D, −40
to +60 °C
Pressure relief device
Halvorsen Controls RV-06
Set 85 kPa
Hydrogen detector
Kestrel Sensing H2-40
0 to 4 % vol, Class I Div 2 Group B
Controller
Bay de Noc 4400-CTL
Software 3.x
Compartment fan
Alder Motor AM-120
24 V DC, Class I Div 2 Group B
Program entry, 29 January 2026: "Items 4 and 5 are form, fit and function replacements. No certification review
needed."
Section 6   Sign-off before PRA
Function
Name
Date
Remark
Program
Carmen Franklin
30 Jan 2026
Recommend release of all items
Supply Chain
Maria Bishop
30 Jan 2026
All first production lots received
Production
Luis Owens
2 Feb 2026
Line ready. Can complete up to 30 modules between 23
February and 25 March.
Quality
Tamika Watkins
4 Feb 2026
See NCR-26-014
Production release
PRA-26-004
```

## FW\_Purchase\_order\_HSC-60418.eml

[Open the file](inputs/FW_Purchase_order_HSC-60418.eml) · email, 2 KB

```
From: Carmen Franklin <cfranklin@baydenocsignal.com>
To: Production Release Engineer <production.release@baydenocsignal.com>
Cc: Maria Bishop <mbishop@baydenocsignal.com>, Luis Owens <lowens@baydenocsignal.com>
Date: Fri, 13 Feb 2026 13:42:00 -0500
Subject: FW: Purchase order HSC-60418, stack modules

For your information in deciding PRA-26-004. This is the only order against the Rev D module at present. The modules go into the railway's own cabinets, so we ship modules, not complete cabinets.

I will write back to Ms. Gardner on Friday, 20 February, once the authorization is signed.

Carmen Franklin
Program Manager


-----Original message-----
From: Adaeze Gardner, Signal Construction Engineer, Huron & Superior Central Railway
To: Carmen Franklin
Date: Thursday, 12 February 2026
Subject: Purchase order HSC-60418, stack modules

Ms. Franklin,

You asked me to set out how our order breaks down.

The order is for 36 SM-60 modules, all to leave Gladstone by Friday, 27 March 2026.

Phase 1 is 24 modules. Of these, 8 carry suffix -N for the locations north of Cochrane, where the houses are unheated and we have recorded -38 C. The other 16 are the standard module. The Phase 1 line goes into service on 20 April and I cannot move that date.

Phase 2 is 12 modules, all standard. I would like them with the first shipment, because it saves a second freight charge. If some have to follow, I can take them up to Friday, 29 May, but only if I am told the number by Friday, 20 February, as I must book the installation crews.

Please do not send substitutes or units on loan. Each module is recorded against its location by serial number.

Adaeze Gardner
```

## ICD-2001\_RevB\_SM-60\_Interfaces.pdf

[Open the file](inputs/ICD-2001_RevB_SM-60_Interfaces.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
ICD-2001 Rev B  |  Bay de Noc Signal & Power Company
Page 1
Bay de Noc Signal & Power Company
ICD-2001 Rev B   SM-60 Cell and Module Interfaces
Product
SM-60 stack module, 60 cells, 200 cm² active area, liquid cooled
Issued
8 September 2025
Parent
TSP-5 Trackside Standby Power cabinet, 5 kW net, 48 V DC
Status
Released
1   How the cell closes
The SM-60 is a hard-stop design. When the compression pack is at working height the perimeter lands of adjacent
plates close on the MEA frame film. From then on the geometry of the parts, and not the clamp load, sets how far
the seal and the gas diffusion layers (GDLs) are squeezed. One GSK-2210 gasket per cell sits in the groove on the
cathode face and is closed by the frame. The recess depth R is the same on both faces of a plate.
PERIMETER (hard stop: lands close on frame)
ACTIVE AREA
Plate, anode face
Plate, cathode face
G  groove depth
F  frame
R  recess depth
R  recess depth
SEAL
GDL
GDL
Figure 1. Section through one cell at the active-area edge, module clamped. Not to scale.
2   Definitions
Term
Definition
Seal compression
(H − G) / H, where H is the free height of the gasket bead and G is the groove depth.
GDL compression
(T − gap) / (2 × t), where T is the free thickness of the MEA over the active area (both GDLs and the
membrane), t is the free thickness of one GDL, and gap = F + 2R.
3   Limits
Limits apply at every cell of the module, at room temperature, as assembled.
Characteristic
Suffix
Minimum
Maximum
Note
Seal compression
none
18 %
32 %
Standard product, rated −25 °C to +50 °C
Seal compression
-N
22 %
32 %
Northern product, rated −40 °C to +50 °C storage and
start
GDL compression
all
15 %
25 %
Below: contact resistance. Above: loss of gas transport
and risk to the membrane.
Clamp load at working height
all
29 kN
38 kN
Keeps the lands closed at 60 kPa gauge reactant
pressure
A module sold with suffix -N uses the same part numbers as the standard module. Only the seal compression limit
differs.

--- page 2 of 2 ---
ICD-2001 Rev B  |  Bay de Noc Signal & Power Company
Page 2
4   Kitting rule
Each module is kitted from a single plate cavity, a single gasket lot and a single MEA lot, and the three identities are
written on the traveler. Plates carry the cavity number (1 or 2) molded on the lifting tab. Gaskets and MEAs are
identified by the lot number on the bag or tray.
5   Module envelope and services
Interface
Requirement
Overall length over manifold
318 mm maximum (cabinet rail stop)
Manifold mounting
4 × M8 on 120 × 96 mm, ±0.3 mm
Anode supply
Dry hydrogen, 99.97 %, 60 kPa gauge maximum, through shut-off valve SOV-3105 on the end
plate
Coolant
Low-conductivity water/glycol, 5 µS/cm maximum, 78 °C maximum at outlet
Location
Module and valve sit inside the hydrogen compartment, classified Class I, Division 2 on
drawing 4400-AC-01
Rev B: -N limit added; kitting rule moved here from WI-118.   Rev A: first issue, 11 March 2025.
```

## Incoming\_Inspection\_SM-60D.xlsx

[Open the file](inputs/Incoming_Inspection_SM-60D.xlsx) · Excel workbook, 21 KB

**Sheet: Summary**

| Incoming inspection, SM-60 Rev D first production lots |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Inspection plan IP-118. Compiled by Tamika Watkins, Quality, 30 January 2026. All lots of a part number are shown together here; pieces are on the following sheets. |   |   |   |   |   |   |   |   |   |
| Part | Characteristic | Pieces | Low limit | High limit | Minimum | Mean | Maximum | Out of limits | Result |
| BPP-2100 D | Groove depth G, mm | 100 | 0.58 | 0.66 | 0.593 | 0.62 | 0.645 | 0 | Accept |
| BPP-2100 D | Recess depth R, mm | 100 | 0.134 | 0.164 | 0.1377 | 0.149 | 0.1609 | 0 | Accept |
| GSK-2210 C | Bead free height H, mm | 150 | 0.74 | 0.86 | 0.768 | 0.804 | 0.844 | 0 | Accept |
| MEA-2300 C | Thickness over active area T, mm | 100 | 0.465 | 0.525 | 0.476 | 0.495 | 0.516 | 0 | Accept |
| MEA-2300 C | Frame thickness F, mm | 100 | 0.095 | 0.105 | 0.0979 | 0.1 | 0.103 | 0 | Accept |
| CMP-2410 B | Load at working height, kN | 6 | 33 | 36 | 33.8 | 34.6 | 35.3 | 0 | Accept |
| SOV-3105-2 | Seat leakage at 60 kPa, mL/h | 10 |   | 5 | 0.4 | 0.7 | 1.1 | 0 | Accept |
| SOV-3105-2 | Nameplate and voltage check | 60 |   |   |   |   |   | 0 | Accept |
| MNF-2520 B | Overall length, mm | 12 | 311.5 | 312.5 | 312.5 | 312.6 | 312.6 | 9 | Refer to PRA |
| MNF-2520 B | Port face flatness, mm | 12 |   | 0.15 | 0.05 | 0.07 | 0.09 | 0 | Accept |
| CCP-2610 B | Gold thickness, µm | 10 | 1 |   | 1.2 | 1.3 | 1.4 | 0 | Accept |

**Sheet: BPP-2100 D**

| BPP-2100 Rev D, lot P-2601, 100 pieces |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Laser profilometer LP-03, gauge repeatability 0.002 mm (G), 0.0005 mm (R). |   |   |   |   |   |   |   |
| Piece | Date | Lot | Cavity | Groove depth G, mm | Recess depth R, mm (mean of both faces) | Flatness, mm | Inspector |
| 1 | 2026-01-13 | P-2601 | 2 | 0.631 | 0.1596 | 0.05 | TW2 |
| 2 | 2026-01-13 | P-2601 | 1 | 0.606 | 0.1413 | 0.05 | TW2 |
| 3 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1397 | 0.05 | TW2 |
| 4 | 2026-01-13 | P-2601 | 2 | 0.642 | 0.1561 | 0.05 | TW2 |
| 5 | 2026-01-13 | P-2601 | 2 | 0.634 | 0.1577 | 0.04 | TW2 |
| 6 | 2026-01-13 | P-2601 | 1 | 0.604 | 0.1415 | 0.06 | TW2 |
| 7 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1404 | 0.05 | TW2 |
| 8 | 2026-01-13 | P-2601 | 1 | 0.597 | 0.1394 | 0.06 | TW2 |
| 9 | 2026-01-13 | P-2601 | 2 | 0.637 | 0.1586 | 0.03 | TW2 |
| 10 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1398 | 0.04 | TW2 |
| 11 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1405 | 0.04 | TW2 |
| 12 | 2026-01-13 | P-2601 | 2 | 0.638 | 0.1586 | 0.06 | TW2 |
| 13 | 2026-01-13 | P-2601 | 1 | 0.605 | 0.1403 | 0.05 | TW2 |
| 14 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1377 | 0.05 | TW2 |
| 15 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1394 | 0.05 | TW2 |
| 16 | 2026-01-13 | P-2601 | 2 | 0.644 | 0.157 | 0.04 | TW2 |
| 17 | 2026-01-13 | P-2601 | 2 | 0.634 | 0.1578 | 0.04 | TW2 |
| 18 | 2026-01-13 | P-2601 | 1 | 0.597 | 0.1407 | 0.05 | TW2 |
| 19 | 2026-01-13 | P-2601 | 1 | 0.606 | 0.1402 | 0.06 | TW2 |
| 20 | 2026-01-13 | P-2601 | 2 | 0.642 | 0.1556 | 0.06 | TW2 |
| 21 | 2026-01-13 | P-2601 | 1 | 0.604 | 0.1383 | 0.06 | TW2 |
| 22 | 2026-01-13 | P-2601 | 2 | 0.632 | 0.16 | 0.05 | TW2 |
| 23 | 2026-01-13 | P-2601 | 2 | 0.64 | 0.1575 | 0.03 | TW2 |
| 24 | 2026-01-13 | P-2601 | 2 | 0.634 | 0.1585 | 0.04 | TW2 |
| 25 | 2026-01-13 | P-2601 | 1 | 0.607 | 0.1391 | 0.04 | TW2 |
| 26 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1406 | 0.03 | RJ |
| 27 | 2026-01-13 | P-2601 | 2 | 0.635 | 0.157 | 0.06 | RJ |
| 28 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1414 | 0.06 | RJ |
| 29 | 2026-01-13 | P-2601 | 2 | 0.627 | 0.1578 | 0.04 | RJ |
| 30 | 2026-01-13 | P-2601 | 1 | 0.604 | 0.1399 | 0.03 | RJ |
| 31 | 2026-01-13 | P-2601 | 2 | 0.64 | 0.1576 | 0.04 | RJ |
| 32 | 2026-01-13 | P-2601 | 2 | 0.637 | 0.1582 | 0.04 | RJ |
| 33 | 2026-01-13 | P-2601 | 2 | 0.628 | 0.1577 | 0.04 | RJ |
| 34 | 2026-01-13 | P-2601 | 1 | 0.6 | 0.1391 | 0.04 | RJ |
| 35 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1395 | 0.06 | RJ |
| 36 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1429 | 0.04 | RJ |
| 37 | 2026-01-13 | P-2601 | 2 | 0.641 | 0.1587 | 0.03 | RJ |
| 38 | 2026-01-13 | P-2601 | 1 | 0.593 | 0.1417 | 0.04 | RJ |
| 39 | 2026-01-13 | P-2601 | 1 | 0.606 | 0.1402 | 0.04 | RJ |
| 40 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1406 | 0.04 | RJ |
| 41 | 2026-01-13 | P-2601 | 2 | 0.64 | 0.1596 | 0.03 | RJ |
| 42 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1392 | 0.06 | RJ |
| 43 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1379 | 0.03 | RJ |
| 44 | 2026-01-13 | P-2601 | 1 | 0.598 | 0.1398 | 0.05 | RJ |
| 45 | 2026-01-13 | P-2601 | 1 | 0.601 | 0.1398 | 0.05 | RJ |
| 46 | 2026-01-13 | P-2601 | 1 | 0.598 | 0.1405 | 0.05 | RJ |
| 47 | 2026-01-13 | P-2601 | 2 | 0.643 | 0.1589 | 0.05 | RJ |
| 48 | 2026-01-13 | P-2601 | 1 | 0.598 | 0.1407 | 0.03 | RJ |
| 49 | 2026-01-13 | P-2601 | 1 | 0.603 | 0.1408 | 0.03 | RJ |
| 50 | 2026-01-13 | P-2601 | 1 | 0.605 | 0.1424 | 0.03 | RJ |
| 51 | 2026-01-14 | P-2601 | 2 | 0.63 | 0.1591 | 0.05 | TW2 |
| 52 | 2026-01-14 | P-2601 | 2 | 0.64 | 0.1591 | 0.03 | TW2 |
| 53 | 2026-01-14 | P-2601 | 1 | 0.604 | 0.1397 | 0.03 | TW2 |
| 54 | 2026-01-14 | P-2601 | 2 | 0.637 | 0.1555 | 0.04 | TW2 |
| 55 | 2026-01-14 | P-2601 | 2 | 0.639 | 0.1595 | 0.03 | TW2 |
| 56 | 2026-01-14 | P-2601 | 1 | 0.6 | 0.1412 | 0.06 | TW2 |
| 57 | 2026-01-14 | P-2601 | 2 | 0.635 | 0.1604 | 0.05 | TW2 |

… (43 more rows in the original file)

**Sheet: GSK-2210 C**

| GSK-2210 Rev C, 50 pieces per lot |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Optical comparator OC-01, free state, mean of four positions round the gasket. |   |   |   |   |   |   |
| Piece | Date | Lot | Bag | Bead free height H, mm | Hardness, Shore A | Inspector |
| 1 | 2025-11-18 | 2547 | 1 | 0.836 | 59 | KH |
| 2 | 2025-11-18 | 2547 | 1 | 0.826 | 60 | KH |
| 3 | 2025-11-18 | 2547 | 1 | 0.831 | 61 | KH |
| 4 | 2025-11-18 | 2547 | 1 | 0.835 | 59 | KH |
| 5 | 2025-11-18 | 2547 | 1 | 0.82 | 59 | KH |
| 6 | 2025-11-18 | 2547 | 1 | 0.829 | 61 | KH |
| 7 | 2025-11-18 | 2547 | 1 | 0.835 | 60 | KH |
| 8 | 2025-11-18 | 2547 | 1 | 0.829 | 59 | KH |
| 9 | 2025-11-18 | 2547 | 1 | 0.826 | 61 | KH |
| 10 | 2025-11-18 | 2547 | 1 | 0.829 | 61 | KH |
| 11 | 2025-11-18 | 2547 | 2 | 0.824 | 59 | KH |
| 12 | 2025-11-18 | 2547 | 2 | 0.838 | 61 | KH |
| 13 | 2025-11-18 | 2547 | 2 | 0.82 | 60 | KH |
| 14 | 2025-11-18 | 2547 | 2 | 0.838 | 60 | KH |
| 15 | 2025-11-18 | 2547 | 2 | 0.829 | 61 | KH |
| 16 | 2025-11-18 | 2547 | 2 | 0.837 | 59 | KH |
| 17 | 2025-11-18 | 2547 | 2 | 0.827 | 60 | KH |
| 18 | 2025-11-18 | 2547 | 2 | 0.838 | 60 | KH |
| 19 | 2025-11-18 | 2547 | 2 | 0.833 | 61 | KH |
| 20 | 2025-11-18 | 2547 | 2 | 0.825 | 60 | KH |
| 21 | 2025-11-18 | 2547 | 3 | 0.826 | 59 | KH |
| 22 | 2025-11-18 | 2547 | 3 | 0.82 | 60 | KH |
| 23 | 2025-11-18 | 2547 | 3 | 0.831 | 60 | KH |
| 24 | 2025-11-18 | 2547 | 3 | 0.831 | 61 | KH |
| 25 | 2025-11-18 | 2547 | 3 | 0.828 | 61 | KH |
| 26 | 2025-11-18 | 2547 | 3 | 0.844 | 61 | KH |
| 27 | 2025-11-18 | 2547 | 3 | 0.828 | 61 | KH |
| 28 | 2025-11-18 | 2547 | 3 | 0.832 | 61 | KH |
| 29 | 2025-11-18 | 2547 | 3 | 0.837 | 59 | KH |
| 30 | 2025-11-18 | 2547 | 3 | 0.835 | 59 | KH |
| 31 | 2025-11-18 | 2547 | 4 | 0.82 | 61 | KH |
| 32 | 2025-11-18 | 2547 | 4 | 0.828 | 61 | KH |
| 33 | 2025-11-18 | 2547 | 4 | 0.826 | 60 | KH |
| 34 | 2025-11-18 | 2547 | 4 | 0.825 | 59 | KH |
| 35 | 2025-11-18 | 2547 | 4 | 0.83 | 60 | KH |
| 36 | 2025-11-18 | 2547 | 4 | 0.829 | 61 | KH |
| 37 | 2025-11-18 | 2547 | 4 | 0.836 | 60 | KH |
| 38 | 2025-11-18 | 2547 | 4 | 0.826 | 59 | KH |
| 39 | 2025-11-18 | 2547 | 4 | 0.838 | 61 | KH |
| 40 | 2025-11-18 | 2547 | 4 | 0.825 | 61 | KH |
| 41 | 2025-11-18 | 2547 | 5 | 0.822 | 60 | KH |
| 42 | 2025-11-18 | 2547 | 5 | 0.827 | 60 | KH |
| 43 | 2025-11-18 | 2547 | 5 | 0.824 | 61 | KH |
| 44 | 2025-11-18 | 2547 | 5 | 0.838 | 60 | KH |
| 45 | 2025-11-18 | 2547 | 5 | 0.844 | 60 | KH |
| 46 | 2025-11-18 | 2547 | 5 | 0.837 | 61 | KH |
| 47 | 2025-11-18 | 2547 | 5 | 0.827 | 60 | KH |
| 48 | 2025-11-18 | 2547 | 5 | 0.827 | 61 | KH |
| 49 | 2025-11-18 | 2547 | 5 | 0.829 | 59 | KH |
| 50 | 2025-11-18 | 2547 | 5 | 0.826 | 60 | KH |
| 51 | 2025-12-11 | 2551 | 1 | 0.781 | 61 | RJ |
| 52 | 2025-12-11 | 2551 | 1 | 0.79 | 60 | RJ |
| 53 | 2025-12-11 | 2551 | 1 | 0.778 | 59 | RJ |
| 54 | 2025-12-11 | 2551 | 1 | 0.779 | 60 | RJ |
| 55 | 2025-12-11 | 2551 | 1 | 0.773 | 61 | RJ |
| 56 | 2025-12-11 | 2551 | 1 | 0.775 | 60 | RJ |
| 57 | 2025-12-11 | 2551 | 1 | 0.781 | 59 | RJ |

… (93 more rows in the original file)

**Sheet: MEA-2300 C**

| MEA-2300 Rev C, 50 pieces per lot |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Thickness gauge TG-07, 25 kPa foot. GDL thickness is taken from the supplier certificate. |   |   |   |   |   |   |
| Piece | Date | Lot | Tray | Thickness over active area T, mm | Frame thickness F, mm | Inspector |
| 1 | 2026-01-07 | 5518 | T01 | 0.481 | 0.1004 | RJ |
| 2 | 2026-01-07 | 5518 | T01 | 0.479 | 0.0997 | RJ |
| 3 | 2026-01-07 | 5518 | T01 | 0.482 | 0.0998 | RJ |
| 4 | 2026-01-07 | 5518 | T01 | 0.48 | 0.1 | RJ |
| 5 | 2026-01-07 | 5518 | T01 | 0.479 | 0.0986 | RJ |
| 6 | 2026-01-07 | 5518 | T02 | 0.479 | 0.101 | RJ |
| 7 | 2026-01-07 | 5518 | T02 | 0.483 | 0.0982 | RJ |
| 8 | 2026-01-07 | 5518 | T02 | 0.477 | 0.1006 | RJ |
| 9 | 2026-01-07 | 5518 | T02 | 0.478 | 0.1002 | RJ |
| 10 | 2026-01-07 | 5518 | T02 | 0.48 | 0.1008 | RJ |
| 11 | 2026-01-07 | 5518 | T03 | 0.483 | 0.0987 | RJ |
| 12 | 2026-01-07 | 5518 | T03 | 0.478 | 0.1001 | RJ |
| 13 | 2026-01-07 | 5518 | T03 | 0.48 | 0.1003 | RJ |
| 14 | 2026-01-07 | 5518 | T03 | 0.479 | 0.103 | RJ |
| 15 | 2026-01-07 | 5518 | T03 | 0.479 | 0.0994 | RJ |
| 16 | 2026-01-07 | 5518 | T04 | 0.482 | 0.1003 | RJ |
| 17 | 2026-01-07 | 5518 | T04 | 0.48 | 0.1 | RJ |
| 18 | 2026-01-07 | 5518 | T04 | 0.482 | 0.0991 | RJ |
| 19 | 2026-01-07 | 5518 | T04 | 0.48 | 0.0993 | RJ |
| 20 | 2026-01-07 | 5518 | T04 | 0.479 | 0.0985 | RJ |
| 21 | 2026-01-07 | 5518 | T05 | 0.478 | 0.1008 | RJ |
| 22 | 2026-01-07 | 5518 | T05 | 0.48 | 0.1 | RJ |
| 23 | 2026-01-07 | 5518 | T05 | 0.482 | 0.1004 | RJ |
| 24 | 2026-01-07 | 5518 | T05 | 0.479 | 0.0994 | RJ |
| 25 | 2026-01-07 | 5518 | T05 | 0.479 | 0.1006 | RJ |
| 26 | 2026-01-07 | 5518 | T06 | 0.481 | 0.0997 | RJ |
| 27 | 2026-01-07 | 5518 | T06 | 0.478 | 0.101 | RJ |
| 28 | 2026-01-07 | 5518 | T06 | 0.476 | 0.099 | RJ |
| 29 | 2026-01-07 | 5518 | T06 | 0.48 | 0.1003 | RJ |
| 30 | 2026-01-07 | 5518 | T06 | 0.482 | 0.1003 | RJ |
| 31 | 2026-01-07 | 5518 | T07 | 0.477 | 0.1006 | RJ |
| 32 | 2026-01-07 | 5518 | T07 | 0.477 | 0.1004 | RJ |
| 33 | 2026-01-07 | 5518 | T07 | 0.48 | 0.0994 | RJ |
| 34 | 2026-01-07 | 5518 | T07 | 0.479 | 0.0991 | RJ |
| 35 | 2026-01-07 | 5518 | T07 | 0.483 | 0.1013 | RJ |
| 36 | 2026-01-07 | 5518 | T08 | 0.482 | 0.0991 | RJ |
| 37 | 2026-01-07 | 5518 | T08 | 0.478 | 0.0986 | RJ |
| 38 | 2026-01-07 | 5518 | T08 | 0.481 | 0.1021 | RJ |
| 39 | 2026-01-07 | 5518 | T08 | 0.484 | 0.0987 | RJ |
| 40 | 2026-01-07 | 5518 | T08 | 0.476 | 0.0989 | RJ |
| 41 | 2026-01-07 | 5518 | T09 | 0.484 | 0.0996 | RJ |
| 42 | 2026-01-07 | 5518 | T09 | 0.483 | 0.1005 | RJ |
| 43 | 2026-01-07 | 5518 | T09 | 0.478 | 0.0988 | RJ |
| 44 | 2026-01-07 | 5518 | T09 | 0.483 | 0.1005 | RJ |
| 45 | 2026-01-07 | 5518 | T09 | 0.48 | 0.1019 | RJ |
| 46 | 2026-01-07 | 5518 | T10 | 0.479 | 0.0997 | RJ |
| 47 | 2026-01-07 | 5518 | T10 | 0.477 | 0.0992 | RJ |
| 48 | 2026-01-07 | 5518 | T10 | 0.48 | 0.1004 | RJ |
| 49 | 2026-01-07 | 5518 | T10 | 0.48 | 0.1015 | RJ |
| 50 | 2026-01-07 | 5518 | T10 | 0.481 | 0.1003 | RJ |
| 51 | 2026-01-08 | 5524 | T01 | 0.512 | 0.1002 | RJ |
| 52 | 2026-01-08 | 5524 | T01 | 0.508 | 0.1001 | RJ |
| 53 | 2026-01-08 | 5524 | T01 | 0.51 | 0.0991 | RJ |
| 54 | 2026-01-08 | 5524 | T01 | 0.51 | 0.0994 | RJ |
| 55 | 2026-01-08 | 5524 | T01 | 0.509 | 0.1015 | RJ |
| 56 | 2026-01-08 | 5524 | T02 | 0.511 | 0.0979 | RJ |
| 57 | 2026-01-08 | 5524 | T02 | 0.51 | 0.0987 | RJ |

… (43 more rows in the original file)

## NCR-26-014.docx

[Open the file](inputs/NCR-26-014.docx) · Word document, 37 KB

Bay de Noc Signal & Power Company

#### Nonconformance Report NCR-26-014

| Raised by | Tamika Watkins, Quality Manager     | Date   | 4 February 2026           |
|-----------|-------------------------------------|--------|---------------------------|
| Product   | SM-60 Rev D pilot build, 12 modules | Status | Open, awaiting PRA-26-004 |

##### Nonconformance

Two of the twelve pilot modules exceeded the TP-118 limit of 0.40 kPa pressure decay in 20 minutes: serial SM60D-0104 at 0.59 kPa and serial SM60D-0105 at 0.63 kPa. Both were tested on 28 January.

##### Investigation

Fittings and test leads were checked with leak fluid and were tight. The station passed its daily master check on 26, 27 and 28 January. Plates, MEAs and clamp loads on both modules are within drawing limits.

The modules have different plate cavities and different MEA lots. What they have in common is GSK-2210 lot 2547:

| **Gasket lot** | **Mean bead height, mm** | **Modules tested** | **Modules over limit** |
|----------------|--------------------------|--------------------|------------------------|
| 2547           | 0.830                    | 5                  | 2                      |
| 2551           | 0.781                    | 5                  | 0                      |
| 2603           | 0.802                    | 2                  | 0                      |

Lot 2547 has the tallest bead of the three lots. The likely cause is that the tall bead is overcompressed and folds at the corners of the groove when the stack is pressed. No module with lot 2551 or lot 2603 exceeded the limit.

##### Recommended disposition

1.  Quarantine lot 2547, 890 pieces on hand.

2.  Build production modules with lots 2551 and 2603.

3.  Reject serials 0104 and 0105. Accept the other ten pilot modules for sale.

Final disposition is for the Production Release Engineer.

## PRA-26-004\_form.docx

[Open the file](inputs/PRA-26-004_form.docx) · Word document, 37 KB

Bay de Noc Signal & Power Company, Gladstone, Michigan

#### Production Release Authorization

| PRA number     | PRA-26-004                | ECO                         | ECO-25-118     |
|----------------|---------------------------|-----------------------------|----------------|
| Assembly       | SM-60 stack module, Rev D | Procedure                   | QP-07-14 Rev F |
| Effective date |                           | Production Release Engineer |                |

##### 1 Decision in brief

##### 2 Item decisions

| **Item** | **Part number and revision** | **Class** | **Limits** | **Basis** |
|----------|------------------------------|-----------|------------|-----------|
| 1        | BPP-2100 Rev D               |           |            |           |
| 2        | GSK-2210 Rev C               |           |            |           |
| 3        | MEA-2300 Rev C               |           |            |           |
| 4        | CMP-2410 Rev B               |           |            |           |
| 5        | SOV-3105-2                   |           |            |           |
| 6        | MNF-2520 Rev B               |           |            |           |
| 7        | CCP-2610 Rev B               |           |            |           |

##### 3 Assembly decision, SM-60 Rev D

| **Class** | **Permitted configurations and quantities** | **What ends the limit** |
|-----------|---------------------------------------------|-------------------------|
|           |                                             |                         |

##### 4 Pilot assemblies

| **Serial** | **Disposition** | **Work before shipment** | **Basis** |
|------------|-----------------|--------------------------|-----------|
| SM60D-0101 |                 |                          |           |
| SM60D-0102 |                 |                          |           |
| SM60D-0103 |                 |                          |           |
| SM60D-0104 |                 |                          |           |
| SM60D-0105 |                 |                          |           |
| SM60D-0106 |                 |                          |           |
| SM60D-0107 |                 |                          |           |
| SM60D-0108 |                 |                          |           |
| SM60D-0109 |                 |                          |           |
| SM60D-0110 |                 |                          |           |
| SM60D-0111 |                 |                          |           |
| SM60D-0112 |                 |                          |           |

##### 5 Open NCRs

| **NCR** | **Final disposition and reason** |
|---------|----------------------------------|
|         |                                  |

##### 6 Holds and follow-up actions

| **Subject** | **Action or evidence required** | **Owner** | **Due** |
|-------------|---------------------------------|-----------|---------|
|             |                                 |           |         |
|             |                                 |           |         |
|             |                                 |           |         |
|             |                                 |           |         |

##### 7 Delivery position

##### 8 Signature

| Production Release Engineer |     |
|-----------------------------|-----|
| Date                        |     |

Form PRA, Rev F. Rows may be added. Attach calculations.

## Pilot\_Build\_and\_EOL\_SM-60D.xlsx

[Open the file](inputs/Pilot_Build_and_EOL_SM-60D.xlsx) · Excel workbook, 9 KB

**Sheet: Travelers**

| SM-60 Rev D pilot build, as-built configuration |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From travelers WO-26-0031 to 0042. Production supervisor: Luis Owens. All serials 60 cells. |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Built | Plate lot | Plate cavity | Gasket lot | MEA lot | Compression pack | Shut-off valve | Manifold | Collectors | Clamp load, kN | Traveler |
| SM60D-0101 | 2026-01-14 | P-2601 | 1 | 2547 | 5518 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.3 | Complete |
| SM60D-0102 | 2026-01-14 | P-2601 | 1 | 2551 | 5518 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.1 | Complete |
| SM60D-0103 | 2026-01-15 | P-2601 | 2 | 2551 | 5524 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.4 | Complete |
| SM60D-0104 | 2026-01-15 | P-2601 | 2 | 2547 | 5524 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.7 | Complete |
| SM60D-0105 | 2026-01-16 | P-2601 | 1 | 2547 | 5518 | Rev A | SOV-3105-2 | Rev B | Rev B | 34.2 | Complete |
| SM60D-0106 | 2026-01-16 | P-2601 | 2 | 2551 | 5524 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.8 | Complete |
| SM60D-0107 | 2026-01-19 | P-2601 | 2 | 2551 | 5518 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.9 | Complete |
| SM60D-0108 | 2026-01-19 | P-2601 | 1 | 2547 | 5524 | Rev A | SOV-3105-1 | Rev B | Rev B | 34.1 | Complete |
| SM60D-0109 | 2026-01-20 | P-2601 | 2 | 2547 | 5518 | Rev B | SOV-3105-2 | Rev B | Rev B | 34.8 | Complete |
| SM60D-0110 | 2026-01-21 | P-2601 | 1 | 2603 | 5518 | Rev B | SOV-3105-2 | Rev B | Rev B | 34.4 | Complete |
| SM60D-0111 | 2026-01-22 | P-2601 | 2 | 2603 | 5524 | Rev B | SOV-3105-2 | Rev B | Rev B | 34.2 | Complete |
| SM60D-0112 | 2026-01-22 | P-2601 | 1 | 2551 | 5518 | Rev B | SOV-3105-2 | Rev B | Rev B | 34.5 | Complete |

**Sheet: End of line**

| End-of-line results, pilot build |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tested by Dana Stephens, Test Laboratory, 26 to 30 January 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Leakage test start | Station | Pressure decay, kPa (TP-118) | Leakage | HFR at 140 A, mΩ·cm² | Stack voltage at 140 A, V | Lowest cell at 140 A, V | H2 crossover, mA/cm² | Insulation, MΩ | Overall | Reference |
| SM60D-0101 | 2026-01-26 14:10 | Bay 3 | 0.12 | PASS | 60.7 | 40 | 0.649 | 1.49 | &gt; 10 | PASS |   |
| SM60D-0102 | 2026-01-26 15:05 | Bay 3 | 0.24 | PASS | 61.1 | 40 | 0.648 | 1.38 | &gt; 10 | PASS |   |
| SM60D-0103 | 2026-01-27 10:25 | Bay 3 | 0.21 | PASS | 64 | 39.8 | 0.646 | 1.39 | &gt; 10 | PASS |   |
| SM60D-0104 | 2026-01-28 06:35 | Bay 3 | 0.59 | FAIL | 63.7 | 39.7 | 0.643 | 1.52 | &gt; 10 | FAIL | NCR-26-014 |
| SM60D-0105 | 2026-01-28 07:20 | Bay 3 | 0.63 | FAIL | 60.8 | 40 | 0.65 | 1.29 | &gt; 10 | FAIL | NCR-26-014 |
| SM60D-0106 | 2026-01-28 10:40 | Bay 3 | 0.17 | PASS | 62.9 | 39.7 | 0.645 | 1.46 | &gt; 10 | PASS |   |
| SM60D-0107 | 2026-01-28 11:30 | Bay 3 | 0.22 | PASS | 71.6 | 39.1 | 0.626 | 1.33 | &gt; 10 | PASS |   |
| SM60D-0108 | 2026-01-28 14:45 | Bay 3 | 0.08 | PASS | 59.7 | 38.8 | 0.609 | 1.33 | &gt; 10 | PASS |   |
| SM60D-0109 | 2026-01-29 15:20 | Bay 3 | 0.28 | PASS | 71.6 | 39.2 | 0.627 | 1.34 | &gt; 10 | PASS |   |
| SM60D-0110 | 2026-01-29 12:55 | Bay 3 | -0.13 | PASS | 60.7 | 40 | 0.648 | 1.41 | &gt; 10 | PASS |   |
| SM60D-0111 | 2026-01-30 13:40 | Bay 3 | 0.03 | PASS | 62.9 | 39.9 | 0.644 | 1.33 | &gt; 10 | PASS |   |
| SM60D-0112 | 2026-01-30 15:10 | Bay 3 | 0.35 | PASS | 62.2 | 40.1 | 0.648 | 1.28 | &gt; 10 | PASS |   |

**Sheet: Tests and limits**

| End-of-line tests and limits, SM-60 |   |   |
|---|---|---|
| Test | Method | Limit |
| TP-118 External leakage | Connect all ports to dry nitrogen. Charge to 100 kPa gauge, settle 10 minutes, isolate. Log pressure and gas temperature for 20 minutes. | Decay over 20 minutes, start pressure less end pressure: 0.40 kPa maximum |
| TP-119 Performance | 65 °C, H2 / air stoichiometry 1.5 / 2.0, 140 A for 30 minutes | Stack voltage 38.4 V minimum; lowest cell 0.600 V minimum; HFR 75 mΩ·cm² maximum |
| TP-120 Crossover | H2 / N2, 80 °C | 2.5 mA/cm² maximum |
| TP-121 Insulation | 500 V DC, collectors to tie rods, dry | 1 MΩ minimum |

## QP-07-14\_RevF\_Production\_Release.pdf

[Open the file](inputs/QP-07-14_RevF_Production_Release.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
QP-07-14 Rev F  |  Bay de Noc Signal & Power Company, Gladstone, Michigan
Page 1
Bay de Noc Signal & Power Company
QP-07-14   Release of Parts and Assemblies to Production
Revision
F
Effective
14 April 2025
Owner
Director of Engineering
Supersedes
Rev E, 3 October 2022
1   Purpose
This procedure governs the decision that allows a new or changed part, component or assembly to be kitted, built
and shipped as saleable product. The decision is recorded on form PRA and becomes effective when the
Production Release Engineer signs it. No part number at a new revision may be issued from stores to a saleable
work order before that.
2   Responsibilities
Production Release Engineer. Examines the evidence, decides the release class for each item, and sets the limits
that go with it. The decision is the engineer's own; a supplier statement, a laboratory remark or a program date is an
input to it and not a substitute for it.
Quality. Supplies inspection data, raises nonconformance reports (NCRs) and recommends containment. The PRA
records the final disposition of any open NCR that bears on an item being released.
Production. Kits and builds only what the PRA allows. The PRA must therefore state its limits in terms that can be
read off a part, a label or a stores record.
Program Management. Advises customers of quantities and dates after the PRA is signed.
3   Release classes
Class
Meaning
Limits to be stated
FULL
May be used in any saleable build of the parent assembly
without restriction.
None.
LIMITED
May be used only within stated limits. Used when the item is
sound but the evidence, or its fit with other items, supports only
part of the intended use.
Lots, cavities, serial numbers, quantity, product
suffix, pairing with other lots, and what ends the
limit.
HOLD
Not to be kitted. Material is moved to the hold cage.
Reason, and the evidence or change that would lift
the hold.
An assembly takes a class of its own. It cannot be FULL while any item in it is LIMITED.
4   Evidence
4.1   Each item must have: conformance to the released drawing; certificates for material and process; capability of
1.33 or better on each critical characteristic, taken separately for each mold cavity or other process stream; and
completion of the DVP&R tests that apply to it.
4.2   Interface characteristics that depend on more than one part (for the SM-60 these are in ICD-2001) are
assessed for the parts as they will be built together, not part by part.
4.3   Read-across. A DVP&R result obtained on one build may be used for a different build only where the materials
and processes are the same and every ICD characteristic of the new build is inside its limits.
4.4   An item in the hydrogen pressure boundary, or one that isolates hydrogen, is safety-critical. It may not be given
LIMITED release to make up for missing evidence.
4.5   A minor dimensional departure that does not affect fit, function, safety or interchangeability may be accepted
"use as is" on the PRA with the reason stated.

--- page 2 of 2 ---
QP-07-14 Rev F  |  Bay de Noc Signal & Power Company, Gladstone, Michigan
Page 2
5   Earlier revisions
An earlier released revision stays released until the ECO makes the new one mandatory. Where the ECO states
that old and new are interchangeable, the earlier revision may be kitted in place of the new one, and the PRA
names it.
6   Pilot assemblies
6.1   A pilot assembly may be transferred to saleable stock by serial number on the PRA if its as-built configuration
is one the PRA allows and it meets the end-of-line limits. If a part fitted to it is not released and can be exchanged
without opening the stack, the exchange may be made first and the external leakage test repeated.
6.2   Pilot assemblies that do not qualify are torn down or kept as engineering units. They are not sold.
7   Records
The signed PRA, the supporting calculations and the build instruction issued to Production are filed together under
the ECO number and kept for the life of the product plus ten years.
Approved: Debra Whitfield, Director of Engineering  |  Tamika Watkins, Quality Manager
```

## Stores\_Stock\_2026-02-13.xlsx

[Open the file](inputs/Stores_Stock_2026-02-13.xlsx) · Excel workbook, 6 KB

**Sheet: On hand**

| Stores stock report, SM-60 Rev D parts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Count of 13 February 2026, Maria Bishop, Supply Chain. Pilot and engineering issues already deducted. Nothing reserved to other orders. Lead times run from date of order. |   |   |   |   |   |   |   |
| Part number | Rev | Lot or make | Identity | On hand | Location | Replenishment lead time | Note |
| BPP-2100 | D | P-2601 | Cavity 1 | 1130 | A-14-2 | 8 weeks | New press run, both cavities, 1,000 each minimum |
| BPP-2100 | D | P-2601 | Cavity 2 | 1262 | A-14-3 | 8 weeks |   |
| GSK-2210 | C | 2547 | E60P | 890 | B-03-1 | Ships 24 April | See supplier letter 22 January |
| GSK-2210 | C | 2551 | E60P | 765 | B-03-2 | Ships 24 April |   |
| GSK-2210 | C | 2603 | E60S | 2500 | B-03-4 | 2 weeks |   |
| MEA-2300 | C | 5518 | GDL roll G-4410 | 1375 | Dry 2 | 11 weeks |   |
| MEA-2300 | C | 5524 | GDL roll G-4417 | 690 | Dry 2 | 11 weeks |   |
| CMP-2410 | A | 771-04 | Phosphate and oil | 27 | C-08-1 | 4 weeks | Remains on the approved list |
| CMP-2410 | B | 88213 | Zinc | 56 | C-08-2 | 6 weeks |   |
| SOV-3105-1 |   | Halvorsen HX-12 |   | 29 | C-11-5 | 3 weeks | Remains on the approved list |
| SOV-3105-2 |   | Tri-Lakes TF-220 |   | 55 | C-11-6 | 3 weeks |   |
| MNF-2520 | B | 5521 |   | 44 | D-02-1 | 5 weeks |   |
| CCP-2610 | B | 26-1140 | Pairs | 78 | D-02-4 | 4 weeks |   |

## Supplier\_documents\_ECO-25-118.pdf

[Open the file](inputs/Supplier_documents_ECO-25-118.pdf) · PDF, 170 KB

```
--- page 1 of 11 ---
ECO-25-118 supplier documents
Page 1
Bay de Noc Signal & Power Company
Supplier documents received with ECO-25-118
Collected by Maria Bishop, Supply Chain, 30 January 2026
Page
Item
Supplier
Document
2
1 BPP-2100 Rev D
Menominee Range Composites, Iron Mountain,
MI
Certificate and capability report
MRC-26-0047
3 to 5
2 GSK-2210 Rev C
Fox Valley Elastomer Products, Appleton, WI
Lot certificates 2547, 2551, 2603
6
2 GSK-2210 Rev C
Fox Valley Elastomer Products
Letter of 22 January 2026
7
3 MEA-2300 Rev C
Northfield Electrochemical, Rochester, NY
Certificate of analysis, lots 5518 and
5524
8
4 CMP-2410 Rev B
Wolf River Spring & Fastener, Shawano, WI
Certificate 88213
9
5 SOV-3105-2
Tri-Lakes Fluid Control, Madison, WI
Data sheet TF-220 and shipment
certificate
10
6 MNF-2520 Rev B
Escanaba River Plastics, Escanaba, MI
First article report FA-0619
11
7 CCP-2610 Rev B
Northfield Plating, Green Bay, WI
Certificate 26-1140

--- page 2 of 11 ---
ECO-25-118 supplier documents
Page 2
Menominee Range Composites
Certificate of Conformance and Capability Report   MRC-26-0047
Part BPP-2100 Rev D, lot P-2601. Tool T-381, two cavities. 3,180 pieces shipped 12 January 2026. Material: BMC
graphite/vinyl ester, batch 5-1187. Post-cure 4 h at 160 °C.
Dimensional capability, 50 pieces per cavity, laser profilometer
Characteristic
Limits, mm
Cavity
Mean
Std dev
Capability
Groove depth G
0.580 to 0.660
1
0.602
0.0040
1.83
Groove depth G
0.580 to 0.660
2
0.637
0.0041
1.87
Recess depth R
0.1340 to 0.1640
1
0.1400
0.0012
1.67
Recess depth R
0.1340 to 0.1640
2
0.1580
0.0012
1.67
Material properties, batch 5-1187
Property
Requirement
Result
Area-specific resistance, 1.4 MPa
≤ 15 mΩ·cm²
11.8
Flexural strength
≥ 40 MPa
46
Hydrogen permeation, 80 °C
≤ 2 × 10−6 cm³/(cm²·s)
4 × 10−7
Flatness, as bonded
≤ 0.10 mm
0.06 maximum
Glass transition
≥ 150 °C
172 °C
Extractables, 80 °C water, 168 h
Report
Conductivity rise 1.1 µS/cm
All pieces are within drawing limits. The two cavities run as separate streams and each is reported on its own.
Both are stable since the tool trial in October 2025.
Bruce Dean, Process Engineering Manager    12 January 2026

--- page 3 of 11 ---
ECO-25-118 supplier documents
Page 3
FOX VALLEY ELASTOMER PRODUCTS
Certificate of Analysis    Lot 2547
Part
GSK-2210 Rev C
Quantity
1,210 pieces
Compound
E60P
Pressed
5 to 7 November 2025, post-cured 4 h at 150
°C
Test
Method
Requirement
Result
Hardness
ASTM D2240
60 ± 5 Shore A
61
Tensile strength
ASTM D412
≥ 10 MPa
11.8 MPa
Elongation at break
ASTM D412
≥ 200 %
240 %
Compression set, 22 h at 100 °C
ASTM D395 B
≤ 25 %
11 %
Low temperature, TR10
ASTM D1329
≤ −40 °C
−46 °C
Heat aging, 70 h at 100 °C, hardness change
ASTM D573
±10 points
+2
Line callout
ASTM D2000
M3BA 610
Meets
Bead free height, 50 pieces: mean 0.830 mm, standard deviation 0.0060 mm, limits 0.740 to 0.860 mm, capability 1.66.
Formulation disclosure (parts per hundred rubber)
Ingredient
phr
EPDM, ENB type, high ethylene
100
Carbon black N550
52
Paraffinic oil
4
Dicumyl peroxide, 40 % on carrier
6.5
Triallyl cyanurate co-agent
1.5
Antioxidant TMQ
0.5
Visual: no flash over 0.08 mm, no voids. Packed in sealed polyethylene bags of 50, cure date on label.
Malia Baker, Applications Engineer

--- page 4 of 11 ---
ECO-25-118 supplier documents
Page 4
FOX VALLEY ELASTOMER PRODUCTS
Certificate of Analysis    Lot 2551
Part
GSK-2210 Rev C
Quantity
1,085 pieces
Compound
E60P
Pressed
1 and 2 December 2025, post-cured 4 h at 150
°C
Test
Method
Requirement
Result
Hardness
ASTM D2240
60 ± 5 Shore A
60
Tensile strength
ASTM D412
≥ 10 MPa
11.6 MPa
Elongation at break
ASTM D412
≥ 200 %
245 %
Compression set, 22 h at 100 °C
ASTM D395 B
≤ 25 %
12 %
Low temperature, TR10
ASTM D1329
≤ −40 °C
−46 °C
Heat aging, 70 h at 100 °C, hardness change
ASTM D573
±10 points
+2
Line callout
ASTM D2000
M3BA 610
Meets
Bead free height, 50 pieces: mean 0.781 mm, standard deviation 0.0060 mm, limits 0.740 to 0.860 mm, capability 2.27.
Formulation disclosure (parts per hundred rubber)
Ingredient
phr
EPDM, ENB type, high ethylene
100
Carbon black N550
52
Paraffinic oil
4
Dicumyl peroxide, 40 % on carrier
6.5
Triallyl cyanurate co-agent
1.5
Antioxidant TMQ
0.5
Visual: no flash over 0.08 mm, no voids. Packed in sealed polyethylene bags of 50, cure date on label.
Malia Baker, Applications Engineer

--- page 5 of 11 ---
ECO-25-118 supplier documents
Page 5
FOX VALLEY ELASTOMER PRODUCTS
Certificate of Analysis    Lot 2603
Part
GSK-2210 Rev C
Quantity
2,634 pieces
Compound
E60S
Pressed
9 and 10 January 2026
Test
Method
Requirement
Result
Hardness
ASTM D2240
60 ± 5 Shore A
60
Tensile strength
ASTM D412
≥ 10 MPa
12.9 MPa
Elongation at break
ASTM D412
≥ 200 %
310 %
Compression set, 22 h at 100 °C
ASTM D395 B
≤ 25 %
22 %
Low temperature, TR10
ASTM D1329
≤ −40 °C
−45 °C
Heat aging, 70 h at 100 °C, hardness change
ASTM D573
±10 points
+6
Line callout
ASTM D2000
M3BA 610
Meets
Bead free height, 50 pieces: mean 0.802 mm, standard deviation 0.0061 mm, limits 0.740 to 0.860 mm, capability 3.17.
Formulation disclosure (parts per hundred rubber)
Ingredient
phr
EPDM, ENB type, high ethylene
100
Carbon black N550
58
Paraffinic oil
10
Zinc oxide
5
Stearic acid
1
Antioxidant TMQ
1
Sulfur
1.5
TMTD
1.0
MBT
0.5
Visual: no flash over 0.08 mm, no voids. Packed in sealed polyethylene bags of 50, cure date on label.
Malia Baker, Applications Engineer

--- page 6 of 11 ---
ECO-25-118 supplier documents
Page 6
FOX VALLEY ELASTOMER PRODUCTS
Appleton, Wisconsin
22 January 2026
Ms. Maria Bishop
Bay de Noc Signal & Power Company
Gladstone, Michigan
GSK-2210 supply for 2026
Dear Ms. Bishop:
Thank you for your letter about volumes. As you know, we have pressed the first two production lots in E60P. The cycle
is long and each lot needs an oven post-cure, so our capacity on that compound is small. For lot 2603 we used E60S. It is
an EPDM of the same hardness, it meets the same ASTM D2000 callout and every line on your drawing, and it has
served our automotive coolant customers for many years. We consider the two compounds equivalent for this part and
propose E60S for all further orders at 22 % less per piece.
Availability is as follows.
Compound
Next shipment
Minimum order
Condition
E60S
Two weeks from order
2,000 pieces
None
E60P
24 April 2026
1,000 pieces
Order in hand by 6 March 2026
The bead height can be set to any target between 0.78 and 0.86 mm by changing the insert shims, and holds within ±0.02
mm inside a lot. Please give us a target with the order; we otherwise aim for anything inside the drawing limits.
Yours sincerely,
Malia Baker
Applications Engineer

--- page 7 of 11 ---
ECO-25-118 supplier documents
Page 7
NORTHFIELD ELECTROCHEMICAL
Certificate of Analysis   MEA-2300 Rev C
Property
Requirement
Lot 5518
Lot 5524
Quantity shipped
1,820
1,010
Assembled
24 Nov to 5 Dec 2025
8 to 16 Dec 2025
Membrane
15 µm reinforced PFSA
Batch R-771
Batch R-771
Platinum, anode / cathode
0.05 / 0.30 mg/cm² ± 10 %
0.051 / 0.30
0.050 / 0.31
GDL grade
NG-25, 5 % PTFE, with MPL
NG-25
NG-25
GDL roll
G-4410
G-4417
GDL free thickness, one layer at 25 kPa
0.220 to 0.250 mm
0.230 mm
0.245 mm
Thickness over active area T
0.465 to 0.525 mm
0.480 mm mean,
capability 2.42
0.510 mm mean,
capability 2.42
Frame thickness F
0.0950 to 0.1050 mm
0.1000 mm mean,
capability 1.67
0.1000 mm mean,
capability 1.66
Hydrogen crossover, 80 °C
≤ 2.5 mA/cm²
1.4
1.5
Electronic short, 0.5 V
≥ 1,000 Ω·cm²
> 4,000
> 4,000
Single-cell voltage, 0.7 A/cm²
≥ 0.650 V
0.668
0.667
Single-cell tests use a fixture shimmed to 20 % GDL compression. Both lots conform.
Quality Assurance, 19 December 2025

--- page 8 of 11 ---
ECO-25-118 supplier documents
Page 8
WOLF RIVER SPRING & FASTENER
CERTIFICATE 88213   CMP-2410 REV B   QTY 60 PACKS   08 JAN 2026
Item
Result
Disc springs, 32 per pack
Heat 7C2210, 51CrV4 (1.8159), DIN EN 16983 group 2
Heat treatment
Oil quench and temper, batch HT-5531
Hardness, 10 pcs
46 to 48 HRC
Tensile, from hardness
1,480 to 1,580 MPa
Tie rods, 8 per pack
M8, ISO 898-1 class 8.8, zinc flake
Disc finish
Electroplated zinc, ASTM B633 Fe/Zn 8, Type III, colorless
Coating thickness, 10 pcs
8 to 11 µm
Salt spray, ASTM B117
96 h, no red rust
Load at working height, 10 packs
33.9 to 35.2 kN (33 to 36)
Free height, 32 discs
In limits
PROCESS ROUTE, DISC SPRINGS, TRAVELER 88213-D
Op
Operation
Record
10
Blank, coin, deburr
OK
20
Austenitize 850 C, oil quench
HT-5531
30
Temper 420 C, 90 min
HT-5531
40
Shot peen
OK
50
Alkaline clean
Line 2
60
Pickle, 15 % HCl, 8 min
Line 2
70
Electroplate zinc, rack, 2.5 A/dm2, 35 min
Line 2
80
Trivalent passivate, rinse
Line 2
90
Air dry 60 C, 10 min
Line 2
100
Preset 3 strokes to flat, inspect
OK
110
Assemble pack, load test, bag
12/30/25 to 01/07/26
WE CERTIFY THAT THE PARTS MEET THE DRAWING. QUALITY DEPT.

--- page 9 of 11 ---
ECO-25-118 supplier documents
Page 9
Tri-Lakes Fluid Control
TF-220 direct-acting solenoid valve    Data sheet 220-DS, issue 7
Compact two-way valve for air, inert gases, natural gas, biogas and hydrogen. Stainless steel body, EPDM seat,
welded armature tube.
Characteristic
Value
Function
2/2 normally closed
Coil
24 V DC ±10 %, 7.5 W, molded, class H
Orifice
4.0 mm, Kv 0.42
Operating pressure
0 to 250 kPa
Seat leakage, hydrogen, 60 kPa
≤ 2 mL/h
Closing time
≤ 25 ms
Ambient
−40 to +60 °C
Wetted metals
316L, 430F armature
Media
Suitable for hydrogen up to 250 kPa
Hazardous locations
CL I, DIV 2, GP C, D; T4. Certificate TL-220-0093
Enclosure
NEMA 4X
Life
5 million cycles
Shipment certificate
Order 41877, SOV-3105-2, quantity 60, serials 220-71140 to 220-71199, shipped 6 January 2026. Each valve: coil
resistance 76 to 79 Ω, seat leakage at 60 kPa hydrogen 0.4 to 1.1 mL/h, shell proof 400 kPa, no leak. Nameplate
text as data sheet.

--- page 10 of 11 ---
ECO-25-118 supplier documents
Page 10
ESCANABA RIVER PLASTICS
First article inspection FA-0619   MNF-2520 Rev B, tool 2140, 5 pieces, 9 January 2026
Balloon
Characteristic
Requirement
Measured, worst of 5
Result
1
Overall length
312.0 ± 0.5 mm
312.6
Out, +0.1
2
Overall width
148.0 ± 0.5
148.2
In
3
Port face flatness
≤ 0.15
0.09
In
4
Port face roughness Ra
≤ 1.6 µm
0.8
In
5
Mounting holes, spacing long
120.0 ± 0.3
120.1
In
6
Mounting holes, spacing short
96.0 ± 0.3
95.9
In
7
Hole diameter
9.0 +0.2/0
9.1
In
8
O-ring groove depth, 6 places
2.60 ± 0.05
2.58 to 2.62
In
9
O-ring groove width, 6 places
4.80 ± 0.10
4.77 to 4.84
In
10
Insert pull-out, M6
≥ 3.0 kN
4.4
In
11
Proof, 300 kPa, 5 min
No leak
No leak
In
12
Burst, 1 piece
≥ 600 kPa
1,150
In
13
Material
PPS, 40 % glass
Batch 5521, certified
In
14
Coolant soak, 80 °C, 1,000 h
Conductivity rise ≤ 3 µS/cm
0.9
In
15
Insulation, 500 V DC, dry
≥ 100 MΩ
> 2,000
In
Balloon 1: length runs across the two plain ends of the molding. All 5 pieces measure 312.5 to 312.6. Shrink
allowance will be corrected at the next tool service. 56 sets delivered from the same setup, including the 12 used for
the pilot build; all measure the same.

--- page 11 of 11 ---
ECO-25-118 supplier documents
Page 11
Northfield Plating
Certificate 26-1140   CCP-2610 Rev B   90 pairs   8 January 2026
Characteristic
Requirement
Result
Base metal
Copper C110, half hard
Mill certificate 40772
Undercoat
Nickel strike
2.1 to 2.6 µm
Gold, XRF, 10 pieces
≥ 1.0 µm
1.2 to 1.4 µm
Porosity, nitric acid vapor
No sites on contact face
None
Contact resistance, 1.4 MPa
≤ 5 mΩ·cm²
2.2
Tab width
32.0 ± 0.2 mm
32.0 to 32.1
Flatness
≤ 0.05 mm
0.03
Tab temperature rise, 150 A
≤ 30 °C
17 °C
Quality Control
```

## TP-118\_leakage\_log\_pilot.csv

[Open the file](inputs/TP-118_leakage_log_pilot.csv) · CSV table, 14 KB

| serial | test\_start | elapsed\_min | pressure\_kPa\_gauge | gas\_temp\_C | barometer\_kPa\_abs | station | operator |
|---|---|---|---|---|---|---|---|
| SM60D-0101 | 2026-01-26 14:10 | 0 | 100.42 | 20.80 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 1 | 100.40 | 20.80 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 2 | 100.42 | 20.81 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 3 | 100.40 | 20.81 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 4 | 100.40 | 20.82 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 5 | 100.39 | 20.82 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 6 | 100.39 | 20.82 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 7 | 100.39 | 20.82 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 8 | 100.38 | 20.83 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 9 | 100.38 | 20.83 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 10 | 100.36 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 11 | 100.37 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 12 | 100.36 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 13 | 100.35 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 14 | 100.35 | 20.83 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 15 | 100.34 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 16 | 100.33 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 17 | 100.32 | 20.85 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 18 | 100.31 | 20.84 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 19 | 100.30 | 20.85 | 99.21 | BAY3 | DS |
| SM60D-0101 | 2026-01-26 14:10 | 20 | 100.30 | 20.85 | 99.21 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 0 | 100.18 | 20.90 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 1 | 100.16 | 20.90 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 2 | 100.15 | 20.88 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 3 | 100.13 | 20.88 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 4 | 100.12 | 20.88 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 5 | 100.11 | 20.86 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 6 | 100.10 | 20.86 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 7 | 100.09 | 20.86 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 8 | 100.06 | 20.85 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 9 | 100.06 | 20.85 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 10 | 100.05 | 20.85 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 11 | 100.04 | 20.84 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 12 | 100.03 | 20.84 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 13 | 100.01 | 20.84 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 14 | 100.00 | 20.83 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 15 | 99.99 | 20.83 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 16 | 99.99 | 20.83 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 17 | 99.97 | 20.83 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 18 | 99.95 | 20.82 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 19 | 99.95 | 20.82 | 99.18 | BAY3 | DS |
| SM60D-0102 | 2026-01-26 15:05 | 20 | 99.94 | 20.82 | 99.18 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 0 | 100.35 | 18.10 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 1 | 100.36 | 18.18 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 2 | 100.37 | 18.26 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 3 | 100.38 | 18.33 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 4 | 100.39 | 18.41 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 5 | 100.39 | 18.46 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 6 | 100.39 | 18.53 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 7 | 100.39 | 18.58 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 8 | 100.38 | 18.63 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 9 | 100.36 | 18.68 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 10 | 100.35 | 18.71 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 11 | 100.33 | 18.76 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 12 | 100.32 | 18.80 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 13 | 100.31 | 18.83 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 14 | 100.28 | 18.87 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 15 | 100.27 | 18.89 | 98.64 | BAY3 | DS |
| SM60D-0103 | 2026-01-27 10:25 | 16 | 100.23 | 18.93 | 98.64 | BAY3 | DS |

… (193 more rows in the original file)
