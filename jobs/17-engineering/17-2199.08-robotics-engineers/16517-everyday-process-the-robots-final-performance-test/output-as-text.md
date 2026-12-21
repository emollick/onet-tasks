# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## J2619\_F-07\_as-shipped\_2026-06-15.pdf

[Open the file](output/J2619_F-07_as-shipped_2026-06-15.pdf) · PDF, 331 KB

```
--- page 1 of 2 ---
F-07 As-shipped   J-2619   M-710iC/50 s/n F-128846   PO BRS-40882
Page 1 of 2
F-07 Performance Data Sheet: AS-SHIPPED
Craighead Robot Rebuild, Jonesboro, AR. As-received figures shown beside as-shipped.
Job
J-2619
Customer
Black River Stamping Co., PO BRS-40882
Robot
FANUC M-710iC/50
Robot s/n
F-128846
Tested
2026-06-15, stand 2, J. Hollis
Conditions
50 kg, 100% J, 60 min warm-up, 22.1 to 22.6 C
Tracker
LT-02, cal due 2026-11-30
Method
WI-07 Rev E (ISO 9283, position only), class B
Alignment: 6 nests, fit RMS 0.014 mm (limit 0.030), PASS. Closing check, largest movement 0.024 mm (limit 0.050), PASS.
As-received: 0.014 and 0.020 mm.
Cycles: 31 run, 30 reported. Cycle 17 is void at all five poses because a forklift blocked the tracker beam. The robot did not stop.
Cycle 31 is the make-up. As-received: 30 cycles, none void.
Pose accuracy (AP) and repeatability (RP), mm, robot WORLD
Pose
Commanded
As-received, 2026-04-14
As-shipped, 2026-06-15
X, Y, Z
dX
dY
dZ
AP
RP
AP / RP
dX
dY
dZ
AP
RP
AP / RP
P1
1250, 0, -100
+0.013
-1.049
-1.451
1.790
0.146
Fail / Fail
+0.065
+0.149
+0.266
0.312
0.044
Pass / Pass
P2
1650, -400, 300
+0.311
-1.761
-1.978
2.666
0.169
Fail / Fail
+0.116
+0.423
+0.173
0.471
0.049
Pass / Pass
P3
1650, 400, 300
+0.681
-1.163
-2.053
2.456
0.157
Fail / Fail
-0.239
+0.408
+0.128
0.490
0.054
Pass / Pass
P4
850, 400, -500
-0.067
-1.216
-0.739
1.424
0.141
Fail / Fail
+0.079
+0.080
+0.222
0.249
0.043
Pass / Pass
P5
850, -400, -500
-1.071
-0.606
-0.754
1.444
0.123
Fail / Fail
+0.057
+0.047
+0.177
0.191
0.049
Pass / Pass
Limit
0.80
0.07
0.80
0.07
dX, dY, dZ = attained barycenter minus commanded. AP = distance from commanded point. RP = spread of 30 returns (mean + 3 S).
Distance (P2 to P4) and settling (P1)
Characteristic
As-received
Result
As-shipped
Result
Limit
Distance accuracy AD, mm
-0.181
Pass
-0.204
Pass
±0.60
Distance repeatability RD, mm
±0.141
Fail
±0.038
Pass
±0.12
Stabilization time, s (band 0.07 mm)*
0.62
Fail
0.40
Pass
0.50
Overshoot, mm
0.577
Fail
0.373
Pass
0.50
*Mean of three runs. This clock starts when the arm first enters the band, just before the FINE move completes. For the gripper timer use Remark 2.
Attained positions about the barycenter, X-Z. Red circle = 0.07 mm. Both rows ±0.20 mm.
As-received, 2026-04-14
As-shipped, 2026-06-15

--- page 2 of 2 ---
F-07 As-shipped   J-2619   M-710iC/50 s/n F-128846   PO BRS-40882
Page 2 of 2
Remarks
1. Can you load the old programs and run?
Load them, but touch up the points before you run parts. Schedule the time. Sent to the same five test points, the arm now stops
1.6 to 3.1 mm from where it stopped in April. That is 1.2 to 2.2 mm sideways (level, any direction) and 0.9 to 2.2 mm higher. Your nest
gives about 1 mm.
Test point
P1
P2
P3
P4
P5
Moved sideways, mm
1.2
2.2
1.8
1.3
1.3
Moved up, mm
1.7
2.2
2.2
1.0
0.9
Total, mm
2.1
3.1
2.8
1.6
1.6
• Why: your points were right for where the worn arm really went, up to 2.7 mm off the programmed point. The rebuilt arm goes within
0.5 mm of it, so the old points now miss.
• The move is different at each point. One offset for the whole program will not fix it: it would still leave up to 1.5 mm.
• Touch up every pick and place point with the gripper on, at low speed. Check the approach points for clearance. We did not
measure your Press 6 points, so expect a move of this size, not these exact numbers.
• Load the program files only. Do not restore the full backup or the old mastering file (SYSMAST.SV). All six axes were
remastered here on 2026-06-03. The old mastering would throw the arm off again.
• Once touched up, the arm comes back to the same spot within 0.054 mm at the worst test point. In April it was 0.169 mm.
2. Is 0.25 s still enough for the gripper?
No. Set it to 0.45 s. At 0.25 s the arm is only passing through your 0.07 mm. It swings back out to 0.11 to 0.12 mm before it settles. It
is inside to stay 0.38 s after the FINE move completes (slowest of three runs).
• Why not 0.38 or 0.40 s: one more swing, at about 0.44 s, reaches 0.062 to 0.068 mm. That is just inside 0.07 with nothing to spare.
From 0.45 s on, the arm stays within 0.050 mm.
• This adds 0.20 s to each pick.
• Measured at P1 with 50 kg at 100% speed. Your pick point, gripper weight and stand may settle differently, so watch the first picks
at 0.45 s before you run at rate.
• The worn arm settled slower: 0.62 s in April against 0.40 s now, both on the stabilization clock on page 1.
3. Test notes
AD moved from -0.181 to -0.204 mm, well inside ±0.60. Every other AP, RP, distance and settling figure improved. Nest SN-3 had grit
in it at the opening shots. It was wiped and reshot, and the reshoot is used. Work done: J2 and J3 reducers, wrist rebuild, new cable
set, all six axes remastered.
Disposition
All lines pass, class B. Fit to ship on Quality release.
Analyzed by
R. Bell
2026-06-16
Quality
```

## J2619\_F-07\_calc\_as-shipped\_2026-06-15.xlsx

[Open the file](output/J2619_F-07_calc_as-shipped_2026-06-15.xlsx) · Excel workbook, 727 KB

**Sheet: Summary**

| J-2619 performance test calculation, as-shipped, 2026-06-15 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FANUC M-710iC/50 s/n F-128846. WI-07 Rev E, class B. Backs up the as-shipped F-07 data sheet. Not for the crate. |   |   |   |   |   |   |   |
| Line | As-received 04-14 | Result | As-shipped 06-15 | Limit | Result | Tabs |   |
| AP P1, mm | 1.79 | FAIL | 0.312 | 0.8 | PASS | Inputs | Limits, commanded points, April figures |
| AP P2, mm | 2.666 | FAIL | 0.4712 | 0.8 | PASS | Nests | Nest shots, transform, residuals, closing check |
| AP P3, mm | 2.456 | FAIL | 0.4901 | 0.8 | PASS | Nest\_solver | Rotation solved with live formulas |
| AP P4, mm | 1.424 | FAIL | 0.2489 | 0.8 | PASS | Moves\_155 | All 31 cycles in time order, cycle 17 marked void |
| AP P5, mm | 1.444 | FAIL | 0.1914 | 0.8 | PASS | Attained\_150 | The 150 positions in WORLD |
| RP P1, mm | 0.146 | FAIL | 0.0435 | 0.07 | PASS | AP\_RP, AD\_RD | Results from the 150 positions |
| RP P2, mm | 0.169 | FAIL | 0.0491 | 0.07 | PASS | Settle | Stabilization and overshoot by run |
| RP P3, mm | 0.157 | FAIL | 0.0542 | 0.07 | PASS | Customer\_Q | Numbers behind the two answers in the remarks |
| RP P4, mm | 0.141 | FAIL | 0.0428 | 0.07 | PASS | Raw\_5pt, Raw\_settle | Tracker samples used |
| RP P5, mm | 0.123 | FAIL | 0.0495 | 0.07 | PASS |   |   |
| AD, mm (limit ±) | -0.181 | PASS | -0.2045 | 0.6 | PASS | Data notes |   |
| RD, mm (both ±) | 0.141 | FAIL | 0.038 | 0.12 | PASS | Cycle 17 void at all five poses: beam blocked 289.54 to 295.12 s. Cycle 31 is the make-up. |   |
| Stabilization, s | 0.62 | FAIL | 0.3993 | 0.5 | PASS | SN-3 opening shot 13:36:50 not used (grit). Reshoot 13:37:41 used. |   |
| Overshoot, mm | 0.577 | FAIL | 0.3734 | 0.5 | PASS | Window selection (1.0 to 1.5 s after DO\[101\] on, both ends included, 26 samples) was made from the CSV; the samples are on Raw\_5pt. |   |
| Nest fit RMS, mm | 0.014 | PASS | 0.0144 | 0.03 | PASS | As-received figures are the rounded values on the April F-07. |   |
| Largest nest move, mm | 0.02 | PASS | 0.0242 | 0.05 | PASS | Blue = typed or tracker input. Black = formula. Green fill = result. |   |
| Good cycles reported | 30 |   | 30 | 30 | PASS |   |   |
| All lines |   |   | ALL PASS |   |   |   |   |

