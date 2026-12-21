# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LC-2207\_Setup\_Sheet\_L-3.xlsx

[Open the file](output/LC-2207_Setup_Sheet_L-3.xlsx) · Excel workbook, 13 KB

**Sheet: OP 10**

| LATHE SETUP SHEET   HAAS ST-20 |   |   |   |   |   | Form L-3 |   |
|---|---|---|---|---|---|---|---|
| Part / Rev |   | LC-2207 / Rev A |   | Program no. |   | O22071   (file O22071.NC) |   |
| Part name |   | Gland, threaded, 4.000 bore x 2.000 rod |   | Op |   | 10, pressure end |   |
| Job / Qty |   | 26-0417 / 6 pcs (7 blanks, 1 is for setup) |   | Programmer / Date |   | J. Maldonado / 4/14/26 |   |
| Material |   | Ductile iron 65-45-12 |   | Blank size |   | 5.250 dia x 3.450 long, saw cut |   |
| Jaws |   | Hard jaws |   | Grip dia / length |   | 5.250 dia / .850 |   |
| Part stop |   | Back of blank on the jaw steps. Nothing behind it for .75 |   | Chuck psi |   | 250 |   |
| Work offset |   | G54 |   | Where Z0 is |   | Finished pressure end face |   |
| Stock to face off |   | .100 this end |   | Jaw face at Z |   | Z-2.500 |   |
| RPM limit |   | 1400 |   | Max X and Z the tools reach |   | X5.450. Drill to Z-3.500, bars to Z-3.400, OD tools to Z-2.250 (.250 off the jaws) |   |
| TOOLS, IN RUNNING ORDER |   |   |   |   |   |   |   |
| N no. | Tool / Offset | Tool | Insert | Nose R | Tip | Reach needed | What it does |
| N1 | T01 / 01 | OD rough, MCLN | CNMG 432 cast iron grade | 0.0315 | 3 | 2.25 | Face. Rough pilot, thread OD, shoulder |
| N2 | T02 / 02 | Drill 1.750, indexable | SPMG, 2 pcs |   |   | 3.50 (has 5.3) | Drill through, no peck |
| N3 | T04 / 04 | Rough boring bar, 1.25 | CCMT 32.52 | 0.0312 | 2 | 3.40 (has 4.0) | Rough bore through |
| N4 | T03 / 03 | OD finish, DDJN | DNMG 431 | 0.0156 | 3 | 2.25 | Finish face, chamfer, pilot, 45°, thread OD, shoulder |
| N5 | T06 / 06 | Finish boring bar, 1.00 | CCMT 32.51 | 0.0156 | 2 | 3.40 (has 3.8) | Finish chamfer and bore through |
| N6 | T05 / 05 | OD groove .125 | GTN .125 wide. Z on chuck-side edge |   |   | .565 deep (has .80) | O-ring groove, then thread relief beside the flange |
| N7 | T07 / 07 | OD thread | 16ER AG60. Z on the point |   |   | 2.185 to holder | 4 1/4-12 thread. Point stops at Z-2.120 in the relief, holder .065 off the flange. M00 after |
| N8 | T08 / 08 | ID groove .125 | .125 wide. Z on chuck-side edge |   |   | 2.17 (has 2.6) | Wear ring groove, then rod seal groove |
| FIRST PIECE CHECKS |   |   |   |   |   |   |   |
| Feature |   |   | Size and limits | Gauge |   | After N no. | Offset to adjust if off |
| Pilot dia, finish 63 |   |   | 3.995 - 3.997, aim 3.996 | 3-4 mic, finish comparator |   | N4 | 03 X (moves thread OD too) |
| Thread OD |   |   | 4.2366 - 4.2480, aim 4.242 | 4-5 mic |   | N4 | 03 X (moves pilot too, so set the pilot first) |
| Face to flange shoulder |   |   | 2.245 - 2.255 | Depth mic |   | N4 | None. T03 cuts both. If off, stop and see if the blank moved |
| Bore, finish 63 |   |   | 2.020 - 2.023, aim 2.0215 | Bore gauge |   | N5 | 06 X |
| O-ring groove dia |   |   | 3.656 - 3.660, aim 3.658 | Groove or blade mic |   | N6 | 05 X (moves relief too) |
| O-ring groove, face to near wall / width |   |   | .445 - .455 / .375 - .380 | Depth mic / gauge blocks |   | N6 | Place: 05 Z (moves relief too). Width: insert, see 1 below |
| Thread relief dia / width |   |   | 4.115 - 4.125 / .185 - .195 | Blade mic / gauge blocks |   | N6 | 05 X. Width: insert, see 1 below |
| Thread 4 1/4-12 UN-2A (pitch dia 4.1873 - 4.1939) |   |   | GO on, NO-GO stops | Ring gauges, part in chuck |   | N7, at the M00 | 07 X minus, rerun N7. See 4 below |
| Wear ring groove dia |   |   | 2.250 - 2.253, aim 2.2515 | Inside groove gauge |   | N8 | 08 X (moves rod seal groove too) |
| Wear ring groove, face to near wall / width |   |   | .495 - .505 / .755 - .765 | Depth mic / gauge blocks |   | N8 | Place: 08 Z. Width: insert, see 1 below |
| Rod seal groove dia, finish 32 |   |   | 2.500 - 2.503, aim 2.5015 | Inside groove gauge, comparator |   | N8 | 08 X (moves wear ring groove too) |
| Rod seal groove, face to near wall / width |   |   | 1.745 - 1.755 / .413 - .423 | Depth mic / gauge blocks |   | N8 | Place: 08 Z. Width: insert, see 1 below |
| STOPS AND THINGS TO WATCH |   |   |   |   |   |   |   |
| 1. BEFORE STARTING: mic the T05 and T08 inserts. The programs count on .125 wide; .1225 to .1275 is OK. A groove width that is off is the insert, and an offset will not fix it.<br>2. Set G54 Z off the jaw face (jaw face = Z-2.500). The blank should then stick out to Z+.100. If it is past Z+.105, … |   |   |   |   |   |   |   |
| FILLED IN AT THE MACHINE ON THE FIRST RUN |   |   |   |   |   |   |   |
| Cycle time |   |   | Operator / Date |   |   |   |   |

