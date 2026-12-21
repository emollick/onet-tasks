# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFT1-3\_tank\_data\_sheet.pdf

[Open the file](inputs/AFT1-3_tank_data_sheet.pdf) · PDF, 4 KB

```
Fourche Bend Aviation, Inc.  |  Little Rock, AR
TDS 41-28-301-3 Rev B
Page 1
Tank Data Sheet: AFT-1 Auxiliary Fuel Tank, -3
Heater duct, dry
Probe, active 1.4 to 31.4
Datum
Sump
37.0
66.0
11.4
5.8
32.6
2.2
FWD
AFT
Side view at tank centerline. Dimensions in inches, tank level.
Item
Value
Part number
41-28-301-3, drawing Rev B
Tank length
66.0 in (-1 tank: 57.0 in)
Cross section
Conformal to 36.0 in fuselage radius, center 25.0 in above datum, flat
side walls 70.0 in apart
Floor
Slopes from 2.2 in above datum at the forward wall to datum at the aft
wall
Heater duct
17.0 in wide × 5.8 in high, full length, 11.4 to 17.2 in above datum. New
on -3, not fitted on -1
Probe station
37.0 in aft of forward wall, on tank centerline
Internal structure
1.9 % of gross volume
Design volume at level, probe at 30.00 in
541.0 US gal
Pitch range in service
−4.0° to +5.0°, positive nose up
Prepared: M. Hunt, Fuel Systems Engineering, 2026-05-19. Reference data from the CAD model. Not a
gauging table.
```

## ANP-0640\_RevC.pdf

