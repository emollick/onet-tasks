# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## for\_M\_Gray\_only/Memo\_to\_M\_Gray\_O4417\_internal.docx

[Open the file](output/for_M_Gray_only/Memo_to_M_Gray_O4417_internal.docx) · Word document, 38 KB

#### Memorandum: Tarrant-Boyle internal only

**To:** Miguel Gray, Programming Supervisor **From:** CNC Programming **Date:** March 12, 2026  
**Subject:** O4417: other customers' parts affected, and decisions needed. Do not forward to Arrowmere.

Two faults found on O4417 reach other programs in your March 11 DNC search. **O5560 is in process now and O4180 runs on March 18.** Please hold both.

##### Other customers' parts

| **Program, customer, part**        | **Last run**                | **Suspected effect**                                                         | **Action**                                    |
|------------------------------------|-----------------------------|------------------------------------------------------------------------------|-----------------------------------------------|
| O5560, Corlane, 77-41102-1, HMC-06 | Mar 10, 32 pcs, in process  | 3/4-16 pitch diameter up to .0044 under minimum                              | Stop. GO-gage all 32.                         |
| O5102, Halvorsen, HS-61007, HMC-07 | Mar 5, 8 pcs, shipped Mar 9 | B180 features .0124 off in X and .0096 too deep; 1-1/16-12 up to .0036 under | Pull records. Decide on customer notice.      |
| O2775, Corlane, 77-40318-2, HMC-05 | Mar 6, 20 pcs, shipped      | 3/4-16 up to .0030 under                                                     | Pull gage records. Decide on customer notice. |
| O4180, Brazos, BH-2290-11, HMC-07  | Feb 12, 10 pcs, shipped     | None: ran before the table was reseated on Feb 25                            | Correct \#501 and \#503 before Mar 18.        |

**Table center.** Every HMC-07 program in the search still has \#501 = -15.7480 and \#503 = -33.4646. The certificate of February 25 gives -15.7418 and -33.4598. Correct O3390, O4180 and O5102 before any of them runs again. **Thread macro.** O9137 reads D geometry and ignores D wear, so a thread comes out small by twice the wear. These figures assume the wear shown is the presetter difference. I have not seen any gage record for these parts, nor the centers certified for HMC-05 and HMC-06.

##### Decisions needed from you

1.  **Arrowmere notice, today.** 0140-21960 (12 pcs) and 0021-18840 (6 pcs) are also affected. APE-SQ-014 section 7.2 allows one business day, and your search was at 17:05 on March 11. The notice is section 3 of the report; send it now rather than with the Monday package.

2.  **Release from quality hold.** Ask A. Garza to release the job for S/N 003, and S/N 002 as a proving piece only, once Arrowmere agrees. S/N 002 must not be cut further before that.

3.  **O9137.** Ask Manufacturing Engineering to correct the library macro and requalify its callers (TB-MP-207 section 1). Until then, gage every thread it cuts. O8417 in the new program is for O4417 only.

4.  **Release of O4417 Rev D.** Enter the programmer's name in the program header and sign the report. Both were left blank.

##### What let this through

- The rotary certificate went to the machine file, not to programming. It should trigger an update of every program header for that machine.

- The job ran a Rev C program and setup sheet against a Rev D drawing. The setup sheet still says Rev C and needs reissue.

- I found no Rev C verifier record in the job file (TB-MP-207 section 7). One would have shown the 4.020 groove, the left-hand threads and the tap feed.

- D06 and D13 wear were changed at the machine to chase what were program errors. T09 was loaded at .7488 against a card size of .7502. S/N 002 was started before S/N 001 had been measured.

## O4417.nc

[Open the file](output/O4417.nc) · machine code (G-code), 11 KB

