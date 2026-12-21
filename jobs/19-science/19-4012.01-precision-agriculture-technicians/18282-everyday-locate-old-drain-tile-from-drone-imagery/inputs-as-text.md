# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TL-3\_tile\_locate\_files.docx

[Open the file](inputs/TL-3_tile_locate_files.docx) · Word document, 37 KB

#### TL-3 Tile locate files

Normanskill Land Drainage, Inc. Mapping group Rev. 4, March 2025

Every tile locate goes to design as three files named with the job number: 00-000_tile_points.csv, 00-000_tile_lines.dxf and 00-000_location_sheet.pdf.

##### Grid

NAD83(2011), New York State Plane East, US survey feet. Latitude and longitude on the same datum. No elevations on tile points.

##### Points file

One header row, then one row per point, in this column order:

| Column              | What goes in it                                                                                                                           |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Point               | Line name plus position: M-OUT, M-B1, M-E, L1-J, L1-E, L7-B1. Bends are numbered from the main outward (on the main, from the outlet up). |
| Northing, Easting   | Feet, 2 decimals                                                                                                                          |
| Latitude, Longitude | Decimal degrees, 8 decimals, west negative                                                                                                |
| Line                | M, L1, L2 and so on, R1 for randoms. Keep the names on the original tile plan if there is one.                                            |
| Code                | OUT outlet, BEND, JCT where a line meets the main, END upper end, BLOW blowout                                                            |
| Source              | IMG read off the corrected image; GPS shot with the rover; PRJ worked out from other points                                               |
| Note                | Anything the crew should know, otherwise blank                                                                                            |

If two lines share a point, give each line its own row. A blowout is named for its line, L5-BLOW.

##### Lines file

DXF at full grid coordinates, units feet. One open polyline per tile line, drawn from its low end to its upper end. Layers: TILE-MAIN, TILE-LATERAL, TILE-RANDOM, TILE-POINTS (points with their names). Use a dashed linetype for a lateral located by probe only.

##### Location sheet

One 11 x 17 PDF at a standard engineering scale. Corrected image underneath, tile lines and names on top, grid ticks with values, north arrow and bar scale. Include the point list, and a small control box showing the targets used, the residual at each one, and how far the finished lines miss the probe hits.

## knight\_f07\_1984\_tile\_sketch.pdf

[Open the file](inputs/knight_f07_1984_tile_sketch.pdf) · PDF, 202 KB

1 drawn or scanned page (202 KB).

## knight\_f07\_field\_sheets.pdf

