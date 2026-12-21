# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L4-2217\_revD\_web\_path.dxf

[Open the file](inputs/L4-2217_revD_web_path.dxf) · CAD drawing (DXF), 69 KB

```
Drawing with 102 objects on the layers 0, Defpoints, ROLLS, WEB, STRUCTURE, AREA_CLASS, DIM, TEXT, CENTRE, BORDER
Text in the drawing:
R13 dia 150
R14 dia 150 chrome
N1 upper, driven, dia 200
N1 lower dia 200
R17 dia 150
R18 dia 150
NIP GUARD
to winder
DRYER ZONE 6
web exit slot
EXHAUST DUCT (fixed, carries solvent air)
THREADING TRAY, top 430 below web
WALKWAY
floor datum is 700 below this line
CLASS I DIV 2
ORDINARY
S2
S3
S1 (on R14)
web direction  ------>
60 deg wrap
VIEW A - MACHINE DIRECTION, FROM OPERATOR SIDE
DUCT
TRAY
inside frames
coated width
PET width
DRIVE SIDE
OPERATOR SIDE
VIEW B - ACROSS WEB AT S2, LOOKING DOWNSTREAM
NOTES
1  All dimensions mm. Surveyed 11 June 2026, tolerance +/-2.
2  Web runs resist side up from dryer to N1. PE cover film
   goes on at N1. PET side rides on R13 and R14.
3  Resist is tacky until N1. Nothing may touch the top side.
4  R13, R14, R17, R18 are free-running idlers, live shafts.
   R14 operator-side stub dia 20 x 45 is free.
5  N1 upper is driven. Existing encoder is on its shaft.
6  Keep fitted parts 15 clear of any roll and 25 clear
   of the duct.
7  Area boundary is 1000 from dryer exit slot,
   floor to duct, full width (L4-HAC-003).
8  Duct, tray, side frames and nip guard stay where they are.
HONEOYE IMAGING FILMS, INC.   ROCHESTER NY
LINE 4 WEB PATH, DRYER EXIT TO WINDER
DWG L4-2217   REV D   12 JUNE 2026
DRAWN G. ESTRADA    CHK M. PERKINS
MODEL SPACE 1:1, mm       PRINT NOT TO SCALE
```

## L4-2217\_revD\_web\_path.pdf

[Open the file](inputs/L4-2217_revD_web_path.pdf) · PDF, 295 KB

1 drawn or scanned page (295 KB).

## L4-AOI-REQ\_revC.docx

[Open the file](inputs/L4-AOI-REQ_revC.docx) · Word document, 38 KB

#### Line 4 web inspection station: requirements

Owner: Jerry Freeman, Quality. Capital: Joseph Myers, Purchasing. Project: FY26-L4-031.

##### 1 Purpose

Line 4 coats dry-film photoresist on PET. Two customers returned rolls in the spring for gels that printed as opens. The station has to find and map those defects on the running web, so that Slitting can cut round them and no marked defect goes out in a sold roll. There is one station, and it stays on the line for every product Line 4 is planned to run.

##### 2 Defects

| **Class** | **Description**                             | **Must be found from**                    |
|-----------|---------------------------------------------|-------------------------------------------|
| A         | Gel or fisheye. Clear, acts as a small lens | 40 µm core                                |
| B         | Particle. Dirt, carbon, skin                | 40 µm                                     |
| C         | Coating streak along the web                | 0.5 mm wide, 1.5 % local thickness change |

##### 3 Requirements

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                            |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-01    | Find classes A, B and C.                                                                                                                                                                                                                                                                                   |
| R-02    | Inspect the full coated width, 1,520 mm.                                                                                                                                                                                                                                                                   |
| R-03    | At least three pixels across 40 µm on the web, both directions.                                                                                                                                                                                                                                            |
| R-04    | System MTF of at least 0.30 at 25 line pairs per mm measured at the web, in both directions, at every point of the field, at every position the running web takes up. Everything that blurs the image counts.                                                                                              |
| R-05    | Contrast-to-noise of at least 6 for a 40 µm class A or B defect on a single pixel. Contrast is bench contrast multiplied by the system MTF of R-04. Noise is shot noise, read noise and residual PRNU, at the pixel in the field with the least light. Class C: at least 6 after averaging 32 x 32 pixels. |
| R-06    | Station light must not expose the resist. Limits are in the Resist Chemistry data sheet. This covers the web whenever it is in the station.                                                                                                                                                                |
| R-07    | Inspect at all production speeds, 60 to 150 m/min. Material made below 60 m/min is scrapped.                                                                                                                                                                                                               |
| R-08    | Depth of field of at least ±0.75 mm, as Line 2 station (L2-AOI-REQ, 120 µm defects).                                                                                                                                                                                                                       |
| R-09    | Neighbouring cameras overlap by at least 2 mm on the web.                                                                                                                                                                                                                                                  |
| R-10    | Signal no higher than 80 % of full well. Lights no higher than 70 % of rated level when commissioned, to allow for ageing.                                                                                                                                                                                 |
| R-11    | 10-bit image data preferred.                                                                                                                                                                                                                                                                               |
| R-12    | Products change over several times a day. Light level may change by recipe. Nothing in the optics may be touched.                                                                                                                                                                                          |
| R-13    | Fits the line as drawn in L4-2217. Nothing in the classified area.                                                                                                                                                                                                                                         |
| R-14    | Station hardware and installation within \$335,000, including 5 % contingency on the total and one spare camera with lens. The figure is approved and will not be raised this year.                                                                                                                        |

##### 4 If a requirement cannot be met

Say which, by how much, and what is proposed in its place. Quality will not accept a lower detection limit or a light that marks product. The rest can be argued.

##### 5 Outside this project

Defect classification software, the roll-map database and the slitter interface are project FY26-L4-032.

##### Revision history

| **Rev** | **Date**    | **Change**                                               | **By** |
|---------|-------------|----------------------------------------------------------|--------|
| A       | 14 Apr 2026 | First issue. Section 3 started from L2-AOI-REQ           | JF     |
| B       | 29 May 2026 | Class A limit 60 µm changed to 40 µm after second return | JF     |
| C       | 26 Jun 2026 | Budget figure, R-10, R-12 added                          | JF     |

## L4\_products\_and\_slit\_plan\_H2-2026.xlsx

[Open the file](inputs/L4_products_and_slit_plan_H2-2026.xlsx) · Excel workbook, 7 KB

**Sheet: Slit layouts**

