# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Havasu\_Heron\_Stability\_Calc.pdf

[Open the file](output/Havasu_Heron_Stability_Calc.pdf) · PDF, 199 KB

```
--- page 1 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: Summary
Page 1 of 23
M/V Havasu Heron: upper deck passenger limit after the refit
Stability calculation, January 2026. Inclined 08 January 2026 at Bridgewater Channel Boat Works.
66
Pass or fail for each loading condition
Condition
85 up, 64 down
66 up, 83 down
What fails with 85 up
1. Leaving the dock, full boat
FAIL
PASS
Flooding damage limit, by 0.09 ft. 
2. Mid trip, full boat
FAIL
PASS
Flooding damage limit, by 0.09 ft. 
3. Coming back, full boat
FAIL
PASS
Flooding damage limit, by 0.11 ft. 
4. Leaving the dock, no passengers
PASS
PASS
Nothing
5. Coming back, no passengers
PASS
PASS
Nothing
Conditions 4 and 5 have no passengers aboard, so the split makes no difference to them.
What this means for operations
The sign stays at 60 upstairs until the Coast Guard approves a new number.
If 66 is approved, that is 6 more upstairs than today. Please do not sell trips on it before then.
Light ship: the empty boat, ready for service
LCG, ft aft of FP
Note
New, January 2026
94.1
45.13
8.02
Used for every condition above
Old, May 2008
86.9
45.60
7.62
Replaced by the new figures
Change
+7.2
-0.47
+0.40
Heavier, higher, further forward
LCG is the fore and aft center of gravity and VCG is its height. FP is the forward end of the 82 ft design length.
Prepared by:
Reviewed by:
Date:
is the most passengers allowed upstairs with 149 aboard. The 
other 83 stay on the main deck.
85 upstairs does not pass. With that many people up high, the loaded boat is too top-heavy to meet the limit for flooding damage. It 
does pass the checks for wind and for passengers crowding to one side.
66 is the top of what the boat can carry upstairs, with no spare. One more person fails. A small correction in the Coast Guard review could take it 
down by one or two.
Weight, long 
tons
VCG, ft above 
baseline

--- page 2 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 1 Inputs
Page 2 of 23
1. Inputs and basis
Source
Units
Feet, long tons (2,240 lb), degrees, unless shown. LCG aft of FP. VCG above molded baseline.
Method
Passenger split
Item
Value
Unit
Source or note
Passengers aboard, full
149
persons
COI and M. Sorensen notes 14 Jan 2026. Keep at 149 or below (limit of the table on sheet 9).
Case A: on the upper deck (requested)
85
persons
C. Jones and R. Medina. CHANGE THIS CELL to try another split; sheet 7 and the Summary follow.
Case B: on the upper deck (calculated limit)
66
persons
Formula, from sheet 9. Drives sheet 8.
Upper deck limit on the certificate today
60
persons
COI 2008, quoted in TM-0814-03 section 1
Weights and locations
Weight per person, with effects
185
lb
FE-STD-07 section 3
Pounds per long ton
2,240
lb
FE-STD-07
Main deck above baseline, in way of house
7.0
ft
HH-101 Rev D
Upper deck and wheelhouse deck above baseline
14.8
ft
HH-101 Rev D, notes 4 and 6
Person VCG above deck
3.0
ft
FE-STD-07 section 3
Stores VCG above deck
2.5
ft
FE-STD-07 section 3
Frame spacing, Fr 0 at FP
2.0
ft
HH-101 Rev D, note 3
Crew in wheelhouse
2
persons
R. Medina: captain and one deckhand
   at frame
9.5
frame
R. Medina: Fr 9 1/2, which is 19.0 ft aft of FP
Crew on main deck
3
persons
R. Medina
   at frame
22.0
frame
R. Medina: Fr 22, which is 44.0 ft aft of FP
Upper bar stock, ice and kegs, full
650
lb
R. Medina
   LCG, center of bar
25.50
ft
HH-101 Rev D: bar from x = 24.2 to 26.8
Galley food, linens and supplies, full
800
lb
R. Medina
   LCG, center of galley
75.25
ft
HH-101 Rev D: galley from x = 71.5 to 79.0
Vessel and criteria constants
Length between perpendiculars
82.0
ft
TM-0814-03 section 1
Midships, aft of FP
41.0
ft
TM-0814-03 section 2
Half molded beam at deck
9.75
ft
Half of 19.5 ft, TM-0814-03 section 1
Largest heel angle T in the criteria
14
deg
FE-STD-07 sections 4.1 and 4.2
Allowance for open rails, mast and antennas
3%
of area
FE-STD-07 section 5, same centroid
Wind pressure P, protected waters
0.002533
LT/sq ft
FE-STD-07 section 4.1: 0.0025 + (L/14,200)^2
FE-STD-07 Rev 5; TM-0814-03 Rev 3 (Tidewell & Marsh, 24 Oct 2025); drawing HH-101 Rev D; R. Medina email 13 Jan 2026; inclining test record 08 Jan 2026 
(form BCBW-31)
Blue on yellow cells are inputs; everything else is a formula. To try another passenger split, change the upper deck number in case A below. The whole workbook 
follows.

--- page 3 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 1 Inputs
Page 3 of 23
Loading conditions, FE-STD-07 section 2
Percent of full
1 Departure
2 Mid trip
3 Arrival
Note
Passengers
100%
100%
100%
0%
0%
Crew of 5 aboard in every condition
Fuel
98%
50%
10%
98%
10%
Both tanks
Potable water
98%
50%
10%
98%
10%
Sewage
10%
50%
95%
10%
95%
Stores and bar stock
100%
50%
25%
100%
25%
Both lines
Assumptions and points for the reviewer
3.  The -(KG - KB) x trim / L term in the LCG balance is about 0.05 ft at the test. It is applied the same way to the test and to the loading conditions.
4.  The vessel is taken as upright. The 0.2 degree starboard list at the test was not corrected and no transverse moments are carried.
5.  Side curtains are counted closed on all bays, including the four aft bays that were back-ordered at the test. Their weight is in the light ship (item A-6).
6.  The open rail at x = 13 to 15 ft on the upper deck (layer RAIL-MAST) and the bow rail are covered by the 3 percent allowance. The skeg and rudder are below the waterline.
7.  The bow is not passenger space (R. Medina: chained off underway). Main deck passengers are placed at the centroid of the dashed area on HH-101, less the stair.
8.  With the upper deck at the limit, fewer people on the main deck is always the easier case: they stand at 10.0 ft, above the loaded KG, so taking them off lowers KG and raises the allowable KG.
9.  The maximum KG curve is read from 90 to 120 LT. All conditions fall inside it and inside the 0 to 1.5 ft trim range of the hydrostatics (checked on sheets 7 and 8).
4 Departure, no 
pass.
5 Arrival, no 
pass.
1.  All three pendulums are used with equal weight, and every reading is kept. P3 gives a GM 0.4 to 0.5 percent above P1 and P2, mostly from its move 6 reading (re-read after a boat wake). To see the effect, set P3 to 0 on 
sheet 3, or clear that one reading. With P3 out, the upper deck limit is 65 instead of 66. With only that one reading out, it is also 65. Fitting one line through all 27 points gives 66.
2.  The test record says the Coast Guard inspector witnessed all readings but the weight survey does not list the inspector aboard. Taken as off the boat. If aboard on the main deck, taking that person off would lower the light 
ship KG slightly, so the result here is on the safe side.

--- page 4 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 2 Drafts
Page 4 of 23
2. Inclining test: floating waterline and hydrostatics
Source
Test record sheet 2 (freeboards, 0905 on 08 Jan 2026); deck edge from HH-101 Rev D; hydrostatics from TM-0814-03 section 5 (sheet 10 here)
Units
Feet and inches as measured; feet, LT fresh water
Method
Freeboards and drafts
Station, ft aft of FP
Port, ft
Port, in
Stbd, ft
Stbd, in
Draft, ft
Fitted draft, ft
5
8.18
4
8 1/8
4
7 3/4
4.661
3.519
3.515
0.004
8.18
22
7.34
3
8 1/4
3
7 5/8
3.661
3.679
3.680
-0.001
7.34
41
7.00
3
2    
3
1 3/8
3.141
3.859
3.864
-0.004
7.00
60
7.00
2
11 7/8
2
11    
2.953
4.047
4.048
-0.001
7.00
80
7.00
2
9 1/2
2
8 5/8
2.755
4.245
4.242
0.003
7.00
Slope of fit
0.00969
ft/ft
Draft at FP
3.467
ft
x = 0
Draft at midships
3.864
ft
x = 41 ft
Draft at AP
4.261
ft
x = 82 ft
Trim by stern
0.794
ft
over 82 ft. The five drafts fall within 0.005 ft of the line: no hog or sag allowance.
Hydrostatics at the test waterline
Tabulated trim, ft
Table row
Fraction
Displ, LT
LCB, ft
KB, ft
KMT, ft
0.0
9
0.6381
96.577
43.912
2.466
12.619
0.5
9
0.6381
97.530
44.986
2.483
12.535
1.0
9
0.6381
98.514
46.027
2.507
12.457
1.5
9
0.6381
99.527
47.042
2.537
12.384
At test trim
2
0.5889
98.109
45.599
2.497
12.489
Draft = deck edge height less mean of port and starboard freeboard (mean removes list). Least squares straight line through five stations gives midships 
draft and trim. Hydrostatics interpolated on draft at each tabulated trim, then on trim. Hydrometer 1.000, so no density correction.
Deck edge 
above BL, ft
Mean 
freeboard, ft
Measured less 
fitted, ft
Deck edge read 
from HH-101, ft

--- page 5 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 3 Inclining
Page 5 of 23
3. Inclining test: GM and as-inclined center of gravity
Source
Test record sheets 3 and 4 (pendulums, moves, weights); sheet 5 (slack tanks); hydrostatics from sheet 2 here
Units
Pendulums in inches, weights in lb, moments in ft-LT
Method
Test weights and pendulums
Weight
lb
Pendulum
Length, in
Use? (1 yes)
Location
A
1,152
P1
87.25
1
Main deck, x = 22 ft
B
1,148
P2
88.50
1
Main deck, x = 45 ft
C
1,155
P3
84.75
1
Upper deck aft, x = 67 ft
D
1,149
Moves, moments and tangents
Move
Weight
From, ft (+P)
To, ft (+P)
P1, in
P2, in
P3, in
Remark
0
0.000
13.98
12.00
12.00
Start
1
A
-7.50
7.25
7.586
15.46
13.50
13.40
2
B
-7.50
7.25
15.145
16.90
14.94
14.82
3
A
7.25
-7.50
7.559
15.44
13.48
13.40
4
B
7.25
-7.50
0.000
14.00
12.00
12.02
Zero
5
C
7.50
-7.25
-7.605
12.54
10.52
10.58
6
D
7.50
-7.25
-15.171
11.10
9.06
9.22
P3 re-read after wake
7
C
-7.25
7.50
-7.566
12.54
10.56
10.58
8
D
-7.25
7.50
0.000
14.02
12.04
12.00
Final zero
Move
Moment, ft-LT
tan P1
tan P2
tan P3
0
0.000
0.00000
0.00000
0.00000
0.10
0.06
0.02
1
7.586
0.01696
0.01695
0.01652
-0.04
-0.08
0.04
2
15.145
0.03347
0.03322
0.03327
0.00
0.07
-0.07
3
7.559
0.01673
0.01672
0.01652
0.04
0.00
0.02
4
0.000
0.00023
0.00000
0.00024
-0.01
0.06
-0.09
5
-7.605
-0.01650
-0.01672
-0.01676
0.01
0.08
0.08
6
-15.171
-0.03301
-0.03322
-0.03280
-0.04
0.03
-0.14
7
-7.566
-0.01650
-0.01627
-0.01676
0.05
-0.09
0.12
8
0.000
0.00046
0.00045
0.00000
-0.11
-0.14
0.02
455.51
455.74
457.68
Intercept, ft-LT
-0.099
-0.063
-0.018
R squared
0.99996
0.99992
0.99992
GM measured, ft
4.643
4.645
4.665
ASTM F1321. Heeling moment plotted against tangent for each pendulum; slope of the fitted line / displacement = GM as measured. Port moments and port 
heel positive. Slack tank correction is added back to get the KG of the vessel with liquids taken as solid.
Heeling 
moment, ft-LT 
(+P)
Moment less fit, 
P1
Moment less fit, 
P2
Moment less fit, 
P3
Slope, ft-LT per unit 
tangent

--- page 6 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 3 Inclining
Page 6 of 23
As-inclined center of gravity
Displacement
98.109
LT
Sheet 2
GM as measured, mean of pendulums used
4.651
ft
Free surface of slack tanks
0.010
ft
Sheet 5: FO-P and FO-S slack
KMT at test trim
12.489
ft
Sheet 2
KG as inclined
7.828
ft
KMT - (GM + free surface)
LCB at test trim
45.599
ft aft FP
Sheet 2
LCG as inclined
45.548
ft aft FP
LCB - (KG - KB) x trim / L
-0.04
-0.03
-0.02
-0.01
0.00
0.01
0.02
0.03
0.04
-20
-15
-10
-5
0
5
10
15
20
Heeling moment against tangent
P1
P1 fit
P2
P2 fit
P3
P3 fit
tan heel (+ port)
Moment, ft-LT (+ port)

--- page 7 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 4 Light ship
Page 7 of 23
4. As inclined to light ship
Source
Test record sheets 5 and 6 (tank soundings and weight survey); as-inclined values from sheet 3 here; 2008 light ship from TM-0814-03 section 3
Units
lb as recorded, LT, feet, ft-LT
Method
Ref
Item
Weight, lb
Weight, LT
LCG, ft
VCG, ft
L moment, ft-LT
V moment, ft-LT
As inclined, 08 Jan 2026 (sheet 3)
+1
98.109
45.55
7.83
4468.65
767.96
Tank liquids off
FO-P
Fuel, port, 13.5 in
-1
-0.419
62.00
2.82
-25.95
-1.18
FO-S
Fuel, starboard, 13.25 in
-1
-0.411
62.00
2.80
-25.47
-1.15
PW-C
Potable water, full
-1
-1.489
50.50
2.34
-75.19
-3.48
SEW-C
Sewage, empty
-1
0.000
35.00
1.35
0.00
0.00
To come off: aboard at the test, not part of light ship
T-1
Test weight A (steel ingot bundle), in start position
1,152
-1
-0.514
40.00
7.90
-20.57
-4.06
T-2
Test weight B, in start position
1,148
-1
-0.513
44.00
7.90
-22.55
-4.05
T-3
Test weight C, in start position
1,155
-1
-0.516
40.00
7.90
-20.63
-4.07
T-4
Test weight D, in start position
1,149
-1
-0.513
44.00
7.90
-22.57
-4.05
D-1
N. Novak, test conductor, main deck
205
-1
-0.092
48.00
10.20
-4.39
-0.93
D-2
L. Hansen, pendulum 1
150
-1
-0.067
22.00
10.20
-1.47
-0.68
D-3
Yard hand, pendulum 2
190
-1
-0.085
45.00
10.20
-3.82
-0.87
D-4
Yard hand, pendulum 3, upper deck
175
-1
-0.078
67.00
18.00
-5.23
-1.41
D-5
Weight crew, 2 men, main deck CL
410
-1
-0.183
42.00
10.20
-7.69
-1.87
D-6
Pendulums, battens, oil troughs (3 sets)
135
-1
-0.060
46.00
10.00
-2.77
-0.60
D-7
Pallet jack and steel deck plates
465
-1
-0.208
42.00
7.60
-8.72
-1.58
D-8
Scaffold frames and planks, upper deck aft
690
-1
-0.308
71.00
16.40
-21.87
-5.05
D-9
Contractor tool chests (2), upper deck
380
-1
-0.170
30.00
16.10
-5.09
-2.73
D-10
Paint and sealant, saloon aft
240
-1
-0.107
68.00
8.10
-7.29
-0.87
D-11
Shore cable and 2 portable heaters
165
-1
-0.074
73.00
8.30
-5.38
-0.61
To go on: part of light ship, not aboard at the test
A-1
Upper deck bench seats, 12 ea. (on dock)
852
+1
0.380
54.00
16.10
20.54
6.12
A-2
Upper bar top, back bar and undercounter coolers
615
+1
0.275
25.50
16.80
7.00
4.61
A-3
Saloon tables and chairs (in container ashore)
1,385
+1
0.618
38.00
8.60
23.50
5.32
A-4
Life jackets, 165 adult + 17 child, in upper deck lockers
348
+1
0.155
60.00
15.60
9.32
2.42
A-5
Inflatable buoyant apparatus, 2 ea. w/ cradles (out for service)
510
+1
0.228
20.00
23.90
4.55
5.44
A-6
Side curtains, aft four bays (back-ordered)
184
+1
0.082
69.00
20.00
5.67
1.64
A-7
Portable extinguishers and fire locker gear
128
+1
0.057
47.00
9.50
2.69
0.54
A-8
Sound system and upper deck speakers
96
+1
0.043
48.00
21.30
2.06
0.91
To be relocated: off at the test position, on at the final position
R-1
Anchor and 60 ft chain, from test position
312
-1
-0.139
79.00
7.60
-11.00
-1.06
R-1
Anchor and 60 ft chain, to final position
312
+1
0.139
-1.00
9.40
-0.14
1.31
R-2
Portable gangway, from test position
224
-1
-0.100
50.00
15.20
-5.00
-1.52
R-2
Portable gangway, to final position
224
+1
0.100
75.00
8.10
7.50
0.81
LIGHT SHIP 2026
94.143
45.130
8.023
4248.69
755.27
Change from the light ship of record
Weight, LT
LCG, ft
VCG, ft
L moment, ft-LT
V moment, ft-LT
Light ship 2026 (this test)
94.1
45.13
8.02
4248.69
755.27
Light ship 2008 (inclined 21 May 2008)
86.9
45.60
7.62
3962.64
662.18
Change
+7.2
-0.47
+0.40
286.05
93.09
Center of the added weight (moment change / weight change)
39.5
12.9
Reasonableness: the net added weight centers high and forward of midships, which fits the hard top, raised wheelhouse and new bar.
Sum of weights and moments. +1 goes on, -1 comes off. Relocated items come off at the test position and go on at the final position. Light ship used as found, no margin (FE-STD-
07 section 1).
+1 on -1 
off

--- page 8 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 5 Tanks
Page 8 of 23
5. Tank liquids: at the test and in the five conditions
Source
TM-0814-03 section 6 tank tables (sheet 11 here); test soundings from test record sheet 5; percentages from FE-STD-07 section 2
Units
Inches, US gallons, LT, feet, ft-LT
Method
At the inclining test
Tank
Sounding, in
Slack? (1 yes)
Gallons
Weight, LT
VCG, ft
Remark
FO-P
13.50
1
132.0
0.419
2.82
0.51
Slack
FO-S
13.25
1
129.5
0.411
2.80
0.51
Slack, crossover shut
PW-C
23.81
0
400.0
1.489
2.34
0.00
Full, 400 gal, pressed up: no free surface
SEW-C
0.00
0
0.0
0.000
1.35
0.00
Pumped, flushed, opened
Total
2.318
1.02
In the five loading conditions
Gallons
Full gal
1 Departure
2 Mid trip
3 Arrival
FO-P
310.0
303.8
155.0
31.0
303.8
31.0
FO-S
310.0
303.8
155.0
31.0
303.8
31.0
PW-C
400.0
392.0
200.0
40.0
392.0
40.0
SEW-C
499.9
50.0
250.0
474.9
50.0
474.9
Weight, LT
LCG, ft
1 Departure
2 Mid trip
3 Arrival
FO-P
62.0
0.963
0.492
0.098
0.963
0.098
FO-S
62.0
0.963
0.492
0.098
0.963
0.098
PW-C
50.5
1.459
0.745
0.149
1.459
0.149
SEW-C
35.0
0.189
0.948
1.803
0.189
1.803
VCG, ft
1 Departure
2 Mid trip
3 Arrival
FO-P
3.54
2.91
2.39
3.54
2.39
FO-S
3.54
2.91
2.39
3.54
2.39
PW-C
2.32
1.85
1.45
2.32
1.45
SEW-C
1.45
1.82
2.25
1.45
2.25
Free surface, all slack
ft-LT
FO-P
0.51
FO-S
0.51
PW-C
1.93
SEW-C
3.07
Total, every condition
6.02
Percent of full gallons, then straight line interpolation in the tank table for weight and VCG. Free surface: every tank slack in every condition at the 
tabulated moment (FE-STD-07 section 3).
Free surface, ft-
LT
4 Departure, no 
pass.
5 Arrival, no 
pass.
4 Departure, no 
pass.
5 Arrival, no 
pass.
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 9 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 6 Areas
Page 9 of 23
6. Passenger centroids, windage and deck edge from HH-101 Rev D
Source
HH-101 Rev D DXF, vertices read from layers PAX-AREA, DECK and OUTL-*. Model units are feet, 1:1.
Units
Feet, square feet
Method
Passenger areas (one side of centerline for b)
Item
x fwd, ft
x aft, ft
Half breadth, ft
x centroid, ft
y centroid, ft
Note
Main deck, dashed area
15.00
71.00
8.30
464.80
43.00
4.150
Layer PAX-AREA
   less stair opening
62.00
70.00
1.75
-14.00
66.00
0.875
Stair 8.0 x 3.5 ft on centerline
Main deck, net
450.80
42.29
4.252
LCG of passengers, and b for passenger heel
Upper deck, dashed area
27.00
77.50
8.90
449.45
52.25
4.450
Layer PAX-AREA
   less stair opening
62.00
70.00
1.75
-14.00
66.00
0.875
Stair 8.0 x 3.5 ft on centerline
Upper deck, net
435.45
51.81
4.565
LCG of passengers, and b for passenger heel
Main deck edge, for freeboard (layer OUTL-HULL)
Point
x, ft
z above BL, ft
1
-5.0
8.90
2
0.0
8.50
3
10.0
7.85
4
20.0
7.40
5
30.0
7.10
6
41.0
7.00
7
82.0
7.00
Areas and centroids by the polygon (shoelace) formula. Hull area is taken above the 4.0 ft DWL here; sheets 7 to 9 correct it to the actual draft with the strip between 
4.0 ft and the waterline.
Area one side, 
sq ft
-10
0
10
20
30
40
50
60
70
80
90
0
5
10
15
20
25
Windage outlines above 4.0 ft DWL, ft
Hull above 4.0 ft DWL
Deckhouse (saloon)
Upper deck bulwark
Side curtains, closed
Canopy hard top
Wheelhouse
x aft of FP
z above BL

--- page 10 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 6 Areas
Page 10 of 23
Windage outlines (layers OUTL-*)
Outline
x, ft
z, ft
Area, sq ft
Centroid z, ft
Note
Hull above 4.0 ft DWL
-5.0
8.9
-42.50
-739.50
277.93
5.71
Bow overhang to x = -5 included
0.0
8.5
-85.00
-1389.75
10.0
7.85
-83.00
-1265.75
20.0
7.4
-80.00
-1160.00
30.0
7.1
-81.10
-1143.51
41.0
7.0
-287.00
-4018.00
82.0
7.0
-246.00
-2706.00
82.0
4.0
328.00
2624.00
0.0
4.0
10.00
106.00
-2.5
6.6
10.75
166.63
   (closes)
-5.0
8.9
Deckhouse (saloon)
13.0
7.715
-58.10
-878.18
507.85
10.95
Windows counted solid
20.0
7.4
-80.00
-1160.00
30.0
7.1
-81.10
-1143.51
41.0
7.0
-266.00
-3724.00
79.0
7.0
616.20
13433.16
79.0
14.8
976.80
28913.28
13.0
14.8
-92.11
-2073.74
   (closes)
13.0
7.715
Upper deck bulwark
23.0
14.8
-828.80
-24532.48
173.60
16.35
Solid
79.0
14.8
244.90
8008.23
79.0
17.9
1002.40
35885.92
23.0
17.9
-71.30
-2331.51
   (closes)
23.0
14.8
Side curtains, closed
23.0
17.9
-1002.40
-35885.92
229.60
19.95
Rolled down per FE-STD-07 and R. Medina
79.0
17.9
323.90
12923.61
79.0
22.0
1232.00
54208.00
23.0
22.0
-94.30
-3762.57
   (closes)
23.0
17.9
Canopy hard top
23.0
22.0
-1254.00
-55176.00
51.30
22.45
Solid
80.0
22.0
72.00
3232.80
80.0
22.9
1305.30
59782.74
23.0
22.9
-20.70
-929.43
   (closes)
23.0
22.0
Wheelhouse
15.0
14.8
-118.40
-3504.64
66.28
18.99
Clear of the bulwark and curtains, no overlap
23.0
14.8
197.80
7555.96
23.0
23.4
159.12
7446.82
16.2
23.4
-39.96
-1702.30
15.0
19.2
-66.00
-2244.00
   (closes)
15.0
14.8
Totals above the 4.0 ft DWL, solid only
Outline
Area, sq ft
Centroid z, ft
Moment, cu ft
Hull above 4.0 ft DWL
277.9
5.71
1587.6
Deckhouse (saloon)
507.8
10.95
5561.2
Upper deck bulwark
173.6
16.35
2838.4
Side curtains, closed
229.6
19.95
4580.5
Canopy hard top
51.3
22.45
1151.7
Wheelhouse
66.3
18.99
1258.6
Total
1306.6
12.99
16978.0
Stem point below DWL
3.0
1.9
Stem line from (0, 4.0) down to this point, used when the draft is under 4.0 ft
Cross term x1 z2 
- x2 z1
(z1 + z2) x cross 
term

--- page 11 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 7 Conditions A
Page 11 of 23
7. Case A: the five conditions at the requested split
Source
Light ship sheet 4; deadweight sheets 1, 5 and 6; hydrostatics sheet 10; maximum KG sheet 11 (TM-0814-03 section 4); criteria FE-STD-07 section 4
Units
LT fresh water, feet, square feet, degrees
Method
Case A: passengers on the upper deck
85
Passengers on the main deck
64
Weights and centers
Item
LCG, ft
Weight, LT
VCG, ft
1 Departure
2 Mid trip
3 Arrival
1
2
3
4
5
Light ship (sheet 4)
45.13
94.143
94.143
94.143
94.143
94.143
8.02
8.02
8.02
8.02
8.02
Passengers, upper deck
51.81
7.020
7.020
7.020
0.000
0.000
17.80
17.80
17.80
17.80
17.80
Passengers, main deck
42.29
5.286
5.286
5.286
0.000
0.000
10.00
10.00
10.00
10.00
10.00
Crew, wheelhouse
19.00
0.165
0.165
0.165
0.165
0.165
17.80
17.80
17.80
17.80
17.80
Crew, main deck
44.00
0.248
0.248
0.248
0.248
0.248
10.00
10.00
10.00
10.00
10.00
Bar stock, ice, kegs (upper deck)
25.50
0.290
0.145
0.073
0.290
0.073
17.30
17.30
17.30
17.30
17.30
Galley stores (main deck)
75.25
0.357
0.179
0.089
0.357
0.089
9.50
9.50
9.50
9.50
9.50
Fuel, port
62.00
0.963
0.492
0.098
0.963
0.098
3.54
2.91
2.39
3.54
2.39
Fuel, starboard
62.00
0.963
0.492
0.098
0.963
0.098
3.54
2.91
2.39
3.54
2.39
Potable water
50.50
1.459
0.745
0.149
1.459
0.149
2.32
1.85
1.45
2.32
1.45
Sewage
35.00
0.189
0.948
1.803
0.189
1.803
1.45
1.82
2.25
1.45
2.25
Displacement
LT
111.084
109.862
109.172
98.778
96.867
Sum
LCG
ft aft FP
45.767
45.501
45.262
45.524
44.950
Moments / displacement
KG
ft
8.619
8.635
8.659
7.892
7.924
Moments / displacement
Free surface, all tanks slack
ft-LT
6.02
6.02
6.02
6.02
6.02
Sheet 5
KG corrected for free surface
ft
8.673
8.690
8.714
7.953
7.986
KG + FS moment / displacement
Trim found where LCG lies on the vertical through LCB: LCG = LCB - (KG - KB) x trim / L, solved between the tabulated trims at the condition displacement. Draft, KM and 
freeboard are at that trim. Pass/fail uses unrounded values.
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 12 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 7 Conditions A
Page 12 of 23
Equilibrium draft and trim (values at the condition displacement for each tabulated trim)
Item
Unit
1 Departure
2 Mid trip
3 Arrival
Method
Table row, trim 0
13
13
12
10
9
Last tabulated displacement below
Table row, trim 0.5
13
12
12
9
9
Last tabulated displacement below
Table row, trim 1
12
12
12
9
9
Last tabulated displacement below
Table row, trim 1.5
12
12
12
9
8
Last tabulated displacement below
Fraction to next row, trim 0
0.4958
0.1726
0.9901
0.2263
0.7157
Straight line interpolation
Fraction to next row, trim 0.5
0.2505
0.9263
0.7434
0.9728
0.4602
Straight line interpolation
Fraction to next row, trim 1
0.9985
0.6726
0.4887
0.7093
0.1953
Straight line interpolation
Fraction to next row, trim 1.5
0.7364
0.4097
0.2253
0.4362
0.9207
Straight line interpolation
Midships draft, trim 0
ft
4.250
4.217
4.199
3.923
3.872
Sheet 10
Midships draft, trim 0.5
ft
4.225
4.193
4.174
3.897
3.846
Sheet 10
Midships draft, trim 1
ft
4.200
4.167
4.149
3.871
3.820
Sheet 10
Midships draft, trim 1.5
ft
4.174
4.141
4.123
3.844
3.792
Sheet 10
KMT, trim 0
ft
11.697
11.762
11.799
12.457
12.597
Sheet 10
KMT, trim 0.5
ft
11.684
11.749
11.788
12.443
12.585
Sheet 10
KMT, trim 1
ft
11.675
11.743
11.782
12.437
12.576
Sheet 10
KMT, trim 1.5
ft
11.677
11.743
11.781
12.437
12.574
Sheet 10
LCB, trim 0
ft
44.055
44.045
44.040
43.939
43.916
Sheet 10
LCB, trim 0.5
ft
45.003
45.000
45.000
44.990
44.985
Sheet 10
LCB, trim 1
ft
45.950
45.957
45.960
46.026
46.036
Sheet 10
LCB, trim 1.5
ft
46.873
46.890
46.899
47.054
47.084
Sheet 10
KB, trim 0
ft
2.674
2.656
2.646
2.498
2.471
Sheet 10
KB, trim 0.5
ft
2.677
2.659
2.649
2.502
2.474
Sheet 10
KB, trim 1
ft
2.686
2.668
2.658
2.511
2.483
Sheet 10
KB, trim 1.5
ft
2.699
2.682
2.673
2.526
2.499
Sheet 10
LCG that balances at trim 0
ft
44.055
44.045
44.040
43.939
43.916
LCB - (KG - KB) x trim / L
LCG that balances at trim 0.5
ft
44.966
44.964
44.963
44.957
44.951
LCB - (KG - KB) x trim / L
LCG that balances at trim 1
ft
45.878
45.884
45.887
45.960
45.970
LCB - (KG - KB) x trim / L
LCG that balances at trim 1.5
ft
46.765
46.781
46.789
46.956
46.985
LCB - (KG - KB) x trim / L
Trim interval
2
2
2
2
1
Bracket holding the condition LCG
Fraction in interval
0.8782
0.5841
0.3230
0.5648
0.9983
Trim by stern
ft
0.939
0.792
0.661
0.782
0.499
Midships draft
ft
4.203
4.178
4.166
3.882
3.846
KMT
ft
11.676
11.746
11.786
12.440
12.585
GM available, free surface included
ft
3.003
3.056
3.072
4.486
4.599
KMT - corrected KG
Least freeboard to main deck edge
ft
2.328
2.426
2.503
2.726
2.904
Least over deck edge points, sheet 6
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 13 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 7 Conditions A
Page 13 of 23
4.1 Weather, 46 CFR 170.170: GM required = P A H / (displacement x tan T)
Item
Unit
1 Departure
2 Mid trip
3 Arrival
Method
Stem at waterline, x
ft
-0.20
-0.17
-0.16
0.17
0.22
Sheet 6 stem line
Hull strip, 4.0 ft DWL to waterline
sq ft
16.7
14.6
13.6
-9.6
-12.6
Minus where draft is under 4.0 ft
A, area above waterline incl. 3%
sq ft
1328.6
1330.7
1331.7
1355.7
1358.7
(Sheet 6 total - strip) x 1.03
Centroid of A above baseline
ft
13.11
13.10
13.09
12.93
12.91
Strip taken at its mid height
H, centroid to half draft
ft
11.01
11.01
11.01
10.99
10.98
T, immerses half the freeboard
deg
6.81
7.09
7.31
7.96
8.47
Not more than 14 deg; half beam 9.75 ft
GM required, weather
ft
2.794
2.714
2.649
2.732
2.621
GM available less required
ft
+0.209
+0.341
+0.422
+1.754
+1.978
Weather check
PASS
PASS
PASS
PASS
PASS
4.2 Passenger heel, 46 CFR 171.050: GM required = (W / displacement)(2/3)(b) / tan T
W, passengers
LT
12.306
12.306
12.306
0.000
0.000
b, mean weighted by passengers
ft
4.430
4.430
4.430
0.000
0.000
Sheet 6 y centroids
T, deck edge at the water
deg
13.43
13.97
14.00
14.00
14.00
Not more than 14 deg
GM required, passenger heel
ft
1.371
1.330
1.335
0.000
0.000
GM available less required
ft
+1.633
+1.726
+1.736
+4.486
+4.599
Passenger heel check
PASS
PASS
PASS
PASS
PASS
4.3 Damage: corrected KG not above the maximum KG in TM-0814-03 section 4
Maximum KG
ft
8.583
8.597
8.605
8.737
8.764
Sheet 11, at displacement
KG corrected for free surface
ft
8.673
8.690
8.714
7.953
7.986
Maximum KG less corrected KG
ft
-0.090
-0.093
-0.109
+0.784
+0.778
Damage check
FAIL
FAIL
FAIL
PASS
PASS
Result
Inside the table ranges?
Yes
Yes
Yes
Yes
Yes
90 to 120 LT, trim 0 to 1.5 ft
All three criteria
FAIL
FAIL
FAIL
PASS
PASS
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 14 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 8 Conditions B
Page 14 of 23
8. Case B: the five conditions at the upper deck limit
Source
Light ship sheet 4; deadweight sheets 1, 5 and 6; hydrostatics sheet 10; maximum KG sheet 11 (TM-0814-03 section 4); criteria FE-STD-07 section 4
Units
LT fresh water, feet, square feet, degrees
Method
Case B: passengers on the upper deck
66
Passengers on the main deck
83
Weights and centers
Item
LCG, ft
Weight, LT
VCG, ft
1 Departure
2 Mid trip
3 Arrival
1
2
3
4
5
Light ship (sheet 4)
45.13
94.143
94.143
94.143
94.143
94.143
8.02
8.02
8.02
8.02
8.02
Passengers, upper deck
51.81
5.451
5.451
5.451
0.000
0.000
17.80
17.80
17.80
17.80
17.80
Passengers, main deck
42.29
6.855
6.855
6.855
0.000
0.000
10.00
10.00
10.00
10.00
10.00
Crew, wheelhouse
19.00
0.165
0.165
0.165
0.165
0.165
17.80
17.80
17.80
17.80
17.80
Crew, main deck
44.00
0.248
0.248
0.248
0.248
0.248
10.00
10.00
10.00
10.00
10.00
Bar stock, ice, kegs (upper deck)
25.50
0.290
0.145
0.073
0.290
0.073
17.30
17.30
17.30
17.30
17.30
Galley stores (main deck)
75.25
0.357
0.179
0.089
0.357
0.089
9.50
9.50
9.50
9.50
9.50
Fuel, port
62.00
0.963
0.492
0.098
0.963
0.098
3.54
2.91
2.39
3.54
2.39
Fuel, starboard
62.00
0.963
0.492
0.098
0.963
0.098
3.54
2.91
2.39
3.54
2.39
Potable water
50.50
1.459
0.745
0.149
1.459
0.149
2.32
1.85
1.45
2.32
1.45
Sewage
35.00
0.189
0.948
1.803
0.189
1.803
1.45
1.82
2.25
1.45
2.25
Displacement
LT
111.084
109.862
109.172
98.778
96.867
Sum
LCG
ft aft FP
45.632
45.365
45.125
45.524
44.950
Moments / displacement
KG
ft
8.508
8.524
8.547
7.892
7.924
Moments / displacement
Free surface, all tanks slack
ft-LT
6.02
6.02
6.02
6.02
6.02
Sheet 5
KG corrected for free surface
ft
8.563
8.579
8.602
7.953
7.986
KG + FS moment / displacement
Trim found where LCG lies on the vertical through LCB: LCG = LCB - (KG - KB) x trim / L, solved between the tabulated trims at the condition displacement. Draft, KM and 
freeboard are at that trim. Pass/fail uses unrounded values.
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 15 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 8 Conditions B
Page 15 of 23
Equilibrium draft and trim (values at the condition displacement for each tabulated trim)
Item
Unit
1 Departure
2 Mid trip
3 Arrival
Method
Table row, trim 0
13
13
12
10
9
Last tabulated displacement below
Table row, trim 0.5
13
12
12
9
9
Last tabulated displacement below
Table row, trim 1
12
12
12
9
9
Last tabulated displacement below
Table row, trim 1.5
12
12
12
9
8
Last tabulated displacement below
Fraction to next row, trim 0
0.4958
0.1726
0.9901
0.2263
0.7157
Straight line interpolation
Fraction to next row, trim 0.5
0.2505
0.9263
0.7434
0.9728
0.4602
Straight line interpolation
Fraction to next row, trim 1
0.9985
0.6726
0.4887
0.7093
0.1953
Straight line interpolation
Fraction to next row, trim 1.5
0.7364
0.4097
0.2253
0.4362
0.9207
Straight line interpolation
Midships draft, trim 0
ft
4.250
4.217
4.199
3.923
3.872
Sheet 10
Midships draft, trim 0.5
ft
4.225
4.193
4.174
3.897
3.846
Sheet 10
Midships draft, trim 1
ft
4.200
4.167
4.149
3.871
3.820
Sheet 10
Midships draft, trim 1.5
ft
4.174
4.141
4.123
3.844
3.792
Sheet 10
KMT, trim 0
ft
11.697
11.762
11.799
12.457
12.597
Sheet 10
KMT, trim 0.5
ft
11.684
11.749
11.788
12.443
12.585
Sheet 10
KMT, trim 1
ft
11.675
11.743
11.782
12.437
12.576
Sheet 10
KMT, trim 1.5
ft
11.677
11.743
11.781
12.437
12.574
Sheet 10
LCB, trim 0
ft
44.055
44.045
44.040
43.939
43.916
Sheet 10
LCB, trim 0.5
ft
45.003
45.000
45.000
44.990
44.985
Sheet 10
LCB, trim 1
ft
45.950
45.957
45.960
46.026
46.036
Sheet 10
LCB, trim 1.5
ft
46.873
46.890
46.899
47.054
47.084
Sheet 10
KB, trim 0
ft
2.674
2.656
2.646
2.498
2.471
Sheet 10
KB, trim 0.5
ft
2.677
2.659
2.649
2.502
2.474
Sheet 10
KB, trim 1
ft
2.686
2.668
2.658
2.511
2.483
Sheet 10
KB, trim 1.5
ft
2.699
2.682
2.673
2.526
2.499
Sheet 10
LCG that balances at trim 0
ft
44.055
44.045
44.040
43.939
43.916
LCB - (KG - KB) x trim / L
LCG that balances at trim 0.5
ft
44.967
44.964
44.964
44.957
44.951
LCB - (KG - KB) x trim / L
LCG that balances at trim 1
ft
45.879
45.885
45.888
45.960
45.970
LCB - (KG - KB) x trim / L
LCG that balances at trim 1.5
ft
46.767
46.783
46.791
46.956
46.985
LCB - (KG - KB) x trim / L
Trim interval
2
2
2
2
1
Bracket holding the condition LCG
Fraction in interval
0.7293
0.4352
0.1739
0.5648
0.9983
Trim by stern
ft
0.865
0.718
0.587
0.782
0.499
Midships draft
ft
4.207
4.182
4.170
3.882
3.846
KMT
ft
11.678
11.746
11.787
12.440
12.585
GM available, free surface included
ft
3.115
3.168
3.185
4.486
4.599
KMT - corrected KG
Least freeboard to main deck edge
ft
2.361
2.460
2.537
2.726
2.904
Least over deck edge points, sheet 6
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 16 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 8 Conditions B
Page 16 of 23
4.1 Weather, 46 CFR 170.170: GM required = P A H / (displacement x tan T)
Item
Unit
1 Departure
2 Mid trip
3 Arrival
Method
Stem at waterline, x
ft
-0.20
-0.17
-0.16
0.17
0.22
Sheet 6 stem line
Hull strip, 4.0 ft DWL to waterline
sq ft
17.0
14.9
13.9
-9.6
-12.6
Minus where draft is under 4.0 ft
A, area above waterline incl. 3%
sq ft
1328.3
1330.4
1331.4
1355.7
1358.7
(Sheet 6 total - strip) x 1.03
Centroid of A above baseline
ft
13.11
13.10
13.09
12.93
12.91
Strip taken at its mid height
H, centroid to half draft
ft
11.01
11.01
11.01
10.99
10.98
T, immerses half the freeboard
deg
6.90
7.19
7.41
7.96
8.47
Not more than 14 deg; half beam 9.75 ft
GM required, weather
ft
2.754
2.677
2.614
2.732
2.621
GM available less required
ft
+0.361
+0.491
+0.571
+1.754
+1.978
Weather check
PASS
PASS
PASS
PASS
PASS
4.2 Passenger heel, 46 CFR 171.050: GM required = (W / displacement)(2/3)(b) / tan T
W, passengers
LT
12.306
12.306
12.306
0.000
0.000
b, mean weighted by passengers
ft
4.390
4.390
4.390
0.000
0.000
Sheet 6 y centroids
T, deck edge at the water
deg
13.61
14.00
14.00
14.00
14.00
Not more than 14 deg
GM required, passenger heel
ft
1.339
1.315
1.323
0.000
0.000
GM available less required
ft
+1.776
+1.853
+1.861
+4.486
+4.599
Passenger heel check
PASS
PASS
PASS
PASS
PASS
4.3 Damage: corrected KG not above the maximum KG in TM-0814-03 section 4
Maximum KG
ft
8.583
8.597
8.605
8.737
8.764
Sheet 11, at displacement
KG corrected for free surface
ft
8.563
8.579
8.602
7.953
7.986
Maximum KG less corrected KG
ft
+0.020
+0.018
+0.003
+0.784
+0.778
Damage check
PASS
PASS
PASS
PASS
PASS
Result
Inside the table ranges?
Yes
Yes
Yes
Yes
Yes
90 to 120 LT, trim 0 to 1.5 ft
All three criteria
PASS
PASS
PASS
PASS
PASS
4 Departure, no 
pass.
5 Arrival, no 
pass.

--- page 17 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 9 Upper limit
Page 17 of 23
9. Most passengers on the upper deck with the full number aboard
Source
Working sheets 9a, 9b, 9c (conditions 1, 2, 3); conditions 4 and 5 from sheet 7 (they do not change with the split)
Units
Persons; margins in feet. Positive margin passes.
Method
Result
Most passengers on the upper deck with the full number aboard
66
Last row before any check fails
Passengers on the main deck at that number
83
Today up to 89 (149 less 60)
Least margin of any criterion at the limit
+0.0027
ft; shown to 0.0001 ft because it is thin
Least margin with one more person upstairs
-0.0032
ft
Least margin at the requested number
-0.1095
ft
KG change for each person moved upstairs, arrival
0.0059
ft
Check: sheet 7 arrival KG margin less the same row here
0.000000
ft; should be zero
Check: sheet 8 arrival KG margin less the same row here
0.000000
ft; should be zero
Margins at each split, ft (green row: limit; orange row: requested)
Passengers
Weather, GM margin
Passenger heel, GM margin
Damage, KG margin
Result
Upper deck
Main deck
Departure
Mid trip
Arrival
Departure
Mid trip
Arrival
Departure
Mid trip
Arrival
Least margin
All pass (1)
55
94
+0.448
+0.577
+0.656
+1.858
+1.925
+1.934
+0.0842
+0.0826
+0.0676
+0.0676
1
56
93
+0.440
+0.569
+0.649
+1.851
+1.918
+1.927
+0.0784
+0.0768
+0.0617
+0.0617
1
57
92
+0.432
+0.561
+0.641
+1.843
+1.912
+1.921
+0.0726
+0.0709
+0.0558
+0.0558
1
58
91
+0.424
+0.554
+0.633
+1.836
+1.905
+1.914
+0.0668
+0.0650
+0.0499
+0.0499
1
59
90
+0.416
+0.546
+0.625
+1.828
+1.899
+1.907
+0.0610
+0.0592
+0.0440
+0.0440
1
60
89
+0.408
+0.538
+0.617
+1.821
+1.892
+1.901
+0.0552
+0.0533
+0.0381
+0.0381
1
61
88
+0.400
+0.530
+0.610
+1.813
+1.886
+1.894
+0.0494
+0.0474
+0.0322
+0.0322
1
62
87
+0.393
+0.522
+0.602
+1.806
+1.879
+1.888
+0.0436
+0.0416
+0.0263
+0.0263
1
63
86
+0.385
+0.514
+0.594
+1.798
+1.873
+1.881
+0.0378
+0.0357
+0.0204
+0.0204
1
64
85
+0.377
+0.507
+0.586
+1.791
+1.866
+1.875
+0.0320
+0.0299
+0.0145
+0.0145
1
65
84
+0.369
+0.499
+0.579
+1.783
+1.860
+1.868
+0.0262
+0.0240
+0.0086
+0.0086
1
66
83
+0.361
+0.491
+0.571
+1.776
+1.853
+1.861
+0.0204
+0.0181
+0.0027
+0.0027
1
67
82
+0.353
+0.483
+0.563
+1.768
+1.846
+1.855
+0.0146
+0.0123
-0.0032
-0.0032
0
68
81
+0.345
+0.475
+0.555
+1.761
+1.840
+1.848
+0.0088
+0.0064
-0.0091
-0.0091
0
69
80
+0.337
+0.467
+0.547
+1.753
+1.833
+1.842
+0.0030
+0.0005
-0.0150
-0.0150
0
70
79
+0.329
+0.460
+0.540
+1.746
+1.827
+1.835
-0.0028
-0.0053
-0.0209
-0.0209
0
71
78
+0.321
+0.452
+0.532
+1.738
+1.820
+1.828
-0.0086
-0.0112
-0.0268
-0.0268
0
72
77
+0.313
+0.444
+0.524
+1.731
+1.814
+1.822
-0.0144
-0.0171
-0.0327
-0.0327
0
73
76
+0.305
+0.436
+0.516
+1.723
+1.807
+1.815
-0.0202
-0.0229
-0.0386
-0.0386
0
74
75
+0.297
+0.428
+0.508
+1.716
+1.801
+1.809
-0.0260
-0.0288
-0.0445
-0.0445
0
75
74
+0.289
+0.420
+0.500
+1.708
+1.794
+1.802
-0.0318
-0.0346
-0.0504
-0.0504
0
76
73
+0.281
+0.412
+0.493
+1.701
+1.788
+1.796
-0.0376
-0.0405
-0.0564
-0.0564
0
77
72
+0.273
+0.404
+0.485
+1.693
+1.781
+1.789
-0.0434
-0.0464
-0.0623
-0.0623
0
78
71
+0.265
+0.397
+0.477
+1.686
+1.775
+1.782
-0.0492
-0.0522
-0.0682
-0.0682
0
79
70
+0.257
+0.389
+0.469
+1.678
+1.768
+1.776
-0.0550
-0.0581
-0.0741
-0.0741
0
80
69
+0.249
+0.381
+0.461
+1.671
+1.761
+1.769
-0.0608
-0.0640
-0.0800
-0.0800
0
81
68
+0.241
+0.373
+0.454
+1.663
+1.755
+1.763
-0.0666
-0.0698
-0.0859
-0.0859
0
82
67
+0.233
+0.365
+0.446
+1.655
+1.748
+1.756
-0.0724
-0.0757
-0.0918
-0.0918
0
83
66
+0.225
+0.357
+0.438
+1.648
+1.741
+1.749
-0.0782
-0.0816
-0.0977
-0.0977
0
84
65
+0.217
+0.349
+0.430
+1.640
+1.734
+1.743
-0.0840
-0.0874
-0.1036
-0.1036
0
85
64
+0.209
+0.341
+0.422
+1.633
+1.726
+1.736
-0.0898
-0.0933
-0.1095
-0.1095
0
86
63
+0.201
+0.333
+0.414
+1.625
+1.719
+1.730
-0.0956
-0.0991
-0.1154
-0.1154
0
87
62
+0.193
+0.325
+0.407
+1.618
+1.711
+1.723
-0.1014
-0.1050
-0.1213
-0.1213
0
88
61
+0.185
+0.318
+0.399
+1.610
+1.704
+1.717
-0.1072
-0.1109
-0.1272
-0.1272
0
89
60
+0.177
+0.310
+0.391
+1.603
+1.696
+1.710
-0.1130
-0.1167
-0.1331
-0.1331
0
90
59
+0.169
+0.302
+0.383
+1.595
+1.689
+1.703
-0.1188
-0.1226
-0.1390
-0.1390
0
Every split from 0 up is run through the same equations as sheets 7 and 8. The limit is the last number before any criterion fails. Rows 0 to 54 and 91 to 149 are grouped and folded; 
use the + in the left margin to open them.

--- page 18 of 23 ---
M/V HAVASU HERON, Hull 214, O.N. 1208846
Light ship and intact stability calculation
Sheet: 9a Dep
Page 18 of 23
9a. Working for condition 1, Departure
Source
Displacement, moments without passengers and hydrostatics at the four tabulated trims: sheet 7. Geometry: sheets 1 and 6.
Units
LT, feet, square feet
Method
Same equations as sheets 7 and 8, one row per split. Displacement is the same on every row, so only the centers and what follows from them change. Rows outside 55 to 90 are folded.
Displacement, LT
111.084
Weight per passenger, LT
0.08259
L moment without passengers, ft-LT
4496.75
Free surface, ft
0.0542
V moment without passengers, ft-LT
779.59
Maximum KG, ft
8.583
LCG, ft
KG, ft
Trim, ft
Draft, ft
KMT, ft
GM, ft
A, sq ft
H, ft
b, ft
Margin KG Pass (1)
55
94
45.554
8.4447
8.4989
44.055
44.967
45.880
46.768
0.822
4.209
11.678
3.179
2.380
1328.1
11.01
2.731
+0.448
4.367
1.321
+1.858
+0.0842
1
56
93
45.561
8.4505
8.5047
44.055
44.967
45.880
46.768
0.826
4.209
11.678
3.174
2.379
1328.1
11.01
2.733
+0.440
4.369
1.323
+1.851
+0.0784
1
57
92
45.568
8.4563
8.5105
44.055
44.967
45.880
46.768
0.829
4.208
11.678
3.168
2.377
1328.1
11.01
2.735
+0.432
4.372
1.324
+1.843
+0.0726
1
58
91
45.575
8.4621
8.5163
44.055
44.967
45.880
46.768
0.833
4.208
11.678
3.162
2.375
1328.1
11.01
2.738
+0.424
4.374
1.326
+1.836
+0.0668
1
59
90
45.583
8.4679
8.5221
44.055
44.967
45.880
46.768
0.837
4.208
11.678
3.156
2.373
1328.2
11.01
2.740
+0.416
4.376
1.328
+1.828
+0.0610
1
60
89
45.590
8.4737
8.5279
44.055
44.967
45.879
46.768

… (the rest is in the original file)
```

