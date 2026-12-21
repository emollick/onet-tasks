# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_booth\_412\_monitor.eml

[Open the file](inputs/FW_booth_412_monitor.eml) · email, 1 KB

```
From: Kimberly Esposito <kimberly.esposito@almadenbase.com>
To: Minh Vandenberg <minh.vandenberg@almadenbase.com>
Cc: Raul Powell <raul.powell@almadenbase.com>
Date: Tue, 10 Feb 2026 15:12:44 -0800
Subject: FW: Booth 412 monitor

Minh, screen details for the booth below. We are on the main aisle by the
coffee, so most people will see this walking past.

Kimberly

-----Original Message-----
From: Curtis Moreno
Sent: Tuesday, February 10, 2026 11:37 AM
To: Kimberly Esposito
Subject: RE: Booth 412 monitor

Spoke to the show contractor. Order PCE-412-07:

  - one 55 inch LCD, 1920x1080, 16:9, landscape
  - on the back wall, center of screen 66 inches off the floor
  - demo rack and the rope sit in front of it, so the closest anyone can
    stand is about 12 feet. Aisle center is nearer 16
  - hall lights stay on, no shade over the booth
  - plays from a USB stick on loop, no speakers
  - setup Monday March 2 from 1 pm, doors open Tuesday March 3 at 10

Curtis

-----Original Message-----
From: Raul Powell
Sent: Monday, February 9, 2026 5:48 PM
To: Kimberly Esposito; Curtis Moreno
Subject: Booth 412 monitor

How big is the TV this year? Last year nobody could read a thing from the aisle.
I want people to stop walking when that bolted rack goes off.

Raul
```

## GO-118\_RevC\_graphics\_order.docx

[Open the file](inputs/GO-118_RevC_graphics_order.docx) · Word document, 38 KB

#### Graphics order GO-118: QuietDeck booth video

Rev C, February 13, 2026. Kimberly Esposito, creative. Goes with picture cut RackDemo_v07 (locked).

##### 1. What this is

A 67 second loop for the booth monitor at Pacific Colo Expo. No sound. It shows one server rack shaken twice on the test table: bolted down (Run 04) and standing on QuietDeck (Run 07). The graphics let people see the measured numbers while the rack moves. All numbers come from the lab data, not from us.

##### 2. Graphics

| **Item**                   | **Shots**  | **What it does**                                                                                                                                                                                                                                                                                                                                                              |
|----------------------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **G1 Title**               | 1          | Two lines of type. Build on and off as you like.                                                                                                                                                                                                                                                                                                                              |
| **G2 Readout panel**       | 2 to 7     | Two live numbers, FLOOR and RACK TOP, in g, two decimals, no plus or minus sign. Under them PEAK, the highest rack top number so far in that run. Then a moving chart of floor and rack top for the last 4 seconds of the test. Plus and minus on the chart, zero in the middle. Nice big traces please. Panel at least 500 px wide and 300 px tall on the full-screen shots. |
| **G3 Travel slider**       | 4, 5, 6    | A bar with a marker that slides with the rack. Zero in the center, inches each side. This is the same travel the lab reports. The marker should feel tied to the rack in the picture.                                                                                                                                                                                         |
| **G4 Clock and speed tag** | 2 to 7     | Test clock in seconds and hundredths from the moment the floor starts to move. Next to it a tag telling the viewer how much slower than real life the picture is running, or REAL TIME.                                                                                                                                                                                       |
| **G5 Alarm**               | 2, 3, 7    | Every time the rack top goes past 1.0 g, either way, the panel goes red and a red wash comes up over the whole picture. It clears when the rack top drops back under. Raul wants it to feel like an alarm going off.                                                                                                                                                          |
| **G6 Sensor tag**          | 2, 3, 4, 6 | Small label with a thin leader line to the yellow and black target at the top of the rack. The end of the line stays stuck to the target as the rack sways.                                                                                                                                                                                                                   |
| **G7 Freeze callout**      | 2          | Big number by the rack top while the picture holds. Copy is in section 3.                                                                                                                                                                                                                                                                                                     |
| **G8 Split screen**        | 7          | Bolted on the left, QuietDeck on the right. Each side gets its numbers, its peak and its chart. One clock and one speed tag for both. Sizes are up to you here.                                                                                                                                                                                                               |
| **G9 End card**            | 8          | On the plain plate. Copy is in section 3. Curtis drops the logo in the box.                                                                                                                                                                                                                                                                                                   |

##### 3. Copy

| **Shot** | **Words on screen**                                                                         |
|----------|---------------------------------------------------------------------------------------------|
| **1**    | SAME RACK. SAME QUAKE. / Shake table test, January 2026                                     |
| **2**    | Super: BOLTED DOWN. Freeze callout: PEAK 2.02 g AT THE TOP OF THE RACK                      |
| **3**    | Super: SEEN FROM BEHIND                                                                     |
| **4**    | Super: ON QUIETDECK                                                                         |
| **5**    | Super: 5.6 INCHES OF TRAVEL SOAKS UP THE HIT                                                |
| **6**    | Super: SEEN FROM BEHIND                                                                     |
| **7**    | Super: SAME QUAKE, SIDE BY SIDE. Labels: BOLTED / QUIETDECK                                 |
| **8**    | 86% LESS SHAKING AT THE TOP OF THE RACK / No servers came loose / almadenbase.com Booth 412 |

