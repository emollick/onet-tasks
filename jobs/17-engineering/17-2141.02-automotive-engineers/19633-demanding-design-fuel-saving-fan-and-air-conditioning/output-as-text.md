# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-42\_Nassau\_alternative\_C\_layout.dxf

[Open the file](output/TR-42_Nassau_alternative_C_layout.dxf) · CAD drawing (DXF), 163 KB

```
Drawing with 379 objects on the layers 0, Defpoints, FRAME, CAB, DOOR, KEEPOUT_ACCESS, KEEPOUT_HOT, EXHAUST, HOSES, COUPLING, COOLING, CENTRE, DIM, TEXT, TITLE, HATCH, NEW_PARTS, NEW_LINES, NEW_AIR, COMES_OFF, TRAILER, TRAILER_CLEAR, NEW_DIM, NEW_TEXT
Text in the drawing:
A/C, air and
electrical coil bracket
REAR DOOR, glazed
WALKWAY, keep clear
STACK GUARD
175 clear of guard, hot
BEACON
A   REAR OF CAB, LOOKING FORWARD
STACK
FIFTH WHEEL PIVOT
COIL BRACKET (below 1650)
CAB BACK WALL
WALKWAY, keep clear
DECK EDGE
B   PLAN AT BACK OF CAB, FORWARD UP
Coupler plate at travel height
CAB
Wall is flat from 1200 to 2870
C   RIGHT SIDE, FORWARD TO RIGHT
Fan 660 dia in 682 ring
D   FRONT STACK, FROM ENGINE SIDE
CONDENSER GF-16, COMES OFF
CHARGE AIR COOLER
RADIATOR
FAN
118
FRONT OF ENGINE
SECTION, AIR FLOW LEFT TO RIGHT
NOTES FROM 42-9107 (note 2 changed)
1. Millimetres. Full size in model space. Zero is truck centreline and ground,
   unladen, production tyres at pressure.
2. Trailer and generator set sizes are from NSS-EQ-2026-14 rev B, 4.3.
3. Cab back wall takes M8 rivet nuts anywhere in the flat, 40 kg maximum per item.
4. Cab tilts forward 52 degrees for service. Lines from cab to frame need a slack loop.
5. Compressor is at right front of engine. Cab A/C box is on the front wall, inside.
6. Stack guard reaches 210 C on the surface during a DPF regeneration.
7. Coil bracket carries trailer air, electrical and reefer plug lines. It stays.
TROUT RIVER TRUCK & EQUIPMENT CO.
Jacksonville, Florida.   Drawn on envelope 42-9107 rev C.
TR-42 Nassau fuel package, alternative C, concept layout
Drawing no. to be assigned
CONCEPT, not for build
Drawn by
12 Dec 2026
Scale 1:10 on A0, 1:20 on A2
Sheet 1 of 1
CONDENSER GT-RC100S
air out at rear face
3000 height limit (Nassau 4.1)
1
3
1
GENERATOR SET turned 36 deg
corner passes the condenser
R1827: corner + 100
R1727: generator set corner
R1586: dry van corner
E
GENERATOR
SET, coupled
straight
CONTAINER
DRY VAN face
corner at 36 deg
to compressor, right front of engine; slack loop at cab tilt pivot
1
3
4
5
6
2  Compressor VX-170 replaces FX-163. Right front of engine, same mount and pulley. Not drawn on the envelope.
5  Fan clutch HX-60, belt fan and 1.20 pulley stay. The A/C input to the fan comes off in the ECU.
6  New seal round the charge air cooler, where the condenser closed the gap to the grille.
CAB BACK WALL
CONDENSER
isolator
GENERATOR SET
CORNER
8 left over
E   CLOSEST APPROACH, PLAN, 4 x SIZE (1:5 ON A2), FORWARD TO RIGHT
WHAT CHANGES

Part
On
Off
1
Condenser, two fans
GT-RC100S, back of cab
-
2
Compressor
VX-170
FX-163
3
A/C lines, two
New, with slack loop
Front stack lines
4
Front condenser
-
GF-16
5
Fan clutch, belt fan
Stay
A/C fan input (ECU)
6
Charge air cooler seal
New
-
ROOM LEFT ROUND THE CONDENSER, mm
To
Left
Needed
Generator set corner, turning
108
100
Dry van corner, turning
249
100
Door and walkway edge
70
60 air
Stack guard hot zone
75
60 air
Coil bracket below
150
0
Wall load: 23 kg on 40 kg
17 kg
0
CHECK BEFORE BUILD
a. Pivot to cab wall on five trucks. The
    drawing says 2050, which leaves 8.
    Under 2043 the unit does not go in.
b. Lines drop in the 25 wide lane between
    coil bracket and hot zone, one behind
    the other. Sleeve both.
c. Ports, fans and isolators are placed by
    eye. Take holes from the Gulfmark drawing.
d. Nothing may stick out past the rear
    face of the unit.
```

## TR-42\_Nassau\_alternative\_C\_layout.pdf

[Open the file](output/TR-42_Nassau_alternative_C_layout.pdf) · PDF, 853 KB

1 drawn or scanned page (853 KB).

## TR-42\_Nassau\_calculations.xlsx

[Open the file](output/TR-42_Nassau_calculations.xlsx) · Excel workbook, 506 KB

**Sheet: Summary**

| TR-42 fuel package for Nassau: alternatives on one basis |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every alternative runs on the same engine map, logged duty, yearly hours and hot day. Change yellow cells on Configs, Inputs or Parts and this page follows. |   |   |   |   |   |   |   |   |   |
|   | Today | Alternative A | Alternative B | Alternative C | Alternative D | Try |   |   |   |
|   | Today's truck | A. Viscous fan clutch | B. Electric fans | C. Condenser behind the cab | D. Electric A/C compressor | Try your own |   |   |   |
| Fan drive, condenser, compressor, alternator | FD-0, CN-0, CP-0, AL-0 | FD-1, CN-0, CP-1, AL-0 | FD-2, CN-0, CP-1, AL-0 | FD-0, CN-2, CP-1, AL-0 | FD-0, CN-2, CP-2, AL-1 | FD-0, CN-2, CP-1, AL-1 |   |   |   |
| Fuel, gallons per engine hour | 2.6066 | 2.4792 | 2.4479 | 2.4328 | 2.4583 | 2.4328 |   |   |   |
| Fuel saved against today | 0 | 0.0489 | 0.0609 | 0.0667 | 0.0569 | 0.0667 |   |   |   |
| Gallons saved per truck per year | 0 | 458.426 | 571.358 | 625.791 | 533.973 | 625.791 |   |   |   |
| Limiting ambient, C (43 needed) | 44.3065 | 41.6772 | 22.6571 | 50.1266 | 50.1266 | 50.1266 |   |   |   |
| Condensing temperature, hot day, C (68 limit) | 67.1553 | 66.927 | 66.1256 | 66.1236 | 64.8007 | 66.1236 |   |   |   |
| Alternator margin at idle, hot night, A | 21.45 | 20.65 | 9.6655 | 9.45 | -92.6314 | 29.2 |   |   |   |
| Net added parts, USD (cap 1,250) | 0 | 800 | 1527 | 1060 | 2160 | 1245 |   |   |   |
| Longest lead time, weeks | 0 | 10 | 9 | 8 | 14 | 8 |   |   |   |
| Pass or fail |   |   |   |   |   |   |   |   |   |
| Fuel floor, 6 % | reference | FAIL | PASS | PASS | FAIL | PASS |   |   |   |
| Engine cooling | PASS | FAIL | FAIL | PASS | PASS | PASS |   |   |   |
| A/C high side | PASS | PASS | PASS | PASS | PASS | PASS |   |   |   |
| A/C at idle, electrical | PASS | PASS | PASS | PASS | FAIL | PASS |   |   |   |
| Fit | PASS | PASS | PASS | PASS | PASS | PASS |   |   |   |
| Cost | PASS | PASS | FAIL | PASS | FAIL | PASS |   |   |   |
| All requirements | reference | FAIL | FAIL | PASS | FAIL | PASS |   |   |   |
| Other arrangements looked at |   |   |   |   |   |   |   |   |   |
| Arrangement | Parts | Fuel saved | Limiting ambient, C | Condensing, C | Alternator margin at idle, A | Net added parts, USD | Fit | All requirements | What stops it |
| C on the cab roof | FD-0, CN-1, CP-1, AL-0 | 0.0662 | 50.1266 | 61.7796 | 8.45 | 965 | FAIL | FAIL | Cab roof plus unit is 3,090 mm. Limit 3,000. |
| C with deep unit, old compressor | FD-0, CN-3, CP-0, AL-0 | 0.0588 | 50.1266 | 65.4673 | 4.45 | 895 | FAIL | FAIL | Generator set corner would pass 13 mm away. Rule is 100. Under the floor too. |
| C with old compressor | FD-0, CN-2, CP-0, AL-0 | 0.0614 | 50.1266 | 72.0068 | 9.45 | 820 | PASS | FAIL | High side goes over 68 C at full load. |
| C plus viscous clutch | FD-1, CN-2, CP-1, AL-0 | 0.066 | 47.6672 | 66.1236 | 8.65 | 1620 | PASS | FAIL | Cost. And no more fuel than C. |
| C plus electric fans | FD-2, CN-2, CP-1, AL-0 | 0.0725 | 30.6033 | 66.1236 | 10.05 | 2347 | PASS | FAIL | Cost and full load cooling. |
| Electric fans alone | FD-2, CN-0, CP-0, AL-0 | 0.0558 | 22.6571 | 67.1553 | 9.6655 | 1287 | PASS | FAIL | Full load cooling, fuel floor, and 37 USD over the cap. |
| Variable compressor alone | FD-0, CN-0, CP-1, AL-0 | 0.005 | 44.3065 | 66.1256 | 21.45 | 240 | PASS | FAIL | Fuel floor. The fan still has to run for the condenser. |
| Viscous clutch alone (trial truck) | FD-1, CN-0, CP-0, AL-0 | 0.0437 | 41.6772 | 68.0231 | 20.65 | 560 | PASS | FAIL | Fuel floor and full load cooling. |
| The last column is written for the numbers as issued. It does not change if you change inputs. |   |   |   |   |   |   |   |   |   |
| How the sheets work together |   |   |   |   |   |   |   |   |   |
| Configs: parts in each alternative, with drop-downs. Inputs: numbers common to all. Parts, AC\_data, Engine\_data, Stack\_data: supplier and test data. |   |   |   |   |   |   |   |   |   |
| Duty and Climate: how the truck works and how hot it is. F\_ sheets: fan, compressor and electrical power for each temperature band and engine speed group, then fuel. |   |   |   |   |   |   |   |   |   |
| Cooling, Electrical, Fit, Cost: the limits. Checks: model against logger, lab and trial truck. Guarantee: the uncertainty behind the 6.0 %. |   |   |   |   |   |   |   |   |   |

