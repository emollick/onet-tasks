# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0117\_coordinates\_and\_calculations.xlsx

[Open the file](output/26-0117_coordinates_and_calculations.xlsx) · Excel workbook, 255 KB

**Sheet: Summary**

| Job 26-0117  Bee Canyon Teleport: axis positions for ANT-1 and ANT-2 |   |   |   |   |
|---|---|---|---|---|
| Field work 20 to 29 January 2026. Blue = measured or published input, black = calculated. Sheets C1 to C9 are the calculations. |   |   |   |   |
| Axis point | Unit | ANT-1 | ANT-2 | Where / note |
| MADISON  ITRF2020, 2026.50 |   |   |   |   |
| X | m | -2,518,069.69 | -2,517,898.28 | Full set on For Madison and FD-12 |
| Y | m | -4,634,620.50 | -4,634,593.99 |   |
| Z | m | 3,574,877.08 | 3,575,037.19 |   |
| Axis offset | m | 0.0027 | 0.7094 | Measured |
| SHARON  NAD 83, NAVD 88 |   |   |   |   |
| Latitude | d-m-s | 34-18-25.2 N | 34-18-31.4 N |   |
| Longitude | d-m-s | 118-30-57.5 W | 118-30-52.1 W |   |
| Ground elevation | m | 469.652 | 473.188 | Today, from GPS |
| Axis above ground | m | 5.9485 | 5.8115 |   |
| PAUL  NAD 83(2011) 2010.00, Zone 5 |   |   |   |   |
| Northing | US survey ft | 1,934,508.19 | 1,935,134.10 |   |
| Easting | US survey ft | 6,405,846.74 | 6,406,302.53 |   |
| Elevation | US survey ft | 1559.41 | 1570.57 | Bench mark L 1158 as published |
| Read before use |   |   |   |   |
| ANT-2: the axes do not cross. Every ANT-2 position here is on the lower axis. The upper axis is 0.709 m (2.33 ft) higher. |   |   |   |   |
| The three sets are on different systems and cannot be swapped. Madison's and Sharon's latitudes and longitudes differ by about 2 m. |   |   |   |   |
| Sharon's and Paul's elevations differ by 0.29 m (0.95 ft) on purpose. See C8. |   |   |   |   |
| ANT-1 moves 2.16 m in the tracking software. See Old vs new. |   |   |   |   |
| Not yet independently checked. |   |   |   |   |
| Sheets |   |   |   |   |
| Old vs new | 2012 certificate against 2026 |   |   |   |
| Decisions | Judgment calls |   |   |   |
| C1 Stations | Reference stations, weekly residuals, site velocity |   |   |   |
| C2 GNSS | Vectors, network adjustment, checks |   |   |   |
| C3 Levels | Levels, bench-mark check, elevations |   |   |   |
| C4 TS data | Every total station shot, corrections, residuals |   |   |   |
| C5 Targets | Target positions used for the circle check |   |   |   |
| C6 Axis fit | Site adjustment, mount parameters, checks |   |   |   |
| C7 Transform | Live conversion to every delivered coordinate |   |   |   |
| C8 Elevations | Axis heights, GPS against bench marks |   |   |   |
| C9 Error budget | FD-12 SIGMA values |   |   |   |

**Sheet: For Madison**

| Station parameters, ITRF2020, epoch 2026.50 |   |   |   |   |
|---|---|---|---|---|
| Same numbers as FD-12. Tracker applies VEL and AXIS OFFSET itself. |   |   |   |   |
| Field | Unit | ANT-1 | ANT-2 | Remark |
| MOUNT |   | AZEL | XY |   |
| FRAME |   | ITRF2020 | ITRF2020 |   |
| EPOCH | decimal yr | 2026.5 | 2026.5 | 1 July 2026, as preset on the form |
| REF X | m | -2,518,069.69 | -2,517,898.28 |   |
| REF Y | m | -4,634,620.50 | -4,634,593.99 |   |
| REF Z | m | 3,574,877.08 | 3,575,037.19 |   |
| REF latitude (GRS 80) | deg, + north | 34.307 | 34.3087 |   |
| REF longitude (GRS 80) | deg, + east | -118.516 | -118.514 | West, so negative |
| REF height (GRS 80) | m | 440.529 | 443.947 | Ellipsoid height, not elevation |
| VEL X | m/yr | -0.0288 | -0.0288 |   |
| VEL Y | m/yr | 0.0254 | 0.0254 |   |
| VEL Z | m/yr | 0.0129 | 0.0129 |   |
| AXIS OFFSET | m | 0.0027 | 0.7094 | Measured. ANT-2 nominal is 0.711 |
| SIGMA east | mm, 1-sigma | 2 | 3 |   |
| SIGMA north | mm, 1-sigma | 2 | 3 |   |
| SIGMA up | mm, 1-sigma | 5 | 5 |   |
| ANT-2: the two axes do not cross. REF is on the lower (X) axis, at the point directly under the upper (Y) axis. The tracker adds the 0.7094 m itself. Do not raise REF to the upper axis as well. |   |   |   |   |
| ANT-2: the lower axis points 0.37 deg west of true north. FD-12 has no field for this. If the tracker assumes an exact north-south axis, the pointing calibration needs to absorb it. |   |   |   |   |
| ANT-1: the old position is about 2.16 m away (see Old vs new). Load both dishes together so they are in one frame. |   |   |   |   |
| These are ITRF2020 coordinates. They are not interchangeable with the NAD 83 values on the other sheets (about 2 m apart). |   |   |   |   |

**Sheet: For Sharon**

| License filing: NAD 83 latitude and longitude, ground elevation, axis height |   |   |   |
|---|---|---|---|
| Meters. NAD 83(2011) epoch 2010.00, NAVD 88. |   |   |   |
| Item | ANT-1 | ANT-2 | Remark |
| Latitude, NAD 83 (deg-min-sec) | 34-18-25.2 N | 34-18-31.4 N | Axis point. 0.1 second is about 3 m. |
| Longitude, NAD 83 (deg-min-sec) | 118-30-57.5 W | 118-30-52.1 W |   |
| Ground elevation above mean sea level (m) | 469.652 | 473.188 | NAVD 88, today, from GPS with GEOID18. At the brass plug, level with finished ground. |
| Axis point above ground (m) | 5.9485 | 5.8115 | ANT-2: lower axis. Upper axis is 0.71 m higher. |
| Axis point above mean sea level (m) | 475.601 | 479 | Sum of the two rows above. |
| For comparison: ground elevation from the 1991 bench-mark values (m) | 469.362 | 472.898 | Not for the filing. This is the basis of Paul's elevations. |
| The axis height is not the overall height of the dish. If the form asks for the top of the antenna, that is a different number and was not measured. |   |   |   |

**Sheet: For Paul**

| Axis points for the base drawing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| NAD 83(2011) epoch 2010.00, California State Plane Zone 5 (0405), NAVD 88, US survey feet (1 m = 3937/1200 ft). |   |   |   |   |   |   |
| Point | Northing (US ft) | Easting (US ft) | Elevation (US ft) | Elevation basis | Elevation (m) | Remark |
| ANT-1 axis point | 1,934,508.19 | 6,405,846.74 | 1559.41 | L 1158 as published | 475.31 | Azimuth and elevation axes meet here |
| ANT-2 axis point | 1,935,134.10 | 6,406,302.53 | 1570.57 | L 1158 as published | 478.709 | Lower (X) axis. The upper axis is 2.33 ft higher |
| Control pillars, top of plate |   |   |   |   |   |   |
| Pillar | Northing (US ft) | Easting (US ft) | Elevation (US ft) | Elevation basis | Elevation (m) |   |
| P1 | 1,934,546.34 | 6,405,755.04 | 1545.21 | L 1158 as published | 470.982 |   |
| P2 | 1,934,591.98 | 6,405,943.31 | 1542.35 | L 1158 as published | 470.108 |   |
| P3 | 1,934,388.75 | 6,405,824.59 | 1538.55 | L 1158 as published | 468.951 |   |
| P4 | 1,935,026.09 | 6,406,166.29 | 1556.37 | L 1158 as published | 474.382 |   |
| P5 | 1,935,072.96 | 6,406,411.23 | 1553.88 | L 1158 as published | 473.624 |   |
| P6 | 1,935,269.92 | 6,406,279.92 | 1561.15 | L 1158 as published | 475.838 |   |
| Slab plugs |   |   |   |   |   |   |
| S1 (ANT-1 slab) |   |   | 1539.9 | L 1158 as published | 469.362 |   |
| S2 (ANT-2 slab) |   |   | 1551.5 | L 1158 as published | 472.898 |   |
| Grid bearing correction |   |   | -0.2941 | deg convergence at ANT-1 |   |   |
| Combined factor, grid / ground |   |   | 0.9999 | grid distances are about 0.12 ft per 1000 ft shorter than taped ground distances |   |   |
| Bench marks: K 1158 and L 1158 disagree by 0.15 ft. These elevations use L 1158. Any drawing elevation that came from K 1158 alone needs 0.15 ft added to match. |   |   |   |   |   |   |
| Feet are US survey feet. Read as international feet, the points would plot about 12.8 ft off in easting and 3.9 ft in northing. |   |   |   |   |   |   |
| GPS puts the whole hill 0.95 ft above these bench-mark values (C8). Cut, fill and grades are unaffected, but do not mix in GPS-derived elevations without shifting them. |   |   |   |   |   |   |