**Sheet: Inputs**

| Inputs: job, limits, commanded points, as-received figures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = typed from source. Everything else in this workbook is a formula or tracker data. |   |   |   |   |   |   |   |
| Job and test |   |   |   |   |   |   |   |
| Job | J-2619 |   |   |   |   |   |   |
| Customer | Black River Stamping Co., PO BRS-40882 |   |   |   |   |   |   |
| Robot | FANUC M-710iC/50 |   |   |   |   |   |   |
| Robot s/n | F-128846 |   |   |   |   |   |   |
| Tested | 2026-06-15, stand 2, J. Hollis |   |   |   |   |   |   |
| Conditions | 50 kg, 100% J, 60 min warm-up, 22.1 to 22.6 C |   |   |   |   |   |   |
| Tracker | LT-02, cal due 2026-11-30 |   |   |   |   |   |   |
| Method | WI-07 Rev E (ISO 9283, position only) |   |   |   |   |   |   |
| Limits, WI-07 section 4 |   |   |   |   |   |   |   |
| Class | Payload | AP, mm | RP, mm | AD, mm (±) | RD, mm (±) | Stabilization, s | Overshoot, mm |
| A | up to 20 kg | 0.6 | 0.05 | 0.5 | 0.1 | 0.4 | 0.4 |
| B | 21 to 80 kg | 0.8 | 0.07 | 0.6 | 0.12 | 0.5 | 0.5 |
| C | 81 to 250 kg | 1.2 | 0.2 | 1 | 0.3 | 0.8 | 0.8 |
| D | over 250 kg | 1.8 | 0.3 | 1.5 | 0.45 | 1.2 | 1.2 |
| Class for 50 kg | B |   |   |   |   |   |   |
| Limits used | class B | 0.8 | 0.07 | 0.6 | 0.12 | 0.5 | 0.5 |
| Fit RMS limit, mm | 0.03 |   |   |   |   |   |   |
| Nest movement limit, mm | 0.05 |   |   |   |   |   |   |
| Commanded points, WORLD, mm (F07\_5PT.LS, same points as 04-14) |   |   |   |   |   |   |   |
| Pose | X | Y | Z |   |   |   |   |
| P1 | 1250 | 0 | -100 |   |   |   |   |
| P2 | 1650 | -400 | 300 |   |   |   |   |
| P3 | 1650 | 400 | 300 |   |   |   |   |
| P4 | 850 | 400 | -500 |   |   |   |   |
| P5 | 850 | -400 | -500 |   |   |   |   |
| As-received figures, from F-07 dated 2026-04-14 |   |   |   |   |   |   |   |
| Pose | dX | dY | dZ | AP | RP |   |   |
| P1 | 0.013 | -1.049 | -1.451 | 1.79 | 0.146 |   |   |
| P2 | 0.311 | -1.761 | -1.978 | 2.666 | 0.169 |   |   |
| P3 | 0.681 | -1.163 | -2.053 | 2.456 | 0.157 |   |   |
| P4 | -0.067 | -1.216 | -0.739 | 1.424 | 0.141 |   |   |
| P5 | -1.071 | -0.606 | -0.754 | 1.444 | 0.123 |   |   |
| AD, mm | -0.181 |   |   |   |   |   |   |
| RD, mm (±) | 0.141 |   |   |   |   |   |   |
| Stabilization, s | 0.62 |   |   |   |   |   |   |
| Overshoot, mm | 0.577 |   |   |   |   |   |   |
| Fit RMS, mm | 0.014 |   |   |   |   |   |   |
| Largest nest move, mm | 0.02 |   |   |   |   |   |   |

**Sheet: Nests**

| Nest fit: tracker (INSTRUMENT) to robot WORLD |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rigid least-squares fit, OPEN shots, all six nests, scale 1. The rotation is solved live on the Nest\_solver tab. |   |   |   |   |   |   |   |   |   |   |   |
| Nest coordinates, mm |   |   |   |   |   |   |   |   |   |   |   |
| Nest | WORLD X | WORLD Y | WORLD Z | OPEN X | OPEN Y | OPEN Z | OPEN rms | CLOSE X | CLOSE Y | CLOSE Z | CLOSE rms |
| SN-1 | 912.418 | -861.207 | -1083.55 | 1626.04 | -1848.57 | -1406.84 | 0.0054 | 1626.06 | -1848.58 | -1406.84 | 0.0031 |
| SN-2 | 1038.87 | 842.953 | -1084.11 | 2591.25 | -3258.68 | -1419.19 | 0.0054 | 2591.25 | -3258.68 | -1419.19 | 0.0031 |
| SN-3 | -874.231 | 903.64 | -1082.92 | 4123.54 | -2111.85 | -1397.67 | 0.0039 | 4123.55 | -2111.86 | -1397.67 | 0.006 |
| SN-4 | -951.772 | -887.315 | -1083.75 | 3065.97 | -664.444 | -1386.71 | 0.0032 | 3065.97 | -664.434 | -1386.71 | 0.005 |
| SN-5 | 86.54 | 1046.38 | -741.26 | 3460.58 | -2827.07 | -1067.31 | 0.0042 | 3460.59 | -2827.06 | -1067.31 | 0.0037 |
| SN-6 | -38.917 | -1052.66 | -742.035 | 2248.07 | -1109.07 | -1053.91 | 0.0042 | 2248.08 | -1109.08 | -1053.91 | 0.0043 |
| Centroid | 28.8173 | -1.3685 | -969.603 | 2852.58 | -1969.95 | -1288.61 |   |   |   |   |   |
| SN-3 NOT USED |   |   |   | 4123.6 | -2111.9 | -1397.58 | 0.0045 | 13:36:50 shot, grit in nest. Wiped and reshot 13:37:41; the reshoot is in the fit. |   |   |   |
| Transform: WORLD = R x tracker + t |   |   |   |   |   |   |   |   |   |   |   |
|   | R col 1 | R col 2 | R col 3 | t, mm |   | det R | 1 |   |   |   |   |
| X | -0.7811 | -0.6243 | -0.0108 | 1013.41 |   | last change | 0 |   |   |   |   |
| Y | 0.6243 | -0.7811 | -0.0061 | -3328.99 |   |   |   |   |   |   |   |
| Z | -0.0046 | -0.0115 | 0.9999 | 309.419 |   |   |   |   |   |   |   |
| Residuals, fitted minus surveyed WORLD, and closing check |   |   |   |   |   |   |   |   |   |   |   |
| Nest | Fit X | Fit Y | Fit Z | res X | res Y | res Z | res 3D | CLOSE-OPEN X | CLOSE-OPEN Y | CLOSE-OPEN Z | Moved, 3D |
| SN-1 | 912.433 | -861.222 | -1083.54 | 0.0145 | -0.0152 | 0.0081 | 0.0225 | 0.0181 | -0.0131 | 0.0092 | 0.0242 |
| SN-2 | 1038.86 | 842.955 | -1084.11 | -0.0045 | 0.0021 | -0.0034 | 0.006 | 0.0017 | 0.0013 | 0.0039 | 0.0044 |
| SN-3 | -874.232 | 903.645 | -1082.91 | -0.0006 | 0.0054 | 0.0042 | 0.0068 | 0.0101 | -0.0041 | -0.0005 | 0.0109 |
| SN-4 | -951.777 | -887.318 | -1083.74 | -0.0051 | -0.0028 | 0.0022 | 0.0062 | 0.0029 | 0.0099 | 0 | 0.0103 |
| SN-5 | 86.5382 | 1046.4 | -741.26 | -0.0018 | 0.0199 | -0 | 0.0199 | 0.0066 | 0.0035 | 0.0019 | 0.0077 |
| SN-6 | -38.9194 | -1052.67 | -742.046 | -0.0024 | -0.0094 | -0.0111 | 0.0147 | 0.0068 | -0.006 | 0.0026 | 0.0094 |
| Fit RMS (3D) | 0.0144 | 0.03 | PASS |   |   |   |   |   |   |   |   |
| Largest move | 0.0242 | 0.05 | PASS |   |   |   |   |   |   |   |   |

