# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BWT\_26-014\_Integrated\_Roof\_Data\_Set.gpkg

[Open the file](output/BWT_26-014_Integrated_Roof_Data_Set.gpkg) · map data, 216 KB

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
| 1 | (binary) | 2124611 | 2027910005 | 31.4 | 14 | 1964 |
| 2 | (binary) | 2124612 | 2027910005 | 33 | 13 | 1966 |
| 3 | (binary) | 2124613 | 2027910005 | 28.75 | 14 | 1964 |
| 4 | (binary) | 2124614 | 2027910005 | 30.12 | 13 | 1967 |
| 5 | (binary) | 2124615 | 2027910005 | 36.6 | 12 | 1971 |
| 6 | (binary) | 2124616 | 2027910005 | 24.3 | 12 | 1964 |
| 7 | (binary) | 2124617 | 2027910040 | 35.21 | 11 | 1973 |
| 8 | (binary) | 2127093 | 2027910005 | 19.5 | 12 | 2003 |

## BWT\_26-014\_Roof\_Moisture\_Map.pdf

[Open the file](output/BWT_26-014_Roof_Moisture_Map.pdf) · PDF, 1.4 MB

```
A-1   4.4%
A-2   29.0%
A-3   7.4%
A-4   0.0%
B-1   5.6%
B-2   13.2%
B-3   9.7%
B-4   4.6%
C-1   2.4%
C-2   9.7%
C-3   38.7%
D-1   2.4%
D-2   0.0%
D-3/4   13.7%
E-1   20.6%
E-2   3.1%†
E-3   0.0%
E-4   8.1%
F-1   14.4%
G-1   8.9%
G-2   27.8%*
G-3   2.9%
0
100
200
300 ft
1 inch = 100 feet when printed at 11 x 17, actual size
N
GRID
SECTIONS 25 PERCENT WET OR MORE
Section
Percent wet
Wet area
Net roof area
C-3
38.7%
4,125 sf
10,671 sf
A-2
29.0%
3,345 sf
11,519 sf
G-2
27.8%*
6,200 sf
22,302 sf
* G-2 passes 25 percent only if IR-34 (800 sf, not cored) is counted as wet. Its
confirmed area alone is 24.2 percent.
LEGEND
Section 25 percent wet or more
Other roof section
A-1  4.4%
Section number and percent wet
Penthouse (not part of the section)
Infrared anomalies, by status
Confirmed: a core was wet or damp
Unverified: suspect wet, not cored (counted)
Rejected: every core was dry (not counted)
Not moisture: heat source or patch
Roof cores, by result
Wet
Damp (counts as wet)
Dry
READ WITH THE MAP
† E-2: core PR-20 was wet where infrared showed nothing. The extent is
unknown, so 3.1 percent is not evidence of a dry roof.
IR-11 (B-4) and IR-18 (D-1) look warm, but their cores were dry. They are not
counted as wet.
C-3: deck rust is reported. Have the deck checked before crews or materials go
on this roof.
Background: relative apparent temperature; lighter is warmer. A warm area is
not in itself proof of moisture. See the roof schedule for notes on every
section.
COORDINATES AND SOURCES
Coordinate system: NAD83 / New York Long Island (US survey feet), EPSG:2263.
Thermal mosaic and anomalies: Hellgate Aerial Infrared, Inc., flown March 10, 2026;
1.1 ft horizontal RMSE.
Roof plan: Corlear & Vann Architects, P.C., Drawing R-100 Rev. 1, 09/16/2019, fitted to
control by Wilson & Amador Land Surveying, P.L.L.C. (WA-2026-0388); RMSE 0.03 ft.
Section limits and numbers: Cooperative roof asset register, 02/27/2026. Cores:
Padilla Roofing & Sheet Metal Corp., March 17 and 18, 2026. Position check: City of
New York building footprints, 03/16/2026.
Hellgate Aerial Infrared, Inc.
New York, NY
BRUCKNER WHOLESALE TERMINAL
Integrated Roof Moisture Map, Buildings A to G
Prepared for Bruckner Wholesale Terminal Cooperative, Inc.
Job
26-014
Flight date
March 10, 2026
Core dates
March 17 and 18, 2026
Scale
1" = 100'
Issued
March 2026
Sheet 1 of 1
```