**Sheet: Old vs new**

| ANT-1: 2012 certificate against 2026 position |   |   |   |   |   |
|---|---|---|---|---|---|
| Why the two differ by about 2.16 m. |   |   |   |   |   |
| Coordinates as numbers |   |   |   |   |   |
|   | X (m) | Y (m) | Z (m) |   |   |
| 2012 certificate, labeled WGS 84 | -2,518,068.45 | -4,634,622.26 | 3,574,876.93 |   |   |
| 2026 position, ITRF2020 at 2026.50 (FD-12) | -2,518,069.69 | -4,634,620.50 | 3,574,877.08 |   |   |
| 2026 position, ITRF2020 at 2010.00 | -2,518,069.22 | -4,634,620.91 | 3,574,876.86 |   |   |
| 2026 position, NAD 83(2011) at 2010.00 | -2,518,068.45 | -4,634,622.23 | 3,574,876.93 |   |   |
| Difference, split into causes |   |   |   |   |   |
|   | East (m) | North (m) | Up (m) | 3D (m) | Why |
| A. Different datum: NAD 83(2011) to ITRF2020 | -1.299 | 0.3895 | -0.6871 | 1.5203 | The certificate says WGS 84 but its numbers are NAD 83(2011), epoch 2010.00 |
| B. Plate motion, 2010.00 to 2026.50 | -0.6176 | 0.2546 | 0.0033 | 0.668 | About 40 mm a year, to the north-west |
| C. Real disagreement between the two surveys | -0.0135 | 0.0168 | -0.0248 | 0.0328 | Within the 0.03 m / 0.04 m the 2012 surveyor claimed |
| Total: new minus old | -1.9301 | 0.6609 | -0.7086 | 2.1597 | What Madison sees when she swaps the numbers |
| Which datum is the certificate really in? New position in each candidate, minus certificate |   |   |   |   |   |
| Candidate | East (m) | North (m) | Up (m) | 3D (m) |   |
| ITRF2020 (= current WGS 84), July 2012 | -1.408 | 0.4456 | -0.7113 | 1.6392 |   |
| ITRF2020, 2005.00 | -1.1253 | 0.3291 | -0.7129 | 1.3722 |   |
| NAD 83(2011), July 2012 | -0.0749 | 0.0863 | -0.0266 | 0.1174 |   |
| NAD 83, 2007.00 | 0.0588 | -0.065 | -0.0226 | 0.0905 |   |
| NAD 83(2011), 2010.00 | -0.0135 | 0.0168 | -0.0248 | 0.0328 |   |
| Only NAD 83(2011) at 2010.00 fits to centimeters, so the label on the certificate is wrong. Network RTK services in California normally broadcast that datum. This is inferred from the numbers; the certificate itself does not say it. |   |   |   |   |   |

**Sheet: Decisions**

| Judgment calls and what they change |   |   |   |
|---|---|---|---|
| # | Question | What was done | Why, and what it changes |
| 1 | Which reference stations to hold | NWHG, TPGC, SMVE. Not SNLT or VNBL. | SNLT jumped 24 mm in late 2023; VNBL has risen about 45 mm since 2023. Holding all five at bulletin values would lower the site by about 14 mm. All five with January weekly corrections agree within 1 mm (C1, C2). |
| 2 | Which point on ANT-2 | Point on the lower (X) axis nearest the Y axis. | The axes do not cross; they are 0.709 m apart. IERS and the notes on FD-12 both call for the fixed axis. Same point given to all three people. |
| 3 | Epochs | FD-12 at 2026.50 as preset. NAD 83 at 2010.00 as Paul asked. | Site velocity interpolated from the five stations. Skipping it for Paul would be 0.59 m wrong. |
| 4 | Which bench mark for Paul | L 1158 held; K 1158 not used. | They disagree by 46 mm (0.15 ft). L is in bedrock, rated A. K is in a culvert, rated C (C3). |
| 5 | Elevation basis for Sharon and Paul | Sharon: today's elevation from GPS. Paul: published bench marks. | They differ by 0.29 m (0.95 ft). A license wants true height now; Paul's drawing must match itself (C8). |
| 6 | Feet | US survey feet. | Standard for California State Plane on NAD 83. Paul said only "feet". |
| 7 | Prism constant | +30.0 mm added to mini prisms. | Instrument was left on 0.0. Fit confirms 30.05 mm (C4, C6). |
| 8 | Weather correction | Start-of-setup readings, +14 to +25 ppm. | Instrument was left on 0 ppm. Moves ANT-2 by 5 mm; ANT-1 by 0.1 mm. |
| 9 | T12 fell, Monday 1:20 pm | Treated as a new target (T12b) from obs 225. | It went back 15 mm from where it was: 4 mm left, 8 mm forward, 12 mm up (C6). |
| 10 | Bubble out at P5, Wednesday | Split S05 into two setups at obs 746. | Horizontal circle shifted by about 32 arcsec. Shots up to obs 745 (1:40 pm) fit and are kept. |
| 11 | P2 height from GNSS | Not used; levels carry the height to P2. | 5.6 mm low against levels, next to the ANT-1 reflector. Keeping it would lower both dishes by 2 to 3 mm. |
| 12 | Vertical direction | Plumb line corrected with the GEOID18 slope. | Otherwise ANT-2 would be about 13 mm off in height. |
| 13 | Survey epoch | All site work referred to 2026.0575 (GNSS mean). | Total station followed within a week; motion in that time is under 1 mm. |

**Sheet: C1 Stations**

