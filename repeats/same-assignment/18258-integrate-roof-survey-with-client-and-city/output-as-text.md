# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BWT\_26-014\_Integrated\_Roof.gpkg

[Open the file](output/BWT_26-014_Integrated_Roof.gpkg) · map data, 216 KB

**Table: roof\_sections** (22 rows)

| fid | geom | SECT\_ID | BLDG | BIN | BBL | HT\_ROOF | AREA\_SF | YR\_INST | SYSTEM | INSUL | WARR\_END | WARR\_ACT | LEAKS\_3YR | CONF\_SF | UNVER\_SF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | A-1 | A | 2124611 | 2027910005 | 31.4 | 12815 | 1998 | BUR, gravel surfaced | Perlite 1.5" |   | N | 5 | 560 | 0 |
| 2 | (binary) | A-2 | A | 2124611 | 2027910005 | 31.4 | 11519 | 1998 | BUR, gravel surfaced | Perlite 1.5" |   | N | 16 | 3345 | 0 |
| 3 | (binary) | A-3 | A | 2124611 | 2027910005 | 31.4 | 10919 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 3 | 584 | 224 |
| 4 | (binary) | A-4 | A | 2124611 | 2027910005 | 31.4 | 9599 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 0 | 0 | 0 |
| 5 | (binary) | B-1 | B | 2124612 | 2027910005 | 33 | 14519 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 820 | 0 |
| 6 | (binary) | B-2 | B | 2124612 | 2027910005 | 33 | 14783 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 10 | 1696 | 256 |
| 7 | (binary) | B-3 | B | 2124612 | 2027910005 | 33 | 13775 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 724 | 610 |
| 8 | (binary) | B-4 | B | 2124612 | 2027910005 | 33 | 12991 | 1996 | BUR, gravel surfaced | Perlite 1.5" | 2011-08-31 | N | 3 | 600 | 0 |
| 9 | (binary) | C-1 | C | 2124613 | 2027910005 | 28.75 | 13991 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 1 | 0 | 330 |
| 10 | (binary) | C-2 | C | 2124613 | 2027910005 | 28.75 | 13167 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 7 | 720 | 556 |
| 11 | (binary) | C-3 | C | 2124613 | 2027910005 | 28.75 | 10671 | 1994 | BUR, gravel surfaced | Fiberglass 1.75" |   | N | 25 | 4125 | 0 |
| 12 | (binary) | D-1 | D | 2124614 | 2027910005 | 30.12 | 10491 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 1 | 0 | 256 |
| 13 | (binary) | D-2 | D | 2124614 | 2027910005 | 30.12 | 9759 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 0 | 0 | 0 |
| 14 | (binary) | D-3/4 | D | 2124614 | 2027910005 | 30.12 | 18094 | 2022 | TPO, mechanically attached | Polyiso 3" | 2042-07-31 | Y | 4 | 2480 | 0 |
| 15 | (binary) | E-1 | E | 2124615 | 2027910005 | 36.6 | 7853 | 2006 | SBS modified bitumen | Polyiso 2" | 2021-05-31 | N | 11 | 1330 | 288 |

… (7 more rows and more columns in the original file)

**Table: ir\_anomalies** (39 rows)

