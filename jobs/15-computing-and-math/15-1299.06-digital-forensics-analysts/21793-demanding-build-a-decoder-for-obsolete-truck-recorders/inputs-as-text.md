# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LTS-07\_decoder\_output\_standard.docx

[Open the file](inputs/LTS-07_decoder_output_standard.docx) · Word document, 37 KB

#### LTS-07 Output of lab-written decoders

Digital Forensics Lab, Corporate Risk, Sandlake Foodservice Group. Rev C, February 2026. Owner: R. Choi

##### 1. Purpose

Case files, the claims database and outside experts read decoder output directly. This standard fixes the shape of it so that they can do so without asking us. It applies to vehicle recorder decoders written in the lab.

##### 2. Running a decoder

A decoder is one Python file. It runs on Python 3.10 or later with the standard library only, because examiner workstations are offline. It is run as:

python \<decoder\>.py \<image file\> \<output folder\>

It works out the firmware from the image. It does not ask questions.

##### 3. Files written

CSV, UTF-8, comma separated, one header row. \<asset\> is the asset number held in the image.

| File                      | One row for each                | Columns, in this order                                                                                                                    |
|---------------------------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| \<asset\>\_periodic.csv   | journal record                  | boot, seq, tick, offset, utc, local, speed_mph, rpm, accel_pct, brake_pct, brake_switch, abs, park_brake, coolant_f, odometer_mi, remarks |
| \<asset\>\_events.csv     | event sample                    | boot, event_id, trigger_code, trigger_name, sample, t_rel_s, utc, local, speed_mph, brake_pct, brake_switch, abs, remarks                 |
| \<asset\>\_fixes.csv      | time and position record        | boot, seq, tick, offset, utc, local, lat, lon, sats, remarks                                                                              |
| \<asset\>\_exceptions.csv | item in the journal not decoded | offset, seq, type, reason                                                                                                                 |

A decoder may add columns to the right of remarks.

##### 4. Conventions

- offset is the position of the first byte of the record in the image file, in hexadecimal.

- utc is ISO 8601 with milliseconds and a trailing Z. local is Orlando civil time, ISO 8601 with milliseconds and the UTC offset.

- Speed to 0.1 mph, percentages and odometer to one decimal, engine speed to whole rpm.

- t_rel_s is seconds from the trigger, negative before it.

- remarks holds anything a person relying on that row needs to know. Keep the wording consistent within a decoder and list it in the format document.

- Rows are in the order things happened.

##### 5. Revision

| Rev | Date     | Change                     |
|-----|----------|----------------------------|
| A   | May 2023 | First issue                |
| B   | Oct 2024 | Offsets added              |
| C   | Feb 2026 | Local time with UTC offset |

## SL-4471.bin

[Open the file](inputs/SL-4471.bin) · BIN file, 64 KB

BIN file (64 KB).

## SL-4471\_viewer\_export.csv

[Open the file](inputs/SL-4471_viewer_export.csv) · CSV table, 184 KB