**Sheet: Configs**

| What each alternative is made of |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change a part code in a yellow cell and every sheet follows. "Try" is a spare column for you. |   |   |   |   |   |   |
| Key | Name | Fan drive | Condenser | Compressor | Alternator | Air for the front condenser |
| Today | Today's truck | FD-0 | CN-0 | CP-0 | AL-0 | Fan held on by A/C |
| A | A. Viscous fan clutch | FD-1 | CN-0 | CP-1 | AL-0 | Fan held on by A/C |
| B | B. Electric fans | FD-2 | CN-0 | CP-1 | AL-0 | Fan held on by A/C |
| C | C. Condenser behind the cab | FD-0 | CN-2 | CP-1 | AL-0 | Fan free, coolant only |
| D | D. Electric A/C compressor | FD-0 | CN-2 | CP-2 | AL-1 | Fan free, coolant only |
| Try | Try your own | FD-0 | CN-2 | CP-1 | AL-1 | Fan free, coolant only |
| V1 | C on the cab roof | FD-0 | CN-1 | CP-1 | AL-0 | Fan free, coolant only |
| V2 | C with deep unit, old compressor | FD-0 | CN-3 | CP-0 | AL-0 | Fan free, coolant only |
| V3 | C with old compressor | FD-0 | CN-2 | CP-0 | AL-0 | Fan free, coolant only |
| V4 | C plus viscous clutch | FD-1 | CN-2 | CP-1 | AL-0 | Fan free, coolant only |
| V5 | C plus electric fans | FD-2 | CN-2 | CP-1 | AL-0 | Fan free, coolant only |
| V6 | Electric fans alone | FD-2 | CN-0 | CP-0 | AL-0 | Fan held on by A/C |
| V7 | Variable compressor alone | FD-0 | CN-0 | CP-1 | AL-0 | Fan held on by A/C |
| V8 | Viscous clutch alone (trial truck) | FD-1 | CN-0 | CP-0 | AL-0 | Fan held on by A/C |
| "Today" is the reference. Leave its codes alone or every saving moves. |   |   |   |   |   |   |
| Codes are from the options workbook. With the condenser out of the front stack the A/C input to the engine fan comes off (O. Murphy: a parameter change). |   |   |   |   |   |   |
| V1 to V8 are the other arrangements that were looked at. Their fuel is worked out on F\_Variants. |   |   |   |   |   |   |
| With CN-0 and fan drive FD-1 or FD-2, the fan is held at the speed that gives 2.2 kg/s while working and at full speed at idle (CL-2611 note). |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs that apply to every alternative |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Everything else in this workbook is a formula or a supplier or test value copied from the source named. |   |   |   |
| Input | Value | Unit | Where it comes from |
| Fuel and work |   |   |   |
| Share of engine hours at idle | 0.3365 |   | Logger, both weeks, 12 Aug fault period left out. Same for every alternative (O. Murphy: leave idle as logged). |
| Diesel density | 0.845 | kg/L | Cardwell 6741-ID section 1 |
| Litres per US gallon | 3.7854 | L | Definition |
| Trucks | 40 |   | NSS-EQ-2026-14, 1.1 |
| Yard fuel price | 3.58 | USD/gal | NSS-EQ-2026-14, 2.3 |
| Payback period in contract | 3 | years | NSS-EQ-2026-14, 2.3 |
| Nassau floor | 0.06 |   | NSS-EQ-2026-14, 2.2 |
| Nassau goal | 0.1 |   | NSS-EQ-2026-14, 2.2 |
| Engine fan |   |   |   |
| Fan pulley ratio | 1.2 | x engine | Only ratio tooled. Options workbook, parts note |
| Belt fan shaft power at 2640 rpm, 43 C air | 14.3 | kW | CL-2611. Scaled by speed cubed and air density. |
| Air the front condenser needs with the truck working and A/C on | 2.2 | kg/s | CL-2611, Condenser in stack, note row 15 |
| Time the fan runs for coolant alone, working, at or below 18 C | 0.055 | of working time | Logger, November, A/C off, 5,137 working samples, mean 14.7 C |
| Same, at the hotter point below | 0.174 | of working time | Logger, 12 Aug 13:50 to 18:00, A/C fuse open, so the fan ran for coolant only |
| Ambient of the hotter point | 34.5 | C | Same period. Straight line from 18 C to here, and on above it. |
| Scale on coolant-only fan time (what if it runs more?) | 1 | x | 1 = as logged. Nothing taken off for the cleaner stack when the condenser moves out. |
| A/C |   |   |   |
| Lowest condensing temperature seen with A/C on | 38 | C | Logger: high side does not go under about 870 kPa gauge with A/C in use |
| Extra air-on at the front condenser, parked | 2 | C | CL-2611 |
| Remote condenser fans go to high above | 26 | C ambient | Gulfmark data, options workbook |
| High side limit, condensing | 68 | C | Gulfmark data, options workbook |
| Compressor pulley ratio | 1.5 | x engine | Northfield data, options workbook |
| Scale on cab cooling load | 1 | x | 1 = CL-2588 |
| Electrical |   |   |   |
| Bus voltage | 27.5 | V | O. Murphy |
| Continuous load today, night, A/C blower high, work lights, beacon | 62 | A | O. Murphy. Taken to include today's fan clutch. |
| Alternator pulley ratio | 2.9 | x engine | O. Murphy |
| Poly-vee belt efficiency | 0.97 |   | Options workbook |
| Low idle | 750 | rpm | Cardwell 6741-ID. Adjustable 700 to 850. |
| Engine cooling |   |   |   |
| Hot day for the cooling and electrical checks | 43 | C | NSS-EQ-2026-14 3.1, 3.2 and Cardwell section 5 |
| Top tank limit | 107 | C | Cardwell section 5 |
| Lowest acceptable limiting ambient | 43 | C | Cardwell section 5, A/C on |
| Cost |   |   |   |
| Cap on net added purchased parts | 1250 | USD/truck | M. Spencer |

**Sheet: Guarantee**

| What percentage to guarantee, and what it costs to be wrong |   |   |   |   |
|---|---|---|---|---|
| Where the saving comes from, alternative C, share of today's fuel |   |   |   |   |
|   | Today, kg/h | With C, kg/h | Points saved |   |
| Engine fan | 0.6639 | 0.0888 | 0.069 |   |
| Compressor | 0.1713 | 0.1313 | 0.0048 |   |
| Condenser fans and other electrical | 0 | 0.0591 | -0.0071 |   |
| Total expected | 0.8352 | 0.2792 | 0.0667 |   |
| All of today's fan and compressor fuel, as a share of fuel |   |   | 0.1002 |   |
| The last line is the most that any fan and A/C package could reach, with no fan at all and free cooling. It is about Nassau's 10 % goal. |   |   |   |   |
| How far off could it be (each range is a two-in-three chance) |   |   |   |   |
| What could differ | Range, plus or minus | Effect, points | Why this range |   |
| Fan shaft power and real fan speed | 0.05 | 0.0034 | Lab fan curve in the installed shroud. Model against log within 2 %. |   |
| Fan time for coolant alone once the A/C lets go | 0.4 | 0.0043 | Two logged points, 4 hours at the hot one. The replay on Checks, part 5, runs 0 to 2 points higher than the line used here. |   |
| Compressor gain, from supplier bench data | 0.5 | 0.0024 | Supplier figures, not run on our truck. |   |
| Condenser fan current and time on high | 0.25 | 0.0018 | Supplier figures. Controls not written yet. |   |
| Hours with A/C on in the test year, warmer or cooler | 0.06 | 0.004 | About 150 hours in 2,600. |   |
| Idle share of hours, points | 0.05 | 0.001 | Logged weeks 35 and 33 %. Trial truck 33 to 39 %. |   |
| Truck to truck and reference figure in the test | 0.006 | 0.006 | Six tractors. Judgement. Assumes the reference is corrected for idle share and air temperature. |   |
| Together (root sum of squares) |   | 0.0096 |   |   |
| The guarantee |   |   |   |   |
| Expected saving |   | 0.0667 |   |   |
| Guaranteed percentage |   | 0.06 |   |   |
| Margin, points |   | 0.0067 |   |   |
| Chance of meeting it, before our own tests |   | 0.7573 |   |   |
| Chance of meeting 10 % |   | 0.0003 |   |   |
| Fleet fuel over the payback period, today's truck, gallons |   | 1,126,046.90 |   |   |
| Cost of one point of shortfall, USD |   | 40312.5 |   |   |
| Average shortfall payment at this guarantee, all outcomes weighted, USD |   | 5542.6 |   |   |
| What we would owe Nassau, USD | If it saves 5.0 % | If it saves 5.5 % | If it saves what we expect | If it saves 7.5 % |
| Actual saving | 0.05 | 0.055 | 0.0667 | 0.075 |
| 0.06 | 40312.5 | 20156.2 | 0 | 0 |
| 0.07 | 80625 | 60468.7 | 13347.6 | 0 |
| 0.08 | 120937 | 100781 | 53660.1 | 20156.2 |
| 0.1 | 201562 | 181406 | 134285 | 100781 |
| Shortfall is paid on all forty tractors for three years at the 2026 yard price (NSS-EQ-2026-14, 2.3). A bid under 6 % is not considered (2.2). |   |   |   |   |