| C1  Reference stations: which can be held, and velocity at the site |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bulletin 2022-1 and weekly residuals 2020 to January 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Bulletin positions and velocities (ITRF2020, 2020.00) |   |   |   |   |   |   |   |   |   |   |   |
| Station | X (m) | Y (m) | Z (m) | VX (m/yr) | VY (m/yr) | VZ (m/yr) | Lat (deg) | Lon (deg) | V east (mm/yr) | V north (mm/yr) | V up (mm/yr) |
| NWHG | -2,519,687.03 | -4,627,354.86 | 3,583,016.94 | -0.029 | 0.0251 | 0.0127 | 34.3961 | -118.569 | -37.4778 | 15.1072 | 0.397 |
| VNBL | -2,518,678.95 | -4,640,628.18 | 3,566,295.96 | -0.0284 | 0.0267 | 0.0126 | 34.2148 | -118.491 | -37.6427 | 15.9962 | -1.0987 |
| TPGC | -2,531,026.39 | -4,641,829.43 | 3,556,108.24 | -0.0289 | 0.027 | 0.0142 | 34.1036 | -118.602 | -38.2628 | 17.3067 | -0.1969 |
| SNLT | -2,500,732.82 | -4,646,788.57 | 3,571,355.30 | -0.0284 | 0.0242 | 0.0124 | 34.2683 | -118.287 | -36.5073 | 14.6279 | 0.4996 |
| SMVE | -2,536,847.31 | -4,625,769.92 | 3,572,883.46 | -0.0292 | 0.0265 | 0.0137 | 34.2859 | -118.741 | -38.3548 | 16.5005 | 0.1007 |
| Weekly residuals (weekly position minus bulletin prediction), mm |   |   |   |   |   |   |   |   |   |   |   |
| Station | Last 52 wk E | Last 52 wk N | Last 52 wk U | GNSS fortnight E | GNSS fortnight N | GNSS fortnight U | 2020 to mid-2022 U | Held? | Reading |   |   |
| NWHG | -0.017 | 0.066 | 0.5415 | 0.3 | 0.2 | 3.05 | 0.2172 | YES | Flat through January 2026. |   |   |
| VNBL | 4.7075 | -2.9075 | 44.9717 | 5.25 | -4.55 | 39.8 | -0.2758 | no | Rises from early 2023, about 45 mm by 2025. Building on the valley floor: ground uplift. Bulletin no longer predicts it. |   |   |
| TPGC | -0.3075 | 0.7906 | 1.3038 | 0.65 | 0.2 | -1.3 | 0.2016 | YES | Flat. Session 2026-022 about 12 mm off in height, kept (changes result under 1 mm). |   |   |
| SNLT | 3.5642 | -5.034 | 24.0679 | 2.75 | -3.85 | 26.3 | 0.4422 | no | Jumps +4 E, -5 N, +24 U mm across a data gap, 10 Sept to 22 Oct 2023. Looks like an equipment change. Check the site log. |   |   |
| SMVE | 0.1887 | 0.0566 | 0.0717 | 0.35 | 0.25 | 4.5 | -0.1537 | YES | Flat. Eleven-week gap in 2022, no jump across it. |   |   |
| Velocity at the site: plane through the five bulletin velocities, evaluated at P1 |   |   |   |   |   |   |   |   |   |   |   |
| Station | East of P1 (km) | North of P1 (km) |   |   |   |   |   |   |   |   |   |
| NWHG | -4.856 | 9.8972 |   |   |   |   |   |   |   |   |   |
| VNBL | 2.353 | -10.2636 |   |   |   |   |   |   |   |   |   |
| TPGC | -7.8787 | -22.6289 |   |   |   |   |   |   |   |   |   |
| SNLT | 21.0136 | -4.3155 |   |   |   |   |   |   |   |   |   |
| SMVE | -20.6455 | -2.3561 |   |   |   |   |   |   |   |   |   |
|   | V east | V north | V up | VX (m/yr) | VY (m/yr) | VZ (m/yr) |   |   |   |   |   |
| Site velocity (mm/yr) | -37.4317 | 15.4296 | 0.2001 | -0.0288 | 0.0254 | 0.0129 |   |   |   |   |   |
| The plane fits the five horizontal velocities within 0.1 mm/yr. Up is the mean of the four stations not on the valley floor (VNBL left out). The bulletin velocities predate the changes at SNLT and VNBL, so they stay usable for horizontal motion. The site itself was measured for four days only, … |   |   |   |   |   |   |   |   |   |   |   |
| Up residual by quarter, mm (quarterly mean of weekly values) |   |   |   |   |   |   |   |   |   |   |   |
| Quarter start | NWHG | VNBL | TPGC | SNLT | SMVE |   |   |   |   |   |   |
| 2020 | -0.8769 | -1.6 | -2.0692 | -1.2308 | 0.1769 |   |   |   |   |   |   |
| 2020.25 | 1.8692 | 0.9 | -0.5462 | -2.3769 | -2.6308 |   |   |   |   |   |   |
| 2020.5 | 1.5692 | 0.4077 | 2.3846 | 1.9 | -0.3077 |   |   |   |   |   |   |
| 2020.75 | -2.1077 | -0.9 | 1.1385 | 3.5231 | 2.4769 |   |   |   |   |   |   |
| 2021 | -0.5692 | -2.2923 | -1.0385 | -1.8538 | -1.3077 |   |   |   |   |   |   |
| 2021.25 | 3.1462 | 0.7231 | 0.4615 | -1.7385 | -2.3462 |   |   |   |   |   |   |
| 2021.5 | 0.7231 | 2.1923 | 2.1462 | 3.1692 | 0.3077 |   |   |   |   |   |   |
| 2021.75 | -3.4077 | -1.5692 | 1.7538 | 4.1385 | 2.9846 |   |   |   |   |   |   |
| 2022 | -0.8154 | -2.7077 | -2.3077 | 0.1462 | -0.4846 |   |   |   |   |   |   |
| 2022.25 | 2.6308 | 2.2846 | 0.5 | -1.5462 | -0.975 |   |   |   |   |   |   |
| 2022.5 | 0.6077 | 2.7692 | 1.5231 | 0.3231 | -1.3833 |   |   |   |   |   |   |
| 2022.75 | -1.2786 | -1.5643 | 1.5357 | 1.0571 | 1.7714 |   |   |   |   |   |   |
| 2023 | -1.4154 | 0.3231 | -3.1154 | -0.0077 | -0.6462 |   |   |   |   |   |   |
| 2023.25 | 2.8385 | 7.2692 | 0.2231 | -2.3 | -2.7077 |   |   |   |   |   |   |
| 2023.5 | 0.6692 | 11.0308 | 3.7 | 1.84 | -0.3846 |   |   |   |   |   |   |
| 2023.75 | -1.9385 | 13.0154 | 2.3923 | 25.6727 | 1.3538 |   |   |   |   |   |   |
| 2024 | 0.2231 | 22.7923 | -1.7308 | 22.5538 | 0.2692 |   |   |   |   |   |   |
| 2024.25 | 2.0769 | 33.7769 | -0.2462 | 22.9154 | -2.4231 |   |   |   |   |   |   |
| 2024.5 | 0.3615 | 40.1385 | 3.1077 | 26.6846 | -0.1923 |   |   |   |   |   |   |
| 2024.75 | -3.0385 | 40.5846 | 1.8769 | 26.0692 | 1.0923 |   |   |   |   |   |   |
| 2025 | 1.6923 | 41.6385 | -1.7077 | 22.9154 | 0.9077 |   |   |   |   |   |   |
| 2025.25 | 3.3077 | 47.3 | 0.4231 | 22.7846 | -2.8385 |   |   |   |   |   |   |
| 2025.5 | -0.3692 | 46.8769 | 4.1385 | 25.5692 | -0.0154 |   |   |   |   |   |   |
| 2025.75 | -2.2231 | 44.9923 | 2.9231 | 25.3154 | 1.6231 |   |   |   |   |   |   |
| 2026 | 0.175 | 40.075 | -2.025 | 24.25 | 3.2 |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: C2 GNSS**

