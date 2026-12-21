# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_James\_PRC-4731.docx

[Open the file](output/Note_to_James_PRC-4731.docx) · Word document, 38 KB

**To:** James Sandoval **From:** Mill programming **Date:** August 17, 2026  
**Subject:** PRC-4731 Rev B programs for Mill 7, WO 26-1187

Both programs and the setup sheet are ready. I checked the code by computer against the DXF for size, and against F-231 for clamp and holder clearance. It has not been run on the mill, so the first half gets the prove-out steps on the setup sheet. Please have the programmer initial line on that sheet signed before it goes out.

##### I need your OK: hold after the first star

Randy runs one -1 and one -2 on Wednesday and stops. Both sit in the QC lab overnight and Crystal measures them Thursday morning. The other ten run Thursday night, about 3 hours. If the pocket centers are all off by the same amount, we can rescale and repost before second shift. That risks two blanks, not twelve. The hold is on the setup sheet, so cross it off if you don’t want it.

##### What I decided

- **The programs cut big for heat.** In February the parts were right on the machine at 79 F and .0136 in toward center at 68 F. Everything shrank by the same proportion, even the drilled holes. Mill 7’s bay averages 88 F on second shift, so the same approach would put these pockets .026 in, with ±.008 allowed. I multiplied all X and Y by 1.00222. The plate has to read 85 to 91 F. By calculation the pocket centers finish at 11.937 from an 88 F plate, 11.941 from 85 and 11.933 from 91.

- **Windows are finished before the hub clamp goes on.** The clamp is now 1.00 thick. In February’s order the tool holder would hit it. The windows are cut fully to chips, so the one M00 is only to blow off and bolt on the clamp.

- **The -2 has its own path.** A mirrored -1 would put the R.500 lead relief on the wrong side of every pocket.

- **Three new cutters from the crib.** Two .375 O-flutes (T11, T15), because the Rev B R.250 window corners are too tight for the .500. One .500 O-flute replaces the welded T9. Counterbores are milled, because T12 is .6245 and the low limit is .630.

- **Time** is about 13 minutes a half with the stop, by calculation. We quoted 24.

- **One departure from PS-14:** T14 runs twice, so its second start is N114 instead of a repeated N14.

##### Randy’s ideas

| Put .013 in the D for the profile        | **No.** D moves the pocket wall, not the pocket center. .013 would put the pocket radius out by .0065 (±.005 allowed) and leave the centers where they were.                              |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The tool is pushing or the comp is off   | **No.** Pocket radius was in on the CMM. The drilled bolt holes came in too, and comp has no effect on a drilled hole.                                                                    |
| The pockets were right on at the machine | **Yes, at 79 F.** His readings were good. The part shrank afterward. This time he should read 11.9635, not 11.937.                                                                        |
| Knock the feed back to F12               | **No, it needs to go up.** F24 at S8100 is a .003 chip. At half feed it was .0015, which rubs and melts, and F12 is that same .0015. The .375 finish cuts now run S7000 F84, a .012 chip. |
| Play with the feed from there            | **Yes, but only up:** 100 to 120 percent. If it still strings, drop the spindle 10 percent.                                                                                               |

##### Before the first blank goes on

- **Randy:** Keep the blanks by Mill 7. Out of the stockroom (about 75 F) they would finish about .017 too big at 68 F. Wipe off the hub job’s coolant and steel chips. Enter the new D values, because February’s may still be in the control.

- **Crystal, by Wednesday:** Please check the IR gun against something at a known temperature. My correction rests on February’s 79 F reading, and the 85 to 91 limit depends on the gun too.

- **Crystal, on the first star:** Stand the halves on edge overnight and measure at 68 F. Hot readings will look .026 big, and that is not a reject. Pocket 1 is split, so check it with the halves together. If Op 10 bored the blanks warm, R 2.500 may read up to .005 small. That is in tolerance, but please try the star on its hub.

## O47311.nc

[Open the file](output/O47311.nc) · machine code (G-code), 18 KB

