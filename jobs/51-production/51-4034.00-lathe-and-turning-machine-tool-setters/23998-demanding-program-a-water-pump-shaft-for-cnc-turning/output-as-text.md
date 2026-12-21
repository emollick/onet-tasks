# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## O4471.NC

[Open the file](output/O4471.NC) · machine code (G-code), 2 KB

```
%
O4471 (MPW-WP-2217 REV D  WATER PUMP SHAFT)
(OP 20  GEAR END  ASSET 1187)
(PROG R LOPEZ  20 FEB 2026)
(G54 Z0 = FACE C AFTER GRINDING)
(GEAR END FACE = Z6.000 AT SWING STOP)
(FACE C LEAVES LATHE AT Z.006 FOR GRIND)
(STOCK 3.500 DIA X 17.500 4140 QT)
(HARD JAWS HJ-12  3.0 GRIP  LIVE CENTER LC-5X)
(MAX 2500 RPM - LIVE CENTER)
(TOOL LIST TL-1187-S3)
(T01 CNMG 432  T03 DNMG 431  T05 .125 GRV)
(T07 .079 GRV  T09 16ER 12UN RH)
(CENTER BODY 2.900 DIA STARTS AT Z7.500)
(MOVE Z FIRST GOING IN, X FIRST COMING OUT)

N1 (T01 ROUGH DIAMETERS AND FACE C)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S2500
T0101
G54 G97 S530 M03
G00 Z6.1 M08
X3.6
G96 S500
G71 U.15 R.03
G71 P101 Q102 U.03 W.005 F.014
N101 G00 X1.5678
G01 Z6.03 F.005
X1.7518 Z5.938 (THREAD BLANK)
Z4.25
X1.8808
X2.0168 Z4.182 (GEAR SEAT + GRIND)
Z1.25
X2.2426
X2.3786 Z1.182 (JOURNAL A + GRIND)
Z.006 (FACE C + GRIND)
X3.118
X3.25 Z-.06
Z-4.2 (PAST FACE D)
N102 X3.6
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01

N3 (T03 FINISH DIAMETERS AND FACE C)
(NOSE R.0156  TIP 3)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S2500
T0303
G54 G97 S690 M03
G00 Z6.15 M08
X3.8
G96 S650
G42 G00 X3.6 Z6.1
G70 P101 Q102
G40 G00 X3.8 M09
G28 U0.
G28 W0.
M05
M01

N5 (T05 THREAD RELIEF AND 2 GRIND RELIEFS)
(SET POINT CHUCK-SIDE CORNER)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S2500
T0505
G54 G97 S550 M03
G00 Z4.313 M08
X2.45
G96 S350
(THREAD RELIEF .188 WIDE)
G00 X2.08
G01 X1.634 F.004
G00 X2.08
Z4.25
G01 X1.63 F.004
Z4.313
G00 X2.45
(GEAR SEAT RELIEF .130 WIDE)
Z1.255
G01 X1.985 F.004
G00 X2.42
Z1.25
G01 X1.9808 F.004
Z1.255
G00 X2.45
(JOURNAL A RELIEF - STAYS .002 OFF FACE C)
Z.06
G01 Z.008 F.01
X2.3426 F.004
G04 U.2
G01 X2.42 F.02
Z.06 F.02
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01

N7 (T07 RETAINING RING GROOVE)
(SET POINT CHUCK-SIDE CORNER)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S2500
T0707
G54 G97 S480 M03
G00 Z.87 M08
X2.45
G96 S300
G01 X2.242 F.002
G00 X2.45
Z.8615
G01 X2.238 F.002
Z.87
G04 U.2
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01

N9 (T09 1.750-12 UN-3A RIGHT HAND)
(DO NOT RAISE SPEED OR MOVE Z START)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S2500
T0909
G54 G97 S800 M03
G00 Z6.165 M08
X1.95
G76 P020055 Q0030 R.0010
G76 X1.6456 Z4.37 P0531 Q0100 F.083333
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01
M30
%
```

## O4472.NC

[Open the file](output/O4472.NC) · machine code (G-code), 2 KB

