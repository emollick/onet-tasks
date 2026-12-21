# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP-118\_camera\_plate.pdf

[Open the file](inputs/MP-118_camera_plate.pdf) · PDF, 27 KB

```
TOP
58.0
6.0
tool +X
tool +Y
6 mm dowel
FRONT VIEW, looking into the lens
(tool +Z comes out of the page)
flange
50
macro
optical axis
ϕ mark (engraved)
72.5
90.5 lens mount
tool +Z
SIDE VIEW
(tool +X goes into the page)
NOTES
1. Dimensions in mm from the tool flange face and flange center.
2. Optical axis is parallel to tool Z.
3. One dowel. The plate goes on one way only.
4. Matl 6061-T6, 10 plate, black anodize. Torque M6 screws to 9 Nm.
5. Body no. 1 and no. 2 both fit. Sensor is square to the plate within 0.03 deg on no. 2.
HICKORY STREET PICTURES
Camera plate, UR10e to mirrorless body
DWG MP-118   REV B   SCALE NONE
DRAWN I. CARTER   2025-11-14
```

## RE\_070\_camera.eml

[Open the file](inputs/RE_070_camera.eml) · email, 2 KB

```
From: Danielle Alexander <danielle@hickorystreetpictures.com>
To: Christine Mensah <christine@hickorystreetpictures.com>
Cc: Michael Butler <michael@hickorystreetpictures.com>, Astrid Ruiz <astrid@hickorystreetpictures.com>
Date: Thu, 11 Jun 2026 17:52:08 -0500
Subject: RE: 070 camera

Christine,

v07 is the one. Michael nailed it, please don't let anybody improve it. 50 macro, T8.

What I care about, in order:

1. Three places are locked. Opening 1001-1010, the stop at the porch 1083-1103, and the window 1176-1181. Numbers are off Astrid's current sheet. On those frames I want the view Michael has, within a millimeter and a tenth of a degree. I've lit to them and there's a matte painting for the last one.

2. In between, I can live with the camera drifting off Michael's path if there's a reason, 3/4" at the very most. If it does drift, whatever is dead center in his frame stays dead center and stays sharp. Horizon stays level. And I can't see it happen. No bump, no swerve, nothing that looks like a correction.

3. No re-timing. Astrid is animating to the sheet.

The water tower stays where Steven has it now. I know it's close. I like it sliding by huge and soft, that's the shot.

If it's easier to hang the camera upside down, go ahead, I flip the feed in Dragonframe all the time. Just tell me before I set the monitor up.

Focus is always on the thing in the center of frame, the previs has the distances.

D.

> On Jun 11, 2026, at 4:10 PM, Christine Mensah wrote:
> Is v07 locked? Yuki needs to start on the move tomorrow and I'd love
> not to do it twice. Also anything you're precious about, say so now.
```

## frame\_player\_format.txt

[Open the file](inputs/frame_player_format.txt) · text, 2 KB

```
HICKORY STREET PICTURES - STAGE B
FRAME PLAYER, MOVE FILE FORMAT 3
I. Carter, 18 March 2026

Plain CSV, one file per shot, named shNNN_move.csv. See any old shot for a working example.

HEADER (each line starts with #, key=value, no spaces)
  shot         shNNN
  hole         floor plate hole the plinth is pinned in for this shot, 1-7
  image_flip   0 or 180. Sent to Dragonframe, which turns the stored frames.
  exposures    number of X rows
  rows         number of rows, all types
  made_by      who and when

COLUMNS
  row          1, 2, 3 ...
  type         X = expose. Arm stops, waits 2.0 s for the camera to settle, fires the shutter,
                   then waits for the animator's go before it leaves.
               P = pass. Arm goes through the row without stopping. No shutter.
  frame        shot frame number on X rows, blank on P rows
  J1..J6       degrees, 3 decimals, controller joint angles (not wrapped: -190 and 170 are
               different places to this arm)
  focus_m      lens motor target, barrel mark in metres, 3 decimals. P rows need a value too.

HOW IT MOVES
  Straight in joint space from each row to the next, 6 deg/s on whichever joint has furthest to go.
  Every file starts at HOME and ends at HOME (cell sheet, section 6).
  Step back: the animator can step back any number of frames. The player runs the rows in reverse.

THE PLAYER WILL REFUSE A FILE IF
  - the first or last row is not HOME
  - any joint is outside the soft limits in the cell sheet
  - any joint changes by more than 2.500 deg from one row to the next
  - X frames are missing, repeated or out of order
  - exposures or rows in the header do not match the count

The player does not know about the set, the lights or the camera. It goes where the file says.
```

## lens\_50macro\_bench.xlsx

[Open the file](inputs/lens_50macro_bench.xlsx) · Excel workbook, 6 KB

**Sheet: 50 macro no.2**

