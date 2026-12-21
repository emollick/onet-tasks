# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-1147 TQ list Issue 1.xlsx

[Open the file](inputs/26-1147%20TQ%20list%20Issue%201.xlsx) · Excel workbook, 12 KB

**Sheet: TQ list**

| Technical query list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Moraine Sanitary Vessels, Inc.   \|   Job 26-1147   \|   Customer: Calico Ridge Microbials, LLC   \|   Customer PO 4418 |   |   |   |   |   |   |   |
| Equipment: FV-301 production fermenter, 2,000 L total / 1,500 L working   \|   Drawing: 26-1147-GA-01 Rev P1 |   |   |   |   |   |   |   |
| Issue 1, 14 Sep 2026   \|   Issued by: Bradley Dunn, Project Engineer |   |   |   |   |   |   |   |
| Please complete the shaded columns. Status: A = our basis accepted as is, C = change as noted, I = information only. |   |   |   |   |   |   |   |
| TQ no. | Item | Moraine question | Moraine basis carried on quote / Rev P1 | Needed for | Customer response | Customer reference / basis | Status |
| TQ-01 | Cooling duty | What peak heat load should the jacket be sized for? Please give metabolic heat and agitator heat separately, at the 1,500 L working volume, and tell us what margin is in the number. | 15 kW total carried as a placeholder. | Jacket |   |   |   |
| TQ-02 | Jacket coolant | Which coolant controls temperature during the fermentation, and is it the same one you want to use for cool-down after sterilization? We need to know how many services come into the valve cluster and whether you need the jacket blown down between them. | One coolant only, plant cooling water at 85 °F. Jacket 58 sq ft wetted (dimple, shell plus bottom head), U = 70 BTU/h·ft²·°F. | Jacket, valve cluster |   |   |   |
| TQ-03 | Steam for heat-up | How much steam can you give us continuously? Is the 2.5 h heat-up in ES-301 firm, and are you OK with heating through the jacket only (no direct injection into the broth)? | Jacket only, 35 psig saturated, control valve sized for 900 lb/h at the start of heat-up and falling from there. | Steam valve, trap |   |   |   |
| TQ-04 | Sterilization hold | Please confirm what starts and holds the sterilization timer. Our standard sequence runs off the vent pressure transmitter. | Timer starts at 15 psig vent pressure, holds 30 min. | Controls |   |   |   |
| TQ-05 | Agitator power | What gassed power do you need at the impellers, and what are the broth viscosity and solids at the worst point? Two 6-blade Rushtons OK? | 7.5 hp, VFD, two 6-blade Rushton impellers, 14 in dia (D/T 0.33). Speed to suit. | Agitator order (longest lead item) |   |   |   |
| TQ-06 | Oxygen transfer point | ES-301 gives DO and air flow but no transfer rate. What OTR (or kLa) do you want us to design to, and at what air flow, back pressure and DO? | None carried. We can not put a number in the agitator data sheet until we have this. | Agitator, sparger |   |   |   |
| TQ-07 | Process air flow | What range should the air mass flow controller cover, and what are your reference conditions for a standard liter? What pressure will we see at the inlet filter? | MFC 0 to 1,500 SLPM, standard = 0 °C and 1 atm. | MFC, inlet filter |   |   |   |
| TQ-08 | Sparger | Sintered or drilled? Anything in the broth that would plug a fine sparger? | Sintered 316L element, 15 micron, replaceable. | Sparger |   |   |   |
| TQ-09 | Gaskets and O-rings | Please confirm elastomer after looking at your medium, antifoam, cleaning chemicals and steam. | Platinum-cured silicone throughout. | Gasket kit, probe ports, tank valve |   |   |   |
| TQ-10 | Chlorides | For our material sign-off: highest chloride, pH range and temperature on the product side, and the chloride in whatever goes through the jacket. Any bleach or other chlorinated cleaner? | Product contact 316L. Jacket, legs and insulation sheathing 304. | Plate order |   |   |   |
| TQ-11 | Probe ports | Confirm quantity, port type and probe insertion length. GA-01 P1 shows the probe belt 24 in above the bottom tangent line. What is the lowest volume at which the probes have to read? | Four 25 mm side ports and one sample valve at 24 in above bottom tangent line. | Shell nozzle cut-outs |   |   |   |
| TQ-12 | CIP spray | What flow and pressure can your CIP skid deliver at the vessel? One spray device or two? | One static spray ball at N4, 25 gpm. | Head nozzles |   |   |   |
| TQ-13 | Electrical supply | Confirm voltage, phase and the breaker we will be fed from. | 480 V / 3 ph / 60 Hz, single feed to our panel. | VFD, panel |   |   |   |
| TQ-14 | Controls interface | What does our PLC need to talk to at your end, and over what protocol? What do you want to be able to see and change from it? | Stand-alone PLC and HMI, Modbus TCP. | PLC order |   |   |   |
| TQ-15 | Height, route and feet | Overall height is 159 in with the top drive fitted. What clear height do you have, and what is the tightest opening from the dock to final position? We ship on its back on a skid with drive and shaft off, 58 in wide x 66 in high x 132 in long. Can a one-piece shaft (84 in below the mounting flange) … | Top drive. One-piece shaft. Feet adjustable ±1 in. | Agitator, legs |   |   |   |
| TQ-16 | Relief device | What is the highest pressure that any of your supplies could put on the shell if a regulator failed? Where does the relief discharge go? | 2 in rupture disc at N3, 45 psig (= shell MAWP), discharging to the room. | Head nozzles, relief sizing |   |   |   |

**Sheet: Nozzle schedule**