## Havasu\_Heron\_Stability\_Calc.xlsx

[Open the file](output/Havasu_Heron_Stability_Calc.xlsx) · Excel workbook, 314 KB

**Sheet: Summary**

| M/V Havasu Heron: upper deck passenger limit after the refit |   |   |   |   |   |
|---|---|---|---|---|---|
| Stability calculation, January 2026. Inclined 08 January 2026 at Bridgewater Channel Boat Works. |   |   |   |   |   |
| 66 |   | is the most passengers allowed upstairs with 149 aboard. The other 83 stay on the main deck. |   |   |   |
| 85 upstairs does not pass. With that many people up high, the loaded boat is too top-heavy to meet the limit for flooding damage. It does pass the checks for wind and for passengers crowding to one side. |   |   |   |   |   |
| Pass or fail for each loading condition |   |   |   |   |   |
| Condition |   | 85 up, 64 down | 66 up, 83 down | What fails with 85 up |   |
| 1. Leaving the dock, full boat |   | FAIL | PASS | Flooding damage limit, by 0.09 ft. |   |
| 2. Mid trip, full boat |   | FAIL | PASS | Flooding damage limit, by 0.09 ft. |   |
| 3. Coming back, full boat |   | FAIL | PASS | Flooding damage limit, by 0.11 ft. |   |
| 4. Leaving the dock, no passengers |   | PASS | PASS | Nothing |   |
| 5. Coming back, no passengers |   | PASS | PASS | Nothing |   |
| Conditions 4 and 5 have no passengers aboard, so the split makes no difference to them. |   |   |   |   |   |
| What this means for operations |   |   |   |   |   |
| The sign stays at 60 upstairs until the Coast Guard approves a new number. |   |   |   |   |   |
| If 66 is approved, that is 6 more upstairs than today. Please do not sell trips on it before then. |   |   |   |   |   |
| 66 is the top of what the boat can carry upstairs, with no spare. One more person fails. A small correction in the Coast Guard review could take it down by one or two. |   |   |   |   |   |
| Light ship: the empty boat, ready for service |   |   |   |   |   |
|   | Weight, long tons | LCG, ft aft of FP | VCG, ft above baseline | Note |   |
| New, January 2026 | 94.1434 | 45.13 | 8.0225 | Used for every condition above |   |
| Old, May 2008 | 86.9 | 45.6 | 7.62 | Replaced by the new figures |   |
| Change | 7.2434 | -0.47 | 0.4025 | Heavier, higher, further forward |   |
| LCG is the fore and aft center of gravity and VCG is its height. FP is the forward end of the 82 ft design length. |   |   |   |   |   |
| Prepared by: |   | Reviewed by: |   |   | Date: |