| C2  GNSS vectors to pillars P1, P2, P3 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ITRF2020 at mean session epoch 2026.0575. |   |   |   |   |   |   |   |   |   |   |   |
| Pillar positions from each station alone, against the adjusted GNSS position (live) |   |   |   |   |   |   |   |   |   |   |   |
| Station | Pillar | X (m) | Y (m) | Z (m) | dE (mm) | dN (mm) | dU (mm) | Held? |   |   |   |
| NWHG | P1 | -2,518,089.50 | -4,634,598.30 | 3,574,884.12 | -0.9721 | -1.2379 | 1.3982 | YES |   |   |   |
| NWHG | P2 | -2,518,034.97 | -4,634,618.00 | 3,574,895.36 | -0.9815 | -1.3623 | 1.7939 | YES |   |   |   |
| NWHG | P3 | -2,518,082.75 | -4,634,630.81 | 3,574,843.38 | -0.9556 | -1.3219 | 1.4728 | YES |   |   |   |
| VNBL | P1 | -2,518,089.48 | -4,634,598.26 | 3,574,884.10 | -6.1472 | 4.0384 | -45.5617 | no |   |   |   |
| VNBL | P2 | -2,518,034.95 | -4,634,617.96 | 3,574,895.34 | -6.1762 | 4.011 | -45.397 | no |   |   |   |
| VNBL | P3 | -2,518,082.73 | -4,634,630.77 | 3,574,843.36 | -5.9431 | 3.8925 | -45.6183 | no |   |   |   |
| TPGC | P1 | -2,518,089.50 | -4,634,598.30 | 3,574,884.12 | -0.2582 | 0.2524 | -1.1976 | YES |   |   |   |
| TPGC | P2 | -2,518,034.96 | -4,634,617.99 | 3,574,895.36 | -0.3803 | -0.0264 | -1.7288 | YES |   |   |   |
| TPGC | P3 | -2,518,082.75 | -4,634,630.80 | 3,574,843.38 | -0.5291 | 0.1067 | -2.6295 | YES |   |   |   |
| SNLT | P1 | -2,518,089.49 | -4,634,598.28 | 3,574,884.11 | -4.0567 | 3.5124 | -23.9949 | no |   |   |   |
| SNLT | P2 | -2,518,034.96 | -4,634,617.97 | 3,574,895.35 | -3.7462 | 3.5638 | -24.0342 | no |   |   |   |
| SNLT | P3 | -2,518,082.74 | -4,634,630.78 | 3,574,843.37 | -3.9663 | 3.7469 | -23.855 | no |   |   |   |
| SMVE | P1 | -2,518,089.49 | -4,634,598.30 | 3,574,884.12 | 1.2919 | 1.0449 | -0.2485 | YES |   |   |   |
| SMVE | P2 | -2,518,034.96 | -4,634,617.99 | 3,574,895.36 | 1.4028 | 1.2944 | -0.0902 | YES |   |   |   |
| SMVE | P3 | -2,518,082.74 | -4,634,630.80 | 3,574,843.38 | 1.4181 | 1.0358 | -0.1951 | YES |   |   |   |
| GNSS network adjustment (NWHG, TPGC, SMVE held at bulletin position plus velocity; 1.5 mm horizontal, 4 mm up) |   |   |   |   |   |   |   |   |   |   |   |
| Pillar |   | X (m) | Y (m) | Z (m) | Session spread E (mm) | Session spread N (mm) | Session spread U (mm) |   |   |   |   |
| P1 |   | -2,518,089.50 | -4,634,598.30 | 3,574,884.12 | 1.2297 | 1.4293 | 1.6419 |   |   |   |   |
| P2 |   | -2,518,034.96 | -4,634,617.99 | 3,574,895.36 | 0.9229 | 0.9593 | 1.3416 |   |   |   |   |
| P3 |   | -2,518,082.75 | -4,634,630.80 | 3,574,843.38 | 1.0761 | 0.698 | 1.0595 |   |   |   |   |
| Effect of other choices on P1 (other minus adopted) |   |   |   |   |   |   |   |   |   |   |   |
| Choice |   |   |   |   | dE (mm) | dN (mm) | dU (mm) |   |   |   |   |
| NWHG, TPGC, SMVE + January weekly residuals |   |   |   |   | 0.4285 | 0.2187 | 2.0844 |   |   |   |   |
| All five + January weekly residuals |   |   |   |   | -0.124 | -0.0563 | 0.5225 |   |   |   |   |
| All five at bulletin values (not valid) |   |   |   |   | -2.0036 | 1.5075 | -13.9458 |   |   |   |   |
| Adopted, without session 2026-022 |   |   |   |   | -0.5914 | 0.0261 | 0.5525 |   |   |   |   |
| Processor covariances are too optimistic: variance factor 25 over 315 degrees of freedom. The 28 baselines per session are not independent either. The error budget (C9) therefore uses session and station scatter, not the formal values. P2 height from GNSS is 5.6 mm low against the levels; ANT-1 … |   |   |   |   |   |   |   |   |   |   |   |
| Vectors as exported, with adjustment residuals |   |   |   |   |   |   |   |   |   |   |   |
| Vector | Session | From | To | DX (m) | DY (m) | DZ (m) | Length (km) | Solution | v E (mm) | v N (mm) | v U (mm) |
| V001 | 2026-020 | NWHG | VNBL | 1008.07 | -13273.3 | -16721 | 21.373 | iono-free fixed | -0.7373 | 2.4132 | -7.2205 |
| V002 | 2026-020 | NWHG | TPGC | -11339.4 | -14474.6 | -26908.7 | 32.591 | iono-free fixed | 0.3376 | 1.6722 | -3.0724 |
| V003 | 2026-020 | NWHG | SNLT | 18954.2 | -19433.7 | -11661.6 | 29.545 | iono-free fixed | -2.5868 | 3.4077 | -0.6632 |
| V004 | 2026-020 | NWHG | SMVE | -17160.3 | 1584.95 | -10133.5 | 19.992 | iono-free fixed | -1.548 | 0.5376 | -4.8854 |
| V005 | 2026-020 | NWHG | P1 | 1597.7 | -7243.59 | -8132.9 | 11.008 | iono-free fixed | -0.9008 | 2.8342 | -0.9677 |
| V006 | 2026-020 | NWHG | P2 | 1652.24 | -7263.29 | -8121.66 | 11.02 | iono-free fixed | -1.5481 | 1.681 | -1.6811 |
| V007 | 2026-020 | NWHG | P3 | 1604.46 | -7276.1 | -8173.64 | 11.06 | iono-free fixed | 0.5255 | 1.4187 | -4.1756 |
| V008 | 2026-020 | VNBL | TPGC | -12347.4 | -1201.21 | -10187.7 | 16.053 | iono-free fixed | 0.9013 | -0.4189 | 2.9665 |
| V009 | 2026-020 | VNBL | SNLT | 17946.1 | -6160.4 | 5059.34 | 19.637 | iono-free fixed | -2.43 | 1.7148 | 5.5017 |
| V010 | 2026-020 | VNBL | SMVE | -18168.3 | 14858.3 | 6587.48 | 24.377 | iono-free fixed | -1.0341 | -1.7972 | 2.3977 |
| V011 | 2026-020 | VNBL | P1 | 589.639 | 6029.75 | 8588.07 | 10.51 | iono-free fixed | -0.0755 | 0.8609 | 6.4952 |
| V012 | 2026-020 | VNBL | P2 | 644.17 | 6010.06 | 8599.31 | 10.511 | iono-free fixed | -0.9692 | -0.4969 | 4.8397 |
| V013 | 2026-020 | VNBL | P3 | 596.39 | 5997.24 | 8547.33 | 10.458 | iono-free fixed | 1.3812 | -1.2237 | 3.9129 |
| V014 | 2026-020 | TPGC | SNLT | 30293.6 | -4959.18 | 15247.1 | 34.275 | iono-free fixed | -2.7964 | 1.9214 | 2.3141 |
| V015 | 2026-020 | TPGC | SMVE | -5820.92 | 16059.5 | 16775.2 | 23.942 | iono-free fixed | -2.0385 | -1.8141 | -1.3495 |
| V016 | 2026-020 | TPGC | P1 | 12937.1 | 7230.96 | 18775.8 | 23.92 | iono-free fixed | -1.2003 | 0.8626 | 3.2531 |
| V017 | 2026-020 | TPGC | P2 | 12991.6 | 7211.27 | 18787 | 23.953 | iono-free fixed | -1.3509 | -0.4514 | 1.0011 |
| V018 | 2026-020 | TPGC | P3 | 12943.8 | 7198.46 | 18735.1 | 23.882 | iono-free fixed | 0.3637 | -0.2824 | -1.2385 |
| V019 | 2026-020 | SNLT | SMVE | -36114.5 | 21018.7 | 1528.15 | 41.814 | iono-free fixed | 1.6366 | -2.8882 | -3.6634 |
| V020 | 2026-020 | SNLT | P1 | -17356.5 | 12190.1 | 3528.73 | 21.501 | iono-free fixed | 1.7013 | -0.8254 | 0.0647 |
| V021 | 2026-020 | SNLT | P2 | -17302 | 12170.5 | 3539.97 | 21.448 | iono-free fixed | 1.8676 | -2.197 | -0.5061 |
| V022 | 2026-020 | SNLT | P3 | -17349.7 | 12157.6 | 3487.99 | 21.471 | iono-free fixed | 3.4922 | -2.3481 | -1.3895 |
| V023 | 2026-020 | SMVE | P1 | 18758 | -8828.55 | 2000.58 | 20.828 | iono-free fixed | 0.7829 | 2.2739 | 3.9509 |
| V024 | 2026-020 | SMVE | P2 | 18812.5 | -8848.24 | 2011.82 | 20.887 | iono-free fixed | 0.1355 | 1.1207 | 3.2375 |
| V025 | 2026-020 | SMVE | P3 | 18764.7 | -8861.05 | 1959.84 | 20.844 | iono-free fixed | 2.36 | 0.5012 | 1.0889 |
| V026 | 2026-020 | P1 | P2 | 54.5323 | -19.6908 | 11.2395 | 0.059 | L1/E1 fixed | -0.6778 | -1.145 | -1.7899 |
| V027 | 2026-020 | P1 | P3 | 6.7521 | -32.5007 | -40.7404 | 0.053 | L1/E1 fixed | 1.4415 | -1.5023 | -2.726 |

… (85 more rows in the original file)

**Sheet: C3 Levels**

| C3  Levels from L 1158 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Double-run, mean of forward and back. |   |   |   |   |   |   |   |   |   |
| Section | From | To | Forward (m) | Back (m) | Mean (m) | F+B (mm) | Length (m) | 4 mm x sqrt(km) | Within? |
| 1 | K 1158 | TP1 | 7.1205 | -7.1197 | 7.1201 | 0.86 | 307.25 | 2.2172 | yes |
| 2 | TP1 | TP2 | 6.3591 | -6.3607 | 6.3599 | -1.57 | 280.65 | 2.1191 | yes |
| 3 | TP2 | L 1158 | 7.8759 | -7.8755 | 7.8757 | 0.38 | 350.75 | 2.369 | yes |
| 4 | L 1158 | TP3 | 6.9103 | -6.9103 | 6.9103 | 0.08 | 293.65 | 2.1676 | yes |
| 5 | TP3 | TP4 | 7.4594 | -7.4597 | 7.4596 | -0.31 | 331 | 2.3013 | yes |
| 6 | TP4 | TP5 | 7.6802 | -7.6804 | 7.6803 | -0.23 | 300.6 | 2.1931 | yes |
| 7 | TP5 | GATE | 8.3912 | -8.3913 | 8.3912 | -0.06 | 276.3 | 2.1026 | yes |
| 8 | GATE | TP6 | 5.7591 | -5.7587 | 5.7589 | 0.35 | 248.85 | 1.9954 | yes |
| 9 | TP6 | P1 | 4.8628 | -4.8625 | 4.8627 | 0.21 | 316.75 | 2.2512 | yes |
| 10 | P1 | P2 | -0.8739 | 0.8738 | -0.8738 | -0.09 | 62.8 | 1.0024 | yes |
| 11 | P2 | P3 | -1.1575 | 1.1576 | -1.1575 | 0.06 | 73.8 | 1.0866 | yes |
| 12 | P3 | P1 | 2.0311 | -2.0313 | 2.0312 | -0.17 | 54.4 | 0.933 | yes |
| 13 | P1 | S1 | -1.6202 | 1.6201 | -1.6202 | -0.13 | 32.85 | 0.725 | yes |
| 14 | P2 | P4 | 4.2739 | -4.2742 | 4.274 | -0.29 | 158.65 | 1.5932 | yes |
| 15 | P4 | P5 | -0.7586 | 0.7584 | -0.7585 | -0.24 | 78 | 1.1171 | yes |
| 16 | P5 | P6 | 2.2142 | -2.2144 | 2.2143 | -0.14 | 75.75 | 1.1009 | yes |
| 17 | P6 | P4 | -1.4561 | 1.4558 | -1.4559 | -0.31 | 83.85 | 1.1583 | yes |
| 18 | P4 | S2 | -1.4841 | 1.4843 | -1.4842 | 0.12 | 54.2 | 0.9312 | yes |
| Loops |   |   |   |   |   |   |   |   |   |
| P1-P2-P3-P1 (mm) |   |   | -0.11 |   |   |   |   |   |   |
| P4-P5-P6-P4 (mm) |   |   | -0.135 |   |   |   |   |   |   |
| Check between the two NGS bench marks |   |   |   |   |   |   |   |   |   |
| K 1158 published (m) |   |   | 408.517 |   |   |   |   |   |   |
| L 1158 published (m) |   |   | 429.919 |   |   |   |   |   |   |
| L minus K, published (m) |   |   | 21.402 |   |   |   |   |   |   |
| L minus K, leveled 2026 (m) |   |   | 21.3558 |   |   |   |   |   |   |
| Leveled minus published (mm) |   |   | -46.245 |   |   |   |   |   |   |
| Same, feet |   |   | -0.1517 |   |   |   |   |   |   |
| Allowance, 4 mm x sqrt(km) (mm) |   |   | 3.8754 |   |   |   |   |   |   |
| K 1158 if L 1158 is held (m) |   |   | 408.563 |   |   |   |   |   |   |
| K 1158 if L 1158 is held (US ft) |   |   | 1340.43 |   |   |   |   |   |   |
| The two marks disagree by 46 mm, about 12 times the leveling allowance on this line. L 1158 is held: it is in bedrock and NGS rates it A (expected to hold). K 1158 is in a culvert headwall and is rated C (surface motion). Holding K instead would lower every elevation by 0.046 m (0.15 ft). |   |   |   |   |   |   |   |   |   |
| Elevations from L 1158 (m, NAVD 88 as published) |   |   |   |   |   |   |   |   |   |
| Point |   |   | Elevation (m) | US survey ft | Route |   |   |   |   |
| P1 |   |   | 470.982 | 1545.21 | L 1158, gate, P1 |   |   |   |   |
| P2 |   |   | 470.108 | 1542.35 | P1 |   |   |   |   |
| P3 |   |   | 468.951 | 1538.55 | P1 |   |   |   |   |
| P4 |   |   | 474.382 | 1556.37 | P2 |   |   |   |   |
| P5 |   |   | 473.624 | 1553.88 | P4 |   |   |   |   |
| P6 |   |   | 475.838 | 1561.15 | P4 |   |   |   |   |
| S1 |   |   | 469.362 | 1539.9 | P1; plug in ANT-1 slab, finished ground |   |   |   |   |
| S2 |   |   | 472.898 | 1551.5 | P4; plug in ANT-2 slab, finished ground |   |   |   |   |