##### 4. Layout rules

- Nothing covers the rack, the platform under it or the ball units, at any point in their movement. They are the product.

- The readout panel stays in one spot for the whole video so people do not have to hunt for it.

- Supers run along the bottom.

- Keep x 1660 to 1860, y 48 to 128 empty from start to finish. That is the logo box.

- Everything people read has to work from where they will be standing. See the booth email.

##### 5. Look

Navy 0B1F33 for panels, see-through enough to feel light. Floor is grey B8C4CE. Rack top is blue 3DA5F4 on QuietDeck and orange F28C28 when bolted. Alarm red is E02B2B. White type. Inter is our font. If you do not have it, any clean sans will do. Calm and technical, like good instrument gear. No bevels, no glow.

##### 6. Readings file

Yolanda in Test Engineering signs off every number before the video goes out. She needs a CSV of what the screen shows. One row for each frame of shots 2 to 7, and two rows a frame in shot 7, one for each side. Columns in this order:

rec_frame, rec_tc, shot, side (L, R or blank), run, test_clock_s, floor_g, rack_top_g, peak_g, travel_in, speed_tag, alarm_on (0 or 1)

Travel is plus to the east. Leave it blank for Run 04.

## RackDemo\_v07\_LOCKED\_V1.edl

[Open the file](inputs/RackDemo_v07_LOCKED_V1.edl) · EDL file, 1 KB

```
TITLE: RACKDEMO_V07_LOCKED_V1
FCM: DROP FRAME

001  R07_A    V     C        00:00:12:25 00:00:17:25 01:00:00;00 01:00:05;00
* FROM CLIP NAME: R07_A.MOV

002  R04_A    V     C        00:00:56:07 00:01:33:08 01:00:05;00 01:00:15;00
* FROM CLIP NAME: R04_A.MOV
* COMMENT: VARIABLE SPEED, ENDS ON HOLD - SEE TIMEWARP CSV

003  R04_B    V     C        00:00:37:27 00:00:49:26 01:00:15;00 01:00:21;00
* FROM CLIP NAME: R04_B.MOV
M2   R04_B          059.9                00:00:37:27

004  R07_A    V     C        00:00:55:06 00:02:14:29 01:00:21;00 01:00:31;00
* FROM CLIP NAME: R07_A.MOV
M2   R07_A          239.8                00:00:55:06

005  R07_C    V     C        00:02:26:22 00:02:44:19 01:00:31;00 01:00:39;00
* FROM CLIP NAME: R07_C.MOV
* COMMENT: VARIABLE SPEED - SEE TIMEWARP CSV

006  R07_B    V     C        00:01:09:18 00:01:25:17 01:00:39;00 01:00:47;00
* FROM CLIP NAME: R07_B.MOV
M2   R07_B          059.9                00:01:09:18

007  R04_A    V     C        00:02:11:25 00:03:16:03 01:00:47;00 01:00:59;00
* FROM CLIP NAME: R04_A.MOV
* COMMENT: VARIABLE SPEED - SEE TIMEWARP CSV
* COMMENT: SPLIT SCREEN, LEFT HALF (RIGHT HALF ON V2)

008  BL       V     C        00:00:00:00 00:00:08:00 01:00:59;00 01:01:07;02
* COMMENT: END CARD PLATE
```

## RackDemo\_v07\_LOCKED\_V2.edl

[Open the file](inputs/RackDemo_v07_LOCKED_V2.edl) · EDL file, 1 KB

```
TITLE: RACKDEMO_V07_LOCKED_V2
FCM: DROP FRAME

001  R07_A    V     C        00:02:11:00 00:03:15:08 01:00:47;00 01:00:59;00
* FROM CLIP NAME: R07_A.MOV
* COMMENT: VARIABLE SPEED - SEE TIMEWARP CSV
* COMMENT: SPLIT SCREEN, RIGHT HALF
```

## RackDemo\_v07\_proxy.mp4

[Open the file](inputs/RackDemo_v07_proxy.mp4) · film, 1.8 MB

Film file (1,817 KB).

## RackDemo\_v07\_timewarp.csv

[Open the file](inputs/RackDemo_v07_timewarp.csv) · CSV table, 70 KB

