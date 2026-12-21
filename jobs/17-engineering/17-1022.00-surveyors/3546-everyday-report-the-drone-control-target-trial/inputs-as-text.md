# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ESM\_Section\_9\_Aerial\_Mapping.pdf

[Open the file](inputs/ESM_Section_9_Aerial_Mapping.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Mountain & Gulf Railway Company
Engineering Survey Manual, Section 9
Rev. 6, effective January 5, 2026
9-1
Section 9. Aerial Mapping: Control and Accuracy
9.1 Scope
This section covers mapping of track corridors from company drones for base mapping, design surfaces and
drainage studies. It does not cover contract photography from crewed aircraft (Section 10) or laser scanning
(Section 11).
9.2 Terms
Control target. A surveyed panel whose coordinates are held, at its stated weight, in the aerotriangulation.
Check target. A surveyed panel measured in the images but never held. It must be independent of the
control in every run being tested.
Error. Mapped value minus surveyed value. A positive elevation error means the mapping is high.
Open ground. Road, ballast shoulder and bare earth, taken together. Vegetated ground. Grass and brush,
each reported on its own.
9.3 Control layout in current use
Set one control target within 100 ft of each end of the flight and others between them at about 1,000 ft, on
alternate sides of the track where the ground allows. A lookout is required for any work within 25 ft of the
centerline of track.
9.4 Accuracy limits
Table 9-1 applies to corridor flights at a ground sample distance of 0.04 ft or finer. All limits are in US
survey feet.
What is tested
Measure
Limit
Check targets
RMSEH
0.15
Check targets
RMSEV
0.10
Check targets
Mean elevation error, plus or
minus
0.05
Terrain surface, open ground
RMSEV
0.15
Terrain surface, vegetated ground
RMSEV
Report only. No limit for
base mapping.
Terrain surface used for drainage
cross-sections, any cover
RMSEV
0.30
Table 9-1. Accuracy limits, track corridor mapping
9.5 Computing accuracy
Follow the ASPRS Positional Accuracy Standards for Digital Geospatial Data, Edition 2. Report RMSE, not
a 95 percent figure. The accuracy of the check survey is part of the result:
RMSEH1 = square root of (RMSEX² + RMSEY²), from the differences at the check targets
RMSEH = square root of (RMSEH1² + RMSEH2²), where H2 is the check survey

--- page 2 of 2 ---
Mountain & Gulf Railway Company
Engineering Survey Manual, Section 9
Rev. 6, effective January 5, 2026
9-2
RMSEV = square root of (RMSEV1² + RMSEV2²), where V1 is from the differences and V2 is the check
survey
Divide by the number of points, n. Do not remove a mean error before computing RMSE. Use at least 30
check targets, and at least 15 surface shots in each cover type. A point may be left out only for a cause
recorded in the field, and the note must name it. The control fit printed by the software is not a test of
accuracy.
9.6 Trying a different control layout
A layout other than 9.3 may be proposed on the strength of a trial. The trial needs at least two flights of the
same corridor on different days, processed with identical settings. Compare all layouts on the same check
targets. A layout qualifies if it meets every limit in Table 9-1 for check targets and for open ground on each
flight taken separately. Flights are not pooled to reach a pass.
Write the trial up as a Survey Methods Note. The Standards Committee decides whether Section 9.3 is
changed.
9.7 Checks on ordinary flights
Every ordinary flight carries at least five check targets, whatever control layout is used. If any limit for
check targets in Table 9-1 is missed, stop and tell the Survey Manager before the mapping is issued.
```

## RP26\_control\_and\_checks.csv

[Open the file](inputs/RP26_control_and_checks.csv) · CSV table, 9 KB

| Point | Northing | Easting | Elev | Code | Station | Offset | Description |
|---|---|---|---|---|---|---|---|
| GT-01 | 2156092.317 | 506652.627 | 6842.581 | GT | 0+60.0 | 17.0 | 24 in panel, ballast shoulder |
| GT-02 | 2157014.635 | 506311.940 | 6871.754 | GT | 10+42.5 | -22.0 | 24 in panel, ballast shoulder |
| GT-03 | 2157883.586 | 506228.627 | 6909.451 | GT | 19+40.1 | 48.0 | 24 in panel, access road edge |
| GT-04 | 2158794.905 | 506641.534 | 6929.465 | GT | 29+56.0 | -19.0 | 24 in panel, ballast shoulder |
| GT-05 | 2159696.147 | 506796.070 | 6955.392 | GT | 39+22.0 | 21.0 | 24 in panel, signal bungalow pad, track side |
| GT-06 | 2160252.860 | 505945.360 | 6969.362 | GT | 49+41.8 | -62.0 | 24 in panel, bench above cut |
| GT-07 | 2161158.329 | 505811.280 | 7009.427 | GT | 59+32.0 | 18.0 | 24 in panel, ballast shoulder |
| GT-08 | 2161895.321 | 506401.820 | 7034.555 | GT | 68+83.7 | -20.0 | 24 in panel, ballast shoulder |
| GT-09 | 2162804.173 | 506441.469 | 7047.863 | GT | 78+16.7 | 55.0 | 24 in panel, access road edge |
| GT-10 | 2163528.264 | 505777.673 | 7088.097 | GT | 87+90.2 | -23.0 | 24 in panel, culvert headwall fill |
| GT-11 | 2164434.871 | 505633.143 | 7116.113 | GT | 97+60.0 | 19.0 | 24 in panel, ballast shoulder |
| GT-12 | 2165337.958 | 505936.133 | 7126.837 | GT | 107+22.4 | -71.0 | 24 in panel, old section house pad |
| GT-13 | 2166129.335 | 505521.326 | 7175.311 | GT | 117+48.3 | 22.0 | 24 in panel, ballast shoulder |
| GT-14 | 2166478.131 | 504667.265 | 7204.077 | GT | 126+70.0 | -18.0 | 24 in panel, ballast shoulder |
| CK-01 | 2156193.195 | 506450.437 | 6807.572 | CK | 2+18.4 | -144.1 | 12 in panel, rebar &amp; washer |
| CK-02 | 2156722.733 | 506520.936 | 6884.165 | CK | 7+00.3 | 86.6 | 12 in panel, rebar &amp; washer |
| CK-03 | 2156918.325 | 506273.508 | 6847.031 | CK | 9+62.7 | -88.3 | 12 in panel, rebar &amp; washer |
| CK-04 | 2157428.050 | 506258.145 | 6896.869 | CK | 14+52.4 | 54.6 | 12 in panel, nail in rock |
| CK-05 | 2157761.441 | 506105.157 | 6881.406 | CK | 18+03.8 | -58.5 | 12 in panel, nail in rock |
| CK-06 | 2158108.782 | 506416.216 | 6946.492 | CK | 22+49.2 | 143.6 | 12 in panel, rebar &amp; washer |
| CK-07 | 2158503.107 | 506405.416 | 6935.068 | CK | 25+84.1 | -69.8 | 12 in panel, rebar &amp; washer |
| CK-08 | 2158865.954 | 506776.257 | 6919.185 | CK | 30+86.5 | 59.4 | 12 in panel, rebar &amp; washer |
| CK-09 | 2159162.732 | 506816.973 | 6942.689 | CK | 33+73.0 | -30.7 | 12 in panel, nail in rock |
| CK-10 | 2159488.380 | 506960.784 | 6922.175 | CK | 36+90.2 | 105.6 | 12 in panel, nail in rock |
| CK-11 | 2159777.236 | 506567.805 | 6991.090 | CK | 41+40.0 | -110.1 | 12 in panel, nail in rock |
| CK-12 | 2160261.819 | 506270.590 | 6942.904 | CK | 46+74.6 | 123.6 | 12 in panel, nail in rock |
| CK-13 | 2160206.490 | 505929.846 | 6953.963 | CK | 49+29.4 | -109.3 | 12 in panel, nail in rock |
| CK-14 | 2160555.431 | 505781.941 | 6994.232 | CK | 52+71.2 | 29.2 | 12 in panel, nail &amp; washer in road |
| CK-15 | 2161068.840 | 505579.538 | 6964.139 | CK | 57+65.5 | -149.1 | 12 in panel, rebar &amp; washer |
| CK-16 | 2161254.141 | 505911.769 | 7015.103 | CK | 60+73.4 | 31.8 | 12 in panel, nail &amp; washer in road |
| CK-17 | 2161667.513 | 506054.197 | 6983.747 | CK | 64+73.0 | -145.6 | 12 in panel, rebar &amp; washer |
| CK-18 | 2161838.717 | 506536.916 | 7068.680 | CK | 68+97.8 | 125.8 | 12 in panel, nail in rock |
| CK-19 | 2162329.110 | 506425.646 | 7073.973 | CK | 73+47.4 | -102.0 | 12 in panel, nail in rock |
| CK-20 | 2162788.823 | 506345.120 | 7063.917 | CK | 78+55.7 | -34.1 | 12 in panel, rebar &amp; washer |
| CK-21 | 2163048.222 | 506310.851 | 7042.558 | CK | 80+83.0 | 97.9 | 12 in panel, rebar &amp; washer |
| CK-22 | 2163387.244 | 506087.588 | 7043.022 | CK | 84+87.4 | 132.8 | 12 in panel, nail in rock |
| CK-23 | 2163515.123 | 505683.999 | 7115.478 | CK | 88+37.9 | -104.7 | 12 in panel, rebar &amp; washer |
| CK-24 | 2164130.987 | 505605.394 | 7095.046 | CK | 94+40.7 | 50.8 | 12 in panel, rebar &amp; washer |
| CK-25 | 2164315.708 | 505683.310 | 7139.185 | CK | 96+54.4 | 104.7 | 12 in panel, nail in rock |
| CK-26 | 2164835.612 | 505744.581 | 7117.621 | CK | 101+71.5 | -46.5 | 12 in panel, rebar &amp; washer |
| CK-27 | 2165154.235 | 506038.495 | 7160.857 | CK | 105+83.8 | 87.4 | 12 in panel, rebar &amp; washer |
| CK-28 | 2165476.622 | 506066.020 | 7152.184 | CK | 108+78.8 | 44.1 | 12 in panel, nail &amp; washer in road |
| CK-29 | 2165913.236 | 505907.751 | 7172.949 | CK | 113+20.0 | 50.4 | 12 in panel, nail in rock |
| CK-30 | 2166224.583 | 505479.770 | 7200.907 | CK | 118+25.9 | 91.2 | 12 in panel, rebar &amp; washer |
| CK-31 | 2166215.304 | 505100.274 | 7206.784 | CK | 121+66.8 | -75.8 | 12 in panel, rebar &amp; washer |
| CK-32 | 2166440.252 | 504901.091 | 7187.181 | CK | 124+41.7 | 45.3 | 12 in panel, nail &amp; washer in road |
| 501 | 2156192.726 | 506639.361 | 6848.423 | RD | 1+59.6 | 35.4 | access rd CL |
| 502 | 2156218.761 | 506489.659 | 6821.758 | BE | 2+30.6 | -98.9 | top of cut |
| 503 | 2156687.960 | 506493.452 | 6871.329 | BE | 6+75.7 | 49.7 | bare fill slope |
| 504 | 2156872.033 | 506512.250 | 6899.572 | GR | 8+44.9 | 124.4 | swale, grass |
| 505 | 2157005.725 | 506526.482 | 6918.916 | OK | 9+67.7 | 179.3 | scrub oak |
| 506 | 2156938.791 | 506288.120 | 6854.595 | BE | 9+77.7 | -68.1 | wash bottom |
| 507 | 2156959.940 | 506236.134 | 6841.631 | OK | 10+13.9 | -111.0 | scrub oak |
| 508 | 2157032.724 | 506313.970 | 6873.135 | RD | 10+59.0 | -14.5 | ballast shldr |
| 509 | 2157118.621 | 506197.290 | 6850.349 | BE | 11+76.8 | -98.9 | bare bench |
| 510 | 2157276.808 | 506300.285 | 6890.616 | RD | 12+95.4 | 47.9 | access rd edge |
| 511 | 2157254.431 | 506210.747 | 6876.270 | BE | 13+01.8 | -44.1 | wash bottom |
| 512 | 2157814.822 | 506083.427 | 6874.664 | BE | 18+51.7 | -84.7 | bare bench |
| 513 | 2158010.616 | 506195.235 | 6901.776 | RD | 20+56.2 | -17.6 | turnout pad |

… (62 more rows in the original file)

## RP26\_corridor\_and\_targets.dxf

[Open the file](inputs/RP26_corridor_and_targets.dxf) · CAD drawing (DXF), 167 KB

```
Drawing with 135 objects on the layers 0, Defpoints, TRACK-CL, ROW, ACCESS-RD, STATIONS, TARGET-GT, TARGET-CK, TEXT-GT, TEXT-CK
Text in the drawing:
0+00
10+00
20+00
30+00
40+00
50+00
60+00
70+00
80+00
90+00
100+00
110+00
120+00
GT-01
GT-02
GT-03
GT-04
GT-05
GT-06
GT-07
GT-08
GT-09
GT-10
GT-11
GT-12
GT-13
GT-14
CK-01
CK-02
CK-03
CK-04
CK-05
CK-06
CK-07
CK-08
CK-09
CK-10
CK-11
CK-12
CK-13
CK-14
CK-15
CK-16
CK-17
CK-18
CK-19
CK-20
CK-21
CK-22
CK-23
CK-24
CK-25
CK-26
CK-27
CK-28
CK-29
CK-30
CK-31
CK-32
```

## RP26\_field\_log.xlsx

[Open the file](inputs/RP26_field_log.xlsx) · Excel workbook, 8 KB

**Sheet: Target times**

| RP26 - control target times, Z. Esposito, 11-14 May 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Clock minutes at the target. Two-person crew. Third person (lookout) only where marked Y, there the whole time the crew is. |   |   |   |   |   |   |
| Target | Offset from CL (ft) | Lookout? | Set panel (min) | Survey (min) | Pick up (min) | Note |
| GT-01 | 17 | Y | 14 | 22 | 8 |   |
| GT-02 | -22 | Y | 16 | 24 | 9 |   |
| GT-03 | 48 | N | 11 | 20 | 6 |   |
| GT-04 | -19 | Y | 15 | 23 | 8 |   |
| GT-05 | 21 | Y | 13 | 22 | 7 | inside the bungalow fence line |
| GT-06 | -62 | N | 24 | 27 | 14 | steep scramble up the bench |
| GT-07 | 18 | Y | 14 | 21 | 8 |   |
| GT-08 | -20 | Y | 17 | 25 | 9 |   |
| GT-09 | 55 | N | 12 | 20 | 6 |   |
| GT-10 | -23 | Y | 19 | 26 | 10 | 2 trains, waited clear |
| GT-11 | 19 | Y | 15 | 23 | 8 |   |
| GT-12 | -71 | N | 22 | 28 | 13 | gate locked, walked in |
| GT-13 | 22 | Y | 14 | 22 | 8 |   |
| GT-14 | -18 | Y | 16 | 24 | 9 |   |
| Driving the access road end to end, job briefing and base setup took 2.6 hr of clock time. Same whatever the layout, so not in the minutes above. |   |   |   |   |   |   |
| Check targets (CK) and ground shots were extra for the trial. A normal flight gets 5 checks set along the access road, whichever layout we use. |   |   |   |   |   |   |
| Offsets: + is right of centerline going up-station (north). |   |   |   |   |   |   |

**Sheet: Daily notes**

| Date | Crew | Notes |
|---|---|---|
| Mon 11 May | ZE, T. Alexander, lookout | Set GT-01 to GT-14 and CK-01 to CK-32. Sunny, dry. Started total station ties from RP-1, RP-2, RP-3. |
| Tue 12 May | ZE, T. Alexander, lookout | Flight 1, 8:10 launch. All 46 panels seen and flat before launch. Finished target ties and levels after landing. Oak starting to leaf out below the tunnel approach, maybe half. |
| Wed 13 May | ZE, T. Alexander, lookout | Ground shots 501 to 575 (RD 20, BE 20, GR 18, OK 17). Rod on the ground every time, parted the brush. Found CK-17 trampled in the afternoon, elk by the look of it, panel dragged off its rebar about 0.3 ft. Did not reset or re-shoot it. |
| Thu 14 May | ZE, T. Alexander, lookout | Flight 2, 1:35 launch. Panels checked in the morning, all good except CK-17 as above, so do not use CK-17 for Flight 2. Gusty at the north end. Picked up all panels after landing. |

**Sheet: Survey of points**

| Item | Value |
|---|---|
| Adjusted by | Theresa Stevens, 20 May 2026 |
| File | RP26\_control\_and\_checks.csv |
| System | NAD83(2011) epoch 2010.00, New Mexico East Zone (3001), US survey feet, grid |
| Heights | NAVD88, GEOID18 at RP-1, digital levels through RP-1, RP-2, RP-3 and all targets |
| Targets, GT and CK: RMSE\_H of the survey | 0.030 ft |
| Targets, GT and CK: RMSE\_V of the survey | 0.020 ft |
| Ground shots 501-575: RMSE\_V of the survey | 0.040 ft |
| Codes | GT control target; CK check target; RD access road and ballast shoulder; BE bare earth; GR grass; OK scrub oak and brush |
| Station 0+00 | MP 648.10 |

## RP26\_processing\_log.xlsx

[Open the file](inputs/RP26_processing_log.xlsx) · Excel workbook, 10 KB

**Sheet: Flights**

| RP26 trial - flights and fixed settings |   |   |
|---|---|---|
|   | Flight 1 (F1) | Flight 2 (F2) |
| Date | 12 May 2026 | 14 May 2026 |
| Take-off / landing | 8:10 - 9:25 AM MDT | 1:35 - 2:50 PM MDT |
| Air temp at launch | 46 F | 71 F |
| Wind | calm to 5 mph | 8 - 14 mph, gusty at the north end |
| Aircraft / camera | quadcopter, PPK; 45 MP full frame, 35 mm lens, mechanical shutter | same |
| Image size, pixel | 8192 x 5460, 4.39 micron | same |
| Height above ground | 260 ft, terrain following | same |
| Nominal GSD | 0.033 ft | 0.033 ft |
| Overlap, forward / side | 80% / 70% | 80% / 70% |
| Lines | 4 parallel to track, nadir only, no cross lines | same |
| Images used | 1,418 | 1,422 |
| PPK base | on RP-1 (control monument at south end) | on RP-1 |
| PPK epochs fixed | 99.6% | 99.1% |
| Corridor | MP 648.10 to 650.51, about 350 ft wide | same |
| Same for all 12 runs: Metashape Pro 2.2, alignment High, key/tie limit 60k/6k, PPK camera positions held at 0.07 ft H / 0.10 ft V, self-calibration of f, cx, cy, k1-k3, p1, p2. |   |   |
| Target accuracy for control: 0.02 ft H, 0.02 ft V. All 46 targets were marked in the images once per flight, then only the control/check switch was changed between runs. |   |   |
| Surface: dense cloud High, ground classified with the same settings every time (15 deg, 0.5 ft, 30 ft cell), 0.5 ft DTM. Surface elevations at the ground shots are bilinear from the DTM. |   |   |
| All coordinates NAD83(2011) New Mexico East, US survey feet, grid; NAVD88 by GEOID18. X = easting, Y = northing. |   |   |

**Sheet: Layouts**

| Targets held as control in each layout (x). The rest go in as checks. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Target | Station | Layout A | Layout B | Layout C | Layout D | Layout E | Layout F |
| GT-01 | 0+60.0 |   |   | x | x | x | x |
| GT-02 | 10+42.5 |   |   |   |   |   | x |
| GT-03 | 19+40.1 |   |   |   |   | x | x |
| GT-04 | 29+56.0 |   |   |   |   |   | x |
| GT-05 | 39+22.0 |   |   |   | x | x | x |
| GT-06 | 49+41.8 |   |   |   |   |   | x |
| GT-07 | 59+32.0 |   | x |   |   |   | x |
| GT-08 | 68+83.7 |   |   |   |   | x | x |
| GT-09 | 78+16.7 |   |   |   |   |   | x |
| GT-10 | 87+90.2 |   |   |   | x | x | x |
| GT-11 | 97+60.0 |   |   |   |   |   | x |
| GT-12 | 107+22.4 |   |   |   |   | x | x |
| GT-13 | 117+48.3 |   |   |   |   |   | x |
| GT-14 | 126+70.0 |   |   | x | x | x | x |
| No. of control |   | 0 | 1 | 2 | 4 | 7 | 14 |
| A = PPK only. B = one near the middle. C = both ends. D, E = ends plus even steps between. F = what we do now. |   |   |   |   |   |   |   |
| CK-01 to CK-32 are checks in every run. |   |   |   |   |   |   |   |

**Sheet: Runs**

| One line per run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Flight | Layout | Control targets | Processed | Reproj. RMS (px) | f (px) | cx (px) | cy (px) | k1 | k2 | k3 | Control fit RMSE X (ft) | Control fit RMSE Y (ft) | Control fit RMSE Z (ft) | Note |
| F1-A | 1 | A | 0 | 2026-05-26 | 0.609 | 7974.01 | 4.87 | -11.32 | -0.0413 | 0.0186 | -0.006 | n/a | n/a | n/a | f came out well away from every other F1 run |
| F1-B | 1 | B | 1 | 2026-05-26 | 0.611 | 7967.6 | 4.84 | -11.33 | -0.0413 | 0.0187 | -0.0061 | 0.011 | 0.009 | 0.014 | GT-07, nearest to mid-length |
| F1-C | 1 | C | 2 | 2026-05-27 | 0.606 | 7968.98 | 4.8 | -11.73 | -0.0411 | 0.0187 | -0.0061 | 0.006 | 0.006 | 0.013 |   |
| F1-D | 1 | D | 4 | 2026-05-27 | 0.605 | 7968.67 | 4.75 | -11.6 | -0.0413 | 0.0188 | -0.0061 | 0.015 | 0.009 | 0.005 |   |
| F1-E | 1 | E | 7 | 2026-05-28 | 0.609 | 7968.46 | 4.72 | -11.56 | -0.0411 | 0.0187 | -0.0061 | 0.012 | 0.013 | 0.013 |   |
| F1-F | 1 | F | 14 | 2026-05-28 | 0.608 | 7968.21 | 4.63 | -11.35 | -0.0412 | 0.0186 | -0.0061 | 0.011 | 0.011 | 0.013 | current practice |
| F2-A | 2 | A | 0 | 2026-06-01 | 0.632 | 7963.61 | 5.16 | -11.21 | -0.0409 | 0.0189 | -0.0061 | n/a | n/a | n/a | and the other way on the second flight? |
| F2-B | 2 | B | 1 | 2026-06-01 | 0.625 | 7967.93 | 5.1 | -11.02 | -0.0409 | 0.0188 | -0.0061 | 0.025 | 0.021 | 0.008 |   |
| F2-C | 2 | C | 2 | 2026-06-02 | 0.631 | 7970.37 | 5.35 | -11.18 | -0.0409 | 0.0187 | -0.0062 | 0.008 | 0.004 | 0.019 |   |
| F2-D | 2 | D | 4 | 2026-06-02 | 0.63 | 7967.66 | 5.19 | -11.03 | -0.041 | 0.0186 | -0.0061 | 0.013 | 0.006 | 0.01 |   |
| F2-E | 2 | E | 7 | 2026-06-03 | 0.633 | 7967.38 | 5.11 | -11.32 | -0.0409 | 0.0187 | -0.0061 | 0.011 | 0.007 | 0.017 |   |
| F2-F | 2 | F | 14 | 2026-06-03 | 0.634 | 7967.34 | 5 | -11.33 | -0.041 | 0.0186 | -0.006 | 0.012 | 0.012 | 0.013 |   |
| Control fit is the software's own figure on the targets it was held to. Not an independent check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## RP26\_run\_surface\_at\_shots.csv

[Open the file](inputs/RP26_run_surface_at_shots.csv) · CSV table, 8 KB

| Point | Code | F1-A | F1-B | F1-C | F1-D | F1-E | F1-F | F2-A | F2-B | F2-C | F2-D | F2-E | F2-F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 501 | RD | 6848.18 | 6848.20 | 6848.42 | 6848.38 | 6848.39 | 6848.38 | 6848.61 | 6848.61 | 6848.41 | 6848.43 | 6848.42 | 6848.42 |
| 502 | BE | 6821.52 | 6821.58 | 6821.75 | 6821.75 | 6821.74 | 6821.76 | 6821.98 | 6821.98 | 6821.77 | 6821.80 | 6821.77 | 6821.78 |
| 503 | BE | 6870.99 | 6871.06 | 6871.22 | 6871.24 | 6871.23 | 6871.23 | 6871.47 | 6871.49 | 6871.25 | 6871.29 | 6871.28 | 6871.29 |
| 504 | GR | 6899.39 | 6899.47 | 6899.60 | 6899.65 | 6899.63 | 6899.63 | 6899.74 | 6899.75 | 6899.52 | 6899.56 | 6899.57 | 6899.56 |
| 505 | OK | 6919.05 | 6919.09 | 6919.25 | 6919.26 | 6919.25 | 6919.23 | 6919.63 | 6919.60 | 6919.41 | 6919.45 | 6919.42 | 6919.44 |
| 506 | BE | 6854.42 | 6854.48 | 6854.60 | 6854.65 | 6854.64 | 6854.62 | 6854.82 | 6854.81 | 6854.63 | 6854.67 | 6854.64 | 6854.65 |
| 507 | OK | 6842.12 | 6842.17 | 6842.31 | 6842.34 | 6842.33 | 6842.35 | 6842.83 | 6842.81 | 6842.61 | 6842.66 | 6842.63 | 6842.65 |
| 508 | RD | 6872.92 | 6872.95 | 6873.10 | 6873.14 | 6873.10 | 6873.12 | 6873.25 | 6873.24 | 6873.05 | 6873.09 | 6873.07 | 6873.08 |
| 509 | BE | 6850.13 | 6850.20 | 6850.32 | 6850.36 | 6850.33 | 6850.34 | 6850.48 | 6850.46 | 6850.26 | 6850.31 | 6850.28 | 6850.29 |
| 510 | RD | 6890.45 | 6890.50 | 6890.62 | 6890.65 | 6890.65 | 6890.67 | 6890.78 | 6890.75 | 6890.55 | 6890.58 | 6890.58 | 6890.59 |
| 511 | BE | 6876.06 | 6876.12 | 6876.26 | 6876.28 | 6876.25 | 6876.26 | 6876.46 | 6876.45 | 6876.25 | 6876.30 | 6876.26 | 6876.29 |
| 512 | BE | 6874.60 | 6874.70 | 6874.81 | 6874.84 | 6874.83 | 6874.83 | 6874.94 | 6874.90 | 6874.71 | 6874.76 | 6874.75 | 6874.77 |
| 513 | RD | 6901.51 | 6901.60 | 6901.68 | 6901.73 | 6901.70 | 6901.72 | 6901.90 | 6901.90 | 6901.66 | 6901.70 | 6901.73 | 6901.74 |
| 514 | RD | 6913.25 | 6913.36 | 6913.44 | 6913.45 | 6913.44 | 6913.47 | 6913.60 | 6913.60 | 6913.38 | 6913.40 | 6913.43 | 6913.47 |
| 515 | GR | 6866.64 | 6866.75 | 6866.82 | 6866.86 | 6866.84 | 6866.86 | 6867.02 | 6866.98 | 6866.76 | 6866.82 | 6866.85 | 6866.85 |
| 516 | GR | 6957.91 | 6958.05 | 6958.12 | 6958.15 | 6958.15 | 6958.16 | 6958.28 | 6958.25 | 6958.05 | 6958.09 | 6958.15 | 6958.15 |
| 517 | BE | 6967.09 | 6967.24 | 6967.27 | 6967.29 | 6967.30 | 6967.31 | 6967.46 | 6967.44 | 6967.22 | 6967.29 | 6967.33 | 6967.33 |
| 518 | RD | 6935.94 | 6936.08 | 6936.13 | 6936.16 | 6936.16 | 6936.17 | 6936.24 | 6936.20 | 6935.99 | 6936.07 | 6936.11 | 6936.11 |
| 519 | OK | 6903.70 | 6903.84 | 6903.89 | 6903.90 | 6903.90 | 6903.91 | 6904.23 | 6904.21 | 6903.99 | 6904.06 | 6904.12 | 6904.11 |
| 520 | BE | 6909.69 | 6909.83 | 6909.89 | 6909.89 | 6909.92 | 6909.93 | 6910.09 | 6910.03 | 6909.82 | 6909.92 | 6909.98 | 6909.94 |
| 521 | BE | 6959.46 | 6959.61 | 6959.65 | 6959.66 | 6959.70 | 6959.67 | 6959.77 | 6959.74 | 6959.56 | 6959.63 | 6959.66 | 6959.64 |
| 522 | GR | 6928.70 | 6928.85 | 6928.89 | 6928.90 | 6928.94 | 6928.93 | 6929.07 | 6929.01 | 6928.81 | 6928.89 | 6928.94 | 6928.92 |
| 523 | BE | 6973.54 | 6973.68 | 6973.72 | 6973.74 | 6973.77 | 6973.76 | 6973.96 | 6973.92 | 6973.71 | 6973.78 | 6973.81 | 6973.80 |
| 524 | RD | 6956.53 | 6956.68 | 6956.72 | 6956.71 | 6956.75 | 6956.74 | 6956.94 | 6956.87 | 6956.67 | 6956.77 | 6956.79 | 6956.80 |
| 525 | OK | 6989.11 | 6989.31 | 6989.32 | 6989.33 | 6989.35 | 6989.33 | 6989.66 | 6989.60 | 6989.38 | 6989.49 | 6989.53 | 6989.52 |
| 526 | BE | 6933.35 | 6933.54 | 6933.54 | 6933.56 | 6933.60 | 6933.59 | 6933.59 | 6933.54 | 6933.34 | 6933.46 | 6933.47 | 6933.46 |
| 527 | BE | 6980.25 | 6980.42 | 6980.44 | 6980.44 | 6980.51 | 6980.47 | 6980.61 | 6980.56 | 6980.34 | 6980.47 | 6980.50 | 6980.48 |
| 528 | RD | 6969.95 | 6970.12 | 6970.13 | 6970.13 | 6970.18 | 6970.15 | 6970.29 | 6970.23 | 6970.03 | 6970.17 | 6970.17 | 6970.17 |
| 529 | GR | 6943.81 | 6944.00 | 6944.00 | 6944.02 | 6944.06 | 6944.03 | 6944.18 | 6944.11 | 6943.91 | 6944.05 | 6944.05 | 6944.06 |
| 530 | RD | 6986.19 | 6986.39 | 6986.36 | 6986.40 | 6986.43 | 6986.42 | 6986.54 | 6986.43 | 6986.29 | 6986.42 | 6986.41 | 6986.43 |
| 531 | RD | 6992.07 | 6992.27 | 6992.24 | 6992.27 | 6992.30 | 6992.29 | 6992.45 | 6992.35 | 6992.18 | 6992.35 | 6992.32 | 6992.33 |
| 532 | RD | 6998.09 | 6998.28 | 6998.25 | 6998.31 | 6998.30 | 6998.34 | 6998.44 | 6998.32 | 6998.18 | 6998.32 | 6998.31 | 6998.32 |
| 533 | GR | 6959.59 | 6959.79 | 6959.75 | 6959.80 | 6959.78 | 6959.80 | 6959.90 | 6959.79 | 6959.62 | 6959.79 | 6959.76 | 6959.78 |
| 534 | RD | 7006.27 | 7006.48 | 7006.44 | 7006.49 | 7006.47 | 7006.49 | 7006.64 | 7006.51 | 7006.34 | 7006.49 | 7006.48 | 7006.49 |
| 535 | OK | 7039.81 | 7040.04 | 7039.99 | 7040.04 | 7040.04 | 7040.05 | 7040.13 | 7040.02 | 7039.86 | 7040.01 | 7040.00 | 7039.99 |
| 536 | OK | 7059.42 | 7059.61 | 7059.56 | 7059.62 | 7059.60 | 7059.59 | 7059.74 | 7059.59 | 7059.45 | 7059.63 | 7059.60 | 7059.60 |
| 537 | OK | 7055.43 | 7055.64 | 7055.57 | 7055.64 | 7055.59 | 7055.63 | 7055.81 | 7055.66 | 7055.52 | 7055.69 | 7055.66 | 7055.67 |
| 538 | OK | 6996.14 | 6996.34 | 6996.29 | 6996.35 | 6996.32 | 6996.30 | 6996.57 | 6996.42 | 6996.28 | 6996.44 | 6996.43 | 6996.42 |
| 539 | BE | 7010.07 | 7010.28 | 7010.21 | 7010.27 | 7010.25 | 7010.25 | 7010.43 | 7010.26 | 7010.12 | 7010.30 | 7010.27 | 7010.27 |
| 540 | OK | 6979.69 | 6979.91 | 6979.87 | 6979.89 | 6979.92 | 6979.89 | 6979.79 | 6979.61 | 6979.50 | 6979.66 | 6979.66 | 6979.65 |
| 541 | RD | 7046.03 | 7046.26 | 7046.19 | 7046.23 | 7046.22 | 7046.21 | 7046.34 | 7046.17 | 7046.04 | 7046.22 | 7046.21 | 7046.19 |
| 542 | BE | 7056.04 | 7056.26 | 7056.17 | 7056.25 | 7056.21 | 7056.23 | 7056.32 | 7056.17 | 7056.05 | 7056.19 | 7056.22 | 7056.21 |
| 543 | RD | 7034.24 | 7034.43 | 7034.36 | 7034.40 | 7034.40 | 7034.42 | 7034.54 | 7034.37 | 7034.26 | 7034.42 | 7034.44 | 7034.42 |
| 544 | RD | 7038.05 | 7038.27 | 7038.20 | 7038.25 | 7038.28 | 7038.24 | 7038.41 | 7038.25 | 7038.16 | 7038.28 | 7038.30 | 7038.31 |
| 545 | OK | 7080.66 | 7080.88 | 7080.80 | 7080.85 | 7080.85 | 7080.85 | 7081.07 | 7080.90 | 7080.78 | 7080.93 | 7080.95 | 7080.95 |
| 546 | OK | 7034.31 | 7034.55 | 7034.44 | 7034.52 | 7034.49 | 7034.48 | 7034.72 | 7034.54 | 7034.46 | 7034.58 | 7034.62 | 7034.62 |
| 547 | GR | 7010.42 | 7010.62 | 7010.52 | 7010.57 | 7010.57 | 7010.57 | 7010.73 | 7010.54 | 7010.45 | 7010.59 | 7010.61 | 7010.60 |
| 548 | GR | 7104.16 | 7104.37 | 7104.28 | 7104.33 | 7104.31 | 7104.35 | 7104.44 | 7104.24 | 7104.17 | 7104.30 | 7104.29 | 7104.32 |
| 549 | GR | 7034.16 | 7034.37 | 7034.26 | 7034.32 | 7034.31 | 7034.33 | 7034.52 | 7034.30 | 7034.23 | 7034.35 | 7034.38 | 7034.40 |
| 550 | GR | 7017.28 | 7017.52 | 7017.42 | 7017.45 | 7017.46 | 7017.47 | 7017.52 | 7017.33 | 7017.26 | 7017.37 | 7017.39 | 7017.40 |
| 551 | RD | 7065.88 | 7066.09 | 7066.02 | 7066.05 | 7066.05 | 7066.05 | 7066.19 | 7065.97 | 7065.91 | 7066.00 | 7066.04 | 7066.06 |
| 552 | GR | 7026.21 | 7026.44 | 7026.34 | 7026.37 | 7026.41 | 7026.41 | 7026.48 | 7026.26 | 7026.22 | 7026.32 | 7026.36 | 7026.35 |
| 553 | RD | 7084.62 | 7084.87 | 7084.76 | 7084.76 | 7084.80 | 7084.81 | 7084.90 | 7084.68 | 7084.68 | 7084.74 | 7084.77 | 7084.78 |
| 554 | RD | 7093.61 | 7093.87 | 7093.73 | 7093.74 | 7093.77 | 7093.76 | 7093.82 | 7093.61 | 7093.60 | 7093.67 | 7093.69 | 7093.71 |
| 555 | RD | 7095.14 | 7095.39 | 7095.24 | 7095.26 | 7095.26 | 7095.28 | 7095.41 | 7095.18 | 7095.17 | 7095.27 | 7095.28 | 7095.28 |
| 556 | GR | 7089.75 | 7090.00 | 7089.87 | 7089.86 | 7089.89 | 7089.90 | 7090.01 | 7089.76 | 7089.78 | 7089.87 | 7089.87 | 7089.90 |
| 557 | OK | 7077.71 | 7077.97 | 7077.84 | 7077.82 | 7077.84 | 7077.87 | 7078.10 | 7077.86 | 7077.90 | 7077.97 | 7077.99 | 7078.02 |
| 558 | GR | 7143.35 | 7143.65 | 7143.46 | 7143.46 | 7143.47 | 7143.52 | 7143.60 | 7143.39 | 7143.43 | 7143.50 | 7143.52 | 7143.53 |
| 559 | BE | 7097.68 | 7097.93 | 7097.78 | 7097.77 | 7097.79 | 7097.80 | 7097.96 | 7097.73 | 7097.78 | 7097.86 | 7097.86 | 7097.89 |

… (16 more rows in the original file)

## RP26\_run\_targets.csv

[Open the file](inputs/RP26_run_targets.csv) · CSV table, 31 KB

| Run | Label | Role | X\_est | Y\_est | Z\_est | Projections | Error\_pix |
|---|---|---|---|---|---|---|---|
| F1-A | GT-01 | check | 506652.680 | 2156092.302 | 6842.375 | 15 | 0.44 |
| F1-A | GT-02 | check | 506311.947 | 2157014.692 | 6871.539 | 15 | 0.64 |
| F1-A | GT-03 | check | 506228.701 | 2157883.532 | 6909.231 | 10 | 0.40 |
| F1-A | GT-04 | check | 506641.562 | 2158794.880 | 6929.179 | 18 | 0.36 |
| F1-A | GT-05 | check | 506796.176 | 2159696.090 | 6955.192 | 16 | 0.40 |
| F1-A | GT-06 | check | 505945.342 | 2160252.791 | 6969.169 | 15 | 0.43 |
| F1-A | GT-07 | check | 505811.263 | 2161158.269 | 7009.186 | 19 | 0.41 |
| F1-A | GT-08 | check | 506401.810 | 2161895.251 | 7034.367 | 19 | 0.15 |
| F1-A | GT-09 | check | 506441.492 | 2162804.131 | 7047.653 | 17 | 0.43 |
| F1-A | GT-10 | check | 505777.741 | 2163528.245 | 7087.952 | 9 | 0.31 |
| F1-A | GT-11 | check | 505633.195 | 2164434.880 | 7115.990 | 12 | 0.50 |
| F1-A | GT-12 | check | 505936.209 | 2165338.012 | 7126.623 | 10 | 0.32 |
| F1-A | GT-13 | check | 505521.383 | 2166129.375 | 7175.250 | 10 | 0.37 |
| F1-A | GT-14 | check | 504667.326 | 2166478.093 | 7203.882 | 12 | 0.56 |
| F1-A | CK-01 | check | 506450.461 | 2156193.175 | 6807.356 | 14 | 0.19 |
| F1-A | CK-02 | check | 506520.931 | 2156722.701 | 6883.921 | 14 | 0.49 |
| F1-A | CK-03 | check | 506273.583 | 2156918.299 | 6846.870 | 20 | 0.36 |
| F1-A | CK-04 | check | 506258.189 | 2157428.080 | 6896.659 | 20 | 0.53 |
| F1-A | CK-05 | check | 506105.189 | 2157761.448 | 6881.287 | 12 | 0.56 |
| F1-A | CK-06 | check | 506416.286 | 2158108.762 | 6946.276 | 13 | 0.25 |
| F1-A | CK-07 | check | 506405.494 | 2158503.111 | 6934.862 | 11 | 0.31 |
| F1-A | CK-08 | check | 506776.349 | 2158865.904 | 6918.995 | 11 | 0.54 |
| F1-A | CK-09 | check | 506816.996 | 2159162.706 | 6942.452 | 12 | 0.56 |
| F1-A | CK-10 | check | 506960.874 | 2159488.312 | 6922.000 | 13 | 0.37 |
| F1-A | CK-11 | check | 506567.850 | 2159777.209 | 6990.916 | 17 | 0.31 |
| F1-A | CK-12 | check | 506270.697 | 2160261.732 | 6942.658 | 16 | 0.60 |
| F1-A | CK-13 | check | 505929.923 | 2160206.487 | 6953.764 | 12 | 0.40 |
| F1-A | CK-14 | check | 505781.963 | 2160555.388 | 6993.989 | 16 | 0.45 |
| F1-A | CK-15 | check | 505579.510 | 2161068.776 | 6963.927 | 11 | 0.49 |
| F1-A | CK-16 | check | 505911.744 | 2161254.163 | 7014.916 | 10 | 0.43 |
| F1-A | CK-17 | check | 506054.188 | 2161667.434 | 6983.530 | 14 | 0.41 |
| F1-A | CK-18 | check | 506536.942 | 2161838.631 | 7068.470 | 21 | 0.50 |
| F1-A | CK-19 | check | 506425.615 | 2162329.016 | 7073.736 | 18 | 0.45 |
| F1-A | CK-20 | check | 506345.085 | 2162788.769 | 7063.770 | 20 | 0.43 |
| F1-A | CK-21 | check | 506310.886 | 2163048.195 | 7042.378 | 20 | 0.58 |
| F1-A | CK-22 | check | 506087.632 | 2163387.244 | 7042.798 | 8 | 0.48 |
| F1-A | CK-23 | check | 505683.997 | 2163515.063 | 7115.323 | 19 | 0.51 |
| F1-A | CK-24 | check | 505605.423 | 2164130.969 | 7094.807 | 20 | 0.36 |
| F1-A | CK-25 | check | 505683.347 | 2164315.660 | 7139.018 | 8 | 0.67 |
| F1-A | CK-26 | check | 505744.629 | 2164835.645 | 7117.474 | 17 | 0.19 |
| F1-A | CK-27 | check | 506038.543 | 2165154.209 | 7160.742 | 11 | 0.48 |
| F1-A | CK-28 | check | 506066.121 | 2165476.643 | 7152.010 | 20 | 0.27 |
| F1-A | CK-29 | check | 505907.807 | 2165913.245 | 7172.797 | 16 | 0.69 |
| F1-A | CK-30 | check | 505479.848 | 2166224.588 | 7200.759 | 20 | 0.28 |
| F1-A | CK-31 | check | 505100.297 | 2166215.318 | 7206.546 | 18 | 0.49 |
| F1-A | CK-32 | check | 504901.172 | 2166440.292 | 7187.098 | 21 | 0.37 |
| F1-B | GT-01 | check | 506652.659 | 2156092.319 | 6842.433 | 15 | 0.33 |
| F1-B | GT-02 | check | 506311.929 | 2157014.691 | 6871.620 | 14 | 0.54 |
| F1-B | GT-03 | check | 506228.682 | 2157883.544 | 6909.318 | 10 | 0.35 |
| F1-B | GT-04 | check | 506641.536 | 2158794.879 | 6929.324 | 18 | 0.34 |
| F1-B | GT-05 | check | 506796.143 | 2159696.102 | 6955.363 | 15 | 0.46 |
| F1-B | GT-06 | check | 505945.336 | 2160252.810 | 6969.335 | 14 | 0.34 |
| F1-B | GT-07 | control | 505811.269 | 2161158.320 | 7009.413 | 20 | 0.59 |
| F1-B | GT-08 | check | 506401.791 | 2161895.271 | 7034.609 | 19 | 0.46 |
| F1-B | GT-09 | check | 506441.450 | 2162804.134 | 7047.869 | 17 | 0.39 |
| F1-B | GT-10 | check | 505777.723 | 2163528.263 | 7088.200 | 9 | 0.27 |
| F1-B | GT-11 | check | 505633.166 | 2164434.885 | 7116.234 | 12 | 0.42 |
| F1-B | GT-12 | check | 505936.184 | 2165338.033 | 7126.932 | 11 | 0.33 |
| F1-B | GT-13 | check | 505521.350 | 2166129.391 | 7175.580 | 11 | 0.46 |

… (493 more rows in the original file)

## Survey\_Methods\_Note\_template.docx

[Open the file](inputs/Survey_Methods_Note_template.docx) · Word document, 38 KB

| **Note number**             | SMN-26-03                                                    |
|-----------------------------|--------------------------------------------------------------|
| **Title**                   | \[title\]                                                    |
| **Prepared by**             | \[name\], \[date\]                                           |
| **For**                     | Standards Committee, through M. Guerrero, PS, Survey Manager |
| **Manual section affected** | \[section\]                                                  |
| **Status**                  | Draft for committee                                          |

#### 1. Question and answer

*\[What was asked, and the answer, in one short paragraph. Say what should change in the manual, if anything.\]*

#### 2. The trial

*\[Where, when, equipment, what was varied and what was kept the same. Include a map or sketch of the layouts.\]*

#### 3. How the figures were worked out

*\[Enough for another surveyor to repeat it. Name any point left out and why.\]*

#### 4. Results

*\[Tables and charts. Show every case against its limit.\]*

#### 5. What the results show

*\[Explain the pattern, not just the pass or fail.\]*

#### 6. Field time

*\[Hours for the present method and the proposed one.\]*

#### 7. Limits of the trial

*\[What was not tested, and where the result should not be applied.\]*

#### 8. Recommendation

*\[Wording the committee can adopt or turn down.\]*

#### Files

*\[Workbook and source files behind this note.\]*