| 50 mm macro, body no. 2, bench check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Soo-ah Berry, May 12 2026. Slide rail + collimator. All lengths mm, measured forward from the phi mark on the camera body. |   |   |   |   |   |   |
| In between rows, interpolate. It is smooth against 1/mark. |   |   |   |   |   |   |
| Barrel mark (m) | Entrance pupil | Exit pupil | Front ring | Lens mount face | Breathing, % of width | Remarks |
| 0.25 | 117.4 | 52.8 | 187.2 | 18 | 0 | Closest mark |
| 0.28 | 113.1 | 51.9 | 179.6 | 18 | 0.1 |   |
| 0.32 | 109 | 51.2 | 172.4 | 18 | 0.1 |   |
| 0.37 | 105.5 | 50.6 | 166.1 | 18 | 0.1 | Shot chart A |
| 0.45 | 101.8 | 49.9 | 159.5 | 18 | 0.1 |   |
| 0.6 | 97.9 | 49.3 | 152.6 | 18 | 0.2 |   |
| 0.8 | 95.2 | 48.8 | 147.9 | 18 | 0.2 |   |
| 1.2 | 92.6 | 48.3 | 143.4 | 18 | 0.2 |   |
| 2.5 | 90.1 | 47.9 | 139 | 18 | 0.2 |   |
| inf | 88 | 47.5 | 135.4 | 18 | 0.2 | Infinity stop |
| Breathing is small enough on this one that Danielle says ignore it. |   |   |   |   |   |   |

## sh050\_move.csv

[Open the file](inputs/sh050_move.csv) · CSV table, 9 KB

| #shot=sh050 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| #hole=4 |   |   |   |   |   |   |   |   |   |
| #image\_flip=0 |   |   |   |   |   |   |   |   |   |
| #exposures=24 |   |   |   |   |   |   |   |   |   |
| #rows=152 |   |   |   |   |   |   |   |   |   |
| #made\_by=i.carter 2026-05-29 |   |   |   |   |   |   |   |   |   |
| row | type | frame | J1 | J2 | J3 | J4 | J5 | J6 | focus\_m |
| 1 | P |   | -90.000 | -120.000 | 130.000 | -100.000 | 90.000 | 0.000 | 0.791 |
| 2 | P |   | -87.526 | -119.604 | 130.180 | -99.569 | 88.000 | 0.299 | 0.791 |
| 3 | P |   | -85.052 | -119.208 | 130.360 | -99.138 | 86.001 | 0.597 | 0.791 |
| 4 | P |   | -82.578 | -118.812 | 130.540 | -98.707 | 84.001 | 0.896 | 0.791 |
| 5 | P |   | -80.104 | -118.417 | 130.721 | -98.276 | 82.001 | 1.194 | 0.791 |
| 6 | P |   | -77.630 | -118.021 | 130.901 | -97.845 | 80.002 | 1.493 | 0.791 |
| 7 | P |   | -75.156 | -117.625 | 131.081 | -97.414 | 78.002 | 1.791 | 0.791 |
| 8 | P |   | -72.682 | -117.229 | 131.261 | -96.983 | 76.003 | 2.090 | 0.791 |
| 9 | P |   | -70.208 | -116.833 | 131.441 | -96.552 | 74.003 | 2.389 | 0.791 |
| 10 | P |   | -67.734 | -116.437 | 131.621 | -96.121 | 72.003 | 2.687 | 0.791 |
| 11 | P |   | -65.260 | -116.042 | 131.802 | -95.690 | 70.004 | 2.986 | 0.791 |
| 12 | P |   | -62.786 | -115.646 | 131.982 | -95.259 | 68.004 | 3.284 | 0.791 |
| 13 | P |   | -60.312 | -115.250 | 132.162 | -94.828 | 66.004 | 3.583 | 0.791 |
| 14 | P |   | -57.838 | -114.854 | 132.342 | -94.397 | 64.005 | 3.881 | 0.791 |
| 15 | P |   | -55.364 | -114.458 | 132.522 | -93.966 | 62.005 | 4.180 | 0.791 |
| 16 | P |   | -52.891 | -114.062 | 132.702 | -93.536 | 60.005 | 4.478 | 0.791 |
| 17 | P |   | -50.417 | -113.666 | 132.882 | -93.105 | 58.006 | 4.777 | 0.791 |
| 18 | P |   | -47.943 | -113.271 | 133.063 | -92.674 | 56.006 | 5.076 | 0.791 |
| 19 | P |   | -45.469 | -112.875 | 133.243 | -92.243 | 54.006 | 5.374 | 0.791 |
| 20 | P |   | -42.995 | -112.479 | 133.423 | -91.812 | 52.007 | 5.673 | 0.791 |
| 21 | P |   | -40.521 | -112.083 | 133.603 | -91.381 | 50.007 | 5.971 | 0.791 |
| 22 | P |   | -38.047 | -111.687 | 133.783 | -90.950 | 48.008 | 6.270 | 0.791 |
| 23 | P |   | -35.573 | -111.291 | 133.963 | -90.519 | 46.008 | 6.568 | 0.791 |
| 24 | P |   | -33.099 | -110.896 | 134.144 | -90.088 | 44.008 | 6.867 | 0.791 |
| 25 | P |   | -30.625 | -110.500 | 134.324 | -89.657 | 42.009 | 7.166 | 0.791 |
| 26 | P |   | -28.151 | -110.104 | 134.504 | -89.226 | 40.009 | 7.464 | 0.791 |
| 27 | P |   | -25.677 | -109.708 | 134.684 | -88.795 | 38.009 | 7.763 | 0.791 |
| 28 | P |   | -23.203 | -109.312 | 134.864 | -88.364 | 36.010 | 8.061 | 0.791 |
| 29 | P |   | -20.729 | -108.916 | 135.044 | -87.933 | 34.010 | 8.360 | 0.791 |
| 30 | P |   | -18.255 | -108.520 | 135.224 | -87.502 | 32.010 | 8.658 | 0.791 |
| 31 | P |   | -15.781 | -108.125 | 135.405 | -87.071 | 30.011 | 8.957 | 0.791 |
| 32 | P |   | -13.307 | -107.729 | 135.585 | -86.640 | 28.011 | 9.255 | 0.791 |
| 33 | P |   | -10.833 | -107.333 | 135.765 | -86.209 | 26.012 | 9.554 | 0.791 |
| 34 | P |   | -8.359 | -106.937 | 135.945 | -85.778 | 24.012 | 9.853 | 0.791 |
| 35 | P |   | -5.885 | -106.541 | 136.125 | -85.347 | 22.012 | 10.151 | 0.791 |
| 36 | P |   | -3.411 | -106.145 | 136.305 | -84.916 | 20.013 | 10.450 | 0.791 |
| 37 | P |   | -0.937 | -105.750 | 136.485 | -84.485 | 18.013 | 10.748 | 0.791 |
| 38 | P |   | 1.537 | -105.354 | 136.666 | -84.054 | 16.013 | 11.047 | 0.791 |
| 39 | P |   | 4.011 | -104.958 | 136.846 | -83.623 | 14.014 | 11.345 | 0.791 |
| 40 | P |   | 6.485 | -104.562 | 137.026 | -83.192 | 12.014 | 11.644 | 0.791 |
| 41 | P |   | 8.959 | -104.166 | 137.206 | -82.761 | 10.014 | 11.943 | 0.791 |
| 42 | P |   | 11.433 | -103.770 | 137.386 | -82.330 | 8.015 | 12.241 | 0.791 |
| 43 | P |   | 13.907 | -103.374 | 137.566 | -81.899 | 6.015 | 12.540 | 0.791 |
| 44 | P |   | 16.380 | -102.979 | 137.747 | -81.468 | 4.016 | 12.838 | 0.791 |
| 45 | P |   | 18.854 | -102.583 | 137.927 | -81.038 | 2.016 | 13.137 | 0.791 |
| 46 | P |   | 21.328 | -102.187 | 138.107 | -80.607 | 0.016 | 13.435 | 0.791 |
| 47 | P |   | 23.802 | -101.791 | 138.287 | -80.176 | -1.983 | 13.734 | 0.791 |
| 48 | P |   | 26.276 | -101.395 | 138.467 | -79.745 | -3.983 | 14.032 | 0.791 |
| 49 | P |   | 28.750 | -100.999 | 138.647 | -79.314 | -5.983 | 14.331 | 0.791 |
| 50 | P |   | 31.224 | -100.604 | 138.827 | -78.883 | -7.982 | 14.630 | 0.791 |
| 51 | P |   | 33.698 | -100.208 | 139.008 | -78.452 | -9.982 | 14.928 | 0.791 |
| 52 | P |   | 36.172 | -99.812 | 139.188 | -78.021 | -11.982 | 15.227 | 0.791 |
| 53 | P |   | 38.646 | -99.416 | 139.368 | -77.590 | -13.981 | 15.525 | 0.791 |