**Sheet: 1 Inputs**

| 1. Inputs and basis |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source | FE-STD-07 Rev 5; TM-0814-03 Rev 3 (Tidewell &amp; Marsh, 24 Oct 2025); drawing HH-101 Rev D; R. Medina email 13 Jan 2026; inclining test record 08 Jan 2026 (form BCBW-31) |   |   |   |   |   |
| Units | Feet, long tons (2,240 lb), degrees, unless shown. LCG aft of FP. VCG above molded baseline. |   |   |   |   |   |
| Method | Blue on yellow cells are inputs; everything else is a formula. To try another passenger split, change the upper deck number in case A below. The whole workbook follows. |   |   |   |   |   |
| Passenger split |   |   |   |   |   |   |
| Item | Value | Unit | Source or note |   |   |   |
| Passengers aboard, full | 149 | persons | COI and M. Sorensen notes 14 Jan 2026. Keep at 149 or below (limit of the table on sheet 9). |   |   |   |
| Case A: on the upper deck (requested) | 85 | persons | C. Jones and R. Medina. CHANGE THIS CELL to try another split; sheet 7 and the Summary follow. |   |   |   |
| Case B: on the upper deck (calculated limit) | 66 | persons | Formula, from sheet 9. Drives sheet 8. |   |   |   |
| Upper deck limit on the certificate today | 60 | persons | COI 2008, quoted in TM-0814-03 section 1 |   |   |   |
| Weights and locations |   |   |   |   |   |   |
| Weight per person, with effects | 185 | lb | FE-STD-07 section 3 |   |   |   |
| Pounds per long ton | 2240 | lb | FE-STD-07 |   |   |   |
| Main deck above baseline, in way of house | 7 | ft | HH-101 Rev D |   |   |   |
| Upper deck and wheelhouse deck above baseline | 14.8 | ft | HH-101 Rev D, notes 4 and 6 |   |   |   |
| Person VCG above deck | 3 | ft | FE-STD-07 section 3 |   |   |   |
| Stores VCG above deck | 2.5 | ft | FE-STD-07 section 3 |   |   |   |
| Frame spacing, Fr 0 at FP | 2 | ft | HH-101 Rev D, note 3 |   |   |   |
| Crew in wheelhouse | 2 | persons | R. Medina: captain and one deckhand |   |   |   |
| at frame | 9.5 | frame | R. Medina: Fr 9 1/2, which is 19.0 ft aft of FP |   |   |   |
| Crew on main deck | 3 | persons | R. Medina |   |   |   |
| at frame | 22 | frame | R. Medina: Fr 22, which is 44.0 ft aft of FP |   |   |   |
| Upper bar stock, ice and kegs, full | 650 | lb | R. Medina |   |   |   |
| LCG, center of bar | 25.5 | ft | HH-101 Rev D: bar from x = 24.2 to 26.8 |   |   |   |
| Galley food, linens and supplies, full | 800 | lb | R. Medina |   |   |   |
| LCG, center of galley | 75.25 | ft | HH-101 Rev D: galley from x = 71.5 to 79.0 |   |   |   |
| Vessel and criteria constants |   |   |   |   |   |   |
| Length between perpendiculars | 82 | ft | TM-0814-03 section 1 |   |   |   |
| Midships, aft of FP | 41 | ft | TM-0814-03 section 2 |   |   |   |
| Half molded beam at deck | 9.75 | ft | Half of 19.5 ft, TM-0814-03 section 1 |   |   |   |
| Largest heel angle T in the criteria | 14 | deg | FE-STD-07 sections 4.1 and 4.2 |   |   |   |
| Allowance for open rails, mast and antennas | 0.03 | of area | FE-STD-07 section 5, same centroid |   |   |   |
| Wind pressure P, protected waters | 0.0025 | LT/sq ft | FE-STD-07 section 4.1: 0.0025 + (L/14,200)^2 |   |   |   |
| Loading conditions, FE-STD-07 section 2 |   |   |   |   |   |   |
| Percent of full | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. | Note |
| Passengers | 1 | 1 | 1 | 0 | 0 | Crew of 5 aboard in every condition |
| Fuel | 0.98 | 0.5 | 0.1 | 0.98 | 0.1 | Both tanks |
| Potable water | 0.98 | 0.5 | 0.1 | 0.98 | 0.1 |   |
| Sewage | 0.1 | 0.5 | 0.95 | 0.1 | 0.95 |   |
| Stores and bar stock | 1 | 0.5 | 0.25 | 1 | 0.25 | Both lines |
| Assumptions and points for the reviewer |   |   |   |   |   |   |
| 1.  All three pendulums are used with equal weight, and every reading is kept. P3 gives a GM 0.4 to 0.5 percent above P1 and P2, mostly from its move 6 reading (re-read after a boat wake). To see the effect, set P3 to 0 on sheet 3, or clear that one reading. With P3 out, the upper deck limit is 65 … |   |   |   |   |   |   |
| 2.  The test record says the Coast Guard inspector witnessed all readings but the weight survey does not list the inspector aboard. Taken as off the boat. If aboard on the main deck, taking that person off would lower the light ship KG slightly, so the result here is on the safe side. |   |   |   |   |   |   |
| 3.  The -(KG - KB) x trim / L term in the LCG balance is about 0.05 ft at the test. It is applied the same way to the test and to the loading conditions. |   |   |   |   |   |   |
| 4.  The vessel is taken as upright. The 0.2 degree starboard list at the test was not corrected and no transverse moments are carried. |   |   |   |   |   |   |
| 5.  Side curtains are counted closed on all bays, including the four aft bays that were back-ordered at the test. Their weight is in the light ship (item A-6). |   |   |   |   |   |   |
| 6.  The open rail at x = 13 to 15 ft on the upper deck (layer RAIL-MAST) and the bow rail are covered by the 3 percent allowance. The skeg and rudder are below the waterline. |   |   |   |   |   |   |
| 7.  The bow is not passenger space (R. Medina: chained off underway). Main deck passengers are placed at the centroid of the dashed area on HH-101, less the stair. |   |   |   |   |   |   |
| 8.  With the upper deck at the limit, fewer people on the main deck is always the easier case: they stand at 10.0 ft, above the loaded KG, so taking them off lowers KG and raises the allowable KG. |   |   |   |   |   |   |
| 9.  The maximum KG curve is read from 90 to 120 LT. All conditions fall inside it and inside the 0 to 1.5 ft trim range of the hydrostatics (checked on sheets 7 and 8). |   |   |   |   |   |   |

