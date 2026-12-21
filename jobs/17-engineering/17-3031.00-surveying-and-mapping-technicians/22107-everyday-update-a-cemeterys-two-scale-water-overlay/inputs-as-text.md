# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fenmoor\_base\_grounds\_200.dxf

[Open the file](inputs/fenmoor_base_grounds_200.dxf) · CAD drawing (DXF), 51 KB

```
Drawing with 71 objects on the layers 0, Defpoints, B-BNDY, B-SECT, B-SECT-TX, B-LOT, B-LOTNO, B-DRIVE, B-BLDG, B-PIN, B-CTRL, B-TEXT
Text in the drawing:
N 90°00'00" E  2150.00'
KESSLER AVENUE (66' R/W)
1410.43' TO MEANDER LINE
1385.22' TO MEANDER LINE
A
B
C
D
E
F
G
H
J
CHAPEL
OFFICE
SHOP
VAULT
K
L
M
N
P
MAIN DRIVE
RIVER DRIVE
WEST LANE
CREEK LANE
EAST LANE
MIDDLE DRIVE
CEDAR DRIVE
CEDAR DRIVE
FC-1
FC-2
FC-3
FC-4
FC-5
FC-6
FC-7
FENMOOR CEMETERY - GENERAL PLAN OF GROUNDS
PLOT 1"=200'   CEMETERY PLAT GRID, FEET   NE COR = N 6480.00 E 7150.00   REDRAFTED 2013 FROM 1931 PLAT, JOB 13-038
```

## fenmoor\_base\_river\_sections\_50.dxf

[Open the file](inputs/fenmoor_base_river_sections_50.dxf) · CAD drawing (DXF), 296 KB

```
Drawing with 1,636 objects on the layers 0, Defpoints, B-BNDY, B-SECT, B-SECT-TX, B-LOT, B-LOTNO, B-DRIVE, B-BLDG, B-PIN, B-CTRL, B-TEXT
Text in the drawing:
1
2
3
4
5
6
7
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
19
20
21
22
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
1
2
3
4
5
6
7
8
9
10
11
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
VETERANS
CIRCLE
K-NW
K-NE
K-SE
L-NW
L-NE
L-SE
L-SW
M-NW
M-NE
M-SE
M-SW
N-SW
N-SE
N-NE
P-NW
P-NE
P-SE
P-SW
SECTION K
SECTION L
SECTION M
SECTION N
SECTION P
RIVER DRIVE
CREEK LANE
EAST LANE
FC-5
FC-6
FC-7
FENMOOR CEMETERY - RIVER SECTIONS K L M N P - LOT PLAT
PLOT 1"=50'   CEMETERY PLAT GRID, FEET   NE COR = N 6480.00 E 7150.00   REDRAFTED 2013 FROM 1931 PLAT, JOB 13-038
```

## fenmoor\_control\_13-038.csv

[Open the file](inputs/fenmoor_control_13-038.csv) · CSV table, 1 KB

| Point | Plat\_N\_ft | Plat\_E\_ft | SPC\_N\_ift | SPC\_E\_ift | Monument | Remarks |
|---|---|---|---|---|---|---|
| FC-1 | 6474.00 | 5006.00 | 327149.85 | 13418909.53 | 5/8 rebar &amp; cap | NW cor, held |
| FC-2 | 6476.00 | 7143.00 | 327235.24 | 13421044.67 | 5/8 rebar &amp; cap | NE cor, held |
| FC-3 | 5165.00 | 7141.00 | 325925.30 | 13421093.81 | conc. monument | SE, on east line |
| FC-4 | 5178.00 | 5012.00 | 325855.20 | 13418966.10 | conc. monument | SW, 12 ft in from west line |
| FC-5 | 5781.20 | 6075.00 | 326499.38 | 13420004.71 | mag nail in Main Dr | recovered 05/2013 |
| FC-6 | 5512.40 | 5398.50 | 326204.41 | 13419339.21 | 5/8 rebar &amp; cap | W end River Dr |
| FC-7 | 5515.70 | 6768.30 | 326261.85 | 13420707.26 | 5/8 rebar | Leaning, hit by mower. Shot for record only, not used in 2013 fit |