```
%
O4417(0140-22817 DUAL ZONE GAS MANIFOLD OP20)
(CUSTOMER ARROWMERE PROCESS EQUIPMENT)
(DRG 0140-22817 REV D)
(PROG REV D  PROGRAMMER - ENTER AT RELEASE  2026-03-12  FOR HMC-07 / FANUC 31I-B)
(PROG REV C  S. DAVIS  2025-11-18  FIRST RELEASE)
(REV D CHANGES, ALL FROM FIRST ARTICLE TBFA-26-0419 S/N 001)
( 1 N20 N22   TABLE CENTRE #501 #503 TO ROTARY CERT 26-0331 AS LEFT 25 FEB 2026)
( 2 N28       SENSOR PORT AND ANGLED FACE X6.55 TO X6.56 PER DRG REV D)
( 3 N212-N216 LEFT POCKET FINISH NOW O4428, CLIMB CUT, NOT MIRRORED)
( 4 N1307-N1318 PORT THREADS NOW O8417, NOT MIRRORED, D WEAR READ, Z-.6 TO Z-.87)
( 5 N1412 N1428 TAP FEED F31.25 TO F25. = 800 RPM X 1/32 PITCH)
( 6 O4426     RING GROOVE ID WALL 4.020 TO 4.010 DIA)
(MATL 6061-T6511 PREMILLED AT OP10 TO 14.000 X 9.000 X 3.000)
(G54 = B0 FRONT FACE. X0 Y0 PART CENTRE, Z0 DATUM A)
(G55 = B90. RIGHT END   G56 = B270. LEFT END   G57 = B35. ANGLED FACE)
(G55-G57 ARE WRITTEN BY O9811 - DO NOT SET BY HAND)
(SUBS O4421 - O4431 AND MACRO O8417 FOLLOW THIS PROGRAM IN THE SAME FILE)
(LIBRARY MACRO O9811 REV F MUST BE RESIDENT. O9137 IS NO LONGER CALLED)
(SET BEFORE RUN - D06 WEAR 0.  D13 WEAR -.0025.  T09 HEAD .7502)
N10 G20 G17 G40 G49 G80 G90 G94
N12 G50.1 X0
N14 G91 G28 Z0
N16 G90 G54
N18 (TABLE CENTRE OF ROTATION HMC-07, CERT 26-0331, X-399.842 Z-849.878 MM)
N20 #501=-15.7418
N22 #503=-33.4598
N24 G65 P9811 X7. Y0 Z-1.8 B90. Q2.
N26 G65 P9811 X-7. Y0 Z-1.8 B270. Q3.
N28 G65 P9811 X6.56 Y0 Z-.3151 B35. Q4.
(------------------------------------------)
N100 (T01 .500 3FL EM - ROUGH POCKETS, MILL ANGLED FACE)
N102 T01 M06
N104 G90 G54 G00 B0
N106 X3.5 Y0 S9000 M03
N108 G43 H01 Z2. M08
N110 M98 P4421
N112 G51.1 X0
N114 M98 P4421
N116 G50.1 X0
N118 G91 G28 Z0
N120 G90 G57 G00 B35.
N122 X-.45 Y4.95
N124 G43 H01 Z2.
N126 M98 P4423
N128 G91 G28 Z0 M09
N130 M01
(------------------------------------------)
N200 (T02 .375 3FL EM - FINISH POCKETS)
N202 T02 M06
N204 G90 G54 G00 B0
N206 X3.5 Y0 S10000 M03
N208 G43 H02 Z2. M08
N210 M98 P4422
N212 (LEFT POCKET - SAME CLIMB DIRECTION AS RIGHT, NO MIRROR)
N214 M98 P4428
N218 G91 G28 Z0 M09
N220 M01
(------------------------------------------)
N300 (T03 .500 X 90 DEG SPOT DRILL)
N302 T03 M06
N304 G90 G54 G00 B0
N306 X2.25 Y3.4 S6000 M03
N308 G43 H03 Z2. M08
N310 G98 G82 X2.25 Y3.4 Z-.2 R.1 P100 F30.
N312 Y-3.4
N314 G80
N316 G51.1 X0
N318 G98 G82 X2.25 Y3.4 Z-.2 R.1 P100 F30.
N320 Y-3.4
N322 G80
N324 G50.1 X0
N326 G91 G28 Z0
N328 G90 G57 G00 B35.
N330 X0 Y0
N332 G43 H03 Z2.
N334 G98 G82 X0 Y0 Z-.2 R.1 P100 F30.
N336 G80
N338 G91 G28 Z0
N340 G90 G55 G00 B90.
N342 X0 Y2.
N344 G43 H03 Z2.
N346 G98 G82 X0 Y2. Z-.2 R.1 P100 F30.
N348 Y-2.
N350 G82 X-.594 Y2.594 Z-.11 R.1 P100
N352 M98 P4424
N354 G80
N356 G91 G28 Z0
N358 G90 G56 G00 B270.
N360 X0 Y2.
N362 G43 H03 Z2.
N364 G98 G82 X0 Y2. Z-.2 R.1 P100 F30.
N366 Y-2.
N368 G82 X-.594 Y2.594 Z-.11 R.1 P100
N370 M98 P4424
N372 G80
N374 G91 G28 Z0 M09
N376 M01
(------------------------------------------)
N400 (T04 NO.21 .159 DRILL - 10-32 TAP DRILL)
N402 T04 M06
N404 G90 G55 G00 B90.
N406 X-.594 Y2.594 S7000 M03
N408 G43 H04 Z2. M08
N410 G98 G83 X-.594 Y2.594 Z-.82 R.1 Q.2 F42.
N412 M98 P4424
N414 G80
N416 G91 G28 Z0
N418 G90 G56 G00 B270.
N420 X-.594 Y2.594
N422 G43 H04 Z2.
N424 G98 G83 X-.594 Y2.594 Z-.82 R.1 Q.2 F42.
N426 M98 P4424
N428 G80
N430 G91 G28 Z0 M09
N432 M01
(------------------------------------------)
N500 (T05 15/16 DRILL - PORTS P1 THRU P4)
N502 T05 M06
N504 G90 G54 G00 B0
N506 X2.25 Y3.4 S2400 M03
N508 G43 H05 Z2. M08
N510 G98 G83 X2.25 Y3.4 Z-1.35 R.1 Q.45 F24.
N512 Y-3.4
N514 G80
N516 G51.1 X0
N518 G98 G83 X2.25 Y3.4 Z-1.35 R.1 Q.45 F24.
N520 Y-3.4
N522 G80
N524 G50.1 X0
N526 G91 G28 Z0 M09
N528 M01
(------------------------------------------)
N600 (T06 .125 4FL EM - SEAL GROOVES)
N602 T06 M06
N604 G90 G54 G00 B0
N606 X5.586 Y0 S12000 M03
N608 G43 H06 Z2. M08
N610 M98 P4426
N612 G51.1 X0
N614 M98 P4426
N616 G50.1 X0
N618 G91 G28 Z0
N620 G90 G57 G00 B35.
N622 X.389 Y0
N624 G43 H06 Z2.
N626 M98 P4427
N628 G91 G28 Z0 M09
N630 M01
(------------------------------------------)
N700 (T07 SAE-12 PORT TOOL - MINOR DIA, SEAT AND SPOTFACE)
(H07 IS TOUCHED OFF ON THE SPOTFACE LAND)
N702 T07 M06
N704 G90 G54 G00 B0
N706 X2.25 Y3.4 S1200 M03
N708 G43 H07 Z2. M08
N710 G98 G82 X2.25 Y3.4 Z-.015 R1.2 P300 F8.
N712 Y-3.4
N714 G80
N716 G51.1 X0
N718 G98 G82 X2.25 Y3.4 Z-.015 R1.2 P300 F8.
N720 Y-3.4
N722 G80
N724 G50.1 X0
N726 G91 G28 Z0 M09
N728 M01
(------------------------------------------)
N800 (T08 23/32 DRILL - END FACE BORES)
N802 T08 M06
N804 G90 G55 G00 B90.
N806 X0 Y2. S3000 M03
N808 G43 H08 Z2. M08
N810 G98 G83 X0 Y2. Z-1.96 R.1 Q.35 F30.
N812 Y-2.
N814 G80
N816 G91 G28 Z0
N818 G90 G56 G00 B270.
N820 X0 Y2.
N822 G43 H08 Z2.
N824 G98 G83 X0 Y2. Z-1.96 R.1 Q.35 F30.
N826 Y-2.
N828 G80
N830 G91 G28 Z0 M09
N832 M01
(------------------------------------------)
N900 (T09 FINE BORING HEAD .7500 - RIGHT END)
N902 T09 M06
N904 G90 G55 G00 B90.
N906 X0 Y2. S3000 M03
N908 G43 H09 Z2. M08
N910 G98 G76 X0 Y2. Z-1.25 R.1 Q.01 F9.
N912 Y-2.
N914 G80
N916 G91 G28 Z0 M09
N918 M01
(------------------------------------------)
N1000 (T10 .625 3FL EM - C-SEAL COUNTERBORES LEFT END)
N1002 T10 M06
N1004 G90 G56 G00 B270.
N1006 X0 Y2. S8000 M03
N1008 G43 H10 Z2. M08
N1010 M98 P4430
N1012 G00 X0 Y-2.
N1014 M98 P4430
N1016 G91 G28 Z0 M09
N1018 M01
(------------------------------------------)
N1100 (T11 31/64 DRILL - SENSOR PORT)
N1102 T11 M06
N1104 G90 G57 G00 B35.
N1106 X0 Y0 S4000 M03
N1108 G43 H11 Z2. M08
N1110 G98 G83 X0 Y0 Z-1. R.1 Q.25 F32.
N1112 G80
N1114 G91 G28 Z0 M09
N1116 M01
(------------------------------------------)
N1200 (T12 .5000 REAMER - SENSOR PORT)
N1202 T12 M06
N1204 G90 G57 G00 B35.
N1206 X0 Y0 S1500 M03
N1208 G43 H12 Z2. M08
N1210 G98 G85 X0 Y0 Z-.8 R.1 F18.
N1212 G80
N1214 G91 G28 Z0 M09
N1216 M01
(------------------------------------------)
N1300 (T13 THREAD MILL 12 TPI - PORTS P1 THRU P4 1-1/16-12 UN-2B)
N1302 T13 M06
N1304 G90 G54 G00 B0
N1306 X2.25 Y3.4 S5000 M03
N1307 G50.1 X0
N1308 G43 H13 Z2. M08
N1309 (NEVER CALL O8417 WITH G51.1 ACTIVE - IT WOULD CUT A LEFT HAND THREAD)
N1310 G65 P8417 X2.25 Y3.4 Z-.87 R.1 D1.0662 K12. H13. F20.
N1312 G65 P8417 X2.25 Y-3.4 Z-.87 R.1 D1.0662 K12. H13. F20.
N1314 G65 P8417 X-2.25 Y3.4 Z-.87 R.1 D1.0662 K12. H13. F20.
N1316 G65 P8417 X-2.25 Y-3.4 Z-.87 R.1 D1.0662 K12. H13. F20.
N1318 G00 Z2.
N1326 G91 G28 Z0 M09
N1328 M01
(------------------------------------------)
N1400 (T14 10-32 UNF SPIRAL FLUTE TAP H3 - RIGID)
N1402 T14 M06
N1404 G90 G55 G00 B90.
N1406 X-.594 Y2.594
N1408 G43 H14 Z2. M08
N1410 M29 S800
N1412 G98 G84 X-.594 Y2.594 Z-.6 R.2 F25.
N1414 M98 P4424
N1416 G80
N1418 G91 G28 Z0
N1420 G90 G56 G00 B270.
N1422 X-.594 Y2.594
N1424 G43 H14 Z2.
N1426 M29 S800
N1428 G98 G84 X-.594 Y2.594 Z-.6 R.2 F25.
N1430 M98 P4424
N1432 G80
N1434 G91 G28 Z0 M09
(------------------------------------------)
N1500 G91 G28 Y0
N1502 G90 G54 G00 B0
N1504 M30
(==========================================)
O4421(ROUGH POCKET - ZONE CENTRE X3.5 Y0)
(LEAVES .015 WALL .010 FLOOR)
G00 X3.5 Y0
Z.1
G01 Z0 F60.
#101=0
WHILE[#101GT-.740]DO1
#101=#101-.185
X3.2 Y0 Z[#101+.0925] F40.
X3.8 Z#101
X3.2 F110.
X2.8825
Y-.3175
X4.1175
Y.3175
X2.8825
Y0
X2.565
Y-.635
X4.435
Y.635
X2.565
Y0
X3.5
END1
G00 Z2.
M99
(==========================================)
O4422(FINISH POCKET - 2.400 X 1.800 R.250 X .750 DP)
G00 X3.5 Y0
Z.1
G01 Z-.73 F60.
X3.2 Z-.75 F20.
X3.8 F80.
X2.875
Y-.325
X4.125
Y.325
X2.875
Y0
X2.52
Y-.68
X4.48
Y.68
X2.52
Y0
X3.5
(WALL)
G41 D02 X3.2 Y-.6
G03 X3.5 Y-.9 R.3
G01 X4.45
G03 X4.7 Y-.65 R.25
G01 Y.65
G03 X4.45 Y.9 R.25
G01 X2.55
G03 X2.3 Y.65 R.25
G01 Y-.65
G03 X2.55 Y-.9 R.25
G01 X3.5
G03 X3.8 Y-.6 R.3
G01 G40 X3.5 Y0
G00 Z2.
M99
(==========================================)
O4423(MILL ANGLED FACE TO Z0 OF G57)
G00 X-.45 Y4.95
Z.1
G01 Z0 F60.
Y-4.95 F110.
X0
Y4.95
X.45
Y-4.95
G00 Z2.
M99
(==========================================)
O4424(4-HOLE PATTERN 1.188 SQ AT Y2. AND Y-2. - HOLE 1 CUT BY CALLER)
X.594 Y2.594
Y1.406
X-.594
Y-1.406
X.594
Y-2.594
X-.594
M99
(==========================================)
O4426(RING GROOVE ID 4.010 OD 4.334 X .104 DP - ZONE CENTRE X3.5 Y0)
G00 X5.586 Y0
Z.1
G01 Z0 F12.
G03 I-2.086 Z-.052
G03 I-2.086 Z-.104
G03 I-2.086 F24.
(OD WALL)
G01 G41 D06 X5.667
G03 I-2.167
G01 G40 X5.586
(ID WALL)
G01 G41 D06 X5.505
G02 I-2.005
G01 G40 X5.586
G00 Z2.
M99
(==========================================)
O4427(SENSOR PORT GROOVE ID .640 OD .916 X .077 DP - G57 X0 Y0)
G00 X.389 Y0
Z.1
G01 Z0 F12.
G03 I-.389 Z-.0385
G03 I-.389 Z-.077
G03 I-.389 F24.
(OD WALL)
G01 G41 D06 X.458
G03 I-.458
G01 G40 X.389
(ID WALL)
G01 G41 D06 X.32
G02 I-.32
G01 G40 X.389
G00 Z2.
M99
(==========================================)
O4428(FINISH LEFT POCKET - 2.400 X 1.800 R.250 X .750 DP)
(O4422 MOVED TO ZONE CENTRE X-3.5. G41 CLIMB. CALL WITH MIRROR OFF)
G00 X-3.5 Y0
Z.1
G01 Z-.73 F60.
X-3.8 Z-.75 F20.
X-3.2 F80.
X-4.125
Y-.325
X-2.875
Y.325
X-4.125
Y0
X-4.48
Y-.68
X-2.52
Y.68
X-4.48
Y0
X-3.5
(WALL)
G41 D02 X-3.8 Y-.6
G03 X-3.5 Y-.9 R.3
G01 X-2.55
G03 X-2.3 Y-.65 R.25
G01 Y.65
G03 X-2.55 Y.9 R.25
G01 X-4.45
G03 X-4.7 Y.65 R.25
G01 Y-.65
G03 X-4.45 Y-.9 R.25
G01 X-3.5
G03 X-3.2 Y-.6 R.3
G01 G40 X-3.5 Y0
G00 Z2.
M99
(==========================================)
O4430(C-SEAL COUNTERBORE 1.125 DIA X .250 DP - AT CURRENT X Y)
G00 Z.1
G01 Z-.125 F40.
M98 P4431
G01 Z-.25 F40.
M98 P4431
G00 Z2.
M99
O4431(ONE COUNTERBORE PASS)
G91
G41 D10 G01 X.125 Y-.4375 F90.
G03 X.4375 Y.4375 R.4375
G03 I-.5625
G03 X-.4375 Y.4375 R.4375
G01 G40 X-.125 Y-.4375
G90
M99
(==========================================)
O8417(THREAD MILL PORTS P1-P4 1-1/16-12 UN-2B - THIS PART ONLY)
(FOLLOWS O9137 REV B PATH. READS D GEOMETRY PLUS D WEAR. ENDS AT Z2.)
(G65 P8417 X Y Z R D K H F)
(X Y  HOLE CENTRE, TRUE SIGN, MIRROR OFF)
(Z    THREAD BOTTOM     R  CLEARANCE PLANE)
(D    MAJOR DIA TO CUT. 1.0662 = 1.0625 BASIC + .0037, MID OF 2B PITCH DIA)
(K    THREADS PER INCH  H  TOOL OFFSET NUMBER  F  FEED AT TOOL CENTRE)
(THREAD TIGHT - MAKE D13 WEAR MORE NEGATIVE. -.0005 OPENS PITCH DIA .001)
IF[#7EQ#0]GOTO90
IF[#6EQ#0]GOTO90
IF[#11EQ#0]GOTO90
#1=#[13000+#11]+#[12000+#11]
#2=#7/2-#1
IF[#1LE0]GOTO90
IF[#2LE0]GOTO90
#3=1/#6
#4=#2/2
G90 G00 X#24 Y#25
Z#18
G01 Z[#26-#3/4] F[#9*3]
G03 X[#24+#2] Y#25 Z#26 I#4 J0 F[#9/2]
G03 X[#24+#2] Y#25 Z[#26+#3] I[-#2] J0 F#9
G03 X#24 Y#25 Z[#26+#3+#3/4] I[-#4] J0
G00 Z2.
M99
N90 #3000=13(D K OR H ARGUMENT OR D OFFSET)
%
```