| Nozzle schedule, 26-1147-GA-01 Rev P1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Orientation in degrees clockwise seen from above. 0° on Rev P1 is arbitrary. Please tell us what 0° is in your room and give the orientation you want for each nozzle. |   |   |   |   |   |   |   |   |   |   |   |
| Size shown is our standard for the service. Please change it where your line is different. |   |   |   |   |   |   |   |   |   |   |   |
| Elevations are inches above the bottom tangent line (BTL). BTL is 34.5 in above finished floor. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Qty | Service | Size (P1) | Connection (P1) | Location | Orient. (P1) deg | Elev. above BTL (P1) in | Customer: size / connection | Customer: orientation deg | Customer: mates with (line no.) | Customer remarks |
| A1 | 1 | Agitator mounting flange | 6 in | Studded pad, by Moraine | Top head, center | - | - |   |   |   |   |
| M1 | 1 | Handway, hinged | 12 in | Clamp, by Moraine | Top head | 0 | - |   |   |   |   |
| G1 | 1 | Sight glass | 4 in | Tri-clamp | Top head | 45 | - |   |   |   |   |
| G2 | 1 | Light glass | 3 in | Tri-clamp | Top head | 315 | - |   |   |   |   |
| N1 | 1 | Process air to sparger | 1-1/2 in | Tri-clamp | Side shell | 180 | 6 |   |   |   |   |
| N2 | 1 | Exhaust gas to condenser | 2 in | Tri-clamp | Top head | 145 | - |   |   |   |   |
| N3 | 1 | Relief device | 2 in | Tri-clamp | Top head | 180 | - |   |   |   |   |
| N4 | 1 | CIP spray ball | 1-1/2 in | Tri-clamp | Top head | 80 | - |   |   |   |   |
| N5 | 1 | Spare | 1-1/2 in | Tri-clamp | Top head | 262 | - |   |   |   |   |
| N6 | 1 | Inoculum | 1-1/2 in | Tri-clamp | Top head | 235 | - |   |   |   |   |
| N7 | 1 | Medium / water fill | 2 in | Tri-clamp | Top head | 112 | - |   |   |   |   |
| N8 | 1 | Acid addition | 3/4 in | Tri-clamp | Top head | 270 | - |   |   |   |   |
| N9 | 1 | Base addition | 3/4 in | Tri-clamp | Top head | 292 | - |   |   |   |   |
| N10 | 1 | Antifoam addition | 3/4 in | Tri-clamp | Top head | 248 | - |   |   |   |   |
| N11 | 1 | Foam probe | 1-1/2 in | Tri-clamp | Top head | 92 | - |   |   |   |   |
| N12 | 1 | Vent pressure transmitter | 1-1/2 in | Tri-clamp | Top head | 210 | - |   |   |   |   |
| S1 | 1 | pH probe | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 330 | 24 |   |   |   |   |
| S2 | 1 | DO probe | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 345 | 24 |   |   |   |   |
| S3 | 1 | Temperature (RTD in well) | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 15 | 24 |   |   |   |   |
| S4 | 1 | Spare probe port | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 30 | 24 |   |   |   |   |
| S5 | 1 | Sample valve | 3/4 in | Tri-clamp | Side shell, probe belt | 0 | 24 |   |   |   |   |
| B1 | 1 | Bottom outlet, flush tank valve | 2 in | Tri-clamp | Bottom head, center | 0 | - |   |   |   |   |
| J1 | 1 | Jacket supply (from valve cluster) | 1-1/2 in | FNPT | Side shell | 165 | 48 |   |   |   |   |
| J2 | 1 | Jacket return (to valve cluster) | 1-1/2 in | FNPT | Bottom head | 195 | -6 |   |   |   |   |

**Sheet: Utility data**

| Utilities at the FV-301 tie-in points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Please give the conditions we will really see at the vessel, with your existing equipment running. Flow is what is left for FV-301, not the header total. |   |   |   |   |   |   |
| Utility | Pressure at tie-in | Temperature | Available to FV-301 | FV-301 peak demand | Tie-in size and connection | Customer remarks |
| Chilled glycol |   |   |   |   |   |   |
| Plant cooling water |   |   |   |   |   |   |
| Plant steam |   |   |   |   |   |   |
| Process air |   |   |   |   |   |   |
| Instrument air |   |   |   |   |   |   |
| Electrical |   |   |   |   |   |   |
| CIP supply |   |   |   |   |   |   |
| RO water / medium fill |   |   |   |   |   |   |

## 26-1147-GA-01 Rev P1.pdf

[Open the file](inputs/26-1147-GA-01%20Rev%20P1.pdf) · PDF, 14 KB

```
1,500 L, no gas
shaft
sparger
S1-S5
N1
J1
J2
B1
N5
M1
A1
34.5
74.0 STRAIGHT SIDE
159 OVERALL (DRIVE FITTED)
122 TO MOUNTING FLANGE
24
84 SHAFT
40.0 LEG CENTERS (44 OVER FEET)
42.0 ID
ELEVATION   (scale 1:19)
0°
90°
180°
270°
A1
M1
G1
G2
N1
N2
N3
N4
N5
N6
N7
N8
N9
N10
N11
N12
S1
S2
S3
S4
S5
J1
PLAN, TOP HEAD   (scale 1:13)
J2 is on the bottom head below J1. B1 is at center, under A1.
NOZZLE SCHEDULE
TAG
QTY
SERVICE
SIZE
CONNECTION
DEG
ELEV
A1
1
Agitator mounting flange
6 in
Studded pad
-
top
M1
1
Handway, hinged
12 in
Clamp
0
top
G1
1
Sight glass
4 in
Tri-clamp
45
top
G2
1
Light glass
3 in
Tri-clamp
315
top
N1
1
Process air to sparger
1-1/2 in
Tri-clamp
180
BTL +6
N2
1
Exhaust gas to condenser
2 in
Tri-clamp
145
top
N3
1
Relief device
2 in
Tri-clamp
180
top
N4
1
CIP spray ball
1-1/2 in
Tri-clamp
80
top
N5
1
Spare
1-1/2 in
Tri-clamp
262
top
N6
1
Inoculum
1-1/2 in
Tri-clamp
235
top
N7
1
Medium / water fill
2 in
Tri-clamp
112
top
N8
1
Acid addition
3/4 in
Tri-clamp
270
top
N9
1
Base addition
3/4 in
Tri-clamp
292
top
N10
1
Antifoam addition
3/4 in
Tri-clamp
248
top
N11
1
Foam probe
1-1/2 in
Tri-clamp
92
top
N12
1
Vent pressure transmitter
1-1/2 in
Tri-clamp
210
top
S1
1
pH probe
25 mm
Side port, G1-1/4 cap
330
BTL +24
S2
1
DO probe
25 mm
Side port, G1-1/4 cap
345
BTL +24
S3
1
Temperature (RTD in well)
25 mm
Side port, G1-1/4 cap
15
BTL +24
S4
1
Spare probe port
25 mm
Side port, G1-1/4 cap
30
BTL +24
S5
1
Sample valve
3/4 in
Tri-clamp
0
BTL +24
B1
1
Bottom outlet, flush tank valve
2 in
Tri-clamp
0
bottom
J1
1
Jacket supply (from valve cluster)
1-1/2 in
FNPT
165
BTL +48
J2
1
Jacket return (to valve cluster)
1-1/2 in
FNPT
195
BTL -6
DESIGN DATA
SHELL
JACKET
Design pressure
45 psig / full vacuum
75 psig
Design temperature
300 °F
320 °F
Material
SA-240 316L
SA-240 304
Volume / wetted area
2,000 L total
58 sq ft, dimple
Code
ASME VIII Div 1, U, NB
ASME VIII Div 1, U, NB
WEIGHTS
CONDITION
LB
Empty, with drive, cluster and insulation
3,600
Operating, 1,500 L broth
7,000
Flooded with water, 2,000 L
8,000
NOTES
1.  All dimensions in inches unless shown otherwise. Heads are 2:1 ellipsoidal.
2.  Preliminary, for customer comment. Not for fabrication.
3.  Nozzle orientation is clockwise seen from above. 0° is arbitrary until the customer
     gives plant north.
4.  Dimple jacket covers the bottom head and the shell up to 52 in above BTL.
5.  Insulation 2 in, fully welded 304 sheathing.
6.  Impellers: two 6-blade Rushton, 14 in dia, hub set screw and key. Four baffles, 3.8 in.
7.  Feet adjustable ±1 in.
8.  BTL = bottom tangent line. Elevations are from BTL unless dimensioned to floor.
9.  Ships on its back on a skid, drive and shaft removed: 58 W x 66 H x 132 L.
10. Valve cluster, condenser and filters not shown. Positions follow nozzle orientation.
11. Open items are in the Technical query list, Issue 1, 14 Sep 2026.
Moraine Sanitary Vessels, Inc.
Hartford, Wisconsin
GENERAL ARRANGEMENT, 2,000 L FERMENTER FV-301
Customer: Calico Ridge Microbials, LLC, Las Vegas NV     PO 4418
DRAWN
B. Dunn
DATE
11 Sep 2026
SHEET
1 of 1
DRAWING NO.
26-1147-GA-01
JOB
26-1147
REV
P1
```