| shot | track | rec\_frame | rec\_tc | clip | src\_frame |
|---|---|---|---|---|---|
| 1 | V1 | 0 | 01:00:00;00 | R07\_A | 385 |
| 1 | V1 | 1 | 01:00:00;01 | R07\_A | 386 |
| 1 | V1 | 2 | 01:00:00;02 | R07\_A | 387 |
| 1 | V1 | 3 | 01:00:00;03 | R07\_A | 388 |
| 1 | V1 | 4 | 01:00:00;04 | R07\_A | 389 |
| 1 | V1 | 5 | 01:00:00;05 | R07\_A | 390 |
| 1 | V1 | 6 | 01:00:00;06 | R07\_A | 391 |
| 1 | V1 | 7 | 01:00:00;07 | R07\_A | 392 |
| 1 | V1 | 8 | 01:00:00;08 | R07\_A | 393 |
| 1 | V1 | 9 | 01:00:00;09 | R07\_A | 394 |
| 1 | V1 | 10 | 01:00:00;10 | R07\_A | 395 |
| 1 | V1 | 11 | 01:00:00;11 | R07\_A | 396 |
| 1 | V1 | 12 | 01:00:00;12 | R07\_A | 397 |
| 1 | V1 | 13 | 01:00:00;13 | R07\_A | 398 |
| 1 | V1 | 14 | 01:00:00;14 | R07\_A | 399 |
| 1 | V1 | 15 | 01:00:00;15 | R07\_A | 400 |
| 1 | V1 | 16 | 01:00:00;16 | R07\_A | 401 |
| 1 | V1 | 17 | 01:00:00;17 | R07\_A | 402 |
| 1 | V1 | 18 | 01:00:00;18 | R07\_A | 403 |
| 1 | V1 | 19 | 01:00:00;19 | R07\_A | 404 |
| 1 | V1 | 20 | 01:00:00;20 | R07\_A | 405 |
| 1 | V1 | 21 | 01:00:00;21 | R07\_A | 406 |
| 1 | V1 | 22 | 01:00:00;22 | R07\_A | 407 |
| 1 | V1 | 23 | 01:00:00;23 | R07\_A | 408 |
| 1 | V1 | 24 | 01:00:00;24 | R07\_A | 409 |
| 1 | V1 | 25 | 01:00:00;25 | R07\_A | 410 |
| 1 | V1 | 26 | 01:00:00;26 | R07\_A | 411 |
| 1 | V1 | 27 | 01:00:00;27 | R07\_A | 412 |
| 1 | V1 | 28 | 01:00:00;28 | R07\_A | 413 |
| 1 | V1 | 29 | 01:00:00;29 | R07\_A | 414 |
| 1 | V1 | 30 | 01:00:01;00 | R07\_A | 415 |
| 1 | V1 | 31 | 01:00:01;01 | R07\_A | 416 |
| 1 | V1 | 32 | 01:00:01;02 | R07\_A | 417 |
| 1 | V1 | 33 | 01:00:01;03 | R07\_A | 418 |
| 1 | V1 | 34 | 01:00:01;04 | R07\_A | 419 |
| 1 | V1 | 35 | 01:00:01;05 | R07\_A | 420 |
| 1 | V1 | 36 | 01:00:01;06 | R07\_A | 421 |
| 1 | V1 | 37 | 01:00:01;07 | R07\_A | 422 |
| 1 | V1 | 38 | 01:00:01;08 | R07\_A | 423 |
| 1 | V1 | 39 | 01:00:01;09 | R07\_A | 424 |
| 1 | V1 | 40 | 01:00:01;10 | R07\_A | 425 |
| 1 | V1 | 41 | 01:00:01;11 | R07\_A | 426 |
| 1 | V1 | 42 | 01:00:01;12 | R07\_A | 427 |
| 1 | V1 | 43 | 01:00:01;13 | R07\_A | 428 |
| 1 | V1 | 44 | 01:00:01;14 | R07\_A | 429 |
| 1 | V1 | 45 | 01:00:01;15 | R07\_A | 430 |
| 1 | V1 | 46 | 01:00:01;16 | R07\_A | 431 |
| 1 | V1 | 47 | 01:00:01;17 | R07\_A | 432 |
| 1 | V1 | 48 | 01:00:01;18 | R07\_A | 433 |
| 1 | V1 | 49 | 01:00:01;19 | R07\_A | 434 |
| 1 | V1 | 50 | 01:00:01;20 | R07\_A | 435 |
| 1 | V1 | 51 | 01:00:01;21 | R07\_A | 436 |
| 1 | V1 | 52 | 01:00:01;22 | R07\_A | 437 |
| 1 | V1 | 53 | 01:00:01;23 | R07\_A | 438 |
| 1 | V1 | 54 | 01:00:01;24 | R07\_A | 439 |
| 1 | V1 | 55 | 01:00:01;25 | R07\_A | 440 |
| 1 | V1 | 56 | 01:00:01;26 | R07\_A | 441 |
| 1 | V1 | 57 | 01:00:01;27 | R07\_A | 442 |
| 1 | V1 | 58 | 01:00:01;28 | R07\_A | 443 |

… (2,071 more rows in the original file)

## Run04\_DAQ.csv

[Open the file](inputs/Run04_DAQ.csv) · CSV table, 1.1 MB

