# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## First\_Piece\_26-0187-1.xlsx

[Open the file](inputs/First_Piece_26-0187-1.xlsx) · Excel workbook, 7 KB

**Sheet: FPI 26-0187-1**

| FIRST PIECE INSPECTION - LATHE OPS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job | 26-0187 |   | Part | TRP-4127 Rev D |   | Piece | 1 of 6 |
| Ops checked | 10, 20 |   | Inspector | B. Hernandez |   | Date | 2026-02-17 |
| Condition | As machined, not plated |   | Temp | 68 F |   |   |   |
| # | Print zone | Characteristic | Print | Measured | Gage | Result | Remark |
| 1 | Sh 1 | Overall length | 3.750 | 3.7503 | Height gage | OK |   |
| 2 | Sh 1 | Hub length | 2.250 | 2.2496 | Height gage | OK |   |
| 3 | Sh 1 | Flange thickness | 1.000 | 1.0005 | Mic | OK |   |
| 4 | Sh 1 | Pilot length | .500 | .5001 | Depth mic | OK |   |
| 5 | Sh 1 | Hub OD | 5.500 | 5.4996 | Mic | OK |   |
| 6 | Sh 1 | Flange OD | 9.000 | 8.9998 | Mic | OK |   |
| 7 | Sh 1 | Bearing bore | 110 H7 | 4.3315 | Bore gage | OK | in the middle of H7 |
| 8 | Sh 1 | Bearing bore depth | 1.500 +/-.003 | 1.5002 | Depth mic | OK |   |
| 9 | Sh 1 | Runout bearing bore to A-B | .002 | .0007 | Indicator | OK |   |
| 10 | Sh 1 | Cavity dia | 3.875 | 3.8752 | Bore gage | OK |   |
| 11 | Sh 1 | Cavity depth | 1.875 | 1.8748 | Depth mic | OK |   |
| 12 | Sh 1 | Seal bore | 2.835 +/-.001 | 2.8373 | Bore gage | REJECT | .0013 over high limit |
| 13 | Sh 1 | Seal bore depth | 2.275 | 2.2753 | Depth mic | OK |   |
| 14 | Sh 1 | Thru bore | 2.250 | 2.2504 | Bore gage | OK |   |
| 15 | Sh 3 D | Ring groove width | .1635 +.005/-.000 | .1681 | Groove gage | OK |   |
| 16 | Sh 3 D | Ring groove dia | 4.488 | 4.4901 | Groove gage | OK |   |
| 17 | Sh 3 D | Ring groove location | .432 +/-.003 | .4321 | CMM | OK |   |
| 18 | Sh 1 | Pilot OD | 6.0000 +.0000/-.0020 | 5.9966 | Mic | REJECT | .0014 under low limit |
| 19 | Sh 3 E | O-ring groove dia | 5.776 +/-.003 | 5.7739 | Groove mic | OK |   |
| 20 | Sh 3 E | O-ring groove width | .187 +.005/-.000 | .1881 | Groove gage | OK |   |
| 21 | Sh 3 E | O-ring groove location | .150 | .1499 | CMM | OK |   |
| 22 | Sh 3 E | Pilot lead | 20 deg x .12 | .13 | Comparator | OK |   |
| 23 | Sh 3 E | Pilot corner | R.02 max |   | Visual | OK |   |
| 24 | Sh 3 F | Hub cone | 30 deg |   | Visual | OK |   |
| 25 | Sh 3 F | Hub fillet | R.125 +/-.010 |   | Visual | OK | smooth, no step |
| 26 | Sh 3 G | 2-1/2-8 NPT | L1 plug |   | UT-G-077 | N/C | gage at cal lab, due back 2-25 |
| 27 | Sh 3 G | Bore behind thread | 2.593 | 2.5930 | Bore gage | OK |   |
| 28 | Sh 3 G | Mouth csk | 2.88 x 90 | 2.88 | Comparator | OK |   |
| 29 | Sh 1 | Finish, bearing bore | 32 | 22 | Profilometer | OK |   |
| 30 | Sh 1 | Finish, pilot | 63 | 48 | Profilometer | OK |   |
| Disposition | HOLD. 2 rejects, #12 and #18. All else checked OK to print. BH |   |   |   |   |   |   |
| Question for programming | Is the seal bore / pilot a program size or an offset? |   |   |   |   |   |   |

## O4121.NC

[Open the file](inputs/O4121.NC) · machine code (G-code), 2 KB