**Sheet: 2 Drafts**

| 2. Inclining test: floating waterline and hydrostatics |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source | Test record sheet 2 (freeboards, 0905 on 08 Jan 2026); deck edge from HH-101 Rev D; hydrostatics from TM-0814-03 section 5 (sheet 10 here) |   |   |   |   |   |   |   |   |   |
| Units | Feet and inches as measured; feet, LT fresh water |   |   |   |   |   |   |   |   |   |
| Method | Draft = deck edge height less mean of port and starboard freeboard (mean removes list). Least squares straight line through five stations gives midships draft and trim. Hydrostatics interpolated on draft at each tabulated trim, then on trim. Hydrometer 1.000, so no density correction. |   |   |   |   |   |   |   |   |   |
| Freeboards and drafts |   |   |   |   |   |   |   |   |   |   |
| Station, ft aft of FP | Deck edge above BL, ft | Port, ft | Port, in | Stbd, ft | Stbd, in | Mean freeboard, ft | Draft, ft | Fitted draft, ft | Measured less fitted, ft | Deck edge read from HH-101, ft |
| 5 | 8.18 | 4 | 8.125 | 4 | 7.75 | 4.6615 | 3.5185 | 3.515 | 0.0035 | 8.175 |
| 22 | 7.34 | 3 | 8.25 | 3 | 7.625 | 3.6615 | 3.6785 | 3.6797 | -0.0012 | 7.34 |
| 41 | 7 | 3 | 2 | 3 | 1.375 | 3.1406 | 3.8594 | 3.8638 | -0.0044 | 7 |
| 60 | 7 | 2 | 11.875 | 2 | 11 | 2.9531 | 4.0469 | 4.0479 | -0.001 | 7 |
| 80 | 7 | 2 | 9.5 | 2 | 8.625 | 2.7552 | 4.2448 | 4.2416 | 0.0031 | 7 |
| Slope of fit | 0.0097 | ft/ft |   |   |   |   |   |   |   |   |
| Draft at FP | 3.4666 | ft | x = 0 |   |   |   |   |   |   |   |
| Draft at midships | 3.8638 | ft | x = 41 ft |   |   |   |   |   |   |   |
| Draft at AP | 4.261 | ft | x = 82 ft |   |   |   |   |   |   |   |
| Trim by stern | 0.7944 | ft | over 82 ft. The five drafts fall within 0.005 ft of the line: no hog or sag allowance. |   |   |   |   |   |   |   |
| Hydrostatics at the test waterline |   |   |   |   |   |   |   |   |   |   |
| Tabulated trim, ft | Table row | Fraction | Displ, LT | LCB, ft | KB, ft | KMT, ft |   |   |   |   |
| 0 | 9 | 0.6381 | 96.5766 | 43.9119 | 2.4665 | 12.6191 |   |   |   |   |
| 0.5 | 9 | 0.6381 | 97.5302 | 44.9864 | 2.4835 | 12.5352 |   |   |   |   |
| 1 | 9 | 0.6381 | 98.5138 | 46.0272 | 2.5068 | 12.4567 |   |   |   |   |
| 1.5 | 9 | 0.6381 | 99.5274 | 47.0417 | 2.5368 | 12.3838 |   |   |   |   |
| At test trim | 2 | 0.5889 | 98.1094 | 45.5993 | 2.4972 | 12.489 |   |   |   |   |

**Sheet: 3 Inclining**

| 3. Inclining test: GM and as-inclined center of gravity |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source | Test record sheets 3 and 4 (pendulums, moves, weights); sheet 5 (slack tanks); hydrostatics from sheet 2 here |   |   |   |   |   |   |   |
| Units | Pendulums in inches, weights in lb, moments in ft-LT |   |   |   |   |   |   |   |
| Method | ASTM F1321. Heeling moment plotted against tangent for each pendulum; slope of the fitted line / displacement = GM as measured. Port moments and port heel positive. Slack tank correction is added back to get the KG of the vessel with liquids taken as solid. |   |   |   |   |   |   |   |
| Test weights and pendulums |   |   |   |   |   |   |   |   |
| Weight | lb | Pendulum | Length, in | Use? (1 yes) | Location |   |   |   |
| A | 1152 | P1 | 87.25 | 1 | Main deck, x = 22 ft |   |   |   |
| B | 1148 | P2 | 88.5 | 1 | Main deck, x = 45 ft |   |   |   |
| C | 1155 | P3 | 84.75 | 1 | Upper deck aft, x = 67 ft |   |   |   |
| D | 1149 |   |   |   |   |   |   |   |
| Moves, moments and tangents |   |   |   |   |   |   |   |   |
| Move | Weight | From, ft (+P) | To, ft (+P) | Heeling moment, ft-LT (+P) | P1, in | P2, in | P3, in | Remark |
| 0 |   |   |   | 0 | 13.98 | 12 | 12 | Start |
| 1 | A | -7.5 | 7.25 | 7.5857 | 15.46 | 13.5 | 13.4 |   |
| 2 | B | -7.5 | 7.25 | 15.1451 | 16.9 | 14.94 | 14.82 |   |
| 3 | A | 7.25 | -7.5 | 7.5594 | 15.44 | 13.48 | 13.4 |   |
| 4 | B | 7.25 | -7.5 | 0 | 14 | 12 | 12.02 | Zero |
| 5 | C | 7.5 | -7.25 | -7.6055 | 12.54 | 10.52 | 10.58 |   |
| 6 | D | 7.5 | -7.25 | -15.1714 | 11.1 | 9.06 | 9.22 | P3 re-read after wake |
| 7 | C | -7.25 | 7.5 | -7.566 | 12.54 | 10.56 | 10.58 |   |
| 8 | D | -7.25 | 7.5 | 0 | 14.02 | 12.04 | 12 | Final zero |
| Move | Moment, ft-LT | tan P1 | tan P2 | tan P3 | Moment less fit, P1 | Moment less fit, P2 | Moment less fit, P3 |   |
| 0 | 0 | 0 | 0 | 0 | 0.0987 | 0.0631 | 0.0179 |   |
| 1 | 7.5857 | 0.017 | 0.0169 | 0.0165 | -0.0423 | -0.0756 | 0.043 |   |
| 2 | 15.1451 | 0.0335 | 0.0332 | 0.0333 | -0.0009 | 0.0684 | -0.0661 |   |
| 3 | 7.5594 | 0.0167 | 0.0167 | 0.0165 | 0.0357 | 0.001 | 0.0167 |   |
| 4 | 0 | 0.0002 | 0 | 0.0002 | -0.0057 | 0.0631 | -0.0902 |   |
| 5 | -7.6055 | -0.0165 | -0.0167 | -0.0168 | 0.0111 | 0.079 | 0.0809 |   |
| 6 | -15.1714 | -0.033 | -0.0332 | -0.0328 | -0.037 | 0.0314 | -0.1405 |   |
| 7 | -7.566 | -0.0165 | -0.0163 | -0.0168 | 0.0506 | -0.0875 | 0.1204 |   |
| 8 | 0 | 0.0005 | 0.0005 | 0 | -0.1102 | -0.1429 | 0.0179 |   |
| Slope, ft-LT per unit tangent |   | 455.512 | 455.739 | 457.682 |   |   |   |   |
| Intercept, ft-LT |   | -0.0987 | -0.0631 | -0.0179 |   |   |   |   |
| R squared |   | 1 | 0.9999 | 0.9999 |   |   |   |   |
| GM measured, ft |   | 4.6429 | 4.6452 | 4.665 |   |   |   |   |
| As-inclined center of gravity |   |   |   |   |   |   |   |   |
| Displacement |   |   | 98.1094 | LT | Sheet 2 |   |   |   |
| GM as measured, mean of pendulums used |   |   | 4.651 | ft |   |   |   |   |
| Free surface of slack tanks |   |   | 0.0104 | ft | Sheet 5: FO-P and FO-S slack |   |   |   |
| KMT at test trim |   |   | 12.489 | ft | Sheet 2 |   |   |   |
| KG as inclined |   |   | 7.8276 | ft | KMT - (GM + free surface) |   |   |   |
| LCB at test trim |   |   | 45.5993 | ft aft FP | Sheet 2 |   |   |   |
| LCG as inclined |   |   | 45.5477 | ft aft FP | LCB - (KG - KB) x trim / L |   |   |   |

(1 chart on this sheet)

**Sheet: 4 Light ship**

