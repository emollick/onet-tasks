# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ST-214\_thermal\_results\_rev4.pdf

[Open the file](inputs/ST-214_thermal_results_rev4.pdf) · PDF, 3 KB

```
ST-214 Airborne thermal survey results rev 4
Page 1
ST-214 Airborne thermal survey: results for Steam Operations
Trimount Energy, Steam Operations. Owner: Laura Kennedy. Rev. 4, effective 1 October 2025.
1. Purpose
Steam Operations opens pavement on the strength of these results. This standard sets what the survey group
delivers so a crew can go straight to the right place and the planners can rank the work.
2. Imagery
2.1 Temperatures are kinetic surface temperature in degrees Celsius, not apparent or brightness temperature.
2.2 Grid: Massachusetts State Plane, Mainland Zone, NAD83(2011), US survey feet (EPSG 6492). Cell size 3 ft.
One file per flight line, 32-bit float, no-data value -9999.
2.3 Accuracy: ground position within 6 ft. Pavement temperature within 1.0 C.
3. Spot readings
3.1 Spot temperature is the mean of the 3 x 3 cells at the center of the hot spot. Average in radiance where it makes
a difference.
3.2 Background is the median of undisturbed pavement of the same material, 20 to 40 ft from the center. Leave out
vehicles, snow and anything else that is not pavement.
3.3 Rise is spot minus background from the same flight line.
4. Classes
Class
Rise above background
Response
A
10.0 C or more
Excavate within 5 working days
B
5.0 C to under 10.0 C
Excavate within 30 days
C
2.0 C to under 5.0 C
Add to spring program, recheck on foot
None
Under 2.0 C
No action
5. Dig list
5.1 One row per excavation: location in the grid above to the nearest foot, temperature, background, rise, class, and
the survey picks it came from.
5.2 A spot that should not be dug, or that cannot be given a temperature within the accuracy above, stays on the list
with the reason written beside it.
6. Revision history
Rev
Date
Change
2
Nov 2021
Classes rebased from apparent to kinetic temperature
3
Dec 2023
Cell size 3 ft, was 5 ft
4
Oct 2025
Section 5.2 added after the two dry holes in Block 3
```

## TLS8\_20260114\_L03.dat

[Open the file](inputs/TLS8_20260114_L03.dat) · DAT file, 1.7 MB

DAT file (1,721 KB).

## TLS8\_20260114\_L03.hdr

[Open the file](inputs/TLS8_20260114_L03.hdr) · HDR file, 1 KB

```
ENVI
description = {
  TLS-8 raw video, L03, SW Boston steam district block 7, 14 Jan 2026 UTC}
samples = 766
lines   = 1150
bands   = 1
header offset = 0
file type = ENVI Standard
data type = 12
interleave = bsq
sensor type = TLS-8
byte order = 1
wavelength units = Micrometers
band names = {LWIR 8-14 raw DN}
```

## TLS8\_20260114\_L04.dat

[Open the file](inputs/TLS8_20260114_L04.dat) · DAT file, 1.7 MB

DAT file (1,721 KB).

## TLS8\_20260114\_L04.hdr

[Open the file](inputs/TLS8_20260114_L04.hdr) · HDR file, 1 KB

```
ENVI
description = {
  TLS-8 raw video, L04, SW Boston steam district block 7, 14 Jan 2026 UTC}
samples = 766
lines   = 1150
bands   = 1
header offset = 0
file type = ENVI Standard
data type = 12
interleave = bsq
sensor type = TLS-8
byte order = 1
wavelength units = Micrometers
band names = {LWIR 8-14 raw DN}
```

## TLS8\_format\_cal\_AS-31.pdf

