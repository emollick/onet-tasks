# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CARD/O4200.NC

[Open the file](output/CARD/O4200.NC) · machine code (G-code), 2 KB

```
%
O4200(2617-03 OP20/OP30 TUBE HOLE SUB)
(T-TOOL A-FIRST ROW B-LAST ROW)
(C1. TUBE SIDE UP, C-1. SHELL SIDE UP)
(Z-T4 DEPTH E1.-FIRST HOLE ONLY)
IF[#20NE3]GOTO25
IF[ABS[#2033-.87]GT.02]THEN#3000=33(CHECK OFFSET 33)
N25#11=1
N30#5=0
#6=99
GOTO#1
(ROWS PER TABLE 1 - #25 Y, #4 X LIMIT)
(#5 LANE, #6 OMIT)
N1#25=12.1587
#4=9.375
#6=-6.875
GOTO40
N2#25=11.0762
#4=10.
#6=7.5
GOTO40
N3#25=9.9938
#4=10.625
GOTO40
N4#25=8.9112
#4=12.5
GOTO40
N5#25=7.8287
#4=13.125
GOTO40
N6#25=6.7462
#4=13.75
GOTO40
N7#25=4.8712
#4=13.4375
#5=.9375
GOTO40
N8#25=3.7888
#4=14.0625
#5=1.5625
GOTO40
N9#25=2.7062
#4=14.6875
#5=.9375
GOTO40
N10#25=1.6238
#4=15.3125
#5=1.5625
#6=14.0625
GOTO40
N11#25=.5413
#4=14.6875
#5=.9375
#6=-13.4375
GOTO40
N12#25=-.5413
#4=15.3125
#5=1.5625
GOTO40
N13#25=-1.6238
#4=14.6875
#5=.9375
GOTO40
N14#25=-2.7062
#4=14.0625
#5=1.5625
GOTO40
N15#25=-3.7888
#4=14.6875
#5=.9375
GOTO40
N16#25=-4.8712
#4=14.0625
#5=1.5625
GOTO40
N17#25=-6.7462
#4=13.75
GOTO40
N18#25=-7.8287
#4=13.125
GOTO40
N19#25=-8.9112
#4=12.5
GOTO40
N20#25=-9.9938
#4=10.625
GOTO40
N21#25=-11.0762
#4=10.
GOTO40
N22#25=-12.1587
#4=9.375
#6=-8.125
GOTO40
N23#25=-13.2413
#4=7.5
#6=5.
GOTO40
N24#25=-14.3238
#4=5.625
N40#12=-#4
N45#24=#12*#11
IF[ABS[#24-#6]LT.01]GOTO80
G90G0X#24Y[#25*#3]
Z.1
IF[#20EQ1]GOTO51
IF[#20EQ2]GOTO52
IF[#20EQ3]GOTO53
(T4 CHAMFER)
G0Z-.34
G1Z#26F5.
G04P200
G0Z.1
GOTO75
(T1 DRILL, OVERLAY TO Z-.42)
N51G1Z-.42F4.55
Z-2.9F7.8
G0Z.1
GOTO75
(T2 REAM)
N52G1Z-2.92F9.
Z.1
GOTO75
(T3 GROOVES DIA 1.0433, SIZE BY D33)
N53#13=[1.0433-#2033]/2
#14=33.6*#13/1.0433
G1Z-.8125F100.
G91X[#13-.04]F20.
G3X.04I.02F#14
I-#13
X-.04I-.02
G1X[.04-#13]F20.
G90Z-1.3125F100.
G91X[#13-.04]F20.
G3X.04I.02F#14
I-#13
X-.04I-.02
G1X[.04-#13]F20.
G90G0Z.1
N75IF[#8EQ1]GOTO99
N80#12=#12+1.25
IF[#12GT[#4+.01]]GOTO90
IF[ABS[#12]GT[#5-.01]]GOTO45
#12=#5
GOTO45
N90#1=#1+1
#11=-#11
IF[#1LE#2]GOTO30
N99G90G0Z.1
M99
%
```

## CARD/O4220.NC

[Open the file](output/CARD/O4220.NC) · machine code (G-code), 4 KB