```
%
O4472 (MPW-WP-2217 REV D  WATER PUMP SHAFT)
(OP 30  IMPELLER END  ASSET 1187)
(PROG R LOPEZ  20 FEB 2026)
(G54 Z0 = FACE C AFTER GRINDING)
(JAW FACE = TURNED FACE C = Z-.006)
(IMPELLER END FACE = Z11.500 NOMINAL)
(FACE D LEAVES LATHE AT Z4.006 FOR GRIND)
(SOFT JAWS SJ-227  LIVE CENTER LC-5X)
(MAX 1800 RPM - SOFT JAWS)
(TOOL LIST TL-1187-S3)
(T01 CNMG 432  T03 DNMG 431  T05 .125 GRV)
(T11 16ER 12UN LH)
(CENTER BODY 2.900 DIA STARTS AT Z13.000)
(MOVE Z FIRST GOING IN, X FIRST COMING OUT)
(TAPER, THREAD, RELIEF ARE CUT UNDER PRINT)
(FOR .0009 NICKEL PER SURFACE)

N1 (T01 ROUGH DIAMETERS AND FACE D)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S1800
T0101
G54 G97 S530 M03
G00 Z11.6 M08
X3.6
G96 S500
G71 U.15 R.03
G71 P101 Q102 U.03 W.005 F.014
N101 G00 X1.1891
G01 Z11.53 F.005
X1.3731 Z11.438 (THREAD BLANK)
Z9.9991
X1.4999
X1.5199 Z9.9891 F.003 (EDGE BREAK)
X1.7666 Z7.0296 (TAPER 1 IN 12)
G02 X1.8283 Z7.0 R.0309 (FILLET)
G01 X2.1585
X2.2655 Z6.853 (20 DEG SEAL LEAD-IN)
Z5.25 F.005 (SEAL JOURNAL + GRIND)
X2.4395
X2.5755 Z5.182 (JOURNAL B + GRIND)
Z4.006 (FACE D + GRIND)
X3.118
X3.29 Z3.92 (BLEND OFF 3.250 DIA)
N102 X3.6
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01

N3 (T03 FINISH DIAMETERS, TAPER, FACE D)
(NOSE R.0156  TIP 3)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S1800
T0303
G54 G97 S690 M03
G00 Z11.65 M08
X3.8
G96 S650
G42 G00 X3.6 Z11.6
G70 P101 Q102
G40 G00 X3.8 M09
G28 U0.
G28 W0.
M05
M01

N5 (T05 THREAD RELIEF AND 2 GRIND RELIEFS)
(SET POINT CHUCK-SIDE CORNER)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S1800
T0505
G54 G97 S500 M03
G00 Z10.0639 M08
X2.65
G96 S350
(THREAD RELIEF - T11 STARTS IN IT)
G00 X1.6
G01 X1.2522 F.004
G00 X1.6
Z9.9991
G01 X1.2482 F.004
Z10.0639
G00 X2.65
(SEAL JOURNAL RELIEF .130 WIDE)
Z5.255
G01 X2.2335 F.004
G00 X2.62
Z5.25
G01 X2.2295 F.004
Z5.255
G00 X2.65
(JOURNAL B RELIEF - STAYS .002 OFF FACE D)
Z4.06
G01 Z4.008 F.01
X2.5395 F.004
G04 U.2
G01 X2.62 F.02
Z4.06 F.02
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01

N11 (T11 1.375-12 UNF-3A LEFT HAND)
(SPINDLE FORWARD. CUTS AWAY FROM CHUCK)
(STARTS IN RELIEF  EDGE .016 OFF SHOULDER)
(DO NOT RAISE SPEED OR MOVE Z START)
G20 G40 G97 G99
G28 U0.
G28 W0.
G50 S1800
T1111
G54 G97 S680 M03
G00 Z10.07 M08
X1.62
G76 P020000 Q0030 R.0010
G76 X1.2669 Z11.58 P0531 Q0100 F.083333
G00 X3.7 M09
G28 U0.
G28 W0.
M05
M01
M30
%
```

## RO-60418\_Cover\_Memorandum.docx

[Open the file](output/RO-60418_Cover_Memorandum.docx) · Word document, 38 KB

Missouri, Platte & Western Railway Company \| Component Rebuild Shop, Bridgeport

**MEMORANDUM**

**To:** Marcus Gilbert; Katherine Johnston

**From:** Ravi Lopez

**Cc:** Malia Barnes

**Date:** February 20, 2026

**Subject:** RO-60418, shaft MPW-WP-2217 Rev D: programs O4471 and O4472, Asset 1187

The programs, set-up sheets and check sheets are ready for your release. The programs have been checked by off-line simulation only. They have not been run on the machine. **Please settle items 1 to 5 below before Monday evening.**

**Where the programs depart from the routing**

| **Cut**                       | **Routing**                       | **Program**                                                                                                  | **Reason**                                                                                                                                                                       |
|-------------------------------|-----------------------------------|--------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Op 30, T11, left-hand thread  | 500 ft/min. Direction not stated. | 244 ft/min (680 rev/min). Starts in the relief, cuts toward the tailstock, spindle forward, straight infeed. | With this holder and forward rotation, only a cut away from the chuck gives a left-hand thread. The relief allows .119 in. of run-up. 500 ft/min needs .230 to meet PS-310, 4.2. |
| Op 20, T09, right-hand thread | 500 ft/min                        | 366 ft/min (800 rev/min)                                                                                     | 500 ft/min needs a start .181 in. off the end. The holder would be too near the live-center body. The program starts at .165, with .085 clearance.                               |
| Both ops, T03, finish         | .007 in/rev                       | .005; .003 on the taper, fillet and seal lead-in                                                             | The taper must be 32 Ra before plating. At .007 the insert leaves about 100 Ra, at .003 about 19 (calculated).                                                                   |
| Op 30, T03, top speed         | 650 ft/min                        | Held to 1,800 rev/min                                                                                        | Soft-jaw rating. It affects only the Ø1.373 thread blank (647 ft/min).                                                                                                           |