**Sheet: Cooling**

| Engine cooling and A/C high side on a 43 C (110 F) day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full load, 2200 rpm, 149 kW, hot day | Today | A | B | C | D | Try | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
|   | Today's truck | A. Viscous fan clutch | B. Electric fans | C. Condenser behind the cab | D. Electric A/C compressor | Try your own | C on the cab roof | C with deep unit, old compressor | C with old compressor | C plus viscous clutch | C plus electric fans | Electric fans alone | Variable compressor alone | Viscous clutch alone (trial truck) |
| Fan type (0, 1, 2) | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 2 | 0 | 1 |
| Engaged share of pulley speed | 1 | 0.94 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.94 | 1 | 1 | 1 | 0.94 |
| Condenser in front stack (1 yes) | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| Fan speed, rpm (array: full) | 2640 | 2481.6 | 0 | 2640 | 2640 | 2640 | 2640 | 2640 | 2640 | 2481.6 | 0 | 0 | 2640 | 2481.6 |
| Pressure to spare at 1.0 m3/s, Pa | 1098.15 | 958.493 | 477.5 | 1118.15 | 1118.15 | 1118.15 | 1118.15 | 1118.15 | 1118.15 | 978.493 | 497.5 | 477.5 | 1098.15 | 958.493 |
| at 1.5 | 977.45 | 838.188 | 341.25 | 1012.45 | 1012.45 | 1012.45 | 1012.45 | 1012.45 | 1012.45 | 873.188 | 376.25 | 341.25 | 977.45 | 838.188 |
| at 2.0 | 819.6 | 682.185 | 165 | 879.6 | 879.6 | 879.6 | 879.6 | 879.6 | 879.6 | 742.185 | 225 | 165 | 819.6 | 682.185 |
| at 2.5 | 625.2 | 487.255 | -52.5 | 715.2 | 715.2 | 715.2 | 715.2 | 715.2 | 715.2 | 577.255 | 37.5 | -52.5 | 625.2 | 487.255 |
| at 3.0 | 396.45 | 260.924 | -302.5 | 521.45 | 521.45 | 521.45 | 521.45 | 521.45 | 521.45 | 385.924 | -177.5 | -302.5 | 396.45 | 260.924 |
| at 3.5 | 140.55 | 5.483 | -580 | 300.55 | 300.55 | 300.55 | 300.55 | 300.55 | 300.55 | 165.483 | -420 | -580 | 140.55 | 5.483 |
| at 4.0 | -155.25 | -289.946 | -890 | 54.75 | 54.75 | 54.75 | 54.75 | 54.75 | 54.75 | -79.9461 | -680 | -890 | -155.25 | -289.946 |
| at 4.5 | -480.95 | -615.364 | -1220 | -220.95 | -220.95 | -220.95 | -220.95 | -220.95 | -220.95 | -355.364 | -960 | -1220 | -480.95 | -615.364 |
| Air flow where fan meets stack, m3/s | 3.7376 | 3.5093 | 2.3793 | 4.0993 | 4.0993 | 4.0993 | 4.0993 | 4.0993 | 4.0993 | 3.8371 | 2.5872 | 2.3793 | 3.7376 | 3.5093 |
| Air mass flow, kg/s | 4.1773 | 3.9221 | 2.6592 | 4.5816 | 4.5816 | 4.5816 | 4.5816 | 4.5816 | 4.5816 | 4.2886 | 2.8916 | 2.6592 | 4.1773 | 3.9221 |
| Radiator UA, kW/C | 1.6622 | 1.6005 | 1.2669 | 1.7574 | 1.7574 | 1.7574 | 1.7574 | 1.7574 | 1.7574 | 1.6887 | 1.3324 | 1.2669 | 1.6622 | 1.6005 |
| Air onto radiator, C | 51.0669 | 51.5917 | 55.672 | 48.2071 | 48.2071 | 48.2071 | 48.2071 | 48.2071 | 48.2071 | 48.5629 | 51.2504 | 55.672 | 51.0669 | 51.5917 |
| Top tank, C | 105.694 | 108.323 | 127.343 | 99.8734 | 99.8734 | 99.8734 | 99.8734 | 99.8734 | 99.8734 | 102.333 | 119.397 | 127.343 | 105.694 | 108.323 |
| Limiting ambient, C | 44.3065 | 41.6772 | 22.6571 | 50.1266 | 50.1266 | 50.1266 | 50.1266 | 50.1266 | 50.1266 | 47.6672 | 30.6033 | 22.6571 | 44.3065 | 41.6772 |
| Margin over the 43 C needed, C | 1.3065 | -1.3228 | -20.3429 | 7.1266 | 7.1266 | 7.1266 | 7.1266 | 7.1266 | 7.1266 | 4.6672 | -12.3967 | -20.3429 | 1.3065 | -1.3228 |
| Engine cooling | PASS | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | PASS | FAIL |
| Viscous clutch slip heat at its worst speed, kW (limit 6.5) | 0 | 2.4787 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.4787 | 0 | 0 | 0 | 2.4787 |
| A/C high side at the same ambient, idle and full load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compressor at full load, rpm | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 | 3300 |
| Cab load, kW | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 | 6.8 |
| Idle: compressor kW at 55 C condensing | 2.928 | 2.65 | 2.65 | 2.65 | 2.778 | 2.65 | 2.65 | 2.928 | 2.928 | 2.65 | 2.65 | 2.928 | 2.65 | 2.928 |
| Idle: compressor kW at 65 C condensing | 3.61 | 3.204 | 3.204 | 3.204 | 3.362 | 3.204 | 3.204 | 3.61 | 3.61 | 3.204 | 3.204 | 3.61 | 3.204 | 3.61 |
| Full load: compressor kW at 55 C | 4.9934 | 3.2558 | 3.2558 | 3.2558 | 2.778 | 3.2558 | 3.2558 | 4.9934 | 4.9934 | 3.2558 | 3.2558 | 4.9934 | 3.2558 | 4.9934 |
| Full load: compressor kW at 65 C | 6.1459 | 3.9354 | 3.9354 | 3.9354 | 3.362 | 3.9354 | 3.9354 | 6.1459 | 6.1459 | 3.9354 | 3.9354 | 6.1459 | 3.9354 | 6.1459 |
| Idle: condenser UA, kW/C | 0.4765 | 0.4611 | 0.4765 | 0.5 | 0.5 | 0.5 | 0.56 | 0.62 | 0.5 | 0.5 | 0.5 | 0.4765 | 0.4765 | 0.4611 |
| Idle: air-on, C | 45 | 45 | 45 | 44.5 | 44.5 | 44.5 | 43 | 44.5 | 44.5 | 44.5 | 44.5 | 45 | 45 | 45 |
| Idle: condensing temperature, C | 67.1553 | 66.927 | 66.1256 | 64.4467 | 64.8007 | 64.4467 | 60.4102 | 60.8318 | 65.3705 | 64.4467 | 64.4467 | 67.1553 | 66.1256 | 68.0231 |
| Full load: condenser UA, kW/C | 0.8174 | 0.7917 | 0.6514 | 0.5 | 0.5 | 0.5 | 0.56 | 0.62 | 0.5 | 0.5 | 0.5 | 0.6514 | 0.8174 | 0.7917 |
| Full load: air-on, C | 43 | 43 | 43 | 44.5 | 44.5 | 44.5 | 43 | 44.5 | 44.5 | 44.5 | 44.5 | 43 | 43 | 43 |
| Full load: condensing temperature, C | 57.827 | 55.7679 | 58.8369 | 66.1236 | 64.8007 | 66.1236 | 61.7796 | 65.4673 | 72.0068 | 66.1236 | 66.1236 | 62.416 | 55.33 | 58.3905 |
| Margin under the high side limit, C | 0.8447 | 1.073 | 1.8744 | 1.8764 | 3.1993 | 1.8764 | 6.2204 | 2.5327 | -4.0068 | 1.8764 | 1.8764 | 0.8447 | 1.8744 | -0.0231 |
| A/C high side | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | FAIL |
| Electric array, for the other sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Array current at full speed, A | 0 | 0 | 80.4828 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 79.6512 | 80.4828 | 0 | 0 |
| Full array flow with this stack, m3/s | 0 | 0 | 2.3793 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.5872 | 2.3793 | 0 | 0 |
| Limiting ambient = room + (107 C less top tank). The Today column should come out at the 44.4 C that CL-2611 measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No ram air is credited (Cardwell section 5: none under 60 km/h). The belt fan and the array are matched to the same stack restriction sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condenser heat is balanced: cab load plus compressor power = UA x (condensing less air-on). Compressor speeds above 2475 rpm extend the supplier's line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Back-of-cab units include 1.5 C for warm air behind the cab. The high side row is the worse of idle and full load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Electrical**

