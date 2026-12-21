# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F07\_5PT.LS

[Open the file](inputs/F07_5PT.LS) · LS file, 2 KB

```
/PROG  F07_5PT
/ATTR
OWNER		= MNEDITOR;
COMMENT		= "ISO 5PT AP/RP";
PROG_SIZE	= 1184;
CREATE		= DATE 19-02-11  TIME 09:14:22;
MODIFIED	= DATE 26-04-14  TIME 08:31:06;
FILE_NAME	= ;
VERSION		= 0;
LINE_COUNT	= 35;
MEMORY_SIZE	= 1580;
PROTECT		= READ_WRITE;
TCD:  STACK_SIZE	= 0,
      TASK_PRIORITY	= 50,
      TIME_SLICE	= 0,
      BUSY_LAMP_OFF	= 0,
      ABORT_REQUEST	= 0,
      PAUSE_REQUEST	= 0;
DEFAULT_GROUP	= 1,*,*,*,*;
CONTROL_CODE	= 00000000 00000000;
/MN
   1:  !F-07 five point, stand 2 ;
   2:  !UT1 = SMR center on 50 kg fixture ;
   3:  !Cube 1000, plane C1-C2-C7-C8 ;
   4:  UFRAME_NUM=0 ;
   5:  UTOOL_NUM=1 ;
   6:  PAYLOAD[1] ;
   7:  OVERRIDE=100% ;
   8:  DO[101]=OFF ;
   9:  R[1:CYCLE]=0 ;
  10:J P[1] 100% FINE    ;
  11:  WAIT   1.00(sec) ;
  12:  LBL[10] ;
  13:  R[1:CYCLE]=R[1:CYCLE]+1 ;
  14:J P[5] 100% FINE    ;
  15:  DO[101]=ON ;
  16:  WAIT   2.00(sec) ;
  17:  DO[101]=OFF ;
  18:J P[4] 100% FINE    ;
  19:  DO[101]=ON ;
  20:  WAIT   2.00(sec) ;
  21:  DO[101]=OFF ;
  22:J P[3] 100% FINE    ;
  23:  DO[101]=ON ;
  24:  WAIT   2.00(sec) ;
  25:  DO[101]=OFF ;
  26:J P[2] 100% FINE    ;
  27:  DO[101]=ON ;
  28:  WAIT   2.00(sec) ;
  29:  DO[101]=OFF ;
  30:J P[1] 100% FINE    ;
  31:  DO[101]=ON ;
  32:  WAIT   2.00(sec) ;
  33:  DO[101]=OFF ;
  34:  IF R[1:CYCLE]<R[10:CYC TO RUN],JMP LBL[10] ;
  35:  END ;
/POS
P[1]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1250.000  mm,	Y =     0.000  mm,	Z =  -100.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[2]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1650.000  mm,	Y =  -400.000  mm,	Z =   300.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[3]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =  1650.000  mm,	Y =   400.000  mm,	Z =   300.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[4]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   850.000  mm,	Y =   400.000  mm,	Z =  -500.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
P[5]{
   GP1:
	UF : 0, UT : 1,		CONFIG : 'N U T, 0, 0, 0',
	X =   850.000  mm,	Y =  -400.000  mm,	Z =  -500.000  mm,
	W =   180.000 deg,	P =     0.000 deg,	R =     0.000 deg
};
/END
```

## J2619\_F-07\_as-received\_2026-04-14.pdf

[Open the file](inputs/J2619_F-07_as-received_2026-04-14.pdf) · PDF, 73 KB