| fid | geom | ANOM\_ID | PART\_ID | SECT\_ID | PATTERN | DT\_C | INTERP | STATUS | AREA\_SF |
|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | IR-01 | IR-01 | A-1 | Amorphous | 2.4 | Suspect wet | Confirmed | 560 |
| 2 | (binary) | IR-02 | IR-02 | A-2 | Amorphous | 3.6 | Suspect wet | Confirmed | 2650 |
| 3 | (binary) | IR-03 | IR-03a | A-2 | Amorphous | 3.1 | Suspect wet | Confirmed | 695 |
| 4 | (binary) | IR-03 | IR-03b | A-3 | Amorphous | 3.1 | Suspect wet | Confirmed | 584 |
| 5 | (binary) | IR-04 | IR-04 | A-3 | Board-stock | 2 | Suspect wet | Unverified | 224 |
| 6 | (binary) | IR-05 | IR-05 | A-4 | Point | 6.8 | Heat source | Not moisture | 70 |
| 7 | (binary) | IR-06 | IR-06 | B-1 | Amorphous | 2.6 | Suspect wet | Confirmed | 820 |
| 8 | (binary) | IR-07 | IR-07 | B-1 | Rectangular | 1.4 | Repair patch | Not moisture | 216 |
| 9 | (binary) | IR-08 | IR-08a | B-2 | Amorphous | 3.3 | Suspect wet | Confirmed | 1696 |
| 10 | (binary) | IR-08 | IR-08b | B-3 | Amorphous | 3.3 | Suspect wet | Confirmed | 724 |
| 11 | (binary) | IR-09 | IR-09 | B-2 | Board-stock | 2.2 | Suspect wet | Unverified | 256 |
| 12 | (binary) | IR-10 | IR-10 | B-3 | Amorphous | 2.5 | Suspect wet | Unverified | 610 |
| 13 | (binary) | IR-11 | IR-11 | B-4 | Amorphous | 1.5 | Suspect wet | Rejected | 3149 |
| 14 | (binary) | IR-12 | IR-12 | B-4 | Amorphous | 2.9 | Suspect wet | Confirmed | 600 |
| 15 | (binary) | IR-13 | IR-13 | C-1 | Amorphous | 2.1 | Suspect wet | Unverified | 330 |

… (24 more rows in the original file)

**Table: cores** (29 rows)

| fid | geom | CORE\_ID | CORE\_DATE | SECT\_ID | ANOM\_ID | RESULT | MOIST\_PCT | REMARKS |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | PR-01 | 2026-03-17 | A-1 | IR-01 | WET | 142 | Free water at drain sump |
| 2 | (binary) | PR-02 | 2026-03-17 | A-2 | IR-02 | WET | 188 | Water in cut |
| 3 | (binary) | PR-03 | 2026-03-17 | A-2 | IR-03 | WET | 121 | W side of exp. joint |
| 4 | (binary) | PR-04 | 2026-03-17 | A-1 |   | DRY | 3 | Control |
| 5 | (binary) | PR-05 | 2026-03-17 | B-1 | IR-06 | WET | 305 |   |
| 6 | (binary) | PR-06 | 2026-03-17 | B-1 |   | DRY | 6 | Control |
| 7 | (binary) | PR-07 | 2026-03-17 | B-2 | IR-08 | WET | 338 | Facer delaminated |
| 8 | (binary) | PR-08 | 2026-03-17 | B-4 | IR-11 | DRY | 4 | Dry both layers. Double gravel + overlay board here |
| 9 | (binary) | PR-09 | 2026-03-17 | B-4 | IR-11 | DRY | 3 | 2nd cut same outline, also dry |
| 10 | (binary) | PR-10 | 2026-03-17 | B-4 | IR-12 | DAMP | 24 | Top of board only |
| 11 | (binary) | PR-11 | 2026-03-17 | B-3 |   | DRY | 5 | Control |
| 12 | (binary) | PR-12 | 2026-03-17 | C-3 | IR-16 | WET | 260 | Saturated. Deck rusted |
| 13 | (binary) | PR-13 | 2026-03-17 | C-3 | IR-17 | WET | 174 |   |
| 14 | (binary) | PR-14 | 2026-03-17 | C-2 | IR-15 | WET | 291 |   |
| 15 | (binary) | PR-15 | 2026-03-17 | C-2 |   | DRY | 6 | Control |

… (14 more rows in the original file)

**Table: roof\_drains** (42 rows)