**Sheet: OP 20**

| LATHE SETUP SHEET   HAAS ST-20 |   |   |   |   |   | Form L-3 |   |
|---|---|---|---|---|---|---|---|
| Part / Rev |   | LC-2207 / Rev A |   | Program no. |   | O22072   (file O22072.NC) |   |
| Part name |   | Gland, threaded, 4.000 bore x 2.000 rod |   | Op |   | 20, wiper end |   |
| Job / Qty |   | 26-0417 / 6 pcs (7 blanks, 1 is for setup) |   | Programmer / Date |   | J. Maldonado / 4/14/26 |   |
| Material |   | Ductile iron 65-45-12 |   | Blank size |   | Part from op 10: 3.350 long, 5.250 dia flange |   |
| Jaws |   | Soft jaws, bored 3.997 dia x 1.150 deep |   | Grip dia / length |   | 3.997 pilot / 1.150 |   |
| Part stop |   | Pressure end face on the bottom of the jaw bore, at Z-3.250 |   | Chuck psi |   | 120   (turn down from 250) |   |
| Work offset |   | G55 |   | Where Z0 is |   | Finished wiper end face |   |
| Stock to face off |   | .100 this end |   | Jaw face at Z |   | Z-2.100 |   |
| RPM limit |   | 1200 |   | Max X and Z the tools reach |   | X5.450, Z-1.050 (1.050 off the jaws). Inside, Z-.318 |   |
| TOOLS, IN RUNNING ORDER |   |   |   |   |   |   |   |
| N no. | Tool / Offset | Tool | Insert | Nose R | Tip | Reach needed | What it does |
| N1 | T01 / 01 | OD rough, MCLN | CNMG 432 cast iron grade | 0.0315 | 3 | 1.05 | Face. Rough flange OD to just past the back of the flange |
| N2 | T03 / 03 | OD finish, DDJN | DNMG 431 | 0.0156 | 3 | 1.05 | Finish face, chamfer, flange OD |
| N3 | T06 / 06 | Finish boring bar, 1.00 | CCMT 32.51 | 0.0156 | 2 | .20 (has 3.8) | Wiper lip dia and chamfer, 2 rough cuts and 1 finish |
| N4 | T08 / 08 | ID groove .125 | .125 wide. Z on chuck-side edge |   |   | .32 (has 2.6) | Wiper groove |
| FIRST PIECE CHECKS |   |   |   |   |   |   |   |
| Feature |   |   | Size and limits | Gauge |   | After N no. | Offset to adjust if off |
| Bore runout in the soft jaws |   |   | .002 TIR or better | Indicator in the bore |   | Before N1 | None. Clean the jaws and reseat |
| Overall length, faces 63 |   |   | 3.245 - 3.255 | 3-4 mic, finish comparator |   | N2 | G55 Z (moves all 4 tools together). Long = minus |
| Flange OD |   |   | 4.995 - 5.005 | 4-5 or 5-6 mic |   | N2 | 03 X |
| Flange chamfer |   |   | .060 x 45°, ±.005 | Scale or comparator |   | N2 | None. Look at nose R and tip on 03 |
| Wiper lip dia |   |   | 2.250 - 2.255, aim 2.2525 | Bore gauge |   | N3 | 06 X |
| Lip chamfer |   |   | .020 x 45°, ±.005 | Scale or comparator |   | N3 | None. Look at nose R and tip on 06 |
| Wiper groove dia |   |   | 2.500 - 2.505, aim 2.5025 | Inside groove gauge |   | N4 | 08 X |
| Wiper lip, face to groove |   |   | .122 - .128 | Depth or blade mic |   | N4 | 08 Z. Thick lip = plus |
| Wiper groove width |   |   | .190 - .195, aim .1925 | Gauge blocks |   | N4 | None. It is the T08 insert width |
| STOPS AND THINGS TO WATCH |   |   |   |   |   |   |   |
| 1. JAWS: the programs do not bore the soft jaws. They need to be 3.997 dia x 1.150 deep before you start. The bottom of that bore sets the overall length.<br>2. CHUCK PRESSURE: turn it down to 120 before the first finished pilot goes in.<br>3. LOADING: clean the jaw bottom and the pressure end … |   |   |   |   |   |   |   |
| FILLED IN AT THE MACHINE ON THE FIRST RUN |   |   |   |   |   |   |   |
| Cycle time |   |   | Operator / Date |   |   |   |   |