```
F-07 Performance Data Sheet: AS-RECEIVED
Craighead Robot Rebuild, Jonesboro, AR
Job
J-2619
Customer
Black River Stamping Co., PO BRS-40882
Robot
FANUC M-710iC/50
Robot s/n
F-128846
Tested
2026-04-14, stand 2, J. Hollis
Conditions
50 kg, 100% J, 60 min warm-up, 21.4 to 21.9 C
Tracker
LT-02, cal due 2026-11-30
Method
WI-07 Rev E (ISO 9283, position only), class B
Alignment: 6 nests, fit RMS 0.014 mm (limit 0.030). Closing check, largest movement 0.020 mm (limit 0.050). 30 cycles, none void.
Pose accuracy and repeatability, mm, robot WORLD
Pose
Cmd X
Cmd Y
Cmd Z
dX
dY
dZ
AP
Lim 0.80
RP
Lim 0.07
P1
1250
0
-100
+0.013
-1.049
-1.451
1.790
FAIL
0.146
FAIL
P2
1650
-400
300
+0.311
-1.761
-1.978
2.666
FAIL
0.169
FAIL
P3
1650
400
300
+0.681
-1.163
-2.053
2.456
FAIL
0.157
FAIL
P4
850
400
-500
-0.067
-1.216
-0.739
1.424
FAIL
0.141
FAIL
P5
850
-400
-500
-1.071
-0.606
-0.754
1.444
FAIL
0.123
FAIL
dX, dY, dZ = attained barycenter minus commanded.
Distance (P2 to P4) and settling (P1)
Characteristic
Measured
Limit
Result
Distance accuracy AD, mm
-0.181
±0.60
PASS
Distance repeatability RD, mm
±0.141
±0.12
FAIL
Stabilization time, s (band 0.07 mm)
0.62
0.50
FAIL
Overshoot, mm
0.577
0.50
FAIL
Attained positions about the barycenter, X-Z. Red circle = 0.07 mm.
Remarks
Scatter is worst in Z at the extended poses (P2, P3), which fits play in J3. Arm sags and swings off the commanded points by 1.4 to
2.7 mm. Recommend J2 and J3 reducers, wrist rebuild and full remaster.
Disposition
Baseline only. To teardown.
Analyzed by
R. Bell
2026-04-15
Quality
K. Castillo
2026-04-15
```

## J2619\_nests\_0615.csv

[Open the file](inputs/J2619_nests_0615.csv) · CSV table, 1 KB

| # LT-02 stationary point export |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # Job: J-2619  Set: AS-SHIPPED  File: NESTS |   |   |   |   |   |   |   |
| # Units: mm  Frame: INSTRUMENT  2 s average per point |   |   |   |   |   |   |   |
| SET | NEST | TIME | X | Y | Z | RMS | REMARK |
| OPEN | SN-1 | 13:35:12 | 1626.0381 | -1848.5673 | -1406.8443 | 0.0054 |   |
| OPEN | SN-2 | 13:36:04 | 2591.2474 | -3258.6819 | -1419.1942 | 0.0054 |   |
| OPEN | SN-3 | 13:36:50 | 4123.6026 | -2111.8991 | -1397.5840 | 0.0045 | dirty nest - wiped &amp; reshot |
| OPEN | SN-3 | 13:37:41 | 4123.5416 | -2111.8511 | -1397.6670 | 0.0039 | reshoot - use this one |
| OPEN | SN-4 | 13:38:33 | 3065.9706 | -664.4443 | -1386.7121 | 0.0032 |   |
| OPEN | SN-5 | 13:39:20 | 3460.5806 | -2827.0653 | -1067.3086 | 0.0042 |   |
| OPEN | SN-6 | 13:40:09 | 2248.0727 | -1109.0717 | -1053.9082 | 0.0042 |   |
| CLOSE | SN-1 | 14:09:02 | 1626.0562 | -1848.5804 | -1406.8351 | 0.0031 |   |
| CLOSE | SN-2 | 14:10:51 | 2591.2491 | -3258.6806 | -1419.1903 | 0.0031 |   |
| CLOSE | SN-3 | 14:11:40 | 4123.5517 | -2111.8552 | -1397.6675 | 0.0060 |   |
| CLOSE | SN-4 | 14:12:37 | 3065.9735 | -664.4344 | -1386.7121 | 0.0050 |   |
| CLOSE | SN-5 | 14:13:22 | 3460.5872 | -2827.0618 | -1067.3067 | 0.0037 |   |
| CLOSE | SN-6 | 14:14:15 | 2248.0795 | -1109.0777 | -1053.9056 | 0.0043 |   |

## J2619\_settle\_P1\_0615.csv

[Open the file](inputs/J2619_settle_P1_0615.csv) · CSV table, 170 KB

