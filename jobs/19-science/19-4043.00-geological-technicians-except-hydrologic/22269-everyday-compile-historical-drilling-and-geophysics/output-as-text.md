# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STN\_Historical\_Data.xlsx

[Open the file](output/STN_Historical_Data.xlsx) · Excel workbook, 33 KB

**Sheet: ReadMe**

| Blue Oak Exploration Company - historical data template |   |
|---|---|
| Project | Stenner (STN), Calaveras County, CA |
| Coordinates | UTM Zone 10N, NAD83, metres, one decimal. Elevation in metres, NAVD88. |
| Old grids | Fit the mine grid to UTM with the four grid points in the control sheet. Where a casing was found in 2026, use its GPS position instead of a converted one, and enter GPS in Coord\_Method. Otherwise enter GRID. |
| Elevations | Mine datum 1,000.0 ft is 226.3 m at the shaft collar. The 1983 elevations were levelled from the same point and can be used as they are. |
| Azimuth and dip | Azimuth from true north, 0 to 360. Dip is negative downward. The collar reading goes in Surveys as depth 0. An acid test has no azimuth, so carry the collar azimuth down. |
| Depths | Metres along the hole, two decimals. |
| Grades | Cu and Zn in percent. Ag and Au in g/t. 1 troy oz per short ton = 34.2857 g/t. |
| Low values | Tr and Nil: enter 0. Less than a stated limit (&lt;5 etc.): enter half the limit. Put what the report says in Comments. Not assayed: leave blank. |
| Intercepts | Length-weighted on core length. Cutoff 0.5% Cu or 1.0% Zn in the sample. Up to 2 m of internal waste may be carried between two samples that make the cutoff. No top cut and no minimum width. Holes with nothing above cutoff get one line saying NSV. |
| Anomalies | One line for each IP anomaly and each EM conductor. From and To are the south and north ends of the axis. |
| Drill\_Status | TESTED: a hole passes under the axis, between the two ends, deeper than the reported depth to top. MISSED: drilled for this anomaly but did not do that. UNTESTED: no hole drilled for it and none passes under it. |
| Conflicts | If a later report corrects an earlier one, use the later value and say so in Comments. |
| Source | Report code and page, e.g. R1957 p.5. Codes: R1957, R1974, R1983. Pages are counted from the cover as page 1. |

**Sheet: Collars**

| Hole\_ID | Company | Year | Hole\_Type | Local\_Grid | Local\_N | Local\_E | UTM\_E | UTM\_N | Elev\_m | Coord\_Method | Length\_m | Date\_Start | Date\_End | Source | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DDH-1 | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 10050 | 10160 | 686513 | 4230765 | 228.1 | GPS | 83.82 | 1957-08-12 | 1957-08-23 | R1957 p.3, 2026 GPS sheet | AX core. Same set-up as DDH-2. GPS casing is 0.5 m from the converted grid position. Elevation is GPS; report gives 228.2 m. |
| DDH-2 | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 10050 | 10160 | 686512 | 4,230,765.40 | 228.2 | GRID | 105.16 | 1957-08-24 | 1957-09-09 | R1957 p.3 | AX core. Same set-up as DDH-1. Its own casing was not found in 2026, so the position is converted from grid, 0.5 m from the DDH-1 GPS point. |
| DDH-3 | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 10250 | 10170 | 686483 | 4230819 | 229.8 | GRID | 35.97 | 1957-09-11 | 1957-09-17 | R1957 p.3 | AX core. Lost at 118 ft (35.97 m) in broken ground, short of the lode. Not sampled. Redrilled as DDH-3A. |
| DDH-3A | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 10255 | 10170 | 686483 | 4,230,820.30 | 229.8 | GRID | 88.39 | 1957-09-18 | 1957-10-02 | R1957 p.3 | AX core. Redrill of DDH-3, 5 ft north along the grid. |
| DDH-4 | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 9800 | 10150 | 686550 | 4,230,698.70 | 225.3 | GRID | 73.15 | 1957-10-04 | 1957-10-14 | R1957 p.3 | AX core. |
| DDH-5 | Stenner Copper Company | 1957 | Diamond core | Mine grid, ft | 9620 | 10180 | 686586 | 4,230,656.60 | 222.8 | GRID | 86.87 | 1957-10-16 | 1957-10-30 | R1957 p.3 | AX core. |
| S-74-1 | Western Slope Exploration Co. | 1974 | Diamond core | Mine grid, ft | 10000 | 9560 | 686364 | 4,230,657.50 | 220.6 | GPS | 91.44 | 1974-06-10 | 1974-06-18 | R1974 p.5, 2026 GPS sheet | BX core. GPS casing is 0.6 m from the converted grid position. Elevation is GPS; report gives 220.5 m. |
| S-74-2 | Western Slope Exploration Co. | 1974 | Diamond core | Mine grid, ft | 11600 | 10200 | 686277 | 4,231,175.20 | 240.9 | GRID | 106.68 | 1974-06-20 | 1974-07-01 | R1974 p.5 | BX core. |
| S-74-3 | Western Slope Exploration Co. | 1974 | Diamond core | Mine grid, ft | 11200 | 11060 | 686565 | 4,231,207.30 | 248.4 | GRID | 43.28 | 1974-07-03 | 1974-07-09 | R1974 p.5 | BX core. Abandoned at 142 ft (43.28 m) in a fault, short of anomaly B (target expected at about 280 ft). |
| S-74-4 | Western Slope Exploration Co. | 1974 | Diamond core | Mine grid, ft | 10500 | 10190 | 686449 | 4,230,887.80 | 232.7 | GPS | 109.73 | 1974-07-11 | 1974-07-22 | R1974 p.5, R1983 p.2, 2026 GPS sheet | BX core. R1974 gives 10,600 N (table p.5, figure p.4). R1983 p.2 corrects it to 10,500 N. Corrected value used. The 2026 GPS casing is 0.6 m from 10,500 N and 30.2 m from 10,600 N. Elevation is GPS; report gives 232.9 m. |
| SR83-01 | Norcal Base Metals Ltd. | 1983 | Diamond core | 1983 grid, m | 15 | 95 | 686552 | 4,230,789.50 | 228.1 | GPS | 190 | 1983-09-06 | 1983-09-15 | R1983 p.4, 2026 GPS sheet | NQ core. GPS casing is 0.4 m from the converted grid position. Elevation is GPS; report gives 228.1 m. |
| SR83-02 | Norcal Base Metals Ltd. | 1983 | Diamond core | 1983 grid, m | -250 | 85 | 686681 | 4,230,557.60 | 221.5 | GRID | 135 | 1983-09-16 | 1983-09-21 | R1983 p.4 | NQ core. |
| SR83-03 | Norcal Base Metals Ltd. | 1983 | Diamond core | 1983 grid, m | 400 | 340 | 686562 | 4,231,245.20 | 246.1 | GPS | 125 | 1983-09-23 | 1983-09-29 | R1983 p.4, 2026 GPS sheet | NQ core. GPS casing is 0.3 m from the converted grid position. Elevation is GPS; report gives 246.0 m. |
| SR83-04 | Norcal Base Metals Ltd. | 1983 | Diamond core | 1983 grid, m | 330 | 335 | 686593 | 4231183 | 243.4 | GRID | 120 | 1983-09-30 | 1983-10-05 | R1983 p.4 | NQ core. |
| SR83-05 | Norcal Base Metals Ltd. | 1983 | Diamond core | 1983 grid, m | 650 | 65 | 686196 | 4231316 | 243.1 | GRID | 90 | 1983-10-07 | 1983-10-11 | R1983 p.4 | NQ core. Drilled before the 200 m cable data were interpreted. Too shallow for C-6. |