[Open the file](inputs/knight_f07_field_sheets.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Form FS-1
Page 1 of 2
NORMANSKILL LAND DRAINAGE, INC.
Daily field sheet: drone flight
Job
25-061 (survey)   Knight Farm, Field 7, Altamont NY
Date
Thursday, April 24, 2025
Crew
Andre Li, Ebony Banks
Weather
Sunny, 58 F, wind W 6 to 8. 0.9 in. of rain ended Tuesday night.
Ground
Corn silage ground, chiseled last fall, not worked yet. North end is still in rye.
Rover
NYSNet VRS, NAD83(2011), NY State Plane East, US survey feet, GEOID18
Check point K1
Our rebar and cap at the lane. N 1411960.02   E 623717.69   El. 340.67
Time
Notes
08:52
Checked in on K1, good.
09:04
Set and shot seven 4 ft checker targets, GT1 to GT7. Every shot is on the center point of the checker.
09:47
GT5 is close to the trees on the NE corner and would only float. Waited it out and re-shot it as GT5A with a
good fix. Target never moved.
10:24
Checked out on K1.
10:40
Flew 340 ft above ground, 80/75 overlap, 212 photos. Drone position is its own GPS only. No base running
and no targets used in the processing.
11:10
Tile lines are showing up well in the bare ground, drying out lighter. Nothing showing in the rye. Faint dark
strip across the south half is the old fence row.

--- page 2 of 2 ---
Form FS-1
Page 2 of 2
NORMANSKILL LAND DRAINAGE, INC.
Daily field sheet: tile probing
Job
25-061 (survey)   Knight Farm, Field 7, Altamont NY
Date
Thursday, November 13, 2025
Crew
Andre Li, Ebony Banks
Weather
Overcast, 44 F. Ground moist, probe going in easily.
Rover
Same setup as April 24. Checked in and out on K1.
Time
Notes
08:55
Outlet found in the ditch bank, 8 in. CMP, running about a third full.
09:10
Probed the main in the grass bank and again in the field, then one hit each on R1, L3 and L8. All probe
shots are over the center of the pipe.
10:09
Blowout on L5. Flagged it and told Kenneth to keep the spreader away from it.
10:52
North end, where the April picture could not see anything. Hit the main, then dug up the far end of it. The
main stops at L12 with an elbow. No pipe carries on north.
11:52
Three hits on L12. Stepped past the last one at 5 ft and 10 ft and found nothing (N1, N2). Calling P9 the
end of L12.
13:08
Same thing on L11, three hits. P10 is the end, nothing past it (N3, N4). Did not dig where L11 ties into the
main.
13:55
Checked out on K1. Holes filled.
```

## knight\_f07\_ortho\_20250424.jgw

[Open the file](inputs/knight_f07_ortho_20250424.jgw) · JGW file, 1 KB

```
0.3000000000
0.0000000000
0.0000000000
-0.3000000000
622776.1000
1412925.2000
```

## knight\_f07\_ortho\_20250424.jpg

[Open the file](inputs/knight_f07_ortho_20250424.jpg) · picture, 1.4 MB

Picture, 3328 x 3641 pixels (1,448 KB).

## knight\_f07\_ortho\_20250424.prj

[Open the file](inputs/knight_f07_ortho_20250424.prj) · PRJ file, 1 KB

```
PROJCS["NAD_1983_2011_StatePlane_New_York_East_FIPS_3101_Ft_US",GEOGCS["GCS_NAD_1983_2011",DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Transverse_Mercator"],PARAMETER["False_Easting",492125.0],PARAMETER["False_Northing",0.0],PARAMETER["Central_Meridian",-74.5],PARAMETER["Scale_Factor",0.9999],PARAMETER["Latitude_Of_Origin",38.8333333333333],UNIT["US survey foot",0.304800609601219]]
```

## knight\_f07\_rover\_export.csv

[Open the file](inputs/knight_f07_rover_export.csv) · CSV table, 4 KB

| Point | Northing\_ft | Easting\_ft | Elev\_ft | Code | Latitude | Longitude | HRMS\_ft | VRMS\_ft | Solution | Sats | PDOP | Time | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K1 | 1411960.009 | 623717.673 | 340.66 | CHK | 42.70811785 | -74.01036837 | 0.045 | 0.076 | FIXED | 19 | 1.1 | 2025-04-24 08:52 | open check on K1 |
| GT1 | 1411991.015 | 623664.206 | 339.39 | GT | 42.70820378 | -74.01056664 | 0.033 | 0.050 | FIXED | 20 | 1.2 | 2025-04-24 09:04 |   |
| GT2 | 1411909.435 | 623097.939 | 347.16 | GT | 42.70798891 | -74.01267529 | 0.033 | 0.058 | FIXED | 21 | 1.5 | 2025-04-24 09:13 |   |
| GT3 | 1412328.069 | 622972.964 | 348.57 | GT | 42.70913961 | -74.01313130 | 0.036 | 0.057 | FIXED | 17 | 1.5 | 2025-04-24 09:24 |   |
| GT4 | 1412771.580 | 622832.833 | 350.62 | GT | 42.71035880 | -74.01364319 | 0.032 | 0.057 | FIXED | 17 | 1.0 | 2025-04-24 09:36 |   |
| GT5 | 1412879.793 | 623557.329 | 340.46 | GT | 42.71064426 | -74.01094515 | 1.460 | 2.406 | FLOAT | 9 | 3.4 | 2025-04-24 09:47 | no fix, trees |
| GT5A | 1412882.035 | 623555.435 | 340.46 | GT | 42.71065044 | -74.01095214 | 0.044 | 0.070 | FIXED | 17 | 1.3 | 2025-04-24 09:58 | re-shot GT5, good fix |
| GT7 | 1412486.464 | 623557.359 | 340.53 | GT | 42.70956498 | -74.01095351 | 0.046 | 0.079 | FIXED | 16 | 1.4 | 2025-04-24 10:06 |   |
| GT6 | 1412379.511 | 623303.961 | 344.17 | GT | 42.70927552 | -74.01189864 | 0.030 | 0.051 | FIXED | 16 | 1.5 | 2025-04-24 10:12 |   |
| K1-2 | 1411960.024 | 623717.669 | 340.69 | CHK | 42.70811789 | -74.01036838 | 0.030 | 0.048 | FIXED | 18 | 1.6 | 2025-04-24 10:24 | close check on K1 |
| K1-3 | 1411960.051 | 623717.663 | 340.64 | CHK | 42.70811796 | -74.01036841 | 0.039 | 0.063 | FIXED | 19 | 1.3 | 2025-11-13 08:40 | open check on K1 |
| OUT1 | 1412044.356 | 623732.660 | 334.92 | OUT | 42.70834906 | -74.01031079 | 0.049 | 0.076 | FIXED | 18 | 1.2 | 2025-11-13 08:55 | 8in CMP outlet, c/l of pipe at end, flowing 1/3 |
| DB1 | 1412043.686 | 623741.204 | 333.48 | DB | 42.70834708 | -74.01027901 | 0.049 | 0.083 | FIXED | 20 | 1.4 | 2025-11-13 08:58 | ditch bottom at outlet |
| P1 | 1412065.115 | 623705.651 | 338.77 | PRB | 42.70840645 | -74.01041083 | 0.042 | 0.072 | FIXED | 16 | 1.1 | 2025-11-13 09:10 | hit main 3.4 ft, grass bank |
| P2 | 1412345.764 | 623634.315 | 339.93 | PRB | 42.70917768 | -74.01067021 | 0.047 | 0.075 | FIXED | 21 | 1.5 | 2025-11-13 09:22 | hit main 3.6 ft |
| P3 | 1411966.671 | 623306.204 | 344.22 | PRB | 42.70814266 | -74.01189917 | 0.033 | 0.057 | FIXED | 16 | 1.4 | 2025-11-13 09:41 | hit R1 2.6 ft |
| P4 | 1412223.949 | 623360.186 | 343.25 | PRB | 42.70884777 | -74.01169279 | 0.041 | 0.070 | FIXED | 16 | 1.0 | 2025-11-13 09:58 | hit L3 2.9 ft |
| BO1 | 1412359.433 | 623386.156 | 342.84 | BLOW | 42.70921912 | -74.01159325 | 0.035 | 0.053 | FIXED | 18 | 1.5 | 2025-11-13 10:09 | blowout hole on L5, about 4 ft across, tile caved in, flagged |
| P5 | 1412514.590 | 623085.238 | 347.01 | PRB | 42.70964964 | -74.01270956 | 0.038 | 0.068 | FIXED | 20 | 1.6 | 2025-11-13 10:31 | hit L8 2.8 ft |
| P6 | 1412794.593 | 623548.941 | 340.49 | PRB | 42.71041061 | -74.01097819 | 0.029 | 0.051 | FIXED | 15 | 1.5 | 2025-11-13 10:52 | hit main 3.3 ft, cover crop |
| DUG1 | 1412851.827 | 623537.937 | 340.72 | DUG | 42.71056783 | -74.01101790 | 0.043 | 0.065 | FIXED | 22 | 1.4 | 2025-11-13 11:35 | opened up: 6in x 4in elbow, main ends here and turns into L12 |
| P7 | 1412844.655 | 623490.533 | 341.50 | PRB | 42.71054890 | -74.01119444 | 0.028 | 0.043 | FIXED | 21 | 1.6 | 2025-11-13 11:52 | hit L12 3.0 ft |
| P8 | 1412799.688 | 623200.985 | 345.23 | PRB | 42.71043011 | -74.01227276 | 0.032 | 0.051 | FIXED | 19 | 1.1 | 2025-11-13 12:04 | hit L12 2.8 ft |
| P9 | 1412747.177 | 622858.520 | 350.27 | PRB | 42.71029144 | -74.01354814 | 0.048 | 0.083 | FIXED | 19 | 1.3 | 2025-11-13 12:21 | last hit L12 2.6 ft |
| N1 | 1412746.339 | 622853.519 | 350.34 | NIL | 42.71028922 | -74.01356676 | 0.041 | 0.069 | FIXED | 21 | 1.4 | 2025-11-13 12:24 | nothing |
| N2 | 1412745.323 | 622848.680 | 350.41 | NIL | 42.71028651 | -74.01358479 | 0.045 | 0.071 | FIXED | 20 | 1.2 | 2025-11-13 12:26 | nothing |
| P10 | 1412682.600 | 622879.083 | 349.93 | PRB | 42.71011391 | -74.01347301 | 0.038 | 0.064 | FIXED | 15 | 1.4 | 2025-11-13 13:08 | last hit L11 2.7 ft |
| N3 | 1412681.953 | 622873.779 | 350.02 | NIL | 42.71011222 | -74.01349276 | 0.033 | 0.053 | FIXED | 16 | 1.2 | 2025-11-13 13:11 | nothing |
| N4 | 1412681.262 | 622869.027 | 350.10 | NIL | 42.71011040 | -74.01351046 | 0.031 | 0.051 | FIXED | 17 | 1.0 | 2025-11-13 13:12 | nothing |
| P11 | 1412733.419 | 623202.388 | 345.34 | PRB | 42.71024825 | -74.01226897 | 0.033 | 0.054 | FIXED | 23 | 1.3 | 2025-11-13 13:25 | hit L11 2.9 ft |
| P12 | 1412781.316 | 623510.665 | 341.11 | PRB | 42.71037478 | -74.01112090 | 0.048 | 0.082 | FIXED | 22 | 1.4 | 2025-11-13 13:37 | hit L11 3.1 ft |
| K1-4 | 1411960.008 | 623717.682 | 340.67 | CHK | 42.70811784 | -74.01036834 | 0.032 | 0.054 | FIXED | 21 | 1.5 | 2025-11-13 13:55 | close check on K1 |