## A-102 Fermentation room layout.pdf

[Open the file](inputs/A-102%20Fermentation%20room%20layout.pdf) · PDF, 5 KB

```
D-3  double door
6'-0" x 8'-0" clear
D-1  roll-up door, 10'-0" x 10'-0" clear
D-2  3'-0" x 7'-0"
D-4  3'-0" x 7'-0"
LOADING DOCK (grade level, forklift ramp)
WAREHOUSE / RECEIVING
clear height 16'-0", floor level, no steps to D-3
CENTRIFUGE ROOM
CF-1
harvest
tank
FV-201
500 L
FV-301
(new)
SF-101
50 L
CIP-1 skid
pump
shelf
(AF, acid,
base)
MT-1
medium
make-up
PP-2
UTILITY HEADERS, north wall: PCW, glycol, steam, process air, exhaust, relief vent
OPERATOR AISLE
operators stand here, panels face this aisle
FD-2
floor slopes 1/4 in per ft to FD-2
HV-301
harvest,
18" AFF
rigging path
24'-0"
18'-0"
6'-6"
7'-0"
8'-0" FV-201 to FV-301
N
NOTES
1.  Fermentation room clear height 14'-2" above
     finished floor at the FV-301 bay (underside of the
     sprinkler main, the lowest thing up there).
2.  Floor slab 6 in on grade, 4,000 psi, sealed epoxy.
     Sloped 1/4 in per ft to FD-2.
3.  Site elevation 2,030 ft.
4.  D-1, D-3 and the FV-301 bay line up. Straight run,
     no turns.
5.  FV-301 and its frame are shown dashed. Center is
     fixed by the headers and the drain.
6.  Keep 3 ft clear in front of PP-2.
7.  Seed line SD-101 and medium line RO-301 run
     overhead from the west, at about 10 ft.
Calico Ridge Microbials, LLC
Las Vegas, Nevada
FERMENTATION ROOM AND RECEIVING, EQUIPMENT LAYOUT
Field measured. Scale 1:44 on 11 x 17.
DRAWING
A-102
REV
3
DATE
20 Aug 2026
DRAWN
R. Carpenter
```

## ES-301 Rev B FV-301 fermenter spec.docx

[Open the file](inputs/ES-301%20Rev%20B%20FV-301%20fermenter%20spec.docx) · Word document, 40 KB

FV-301 Production Fermenter, 1,500 L working volume

| **Rev** | **Date**    | **By**    | **Change**                                                                                                                              |
|---------|-------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------|
| A       | 2 Jun 2026  | N. Rivera | First issue, sent out for quotes                                                                                                        |
| B       | 22 Jul 2026 | N. Rivera | Jacket design pressure, half batch turndown and SIP times added. Issued with PO 4418 to Moraine Sanitary Vessels, quote Q-26-0388 rev 2 |

#### 1. Service

1.1 FV-301 will make Bacillus spore concentrates (B. subtilis, B. licheniformis and B. amyloliquefaciens, all Biosafety Level 1) for grease interceptor, drain line and septic treatment products. It will run the same process as the existing 500 L fermenter FV-201, at three times the batch size.

1.2 Submerged, aerobic, stirred tank batch culture. One batch is about 30 h from inoculation to harvest, two batches a week. The medium is sterilized in the vessel.

1.3 Industrial sanitary construction. The product is not a drug or a food and cGMP documentation is not required.

1.4 The vessel will be installed indoors at the Las Vegas plant, 2,030 ft above sea level, in the bay next to FV-201. See drawing A-102.

#### 2. Capacity

2.1 Working volume 1,500 L. Total volume 2,000 L nominal, leaving room for gas hold-up and foam.

2.2 Turndown: the vessel shall also run a 600 L half batch with agitation, aeration, temperature control and all probes working.

2.3 Inoculum is 3% by volume, 45 L from seed fermenter SF-101 for a full batch.

#### 3. Design conditions

| **Item**                   | **Requirement**                                                  |
|----------------------------|------------------------------------------------------------------|
| Shell design               | 45 psig and full vacuum at 300 °F                                |
| Jacket design              | 75 psig at 320 °F                                                |
| Code                       | ASME Section VIII Division 1, U stamp, National Board registered |
| Fermentation temperature   | 30 to 42 °C, normal 37 °C, controlled to ±0.5 °C                 |
| Back pressure              | 0 to 10 psig, normal 5 psig                                      |
| Dissolved oxygen           | 30% of air saturation or higher at all times                     |
| Aeration                   | Up to 1.2 vvm, based on working volume                           |
| Sterilization in place     | 121 °C minimum for 30 min with a full charge of medium           |
| Heat-up, 25 °C to 121 °C   | 2.5 h or less, full batch                                        |
| Cool-down, 121 °C to 37 °C | 3 h or less, full batch                                          |

#### 4. Materials and finish

4.1 Product contact surfaces: 316L stainless steel, welds ground flush, 32 microinch Ra or better.

4.2 Non-contact parts: 304 stainless steel may be offered where the vendor finds it suitable.

4.3 Elastomers: vendor to propose, suitable for the medium, steam and cleaning chemicals in MF-014.

4.4 The vessel, sparger and all branches shall drain completely through the bottom outlet.

#### 5. Agitation and aeration

5.1 Top-entry agitator with variable speed drive. Single mechanical seal. Four baffles.

5.2 Vendor to select impellers and sparger to meet the dissolved oxygen requirement with the broth at its most demanding point.

5.3 Inlet air filter, 0.2 micron, steamable in place. Exhaust condenser on chilled glycol, then 0.2 micron exhaust filter.