| # LT-02 triggered capture export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job: J-2619  Set: AS-SHIPPED  File: SETTLE P1 |   |   |   |   |   |   |
| # Start: 2026-06-15 14:04:31  Rate: 500 Hz  Captures: 3 |   |   |   |   |   |   |
| # Units: mm | s  Frame: INSTRUMENT (no alignment applied) |   |   |   |   |   |
| # T is from start of each capture |   |   |   |   |   |   |
| # EVT: event input 1 (robot DO\[101\])  STAT: 0=ok 2=no lock |   |   |   |   |   |   |
| RUN | T | X | Y | Z | EVT | STAT |
| 1 | 0.000 | 1534.1552 | -2706.7733 | -148.4774 | 0 | 0 |
| 1 | 0.002 | 1535.6863 | -2706.9242 | -149.3378 | 0 | 0 |
| 1 | 0.004 | 1537.2183 | -2707.0820 | -150.1904 | 0 | 0 |
| 1 | 0.006 | 1538.7627 | -2707.2393 | -151.0508 | 0 | 0 |
| 1 | 0.008 | 1540.3044 | -2707.4057 | -151.9222 | 0 | 0 |
| 1 | 0.010 | 1541.8449 | -2707.5633 | -152.7952 | 0 | 0 |
| 1 | 0.012 | 1543.3923 | -2707.7252 | -153.6786 | 0 | 0 |
| 1 | 0.014 | 1544.9402 | -2707.8923 | -154.5645 | 0 | 0 |
| 1 | 0.016 | 1546.4916 | -2708.0542 | -155.4495 | 0 | 0 |
| 1 | 0.018 | 1548.0451 | -2708.2133 | -156.3375 | 0 | 0 |
| 1 | 0.020 | 1549.6000 | -2708.3805 | -157.2435 | 0 | 0 |
| 1 | 0.022 | 1551.1602 | -2708.5380 | -158.1407 | 0 | 0 |
| 1 | 0.024 | 1552.7186 | -2708.6997 | -159.0586 | 0 | 0 |
| 1 | 0.026 | 1554.2780 | -2708.8647 | -159.9701 | 0 | 0 |
| 1 | 0.028 | 1555.8488 | -2709.0281 | -160.8926 | 0 | 0 |
| 1 | 0.030 | 1557.4188 | -2709.1825 | -161.8234 | 0 | 0 |
| 1 | 0.032 | 1558.9866 | -2709.3563 | -162.7558 | 0 | 0 |
| 1 | 0.034 | 1560.5571 | -2709.5174 | -163.6925 | 0 | 0 |
| 1 | 0.036 | 1562.1266 | -2709.6858 | -164.6374 | 0 | 0 |
| 1 | 0.038 | 1563.7122 | -2709.8410 | -165.5850 | 0 | 0 |
| 1 | 0.040 | 1565.2865 | -2710.0087 | -166.5401 | 0 | 0 |
| 1 | 0.042 | 1566.8672 | -2710.1715 | -167.4999 | 0 | 0 |
| 1 | 0.044 | 1568.4460 | -2710.3394 | -168.4665 | 0 | 0 |
| 1 | 0.046 | 1570.0288 | -2710.5026 | -169.4444 | 0 | 0 |
| 1 | 0.048 | 1571.6116 | -2710.6668 | -170.4156 | 0 | 0 |
| 1 | 0.050 | 1573.1975 | -2710.8303 | -171.3977 | 0 | 0 |
| 1 | 0.052 | 1574.7887 | -2710.9967 | -172.3929 | 0 | 0 |
| 1 | 0.054 | 1576.3716 | -2711.1581 | -173.3824 | 0 | 0 |
| 1 | 0.056 | 1577.9718 | -2711.3285 | -174.3856 | 0 | 0 |
| 1 | 0.058 | 1579.5575 | -2711.4853 | -175.3940 | 0 | 0 |
| 1 | 0.060 | 1581.1480 | -2711.6547 | -176.4116 | 0 | 0 |
| 1 | 0.062 | 1582.7486 | -2711.8167 | -177.4327 | 0 | 0 |
| 1 | 0.064 | 1584.3354 | -2711.9834 | -178.4460 | 0 | 0 |
| 1 | 0.066 | 1585.9356 | -2712.1507 | -179.4882 | 0 | 0 |
| 1 | 0.068 | 1587.5278 | -2712.3115 | -180.5231 | 0 | 0 |
| 1 | 0.070 | 1589.1343 | -2712.4732 | -181.5616 | 0 | 0 |
| 1 | 0.072 | 1590.7327 | -2712.6425 | -182.6123 | 0 | 0 |
| 1 | 0.074 | 1592.3270 | -2712.8013 | -183.6720 | 0 | 0 |
| 1 | 0.076 | 1593.9283 | -2712.9690 | -184.7325 | 0 | 0 |
| 1 | 0.078 | 1595.5332 | -2713.1399 | -185.8030 | 0 | 0 |
| 1 | 0.080 | 1597.1360 | -2713.3061 | -186.8714 | 0 | 0 |
| 1 | 0.082 | 1598.7349 | -2713.4687 | -187.9494 | 0 | 0 |
| 1 | 0.084 | 1600.3410 | -2713.6337 | -189.0359 | 0 | 0 |
| 1 | 0.086 | 1601.9458 | -2713.7995 | -190.1256 | 0 | 0 |
| 1 | 0.088 | 1603.5529 | -2713.9600 | -191.2214 | 0 | 0 |
| 1 | 0.090 | 1605.1459 | -2714.1311 | -192.3255 | 0 | 0 |
| 1 | 0.092 | 1606.7534 | -2714.2960 | -193.4244 | 0 | 0 |
| 1 | 0.094 | 1608.3628 | -2714.4640 | -194.5353 | 0 | 0 |
| 1 | 0.096 | 1609.9630 | -2714.6292 | -195.6660 | 0 | 0 |
| 1 | 0.098 | 1611.5757 | -2714.7891 | -196.7902 | 0 | 0 |
| 1 | 0.100 | 1613.1749 | -2714.9562 | -197.9124 | 0 | 0 |
| 1 | 0.102 | 1614.7812 | -2715.1189 | -199.0631 | 0 | 0 |
| 1 | 0.104 | 1616.3843 | -2715.2846 | -200.1963 | 0 | 0 |

