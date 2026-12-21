# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0112\_Program\_Check.xlsx

[Open the file](output/26-0112_Program_Check.xlsx) · Excel workbook, 20 KB

**Sheet: 1 Dimensions**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  1  DIMENSIONS |   |   |   |   |   |   |   |   |   |
| Job no. |   | 26-0112 |   |   | Customer |   | Wapsie Valley Foods |   |   |
| Drawing / rev |   | 3120-417 / Rev C |   |   | Programs |   | O04417 (Op 10), O04418 (Op 20) |   |   |
| Programmer |   | O. Roberts |   |   | Checked by / date |   | (sign)                            /  01-13-26 |   |   |
| Disposition |   | \[  \] RELEASE     \[X\] HOLD, CORRECT, RE-CHECK |   |   | No. of corrections |   | 8 |   |   |
| One line per print dimension, hole location, depth and note that the program controls. Result: OK, NG, SET (set at machine) or BENCH. |   |   |   |   |   |   |   |   |   |
| Item | Feature | Print requirement | Tolerance | Op / tool | Program and block(s) | Program gives | Dev | Result | Remarks |
| 1 | Overall length | 11.000 | ±.005 | 10 / T2 | O04417 N9000-N9020 (N130, N145) | X0 to X11.000 = 11.000 | 0 | OK | Finish pass on D02 |
| 2 | Overall width | 7.500 | ±.005 | 10 / T2 | O04417 N9000-N9020 | Y0 to Y7.500 = 7.500 | 0 | OK |   |
| 3 | Corner radius, 3X | R.500 | ±.005 | 10 / T2 | O04417 N9004, N9012, N9016 | R.500, all three | 0 | OK |   |
| 4 | Angled corner, depth down right side | 2.250 | ±.005 | 10 / T2 | O04417 N9006-N9008 | Y7.500 to Y5.250 = 2.250 | 0 | OK |   |
| 5 | Angled corner, angle | 30° from right side | ±0°30' | 10 / T2 | O04417 N9006-N9008 | 26.57° (X9.875, Y7.5 to X11., Y5.25) | -3.43° | NG | Correction 6. 30° puts the top end at X9.701; program has X9.875, .174 long |
| 6 | Finish thickness | 1.000 | ±.005 | 20 / T1 | O04418 N90-N95, N9500-N9508 | Z0, 1.000 above parallels = 1.000 | 0 | OK | Depends on G55 Z. Mike the first piece |
| 7 | Bore center X | 3.750 | ±.005 | 10 / T2, T12 | O04417 N220-N240, N255-N275, N1000 | X3.7500, all bore tools | 0 | OK |   |
| 8 | Bore center Y | 3.750 | ±.005 | 10 / T2, T12 | O04417 N220-N240, N255-N275, N1000 | Y3.7500, all bore tools | 0 | OK |   |
| 9 | Bearing seat diameter | Ø2.8348 | +.0005 / -.0000 | 10 / T12 | O04417 N1000-N1015 | Ø2.8348 by boring head setting | — | SET | T2 leaves Ø2.8150, .0099 per side. Set on first piece with bore gage |
| 10 | Bearing seat depth (Rev C) | .690 | +.005 / -.000 | 10 / T2, T12 | O04417 N250, N1010 | T2 floor Z-.692; T12 bore Z-.690 | 0.002 | OK | Dev is T2 floor. T12 stops .002 off the floor |
| 11 | Bearing seat corner | R.03 MAX | MAX | 10 / T2, T12 | O04417 N250-N270, N1010 | Tool corner radius, not in program | — | SET | Tool list gives no corner radius. Check T2 and T12 insert (Note C, tab 3) |
| 12 | Thru bore diameter | Ø2.375 | ±.005 | 10 / T2 | O04417 N220-N240 | I-1.1875 = Ø2.3750 | 0 | OK | Rough leaves .015 per side |
| 13 | Thru bore, thru | THRU 1.000 | — | 10 / T2 | O04417 N175-N180, N205-N235 | Z-1.050 (Z.05, 11 x .100) | — | OK | .050 past finished far face |
| 14 | Seal recess diameter | Ø3.250 | ±.005 | 20 / T2 | O04418 N165-N185 | I-1.625 = Ø3.2500 | 0 | OK | D22 rough, D02 finish |
| 15 | Seal recess depth, far side | .125 | ±.005 | 20 / T2 | O04418 N135 | Z-.1250 | 0 | OK |   |
| 16 | Seal recess center, far side | X7.250 Y3.750 (11.000 - 3.750) | .005 TIR to brg bore (Note 8) | 20 / T2 | O04418 N120, N140-N185 | X7.2500 Y3.7500 | 0 | SET | Program location is right. TIR depends on G55 pickup (Note E, tab 3) |
| 17 | Pocket left edge | X7.250 | ±.005 | 10 / T3 | O04417 N420-N425 | X7.2500 | 0 | OK |   |
| 18 | Pocket bottom edge | Y1.250 | ±.005 | 10 / T3 | O04417 N390-N395, N430-N435 | Y1.2500 | 0 | OK |   |
| 19 | Pocket length | 2.750 | ±.005 | 10 / T3 | O04417 N405, N425 | X7.250 to X10.000 = 2.7500 | 0 | OK |   |
| 20 | Pocket width | 2.000 | ±.005 | 10 / T3 | O04417 N395, N415 | Y1.250 to Y3.250 = 2.0000 | 0 | OK |   |
| 21 | Pocket corners, 4X | R.312 | ±.005 | 10 / T3 | O04417 N355-N375 rough; N400, N410, N420, N430 finish | Finish path R.3120. Rough pass reaches .3165 from the R.312 center | 0.0045 | NG | Correction 1. Finish path is right; rough cuts .0045 past it in the corners |
| 22 | Pocket depth | .375 | ±.005 | 10 / T3 | O04417 N315-N320, N9300 L4 | Z.005 - 4 x .095 = Z-.3750 | 0 | OK |   |
| 23 | Slot E1, lower left center | X6.500 Y4.500 | ±.005 | 10 / T3 | O04417 N455, N485-N510 | X6.5000 Y4.5000 | 0 | OK |   |
| 24 | Slot length, center to center | 2.500 | ±.005 | 10 / T3 | O04417 N475, N490-N500 | 2.5000 (X2.2658, Y1.0565) | 0 | OK | Upper center X8.7658 Y5.5565 |
| 25 | Slot angle | 25° | ±0°30' | 10 / T3 | O04417 N475, N490 | 25.00° | 0 | OK |   |
| 26 | Slot width | .688 | ±.005 | 10 / T3 | O04417 N485-N510 | 2 x .3440 = .6880 | 0 | OK |   |
| 27 | Slot thru | THRU 1.000 | — | 10 / T3 | O04417 N465-N470, N9400 L7 | Z.02 - 7 x .150 = Z-1.030 | — | OK | .030 past finished far face |
| 28 | Hole A1 location | X.750 Y.750 | ±.005 | 10 / T4, T11 | O04417 N630, N960 | X.7500 Y.7500, both tools | 0 | OK |   |
| 29 | Hole A2 location | X.750 Y6.750 | ±.005 | 10 / T4, T11 | O04417 N635, N965 | X.7500 Y6.7500, both tools | 0 | OK |   |
| 30 | Hole A3 location | X7.000 Y6.750 | ±.005 | 10 / T4, T11 | O04417 N640, N970 | X7.0000 Y6.7500, both tools | 0 | OK |   |
| 31 | Hole A4 location | X7.000 Y.750 | ±.005 | 10 / T4, T11 | O04417 N645, N975 | X7.0000 Y.7500, both tools | 0 | OK |   |
| 32 | Holes A diameter | Ø.531 | ±.005 | 10 / T11 | O04417 N960-N975 | 17/32 drill = Ø.5313 | 0.0003 | OK |   |
| 33 | Holes A thru | THRU 1.000 | — | 10 / T11 | O04417 N960 | Z-1.190; full dia to Z-1.030 | — | OK | Point .160. Stays .145 above the parallels |
| 34 | C'bore A1 location, far side | X10.250 Y.750 (11.000 - .750) | ±.005 | 20 / T13 | O04418 N210-N220 | X10.2500 Y.7500 | 0 | OK |   |
| 35 | C'bore A2 location, far side | X10.250 Y6.750 (11.000 - .750) | ±.005 | 20 / T13 | O04418 N225 | X10.2500 Y6.7500 | 0 | OK |   |
| 36 | C'bore A3 location, far side | X4.000 Y6.750 (11.000 - 7.000) | ±.005 | 20 / T13 | O04418 N230 | X4.0000 Y6.7500 | 0 | OK |   |
| 37 | C'bore A4 location, far side | X4.000 Y.750 (11.000 - 7.000) | ±.005 | 20 / T13 | O04418 N235 | X4.0000 Y.7500 | 0 | OK |   |
| 38 | C'bore diameter, far side | Ø.812 | ±.005 | 20 / T13 | O04418 N220-N235 | 13/16 c'bore = Ø.8125 | 0.0005 | OK |   |
| 39 | C'bore depth, far side (Rev C) | .530 | ±.010 | 20 / T13 | O04418 N215, N220 | Z-.530, but on H12 | — | NG | Correction 8. Z word is right. Actual depth is off by the T13 to T12 length difference |
| 40 | Hole B1 location | X.750 Y5.250 (-3.000, +1.500 from bore) | ±.001 from bore (Note 7) | 10 / T4, T9, T10 | O04417 N610, N880, N920 | X.7500 Y5.2500, all three tools | 0 | OK |   |
| 41 | Hole B2 location (Rev C) | X10.250 Y.750 (+6.500, -3.000 from bore) | ±.001 from bore (Note 7) | 10 / T4, T9, T10 | O04417 N615, N885, N925 | Spot, drill X10.2500 Y.7500; REAM X10.0000 Y.7500 | -0.25 | NG | Correction 5. Reamer still at Rev B location |
| 42 | Holes B diameter | Ø.5000 REAM | +.0005 / -.0000 | 10 / T9, T10 | O04417 N880-N925 | .5000 reamer; 31/64 drill leaves .0156 | — | SET | Size comes from the reamer. Check with gage pins on first piece |
| 43 | Holes B thru | THRU 1.000 | — | 10 / T9, T10 | O04417 N880, N920 | Ream Z-1.080, full dia to Z-1.035; drill full dia to Z-1.100 | — | OK | Drill point Z-1.245, .090 above the parallels |
| 44 | Hole C1 location, 15° | X5.4404 Y4.2029 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N550, N680, N740 | X5.4404 Y4.2029, all three tools | 0 | OK |   |
| 45 | Hole C2 location, 75° | X4.2029 Y5.4404 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N555, N685, N745 | X4.2029 Y5.4404, all three tools | 0 | OK |   |
| 46 | Hole C3 location, 135° | X2.5126 Y4.9874 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N560, N690, N750 | X2.5126 Y4.9874, all three tools | 0 | OK |   |
| 47 | Hole C4 location, 195° | X2.0596 Y3.2971 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N565, N695, N755 | X2.0596 Y3.2971, all three tools | 0 | OK |   |
| 48 | Hole C5 location, 255° | X3.2971 Y2.0596 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N570, N700, N760 | X3.2971 Y2.0596, all three tools | 0 | OK |   |
| 49 | Hole C6 location, 315° | X4.9874 Y2.5126 (Ø3.500 B.C.) | Ø.014 TP (Note 6) | 10 / T4, T5, T6 | O04417 N575, N705, N765 | Spot, tap X4.9874 Y2.5126; DRILL X4.9784 Y2.5126 | -0.009 | NG | Correction 2. Digits swapped. .0090 off = Ø.018 position |
| 50 | Holes C spacing (Note 5) | 60° apart, C1 at 15° | ±0°30' | 10 / T4, T5, T6 | O04417 N550-N575, N680-N705, N740-N765 | 15°, 75°, 135°, 195°, 255°, 315°; C6 DRILL 314.79° | -0.21° | OK | Angle alone is inside 0°30'. C6 fails on position, line above |
| 51 | Holes C thread | 1/4-20 UNC-2B | — | 10 / T6 | O04417 N730, N740 | S200 F10. = .0500 per rev = 20 TPI | 0 | OK |   |
| 52 | Holes C full thread depth | .50 MIN | MIN | 10 / T6 | O04417 N740 | Z-.575 less .075 chamfer = .500 | 0 | OK | At the minimum, no extra |