**Sheet: Surveys**

| Hole\_ID | Depth\_m | Azimuth\_True | Dip | Method | Source | Comments |
|---|---|---|---|---|---|---|
| DDH-1 | 0 | 240 | -45 | Collar | R1957 p.3 | S 60 W true |
| DDH-1 | 82.3 | 240 | -44 | Acid test | R1957 p.3 | 270 ft. Dip only, collar azimuth carried down |
| DDH-2 | 0 | 240 | -65 | Collar | R1957 p.3 | S 60 W true |
| DDH-2 | 103.63 | 240 | -63 | Acid test | R1957 p.3 | 340 ft. Dip only, collar azimuth carried down |
| DDH-3 | 0 | 240 | -50 | Collar | R1957 p.3 | S 60 W true. No downhole test |
| DDH-3A | 0 | 240 | -50 | Collar | R1957 p.3 | S 60 W true |
| DDH-3A | 86.87 | 240 | -48 | Acid test | R1957 p.3 | 285 ft. Dip only, collar azimuth carried down |
| DDH-4 | 0 | 240 | -45 | Collar | R1957 p.3 | S 60 W true |
| DDH-4 | 71.63 | 240 | -44 | Acid test | R1957 p.3 | 235 ft. Dip only, collar azimuth carried down |
| DDH-5 | 0 | 240 | -50 | Collar | R1957 p.3 | S 60 W true |
| DDH-5 | 85.34 | 240 | -48.5 | Acid test | R1957 p.3 | 280 ft. Dip only, collar azimuth carried down |
| S-74-1 | 0 | 240 | -50 | Collar | R1974 p.5 | S 60 W true |
| S-74-1 | 88.39 | 240 | -48 | Acid test | R1974 p.5 | 290 ft. Dip only, collar azimuth carried down |
| S-74-2 | 0 | 240 | -50 | Collar | R1974 p.5 | S 60 W true |
| S-74-2 | 103.63 | 240 | -47 | Acid test | R1974 p.5 | 340 ft. Dip only, collar azimuth carried down |
| S-74-3 | 0 | 240 | -55 | Collar | R1974 p.5 | S 60 W true. No downhole test |
| S-74-4 | 0 | 240 | -50 | Collar | R1974 p.5 | S 60 W true |
| S-74-4 | 106.68 | 240 | -48 | Acid test | R1974 p.5 | 350 ft. Dip only, collar azimuth carried down |
| SR83-01 | 0 | 240 | -60 | Collar | R1983 p.4 | Reported 224 magnetic + 16 E declination |
| SR83-01 | 60 | 241 | -59.5 | Tropari | R1983 p.5 | Reported 225.0 magnetic + 16 E declination |
| SR83-01 | 120 | 242 | -58.5 | Tropari | R1983 p.5 | Reported 226.0 magnetic + 16 E declination |
| SR83-01 | 185 | 242.5 | -57 | Tropari | R1983 p.5 | Reported 226.5 magnetic + 16 E declination |
| SR83-02 | 0 | 240 | -55 | Collar | R1983 p.4 | Reported 224 magnetic + 16 E declination |
| SR83-02 | 65 | 240.5 | -54.5 | Tropari | R1983 p.5 | Reported 224.5 magnetic + 16 E declination |
| SR83-02 | 130 | 241.5 | -53 | Tropari | R1983 p.5 | Reported 225.5 magnetic + 16 E declination |
| SR83-03 | 0 | 240 | -50 | Collar | R1983 p.4 | Reported 224 magnetic + 16 E declination |
| SR83-03 | 60 | 240 | -49.5 | Tropari | R1983 p.5 | Reported 224.0 magnetic + 16 E declination |
| SR83-03 | 120 | 241 | -48.5 | Tropari | R1983 p.5 | Reported 225.0 magnetic + 16 E declination |
| SR83-04 | 0 | 236 | -55 | Collar | R1983 p.4 | Reported 220 magnetic + 16 E declination |
| SR83-04 | 60 | 236.5 | -54 | Tropari | R1983 p.5 | Reported 220.5 magnetic + 16 E declination |
| SR83-04 | 115 | 237.5 | -53 | Tropari | R1983 p.5 | Reported 221.5 magnetic + 16 E declination |
| SR83-05 | 0 | 240 | -45 | Collar | R1983 p.4 | Reported 224 magnetic + 16 E declination |
| SR83-05 | 45 | 240 | -44.5 | Tropari | R1983 p.5 | Reported 224.0 magnetic + 16 E declination |
| SR83-05 | 85 | 240.5 | -44 | Tropari | R1983 p.5 | Reported 224.5 magnetic + 16 E declination |