**Sheet: C4 TS data**

| C4  Total station observations, corrections and residuals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weather and distance correction, by setup |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup |   | Pillar |   |   |   | Temp (C) | Press (hPa) | Instr. ht (m) | Distance ppm |   | Reference |   |   |   |   |
| S01 |   | P1 |   |   |   | 11.2 | 958.9 | 0.2413 | 14.5923 |   | Ref N | 286.24 |   |   |   |
| S02 |   | P2 |   |   |   | 18.4 | 956.8 | 0.2409 | 22.0639 |   |   |   |   |   |   |
| S03 |   | P3 |   |   |   | 10.6 | 957.2 | 0.2415 | 14.4886 |   |   |   |   |   |   |
| S04 |   | P4 |   |   |   | 12.9 | 953.8 | 0.2411 | 17.6818 |   |   |   |   |   |   |
| S05 |   | P5 |   |   |   | 20.3 | 952.4 | 0.2406 | 25.0448 |   |   |   |   |   |   |
| S06 |   | P6 |   |   |   | 13.4 | 955.1 | 0.241 | 17.7962 |   |   |   |   |   |   |
| Start-of-setup weather is used. The "later" readings were taken hours after the last shot and would overstate the temperature. Distances: raw x (1 + ppm) plus prism constant (0 mm pillar prisms, +30 mm mini prisms; the instrument was left on 0.0). When the constant is left free the fit gives +30.05 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Obs | Time (PST) | Setup | Pillar | Face | Target | ACU axis 1 | ACU axis 2 | Hz (d-m-s) | Zenith (d-m-s) | Slope raw (m) | ppm | Prism (m) | Slope corrected (m) | Res hz (arcsec) | Res zen (arcsec) |
| 1 | 2026-01-26 08:20:00 | S01 | P1 | 1 | P2 |   |   | 092-16-55.8 | 090-59-04.1 | 59.0608 | 14.5923 | 0 | 59.0617 | -0.0591 | 0.3693 |
| 2 | 2026-01-26 08:20:14 | S01 | P1 | 2 | P2 |   |   | 272-16-51.4 | 269-00-50.8 | 59.06 | 14.5923 | 0 | 59.0609 | 0.1768 | 0.7922 |
| 3 | 2026-01-26 08:20:26 | S01 | P1 | 1 | P3 |   |   | 172-05-48.1 | 092-22-08.2 | 52.5563 | 14.5923 | 0 | 52.5571 | 1.0422 | 2.077 |
| 4 | 2026-01-26 08:20:41 | S01 | P1 | 2 | P3 |   |   | 352-05-43.4 | 267-37-46.5 | 52.5556 | 14.5923 | 0 | 52.5564 | 0.9814 | -1.1156 |
| 5 | 2026-01-26 08:20:52 | S01 | P1 | 1 | P4 |   |   | 056-30-44.9 | 089-01-49.0 | 192.646 | 14.5923 | 0 | 192.649 | -0.4356 | -1.134 |
| 6 | 2026-01-26 08:21:04 | S01 | P1 | 2 | P4 |   |   | 236-30-40.4 | 270-58-04.1 | 192.645 | 14.5923 | 0 | 192.648 | -0.2997 | 0.4955 |
| 7 | 2026-01-26 08:21:18 | S01 | P1 | 1 | P2 |   |   | 092-16-55.8 | 090-59-02.5 | 59.0601 | 14.5923 | 0 | 59.061 | -0.0591 | -1.2307 |
| 8 | 2026-01-26 08:21:34 | S01 | P1 | 2 | P2 |   |   | 272-16-52.0 | 269-00-50.9 | 59.0599 | 14.5923 | 0 | 59.0608 | 0.7767 | 0.8922 |
| 9 | 2026-01-26 08:21:46 | S01 | P1 | 1 | P3 |   |   | 172-05-47.8 | 092-22-08.2 | 52.5556 | 14.5923 | 0 | 52.5564 | 0.7424 | 2.077 |
| 10 | 2026-01-26 08:21:57 | S01 | P1 | 2 | P3 |   |   | 352-05-43.3 | 267-37-44.9 | 52.5558 | 14.5923 | 0 | 52.5566 | 0.8815 | -2.7156 |
| 11 | 2026-01-26 08:22:08 | S01 | P1 | 1 | P4 |   |   | 056-30-44.8 | 089-01-50.2 | 192.645 | 14.5923 | 0 | 192.648 | -0.5356 | 0.066 |
| 12 | 2026-01-26 08:22:24 | S01 | P1 | 2 | P4 |   |   | 236-30-41.0 | 270-58-03.1 | 192.646 | 14.5923 | 0 | 192.649 | 0.3002 | -0.5045 |
| 13 | 2026-01-26 08:22:40 | S01 | P1 | 1 | P2 |   |   | 092-16-56.3 | 090-59-03.0 | 59.0594 | 14.5923 | 0 | 59.0603 | 0.4408 | -0.7307 |
| 14 | 2026-01-26 08:22:51 | S01 | P1 | 2 | P2 |   |   | 272-16-50.2 | 269-00-50.5 | 59.059 | 14.5923 | 0 | 59.0599 | -1.0231 | 0.4922 |
| 15 | 2026-01-26 08:23:05 | S01 | P1 | 1 | P3 |   |   | 172-05-45.3 | 092-22-06.7 | 52.5555 | 14.5923 | 0 | 52.5563 | -1.7554 | 0.577 |
| 16 | 2026-01-26 08:23:19 | S01 | P1 | 2 | P3 |   |   | 352-05-41.2 | 267-37-46.9 | 52.5562 | 14.5923 | 0 | 52.557 | -1.2167 | -0.7156 |
| 17 | 2026-01-26 08:23:35 | S01 | P1 | 1 | P4 |   |   | 056-30-45.6 | 089-01-50.5 | 192.645 | 14.5923 | 0 | 192.648 | 0.2643 | 0.366 |
| 18 | 2026-01-26 08:23:49 | S01 | P1 | 2 | P4 |   |   | 236-30-40.4 | 270-58-04.0 | 192.646 | 14.5923 | 0 | 192.649 | -0.2997 | 0.3955 |
| 19 | 2026-01-26 08:24:44 | S01 | P1 | 1 | T13 | 0 | 14.997 | 130-19-09.8 | 084-38-29.3 | 30.7963 | 14.5923 | 0.03 | 30.8267 | 2.55 | -4.1966 |
| 20 | 2026-01-26 08:25:35 | S01 | P1 | 1 | T12 | 30.001 | 14.994 | 126-48-47.9 | 080-38-19.8 | 28.4426 | 14.5923 | 0.03 | 28.473 | -1.2044 | -1.1967 |
| 21 | 2026-01-26 08:25:51 | S01 | P1 | 2 | T12 | 30.001 | 14.994 | 306-48-43.8 | 279-21-34.4 | 28.4419 | 14.5923 | 0.03 | 28.4723 | -0.6145 | 1.6581 |
| 22 | 2026-01-26 08:26:07 | S01 | P1 | 1 | T13 | 30.001 | 14.994 | 130-28-55.7 | 084-32-51.8 | 30.2598 | 14.5923 | 0.03 | 30.2902 | 1.9889 | 0.5386 |
| 23 | 2026-01-26 08:26:19 | S01 | P1 | 2 | T13 | 30.001 | 14.994 | 310-28-53.7 | 275-26-59.9 | 30.2608 | 14.5923 | 0.03 | 30.2912 | 4.6331 | -2.5771 |
| 24 | 2026-01-26 08:27:11 | S01 | P1 | 1 | T11 | 60.011 | 15 | 130-23-33.8 | 081-49-48.5 | 32.6929 | 14.5923 | 0.03 | 32.7234 | 0.2008 | -0.6574 |
| 25 | 2026-01-26 08:27:26 | S01 | P1 | 2 | T11 | 60.011 | 15 | 310-23-29.9 | 278-10-05.1 | 32.6925 | 14.5923 | 0.03 | 32.723 | 0.9757 | 0.5189 |
| 26 | 2026-01-26 08:27:40 | S01 | P1 | 1 | T12 | 60.011 | 15 | 124-53-40.1 | 080-52-45.0 | 29.1852 | 14.5923 | 0.03 | 29.2156 | 0.6445 | 1.8505 |
| 27 | 2026-01-26 08:27:56 | S01 | P1 | 2 | T12 | 60.011 | 15 | 304-53-34.4 | 279-07-08.5 | 29.185 | 14.5923 | 0.03 | 29.2154 | -0.3482 | -2.089 |
| 28 | 2026-01-26 08:28:09 | S01 | P1 | 1 | T13 | 60.011 | 15 | 130-06-24.1 | 084-27-17.6 | 29.7528 | 14.5923 | 0.03 | 29.7832 | -0.6803 | 0.4295 |
| 29 | 2026-01-26 08:28:24 | S01 | P1 | 2 | T13 | 60.011 | 15 | 310-06-19.9 | 275-32-36.0 | 29.7521 | 14.5923 | 0.03 | 29.7825 | -0.2254 | -0.568 |
| 30 | 2026-01-26 08:29:20 | S01 | P1 | 1 | T11 | 90.003 | 14.997 | 132-04-48.4 | 081-38-04.5 | 31.9292 | 14.5923 | 0.03 | 31.9597 | -0.6858 | 1.5356 |
| 31 | 2026-01-26 08:29:31 | S01 | P1 | 2 | T11 | 90.003 | 14.997 | 312-04-44.0 | 278-21-49.0 | 31.93 | 14.5923 | 0.03 | 31.9605 | -0.4037 | -1.7741 |
| 32 | 2026-01-26 08:29:46 | S01 | P1 | 1 | T12 | 90.003 | 14.997 | 124-04-18.3 | 081-13-09.9 | 30.3093 | 14.5923 | 0.03 | 30.3397 | 0.4246 | 0.8096 |
| 33 | 2026-01-26 08:30:00 | S01 | P1 | 2 | T12 | 90.003 | 14.997 | 304-04-14.7 | 278-46-43.9 | 30.3084 | 14.5923 | 0.03 | 30.3388 | 1.502 | -0.7481 |
| 34 | 2026-01-26 08:30:15 | S01 | P1 | 1 | T13 | 90.003 | 14.997 | 129-16-35.3 | 084-23-23.5 | 29.4156 | 14.5923 | 0.03 | 29.446 | -1.3087 | -3.1909 |
| 35 | 2026-01-26 08:30:26 | S01 | P1 | 2 | T13 | 90.003 | 14.997 | 309-16-30.5 | 275-36-29.8 | 29.415 | 14.5923 | 0.03 | 29.4454 | -1.4505 | 2.7524 |
| 36 | 2026-01-26 08:31:20 | S01 | P1 | 1 | T11 | 120.003 | 14.994 | 132-55-16.9 | 081-19-45.4 | 30.8108 | 14.5923 | 0.03 | 30.8412 | -0.5287 | 1.4758 |
| 37 | 2026-01-26 08:31:34 | S01 | P1 | 2 | T11 | 120.003 | 14.994 | 312-55-12.8 | 278-40-10.3 | 30.8116 | 14.5923 | 0.03 | 30.842 | 0.0534 | 0.4857 |
| 38 | 2026-01-26 08:31:47 | S01 | P1 | 1 | T12 | 120.003 | 14.994 | 124-27-37.9 | 081-33-05.3 | 31.492 | 14.5923 | 0.03 | 31.5225 | -1.4958 | 1.2884 |
| 39 | 2026-01-26 08:32:01 | S01 | P1 | 2 | T12 | 120.003 | 14.994 | 304-27-33.4 | 278-26-48.7 | 31.4926 | 14.5923 | 0.03 | 31.5231 | -1.3117 | -1.027 |
| 40 | 2026-01-26 08:32:14 | S01 | P1 | 1 | T13 | 120.003 | 14.994 | 128-13-05.6 | 084-22-36.4 | 29.3448 | 14.5923 | 0.03 | 29.3752 | -0.7958 | -0.8888 |
| 41 | 2026-01-26 08:32:26 | S01 | P1 | 2 | T13 | 120.003 | 14.994 | 308-12-59.7 | 275-37-17.7 | 29.3457 | 14.5923 | 0.03 | 29.3761 | -2.0322 | 1.2503 |
| 42 | 2026-01-26 08:33:19 | S01 | P1 | 1 | T11 | 149.995 | 15.005 | 132-36-22.2 | 080-58-35.1 | 29.6184 | 14.5923 | 0.03 | 29.6488 | 1.4492 | -2.0382 |
| 43 | 2026-01-26 08:33:30 | S01 | P1 | 2 | T11 | 149.995 | 15.005 | 312-36-14.8 | 279-01-18.4 | 29.6188 | 14.5923 | 0.03 | 29.6492 | -1.224 | 1.7996 |
| 44 | 2026-01-26 08:33:43 | S01 | P1 | 1 | T12 | 149.995 | 15.005 | 125-50-30.7 | 081-47-43.0 | 32.4268 | 14.5923 | 0.03 | 32.4573 | -2.2388 | -2.0547 |
| 45 | 2026-01-26 08:33:57 | S01 | P1 | 1 | T13 | 149.995 | 15.005 | 127-14-37.4 | 084-25-05.1 | 29.5615 | 14.5923 | 0.03 | 29.5919 | 2.359 | -1.9463 |
| 46 | 2026-01-26 08:34:08 | S01 | P1 | 2 | T13 | 149.995 | 15.005 | 307-14-31.8 | 275-34-48.7 | 29.5614 | 14.5923 | 0.03 | 29.5918 | 1.4207 | 2.0078 |
| 47 | 2026-01-26 08:35:01 | S01 | P1 | 1 | T11 | 179.996 | 15.006 | 131-05-25.2 | 080-40-42.4 | 28.6803 | 14.5923 | 0.03 | 28.7107 | -0.908 | -1.8294 |
| 48 | 2026-01-26 08:35:16 | S01 | P1 | 2 | T11 | 179.996 | 15.006 | 311-05-21.2 | 279-19-11.0 | 28.6798 | 14.5923 | 0.03 | 28.7102 | -0.22 | 1.4909 |
| 49 | 2026-01-26 08:35:32 | S01 | P1 | 1 | T13 | 179.996 | 15.006 | 126-37-47.4 | 084-30-02.4 | 30.0023 | 14.5923 | 0.03 | 30.0327 | 1.735 | -0.1342 |

