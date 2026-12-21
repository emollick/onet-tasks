# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FR-26-003\_North\_Meadow\_Field\_Report.docx

[Open the file](inputs/FR-26-003_North_Meadow_Field_Report.docx) · Word document, 40 KB

#### Field Report: North Meadow topographic survey

| **Site**        | North Meadow, Pelham Park Zoo, Bronx, NY (between Service Drive C and the north perimeter fence) |
|-----------------|--------------------------------------------------------------------------------------------------|
| **Project**     | SP-26-014                                                                                        |
| **Crew**        | Emeka Shaw, party chief; Bobby Duncan, instrument                                                |
| **Field dates** | January 13, 14 and 20, 2026                                                                      |
| **Field books** | FB 118, pp. 22–37                                                                                |
| **Conditions**  | 28–36 °F, frozen ground, patchy snow under 1 in. Rod set through snow to ground.                 |
| **Data file**   | NorthMeadow_PNEZD.csv (473 points, exported January 21)                                          |

##### 1. Datum and control

Horizontal: NAD 83(2011), New York State Plane, Long Island Zone (3104), US survey feet. Vertical: NAVD 88 (GEOID18), US survey feet. All coordinates in the file are grid values. Nothing needs scaling or shifting.

| **Point** | **Northing** | **Easting**   | **Elevation** | **Description**                                    |
|-----------|--------------|---------------|---------------|----------------------------------------------------|
| CP-1      | 255,476.183  | 1,028,816.417 | 35.92         | 5/8 in. rebar w/ HZS cap, north of drive, west end |
| CP-2      | 255,486.741  | 1,029,058.292 | 31.04         | 5/8 in. rebar w/ HZS cap, north of drive           |
| CP-3      | 255,671.508  | 1,028,852.836 | 42.03         | 5/8 in. rebar w/ HZS cap, NW corner of meadow      |
| CP-4      | 255,488.379  | 1,029,207.064 | 30.86         | 5/8 in. rebar w/ HZS cap, east of brook            |

CP-1 and CP-3 from 180-epoch RTN occupations, two sessions each, agreeing within 0.04 ft H and 0.06 ft V. CP-2 and CP-4 by traverse with closed levels from CP-1 (loop closure 0.02 ft). Backsight checks at each setup were within 0.03 ft H and 0.02 ft V. The site benchmark is CP-1.

##### 2. What was shot, in file order

| **Points** | **What**                                                                           |
|------------|------------------------------------------------------------------------------------|
| 1–4        | Control                                                                            |
| 101–160    | Service Drive C: edges of pavement and centerline (asphalt, crowned)               |
| 161–185    | Stone retaining wall, top and base; keeper tool shed corners and door sill         |
| 186–198    | Light poles, hydrant, valve, catch basins, sewer manhole, electric handhole, signs |
| 199–263    | Brook: flowline, top of both banks, culvert inverts, toe of the drive embankment   |
| 264–289    | Gravel path, both edges                                                            |
| 290–300    | Chain-link perimeter fence, 6 ft high                                              |
| 301–528    | Rock shots on the knoll, then ground shots                                         |
| 529–555    | Trees 6 in. DBH and up, outside the woods                                          |
| 601–614    | Check shots                                                                        |

The file is comma-delimited with no header row: point number, northing, easting, elevation, description. Linework runs in point order within each string. See Field_Code_List.xlsx for codes.

##### 3. Read this before you build the surface

- Points 424 through 430: we ran the rod up to 8.00 to see over the brush and the controller was still set at 6.00. The file elevations on these 7 shots are 2.00 ft too high. I had already exported when I caught it, so the file still has them wrong. Take 2.00 ft off each one. The rod was back at 6.00 from point 431 on.

- Point 347: the rod slipped. Discard it. Point 348 is the re-shot.

- Points 601–614 were shot on January 20 from a different setup to test the finished surface. Keep them out of it.

- The top-of-wall string (WT1) is at the upper ground line, so the wall is flush with grade on the uphill side. WB1 is ground at the base. The wall tapers to nothing at both ends.

- The fence carries straight across the brook between points 297 and 298. There is no post in the channel.

##### 4. Mapping limits

Shots run 5 to 10 ft past the limits all round so that contours can be clipped cleanly. Map only to this line. It is a mapping limit, not a property line.