## O4417\_RevD\_correction\_and\_retest\_report.pdf

[Open the file](output/O4417_RevD_correction_and_retest_report.pdf) · PDF, 158 KB

```
--- page 1 of 4 ---
0140-22817 Rev D   O4417 Rev D correction and retest report   TBFA-26-0419
Page 1 of 4
Correction and retest report: program O4417
0140-22817 Rev D Gas Manifold. PO 4500718836 line 10. First article report TBFA-26-0419, S/N 001. WO-588214.
To: Cheryl James, Supplier Quality, and Svetlana Jensen, Design Engineering, Arrowmere Process Equipment, Inc.
From: CNC Programming, Tarrant-Boyle Manufacturing Services, Houston. March 12, 2026. Dimensions in inches.
1. Summary
• The program is corrected to Rev D. In an off-machine run, every characteristic it cuts falls inside the drawing. No
metal has been cut with it. Pocket finish, bore size and 10-32 thread depth still have to be measured on the first part.
• Neither S/N 001 nor S/N 002 can be finished as a conforming part. On S/N 002 the eight right-end tap holes are
already drilled .011 out of position. Please let us start a third blank (S/N 003), and use S/N 002 to prove the program
first (section 2).
• Two delivered Arrowmere parts may share two of these causes: 0140-21960 (12 pieces) and 0021-18840 (6
pieces). Section 3 is our written notice under APE-SQ-014 section 7.2.
• Three settings must be changed at the machine before the program is run. If they are left as they are, it will cut
scrap (section 6).
We need from Arrowmere before Tuesday's run: agreement to start S/N 003 and to use S/N 002 as a proving piece;
and a hold on any pieces of the two parts in section 3 that you still have.
2. Can S/N 001 or S/N 002 be finished?
S/N 001: no. Metal is already missing where the drawing needs it: ring groove OD, both sensor groove walls, and
counterbore depth. The right-end bores are .011 off, too far for a .7500 bore at true position to clean up. P3 and P4
carry left-hand threads.
S/N 002: no. T01 to T05 were run on March 10 with the old table center. The
eight right-end tap holes are therefore 1.195 and 2.383 from datum A instead of
1.206 and 2.394. Their position is Ø.022 against Ø.014 (characteristic 26).
Tapping at true position cannot rescue them. The old hole would leave .0045 of
thread height on one side instead of .0155, and would break past the largest
minor diameter allowed, .164. Drawing note 6 rules out inserts and plugs
without Material Review Board (MRB) approval.
Use of S/N 002. We recommend it as a proving piece, marked not for delivery.
T06 to T13, and T14 on the left end, still have uncut metal on it. That proves
grooves, bores, counterbores and all four port threads before the third blank is
touched.
Right-end tap hole on S/N 002
To do this, run N10 to N28, then restart at N600. At N1402 go to N1420 and turn coolant on by hand. Two readings will
differ for known reasons: the sensor groove will measure .074 deep, because that face was already cut .003 low; and
drilled positions at the right end and sensor port may be pulled toward the old spots. Quality must release the hold for
this first.
If Arrowmere would rather save S/N 002, the MRB must approve characteristic 26 on form APE-SQ-031 before
anything more is cut. The piece would also need the left pocket walls re-cut, the sensor port spot (.012 off) cleared, and
the sensor groove set .003 deeper. That needs a separate program, which we have not supplied. We do not
recommend it: it waits on MRB and leaves eight holes off position.
Use of S/N 001. Keep it on hold as the record of the first article, then scrap it on your disposition. It should not be
reworked.

--- page 2 of 4 ---
0140-22817 Rev D   O4417 Rev D correction and retest report   TBFA-26-0419
Page 2 of 4
3. Notice under APE-SQ-014 section 7.2: parts already delivered
We have reason to believe the parts below may be affected. This is not yet confirmed; we have not seen their inspection
records.
Part
Quantity and dates
Suspected effect
0140-21960 Mixing Block,
Rev B
12 pieces, HMC-07, run March 3,
2026, shipped March 6
Position: run after the table moved, with the old center.
Features cut at B90 may be .011 off and .0014 shallow; at B270,
.0014 off and .011 too deep.
Thread: 3/4-16 pitch diameter may be up to .008 under
minimum (GO plug tight or refused).
0021-18840 Lid, Cooled,
Rev E
6 pieces, HMC-05, run February 27,
2026, shipped (date not in our
listing)
Thread only: 3/4-16, two places, same possible .008 undersize.
HMC-05 was not part of the table repair.
Please hold any pieces not yet used, try a GO plug in the 3/4-16 threads, and on 0140-21960 check hole positions and
depths on both ends. The dates are those of the last run only; earlier lots made with the same thread macro still have to
be traced.
4. Nonconformances: cause, change and retest
Char.
S/N 001 result
Cause
Change in O4417 Rev D
Retest
23, 26
Right-end bores
and tapped holes
.011 off; position
Ø.022
The rotary table was reseated on
February 25 and its center moved .0062
in X and .0048 in Z (certificate 26-0331).
The program still held the October 2025
center.
N20, N22: #501 = -15.7418,
#503 = -33.4598 (were
-15.7480, -33.4646)
Position Ø.0001
29
Left counterbores
.261 deep
Same table center error
Same
.2500
17
Sensor port
position Ø.024
Two errors added: table center (.0039)
and the Rev C location, X 6.550 (.0082
along the face). Rev D is X 6.560.
N20, N22 as above; N28: X6.56
Position Ø.0000
2
Ring groove OD
4.344
The program cut the groove ID at 4.020,
not 4.010. Tool wear D06 was set to
-.0050 to bring the ID in, which also
pushed the OD out by .010.
O4426: ID wall radius 2.005
(was 2.010). D06 wear back to
0.
ID 4.0100
OD 4.3340
19, 20
Sensor groove ID
.630, OD .926
The same D06 wear setting. This
groove's path was right.
D06 wear back to 0. No program
change.
ID .6400
OD .9160
9 (LH)
Left pocket walls
51-58 Ra
The left pocket was cut by mirror image,
which reverses the cut from climb to
conventional.
N212-N216: new subprogram
O4428 cuts the left pocket
unmirrored.
Climb cut, as right
pocket (22-25 Ra).
Measure.
11 (P1,
P2)
GO plug stops after
2 turns
The thread macro ignores tool wear.
Reground tool T13 is .005 under nominal,
so the pitch diameter came out at 1.0034;
the minimum is 1.0084.
N1310-N1318: new macro
O8417 reads wear, and aims at
mid-tolerance.
Pitch dia. 1.0121
(limits
1.0084-1.0158)
11 (P3,
P4)
GO plug will not
start
As P1 and P2, and mirror image turned
the thread left-handed.
P3, P4 called at X-2.25, mirror
off
1.0121, right-hand
12
Not verified
Thread programmed to Z-.600. It could
not have met .750 even with the GO plug
entering.
Thread bottom Z-.870
.787 full thread
22
Right-end bores
.7488
Boring head T09 was set at .7488. The
tool card calls for .7502 ±.0001.
No program change. Reset T09.
.7502 if set to card
25, 27,
31, 33
Passed only after
hand tapping; the
tap broke in the first
hole
Tap feed 31.25 in/min does not suit 800
rpm at 32 threads per inch.
N1412, N1428: F25.
Feed matches pitch.
Depth .506;
measure.
Characteristic 14 (angled face) passed on S/N 001 at -.003 only because the two errors in characteristic 17 partly
cancelled there. Correcting the table center alone would have put it at -.0058, outside ±.005. With both corrected it is
.0000.

--- page 3 of 4 ---
0140-22817 Rev D   O4417 Rev D correction and retest report   TBFA-26-0419
Page 3 of 4
Class of change. All of these are Class II under APE-SQ-014 section 5. The machine, fixture, tools, holders and tool
order T01-T14 are unchanged, so the 30-day approval in section 4 of that procedure does not apply. Library macros
O9811 and O9137 serve other qualified parts and have not been touched. O8417 is new and is used by this part only.
5. How the program was retested
The complete program, with every subprogram and macro, was run block by block in an off-machine verifier using the
offsets in section 6. Tool paths were placed on the part using the table center in certificate 26-0331 and the measured
tool sizes.
The verifier was first given the Rev C program with the S/N 001 settings. It reproduced every dimensional reject in your
table, and agreed with all 83 comparable CMM values within .0004. Expect similar scatter on the next part.
Clearances were checked in the same run. The least is .450, T07 over the raised pad (our minimum is .250). No tool
passes over a clamp below Z home. Tool holders and the fixture body are not in the job data and were not modeled. All
36 characteristics are in O4417_RevD_retest_record.xlsx.
6. Machine condition for the re-run
Item
In control now
Set to
Why it matters
D06 wear (T06)
-.0050
.0000, or half of (measured - .1250) for a new
tool
Left as found, all grooves are .010 out again.
D13 wear (T13)
-.0080
-.0025 (D13 geometry stays .3725)
The new macro reads wear. Left as found, all
four port threads are oversize at 1.0231 and
cannot be recovered.
T09 boring head
.7488
.7502 ±.0001, then re-measure H09
Left as found, both bores are undersize.
T06, T14
T14 broken
New T06 for each part; new T14.
Re-measure H06 and H14.
T06 is a new tool each part by the tool sheet.
T13 projection
Not recorded
At least 1.10 from the holder
The thread is now .270 deeper.
Program
O4417 Rev C
Delete O4417 and O4421-O4431, then load
O4417.nc. O9811 Rev F must be resident.
O4428 and O8417 are new and are in the
file.
G54; G55-G57
Punched out
Probe G54. Do not key G55-G57; the
program writes them.
Expected values below.
D02 and D10 wear stay at -.0002. With G54 as punched out (X-15.7395 Y-21.3340 Z-24.1172), after N28 the control
must show G55 X-23.2844 Z-26.4575; G56 X-8.1992 Z-26.4621; G57 X-15.5442 Z-22.3009, within .0002. For another
G54, the workbook's Offsets sheet works them out.

--- page 4 of 4 ---
0140-22817 Rev D   O4417 Rev D correction and retest report   TBFA-26-0419
Page 4 of 4
7. Proving the first part
Single block, rapid at 25 percent to the first cut of each tool. Stop at M01 after every tool and measure before calling the
next. If a size is out, do not correct it by wear unless the table says so.
Stop
Measure
Accept
If not
After N28
G55-G57
Within .0002 of expected
Stop. Check G54 and #501, #503.
T01, T02
Angled face at B35, and steps inside
Ø1.00 (note 8). Both pockets: size and
all walls
Face within ±.005, no step. 2.400 and
1.800 ±.005, 32 Ra max
Stop.
T03, T04
Right-end spots, then drilled holes, from
datum A
1.206 and 2.394 from A, position
within Ø.014
Stop before drilling: the table
center is wrong.
T06
ID and OD of all three grooves; depths
Section 4 values ±.003; depth ±.002
D06 wear moves ID and OD in
opposite directions. Use it only if
both need that. Otherwise stop.
T07
Spotface depth, P1-P4
.015 ±.005
Stop. Check H07.
T09, T10
Bores and counterbores
.7500-.7505; 1.250 ±.010 deep. 1.125
±.002; .250 ±.003 deep
Bore size: reset T09. Depth: stop.
T12
Sensor port
.5000-.5010, .75 min deep
Stop.
T13
GO and NO-GO plugs, P1-P4; depth
GO enters, NO-GO does not, .750
min full thread
GO tight: D13 wear -.0005 at a
time, not past -.0040, re-run from
N1300.
T14
10-32 plugs and depth. Stay in single
block and stop after the first hole on
each end
.500 min full thread
Short: change Z-.6 to Z-.68 in
N1412 and N1428 and re-run T14.
Then send the part to the CMM for a new, full first article, as APE-SQ-014 section 6 requires.
8. Assumptions
• The certificate's "as left" center, ±.0001, is still true. The check after N28 and the spot check after T03 would show
otherwise.
• A third blank is available, and OP10 left enough stock on its angled face for Rev D (.030 by the setup sheet).
• The 2B limits were calculated from ASME B1.1. Port thread depth is taken from datum A, as Detail F draws it.
• T14 has no more than three threads of lead; the tool sheet does not say. That gives the .506 depth.
• 6.110, 6.560 and the other locating dimensions are taken as basic, controlled by the profile and position tolerances.
Prepared by (programmer):
Approved by (programming supervisor):
Date:
```