#### 6. Instruments and controls

6.1 pH (one), dissolved oxygen (two, duty and standby), temperature (one in the vessel and one at the bottom outlet), vent pressure, foam, air flow, agitator speed and power.

6.2 Probes and fittings shall be interchangeable with those on FV-201 where possible. See the FV-201 instrument list.

6.3 Vendor's control panel with PLC and HMI. Batch data shall be recorded by the plant SCADA system.

#### 7. Cleaning

7.1 Clean in place through spray devices using the existing skid CIP-1 and the cycle in MF-014. No manual cleaning inside the vessel.

#### 8. Installation

8.1 Vessel on four legs with adjustable feet. Valve cluster, condenser and filters mounted on the vessel frame.

8.2 Vendor to deliver in as few pieces as the building will allow. Calico Ridge provides the rigger.

8.3 It shall be possible to remove the agitator drive, seal, shaft and impellers for repair with the vessel in place.

#### 9. Documents and tests

9.1 General arrangement drawing for approval before plate is cut. Final drawings, U-1 data report, material certificates, electrical drawings and PLC program with delivery.

9.2 Shop test with water: agitator, controls, hydrostatic test and spray coverage. Calico Ridge will witness.

## FV-201 batch export Jul-Aug 2026.xlsx

[Open the file](inputs/FV-201%20batch%20export%20Jul-Aug%202026.xlsx) · Excel workbook, 17 KB

**Sheet: Read me**

- FV-201 batch export, summer 2026
- Exported by A. Lopez, 10 Sep 2026, from Ignition historian. One row per hour, 10 min average.
- FV-201: 500 L working volume, 650 L total, two 6-blade Rushton impellers, drilled ring sparger.
- Batches are the current GT-7 blend at full size, all three released.
- Air flow: SLPM at 70 °F and 14.7 psia (that is how all our flow controllers are set up, 24.1 L/mol).
- Off-gas: O2 and CO2 are dry, after the condenser and sample dryer. Inlet air taken as 20.95 % O2 and 0.04 % CO2.
- Shaft power: from the drive, with the no-load reading for seal and gearbox already taken off.
- DO: % of air saturation, set at 5 psig back pressure before inoculation.
- Volume: 500 L taken as constant. Additions and sampling about cancel out.
- Viscosity: Brookfield LV, spindle 2, 60 rpm, at 37 °C.

**Sheet: 26-071**

| Batch 26-071   GT-7 blend   FV-201 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inoculated 14 Jul 2026. Elapsed time from inoculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elapsed h | Temp °C | pH | DO % | Agitator rpm | Shaft power kW | Air SLPM | Back pressure psig | Off-gas O2 % | Off-gas CO2 % | Base added kg (total) | Antifoam mL (total) | OD600 | Operator notes |
| 0 | 36.8 | 6.98 | 96 | 180 | 0.28 | 250 | 5 | 20.75 | 0.24 | 0.02 | 0 | 0.7 | inoculated 15 L from SF-101 |
| 1 | 36.8 | 7.04 | 94 | 180 | 0.29 | 250 | 4.9 | 20.75 | 0.24 | 0.05 | 0 | 0.8 |   |
| 2 | 37.1 | 6.95 | 96 | 180 | 0.3 | 250 | 5 | 20.75 | 0.24 | 0.07 | 0 | 1.1 |   |
| 3 | 37.1 | 7.01 | 95 | 180 | 0.28 | 250 | 5 | 20.75 | 0.24 | 0.1 | 0 | 1.2 |   |
| 4 | 36.9 | 6.99 | 91 | 180 | 0.28 | 250 | 5 | 20.58 | 0.41 | 0.12 | 0 | 1.7 |   |
| 5 | 37 | 7.01 | 89 | 180 | 0.28 | 250 | 5.1 | 20.27 | 0.73 | 0.16 | 0 | 2.3 |   |
| 6 | 36.9 | 7.03 | 84 | 180 | 0.28 | 250 | 5 | 19.78 | 1.22 | 0.2 | 0 | 3.5 |   |
| 7 | 37.1 | 6.98 | 76 | 230 | 0.56 | 350 | 5 | 19.65 | 1.37 | 0.26 | 0 | 5.4 |   |
| 8 | 36.8 | 7.02 | 59 | 280 | 1.01 | 350 | 5 | 18.97 | 2.07 | 0.34 | 0 | 8 |   |
| 9 | 36.8 | 7.02 | 48 | 280 | 0.94 | 500 | 5 | 19.04 | 1.97 | 0.43 | 25 | 11.8 | foam, AF shot |
| 10 | 37 | 6.97 | 35 | 330 | 1.5 | 500 | 5.1 | 18.53 | 2.52 | 0.55 | 25 | 16.7 |   |
| 11 | 36.9 | 7.04 | 42 | 330 | 1.4 | 600 | 5 | 18.54 | 2.51 | 0.69 | 50 | 22.5 | foam, AF shot |
| 12 | 36.9 | 6.97 | 38 | 345 | 1.61 | 600 | 5 | 18.25 | 2.76 | 0.85 | 50 | 27.9 |   |
| 13 | 37.3 | 6.98 | 33 | 345 | 1.6 | 600 | 5.1 | 18.12 | 2.89 | 1.01 | 75 | 32.9 | AF shot, air and rpm at max |
| 14 | 37.1 | 7.05 | 35 | 345 | 1.6 | 600 | 5.1 | 18.16 | 2.88 | 1.16 | 100 | 36.5 | AF shot |
| 15 | 36.8 | 6.95 | 36 | 345 | 1.6 | 600 | 4.9 | 18.22 | 2.79 | 1.32 | 100 | 39.5 |   |
| 16 | 36.9 | 6.95 | 44 | 330 | 1.4 | 600 | 4.9 | 18.75 | 2.25 | 1.45 | 125 | 41.1 |   |
| 17 | 36.8 | 6.99 | 39 | 330 | 1.52 | 500 | 5.1 | 18.71 | 2.3 | 1.56 | 125 | 42.3 | sample late, shift change |
| 18 | 36.9 | 7.08 | 48 | 280 | 0.92 | 500 | 5.1 | 19.1 | 1.9 | 1.65 | 125 | 42.9 |   |
| 19 | 36.8 | 7.18 | 57 | 280 | 0.99 | 350 | 5 | 18.82 | 2.2 | 1.74 | 125 | 43.4 |   |
| 20 | 37.1 | 7.24 | 61 | 280 | 1.02 | 350 | 5 | 19.15 | 1.86 | 1.81 | 125 | 43.7 | spores starting under scope |
| 21 | 37.1 | 7.39 | 65 | 230 | 0.55 | 350 | 5.1 | 19.47 | 1.56 | 1.87 | 125 | 44.2 |   |
| 22 | 36.9 | 7.41 | 77 | 230 | 0.6 | 250 | 5 | 19.25 | 1.77 | 1.92 | 125 | 43.8 |   |
| 23 | 36.9 | 7.58 | 80 | 230 | 0.62 | 250 | 4.9 | 19.54 | 1.49 | 1.97 | 125 | 43.9 |   |
| 24 | 37 | 7.66 | 82 | 180 | 0.28 | 250 | 5 | 19.81 | 1.2 | 2.02 | 125 | 43.4 |   |
| 25 | 37 | 7.74 | 85 | 180 | 0.28 | 250 | 4.9 | 19.99 | 1.03 | 2.06 | 125 | 42.8 |   |
| 26 | 37.2 | 7.8 | 88 | 180 | 0.29 | 250 | 5 | 20.16 | 0.86 | 2.09 | 125 | 42.1 | approx 80% free spores |
| 27 | 37.1 | 7.87 | 88 | 180 | 0.28 | 250 | 5.1 | 20.31 | 0.7 | 2.13 | 125 | 41.9 |   |
| 28 | 37.1 | 7.94 | 90 | 180 | 0.29 | 250 | 5 | 20.39 | 0.61 | 2.16 | 125 | 40.8 |   |
| 29 | 36.9 | 7.88 | 91 | 180 | 0.29 | 250 | 4.9 | 20.38 | 0.62 | 2.19 | 125 | 40.5 |   |
| 30 | 37 | 7.89 | 90 | 180 | 0.28 | 250 | 5 | 20.39 | 0.6 | 2.22 | 125 | 40.5 | cooled, to harvest |