… (99 more rows in the original file)

## sh070\_cam\_v07.csv

[Open the file](inputs/sh070_cam_v07.csv) · CSV table, 6 KB

| # camera bake export |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # scene: sh070\_previs\_v07.ma   exported: 2026-06-05 16:41   by: m.butler |   |   |   |   |   |   |   |   |
| # node: renderCam\_070   (locator parent: OP\_origin) |   |   |   |   |   |   |   |   |
| # up axis: Y   units: cm (story scale | characters full height)   rotateOrder: xyz   angles: deg |   |   |   |   |   |   |   |
| # filmback: 36.0 x 24.0 mm   focalLength: 50.0   pre/post scale: 1.0 |   |   |   |   |   |   |   |   |
| # fps: 24   range: 1001-1169   bake: by 2 |   |   |   |   |   |   |   |   |
| # focusDistance from camera node to focus locator on view axis |   |   |   |   |   |   |   |   |
| frame | translateX | translateY | translateZ | rotateX | rotateY | rotateZ | focalLength | focusDistance |
| 1001 | 344.0000 | 77.6000 | -268.0000 | -1.9391 | 141.8748 | 0.0000 | 50.0 | 401.9266 |
| 1003 | 344.0000 | 77.6000 | -268.0000 | -1.9391 | 141.8748 | 0.0000 | 50.0 | 401.9266 |
| 1005 | 344.0000 | 77.6000 | -268.0000 | -1.9391 | 141.8748 | 0.0000 | 50.0 | 401.9266 |
| 1007 | 344.0000 | 77.6000 | -268.0000 | -1.9391 | 141.8748 | 0.0000 | 50.0 | 401.9266 |
| 1009 | 343.9482 | 77.5980 | -268.0025 | -1.9385 | 141.8796 | 0.0000 | 50.0 | 401.9142 |
| 1011 | 343.6016 | 77.5852 | -268.0192 | -1.9344 | 141.9112 | 0.0000 | 50.0 | 401.8320 |
| 1013 | 342.7087 | 77.5535 | -268.0614 | -1.9239 | 141.9925 | 0.0000 | 50.0 | 401.6203 |
| 1015 | 341.0604 | 77.5010 | -268.1357 | -1.9055 | 142.1422 | 0.0000 | 50.0 | 401.2307 |
| 1017 | 338.4849 | 77.4343 | -268.2426 | -1.8785 | 142.3745 | 0.0000 | 50.0 | 400.6251 |
| 1019 | 334.8434 | 77.3710 | -268.3750 | -1.8443 | 142.6999 | 0.0000 | 50.0 | 399.7750 |
| 1021 | 330.0255 | 77.3421 | -268.5175 | -1.8059 | 143.1252 | 0.0000 | 50.0 | 398.6608 |
| 1023 | 323.9459 | 77.3921 | -268.6454 | -1.7685 | 143.6537 | 0.0000 | 50.0 | 397.2707 |
| 1025 | 316.5424 | 77.5783 | -268.7260 | -1.7392 | 144.2852 | 0.0000 | 50.0 | 395.5995 |
| 1027 | 307.7745 | 77.9694 | -268.7192 | -1.7266 | 145.0168 | 0.0000 | 50.0 | 393.6479 |
| 1029 | 297.6232 | 78.6418 | -268.5798 | -1.7412 | 145.8432 | 0.0000 | 50.0 | 391.4208 |
| 1031 | 286.0913 | 79.6758 | -268.2594 | -1.7942 | 146.7566 | 0.0000 | 50.0 | 388.9274 |
| 1033 | 273.2042 | 81.1512 | -267.7096 | -1.8974 | 147.7476 | 0.0000 | 50.0 | 386.1802 |
| 1035 | 259.0116 | 83.1417 | -266.8849 | -2.0626 | 148.8054 | 0.0000 | 50.0 | 383.1954 |
| 1037 | 243.5880 | 85.7105 | -265.7456 | -2.3007 | 149.9184 | 0.0000 | 50.0 | 379.9935 |
| 1039 | 227.0344 | 88.9048 | -264.2606 | -2.6214 | 151.0742 | 0.0000 | 50.0 | 376.5996 |
| 1041 | 209.4782 | 92.7523 | -262.4101 | -3.0323 | 152.2600 | 0.0000 | 50.0 | 373.0447 |
| 1043 | 191.0736 | 97.2576 | -260.1873 | -3.5382 | 153.4634 | 0.0000 | 50.0 | 369.3662 |
| 1045 | 172.0000 | 102.4000 | -257.6000 | -4.1408 | 154.6718 | 0.0000 | 50.0 | 365.6079 |
| 1047 | 152.4607 | 108.1323 | -254.6712 | -4.8383 | 155.8730 | 0.0000 | 50.0 | 361.8198 |
| 1049 | 132.6794 | 114.3814 | -251.4388 | -5.6246 | 157.0554 | 0.0000 | 50.0 | 358.0569 |
| 1051 | 112.8962 | 121.0498 | -247.9552 | -6.4895 | 158.2078 | 0.0000 | 50.0 | 354.3766 |
| 1053 | 93.3625 | 128.0189 | -244.2848 | -7.4187 | 159.3194 | 0.0000 | 50.0 | 350.8364 |
| 1055 | 74.3349 | 135.1527 | -240.5025 | -8.3941 | 160.3801 | 0.0000 | 50.0 | 347.4906 |
| 1057 | 56.0681 | 142.3038 | -236.6901 | -9.3944 | 161.3804 | 0.0000 | 50.0 | 344.3868 |
| 1059 | 38.8076 | 149.3190 | -232.9331 | -10.3958 | 162.3112 | 0.0000 | 50.0 | 341.5634 |
| 1061 | 22.7809 | 156.0463 | -229.3166 | -11.3736 | 163.1647 | 0.0000 | 50.0 | 339.0476 |
| 1063 | 8.1900 | 162.3422 | -225.9214 | -12.3031 | 163.9338 | 0.0000 | 50.0 | 336.8540 |
| 1065 | -4.7975 | 168.0781 | -222.8203 | -13.1614 | 164.6128 | 0.0000 | 50.0 | 334.9855 |
| 1067 | -16.0563 | 173.1478 | -220.0736 | -13.9285 | 165.1978 | 0.0000 | 50.0 | 333.4342 |
| 1069 | -25.5110 | 177.4728 | -217.7265 | -14.5888 | 165.6867 | 0.0000 | 50.0 | 332.1834 |
| 1071 | -33.1426 | 181.0079 | -215.8056 | -15.1325 | 166.0799 | 0.0000 | 50.0 | 331.2098 |
| 1073 | -38.9948 | 183.7449 | -214.3169 | -15.5558 | 166.3807 | 0.0000 | 50.0 | 330.4859 |
| 1075 | -43.1785 | 185.7152 | -213.2444 | -15.8617 | 166.5954 | 0.0000 | 50.0 | 329.9807 |
| 1077 | -45.8760 | 186.9917 | -212.5493 | -16.0603 | 166.7337 | 0.0000 | 50.0 | 329.6606 |
| 1079 | -47.3437 | 187.6881 | -212.1699 | -16.1689 | 166.8088 | 0.0000 | 50.0 | 329.4882 |
| 1081 | -47.9145 | 187.9594 | -212.0221 | -16.2112 | 166.8381 | 0.0000 | 50.0 | 329.4216 |
| 1083 | -48.0000 | 188.0000 | -212.0000 | -16.2176 | 166.8425 | 0.0000 | 50.0 | 329.4116 |
| 1085 | -48.0000 | 188.0000 | -212.0000 | -16.2176 | 166.8425 | 0.0000 | 50.0 | 329.4116 |
| 1087 | -48.0000 | 188.0000 | -212.0000 | -16.2176 | 166.8425 | 0.0000 | 50.0 | 329.4116 |
| 1089 | -48.0000 | 188.0000 | -212.0000 | -16.2176 | 166.8425 | 0.0000 | 50.0 | 329.4116 |
| 1091 | -48.0000 | 188.0000 | -212.0000 | -16.2176 | 166.8425 | 0.0000 | 50.0 | 329.4116 |
| 1093 | -48.0814 | 188.0436 | -212.0197 | -16.2233 | 166.8552 | 0.0000 | 50.0 | 329.4181 |
| 1095 | -48.6234 | 188.3335 | -212.1508 | -16.2613 | 166.9399 | 0.0000 | 50.0 | 329.4616 |
| 1097 | -50.0117 | 189.0747 | -212.4839 | -16.3584 | 167.1568 | 0.0000 | 50.0 | 329.5733 |
| 1099 | -52.5510 | 190.4247 | -213.0837 | -16.5346 | 167.5530 | 0.0000 | 50.0 | 329.7781 |
| 1101 | -56.4665 | 192.4919 | -213.9844 | -16.8033 | 168.1629 | 0.0000 | 50.0 | 330.0948 |
| 1103 | -61.9044 | 195.3332 | -215.1857 | -17.1701 | 169.0079 | 0.0000 | 50.0 | 330.5344 |