Tools, order of cuts, holding, roughing values and grooving values are as routed.

**Sizes that will not match the print at the lathe**

- **Grinding.** Faces C and D each carry .006, so they measure 4.012 apart. Other Op 20 lengths from face C read .006 short, and Op 30 lengths read .005 to .006 long. Journals carry .016. Their chamfers are cut .068 and the seal lead-in .147, so the print sizes remain after grinding.

- **Plating.** The taper, left-hand thread and its relief are cut small for .0009 nickel per surface. Thread pitch diameter leaves at 1.3130 to 1.3169. Until it is plated, the NO-GO ring will go on and ring TG-2217 will sit .022 in. too far on.

**To decide or confirm before the first piece is cut**

1.  **Jaw boring tool (Mr. Gilbert, Ms. Gray).** SJ-227 must be bored in place, but TL-1187-S3 has no boring bar. Please say which bar and holder Ms. Barnes is to use.

2.  **Set-up shaft (both).** I recommend sending it through grinding and plating, and gaging it, before Op 30 is run on the sixty. Op 20 can go ahead in the meantime. The cost is the wait for one plating load. The risk avoided is sixty wrong tapers and threads.

3.  **Nickel thickness (plating laboratory, J. Hollis).** Please confirm the bath will hold .0008 to .0010 on the thread. Before plating, the pitch diameter limits are only .0039 apart.

4.  **Live center and holders (Mr. Gilbert).** Please have LC-5X and the T09 reach measured at the machine. T09 clears the center body by .085 in., .063 at worst, going by the machine sheet and tool list.

5.  **Second-shift gages and contact (both).** Ms. Barnes needs TG-2217, thread micrometers or .0481 wires, both sets of rings, and a person to call. Her sheets tell her to stop and hold the shaft if the first piece does not check.

## RO-60418\_WP-2217\_Setup\_and\_Check\_Sheets.xlsx

[Open the file](output/RO-60418_WP-2217_Setup_and_Check_Sheets.xlsx) · Excel workbook, 163 KB

**Sheet: Op 20 Set-up**

