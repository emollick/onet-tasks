# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26014-GA-01\_rB\_CV-310\_general\_arrangement.pdf

[Open the file](inputs/26014-GA-01_rB_CV-310_general_arrangement.pdf) · PDF, 48 KB

```
ELEVATION, VIEWED FROM RIGHT-HAND SIDE (LOOKING DOWNSTREAM)
Scale 3/8 in = 1 ft 0 in
PACKING ROOM FLOOR  EL 0 ft 0 in
CUSTOMER PLATFORM  EL +6 ft 10 in
ZONE 1: PACKING ROOM
ZONE 2: FREEZER ANTEROOM
STRIP-CURTAIN OPENING
GM-1
DETAIL A
4 ft 0 in
20 ft 0 in ALONG INCLINE
4 ft 0 in
30 in
9 ft 4 1/8 in REF
20°
CONCAVE BEND,
HOLD-DOWN SHOES
(ONE PLACE)
FLOW
PE-1
CYL-1
PX-1
PE-2
CONVEYOR DATA
ITEM
VALUE
Belt
Modular, 18 in wide, flights at 24 in
Belt weight, complete
3.2 lb per ft of belt
Drive sprocket
10 tooth, 2.00 in pitch
Sprocket pitch dia.
6.47 in
Head shaft
1-7/16 in, 3/8 in keyway, 303 SS
Tail shaft
1-7/16 in, 303 SS
Carrying length
4 + 20 + 4 = 28 ft
Carryway / return
UHMW strips / rollers
Carton
20 x 13 x 9 in, long side with flow
CABLE RUNS
TAG
CABLE RUN TO
RUN, ft
PE-1
JB-1, pusher frame
8
PX-1
JB-1, pusher frame
12
ZS-1
JB-1, pusher frame
9
ZS-2
JB-1, pusher frame
11
PE-2 emitter
JB-2, head end
12
PE-2 receiver
JB-2, head end
4
GM-1
CP-310, electrical room
85
NOTES
1. Guards, side rails and strip curtains not shown.
2. Sensor brackets and target flag are shop made.
3. JB-1 and JB-2 are stainless NEMA 4X boxes by
    Fowl River. JB-2 terminals are cold rated.
4. SV-1 mounts inside stainless NEMA 4X box VB-1
    on the pusher frame.
5. Drive VFD-1 and supply PS-1 mount in CP-310.
6. Cartons shown at 24 in centers (belt full).
DETAIL A: HEAD END DRIVE
Looking upstream. Not to scale
PLATFORM EL +6 ft 10 in
10T SPROCKETS
BELT 18 in
MOTOR
BRAKE
TORQUE ARM
GM-1
26-1/2 in
3 in MIN. CLEAR
Gearmotor hollow shaft on 1-7/16 in head shaft, right-hand side.
Motor hangs vertically below the gear unit.
Walkway does not allow a horizontal motor.
DETAIL B: PUSHER STATION, PLAN
Not to scale. Lower level section
BELT 18 in
FLOW
CARTON
52 lb MAX
CYL-1
rear pivot, rod clevis
PUSH PLATE
ON GUIDE RAILS
REJECT ROLLERS
by customer
22 in STROKE
PE-1
REFLECTOR
PE-1: sensor face to reflector 24 in. Wiring on sensor side only.
ZS-1 retracted, ZS-2 extended, clamped on cylinder body.
Cylinder carries no side load.
DETAIL C: PX-1 AT TAIL SHAFT
Not to scale
PX-1
GAP 5.0 ±0.5 mm
TARGET FLAG 1-1/2 in SQ,
304 SS, 2 PLACES
PX-1 fits an 18 mm hole in the shop bracket.
25 mm clear of metal all round the face.
PE-2 AT HEAD END
BELT
E
R
36 in FACE TO FACE
Emitter and receiver on opposite rails, both wired to JB-2.
Beam 4 in above belt, 18 in upstream of head shaft.
FOWL RIVER PROCESS EQUIPMENT, LLC
Mobile, Alabama
CUSTOMER
Bayou Coden Packing Co., Bayou La Batre, AL
TITLE
CV-310 INCLINE CARTON CONVEYOR
DRAWING NO.
26014-GA-01
REV
B
SHEET
1 of 1
DRAWN
W. OBrien
CHECKED
A. Wang
DATE
01/09/2026
SCALE
As noted
JOB
26-014
REVISIONS
A  12/18/2025  Issued for customer review
B  01/09/2026  Motor turned down, head end walkway.
    Belt weight updated to belt maker's figure.
```

## ES-07\_component\_selection\_practice\_r5.pdf