**Sheet: Lithology**

| Hole\_ID | From\_m | To\_m | Lith\_Code | Description | Source |
|---|---|---|---|---|---|
| DDH-1 | 0 | 4.27 | OVB | Overburden, no core. | R1957 p.5 |
| DDH-1 | 4.27 | 29.26 | MVF | Greenstone, massive, dark green, with epidote veinlets. | R1957 p.5 |
| DDH-1 | 29.26 | 46.33 | MVT | Chlorite schist, soft and fissile, evidently a tuff originally. | R1957 p.5 |
| DDH-1 | 46.33 | 50.29 | SER | Sericite schist, white to buff, 3 to 5% pyrite. | R1957 p.5 |
| DDH-1 | 50.29 | 53.64 | MSX | Heavy sulphides. Pyrite with chalcopyrite and dark sphalerite, about 70% sulphides, faintly banded. | R1957 p.5 |
| DDH-1 | 53.64 | 54.86 | SER | Sericite schist, scattered pyrite. | R1957 p.5 |
| DDH-1 | 54.86 | 56.24 | SSX | Banded sulphides and sericite schist, about 35% sulphides. | R1957 p.5 |
| DDH-1 | 56.24 | 64.62 | SER | Sericite schist, a little pyrite. | R1957 p.5 |
| DDH-1 | 64.62 | 83.82 | FVT | Porphyry, light grey, hard, with quartz eyes. | R1957 p.5 |
| DDH-2 | 0 | 3.96 | OVB | Overburden, no core. | R1957 p.5 |
| DDH-2 | 3.96 | 36.88 | MVF | Greenstone, massive. | R1957 p.5 |
| DDH-2 | 36.88 | 62.79 | MVT | Chlorite schist, calcite stringers. | R1957 p.5 |
| DDH-2 | 62.79 | 65.53 | SER | Sericite schist, pyrite 5%. | R1957 p.5 |
| DDH-2 | 65.53 | 66.75 | SSX | Sericite schist with stringers of pyrite and chalcopyrite, about 20% sulphides. | R1957 p.5 |
| DDH-2 | 66.75 | 69.49 | MSX | Heavy sulphides, 75 to 80%. Best looking core of the program. | R1957 p.5 |
| DDH-2 | 69.49 | 70.41 | SSX | Sulphide stringers in sericite schist, about 15%. | R1957 p.5 |
| DDH-2 | 70.41 | 79.86 | SER | Sericite schist. | R1957 p.5 |
| DDH-2 | 79.86 | 105.16 | FVT | Porphyry with quartz eyes. | R1957 p.5 |
| DDH-3 | 0 | 3.05 | OVB | Overburden, no core. | R1957 p.5 |
| DDH-3 | 3.05 | 29.57 | MVF | Greenstone, blocky, increasingly broken below 80 ft \[24.38 m\]. | R1957 p.5 |
| DDH-3 | 29.57 | 35.97 | FLT | Gouge and broken ground. Rods stuck; hole lost at 118 ft \[35.97 m\]. | R1957 p.5 |
| DDH-3A | 0 | 3.05 | OVB | Overburden, no core. | R1957 p.5 |
| DDH-3A | 3.05 | 30.18 | MVF | Greenstone. | R1957 p.5 |
| DDH-3A | 30.18 | 34.44 | FLT | Gouge and broken ground. Cemented and cased through. | R1957 p.5 |
| DDH-3A | 34.44 | 52.43 | MVT | Chlorite schist. | R1957 p.5 |
| DDH-3A | 52.43 | 57 | SER | Sericite schist, pyrite 5%. | R1957 p.5 |
| DDH-3A | 57 | 59.13 | MSX | Heavy sulphides, about 60%, mostly pyrite. | R1957 p.5 |
| DDH-3A | 59.13 | 60.35 | SSX | Stringer sulphides in sericite schist, 15 to 20%. | R1957 p.5 |
| DDH-3A | 60.35 | 68.88 | SER | Sericite schist. | R1957 p.5 |
| DDH-3A | 68.88 | 88.39 | FVT | Porphyry with quartz eyes. | R1957 p.5 |
| DDH-4 | 0 | 3.35 | OVB | Overburden, no core. | R1957 p.6 |
| DDH-4 | 3.35 | 22.56 | MVF | Greenstone. | R1957 p.6 |
| DDH-4 | 22.56 | 26.82 | MVT | Chlorite schist. | R1957 p.6 |
| DDH-4 | 26.82 | 27.74 | SSX | Stringers of pyrite and chalcopyrite in chlorite schist, about 12% sulphides. | R1957 p.6 |
| DDH-4 | 27.74 | 43.59 | MVT | Chlorite schist. | R1957 p.6 |
| DDH-4 | 43.59 | 47.24 | SER | Sericite schist, pyrite to 5%. | R1957 p.6 |
| DDH-4 | 47.24 | 50.6 | MSX | Heavy sulphides, 60 to 70%. | R1957 p.6 |
| DDH-4 | 50.6 | 57.3 | SER | Sericite schist. | R1957 p.6 |
| DDH-4 | 57.3 | 58.52 | INT | Diorite dike, fine grained, fresh. | R1957 p.6 |
| DDH-4 | 58.52 | 73.15 | FVT | Porphyry with quartz eyes. | R1957 p.6 |
| DDH-5 | 0 | 4.88 | OVB | Overburden, no core. | R1957 p.6 |
| DDH-5 | 4.88 | 32.92 | MVF | Greenstone. | R1957 p.6 |
| DDH-5 | 32.92 | 55.17 | MVT | Chlorite schist. | R1957 p.6 |
| DDH-5 | 55.17 | 60.66 | SER | Sericite schist, pyrite 3 to 5%. | R1957 p.6 |
| DDH-5 | 60.66 | 63.09 | SSX | Pyrite stringers with a little chalcopyrite in sericite schist, 10 to 15% sulphides. | R1957 p.6 |
| DDH-5 | 63.09 | 71.02 | SER | Sericite schist. | R1957 p.6 |
| DDH-5 | 71.02 | 86.87 | FVT | Porphyry with quartz eyes. | R1957 p.6 |
| S-74-1 | 0 | 1.83 | OVB | Overburden | R1974 p.6 |
| S-74-1 | 1.83 | 28.04 | SLT | Slate, grey, well cleaved, non-carbonaceous | R1974 p.6 |
| S-74-1 | 28.04 | 31.7 | INT | Diorite dike, fine grained | R1974 p.6 |
| S-74-1 | 31.7 | 51.82 | SLT | Slate, grey, with thin sandy beds | R1974 p.6 |
| S-74-1 | 51.82 | 79.86 | GSL | Black graphitic slate, smears the hands; 5 to 15% pyrite along cleavage | R1974 p.6 |
| S-74-1 | 79.86 | 91.44 | SLT | Slate, grey | R1974 p.6 |
| S-74-2 | 0 | 2.74 | OVB | Overburden | R1974 p.6 |
| S-74-2 | 2.74 | 35.97 | MVF | Greenstone (andesite flows) | R1974 p.6 |
| S-74-2 | 35.97 | 60.35 | MVT | Chlorite schist after tuff | R1974 p.6 |
| S-74-2 | 60.35 | 74.37 | SER | Quartz-sericite schist, 5 to 8% disseminated pyrite, trace chalcopyrite | R1974 p.6 |
| S-74-2 | 74.37 | 106.68 | FVT | Quartz porphyry | R1974 p.6 |
| S-74-3 | 0 | 6.71 | OVB | Colluvium and clay | R1974 p.6 |

