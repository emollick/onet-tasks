# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## O4420.nc

[Open the file](output/O4420.nc) · machine code (G-code), 5 KB

```
%
O4420 (SC-4417 REV C SEAMING CAM, S/N 2217, OP 20 TOP SIDE)
(WO-26-0918, 2026-09-11, VMC-2, 4140 PH 28-32 HRC)
(10 IN CHUCK, SJ-14 JAWS, G54. X0 Y0 BORE CENTRE, Z0 TOP FACE)
(CAM 0 LINE ON X+. SIZES ARE BEFORE PLATING, .0012 PER SIDE)
(T17 3/4 ROUGHER, A-11, D17 = .3994)
(T18 1/2 FINISHER, A-16, D18 = .2596 SEMI, D41 = .2496 FINISH)
(T18 ALSO D42 = .4800 FLOOR)
(T19 1/2 SPOT / CHAMFER, A-22, D19 = .0900)
(T20 23/64 DRILL, A-28)
(T21 5/16 DRILL, A-26)
(T22 1/4 END MILL, A-20, NO D)
(T23 .3750 REAMER, A-31)
(T24 3/8-16 TAP GH12, A-36)
G17 G20 G40 G49 G80 G90
G91 G28 Z0.
N1 T17 M6
G90 G54 G0 X-2.6881 Y-2.0818 S1600 M3
G43 H17 Z1. M8
Z.1
G1 Z-.31 F40.
F26.
M98 P4422
G0 Z.1
X2.9679 Y1.7656
G1 Z-.31 F40.
G41 D17 X1.9392 Y1.376 F26.
M98 P4421
G1 G40 X3.4361 Y.3451
G0 Z.1
X-2.6881 Y-2.0818
G1 Z-.617 F40.
F26.
M98 P4422
G0 Z.1
X2.9679 Y1.7656
G1 Z-.617 F40.
G41 D17 X1.9392 Y1.376 F26.
M98 P4421
G1 G40 X3.4361 Y.3451
G0 Z1. M9
G91 G28 Z0. M5
M1
N2 T19 M6
G90 G54 G0 X.5019 Y1.0762 S1800 M3
G43 H19 Z1. M8
G99 G82 X.5019 Y1.0762 Z-.195 R.1 P200 F6.
X1.1159 Y.4061
X1.0762 Y-.5019
X.4061 Y-1.1159
X-1.1159 Y-.4061
X-1.0762 Y.5019
X-.4061 Y1.1159
G80 G0 Z1. M9
G91 G28 Z0. M5
M1
N3 T20 M6
G90 G54 G0 X.5019 Y1.0762 S500 M3
G43 H20 Z1. M8
G99 G83 X.5019 Y1.0762 Z-1.63 R.1 Q.15 F2.5
X1.1159 Y.4061
X.4061 Y-1.1159
X-1.1159 Y-.4061
X-.4061 Y1.1159
G80 G0 Z1. M9
G91 G28 Z0. M5
M1
N4 T21 M6
G90 G54 G0 X-1.0762 Y.5019 S600 M3
G43 H21 Z1. M8
G99 G83 X-1.0762 Y.5019 Z-1.08 R.1 Q.15 F2.7
X1.0762 Y-.5019
G80 G0 Z1. M9
G91 G28 Z0. M5
M1
N5 T22 M6
G90 G54 G0 X.5019 Y1.0762 S4000 M3
G43 H22 Z1. M8
(TRUE THE TIMING HOLE TO .367 BEFORE REAMING)
Z.1
G1 Z-.7 F20.
M98 P4424
G0 Z.1
X1.1159 Y.4061
G1 Z-.332 F20.
M98 P4423
G0 Z.1
X.4061 Y-1.1159
G1 Z-.332 F20.
M98 P4423
G0 Z.1
X-1.1159 Y-.4061
G1 Z-.332 F20.
M98 P4423
G0 Z.1
X-.4061 Y1.1159
G1 Z-.332 F20.
M98 P4423
G0 Z.1
Z1. M9
G91 G28 Z0. M5
M1
N6 T23 M6
G90 G54 G0 X.5019 Y1.0762 S300 M3
G43 H23 Z1. M8
G99 G85 X.5019 Y1.0762 Z-1.58 R.1 F3.
G80 G0 Z1. M9
G91 G28 Z0. M5
M1
N7 T24 M6
G90 G54 G0 X-1.0762 Y.5019
G43 H24 Z1. M8
M29 S150
G99 G84 X-1.0762 Y.5019 Z-.95 R.2 F9.375
X1.0762 Y-.5019
G80 G0 Z1. M9
G91 G28 Z0. M5
M1
N8 T18 M6
G90 G54 G0 X-2.6881 Y-2.0818 S2600 M3
G43 H18 Z1. M8
Z.1
G1 Z-.625 F40.
F26.
M98 P4422
G0 Z.1
X2.9679 Y1.7656
G1 Z-.625 F40.
G41 D42 X1.9392 Y1.376 F26.
M98 P4421
G1 G40 X3.4361 Y.3451
X2.9679 Y1.7656
G41 D18 X1.9392 Y1.376 F20.
M98 P4421
G1 G40 X3.4361 Y.3451
G0 Z1. M9
G91 G28 Z0. M5
M0 (WALL BORE TO TRACK .9607, DEPTH .625. ADJUST WEAR)
N80 G90 G54 G0 X2.9679 Y1.7656 S2600 M3
G43 H18 Z1. M8
Z.1
G1 Z-.625 F40.
G41 D41 X1.9392 Y1.376 F24.
M98 P4421
G1 G40 X3.4361 Y.3451
G0 Z1. M9
G91 G28 Z0. M5
M1
N9 T19 M6
G90 G54 G0 X2.9679 Y1.7656 S5000 M3
G43 H19 Z1. M8
Z.1
G1 Z-.1 F40.
G41 D19 X1.9392 Y1.376 F20.
M98 P4421
G1 G40 X3.4361 Y.3451
G0 Z1.
(TIMING LINE)
X.965 Y0.
Z.1
G1 Z-.01 F5.
X1.535 F10.
G0 Z1. M9
G91 G28 Z0. M5
G28 Y0.
M30
O4421 (UPPER TRACK, G41 ON BEFORE CALL)
G3 X1.5906 Y.6024 I.2125 J-.5611
G2 X.8566 Y-1.4694 I-1.5906 J-.6024
X.811 Y-1.4953 I-1.2346 J2.1187
G3 X.7651 Y-1.5209 I8.2637 J-14.8991
X.7031 Y-1.5561 I2.1927 J-3.928
X.642 Y-1.5929 I1.0884 J-1.8774
X.5596 Y-1.6474 I.9934 J-1.5909
X.4804 Y-1.7064 I.9881 J-1.4096
X.4049 Y-1.7694 I1.123 J-1.4225
X.3326 Y-1.8359 I1.563 J-1.7725
X.2696 Y-1.898 I2.0887 J-2.181
X.208 Y-1.9613 I6.2424 J-6.141
G2 X.154 Y-2.0172 I-92.8811 J89.582
X.0994 Y-2.0725 I-2.5114 J2.4251
X.053 Y-2.1171 I-1.5934 J1.6103
X.0049 Y-2.1598 I-.8379 J.8955
X-.0361 Y-2.1925 I-.6207 J.7367
X-.0793 Y-2.2223 I-.3776 J.5015
X-.1233 Y-2.247 I-.2706 J.4302
X-.1698 Y-2.2663 I-.1643 J.33
X-.2119 Y-2.2776 I-.1094 J.3238
X-.2552 Y-2.2837 I-.0747 J.3725
X-.3039 Y-2.2851 I-.0372 J.4479
X-.3527 Y-2.2821 I.0173 J.6762
X-.4075 Y-2.275 I.0833 J.8559
X-.4618 Y-2.265 I.2432 J1.4789
X-.4772 Y-2.2619 I.357 J1.7776
X-.4926 Y-2.2586 I.453 J2.1508
X-1.5559 Y-1.7097 I.4926 J2.2586
X-1.668 Y-1.6001 I1.4882 J1.6346
X-1.7716 Y-1.4824 I1.4214 J1.3553
X-1.8878 Y-1.3229 I1.4697 J1.1926
X-1.9865 Y-1.1521 I1.5486 J1.0087
X-2.0695 Y-.9641 I1.6695 J.8492
X-2.132 Y-.7684 I1.8606 J.702
X-2.1748 Y-.5652 I2.0123 J.5298
X-2.1981 Y-.3588 I2.2825 J.3624
X-2.2034 Y-.1554 I2.4418 J.1656
X-2.1926 Y.0478 I2.7053 J-.0418
X-2.1654 Y.2586 I2.8025 J-.2547
X-2.1224 Y.4668 I2.8023 J-.4702
X-2.0802 Y.6193 I2.6708 J-.6567
X-2.0288 Y.7688 I2.3298 J-.7172
X-1.9979 Y.846 I2.1666 J-.823
X-1.9638 Y.9219 I1.6615 J-.7012
X-1.92 Y1.0065 I1.3489 J-.6444
X-1.87 Y1.0876 I.9727 J-.5435
X-1.8141 Y1.1624 I.8264 J-.5591
X-1.7511 Y1.2313 I.6848 J-.5631
X-1.6748 Y1.2981 I.6138 J-.6241
X-1.5915 Y1.356 I.5759 J-.7399
X-1.503 Y1.4047 I.5324 J-.8627
X-1.4104 Y1.4452 I.5459 J-1.1215
X-1.3135 Y1.4791 I.5192 J-1.3294
X-1.2146 Y1.5069 I.5894 J-1.9056
X-1.1139 Y1.5303 I.6099 J-2.3982
X-1.0123 Y1.5504 I.9146 J-4.3567
X-.9059 Y1.5693 I1.2836 J-6.9103
X-.7992 Y1.5873 I15.3382 J-90.2822
G3 X-.6799 Y1.6077 I-4.5542 J26.9997
X-.5607 Y1.6288 I-2.9132 J16.8176
X-.4654 Y1.6462 I-5.9107 J32.7386
G2 X-.37 Y1.6632 I1.9278 J-10.5098
X-.2913 Y1.6763 I.9255 J-5.3126
X-.2124 Y1.6875 I.3716 J-2.3371
X-.1987 Y1.6892 I.2414 J-1.9268
X-.1849 Y1.6908 I.2048 J-1.7337
X1.6371 Y.4614 I.1849 J-1.6908
G3 X2.3774 Y.0467 I.5775 J.1628
M99
O4422 (UPPER SIDE CLEARING LAPS)
G1 X-2.4876 Y-1.9265
G2 I2.416 J1.871
G1 X-2.4069 Y-1.864
G2 I2.2636 J1.753
G1 X-2.3262 Y-1.8015
G2 I2.1113 J1.635
G1 X-2.2455 Y-1.7391
G2 I1.9589 J1.5172
G1 X-2.6881 Y-2.0818
M99
O4423 (C BORE .5336, T22 CENTRE PATH)
G91 G3 X.142 I.071 J0. F8.
I-.142 J0.
X-.142 I-.071 J0.
G90
M99
O4424 (TIMING HOLE .3672, T22 CENTRE PATH)
G91 G3 X.0588 I.0294 J0. F5.
I-.0588 J0.
X-.0588 I-.0294 J0.
G90
M99
%
```