```
%
O4220(2617-03 OP20 TUBE SIDE UP)
(G54 - STAMP TO COLUMN - USES O4200)
N500(T5 PARTITION GROOVES, WIDTH BY D35)
IF[ABS[#2035-.37]GT.02]THEN#3000=35(CHECK OFFSET 35)
T05M06
G20G90G94G17G40G80
G54G0X-16.5Y5.8087S2000M03
G43H05Z3.M08
Z.1
(SLOT)
G1Z-.193F50.
X0F12.
Y-5.8087
X-16.5
G0Z.1
X16.5
G1Z-.193F50.
X0F12.
G0Z.1
X16.5Y5.8087
G1Z-.193F50.
X0F12.
G0Z.1
(FINISH WALLS, CLIMB)
X16.9
G1Z-.193F50.
G41D35X16.5Y6.0277F12.
X-16.5
G40X-16.9Y5.8087
G41D35X-16.5Y5.5897
X-.219
Y-5.5897
X-16.5
G40X-16.9Y-5.8087
G41D35X-16.5Y-6.0277
X16.5
G40X16.9Y-5.8087
G41D35X16.5Y-5.5897
X.219
Y5.5897
X16.5
G40X16.9Y5.8087
G0Z3.M09
G91G28Z0.
G90
M01(CHECK GROOVE WIDTH AND DEPTH)
N101(T1 DRILL ROWS 1-5, 92 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-9.375Y12.1587S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A1.B5.C1.
G0Z3.M09
G91G28Z0.
G90
M00(INDEX BOTH T1 INSERTS, SET H1)
N102(T1 DRILL ROWS 6-9, 91 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-13.75Y6.7462S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A6.B9.C1.
G0Z3.M09
G91G28Z0.
G90
M00(INDEX BOTH T1 INSERTS, SET H1)
N103(T1 DRILL ROWS 10-13, 94 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-15.3125Y1.6238S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A10.B13.C1.
G0Z3.M09
G91G28Z0.
G90
M00(INDEX BOTH T1 INSERTS, SET H1)
N104(T1 DRILL ROWS 14-17, 91 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-14.0625Y-2.7062S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A14.B17.C1.
G0Z3.M09
G91G28Z0.
G90
M00(INDEX BOTH T1 INSERTS, SET H1)
N105(T1 DRILL ROWS 18-22, 93 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-13.125Y-7.8287S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A18.B22.C1.
G0Z3.M09
G91G28Z0.
G90
M00(INDEX BOTH T1 INSERTS, SET H1)
N106(T1 DRILL ROWS 23-24, 22 HOLES)
T01M06
G20G90G94G17G40G80
G54G0X-7.5Y-13.2413S1300M03
G43H01Z3.M51
G04P2000
G65P4200T1.A23.B24.C1.
G0Z3.M09
G91G28Z0.
G90
M01
N201(T2 REAM ROWS 1-6, 115 HOLES)
T02M06
G20G90G94G17G40G80
G54G0X-9.375Y12.1587S300M03
G43H02Z3.M08
G65P4200T2.A1.B6.C1.
G0Z3.M09
N202(T2 REAM ROWS 7-12, 138 HOLES)
T02M06
G20G90G94G17G40G80
G54G0X-13.4375Y4.8712S300M03
G43H02Z3.M08
G65P4200T2.A7.B12.C1.
G0Z3.M09
G91G28Z0.
G90
M00(SWAP T2, SET H2)
N203(T2 REAM ROWS 13-18, 137 HOLES)
T02M06
G20G90G94G17G40G80
G54G0X-14.6875Y-1.6238S300M03
G43H02Z3.M08
G65P4200T2.A13.B18.C1.
G0Z3.M09
N204(T2 REAM ROWS 19-24, 93 HOLES)
T02M06
G20G90G94G17G40G80
G54G0X-12.5Y-8.9112S300M03
G43H02Z3.M08
G65P4200T2.A19.B24.C1.
G0Z3.M09
G91G28Z0.
G90
M01
N300(T3 GROOVES 1 TEST HOLE)
T03M06
G20G90G94G17G40G80
G54G0X-9.375Y12.1587S1400M03
G43H03Z3.M08
G65P4200T3.A1.B1.C1.E1.
G0Z3.M09
G91G28Z0.
G90
M00(GAUGE GROOVE DIA, ADJUST D33)
N301(T3 GROOVES ROWS 1-6, 115 HOLES)
T03M06
G20G90G94G17G40G80
G54G0X-9.375Y12.1587S1400M03
G43H03Z3.M08
G65P4200T3.A1.B6.C1.
G0Z3.M09
G91G28Z0.
G90
M00(SWAP T3, SET H3 AND D33)
N302(T3 GROOVES ROWS 7-11, 114 HOLES)
T03M06
G20G90G94G17G40G80
G54G0X-13.4375Y4.8712S1400M03
G43H03Z3.M08
G65P4200T3.A7.B11.C1.
G0Z3.M09
G91G28Z0.
G90
M00(SWAP T3, SET H3 AND D33)
N303(T3 GROOVES ROWS 12-16, 116 HOLES)
T03M06
G20G90G94G17G40G80
G54G0X-15.3125Y-.5413S1400M03
G43H03Z3.M08
G65P4200T3.A12.B16.C1.
G0Z3.M09
G91G28Z0.
G90
M00(SWAP T3, SET H3 AND D33)
N304(T3 GROOVES ROWS 17-24, 138 HOLES)
T03M06
G20G90G94G17G40G80
G54G0X-13.75Y-6.7462S1400M03
G43H03Z3.M08
G65P4200T3.A17.B24.C1.
G0Z3.M09
G91G28Z0.
G90
M01
N401(T4 CHAMFER ROWS 1-24, 483 HOLES)
T04M06
G20G90G94G17G40G80
G54G0X-9.375Y12.1587S500M03
G43H04Z3.M08
G65P4200T4.A1.B24.C1.Z-.4935
G0Z3.M09
G91G28Z0.
G90
M01
M30
%
```