| **Corner** | **Northing** | **Easting** |
|------------|--------------|-------------|
| A          | 255,410      | 1,028,810   |
| B          | 255,410      | 1,029,230   |
| C          | 255,650      | 1,029,230   |
| D          | 255,690      | 1,029,170   |
| E          | 255,690      | 1,028,810   |

##### 5. Not shot: take these from the orthophoto

- Edge of the woods (canopy line) east of the brook.

- Dirt foot trail from the gravel path up to the knoll.

- Limits of exposed rock on the knoll. There are two areas.

The ortho (NorthMeadow_ortho_2025-09-18.jpg with .jgw) was flown leaf-on on September 18, 2025 by Palisade Aerial Mapping. It has 0.25 ft pixels on the same State Plane grid. CP-1 to CP-4 were paneled for the flight and show as white crosses. Panel centers scale within 0.2 ft of the ground values. Nothing on the ground has changed since.

##### 6. Thin ground coverage

Greenbrier in the woods kept us to a handful of openings inside the area below. We would not stand behind one-foot contours there, so show them as approximate.

| **Corner** | **Northing** | **Easting** |
|------------|--------------|-------------|
| SW         | 255,572      | 1,029,192   |
| SE         | 255,572      | 1,029,230   |
| NE         | 255,646      | 1,029,230   |
| NW         | 255,646      | 1,029,192   |

##### 7. Other notes

- Culvert under the drive is a single 24 in. RCP, straight between the two inverts shot. No headwalls.

- Catch basins on the drive (points 193 and 194) were full of ice and the sewer manhole lid (195) was frozen in. Rims only, no inverts or pipe directions.

- No utility mark-out was done. Nothing underground was located apart from the culvert.

- The low spot west of the gravel path has no drain or outlet that we could find. Bobby shot it tighter than the rest. Groundskeeping says it holds water in spring.

- Trees inside the woods were not located.

Emeka Shaw, Party Chief  
January 22, 2026

## Field\_Code\_List.xlsx

[Open the file](inputs/Field_Code_List.xlsx) · Excel workbook, 9 KB

**Sheet: Codes**

| Code | Feature | Type | Use in surface | DXF layer | Color (ACI) | Linetype | Lineweight (mm) | How it is shot / drawn |
|---|---|---|---|---|---|---|---|---|
| CP-n | Survey control point | Point | No | V-CTRL | 1 | — | 0.35 | Triangle with dot; label name and elevation |
| EP | Edge of pavement | Line | Breakline | V-ROAD-ASPH | 8 | Continuous | 0.35 | Pavement surface at edge |
| CL | Centerline / crown of road | Line | Breakline | V-ROAD-CNTR | 8 | CENTER | 0.18 | At crown |
| GP | Gravel path edge | Line | Breakline | V-PATH-GRVL | 34 | DASHED | 0.25 | At edge of gravel |
| WT | Wall, top | Line | Breakline | V-WALL | 6 | Continuous | 0.5 | Upper ground line at back of wall |
| WB | Wall, base | Line | Breakline | V-WALL | 6 | Continuous | 0.25 | Ground at face of wall |
| BLD | Building corner | Line, closed | Spot elevation | V-BLDG | 7 | Continuous | 0.5 | Ground at corner. Draw outline; no contours inside |
| FF | Finished floor | Point | No | V-BLDG-TEXT | 7 | — | 0.25 | At door sill. Label FF and elevation |
| FL | Flowline of brook or ditch | Line | Breakline | V-WATR-FLOW | 5 | DASHDOT | 0.35 | Bottom of channel, strung downstream. Add flow arrow |
| TB | Top of bank | Line | Breakline | V-TOPO-BRKL | 42 | DASHED | 0.18 | Break at top of channel side |
| TOE | Toe of slope | Line | Breakline | V-TOPO-BRKL | 42 | DASHED | 0.18 | Break at bottom of embankment |
| INV | Pipe invert | Point | No | V-STRM | 3 | — | 0.35 | Size and material in the description. Label elevation |
| CB | Catch basin | Point | No | V-STRM | 3 | — | 0.35 | Center of grate. Square, 2 ft. Label rim |
| SMH | Sanitary sewer manhole | Point | No | V-SSWR | 3 | — | 0.35 | Center of lid. Circle with S. Label rim |
| HYD | Fire hydrant | Point | No | V-WATR-UTIL | 140 | — | 0.35 | Center of barrel, ground at flange |
| WV | Water valve | Point | No | V-WATR-UTIL | 140 | — | 0.25 | Box lid |
| LP | Light pole | Point | No | V-POWR | 2 | — | 0.25 | Center at ground |
| EHH | Electric handhole | Point | No | V-POWR | 2 | — | 0.25 | Center of lid |
| SN | Sign | Point | No | V-SITE-SIGN | 7 | — | 0.18 | Post |
| FN | Fence, chain-link | Line | Spot elevation | V-SITE-FENC | 7 | FENCE (x) | 0.25 | Ground at post. Not a breakline |
| TR | Tree | Point | No | V-VEGE-TREE | 94 | — | 0.18 | TR, trunk DBH in inches, species. Label e.g. 24" RO |
| RK | Top of exposed rock | Point | Spot elevation | V-NODE | 9 | — | 0.18 | Rock surface |
| GS | Ground shot | Point | Spot elevation | V-NODE | 9 | — | 0.18 | Natural ground |
| CHK | Check shot | Point | No | V-NODE-CHCK | 9 | — | 0.18 | Accuracy test only. Not plotted |