## O4430.nc

[Open the file](output/O4430.nc) · machine code (G-code), 4 KB

```
%
O4430 (SC-4417 REV C SEAMING CAM, S/N 2217, OP 30 LOWER SIDE)
(WO-26-0918, 2026-09-11, VMC-2, 4140 PH 28-32 HRC)
(FX-212, G55. X0 Y0 BORE POST, Z0 UPPER FACE, TOP FACE DOWN)
(TIMING PIN TAKEN AT 135.60 DEG, NOT 135.00. SWEEP THE PIN FIRST)
(CLAMP STUD IS 1.06 HIGH. ALL TRAVERSES AT Z1.5)
(T17 3/4 ROUGHER, A-11, D17 = .3994)
(T18 1/2 FINISHER, A-16, D18 = .2596 SEMI, D41 = .2496 FINISH)
(T18 ALSO D42 = .4800 FLOOR)
(T19 1/2 SPOT / CHAMFER, A-22, D19 = .0900)
G17 G20 G40 G49 G80 G90
G91 G28 Z0.
M0 (PIN SWEPT AT X-.8484 Y.8309 WITHIN .0005. IF NOT, STOP)
N1 T17 M6
G90 G55 G0 X3.1379 Y1.3091 S1600 M3
G43 H17 Z1.5 M8
Z.1
G1 Z-.31 F40.
F26.
M98 P4432
G0 Z1.5
X-2.1488 Y-2.6855
Z.1
G1 Z-.31 F40.
G41 D17 X-1.3223 Y-1.9597 F26.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
G0 Z1.5
X3.1379 Y1.3091
Z.1
G1 Z-.617 F40.
F26.
M98 P4432
G0 Z1.5
X-2.1488 Y-2.6855
Z.1
G1 Z-.617 F40.
G41 D17 X-1.3223 Y-1.9597 F26.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
G0 Z1.5 M9
G91 G28 Z0. M5
M1
N2 T18 M6
G90 G55 G0 X3.1379 Y1.3091 S2600 M3
G43 H18 Z1.5 M8
Z.1
G1 Z-.625 F40.
F26.
M98 P4432
G0 Z1.5
X-2.1488 Y-2.6855
Z.1
G1 Z-.625 F40.
G41 D42 X-1.3223 Y-1.9597 F26.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
X-2.1488 Y-2.6855
G41 D18 X-1.3223 Y-1.9597 F20.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
G0 Z1.5 M9
G91 G28 Z0. M5
M0 (X- SIDE, OD TO TRACK 1.1772 BY INDICATOR, DEPTH .625. ADJUST WEAR)
N20 G90 G55 G0 X-2.1488 Y-2.6855 S2600 M3
G43 H18 Z1.5 M8
Z.1
G1 Z-.625 F40.
G41 D41 X-1.3223 Y-1.9597 F24.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
G0 Z1.5 M9
G91 G28 Z0. M5
M1
N3 T19 M6
G90 G55 G0 X-2.1488 Y-2.6855 S5000 M3
G43 H19 Z1.5 M8
Z.1
G1 Z-.1 F40.
G41 D19 X-1.3223 Y-1.9597 F20.
M98 P4431
G1 G40 X-3.0849 Y-1.5208
G0 Z1.5 M9
G91 G28 Z0. M5
G28 Y0.
M30
O4431 (LOWER TRACK, G41 ON BEFORE CALL)
G3 X-1.2674 Y-1.113 I-.3959 J.4508
G2 X-1.0566 Y1.3147 I1.2674 J1.113
X-.9976 Y1.3604 I1.2465 J-1.5492
X-.9372 Y1.4045 I2.6189 J-3.5217
X-.8638 Y1.4566 I4.9215 J-6.859
G3 X-.7901 Y1.5085 I-13.1998 J18.8167
X-.6952 Y1.5765 I-6.0489 J8.5484
X-.6011 Y1.6457 I-4.6859 J6.4703
X-.5125 Y1.7126 I-5.9598 J7.9821
G2 X-.4242 Y1.78 I301.4359 J-394.4131
X-.3449 Y1.8402 I8.1435 J-10.6575
X-.2645 Y1.8991 I2.4452 J-3.2521
X-.1894 Y1.951 I1.6893 J-2.3641
X-.1122 Y1.9998 I.9882 J-1.4785
X-.0349 Y2.0427 I.7466 J-1.2535
X.0453 Y2.08 I.4853 J-.939
X.1249 Y2.1089 I.3556 J-.8559
X.2069 Y2.1296 I.2329 J-.7491
X.2937 Y2.1415 I.1457 J-.741
X.3813 Y2.1435 I.0617 J-.7883
X.4691 Y2.1361 I-.0282 J-.8584
X.5559 Y2.1206 I-.147 J-1.0754
X.6425 Y2.0983 I-.2719 J-1.2349
X.7276 Y2.0709 I-.509 J-1.7255
X.8268 Y2.0334 I-.7309 J-2.0846
X.9242 Y1.9917 I-1.0483 J-2.5844
X1.0621 Y1.9254 I-1.2439 J-2.7629
X1.1966 Y1.8523 I-1.4707 J-2.8671
X1.3291 Y1.7718 I-1.541 J-2.685
X1.457 Y1.6842 I-1.4347 J-2.232
X1.5834 Y1.5855 I-1.4126 J-1.9389
X1.7021 Y1.4778 I-1.2776 J-1.5274
X1.8054 Y1.3674 I-1.2942 J-1.3148
X1.899 Y1.2487 I-1.2882 J-1.1118
X1.9742 Y1.1345 I-1.3757 J-.988
X2.0403 Y1.0149 I-1.5677 J-.9442
X2.0686 Y.9563 I-1.7452 J-.8796
X2.0951 Y.8968 I-1.9915 J-.9233
X2.2456 Y-.3889 I-2.0951 J-.8968
X2.236 Y-.4399 I-1.8388 J.319
X2.2244 Y-.4903 I-.8971 J.1803
X2.2096 Y-.539 I-.6554 J.1723
X2.1903 Y-.586 I-.4118 J.1415
X2.1672 Y-.6274 I-.346 J.1661
X2.1392 Y-.6657 I-.3292 J.2114
X2.1005 Y-.7067 I-.3403 J.2824
X2.0574 Y-.7432 I-.4106 J.4409
X2.007 Y-.7788 I-.4374 J.5661
X1.9541 Y-.8105 I-.554 J.8639
X1.8894 Y-.8443 I-.6153 J1.0988
X1.8233 Y-.8751 I-.9525 J1.9592
X1.7492 Y-.907 I-1.3324 J2.9916
X1.6747 Y-.938 I-52.3209 J125.7164
G3 X1.5971 Y-.9708 I2.8942 J-6.9617
X1.5202 Y-1.0052 I1.0371 J-2.4201
X1.4379 Y-1.0459 I.8721 J-1.8673
X1.3578 Y-1.0907 I.7422 J-1.4203
X1.2823 Y-1.1389 I.7896 J-1.3206
X1.2095 Y-1.1912 I.9707 J-1.428
X1.1598 Y-1.2301 I1.2338 J-1.6266
X1.1109 Y-1.2701 I3.2496 J-4.02
X1.0839 Y-1.2925 I213.1711 J-257.2005
G2 X1.0566 Y-1.3147 I-1.4765 J1.7837
X-1.3596 Y-.9983 I-1.0566 J1.3147
G3 X-2.1983 Y-.8698 I-.4836 J-.3551
M99
O4432 (LOWER SIDE CLEARING LAPS)
G1 X2.8859 Y1.204
G2 I-2.8096 J-1.1722
G1 X2.7739 Y1.1573
G2 I-2.6212 J-1.0936
G1 X2.6618 Y1.1105
G2 I-2.4328 J-1.015
G1 X2.5498 Y1.0638
G2 I-2.2445 J-.9364
G1 X3.1379 Y1.3091
M99
%
```

