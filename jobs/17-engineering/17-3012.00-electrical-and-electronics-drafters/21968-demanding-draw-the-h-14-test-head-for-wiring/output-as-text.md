# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## H-14\_cover\_note.docx

[Open the file](output/H-14_cover_note.docx) · Word document, 38 KB

**H-14 test head, Rev A: what changed and what I need from you**

**To:** Vikram Hansen **Cc:** Miguel Powell, Homer Wright **From:** Jennifer Walker **Date:** April 16, 2026

Vikram, the H-14 package is ready to drill and wire. It has 66 probes, all from free stock. Six steps in draft 3 need a change before the first board runs. Miguel also has one frame wire to add before step 25.

##### Vikram: change these steps

| **Step**     | **Change**                                                                                             | **Why**                                                                                                                                                                                                                                                                |
|--------------|--------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **22**       | Read K2_NO on **MB02**, not MA12.                                                                      | K2_NO is at 120 VAC and mux A is rated 30 VAC. MB02 is rated 300 VAC and your program does not use it.                                                                                                                                                                 |
| **4 and 29** | Keep **UR1 open** in step 4. Close it for step 29 only, then open it.                                  | The frame ties 485_REF to TB-G, for H-12. Wired straight to ISO_GND, it would short out the isolation and step 4 would fail every board. I put a UR1 contact in that line. Step 4 is now your only isolation check, because ISO_GND and GND are joined during step 29. |
| **14**       | CTR1 is on **CLKO**, not XTAL2. Same resource, same limits.                                            | A probe and coax would pull the crystal or stop it. The test firmware puts the buffered 8 MHz on CLKO.                                                                                                                                                                 |
| **24**       | Drop DIO16. Read **MA08** with LOAD1 at 0.1 A: about 24 V with the brake OFF, under 0.12 V with it ON. | BRK_GATE has no target we can probe. This shows that the brake switches. It does not measure the gate voltage.                                                                                                                                                         |
| **30**       | Keep the brake **ON** while PS1 goes off, and read the bus on MA01.                                    | LOAD1 reaches the 24 V bus only through Q1. Check on the first board that Q1 holds on long enough to get under 2 V.                                                                                                                                                    |

##### Miguel: frame wire first, then the head

- **Add one frame wire:** 16 AWG black from an open TB-G stud to **J3-11** (sheet 3, clouded). With J3-4 out, J3-3 would carry 9.5 A and is good for 7.5 A. No other head lands on J3-11. Please add it to F-2-W and the pin list.

- **Leave P3-4, P3-9 and P3-10 empty.** H-07 straps pin 9 to earth and H-11 straps pin 10 to PS1+.

- **Wire to S100 probes is 22 AWG,** signals included, because that receptacle takes nothing else. Shared nets meet at 12 splices, SP1 to SP12.

- **P3-17 and P3-19 need 22 AWG reducers.** They are not on the stock sheet, so please check that you have two.

- **Two color exceptions:** the load cell signal pair is black/red, and the white in a twisted pair is not neutral. The rack has nothing else. Tag both ends.

##### Homer: drill Friday

- **Zero on the center of pin A, not the plate corner.** Pin A is at 8.000, 1.900 in your blank file. UUT side up, as you load it. Do not mirror it.

- **66 holes:** 3 at .1300, 51 at .0670, 10 at .0550, 2 at .0390. The two .0390 holes (probes 59 and 60) leave only .011 of plate between them.

- **Please order spares now.** H-14 takes the last free H187-C, S075-K and S050-K, and lead time is three weeks. At 60 boards a month we will need them.

##### What I chose where there was a choice

- The three free H187 probes carry +24V_IN, BRK_OUT and BRK_RTN. The 9.5 A ground return is on five S100 probes, so one can miss and the rest stay under 3 A.

- BRK_FB is on the D9 lead. TP15 is less than .250 from the 120 VAC probes. That lead, the three relay coils and LED3 are under coating, so they get needle tips.

## H-14\_drawing\_set\_RevA.pdf

[Open the file](output/H-14_drawing_set_RevA.pdf) · PDF, 100 KB