… (33 more rows in the original file)

## sh070\_set\_list\_revB.xlsx

[Open the file](inputs/sh070_set_list_revB.xlsx) · Excel workbook, 7 KB

**Sheet: Keep-outs (in)**

| sh070 "Calloway place", set list rev B |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| S. Ramirez, June 5 2026. Set built at 1:8. |   |   |   |   |   |   |   |   |
| Inches, from OP (same origin and axes as the previs OP\_origin). X right seen from the front, Y up from the ground plane, Z toward the front. Outside extents as measured, nothing added. |   |   |   |   |   |   |   |   |
| Item | Stands on | X min | X max | Y min | Y max | Z min | Z max | Note |
| Table top / ground plane | Table | -43 | 43 | -2.5 | 0 | -22 | 22 | Includes groundcover |
| Water tower - legs | Table | 6.125 | 8.625 | 0 | 13 | -8.125 | -5.625 | Four legs, treat as solid. Base screws down from on top |
| Water tower - tank and hoop | Table | 5.25 | 9.5 | 13 | 18.5 | -9 | -4.75 | Same base as the legs |
| Farmhouse (porch side) | Table | -16.5 | -2.5 | 0 | 10.25 | 1.625 | 15.75 | Porch is on the Z- face. Orrin's marks are inside this box |
| Farmhouse chimney | Table | -12.25 | -10.5 | 10.25 | 13.5 | 6 | 7.75 |   |
| Barn | Table | 2.5 | 16.5 | 0 | 13 | 5.5 | 16.5 |   |
| Windbreak trees, R | Table | 18 | 30 | 0 | 11.5 | -4 | 8 | Wire armature, will bend, please don't |
| Split-rail fence, R | Table | 19.5 | 29 | 0 | 2.25 | -11.5 | -10.5 |   |
| Grain cart | Table | -30 | -23.5 | 0 | 4.5 | -4 | 2.5 |   |
| Key light on roller stand | Floor | -41 | -37 | -30 | 44 | -21 | -14 | Danielle 6/4 |
| Rim light head + knuckle (C-stand) | Floor | 23.25 | 30 | 26 | 34 | -31 | -25 | Stand leg is outside X +34, only the head reaches in |
| Overhead softbox | Grid | -18 | 18 | 36 | 42 | -4 | 20 |   |
| Backdrop is struck for this shot (reverse angle). Camera works from the Z- side. |   |   |   |   |   |   |   |   |