**Sheet: 26-074**

| Batch 26-074   GT-7 blend   FV-201 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inoculated 28 Jul 2026. Elapsed time from inoculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elapsed h | Temp °C | pH | DO % | Agitator rpm | Shaft power kW | Air SLPM | Back pressure psig | Off-gas O2 % | Off-gas CO2 % | Base added kg (total) | Antifoam mL (total) | OD600 | Operator notes |
| 0 | 36.8 | 7 | 97 | 180 | 0.29 | 250 | 5 | 20.75 | 0.25 | 0.02 | 0 | 0.7 | inoculated 15 L from SF-101 |
| 1 | 37 | 7.03 | 97 | 180 | 0.28 | 250 | 5 | 20.75 | 0.24 | 0.05 | 0 | 0.7 |   |
| 2 | 36.9 | 6.97 | 96 | 180 | 0.29 | 250 | 5.1 | 20.75 | 0.24 | 0.07 | 0 | 0.9 |   |
| 3 | 37 | 7.01 | 96 | 180 | 0.29 | 250 | 5 | 20.75 | 0.25 | 0.1 | 0 | 1 |   |
| 4 | 37.2 | 7.02 | 96 | 180 | 0.29 | 250 | 5.1 | 20.75 | 0.24 | 0.12 | 0 | 1.4 |   |
| 5 | 37 | 6.95 | 94 | 180 | 0.29 | 250 | 4.9 | 20.56 | 0.44 | 0.15 | 0 | 1.7 |   |
| 6 | 37.1 | 6.96 | 89 | 180 | 0.28 | 250 | 5 | 20.23 | 0.78 | 0.18 | 0 | 2.6 |   |
| 7 | 37 | 6.99 | 84 | 230 | 0.62 | 250 | 5.1 | 19.72 | 1.29 | 0.22 | 0 | 3.9 |   |
| 8 | 36.9 | 6.96 | 75 | 230 | 0.55 | 350 | 5 | 19.5 | 1.51 | 0.28 | 0 | 5.7 |   |
| 9 | 37 | 7.01 | 59 | 280 | 1.01 | 350 | 4.9 | 18.87 | 2.13 | 0.36 | 25 | 8.6 | foam, AF shot |
| 10 | 37.1 | 6.94 | 47 | 280 | 0.93 | 500 | 5 | 18.87 | 2.14 | 0.46 | 25 | 12.7 |   |
| 11 | 37.2 | 6.96 | 38 | 330 | 1.51 | 500 | 5 | 18.34 | 2.71 | 0.58 | 50 | 18 | foam, AF shot |
| 12 | 37.2 | 6.95 | 39 | 330 | 1.39 | 600 | 5 | 18.29 | 2.75 | 0.72 | 50 | 24.1 |   |
| 13 | 36.9 | 6.99 | 37 | 345 | 1.59 | 600 | 5 | 17.99 | 3.02 | 0.87 | 50 | 30.3 |   |
| 14 | 37.1 | 6.97 | 33 | 345 | 1.61 | 600 | 4.9 | 17.89 | 3.12 | 1.03 | 75 | 35.5 | AF shot, air and rpm at max |
| 15 | 37 | 6.97 | 36 | 345 | 1.59 | 600 | 4.9 | 18.02 | 3.01 | 1.19 | 100 | 39.7 | AF shot |
| 16 | 36.9 | 7.01 | 36 | 345 | 1.59 | 600 | 5 | 18.05 | 2.95 | 1.34 | 100 | 42.6 |   |
| 17 | 37 | 7.04 | 45 | 330 | 1.39 | 600 | 5 | 18.5 | 2.52 | 1.47 | 125 | 44.5 |   |
| 18 | 37 | 7.01 | 40 | 330 | 1.53 | 500 | 5 | 18.54 | 2.5 | 1.58 | 125 | 45.8 |   |
| 19 | 36.8 | 7.06 | 48 | 280 | 0.91 | 500 | 5.1 | 19.01 | 2.02 | 1.68 | 125 | 46.3 |   |
| 20 | 36.9 | 7.18 | 54 | 280 | 0.93 | 500 | 5 | 19.31 | 1.7 | 1.76 | 125 | 46.8 | spores starting under scope |
| 21 | 36.9 | 7.31 | 63 | 280 | 1.02 | 350 | 5 | 19.05 | 1.97 | 1.83 | 125 | 47.1 |   |
| 22 | 36.8 | 7.36 | 73 | 230 | 0.56 | 350 | 5 | 19.4 | 1.62 | 1.89 | 125 | 47.2 |   |
| 23 | 37 | 7.43 | 76 | 230 | 0.56 | 350 | 5 | 19.67 | 1.33 | 1.95 | 125 | 46.9 |   |
| 24 | 37.2 | 7.53 | 80 | 230 | 0.61 | 250 | 4.9 | 19.43 | 1.6 | 1.99 | 125 | 46.5 |   |
| 25 | 37.1 | 7.64 | 81 | 230 | 0.61 | 250 | 5.1 | 19.69 | 1.32 | 2.04 | 125 | 46.3 |   |
| 26 | 37 | 7.75 | 85 | 180 | 0.29 | 250 | 5.1 | 19.94 | 1.08 | 2.08 | 125 | 45.8 | approx 80% free spores |
| 27 | 36.8 | 7.8 | 86 | 180 | 0.3 | 250 | 5.1 | 20.1 | 0.89 | 2.11 | 125 | 44.9 |   |
| 28 | 37.1 | 7.86 | 89 | 180 | 0.29 | 250 | 5 | 20.25 | 0.75 | 2.15 | 125 | 44.6 |   |
| 29 | 36.8 | 7.88 | 91 | 180 | 0.29 | 250 | 5 | 20.38 | 0.62 | 2.18 | 125 | 44.3 |   |
| 30 | 37 | 7.89 | 91 | 180 | 0.28 | 250 | 5 | 20.38 | 0.62 | 2.21 | 125 | 43.6 | cooled, to harvest |