| # San Benito Structural Test Lab - DAQ export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job SB-26-011  Run 04  2026-01-21 14:06:32  Rate 500 S/s  Units as column heads  Unfiltered | no offsets removed |   |   |   |   |   |
| # Sensor positions and polarity: drawing SK-3 |   |   |   |   |   |   |
| t\_s | SYNC\_V | A1\_g | A2\_g | A3\_g | SP1\_in | SP2\_in |
| 0.000 | 0.02 | 0.0194 | -0.0220 | 0.0472 | 14.210 | 15.846 |
| 0.002 | 0.01 | 0.0217 | -0.0105 | 0.0307 | 14.217 | 15.845 |
| 0.004 | 0.00 | 0.0139 | -0.0131 | 0.0209 | 14.214 | 15.853 |
| 0.006 | 0.01 | 0.0249 | -0.0064 | 0.0169 | 14.215 | 15.845 |
| 0.008 | 0.01 | 0.0075 | -0.0125 | 0.0285 | 14.211 | 15.842 |
| 0.010 | 0.00 | 0.0205 | -0.0031 | 0.0275 | 14.208 | 15.850 |
| 0.012 | 0.00 | 0.0074 | -0.0071 | 0.0425 | 14.216 | 15.848 |
| 0.014 | 0.01 | 0.0184 | 0.0043 | 0.0393 | 14.212 | 15.843 |
| 0.016 | 0.01 | 0.0189 | -0.0104 | 0.0265 | 14.210 | 15.844 |
| 0.018 | 0.00 | 0.0214 | -0.0151 | 0.0429 | 14.212 | 15.843 |
| 0.020 | 0.01 | 0.0203 | -0.0195 | 0.0405 | 14.211 | 15.844 |
| 0.022 | 0.01 | 0.0061 | -0.0182 | 0.0319 | 14.209 | 15.850 |
| 0.024 | 0.01 | 0.0231 | -0.0112 | 0.0298 | 14.213 | 15.854 |
| 0.026 | 0.01 | 0.0208 | -0.0067 | 0.0312 | 14.216 | 15.854 |
| 0.028 | 0.02 | 0.0055 | -0.0149 | 0.0305 | 14.216 | 15.845 |
| 0.030 | 0.02 | 0.0173 | -0.0063 | 0.0252 | 14.222 | 15.851 |
| 0.032 | 0.01 | 0.0215 | -0.0132 | 0.0375 | 14.214 | 15.855 |
| 0.034 | 0.01 | 0.0268 | -0.0176 | 0.0336 | 14.217 | 15.852 |
| 0.036 | 0.02 | 0.0178 | -0.0143 | 0.0328 | 14.210 | 15.846 |
| 0.038 | 0.02 | 0.0105 | -0.0176 | 0.0325 | 14.211 | 15.848 |
| 0.040 | 0.00 | 0.0202 | -0.0063 | 0.0232 | 14.211 | 15.850 |
| 0.042 | 0.00 | 0.0155 | -0.0076 | 0.0238 | 14.217 | 15.843 |
| 0.044 | 0.01 | 0.0213 | -0.0127 | 0.0315 | 14.208 | 15.848 |
| 0.046 | 0.01 | 0.0190 | -0.0157 | 0.0329 | 14.210 | 15.853 |
| 0.048 | 0.01 | 0.0214 | -0.0053 | 0.0420 | 14.209 | 15.852 |
| 0.050 | 0.01 | 0.0245 | -0.0033 | 0.0478 | 14.211 | 15.847 |
| 0.052 | 0.02 | 0.0149 | -0.0246 | 0.0440 | 14.209 | 15.839 |
| 0.054 | 0.00 | 0.0276 | -0.0229 | 0.0436 | 14.209 | 15.855 |
| 0.056 | 0.01 | 0.0203 | -0.0027 | 0.0341 | 14.215 | 15.843 |
| 0.058 | 0.01 | 0.0182 | -0.0185 | 0.0326 | 14.211 | 15.845 |
| 0.060 | 0.01 | 0.0196 | -0.0102 | 0.0236 | 14.215 | 15.848 |
| 0.062 | 0.01 | 0.0125 | 0.0129 | 0.0386 | 14.209 | 15.846 |
| 0.064 | 0.01 | 0.0172 | -0.0132 | 0.0224 | 14.209 | 15.850 |
| 0.066 | 0.02 | 0.0300 | -0.0025 | 0.0334 | 14.211 | 15.845 |
| 0.068 | 0.02 | 0.0268 | -0.0116 | 0.0386 | 14.216 | 15.855 |
| 0.070 | 0.01 | 0.0175 | -0.0179 | 0.0268 | 14.208 | 15.846 |
| 0.072 | 0.02 | 0.0219 | -0.0181 | 0.0197 | 14.208 | 15.845 |
| 0.074 | 0.01 | 0.0073 | -0.0173 | 0.0350 | 14.211 | 15.844 |
| 0.076 | 0.02 | 0.0075 | -0.0167 | 0.0378 | 14.218 | 15.843 |
| 0.078 | 0.01 | 0.0321 | -0.0094 | 0.0254 | 14.215 | 15.850 |
| 0.080 | 0.02 | 0.0155 | -0.0156 | 0.0249 | 14.213 | 15.847 |
| 0.082 | 0.01 | 0.0218 | -0.0014 | 0.0407 | 14.218 | 15.850 |
| 0.084 | 0.01 | 0.0165 | -0.0176 | 0.0383 | 14.214 | 15.832 |
| 0.086 | 0.01 | 0.0122 | -0.0108 | 0.0307 | 14.216 | 15.850 |
| 0.088 | 0.01 | 0.0178 | -0.0005 | 0.0273 | 14.214 | 15.841 |
| 0.090 | 0.00 | 0.0126 | -0.0039 | 0.0293 | 14.207 | 15.850 |
| 0.092 | 0.01 | 0.0234 | -0.0089 | 0.0332 | 14.210 | 15.849 |
| 0.094 | 0.00 | 0.0113 | -0.0110 | 0.0210 | 14.215 | 15.845 |
| 0.096 | 0.02 | 0.0255 | -0.0127 | 0.0262 | 14.210 | 15.842 |
| 0.098 | 0.02 | 0.0098 | -0.0047 | 0.0275 | 14.209 | 15.843 |
| 0.100 | 0.02 | 0.0163 | -0.0117 | 0.0351 | 14.212 | 15.843 |
| 0.102 | 0.01 | 0.0128 | -0.0171 | 0.0406 | 14.211 | 15.840 |
| 0.104 | 0.00 | 0.0086 | -0.0082 | 0.0482 | 14.205 | 15.848 |
| 0.106 | 0.02 | 0.0200 | -0.0150 | 0.0430 | 14.211 | 15.847 |
| 0.108 | 0.00 | 0.0046 | -0.0022 | 0.0282 | 14.212 | 15.839 |
| 0.110 | 0.01 | 0.0201 | -0.0012 | 0.0277 | 14.213 | 15.850 |