| Line 4 products and slit layouts, H2 2026                     issue 11, 29 June 2026, Planning |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Layout | Product | Description | Slit rolls, mm | Sold width, mm | Trim drive side, mm | Trim operator side, mm | Status | Share of H2 area, % | Remarks |
| A1 | HR-7140 | 38 um resist, 405 nm LDI and 365 nm | 1 x 610 + 1 x 457 + 1 x 406 | 1473 | 22 | 25 | Active | 22 |   |
| A2 | HR-7140 | 38 um resist | 3 x 495 | 1485 | 15 | 20 | Active | 18 |   |
| A3 | HR-7140 | 38 um resist | 4 x 368 | 1472 | 24 | 24 | Active | 10 |   |
| A4 | HR-7140 | 38 um resist | 3 x 502 | 1506 | 7 | 7 | Withdrawn 05/2026 | 0 | Edge bead in outer rolls, two complaints. Do not cut. |
| B1 | HR-7140T | Same coating, 20 um PET | 3 x 486 | 1458 | 30 | 32 | Active | 8 |   |
| B2 | HR-7140T | Same coating, 20 um PET | 2 x 610 + 1 x 250 | 1470 | 25 | 25 | Active | 3 |   |
| C1 | HR-7150 | 50 um resist, plating | 2 x 610 + 1 x 254 | 1474 | 23 | 23 | Active | 12 |   |
| C2 | HR-7150 | 50 um resist, plating | 2 x 748 | 1496 | 12 | 12 | Active | 6 | Contract width, Penfield Circuit |
| C3 | HR-7150 | 50 um resist, plating | 5 x 292 | 1460 | 30 | 30 | Active | 11 |   |
| D1 | HR-8840 | 25 um resist, 532 nm direct write | 3 x 495 | 1485 | 17 | 18 | From wk 36 2026 | 6 | Three qualification coats done on L4, May and June |
| D2 | HR-8840 | 25 um resist, 532 nm direct write | 1 x 610 + 1 x 406 + 1 x 457 | 1473 | 20 | 27 | From wk 36 2026 | 4 |   |
| Coated width on all L4 products is 1,520 mm. Trim is measured from the coated edge and goes to waste. |   |   |   |   |   |   |   |   |   |

**Sheet: Line 4 volumes**

| Planned area by month, thousand m2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Product | Jul | Aug | Sep | Oct | Nov | Dec |
| HR-7140 | 410 | 425 | 400 | 390 | 395 | 310 |
| HR-7140T | 95 | 90 | 95 | 90 | 95 | 70 |
| HR-7150 | 235 | 240 | 230 | 245 | 240 | 180 |
| HR-8840 | 0 | 0 | 75 | 120 | 145 | 130 |

## L4\_stop\_log\_2026Q2.csv

[Open the file](inputs/L4_stop_log_2026Q2.csv) · CSV table, 8 KB