```
--- page 1 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
TEST POINT LAYOUT, UUT SIDE
DWG NO.
H-14-1
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
3/4, DETAILS NOTED
SHEET
1 OF 8
PIN A  .123  DATUM 0,0
PIN K  .125  LOAD KEY  (.170, 6.170)
PIN B  .154  (-3.950, 5.950)
P1
P2
P3
SW1
GATE SWITCH, N.O.
E1 STUD, PE
STIFFENER
NO HOLES, Y 3.190 TO 3.630
OPERATOR SIDE
UUT OUTLINE, 4100-217 REV D, TURNED 90 DEG CCW
TB2
TB1
TB3
TB4
J5
J7
DETAIL A
DETAIL B
DETAIL C
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
VIEW FROM THE UUT SIDE.  X POSITIVE RIGHT, Y POSITIVE AWAY FROM THE OPERATOR.  PLATE CORNER AT LOWER LEFT IS (-8.000, -1.900).
NO.
NET
TARGET
X
Y
SERIES
1
+24V_IN
TP1
-0.350
0.300
S100
2
DI1
TP12
-3.300
0.550
S100
3
+24V_IN
TB1-1
-0.100
0.650
H187
4
+24V_F
TP7
-1.000
0.700
S100
5
DI2
TP13
-3.300
0.750
S100
6
GND
TP2
-0.370
0.800
S100
7
GND
TB1-2
-0.100
0.850
S100
8
DI3
TB3-3
-3.900
0.950
S100
9
GND
TP3
-0.370
0.950
S100
10
BRK_OUT
TB1-3
-0.100
1.050
H187
11
DI4
TB3-4
-3.900
1.100
S100
12
GND
TP4
-0.370
1.100
S100
13
DI5
TB3-5
-3.900
1.250
S100
14
GND
TP5
-0.370
1.250
S100
15
BRK_RTN
TB1-4
-0.100
1.250
H187
16
BRK_OUT
TP30
-0.750
1.350
S100
17
DI6
TB3-6
-3.900
1.400
S100
18
DI7
TB3-7
-3.900
1.550
S100
19
BRK_RTN
TP31
-1.110
1.580
S100
20
DI8
TB3-8
-3.900
1.700
S100
21
GND
TP32
-1.110
1.820
S100
22
DI_COM
TB3-9
-3.900
1.850
S100
23
GND
TP6
-0.700
1.900
S100
24
BRK_FB
D9-K
-1.650
1.950
S100
25
+5V
TP48
-2.600
2.200
S100
26
K1_DRV
K1-1
-1.450
2.200
S100
27
K1_COM
TB2-1
-0.100
2.350
S100
28
AI1+
TB4-1
-3.900
2.500
S100
29
K3_DRV
K3-1
-2.550
2.550
S100
30
K1_NO
TB2-2
-0.100
2.550
S100
31
AI1-
TB4-2
-3.900
2.650
S100
32
K2_COM
TB2-3
-0.100
2.750
S100
33
AI2+
TB4-3
-3.900
2.800
S100
34
K2_DRV
K2-1
-1.450
2.850
S100
35
AI2-
TB4-4
-3.900
2.950
S100
36
K2_NO
TB2-4
-0.100
2.950
S100
37
LC_SIG+
TP40
-3.450
3.800
S100
38
K3_COM
TP18
-0.350
3.800
S100
39
LED1
TP27
-2.600
3.850
S100
40
+3V3
TP9
-1.350
3.900
S100
41
GND
TP14
-0.950
3.900
S100
42
LC_SIG-
TP41
-3.450
3.920
S100
43
K3_NO
TP19
-0.350
3.950
S100
44
AIN1_F
TP33
-3.100
4.050
S075
45
LC_EXC-
TP42
-3.450
4.100
S100
46
AIN2_F
TP34
-3.100
4.130
S075
47
TXD
TP20
-2.150
4.150
S075
48
LC_AMP
TP35
-3.100
4.210
S075
49
RXD
TP21
-2.150
4.230
S075
50
LC_EXC+
TP43
-3.450
4.250
S100
51
-5V
TP36
-3.100
4.290
S075
52
CLKO
TP22
-2.150
4.310
S075
53
LED2
TP24
-2.150
4.470
S075
54
AGND
TP37
-3.350
4.550
S100
55
WDO
TP25
-2.150
4.550
S075
56
AGND
TP38
-3.350
4.800
S100
57
BOOT0
TP29
-2.400
4.900
S100
58
VREF_2V5
TP39
-3.150
5.300
S100
59
SWDIO
J7-2
-1.750
5.428
S050
60
SWCLK
J7-4
-1.700
5.428
S050
61
NRST
J7-10
-1.550
5.428
S075
62
GND
TP16
-2.350
5.550
S100
63
LED3
D5-A
-3.650
5.600
S100
64
ISO_GND
J5-3
-1.450
5.900
S100
65
RS485_B
J5-2
-1.350
5.900
S100
66
RS485_A
J5-1
-1.250
5.900
S100
DETAIL A,  2:1
37  LC_SIG+
39  LED1
42  LC_SIG-
44  AIN1_F
45  LC_EXC-
46  AIN2_F
47  TXD
48  LC_AMP
49  RXD
50  LC_EXC+
51  -5V
52  CLKO
53  LED2
54  AGND
55  WDO
DETAIL B,  5:1
59  SWDIO
60  SWCLK
61  NRST
DETAIL C,  2:1
1
3
6
7
9
10
12
14
15
Gray: J7 pads
H187, .1300 hole
S100, .0670 hole
S075, .0550 hole
S050, .0390 hole
Red outline: 120 VAC net
Hatched: no hole centers
NOTES
1. Datum is the center of pin A. Inches, three places.
2. UUT loads component side up. Probes come up
    from below onto the bottom side.
3. Board is turned 90 deg CCW from the CAD view.
    X = -(CAD Y - 1.250),  Y = CAD X - 1.250.
4. Use crown tips on bare pads, cups on bare leads,
    needles on the 5 coated leads: 24, 26, 29, 34, 63.
5. Tightest holes: 59 and 60 are on .050 centers,
    .011 of plate left between them.
6. Drill file is H-14_plate_RevA.dxf. Zero is pin A,
    not the plate corner.
7. Bottom side parts are dashed in the details.
8. Part numbers and remarks are in the probe list.
NO ACCESS
NET
PLAN STEP
REASON
BRK_GATE
24, DIO16
U9-5 and U9-6 are .024 pads under coating, .005 from the
U9 body. The rule is bare metal and .060 clear of a body.
V077 and V078 are vias under coating.
Q1 is on the component side. No test pad, no soldered lead.
ACCESSIBLE BUT MOVED
NET
PLAN STEP
CHANGE
XTAL2
14, CTR1
No probe. CTR1 is on CLKO, probe 52, buffered 8 MHz.
PROBE COUNT AND SPRING FORCE
PART
QTY
FREE STOCK
LEFT
OZ EACH
OZ
H187-C
3
3
0
10.0
30.0
S100-C
19
28
9
6.0
114.0
S100-K
27
35
8
6.0
162.0
S100-N
5
9
4
8.0
40.0
S075-K
10
10
0
5.0
50.0
S050-K
2
2
0
3.5
7.0
TOTAL
66
403.0
BY SERIES:  H187  3    S100  51    S075  10    S050  2
TOTAL SPRING FORCE  403 oz  =  25.2 lb AT WORKING TRAVEL

--- page 2 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
TEST POINT LAYOUT AND PIN FACES, WIRING SIDE
DWG NO.
H-14-2
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
3/4, DETAILS NOTED
SHEET
2 OF 8
PIN A  .123  DATUM 0,0
PIN K  .125  LOAD KEY
PIN B  .154  (-3.950, 5.950)
P1
P2
P3
SW1
GATE SWITCH, N.O.
E1 STUD, PE
STIFFENER
NO HOLES, Y 3.190 TO 3.630
OPERATOR SIDE
UUT OUTLINE, 4100-217 REV D, TURNED 90 DEG CCW
TB2
TB1
TB3
TB4
J5
J7
DETAIL A
DETAIL B
DETAIL C
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59 60
61
62
63
64
65
66
120 VAC BUNDLE
ON ITS OWN. P3-13,
15, 17, 18, 19, 20
VIEW FROM THE WIRING SIDE, HEAD TURNED OVER LEFT TO RIGHT.  X POSITIVE IS TO THE LEFT HERE.  COORDINATES ARE THE SAME AS H-14-1.
NO
NET
X
Y
1
+24V_IN
-0.350
0.300
2
DI1
-3.300
0.550
3
+24V_IN
-0.100
0.650
4
+24V_F
-1.000
0.700
5
DI2
-3.300
0.750
6
GND
-0.370
0.800
7
GND
-0.100
0.850
8
DI3
-3.900
0.950
9
GND
-0.370
0.950
10
BRK_OUT
-0.100
1.050
11
DI4
-3.900
1.100
12
GND
-0.370
1.100
13
DI5
-3.900
1.250
14
GND
-0.370
1.250
NO
NET
X
Y
15
BRK_RTN
-0.100
1.250
16
BRK_OUT
-0.750
1.350
17
DI6
-3.900
1.400
18
DI7
-3.900
1.550
19
BRK_RTN
-1.110
1.580
20
DI8
-3.900
1.700
21
GND
-1.110
1.820
22
DI_COM
-3.900
1.850
23
GND
-0.700
1.900
24
BRK_FB
-1.650
1.950
25
+5V
-2.600
2.200
26
K1_DRV
-1.450
2.200
27
K1_COM
-0.100
2.350
28
AI1+
-3.900
2.500
NO
NET
X
Y
29
K3_DRV
-2.550
2.550
30
K1_NO
-0.100
2.550
31
AI1-
-3.900
2.650
32
K2_COM
-0.100
2.750
33
AI2+
-3.900
2.800
34
K2_DRV
-1.450
2.850
35
AI2-
-3.900
2.950
36
K2_NO
-0.100
2.950
37
LC_SIG+
-3.450
3.800
38
K3_COM
-0.350
3.800
39
LED1
-2.600
3.850
40
+3V3
-1.350
3.900
41
GND
-0.950
3.900
42
LC_SIG-
-3.450
3.920
NO
NET
X
Y
43
K3_NO
-0.350
3.950
44
AIN1_F
-3.100
4.050
45
LC_EXC-
-3.450
4.100
46
AIN2_F
-3.100
4.130
47
TXD
-2.150
4.150
48
LC_AMP
-3.100
4.210
49
RXD
-2.150
4.230
50
LC_EXC+
-3.450
4.250
51
-5V
-3.100
4.290
52
CLKO
-2.150
4.310
53
LED2
-2.150
4.470
54
AGND
-3.350
4.550
55
WDO
-2.150
4.550
56
AGND
-3.350
4.800
NO
NET
X
Y
57
BOOT0
-2.400
4.900
58
VREF_2V5
-3.150
5.300
59
SWDIO
-1.750
5.428
60
SWCLK
-1.700
5.428
61
NRST
-1.550
5.428
62
GND
-2.350
5.550
63
LED3
-3.650
5.600
64
ISO_GND
-1.450
5.900
65
RS485_B
-1.350
5.900
66
RS485_A
-1.250
5.900
P1, WIRE SIDE
AS IT SITS ON THE BENCH WITH THE HEAD TURNED OVER
B25
INTLK_B
A25
INTLK_A
B24
ID_COM
A24
B23
ID3
A23
ID2
B22
ID1
A22
B21
AI2-
A21
AI2+
B20
AI1-
A20
AI1+
B19
GND
A19
CLKO
B18
A18
GND
B17
TXD
A17
RXD
B16
A16
+3V3
B15
GND
A15
NRST
B14
SWCLK
A14
SWDIO
B13
GND
A13
DI_COM
B12
A12
LED1
B11
A11
K3_DRV
B10
A10
K2_DRV
B9
A9
K1_DRV
B8
A8
DI8
B7
A7
DI7
B6
A6
DI6
B5
A5
DI5
B4
A4
DI4
B3
WDO
A3
DI3
B2
LED3
A2
DI2
B1
LED2
A1
DI1
P2, WIRE SIDE
AS IT SITS ON THE BENCH WITH THE HEAD TURNED OVER
B25
A25
B24
GND
A24
+24V_IN
B23
A23
BOOT0
B22
+3V3
A22
B21
ISO_GND
A21
485_REF
B20
RS485_B
A20
RS485_A
B19
485_REF
A19
SIM_SHLD
B18
LC_EXC-
A18
LC_EXC+
B17
LC_SIG-
A17
LC_SIG+
B16
A16
B15
GND
A15
BRK_FB
B14
GND
A14
ISO_GND
B13
K3_NO
A13
K3_COM
B12
A12
B11
AGND
A11
LC_AMP
B10
AGND
A10
AIN2_F
B9
AGND
A9
AIN1_F
B8
BRK_OUT
A8
+24V_F
B7
GND
A7
BRK_RTN
B6
LC_EXC-
A6
LC_EXC+
B5
AGND
A5
VREF_2V5
B4
AGND
A4
-5V
B3
GND
A3
+3V3
B2
GND
A2
+5V
B1
GND
A1
+24V_F
P3, WIRE SIDE
AS IT SITS ON THE BENCH WITH THE HEAD TURNED OVER
24
PE
23
22
21
20
AC1_N
19
K2_NO
18
AC1_N
17
K1_NO
16
15
AC1_N
14
13
AC1_L
12
11
GND
10
9
8
BRK_RTN
7
BRK_RTN
6
BRK_OUT
5
BRK_OUT
4
DEAD
3
GND
2
+24V_IN
1
+24V_IN
Black = wired. Open = leave empty. X = no contact in the cavity. P3-4, P3-9 and P3-10 stay empty in this head.
SAME FACES, WIRE SIDE, HEAD RIGHT SIDE UP (reads the same as the J faces on F-2-W sheet 1)
P1
A1
B1
A25
B25
P2
A1
B1
A25
B25
1
24
P3
DETAIL A,  2:1
37  LC_SIG+
39  LED1
42  LC_SIG-
44  AIN1_F
45  LC_EXC-
46  AIN2_F
47  TXD
48  LC_AMP
49  RXD
50  LC_EXC+
51  -5V
52  CLKO
53  LED2
54  AGND
55  WDO
DETAIL C,  2:1
1
3
6
7
9
10
12
14
15
DETAIL B,  5:1
59  SWDIO
60  SWCLK
61  NRST
H187
S100
S075
S050
Red outline: 120 VAC net
Hatched: no hole centers
S100: 22 AWG crimp.  H187: two 16 AWG
S075, S050: 26 AWG solder
Put each splice within 2 in. of its probe. Keep the 120 VAC
bundle off the others. If it must cross, cross at a right angle.
Wires are on H-14-3 to H-14-8 and in the wire list.

--- page 3 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, DC POWER, LOAD AND REMOTE SENSE
DWG NO.
H-14-3
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
3 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
3-01   16 AWG 600 V  RED
3-02   16 AWG 600 V  RED
+24V_IN TB1-1
3
3-05   16 AWG 600 V  RED
3-06   16 AWG 600 V  RED
BRK_OUT TB1-3
10
3-07   16 AWG 600 V  BLK
3-08   16 AWG 600 V  BLK
BRK_RTN TB1-4
15
two 16 AWG in one solder cup
two 16 AWG in one solder cup
two 16 AWG in one solder cup
GND TB1-2
7
3-03A   22 AWG  BLK
GND TP2
6
3-03B   22 AWG  BLK
GND TP3
9
3-03C   22 AWG  BLK
GND TP4
12
3-03D   22 AWG  BLK
GND TP5
14
3-03E   22 AWG  BLK
3-03   16 AWG 600 V  BLK
3-11   16 AWG 600 V  BLK
SP1
+24V_IN TP1
1
2-A24   22 AWG  BLU
GND TP6
23
2-B24   22 AWG  WHT
TP
P3-1
J3-1
PS1+
16 AWG
P3-2
J3-2
PS1+
16 AWG
P3-3
J3-3
PS1-
16 AWG
P3-4
J3-4
P3-11
J3-11
P3-5
J3-5
LOAD1+
16 AWG
P3-6
J3-6
LOAD1+
16 AWG
P3-7
J3-7
LOAD1-
16 AWG
P3-8
J3-8
LOAD1-
16 AWG
P2-A24
J2-A24
PS1S+
24 AWG
P2-B24
J2-B24
PS1S-
24 AWG
OUT OF SERVICE. Land nothing.
TB-P
TB-G
2 X
14
2X14
PS1-
ADD-1   16 AWG 600 V BLK
J3-11 to open stud on TB-G
ADD
Frame wire for H-14. No other head
lands on J3-11, so nothing else changes.
PS1
24.0 V, limit 2 A, then 11 A in step 25
LOAD1
8.0 A constant current, local sense
PS1 remote sense
5 to 30
5 to 30
24, 25 to 28, 30
5 to 30
LOAD1S+ and LOAD1S- (J2-A25, B25) stay open.
STEP 25 CURRENT PATH, WITH THE METER POINTS
PS1 +
9.5 A
3
TB1-1
F1
10 A
Q1
brake FET
10
TB1-3
LOAD1
8.0 A
15
TB1-4
R41
10 mohm
GND x 5
probes 7, 6, 9, 12, 14
PS1 -
9.5 A
MA08: probes 4 and 16
MA07: probes 19 and 21
Force and sense are on separate probes, so no load current flows in a meter lead. Meter runs are on sheet 5.
P3 / J3 CONTACT LOAD, STEP 25
AMPS EACH
LIMIT
LOADED NEIGHBOR
1, 2   PS1+
4.75
7.5 A
yes
3   PS1-
4.75
7.5 A
yes, pin 2
11   PS1-, ADD-1
4.75
10 A
no
5, 6   LOAD1+
4.0
7.5 A
yes
7, 8   LOAD1-
4.0
7.5 A
yes
PROBE LOAD, STEP 25
AMPS EACH
LIMIT
3   +24V_IN, H187
9.5
12 A
10, 15   brake, H187
8.0
12 A
GND, five S100
1.9
3 A
GND with one open
2.4
3 A
NOTES
1. Without ADD-1 the whole 9.5 A goes through J3-3, which is good for 7.5 A.
    Do not run step 25 until ADD-1 is in.
2. P3-9 and P3-10 stay empty. H-07 straps pin 9 to PE. H-11 straps pin 10 to PS1+.
3. H187 free stock is 3, so the ground return is five S100 at SP1.
4. Cut 3-03 and 3-11 to the same length so they share the current.
5. DC wire: 16 AWG UL1015. 22 AWG from SP1 to the probes is UL1007.
6. Dot: spliced. Crossing with no dot: not connected.
    SP: soldered, sleeved splice in the head.
7. TP: twisted pair. P is the head half, J is the frame half. Dashed P pin: leave empty.
8. Wire number is connector and pin. A letter marks a second wire on that net in the head.

--- page 4 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, 120 VAC, GATE, EARTH AND HEAD ID
DWG NO.
H-14-4
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
4 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
120 VAC BUNDLE. KEEP THESE WIRES TOGETHER AND APART FROM THE OTHERS. 600 V WIRE.
K1_COM TB2-1
27
3-13A   22 AWG 600 V  BLK + ORG SLV
K2_COM TB2-3
32
3-13B   22 AWG 600 V  BLK + ORG SLV
SP2
3-13   18 AWG 600 V  BLK + ORG SLV
K1_NO TB2-2
30
3-17   22 AWG 600 V  BLK + ORG SLV
K2_NO TB2-4
36
3-19   22 AWG 600 V  BLK + ORG SLV
3-15   18 AWG 600 V  WHT
3-18   18 AWG 600 V  WHT
3-20   18 AWG 600 V  WHT
SP3
AC1_N, neutral. No board probe.
P3-13
J3-13
AC1_L
16 AWG
P3-17
J3-17
MB01_HI
22 AWG
P3-19
J3-19
MB02_HI
22 AWG
P3-15
J3-15
AC1_N
16 AWG
P3-18
J3-18
MB01_LO
22 AWG
P3-20
J3-20
MB02_LO
22 AWG
P3-24
J3-24
PE
16 AWG
P1-A25
J1-A25
INTLK_A
24 AWG
P1-B25
J1-B25
INTLK_B
24 AWG
P1-A22
J1-A22
ID0
24 AWG
P1-B22
J1-B22
ID1
24 AWG
P1-A23
J1-A23
ID2
24 AWG
P1-B23
J1-B23
ID3
24 AWG
P1-A24
J1-A24
ID4
24 AWG
P1-B24
J1-B24
ID_COM
24 AWG
CR-INT
contact, closes on INTLK
AC1 line, F2 1 A
DMM mux B, HI
MB01_HI, MB02_HI
AC1 neutral
DMM mux B, LO
MB01_LO, MB02_LO
21, 22
21, MB01
22, MB02 (was MA12)
21, 22
3-24   16 AWG 600 V  GRN/YEL
STUD E1
3-24A   16 AWG 600 V  GRN/YEL
STEEL GATE FRAME
TB-PE, frame earth
1-A25   22 AWG  YEL
1-B25   22 AWG  YEL
SW1, GATE SWITCH
N.O., closes with the gate shut
+24 V AUX
CR-INT coil, 24 V AUX RTN
1, 21, 22
1-B22   26 AWG  VIO
1-A23   26 AWG  VIO
1-B23   26 AWG  VIO
1-B24   26 AWG  VIO
SP4
ID0 = 0, open
ID1 = 1
ID2 = 1
ID3 = 1
ID4 = 0, open
ID_COM
Head ID, DIO card
01110 = 14
1
NOTES
1. Step 22 moves from MA12 to MB02. Mux A is good for 30 VAC and K2_NO is at 120 VAC. P2-A12 and P2-B12 stay empty.
2. 120 VAC line and switched line: black 600 V wire, orange sleeve at both ends. Neutral: white 600 V wire.
3. P3 takes 16 to 20 AWG. 3-17 and 3-19 are 22 AWG, so fit a reducer at P3-17 and P3-19.
4. AC1_N meets only MB01_LO and MB02_LO. It has no probe on the board.
5. AC1 stays off until SW1 closes. No jumper across INTLK in this head.
6. The gate frame is steel. Leave slack in 3-24A so the gate can open.
7. P3-12, 14, 16 and 23 have no contact.
8. Red lines are 120 VAC wires. Red is not the wire color.
9. Dot: spliced. Crossing with no dot: not connected. SP: soldered, sleeved splice in the head.
10. TP: twisted pair. P is the head half, J is the frame half. Dashed P pin: leave empty.

--- page 5 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, DMM MUX A
DWG NO.
H-14-5
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
5 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
2-A01   22 AWG  BLU
2-B01   22 AWG  WHT
+5V TP48
25
2-A02   22 AWG  BLU
2-B02   22 AWG  WHT
SP8, +3V3, TO PROBE 40 ON SHEET 7
2-A03   22 AWG  BLU
2-B03   22 AWG  WHT
-5V TP36
51
2-A04   26 AWG  BLU
2-B04   26 AWG  WHT
VREF_2V5 TP39
58
2-A05   22 AWG  BLU
AGND TP38
56
2-B05   22 AWG  WHT
SP10, LC_EXC+, TO PROBE 50 ON SHEET 8
2-A06   22 AWG  BLU
SP11, LC_EXC-, TO PROBE 45 ON SHEET 8
2-B06   22 AWG  WHT
BRK_RTN TP31
19
2-A07   22 AWG  BLU
GND TP32
21
2-B07   22 AWG  WHT
2-A08   22 AWG  BLU
BRK_OUT TP30
16
2-B08   22 AWG  WHT
AIN1_F TP33
44
2-A09   26 AWG  ORG
2-B09   26 AWG  WHT
AIN2_F TP34
46
2-A10   26 AWG  BLU
2-B10   26 AWG  WHT
LC_AMP TP35
48
2-A11   26 AWG  ORG
2-B11   26 AWG  WHT
K3_COM TP18
38
2-A13   22 AWG  BLU
K3_NO TP19
43
2-B13   22 AWG  WHT
SP12, ISO_GND, TO PROBE 64 ON SHEET 8
2-A14   22 AWG  BLU
2-B14   22 AWG  WHT
BRK_FB D9-K
24
2-A15   22 AWG  BLU
2-B15   22 AWG  WHT
+24V_F TP7
4
2-A01A  22 BLU
GND TP14
41
2-B01A  22 GRY
AGND TP37
54
2-B04A  22 GRY
SP5
SP6
SP7
TP
2, 6, 30
DMM mux A, MA01
TP
7
DMM mux A, MA02
TP
8
DMM mux A, MA03
TP
9
DMM mux A, MA04
TP
10
DMM mux A, MA05
TP
11
DMM mux A, MA06
TP
27
DMM mux A, MA07
TP
24, 26
DMM mux A, MA08
TP
18
DMM mux A, MA09
TP
19
DMM mux A, MA10
TP
20
DMM mux A, MA11
TP
3, 23
DMM mux A, MA13
TP
4
DMM mux A, MA14
TP
28
DMM mux A, MA15
P2-A1
J2-A1
MA01_HI
24 AWG
P2-B1
J2-B1
MA01_LO
24 AWG
P2-A2
J2-A2
MA02_HI
24 AWG
P2-B2
J2-B2
MA02_LO
24 AWG
P2-A3
J2-A3
MA03_HI
24 AWG
P2-B3
J2-B3
MA03_LO
24 AWG
P2-A4
J2-A4
MA04_HI
24 AWG
P2-B4
J2-B4
MA04_LO
24 AWG
P2-A5
J2-A5
MA05_HI
24 AWG
P2-B5
J2-B5
MA05_LO
24 AWG
P2-A6
J2-A6
MA06_HI
24 AWG
P2-B6
J2-B6
MA06_LO
24 AWG
P2-A7
J2-A7
MA07_HI
24 AWG
P2-B7
J2-B7
MA07_LO
24 AWG
P2-A8
J2-A8
MA08_HI
24 AWG
P2-B8
J2-B8
MA08_LO
24 AWG
P2-A9
J2-A9
MA09_HI
24 AWG
P2-B9
J2-B9
MA09_LO
24 AWG
P2-A10
J2-A10
MA10_HI
24 AWG
P2-B10
J2-B10
MA10_LO
24 AWG
P2-A11
J2-A11
MA11_HI
24 AWG
P2-B11
J2-B11
MA11_LO
24 AWG
P2-A13
J2-A13
MA13_HI
24 AWG
P2-B13
J2-B13
MA13_LO
24 AWG
P2-A14
J2-A14
MA14_HI
24 AWG
P2-B14
J2-B14
MA14_LO
24 AWG
P2-A15
J2-A15
MA15_HI
24 AWG
P2-B15
J2-B15
MA15_LO
24 AWG
NOTES
1. P2-A12, B12, A16 and B16 stay empty. MA12 moved to MB02 (sheet 4). MA16 is not in the plan.
2. MA07 is Kelvin at R41. MA08 is Kelvin across Q1 and its copper. Neither shares a probe with the 8 A path.
3. BRK_FB uses the D9 lead (probe 24). TP15 is too close to the 120 VAC probes.
4. MA14 sees ISO_GND with UR1 open. UR1 must stay open for step 4 (sheet 8).
5. Pairs to S100 probes are 22 AWG, the only size that receptacle takes. Pairs with an S075 end are 26 AWG.
6. White here is half of a twisted pair, not neutral. Every twisted pair on the rack has a white wire.
7. Dot: spliced. Crossing with no dot: not connected. SP: soldered, sleeved splice in the head.
8. TP: twisted pair. P is the head half, J is the frame half. Dashed P pin: leave empty.

--- page 6 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, DIO CARD
DWG NO.
H-14-6
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
6 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
DI1 TP12
2
1-A01   22 AWG  BLU
DI2 TP13
5
1-A02   22 AWG  YEL
DI3 TB3-3
8
1-A03   22 AWG  VIO
DI4 TB3-4
11
1-A04   22 AWG  BLU
DI5 TB3-5
13
1-A05   22 AWG  YEL
DI6 TB3-6
17
1-A06   22 AWG  VIO
DI7 TB3-7
18
1-A07   22 AWG  BLU
DI8 TB3-8
20
1-A08   22 AWG  YEL
K1_DRV K1-1
26
1-A09   22 AWG  VIO
K2_DRV K2-1
34
1-A10   22 AWG  BLU
K3_DRV K3-1
29
1-A11   22 AWG  YEL
LED1 TP27
39
1-A12   22 AWG  VIO
DI_COM TB3-9
22
1-A13   22 AWG  GRY
LED2 TP24
53
1-B01   26 AWG  BLU
LED3 D5-A
63
1-B02   22 AWG  YEL
WDO TP25
55
1-B03   26 AWG  VIO
SP9, GND, TO PROBE 62 ON SHEET 7
1-B13   26 AWG  GRY
P1-A1
J1-A1
DIO01
24 AWG
P1-A2
J1-A2
DIO02
24 AWG
P1-A3
J1-A3
DIO03
24 AWG
P1-A4
J1-A4
DIO04
24 AWG
P1-A5
J1-A5
DIO05
24 AWG
P1-A6
J1-A6
DIO06
24 AWG
P1-A7
J1-A7
DIO07
24 AWG
P1-A8
J1-A8
DIO08
24 AWG
P1-A9
J1-A9
DIO09
24 AWG
P1-A10
J1-A10
DIO10
24 AWG
P1-A11
J1-A11
DIO11
24 AWG
P1-A12
J1-A12
DIO12
24 AWG
P1-A13
J1-A13
DIO_COM
24 AWG
P1-B1
J1-B1
DIO13
24 AWG
P1-B2
J1-B2
DIO14
24 AWG
P1-B3
J1-B3
DIO15
24 AWG
P1-B4
J1-B4
DIO16
24 AWG
P1-B13
J1-B13
DIO_COM
24 AWG
BRK_GATE: NO ACCESS, not wired. See H-14-1.
DIO card
drives DI1 to DI8 at 24 V, 8 mA each
DIO card
reads K1, K2, K3 drive, 12 V when off
DIO card
DIO card common
DIO card
reads 3.3 V logic
DIO card, not used
DIO card common
15
15
15
15
15
15
15
15
21
22
23
16
15
16
16
17
24, dropped
16, 17, 21 to 23
NOTES
1. DIO_COM floats in the rack. The two DIO_COM pins are one common at the card: A13 goes to DI_COM,
    B13 goes to board GND so the LED, watchdog and relay drive readings have a reference.
2. Probes 26, 34, 29 and 63 are needles on coated leads.
3. DIO17 to DIO24 (J1-B5 to B12) are not used. Leave P1-B5 to B12 empty.
4. Single wires to S100 probes are 22 AWG UL1007. To S075 probes and SP9, 26 AWG UL1061.
5. SP: soldered, sleeved splice in the head. Dashed P pin: leave empty.

--- page 7 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, DEBUG, CONSOLE, COUNTER AND BOOT RELAY
DWG NO.
H-14-7
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
7 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
SWDIO J7-2
59
1-A14   26 AWG  BLU
SWCLK J7-4
60
1-B14   26 AWG  YEL
NRST J7-10
61
1-A15   26 AWG  VIO
1-A16   26 AWG  BRN
1-B15   26 AWG  GRY
RXD TP21
49
1-A17   26 AWG  BLU
TXD TP20
47
1-B17   26 AWG  YEL
1-A18   26 AWG  GRY
CLKO TP22
52
1-A19   RG-178 CENTER
1-B19   RG-178 SHIELD
2-B22   26 AWG  BRN
BOOT0 TP29
57
2-A23   22 AWG  YEL
+3V3 TP9
40
2-A03A  22 BLU
GND TP16
62
1-B15A  22 GRY
SP8
SP9
FROM 1-B13, DIO_COM, SHEET 6
FROM 2-A03, MA03_HI, SHEET 5
P1-A14
J1-A14
SWDIO
24 AWG
P1-B14
J1-B14
SWCLK
24 AWG
P1-A15
J1-A15
SWD_NRST
24 AWG
P1-A16
J1-A16
SWD_VREF
24 AWG
P1-B15
J1-B15
SWD_GND
24 AWG
P1-A17
J1-A17
UART_TX
24 AWG
P1-B17
J1-B17
UART_RX
24 AWG
P1-A18
J1-A18
UART_GND
24 AWG
P1-A19
J1-A19
CTR1
RG-178
P1-B19
J1-B19
CTR1_RTN
RG-178
P2-B22
J2-B22
UR2_COM
24 AWG
P2-A23
J2-A23
UR2_NO
24 AWG
shield pigtail, short
dashed: the shield itself, over the full run
Debug probe
SWDIO, SWCLK, NRST, VREF, GND
Console adapter
115200, 3.3 V
Counter, CTR1
set to 1 Mohm
User relay 2, N.O.
close in step 12 only
12
13
14, CLKO not XTAL2
12
output from adapter
input to adapter
NOTES
1. CTR1 is on CLKO (TP22), not XTAL2. CLKO is the buffered 8 MHz. A probe and coax on the crystal pin would pull or stop it.
2. TX and RX cross here: adapter TX (A17) to board RXD, board TXD to adapter RX (B17).
3. Debug, console and DIO commons float in the rack. They meet board GND at SP9.
4. UR2 closes +3V3 onto BOOT0 for step 12. UR2_NC (J2-B23) is not used.
5. J7 is bare pads on the bottom side. No connector is fitted.
6. Solder the RG-178 center to the probe 52 receptacle. At P1 use the same termination as the frame half.
7. P1-B16 and P1-B18 are spares. Leave empty.
8. Dot: spliced. Crossing with no dot: not connected. SP: soldered, sleeved splice in the head.
9. TP: twisted pair. P is the head half, J is the frame half. Dashed P pin: leave empty.

--- page 8 of 8 ---
ESPADA CONTROLS REPAIR LLC
SAN ANTONIO, TX
H-14 TEST HEAD, FRAME F-2
TITLE
SCHEMATIC, ANALOG, LOAD CELL AND RS-485
DWG NO.
H-14-8
REV
A
DATE
4-16-26
DRAWN BY
J. WALKER
CHECKED
SCALE
NONE
SHEET
8 OF 8
NET / BOARD TARGET / PROBE
HEAD WIRE
HEAD P
FRAME J
FRAME SIGNAL, WIRE
RESOURCE
PLAN STEP
AI1+ TB4-1
28
1-A20   22 AWG  BLU
AI1- TB4-2
31
1-B20   22 AWG  WHT
AI2+ TB4-3
33
1-A21   22 AWG  BLU
AI2- TB4-4
35
1-B21   22 AWG  WHT
LC_SIG+ TP40
37
2-A17   22 AWG  RED
LC_SIG- TP41
42
2-B17   22 AWG  BLK
2-A18   22 AWG  BLU
2-B18   22 AWG  WHT
RS485_A J5-1
66
2-A20   22 AWG  BLU
RS485_B J5-2
65
2-B20   22 AWG  WHT
2-B21   26 AWG  BRN
LC_EXC+ TP43
50
2-A18A  22 BLU
LC_EXC- TP42
45
2-B18A  22 GRY
SP10
SP11
FROM 2-A06, MA06_HI, SHEET 5
FROM 2-B06, MA06_LO, SHEET 5
ISO_GND J5-3
64
2-A14A  22 BLU
SP12
FROM 2-A14, MA14_HI, SHEET 5
TP
TP
TP
TP
TP
2-A19   22 AWG  DRAIN
shield cut back and sleeved here
2-B19   26 AWG  GRY   P2-B19 to P2-A21
P1-A20
J1-A20
AO1+
24 AWG
P1-B20
J1-B20
AO1-
24 AWG
P1-A21
J1-A21
AO2+
24 AWG
P1-B21
J1-B21
AO2-
24 AWG
P2-A17
J2-A17
SIM_SIG+
24 AWG
P2-B17
J2-B17
SIM_SIG-
24 AWG
P2-A19
J2-A19
SIM_SHLD
24 AWG
P2-A18
J2-A18
SIM_EXC+
24 AWG
P2-B18
J2-B18
SIM_EXC-
24 AWG
P2-A20
J2-A20
485_A
24 AWG
P2-B20
J2-B20
485_B
24 AWG
P2-B19
J2-B19
485_REF
24 AWG
P2-A21
J2-A21
UR1_COM
24 AWG
P2-B21
J2-B21
UR1_NO
24 AWG
Analog out, AO1
Analog out, AO2
Load cell sim
shield on rack chassis at the simulator
FR3
RS-485 adapter, A and B
RS-485 adapter, REF
TB-G
User relay 1, N.O.
close in step 29 only
18
19
20
29
29, add UR1
NOTES
1. 485_REF is tied to TB-G in the frame (Rev F, for H-12). Wired straight to ISO_GND it would short the isolation that step 4 measures.
    UR1 keeps the two apart. Open for step 4. Closed for step 29 only. The frame is not changed and H-12 is not affected.
2. UR1 contacts are free in the frame. H-09 uses them inside its own head. UR1_NC (J2-A22) is not used.
3. Land the SIM_SIG shield drain at P2-A19 only. Do not tie it to LC_SHLD on the board.
4. SIM_SIG is BLK/RED because it is the only shielded pair on the rack. These two are signals. Tag them at both ends.
5. RS-485 A, B and ISO_GND use the bare J5 leads.
6. MA06 reads excitation at SP10 and SP11.
7. Dot: spliced. Crossing with no dot: not connected. SP: soldered, sleeved splice in the head.
8. TP: twisted pair. P is the head half, J is the frame half. Dashed P pin: leave empty.
```