… (22,944 more rows in the original file)

## Run07\_DAQ.csv

[Open the file](inputs/Run07_DAQ.csv) · CSV table, 1.1 MB

| # San Benito Structural Test Lab - DAQ export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job SB-26-011  Run 07  2026-01-22 10:41:18  Rate 500 S/s  Units as column heads  Unfiltered | no offsets removed |   |   |   |   |   |
| # Sensor positions and polarity: drawing SK-3 |   |   |   |   |   |   |
| t\_s | SYNC\_V | A1\_g | A2\_g | A3\_g | SP1\_in | SP2\_in |
| 0.000 | 0.00 | 0.0052 | -0.0138 | 0.0206 | 14.212 | 12.375 |
| 0.002 | 0.01 | 0.0113 | -0.0132 | 0.0245 | 14.211 | 12.371 |
| 0.004 | 0.01 | 0.0147 | -0.0153 | 0.0235 | 14.207 | 12.373 |
| 0.006 | 0.02 | 0.0166 | -0.0127 | 0.0311 | 14.209 | 12.373 |
| 0.008 | 0.01 | 0.0246 | -0.0035 | 0.0364 | 14.202 | 12.373 |
| 0.010 | 0.01 | 0.0169 | -0.0048 | 0.0390 | 14.202 | 12.370 |
| 0.012 | 0.01 | 0.0208 | -0.0189 | 0.0349 | 14.206 | 12.373 |
| 0.014 | 0.02 | 0.0110 | -0.0171 | 0.0355 | 14.208 | 12.372 |
| 0.016 | 0.01 | 0.0145 | -0.0049 | 0.0244 | 14.203 | 12.377 |
| 0.018 | 0.01 | 0.0164 | -0.0199 | 0.0153 | 14.203 | 12.368 |
| 0.020 | 0.01 | 0.0138 | -0.0169 | 0.0292 | 14.207 | 12.368 |
| 0.022 | 0.01 | 0.0233 | -0.0116 | 0.0331 | 14.205 | 12.366 |
| 0.024 | 0.01 | 0.0034 | -0.0016 | 0.0491 | 14.210 | 12.366 |
| 0.026 | 0.00 | 0.0153 | -0.0141 | 0.0366 | 14.206 | 12.371 |
| 0.028 | 0.00 | 0.0282 | -0.0107 | 0.0283 | 14.206 | 12.368 |
| 0.030 | 0.01 | 0.0308 | -0.0189 | 0.0276 | 14.207 | 12.366 |
| 0.032 | 0.01 | 0.0205 | -0.0126 | 0.0288 | 14.209 | 12.377 |
| 0.034 | 0.01 | 0.0061 | -0.0072 | 0.0233 | 14.206 | 12.368 |
| 0.036 | 0.01 | 0.0106 | -0.0224 | 0.0415 | 14.204 | 12.374 |
| 0.038 | 0.01 | 0.0102 | 0.0011 | 0.0186 | 14.206 | 12.372 |
| 0.040 | 0.02 | 0.0216 | -0.0084 | 0.0186 | 14.208 | 12.363 |
| 0.042 | 0.01 | 0.0248 | -0.0087 | 0.0433 | 14.203 | 12.367 |
| 0.044 | 0.01 | 0.0241 | -0.0105 | 0.0312 | 14.204 | 12.373 |
| 0.046 | 0.02 | 0.0130 | 0.0002 | 0.0212 | 14.213 | 12.373 |
| 0.048 | 0.00 | 0.0054 | -0.0160 | 0.0280 | 14.208 | 12.373 |
| 0.050 | 0.01 | 0.0200 | -0.0248 | 0.0320 | 14.203 | 12.374 |
| 0.052 | 0.01 | 0.0097 | -0.0224 | 0.0344 | 14.207 | 12.369 |
| 0.054 | 0.01 | 0.0103 | -0.0185 | 0.0309 | 14.204 | 12.367 |
| 0.056 | 0.02 | 0.0277 | 0.0047 | 0.0378 | 14.208 | 12.375 |
| 0.058 | 0.01 | 0.0231 | -0.0167 | 0.0312 | 14.211 | 12.369 |
| 0.060 | 0.01 | 0.0104 | -0.0138 | 0.0398 | 14.212 | 12.370 |
| 0.062 | 0.01 | 0.0227 | 0.0028 | 0.0373 | 14.209 | 12.378 |
| 0.064 | 0.01 | 0.0135 | -0.0098 | 0.0349 | 14.206 | 12.377 |
| 0.066 | 0.02 | 0.0179 | -0.0229 | 0.0193 | 14.209 | 12.374 |
| 0.068 | 0.01 | 0.0199 | -0.0170 | 0.0203 | 14.212 | 12.370 |
| 0.070 | 0.01 | 0.0159 | -0.0140 | 0.0276 | 14.208 | 12.371 |
| 0.072 | 0.01 | 0.0175 | -0.0176 | 0.0295 | 14.198 | 12.371 |
| 0.074 | 0.00 | 0.0236 | -0.0102 | 0.0335 | 14.207 | 12.368 |
| 0.076 | 0.00 | 0.0131 | -0.0194 | 0.0374 | 14.201 | 12.380 |
| 0.078 | 0.00 | 0.0263 | -0.0134 | 0.0397 | 14.209 | 12.369 |
| 0.080 | 0.01 | 0.0270 | 0.0068 | 0.0297 | 14.208 | 12.376 |
| 0.082 | 0.01 | 0.0218 | -0.0162 | 0.0206 | 14.209 | 12.371 |
| 0.084 | 0.00 | 0.0101 | -0.0266 | 0.0098 | 14.214 | 12.370 |
| 0.086 | 0.01 | 0.0154 | -0.0105 | 0.0299 | 14.214 | 12.366 |
| 0.088 | -0.00 | 0.0110 | -0.0111 | 0.0305 | 14.205 | 12.373 |
| 0.090 | 0.01 | 0.0173 | -0.0122 | 0.0383 | 14.210 | 12.365 |
| 0.092 | 0.00 | 0.0243 | -0.0045 | 0.0427 | 14.205 | 12.367 |
| 0.094 | 0.02 | 0.0222 | -0.0103 | 0.0338 | 14.205 | 12.368 |
| 0.096 | 0.02 | 0.0226 | -0.0062 | 0.0319 | 14.211 | 12.370 |
| 0.098 | 0.00 | 0.0182 | -0.0137 | 0.0203 | 14.205 | 12.369 |
| 0.100 | 0.01 | 0.0148 | -0.0028 | 0.0249 | 14.203 | 12.373 |
| 0.102 | 0.00 | 0.0192 | -0.0232 | 0.0222 | 14.203 | 12.370 |
| 0.104 | 0.01 | 0.0152 | -0.0235 | 0.0201 | 14.210 | 12.374 |
| 0.106 | 0.01 | 0.0141 | -0.0062 | 0.0326 | 14.207 | 12.374 |
| 0.108 | 0.01 | 0.0232 | -0.0040 | 0.0418 | 14.204 | 12.360 |
| 0.110 | -0.00 | 0.0217 | -0.0056 | 0.0342 | 14.210 | 12.368 |