| Marrowby FleetView 7.3 - Recorder Data Export |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle | SL-4471 | Recorder S/N | M210-03118 | Firmware | 3.6.2 |   |   |   |   |   |   |   |
| Exported | 06/18/2026 09:12 | User | ocrawford |   |   |   |   |   |   |   |   |   |
| Time zone | Eastern | Units | US |   |   |   |   |   |   |   |   |   |
| Date | Time | Speed (mph) | RPM | Throttle % | Brake | ABS | Park | Coolant F | Odometer (mi) | Lat | Lon | Event |
| 06/17/2026 | 04:10:19 | 24.0 | 1260 | 52 | Off | Off | Off | 185 | 412812.4 |   |   |   |
| 06/17/2026 | 04:10:23 | 30.4 | 1105 | 51 | Off | Off | Off | 185 | 412812.5 |   |   |   |
| 06/17/2026 | 04:10:27 | 36.4 | 1438 | 57 | Off | Off | Off | 186 | 412812.5 |   |   |   |
| 06/17/2026 | 04:10:31 | 42.1 | 1182 | 62 | Off | Off | Off | 185 | 412812.5 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:35 | 47.5 | 1434 | 59 | Off | Off | Off | 186 | 412812.6 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:39 | 52.1 | 1092 | 44 | Off | Off | Off | 185 | 412812.6 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:43 | 52.2 | 1093 | 41 | Off | Off | Off | 185 | 412812.7 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:47 | 51.9 | 1626 | 42 | Off | Off | Off | 186 | 412812.8 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:51 | 52.1 | 1077 | 43 | Off | Off | Off | 186 | 412812.8 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:55 | 51.6 | 1619 | 44 | Off | Off | Off | 185 | 412812.9 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:10:59 | 52.7 | 1096 | 41 | Off | Off | Off | 186 | 412812.9 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:03 | 52.0 | 1626 | 41 | Off | Off | Off | 186 | 412813.0 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:07 | 52.4 | 1091 | 42 | Off | Off | Off | 186 | 412813.1 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:11 | 51.7 | 1629 | 42 | Off | Off | Off | 185 | 412813.1 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:15 | 52.3 | 1095 | 40 | Off | Off | Off | 186 | 412813.2 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:19 | 52.5 | 1083 | 44 | Off | Off | Off | 185 | 412813.2 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:23 | 53.0 | 1109 | 43 | Off | Off | Off | 186 | 412813.3 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:27 | 52.1 | 1079 | 40 | Off | Off | Off | 185 | 412813.3 | 28.57312 | -81.54254 |   |
| 06/17/2026 | 04:11:31 | 52.8 | 1105 | 42 | Off | Off | Off | 186 | 412813.4 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:35 | 52.5 | 1088 | 41 | Off | Off | Off | 187 | 412813.5 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:39 | 52.5 | 1089 | 42 | Off | Off | Off | 186 | 412813.5 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:43 | 52.6 | 1101 | 41 | Off | Off | Off | 186 | 412813.6 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:47 | 51.5 | 1623 | 43 | Off | Off | Off | 186 | 412813.6 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:51 | 51.0 | 1592 | 43 | Off | Off | Off | 187 | 412813.7 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:55 | 51.5 | 1612 | 44 | Off | Off | Off | 187 | 412813.7 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:11:59 | 53.1 | 1112 | 42 | Off | Off | Off | 187 | 412813.8 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:03 | 45.2 | 1334 | 0 | On | Off | Off | 186 | 412813.9 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:07 | 36.2 | 1417 | 0 | On | Off | Off | 186 | 412813.9 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:11 | 27.1 | 1464 | 0 | On | Off | Off | 186 | 412813.9 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:15 | 18.1 | 1416 | 0 | On | Off | Off | 186 | 412814.0 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:19 | 9.1 | 1172 | 0 | On | Off | Off | 186 | 412814.0 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:23 | 0.1 | 658 | 0 | On | Off | Off | 186 | 412814.0 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:27 | 0.0 | 662 | 0 | On | Off | Off | 187 | 412814.0 | 28.56499 | -81.53241 |   |
| 06/17/2026 | 04:12:31 | 0.0 | 649 | 0 | On | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:35 | 0.0 | 660 | 0 | On | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:39 | 0.0 | 649 | 0 | On | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:43 | 0.0 | 650 | 0 | On | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:47 | 0.0 | 658 | 0 | On | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:51 | 0.0 | 652 | 0 | On | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:55 | 0.0 | 651 | 0 | On | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:12:59 | 0.0 | 654 | 0 | On | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:03 | 0.0 | 648 | 0 | On | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:07 | 0.0 | 647 | 0 | On | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:11 | 2.6 | 1257 | 39 | Off | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:15 | 7.8 | 1634 | 41 | Off | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:19 | 12.7 | 1518 | 45 | Off | Off | Off | 187 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:23 | 17.5 | 1361 | 46 | Off | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:27 | 22.0 | 1157 | 47 | Off | Off | Off | 186 | 412814.0 | 28.55948 | -81.54052 |   |
| 06/17/2026 | 04:13:31 | 26.4 | 1429 | 51 | Off | Off | Off | 187 | 412814.1 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:35 | 30.7 | 1114 | 56 | Off | Off | Off | 187 | 412814.1 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:39 | 34.7 | 1343 | 53 | Off | Off | Off | 187 | 412814.1 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:43 | 38.2 | 1547 | 39 | Off | Off | Off | 187 | 412814.2 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:47 | 38.8 | 1580 | 37 | Off | Off | Off | 186 | 412814.2 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:51 | 37.9 | 1532 | 36 | Off | Off | Off | 186 | 412814.3 | 28.55900 | -81.54136 |   |
| 06/17/2026 | 04:13:55 | 38.4 | 1551 | 36 | Off | Off | Off | 186 | 412814.3 | 28.55900 | -81.54136 |   |

… (2,361 more rows in the original file)

## SL-5208.bin

[Open the file](inputs/SL-5208.bin) · BIN file, 128 KB

BIN file (128 KB).

## SL-5208\_drive\_test\_2026-09-22.xlsx

[Open the file](inputs/SL-5208_drive_test_2026-09-22.xlsx) · Excel workbook, 6 KB

**Sheet: Run sheet**