| fid | geom | DRAIN\_NO | SECT\_ID |
|---|---|---|---|
| 1 | (binary) | RD-01 | A-1 |
| 2 | (binary) | RD-02 | A-1 |
| 3 | (binary) | RD-03 | A-2 |
| 4 | (binary) | RD-04 | A-2 |
| 5 | (binary) | RD-05 | A-3 |
| 6 | (binary) | RD-06 | A-3 |
| 7 | (binary) | RD-07 | A-4 |
| 8 | (binary) | RD-08 | A-4 |
| 9 | (binary) | RD-09 | B-1 |
| 10 | (binary) | RD-10 | B-1 |
| 11 | (binary) | RD-11 | B-2 |
| 12 | (binary) | RD-12 | B-2 |
| 13 | (binary) | RD-13 | B-3 |
| 14 | (binary) | RD-14 | B-3 |
| 15 | (binary) | RD-15 | B-4 |

… (27 more rows in the original file)

**Table: bldg\_footprints** (8 rows)

| fid | geom | BIN | BBL | HT\_ROOF | GRD\_ELEV | YR\_BUILT |
|---|---|---|---|---|---|---|
| 1 | (binary) | 2124612 | 2027910005 | 33 | 13 | 1966 |
| 2 | (binary) | 2124615 | 2027910005 | 36.6 | 12 | 1971 |
| 3 | (binary) | 2124611 | 2027910005 | 31.4 | 14 | 1964 |
| 4 | (binary) | 2124616 | 2027910005 | 24.3 | 12 | 1964 |
| 5 | (binary) | 2124613 | 2027910005 | 28.75 | 14 | 1964 |
| 6 | (binary) | 2127093 | 2027910005 | 19.5 | 12 | 2003 |
| 7 | (binary) | 2124617 | 2027910040 | 35.21 | 11 | 1973 |
| 8 | (binary) | 2124614 | 2027910005 | 30.12 | 13 | 1967 |

## BWT\_26-014\_Map\_Sheet.pdf

[Open the file](output/BWT_26-014_Map_Sheet.pdf) · PDF, 1.6 MB

```
A-1
4.4%
A-2
29.0%
A-3
7.4%
A-4
0.0%
B-1
5.6%
B-2
13.2%
B-3
9.7%
B-4
4.6%
C-1
2.4%
C-2
9.7%
C-3
38.7%
D-1
2.4%
D-2
0.0%
D-3/4
13.7%
E-1
20.6%
E-2
3.1%
E-3
0.0%
E-4
8.1%
F-1
14.4%
G-1
8.9%
G-2
27.8%
G-3
2.9%
Bruckner Wholesale Terminal
Roof moisture: infrared survey and cores
Infrared flight March 10, 2026. Cores March 17 and 18, 2026.
Sections 25% wet or more (board line)
Section
Wet %
Wet (sf)
Net area (sf)
A-2
29.0
3,345
11,519
C-3
38.7
4,125
10,671
G-2
27.8
6,200
22,302
G-2 depends on IR-34, which has not been cored. The area
confirmed by cores alone is 24.2%.
B-4 is not flagged: IR-11 was cored twice and was dry.
E-2 is a minimum: core PR-20 was wet where the infrared
showed nothing.
See the notes column of the roof schedule.
Legend
Roof section, with number and wet percent
Section 25% wet or more
Penthouse (not part of the section area)
Infrared outlines (IR-), by status
Confirmed: suspect wet, with a wet or damp core
Unverified: suspect wet, not cored (counted as wet)
Rejected: cored and found dry (not counted)
Not moisture: heat source or repair patch (not counted)
Roof cores (PR-), by result
Wet
Damp (counted as wet)
Dry
Wet percent = (confirmed + unverified area) / net section area.
N
Scale 1 in = 100 ft at 11 x 17
0
50
100
200 ft
North is grid north.
Hellgate Aerial Infrared, Inc.
New York, NY
CLIENT
Bruckner Wholesale Terminal Cooperative, Inc.
SHEET TITLE
Integrated Roof Moisture Map
JOB
26-014
SHEET
1 of 1
SCALE
1" = 100'
DATE
March 2026
CHECKED BY
Coordinate system
NAD83 / New York Long Island (ftUS), EPSG:2263
State Plane Coordinate System, U.S. survey feet
Roof plan fitted to 4 survey points, RMSE 0.03 ft
Thermal mosaic RMSE 1.1 ft, horizontal
Sources
Infrared outlines and mosaic: Hellgate Aerial Infrared, Inc.,
flown March 10, 2026, 8:12 to 8:49 PM EDT
Roof plan: Corlear & Vann Architects, P.C., R-100 Rev. 1, 09/16/2019
Survey control: Wilson & Amador Land Surveying, WA-2026-0388
Section numbers and limits: Terminal roof asset register, 02/27/2026
Cores: Padilla Roofing & Sheet Metal Corp., March 17 and 18, 2026
Building footprints (position check): City of New York, 03/16/2026
```