**Sheet: 26-078**

| Batch 26-078   GT-7 blend   FV-201 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inoculated 18 Aug 2026. Elapsed time from inoculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elapsed h | Temp °C | pH | DO % | Agitator rpm | Shaft power kW | Air SLPM | Back pressure psig | Off-gas O2 % | Off-gas CO2 % | Base added kg (total) | Antifoam mL (total) | OD600 | Operator notes |
| 0 | 37.1 | 6.97 | 96 | 180 | 0.29 | 250 | 5 | 20.75 | 0.24 | 0.02 | 0 | 0.7 | inoculated 15 L from SF-101 |
| 1 | 37.1 | 7.02 | 94 | 180 | 0.28 | 250 | 5 | 20.75 | 0.24 | 0.05 | 0 | 0.9 |   |
| 2 | 37.2 | 6.96 | 95 | 180 | 0.29 | 250 | 5.1 | 20.75 | 0.24 | 0.07 | 0 | 1.1 |   |
| 3 | 36.9 | 6.97 | 96 | 180 | 0.29 | 250 | 5.1 | 20.75 | 0.24 | 0.1 | 0 | 1.2 |   |
| 4 | 37.1 | 6.96 | 92 | 180 | 0.29 | 250 | 5 | 20.57 | 0.42 | 0.12 | 0 | 1.8 |   |
| 5 | 36.8 | 6.94 | 87 | 180 | 0.3 | 250 | 5 | 20.24 | 0.77 | 0.16 | 0 | 2.4 |   |
| 6 | 36.8 | 7.04 | 81 | 180 | 0.28 | 250 | 5.1 | 19.75 | 1.25 | 0.2 | 0 | 3.6 |   |
| 7 | 36.9 | 6.97 | 76 | 230 | 0.55 | 350 | 5 | 19.56 | 1.45 | 0.26 | 0 | 5.6 | DO probe drifted, swapped to spare |
| 8 | 36.8 | 6.95 | 57 | 280 | 1.01 | 350 | 5.1 | 18.88 | 2.14 | 0.34 | 0 | 8.2 |   |
| 9 | 36.9 | 6.96 | 46 | 280 | 0.94 | 500 | 5.1 | 19 | 2.01 | 0.43 | 25 | 12.2 | foam, AF shot |
| 10 | 37.1 | 7.01 | 35 | 330 | 1.52 | 500 | 4.9 | 18.38 | 2.67 | 0.56 | 25 | 17.5 |   |
| 11 | 37.2 | 6.95 | 41 | 330 | 1.4 | 600 | 4.9 | 18.4 | 2.63 | 0.7 | 50 | 23 | foam, AF shot |
| 12 | 37.1 | 6.97 | 36 | 345 | 1.6 | 600 | 5 | 18.14 | 2.91 | 0.85 | 50 | 29.1 |   |
| 13 | 37.5 | 6.96 | 34 | 345 | 1.6 | 600 | 5 | 18.02 | 2.99 | 1.01 | 75 | 33.8 | AF shot, air and rpm at max |
| 14 | 36.8 | 6.96 | 37 | 345 | 1.61 | 600 | 5 | 18.12 | 2.91 | 1.17 | 100 | 37.8 | AF shot |
| 15 | 37 | 7.03 | 36 | 345 | 1.59 | 600 | 5 | 18.19 | 2.85 | 1.32 | 100 | 40.9 |   |
| 16 | 36.9 | 7.06 | 44 | 330 | 1.4 | 600 | 5 | 18.65 | 2.36 | 1.45 | 125 | 42.5 |   |
| 17 | 37 | 6.99 | 39 | 330 | 1.52 | 500 | 5.1 | 18.66 | 2.36 | 1.56 | 125 | 43.7 |   |
| 18 | 37 | 7.12 | 46 | 280 | 0.93 | 500 | 5 | 19.05 | 1.95 | 1.66 | 125 | 44.6 |   |
| 19 | 36.9 | 7.22 | 57 | 280 | 1.01 | 350 | 4.9 | 18.76 | 2.28 | 1.74 | 125 | 45.1 |   |
| 20 | 37.1 | 7.28 | 62 | 280 | 1.01 | 350 | 5 | 19.13 | 1.9 | 1.81 | 125 | 45.3 | spores starting under scope |
| 21 | 36.9 | 7.37 | 67 | 230 | 0.55 | 350 | 4.9 | 19.44 | 1.57 | 1.87 | 125 | 45.6 |   |
| 22 | 37 | 7.45 | 78 | 230 | 0.61 | 250 | 5 | 19.22 | 1.78 | 1.92 | 125 | 45.2 |   |
| 23 | 37.1 | 7.58 | 79 | 230 | 0.61 | 250 | 5.1 | 19.52 | 1.48 | 1.97 | 125 | 45 |   |
| 24 | 36.8 | 7.61 | 82 | 180 | 0.28 | 250 | 5 | 19.76 | 1.26 | 2.01 | 125 | 44.7 |   |
| 25 | 36.8 | 7.7 | 84 | 180 | 0.29 | 250 | 5 | 19.96 | 1.05 | 2.05 | 125 | 44.3 |   |
| 26 | 36.9 | 7.81 | 86 | 180 | 0.3 | 250 | 5.1 | 20.14 | 0.87 | 2.09 | 125 | 43.7 | approx 80% free spores |
| 27 | 37.2 | 7.88 | 88 | 180 | 0.3 | 250 | 5 | 20.29 | 0.71 | 2.12 | 125 | 43.3 |   |
| 28 | 37 | 7.87 | 90 | 180 | 0.28 | 250 | 4.9 | 20.4 | 0.61 | 2.15 | 125 | 42.9 |   |
| 29 | 37.2 | 7.93 | 89 | 180 | 0.28 | 250 | 5 | 20.38 | 0.61 | 2.19 | 125 | 42 |   |
| 30 | 36.8 | 7.92 | 89 | 180 | 0.3 | 250 | 5 | 20.38 | 0.61 | 2.22 | 125 | 41.9 | cooled, to harvest |

**Sheet: Offline**

