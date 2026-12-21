# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-031\_Heat-Load-Calc.pdf

[Open the file](output/26-031_Heat-Load-Calc.pdf) · PDF, 155 KB

```
--- page 1 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Summary
Page 1 of 20
HEAT LOSS AND HEAT GAIN CALCULATION
Tamiami Modular Buildings, Inc.  |  Design Standard DS-07 Rev 6
Job data
Job
26-031, Field Office & Training Building, 36'-0" x 60'-0", (3) 12' x 60' modules, 2,160 sq ft, Business (B)
Customer
Redland Tropical Growers Cooperative
Site
SW 248th Street, Homestead, FL (Miami-Dade, HVHZ). Front faces west.
Drawings
A-1 and A-2 Rev B, 02/27/2026, customer approved 03/04/2026
Other sources
Order Data Sheet rev. 03/06/2026; T. Morales equipment email 03/05/2026; DS-07 Rev 6; Cayo WH-TD-25 (September 2025)
Engineer of record
Albert Graham, P.E.
Electrical service
120/240 V, 1 phase, 3 wire, 400 A
Design conditions (DS-07 Table 1) and U-values
Outdoor DB
Outdoor WB
Indoor DB
Indoor WB
Difference, DB
Difference, gr/lb
Summer
92
78.0
75
62.5
17
57
Winter
48
-
70
-
22
-
Wall W-1
Roof R-1
Floor F-1
Window A
Window B
Storefront SF1
Door D1
U, Btuh/sf-°F
0.059
0.025
0.052
0.500
0.460
0.600
0.370
Results
Unit
Sensible, Btuh
Latent, Btuh
Total cooling, Btuh
Heat loss, Btuh
Peak hour
Outdoor air, cfm
Supply, cfm
WM-1 (rooms 101-108)
30,600
12,000
42,700
12,100
16:00
205
1,600
WM-2 (rooms 109-111)
23,400
8,300
31,700
7,000
16:00
285
1,200
Unit
Full model number
Total at design
Sensible at design
Margin, total
Margin, sensible
Heater, kW
WM-1
WH048-A-05-D-3-C
45,900
32,900
+7.6%
+7.5%
5.0
WM-2
WH036-A-05-R-3-C
34,400
24,800
+8.5%
+5.9%
5.0
Checks
Room areas = 2,160 sq ft
OK
Wall lengths N, S, E, W
OK
Openings = A-1 schedule
OK
Occupants and fixtures
OK
Room cfm = unit cfm
OK
Damper air >= exhaust
OK
Signatures
Prepared by / date
Reviewed and sealed, Albert 
Graham, P.E. / date

--- page 2 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Summary
Page 2 of 20
Basis and judgment calls
2.  Orientation: the front wall faces west, so A-1 plan bottom = west, left = north, top = east, right = south. No canopy or overhang, and no credit for the customer's blinds.
3.  Roof: the R-38 batt is 10 1/4" in an 11 1/4" rafter space. DS-07 Table 2 has no R-value for the 1" left over, so none is counted.
4.  Summer infiltration: none. WM-1 brings in more air through its damper than the two toilet fans remove. The WM-2 ERV is balanced and is not counted.
5.  Toilet rooms 106 and 107: no outdoor air rate, 70 cfm exhaust each. They are interior rooms, so no winter infiltration.
6.  ERV effectiveness for WM-2 is read from the 300 cfm row, the next higher row than 285 cfm, as WH-TD-25 section 5 directs.
7.  Loads are carried unrounded and shown to the nearest 100 Btuh at the zone totals. No safety factor is added.
For the reviewer
Contents, in the order of DS-07 section 10
Job data, design conditions, U-values
Summary, U-Values
Take-off by room
Take-Off, Internal Loads
Heat gain with peak hours; heat loss
Room Gain, Gain Summary, Heat Loss
Zone block loads, outdoor air, totals
Outdoor Air, Zone Loads
Unit selection, with next size down
Unit Selection
Room airflow and outdoor air
Room Airflow
Equipment schedule for the M sheet
Equipment Schedule
Source data
DS-07 Tables, Cayo Data
1.  Every calculated cell is a live formula. Blue figures are inputs copied from the drawings, the Order Data Sheet, the Morales email, DS-07 or Cayo WH-TD-25. Black figures are calculated. 
Changing a blue area, count, U-value or condition carries through to the loads, selection, airflow and model number. The split of rooms between WM-1 and WM-2 is fixed by A-1 note 6.
1.  WM-2 clearance. Cayo asks for 20 in. clear on the control side. Scaled from the A-1 DXF, the WM-2 cabinet is 15 in. from the Training Room exterior door opening (D1) on its west side; the east 
side has 63 in. to the nearest opening. WH-TD-25 does not say which side the controls are on. Confirm with Cayo before the wall opening is framed.
2.  IT / Elec 110. The network cabinet gives off about 2,050 Btuh around the clock, but the room shares WM-2 and its one programmable thermostat with rooms 109 and 111. DS-07 sizes the unit 
but does not cover nights and Sundays. Decide whether WM-2 holds its cooling setpoint when the building is closed or the room gets its own provision. This does not change the unit size.

--- page 3 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
U-Values
Page 3 of 20
U-VALUE BUILD-UPS
DS-07 section 4, parallel-path method. Layers from A-2 Rev B, R-values and framing factors from DS-07 Table 2.
W-1  Exterior wall, all elevations
Layer
R, cavity path
R, framing path
Data
Remarks
Outside air film
0.17
0.17
Table 2
5/16" fiber cement panel siding
0.15
0.15
Table 2
Weather barrier not counted
5/8" plywood sheathing
0.77
0.77
Table 2
2x6 SPF studs @ 16" o.c. / R-21 batt
21.00
6.875
Marked R / depth x 1.25
Full cavity, 5.5 in.
5/8" gypsum board
0.56
0.56
Table 2
Inside film
0.68
0.68
Table 2
Total R
23.330
9.205
Framing factor, FF
0.25
Table 2
Walls 16" o.c.
U = (1 - FF) / R cavity + FF / R framing
0.05931
U wall
0.059
R-1  Roof
Layer
R, cavity path
R, framing path
Data
Remarks
Outside air film
0.17
0.17
Table 2
TPO not counted
1/2" HD polyiso cover board
2.50
2.50
Table 2
3/4" plywood deck
0.93
0.93
Table 2
2x12 SPF rafters @ 24" o.c. / R-38 batt
38.00
14.063
Marked R / depth x 1.25
10 1/4" batt in 11 1/4"; air space not counted
5/8" gypsum board
0.56
0.56
Table 2
Lay-in ceiling not counted
Inside film
0.61
0.61
Table 2
Total R
42.770
18.833
Framing factor, FF
0.07
Table 2
Rafters 24" o.c.
U = (1 - FF) / R cavity + FF / R framing
0.02546
U roof
0.025
F-1  Floor over vented crawl space
Layer
R, cavity path
R, framing path
Data
Remarks
Inside film
0.92
0.92
Table 2
1/8" LVT
0.05
0.05
Table 2
LVT throughout
3/4" plywood deck
0.93
0.93
Table 2
2x8 SPF joists @ 16" o.c. / R-19 batt
19.00
9.063
Marked R / depth x 1.25
Underside film
0.17
0.17
Table 2
Bottom board not counted
Total R
21.070
11.133
Framing factor, FF
0.10
Table 2
Floor joists 16" o.c.
U = (1 - FF) / R cavity + FF / R framing
0.05170
U floor
0.052

--- page 4 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Take-Off
Page 4 of 20
TAKE-OFF BY ROOM
DS-07 section 3. Outside face of exterior walls, centerline of partitions. Source: A-1 and A-2 Rev B.
Opening schedule (A-1)
Mark
Description
W, ft
H, ft
Area, sf
U
SHGC
Qty A-1
Check
A
Horizontal slider
4.0
4.0
16
0.50
0.21
8
8
OK
Wall height, ft
9.5
B
Fixed window
5.0
4.0
20
0.46
0.23
5
5
OK
Finished floor to underside of rafters, A-2
SF1
Storefront, glass door
8.0
7.0
56
0.60
0.22
1
1
OK
D1
Insulated steel door
3.0
7.0
21
0.37
-
3
3
OK
Exterior walls
Face is the compass direction the wall looks toward. The front of the building faces west; north is to the left on A-1.
Room
Name
Face
Length, ft
Height, ft
Qty A
Qty B
Qty SF1
Qty D1
Glass, sf
Glass U x A
Door, sf
Net wall, sf
Unit
101
Reception / Waiting
W
14.0
9.5
133.0
-
-
1
-
56
33.6
-
77.0
WM-1
102
Manager
N
12.0
9.5
114.0
1
-
-
-
16
8.0
-
98.0
WM-1
102
Manager
W
12.0
9.5
114.0
1
-
-
-
16
8.0
-
98.0
WM-1
103
Office
W
10.0
9.5
95.0
1
-
-
-
16
8.0
-
79.0
WM-1
104
Open Office
N
19.0
9.5
180.5
1
-
-
-
16
8.0
-
164.5
WM-1
104
Open Office
E
22.0
9.5
209.0
2
-
-
-
32
16.0
-
177.0
WM-1
105
Corridor
N
5.0
9.5
47.5
-
-
-
1
-
-
21
26.5
WM-1
108
Break Room
E
14.0
9.5
133.0
1
-
-
-
16
8.0
-
117.0
WM-1
109
Training Room
W
24.0
9.5
228.0
-
3
-
-
60
27.6
-
168.0
WM-2
109
Training Room
S
24.0
9.5
228.0
-
2
-
1
40
18.4
21
167.0
WM-2
110
IT / Elec
E
8.0
9.5
76.0
-
-
-
-
-
-
-
76.0
WM-2
111
Field Supervisors
E
16.0
9.5
152.0
-
-
-
1
-
-
21
131.0
WM-2
111
Field Supervisors
S
12.0
9.5
114.0
1
-
-
-
16
8.0
-
98.0
WM-2
Total
192.0
1,824.0
8
5
1
3
284
143.6
63
1,477.0
Wall-mount unit openings are not deducted (DS-07 section 3).
Qty taken 
off
Gross 
wall, sf

--- page 5 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Take-Off
Page 5 of 20
Rooms: floor, roof and volume
Room
Name
Unit
Dim 1, ft
Dim 2, ft
Area, sf
Take-off checks
101
Reception / Waiting
WM-1
14.0
12.0
168
1,596
Yes
Item
Taken off
Drawing
Check
102
Manager
WM-1
12.0
12.0
144
1,368
Yes
Gross area, sf
2,160
2,160
OK
103
Office
WM-1
10.0
12.0
120
1,140
Yes
North wall, ft
36
36
OK
104
Open Office
WM-1
22.0
19.0
418
3,971
Yes
South wall, ft
36
36
OK
105
Corridor
WM-1
36.0
5.0
180
1,710
Yes
East wall, ft
60
60
OK
106
Women
WM-1
7.0
9.0
63
599
No
West wall, ft
60
60
OK
107
Men
WM-1
7.0
9.0
63
599
No
WM-1 area, sf
1,296
-
-
108
Break Room
WM-1
14.0
10.0
140
1,330
Yes
WM-2 area, sf
864
-
-
109
Training Room
WM-2
24.0
24.0
576
5,472
Yes
110
IT / Elec
WM-2
8.0
12.0
96
912
Yes
111
Field Supervisors
WM-2
16.0
12.0
192
1,824
Yes
Total
2,160
20,520
Volume, 
cf
Exterior 
wall?

--- page 6 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Internal Loads
Page 6 of 20
PEOPLE, LIGHTS AND EQUIPMENT BY ROOM
DS-07 section 5 and Table 5. No diversity. Occupants and fixtures: Order Data Sheet, Rooms tab. Equipment: T. Morales email, 03/05/2026.
Room
Name
Unit
People
Lights, W
PCs
Copier
Proj.
Refrig.
Micro
Equip. W
Space type
101
Reception / Waiting
WM-1
5
4
152
1
-
-
-
-
-
-
135
460
-
Reception
102
Manager
WM-1
1
4
152
1
-
-
-
-
-
-
135
460
-
Office
103
Office
WM-1
1
2
76
1
-
-
-
-
-
-
135
460
-
Office
104
Open Office
WM-1
7
8
304
7
1
-
-
-
-
-
1,395
4,757
-
Office
105
Corridor
WM-1
-
4
152
-
-
-
-
-
-
-
-
-
-
Corridor
106
Women
WM-1
-
1
38
-
-
-
-
-
-
-
-
-
-
Toilet room
107
Men
WM-1
-
1
38
-
-
-
-
-
-
-
-
-
-
Toilet room
108
Break Room
WM-1
4
3
114
-
-
-
-
1
1
1
-
2,100
500
Break room
109
Training Room
WM-2
21
12
456
1
-
1
-
-
-
-
485
1,654
-
Training room
110
IT / Elec
WM-2
-
1
38
-
-
-
1
-
-
-
600
2,046
-
IT / electrical
111
Field Supervisors
WM-2
3
4
152
3
-
-
-
-
-
-
405
1,381
-
Office
Total
42
44
1,672
14
1
1
1
1
1
1
3,290
13,319
500
Order Data Sheet total
42
44
Check
OK
OK
Watts per fixture (Order Data Sheet)
38
Training Room: 20 trainees plus instructor = 21 (Order Data Sheet and Morales email agree). Network cabinet: 600 W measured average, around the clock. Corridor and restrooms have no equipment.
2x4 LED 
fixtures
Network 
cabinet
Coffee 
maker
Equip. 
sensible 
Btuh
Equip. 
latent Btuh

--- page 7 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Gain
Page 7 of 20
ROOM HEAT GAIN BY HOUR, Btuh
DS-07 section 5. Solar time. Shaded cell = peak hour for the room.
Room
Component
Detail
Face
Factor
8
9
10
11
12
13
14
15
16
17
18
101  RECEPTION / WAITING   (WM-1)
101
Wall
W-1 net wall
W
77.0
0.059
32
36
45
55
64
77
91
118
145
177
200
101
Glass conduction
1 x SF1, U
W
56.0
0.600
571
571
571
571
571
571
571
571
571
571
571
101
Glass solar
1 x SF1, SHGC
W
56.0
0.220
209
271
345
407
456
702
1,281
1,848
2,144
2,094
1,540
101
Roof
R-1
Roof
168.0
0.025
8
21
42
71
101
130
155
172
181
176
168
101
Floor
F-1, crawl space
-
168.0
0.052
105
105
105
105
105
105
105
105
105
105
105
101
People
Sensible
-
5
250
1,250
1,250
1,250
1,250
1,250
1,250
1,250
1,250
1,250
1,250
1,250
101
Lights
Installed W x 3.41
-
152
3.41
518
518
518
518
518
518
518
518
518
518
518
101
Equipment
From Internal Loads
-
460
460
460
460
460
460
460
460
460
460
460
101
Duct gain
5% of lines above
-
5%
158
162
167
172
176
191
222
252
269
268
241
101
ROOM SENSIBLE
3,312
3,395
3,504
3,609
3,701
4,005
4,654
5,295
5,643
5,620
5,053
102  MANAGER   (WM-1)
102
Wall
W-1 net wall
N
98.0
0.059
52
64
75
87
98
110
121
127
133
139
145
102
Wall
W-1 net wall
W
98.0
0.059
40
46
58
69
81
98
116
150
185
225
254
102
Glass conduction
1 x A, U
N
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
102
Glass solar
1 x A, SHGC
N
16.0
0.210
84
94
108
121
128
134
131
124
121
121
108
102
Glass conduction
1 x A, U
W
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
102
Glass solar
1 x A, SHGC
W
16.0
0.210
57
74
94
111
124
192
349
504
585
571
420
102
Roof
R-1
Roof
144.0
0.025
7
18
36
61
86
112
133
148
155
151
144
102
Floor
F-1, crawl space
-
144.0
0.052
90
90
90
90
90
90
90
90
90
90
90
102
People
Sensible
-
1
250
250
250
250
250
250
250
250
250
250
250
250
102
Lights
Installed W x 3.41
-
152
3.41
518
518
518
518
518
518
518
518
518
518
518
102
Equipment
From Internal Loads
-
460
460
460
460
460
460
460
460
460
460
460
102
Duct gain
5% of lines above
-
5%
92
94
98
102
105
112
122
132
138
140
133
102
ROOM SENSIBLE
1,923
1,981
2,059
2,142
2,214
2,348
2,563
2,776
2,907
2,938
2,794
Area / 
count

--- page 8 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Gain
Page 8 of 20
ROOM HEAT GAIN BY HOUR, Btuh
DS-07 section 5. Solar time. Shaded cell = peak hour for the room.
Room
Component
Detail
Face
Factor
8
9
10
11
12
13
14
15
16
17
18
Area / 
count
103  OFFICE   (WM-1)
103
Wall
W-1 net wall
W
79.0
0.059
33
37
47
56
65
79
93
121
149
182
205
103
Glass conduction
1 x A, U
W
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
103
Glass solar
1 x A, SHGC
W
16.0
0.210
57
74
94
111
124
192
349
504
585
571
420
103
Roof
R-1
Roof
120.0
0.025
6
15
30
51
72
93
111
123
129
126
120
103
Floor
F-1, crawl space
-
120.0
0.052
75
75
75
75
75
75
75
75
75
75
75
103
People
Sensible
-
1
250
250
250
250
250
250
250
250
250
250
250
250
103
Lights
Installed W x 3.41
-
76
3.41
259
259
259
259
259
259
259
259
259
259
259
103
Equipment
From Internal Loads
-
460
460
460
460
460
460
460
460
460
460
460
103
Duct gain
5% of lines above
-
5%
64
65
68
70
72
77
87
96
102
103
96
103
ROOM SENSIBLE
1,340
1,372
1,419
1,468
1,514
1,621
1,821
2,025
2,145
2,162
2,022
104  OPEN OFFICE   (WM-1)
104
Wall
W-1 net wall
N
164.5
0.059
87
107
126
146
165
184
204
214
223
233
243
104
Wall
W-1 net wall
E
177.0
0.059
136
219
303
355
397
397
376
345
324
303
292
104
Glass conduction
1 x A, U
N
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
104
Glass solar
1 x A, SHGC
N
16.0
0.210
84
94
108
121
128
134
131
124
121
121
108
104
Glass conduction
2 x A, U
E
32.0
0.500
272
272
272
272
272
272
272
272
272
272
272
104
Glass solar
2 x A, SHGC
E
32.0
0.210
1,042
1,109
981
706
497
410
363
323
276
228
175
104
Roof
R-1
Roof
418.0
0.025
21
52
105
178
251
324
387
428
449
439
418
104
Floor
F-1, crawl space
-
418.0
0.052
261
261
261
261
261
261
261
261
261
261
261
104
People
Sensible
-
7
250
1,750
1,750
1,750
1,750
1,750
1,750
1,750
1,750
1,750
1,750
1,750
104
Lights
Installed W x 3.41
-
304
3.41
1,037
1,037
1,037
1,037
1,037
1,037
1,037
1,037
1,037
1,037
1,037
104
Equipment
From Internal Loads
-
4,757
4,757
4,757
4,757
4,757
4,757
4,757
4,757
4,757
4,757
4,757
104
Duct gain
5% of lines above
-
5%
479
490
492
486
483
483
484
482
480
477
472
104
ROOM SENSIBLE
10,061
10,283
10,326
10,203
10,133
10,145
10,156
10,128
10,085
10,013
9,920

--- page 9 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Gain
Page 9 of 20
ROOM HEAT GAIN BY HOUR, Btuh
DS-07 section 5. Solar time. Shaded cell = peak hour for the room.
Room
Component
Detail
Face
Factor
8
9
10
11
12
13
14
15
16
17
18
Area / 
count
105  CORRIDOR   (WM-1)
105
Wall
W-1 net wall
N
26.5
0.059
14
17
20
23
27
30
33
34
36
38
39
105
Door
1 x D1
N
21.0
0.370
70
85
101
117
132
148
163
171
179
186
194
105
Roof
R-1
Roof
180.0
0.025
9
23
45
77
108
140
167
185
194
189
180
105
Floor
F-1, crawl space
-
180.0
0.052
112
112
112
112
112
112
112
112
112
112
112
105
Lights
Installed W x 3.41
-
152
3.41
518
518
518
518
518
518
518
518
518
518
518
105
Duct gain
5% of lines above
-
5%
36
38
40
42
45
47
50
51
52
52
52
105
ROOM SENSIBLE
760
794
837
889
942
995
1,043
1,072
1,091
1,096
1,096
106  WOMEN   (WM-1)
106
Roof
R-1
Roof
63.0
0.025
3
8
16
27
38
49
58
65
68
66
63
106
Floor
F-1, crawl space
-
63.0
0.052
39
39
39
39
39
39
39
39
39
39
39
106
Lights
Installed W x 3.41
-
38
3.41
130
130
130
130
130
130
130
130
130
130
130
106
Duct gain
5% of lines above
-
5%
9
9
9
10
10
11
11
12
12
12
12
106
ROOM SENSIBLE
181
186
194
205
217
229
239
245
248
247
243
107  MEN   (WM-1)
107
Roof
R-1
Roof
63.0
0.025
3
8
16
27
38
49
58
65
68
66
63
107
Floor
F-1, crawl space
-
63.0
0.052
39
39
39
39
39
39
39
39
39
39
39
107
Lights
Installed W x 3.41
-
38
3.41
130
130
130
130
130
130
130
130
130
130
130
107
Duct gain
5% of lines above
-
5%
9
9
9
10
10
11
11
12
12
12
12
107
ROOM SENSIBLE
181
186
194
205
217
229
239
245
248
247
243
108  BREAK ROOM   (WM-1)
108
Wall
W-1 net wall
E
117.0
0.059
90
145
200
235
262
262
249
228
214
200
193
108
Glass conduction
1 x A, U
E
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
108
Glass solar
1 x A, SHGC
E
16.0
0.210
521
554
491
353
249
205
181
161
138
114
87
108
Roof
R-1
Roof
140.0
0.025
7
18
35
60
84
109
130
144
151
147
140
108
Floor
F-1, crawl space
-
140.0
0.052
87
87
87
87
87
87
87
87
87
87
87
108
People
Sensible
-
4
250
1,000
1,000
1,000
1,000
1,000
1,000
1,000
1,000
1,000
1,000
1,000
108
Lights
Installed W x 3.41
-
114
3.41
389
389
389
389
389
389
389
389
389
389
389
108
Equipment
From Internal Loads
-
2,100
2,100
2,100
2,100
2,100
2,100
2,100
2,100
2,100
2,100
2,100
108
Duct gain
5% of lines above
-
5%
216
221
222
218
215
214
214
212
211
209
207
108
ROOM SENSIBLE
4,546
4,650
4,660
4,577
4,522
4,502
4,485
4,457
4,425
4,382
4,339

--- page 10 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Gain
Page 10 of 20
ROOM HEAT GAIN BY HOUR, Btuh
DS-07 section 5. Solar time. Shaded cell = peak hour for the room.
Room
Component
Detail
Face
Factor
8
9
10
11
12
13
14
15
16
17
18
Area / 
count
109  TRAINING ROOM   (WM-2)
109
Wall
W-1 net wall
W
168.0
0.059
69
79
99
119
139
169
198
258
317
387
436
109
Wall
W-1 net wall
S
167.0
0.059
69
89
128
177
236
296
345
384
404
394
374
109
Door
1 x D1
S
21.0
0.370
54
70
101
140
186
233
272
303
319
311
295
109
Glass conduction
3 x B, U
W
60.0
0.460
469
469
469
469
469
469
469
469
469
469
469
109
Glass solar
3 x B, SHGC
W
60.0
0.230
235
304
386
455
511
787
1,435
2,070
2,401
2,346
1,725
109
Glass conduction
2 x B, U
S
40.0
0.460
313
313
313
313
313
313
313
313
313
313
313
109
Glass solar
2 x B, SHGC
S
40.0
0.230
230
451
699
902
1,030
1,067
994
828
607
405
248
109
Roof
R-1
Roof
576.0
0.025
29
72
144
245
346
446
533
590
619
605
576
109
Floor
F-1, crawl space
-
576.0
0.052
359
359
359
359
359
359
359
359
359
359
359
109
People
Sensible
-
21
245
5,145
5,145
5,145
5,145
5,145
5,145
5,145
5,145
5,145
5,145
5,145
109
Lights
Installed W x 3.41
-
456
3.41
1,555
1,555
1,555
1,555
1,555
1,555
1,555
1,555
1,555
1,555
1,555
109
Equipment
From Internal Loads
-
1,654
1,654
1,654
1,654
1,654
1,654
1,654
1,654
1,654
1,654
1,654
109
Duct gain
5% of lines above
-
5%
509
528
553
577
597
625
664
696
708
697
658
109
ROOM SENSIBLE
10,690
11,088
11,606
12,110
12,541
13,117
13,935
14,625
14,871
14,639
13,808

--- page 11 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Gain
Page 11 of 20
ROOM HEAT GAIN BY HOUR, Btuh
DS-07 section 5. Solar time. Shaded cell = peak hour for the room.
Room
Component
Detail
Face
Factor
8
9
10
11
12
13
14
15
16
17
18
Area / 
count
110  IT / ELEC   (WM-2)
110
Wall
W-1 net wall
E
76.0
0.059
58
94
130
152
170
170
161
148
139
130
126
110
Roof
R-1
Roof
96.0
0.025
5
12
24
41
58
74
89
98
103
101
96
110
Floor
F-1, crawl space
-
96.0
0.052
60
60
60
60
60
60
60
60
60
60
60
110
Lights
Installed W x 3.41
-
38
3.41
130
130
130
130
130
130
130
130
130
130
130
110
Equipment
From Internal Loads
-
2,046
2,046
2,046
2,046
2,046
2,046
2,046
2,046
2,046
2,046
2,046
110
Duct gain
5% of lines above
-
5%
115
117
119
121
123
124
124
124
124
123
123
110
ROOM SENSIBLE
2,414
2,459
2,509
2,550
2,587
2,604
2,610
2,606
2,602
2,590
2,580
111  FIELD SUPERVISORS   (WM-2)
111
Wall
W-1 net wall
E
131.0
0.059
100
162
224
263
294
294
278
255
240
224
216
111
Wall
W-1 net wall
S
98.0
0.059
40
52
75
104
139
173
202
225
237
231
220
111
Door
1 x D1
E
21.0
0.370
101
163
225
264
295
295
280
256
241
225
218
111
Glass conduction
1 x A, U
S
16.0
0.500
136
136
136
136
136
136
136
136
136
136
136
111
Glass solar
1 x A, SHGC
S
16.0
0.210
84
165
255
329
376
390
363
302
222
148
91
111
Roof
R-1
Roof
192.0
0.025
10
24
48
82
115
149
178
197
206
202
192
111
Floor
F-1, crawl space
-
192.0
0.052
120
120
120
120
120
120
120
120
120
120
120
111
People
Sensible
-
3
250
750
750
750
750
750
750
750
750
750
750
750
111
Lights
Installed W x 3.41
-
152
3.41
518
518
518
518
518
518
518
518
518
518
518
111
Equipment
From Internal Loads
-
1,381
1,381
1,381
1,381
1,381
1,381
1,381
1,381
1,381
1,381
1,381
111
Duct gain
5% of lines above
-
5%
162
174
187
197
206
210
210
207
203
197
192
111
ROOM SENSIBLE
3,403
3,645
3,920
4,144
4,331
4,416
4,416
4,348
4,253
4,132
4,034

--- page 12 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Gain Summary
Page 12 of 20
ROOM HEAT GAIN AT PEAK HOUR, Btuh
DS-07 section 10. Each room at its own peak hour; used for airflow only. Zone loads use the block load on the Zone Loads sheet.
Room
Name
Unit
Wall
Door
Roof
Floor
People
Lights
Equip.
Duct gain
Latent
101
Reception / Waiting
WM-1
16:00
145
-
571
2,144
181
105
1,250
518
460
269
5,643
1,000
102
Manager
WM-1
17:00
364
-
272
692
151
90
250
518
460
140
2,938
200
103
Office
WM-1
17:00
182
-
136
571
126
75
250
259
460
103
2,162
200
104
Open Office
WM-1
10:00
429
-
408
1,089
105
261
1,750
1,037
4,757
492
10,326
1,400
105
Corridor
WM-1
18:00
39
194
-
-
180
112
-
518
-
52
1,096
-
106
Women
WM-1
16:00
-
-
-
-
68
39
-
130
-
12
248
-
107
Men
WM-1
16:00
-
-
-
-
68
39
-
130
-
12
248
-
108
Break Room
WM-1
10:00
200
-
136
491
35
87
1,000
389
2,100
222
4,660
1,300
109
Training Room
WM-2
16:00
721
319
782
3,008
619
359
5,145
1,555
1,654
708
14,871
3,255
110
IT / Elec
WM-2
14:00
161
-
-
-
89
60
-
130
2,046
124
2,610
-
111
Field Supervisors
WM-2
13:00
467
295
136
390
149
120
750
518
1,381
210
4,416
600
WM-1 sum of room peaks
27,323
4,100
WM-2 sum of room peaks
21,897
3,855
Peak 
hour
Glass 
cond.
Glass 
solar
Peak 
sensible
Latent = people x latent per person (Table 5), plus 500 Btuh for the two-burner coffee maker in the Break Room. Peak hour is solar time. The sum of room peaks is not the zone load; see Zone Loads for the block 
load.

--- page 13 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Heat Loss
Page 13 of 20
ROOM HEAT LOSS, Btuh
DS-07 sections 6 and 7. 22 °F difference. No credit for people, lights or equipment.
Room
Name
Net wall, sf
Wall
Door, sf
Door
Glass
Roof
Floor
Volume, cf
Infil. cfm
Infil.
Subtotal
Duct 5%
101
Reception / Waiting
77.0
100
-
-
33.6
739
92
192
1,596
8.0
193
1,317
66
1,383
102
Manager
196.0
254
-
-
16.0
352
79
165
1,368
6.8
166
1,016
51
1,067
103
Office
79.0
103
-
-
8.0
176
66
137
1,140
5.7
138
620
31
651
104
Open Office
341.5
443
-
-
24.0
528
230
478
3,971
19.9
480
2,160
108
2,268
105
Corridor
26.5
34
21
171
-
-
99
206
1,710
8.6
207
717
36
753
106
Women
-
-
-
-
-
-
35
72
599
-
-
107
5
112
107
Men
-
-
-
-
-
-
35
72
599
-
-
107
5
112
108
Break Room
117.0
152
-
-
8.0
176
77
160
1,330
6.7
161
726
36
762
109
Training Room
335.0
435
21
171
46.0
1,012
317
659
5,472
27.4
662
3,256
163
3,418
110
IT / Elec
76.0
99
-
-
-
-
53
110
912
4.6
110
372
19
390
111
Field Supervisors
229.0
297
21
171
8.0
176
106
220
1,824
9.1
221
1,190
60
1,250
WM-1
Rooms 101-108
837.0
1,086
21
171
89.6
1,971
713
1,483
12,312
55.6
1,345
6,769
338
7,107
WM-2
Rooms 109-111
640.0
831
42
342
54.0
1,188
475
988
8,208
41.0
993
4,817
241
5,058
Infiltration = 0.30 air changes per hour in rooms with an exterior wall; Women 106 and Men 107 are interior rooms. Outdoor air is added at the unit on the Zone Loads sheet.
Glass U x 
A
Room heat 
loss

--- page 14 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Outdoor Air
Page 14 of 20
OUTDOOR AIR, VENTILATION OPTION AND INFILTRATION
DS-07 section 6, Table 6 and section 8. ERV effectiveness from Cayo WH-TD-25 section 5.
Room
Space type
Unit
People
cfm/ person
Area, sf
cfm/sq ft
101  Reception / Waiting
Reception
WM-1
5
5.0
168
0.06
35.08
43.9
102  Manager
Office
WM-1
1
5.0
144
0.06
13.64
17.1
103  Office
Office
WM-1
1
5.0
120
0.06
12.20
15.3
104  Open Office
Office
WM-1
7
5.0
418
0.06
60.08
75.1
105  Corridor
Corridor
WM-1
-
-
180
0.06
10.80
13.5
106  Women
Toilet room
WM-1
-
-
63
-
-
-
107  Men
Toilet room
WM-1
-
-
63
-
-
-
108  Break Room
Break room
WM-1
4
5.0
140
0.06
28.40
35.5
109  Training Room
Training room
WM-2
21
7.5
576
0.06
192.06
240.1
110  IT / Elec
IT / electrical
WM-2
-
-
96
0.06
5.76
7.2
111  Field Supervisors
Office
WM-2
3
5.0
192
0.06
26.52
33.2
Zone outdoor air and ventilation option
Item
Basis
WM-1
WM-2
Sum of rooms, cfm
Section 6
200.3
280.4
Zone outdoor air setting, cfm
Up to next 5 cfm
205
285
Training, classroom or assembly room?
Section 8
No
Yes
Ventilation option code
R = ERV, D = damper
D
R
ERV effectiveness, sensible summer
Cayo sec. 5, next higher row
-
0.68
ERV effectiveness, latent summer
Cayo sec. 5, next higher row
-
0.60
ERV effectiveness, total summer
Cayo sec. 5, next higher row
-
0.63
ERV effectiveness, sensible winter
Cayo sec. 5, next higher row
-
0.72
Outdoor air sensible, Btuh
1.1 x cfm x 17 x (1 - eff.)
3,834
1,705
Outdoor air latent, Btuh
0.68 x cfm x 57 x (1 - eff.)
7,946
4,419
Outdoor air winter, Btuh
1.1 x cfm x 22 x (1 - eff.)
4,961
1,931
Summer infiltration check
Building toilet exhaust, cfm
70 cfm each toilet room
140
Outdoor air through ventilator dampers, cfm
Option D units only
205
Summer infiltration
None if dampers >= exhaust
None
Breathing 
zone cfm
Room outdoor 
air cfm (/ 0.8)

--- page 15 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Zone Loads
Page 15 of 20
ZONE BLOCK LOADS AND ZONE TOTALS, Btuh
DS-07 section 8. Room sensible gains added hour by hour; outdoor air added at the unit with no duct factor.
Room
Solar hour
8
9
10
11
12
13
14
15
16
17
18
101
Reception / Waiting
3,312
3,395
3,504
3,609
3,701
4,005
4,654
5,295
5,643
5,620
5,053
102
Manager
1,923
1,981
2,059
2,142
2,214
2,348
2,563
2,776
2,907
2,938
2,794
103
Office
1,340
1,372
1,419
1,468
1,514
1,621
1,821
2,025
2,145
2,162
2,022
104
Open Office
10,061
10,283
10,326
10,203
10,133
10,145
10,156
10,128
10,085
10,013
9,920
105
Corridor
760
794
837
889
942
995
1,043
1,072
1,091
1,096
1,096
106
Women
181
186
194
205
217
229
239
245
248
247
243
107
Men
181
186
194
205
217
229
239
245
248
247
243
108
Break Room
4,546
4,650
4,660
4,577
4,522
4,502
4,485
4,457
4,425
4,382
4,339
WM-1
Block sensible load
22,303
22,846
23,192
23,299
23,460
24,074
25,199
26,243
26,794
26,706
25,712
109
Training Room
10,690
11,088
11,606
12,110
12,541
13,117
13,935
14,625
14,871
14,639
13,808
110
IT / Elec
2,414
2,459
2,509
2,550
2,587
2,604
2,610
2,606
2,602
2,590
2,580
111
Field Supervisors
3,403
3,645
3,920
4,144
4,331
4,416
4,416
4,348
4,253
4,132
4,034
WM-2
Block sensible load
16,507
17,191
18,035
18,804
19,458
20,138
20,962
21,579
21,726
21,361
20,422
Zone totals
Item
WM-1
WM-1, nearest 100
WM-2
WM-2, nearest 100
Peak hour (solar time)
16:00
16:00
Room sensible at peak hour
26,794
21,726
Outdoor air sensible
3,834
1,705
ZONE SENSIBLE
30,627
30,600
23,431
23,400
Room latent (people, appliances)
4,100
3,855
Outdoor air latent
7,946
4,419
ZONE LATENT
12,046
12,000
8,274
8,300
ZONE TOTAL COOLING
42,673
42,700
31,705
31,700
Room heat loss
7,107
5,058
Outdoor air, winter
4,961
1,931
ZONE HEAT LOSS
12,068
12,100
6,989
7,000
Each total is rounded on its own, so rounded sensible plus rounded latent can differ from the rounded total by 100. Unit selection compares the unrounded loads. Shaded cell = zone peak hour.

--- page 16 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Unit Selection
Page 16 of 20
UNIT SELECTION
DS-07 section 8. Smallest model whose total, sensible and latent capacities each meet the zone load at 92 °F outdoor and the entering wet bulb.
WM-1   candidate models at 92 °F outdoor
Load, Btuh: Total
42,673
Sensible
30,627
Latent
12,046
Outdoor air, cfm
205
1 - total eff.
1.00
Model
Rated cfm
All meet?
WH024
800
66.47
22,060
24,020
16,480
16,740
23,813
16,713
7,100
No
No
No
Yes
No
WH030
1,000
65.68
27,320
29,680
20,400
20,700
29,056
20,621
8,435
No
No
No
Yes
No
WH036
1,200
65.15
33,340
36,200
24,700
25,000
35,141
24,889
10,252
No
No
No
Yes
No
WH042
1,400
64.77
37,900
41,220
28,260
28,700
39,739
28,504
11,235
No
No
No
Yes
No
WH048
1,600
64.49
43,980
47,840
32,820
33,060
45,899
32,939
12,960
Yes
Yes
Yes
Yes
Yes
WH060
1,850
64.22
52,900
57,460
39,740
40,020
54,922
39,864
15,058
Yes
Yes
Yes
Yes
Yes
Model picked
WH048
Capacity at design, Btuh
Load
Picked
Margin
Margin, %
Margin
Margin, %
Next size down
WH042
Total
42,673
45,899
+3,226
+7.6%
39,739
-2,934
-6.9%
Sensible
30,627
32,939
+2,312
+7.5%
28,504
-2,124
-6.9%
Latent
12,046
12,960
+914
+7.6%
11,235
-810
-6.7%
WM-2   candidate models at 92 °F outdoor
Load, Btuh: Total
31,705
Sensible
23,431
Latent
8,274
Outdoor air, cfm
285
1 - total eff.
0.37
Model
Rated cfm
All meet?
WH024
800
64.54
22,060
24,020
16,480
16,740
23,057
16,612
6,445
No
No
No
Yes
No
WH030
1,000
64.13
27,320
29,680
20,400
20,700
28,327
20,528
7,799
No
No
No
Yes
No
WH036
1,200
63.86
33,340
36,200
24,700
25,000
34,405
24,812
9,593
Yes
Yes
Yes
Yes
Yes
WH042
1,400
63.67
37,900
41,220
28,260
28,700
39,007
28,407
10,600
Yes
Yes
Yes
Yes
Yes
WH048
1,600
63.52
43,980
47,840
32,820
33,060
45,155
32,893
12,262
Yes
Yes
Yes
Yes
Yes
WH060
1,850
63.38
52,900
57,460
39,740
40,020
54,162
39,817
14,344
Yes
Yes
Yes
Yes
Yes
Model picked
WH036
Capacity at design, Btuh
Load
Picked
Margin
Margin, %
Margin
Margin, %
Next size down
WH030
Total
31,705
34,405
+2,700
+8.5%
28,327
-3,377
-10.7%
Sensible
23,431
24,812
+1,381
+5.9%
20,528
-2,903
-12.4%
Latent
8,274
9,593
+1,320
+16.0%
7,799
-474
-5.7%
Heater kit: smallest kit that carries the whole zone heat loss with the heat pump off, rated at 240 V
Unit
Kit 05 Btuh
Kit 10 Btuh
Kit 15 Btuh
Kit picked
Kit kW
Kit Btuh
Margin
WM-1
12,068
17,065
34,130
51,195
05
5.0
17,065
+4,997
WM-2
6,989
17,065
34,130
51,195
05
5.0
17,065
+10,076
Entering WB, 
°F
Total 92°F / 
62 WB
Total 92°F / 
67 WB
Sensible 92°F 
/ 62 WB
Sensible 92°F 
/ 67 WB
TOTAL at 
design
SENSIBLE at 
design
LATENT at 
design
Total 
meets?
Sens. 
meets?
Latent 
meets?
Outdoor air 
in limit?
Next size 
down
Entering WB, 
°F
Total 92°F / 
62 WB
Total 92°F / 
67 WB
Sensible 92°F 
/ 62 WB
Sensible 92°F 
/ 67 WB
TOTAL at 
design
SENSIBLE at 
design
LATENT at 
design
Total 
meets?
Sens. 
meets?
Latent 
meets?
Outdoor air 
in limit?
Next size 
down
Zone heat 
loss
Entering WB = 62.5 + (outdoor air cfm / unit cfm) x 15.5, with the second term x (1 - total effectiveness) for the ERV. Capacities are interpolated between the 90 and 95 °F columns and the 62 and 67 °F rows on the 
Cayo Data sheet. Latent = total less sensible. No safety factor. Job voltage: 120/240 V, 1 phase (Order Data Sheet), so kits are read at 240 V.

--- page 17 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Room Airflow
Page 17 of 20
ROOM AIRFLOW AND OUTDOOR AIR SCHEDULE
DS-07 section 9. Unit rated airflow shared in proportion to each room's own peak sensible gain.
Room
Name
Unit
Peak hour
Adjust
101
Reception / Waiting
WM-1
5,643
16:00
20.7%
330.5
330
-
330
43.9
-
102
Manager
WM-1
2,938
17:00
10.8%
172.1
170
-
170
17.1
-
103
Office
WM-1
2,162
17:00
7.9%
126.6
125
-
125
15.3
-
104
Open Office
WM-1
10,326
10:00
37.8%
604.7
605
-
605
75.1
-
105
Corridor
WM-1
1,096
18:00
4.0%
64.2
65
-
65
13.5
-
106
Women
WM-1
248
16:00
0.9%
14.5
15
-
15
-
70
107
Men
WM-1
248
16:00
0.9%
14.5
15
-
15
-
70
108
Break Room
WM-1
4,660
10:00
17.1%
272.9
275
-
275
35.5
-
WM-1
Unit rated airflow
27,323
100.0%
1,600
1,600
-
1,600
200.3
140
Check / unit outdoor air setting
OK
205
109
Training Room
WM-2
14,871
16:00
67.9%
814.9
815
-
815
240.1
-
110
IT / Elec
WM-2
2,610
14:00
11.9%
143.0
145
-
145
7.2
-
111
Field Supervisors
WM-2
4,416
13:00
20.2%
242.0
240
-
240
33.2
-
WM-2
Unit rated airflow
21,897
100.0%
1,200
1,200
-
1,200
280.4
-
Check / unit outdoor air setting
OK
285
Room outdoor air is the calculated requirement at the room, before the zone is rounded up. Set the unit ventilators at 205 cfm (WM-1) and 285 cfm (WM-2).
Women 106 and Men 107 each exhaust 70 cfm but get little supply air, so the balance has to transfer in from the corridor. Show door undercuts or transfer grilles on the M sheet.
Peak sensible, 
Btuh
Share of zone
Airflow, 
unrounded
Rounded to 5 
cfm
SUPPLY AIR, 
cfm
OUTDOOR 
AIR, cfm (in 
supply)
EXHAUST, 
cfm

--- page 18 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Equipment Schedule
Page 18 of 20
EQUIPMENT SCHEDULE - WALL-MOUNT HEAT PUMPS
For the M sheet. DS-07 section 10. Cayo WH Series, WH-TD-25.
WM-1
WM-2
Location
North end wall, at Open Office 104
South end wall, at Training Room 109
Rooms served
101 - 108
109 - 111
Manufacturer
Cayo Climate Systems, WH Series
Cayo Climate Systems, WH Series
FULL MODEL NUMBER
WH048-A-05-D-3-C
WH036-A-05-R-3-C
Nominal tons
4.0
3.0
Supply air, cfm
1,600
1,200
Outdoor air, cfm
205
285
Entering wet bulb at design, °F
64.49
63.86
Cooling capacity at design, total, Btuh
45,900
34,400
Cooling capacity at design, sensible, Btuh
32,900
24,800
Heat pump heating capacity at 47 °F, Btuh
45,000
33,800
Heater, kW at 240 V
5.0
5.0
Heater, Btuh at 240 V
17,065
17,065
Volts / phase / Hz
208/230 / 1 / 60  (service is 240 V)
208/230 / 1 / 60  (service is 240 V)
MCA, amperes
58
51
Maximum fuse or breaker, amperes
60
60
Weight, lb (base plus ventilation option)
580
540
Cabinet finish
Gray
Gray
Coils
Coated, indoor and outdoor
Coated, indoor and outdoor
Ventilation option
Motorized damper ventilator w/ relief
Energy recovery ventilator (ERV)
Thermostat
Programmable, 2-stage, occupied output
Programmable, 2-stage, occupied output
Model number, position by position
Position and reason
WM-1
WM-2
1  Series and size: Unit Selection
WH048
WH036
2  Voltage: 240 V, 1 ph service = code A
A
A
3  Heater kit: Unit Selection
05
05
4  Ventilation: D damper, R ERV (DS-07 section 8)
D
R
5  Cabinet finish: gray (Order Data Sheet)
3
3
6  Coils: coated, customer upgrade (Order Data Sheet)
C
C
Design cooling conditions: 92 °F outdoor dry bulb and the entering wet bulb shown. Capacities are net of blower heat and rounded to the nearest 100 
Btuh. MCA and maximum fuse or breaker are for a single supply circuit and include the ventilation option.

--- page 19 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
DS-07 Tables
Page 19 of 20
DS-07 REV 6 DATA USED
Transcribed from DS-07 Rev 6, January 12, 2025. Tables 1 to 6.
Table 1. Design conditions
Dry bulb
Wet bulb
gr/lb
Constants
Summer outdoor
92
78
122
Floor over crawl space, °F (sec. 5)
12
Summer indoor (50% RH)
75
62.5
65
Btuh per watt (sec. 5)
3.41
Winter outdoor
48
Supply duct factor (secs. 5, 7)
0.05
Winter indoor
70
Air sensible factor
1.1
Summer difference, °F and gr/lb
17
57
Air latent factor
0.68
Winter difference, °F
22
Air distribution effectiveness (sec. 6)
0.8
Winter infiltration, air changes/h (sec. 6)
0.3
Toilet exhaust, cfm each (sec. 6)
70
Table 2. R-values and framing factors used on this job
Outside air film (wall, roof)
0.17
FF, Walls 16" o.c.
0.25
Underside film, floor over vented crawl space
0.17
FF, Rafters 24" o.c.
0.07
Inside film, wall
0.68
FF, Floor joists 16" o.c.
0.10
Inside film, roof / ceiling
0.61
Actual 2x6 depth, in.
5.50
Inside film, floor
0.92
Actual 2x8 depth, in.
7.25
5/16" fiber cement siding
0.15
Actual 2x12 depth, in.
11.25
5/8" plywood
0.77
3/4" plywood
0.93
5/8" gypsum board
0.56
1/2" HD polyiso cover board
2.50
1/8" LVT or resilient flooring
0.05
SPF framing, per inch of actual depth
1.25
Table 3. CLTD, °F (solar time)
Faces
8
9
10
11
12
13
14
15
16
17
18
N
9
11
13
15
17
19
21
22
23
24
25
NE
13
19
25
30
32
32
31
30
28
27
26
E
13
21
29
34
38
38
36
33
31
29
28
SE
10
15
23
30
37
40
41
39
36
33
29
S
7
9
13
18
24
30
35
39
41
40
38
SW
7
8
10
12
14
19
25
32
39
44
46
W
7
8
10
12
14
17
20
26
32
39
44
NW
7
8
10
12
14
17
20
24
28
34
38
Roof
2
5
10
17
24
31
37
41
43
42
40
Table 4. Solar load factor SLF, Btuh per sq ft at SHGC = 1.0 (solar time)
Faces
8
9
10
11
12
13
14
15
16
17
18
N
25
28
32
36
38
40
39
37
36
36
32
NE
126
122
97
71
58
52
48
43
37
31
23
E
155
165
146
105
74
61
54
48
41
34
26
SE
123
156
164
148
115
80
62
50
41
31
23
S
25
49
76
98
112
116
108
90
66
44
27
SW
16
22
28
35
64
106
145
169
171
141
73
W
17
22
28
33
37
57
104
150
174
170
125
NW
17
22
28
33
37
43
66
100
131
140
108
Tables 5 and 6. People, and outdoor air rates, by space type
Space type
cfm/ sq ft
Office
250
200
5
0.06
Reception
250
200
5
0.06
Break room
250
200
5
0.06
Training room
245
155
7.5
0.06
Corridor
0
0
0
0.06
IT / electrical
0
0
0
0.06
Toilet room
0
0
0
0.00
Table 5. Equipment
Equipment
Watts
Desktop PC with two monitors
135
Copier / multifunction printer, floor
450
Projector, ceiling
350
Network cabinet: average draw, W (Morales email)
600
Refrigerator, full size
700
0
Microwave
400
0
Coffee maker, 2-burner
1,000
500
Sensible 
Btuh/ 
person
Latent 
Btuh/ 
person
cfm/ 
person
Sensible 
Btuh
Latent 
Btuh

--- page 20 of 20 ---
Job 26-031  |  Heat loss and heat gain, DS-07 Rev 6
Cayo Data
Page 20 of 20
CAYO WH SERIES DATA USED
Transcribed from Cayo WH-TD-25, September 2025.
Section 1. General data and section 6, electrical, voltage code A (208/230-1-60)
Model
Rated cfm
MCA kit 00
MOCP kit 00
MCA kit 05 MOCP kit 05 MCA kit 10 MOCP kit 10 MCA kit 15 MOCP kit 15
WH024
2
800
22,800
395
350
21
30
47
50
73
80
-
-
WH030
2.5
1,000
28,000
405
350
23
35
49
50
75
80
-
-
WH036
3
1,200
33,800
430
350
25
35
51
60
77
80
-
-
WH042
3.5
1,400
39,500
510
450
29
45
55
60
81
90
107
110
WH048
4
1,600
45,000
525
450
32
50
58
60
84
90
110
110
WH060
5
1,850
55,000
560
450
38
60
64
70
90
90
116
125
Section 4. Cooling capacity, Btuh (total and sensible, by outdoor dry bulb)
Model
Sens. at 90 °F
WH024
62
23,600
17,300
23,000
17,000
22,300
16,600
21,700
16,300
21,100
15,900
20,500
15,600
WH024
67
25,700
17,500
25,000
17,200
24,300
16,900
23,600
16,500
22,900
16,200
22,200
15,800
WH030
62
29,200
21,400
28,400
21,000
27,600
20,600
26,900
20,100
26,100
19,700
25,300
19,300
WH030
67
31,700
21,600
30,900
21,300
30,000
20,900
29,200
20,400
28,400
20,000
27,500
19,600
WH036
62
35,600
25,900
34,700
25,400
33,700
24,900
32,800
24,400
31,800
23,900
30,900
23,400
WH036
67
38,700
26,200
37,700
25,700
36,600
25,200
35,600
24,700
34,600
24,200
33,500
23,700
WH042
62
40,500
29,600
39,400
29,100
38,300
28,500
37,300
27,900
36,200
27,400
35,100
26,700
WH042
67
44,000
30,000
42,800
29,500
41,700
28,900
40,500
28,400
39,300
27,800
38,200
27,200
WH048
62
47,000
34,400
45,700
33,800
44,500
33,100
43,200
32,400
42,000
31,700
40,700
31,000
WH048
67
51,100
34,600
49,700
34,000
48,400
33,300
47,000
32,700
45,600
32,000
44,300
31,300
WH060
62
56,500
41,600
55,000
40,900
53,500
40,100
52,000
39,200
50,500
38,400
49,000
37,600
WH060
67
61,400
41,900
59,800
41,100
58,100
40,300
56,500
39,600
54,900
38,700
53,200
37,900
Section 5. ERV effectiveness (option R)
Section 3. Heater kits
Kit
kW at 240 V
kW at 208 V
200
0.72
0.65
0.68
0.75
05
5
17,065
3.75
12,800
250
0.70
0.62
0.65
0.74
10
10
34,130
7.5
25,600
300
0.68
0.60
0.63
0.72
15
15
51,195
11.25
38,395
350
0.66
0.58
0.61
0.71
400
0.64
0.56
0.59
0.69
Section 2. Model number codes and section 1 option weights
450
0.62
0.54
0.57
0.67
Position
Meaning
Code
Added lb
Voltage
208/230-1-60
A
Ventilation
Damper
D
55
Ventilation
ERV
R
110
Finish
Beige
1
Finish
White
2
Finish
Gray
3
Finish
Bronze
4
Coils
Standard
S
Coils
Coated
C
Nominal 
tons
Heating at 
47 °F
Base weight 
lb
Max 
outdoor air 
cfm
Entering 
WB °F
Total at 80 
°F
Sens. at 80 
°F
Total at 85 
°F
Sens. at 85 
°F
Total at 90 
°F
Total at 95 
°F
Sens. at 95 
°F
Total at 100 
°F
Sens. at 100 
°F
Total at 105 
°F
Sens. at 105 
°F
Outdoor air 
cfm
Sensible 
summer
Latent 
summer
Total 
summer
Sensible 
winter
Btuh at 240 
V
Btuh at 208 
V
```