## BWT\_26-014\_Roof\_Schedule.xlsx

[Open the file](output/BWT_26-014_Roof_Schedule.xlsx) · Excel workbook, 16 KB

**Sheet: Roof Schedule**

| Roof Schedule: Bruckner Wholesale Terminal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hellgate Aerial Infrared, Inc., job 26-014. Infrared flight March 10, 2026; roof cores March 17 and 18, 2026. One row per roof section, in the order of your roof asset register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Roof section | Building | City building no. (BIN) | Tax lot (BBL) | Roof height (ft) | Net roof area (sf) | Year installed | Roof system | Insulation | Warranty end | Warranty active on 3/10/26 | Leak calls 2023-25 | Confirmed wet (sf) | Suspect, not cored (sf) | Total wet (sf) | Percent wet |
| SECT\_ID | BLDG | BIN | BBL | HT\_ROOF | AREA\_SF | YR\_INST | SYSTEM | INSUL | WARR\_END | WARR\_ACT | LEAKS\_3YR | CONF\_SF | UNVER\_SF | WET\_SF | WET\_PCT |
| A-1 | A | 2124611 | 2027910005 | 31.4 | 12815 | 1998 | BUR, gravel surfaced | Perlite 1.5" |   | N | 5 | 560 | 0 | 560 | 4.4 |
| A-2 | A | 2124611 | 2027910005 | 31.4 | 11519 | 1998 | BUR, gravel surfaced | Perlite 1.5" |   | N | 16 | 3345 | 0 | 3345 | 29 |
| A-3 | A | 2124611 | 2027910005 | 31.4 | 10919 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 3 | 584 | 224 | 808 | 7.4 |
| A-4 | A | 2124611 | 2027910005 | 31.4 | 9599 | 2009 | SBS modified bitumen | Polyiso 2" | 2029-10-14 | Y | 0 | 0 | 0 | 0 | 0 |
| B-1 | B | 2124612 | 2027910005 | 33 | 14519 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 820 | 0 | 820 | 5.6 |
| B-2 | B | 2124612 | 2027910005 | 33 | 14783 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 10 | 1696 | 256 | 1952 | 13.2 |
| B-3 | B | 2124612 | 2027910005 | 33 | 13775 | 2011 | EPDM, fully adhered | Polyiso 2.5" | 2026-06-30 | Y | 4 | 724 | 610 | 1334 | 9.7 |
| B-4 | B | 2124612 | 2027910005 | 33 | 12991 | 1996 | BUR, gravel surfaced | Perlite 1.5" | 2011-08-31 | N | 3 | 600 | 0 | 600 | 4.6 |
| C-1 | C | 2124613 | 2027910005 | 28.75 | 13991 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 1 | 0 | 330 | 330 | 2.4 |
| C-2 | C | 2124613 | 2027910005 | 28.75 | 13167 | 2008 | SBS modified bitumen | Polyiso 2" | 2023-10-31 | N | 7 | 720 | 556 | 1276 | 9.7 |
| C-3 | C | 2124613 | 2027910005 | 28.75 | 10671 | 1994 | BUR, gravel surfaced | Fiberglass 1.75" |   | N | 25 | 4125 | 0 | 4125 | 38.7 |
| D-1 | D | 2124614 | 2027910005 | 30.12 | 10491 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 1 | 0 | 256 | 256 | 2.4 |
| D-2 | D | 2124614 | 2027910005 | 30.12 | 9759 | 2012 | EPDM, fully adhered | Polyiso 2.5" | 2032-09-14 | Y | 0 | 0 | 0 | 0 | 0 |
| D-3/4 | D | 2124614 | 2027910005 | 30.12 | 18094 | 2022 | TPO, mechanically attached | Polyiso 3" | 2042-07-31 | Y | 4 | 2480 | 0 | 2480 | 13.7 |
| E-1 | E | 2124615 | 2027910005 | 36.6 | 7853 | 2006 | SBS modified bitumen | Polyiso 2" | 2021-05-31 | N | 11 | 1330 | 288 | 1618 | 20.6 |
| E-2 | E | 2124615 | 2027910005 | 36.6 | 7751 | 2006 | SBS modified bitumen | Perlite 1.5" | 2021-05-31 | N | 4 | 0 | 240 | 240 | 3.1 |
| E-3 | E | 2124615 | 2027910005 | 36.6 | 7343 | 2006 | SBS modified bitumen | Polyiso 2" | 2021-05-31 | N | 0 | 0 | 0 | 0 | 0 |
| E-4 | E | 2127093 | 2027910005 | 19.5 | 7279 | 2017 | TPO, fully adhered | Polyiso 3" | 2037-04-30 | Y | 2 | 592 | 0 | 592 | 8.1 |
| F-1 | F | 2124616 | 2027910005 | 24.3 | 22438 | 2001 | BUR, gravel surfaced | Perlite 1.5" | 2021-09-30 | N | 8 | 3230 | 0 | 3230 | 14.4 |
| G-1 | G | 2124617 | 2027910040 | 35.21 | 22302 | 2010 | EPDM, ballasted | Polyiso 2.5" | 2025-11-30 | N | 5 | 1240 | 740 | 1980 | 8.9 |
| G-2 | G | 2124617 | 2027910040 | 35.21 | 22302 | 1997 | BUR, gravel surfaced | Perlite 1.5" |   | N | 19 | 5400 | 800 | 6200 | 27.8 |
| G-3 | G | 2124617 | 2027910040 | 35.21 | 23882 | 2019 | TPO, fully adhered | Polyiso 3" | 2039-05-31 | Y | 1 | 690 | 0 | 690 | 2.9 |
| SITE TOTAL |   |   |   |   | 298243 |   |   |   |   |   | 133 | 28136 | 4300 | 32436 | 10.9 |
| How to read the figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Confirmed wet: infrared shows suspect wet insulation and at least one core in or beside the area was wet or damp. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Suspect, not cored: infrared shows suspect wet insulation but no core has tested it. It counts toward total wet until a core shows otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not counted: areas where every core was dry (IR-11 on B-4, IR-18 on D-1), heat sources and repair patches. They remain on the map and in the GeoPackage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Percent wet is total wet area divided by net roof area (penthouses excluded). The 25 percent test is made before the percentage is rounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A blank warranty end means your register lists no warranty or an aged-out one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sources**