| Offline samples, all three batches |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Batch | Elapsed h | Viscosity cP | Total solids g/L | Wet cell + solids % v/v (spun) | Total count CFU/mL | Spores CFU/mL |
| 26-071 | 0 | 2 | 21 | 2 | 4.1E+07 | - |
| 26-071 | 8 | 6 | 23 | 6 | 1.2E+09 | - |
| 26-071 | 14 | 17 | 31 | 14 | 8.8E+09 | &lt;1E+05 |
| 26-071 | 20 | 14 | 30 | 13 | 7.9E+09 | 1.6E+09 |
| 26-071 | 30 | 9 | 27 | 11 | 6.4E+09 | 5.2E+09 |
| 26-074 | 0 | 2 | 22 | 2 | 3.8E+07 | - |
| 26-074 | 8 | 7 | 24 | 6 | 1.4E+09 | - |
| 26-074 | 14 | 21 | 34 | 16 | 9.9E+09 | &lt;1E+05 |
| 26-074 | 20 | 16 | 32 | 14 | 8.7E+09 | 1.9E+09 |
| 26-074 | 30 | 10 | 28 | 12 | 7.1E+09 | 6.0E+09 |
| 26-078 | 0 | 2 | 21 | 2 | 4.4E+07 | - |
| 26-078 | 8 | 6 | 23 | 6 | 1.2E+09 | - |
| 26-078 | 14 | 18 | 32 | 15 | 9.2E+09 | &lt;1E+05 |
| 26-078 | 20 | 15 | 31 | 14 | 8.2E+09 | 1.7E+09 |
| 26-078 | 30 | 9 | 27 | 11 | 6.8E+09 | 5.6E+09 |

## FV-201 instrument list and spares.xlsx

[Open the file](inputs/FV-201%20instrument%20list%20and%20spares.xlsx) · Excel workbook, 7 KB

**Sheet: FV-201 instruments**

| FV-201 instrument list and stores stock |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Maintenance, rev. Jun 2026. Anything new on FV-301 should use the same parts where it can, so the spares fit both tanks. |   |   |   |   |   |   |   |
| Tag | Instrument | Model / type | Process connection | Insertion / range | Signal | On hand in stores | Notes |
| AE-201A | pH probe, gel, steam sterilizable | 12 mm glass, PG13.5 head | 25 mm side port, G1-1/4 cap, 15° down | 120 mm | digital to transmitter | 3 | changed every 10 to 12 cooks |
| AE-201B | DO probe, optical | 12 mm, PG13.5 head | 25 mm side port, G1-1/4 cap, 15° down | 120 mm, 0 to 300 % air sat. | digital to transmitter | 2 |   |
| AE-201C | DO probe, second | 12 mm, PG13.5 head | 25 mm side port, G1-1/4 cap, 15° down | 120 mm | digital to transmitter | 0 | put in 2025 in the spare port, has already saved one batch |
| TE-201A | RTD, Pt100 Class A, control | in thermowell | 25 mm side port, G1-1/4 cap | 120 mm well, 0 to 150 °C | 4-20 mA | 1 |   |
| TE-201B | RTD, Pt100 Class A, bottom outlet | surface clamp on outlet valve body | none | 0 to 150 °C | 4-20 mA | 1 | coldest spot. Cook timer runs off the lower of TE-201A and B. |
| PT-201 | Vent pressure | flush diaphragm | 1-1/2 in tri-clamp | -15 to 60 psig | 4-20 mA | 1 |   |
| LSH-201 | Foam probe | conductivity rod | 1-1/2 in tri-clamp | 12 in rod, trim to fit | relay | 1 |   |
| FIC-201 | Air mass flow controller | thermal | inline, 1 in | 0 to 750 SLPM, 70 °F / 14.7 psia | 4-20 mA | 0 |   |
| ST-201 | Agitator drive | VFD, 208 V 3 ph | - | 0 to 400 rpm | EtherNet/IP | 0 | power and speed logged |
| XV-201 | Sample valve | steamable, 3/4 in | 3/4 in tri-clamp | - | manual | 1 |   |
| CP-201 | Control panel | CompactLogix L33ER, 10 in HMI | - | - | EtherNet/IP | 0 | moved over from the old panel in 2024 |
| SCADA | Plant SCADA | Ignition 8.1, server in QC office | - | - | EtherNet/IP to the PLC tags | 0 | trends, alarms, batch export. Setpoints can be written from SCADA. Start, stop and valve overrides only at the panel HMI. No Modbus devices on the network. |
| gaskets | Tri-clamp gaskets and O-rings | EPDM, peroxide cured, black, FDA | 3/4 to 4 in | - | - | 2 kits | silicone ones went gummy from caustic and steam in 2023, do not re-order |

## MF-014 Rev 6 GT-7 medium and cleaning chemicals.pdf

[Open the file](inputs/MF-014%20Rev%206%20GT-7%20medium%20and%20cleaning%20chemicals.pdf) · PDF, 67 KB

```
--- page 1 of 2 ---
Calico Ridge Microbials, LLC    MF-014 Rev 6
MF-014  GT-7 Medium and Cleaning Chemicals
Rev 6    Effective 3 Aug 2026    Prepared by A. Lopez    Approved by D. Burke
1. Medium, per liter of finished broth
Ingredient
g/L
500 L batch
Notes
Defatted soy flour, 200 mesh
18
9.0 kg
does not dissolve, stays as fine solids
Corn steep powder
6
3.0 kg
Glucose monohydrate
25
12.5 kg
half at start, half at hour 8, sterilized 
apart
Ammonium sulfate
3.0
1.5 kg
Dipotassium phosphate
2.0
1.0 kg
Sodium chloride
1.0
500 g
Magnesium sulfate heptahydrate
0.5
250 g
Calcium chloride dihydrate
0.5
250 g
for sporulation
Manganese sulfate monohydrate
0.05
25 g
for sporulation
Antifoam
0.2 to 0.3
100 to 150 mL
polypropylene glycol type, 2,000 MW. No 
mineral or vegetable oil, no silicone.
RO water
to volume
chloride under 5 mg/L
pH is brought to 7.0 before the cook. During the run pH is held at 6.8 to 7.2 with 25% ammonium hydroxide 
or 10% phosphoric acid, then let go after the peak. It normally drifts up to about 8.
2. Cook
The medium is sterilized in the fermenter with the agitator running. Set point 122 °C. The 30 minute timer 
starts when the lowest temperature reading in the vessel passes 121.0 °C and starts over if it drops below. 
Open the vent until all the air is out, then close it down.
3. Cleaning cycle (CIP-1), after every batch
Step
Chemical
Strength
Temperature
Time
1 Pre-rinse
RO reject water
-
ambient
5 min
2 Caustic wash
Sodium hydroxide
2% w/w
160 to 170 °F
30 min
3 Rinse
RO water
-
ambient
5 min
4 Acid wash
Phosphoric / nitric blend
1% w/w
130 °F
15 min
5 Final rinse
RO water
-
ambient
5 min, to 
neutral
6 Sanitize (only if idle over 3 
days)
Peracetic acid
150 ppm
ambient
10 min
Bleach and other chlorinated cleaners are for floors and drains only. Never put them in a stainless tank, hose 
or the CIP skid.
MF-014 GT-7 medium and cleaning chemicals    Page 1

--- page 2 of 2 ---
Calico Ridge Microbials, LLC    MF-014 Rev 6
4. Typical chloride in plant liquids
Liquid
Chloride, mg/L
Sampled
RO water
under 5
monthly
RO reject water
210
Jul 2026
PCW closed loop
40
Jul 2026
Chilled glycol, 30%
25
Jul 2026
Boiler condensate
under 5
Jul 2026
Cooling tower basin (tower side of HX-2 only)
380
Jul 2026
MF-014 GT-7 medium and cleaning chemicals    Page 2
```