## 26-031\_Heat-Load-Calc.xlsx

[Open the file](output/26-031_Heat-Load-Calc.xlsx) · Excel workbook, 79 KB

**Sheet: Summary**

| HEAT LOSS AND HEAT GAIN CALCULATION |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tamiami Modular Buildings, Inc.  \|  Design Standard DS-07 Rev 6 |   |   |   |   |   |   |   |
| Job data |   |   |   |   |   |   |   |
| Job | 26-031, Field Office &amp; Training Building, 36'-0" x 60'-0", (3) 12' x 60' modules, 2,160 sq ft, Business (B) |   |   |   |   |   |   |
| Customer | Redland Tropical Growers Cooperative |   |   |   |   |   |   |
| Site | SW 248th Street, Homestead, FL (Miami-Dade, HVHZ). Front faces west. |   |   |   |   |   |   |
| Drawings | A-1 and A-2 Rev B, 02/27/2026, customer approved 03/04/2026 |   |   |   |   |   |   |
| Other sources | Order Data Sheet rev. 03/06/2026; T. Morales equipment email 03/05/2026; DS-07 Rev 6; Cayo WH-TD-25 (September 2025) |   |   |   |   |   |   |
| Engineer of record | Albert Graham, P.E. |   |   |   |   |   |   |
| Electrical service | 120/240 V, 1 phase, 3 wire, 400 A |   |   |   |   |   |   |
| Design conditions (DS-07 Table 1) and U-values |   |   |   |   |   |   |   |
|   | Outdoor DB | Outdoor WB | Indoor DB | Indoor WB | Difference, DB | Difference, gr/lb |   |
| Summer | 92 | 78 | 75 | 62.5 | 17 | 57 |   |
| Winter | 48 | - | 70 | - | 22 | - |   |
|   | Wall W-1 | Roof R-1 | Floor F-1 | Window A | Window B | Storefront SF1 | Door D1 |
| U, Btuh/sf-°F | 0.059 | 0.025 | 0.052 | 0.5 | 0.46 | 0.6 | 0.37 |
| Results |   |   |   |   |   |   |   |
| Unit | Sensible, Btuh | Latent, Btuh | Total cooling, Btuh | Heat loss, Btuh | Peak hour | Outdoor air, cfm | Supply, cfm |
| WM-1 (rooms 101-108) | 30600 | 12000 | 42700 | 12100 | 16 | 205 | 1600 |
| WM-2 (rooms 109-111) | 23400 | 8300 | 31700 | 7000 | 16 | 285 | 1200 |
| Unit | Full model number |   | Total at design | Sensible at design | Margin, total | Margin, sensible | Heater, kW |
| WM-1 | WH048-A-05-D-3-C |   | 45900 | 32900 | 0.0756 | 0.0755 | 5 |
| WM-2 | WH036-A-05-R-3-C |   | 34400 | 24800 | 0.0852 | 0.0589 | 5 |
| Checks |   |   |   |   |   |   |   |
| Room areas = 2,160 sq ft |   | OK | Wall lengths N, S, E, W |   | OK | Openings = A-1 schedule | OK |
| Occupants and fixtures |   | OK | Room cfm = unit cfm |   | OK | Damper air &gt;= exhaust | OK |
| Signatures |   |   |   |   |   |   |   |
| Prepared by / date |   |   |   |   |   |   |   |
| Reviewed and sealed, Albert Graham, P.E. / date |   |   |   |   |   |   |   |
| Basis and judgment calls |   |   |   |   |   |   |   |
| 1.  Every calculated cell is a live formula. Blue figures are inputs copied from the drawings, the Order Data Sheet, the Morales email, DS-07 or Cayo WH-TD-25. Black figures are calculated. Changing a blue area, count, U-value or condition carries through to the loads, selection, airflow and model … |   |   |   |   |   |   |   |
| 2.  Orientation: the front wall faces west, so A-1 plan bottom = west, left = north, top = east, right = south. No canopy or overhang, and no credit for the customer's blinds. |   |   |   |   |   |   |   |
| 3.  Roof: the R-38 batt is 10 1/4" in an 11 1/4" rafter space. DS-07 Table 2 has no R-value for the 1" left over, so none is counted. |   |   |   |   |   |   |   |
| 4.  Summer infiltration: none. WM-1 brings in more air through its damper than the two toilet fans remove. The WM-2 ERV is balanced and is not counted. |   |   |   |   |   |   |   |
| 5.  Toilet rooms 106 and 107: no outdoor air rate, 70 cfm exhaust each. They are interior rooms, so no winter infiltration. |   |   |   |   |   |   |   |
| 6.  ERV effectiveness for WM-2 is read from the 300 cfm row, the next higher row than 285 cfm, as WH-TD-25 section 5 directs. |   |   |   |   |   |   |   |
| 7.  Loads are carried unrounded and shown to the nearest 100 Btuh at the zone totals. No safety factor is added. |   |   |   |   |   |   |   |
| For the reviewer |   |   |   |   |   |   |   |
| 1.  WM-2 clearance. Cayo asks for 20 in. clear on the control side. Scaled from the A-1 DXF, the WM-2 cabinet is 15 in. from the Training Room exterior door opening (D1) on its west side; the east side has 63 in. to the nearest opening. WH-TD-25 does not say which side the controls are on. Confirm … |   |   |   |   |   |   |   |
| 2.  IT / Elec 110. The network cabinet gives off about 2,050 Btuh around the clock, but the room shares WM-2 and its one programmable thermostat with rooms 109 and 111. DS-07 sizes the unit but does not cover nights and Sundays. Decide whether WM-2 holds its cooling setpoint when the building is … |   |   |   |   |   |   |   |
| Contents, in the order of DS-07 section 10 |   |   |   |   |   |   |   |
| Job data, design conditions, U-values |   |   | Summary, U-Values |   |   |   |   |
| Take-off by room |   |   | Take-Off, Internal Loads |   |   |   |   |
| Heat gain with peak hours; heat loss |   |   | Room Gain, Gain Summary, Heat Loss |   |   |   |   |
| Zone block loads, outdoor air, totals |   |   | Outdoor Air, Zone Loads |   |   |   |   |
| Unit selection, with next size down |   |   | Unit Selection |   |   |   |   |
| Room airflow and outdoor air |   |   | Room Airflow |   |   |   |   |
| Equipment schedule for the M sheet |   |   | Equipment Schedule |   |   |   |   |
| Source data |   |   | DS-07 Tables, Cayo Data |   |   |   |   |