… (22,944 more rows in the original file)

## SB-26-011-R1\_test\_report.pdf

[Open the file](inputs/SB-26-011-R1_test_report.pdf) · PDF, 406 KB

```
--- page 1 of 3 ---
San Benito Structural Test Lab   SB-26-011-R1
Page 1
Shake Table Test Report
QuietDeck QD-30 equipment isolation platform under a loaded 42U server rack
Report
SB-26-011-R1, issued February 2, 2026
Client
Almaden Base Isolation, Inc., San Jose, CA. Contact: Yolanda Howell, Test Engineering
Tested
January 20 to 22, 2026, San Benito Structural Test Lab, Hollister, CA
Prepared by
Adam Ramos, Test Engineer
Reviewed by
Chidi Harvey, Laboratory Manager
1. Purpose
The client asked for side-to-side shake tests of one loaded server rack in two conditions: bolted to the
table through rigid steel spacers, and standing on four QuietDeck QD-30 ball units. The aim was to
measure motion at the rack top and the travel of the platform. The tests were not run to any certification
standard and this report is not a certificate.
2. Specimen
One 42U, 24 in wide, 42 in deep steel rack, 78 in tall, loaded with dummy servers to 1,450 lb. The same
rack was used for every run. The base plate (34 in by 40 in) stands 5 in above the table in both
conditions. Rack doors were fitted but latched open for filming.
3. Floor motion
All earthquake runs used floor motion FM-2, a 34 second synthetic record made for this job. Shaking
was along one axis, east to west. The level of each run is given as a percentage of the full record,
which has a peak table acceleration of about 1.0 g. Runs 01 and 05 were low-level random checks and
gave the first side-to-side frequency of the bolted rack as 2.6 Hz.
4. Instruments
Sensor and camera positions, channel names and wiring polarity are on drawing SK-3, Rev B. All
channels were recorded at 500 samples per second. Reported positions and accelerations are positive
to the east.
5. Run log
Run
Date
Rack
condition
Motion
Level
Start of floor
motion, DAQ time
(s)
Notes
01
Jan 20
Bolted
Random
0.05 g
n/a
Frequency check
02
Jan 21
Bolted
FM-2
25%
6.180
03
Jan 21
Bolted
FM-2
50%
6.415
04
Jan 21
Bolted
FM-2
75%
6.250
Two spacer bolts found loose after the run.
Retightened. Bolted series ended here by
agreement with client (Y. Howell).
05
Jan 22
On QD-30
Random
0.05 g
n/a
Frequency check

--- page 2 of 3 ---
San Benito Structural Test Lab   SB-26-011-R1
Page 2
Run
Date
Rack
condition
Motion
Level
Start of floor
motion, DAQ time
(s)
Notes
06
Jan 22
On QD-30
FM-2
50%
5.940
07
Jan 22
On QD-30
FM-2
100%
5.870
08
Jan 22
On QD-30
FM-2
100%
6.035
Repeat of 07
09
Jan 22
On QD-30
FM-2
100%
n/a
Aborted at 4 s, table hydraulic trip. No data
kept.
6. Processing
The DAQ exports supplied to the client are unfiltered. For this report each channel was zeroed on its
mean between 3.5 s and 5.5 s DAQ time, before the floor moved. It was then low-pass filtered at 30 Hz
with a 4th-order Butterworth filter, run forward and then backward so that nothing shifts in time. The
client and the lab agreed on this filter before testing. Travel is the position of the rack base plate relative
to the table.
In Run 04 the open door latch buzzed against the frame. It shows in the raw A3 channel as short bursts
above 90 Hz. These are local to the latch and are not motion of the rack. They are removed by the filter.
7. Results
Peaks are the largest processed value in either direction. Times are seconds after the start of floor
motion.
Run
Condition and level
Table peak
(g)
Rack base
peak (g)
Rack top
peak (g)
Time of rack top
peak (s)
Peak travel
(in)
Time of peak
travel (s)
02
Bolted, 25%
0.26
0.26
0.77
17.09
0.0
n/a
03
Bolted, 50%
0.52
0.52
1.43
17.09
0.0
n/a
04
Bolted, 75%
0.78
0.79
2.02
17.09
0.0
n/a
06
QD-30, 50%
0.52
0.40
0.25
20.00
2.8
15.13
07
QD-30, 100%
1.04
0.61
0.37
20.00
5.6
15.16
08
QD-30, 100%
1.04
0.63
0.38
20.00
5.7
15.16
No servers came loose in any run. The platform did not reach its 8 in stop in any run and came back to
within 0.2 in of center each time.
8. Use of these results
The results apply to the rack, load, runs and levels listed. The response of the bolted rack did not rise in
step with the floor level, and the platform slides on friction at low levels, so results are not to be scaled
to a level that was not tested. Any published figure should state the run level it came from.

--- page 3 of 3 ---
San Benito Structural Test Lab   SB-26-011-R1
Page 3
```

