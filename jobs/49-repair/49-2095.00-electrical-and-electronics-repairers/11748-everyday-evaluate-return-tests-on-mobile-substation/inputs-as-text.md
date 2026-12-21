# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-07\_Equipment\_Data.pdf

[Open the file](inputs/MS-07_Equipment_Data.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
ED-07 rev 5 - MS-07 equipment data
Page 1
Harbor Basin Mobile Substations, Inc.
MS-07 equipment data
Fleet file sheet ED-07, revision 5, 01/12/2025. Transcribed from nameplates, factory test certificates and maker's
instruction books.
1. Transformer T1
Maker, serial, year
Tri-Rivers Transformer Works, TR-58814, 2014
Rating
15/20/25 MVA, ONAN/ONAF/ONAF, 65 C average winding rise, 60 Hz, three phase
HV
66,000 V delta, 350 kV BIL, bushings H1 H2 H3
LV
12,470Y/7,200 V, 110 kV BIL, bushings X1 X2 X3 X0
Connection
Dyn1, LV lags HV by 30 degrees
Impedance (factory)
7.62% at 15 MVA, 66,000 - 12,470 V, DETC 3
Tap changer
DETC, five positions, de-energized operation only, one switch deck per phase, HV winding, hand wheel
on tank wall
Windings
Copper, HV and LV
Core
Three-leg, single-point ground brought out at cover box. Center leg carries the H2-H1 and X2-X0
windings.
Oil
Type II inhibited mineral oil, 3,150 gal, conservator with rubber bladder
DETC access
Through 18 in. manhole MH-2, oil drawn down below cover
Phasor diagram and winding pairs
H1
H2
H3
X1
X2
X3
X0
HV delta
LV wye
Phase winding
HV terminals
LV terminals
Core leg
A
H1-H3
X1-X0
1
B
H2-H1
X2-X0
2 (center)
C
H3-H2
X3-X0
3
Factory winding resistance, terminal to terminal, corrected to 85 C
DETC
HV volts
H1-H3 (ohm)
H2-H1 (ohm)
H3-H2 (ohm)
1
69,300
1.5695
1.5684
1.5692
2
67,650
1.5350
1.5339
1.5347
3
66,000
1.5004
1.4994
1.5001
4
64,350
1.4659
1.4649
1.4656
5
62,700
1.4314
1.4304
1.4311
LV
X1-X0 (mohm)
X2-X0 (mohm)
X3-X0 (mohm)
At 85 C
20.91
20.86
20.95

--- page 2 of 2 ---
ED-07 rev 5 - MS-07 equipment data
Page 2
HV bushing nameplates
Bushing
Serial
C1 PF (%)
C1 (pF)
C2 PF (%)
C2 (pF)
H1
A418-2207
0.26
271.4
0.31
3920
H2
A418-2211
0.25
269.8
0.29
3985
H3
A418-2219
0.26
272.6
0.33
3870
2. Breaker 52-1
Maker, type, serial
Brandt-Keller VBK-15, vacuum, stored-energy spring, 2014, BK-77120-3
Rating
15 kV, 1,200 A, 25 kA, interrupting time 3 cycles (50 ms)
Control
125 Vdc trip and close. Trip coil 70 to 140 Vdc.
Mechanism service
Clean and lubricate trip latch, close latch and main linkage every 3 years or 1,000 operations. Last done
06/2023.
52a contact
Changes state within 2 ms of the main contacts
Maker's limits, rated control voltage
Limit
Opening time, any operation, coil energized to last pole parted
25 to 38 ms
Closing time, coil energized to last pole touch
45 to 65 ms
Pole spread, open / close
3 ms / 3 ms
Trip latch release, coil energized to latch free
12 ms maximum
Arcing time after parting
9 ms maximum
Minimum trip voltage
70 Vdc or less
Minimum close voltage
100 Vdc or less
Contact resistance per pole
60 microhm maximum
Contact erosion
3.0 mm maximum
Spring charge time
10 s maximum
3. Feeder relay 50/51-1
Type
Norwood NR-451 feeder relay, 5 A nominal, CT 1200:5
Curve U3 (U.S. very inverse)
t = TD x (0.0963 + 3.88 / (M2 - 1)), t in seconds, M in multiples of pickup
Fleet default settings FS-07 rev 3
51P 5.00 A, U3, TD 3.50. 51G 2.00 A, U3, TD 3.00. 50P 25.00 A, no delay. 50G off. 79 off.
51G source
Residual, calculated from the phase currents
```

## MS-07\_Event\_2026-05-19.csv

[Open the file](inputs/MS-07_Event_2026-05-19.csv) · CSV table, 17 KB

| DEVICE | 50/51-1 FEEDER 12KV | UNIT MS-07 |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EVENT | 00017 | TYPE | 51G TRIP |   |   |   |   |
| TRIGGER | 05/19/2026 | 14:42:07.318 |   |   |   |   |   |
| SAMPLES PER CYCLE | 16 | FREQ | 60.00 |   |   |   |   |
| UNITS | AMPS PRIMARY (INSTANTANEOUS UNFILTERED) |   |   |   |   |   |   |
| TIME\_MS IS RELATIVE TO 51G PICKUP |   |   |   |   |   |   |   |
| TIME\_MS | IA | IB | IC | IG | 51G\_PU | TRIP\_OUT | 52A |
| -50.00 | -1247 | 660 | 582 | -5 | 0 | 0 | 1 |
| -48.96 | -1138 | 1015 | 108 | -14 | 0 | 0 | 1 |
| -47.92 | -842 | 1214 | -364 | 8 | 0 | 0 | 1 |
| -46.88 | -433 | 1228 | -796 | -1 | 0 | 0 | 1 |
| -45.83 | 46 | 1054 | -1105 | -6 | 0 | 0 | 1 |
| -44.79 | 519 | 721 | -1239 | 1 | 0 | 0 | 1 |
| -43.75 | 912 | 282 | -1189 | 6 | 0 | 0 | 1 |
| -42.71 | 1165 | -209 | -959 | -3 | 0 | 0 | 1 |
| -41.67 | 1242 | -664 | -574 | 4 | 0 | 0 | 1 |
| -40.62 | 1131 | -1015 | -113 | 3 | 0 | 0 | 1 |
| -39.58 | 852 | -1214 | 366 | 4 | 0 | 0 | 1 |
| -38.54 | 439 | -1231 | 794 | 2 | 0 | 0 | 1 |
| -37.50 | -46 | -1046 | 1098 | 6 | 0 | 0 | 1 |
| -36.46 | -527 | -717 | 1238 | -7 | 0 | 0 | 1 |
| -35.42 | -914 | -274 | 1190 | 1 | 0 | 0 | 1 |
| -34.38 | -1166 | 208 | 961 | 3 | 0 | 0 | 1 |
| -33.33 | -1239 | 663 | 579 | 3 | 0 | 0 | 1 |
| -32.29 | -1128 | 1017 | 112 | 1 | 0 | 0 | 1 |
| -31.25 | -847 | 1217 | -368 | 1 | 0 | 0 | 1 |
| -30.21 | -433 | 1227 | -795 | -0 | 0 | 0 | 1 |
| -29.17 | 48 | 1047 | -1096 | -1 | 0 | 0 | 1 |
| -28.12 | 521 | 717 | -1236 | 1 | 0 | 0 | 1 |
| -27.08 | 914 | 276 | -1186 | 4 | 0 | 0 | 1 |
| -26.04 | 1174 | -208 | -953 | 13 | 0 | 0 | 1 |
| -25.00 | 1250 | -666 | -582 | 2 | 0 | 0 | 1 |
| -23.96 | 1133 | -1021 | -116 | -4 | 0 | 0 | 1 |
| -22.92 | 849 | -1210 | 370 | 9 | 0 | 0 | 1 |
| -21.88 | 426 | -1220 | 797 | 3 | 0 | 0 | 1 |
| -20.83 | -45 | -1052 | 1096 | -1 | 0 | 0 | 1 |
| -19.79 | -524 | -723 | 1245 | -2 | 0 | 0 | 1 |
| -18.75 | -916 | -276 | 1188 | -4 | 0 | 0 | 1 |
| -17.71 | -1165 | 211 | 958 | 4 | 0 | 0 | 1 |
| -16.67 | -1247 | 654 | 581 | -13 | 0 | 0 | 1 |
| -15.62 | -1130 | 1019 | 115 | 4 | 0 | 0 | 1 |
| -14.58 | -847 | 1215 | -373 | -5 | 0 | 0 | 1 |
| -13.54 | -435 | 1224 | -794 | -5 | 0 | 0 | 1 |
| -12.50 | 54 | 1055 | -1097 | 12 | 0 | 0 | 1 |
| -11.46 | 521 | 720 | -2926 | -1686 | 0 | 0 | 1 |
| -10.42 | 912 | 268 | -4064 | -2884 | 0 | 0 | 1 |
| -9.38 | 1163 | -207 | -4344 | -3388 | 0 | 0 | 1 |
| -8.33 | 1247 | -659 | -3750 | -3162 | 0 | 0 | 1 |
| -7.29 | 1134 | -1010 | -2370 | -2246 | 0 | 0 | 1 |
| -6.25 | 849 | -1214 | -434 | -799 | 0 | 0 | 1 |
| -5.21 | 432 | -1229 | 1770 | 973 | 0 | 0 | 1 |
| -4.17 | -49 | -1052 | 3875 | 2773 | 0 | 0 | 1 |
| -3.12 | -514 | -715 | 5576 | 4347 | 0 | 0 | 1 |
| -2.08 | -916 | -276 | 6592 | 5400 | 0 | 0 | 1 |
| -1.04 | -1166 | 211 | 6753 | 5798 | 0 | 0 | 1 |
| 0.00 | -1247 | 667 | 6050 | 5471 | 1 | 0 | 1 |
| 1.04 | -1135 | 1013 | 4560 | 4438 | 1 | 0 | 1 |
| 2.08 | -849 | 1217 | 2521 | 2890 | 1 | 0 | 1 |
| 3.12 | -428 | 1227 | 222 | 1021 | 1 | 0 | 1 |
| 4.17 | 46 | 1060 | -1980 | -874 | 1 | 0 | 1 |

… (476 more rows in the original file)

## MS-07\_Outgoing\_Test\_Report\_2025-08.pdf

[Open the file](inputs/MS-07_Outgoing_Test_Report_2025-08.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
MS-07 outgoing test report - Job 25-204
Page 1
Harbor Basin Mobile Substations, Inc. - Test Shop
MS-07 outgoing test report
Job 25-204, rental 25-061 (Dominguez Industrial Gases, Carson). Tests 08/26/2025 to 08/28/2025. Average oil
temperature 24 C, ambient 23 C, RH 55%. Tested by L. Peterson and C. Rivera. Reviewed by E. Wagner 09/02/2025.
Result: Category 1, release. All readings within TS-04.
1. Turns ratio, HV line-to-line to LV line-to-neutral
DETC
H1-H3 / X1-X0
H2-H1 / X2-X0
H3-H2 / X3-X0
1
9.6317
9.6351
9.6293
2
9.4002
9.4021
9.4028
3
9.1731
9.1731
9.1704
4
8.9410
8.9475
8.9442
5
8.7120
8.7144
8.7099
2. Winding resistance, as measured at 24 C
DETC
H1-H3 (ohm)
H2-H1 (ohm)
H3-H2 (ohm)
1
1.2699
1.2698
1.2686
2
1.2410
1.2417
1.2431
3
1.2153
1.2135
1.2150
4
1.1856
1.1864
1.1861
5
1.1583
1.1565
1.1572
X1-X0 (mohm)
X2-X0 (mohm)
X3-X0 (mohm)
LV
16.894
16.892
16.953
DETC worked through full range five times before readings. Left on 3.
3. Excitation current at 10 kV, HV energized
DETC
H1-H3 (mA)
H2-H1 (mA)
H3-H2 (mA)
2
27.1
18.8
26.8
3
28.4
19.7
28.1
4. Short-circuit impedance per phase, DETC 3
HV pair / LV shorted
Volts
Amps
%Z at 15 MVA
H1-H3 / X1-X0
99.19
1.502
7.58
H2-H1 / X2-X0
99.58
1.498
7.63
H3-H2 / X3-X0
99.65
1.505
7.60
5. Insulation power factor, as measured at 24 C oil
Test
Mode
Energized
Measures
kV
mA
Watts
Cap (pF)
PF (%)
1
GST-Ground
HV
CH + CHL
10
31.607
0.8306
8384.0
0.263
2
GST-Guard
HV
CH
10
11.868
0.3308
3148.0
0.279
3
UST
HV
CHL
10
19.739
0.4998
5236.0
0.253
4
GST-Ground
LV
CL + CHL
8
39.653
0.9921
13148.0
0.313
5
GST-Guard
LV
CL
8
23.862
0.6722
7912.0
0.352
6
UST
LV
CHL
8
15.791
0.3199
5236.0
0.253
Corrected to 20 C: CH 0.262%, CL 0.331%, CHL 0.238%.

--- page 2 of 3 ---
MS-07 outgoing test report - Job 25-204
Page 2
6. Bushings
Bushing
Test
kV
mA
Watts
Cap (pF)
PF (%)
H1
C1
10
1.025
0.0277
271.9
0.27
H1
C2
0.5
0.742
0.0013
3936.0
0.34
H2
C1
10
1.018
0.0265
270.1
0.26
H2
C2
0.5
0.756
0.0012
4009.0
0.31
H3
C1
10
1.031
0.0289
273.4
0.28
H3
C2
0.5
0.731
0.0014
3878.0
0.37
LV hot collar, 10 kV
X1
X2
X3
X0
mA
0.081
0.083
0.080
0.078
Watts
0.011
0.012
0.011
0.010
7. Insulation resistance, as measured at 24 C oil
Connection
Test Vdc
1 min (Mohm)
10 min (Mohm)
HV to LV+Gnd
5000
14,800
24,900
LV to HV+Gnd
2500
9,600
15,700
HV+LV to Gnd
2500
11,200
18,300
Core to Gnd
1000
1,480
-
8. Breaker 52-1
Op
Operation
Pole A (ms)
Pole B (ms)
Pole C (ms)
O1
Open - first operation, 31 days idle
33.6
33.9
34.1
O2
Open
33.1
33.3
33.5
O3
Open
33.0
33.4
33.5
C1
Close
51.8
52.1
52.4
C2
Close
51.6
52.0
52.2
Trip coil
Volts before
Lowest volts
Peak amps
Latch release (ms)
O1
129.1
127.9
5.8
8.9
O2
129.0
127.8
5.8
8.6
O3
129.0
127.9
5.8
8.6
Contact resistance at 100 A dc: A 35, B 37, C 39 microhm. Erosion 0.3 mm all poles. Vacuum integrity 27 kV ac 1 min:
pass, all poles. Minimum trip voltage 52 Vdc, minimum close 82 Vdc. Counter 404 as left.

--- page 3 of 3 ---
MS-07 outgoing test report - Job 25-204
Page 3
9. Relay 50/51-1, fleet default settings
Element
Setting (A sec)
Pickup (A sec)
51P  Ph A
5.00
5.04
51P  Ph B
5.00
4.98
51P  Ph C
5.00
4.97
51G
2.00
2.02
50P  Ph A
25.00
24.79
50P  Ph B
25.00
25.00
50P  Ph C
25.00
25.05
Element
Test current (A sec)
Trip time (s)
51P  Ph A
10.0
4.887
51P  Ph A
15.0
2.017
51P  Ph A
25.0
0.908
51P  Ph B
10.0
4.871
51P  Ph B
15.0
2.058
51P  Ph B
25.0
0.892
51P  Ph C
10.0
4.935
51P  Ph C
15.0
2.018
51P  Ph C
25.0
0.912
51G
4.0
4.176
51G
6.0
1.763
51G
10.0
0.768
10. Dissolved gas
Sample 08/27/2025, Pacific Crest Oil Laboratories report 25-08841. All gases normal under TS-04 Table 4. Values carried
on the lab's history sheet.
```

## MS-07\_Relay\_Readout\_2026-08-13.txt

[Open the file](inputs/MS-07_Relay_Readout_2026-08-13.txt) · text, 2 KB

```
=>ID
FEEDER RELAY 50/51-1        UNIT: MS-07        S/N 14-30926
READOUT TAKEN 08/13/2026 08:52 BY C RIVERA, SHOP, BEFORE INJECTION TESTS

=>SHO SETTINGS
CTR     = 240 (1200:5)      CTRN = RESIDUAL (3I0 CALCULATED)
NOMINAL = 5 A               FREQ = 60
51PP    = 5.00              51PC  = U3       51PTD = 3.50     51PRS = N
51GP    = 2.00              51GC  = U3       51GTD = 2.00     51GRS = N
50PP    = 25.00             50PD  = 0.00
50GP    = OFF
79      = OFF
TR      = 51PT + 51GT + 50PT
TDURD   = 0.10 SEC
LAST SETTINGS CHANGE: 11/18/2025 13:07:44

=>CURVE U3
t = TD * (0.0963 + 3.88 / (M^2 - 1))    t IN SECONDS, M = MULTIPLE OF PICKUP

=>HIS
#   DATE       TIME          EVENT      CURR(MAX PH)   TARGETS
18  07/30/2026 09:12:40.201  OPEN CMD    731           --
17  05/19/2026 14:42:07.318  51G TRIP   4107           51G  C
16  10/03/2025 14:21:15.640  TEST          0           51P  A
15  10/03/2025 14:16:02.118  TEST          0           51G

=>EVE 17 SUMMARY
EVENT 17   05/19/2026 14:42:07.318    TYPE: 51G TRIP
CURRENTS DURING FAULT (A RMS PRIMARY)
IA   880     IB   880     IC  4107     IG  3412     3I2 3412
(SAMPLE FILE: MS-07_Event_2026-05-19.csv)

=>SER
#    DATE       TIME          ELEMENT     STATE
31   07/30/2026 09:12:40.272  52A         DEASSERTED
30   07/30/2026 09:12:40.201  OPEN CMD    ASSERTED
29   05/19/2026 17:26:31.907  52A         ASSERTED
28   05/19/2026 17:26:31.846  CLOSE CMD   ASSERTED
27   05/19/2026 14:42:07.774  51G PICKUP  DEASSERTED
26   05/19/2026 14:42:07.745  52A         DEASSERTED
25   05/19/2026 14:42:07.667  TRIP OUT    ASSERTED
24   05/19/2026 14:42:07.667  51G TRIP    ASSERTED
23   05/19/2026 14:42:07.318  51G PICKUP  ASSERTED
22   11/18/2025 13:07:44.310  SETTINGS    CHANGED
21   10/06/2025 11:05:12.655  52A         ASSERTED
20   10/06/2025 11:05:12.594  CLOSE CMD   ASSERTED
19   10/03/2025 14:22:40.009  52A         DEASSERTED
18   10/03/2025 14:22:39.973  OPEN CMD    ASSERTED

=>
```

## MS-07\_Return\_Tests\_2026-08.xlsx

[Open the file](inputs/MS-07_Return_Tests_2026-08.xlsx) · Excel workbook, 16 KB

**Sheet: Job**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |
|---|---|
| MS-07 return tests - Job 26-118 |   |
| Unit returned from Dominguez Industrial Gases, Carson. Received in yard Mon 08/03/2026. |   |
| Item | Entry |
| Unit | MS-07, 15/20/25 MVA, 66 kV delta - 12.47Y/7.2 kV, trailer mounted |
| Scope of these sheets | Transformer T1, 12 kV breaker 52-1, feeder relay 50/51-1 |
| Not in these sheets | Circuit switcher 89-1, surge arresters, 125 Vdc battery and charger, trailer. Signed off 08/10/2026 on job 26-117, no exceptions. |
| Tested by | L. Peterson (transformer), C. Rivera (breaker, relay) |
| Test dates | 08/11/2026 to 08/13/2026 |
| DETC position as received | 2, padlocked |
| DETC position as left | 3, not locked |
| Test sets | TTR set s/n 4471 cal 02/2026; winding resistance set s/n 1180 cal 02/2026; 12 kV power factor set s/n 3093 cal 05/2026; breaker analyzer s/n 0752 cal 01/2026; relay test set s/n 2216 cal 03/2026 |
| Oil sample | Taken at site 07/30/2026 at shutdown by L. Peterson. Lab report 26-07713. |
| Status | Readings only. Not evaluated. |

**Sheet: Winding Res**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |
|---|---|---|---|
| Winding resistance - T1 |   |   |   |
| HV at 10 A dc, LV at 25 A dc. Readings taken when stable.  L. Peterson |   |   |   |
| Set 1 - 08/11/2026 - average oil temp 30.0 C - as received. DETC 2 read first, before the switch was moved. |   |   |   |
| DETC position | H1-H3 (ohm) | H2-H1 (ohm) | H3-H2 (ohm) |
| 2 | 1.3026 | 1.3981 | 1.3011 |
| 1 | 1.2992 | 1.2981 | 1.2986 |
| 3 | 1.2408 | 1.2404 | 1.2405 |
| 4 | 1.2135 | 1.2137 | 1.2146 |
| 5 | 1.1859 | 1.183 | 1.186 |
| LV, same date and temperature |   |   |   |
| Winding | X1-X0 (mohm) | X2-X0 (mohm) | X3-X0 (mohm) |
| LV | 17.287 | 17.254 | 17.369 |
| Set 2 - 08/12/2026 - average oil temp 26.0 C - after DETC worked 1 to 5 and back ten times, de-energized |   |   |   |
| DETC position | H1-H3 (ohm) | H2-H1 (ohm) | H3-H2 (ohm) |
| 2 | 1.2702 | 1.3278 | 1.2693 |
| 3 | 1.2228 | 1.2215 | 1.2234 |
| DETC 2 on H2-H1 took about 4 minutes to settle in Set 1 and wandered in the 3rd decimal. Leads and clamps reset and repeated, same reading. |   |   |   |
| In Set 2 it settled in the normal time. Moved off 2 and back twice more, readings repeated within 0.002 ohm. |   |   |   |
| DETC handle turns freely, positions index correctly. |   |   |   |

**Sheet: TTR**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |
|---|---|---|---|
| Turns ratio - T1 |   |   |   |
| 08/11/2026.  Test voltage 80 V. HV line-to-line to LV line-to-neutral.  L. Peterson |   |   |   |
| DETC position | H1-H3 / X1-X0 | H2-H1 / X2-X0 | H3-H2 / X3-X0 |
| 1 | 9.6304 | 9.6348 | 9.6332 |
| 2 | 9.4009 | 9.4058 | 9.4002 |
| 3 | 9.1743 | 9.1787 | 9.171 |
| 4 | 8.9436 | 8.9487 | 8.9402 |
| 5 | 8.7135 | 8.718 | 8.7127 |

**Sheet: Excitation**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |
|---|---|---|---|
| Single-phase excitation current - T1 |   |   |   |
| 08/11/2026.  10 kV applied to HV, LV open, X0 grounded. Core demagnetized first.  L. Peterson |   |   |   |
| DETC position | H1-H3 (mA) | H2-H1 (mA) | H3-H2 (mA) |
| 2 | 27.4 | 18.9 | 27 |
| 3 | 28.7 | 19.8 | 28.3 |

**Sheet: Impedance**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |
|---|---|---|
| Short-circuit impedance, per phase - T1 |   |   |
| 08/11/2026.  DETC 3. 60 Hz applied to HV pair, matching LV winding shorted to X0.  L. Peterson |   |   |
| HV pair / LV shorted | Volts | Amps |
| H1-H3 / X1-X0 | 99.45 | 1.5 |
| H2-H1 / X2-X0 | 100.17 | 1.503 |
| H3-H2 / X3-X0 | 98.99 | 1.497 |

**Sheet: Insulation PF**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Insulation power factor - T1 |   |   |   |   |   |   |   |   |
| 08/11/2026.  Average oil temp 30 C, ambient 27 C, RH 48%. Power factors as measured, not corrected.  L. Peterson |   |   |   |   |   |   |   |   |
| Test | Mode | Energized | Measures | kV | mA | Watts | Cap (pF) | PF measured (%) |
| 1 | GST-Ground | HV | CH + CHL | 10 | 31.603 | 0.9538 | 8383 | 0.302 |
| 2 | GST-Guard | HV | CH | 10 | 11.883 | 0.383 | 3152 | 0.322 |
| 3 | UST | HV | CHL | 10 | 19.72 | 0.5707 | 5231 | 0.289 |
| 4 | GST-Ground | LV | CL + CHL | 8 | 39.665 | 1.1365 | 13152 | 0.358 |
| 5 | GST-Guard | LV | CL | 8 | 23.889 | 0.7712 | 7921 | 0.404 |
| 6 | UST | LV | CHL | 8 | 15.776 | 0.3653 | 5231 | 0.289 |
| HV bushings, C1 and C2. Bushing readings are taken as 20 C values. |   |   |   |   |   |   |   |   |
| Bushing | Test | kV | mA | Watts | Cap (pF) | PF (%) |   |   |
| H1 | C1 | 10 | 1.027 | 0.0288 | 272.5 | 0.28 |   |   |
| H1 | C2 | 0.5 | 0.743 | 0.0014 | 3944 | 0.37 |   |   |
| H2 | C1 | 10 | 1.019 | 0.0275 | 270.3 | 0.27 |   |   |
| H2 | C2 | 0.5 | 0.758 | 0.0013 | 4021 | 0.34 |   |   |
| H3 | C1 | 10 | 1.034 | 0.03 | 274.2 | 0.29 |   |   |
| H3 | C2 | 0.5 | 0.732 | 0.0016 | 3885 | 0.44 |   |   |
| LV bushings (no tap), single hot collar at 10 kV |   |   |   |   |   |   |   |   |
| Bushing | mA | Watts |   |   |   |   |   |   |
| X1 | 0.084 | 0.015 |   |   |   |   |   |   |
| X2 | 0.085 | 0.014 |   |   |   |   |   |   |
| X3 | 0.083 | 0.019 |   |   |   |   |   |   |
| X0 | 0.08 | 0.013 |   |   |   |   |   |   |

**Sheet: Insulation Res**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |
|---|---|---|---|
| Insulation resistance - T1 |   |   |   |
| 08/11/2026.  Average oil temp 30 C. Megohms as measured, not corrected.  L. Peterson |   |   |   |
| Connection | Test Vdc | 1 min (Mohm) | 10 min (Mohm) |
| HV to LV+Gnd | 5000 | 8900 | 14600 |
| LV to HV+Gnd | 2500 | 5700 | 9100 |
| HV+LV to Gnd | 2500 | 6700 | 10800 |
| Core to Gnd | 1000 | 960 | - |
| Core ground strap lifted at the cover box for the core test and put back after. |   |   |   |

**Sheet: Breaker 52-1**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |   |
|---|---|---|---|---|
| 12 kV vacuum breaker 52-1 |   |   |   |   |
| 08/13/2026.  Last operated 07/30/2026 at shutdown. O1 recorded on the first trip, nothing operated or cleaned beforehand.  C. Rivera |   |   |   |   |
| Timing from coil energization, ms, in the order performed, about 2 minutes apart |   |   |   |   |
| Op | Operation | Pole A | Pole B | Pole C |
| O1 | Open - first operation, 14 days idle | 68.3 | 68.8 | 69.2 |
| C1 | Close | 53.4 | 53.8 | 54.1 |
| O2 | Open | 44 | 44.3 | 44.8 |
| C2 | Close | 52.9 | 53.2 | 53.6 |
| O3 | Open | 36.1 | 36.3 | 36.7 |
| C3 | Close | 52.7 | 53.1 | 53.3 |
| O4 | Open | 35 | 35.3 | 35.6 |
| Trip coil trace |   |   |   |   |
| Op | Control volts before | Lowest volts during trip | Peak coil amps | Latch release (ms) |
| O1 | 128.6 | 127.4 | 5.9 | 32.1 |
| O2 | 128.8 | 127.5 | 5.9 | 15.8 |
| O3 | 128.7 | 127.5 | 5.8 | 10.6 |
| O4 | 128.7 | 127.4 | 5.9 | 9.5 |
| Other readings |   |   |   |   |
| Item | Detail | Pole A | Pole B | Pole C |
| 1 | Contact resistance, 100 A dc (microhm) | 36 | 38 | 42 |
| 2 | Contact erosion (mm) | 0.3 | 0.3 | 0.4 |
| 3 | Vacuum integrity, 27 kV ac 1 min, open | Pass | Pass | Pass |
| 4 | Insulation to ground, closed, 5 kV dc (Mohm) | 21000 | 19500 | 22400 |
| Item | Detail | Reading |   |   |
| 5 | Minimum trip voltage (Vdc), taken after O4 | 66 |   |   |
| 6 | Minimum close voltage (Vdc) | 84 |   |   |
| 7 | Spring charge time (s) | 7.4 |   |   |
| 8 | Operations counter | 412 |   |   |
| Pole C contact resistance after four operations. Grease on trip latch and roller is brown and stiff, photo not taken. |   |   |   |   |

**Sheet: Relay 50-51-1**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |
|---|---|---|
| Feeder relay 50/51-1 |   |   |
| 08/13/2026.  Secondary injection at the test switch, relay left on settings as received (see relay readout).  C. Rivera |   |   |
| Pickup |   |   |
| Element | Setting (A sec) | Pickup measured (A sec) |
| 51P  Ph A | 5 | 4.98 |
| 51P  Ph B | 5 | 4.96 |
| 51P  Ph C | 5 | 5.03 |
| 51G | 2 | 2 |
| 50P  Ph A | 25 | 24.84 |
| 50P  Ph B | 25 | 24.84 |
| 50P  Ph C | 25 | 24.77 |
| Timing |   |   |
| Element | Test current (A sec) | Trip time (s) |
| 51P  Ph A | 10 | 4.829 |
| 51P  Ph A | 15 | 2.041 |
| 51P  Ph A | 25 | 0.903 |
| 51P  Ph B | 10 | 4.9 |
| 51P  Ph B | 15 | 2.013 |
| 51P  Ph B | 25 | 0.913 |
| 51P  Ph C | 10 | 4.939 |
| 51P  Ph C | 15 | 2.052 |
| 51P  Ph C | 25 | 0.911 |
| 51G | 4 | 2.812 |
| 51G | 6 | 1.151 |
| 51G | 10 | 0.516 |
| 50P trip time at 1.5 x setting: A 0.024 s, B 0.023 s, C 0.024 s. |   |   |
| Metering, 5.00 A injected | Displayed (A primary) |   |
| Phase A | 1203 |   |
| Phase B | 1198 |   |
| Phase C | 1201 |   |
| Trip output to 52-1 trip coil proved. 52a input follows breaker. |   |   |

## MS-07\_Site\_Log.xlsx

[Open the file](inputs/MS-07_Site_Log.xlsx) · Excel workbook, 7 KB

**Sheet: Log**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |
|---|---|---|
| MS-07 site log - Dominguez Industrial Gases, Carson - Rental 25-061 |   |   |
| Kept by rental customer, copied to Harbor Basin at demobilization |   |   |
| Date | Entry by | Entry |
| 2025-10-01 | L. Peterson | Trailer set and grounded. Cables landed. |
| 2025-10-02 | L. Peterson | DETC moved 3 to 2 for 67.6 kV supply, locked. Ratio checked on 2: 9.40 / 9.41 / 9.40. |
| 2025-10-03 | C. Rivera | Relay trip checks with 52-1, OK. Fleet default settings loaded. |
| 2025-10-06 | D. Long | Energized 10:20. 52-1 closed 11:05. Load picked up in three steps. |
| 2025-10-07 | D. Long | Infrared scan, no hot spots on bushings or cable terminations. |
| 2025-11-18 | C. Rivera | 51G time dial changed 3.00 to 2.00 at customer's written request (B. Walsh, plant engineer) to clear ahead of plant main. No other changes. Breaker not operated. |
| 2025-12-09 | D. Long | Both fan stages running at peak. Normal. |
| 2026-01-14 | D. Long | Oil sample drawn for customer's insurer, sent to Pacific Crest. |
| 2026-02-11 | D. Long | Infrared scan, nothing on externals. |
| 2026-03-04 | D. Long | Top oil alarm (85 C) not reached. Highest so far 71 C. |
| 2026-04-15 | D. Long | Second oil sample for insurer. Result filed here, not forwarded. |
| 2026-05-19 | D. Long | 14:42 trip on 51G. Cable termination failed at compressor MCC feeder, phase C. Plant reports lights stayed dim 'longer than expected'. |
| 2026-05-19 | D. Long | 17:26 reclosed after failed feeder isolated. No alarms on T1, no gas relay or pressure alarm. Oil level normal. |
| 2026-05-20 | D. Long | Walked down unit, nothing found. Breaker counter up by one. |
| 2026-06-16 | D. Long | Infrared scan, nothing on externals. |
| 2026-07-30 | L. Peterson | Oil sample drawn 08:30, T1 on load. 52-1 opened 09:12, 66 kV opened 09:20. Unit released. |
| 2026-07-31 | L. Peterson | Cables removed. DETC left on 2, locked. |

**Sheet: Monthly Load**

| HARBOR BASIN MOBILE SUBSTATIONS, INC.  -  TEST SHOP |   |   |   |   |
|---|---|---|---|---|
| Monthly load and temperature, from T1 gauges and plant meter |   |   |   |   |
| Month | Peak MVA | Average MVA | Highest top oil (C) | Highest ambient (C) |
| Oct 2025 (from 10/06) | 18.9 | 15.8 | 64 | 34 |
| Nov 2025 | 19.4 | 16.6 | 62 | 29 |
| Dec 2025 | 20.1 | 17.2 | 60 | 25 |
| Jan 2026 | 20.3 | 17.4 | 60 | 24 |
| Feb 2026 | 20.6 | 17.7 | 63 | 26 |
| Mar 2026 | 21 | 18 | 71 | 31 |
| Apr 2026 | 20.8 | 17.9 | 68 | 29 |
| May 2026 | 20.2 | 17.1 | 67 | 28 |
| Jun 2026 | 19.7 | 16.6 | 69 | 32 |
| Jul 2026 (to 07/30) | 19.5 | 16.4 | 73 | 35 |

## PCOL\_Report\_26-07713.pdf

[Open the file](inputs/PCOL_Report_26-07713.pdf) · PDF, 4 KB

```
Pacific Crest Oil Laboratories - Report 26-07713
Page 1
PACIFIC CREST OIL LABORATORIES
2208 Cota Yard Road, Long Beach, California - Insulating fluid analysis
Report
26-07713
Client
Harbor Basin Mobile Substations, Inc., Wilmington, CA. Attention: E. Wagner
Equipment
MS-07, transformer T1, serial TR-58814, Tri-Rivers, 15/20/25 MVA, 66 kV, 3,150 gal mineral oil
Sample
Bottom valve, 50 mL syringe, drawn 07/30/2026 08:30 by L. Peterson
Received / reported
07/31/2026 / 08/05/2026
Dissolved gas, ASTM D3612 method C
Gas (ppm)
08/27/2025
01/14/2026
04/15/2026
07/30/2026
Lab no.
25-08841
26-00392
26-03617
26-07713
Drawn at
Shop, pre-rental
Site, energized
Site, energized
Site, at shutdown
Top oil at sampling (C)
24
58
61
66
Hydrogen (H2)
12
27
49
66
Methane (CH4)
8
46
118
173
Ethane (C2H6)
10
21
42
61
Ethylene (C2H4)
6
71
196
287
Acetylene (C2H2)
ND
ND
1
1
Carbon monoxide (CO)
208
226
241
252
Carbon dioxide (CO2)
1,640
1,780
1,860
1,950
Oxygen (O2)
2,150
2,230
2,310
2,290
Nitrogen (N2)
61,800
62,400
62,900
63,500
Earlier results are those reported by this laboratory for the same serial number. Samples 26-00392 and 26-03617 were submitted by
Dominguez Industrial Gases and reported to them; released to Harbor Basin with their consent 08/04/2026. ND = not detected, under 0.5
ppm.
Oil quality, sample 26-07713
Test
Method
Result
Water
ASTM D1533
11 ppm
Dielectric breakdown, 2 mm gap
ASTM D1816
54 kV
Interfacial tension
ASTM D971
37 dynes/cm
Acid number
ASTM D974
0.02 mg KOH/g
Power factor at 25 C
ASTM D924
0.04%
Color
ASTM D1500
1.0
Visual
ASTM D1524
Clear, no particles
Oxidation inhibitor
ASTM D2668
0.24%
Interpretation of results was not ordered.
Carol Rodriguez, Laboratory Supervisor
```

## TS-04\_Test\_Evaluation\_Standard.docx

[Open the file](inputs/TS-04_Test_Evaluation_Standard.docx) · Word document, 39 KB

Harbor Basin Mobile Substations, Inc. Test Shop standard Revision 6, 03/02/2026 Approved: E. Wagner

#### 1. Use

This standard applies to outgoing and return tests on every fleet unit. Results are compared with the factory values, with the last outgoing test, and between phases. A limit is a screen. A reading inside the limit that has moved is still reported.

#### 2. Corrections

Winding resistance is corrected to 85 C before comparison. For copper, R85 = Rm x (234.5 + 85) / (234.5 + Tm), where Tm is the average oil temperature.

Insulation power factor (CH, CL, CHL) is multiplied by the factor in Table 1 for the average oil temperature. Bushing power factors are not corrected.

Insulation resistance is corrected to 20 C by doubling the reading for each 10 C above 20 C: R20 = Rm x 2^((Tm - 20) / 10). Core insulation resistance is not corrected.

Per-phase impedance from the short-circuit test: %Z = (1/30) x (E / I) x kVA / kV^2, with kVA = three-phase base rating and kV = HV line-to-line voltage at the tap tested.

**Table 1. Power factor correction to 20 C, Tri-Rivers units**

| **Oil temp (C)** | **16** | **18** | **20** | **22** | **24** | **26** |
|------------------|--------|--------|--------|--------|--------|--------|
| Factor           | 1.07   | 1.04   | 1.00   | 0.97   | 0.94   | 0.91   |

| **Oil temp (C)** | **28** | **30** | **32** | **34** | **36** | **38** | **40** |
|------------------|--------|--------|--------|--------|--------|--------|--------|
| Factor           | 0.88   | 0.85   | 0.82   | 0.79   | 0.76   | 0.73   | 0.70   |

#### 3. Limits

**Table 2. Transformer**

| **Test**                         | **Limit**                                                                                |
|----------------------------------|------------------------------------------------------------------------------------------|
| Turns ratio                      | Within 0.5% of nameplate ratio, each phase, each DETC position                           |
| Winding resistance, at 85 C      | Within 2% of factory value, each terminal pair, each DETC position                       |
| Excitation current               | Same phase pattern as last outgoing test, each reading within 10%                        |
| Short-circuit impedance          | Each phase within 3% of factory value and within 2% of last outgoing test                |
| Insulation power factor, at 20 C | 0.50% maximum, and not over 1.5 times last outgoing value                                |
| Insulation capacitance           | Within 2% of last outgoing value                                                         |
| Bushing C1                       | PF not over 1.5 times nameplate, capacitance within 5% of nameplate                      |
| Bushing C2                       | PF 1.0% maximum                                                                          |
| LV bushing hot collar            | 0.10 W maximum                                                                           |
| Insulation resistance, at 20 C   | HV 5,000 Mohm, LV 2,000 Mohm minimum. 10 min to 1 min ratio 1.3 minimum                  |
| Core to ground                   | 100 Mohm minimum                                                                         |
| Oil                              | Water 20 ppm maximum, D1816 2 mm 40 kV minimum, IFT 30 minimum, acid number 0.10 maximum |

**Table 3. Breaker and relay**

| **Test**       | **Limit**                                                                                                                              |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Breaker        | Maker's limits on the unit equipment data sheet. The first trip after standing idle must meet the same opening time as any other trip. |
| Relay pickup   | Within 3% of setting as found                                                                                                          |
| Relay timing   | Within 5% of curve time for the setting as found                                                                                       |
| Relay metering | Within 2%                                                                                                                              |
| Relay settings | Any difference from fleet default is listed. Settings for the next site are loaded before the unit leaves.                             |

**Table 4. Dissolved gas, ppm**

| **Gas**         | **Normal, up to** | **Caution, up to** | **High, above** |
|-----------------|-------------------|--------------------|-----------------|
| Hydrogen        | 80                | 200                | 200             |
| Methane         | 90                | 150                | 150             |
| Ethane          | 90                | 175                | 175             |
| Ethylene        | 50                | 100                | 100             |
| Acetylene       | 1                 | 5                  | 5               |
| Carbon monoxide | 900               | 1,100              | 1,100           |
| Carbon dioxide  | 9,000             | 12,500             | 12,500          |

Growth of more than 10 ppm per 30 energized days in any one hydrocarbon gas is treated as active gassing. Where a gas is in the High column or gassing is active, the fault type is identified by Duval Triangle 1 and confirmed by gas ratios.

#### 4. Categories

Each of the transformer, breaker and relay is given a category. The unit takes the highest of the three.

| **Category**         | **Meaning**                                                                                                                                                               |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Release            | Meets this standard. May be sent out.                                                                                                                                     |
| 2 Correct and retest | Has a fault that the shop can correct from outside the tank. Not sent out until the retest meets this standard.                                                           |
| 3 Hold               | Needs tank entry, or has active gassing whose source has not been found and repaired. Not sent out, on any DETC position or at reduced load, until repaired and retested. |

#### 5. Evaluation report

Three to five pages, in Word, addressed to the Operations Manager. It carries:

- The unit category and release decision, then the category of each component.

- Each finding: the readings that show it, the diagnosis, and what the other tests rule out.

- A results table covering every test group, with corrected value or worst case, limit, last outgoing value and result.

- Recommended work in order, each item with the retest and the reading that will accept it.

- Charts where they help the reader see the finding.

The calculation workbook goes with the report. It shows the readings used, the corrections and the comparisons, with live formulas so that the reviewer can follow them.