## CARD/O4230.NC

[Open the file](output/CARD/O4230.NC) · machine code (G-code), 1 KB

```
%
O4230(2617-03 OP30 SHELL SIDE UP)
(G55 - STAMP TO OPERATOR - USES O4200)
N401(T4 CHAMFER ROWS 1-24, 483 HOLES)
T04M06
G20G90G94G17G40G80
G55G0X-9.375Y-12.1587S500M03
G43H04Z3.2M08
G65P4200T4.A1.B24.C-1.Z-.4735
G0Z3.2M09
G91G28Z0.
G90
M01
N402(T4 CSINK 6 TIE ROD HOLES)
T04M06
G20G90G94G17G40G80
G55G0X-6.875Y-12.1587S500M03
G43H04Z3.2M08
G99G82X-6.875Y-12.1587Z-.2175R.1P200F5.
X7.5Y-11.0762
X14.0625Y-1.6238
X-13.4375Y-.5413
X-8.125Y12.1587
X5.Y13.2413
G80
G0Z3.2M09
G91G28Z0.
G90
M01
N601(T6 DRILL 6 TIE ROD HOLES)
T06M06
G20G90G94G17G40G80
G55G0X-6.875Y-12.1587S720M03
G43H06Z3.2M08
G99G83X-6.875Y-12.1587Z-1.19R.1Q.2F5.04
X7.5Y-11.0762
X14.0625Y-1.6238
X-13.4375Y-.5413
X-8.125Y12.1587
X5.Y13.2413
G80
G0Z3.2M09
G91G28Z0.
G90
M01
N701(T7 TAP 6 TIE ROD HOLES 1/2-13)
T07M06
G20G90G94G17G40G80
G55G0X-6.875Y-12.1587
G43H07Z3.2M08
M29S190
G99G84X-6.875Y-12.1587Z-1.08R.2F14.62
X7.5Y-11.0762
X14.0625Y-1.6238
X-13.4375Y-.5413
X-8.125Y12.1587
X5.Y13.2413
G80
G0Z3.2M09
G91G28Z0.
G90
M01
M30
%
```

## Note\_Oscar\_2617\_M-14.pdf

[Open the file](output/Note_Oscar_2617_M-14.pdf) · PDF, 6 KB