## H-14\_plate\_RevA.dxf

[Open the file](output/H-14_plate_RevA.dxf) · CAD drawing (DXF), 36 KB

```
Drawing with 145 objects on the layers 0, Defpoints, DRILL_H187, DRILL_S100, DRILL_S075, DRILL_S050, PLATE, TOOLING, BOARD_OUTLINE, TEXT
Text in the drawing:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
PIN A, DATUM 0,0
PIN B
PIN K
H-14 TEST HEAD, PLATE DRILLING, REV A, 4-16-26, H-14-1
SEEN FROM THE UUT SIDE. INCHES, FULL SIZE. OPERATOR SIDE AT THE BOTTOM.
DATUM 0,0 IS THE CENTER OF PIN A. PLATE LOWER LEFT CORNER IS X -8.000, Y -1.900.
DRILL_H187: 3 HOLES .1300   DRILL_S100: 51 HOLES .0670   DRILL_S075: 10 HOLES .0550   DRILL_S050: 2 HOLES .0390   TOTAL 66
OPERATOR SIDE
```

## H-14\_probe\_and\_wire\_lists\_RevA.xlsx

[Open the file](output/H-14_probe_and_wire_lists_RevA.xlsx) · Excel workbook, 18 KB

**Sheet: Probe list**

| H-14 probe list, Rev A, 4-16-26 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RPC-40 I/O board 4100-217 Rev D. Inches from the center of tooling pin A, seen from the UUT side. Same numbers as H-14-1, H-14-2 and the plate DXF. |   |   |   |   |   |   |   |   |
| Probe | Net | Board target | X | Y | Series | Tip | Part number | Remarks |
| 1 | +24V\_IN | TP1 | -0.35 | 0.3 | S100 | 9 point crown | S100-K | PS1 remote sense +. No load current. |
| 2 | DI1 | TP12 | -3.3 | 0.55 | S100 | 9 point crown | S100-K | TB3-1 is over a boss. |
| 3 | +24V\_IN | TB1-1 | -0.1 | 0.65 | H187 | Cup | H187-C | Force, 9.5 A. |
| 4 | +24V\_F | TP7 | -1 | 0.7 | S100 | 9 point crown | S100-K | Meter only. |
| 5 | DI2 | TP13 | -3.3 | 0.75 | S100 | 9 point crown | S100-K | TB3-2 is over a boss. |
| 6 | GND | TP2 | -0.37 | 0.8 | S100 | 9 point crown | S100-K | Force. Shares the 9.5 A return. |
| 7 | GND | TB1-2 | -0.1 | 0.85 | S100 | Cup | S100-C | Force. Five S100 share the 9.5 A return (3 A each). H187 free stock is used up. |
| 8 | DI3 | TB3-3 | -3.9 | 0.95 | S100 | Cup | S100-C |   |
| 9 | GND | TP3 | -0.37 | 0.95 | S100 | 9 point crown | S100-K | Force. Shares the 9.5 A return. |
| 10 | BRK\_OUT | TB1-3 | -0.1 | 1.05 | H187 | Cup | H187-C | Force, 8.0 A. |
| 11 | DI4 | TB3-4 | -3.9 | 1.1 | S100 | Cup | S100-C |   |
| 12 | GND | TP4 | -0.37 | 1.1 | S100 | 9 point crown | S100-K | Force. Shares the 9.5 A return. |
| 13 | DI5 | TB3-5 | -3.9 | 1.25 | S100 | Cup | S100-C |   |
| 14 | GND | TP5 | -0.37 | 1.25 | S100 | 9 point crown | S100-K | Force. Shares the 9.5 A return. |
| 15 | BRK\_RTN | TB1-4 | -0.1 | 1.25 | H187 | Cup | H187-C | Force, 8.0 A. |
| 16 | BRK\_OUT | TP30 | -0.75 | 1.35 | S100 | 9 point crown | S100-K | Meter only, separate from the force probe at TB1-3. |
| 17 | DI6 | TB3-6 | -3.9 | 1.4 | S100 | Cup | S100-C |   |
| 18 | DI7 | TB3-7 | -3.9 | 1.55 | S100 | Cup | S100-C |   |
| 19 | BRK\_RTN | TP31 | -1.11 | 1.58 | S100 | 9 point crown | S100-K | Kelvin sense at R41. Meter only. |
| 20 | DI8 | TB3-8 | -3.9 | 1.7 | S100 | Cup | S100-C |   |
| 21 | GND | TP32 | -1.11 | 1.82 | S100 | 9 point crown | S100-K | Kelvin sense at R41. MA07\_LO only. |
| 22 | DI\_COM | TB3-9 | -3.9 | 1.85 | S100 | Cup | S100-C |   |
| 23 | GND | TP6 | -0.7 | 1.9 | S100 | 9 point crown | S100-K | PS1 remote sense -. No load current. |
| 24 | BRK\_FB | D9-K | -1.65 | 1.95 | S100 | Needle, steel | S100-N | Soldered lead under acrylic. TP15 is .242 and .225 from 120 VAC probes (.250 minimum). |
| 25 | +5V | TP48 | -2.6 | 2.2 | S100 | 9 point crown | S100-K | TP8 is under coating. TP46 is on the component side. |
| 26 | K1\_DRV | K1-1 | -1.45 | 2.2 | S100 | Needle, steel | S100-N | Soldered lead under acrylic. No bare target on this net. |
| 27 | K1\_COM | TB2-1 | -0.1 | 2.35 | S100 | Cup | S100-C | 120 VAC. |
| 28 | AI1+ | TB4-1 | -3.9 | 2.5 | S100 | Cup | S100-C |   |
| 29 | K3\_DRV | K3-1 | -2.55 | 2.55 | S100 | Needle, steel | S100-N | Soldered lead under acrylic. No bare target on this net. |
| 30 | K1\_NO | TB2-2 | -0.1 | 2.55 | S100 | Cup | S100-C | 120 VAC. |
| 31 | AI1- | TB4-2 | -3.9 | 2.65 | S100 | Cup | S100-C |   |
| 32 | K2\_COM | TB2-3 | -0.1 | 2.75 | S100 | Cup | S100-C | 120 VAC. |
| 33 | AI2+ | TB4-3 | -3.9 | 2.8 | S100 | Cup | S100-C |   |
| 34 | K2\_DRV | K2-1 | -1.45 | 2.85 | S100 | Needle, steel | S100-N | Soldered lead under acrylic. No bare target on this net. |
| 35 | AI2- | TB4-4 | -3.9 | 2.95 | S100 | Cup | S100-C |   |
| 36 | K2\_NO | TB2-4 | -0.1 | 2.95 | S100 | Cup | S100-C | 120 VAC. |
| 37 | LC\_SIG+ | TP40 | -3.45 | 3.8 | S100 | 9 point crown | S100-K | TB4-6 is over the stiffener. |
| 38 | K3\_COM | TP18 | -0.35 | 3.8 | S100 | 9 point crown | S100-K | TB2-5 is .200 from a 120 VAC probe. |
| 39 | LED1 | TP27 | -2.6 | 3.85 | S100 | 9 point crown | S100-K | Used in place of TP23 to save an S075. |
| 40 | +3V3 | TP9 | -1.35 | 3.9 | S100 | 9 point crown | S100-K |   |
| 41 | GND | TP14 | -0.95 | 3.9 | S100 | 9 point crown | S100-K | Meter ground. |
| 42 | LC\_SIG- | TP41 | -3.45 | 3.92 | S100 | 9 point crown | S100-K | TB4-7 is over the stiffener. |
| 43 | K3\_NO | TP19 | -0.35 | 3.95 | S100 | 9 point crown | S100-K | Pair with TP18. |
| 44 | AIN1\_F | TP33 | -3.1 | 4.05 | S075 | 4 point crown | S075-K | Pads on .080 centers, too close for S100. |
| 45 | LC\_EXC- | TP42 | -3.45 | 4.1 | S100 | 9 point crown | S100-K | TB4-8 is over the stiffener. |
| 46 | AIN2\_F | TP34 | -3.1 | 4.13 | S075 | 4 point crown | S075-K | Pads on .080 centers, too close for S100. |
| 47 | TXD | TP20 | -2.15 | 4.15 | S075 | 4 point crown | S075-K | Pads on .080 centers. |
| 48 | LC\_AMP | TP35 | -3.1 | 4.21 | S075 | 4 point crown | S075-K | Pads on .080 centers, too close for S100. |
| 49 | RXD | TP21 | -2.15 | 4.23 | S075 | 4 point crown | S075-K | Pads on .080 centers. |
| 50 | LC\_EXC+ | TP43 | -3.45 | 4.25 | S100 | 9 point crown | S100-K |   |
| 51 | -5V | TP36 | -3.1 | 4.29 | S075 | 4 point crown | S075-K | Pads on .080 centers, too close for S100. |
| 52 | CLKO | TP22 | -2.15 | 4.31 | S075 | 4 point crown | S075-K | Replaces XTAL2 in step 14. |
| 53 | LED2 | TP24 | -2.15 | 4.47 | S075 | 4 point crown | S075-K | Pads on .080 centers. |
| 54 | AGND | TP37 | -3.35 | 4.55 | S100 | 9 point crown | S100-K | Analog meter common. |
| 55 | WDO | TP25 | -2.15 | 4.55 | S075 | 4 point crown | S075-K | TP28 is over the stiffener. TP45 is on the component side. |
| 56 | AGND | TP38 | -3.35 | 4.8 | S100 | 9 point crown | S100-K | Analog meter common for VREF\_2V5. |
| 57 | BOOT0 | TP29 | -2.4 | 4.9 | S100 | 9 point crown | S100-K | Used in place of TP26 to save an S075. |