… (45 more rows in the original file)

**Sheet: Assays**

| Hole\_ID | Sample\_No | From\_m | To\_m | Length\_m | Cu\_pct | Zn\_pct | Ag\_gpt | Au\_gpt | Source | Comments |
|---|---|---|---|---|---|---|---|---|---|---|
| DDH-1 | 101 | 47.24 | 48.77 | 1.53 | 0.12 | 0.3 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-1 | 102 | 48.77 | 50.29 | 1.52 | 0.34 | 0.6 | 3.43 | 0 | R1957 p.7 | Au Tr |
| DDH-1 | 103 | 50.29 | 51.36 | 1.07 | 1.85 | 3.1 | 21.26 | 0.69 | R1957 p.7 |   |
| DDH-1 | 104 | 51.36 | 52.43 | 1.07 | 3.42 | 6.25 | 46.29 | 1.37 | R1957 p.7 |   |
| DDH-1 | 105 | 52.43 | 53.64 | 1.21 | 2.76 | 4.8 | 37.71 | 1.03 | R1957 p.7 |   |
| DDH-1 | 106 | 53.64 | 54.86 | 1.22 | 0.41 | 0.72 | 7.54 | 0.34 | R1957 p.7 |   |
| DDH-1 | 107 | 54.86 | 56.24 | 1.38 | 1.22 | 1.95 | 16.46 | 0.69 | R1957 p.7 |   |
| DDH-1 | 108 | 56.24 | 57.76 | 1.52 | 0.18 | 0.25 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-2 | 109 | 64.01 | 65.53 | 1.52 | 0.08 | 0.2 | 0 | 0 | R1957 p.7 | Ag Nil. Au Nil |
| DDH-2 | 110 | 65.53 | 66.75 | 1.22 | 0.95 | 1.6 | 11.66 | 0.34 | R1957 p.7 |   |
| DDH-2 | 111 | 66.75 | 68.12 | 1.37 | 2.88 | 5.4 | 41.83 | 1.03 | R1957 p.7 |   |
| DDH-2 | 112 | 68.12 | 69.49 | 1.37 | 3.15 | 4.65 | 48 | 1.71 | R1957 p.7 |   |
| DDH-2 | 113 | 69.49 | 70.41 | 0.92 | 0.74 | 1.3 | 8.57 | 0.34 | R1957 p.7 |   |
| DDH-2 | 114 | 70.41 | 71.93 | 1.52 | 0.15 | 0.22 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-3A | 115 | 55.47 | 57 | 1.53 | 0.22 | 0.35 | 2.74 | 0 | R1957 p.7 | Au Tr |
| DDH-3A | 116 | 57 | 58.06 | 1.06 | 1.46 | 2.2 | 18.86 | 0.69 | R1957 p.7 |   |
| DDH-3A | 117 | 58.06 | 59.13 | 1.07 | 2.05 | 3.85 | 28.8 | 0.69 | R1957 p.7 |   |
| DDH-3A | 118 | 59.13 | 60.35 | 1.22 | 0.62 | 0.9 | 6.86 | 0.34 | R1957 p.7 |   |
| DDH-3A | 119 | 60.35 | 61.87 | 1.52 | 0.1 | 0.15 | 0 | 0 | R1957 p.7 | Ag Nil. Au Nil |
| DDH-4 | 120 | 26.82 | 27.74 | 0.92 | 0.68 | 0.4 | 5.14 | 0 | R1957 p.7 | Au Tr |
| DDH-4 | 121 | 27.74 | 29.26 | 1.52 | 0.11 | 0.18 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-4 | 122 | 45.72 | 47.24 | 1.52 | 0.28 | 0.45 | 3.43 | 0 | R1957 p.7 | Au Tr |
| DDH-4 | 123 | 47.24 | 48.16 | 0.92 | 1.1 | 1.75 | 14.4 | 0.34 | R1957 p.7 |   |
| DDH-4 | 124 | 48.16 | 49.38 | 1.22 | 2.34 | 3.3 | 32.57 | 1.03 | R1957 p.7 |   |
| DDH-4 | 125 | 49.38 | 50.6 | 1.22 | 1.68 | 2.9 | 24 | 0.69 | R1957 p.7 |   |
| DDH-4 | 126 | 50.6 | 52.12 | 1.52 | 0.19 | 0.33 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-5 | 127 | 59.13 | 60.66 | 1.53 | 0.14 | 0.3 | 0 | 0 | R1957 p.7 | Ag Tr. Au Nil |
| DDH-5 | 128 | 60.66 | 61.87 | 1.21 | 0.56 | 1.15 | 6.17 | 0.34 | R1957 p.7 |   |
| DDH-5 | 129 | 61.87 | 63.09 | 1.22 | 0.38 | 0.84 | 4.11 | 0 | R1957 p.7 | Au Tr |
| DDH-5 | 130 | 63.09 | 64.62 | 1.53 | 0.09 | 0.12 | 0 | 0 | R1957 p.7 | Ag Nil. Au Nil |
| S-74-1 | 2201 | 52.12 | 55.17 | 3.05 | 0.02 | 0.08 | 0 |   | R1974 p.7 | Ag Nil. Au not determined |
| S-74-1 | 2202 | 59.44 | 62.48 | 3.04 | 0.01 | 0.11 | 0 |   | R1974 p.7 | Ag Nil. Au not determined |
| S-74-1 | 2203 | 73.15 | 76.2 | 3.05 | 0.03 | 0.09 | 0 |   | R1974 p.7 | Ag Tr. Au not determined |
| S-74-2 | 2204 | 62.48 | 64.01 | 1.53 | 0.08 | 0.1 | 0 |   | R1974 p.7 | Ag Tr. Au not determined |
| S-74-2 | 2205 | 64.01 | 65.53 | 1.52 | 0.21 | 0.15 | 2.06 |   | R1974 p.7 | Au not determined |
| S-74-2 | 2206 | 65.53 | 67.06 | 1.53 | 0.58 | 0.22 | 4.8 |   | R1974 p.7 | Au not determined |
| S-74-2 | 2207 | 67.06 | 68.58 | 1.52 | 0.44 | 0.31 | 3.77 |   | R1974 p.7 | Au not determined |
| S-74-2 | 2208 | 68.58 | 70.1 | 1.52 | 0.63 | 0.28 | 5.49 |   | R1974 p.7 | Au not determined |
| S-74-2 | 2209 | 70.1 | 71.63 | 1.53 | 0.17 | 0.12 | 0 |   | R1974 p.7 | Ag Tr. Au not determined |
| S-74-2 | 2210 | 71.63 | 73.15 | 1.52 | 0.06 | 0.05 | 0 |   | R1974 p.7 | Ag Nil. Au not determined |
| S-74-4 | 2211 | 62.18 | 63.7 | 1.52 | 0.13 | 0.25 | 0 |   | R1974 p.7 | Ag Tr. Au not determined |
| S-74-4 | 2212 | 63.7 | 64.92 | 1.22 | 0.88 | 1.42 | 10.63 |   | R1974 p.7 | Au not determined |
| S-74-4 | 2213 | 64.92 | 65.99 | 1.07 | 1.74 | 2.65 | 22.63 |   | R1974 p.7 | Au not determined |
| S-74-4 | 2214 | 65.99 | 67.36 | 1.37 | 0.52 | 0.95 | 6.17 |   | R1974 p.7 | Au not determined |
| S-74-4 | 2215 | 67.36 | 68.88 | 1.52 | 0.11 | 0.2 | 0 |   | R1974 p.7 | Ag Tr. Au not determined |
| SR83-01 | 60101 | 116 | 117.5 | 1.5 | 0.064 | 0.135 | 0.8 | 0.0025 | R1983 p.8 | Au &lt;5 ppb, half limit entered |
| SR83-01 | 60102 | 117.5 | 119 | 1.5 | 0.285 | 0.61 | 3.1 | 0.045 | R1983 p.8 |   |
| SR83-01 | 60103 | 119 | 120.2 | 1.2 | 1.36 | 2.48 | 14.2 | 0.31 | R1983 p.8, p.9 | Cu &gt;10000 ppm in Table 4, 1.36% from Table 5. Zn &gt;10000 ppm in Table 4, 2.48% from Table 5 |
| SR83-01 | 60104 | 120.2 | 121.4 | 1.2 | 2.92 | 5.36 | 38.5 | 0.87 | R1983 p.8, p.9 | Cu &gt;10000 ppm in Table 4, 2.92% from Table 5. Zn &gt;10000 ppm in Table 4, 5.36% from Table 5 |
| SR83-01 | 60105 | 121.4 | 122.6 | 1.2 | 3.51 | 6.9 | 44 | 1.15 | R1983 p.8, p.9 | Cu &gt;10000 ppm in Table 4, 3.51% from Table 5. Zn &gt;10000 ppm in Table 4, 6.90% from Table 5 |
| SR83-01 | 60106 | 122.6 | 123.8 | 1.2 | 1.88 | 3.05 | 21.6 | 0.52 | R1983 p.8, p.9 | Cu &gt;10000 ppm in Table 4, 1.88% from Table 5. Zn &gt;10000 ppm in Table 4, 3.05% from Table 5 |
| SR83-01 | 60107 | 123.8 | 125.3 | 1.5 | 0.415 | 0.79 | 4.2 | 0.085 | R1983 p.8 |   |
| SR83-01 | 60108 | 125.3 | 126.8 | 1.5 | 0.072 | 0.16 | 0.6 | 0.01 | R1983 p.8 |   |
| SR83-02 | 60109 | 96 | 97.5 | 1.5 | 0.041 | 0.038 | 0.25 | 0.0025 | R1983 p.8 | Ag &lt;0.5 ppm, half limit entered. Au &lt;5 ppb, half limit entered |
| SR83-02 | 60110 | 97.5 | 98.9 | 1.4 | 0.34 | 0.125 | 1.6 | 0.02 | R1983 p.8 |   |
| SR83-02 | 60111 | 98.9 | 100.2 | 1.3 | 0.47 | 0.19 | 2.2 | 0.035 | R1983 p.8 |   |
| SR83-02 | 60112 | 100.2 | 101.7 | 1.5 | 0.098 | 0.064 | 0.5 | 0.005 | R1983 p.8 |   |
| SR83-03 | 60113 | 79 | 80.5 | 1.5 | 0.052 | 0.24 | 0.6 | 0.01 | R1983 p.8 |   |
| SR83-03 | 60114 | 80.5 | 81.7 | 1.2 | 0.23 | 1.85 | 4.8 | 0.06 | R1983 p.8, p.9 | Zn &gt;10000 ppm in Table 4, 1.85% from Table 5 |