| Sources |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Everything is delivered in NAD83 / New York Long Island (US survey feet), EPSG:2263. WGS 84 and all NAD83 realizations are treated as the same; no datum shift was applied. |   |   |   |   |   |   |   |
| Source | File | Originator | Date | Original coordinate system | How brought into EPSG:2263 | Accuracy or fit | Limits on use |
| Thermal mosaic | BWT\_thermal\_mosaic\_20260310\_30cm.tif | Hellgate Aerial Infrared, Inc. | Flown 03/10/2026, 20:12 to 20:49 EDT | NAD83 / UTM zone 18N, meters (EPSG:26918) | Reprojected for the map background only; pixel values were not used in any calculation. | 0.34 m (1.1 ft) horizontal RMSE on 6 check points. 30 cm pixels. | Shows relative apparent temperature, not true temperature and not moisture itself. Moisture can be masked by ballast, extra gravel, overlay boards or wet layers deep in the roof. |
| Infrared anomaly polygons | BWT\_IR\_anomalies\_20260310.geojson | Hellgate Aerial Infrared, Inc. (B. Mills) | Digitized 03/12 and 03/13/2026 | NAD83 / UTM zone 18N, meters (EPSG:26918) | Reprojected by formula. Outlines were not redrawn; they were only split at section lines (IR-03, IR-08). | Same as the mosaic, 1.1 ft. Pieces under 10 sf or off the roof were dropped as registration effects: 3.5 sf of IR-17 on C-2 and 3.3 sf of IR-14 past the C-2 parapet. | An interpretation of surface temperature. 10 of the 30 suspect wet areas have not been cored. |
| Roof key plan, Drawing R-100 Rev. 1 | BWT\_R-100\_RoofKeyPlan\_2019.dxf | Corlear &amp; Vann Architects, P.C. | 09/16/2019 | Terminal site grid, feet (local, not State Plane) | Least-squares four-parameter (similarity) fit to surveyed points CP-1, CP-2, CP-4 and CP-5. Rotation -15.7980 degrees (15.7980 clockwise); scale 0.999954; shift E 1,010,310.28, N 230,455.85 ft. | RMSE 0.029 ft (limit 0.25 ft). Residuals, ft: CP-1 0.038; CP-2 0.033; CP-4 0.016; CP-5 0.025. Checked against the City footprints: buildings agree to within about 1 to 2 ft, with the City outlines mostly about 1 ft to the southeast. Our lines were not moved to match. | Older than the 2022 re-roofing of D-3/4 and the 2021 demolition of F-2, so the register governs: D-3 and D-4 were merged, and F-2 and its drain RD-36 left out. Drains were measured in July and August 2019; check those on D-3/4 on site. |
| Survey control sheet, WA-2026-0388 | WA-2026-0388\_ControlSheet.pdf | Wilson &amp; Amador Land Surveying, P.L.L.C. (D. Wilson, L.S.) | Field 02/26/2026; signed 03/02/2026 | NAD83 State Plane, New York Long Island (3104), US survey feet; also lists site grid values | Already in EPSG:2263. Used as the target of the site grid fit. | 0.05 ft horizontal at 95 percent confidence. | CP-3 was destroyed and has no State Plane value, so it was not used. Northing is listed before easting. Site grid values are record values from R-100. |
| Roof asset register | BWT\_RoofAssetRegister\_2026-02.xlsx | Bruckner Wholesale Terminal Cooperative, Inc., Facilities (J. Bennett) | Updated 02/27/2026 | None (table) | Joined to the drawing by section number (RS-A1 to A-1, and so on; RS-D3 and RS-D4 to D-3/4). | Net areas match the register on every section; the largest difference is 0.05 percent. | Source of roof type, insulation, warranty and leak calls; these were not checked independently. Warranty terms were not reviewed. F-2 (demolished) and GH-1 (outside the survey) were left out. |
| Roof core log | PadillaRoofing\_CoreLog\_26-014.xlsx | Padilla Roofing &amp; Sheet Metal Corp. (J. Padilla) | Cut 03/17 and 03/18/2026; dried 03/19/2026 | NAD83 latitude and longitude, decimal degrees | Projected by formula. | GNSS rover, 0.05 to 0.14 ft horizontal. 29 cores: 17 wet, 2 damp, 10 dry. Damp is counted as wet. | Each core tests one spot about a week after the flight. PR-19 was cut 1.7 ft outside IR-23 and is assigned to it (3 ft rule). PR-20 was wet with no infrared outline. Sample bags are kept only to 04/30/2026. |
| City building footprints | NYC\_BuildingFootprints\_extract\_20260316.geojson | City of New York | Extract 03/16/2026; footprints last edited 2017 to 2023 | WGS 84 latitude and longitude (GeoJSON default) | Projected by formula. | Photogrammetric; no accuracy stated in the extract. Agrees with the fitted drawing to about 1 to 2 ft. | Used only as a check and for BIN, BBL, height, ground elevation and year built. E-4 has its own BIN (2127093). Building G is on a separate tax lot (BBL 2027910040). |