[Open the file](inputs/ES-07_component_selection_practice_r5.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
ES-07 Rev 5  |  Fowl River Process Equipment, LLC  |  Internal use
Page 1
Fowl River Process Equipment, LLC
ES-07 Component selection practice
Rev
Date
By
Change
3
06/2021
D. Kaplan
Added 24 VDC supply rule
4
03/2023
W. OBrien
HD rating required for conveyor drives
5
08/2025
W. OBrien
Brake rule rewritten; cold-zone sensors added
1. General
1.1 Pick the smallest standard size or rating that meets every requirement in the functional spec and this standard. 1.2
Use the supplier quoted for the job. 1.3 Parts must reach our floor by the date in the functional spec. 1.4 Where the
functional spec and this standard differ, the functional spec governs.
2. Belt conveyor drives
2.1 Belt pull for modular plastic belt:
BP = K x [ (w + b) x f1 x (Lh + Li cos a) + w x Li x sin a + b x f2 x L ]
Symbol
Meaning
Value
w
Product load on belt, lb per ft
from job
b
Belt weight, lb per ft of belt, complete with flights
from job
Lh, Li, L
Level carrying length, incline carrying length, total length, ft
from GA
a
Incline angle
from GA
f1
Friction, belt on wet UHMW carryway
0.20
f2
Friction, belt on return rollers
0.10
K
Hold-down allowance: 1.00 straight conveyor, 1.10 one concave bend
from GA
The weight of the belt itself on the incline balances between carry and return side and is left out of the lift term.
2.2 Running torque = BP x sprocket pitch diameter / 2. With a drive ramp of 2 s or more, acceleration torque is ignored.
2.3 Gear unit: rated output torque divided by running torque, and the published service factor at motor nameplate
power, must both be at least the figure below.
Load
Up to 10 h/day
Over 10 h/day
Uniform, starts empty
1.00
1.25
Moderate shock, or restarts loaded
1.25
1.50
Heavy shock
1.50
1.75
2.4 Motor: nameplate hp at least 1.15 x running hp / gear efficiency. Running hp = torque (lb-in) x rpm / 63,025.
2.5 Ratio: choose the one that gives the top belt speed between 55 and 63 Hz.
2.6 No worm gearing on drives running more than 10 h/day.
3. Holding brakes
3.1 Fit a spring-set brake wherever a loaded belt can run back. 3.2 Brake static torque must be at least 2 x the gravity
torque reflected to the motor shaft (ignore friction and gear losses), and at least 100% of motor full-load torque. 3.3
Never feed the brake coil from the drive output.
4. Variable frequency drives
4.1 Use the heavy-duty output current rating for conveyors. It must be at least the motor FLA at the site voltage. 4.2
Follow the manufacturer's limit on motor cable length; add an output reactor beyond it.
5. Pneumatic cylinders
5.1 Size at the regulated pressure in the functional spec. 5.2 For horizontal moves use a speed profile of one third
accelerate, one third steady, one third decelerate:

--- page 2 of 2 ---
ES-07 Rev 5  |  Fowl River Process Equipment, LLC  |  Internal use
Page 2
peak speed v = 1.5 S / t     acceleration a = 4.5 S / t2     (S in inches, t in seconds)
5.3 Load force = friction on the product + (total moving weight x a / 386). Theoretical cylinder force must be at least 2 x
load force. 5.4 Adjustable cushions both ends above 20 in/s peak. Kinetic energy of the total moving weight at peak
speed must be within the cushion capacity. 5.5 Stainless round-line cylinders in washdown areas.
6. Directional valves
6.1 Required Cv, with 10 psi drop through the valve:
Q = 1.5 x A x S x (Pg + 14.7) / 14.7 x 60 / (1728 t)  scfm     Cv = Q / [ 0.978 x sqrt( 10 x (Pg + 4.7) ) ]
A = piston area of the cylinder selected, sq in; S = stroke, in; Pg = regulated pressure, psig; t = extend time, s.
7. Sensors
7.1 PLC inputs on our standard panels are sinking cards: use PNP, 3-wire. 7.2 Photoelectric excess gain at the
installed distance: at least 10 in wet or dusty areas, at least 50 where frost or condensation is expected. 7.3 Use
polarized retroreflective where the target is glossy or film-wrapped. 7.4 Inductive sensors: the largest working gap must
be within 0.81 x Sn x target material factor. 7.5 Sensor and cordset temperature ratings must cover the zone they sit in.
7.6 Cordset length: cable run on the GA plus 2 ft, then the next stock length up.
8. 24 VDC supply
8.1 Add the continuous draw of everything on the supply, including brake coil and valve coil on at the same time. The
total must not exceed 80% of the supply's rated output.
9. Form F-112
9.1 Sizing tab: show each input, the formula or source, and the result, so the numbers can be checked. 9.2 Selection
tab: one row per tag. Give the required value, the rated value of the part picked, and what ruled out the next size down
or the obvious alternate. 9.3 Order List tab: full catalog numbers, accessories on their own lines, net price, lead time
and expected dock date.
```

## F-041\_site\_survey\_26-014.pdf

[Open the file](inputs/F-041_site_survey_26-014.pdf) · PDF, 42 KB

```
Fowl River Process Equipment, LLC
F-041 Site survey record
Item
Record
Job
26-014 Incline carton conveyor CV-310
Customer / site
Bayou Coden Packing Co., Bayou La Batre, AL. Packing room, freezer anteroom
Site contact
Ruben Murphy, maintenance manager
Visited
Tue 01/06/2026, 8:30 to 11:15, by Anthony Wang
Plant hours
Two shifts, 5:00 am to 9:30 pm, 5 days; 6 days in shrimp season
Electrical
Item
Record
Service
208Y/120 V, 3 phase, 4 wire, 60 Hz. No 480 V in the building.
Measured at MDP-2
A-B 207, B-C 206, C-A 208 (compressors running)
Breaker space
MDP-2 spaces 14-16-18 free, 3-pole 20 A
120 V control feed
LP-2 circuit 9, 20 A, free. Measured 119 V.
Control panel location
Electrical room off packing room. Dry, air conditioned, 65 to 80 °F.
Cable run, panel to head drive
85 ft along the planned tray route
Plant network
EtherNet/IP drop available in electrical room, port 11
Compressed air
Item
Record
Header at packing room
95 psi when we arrived. Ruben's logger shows 84 psi lowest in December, about 6:30 am.
Drop for CV-310
3/4 in, ball valve, existing filter-dryer. Dew point per dryer display 38 °F.
Conditions
Item
Record
Packing room (Zone 1)
52 °F at visit. Range per Ruben 40 to 90 °F. Wet floor. Night cleaning crew foams with
chlorinated alkaline cleaner then rinses at 1,000 psi, 140 °F, hand lance. They do hit
everything on the line.
Freezer anteroom (Zone 2)
4 °F at visit with blast freezer door shut. Ruben's chart: low -10 °F, high 40 °F during defrost.
No hoses used. Frost on the door frame and on the old photo-eye when the door cycles.
Wall opening
Existing 36 x 30 in strip-curtain opening between zones, upper part of incline passes through
Cartons
Weighed 10 off the line: 51.1 to 52.0 lb. 20 x 13 x 9 in. Poly-coated, glossy; about a third are
stretch-banded with clear film.
Platform
Customer's platform top at +6 ft 10 in. Walkway is tight at the head end, 31 in to the rail.
Notes: existing metal detector MD-2 stays. It has a dry reject contact, tested OK. A. Wang
```

## F-112\_component\_selection\_blank.xlsx

[Open the file](inputs/F-112_component_selection_blank.xlsx) · Excel workbook, 11 KB

**Sheet: Sizing**

| Fowl River Process Equipment, LLC |   |   |   |   |
|---|---|---|---|---|
| F-112 Component Selection: Sizing |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |
| Job no. |   |   |   |   |
| Customer |   |   |   |   |
| Machine |   |   |   |   |
| Prepared by |   |   |   |   |
| Date |   |   |   |   |
| Quantity | Value | Unit | Formula or method | Source (document, section) |
| A. Conveyor gearmotor |   |   |   |   |
| B. Holding brake |   |   |   |   |
| C. Variable frequency drive |   |   |   |   |
| D. Cylinder |   |   |   |   |
| E. Directional valve |   |   |   |   |
| F. Sensors |   |   |   |   |
| G. 24 VDC supply |   |   |   |   |

**Sheet: Selection**

| Fowl River Process Equipment, LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F-112 Component Selection: Selection |   |   |   |   |   |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |   |   |   |   |   |
| Job no. |   |   |   |   |   |   |   |   |   |
| Customer |   |   |   |   |   |   |   |   |   |
| Machine |   |   |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |   |
| Tag | Function | Spec section | Governing requirement | Required value | Manufacturer | Catalog number | Rated value | Environment OK (zone, IP, temp) | Why this one (next size down or alternate ruled out) |

**Sheet: Order List**

| Fowl River Process Equipment, LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F-112 Component Selection: Order List |   |   |   |   |   |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |   |   |   |   |   |
| Job no. |   |   | Supplier |   |   |   |   |   |   |
| Customer |   |   | Quote no. |   |   |   |   |   |   |
| Machine |   |   | PO date |   |   |   |   |   |   |
| Prepared by |   |   | Needed on floor |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |   |
| Line | Tag | Mfr | Catalog number | Description | Qty | Net each | Extended | Lead, wk | Dock date |
|   |   |   |   |   |   | Total | 0 |   |   |

## FS-26014\_functional\_spec\_rB.docx

[Open the file](inputs/FS-26014_functional_spec_rB.docx) · Word document, 40 KB

FS-26014 Rev B. CV-310 Incline Carton Conveyor with Reject Pusher

| **Item**   | **Detail**                                                                       |
|------------|----------------------------------------------------------------------------------|
| Customer   | Bayou Coden Packing Co., Bayou La Batre, AL. Contact: Ruben Murphy               |
| Builder    | Fowl River Process Equipment, LLC, Mobile, AL. Project manager: Danielle Sanders |
| Written by | Wei OBrien, January 9, 2026                                                      |
| Reference  | 26014-GA-01 Rev B, F-041 site survey of 01/06/2026, ES-07 Rev 5                  |

#### 1. What the machine does

CV-310 takes sealed master cartons of frozen shrimp from the case sealer in the packing room, lifts them 6 ft 10 in through the wall and delivers them level to the palletizing platform in the freezer anteroom. Cartons that the customer's existing metal detector MD-2 flags are pushed off the lower level section onto the customer's reject rollers before they reach the incline.

#### 2. Product and rate

| **Item**   | **Value**                                                                                                              |
|------------|------------------------------------------------------------------------------------------------------------------------|
| Carton     | 20 x 13 x 9 in, 52 lb maximum, glossy poly-coated, some stretch-banded in clear film                                   |
| Rate       | Up to 12 cartons per minute                                                                                            |
| Belt speed | 60 ft/min at top speed, operator adjustable from 20 to 60 ft/min at the HMI                                            |
| Full belt  | Cartons at 24 in centers over the whole 28 ft carrying length. The conveyor must restart from rest with the belt full. |
| Duty       | 16 h/day, moderate shock. Drive ramp 3 s.                                                                              |

#### 3. Environment

| **Zone**           | **Conditions**                                                                | **Exposed electrical parts**                           |
|--------------------|-------------------------------------------------------------------------------|--------------------------------------------------------|
| 1 Packing room     | 40 to 90 °F, wet. Nightly caustic foam and 1,000 psi, 140 °F hand-lance rinse | IP69K, stainless body                                  |
| 2 Freezer anteroom | -10 to 40 °F, frost and condensation. Not hosed down                          | Motor and brake IP66 or better. Sensors IP67 or better |
| Panel CP-310       | Indoors, 65 to 80 °F in the room, 104 °F maximum inside the panel             | IP20                                                   |

Inside VB-1 and the junction boxes IP65 is enough. Any lubricant in gear units or cylinders is to be NSF H1.

#### 4. Utilities at the machine

208 V, 3 phase, 60 Hz for the drive. 120 V, 60 Hz for control power. Compressed air regulated at the machine to 70 psi.

#### 5. Components to select

##### 5.1 GM-1 conveyor gearmotor

Right-angle, hollow bore on the 1-7/16 in head shaft, torque arm, motor below the gear unit as shown on the GA. Must drive the full belt at 60 ft/min and hold a full belt on the incline with power off. Spring-set brake on the motor, 24 VDC coil, released by a relay in CP-310.

##### 5.2 VFD-1 conveyor drive

One drive for GM-1, in CP-310. Speed reference and status over EtherNet/IP. The safety relay drops the drive out through a dual-channel safe torque off input.

##### 5.3 CYL-1 reject pusher cylinder

Pushes one 52 lb carton across the belt. Stroke 22 in. Extend in 0.8 s or less, return in 1.0 s or less. Push plate and moving hardware weigh 6 lb. Use a friction coefficient of 0.45 between carton and wet belt. Rear pivot mount with pivot bracket, rod clevis on the plate.

##### 5.4 SV-1 pusher valve

Extends CYL-1 when energized. CYL-1 must return by itself if the coil loses power or the E-stop drops the 24 VDC output supply. 24 VDC coil. Mounts in VB-1.

##### 5.5 Sensors

| **Tag**    | **Function**                            | **Requirement**                                                                                          |
|------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------|
| PE-1       | Carton at pusher                        | Zone 1. Output on when a carton blocks the beam. Sensor on one side, reflector on the other, 24 in apart |
| PE-2       | Discharge full or jam                   | Zone 2. Through-beam, 36 in face to face, heated lenses on both ends                                     |
| PX-1       | Tail shaft turning (belt slip or break) | Zone 1. Inductive, reads the 304 stainless flag at the gap on the GA. Fits the 18 mm bracket hole        |
| ZS-1, ZS-2 | CYL-1 retracted, CYL-1 extended         | Zone 1. Switches clamped to the cylinder body, solid-state                                               |

Each sensor goes to the order complete with its cordset, and with reflector or clamp where it needs one. Cable runs are on the GA.

##### 5.6 PS-1 24 VDC supply

One supply in CP-310, fed from 120 V, carrying everything at 24 VDC: the parts selected above plus the fixed loads below.

| **Fixed 24 VDC load**           | **Draw, A** |
|---------------------------------|-------------|
| PLC with I/O cards              | 0.55        |
| HMI, 7 in                       | 0.75        |
| Ethernet switch                 | 0.15        |
| Safety relay                    | 0.10        |
| Stack light and horn            | 0.30        |
| Interposing relays, 4 at 0.03 A | 0.12        |
| Total fixed                     | 1.97        |

#### 6. Not part of this selection

Anthony Wang is covering the PLC, HMI, breakers, relays, terminals and enclosures. Filter-regulator, lockout valve, flow controls, tube and fittings come from shop stock. Motor and brake cable comes from shop stock.

#### 7. Dates

| **Event**                       | **Date**                  |
|---------------------------------|---------------------------|
| Purchase order to supplier      | Tuesday, January 20, 2026 |
| All selected parts on our floor | Friday, February 20, 2026 |
| Factory test with customer      | Week of March 9, 2026     |
| Ship                            | Monday, March 16, 2026    |

#### Revision history

| **Rev** | **Date**   | **Change**                                                                                                                                |
|---------|------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| A       | 12/18/2025 | First issue to customer                                                                                                                   |
| B       | 01/09/2026 | Carton weight raised from 50 to 52 lb after site weighing. Zone 2 low changed to -10 °F from customer chart. Heated lenses added to PE-2. |

## Tensaw\_catalog\_excerpts\_TQ-26-0117.pdf

[Open the file](inputs/Tensaw_catalog_excerpts_TQ-26-0117.pdf) · PDF, 72 KB

```
--- page 1 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 1 of 10
TENSAW MOTION & FLUID POWER SUPPLY
Catalog excerpts for job 26-014
Pulled for Fowl River Process Equipment, quote TQ-26-0117. Pages are reset from the manufacturers' current selection
guides; only the series on the quote are included. Ratings are manufacturer ratings. Prices and lead times are on the quote,
not here.
Page
Manufacturer
Series
Product
2
Halvorsen Drives
HB
Helical-bevel gearmotors: ratings
3
Halvorsen Drives
HB
Options, brakes, ordering code
4
Halvorsen Drives
HW
Worm gearmotors
5
Corriveau Drives
CX
AC variable frequency drives
6
Delacroix Fluid Power
SR / AL
Air cylinders
7
Delacroix Fluid Power
VX
Solenoid valves; cylinder switches
8
Norvane Sensing
SS18 / QX30 / LT30
Photoelectric sensors
9
Norvane Sensing
IX
Inductive sensors; cordsets
10
Maddox Power
DP
24 VDC DIN-rail supplies
Ingress ratings used in these excerpts
Rating
Meaning
IP20
Panel mount only
IP55
Dust protected, low-pressure water jets
IP65 / IP66
Dust tight, water jets / powerful water jets
IP67
Dust tight, temporary immersion
IP69K
Dust tight, close-range high-pressure, high-temperature washdown
Inside sales: Arjun Abebe, Mobile branch. Configured items (gearmotors, cylinders) are non-returnable. Please order by full
catalog number.

--- page 2 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 2 of 10
HALVORSEN DRIVES
Series HB helical-bevel gearmotors
Right-angle, hollow or solid output. Gear efficiency 94% at all ratios. Input 1,750 rpm, 60 Hz. 4-pole three-phase motor,
inverter duty, 10:1 constant torque below base speed.
Ratings by motor power
Motor hp
Ratio
Output rpm
Motor output torque,
lb-in
HB2 rated 1,480 lb-in
service factor
HB3 rated 2,650 lb-in
service factor
HB4 rated 4,400 lb-in
service factor
0.75
31.4
55.7
797
1.86
3.32
-
0.75
38.5
45.5
978
1.51
2.71
-
0.75
43.1
40.6
1,094
1.35
2.42
-
0.75
49.2
35.6
1,249
1.18
2.12
3.52
0.75
56.0
31.2
1,422
1.04
1.86
3.09
0.75
62.3
28.1
1,582
0.94
1.68
2.78
1.0
31.4
55.7
1,063
1.39
2.49
-
1.0
38.5
45.5
1,303
1.14
2.03
3.38
1.0
43.1
40.6
1,459
1.01
1.82
3.02
1.0
49.2
35.6
1,666
0.89
1.59
2.64
1.0
56.0
31.2
1,896
-
1.40
2.32
1.0
62.3
28.1
2,109
-
1.26
2.09
1.5
31.4
55.7
1,594
0.93
1.66
2.76
1.5
38.5
45.5
1,955
-
1.36
2.25
1.5
43.1
40.6
2,189
-
1.21
2.01
1.5
49.2
35.6
2,498
-
1.06
1.76
1.5
56.0
31.2
2,844
-
0.93
1.55
1.5
62.3
28.1
3,164
-
0.84
1.39
Service factor = gear unit rated output torque / motor output torque at nameplate power. A dash means the combination is not offered.
Output bore and dimensions
Size
Hollow bores offered (code)
Solid shaft
Shaft CL to motor
end,
motor only, in
Shaft CL to motor
end,
with brake, in
Weight, 1 hp with
brake, lb
HB2
1 (H16), 1-1/8 (H18), 1-1/4 (H20)
1-1/4
15.6
18.9
71
HB3
1-1/4 (H20), 1-3/8 (H22), 1-7/16 (H23)
1-3/8
17.9
21.4
98
HB4
1-1/2 (H24), 1-11/16 (H27), 1-15/16 (H31)
1-3/4
21.8
25.6
164
Motor data
hp
Frame
FLA at 208 V
FLA at 230 V
FLA at 460 V
Full-load torque, lb-ft
0.75
56C
2.6
2.4
1.2
2.25
1.0
143TC
3.3
3.0
1.5
3.0
1.5
145TC
4.9
4.4
2.2
4.5

--- page 3 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 3 of 10
HALVORSEN DRIVES
Series HB options and ordering code
Build the catalog number left to right. Every field is required; use NB where there is no brake.
Ordering code
HB3
-
38.5
-
H22
-
1.5
-
4
-
B07A
-
P
-
A
-
M1
Size
Ratio
Output
hp
Voltage
Brake + coil
Finish
Lube
Position
The number shown is an example of the format only.
Field
Code
Description
Output
Hxx
Hollow keyed bore, shaft mounted. Order torque arm kit separately (TA-HB2, TA-HB3, TA-HB4).
Sxx
Solid shaft, foot mounted
Voltage
2
208-230/460 V, 60 Hz
4
460 V only
5
575 V
Finish
P
Gray epoxy, TEFC motor, IP55
W
White washdown epoxy, TENV motor, stainless hardware, IP66
S
316 stainless housing, TENV motor, IP69K
Lube
A
Mineral EP 220. Ambient +15 to 104 °F
F
Food-grade H1 synthetic 220. Ambient +5 to 104 °F
L
Food-grade H1 low-temperature synthetic 150. Ambient -31 to 104 °F
Position
M1
Motor horizontal
M2
Motor vertical, above gear unit
M4
Motor vertical, below gear unit
Position sets the factory oil fill and vent plug location. Motor, brake and seals are suitable for -31 to 104 °F in all finishes.
Spring-set brakes (power to release)
Code
Static torque, lb-ft
Coil power, W
Current at 24 VDC, A
Motor frames
B02
1.5
22
0.92
56C, 143TC
B04
3.7
30
1.25
56C, 143TC, 145TC
B07
7.4
42
1.75
143TC, 145TC
B15
15.0
50
2.08
145TC
Add the coil code to the brake code: D = 24 VDC, A = 208-230 VAC with rectifier, C = 460 VAC with rectifier. Example: B07A.
When the motor runs from a variable frequency drive, the coil must be fed separately from the motor leads. The brake takes
the same enclosure rating as the motor finish.

--- page 4 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 4 of 10
HALVORSEN DRIVES
Series HW worm gearmotors
Single-reduction right-angle worm. Compact and low cost for light and intermittent duty. Input 1,750 rpm.
Motor hp
Ratio
Output rpm
Efficiency
Motor output torque,
lb-in
HW2 rated 1,390 lb-in
service factor
HW3 rated 2,250 lb-in
service factor
0.75
30
58.3
79%
640
2.17
3.51
0.75
40
43.8
75%
810
1.72
2.78
0.75
50
35.0
71%
959
1.45
2.35
0.75
60
29.2
67%
1,086
1.28
2.07
1.0
30
58.3
79%
854
1.63
2.64
1.0
40
43.8
75%
1,080
1.29
2.08
1.0
50
35.0
71%
1,279
1.09
1.76
1.0
60
29.2
67%
1,448
0.96
1.55
1.5
30
58.3
79%
1,280
1.09
1.76
1.5
40
43.8
75%
1,621
0.86
1.39
1.5
50
35.0
71%
1,918
-
1.17
1.5
60
29.2
67%
2,172
-
1.04
Size
Hollow bores
Finish
Standard lube
HW2
1, 1-1/8, 1-1/4
P or W
Synthetic PAG, +10 to 104 °F
HW3
1-1/4, 1-7/16, 1-1/2
P or W
Synthetic PAG, +10 to 104 °F
Ratings are for up to 10 hours per day. For longer duty use Series HB. Worm units are not self-locking; use a brake where
the load must be held.

--- page 5 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 5 of 10
CORRIVEAU DRIVES
Series CX variable frequency drives
Sensorless vector, 0.1 to 400 Hz, IP20 panel mount. Operating ambient 14 to 122 °F without derating. 24 VDC for control
terminals is generated internally.
Output ratings
Model
Input
ND motor
hp
ND output
A
HD motor
hp
HD output
A
Input A at
HD
Recommended
breaker, A
W x H x D, in
CX21-03
200-240 V 1 ph
1
4.2
3/4
3.0
8.8
15
2.8 x 5.0 x 5.6
CX21-05
200-240 V 1 ph
1-1/2
6.0
1
5.0
12.6
20
4.3 x 5.0 x 5.8
CX23-02
200-240 V 3 ph
1/2
2.4
1/4
1.6
2.4
15
2.8 x 5.0 x 4.6
CX23-03
200-240 V 3 ph
1
4.2
3/4
3.0
4.2
15
2.8 x 5.0 x 5.2
CX23-05
200-240 V 3 ph
1-1/2
6.0
1
5.0
6.7
15
2.8 x 5.0 x 5.8
CX23-08
200-240 V 3 ph
3
9.6
2
8.0
10.4
20
4.3 x 5.0 x 5.8
CX43-02
380-480 V 3 ph
1
2.1
3/4
1.8
2.5
15
4.3 x 5.0 x 5.8
CX43-03
380-480 V 3 ph
2
4.1
1
3.4
4.3
15
4.3 x 5.0 x 6.5
ND normal duty, 120% for 60 s: fans and centrifugal pumps. HD heavy duty, 150% for 60 s: conveyors, hoists, mixers and
other constant-torque loads.
Suffix
Suffix
Control and communications
-M
Modbus RTU, 7 digital inputs, 2 analog inputs. No safety input.
-E
EtherNet/IP and Modbus TCP, dual port, 7 digital inputs, 2 analog inputs, dual-channel safe torque off (STO)
-P
Profinet, dual port, dual-channel STO
Example of format: CX43-03-M.
Motor cable
Up to 150 ft of shielded motor cable without an output reactor on 200-240 V models; up to 100 ft on 380-480 V models.

--- page 6 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 6 of 10
DELACROIX FLUID POWER
Air cylinders: Series SR and Series AL
Double acting, 250 psi rated. Series SR: round body, 304 stainless tube and end caps, 316 stainless rod. Series AL: NFPA
interchange, anodized aluminum tube, carbon steel tie rods.
Series SR: sizes and extend force
Bore
code
Bore, in
Rod, in
Piston area,
sq in
Extend force at
60 psi, lb
at 70 psi
at 80 psi
at 100 psi
Cushion
capacity, ft-lb
Rod thread
106
1-1/16
5/16
0.887
53
62
71
89
4.5
5/16-24
125
1-1/4
7/16
1.227
74
86
98
123
8.0
7/16-20
150
1-1/2
7/16
1.767
106
124
141
177
14.0
7/16-20
200
2
5/8
3.142
188
220
251
314
27.0
1/2-20
250
2-1/2
5/8
4.909
295
344
393
491
44.0
1/2-20
Forces are theoretical. Cushion capacity is the kinetic energy the adjustable air cushion absorbs at either end. Maximum stroke 32 in on all bores;
strokes in whole-inch steps.
Ordering code, Series SR
SR
250
-
0800
-
F
N
N
S
Series
Bore code
Stroke, in x 100
Mount
Piston
Cushion
Seals
Field
Code
Description
Mount
P
Rear pivot (bronze bushed eye)
F
Front nose mount, threaded
D
Double end mount
Piston
M
Magnetic piston for position switches
N
Non-magnetic
Cushion
C
Adjustable air cushion, both ends
N
Rubber bumpers (piston speed up to 20 in/s)
Seals
S
Standard nitrile, mineral grease
W
Washdown: polyurethane rod wiper, H1 food-grade grease, 0 to 160 °F
Accessories for P mount: pivot bracket with pin PB-106, PB-125, PB-150, PB-200, PB-250 (stainless). Rod clevis with pin,
stainless: RC-31 (5/16-24), RC-43 (7/16-20), RC-50 (1/2-20).
Series AL
Bores 1-1/2, 2, 2-1/2 in. Same piston areas as Series SR. Aluminum and painted parts; not for caustic washdown. Code
AL150-2200-PMC: rear clevis, magnetic, cushioned.

--- page 7 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 7 of 10
DELACROIX FLUID POWER
Series VX solenoid valves
Inline spool valves, soft seal, 25 to 125 psi, internal pilot. Form C DIN connector with LED and surge suppressor included.
IP65 with connector fitted. Ambient 15 to 120 °F.
Size
Ports, NPT
Cv
Response on / off, ms
VX1
1/8
0.32
16 / 22
VX2
1/4
0.90
20 / 30
VX3
3/8
1.60
28 / 42
Field
Code
Description
Function
52S
5-port 2-position, single solenoid, spring return
52D
5-port 2-position, double solenoid, detented
53C
5-port 3-position, double solenoid, closed center
Voltage
24D
24 VDC, 4.8 W, 0.20 A per coil
120A
120 VAC, 5 VA per coil
Example of format: VX3-52D-120A.
Cylinder position switches, Series CS
Solid-state or reed, for SR cylinders with magnetic piston (M). Order one band clamp per switch, matched to cylinder bore.
Model
Type
Output
Enclosure
Temperature
Current draw
Connection
CS-P3
Solid-state
PNP, normally open, 100 mA
IP67
15 to 158 °F
10 mA
M8, 3-pin
CS-P3-69
Solid-state, 316 stainless
PNP, normally open, 100 mA
IP69K
15 to 176 °F
10 mA
M8, 3-pin
CS-N3-69
Solid-state, 316 stainless
NPN, normally open, 100 mA
IP69K
15 to 176 °F
10 mA
M8, 3-pin
CS-R2
Reed
Contact, 24 VDC / 120 VAC
IP67
15 to 158 °F
none
6 ft leads
Band clamps, stainless: BC-106, BC-125, BC-150, BC-200, BC-250.

--- page 8 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 8 of 10
NORVANE SENSING
Photoelectric sensors
10-30 VDC, M12 4-pin quick disconnect unless noted. PNP models source, NPN models sink. All are selectable light or dark
operate.
Model
Mode
Body
Range
Output
Enclosure
Temperature
Draw
SS18-PR-P6
Polarized retroreflective
M18, 316 stainless
10 ft
PNP
IP69K
-4 to 140 °F
30 mA
SS18-PR-N6
Polarized retroreflective
M18, 316 stainless
10 ft
NPN
IP69K
-4 to 140 °F
30 mA
SS18-R-P6
Retroreflective,
non-polarized
M18, 316 stainless
16 ft
PNP
IP69K
-4 to 140 °F
30 mA
SS18-D-P6
Diffuse
M18, 316 stainless
18 in
PNP
IP69K
-4 to 140 °F
30 mA
SS18-E6
Through-beam emitter
M18, 316 stainless
60 ft
-
IP69K
-4 to 140 °F
25 mA
SS18-TR-P6
Through-beam receiver
M18, 316 stainless
60 ft
PNP
IP69K
-4 to 140 °F
20 mA
QX30-PR-P
Polarized retroreflective
Rectangular, ABS
13 ft
PNP
IP67
-4 to 131 °F
25 mA
QX30-D-P
Diffuse
Rectangular, ABS
3 ft
PNP
IP67
-4 to 131 °F
25 mA
LT30-E
Through-beam emitter
M30, nickel brass
100 ft
-
IP67
-40 to 140 °F
35 mA
LT30-R-P
Through-beam receiver
M30, nickel brass
100 ft
PNP
IP67
-40 to 140 °F
25 mA
LT30-EH
Emitter, heated lens
M30, nickel brass
100 ft
-
IP67
-40 to 140 °F
110 mA
LT30-R-PH
Receiver, heated lens
M30, nickel brass
100 ft
PNP
IP67
-40 to 140 °F
100 mA
Draw includes lens heater where fitted and excludes load. Retroreflective ranges are with reflector RF-3 or RF-69. Use polarized models where the
target is shiny or film-wrapped.
Excess gain at distance
Series and mode
1 ft
2 ft
3 ft
5 ft
10 ft
20 ft
SS18 polarized retro
38
27
18
7
1.5
-
SS18 non-polarized retro
60
48
32
15
4
-
SS18 diffuse (90% white)
2.6
0.6
-
-
-
-
SS18 through-beam
>1000
>1000
400
145
36
9
QX30 polarized retro
45
34
24
11
2.5
-
LT30 through-beam
>1000
>1000
>1000
400
100
25
Reflectors
Model
Description
Enclosure
Temperature
RF-3
3 in round, acrylic
IP67
-4 to 140 °F
RF-69
2 x 2.4 in, chemical-resistant, glass-backed, stainless frame
IP69K
-4 to 212 °F

--- page 9 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 9 of 10
NORVANE SENSING
Inductive sensors and cordsets
10-30 VDC, 3-wire, normally open, M12 4-pin quick disconnect. Sn is the nominal sensing distance on a mild steel target.
Model
Thread
Mounting
Sn, mm
Output
Body
Enclosure
Temperature
Draw
IX12N8-P6
M12
Non-flush
8
PNP
316 stainless
IP69K
-13 to 176 °F
12 mA
IX18F5-P6
M18
Flush
5
PNP
316 stainless
IP69K
-13 to 176 °F
15 mA
IX18F8-P6
M18
Flush
8
PNP
316 stainless
IP69K
-13 to 176 °F
15 mA
IX18N12-P6
M18
Non-flush
12
PNP
316 stainless
IP69K
-13 to 176 °F
15 mA
IX18N12-N6
M18
Non-flush
12
NPN
316 stainless
IP69K
-13 to 176 °F
15 mA
IX18N12-P
M18
Non-flush
12
PNP
Nickel brass
IP67
-13 to 158 °F
15 mA
IX30F15-P6
M30
Flush
15
PNP
316 stainless
IP69K
-13 to 176 °F
15 mA
Correction factors for target material
Mild steel
304 stainless
Brass
Aluminum
Copper
1.00
0.70
0.45
0.40
0.30
Assured operating distance = 0.81 x Sn x correction factor. Standard target is a square with sides of 3 x Sn. Non-flush
models need a metal-free zone around the face equal to one thread diameter.
Cordsets, straight female to flying leads
Model
Connector
Length
Jacket
Enclosure
Temperature, fixed
WD8-3-2M
M8 3-pin, 316 nut
2 m (6.6 ft)
Washdown TPE
IP69K
-4 to 220 °F
WD8-3-5M
M8 3-pin, 316 nut
5 m (16.4 ft)
Washdown TPE
IP69K
-4 to 220 °F
WD12-4-2M
M12 4-pin, 316 nut
2 m (6.6 ft)
Washdown TPE
IP69K
-4 to 220 °F
WD12-4-5M
M12 4-pin, 316 nut
5 m (16.4 ft)
Washdown TPE
IP69K
-4 to 220 °F
WD12-4-10M
M12 4-pin, 316 nut
10 m (32.8 ft)
Washdown TPE
IP69K
-4 to 220 °F
LT12-4-2M
M12 4-pin, plated nut
2 m (6.6 ft)
Low-temp PUR
IP67
-40 to 176 °F
LT12-4-5M
M12 4-pin, plated nut
5 m (16.4 ft)
Low-temp PUR
IP67
-40 to 176 °F
LT12-4-10M
M12 4-pin, plated nut
10 m (32.8 ft)
Low-temp PUR
IP67
-40 to 176 °F

--- page 10 of 10 ---
Tensaw Motion & Fluid Power Supply  |  Catalog excerpts, quote TQ-26-0117
Page 10 of 10
MADDOX POWER
Series DP DIN-rail power supplies
Regulated 24 VDC, UL 508 listed, IP20, push-in terminals. Output adjustable 23 to 28 V.
Model
Output, A
Output, W
Input
Efficiency
Width, in
DP24-25
2.5
60
85-264 VAC 1 ph
88%
1.3
DP24-50
5
120
85-264 VAC 1 ph
91%
1.6
DP24-100
10
240
85-264 VAC 1 ph
93%
2.5
DP24-200
20
480
180-264 VAC 1 ph
94%
3.4
DP24-100-3
10
240
340-550 VAC 3 ph
93%
2.6
Full output from -4 to 122 °F; derate 2.5% per °F from 122 to 140 °F. Allow 1.6 in clear above and below. Boost 150% for 5 s.
```

## Tensaw\_quote\_TQ-26-0117.xlsx

[Open the file](inputs/Tensaw_quote_TQ-26-0117.xlsx) · Excel workbook, 13 KB

**Sheet: TQ-26-0117**

| TENSAW MOTION &amp; FLUID POWER SUPPLY |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quote | TQ-26-0117 |   |   |   |   |   |   |   |   |
| Date | 2026-01-12 |   |   |   |   |   |   |   |   |
| To | Fowl River Process Equipment, LLC, Attn: Wei OBrien / Victoria Petrov |   |   |   |   |   |   |   |   |
| Your ref | Job 26-014, Bayou Coden incline conveyor |   |   |   |   |   |   |   |   |
| From | Arjun Abebe, inside sales, Mobile branch |   |   |   |   |   |   |   |   |
| Valid to | 2026-02-13 |   |   |   |   |   |   |   |   |
| Terms | Net 30. Delivery to your dock on our truck, no charge. |   |   |   |   |   |   |   |   |
| Lead time | Weeks after receipt of order to your dock. 0 = in stock at Mobile, next-day truck. Configured items (base + adders) ship complete at the longest lead time of their lines. |   |   |   |   |   |   |   |   |
| Pricing | Net each, sales tax not included (resale certificate on file). Configured items: base net plus each adder net. |   |   |   |   |   |   |   |   |
| Line | Mfr | Catalog no. / option | Description | UOM | List | Net | Stock Mobile | Lead, wk | Note |
| 1 | Halvorsen | HB2 / 0.75 hp base | Gearmotor HB2, 0.75 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 1441.94 | 894 | 0 | 2 | Base price. Add options below. |
| 2 | Halvorsen | HB2 / 1.0 hp base | Gearmotor HB2, 1.0 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 1512.9 | 938 | 0 | 2 | Base price. Add options below. |
| 3 | Halvorsen | HB3 / 0.75 hp base | Gearmotor HB3, 0.75 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 1922.58 | 1192 | 0 | 2 | Base price. Add options below. |
| 4 | Halvorsen | HB3 / 1.0 hp base | Gearmotor HB3, 1.0 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 2009.68 | 1246 | 0 | 2 | Base price. Add options below. |
| 5 | Halvorsen | HB3 / 1.5 hp base | Gearmotor HB3, 1.5 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 2158.06 | 1338 | 0 | 2 | Base price. Add options below. |
| 6 | Halvorsen | HB4 / 0.75 hp base | Gearmotor HB4, 0.75 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 2745.16 | 1702 | 0 | 4 | Base price. Add options below. |
| 7 | Halvorsen | HB4 / 1.0 hp base | Gearmotor HB4, 1.0 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 2819.35 | 1748 | 0 | 4 | Base price. Add options below. |
| 8 | Halvorsen | HB4 / 1.5 hp base | Gearmotor HB4, 1.5 hp, any ratio, any output, any voltage, finish P, lube A, no brake | EA | 2961.29 | 1836 | 0 | 4 | Base price. Add options below. |
| 9 | Halvorsen | HB opt B02 | Adder, spring-set brake B02, any coil code | EA | 351.61 | 218 | 0 | 3 | Adder |
| 10 | Halvorsen | HB opt B04 | Adder, spring-set brake B04, any coil code | EA | 425.81 | 264 | 0 | 3 | Adder |
| 11 | Halvorsen | HB opt B07 | Adder, spring-set brake B07, any coil code | EA | 533.87 | 331 | 0 | 3 | Adder |
| 12 | Halvorsen | HB opt B15 | Adder, spring-set brake B15, any coil code | EA | 720.97 | 447 | 0 | 3 | Adder |
| 13 | Halvorsen | HB opt W | Adder, finish W, washdown epoxy, TENV, IP66 | EA | 283.87 | 176 | 0 | 3 | Adder |
| 14 | Halvorsen | HB opt S | Adder, finish S, 316 stainless, IP69K | EA | 2395.16 | 1485 | 0 | 9 | Adder |
| 15 | Halvorsen | HB opt F | Adder, lube F, H1 synthetic 220 | EA | 61.29 | 38 | 0 | 2 | Adder |
| 16 | Halvorsen | HB opt L | Adder, lube L, H1 low-temp synthetic 150 | EA | 100 | 62 | 0 | 3 | Adder |
| 17 | Halvorsen | HB opt M2/M4 | Adder, mounting position M2 or M4 | EA | 0 | 0 | 0 | 2 | No charge |
| 18 | Halvorsen | TA-HB2 | Torque arm kit, HB2, zinc rod with rubber bushings | EA | 103.23 | 64 | 3 | 0 |   |
| 19 | Halvorsen | TA-HB3 | Torque arm kit, HB3, zinc rod with rubber bushings | EA | 125.81 | 78 | 2 | 0 |   |
| 20 | Halvorsen | TA-HB4 | Torque arm kit, HB4, zinc rod with rubber bushings | EA | 180.65 | 112 | 0 | 2 |   |
| 21 | Halvorsen | HW2 / 0.75 hp base | Worm gearmotor HW2, 0.75 hp, any ratio, finish P | EA | 825.81 | 512 | 1 | 0 | Finish W add 140.00. Brakes priced as HB. |
| 22 | Halvorsen | HW2 / 1.0 hp base | Worm gearmotor HW2, 1.0 hp, any ratio, finish P | EA | 883.87 | 548 | 1 | 0 | Finish W add 140.00. Brakes priced as HB. |
| 23 | Halvorsen | HW3 / 0.75 hp base | Worm gearmotor HW3, 0.75 hp, any ratio, finish P | EA | 1090.32 | 676 | 0 | 2 | Finish W add 140.00. Brakes priced as HB. |
| 24 | Halvorsen | HW3 / 1.0 hp base | Worm gearmotor HW3, 1.0 hp, any ratio, finish P | EA | 1148.39 | 712 | 0 | 2 | Finish W add 140.00. Brakes priced as HB. |
| 25 | Halvorsen | HW3 / 1.5 hp base | Worm gearmotor HW3, 1.5 hp, any ratio, finish P | EA | 1280.65 | 794 | 0 | 2 | Finish W add 140.00. Brakes priced as HB. |
| 26 | Corriveau | CX21-03-M | VFD, 200-240 V 1 ph input, Modbus RTU, IP20 | EA | 305.71 | 214 | 4 | 0 |   |
| 27 | Corriveau | CX21-05-M | VFD, 200-240 V 1 ph input, Modbus RTU, IP20 | EA | 382.86 | 268 | 2 | 0 |   |
| 28 | Corriveau | CX21-05-E | VFD, 200-240 V 1 ph input, EtherNet/IP, STO, IP20 | EA | 488.57 | 342 | 0 | 3 |   |
| 29 | Corriveau | CX23-02-M | VFD, 200-240 V 3 ph input, Modbus RTU, IP20 | EA | 268.57 | 188 | 3 | 0 |   |
| 30 | Corriveau | CX23-03-M | VFD, 200-240 V 3 ph input, Modbus RTU, IP20 | EA | 298.57 | 209 | 6 | 0 |   |
| 31 | Corriveau | CX23-03-E | VFD, 200-240 V 3 ph input, EtherNet/IP, STO, IP20 | EA | 404.29 | 283 | 2 | 0 |   |
| 32 | Corriveau | CX23-05-M | VFD, 200-240 V 3 ph input, Modbus RTU, IP20 | EA | 352.86 | 247 | 3 | 0 |   |
| 33 | Corriveau | CX23-05-E | VFD, 200-240 V 3 ph input, EtherNet/IP, STO, IP20 | EA | 458.57 | 321 | 0 | 2 |   |
| 34 | Corriveau | CX23-05-P | VFD, 200-240 V 3 ph input, Profinet, STO, IP20 | EA | 482.86 | 338 | 0 | 5 |   |
| 35 | Corriveau | CX23-08-M | VFD, 200-240 V 3 ph input, Modbus RTU, IP20 | EA | 454.29 | 318 | 2 | 0 |   |
| 36 | Corriveau | CX23-08-E | VFD, 200-240 V 3 ph input, EtherNet/IP, STO, IP20 | EA | 565.71 | 396 | 1 | 0 |   |
| 37 | Corriveau | CX43-02-E | VFD, 380-480 V 3 ph input, EtherNet/IP, STO, IP20 | EA | 477.14 | 334 | 1 | 0 |   |
| 38 | Corriveau | CX43-03-M | VFD, 380-480 V 3 ph input, Modbus RTU, IP20 | EA | 422.86 | 296 | 2 | 0 |   |
| 39 | Corriveau | CX43-03-E | VFD, 380-480 V 3 ph input, EtherNet/IP, STO, IP20 | EA | 530 | 371 | 2 | 0 |   |
| 40 | Delacroix | SR106-2200-P base | Cylinder SR, 1-1/16 in bore x 22 in stroke, mount P, piston N, cushion N, seals S | EA | 229.35 | 142.2 | 0 | 2 | Base price. Add options below. |
| 41 | Delacroix | SR125-2200-P base | Cylinder SR, 1-1/4 in bore x 22 in stroke, mount P, piston N, cushion N, seals S | EA | 267.58 | 165.9 | 0 | 2 | Base price. Add options below. |
| 42 | Delacroix | SR150-2200-P base | Cylinder SR, 1-1/2 in bore x 22 in stroke, mount P, piston N, cushion N, seals S | EA | 311.13 | 192.9 | 0 | 2 | Base price. Add options below. |
| 43 | Delacroix | SR200-2200-P base | Cylinder SR, 2 in bore x 22 in stroke, mount P, piston N, cushion N, seals S | EA | 410.65 | 254.6 | 0 | 2 | Base price. Add options below. |
| 44 | Delacroix | SR250-2200-P base | Cylinder SR, 2-1/2 in bore x 22 in stroke, mount P, piston N, cushion N, seals S | EA | 535.16 | 331.8 | 0 | 2 | Base price. Add options below. |
| 45 | Delacroix | SR opt M | Adder, magnetic piston | EA | 22.58 | 14 | 0 | 2 | Adder |
| 46 | Delacroix | SR opt C | Adder, adjustable cushions both ends | EA | 51.61 | 32 | 0 | 2 | Adder |
| 47 | Delacroix | SR opt W | Adder, washdown seals, H1 grease | EA | 44.35 | 27.5 | 0 | 3 | Adder |
| 48 | Delacroix | AL150-2200-PMC | Cylinder AL, 1-1/2 in bore x 22 in stroke, rear clevis, magnetic, cushioned | EA | 254.84 | 158 | 1 | 0 |   |
| 49 | Delacroix | AL200-2200-PMC | Cylinder AL, 2 in bore x 22 in stroke, rear clevis, magnetic, cushioned | EA | 295.16 | 183 | 0 | 1 |   |

… (57 more rows in the original file)