| stop\_no | date | start | end | duration\_min | reason | product\_on\_line | web\_in\_S2\_after\_restart |
|---|---|---|---|---|---|---|---|
| L4-26-311 | 2026-04-01 | 05:10:00 | 06:17:18 | 67.3 | Coating die clean | HR-7140 | held for QA |
| L4-26-312 | 2026-04-01 | 08:01:04 | 08:04:52 | 3.8 | PE film roll change | HR-7140T | kept |
| L4-26-313 | 2026-04-01 | 13:38:23 | 14:01:05 | 22.7 | Laminator web break | HR-7140 | scrapped |
| L4-26-314 | 2026-04-02 | 08:26:15 | 08:31:33 | 5.3 | Splice table fault | HR-7140 | kept |
| L4-26-315 | 2026-04-03 | 07:25:57 | 11:01:03 | 215.1 | Planned maintenance hold | HR-7150 | held for QA |
| L4-26-316 | 2026-04-03 | 12:11:14 | 12:16:14 | 5.0 | Roll change, winder | HR-7140 | kept |
| L4-26-317 | 2026-04-04 | 07:43:51 | 07:54:39 | 10.8 | PE film roll change | HR-7140 | kept |
| L4-26-318 | 2026-04-04 | 18:37:31 | 18:49:13 | 11.7 | PE film roll change | HR-7140 | kept |
| L4-26-319 | 2026-04-05 | 10:35:54 | 10:43:18 | 7.4 | PE film roll change | HR-7150 | kept |
| L4-26-320 | 2026-04-05 | 21:02:36 | 21:15:24 | 12.8 | Roll change, winder | HR-7140 | kept |
| L4-26-321 | 2026-04-05 | 23:13:15 | 23:16:45 | 3.5 | Tension trip | HR-7150 | kept |
| L4-26-322 | 2026-04-06 | 07:05:23 | 07:19:53 | 14.5 | Laminator web break | HR-7150 | scrapped |
| L4-26-323 | 2026-04-06 | 11:07:23 | 11:09:35 | 2.2 | Thread-up after break | HR-7140 | scrapped |
| L4-26-324 | 2026-04-07 | 20:25:32 | 21:44:08 | 78.6 | Planned maintenance hold | HR-7150 | held for QA |
| L4-26-325 | 2026-04-08 | 17:40:57 | 17:47:03 | 6.1 | Thread-up after break | HR-7140 | scrapped |
| L4-26-326 | 2026-04-08 | 19:13:25 | 19:17:37 | 4.2 | Tension trip | HR-7150 | kept |
| L4-26-327 | 2026-04-10 | 21:27:01 | 21:46:13 | 19.2 | Coating die clean | HR-7140 | kept |
| L4-26-328 | 2026-04-11 | 19:28:54 | 19:36:24 | 7.5 | Thread-up after break | HR-7150 | scrapped |
| L4-26-329 | 2026-04-14 | 04:48:03 | 04:54:09 | 6.1 | Thread-up after break | HR-7140T | scrapped |
| L4-26-330 | 2026-04-14 | 12:23:21 | 12:36:03 | 12.7 | Dryer LEL alarm, hold | HR-7150 | kept |
| L4-26-331 | 2026-04-15 | 15:00:15 | 15:03:51 | 3.6 | Operator stop, edge guide | HR-7140 | kept |
| L4-26-332 | 2026-04-15 | 15:20:36 | 16:28:06 | 67.5 | Planned maintenance hold | HR-7140 | held for QA |
| L4-26-333 | 2026-04-16 | 04:57:20 | 05:40:20 | 43.0 | Coating die clean | HR-7140 | held for QA |
| L4-26-334 | 2026-04-17 | 08:38:45 | 08:49:57 | 11.2 | PE film roll change | HR-7140T | kept |
| L4-26-335 | 2026-04-17 | 20:17:29 | 20:21:47 | 4.3 | Operator stop, edge guide | HR-7150 | kept |
| L4-26-336 | 2026-04-17 | 21:50:28 | 22:37:16 | 46.8 | Laminator web break | HR-7140 | scrapped |
| L4-26-337 | 2026-04-18 | 08:10:48 | 08:12:48 | 2.0 | Splice table fault | HR-7140T | kept |
| L4-26-338 | 2026-04-18 | 10:40:26 | 11:22:14 | 41.8 | Coating die clean | HR-7140 | held for QA |
| L4-26-339 | 2026-04-19 | 09:16:08 | 09:35:56 | 19.8 | Dryer LEL alarm, hold | HR-7140 | kept |
| L4-26-340 | 2026-04-21 | 05:04:13 | 05:15:01 | 10.8 | Thread-up after break | HR-7140 | scrapped |
| L4-26-341 | 2026-04-21 | 07:43:46 | 08:37:58 | 54.2 | Coating die clean | HR-7140 | held for QA |
| L4-26-342 | 2026-04-22 | 01:20:21 | 01:32:57 | 12.6 | Roll change, winder | HR-7140 | kept |
| L4-26-343 | 2026-04-23 | 04:29:29 | 04:34:47 | 5.3 | Splice table fault | HR-7140 | kept |
| L4-26-344 | 2026-04-24 | 07:58:53 | 08:02:23 | 3.5 | Tension trip | HR-7150 | kept |
| L4-26-345 | 2026-04-25 | 18:02:12 | 18:10:42 | 8.5 | PE film roll change | HR-7140 | kept |
| L4-26-346 | 2026-04-26 | 16:01:36 | 16:09:12 | 7.6 | Roll change, winder | HR-7140T | kept |
| L4-26-347 | 2026-04-27 | 07:45:58 | 07:49:52 | 3.9 | Splice table fault | HR-7150 | kept |
| L4-26-348 | 2026-04-27 | 21:27:56 | 22:34:02 | 66.1 | Coating die clean | HR-7140 | held for QA |
| L4-26-349 | 2026-04-28 | 01:02:45 | 01:10:57 | 8.2 | Thread-up after break | HR-7140 | scrapped |
| L4-26-350 | 2026-04-28 | 16:11:58 | 16:13:22 | 1.4 | E-stop test | HR-7140 | kept |
| L4-26-351 | 2026-04-30 | 23:32:55 | 23:38:49 | 5.9 | Roll change, winder | HR-7150 | kept |
| L4-26-352 | 2026-05-01 | 01:44:03 | 01:48:33 | 4.5 | Operator stop, edge guide | HR-7140 | kept |
| L4-26-353 | 2026-05-02 | 07:29:06 | 07:48:30 | 19.4 | Dryer LEL alarm, hold | HR-7140 | kept |
| L4-26-354 | 2026-05-03 | 05:33:30 | 06:47:06 | 73.6 | Planned maintenance hold | HR-7140 | held for QA |
| L4-26-355 | 2026-05-03 | 07:16:57 | 07:18:57 | 2.0 | E-stop test | HR-7150 | kept |
| L4-26-356 | 2026-05-03 | 14:13:17 | 14:23:11 | 9.9 | Operator stop, edge guide | HR-7140T | kept |
| L4-26-357 | 2026-05-04 | 02:56:24 | 03:02:06 | 5.7 | PE film roll change | HR-7140T | kept |
| L4-26-358 | 2026-05-04 | 03:28:10 | 03:47:10 | 19.0 | Thread-up after break | HR-7140 | scrapped |
| L4-26-359 | 2026-05-04 | 08:08:12 | 08:20:24 | 12.2 | Thread-up after break | HR-7140 | scrapped |
| L4-26-360 | 2026-05-04 | 17:24:49 | 17:33:13 | 8.4 | PE film roll change | HR-7140 | kept |
| L4-26-361 | 2026-05-06 | 18:56:48 | 18:59:54 | 3.1 | Splice table fault | HR-7140 | kept |
| L4-26-362 | 2026-05-07 | 11:17:54 | 11:22:48 | 4.9 | PE film roll change | HR-7140T | kept |
| L4-26-363 | 2026-05-08 | 08:48:37 | 08:56:31 | 7.9 | Roll change, winder | HR-7140T | kept |
| L4-26-364 | 2026-05-09 | 22:49:18 | 22:54:30 | 5.2 | PE film roll change | HR-7140 | kept |
| L4-26-365 | 2026-05-11 | 17:03:28 | 17:18:46 | 15.3 | Dryer LEL alarm, hold | HR-7150 | kept |
| L4-26-366 | 2026-05-11 | 19:02:42 | 19:08:18 | 5.6 | Roll change, winder | HR-7140 | kept |
| L4-26-367 | 2026-05-13 | 06:22:42 | 06:37:30 | 14.8 | Dryer LEL alarm, hold | HR-7140 | kept |
| L4-26-368 | 2026-05-16 | 13:28:00 | 13:35:24 | 7.4 | Roll change, winder | HR-7150 | kept |
| L4-26-369 | 2026-05-16 | 17:40:36 | 17:43:18 | 2.7 | E-stop test | HR-7150 | kept |

… (41 more rows in the original file)

## L4\_web\_height\_survey\_2026-06-18.csv

[Open the file](inputs/L4_web_height_survey_2026-06-18.csv) · CSV table, 653 KB