| Electrical load against alternator output, hot alternator, A/C on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amps at 27.5 V | Today | A | B | C | D | Try | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
|   | Today's truck | A. Viscous fan clutch | B. Electric fans | C. Condenser behind the cab | D. Electric A/C compressor | Try your own | C on the cab roof | C with deep unit, old compressor | C with old compressor | C plus viscous clutch | C plus electric fans | Electric fans alone | Variable compressor alone | Viscous clutch alone (trial truck) |
| Parked at low idle, hot day, night lights, A/C on |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alternator output | 83.45 | 83.45 | 83.45 | 83.45 | 103.2 | 103.2 | 83.45 | 83.45 | 83.45 | 83.45 | 83.45 | 83.45 | 83.45 | 83.45 |
| Load today | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 | 62 |
| Fan clutch, change from today | 0 | 0.8 | -0.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0.8 | -0.6 | -0.6 | 0 | 0.8 |
| Remote condenser fans, high | 0 | 0 | 0 | 12 | 12 | 12 | 13 | 17 | 12 | 12 | 12 | 0 | 0 | 0 |
| Electric fan array | 0 | 0 | 12.3845 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12.3845 | 0 | 0 |
| Electric compressor | 0 | 0 | 0 | 0 | 121.831 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total load | 62 | 62.8 | 73.7845 | 74 | 195.831 | 74 | 75 | 79 | 74 | 74.8 | 73.4 | 73.7845 | 62 | 62.8 |
| Margin | 21.45 | 20.65 | 9.6655 | 9.45 | -92.6314 | 29.2 | 8.45 | 4.45 | 9.45 | 8.65 | 10.05 | 9.6655 | 21.45 | 20.65 |
| A/C at idle without draining batteries | PASS | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Full load at 2200 rpm, hot day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alternator output | 152.76 | 152.76 | 152.76 | 152.76 | 198.14 | 198.14 | 152.76 | 152.76 | 152.76 | 152.76 | 152.76 | 152.76 | 152.76 | 152.76 |
| Load today, clutch and remote fans | 62 | 62.8 | 61.4 | 74 | 74 | 74 | 75 | 79 | 74 | 74.8 | 73.4 | 61.4 | 62 | 62.8 |
| Electric fan array, full speed | 0 | 0 | 80.4828 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 79.6512 | 80.4828 | 0 | 0 |
| Electric compressor | 0 | 0 | 0 | 0 | 121.831 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Margin at 2200 rpm | 90.76 | 89.96 | 10.8772 | 78.76 | 2.3086 | 124.14 | 77.76 | 73.76 | 78.76 | 77.96 | -0.2912 | 10.8772 | 90.76 | 89.96 |
| For the electric fans |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine rpm below which the array at full speed outruns the alternator | n/a | n/a | 1528.08 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 2250.2 | 1528.08 | n/a | n/a |
| Idle array current is for the air a locked belt fan moves at idle. With the variable or fixed engine-driven compressor the electrical load does not change with cab load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fit**

| Does it fit the truck and the trailers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The space, from 42-9107 rev C and NSS-EQ-2026-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fifth wheel pivot to cab back wall, mm | 2050 | 42-9107 view C |   |   |   |   |   |   |   |   |   |   |   |   |
| Door and walkway edge, from centreline, mm (left is minus) | -60 | 42-9107 view A |   |   |   |   |   |   |   |   |   |   |   |   |
| Hot zone by the stack guard starts, mm | 665 | 42-9107 view A |   |   |   |   |   |   |   |   |   |   |   |   |
| Top of coil bracket, mm above ground | 1650 | 42-9107 view A |   |   |   |   |   |   |   |   |   |   |   |   |
| Top of cab, mm | 2870 | 42-9107 view A |   |   |   |   |   |   |   |   |   |   |   |   |
| Height limit, mm | 3000 | Nassau 4.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Clearance to anything coupled, mm | 100 | Nassau 4.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wall load limit per item, kg | 40 | 42-9107 note 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Radiator back face to front of engine, mm | 371 | 42-9107 view D |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator set front face ahead of kingpin, mm | 1397 | Nassau 4.3: 30 in to the container, set stands 25 in ahead |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator set width, mm | 2032 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator set underside, mm | 1955.8 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Dry van front face ahead of kingpin, mm | 914.4 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Dry van width, mm | 2590.8 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Container front face ahead of kingpin, mm | 762 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Container width, mm | 2438.4 | Nassau 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator set corner swings at radius, mm | 1727.39 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dry van corner, mm | 1585.62 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Container corner, mm | 1437.74 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condenser position | CN-0 | CN-1 | CN-2 | CN-3 |   |   |   |   |   |   |   |   |   |   |
| Where | Front stack | Cab roof | Cab back wall | Cab back wall |   |   |   |   |   |   |   |   |   |   |
| Width with air space each end, mm | - | - | 700 | 710 |   |   |   |   |   |   |   |   |   |   |
| Width there, mm | - | - | 725 | 725 |   |   |   |   |   |   |   |   |   |   |
| Width left over, mm | - | - | 25 | 15 |   |   |   |   |   |   |   |   |   |   |
| Depth with mounts, mm | - | - | 215 | 310 |   |   |   |   |   |   |   |   |   |   |
| Pivot to rear face, mm | - | - | 1835 | 1740 |   |   |   |   |   |   |   |   |   |   |
| Gap to generator set corner, mm | - | - | 107.613 | 12.6132 |   |   |   |   |   |   |   |   |   |   |
| Over the 100 mm rule, mm | - | - | 7.6132 | -87.3868 |   |   |   |   |   |   |   |   |   |   |
| Gap to dry van corner, mm | - | - | 249.381 | 154.381 |   |   |   |   |   |   |   |   |   |   |
| Height with mounts, mm | - | 220 | 620 | 480 |   |   |   |   |   |   |   |   |   |   |
| Highest point if roof mounted, mm | - | 3090 | - | - |   |   |   |   |   |   |   |   |   |   |
| Under the height limit, mm | - | -90 | - | - |   |   |   |   |   |   |   |   |   |   |
| Wall height above the coil bracket, mm | - | - | 1220 | 1220 |   |   |   |   |   |   |   |   |   |   |
| Mass against wall limit, kg spare | - | - | 17 | 11 |   |   |   |   |   |   |   |   |   |   |
| Fit | PASS | FAIL | PASS | FAIL |   |   |   |   |   |   |   |   |   |   |
| The deep unit cannot drop below the generator set: its underside is at 1956 mm and the coil bracket ends at 1650, which leaves 306 mm for a 480 mm unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The electric scroll compressor (alternative D) has no size in the options workbook, so its mounting is not checked here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fan drive position | FD-0 | FD-1 | FD-2 |   |   |   |   |   |   |   |   |   |   |   |
| Space between radiator and engine, mm | 371 | 371 | 371 |   |   |   |   |   |   |   |   |   |   |   |
| Length taken, mm | 118 | 131 | 118 |   |   |   |   |   |   |   |   |   |   |   |
| Change from today, mm | 0 | 13 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Fan to radiator gap, mm (95 today) | 95 | 82 | bolts to core |   |   |   |   |   |   |   |   |   |   |   |
| Fit | PASS | PASS | PASS |   |   |   |   |   |   |   |   |   |   |   |
| Alternative | Today | A | B | C | D | Try | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
| Fit, condenser and fan drive together | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS | PASS |

**Sheet: Cost**