… (996 more rows and more columns in the original file)

**Sheet: C5 Targets**

| C5  Target positions in the site frame, mean of faces |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| E, N, U in meters from origin near P1 (see C7). Used for the circle check in C6. |   |   |   |   |   |   |   |
| Setup | Target | ACU axis 1 | ACU axis 2 | Shots | E (m) | N (m) | U (m) |
| S01 | T13 | 0 | 14.997 | 1 | 28.013 | -12.5403 | 3.1203 |
| S01 | T12 | 30.001 | 14.994 | 2 | 26.2952 | -9.8891 | 4.8729 |
| S01 | T13 | 30.001 | 14.994 | 2 | 27.4865 | -12.3986 | 3.1194 |
| S01 | T11 | 60.011 | 15 | 2 | 29.5468 | -13.2725 | 4.8917 |
| S01 | T12 | 60.011 | 15 | 2 | 27.3246 | -9.2442 | 4.8728 |
| S01 | T13 | 60.011 | 15 | 2 | 27.1008 | -12.0114 | 3.1194 |
| S01 | T11 | 90.003 | 14.997 | 2 | 28.4494 | -13.8003 | 4.8911 |
| S01 | T12 | 90.003 | 14.997 | 2 | 28.5372 | -9.2001 | 4.873 |
| S01 | T13 | 90.003 | 14.997 | 2 | 26.9603 | -11.4846 | 3.1201 |
| S01 | T11 | 120.003 | 14.994 | 2 | 27.2336 | -13.708 | 4.8911 |
| S01 | T12 | 120.003 | 14.994 | 2 | 29.6108 | -9.7685 | 4.8731 |
| S01 | T13 | 120.003 | 14.994 | 2 | 27.1026 | -10.9583 | 3.12 |
| S01 | T11 | 149.995 | 15.005 | 2 | 26.2275 | -13.021 | 4.8915 |
| S01 | T12 | 149.995 | 15.005 | 1 | 30.2562 | -10.7968 | 4.8736 |
| S01 | T13 | 149.995 | 15.005 | 2 | 27.4878 | -10.5738 | 3.12 |
| S01 | T11 | 179.996 | 15.006 | 2 | 25.7002 | -11.9228 | 4.8918 |
| S01 | T13 | 179.996 | 15.006 | 2 | 28.0151 | -10.4333 | 3.1199 |
| S01 | T11 | 209.998 | 15.003 | 2 | 25.7917 | -10.7072 | 4.8913 |
| S01 | T13 | 209.998 | 15.003 | 2 | 28.541 | -10.575 | 3.1199 |
| S01 | T12 | 40.008 | 10.002 | 2 | 26.6294 | -9.5807 | 4.8304 |
| S01 | T13 | 40.008 | 10.002 | 2 | 27.269 | -12.368 | 3.2157 |
| S01 | T12 | 39.996 | 20 | 2 | 26.5661 | -9.6523 | 4.9117 |
| S01 | T13 | 39.996 | 20 | 2 | 27.4082 | -12.2102 | 3.0317 |
| S01 | T12 | 39.999 | 30 | 2 | 26.4952 | -9.7338 | 4.9765 |
| S01 | T13 | 39.999 | 30 | 2 | 27.5657 | -12.0296 | 2.8876 |
| S01 | T11 | 39.995 | 40.007 | 2 | 29.879 | -12.8527 | 5.0429 |
| S01 | T12 | 39.995 | 40.007 | 2 | 26.4176 | -9.822 | 5.0208 |
| S01 | T13 | 39.995 | 40.007 | 2 | 27.7376 | -11.833 | 2.7864 |
| S01 | T11 | 39.998 | 49.996 | 2 | 29.7962 | -12.9481 | 5.0669 |
| S01 | T12 | 39.998 | 49.996 | 2 | 26.3368 | -9.9137 | 5.0457 |
| S01 | T13 | 39.998 | 49.996 | 2 | 27.9182 | -11.627 | 2.7331 |
| S01 | T11 | 40 | 59.997 | 2 | 29.7103 | -13.0457 | 5.0682 |
| S01 | T12 | 40 | 59.997 | 2 | 26.2543 | -10.0083 | 5.0475 |
| S01 | T13 | 40 | 59.997 | 2 | 28.1026 | -11.4164 | 2.7274 |
| S01 | T11 | 40.008 | 69.997 | 2 | 29.6269 | -13.1409 | 5.0467 |
| S01 | T12 | 40.008 | 69.997 | 2 | 26.1724 | -10.102 | 5.0281 |
| S01 | T11 | 40.005 | 79.993 | 2 | 29.5467 | -13.233 | 5.0033 |
| S01 | T12 | 40.005 | 79.993 | 2 | 26.0946 | -10.1912 | 4.9876 |
| S01 | T11 | 160.003 | 10 | 2 | 26.0028 | -12.7319 | 4.8471 |
| S01 | T12 | 160.003 | 10 | 2 | 30.3553 | -11.2402 | 4.8298 |
| S01 | T13 | 160.003 | 10 | 2 | 27.6215 | -10.4001 | 3.2163 |
| S01 | T11 | 160.003 | 20.004 | 2 | 25.9717 | -12.6393 | 4.9311 |
| S01 | T12 | 160.003 | 20.004 | 2 | 30.3256 | -11.1507 | 4.9124 |
| S01 | T13 | 160.003 | 20.004 | 2 | 27.6896 | -10.5995 | 3.032 |
| S01 | T11 | 160.002 | 29.994 | 2 | 25.9366 | -12.5348 | 4.9969 |
| S01 | T12 | 160.002 | 29.994 | 2 | 30.2911 | -11.0484 | 4.9768 |
| S01 | T13 | 160.002 | 29.994 | 2 | 27.767 | -10.8263 | 2.8877 |
| S01 | T11 | 159.999 | 40.007 | 2 | 25.8968 | -12.4197 | 5.0427 |
| S01 | T12 | 159.999 | 40.007 | 2 | 30.2527 | -10.9377 | 5.0224 |
| S01 | T13 | 159.999 | 40.007 | 2 | 27.8515 | -11.0739 | 2.7867 |
| S01 | T11 | 160.002 | 50.001 | 2 | 25.8561 | -12.2987 | 5.0658 |
| S01 | T12 | 160.002 | 50.001 | 2 | 30.2135 | -10.8209 | 5.0459 |
| S01 | T13 | 160.002 | 50.001 | 2 | 27.9392 | -11.3333 | 2.7329 |
| S01 | T11 | 160.001 | 60 | 2 | 25.8142 | -12.1768 | 5.0674 |
| S01 | T12 | 160.001 | 60 | 2 | 30.1726 | -10.7018 | 5.0488 |
| S01 | T13 | 160.001 | 60 | 2 | 28.0299 | -11.5983 | 2.7276 |
| S01 | T11 | 160.012 | 69.999 | 2 | 25.773 | -12.0548 | 5.046 |