## SB-26-011\_camera\_log.xlsx

[Open the file](inputs/SB-26-011_camera_log.xlsx) · Excel workbook, 6 KB

**Sheet: Camera log**

| San Benito Structural Test Lab |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job SB-26-011   Camera log   Operator: A. Ramos |   |   |   |   |   |   |   |   |   |   |   |
| LED = strobe on the table, wired to the DAQ SYNC channel. Frame numbers count from 0 at the first frame of the camera file. Logged frame is the first one with the LED lit. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Cam | Position (see SK-3) | File | Rate set | Shutter | Frame size | LED 1 frame | LED 2 frame | Frames in file | Remarks |
| 02 | 2026-01-21 | A | South side, tripod on lab floor | R02\_A.MOV | 240 | 1/1000 | 1920x1080 | 408 | 10252 | 10800 |   |
| 02 | 2026-01-21 | B | North side, tripod on lab floor | R02\_B.MOV | 120 | 1/500 | 1920x1080 | 268 | 5242 | 5541 |   |
| 03 | 2026-01-21 | A | South side, tripod on lab floor | R03\_A.MOV | 240 | 1/1000 | 1920x1080 | 550 | 10517 | 11201 |   |
| 03 | 2026-01-21 | B | North side, tripod on lab floor | R03\_B.MOV | 120 | 1/500 | 1920x1080 | 274 | 5167 | 5406 | Someone walks through at about 20 s |
| 04 | 2026-01-21 | A | South side, tripod on lab floor | R04\_A.MOV | 240 | 1/1000 | 1920x1080 | 424 | 10354 | 10579 | Rack door latch buzzing the whole run |
| 04 | 2026-01-21 | B | North side, tripod on lab floor | R04\_B.MOV | 120 | 1/500 | 1920x1080 | 263 | 5227 | 5374 |   |
| 06 | 2026-01-22 | A | South side, tripod on lab floor | R06\_A.MOV | 240 | 1/1000 | 1920x1080 | 481 | 10442 | 11154 |   |
| 06 | 2026-01-22 | B | North side, tripod on lab floor | R06\_B.MOV | 120 | 1/500 | 1920x1080 | 143 | 5118 | 5330 |   |
| 06 | 2026-01-22 | C | South edge of table, clamped to table | R06\_C.MOV | 240 | 1/1000 | 1920x1080 | 568 | 10414 | 11022 | C first used on this run |
| 07 | 2026-01-22 | A | South side, tripod on lab floor | R07\_A.MOV | 240 | 1/1000 | 1920x1080 | 435 | 10272 | 10679 |   |
| 07 | 2026-01-22 | B | North side, tripod on lab floor | R07\_B.MOV | 120 | 1/500 | 1920x1080 | 172 |   | 4962 | Card filled up, stopped before LED 2 |
| 07 | 2026-01-22 | C | South edge of table, clamped to table | R07\_C.MOV | 240 | 1/1000 | 1920x1080 | 521 | 10358 | 10646 |   |
| 08 | 2026-01-22 | A | South side, tripod on lab floor | R08\_A.MOV | 240 | 1/1000 | 1920x1080 | 490 | 10485 | 11153 | Repeat of 07 |
| 08 | 2026-01-22 | B | North side, tripod on lab floor | R08\_B.MOV | 120 | 1/500 | 1920x1080 | 268 | 5235 | 5499 |   |
| 08 | 2026-01-22 | C | South edge of table, clamped to table | R08\_C.MOV | 240 | 1/1000 | 1920x1080 | 549 | 10530 | 10856 |   |