… (13 more rows in the original file)

**Sheet: Intercepts**

| Hole\_ID | From\_m | To\_m | Length\_m | Cu\_pct | Zn\_pct | Ag\_gpt | Au\_gpt | Comments |
|---|---|---|---|---|---|---|---|---|
| DDH-1 | 50.29 | 56.24 | 5.95 | 1.88 | 3.26 | 25.2 | 0.81 | Stenner lode. Samples 103-107. Includes 1.22 m internal waste (sample 106, 0.41% Cu, 0.72% Zn). |
| DDH-2 | 65.53 | 70.41 | 4.88 | 2.07 | 3.47 | 29.8 | 0.92 | Stenner lode. Samples 110-113. |
| DDH-3 |   |   |   |   |   |   |   | NSV. No samples taken. Hole lost at 35.97 m, short of the lode. |
| DDH-3A | 57 | 60.35 | 3.35 | 1.34 | 2.25 | 17.7 | 0.56 | Stenner lode. Samples 116-118. |
| DDH-4 | 26.82 | 27.74 | 0.92 | 0.68 | 0.4 | 5.1 | 0 | Narrow stringer zone in chlorite schist above the lode. Sample 120 only. |
| DDH-4 | 47.24 | 50.6 | 3.36 | 1.76 | 2.73 | 24.5 | 0.72 | Stenner lode. Samples 123-125. |
| DDH-5 | 60.66 | 61.87 | 1.21 | 0.56 | 1.15 | 6.2 | 0.34 | Stenner lode, lean. Core recovery about 70 percent (R1957 p.3). Sample 128 only. |
| S-74-1 |   |   |   |   |   |   |   | NSV. Best samples 0.03% Cu (2203) and 0.11% Zn (2202). |
| S-74-2 | 65.53 | 70.1 | 4.57 | 0.55 | 0.27 | 4.7 |   | Copper only, in sericite schist with disseminated pyrite. Samples 2206-2208. Includes 1.52 m internal waste (sample 2207, 0.44% Cu, 0.31% Zn). Au not determined. |
| S-74-3 |   |   |   |   |   |   |   | NSV. No samples reported. Hole abandoned at 43.28 m, short of the target. |
| S-74-4 | 63.7 | 67.36 | 3.66 | 1 | 1.6 | 12.5 |   | Banded and stringer sulfides. Au not determined. Samples 2212-2214. |
| SR83-01 | 119 | 123.8 | 4.8 | 2.42 | 4.45 | 29.6 | 0.71 | Stenner lode, deepest intersection. Samples 60103-60106. |
| SR83-02 |   |   |   |   |   |   |   | NSV. Best samples 0.470% Cu (60111) and 0.190% Zn (60111). |
| SR83-03 | 80.5 | 86.5 | 6 | 0.67 | 5.35 | 23.3 | 0.4 | East zone. Samples 60114-60118. |
| SR83-04 | 81.5 | 83.7 | 2.2 | 0.42 | 3.93 | 15.1 | 0.2 | East zone. Samples 60121-60122. |
| SR83-05 |   |   |   |   |   |   |   | NSV. Best samples 0.048% Cu (60126) and 0.052% Zn (60126). |