**Sheet: U-Values**

| U-VALUE BUILD-UPS |   |   |   |   |
|---|---|---|---|---|
| DS-07 section 4, parallel-path method. Layers from A-2 Rev B, R-values and framing factors from DS-07 Table 2. |   |   |   |   |
| W-1  Exterior wall, all elevations |   |   |   |   |
| Layer | R, cavity path | R, framing path | Data | Remarks |
| Outside air film | 0.17 | 0.17 | Table 2 |   |
| 5/16" fiber cement panel siding | 0.15 | 0.15 | Table 2 | Weather barrier not counted |
| 5/8" plywood sheathing | 0.77 | 0.77 | Table 2 |   |
| 2x6 SPF studs @ 16" o.c. / R-21 batt | 21 | 6.875 | Marked R / depth x 1.25 | Full cavity, 5.5 in. |
| 5/8" gypsum board | 0.56 | 0.56 | Table 2 |   |
| Inside film | 0.68 | 0.68 | Table 2 |   |
| Total R | 23.33 | 9.205 |   |   |
| Framing factor, FF | 0.25 |   | Table 2 | Walls 16" o.c. |
| U = (1 - FF) / R cavity + FF / R framing | 0.0593 |   |   |   |
| U wall | 0.059 |   |   |   |
| R-1  Roof |   |   |   |   |
| Layer | R, cavity path | R, framing path | Data | Remarks |
| Outside air film | 0.17 | 0.17 | Table 2 | TPO not counted |
| 1/2" HD polyiso cover board | 2.5 | 2.5 | Table 2 |   |
| 3/4" plywood deck | 0.93 | 0.93 | Table 2 |   |
| 2x12 SPF rafters @ 24" o.c. / R-38 batt | 38 | 14.0625 | Marked R / depth x 1.25 | 10 1/4" batt in 11 1/4"; air space not counted |
| 5/8" gypsum board | 0.56 | 0.56 | Table 2 | Lay-in ceiling not counted |
| Inside film | 0.61 | 0.61 | Table 2 |   |
| Total R | 42.77 | 18.8325 |   |   |
| Framing factor, FF | 0.07 |   | Table 2 | Rafters 24" o.c. |
| U = (1 - FF) / R cavity + FF / R framing | 0.0255 |   |   |   |
| U roof | 0.025 |   |   |   |
| F-1  Floor over vented crawl space |   |   |   |   |
| Layer | R, cavity path | R, framing path | Data | Remarks |
| Inside film | 0.92 | 0.92 | Table 2 |   |
| 1/8" LVT | 0.05 | 0.05 | Table 2 | LVT throughout |
| 3/4" plywood deck | 0.93 | 0.93 | Table 2 |   |
| 2x8 SPF joists @ 16" o.c. / R-19 batt | 19 | 9.0625 | Marked R / depth x 1.25 |   |
| Underside film | 0.17 | 0.17 | Table 2 | Bottom board not counted |
| Total R | 21.07 | 11.1325 |   |   |
| Framing factor, FF | 0.1 |   | Table 2 | Floor joists 16" o.c. |
| U = (1 - FF) / R cavity + FF / R framing | 0.0517 |   |   |   |
| U floor | 0.052 |   |   |   |

