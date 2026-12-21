# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-07\_hydraulic\_schematics.pdf

[Open the file](inputs/DS-07_hydraulic_schematics.pdf) · PDF, 4 KB

```
DS-07 Issue 3   Shingle Creek Truck Equipment, Inc.
Page 1
Shingle Creek Truck Equipment, Inc.
Drafting Standard DS-07: Hydraulic Schematics
Issue 3, 02/10/2026. Approved A. Sorensen
1. Sheet
•
D size (34 x 22) on SCTE_D_border.dxf, model space, full size, inches. One sheet if it fits.
•
Lettering 5/32 in minimum on the D sheet, because the shop prints these half size on 11 x 17.
•
Fill in the title block. First release is Rev A. Scale is NONE. Leave CHECKED blank for the checker.
•
PDF plots in black.
2. Symbols and layout
•
Symbols to ISO 1219-1. No pictorials and no maker's catalog art.
•
Draw the circuit at rest: engine off, coils de-energized, tank vented, hoist, plow and wing down.
•
Tank and pump at the bottom, valve across the middle, actuators along the top. Valve sections run left to right in
stack order, from the inlet.
•
Show the inside of a valve assembly as well as its outside ports: spools, compensators, reliefs, checks, shuttles and
orifices.
•
Lines run horizontal and vertical. A dot where lines join, no dot where they only cross. Keep crossings down.
•
Local tank symbols are fine for vents and drains, as long as the tank port is labeled.
•
Outline each group that is bolted together or comes off as a unit.
3. Layers and lines
Layer
Use
Linetype
Plot weight
HYD-PRESS
Pressure and work lines
Continuous
0.50 mm
HYD-RETURN
Suction and return lines
Continuous
0.50 mm
HYD-PILOT
Pilot and load sense lines
SC_PILOT (long dash)
0.25 mm
HYD-DRAIN
Case drain and vent lines
SC_DRAIN (short dash)
0.25 mm
HYD-SYMBOL
Component symbols
Continuous
0.35 mm
HYD-ENCL
Assembly outlines: valve, enclosure, plow, spreader
SC_ENCL (dash dot)
0.25 mm
HYD-TAG
Component tags, port IDs, hose numbers
Continuous
0.25 mm
HYD-TEXT
Settings, function names, notes, solenoid chart
Continuous
0.25 mm
BORDER / TITLE
Sheet border and title block
Continuous
0.70 / 0.35 mm
4. Tags and values
•
Every component carries its tag from the build sheet. Every external port carries its port ID.
•
Every hose or tube carries its number and dash size from the hose log, for example H-02 -16.
•
Show settings at the symbol: relief and compensator pressures, LS margin, orifice sizes, filter rating and bypass,
section flow.
•
Show pump and motor displacement, and cylinder bore x stroke (and rod, if double acting).
•
Name the function over each actuator and the direction each work port gives, for example RAISE or LOWER.
•
Coil tags go at the end of the spool they shift.
5. Solenoid chart
On the sheet, one row per coil: coil, function, what the spool connects, what the machine does. Include coils that are
fitted but not wired, and say so.
6. General notes
Keep to what the circuit cannot show by itself, such as electrical interlocks that act on a hydraulic valve. Parts lists and
hose lists are separate documents and do not go on the schematic.
```

## Halverson\_ack\_88213.pdf

[Open the file](inputs/Halverson_ack_88213.pdf) · PDF, 4 KB

