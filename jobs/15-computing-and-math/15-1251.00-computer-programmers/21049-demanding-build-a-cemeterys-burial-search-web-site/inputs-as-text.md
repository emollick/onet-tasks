# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HR-07\_plat\_revF.dxf

[Open the file](inputs/HR-07_plat_revF.dxf) · CAD drawing (DXF), 400 KB

```
Drawing with 1,920 objects on the layers 0, Defpoints, SEC-BDY, SEC-NAME, LOT-LINE, LOT-NO, ROAD-CL, ROAD-EDGE, ROAD-NAME, PATH, BLDG, BLDG-NAME, GATE, WATER, TREE, LANDMARK, SPIGOT, IRRIG, UG-POWER, FUTURE, PROP-LINE, SURV-CTRL, NOTES, TITLE, BORDER
Text in the drawing:
SECTION 1
SECTION 2
SECTION 3
SECTION 4
SECTION 5
SECTION 6
SECTION 7
CG
CREMATION
GARDEN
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
58
59
60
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
152
153
154
155
156
157
158
159
160
CHAPEL DRIVE
CEDAR LANE
CEDAR LANE
LAKE ROAD
FOUNDERS WALK
GARDEN PATH
VETERANS' CIRCLE (FLAGPOLE)
OFFICE
CHAPEL
MAINTENANCE
RESTROOMS
MAIN GATE
EAST GATE (FOOT ONLY)
WEST GATE
LILY POND
FOUNDERS' SEQUOIA
W
W
W
W
W
W
W
W
SECTION 8 (PROPOSED - NOT DEDICATED)
CP-1
CP-2
CP-3
NOTES
1. COORDINATES: WASHINGTON STATE PLANE, NORTH ZONE, NAD 83, U.S. FEET. GRID NORTH IS UP.
2. LOT NUMBERS ARE CURRENT NUMBERS, SECTIONS 1-7 AND CG.
3. GRAVES ARE NOT DRAWN. WITHIN A LOT THEY ARE OF EQUAL WIDTH AND NUMBERED FROM THE WEST END TO THE EAST END.
4. EXCEPTION: SECTION 4 GRAVES ARE NUMBERED FROM THE EAST END TO THE WEST END.
5. GRAVES PER LOT: SEC 1 - 6; SEC 2, 3 - 8; SEC 4 - 6; SEC 5, 6, 7 - 4.
6. SECTION CG: TWO PLACES PER PLOT, 1 NEARER THE CENTER, 2 FARTHER OUT.
7. W = WATER SPIGOT.
HALLER RIDGE MEMORIAL ASSOCIATION
PLAT OF THE GROUNDS - SECTIONS 1 TO 7 AND CREMATION GARDEN
DWG HR-07   REV F   11 MAR 2024   SCALE 1 IN = 40 FT
DRAWN: J. RIVERA, GROUNDS
N
```

## house\_style.pdf