## SC-4417\_setup\_sheet.pdf

[Open the file](output/SC-4417_setup_sheet.pdf) · PDF, 25 KB

```
--- page 1 of 4 ---
Setup sheet, SC-4417 Rev C, WO-26-0918, O4420 and O4430. Inches.
Page 1 of 4
SETUP SHEET: SEAMING CAM SC-4417 REV C, OPERATIONS 20 AND 30
Work order
WO-26-0918, Comal Valley Salsa, head S/N 2217
Machine
VMC-2, Tuesday 15 September 2026
Quantity
2 (blanks 1 and 2). Blank 3 is for setup trouble only
Operator
M. Alvarado
Programs
O4420 (Op 20), O4430 (Op 30). 9,706 characters together,
18,000 free
Prepared by /
date
STOP: the scan of the old cam shows the FX-212 timing pin at 135.60°, not 135.00° as drawn. O4430 is written for 135.60°. The
pin was replaced in November 2022 and its position has not been recorded since. Sweep it before any lower track is cut (page 3), on
Monday if possible. If it does not read X-.8484 Y.8309 within .0005, do not run O4430.
Order of work
1
Sweep the pin (page 3). Load both programs. Load T17 to T24 and set the offsets below. Pockets 1 to 16 stay as they are.
2
First cam, Op 20, with O4420. Single block and reduced rapid for the first run: the programs are checked on the computer, not yet
on the machine.
3
First cam, Op 30, with O4430. Then to Ms. Reed for both tracks and the timing of lower to upper.
4
Second cam, Op 20, can run while the first is on the CMM. Hold its Op 30 until she has passed the first.
Tools, pockets 17 to 24 (H number = T number)
T
Crib
assy
Tool
Meas.
dia.
Project.
Used in
rpm
Feed in/min
Work
17
A-11
3/4 roughing end mill, carbide,
R.030
.7488
1.50
20, 30
1600
26
Rough to Z-.31 and Z-.617
18
A-16
1/2 finishing end mill, R.030, slim
shrink holder
.4992
1.00
20, 30
2600
26 / 20 / 24
Floor, semi-finish, finish track
19
A-22
1/2 90° spot / chamfer tool
.500
1.60
20, 30
1800 /
5000
6 / 20
Spot holes, track edge, timing line
20
A-28
23/64 drill
.3594
3.10
20
500
2.5
4 bolt holes thru, timing hole pilot
21
A-26
5/16 drill
.3125
3.00
20
600
2.7
2 tap drill holes, Z-1.08
22
A-20
1/4 end mill, square
.2496
1.00
20
4000
8 / 5
4 counterbores, true timing hole
23
A-31
.3750 chucking reamer
.3751
3.20
20
300
3
Timing hole
24
A-36
3/8-16 tap, GH12, mod. bottoming
3/8-16
2.50
20
150
9.375
2 tapped holes, rigid, Z-.95
Keep A-15 (ER32 nut) out of T18: the nut would strike the clamp washer in Op 30. Keep A-34 and A-35 (GH5) out of T24: the thread
would be too tight after plating.
Offset values
Offset
Value (radius)
Meaning
If a size is off
D17
.3994
T17 radius .3744 + .025 stock
Leave
D42
.4800
T18 floor pass, not a tool radius
Leave
D18
.2596
T18 radius .2496 + .010 stock (semi-finish)
Leave
D41
.2496
T18 radius, finish pass, both tracks
Track: correct in D41 wear only
D19
.0900
T19 chamfer setting at Z-.100, gives .015 x 45°
+.005 makes the chamfer .005 smaller
H17 to H24
Set at the machine
Tool lengths, Z0 as given for each setup. T20 to T22 use no
D
Step depth: correct in H18 wear
H17
H18
H19
H20
H21
H22
H23
H24

--- page 2 of 4 ---
Setup sheet, SC-4417 Rev C, WO-26-0918, O4420 and O4430. Inches.
Page 2 of 4
OPERATION 20: TOP SIDE, O4420, G54
Workholding and zero
1
10 in 3-jaw chuck, soft jaws SJ-14, bored 5.750 x .50 deep. Blank
on the jaw step, top face up. Any rotation before clamping: the
program puts the 0° line on X+.
2
Jaw tops are at Z-.998, .373 below the deepest track cut.
3
X0 Y0 bore centre, indicated. Z0 top face of the blank.
4
The through drills and the reamer pass below the part by .13 at
most. 1.00 is open under it.
5
No traverse hazards above the face in this setup. Clearance plane
is Z1.0.
Order
N1 T17 rough. N2 T19 spot. N3 T20 drill. N4 T21 drill. N5 T22 true
timing hole, counterbore. N6 T23 ream. N7 T24 tap. N8 T18 floor and
semi-finish, M0 to measure, N80 T18 finish. N9 T19 chamfer and
timing line.
timing line
timing hole 65°
UPPER
TRACK
X0 Y0
X+
At the M0 stop (T18 has left .010 on the track)
1
Measure the wall from bore to track with a ball-anvil micrometer, on the dwell. The dwell runs from 60° below X+ round through X+
to 96°, so anywhere on the X+ side is good.
2
Target .9607. If it reads large by e, put -e in D41 wear; if small, +e. Measure the depth of the step, target .625, and correct in H18
wear.
3
Press start. The finish pass follows. To cut the finish again: Z home, T18 in the spindle, start at N80.
Sizes to check at the machine, Op 20
Feature
Size to hold now, before plating
After plating (drawing)
How
Upper track, wall bore to track on
the dwell
.9507 ±.001 (radius 1.7008)
Radius 1.7020, profile ±.0015
Ball-anvil micrometer. Full track at Op
50
Upper track depth from top face
.625 ±.003
.625 ±.003 (no change)
Depth micrometer
Timing hole
.3750 to .3755
Masked, no change
Gage pins .3750 go, .3756 no-go
4 bolt holes
.3468 to .3640
.344 to .362
Gage pins
4 counterbores
.5238 to .5430 dia., .322 to .342 deep
.531 ±.010 x .332 ±.010
Caliper, depth micrometer
2 tapped holes 3/8-16
GH12 tap, oversize on purpose. .75 full
thread min.
3/8-16 UNC-2B
2B GO gage must enter. NO-GO may
enter too before plating: not a reject.
Final gage at Op 70
Track edge chamfer
.015 ±.005
.015 x 45°
Visual, scale
Timing line
.010 deep, R.95 to R1.55
.010 deep
Visual
Before the part leaves: blow out the holes, stone the top face flat (the timing line raises a burr and the face sits on the FX-212 pad
next), and write the blank number on the part.

--- page 3 of 4 ---
Setup sheet, SC-4417 Rev C, WO-26-0918, O4420 and O4430. Inches.
Page 3 of 4
OPERATION 30: LOWER SIDE, O4430, G55
Workholding and zero
1
Fixture FX-212, keyed to X. Part turned over, top face down on
the pad, bore on the post, timing hole on the pin.
2
X0 Y0 centre of the bore post. Z0 upper face of the part, that is the
bottom face of the cam.
3
2.50 washer and 1-1/8 nut. FX-212 gives no torque. Suggested:
100 lb-ft (3/4 thread assumed, confirm at the fixture). Draw a
witness line across washer, part and pad, and check it after the
first roughing pass.
4
The stud stands 1.06 above the part. All traverses are at Z1.5.
Do not jog across the middle at Z1.0.
Order
M0 pin reminder. N1 T17 rough. N2 T18 floor and semi-finish, M0 to
measure, N20 T18 finish. N3 T19 chamfer.
pin 135.60°
LOWER TRACK
washer 2.50
indicate here
X+
Sweep the timing pin first, with no part on the fixture
1
Indicate the bore post and confirm G55 X0 Y0.
2
Coaxial indicator in the empty spindle. Move to G55 X-.8484 Y.8309, above the pin. Sweep the pin and move X and Y until it runs
true. Write down X and Y.
3
The gap between pin and post is .25 and the post stands higher. If the indicator will not pass, set the first cam on the fixture after
Op 20, washer off, and sweep its timing hole instead. The limits are the same.
4
Compare with the table and act on it. Angle = 180° - arctan(Y / X), signs dropped.
Pin reads
X
Y
Action
Where O4430 expects it, 135.60°
-.8484
.8309
Within .0005 in X and Y: run O4430
On the fixture drawing, 135.00°
-.8397
.8397
Do not run O4430
Anywhere else
Do not run O4430. Return X and Y to programming: the program is
reissued for the true angle
Reading taken
By / date:
Do not move or replace the pin before this job. O4430 depends on where it is now. O4420 does not use the pin and can run in any
case.
At the M0 stop (T18 has left .010 on the track)
1
Test indicator on a magnetic base on the spindle head. T18 stays in the spindle, spindle still. Work at Y0 on the X- side. Zero on
the flange OD, lift, move in to the track and zero again. The X travel is the width of the step. The dwell covers the whole X- side.
2
Target 1.1772 (blank 1 OD 5.7478, blank 2 OD 5.7475). If it reads small by e the track is large: put -e in D41 wear. The wear value
proved on the upper track should already be right.
3
Take the indicator off, then press start. To cut the finish again: Z home, T18 in the spindle, start at N20.
Sizes to check at the machine, Op 30
Feature
Size to hold now, before plating
After plating (drawing)
How
Lower track, flange OD to track
on X-
1.1872 ±.001 (radius 1.6867)
Radius 1.6879, profile
±.0015
Indicator and X travel. Full track at
Op 50
Lower track depth from upper
face
.625 ±.003
Sets the flange thickness
Depth micrometer
Flange thickness
.2477 blank 1, .2475 blank 2. Limits .2430
to .2522
.250 ±.005
Micrometer
Track edge chamfer
.015 ±.005
.015 x 45°
Visual, scale

--- page 4 of 4 ---
Setup sheet, SC-4417 Rev C, WO-26-0918, O4420 and O4430. Inches.
Page 4 of 4
EXPECTED RUN TIME
Tool
Op 20, O4420
Op 30, O4430
T17 rough
7.2 min
7.2 min
T19 spot / chamfer
1.9 min
1.1 min
T20 drill 23/64
4.6 min
-
T21 drill 5/16
1.4 min
-
T22 true hole, counterbores
1.2 min
-
T23 ream
1.4 min
-
T24 tap
0.8 min
-
T18 floor, semi, finish
5.5 min
5.4 min
Program time per cam
24 min
14 min
Two cams on both sides: about 75 minutes of program time. Loading, the M0 measurements and the careful first run are on top of this.
The times are calculated from the programs with rapids taken at 400 in/min and 12 seconds per tool change. Both are assumed, as
the data sheet does not give them.
NOTES FOR THE RUN
1
All sizes in the programs are before plating. The tracks are cut .0012 under the finished surface.
2
The flange edge is left sharp at the OD after both operations. Break it .005 to .015 at the bench, Op 40. Do not touch the track
surfaces with a file.
3
Chips: clear the step after T17 each time. The finish pass must not recut them.
4
No steps or witness marks are allowed on the track. The finish pass enters and leaves on an arc, on the dwell. If a mark can be
felt, stop and show it to Ms. Reed before the next part.
5
At the end all eight tools come out of pockets 17 to 24. The base job returns on Wednesday 16 September.
HOLE POSITIONS, OP 20 (G54, ON 2.375 B.C.)
Hole
Angle from X+
X
Y
Bolt hole and counterbore
20°
1.1159
.4061
Timing hole
65°
.5019
1.0762
Bolt hole and counterbore
110°
-.4061
1.1159
Tapped hole
155°
-1.0762
.5019
Bolt hole and counterbore
200°
-1.1159
-.4061
Bolt hole and counterbore
290°
.4061
-1.1159
Tapped hole
335°
1.0762
-.5019
```