… (14 more rows in the original file)

**Sheet: 2 Tools &amp; Structure**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  2  TOOLS AND STRUCTURE |   |   |   |   |   |   |   |   |
| Program | T | Description | Work offset | H | D | S | F | Agrees w/ tool list? Remarks |
| O04417 | 1 | 3.000 face mill, 5 insert | G54 | 1 | — | 510 | 12.5 | Yes |
| O04417 | 2 | 3/4 end mill, 4 fl | G54 | 2 | 22 rough<br>2 finish | 1500 | 18, helix 12 | Yes. D22 = .3900, D02 = .3750. First helix F12. F50. on Z moves in the clear |
| O04417 | 3 | 1/2 end mill, 4 fl | G54 | 3 | 3 finish | 2300 | 20, ramps 12 | Yes. D03 = .2500. Roughing runs on cutter center, no D |
| O04417 | 4 | 3/4 x 90° spot drill | G54 | 4 | — | 300 | 3 | Yes |
| O04417 | 5 | #7 (.201) drill | G54 | 5 | — | 1100 | 5.5 | Yes. X at N705 wrong, correction 2 |
| O04417 | 6 | 1/4-20 bott tap | G54 | 6 | — | 200 | 10 | Yes. 200 / 20 = 10.0 |
| O04417 | 7 | 27/64 drill | G54 | 7 | — | 540 | 4.3 | Yes. Depth at N800 wrong, correction 3 |
| O04417 | 8 | 1/2-13 bott tap | G54 | 8 | — | 120 | 6 | NO. RPM / TPI = 120 / 13 = 9.2308. Correction 4 |
| O04417 | 9 | 31/64 drill | G54 | 9 | — | 470 | 4 | Yes |
| O04417 | 10 | .5000 chucking reamer | G54 | 10 | — | 230 | 2.8 | Yes. X at N925 wrong, correction 5 |
| O04417 | 11 | 17/32 drill | G54 | 11 | — | 430 | 3.9 | Yes |
| O04417 | 12 | Boring head 2.8348 / 2.8353 | G54 | 12 | — | 340 | 1.4 | Yes |
| O04418 | 1 | 3.000 face mill, 5 insert | G55 | 1 | — | 510 | 12.5 | Yes. F30. on Z moves off the part. Reset H01 to G55 Z0 |
| O04418 | 2 | 3/4 end mill, 4 fl | G55 | 2 | 22 rough<br>2 finish | 1500 | 18 | Yes. Reset H02 to G55 Z0 |
| O04418 | 13 | 13/16 flat bottom c'bore, 4 fl | G55 | 12 | — | 240 | 2 | NO. H12 at N215, must be H13. Correction 8 |
| Program | OK / NG | Structure item |   |   |   |   |   | Remarks |
| O04417 | OK | Header: part no., rev, op |   |   |   |   |   | 3120-417 Rev C Op 10, job 26-0112 |
| O04417 | OK | Safe start line; home before every tool change |   |   |   |   |   | N5 and N10. G53 Z0 before all 12 tool changes |
| O04417 | OK | Work offset and G90 called at every tool |   |   |   |   |   | G90 G54 on the first move of all 12 tools. H number = T number on all 12 |
| O04417 | OK | Comp side (G41 / G42), lead-in / lead-out, G40 after each |   |   |   |   |   | G41 climb at N125, N140, N220, N255, N385, N485. All lead in on a line longer than the D value. G40 after each |
| O04417 | OK | G80 after every cycle |   |   |   |   |   | G80 after all 12 cycles |
| O04417 | OK | G91 subs: repeat count, end depth, G90 restored |   |   |   |   |   | N9100 L11 to Z-1.050; N9200 L11 to Z-1.050; N9300 L4 to Z-.375; N9400 L7 to Z-1.030. G90 at N180, N210, N325, N475 |
| O04417 | OK | Rapids clear of stock, jaws and parallels |   |   |   |   |   | Z.1 or higher over the part. N45, N55 rapid at Z0 but off the blank. Profile Z-1.030 is .105 above the jaws |
| O04417 | OK | Thru features clear finished thickness, stay off parallels |   |   |   |   |   | Bore Z-1.050, slot Z-1.030, B drill Z-1.245, A drill Z-1.190. Blank bottom Z-1.335 |
| O04417 | N/A | Far side coordinates mirrored correctly |   |   |   |   |   | Near side op. Nothing mirrored |
| O04417 | OK | Program end; subs end M99 |   |   |   |   |   | M30 at N1030. All 5 subs end M99 |
| O04418 | NG | Header: part no., rev, op |   |   |   |   |   | Header says REV B. Correction 7 |
| O04418 | OK | Safe start line; home before every tool change |   |   |   |   |   | N5 and N10. G53 Z0 before all 3 tool changes |
| O04418 | OK | Work offset and G90 called at every tool |   |   |   |   |   | G90 G55 on the first move of all 3 tools. H wrong on T13, correction 8 |
| O04418 | OK | Comp side (G41 / G42), lead-in / lead-out, G40 after each |   |   |   |   |   | G41 climb at N140 (D22) and N165 (D02). G40 at N160 and N185 |
| O04418 | OK | G80 after every cycle |   |   |   |   |   | One cycle, G80 at N240 |
| O04418 | N/A | G91 subs: repeat count, end depth, G90 restored |   |   |   |   |   | No G91. Face sub N9500 is G90, called 4 times, last at Z0 |
| O04418 | OK | Rapids clear of stock, jaws and parallels |   |   |   |   |   | Z.6 over the sawn face (Z.335). True for T13 only with H13, correction 8 |
| O04418 | OK | Thru features clear finished thickness, stay off parallels |   |   |   |   |   | Faced to Z0 = 1.000 thick. Nothing goes below Z-.530. Last face pass frees thin skins over the bore and slot; watch for loose pieces |
| O04418 | OK | Far side coordinates mirrored correctly |   |   |   |   |   | X = 11.000 - near side X: bore 7.250; c'bores 10.250 and 4.000. Y not changed |
| O04418 | OK | Program end; subs end M99 |   |   |   |   |   | M30 at N255. Sub ends M99 |