## BWT\_26-014\_Roof\_Schedule.xlsx

[Open the file](output/BWT_26-014_Roof_Schedule.xlsx) · Excel workbook, 18 KB

**Sheet: Roof Schedule**

| Bruckner Wholesale Terminal: roof schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hellgate Aerial Infrared, Inc., job 26-014. Infrared flight of March 10, 2026, with roof cores of March 17 and 18, 2026. Prepared to GS-04 Rev. 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight date |   | 2026-03-10 |   | Board line (wet %) |   |   | 25 |   |   |   |   |   |   |   |   |
| Roof section | Bldg | City BIN | City BBL | Roof height (ft) | Net area (sf) | Year installed | Roof system | Insulation | Warranty end | Warranty active on flight date | Leak calls 2023-2025 | Wet, confirmed by core (sf) | Wet, not yet cored (sf) | Total wet (sf) | Wet % |
| SECT\_ID | BLDG | BIN | BBL | HT\_ROOF | AREA\_SF | YR\_INST | SYSTEM | INSUL | WARR\_END | WARR\_ACT | LEAKS\_3YR | CONF\_SF | UNVER\_SF | WET\_SF | WET\_PCT |
| A-1 | A | 2124611 | 2027910005 | 31.4 | 12815 | 1998 | BUR, gravel surfaced | Perlite 1.5" | None | N | 5 | 560 | 0 | 560 | 4.4 |
| A-2 | A | 2124611 | 2027910005 | 31.4 | 11519 | 1998 | BUR, gravel surfaced | Perlite 1.5" | None | N | 16 | 3345 | 0 | 3345 | 29 |
| A-3 | A | 2124611 | 2027910005 | 31.4 | 10919 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 3 | 584 | 224 | 808 | 7.4 |
| A-4 | A | 2124611 | 2027910005 | 31.4 | 9599 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 0 | 0 | 0 | 0 | 0 |
| B-1 | B | 2124612 | 2027910005 | 33 | 14519 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 820 | 0 | 820 | 5.6 |
| B-2 | B | 2124612 | 2027910005 | 33 | 14783 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 10 | 1696 | 256 | 1952 | 13.2 |
| B-3 | B | 2124612 | 2027910005 | 33 | 13775 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 724 | 610 | 1334 | 9.7 |
| B-4 | B | 2124612 | 2027910005 | 33 | 12991 | 1996 | BUR, gravel surfaced | Perlite 1.5" | 2011-08-31 | N | 3 | 600 | 0 | 600 | 4.6 |
| C-1 | C | 2124613 | 2027910005 | 28.75 | 13991 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 1 | 0 | 330 | 330 | 2.4 |
| C-2 | C | 2124613 | 2027910005 | 28.75 | 13167 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 7 | 720 | 556 | 1276 | 9.7 |
| C-3 | C | 2124613 | 2027910005 | 28.75 | 10671 | 1994 | BUR, gravel surfaced | Fiberglass 1.75" | None | N | 25 | 4125 | 0 | 4125 | 38.7 |
| D-1 | D | 2124614 | 2027910005 | 30.12 | 10491 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 1 | 0 | 256 | 256 | 2.4 |
| D-2 | D | 2124614 | 2027910005 | 30.12 | 9759 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 0 | 0 | 0 | 0 | 0 |
| D-3/4 | D | 2124614 | 2027910005 | 30.12 | 18094 | 2022 | TPO, mechanically attached | Polyiso 3" | 2042-07-31 | Y | 4 | 2480 | 0 | 2480 | 13.7 |
| E-1 | E | 2124615 | 2027910005 | 36.6 | 7853 | 2006 | SBS modified bitumen | Polyiso 2" | 2021-05-31 | N | 11 | 1330 | 288 | 1618 | 20.6 |
| E-2 | E | 2124615 | 2027910005 | 36.6 | 7751 | 2006 | SBS modified bitumen | Perlite 1.5" | 2021-05-31 | N | 4 | 0 | 240 | 240 | 3.1 |
| E-3 | E | 2124615 | 2027910005 | 36.6 | 7343 | 2006 | SBS modified bitumen | Polyiso 2" | 2021-05-31 | N | 0 | 0 | 0 | 0 | 0 |
| E-4 | E | 2127093 | 2027910005 | 19.5 | 7279 | 2017 | TPO, fully adhered | Polyiso 3" | 2037-04-30 | Y | 2 | 592 | 0 | 592 | 8.1 |
| F-1 | F | 2124616 | 2027910005 | 24.3 | 22438 | 2001 | BUR, gravel surfaced | Perlite 1.5" | 2021-09-30 | N | 8 | 3230 | 0 | 3230 | 14.4 |
| G-1 | G | 2124617 | 2027910040 | 35.21 | 22302 | 2010 | EPDM, ballasted | Polyiso 2.5" | 2025-11-30 | N | 5 | 1240 | 740 | 1980 | 8.9 |
| G-2 | G | 2124617 | 2027910040 | 35.21 | 22302 | 1997 | BUR, gravel surfaced | Perlite 1.5" | None | N | 19 | 5400 | 800 | 6200 | 27.8 |
| G-3 | G | 2124617 | 2027910040 | 35.21 | 23882 | 2019 | TPO, fully adhered | Polyiso 3" | 2039-05-31 | Y | 1 | 690 | 0 | 690 | 2.9 |
| Site total |   |   |   |   | 298243 |   |   |   |   |   | 133 | 28136 | 4300 | 32436 | 10.9 |
| Total wet = confirmed + not yet cored. Outlines cored and found dry, heat sources and repair patches are not counted. Damp cores count as wet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IR- numbers are infrared outlines and PR- numbers are roof cores; both are labeled on the map sheet. A core is listed under the section it was cut in, even when it confirms an outline that crosses a section line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net areas are measured from the 2019 roof plan, fitted to survey control, and exclude penthouses. Every section is within 0.1% of the area in the roof asset register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cores were cut and patched in seven sections with active warranties: B-1, B-2, B-3, D-1, D-3/4, E-4 and G-3. The warranty terms were not among our records; check that the patches satisfy them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not listed: F-2 (demolished November 2021) and GH-1 (guard house, outside the survey scope). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sources**