| 4. As inclined to light ship |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source | Test record sheets 5 and 6 (tank soundings and weight survey); as-inclined values from sheet 3 here; 2008 light ship from TM-0814-03 section 3 |   |   |   |   |   |   |   |
| Units | lb as recorded, LT, feet, ft-LT |   |   |   |   |   |   |   |
| Method | Sum of weights and moments. +1 goes on, -1 comes off. Relocated items come off at the test position and go on at the final position. Light ship used as found, no margin (FE-STD-07 section 1). |   |   |   |   |   |   |   |
| Ref | Item | Weight, lb | +1 on -1 off | Weight, LT | LCG, ft | VCG, ft | L moment, ft-LT | V moment, ft-LT |
|   | As inclined, 08 Jan 2026 (sheet 3) |   | 1 | 98.1094 | 45.5477 | 7.8276 | 4468.65 | 767.957 |
| Tank liquids off |   |   |   |   |   |   |   |   |
| FO-P | Fuel, port, 13.5 in |   | -1 | -0.4185 | 62 | 2.815 | -25.947 | -1.1781 |
| FO-S | Fuel, starboard, 13.25 in |   | -1 | -0.4108 | 62 | 2.8042 | -25.4665 | -1.1518 |
| PW-C | Potable water, full |   | -1 | -1.489 | 50.5 | 2.34 | -75.1945 | -3.4843 |
| SEW-C | Sewage, empty |   | -1 | 0 | 35 | 1.35 | 0 | 0 |
| To come off: aboard at the test, not part of light ship |   |   |   |   |   |   |   |   |
| T-1 | Test weight A (steel ingot bundle), in start position | 1152 | -1 | -0.5143 | 40 | 7.9 | -20.5714 | -4.0629 |
| T-2 | Test weight B, in start position | 1148 | -1 | -0.5125 | 44 | 7.9 | -22.55 | -4.0488 |
| T-3 | Test weight C, in start position | 1155 | -1 | -0.5156 | 40 | 7.9 | -20.625 | -4.0734 |
| T-4 | Test weight D, in start position | 1149 | -1 | -0.5129 | 44 | 7.9 | -22.5696 | -4.0523 |
| D-1 | N. Novak, test conductor, main deck | 205 | -1 | -0.0915 | 48 | 10.2 | -4.3929 | -0.9335 |
| D-2 | L. Hansen, pendulum 1 | 150 | -1 | -0.067 | 22 | 10.2 | -1.4732 | -0.683 |
| D-3 | Yard hand, pendulum 2 | 190 | -1 | -0.0848 | 45 | 10.2 | -3.817 | -0.8652 |
| D-4 | Yard hand, pendulum 3, upper deck | 175 | -1 | -0.0781 | 67 | 18 | -5.2344 | -1.4062 |
| D-5 | Weight crew, 2 men, main deck CL | 410 | -1 | -0.183 | 42 | 10.2 | -7.6875 | -1.867 |
| D-6 | Pendulums, battens, oil troughs (3 sets) | 135 | -1 | -0.0603 | 46 | 10 | -2.7723 | -0.6027 |
| D-7 | Pallet jack and steel deck plates | 465 | -1 | -0.2076 | 42 | 7.6 | -8.7188 | -1.5777 |
| D-8 | Scaffold frames and planks, upper deck aft | 690 | -1 | -0.308 | 71 | 16.4 | -21.8705 | -5.0518 |
| D-9 | Contractor tool chests (2), upper deck | 380 | -1 | -0.1696 | 30 | 16.1 | -5.0893 | -2.7313 |
| D-10 | Paint and sealant, saloon aft | 240 | -1 | -0.1071 | 68 | 8.1 | -7.2857 | -0.8679 |
| D-11 | Shore cable and 2 portable heaters | 165 | -1 | -0.0737 | 73 | 8.3 | -5.3772 | -0.6114 |
| To go on: part of light ship, not aboard at the test |   |   |   |   |   |   |   |   |
| A-1 | Upper deck bench seats, 12 ea. (on dock) | 852 | 1 | 0.3804 | 54 | 16.1 | 20.5393 | 6.1238 |
| A-2 | Upper bar top, back bar and undercounter coolers | 615 | 1 | 0.2746 | 25.5 | 16.8 | 7.0011 | 4.6125 |
| A-3 | Saloon tables and chairs (in container ashore) | 1385 | 1 | 0.6183 | 38 | 8.6 | 23.4955 | 5.3174 |
| A-4 | Life jackets, 165 adult + 17 child, in upper deck lockers | 348 | 1 | 0.1554 | 60 | 15.6 | 9.3214 | 2.4236 |
| A-5 | Inflatable buoyant apparatus, 2 ea. w/ cradles (out for service) | 510 | 1 | 0.2277 | 20 | 23.9 | 4.5536 | 5.4415 |
| A-6 | Side curtains, aft four bays (back-ordered) | 184 | 1 | 0.0821 | 69 | 20 | 5.6679 | 1.6429 |
| A-7 | Portable extinguishers and fire locker gear | 128 | 1 | 0.0571 | 47 | 9.5 | 2.6857 | 0.5429 |
| A-8 | Sound system and upper deck speakers | 96 | 1 | 0.0429 | 48 | 21.3 | 2.0571 | 0.9129 |
| To be relocated: off at the test position, on at the final position |   |   |   |   |   |   |   |   |
| R-1 | Anchor and 60 ft chain, from test position | 312 | -1 | -0.1393 | 79 | 7.6 | -11.0036 | -1.0586 |
| R-1 | Anchor and 60 ft chain, to final position | 312 | 1 | 0.1393 | -1 | 9.4 | -0.1393 | 1.3093 |
| R-2 | Portable gangway, from test position | 224 | -1 | -0.1 | 50 | 15.2 | -5 | -1.52 |
| R-2 | Portable gangway, to final position | 224 | 1 | 0.1 | 75 | 8.1 | 7.5 | 0.81 |
|   | LIGHT SHIP 2026 |   |   | 94.1434 | 45.13 | 8.0225 | 4248.69 | 755.266 |
| Change from the light ship of record |   |   |   |   |   |   |   |   |
|   |   |   |   | Weight, LT | LCG, ft | VCG, ft | L moment, ft-LT | V moment, ft-LT |
| Light ship 2026 (this test) |   |   |   | 94.1434 | 45.13 | 8.0225 | 4248.69 | 755.266 |
| Light ship 2008 (inclined 21 May 2008) |   |   |   | 86.9 | 45.6 | 7.62 | 3962.64 | 662.178 |
| Change |   |   |   | 7.2434 | -0.47 | 0.4025 | 286.049 | 93.0879 |
| Center of the added weight (moment change / weight change) |   |   |   |   | 39.491 | 12.8514 |   |   |
| Reasonableness: the net added weight centers high and forward of midships, which fits the hard top, raised wheelhouse and new bar. |   |   |   |   |   |   |   |   |

**Sheet: 5 Tanks**

| 5. Tank liquids: at the test and in the five conditions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source | TM-0814-03 section 6 tank tables (sheet 11 here); test soundings from test record sheet 5; percentages from FE-STD-07 section 2 |   |   |   |   |   |   |
| Units | Inches, US gallons, LT, feet, ft-LT |   |   |   |   |   |   |
| Method | Percent of full gallons, then straight line interpolation in the tank table for weight and VCG. Free surface: every tank slack in every condition at the tabulated moment (FE-STD-07 section 3). |   |   |   |   |   |   |
| At the inclining test |   |   |   |   |   |   |   |
| Tank | Sounding, in | Slack? (1 yes) | Gallons | Weight, LT | VCG, ft | Free surface, ft-LT | Remark |
| FO-P | 13.5 | 1 | 131.95 | 0.4185 | 2.815 | 0.51 | Slack |
| FO-S | 13.25 | 1 | 129.508 | 0.4108 | 2.8042 | 0.51 | Slack, crossover shut |
| PW-C | 23.81 | 0 | 400 | 1.489 | 2.34 | 0 | Full, 400 gal, pressed up: no free surface |
| SEW-C | 0 | 0 | 0 | 0 | 1.35 | 0 | Pumped, flushed, opened |
| Total |   |   |   | 2.3182 |   | 1.02 |   |
| In the five loading conditions |   |   |   |   |   |   |   |
| Gallons | Full gal | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. |   |
| FO-P | 310 | 303.8 | 155 | 31 | 303.8 | 31 |   |
| FO-S | 310 | 303.8 | 155 | 31 | 303.8 | 31 |   |
| PW-C | 400 | 392 | 200 | 40 | 392 | 40 |   |
| SEW-C | 499.9 | 49.99 | 249.95 | 474.905 | 49.99 | 474.905 |   |
| Weight, LT | LCG, ft | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. |   |
| FO-P | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 |   |
| FO-S | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 |   |
| PW-C | 50.5 | 1.4593 | 0.745 | 0.1492 | 1.4593 | 0.1492 |   |
| SEW-C | 35 | 0.1894 | 0.9482 | 1.8025 | 0.1894 | 1.8025 |   |
| VCG, ft |   | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. |   |
| FO-P |   | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |   |
| FO-S |   | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |   |
| PW-C |   | 2.3214 | 1.8462 | 1.4532 | 2.3214 | 1.4532 |   |
| SEW-C |   | 1.4485 | 1.8246 | 2.2541 | 1.4485 | 2.2541 |   |
| Free surface, all slack | ft-LT |   |   |   |   |   |   |
| FO-P | 0.51 |   |   |   |   |   |   |
| FO-S | 0.51 |   |   |   |   |   |   |
| PW-C | 1.93 |   |   |   |   |   |   |
| SEW-C | 3.07 |   |   |   |   |   |   |
| Total, every condition | 6.02 |   |   |   |   |   |   |

**Sheet: 6 Areas**

| 6. Passenger centroids, windage and deck edge from HH-101 Rev D |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source | HH-101 Rev D DXF, vertices read from layers PAX-AREA, DECK and OUTL-\*. Model units are feet, 1:1. |   |   |   |   |   |   |
| Units | Feet, square feet |   |   |   |   |   |   |
| Method | Areas and centroids by the polygon (shoelace) formula. Hull area is taken above the 4.0 ft DWL here; sheets 7 to 9 correct it to the actual draft with the strip between 4.0 ft and the waterline. |   |   |   |   |   |   |
| Passenger areas (one side of centerline for b) |   |   |   |   |   |   |   |
| Item | x fwd, ft | x aft, ft | Half breadth, ft | Area one side, sq ft | x centroid, ft | y centroid, ft | Note |
| Main deck, dashed area | 15 | 71 | 8.3 | 464.8 | 43 | 4.15 | Layer PAX-AREA |
| less stair opening | 62 | 70 | 1.75 | -14 | 66 | 0.875 | Stair 8.0 x 3.5 ft on centerline |
| Main deck, net |   |   |   | 450.8 | 42.2857 | 4.2517 | LCG of passengers, and b for passenger heel |
| Upper deck, dashed area | 27 | 77.5 | 8.9 | 449.45 | 52.25 | 4.45 | Layer PAX-AREA |
| less stair opening | 62 | 70 | 1.75 | -14 | 66 | 0.875 | Stair 8.0 x 3.5 ft on centerline |
| Upper deck, net |   |   |   | 435.45 | 51.8079 | 4.5649 | LCG of passengers, and b for passenger heel |
| Main deck edge, for freeboard (layer OUTL-HULL) |   |   |   |   |   |   |   |
| Point | x, ft | z above BL, ft |   |   |   |   |   |
| 1 | -5 | 8.9 |   |   |   |   |   |
| 2 | 0 | 8.5 |   |   |   |   |   |
| 3 | 10 | 7.85 |   |   |   |   |   |
| 4 | 20 | 7.4 |   |   |   |   |   |
| 5 | 30 | 7.1 |   |   |   |   |   |
| 6 | 41 | 7 |   |   |   |   |   |
| 7 | 82 | 7 |   |   |   |   |   |
| Windage outlines (layers OUTL-\*) |   |   |   |   |   |   |   |
| Outline | x, ft | z, ft | Cross term x1 z2 - x2 z1 | (z1 + z2) x cross term | Area, sq ft | Centroid z, ft | Note |
| Hull above 4.0 ft DWL | -5 | 8.9 | -42.5 | -739.5 | 277.925 | 5.7125 | Bow overhang to x = -5 included |
|   | 0 | 8.5 | -85 | -1389.75 |   |   |   |
|   | 10 | 7.85 | -83 | -1265.75 |   |   |   |
|   | 20 | 7.4 | -80 | -1160 |   |   |   |
|   | 30 | 7.1 | -81.1 | -1143.51 |   |   |   |
|   | 41 | 7 | -287 | -4018 |   |   |   |
|   | 82 | 7 | -246 | -2706 |   |   |   |
|   | 82 | 4 | 328 | 2624 |   |   |   |
|   | 0 | 4 | 10 | 106 |   |   |   |
|   | -2.5 | 6.6 | 10.75 | 166.625 |   |   |   |
| (closes) | -5 | 8.9 |   |   |   |   |   |
| Deckhouse (saloon) | 13 | 7.715 | -58.1 | -878.182 | 507.848 | 10.9505 | Windows counted solid |
|   | 20 | 7.4 | -80 | -1160 |   |   |   |
|   | 30 | 7.1 | -81.1 | -1143.51 |   |   |   |
|   | 41 | 7 | -266 | -3724 |   |   |   |
|   | 79 | 7 | 616.2 | 13433.2 |   |   |   |
|   | 79 | 14.8 | 976.8 | 28913.3 |   |   |   |
|   | 13 | 14.8 | -92.105 | -2073.74 |   |   |   |
| (closes) | 13 | 7.715 |   |   |   |   |   |
| Upper deck bulwark | 23 | 14.8 | -828.8 | -24532.5 | 173.6 | 16.35 | Solid |
|   | 79 | 14.8 | 244.9 | 8008.23 |   |   |   |
|   | 79 | 17.9 | 1002.4 | 35885.9 |   |   |   |
|   | 23 | 17.9 | -71.3 | -2331.51 |   |   |   |
| (closes) | 23 | 14.8 |   |   |   |   |   |
| Side curtains, closed | 23 | 17.9 | -1002.4 | -35885.9 | 229.6 | 19.95 | Rolled down per FE-STD-07 and R. Medina |
|   | 79 | 17.9 | 323.9 | 12923.6 |   |   |   |
|   | 79 | 22 | 1232 | 54208 |   |   |   |
|   | 23 | 22 | -94.3 | -3762.57 |   |   |   |
| (closes) | 23 | 17.9 |   |   |   |   |   |
| Canopy hard top | 23 | 22 | -1254 | -55176 | 51.3 | 22.45 | Solid |
|   | 80 | 22 | 72 | 3232.8 |   |   |   |
|   | 80 | 22.9 | 1305.3 | 59782.7 |   |   |   |
|   | 23 | 22.9 | -20.7 | -929.43 |   |   |   |
| (closes) | 23 | 22 |   |   |   |   |   |
| Wheelhouse | 15 | 14.8 | -118.4 | -3504.64 | 66.28 | 18.9897 | Clear of the bulwark and curtains, no overlap |
|   | 23 | 14.8 | 197.8 | 7555.96 |   |   |   |
|   | 23 | 23.4 | 159.12 | 7446.82 |   |   |   |

… (13 more rows in the original file)

(1 chart on this sheet)

**Sheet: 7 Conditions A**

| 7. Case A: the five conditions at the requested split |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source | Light ship sheet 4; deadweight sheets 1, 5 and 6; hydrostatics sheet 10; maximum KG sheet 11 (TM-0814-03 section 4); criteria FE-STD-07 section 4 |   |   |   |   |   |   |   |   |   |   |
| Units | LT fresh water, feet, square feet, degrees |   |   |   |   |   |   |   |   |   |   |
| Method | Trim found where LCG lies on the vertical through LCB: LCG = LCB - (KG - KB) x trim / L, solved between the tabulated trims at the condition displacement. Draft, KM and freeboard are at that trim. Pass/fail uses unrounded values. |   |   |   |   |   |   |   |   |   |   |
| Case A: passengers on the upper deck | 85 |   |   |   |   |   |   |   |   |   |   |
| Passengers on the main deck | 64 |   |   |   |   |   |   |   |   |   |   |
| Weights and centers |   |   |   |   |   |   |   |   |   |   |   |
| Item | LCG, ft | Weight, LT |   |   |   |   | VCG, ft |   |   |   |   |
|   |   | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. | 1 | 2 | 3 | 4 | 5 |
| Light ship (sheet 4) | 45.13 | 94.1434 | 94.1434 | 94.1434 | 94.1434 | 94.1434 | 8.0225 | 8.0225 | 8.0225 | 8.0225 | 8.0225 |
| Passengers, upper deck | 51.8079 | 7.0201 | 7.0201 | 7.0201 | 0 | 0 | 17.8 | 17.8 | 17.8 | 17.8 | 17.8 |
| Passengers, main deck | 42.2857 | 5.2857 | 5.2857 | 5.2857 | 0 | 0 | 10 | 10 | 10 | 10 | 10 |
| Crew, wheelhouse | 19 | 0.1652 | 0.1652 | 0.1652 | 0.1652 | 0.1652 | 17.8 | 17.8 | 17.8 | 17.8 | 17.8 |
| Crew, main deck | 44 | 0.2478 | 0.2478 | 0.2478 | 0.2478 | 0.2478 | 10 | 10 | 10 | 10 | 10 |
| Bar stock, ice, kegs (upper deck) | 25.5 | 0.2902 | 0.1451 | 0.0725 | 0.2902 | 0.0725 | 17.3 | 17.3 | 17.3 | 17.3 | 17.3 |
| Galley stores (main deck) | 75.25 | 0.3571 | 0.1786 | 0.0893 | 0.3571 | 0.0893 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 |
| Fuel, port | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |
| Fuel, starboard | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |
| Potable water | 50.5 | 1.4593 | 0.745 | 0.1492 | 1.4593 | 0.1492 | 2.3214 | 1.8462 | 1.4532 | 2.3214 | 1.4532 |
| Sewage | 35 | 0.1894 | 0.9482 | 1.8025 | 0.1894 | 1.8025 | 1.4485 | 1.8246 | 2.2541 | 1.4485 | 2.2541 |
| Displacement | LT | 111.084 | 109.862 | 109.172 | 98.7785 | 96.8667 | Sum |   |   |   |   |
| LCG | ft aft FP | 45.7666 | 45.501 | 45.2617 | 45.5236 | 44.9496 | Moments / displacement |   |   |   |   |
| KG | ft | 8.6187 | 8.6351 | 8.6592 | 7.8923 | 7.9236 | Moments / displacement |   |   |   |   |
| Free surface, all tanks slack | ft-LT | 6.02 | 6.02 | 6.02 | 6.02 | 6.02 | Sheet 5 |   |   |   |   |
| KG corrected for free surface | ft | 8.6729 | 8.6899 | 8.7144 | 7.9532 | 7.9858 | KG + FS moment / displacement |   |   |   |   |
| Equilibrium draft and trim (values at the condition displacement for each tabulated trim) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. | Method |   |   |   |   |
| Table row, trim 0 |   | 13 | 13 | 12 | 10 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 0.5 |   | 13 | 12 | 12 | 9 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 1 |   | 12 | 12 | 12 | 9 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 1.5 |   | 12 | 12 | 12 | 9 | 8 | Last tabulated displacement below |   |   |   |   |
| Fraction to next row, trim 0 |   | 0.4958 | 0.1726 | 0.9901 | 0.2263 | 0.7157 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 0.5 |   | 0.2505 | 0.9263 | 0.7434 | 0.9728 | 0.4602 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 1 |   | 0.9985 | 0.6726 | 0.4887 | 0.7093 | 0.1953 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 1.5 |   | 0.7364 | 0.4097 | 0.2253 | 0.4362 | 0.9207 | Straight line interpolation |   |   |   |   |
| Midships draft, trim 0 | ft | 4.2496 | 4.2173 | 4.199 | 3.9226 | 3.8716 | Sheet 10 |   |   |   |   |
| Midships draft, trim 0.5 | ft | 4.225 | 4.1926 | 4.1743 | 3.8973 | 3.846 | Sheet 10 |   |   |   |   |
| Midships draft, trim 1 | ft | 4.1998 | 4.1673 | 4.1489 | 3.8709 | 3.8195 | Sheet 10 |   |   |   |   |
| Midships draft, trim 1.5 | ft | 4.1736 | 4.141 | 4.1225 | 3.8436 | 3.7921 | Sheet 10 |   |   |   |   |
| KMT, trim 0 | ft | 11.6968 | 11.7621 | 11.7992 | 12.4572 | 12.597 | Sheet 10 |   |   |   |   |
| KMT, trim 0.5 | ft | 11.6837 | 11.7488 | 11.7879 | 12.4425 | 12.5845 | Sheet 10 |   |   |   |   |
| KMT, trim 1 | ft | 11.6753 | 11.7434 | 11.7819 | 12.4375 | 12.5763 | Sheet 10 |   |   |   |   |
| KMT, trim 1.5 | ft | 11.6768 | 11.7434 | 11.781 | 12.4367 | 12.5737 | Sheet 10 |   |   |   |   |
| LCB, trim 0 | ft | 44.0549 | 44.0452 | 44.0397 | 43.9391 | 43.9158 | Sheet 10 |   |   |   |   |
| LCB, trim 0.5 | ft | 45.0025 | 45 | 45 | 44.9897 | 44.9846 | Sheet 10 |   |   |   |   |
| LCB, trim 1 | ft | 45.95 | 45.9565 | 45.9602 | 46.0258 | 46.0361 | Sheet 10 |   |   |   |   |
| LCB, trim 1.5 | ft | 46.8732 | 46.8895 | 46.8987 | 47.0538 | 47.084 | Sheet 10 |   |   |   |   |
| KB, trim 0 | ft | 2.6738 | 2.6563 | 2.6465 | 2.4982 | 2.4706 | Sheet 10 |   |   |   |   |
| KB, trim 0.5 | ft | 2.6765 | 2.6591 | 2.6494 | 2.5015 | 2.4739 | Sheet 10 |   |   |   |   |
| KB, trim 1 | ft | 2.6859 | 2.6683 | 2.6584 | 2.5106 | 2.4834 | Sheet 10 |   |   |   |   |
| KB, trim 1.5 | ft | 2.6993 | 2.6823 | 2.6727 | 2.5261 | 2.4989 | Sheet 10 |   |   |   |   |
| LCG that balances at trim 0 | ft | 44.0549 | 44.0452 | 44.0397 | 43.9391 | 43.9158 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 0.5 | ft | 44.9663 | 44.9636 | 44.9634 | 44.9569 | 44.9514 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 1 | ft | 45.8777 | 45.8838 | 45.887 | 45.9602 | 45.9697 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 1.5 | ft | 46.7649 | 46.7806 | 46.7892 | 46.9557 | 46.9847 | LCB - (KG - KB) x trim / L |   |   |   |   |
| Trim interval |   | 2 | 2 | 2 | 2 | 1 | Bracket holding the condition LCG |   |   |   |   |
| Fraction in interval |   | 0.8782 | 0.5841 | 0.323 | 0.5648 | 0.9983 |   |   |   |   |   |
| Trim by stern | ft | 0.9391 | 0.792 | 0.6615 | 0.7824 | 0.4992 |   |   |   |   |   |
| Midships draft | ft | 4.2029 | 4.1778 | 4.1661 | 3.8824 | 3.8461 |   |   |   |   |   |
| KMT | ft | 11.6763 | 11.7456 | 11.786 | 12.4397 | 12.5845 |   |   |   |   |   |