**Sheet: Nest\_solver**

| Nest rotation solver |   |   |   |   |   |
|---|---|---|---|---|---|
| M = sum of (WORLD - centroid)(tracker - centroid)T. R is the nearest rotation to M, by Newton iteration X = (X + inverse-transpose of X)/2. |   |   |   |   |   |
| M | -2,628,678.87 | -2,454,235.51 | -44810 | det M | 2.92792960966954e+18 |
|   | 3,067,706.35 | -4,280,583.94 | -35249.2 |   |   |
|   | 2576.96 | 990.78 | 155924 |   |   |
| Iteration 0 | -1.8375 | -1.7155 | -0.0313 | det | 1 |
|   | 2.1443 | -2.9921 | -0.0246 |   |   |
|   | 0.0018 | 0.0007 | 0.109 |   |   |
| Iteration 1 | -1.0818 | -0.9746 | -0.0122 | det | 13.2932 |
|   | 1.1656 | -1.5962 | -0.0132 | change | 4.9585 |
|   | -0.0248 | -0.0559 | 4.6428 |   |   |
| Iteration 2 | -0.8197 | -0.6909 | -0.0101 | det | 3.2294 |
|   | 0.7531 | -0.987 | -0.008 | change | 2.3647 |
|   | -0.0127 | -0.029 | 2.4291 |   |   |
| Iteration 3 | -0.7811 | -0.6286 | -0.0103 | det | 1.458 |
|   | 0.6364 | -0.8018 | -0.0063 | change | 1.0349 |
|   | -0.007 | -0.0167 | 1.4203 |   |   |
| Iteration 4 | -0.7811 | -0.6243 | -0.0107 | det | 1.0625 |
|   | 0.6245 | -0.7814 | -0.0061 | change | 0.359 |
|   | -0.005 | -0.0123 | 1.0621 |   |   |
| Iteration 5 | -0.7811 | -0.6243 | -0.0108 | det | 1.0018 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0.0604 |
|   | -0.0046 | -0.0116 | 1.0017 |   |   |
| Iteration 6 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0.0018 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 7 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 8 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 9 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 10 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 11 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |
| Iteration 12 | -0.7811 | -0.6243 | -0.0108 | det | 1 |
|   | 0.6243 | -0.7811 | -0.0061 | change | 0 |
|   | -0.0046 | -0.0115 | 0.9999 |   |   |

**Sheet: Moves\_155**