… (3,889 more rows in the original file)

## J2619\_stream\_5pt\_0615.csv

[Open the file](inputs/J2619_stream_5pt_0615.csv) · CSV table, 1.2 MB

| # LT-02 continuous point export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Job: J-2619  Set: AS-SHIPPED  File: 5PT |   |   |   |   |   |   |
| # Start: 2026-06-15 13:47:08  Rate: 50 Hz |   |   |   |   |   |   |
| # Units: mm | s  Frame: INSTRUMENT (no alignment applied) |   |   |   |   |   |
| # Target: SMR 1.5 in | TCP post |   |   |   |   |   |
| # EVT: event input 1 (robot DO\[101\])  STAT: 0=ok 2=no lock |   |   |   |   |   |   |
| N | T | X | Y | Z | EVT | STAT |
| 1 | 0.00 | 1895.5243 | -2743.5356 | -432.0234 | 0 | 0 |
| 2 | 0.02 | 1895.5278 | -2743.5331 | -432.0092 | 0 | 0 |
| 3 | 0.04 | 1895.5217 | -2743.5213 | -432.0145 | 0 | 0 |
| 4 | 0.06 | 1895.5131 | -2743.5215 | -432.0080 | 0 | 0 |
| 5 | 0.08 | 1895.5107 | -2743.5158 | -432.0125 | 0 | 0 |
| 6 | 0.10 | 1895.5135 | -2743.5261 | -432.0173 | 0 | 0 |
| 7 | 0.12 | 1895.5178 | -2743.5224 | -432.0183 | 0 | 0 |
| 8 | 0.14 | 1895.5088 | -2743.5235 | -432.0169 | 0 | 0 |
| 9 | 0.16 | 1895.5147 | -2743.5360 | -431.9950 | 0 | 0 |
| 10 | 0.18 | 1895.5072 | -2743.5341 | -432.0094 | 0 | 0 |
| 11 | 0.20 | 1895.5238 | -2743.5334 | -432.0166 | 0 | 0 |
| 12 | 0.22 | 1895.5222 | -2743.5177 | -432.0006 | 0 | 0 |
| 13 | 0.24 | 1895.5176 | -2743.5247 | -432.0185 | 0 | 0 |
| 14 | 0.26 | 1895.5103 | -2743.5169 | -432.0140 | 0 | 0 |
| 15 | 0.28 | 1895.5069 | -2743.5084 | -432.0118 | 0 | 0 |
| 16 | 0.30 | 1895.5250 | -2743.5267 | -432.0222 | 0 | 0 |
| 17 | 0.32 | 1895.5169 | -2743.5241 | -432.0216 | 0 | 0 |
| 18 | 0.34 | 1895.5122 | -2743.5207 | -432.0093 | 0 | 0 |
| 19 | 0.36 | 1895.5089 | -2743.5290 | -432.0154 | 0 | 0 |
| 20 | 0.38 | 1895.5139 | -2743.5419 | -432.0168 | 0 | 0 |
| 21 | 0.40 | 1895.5216 | -2743.5195 | -432.0105 | 0 | 0 |
| 22 | 0.42 | 1895.5194 | -2743.5217 | -432.0155 | 0 | 0 |
| 23 | 0.44 | 1895.5205 | -2743.5239 | -432.0055 | 0 | 0 |
| 24 | 0.46 | 1895.5181 | -2743.5295 | -432.0062 | 0 | 0 |
| 25 | 0.48 | 1895.5235 | -2743.5288 | -432.0063 | 0 | 0 |
| 26 | 0.50 | 1895.5002 | -2743.5299 | -432.0115 | 0 | 0 |
| 27 | 0.52 | 1895.5099 | -2743.5117 | -432.0113 | 0 | 0 |
| 28 | 0.54 | 1895.5102 | -2743.5321 | -432.0096 | 0 | 0 |
| 29 | 0.56 | 1895.5178 | -2743.5224 | -431.9933 | 0 | 0 |
| 30 | 0.58 | 1895.5206 | -2743.5328 | -432.0181 | 0 | 0 |
| 31 | 0.60 | 1895.5159 | -2743.5304 | -432.0065 | 0 | 0 |
| 32 | 0.62 | 1895.5192 | -2743.5152 | -432.0038 | 0 | 0 |
| 33 | 0.64 | 1895.5008 | -2743.5056 | -432.0058 | 0 | 0 |
| 34 | 0.66 | 1895.5284 | -2743.5182 | -432.0137 | 0 | 0 |
| 35 | 0.68 | 1895.5128 | -2743.5232 | -432.0085 | 0 | 0 |
| 36 | 0.70 | 1895.5192 | -2743.5093 | -432.0057 | 0 | 0 |
| 37 | 0.72 | 1895.5170 | -2743.5301 | -432.0140 | 0 | 0 |
| 38 | 0.74 | 1895.5140 | -2743.5289 | -431.9976 | 0 | 0 |
| 39 | 0.76 | 1895.5276 | -2743.5271 | -432.0221 | 0 | 0 |
| 40 | 0.78 | 1895.5350 | -2743.5307 | -432.0173 | 0 | 0 |
| 41 | 0.80 | 1895.5315 | -2743.5263 | -432.0139 | 0 | 0 |
| 42 | 0.82 | 1895.5090 | -2743.5323 | -432.0176 | 0 | 0 |
| 43 | 0.84 | 1895.5156 | -2743.5140 | -432.0058 | 0 | 0 |
| 44 | 0.86 | 1895.5297 | -2743.5102 | -432.0041 | 0 | 0 |
| 45 | 0.88 | 1895.5106 | -2743.5185 | -432.0042 | 0 | 0 |
| 46 | 0.90 | 1895.5095 | -2743.5347 | -431.9942 | 0 | 0 |
| 47 | 0.92 | 1895.5277 | -2743.5284 | -432.0050 | 0 | 0 |
| 48 | 0.94 | 1895.5174 | -2743.5287 | -432.0110 | 0 | 0 |
| 49 | 0.96 | 1895.5300 | -2743.5195 | -432.0153 | 0 | 0 |
| 50 | 0.98 | 1895.5067 | -2743.5375 | -432.0182 | 0 | 0 |
| 51 | 1.00 | 1895.5333 | -2743.5194 | -432.0120 | 0 | 0 |
| 52 | 1.02 | 1895.5146 | -2743.5220 | -432.0094 | 0 | 0 |
| 53 | 1.04 | 1895.5277 | -2743.5226 | -432.0180 | 0 | 0 |