**Sheet: 3 Corrections**

| RED CEDAR CHANGE PARTS LLC |   |   |   |   |   |   | Form PC-3  7/23 |
|---|---|---|---|---|---|---|---|
| NC PROGRAM CHECK  -  3  CORRECTIONS TO PROGRAMMER |   |   |   |   |   |   |   |
| No. | Program | Block | Reads now | Should read | Why (print ref / calc) | If run as is | Fixed / re-checked (initials) |
| 1 | O04417 | N355-N375 | N355 G01 X9.735 Y1.515<br>N360 Y2.985<br>N365 X7.515<br>N370 Y1.515<br>N375 X9.735 | N355 G01 X9.72 Y1.53<br>N360 Y2.97<br>N365 X7.53<br>N370 Y1.53<br>N375 X9.72 | Pocket corners 4X R.312 ±.005. Rough pass runs square corners: cutter center is .0665 from the R.312 center, + .250 cutter radius = .3165. Finish pass is R.312, so rough is .0045 past it. New points leave .030 on the walls, .017 in the corners. | Small dig in all 4 pocket corners, .0045 past the finish radius and .0024 past the R.307 limit. Finish pass cannot clean it up. Least serious of the 8. |   |
| 2 | O04417 | N705 | N705 X4.9784 Y2.5126 | N705 X4.9874 Y2.5126 | Hole C6, 315° on Ø3.500 B.C.: X = 3.750 + 1.750 cos 315° = 4.9874. Digits swapped. Spot (N575) and tap (N765) are right. | C6 drilled .0090 off in X = Ø.018 position; Note 6 allows Ø.014. Tap comes down .009 off the drilled hole. |   |
| 3 | O04417 | N800 | N800 G99 G83 Z-.81 R.1 Q.12 F4.3 | N800 G99 G83 Z-.937 R.1 Q.12 F4.3 | Holes D: .81 deep to FULL DIA. 118° point on 27/64 = .127. .810 + .127 = .937. (Holes C already allow for the point.) Leaves .063 to the far face. | Full dia only .683 deep. Tap goes to Z-.735, .052 past full dia, into the drill cone. Broken 1/2-13 tap in D1. |   |
| 4 | O04417 | N840 | N840 G99 G84 Z-.735 R.2 F6. | N840 G99 G84 Z-.735 R.2 F9.2308 | Rigid tap: F = RPM / TPI = 120 / 13 = 9.2308. F6. at S120 is .050 per rev (20 pitch); 1/2-13 lead is .0769. F carries to D2 at N845. | Feed does not match the tap lead. Broken tap or torn threads in D1 and D2. |   |
| 5 | O04417 | N925 | N925 X10. Y.75 | N925 X10.25 Y.75 | Hole B2 X is 10.250 at Rev C (was 10.000). Spot (N615) and ream drill (N885) were moved; the reamer was not. | Reamer comes down .250 off the drilled hole, half in solid. Broken reamer, B2 lost, plate scrapped. |   |
| 6 | O04417 | N9006 | N9006 G01 X9.875 | N9006 G01 X9.701 | Angled corner 30° over 2.250: 11.000 - 2.250 tan 30° = 9.701. X9.875 gives 26.57°. N9006 is in the profile sub, so one fix covers rough (N130) and finish (N145). Clearing cut N100-N105 is right at 30°. | Angled corner 3.4° out (±0°30' allowed), .174 of extra stock at the top edge. |   |
| 7 | O04418 | Header | O04418 (BRG PLATE 3120-417 REV B OP 20) | O04418 (BRG PLATE 3120-417 REV C OP 20) | Print is Rev C. The cutting moves are to Rev C (C'bore Z-.530 at N220); only the header is stale. | No bad cut. Control and file show the wrong rev for this job. |   |
| 8 | O04418 | N215 | N215 G43 H12 Z1. M08 | N215 G43 H13 Z1. M08 | T13 c'bore is in the spindle. H number = T number. H12 is the Op 10 boring head. | C'bores cut at the wrong depth by the length difference, T13 to T12. If T13 is more than 1.0 longer, it hits the plate at rapid on this block. |   |
| NOTES: not counted as corrections, no effect on the hold |   |   |   |   |   |   |   |
| A | O04417 | N840 | Z-.735 gives .6196 full thread by calculation (1-1/2 thd chamfer = .115). Print says .62 MIN. Passed at two places, no margin. While you are in the block, Z-.740 gives .6246 and still clears the corrected drill depth. |   |   |   |   |
| B | O04417 | N1010 | G86 stops the spindle and rapids straight out, so the boring bar can leave a drag line in the 63 finish bearing seat. Size and depth are right. Consider G76 with a small shift if the head can be clocked. |   |   |   |   |
| C | Setup | T2, T12 | R.03 MAX in the bearing seat corner comes from the T2 corner and the T12 insert. Tool list gives neither. Check both are .03 or less before loading. |   |   |   |   |
| D | Setup | Op 20 | Tool list says lengths are touched off to Z0 of the offset in use. T1 and T2 run in both ops: reset H01 and H02 to the G55 Z0 before Op 20. Set H13 there too. |   |   |   |   |
| E | Setup | Op 20 | Seal recess must run within .005 TIR of the bearing bore (Note 8). Indicate the finished bore and set it as G55 X7.250 Y3.750 rather than picking up edges. |   |   |   |   |

## 26-0112\_Redlines.pdf

[Open the file](output/26-0112_Redlines.pdf) · PDF, 91 KB

```
--- page 1 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 1 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
%
O04417 (BRG PLATE 3120-417 REV C OP 10)
(WAPSIE VALLEY FOODS  JOB 26-0112  304 SST)
(HAAS VF-3  G54 = LOWER LEFT CORNER FIN PART, Z0 = FIN TOP FACE)
(O ROBERTS 11-18-25  EDIT 01-12-26)
(T1  3.0 FACE MILL)
(T2  3/4 4FL CARB EM)
(T3  1/2 4FL CARB EM)
(T4  3/4 X 90 SPOT)
(T5  NO 7 DRILL)
(T6  1/4-20 BOTT TAP)
(T7  27/64 DRILL)
(T8  1/2-13 BOTT TAP)
(T9  31/64 DRILL)
(T10 .5000 REAMER)
(T11 17/32 DRILL)
(T12 BORING HEAD 2.8348)
N5 G00 G17 G20 G40 G49 G80 G90
N10 G53 Z0.
(T1 3.0 FACE MILL - FACE TOP)
N15 T1 M06
N20 G00 G90 G54 X-1.9 Y6.35 S510 M03
N25 G43 H01 Z1. M08
N30 G00 Z.1
N35 G01 Z0. F12.5
N40 X12.9
N45 G00 Y3.75
N50 G01 X-1.9
N55 G00 Y1.15
N60 G01 X12.9
N65 G00 Z1.
N70 G00 G53 Z0. M09
N75 M01
(T2 3/4 EM - PROFILE)
N80 T2 M06
N85 G00 G90 G54 X10.36 Y8.458 S1500 M03
N90 G43 H02 Z1. M08
(CLEAR WASTE AT ANGLED CORNER)
N95 G00 Z.1
N100 G01 Z-1.03 F50.
N105 X12.16 Y5.34 F18.
N110 G00 Z.1
(ROUGH PROFILE)
N115 X-1.25 Y3.75
N120 G01 Z-1.03 F50.
N125 G41 D22 X-.5 Y3.25 F18.
N130 M97 P9000
N135 G40 G01 X-1.25 Y3.75
(FINISH PROFILE)
N140 G41 D02 X-.5 Y3.25 F18.
N145 M97 P9000
N150 G40 G01 X-1.25 Y3.75
N155 G00 Z1.
26-0112 Redlines   page 1 of 8

--- page 2 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 2 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
(HELIX ROUGH 2.375 THRU BORE)
N160 G00 X4.1 Y3.75
N165 Z.1
N170 G01 Z.05 F18.
N175 M97 P9100 L11
N180 G90 G03 I-.35 J0. F18.
N185 G01 X3.75
N190 G00 Z.1
N195 X4.5475 Y3.75
N200 G01 Z.05 F18.
N205 M97 P9200 L11
N210 G90 G03 I-.7975 J0. F18.
N215 G01 X3.75
(FINISH 2.375 THRU BORE)
N220 G41 D02 X4.4375 Y3.25 F18.
N225 G03 X4.9375 Y3.75 R.5
N230 I-1.1875 J0.
N235 X4.4375 Y4.25 R.5
N240 G40 G01 X3.75 Y3.75
N245 G00 Z.1
(BRG SEAT - 2.815 DIA, LEAVE .010 PER SIDE FOR T12)
N250 G01 Z-.692 F50.
N255 G41 D02 X4.6575 Y3.25 F18.
N260 G03 X5.1575 Y3.75 R.5
N265 I-1.4075 J0.
N270 X4.6575 Y4.25 R.5
N275 G40 G01 X3.75 Y3.75
N280 G00 Z1.
N285 G00 G53 Z0. M09
N290 M01
(T3 1/2 EM - POCKET AND SLOT)
N295 T3 M06
N300 G00 G90 G54 X8.315 Y2.25 S2300 M03
N305 G43 H03 Z1. M08
(POCKET 2.750 X 2.000 - RAMP AND ROUGH)
N310 G00 Z.1
N315 G01 Z.005 F20.
N320 M97 P9300 L4
N325 G90 G01 X8.935 F20.
N330 G01 X9.335 Y1.915
N335 Y2.585
N340 X7.915
N345 Y1.915
N350 X9.335
N355 G01 X9.735 Y1.515
1
N355 G01 X9.72 Y1.53
N360 Y2.985
N360 Y2.97
N365 X7.515
N365 X7.53
N370 Y1.515
N370 Y1.53
N375 X9.735
N375 X9.72
Correct points leave .030 on walls, .017 in corners. As is,
rough pass cuts .0045 past R.312 in all four corners.
N380 G01 X8.625 Y2.25
26-0112 Redlines   page 2 of 8

--- page 3 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 3 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
(POCKET FINISH)
N385 G41 D03 X8.125 Y1.75 F20.
N390 G03 X8.625 Y1.25 R.5
N395 G01 X9.688
N400 G03 X10. Y1.562 R.312
N405 G01 Y2.938
N410 G03 X9.688 Y3.25 R.312
N415 G01 X7.562
N420 G03 X7.25 Y2.938 R.312
N425 G01 Y1.562
N430 G03 X7.562 Y1.25 R.312
N435 G01 X8.625
N440 G03 X9.125 Y1.75 R.5
N445 G40 G01 X8.625 Y2.25
N450 G00 Z1.
(SLOT .688 WIDE AT 25 DEG - RAMP ROUGH)
N455 G00 X6.5 Y4.5
N460 Z.1
N465 G01 Z.02 F20.
N470 M97 P9400 L7
N475 G90 G01 X8.7658 Y5.5565 F20.
N480 X6.5 Y4.5
(SLOT FINISH)
N485 G41 D03 X6.6454 Y4.1882 F20.
N490 X8.9112 Y5.2448
N495 G03 X8.6204 Y5.8683 I-.1454 J.3118
N500 G01 X6.3546 Y4.8118
N505 G03 X6.6454 Y4.1882 I.1454 J-.3118
N510 G01 X7.0985 Y4.3995
N515 G40 G01 X6.9532 Y4.7113
N520 G00 Z1.
N525 G00 G53 Z0. M09
N530 M01
(T4 3/4 X 90 DEG SPOT)
N535 T4 M06
N540 G00 G90 G54 X5.4404 Y4.2029 S300 M03
N545 G43 H04 Z1. M08
N550 G99 G81 Z-.14 R.1 F3.
N555 X4.2029 Y5.4404
N560 X2.5126 Y4.9874
N565 X2.0596 Y3.2971
N570 X3.2971 Y2.0596
N575 X4.9874 Y2.5126
N580 G80
N585 G00 X10.25 Y4.375
N590 G99 G81 Z-.265 R.1 F3.
N595 X8.625 Y6.75
N600 G80
N605 G00 X.75 Y5.25
N610 G99 G81 Z-.26 R.1 F3.
N615 X10.25 Y.75
N620 G80
N625 G00 X.75 Y.75
N630 G99 G81 Z-.275 R.1 F3.
26-0112 Redlines   page 3 of 8

--- page 4 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 4 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
N635 Y6.75
N640 X7.
N645 Y.75
N650 G80
N655 G00 G53 Z0. M09
N660 M01
(T5 NO 7 DRILL .201)
N665 T5 M06
N670 G00 G90 G54 X5.4404 Y4.2029 S1100 M03
N675 G43 H05 Z1. M08
N680 G99 G83 Z-.75 R.1 Q.1 F5.5
N685 X4.2029 Y5.4404
N690 X2.5126 Y4.9874
N695 X2.0596 Y3.2971
N700 X3.2971 Y2.0596
N705 X4.9784 Y2.5126
2
N705 X4.9874 Y2.5126
C6 at 315°: 3.750 + 1.750 cos 315°. Digits swapped. N575 and
N765 are right.
N710 G80
N715 G00 G53 Z0. M09
N720 M01
(T6 1/4-20 BOTT TAP)
N725 T6 M06
N730 G00 G90 G54 X5.4404 Y4.2029 S200 M03
N735 G43 H06 Z1. M08
N740 G99 G84 Z-.575 R.2 F10.
N745 X4.2029 Y5.4404
N750 X2.5126 Y4.9874
N755 X2.0596 Y3.2971
N760 X3.2971 Y2.0596
N765 X4.9874 Y2.5126
N770 G80
N775 G00 G53 Z0. M09
N780 M01
(T7 27/64 DRILL)
N785 T7 M06
N790 G00 G90 G54 X10.25 Y4.375 S540 M03
N795 G43 H07 Z1. M08
N800 G99 G83 Z-.81 R.1 Q.12 F4.3
3
N800 G99 G83 Z-.937 R.1 Q.12 F4.3
.81 is to full dia. Add .127 for the 118° point. As is, full dia
stops at .683 and the tap goes to .735.
N805 X8.625 Y6.75
N810 G80
N815 G00 G53 Z0. M09
N820 M01
(T8 1/2-13 BOTT TAP)
N825 T8 M06
N830 G00 G90 G54 X10.25 Y4.375 S120 M03
N835 G43 H08 Z1. M08
N840 G99 G84 Z-.735 R.2 F6.
4
N840 G99 G84 Z-.735 R.2 F9.2308
120 RPM / 13 TPI. F6. is 20 pitch. Also feeds D2 at N845.
N845 X8.625 Y6.75
A
Note: No. 4 feed carries here. Option at N840: Z-.740 for
margin on .62 MIN full thread.
N850 G80
N855 G00 G53 Z0. M09
N860 M01
26-0112 Redlines   page 4 of 8

--- page 5 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 5 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
(T9 31/64 DRILL)
N865 T9 M06
N870 G00 G90 G54 X.75 Y5.25 S470 M03
N875 G43 H09 Z1. M08
N880 G99 G83 Z-1.245 R.1 Q.15 F4.
N885 X10.25 Y.75
N890 G80
N895 G00 G53 Z0. M09
N900 M01
(T10 .5000 REAMER)
N905 T10 M06
N910 G00 G90 G54 X.75 Y5.25 S230 M03
N915 G43 H10 Z1. M08
N920 G99 G85 Z-1.08 R.1 F2.8
N925 X10. Y.75
5
N925 X10.25 Y.75
B2 moved to 10.250 at Rev C. N615 and N885 are right,
reamer was missed.
N930 G80
N935 G00 G53 Z0. M09
N940 M01
(T11 17/32 DRILL)
N945 T11 M06
N950 G00 G90 G54 X.75 Y.75 S430 M03
N955 G43 H11 Z1. M08
N960 G99 G83 Z-1.19 R.1 Q.15 F3.9
N965 Y6.75
N970 X7.
N975 Y.75
N980 G80
N985 G00 G53 Z0. M09
N990 M01
(T12 BORING HEAD - 2.8348 BRG BORE)
N995 T12 M06
N1000 G00 G90 G54 X3.75 Y3.75 S340 M03
N1005 G43 H12 Z1. M08
N1010 G99 G86 Z-.69 R.1 F1.4
B
Note: Size and depth OK. G86 can leave a drag line on the 63
finish; consider G76.
N1015 G80
N1020 G00 G53 Z0. M09
N1025 G53 Y0.
N1030 M30
(SUB - OUTSIDE PROFILE)
N9000 G03 X0. Y3.75 R.5
N9002 G01 Y7.
N9004 G02 X.5 Y7.5 R.5
N9006 G01 X9.875
6
N9006 G01 X9.701
30° over 2.250: 11.000 - 1.299. X9.875 gives 26.57°. Fixes
rough (N130) and finish (N145).
N9008 X11. Y5.25
N9010 Y.5
N9012 G02 X10.5 Y0. R.5
N9014 G01 X.5
N9016 G02 X0. Y.5 R.5
N9018 G01 Y3.75
N9020 G03 X-.5 Y4.25 R.5
N9022 M99
(SUB - HELIX 1)
N9100 G91 G03 I-.35 J0. Z-.1 F12.
N9102 M99
26-0112 Redlines   page 5 of 8

--- page 6 of 8 ---
O04417  OP 10  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04417 sheet 6 of 6
HOLD, 6 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
(SUB - HELIX 2)
N9200 G91 G03 I-.7975 J0. Z-.1 F18.
N9202 M99
(SUB - POCKET RAMP)
N9300 G91 G01 X.62 Z-.0475 F12.
N9302 X-.62 Z-.0475
N9304 M99
(SUB - SLOT RAMP)
N9400 G91 G01 X2.2658 Y1.0565 Z-.075 F12.
N9402 X-2.2658 Y-1.0565 Z-.075
N9404 M99
%
26-0112 Redlines   page 6 of 8

--- page 7 of 8 ---
O04418  OP 20  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04418 sheet 1 of 2
HOLD, 2 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
%
O04418 (BRG PLATE 3120-417 REV B OP 20)
7
O04418 (BRG PLATE 3120-417 REV C OP 20)
Print is Rev C.
(WAPSIE VALLEY FOODS  JOB 26-0112  304 SST)
(HAAS VF-3  FAR SIDE UP, FLIPPED LEFT TO RIGHT)
(G55 = LOWER LEFT CORNER AS CLAMPED, Z0 = FIN FAR SIDE FACE)
(O ROBERTS 11-18-25  EDIT 01-12-26)
(T1  3.0 FACE MILL)
(T2  3/4 4FL CARB EM)
(T13 13/16 FLAT BOTTOM C'BORE)
N5 G00 G17 G20 G40 G49 G80 G90
N10 G53 Z0.
(T1 3.0 FACE MILL - FACE TO 1.000 THK)
N15 T1 M06
N20 G00 G90 G55 X-1.9 Y6.35 S510 M03
N25 G43 H01 Z1. M08
N30 G01 Z.255 F30.
N35 M97 P9500
N40 G00 Z.6
N45 X-1.9 Y6.35
N50 G01 Z.17 F30.
N55 M97 P9500
N60 G00 Z.6
N65 X-1.9 Y6.35
N70 G01 Z.085 F30.
N75 M97 P9500
N80 G00 Z.6
N85 X-1.9 Y6.35
N90 G01 Z0. F30.
N95 M97 P9500
N100 G00 Z1.
N105 G00 G53 Z0. M09
N110 M01
(T2 3/4 EM - SEAL RECESS 3.250 DIA)
N115 T2 M06
N120 G00 G90 G55 X7.25 Y3.75 S1500 M03
N125 G43 H02 Z1. M08
N130 G00 Z.1
N135 G01 Z-.125 F50.
N140 G41 D22 G01 X8.375 Y3.25 F18.
N145 G03 X8.875 Y3.75 R.5
N150 I-1.625 J0.
N155 X8.375 Y4.25 R.5
N160 G40 G01 X7.25 Y3.75
N165 G41 D02 G01 X8.375 Y3.25 F18.
N170 G03 X8.875 Y3.75 R.5
N175 I-1.625 J0.
N180 X8.375 Y4.25 R.5
N185 G40 G01 X7.25 Y3.75
N190 G00 Z1.
N195 G00 G53 Z0. M09
N200 M01
26-0112 Redlines   page 7 of 8

--- page 8 of 8 ---
O04418  OP 20  REDLINE
Job 26-0112   3120-417 Rev C   Checked 01-13-26, program as received
O04418 sheet 2 of 2
HOLD, 2 of 8 corrections in this program
Red = change it, as shown. Number = line on tab 3 of the check form. Blue = note only, no change required. Unmarked blocks check OK.
(T13 13/16 FLAT BOTTOM C'BORE)
N205 T13 M06
N210 G00 G90 G55 X10.25 Y.75 S240 M03
N215 G43 H12 Z1. M08
8
N215 G43 H13 Z1. M08
T13 is in the spindle. H12 is the Op 10 boring head length.
N220 G99 G82 Z-.53 R.1 P0.3 F2.
N225 Y6.75
N230 X4.
N235 Y.75
N240 G80
N245 G00 G53 Z0. M09
N250 G53 Y0.
N255 M30
(SUB - FACE ONE LEVEL)
N9500 G01 X12.9 F12.5
N9502 G00 Y3.75
N9504 G01 X-1.9
N9506 G00 Y1.15
N9508 G01 X12.9
N9510 M99
%
26-0112 Redlines   page 8 of 8
```