**Sheet: Anomalies**

| Anomaly\_ID | Method | Year | From\_UTM\_E | From\_UTM\_N | To\_UTM\_E | To\_UTM\_N | Strike\_Length\_m | Depth\_to\_Top\_m | Peak\_PFE\_pct | Resistivity\_ohmm | Conductance\_S | Interpretation | Coincident\_With | Drill\_Status | Holes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | IP | 1974 | 686547 | 4230626 | 686421 | 4,230,834.30 | 243.8 | 15.2 | 8.5 | 120 |   | Stenner lode, massive sulfides | C-1 | TESTED | DDH-1, DDH-2, DDH-3A, DDH-4, DDH-5, SR83-01 |
| B | IP | 1974 | 686586 | 4,231,077.80 | 686460 | 4,231,286.10 | 243.8 | 30.5 | 7.2 | 180 |   | Sulfides, possible second lode | C-2 | TESTED | SR83-03, SR83-04 |
| C | IP | 1974 | 686639 | 4,230,111.20 | 686006 | 4,231,152.70 | 1219.2 | 15.2 | 12.4 | 20 |   | Formational; graphite and pyrite in slate | C-3 | TESTED | S-74-1 |
| D | IP | 1974 | 686861 | 4,230,245.90 | 686734 | 4,230,454.20 | 243.8 | 45.7 | 4.8 | 260 |   | Weak; disseminated sulfides or narrow zone | C-5 | UNTESTED | None |
| E | IP | 1974 | 686302 | 4,231,047.30 | 686175 | 4,231,255.60 | 243.8 | 30.5 | 6.1 | 210 |   | Disseminated sulfides, north extension of sericite schist | C-6 (north end only) | TESTED | S-74-2 |
| C-1 | HLEM | 1983 | 686535 | 4,230,644.20 | 686431 | 4230815 | 200 | 15 |   |   | 25 | Stenner lode | A | TESTED | DDH-1, DDH-2, DDH-3A, DDH-4, SR83-01 |
| C-2 | HLEM | 1983 | 686558 | 4,231,126.10 | 686454 | 4231297 | 200 | 30 |   |   | 18 | Massive sulphide; matches I.P. anomaly B | B | TESTED | SR83-03, SR83-04 |
| C-3 | HLEM | 1983 | 686637 | 4,230,120.90 | 685961 | 4,231,231.40 | 1300 | 10 |   |   | 60 | Graphitic slate; matches I.P. anomaly C | C | TESTED | S-74-1 |
| C-4 | HLEM | 1983 | 686648 | 4,230,478.50 | 686596 | 4,230,563.90 | 100 | 40 |   |   | 8 | South extension of the Stenner horizon | None | TESTED | SR83-02 |
| C-5 | HLEM | 1983 | 686855 | 4,230,253.50 | 686751 | 4,230,424.30 | 200 | 45 |   |   | 14 | Possible massive sulphide; matches I.P. anomaly D | D | UNTESTED | None |
| C-6 | HLEM | 1983 | 686180 | 4,231,247.30 | 686128 | 4,231,332.70 | 100 | 80 |   |   | 10 | Deep conductor, seen only with 200 m cable; on strike with the north end of I.P. anomaly E | E (north end only) | MISSED | SR83-05 |