## O4417\_RevD\_retest\_record.xlsx

[Open the file](output/O4417_RevD_retest_record.xlsx) · Excel workbook, 28 KB

**Sheet: Retest record**

| O4417 Rev D retest record - 0140-22817 Rev D Gas Manifold |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PO 4500718836 line 10, WO-588214. Compared with first article report TBFA-26-0419, S/N 001. Dimensions in inches. Record date 2026-03-12. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These are off-machine results: the program, subprograms and macros were run block by block in a verifier with the offsets on sheet "Offsets". No part has been cut. "Expected" rows depend on tool setting or finish and need measuring on the first part. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results: 61 conform in the verifier, 10 expected to conform and to be measured, 2 belong to OP10, 0 reject. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Char | Location | Requirement | Tolerance | Lower limit | Upper limit | S/N 001 measured | S/N 001 result | Verifier run of S/N 001 as cut | Corrected program: value | Corrected dev X | Corrected dev Y | Margin to nearest limit | Retest result | Source of value | Confirm on first part by |
| 1 | RH ring | Ø4.010 groove ID | ±.003 | 4.007 | 4.013 | 4.0101 | ACC | 4.01 | 4.01 |   |   | 0.003 | CONFORMS | Verifier | Pin / caliper at T06 M01, then CMM |
| 1 | LH ring | Ø4.010 groove ID | ±.003 | 4.007 | 4.013 | 4.0101 | ACC | 4.01 | 4.01 |   |   | 0.003 | CONFORMS | Verifier | Pin / caliper at T06 M01, then CMM |
| 2 | RH ring | Ø4.334 groove OD | ±.003 | 4.331 | 4.337 | 4.344 | REJ | 4.344 | 4.334 |   |   | 0.003 | CONFORMS | Verifier | Measure at T06 M01 together with ID, then CMM |
| 2 | LH ring | Ø4.334 groove OD | ±.003 | 4.331 | 4.337 | 4.3441 | REJ | 4.344 | 4.334 |   |   | 0.003 | CONFORMS | Verifier | Measure at T06 M01 together with ID, then CMM |
| 3 | RH ring | .104 groove depth | ±.002 | 0.102 | 0.106 | 0.104 | ACC | 0.104 | 0.104 |   |   | 0.002 | CONFORMS | Verifier | Depth mike at T06 M01 |
| 3 | LH ring | .104 groove depth | ±.002 | 0.102 | 0.106 | 0.1039 | ACC | 0.104 | 0.104 |   |   | 0.002 | CONFORMS | Verifier | Depth mike at T06 M01 |
| 4 | RH ring | True position A B C | Ø0.010 |   | 0.01 | 0.0004 | ACC | 0 | 0 | 0 | 0 | 0.01 | CONFORMS | Verifier | CMM |
| 4 | LH ring | True position A B C | Ø0.010 |   | 0.01 | 0.0004 | ACC | 0 | 0 | 0 | 0 | 0.01 | CONFORMS | Verifier | CMM |
| 5 | RH pocket | 2.400 wide | ±.005 | 2.395 | 2.405 | 2.3996 | ACC | 2.4 | 2.4 |   |   | 0.005 | CONFORMS | Verifier | Bore gage at T02 M01 |
| 5 | LH pocket | 2.400 wide | ±.005 | 2.395 | 2.405 | 2.4002 | ACC | 2.4 | 2.4 |   |   | 0.005 | CONFORMS | Verifier | Bore gage at T02 M01 |
| 6 | RH pocket | 1.800 high | ±.005 | 1.795 | 1.805 | 1.8004 | ACC | 1.8 | 1.8 |   |   | 0.005 | CONFORMS | Verifier | Bore gage at T02 M01 |
| 6 | LH pocket | 1.800 high | ±.005 | 1.795 | 1.805 | 1.7996 | ACC | 1.8 | 1.8 |   |   | 0.005 | CONFORMS | Verifier | Bore gage at T02 M01 |
| 7 | 8 corners | R.250 ±.005 |   | 0.245 | 0.255 | .249 - .252 | ACC | 0.25 | 0.25 |   |   | 0.005 | CONFORMS | Verifier | Radius gage / CMM |
| 8 | RH pocket | .750 deep | ±.005 | 0.745 | 0.755 | 0.7502 | ACC | 0.75 | 0.75 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T02 M01 |
| 8 | LH pocket | .750 deep | ±.005 | 0.745 | 0.755 | 0.7501 | ACC | 0.75 | 0.75 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T02 M01 |
| 9 | RH pocket walls | 32 Ra max |   |   | 32 | 22 - 25 Ra | ACC | Climb | 25 |   |   | 7 | EXPECTED | Expected from S/N 001 | Profilometer, all 4 walls, at T02 M01 |
| 9 | LH pocket walls | 32 Ra max |   |   | 32 | 51 - 58 Ra | REJ | Conventional | 25 |   |   | 7 | EXPECTED | Expected from S/N 001 | Profilometer, all 4 walls, at T02 M01 |
| 10 | P1 | True position A B C | Ø0.014 |   | 0.014 | 0.0004 | ACC | 0 | 0 | 0 | 0 | 0.014 | CONFORMS | Verifier | CMM |
| 10 | P2 | True position A B C | Ø0.014 |   | 0.014 | 0.0004 | ACC | 0 | 0 | 0 | 0 | 0.014 | CONFORMS | Verifier | CMM |
| 10 | P3 | True position A B C | Ø0.014 |   | 0.014 | 0 | ACC | 0 | 0 | 0 | 0 | 0.014 | CONFORMS | Verifier | CMM |
| 10 | P4 | True position A B C | Ø0.014 |   | 0.014 | 0.0002 | ACC | 0 | 0 | 0 | 0 | 0.014 | CONFORMS | Verifier | CMM |
| 11 | P1 | 1-1/16-12 UN-2B |   | 1.0084 | 1.0158 | GO enters 2 turns, stops | REJ | 1.0034 | 1.0121 |   |   | 0.0037 | CONFORMS | Verifier + thread data | GO / NO-GO plugs at T13 M01 |
| 11 | P2 | 1-1/16-12 UN-2B |   | 1.0084 | 1.0158 | GO enters 2 turns, stops | REJ | 1.0034 | 1.0121 |   |   | 0.0037 | CONFORMS | Verifier + thread data | GO / NO-GO plugs at T13 M01 |
| 11 | P3 | 1-1/16-12 UN-2B |   | 1.0084 | 1.0158 | GO does not start | REJ | 1.0034 | 1.0121 |   |   | 0.0037 | CONFORMS | Verifier + thread data | GO / NO-GO plugs at T13 M01 |
| 11 | P4 | 1-1/16-12 UN-2B |   | 1.0084 | 1.0158 | GO does not start | REJ | 1.0034 | 1.0121 |   |   | 0.0037 | CONFORMS | Verifier + thread data | GO / NO-GO plugs at T13 M01 |
| 12 | P1 - P4 | .750 min full thread |   | 0.75 |   | Not verified | N/V | 0.5167 | 0.7867 |   |   | 0.0367 | CONFORMS | Verifier | GO plug turns or thread depth gage at T13 M01 |
| 13 | P1 | .015 spotface | ±.005 | 0.01 | 0.02 | 0.0152 | ACC | 0.015 | 0.015 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T07 M01 |
| 13 | P2 | .015 spotface | ±.005 | 0.01 | 0.02 | 0.0146 | ACC | 0.015 | 0.015 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T07 M01 |
| 13 | P3 | .015 spotface | ±.005 | 0.01 | 0.02 | 0.0148 | ACC | 0.015 | 0.015 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T07 M01 |
| 13 | P4 | .015 spotface | ±.005 | 0.01 | 0.02 | 0.015 | ACC | 0.015 | 0.015 |   |   | 0.005 | CONFORMS | Verifier | Depth mike at T07 M01 |
| 14 | Angled face | Profile of a surface A B C | .010 (±.005) | -0.005 | 0.005 | -0.003 | ACC | -0.0031 | 0 |   |   | 0.005 | CONFORMS | Verifier | Indicate or probe at B35 at T01 M01, then CMM. Check for steps inside Ø1.00 (note 8) |
| 15 | Angled face | 35° ±.25° |   | 34.75 | 35.25 | 35.01° | ACC | 35 | 35 |   |   | 0.25 | CONFORMS | Verifier | CMM |
| 16 | Sensor port | Ø.5000 bore | +.0010/-.0000 | 0.5 | 0.501 | 0.5004 | ACC | 0.5004 | 0.5004 |   |   | 0.0004 | EXPECTED | Tool size | Air or pin gage at T12 M01 |
| 17 | Sensor port | True position A B C | Ø0.010 |   | 0.01 | 0.024 | REJ | 0.0242 | 0 | -0 | 0 | 0.01 | CONFORMS | Verifier | CMM |
| 18 | Sensor port | .75 min deep |   | 0.75 |   | .80 | ACC | 0.8 | 0.8 |   |   | 0.05 | CONFORMS | Verifier | Depth mike at T12 M01 |
| 19 | Sensor port groove | Ø.640 groove ID | ±.003 | 0.637 | 0.643 | 0.6299 | REJ | 0.63 | 0.64 |   |   | 0.003 | CONFORMS | Verifier | Measure at T06 M01 together with OD |
| 20 | Sensor port groove | Ø.916 groove OD | ±.003 | 0.913 | 0.919 | 0.926 | REJ | 0.926 | 0.916 |   |   | 0.003 | CONFORMS | Verifier | Measure at T06 M01 together with ID |
| 21 | Sensor port groove | .077 groove depth | ±.002 | 0.075 | 0.079 | 0.0769 | ACC | 0.077 | 0.077 |   |   | 0.002 | CONFORMS | Verifier | Depth mike from angled face at T06 M01 |
| 22 | RH end, upper bore | Ø.7500 bore | +.0005/-.0000 | 0.75 | 0.7505 | 0.7488 | REJ | 0.7488 | 0.7502 |   |   | 0.0002 | EXPECTED | Tool setting | Bore gage at T09 M01 |
| 22 | RH end, lower bore | Ø.7500 bore | +.0005/-.0000 | 0.75 | 0.7505 | 0.7487 | REJ | 0.7488 | 0.7502 |   |   | 0.0002 | EXPECTED | Tool setting | Bore gage at T09 M01 |
| 23 | RH end, upper bore | True position A B C | Ø0.010 |   | 0.01 | 0.0218 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0099 | CONFORMS | Verifier | Probe at B90 at T09 M01, then CMM |
| 23 | RH end, lower bore | True position A B C | Ø0.010 |   | 0.01 | 0.022 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0099 | CONFORMS | Verifier | Probe at B90 at T09 M01, then CMM |
| 24 | RH end, upper bore | 1.250 bore depth | ±.010 | 1.24 | 1.26 | 1.2486 | ACC | 1.2486 | 1.25 |   |   | 0.01 | CONFORMS | Verifier | Depth mike at T09 M01 |
| 24 | RH end, lower bore | 1.250 bore depth | ±.010 | 1.24 | 1.26 | 1.2486 | ACC | 1.2486 | 1.25 |   |   | 0.01 | CONFORMS | Verifier | Depth mike at T09 M01 |
| 25 | RH end, 8 holes | 10-32 UNF-2B |   | 0.1697 | 0.1736 | GO / NO-GO | ACC | Feed 25% fast | 0.171 |   |   | 0.0013 | EXPECTED | Tool size | GO / NO-GO plugs, first hole, at T14 |
| 26 | RH end, hole 1 (-0.594, +2.594) | True position A B C | Ø0.014 |   | 0.014 | 0.0224 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 2 (+0.594, +2.594) | True position A B C | Ø0.014 |   | 0.014 | 0.0222 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 3 (+0.594, +1.406) | True position A B C | Ø0.014 |   | 0.014 | 0.0218 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 4 (-0.594, +1.406) | True position A B C | Ø0.014 |   | 0.014 | 0.0224 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 5 (-0.594, -1.406) | True position A B C | Ø0.014 |   | 0.014 | 0.0216 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 6 (+0.594, -1.406) | True position A B C | Ø0.014 |   | 0.014 | 0.0224 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 7 (+0.594, -2.594) | True position A B C | Ø0.014 |   | 0.014 | 0.0222 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 26 | RH end, hole 8 (-0.594, -2.594) | True position A B C | Ø0.014 |   | 0.014 | 0.0218 | REJ | 0.0221 | 0.0001 | -0 | 0 | 0.0139 | CONFORMS | Verifier | Probe spots at T03 M01 (1.206 and 2.394 from A), then CMM |
| 27 | RH end, 8 holes | .500 min full thread |   | 0.5 |   | .53 min | ACC | Tap broke | 0.5062 |   |   | 0.0062 | EXPECTED | Programmed depth | GO plug turns, first hole, at T14 |
| 28 | LH end, upper bore | Ø1.125 counterbore | ±.002 | 1.123 | 1.127 | 1.1252 | ACC | 1.125 | 1.125 |   |   | 0.002 | CONFORMS | Verifier | Bore gage at T10 M01 |