## fenmoor\_drain\_changes\_since\_2013.pdf

[Open the file](inputs/fenmoor_drain_changes_since_2013.pdf) · PDF, 190 KB

```
--- page 1 of 2 ---
Fenmoor Cemetery, Grounds Dept.
Drain changes since the 2013 water map
Written up by Pedro Ruiz, 10/12/2026, from the shop log
#
When
What we did
Pipe
Where it is
1
Apr 2014
T-6 caved in under the bank. Plugged both
ends with concrete and left it in the ground. Old
OF-3 headwall is still sitting there, nothing
comes out of it.
10" clay (VCP)
Same as 2013 map
2
May
2014
New line to replace T-6: CB-7 to new manhole
MH-1 in East Lane, then down to new outfall
OF-4. Call it T-8.
12" HDPE
MH-1: 45.0' east of pin M-NE along the section
line carried out, then 7.0' north.
OF-4: 167.2' from pin M-SE and 50.1' from old
OF-3 headwall, downstream (east) side.
Sketch B.
3
Sep
2017
New catch basin CB-10 at top of Creek Lane.
Runs down the lane to CB-5. Call it T-9.
6" PVC
CB-10: 25.0' from pin P-NW and 91.2' from pin
N-NE, north of the section lines. Sketch A.
Straight run to CB-5.
4
Nov
2019
CB-4 crushed by a vault truck. Rebuilt and
moved. T-3 and T-4 re-hooked to it, old basin
dug out and gone.
same
New CB-4 is 9.0' straight west (plat) of the old
one, same curb line.
5
Aug
2021
River took the bank at the end of T-2. Cut the
pipe back and poured new headwall for OF-1.
Old one went in the river.
8" clay (VCP)
New OF-1 is 284.4' down the pipe from center
of CB-2. Line did not change.
6
Jun 2025
Underdrain along the foot of Section L because
the bottom rows stay wet. Cleanout CO-1 at
the west end, drains east and daylights in
Potter's Ditch at OF-5. Call it UD-1.
4" perforated
HDPE
CO-1: from pin L-SW 120.0' east along the
section line, then 6.0' south.
OF-5: from pin L-SE 41.6' east, then 6.0'
south. Straight between. Sketch C.
Pins are the iron section-corner pins, named on the lot plat (K-NW, L-SE and so on). East, west, north, south are plat directions. All
measured with the steel tape to center of structure. Anything on the 2013 map that is not listed here has not been touched: T-1, T-5,
T-7 and CB-1, 2, 3, 5, 6, 7, 8, 9 and OF-2 are all where they were.

--- page 2 of 2 ---
Sketches, not to scale
```

## fenmoor\_water\_overlay\_2013.dxf

[Open the file](inputs/fenmoor_water_overlay_2013.dxf) · CAD drawing (DXF), 54 KB

```
Drawing with 90 objects on the layers 0, Defpoints, W-BANK, W-EDGE, W-DITCH, W-POND, W-FLD-AE, W-FLD-WAY, W-FLD-LOT, W-TILE, W-CB, W-OUTF, W-TEXT
Text in the drawing:
T-1 6" VCP
T-2 8" VCP
T-3 6" VCP
T-4 10" VCP
T-5 8" VCP
T-6 10" VCP
T-7 6" VCP
CB-1
CB-2
CB-3
CB-4
CB-5
CB-6
CB-7
CB-8
CB-9
OF-1
OF-2
OF-3
ROUGE RIVER
POTTER'S DITCH
ZONE AE LIMIT (2012 FIRM)
FENMOOR WATER OVERLAY - JOB 13-038 - 06/2013 - CEMETERY PLAT GRID, FEET
```

## fenmoor\_water\_overlay\_2013\_W1-W2.pdf