… (more columns in the original file)

**Sheet: Lith\_Codes**

| Lith\_Code | Meaning |
|---|---|
| OVB | Overburden, soil, colluvium, casing with no core |
| GOS | Gossan, strongly oxidized sulfide |
| MVF | Mafic volcanic flow, greenstone |
| MVT | Mafic tuff, chlorite schist after tuff |
| FVT | Felsic volcanic or porphyry, rhyolite, quartz-eye rock |
| SER | Quartz-sericite schist, with or without disseminated pyrite |
| SLT | Slate, phyllite, not graphitic |
| GSL | Graphitic slate |
| SSX | Stringer, banded or semi-massive sulfide, about 10 to 50 percent |
| MSX | Massive sulfide, more than 50 percent |
| INT | Dike or sill, any mafic to intermediate composition |
| FLT | Fault, gouge, broken ground |

**Sheet: Drill\_Check**

| Every hole against every anomaly |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Traces run from the Collars positions through the Surveys readings (dip and azimuth interpolated between readings). Depths are vertical metres below collar elevation where the trace crosses the axis; ground is taken as level from collar to axis. |   |   |   |   |   |   |   |   |   |   |   |
| Anomaly | A | B | C | D | E | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 |
| Axis, m grid E of shaft | 6.1 | 274.3 | -182.9 | 76.2 | 15.2 | 5 | 275 | -180 | 15 | 75 | 15 |
| South end, m grid N | -121.9 | 243.8 | -609.6 | -609.6 | 365.8 | -100 | 300 | -600 | -300 | -600 | 600 |
| North end, m grid N | 121.9 | 487.7 | 609.6 | -365.8 | 609.6 | 100 | 500 | 700 | -200 | -400 | 700 |
| Depth to top, m | 15.2 | 30.5 | 15.2 | 45.7 | 30.5 | 15 | 30 | 10 | 40 | 45 | 80 |
| DDH-1 | Under, 42 m | - | - | - | - | Under, 43 m | - | - | - | - | - |
| DDH-2 | Under, 88 m | - | - | - | - | Under, 90 m | - | - | - | - | - |
| DDH-3 | Short by 23 m | - | - | - | - | Short by 24 m | - | - | - | - | - |
| DDH-3A | Under, 53 m | - | - | - | - | Under, 54 m | - | - | - | - | - |
| DDH-4 | Under, 39 m | - | - | - | - | Under, 40 m | - | - | - | - | - |
| DDH-5 | Under, 57 m | - | - | - | - | Off S end, 16 m | - | - | - | - | - |
| S-74-1 | - | - | Under, 56 m | - | - | - | - | Under, 53 m | - | - | - |
| S-74-2 | - | - | - | - | Under, 53 m | - | - | - | - | - | - |
| S-74-3 | - | Short by 24 m | - | - | - | - | Short by 23 m | - | - | - | - |
| S-74-4 | Off N end, 31 m | - | - | - | - | Off N end, 53 m | - | - | - | - | - |
| SR83-01 | Under, 148 m | - | - | - | - | Under, 149 m | - | - | - | - | - |
| SR83-02 | - | - | - | - | - | - | - | - | Under, 98 m | - | - |
| SR83-03 | - | Under, 77 m | - | - | - | - | Under, 76 m | - | - | - | - |
| SR83-04 | - | Under, 84 m | - | - | - | - | Under, 83 m | - | - | - | - |
| SR83-05 | - | - | - | - | Off N end, 40 m | - | - | - | - | - | Too shallow, 49 m |
| Under | Passes under the axis, between the ends, deeper than the top. Counts as TESTED. |   |   |   |   |   |   |   |   |   |   |
| Too shallow | Passes under the axis, between the ends, but above the top. |   |   |   |   |   |   |   |   |   |   |
| Short by | Level with the axis along strike but ended this far east of it. |   |   |   |   |   |   |   |   |   |   |
| Off N/S end | Crosses the line of the axis this far beyond one end (shown up to 60 m). |   |   |   |   |   |   |   |   |   |   |
| - | Does not approach the axis. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Grid\_Fit**