```
%
O4121(TRP-4127 OP10)
(UPPER TABLE PUMP - L2 - FANUC 0I-TD)
(PART TRP-4127 BEARING CARRIER  DWG REV D)
(OP10 DRIVE END   Z0 = FINISHED HUB FACE)
(STOCK 9.25 DIA X 4.00  ASTM A536 65-45-12)
(POSTED BM 02-09-26)
N5 G20 G18 G40 G80 G97 G99
N10 G28 U0 W0
(T1 CNMG-432 ROUGH FACE AND TURN)
N15 G50 S1600
N20 T0101
N25 G96 S480 M3
N30 G0 X9.45 Z.06 M8
N35 G1 X-.06 F.012
N40 G0 X9.45 Z.12
N45 Z.005
N50 G1 X-.06 F.012
N55 G0 X9.45 Z.1
N60 G71 U.1 R.03
N65 G71 P70 Q115 U.04 W.005 F.014
N70 G0 X5.18
N75 G1 Z0 F.006
N80 X5.38
N85 X5.5 Z-.06
N90 Z-1.95
N95 X5.7742 Z-2.1875
N100 G2 X5.9907 Z-2.25 R.125
N105 G1 X8.94
N110 X9.06 Z-2.31
N115 X9.45
N120 G0 X10. Z3. M9
N125 G28 U0 W0
N130 T0100
N135 M1
(T5 2.000 INSERT DRILL)
N140 G50 S1600
N145 T0505
N150 G97 S900 M3
N155 G0 X0 Z.2 M8
N160 G1 Z-4.1 F.005
N165 G0 Z.2
N170 G0 Z3. M9
N175 G28 U0 W0
N180 T0500
N185 M1
(T6 CCMT-32.52 ROUGH BORE)
N190 G50 S1600
N195 T0606
N200 G96 S420 M3
N205 G0 X1.95 Z.1 M8
N210 G71 U.08 R.02
N215 G71 P220 Q285 U-.03 W.005 F.009
N220 G0 X4.4914
N225 G1 Z0 F.003
N230 X4.3914
N235 X4.3314 Z-.03
N240 Z-1.5
N245 X3.875
N250 Z-1.875
N255 X2.8972
N260 X2.8372 Z-1.905
N265 Z-2.275
N270 X2.29
N275 X2.25 Z-2.295
N280 Z-2.6
N285 X2.1
N290 G0 Z3. M9
N295 G28 U0 W0
N300 T0600
N305 M1
(T2 DNMG-431 FINISH TURN)
N310 G50 S1600
N315 T0202
N320 G96 S650 M3
N325 G0 X5.7 Z.1 M8
N330 G1 Z0 F.01
N335 X1.9 F.005
N340 G0 Z.1
N345 X9.45
N350 G42 G0 X9.4 Z.08
N355 G70 P70 Q115 F.005
N360 G40 G0 X10. Z.3
N365 G0 Z3. M9
N370 G28 U0 W0
N375 T0200
N380 M1
(T8 CCMT-32.51 FINISH BORE)
N385 G50 S1600
N390 T0808
N395 G96 S550 M3
N400 G0 X2. Z.2 M8
N405 G41 G0 X1.95 Z.1
N410 G70 P220 Q285 F.003
N415 G40 G0 X1.9 Z.2
N420 G0 Z3. M9
N425 G28 U0 W0
N430 T0800
N435 M1
(T7 ID GROOVE .125 WIDE - RETAINING RING)
N440 G50 S1200
N445 T0707
N450 G96 S300 M3
N455 G0 X4.2 Z.2 M8
N460 Z-.432
N465 G1 X4.4882 F.003
N470 G0 X4.2
N475 Z-.389
N480 G1 X4.4902 F.003
N485 Z-.432
N490 G4 U.2
N495 G0 X4.2
N500 Z.2
N505 G0 Z3. M9
N510 G28 U0 W0
N515 T0700
N520 M30
%
```

## O4122.NC

[Open the file](inputs/O4122.NC) · machine code (G-code), 2 KB

```
%
O4122(TRP-4127 OP20)
(UPPER TABLE PUMP - L2 - FANUC 0I-TD)
(PART TRP-4127 BEARING CARRIER  DWG REV D)
(OP20 PUMP END   Z0 = FINISHED PILOT FACE)
(SOFT JAWS ON 5.500 HUB)
(POSTED BM 02-09-26)
N5 G20 G18 G40 G80 G97 G99
N10 G28 U0 W0
(T1 CNMG-432 ROUGH FACE AND TURN)
N15 G50 S1500
N20 T0101
N25 G96 S480 M3
N30 G0 X9.45 Z.06 M8
N35 G1 X1.85 F.012
N40 G0 X9.45 Z.12
N45 Z.005
N50 G1 X1.85 F.012
N55 G0 X9.45 Z.1
N60 G71 U.1 R.03
N65 G71 P70 Q110 U.04 W.005 F.014
N70 G0 X5.7
N75 G1 Z0 F.006
N80 X5.9094
N85 X5.9968 Z-.12
N90 Z-.5
N95 X8.94
N100 X9. Z-.53
N105 Z-1.56
N110 X9.45
N115 G0 X10. Z3. M9
N120 G28 U0 W0
N125 T0100
N130 M1
(T6 CCMT-32.52 ROUGH BORE)
N135 G50 S1500
N140 T0606
N145 G96 S420 M3
N150 G0 X1.95 Z.1 M8
N155 G71 U.07 R.02
N160 G71 P165 Q195 U-.03 W.005 F.009
N165 G0 X2.98
N170 G1 Z0 F.004
N175 X2.88
N180 X2.6551 Z-.1124
N185 X2.5934 Z-1.1
N190 Z-1.3
N195 X2.15
N200 G0 Z3. M9
N205 G28 U0 W0
N210 T0600
N215 M1
(T2 DNMG-431 FINISH TURN)
N220 G50 S1500
N225 T0202
N230 G96 S650 M3
N235 G0 X6.1 Z.1 M8
N240 G1 Z0 F.01
N245 X2.7 F.005
N250 G0 Z.1
N255 X9.45
N260 G42 G0 X9.4 Z.08
N265 G70 P70 Q110 F.005
N270 G40 G0 X10. Z.3
N275 G0 Z3. M9
N280 G28 U0 W0
N285 T0200
N290 M1
(T8 CCMT-32.51 FINISH BORE - TAPER)
N295 G50 S1500
N300 T0808
N305 G96 S550 M3
N310 G0 X2. Z.2 M8
N315 G41 G0 X1.95 Z.1
N320 G70 P165 Q195 F.004
N325 G40 G0 X1.9 Z.2
N330 G0 Z3. M9
N335 G28 U0 W0
N340 T0800
N345 M1
(T4 OD GROOVE .125 WIDE - O-RING)
N350 G50 S1200
N355 T0404
N360 G96 S350 M3
N365 G0 X6.2 Z.2 M8
N370 Z-.275
N375 G1 X5.7758 F.003
N380 G0 X6.1
N385 Z-.338
N390 G1 X5.7738 F.003
N395 Z-.275
N400 G4 U.2
N405 G0 X6.2
N410 G0 Z3. M9
N415 G28 U0 W0
N420 T0400
N425 M1
(T10 8 TPI NPT ID THREAD)
N430 T1010
N435 G97 S320 M3
N440 G0 X2.5 Z.3 M8
N445 G76 P020060 Q0050 R.001
N450 G76 X2.7934 Z-1.1 R.0344 P1000 Q0150 F.125
N455 G0 Z3. M9
N460 G28 U0 W0
N465 T1000
N470 M30
%
```