[Open the file](inputs/house_style.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
HRMA House style, January 2025
Page 1
Haller Ridge Memorial Association
House Style
For signs, letters, printed matter and the web site. January 2025.
Character
People come to us in grief, in curiosity and in the rain. What we make should be quiet, exact and easy to
use. It should look as though it was made by the people who keep the grounds. We avoid doves, clasped
hands, sunsets, gradients and anything that looks like a sale.
Mark
Use hrma_mark.svg in Cedar on Paper, or in Paper on Cedar. Leave clear space on all sides equal to the
height of the letter H in the name beside it.
Color
Paper
#F6F1E7
Page ground
Ink
#2B2A26
Text
Cedar
#5B2E1F
Headings, the mark
Lichen
#7E9465
Links and buttons, with white lettering on buttons
Stone
#A39B8B
Captions, dates and other secondary text; rules
Brass
#B4893B
Sparingly, to draw the eye to one thing
A color may be darkened or lightened where a use calls for it, provided it is still recognisably the same
color.
Type
Headings and the names of the dead are set in EB Garamond (regular and italic supplied, open license).
Running text on screen is set in the reader's own system sans serif.
Photographs
We have none that are fit to use. New photography is planned for spring 2027. Until then the site
should look complete without photographs. Please do not use stock pictures.
Words
We write "buried", "died" and "grave". We do not write "passed away", "loved one", "interred" or
"customer". Codes from the register are for the office and are not shown to the public.

--- page 2 of 2 ---
HRMA House style, January 2025
Page 2
Dates are written October 12, 1918. A place in the grounds is written Section 2, Lot 41, Grave 4. The
Cremation Garden is written out in full, with Plot and Place: Cremation Garden, Plot 25, Place 1.
Names are written as the family wrote them, with their accents and their letters.
```

## hrma\_mark.svg

[Open the file](inputs/hrma_mark.svg) · drawing (SVG), 1 KB

```
Haller Ridge Memorial Association
```

## legacy\_addresses.csv

[Open the file](inputs/legacy_addresses.csv) · CSV table, 8 KB

| address | visits\_12mo | linking\_sites | main\_source | last\_visit |
|---|---|---|---|---|
| / | 8412 | 61 | www.google.com | 2026-08-31 |
| /search.asp | 5120 | 38 | www.familysearch.org | 2026-08-31 |
| /hours.asp | 3188 | 11 | www.google.com | 2026-08-31 |
| /map.asp | 2960 | 17 | www.google.com | 2026-08-31 |
| /default.asp | 2207 | 44 | www.google.com | 2026-08-31 |
| /contact.asp | 1975 | 13 | www.google.com | 2026-08-31 |
| /prices.asp | 1822 | 3 | www.google.com | 2026-08-31 |
| /genealogy.asp | 1490 | 33 | www.familysearch.org | 2026-08-31 |
| /directions.asp | 1406 | 8 | www.google.com | 2026-08-31 |
| /about/history.asp | 1377 | 26 | en.wikipedia.org | 2026-08-31 |
| /flowers.asp | 940 | 4 | www.google.com | 2026-08-31 |
| /burial.asp?id=1524 | 921 | 1 | www.findagrave.com | 2026-08-31 |
| /Search.asp | 844 | 21 | www.findagrave.com | 2026-08-31 |
| /docs/GroundsMap2012.pdf | 731 | 9 | www.findagrave.com | 2026-08-31 |
| /cremation.asp | 698 | 3 | www.google.com | 2026-08-31 |
| /rules.asp | 655 | 3 | www.google.com | 2026-08-31 |
| /about.asp | 612 | 9 | www.google.com | 2026-08-31 |
| /genealogy/request.asp | 611 | 9 | www.familysearch.org | 2026-08-31 |
| /preplan.asp | 530 | 2 | www.google.com | 2026-08-31 |
| /docs/PriceList2019.pdf | 407 | 2 | www.google.com | 2026-08-31 |
| /Default.asp | 391 | 12 | www.familysearch.org | 2026-08-31 |
| /veterans.asp | 344 | 6 | www.google.com | 2026-08-31 |
| /docs/Rules\_2016.pdf | 288 | 2 | www.google.com | 2026-07-25 |
| /burial.asp?id=3166 | 271 | 4 | www.wikitree.com | 2026-07-16 |
| /chapel.asp | 266 | 2 | www.google.com | 2026-08-04 |
| /Burial.asp?ID=1379 | 218 | 4 | www.findagrave.com | 2026-08-23 |
| /About/History.asp | 214 | 7 | www.historylink.org | 2026-07-12 |
| /map.asp?sec=4 | 212 | 2 | www.google.com | 2026-07-14 |
| /staff.asp | 190 | 1 | www.google.com | 2026-07-18 |
| /section.asp?sec=A | 133 | 5 | www.findagrave.com | 2026-08-18 |
| /section.asp?sec=B | 121 | 4 | www.findagrave.com | 2026-07-25 |
| /Hours.asp | 102 | 2 | www.yelp.com | 2026-07-27 |
| /map.asp?sec=A | 96 | 4 | www.findagrave.com | 2026-07-08 |
| /Contact.asp | 88 | 3 | www.google.com | 2026-08-21 |
| /BURIAL.ASP?id=1848 | 79 | 4 | www.familysearch.org | 2026-08-23 |
| /news.asp | 77 | 1 | www.google.com | 2026-07-02 |
| /section.asp?sec=2 | 74 | 1 | www.google.com | 2026-08-06 |
| /index.htm | 58 | 3 | www.cyndislist.com | 2026-08-24 |
| /burial.asp?id=3218&amp;ref=fs | 49 | 2 | www.familysearch.org | 2026-07-21 |
| /burial.asp?id=1880 | 42 | 1 | www.familysearch.org | 2026-08-22 |
| /news.asp?item=14 | 41 | 2 | www.historylink.org | 2026-07-30 |
| /burial.asp?ref=fag&amp;id=1340 | 38 | 1 | www.findagrave.com | 2026-08-30 |
| /guestbook.asp | 35 | 1 | www.findagrave.com | 2026-07-18 |
| /burial.asp?ref=fag&amp;id=3119 | 35 | 4 | www.findagrave.com | 2026-08-09 |
| /burial.asp?id=2715 | 34 | 1 | www.findagrave.com | 2026-08-19 |
| /burial.asp?id=1460&amp;ref=fs | 34 | 2 | www.familysearch.org | 2026-07-22 |
| /burial.asp?id=2495 | 32 | 2 | www.google.com | 2026-07-13 |
| /burial.asp?ref=fag&amp;id=1224 | 28 | 3 | www.findagrave.com | 2026-08-16 |
| /burial.asp?id=3981 | 25 | 1 | www.wikitree.com | 2026-08-07 |
| /burial.asp?id=3006 | 25 | 4 | www.wikitree.com | 2026-08-30 |
| /burial.asp?id=1724 | 23 | 1 | www.findagrave.com | 2026-07-21 |
| /burial.asp?id=4131 | 23 | 3 | www.familysearch.org | 2026-08-28 |
| /burial.asp?ref=fag&amp;id=3125 | 23 | 1 | www.findagrave.com | 2026-07-03 |
| /burial.asp?id=1909 | 21 | 4 | www.google.com | 2026-07-08 |
| /Burial.asp?ID=1260 | 20 | 4 | www.familysearch.org | 2026-07-20 |
| /links.asp | 19 | 1 | www.rootsweb.com | 2026-07-23 |
| /burial.asp?id=1123&amp;ref=fs | 17 | 4 | www.familysearch.org | 2026-07-14 |
| /burial.asp?id=3139 | 16 | 2 | www.familysearch.org | 2026-07-18 |
| /burial.asp?id=2721&amp;ref=fs | 16 | 3 | www.familysearch.org | 2026-07-31 |

… (96 more rows in the original file)

## records\_publication\_policy\_2026-05.pdf

[Open the file](inputs/records_publication_policy_2026-05.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
HRMA Policy 14, adopted 19 May 2026
Page 1
Haller Ridge Memorial Association
Policy 14: Publication of Burial Records
Adopted by the Board of Trustees 19 May 2026. Replaces the policy of 8 November 2011.
1. Purpose
The Association keeps its burial register for the public as well as for the families of those buried here.
The register is to be open to anyone who wishes to find a grave. It is not to be a source of information
about the living.
2. What is published
For each person buried or commemorated in the grounds the Association publishes the name, any
maiden or other name, the name in its original script where recorded, the dates of birth, death and
burial, the place of birth, military service, and the place in the grounds. Where a stone commemorates
someone whose remains are not here, the entry says so.
3. Recent burials
Where fewer than 25 years have passed since the burial, only the year of birth is published. The dates of
death and burial are published in full.
4. What is not published
Cause of death, next of kin, deed and permit numbers, the funeral home, and staff remarks are for office
use. They are not to be obtainable from the web site by any means.
5. Living persons
No information about a living person is to appear anywhere on the web site. This includes a person who
has bought a place and has not yet used it.
6. Requests from families
A family may ask in writing that an entry be withheld. The entry is then not published. The public is not
told that an entry has been withheld.
7. Removals
The entry for a person later removed to another cemetery remains part of the public record.
8. One entry for each person
The public sees one entry for each person, whatever number of entries the office may hold.
9. Corrections
Requests for correction go to the Records Office. The register is corrected first and the web site follows.
Where the Records Office cannot settle a question of fact the entry is referred to the Executive
Director.

--- page 2 of 2 ---
HRMA Policy 14, adopted 19 May 2026
Page 2
10. Responsibility
The Family Services Manager is responsible for the register. The Executive Director is responsible for
this policy and will review it every three years.
Nathan Kowalski, Chair of the Board
Linda Cooper, Secretary
Signed 19 May 2026
Signed 19 May 2026
```

## register\_export\_2026-09-08.csv

[Open the file](inputs/register_export_2026-09-08.csv) · CSV table, 498 KB

| RegNo | Status | Surname | GivenNames | NameOriginalScript | MaidenName | OtherNames | Sex | BirthDate | DeathDate | BurialDate | Birthplace | LocRef | Depth | Kind | Military |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | I | Sjoberg | Karin |   |   |   | F | 1831-12-27 | 1889-10-00 | 1889-10-17 | Malmö, Sweden | 1-26-2 | S | Casket |   |
| 1002 | I | Sjoberg | Oskar |   |   |   | M | 1832-07-30 | 1889-11-25 | 1889-11-26 | Malmö, Sweden | 1-26-1 | S | Casket |   |
| 1003 | I | Whitfield | Lillian R. |   | Williams |   | F | 1828-07-00 | 1890-02-11 | 1890-02-13 | Illinois | 1-40-5 | S | Casket |   |
| 1004 | I | Henderson | Roy B. |   |   |   | M | 1830-09-11 | 1890-02-22 | 1890-02-26 | New York | 1-70-3 | S | Casket |   |
| 1005 | I | O'Brien | John S. |   |   |   | M | c1852 | 1890-08-13 | 1890-08-14 | Boston, Mass. | 1-5-1 | S | Casket |   |
| 1006 | I | Whitfield | Albert F. |   |   |   | M |   | 1890-08-29 | 1890-08-30 |   | 1-40-1 | S | Casket |   |
| 1007 | I | Henderson | William P. |   |   |   | M | 1859-00-00 | 1890-12-20 | 1890-12-22 | Illinois | 1-70-1 | S | Casket |   |
| 1008 | I | Murphy | James D. |   |   |   | M | 1844-00-00 |   | 1891-08-17 |   | 1-13-1 | S | Casket |   |
| 1009 | I | Jenkins | Leonard |   |   |   | M | 1842-07-00 | 1892-02-22 | 1892-02-25 | Iowa | 1-68-1 | S | Casket |   |
| 1010 | I | Lewis | Harriet |   |   |   | F | 1892-00-00 | 1892-07-13 | 1892-07-18 | Ballard, Wash. | 1-78-2 | S | Infant |   |
| 1011 | I | Sutton | Howard |   |   |   | M | 1890-00-00 |   | 1892-07-25 | Bellingham, Wash. | 1-78-1 | S | Casket |   |
| 1012 | I | Moen | Bjørg |   |   |   | F |   | 1892-07-27 | 1892-07-30 | Stavanger, Norway | 1-1-4 | S | Casket |   |
| 1013 | I | Davis | Mabel N. |   |   |   | F | 1890-09-24 | 1892-09-24 | 1892-09-26 |   | 1-2-4 | S | Casket |   |
| 1014 | I | Eng | Ying Jan | 伍英珍 |   |   | F | c1853 | 1892-11-17 | 1892-11-21 | Toisan, China | 1-1-6 | S | Casket |   |
| 1015 | I | Sjöberg | Ellen |   |   |   | F | c1858 | 1893-01-27 | 1893-01-30 | Umeå, Sweden | 1-78-3 | S | Casket |   |
| 1016 | I | Russell | Leonard |   |   |   | M | 1863-00-00 | 1893-02-14 | 1893-02-18 | Iowa | 1-71-2 | S | Casket |   |
| 1017 | I | Reed | Evelyn K. |   |   |   | F | 1808-12-00 | 1893-02-20 | 1893-02-24 | New York | 1-78-4 | S | Casket |   |
| 1018 | I | Köhler | Karl |   |   |   | M | c1850 | 1893-02-23 | 1893-02-25 | Köln, Germany | 1-1-2 | S | Casket |   |
| 1019 | I | Ellis | William |   |   |   | M | 1873-05-22 | 1893-03-04 | 1893-03-08 | Iowa | 1-41-6 | S | Casket | US Vols, Spanish-American War |
| 1020 | I | Tucker | William |   |   |   | M |   | 1893-03-31 | 1893-04-03 | Illinois | 1-41-2 | S | Casket |   |
| 1021 | I | Parker | Evelyn |   |   |   | F | 1833-11-13 | 1893-04-14 | 1893-04-15 |   | 2-42-6 | S | Casket |   |
| 1022 | I | Larsen | Søren |   |   |   | M | 1859-12-28 | 1893-04-22 | 1893-04-24 | Tromsø, Norway | 1-23-2 | S | Casket |   |
| 1023 | I | Mäki | Heikki |   |   |   | M | 1827-07-14 | 1893-05-06 | 1893-05-08 | Oulu, Finland | 2-7-1 | S | Casket |   |
| 1024 | I | Wiśniewski | Wacław |   |   |   | M | c1871 | 1893-05-16 | 1893-05-19 | Łódź, Poland | 1-1-3 | S | Casket |   |
| 1025 | I | Olsen | Bjørg |   |   |   | F | 1850-00-00 | 1893-06-11 | 1893-06-14 | Stavanger, Norway | 1-71-1 | S | Casket |   |
| 1026 | I | O'Brien | Catherine L. |   |   |   | F | 1870-01-00 | 1893-07-09 | 1893-07-13 |   | 1-87-2 | S | Casket |   |
| 1027 | I | Vogel | Wilhelm |   |   |   | M | 1893-04-02 | 1893-08-09 | 1893-08-10 | Seattle, Wash. | 2-47-3 | S | Infant |   |
| 1028 | I | Murphy | Catherine R. |   |   |   | F |   |   | 1893-08-21 | County Cork, Ireland | 1-?-? | S | Casket |   |
| 1029 | I | Smith | Roy A. |   |   |   | M | 1866-00-00 | 1893-10-06 | 1893-10-09 | Ohio | 1-66-1 | S | Casket |   |
| 1030 | I | Mäki | Toivo |   |   |   | M | c1868 | 1893-12-26 | 1893-12-27 | Vaasa, Finland | 1-71-3 | S | Casket |   |
| 1031 | I | Kołodziej | Bronisława |   |   |   | F | 1810-11-09 |   | 1894-02-19 | Kraków, Poland | A-62-6 | S | Casket |   |
| 1032 | I | Ødegård | Martin |   |   |   | M | 1839-09-24 | 1894-02-22 | 1894-02-24 | Trondheim, Norway | 2-42-7 | S | Casket |   |
| 1033 | I | MacDonald | Kathleen H. |   |   |   | F | 1840-10-28 | 1894-04-06 | 1894-04-09 |   | 1-87-3 | S | Casket |   |
| 1034 | I | Marušić | Ivan |   |   |   | M |   | 1894-04-11 | 1894-04-14 | Ballard, Wash. | A-62-1 | S | Casket |   |
| 1035 | I | Schröder | Hermann |   |   |   | M | 1817-12-19 | 1894-04-25 | 1894-04-27 | Hesse, Germany | 1-87-4 | S | Casket |   |
| 1036 | I | Parker | Edward |   |   |   | M | 1890-09-14 | 1894-04-27 | 1894-05-01 | Seattle, Wash. | 2-42-2 | S | Casket |   |
| 1037 | I | Vlahović | Ante |   |   |   | M | 1890-00-00 | 1894-05-17 | 1894-05-21 |   | 1-88-2 | S | Casket |   |
| 1038 | I | Heikkilä | Hilja |   |   |   | F | 1828-00-00 | 1894-05-29 | 1894-05-31 | Oulu, Finland | 1-1-1 | S | Casket |   |
| 1039 | I | Baker | Donald |   |   |   | M | c1853 | 1894-05-30 | 1894-06-04 | Iowa | A-36-1 | L | Casket |   |
| 1040 | I | Jenkins | Infant son |   |   |   | M | c1894 | 1894-07-09 | 1894-07-12 | Kansas | 1-68-3 | S | Infant |   |
| 1041 | I | O'Brien | Francis S. |   |   |   | M | 1863-03-00 |   | 1894-11-09 | Butte, Mont. | A-67-8 | S | Casket |   |
| 1042 | I | D'Ambrosio | Pietro |   |   |   | M | 1873-00-00 | 1894-11-22 | 1894-11-26 | Calabria, Italy | 2-42-3 | S | Casket |   |
| 1043 | I | Baker | Betty E. |   |   |   | F | 1824-03-04 | 1894-12-05 | 1894-12-07 | Iowa | A-36-5 | S | Casket |   |
| 1044 | I | Morgan | Betty |   |   |   | F | c1894 | 1894-12-20 | 1894-12-24 | Port Townsend, Wash. | 1-23-5 | S | Infant |   |
| 1045 | I | Keller | Evelyn |   |   |   | F | 1855-12-14 | 1895-01-19 | 1895-01-21 | England | 1-23-4 | S | Casket |   |
| 1046 | I | Marsh | Edith |   |   |   | F | c1837 | 1895-02-07 | 1895-02-09 | New York | 1-78-6 | S | Casket |   |
| 1047 | I | Taylor | Clarence |   |   |   | M |   |   |   | Bellingham, Wash. | 1-87-1 | S | Casket |   |
| 1048 | D | Carter | Samuel |   |   |   | M | 1816-00-00 | 1895-03-06 | 1895-03-09 |   | 1-10-2 | S | Casket |   |
| 1049 | I | Heikkilä | Toivo |   |   |   | M | 1853-08-09 |   | 1895-03-16 | Oulu, Finland | 1-10-5 | S | Casket |   |
| 1050 | I | Jørgensen | Olaf |   |   |   | M | 1845-09-19 | 1895-04-02 | 1895-04-05 | Bergen, Norway | 1-10-4 | S | Casket | GAR, Civil War |
| 1051 | I | Bjørnson | Ingvald |   |   |   | M | 1894-10-23 | 1895-04-26 | 1895-04-27 | Tacoma, Wash. | A-48-3 | S | Infant |   |
| 1052 | I | O'Brien | Nora |   |   |   | F | 1893-00-00 | 1895-05-22 | 1895-05-25 | County Mayo, Ireland | 1-5-3 | S | Casket |   |
| 1053 | I | Rønning | Ingvald |   |   |   | M |   | 1895-06-04 | 1895-06-07 | Trondheim, Norway | 1-78-5 | S | Casket |   |
| 1054 | I | Sullivan | Dennis L. |   |   |   | M | 1846-00-00 | 1895-06-09 | 1895-06-11 | Butte, Mont. | 1-19-1 | S | Casket |   |
| 1055 | I | Lahti | Hilja |   |   |   | F | 1895-06-17 | 1895-07-06 | 1895-07-09 |   | A-62-4 | S | Infant |   |
| 1056 | I | Sutton | Clarence T. |   |   |   | M | 1871-07-10 | 1895-09-10 | 1895-09-13 |   | 2-61-2 | S | Casket |   |
| 1057 | I | Bjørnson | Søren |   |   |   | M | 1847-01-03 | 1895-09-15 | 1895-09-17 | Tromsø, Norway | 1-41-1 | S | Casket |   |
| 1058 | I | Porter | Harriet R. |   |   |   | F | 1839-00-00 | 1895-09-14 | 1895-09-18 | Wisconsin | 2-42-5 | S | Casket |   |
| 1059 | I | Wallace | Arthur M. |   |   |   | M | 1859-12-12 | 1895-09-26 | 1895-09-28 | England | 1-71-5 | S | Casket |   |

… (3,390 more rows and more columns in the original file)

## register\_field\_notes.docx

[Open the file](inputs/register_field_notes.docx) · Word document, 37 KB

#### Register export: field notes

Josiah Simpson, Records Clerk. Last revised 12 January 2026.

The export is a comma-separated text file in UTF-8 with one line for each entry in the burial register. The register began as hand-written burial books in 1889. They were keyed in 2008 and 2009 and the system has been kept up since. The export leaves nothing out, so please treat the file as an office document.

| Field                            | Meaning                                                                                                                                                                                                                                                                                                  |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RegNo                            | Register number. Given in order as entries are made and never used again. The old web site used the same number.                                                                                                                                                                                         |
| Status                           | One letter. See the list below.                                                                                                                                                                                                                                                                          |
| Surname, GivenNames              | From the burial book, or as cut on the stone where the entry was checked against the stone.                                                                                                                                                                                                              |
| NameOriginalScript               | Japanese or Chinese characters, where we have them.                                                                                                                                                                                                                                                      |
| MaidenName, OtherNames           | As reported by the family or found on papers.                                                                                                                                                                                                                                                            |
| Sex                              | M or F.                                                                                                                                                                                                                                                                                                  |
| BirthDate, DeathDate, BurialDate | Year-month-day. 00 stands for a month or day not known. A letter c before a year means about. Blank means not recorded.                                                                                                                                                                                  |
| Birthplace                       | As written at the time.                                                                                                                                                                                                                                                                                  |
| LocRef                           | Section-lot-grave. A question mark stands for a part not known. CG is the Cremation Garden, where the second number is the plot and the third the place. Entries taken from the burial books before the 1931 resurvey may still carry the old section letter. They are being changed as we come to them. |
| Depth                            | Where two people share a grave: L lower, U upper. S for a single grave.                                                                                                                                                                                                                                  |
| Kind                             | Casket, Cremated or Infant.                                                                                                                                                                                                                                                                              |
| Military                         | Service, where known.                                                                                                                                                                                                                                                                                    |
| CauseOfDeath, NextOfKin          | From the permit and the arrangement sheet.                                                                                                                                                                                                                                                               |
| DeedNo                           | Deed of right to the lot or grave. The year is the year of purchase.                                                                                                                                                                                                                                     |
| PermitNo                         | Burial permit, required since 1907. Two-digit year, then number. Some early ones are lost.                                                                                                                                                                                                               |
| FuneralHome                      | Who brought the person to us.                                                                                                                                                                                                                                                                            |
| Remarks                          | Staff notes.                                                                                                                                                                                                                                                                                             |
| Updated                          | Date of the last change. 2009-03-02 is the day the keyed books were loaded.                                                                                                                                                                                                                              |

##### Status

| Code | Meaning                                                                                                       |
|------|---------------------------------------------------------------------------------------------------------------|
| I    | Interred. Casket or ashes in a grave. This is the code the system gives a new entry unless another is chosen. |
| C    | Cremated remains, in the Cremation Garden or in a grave.                                                      |
| R    | Reserved. Right bought, place not used.                                                                       |
| D    | Disinterred. Remains removed from the grounds. LocRef is where the grave was.                                 |
| M    | Memorial only. A stone, no remains.                                                                           |
| V    | Void. Entry made in error.                                                                                    |
| X    | Withheld from the public at the family's request.                                                             |

##### Marker survey of 2011

In the summer of 2011 volunteers read stones in the older sections and added an entry for any they could not find in the register. They worked from the stones and the current plat. These entries have "Marker survey 2011" in Remarks.

## resurvey\_certificate\_1931.pdf

[Open the file](inputs/resurvey_certificate_1931.pdf) · PDF, 3 KB

```
CERTIFICATE OF RESURVEY
HALLER RIDGE CEMETERY, KING COUNTY, WASHINGTON
(Typed copy. Original in vault, Book 3, folio 88.)
I, the undersigned, a Licensed Land Surveyor of the State of Washington, do
certify that between the 4th day of May and the 26th day of June, 1931, at the
instance of the Trustees, I resurveyed the older ground of the said Cemetery
and set new corner stones at every lot, and that from the 1st day of July,
1931, the lettered Sections are abolished and the ground is known by numbered
Sections as here set out.
FORMER SECTION A, seventy-two lots of eight graves, is now Section 2. Lots 1
to 36 keep their numbers. The lots from 37 to 72 were laid out in the contrary
direction and are renumbered to run with the rest, so that former Lot 37 is
now Lot 72, former Lot 38 is now Lot 71, and so on to former Lot 72, which is
now Lot 37. The graves within each lot keep their numbers.
FORMER SECTION B, sixty lots of eight graves, is now Section 3. The whole
Section is renumbered from the other corner, so that former Lot 1 is now Lot
60 and former Lot 60 is now Lot 1. The graves in Section B were numbered from
the east end of the lot. They are now numbered from the west end, as
elsewhere, so that former Grave 1 is now Grave 8 and former Grave 8 is now
Grave 1.
FORMER SECTION C, forty-eight lots of four graves, is joined to Section 5, the
ground west of it, and takes the numbers following. One hundred is added to
each lot number, so that former Lot 1 is now Section 5, Lot 101. The graves
keep their numbers.
Section 1 was never lettered and is not altered. Section 4 was opened after
the lettered Sections and is not altered; its graves are numbered from the
east end of the lot, by direction of the Superintendent then in charge, and
the Trustees do not wish this disturbed.
The Sexton is to enter the new numbers in the Register against each grave as
occasion allows. The burial books written up before this date will continue to
show the former letters.
Witness my hand and seal this 30th day of June, 1931.
(signed)  H. T. ALDERSON
Licensed Land Surveyor No. 1187
Copy typed from the original by the Records Office, 14 August 1968. Scanned 2019.
```

## typefaces.zip

[Open the file](inputs/typefaces.zip) · ZIP archive, 398 KB

```
EBGaramond12-Regular.otf  (422,280 bytes)
EBGaramond12-Italic.otf  (299,152 bytes)
OFL.txt  (4,162 bytes)
```

## web\_hosting\_and\_requirements.pdf

[Open the file](inputs/web_hosting_and_requirements.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
A. Harper, IT. Version 3, 1 September 2026
Page 1
Haller Ridge Memorial Association, Information Technology
Web Hosting and Technical Requirements
Prepared by Andrew Harper. Version 3, 1 September 2026. Replaces the notes for the old Windows web server,
which closes on 30 October 2026.
1. The host
The new site will be at https://www.hallerridge.org on the Community plan of Rainier Static Hosting.
The terms below are the host's. They cannot be varied on this plan.
Item
Provided
Server
Apache 2.4 on Linux. Files are served as they are stored. No PHP, CGI, database or other
program can be run.
Allowance
1,000 files and 100 MB in total, counting everything under the web root.
.htaccess
One file at the web root, 32 KB at most. mod_rewrite, mod_alias, mod_headers, mod_expires,
mod_mime and mod_deflate directives are accepted. Anything that Apache permits only in the
main server configuration is not available.
Compression
Already on for text/html, text/css and text/javascript.
Security header
Sent by the host with every response:
Content-Security-Policy: default-src 'none'; script-src 'self'; style-src
'self'; img-src 'self'; font-src 'self'; connect-src 'self'; form-action
'self'; base-uri 'none'; frame-ancestors 'none'
It is set after .htaccess is read and cannot be removed or changed.
Forms
The host accepts an ordinary POST to /forms/send and e-mails the fields. Required hidden
fields: form_id with the value HRMA-RECORDS, and return_to with the path of the page to
show afterwards. A field named email becomes the reply address. Messages go to
records@hallerridge.org. Attachments are refused.
2. What we require
2.1  The site meets WCAG 2.2 at Level AA. The Association has undertaken this in its grant from the
county heritage fund.
2.2  About six visitors in ten use a telephone, many of them standing in the grounds, where the signal is
poor. No page may need more than 350 KB over the network on a first visit, everything included.
2.3  It works in the current versions of Chrome, Edge, Firefox and Safari, and on a telephone screen 360
pixels wide.
2.4  The terminals in the public library's genealogy room block all scripts. Every published entry must be
within reach there and readable there.
2.5  No cookies, no visitor tracking, nothing loaded from another company's server.

--- page 2 of 2 ---
A. Harper, IT. Version 3, 1 September 2026
Page 2
3. Old addresses
The old site ran on Windows IIS at the same domain name. The file legacy_addresses.csv lists every
address that brought a visitor from another site in the twelve months to August, with counts. Single
entries were at burial.asp with the register number as the id. On the new host the old addresses should
reach the right page without the visitor having to search again. Search engines should learn that the
move is permanent.
4. Quarterly rebuild
Josiah Simpson exports the register each quarter in the same layout. I will put the new file in place of the
old one and run one command on my office PC, which has Python 3.11 and nothing else installed. The
grounds drawing changes only every few years and the page copy seldom, so those may be prepared
beforehand. Decisions made about particular entries this time should hold at the next rebuild. If the new
file contains something the program cannot settle, it should say so plainly.
5. Upload
I copy the contents of the folder named site to the web root by SFTP. Please do not put anything in that
folder which is not meant for the public.
```

## web\_site\_copy.docx

[Open the file](inputs/web_site_copy.docx) · Word document, 39 KB

#### Web site copy

Approved by Martha Freeman, 2 September 2026. Prepared by Guadalupe Sandoval. Headings show the page. Short linking text, labels, instructions and error messages may be written as needed in the same voice.

#### Home

Haller Ridge Cemetery has been a burial ground since 1889. It lies on fourteen acres of high ground in north Seattle and is cared for by a nonprofit association. Anyone may walk here, and anyone may search our register.

Find a grave. The register holds the names of those buried here from 1889 to the present. Search by any part of a name.

Come and visit. The grounds are open every day of the year.

Make arrangements. Our family services staff will see you the same day if there has been a death.

#### Find a grave

Type a surname, a given name or both. If you do not find the person, try fewer letters or an earlier form of the name. Spelling changed as families settled here, and the clerks who kept the burial books wrote what they heard.

Each entry gives the place in the grounds. If you need help at the cemetery, stop at the office by the main gate with the name or the register number and we will walk you there.

#### Visiting

##### Hours

| Grounds, April to September        | 8:00 a.m. to 8:00 p.m. daily |
|------------------------------------|------------------------------|
| Grounds, October to March          | 8:00 a.m. to 5:00 p.m. daily |
| Office, Monday to Friday           | 9:00 a.m. to 4:30 p.m.       |
| Office, Saturday                   | 10:00 a.m. to 2:00 p.m.      |
| Office, Sunday and public holidays | Closed                       |

##### Getting here

The cemetery is at 2100 Haller Ridge Way North, Seattle, WA 98133. Cars enter by the main gate on the south side, where Chapel Drive begins. People on foot may also use the east gate at the end of Cedar Lane. The west gate is kept locked and is for service vehicles only.

You may park along Chapel Drive and Lake Road with two wheels on the verge. Please do not park on Cedar Lane during a funeral.

##### Getting about

Chapel Drive, Cedar Lane and Lake Road are paved. The Garden Path to the Cremation Garden is firm gravel without steps. Founders Walk is grass and is soft from November to March. The ground between graves is uneven everywhere. The office has a wheelchair that you may borrow without charge. Restrooms are beside the office and are open during office hours.

##### In the grounds

Dogs are welcome on a leash. Bicycles may be ridden on the roads. Please keep to the edge of the road when a funeral is passing. Water spigots are marked on the map and run from March to November.

#### Flowers and decorations

Fresh flowers may be left at any time. Use the cone set in the ground beside the stone if there is one, or ask for one at the office. Glass is not allowed, because it breaks under the mowers and cuts people.

- Artificial flowers are welcome from October 1 to March 15.

- Holiday wreaths may be placed from December 1 and are cleared after January 15.

- Flags are placed on veterans' graves by volunteers in the week before Memorial Day and are collected the week after.

- Grounds staff clear all decorations twice a year, in the third week of March and the third week of September. Please take home anything you wish to keep.

- Planting in the ground needs the superintendent's permission. Please telephone first.

#### Making arrangements

##### If someone has died

Telephone 206-555-0142 at any hour. Outside office hours your call is answered by a member of our staff. You do not need to have decided anything before you call.

##### Buying a place

Graves are available in Section 7 and places in the Cremation Garden. Sections 1 to 6 are fully sold, although families who hold lots there may have places remaining. We will look this up for you.

A price list is given to anyone who asks, in person, by telephone or by letter, and without any obligation.

##### The chapel

The chapel at the head of Chapel Drive seats eighty. It was built in 1926 and is open to families of any faith or of none. It may be used for a service whether or not the burial is here.

#### Family history

The register is the best place to begin. The office also holds the burial books from 1889, deeds and lot cards. We will look in these for you free of charge and reply within ten working days. We are sorry that the books cannot be handled by visitors.

If an entry is wrong, please tell us. We correct the register whenever we can confirm the facts.

Request form. Ask for: your name; your e-mail address; your telephone number if you wish; the name of the person you are asking about; the register number if known; your question. After sending, thank the writer and say that a reply will come within ten working days.

#### History

The first burial here was made in the autumn of 1889, a few months after the great fire in Seattle, when a group of north-end families bought a logged-over ridge from a timber company. They laid out Section 1 with a chain and compass and planted the sequoia that still stands beside Founders Walk.

The ground filled with the people who built the mills, the canneries and the fishing fleet. Many had come from Norway, Sweden, Iceland and Finland, others from Croatia, Poland, Italy, Ireland, Japan and China. From the start the Association sold lots to anyone who asked, which was not true of every cemetery in the city.

The influenza of 1918 brought more burials in ten weeks than the Association had seen in some whole years. Section 4 was opened that autumn.

In 1931 the Trustees had the older ground surveyed again. The lettered sections were given numbers, and new corner stones were set. The chapel had been finished five years before. Section 7 followed in 1951 and the Cremation Garden in 1984.

A number of the stones mark no grave. They remember fishermen whose boats did not come back from Alaska, and soldiers and sailors who were lost abroad.

The Association remains a nonprofit body governed by nine trustees. Income from the sale of graves goes into a fund that pays for the care of the grounds in perpetuity.

#### Contact

Haller Ridge Memorial Association, 2100 Haller Ridge Way North, Seattle, WA 98133

Telephone 206-555-0142, at any hour

General: office@hallerridge.org

Family services: Guadalupe Sandoval, families@hallerridge.org

Records: Josiah Simpson, records@hallerridge.org

Grounds: Jorge Rivera, grounds@hallerridge.org

#### Privacy

This site sets no cookies and does not record who visits. If you send us the request form we use what you write to answer you and for nothing else. We keep it for one year.

We publish the register under a policy adopted by our trustees. If you are a member of the family and have a concern about an entry, please write to the Records Office.

#### Page not found

There is no page at this address. You may search the register, look at the map, or telephone the office at 206-555-0142.