… (27,097 more rows in the original file)

## J2619\_traveler.xlsx

[Open the file](inputs/J2619_traveler.xlsx) · Excel workbook, 9 KB

**Sheet: Traveler**

| Craighead Robot Rebuild - Job Traveler J-2619 |   |   |   |   |
|---|---|---|---|---|
| Customer | Black River Stamping Co., Pocahontas, AR |   |   |   |
| Customer PO | BRS-40882 |   |   |   |
| Robot | FANUC M-710iC/50, 6 axis, floor mount |   |   |   |
| Robot s/n | F-128846   (mfg 2011-03) |   |   |   |
| Controller | R-30iA, s/n E11-30572, returned with arm |   |   |   |
| Rated payload | 50 kg |   |   |   |
| Hours at receipt | 41,870 servo-on |   |   |   |
| Application | Press 6 unload, blank pick to pin nest |   |   |   |
| Received | 2026-04-13 |   |   |   |
| Ship | 2026-06-18, customer truck |   |   |   |
| Date | Op | Work performed | Parts | By |
| 2026-04-13 | 10 | Receive, photo, backup on file. Arm dirty, J3 grease black. |   | LD |
| 2026-04-14 | 20 | As-received test per WI-07, stand 2. See F-07 dated 04-14. |   | JH |
| 2026-04-16 | 30 | Teardown. J3 reducer worn, backlash at wrist end by hand. J2 reducer OK but past hours. J5/J6 wrist gears marked. |   | WG |
| 2026-05-05 | 40 | J2 and J3 reducers replaced. J3 motor pinion replaced w/ reducer. | RV kit J2, J3 | WG |
| 2026-05-12 | 50 | Wrist unit rebuilt: gears, bearings, seals. Shimmed. | Wrist kit | WG |
| 2026-05-14 | 60 | J1 regreased, backlash within limit, not opened. | Grease | LD |
| 2026-05-20 | 70 | New RCC cable set, batteries, balancer inspected. | Cable set | LD |
| 2026-05-27 | 80 | Paint. Robot yellow, base black. |   | LD |
| 2026-06-03 | 90 | All six axes mastered by fixture. Prior master counts saved to job folder, not reused. |   | WG |
| 2026-06-08 | 100 | Run-in 40 hr at 50 kg. No alarms. Temps normal. |   | JH |
| 2026-06-15 | 110 | Final performance test per WI-07, stand 2. See Test log tab. |   | JH |
|   | 120 | F-07 as-shipped data sheet |   | RB |
|   | 130 | Crate and load |   |   |