… (18 more rows and more columns in the original file)

**Sheet: Offsets**

| Control settings and work offsets for the re-run, HMC-07 |   |   |   |   |   |
|---|---|---|---|---|---|
| Enter the probed G54 of the part in the yellow cells. G55-G57 then show what O9811 must write after block N28. Agree within .0002 or stop. |   |   |   |   |   |
| Item | X | Y | Z | B | Note |
| G54 as probed | -15.7395 | -21.334 | -24.1172 | 0 | Punch-out 2026-03-11 (S/N 002, pallet 2). Probe again for every part. |
| Table centre #501 / #503, program Rev D | -15.7418 |   | -33.4598 |   | Rotary certificate 26-0331, as left 25 Feb 2026: X -399.842 mm, Z -849.878 mm. Was -15.7480 / -33.4646 (14 Oct 2025). |
| Table centre from certificate, mm / 25.4 | -15.7418 |   | -33.4598 |   | Check on the line above. |
| G55 right end | -23.2844 | -21.334 | -26.4575 | 90 | Punch-out (old centre): X -23.2954  Z -26.4561 |
| G56 left end | -8.1992 | -21.334 | -26.4621 | 270 | Punch-out (old centre): X -8.2006  Z -26.4731 |
| G57 angled face | -15.5442 | -21.334 | -22.3009 | 35 | Punch-out (old centre, Rev C location): X -15.5563  Z -22.3040 |
| Offset | In control 2026-03-11 | Set for re-run | Change |   | Reason |
| D06 wear (T06) | -0.005 | 0 | 0.005 |   | Wear was used to hide the ring groove program error. If a new T06 is loaded, enter half of (measured - .1250). |
| D13 wear (T13) | -0.008 | -0.0025 | 0.0055 |   | Presetter value: half of (.7400 - .7450). The new macro reads wear. Left at -.0080 the threads would be .011 large on pitch diameter (1.0231) and scrap. |
| D13 geometry | 0.3725 | 0.3725 | 0 |   | No change. |
| D02 wear (T02) | -0.0002 | -0.0002 | 0 |   | No change. |
| D10 wear (T10) | -0.0002 | -0.0002 | 0 |   | No change. |
| T09 boring head diameter | 0.7488 | 0.7502 | 0.0014 |   | Card size .7502 ±.0001. Re-measure H09 after setting. |
| H06, H09, H14 |   | Re-measure |   |   | New T06 for each part, T09 reset, new T14 tap (the last one broke on S/N 001). Other H values stay as punched out. |