| VR-210 drive test, tractor SL-5208, trailer empty |   |   |   |   |
|---|---|---|---|---|
| Date | Tue 9/22/2026 |   |   |   |
| Place | Taft yard, north perimeter road |   |   |   |
| Driver | S. Armstrong |   |   |   |
| Observer | I. Okafor |   |   |   |
| Clock | Lab tablet, NTP synced 10:05 and 11:30 (offset under 0.1 s both times). Times are Eastern, read by observer at the action. |   |   |   |
| Speed | Stalker handheld radar, tuning fork check 10:12 OK. Whole mph. |   |   |   |
| Run | Action | Clock time | Radar mph | Notes |
| 1 | Pull away from dock line | 10:24:14 |   |   |
| 1 | Steady pass, radar | 10:24:42 | 25 |   |
| 2 | Pull away from stop line | 10:25:33 |   |   |
| 2 | Steady pass, radar | 10:26:08 | 36 |   |
| 3 | Pull away from stop line | 10:27:02 |   |   |
| 3 | Steady pass, radar | 10:27:45 | 46 |   |
| 4 | Pull away from stop line | 10:28:43 |   |   |
| 4 | Driver button press, rolling | 10:29:20 | 30 | Button lamp lit |
| 5 | Pull away from stop line | 10:30:35 |   |   |
| 5 | Brake application, hard stop from 45 | 10:31:17 | 45 | Dry. ABS chatter felt |
| 6 | Pull away from stop line | 10:32:22 |   |   |
| 6 | Steady pass, radar | 10:33:21 | 40 |   |
| 6 | Driver button press, stationary | 10:34:32 |   | Trailer brakes set |
| 7 | Pull away from stop line | 10:35:13 |   |   |
| 7 | Brake application, hard stop from 50 | 10:36:01 | 50 | Dry. ABS chatter felt |
| Runs 1 to 7 complete 10:37. Unit pulled for imaging 13:20, bench supply. |   |   |   |   |

## SL-5208\_event5\_viewer\_report.pdf