## Utility survey fermentation room Aug 2026.xlsx

[Open the file](inputs/Utility%20survey%20fermentation%20room%20Aug%202026.xlsx) · Excel workbook, 10 KB

**Sheet: Survey**

| Utility survey, fermentation room |   |   |   |   |   |
|---|---|---|---|---|---|
| Calico Ridge Microbials, Las Vegas NV   \|   H. Smith, Maintenance   \|   Readings taken 11 to 13 Aug 2026, afternoons, outside 106 to 109 °F |   |   |   |   |   |
| Readings are at the FV-301 bay, at the capped tees on the north wall, unless it says otherwise. Barometer in the room 13.7 psia. |   |   |   |   |   |
| Utility | Source | Pressure | Temperature | Capacity | Notes |
| Chilled glycol | CH-1 air-cooled chiller, 30% propylene glycol | 42 psig supply, 20 psig return | 45 °F supply | 15 ton nameplate at 95 °F ambient. 12.4 ton at 110 °F per the maker's table. Pump good for 45 gpm at this bay. | Use the 110 °F number, we live here. See Loads. |
| Plant cooling water (PCW) | Closed loop off HX-2, tower on the other side | 38 psig supply, 22 psig return | 88 °F supply worst day of August, about 70 °F in January | 60 ton exchanger, 60 gpm at this bay | Closed loop with inhibitor, NOT tower water. Same loop FV-201 uses first after a cook, then we switch to glycol at about 120 °F. FV-201 jacket gets an air blow to the glycol return before PCW or steam goes back in, otherwise the loops mix. |
| Plant steam | B-1 boiler, 20 BHP | 35 psig after PRV-12 | 279 °F | 640 lb/h usable with our feedwater | PSV after PRV-12 is set at 50 psig. Boiler header runs 90 psig. See Loads. |
| Process air | C-1 screw compressor, oil-free, with dryer and carbon bed | 60 psig after PCV-7 | 75 to 90 °F | 118 scfm measured | Header ahead of PCV-7 sits at 110 psig. No relief valve after PCV-7 today. |
| Instrument air | Same compressor | 90 psig | ambient | included in process air number | -40 °F dew point |
| Power | Panel PP-2, east end of north wall | - | - | 208Y/120 V, 3 ph, 4 wire, 60 Hz | No 480 V in the building. Open 60 A 3-pole space, positions 14-16-18, ours for FV-301. |
| CIP | CIP-1 skid, single pass or recirc | 35 psig at the hose end | up to 170 °F | 35 gpm at the hose end, return pump 45 gpm | Measured with the 25 ft hose on. |
| RO water | RO-1 and day tank | 40 psig | 72 to 80 °F | 20 gpm from day tank | Medium is made up in MT-1 and pumped over on the same line. |

**Sheet: Loads**

| What is already on each system |   |   |   |   |
|---|---|---|---|---|
| Worst case with FV-201 running and the packaging room going. |   |   |   |   |
| System | User | Load | Unit | When |
| Chilled glycol | FV-201 jacket, peak of fermentation | 2.1 | ton | about hour 12 to 16 |
| Chilled glycol | FV-201 exhaust condenser | 0.4 | ton | whole run |
| Chilled glycol | Seed lab cold box and SF-101 | 1 | ton | always |
| Process air | FV-201 at full air | 21.2 | scfm | peak of fermentation |
| Process air | Packaging, valve actuators, blow-off | 18 | scfm | day shift |
| Plant steam | FV-201 heat-up and sterilize | 130 | lb/h | once or twice a week, 2 to 3 h |
| Plant steam | CIP-1 tank heater | 60 | lb/h | most mornings |
| PCW | FV-201 cool-down | 20 | ton | short, right after a cook. We don't cook both tanks at once. |

**Sheet: FV-301 tie-ins**

| Lines ready or planned for FV-301 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sizes are at the end that meets the new tank. AFF = above finished floor. Walls as on drawing A-102. |   |   |   |   |   |   |
| Line no. | Service | Size | End | Comes from | Height AFF | Notes |
| GLS-301 / GLR-301 | Chilled glycol supply / return | 1-1/2 in | FNPT, ball valve | North wall | 72 in | capped tees |
| CWS-301 / CWR-301 | PCW supply / return | 2 in | FNPT, ball valve | North wall | 66 in | capped tees |
| PS-301 | Steam | 1-1/2 in | FNPT, gate valve | North wall | 84 in | drip leg already there |
| CR-301 | Condensate return | 1 in | FNPT | North wall | 12 in | gravity to condensate pot |
| PA-301 | Process air | 1-1/2 in | Tri-clamp | North wall | 84 in | 60 psig |
| EX-301 | Exhaust after Moraine's condenser and filter | 2 in | Tri-clamp | North wall | 120 in | goes through the roof |
| RV-301 | Relief vent | 3 in | Tri-clamp | North wall | 126 in | separate stack, open above the roof, sloped to a drip pot. Building inspector wants no relief into the room. |
| CIPS-301 | CIP supply hose | 1-1/2 in | Tri-clamp | West side, CIP-1 | hose | 25 ft hose, can split with a tee at the top head |
| CIPR-301 | CIP return | 2 in | Tri-clamp | East side | 18 in | swing elbow on the harvest line |
| SD-101 | Seed transfer from SF-101 | 1 in | Tri-clamp | West side | overhead | steamed through before and after. Pushed over with sterile air. |
| RO-301 | Medium and RO fill | 1-1/2 in | Tri-clamp | West side | overhead | from MT-1 / RO-1 |
| HV-301 | Harvest to centrifuge room | 2 in | Tri-clamp | East wall | 18 in | hose, 6 ft |
| no number | Acid, base, antifoam | 3/4 in | Tri-clamp with 3/8 in hose barb | West side | pump shelf | bottle, tubing and fitting go through the autoclave together, same as FV-201 |