| Sources |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All layers are in NAD83 / New York Long Island (ftUS), EPSG:2263. NAD83 and WGS 84 are treated as the same (GS-04, section 1); no datum shift was applied. |   |   |   |   |   |   |   |
| Source | File | Originator | Date | Original coordinate system | How it was brought into EPSG:2263 | Accuracy or fit | Limits on use |
| Infrared anomaly outlines | BWT\_IR\_anomalies\_20260310.geojson | Hellgate Aerial Infrared, Inc. (B. Mills) | Flight 03/10/2026; outlined 03/12 and 03/13/2026 | NAD83 / UTM zone 18N, meters (EPSG:26918) | Reprojected. Split at section lines. Outlines were not redrawn. | Inherits the mosaic accuracy: 0.34 m (1.1 ft) RMSE horizontal. | 37 outlines became 39 parts (IR-03 and IR-08 each cross a section line). Two overlay slivers were dropped: 3.5 sf of IR-17 in C-2 and 3.3 sf of IR-14 off the roof edge. Infrared outlines show suspect moisture; only a core proves it. |
| Thermal mosaic | BWT\_thermal\_mosaic\_20260310\_30cm.tif | Hellgate Aerial Infrared, Inc. | Flown 03/10/2026, 20:12 to 20:49 EDT; processed 03/12/2026 | NAD83 / UTM zone 18N, meters (EPSG:26918); 0.30 m pixels | Reprojected for the map sheet background only. Not a layer in the GeoPackage. | 0.34 m (1.1 ft) RMSE horizontal on 6 check points. | Relative apparent temperature in an 8-bit stretch. Do not read temperatures from it. Contrast was adjusted for the map. |
| Roof key plan, Drawing R-100 Rev. 1 | BWT\_R-100\_RoofKeyPlan\_2019.dxf | Corlear &amp; Vann Architects, P.C. (job 19-227) | 09/16/2019; field measured July and August 2019 | Terminal site grid, feet (not State Plane) | Least-squares four-parameter (similarity) fit to CP-1, CP-2, CP-4 and CP-5. Rotation 15.7980 degrees clockwise; scale 0.999954. E = 0.962183025 e + 0.272233520 n + 1010310.276; N = -0.272233520 e + 0.962183025 n + 230455.846 (e, n = site grid). | RMSE 0.029 ft (GS-04 review limit 0.25 ft). Residuals in ft: CP-1 0.038; CP-2 0.033; CP-4 0.016; CP-5 0.025. Outlines agree with the City footprints to about 2 ft or better at the corners. | Older than the register. D-3 and D-4 were merged into D-3/4 (re-roofed as one section in 2022). F-2 and its drain RD-36 were left out (demolished 2021). "RS-" labels were changed to the register numbers, for example RS-A1 to A-1. Drains are as of 2019. |
| Survey control sheet | WA-2026-0388\_ControlSheet.pdf | Wilson &amp; Amador Land Surveying, P.L.L.C. (D. Wilson, L.S.) | Field 02/26/2026; signed 03/02/2026 | NAD83, New York State Plane, Long Island Zone (3104), U.S. survey feet; site grid values from R-100 | Already in EPSG:2263. Used to fit the drawing. | 0.05 ft at 95% confidence, network RTK. | CP-3 was destroyed and was not used. The CP-5 cap is bent; the surveyor accepted it. The sheet lists northing before easting. |
| Roof asset register | BWT\_RoofAssetRegister\_2026-02.xlsx | Bruckner Wholesale Terminal Cooperative, Inc., Facilities Dept. (J. Bennett) | 02/27/2026 | None (table) | Joined to the sections by roof number. | Register areas agree with the mapped net areas within 0.1%. | Governs section numbers and limits. Source of year, system, insulation, warranty and leak calls (calendar years 2023 to 2025). Warranty terms were not supplied. F-2 and GH-1 were left out. |
| Roof core log | PadillaRoofing\_CoreLog\_26-014.xlsx | Padilla Roofing &amp; Sheet Metal Corp. (J. Padilla) | Cut 03/17 and 03/18/2026; oven dried 03/19/2026 | NAD83 latitude and longitude, decimal degrees | Reprojected from NAD83 geographic (EPSG:4269). | 0.05 to 0.14 ft horizontal, as logged per core (network RTK). | 29 cores, cut 7 and 8 days after the flight. Each shows one point only. PR-19 is 1.7 ft outside IR-23 and was assigned to it (within 3 ft). PR-20 is wet with no outline; see the E-2 note. |
| Building footprints | NYC\_BuildingFootprints\_extract\_20260316.geojson | City of New York | Extract 03/16/2026; records last edited 2017 to 2023 | WGS 84 latitude and longitude | Reprojected with no datum shift. | Photogrammetric. Building centers fall 0.5 to 1.5 ft from the fitted drawing. | A check only; our data were not moved to match. Source of BIN, BBL, roof height, ground elevation and year built. 8 of the 17 footprints carry a surveyed section. Building G is on tax lot 2027910040; the others are on 2027910005. |
