# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BOD\_Michigan\_Creek\_service\_conversion.pdf

[Open the file](inputs/BOD_Michigan_Creek_service_conversion.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
BOWMAN SAYRE ENGINEERS, INC.   Project 25-061
Issued for owner review   15 May 2026
Page 1
Michigan Creek Pumping Station
Electrical Service Conversion, Basis of Design
Prepared for Tarryall Basin Water Authority by Bowman Sayre Engineers, Inc., Littleton, Colorado. Project
25-061. Issued for owner review 15 May 2026. Jason Bowman, P.E.
1. Background
Michigan Creek Pumping Station lifts raw water from the Michigan Creek forebay to the Tarryall treatment
plant. It was built in 1979 with two 600 hp pumps on a 2,400 V service. High Park Electric Association is
retiring its 2,400 V distribution in the county and will serve the station at 24.9 kV from the new Elkhorn
feeder. The station will own its transformer and its medium-voltage switchgear for the first time.
Pump room floor is at elevation 9,600 ft. The pump room is below grade with one supply fan. There is no
mechanical cooling and none is planned in this project.
2. New service
Item
Basis
Primary
24.9 kV, High Park Electric Association, overhead to pad-mounted switch
Transformer T-1
2,500 kVA, 24.9 kV delta to 4,160Y/2,400 V, 6.0 % impedance, outdoor, owner furnished
Switchgear
4,160 V metal-enclosed, two fused vacuum contactor motor starters, one station service
feeder
Station service
150 kVA, 4,160 to 480 V
Standby power
None. Forebay storage gives 14 hours at average summer demand.
3. Motors M-1 and M-2
The existing motors will be rewound and uprated by the owner under a separate order and reused. Winding
rating is to be the NEMA standard motor voltage for a 4,160 V nominal system. Starting is full voltage across
the line. Existing shaft, coupling, bearings and base are reused. The owner's pump supplier has confirmed the
shafts for 700 hp.
4. Starting demand
High Park Electric has modeled the Elkhorn feeder with the irrigation load at its summer peak. Their letter of
22 April 2026 (R. Ostrander, system planning) sets these conditions, which become part of the service
agreement:
Condition
Limit
Maximum motor starting demand, seen at the station's 4,160 V bus at nominal
voltage
4,000 kVA
Motors started at one time
1
Starts per hour, station total
2
Voltage flicker at the metering point
3.0 %
The 4,000 kVA figure is firm. Going over it needs a regulator bank on the feeder at the owner's cost, which is
outside the project budget and would miss the 2026 season. The existing motors draw about 3,300 kVA on
starting today.
5. System grounding and protection
The present 2,400 V service is grounded at the utility substation and a ground fault opens the utility recloser.
With the new transformer the authority asked for continuity of pumping during fire season, when the Tarryall
tank is also the hydrant supply.
The T-1 neutral will be grounded through a 480-ohm resistor, limiting ground fault current to 5 A. Ground
fault relay 59G alarms to SCADA and does not trip. Operators have up to 8 hours to switch pumps and isolate
the faulted circuit. A second ground fault on a different phase will trip on phase overcurrent.

--- page 2 of 2 ---
BOWMAN SAYRE ENGINEERS, INC.   Project 25-061
Issued for owner review   15 May 2026
Page 2
Device
Function
Action
50/51
phase overcurrent, each starter
trip
49/38
winding and bearing temperature, each motor
alarm, trip
46
current unbalance
trip
59G
neutral overvoltage
alarm only
27
bus undervoltage, 80 %, 2 s
trip
6. Data needed from others
From the motor shop: nameplate current, locked-rotor current, code letter, permitted service factor and
temperature rise, for relay settings and contactor fuses. Contactor fuses are 5 kV R-rated, size to follow.
7. Schedule
Milestone
Date
Switchgear delivery
August 28, 2026
Service cutover
September 21 to 25, 2026
Motors on bases
October 2, 2026
First pump available
October 9, 2026
```

## EP-07\_rev6\_stator\_redesign.pdf

[Open the file](inputs/EP-07_rev6_stator_redesign.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
ARAPAHOE ARMATURE WORKS, INC.   Engineering Procedure
EP-07 Rev 6   Uncontrolled when printed
Page 1
EP-07 Redesign of Form-Wound Stators
Revision 6, 11 March 2024. Owner: Engineering (K. Hudson). Applies to squirrel-cage induction motors 250 hp
and up when the voltage, horsepower or winding data is changed from what the motor was built with.
1. General
1.1 The starting point for any redesign is the winding the manufacturer put in and the manufacturer's test
data. The rotor, air gap and core are not changed, so the new winding is judged by how it moves the flux and
the ampere-turns away from the original.
1.2 Medium-voltage stators are wye connected, two-layer lap, all coils alike. Delta is used only where the
customer's starter needs six leads.
1.3 A redesign releases to the floor with a calculation file and a winding and coil specification. The coil shop,
winders, VPI and test bay work from the specification alone. They do not have the calculation file.
1.4 Where this procedure points to NEMA MG 1, ANSI/EASA AR100 or an IEEE standard, use the value in the
standard. Values are not copied here because they have been copied wrong before.
2. Symbols
Symbol
Meaning
Unit
S, P, f
stator slots, poles, line frequency
-, -, Hz
N, a
turns per coil, parallel circuits per phase
y
coil throw in slots (throw 1-7 is y = 6)
slots
E
volts per phase
V
D, OD
stator bore, core outside diameter
in
Lg, Li, Ln
gross core length; Lg less ducts; net iron = 0.95 Li
in
Ws, Ds
nominal slot width, slot depth
in
Wc, Hc
finished coil side width and height (one coil side)
in
A
copper area of one turn (all strands of one turn)
sq in
3. Flux and flux density
T = S N / (3 a)    series turns per phase
Kp = sin(90° × y P / S)     Kd = 0.5 / [n sin(30°/n)]
n is slots per pole per phase. If that is not a whole number, reduce it to lowest terms and use the
numerator.
φ = E × 108 / (4.44 f T Kp Kd)    lines per pole
B gap = 1.57 φ P / (π D Li)     B tooth = 1.57 φ P / (S Wt Ln),   Wt = π D / S − Ws
B core = φ / (2 Dc Ln),   Dc = (OD − D)/2 − Ds
Shop limits, kilolines per sq in, at rated voltage: gap 52, tooth 105, core 75. These are ceilings for 60 Hz
machines with original steel, not targets.
4. Carrying over performance
With the rotor and core unchanged, performance is carried over with the flux ratio and the effective turns:
r = φ new / φ original     (each at its own rated voltage)
Torque at a given slip, locked-rotor torque and breakdown torque in lb-ft vary as r2. Locked-rotor
kVA varies as r2.
Load current. Read the original motor's current curve at load hp / r2 (straight-line between test points is close
enough), then
I new = r × I original(hp / r2) × (T Kp Kd)original / (T Kp Kd)new
Original curve and new current are each at their own rated voltage.

--- page 2 of 2 ---
ARAPAHOE ARMATURE WORKS, INC.   Engineering Procedure
EP-07 Rev 6   Uncontrolled when printed
Page 2
5. Fitting the coil
5.1 Strands are laid one or two wide and one or two high per turn. Single conductor width-to-thickness no
more than 4 to 1. Bare strand thickness no more than 0.110 in.
5.2 Finished coil side, using maximum covered strand size and the builds in IS-12:
Wc = (strands wide × covered width) + turn tape + 2 × groundwall per side
Hc = N × (strands high × covered thickness + turn tape) + 2 × groundwall per side + 0.010
5.3 Wc shall be at least 0.010 in less than the tightest reading of any slot the coil has to enter. The slot stack
(two coil sides, separator, fillers and wedge, IS-12 table 3) shall not exceed the shallowest slot reading.
5.4 Copper area uses the bare strand with its rounded corners, not width times thickness alone. A rectangle
with corner radius R loses 0.858 R2 in all.
5.5 Current density at nameplate load, medium-voltage VPI windings in open-ventilated frames: 3,800 A per
sq in maximum.
5.6 Order or reserve bare copper weight for all coils plus 8 percent for looping scrap. Copper is 0.3216 lb per
cu in. One job is wound from one wire size.
6. Mean turn, extension and resistance
λ = π (D + Ds) / S     C = y λ     sin α = (Wc + 0.125) / λ
Mean length of turn = 2 (Lg + 2.50) + 2 C / cos α + 2 Hc
End-turn extension past the core = 1.25 + 0.5 C tan α + Hc
R phase = ρ × (mean turn) × T / (a A)
ρ = 0.6788 × 10-6 × (234.5 + t) / 254.5 ohm-inch, t in °C
Line-to-line resistance of a wye winding is two phases in series.
7. Temperature rise
7.1 The rise is carried over from the manufacturer's heat run in two parts: the drop through the groundwall,
which depends on this coil, and everything else, which follows total stator heat.
Slot copper heat per inch of coil side:   w = N Ic2 ρ / A,   Ic = current per circuit
Groundwall drop:   Δg = w × t / [k × 2 (Wc + Hc)],   t = groundwall per side,   k = 0.0058 W/in-°C
Stator heat:   Q = stator I2R + core loss + one half of stray load loss
New rise = (original test rise − Δg original) × Q new / Q original + Δg new
7.2 Take ρ at 95 °C on both sides of the comparison. Core loss varies as r2. Stray load loss varies as the
square of ampere-turns per phase, I N / a. The core loss carried over is for a core in good magnetic condition.
7.3 For a service factor above 1.0, repeat the calculation at the service factor load.
7.4 Against shop heat runs since 2011 this method has been within ± 3 °C on fourteen of fifteen stators. The
answer is the rise the motor would show near sea level. Compare it with the NEMA MG 1 limit by resistance
for the insulation class, service factor and place of use.
8. Records
Keep the calculation file with the job for the life of the shop. Note any reading, loss or weight that was
replaced by a later one and who took it.
Rev
Date
Change
4
5/2016
k value raised from 0.0050 after VPI resin change
5
9/2020
Section 5.6 scrap from 6 to 8 percent
6
3/2024
Sections 1.4 and 7.4 reworded
```

## IS-12\_rev4\_insulation\_system.pdf

[Open the file](inputs/IS-12_rev4_insulation_system.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
ARAPAHOE ARMATURE WORKS, INC.   Insulation Standard
IS-12 Rev 4   Uncontrolled when printed
Page 1
IS-12 Insulation System for Form-Wound VPI Stators
Revision 4, 22 August 2023. Class F system, epoxy global VPI. Dimensions are finished builds after sizing, in
inches.
1. Materials
Where
Material
Note
Strand
Heavy film with single Dacron-glass serving
Glass serving is required on every strand so resin
can wick. Film-only wire is for random-wound work.
Turn
Mica-glass tape, half lapped
Machines rated above 3,000 V. Below that the
strand covering is the turn insulation.
Groundwall
Mica paper tape, 0.0065 in, half lapped
Layers per table 2
Armor
Woven glass, 0.0035 in, half lapped
One layer, over slot and end turns, all voltages
Resin
Solventless epoxy EP-190
VPI cycle V-4, two dips where rated above 3,000 V
2. Builds
Table 2. Choose the row from the rated voltage of the machine and the column from how the system it will
run on treats a ground fault.
Machine rated voltage
Column A: line-to-ground fault trips
the feeder at once
Column B: motor can stay energized
with one line grounded
Up to 2,400
3 layers, 0.039 per side
3 layers, 0.039 per side
2,401 to 4,160
4 layers, 0.052 per side
5 layers, 0.065 per side
4,161 to 6,900
7 layers, 0.091 per side
9 layers, 0.117 per side
Add 0.007 per side for armor tape in all cases. The groundwall per side used in EP-07 is mica plus armor. For
older 2,400 V class coils by others, where the build was not dissected, use the 2,400 row; manufacturers of
the 1970s were within a few mils of it.
Turn tape, where required, adds 0.014 to the width of a turn and 0.014 to its height.
3. Slot stack, top to bottom
Item
Thickness
Wedge, NEMA G-11 (sits in wedge groove, inside the slot depth)
0.188
Top filler, minimum one strip
0.031
Top coil side
Hc
Center separator, G-11, or RTD strip of same thickness
0.125
Bottom coil side
Hc
Bottom filler
0.031
Extra filler goes under the wedge in 0.015 or 0.031 strips. A slot with less than 0.015 left over needs no extra
filler.
4. Coil ends
4.1 Series and phase jumpers are taped with the same number of layers as the groundwall, plus one.
4.2 Surge ring and lacing: one fully insulated ring each end where the end turns extend more than 5 in past
the core.
4.3 Leads: EPDM 5 kV motor lead wire for machines rated 2,401 to 4,160.
5. Order of work
Loop, spread, size, tape, inspect 3 coils in 20 for finished size in a go gauge. Coils are surge tested before
they go in the core. After winding and before connection, coils are hi-potted to ground. Windings are
connected, tested dry at reduced voltage, then go to VPI. Final acceptance tests are run on the cured,
assembled motor. Voltages come from the job specification.

--- page 2 of 2 ---
ARAPAHOE ARMATURE WORKS, INC.   Insulation Standard
IS-12 Rev 4   Uncontrolled when printed
Page 2
6. Revision record
Rev
Date
Change
3
2/2019
Armor tape separated from the groundwall table
4
8/2023
Table 2 split into two columns after the Kremmling failure (job 22-0619)
```

## OEM\_test\_report\_79-41882.pdf

[Open the file](inputs/OEM_test_report_79-41882.pdf) · PDF, 482 KB

2 drawn or scanned pages (482 KB).

## core\_loop\_test\_26-0417\_26-0418.xlsx

[Open the file](inputs/core_loop_test_26-0417_26-0418.xlsx) · Excel workbook, 6 KB

**Sheet: Loop test**

| Arapahoe Armature Works, Inc.   STATOR CORE LOOP TEST   Form TB-07 |   |   |   |   |
|---|---|---|---|---|
| Jobs 26-0417 / 26-0418   Tarryall Basin Water Authority   Tested by: R. Rivera   Tester: CoreCheck 100 kVA, cal due 11/2026 |   |   |   |   |
|   | Unit 1 before burnout | Unit 1 after burnout | Unit 2 before burnout | Unit 2 after burnout |
| Serial no. | 79-41882-1 | 79-41882-1 | 79-41882-2 | 79-41882-2 |
| Date | 6/29/2026 | 7/8/2026 | 6/30/2026 | 7/8/2026 |
| Back iron flux density, kl/sq in | 85 | 85 | 85 | 85 |
| Back iron weight, lb | 1190 | 1190 | 1190 | 1190 |
| Loop turns | 6 | 6 | 6 | 6 |
| Wattmeter, W | 2310 | 2405 | 2810 | 3500 |
| Core temp at start, °F | 71 | 74 | 72 | 75 |
| Time on test, min | 45 | 45 | 45 | 45 |
| Average back iron temp at end, °C | 36 | 37 | 39 | 43 |
| Hottest point at end, °C | 41 | 42 | 47 | 60 |
| Location of hottest point | slot 12, ODE | slot 12, ODE | slot 61, mid | slots 60 to 63, mid |
| Burnout oven part temp max, °F |   | 680 |   | 680 (chart attached to traveler) |
| Notes |   |   |   |   |
| 7/8  Both cores tested after burnout and blast. IR camera pictures in job folder. Blast clean good, no loose laminations at the end fingers. |   |   |   |   |
| 7/9  Both stators moved to winding floor, bay 3.   R.R. |   |   |   |   |

## email\_Sean\_West\_2026-07-10.eml

[Open the file](inputs/email_Sean_West_2026-07-10.eml) · email, 3 KB

```
From: Sean West <swest@tarryallwater.org>
To: Kwame Hudson <khudson@arapahoearmature.com>
Cc: Frances Graham <fgraham@tarryallwater.org>
Date: Fri, 10 Jul 2026 14:22:07 -0600
Subject: RE: Michigan Creek M-1 / M-2 rewind and uprate, what we are after

Kwame,

Good talking with you. You asked me to put down what we want so your
engineer has it in one place. Frances has signed the rewind PO, so you are
clear to go.

1. Horsepower. We need 700 hp. The new impellers are bought. See the pump
numbers below. This is the one I can't move on.

2. Voltage. The station goes to 4,160 V in September. Jason Bowman's basis
of design is attached. He has the High Park conditions in there too.

3. Nameplate. The old plates say 1.15 service factor and 80 degree rise,
Class B. We'd like to keep both on the new plates so our maintenance manual
still holds. It is cool up here most of the year and that should help you.

4. One coil. Both motors get the same coil, and we want six spare coils on
our shelf that will go in either one. In 2007 we got stuck for nine weeks.

5. Torque. Nothing special. Breakdown torque should be no less than the NEMA
minimum for a motor this size at the new horsepower. The pumps start against
a closed valve.

6. Tests. Full new-winding tests, not the reduced ones for a used winding.
Our insurer wants the voltages written down.

7. What goes on the new nameplate, and the locked-rotor amps, for Jason's
relay settings.

Pump data from the supplier, speed 890 rpm, one pump running:

   Forebay level        Flow gpm    Head ft    Brake hp
   Full                   6,150       372        664
   Normal                 5,900       379        651
   Low                    5,480       391        629
   Shutoff                    0       455        342
   Runout (line break)    7,300       318        682

Unit 2 has always been the one we worry about. It pulls 55 or 56 amps with
the pump uncoupled and Unit 1 pulls 47. It runs hotter too. Nobody ever told
us why.

Attached: the factory test report from 1979, the basis of design, and last
year's pump room temperature log from SCADA. The log is the daily low and
high at the motor air inlets.

We need both motors on the bases by October 2.

Thanks,

Sean West
Operations and Maintenance Engineer
Tarryall Basin Water Authority
Jefferson, Colorado


-----Original Message-----
From: Kwame Hudson <khudson@arapahoearmature.com>
Sent: Thursday, July 9, 2026 4:47 PM
To: Sean West <swest@tarryallwater.org>
Subject: Michigan Creek M-1 / M-2 rewind and uprate, what we are after

Sean,

Both stators are stripped and clean. Before we order or loop anything I'd
like your wish list in writing: horsepower, voltage, what you want on the
plate, tests, spares, and anything the utility is holding you to. If you
have the original factory test report, please send that. It saves us a lot
of guessing.

Kwame
```

## magnet\_wire\_stock\_2026-07-13.csv

[Open the file](inputs/magnet_wire_stock_2026-07-13.csv) · CSV table, 5 KB

| part\_no | shape | covering | bare\_thk\_in | bare\_wid\_in | corner\_rad\_in | over\_cov\_thk\_max\_in | over\_cov\_wid\_max\_in | on\_hand\_lb | allocated\_lb | mill\_lead\_wk | bin | alloc\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RW-HFSDG-064x162 | rect | heavy film + single Dacron-glass | 0.064 | 0.162 | 0.020 | 0.076 | 0.174 | 1310 | 400 | 8 | W3-16 | 26-0409 |
| RW-HFSDG-064x182 | rect | heavy film + single Dacron-glass | 0.064 | 0.182 | 0.020 | 0.076 | 0.194 | 1225 | 350 | 8 | W2-15 | 26-0411 |
| RW-HFSDG-072x258 | rect | heavy film + single Dacron-glass | 0.072 | 0.258 | 0.020 | 0.084 | 0.270 | 870 | 0 | 10 | W3-18 |   |
| RW-HFSDG-081x258 | rect | heavy film + single Dacron-glass | 0.081 | 0.258 | 0.031 | 0.093 | 0.270 | 940 | 0 | 10 | W1-01 |   |
| RW-HFSDG-085x175 | rect | heavy film + single Dacron-glass | 0.085 | 0.175 | 0.031 | 0.097 | 0.187 | 610 | 0 | 12 | W4-16 |   |
| RW-HFSDG-057x229 | rect | heavy film + single Dacron-glass | 0.057 | 0.229 | 0.016 | 0.069 | 0.241 | 530 | 120 | 9 | W2-12 | 26-0388 hoist motor |
| RW-HFSDG-064x204 | rect | heavy film + single Dacron-glass | 0.064 | 0.204 | 0.020 | 0.076 | 0.216 | 760 | 0 | 8 | W3-12 |   |
| RW-HFSDG-114x204 | rect | heavy film + single Dacron-glass | 0.114 | 0.204 | 0.031 | 0.126 | 0.216 | 730 | 0 | 10 | W2-03 |   |
| RW-HFSDG-081x180 | rect | heavy film + single Dacron-glass | 0.081 | 0.180 | 0.031 | 0.093 | 0.192 | 1020 | 545 | 11 | W4-04 | 26-0388 hoist motor |
| RW-HFSDG-051x162 | rect | heavy film + single Dacron-glass | 0.051 | 0.162 | 0.016 | 0.063 | 0.174 | 640 | 0 | 9 | W3-16 |   |
| RW-HFSDG-129x258 | rect | heavy film + single Dacron-glass | 0.129 | 0.258 | 0.031 | 0.141 | 0.270 | 1100 | 200 | 8 | W4-11 | 26-0402 (2 stators) |
| RW-HFSDG-072x175 | rect | heavy film + single Dacron-glass | 0.072 | 0.175 | 0.020 | 0.084 | 0.187 | 905 | 0 | 8 | W2-05 |   |
| RW-HFSDG-051x204 | rect | heavy film + single Dacron-glass | 0.051 | 0.204 | 0.016 | 0.063 | 0.216 | 820 | 300 | 9 | W2-09 | 26-0395 |
| RW-HFSDG-072x180 | rect | heavy film + single Dacron-glass | 0.072 | 0.180 | 0.020 | 0.084 | 0.192 | 1260 | 180 | 8 | W1-15 | 26-0388 hoist motor |
| RW-HFSDG-067x190 | rect | heavy film + single Dacron-glass | 0.067 | 0.190 | 0.020 | 0.079 | 0.202 | 690 | 690 | 9 | W1-11 | 26-0402 (2 stators) |
| RW-HFSDG-067x177 | rect | heavy film + single Dacron-glass | 0.067 | 0.177 | 0.020 | 0.079 | 0.189 | 1140 | 150 | 9 | W1-15 | 26-0388 hoist motor |
| RW-HFSDG-064x177 | rect | heavy film + single Dacron-glass | 0.064 | 0.177 | 0.020 | 0.076 | 0.189 | 980 | 0 | 8 | W3-09 |   |
| RW-HFSDG-102x258 | rect | heavy film + single Dacron-glass | 0.102 | 0.258 | 0.031 | 0.114 | 0.270 | 1220 | 760 | 8 | W1-11 | 26-0388 hoist motor |
| RW-HFSDG-081x129 | rect | heavy film + single Dacron-glass | 0.081 | 0.129 | 0.031 | 0.093 | 0.141 | 560 | 0 | 8 | W3-04 |   |
| RW-HFSDG-081x175 | rect | heavy film + single Dacron-glass | 0.081 | 0.175 | 0.031 | 0.093 | 0.187 | 1415 | 0 | 8 | W3-18 |   |
| RW-HFSDG-081x162 | rect | heavy film + single Dacron-glass | 0.081 | 0.162 | 0.031 | 0.093 | 0.174 | 1870 | 640 | 8 | W2-03 | 26-0409 |
| RW-HFSDG-091x177 | rect | heavy film + single Dacron-glass | 0.091 | 0.177 | 0.031 | 0.103 | 0.189 | 1060 | 0 | 10 | W4-17 |   |
| RW-HFSDG-091x229 | rect | heavy film + single Dacron-glass | 0.091 | 0.229 | 0.031 | 0.103 | 0.241 | 650 | 0 | 8 | W1-07 |   |
| RW-HFSDG-091x162 | rect | heavy film + single Dacron-glass | 0.091 | 0.162 | 0.031 | 0.103 | 0.174 | 1390 | 500 | 8 | W3-02 | 26-0371 cement mill |
| RW-HFSDG-085x190 | rect | heavy film + single Dacron-glass | 0.085 | 0.190 | 0.031 | 0.097 | 0.202 | 1185 | 0 | 12 | W2-01 |   |
| RW-HFSDG-081x177 | rect | heavy film + single Dacron-glass | 0.081 | 0.177 | 0.031 | 0.093 | 0.189 | 1290 | 345 | 11 | W3-15 | 26-0371 cement mill |
| RW-HFSDG-057x182 | rect | heavy film + single Dacron-glass | 0.057 | 0.182 | 0.016 | 0.069 | 0.194 | 410 | 0 | 10 | W2-14 |   |
| RW-HFSDG-072x204 | rect | heavy film + single Dacron-glass | 0.072 | 0.204 | 0.020 | 0.084 | 0.216 | 1095 | 610 | 8 | W3-14 | 26-0411 |
| RW-HFSDG-102x182 | rect | heavy film + single Dacron-glass | 0.102 | 0.182 | 0.031 | 0.114 | 0.194 | 840 | 0 | 8 | W4-05 |   |
| RW-HFSDG-081x204 | rect | heavy film + single Dacron-glass | 0.081 | 0.204 | 0.031 | 0.093 | 0.216 | 1120 | 480 | 8 | W3-12 | 26-0409 |
| RW-HFSDG-081x190 | rect | heavy film + single Dacron-glass | 0.081 | 0.190 | 0.031 | 0.093 | 0.202 | 1505 | 260 | 8 | W1-01 | 26-0411 |
| RW-HFSDG-091x204 | rect | heavy film + single Dacron-glass | 0.091 | 0.204 | 0.031 | 0.103 | 0.216 | 1775 | 920 | 8 | W4-08 | 26-0402 (2 stators) |
| RW-HFSDG-081x182 | rect | heavy film + single Dacron-glass | 0.081 | 0.182 | 0.031 | 0.093 | 0.194 | 1330 | 310 | 8 | W2-06 | 26-0402 (2 stators) |
| RW-HFSDG-102x204 | rect | heavy film + single Dacron-glass | 0.102 | 0.204 | 0.031 | 0.114 | 0.216 | 1510 | 400 | 8 | W1-07 | 26-0388 hoist motor |
| RW-HFSDG-072x162 | rect | heavy film + single Dacron-glass | 0.072 | 0.162 | 0.020 | 0.084 | 0.174 | 1480 | 220 | 8 | W3-02 | 26-0371 cement mill |
| RW-HF-102x204 | rect | heavy film | 0.102 | 0.204 | 0.031 | 0.107 | 0.209 | 1400 | 220 | 6 | W4-15 | 26-0411 |
| RW-HF-081x182 | rect | heavy film | 0.081 | 0.182 | 0.031 | 0.086 | 0.187 | 1650 | 0 | 6 | W2-08 |   |
| RW-HF-091x182 | rect | heavy film | 0.091 | 0.182 | 0.031 | 0.096 | 0.187 | 890 | 0 | 6 | W1-07 |   |
| RW-HF-081x204 | rect | heavy film | 0.081 | 0.204 | 0.031 | 0.086 | 0.209 | 1280 | 300 | 6 | W4-10 | 26-0409 |
| RW-DDG-081x177 | rect | double Dacron-glass | 0.081 | 0.177 | 0.031 | 0.101 | 0.197 | 720 | 0 | 14 | W4-11 |   |
| RW-DDG-091x204 | rect | double Dacron-glass | 0.091 | 0.204 | 0.031 | 0.111 | 0.224 | 505 | 0 | 14 | W3-04 |   |
| RW-DDG-072x182 | rect | double Dacron-glass | 0.072 | 0.182 | 0.020 | 0.092 | 0.202 | 480 | 480 | 14 | W1-09 | 26-0402 (2 stators) |
| RW-BARE-081x182 | rect | bare | 0.081 | 0.182 | 0.031 | 0.081 | 0.182 | 300 | 0 | 5 | W1-09 |   |
| RW-BARE-125x500 | rect | bare | 0.125 | 0.500 | 0.031 | 0.125 | 0.500 | 415 | 60 | 5 | W4-04 | 26-0388 hoist motor |
| RW-BARE-188x750 | rect | bare | 0.188 | 0.750 | 0.031 | 0.188 | 0.750 | 260 | 0 | 5 | W4-03 |   |
| RD-HIR-14 | round | inverter-duty film | 0.0641 |   |   | 0.0674 |   | 2100 | 300 | 3 | W2-04 | 26-0395 |
| RD-HIR-15 | round | inverter-duty film | 0.0571 |   |   | 0.0604 |   | 1850 | 0 | 3 | W3-10 |   |
| RD-HIR-16 | round | inverter-duty film | 0.0508 |   |   | 0.0541 |   | 2600 | 900 | 3 | W4-12 | 26-0395 |
| RD-HIR-17 | round | inverter-duty film | 0.0453 |   |   | 0.0486 |   | 1900 | 250 | 3 | W1-15 | 26-0411 |
| RD-HIR-18 | round | inverter-duty film | 0.0403 |   |   | 0.0436 |   | 3100 | 400 | 3 | W3-03 | 26-0411 |
| RD-HIR-19 | round | inverter-duty film | 0.0359 |   |   | 0.0392 |   | 1400 | 0 | 3 | W4-13 |   |

## michigan\_creek\_gallery\_temp\_2025.csv

[Open the file](inputs/michigan_creek_gallery_temp_2025.csv) · CSV table, 11 KB

| date | tag | min\_degC | max\_degC | pumps\_running |
|---|---|---|---|---|
| 2025-01-01 | TT-101 | 8.7 | 12.8 | 1 |
| 2025-01-02 | TT-101 | 6.8 | 14.2 | 1 |
| 2025-01-03 | TT-101 | 7.7 | 15.3 | 1 |
| 2025-01-04 | TT-101 | 10.0 | 13.9 | 1 |
| 2025-01-05 | TT-101 | 8.5 | 12.2 | 1 |
| 2025-01-06 | TT-101 | 8.0 | 13.2 | 1 |
| 2025-01-07 | TT-101 | 6.6 | 13.3 | 1 |
| 2025-01-08 | TT-101 | 8.2 | 12.4 | 1 |
| 2025-01-09 | TT-101 | 7.9 | 13.7 | 1 |
| 2025-01-10 | TT-101 | 6.5 | 14.2 | 1 |
| 2025-01-11 | TT-101 | 6.6 | 11.9 | 1 |
| 2025-01-12 | TT-101 | 5.6 | 12.5 | 1 |
| 2025-01-13 | TT-101 | 7.8 | 14.4 | 1 |
| 2025-01-14 | TT-101 | 7.4 | 14.1 | 1 |
| 2025-01-15 | TT-101 | 8.4 | 13.1 | 1 |
| 2025-01-16 | TT-101 | 9.3 | 13.8 | 1 |
| 2025-01-17 | TT-101 | 8.7 | 13.1 | 1 |
| 2025-01-18 | TT-101 | 8.2 | 15.6 | 1 |
| 2025-01-19 | TT-101 | 8.6 | 13.8 | 1 |
| 2025-01-20 | TT-101 | 7.5 | 13.2 | 1 |
| 2025-01-21 | TT-101 | 7.2 | 14.8 | 1 |
| 2025-01-22 | TT-101 | 9.7 | 13.7 | 1 |
| 2025-01-23 | TT-101 | 6.9 | 13.0 | 1 |
| 2025-01-24 | TT-101 | 5.6 | 13.2 | 1 |
| 2025-01-25 | TT-101 | 9.7 | 13.6 | 1 |
| 2025-01-26 | TT-101 | 7.8 | 13.7 | 1 |
| 2025-01-27 | TT-101 | 8.3 | 14.1 | 1 |
| 2025-01-28 | TT-101 | 6.0 | 13.6 | 1 |
| 2025-01-29 | TT-101 | 6.2 | 12.6 | 1 |
| 2025-01-30 | TT-101 | 10.3 | 14.2 | 1 |
| 2025-01-31 | TT-101 | 6.8 | 13.0 | 1 |
| 2025-02-01 | TT-101 | 5.5 | 13.3 | 1 |
| 2025-02-02 | TT-101 | 8.9 | 15.2 | 1 |
| 2025-02-03 | TT-101 | 10.1 | 14.3 | 1 |
| 2025-02-04 | TT-101 | 5.4 | 13.4 | 1 |
| 2025-02-05 | TT-101 | 13.7 | 17.7 | 1 |
| 2025-02-06 | TT-101 | 8.5 | 13.1 | 1 |
| 2025-02-07 | TT-101 | 4.9 | 11.1 | 1 |
| 2025-02-08 | TT-101 | 8.6 | 15.1 | 1 |
| 2025-02-09 | TT-101 | 8.2 | 14.3 | 1 |
| 2025-02-10 | TT-101 | 9.1 | 14.2 | 1 |
| 2025-02-11 | TT-101 | 6.3 | 13.6 | 1 |
| 2025-02-12 | TT-101 | 7.8 | 13.1 | 1 |
| 2025-02-13 | TT-101 | 5.7 | 13.6 | 1 |
| 2025-02-14 | TT-101 | 7.0 | 14.1 | 1 |
| 2025-02-15 | TT-101 | 9.3 | 14.3 | 1 |
| 2025-02-16 | TT-101 | 8.2 | 13.7 | 1 |
| 2025-02-17 | TT-101 | 9.9 | 14.9 | 1 |
| 2025-02-18 | TT-101 | 12.1 | 16.1 | 1 |
| 2025-02-19 | TT-101 | 8.6 | 15.6 | 1 |
| 2025-02-20 | TT-101 | 9.7 | 16.8 | 1 |
| 2025-02-21 | TT-101 | 9.4 | 15.2 | 1 |
| 2025-02-22 | TT-101 | 7.9 | 14.7 | 1 |
| 2025-02-23 | TT-101 | 8.7 | 14.1 | 1 |
| 2025-02-24 | TT-101 | 10.2 | 15.5 | 1 |
| 2025-02-25 | TT-101 | 13.1 | 18.3 | 1 |
| 2025-02-26 | TT-101 | 9.5 | 16.0 | 1 |
| 2025-02-27 | TT-101 | 10.2 | 14.5 | 1 |
| 2025-02-28 | TT-101 | 12.3 | 16.0 | 1 |

… (306 more rows in the original file)

## slot\_gauge\_26-0417\_26-0418.xlsx

[Open the file](inputs/slot_gauge_26-0417_26-0418.xlsx) · Excel workbook, 12 KB

**Sheet: Unit 1**

| Arapahoe Armature Works, Inc.   SLOT GAUGE RECORD   Form QA-22 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0417   S/N 79-41882-1   Tarryall Basin Water Authority, Michigan Creek P.S. Unit 1 |   |   |   |   |   |   |
| Gauged by: T. Richardson   Date: 7/6/2026   After burnout, media blast and file. Go/no-go blade set #4, micrometer MC-0312 |   |   |   |   |   |   |
| All readings in inches. Width is blade width that passes full slot depth at that station. DE = drive end, MID = between ducts 2 and 3, ODE = opposite drive end. |   |   |   |   |   |   |
| Slot | Width DE | Width MID | Width ODE | Depth DE | Depth ODE | Remarks |
| 1 | 0.5615 | 0.5595 | 0.56 | 2.409 | 2.407 | Slot 1 at 12 o'clock, conn. end |
| 2 | 0.561 | 0.5605 | 0.56 | 2.406 | 2.41 |   |
| 3 | 0.561 | 0.5605 | 0.5605 | 2.41 | 2.409 |   |
| 4 | 0.561 | 0.561 | 0.5595 | 2.412 | 2.41 |   |
| 5 | 0.56 | 0.56 | 0.559 | 2.409 | 2.409 |   |
| 6 | 0.5595 | 0.559 | 0.5605 | 2.411 | 2.409 |   |
| 7 | 0.559 | 0.5615 | 0.5595 | 2.416 | 2.411 |   |
| 8 | 0.562 | 0.562 | 0.5605 | 2.409 | 2.407 |   |
| 9 | 0.56 | 0.5605 | 0.5595 | 2.412 | 2.41 |   |
| 10 | 0.561 | 0.562 | 0.5585 | 2.408 | 2.405 |   |
| 11 | 0.56 | 0.5595 | 0.5615 | 2.411 | 2.408 |   |
| 12 | 0.5625 | 0.56 | 0.5605 | 2.409 | 2.407 |   |
| 13 | 0.5605 | 0.56 | 0.56 | 2.411 | 2.408 |   |
| 14 | 0.5605 | 0.5605 | 0.5605 | 2.409 | 2.409 |   |
| 15 | 0.56 | 0.5605 | 0.5605 | 2.411 | 2.407 |   |
| 16 | 0.5605 | 0.561 | 0.56 | 2.406 | 2.409 |   |
| 17 | 0.559 | 0.56 | 0.561 | 2.407 | 2.412 |   |
| 18 | 0.5605 | 0.56 | 0.5605 | 2.407 | 2.408 |   |
| 19 | 0.5605 | 0.561 | 0.561 | 2.41 | 2.406 |   |
| 20 | 0.56 | 0.5605 | 0.56 | 2.41 | 2.412 |   |
| 21 | 0.561 | 0.5605 | 0.5605 | 2.41 | 2.41 |   |
| 22 | 0.56 | 0.559 | 0.5615 | 2.414 | 2.408 |   |
| 23 | 0.5605 | 0.562 | 0.56 | 2.408 | 2.408 |   |
| 24 | 0.5605 | 0.56 | 0.56 | 2.411 | 2.409 |   |
| 25 | 0.56 | 0.56 | 0.56 | 2.406 | 2.412 |   |
| 26 | 0.56 | 0.559 | 0.5605 | 2.412 | 2.407 |   |
| 27 | 0.561 | 0.5615 | 0.5615 | 2.411 | 2.408 |   |
| 28 | 0.5615 | 0.56 | 0.56 | 2.41 | 2.407 |   |
| 29 | 0.562 | 0.5605 | 0.557 | 2.41 | 2.412 | tight, no burr, lams slightly proud |
| 30 | 0.5585 | 0.5605 | 0.56 | 2.412 | 2.408 |   |
| 31 | 0.5615 | 0.5585 | 0.56 | 2.411 | 2.411 |   |
| 32 | 0.5595 | 0.561 | 0.56 | 2.412 | 2.409 |   |
| 33 | 0.5605 | 0.5605 | 0.5605 | 2.412 | 2.408 |   |
| 34 | 0.56 | 0.5585 | 0.5605 | 2.41 | 2.409 |   |
| 35 | 0.5615 | 0.56 | 0.5605 | 2.408 | 2.41 |   |
| 36 | 0.5595 | 0.5605 | 0.5585 | 2.413 | 2.413 |   |
| 37 | 0.56 | 0.5605 | 0.561 | 2.408 | 2.409 |   |
| 38 | 0.559 | 0.5595 | 0.5605 | 2.41 | 2.409 |   |
| 39 | 0.5615 | 0.5605 | 0.5585 | 2.413 | 2.409 |   |
| 40 | 0.5605 | 0.5585 | 0.5615 | 2.411 | 2.407 |   |
| 41 | 0.56 | 0.558 | 0.559 | 2.407 | 2.411 |   |
| 42 | 0.56 | 0.5595 | 0.559 | 2.407 | 2.411 |   |
| 43 | 0.561 | 0.559 | 0.5605 | 2.408 | 2.406 |   |
| 44 | 0.5605 | 0.561 | 0.5615 | 2.408 | 2.409 |   |
| 45 | 0.5595 | 0.56 | 0.56 | 2.41 | 2.41 |   |
| 46 | 0.562 | 0.56 | 0.5595 | 2.409 | 2.408 |   |
| 47 | 0.56 | 0.561 | 0.5595 | 2.413 | 2.41 |   |
| 48 | 0.561 | 0.561 | 0.5605 | 2.411 | 2.412 |   |
| 49 | 0.5605 | 0.56 | 0.561 | 2.412 | 2.406 |   |
| 50 | 0.5595 | 0.56 | 0.56 | 2.406 | 2.407 |   |
| 51 | 0.5595 | 0.5615 | 0.5595 | 2.41 | 2.409 |   |
| 52 | 0.5615 | 0.559 | 0.5595 | 2.413 | 2.41 |   |
| 53 | 0.5615 | 0.56 | 0.56 | 2.409 | 2.411 | light scratch, stoned |
| 54 | 0.56 | 0.56 | 0.561 | 2.407 | 2.408 |   |
| 55 | 0.561 | 0.5605 | 0.56 | 2.412 | 2.407 |   |

… (29 more rows in the original file)

**Sheet: Unit 2**

| Arapahoe Armature Works, Inc.   SLOT GAUGE RECORD   Form QA-22 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418   S/N 79-41882-2   Tarryall Basin Water Authority, Michigan Creek P.S. Unit 2 |   |   |   |   |   |   |
| Gauged by: T. Richardson   Date: 7/7/2026   After burnout, media blast and file. Go/no-go blade set #4, micrometer MC-0312 |   |   |   |   |   |   |
| All readings in inches. Width is blade width that passes full slot depth at that station. DE = drive end, MID = between ducts 2 and 3, ODE = opposite drive end. |   |   |   |   |   |   |
| Slot | Width DE | Width MID | Width ODE | Depth DE | Depth ODE | Remarks |
| 1 | 0.5615 | 0.5585 | 0.5585 | 2.409 | 2.406 | Slot 1 at 12 o'clock, conn. end |
| 2 | 0.5595 | 0.5605 | 0.559 | 2.409 | 2.408 |   |
| 3 | 0.561 | 0.5575 | 0.558 | 2.411 | 2.411 |   |
| 4 | 0.56 | 0.559 | 0.5605 | 2.408 | 2.413 |   |
| 5 | 0.5595 | 0.5615 | 0.561 | 2.41 | 2.409 |   |
| 6 | 0.558 | 0.5575 | 0.559 | 2.41 | 2.409 |   |
| 7 | 0.562 | 0.558 | 0.558 | 2.407 | 2.407 |   |
| 8 | 0.5595 | 0.56 | 0.5595 | 2.409 | 2.411 |   |
| 9 | 0.559 | 0.561 | 0.5585 | 2.408 | 2.413 |   |
| 10 | 0.56 | 0.5585 | 0.5585 | 2.411 | 2.409 |   |
| 11 | 0.5595 | 0.5585 | 0.56 | 2.414 | 2.41 |   |
| 12 | 0.559 | 0.5585 | 0.5595 | 2.411 | 2.408 |   |
| 13 | 0.5595 | 0.558 | 0.559 | 2.409 | 2.414 |   |
| 14 | 0.5585 | 0.5595 | 0.559 | 2.41 | 2.407 |   |
| 15 | 0.559 | 0.562 | 0.5585 | 2.408 | 2.409 |   |
| 16 | 0.5615 | 0.559 | 0.56 | 2.407 | 2.41 |   |
| 17 | 0.561 | 0.56 | 0.5525 | 2.413 | 2.407 | tight, flared end lams, pressed back once |
| 18 | 0.559 | 0.5555 | 0.558 | 2.409 | 2.408 |   |
| 19 | 0.5585 | 0.558 | 0.559 | 2.409 | 2.409 |   |
| 20 | 0.5605 | 0.56 | 0.5595 | 2.407 | 2.411 |   |
| 21 | 0.559 | 0.5595 | 0.5595 | 2.413 | 2.409 |   |
| 22 | 0.558 | 0.5605 | 0.56 | 2.408 | 2.409 |   |
| 23 | 0.5605 | 0.56 | 0.5595 | 2.413 | 2.414 |   |
| 24 | 0.558 | 0.56 | 0.5605 | 2.413 | 2.412 |   |
| 25 | 0.5575 | 0.559 | 0.56 | 2.412 | 2.409 |   |
| 26 | 0.558 | 0.559 | 0.5605 | 2.416 | 2.406 |   |
| 27 | 0.5575 | 0.5595 | 0.557 | 2.407 | 2.413 |   |
| 28 | 0.5615 | 0.5595 | 0.559 | 2.41 | 2.408 |   |
| 29 | 0.559 | 0.561 | 0.559 | 2.409 | 2.409 |   |
| 30 | 0.5585 | 0.5615 | 0.558 | 2.407 | 2.409 |   |
| 31 | 0.5615 | 0.5585 | 0.559 | 2.41 | 2.409 |   |
| 32 | 0.5585 | 0.5605 | 0.56 | 2.41 | 2.407 |   |
| 33 | 0.5595 | 0.5615 | 0.559 | 2.412 | 2.411 |   |
| 34 | 0.56 | 0.5585 | 0.559 | 2.409 | 2.41 |   |
| 35 | 0.56 | 0.559 | 0.558 | 2.411 | 2.41 |   |
| 36 | 0.555 | 0.56 | 0.56 | 2.41 | 2.407 |   |
| 37 | 0.5585 | 0.5585 | 0.558 | 2.411 | 2.413 |   |
| 38 | 0.5585 | 0.5585 | 0.5585 | 2.409 | 2.413 |   |
| 39 | 0.561 | 0.558 | 0.559 | 2.411 | 2.407 |   |
| 40 | 0.56 | 0.5565 | 0.5595 | 2.409 | 2.402 | old varnish scale at bottom, cleaned, true depth |
| 41 | 0.558 | 0.5605 | 0.5585 | 2.41 | 2.41 |   |
| 42 | 0.56 | 0.558 | 0.5605 | 2.408 | 2.406 |   |
| 43 | 0.5595 | 0.559 | 0.559 | 2.409 | 2.413 |   |
| 44 | 0.5575 | 0.5595 | 0.5595 | 2.41 | 2.404 |   |
| 45 | 0.5585 | 0.558 | 0.559 | 2.41 | 2.408 |   |
| 46 | 0.5585 | 0.558 | 0.559 | 2.408 | 2.408 |   |
| 47 | 0.559 | 0.5605 | 0.5605 | 2.41 | 2.409 |   |
| 48 | 0.559 | 0.559 | 0.56 | 2.411 | 2.41 |   |
| 49 | 0.5605 | 0.561 | 0.5595 | 2.408 | 2.409 |   |
| 50 | 0.5595 | 0.56 | 0.5585 | 2.407 | 2.413 |   |
| 51 | 0.56 | 0.5605 | 0.5595 | 2.411 | 2.41 |   |
| 52 | 0.5595 | 0.5575 | 0.558 | 2.41 | 2.41 |   |
| 53 | 0.558 | 0.56 | 0.5585 | 2.408 | 2.411 |   |
| 54 | 0.5585 | 0.5575 | 0.561 | 2.405 | 2.409 |   |
| 55 | 0.5585 | 0.5575 | 0.558 | 2.41 | 2.41 |   |

… (29 more rows in the original file)

## strip\_report\_26-0417\_26-0418.docx

[Open the file](inputs/strip_report_26-0417_26-0418.docx) · Word document, 38 KB

#### Strip and Inspection Report

Jobs 26-0417 (Unit 1) and 26-0418 (Unit 2). Tarryall Basin Water Authority, Michigan Creek Pumping Station. Menomonee Electric 600 hp, 2300 V, 60 Hz, 8 pole, frame 5808, open dripproof.

Prepared by Tyler Richardson, Inspection. Opened June 26, 2026. Last entry July 9, 2026.

##### 1. Condition on arrival

|                                       | **Unit 1, S/N 41882-1**                                                                | **Unit 2, S/N 41882-2**                                                                             |
|---------------------------------------|----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Reason in shop                        | Uprate. Ran until removed.                                                             | Uprate. Ran until removed. Station reports it has always run warmer than Unit 1.                    |
| Insulation resistance, 1 min at 40 °C | 310 megohm                                                                             | 48 megohm                                                                                           |
| End turns                             | Dusty, dry. Blocking loose at 4 and 7 o'clock.                                         | Dark varnish. Two strand shorts at phase ends. Brittle.                                             |
| Rotor                                 | Growler and ultrasonic good, no cracked bars                                           | Same                                                                                                |
| Bearings and journals                 | Journals in tolerance                                                                  | ODE journal 0.0005 low, metal spray quoted separately                                               |
| Tags and marks found                  | OEM paint stamp on coil heads, "41882", green banding lacquer. No repair tag in frame. | Repair tag riveted inside conduit box: "Sangre de Cristo Motor, Pueblo, 3-07, job 07-1188, REWOUND" |

##### 2. Winding data as found

| **Item**                      | **Unit 1**                           | **Unit 2**                           |
|-------------------------------|--------------------------------------|--------------------------------------|
| Stator slots / coils          | 84 / 84                              | 84 / 84                              |
| Poles                         | 8                                    | 8                                    |
| Turns per coil                | 10                                   | 10                                   |
| Coil throw                    | 1-9                                  | 1-8                                  |
| Connection                    | 2 parallel wye, 3 leads              | 2 parallel wye, 3 leads              |
| Strands per turn              | 2 wide x 1 high                      | 2 wide x 1 high                      |
| Bare strand                   | 0.072 x 0.204, corners about 0.020 R | 0.072 x 0.204, corners about 0.020 R |
| Strand covering               | Glass, 0.012 over bare both ways     | Glass, 0.012 over bare both ways     |
| Turn tape                     | None                                 | None                                 |
| Coil side in slot, over armor | 0.524 wide x 0.942 high              | 0.522 wide x 0.945 high              |
| Groundwall                    | Asphalt mica, not dissected          | Epoxy mica, not dissected            |
| Coil groups                   | 12 of 4 coils, 12 of 3 coils         | 12 of 4 coils, 12 of 3 coils         |
| Extension past core, CE / OE  | 5.15 / 5.10                          | 4.80 / 4.75                          |
| Coil marked for lead side     | slot 1                               | slot 1                               |

##### 3. Core data (both units, same drawing)

| **Item**                                                      | **Inches**                                  |
|---------------------------------------------------------------|---------------------------------------------|
| Bore                                                          | 33.500                                      |
| Core outside diameter                                         | 45.000                                      |
| Gross core length                                             | 11.250                                      |
| Radial vent ducts                                             | 3 at 0.375 wide                             |
| Slots                                                         | 84, open, parallel sided                    |
| Slot width x depth, nominal                                   | 0.562 x 2.410                               |
| Wedge groove                                                  | for 0.188 wedge, wedge face flush with bore |
| End-turn extension past core, most that clears the air baffle | 5.90 each end                               |

The air baffle is welded to the end bell. The customer does not want the end bells cut.

##### 4. Log

6/26 Both units received. Nameplates photographed. 2300 V, 600 hp, S.F. 1.15, 1979.

6/29 Unit 1 as-found electrical tests and core test, R. Rivera.

6/30 Unit 2 as-found electrical tests and core test, R. Rivera.

7/1 Coil cut-off, both. One full coil from each unit saved on the rack by the looper for shape.

7/2 Burnout, both in one load, part temperature 680 °F, 9 hours.

7/6 Unit 1 slots gauged, sheet in job folder.

7/7 Unit 2 slots gauged. 0.545 blade is all that passes in slot 62 at mid core, small lip by the duct.

7/8 Core tests after burnout, R. Rivera.

7/9 Dressed the lip in slot 62 with a file and fish paper in the slot. Passes 0.555 now at mid. Ends of 62 unchanged. Did not redo the gauge sheet.

7/9 S. Bryant looked at the Unit 1 coil and asked to pencil this in so the looper can be planned: 10 turns x 4000/2300 = 17.4, one circuit instead of two = 8.7, say 9 turns, throw 1-9 same as Unit 1. Engineering to confirm.

T. Richardson