```
%
O47311 (PRC-4731-1 REV B  15P INFEED STAR  -1 HALF)
(CUST ALAFIA GROVE JUICE CO.   WO 26-1187   OP 20)
(PROG MILL PROGRAMMING   08/17/26   MILL 7 HAAS VF-3)
(MATL 1.00 UHMW-PE VIRGIN NATURAL   BLANK 27.0 X 13.5 X 1.000)
(FIXTURE F-231 REV B   G54 X-20.000 Y-16.500)
(X0 CTR OF BORE   Y0 SPLIT EDGE   Z0 1.000 ABOVE SPOILBOARD)
(C BORE SIDE UP   BODY TO Y PLUS)
(-----------------------------------------------)
(COORDINATES ARE CUT SIZE AT 88 F PLATE TEMP)
(PRINT X 1.00222. PART SHRINKS TO PRINT AT 68 F)
(PLATE MUST READ 85 TO 91 F OR DO NOT RUN)
(POCKET CENTERS READ R 11.9635 AT MACHINE, NOT 11.937)
(-----------------------------------------------)
(THIS IS THE -1 HALF. NOT INTERCHANGEABLE WITH O47312)
(HALF POCKET IS AT X PLUS END OF SPLIT EDGE)
(SETTING 40 DIAMETER   MIRROR OFF   ALL D WEAR ZERO)
(T3  .500 SPOT DRILL 90 DEG       H03  NO D)
(T5  .406 DRILL                   H05  NO D)
(T7  .750 END MILL 3 FL POLISHED  H07  NO D)
(T9  .500 O-FLUTE EM-0500-O1 NEW  H09  D29 = .5595 ROUGH)
(T11 .375 O-FLUTE EM-0375-O1 NEW  H11  D11 = .3748)
(T14 .500 X 90 CHAMFER MILL       H14  D14 = .1400)
(T15 .375 O-FLUTE EM-0375-O1 NEW  H15  D15 = .3748)
(T14 RUNS TWICE. SECOND TIME IS N114)
(N9 N15 N114 NEED HUB CLAMP ON. N3 N5 N7 N11 N14 NEED IT OFF)

G00 G17 G20 G40 G49 G80 G90
G53 Z0.

N3 (SPOT BOLT HOLES)
T3 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S1800 M03
G43 H03 Z2. M83
G98 G81 Z-.1 R.1 F15.
X1.3424 Y3.2408
X-1.3424 Y3.2408
X-3.2408 Y1.3424
G80
M84
G00 G53 Z0. M05
M01

N5 (DRILL .406 THRU 4X)
T5 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S1500 M03
G43 H05 Z2. M83
G98 G83 Z-1.16 Q.3 R.1 F15.
X1.3424 Y3.2408
X-1.3424 Y3.2408
X-3.2408 Y1.3424
G80
M84
G00 G53 Z0. M05
M01

N7 (CLEAR OUT WINDOWS - NO SLUGS - LEAVES .030 ON WALLS)
T7 M06
G00 G17 G40 G80 G90 G54 X6.1956 Y3.577 S5000 M03
G43 H07 Z2. M83
(WINDOW 1)
G00 X6.1956 Y3.577
Z.2
G01 Z0.03 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.0513 F100.
G01 X5.0382 Y4.069 Z-0.0957
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.2243
G01 X6.7304 Y2.4253 Z-0.2687
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-0.35
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z.2
G00 X6.1956 Y3.577
G01 Z-0.32 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.4013 F100.
G01 X5.0382 Y4.069 Z-0.4457
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.5743
G01 X6.7304 Y2.4253 Z-0.6187
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-0.7
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z.2
G00 X6.1956 Y3.577
G01 Z-0.67 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.7491 F100.
G01 X5.0382 Y4.069 Z-0.7924
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.9176
G01 X6.7304 Y2.4253 Z-0.9609
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-1.04
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z2.
(WINDOW 2)
G00 X0. Y7.1541
Z.2
G01 Z0.03 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.0513 F100.
G01 X-1.0048 Y6.3977 Z-0.0957
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.2243
G01 X1.2649 Y7.0414 Z-0.2687
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-0.35
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z.2
G00 X0. Y7.1541
G01 Z-0.32 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.4013 F100.
G01 X-1.0048 Y6.3977 Z-0.4457
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.5743
G01 X1.2649 Y7.0414 Z-0.6187
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-0.7
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z.2
G00 X0. Y7.1541
G01 Z-0.67 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.7491 F100.
G01 X-1.0048 Y6.3977 Z-0.7924
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.9176
G01 X1.2649 Y7.0414 Z-0.9609
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-1.04
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z2.
(WINDOW 3)
G00 X-6.1956 Y3.577
Z.2
G01 Z0.03 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.0513 F100.
G01 X-6.0429 Y2.3287 Z-0.0957
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.2243
G01 X-5.4656 Y4.6161 Z-0.2687
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-0.35
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z.2
G00 X-6.1956 Y3.577
G01 Z-0.32 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.4013 F100.
G01 X-6.0429 Y2.3287 Z-0.4457
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.5743
G01 X-5.4656 Y4.6161 Z-0.6187
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-0.7
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z.2
G00 X-6.1956 Y3.577
G01 Z-0.67 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.7491 F100.
G01 X-6.0429 Y2.3287 Z-0.7924
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.9176
G01 X-5.4656 Y4.6161 Z-0.9609
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-1.04
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z2.
M84
G00 G53 Z0. M05
M01

N11 (COUNTERBORES AND FINISH WINDOWS)
T11 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S7000 M03
G43 H11 Z2. M83
G00 X3.2408 Y1.3424
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X1.3424 Y3.2408
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X-1.3424 Y3.2408
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X-3.2408 Y1.3424
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
(FINISH WINDOW 1)
G00 X5.9888 Y3.4577
Z.2
G01 Z-1.04 F60.
G41 D11 X7.2813 Y3.6265 F84.
G03 X7.4644 Y4.3095 I-0.25 J0.433
G03 X5.5074 Y6.63 I-7.4644 J-4.3095
G03 X5.1499 Y6.5915 I-0.1601 J-0.1927
G01 X3.2357 Y4.1415
G03 X3.2697 Y3.7974 I0.1975 J-0.1542
G02 X4.9235 Y0.9329 I-3.2697 J-3.7974
G03 X5.2045 Y0.7315 I0.2462 J0.0467
G01 X8.2834 Y1.1642
G03 X8.4955 Y1.4546 I-0.0349 J0.2481
G03 X7.4644 Y4.3095 I-8.4955 J-1.4546
G03 X6.7813 Y4.4926 I-0.4331 J-0.25
G40 G01 X5.9888 Y3.4577
G00 Z2.
(FINISH WINDOW 2)
G00 X0. Y6.9153
Z.2
G01 Z-1.04 F60.
G41 D11 X0.5 Y8.1191 F84.
G03 X0. Y8.6191 I-0.5 J0.
G03 X-2.9881 Y8.0846 I0. J-8.6191
G03 X-3.1335 Y7.7557 I0.0869 J-0.235
G01 X-1.9688 Y4.873
G03 X-1.6538 Y4.7303 I0.2323 J0.0938
G02 X1.6538 Y4.7303 I1.6538 J-4.7303
G03 X1.9688 Y4.873 I0.0827 J0.2365
G01 X3.1335 Y7.7557
G03 X2.9881 Y8.0846 I-0.2323 J0.0939
G03 X0. Y8.6191 I-2.9881 J-8.0846
G03 X-0.5 Y8.1191 I0. J-0.5
G40 G01 X0. Y6.9153
G00 Z2.
(FINISH WINDOW 3)
G00 X-5.9888 Y3.4577
Z.2
G01 Z-1.04 F60.
G41 D11 X-6.7813 Y4.4926 F84.
G03 X-7.4644 Y4.3095 I-0.25 J-0.4331
G03 X-8.4955 Y1.4546 I7.4644 J-4.3095
G03 X-8.2834 Y1.1642 I0.247 J-0.0423
G01 X-5.2045 Y0.7315
G03 X-4.9235 Y0.9329 I0.0348 J0.2481
G02 X-3.2697 Y3.7974 I4.9235 J-0.9329
G03 X-3.2357 Y4.1415 I-0.1635 J0.1899
G01 X-5.1499 Y6.5915
G03 X-5.5074 Y6.63 I-0.1974 J-0.1542
G03 X-7.4644 Y4.3095 I5.5074 J-6.63
G03 X-7.2813 Y3.6265 I0.4331 J-0.25
G40 G01 X-5.9888 Y3.4577
G00 Z2.
M84
G00 G53 Z0. M05
M01

N14 (CHAMFER WINDOWS .030 - BEFORE HUB CLAMP)
T14 M06
G00 G17 G40 G80 G90 G54 X5.9888 Y3.4577 S7000 M03
G43 H14 Z2. M83
(CHAMFER WINDOW 1)
G00 X5.9888 Y3.4577
Z.2
G01 Z-0.1 F60.
G41 D14 X7.2813 Y3.6265 F70.
G03 X7.4644 Y4.3095 I-0.25 J0.433
G03 X5.5074 Y6.63 I-7.4644 J-4.3095
G03 X5.1499 Y6.5915 I-0.1601 J-0.1927
G01 X3.2357 Y4.1415
G03 X3.2697 Y3.7974 I0.1975 J-0.1542
G02 X4.9235 Y0.9329 I-3.2697 J-3.7974
G03 X5.2045 Y0.7315 I0.2462 J0.0467
G01 X8.2834 Y1.1642
G03 X8.4955 Y1.4546 I-0.0349 J0.2481
G03 X7.4644 Y4.3095 I-8.4955 J-1.4546
G03 X6.7813 Y4.4926 I-0.4331 J-0.25
G40 G01 X5.9888 Y3.4577
G00 Z2.
(CHAMFER WINDOW 2)
G00 X0. Y6.9153
Z.2
G01 Z-0.1 F60.
G41 D14 X0.5 Y8.1191 F70.
G03 X0. Y8.6191 I-0.5 J0.
G03 X-2.9881 Y8.0846 I0. J-8.6191
G03 X-3.1335 Y7.7557 I0.0869 J-0.235
G01 X-1.9688 Y4.873
G03 X-1.6538 Y4.7303 I0.2323 J0.0938
G02 X1.6538 Y4.7303 I1.6538 J-4.7303
G03 X1.9688 Y4.873 I0.0827 J0.2365
G01 X3.1335 Y7.7557
G03 X2.9881 Y8.0846 I-0.2323 J0.0939
G03 X0. Y8.6191 I-2.9881 J-8.0846
G03 X-0.5 Y8.1191 I0. J-0.5
G40 G01 X0. Y6.9153
G00 Z2.
(CHAMFER WINDOW 3)
G00 X-5.9888 Y3.4577
Z.2
G01 Z-0.1 F60.
G41 D14 X-6.7813 Y4.4926 F70.
G03 X-7.4644 Y4.3095 I-0.25 J-0.4331
G03 X-8.4955 Y1.4546 I7.4644 J-4.3095
G03 X-8.2834 Y1.1642 I0.247 J-0.0423

… (the rest is in the original file)
```