| Net added purchased parts per truck |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| USD per truck at 40 trucks | Today | A | B | C | D | Try | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
|   | Today's truck | A. Viscous fan clutch | B. Electric fans | C. Condenser behind the cab | D. Electric A/C compressor | Try your own | C on the cab roof | C with deep unit, old compressor | C with old compressor | C plus viscous clutch | C plus electric fans | Electric fans alone | Variable compressor alone | Viscous clutch alone (trial truck) |
| Fan drive | 285 | 845 | 1690 | 285 | 285 | 285 | 285 | 285 | 285 | 845 | 1690 | 1690 | 285 | 845 |
| Belt fan (kept unless the array goes in) | 118 | 118 | 0 | 118 | 118 | 118 | 118 | 118 | 118 | 118 | 0 | 0 | 118 | 118 |
| Condenser | 315 | 315 | 315 | 1135 | 1135 | 1135 | 1040 | 1210 | 1135 | 1135 | 1135 | 315 | 315 | 315 |
| Compressor | 325 | 565 | 565 | 565 | 1480 | 565 | 565 | 325 | 325 | 565 | 565 | 325 | 565 | 325 |
| Alternator | 225 | 225 | 225 | 225 | 410 | 410 | 225 | 225 | 225 | 225 | 225 | 225 | 225 | 225 |
| Parts on the truck | 1268 | 2068 | 2795 | 2328 | 3428 | 2513 | 2233 | 2163 | 2088 | 2888 | 3615 | 2555 | 1508 | 1828 |
| Less the same parts today | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 | 1268 |
| Net added | 0 | 800 | 1527 | 1060 | 2160 | 1245 | 965 | 895 | 820 | 1620 | 2347 | 1287 | 240 | 560 |
| Cap | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 |
| Under the cap | 1250 | 450 | -277 | 190 | -910 | 5 | 285 | 355 | 430 | -370 | -1097 | -37 | 1010 | 690 |
| Cost | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | PASS | PASS |
| Longest lead time of changed parts, weeks | 0 | 10 | 9 | 8 | 14 | 8 | 8 | 6 | 8 | 10 | 9 | 9 | 8 | 10 |
| Purchased parts only, as the cap is written. Not priced by purchasing yet: grille seals where the condenser was, two heat sleeves, hose clips, refrigerant and oil charge, assembly labour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Does the model agree with what was measured |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Today's truck against the logger, at the same air temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Band, F | Week | Logged samples | Logged idle fuel, kg/h | Model idle fuel, kg/h | Logged working fuel, kg/h | Model working fuel, kg/h | Idle, model less log | Working, model less log |   |   |   |   |   |
| 50 to 54 | November | 1128 | 1.928 | 1.9189 | 10.601 | 10.4233 | -0.0047 | -0.0168 |   |   |   |   |   |
| 55 to 59 | November | 2461 | 1.915 | 1.9189 | 10.376 | 10.4224 | 0.002 | 0.0045 |   |   |   |   |   |
| 60 to 64 | November | 4203 | 1.963 | 1.9547 | 10.563 | 10.6766 | -0.0043 | 0.0108 |   |   |   |   |   |
| 65 to 69 | November | 3962 | 2.112 | 2.1289 | 11.847 | 11.7354 | 0.008 | -0.0094 |   |   |   |   |   |
| 70 to 74 | November | 3289 | 2.175 | 2.1767 | 11.78 | 11.8654 | 0.0008 | 0.0072 |   |   |   |   |   |
| 75 to 79 | November | 1760 | 2.202 | 2.2096 | 11.801 | 11.9021 | 0.0034 | 0.0086 |   |   |   |   |   |
| 75 to 79 | August | 1300 | 2.239 | 2.2096 | 11.804 | 11.9021 | -0.0132 | 0.0083 |   |   |   |   |   |
| 80 to 84 | August | 3569 | 2.258 | 2.2498 | 11.945 | 11.942 | -0.0037 | -0.0003 |   |   |   |   |   |
| 85 to 89 | August | 5402 | 2.302 | 2.3107 | 12.26 | 11.9877 | 0.0038 | -0.0222 |   |   |   |   |   |
| 90 to 94 | August | 5514 | 2.372 | 2.3788 | 12.31 | 12.0659 | 0.0029 | -0.0198 |   |   |   |   |   |
| All, weighted by samples |   |   |   |   |   |   | 0.0009 | -0.006 |   |   |   |   |   |
| The model is built from the cold November samples. August is a true check: fan and compressor power are predicted from lab and supplier data, not fitted. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Today's truck against the cooling lab |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limiting ambient, C: model, measured | 44.3065 | 44.4 |   |   |   |   |   |   |   |   |   |   |   |
| Air flow at 2640 rpm, m3/s: model, measured | 3.7376 | 3.74 |   |   |   |   |   |   |   |   |   |   |   |
| 3. The viscous clutch trial, FT-26-09, truck TT-1191 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | On/off, 17 to 28 Aug | Viscous, 14 to 25 Sep | Change |   |   |   | Day | Hours | Idle hours | Gallons | Idle share | Viscous (1) | Gal/h |
| Engine hours | 134.6 | 134.5 | -0.0007 |   |   |   | 2026-08-17 | 13.8 | 4.5 | 36.9 | 0.3261 | 0 | 2.6739 |
| Idle hours | 44.3 | 52.8 | 0.1919 |   |   |   | 2026-08-18 | 12.7 | 3.9 | 35.7 | 0.3071 | 0 | 2.811 |
| Moves | 647 | 617 | -0.0464 |   |   |   | 2026-08-19 | 13.2 | 4.2 | 36.9 | 0.3182 | 0 | 2.7955 |
| Gallons | 366.7 | 324.2 | -0.1159 |   |   |   | 2026-08-20 | 13.6 | 5.4 | 33.5 | 0.3971 | 0 | 2.4632 |
| Average air temperature, F | 85.5 | 81 | -4.5 |   |   |   | 2026-08-21 | 13.9 | 4.1 | 39.2 | 0.295 | 0 | 2.8201 |
| Idle share of hours | 0.3291 | 0.3926 | 0.0634 |   |   |   | 2026-08-24 | 13.6 | 4.2 | 37 | 0.3088 | 0 | 2.7206 |
| Gallons per hour, measured | 2.7244 | 2.4104 | -0.1152 |   |   |   | 2026-08-25 | 13.6 | 4.6 | 37.1 | 0.3382 | 0 | 2.7279 |
| Gallons per hour, this model | 2.7472 | 2.3946 | -0.1284 |   |   |   | 2026-08-26 | 13.5 | 5.1 | 35.7 | 0.3778 | 0 | 2.6444 |
| Today's clutch in September's idle and weather, model |   | 2.5407 | -0.0752 |   |   |   | 2026-08-27 | 13.8 | 5.1 | 36 | 0.3696 | 0 | 2.6087 |
| What the clutch itself did, model |   |   | -0.0575 |   |   |   | 2026-08-28 | 12.9 | 3.2 | 38.7 | 0.2481 | 0 | 3 |
| What the clutch itself did, from the 20 trial days |   | -0.1302 | -0.0478 |   |   |   | 2026-09-14 | 13.9 | 4.4 | 36.9 | 0.3165 | 1 | 2.6547 |
| standard error of that, gal/h and share |   | 0.0224 | 0.0082 |   |   |   | 2026-09-15 | 13.7 | 7.1 | 28.4 | 0.5182 | 1 | 2.073 |
|   |   |   |   |   |   |   | 2026-09-16 | 13.5 | 5 | 34.1 | 0.3704 | 1 | 2.5259 |
| The last pair is a straight-line fit of gallons per hour against idle share and clutch type over the 20 days on the right. |   |   |   |   |   |   | 2026-09-17 | 13.3 | 3.8 | 35.8 | 0.2857 | 1 | 2.6917 |
|   |   |   |   |   |   |   | 2026-09-18 | 13.7 | 5.5 | 32.8 | 0.4015 | 1 | 2.3942 |
|   |   |   |   |   |   |   | 2026-09-21 | 12.9 | 5.1 | 31.4 | 0.3953 | 1 | 2.4341 |
|   |   |   |   |   |   |   | 2026-09-22 | 14 | 5 | 34.3 | 0.3571 | 1 | 2.45 |
|   |   |   |   |   |   |   | 2026-09-23 | 13.8 | 5.6 | 32.8 | 0.4058 | 1 | 2.3768 |
|   |   |   |   |   |   |   | 2026-09-24 | 13.1 | 5.9 | 29 | 0.4504 | 1 | 2.2137 |
|   |   |   |   |   |   |   | 2026-09-25 | 12.6 | 5.4 | 28.7 | 0.4286 | 1 | 2.2778 |
| 4. The afternoon the A/C was dead: 12 Aug, 13:50 to 18:05, 34.5 C, fan on coolant only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same day, logged | Idle, kg/h | Working, kg/h | At this workbook's idle share | Change |   |   |   |   |   |   |   |   |   |
| Rest of the day, A/C working | 2.312 | 12.07 | 8.7864 |   |   |   |   |   |   |   |   |   |   |
| Fuse open | 1.948 | 10.807 | 7.8259 | -0.1093 |   |   |   |   |   |   |   |   |   |
| With no A/C at all and the fan off most of the time, a hot afternoon saves this much. A package that still cools the cab cannot save it over a whole year. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Fan time for coolant alone: logged days replayed with the A/C input off and the condenser out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Logged day | Mean ambient, C | Replay, share of working time | This workbook at that temperature | Difference |   |   |   |   |   |   |   |   |   |
| 10 Aug | 30.7 | 0.141 | 0.1466 | -0.0056 |   |   |   |   |   |   |   |   |   |
| 11 Aug | 31.3 | 0.158 | 0.1509 | 0.0071 |   |   |   |   |   |   |   |   |   |
| 12 Aug | 32.1 | 0.161 | 0.1567 | 0.0043 |   |   |   |   |   |   |   |   |   |
| 13 Aug | 29.6 | 0.135 | 0.1387 | -0.0037 |   |   |   |   |   |   |   |   |   |
| 14 Aug | 30.6 | 0.161 | 0.1459 | 0.0151 |   |   |   |   |   |   |   |   |   |
| 19 Nov | 16.8 | 0.076 | 0.055 | 0.021 |   |   |   |   |   |   |   |   |   |
| 20 Nov | 21.7 | 0.097 | 0.0817 | 0.0153 |   |   |   |   |   |   |   |   |   |
| Replay: one lump of heat capacity (300 kJ/K), CL-2611 radiator data, Cardwell coolant heat for the logged fuel less the fan load, clutch on at 97 C and off at 92 C. Values pasted in. The idle fan time it gave was under 1 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: F\_Today**