## O4123.NC

[Open the file](inputs/O4123.NC) · machine code (G-code), 5 KB

```
%
O4123(TRP-4127 OP30)
(UPPER TABLE PUMP - M3 - FANUC 0I-MD)
(PART TRP-4127 BEARING CARRIER  DWG REV D)
(OP30 FLANGE DRILLING - HUB UP - FIXTURE F-118)
(X0 Y0 = PILOT CL   Z0 = FINISHED HUB FACE)
(POSTED BM 02-10-26)
N5 G20 G17 G40 G49 G80 G94
N10 G15 G69
N15 G91 G28 Z0
N20 G90
(T1 3/4 CARB EM - FLAT)
N25 T1 M6
N30 T2
N35 G0 G90 G54 X-2.4 Y5.2 S1750 M3
N40 G43 H01 Z.5 M8
N45 G0 Z-2.5
N50 G1 Z-2.6 F30.
N55 G41 D01 X-2.2 Y4.27 F14.
N60 X2.2
N65 G40 Y5.2 F50.
N70 G0 X-2.4 Y5.2
N75 G1 Z-2.95 F30.
N80 G41 D01 X-2.2 Y4.27 F14.
N85 X2.2
N90 G40 Y5.2 F50.
N95 G0 X-2.4 Y5.2
N100 G1 Z-3.3 F30.
N105 G41 D01 X-2.2 Y4.27 F14.
N110 X2.2
N115 G40 Y5.2 F50.
N120 G0 X-2.4 Y5.2
N125 G1 G41 D01 X-2.2 Y4.25 F10.
N130 X2.2
N135 G40 Y5.2 F50.
N140 G80
N145 G0 Z1. M9
N150 M5
N155 G91 G28 Z0
N160 G90
N165 M1
(T2 5/8 X 90 DEG SPOT DRILL)
N170 T2 M6
N175 T3
N180 G0 G90 G54 X3.6378 Y1.5068 S900 M3
N185 G43 H02 Z.5 M8
(BOLT HOLES)
N190 G98 G81 X3.6378 Y1.5068 Z-2.4 R-2.15 F5.
N195 X1.5068 Y3.6378
N200 X-1.5068 Y3.6378
N205 X-3.6378 Y1.5068
N210 X-3.6378 Y-1.5068
N215 X-1.5068 Y-3.6378
N220 X1.5068 Y-3.6378
N225 X3.6378 Y-1.5068
(JACKSCREWS)
N230 X3.9375 Y0 Z-2.505
N235 X-3.9375
(GUARD SCREWS)
N240 X-.5991 Y3.3976 Z-2.411
N245 X-3.3976 Y.5991
(DOWELS)
N250 X2.7842 Y2.7842 Z-2.52
N255 X-2.7842 Y-2.7842
(COVER SCREWS)
N260 X2.4575 Y0 Z-.13 R.1
N265 X1.2288 Y2.1283
N270 X-1.2288 Y2.1283
N275 X-2.4575 Y0
N280 X-1.2288 Y-2.1283
N285 X1.2288 Y-2.1283
N290 G80
N295 G0 Z1. M9
N300 M5
N305 G91 G28 Z0
N310 G90
N315 M1
(T3 9/16 DRILL 118 PT - BOLT HOLES)
N320 T3 M6
N325 T5
N330 G0 G90 G54 X3.6378 Y1.5068 S550 M3
N335 G43 H03 Z.5 M8
N340 G16
N345 G99 G83 X3.9375 Y22.5 Z-3.47 R-2.15 Q.25 F5.5
N350 G91 Y45. K7
N355 G90 G15
N360 G80
N365 G0 Z1. M9
N370 M5
N375 G91 G28 Z0
N380 G90
N385 M1
(T5 27/64 DRILL 118 PT - JACKSCREWS)
N390 T5 M6
N395 T6
N400 G0 G90 G54 X3.9375 Y0 S730 M3
N405 G43 H05 Z.5 M8
N410 G99 G83 X3.9375 Y0 Z-3.43 R-2.15 Q.2 F5.8
N415 X-3.9375
N420 G80
N425 G0 Z1. M9
N430 M5
N435 G91 G28 Z0
N440 G90
N445 M1
(T6 1/2-13 UNC TAP)
N450 T6 M6
N455 T7
N460 G0 G90 G54 X3.9375 Y0 S250 M3
N465 G43 H06 Z.5 M8
N470 M29 S250
N475 G98 G84 X3.9375 Y0 Z-3.58 R-2.05 F19.23
N480 X-3.9375
N485 G80
N490 G0 Z1. M9
N495 M5
N500 G91 G28 Z0
N505 G90
N510 M1
(T7 F DRILL .257 118 PT - GUARD SCREWS)
N515 T7 M6
N520 T8
N525 G0 G90 G54 X-.5991 Y3.3976 S1190 M3
N530 G43 H07 Z.5 M8
N535 G98 G83 X-.5991 Y3.3976 Z-3.38 R-2.15 Q.125 F7.1
N540 X-3.3976 Y.5991
N545 G80
N550 G0 Z1. M9
N555 M5
N560 G91 G28 Z0
N565 G90
N570 M1
(T8 5/16-18 UNC TAP)
N575 T8 M6
N580 T9
N585 G0 G90 G54 X-.5991 Y3.3976 S300 M3
N590 G43 H08 Z.5 M8
N595 M29 S300
N600 G98 G84 X-.5991 Y3.3976 Z-3.5 R-2.05 F22.22
N605 X-3.3976 Y.5991
N610 G80
N615 G0 Z1. M9
N620 M5
N625 G91 G28 Z0
N630 G90
N635 M1
(T9 31/64 DRILL 118 PT - DOWELS)
N640 T9 M6
N645 T10
N650 G0 G90 G54 X2.7842 Y2.7842 S630 M3
N655 G43 H09 Z.5 M8
N660 G98 G83 X2.7842 Y2.7842 Z-3.445 R-2.15 Q.2 F5.7
N665 X-2.7842 Y-2.7842
N670 G80
N675 G0 Z1. M9
N680 M5
N685 G91 G28 Z0
N690 G90
N695 M1
(T10 .5002 REAMER - DOWELS)
N700 T10 M6
N705 T4
N710 G0 G90 G54 X2.7842 Y2.7842 S300 M3
N715 G43 H10 Z.5 M8
N720 G98 G85 X2.7842 Y2.7842 Z-3.4 R-2.15 F4.5
N725 X-2.7842 Y-2.7842
N730 G80
N735 G0 Z1. M9
N740 M5
N745 G91 G28 Z0
N750 G90
N755 M1
(T4 1/2 CARB EM - SPOTFACE)
N760 T4 M6
N765 T11
N770 G0 G90 G54 X3.6378 Y1.5068 S2400 M3
N775 G43 H04 Z.5 M8
N780 G52 X3.6378 Y1.5068
N785 M98 P4190
N790 G52 X1.5068 Y3.6378
N795 M98 P4190
N800 G52 X-1.5068 Y3.6378
N805 M98 P4190
N810 G52 X-3.6378 Y1.5068
N815 M98 P4190
N820 G52 X-3.6378 Y-1.5068
N825 M98 P4190
N830 G52 X-1.5068 Y-3.6378
N835 M98 P4190
N840 G52 X1.5068 Y-3.6378
N845 M98 P4190
N850 G52 X3.6378 Y-1.5068
N855 M98 P4190
N860 G52 X0 Y0
N865 G80
N870 G0 Z1. M9
N875 M5
N880 G91 G28 Z0
N885 G90
N890 M1
(T11 NO.7 DRILL 118 PT - COVER SCREWS)
N895 T11 M6
N900 T12
N905 G0 G90 G54 X2.4575 Y0 S1500 M3
N910 G43 H11 Z.5 M8
N915 G99 G83 Z-.75 R.1 Q.1 F7.5 K0
N920 #101=0
N925 WHILE[#101LT6]DO1
N930 X[2.4575*COS[#101*60.]] Y[2.4575*SIN[#101*60.]]
N935 #101=#101+1
N940 END1
N945 G80
N950 G0 Z1. M9
N955 M5
N960 G91 G28 Z0
N965 G90
N970 M1
(T12 1/4-20 UNC TAP BOTTOMING)
N975 T12 M6
N980 T1
N985 G0 G90 G54 X2.4575 Y0 S500 M3
N990 G43 H12 Z.5 M8
N995 M29 S500
N1000 G99 G84 Z-.6 R.2 F25. K0
N1005 #101=0
N1010 WHILE[#101LT6]DO1
N1015 X[2.4575*COS[#101*60.]] Y[2.4575*SIN[#101*60.]]
N1020 #101=#101+1
N1025 END1
N1030 G80
N1035 G0 Z1. M9
N1040 M5
N1045 G91 G28 Z0
N1050 G90
N1055 G28 G91 Y0
N1060 G90
N1065 M30
O4190(SPOTFACE 1.000 DIA)
N5 G90 G0 X0 Y0
N10 Z-2.15
N15 G1 Z-2.31 F8.
N20 G41 D04 X.2 Y-.3 F14.
N25 G3 X.5 Y0 R.3
N30 I-.5
N35 X.2 Y.3 R.3
N40 G1 G40 X0 Y0 F30.
N45 G0 Z-2.
N50 M99
%
```