**Sheet: Moves and clearance**

| Table moves, rapid height and clearance, corrected program |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tool | Table | Lowest rapid across the face (tip above face) | Block | Crosses raised pad? | Clearance over pad | Minimum .250 met? |
| T01 | B0 | 2 | N114 | Yes | 1.5 | Yes |
| T02 | B0 | 2 | N214 | Yes | 1.5 | Yes |
| T03 | B0 | 2 | N312 | Yes | 1.5 | Yes |
| T03 | B90 | 2 | N348 | No | - | Not applicable |
| T03 | B270 | 2 | N366 | No | - | Not applicable |
| T04 | B90 | 2 | N412 | No | - | Not applicable |
| T04 | B270 | 2 | N426 | No | - | Not applicable |
| T05 | B0 | 2 | N512 | Yes | 1.5 | Yes |
| T06 | B0 | 2 | N614 | Yes | 1.5 | Yes |
| T07 | B0 | 0.95 | N712 | Yes | 0.45 | Yes |
| T08 | B90 | 2 | N812 | No | - | Not applicable |
| T08 | B270 | 2 | N826 | No | - | Not applicable |
| T09 | B90 | 2 | N912 | No | - | Not applicable |
| T10 | B270 | 2 | N1012 | No | - | Not applicable |
| T13 | B0 | 2 | N1312 | Yes | 1.5 | Yes |
| T14 | B90 | 2 | N1414 | No | - | Not applicable |
| T14 | B270 | 2 | N1430 | No | - | Not applicable |
| Tools and positions not listed rapid across the part only at Z home. |   |   |   |   |   |   |
| T07 heights are to the pilot tip, which stands 1.050 ahead of the land that H07 is set on. |   |   |   |   |   |   |
| T13 now lifts to Z2.000 between all four ports. Under Rev C it crossed from P1 to P2 at Z.100. |   |   |   |   |   |   |
| No rapid or feed path passes over a toe clamp (tops .750 above datum A) below Z home. Clamps modelled X ±4.4 to ±5.2, \|Y\| over 4.1; pad X ±.600, Y ±1.000, .500 high. |   |   |   |   |   |   |
| All table indexes and tool changes occur at G28 Z0. Mirror image is off at every tool change, index, G28 and offset change. |   |   |   |   |   |   |
| Holder bodies, fixture F-2207 and machine travel limits are not in the job file and were not modelled. Axis range differs from Rev C by less than .013. T13 goes .270 deeper: check that it projects at least 1.10 from the holder. |   |   |   |   |   |   |