```
Halverson Fluid Supply Co.   Ack 88213   PO 26-1107
Page 1
Halverson Fluid Supply Co.
Blaine, MN
ORDER ACKNOWLEDGMENT 88213
Sold to
Shingle Creek Truck Equipment, Inc., Minneapolis, MN
Ack date
05/19/2026
Your PO
26-1107 (S. Woods)
Ship date
06/22/2026
Job ref
WO 4471
Entered by
L. Mejia
Line 1: DV20 sectional directional valve, 8 sections, qty 1
Closed center, load sensing, pre-compensated. 12 VDC proportional coils, manual override lever each section.
Assembled and tested as below. Sections are numbered from the inlet end.
Inlet section
Port / item
Description
P
Pressure in, SAE-16
T
Tank out, SAE-20
G
Gauge port off P gallery, SAE-4
LS
Load sense out, SAE-4
LSG
Load sense test port, common with LS, SAE-4
RV1
Main relief, P to T, set 2,800 psi at 10 gpm
Working sections
Sec
Function
Spool
Coils
Port A
Port B
Flow set,
gpm
Port options
1
HOIST
SA3
Y1A raise / Y1B lower
Work
Plug
25
A: relief 2,000 psi w/ anti-cav
B: none
2
PLOW LIFT
SA3
Y2A raise / Y2B lower
Work
Plug
10
None
3
PLOW ANGLE
C4
Y3A right / Y3B left
Work
Work
10
None
4
WING TOE
F4
Y4A raise / Y4B lower
Work
Work
6
A: none
B: relief 750 psi w/ anti-cav
5
WING HEEL
F4
Y5A raise / Y5B lower
Work
Work
6
A: none
B: relief 750 psi w/ anti-cav
6
SPARE
C4
Y6A / Y6B
Plug
Plug
10
None
7
AUGER
F4
Y7A forward / Y7B reverse
Work
Work
15
None
8
SPINNER
S2
Y8A run
Work
Plug
7
None
Each working section has its own inlet compensator with load check, upstream of the spool, and an LS shuttle that
passes the higher of its own work port pressure and the signal from the next section outboard.
End section
Closed end, no ports. LS bleed orifice OR1, 0.024 in, LS gallery to T gallery.
Spool codes
Code
Type
Coils off
Coil A on
Coil B on
SA3
3-position, single acting
P, A, T blocked
P to A
A to T, P blocked
C4
3-position 4-way, cylinder
P, A, B, T all blocked
P to A, B to T
P to B, A to T
F4
3-position 4-way, motor / float center
P blocked, A and B to T
P to A, B to T
P to B, A to T
S2
2-position, one way motor
P blocked, A to T
P to A, T blocked
no B coil
All spools spring return to the coils-off position and meter in proportion to current. Section LS is vented to T with coils
off. Unused work ports ship with steel SAE plugs fitted.
Line 2: 2 ea. DIN coil caps for section 6, not wired.
Thank you for the order. Please check this ack against your PO within 5 days.
```

## Morrison\_walkaround\_4471.eml

[Open the file](inputs/Morrison_walkaround_4471.eml) · email, 2 KB

```
From: Caleb Morrison <cmorrison@shinglecreektruckequip.com>
To: Anita Sorensen <asorensen@shinglecreektruckequip.com>
Date: Fri, 10 Jul 2026 15:22:08 -0500
Subject: 4471 hyd walkaround

Anita,

Walked 4471 with the hose log this afternoon and it all matches what's on
the truck. Things Nick won't get from the log:

- Enclosure behind the cab has the 8-section valve, the enable valve, the
  return manifold, the gauge and the LS test point. Everything else is
  outside the box.
- Enable valve: power off, the pump's LS line is open to tank and the pump
  sits at standby. Power on (Y9), the valve's LS gets to the pump. Y9 is
  fed from the cab master switch through the low oil float switch, so low
  oil kills everything except standby. There's a momentary override
  button in the cab. That one is all electrical.
- Plow: A on section 3 pushes the left cylinder out and pulls the right
  one in, so the plow casts RIGHT. B is the other way. Cushion valve rides
  on the plow so it's on the far side of the couplers.
- Couplers are only on plow angle and the spreader. Plow lift cylinder
  stays on the truck hitch.
- Wing toe only has a check on the raise side. Heel has both. That is how
  the county wants it.
- Hoist restrictor only slows it coming down.
- Spinner return goes straight to the return manifold, not back through
  the valve. Pump case drain goes to its own port on the tank, not
  through the filter. The LS vent has its own port too.
- Section 6 is a spare for a tarp or tow plow later. Ports are plugged,
  coils are on it but capped, no wires.

Pre-wet and body-up light are electric, leave them off.

Oil goes in Thursday morning. I'd like the sheet taped to the enclosure
door before I pull the first lever.

Caleb
```