[Open the file](inputs/SL-5208_event5_viewer_report.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
Marrowby FleetView 7.3   SL-5208   Event 5
Page 1
FleetView 7.3 - Event Report
Vehicle
SL-5208
Recorder S/N
M210-07742
Event
#5 Hard Brake
Firmware
4.1.0
Event time
09/22/2026 10:36:20 Eastern
Printed
09/23/2026 08:44 ocrawford
Sec
Time
Speed
Brake
ABS
Ped %
Sec
Time
Speed
Brake
ABS
Ped %
Sec
Time
Speed
Brake
ABS
Ped %
-10.000
10:36:10.03
50.1
Off
Off
0
-5.000
10:36:15.03
50.4
Off
Off
0
+0.000
10:36:20.03
46.9
On
Off
53
-9.875
10:36:10.15
50.0
Off
Off
0
-4.875
10:36:15.15
50.4
Off
Off
0
+0.125
10:36:20.15
45.7
On
On
53
-9.750
10:36:10.28
50.1
Off
Off
0
-4.750
10:36:15.28
50.5
Off
Off
0
+0.250
10:36:20.28
44.4
On
On
53
-9.625
10:36:10.40
50.1
Off
Off
0
-4.625
10:36:15.40
50.4
Off
Off
0
+0.375
10:36:20.40
43.1
On
On
53
-9.500
10:36:10.53
50.1
Off
Off
0
-4.500
10:36:15.53
50.5
Off
Off
0
+0.500
10:36:20.53
41.8
On
On
52
-9.375
10:36:10.65
50.1
Off
Off
0
-4.375
10:36:15.65
50.4
Off
Off
0
+0.625
10:36:20.65
40.6
On
On
53
-9.250
10:36:10.78
50.1
Off
Off
0
-4.250
10:36:15.78
50.4
Off
Off
0
+0.750
10:36:20.78
39.3
On
On
52
-9.125
10:36:10.90
50.0
Off
Off
0
-4.125
10:36:15.90
50.4
Off
Off
0
+0.875
10:36:20.90
38.0
On
On
53
-9.000
10:36:11.03
50.1
Off
Off
0
-4.000
10:36:16.03
50.5
Off
Off
0
+1.000
10:36:21.03
36.7
On
On
54
-8.875
10:36:11.15
50.1
Off
Off
0
-3.875
10:36:16.15
50.4
Off
Off
0
+1.125
10:36:21.15
35.5
On
On
54
-8.750
10:36:11.28
50.1
Off
Off
0
-3.750
10:36:16.28
50.3
Off
Off
0
+1.250
10:36:21.28
34.2
On
On
53
-8.625
10:36:11.40
50.1
Off
Off
0
-3.625
10:36:16.40
50.3
Off
Off
0
+1.375
10:36:21.40
32.9
On
On
53
-8.500
10:36:11.53
50.1
Off
Off
0
-3.500
10:36:16.53
50.2
Off
Off
0
+1.500
10:36:21.53
31.6
On
On
52
-8.375
10:36:11.65
50.0
Off
Off
0
-3.375
10:36:16.65
50.3
Off
Off
0
+1.625
10:36:21.65
30.4
On
On
52
-8.250
10:36:11.78
50.0
Off
Off
0
-3.250
10:36:16.78
50.3
Off
Off
0
+1.750
10:36:21.78
29.1
On
On
54
-8.125
10:36:11.90
50.1
Off
Off
0
-3.125
10:36:16.90
50.3
Off
Off
0
+1.875
10:36:21.90
27.8
On
On
53
-8.000
10:36:12.03
50.1
Off
Off
0
-3.000
10:36:17.03
50.3
Off
Off
0
+2.000
10:36:22.03
26.5
On
On
54
-7.875
10:36:12.15
50.1
Off
Off
0
-2.875
10:36:17.15
50.4
Off
Off
0
+2.125
10:36:22.15
25.3
On
On
52
-7.750
10:36:12.28
50.2
Off
Off
0
-2.750
10:36:17.28
50.3
Off
Off
0
+2.250
10:36:22.28
24.0
On
On
53
-7.625
10:36:12.40
50.1
Off
Off
0
-2.625
10:36:17.40
50.3
Off
Off
0
+2.375
10:36:22.40
22.7
On
On
53
-7.500
10:36:12.53
50.1
Off
Off
0
-2.500
10:36:17.53
50.3
Off
Off
0
+2.500
10:36:22.53
21.4
On
On
53
-7.375
10:36:12.65
50.2
Off
Off
0
-2.375
10:36:17.65
50.3
Off
Off
0
+2.625
10:36:22.65
20.2
On
On
53
-7.250
10:36:12.78
50.2
Off
Off
0
-2.250
10:36:17.78
50.3
Off
Off
0
+2.750
10:36:22.78
18.9
On
On
53
-7.125
10:36:12.90
50.2
Off
Off
0
-2.125
10:36:17.90
50.3
Off
Off
0
+2.875
10:36:22.90
17.6
On
On
54
-7.000
10:36:13.03
50.3
Off
Off
0
-2.000
10:36:18.03
50.4
Off
Off
0
+3.000
10:36:23.03
16.3
On
On
53
-6.875
10:36:13.15
50.3
Off
Off
0
-1.875
10:36:18.15
50.4
Off
Off
0
+3.125
10:36:23.15
15.1
On
On
53
-6.750
10:36:13.28
50.2
Off
Off
0
-1.750
10:36:18.28
50.5
Off
Off
0
+3.250
10:36:23.28
13.8
On
On
53
-6.625
10:36:13.40
50.3
Off
Off
0
-1.625
10:36:18.40
50.3
Off
Off
0
+3.375
10:36:23.40
12.5
On
On
53
-6.500
10:36:13.53
50.3
Off
Off
0
-1.500
10:36:18.53
50.3
Off
Off
0
+3.500
10:36:23.53
11.2
On
On
53
-6.375
10:36:13.65
50.3
Off
Off
0
-1.375
10:36:18.65
50.3
Off
Off
0
+3.625
10:36:23.65
10.0
On
On
53
-6.250
10:36:13.78
50.3
Off
Off
0
-1.250
10:36:18.78
50.3
Off
Off
0
+3.750
10:36:23.78
8.7
On
On
54
-6.125
10:36:13.90
50.3
Off
Off
0
-1.125
10:36:18.90
50.4
Off
Off
0
+3.875
10:36:23.90
7.4
On
On
52
-6.000
10:36:14.03
50.3
Off
Off
0
-1.000
10:36:19.03
50.5
Off
Off
0
+4.000
10:36:24.03
6.1
On
On
54
-5.875
10:36:14.15
50.4
Off
Off
0
-0.875
10:36:19.15
50.4
Off
Off
0
+4.125
10:36:24.15
4.9
On
On
53
-5.750
10:36:14.28
50.3
Off
Off
0
-0.750
10:36:19.28
50.4
Off
Off
0
+4.250
10:36:24.28
3.6
On
On
53
-5.625
10:36:14.40
50.4
Off
Off
0
-0.625
10:36:19.40
50.4
Off
Off
0
+4.375
10:36:24.40
2.3
On
Off
53

--- page 2 of 2 ---
Marrowby FleetView 7.3   SL-5208   Event 5
Page 2
Sec
Time
Speed
Brake
ABS
Ped %
Sec
Time
Speed
Brake
ABS
Ped %
Sec
Time
Speed
Brake
ABS
Ped %
-5.500
10:36:14.53
50.5
Off
Off
0
-0.500
10:36:19.53
50.4
On
Off
6
+4.500
10:36:24.53
1.0
On
Off
54
-5.375
10:36:14.65
50.4
Off
Off
0
-0.375
10:36:19.65
50.0
On
Off
20
+4.625
10:36:24.65
0.0
On
Off
54
-5.250
10:36:14.78
50.4
Off
Off
0
-0.250
10:36:19.78
49.2
On
Off
33
+4.750
10:36:24.78
0.0
On
Off
22
-5.125
10:36:14.90
50.5
Off
Off
0
-0.125
10:36:19.90
48.2
On
Off
47
+4.875
10:36:24.90
0.0
On
Off
22
```

## SL-5208\_viewer\_export.csv

[Open the file](inputs/SL-5208_viewer_export.csv) · CSV table, 373 KB

| Marrowby FleetView 7.3 - Recorder Data Export |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle | SL-5208 | Recorder S/N | M210-07742 | Firmware | 4.1.0 |   |   |   |   |   |   |   |   |
| Exported | 09/23/2026 08:41 | User | ocrawford |   |   |   |   |   |   |   |   |   |   |
| Time zone | Eastern | Units | US |   |   |   |   |   |   |   |   |   |   |
| Date | Time | Speed (mph) | RPM | Throttle % | Brake | Brake Ped % | ABS | Park | Coolant F | Odometer (mi) | Lat | Lon | Event |
| 09/22/2026 | 07:18:57 | 43.2 | 1233 | 40 | Off | 0 | Off | Off | 181 | 96123.9 |   |   |   |
| 09/22/2026 | 07:18:59 | 43.3 | 1237 | 38 | Off | 0 | Off | Off | 181 | 96124.0 |   |   |   |
| 09/22/2026 | 07:19:01 | 43.1 | 1225 | 0 | On | 7 | Off | Off | 181 | 96124.0 |   |   |   |
| 09/22/2026 | 07:19:03 | 38.1 | 1535 | 0 | On | 13 | Off | Off | 181 | 96124.0 |   |   |   |
| 09/22/2026 | 07:19:05 | 33.0 | 1250 | 0 | On | 14 | Off | Off | 181 | 96124.0 |   |   |   |
| 09/22/2026 | 07:19:07 | 27.9 | 1511 | 0 | On | 14 | Off | Off | 181 | 96124.0 |   |   |   |
| 09/22/2026 | 07:19:09 | 22.7 | 1193 | 0 | On | 14 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:11 | 17.6 | 1374 | 0 | On | 13 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:13 | 12.7 | 1522 | 30 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:15 | 12.9 | 1540 | 28 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:17 | 13.1 | 1560 | 27 | Off | 0 | Off | Off | 183 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:19 | 14.1 | 1081 | 43 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:21 | 17.3 | 1334 | 44 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:23 | 20.4 | 1583 | 50 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:25 | 23.4 | 1227 | 48 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:27 | 26.4 | 1418 | 49 | Off | 0 | Off | Off | 181 | 96124.1 |   |   |   |
| 09/22/2026 | 07:19:29 | 29.2 | 1593 | 52 | Off | 0 | Off | Off | 183 | 96124.2 |   |   |   |
| 09/22/2026 | 07:19:31 | 32.0 | 1198 | 53 | Off | 0 | Off | Off | 183 | 96124.2 |   |   |   |
| 09/22/2026 | 07:19:33 | 33.9 | 1299 | 35 | Off | 0 | Off | Off | 183 | 96124.2 |   |   |   |
| 09/22/2026 | 07:19:35 | 34.2 | 1317 | 37 | Off | 0 | Off | Off | 181 | 96124.2 |   |   |   |
| 09/22/2026 | 07:19:37 | 33.9 | 1304 | 36 | Off | 0 | Off | Off | 183 | 96124.2 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:39 | 34.1 | 1308 | 34 | Off | 0 | Off | Off | 183 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:41 | 33.7 | 1284 | 36 | Off | 0 | Off | Off | 181 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:43 | 34.0 | 1303 | 37 | Off | 0 | Off | Off | 183 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:45 | 33.9 | 1308 | 35 | Off | 0 | Off | Off | 183 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:47 | 34.1 | 1321 | 34 | Off | 0 | Off | Off | 183 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:49 | 33.9 | 1297 | 36 | Off | 0 | Off | Off | 183 | 96124.3 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:51 | 33.9 | 1307 | 36 | Off | 0 | Off | Off | 183 | 96124.4 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:53 | 33.7 | 1292 | 36 | Off | 0 | Off | Off | 183 | 96124.4 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:55 | 34.0 | 1300 | 38 | Off | 0 | Off | Off | 183 | 96124.4 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:57 | 34.0 | 1296 | 34 | Off | 0 | Off | Off | 183 | 96124.4 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:19:59 | 34.4 | 1323 | 37 | Off | 0 | Off | Off | 183 | 96124.4 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:01 | 34.3 | 1313 | 34 | Off | 0 | Off | Off | 183 | 96124.5 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:03 | 34.4 | 1335 | 35 | Off | 0 | Off | Off | 183 | 96124.5 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:05 | 34.5 | 1323 | 36 | Off | 0 | Off | Off | 183 | 96124.5 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:07 | 34.2 | 1314 | 38 | Off | 0 | Off | Off | 183 | 96124.5 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:09 | 34.1 | 1305 | 34 | Off | 0 | Off | Off | 183 | 96124.5 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:11 | 34.1 | 1302 | 36 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:13 | 34.1 | 1319 | 35 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:15 | 34.0 | 1311 | 36 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:17 | 33.6 | 1274 | 34 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:19 | 33.5 | 1266 | 34 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:21 | 33.3 | 1257 | 36 | Off | 0 | Off | Off | 183 | 96124.6 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:23 | 33.6 | 1276 | 36 | Off | 0 | Off | Off | 183 | 96124.7 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:25 | 33.9 | 1309 | 34 | Off | 0 | Off | Off | 183 | 96124.7 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:27 | 33.8 | 1295 | 36 | Off | 0 | Off | Off | 183 | 96124.7 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:29 | 33.9 | 1308 | 34 | Off | 0 | Off | Off | 183 | 96124.7 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:31 | 34.0 | 1312 | 37 | Off | 0 | Off | Off | 183 | 96124.7 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:33 | 34.3 | 1320 | 37 | Off | 0 | Off | Off | 183 | 96124.8 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:35 | 34.0 | 1298 | 0 | On | 8 | Off | Off | 183 | 96124.8 | 28.29128 | -81.33051 |   |
| 09/22/2026 | 07:20:37 | 29.2 | 1597 | 0 | On | 13 | Off | Off | 183 | 96124.8 | 28.28647 | -81.33580 |   |
| 09/22/2026 | 07:20:39 | 24.4 | 1292 | 0 | On | 12 | Off | Off | 183 | 96124.8 | 28.28647 | -81.33580 |   |
| 09/22/2026 | 07:20:41 | 19.6 | 1525 | 0 | On | 12 | Off | Off | 183 | 96124.8 | 28.28647 | -81.33580 |   |
| 09/22/2026 | 07:20:43 | 14.7 | 1136 | 0 | On | 13 | Off | Off | 183 | 96124.8 | 28.28647 | -81.33580 |   |
| 09/22/2026 | 07:20:45 | 9.9 | 1257 | 0 | On | 13 | Off | Off | 183 | 96124.8 | 28.28647 | -81.33580 |   |

… (4,783 more rows in the original file)

## SL-5316.bin

[Open the file](inputs/SL-5316.bin) · BIN file, 128 KB

BIN file (128 KB).

## VR-210\_install\_service\_guide\_extract.pdf

[Open the file](inputs/VR-210_install_service_guide_extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MI-210-ISG issue 9   (c) Marrowby Instruments Ltd 2025
Page 1
VR-210 Vehicle Data Recorder
Installation and Service Guide, extract
Marrowby Instruments Ltd. Document MI-210-ISG, issue 9, April 2025. For use by trained fleet technicians.
1. General
The VR-210 is a sealed recorder for medium and heavy commercial vehicles. It listens to the vehicle network, stores a continuous
journal of vehicle signals, and stores short high-rate captures when an event is triggered. Data is viewed with the hosted FleetView
application. The recorder does not transmit on the vehicle network at any time.
2. Specification
Item
Value
Supply
9 to 32 V DC, reverse protected, 180 mA typical
Supply hold-up
Up to 60 s after loss of vehicle supply
Journal memory
64 KB (hardware A, firmware 3.x), 128 KB (hardware B, firmware 4.x)
Journal policy
Continuous. When memory is full the oldest 4 KB sector is erased and reused
Journal interval
4 s (3.x), 2 s (4.x)
Event capture
10 s before trigger and 5 s after trigger
Time source
Satellite receiver. No battery-backed clock is fitted
Operating temperature
-30 to +70 C
Enclosure
IP54, glass-filled nylon, 118 x 76 x 31 mm
Connectors
6-way supply, 9-way Deutsch vehicle network tee, SMA antenna, service port
3. Mounting and supply
•
Mount behind the dash panel on the bulkhead side. Keep 150 mm from the heater core.
•
Connect pin 1 to ignition-switched supply through the 3 A fuse supplied. Connect pin 6 to chassis ground at the common stud,
not to a panel screw.
•
The recorder starts a new session each time supply is applied. Allow up to two minutes outdoors for the first position fix.
•
Fit the antenna with a clear view of the sky. Roof-mounted refrigeration units and covered docks will interrupt reception.
4. Vehicle network connection
Connect with the 9-way tee at the diagnostic connector. The network is SAE J1939 at 250 or 500 kbit/s, detected automatically.
The recorder listens for the parameter groups below. A signal that is not broadcast by the vehicle is not recorded as a fault by the
recorder.
PGN
Name
Used for
61441
Electronic Brake Controller 1
Brake pedal position, ABS active
61443
Electronic Engine Controller 2
Accelerator pedal position
61444
Electronic Engine Controller 1
Engine speed
65217
High Resolution Vehicle Distance
Odometer (4.x)
65248
Vehicle Distance
Odometer (3.x)
65262
Engine Temperature 1
Coolant temperature
65265
Cruise Control / Vehicle Speed
Wheel-based speed, brake switch, parking brake switch
5. Event triggers
Events are triggered by the conditions below. Thresholds are set from FleetView for each vehicle group.
•
Impact (internal accelerometer)
•
Hard braking
•
Over-speed
•
Driver button

--- page 2 of 2 ---
MI-210-ISG issue 9   (c) Marrowby Instruments Ltd 2025
Page 2
•
Loss of supply
•
Roll angle
If a second trigger occurs during a capture, the first capture is completed and the second trigger is not stored.
6. Status lamp
Lamp
Meaning
Green steady
Recording, position fix held
Green slow flash
Recording, no position fix
Amber
Vehicle network silent for more than 10 s
Red
Journal memory fault. Replace the recorder
7. Service port
The service port is a 3.3 V serial connection, 115200 baud, 8N1. The technician menu is enabled by holding the driver button while
supply is applied. Journal recording is suspended, and no session is started, while the technician menu is active. Menu option 4
sends a copy of the journal memory to the connected computer.
8. Firmware history
Version
Date
Change
3.4
Nov 2019
Coolant temperature added to journal.
3.6
Aug 2020
Correction to odometer after supply loss. Last release for hardware A.
4.0
May 2023
First release for hardware B. Signals are stored as received from the vehicle network. Brake
pedal position added. Journal format revised to make full use of memory. Event data stored in
compact form.
4.1
Dec 2023
Improved start-up on 500 kbit/s networks.
4.2
Jan 2025
Event capture resolution improved. Event memory use reduced on vehicles with long idle
periods. FleetView 7.2 or later required.
9. Return and disposal
Return failed recorders to the address on the warranty card with form MI-RMA-2. Do not open the enclosure. Recorders contain no
user-serviceable parts. Dispose of through an electronics recycler.
```

## VR-210\_working\_notes\_OCrawford.docx

[Open the file](inputs/VR-210_working_notes_OCrawford.docx) · Word document, 38 KB

#### VR-210 working notes

O. Crawford. Started June 2026, last touched 9/29. DF26-0388. These are notes, not a finished document.

##### 3.x units (SL-4471)

Solved as far as I am concerned. First 4 KB is a configuration block in plain text. After that 4 KB sectors, each starting VRJ3 and a 32-bit number that goes up by one per sector. Sectors are not in order in the file because the memory wraps. Sort on that number. Everything little-endian. Records do not cross a sector, the tail is FF.

| Offset | Size | Field                                                      |
|--------|------|------------------------------------------------------------|
| 0      | 1    | A5                                                         |
| 1      | 1    | type                                                       |
| 2      | 2    | sequence                                                   |
| 4      | 4    | tick, ms since power-up                                    |
| 8      | 1    | payload length                                             |
| 9      | n    | payload                                                    |
| 9+n    | 2    | CRC-16, poly 1021, start FFFF, over type to end of payload |

| Type | What it is                                                                           |
|------|--------------------------------------------------------------------------------------|
| 01   | power-up. Counter (16-bit), a byte I take to be reset cause, firmware major, minor   |
| 02   | time and position. GPS week, ms of week, 1 byte, 1 byte sats, lat, lon (both x 1e-7) |
| 10   | journal record                                                                       |
| 20   | event start. Event number, trigger code, trigger tick, samples before, samples total |
| 21   | event samples, 20 to a block, 4 per second                                           |

Type 10 payload on 3.x: speed 16-bit x 0.1 mph, rpm 16-bit x 0.25, throttle 1 byte, flags 1 byte (bit 0 brake, bit 1 ABS, bit 2 park), coolant F 1 byte, odometer 32-bit x 0.1 mi, last byte not identified.

007707 A5 10 F8 BE 00 6F 2C 00 0C 4E 01 BC 13 24 00 BD F9 FD 3E 00 8B B1 48  
007C1B A5 02 30 BF 74 9D 2F 00 10 77 01 18 94 4F 11 01 0C 9A 33 07 11 9B 59 5B CF 6A EE

Date from the GPS week comes out in 1987. Add 1024 to the week twice and it lands on the right date. With that, my times match the FleetView export to the second on every row I checked, so the time side is done.

Two records on SL-4471 fail the CRC. FleetView leaves them out of the export and says nothing.

##### 4.x units (SL-5208)

Sectors start VRJ4 with a 16-byte header. Same record header as 3.x from what I can see. Type 10 payload is 13 bytes.

00F7FD A5 10 60 55 00 78 2B 00 0D 58 3D 41 30 60 00 C0 7F 72 28 D8 01 8B A2 92  
0176FE A5 10 A0 5A 00 20 54 00 0D 00 00 4E 14 00 37 C1 7F 1A 3F D8 01 8C 87 12  
01FF78 A5 10 39 60 00 00 00 00 0D FF FF FF FF FF FF FF FF FF FF FF FF 7D 9D BC  
00DC8F A5 02 3E 54 00 B2 22 00 10 85 01 F5 38 CD 0C 01 0B EB AF D4 10 C7 7B 7F CF AD 28

| Byte | Guess                                                                       | How sure            |
|------|-----------------------------------------------------------------------------|---------------------|
| 0-1  | speed. x 0.00243 gives mph                                                  | good against export |
| 2-3  | rpm / 8                                                                     | good                |
| 4    | throttle x 0.4                                                              | good                |
| 5    | brake pedal x 0.4                                                           | good                |
| 6    | status. C0 most of the time, C1 when export says Brake On, so bit 0 = brake | good                |
| 7    | coolant, C + 40                                                             | good                |
| 8-11 | odometer, 5 m steps                                                         | good                |
| 12   | no idea. Sits around 138 to 140 when driving, lower at power-up             | none                |

- CRC does not check on 4.x with the 3.x settings. Perhaps they dropped it. I have skipped the check for now.

- At power-up everything reads FF and speed comes out as 159.3 mph. FleetView shows 0.0 for these rows so I set them to 0 to match.

- I lose about one record per sector at the sector boundary. Small loss. Come back to it.

- Tick is ms as on 3.x. Times drift off the export by up to a second or so between type 02 records and then come back. Probably rounding in FleetView.

- Events: 20 looks the same as 3.x. Samples are in 21 and 22. 21 starts with a speed I recognize, then it stops making sense. 22 I have not solved. Not a fixed number of bytes per sample.

- Trigger codes seen so far: 1, 2, 4.

- No 4.2 unit looked at.

vr210_parse.py is what I was using. It is fine for 3.x journal records.

## acquisition\_log.xlsx

[Open the file](inputs/acquisition_log.xlsx) · Excel workbook, 6 KB

**Sheet: VR-210 images**

| Item | Asset | Recorder S/N | Firmware | Acquired | By | Method | File | Bytes | SHA-256 | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| DF26-0388-01 | SL-4471 | M210-03118 | 3.6.2 | 06/18/2026 08:20 | O. Crawford | Service port, menu option 4, bench supply | SL-4471.bin | 65536 | 30c771f391dfd3cd12440f4dedc070bd19907ffdb315f8f4498f5167aecbb10d | Reference unit. Routine pull, tractor in service. FleetView export taken same day. |
| DF26-0388-02 | SL-5208 | M210-07742 | 4.1.0 | 09/22/2026 14:10 | O. Crawford | Service port, menu option 4, bench supply | SL-5208.bin | 131072 | eafbed78956ec88f56a391a043da0ba2bd7c95032e3600518022bdd70c2c5ce5 | Reference unit. Pulled after drive test. FleetView export and event report taken 9/23, before the hosted service closed 9/30. |
| DF26-0611-01 | SL-5316 | M210-08290 | 4.2.1 | 11/17/2026 10:35 | J. Castillo | Service port, menu option 4, bench supply | SL-5316.bin | 131072 | 7ffbb0646b54608b9744dc65fac64d56af99749b6b10cb3fa4ad77e82b711ad6 | Claim C-26-11874, collision Tue 11/10/2026, Landstreet Rd, Orlando. 911 call logged 05:48:31 by county CAD. Tractor towed to Taft Recovery yard 11/10. Battery box damaged. Yard says it was started once on a jump pack before we collected the recorder 11/16, date not written down. No FleetView data … |

## vr210\_parse.py

[Open the file](inputs/vr210_parse.py) · Python code, 2 KB

```
# VR-210 journal parser - O. Crawford - 3.x works, 4.x in progress
# usage: python vr210_parse.py image.bin > out.csv
import struct, sys
from datetime import datetime, timedelta

EPOCH = datetime(1980, 1, 6)
SECTOR = 4096

def crc16(data):
    c = 0xFFFF
    for b in data:
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return c

img = open(sys.argv[1], "rb").read()
secs = []
for off in range(SECTOR, len(img), SECTOR):
    s = img[off:off + SECTOR]
    if s[:3] == b"VRJ":
        secs.append((struct.unpack_from("<I", s, 4)[0], off, s))
secs.sort()

base = None     # (tick, datetime)
print("offset,seq,tick,local,speed,rpm,throttle,brake,coolant,odo")
for gen, off, s in secs:
    v4 = s[3:4] == b"4"
    p = 16 if v4 else 8
    while p < SECTOR - 11:
        if s[p] != 0xA5:
            p += 1
            continue
        t, seq, tick, n = struct.unpack_from("<BHIB", s, p + 1)
        pay = s[p + 9:p + 9 + n]
        if len(pay) < n:
            break
        if not v4:
            want = struct.unpack_from("<H", s, p + 9 + n)[0]
            if crc16(s[p + 1:p + 9 + n]) != want:
                p += 1
                continue
        if t == 0x02:
            wk, ms = struct.unpack_from("<HI", pay)
            base = (tick, EPOCH + timedelta(weeks=wk + 2048, milliseconds=ms))
        if t == 0x10 and base:
            when = base[1] + timedelta(milliseconds=tick - base[0]) - timedelta(hours=4)
            if v4:
                sp, rpm, th, bp, st, ct, odo, x = struct.unpack("<HHBBBBIB", pay)
                sp = 0 if sp == 0xFFFF else sp * 0.00243
                rpm, th, brk, ct, odo = rpm / 8, th * 0.4, st & 1, (ct - 40) * 1.8 + 32, odo * 5 / 1609.344
            else:
                sp, rpm, th, st, ct, odo, x = struct.unpack("<HHBBBIB", pay)
                sp = 0 if sp == 0xFFFF else sp / 10
                rpm, brk, odo = rpm / 4, st & 1, odo / 10
            print("%06X,%d,%d,%s,%.1f,%.0f,%.0f,%d,%.0f,%.1f" % (off + p, seq, tick, when.strftime("%m/%d/%Y %H:%M:%S"), sp, rpm, th, brk, ct, odo))
        p += 11 + n
```