## O4124.NC

[Open the file](inputs/O4124.NC) · machine code (G-code), 1 KB

```
%
O4124(TRP-4127 OP40)
(UPPER TABLE PUMP - M3 - FANUC 0I-MD + 4TH AXIS)
(PART TRP-4127 BEARING CARRIER  DWG REV D)
(OP40 RADIAL PORT - HUB TOWARD X PLUS)
(X0 = FINISHED HUB FACE   Y0 Z0 = ROTARY CL)
(A0 = FLANGE FLAT UP)
(POSTED BM 02-10-26)
N5 G20 G17 G40 G49 G80 G94
N10 G91 G28 Z0
N15 G90 G55 G0 A0
(T2 5/8 X 90 DEG SPOT DRILL)
N20 T2 M6
N25 T15
N30 G0 G90 G55 X-1.6875 Y0 S900 M3
N35 G43 H02 Z4. M8
N40 G98 G81 X-1.6875 Y0 Z2.54 R2.85 F5.
N45 G80
N50 G0 Z4. M9
N55 M5
N60 G91 G28 Z0
N65 G90
N70 M1
(T15 1/4 DRILL 118 PT)
N75 T15 M6
N80 T16
N85 G0 G90 G55 X-1.6875 Y0 S1220 M3
N90 G43 H15 Z4. M8
N95 G98 G83 X-1.6875 Y0 Z1.81 R2.85 Q.1 F6.1
N100 G80
N105 G0 Z4. M9
N110 M5
N115 G91 G28 Z0
N120 G90
N125 M1
(T16 LETTER R DRILL .339 118 PT)
N130 T16 M6
N135 T17
N140 G0 G90 G55 X-1.6875 Y0 S900 M3
N145 G43 H16 Z4. M8
N150 G98 G83 X-1.6875 Y0 Z2.15 R2.85 Q.1 F5.4
N155 G80
N160 G0 Z4. M9
N165 M5
N170 G91 G28 Z0
N175 G90
N180 M1
(T17 1/8-27 NPT TAP)
N185 T17 M6
N190 T2
N195 G0 G90 G55 X-1.6875 Y0 S200 M3
N200 G43 H17 Z4. M8
N205 M29 S200
N210 G98 G84 X-1.6875 Y0 Z2.33 R2.95 F7.407
N215 G80
N220 G0 Z4. M9
N225 M5
N230 G91 G28 Z0
N235 G90
N240 G28 G91 Y0
N245 G90
N250 M30
%
```