**Sheet: Take-Off**

| TAKE-OFF BY ROOM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 3. Outside face of exterior walls, centerline of partitions. Source: A-1 and A-2 Rev B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening schedule (A-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark | Description | W, ft | H, ft | Area, sf | U | SHGC | Qty A-1 | Qty taken off | Check |   |   |   |   |   |
| A | Horizontal slider | 4 | 4 | 16 | 0.5 | 0.21 | 8 | 8 | OK |   | Wall height, ft |   | 9.5 |   |
| B | Fixed window | 5 | 4 | 20 | 0.46 | 0.23 | 5 | 5 | OK |   | Finished floor to underside of rafters, A-2 |   |   |   |
| SF1 | Storefront, glass door | 8 | 7 | 56 | 0.6 | 0.22 | 1 | 1 | OK |   |   |   |   |   |
| D1 | Insulated steel door | 3 | 7 | 21 | 0.37 | - | 3 | 3 | OK |   |   |   |   |   |
| Exterior walls |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Face is the compass direction the wall looks toward. The front of the building faces west; north is to the left on A-1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Face | Length, ft | Height, ft | Gross wall, sf | Qty A | Qty B | Qty SF1 | Qty D1 | Glass, sf | Glass U x A | Door, sf | Net wall, sf | Unit |
| 101 | Reception / Waiting | W | 14 | 9.5 | 133 | 0 | 0 | 1 | 0 | 56 | 33.6 | 0 | 77 | WM-1 |
| 102 | Manager | N | 12 | 9.5 | 114 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 98 | WM-1 |
| 102 | Manager | W | 12 | 9.5 | 114 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 98 | WM-1 |
| 103 | Office | W | 10 | 9.5 | 95 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 79 | WM-1 |
| 104 | Open Office | N | 19 | 9.5 | 180.5 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 164.5 | WM-1 |
| 104 | Open Office | E | 22 | 9.5 | 209 | 2 | 0 | 0 | 0 | 32 | 16 | 0 | 177 | WM-1 |
| 105 | Corridor | N | 5 | 9.5 | 47.5 | 0 | 0 | 0 | 1 | 0 | 0 | 21 | 26.5 | WM-1 |
| 108 | Break Room | E | 14 | 9.5 | 133 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 117 | WM-1 |
| 109 | Training Room | W | 24 | 9.5 | 228 | 0 | 3 | 0 | 0 | 60 | 27.6 | 0 | 168 | WM-2 |
| 109 | Training Room | S | 24 | 9.5 | 228 | 0 | 2 | 0 | 1 | 40 | 18.4 | 21 | 167 | WM-2 |
| 110 | IT / Elec | E | 8 | 9.5 | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | WM-2 |
| 111 | Field Supervisors | E | 16 | 9.5 | 152 | 0 | 0 | 0 | 1 | 0 | 0 | 21 | 131 | WM-2 |
| 111 | Field Supervisors | S | 12 | 9.5 | 114 | 1 | 0 | 0 | 0 | 16 | 8 | 0 | 98 | WM-2 |
| Total |   |   | 192 |   | 1824 | 8 | 5 | 1 | 3 | 284 | 143.6 | 63 | 1477 |   |
| Wall-mount unit openings are not deducted (DS-07 section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rooms: floor, roof and volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Unit | Dim 1, ft | Dim 2, ft | Area, sf | Volume, cf | Exterior wall? |   | Take-off checks |   |   |   |   |   |
| 101 | Reception / Waiting | WM-1 | 14 | 12 | 168 | 1596 | Yes |   | Item |   |   | Taken off | Drawing | Check |
| 102 | Manager | WM-1 | 12 | 12 | 144 | 1368 | Yes |   | Gross area, sf |   |   | 2160 | 2160 | OK |
| 103 | Office | WM-1 | 10 | 12 | 120 | 1140 | Yes |   | North wall, ft |   |   | 36 | 36 | OK |
| 104 | Open Office | WM-1 | 22 | 19 | 418 | 3971 | Yes |   | South wall, ft |   |   | 36 | 36 | OK |
| 105 | Corridor | WM-1 | 36 | 5 | 180 | 1710 | Yes |   | East wall, ft |   |   | 60 | 60 | OK |
| 106 | Women | WM-1 | 7 | 9 | 63 | 598.5 | No |   | West wall, ft |   |   | 60 | 60 | OK |
| 107 | Men | WM-1 | 7 | 9 | 63 | 598.5 | No |   | WM-1 area, sf |   |   | 1296 | - | - |
| 108 | Break Room | WM-1 | 14 | 10 | 140 | 1330 | Yes |   | WM-2 area, sf |   |   | 864 | - | - |
| 109 | Training Room | WM-2 | 24 | 24 | 576 | 5472 | Yes |   |   |   |   |   |   |   |
| 110 | IT / Elec | WM-2 | 8 | 12 | 96 | 912 | Yes |   |   |   |   |   |   |   |
| 111 | Field Supervisors | WM-2 | 16 | 12 | 192 | 1824 | Yes |   |   |   |   |   |   |   |
| Total |   |   |   |   | 2160 | 20520 |   |   |   |   |   |   |   |   |

**Sheet: Internal Loads**

| PEOPLE, LIGHTS AND EQUIPMENT BY ROOM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 5 and Table 5. No diversity. Occupants and fixtures: Order Data Sheet, Rooms tab. Equipment: T. Morales email, 03/05/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Unit | People | 2x4 LED fixtures | Lights, W | PCs | Copier | Proj. | Network cabinet | Refrig. | Micro | Coffee maker | Equip. W | Equip. sensible Btuh | Equip. latent Btuh |
| 101 | Reception / Waiting | WM-1 | 5 | 4 | 152 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 135 | 460.35 | 0 |
| 102 | Manager | WM-1 | 1 | 4 | 152 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 135 | 460.35 | 0 |
| 103 | Office | WM-1 | 1 | 2 | 76 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 135 | 460.35 | 0 |
| 104 | Open Office | WM-1 | 7 | 8 | 304 | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 1395 | 4756.95 | 0 |
| 105 | Corridor | WM-1 | 0 | 4 | 152 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 106 | Women | WM-1 | 0 | 1 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 107 | Men | WM-1 | 0 | 1 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 108 | Break Room | WM-1 | 4 | 3 | 114 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 2100 | 500 |
| 109 | Training Room | WM-2 | 21 | 12 | 456 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 485 | 1653.85 | 0 |
| 110 | IT / Elec | WM-2 | 0 | 1 | 38 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 600 | 2046 | 0 |
| 111 | Field Supervisors | WM-2 | 3 | 4 | 152 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 405 | 1381.05 | 0 |
| Total |   |   | 42 | 44 | 1672 | 14 | 1 | 1 | 1 | 1 | 1 | 1 | 3290 | 13318.9 | 500 |
| Order Data Sheet total |   |   | 42 | 44 |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | OK | OK |   |   |   |   |   |   |   |   |   |   |   |
| Watts per fixture (Order Data Sheet) |   |   |   |   | 38 |   |   |   |   |   |   |   |   |   |   |
| Training Room: 20 trainees plus instructor = 21 (Order Data Sheet and Morales email agree). Network cabinet: 600 W measured average, around the clock. Corridor and restrooms have no equipment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Room Gain**

| ROOM HEAT GAIN BY HOUR, Btuh |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 5. Solar time. Shaded cell = peak hour for the room. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Component | Detail | Face | Area / count | Factor | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| 101  RECEPTION / WAITING   (WM-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 101 | Wall | W-1 net wall | W | 77 | 0.059 | 31.801 | 36.344 | 45.43 | 54.516 | 63.602 | 77.231 | 90.86 | 118.118 | 145.376 | 177.177 |
| 101 | Glass conduction | 1 x SF1, U | W | 56 | 0.6 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 | 571.2 |
| 101 | Glass solar | 1 x SF1, SHGC | W | 56 | 0.22 | 209.44 | 271.04 | 344.96 | 406.56 | 455.84 | 702.24 | 1281.28 | 1848 | 2143.68 | 2094.4 |
| 101 | Roof | R-1 | Roof | 168 | 0.025 | 8.4 | 21 | 42 | 71.4 | 100.8 | 130.2 | 155.4 | 172.2 | 180.6 | 176.4 |
| 101 | Floor | F-1, crawl space | - | 168 | 0.052 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 | 104.832 |
| 101 | People | Sensible | - | 5 | 250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 | 1250 |
| 101 | Lights | Installed W x 3.41 | - | 152 | 3.41 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 |
| 101 | Equipment | From Internal Loads | - |   |   | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 |
| 101 | Duct gain | 5% of lines above | - |   | 0.05 | 157.717 | 161.654 | 166.855 | 171.859 | 176.247 | 190.719 | 221.612 | 252.151 | 268.718 | 267.634 |
| 101 | ROOM SENSIBLE |   |   |   |   | 3312.06 | 3394.74 | 3503.95 | 3609.04 | 3701.19 | 4005.09 | 4653.85 | 5295.17 | 5643.08 | 5620.31 |
| 102  MANAGER   (WM-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 102 | Wall | W-1 net wall | N | 98 | 0.059 | 52.038 | 63.602 | 75.166 | 86.73 | 98.294 | 109.858 | 121.422 | 127.204 | 132.986 | 138.768 |
| 102 | Wall | W-1 net wall | W | 98 | 0.059 | 40.474 | 46.256 | 57.82 | 69.384 | 80.948 | 98.294 | 115.64 | 150.332 | 185.024 | 225.498 |
| 102 | Glass conduction | 1 x A, U | N | 16 | 0.5 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 |
| 102 | Glass solar | 1 x A, SHGC | N | 16 | 0.21 | 84 | 94.08 | 107.52 | 120.96 | 127.68 | 134.4 | 131.04 | 124.32 | 120.96 | 120.96 |
| 102 | Glass conduction | 1 x A, U | W | 16 | 0.5 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 |
| 102 | Glass solar | 1 x A, SHGC | W | 16 | 0.21 | 57.12 | 73.92 | 94.08 | 110.88 | 124.32 | 191.52 | 349.44 | 504 | 584.64 | 571.2 |
| 102 | Roof | R-1 | Roof | 144 | 0.025 | 7.2 | 18 | 36 | 61.2 | 86.4 | 111.6 | 133.2 | 147.6 | 154.8 | 151.2 |
| 102 | Floor | F-1, crawl space | - | 144 | 0.052 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 | 89.856 |
| 102 | People | Sensible | - | 1 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 |
| 102 | Lights | Installed W x 3.41 | - | 152 | 3.41 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 |
| 102 | Equipment | From Internal Loads | - |   |   | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 |
| 102 | Duct gain | 5% of lines above | - |   | 0.05 | 91.5679 | 94.3192 | 98.0556 | 101.984 | 105.408 | 111.81 | 122.063 | 132.199 | 138.447 | 139.908 |
| 102 | ROOM SENSIBLE |   |   |   |   | 1922.93 | 1980.7 | 2059.17 | 2141.66 | 2213.58 | 2348.01 | 2563.33 | 2776.18 | 2907.38 | 2938.06 |
| 103  OFFICE   (WM-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 103 | Wall | W-1 net wall | W | 79 | 0.059 | 32.627 | 37.288 | 46.61 | 55.932 | 65.254 | 79.237 | 93.22 | 121.186 | 149.152 | 181.779 |
| 103 | Glass conduction | 1 x A, U | W | 16 | 0.5 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 |
| 103 | Glass solar | 1 x A, SHGC | W | 16 | 0.21 | 57.12 | 73.92 | 94.08 | 110.88 | 124.32 | 191.52 | 349.44 | 504 | 584.64 | 571.2 |
| 103 | Roof | R-1 | Roof | 120 | 0.025 | 6 | 15 | 30 | 51 | 72 | 93 | 111 | 123 | 129 | 126 |
| 103 | Floor | F-1, crawl space | - | 120 | 0.052 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 | 74.88 |
| 103 | People | Sensible | - | 1 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 |
| 103 | Lights | Installed W x 3.41 | - | 76 | 3.41 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 | 259.16 |
| 103 | Equipment | From Internal Loads | - |   |   | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 | 460.35 |
| 103 | Duct gain | 5% of lines above | - |   | 0.05 | 63.8068 | 65.3299 | 67.554 | 69.9101 | 72.0982 | 77.2074 | 86.7025 | 96.4288 | 102.159 | 102.969 |
| 103 | ROOM SENSIBLE |   |   |   |   | 1339.94 | 1371.93 | 1418.63 | 1468.11 | 1514.06 | 1621.35 | 1820.75 | 2025 | 2145.34 | 2162.34 |
| 104  OPEN OFFICE   (WM-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 104 | Wall | W-1 net wall | N | 164.5 | 0.059 | 87.3495 | 106.76 | 126.171 | 145.583 | 164.994 | 184.405 | 203.815 | 213.521 | 223.226 | 232.932 |
| 104 | Wall | W-1 net wall | E | 177 | 0.059 | 135.759 | 219.303 | 302.847 | 355.062 | 396.834 | 396.834 | 375.948 | 344.619 | 323.733 | 302.847 |
| 104 | Glass conduction | 1 x A, U | N | 16 | 0.5 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 | 136 |
| 104 | Glass solar | 1 x A, SHGC | N | 16 | 0.21 | 84 | 94.08 | 107.52 | 120.96 | 127.68 | 134.4 | 131.04 | 124.32 | 120.96 | 120.96 |
| 104 | Glass conduction | 2 x A, U | E | 32 | 0.5 | 272 | 272 | 272 | 272 | 272 | 272 | 272 | 272 | 272 | 272 |
| 104 | Glass solar | 2 x A, SHGC | E | 32 | 0.21 | 1041.6 | 1108.8 | 981.12 | 705.6 | 497.28 | 409.92 | 362.88 | 322.56 | 275.52 | 228.48 |
| 104 | Roof | R-1 | Roof | 418 | 0.025 | 20.9 | 52.25 | 104.5 | 177.65 | 250.8 | 323.95 | 386.65 | 428.45 | 449.35 | 438.9 |
| 104 | Floor | F-1, crawl space | - | 418 | 0.052 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 | 260.832 |
| 104 | People | Sensible | - | 7 | 250 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 |
| 104 | Lights | Installed W x 3.41 | - | 304 | 3.41 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 | 1036.64 |
| 104 | Equipment | From Internal Loads | - |   |   | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 | 4756.95 |
| 104 | Duct gain | 5% of lines above | - |   | 0.05 | 479.101 | 489.681 | 491.729 | 485.864 | 482.5 | 483.096 | 483.638 | 482.295 | 480.261 | 476.827 |
| 104 | ROOM SENSIBLE |   |   |   |   | 10061.1 | 10283.3 | 10326.3 | 10203.1 | 10132.5 | 10145 | 10156.4 | 10128.2 | 10085.5 | 10013.4 |
| 105  CORRIDOR   (WM-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 105 | Wall | W-1 net wall | N | 26.5 | 0.059 | 14.0715 | 17.1985 | 20.3255 | 23.4525 | 26.5795 | 29.7065 | 32.8335 | 34.397 | 35.9605 | 37.524 |
| 105 | Door | 1 x D1 | N | 21 | 0.37 | 69.93 | 85.47 | 101.01 | 116.55 | 132.09 | 147.63 | 163.17 | 170.94 | 178.71 | 186.48 |
| 105 | Roof | R-1 | Roof | 180 | 0.025 | 9 | 22.5 | 45 | 76.5 | 108 | 139.5 | 166.5 | 184.5 | 193.5 | 189 |
| 105 | Floor | F-1, crawl space | - | 180 | 0.052 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 | 112.32 |
| 105 | Lights | Installed W x 3.41 | - | 152 | 3.41 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 | 518.32 |
| 105 | Duct gain | 5% of lines above | - |   | 0.05 | 36.1821 | 37.7904 | 39.8488 | 42.3571 | 44.8655 | 47.3738 | 49.6572 | 51.0239 | 51.9405 | 52.1822 |

… (60 more rows and more columns in the original file)

**Sheet: Gain Summary**

| ROOM HEAT GAIN AT PEAK HOUR, Btuh |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 10. Each room at its own peak hour; used for airflow only. Zone loads use the block load on the Zone Loads sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Unit | Peak hour | Wall | Door | Glass cond. | Glass solar | Roof | Floor | People | Lights | Equip. | Duct gain | Peak sensible | Latent |
| 101 | Reception / Waiting | WM-1 | 16 | 145.376 | 0 | 571.2 | 2143.68 | 180.6 | 104.832 | 1250 | 518.32 | 460.35 | 268.718 | 5643.08 | 1000 |
| 102 | Manager | WM-1 | 17 | 364.266 | 0 | 272 | 692.16 | 151.2 | 89.856 | 250 | 518.32 | 460.35 | 139.908 | 2938.06 | 200 |
| 103 | Office | WM-1 | 17 | 181.779 | 0 | 136 | 571.2 | 126 | 74.88 | 250 | 259.16 | 460.35 | 102.969 | 2162.34 | 200 |
| 104 | Open Office | WM-1 | 10 | 429.019 | 0 | 408 | 1088.64 | 104.5 | 260.832 | 1750 | 1036.64 | 4756.95 | 491.729 | 10326.3 | 1400 |
| 105 | Corridor | WM-1 | 18 | 39.0875 | 194.25 | 0 | 0 | 180 | 112.32 | 0 | 518.32 | 0 | 52.1989 | 1096.18 | 0 |
| 106 | Women | WM-1 | 16 | 0 | 0 | 0 | 0 | 67.725 | 39.312 | 0 | 129.58 | 0 | 11.8308 | 248.448 | 0 |
| 107 | Men | WM-1 | 16 | 0 | 0 | 0 | 0 | 67.725 | 39.312 | 0 | 129.58 | 0 | 11.8308 | 248.448 | 0 |
| 108 | Break Room | WM-1 | 10 | 200.187 | 0 | 136 | 490.56 | 35 | 87.36 | 1000 | 388.74 | 2100 | 221.892 | 4659.74 | 1300 |
| 109 | Training Room | WM-2 | 16 | 721.157 | 318.57 | 782 | 3008.4 | 619.2 | 359.424 | 5145 | 1554.96 | 1653.85 | 708.128 | 14870.7 | 3255 |
| 110 | IT / Elec | WM-2 | 14 | 161.424 | 0 | 0 | 0 | 88.8 | 59.904 | 0 | 129.58 | 2046 | 124.285 | 2609.99 | 0 |
| 111 | Field Supervisors | WM-2 | 13 | 467.162 | 295.26 | 136 | 389.76 | 148.8 | 119.808 | 750 | 518.32 | 1381.05 | 210.308 | 4416.47 | 600 |
| WM-1 sum of room peaks |   |   |   |   |   |   |   |   |   |   |   |   |   | 27322.6 | 4100 |
| WM-2 sum of room peaks |   |   |   |   |   |   |   |   |   |   |   |   |   | 21897.2 | 3855 |
| Latent = people x latent per person (Table 5), plus 500 Btuh for the two-burner coffee maker in the Break Room. Peak hour is solar time. The sum of room peaks is not the zone load; see Zone Loads for the block load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Heat Loss**

| ROOM HEAT LOSS, Btuh |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 sections 6 and 7. 22 °F difference. No credit for people, lights or equipment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Net wall, sf | Wall | Door, sf | Door | Glass U x A | Glass | Roof | Floor | Volume, cf | Infil. cfm | Infil. | Subtotal | Duct 5% | Room heat loss |
| 101 | Reception / Waiting | 77 | 99.946 | 0 | 0 | 33.6 | 739.2 | 92.4 | 192.192 | 1596 | 7.98 | 193.116 | 1316.85 | 65.8427 | 1382.7 |
| 102 | Manager | 196 | 254.408 | 0 | 0 | 16 | 352 | 79.2 | 164.736 | 1368 | 6.84 | 165.528 | 1015.87 | 50.7936 | 1066.67 |
| 103 | Office | 79 | 102.542 | 0 | 0 | 8 | 176 | 66 | 137.28 | 1140 | 5.7 | 137.94 | 619.762 | 30.9881 | 650.75 |
| 104 | Open Office | 341.5 | 443.267 | 0 | 0 | 24 | 528 | 229.9 | 478.192 | 3971 | 19.855 | 480.491 | 2159.85 | 107.993 | 2267.84 |
| 105 | Corridor | 26.5 | 34.397 | 21 | 170.94 | 0 | 0 | 99 | 205.92 | 1710 | 8.55 | 206.91 | 717.167 | 35.8584 | 753.025 |
| 106 | Women | 0 | 0 | 0 | 0 | 0 | 0 | 34.65 | 72.072 | 598.5 | 0 | 0 | 106.722 | 5.3361 | 112.058 |
| 107 | Men | 0 | 0 | 0 | 0 | 0 | 0 | 34.65 | 72.072 | 598.5 | 0 | 0 | 106.722 | 5.3361 | 112.058 |
| 108 | Break Room | 117 | 151.866 | 0 | 0 | 8 | 176 | 77 | 160.16 | 1330 | 6.65 | 160.93 | 725.956 | 36.2978 | 762.254 |
| 109 | Training Room | 335 | 434.83 | 21 | 170.94 | 46 | 1012 | 316.8 | 658.944 | 5472 | 27.36 | 662.112 | 3255.63 | 162.781 | 3418.41 |
| 110 | IT / Elec | 76 | 98.648 | 0 | 0 | 0 | 0 | 52.8 | 109.824 | 912 | 4.56 | 110.352 | 371.624 | 18.5812 | 390.205 |
| 111 | Field Supervisors | 229 | 297.242 | 21 | 170.94 | 8 | 176 | 105.6 | 219.648 | 1824 | 9.12 | 220.704 | 1190.13 | 59.5067 | 1249.64 |
| WM-1 | Rooms 101-108 | 837 | 1086.43 | 21 | 170.94 | 89.6 | 1971.2 | 712.8 | 1482.62 | 12312 | 55.575 | 1344.91 | 6768.9 | 338.445 | 7107.35 |
| WM-2 | Rooms 109-111 | 640 | 830.72 | 42 | 341.88 | 54 | 1188 | 475.2 | 988.416 | 8208 | 41.04 | 993.168 | 4817.38 | 240.869 | 5058.25 |
| Infiltration = 0.30 air changes per hour in rooms with an exterior wall; Women 106 and Men 107 are interior rooms. Outdoor air is added at the unit on the Zone Loads sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Outdoor Air**

| OUTDOOR AIR, VENTILATION OPTION AND INFILTRATION |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DS-07 section 6, Table 6 and section 8. ERV effectiveness from Cayo WH-TD-25 section 5. |   |   |   |   |   |   |   |   |
| Room | Space type | Unit | People | cfm/ person | Area, sf | cfm/sq ft | Breathing zone cfm | Room outdoor air cfm (/ 0.8) |
| 101  Reception / Waiting | Reception | WM-1 | 5 | 5 | 168 | 0.06 | 35.08 | 43.85 |
| 102  Manager | Office | WM-1 | 1 | 5 | 144 | 0.06 | 13.64 | 17.05 |
| 103  Office | Office | WM-1 | 1 | 5 | 120 | 0.06 | 12.2 | 15.25 |
| 104  Open Office | Office | WM-1 | 7 | 5 | 418 | 0.06 | 60.08 | 75.1 |
| 105  Corridor | Corridor | WM-1 | 0 | 0 | 180 | 0.06 | 10.8 | 13.5 |
| 106  Women | Toilet room | WM-1 | 0 | 0 | 63 | 0 | 0 | 0 |
| 107  Men | Toilet room | WM-1 | 0 | 0 | 63 | 0 | 0 | 0 |
| 108  Break Room | Break room | WM-1 | 4 | 5 | 140 | 0.06 | 28.4 | 35.5 |
| 109  Training Room | Training room | WM-2 | 21 | 7.5 | 576 | 0.06 | 192.06 | 240.075 |
| 110  IT / Elec | IT / electrical | WM-2 | 0 | 0 | 96 | 0.06 | 5.76 | 7.2 |
| 111  Field Supervisors | Office | WM-2 | 3 | 5 | 192 | 0.06 | 26.52 | 33.15 |
| Zone outdoor air and ventilation option |   |   |   |   |   |   |   |   |
| Item | Basis | WM-1 | WM-2 |   |   |   |   |   |
| Sum of rooms, cfm | Section 6 | 200.25 | 280.425 |   |   |   |   |   |
| Zone outdoor air setting, cfm | Up to next 5 cfm | 205 | 285 |   |   |   |   |   |
| Training, classroom or assembly room? | Section 8 | No | Yes |   |   |   |   |   |
| Ventilation option code | R = ERV, D = damper | D | R |   |   |   |   |   |
| ERV effectiveness, sensible summer | Cayo sec. 5, next higher row | 0 | 0.68 |   |   |   |   |   |
| ERV effectiveness, latent summer | Cayo sec. 5, next higher row | 0 | 0.6 |   |   |   |   |   |
| ERV effectiveness, total summer | Cayo sec. 5, next higher row | 0 | 0.63 |   |   |   |   |   |
| ERV effectiveness, sensible winter | Cayo sec. 5, next higher row | 0 | 0.72 |   |   |   |   |   |
| Outdoor air sensible, Btuh | 1.1 x cfm x 17 x (1 - eff.) | 3833.5 | 1705.44 |   |   |   |   |   |
| Outdoor air latent, Btuh | 0.68 x cfm x 57 x (1 - eff.) | 7945.8 | 4418.64 |   |   |   |   |   |
| Outdoor air winter, Btuh | 1.1 x cfm x 22 x (1 - eff.) | 4961 | 1931.16 |   |   |   |   |   |
| Summer infiltration check |   |   |   |   |   |   |   |   |
| Building toilet exhaust, cfm | 70 cfm each toilet room | 140 |   |   |   |   |   |   |
| Outdoor air through ventilator dampers, cfm | Option D units only | 205 |   |   |   |   |   |   |
| Summer infiltration | None if dampers &gt;= exhaust | None |   |   |   |   |   |   |

**Sheet: Zone Loads**

| ZONE BLOCK LOADS AND ZONE TOTALS, Btuh |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 8. Room sensible gains added hour by hour; outdoor air added at the unit with no duct factor. |   |   |   |   |   |   |   |   |   |   |   |   |
| Room | Solar hour | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| 101 | Reception / Waiting | 3312.06 | 3394.74 | 3503.95 | 3609.04 | 3701.19 | 4005.09 | 4653.85 | 5295.17 | 5643.08 | 5620.31 | 5053.22 |
| 102 | Manager | 1922.93 | 1980.7 | 2059.17 | 2141.66 | 2213.58 | 2348.01 | 2563.33 | 2776.18 | 2907.38 | 2938.06 | 2794.05 |
| 103 | Office | 1339.94 | 1371.93 | 1418.63 | 1468.11 | 1514.06 | 1621.35 | 1820.75 | 2025 | 2145.34 | 2162.34 | 2021.75 |
| 104 | Open Office | 10061.1 | 10283.3 | 10326.3 | 10203.1 | 10132.5 | 10145 | 10156.4 | 10128.2 | 10085.5 | 10013.4 | 9920.09 |
| 105 | Corridor | 759.824 | 793.599 | 836.824 | 889.5 | 942.175 | 994.85 | 1042.8 | 1071.5 | 1090.75 | 1095.83 | 1096.18 |
| 106 | Women | 180.644 | 185.605 | 193.874 | 205.45 | 217.027 | 228.603 | 238.525 | 245.14 | 248.448 | 246.794 | 243.487 |
| 107 | Men | 180.644 | 185.605 | 193.874 | 205.45 | 217.027 | 228.603 | 238.525 | 245.14 | 248.448 | 246.794 | 243.487 |
| 108 | Break Room | 4546.12 | 4650.41 | 4659.74 | 4577.06 | 4522.41 | 4502.27 | 4485.13 | 4456.91 | 4425.07 | 4382.2 | 4339.38 |
| WM-1 | Block sensible load | 22303.3 | 22845.9 | 23192.4 | 23299.4 | 23460 | 24073.8 | 25199.3 | 26243.2 | 26794 | 26705.7 | 25711.6 |
| 109 | Training Room | 10690.4 | 11087.5 | 11605.7 | 12109.9 | 12540.7 | 13117.3 | 13935.5 | 14625.1 | 14870.7 | 14639.4 | 13808 |
| 110 | IT / Elec | 2413.5 | 2458.73 | 2509 | 2550.18 | 2586.65 | 2604.29 | 2609.99 | 2605.95 | 2601.57 | 2589.64 | 2579.89 |
| 111 | Field Supervisors | 3402.78 | 3644.9 | 3919.83 | 4144.45 | 4330.65 | 4416.47 | 4416.29 | 4348.41 | 4253.41 | 4132.14 | 4033.67 |
| WM-2 | Block sensible load | 16506.7 | 17191.1 | 18034.5 | 18804.5 | 19458 | 20138 | 20961.8 | 21579.4 | 21725.7 | 21361.2 | 20421.5 |
| Zone totals |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item | WM-1 |   | WM-1, nearest 100 |   | WM-2 |   | WM-2, nearest 100 |   |   |   |   |
|   | Peak hour (solar time) | 16 |   |   |   | 16 |   |   |   |   |   |   |
|   | Room sensible at peak hour | 26794 |   |   |   | 21725.7 |   |   |   |   |   |   |
|   | Outdoor air sensible | 3833.5 |   |   |   | 1705.44 |   |   |   |   |   |   |
|   | ZONE SENSIBLE | 30627.5 |   | 30600 |   | 23431.1 |   | 23400 |   |   |   |   |
|   | Room latent (people, appliances) | 4100 |   |   |   | 3855 |   |   |   |   |   |   |
|   | Outdoor air latent | 7945.8 |   |   |   | 4418.64 |   |   |   |   |   |   |
|   | ZONE LATENT | 12045.8 |   | 12000 |   | 8273.64 |   | 8300 |   |   |   |   |
|   | ZONE TOTAL COOLING | 42673.3 |   | 42700 |   | 31704.8 |   | 31700 |   |   |   |   |
|   | Room heat loss | 7107.35 |   |   |   | 5058.25 |   |   |   |   |   |   |
|   | Outdoor air, winter | 4961 |   |   |   | 1931.16 |   |   |   |   |   |   |
|   | ZONE HEAT LOSS | 12068.4 |   | 12100 |   | 6989.41 |   | 7000 |   |   |   |   |
| Each total is rounded on its own, so rounded sensible plus rounded latent can differ from the rounded total by 100. Unit selection compares the unrounded loads. Shaded cell = zone peak hour. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Unit Selection**

| UNIT SELECTION |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 8. Smallest model whose total, sensible and latent capacities each meet the zone load at 92 °F outdoor and the entering wet bulb. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WM-1   candidate models at 92 °F outdoor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, Btuh: Total |   | 42673.3 | Sensible |   | 30627.5 | Latent |   | 12045.8 | Outdoor air, cfm |   | 205 | 1 - total eff. |   | 1 |
| Model | Rated cfm | Entering WB, °F | Total 92°F / 62 WB | Total 92°F / 67 WB | Sensible 92°F / 62 WB | Sensible 92°F / 67 WB | TOTAL at design | SENSIBLE at design | LATENT at design | Total meets? | Sens. meets? | Latent meets? | Outdoor air in limit? | All meet? |
| WH024 | 800 | 66.4719 | 22060 | 24020 | 16480 | 16740 | 23813 | 16712.5 | 7100.44 | No | No | No | Yes | No |
| WH030 | 1000 | 65.6775 | 27320 | 29680 | 20400 | 20700 | 29055.8 | 20620.7 | 8435.13 | No | No | No | Yes | No |
| WH036 | 1200 | 65.1479 | 33340 | 36200 | 24700 | 25000 | 35140.6 | 24888.9 | 10251.7 | No | No | No | Yes | No |
| WH042 | 1400 | 64.7696 | 37900 | 41220 | 28260 | 28700 | 39739 | 28503.7 | 11235.3 | No | No | No | Yes | No |
| WH048 | 1600 | 64.4859 | 43980 | 47840 | 32820 | 33060 | 45899.1 | 32939.3 | 12959.8 | Yes | Yes | Yes | Yes | Yes |
| WH060 | 1850 | 64.2176 | 52900 | 57460 | 39740 | 40020 | 54922.4 | 39864.2 | 15058.2 | Yes | Yes | Yes | Yes | Yes |
| Model picked |   | WH048 |   | Capacity at design, Btuh |   | Load | Picked | Margin | Margin, % | Next size down | Margin | Margin, % |   |   |
| Next size down |   | WH042 |   | Total |   | 42673.3 | 45899.1 | 3225.85 | 0.0756 | 39739 | -2934.25 | -0.0688 |   |   |
|   |   |   |   | Sensible |   | 30627.5 | 32939.3 | 2311.84 | 0.0755 | 28503.7 | -2123.76 | -0.0693 |   |   |
|   |   |   |   | Latent |   | 12045.8 | 12959.8 | 914.019 | 0.0759 | 11235.3 | -810.486 | -0.0673 |   |   |
| WM-2   candidate models at 92 °F outdoor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, Btuh: Total |   | 31704.8 | Sensible |   | 23431.1 | Latent |   | 8273.64 | Outdoor air, cfm |   | 285 | 1 - total eff. |   | 0.37 |
| Model | Rated cfm | Entering WB, °F | Total 92°F / 62 WB | Total 92°F / 67 WB | Sensible 92°F / 62 WB | Sensible 92°F / 67 WB | TOTAL at design | SENSIBLE at design | LATENT at design | Total meets? | Sens. meets? | Latent meets? | Outdoor air in limit? | All meet? |
| WH024 | 800 | 64.5431 | 22060 | 24020 | 16480 | 16740 | 23056.9 | 16612.2 | 6444.65 | No | No | No | Yes | No |
| WH030 | 1000 | 64.1345 | 27320 | 29680 | 20400 | 20700 | 28327.5 | 20528.1 | 7799.4 | No | No | No | Yes | No |
| WH036 | 1200 | 63.8621 | 33340 | 36200 | 24700 | 25000 | 34405.1 | 24811.7 | 9593.38 | Yes | Yes | Yes | Yes | Yes |
| WH042 | 1400 | 63.6675 | 37900 | 41220 | 28260 | 28700 | 39007.2 | 28406.7 | 10600.5 | Yes | Yes | Yes | Yes | Yes |
| WH048 | 1600 | 63.5215 | 43980 | 47840 | 32820 | 33060 | 45154.6 | 32893 | 12261.6 | Yes | Yes | Yes | Yes | Yes |
| WH060 | 1850 | 63.3835 | 52900 | 57460 | 39740 | 40020 | 54161.8 | 39817.5 | 14344.3 | Yes | Yes | Yes | Yes | Yes |
| Model picked |   | WH036 |   | Capacity at design, Btuh |   | Load | Picked | Margin | Margin, % | Next size down | Margin | Margin, % |   |   |
| Next size down |   | WH030 |   | Total |   | 31704.8 | 34405.1 | 2700.35 | 0.0852 | 28327.5 | -3377.28 | -0.1065 |   |   |
|   |   |   |   | Sensible |   | 23431.1 | 24811.7 | 1380.61 | 0.0589 | 20528.1 | -2903.05 | -0.1239 |   |   |
|   |   |   |   | Latent |   | 8273.64 | 9593.38 | 1319.74 | 0.1595 | 7799.4 | -474.236 | -0.0573 |   |   |
| Heater kit: smallest kit that carries the whole zone heat loss with the heat pump off, rated at 240 V |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Zone heat loss | Kit 05 Btuh | Kit 10 Btuh | Kit 15 Btuh | Kit picked | Kit kW | Kit Btuh | Margin |   |   |   |   |   |   |
| WM-1 | 12068.4 | 17065 | 34130 | 51195 | 05 | 5 | 17065 | 4996.65 |   |   |   |   |   |   |
| WM-2 | 6989.41 | 17065 | 34130 | 51195 | 05 | 5 | 17065 | 10075.6 |   |   |   |   |   |   |
| Entering WB = 62.5 + (outdoor air cfm / unit cfm) x 15.5, with the second term x (1 - total effectiveness) for the ERV. Capacities are interpolated between the 90 and 95 °F columns and the 62 and 67 °F rows on the Cayo Data sheet. Latent = total less sensible. No safety factor. Job voltage: 120/240 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Room Airflow**

| ROOM AIRFLOW AND OUTDOOR AIR SCHEDULE |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-07 section 9. Unit rated airflow shared in proportion to each room's own peak sensible gain. |   |   |   |   |   |   |   |   |   |   |   |
| Room | Name | Unit | Peak sensible, Btuh | Peak hour | Share of zone | Airflow, unrounded | Rounded to 5 cfm | Adjust | SUPPLY AIR, cfm | OUTDOOR AIR, cfm (in supply) | EXHAUST, cfm |
| 101 | Reception / Waiting | WM-1 | 5643.08 | 16 | 0.2065 | 330.456 | 330 | 0 | 330 | 43.85 | 0 |
| 102 | Manager | WM-1 | 2938.06 | 17 | 0.1075 | 172.052 | 170 | 0 | 170 | 17.05 | 0 |
| 103 | Office | WM-1 | 2162.34 | 17 | 0.0791 | 126.626 | 125 | 0 | 125 | 15.25 | 0 |
| 104 | Open Office | WM-1 | 10326.3 | 10 | 0.3779 | 604.705 | 605 | 0 | 605 | 75.1 | 0 |
| 105 | Corridor | WM-1 | 1096.18 | 18 | 0.0401 | 64.1916 | 65 | 0 | 65 | 13.5 | 0 |
| 106 | Women | WM-1 | 248.448 | 16 | 0.0091 | 14.549 | 15 | 0 | 15 | 0 | 70 |
| 107 | Men | WM-1 | 248.448 | 16 | 0.0091 | 14.549 | 15 | 0 | 15 | 0 | 70 |
| 108 | Break Room | WM-1 | 4659.74 | 10 | 0.1705 | 272.872 | 275 | 0 | 275 | 35.5 | 0 |
| WM-1 | Unit rated airflow |   | 27322.6 |   | 1 | 1600 | 1600 | 0 | 1600 | 200.25 | 140 |
|   | Check / unit outdoor air setting |   |   |   |   |   |   |   | OK | 205 |   |
| 109 | Training Room | WM-2 | 14870.7 | 16 | 0.6791 | 814.938 | 815 | 0 | 815 | 240.075 | 0 |
| 110 | IT / Elec | WM-2 | 2609.99 | 14 | 0.1192 | 143.032 | 145 | 0 | 145 | 7.2 | 0 |
| 111 | Field Supervisors | WM-2 | 4416.47 | 13 | 0.2017 | 242.03 | 240 | 0 | 240 | 33.15 | 0 |
| WM-2 | Unit rated airflow |   | 21897.2 |   | 1 | 1200 | 1200 | 0 | 1200 | 280.425 | 0 |
|   | Check / unit outdoor air setting |   |   |   |   |   |   |   | OK | 285 |   |
| Room outdoor air is the calculated requirement at the room, before the zone is rounded up. Set the unit ventilators at 205 cfm (WM-1) and 285 cfm (WM-2). |   |   |   |   |   |   |   |   |   |   |   |
| Women 106 and Men 107 each exhaust 70 cfm but get little supply air, so the balance has to transfer in from the corridor. Show door undercuts or transfer grilles on the M sheet. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Equipment Schedule**

| EQUIPMENT SCHEDULE - WALL-MOUNT HEAT PUMPS |   |   |
|---|---|---|
| For the M sheet. DS-07 section 10. Cayo WH Series, WH-TD-25. |   |   |
|   | WM-1 | WM-2 |
| Location | North end wall, at Open Office 104 | South end wall, at Training Room 109 |
| Rooms served | 101 - 108 | 109 - 111 |
| Manufacturer | Cayo Climate Systems, WH Series | Cayo Climate Systems, WH Series |
| FULL MODEL NUMBER | WH048-A-05-D-3-C | WH036-A-05-R-3-C |
| Nominal tons | 4 | 3 |
| Supply air, cfm | 1600 | 1200 |
| Outdoor air, cfm | 205 | 285 |
| Entering wet bulb at design, °F | 64.4859 | 63.8621 |
| Cooling capacity at design, total, Btuh | 45900 | 34400 |
| Cooling capacity at design, sensible, Btuh | 32900 | 24800 |
| Heat pump heating capacity at 47 °F, Btuh | 45000 | 33800 |
| Heater, kW at 240 V | 5 | 5 |
| Heater, Btuh at 240 V | 17065 | 17065 |
| Volts / phase / Hz | 208/230 / 1 / 60  (service is 240 V) | 208/230 / 1 / 60  (service is 240 V) |
| MCA, amperes | 58 | 51 |
| Maximum fuse or breaker, amperes | 60 | 60 |
| Weight, lb (base plus ventilation option) | 580 | 540 |
| Cabinet finish | Gray | Gray |
| Coils | Coated, indoor and outdoor | Coated, indoor and outdoor |
| Ventilation option | Motorized damper ventilator w/ relief | Energy recovery ventilator (ERV) |
| Thermostat | Programmable, 2-stage, occupied output | Programmable, 2-stage, occupied output |
| Model number, position by position |   |   |
| Position and reason | WM-1 | WM-2 |
| 1  Series and size: Unit Selection | WH048 | WH036 |
| 2  Voltage: 240 V, 1 ph service = code A | A | A |
| 3  Heater kit: Unit Selection | 05 | 05 |
| 4  Ventilation: D damper, R ERV (DS-07 section 8) | D | R |
| 5  Cabinet finish: gray (Order Data Sheet) | 3 | 3 |
| 6  Coils: coated, customer upgrade (Order Data Sheet) | C | C |
| Design cooling conditions: 92 °F outdoor dry bulb and the entering wet bulb shown. Capacities are net of blower heat and rounded to the nearest 100 Btuh. MCA and maximum fuse or breaker are for a single supply circuit and include the ventilation option. |   |   |

… (2 more sheets in the original file: DS-07 Tables, Cayo Data)