| speed\_m\_min | t\_s | CH1\_mm | CH2\_mm | CH3\_mm | CH4\_mm |
|---|---|---|---|---|---|
| 100 | 0.000 | 0.017 | -0.019 | 0.051 | 0.001 |
| 100 | 0.002 | 0.049 | 0.006 | 0.059 | -0.003 |
| 100 | 0.004 | 0.079 | 0.027 | 0.059 | -0.000 |
| 100 | 0.006 | 0.116 | 0.054 | 0.051 | 0.004 |
| 100 | 0.008 | 0.148 | 0.076 | 0.034 | 0.001 |
| 100 | 0.010 | 0.181 | 0.098 | 0.018 | 0.006 |
| 100 | 0.012 | 0.207 | 0.116 | -0.007 | 0.003 |
| 100 | 0.014 | 0.240 | 0.140 | -0.022 | 0.005 |
| 100 | 0.016 | 0.266 | 0.156 | -0.032 | 0.002 |
| 100 | 0.018 | 0.293 | 0.176 | -0.042 | 0.004 |
| 100 | 0.020 | 0.312 | 0.190 | -0.043 | 0.004 |
| 100 | 0.022 | 0.331 | 0.204 | -0.039 | 0.006 |
| 100 | 0.024 | 0.342 | 0.209 | -0.016 | 0.007 |
| 100 | 0.026 | 0.363 | 0.225 | -0.002 | 0.003 |
| 100 | 0.028 | 0.364 | 0.229 | 0.014 | 0.008 |
| 100 | 0.030 | 0.377 | 0.237 | 0.032 | 0.004 |
| 100 | 0.032 | 0.377 | 0.235 | 0.052 | 0.010 |
| 100 | 0.034 | 0.376 | 0.237 | 0.056 | 0.005 |
| 100 | 0.036 | 0.373 | 0.233 | 0.059 | 0.005 |
| 100 | 0.038 | 0.367 | 0.229 | 0.053 | 0.009 |
| 100 | 0.040 | 0.359 | 0.223 | 0.041 | 0.009 |
| 100 | 0.042 | 0.345 | 0.213 | 0.021 | 0.004 |
| 100 | 0.044 | 0.333 | 0.206 | 0.003 | 0.005 |
| 100 | 0.046 | 0.307 | 0.191 | -0.020 | 0.007 |
| 100 | 0.048 | 0.290 | 0.178 | -0.032 | 0.004 |
| 100 | 0.050 | 0.265 | 0.162 | -0.040 | 0.007 |
| 100 | 0.052 | 0.243 | 0.143 | -0.043 | 0.007 |
| 100 | 0.054 | 0.208 | 0.122 | -0.037 | 0.008 |
| 100 | 0.056 | 0.183 | 0.098 | -0.018 | 0.004 |
| 100 | 0.058 | 0.153 | 0.078 | -0.006 | 0.012 |
| 100 | 0.060 | 0.117 | 0.055 | 0.017 | 0.010 |
| 100 | 0.062 | 0.089 | 0.030 | 0.034 | 0.008 |
| 100 | 0.064 | 0.053 | 0.003 | 0.046 | 0.008 |
| 100 | 0.066 | 0.021 | -0.014 | 0.054 | 0.007 |
| 100 | 0.068 | -0.013 | -0.039 | 0.058 | 0.008 |
| 100 | 0.070 | -0.051 | -0.060 | 0.053 | 0.007 |
| 100 | 0.072 | -0.084 | -0.091 | 0.044 | 0.006 |
| 100 | 0.074 | -0.115 | -0.113 | 0.021 | 0.008 |
| 100 | 0.076 | -0.144 | -0.132 | 0.003 | 0.007 |
| 100 | 0.078 | -0.174 | -0.154 | -0.020 | 0.004 |
| 100 | 0.080 | -0.205 | -0.175 | -0.029 | 0.006 |
| 100 | 0.082 | -0.231 | -0.190 | -0.036 | 0.007 |
| 100 | 0.084 | -0.255 | -0.208 | -0.046 | 0.004 |
| 100 | 0.086 | -0.276 | -0.225 | -0.044 | 0.008 |
| 100 | 0.088 | -0.294 | -0.232 | -0.025 | 0.005 |
| 100 | 0.090 | -0.310 | -0.246 | -0.009 | 0.007 |
| 100 | 0.092 | -0.318 | -0.254 | 0.012 | 0.008 |
| 100 | 0.094 | -0.334 | -0.266 | 0.031 | 0.004 |
| 100 | 0.096 | -0.340 | -0.266 | 0.046 | 0.002 |
| 100 | 0.098 | -0.343 | -0.277 | 0.058 | 0.003 |
| 100 | 0.100 | -0.346 | -0.273 | 0.059 | 0.007 |
| 100 | 0.102 | -0.342 | -0.272 | 0.057 | 0.004 |
| 100 | 0.104 | -0.336 | -0.266 | 0.039 | 0.006 |
| 100 | 0.106 | -0.325 | -0.259 | 0.028 | 0.009 |
| 100 | 0.108 | -0.318 | -0.256 | 0.006 | 0.003 |
| 100 | 0.110 | -0.297 | -0.245 | -0.014 | 0.003 |
| 100 | 0.112 | -0.284 | -0.227 | -0.034 | -0.001 |
| 100 | 0.114 | -0.262 | -0.215 | -0.037 | 0.004 |
| 100 | 0.116 | -0.238 | -0.203 | -0.045 | 0.004 |

… (17,941 more rows in the original file)

## L4\_web\_height\_survey\_notes.txt

[Open the file](inputs/L4_web_height_survey_notes.txt) · text, 1 KB

```
L4 WEB HEIGHT SURVEY - NOTES                          18 June 2026, G. Estrada

Material on line: HR-7140 (56 um total), tension 120 N/m, R13-R14 and R17-R18 at normal setpoints.
Laser displacement heads, 500 samples/s, 12 s per run. Runs at 100, 125 and 150 m/min.
Plus is up. Each channel zeroed with the line stopped and the web at tension.

CH1   S2 span (R13-R14), mid-span, 950 mm from R14 top tangent, web centreline
CH2   S2 span, 475 mm from R14 top tangent, web centreline
CH3   S3 span (R17-R18), mid-span, 160 mm from R18 top tangent
CH4   S1, web on R14, at the top tangent point (roll runout and roll surface included)

-9.999 means the head lost the web for that sample. There are a few on CH1 and CH2. Ignore them.

CH1 and CH2 go up and down together at every speed. You can see one belly in the span by eye,
nothing at the rolls. Edges and centre looked the same with the strobe.
Did not go below 100: web is flat at 60 and 80, less than 0.3 at mid-span on the dial gauge.
Heads could not be mounted closer to R14 than CH2 because of the bracket, so nothing measured there.
```

## RC-DS-114\_resist\_optical\_data.pdf

[Open the file](inputs/RC-DS-114_resist_optical_data.pdf) · PDF, 7 KB