… (392 more rows in the original file)

**Sheet: C6 Axis fit**

| C6  Site adjustment and axis fit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One least-squares solution: GNSS at P1 to P3, levels, all total station shots, both mounts. |   |   |   |   |   |   |
| Mount model |   |   |   |   |   |   |
| ANT-1: target = REF + R(tilt) R(az) \[offset along beam heading + R(el about elevation axis) x target offset\]. REF is the point on the azimuth axis nearest the elevation axis.  ANT-2: target = REF + R(X axis direction) R(X) \[offset up + R(Y about Y axis) x target offset\]. REF is the point on the … |   |   |   |   |   |   |
| Results in the site frame (E, N, U meters from origin near P1; see C7) |   |   |   |   |   |   |
| Point | E (m) | N (m) | U (m) | sd E (mm) | sd N (mm) | sd U (mm) |
| ANT-1 REF | 28.0135 | -11.4865 | 4.329 | 0.4064 | 0.4066 | 0.7168 |
| ANT-2 REF | 165.972 | 180.024 | 7.7415 | 2.2208 | 1.6482 | 1.4297 |
| P1 | -0 | 0.0004 | 0.0004 | 0.4252 | 0.5034 | 0.7184 |
| P2 | 57.3178 | 14.2074 | -0.8707 | 0.4979 | 0.5374 | 0.7656 |
| P3 | 21.4476 | -47.9311 | -2.0333 | 0.5811 | 0.4097 | 0.7184 |
| P4 | 124.61 | 146.886 | 3.4122 | 1.8492 | 1.1955 | 1.221 |
| P5 | 199.204 | 161.558 | 2.6548 | 2.0134 | 2.0174 | 1.4654 |
| P6 | 158.867 | 221.393 | 4.8709 | 2.6876 | 1.5695 | 1.5559 |
| Mount parameters |   |   |   |   |   |   |
| Parameter | ANT-1 | sd | ANT-2 | sd | Meaning |   |
| Axis offset (mm) | 2.7051 | 0.048 | 709.424 | 0.0609 | ANT-1 manual: 3 mm or better. ANT-2 manual: 711 mm nominal, measured 1.8 mm shorter |   |
| First axis tilt / direction east (mrad) | -0.1357 | 0.0129 | -6.4889 | 0.0315 | ANT-1: lean of azimuth axis, + east. ANT-2: direction of X axis, + east of true north, so 0.37 deg west |   |
| First axis tilt north / rise (mrad) | -0.2078 | 0.0136 | 0.2493 | 0.0215 | ANT-1: lean of azimuth axis, + north. ANT-2: + means north end of X axis is high |   |
| Axes out of square (mrad) | -0.027 | 0.0323 | -0.0258 | 0.0377 |   |   |
| First axis readout zero (mrad) | 21.2008 | 0.0269 | -1.0497 | 0.0229 | Add to readout to get true. ANT-1: 1.21 deg. ANT-2: -0.06 deg |   |
| Fit |   |   |   |   |   |   |
| Setup | rms hz (arcsec) | rms zen (arcsec) | rms dist (mm) | Shots | Circle orientation (deg) |   |
| S01 | 1.5141 | 1.9356 | 0.5272 | 152 | -16.2024 |   |
| S02 | 1.3113 | 1.5851 | 0.4743 | 165 | 156.155 |   |
| S03 | 1.3929 | 1.9078 | 0.475 | 139 | -138.894 |   |
| S04 | 1.1654 | 1.2425 | 0.519 | 185 | 77.756 |   |
| S05 | 1.4744 | 1.393 | 0.5158 | 104 | -90.276 |   |
| S05b | 1.4666 | 1.4285 | 0.5114 | 104 | -90.2672 |   |
| S06 | 1.3224 | 1.394 | 0.5729 | 196 | -98.6561 |   |
| 3,510 observation equations, 421 unknowns, variance factor 0.72. No shot is rejected; none exceeds four sigma. Cross-range misfit on the dish targets is 0.3 mm across and 0.3 mm in height. Collimation 2.3, index 3.1 arcsec. Deflection of the vertical is taken from the GEOID18 slope: 66 ppm rising … |   |   |   |   |   |   |
| Target offsets from REF with the dish at readout zero position, right / forward / up for ANT-1, east / north / up for ANT-2 (m) |   |   |   |   |   |   |
| Target | Right / E | Forward / N | Up |   |   |   |
| T11 | 2.304 | 0.6115 | 0.4188 |   |   |   |
| T12, obs 20 to 224 | -2.2971 | 0.5975 | 0.4028 |   |   |   |
| T12b, obs 225 on | -2.3015 | 0.6057 | 0.4145 |   |   |   |
| T13 | 0.021 | -1.3327 | -0.8949 |   |   |   |
| T21 | 2.0871 | 0.5141 | 0.1957 |   |   |   |
| T22 | -2.093 | -0.4877 | 0.2033 |   |   |   |
| T23 | 0.3111 | 2.2138 | -0.2885 |   |   |   |
| T12 moved when it fell (mm) | -4.4671 | 8.2083 | 11.6668 |   |   |   |
| Check: plain circle fits to C5, no mount model |   |   |   |   |   |   |
| Sweep | Points | rms (mm) | REF minus adopted E (mm) | N (mm) | U (mm) | Axis offset (mm) |
| ANT-1  Azimuth sweep at El 15 | 57 | 0.2987 | first axis |   |   |   |
| ANT-1  El sweep at Az 40 | 46 | 0.2978 | -0.0099 | -0.0948 | -1.2732 | 2.6812 |
| ANT-1  El sweep at Az 160 | 49 | 0.2839 | -0.0101 | -0.0949 | -0.483 | 2.4052 |
| ANT-1  El sweep at Az 280 | 43 | 0.3584 | -0.0103 | -0.0953 | 1.1876 | 2.9507 |
| ANT-2  X sweep at Y 0 | 95 | 0.336 | first axis |   |   |   |
| ANT-2  Y sweep at X 0 | 92 | 0.3075 | -0.066 | -0.0664 | 0.0648 | 709.258 |
| ANT-2  Y sweep at X 320 | 44 | 0.3534 | -0.0652 | -0.1913 | 0.0648 | 709.256 |
| ANT-2  Y sweep at X 40 | 45 | 0.2926 | -0.0677 | 0.2021 | 0.0649 | 709.455 |
| Effect of choices (other minus adopted, mm) |   |   |   |   |   |   |
| Choice | ANT-1 E | ANT-1 N | ANT-1 U | ANT-2 E | ANT-2 N | ANT-2 U |
| Keep GNSS height at P2 | 0 | 0 | -1.9 | 0 | 0 | -3 |
| Drop P2 GNSS altogether | -0.1 | 0.3 | 0 | -1.8 | 1.5 | 0 |
| No weather correction | 0 | 0.1 | -0.1 | -2.5 | -4 | -0.1 |
| "Later" weather readings | 0.1 | 0 | 0 | 0.6 | 0.2 | 0 |
| Prism constant left free (30.05 mm) | 0 | 0 | 0 | 0 | 0 | 0 |
| No levels | 0 | 0 | 0 | 0 | 0 | 0.2 |

