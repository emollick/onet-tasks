# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BV-3318-04\_WO26-1187\_setup\_sheets.xlsx

[Open the file](output/BV-3318-04_WO26-1187_setup_sheets.xlsx) · Excel workbook, 15 KB

**Sheet: OP 20**

| BLUE VALLEY MILL &amp; ROLL SERVICE  -  CNC LATHE SETUP SHEET |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form BV-F12  rev 3 |   |   |   |   |   |   |
| PART / REV | BV-3318-04 / C |   | WO | 26-1187 | OP | 20 - roll end |
| PART NAME | Shaft, stub, feed roll - drive end |   | QTY | 13 (12 + 1) | PROGRAM | O03420 |
| MATERIAL | 1144 Stressproof, 2.000 CD rd, ht 8K2217 |   | MACHINE | Haas ST-20 | BY / DATE | Marcus / 10-15-26 |
| STOCK | 9.69 ±.03 saw cut, ends deburred |   | MAX RPM | 2500 | EST CYCLE, MIN | 3.5 (calculated, not timed) |
| WORKHOLDING |   |   |   |   |   |   |
| JAWS / BORE | HARD JAWS, serrated, on the 2.000 bar. No boring. |   |   |   |   |   |
| LOCATES ON | Saw-cut back end against the spindle stop, 1-1/4 pad. Set the stop 5.90 from the jaw face and leave it there for all 13. |   |   |   |   |   |
| GRIP LENGTH | 1.50 (full jaw depth) |   |   |   |   |   |
| STICKOUT | 3.79 from jaw face to saw-cut front end on a 9.69 bar (3.76 to 3.82 over the saw tolerance). 3.70 from jaw face to Z0. |   |   |   |   |   |
| PRESSURE | 250 psi |   |   |   |   |   |
| TAILSTOCK | Not used. Keep it all the way back. |   |   |   |   |   |
| WORK OFFSET |   |   |   |   |   |   |
| Z0 / G54 | Z0 = finished roll end face, .09 inside the saw cut. Measure the first bar (12" caliper), seat it on the stop, touch the saw-cut face and set G54 so that face reads Z+ (bar length - 9.600). A 9.69 bar reads Z+.090. Every part then comes off 9.600 long whatever the saw did. Face stock runs .06 to … |   |   |   |   |   |
| TOOLS (in order used) |   |   |   |   |   |   |
| STA | OFFSET | TOOL | WHAT IT DOES | NOSE R / TIP | TOUCH-OFF | NOTES |
| T01 | 01 | OD rough, DCLNR-16-4D, CNMG 432 | N1  Rough face, taper, collar | .0313 / tip 3 | Tip | Leaves .020 on dia, .005 on faces |
| T07 | 07 | 27/64 cobalt jobber drill, 135° split point | N2  Drill 1.38 deep to full dia | - | Point | No spot: split point, first .10 at .004 feed. Full dia stops at 1.38, point at Z-1.467 |
| T08 | 08 | 1/2-13 H3 spiral flute tap, rigid | N3  Rigid tap to Z-1.280 | - | End of tap | .10 short of the end of full dia |
| T02 | 02 | OD finish, DDJNR-16-4D, DNMG 431 | N4  Finish face, taper, collar | .0156 / tip 3 | Tip | Needs R .0156 and tip 3 in the offset page, or the taper is wrong. First piece: +.010 X wear |
| T09 | 09 | 3/4 x 60° 3-flute countersink, .12 flat | N5  60° grind center, .56 at face | - | Nose flat | Runs last so there is no tap burr on the grind center |
| FIRST PIECE CHECKS |   |   |   |   |   |   |
| FEATURE | TOOL | PRINT / TRAVELER LIMITS | PROGRAMMED | ACTUAL | GAGE | NOTES |
| Taper gage dia | T02 | 1.4990 / 1.5010 at collar face | 1.5000 at Z-2.000 |   | TG-118 ring | Ring large end stands off the collar face .016 for each .001 big. 0 to .016 off is good. Solid on the collar = under 1.5000 and you cannot tell how far. |
| Taper | T02 | .747 / .753 per ft, 75% min contact, 63 finish | .750 per ft |   | TG-118 and blue | Blue before the part leaves the chuck |
| Collar OD | T02 | 1.747 / 1.753 | 1.750 |   | 1-2 mic | Op 30 jaws are bored to this |
| Collar OD length | T02 | Full size past 3.505 from roll end | To Z-3.550 |   | 12" caliper | Step at the 2.000 bar cuts away in op 30 |
| Roll end to collar face | T02 | 1.990 / 2.010 | 2.000 |   | 12" caliper | Op 30 seats on this face: no burr, no dings |
| Roll end chamfer | T02 | .05 / .07 x 45° | .06 x 45° |   | 12" caliper |   |
| Collar chamfer | T02 | .02 / .04 x 45° | .03 x 45° |   | 12" caliper | Taper side. Other side is op 30 |
| Taper to collar corner | T02 | R.03 max | R.016 |   | By eye | Nose radius of T02 |
| 1/2-13 thread | T08 | UNC-2B | 1/2-13 H3 tap |   | 1/2-13 2B plug |   |
| Full thread depth | T08 | 1.00 min | Tap end at Z-1.280 |   | 1/2-13 2B plug | Count turns: 13 full turns = 1.00 |
| Drill depth, full dia | T07 | 1.35 / 1.41 | 1.380 |   | 12" caliper, depth rod | Rod on the point reads up to .087 deeper |
| Grind center dia | T09 | .55 / .57 at face | .560, 60° |   | 12" caliper, 60° center gage | Clean cone, no chatter: op 50 grinds on it |
| Part length | T02 | 9.60 ref (no print size yet) | 9.600 |   | 12" caliper | Leaves .10 to face in op 30 |
| OPERATOR NOTES |   |   |   |   |   |   |
| 1. New program, never run. Run it in graphics, then single block with rapids at 5% on the setup piece.<br>2. First piece: add +.010 to T02 X wear, OPT STOP on. At the stop after N4 check collar OD and taper, bring T02 in, rerun from N4, then run N5. With the .010 in, TG-118 stands about .16 off the … |   |   |   |   |   |   |

**Sheet: OP 30**

| BLUE VALLEY MILL &amp; ROLL SERVICE  -  CNC LATHE SETUP SHEET |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form BV-F12  rev 3 |   |   |   |   |   |   |
| PART / REV | BV-3318-04 / C |   | WO | 26-1187 | OP | 30 - drive end |
| PART NAME | Shaft, stub, feed roll - drive end |   | QTY | 13 (12 + 1) | PROGRAM | O03421 |
| MATERIAL | 1144 Stressproof, 2.000 CD rd, ht 8K2217 |   | MACHINE | Haas ST-20 | BY / DATE | Marcus / 10-15-26 |
| STOCK | From op 20, 9.60 long, roll end finished |   | MAX RPM | 2000 (1500 for N1-N3) | EST CYCLE, MIN | 5.5 + stop at M00 (calculated, not timed) |
| WORKHOLDING |   |   |   |   |   |   |
| JAWS / BORE | SOFT JAWS, one new set (2.00 tall). Bore at 175 psi with the ring in place:  (a) 1.750 dia x 1.30 deep from the jaw face, flat square step at the bottom, corner R.016 max;  (b) 1.56 dia the rest of the way through, so the taper (1.500 at the big end) clears. T10 can bore them where it sits: do not … |   |   |   |   |   |
| LOCATES ON | Taper-side collar face flat on the jaw step. Push it home before you clamp; .0015 shim should not go in. The taper hangs free. The spindle stop must NOT touch: roll end sits 3.30 behind the jaw face, the op 20 stop setting (5.90) clears it. |   |   |   |   |   |
| GRIP LENGTH | 1.30 on the 1.750 collar. .20 of collar stays outside the jaws. |   |   |   |   |   |
| STICKOUT | 6.20 from jaw face to Z0, 6.30 to the saw-cut end |   |   |   |   |   |
| PRESSURE | 175 psi. Do not go over, the collar is finished. |   |   |   |   |   |
| TAILSTOCK | BACK for N1-N3. At the M00, blow out the center; cycle start brings it up (M21). Force about 300 lb. First piece: set the hold point at that M00, before cycle start, with the center firm in the part. MT4 60° extended point center; its 2.25 body ends up about 1.9 off the part face. |   |   |   |   |   |
| WORK OFFSET |   |   |   |   |   |   |
| Z0 / G54 | Z0 = finished drive end face, 7.500 from the jaw step. Measure the first part from op 20 (about 9.600), clamp it on the step, touch the saw-cut end and set G54 so that end reads Z+ (part length - 9.500). A 9.600 part reads Z+.100. Finished length is then 9.500. Check: jaw step at Z-7.50, jaw face … |   |   |   |   |   |
| TOOLS (in order used) |   |   |   |   |   |   |
| STA | OFFSET | TOOL | WHAT IT DOES | NOSE R / TIP | TOUCH-OFF | NOTES |
| T01 | 01 | OD rough, DCLNR-16-4D, CNMG 432 | N1  Rough face | .0313 / tip 3 | Tip | Tailstock back |
| T02 | 02 | OD finish, DDJNR-16-4D, DNMG 431 | N2  Finish face to length | .0156 / tip 3 | Tip | Tailstock back |
| T06 | 06 | #5 plain center drill, HSS, 60° | N3  Center, .40 dia at face | - | Pilot tip | Z-.3715. Then M00, blow out, tailstock up |
| T01 | 01 | OD rough, same tool | N4  Rough turn to collar | .0313 / tip 3 | Tip | TAILSTOCK UP from here on |
| T02 | 02 | OD finish, same tool | N5  Finish thread OD, seat, journal, collar face, chamfers | .0156 / tip 3 | Tip | R .0156 and tip 3 in the offset page. First piece: +.010 X wear |
| T03 | 03 | OD groove, GRIP .125 wide | N6  Thread relief .188 x .870, then collar relief .125 x 1.340 | .008 | Chuck-side edge | Same Z face as T02, or you get a step on the collar face |
| T05 | 05 | OD ring groove, .065 wide | N7  Snap ring groove | .003 | Chuck-side edge | Mic the insert: .063 / .068. It cuts the groove width |
| T04 | 04 | OD thread 16ER, 12UN full profile | N8  1.000-12 thread, 13 passes | - | Center of point | Stops at Z-1.40. Insert edge is .033 off the seat shoulder: get this Z right |
| FIRST PIECE CHECKS |   |   |   |   |   |   |
| FEATURE | TOOL | PRINT / TRAVELER LIMITS | PROGRAMMED | ACTUAL | GAGE | NOTES |
| Overall length | T02 | 9.490 / 9.510 | 9.500 |   | 12" caliper | Out of the chuck |
| Center dia | T06 | .38 / .42 at face | .400, 60° |   | 12" caliper, 60° center gage | At the M00 |
| Journal A dia | T02 | 1.391 / 1.395 (traveler) | 1.393 |   | 1-2 mic | GRIND STOCK. Not the print size. Op 50 takes it to 1.3787 / 1.3781 |
| Journal lead chamfer | T02 | .03 x 45° AFTER grind (.02 / .04) | .037 x 45°, 1.318 dia at the shoulder |   | 12" caliper | Cut deep on purpose. Grinds to .030. Do not shorten it |
| Collar face to journal end | T02 | 1.495 / 1.505 | 1.500 |   | 12" caliper |   |
| Seat dia | T02 | 1.2490 / 1.2500, 63 finish | 1.2495 |   | 1-2 mic | Tightest size. Bring T02 in on this one. Feed .004 |
| Seat runout | T02 | .002 TIR to A | Same clamping as A |   | Indicator | In the chuck, before unclamping. Final check after grind |
| Seat chamfer | T02 | .02 / .04 x 45° | .03 x 45° |   | 12" caliper |   |
| Collar face to thread shoulder | T02 | 4.495 / 4.505 | 4.500 |   | 12" caliper |   |
| Collar width | T02 | 1.495 / 1.505 | 1.500 |   | 12" caliper | Out of the chuck |
| Collar face | T02 | 63 finish, not ground | Feed .004 |   | By eye | No step or drag mark from T03 |
| Collar chamfer | T02 | .02 / .04 x 45° | .03 x 45° |   | 12" caliper |   |
| Collar relief width | T03 | .120 / .130 | .125 |   | 12" caliper | Detail A. Width of T03 |
| Collar relief dia | T03 | 1.335 / 1.345 | 1.340 |   | 1-2 groove mic | Detail A |
| Ring groove location | T05 | .675 / .680, collar face to near wall | .6775 |   | 12" caliper, inside jaws | Read collar face to FAR wall, take off the groove width. About .7425 |
| Ring groove width | T05 | .063 / .068 | .065 |   | Feeler stack (not on crib list) | .063 goes, .069 does not |
| Ring groove dia | T05 | 1.289 / 1.299 | 1.294 |   | 1-2 groove mic | Detail B |
| Thread relief width | T03 | .183 / .193 | .188 |   | 12" caliper | Detail C |
| Thread relief dia | T03 | .865 / .875 | .870 |   | 0-1 groove mic | Detail C |
| Thread major dia | T02 | .987 / .998 | .9925 |   | 0-1 mic | At the OPT STOP before N8 |
| Thread 1.000-12 UNF-2A | T04 | P.D. .9382 / .9441 | .9411 (root X.893) |   | 1.000-12 2A go / no-go rings | Go by the rings. Adjust T04 X wear and rerun N8, tailstock up |
| Thread chamfer | T02 | .07 / .09 x 45° | .08 x 45° |   | 12" caliper |   |
| OPERATOR NOTES |   |   |   |   |   |   |
| 1. New program, never run. Graphics first, then single block with rapids at 5% on the setup piece.<br>2. Before you start, indicate the .20 of finished collar outside the jaws. Aim for .001 TIR or better; rebore the jaws if it will not come in.<br>3. First piece: add +.010 to whatever T02 X wear is … |   |   |   |   |   |   |

## O03420.nc

[Open the file](output/O03420.nc) · machine code (G-code), 2 KB

```
%
O03420 (BV-3318-04 REV C  SHAFT STUB FEED ROLL  OP 20)
(PROG MARCUS  10-15-26  WO 26-1187)
(ROLL END - FACE, 1/2-13 HOLE, TAPER, COLLAR OD)
(MATL 1144 STRESSPROOF 2.000 CD RD X 9.69 SAW CUT)
(HOLD 3-JAW HARD JAWS  1.50 GRIP  3.79 STICKOUT)
(SAW CUT BACK END ON SPINDLE STOP  5.90 FROM JAW FACE)
(G54 Z0 = FINISHED ROLL END FACE  .09 FACE STOCK)
(JAW FACE IS AT Z-3.70  LAST CUT IS Z-3.55)
(T01 CNMG 432 ROUGH  .0313 R)
(T07 27/64 DRILL 135 DEG  Z AT POINT)
(T08 1/2-13 H3 RIGID TAP  Z AT END OF TAP)
(T02 DNMG 431 FINISH  .0156 R)
(T09 3/4 X 60 DEG CSK  Z AT NOSE FLAT)
(NEW PROGRAM - NOT PROVEN OUT)

N1 (T01 ROUGH FACE AND TURN)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T101
G54
G50 S2500
G97 S1000 M03
G00 Z.2 M08
X2.1
G96 S550
Z.05
G01 X-.063 F.008
G00 Z.2
X2.1
Z.005
G01 X-.063 F.008
G00 Z.1
X2.1
G71 P100 Q110 U.02 W.005 D.1 F.012
N100 G00 X1.0588
G01 X1.3788 Z-.06 F.006
X1.5 Z-2. F.004
X1.69
X1.75 Z-2.03 F.006
Z-3.55
N110 X2.06
G97 S1000
G53 G00 X0. M09
G53 G00 Z0.
M01

N2 (T07 DRILL 27/64 X 1.38 DEEP TO FULL DIA)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T707
G54
G50 S2500
G97 S725 M03
G00 Z.1 M08
X0.
G01 Z-.1 F.004 (EASY START - SPLIT POINT, NO SPOT)
G00 Z.1
G83 Z-1.467 Q.25 R.1 F.007
G80
G53 G00 X0. M09
G53 G00 Z0.
M01

N3 (T08 RIGID TAP 1/2-13)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T808
G54
G50 S2500
G97 S230 M03
G00 Z.2 M08
X0.
G84 Z-1.28 R.2 F.076923
G80
G53 G00 X0. M09
G53 G00 Z0.
M01

N4 (T02 FINISH FACE, TAPER, COLLAR)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T202
G54
G50 S2500
G97 S1270 M03
G00 Z.1 M08
X1.7
G96 S700
Z0.
G01 X.36 F.006
G00 Z.1
G42 X2.1
G70 P100 Q110
G00 G40 X2.2
G97 S1270
G53 G00 X0. M09
G53 G00 Z0.
M01

N5 (T09 CSK 60 DEG X .56 DIA - GRIND CENTER)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T909
G54
G50 S2500
G97 S545 M03
G00 Z.1 M08
X0.
G01 Z-.3811 F.004
G04 P0.2
G00 Z.1
G53 G00 X0. M09
G53 G00 Z0.
M05
M30
%
```

## O03421.nc

[Open the file](output/O03421.nc) · machine code (G-code), 3 KB

```
%
O03421 (BV-3318-04 REV C  SHAFT STUB FEED ROLL  OP 30)
(PROG MARCUS  10-15-26  WO 26-1187)
(DRIVE END - FACE, CENTER, TURN, GROOVE, THREAD)
(MATL 1144 STRESSPROOF 2.000 CD RD  9.60 LONG FROM OP 20)
(HOLD SOFT JAWS ON 1.750 COLLAR  1.30 GRIP  6.30 STICKOUT)
(TAPER SIDE COLLAR FACE SEATS ON JAW STEP)
(G54 Z0 = FINISHED DRIVE END FACE  .10 FACE STOCK)
(JAW STEP IS AT Z-7.50  JAW FACE IS AT Z-6.20)
(LAST CUT IS Z-6.05  TAILSTOCK UP AFTER N3)
(T01 CNMG 432 ROUGH  .0313 R)
(T02 DNMG 431 FINISH  .0156 R)
(T06 NO. 5 CENTER DRILL 60 DEG  Z AT PILOT TIP)
(T03 .125 OD GROOVE  .008 R  Z AT CHUCK SIDE EDGE)
(T05 .065 RING GROOVE  .003 R  Z AT CHUCK SIDE EDGE)
(T04 16ER 12UN THREAD  Z AT CENTER OF POINT)
(JOURNAL TURNED 1.393 FOR GRIND  LEAD CHAMFER CUT DEEP)
(TO LEAVE .03 X 45 AT 1.3784 GROUND)
(NEW PROGRAM - NOT PROVEN OUT)

N1 (T01 ROUGH FACE - TAILSTOCK BACK)
G53 G00 X0.
G53 G00 Z0.
M22 (TAILSTOCK BACK IN CASE OF A RESTART)
G20 G18 G40 G80 G99
T101
G54
G50 S1500 (NO CENTER YET - KEEP RPM DOWN)
G97 S1000 M03
G00 Z.2 M08
X2.1
G96 S550
Z.05
G01 X-.063 F.008
G00 Z.2
X2.1
Z.005
G01 X-.063 F.008
G00 Z.1
X2.1
G97 S1000
G53 G00 X0. M09
G53 G00 Z0.
M01

N2 (T02 FINISH FACE - TAILSTOCK BACK)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T202
G54
G50 S1500
G97 S1270 M03
G00 Z.1 M08
X2.1
G96 S700
Z0.
G01 X-.0313 F.006
G00 Z.1
X2.1
G97 S1270
G53 G00 X0. M09
G53 G00 Z0.
M01

N3 (T06 CENTER DRILL .40 DIA AT FACE)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T606
G54
G50 S1500
G97 S760 M03
G00 Z.1 M08
X0.
G01 Z-.3715 F.004
G04 P0.15
G00 Z.1
G53 G00 X0. M09
G53 G00 Z0.
M05
M00 (BLOW OUT CENTER - CYCLE START RUNS TAILSTOCK UP)
M21
M01

N4 (T01 ROUGH TURN - TAILSTOCK MUST BE UP)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T101
G54
G50 S2000
G97 S1000 M03
G00 Z.1 M08
X2.1
G96 S550
G71 P100 Q110 U.02 W.005 D.1 F.012
N100 G00 X.8325
G01 Z0. F.006
X.9925 Z-.08
Z-1.5
X1.1895
X1.2495 Z-1.53
Z-4.5 F.004
X1.3184
X1.393 Z-4.5373 F.006 (.03 CHAM AFTER GRIND)
Z-6.
X1.69 F.004
X1.79 Z-6.05 F.006
N110 X2.06
G97 S1000
G53 G00 X0. M09
G53 G00 Z0.
M01

N5 (T02 FINISH TURN - TAILSTOCK MUST BE UP)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T202
G54
G50 S2000
G97 S1270 M03
G00 Z.1 M08
G42 X2.1
G96 S700
G70 P100 Q110
G00 G40 X2.2
G97 S1270
G53 G00 X0. M09
G53 G00 Z0.
M01

N6 (T03 RELIEFS .188 X .870 AND .125 X 1.340)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T303
G54
G50 S2000
G97 S1000 M03
G00 Z-1.437 M08
X1.35
G96 S350
G01 X.874 F.003
G00 X1.35
Z-1.48
X1.06
G01 Z-1.5 F.003
X.87
G04 P0.08
Z-1.437
G00 X1.85
Z-5.98
X1.45
G01 Z-6. F.003
X1.34
G04 P0.1
X1.45 F.01
G00 Z-5.98
X1.85
G97 S1000
G53 G00 X0. M09
G53 G00 Z0.
M01

N7 (T05 RING GROOVE .065 X 1.294)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T505
G54
G50 S2000
G97 S820 M03
G00 Z-5.3225 M08
X1.45
G96 S300
G01 X1.294 F.002
G04 P0.1
G00 X1.45
G97 S820
G53 G00 X0. M09
G53 G00 Z0.
M01

N8 (T04 THREAD 1.000-12 UNF-2A)
G53 G00 X0.
G53 G00 Z0.
G20 G18 G40 G80 G99
T404
G54
G50 S2000
G97 S1525 M03
G00 Z.3 M08
X1.2
M24 (NO PULLOUT - RUNS INTO RELIEF)
G76 X.893 Z-1.4 K.0498 D.014 A60 F.083333
M23
G53 G00 X0. M09
G53 G00 Z0.
M05
M22 (TAILSTOCK BACK)
M30
%
```