| SET-UP SHEET  -  OPERATION 20  -  GEAR END |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Program O4471.NC     Part MPW-WP-2217 Rev D, shaft, engine water pump     RO-60418, 60 pieces + 1 set-up     Asset 1187     Tool list TL-1187-S3 |   |   |   |   |   |   |   |   |   |
| 1. Holding, work zero and speed limit |   |   |   |   |   |   |   |   |   |
| Holding |   | Bar 3.500 dia x 17.500 in hard jaws HJ-12. Grip 3.0 in. at the IMPELLER end. Live center LC-5X in the gear end. |   |   |   |   |   |   |   |
| Jaw bores |   | Hard jaws, no boring. |   |   |   |   |   |   |   |
| End location |   | 1. Swing the stop in. 2. Push the gear-end face hard against it. 3. Close the chuck. 4. Swing the stop clear. 5. Advance the center. Bar length variation goes into the chuck. |   |   |   |   |   |   |   |
| Work zero |   | G54 Z0 is face C as it will be AFTER grinding. The gear-end face at the swing stop is Z6.000. X0 is the spindle centerline. |   |   |   |   |   |   |   |
| How to set it |   | First bar loaded, spindle stopped. Call T0101. With its geometry offset in place, touch the T01 tip on the gear-end face, outside the center nose. Come down in X from above. On the G54 page, Z line, key Z6. and press MEASURE. The stop holds it from then on. Check: gear-end face to turned face C … |   |   |   |   |   |   |   |
| Tool Z offsets |   | Touch each tool on the same face and key the Z below on the GEOMETRY page, then MEASURE.<br>T03, T05, T07: key Z6.     T09: touch the CHUCK-SIDE EDGE of the insert and key Z6.055 (the tip is .055 behind the edge).<br>X offsets: test cut and micrometer, as usual. |   |   |   |   |   |   |   |
| Speed limit |   | 2,500 rev/min. Live center is the lowest rating. G50 S2500 is in every tool. Do not raise it. |   |   |   |   |   |   |   |
| Clamp loads |   | Not given in the job papers. Record what is used.   Chuck: \_\_\_\_\_\_\_\_\_\_     Quill: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
| Sign-off |   | Set up by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     First piece approved by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
| 2. Tools in order of use |   |   |   |   |   |   |   |   |   |
| Station | Offset | Tool | Set point | Nose R (offset page) | Tip T | Speed | Purpose | Program start Z | Highest Z allowed below X3.0 |
| T01 | 0101 | DCLNR-16-4D<br>CNMG 432 medium | Tip, X and Z | 0.0312 | 3 | 500 ft/min<br>.014 in/rev | Rough all diameters and face C. Leaves .030 on dia., .005 on faces. | Z6.100 | Z6.200 |
| T03 | 0303 | DDJNR-16-4D<br>DNMG 431 finishing | Tip, X and Z | 0.0156 | 3 | 650 ft/min<br>.005 in/rev | Finish all diameters, chamfers and face C. Runs on G42, so R and T must be on the offset page. | Z6.100 | Z6.200 |
| T05 | 0505 | Grooving blade, .125 wide, corner R.008 | Chuck-side corner, X and Z | 0.008 | 3 | 350 ft/min<br>.004 in/rev | Thread relief, gear seat relief, journal A relief. | Z4.313 | Z6.450 |
| T07 | 0707 | Grooving blade, .079 wide, corner R.004 | Chuck-side corner, X and Z | 0.004 | 3 | 300 ft/min<br>.002 in/rev | Retaining ring groove. | Z.870 | Z6.450 |
| T09 | 0909 | SER-16-3, anvil +1.5°<br>16ER 12UN full profile | Tip, X and Z | 0 (not used) | 8 | 800 rev/min fixed<br>(366 ft/min) | 1.750-12 UN-3A right-hand thread. Cuts toward the chuck. | Z6.165 | Z6.165<br>Do not move |
| 3. Clearances to keep |   |   |   |   |   |   |   |   |   |
| Center body |   | The Ø2.900 body starts at Z7.500 and the holders reach back past the tip: 1.25 in. on T01, T03, T09 and 1.00 in. on T05, T07. They touch at Z6.250 (T01, T03, T09) and Z6.500 (T05, T07) whenever X is below 3.0. Stay at or under the last column above. |   |   |   |   |   |   |   |
| Moves |   | In: Z first with X at home, then X. Out: X first, then Z. Never use one block for both, G00 is not a straight line. This matters on any MDI or jog move near the center. |   |   |   |   |   |   |   |
| T09 thread |   | Start Z6.165 and 800 rev/min go together. A closer start or a higher speed gives bad lead on the first threads. Clearance to the body at this start is .085 (.063 in the worst case). End Z4.370: do not go below Z4.345, or the insert edge comes within .010 of the gear seat shoulder. |   |   |   |   |   |   |   |
| 4. First piece |   |   |   |   |   |   |   |   |   |
| Before cutting |   | Optional stop ON. Single block and low rapid on every approach. Watch the back of each holder against the center body. Every tool stops at M01 with the spindle off and the turret home. |   |   |   |   |   |   |   |
| Set-up shaft |   | Put +.020 in the X WEAR offset of T03, T05, T07 and T09. Run each tool, measure at its M01, correct the wear, then run that tool again from its N number. Do T03 before T05, and so on. |   |   |   |   |   |   |   |
| T09 |   | Blank must be 1.7508 to 1.7528 before threading, or the insert will not top the crests. Re-cut from N9 only with the shaft still clamped and the speed unchanged. |   |   |   |   |   |   |   |
| Restart |   | Start at N1, N3, N5, N7 or N9. Each one sends X home, then Z home, and states everything again. |   |   |   |   |   |   |   |
| Offsets |   | Use WEAR for size only. A plus X wear makes the diameter larger by the same amount. Do not change sizes in the program. |   |   |   |   |   |   |   |
| Will not check |   | Hold the piece, tag it and stop. Do not rework. Shafts outside the grind stock limits go to Samantha Holmes (GC-0418). |   |   |   |   |   |   |   |

**Sheet: Op 20 Check**