| Today: Today's truck   (FD-0, CN-0, CP-0, AL-0) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fan type | Engaged ratio | Released ratio | Clutch current vs today, A | Condenser in front | Remote UA high | Remote fans high, A | Remote fans low, A | Extra air-on, C | Compressor set | Electric compressor | Array full flow, m3/s | Array full current, A | Array coolant time scale |   |   |
| 0 | 1 | 0.1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |   |   |
|   |   |   |   | Idle, 750 rpm |   |   |   |   |   |   |   |   |   |   | Working, under 1100, 1044 rpm |
| Air temp, F | Hours | A/C share | Fan for coolant | Air, share of locked belt fan | Fan kW while A/C needs air | Fan kW, average | Compressor kW at 45 C | at 55 C | at 65 C | Condenser UA | Condensing C | Compressor kW, average | Added electrical, shaft kW | Fuel, kg/h | Air, share of locked belt fan |
| 25 to 29 | 1 | 0 | 0.055 | 1 | 0.6625 | 0.0066 | 0.06 | 0.07 | 0.08 | 0.5153 | 38 | 0 | 0 | 1.919 | 1 |
| 30 to 34 | 6 | 0 | 0.055 | 1 | 0.6558 | 0.0066 | 0.06 | 0.07 | 0.08 | 0.5127 | 38 | 0 | 0 | 1.919 | 1 |
| 35 to 39 | 21 | 0 | 0.055 | 1 | 0.6492 | 0.0065 | 0.06 | 0.07 | 0.08 | 0.5102 | 38 | 0 | 0 | 1.9189 | 1 |
| 40 to 44 | 56 | 0 | 0.055 | 1 | 0.6427 | 0.0064 | 0.06 | 0.07 | 0.08 | 0.5077 | 38 | 0 | 0 | 1.9189 | 1 |
| 45 to 49 | 117 | 0 | 0.055 | 1 | 0.6364 | 0.0064 | 0.06 | 0.07 | 0.08 | 0.5053 | 38 | 0 | 0 | 1.9189 | 1 |
| 50 to 54 | 204 | 0 | 0.055 | 1 | 0.6302 | 0.0063 | 0.0684 | 0.0801 | 0.0924 | 0.5029 | 38 | 0 | 0 | 1.9189 | 1 |
| 55 to 59 | 296 | 0 | 0.055 | 1 | 0.6241 | 0.0062 | 0.2796 | 0.3319 | 0.4036 | 0.5006 | 38 | 0 | 0 | 1.9189 | 1 |
| 60 to 64 | 370 | 0.186 | 0.055 | 1 | 0.6181 | 0.12 | 0.4907 | 0.5838 | 0.7147 | 0.4983 | 38 | 0.0791 | 0 | 1.9547 | 1 |
| 65 to 69 | 414 | 0.933 | 0.0654 | 1 | 0.6122 | 0.5716 | 0.7018 | 0.8356 | 1.0258 | 0.496 | 38 | 0.5673 | 0 | 2.1289 | 1 |
| 70 to 74 | 467 | 1 | 0.0855 | 1 | 0.6064 | 0.6064 | 0.9129 | 1.0875 | 1.3369 | 0.4938 | 38 | 0.7907 | 0 | 2.1767 | 1 |
| 75 to 79 | 585 | 1 | 0.1055 | 1 | 0.6008 | 0.6008 | 1.124 | 1.3393 | 1.648 | 0.4917 | 38 | 0.9733 | 0 | 2.2096 | 1 |
| 80 to 84 | 623 | 1 | 0.1255 | 1 | 0.5952 | 0.5952 | 1.3453 | 1.6027 | 1.971 | 0.4895 | 39.1894 | 1.1957 | 0 | 2.2498 | 1 |
| 85 to 89 | 353 | 1 | 0.1456 | 1 | 0.5898 | 0.5898 | 1.5612 | 1.8593 | 2.2847 | 0.487 | 43.9562 | 1.5301 | 0 | 2.3107 | 1 |
| 90 to 94 | 80 | 1 | 0.1656 | 1 | 0.5844 | 0.5844 | 1.7736 | 2.1116 | 2.594 | 0.4846 | 48.821 | 1.9027 | 0 | 2.3788 | 1 |
| 95 to 99 | 7 | 1 | 0.1856 | 1 | 0.5792 | 0.5792 | 1.9732 | 2.3479 | 2.8873 | 0.4822 | 53.7593 | 2.3014 | 0 | 2.4518 | 1 |
| Year | 3600 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F\_A**

| A: A. Viscous fan clutch   (FD-1, CN-0, CP-1, AL-0) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fan type | Engaged ratio | Released ratio | Clutch current vs today, A | Condenser in front | Remote UA high | Remote fans high, A | Remote fans low, A | Extra air-on, C | Compressor set | Electric compressor | Array full flow, m3/s | Array full current, A | Array coolant time scale |   |   |
| 1 | 0.94 | 0.14 | 0.8 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 1 |   |   |
|   |   |   |   | Idle, 750 rpm |   |   |   |   |   |   |   |   |   |   | Working, under 1100, 1044 rpm |
| Air temp, F | Hours | A/C share | Fan for coolant | Air, share of locked belt fan | Fan kW while A/C needs air | Fan kW, average | Compressor kW at 45 C | at 55 C | at 65 C | Condenser UA | Condensing C | Compressor kW, average | Added electrical, shaft kW | Fuel, kg/h | Air, share of locked belt fan |
| 25 to 29 | 1 | 0 | 0.055 | 0.94 | 0.5854 | 0.013 | 0.03 | 0.02 | 0.03 | 0.5001 | 38 | 0 | 0.0378 | 1.9272 | 0.94 |
| 30 to 34 | 6 | 0 | 0.055 | 0.94 | 0.5795 | 0.0129 | 0.03 | 0.02 | 0.03 | 0.4977 | 38 | 0 | 0.0378 | 1.9271 | 0.94 |
| 35 to 39 | 21 | 0 | 0.055 | 0.94 | 0.5736 | 0.0127 | 0.03 | 0.02 | 0.03 | 0.4953 | 38 | 0 | 0.0378 | 1.9271 | 0.94 |
| 40 to 44 | 56 | 0 | 0.055 | 0.94 | 0.5679 | 0.0126 | 0.03 | 0.02 | 0.03 | 0.493 | 38 | 0 | 0.0378 | 1.9271 | 0.94 |
| 45 to 49 | 117 | 0 | 0.055 | 0.94 | 0.5623 | 0.0125 | 0.03 | 0.02 | 0.03 | 0.4907 | 38 | 0 | 0.0378 | 1.9271 | 0.94 |
| 50 to 54 | 204 | 0 | 0.055 | 0.94 | 0.5568 | 0.0124 | 0.0376 | 0.029 | 0.0408 | 0.4882 | 38 | 0 | 0.0378 | 1.927 | 0.94 |
| 55 to 59 | 296 | 0 | 0.055 | 0.94 | 0.5514 | 0.0122 | 0.2264 | 0.255 | 0.3112 | 0.4856 | 38 | 0 | 0.0378 | 1.927 | 0.94 |
| 60 to 64 | 370 | 0.186 | 0.055 | 0.94 | 0.5461 | 0.1114 | 0.4153 | 0.4809 | 0.5816 | 0.483 | 38 | 0.0687 | 0.0378 | 1.9581 | 0.94 |
| 65 to 69 | 414 | 0.933 | 0.0654 | 0.94 | 0.5409 | 0.5055 | 0.6042 | 0.7068 | 0.8519 | 0.4805 | 38 | 0.4967 | 0.0378 | 2.1106 | 0.94 |
| 70 to 74 | 467 | 1 | 0.0855 | 0.94 | 0.5359 | 0.5359 | 0.7931 | 0.9327 | 1.1223 | 0.4781 | 38 | 0.6954 | 0.0378 | 2.153 | 0.94 |
| 75 to 79 | 585 | 1 | 0.1055 | 0.94 | 0.5309 | 0.5309 | 0.982 | 1.1587 | 1.3927 | 0.4757 | 38 | 0.8583 | 0.0378 | 2.1823 | 0.94 |
| 80 to 84 | 623 | 1 | 0.1255 | 0.94 | 0.526 | 0.526 | 1.187 | 1.3962 | 1.6819 | 0.4733 | 39.2379 | 1.0665 | 0.0378 | 2.22 | 0.94 |
| 85 to 89 | 353 | 1 | 0.1456 | 0.94 | 0.5211 | 0.5211 | 1.3907 | 1.6284 | 1.967 | 0.471 | 43.9976 | 1.3669 | 0.0378 | 2.2748 | 0.94 |
| 90 to 94 | 80 | 1 | 0.1656 | 0.94 | 0.5164 | 0.5164 | 1.5918 | 1.8598 | 2.2496 | 0.4687 | 48.8337 | 1.6945 | 0.0378 | 2.3346 | 0.94 |
| 95 to 99 | 7 | 1 | 0.1856 | 0.94 | 0.5118 | 0.5118 | 1.7833 | 2.0879 | 2.5225 | 0.4665 | 53.7477 | 2.0498 | 0.0378 | 2.3996 | 0.94 |
| Year | 3600 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F\_B**