## SC-4417\_track\_check\_table.xlsx

[Open the file](output/SC-4417_track_check_table.xlsx) · Excel workbook, 13 KB

**Sheet: Track check**

| Track check table, SC-4417 Rev C seaming cam, head S/N 2217 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WO-26-0918. For F. Reed, inspection. Radius from the bore axis to the track surface, inches. |   |   |   |   |   |   |
| Angles as in scan INS-26-0611: 0 = centre of timing hole, counter-clockwise as the CMM sees the part. |   |   |   |   |   |   |
| UPPER track: part TOP face up. LOWER track: part turned over, TOP face down. |   |   |   |   |   |   |
| As machined = before plating (Op 50). After plating = .0012 nickel per surface, middle of the .0010 to .0014 band (Op 70). |   |   |   |   |   |   |
|   | UPPER track, 1st op |   |   | LOWER track, 2nd op |   |   |
| Angle from timing hole, deg | As machined | After plating | Limit on radius, ± | As machined | After plating | Limit on radius, ± |
| 0 | 1.7008 | 1.702 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 10 | 1.7008 | 1.702 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 20 | 1.7008 | 1.702 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 30 | 1.7008 | 1.702 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 40 | 1.7086 | 1.7098 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 50 | 1.7617 | 1.7629 | 0.0016 | 1.6867 | 1.6879 | 0.0015 |
| 60 | 1.8774 | 1.8788 | 0.0016 | 1.6867 | 1.6879 | 0.0015 |
| 70 | 2.0297 | 2.031 | 0.0016 | 1.6867 | 1.6879 | 0.0015 |
| 80 | 2.1414 | 2.1427 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 90 | 2.1694 | 2.1706 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 100 | 2.1712 | 2.1724 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 110 | 2.1843 | 2.1855 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 120 | 2.2121 | 2.2133 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 130 | 2.2486 | 2.2498 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 140 | 2.2831 | 2.2843 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 150 | 2.3052 | 2.3064 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 160 | 2.3116 | 2.3128 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 170 | 2.3117 | 2.3129 | 0.0015 | 1.6867 | 1.6879 | 0.0015 |
| 180 | 2.3117 | 2.3129 | 0.0015 | 1.6983 | 1.6995 | 0.0015 |
| 190 | 2.3117 | 2.3129 | 0.0015 | 1.8051 | 1.8065 | 0.0017 |
| 200 | 2.2835 | 2.2848 | 0.0016 | 2.0598 | 2.0613 | 0.002 |
| 210 | 2.0035 | 2.0051 | 0.002 | 2.2712 | 2.2724 | 0.0015 |
| 220 | 1.7824 | 1.7837 | 0.0016 | 2.279 | 2.2802 | 0.0015 |
| 230 | 1.7057 | 1.7069 | 0.0015 | 2.279 | 2.2802 | 0.0015 |
| 240 | 1.7008 | 1.702 | 0.0015 | 2.279 | 2.2802 | 0.0015 |
| 250 | 1.7008 | 1.702 | 0.0015 | 2.2789 | 2.2801 | 0.0015 |
| 260 | 1.7008 | 1.702 | 0.0015 | 2.2684 | 2.2696 | 0.0015 |
| 270 | 1.7008 | 1.702 | 0.0015 | 2.2388 | 2.24 | 0.0015 |
| 280 | 1.7008 | 1.702 | 0.0015 | 2.2086 | 2.2098 | 0.0015 |
| 290 | 1.7008 | 1.702 | 0.0015 | 2.1955 | 2.1967 | 0.0015 |
| 300 | 1.7008 | 1.702 | 0.0015 | 2.1918 | 2.193 | 0.0015 |
| 310 | 1.7008 | 1.702 | 0.0015 | 2.126 | 2.1272 | 0.0016 |
| 320 | 1.7008 | 1.702 | 0.0015 | 1.9592 | 1.9605 | 0.0017 |
| 330 | 1.7008 | 1.702 | 0.0015 | 1.8005 | 1.8018 | 0.0016 |
| 340 | 1.7008 | 1.702 | 0.0015 | 1.7123 | 1.7135 | 0.0015 |
| 350 | 1.7008 | 1.702 | 0.0015 | 1.6872 | 1.6884 | 0.0015 |
| Limit on radius is the drawing profile tolerance, ±.0015 square to the surface, turned into a limit along the radius. It opens on the steep flanks. |   |   |   |   |   |   |
| Lower to upper timing is ±.10° (drawing note 5). Read it on the flanks: upper 40-80 and 200-230, lower 180-210 and 310-340. |   |   |   |   |   |   |
| On the steepest flanks a .10° shift moves the radius about .003, so the profile limit is the tighter one there, about .06°. A shift gives opposite signs on the two flanks of a lobe; a size error gives the same sign all round. |   |   |   |   |   |   |