**Sheet: Program changes**

| O4417 Rev C to Rev D, block by block |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Block | Rev C | Rev D | Why | Characteristics |
| 0 | Header | DRG REV C, PROG REV C | DRG REV D, PROG REV D, one line per change. Programmer name left to be entered at release. | TB-MP-207 section 2 | - |
| 1 | N20, N22 | #501=-15.7480  #503=-33.4646 | #501=-15.7418  #503=-33.4598 | Table centre moved when the table was reseated on 25 Feb 2026 | 17, 23, 26, 29 (also moves 14, 24, 30, 32) |
| 2 | N28 | X6.55 | X6.56 | Drawing Rev D moved the sensor port and angled face | 14, 17 |
| 3 | N212 - N216 | G51.1 X0 / M98 P4422 / G50.1 X0 | M98 P4428 (new sub O4428: the same path at X-3.5, not mirrored) | Mirroring turned the wall pass into a conventional cut | 9 (LH) |
| 4 | N1307 - N1324 | G65 P9137 ... Z-.6 D1.0625, P3 and P4 under G51.1 | G65 P8417 ... Z-.87 D1.0662 at true X signs, mirror off | Mirror gave left-hand threads; macro ignored D wear; depth short | 11, 12 |
| 5 | O8417 (new) | - | Same path as O9137, reads D geometry + D wear, ends at Z2.000. This part only. | Library macro O9137 is locked and shared, so it was not touched | 11, 12 |
| 6 | N1412, N1428 | F31.25 | F25. | 800 rpm x .03125 pitch = 25.0 in/min | 25, 27, 31, 33 |
| 7 | O4426 ID wall | X5.51 / G02 I-2.01 | X5.505 / G02 I-2.005 | Rev C path cut 4.020 diameter; drawing is 4.010 | 1, 2 (19, 20 through D06) |
| All other blocks, speeds, feeds and the tool order T01-T14 are unchanged. Mirror image is kept for T01, T03, T05, T06 and T07, where it causes no departure. |   |   |   |   |   |