… (3 more sheets in the original file: C7 Transform, C8 Elevations, C9 Error budget)

## 26-0117\_letter\_to\_Joyce\_Bell.pdf

[Open the file](output/26-0117_letter_to_Joyce_Bell.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
Job 26-0117   Page 1 of 2
Arroyo Meridian Geomatics
Los Angeles, California
February 2026
Joyce Bell, Station Manager, Bee Canyon Teleport LLC
Positions for ANT-1 and ANT-2 (our job 26-0117)
Dear Joyce,
Both dishes are measured, and the positions are good enough for Madison: within about 6 mm sideways and 10 mm in
height, 19 times out of 20. Each person’s numbers are below. Three things matter to everyone:
• On ANT-2 the two axes do not cross. One sits 0.709 m above the other. All ANT-2 numbers are for the lower axis, at
the point directly beneath the upper one. That is the point Madison’s form asks for.
• ANT-1’s new position is 2.16 m from the one in the tracking software. The dish has not jumped. The reasons are
under Madison’s table.
• Please don’t copy numbers from one table to another. Each uses a different reference system. Madison’s positions
are about 2 m from Sharon’s and Paul’s, and Sharon’s elevations are 0.29 m (0.95 ft) above Paul’s. All are correct for
their purpose.
Madison Wells: tracking software
ITRF2020, July 1, 2026 (2026.50)
ANT-1
ANT-2
X (m)
−2518069.6917
−2517898.2842
Velocity −0.02882 m/yr
Y (m)
−4634620.4960
−4634593.9897
Velocity 0.02537 m/yr
Z (m)
3574877.0765
3575037.1930
Velocity 0.01286 m/yr
Latitude (deg)
34.30701424
34.30874055
Longitude (deg)
−118.51600051
−118.51450186
Minus means west
Height (m)
440.5294
443.9465
Ellipsoid height, not sea level
Axis offset (m)
0.0027
0.7094
Measured; the ANT-2 manual says 0.711
Uncertainty E / N / up (mm)
2 / 2 / 5
3 / 3 / 5
One sigma
These are already in her sheet. Why ANT-1 moved 2.16 m (1.93 m west, 0.66 m north, 0.71 m down):
• 1.52 m is a labeling mistake. The 2012 certificate says “WGS 84,” but its numbers only fit a different system, NAD
83. I worked this out from the numbers; the certificate doesn’t say so.
• 0.67 m is the ground moving. The ground here travels northwest about 4 cm a year with its tectonic plate, and the
old numbers are fixed at 2010.
• 0.03 m is real disagreement between the two surveys, which is what the 2012 surveyor said to expect. (The three
point in different directions, so they don’t simply add up.)
Before she loads it:
• Change both dishes at the same time. ANT-1 results will show a step on the day of the change.
• For ANT-2, the software adds the 0.709 m itself. Nobody should raise the position to the upper axis as well.
• ANT-2’s lower axis points 0.37 degrees west of true north. Her form has no box for that, so the pointing setup needs
to allow for it before July 1.

--- page 2 of 2 ---
Job 26-0117   Page 2 of 2
Sharon Jenkins: license filing
NAD 83, meters
ANT-1
ANT-2
Latitude
34° 18' 25.2" N
34° 18' 31.4" N
Longitude
118° 30' 57.5" W
118° 30' 52.1" W
Ground above sea level (m)
469.7
473.2
NAVD 88, as it is today, from GPS
Axis point above ground (m)
5.95
5.81
ANT-2: lower axis; the upper is 0.71 m
higher
• The axis height is not the overall height of the dish. If a form asks for the top of the antenna, that is a different
number, and we didn’t measure it.
Paul Gutierrez: conduit plan
State Plane Zone 5
ANT-1
ANT-2
Northing (ft)
1,934,508.19
1,935,134.10
Easting (ft)
6,405,846.74
6,406,302.53
Elevation, NAVD 88 (ft)
1,559.41
1,570.57
ANT-2: lower axis; the upper is 2.33 ft
higher
NAD 83(2011), epoch 2010.00, US survey feet. Northing and easting are good to about 0.02 ft.
• The two bench marks on the road no longer agree. They are off from each other by 0.15 ft. I used L 1158, which is
set in bedrock. K 1158 is in a culvert wall and is rated less stable. Any elevation on the drawing that came from K
1158 alone needs 0.15 ft added to match.
• The whole hill is about 0.95 ft higher than both bench marks say. Their official elevations date from 1991, so the
1994 Northridge earthquake is the likely cause. I kept Paul on the bench-mark values so his drawing agrees with
itself. Slopes and depths are unaffected, but GPS elevations should not be mixed in.
• I used US survey feet, the usual unit for Zone 5. If the drawing is in international feet, the points would land about 13
ft off.
Other calls I made
• Two of the five permanent GPS stations we measured from (Sunland and Van Nuys) no longer match their published
2022 coordinates. I left both out. Using them as published would have put the dishes about 14 mm too low.
• One target fell off ANT-1 during the work and went back 15 mm from where it had been. I treated it as a new target
from then on, so it does no harm.
Two questions to pass on
• Paul: which bench mark did each drawing elevation come from, and is the drawing in US survey feet?
• Madison: does the software assume ANT-2’s lower axis runs exactly north-south?
The workbook shows the calculations and every judgment call. Our own independent check is still to be done, so please
ask Madison to hold off loading the sheet until Harold confirms it.
Sincerely,
Jin Davis
Arroyo Meridian Geomatics
```

## station\_parameter\_sheet\_FD-12\_rev3\_ANT-1\_ANT-2.xlsx

[Open the file](output/station_parameter_sheet_FD-12_rev3_ANT-1_ANT-2.xlsx) · Excel workbook, 6 KB

**Sheet: STATION**

| STATION PARAMETER SHEET |   |   |   |
|---|---|---|---|
| Bee Canyon Teleport, Flight Dynamics     Form FD-12 rev 3     Owner: M. Wells |   |   |   |
| Field | Unit | ANT-1 | ANT-2 |
| MOUNT (AZEL / XY) |   | AZEL | XY |
| FRAME |   | ITRF2020 | ITRF2020 |
| EPOCH | decimal yr | 2026.5 | 2026.5 |
| REF X | m | -2,518,069.69 | -2,517,898.28 |
| REF Y | m | -4,634,620.50 | -4,634,593.99 |
| REF Z | m | 3,574,877.08 | 3,575,037.19 |
| REF latitude (GRS 80) | deg, + north | 34.307 | 34.3087 |
| REF longitude (GRS 80) | deg, + east | -118.516 | -118.514 |
| REF height (GRS 80) | m | 440.529 | 443.947 |
| VEL X | m/yr | -0.0288 | -0.0288 |
| VEL Y | m/yr | 0.0254 | 0.0254 |
| VEL Z | m/yr | 0.0129 | 0.0129 |
| AXIS OFFSET | m | 0.0027 | 0.7094 |
| SIGMA east | mm, 1-sigma | 2 | 3 |
| SIGMA north | mm, 1-sigma | 2 | 3 |
| SIGMA up | mm, 1-sigma | 5 | 5 |
| Prepared by / date |   | Jin Davis, Arroyo Meridian Geomatics | February 2026 |
| Notes |   |   |   |
| 1. REF is the antenna reference point, IERS Conventions. |   |   |   |
| 2. The tracker propagates REF from EPOCH using VEL, and applies its own axis offset correction from MOUNT and AXIS OFFSET. |   |   |   |
| 3. SIGMA is for the position in the stated frame, not relative to site control. It sets the range bias constraint in the orbit fit. |   |   |   |