## SCTE\_D\_border.dxf

[Open the file](inputs/SCTE_D_border.dxf) · CAD drawing (DXF), 33 KB

```
Drawing with 58 objects on the layers 0, Defpoints, HYD-PRESS, HYD-RETURN, HYD-PILOT, HYD-DRAIN, HYD-SYMBOL, HYD-ENCL, HYD-TAG, HYD-TEXT, BORDER, TITLE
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
REVISIONS
REV
DESCRIPTION
DATE
BY
```

## WO4471\_build\_sheet.xlsx

[Open the file](inputs/WO4471_build_sheet.xlsx) · Excel workbook, 9 KB

**Sheet: Order**

| SHINGLE CREEK TRUCK EQUIPMENT, INC. |   |
|---|---|
| Build sheet  WO 4471 |   |
| Item | Spec |
| Customer | Elm River County Highway Department |
| Customer contact | John Rojas, Fleet Supervisor |
| Customer PO | ERC-26-0318 |
| County unit no. | 214 |
| Salesperson | Raymond Palmer |
| Order date | 04/22/2026 |
| Chassis in | 06/24/2026 |
| First run / oil fill | 07/16/2026 |
| Promised | 08/14/2026 |
| Chassis | MY2027 tandem axle (6x4) conventional, customer supplied. VIN ends 4T1187 |
| Engine | Diesel, 2,100 rpm governed, front crank adapter fitted for pump drive |
| Dump body | 14 ft stainless, front mount telescopic hoist, single acting |
| Front plow | 12 ft reversible, trip edge, power angle, comes off at the hitch |
| Wing | RH, 10 ft, front post toe lift / rear arm heel lift |
| Spreader | Under-tailgate, RH auger + single spinner, comes off in spring |
| Pre-wet | Twin 100 gal tanks, 12 V electric pump (not hydraulic) |
| Lighting | LED per county spec 7.4 |
| Paint | Hitch and wing black, body unpainted |
| Hydraulics | Load sense piston pump, 8-section electric over hydraulic valve w/ manual levers, valves in stainless enclosure behind cab |
| Drawings due w/ order | HYD-01 hydraulic schematic to customer before first run (Dwg No. 4471-HYD-01) |

**Sheet: Hyd equipment**