**Sheet: Method check**

| How far the verifier can be trusted |   |   |   |
|---|---|---|---|
| The verifier reads the .nc file and macro O9811 as the control would: macro arithmetic, G65 / M98 calls, G10, mirror image, cutter compensation and canned cycles. |   |   |   |
| Tool paths are turned back onto the part about the true table centre (-399.842, -849.878 mm) with the measured tool diameters. |   |   |   |
| It was first given the Rev C program with the final S/N 001 settings (D06 wear -.0050, D13 wear -.0080, T09 at .7488). It reproduced every S/N 001 reject that has a dimension, and gave the G55-G57 values in the punch-out to .0001. |   |   |   |
| The table lists the largest differences between the CMM and the verifier for S/N 001 (measured - verifier), out of 83 comparisons. |   |   |   |
| Char | Location | Quantity | Difference |
| 6 | RH pocket | Size, depth or deviation | 0.0004 |
| 13 | P2 | Size, depth or deviation | -0.0004 |
| 5 | RH pocket | Size, depth or deviation | -0.0004 |
| 6 | LH pocket | Size, depth or deviation | -0.0004 |
| 32 | LH end, hole 8 (-0.594, -2.594) | Position X | -0.0002 |
| 26 | RH end, hole 5 (-0.594, -1.406) | Position X | 0.0002 |
| 5 | LH pocket | Size, depth or deviation | 0.0002 |
| 10 | P1 | Position Y | 0.0002 |
| Differences come from cutting and measuring, which the verifier leaves out (CMM uncertainty .0003). Expect the same scatter on the next part. |   |   |   |
| Not simulated: surface finish, tool deflection, thermal growth, tap lead length, OP10 surfaces. |   |   |   |
| S/N 001 tapped holes were compared at the No. 21 drilled position, since the holes were finished by hand. |   |   |   |