| B: B. Electric fans   (FD-2, CN-0, CP-1, AL-0) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fan type | Engaged ratio | Released ratio | Clutch current vs today, A | Condenser in front | Remote UA high | Remote fans high, A | Remote fans low, A | Extra air-on, C | Compressor set | Electric compressor | Array full flow, m3/s | Array full current, A | Array coolant time scale |   |   |
| 2 | 1 | 0 | -0.6 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 2.3793 | 80.4828 | 1.0712 |   |   |
|   |   |   |   | Idle, 750 rpm |   |   |   |   |   |   |   |   |   |   | Working, under 1100, 1044 rpm |
| Air temp, F | Hours | A/C share | Fan for coolant | Air, share of locked belt fan | Fan kW while A/C needs air | Fan kW, average | Compressor kW at 45 C | at 55 C | at 65 C | Condenser UA | Condensing C | Compressor kW, average | Added electrical, shaft kW | Fuel, kg/h | Air, share of locked belt fan |
| 25 to 29 | 1 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.03 | 0.02 | 0.03 | 0.5153 | 38 | 0 | -0.0284 | 1.9125 | 0.9475 |
| 30 to 34 | 6 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.03 | 0.02 | 0.03 | 0.5127 | 38 | 0 | -0.0284 | 1.9125 | 0.9573 |
| 35 to 39 | 21 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.03 | 0.02 | 0.03 | 0.5102 | 38 | 0 | -0.0284 | 1.9125 | 0.967 |
| 40 to 44 | 56 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.03 | 0.02 | 0.03 | 0.5077 | 38 | 0 | -0.0284 | 1.9125 | 0.9767 |
| 45 to 49 | 117 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.03 | 0.02 | 0.03 | 0.5053 | 38 | 0 | -0.0284 | 1.9125 | 0.9865 |
| 50 to 54 | 204 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.0376 | 0.029 | 0.0408 | 0.5029 | 38 | 0 | -0.0284 | 1.9125 | 0.9962 |
| 55 to 59 | 296 | 0 | 0.055 | 1 | 0.5862 | 0 | 0.2264 | 0.255 | 0.3112 | 0.5006 | 38 | 0 | -0.0284 | 1.9125 | 1 |
| 60 to 64 | 370 | 0.186 | 0.055 | 1 | 0.5862 | 0.109 | 0.4153 | 0.4809 | 0.5816 | 0.4983 | 38 | 0.0687 | -0.0284 | 1.9454 | 1 |
| 65 to 69 | 414 | 0.933 | 0.0654 | 1 | 0.5862 | 0.5469 | 0.6042 | 0.7068 | 0.8519 | 0.496 | 38 | 0.4967 | -0.0284 | 2.106 | 1 |
| 70 to 74 | 467 | 1 | 0.0855 | 1 | 0.5862 | 0.5862 | 0.7931 | 0.9327 | 1.1223 | 0.4938 | 38 | 0.6954 | -0.0284 | 2.1501 | 1 |
| 75 to 79 | 585 | 1 | 0.1055 | 1 | 0.5862 | 0.5862 | 0.982 | 1.1587 | 1.3927 | 0.4917 | 38 | 0.8583 | -0.0284 | 2.1803 | 1 |
| 80 to 84 | 623 | 1 | 0.1255 | 1 | 0.5862 | 0.5862 | 1.187 | 1.3962 | 1.6819 | 0.4895 | 38.9115 | 1.0597 | -0.0284 | 2.2176 | 1 |
| 85 to 89 | 353 | 1 | 0.1456 | 1 | 0.5862 | 0.5862 | 1.3907 | 1.6284 | 1.967 | 0.487 | 43.6019 | 1.3575 | -0.0284 | 2.2728 | 1 |
| 90 to 94 | 80 | 1 | 0.1656 | 1 | 0.5862 | 0.5862 | 1.5918 | 1.8598 | 2.2496 | 0.4846 | 48.3655 | 1.682 | -0.0284 | 2.333 | 1 |
| 95 to 99 | 7 | 1 | 0.1856 | 1 | 0.5862 | 0.5862 | 1.7833 | 2.0879 | 2.5225 | 0.4822 | 53.2031 | 2.0332 | -0.0284 | 2.3981 | 1 |
| Year | 3600 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (10 more sheets in the original file: F\_C, F\_D, F\_Try, F\_Variants, Duty, Climate, Parts, AC\_data, Engine\_data, Stack\_data)

## TR-42\_Nassau\_design\_report.docx

[Open the file](output/TR-42_Nassau_design_report.docx) · Word document, 421 KB

Design report for the review on Thursday, December 17, 2026. For: Marisol Spencer. Copy: Jeremy Ramos.  
Answers NSS-EQ-2026-14 rev B. Report date: December 12, 2026. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What we recommend

**Put forward alternative C: move the A/C condenser from the front of the radiator to the back of the cab, and fit a variable compressor.** The engine fan, its clutch and the alternator stay as they are. We expect 6.7 % less fuel over Nassau's year. It adds \$1,060 of parts per truck, under the \$1,250 cap. It is the only one of the four alternatives that meets every requirement.

**Guarantee 6.0 %, and no more.** That is Nassau's floor. Before our own tests we put the chance of meeting it at about three in four. Each point we fall short costs about \$40,000 over the three years. At Jeremy's 10 % we would expect to pay about \$134,000.

**Nassau's 10 % goal is out of reach for any fan and A/C package.** The fan and the compressor together burn only about 10 % of the fuel on today's truck. Saving 10 % would mean no fan at all and free cooling.

**Three things could still stop C.** They are all checked before we commit to the forty trucks (section 7).

- The condenser clears a turning generator set by 108 mm. Nassau asks for 100. A truck built 8 mm short behind the cab would fail.

- On a 110 F day the A/C high side sits 2 C under its limit, by calculation. We have not run it in the hot room.

- The fan saving rests on how little the fan runs once the A/C lets go of it. We have four hot hours of logging on that.

#### 2. Where the fuel goes today

Sean's logger shows what drives the fan. In the August week it ran 99.9 % of the time, and the A/C asked for it. The engine was cool, mostly 84 to 87 C. The condenser sits in front of the radiator and needs the fan's air, so whenever the A/C is on the fan is locked to the engine. In the November week it ran 57 % of the time, nearly always for the A/C.

There is one useful accident in the log. On August 12 an A/C fuse blew and the truck worked from 13:50 to 18:00 at 34 C with no A/C. The fan then ran only for the coolant, about 17 % of working time. Fuel at equal idle share was 11 % lower than the rest of that day. So even with the A/C dead, on a hot afternoon, the saving is about 11 %. Nassau wants a yearly average, with a cold cab.

(picture)

*Figure 1. Fuel burned by the fan, compressor and condenser fans over Nassau's year, as a share of all the fuel today's truck uses.*

#### 3. How the alternatives were compared

All of them run through one calculation, in the workbook. It takes the logged engine speeds and loads, Nassau's 3,600 hours by air temperature, and the Cardwell fuel map. For each temperature and engine speed it works out fan, compressor and electrical power, then fuel. Idle is left as logged, 34 % of hours. The limits are checked at 43 C (110 F) with the engine at full power and at idle.

The calculation agrees with what was measured:

- **Logger, both weeks:** idle fuel within 0.1 %, working fuel within 0.6 %. In the hottest bands it reads about 2 % low.

- **Cooling lab, CL-2611:** limiting ambient 44.3 C against 44.4 C measured.

- **Viscous clutch trial, FT-26-09:** 5.7 % saved in summer weather, against 4.8 % (give or take 0.8) once the trial is corrected for idle time.

#### 4. The alternatives

**A. Viscous fan clutch** (HV-75e, variable compressor, condenser stays in front). The clutch slips, so the fan can run slower than its pulley. It still has to move 2.2 kg/s of air while the A/C is on, so it can slow down but not stop. Locked up, it reaches only 94 % of pulley speed. At full load that is not enough: the truck would overheat above 41.7 C, and Nassau and Cardwell need 43.

**B. Electric fans** (Volanta VE-4, variable compressor, condenser stays in front). Four 24 V fans replace the belt fan, its hub and clutch. Good on fuel, because they give just the air that is needed. But against our radiator stack they move 2.4 m³/s where the belt fan moves 3.7. At full power the engine would be too hot above 23 C (73 F) outside. The array alone costs \$1,287 net, already over the cap. At full speed it draws 80 A, more than the alternator can supply with the other loads below about 1,500 engine rpm.

**C. Condenser behind the cab** (Gulfmark GT-RC100S, variable compressor). The condenser gets its own two electric fans, so the A/C never asks for the engine fan. The fan then runs only for the coolant, 5 to 19 % of working time depending on the weather. With the condenser gone the radiator also gets cooler air and more of it, and cooling margin rises by almost 6 C. The variable compressor is needed here: with today's compressor the high side would pass the 68 C limit at working speeds.

**D. Electric A/C compressor** (Northfield ES-24, condenser behind the cab, 200 A alternator). This takes the A/C off the engine belt. The same power goes through the alternator instead, at 55 to 60 % efficiency, so it burns more fuel than C. On a hot day at idle it is 93 A short and would drain the batteries. It costs \$2,160.

**Table 1. All alternatives on the same basis**