## O47312.nc

[Open the file](output/O47312.nc) · machine code (G-code), 18 KB

```
%
O47312 (PRC-4731-2 REV B  15P INFEED STAR  -2 HALF)
(CUST ALAFIA GROVE JUICE CO.   WO 26-1187   OP 20)
(PROG MILL PROGRAMMING   08/17/26   MILL 7 HAAS VF-3)
(MATL 1.00 UHMW-PE VIRGIN NATURAL   BLANK 27.0 X 13.5 X 1.000)
(FIXTURE F-231 REV B   G54 X-20.000 Y-16.500)
(X0 CTR OF BORE   Y0 SPLIT EDGE   Z0 1.000 ABOVE SPOILBOARD)
(C BORE SIDE UP   BODY TO Y PLUS)
(-----------------------------------------------)
(COORDINATES ARE CUT SIZE AT 88 F PLATE TEMP)
(PRINT X 1.00222. PART SHRINKS TO PRINT AT 68 F)
(PLATE MUST READ 85 TO 91 F OR DO NOT RUN)
(POCKET CENTERS READ R 11.9635 AT MACHINE, NOT 11.937)
(-----------------------------------------------)
(THIS IS THE -2 HALF. NOT INTERCHANGEABLE WITH O47311)
(HALF POCKET IS AT X MINUS END OF SPLIT EDGE)
(SETTING 40 DIAMETER   MIRROR OFF   ALL D WEAR ZERO)
(T3  .500 SPOT DRILL 90 DEG       H03  NO D)
(T5  .406 DRILL                   H05  NO D)
(T7  .750 END MILL 3 FL POLISHED  H07  NO D)
(T9  .500 O-FLUTE EM-0500-O1 NEW  H09  D29 = .5595 ROUGH)
(T11 .375 O-FLUTE EM-0375-O1 NEW  H11  D11 = .3748)
(T14 .500 X 90 CHAMFER MILL       H14  D14 = .1400)
(T15 .375 O-FLUTE EM-0375-O1 NEW  H15  D15 = .3748)
(T14 RUNS TWICE. SECOND TIME IS N114)
(N9 N15 N114 NEED HUB CLAMP ON. N3 N5 N7 N11 N14 NEED IT OFF)

G00 G17 G20 G40 G49 G80 G90
G53 Z0.

N3 (SPOT BOLT HOLES)
T3 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S1800 M03
G43 H03 Z2. M83
G98 G81 Z-.1 R.1 F15.
X1.3424 Y3.2408
X-1.3424 Y3.2408
X-3.2408 Y1.3424
G80
M84
G00 G53 Z0. M05
M01

N5 (DRILL .406 THRU 4X)
T5 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S1500 M03
G43 H05 Z2. M83
G98 G83 Z-1.16 Q.3 R.1 F15.
X1.3424 Y3.2408
X-1.3424 Y3.2408
X-3.2408 Y1.3424
G80
M84
G00 G53 Z0. M05
M01

N7 (CLEAR OUT WINDOWS - NO SLUGS - LEAVES .030 ON WALLS)
T7 M06
G00 G17 G40 G80 G90 G54 X6.1956 Y3.577 S5000 M03
G43 H07 Z2. M83
(WINDOW 1)
G00 X6.1956 Y3.577
Z.2
G01 Z0.03 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.0513 F100.
G01 X5.0382 Y4.069 Z-0.0957
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.2243
G01 X6.7304 Y2.4253 Z-0.2687
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-0.35
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z.2
G00 X6.1956 Y3.577
G01 Z-0.32 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.4013 F100.
G01 X5.0382 Y4.069 Z-0.4457
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.5743
G01 X6.7304 Y2.4253 Z-0.6187
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-0.7
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z.2
G00 X6.1956 Y3.577
G01 Z-0.67 F100.
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 Z-0.7491 F100.
G01 X5.0382 Y4.069 Z-0.7924
G02 X6.0429 Y2.3287 I-5.0382 J-4.069 Z-0.9176
G01 X6.7304 Y2.4253 Z-0.9609
G03 X6.1956 Y3.577 I-6.7304 J-2.4253 Z-1.04
G03 X5.4656 Y4.6161 I-6.1956 J-3.577 F165.
G01 X5.0382 Y4.069
G02 X6.0429 Y2.3287 I-5.0382 J-4.069
G01 X6.7304 Y2.4253
G03 X6.1956 Y3.577 I-6.7304 J-2.4253
G01 X6.6546 Y3.842
G03 X5.4324 Y5.4345 I-6.6546 J-3.842
G01 X4.352 Y4.0517
G02 X5.6849 Y1.7431 I-4.352 J-4.0517
G01 X7.4226 Y1.9874
G03 X6.6546 Y3.842 I-7.4226 J-1.9874
G01 X7.1136 Y4.107
G03 X5.3701 Y6.2156 I-7.1136 J-4.107
G01 X3.6443 Y4.0067
G02 X5.292 Y1.1527 I-3.6443 J-4.0067
G01 X8.0679 Y1.5428
G03 X7.1136 Y4.107 I-8.0679 J-1.5428
G00 Z2.
(WINDOW 2)
G00 X0. Y7.1541
Z.2
G01 Z0.03 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.0513 F100.
G01 X-1.0048 Y6.3977 Z-0.0957
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.2243
G01 X1.2649 Y7.0414 Z-0.2687
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-0.35
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z.2
G00 X0. Y7.1541
G01 Z-0.32 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.4013 F100.
G01 X-1.0048 Y6.3977 Z-0.4457
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.5743
G01 X1.2649 Y7.0414 Z-0.6187
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-0.7
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z.2
G00 X0. Y7.1541
G01 Z-0.67 F100.
G03 X-1.2649 Y7.0414 I0. J-7.1541 Z-0.7491 F100.
G01 X-1.0048 Y6.3977 Z-0.7924
G02 X1.0048 Y6.3977 I1.0048 J-6.3977 Z-0.9176
G01 X1.2649 Y7.0414 Z-0.9609
G03 X0. Y7.1541 I-1.2649 J-7.0414 Z-1.04
G03 X-1.2649 Y7.0414 I0. J-7.1541 F165.
G01 X-1.0048 Y6.3977
G02 X1.0048 Y6.3977 I1.0048 J-6.3977
G01 X1.2649 Y7.0414
G03 X0. Y7.1541 I-1.2649 J-7.0414
G01 X0. Y7.6841
G03 X-1.9902 Y7.4219 I0. J-7.6841
G01 X-1.3328 Y5.7948
G02 X1.3328 Y5.7948 I1.3328 J-5.7948
G01 X1.9902 Y7.4219
G03 X0. Y7.6841 I-1.9902 J-7.4219
G01 X0. Y8.2141
G03 X-2.6978 Y7.7584 I0. J-8.2141
G01 X-1.6477 Y5.1594
G02 X1.6477 Y5.1594 I1.6477 J-5.1594
G01 X2.6978 Y7.7584
G03 X0. Y8.2141 I-2.6978 J-7.7584
G00 Z2.
(WINDOW 3)
G00 X-6.1956 Y3.577
Z.2
G01 Z0.03 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.0513 F100.
G01 X-6.0429 Y2.3287 Z-0.0957
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.2243
G01 X-5.4656 Y4.6161 Z-0.2687
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-0.35
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z.2
G00 X-6.1956 Y3.577
G01 Z-0.32 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.4013 F100.
G01 X-6.0429 Y2.3287 Z-0.4457
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.5743
G01 X-5.4656 Y4.6161 Z-0.6187
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-0.7
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z.2
G00 X-6.1956 Y3.577
G01 Z-0.67 F100.
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 Z-0.7491 F100.
G01 X-6.0429 Y2.3287 Z-0.7924
G02 X-5.0382 Y4.069 I6.0429 J-2.3287 Z-0.9176
G01 X-5.4656 Y4.6161 Z-0.9609
G03 X-6.1956 Y3.577 I5.4656 J-4.6161 Z-1.04
G03 X-6.7304 Y2.4253 I6.1956 J-3.577 F165.
G01 X-6.0429 Y2.3287
G02 X-5.0382 Y4.069 I6.0429 J-2.3287
G01 X-5.4656 Y4.6161
G03 X-6.1956 Y3.577 I5.4656 J-4.6161
G01 X-6.6546 Y3.842
G03 X-7.4226 Y1.9874 I6.6546 J-3.842
G01 X-5.6849 Y1.7431
G02 X-4.352 Y4.0517 I5.6849 J-1.7431
G01 X-5.4324 Y5.4345
G03 X-6.6546 Y3.842 I5.4324 J-5.4345
G01 X-7.1136 Y4.107
G03 X-8.0679 Y1.5428 I7.1136 J-4.107
G01 X-5.292 Y1.1527
G02 X-3.6443 Y4.0067 I5.292 J-1.1527
G01 X-5.3701 Y6.2156
G03 X-7.1136 Y4.107 I5.3701 J-6.2156
G00 Z2.
M84
G00 G53 Z0. M05
M01

N11 (COUNTERBORES AND FINISH WINDOWS)
T11 M06
G00 G17 G40 G80 G90 G54 X3.2408 Y1.3424 S7000 M03
G43 H11 Z2. M83
G00 X3.2408 Y1.3424
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X1.3424 Y3.2408
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X-1.3424 Y3.2408
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
G00 X-3.2408 Y1.3424
Z.1
G13 Z-.4 I0.3207 F40. D11
G00 Z2.
(FINISH WINDOW 1)
G00 X5.9888 Y3.4577
Z.2
G01 Z-1.04 F60.
G41 D11 X7.2813 Y3.6265 F84.
G03 X7.4644 Y4.3095 I-0.25 J0.433
G03 X5.5074 Y6.63 I-7.4644 J-4.3095
G03 X5.1499 Y6.5915 I-0.1601 J-0.1927
G01 X3.2357 Y4.1415
G03 X3.2697 Y3.7974 I0.1975 J-0.1542
G02 X4.9235 Y0.9329 I-3.2697 J-3.7974
G03 X5.2045 Y0.7315 I0.2462 J0.0467
G01 X8.2834 Y1.1642
G03 X8.4955 Y1.4546 I-0.0349 J0.2481
G03 X7.4644 Y4.3095 I-8.4955 J-1.4546
G03 X6.7813 Y4.4926 I-0.4331 J-0.25
G40 G01 X5.9888 Y3.4577
G00 Z2.
(FINISH WINDOW 2)
G00 X0. Y6.9153
Z.2
G01 Z-1.04 F60.
G41 D11 X0.5 Y8.1191 F84.
G03 X0. Y8.6191 I-0.5 J0.
G03 X-2.9881 Y8.0846 I0. J-8.6191
G03 X-3.1335 Y7.7557 I0.0869 J-0.235
G01 X-1.9688 Y4.873
G03 X-1.6538 Y4.7303 I0.2323 J0.0938
G02 X1.6538 Y4.7303 I1.6538 J-4.7303
G03 X1.9688 Y4.873 I0.0827 J0.2365
G01 X3.1335 Y7.7557
G03 X2.9881 Y8.0846 I-0.2323 J0.0939
G03 X0. Y8.6191 I-2.9881 J-8.0846
G03 X-0.5 Y8.1191 I0. J-0.5
G40 G01 X0. Y6.9153
G00 Z2.
(FINISH WINDOW 3)
G00 X-5.9888 Y3.4577
Z.2
G01 Z-1.04 F60.
G41 D11 X-6.7813 Y4.4926 F84.
G03 X-7.4644 Y4.3095 I-0.25 J-0.4331
G03 X-8.4955 Y1.4546 I7.4644 J-4.3095
G03 X-8.2834 Y1.1642 I0.247 J-0.0423
G01 X-5.2045 Y0.7315
G03 X-4.9235 Y0.9329 I0.0348 J0.2481
G02 X-3.2697 Y3.7974 I4.9235 J-0.9329
G03 X-3.2357 Y4.1415 I-0.1635 J0.1899
G01 X-5.1499 Y6.5915
G03 X-5.5074 Y6.63 I-0.1974 J-0.1542
G03 X-7.4644 Y4.3095 I5.5074 J-6.63
G03 X-7.2813 Y3.6265 I0.4331 J-0.25
G40 G01 X-5.9888 Y3.4577
G00 Z2.
M84
G00 G53 Z0. M05
M01

N14 (CHAMFER WINDOWS .030 - BEFORE HUB CLAMP)
T14 M06
G00 G17 G40 G80 G90 G54 X5.9888 Y3.4577 S7000 M03
G43 H14 Z2. M83
(CHAMFER WINDOW 1)
G00 X5.9888 Y3.4577
Z.2
G01 Z-0.1 F60.
G41 D14 X7.2813 Y3.6265 F70.
G03 X7.4644 Y4.3095 I-0.25 J0.433
G03 X5.5074 Y6.63 I-7.4644 J-4.3095
G03 X5.1499 Y6.5915 I-0.1601 J-0.1927
G01 X3.2357 Y4.1415
G03 X3.2697 Y3.7974 I0.1975 J-0.1542
G02 X4.9235 Y0.9329 I-3.2697 J-3.7974
G03 X5.2045 Y0.7315 I0.2462 J0.0467
G01 X8.2834 Y1.1642
G03 X8.4955 Y1.4546 I-0.0349 J0.2481
G03 X7.4644 Y4.3095 I-8.4955 J-1.4546
G03 X6.7813 Y4.4926 I-0.4331 J-0.25
G40 G01 X5.9888 Y3.4577
G00 Z2.
(CHAMFER WINDOW 2)
G00 X0. Y6.9153
Z.2
G01 Z-0.1 F60.
G41 D14 X0.5 Y8.1191 F70.
G03 X0. Y8.6191 I-0.5 J0.
G03 X-2.9881 Y8.0846 I0. J-8.6191
G03 X-3.1335 Y7.7557 I0.0869 J-0.235
G01 X-1.9688 Y4.873
G03 X-1.6538 Y4.7303 I0.2323 J0.0938
G02 X1.6538 Y4.7303 I1.6538 J-4.7303
G03 X1.9688 Y4.873 I0.0827 J0.2365
G01 X3.1335 Y7.7557
G03 X2.9881 Y8.0846 I-0.2323 J0.0939
G03 X0. Y8.6191 I-2.9881 J-8.0846
G03 X-0.5 Y8.1191 I0. J-0.5
G40 G01 X0. Y6.9153
G00 Z2.
(CHAMFER WINDOW 3)
G00 X-5.9888 Y3.4577
Z.2
G01 Z-0.1 F60.
G41 D14 X-6.7813 Y4.4926 F70.
G03 X-7.4644 Y4.3095 I-0.25 J-0.4331
G03 X-8.4955 Y1.4546 I7.4644 J-4.3095
G03 X-8.2834 Y1.1642 I0.247 J-0.0423

… (the rest is in the original file)
```