```
--- page 1 of 4 ---
Honeoye Imaging Films, Inc. - Resist Chemistry
RC-DS-114 issue 3, 22 June 2026. S. Robinson. Line 4 dry-film resists: optical data for equipment and
lighting.
How to read the tables. Relative sensitivity is per unit energy, scaled to 1.00 at the wavelength where
the product is fastest (365 nm for the 7100 series; 493 nm for HR-8840, not tabulated). Multiply dose at
each wavelength by the relative sensitivity to get equivalent dose. Equivalent doses add up over the life
of the film, from coater to imaging, and the film does not recover between exposures. Transmission is
for PET plus resist as it leaves the dryer, without PE film.
Product
Resist
Working exposure
Equivalent dose at which
speed or line width shifts
Share allowed to
L4 inspection light
HR-7140, HR-7140T
38 um, 365 / 405 nm
45 mJ/cm2
1.0 mJ/cm2
0.10 mJ/cm2
HR-7150
50 um, 365 / 405 nm
60 mJ/cm2
1.3 mJ/cm2
0.13 mJ/cm2
HR-8840
25 um, 488 / 532 nm
8 mJ/cm2
0.03 mJ/cm2
0.003 mJ/cm2
The rest of the allowance is used by room safelights, slitting, packing and the customer. Roll ends are
tested on every lot.
Room lighting: HR-7140, HR-7140T and HR-7150 under yellow (nothing below 500 nm). HR-8840
under deep red. The Line 4 room has both sets of lamps from May 2026.

--- page 2 of 4 ---
Table 1. HR-7140 and HR-7140T
Wavelength, nm
Relative sensitivity
Transmission, PET + resist
350
0.86
0.02
365
1.00
0.04
380
0.95
0.07
405
0.82
0.15
420
0.46
0.33
436
0.12
0.52
450
0.031
0.60
470
4.2e-03
0.67
488
6.0e-04
0.71
505
1.6e-04
0.73
525
3.1e-05
0.71
532
2.2e-05
0.70
546
9.0e-06
0.66
560
4.0e-06
0.60
575
2.0e-06
0.54
590
1.0e-06
0.49
605
<1e-6
0.46
625
<1e-6
0.46
640
<1e-6
0.47
660
<1e-6
0.52
700
<1e-6
0.74
850
<1e-6
0.90
Blue dye. Sensitivity below 1e-6 is under the floor of the method.

--- page 3 of 4 ---
Table 2. HR-7150
Wavelength, nm
Relative sensitivity
Transmission, PET + resist
350
0.84
0.01
365
1.00
0.02
380
0.94
0.04
405
0.79
0.10
420
0.42
0.27
436
0.10
0.46
450
0.027
0.55
470
3.8e-03
0.63
488
5.5e-04
0.68
505
1.5e-04
0.71
525
2.9e-05
0.70
532
2.0e-05
0.69
546
8.0e-06
0.66
560
4.0e-06
0.62
575
2.0e-06
0.58
590
1.0e-06
0.54
605
<1e-6
0.52
625
<1e-6
0.52
640
<1e-6
0.53
660
<1e-6
0.57
700
<1e-6
0.76
850
<1e-6
0.90
Blue dye, lower loading than HR-7140.

--- page 4 of 4 ---
Table 3. HR-8840
Wavelength, nm
Relative sensitivity
Transmission, PET + resist
350
0.22
0.09
365
0.25
0.11
380
0.24
0.14
405
0.27
0.22
420
0.35
0.26
436
0.49
0.27
450
0.62
0.28
470
0.83
0.25
488
0.97
0.22
505
0.91
0.24
525
0.66
0.30
532
0.57
0.33
546
0.34
0.43
560
0.13
0.58
575
0.034
0.71
590
6.2e-03
0.80
605
7.0e-04
0.84
625
2.5e-05
0.86
640
7.0e-06
0.87
660
2.0e-06
0.88
700
<1e-6
0.89
850
<1e-6
0.90
Magenta sensitiser. Measured on coats Q1 to Q3, May and June 2026. Sensitivity from 590 nm up was
measured with 2 h exposures.
```

## RE\_L4\_space\_and\_safety.eml

[Open the file](inputs/RE_L4_space_and_safety.eml) · email, 2 KB

```
From: Dana Fowler <d.fowler@honeoyefilms.com>
To: Soo-ah Powell <s.powell@honeoyefilms.com>
Cc: Gerald Estrada <g.estrada@honeoyefilms.com>, Jerry Freeman <j.freeman@honeoyefilms.com>
Date: Tue, 30 Jun 2026 10:22:51 -0400
Subject: RE: L4 space and safety

Soo-ah,

From EHS:

- The Division 2 boundary on L4-2217 is right and was reviewed in May. We will not be moving it.
  Cameras and lights are not rated for it, so they stay on the laminator side of the line.
- LED heads at these levels are fine behind the guard we have on Line 2. The light has to go off when
  the guard is opened. Use the same relay for whatever else you need to switch it for.
- Nothing hung from the exhaust duct.

Dana

-----Original Message-----
From: Gerald Estrada
Sent: Monday, June 29, 2026 4:05 PM
To: Soo-ah Powell; Dana Fowler
Subject: L4 space and safety

Duct is 640 above the web and it is staying there, it was rebalanced in March. Tray underneath is 430
down. I can put a beam across anywhere between the frames as long as it bolts to them. A light can go
between the frames if its whole length is under 1,720. Leave a few mm each end to get it in.

The drop between the tray and the web gets used for threading, so anything down there has to be fixed
to the frames, not stood on the tray.

I can turn an adapter for the R14 stub if you want something on it. Half a day.

Gerald
```

## RE\_L4\_speed\_encoder\_and\_tracking.eml

[Open the file](inputs/RE_L4_speed_encoder_and_tracking.eml) · email, 2 KB

```
From: Michael Perkins <m.perkins@honeoyefilms.com>
To: Soo-ah Powell <s.powell@honeoyefilms.com>
Cc: Gerald Estrada <g.estrada@honeoyefilms.com>
Date: Wed, 24 Jun 2026 14:41:08 -0400
Subject: RE: L4 speed, encoder and tracking

Soo-ah,

Answers in order.

Speed. 150 m/min is the top setpoint. The operators have a 5 % trim on top of it and they use it on
long runs of 7140, so anything on the line has to keep up at that. No plan to go faster. The ramp from
stop to 60 takes about 12 seconds, and the same coming down. Threading is at 10.

Encoder. There is one, 2,048 ppr, on the N1 upper roll shaft. The PLC uses it for footage. You can have
a split signal from it at no cost if it helps. N1 pulls the web, so it runs faster than the S2 span.
I make the draw 0.6 to 1.0 % depending on product and how the tension taper is set that day. It moves
during a roll. R13 and R14 are idlers and turn with the web. I have never seen R14 slip, you can see it
start and stop with the web.

Tracking. The guide is ahead of R13. Web at S2 wanders up to 5 mm either side of centre, worst just
after a splice. The coating goes with the web, so the trim at the slitter is taken from the coated edge
wherever it happens to be.

S3. Yes there is room there and it is flat. Laminate by then, so nobody minds if you get close to it.

Mike

> On 22 Jun 2026 at 09:15, Soo-ah Powell wrote:
> Mike, four things for the L4 station. What is the real top speed? Is there an encoder I can use?
> How much does the web wander at S2? And is S3 a possibility?
```