```
Job 2617 stationary tubesheet, M-14: running both sides
To: Oscar Ramirez    Cc: Floyd Warren    Date: Wed 8/19/26    Dwg: D-2617-03 R2
O4220 = Op 20, tube side up, G54, about 14 h. O4230 = Op 30, shell side up, G55, about 30 min. Both call O4200, so all three must be
loaded; never start O4200 by itself. They add 6,290 characters (O4200 1,883, O4220 3,417, O4230 990) to the 7,040 free. Nothing comes out.
After Dmitri loads, the directory should read 61 programs, 2 free, 750 characters free. Check that before he locks the key at 3. The tool paths
were checked on a computer, not on M-14: single-block the first hole of every tool.
Where each section starts
Search
Work
Rows
Holes
Minutes
What happens at the end
O4220  N500
T5 partition grooves
-
3 grooves
20
M01. Measure width and depth before drilling
N101
T1 drill
1-5
92
42
M00. Index both inserts, set H1
N102
T1 drill
6-9
91
41
M00. Index both inserts, set H1
N103
T1 drill
10-13
94
43
M00. Index both inserts, set H1
N104
T1 drill
14-17
91
41
M00. Index both inserts, set H1
N105
T1 drill
18-22
93
42
M00. Index both inserts, set H1
N106
T1 drill
23-24
22
10
M01
N201
T2 ream
1-6
115
78
Runs on into N202, no stop
N202
T2 ream
7-12
138
94
M00. Swap T2, set H2
N203
T2 ream
13-18
137
93
Runs on into N204, no stop
N204
T2 ream
19-24
93
63
M01
N300
T3 tube grooves, test hole
1
1
1
M00. Gauge the groove, adjust D33
N301
T3 tube grooves
1-6
115
60
M00. Swap T3, set H3 and D33
N302
T3 tube grooves
7-11
114
59
M00. Swap T3, set H3 and D33
N303
T3 tube grooves
12-16
116
60
M00. Swap T3, set H3 and D33
N304
T3 tube grooves
17-24
138
72
M01
N401
T4 chamfer, tube side
1-24
483
24
M01, then end. Turn the sheet
O4230  N401
T4 chamfer, shell side
1-24
483
22
M01
N402
T4 countersink
tie rods
6
1
M01
N601
T6 drill
tie rods
6
3
M01
N701
T7 tap 1/2-13
tie rods
6
2
M01, then end
Walking away, and when you turn the sheet
Between forced stops: about 40 min drilling, 2 h 50 on the first ream run (N201-N202), 2 h 35 on the second, 1 h grooving (70 min on
N304). Minutes are calculated at 100% override and leave out your time at stops. I allowed 10 min for each of the 10 M00s: start at noon Friday
and side one is done about 4 am Saturday. Plan to turn it Saturday after 6 am, with your help there. Even a 2 pm start is done by about 6.
Keep OPT STOP on for N500; with it off, a tool that ends in M01 runs straight into the next one.
After an M00, cycle start goes on to the next section. If a tool goes: change it, set its length, search that section's N number, cycle start. Nothing
carries over. It recuts that section only: 43 min at worst drilling, 94 reaming, 72 grooving.
Offsets to fill in
Offset
What goes in
G54 / G55
X0 Y0 center of sheet. Z0 finished face that is up: tube side for G54, shell side for G55.
H1 to H7
Tool lengths by O9500, same number as the tool. Set again after every insert or tool change.
D33 (T3)
Measured cutter diameter, .870 nominal. Groove target Ø1.043. Groove .002 small: lower D33 by .002. At each new T3, enter its
diameter with the same correction.
D35 (T5)
Cutter diameter less .005: start at .370. That aims for .443 wide (.438 to .448 allowed). Narrow: lower D35 by what is missing and
run N500 again. Shallow (.188 to .198 allowed): lower H5.
H4 (T4)
Sets chamfer size. Aim for Ø1.112 at the face on the tube side, Ø1.072 on the shell side, Ø.56 on the tie rods. Lower H4 is bigger.
Alarm
D33 outside .850-.890 or D35 outside .350-.390 stops with a CHECK OFFSET alarm. Fix it, reset, search the N number.
What I decided, and why
1. Op 30 is turned 180° from drawing sheet 2, because the crane roll puts the 0° stamp at you. Tie rod signs are reversed from Table 2: hole
A is at X-6.8750 Y-12.1587. Before O4230, look: the row nearest the column has 10 holes, the row nearest you 15. If not, do not start.
2. Risers: the setup sheet says outside Ø32.4, but the outer tube holes reach Ø31.8. Set the inside edges outside Ø32.9 so the drill and
reamer keep the .500 in PS-07.
3. Drill slows for the overlay down to Z-.420. Nadia's thickest reading is .338, not the .25 on the drawing. Add .040 for the drill point and .042
for spots between her readings.
4. Stops use the 2.781 plate she measured. That gives 94 holes per insert set (96, figured on nominal, goes over the 22 ft limit) and 258 per
reamer. T3 needs four cutters. Beyond what is loaded you use 5 insert sets, 1 reamer and 3 T3; the crib has 8, 2 and 4.
5. Tube grooves feed at 2.79 in/min. It looks slow and it is right: it gives .003 per tooth at the wall, and the control does not correct for that.
Do not turn it up.
6. Tie rod holes are tight for depth: drill point 1.190 (1.20 max), tap 1.080 for .888 full thread (.88 min). Only .023 is left under the tap, so take
care with H6 and H7.
7. I added two things: the N300 test hole, so you can size the groove before the other 482, and the N202 and N204 starts, so a broken reamer
does not cost you three hours.
```