**Sheet: Against old cam**

| New cam after plating against the old cam scan, INS-26-0611 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same angles and same part attitudes as the first sheet. For information, not for acceptance: the two cams are not meant to match. |   |   |   |   |   |   |
| Upper: new follower size and new lever positions raise the dwell about .013 and shift the flanks. Larger differences on the lobes are mostly wear on the old cam. |   |   |   |   |   |   |
| Lower: new follower size and lever positions change the dwell by less than .001. The flanks move because of these, the Rev C roll away (L5 ends at 345, was 340), and because the old cam was cut .60° off its timing hole (see release memorandum). |   |   |   |   |   |   |
|   | UPPER track, 1st op |   |   | LOWER track, 2nd op |   |   |
| Angle from timing hole, deg | New, after plating | Old cam, scanned | New minus old | New, after plating | Old cam, scanned | New minus old |
| 0 | 1.702 | 1.6886 | 0.0134 | 1.6879 | 1.6884 | -0.0005 |
| 10 | 1.702 | 1.6888 | 0.0132 | 1.6879 | 1.6884 | -0.0005 |
| 20 | 1.702 | 1.6886 | 0.0134 | 1.6879 | 1.6887 | -0.0008 |
| 30 | 1.702 | 1.6883 | 0.0137 | 1.6879 | 1.6889 | -0.001 |
| 40 | 1.7098 | 1.6968 | 0.013 | 1.6879 | 1.6885 | -0.0006 |
| 50 | 1.7629 | 1.7503 | 0.0126 | 1.6879 | 1.6885 | -0.0006 |
| 60 | 1.8788 | 1.8662 | 0.0126 | 1.6879 | 1.6887 | -0.0008 |
| 70 | 2.031 | 2.0191 | 0.0119 | 1.6879 | 1.6887 | -0.0008 |
| 80 | 2.1427 | 2.1302 | 0.0125 | 1.6879 | 1.6883 | -0.0004 |
| 90 | 2.1706 | 2.1573 | 0.0133 | 1.6879 | 1.6883 | -0.0004 |
| 100 | 2.1724 | 2.1581 | 0.0143 | 1.6879 | 1.6885 | -0.0006 |
| 110 | 2.1855 | 2.1713 | 0.0142 | 1.6879 | 1.6886 | -0.0007 |
| 120 | 2.2133 | 2.1988 | 0.0145 | 1.6879 | 1.6887 | -0.0008 |
| 130 | 2.2498 | 2.2354 | 0.0144 | 1.6879 | 1.6886 | -0.0007 |
| 140 | 2.2843 | 2.2702 | 0.0141 | 1.6879 | 1.6886 | -0.0007 |
| 150 | 2.3064 | 2.2914 | 0.015 | 1.6879 | 1.6885 | -0.0006 |
| 160 | 2.3128 | 2.2959 | 0.0169 | 1.6879 | 1.6886 | -0.0007 |
| 170 | 2.3129 | 2.2961 | 0.0168 | 1.6879 | 1.6887 | -0.0008 |
| 180 | 2.3129 | 2.299 | 0.0139 | 1.6995 | 1.6895 | 0.01 |
| 190 | 2.3129 | 2.3 | 0.0129 | 1.8065 | 1.7574 | 0.0491 |
| 200 | 2.2848 | 2.2699 | 0.0149 | 2.0613 | 1.9944 | 0.0669 |
| 210 | 2.0051 | 1.9864 | 0.0187 | 2.2724 | 2.2719 | 0.0005 |
| 220 | 1.7837 | 1.7684 | 0.0153 | 2.2802 | 2.2805 | -0.0003 |
| 230 | 1.7069 | 1.693 | 0.0139 | 2.2802 | 2.2794 | 0.0008 |
| 240 | 1.702 | 1.6887 | 0.0133 | 2.2802 | 2.276 | 0.0042 |
| 250 | 1.702 | 1.6888 | 0.0132 | 2.2801 | 2.2756 | 0.0045 |
| 260 | 1.702 | 1.6886 | 0.0134 | 2.2696 | 2.2662 | 0.0034 |
| 270 | 1.702 | 1.6883 | 0.0137 | 2.24 | 2.2367 | 0.0033 |
| 280 | 1.702 | 1.6886 | 0.0134 | 2.2098 | 2.2076 | 0.0022 |
| 290 | 1.702 | 1.6888 | 0.0132 | 2.1967 | 2.1964 | 0.0003 |
| 300 | 1.702 | 1.6885 | 0.0135 | 2.193 | 2.1922 | 0.0008 |
| 310 | 1.702 | 1.6886 | 0.0134 | 2.1272 | 2.1191 | 0.0081 |
| 320 | 1.702 | 1.6887 | 0.0133 | 1.9605 | 1.9485 | 0.012 |
| 330 | 1.702 | 1.6886 | 0.0134 | 1.8018 | 1.794 | 0.0078 |
| 340 | 1.702 | 1.6887 | 0.0133 | 1.7135 | 1.7112 | 0.0023 |
| 350 | 1.702 | 1.6887 | 0.0133 | 1.6884 | 1.6888 | -0.0004 |