## bench\_trials\_2026-06.xlsx

[Open the file](inputs/bench_trials_2026-06.xlsx) · Excel workbook, 18 KB

**Sheet: Readings**

| Bench trials, defect contrast on L4 retains                 S. Powell, June 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Reading | Date | Sample | Defect class | Size, um | Light | Wavelength, nm | Web as presented | Contrast, % |
| BT-001 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, diffuse panel | 525 | PET + resist | 2.35 |
| BT-002 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, diffuse panel | 525 | PET + resist | 2.45 |
| BT-003 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, diffuse panel | 525 | PET + resist | 2.4 |
| BT-004 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, diffuse panel | 525 | PET + resist | 2.62 |
| BT-005 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, diffuse panel | 525 | PET + resist | 2.67 |
| BT-006 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist | 2.57 |
| BT-007 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist | 2.3 |
| BT-008 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist | 2.26 |
| BT-009 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist | 2.35 |
| BT-010 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist | 2.52 |
| BT-011 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 525 | PET + resist | 16.7 |
| BT-012 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 525 | PET + resist | 14.7 |
| BT-013 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 525 | PET + resist | 16.4 |
| BT-014 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 525 | PET + resist | 15.3 |
| BT-015 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 525 | PET + resist | 15 |
| BT-016 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist | 15.8 |
| BT-017 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist | 14.1 |
| BT-018 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist | 14.7 |
| BT-019 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist | 16 |
| BT-020 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist | 14.4 |
| BT-021 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 525 | PET + resist | 31.6 |
| BT-022 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 525 | PET + resist | 31 |
| BT-023 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 525 | PET + resist | 33.9 |
| BT-024 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 525 | PET + resist | 30.3 |
| BT-025 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 525 | PET + resist | 34.5 |
| BT-026 | 2026-06-02 | A40-1 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist | 29.1 |
| BT-027 | 2026-06-02 | A40-2 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist | 29.8 |
| BT-028 | 2026-06-02 | A40-3 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist | 30.4 |
| BT-029 | 2026-06-02 | A40-4 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist | 32.6 |
| BT-030 | 2026-06-02 | A40-5 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist | 33.2 |
| BT-031 | 2026-06-02 | A40-1 | A gel | 40 | Reflection, web on chrome roll | 525 | PET + resist | 5.46 |
| BT-032 | 2026-06-02 | A40-2 | A gel | 40 | Reflection, web on chrome roll | 525 | PET + resist | 5.56 |
| BT-033 | 2026-06-02 | A40-3 | A gel | 40 | Reflection, web on chrome roll | 525 | PET + resist | 5.1 |
| BT-034 | 2026-06-03 | A40-4 | A gel | 40 | Reflection, web on chrome roll | 525 | PET + resist | 4.89 |
| BT-035 | 2026-06-03 | A40-5 | A gel | 40 | Reflection, web on chrome roll | 525 | PET + resist | 4.99 |
| BT-036 | 2026-06-03 | A40-1 | A gel | 40 | Reflection, web on chrome roll | 625 | PET + resist | 4.7 |
| BT-037 | 2026-06-03 | A40-2 | A gel | 40 | Reflection, web on chrome roll | 625 | PET + resist | 4.9 |
| BT-038 | 2026-06-03 | A40-3 | A gel | 40 | Reflection, web on chrome roll | 625 | PET + resist | 4.8 |
| BT-039 | 2026-06-03 | A40-4 | A gel | 40 | Reflection, web on chrome roll | 625 | PET + resist | 5.25 |
| BT-040 | 2026-06-03 | A40-5 | A gel | 40 | Reflection, web on chrome roll | 625 | PET + resist | 5.35 |
| BT-041 | 2026-06-03 | A40-1 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist + PE | 2 |
| BT-042 | 2026-06-03 | A40-2 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist + PE | 1.96 |
| BT-043 | 2026-06-03 | A40-3 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist + PE | 2.18 |
| BT-044 | 2026-06-03 | A40-4 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist + PE | 2.14 |
| BT-045 | 2026-06-03 | A40-5 | A gel | 40 | Transmission, diffuse panel | 625 | PET + resist + PE | 1.92 |
| BT-046 | 2026-06-03 | A40-1 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist + PE | 6.3 |
| BT-047 | 2026-06-03 | A40-2 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist + PE | 6.42 |
| BT-048 | 2026-06-03 | A40-3 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist + PE | 5.76 |
| BT-049 | 2026-06-03 | A40-4 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist + PE | 5.88 |
| BT-050 | 2026-06-03 | A40-5 | A gel | 40 | Transmission, bright field, light +/-4 deg in scan direction | 625 | PET + resist + PE | 5.64 |
| BT-051 | 2026-06-03 | A40-1 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist + PE | 11.4 |
| BT-052 | 2026-06-03 | A40-2 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist + PE | 10.6 |
| BT-053 | 2026-06-03 | A40-3 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist + PE | 10.4 |
| BT-054 | 2026-06-03 | A40-4 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist + PE | 11.6 |
| BT-055 | 2026-06-03 | A40-5 | A gel | 40 | Transmission, dark field, light 12 deg off axis | 625 | PET + resist + PE | 10.2 |
| BT-056 | 2026-06-03 | A60-1 | A gel | 60 | Transmission, diffuse panel | 625 | PET + resist | 3.1 |
| BT-057 | 2026-06-03 | A60-2 | A gel | 60 | Transmission, diffuse panel | 625 | PET + resist | 3.23 |
| BT-058 | 2026-06-03 | A60-3 | A gel | 60 | Transmission, diffuse panel | 625 | PET + resist | 3.46 |

… (252 more rows in the original file)

**Sheet: Setup**

- Bench setup
- Telecentric lens at 2x, object pixel 2.5 um, web held flat on a vacuum frame, not moving. Field 12 mm, on axis.
- Contrast = (peak or trough minus local background) / local background, at best focus, sign ignored.
- Size is the gel core, particle or streak width under the microscope. Streaks are 1.5 % local thickness change.
- HR-7140 retains throughout. Ten HR-8840 pieces from the June qualification coat were checked at 625 nm, +/-4 deg light: gels of 40 um gave 14.8 to 15.3 %, streaks 0.5 %.
- PE cover film is the standard 20 um matte grade, applied at N1.
- Dark field: background is close to zero, so the figure given is peak signal as % of camera full scale at the trial setting. Streaks did not show.

## component\_options\_2026-07.xlsx