| WO 4471  Hydraulic equipment as fitted |   |   |   |   |
|---|---|---|---|---|
| C. Morrison, rev 07/09/2026. Valve sections are on the supplier ack, hose runs are on the hose log. |   |   |   |   |
| Tag | Item | Data | Setting | Where |
| T1 | Reservoir, stainless, frame mount, vented | 40 gal. Ports: S (2 in), R (filter head), D1, D2 | — | RH frame rail |
| FB1 | Filler / breather, screened | 10 micron air | — | On T1 |
| LG1 | Sight gauge, level + temp |   | — | On T1 |
| FS1 | Float switch, low oil | Closed at normal level, opens on low. Wired in series w/ Y9 | Opens at 12 gal | On T1 |
| BV1 | Ball valve, suction, full port 2 in | Threaded direct on T1 port S. Handle pinned OPEN | Normally open | On T1 |
| F1 | Return filter, in-tank, w/ bypass + restriction gauge | 10 micron. Outlet drops straight into T1 at port R | Bypass 25 psi | On T1 |
| P1 | Pump, variable disp. axial piston, pressure comp + load sense | 6.0 cu in/rev, CW. Front crank driveshaft. Ports: S, OUT, L (case), X (LS) | Comp 2,500 psi / LS margin 300 psi | Front of engine |
| EV1 | Enable valve, 3-way 2-pos solenoid, spring return | Coil Y9. Ports: 1 = pump X, 2 = tank, 3 = valve LS. De-energized 1-2 open, 3 blocked. Energized 3-1 open, 2 blocked | — | Valve enclosure |
| V1 | Sectional valve, 8 sections, closed center LS | See supplier ack 88213 for sections | Main relief RV1 2,800 psi | Valve enclosure |
| PG1 | Pressure gauge, 2-1/2 in, glycerin | 0-5,000 psi. On V1 port G | — | Valve enclosure |
| TP1 | Test point, LS | On V1 port LSG | — | Valve enclosure |
| RM1 | Return manifold | Ports R1, R2, R3, OUT. R3 plugged | — | Valve enclosure |
| FC1 | One-way restrictor, fixed orifice | At hoist base. Free flow up, restricted down | 0.250 in orifice | On CYL1 |
| CYL1 | Dump hoist, 3-stage telescopic, single acting | 7 in x 140 in stroke. Gravity down | — | Front of dump body |
| CYL2 | Plow lift cyl, single acting, rod end vented | 4 x 10. Extend = raise. Gravity down | — | Plow hitch (truck side) |
| QC1, QC2 | Quick couplers, plow angle, 1/2 in | Both halves valved | — | Plow hitch |
| CV1 | Cushion valve, dual crossover relief | Ports A, B, A1, A2, B1, B2 | 2,700 psi each way | On plow |
| CYL3L | Plow angle cyl, LH, double acting | 3 x 16 x 1-1/2 rod | — | On plow |
| CYL3R | Plow angle cyl, RH, double acting | 3 x 16 x 1-1/2 rod | — | On plow |
| PC4 | Single P.O. check, raise line only | Ports VA, CA, VB, CB. Checks CA, piloted from VB. B side straight thru | 4:1 pilot | RH front wing post |
| CYL4 | Wing toe cyl, double acting | 3 x 30 x 1-1/2 rod. Retract = raise | — | RH front wing post |
| PC5 | Double P.O. check | Ports VA, CA, VB, CB. Checks both sides, cross piloted | 4:1 pilot | On CYL5 |
| CYL5 | Wing heel cyl, double acting | 3 x 20 x 1-1/2 rod. Extend = raise | — | RH rear wing arm |
| QC3, QC4 | Quick couplers, auger, 3/4 in | Both halves valved | — | Rear apron |
| QC5, QC6 | Quick couplers, spinner, 1/2 in | Both halves valved | — | Rear apron |
| HM7 | Auger motor, bi-directional, fixed disp. | 24.0 cu in/rev. Case drain plugged, internal checks | — | On spreader |
| HM8 | Spinner motor, run one way only, fixed disp. | 5.9 cu in/rev. Case drain plugged, internal checks | — | On spreader |

## WO4471\_hose\_log.xlsx

[Open the file](inputs/WO4471_hose_log.xlsx) · Excel workbook, 8 KB

**Sheet: Hose log**