**Sheet: Linework**

| Entry | Meaning |
|---|---|
| EP1, EP2 … | Code plus string number. Each number is its own line. |
| B | Begin string (EP1 B) |
| E | End string (EP1 E) |
| C | Last point. Close back to the first (BLD1 C) |
| no suffix | Continue the string in point order |
| RIM | Elevation is the rim or grate |
| INV 24RCP IN / OUT | Invert, 24 in. reinforced concrete pipe, upstream / downstream end |

**Sheet: Tree species**

| Abbrev. | Common name | Botanical name |
|---|---|---|
| BC | Black cherry | Prunus serotina |
| HL | Honeylocust | Gleditsia triacanthos |
| PO | Pin oak | Quercus palustris |
| RM | Red maple | Acer rubrum |
| RO | Northern red oak | Quercus rubra |
| SG | Sweetgum | Liquidambar styraciflua |
| SY | American sycamore | Platanus occidentalis |
| TT | Tulip tree | Liriodendron tulipifera |
| WO | White oak | Quercus alba |

## MS-07\_Topographic\_Base\_Map\_Standard.pdf

[Open the file](inputs/MS-07_Topographic_Base_Map_Standard.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Hutchinson Zoological Society  |  Mapping & Survey  |  MS-07 Rev. 4
Page 1
MS-07 Topographic Base Maps, 1" = 20' to 1" = 50'
Mapping & Survey drafting standard. Revision 4, June 2024. Owner: Mason Soto, Mapping Manager.
1. Sheet and scale
ARCH D, 36 x 24 in., landscape, one sheet where the site fits. Grid north up. Use 1" = 20' for sites under 4 acres.
Map panel on the left, a 6 in. information strip down the right side. Margins 1.5 in. at the left (binding) edge and 0.5
in. elsewhere.
Map title
Legend
N arrow, scale
Control table
Notes
Title block
Map panel, 28 x 23 in.
Figure 1. Sheet layout. Heights of the boxes in the strip are a guide; adjust to fit.
2. Surface
•
Build a triangulated surface from the codes marked Breakline or Spot elevation in the field code list. Enforce
every breakline.
•
Leave out check shots, control, and anything marked No.
•
Read the field report first and apply its corrections. Say in the sheet notes which points were corrected or
dropped.
3. Contours
•
Interval 1 ft at 1" = 20' and 1" = 30'; 2 ft at smaller scales. Every fifth contour (elevations divisible by 5) is an
index contour.
•
Label index contours in line, reading uphill, no more than about 8 in. apart along the line. Label intermediates
where the ground is flat enough that the reader would otherwise have to count.
•
Closed lows take depression contours, with ticks on the downhill side, and a spot elevation at the bottom.
•
Where the field report calls ground coverage thin, dash the contours and say so in the legend and notes.
•
Contours stop at building outlines and at the mapping limits. At retaining walls they run to the wall and stop.
•
Light smoothing is fine if contours still honor the shots and breaklines and never cross or touch one another
away from walls.
4. Spot elevations
•
To 0.1 ft on natural ground. To 0.01 ft on pavement, walls, floors, rims and inverts.
•
Always show: summits, bottoms of closed lows, road centerline at about 50 ft, both ends and the highest part of
walls (TW and BW), building corners and finished floor, rims and inverts.
•
Elsewhere, enough that no 2 x 2 in. patch of open ground on the sheet is without one. Do not plot every shot.
5. Planimetric detail and symbols
Layers, colors, linetypes and weights for surveyed features are in the field code list. The rest are below. Trees get a
trunk symbol and a label with DBH and species. Plotted text is 0.08 in. high at least. Labels do not sit on top of one
another or on heavy linework.

--- page 2 of 2 ---
Hutchinson Zoological Society  |  Mapping & Survey  |  MS-07 Rev. 4
Page 2
Feature
DXF layer
ACI
Linetype
mm
Sample
Index contour
V-TOPO-MAJR
34
Continuous
0.35
Intermediate contour
V-TOPO-MINR
32
Continuous
0.18
Depression contour
V-TOPO-DEPR
34
Continuous + ticks
0.25
Approximate contour, index or
intermediate
V-TOPO-APRX
32
DASHED
0.18 /
0.35
Spot elevation and label
V-TOPO-SPOT
7
—
0.18
Edge of woods (canopy)
V-VEGE-WOOD
94
Scalloped line
0.25
Foot trail, unimproved
V-PATH-FOOT
34
DASHED (short)
0.18
Limit of exposed rock
V-TOPO-ROCK
8
Continuous, stippled
or hatched
0.25
Culvert pipe
V-STRM
3
HIDDEN
0.35
Mapping limits
V-ANNO-LIMT
6
PHANTOM
0.35
Grid ticks and labels
V-ANNO-GRID
8
Continuous
0.13
Text and labels not listed
elsewhere
V-ANNO-TEXT
7
—
0.18
Border, strip and title block
V-ANNO-TTLB
7
Continuous
0.50
6. What the sheet carries
•
Map title, site name, and "Existing Conditions Topographic Map".
•
Legend of the symbols used on this sheet.
•
Grid north arrow, graphic scale bar, written scale. State Plane grid ticks every 100 ft with coordinates labeled at
the margin.
•
Control table: point, northing, easting, elevation.
•
Notes: datums, zone and units; survey dates and crew; photo source, date and what was taken from it; contour
interval; thin-coverage statement; accuracy statement; points corrected or dropped; what was not located.
Always include: "Prepared for in-house planning. Not a boundary survey. Underground utilities are not shown
unless noted."
•
Title block: Hutchinson Zoological Society, Mapping & Survey; map number; project number; prepared for; scale;
date; sheet number; "Drawn by: Mapping & Survey"; "Checked by:" left blank for the reviewer.
7. Accuracy
Compare the finished surface with the check shots. The vertical RMSE must be 0.33 ft or better for a 1 ft interval.
Print the result on the sheet: "Vertical accuracy: RMSEz = ___ ft, tested against ___ independent check shots."
8. Files
•
PDF: full size, vector, so that it scales correctly when printed at 100%. Name: map number, site, "Topo", as in
MS-2025-31_BirdHouseLawn_Topo.pdf.
•
DXF: same name. AutoCAD 2013 format or later, units US survey feet, model space at true State Plane
coordinates (no shift, no rotation). Contours are polylines carrying their elevation. Surveyed points used in the
surface go on V-NODE at their elevations. The border and strip may be in paper space or left out of the DXF.
```

## NorthMeadow\_PNEZD.csv

[Open the file](inputs/NorthMeadow_PNEZD.csv) · CSV table, 18 KB

| 1 | 255476.183 | 1028816.417 | 35.92 | CP-1 |
|---|---|---|---|---|
| 2 | 255486.741 | 1029058.292 | 31.04 | CP-2 |
| 3 | 255671.508 | 1028852.836 | 42.03 | CP-3 |
| 4 | 255488.379 | 1029207.064 | 30.86 | CP-4 |
| 101 | 255460.059 | 1028800.056 | 35.39 | EP1 B |
| 102 | 255461.674 | 1028823.989 | 34.88 | EP1 |
| 103 | 255463.607 | 1028849.040 | 34.29 | EP1 |
| 104 | 255465.263 | 1028875.056 | 33.71 | EP1 |
| 105 | 255466.664 | 1028900.012 | 33.18 | EP1 |
| 106 | 255467.747 | 1028924.043 | 32.59 | EP1 |
| 107 | 255468.546 | 1028949.962 | 32.04 | EP1 |
| 108 | 255468.963 | 1028975.048 | 31.47 | EP1 |
| 109 | 255469.006 | 1028999.140 | 30.92 | EP1 |
| 110 | 255468.567 | 1029024.958 | 30.33 | EP1 |
| 111 | 255467.901 | 1029050.018 | 29.77 | EP1 |
| 112 | 255466.887 | 1029073.941 | 29.25 | EP1 |
| 113 | 255465.467 | 1029099.003 | 28.77 | EP1 |
| 114 | 255464.033 | 1029120.046 | 28.50 | EP1 |
| 115 | 255462.581 | 1029141.994 | 28.36 | EP1 |
| 116 | 255461.245 | 1029161.085 | 28.32 | EP1 |
| 117 | 255459.781 | 1029179.993 | 28.39 | EP1 |
| 118 | 255458.210 | 1029200.957 | 28.55 | EP1 |
| 119 | 255456.629 | 1029221.998 | 28.82 | EP1 |
| 120 | 255455.509 | 1029240.025 | 29.13 | EP1 E |
| 121 | 255445.524 | 1029239.855 | 29.34 | CL1 B |
| 122 | 255446.749 | 1029222.051 | 29.04 | CL1 |
| 123 | 255448.136 | 1029201.003 | 28.75 | CL1 |
| 124 | 255449.795 | 1029179.997 | 28.57 | CL1 |
| 125 | 255451.201 | 1029160.906 | 28.54 | CL1 |
| 126 | 255452.598 | 1029141.972 | 28.56 | CL1 |
| 127 | 255454.124 | 1029119.968 | 28.71 | CL1 |
| 128 | 255455.401 | 1029099.112 | 29.01 | CL1 |
| 129 | 255456.835 | 1029074.100 | 29.45 | CL1 |
| 130 | 255457.933 | 1029050.002 | 29.97 | CL1 |
| 131 | 255458.558 | 1029025.093 | 30.54 | CL1 |
| 132 | 255458.951 | 1028998.895 | 31.12 | CL1 |
| 133 | 255458.871 | 1028974.959 | 31.66 | CL1 |
| 134 | 255458.651 | 1028950.034 | 32.22 | CL1 |
| 135 | 255457.759 | 1028923.957 | 32.81 | CL1 |
| 136 | 255456.675 | 1028899.960 | 33.36 | CL1 |
| 137 | 255455.309 | 1028874.947 | 33.91 | CL1 |
| 138 | 255453.668 | 1028849.038 | 34.49 | CL1 |
| 139 | 255451.744 | 1028823.982 | 35.06 | CL1 |
| 140 | 255450.043 | 1028800.054 | 35.59 | CL1 E |
| 141 | 255439.967 | 1028799.967 | 35.39 | EP2 B |
| 142 | 255441.824 | 1028824.006 | 34.87 | EP2 |
| 143 | 255443.638 | 1028848.984 | 34.31 | EP2 |
| 144 | 255445.104 | 1028874.943 | 33.71 | EP2 |
| 145 | 255446.653 | 1028900.025 | 33.14 | EP2 |
| 146 | 255447.828 | 1028923.959 | 32.60 | EP2 |
| 147 | 255448.618 | 1028950.046 | 32.02 | EP2 |
| 148 | 255448.904 | 1028975.038 | 31.48 | EP2 |
| 149 | 255449.000 | 1028998.980 | 30.93 | EP2 |
| 150 | 255448.546 | 1029024.926 | 30.33 | EP2 |
| 151 | 255447.792 | 1029050.032 | 29.78 | EP2 |
| 152 | 255446.770 | 1029073.951 | 29.23 | EP2 |
| 153 | 255445.384 | 1029098.960 | 28.79 | EP2 |
| 154 | 255444.138 | 1029120.041 | 28.52 | EP2 |
| 155 | 255442.566 | 1029141.970 | 28.37 | EP2 |
| 156 | 255441.145 | 1029160.956 | 28.33 | EP2 |

… (413 more rows in the original file)

## NorthMeadow\_ortho\_2025-09-18.jgw

[Open the file](inputs/NorthMeadow_ortho_2025-09-18.jgw) · JGW file, 1 KB

```
0.2500000000
0.0000000000
0.0000000000
-0.2500000000
1028780.1250
255714.8750
```

## NorthMeadow\_ortho\_2025-09-18.jpg

[Open the file](inputs/NorthMeadow_ortho_2025-09-18.jpg) · picture, 374 KB

Picture, 1920 x 1320 pixels (374 KB).