[Open the file](inputs/component_options_2026-07.xlsx) · Excel workbook, 15 KB

**Sheet: Cameras**

| Line cameras - Corvane Imaging, quote CI-60718, valid to 30 Sep 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Model | Pixels | Pixel pitch, um | Type | Selectable TDI stages | Max line rate 8-bit, kHz | Max line rate 10/12-bit, kHz | Full well, e- | Read noise, e- rms | PRNU after flat-field, % rms | QE 450 nm | QE 525 nm | QE 625 nm | QE 850 nm | Interface | Lens mount |
| CV-16K5-TDI200 | 16384 | 5 | TDI, mono, back-illuminated | 16, 32, 64, 96, 128 | 200 | 160 | 40000 | 40 | 0.3 | 0.55 | 0.62 | 0.5 | 0.18 | 4 x CXP-12 | M95 |
| CV-16K5-TDI300 | 16384 | 5 | TDI, mono, back-illuminated | 16, 32, 64, 96, 128 | 300 | 240 | 40000 | 40 | 0.3 | 0.55 | 0.62 | 0.5 | 0.18 | 8 x CXP-12 (two grabbers) | M95 |
| CV-16K35-2L | 16384 | 3.5 | Dual line, mono | none (1 or 2 lines summed) | 120 | 90 | 11000 | 7 | 0.4 | 0.42 | 0.58 | 0.47 | 0.12 | 4 x CXP-12 | M72 |
| CV-12K5-TDI150 | 12288 | 5 | TDI, mono, back-illuminated | 16, 32, 64, 96, 128 | 150 | 120 | 40000 | 40 | 0.3 | 0.55 | 0.62 | 0.5 | 0.18 | 4 x CXP-12 | M72 |
| CV-8K5-TDI200 | 8192 | 5 | TDI, mono, back-illuminated | 16, 32, 64, 96, 128 | 200 | 160 | 40000 | 40 | 0.3 | 0.55 | 0.62 | 0.5 | 0.18 | 2 x CXP-12 | M58 |
| CV-8K7-2L | 8192 | 7 | Dual line, mono | none (1 or 2 lines summed) | 140 | 110 | 32000 | 14 | 0.4 | 0.4 | 0.6 | 0.49 | 0.12 | 2 x CXP-12 | M72 |
| CV-8K7-C | 8192 | 7 | Trilinear colour | none | 66 | 66 | 30000 | 14 | 0.5 | 0.35 | 0.4 | 0.38 |   | 2 x CXP-12 | M72 |
| Allow 90 mm behind the rear face for CXP cables and bend radius, all models. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line rate scales with a shorter region of interest only on the CV-8K7 models. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lenses**

| Line-scan lenses - Aldbrook Optics, price list July 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Model | Focal length, mm | Max aperture (engraved) | Aperture range | Design magnification range (image/object) | Image circle, mm | Corrected band, nm | Principal plane separation HH', mm | Transmission | Unit price, USD | Notes |
| AL-80/4-LS | 80 | f/4 | f/4 - f/16 | 0.25 - 0.50 | 90 | 450 - 700 | -3 | 0.9 | 3450 | M95 with focus lock and 0.05 mm tube spacers |
| AL-100/4-LS | 100 | f/4 | f/4 - f/16 | 0.25 - 0.50 | 100 | 450 - 700 | -3.5 | 0.9 | 3980 | M95 |
| AL-80/2.8-W | 80 | f/2.8 | f/2.8 - f/16 | 0.05 - 0.20 | 82 | 450 - 700 | -2 | 0.9 | 3100 | M95. General web and wood. |
| AL-90/3.5-M | 90 | f/3.5 | f/3.5 - f/11 | 0.80 - 1.25 | 90 | 450 - 700 | 6 | 0.88 | 4250 | M95. Flat panel. |
| AL-60/4-LS | 60 | f/4 | f/4 - f/16 | 0.20 - 0.50 | 62 | 450 - 700 | -2.5 | 0.9 | 2200 | M72 / M58 |
| AL-120/5.6-LS | 120 | f/5.6 | f/5.6 - f/22 | 0.25 - 0.50 | 110 | 450 - 900 | -4 | 0.89 | 4600 | M95 |
| Engraved apertures are for infinity focus. |   |   |   |   |   |   |   |   |   |   |
| Thin-lens distances are measured from the principal planes. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Lens MTF**

| Aldbrook measured MTF, image side, lowest value across the image circle, best focus |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Model | Magnification | Wavelength, nm | Engraved aperture | MTF at 40 lp/mm | MTF at 60 lp/mm | MTF at 80 lp/mm |
| AL-80/4-LS | 0.38 | 525 | f/4 | 0.785 | 0.68 | 0.575 |
| AL-80/4-LS | 0.38 | 525 | f/5.6 | 0.765 | 0.64 | 0.52 |
| AL-80/4-LS | 0.38 | 525 | f/8 | 0.68 | 0.535 | 0.4 |
| AL-80/4-LS | 0.38 | 525 | f/11 | 0.57 | 0.385 | 0.225 |
| AL-80/4-LS | 0.38 | 625 | f/4 | 0.755 | 0.635 | 0.515 |
| AL-80/4-LS | 0.38 | 625 | f/5.6 | 0.725 | 0.58 | 0.445 |
| AL-80/4-LS | 0.38 | 625 | f/8 | 0.62 | 0.455 | 0.305 |
| AL-80/4-LS | 0.38 | 625 | f/11 | 0.49 | 0.285 | 0.115 |
| AL-100/4-LS | 0.38 | 525 | f/4 | 0.79 | 0.685 | 0.58 |
| AL-100/4-LS | 0.38 | 525 | f/5.6 | 0.765 | 0.64 | 0.52 |
| AL-100/4-LS | 0.38 | 525 | f/8 | 0.68 | 0.535 | 0.4 |
| AL-100/4-LS | 0.38 | 525 | f/11 | 0.57 | 0.385 | 0.225 |
| AL-100/4-LS | 0.38 | 625 | f/4 | 0.76 | 0.64 | 0.52 |
| AL-100/4-LS | 0.38 | 625 | f/5.6 | 0.725 | 0.58 | 0.445 |
| AL-100/4-LS | 0.38 | 625 | f/8 | 0.62 | 0.455 | 0.305 |
| AL-100/4-LS | 0.38 | 625 | f/11 | 0.49 | 0.285 | 0.115 |
| AL-60/4-LS | 0.38 | 525 | f/4 | 0.775 | 0.665 | 0.56 |
| AL-60/4-LS | 0.38 | 525 | f/5.6 | 0.76 | 0.635 | 0.515 |
| AL-60/4-LS | 0.38 | 525 | f/8 | 0.68 | 0.535 | 0.4 |
| AL-60/4-LS | 0.38 | 525 | f/11 | 0.57 | 0.385 | 0.225 |
| AL-60/4-LS | 0.38 | 625 | f/4 | 0.745 | 0.62 | 0.5 |
| AL-60/4-LS | 0.38 | 625 | f/5.6 | 0.72 | 0.575 | 0.44 |
| AL-60/4-LS | 0.38 | 625 | f/8 | 0.62 | 0.455 | 0.305 |
| AL-60/4-LS | 0.38 | 625 | f/11 | 0.49 | 0.285 | 0.115 |
| AL-80/2.8-W | 0.15 | 525 | f/2.8 | 0.7 | 0.55 | 0.42 |
| AL-80/2.8-W | 0.15 | 525 | f/4 | 0.74 | 0.61 | 0.48 |
| AL-80/2.8-W | 0.15 | 525 | f/5.6 | 0.71 | 0.56 | 0.42 |
| AL-80/2.8-W | 0.15 | 625 | f/2.8 | 0.68 | 0.53 | 0.4 |
| AL-80/2.8-W | 0.15 | 625 | f/4 | 0.72 | 0.59 | 0.46 |
| AL-80/2.8-W | 0.15 | 625 | f/5.6 | 0.69 | 0.54 | 0.4 |
| Measured on production lenses with narrow-band light. Values are for the lens as used, diffraction included. |   |   |   |   |   |   |
| AL-90/3.5-M and AL-120/5.6-LS: curves on request, not received. |   |   |   |   |   |   |