## WO-26-0918\_release\_memo.docx

[Open the file](output/WO-26-0918_release_memo.docx) · Word document, 38 KB

**RELEASE MEMORANDUM**

**To:** Winona Ramos  
**From:**  
**Date:** 11 September 2026  
**Re:** WO-26-0918, seaming cam SC-4417 Rev C for head S/N 2217, programs O4420 and O4430

**O4420 (top side) can be released now. Please hold O4430 (lower side) until the timing pin in fixture FX-212 has been measured.** The pin appears to be .60° from its drawing position. O4430 allows for this, but the figure comes from the old cam and not from the fixture.

##### The pin

The pin was replaced after the crash of November 2022, and no position has been recorded since. The old cam was made in May 2023. Ms. Reed’s scan shows its upper track correct to the timing hole and its lower track .60° late. Mr. Stallworth found the same on the head, a little over half a degree, and put it down to wear. The lobes are worn, but wear does not move both flanks the same way. A pin at 135.60° instead of 135.00° explains it. With a program written for 135.00°, both new cams would have the same fault and be scrap.

##### How the tracks were generated

By calculation, from timing chart TC-4417 Rev C, the after-rebuild mean lever positions for S/N 2217, and the 22 mm followers now fitted (.8661, not .875). The tracks are cut .0012 small for the nickel. They are programmed as joined arcs with no flats. This cam suits head 2217 only.