| IN-PROCESS CHECK SHEET  -  OPERATION 20  -  GEAR END |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Program O4471.NC     Part MPW-WP-2217 Rev D     RO-60418     Asset 1187     Sizes in inches |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These are sizes AS THE SHAFT LEAVES THE LATHE. Work to AIM, LOW and HIGH. Do not work to the finished print column, the grinder takes the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Feature | Tool | AIM | Low | High | Finished print size (ref. only) | How to measure / note | Gage | Check | Pc \_\_ | Pc \_\_ | Pc \_\_ | Pc \_\_ | Pc \_\_ |
| Set-up and lengths, from turned face C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Gear-end face to turned face C | T03 | 5.994 | 5.989 | 5.999 | (6.000) | Checks the G54 setting. If off, correct G54 and not the tool. Shop check limits, print length is reference. | Depth micrometer | 1 in 5 |   |   |   |   |   |
| 2 | Turned face C to journal A shoulder | T03 | 1.244 | 1.24 | 1.248 | 1.250 ±.005 | .006 shorter than print: face C is ground back .006. | Depth micrometer | 1 in 5 |   |   |   |   |   |
| 3 | Turned face C to gear seat shoulder | T03 | 4.244 | 4.24 | 4.248 | 4.250 ±.005 | As above. | Depth micrometer | 1 in 5 |   |   |   |   |   |
| 4 | Face C condition | T03 | Clean |   | 125 Ra | 32 Ra, ground | Full clean-up out to the chamfer, no steps. | Visual, comparator | Each |   |   |   |   |   |
| Ground later - must carry .014 to .018 on diameter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Journal A dia. | T03 | 2.3786 | 2.3766 | 2.3805 | 2.3628 / 2.3623 | Grind card limits. | Micrometer, 2-3 in. | Each |   |   |   |   |   |
| 6 | Gear seat dia. | T03 | 2.0168 | 2.0148 | 2.0187 | 2.0010 / 2.0005 | Grind card limits. Check both ends for taper. | Micrometer, 2-3 in. | Each |   |   |   |   |   |
| 7 | Chamfer on journal A and gear seat, 2 places, x 45° | T03 | 0.068 | 0.064 | 0.072 | .060 ±.005 | Cut .008 long so .060 is left after grinding. | Comparator or chamfer gage | First |   |   |   |   |   |
| Ø3.250 body |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Body dia. | T03 | 3.25 | 3.245 | 3.255 | 3.250 ±.005 | At size, not ground. | Micrometer, 3-4 in. | 1 in 5 |   |   |   |   |   |
| 9 | Body turned length from turned face C | T03 | 4.206 | 4.106 | 4.306 | - | Must reach past face D (4.012). Shop limits. | Scale | First |   |   |   |   |   |
| 10 | Chamfer at face C, x 45° | T03 | 0.066 | 0.057 | 0.075 | .060 ±.010 | Along the shaft. .060 after face C is ground. | Comparator or chamfer gage | First |   |   |   |   |   |
| Reliefs and ring groove |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Thread relief dia. | T05 | 1.63 | 1.625 | 1.635 | 1.630 ±.005 |   | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 12 | Thread relief width | T05 | 0.188 | 0.183 | 0.193 | .188 ±.005 | From the gear seat shoulder. | Caliper or gage blocks | First |   |   |   |   |   |
| 13 | Gear seat relief dia. | T05 | 1.9808 | 1.9768 | 1.9847 | Ground dia. mean -.020 ±.004 | .036 below the turned seat. | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 14 | Gear seat relief width | T05 | 0.13 | 0.12 | 0.14 | .120 / .140 | From the journal A shoulder. | Caliper or gage blocks | First |   |   |   |   |   |
| 15 | Journal A relief dia. | T05 | 2.3426 | 2.3386 | 2.3465 | Ground dia. mean -.020 ±.004 | .036 below the turned journal. | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 16 | Journal A relief width from turned face C | T05 | 0.127 | 0.115 | 0.133 | .120 / .140 | Becomes .133 after face C is ground. A .002 step at the root of the face is meant to be there. | Caliper or gage blocks | First |   |   |   |   |   |
| 17 | Ring groove dia. | T07 | 2.238 | 2.232 | 2.244 | 2.244 / 2.232 |   | Groove micrometer | 1 in 5 |   |   |   |   |   |
| 18 | Ring groove width | T07 | 0.0875 | 0.085 | 0.09 | .085 / .090 |   | Gage blocks or plug | 1 in 5 |   |   |   |   |   |
| 19 | Turned face C to far wall of groove | T07 | 0.943 | 0.941 | 0.945 | .949 ±.003 | .006 shorter than print: face C is ground back .006. | Depth mic. and block in groove | 1 in 5 |   |   |   |   |   |
| 1.750-12 UN-3A right-hand thread (no plating) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | Thread blank dia., before T09 | T03 | 1.7518 | 1.7508 | 1.7528 | - | .003 to .005 over the thread major so the insert tops. | Micrometer, 1-2 in. | 1 in 5 |   |   |   |   |   |
| 21 | Major dia., after T09 | T09 | 1.7478 | 1.7386 | 1.75 | 1.7500 / 1.7386 | Topped by the insert. | Micrometer, 1-2 in. | 1 in 5 |   |   |   |   |   |
| 22 | Pitch dia. | T09 | 1.6937 | 1.6914 | 1.6959 | 1.6959 / 1.6914 | Use this or the wires. Set size by this line. | Thread micrometer | Each |   |   |   |   |   |
| 23 | Over three .0481 wires, dia. | T09 | 1.7659 | 1.7636 | 1.7681 | - | Same check as the line above. | Wires, micrometer, 1-2 in. | First |   |   |   |   |   |
| 24 | GO / NO-GO rings | T09 | GO on |   | NO-GO off | Class 3A | These rings apply now. This thread is not plated. | 1.750-12 UN-3A rings | Each |   |   |   |   |   |
| 25 | Thread end chamfer, x 45° | T03 | 0.06 | 0.04 | 0.08 | .060 ±.020 |   | Comparator | First |   |   |   |   |   |
| Workmanship |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | Finish on chamfers, body and shoulders | T03 | Smooth |   | 125 Ra | 125 Ra max |   | Comparator | First |   |   |   |   |   |
| 27 | Edges and burrs | Hand | Clean |   |   | Break .015 max | Groove, relief and thread edges. No burrs, no smeared metal. Center clean. | Visual | Each |   |   |   |   |   |
| Each = every piece.  1 in 5 = first piece, then every fifth, and after any insert or offset change.  First = first piece, and after any insert change on that tool.  The first piece is checked in full. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checked by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Heat no.: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Piece nos. on this sheet: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Op 30 Set-up**