… (28 more rows in the original file)

**Sheet: 8 Conditions B**

| 8. Case B: the five conditions at the upper deck limit |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source | Light ship sheet 4; deadweight sheets 1, 5 and 6; hydrostatics sheet 10; maximum KG sheet 11 (TM-0814-03 section 4); criteria FE-STD-07 section 4 |   |   |   |   |   |   |   |   |   |   |
| Units | LT fresh water, feet, square feet, degrees |   |   |   |   |   |   |   |   |   |   |
| Method | Trim found where LCG lies on the vertical through LCB: LCG = LCB - (KG - KB) x trim / L, solved between the tabulated trims at the condition displacement. Draft, KM and freeboard are at that trim. Pass/fail uses unrounded values. |   |   |   |   |   |   |   |   |   |   |
| Case B: passengers on the upper deck | 66 |   |   |   |   |   |   |   |   |   |   |
| Passengers on the main deck | 83 |   |   |   |   |   |   |   |   |   |   |
| Weights and centers |   |   |   |   |   |   |   |   |   |   |   |
| Item | LCG, ft | Weight, LT |   |   |   |   | VCG, ft |   |   |   |   |
|   |   | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. | 1 | 2 | 3 | 4 | 5 |
| Light ship (sheet 4) | 45.13 | 94.1434 | 94.1434 | 94.1434 | 94.1434 | 94.1434 | 8.0225 | 8.0225 | 8.0225 | 8.0225 | 8.0225 |
| Passengers, upper deck | 51.8079 | 5.4509 | 5.4509 | 5.4509 | 0 | 0 | 17.8 | 17.8 | 17.8 | 17.8 | 17.8 |
| Passengers, main deck | 42.2857 | 6.8549 | 6.8549 | 6.8549 | 0 | 0 | 10 | 10 | 10 | 10 | 10 |
| Crew, wheelhouse | 19 | 0.1652 | 0.1652 | 0.1652 | 0.1652 | 0.1652 | 17.8 | 17.8 | 17.8 | 17.8 | 17.8 |
| Crew, main deck | 44 | 0.2478 | 0.2478 | 0.2478 | 0.2478 | 0.2478 | 10 | 10 | 10 | 10 | 10 |
| Bar stock, ice, kegs (upper deck) | 25.5 | 0.2902 | 0.1451 | 0.0725 | 0.2902 | 0.0725 | 17.3 | 17.3 | 17.3 | 17.3 | 17.3 |
| Galley stores (main deck) | 75.25 | 0.3571 | 0.1786 | 0.0893 | 0.3571 | 0.0893 | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 |
| Fuel, port | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |
| Fuel, starboard | 62 | 0.9631 | 0.4917 | 0.0984 | 0.9631 | 0.0984 | 3.5442 | 2.9144 | 2.387 | 3.5442 | 2.387 |
| Potable water | 50.5 | 1.4593 | 0.745 | 0.1492 | 1.4593 | 0.1492 | 2.3214 | 1.8462 | 1.4532 | 2.3214 | 1.4532 |
| Sewage | 35 | 0.1894 | 0.9482 | 1.8025 | 0.1894 | 1.8025 | 1.4485 | 1.8246 | 2.2541 | 1.4485 | 2.2541 |
| Displacement | LT | 111.084 | 109.862 | 109.172 | 98.7785 | 96.8667 | Sum |   |   |   |   |
| LCG | ft aft FP | 45.6321 | 45.365 | 45.1248 | 45.5236 | 44.9496 | Moments / displacement |   |   |   |   |
| KG | ft | 8.5085 | 8.5237 | 8.5471 | 7.8923 | 7.9236 | Moments / displacement |   |   |   |   |
| Free surface, all tanks slack | ft-LT | 6.02 | 6.02 | 6.02 | 6.02 | 6.02 | Sheet 5 |   |   |   |   |
| KG corrected for free surface | ft | 8.5627 | 8.5785 | 8.6023 | 7.9532 | 7.9858 | KG + FS moment / displacement |   |   |   |   |
| Equilibrium draft and trim (values at the condition displacement for each tabulated trim) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit | 1 Departure | 2 Mid trip | 3 Arrival | 4 Departure, no pass. | 5 Arrival, no pass. | Method |   |   |   |   |
| Table row, trim 0 |   | 13 | 13 | 12 | 10 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 0.5 |   | 13 | 12 | 12 | 9 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 1 |   | 12 | 12 | 12 | 9 | 9 | Last tabulated displacement below |   |   |   |   |
| Table row, trim 1.5 |   | 12 | 12 | 12 | 9 | 8 | Last tabulated displacement below |   |   |   |   |
| Fraction to next row, trim 0 |   | 0.4958 | 0.1726 | 0.9901 | 0.2263 | 0.7157 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 0.5 |   | 0.2505 | 0.9263 | 0.7434 | 0.9728 | 0.4602 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 1 |   | 0.9985 | 0.6726 | 0.4887 | 0.7093 | 0.1953 | Straight line interpolation |   |   |   |   |
| Fraction to next row, trim 1.5 |   | 0.7364 | 0.4097 | 0.2253 | 0.4362 | 0.9207 | Straight line interpolation |   |   |   |   |
| Midships draft, trim 0 | ft | 4.2496 | 4.2173 | 4.199 | 3.9226 | 3.8716 | Sheet 10 |   |   |   |   |
| Midships draft, trim 0.5 | ft | 4.225 | 4.1926 | 4.1743 | 3.8973 | 3.846 | Sheet 10 |   |   |   |   |
| Midships draft, trim 1 | ft | 4.1998 | 4.1673 | 4.1489 | 3.8709 | 3.8195 | Sheet 10 |   |   |   |   |
| Midships draft, trim 1.5 | ft | 4.1736 | 4.141 | 4.1225 | 3.8436 | 3.7921 | Sheet 10 |   |   |   |   |
| KMT, trim 0 | ft | 11.6968 | 11.7621 | 11.7992 | 12.4572 | 12.597 | Sheet 10 |   |   |   |   |
| KMT, trim 0.5 | ft | 11.6837 | 11.7488 | 11.7879 | 12.4425 | 12.5845 | Sheet 10 |   |   |   |   |
| KMT, trim 1 | ft | 11.6753 | 11.7434 | 11.7819 | 12.4375 | 12.5763 | Sheet 10 |   |   |   |   |
| KMT, trim 1.5 | ft | 11.6768 | 11.7434 | 11.781 | 12.4367 | 12.5737 | Sheet 10 |   |   |   |   |
| LCB, trim 0 | ft | 44.0549 | 44.0452 | 44.0397 | 43.9391 | 43.9158 | Sheet 10 |   |   |   |   |
| LCB, trim 0.5 | ft | 45.0025 | 45 | 45 | 44.9897 | 44.9846 | Sheet 10 |   |   |   |   |
| LCB, trim 1 | ft | 45.95 | 45.9565 | 45.9602 | 46.0258 | 46.0361 | Sheet 10 |   |   |   |   |
| LCB, trim 1.5 | ft | 46.8732 | 46.8895 | 46.8987 | 47.0538 | 47.084 | Sheet 10 |   |   |   |   |
| KB, trim 0 | ft | 2.6738 | 2.6563 | 2.6465 | 2.4982 | 2.4706 | Sheet 10 |   |   |   |   |
| KB, trim 0.5 | ft | 2.6765 | 2.6591 | 2.6494 | 2.5015 | 2.4739 | Sheet 10 |   |   |   |   |
| KB, trim 1 | ft | 2.6859 | 2.6683 | 2.6584 | 2.5106 | 2.4834 | Sheet 10 |   |   |   |   |
| KB, trim 1.5 | ft | 2.6993 | 2.6823 | 2.6727 | 2.5261 | 2.4989 | Sheet 10 |   |   |   |   |
| LCG that balances at trim 0 | ft | 44.0549 | 44.0452 | 44.0397 | 43.9391 | 43.9158 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 0.5 | ft | 44.9669 | 44.9642 | 44.964 | 44.9569 | 44.9514 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 1 | ft | 45.879 | 45.8851 | 45.8884 | 45.9602 | 45.9697 | LCB - (KG - KB) x trim / L |   |   |   |   |
| LCG that balances at trim 1.5 | ft | 46.7669 | 46.7827 | 46.7913 | 46.9557 | 46.9847 | LCB - (KG - KB) x trim / L |   |   |   |   |
| Trim interval |   | 2 | 2 | 2 | 2 | 1 | Bracket holding the condition LCG |   |   |   |   |
| Fraction in interval |   | 0.7293 | 0.4352 | 0.1739 | 0.5648 | 0.9983 |   |   |   |   |   |
| Trim by stern | ft | 0.8647 | 0.7176 | 0.587 | 0.7824 | 0.4992 |   |   |   |   |   |
| Midships draft | ft | 4.2067 | 4.1816 | 4.1699 | 3.8824 | 3.8461 |   |   |   |   |   |
| KMT | ft | 11.6776 | 11.7464 | 11.7869 | 12.4397 | 12.5845 |   |   |   |   |   |

… (28 more rows in the original file)

**Sheet: 9 Upper limit**