##### How the programs were checked

All checks were on the computer. Nothing has been run on the machine, so the first cam should go in single block. Speeds and feeds are normal practice for this steel and these cutters.

- The same calculation with the Rev B chart and drawing dimensions matches the scan of the old cam to about .0002 away from the worn lobes, once the .60° is allowed for.

- A separate reading of the finished program files puts both tracks within .00015 of the calculated curve (.0002 allowed). Rolling the follower round the cut shape gives the lever swing on the chart within .002°.

- A cutting simulation shows no gouge, no rapid move into metal, and no contact with the jaws or the clamp.

- The two programs take 9,706 of the 18,000 characters free, and use only functions the control has.

##### To be settled

| **What**                                                                                                                                                                                                                                                             | **Who**           | **When**                                  |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-------------------------------------------|
| Sweep the FX-212 pin. It must read X-.8484 Y.8309 within .0005 from the bore post. If not, O4430 must be reissued for the true angle. The pin must not be moved before this job.                                                                                     | M. Alvarado       | Monday 14 Sept., before O4430 is released |
| First cam to the CMM after Op 30, before the second cam’s lower track is cut. Inspection is planned for Wednesday, so this needs your agreement.                                                                                                                     | F. Reed           | Tuesday 15 Sept., during the run          |
| Plating order to state .0010 to .0014 per surface, aim .0012 (Rev C; it was .0008 to .0012), with only the bore and timing hole masked. The tapped holes are cut oversize (GH12 tap) for this. Before plating, a 2B NO-GO gage may enter them; that is not a reject. | D. Allen, F. Reed | Before 17 Sept.                           |
| Clamp nut torque on FX-212 is not recorded. I have suggested 100 lb-ft.                                                                                                                                                                                              | M. Alvarado       | Before Op 30                              |
| Other cams with a lower track cut on FX-212 since November 2022 may have the same timing error.                                                                                                                                                                      | Your decision     | After this job                            |