| Mine grid to UTM fit (NAD83 Zone 10N) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Method | Least-squares shift, rotation and one scale on GP-1 to GP-4. |   |   |   |   |   |   |   |   |
| X, Y | X = (mine E - 10,000) x 0.3048; Y = (mine N - 10,000) x 0.3048. On the 1983 grid, X and Y are the station and line in metres (E and N positive). |   |   |   |   |   |   |   |   |
| UTM\_E | 686478.745 + 0.8541818 X - 0.5196425 Y |   |   |   |   |   |   |   |   |
| UTM\_N | 4230726.991 + 0.5196425 X + 0.8541818 Y |   |   |   |   |   |   |   |   |
| Scale | 0.99983 |   |   |   |   |   |   |   |   |
| Rotation | Grid north is 31.31 deg west of UTM north. UTM convergence at the shaft is 1.32 deg, so grid north is N 30.0 W true, as the reports say. |   |   |   |   |   |   |   |   |
| Azimuths | All azimuths in Surveys are true. To plot them against UTM north, subtract 1.3 deg. |   |   |   |   |   |   |   |   |
| Control points (mine grid, ft) |   |   |   |   |   |   |   |   |   |
| Point | Local N | Local E | GPS UTM E | GPS UTM N | Fitted UTM E | Fitted UTM N | GPS - fit E, m | GPS - fit N, m | Distance, m |
| GP-1 | 10000 | 10000 | 686479 | 4,230,726.90 | 686479 | 4,230,726.99 | -0.05 | -0.09 | 0.1 |
| GP-2 | 12000 | 10000 | 686162 | 4,231,247.60 | 686162 | 4,231,247.70 | 0.03 | -0.1 | 0.1 |
| GP-3 | 8000 | 10000 | 686796 | 4,230,206.30 | 686796 | 4,230,206.28 | -0.02 | 0.02 | 0.03 |
| GP-4 | 11200 | 10800 | 686497 | 4,231,166.30 | 686497 | 4,231,166.13 | 0.04 | 0.17 | 0.18 |
| Drill casings (not used in the fit). Local coordinates in the units of their own grid; S-74-4 at the corrected 10,500 N |   |   |   |   |   |   |   |   |   |
| Point | Local N | Local E | GPS UTM E | GPS UTM N | Fitted UTM E | Fitted UTM N | GPS - fit E, m | GPS - fit N, m | Distance, m |
| DDH-1 | 10050 | 10160 | 686513 | 4230765 | 686512 | 4,230,765.35 | 0.32 | -0.35 | 0.47 |
| S-74-1 | 10000 | 9560 | 686364 | 4,230,657.50 | 686364 | 4,230,657.30 | -0.59 | 0.2 | 0.62 |
| S-74-4 | 10500 | 10190 | 686449 | 4,230,887.80 | 686449 | 4,230,887.26 | 0.28 | 0.54 | 0.61 |
| SR83-01 | 15 | 95 | 686552 | 4,230,789.50 | 686552 | 4,230,789.17 | -0.2 | 0.33 | 0.38 |
| SR83-03 | 400 | 340 | 686562 | 4,231,245.20 | 686561 | 4,231,245.34 | 0.29 | -0.14 | 0.32 |