**Sheet: Lights**

| LED line lights - Tessaline Lighting, quote TS-2291 rev 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Family - wavelength | Type | Wavelength, nm | Half-angle, machine direction, deg | Half-angle, cross-web, deg | Radiance within stated angles at 100 %, W/m2/sr | Irradiance at web at 100 %, mW/cm2 | Lit width at web, machine direction, mm | Body W x depth, mm | Price 1500 mm active, USD | Price 1600 mm active, USD | Price 1700 mm active, USD |
| TL-D-525 | Diffuse panel | 525 | 60 | 60 | 110 | 25.92 | 120 | 120 x 45 | 9800 | 10400 | 11000 |
| TL-D-625 | Diffuse panel | 625 | 60 | 60 | 120 | 28.27 | 120 | 120 x 45 | 9800 | 10400 | 11000 |
| TL-D-W | Diffuse panel | White 5000 K | 60 | 60 | 130 | 30.63 | 120 | 120 x 45 | 9800 | 10400 | 11000 |
| TL-M-450 | Line, directional in machine direction, spread across web | 450 | 4 | 35 | 500 | 8 | 18 | 56 x 95 | 20300 | 21400 | 22500 |
| TL-M-525 | Line, directional in machine direction, spread across web | 525 | 4 | 35 | 300 | 4.8 | 18 | 56 x 95 | 20300 | 21400 | 22500 |
| TL-M-625 | Line, directional in machine direction, spread across web | 625 | 4 | 35 | 350 | 5.6 | 18 | 56 x 95 | 20300 | 21400 | 22500 |
| TL-M-850 | Line, directional in machine direction, spread across web | 850 | 4 | 35 | 420 | 6.72 | 18 | 56 x 95 | 20300 | 21400 | 22500 |
| TL-C-525 | Line, collimated in both directions | 525 | 4 | 4 | 780 | 1.52 | 18 | 56 x 110 | 19400 | 20500 | 21600 |
| TL-C-625 | Line, collimated in both directions | 625 | 4 | 4 | 900 | 1.75 | 18 | 56 x 110 | 19400 | 20500 | 21600 |
| TL-N-625 | Line, narrow directional in machine direction, spread across web | 625 | 1.2 | 35 | 1100 | 5.29 | 14 | 56 x 140 | 24800 | 26100 | 27400 |
| Figures at the working distance of 50 mm from exit face to web. |   |   |   |   |   |   |   |   |   |   |   |
| Radiance falls below 3 % of the stated value outside the stated half-angles. |   |   |   |   |   |   |   |   |   |   |   |
| Body is 90 mm longer overall than the active length. Output is within 5 % over the active length less 10 mm at each end. |   |   |   |   |   |   |   |   |   |   |   |
| Spectral width 18 nm FWHM for single-colour heads. Radiance is proportional to drive level. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Controllers**

| Light controllers - Tessaline Lighting, quote TS-2291 rev 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Model | Level setting | Response | Range, % of rated | External enable | Unit price, USD |
| TC-10 | Front panel, 10 steps | n/a | 10 - 100 | No | 2300 |
| TC-A | 0-10 V analogue or fieldbus, linear | &lt; 1 ms | 5 - 100 | Yes, light off in &lt; 2 ms | 4200 |
| TC-S | Strobe, 1 - 50 us pulse, 60 kHz max | n/a | 100 - 400 (pulsed, 10 % duty max) | Yes | 6100 |

**Sheet: Acquisition**

| Frame grabbers, hosts, encoders |   |   |   |
|---|---|---|---|
| Item | Description | Unit price, USD | Notes |
| BL-Q12 | Grabber, 4 x CXP-12, PCIe Gen3 x8 | 2950 | 4.8 GB/s usable from cameras. Takes one 4-link or two 2-link cameras. Encoder input with programmable rate converter M/D, M and D whole numbers 1 to 255, after x4 quadrature. |
| BL-Q6 | Grabber, 4 x CXP-6, PCIe Gen3 x8 | 1900 | 2.4 GB/s usable. Same encoder input. |
| HOST-2 | Industrial host, two x8 grabber slots, GPU fitted | 7800 | Handles two full-rate BL-Q12 cards |
| ENC-5000 | Hollow-shaft encoder, 5,000 ppr, 20 mm bore | 1350 | ATEX / Div 2 version not offered |
| ENC-2500 | Hollow-shaft encoder, 2,500 ppr, 20 mm bore | 880 |   |

**Sheet: Other items**

| Station items, budgetary (Purchasing, J. Myers, 2 July 2026) |   |   |
|---|---|---|
| Item | Basis | Price, USD |
| Five-axis camera mount | per camera | 1150 |
| CXP cable set and power | per camera | 480 |
| Camera beam and frame brackets | per station | 18600 |
| Enclosure and filtered air purge | per station | 9400 |
| Light interlock relay and speed signal to PLC | per station | 2600 |
| Installation, alignment target, commissioning | per station | 24000 |