| All 155 stops, time order, with voided data marked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tracker mean = average of the 26 window samples on Raw\_5pt. A cycle with any no-lock sample is void at all five poses (WI-07 section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Pose | DO on, s | No-lock samples in move | Status | Good cycle no. | Key | Tracker X | Tracker Y | Tracker Z | WORLD X | WORLD Y | WORLD Z | Stops used | 150 |
| 1 | P5 | 4.38 | 0 | used | 1 | P5-1 | 1960.04 | -2176.68 | -825.299 | 850.057 | -399.952 | -499.809 | Stops void | 5 |
| 1 | P4 | 7.84 | 0 | used | 1 | P4-1 | 2459.52 | -2801.63 | -830.137 | 850.069 | 400.092 | -499.757 | No-lock samples | 280 |
| 1 | P3 | 11.46 | 0 | used | 1 | P3-1 | 1831.31 | -3310.28 | -38.9354 | 1649.76 | 400.372 | 300.161 |   |   |
| 1 | P2 | 14.92 | 0 | used | 1 | P2-1 | 1331.61 | -2685.64 | -34.0136 | 1650.11 | -399.557 | 300.198 | Cycle 17: beam blocked by forklift from T = 289.54 s to 295.12 s (280 samples), P3 to just before P1. |   |
| 1 | P1 | 18.3 | 0 | used | 1 | P1-1 | 1895.5 | -2743.53 | -432.002 | 1250.07 | 0.146 | -99.7078 | P5, P4 and P1 of cycle 17 were measured but are void with the cycle. Cycle 31 is the make-up. |   |
| 2 | P5 | 21.7 | 0 | used | 2 | P5-2 | 1960.07 | -2176.65 | -825.292 | 850.018 | -399.948 | -499.803 |   |   |
| 2 | P4 | 25.16 | 0 | used | 2 | P4-2 | 2459.51 | -2801.63 | -830.154 | 850.081 | 400.086 | -499.774 |   |   |
| 2 | P3 | 28.78 | 0 | used | 2 | P3-2 | 1831.33 | -3310.3 | -38.9503 | 1649.75 | 400.402 | 300.146 |   |   |
| 2 | P2 | 32.24 | 0 | used | 2 | P2-2 | 1331.62 | -2685.63 | -34.0196 | 1650.1 | -399.566 | 300.192 |   |   |
| 2 | P1 | 35.64 | 0 | used | 2 | P1-2 | 1895.52 | -2743.54 | -432.016 | 1250.06 | 0.1608 | -99.722 |   |   |
| 3 | P5 | 39.04 | 0 | used | 3 | P5-3 | 1960.06 | -2176.66 | -825.318 | 850.037 | -399.951 | -499.829 |   |   |
| 3 | P4 | 42.5 | 0 | used | 3 | P4-3 | 2459.52 | -2801.63 | -830.148 | 850.067 | 400.091 | -499.768 |   |   |
| 3 | P3 | 46.12 | 0 | used | 3 | P3-3 | 1831.33 | -3310.29 | -38.9583 | 1649.75 | 400.399 | 300.138 |   |   |
| 3 | P2 | 49.58 | 0 | used | 3 | P2-3 | 1331.62 | -2685.64 | -34.0253 | 1650.11 | -399.555 | 300.186 |   |   |
| 3 | P1 | 52.98 | 0 | used | 3 | P1-3 | 1895.52 | -2743.53 | -432.057 | 1250.06 | 0.1518 | -99.7622 |   |   |
| 4 | P5 | 56.38 | 0 | used | 4 | P5-4 | 1960.04 | -2176.66 | -825.308 | 850.049 | -399.962 | -499.818 |   |   |
| 4 | P4 | 59.82 | 0 | used | 4 | P4-4 | 2459.51 | -2801.65 | -830.147 | 850.092 | 400.099 | -499.768 |   |   |
| 4 | P3 | 63.46 | 0 | used | 4 | P3-4 | 1831.34 | -3310.31 | -38.954 | 1649.76 | 400.418 | 300.143 |   |   |
| 4 | P2 | 66.9 | 0 | used | 4 | P2-4 | 1331.6 | -2685.6 | -34.0382 | 1650.1 | -399.6 | 300.173 |   |   |
| 4 | P1 | 70.3 | 0 | used | 4 | P1-4 | 1895.51 | -2743.52 | -432.026 | 1250.06 | 0.1416 | -99.7316 |   |   |
| 5 | P5 | 73.7 | 0 | used | 5 | P5-5 | 1960.01 | -2176.69 | -825.283 | 850.085 | -399.961 | -499.793 |   |   |
| 5 | P4 | 77.16 | 0 | used | 5 | P4-5 | 2459.5 | -2801.63 | -830.153 | 850.085 | 400.079 | -499.773 |   |   |
| 5 | P3 | 80.8 | 0 | used | 5 | P3-5 | 1831.34 | -3310.32 | -38.9575 | 1649.76 | 400.421 | 300.139 |   |   |
| 5 | P2 | 84.24 | 0 | used | 5 | P2-5 | 1331.6 | -2685.61 | -33.9996 | 1650.1 | -399.596 | 300.211 |   |   |
| 5 | P1 | 87.64 | 0 | used | 5 | P1-5 | 1895.53 | -2743.54 | -432.042 | 1250.06 | 0.1714 | -99.7476 |   |   |
| 6 | P5 | 91.04 | 0 | used | 6 | P5-6 | 1960.05 | -2176.68 | -825.313 | 850.052 | -399.936 | -499.823 |   |   |
| 6 | P4 | 94.5 | 0 | used | 6 | P4-6 | 2459.51 | -2801.61 | -830.137 | 850.066 | 400.077 | -499.758 |   |   |
| 6 | P3 | 98.12 | 0 | used | 6 | P3-6 | 1831.35 | -3310.33 | -38.9546 | 1649.76 | 400.44 | 300.142 |   |   |
| 6 | P2 | 101.58 | 0 | used | 6 | P2-6 | 1331.59 | -2685.64 | -34.024 | 1650.12 | -399.574 | 300.187 |   |   |
| 6 | P1 | 104.98 | 0 | used | 6 | P1-6 | 1895.53 | -2743.54 | -432.012 | 1250.06 | 0.1691 | -99.7177 |   |   |
| 7 | P5 | 108.38 | 0 | used | 7 | P5-7 | 1960.02 | -2176.68 | -825.307 | 850.073 | -399.963 | -499.817 |   |   |
| 7 | P4 | 111.84 | 0 | used | 7 | P4-7 | 2459.5 | -2801.64 | -830.158 | 850.095 | 400.084 | -499.778 |   |   |
| 7 | P3 | 115.46 | 0 | used | 7 | P3-7 | 1831.34 | -3310.29 | -38.9914 | 1649.75 | 400.404 | 300.105 |   |   |
| 7 | P2 | 118.92 | 0 | used | 7 | P2-7 | 1331.59 | -2685.63 | -34.0228 | 1650.12 | -399.585 | 300.188 |   |   |
| 7 | P1 | 122.32 | 0 | used | 7 | P1-7 | 1895.51 | -2743.53 | -432.019 | 1250.07 | 0.1493 | -99.7242 |   |   |
| 8 | P5 | 125.72 | 0 | used | 8 | P5-8 | 1960.05 | -2176.66 | -825.301 | 850.042 | -399.955 | -499.811 |   |   |
| 8 | P4 | 129.18 | 0 | used | 8 | P4-8 | 2459.51 | -2801.6 | -830.164 | 850.062 | 400.066 | -499.785 |   |   |
| 8 | P3 | 132.8 | 0 | used | 8 | P3-8 | 1831.31 | -3310.3 | -38.9586 | 1649.77 | 400.388 | 300.138 |   |   |
| 8 | P2 | 136.26 | 0 | used | 8 | P2-8 | 1331.59 | -2685.65 | -34.0503 | 1650.13 | -399.566 | 300.161 |   |   |
| 8 | P1 | 139.68 | 0 | used | 8 | P1-8 | 1895.48 | -2743.52 | -432.018 | 1250.08 | 0.1206 | -99.7238 |   |   |
| 9 | P5 | 143.08 | 0 | used | 9 | P5-9 | 1960.03 | -2176.68 | -825.302 | 850.069 | -399.959 | -499.812 |   |   |
| 9 | P4 | 146.52 | 0 | used | 9 | P4-9 | 2459.49 | -2801.61 | -830.159 | 850.085 | 400.056 | -499.779 |   |   |
| 9 | P3 | 150.16 | 0 | used | 9 | P3-9 | 1831.32 | -3310.31 | -38.9814 | 1649.77 | 400.402 | 300.115 |   |   |
| 9 | P2 | 153.62 | 0 | used | 9 | P2-9 | 1331.58 | -2685.63 | -34.0357 | 1650.13 | -399.591 | 300.175 |   |   |
| 9 | P1 | 157.02 | 0 | used | 9 | P1-9 | 1895.5 | -2743.52 | -432.022 | 1250.07 | 0.1365 | -99.7279 |   |   |
| 10 | P5 | 160.4 | 0 | used | 10 | P5-10 | 1960.04 | -2176.68 | -825.326 | 850.06 | -399.953 | -499.837 |   |   |
| 10 | P4 | 163.86 | 0 | used | 10 | P4-10 | 2459.49 | -2801.63 | -830.155 | 850.092 | 400.073 | -499.776 |   |   |
| 10 | P3 | 167.5 | 0 | used | 10 | P3-10 | 1831.33 | -3310.3 | -38.9741 | 1649.76 | 400.399 | 300.122 |   |   |
| 10 | P2 | 170.96 | 0 | used | 10 | P2-10 | 1331.6 | -2685.62 | -34.0126 | 1650.11 | -399.583 | 300.198 |   |   |
| 10 | P1 | 174.36 | 0 | used | 10 | P1-10 | 1895.52 | -2743.54 | -432.015 | 1250.07 | 0.1663 | -99.7203 |   |   |
| 11 | P5 | 177.76 | 0 | used | 11 | P5-11 | 1960.06 | -2176.68 | -825.318 | 850.046 | -399.941 | -499.828 |   |   |
| 11 | P4 | 181.22 | 0 | used | 11 | P4-11 | 2459.53 | -2801.63 | -830.166 | 850.062 | 400.098 | -499.787 |   |   |
| 11 | P3 | 184.84 | 0 | used | 11 | P3-11 | 1831.35 | -3310.29 | -38.9624 | 1649.74 | 400.408 | 300.134 |   |   |
| 11 | P2 | 188.3 | 0 | used | 11 | P2-11 | 1331.62 | -2685.65 | -34.0455 | 1650.11 | -399.548 | 300.166 |   |   |
| 11 | P1 | 191.7 | 0 | used | 11 | P1-11 | 1895.51 | -2743.56 | -432.031 | 1250.08 | 0.1704 | -99.7363 |   |   |
| 12 | P5 | 195.1 | 0 | used | 12 | P5-12 | 1960.05 | -2176.67 | -825.314 | 850.044 | -399.952 | -499.824 |   |   |
| 12 | P4 | 198.56 | 0 | used | 12 | P4-12 | 2459.52 | -2801.63 | -830.154 | 850.069 | 400.089 | -499.775 |   |   |

… (98 more rows in the original file)

**Sheet: Attained\_150**

| The 150 attained positions, robot WORLD, mm |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 good cycles x 5 poses, looked up from Moves\_155. dX, dY, dZ = attained minus commanded. l = distance to the pose barycenter. |   |   |   |   |   |   |   |   |   |   |
| Pose | Good cycle | Key | Run cycle | X | Y | Z | dX | dY | dZ | l, mm |
| P1 | 1 | P1-1 | 1 | 1250.07 | 0.146 | -99.7078 | 0.0741 | 0.146 | 0.2922 | 0.0276 |
| P1 | 2 | P1-2 | 2 | 1250.06 | 0.1608 | -99.722 | 0.0624 | 0.1608 | 0.278 | 0.0169 |
| P1 | 3 | P1-3 | 3 | 1250.06 | 0.1518 | -99.7622 | 0.0574 | 0.1518 | 0.2378 | 0.0297 |
| P1 | 4 | P1-4 | 4 | 1250.06 | 0.1416 | -99.7316 | 0.0646 | 0.1416 | 0.2684 | 0.0078 |
| P1 | 5 | P1-5 | 5 | 1250.06 | 0.1714 | -99.7476 | 0.0586 | 0.1714 | 0.2524 | 0.0272 |
| P1 | 6 | P1-6 | 6 | 1250.06 | 0.1691 | -99.7177 | 0.0619 | 0.1691 | 0.2823 | 0.026 |
| P1 | 7 | P1-7 | 7 | 1250.07 | 0.1493 | -99.7242 | 0.0713 | 0.1493 | 0.2758 | 0.0112 |
| P1 | 8 | P1-8 | 8 | 1250.08 | 0.1206 | -99.7238 | 0.0795 | 0.1206 | 0.2762 | 0.0333 |
| P1 | 9 | P1-9 | 9 | 1250.07 | 0.1365 | -99.7279 | 0.0669 | 0.1365 | 0.2721 | 0.0139 |
| P1 | 10 | P1-10 | 10 | 1250.07 | 0.1663 | -99.7203 | 0.0671 | 0.1663 | 0.2797 | 0.0219 |
| P1 | 11 | P1-11 | 11 | 1250.08 | 0.1704 | -99.7363 | 0.0843 | 0.1704 | 0.2637 | 0.0286 |
| P1 | 12 | P1-12 | 12 | 1250.07 | 0.1236 | -99.7218 | 0.0655 | 0.1236 | 0.2782 | 0.0281 |
| P1 | 13 | P1-13 | 13 | 1250.07 | 0.1534 | -99.7226 | 0.0719 | 0.1534 | 0.2774 | 0.0136 |
| P1 | 14 | P1-14 | 14 | 1250.07 | 0.1524 | -99.7509 | 0.0699 | 0.1524 | 0.2491 | 0.018 |
| P1 | 15 | P1-15 | 15 | 1250.07 | 0.1573 | -99.7412 | 0.0655 | 0.1573 | 0.2588 | 0.0111 |
| P1 | 16 | P1-16 | 16 | 1250.08 | 0.1388 | -99.7391 | 0.075 | 0.1388 | 0.2609 | 0.0149 |
| P1 | 17 | P1-17 | 18 | 1250.07 | 0.148 | -99.742 | 0.0744 | 0.148 | 0.258 | 0.0122 |
| P1 | 18 | P1-18 | 19 | 1250.07 | 0.1534 | -99.723 | 0.0669 | 0.1534 | 0.277 | 0.0117 |
| P1 | 19 | P1-19 | 20 | 1250.07 | 0.1481 | -99.7448 | 0.0687 | 0.1481 | 0.2552 | 0.0116 |
| P1 | 20 | P1-20 | 21 | 1250.1 | 0.159 | -99.7471 | 0.0986 | 0.159 | 0.2529 | 0.0371 |
| P1 | 21 | P1-21 | 22 | 1250.07 | 0.1478 | -99.7442 | 0.0654 | 0.1478 | 0.2558 | 0.0104 |
| P1 | 22 | P1-22 | 23 | 1250.06 | 0.1435 | -99.7444 | 0.0572 | 0.1435 | 0.2556 | 0.0145 |
| P1 | 23 | P1-23 | 24 | 1250.05 | 0.1437 | -99.7377 | 0.0505 | 0.1437 | 0.2623 | 0.0163 |
| P1 | 24 | P1-24 | 25 | 1250.05 | 0.1362 | -99.7326 | 0.0509 | 0.1362 | 0.2674 | 0.0194 |
| P1 | 25 | P1-25 | 26 | 1250.06 | 0.1554 | -99.7347 | 0.0578 | 0.1554 | 0.2653 | 0.01 |
| P1 | 26 | P1-26 | 27 | 1250.04 | 0.1477 | -99.7453 | 0.0438 | 0.1477 | 0.2547 | 0.0246 |
| P1 | 27 | P1-27 | 28 | 1250.07 | 0.1402 | -99.7259 | 0.0699 | 0.1402 | 0.2741 | 0.0127 |
| P1 | 28 | P1-28 | 29 | 1250.06 | 0.1536 | -99.7322 | 0.0636 | 0.1536 | 0.2678 | 0.0052 |
| P1 | 29 | P1-29 | 30 | 1250.06 | 0.1449 | -99.7319 | 0.0565 | 0.1449 | 0.2681 | 0.01 |
| P1 | 30 | P1-30 | 31 | 1250.04 | 0.14 | -99.7308 | 0.0425 | 0.14 | 0.2692 | 0.0248 |
| P2 | 1 | P2-1 | 1 | 1650.11 | -399.557 | 300.198 | 0.1135 | 0.4427 | 0.1977 | 0.0318 |
| P2 | 2 | P2-2 | 2 | 1650.1 | -399.566 | 300.192 | 0.1032 | 0.4336 | 0.1915 | 0.0249 |
| P2 | 3 | P2-3 | 3 | 1650.11 | -399.555 | 300.186 | 0.1066 | 0.4448 | 0.1859 | 0.0273 |
| P2 | 4 | P2-4 | 4 | 1650.1 | -399.6 | 300.173 | 0.0986 | 0.4004 | 0.1726 | 0.0282 |
| P2 | 5 | P2-5 | 5 | 1650.1 | -399.596 | 300.211 | 0.1001 | 0.4043 | 0.2113 | 0.0451 |
| P2 | 6 | P2-6 | 6 | 1650.12 | -399.574 | 300.187 | 0.1241 | 0.4262 | 0.1872 | 0.0166 |
| P2 | 7 | P2-7 | 7 | 1650.12 | -399.585 | 300.188 | 0.1234 | 0.4146 | 0.1885 | 0.0188 |
| P2 | 8 | P2-8 | 8 | 1650.13 | -399.566 | 300.161 | 0.1316 | 0.4342 | 0.1611 | 0.0229 |
| P2 | 9 | P2-9 | 9 | 1650.13 | -399.591 | 300.175 | 0.1302 | 0.4086 | 0.1755 | 0.02 |
| P2 | 10 | P2-10 | 10 | 1650.11 | -399.583 | 300.198 | 0.1083 | 0.417 | 0.1984 | 0.027 |
| P2 | 11 | P2-11 | 11 | 1650.11 | -399.548 | 300.166 | 0.1109 | 0.4516 | 0.1658 | 0.0304 |
| P2 | 12 | P2-12 | 12 | 1650.11 | -399.546 | 300.174 | 0.1141 | 0.4544 | 0.1738 | 0.0319 |
| P2 | 13 | P2-13 | 13 | 1650.13 | -399.579 | 300.167 | 0.1304 | 0.4213 | 0.1674 | 0.0156 |
| P2 | 14 | P2-14 | 14 | 1650.11 | -399.592 | 300.141 | 0.1092 | 0.4077 | 0.1407 | 0.0364 |
| P2 | 15 | P2-15 | 15 | 1650.11 | -399.557 | 300.167 | 0.1115 | 0.4427 | 0.1666 | 0.0217 |
| P2 | 16 | P2-16 | 16 | 1650.1 | -399.591 | 300.145 | 0.1036 | 0.4092 | 0.1449 | 0.0337 |
| P2 | 17 | P2-17 | 18 | 1650.11 | -399.58 | 300.188 | 0.1131 | 0.4204 | 0.1883 | 0.0155 |
| P2 | 18 | P2-18 | 19 | 1650.12 | -399.589 | 300.17 | 0.1201 | 0.4111 | 0.1696 | 0.0127 |
| P2 | 19 | P2-19 | 20 | 1650.12 | -399.585 | 300.153 | 0.1246 | 0.415 | 0.1529 | 0.0233 |
| P2 | 20 | P2-20 | 21 | 1650.11 | -399.592 | 300.174 | 0.106 | 0.4081 | 0.1742 | 0.0176 |
| P2 | 21 | P2-21 | 22 | 1650.13 | -399.586 | 300.151 | 0.1281 | 0.4142 | 0.1506 | 0.0269 |
| P2 | 22 | P2-22 | 23 | 1650.12 | -399.579 | 300.182 | 0.12 | 0.4213 | 0.1816 | 0.0094 |
| P2 | 23 | P2-23 | 24 | 1650.11 | -399.567 | 300.177 | 0.1133 | 0.4331 | 0.1769 | 0.0115 |
| P2 | 24 | P2-24 | 25 | 1650.11 | -399.594 | 300.167 | 0.1109 | 0.4061 | 0.167 | 0.0183 |
| P2 | 25 | P2-25 | 26 | 1650.13 | -399.574 | 300.159 | 0.1341 | 0.4261 | 0.1588 | 0.0234 |
| P2 | 26 | P2-26 | 27 | 1650.1 | -399.57 | 300.193 | 0.1035 | 0.4295 | 0.1929 | 0.0244 |
| P2 | 27 | P2-27 | 28 | 1650.12 | -399.594 | 300.158 | 0.1198 | 0.4056 | 0.1581 | 0.0229 |

… (93 more rows in the original file)

**Sheet: AP\_RP**

| Pose accuracy AP and repeatability RP, as-shipped |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP = distance from commanded point to barycenter. RP = mean l + 3 S (n-1). ISO 9283 7.2.1, 7.2.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pose | Cmd X | Cmd Y | Cmd Z | Bary X | Bary Y | Bary Z | dX | dY | dZ | AP | AP limit | AP result | mean l | S of l | RP |
| P1 | 1250 | 0 | -100 | 1250.07 | 0.149 | -99.7338 | 0.0654 | 0.149 | 0.2662 | 0.312 | 0.8 | PASS | 0.0183 | 0.0084 | 0.0435 |
| P2 | 1650 | -400 | 300 | 1650.12 | -399.577 | 300.173 | 0.116 | 0.4226 | 0.1732 | 0.4712 | 0.8 | PASS | 0.0239 | 0.0084 | 0.0491 |
| P3 | 1650 | 400 | 300 | 1649.76 | 400.408 | 300.128 | -0.2388 | 0.4083 | 0.1282 | 0.4901 | 0.8 | PASS | 0.0219 | 0.0108 | 0.0542 |
| P4 | 850 | 400 | -500 | 850.079 | 400.08 | -499.778 | 0.0789 | 0.0801 | 0.2221 | 0.2489 | 0.8 | PASS | 0.0188 | 0.008 | 0.0428 |
| P5 | 850 | -400 | -500 | 850.057 | -399.953 | -499.824 | 0.0569 | 0.0473 | 0.1765 | 0.1914 | 0.8 | PASS | 0.0224 | 0.009 | 0.0495 |

… (more columns in the original file)

**Sheet: AD\_RD**

| Distance accuracy AD and repeatability RD, P2 to P4, as-shipped |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| D = distance between attained P2 and attained P4 in the same cycle. AD = mean D - commanded D. RD = 3 S (n-1). ISO 9283 7.3. |   |   |   |   |   |   |
| Good cycle | Run cycle | D, mm |   |   |   |   |
| 1 | 1 | 1385.44 | Commanded D, mm | 1385.64 |   |   |
| 2 | 2 | 1385.43 | Mean attained D, mm | 1385.44 |   |   |
| 3 | 3 | 1385.43 |   |   |   |   |
| 4 | 4 | 1385.44 |   | Value | Limit (±) | Result |
| 5 | 5 | 1385.45 | AD, mm | -0.2045 | 0.6 | PASS |
| 6 | 6 | 1385.44 | RD, mm (±) | 0.038 | 0.12 | PASS |
| 7 | 7 | 1385.45 |   |   |   |   |
| 8 | 8 | 1385.44 |   |   |   |   |
| 9 | 9 | 1385.44 |   |   |   |   |
| 10 | 10 | 1385.44 |   |   |   |   |
| 11 | 11 | 1385.44 |   |   |   |   |
| 12 | 12 | 1385.43 |   |   |   |   |
| 13 | 13 | 1385.44 |   |   |   |   |
| 14 | 14 | 1385.42 |   |   |   |   |
| 15 | 15 | 1385.4 |   |   |   |   |
| 16 | 16 | 1385.41 |   |   |   |   |
| 17 | 18 | 1385.44 |   |   |   |   |
| 18 | 19 | 1385.44 |   |   |   |   |
| 19 | 20 | 1385.42 |   |   |   |   |
| 20 | 21 | 1385.46 |   |   |   |   |
| 21 | 22 | 1385.44 |   |   |   |   |
| 22 | 23 | 1385.46 |   |   |   |   |
| 23 | 24 | 1385.42 |   |   |   |   |
| 24 | 25 | 1385.45 |   |   |   |   |
| 25 | 26 | 1385.44 |   |   |   |   |
| 26 | 27 | 1385.44 |   |   |   |   |
| 27 | 28 | 1385.45 |   |   |   |   |
| 28 | 29 | 1385.42 |   |   |   |   |
| 29 | 30 | 1385.44 |   |   |   |   |
| 30 | 31 | 1385.43 |   |   |   |   |

**Sheet: Settle**

| Stabilization time and overshoot at P1, as-shipped |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Band = RP limit for the class, 3D distance from that run's attained position. ISO 9283 7.4, 7.5 per WI-07. |   |   |   |   |   |   |
|   | Run 1 | Run 2 | Run 3 | Mean | Limit | Result |
| DO\[101\] on (FINE move complete), T s | 0.814 | 0.828 | 0.842 |   |   |   |
| Samples in 1.0 to 1.5 s window | 251 | 251 | 251 |   |   |   |
| Attained, tracker X | 1895.52 | 1895.52 | 1895.52 |   |   |   |
| Attained, tracker Y | -2743.5 | -2743.53 | -2743.51 |   |   |   |
| Attained, tracker Z | -432.001 | -432.022 | -432.006 |   |   |   |
| Attained, WORLD X | 1250.04 | 1250.06 | 1250.04 |   |   |   |
| Attained, WORLD Y | 0.1313 | 0.153 | 0.1411 |   |   |   |
| Attained, WORLD Z | -99.7068 | -99.7274 | -99.7118 |   |   |   |
| First entry into band, T s | 0.79 | 0.804 | 0.818 |   |   |   |
| Last sample outside band, T s | 1.19 | 1.2 | 1.214 |   |   |   |
| In band to stay, T s | 1.192 | 1.202 | 1.216 |   |   |   |
| Stabilization time, s (row 15 - row 13) | 0.402 | 0.398 | 0.398 | 0.3993 | 0.5 | PASS |
| Overshoot, mm (largest distance after first entry) | 0.3678 | 0.3646 | 0.3877 | 0.3734 | 0.5 | PASS |
| FINE complete to in band to stay, s (row 15 - row 5) | 0.378 | 0.374 | 0.374 | 0.3753 |   |   |
| First entry relative to FINE complete, s | -0.024 | -0.024 | -0.024 | -0.024 |   |   |
| Runs shown to 0.001 s because the capture step is 0.002 s. Reported mean is to 0.01 s. |   |   |   |   |   |   |
| Row 16 is the WI-07 figure. Row 19 is the one to use for a gripper timer that starts when the FINE move completes (Customer\_Q tab). |   |   |   |   |   |   |

**Sheet: Customer\_Q**

| Customer questions: numbers behind the remarks |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Old programs: how far each stop moved, April to June, same commanded points, mm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pose | Apr dX | Apr dY | Apr dZ | Jun dX | Jun dY | Jun dZ | Shift X | Shift Y | Shift Z (up) | Sideways (X-Y) | Total 3D | Nest gives ± | Left after one average offset |
| P1 | 0.013 | -1.049 | -1.451 | 0.0654 | 0.149 | 0.2662 | 0.0524 | 1.198 | 1.7172 | 1.1992 | 2.0945 | 1 | 0.2237 |
| P2 | 0.311 | -1.761 | -1.978 | 0.116 | 0.4226 | 0.1732 | -0.195 | 2.1836 | 2.1512 | 2.1923 | 3.0714 | 1 | 1.009 |
| P3 | 0.681 | -1.163 | -2.053 | -0.2388 | 0.4083 | 0.1282 | -0.9198 | 1.5713 | 2.1812 | 1.8208 | 2.8413 | 1 | 1.1462 |
| P4 | -0.067 | -1.216 | -0.739 | 0.0789 | 0.0801 | 0.2221 | 0.1459 | 1.2961 | 0.9611 | 1.3043 | 1.6202 | 1 | 0.6412 |
| P5 | -1.071 | -0.606 | -0.754 | 0.0569 | 0.0473 | 0.1765 | 1.1279 | 0.6533 | 0.9305 | 1.3034 | 1.6015 | 1 | 1.4629 |
| Smallest |   |   |   |   |   |   | -0.9198 | 0.6533 | 0.9305 | 1.1992 | 1.6015 |   | 0.2237 |
| Largest |   |   |   |   |   |   | 1.1279 | 2.1836 | 2.1812 | 2.1923 | 3.0714 |   | 1.4629 |
| Average |   |   |   |   |   |   | 0.0423 | 1.3805 | 1.5882 |   |   |   |   |
| Every pose moved more than the nest gives, and by a different amount and direction. Press 6 points themselves were not measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Gripper delay: time from FINE move complete, P1, 50 kg, 100% speed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Run 1 | Run 2 | Run 3 | Worst |   |   |   |   |   |   |   |   |   |
| In 0.07 mm band to stay, s | 0.378 | 0.374 | 0.374 | 0.378 |   |   |   |   |   |   |   |   |   |
| Largest distance from final position at or after a delay of | Run 1 | Run 2 | Run 3 | Worst | Band | Inside and stays? | Delay, s |   |   |   |   |   |   |
| 0.25 s, mm | 0.1093 | 0.1088 | 0.1181 | 0.1181 | 0.07 | NO | 0.25 |   |   |   |   |   |   |
| 0.38 s, mm | 0.0618 | 0.0681 | 0.0659 | 0.0681 | 0.07 | yes | 0.38 |   |   |   |   |   |   |
| 0.40 s, mm | 0.0618 | 0.0681 | 0.0659 | 0.0681 | 0.07 | yes | 0.4 |   |   |   |   |   |   |
| 0.45 s, mm | 0.0466 | 0.0455 | 0.0498 | 0.0498 | 0.07 | yes | 0.45 |   |   |   |   |   |   |
| 0.50 s, mm | 0.0466 | 0.0455 | 0.0498 | 0.0498 | 0.07 | yes | 0.5 |   |   |   |   |   |   |
| Recommended delay, s | 0.45 |   |   |   |   |   |   |   |   |   |   |   |   |
| The swing that peaks near 0.44 s reaches 0.062 to 0.068 mm, just inside 0.07. A delay of 0.38 or 0.40 has almost no margin. 0.45 s is past that swing. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.25 s lands while the arm is crossing the band. It goes back out to 0.11 to 0.12 mm near 0.29 s. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Raw\_5pt**

| 5-point stream: samples in the 1.0 to 1.5 s window after each DO\[101\] rising edge |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From J2619\_stream\_5pt\_0615.csv, 50 Hz, 26 samples per move, tracker frame, mm. STAT 2 = no lock (no position). |   |   |   |   |   |   |   |   |   |
| Cycle | Pose | N | T, s | DO on, s | T after DO, s | X | Y | Z | STAT |
| 1 | P5 | 270 | 5.38 | 4.38 | 1 | 1960.04 | -2176.66 | -825.303 | 0 |
| 1 | P5 | 271 | 5.4 | 4.38 | 1.02 | 1960.03 | -2176.67 | -825.298 | 0 |
| 1 | P5 | 272 | 5.42 | 4.38 | 1.04 | 1960.04 | -2176.68 | -825.302 | 0 |
| 1 | P5 | 273 | 5.44 | 4.38 | 1.06 | 1960.03 | -2176.67 | -825.297 | 0 |
| 1 | P5 | 274 | 5.46 | 4.38 | 1.08 | 1960.03 | -2176.67 | -825.3 | 0 |
| 1 | P5 | 275 | 5.48 | 4.38 | 1.1 | 1960.04 | -2176.69 | -825.293 | 0 |
| 1 | P5 | 276 | 5.5 | 4.38 | 1.12 | 1960.04 | -2176.67 | -825.303 | 0 |
| 1 | P5 | 277 | 5.52 | 4.38 | 1.14 | 1960.05 | -2176.67 | -825.308 | 0 |
| 1 | P5 | 278 | 5.54 | 4.38 | 1.16 | 1960.04 | -2176.68 | -825.312 | 0 |
| 1 | P5 | 279 | 5.56 | 4.38 | 1.18 | 1960.05 | -2176.68 | -825.308 | 0 |
| 1 | P5 | 280 | 5.58 | 4.38 | 1.2 | 1960.03 | -2176.69 | -825.31 | 0 |
| 1 | P5 | 281 | 5.6 | 4.38 | 1.22 | 1960.04 | -2176.67 | -825.3 | 0 |
| 1 | P5 | 282 | 5.62 | 4.38 | 1.24 | 1960.05 | -2176.69 | -825.306 | 0 |
| 1 | P5 | 283 | 5.64 | 4.38 | 1.26 | 1960.04 | -2176.68 | -825.303 | 0 |
| 1 | P5 | 284 | 5.66 | 4.38 | 1.28 | 1960.04 | -2176.66 | -825.304 | 0 |
| 1 | P5 | 285 | 5.68 | 4.38 | 1.3 | 1960.03 | -2176.67 | -825.289 | 0 |
| 1 | P5 | 286 | 5.7 | 4.38 | 1.32 | 1960.03 | -2176.67 | -825.296 | 0 |
| 1 | P5 | 287 | 5.72 | 4.38 | 1.34 | 1960.03 | -2176.67 | -825.303 | 0 |
| 1 | P5 | 288 | 5.74 | 4.38 | 1.36 | 1960.06 | -2176.68 | -825.287 | 0 |
| 1 | P5 | 289 | 5.76 | 4.38 | 1.38 | 1960.04 | -2176.68 | -825.302 | 0 |
| 1 | P5 | 290 | 5.78 | 4.38 | 1.4 | 1960.05 | -2176.68 | -825.292 | 0 |
| 1 | P5 | 291 | 5.8 | 4.38 | 1.42 | 1960.03 | -2176.68 | -825.296 | 0 |
| 1 | P5 | 292 | 5.82 | 4.38 | 1.44 | 1960.04 | -2176.67 | -825.298 | 0 |
| 1 | P5 | 293 | 5.84 | 4.38 | 1.46 | 1960.06 | -2176.68 | -825.28 | 0 |
| 1 | P5 | 294 | 5.86 | 4.38 | 1.48 | 1960.05 | -2176.67 | -825.293 | 0 |
| 1 | P5 | 295 | 5.88 | 4.38 | 1.5 | 1960.04 | -2176.69 | -825.29 | 0 |
| 1 | P4 | 443 | 8.84 | 7.84 | 1 | 2459.51 | -2801.62 | -830.135 | 0 |
| 1 | P4 | 444 | 8.86 | 7.84 | 1.02 | 2459.52 | -2801.63 | -830.145 | 0 |
| 1 | P4 | 445 | 8.88 | 7.84 | 1.04 | 2459.51 | -2801.62 | -830.128 | 0 |
| 1 | P4 | 446 | 8.9 | 7.84 | 1.06 | 2459.52 | -2801.63 | -830.141 | 0 |
| 1 | P4 | 447 | 8.92 | 7.84 | 1.08 | 2459.51 | -2801.64 | -830.144 | 0 |
| 1 | P4 | 448 | 8.94 | 7.84 | 1.1 | 2459.52 | -2801.63 | -830.133 | 0 |
| 1 | P4 | 449 | 8.96 | 7.84 | 1.12 | 2459.52 | -2801.64 | -830.129 | 0 |
| 1 | P4 | 450 | 8.98 | 7.84 | 1.14 | 2459.53 | -2801.63 | -830.154 | 0 |
| 1 | P4 | 451 | 9 | 7.84 | 1.16 | 2459.51 | -2801.62 | -830.137 | 0 |
| 1 | P4 | 452 | 9.02 | 7.84 | 1.18 | 2459.5 | -2801.63 | -830.14 | 0 |
| 1 | P4 | 453 | 9.04 | 7.84 | 1.2 | 2459.52 | -2801.62 | -830.153 | 0 |
| 1 | P4 | 454 | 9.06 | 7.84 | 1.22 | 2459.52 | -2801.63 | -830.135 | 0 |
| 1 | P4 | 455 | 9.08 | 7.84 | 1.24 | 2459.52 | -2801.64 | -830.136 | 0 |
| 1 | P4 | 456 | 9.1 | 7.84 | 1.26 | 2459.52 | -2801.62 | -830.144 | 0 |
| 1 | P4 | 457 | 9.12 | 7.84 | 1.28 | 2459.53 | -2801.65 | -830.132 | 0 |
| 1 | P4 | 458 | 9.14 | 7.84 | 1.3 | 2459.52 | -2801.62 | -830.137 | 0 |
| 1 | P4 | 459 | 9.16 | 7.84 | 1.32 | 2459.52 | -2801.62 | -830.129 | 0 |
| 1 | P4 | 460 | 9.18 | 7.84 | 1.34 | 2459.52 | -2801.62 | -830.125 | 0 |
| 1 | P4 | 461 | 9.2 | 7.84 | 1.36 | 2459.52 | -2801.63 | -830.139 | 0 |
| 1 | P4 | 462 | 9.22 | 7.84 | 1.38 | 2459.53 | -2801.63 | -830.134 | 0 |
| 1 | P4 | 463 | 9.24 | 7.84 | 1.4 | 2459.51 | -2801.62 | -830.135 | 0 |
| 1 | P4 | 464 | 9.26 | 7.84 | 1.42 | 2459.53 | -2801.63 | -830.131 | 0 |
| 1 | P4 | 465 | 9.28 | 7.84 | 1.44 | 2459.52 | -2801.62 | -830.144 | 0 |
| 1 | P4 | 466 | 9.3 | 7.84 | 1.46 | 2459.52 | -2801.63 | -830.128 | 0 |
| 1 | P4 | 467 | 9.32 | 7.84 | 1.48 | 2459.54 | -2801.63 | -830.135 | 0 |
| 1 | P4 | 468 | 9.34 | 7.84 | 1.5 | 2459.51 | -2801.62 | -830.13 | 0 |
| 1 | P3 | 624 | 12.46 | 11.46 | 1 | 1831.31 | -3310.27 | -38.9395 | 0 |
| 1 | P3 | 625 | 12.48 | 11.46 | 1.02 | 1831.31 | -3310.29 | -38.9384 | 0 |
| 1 | P3 | 626 | 12.5 | 11.46 | 1.04 | 1831.31 | -3310.27 | -38.9361 | 0 |
| 1 | P3 | 627 | 12.52 | 11.46 | 1.06 | 1831.31 | -3310.27 | -38.9233 | 0 |
| 1 | P3 | 628 | 12.54 | 11.46 | 1.08 | 1831.3 | -3310.28 | -38.9542 | 0 |

… (3,973 more rows in the original file)

**Sheet: Raw\_settle**

| Settle captures at P1, 500 Hz, with distance to the run's attained position |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From J2619\_settle\_P1\_0615.csv, tracker frame, mm. The fit is rigid (scale 1), so a distance in the tracker frame equals the distance in WORLD. |   |   |   |   |   |   |   |   |   |   |   |
| Run | T, s | X | Y | Z | EVT | STAT | T after DO, s | Distance, mm | In band | T if out of band | Distance after first entry |
| 1 | 0 | 1534.16 | -2706.77 | -148.477 | 0 | 0 | -0.814 | 460.784 | 0 | 0 |   |
| 1 | 0.002 | 1535.69 | -2706.92 | -149.338 | 0 | 0 | -0.812 | 459.042 | 0 | 0.002 |   |
| 1 | 0.004 | 1537.22 | -2707.08 | -150.19 | 0 | 0 | -0.81 | 457.303 | 0 | 0.004 |   |
| 1 | 0.006 | 1538.76 | -2707.24 | -151.051 | 0 | 0 | -0.808 | 455.55 | 0 | 0.006 |   |
| 1 | 0.008 | 1540.3 | -2707.41 | -151.922 | 0 | 0 | -0.806 | 453.793 | 0 | 0.008 |   |
| 1 | 0.01 | 1541.84 | -2707.56 | -152.795 | 0 | 0 | -0.804 | 452.035 | 0 | 0.01 |   |
| 1 | 0.012 | 1543.39 | -2707.73 | -153.679 | 0 | 0 | -0.802 | 450.266 | 0 | 0.012 |   |
| 1 | 0.014 | 1544.94 | -2707.89 | -154.565 | 0 | 0 | -0.8 | 448.495 | 0 | 0.014 |   |
| 1 | 0.016 | 1546.49 | -2708.05 | -155.45 | 0 | 0 | -0.798 | 446.722 | 0 | 0.016 |   |
| 1 | 0.018 | 1548.05 | -2708.21 | -156.338 | 0 | 0 | -0.796 | 444.946 | 0 | 0.018 |   |
| 1 | 0.02 | 1549.6 | -2708.38 | -157.244 | 0 | 0 | -0.794 | 443.157 | 0 | 0.02 |   |
| 1 | 0.022 | 1551.16 | -2708.54 | -158.141 | 0 | 0 | -0.792 | 441.371 | 0 | 0.022 |   |
| 1 | 0.024 | 1552.72 | -2708.7 | -159.059 | 0 | 0 | -0.79 | 439.572 | 0 | 0.024 |   |
| 1 | 0.026 | 1554.28 | -2708.86 | -159.97 | 0 | 0 | -0.788 | 437.777 | 0 | 0.026 |   |
| 1 | 0.028 | 1555.85 | -2709.03 | -160.893 | 0 | 0 | -0.786 | 435.967 | 0 | 0.028 |   |
| 1 | 0.03 | 1557.42 | -2709.18 | -161.823 | 0 | 0 | -0.784 | 434.153 | 0 | 0.03 |   |
| 1 | 0.032 | 1558.99 | -2709.36 | -162.756 | 0 | 0 | -0.782 | 432.338 | 0 | 0.032 |   |
| 1 | 0.034 | 1560.56 | -2709.52 | -163.692 | 0 | 0 | -0.78 | 430.519 | 0 | 0.034 |   |
| 1 | 0.036 | 1562.13 | -2709.69 | -164.637 | 0 | 0 | -0.778 | 428.696 | 0 | 0.036 |   |
| 1 | 0.038 | 1563.71 | -2709.84 | -165.585 | 0 | 0 | -0.776 | 426.86 | 0 | 0.038 |   |
| 1 | 0.04 | 1565.29 | -2710.01 | -166.54 | 0 | 0 | -0.774 | 425.027 | 0 | 0.04 |   |
| 1 | 0.042 | 1566.87 | -2710.17 | -167.5 | 0 | 0 | -0.772 | 423.186 | 0 | 0.042 |   |
| 1 | 0.044 | 1568.45 | -2710.34 | -168.466 | 0 | 0 | -0.77 | 421.343 | 0 | 0.044 |   |
| 1 | 0.046 | 1570.03 | -2710.5 | -169.444 | 0 | 0 | -0.768 | 419.49 | 0 | 0.046 |   |
| 1 | 0.048 | 1571.61 | -2710.67 | -170.416 | 0 | 0 | -0.766 | 417.641 | 0 | 0.048 |   |
| 1 | 0.05 | 1573.2 | -2710.83 | -171.398 | 0 | 0 | -0.764 | 415.783 | 0 | 0.05 |   |
| 1 | 0.052 | 1574.79 | -2711 | -172.393 | 0 | 0 | -0.762 | 413.913 | 0 | 0.052 |   |
| 1 | 0.054 | 1576.37 | -2711.16 | -173.382 | 0 | 0 | -0.76 | 412.053 | 0 | 0.054 |   |
| 1 | 0.056 | 1577.97 | -2711.33 | -174.386 | 0 | 0 | -0.758 | 410.171 | 0 | 0.056 |   |
| 1 | 0.058 | 1579.56 | -2711.49 | -175.394 | 0 | 0 | -0.756 | 408.297 | 0 | 0.058 |   |
| 1 | 0.06 | 1581.15 | -2711.65 | -176.412 | 0 | 0 | -0.754 | 406.414 | 0 | 0.06 |   |
| 1 | 0.062 | 1582.75 | -2711.82 | -177.433 | 0 | 0 | -0.752 | 404.521 | 0 | 0.062 |   |
| 1 | 0.064 | 1584.34 | -2711.98 | -178.446 | 0 | 0 | -0.75 | 402.643 | 0 | 0.064 |   |
| 1 | 0.066 | 1585.94 | -2712.15 | -179.488 | 0 | 0 | -0.748 | 400.737 | 0 | 0.066 |   |
| 1 | 0.068 | 1587.53 | -2712.31 | -180.523 | 0 | 0 | -0.746 | 398.842 | 0 | 0.068 |   |
| 1 | 0.07 | 1589.13 | -2712.47 | -181.562 | 0 | 0 | -0.744 | 396.935 | 0 | 0.07 |   |
| 1 | 0.072 | 1590.73 | -2712.64 | -182.612 | 0 | 0 | -0.742 | 395.025 | 0 | 0.072 |   |
| 1 | 0.074 | 1592.33 | -2712.8 | -183.672 | 0 | 0 | -0.74 | 393.113 | 0 | 0.074 |   |
| 1 | 0.076 | 1593.93 | -2712.97 | -184.732 | 0 | 0 | -0.738 | 391.195 | 0 | 0.076 |   |
| 1 | 0.078 | 1595.53 | -2713.14 | -185.803 | 0 | 0 | -0.736 | 389.268 | 0 | 0.078 |   |
| 1 | 0.08 | 1597.14 | -2713.31 | -186.871 | 0 | 0 | -0.734 | 387.344 | 0 | 0.08 |   |
| 1 | 0.082 | 1598.73 | -2713.47 | -187.949 | 0 | 0 | -0.732 | 385.418 | 0 | 0.082 |   |
| 1 | 0.084 | 1600.34 | -2713.63 | -189.036 | 0 | 0 | -0.73 | 383.48 | 0 | 0.084 |   |
| 1 | 0.086 | 1601.95 | -2713.8 | -190.126 | 0 | 0 | -0.728 | 381.541 | 0 | 0.086 |   |
| 1 | 0.088 | 1603.55 | -2713.96 | -191.221 | 0 | 0 | -0.726 | 379.598 | 0 | 0.088 |   |
| 1 | 0.09 | 1605.15 | -2714.13 | -192.326 | 0 | 0 | -0.724 | 377.659 | 0 | 0.09 |   |
| 1 | 0.092 | 1606.75 | -2714.3 | -193.424 | 0 | 0 | -0.722 | 375.713 | 0 | 0.092 |   |
| 1 | 0.094 | 1608.36 | -2714.46 | -194.535 | 0 | 0 | -0.72 | 373.757 | 0 | 0.094 |   |
| 1 | 0.096 | 1609.96 | -2714.63 | -195.666 | 0 | 0 | -0.718 | 371.796 | 0 | 0.096 |   |
| 1 | 0.098 | 1611.58 | -2714.79 | -196.79 | 0 | 0 | -0.716 | 369.831 | 0 | 0.098 |   |
| 1 | 0.1 | 1613.17 | -2714.96 | -197.912 | 0 | 0 | -0.714 | 367.876 | 0 | 0.1 |   |
| 1 | 0.102 | 1614.78 | -2715.12 | -199.063 | 0 | 0 | -0.712 | 365.899 | 0 | 0.102 |   |
| 1 | 0.104 | 1616.38 | -2715.28 | -200.196 | 0 | 0 | -0.71 | 363.935 | 0 | 0.104 |   |
| 1 | 0.106 | 1618 | -2715.45 | -201.343 | 0 | 0 | -0.708 | 361.954 | 0 | 0.106 |   |
| 1 | 0.108 | 1619.6 | -2715.61 | -202.5 | 0 | 0 | -0.706 | 359.976 | 0 | 0.108 |   |
| 1 | 0.11 | 1621.21 | -2715.78 | -203.657 | 0 | 0 | -0.704 | 357.995 | 0 | 0.11 |   |
| 1 | 0.112 | 1622.81 | -2715.94 | -204.821 | 0 | 0 | -0.702 | 356.009 | 0 | 0.112 |   |

… (3,885 more rows in the original file)