## Offsets\_L2\_M3.txt

[Open the file](inputs/Offsets_L2_M3.txt) · text, 2 KB

```
L2   FANUC 0I-TD      OFFSET / GEOMETRY                 17 FEB 2026  15:42

NO.       X           Z           R        T
G 001    -14.2310     -9.8842    0.0312   3
G 002    -14.1978     -9.9120    0.0312   3
G 003      0.0000      0.0000    0.0000   0
G 004    -13.8855    -10.0431    0.0000   3
G 005    -20.5000     -4.2205    0.0000   0
G 006    -15.0176     -4.8811    0.0312   2
G 007    -15.2240     -4.9052    0.0000   2
G 008    -15.0391     -4.8670    0.0156   2
G 009      0.0000      0.0000    0.0000   0
G 010    -15.1127     -4.7933    0.0000   2
G 011      0.0000      0.0000    0.0000   0
G 012      0.0000      0.0000    0.0000   0

L2   FANUC 0I-TD      OFFSET / WEAR

NO.       X           Z           R        T
W 001      0.0000      0.0020    0.0000   3
W 002     -0.0003      0.0000    0.0000   3
W 003      0.0000      0.0000    0.0000   0
W 004      0.0000      0.0000    0.0000   3
W 005      0.0000      0.0000    0.0000   0
W 006      0.0000      0.0000    0.0000   2
W 007      0.0000      0.0000    0.0000   2
W 008      0.0000      0.0000    0.0000   2
W 009      0.0000      0.0000    0.0000   0
W 010      0.0000      0.0000    0.0000   2
W 011      0.0000      0.0000    0.0000   0
W 012      0.0000      0.0000    0.0000   0


M3   FANUC 0I-MD      OFFSET  (TOOL OFFSET MEMORY C)     17 FEB 2026  15:58
PRM 5004#2 = 0  (D IS RADIUS)

NO.   GEOM(H)     WEAR(H)     GEOM(D)     WEAR(D)
001    7.2515      0.0000      0.3750      0.0000
002    7.8820      0.0000      0.0000      0.0000
003    8.5240      0.0000      0.0000      0.0000
004    7.9965      0.0000      0.2500      0.0000
005    8.6110      0.0000      0.0000      0.0000
006    8.7735      0.0000      0.0000      0.0000
007    8.3305      0.0000      0.0000      0.0000
008    8.9120      0.0000      0.0000      0.0000
009    8.6475      0.0000      0.0000      0.0000
010    8.5580      0.0000      0.0000      0.0000
011    6.4185      0.0000      0.0000      0.0000
012    6.8830      0.0000      0.0000      0.0000
013    0.0000      0.0000      0.0000      0.0000
014    0.0000      0.0000      0.0000      0.0000
015    7.6640      0.0000      0.0000      0.0000
016    7.7125      0.0000      0.0000      0.0000
017    8.0450      0.0000      0.0000      0.0000
018    0.0000      0.0000      0.0000      0.0000

M3   WORK COORDINATES

G54   X  -18.4420   Y   -9.7715   Z  -14.0260
G55   X  -11.0385   Y  -10.0020   Z  -16.3310   A    0.000
G56   X    0.0000   Y    0.0000   Z    0.0000
```