## SK-3\_instrumentation\_and\_cameras.pdf

[Open the file](inputs/SK-3_instrumentation_and_cameras.pdf) · PDF, 37 KB

```
PLAN
WEST REACTION WALL
EAST REACTION WALL
TABLE 72 x 60
RACK
FRONT
SP-1  wire to table edge
SP-2  wire to rack base plate
CAM A
tripod on floor, 14 ft out
CAM B
tripod on floor, 15 ft out
CAM C  clamped to table, looks north
+X  (EAST)
shake axis
N
ELEVATION, LOOKING NORTH
TABLE
42U RACK
1,450 lb with
dummy servers
A1  table top
A2  rack base plate
A3  top rail, behind target
83 in table
to rack top
Platform QD-30 shown.
For the bolted runs the four
ball units come out and 5 in
steel spacers go in their place.
DAQ channel
Sensor
Where
Unit
Polarity as wired
A1
Accelerometer
Table
g
Output rises for acceleration toward +X
A2
Accelerometer
Rack base plate
g
Output rises for acceleration toward +X
A3
Accelerometer
Top rail of rack
g
Output rises for acceleration toward +X
SP1
String pot SP-1
Table, from east reaction wall
in
Output rises as wire pays out
SP2
String pot SP-2
Rack base plate, from west reaction wall
in
Output rises as wire pays out
SYNC
Strobe LED
On table, seen by A, B and C
V
About 5 V while lit
San Benito Structural Test Lab
Job        SB-26-011
Client     Almaden Base Isolation, Inc.
Title       Instrumentation and cameras
Drawing  SK-3   Rev B   2026-01-19
Drawn     A. Ramos
Dimensions in inches. Not to scale.
```

## curtis\_handoff\_v07.txt

[Open the file](inputs/curtis_handoff_v07.txt) · text, 2 KB

```
RackDemo v07 handoff to graphics
Curtis Moreno, Feb 16 2026

PICTURE IS LOCKED. 2010 frames, 29.97 drop frame, starts 01:00:00;00, 1920x1080, Rec.709.

PROXY
RackDemo_v07_proxy.mp4 is a block-out drawing made from the tracked camera
files. The rack in the real pictures has a customer's asset labels on it, so
those stay on my machine until legal clears them. The block-out matches the
real pictures frame for frame and pixel for pixel, so anything you line up to
it will line up for me. The black strip with the numbers along the top is only
on the proxy.

CLIPS
All camera files are interpreted at 29.97 in the project, A, B and C cams alike.
Source frames count from 0 at the first frame of the camera file, same as the
lab's camera log.

TIMEWARP
RackDemo_v07_timewarp.csv gives the source frame on screen for every record
frame, hold included. rec_frame counts from 0. V2 is the right half of the
split. It was cut to line the two runs up on the start of the floor motion.
The split is a straight crop of each A cam shot, x 700 to 1660, left half and
right half. No scaling anywhere in the cut.

Blank plate under the end card, 01:00:59;00 to the end.

WHAT I NEED FROM YOU
I will lay the graphics over the real pictures here, so your program has to be
able to write the graphics by themselves, ProRes 4444 with straight alpha, same
frame count. Don't send me that file, just the program. I will run it.
I have Python 3.11 with numpy, scipy, pillow and opencv, and ffmpeg. After
Effects 2025 is on here too if you go that way.
Copy changes late every time, so keep the words where I can edit them without
digging through code.
```