[Open the file](inputs/fenmoor_water_overlay_2013_W1-W2.pdf) · PDF, 70 KB

```
--- page 1 of 2 ---
1
2
3
4
5
6
7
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
19
20
21
22
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
1
2
3
4
5
6
7
8
9
10
11
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
1
2
3
4
5
6
7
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
19
20
21
22
23
24
25
26
27
28
29
30
31
32
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
115
116
117
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132
133
134
135
136
137
138
139
140
141
142
143
144
145
146
147
148
149
150
151
152
153
VETERANS
CIRCLE
K-NW
K-NE
K-SE
L-NW
L-NE
L-SE
L-SW
M-NW
M-NE
M-SE
M-SW
N-SW
N-SE
N-NE
P-NW
P-NE
P-SE
P-SW
SECTION K
SECTION L
SECTION M
SECTION N
SECTION P
RIVER DRIVE
CREEK LANE
EAST LANE
FC-5
FC-6
FC-7
FENMOOR CEMETERY - RIVER SECTIONS K L M N P - LOT PLAT
PLOT 1"=50'   CEMETERY PLAT GRID, FEET   NE COR = N 6480.00 E 7150.00   REDRAFTED 2013 FROM 1931 PLAT, JOB 13-038
T-1 6" VCP
T-2 8" VCP
T-3 6" VCP
T-4 10" VCP
T-5 8" VCP
T-6 10" VCP
T-7 6" VCP
CB-1
CB-2
CB-3
CB-4
CB-5
CB-6
CB-7
CB-8
CB-9
OF-1
OF-2
OF-3
ROUGE RIVER
POTTER'S DITCH
ZONE AE LIMIT (2012 FIRM)
FENMOOR WATER OVERLAY - JOB 13-038 - 06/2013 - CEMETERY PLAT GRID, FEET
PLAT N
GRID N  (MI SPC SOUTH)
0
50
100
150
1" = 50'   (FEET)
LEGEND
Top of bank
Water edge
Open ditch, centerline
Pond
Zone AE limit (1% annual chance flood)
Floodway limit
Lot touched by Zone AE
Drain tile, size and material
Catch basin
Outfall
LOTS TOUCHED BY ZONE AE
SECTION K  (21 lots)
116-118, 128-135, 140-149
SECTION L  (21 lots)
113-121, 129-140
TOTAL 42 LOTS.  Sections M, N and P: none.
NOTES
1. Lot base redrafted from the 1931 plat. Cemetery plat grid, feet.
2. Flood limits fitted to the base from the FIRM
    effective 02/02/2012, by control FC-1 to FC-6.
3. River bank and water edge from 2010 aerial.
4. Drains from cemetery records and field ties, 05/2013.
5. Flood limit is map line work for planning use. It is
    not a flood elevation determination on any lot.
GRATIOT PLAT & MAP CO.
Detroit, Michigan
FENMOOR CEMETERY
Kessler Avenue, Detroit, Michigan
WATER OVERLAY
River Sections K, L, M, N, P
JOB: 13-038
DATE: 06/14/2013
DRAWN: JG
CHECKED: AJ
SHEET W-1

--- page 2 of 2 ---
N 90°00'00" E  2150.00'
KESSLER AVENUE (66' R/W)
1410.43' TO MEANDER LINE
1385.22' TO MEANDER LINE
A
B
C
D
E
F
G
H
J
CHAPEL
OFFICE
SHOP
VAULT
K
L
M
N
P
MAIN DRIVE
RIVER DRIVE
WEST LANE
CREEK LANE
EAST LANE
MIDDLE DRIVE
CEDAR DRIVE
CEDAR DRIVE
FC-1
FC-2
FC-3
FC-4
FC-5
FC-6
FC-7
FENMOOR CEMETERY - GENERAL PLAN OF GROUNDS
PLOT 1"=200'   CEMETERY PLAT GRID, FEET   NE COR = N 6480.00 E 7150.00   REDRAFTED 2013 FROM 1931 PLAT, JOB 13-038
PLAT N
GRID N  (MI SPC SOUTH)
0
200
400
1" = 200'   (FEET)
LEGEND
Top of bank
Water edge
Open ditch, centerline
Pond
Zone AE limit
Floodway limit
Drain tile
NOTES
1. Base: General Plan of Grounds,
    cemetery plat grid, feet.
2. See Sheet W-1 for lots, drain
    sizes and sources.
GRATIOT PLAT & MAP CO.
Detroit, Michigan
FENMOOR CEMETERY
Kessler Avenue, Detroit, Michigan
WATER OVERLAY
General Plan of Grounds
JOB: 13-038
DATE: 06/14/2013
DRAWN: JG
CHECKED: AJ
SHEET W-2
```