| 9. Most passengers on the upper deck with the full number aboard |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source | Working sheets 9a, 9b, 9c (conditions 1, 2, 3); conditions 4 and 5 from sheet 7 (they do not change with the split) |   |   |   |   |   |   |   |   |   |   |   |
| Units | Persons; margins in feet. Positive margin passes. |   |   |   |   |   |   |   |   |   |   |   |
| Method | Every split from 0 up is run through the same equations as sheets 7 and 8. The limit is the last number before any criterion fails. Rows 0 to 54 and 91 to 149 are grouped and folded; use the + in the left margin to open them. |   |   |   |   |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |
| Most passengers on the upper deck with the full number aboard |   |   |   |   |   |   | 66 | Last row before any check fails |   |   |   |   |
| Passengers on the main deck at that number |   |   |   |   |   |   | 83 | Today up to 89 (149 less 60) |   |   |   |   |
| Least margin of any criterion at the limit |   |   |   |   |   |   | 0.0027 | ft; shown to 0.0001 ft because it is thin |   |   |   |   |
| Least margin with one more person upstairs |   |   |   |   |   |   | -0.0032 | ft |   |   |   |   |
| Least margin at the requested number |   |   |   |   |   |   | -0.1095 | ft |   |   |   |   |
| KG change for each person moved upstairs, arrival |   |   |   |   |   |   | 0.0059 | ft |   |   |   |   |
| Check: sheet 7 arrival KG margin less the same row here |   |   |   |   |   |   | -0 | ft; should be zero |   |   |   |   |
| Check: sheet 8 arrival KG margin less the same row here |   |   |   |   |   |   | 0 | ft; should be zero |   |   |   |   |
| Margins at each split, ft (green row: limit; orange row: requested) |   |   |   |   |   |   |   |   |   |   |   |   |
| Passengers |   | Weather, GM margin |   |   | Passenger heel, GM margin |   |   | Damage, KG margin |   |   | Result |   |
| Upper deck | Main deck | Departure | Mid trip | Arrival | Departure | Mid trip | Arrival | Departure | Mid trip | Arrival | Least margin | All pass (1) |
| 0 | 149 | 0.8786 | 1.0037 | 1.0814 | 2.2425 | 2.2849 | 2.2975 | 0.4031 | 0.4051 | 0.3921 | 0.3921 | 1 |
| 1 | 148 | 0.8709 | 0.9959 | 1.0737 | 2.2361 | 2.2783 | 2.2909 | 0.3973 | 0.3993 | 0.3862 | 0.3862 | 1 |
| 2 | 147 | 0.8631 | 0.9882 | 1.066 | 2.2296 | 2.2717 | 2.2843 | 0.3915 | 0.3934 | 0.3803 | 0.3803 | 1 |
| 3 | 146 | 0.8554 | 0.9805 | 1.0584 | 2.2231 | 2.2651 | 2.2776 | 0.3857 | 0.3875 | 0.3744 | 0.3744 | 1 |
| 4 | 145 | 0.8476 | 0.9727 | 1.0507 | 2.2166 | 2.2585 | 2.271 | 0.3799 | 0.3817 | 0.3685 | 0.3685 | 1 |
| 5 | 144 | 0.8398 | 0.965 | 1.043 | 2.2101 | 2.2519 | 2.2644 | 0.3741 | 0.3758 | 0.3626 | 0.3626 | 1 |
| 6 | 143 | 0.8321 | 0.9572 | 1.0353 | 2.2036 | 2.2453 | 2.2578 | 0.3683 | 0.3699 | 0.3567 | 0.3567 | 1 |
| 7 | 142 | 0.8243 | 0.9494 | 1.0276 | 2.1971 | 2.2387 | 2.2512 | 0.3625 | 0.3641 | 0.3508 | 0.3508 | 1 |
| 8 | 141 | 0.8165 | 0.9417 | 1.0199 | 2.1906 | 2.2321 | 2.2445 | 0.3567 | 0.3582 | 0.3449 | 0.3449 | 1 |
| 9 | 140 | 0.8088 | 0.9339 | 1.0122 | 2.1842 | 2.2255 | 2.2379 | 0.3509 | 0.3524 | 0.339 | 0.339 | 1 |
| 10 | 139 | 0.801 | 0.9261 | 1.0045 | 2.1777 | 2.2189 | 2.2313 | 0.3451 | 0.3465 | 0.3331 | 0.3331 | 1 |
| 11 | 138 | 0.7932 | 0.9184 | 0.9969 | 2.1712 | 2.2124 | 2.2247 | 0.3393 | 0.3406 | 0.3272 | 0.3272 | 1 |
| 12 | 137 | 0.7854 | 0.9107 | 0.9892 | 2.1647 | 2.2059 | 2.218 | 0.3335 | 0.3348 | 0.3213 | 0.3213 | 1 |
| 13 | 136 | 0.7776 | 0.903 | 0.9815 | 2.1582 | 2.1993 | 2.2114 | 0.3277 | 0.3289 | 0.3154 | 0.3154 | 1 |
| 14 | 135 | 0.7699 | 0.8953 | 0.9737 | 2.1517 | 2.1928 | 2.2048 | 0.3219 | 0.323 | 0.3095 | 0.3095 | 1 |
| 15 | 134 | 0.7621 | 0.8876 | 0.966 | 2.1452 | 2.1863 | 2.1982 | 0.3161 | 0.3172 | 0.3036 | 0.3036 | 1 |
| 16 | 133 | 0.7543 | 0.8799 | 0.9583 | 2.1388 | 2.1797 | 2.1916 | 0.3103 | 0.3113 | 0.2977 | 0.2977 | 1 |
| 17 | 132 | 0.7465 | 0.8722 | 0.9506 | 2.1323 | 2.1732 | 2.1849 | 0.3045 | 0.3054 | 0.2918 | 0.2918 | 1 |
| 18 | 131 | 0.7387 | 0.8645 | 0.9429 | 2.1258 | 2.1666 | 2.1783 | 0.2987 | 0.2996 | 0.2859 | 0.2859 | 1 |
| 19 | 130 | 0.7309 | 0.8568 | 0.9352 | 2.1193 | 2.1601 | 2.1717 | 0.2929 | 0.2937 | 0.28 | 0.28 | 1 |
| 20 | 129 | 0.7231 | 0.849 | 0.9275 | 2.1128 | 2.1536 | 2.1651 | 0.2871 | 0.2879 | 0.2741 | 0.2741 | 1 |
| 21 | 128 | 0.7153 | 0.8413 | 0.9198 | 2.1063 | 2.147 | 2.1584 | 0.2813 | 0.282 | 0.2682 | 0.2682 | 1 |
| 22 | 127 | 0.7075 | 0.8336 | 0.912 | 2.0998 | 2.1405 | 2.1518 | 0.2755 | 0.2761 | 0.2623 | 0.2623 | 1 |
| 23 | 126 | 0.6996 | 0.8259 | 0.9043 | 2.0933 | 2.134 | 2.1452 | 0.2697 | 0.2703 | 0.2564 | 0.2564 | 1 |
| 24 | 125 | 0.6918 | 0.8181 | 0.8966 | 2.0869 | 2.1274 | 2.1386 | 0.2639 | 0.2644 | 0.2505 | 0.2505 | 1 |
| 25 | 124 | 0.684 | 0.8104 | 0.8889 | 2.0804 | 2.1209 | 2.132 | 0.2581 | 0.2585 | 0.2446 | 0.2446 | 1 |
| 26 | 123 | 0.6762 | 0.8027 | 0.8811 | 2.0739 | 2.1144 | 2.1253 | 0.2524 | 0.2527 | 0.2387 | 0.2387 | 1 |
| 27 | 122 | 0.6684 | 0.7949 | 0.8734 | 2.0667 | 2.1078 | 2.1187 | 0.2466 | 0.2468 | 0.2328 | 0.2328 | 1 |
| 28 | 121 | 0.6605 | 0.7872 | 0.8656 | 2.0592 | 2.1013 | 2.1121 | 0.2408 | 0.2409 | 0.2269 | 0.2269 | 1 |
| 29 | 120 | 0.6527 | 0.7794 | 0.8579 | 2.0518 | 2.0948 | 2.1055 | 0.235 | 0.2351 | 0.221 | 0.221 | 1 |
| 30 | 119 | 0.6449 | 0.7717 | 0.8502 | 2.0444 | 2.0882 | 2.0988 | 0.2292 | 0.2292 | 0.2151 | 0.2151 | 1 |
| 31 | 118 | 0.637 | 0.7639 | 0.8424 | 2.037 | 2.0817 | 2.0922 | 0.2234 | 0.2234 | 0.2092 | 0.2092 | 1 |
| 32 | 117 | 0.6292 | 0.7562 | 0.8347 | 2.0296 | 2.0752 | 2.0856 | 0.2176 | 0.2175 | 0.2033 | 0.2033 | 1 |
| 33 | 116 | 0.6213 | 0.7484 | 0.8269 | 2.0222 | 2.0686 | 2.079 | 0.2118 | 0.2116 | 0.1974 | 0.1974 | 1 |
| 34 | 115 | 0.6135 | 0.7407 | 0.8192 | 2.0147 | 2.0621 | 2.0724 | 0.206 | 0.2058 | 0.1915 | 0.1915 | 1 |
| 35 | 114 | 0.6056 | 0.7329 | 0.8114 | 2.0073 | 2.0556 | 2.0657 | 0.2002 | 0.1999 | 0.1856 | 0.1856 | 1 |
| 36 | 113 | 0.5978 | 0.7252 | 0.8037 | 1.9999 | 2.049 | 2.0591 | 0.1944 | 0.194 | 0.1797 | 0.1797 | 1 |
| 37 | 112 | 0.5899 | 0.7174 | 0.7959 | 1.9924 | 2.0425 | 2.0525 | 0.1886 | 0.1882 | 0.1738 | 0.1738 | 1 |
| 38 | 111 | 0.5821 | 0.7096 | 0.7881 | 1.985 | 2.0359 | 2.0459 | 0.1828 | 0.1823 | 0.1679 | 0.1679 | 1 |
| 39 | 110 | 0.5742 | 0.7018 | 0.7804 | 1.9776 | 2.0294 | 2.0392 | 0.177 | 0.1764 | 0.162 | 0.162 | 1 |
| 40 | 109 | 0.5664 | 0.6941 | 0.7726 | 1.9701 | 2.0229 | 2.0326 | 0.1712 | 0.1706 | 0.1561 | 0.1561 | 1 |
| 41 | 108 | 0.5585 | 0.6863 | 0.7648 | 1.9627 | 2.0163 | 2.026 | 0.1654 | 0.1647 | 0.1502 | 0.1502 | 1 |
| 42 | 107 | 0.5506 | 0.6785 | 0.7571 | 1.9553 | 2.0098 | 2.0194 | 0.1596 | 0.1589 | 0.1443 | 0.1443 | 1 |
| 43 | 106 | 0.5427 | 0.6707 | 0.7493 | 1.9478 | 2.0033 | 2.0127 | 0.1538 | 0.153 | 0.1384 | 0.1384 | 1 |

… (106 more rows in the original file)

**Sheet: 9a Dep**

| 9a. Working for condition 1, Departure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source | Displacement, moments without passengers and hydrostatics at the four tabulated trims: sheet 7. Geometry: sheets 1 and 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units | LT, feet, square feet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method | Same equations as sheets 7 and 8, one row per split. Displacement is the same on every row, so only the centers and what follows from them change. Rows outside 55 to 90 are folded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Displacement, LT |   |   |   |   |   | 111.084 |   |   | Weight per passenger, LT |   |   |   |   |   | 0.0826 |
| L moment without passengers, ft-LT |   |   |   |   |   | 4496.75 |   |   | Free surface, ft |   |   |   |   |   | 0.0542 |
| V moment without passengers, ft-LT |   |   |   |   |   | 779.585 |   |   | Maximum KG, ft |   |   |   |   |   | 8.5831 |
| Upper deck | Main deck | LCG, ft | KG, ft | KG corr., ft | Bal. LCG trim 0 | Bal. LCG trim 0.5 | Bal. LCG trim 1.0 | Bal. LCG trim 1.5 | Trim, ft | Draft, ft | KMT, ft | GM, ft | Least freeb., ft | A, sq ft | H, ft |
| 0 | 149 | 45.1649 | 8.1258 | 8.1799 | 44.0549 | 44.9693 | 45.8837 | 46.7739 | 0.607 | 4.2197 | 11.6819 | 3.5019 | 2.4769 | 1327.17 | 11.009 |
| 1 | 148 | 45.172 | 8.1315 | 8.1857 | 44.0549 | 44.9692 | 45.8836 | 46.7738 | 0.6108 | 4.2195 | 11.6818 | 3.4961 | 2.4751 | 1327.19 | 11.009 |
| 2 | 147 | 45.179 | 8.1373 | 8.1915 | 44.0549 | 44.9692 | 45.8835 | 46.7737 | 0.6147 | 4.2193 | 11.6817 | 3.4902 | 2.4734 | 1327.21 | 11.009 |
| 3 | 146 | 45.1861 | 8.1431 | 8.1973 | 44.0549 | 44.9692 | 45.8835 | 46.7736 | 0.6186 | 4.2191 | 11.6817 | 3.4843 | 2.4716 | 1327.22 | 11.009 |
| 4 | 145 | 45.1932 | 8.1489 | 8.2031 | 44.0549 | 44.9691 | 45.8834 | 46.7735 | 0.6225 | 4.2189 | 11.6816 | 3.4785 | 2.4699 | 1327.24 | 11.009 |
| 5 | 144 | 45.2003 | 8.1547 | 8.2089 | 44.0549 | 44.9691 | 45.8833 | 46.7734 | 0.6264 | 4.2187 | 11.6815 | 3.4726 | 2.4681 | 1327.26 | 11.009 |
| 6 | 143 | 45.2074 | 8.1605 | 8.2147 | 44.0549 | 44.9691 | 45.8833 | 46.7733 | 0.6303 | 4.2185 | 11.6815 | 3.4667 | 2.4664 | 1327.27 | 11.009 |
| 7 | 142 | 45.2144 | 8.1663 | 8.2205 | 44.0549 | 44.969 | 45.8832 | 46.7732 | 0.6342 | 4.2183 | 11.6814 | 3.4609 | 2.4646 | 1327.29 | 11.009 |
| 8 | 141 | 45.2215 | 8.1721 | 8.2263 | 44.0549 | 44.969 | 45.8831 | 46.7731 | 0.6381 | 4.2181 | 11.6814 | 3.455 | 2.4629 | 1327.31 | 11.0089 |
| 9 | 140 | 45.2286 | 8.1779 | 8.2321 | 44.0549 | 44.969 | 45.8831 | 46.773 | 0.642 | 4.2179 | 11.6813 | 3.4492 | 2.4611 | 1327.32 | 11.0089 |
| 10 | 139 | 45.2357 | 8.1837 | 8.2379 | 44.0549 | 44.9689 | 45.883 | 46.7729 | 0.6459 | 4.2177 | 11.6812 | 3.4433 | 2.4594 | 1327.34 | 11.0089 |
| 11 | 138 | 45.2427 | 8.1895 | 8.2437 | 44.0549 | 44.9689 | 45.8829 | 46.7727 | 0.6498 | 4.2175 | 11.6812 | 3.4374 | 2.4576 | 1327.36 | 11.0089 |
| 12 | 137 | 45.2498 | 8.1953 | 8.2495 | 44.0549 | 44.9689 | 45.8828 | 46.7726 | 0.6537 | 4.2173 | 11.6811 | 3.4316 | 2.4558 | 1327.37 | 11.0089 |
| 13 | 136 | 45.2569 | 8.2011 | 8.2553 | 44.0549 | 44.9688 | 45.8828 | 46.7725 | 0.6576 | 4.2171 | 11.681 | 3.4257 | 2.4541 | 1327.39 | 11.0089 |
| 14 | 135 | 45.264 | 8.2069 | 8.2611 | 44.0549 | 44.9688 | 45.8827 | 46.7724 | 0.6615 | 4.2169 | 11.681 | 3.4198 | 2.4523 | 1327.41 | 11.0089 |
| 15 | 134 | 45.2711 | 8.2127 | 8.2669 | 44.0549 | 44.9687 | 45.8826 | 46.7723 | 0.6654 | 4.2167 | 11.6809 | 3.414 | 2.4506 | 1327.42 | 11.0088 |
| 16 | 133 | 45.2781 | 8.2185 | 8.2727 | 44.0549 | 44.9687 | 45.8826 | 46.7722 | 0.6693 | 4.2165 | 11.6808 | 3.4081 | 2.4488 | 1327.44 | 11.0088 |
| 17 | 132 | 45.2852 | 8.2243 | 8.2785 | 44.0549 | 44.9687 | 45.8825 | 46.7721 | 0.6732 | 4.2163 | 11.6808 | 3.4022 | 2.4471 | 1327.46 | 11.0088 |
| 18 | 131 | 45.2923 | 8.2301 | 8.2843 | 44.0549 | 44.9686 | 45.8824 | 46.772 | 0.6771 | 4.2161 | 11.6807 | 3.3964 | 2.4453 | 1327.47 | 11.0088 |
| 19 | 130 | 45.2994 | 8.2359 | 8.2901 | 44.0549 | 44.9686 | 45.8823 | 46.7719 | 0.681 | 4.2159 | 11.6806 | 3.3905 | 2.4436 | 1327.49 | 11.0088 |
| 20 | 129 | 45.3065 | 8.2417 | 8.2959 | 44.0549 | 44.9686 | 45.8823 | 46.7718 | 0.6849 | 4.2157 | 11.6806 | 3.3846 | 2.4418 | 1327.51 | 11.0088 |
| 21 | 128 | 45.3135 | 8.2475 | 8.3017 | 44.0549 | 44.9685 | 45.8822 | 46.7717 | 0.6888 | 4.2155 | 11.6805 | 3.3788 | 2.4401 | 1327.52 | 11.0088 |
| 22 | 127 | 45.3206 | 8.2533 | 8.3075 | 44.0549 | 44.9685 | 45.8821 | 46.7716 | 0.6927 | 4.2153 | 11.6804 | 3.3729 | 2.4383 | 1327.54 | 11.0088 |
| 23 | 126 | 45.3277 | 8.2591 | 8.3133 | 44.0549 | 44.9685 | 45.8821 | 46.7715 | 0.6966 | 4.2151 | 11.6804 | 3.3671 | 2.4366 | 1327.56 | 11.0087 |
| 24 | 125 | 45.3348 | 8.2649 | 8.3191 | 44.0549 | 44.9684 | 45.882 | 46.7714 | 0.7005 | 4.2149 | 11.6803 | 3.3612 | 2.4348 | 1327.57 | 11.0087 |
| 25 | 124 | 45.3419 | 8.2707 | 8.3249 | 44.0549 | 44.9684 | 45.8819 | 46.7713 | 0.7044 | 4.2147 | 11.6802 | 3.3553 | 2.433 | 1327.59 | 11.0087 |
| 26 | 123 | 45.3489 | 8.2765 | 8.3307 | 44.0549 | 44.9684 | 45.8819 | 46.7712 | 0.7083 | 4.2145 | 11.6802 | 3.3495 | 2.4313 | 1327.61 | 11.0087 |
| 27 | 122 | 45.356 | 8.2823 | 8.3365 | 44.0549 | 44.9683 | 45.8818 | 46.771 | 0.7122 | 4.2144 | 11.6801 | 3.3436 | 2.4295 | 1327.62 | 11.0087 |
| 28 | 121 | 45.3631 | 8.2881 | 8.3423 | 44.0549 | 44.9683 | 45.8817 | 46.7709 | 0.7161 | 4.2142 | 11.6801 | 3.3377 | 2.4278 | 1327.64 | 11.0087 |
| 29 | 120 | 45.3702 | 8.2939 | 8.3481 | 44.0549 | 44.9683 | 45.8816 | 46.7708 | 0.72 | 4.214 | 11.68 | 3.3319 | 2.426 | 1327.66 | 11.0087 |
| 30 | 119 | 45.3773 | 8.2997 | 8.3539 | 44.0549 | 44.9682 | 45.8816 | 46.7707 | 0.7239 | 4.2138 | 11.6799 | 3.326 | 2.4243 | 1327.67 | 11.0086 |
| 31 | 118 | 45.3843 | 8.3055 | 8.3597 | 44.0549 | 44.9682 | 45.8815 | 46.7706 | 0.7278 | 4.2136 | 11.6799 | 3.3201 | 2.4225 | 1327.69 | 11.0086 |
| 32 | 117 | 45.3914 | 8.3113 | 8.3655 | 44.0549 | 44.9681 | 45.8814 | 46.7705 | 0.7317 | 4.2134 | 11.6798 | 3.3143 | 2.4208 | 1327.71 | 11.0086 |
| 33 | 116 | 45.3985 | 8.3171 | 8.3713 | 44.0549 | 44.9681 | 45.8814 | 46.7704 | 0.7356 | 4.2132 | 11.6797 | 3.3084 | 2.419 | 1327.72 | 11.0086 |
| 34 | 115 | 45.4056 | 8.3229 | 8.3771 | 44.0549 | 44.9681 | 45.8813 | 46.7703 | 0.7395 | 4.213 | 11.6797 | 3.3025 | 2.4173 | 1327.74 | 11.0086 |
| 35 | 114 | 45.4127 | 8.3287 | 8.3829 | 44.0549 | 44.968 | 45.8812 | 46.7702 | 0.7434 | 4.2128 | 11.6796 | 3.2967 | 2.4155 | 1327.76 | 11.0086 |
| 36 | 113 | 45.4197 | 8.3345 | 8.3887 | 44.0549 | 44.968 | 45.8811 | 46.7701 | 0.7474 | 4.2126 | 11.6795 | 3.2908 | 2.4137 | 1327.77 | 11.0086 |
| 37 | 112 | 45.4268 | 8.3403 | 8.3945 | 44.0549 | 44.968 | 45.8811 | 46.77 | 0.7513 | 4.2124 | 11.6795 | 3.285 | 2.412 | 1327.79 | 11.0086 |
| 38 | 111 | 45.4339 | 8.3461 | 8.4003 | 44.0549 | 44.9679 | 45.881 | 46.7699 | 0.7552 | 4.2122 | 11.6794 | 3.2791 | 2.4102 | 1327.81 | 11.0085 |
| 39 | 110 | 45.441 | 8.3519 | 8.4061 | 44.0549 | 44.9679 | 45.8809 | 46.7698 | 0.7591 | 4.212 | 11.6793 | 3.2732 | 2.4085 | 1327.82 | 11.0085 |
| 40 | 109 | 45.4481 | 8.3577 | 8.4119 | 44.0549 | 44.9679 | 45.8809 | 46.7697 | 0.763 | 4.2118 | 11.6793 | 3.2674 | 2.4067 | 1327.84 | 11.0085 |
| 41 | 108 | 45.4551 | 8.3635 | 8.4177 | 44.0549 | 44.9678 | 45.8808 | 46.7696 | 0.7669 | 4.2116 | 11.6792 | 3.2615 | 2.405 | 1327.86 | 11.0085 |
| 42 | 107 | 45.4622 | 8.3693 | 8.4235 | 44.0549 | 44.9678 | 45.8807 | 46.7695 | 0.7708 | 4.2114 | 11.6791 | 3.2556 | 2.4032 | 1327.87 | 11.0085 |
| 43 | 106 | 45.4693 | 8.3751 | 8.4293 | 44.0549 | 44.9678 | 45.8807 | 46.7694 | 0.7747 | 4.2112 | 11.6791 | 3.2498 | 2.4014 | 1327.89 | 11.0085 |
| 44 | 105 | 45.4764 | 8.3809 | 8.4351 | 44.0549 | 44.9677 | 45.8806 | 46.7692 | 0.7786 | 4.211 | 11.679 | 3.2439 | 2.3997 | 1327.91 | 11.0085 |
| 45 | 104 | 45.4835 | 8.3867 | 8.4409 | 44.0549 | 44.9677 | 45.8805 | 46.7691 | 0.7825 | 4.2108 | 11.6789 | 3.238 | 2.3979 | 1327.92 | 11.0084 |
| 46 | 103 | 45.4905 | 8.3925 | 8.4467 | 44.0549 | 44.9677 | 45.8804 | 46.769 | 0.7864 | 4.2106 | 11.6789 | 3.2322 | 2.3962 | 1327.94 | 11.0084 |
| 47 | 102 | 45.4976 | 8.3983 | 8.4525 | 44.0549 | 44.9676 | 45.8804 | 46.7689 | 0.7903 | 4.2104 | 11.6788 | 3.2263 | 2.3944 | 1327.96 | 11.0084 |
| 48 | 101 | 45.5047 | 8.4041 | 8.4583 | 44.0549 | 44.9676 | 45.8803 | 46.7688 | 0.7942 | 4.2102 | 11.6787 | 3.2204 | 2.3927 | 1327.97 | 11.0084 |
| 49 | 100 | 45.5118 | 8.4099 | 8.4641 | 44.0549 | 44.9675 | 45.8802 | 46.7687 | 0.7981 | 4.21 | 11.6787 | 3.2146 | 2.3909 | 1327.99 | 11.0084 |
| 50 | 99 | 45.5189 | 8.4157 | 8.4699 | 44.0549 | 44.9675 | 45.8802 | 46.7686 | 0.8021 | 4.2098 | 11.6786 | 3.2087 | 2.3891 | 1328.01 | 11.0084 |
| 51 | 98 | 45.5259 | 8.4215 | 8.4757 | 44.0549 | 44.9675 | 45.8801 | 46.7685 | 0.806 | 4.2096 | 11.6786 | 3.2029 | 2.3874 | 1328.02 | 11.0084 |