## Setup\_Sheet\_PRC-4731\_Mill7.pdf

[Open the file](output/Setup_Sheet_PRC-4731_Mill7.pdf) · PDF, 223 KB

```
--- page 1 of 2 ---
MILL 7 SETUP SHEET   PRC-4731-1 and PRC-4731-2
Palm River Change Parts, Inc.   08/17/26   Page 1 of 2
WO 26-1187   OP 20
PRC-4731 Rev B infeed star, 15 pocket
Mill 7 Haas VF-3
Fixture F-231 Rev B
6 ea -1, 6 ea -2. No spares
UHMW-PE, blank 27.0 x 13.5 x 1.000
O47311 = -1 half. O47312 = -2 half
G54 X-20.000 Y-16.500
PLATE MUST READ 85 TO 91 F BEFORE YOU CUT. These programs cut big on purpose. They are written for plate at
88 F, and the part shrinks to print when QC cools it to 68 F. On the machine the pocket centers should read R 11.9635,
not 11.937. That is right. Do not correct it with D, G54 or anything else.
1. Before the first blank
1.  The 304 hub job was on this mill. Wipe coolant and steel chips off the table, fixture and air nozzle. Air only on this job, no coolant.
2.  Stand the blanks on edge with air between them at the start of shift. Leave them by Mill 7, not in the stockroom.
3.  Setting 40 = DIAMETER. Settings 45 and 46 (mirror) OFF. Enter the D values below. Zero all D and H wear. February values may still be
in there.
4.  G54 X-20.000 Y-16.500. Indicate the plug for X0. Y0 is the rail face, against the split edge. Set H off a 1.000 block on the spoilboard, so
Z0 is 1.000 above the spoilboard.
5.  Load both programs and run each in graphics. The picture should match the drawing below.
2. Tools. Tyler has these loaded by Wednesday noon. Check them against this list.
T
Tool
From
Stick-out
H
D and value
S / F
Used for
3
.500 spot drill, 90 deg
In carousel
2.50
H03
none
1800 / 15
Spot 4 holes
5
.406 drill
In carousel
3.50
H05
none
1500 / 15
Drill 4 thru
7
.750 end mill, 3 fl, polished
In carousel
2.25
H07
none
5000 / 165
Clear out windows
9
.500 O-flute, NEW
Crib EM-0500-O1
1.75
H09
D29 = .5595
7000 / 91
Rough profile
11
.375 O-flute, NEW
Crib EM-0375-O1
1.50
H11
D11 = .3748
7000 / 84
C'bores (F40), windows
14
.500 chamfer mill, 90 deg
In carousel
2.00
H14
D14 = .1400
7000 / 70
Break edges .030
15
.375 O-flute, NEW
Crib EM-0375-O1
1.50
H15
D15 = .3748
7000 / 84
Finish profile only
Take the old T9 out. It is the welded and stoned .500 from February. D29 is cutter .4995 plus .060. D14 is a comp value, not the cutter size. Stick-outs
are the holder maximum: do not go longer, and on T9, T11 and T15 do not go shorter. If any cutter here gets swapped, its measured diameter goes in
D (plus .060 for D29).
3. Loading. Both halves load the same way.
1.  Blow off the rails, plug and spoilboard. Split edge against the rails, body away from you, best face up. The counterbores get cut in the up
face.
2.  Expand the plug in the half bore. Clamp C1, C2 and C3. Hub clamp H stays OFF until the M00.
The -2 is not a copy or a mirror of the -1. Check the program number every load. With the finished half still on the fixture, the cut-off half
pocket is on your right for the -1 and your left for the -2.

--- page 2 of 2 ---
MILL 7 SETUP SHEET   PRC-4731-1 and PRC-4731-2
Palm River Change Parts, Inc.   08/17/26   Page 2 of 2
4. What it does. About 13 minutes a half with the 2 minute stop (calculated, not yet run). Quoted 24.
Start at
Tool
What it cuts
Hub clamp H
N3, N5
T3, T5
Spot and drill 4 holes thru, to Z-1.160
OFF
N7
T7
Clears the 3 windows all the way to chips, so there are no slugs to knock out
OFF
N11
T11
Counterbores, then finishes the windows
OFF. Holder hits H if it is on
N14
T14
Breaks window edges
OFF
M00
The only stop. Table comes forward. See section 5
Put it ON
N9
T9
Roughs the profile in 2 passes. The frame stays under C1 and C2
ON
N15
T15
Finishes the profile in one pass. Do not feed hold in a pocket, it marks
ON
N114
T14
Breaks profile edges. T14 again, numbered N114 for restart
ON
You can restart at the top of any N number. First star: rapid at 25 percent, optional stop ON, single block each tool down to its first Z. After that
run optional stop OFF. Deepest cut in the spoilboard is Z-1.040 (limit -1.060).
5. At the M00
1.  Blow all chips and strings out of the windows, the four holes and the top of the hub.
2.  First -1 and first -2 only: do the M00 checks in section 6 now. H covers the counterbores after this.
3.  Bolt on H with the four 3/8-16 SHCS, snug and even, heads flush. The holes sit .008 outside the inserts and the screws have .015
clearance, so they drop in. Leave C1, C2 and C3 on. Pick up tools and rags. Cycle start.
6. Checks, part still clamped. All 8 pockets on each half of the first star, then 2 pockets per half.
When
Feature
Print at 68 F
Should read on machine
Accept
M00
Bolt hole center, radial from bore center
3.500
3.508
+/-.003
M00
Counterbore diameter / depth
.640 / .400
.641 / .400 to .405
+/-.005 / +/-.005
M00
Window inner R / outer R
5.000 / 8.600
5.011 / 8.619
+/-.005
End
Pocket center, radial from bore center
11.937
11.9635
+/-.003
End
Pocket radius (gage pin)
1.780
1.784
+/-.002
End
OD radius
12.200
12.227
+/-.005
Both
Edge break
.030
.030 to .035
.025 to .040
These readings prove the mill went where it was told. They do not prove the part is right at 68 F, only QC can. If a reading is out, stop, leave
it clamped and call James. A D change moves the pocket wall and changes the pocket radius. It cannot move the pocket center.
Unload: after the checks, take off H, then C3, then C1 and C2. Lift out the half and the frame. Blow strings out of the holes and windows.
7. Chips
You want thick chips that fall away. Leave feed at 100 percent. If they string or melt, do not slow the feed. Raise it to 110, then 120
percent, or drop the spindle 10 percent. Turn optional stop ON to clear strings off a holder between tools. If that does not fix it, stop
before N15.
8. Plate temperature and run log
IR gun, 3 spots on the blank: hub, middle, rim. Aim at the white plastic, not at steel. All three must be 85 to 91. If not, wait. If it will not
come in, do not cut, call James. Read it again at the end. Each star is one -1 then one -2. Mark S/N and half on each part as it comes
off, and keep pairs together.
HOLD AFTER STAR 001. Wednesday: run 001-A and 001-B, then stop. Take both to the QC lab that night and stand them on
edge. Run the other ten Thursday, after Crystal has measured 001 at 68 F and James releases it.
S/N
Program
F, load
F, end
Pocket ctr
Initials
S/N
Program
F, load
F, end
Pocket ctr
Initials
001-A
O47311
004-A
O47311
001-B
O47312
004-B
O47312
002-A
O47311
005-A
O47311
002-B
O47312
005-B
O47312
003-A
O47311
006-A
O47311
003-B
O47312
006-B
O47312
Programmer initials ____________      Released to run 002 thru 006: ______________________    Date / time ______________
```