**Sheet: Markers (mm)**

| Touch-off markers, center of disc top, set axes from OP |   |   |   |   |
|---|---|---|---|---|
| Surveyed June 5, height gauge and steel rule, +/- 0.1 |   |   |   |   |
| Marker | X | Y | Z | Where |
| M1 | -985.2 | 1.6 | -512.4 | Upstage edge, far left |
| M2 | -241.7 | 1.6 | -520.3 | Upstage edge, left of center |
| M3 | 861 | 1.6 | -498.9 | Upstage edge, far right |
| M4 | 611.3 | 1.6 | -118.6 | Next to the trees |
| M5 | 96.5 | 1.6 | -233.8 | On groundcover by the water tower |
| M6 | -655.8 | 1.6 | -120.4 | Left side, upstage of the grain cart |

## sh070\_xsheet.xlsx

[Open the file](inputs/sh070_xsheet.xlsx) · Excel workbook, 11 KB

**Sheet: sh070**

| THE DRY YEAR   ep 3   sh070   "Nobody home" |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Animator: Astrid Ruiz |   |   | 24 fps | Puppet on 2s, camera on 1s |   |   |
| Frames 1001-1181 (181 fr, 7+13) |   |   |   | Sheet rev 3, June 10. 12 fr added at the porch, everything after that slid 12. |   |   |
| Frame | Sec+fr | Pose | Action (Orrin) | Dialogue | Camera | Notes |
| 1001 | 0+00 | 1 | Still, hat in both hands |   | Hold |   |
| 1002 | 0+01 | - |   |   |   |   |
| 1003 | 0+02 | 2 |   |   |   |   |
| 1004 | 0+03 | - |   |   |   |   |
| 1005 | 0+04 | 3 |   |   |   |   |
| 1006 | 0+05 | - |   |   |   |   |
| 1007 | 0+06 | 4 |   |   | Start move |   |
| 1008 | 0+07 | - |   |   |   |   |
| 1009 | 0+08 | 5 |   |   |   |   |
| 1010 | 0+09 | - |   |   |   |   |
| 1011 | 0+10 | 6 |   |   |   |   |
| 1012 | 0+11 | - |   |   |   |   |
| 1013 | 0+12 | 7 |   |   |   |   |
| 1014 | 0+13 | - |   |   |   |   |
| 1015 | 0+14 | 8 | Lifts head |   |   |   |
| 1016 | 0+15 | - |   |   |   |   |
| 1017 | 0+16 | 9 |   |   |   |   |
| 1018 | 0+17 | - |   |   |   |   |
| 1019 | 0+18 | 10 |   |   |   |   |
| 1020 | 0+19 | - |   |   |   |   |
| 1021 | 0+20 | 11 |   |   |   |   |
| 1022 | 0+21 | - |   |   |   |   |
| 1023 | 0+22 | 12 |   |   |   |   |
| 1024 | 0+23 | - |   |   |   |   |
| 1025 | 1+00 | 13 |   |   |   |   |
| 1026 | 1+01 | - |   |   |   |   |
| 1027 | 1+02 | 14 | Steps up onto porch, L |   |   |   |
| 1028 | 1+03 | - |   |   |   |   |
| 1029 | 1+04 | 15 |   |   |   |   |
| 1030 | 1+05 | - |   |   |   |   |
| 1031 | 1+06 | 16 |   |   |   |   |
| 1032 | 1+07 | - |   |   |   |   |
| 1033 | 1+08 | 17 |   |   |   |   |
| 1034 | 1+09 | - |   |   |   |   |
| 1035 | 1+10 | 18 | R foot follows |   |   |   |
| 1036 | 1+11 | - |   |   |   |   |
| 1037 | 1+12 | 19 |   |   |   |   |
| 1038 | 1+13 | - |   |   |   |   |
| 1039 | 1+14 | 20 |   |   |   |   |
| 1040 | 1+15 | - |   |   |   |   |
| 1041 | 1+16 | 21 |   |   |   | Rig wire in shot L, paint out |
| 1042 | 1+17 | - |   |   |   |   |
| 1043 | 1+18 | 22 |   |   |   |   |
| 1044 | 1+19 | - |   |   |   |   |
| 1045 | 1+20 | 23 | Walks to door |   | Passing tower |   |
| 1046 | 1+21 | - |   |   |   |   |
| 1047 | 1+22 | 24 |   |   |   |   |
| 1048 | 1+23 | - |   |   |   |   |
| 1049 | 2+00 | 25 |   |   |   |   |
| 1050 | 2+01 | - |   |   |   |   |
| 1051 | 2+02 | 26 |   |   |   |   |
| 1052 | 2+03 | - |   |   |   |   |
| 1053 | 2+04 | 27 |   |   |   |   |
| 1054 | 2+05 | - |   |   |   |   |
| 1055 | 2+06 | 28 |   |   |   |   |
| 1056 | 2+07 | - |   |   |   |   |