… (98 more rows and more columns in the original file)

**Sheet: 9b Mid**

| 9b. Working for condition 2, Mid trip |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source | Displacement, moments without passengers and hydrostatics at the four tabulated trims: sheet 7. Geometry: sheets 1 and 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units | LT, feet, square feet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method | Same equations as sheets 7 and 8, one row per split. Displacement is the same on every row, so only the centers and what follows from them change. Rows outside 55 to 90 are folded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Displacement, LT |   |   |   |   |   | 109.862 |   |   | Weight per passenger, LT |   |   |   |   |   | 0.0826 |
| L moment without passengers, ft-LT |   |   |   |   |   | 4411.64 |   |   | Free surface, ft |   |   |   |   |   | 0.0548 |
| V moment without passengers, ft-LT |   |   |   |   |   | 770.862 |   |   | Maximum KG, ft |   |   |   |   |   | 8.5967 |
| Upper deck | Main deck | LCG, ft | KG, ft | KG corr., ft | Bal. LCG trim 0 | Bal. LCG trim 0.5 | Bal. LCG trim 1.0 | Bal. LCG trim 1.5 | Trim, ft | Draft, ft | KMT, ft | GM, ft | Least freeb., ft | A, sq ft | H, ft |
| 0 | 149 | 44.8926 | 8.1367 | 8.1915 | 44.0452 | 44.9666 | 45.8899 | 46.7897 | 0.4598 | 4.1946 | 11.7498 | 3.5583 | 2.5755 | 1329.29 | 11.0074 |
| 1 | 148 | 44.8997 | 8.1426 | 8.1974 | 44.0452 | 44.9666 | 45.8898 | 46.7896 | 0.4637 | 4.1944 | 11.7497 | 3.5523 | 2.5737 | 1329.31 | 11.0073 |
| 2 | 147 | 44.9069 | 8.1485 | 8.2033 | 44.0452 | 44.9665 | 45.8897 | 46.7895 | 0.4676 | 4.1942 | 11.7496 | 3.5464 | 2.572 | 1329.33 | 11.0073 |
| 3 | 146 | 44.914 | 8.1543 | 8.2091 | 44.0452 | 44.9665 | 45.8896 | 46.7894 | 0.4715 | 4.194 | 11.7495 | 3.5404 | 2.5702 | 1329.34 | 11.0073 |
| 4 | 145 | 44.9212 | 8.1602 | 8.215 | 44.0452 | 44.9665 | 45.8896 | 46.7893 | 0.4754 | 4.1938 | 11.7494 | 3.5344 | 2.5684 | 1329.36 | 11.0073 |
| 5 | 144 | 44.9284 | 8.166 | 8.2208 | 44.0452 | 44.9664 | 45.8895 | 46.7892 | 0.4793 | 4.1937 | 11.7493 | 3.5285 | 2.5667 | 1329.37 | 11.0073 |
| 6 | 143 | 44.9355 | 8.1719 | 8.2267 | 44.0452 | 44.9664 | 45.8894 | 46.7891 | 0.4832 | 4.1935 | 11.7492 | 3.5225 | 2.5649 | 1329.39 | 11.0073 |
| 7 | 142 | 44.9427 | 8.1778 | 8.2326 | 44.0452 | 44.9663 | 45.8894 | 46.789 | 0.4872 | 4.1933 | 11.7491 | 3.5165 | 2.5632 | 1329.41 | 11.0073 |
| 8 | 141 | 44.9498 | 8.1836 | 8.2384 | 44.0452 | 44.9663 | 45.8893 | 46.7889 | 0.4911 | 4.1931 | 11.749 | 3.5106 | 2.5614 | 1329.42 | 11.0072 |
| 9 | 140 | 44.957 | 8.1895 | 8.2443 | 44.0452 | 44.9663 | 45.8892 | 46.7888 | 0.495 | 4.1929 | 11.7489 | 3.5046 | 2.5596 | 1329.44 | 11.0072 |
| 10 | 139 | 44.9642 | 8.1954 | 8.2502 | 44.0452 | 44.9662 | 45.8891 | 46.7887 | 0.4989 | 4.1927 | 11.7488 | 3.4986 | 2.5579 | 1329.46 | 11.0072 |
| 11 | 138 | 44.9713 | 8.2012 | 8.256 | 44.0452 | 44.9662 | 45.8891 | 46.7886 | 0.5028 | 4.1925 | 11.7487 | 3.4927 | 2.5561 | 1329.47 | 11.0072 |
| 12 | 137 | 44.9785 | 8.2071 | 8.2619 | 44.0452 | 44.9662 | 45.889 | 46.7885 | 0.5067 | 4.1923 | 11.7487 | 3.4868 | 2.5544 | 1329.49 | 11.0072 |
| 13 | 136 | 44.9856 | 8.213 | 8.2678 | 44.0452 | 44.9661 | 45.8889 | 46.7883 | 0.5106 | 4.1921 | 11.7487 | 3.4809 | 2.5526 | 1329.51 | 11.0072 |
| 14 | 135 | 44.9928 | 8.2188 | 8.2736 | 44.0452 | 44.9661 | 45.8889 | 46.7882 | 0.5145 | 4.1919 | 11.7486 | 3.475 | 2.5509 | 1329.52 | 11.0072 |
| 15 | 134 | 44.9999 | 8.2247 | 8.2795 | 44.0452 | 44.9661 | 45.8888 | 46.7881 | 0.5184 | 4.1917 | 11.7486 | 3.4691 | 2.5491 | 1329.54 | 11.0072 |
| 16 | 133 | 45.0071 | 8.2305 | 8.2853 | 44.0452 | 44.966 | 45.8887 | 46.788 | 0.5223 | 4.1915 | 11.7485 | 3.4632 | 2.5474 | 1329.56 | 11.0071 |
| 17 | 132 | 45.0143 | 8.2364 | 8.2912 | 44.0452 | 44.966 | 45.8886 | 46.7879 | 0.5262 | 4.1913 | 11.7485 | 3.4573 | 2.5456 | 1329.57 | 11.0071 |
| 18 | 131 | 45.0214 | 8.2423 | 8.2971 | 44.0452 | 44.966 | 45.8886 | 46.7878 | 0.5301 | 4.1911 | 11.7484 | 3.4514 | 2.5439 | 1329.59 | 11.0071 |
| 19 | 130 | 45.0286 | 8.2481 | 8.3029 | 44.0452 | 44.9659 | 45.8885 | 46.7877 | 0.534 | 4.1909 | 11.7484 | 3.4455 | 2.5421 | 1329.61 | 11.0071 |
| 20 | 129 | 45.0357 | 8.254 | 8.3088 | 44.0452 | 44.9659 | 45.8884 | 46.7876 | 0.5379 | 4.1907 | 11.7484 | 3.4396 | 2.5404 | 1329.62 | 11.0071 |
| 21 | 128 | 45.0429 | 8.2599 | 8.3147 | 44.0452 | 44.9658 | 45.8884 | 46.7875 | 0.5418 | 4.1905 | 11.7483 | 3.4337 | 2.5386 | 1329.64 | 11.0071 |
| 22 | 127 | 45.0501 | 8.2657 | 8.3205 | 44.0452 | 44.9658 | 45.8883 | 46.7874 | 0.5457 | 4.1903 | 11.7483 | 3.4278 | 2.5369 | 1329.66 | 11.0071 |
| 23 | 126 | 45.0572 | 8.2716 | 8.3264 | 44.0452 | 44.9658 | 45.8882 | 46.7873 | 0.5496 | 4.1901 | 11.7482 | 3.4218 | 2.5351 | 1329.67 | 11.0071 |
| 24 | 125 | 45.0644 | 8.2775 | 8.3323 | 44.0452 | 44.9657 | 45.8881 | 46.7872 | 0.5535 | 4.1899 | 11.7482 | 3.4159 | 2.5333 | 1329.69 | 11.007 |
| 25 | 124 | 45.0715 | 8.2833 | 8.3381 | 44.0452 | 44.9657 | 45.8881 | 46.7871 | 0.5574 | 4.1897 | 11.7482 | 3.41 | 2.5316 | 1329.71 | 11.007 |
| 26 | 123 | 45.0787 | 8.2892 | 8.344 | 44.0452 | 44.9657 | 45.888 | 46.7869 | 0.5613 | 4.1895 | 11.7481 | 3.4041 | 2.5298 | 1329.72 | 11.007 |
| 27 | 122 | 45.0858 | 8.295 | 8.3498 | 44.0452 | 44.9656 | 45.8879 | 46.7868 | 0.5652 | 4.1893 | 11.7481 | 3.3982 | 2.5281 | 1329.74 | 11.007 |
| 28 | 121 | 45.093 | 8.3009 | 8.3557 | 44.0452 | 44.9656 | 45.8879 | 46.7867 | 0.5691 | 4.1891 | 11.748 | 3.3923 | 2.5263 | 1329.76 | 11.007 |
| 29 | 120 | 45.1002 | 8.3068 | 8.3616 | 44.0452 | 44.9656 | 45.8878 | 46.7866 | 0.573 | 4.1889 | 11.748 | 3.3864 | 2.5246 | 1329.77 | 11.007 |
| 30 | 119 | 45.1073 | 8.3126 | 8.3674 | 44.0452 | 44.9655 | 45.8877 | 46.7865 | 0.5769 | 4.1887 | 11.7479 | 3.3805 | 2.5228 | 1329.79 | 11.007 |
| 31 | 118 | 45.1145 | 8.3185 | 8.3733 | 44.0452 | 44.9655 | 45.8876 | 46.7864 | 0.5808 | 4.1885 | 11.7479 | 3.3746 | 2.5211 | 1329.81 | 11.0069 |
| 32 | 117 | 45.1216 | 8.3244 | 8.3792 | 44.0452 | 44.9655 | 45.8876 | 46.7863 | 0.5847 | 4.1883 | 11.7479 | 3.3687 | 2.5193 | 1329.82 | 11.0069 |
| 33 | 116 | 45.1288 | 8.3302 | 8.385 | 44.0452 | 44.9654 | 45.8875 | 46.7862 | 0.5886 | 4.1881 | 11.7478 | 3.3628 | 2.5176 | 1329.84 | 11.0069 |
| 34 | 115 | 45.136 | 8.3361 | 8.3909 | 44.0452 | 44.9654 | 45.8874 | 46.7861 | 0.5925 | 4.1879 | 11.7478 | 3.3569 | 2.5158 | 1329.86 | 11.0069 |
| 35 | 114 | 45.1431 | 8.342 | 8.3968 | 44.0452 | 44.9653 | 45.8874 | 46.786 | 0.5964 | 4.1877 | 11.7477 | 3.351 | 2.5141 | 1329.87 | 11.0069 |
| 36 | 113 | 45.1503 | 8.3478 | 8.4026 | 44.0452 | 44.9653 | 45.8873 | 46.7859 | 0.6003 | 4.1875 | 11.7477 | 3.3451 | 2.5123 | 1329.89 | 11.0069 |
| 37 | 112 | 45.1574 | 8.3537 | 8.4085 | 44.0452 | 44.9653 | 45.8872 | 46.7858 | 0.6042 | 4.1873 | 11.7477 | 3.3392 | 2.5105 | 1329.91 | 11.0069 |
| 38 | 111 | 45.1646 | 8.3595 | 8.4143 | 44.0452 | 44.9652 | 45.8871 | 46.7857 | 0.6081 | 4.1871 | 11.7476 | 3.3333 | 2.5088 | 1329.93 | 11.0069 |
| 39 | 110 | 45.1717 | 8.3654 | 8.4202 | 44.0452 | 44.9652 | 45.8871 | 46.7856 | 0.612 | 4.1869 | 11.7476 | 3.3274 | 2.507 | 1329.94 | 11.0068 |
| 40 | 109 | 45.1789 | 8.3713 | 8.4261 | 44.0452 | 44.9652 | 45.887 | 46.7854 | 0.6159 | 4.1868 | 11.7475 | 3.3215 | 2.5053 | 1329.96 | 11.0068 |
| 41 | 108 | 45.1861 | 8.3771 | 8.4319 | 44.0452 | 44.9651 | 45.8869 | 46.7853 | 0.6198 | 4.1866 | 11.7475 | 3.3155 | 2.5035 | 1329.98 | 11.0068 |
| 42 | 107 | 45.1932 | 8.383 | 8.4378 | 44.0452 | 44.9651 | 45.8869 | 46.7852 | 0.6237 | 4.1864 | 11.7474 | 3.3096 | 2.5018 | 1329.99 | 11.0068 |
| 43 | 106 | 45.2004 | 8.3889 | 8.4437 | 44.0452 | 44.9651 | 45.8868 | 46.7851 | 0.6277 | 4.1862 | 11.7474 | 3.3037 | 2.5 | 1330.01 | 11.0068 |
| 44 | 105 | 45.2075 | 8.3947 | 8.4495 | 44.0452 | 44.965 | 45.8867 | 46.785 | 0.6316 | 4.186 | 11.7474 | 3.2978 | 2.4983 | 1330.03 | 11.0068 |
| 45 | 104 | 45.2147 | 8.4006 | 8.4554 | 44.0452 | 44.965 | 45.8866 | 46.7849 | 0.6355 | 4.1858 | 11.7473 | 3.2919 | 2.4965 | 1330.04 | 11.0068 |
| 46 | 103 | 45.2219 | 8.4065 | 8.4613 | 44.0452 | 44.965 | 45.8866 | 46.7848 | 0.6394 | 4.1856 | 11.7473 | 3.286 | 2.4948 | 1330.06 | 11.0067 |
| 47 | 102 | 45.229 | 8.4123 | 8.4671 | 44.0452 | 44.9649 | 45.8865 | 46.7847 | 0.6433 | 4.1854 | 11.7472 | 3.2801 | 2.493 | 1330.08 | 11.0067 |
| 48 | 101 | 45.2362 | 8.4182 | 8.473 | 44.0452 | 44.9649 | 45.8864 | 46.7846 | 0.6472 | 4.1852 | 11.7472 | 3.2742 | 2.4912 | 1330.09 | 11.0067 |
| 49 | 100 | 45.2433 | 8.424 | 8.4788 | 44.0452 | 44.9648 | 45.8864 | 46.7845 | 0.6511 | 4.185 | 11.7471 | 3.2683 | 2.4895 | 1330.11 | 11.0067 |
| 50 | 99 | 45.2505 | 8.4299 | 8.4847 | 44.0452 | 44.9648 | 45.8863 | 46.7844 | 0.655 | 4.1848 | 11.7471 | 3.2624 | 2.4877 | 1330.13 | 11.0067 |
| 51 | 98 | 45.2576 | 8.4358 | 8.4906 | 44.0452 | 44.9648 | 45.8862 | 46.7843 | 0.6589 | 4.1846 | 11.7471 | 3.2565 | 2.486 | 1330.14 | 11.0067 |

… (98 more rows and more columns in the original file)

… (3 more sheets in the original file: 9c Arr, 10 Hydrostatics, 11 Tank and KG tables)