**Sheet: Test log**

| Final performance test log - J-2619 - 2026-06-15 - stand 2 - J. Hollis |   |
|---|---|
| Fixture | 50 kg test weight WT-50B, SMR post on TCP. Same fixture, post and UT1 as 04-14 |
| Tracker | LT-02, cal due 2026-11-30 |
| Program | F07\_5PT, same points as 04-14. R\[10\] = 30 at start |
| Speed | 100% J, override 100% |
| Warm-up | 60 min running F07\_5PT, 12:30 to 13:30 |
| Air temp | 22.1 C at 13:35, 22.6 C at 14:15 |
| Time | Note |
| 13:35 | Opening nests. SN-3 had grit in it, wiped and reshot. |
| 13:47 | Started 5 pt stream. |
| 13:52 | Lost beam in cycle 17 at P3, forklift parked in the line of sight. Tracker picked the SMR back up before P1. Robot never stopped. Bumped R\[10\] to 31 so there is a make-up cycle on the end. |
| 13:56 | 5 pt done, 31 cycles on the counter. |
| 14:04 | Settle captures, P2 to P1, 3 runs at 500 Hz. DO\[101\] comes on same as in the 5 pt program, as soon as the FINE move completes. |
| 14:09 | Closing nests. |
| 14:20 | Files pulled to job folder. Robot parked at zero, marks lined up. |

**Sheet: Stand 2 nests**

| Stand 2 SMR nests - M-710iC riser |   |   |   |   |
|---|---|---|---|---|
| Robot WORLD frame, mm (Z0 at J2 axis, 565 mm above mounting face). Surveyed 2026-01-22, next due 2027-01. |   |   |   |   |
| Nest | X | Y | Z | Location |
| SN-1 | 912.418 | -861.207 | -1083.55 | floor plate, front right |
| SN-2 | 1038.87 | 842.953 | -1084.11 | floor plate, front left |
| SN-3 | -874.231 | 903.64 | -1082.92 | floor plate, rear left |
| SN-4 | -951.772 | -887.315 | -1083.75 | floor plate, rear right |
| SN-5 | 86.54 | 1046.38 | -741.26 | post, left side |
| SN-6 | -38.917 | -1052.66 | -742.035 | post, right side |