… (125 more rows in the original file)

## stage\_B\_cell\_sheet\_revD.pdf

[Open the file](inputs/stage_B_cell_sheet_revD.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
Hickory Street Pictures, Stage B cell sheet rev D
1
Stage B robot cell sheet
UR10e, serial ending 4471. Rev D, 2 March 2026. I. Carter. Millimeters and degrees unless it says otherwise.
1. Arm geometry
Nominal Denavit-Hartenberg values, standard (distal) convention: frame i = frame i-1 · Rz(Ji) · Tz(d) · Tx(a) ·
Rx(alpha). Joint angles as shown on the pendant, no offsets. I checked this arm against a ball bar in February and
nominal is good to 0.2 mm as long as the arm stays in one configuration, so nobody needs to pull the factory
calibration. Swap the shoulder, elbow or wrist over and the same pose can land 0.8 mm away. Frame 6 is the tool
flange: origin on the flange face, +Z straight out of it.
Joint
a
d
alpha
1
0
180.70
90
2
-612.70
0
0
3
-571.55
0
0
4
0
174.15
90
5
0
119.85
-90
6
0
116.55
0
2. Soft limits
Set by the camera loom (power, USB, lens motor), not by the arm. They are entered in the controller and the player
reads them from there. The loom is strain-relieved at J1 and J4, so the ranges are not symmetrical.
J1
J2
J3
J4
J5
J6
min
-265
-180
-155
-200
-175
-190
max
95
0
155
120
175
190
3. Envelopes
Each part is a line segment with a radius, given in the frame named. Clearance between a part and a box is the
shortest distance from the segment to the box, less the radius. Between two parts it is the distance between
segments, less both radii.
Part
Frame
From
To
Radius
Base column
base
(0, 0, 0)
(0, 0, 180.7)
95
Shoulder
1
(0, 0, 0)
(0, 0, 176)
90
Upper arm
2
(612.7, 0, 176)
(0, 0, 176)
75
Elbow
2
(0, 0, 176)
(0, 0, 49)
70
Forearm
3
(571.55, 0, 49)
(0, 0, 49)
60
Wrist 1
3
(0, 0, 49)
(0, 0, 174)
50
Wrist 2
4
(0, 0, 0)
(0, 0, 119.85)
48
Wrist 3
5
(0, 0, 0)
(0, 0, 116.55)
45
Camera body
6
(-41.0, 58, 52)
(29.0, 58, 52)
62
Lens and matte ring
6
phi point, see MP-118
front ring on the optical axis, see the
bench sheet for the lens
42
4. Clearances
For the whole file, from HOME back to HOME, including what happens between rows.
Between
At least
Any arm link and anything on the set list
30
Camera body or lens and anything on the set list
15
Camera body or lens and the arm itself (base column, shoulder, upper arm, forearm)
40

--- page 2 of 2 ---
Hickory Street Pictures, Stage B cell sheet rev D
2
The base column sits over its own plinth and need not be checked against the set. Arm link against arm link is
handled by the controller.
5. Floor plate and plinth
The plinth pins to a steel floor plate with seven reamed holes, 150.00 mm apart along base Y. Hole numbers go up in
the base +Y direction. Two people and the pallet jack, about twenty minutes. Pins put it back within 0.3 mm and about
0.05 degrees.
6. HOME
J1
J2
J3
J4
J5
J6
-90.000
-120.000
130.000
-100.000
90.000
0.000
HOME is clear of everything on Stage B with the plinth in any hole and either of the big lenses on.
7. Touch probe
Screws into the flange center in place of the camera plate. Ball tip is 152.40 from the flange face on +Z. Touch the
center of the disc top. Repeatability is about 0.1. The pendant shows the TCP that is active at the time, so write down
which one it was.
8. Payload
Camera, plate, 50 macro, lens motor: 3.9 kg, center of gravity (-4, 47, 61) in frame 6. Already in the controller as
payload 2.
```

## stage\_B\_log\_june.docx

[Open the file](inputs/stage_B_log_june.docx) · Word document, 37 KB

#### Stage B log, June 2026

Kept by Logan Stephens. Newest at the bottom. If you move something, write it down.

| Date     | Who | Entry                                                                                                                                                                                                                                                            |
|----------|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon 6/1  | LS  | sh050 day 3. Frames 1009-1016 in the can. Dust on the sensor at 1012, Soo-ah cleaned and we reshot 1012-1014.                                                                                                                                                    |
| Tue 6/2  | LS  | sh050 wrapped 4:40 pm. Arm home, plinth hole 4. Camera off, batteries on charge. Danielle has the plates.                                                                                                                                                        |
| Wed 6/3  | SR  | Struck the creek bed. Calloway table rolled in and locked off on its feet. Leveled to a bubble, not better than that.                                                                                                                                            |
| Thu 6/4  | DA  | Key light and rim light rough in for 070. Softbox on the grid. No backdrop, we are shooting back the other way.                                                                                                                                                  |
| Fri 6/5  | SR  | Set measured, rev B list is on the drive. Markers M1 to M6 glued down and surveyed.                                                                                                                                                                              |
| Mon 6/8  | LS  | Touched off all six markers, hole 4, probe on. File saved. Probe back in its tube.                                                                                                                                                                               |
| Mon 6/8  | AR  | Tested Orrin's left foot tie-down on the porch. Second board squeaks. Not a problem, just telling you.                                                                                                                                                           |
| Tue 6/9  | SR  | Danielle wants the water tower bigger in frame. Unscrewed it and slid it 5/8" straight upstage (Z minus), legs and tank together, screwed down again. Groundcover around it lifted and M5 came up with it. Glued the cover and M5 back where they were.          |
| Tue 6/9  | SR  | Touched up snow fence paint. Not on this set, on the shelf set. Keep off until noon.                                                                                                                                                                             |
| Wed 6/10 | LS  | HVAC people on the roof, stage at 79 F by 3 pm. Nothing shot. Astrid revised the 070 sheet.                                                                                                                                                                      |
| Thu 6/11 | LS  | Floor scrubber caught the corner of the Calloway table about 7 am. Table is heavy, nothing on it moved or broke, but the feet skated. Re-locked the feet and touched off M1, M3, M5, M6 from hole 4. M2 and M4 have dressing over them and Steven would kill me. |
| Thu 6/11 | DA  | Taped the key and the rim against Steven's list after the table business. Both within a hair of the list, leaving them.                                                                                                                                          |
| Fri 6/12 | LS  | Camera plate MP-118 back on the arm with the 50 macro, body no. 2. Arm is at home, hole 4. Stage is clear for 070 Monday.                                                                                                                                        |

## touchoff\_0608.csv

[Open the file](inputs/touchoff_0608.csv) · CSV table, 1 KB

| # Stage B touch-off 2026-06-08 @09:12  ctrl UR10e  op: L. Stephens |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # plinth hole: 4   active TCP: PROBE \[0 | 0 | 152.4 | 0 | 0 | 0\]   joints deg | XYZ mm in base | RX RY RZ rotation vector rad |   |   |   |   |   |   |
| point | time | J1 | J2 | J3 | J4 | J5 | J6 | TCP\_X | TCP\_Y | TCP\_Z | TCP\_RX | TCP\_RY | TCP\_RZ |
| M1 | 09:16 | -263.869 | -26.592 | 59.480 | 63.591 | 73.771 | -69.080 | 341.83 | -847.95 | -98.45 | 2.4354 | 1.8447 | 0.4618 |
| M2 | 09:19 | -212.848 | -54.676 | 126.081 | 29.554 | 103.050 | 80.500 | 371.56 | -104.89 | -95.56 | 2.9186 | -0.5697 | -0.3888 |
| M3 | 09:23 | 77.298 | -147.848 | -65.768 | -65.783 | 80.431 | 62.470 | 448.69 | 995.33 | -90.89 | 2.4256 | -1.8406 | 0.3365 |
| M4 | 09:26 | 50.621 | -149.940 | -60.358 | -72.839 | 90.967 | 123.835 | 815.91 | 726.71 | -89.85 | 0.4282 | -2.9220 | 0.2101 |
| M5 | 09:31 | -173.557 | -46.304 | 96.529 | 34.299 | 97.028 | 156.711 | 674.87 | 218.35 | -92.73 | 2.6690 | -1.5598 | 0.2318 |
| M6 | 09:35 | -223.422 | -27.661 | 58.706 | 58.411 | 100.692 | 175.804 | 750.00 | -538.71 | -95.02 | 1.2717 | -2.6828 | 0.1136 |

## touchoff\_0611.csv

[Open the file](inputs/touchoff_0611.csv) · CSV table, 1 KB

| # Stage B touch-off 2026-06-11 @08:05  ctrl UR10e  op: L. Stephens |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # plinth hole: 4   active TCP: NONE \[0 | 0 | 0 | 0 | 0 | 0\]   joints deg | XYZ mm in base | RX RY RZ rotation vector rad |   |   |   |   |   |   |
| # M2 and M4 under groundcover - not touched |   |   |   |   |   |   |   |   |   |   |   |   |   |
| point | time | J1 | J2 | J3 | J4 | J5 | J6 | TCP\_X | TCP\_Y | TCP\_Z | TCP\_RX | TCP\_RY | TCP\_RZ |
| M1 | 08:10 | -255.410 | -24.785 | 54.974 | 65.827 | 101.920 | -1.667 | 376.77 | -851.71 | 49.30 | -3.0100 | -0.4468 | 0.3337 |
| M3 | 08:15 | 77.135 | -147.051 | -67.799 | -61.639 | 82.983 | 52.391 | 426.18 | 1019.92 | 58.86 | 2.5892 | -1.6450 | 0.2358 |
| M5 | 08:21 | -172.976 | -42.153 | 90.798 | 46.314 | 96.106 | 157.952 | 677.39 | 246.44 | 57.77 | 2.5932 | -1.5173 | -0.0057 |
| M6 | 08:27 | -224.017 | -34.049 | 69.820 | 42.285 | 97.938 | -154.749 | 741.24 | -496.45 | 51.92 | -0.5371 | 3.0615 | -0.3899 |