## rbgx\_readme\_R26-0417.txt

[Open the file](inputs/rbgx_readme_R26-0417.txt) · text, 2 KB

```
ROUGE BASIN GIS EXCHANGE (RBGX)
DATA EXTRACT README

Order:        R26-0417
Requested by: Reggie Li, Gratiot Plat & Map Co.
Extracted:    2026-10-13
File:         rbgx_tile_R26-0417_water_flood_contours.dxf
Extent:       one tile, 2660 ft x 2020 ft, Kessler Ave at the Rouge River

COORDINATE SYSTEM
  Horizontal  NAD83(2011) Michigan State Plane, South Zone (2113)
  Units       international feet, grid
  Vertical    NAVD88, feet (polyline elevation = contour or flood elevation)

LAYERS
  HYD_TOP_OF_BANK   top of bank, both sides of river     aerial, April 2026
  HYD_WATER_EDGE    edge of water, both sides            aerial, April 2026
  HYD_DITCH_CL      open ditch centerline                aerial, April 2026
  HYD_POND          pond shoreline                       aerial, April 2026
  FLD_ZONE_AE       Zone AE, closed polygon              FIRM effective 09/17/2026
  FLD_FLOODWAY      floodway limits, both sides          FIRM effective 09/17/2026
  FLD_BFE           base flood elevation line, whole ft  FIRM effective 09/17/2026
  FLD_XS            lettered cross sections with BFE     FIRM effective 09/17/2026
  FLD_TX            flood and river text
  CONT_2FT          2 ft contours                        lidar, spring 2025
  CONT_10FT         10 ft index contours                 lidar, spring 2025
  CONT_TX           contour labels
  RD_CENTERLINE     road centerline                      2024
  RD_TX             road names
  TILE_EDGE         edge of this extract

NOTES
  Polygons are closed along the tile edge where the zone runs past it.
  Contours are not carried across the river or the pond.
  Hydro line work compiled for use at 1 in = 50 ft, expected within 2 ft.
  Contours meet a 2 ft interval standard (half interval, 90 percent, open
  ground).
  Flood layers are digitized from the published map. The published FIRM
  governs.
```

## rbgx\_tile\_R26-0417\_water\_flood\_contours.dxf

[Open the file](inputs/rbgx_tile_R26-0417_water_flood_contours.dxf) · CAD drawing (DXF), 305 KB

```
Drawing with 113 objects on the layers 0, Defpoints, HYD_WATER_EDGE, HYD_TOP_OF_BANK, HYD_DITCH_CL, HYD_POND, FLD_ZONE_AE, FLD_FLOODWAY, FLD_BFE, FLD_XS, FLD_TX, CONT_2FT, CONT_10FT, CONT_TX, RD_CENTERLINE, RD_TX, TILE_EDGE
Text in the drawing:
602
BM  602.3
BN  601.7
ZONE AE
FLOODWAY
RIVER ROUGE
592
592
592
592
596
596
596
596
600
600
600
600
604
604
604
604
608
608
608
608
610
610
610
610
612
612
612
612
612
612
612
612
612
616
616
620
620
624
624
624
628
628
KESSLER AVE
```