[Open the file](inputs/ANP-0640_RevC.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Fourche Bend Aviation, Inc.  |  Little Rock, AR
ANP-0640 Rev C
Page 1
Fuel Quantity Table: Data Reduction and Release
Document
ANP-0640
Revision
C
Effective
2025-10-06
Owner
D. Pena, Fuel Systems Engineering
Applies to
AFT-1 auxiliary tanks, all dash numbers
Approved
W. Vasquez, Applied Mathematics
1. Purpose
Each auxiliary tank is calibrated on the fuel test stand. The stand log is reduced to one table of fuel
volume against probe height and pitch attitude. The table is loaded in the fuel quantity computer (FQC)
for that tank serial number.
2. How the FQC uses the table
The FQC holds one list of heights that is shared by all pitch columns. It interpolates linearly in height
within each of the two pitch columns either side of the sensed pitch, then linearly in pitch between the two
results. It holds at most 16 height rows. It does not extrapolate.
3. Reducing the stand log
3.1   Mass in tank, lb = heel + (meter factor × totalizer). The totalizer value is the running total since the
start of the run. The heel is a scale weight and takes no meter factor.
3.2   Density at fluid temperature, lb/gal = D60 × [1 − 0.00052 × (T − 60)], where D60 is the sample
density for the run and T is the fluid temperature at that point in °F.
3.3   Volume, US gal = mass in tank ÷ density at that point. Volume is at fluid temperature. No correction
is made for tank expansion.
3.4   Probe height, in = probe counts converted through the probe certificate, linear between certificate
points. Counts are already compensated for fuel dielectric.
3.5   A run held within 0.05° of nominal pitch is taken at nominal.
3.6   Points marked VOID by the stand are not used. Any other point left out is listed in the data package
with the reason.
4. Building the table
4.1   Pitch columns are the calibration run attitudes, most negative first. The check run is not used to build
the table.
4.2   The first height is 0.00 in and the last is 30.00 in. Rows are at least 0.50 in apart. Heights need not
be evenly spaced. Volume increases with height in every column.
4.3   The fitting method and the choice of heights are left to the analyst. State both in the data package.

--- page 2 of 2 ---
Fourche Bend Aviation, Inc.  |  Little Rock, AR
ANP-0640 Rev C
Page 2
5. Table file
Plain text, comma separated, named FQT_AFT1_SNnnnn.csv. Records in this order:
Record
Fields
FQT
Tank, part number, serial number, calibration log number
UNITS
IN,USGAL
PITCH
Pitch attitudes in degrees, one decimal
ROWS
Number of height rows
(data rows)
Height to 0.01 in, then one volume per pitch column to 0.1 gal
CHK
Sum of every volume in the data rows, to 0.1. Heights are not included. The FQC rejects the file if
this does not agree.
6. Acceptance
All checks are made on the table as released, with rounded values and the interpolation in section 2.
Item
Check
Limit
6.1
Table minus measured volume, every calibration point used
± 0.60 gal
6.2
RMS of 6.1 for each run
0.30 gal
6.3
Table minus measured volume, every check run point
± 0.5 % of table volume at level,
30.00 in
6.4
Table volume at level, 30.00 in, against design volume on the tank
data sheet
± 1.0 %
6.5
Section 4.2 and section 5 rules
All met
7. Data package
One Excel workbook, filed with the stand log under the calibration log number. It holds:
a)   Summary: tank and log identification, result of each section 6 check, method used, points left out and
why.
b)   Reduced data: every logged point with mass, density, volume and height.
c)   Table: as released.
d)   Residuals: table minus measured at each point, with a plot against height for each run.
e)   Check run: table minus measured at each point.
Keep the arithmetic live in the workbook where practical so that Quality can follow a point from the log to
the residual.
Revision history
Rev
Date
Change
A
2022-03-14
First issue
B
2023-08-21
Check run added
C
2025-10-06
CHK record added to table file. Row limit raised from 14 to 16 with FQC software 4.2
```

## CAL-26-0417\_stand\_log.xlsx

[Open the file](inputs/CAL-26-0417_stand_log.xlsx) · Excel workbook, 21 KB

**Sheet: Header**

| FOURCHE BEND AVIATION, INC.  \|  FUEL TEST STAND 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Tank calibration log | CAL-26-0417 |   |   |   |   |
| Work order | WO 88213 |   |   |   |   |
| Tank | AFT-1 auxiliary fuel tank |   |   |   |   |
| Part number | 41-28-301-3 |   |   |   |   |
| Serial number | 0012 |   |   |   |   |
| Aircraft | Shipset 12 |   |   |   |   |
| Probe | P/N FP-3000-1, S/N 2296 (cert MC-26-1183) |   |   |   |   |
| Test fluid | Jet A, stand supply |   |   |   |   |
| Flow meter | Coriolis, S/N M-0447, cal due 2026-11-30 |   |   |   |   |
| Meter factor | 0.9978 |   |   |   |   |
| Fluid temperature | RTD in tank sump, °F |   |   |   |   |
| Attitude | Tilt table inclinometer, degrees, + is nose up |   |   |   |   |
| Roll | 0.0 all runs |   |   |   |   |
| Run | Nominal pitch, deg | Date | Start | Operator | Use |
| 1 | 0 | 2026-07-14 | 07:10 | B. Lane | Calibration |
| 2 | -2 | 2026-07-14 | 11:05 | B. Lane | Calibration |
| 3 | -4 | 2026-07-14 | 15:20 | A. Abebe | Calibration |
| 4 | 2 | 2026-07-15 | 07:25 | B. Lane | Calibration |
| 5 | 5 | 2026-07-15 | 12:40 | B. Lane / A. Abebe | Calibration |
| 6 | 3.5 | 2026-07-16 | 08:05 | B. Lane | Check run |
| Pt E = probe just lifts off its empty count (trickle fill). Pt F = probe just reaches its full count (trickle fill). |   |   |   |   |   |
| Tank drained, wiped and weighed before each run. Any fuel left in is logged as heel on the run sheet. |   |   |   |   |   |
| Readings taken after 60 s settle. Totalizer is indicated lb, no meter factor applied. |   |   |   |   |   |

**Sheet: Run 1**

| Run |   |   | 1 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | 0 |   |   |
| Inclinometer start / end |   |   | 0.01 / 0.02 |   |   |
| Date |   |   | 2026-07-14 |   |   |
| Operator |   |   | B. Lane |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.742 |   |   |
| Heel at start, lb |   |   | 0 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 07:13 | 44.8 | 75.5 | 1186 | Off empty |
| 1 | 07:17 | 80.7 | 75.7 | 1320 |   |
| 2 | 07:21 | 111.6 | 75.7 | 1412 |   |
| 3 | 07:25 | 146.7 | 76 | 1509 |   |
| 4 | 07:28 | 178.3 | 76.2 | 1595 |   |
| 5 | 07:31 | 212.7 | 76.4 | 1687 |   |
| 6 | 07:35 | 243.9 | 76.5 | 1777 |   |
| 7 | 07:39 | 281.6 | 76.7 | 1873 |   |
| 8 | 07:42 | 314.2 | 76.8 | 1956 |   |
| 9 | 07:45 | 344.6 | 76.8 | 2038 |   |
| 10 | 07:48 | 379.3 | 77.1 | 2128 |   |
| 11 | 07:52 | 412.6 | 77.1 | 2209 |   |
| 12 | 07:55 | 494.2 | 77.2 | 2421 |   |
| 13 | 07:58 | 576.1 | 77.2 | 2623 |   |
| 14 | 08:02 | 656.1 | 77.6 | 2819 |   |
| 15 | 08:06 | 733.6 | 77.6 | 3011 |   |
| 16 | 08:10 | 813.6 | 77.7 | 3208 |   |
| 17 | 08:14 | 895.9 | 77.8 | 3405 |   |
| 18 | 08:17 | 976.9 | 78 | 3593 |   |
| 19 | 08:20 | 1054.6 | 77.9 | 3780 |   |
| 20 | 08:24 | 1136.8 | 77.9 | 3971 |   |
| 21 | 08:28 | 1216.9 | 78.2 | 4186 |   |
| 22 | 08:31 | 1295.4 | 78.4 | 4429 |   |
| 23 | 08:35 | 1374.9 | 78.5 | 4663 |   |
| 24 | 08:39 | 1457.3 | 78.5 | 4910 |   |
| 25 | 08:42 | 1537.1 | 78.5 | 5147 |   |
| 26 | 08:45 | 1615.8 | 78.7 | 5381 |   |
| 27 | 08:49 | 1695 | 78.9 | 5607 |   |
| 28 | 08:52 | 1777.9 | 79 | 5828 |   |
| 29 | 08:55 | 1856.6 | 79.1 | 5999 |   |
| 30 | 08:58 | 1936.9 | 79.3 | 6173 |   |
| 31 | 09:02 | 2019.1 | 79.4 | 6354 |   |
| 32 | 09:06 | 2098.5 | 79.4 | 6527 |   |
| 33 | 09:10 | 2179 | 79.6 | 6705 |   |
| 34 | 09:14 | 2310.1 | 79.8 | 6992 |   |
| 35 | 09:18 | 2445.2 | 80 | 7289 |   |
| 36 | 09:21 | 2580.3 | 79.7 | 7585 |   |
| 37 | 09:24 | 2713.4 | 80 | 7874 |   |
| 38 | 09:27 | 2845 | 80.1 | 8160 |   |
| 39 | 09:30 | 2980.7 | 79.9 | 8459 |   |
| 40 | 09:33 | 3112 | 80.4 | 8741 |   |
| 41 | 09:36 | 3249.3 | 80.2 | 9046 |   |
| 42 | 09:40 | 3381.6 | 80.5 | 9330 |   |
| 43 | 09:44 | 3515.3 | 80.4 | 9617 |   |
| F | 09:48 | 3601.5 | 80.6 | 9808 | At full |

**Sheet: Run 2**

| Run |   |   | 2 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | -2 |   |   |
| Inclinometer start / end |   |   | -2.01 / -1.99 |   |   |
| Date |   |   | 2026-07-14 |   |   |
| Operator |   |   | B. Lane |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.742 |   |   |
| Heel at start, lb |   |   | 0 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 11:08 | 44.7 | 81.1 | 1186 | Off empty |
| 1 | 11:11 | 76.9 | 81.2 | 1278 |   |
| 2 | 11:15 | 110 | 81.7 | 1368 |   |
| 3 | 11:19 | 146.9 | 81.5 | 1469 |   |
| 4 | 11:22 | 178.5 | 81.9 | 1555 |   |
| 5 | 11:25 | 213.3 | 81.8 | 1650 |   |
| 6 | 11:28 | 245.2 | 82.1 | 1737 |   |
| 7 | 11:32 | 277.4 | 82 | 1822 |   |
| 8 | 11:35 | 309.9 | 82.3 | 1904 |   |
| 9 | 11:39 | 346 | 82.5 | 1999 |   |
| 10 | 11:43 | 377.3 | 82.4 | 2084 |   |
| 11 | 11:47 | 412 | 82.5 | 2172 |   |
| 12 | 11:50 | 493.7 | 82.5 | 2380 |   |
| 13 | 11:53 | 574.4 | 82.6 | 2584 |   |
| 14 | 11:57 | 650.6 | 82.6 | 2768 |   |
| 15 | 12:01 | 730.2 | 82.7 | 2966 |   |
| 16 | 12:05 | 814.6 | 83 | 3175 |   |
| 17 | 12:08 | 891.5 | 83.1 | 1969 | VOID. Probe connector loose, reseated. Repeated as 17R |
| 17R | 12:10 | 891.5 | 83.1 | 3360 |   |
| 18 | 12:15 | 970.4 | 83 | 3542 |   |
| 19 | 12:19 | 1051.9 | 83.2 | 3735 |   |
| 20 | 12:23 | 1134.6 | 83.4 | 3938 |   |
| 21 | 12:27 | 1213.4 | 83.2 | 4149 |   |
| 22 | 12:31 | 1292 | 83.3 | 4382 |   |
| 23 | 12:35 | 1374.9 | 83.4 | 4638 |   |
| 24 | 12:39 | 1451 | 83.7 | 4861 |   |
| 25 | 12:43 | 1535.1 | 83.4 | 5109 |   |
| 26 | 12:46 | 1612.6 | 83.5 | 5341 |   |
| 27 | 12:49 | 1691.7 | 83.7 | 5561 |   |
| 28 | 12:52 | 1774.4 | 83.9 | 5769 |   |
| 29 | 12:55 | 1851.1 | 83.8 | 5957 |   |
| 30 | 12:59 | 1931 | 83.9 | 6133 |   |
| 31 | 13:02 | 2015.1 | 84.1 | 6314 |   |
| 32 | 13:05 | 2094.5 | 84.3 | 6493 |   |
| 33 | 13:09 | 2174.4 | 84 | 6668 |   |
| 34 | 13:12 | 2306.2 | 84.2 | 6957 |   |
| 35 | 13:16 | 2441.5 | 84.5 | 7253 |   |
| 36 | 13:20 | 2571 | 84.4 | 7537 |   |
| 37 | 13:23 | 2704.5 | 84.2 | 7830 |   |
| 38 | 13:26 | 2840 | 84.6 | 8126 |   |
| 39 | 13:29 | 2975.1 | 84.5 | 8422 |   |
| 40 | 13:33 | 3104.2 | 84.6 | 8701 |   |
| 41 | 13:37 | 3241.5 | 84.8 | 9005 |   |
| 42 | 13:40 | 3374.9 | 84.8 | 9293 |   |
| 43 | 13:43 | 3507.5 | 85 | 9582 |   |
| F | 13:47 | 3611.4 | 84.9 | 9808 | At full |

**Sheet: Run 3**

| Run |   |   | 3 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | -4 |   |   |
| Inclinometer start / end |   |   | -4.02 / -4.01 |   |   |
| Date |   |   | 2026-07-14 |   |   |
| Operator |   |   | A. Abebe |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.742 |   |   |
| Heel at start, lb |   |   | 0 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 15:23 | 68.9 | 85.4 | 1186 | Off empty |
| 1 | 15:27 | 101 | 85.4 | 1296 |   |
| 2 | 15:30 | 136.9 | 85.3 | 1394 |   |
| 3 | 15:33 | 168.8 | 85.5 | 1483 |   |
| 4 | 15:37 | 203.9 | 85.4 | 1581 |   |
| 5 | 15:40 | 237 | 85.5 | 1666 |   |
| 6 | 15:44 | 269 | 85.4 | 1755 |   |
| 7 | 15:47 | 302.2 | 85.6 | 1843 |   |
| 8 | 15:51 | 333.8 | 85.6 | 1922 |   |
| 9 | 15:55 | 367.2 | 85.8 | 2014 |   |
| 10 | 15:59 | 400.9 | 85.6 | 2096 |   |
| 11 | 16:02 | 483.5 | 85.9 | 2315 |   |
| 12 | 16:05 | 561.5 | 86 | 2512 |   |
| 13 | 16:09 | 640.4 | 85.7 | 2709 |   |
| 14 | 16:12 | 722.1 | 85.8 | 2909 |   |
| 15 | 16:15 | 803.7 | 85.9 | 3102 |   |
| 16 | 16:19 | 881.5 | 86.1 | 3290 |   |
| 17 | 16:23 | 962.2 | 85.7 | 3486 |   |
| 18 | 16:27 | 1042 | 85.8 | 3683 |   |
| 19 | 16:30 | 1119.8 | 86.1 | 3889 |   |
| 20 | 16:33 | 1202.5 | 86.3 | 4105 |   |
| 21 | 16:36 | 1279.8 | 86.1 | 4319 |   |
| 22 | 16:40 | 1360 | 86.3 | 4551 |   |
| 23 | 16:43 | 1441.7 | 86.3 | 4798 |   |
| 24 | 16:46 | 1522.5 | 86.2 | 5036 |   |
| 25 | 16:49 | 1603.7 | 86.4 | 5238 | Counts hunting +/-40, wrote down middle of swing |
| 26 | 16:52 | 1681.6 | 86.2 | 5476 |   |
| 27 | 16:55 | 1759.8 | 86.2 | 5679 |   |
| 28 | 16:58 | 1840.5 | 86.3 | 5879 |   |
| 29 | 17:01 | 1923.7 | 86.1 | 6070 |   |
| 30 | 17:04 | 2003.1 | 86.4 | 6255 |   |
| 31 | 17:07 | 2079.3 | 86.6 | 6424 |   |
| 32 | 17:11 | 2162.1 | 86.4 | 6610 |   |
| 33 | 17:15 | 2293.3 | 86.3 | 6896 |   |
| 34 | 17:18 | 2425.6 | 86.7 | 7188 |   |
| 35 | 17:21 | 2562.9 | 86.5 | 7485 |   |
| 36 | 17:25 | 2692.5 | 86.6 | 7769 |   |
| 37 | 17:28 | 2826 | 86.7 | 8063 |   |
| 38 | 17:31 | 2960.2 | 86.6 | 8357 |   |
| 39 | 17:34 | 3093.7 | 86.6 | 8647 |   |
| 40 | 17:38 | 3229.1 | 86.5 | 8942 |   |
| 41 | 17:41 | 3358.6 | 86.9 | 9220 |   |
| 42 | 17:44 | 3493.5 | 86.7 | 9524 |   |
| F | 17:47 | 3599 | 86.9 | 9808 | At full |

**Sheet: Run 4**

| Run |   |   | 4 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | 2 |   |   |
| Inclinometer start / end |   |   | 2.00 / 2.01 |   |   |
| Date |   |   | 2026-07-15 |   |   |
| Operator |   |   | B. Lane |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.758 |   |   |
| Heel at start, lb |   |   | 6.2 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 07:29 | 59.7 | 76.1 | 1186 | Off empty |
| 1 | 07:33 | 93.4 | 76.3 | 1346 |   |
| 2 | 07:36 | 125.8 | 76.7 | 1472 |   |
| 3 | 07:40 | 157.8 | 77 | 1576 |   |
| 4 | 07:43 | 195.7 | 76.9 | 1690 |   |
| 5 | 07:46 | 229.1 | 76.9 | 1785 |   |
| 6 | 07:49 | 259.2 | 77.1 | 1864 |   |
| 7 | 07:53 | 292.7 | 77.5 | 1956 |   |
| 8 | 07:56 | 328 | 77.4 | 2043 |   |
| 9 | 08:00 | 360.1 | 77.7 | 2129 |   |
| 10 | 08:04 | 395.3 | 77.7 | 2224 |   |
| 11 | 08:08 | 428.4 | 77.9 | 2304 |   |
| 12 | 08:11 | 508.8 | 78 | 2501 |   |
| 13 | 08:15 | 590.4 | 78 | 2712 |   |
| 14 | 08:18 | 668.4 | 78.3 | 2905 |   |
| 15 | 08:22 | 752.7 | 78.6 | 3109 |   |
| 16 | 08:25 | 832.6 | 78.7 | 3298 |   |
| 17 | 08:29 | 912 | 78.8 | 3491 |   |
| 18 | 08:33 | 990.5 | 78.7 | 3674 |   |
| 19 | 08:36 | 1073.6 | 79 | 3875 |   |
| 20 | 08:39 | 1152.1 | 79.1 | 4066 |   |
| 21 | 08:42 | 1231.4 | 79 | 4283 |   |
| 22 | 08:46 | 1311.2 | 78.9 | 4525 |   |
| 23 | 08:49 | 1394.8 | 79.2 | 4773 |   |
| 24 | 08:53 | 1474.9 | 79.5 | 5012 |   |
| 25 | 08:57 | 1553.8 | 79.7 | 5249 |   |
| 26 | 09:01 | 1635.8 | 79.6 | 5486 |   |
| 27 | 09:05 | 1716 | 79.7 | 5703 |   |
| 28 | 09:08 | 1793.4 | 79.9 | 5897 |   |
| 29 | 09:12 | 1877.2 | 80 | 6086 |   |
| 30 | 09:16 | 1955.5 | 80.1 | 6258 |   |
| 31 | 09:20 | 2038.1 | 80.2 | 6443 |   |
| 32 | 09:23 | 2115.8 | 80.3 | 6612 |   |
| 33 | 09:27 | 2195.1 | 80.3 | 6784 |   |
| 34 | 09:30 | 2329.5 | 80.4 | 7082 |   |
| 35 | 09:34 | 2463.4 | 80.4 | 7371 |   |
| 36 | 09:37 | 2597.2 | 80.7 | 7665 |   |
| 37 | 09:40 | 2731.1 | 80.8 | 7957 |   |
| 38 | 09:44 | 2867.3 | 80.7 | 8252 |   |
| 39 | 09:47 | 3000.3 | 80.9 | 8544 |   |
| 40 | 09:50 | 3133.3 | 81.1 | 8828 |   |
| 41 | 09:53 | 3268.4 | 81.1 | 9121 |   |
| 42 | 09:57 | 3399.6 | 81.2 | 9404 |   |
| 43 | 10:00 | 3534.9 | 81.3 | 9700 |   |
| F | 10:04 | 3583.9 | 81.6 | 9808 | At full |

**Sheet: Run 5**

| Run |   |   | 5 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | 5 |   |   |
| Inclinometer start / end |   |   | 4.98 / 4.99 |   |   |
| Date |   |   | 2026-07-15 |   |   |
| Operator |   |   | B. Lane / A. Abebe |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.758 |   |   |
| Heel at start, lb |   |   | 0 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 12:43 | 99.9 | 82.7 | 1186 | Off empty |
| 1 | 12:47 | 132.1 | 83.1 | 1352 |   |
| 2 | 12:51 | 168.5 | 83.3 | 1512 |   |
| 3 | 12:54 | 200.5 | 83.5 | 1642 |   |
| 4 | 12:57 | 232.2 | 83.4 | 1759 |   |
| 5 | 13:01 | 268.7 | 83.5 | 1886 |   |
| 6 | 13:05 | 300.5 | 83.5 | 1981 |   |
| 7 | 13:08 | 336 | 84 | 2093 |   |
| 8 | 13:12 | 368.9 | 83.9 | 2185 |   |
| 9 | 13:16 | 401.5 | 84.2 | 2273 |   |
| 10 | 13:20 | 433 | 84.2 | 2355 |   |
| 11 | 13:23 | 515.1 | 84.3 | 2568 |   |
| 12 | 13:27 | 594.1 | 84.5 | 2763 |   |
| 13 | 13:30 | 676.1 | 84.5 | 2962 |   |
| 14 | 13:34 | 755.4 | 84.8 | 3161 |   |
| 15 | 13:37 | 835.8 | 84.9 | 3361 |   |
| 16 | 13:40 | 915.3 | 84.9 | 3549 |   |
| 17 | 13:44 | 996.7 | 84.9 | 3756 |   |
| 18 | 13:47 | 1076.7 | 85 | 3953 |   |
| 19 | 13:50 | 1154.1 | 85.3 | 4158 |   |
| 20 | 13:54 | 1235.1 | 85.3 | 4380 |   |
| 21 | 13:58 | 1314.1 | 85.3 | 4601 |   |
| 22 | 14:01 | 1397 | 85.5 | 4837 |   |
| 23 | 14:16 | 1474.2 | 85.6 | 5065 | Totalizer zeroed here at shift change after this reading. Pts 24 on count from 0. A. Abebe |
| 24 | 14:20 | 80.8 | 85.8 | 5298 |   |
| 25 | 14:24 | 161.3 | 85.9 | 5514 |   |
| 26 | 14:28 | 243.2 | 85.8 | 5730 |   |
| 27 | 14:32 | 321.6 | 86.2 | 5927 |   |
| 28 | 14:36 | 402.2 | 85.9 | 6121 |   |
| 29 | 14:39 | 484.6 | 86 | 6319 |   |
| 30 | 14:43 | 560.6 | 86.3 | 6490 |   |
| 31 | 14:46 | 641.8 | 86.2 | 6672 |   |
| 32 | 14:50 | 722 | 86.5 | 6850 |   |
| 33 | 14:54 | 856.3 | 86.4 | 7144 |   |
| 34 | 14:58 | 988.3 | 86.4 | 7435 |   |
| 35 | 15:02 | 1121.3 | 86.6 | 7724 |   |
| 36 | 15:05 | 1258.3 | 86.7 | 8020 |   |
| 37 | 15:09 | 1391.2 | 86.8 | 8315 |   |
| 38 | 15:12 | 1525.3 | 87 | 8606 |   |
| 39 | 15:16 | 1656.2 | 87 | 8895 |   |
| 40 | 15:19 | 1791.4 | 87.2 | 9184 |   |
| 41 | 15:22 | 1923.4 | 87.2 | 9474 |   |
| F | 15:26 | 2057.5 | 87.2 | 9808 | At full |

**Sheet: Run 6**

| Run |   |   | 6 |   |   |
|---|---|---|---|---|---|
| Nominal pitch, deg |   |   | 3.5 |   |   |
| Inclinometer start / end |   |   | 3.51 / 3.50 |   |   |
| Date |   |   | 2026-07-16 |   |   |
| Operator |   |   | B. Lane |   |   |
| Sample density at 60 °F, lb/gal |   |   | 6.758 |   |   |
| Heel at start, lb |   |   | 0 |   |   |
| Pt | Time | Totalizer, lb | Fluid temp, °F | Probe, counts | Remarks |
| E | 08:08 | 82.7 | 77.2 | 1186 | Off empty |
| 1 | 08:12 | 116.4 | 77.5 | 1353 |   |
| 2 | 08:16 | 267.3 | 77.7 | 1883 |   |
| 3 | 08:20 | 435.2 | 78 | 2337 |   |
| 4 | 08:23 | 655.6 | 78.4 | 2885 |   |
| 5 | 08:27 | 953.1 | 78.8 | 3603 |   |
| 6 | 08:30 | 1164.6 | 78.8 | 4134 |   |
| 7 | 08:33 | 1351.6 | 79 | 4656 |   |
| 8 | 08:37 | 1593.2 | 79.2 | 5372 |   |
| 9 | 08:41 | 1924.9 | 79.3 | 6203 |   |
| 10 | 08:44 | 2290 | 79.3 | 7009 |   |
| 11 | 08:47 | 2722 | 79.8 | 7948 |   |
| 12 | 08:50 | 3199.9 | 80 | 8989 |   |
| F | 08:54 | 3573.3 | 80.2 | 9808 | At full |

## FQT\_AFT1\_SN0011.csv

[Open the file](inputs/FQT_AFT1_SN0011.csv) · CSV table, 1 KB

| FQT | AFT-1 | 41-28-301-1 | 0011 | CAL-26-0362 |   |
|---|---|---|---|---|---|
| UNITS | IN | USGAL |   |   |   |
| PITCH | -4.0 | -2.0 | 0.0 | 2.0 | 5.0 |
| ROWS | 13 |   |   |   |   |
| 0.00 | 6.8 | 5.5 | 6.6 | 9.8 | 15.1 |
| 0.60 | 13.6 | 13.5 | 13.8 | 15.3 | 20.1 |
| 1.30 | 22.9 | 23.0 | 23.3 | 23.7 | 27.0 |
| 2.20 | 35.5 | 35.4 | 35.7 | 36.3 | 37.1 |
| 3.40 | 52.5 | 52.6 | 52.7 | 53.2 | 53.8 |
| 5.00 | 75.9 | 76.1 | 76.2 | 76.7 | 77.3 |
| 7.50 | 114.1 | 114.1 | 114.5 | 114.8 | 115.4 |
| 10.50 | 161.7 | 162.0 | 162.2 | 162.5 | 163.2 |
| 13.50 | 211.1 | 211.4 | 211.7 | 211.9 | 212.6 |
| 17.00 | 270.3 | 270.5 | 270.8 | 271.0 | 271.6 |
| 21.00 | 338.0 | 338.3 | 338.7 | 338.9 | 339.2 |
| 29.40 | 480.4 | 480.7 | 480.9 | 481.4 | 480.8 |
| 30.00 | 489.2 | 490.7 | 491.1 | 491.5 | 488.7 |
| CHK | 11412.9 |   |   |   |   |

## MC-26-1183\_probe\_2296.pdf

[Open the file](inputs/MC-26-1183_probe_2296.pdf) · PDF, 3 KB

```
Fourche Bend Aviation, Inc.  |  Little Rock, AR
MC-26-1183
Page 1
Probe Calibration Certificate
Certificate
MC-26-1183
Date
2026-06-24
Item
Capacitance fuel probe
Part number
FP-3000-1
Serial number
2296
Active length
30.00 in
Fluid
Jet A, 72.4 °F
Bench
Metrology Lab, column 3
Reference
Height gauge S/N HG-118, cal due
2027-02-12
Performed by
R. Lopez
Counts are the compensated output of the probe signal conditioner, mean of three passes (two rising,
one falling). Height is immersed length from the bottom of the active section.
Immersed height, in
Counts
Spread of three passes, counts
0.00
1186
1
3.00
2049
2
6.00
2913
2
9.00
3778
3
12.00
4645
2
15.00
5511
2
18.00
6376
3
21.00
7238
2
24.00
8098
3
27.00
8954
2
30.00
9808
2
Expanded uncertainty of height, k = 2: 0.01 in.
Conditioner S/N 5541 was calibrated with this probe and stays paired with it.
R. Lopez, Metrology Lab, 2026-06-24
```