## O22071.NC

[Open the file](output/O22071.NC) · machine code (G-code), 4 KB

```
%
O22071 (LC-2207 REV A GLAND OP 10 PRESSURE END)
(MATL DUCTILE IRON 65-45-12)
(BLANK 5.250 DIA X 3.450 LONG)
(HARD JAWS, GRIP .850, JAW FACE Z-2.500, 250 PSI)
(BACK OF BLANK ON THE JAW STEPS)
(Z0 = FINISHED PRESSURE END FACE, .100 TO COME OFF)
(J. MALDONADO  4/14/26)
(T01 OD ROUGH CNMG 432)
(T02 DRILL 1.750)
(T04 ROUGH BORING BAR CCMT 32.52)
(T03 OD FINISH DNMG 431)
(T06 FINISH BORING BAR CCMT 32.51)
(T05 OD GROOVE .125 WIDE, Z ON CHUCK SIDE EDGE)
(T07 OD THREAD 16ER AG60, Z ON THE POINT)
(T08 ID GROOVE .125 WIDE, Z ON CHUCK SIDE EDGE)
N1 (FACE, ROUGH PILOT, THREAD OD, SHOULDER)
G53 G00 X0.
G53 G00 Z0.
T0101
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S600 M03
G00 X5.450 Z.200
M08
G00 Z.005
G01 X-.063 F.012
G00 Z.100
G00 X5.450
G71 P101 Q102 U.020 W.005 D.085 F.012
N101 G00 X3.776
G01 Z.050
G01 X3.876 Z0.
G01 X3.996 Z-.060
G01 Z-1.250
G01 X4.2423 Z-1.3732
G01 Z-2.250
N102 G01 X5.450
G00 Z.100
M09
G53 G00 X0.
G53 G00 Z0.
M01
N2 (DRILL THROUGH)
G53 G00 X0.
G53 G00 Z0.
T0202
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G97 S760 M03
G00 X0. Z.200
M08
G01 Z.100 F.020
G01 Z-3.500 F.006
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
N3 (ROUGH BORE THROUGH)
G53 G00 X0.
G53 G00 Z0.
T0404
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S500 M03
G00 X1.700 Z.100
M08
G71 P201 Q202 U-.020 W.005 D.065 F.008
N201 G00 X2.2415
G01 Z.050
G01 X2.1415 Z0.
G01 X2.0215 Z-.060
G01 Z-3.400
N202 G01 X1.700
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
N4 (FINISH FACE, PILOT, THREAD OD, SHOULDER)
G53 G00 X0.
G53 G00 Z0.
T0303
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S750 M03
G00 X4.150 Z.100
M08
G00 Z0.
G01 X1.900 F.006
G00 Z.100
G00 X3.676
G42 G01 X3.776 Z.050
G01 X3.996 Z-.060
G01 Z-1.250
G01 X4.2423 Z-1.3732
G01 Z-2.250
G01 X5.350
G40 G00 X5.450
G00 Z.100
M09
G53 G00 X0.
G53 G00 Z0.
M01
N5 (FINISH CHAMFER AND BORE THROUGH)
G53 G00 X0.
G53 G00 Z0.
T0606
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S600 M03
G00 X2.2415 Z.150
M08
G41 G01 Z.050 F.004
G01 X2.0215 Z-.060
G01 Z-3.400
G40 G01 X1.960
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
N6 (O-RING GROOVE, THREAD RELIEF)
G53 G00 X0.
G53 G00 Z0.
T0505
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S400 M03
G00 X4.100 Z.200
M08
(O-RING GROOVE .450 TO .8275, ROUGH)
G00 Z-.580
G01 X3.668 F.004
G00 X4.100
G00 Z-.661
G01 X3.668
G00 X4.100
G00 Z-.742
G01 X3.668
G00 X4.100
G00 Z-.8225
G01 X3.668
G00 X4.100
(FINISH CHUCK SIDE WALL)
G00 Z-.8275
G01 X3.658
G01 X3.678 Z-.8175
G00 X4.100
(FINISH OUTER WALL AND BOTTOM)
G00 Z-.575
G01 X3.658
G01 Z-.8175
G00 X4.100
(THREAD RELIEF 2.060 TO 2.250, ROUGH)
G00 X4.400
G00 Z-2.190
G01 X4.130
G00 X4.400
G01 Z-2.245 F.010
G01 X4.130 F.004
G00 X4.400
(FINISH SHOULDER SIDE, THEN THREAD SIDE AND BOTTOM)
G01 X4.300 Z-2.240 F.010
G01 X4.2423 Z-2.250 F.004
G01 X4.120
G01 X4.140 Z-2.240
G00 X4.400
G00 Z-2.185
G01 X4.120
G01 Z-2.240
G00 X4.400
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
N7 (THREAD 4 1/4-12 UN-2A)
G53 G00 X0.
G53 G00 Z0.
T0707
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G97 S315 M03
G00 X4.400 Z.200
M08
G00 Z-.900
(M24 = STRAIGHT PULL OUT AT THE END OF THE THREAD)
M24
G76 X4.1401 Z-2.120 K.0511 D.016 F.08333 A60
G00 Z.200
M09
M05
G53 G00 X0.
G53 G00 Z0.
M00 (GAUGE THREAD IN THE CHUCK, TIGHT = RERUN N7)
N8 (WEAR RING GROOVE, ROD SEAL GROOVE)
G53 G00 X0.
G53 G00 Z0.
T0808
G18 G20 G40 G80 G97 G99
G54
G50 S1400
G96 S300 M03
G00 X1.970 Z.200
M08
(WEAR RING GROOVE .500 TO 1.260, ROUGH)
G00 Z-.630
G01 X2.2415 F.003
G00 X1.970
G00 Z-.734
G01 X2.2415
G00 X1.970
G00 Z-.838
G01 X2.2415
G00 X1.970
G00 Z-.942
G01 X2.2415
G00 X1.970
G00 Z-1.046
G01 X2.2415
G00 X1.970
G00 Z-1.150
G01 X2.2415
G00 X1.970
G00 Z-1.255
G01 X2.2415
G00 X1.970
(FINISH CHUCK SIDE WALL)
G00 Z-1.260
G01 X2.2515
G01 X2.2315 Z-1.250
G00 X1.970
(FINISH OUTER WALL AND BOTTOM)
G00 Z-.625
G01 X2.2515
G01 Z-1.250
G00 X1.970
(ROD SEAL GROOVE 1.750 TO 2.168, ROUGH)
G00 Z-1.880
G01 X2.4915
G00 X1.970
G00 Z-1.974
G01 X2.4915
G00 X1.970
G00 Z-2.068
G01 X2.4915
G00 X1.970
G00 Z-2.163
G01 X2.4915
G00 X1.970
(FINISH CHUCK SIDE WALL)
G00 Z-2.168
G01 X2.5015
G01 X2.4815 Z-2.158
G00 X1.970
(FINISH OUTER WALL AND BOTTOM)
G00 Z-1.875
G01 X2.5015
G01 Z-2.158
G00 X1.970
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
M30
%
```