… (9 more rows in the original file)

**Sheet: Wire list**

| H-14 wire list, Rev A, 4-16-26 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Wire number is connector and pin. A letter marks a second wire on the same net inside the head. SP1 to SP12 are soldered, sleeved splices in the head. |   |   |   |   |   |   |   |   |   |   |
| Wire | From | To | Net or signal | Gauge | Color | Pair or shield | Frame signal | Resource | Drawing sheet | Remarks |
| 1-A01 | P1-A1 | Probe 2 (TP12) | DI1 | 22 AWG UL1007 | BLU |   | DIO01 | DIO card | H-14-6 |   |
| 1-A02 | P1-A2 | Probe 5 (TP13) | DI2 | 22 AWG UL1007 | YEL |   | DIO02 | DIO card | H-14-6 |   |
| 1-A03 | P1-A3 | Probe 8 (TB3-3) | DI3 | 22 AWG UL1007 | VIO |   | DIO03 | DIO card | H-14-6 |   |
| 1-A04 | P1-A4 | Probe 11 (TB3-4) | DI4 | 22 AWG UL1007 | BLU |   | DIO04 | DIO card | H-14-6 |   |
| 1-A05 | P1-A5 | Probe 13 (TB3-5) | DI5 | 22 AWG UL1007 | YEL |   | DIO05 | DIO card | H-14-6 |   |
| 1-A06 | P1-A6 | Probe 17 (TB3-6) | DI6 | 22 AWG UL1007 | VIO |   | DIO06 | DIO card | H-14-6 |   |
| 1-A07 | P1-A7 | Probe 18 (TB3-7) | DI7 | 22 AWG UL1007 | BLU |   | DIO07 | DIO card | H-14-6 |   |
| 1-A08 | P1-A8 | Probe 20 (TB3-8) | DI8 | 22 AWG UL1007 | YEL |   | DIO08 | DIO card | H-14-6 |   |
| 1-A09 | P1-A9 | Probe 26 (K1-1) | K1\_DRV | 22 AWG UL1007 | VIO |   | DIO09 | DIO card | H-14-6 |   |
| 1-A10 | P1-A10 | Probe 34 (K2-1) | K2\_DRV | 22 AWG UL1007 | BLU |   | DIO10 | DIO card | H-14-6 |   |
| 1-A11 | P1-A11 | Probe 29 (K3-1) | K3\_DRV | 22 AWG UL1007 | YEL |   | DIO11 | DIO card | H-14-6 |   |
| 1-A12 | P1-A12 | Probe 39 (TP27) | LED1 | 22 AWG UL1007 | VIO |   | DIO12 | DIO card | H-14-6 |   |
| 1-A13 | P1-A13 | Probe 22 (TB3-9) | DI\_COM | 22 AWG UL1007 | GRY |   | DIO\_COM | DIO card | H-14-6 |   |
| 1-A14 | P1-A14 | Probe 59 (J7-2) | SWDIO | 26 AWG UL1061 | BLU |   | SWDIO | Debug probe | H-14-7 |   |
| 1-A15 | P1-A15 | Probe 61 (J7-10) | NRST | 26 AWG UL1061 | VIO |   | SWD\_NRST | Debug probe | H-14-7 |   |
| 1-A16 | P1-A16 | SP8 | +3V3 | 26 AWG UL1061 | BRN |   | SWD\_VREF | Debug probe | H-14-7 |   |
| 1-A17 | P1-A17 | Probe 49 (TP21) | RXD | 26 AWG UL1061 | BLU |   | UART\_TX | Console adapter | H-14-7 | Adapter TX to board RXD |
| 1-A18 | P1-A18 | SP9 | GND | 26 AWG UL1061 | GRY |   | UART\_GND | Console adapter | H-14-7 |   |
| 1-A19 | P1-A19 | Probe 52 (TP22) | CLKO | RG-178 | Coax center | Coax, shield is 1-B19 | CTR1 | Counter | H-14-7 | Terminate at P1 as on the frame half |
| 1-A20 | P1-A20 | Probe 28 (TB4-1) | AI1+ | 22 AWG twisted pair | BLU | Twisted with 1-B20 | AO1+ | Analog out | H-14-8 |   |
| 1-A21 | P1-A21 | Probe 33 (TB4-3) | AI2+ | 22 AWG twisted pair | BLU | Twisted with 1-B21 | AO2+ | Analog out | H-14-8 |   |
| 1-A23 | P1-A23 | SP4 | ID2 | 26 AWG UL1061 | VIO |   | ID2 | Head ID | H-14-4 | Strapped, reads 1 |
| 1-A25 | P1-A25 | SW1-1 | INTLK\_A | 22 AWG UL1007 | YEL |   | INTLK\_A | AC1 interlock | H-14-4 |   |
| 1-B01 | P1-B1 | Probe 53 (TP24) | LED2 | 26 AWG UL1061 | BLU |   | DIO13 | DIO card | H-14-6 |   |
| 1-B02 | P1-B2 | Probe 63 (D5-A) | LED3 | 22 AWG UL1007 | YEL |   | DIO14 | DIO card | H-14-6 |   |
| 1-B03 | P1-B3 | Probe 55 (TP25) | WDO | 26 AWG UL1061 | VIO |   | DIO15 | DIO card | H-14-6 |   |
| 1-B13 | P1-B13 | SP9 | GND | 26 AWG UL1061 | GRY |   | DIO\_COM | DIO card | H-14-6 |   |
| 1-B14 | P1-B14 | Probe 60 (J7-4) | SWCLK | 26 AWG UL1061 | YEL |   | SWCLK | Debug probe | H-14-7 |   |
| 1-B15 | P1-B15 | SP9 | GND | 26 AWG UL1061 | GRY |   | SWD\_GND | Debug probe | H-14-7 |   |
| 1-B15A | SP9 | Probe 62 (TP16) | GND | 22 AWG UL1007 | GRY |   | SWD\_GND, UART\_GND, CTR1\_RTN, DIO\_COM | Debug probe, console, counter, DIO card | H-14-7 | Probe tail |
| 1-B17 | P1-B17 | Probe 47 (TP20) | TXD | 26 AWG UL1061 | YEL |   | UART\_RX | Console adapter | H-14-7 | Board TXD to adapter RX |
| 1-B19 | P1-B19 | SP9 | GND | RG-178 | Coax shield | Coax, center is 1-A19 | CTR1\_RTN | Counter | H-14-7 | Short pigtail from shield to SP9 |
| 1-B20 | P1-B20 | Probe 31 (TB4-2) | AI1- | 22 AWG twisted pair | WHT | Twisted with 1-A20 | AO1- | Analog out | H-14-8 |   |
| 1-B21 | P1-B21 | Probe 35 (TB4-4) | AI2- | 22 AWG twisted pair | WHT | Twisted with 1-A21 | AO2- | Analog out | H-14-8 |   |
| 1-B22 | P1-B22 | SP4 | ID1 | 26 AWG UL1061 | VIO |   | ID1 | Head ID | H-14-4 | Strapped, reads 1 |
| 1-B23 | P1-B23 | SP4 | ID3 | 26 AWG UL1061 | VIO |   | ID3 | Head ID | H-14-4 | Strapped, reads 1 |
| 1-B24 | P1-B24 | SP4 | ID\_COM | 26 AWG UL1061 | VIO |   | ID\_COM | Head ID | H-14-4 |   |
| 1-B25 | P1-B25 | SW1-2 | INTLK\_B | 22 AWG UL1007 | YEL |   | INTLK\_B | AC1 interlock | H-14-4 |   |
| 2-A01 | P2-A1 | SP5 | +24V\_F | 22 AWG twisted pair | BLU | Twisted with 2-B01 | MA01\_HI | DMM mux A | H-14-5 |   |
| 2-A01A | SP5 | Probe 4 (TP7) | +24V\_F | 22 AWG UL1007 | BLU |   | MA01\_HI, MA08\_HI | DMM mux A | H-14-5 | Probe tail |
| 2-A02 | P2-A2 | Probe 25 (TP48) | +5V | 22 AWG twisted pair | BLU | Twisted with 2-B02 | MA02\_HI | DMM mux A | H-14-5 |   |
| 2-A03 | P2-A3 | SP8 | +3V3 | 22 AWG twisted pair | BLU | Twisted with 2-B03 | MA03\_HI | DMM mux A | H-14-5 |   |
| 2-A03A | SP8 | Probe 40 (TP9) | +3V3 | 22 AWG UL1007 | BLU |   | MA03\_HI, SWD\_VREF, UR2\_COM | DMM mux A, debug probe, user relay 2 | H-14-7 | Probe tail |
| 2-A04 | P2-A4 | Probe 51 (TP36) | -5V | 26 AWG twisted pair | BLU | Twisted with 2-B04 | MA04\_HI | DMM mux A | H-14-5 |   |
| 2-A05 | P2-A5 | Probe 58 (TP39) | VREF\_2V5 | 22 AWG twisted pair | BLU | Twisted with 2-B05 | MA05\_HI | DMM mux A | H-14-5 |   |
| 2-A06 | P2-A6 | SP10 | LC\_EXC+ | 22 AWG twisted pair | BLU | Twisted with 2-B06 | MA06\_HI | DMM mux A | H-14-5 |   |
| 2-A07 | P2-A7 | Probe 19 (TP31) | BRK\_RTN | 22 AWG twisted pair | BLU | Twisted with 2-B07 | MA07\_HI | DMM mux A | H-14-5 |   |
| 2-A08 | P2-A8 | SP5 | +24V\_F | 22 AWG twisted pair | BLU | Twisted with 2-B08 | MA08\_HI | DMM mux A | H-14-5 |   |
| 2-A09 | P2-A9 | Probe 44 (TP33) | AIN1\_F | 26 AWG twisted pair | ORG | Twisted with 2-B09 | MA09\_HI | DMM mux A | H-14-5 |   |
| 2-A10 | P2-A10 | Probe 46 (TP34) | AIN2\_F | 26 AWG twisted pair | BLU | Twisted with 2-B10 | MA10\_HI | DMM mux A | H-14-5 |   |
| 2-A11 | P2-A11 | Probe 48 (TP35) | LC\_AMP | 26 AWG twisted pair | ORG | Twisted with 2-B11 | MA11\_HI | DMM mux A | H-14-5 |   |
| 2-A13 | P2-A13 | Probe 38 (TP18) | K3\_COM | 22 AWG twisted pair | BLU | Twisted with 2-B13 | MA13\_HI | DMM mux A | H-14-5 |   |
| 2-A14 | P2-A14 | SP12 | ISO\_GND | 22 AWG twisted pair | BLU | Twisted with 2-B14 | MA14\_HI | DMM mux A | H-14-5 |   |
| 2-A14A | SP12 | Probe 64 (J5-3) | ISO\_GND | 22 AWG UL1007 | BLU |   | UR1\_NO, MA14\_HI | User relay 1, DMM mux A | H-14-8 | Probe tail |
| 2-A15 | P2-A15 | Probe 24 (D9-K) | BRK\_FB | 22 AWG twisted pair | BLU | Twisted with 2-B15 | MA15\_HI | DMM mux A | H-14-5 |   |
| 2-A17 | P2-A17 | Probe 37 (TP40) | LC\_SIG+ | 22 AWG shielded pair | RED | Shielded, twisted with 2-B17 | SIM\_SIG+ | Load cell sim | H-14-8 | Signal wires. Only shielded pair on the rack is BLK/RED |
| 2-A18 | P2-A18 | SP10 | LC\_EXC+ | 22 AWG twisted pair | BLU | Twisted with 2-B18 | SIM\_EXC+ | Load cell sim | H-14-8 |   |

… (55 more rows in the original file)