| SET-UP SHEET  -  OPERATION 30  -  IMPELLER END |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Program O4472.NC     Part MPW-WP-2217 Rev D, shaft, engine water pump     RO-60418, 60 pieces + 1 set-up     Asset 1187     Tool list TL-1187-S3 |   |   |   |   |   |   |   |   |   |
| 1. Holding, work zero and speed limit |   |   |   |   |   |   |   |   |   |
| Holding |   | Gear end in stepped soft jaws SJ-227, gripping journal A and the gear seat. Live center LC-5X in the impeller end. |   |   |   |   |   |   |   |
| Jaw bores |   | Bore and face in place at working chuck pressure, all in one setting.<br>Journal A step: 2.379 +.002/-.000 dia., 1.300 ±.010 deep from the jaw face.     Gear seat bore: 2.017 +.002/-.000 dia., on through so the Ø1.748 thread hangs free.<br>Break the jaw-face edge .010 to .030. Face the jaws flat … |   |   |   |   |   |   |   |
| Jaw boring tool |   | Not on tool list TL-1187-S3. Have it at the machine before the shift starts. |   |   |   |   |   |   |   |
| End location |   | Turned face C hard against the jaw face. Wipe both. Close the chuck, then advance the center. A .0015 feeler must not enter at any jaw. The step is .056 deeper than the shoulder, so only face C may touch. |   |   |   |   |   |   |   |
| Work zero |   | G54 Z0 is face C as it will be AFTER grinding. The jaw face is Z-.006, because face C still carries .006 grind stock. X0 is the spindle centerline. |   |   |   |   |   |   |   |
| How to set it |   | Before loading, spindle stopped. Call T0101. Touch the T01 tip on the jaw face. On the G54 page, Z line, key Z-.006 (MINUS) and press MEASURE. Do this again whenever the jaws are re-faced. Check: turned face C to turned face D must measure 4.012. |   |   |   |   |   |   |   |
| Tool Z offsets |   | T01, T03 and T05 geometry carries over from Op 20. Change only G54.<br>T11: touch the CHUCK-SIDE EDGE of the insert on the jaw face and key Z.049 (PLUS) on the GEOMETRY page, then MEASURE. The edge has only .016 to the shoulder, so set it with care. |   |   |   |   |   |   |   |
| Speed limit |   | 1,800 rev/min. Soft jaws SJ-227 are the lowest rating. G50 S1800 is in every tool. Do not raise it. |   |   |   |   |   |   |   |
| Clamp loads |   | Not given in the job papers. Record what is used.   Chuck: \_\_\_\_\_\_\_\_\_\_     Quill: \_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
| Sign-off |   | Set up by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     First piece approved by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |
| 2. Tools in order of use |   |   |   |   |   |   |   |   |   |
| Station | Offset | Tool | Set point | Nose R (offset page) | Tip T | Speed | Purpose | Program start Z | Highest Z allowed below X3.0 |
| T01 | 0101 | DCLNR-16-4D<br>CNMG 432 medium | Tip, X and Z | 0.0312 | 3 | 500 ft/min<br>.014 in/rev | Rough all diameters and face D. Leaves .030 on dia., .005 on faces. | Z11.600 | Z11.680 |
| T03 | 0303 | DDJNR-16-4D<br>DNMG 431 finishing | Tip, X and Z | 0.0156 | 3 | 650 ft/min<br>.005 in/rev<br>.003 on taper | Finish all diameters, taper, fillet, seal lead-in, chamfers and face D. Runs on G42, so R and T must be on the offset page. | Z11.600 | Z11.680 |
| T05 | 0505 | Grooving blade, .125 wide, corner R.008 | Chuck-side corner, X and Z | 0.008 | 3 | 350 ft/min<br>.004 in/rev | Thread relief, seal journal relief, journal B relief. Must run before T11. | Z10.064 | Z11.930 |
| T11 | 1111 | SER-16-3, anvil -1.5°<br>16ER 12UN full profile | Tip, X and Z | 0 (not used) | 8 | 680 rev/min fixed<br>(244 ft/min) | 1.375-12 UNF-3A LEFT-hand thread. Starts in the relief, cuts AWAY from the chuck. Spindle forward (M03). | Z10.070<br>Do not move | Z11.680 |
| 3. Clearances to keep |   |   |   |   |   |   |   |   |   |
| Center body |   | The Ø2.900 body starts at Z13.000 (±.015 with bar length). The holders touch it at Z11.735 (T01, T03, T11) and Z11.985 (T05) whenever X is below 3.0. Stay at or under the last column above. The center nose is Ø1.000, so do not go below X1.15 past the end face. |   |   |   |   |   |   |   |
| Moves |   | In: Z first with X at home, then X. Out: X first, then Z. Never use one block for both, G00 is not a straight line. This matters on any MDI or jog move near the center. |   |   |   |   |   |   |   |
| T11 thread |   | Start Z must stay between Z10.065 and Z10.075. Lower puts the insert edge within .010 of the 10.000 shoulder. Higher, or faster than 680 rev/min, gives bad lead on the first threads. End Z11.580: keep between Z11.555 and Z11.680.<br>Do NOT reverse the spindle or start this thread at the tailstock … |   |   |   |   |   |   |   |
| 4. First piece |   |   |   |   |   |   |   |   |   |
| Before cutting |   | Optional stop ON. Single block and low rapid on every approach. Watch the back of each holder against the center body. Every tool stops at M01 with the spindle off and the turret home. |   |   |   |   |   |   |   |
| Set-up shaft |   | Put +.020 in the X WEAR offset of T03, T05 and T11. Run each tool, measure at its M01, correct the wear, then run that tool again from its N number. Do T03 before T05, and T05 before T11. |   |   |   |   |   |   |   |
| Taper |   | At the N3 stop, spindle off, back the center out without loosening the chuck. Blue ring TG-2217 and check. Run the center back in to set load. If the contact is heavy at the small end, stop: an offset cannot correct the angle. |   |   |   |   |   |   |   |
| T11 |   | Blank must be 1.3721 to 1.3741 before threading, or the insert will not top the crests. The thread is cut small for nickel. The NO-GO ring WILL go on before plating. Set the size by pitch diameter, not by the rings. Re-cut from N11 only with the shaft still clamped. |   |   |   |   |   |   |   |
| Restart |   | Start at N1, N3, N5 or N11. Each one sends X home, then Z home, and states everything again. |   |   |   |   |   |   |   |
| Offsets |   | Use WEAR for size only. A plus X wear makes the diameter larger by the same amount. Do not change sizes in the program. |   |   |   |   |   |   |   |
| Will not check |   | Hold the piece, tag it and stop. Do not rework. Shafts outside the grind stock limits go to Samantha Holmes (GC-0418). |   |   |   |   |   |   |   |