## O22072.NC

[Open the file](output/O22072.NC) · machine code (G-code), 2 KB

```
%
O22072 (LC-2207 REV A GLAND OP 20 WIPER END)
(MATL DUCTILE IRON 65-45-12)
(PART FROM OP 10, 3.350 LONG, 5.250 DIA FLANGE)
(SOFT JAWS BORED 3.997 DIA X 1.150 DEEP, 120 PSI)
(GRIP PILOT, PRESSURE END SEATED ON JAW BORE BOTTOM)
(JAW FACE Z-2.100)
(Z0 = FINISHED WIPER END FACE, .100 TO COME OFF)
(J. MALDONADO  4/14/26)
(T01 OD ROUGH CNMG 432)
(T03 OD FINISH DNMG 431)
(T06 FINISH BORING BAR CCMT 32.51)
(T08 ID GROOVE .125 WIDE, Z ON CHUCK SIDE EDGE)
N1 (FACE AND ROUGH FLANGE OD)
G53 G00 X0.
G53 G00 Z0.
T0101
G18 G20 G40 G80 G97 G99
G55
G50 S1200
G96 S600 M03
G00 X5.450 Z.200
M08
G00 Z.005
G01 X1.900 F.012
G00 Z.100
G00 X5.450
G71 P101 Q102 U.020 W.005 D.085 F.012
N101 G00 X4.780
G01 Z.050
G01 X4.880 Z0.
G01 X5.000 Z-.060
G01 Z-1.050
N102 G01 X5.450
G00 Z.100
M09
G53 G00 X0.
G53 G00 Z0.
M01
N2 (FINISH FACE, CHAMFER, FLANGE OD)
G53 G00 X0.
G53 G00 Z0.
T0303
G18 G20 G40 G80 G97 G99
G55
G50 S1200
G96 S750 M03
G00 X5.150 Z.100
M08
G00 Z0.
G01 X1.900 F.006
G00 Z.100
G00 X4.680
G42 G01 X4.780 Z.050
G01 X5.000 Z-.060
G01 Z-1.050
G01 X5.350
G40 G00 X5.450
G00 Z.100
M09
G53 G00 X0.
G53 G00 Z0.
M01
N3 (WIPER LIP DIA AND CHAMFER)
G53 G00 X0.
G53 G00 Z0.
T0606
G18 G20 G40 G80 G97 G99
G55
G50 S1200
G96 S600 M03
G00 X2.128 Z.100
M08
(ROUGH, 2 CUTS)
G01 Z-.200 F.004
G01 X1.960
G00 Z.100
G00 X2.2345
G01 Z-.200
G01 X1.960
G00 Z.150
(FINISH)
G00 X2.3925
G41 G01 Z.050
G01 X2.2525 Z-.020
G01 Z-.180
G40 G01 X2.152
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
N4 (WIPER GROOVE)
G53 G00 X0.
G53 G00 Z0.
T0808
G18 G20 G40 G80 G97 G99
G55
G50 S1200
G96 S300 M03
G00 X1.970 Z.200
M08
(WIPER GROOVE .125 TO .3175, ROUGH)
G00 Z-.255
G01 X2.4925 F.003
G00 X1.970
G00 Z-.3125
G01 X2.4925
G00 X1.970
(FINISH CHUCK SIDE WALL)
G00 Z-.3175
G01 X2.5025
G01 X2.4825 Z-.3075
G00 X1.970
(FINISH LIP SIDE WALL AND BOTTOM)
G00 Z-.250
G01 X2.5025
G01 Z-.3075
G00 X1.970
G00 Z.200
M09
G53 G00 X0.
G53 G00 Z0.
M01
M30
%
```