|                                            | **Today** | **A. Viscous clutch**      | **B. Electric fans**       | **C. Condenser behind cab** | **D. Electric compressor**     |
|--------------------------------------------|-----------|----------------------------|----------------------------|-----------------------------|--------------------------------|
| **Fuel, gal per engine hour**              | 2.61      | 2.48                       | 2.45                       | 2.43                        | 2.46                           |
| **Saved (floor 6 %)**                      | \-        | 4.9 % FAIL                 | 6.1 %                      | 6.7 %                       | 5.7 % FAIL                     |
| **Gallons saved, truck, year**             | \-        | 458                        | 571                        | 626                         | 534                            |
| **Engine cooling good to (43 C needed)**   | 44.3 C    | 41.7 C FAIL                | 22.7 C FAIL                | 50.1 C                      | 50.1 C                         |
| **A/C high side, hot day (68 C limit)**    | 67.2 C    | 66.9 C                     | 66.1 C                     | 66.1 C                      | 64.8 C                         |
| **Spare alternator current, idle, A/C on** | +21 A     | +21 A                      | +10 A                      | +9 A                        | −93 A FAIL                     |
| **Fit and 100 mm trailer clearance**       | OK        | OK                         | OK                         | OK                          | OK                             |
| **Net added parts (cap \$1,250)**          | \-        | \$800                      | \$1,527 FAIL               | \$1,060                     | \$2,160 FAIL                   |
| **Longest lead time**                      | \-        | 10 weeks                   | 9 weeks                    | 8 weeks                     | 14 weeks                       |
| **Result**                                 | reference | FAIL: fuel, engine cooling | FAIL: engine cooling, cost | PASS                        | FAIL: fuel, idle current, cost |

##### Other arrangements we looked at

| **Arrangement**                                        | **Saves** | **Net parts** | **Why not**                                                                      |
|--------------------------------------------------------|-----------|---------------|----------------------------------------------------------------------------------|
| C, but on the cab roof (GT-RR95)                       | 6.6 %     | \$965         | The unit stands 3,090 mm high. Limit is 3,000.                                   |
| C, with the deeper unit (GT-RC130), today's compressor | 5.9 %     | \$895         | A generator set corner would pass 13 mm away. Rule is 100. Also under the floor. |
| C, keeping today's compressor                          | 6.1 %     | \$820         | High side goes to 72 C.                                                          |
| C, plus the viscous clutch                             | 6.6 %     | \$1,620       | Over the cap, and no more fuel saved than C.                                     |
| Viscous clutch alone, as on the trial truck            | 4.4 %     | \$560         | Under the floor and short of cooling, like A.                                    |

A 200 A alternator would just fit under the cap with C, at \$1,245. It is not needed, so leave it off.

#### 5. The recommended design

(picture)

*Figure 2. From the concept layout. Left: back of the cab, looking forward. Right: the closest pass of a generator set corner, seen from above. The full sheet is the .dxf and .pdf with this report.*

**What goes on:** the slim condenser on isolators, 1,800 to 2,420 mm above ground, between the rear door and the exhaust stack. The variable compressor, on the same mount and pulley. Two A/C lines with a slack loop at the cab tilt. A seal where the old condenser closed the gap to the grille.

**What comes off:** the front condenser and its lines, the old compressor, and the A/C input to the fan (a parameter change, Oscar).

**How it meets the rest of Nassau's document:** The door, its glass and the walkway stay clear, and the trailer lines stay where they are. The beacon is still the highest point, at 2,965 mm. The unit can be hosed from the deck. Refrigerant stays R-134a. The fan, clutch, belt and alternator stay common with their fleet. With the A/C on at idle, night lights and beacon lit, the alternator has 9 A to spare at 750 rpm. At 700 rpm that falls to about 2 A, so the idle setting must not go below 750.

#### 6. The figure to guarantee

We expect 6.7 %, with a two-in-three chance of landing within 1 point either side. Nassau will not look at a bid under 6 %, so the choice is 6.0 % or a higher figure with less margin. 6.0 % leaves 0.7 of a point.

**Where 6.7 % comes from.** The engine fan gives 6.9 points and the compressor 0.5. The new condenser fans take back 0.7.

**Table 2. What could move it**

| **Could differ**                                        | **By**                      | **Effect, points** |
|---------------------------------------------------------|-----------------------------|--------------------|
| Fan time for coolant alone, once the A/C lets go        | 40 % more or less           | 0.4                |
| Fan power on the truck against the lab curve            | 5 %                         | 0.3                |
| A/C hours in the test year                              | about 150 hours in 2,570    | 0.4                |
| Compressor gain on the supplier sheet                   | half as much again, or half | 0.2                |
| Condenser fan current and time on high                  | 25 %                        | 0.2                |
| Idle share of hours                                     | 5 points                    | 0.1                |
| Truck-to-truck scatter in Nassau's test (our judgement) | 0.6 point                   | 0.6                |
| Together (not a straight sum)                           |                             | 1.0                |

**Table 3. What we would owe Nassau**

| **If we guarantee** | **and it saves 5.0 %** | **and it saves 5.5 %** | **and it saves 6.7 % (expected)** |
|---------------------|------------------------|------------------------|-----------------------------------|
| **6 %**             | \$40,000               | \$20,000               | \$0                               |
| **7 %**             | \$81,000               | \$60,000               | \$13,000                          |
| **8 %**             | \$121,000              | \$101,000              | \$54,000                          |
| **10 %**            | \$202,000              | \$181,000              | \$134,000                         |

*Payment to Nassau over three years on forty tractors at \$3.58 a gallon. Today's forty trucks would burn about 1.13 million gallons in that time.*

##### Why the larger numbers do not hold here

- **Sean's 11.5 %.** The gallons are right, but the two fortnights were not alike. With the viscous clutch on, the truck idled 39 % of its hours instead of 33 %, and it was 4.5 F cooler. Corrected for idle time day by day, the clutch itself was worth 4.8 %, in summer. Over a year it is 4.4 %.

- **Volanta's 11 %.** Their footnote says it is for a highway truck with the old fan permanently engaged. Their rating to 160 kW is at 88 km/h and 38 C. Our truck has no useful ram air.

- **Adding them up.** The clutch, the electric fans and the moved condenser all save the same fan fuel. It can only be saved once.

##### What the contract must say

Nassau's 2.1 and 2.3 do not say how today's fuel use will be measured. That matters more than our margin. In the trial, six points more idle and slightly cooler weather moved gallons per hour by about 7 % with no change to the truck. The contract should set the reference from stock TR-42s in the same yard, and correct both for idle share and air temperature. Without that, no figure is safe to sign.

##### For Jeremy

Marilyn can be told: 6 % guaranteed, a little more expected, about 630 gallons or \$2,240 a year per tractor. Parked A/C no longer runs the engine fan. Nothing gets taller and few spare parts change. It misses her 10 % goal, and she should hear that from us first. Idle shutdown is Oscar's separate line and is not in these figures.

#### 7. Before we can build it

| **When**        | **What**                                                                                                                                            | **Who**   | **Pass if**                                                                           |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-----------|---------------------------------------------------------------------------------------|
| Dec 18 to 22    | Measure fifth wheel pivot to cab wall on five trucks. Swing a generator set past a dummy of the unit at Nassau.                                     | Sean      | 2,043 mm or more on all five, and 100 mm clear                                        |
| Dec 23          | Order one set for test: condenser and compressor, 8 weeks.                                                                                          | Guadalupe | First line passed                                                                     |
| From Jan 18     | Hot room, stock truck, front condenser out, fan on coolant only. No new parts needed. Watch charge air and under-hood temperature with the fan off. | Diana     | 43 C or better at full load. Cardwell accepts the fan change in writing               |
| By Jan 29       | Decide on parts for the first ten, about \$17,000, to reach us by Mar 26 for April trucks. This is before the real parts are tested.                | Marisol   | Hot room result above                                                                 |
| By Feb 12       | Condenser fan control, two speeds on high side pressure. Fan input off.                                                                             | Oscar     | Bench check                                                                           |
| Feb 22 to Mar 5 | Hot room with the real parts, 43 C: an hour at idle with night lights, then full load. Dirty-core run.                                              | Diana     | High side under 68 C. Cab 76 F. Batteries hold                                        |
| March           | One truck in the yard beside a stock truck. Log fan time, A/C time and fuel.                                                                        | Sean      | Fan time at or under the line used here. 6.5 % or better when worked back to the year |
| After that      | Release parts for the other thirty.                                                                                                                 | Marisol   | All of the above                                                                      |

The proposal may have to go out before these are done. If so, 6.0 % is still the figure, and the two hot room runs are where we find out if it is safe. Purchasing still has to price the seal, heat sleeves, clips and refrigerant. There is \$190 left under the cap for anything that counts.

#### 8. What we assumed

- One truck, TT-1187, over two weeks stands for all forty. The fuse period on August 12 is left out of the averages.

- The A/C is not used below 60 F and is always on from 70 F, as logged.

- With the condenser in front, the fan must give 2.2 kg/s whenever the A/C is on and the truck is working, and run locked at idle. This is the lab's advice in CL-2611. It sets what A and B can save.

- Fan time for coolant alone follows a straight line from 5.5 % at 18 C to 17 % at 34.5 C. No credit is taken for the cleaner radiator. A replay of the logged days gave up to 2 points more than the line.

- The condenser fans run all the time the A/C is on: low speed to 26 C, high above. Low speed capacity is our estimate, since Gulfmark gives only the high one.

- Compressor figures above 2,475 rpm extend Northfield's line. The result that today's compressor is not enough for C does not depend on that.

- If the cab load on a 43 C day were 15 % more than CL-2588 says, C would go over the high side limit. So would today's truck.

- The 62 A load includes today's fan clutch. The electric compressor's size is not in our data, so its mounting was not checked.