## WI-07\_Performance\_Test\_RevE.docx

[Open the file](inputs/WI-07_Performance_Test_RevE.docx) · Word document, 38 KB

#### WI-07 Performance Test, As-Received and As-Shipped

Every rebuilt arm is tested twice on the same stand, with the same points and fixture: once as it came in and once before it ships. Method follows ISO 9283:1998, position only. Orientation is not measured.

##### 1. Setup

- Rated payload, 100% joint speed, 60 min warm-up.

- SMR on the TCP post. UT1 is the SMR center. Points are commanded in WORLD (UF 0).

- Five poses in the test cube, P1 at center. Order each cycle P5, P4, P3, P2, P1. 30 good cycles.

- DO\[101\] is on from completion of the FINE move until just before the next move. It is wired to tracker event input 1.

- Shoot all stand nests before (OPEN) and after (CLOSE) the run.

##### 2. Alignment

- Fit tracker to robot WORLD with the OPEN nests. Rigid fit, all six nests, scale held at 1.

- Fit RMS (3D) 0.030 mm or less.

- CLOSE is a check only: no nest may move more than 0.050 mm from OPEN in the tracker frame.

##### 3. Data reduction

- Attained position = mean of the samples from 1.0 s to 1.5 s after the DO\[101\] rising edge.

- If the tracker loses lock during a cycle, the whole cycle is void at all five poses. Run a make-up cycle. Report on 30.

- Pose accuracy AP (7.2.1): distance from the commanded point to the barycenter of the 30 attained positions. Give the X, Y, Z deviations too, attained minus commanded.

- Pose repeatability RP (7.2.2): mean of the distances to the barycenter plus 3 S, n-1.

- Distance accuracy AD and repeatability RD (7.3), P2 to P4: mean attained distance minus commanded, and 3 S.

- Stabilization time (7.4) and overshoot (7.5) at P1, three runs, report the mean. Limit band is the RP limit for the class, as a 3D distance from that run's attained position. Time runs from first entry into the band until the arm is in the band to stay. Overshoot is the largest distance after first entry.

##### 4. Limits

| **Class** | **Payload**  | **AP, mm** | **RP, mm** | **AD, mm** | **RD, mm** | **Stabilization, s** | **Overshoot, mm** |
|-----------|--------------|------------|------------|------------|------------|----------------------|-------------------|
| A         | up to 20 kg  | 0.60       | 0.05       | ±0.50      | ±0.10      | 0.40                 | 0.40              |
| B         | 21 to 80 kg  | 0.80       | 0.07       | ±0.60      | ±0.12      | 0.50                 | 0.50              |
| C         | 81 to 250 kg | 1.20       | 0.20       | ±1.00      | ±0.30      | 0.80                 | 0.80              |
| D         | over 250 kg  | 1.80       | 0.30       | ±1.50      | ±0.45      | 1.20                 | 1.20              |

AP and RP limits apply at each of the five poses. An arm ships only when every line passes.

##### 5. Records

- F-07 data sheet, PDF, ships with the robot. Carries: job, robot and test conditions; alignment check; AP with X, Y, Z deviations and RP for each pose; AD and RD; stabilization and overshoot; limits and pass/fail; at least one plot of the attained positions; remarks; disposition. The as-shipped sheet shows the as-received figures beside the as-shipped ones. Two pages at most.

- Calculation workbook, Excel, stays in the job folder. Carries: nest fit with transform and residuals; the 150 attained positions in WORLD; voided data identified; results worked from the positions with live formulas; settle results by run.

- Positions and deviations to 0.001 mm, times to 0.01 s.

- The engineer signs "Analyzed by". Quality signs the release after reading the sheet.

##### Revisions

| **Rev** | **Date**   | **Change**                                                | **By**      |
|---------|------------|-----------------------------------------------------------|-------------|
| C       | 2021-03-22 | Event input from DO\[101\]. Manual dwell picking removed. | K. Castillo |
| D       | 2023-06-12 | AD/RD added. Stand 2 nests on posts SN-5, SN-6.           | K. Castillo |
| E       | 2025-09-08 | Settle test to 500 Hz. Class A limits revised.            | K. Castillo |