[Open the file](inputs/TLS8_format_cal_AS-31.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TLS-8 data format and calibration sheet AS-31 rev 6
Page 1
TLS-8 thermal line scanner: data format and calibration sheet
Trimount Energy, Airborne Survey. Sheet AS-31, rev. 6. Unit s/n 0417. Last bench calibration 17 June 2025.
1. Optics and scan
Item
Value
Detector
HgCdTe, single element, LWIR 8 to 14 micrometers
IFOV and sample step
2.00 mrad, constant angular step
Ground samples per record
750 (total field 85.9 degrees)
Mirror rate
60 records per second. The ground view takes 4 ms of each record
Roll stabilization
None
NEdT
0.1 C at 0 C scene
Aux bus
Black body 2 heater and its thermistor telemetry are on the aux breaker. Black body 1
cooler and thermistor, video and timing are on the main bus
2. Record layout
Raw video is unsigned 16-bit, 766 samples per record, one record per image row. The header gives the byte order.
Samples (from 1)
Content
1 to 8
Black body 1 (cold), full aperture
9 to 758
Ground video, port to starboard
759 to 766
Black body 2 (hot), full aperture
The boresight ray falls midway between ground samples 375 and 376. The scan index lists every record written,
with its UTC time at mid-scan and the two black body thermistor readings. The frame count comes from the mirror
encoder.
3. Radiometry
DN is linear in in-band radiance to better than 0.1 percent over the full range. Gain and offset move with detector
temperature and are not held fixed between records. Black body effective emissivity is above 0.998. Gain drift with
the dewar cold is under 0.5 percent over a flight.
In-band radiance is the integral over wavelength of relative response times Planck spectral radiance, in W m-2 sr-1.
The response is not normalized by its area.
Relative spectral response:
um
R
um
R
um
R
um
R
7.50
0.00
9.50
0.92
11.50
1.00
13.50
0.62
7.75
0.06
9.75
0.93
11.75
0.99
13.75
0.45
8.00
0.31
10.00
0.95
12.00
0.97
14.00
0.22
8.25
0.64
10.25
0.96
12.25
0.95
14.25
0.06
8.50
0.80
10.50
0.97
12.50
0.92
14.50
0.00
8.75
0.86
10.75
0.98
12.75
0.88
9.00
0.89
11.00
0.99
13.00
0.82
9.25
0.91
11.25
1.00
13.25
0.74
Check values for the integral (linear interpolation of the table):
Black body, C
-40
-20
-5
0
10
20
35
In-band radiance
13.21
20.76
27.97
30.68
36.58
43.13
54.20

--- page 2 of 2 ---
TLS-8 data format and calibration sheet AS-31 rev 6
Page 2
4. Mounting angles
Body axes: x forward, y starboard, z down. Right-handed rotations. Aircraft attitude is applied in the order heading,
pitch, roll (R = Rz Ry Rx, body to local level), and the mount boresight the same way inside it (scanner to body).
Positive scan angle is to starboard.
Boresight flight
Roll
Pitch
Heading
17 June 2025, Plum Island range
+0.11 deg
-0.34 deg
+0.42 deg
```

## flight\_log\_26-003.pdf

[Open the file](inputs/flight_log_26-003.pdf) · PDF, 4 KB

```
Flight log 26-003
Page 1
Flight log: Block 7 steam survey
Trimount Energy, Airborne Survey. Log 26-003. Times are UTC unless marked.
Date
Wed 14 January 2026 (takeoff 04:21 local)
Aircraft
Cessna 208B, N417TE, belly hatch
Pilot / operator
Victoria Vega / Omar Parker
Sensor
TLS-8 s/n 0417, GNSS/INS, 60 records/s
Planned height
1,500 ft above ground
Wind aloft
From about 310 at 14 kt at survey height, smooth to light chop
Ground
Overnight snow, stopped around 03:30Z. Main streets plowed and mostly dry. Side lots white
Lines
Line
Track
Start
End
Frames
Remark
L01
Cal loop over
harbor
09:31:05
09:33:20
8,100
Warm-up, not for processing
L02
040
09:47:40
09:48:02
n/a
Scrubbed, traffic call from tower
L03
040
09:58:12
09:58:32
1,164
Good. 1,150 written, recorder hiccup
L04
220
10:46:31
10:46:51
1,150
Good. Reflown after the hold
Running notes
Time
Note
08:40
Preflight. Dewar filled, BBs up to temperature. TLS-8 went back in the hatch Mon 12 Jan after the door seal job,
four bolts torqued, INS reseated on its own tray
09:21
Off BED
09:36
BB1 -5, BB2 +35, both steady
09:58
L03. Stars out, no cloud anywhere
10:03
Boston Approach holds us east of the harbor for an arrival push
10:30
Cloud sliding in from the west over the top of us, looks like 4 to 5 thousand
10:44
Cleared back in. Solid deck above. Nothing at our level or below
10:46
L04
10:49
Aux light on when I looked down. Reset aux breaker, light out
10:55
Heading home. Data drive pulled, checksum good
11:12
On at BED
Signed: O. Parker, 14 Jan 2026
```

## ground\_data\_block7.xlsx

[Open the file](inputs/ground_data_block7.xlsx) · Excel workbook, 8 KB

**Sheet: Panels**

| Block 7 thermal survey - ground panels and loggers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Danielle Fisher / field crew 2. GNSS RTK off MaCORS. Mass. State Plane Mainland, NAD83(2011), US survey feet. Heights US survey feet. |   |   |   |   |   |   |   |
| Panels 8 ft x 8 ft kitchen foil over plywood, set flat, weighted at corners. Shot at center when set, Tue 13 Jan (local). |   |   |   |   |   |   |   |
| Panel | Where | Northing | Easting | Ortho ht NAVD88 | Ellipsoid ht | Set (local) | At pickup, Wed 14 Jan 06:45-08:10 |
| G1 | Parking lane, 8 ft foil panel on ply | 2,947,656.80 | 773448 | 14.96 | -76.43 | 15:20 | OK |
| G2 | Parking lane | 2,946,824.33 | 774446 | 15.28 | -76.15 | 15:35 | OK, light frost |
| G3 | Parking lane by hydrant | 2,946,218.55 | 775220 | 15.21 | -76.22 | 15:50 | OK |
| G4 | Parking lane | 2,946,330.90 | 773231 | 14.93 | -76.51 | 16:05 | Off the PK nail, one corner folded. Plow has been down this side |
| G5 | Parking lane, odd side | 2,946,113.42 | 773959 | 15.08 | -76.34 | 16:20 | OK |
| G6 | Parking lane | 2,944,885.47 | 774457 | 14.97 | -76.44 | 16:35 | OK |
| G7 | Garage roof deck, upper level, open sky | 2,945,282.41 | 773596 | 58.47 | -32.94 | 16:55 | OK |
| G8 | Parking lane | 2,945,631.59 | 771733 | 14.93 | -76.47 | 17:15 | OK, dusting brushed off 03:30 |
| G9 | Parking lane, odd side | 2,944,778.11 | 772657 | 15.09 | -76.33 | 17:25 | OK |
| G10 | Parking lane | 2,944,146.40 | 773439 | 14.91 | -76.52 | 17:40 | OK |
| G11 | Parking lane, odd side | 2,946,501.83 | 772350 | 15.28 | -76.11 | 17:50 | OK |
| G12 | Parking lane, odd side | 2,944,890.31 | 774954 | 14.91 | -76.55 | 18:05 | OK |

**Sheet: Loggers**

| Logger | Site | Northing | Easting | Sensor and mounting | At pickup |
|---|---|---|---|---|---|
| TL-1 | Asphalt lot, no cars | 2,947,161.90 | 773549 | Surface thermocouple epoxied to pavement, center of lot | Dry pavement |
| TL-2 | Asphalt lot, closed for the winter | 2,944,799.70 | 774048 | Surface thermocouple epoxied to pavement, center of lot | Dry pavement |
| TL-3 | Channel, off the float | 2,945,155.30 | 775568 | Thermistor on a weighted line, 1 ft down | Open water, no ice |
| TL-4 | Bus layover lot | 2,945,529.70 | 772910 | Surface thermocouple epoxied to pavement, set 13:40 | Lot never got plowed, had to dig it out |
| TL-5 | Flat roof, bare standing-seam metal | 2,945,604.40 | 774559 | Surface thermocouple taped to pan | Roof clear, wind had it clean |

**Sheet: Logger data**

| Local time (EST), 14 Jan | TL-1 degC | TL-2 degC | TL-3 degC | TL-4 degC | TL-5 degC |
|---|---|---|---|---|---|
| 2026-01-14 04:00 | -3.2 | -2.7 | 3.7 | -0.6 | -6.4 |
| 2026-01-14 04:10 | -3.4 | -2.8 | 3.6 | -0.5 | -6.3 |
| 2026-01-14 04:20 | -3.2 | -2.9 | 3.6 | -0.5 | -6.2 |
| 2026-01-14 04:30 | -3.4 | -2.9 | 3.5 | -0.6 | -6.1 |
| 2026-01-14 04:40 | -3.5 | -3.1 | 3.5 | -0.6 | -6 |
| 2026-01-14 04:50 | -3.6 | -3.1 | 3.5 | -0.7 | -6 |
| 2026-01-14 05:00 | -3.6 | -3.2 | 3.4 | -0.7 | -5.8 |
| 2026-01-14 05:10 | -3.7 | -3.4 | 3.5 | -0.7 | -5.7 |
| 2026-01-14 05:20 | -3.7 | -3.4 | 3.5 | -0.6 | -5.6 |
| 2026-01-14 05:30 | -3.9 | -3.6 | 3.4 | -0.7 | -5.5 |
| 2026-01-14 05:40 | -3.9 | -3.6 | 3.4 | -0.7 | -5.4 |
| 2026-01-14 05:50 | -3.9 | -3.6 | 3.5 | -0.6 | -5.3 |
| 2026-01-14 06:00 | -3.9 | -3.7 | 3.3 | -0.6 | -5.2 |
| 2026-01-14 06:10 | -4.1 | -3.8 | 3.3 | -0.7 | -5 |
| 2026-01-14 06:20 | -4.1 | -3.9 | 3.4 | -0.7 | -4.9 |
| 2026-01-14 06:30 | -4.2 | -4 | 3.3 | -0.7 | -4.8 |

## met\_rt\_20260114.xlsx

[Open the file](inputs/met_rt_20260114.xlsx) · Excel workbook, 9 KB

**Sheet: KBOS obs**

- Raw METAR/SPECI, Logan, UTC
- KBOS 132354Z 02009KT 3SM -SN BKN018 OVC030 M01/M03 A2991 RMK AO2 SLP128 P0002 T10111033
- KBOS 140054Z 01010KT 2SM -SN OVC016 M01/M03 A2992 RMK AO2 SLP131 P0003 T10111028
- KBOS 140154Z 35011KT 2 1/2SM -SN OVC018 M02/M04 A2996 RMK AO2 SLP145 P0002 T10171039
- KBOS 140254Z 33012KT 6SM -SN BKN025 OVC040 M02/M06 A3001 RMK AO2 SLP162 P0000 T10221056
- KBOS 140354Z 32013KT 10SM FEW035 M03/M09 A3005 RMK AO2 SNE28 SLP175 T10281089
- KBOS 140654Z 32013KT 10SM CLR M04/M12 A3010 RMK AO2 SLP192 T10391117
- KBOS 140754Z 31012KT 10SM CLR M04/M12 A3011 RMK AO2 SLP196 T10421122
- KBOS 140854Z 31011KT 10SM CLR M04/M12 A3012 RMK AO2 SLP199 T10441122
- KBOS 140954Z 31011KT 10SM CLR M04/M12 A3012 RMK AO2 SLP200 T10441117
- KBOS 141026Z 30010KT 10SM BKN049 M04/M10 A3012 RMK AO2 T10441100
- KBOS 141041Z 30009KT 10SM OVC045 M04/M09 A3011 RMK AO2 T10441094
- KBOS 141054Z 29009KT 10SM OVC045 M04/M09 A3011 RMK AO2 SLP197 T10431089
- KBOS 141154Z 28008KT 10SM OVC041 M04/M08 A3009 RMK AO2 SLP190 T10391083

**Sheet: GNSS PW**

| UTC 14 Jan 2026 | Precipitable water, mm (MABO) |
|---|---|
| 09:00 | 4.2 |
| 09:15 | 4.2 |
| 09:30 | 4.3 |
| 09:45 | 4.3 |
| 10:00 | 4.5 |
| 10:15 | 5.2 |
| 10:30 | 6.5 |
| 10:45 | 7.5 |
| 11:00 | 7.9 |
| 11:15 | 8 |
| 11:30 | 8.1 |

**Sheet: RT path**

| Sensor ht above ground, ft | Total PW, mm | Transmittance, ground to sensor | Path radiance, W m-2 sr-1 |
|---|---|---|---|
| 1300 | 3 | 0.9533 | 1.327 |
| 1300 | 5 | 0.9388 | 1.739 |
| 1300 | 8 | 0.9174 | 2.345 |
| 1300 | 12 | 0.8897 | 3.132 |
| 1400 | 3 | 0.9499 | 1.422 |
| 1400 | 5 | 0.9344 | 1.862 |
| 1400 | 8 | 0.9116 | 2.51 |
| 1400 | 12 | 0.8821 | 3.349 |
| 1500 | 3 | 0.9466 | 1.517 |
| 1500 | 5 | 0.9301 | 1.985 |
| 1500 | 8 | 0.9058 | 2.673 |
| 1500 | 12 | 0.8745 | 3.563 |
| 1600 | 3 | 0.9433 | 1.611 |
| 1600 | 5 | 0.9258 | 2.107 |
| 1600 | 8 | 0.9001 | 2.835 |
| 1600 | 12 | 0.867 | 3.775 |
| 1700 | 3 | 0.94 | 1.704 |
| 1700 | 5 | 0.9215 | 2.229 |
| 1700 | 8 | 0.8945 | 2.996 |
| 1700 | 12 | 0.8597 | 3.984 |

**Sheet: RT sky**

| Sky | Cloud base, ft above ground | Total PW, mm | Downwelling sky radiance at surface, W m-2 sr-1 (hemispheric mean) |
|---|---|---|---|
| clear |   | 3 | 8.08 |
| clear |   | 5 | 9.4 |
| clear |   | 8 | 11.38 |
| clear |   | 12 | 14.02 |
| overcast | 3281 | 3 | 25.21 |
| overcast | 3281 | 5 | 25.35 |
| overcast | 3281 | 8 | 25.56 |
| overcast | 3281 | 12 | 25.84 |
| overcast | 4921 | 3 | 23.96 |
| overcast | 4921 | 5 | 24.1 |
| overcast | 4921 | 8 | 24.31 |
| overcast | 4921 | 12 | 24.59 |
| overcast | 8202 | 3 | 21.46 |
| overcast | 8202 | 5 | 21.6 |
| overcast | 8202 | 8 | 21.81 |
| overcast | 8202 | 12 | 22.09 |

**Sheet: Run notes**

- Run notes - J. Guzman, 15 Jan 2026
- Band model runs, TLS-8 response folded in. Radiances are in-band (integral of response x spectral radiance), same units as the scanner sheet.
- Surface air -4 C, winter profile with the overnight inversion, scaled to total precipitable water.
- RT path: vertical path, ground to sensor.
- RT sky: overcast means 8/8, cloud assumed black.
- No aerosol worth worrying about, visibility 10 mi plus.

## nav\_20260114\_post.csv

[Open the file](inputs/nav_20260114_post.csv) · CSV table, 130 KB

| # Post-processed GNSS/INS trajectory | tightly coupled | base MABO (MaCORS) | processed 15-Jan-2026 |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Datum NAD83(2011) epoch 2010.00. Height is ellipsoidal (GRS80) | meters |   |   |   |   |   |   |
| # Solution point: TLS-8 scan mirror center (lever arm applied). Scanner mount boresight NOT applied |   |   |   |   |   |   |   |
| # Time: GPS seconds of week | week 2401 |   |   |   |   |   |   |
| # roll: + right wing down \| pitch: + nose up \| heading: clockwise from true north | degrees |   |   |   |   |   |   |
| seg | gps\_sow | lat\_deg | lon\_deg | h\_ell\_m | roll\_deg | pitch\_deg | heading\_deg |
| L03 | 295098.000 | 42.322657459 | -71.076320818 | 435.917 | 2.0680 | 1.7650 | 32.2851 |
| L03 | 295098.050 | 42.322676346 | -71.076299246 | 435.828 | 2.1292 | 1.7192 | 32.2738 |
| L03 | 295098.100 | 42.322696250 | -71.076277706 | 435.747 | 2.2010 | 1.6699 | 32.2426 |
| L03 | 295098.150 | 42.322715601 | -71.076255944 | 435.703 | 2.2606 | 1.6244 | 32.2143 |
| L03 | 295098.200 | 42.322735037 | -71.076234462 | 435.606 | 2.3069 | 1.5801 | 32.1861 |
| L03 | 295098.250 | 42.322754491 | -71.076212602 | 435.525 | 2.3643 | 1.5427 | 32.1643 |
| L03 | 295098.300 | 42.322773731 | -71.076190658 | 435.440 | 2.4069 | 1.5087 | 32.1516 |
| L03 | 295098.350 | 42.322793078 | -71.076169143 | 435.378 | 2.4397 | 1.4683 | 32.1356 |
| L03 | 295098.400 | 42.322812281 | -71.076147574 | 435.321 | 2.4751 | 1.4227 | 32.1115 |
| L03 | 295098.450 | 42.322831496 | -71.076125466 | 435.232 | 2.4944 | 1.4063 | 32.0947 |
| L03 | 295098.500 | 42.322850823 | -71.076104013 | 435.146 | 2.5094 | 1.3743 | 32.0710 |
| L03 | 295098.550 | 42.322870438 | -71.076081912 | 435.080 | 2.5117 | 1.3549 | 32.0751 |
| L03 | 295098.600 | 42.322889538 | -71.076060483 | 434.942 | 2.5069 | 1.3461 | 32.0693 |
| L03 | 295098.650 | 42.322908851 | -71.076039090 | 434.898 | 2.4902 | 1.3374 | 32.0509 |
| L03 | 295098.700 | 42.322928131 | -71.076017071 | 434.861 | 2.4755 | 1.3462 | 32.0285 |
| L03 | 295098.750 | 42.322947469 | -71.075994781 | 434.791 | 2.4349 | 1.3457 | 32.0306 |
| L03 | 295098.800 | 42.322966369 | -71.075972883 | 434.696 | 2.3904 | 1.3650 | 32.0192 |
| L03 | 295098.850 | 42.322985813 | -71.075951193 | 434.565 | 2.3309 | 1.3984 | 32.0079 |
| L03 | 295098.900 | 42.323005017 | -71.075929631 | 434.526 | 2.2662 | 1.4282 | 31.9984 |
| L03 | 295098.950 | 42.323024110 | -71.075907391 | 434.481 | 2.1862 | 1.4613 | 32.0014 |
| L03 | 295099.000 | 42.323043447 | -71.075885497 | 434.389 | 2.0954 | 1.5113 | 31.9928 |
| L03 | 295099.050 | 42.323062743 | -71.075863448 | 434.323 | 1.9917 | 1.5602 | 31.9881 |
| L03 | 295099.100 | 42.323082101 | -71.075841818 | 434.244 | 1.8806 | 1.6253 | 31.9988 |
| L03 | 295099.150 | 42.323101045 | -71.075819845 | 434.159 | 1.7699 | 1.6905 | 31.9875 |
| L03 | 295099.200 | 42.323120433 | -71.075797576 | 434.075 | 1.6440 | 1.7595 | 31.9763 |
| L03 | 295099.250 | 42.323139450 | -71.075775910 | 434.036 | 1.5023 | 1.8277 | 31.9968 |
| L03 | 295099.300 | 42.323158670 | -71.075753795 | 433.946 | 1.3591 | 1.9127 | 32.0054 |
| L03 | 295099.350 | 42.323178065 | -71.075731977 | 433.856 | 1.2177 | 1.9950 | 32.0111 |
| L03 | 295099.400 | 42.323197036 | -71.075709921 | 433.829 | 1.0582 | 2.0783 | 32.0118 |
| L03 | 295099.450 | 42.323216283 | -71.075688101 | 433.777 | 0.9063 | 2.1587 | 32.0317 |
| L03 | 295099.500 | 42.323235563 | -71.075666272 | 433.681 | 0.7415 | 2.2375 | 32.0393 |
| L03 | 295099.550 | 42.323254460 | -71.075644217 | 433.617 | 0.5737 | 2.3227 | 32.0412 |
| L03 | 295099.600 | 42.323273524 | -71.075622240 | 433.561 | 0.4106 | 2.3989 | 32.0475 |
| L03 | 295099.650 | 42.323292775 | -71.075599988 | 433.450 | 0.2471 | 2.4830 | 32.0762 |
| L03 | 295099.700 | 42.323312181 | -71.075578194 | 433.398 | 0.0786 | 2.5545 | 32.0770 |
| L03 | 295099.750 | 42.323330905 | -71.075556272 | 433.347 | -0.0787 | 2.6255 | 32.0947 |
| L03 | 295099.800 | 42.323350154 | -71.075533899 | 433.286 | -0.2340 | 2.6933 | 32.1192 |
| L03 | 295099.850 | 42.323369081 | -71.075512195 | 433.237 | -0.3871 | 2.7520 | 32.1237 |
| L03 | 295099.900 | 42.323388045 | -71.075489761 | 433.192 | -0.5423 | 2.8057 | 32.1472 |
| L03 | 295099.950 | 42.323407142 | -71.075468158 | 433.075 | -0.6836 | 2.8564 | 32.1685 |
| L03 | 295100.000 | 42.323425960 | -71.075446141 | 433.050 | -0.8186 | 2.8981 | 32.1974 |
| L03 | 295100.050 | 42.323445483 | -71.075423780 | 433.011 | -0.9463 | 2.9246 | 32.2176 |
| L03 | 295100.100 | 42.323464241 | -71.075401719 | 432.885 | -1.0786 | 2.9699 | 32.2424 |
| L03 | 295100.150 | 42.323483193 | -71.075379872 | 432.857 | -1.1769 | 2.9898 | 32.2594 |
| L03 | 295100.200 | 42.323502587 | -71.075358108 | 432.782 | -1.2796 | 3.0000 | 32.2811 |
| L03 | 295100.250 | 42.323521372 | -71.075336117 | 432.788 | -1.3759 | 3.0084 | 32.3093 |
| L03 | 295100.300 | 42.323540829 | -71.075313841 | 432.705 | -1.4507 | 3.0208 | 32.3396 |
| L03 | 295100.350 | 42.323559501 | -71.075291533 | 432.684 | -1.5212 | 3.0196 | 32.3697 |
| L03 | 295100.400 | 42.323578504 | -71.075270106 | 432.555 | -1.5779 | 3.0201 | 32.3961 |
| L03 | 295100.450 | 42.323597589 | -71.075247979 | 432.547 | -1.6273 | 3.0130 | 32.4236 |
| L03 | 295100.500 | 42.323616788 | -71.075226031 | 432.532 | -1.6744 | 3.0018 | 32.4628 |
| L03 | 295100.550 | 42.323635596 | -71.075203762 | 432.435 | -1.6970 | 2.9930 | 32.4808 |
| L03 | 295100.600 | 42.323654480 | -71.075181723 | 432.408 | -1.7131 | 2.9725 | 32.5040 |
| L03 | 295100.650 | 42.323673693 | -71.075159517 | 432.382 | -1.7143 | 2.9551 | 32.5385 |

… (1,734 more rows in the original file)

## picks\_block7.xlsx

[Open the file](inputs/picks_block7.xlsx) · Excel workbook, 6 KB

**Sheet: Picks**

| Pick | Line | Row | Col | Note |
|---|---|---|---|---|
| P-01 | L03 | 154 | 263 | Faint, long-ish. Maybe nothing |
| P-02 | L03 | 288 | 498 | Good round one in the street |
| P-03 | L03 | 362 | 720 | Out near the edge |
| P-04 | L03 | 613 | 511 | Smallest and hottest thing on the line. Beside a parking lot |
| P-05 | L03 | 615 | 67 | Strong, way out on the left |
| P-06 | L03 | 690 | 186 | Soft |
| P-07 | L03 | 707 | 617 | Big one, street |
| P-08 | L03 | 850 | 672 | Square, sharp edges, reads dead cold. Steel covers over a vault. Crew says vapor comes up around them |
| P-09 | L03 | 895 | 159 | Near the curb line |
| P-10 | L04 | 174 | 458 | Square, hardly different from the street. Steel again |
| P-11 | L04 | 262 | 191 | On the concrete apron, not the asphalt |
| P-12 | L04 | 326 | 520 | Big one |
| P-13 | L04 | 476 | 620 | Tiny, very hot, at the edge of a lot |
| P-14 | L04 | 658 | 374 | One of a couple close together |
| P-15 | L04 | 800 | 63 | Far left edge of the line |
| P-16 | L04 | 819 | 626 | Round, street |
| P-17 | L04 | 918 | 123 | Strong, street |
| Picked by eye on the raw frames, 15 Jan, JC. Row and col count from 1 at the top left of the full 766-wide record, black body samples included. |   |   |   |   |
| Stretch was whatever the viewer gave me. |   |   |   |   |

## scan\_index\_20260114.csv

[Open the file](inputs/scan_index_20260114.csv) · CSV table, 96 KB

| line | record | frame | utc | bb1\_degC | bb2\_degC |
|---|---|---|---|---|---|
| L03 | 1 | 48211 | 09:58:12.40000 | -4.99 | 35.01 |
| L03 | 2 | 48212 | 09:58:12.41667 | -5.00 | 35.00 |
| L03 | 3 | 48213 | 09:58:12.43333 | -5.01 | 35.00 |
| L03 | 4 | 48214 | 09:58:12.45000 | -5.00 | 35.01 |
| L03 | 5 | 48215 | 09:58:12.46667 | -5.00 | 34.99 |
| L03 | 6 | 48216 | 09:58:12.48333 | -5.00 | 34.99 |
| L03 | 7 | 48217 | 09:58:12.50000 | -5.00 | 35.01 |
| L03 | 8 | 48218 | 09:58:12.51667 | -5.00 | 35.01 |
| L03 | 9 | 48219 | 09:58:12.53333 | -5.00 | 35.01 |
| L03 | 10 | 48220 | 09:58:12.55000 | -4.99 | 35.01 |
| L03 | 11 | 48221 | 09:58:12.56667 | -5.00 | 35.01 |
| L03 | 12 | 48222 | 09:58:12.58333 | -5.00 | 35.00 |
| L03 | 13 | 48223 | 09:58:12.60000 | -5.00 | 35.00 |
| L03 | 14 | 48224 | 09:58:12.61667 | -5.00 | 35.00 |
| L03 | 15 | 48225 | 09:58:12.63333 | -4.99 | 35.00 |
| L03 | 16 | 48226 | 09:58:12.65000 | -4.99 | 35.00 |
| L03 | 17 | 48227 | 09:58:12.66667 | -4.99 | 35.01 |
| L03 | 18 | 48228 | 09:58:12.68333 | -4.99 | 35.00 |
| L03 | 19 | 48229 | 09:58:12.70000 | -4.99 | 35.02 |
| L03 | 20 | 48230 | 09:58:12.71667 | -4.98 | 35.00 |
| L03 | 21 | 48231 | 09:58:12.73333 | -4.99 | 35.02 |
| L03 | 22 | 48232 | 09:58:12.75000 | -4.99 | 35.01 |
| L03 | 23 | 48233 | 09:58:12.76667 | -4.99 | 35.00 |
| L03 | 24 | 48234 | 09:58:12.78333 | -5.00 | 35.01 |
| L03 | 25 | 48235 | 09:58:12.80000 | -4.99 | 35.02 |
| L03 | 26 | 48236 | 09:58:12.81667 | -4.98 | 35.02 |
| L03 | 27 | 48237 | 09:58:12.83333 | -4.99 | 35.02 |
| L03 | 28 | 48238 | 09:58:12.85000 | -4.99 | 35.02 |
| L03 | 29 | 48239 | 09:58:12.86667 | -5.01 | 35.01 |
| L03 | 30 | 48240 | 09:58:12.88333 | -4.98 | 34.99 |
| L03 | 31 | 48241 | 09:58:12.90000 | -4.99 | 35.02 |
| L03 | 32 | 48242 | 09:58:12.91667 | -4.99 | 35.03 |
| L03 | 33 | 48243 | 09:58:12.93333 | -4.99 | 35.01 |
| L03 | 34 | 48244 | 09:58:12.95000 | -4.98 | 35.02 |
| L03 | 35 | 48245 | 09:58:12.96667 | -4.99 | 35.02 |
| L03 | 36 | 48246 | 09:58:12.98333 | -4.99 | 35.04 |
| L03 | 37 | 48247 | 09:58:13.00000 | -4.98 | 35.01 |
| L03 | 38 | 48248 | 09:58:13.01667 | -5.00 | 35.03 |
| L03 | 39 | 48249 | 09:58:13.03333 | -4.98 | 34.99 |
| L03 | 40 | 48250 | 09:58:13.05000 | -4.98 | 35.03 |
| L03 | 41 | 48251 | 09:58:13.06667 | -4.98 | 35.02 |
| L03 | 42 | 48252 | 09:58:13.08333 | -5.00 | 35.01 |
| L03 | 43 | 48253 | 09:58:13.10000 | -4.98 | 35.00 |
| L03 | 44 | 48254 | 09:58:13.11667 | -4.98 | 35.01 |
| L03 | 45 | 48255 | 09:58:13.13333 | -4.99 | 35.02 |
| L03 | 46 | 48256 | 09:58:13.15000 | -4.99 | 34.99 |
| L03 | 47 | 48257 | 09:58:13.16667 | -4.99 | 35.03 |
| L03 | 48 | 48258 | 09:58:13.18333 | -4.99 | 35.01 |
| L03 | 49 | 48259 | 09:58:13.20000 | -4.99 | 35.03 |
| L03 | 50 | 48260 | 09:58:13.21667 | -4.97 | 35.01 |
| L03 | 51 | 48261 | 09:58:13.23333 | -4.99 | 35.02 |
| L03 | 52 | 48262 | 09:58:13.25000 | -5.00 | 35.03 |
| L03 | 53 | 48263 | 09:58:13.26667 | -4.97 | 35.01 |
| L03 | 54 | 48264 | 09:58:13.28333 | -4.98 | 35.02 |
| L03 | 55 | 48265 | 09:58:13.30000 | -4.97 | 35.00 |
| L03 | 56 | 48266 | 09:58:13.31667 | -5.00 | 35.03 |
| L03 | 57 | 48267 | 09:58:13.33333 | -4.98 | 35.01 |
| L03 | 58 | 48268 | 09:58:13.35000 | -5.00 | 35.04 |
| L03 | 59 | 48269 | 09:58:13.36667 | -4.97 | 35.00 |

… (2,241 more rows in the original file)