## Setup\_Sheets\_4127.pdf

[Open the file](inputs/Setup_Sheets_4127.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
SETUP SHEET   TRP-4127 REV D    OP10 - DRIVE END
Program
O4121
Machine
L2 - slant bed lathe, 12 in chuck, Fanuc 0i-TD
By / date
B MUNOZ 02-10-26
Workholding and zero
- Hard jaws on 9.25 saw-cut bar, 3/4 in grip. Stick-out about 3.25.
- G54 Z0 = finished hub face. Leave .125 stock on this end.
- Max 1800 RPM, this chuck and jaw set.
Tools
T
Tool / holder
Insert or size
Touch-off
Use
1
DCLNR 16-4D
CNMG-432
Tip X and Z
Rough face and turn
2
DDJNR 16-4D
DNMG-431
Tip X and Z
Finish turn
5
2.000 indexable drill, 3xD
2.000
Tip center
Drill thru
6
S24 SCLCR 3 boring bar
CCMT-32.52
Tip X and Z
Rough bore
7
ID grooving bar
.125 wide, square corner
X tip. Z at CHUCK SIDE edge
Retaining ring groove
8
S24 SCLCR 3 boring bar
CCMT-32.51
Tip X and Z
Finish bore
Notes
- All diameters in the program are diameters, all F in IPR.
- First piece: M1 after each tool, check, then run.

--- page 2 of 4 ---
SETUP SHEET   TRP-4127 REV D    OP20 - PUMP END
Program
O4122
Machine
L2 - slant bed lathe, 12 in chuck, Fanuc 0i-TD
By / date
B MUNOZ 02-10-26
Workholding and zero
- Soft jaws bored to 5.500 on the hub, 1-3/4 grip, hub face on jaw stop. Indicate hub and flange face .001 TIR.
- G54 Z0 = finished pilot face, 3.750 off the jaw stop.
- Max 1800 RPM, soft jaws.
Tools
T
Tool / holder
Insert or size
Touch-off
Use
1
DCLNR 16-4D
CNMG-432
Tip X and Z
Rough face and turn
2
DDJNR 16-4D
DNMG-431
Tip X and Z
Finish turn
4
OD grooving block
.125 wide, square corner
X tip. Z at CHUCK SIDE edge
O-ring groove
6
S24 SCLCR 3 boring bar
CCMT-32.52
Tip X and Z
Rough bore
8
S24 SCLCR 3 boring bar
CCMT-32.51
Tip X and Z
Finish taper bore
10
ID threading bar
8 NPT full form
Tip X and Z
2-1/2 NPT thread
Notes
- Check NPT with L1 plug gage UT-G-077 before breaking down.
- T1 T2 T6 T8 stay in the turret from OP10, same offsets.

--- page 3 of 4 ---
SETUP SHEET   TRP-4127 REV D    OP30 - FLANGE AND HUB FACE
Program
O4123, sub O4190
Machine
M3 - vertical mill 40x20, Fanuc 0i-MD
By / date
B MUNOZ 02-10-26
Workholding and zero
- Fixture F-118. Pilot down in the 6.000 nest, pump-side flange face on the ring, hub pointing up at the spindle.
- No clocking needed coming in, the flat is cut first at Y plus and everything else is off that.
- G54 X0 Y0 = nest center. Z0 = finished hub face (3.250 above the fixture ring).
- Center drawbar, pulls from below, nothing above the hub face. Ring is relieved 1.0 deep under the bolt circle and guard screws.
Tools
T
Tool
Holder
Stick-out
Use
1
3/4 carbide end mill, 4 fl
ER32
4.00
Flat
2
5/8 x 90 deg spot drill
ER32
4.50
Spot and csk all holes
3
9/16 HSS drill, 118 pt
ER32
5.25
Bolt holes
4
1/2 carbide end mill, 4 fl
ER20 ext
3.75
Spotface
5
27/64 HSS drill, 118 pt
ER20 ext
4.75
Jackscrew tap drill
6
1/2-13 tap, spiral point
ER32 tap collet
5.00
Jackscrews
7
Letter F HSS drill, 118 pt
ER20 ext
4.50
Guard screw tap drill
8
5/16-18 tap, spiral point
ER20 tap collet
4.75
Guard screws
9
31/64 HSS drill, 118 pt
ER20 ext
4.75
Dowel drill
10
.5002 chucking reamer
ER32
5.00
Dowels
11
No. 7 HSS drill, 118 pt
ER20
3.00
Cover screw tap drill
12
1/4-20 tap, bottoming
ER20 tap collet
3.00
Cover screws
Notes
- H = tool length from spindle gage line at tool TIP. D = cutter comp.
- Rigid tap M29. Control is in G94, F is IPM.

--- page 4 of 4 ---
SETUP SHEET   TRP-4127 REV D    OP40 - RADIAL
Program
O4124
Machine
M3 - vertical mill with 4th axis, Fanuc 0i-MD
By / date
B MUNOZ 02-10-26
Workholding and zero
- Arbor UT-A31 through the bore, hub pointing X plus, 4th axis on the left.
- G55 X0 = finished hub face. Y0 and Z0 = rotary centerline.
- Indicate the flange flat level, that is A0. Positive A turns the top of the part toward the operator.
Tools
T
Tool
Holder
Stick-out
Use
2
5/8 x 90 deg spot drill
ER32
4.50
Spot
15
1/4 HSS drill, 118 pt
ER20 ext
3.75
Thru to cavity
16
Letter R HSS drill (.339), 118 pt
ER20 ext
3.75
Tap drill
17
1/8-27 NPT tap
ER20 tap collet
3.75
Port
Notes
- NPT tap depth is set with the L1 plug gage at the machine.
```

## TRP-4127\_RevD.pdf

[Open the file](inputs/TRP-4127_RevD.pdf) · PDF, 28 KB

```
--- page 1 of 3 ---
UPPER TABLE PUMP & TURBINE WORKS
MEDFORD, OREGON
BEARING CARRIER, THRUST - ENCLOSED LINESHAFT DRIVE
MATL: DUCTILE IRON ASTM A536 GR 65-45-12     USED ON: TR-14H / HEAD 88-1140
DRAWN  J YOSHIDA  02/04/26
CHKD  R WONG
SHEET 1 OF 3
DWG NO.  TRP-4127
REV  D
SCALE 1:1 UNO
THIRD ANGLE PROJECTION
SECTION A-A
(CUT THRU FLAT AND PORTS - SEE SH 2)
Ø5.500
Ø110 H7
.002
A
B
32
Ø6.0000
+.0000
-.0020
B
Ø9.000
Ø3.875
Ø2.835 ±.001
SEAL BORE
Ø2.250 THRU
1.95
2.250
1.000
.500
3.750
A
1.500 ±.003
1.875
2.275
1.688
2X 1/8-27 NPT, 180° APART
DRILL Ø.250 THRU TO CAVITY
ON FLAT CENTERLINE
.06 X 45°
.03 X 45°
2X .03 X 45°
.03 X 45°
2-1/2 - 8 NPT (ASME B1.20.1)
TAPER BORE, SEE DETAIL G
D
E
F
G
B
B
VIEW B-B, SH 2
DRIVE END
PUMP END
REV
DESCRIPTION
DATE
BY
A
RELEASED
06/11/19
RW
B
SEAL BORE WAS Ø2.812
03/02/21
RW
C
COVER SCREWS WERE 10-24
08/19/23
JY
D
ADDED NOTE 7 AND NOTE 8. PORT QTY WAS 1.
02/04/26
JY
FILLET DETAIL F WAS R.06. GUARD SCREWS ADDED.
NOTES (UNLESS OTHERWISE SPECIFIED)
1.  DIMENSIONS ARE IN INCHES. INTERPRET PER ASME Y14.5-2009.
2.  TOLERANCES:  .XX ±.015    .XXX ±.005    ANGLES ±1°
3.  MACHINED SURFACES 125 RMS MAX EXCEPT AS SHOWN.
4.  BREAK SHARP EDGES .005-.020.
5.  CSK TAPPED HOLES 90° TO THREAD MAJOR DIA, +.020 / -.000.
6.  BEARING: 6310 (50 X 110 X 27). FIT AT Ø110 PER ISO 286.
7.  ELECTROLESS NICKEL PLATE ALL OVER PER ASTM B733,
     .0010-.0012 THICK PER SURFACE. MASK ALL THREADS AND
     DOWEL HOLES. DIMENSIONS APPLY AFTER PLATING.
8.  DOWELS AND GUARD SCREWS PICK UP EXISTING HOLES IN
     HEAD 88-1140 / GUARD 88-1152. PATTERN NOT REVERSIBLE.
9.  HYDRO TEST NOT REQUIRED.

--- page 2 of 3 ---
UPPER TABLE PUMP & TURBINE WORKS
MEDFORD, OREGON
BEARING CARRIER, THRUST - ENCLOSED LINESHAFT DRIVE
MATL: DUCTILE IRON ASTM A536 GR 65-45-12     USED ON: TR-14H / HEAD 88-1140
DRAWN  J YOSHIDA  02/04/26
CHKD  R WONG
SHEET 2 OF 3
DWG NO.  TRP-4127
REV  D
SCALE 1:1 UNO
THIRD ANGLE PROJECTION
B1
B2
B3
B4
B5
B6
B7
B8
J1
J2
D1
D2
G1
G2
4.250
C
FLAT
2 PORTS, HIDDEN
A
A
VIEW B-B
LOOKING AT PUMP END
(SPOTFACES ARE ON FAR SIDE)
HOLE TABLE - X, Y FROM PILOT AXIS AS SEEN IN VIEW B-B, FLAT UP
HOLE
X
Y
DESCRIPTION
B1
+3.6378
+1.5068
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B2
+1.5068
+3.6378
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B3
-1.5068
+3.6378
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B4
-3.6378
+1.5068
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B5
-3.6378
-1.5068
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B6
-1.5068
-3.6378
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B7
+1.5068
-3.6378
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
B8
+3.6378
-1.5068
Ø.562 THRU, SFACE Ø1.000 X .06 DP FAR SIDE
J1
+3.9375
.0000
1/2-13 UNC-2B THRU, CSK FAR SIDE
J2
-3.9375
.0000
1/2-13 UNC-2B THRU, CSK FAR SIDE
D1
+2.7842
+2.7842
Ø.5000 +.0005/-.0000 REAM THRU, CSK Ø.54 X 90° FAR SIDE
D2
-2.7842
-2.7842
Ø.5000 +.0005/-.0000 REAM THRU, CSK Ø.54 X 90° FAR SIDE
G1
+3.3976
+0.5991
5/16-18 UNC-2B THRU, CSK FAR SIDE
G2
+0.5991
+3.3976
5/16-18 UNC-2B THRU, CSK FAR SIDE
B1-B8
Ø.014 M
A
B M
C
J1-J2
Ø.020 M
A
B M
C
D1-D2
Ø.003
A
B
C
G1-G2
Ø.014 M
A
B M
C
6X 1/4-20 UNC-2B, .50 DP MIN FULL THD
DRILL Ø.201 X .75 DP MIN FULL DIA
CSK. EQ SP ON Ø4.915 BC
Ø.014 M
A
B M
C
PARTIAL END VIEW - HUB FACE ONLY
LOOKING AT DRIVE END, FLAT UP
(FLANGE OMITTED FOR CLARITY)

--- page 3 of 3 ---
UPPER TABLE PUMP & TURBINE WORKS
MEDFORD, OREGON
BEARING CARRIER, THRUST - ENCLOSED LINESHAFT DRIVE
MATL: DUCTILE IRON ASTM A536 GR 65-45-12     USED ON: TR-14H / HEAD 88-1140
DRAWN  J YOSHIDA  02/04/26
CHKD  R WONG
SHEET 3 OF 3
DWG NO.  TRP-4127
REV  D
SCALE 1:1 UNO
THIRD ANGLE PROJECTION
DETAIL D
RETAINING RING GROOVE   SCALE 4:1
.1635 +.0050/-.0000
.432 ±.003
Ø4.488
DETAIL E
PILOT, O-RING GROOVE (-256 O-RING)   SCALE 4:1
.187 +.005/-.000
.150
.12
20° LEAD
Ø5.776 ±.003
R.02 MAX
DETAIL F
HUB / FLANGE   SCALE 4:1
R.125 ±.010
30°
CONE
CL
1.10 THD
1.30
Ø2.593
Ø2.88 X 90° CSK
2-1/2 - 8 NPT
TAPER BORE BEFORE THREADING
DETAIL G
OIL TUBE CONNECTION   SCALE 2.5:1
FINISH:
Ø110 H7 BORE     32 RMS
Ø6.0000 PILOT    63 RMS
Ø2.835 SEAL BORE 63 RMS
ALL OTHER        125 RMS
```

## Traveler\_26-0187.pdf

[Open the file](inputs/Traveler_26-0187.pdf) · PDF, 3 KB

```
UPPER TABLE PUMP & TURBINE WORKS
Medford, Oregon
SHOP TRAVELER   JOB 26-0187
Part
TRP-4127 Bearing Carrier
Dwg rev
D
Qty
6
Due to assembly
03-06-26
Customer
Antelope Flat Irrigation District, station 3 rebuild
Engineer
J Yoshida
Material
9.25 dia x 4.00 A536 65-45-12, heat KD-5512, 6 blanks
Blanks on hand
6, no spares
Routing
Op
Description
Center
Std hr/pc
Done
By / date
5
Saw blanks 4.00
SAW
.2
6
KS 02-12
10
Turn and bore drive end, O4121
L2
1.6
1
KS 02-16
20
Turn, bore, groove, thread pump end, O4122
L2
1.4
1
KS 02-17
25
Inspect first piece, lathe
QC
.8
1
BH 02-17
30
Mill flat, drill, tap, ream, spotface, O4123
M3
1.1
0
40
Drill and tap radial port, O4124
M3
.3
0
50
Deburr, wash
BENCH
.4
60
Mask and electroless nickel per dwg note 7, outside
PLATER
-
70
Final inspect
QC
.8
80
To assembly
ASSY
-
Remarks
02-17   Programs punched back out of L2 and M3 after first piece, O4121 thru O4124. Offset pages printed same time.   KS
02-17   Pc 1 on QC bench, tagged.   BH
02-18   Plater lead time 5 working days, pickup Tue and Fri.   MF
```