| WO 4471  HOSE LOG   Elm River Co. #214 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Logged by C. Morrison 07/08 - 07/10/2026. Tags are on the hoses. Dash = 1/16 in ID. Lengths are cut length, inches. |   |   |   |   |   |   |   |   |
| Tag | From | Port | To | Port | Dash | Hose | Length | Remark |
| H-01 | BV1 | OUT | P1 | S | -32 | 100R4 | 96 | suction |
| H-02 | P1 | OUT | V1 | P | -16 | 100R12 | 148 | main pressure |
| H-03 | P1 | L | T1 | D1 | -10 | 100R1 | 112 | case drain, own port, not thru filter |
| H-04 | EV1 | 1 | P1 | X | -4 | 100R17 | 150 | LS to pump |
| H-05 | V1 | LS | EV1 | 3 | -4 | 100R17 | 14 |   |
| H-06 | EV1 | 2 | T1 | D2 | -4 | 100R17 | 40 | LS vent |
| H-07 | V1 | T | RM1 | R1 | -20 | 100R1 | 18 |   |
| H-08 | RM1 | OUT | F1 | IN | -24 | 100R4 | 44 | main return |
| H-09 |   |   |   |   |   |   |   | VOID. Was gauge line to cab. Gauge moved to enclosure 6/30 CM |
| H-10 | V1 | 1A | FC1 | V | -12 | 100R17 | 88 | hoist |
| H-11 | V1 | 2A | CYL2 | BASE | -8 | 100R17 | 166 | plow lift |
| H-12 | V1 | 3A | QC1 | truck half | -8 | 100R17 | 172 | angle R |
| H-13 | V1 | 3B | QC2 | truck half | -8 | 100R17 | 172 | angle L |
| H-14 | QC1 | plow half | CV1 | A | -8 | 100R17 | 38 |   |
| H-15 | QC2 | plow half | CV1 | B | -8 | 100R17 | 38 |   |
| H-16 | CV1 | A1 | CYL3L | CAP | -8 | 100R17 | 30 |   |
| H-17 | CV1 | A2 | CYL3R | ROD | -8 | 100R17 | 42 |   |
| H-18 | CV1 | B1 | CYL3R | CAP | -8 | 100R17 | 30 |   |
| H-19 | CV1 | B2 | CYL3L | ROD | -8 | 100R17 | 42 |   |
| H-20 | V1 | 4A | PC4 | VA | -6 | 100R17 | 120 | toe up |
| H-21 | V1 | 4B | PC4 | VB | -6 | 100R17 | 120 | toe dn |
| H-22 | PC4 | CA | CYL4 | ROD | -6 | 100R17 | 26 |   |
| H-23 | PC4 | CB | CYL4 | CAP | -6 | 100R17 | 54 |   |
| H-24 | V1 | 5A | PC5 | VA | -6 | 100R17 | 134 | heel up |
| H-25 | V1 | 5B | PC5 | VB | -6 | 100R17 | 134 | heel dn |
| H-26 | PC5 | CA | CYL5 | CAP | -6 | stl tube | 8 | tube, not hose. Kept the H no. |
| H-27 | PC5 | CB | CYL5 | ROD | -6 | stl tube | 22 | tube, not hose. Kept the H no. |
| H-28 | V1 | 7A | QC3 | truck half | -12 | 100R17 | 190 | auger fwd |
| H-29 | V1 | 7B | QC4 | truck half | -12 | 100R17 | 190 | auger rev |
| H-30 | QC3 | spreader half | HM7 | A | -12 | 100R17 | 36 |   |
| H-31 | QC4 | spreader half | HM7 | B | -12 | 100R17 | 36 |   |
| H-32 | V1 | 8A | QC5 | truck half | -8 | 100R17 | 190 | spinner |
| H-33 | QC5 | spreader half | HM8 | A | -8 | 100R17 | 62 |   |
| H-34 | HM8 | B | QC6 | spreader half | -8 | 100R17 | 62 |   |
| H-35 | QC6 | truck half | RM1 | R2 | -8 | 100R17 | 196 | spinner return, does not go back to V1 |
| Direct mounted, no hose |   |   |   |   |   |   |   |   |
|   | From | Port | To | Port |   |   |   | Remark |
|   | T1 | S | BV1 | IN |   |   |   | 2 in close nipple |
|   | F1 | OUT | T1 | R |   |   |   | in-tank, filter head bolts to T1 |
|   | V1 | G | PG1 | — |   |   |   | gauge threads into port |
|   | V1 | LSG | TP1 | — |   |   |   | test point threads into port |
|   | FC1 | C | CYL1 | BASE |   |   |   | threads into hoist base |
| Plugged ports |   |   |   |   |   |   |   |   |
|   | Item | Port |   |   |   |   |   |   |
|   | V1 | 1B |   |   |   |   |   |   |
|   | V1 | 2B |   |   |   |   |   |   |
|   | V1 | 6A |   |   |   |   |   |   |
|   | V1 | 6B |   |   |   |   |   |   |
|   | V1 | 8B |   |   |   |   |   |   |
|   | RM1 | R3 |   |   |   |   |   |   |