**Sheet: Op 30 Check**

| IN-PROCESS CHECK SHEET  -  OPERATION 30  -  IMPELLER END |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Program O4472.NC     Part MPW-WP-2217 Rev D     RO-60418     Asset 1187     Sizes in inches |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These are sizes AS THE SHAFT LEAVES THE LATHE. Work to AIM, LOW and HIGH. Do not work to the finished print column. The grinder takes stock off the journals, and the plating lab adds .0008 to .0010 nickel per surface to the taper, the left-hand thread and its relief. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Feature | Tool | AIM | Low | High | Finished print size (ref. only) | How to measure / note | Gage | Check | Pc \_\_ | Pc \_\_ | Pc \_\_ | Pc \_\_ | Pc \_\_ |
| Loading and lengths, from turned face C or turned face D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Face C seated on the jaw face | - | No gap |   | .0015 | - | Feeler at each jaw, center in. | .0015 feeler | Each |   |   |   |   |   |
| 2 | Run-out of Ø3.250 body near face C | - | 0 | 0 | 0.001 | Taper .0020<br>to A-B | Before cutting. Shop limit. If over, clean and reseat. | Indicator, .0001 | Each |   |   |   |   |   |
| 3 | Turned face C to turned face D | T03 | 4.012 | 4.011 | 4.013 | 4.000 ±.002 | .006 stock on each face. Depth from the jaw face, or height gage on face C after unloading. | Depth mic. or height gage | Each |   |   |   |   |   |
| 4 | Turned face D to seal journal shoulder | T03 | 1.244 | 1.241 | 1.247 | 5.250 ±.005<br>from face C | 5.256 from turned face C. | Depth micrometer | 1 in 5 |   |   |   |   |   |
| 5 | Turned face D to 7.000 shoulder | T03 | 2.994 | 2.991 | 2.997 | 7.000 ±.005<br>from face C | 7.006 from turned face C. | Depth micrometer | 1 in 5 |   |   |   |   |   |
| 6 | Turned face D to 10.000 shoulder | T03 | 5.993 | 5.99 | 5.996 | 10.000 ±.005<br>from face C | 10.005 from turned face C. Face is plated. | Depth mic. or height gage | 1 in 5 |   |   |   |   |   |
| Ground later - must carry .014 to .018 on diameter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Journal B dia. | T03 | 2.5755 | 2.5735 | 2.5774 | 2.5597 / 2.5592 | Grind card limits. | Micrometer, 2-3 in. | Each |   |   |   |   |   |
| 8 | Seal journal dia. | T03 | 2.2655 | 2.2635 | 2.2675 | 2.2500 / 2.2490 | Grind card limits. Not plated. | Micrometer, 2-3 in. | Each |   |   |   |   |   |
| 9 | Chamfer on journal B, x 45° | T03 | 0.068 | 0.064 | 0.072 | .060 ±.005 | Cut .008 long so .060 is left after grinding. | Comparator or chamfer gage | First |   |   |   |   |   |
| 10 | Seal lead-in length, 20° ±0°30' | T03 | 0.147 | 0.14 | 0.154 | .125 ±.010 | Along the shaft. Cut .022 long so .125 is left after grinding. | Comparator | First |   |   |   |   |   |
| 11 | Chamfer at face D on Ø3.250, x 45° | T03 | 0.066 | 0.057 | 0.075 | .060 ±.010 | Must blend with the Op 20 body. | Comparator or chamfer gage | First |   |   |   |   |   |
| Reliefs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | Journal B relief dia. | T05 | 2.5395 | 2.5355 | 2.5434 | Ground dia. mean -.020 ±.004 | .036 below the turned journal. | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 13 | Journal B relief width from turned face D | T05 | 0.127 | 0.115 | 0.133 | .120 / .140 | Becomes .133 after face D is ground. A .002 step at the root of the face is meant to be there. | Caliper or gage blocks | First |   |   |   |   |   |
| 14 | Seal journal relief dia. | T05 | 2.2295 | 2.2255 | 2.2335 | Ground dia. mean -.020 ±.004 | .036 below the turned journal. | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 15 | Seal journal relief width | T05 | 0.13 | 0.12 | 0.14 | .120 / .140 | From the journal B shoulder. | Caliper or gage blocks | First |   |   |   |   |   |
| 16 | Thread relief dia. | T05 | 1.2482 | 1.2434 | 1.253 | 1.250 ±.005 | Small for nickel. | Blade micrometer | 1 in 5 |   |   |   |   |   |
| 17 | Thread relief width | T05 | 0.19 | 0.185 | 0.194 | .188 ±.005 | From the 10.000 shoulder. T11 starts here. Do not cut it narrow. | Caliper or gage blocks | 1 in 5 |   |   |   |   |   |
| Taper 1:12 - cut small for nickel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | Taper dia. at 3.244 from turned face D | T03 | 1.7482 | 1.7474 | 1.749 | 1.7500 at gage plane | The gage plane, 7.250 from finished face C. | Taper or bench micrometer | First |   |   |   |   |   |
| 19 | Turned face D to gage plane of TG-2217, ring on | T03 | 3.222 | 3.212 | 3.232 | 7.250 ±.015<br>from face C | Ring sits .022 nearer face D than it will after plating. 7.234 from turned face C. | TG-2217, depth micrometer | Each |   |   |   |   |   |
| 20 | Blue contact | T03 | 80% + | 80% | - | 80% min. | Must be heavy at the LARGE end. | TG-2217, blue | 1 in 5 |   |   |   |   |   |
| 21 | Finish on taper | T03 | Smooth |   | 32 Ra | 32 Ra max | Nickel will not hide tool marks. Change the T03 insert early. | Profilometer or comparator | 1 in 5 |   |   |   |   |   |
| 22 | Fillet at 7.000 shoulder, R | T03 | 0.031 | 0.026 | 0.035 | .030 ±.005 |   | Radius gage | First |   |   |   |   |   |
| 1.375-12 UNF-3A LEFT-hand thread - cut small for nickel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 | Hand of thread | T11 | LEFT |   |   | Left hand | A nut runs on turning counterclockwise. | Visual, LH ring | Each |   |   |   |   |   |
| 24 | Thread blank dia., before T11 | T03 | 1.3731 | 1.3721 | 1.3741 | - | .003 to .005 over the thread major so the insert tops. | Micrometer, 1-2 in. | 1 in 5 |   |   |   |   |   |
| 25 | Major dia., after T11 | T11 | 1.3691 | 1.362 | 1.373 | 1.3750 / 1.3636 | Topped by the insert. | Micrometer, 1-2 in. | 1 in 5 |   |   |   |   |   |
| 26 | Pitch dia. | T11 | 1.315 | 1.313 | 1.3169 | 1.3209 / 1.3162 | Set size by this line. Nickel adds .0032 to .0040. | Thread micrometer | Each |   |   |   |   |   |
| 27 | Over three .0481 wires, dia. | T11 | 1.3872 | 1.3852 | 1.3891 | - | Same check as the line above. | Wires, micrometer, 1-2 in. | First |   |   |   |   |   |
| 28 | GO ring, left hand | T11 | GO on |   | See note | Class 3A after plating | GO must run free. NO-GO WILL go on before plating. That is correct, do not adjust for it. | 1.375-12 UNF-3A-LH rings | 1 in 5 |   |   |   |   |   |
| 29 | Thread end chamfer, x 45° | T03 | 0.06 | 0.04 | 0.08 | .060 ±.020 | Varies with bar length. | Comparator | First |   |   |   |   |   |
| Workmanship |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 | Finish on lead-in, chamfers, shoulders | T03 | Smooth |   | 125 Ra | 125 Ra max |   | Comparator | First |   |   |   |   |   |
| 31 | Edges and burrs | Hand | Clean |   |   | Break .015 max | Plating lab needs no burrs, smeared metal or layout dye. Center clean. | Visual | Each |   |   |   |   |   |
| Each = every piece.  1 in 5 = first piece, then every fifth, and after any insert or offset change.  First = first piece, and after any insert change on that tool.  The first piece is checked in full. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checked by / date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Heat no.: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Piece nos. on this sheet: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
