# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CP3-LAY-101\_RevC\_Layout.pdf

[Open the file](inputs/CP3-LAY-101_RevC_Layout.pdf) · PDF, 38 KB

```
G1
(west)
G2 (north)
INFEED FROM LINES 4 AND 5
ROBOT
M-410iC/185
8 x M20 anchors
STATION A
row 2
row 1
2,160
LC-A
OUTFEED A
tool envelope edge
STATION B
row 2
row 1
1,980
LC-B
OUTFEED B
tool envelope edge
P1
P2
P3
ES-1
operator panel
ES-3
robot controller
ES-4
Station B outfeed
X
Y
Scale 1:50 at ANSI D. Do not scale from this print.
Dimensions in mm.
NOTES
1. LC-A and LC-B are 3-beam light curtains,
    beams at 300, 700 and 1,100 mm above floor.
2. Curtain distances are from the curtain plane to the
    tool envelope edge, set from the Building 2 stopping
    time of 0.70 s (2023). Confirm by test T-05.
3. P1, P2 and P3 are the repeatability test points.
    P2 is at layer 6, P3 at layer 1.
4. ES-2 is on the teach pendant.
5. Muting sensors sit 250 mm each side of each curtain.
6. Fence 2,000 mm high, 150 mm floor gap.
LEGEND
Fixed guard
Interlocked gate
Light curtain
Tool envelope edge
WASSAW COFFEE ROASTERS, INC.
Savannah, GA   Building 4
CELL CP3 CASE PALLETIZER
GENERAL LAYOUT, PLAN VIEW
DWG  CP3-LAY-101
REV  C     SHEET 1 OF 1
DRAWN  N. Bowman
DATE  2026-01-28
```

## CP3\_events\_2026-03-12.csv

[Open the file](inputs/CP3_events_2026-03-12.csv) · CSV table, 1 KB

| event\_no | start | end | code | text | source | robot\_stopped |
|---|---|---|---|---|---|---|
| 4417 | 08:22:15 | 08:24:40 | CP3-W021 | PALLET MAGAZINE LOW | MATERIAL | N |
| 4418 | 08:41:10 | 08:41:52 | CP3-A117 | ROW NOT SQUARE AT PICK | CELL | Y |
| 4419 | 09:17:13 | 09:17:44 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |
| 4420 | 09:36:13 | 09:39:27 | L5-A044 | CASE SEALER JAM - LINE 5 | UPSTREAM | Y |
| 4421 | 09:51:02 | 09:53:30 | CP3-W021 | PALLET MAGAZINE LOW | MATERIAL | N |
| 4422 | 10:08:07 | 10:08:35 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |
| 4423 | 10:29:12 | 10:30:28 | CP3-W030 | NO EMPTY PALLET AT STATION | MATERIAL | Y |
| 4424 | 10:51:09 | 10:51:45 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |
| 4425 | 11:12:07 | 11:12:54 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |
| 4426 | 11:20:44 | 11:22:51 | CP3-W021 | PALLET MAGAZINE LOW | MATERIAL | N |
| 4427 | 11:33:16 | 11:33:46 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |
| 4428 | 11:49:08 | 11:49:41 | CP3-A103 | VACUUM LOSS ZONE 2 | CELL | Y |

## CP3\_run\_log\_2026-03-12.csv

[Open the file](inputs/CP3_run_log_2026-03-12.csv) · CSV table, 54 KB

| pick\_no | time\_placed | station | pallet\_seq | layer | row | cycle\_s | wait\_s | vac\_z1\_kPa | vac\_z2\_kPa | vac\_z3\_kPa | vac\_z4\_kPa | placed\_qty | fault |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 08:00:29 | A | 1 | 1 | 1 | 9.81 | 19.7 | 71.5 | 64.4 | 70.6 | 72.2 | 4 |   |
| 2 | 08:00:44 | A | 1 | 1 | 2 | 10.14 | 4.5 | 71.3 | 61.8 | 68.4 | 71.4 | 4 |   |
| 3 | 08:00:59 | A | 1 | 2 | 1 | 9.99 | 4.5 | 72.5 | 61.4 | 70.9 | 73.0 | 4 |   |
| 4 | 08:01:13 | A | 1 | 2 | 2 | 9.94 | 4.2 | 70.3 | 59.2 | 70.0 | 73.1 | 4 |   |
| 5 | 08:01:27 | A | 1 | 3 | 1 | 9.60 | 4.9 | 73.3 | 63.6 | 68.8 | 71.1 | 4 |   |
| 6 | 08:01:43 | A | 1 | 3 | 2 | 10.17 | 5.2 | 72.0 | 62.7 | 70.4 | 71.6 | 4 |   |
| 7 | 08:01:56 | A | 1 | 4 | 1 | 9.56 | 3.6 | 71.3 | 62.5 | 70.5 | 73.3 | 4 |   |
| 8 | 08:02:11 | A | 1 | 4 | 2 | 9.98 | 4.8 | 71.5 | 60.9 | 69.9 | 70.9 | 4 |   |
| 9 | 08:02:27 | A | 1 | 5 | 1 | 9.71 | 6.3 | 72.1 | 61.5 | 71.0 | 72.5 | 4 |   |
| 10 | 08:02:42 | A | 1 | 5 | 2 | 9.54 | 5.7 | 70.8 | 59.9 | 70.3 | 72.8 | 4 |   |
| 11 | 08:02:54 | A | 1 | 6 | 1 | 9.34 | 3.0 | 68.6 | 60.2 | 70.7 | 71.2 | 4 |   |
| 12 | 08:03:09 | A | 1 | 6 | 2 | 10.03 | 4.5 | 72.7 | 65.0 | 69.4 | 71.2 | 4 |   |
| 13 | 08:03:22 | B | 2 | 1 | 1 | 9.75 | 3.9 | 71.8 | 66.5 | 70.2 | 72.3 | 4 |   |
| 14 | 08:03:36 | B | 2 | 1 | 2 | 10.49 | 2.9 | 72.6 | 59.5 | 71.2 | 71.7 | 4 |   |
| 15 | 08:03:50 | B | 2 | 2 | 1 | 9.92 | 4.1 | 73.3 | 61.0 | 70.2 | 71.1 | 4 |   |
| 16 | 08:04:04 | B | 2 | 2 | 2 | 10.05 | 4.3 | 71.8 | 59.3 | 71.2 | 71.8 | 4 |   |
| 17 | 08:04:18 | B | 2 | 3 | 1 | 9.71 | 4.3 | 71.5 | 61.5 | 70.1 | 72.9 | 4 |   |
| 18 | 08:04:33 | B | 2 | 3 | 2 | 10.09 | 4.8 | 72.5 | 59.8 | 71.6 | 72.0 | 4 |   |
| 19 | 08:04:47 | B | 2 | 4 | 1 | 9.78 | 3.9 | 72.8 | 57.8 | 72.6 | 71.7 | 4 |   |
| 20 | 08:04:59 | B | 2 | 4 | 2 | 9.97 | 2.8 | 69.3 | 59.8 | 68.3 | 68.7 | 4 |   |
| 21 | 08:05:12 | B | 2 | 5 | 1 | 9.51 | 3.0 | 72.4 | 61.3 | 68.8 | 72.4 | 4 |   |
| 22 | 08:05:26 | B | 2 | 5 | 2 | 9.88 | 4.7 | 69.8 | 58.1 | 71.2 | 72.5 | 4 |   |
| 23 | 08:05:41 | B | 2 | 6 | 1 | 9.53 | 4.8 | 73.0 | 62.4 | 71.1 | 72.8 | 4 |   |
| 24 | 08:05:56 | B | 2 | 6 | 2 | 9.78 | 5.4 | 70.7 | 60.8 | 70.7 | 71.1 | 4 |   |
| 25 | 08:06:10 | A | 3 | 1 | 1 | 9.93 | 4.5 | 70.9 | 64.0 | 70.1 | 70.7 | 4 |   |
| 26 | 08:06:25 | A | 3 | 1 | 2 | 10.31 | 4.1 | 70.5 | 57.2 | 71.2 | 71.1 | 4 |   |
| 27 | 08:06:38 | A | 3 | 2 | 1 | 9.51 | 4.0 | 71.2 | 59.7 | 69.2 | 71.8 | 4 |   |
| 28 | 08:06:53 | A | 3 | 2 | 2 | 9.86 | 4.3 | 73.2 | 62.6 | 71.2 | 73.3 | 4 |   |
| 29 | 08:07:06 | A | 3 | 3 | 1 | 9.67 | 3.9 | 72.7 | 66.2 | 71.2 | 71.0 | 4 |   |
| 30 | 08:07:20 | A | 3 | 3 | 2 | 9.98 | 4.0 | 73.0 | 63.8 | 69.8 | 72.0 | 4 |   |
| 31 | 08:07:34 | A | 3 | 4 | 1 | 9.52 | 4.8 | 71.9 | 62.9 | 71.7 | 71.6 | 4 |   |
| 32 | 08:07:50 | A | 3 | 4 | 2 | 9.81 | 5.3 | 72.6 | 59.9 | 69.9 | 71.0 | 4 |   |
| 33 | 08:08:04 | A | 3 | 5 | 1 | 9.40 | 4.7 | 69.6 | 65.0 | 70.7 | 72.9 | 4 |   |
| 34 | 08:08:18 | A | 3 | 5 | 2 | 9.71 | 5.0 | 71.4 | 64.2 | 71.0 | 72.5 | 4 |   |
| 35 | 08:08:32 | A | 3 | 6 | 1 | 9.14 | 4.1 | 71.0 | 59.7 | 69.7 | 71.5 | 4 |   |
| 36 | 08:08:47 | A | 3 | 6 | 2 | 9.58 | 5.9 | 71.1 | 64.0 | 69.0 | 73.4 | 4 |   |
| 37 | 08:09:02 | B | 4 | 1 | 1 | 10.01 | 5.2 | 70.6 | 58.8 | 70.3 | 71.7 | 4 |   |
| 38 | 08:09:17 | B | 4 | 1 | 2 | 10.35 | 4.4 | 71.2 | 61.0 | 68.4 | 71.3 | 4 |   |
| 39 | 08:09:31 | B | 4 | 2 | 1 | 10.08 | 4.1 | 71.4 | 61.9 | 72.4 | 73.2 | 4 |   |
| 40 | 08:09:44 | B | 4 | 2 | 2 | 10.60 | 2.4 | 71.1 | 62.8 | 71.8 | 72.1 | 4 |   |
| 41 | 08:09:57 | B | 4 | 3 | 1 | 9.65 | 2.8 | 70.6 | 60.9 | 72.2 | 72.5 | 4 |   |
| 42 | 08:10:10 | B | 4 | 3 | 2 | 9.79 | 3.1 | 72.8 | 59.7 | 72.1 | 72.3 | 4 |   |
| 43 | 08:10:23 | B | 4 | 4 | 1 | 9.99 | 3.9 | 71.6 | 62.3 | 72.4 | 70.7 | 4 |   |
| 44 | 08:10:38 | B | 4 | 4 | 2 | 9.74 | 4.8 | 73.9 | 58.2 | 72.9 | 72.3 | 4 |   |
| 45 | 08:10:53 | B | 4 | 5 | 1 | 9.68 | 4.9 | 71.1 | 59.0 | 70.6 | 72.9 | 4 |   |
| 46 | 08:11:09 | B | 4 | 5 | 2 | 10.10 | 6.3 | 71.3 | 63.4 | 70.6 | 71.4 | 4 |   |
| 47 | 08:11:23 | B | 4 | 6 | 1 | 9.15 | 4.8 | 70.9 | 66.8 | 71.8 | 72.7 | 4 |   |
| 48 | 08:11:39 | B | 4 | 6 | 2 | 9.81 | 6.7 | 72.3 | 62.3 | 70.1 | 73.5 | 4 |   |
| 49 | 08:11:52 | A | 5 | 1 | 1 | 9.82 | 3.3 | 71.3 | 57.6 | 70.2 | 73.9 | 4 |   |
| 50 | 08:12:07 | A | 5 | 1 | 2 | 10.05 | 4.1 | 72.6 | 60.1 | 71.5 | 71.6 | 4 |   |
| 51 | 08:12:20 | A | 5 | 2 | 1 | 9.61 | 4.2 | 71.1 | 62.7 | 70.0 | 71.8 | 4 |   |
| 52 | 08:12:37 | A | 5 | 2 | 2 | 10.07 | 6.3 | 71.0 | 61.6 | 72.8 | 71.5 | 4 |   |
| 53 | 08:12:51 | A | 5 | 3 | 1 | 9.70 | 4.1 | 72.3 | 61.1 | 71.3 | 72.2 | 4 |   |
| 54 | 08:13:05 | A | 5 | 3 | 2 | 9.86 | 4.9 | 73.0 | 62.6 | 70.7 | 71.3 | 4 |   |
| 55 | 08:13:19 | A | 5 | 4 | 1 | 9.60 | 3.8 | 72.2 | 64.1 | 70.9 | 71.8 | 4 |   |
| 56 | 08:13:33 | A | 5 | 4 | 2 | 9.70 | 4.5 | 70.0 | 63.3 | 70.5 | 71.5 | 4 |   |
| 57 | 08:13:47 | A | 5 | 5 | 1 | 9.96 | 4.4 | 72.4 | 60.4 | 71.2 | 70.3 | 4 |   |
| 58 | 08:14:02 | A | 5 | 5 | 2 | 9.60 | 4.7 | 72.0 | 64.3 | 70.7 | 72.1 | 4 |   |
| 59 | 08:14:19 | A | 5 | 6 | 1 | 9.62 | 7.3 | 70.7 | 65.0 | 71.7 | 71.7 | 4 |   |

… (937 more rows in the original file)

## CP3\_test\_data\_2026-03.xlsx

[Open the file](inputs/CP3_test_data_2026-03.xlsx) · Excel workbook, 20 KB

**Sheet: Instruments**

| CP3 requalification - test data, 10-12 March 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Test plan: TP-CP3-02 Rev 2 |   |   |   |   |   |
| Entered by: S. George (SG), A. Wang (AW) |   |   |   |   |   |
| Readings are raw. Calculated results go in the report. |   |   |   |   |   |
| Ref | Instrument | Maker / model | Asset no. | Cal. date | Cal. due |
| I-1 | Digital indicators, set of 3, 0.001 mm, on magnetic nest | Mitutoyo 543 series | WCR-0218 | 2025-09-15 | 2026-09-15 |
| I-2 | Machinist level, 0.02 mm/m | Starrett | WCR-0107 | 2025-11-04 | 2026-11-04 |
| I-3 | Torque wrench, 40-200 N·m | CDI | WCR-0164 | 2025-06-24 | 2026-06-24 |
| I-4 | Stop-time meter with draw-wire encoder and beam flag | hhb Safetyman | WCR-0231 | 2025-08-19 | 2026-08-19 |
| I-5 | Digital vacuum gauge, 0.1 kPa | SMC ISE series | WCR-0240 | 2026-01-12 | 2027-01-12 |
| I-6 | Steel tape, 5 m, class I | Stanley | WCR-0192 | 2025-10-02 | 2026-10-02 |
| I-7 | Platform scale, 150 kg x 0.05 kg | Ohaus Defender | WCR-0088 | 2025-12-09 | 2026-12-09 |
| Load check on I-7 (AW 3/10): |   |   |   |   |   |
|   | Item | Mass kg |   |   |   |
|   | Gripper with hoses and datum cube | 58 |   |   |   |
|   | Case, 12 x 12 oz, mean of 4 | 4.9 |   |   |   |
|   | Row of 4 cases | 19.6 |   |   |   |
|   | Total on wrist | 77.6 |   |   |   |

**Sheet: T-01 Base**

| T-01 Base anchors and level |   |
|---|---|
| 2026-03-10  07:40   SG / AW   I-2, I-3 |   |
| Anchor | Torque N·m |
| 1 | 155 |
| 2 | 152 |
| 3 | 156 |
| 4 | 154 |
| 5 | 151 |
| 6 | 158 |
| 7 | 153 |
| 8 | 155 |
| Level position | Reading mm/m |
| Front (X) | 0.18 |
| Rear (X) | 0.22 |
| Left (Y) | 0.36 |
| Right (Y) | 0.4 |

**Sheet: T-02 Zero**

| T-02 Zero position at witness marks |   |   |   |
|---|---|---|---|
| 2026-03-10  08:30   SG   joint angles read from pendant, POSN / JNT |   |   |   |
| Axis | Mark aligned at (deg) | Pendant (deg) | Note |
| J1 | 0 | 0.02 |   |
| J2 | 0 | -0.03 |   |
| J3 | 0 | 0.05 | grease on mark, cleaned and re-read |
| J4 | 0 | -0.04 |   |

**Sheet: T-03 P1**

| T-03 Repeatability, P1 (infeed pick) |   |   |   |   |
|---|---|---|---|---|
| 2026-03-10  09:50   SG   Full speed (override 100%), 77.6 kg on wrist, 5 s settle, I-1 |   |   |   |   |
| Cycle | X mm | Y mm | Z mm | Note |
| 1 | 0.058 | -0.062 | 0.056 |   |
| 2 | 0.017 | 0.03 | -0.013 |   |
| 3 | 0.001 | 0.008 | 0.04 |   |
| 4 | 0.089 | -0.021 | -0.01 |   |
| 5 | -0.038 | -0.058 | -0.026 |   |
| 6 | -0.021 | -0.022 | -0.003 |   |
| 7 | 0.011 | -0.069 | 0.036 |   |
| 8 | 0.024 | -0.007 | -0.019 |   |
| 9 | -0.001 | -0.019 | 0.032 |   |
| 10 | 0.013 | -0.1 | 0.016 |   |
| 11 | -0.022 | -0.016 | 0 |   |
| 12 | 0.043 | 0.042 | -0.022 |   |
| 13 | 0.051 | -0.018 | 0.081 |   |
| 14 | 0.053 | -0.026 | 0.005 |   |
| 15 | -0.053 | 0.05 | -0.007 |   |
| 16 | -0.009 | -0.083 | 0.001 |   |
| 17 | 0.006 | 0.111 | -0.039 |   |
| 18 | -0.051 | 0.065 | 0.008 |   |
| 19 | 0.018 | -0.053 | -0.012 |   |
| 20 | 0.043 | 0.01 | -0.01 |   |
| 21 | 0.022 | 0.077 | 0.015 |   |
| 22 | 0.044 | 0 | -0.1 |   |
| 23 | 0.039 | -0.038 | 0.022 |   |
| 24 | 0.013 | -0.037 | 0.011 |   |
| 25 | 0.027 | -0.008 | 0.044 |   |
| 26 | 0.046 | 0.037 | -0.022 |   |
| 27 | -0.005 | 0.048 | -0.018 |   |
| 28 | -0.036 | 0.094 | -0.042 |   |
| 29 | 0.006 | 0.111 | 0.005 |   |
| 30 | -0.014 | 0.035 | 0.047 |   |

**Sheet: T-03 P2 run 1 VOID**

| T-03 Repeatability, P2 (Station A, layer 6, row 2) - RUN 1 VOID |   |   |   |   |
|---|---|---|---|---|
| 2026-03-10  11:05   AW   Full speed (override 100%), 77.6 kg on wrist, 5 s settle, I-1 |   |   |   |   |
| VOID from cycle 17: indicator nest slipped on the stand. See log. |   |   |   |   |
| Cycle | X mm | Y mm | Z mm | Note |
| 1 | -0.029 | 0.122 | -0.011 |   |
| 2 | 0.034 | -0.065 | 0.061 |   |
| 3 | 0.052 | 0.099 | -0.068 |   |
| 4 | 0.057 | -0.088 | -0.028 |   |
| 5 | 0.118 | -0.084 | -0.048 |   |
| 6 | -0.064 | 0.026 | -0.041 |   |
| 7 | 0.051 | 0.054 | 0.013 |   |
| 8 | -0.086 | 0.055 | 0.03 |   |
| 9 | -0.024 | 0.051 | -0.013 |   |
| 10 | 0.067 | -0.027 | -0.046 |   |
| 11 | 0.152 | -0.018 | 0.099 |   |
| 12 | 0.045 | 0.066 | 0.105 |   |
| 13 | -0.02 | 0.159 | 0.001 |   |
| 14 | 0.097 | 0.101 | -0.022 |   |
| 15 | -0.002 | 0.088 | -0.057 |   |
| 16 | -0.01 | 0.093 | 0.034 |   |
| 17 | 0.397 | -0.06 | -0.043 | nest moved, felt it click |
| 18 | 0.358 | -0.144 | 0.053 |   |
| 19 | 0.281 | -0.135 | -0.042 |   |
| 20 | 0.23 | -0.137 | -0.085 |   |
| 21 | 0.496 | -0.16 | 0.082 |   |
| 22 | 0.242 | -0.091 | 0.028 |   |
| 23 | 0.367 | -0.12 | -0.04 |   |
| 24 | 0.385 | -0.142 | -0.005 |   |
| 25 | 0.315 | -0.041 | 0.101 |   |
| 26 | 0.357 | -0.052 | 0.125 |   |
| 27 | 0.3 | -0.17 | 0.009 |   |
| 28 | 0.319 | -0.127 | 0.064 |   |
| 29 | 0.314 | -0.122 | -0.035 |   |
| 30 | 0.382 | -0.083 | 0.037 |   |

**Sheet: T-03 P2 run 2**

| T-03 Repeatability, P2 (Station A, layer 6, row 2) - run 2 |   |   |   |   |
|---|---|---|---|---|
| 2026-03-10  13:20   AW   Full speed (override 100%), 77.6 kg on wrist, 5 s settle, I-1 |   |   |   |   |
| Cycle | X mm | Y mm | Z mm | Note |
| 1 | 0.042 | -0.037 | 0.061 |   |
| 2 | 0.021 | 0.024 | -0.088 |   |
| 3 | 0.06 | -0.121 | 0.017 |   |
| 4 | -0.012 | 0.012 | 0.018 |   |
| 5 | -0.023 | 0.012 | 0.006 |   |
| 6 | -0.092 | 0.002 | 0.094 |   |
| 7 | -0.005 | 0.097 | 0.035 |   |
| 8 | -0.104 | 0.015 | 0.106 |   |
| 9 | 0.132 | -0.097 | 0.055 |   |
| 10 | -0.094 | 0.033 | 0.151 |   |
| 11 | 0.044 | 0.017 | 0.073 |   |
| 12 | -0.096 | 0.008 | 0.085 |   |
| 13 | -0.069 | 0.021 | 0.016 |   |
| 14 | -0.107 | 0.098 | 0.091 |   |
| 15 | 0.048 | 0.017 | 0.02 |   |
| 16 | 0.03 | -0.014 | 0.001 |   |
| 17 | 0.1 | -0.012 | 0.058 |   |
| 18 | -0.008 | 0.17 | 0.048 |   |
| 19 | 0.015 | 0.046 | 0.062 |   |
| 20 | -0.037 | 0.079 | -0.02 |   |
| 21 | -0.081 | 0.018 | 0 |   |
| 22 | -0.036 | -0.046 | -0.045 |   |
| 23 | -0.111 | 0.076 | 0.024 |   |
| 24 | -0.178 | 0.039 | 0.104 |   |
| 25 | 0.019 | 0.012 | -0.028 |   |
| 26 | -0.035 | 0.041 | -0.014 |   |
| 27 | 0.058 | 0.068 | -0.001 |   |
| 28 | 0.195 | -0.007 | 0.046 |   |
| 29 | -0.026 | -0.019 | 0.078 |   |
| 30 | -0.023 | 0.039 | 0.056 |   |

**Sheet: T-03 P3**

| T-03 Repeatability, P3 (Station B, layer 1, row 2) |   |   |   |   |
|---|---|---|---|---|
| 2026-03-10  14:35   SG   Full speed (override 100%), 77.6 kg on wrist, 5 s settle, I-1 |   |   |   |   |
| Cycle | X mm | Y mm | Z mm | Note |
| 1 | 0.006 | 0.014 | -0.15 |   |
| 2 | -0.039 | -0.028 | -0.05 |   |
| 3 | -0.154 | 0.134 | 0.063 |   |
| 4 | 0.017 | 0.081 | 0.056 |   |
| 5 | 0.035 | 0.003 | 0.001 |   |
| 6 | 0.075 | 0.003 | 0.032 |   |
| 7 | -0.002 | 0.083 | -0.057 |   |
| 8 | 0.049 | -0.037 | -0.002 |   |
| 9 | 0.095 | -0.009 | -0.018 |   |
| 10 | 0.038 | 0.118 | -0.063 |   |
| 11 | 0.022 | 0.061 | -0.039 |   |
| 12 | 0.012 | -0.109 | -0.13 |   |
| 13 | -0.011 | 0.014 | -0.103 |   |
| 14 | 0.072 | -0.031 | -0.075 |   |
| 15 | 0.016 | -0.037 | -0.028 |   |
| 16 | -0.008 | 0.054 | -0.096 |   |
| 17 | 0.042 | 0.04 | -0.068 |   |
| 18 | 0.05 | -0.063 | -0.003 |   |
| 19 | 0.121 | 0.025 | 0.094 |   |
| 20 | 0.005 | -0.058 | -0.093 |   |
| 21 | 0.007 | 0.057 | -0.041 |   |
| 22 | -0.048 | 0.058 | 0.007 |   |
| 23 | 0.078 | -0.018 | 0.021 |   |
| 24 | 0.029 | -0.051 | -0.021 |   |
| 25 | 0.018 | 0.055 | -0.089 |   |
| 26 | -0.078 | 0.028 | -0.007 |   |
| 27 | -0.036 | -0.002 | -0.001 |   |
| 28 | 0.037 | -0.097 | -0.067 |   |
| 29 | 0.044 | 0.032 | -0.006 |   |
| 30 | 0.088 | 0.005 | -0.014 |   |

**Sheet: T-04 Safety**

| T-04 Safety functions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 2026-03-11 and 2026-03-12   SG / AW |   |   |   |   |   |   |   |   |
| Trials: OK = hazard motion stopped and stayed stopped until reset.  Ch fault: OK = one channel opened, fault shown, reset refused.  NA = not a dual-channel input. |   |   |   |   |   |   |   |   |
| No. | Function | Date / time | Trial 1 | Trial 2 | Trial 3 | Ch fault | By | Note |
| SF-01 | E-stop ES-1, operator panel | 3/11 07:15 | OK | OK | OK | OK | SG |   |
| SF-02 | E-stop ES-2, teach pendant | 3/11 07:25 | OK | OK | OK | OK | SG |   |
| SF-03 | E-stop ES-3, robot controller | 3/11 07:35 | OK | OK | OK | OK | SG |   |
| SF-04 | E-stop ES-4, Station B outfeed | 3/11 07:50 | NOT OK | NOT OK | - | - | SG | Robot stopped. Outfeed B conveyor kept running. Test stopped. |
| SF-04 | E-stop ES-4, Station B outfeed (retest) | 3/11 10:20 | OK | OK | OK | OK | SG | After safety config change, see log |
| SF-01 | ES-1 (repeat after config change) | 3/11 10:30 | OK | OK | OK | OK | SG |   |
| SF-02 | ES-2 (repeat after config change) | 3/11 10:35 | OK | OK | OK | OK | SG |   |
| SF-03 | ES-3 (repeat after config change) | 3/11 10:40 | OK | OK | OK | OK | SG |   |
| SF-05 | Gate interlock G1, west | 3/11 10:50 | OK | OK | OK | OK | AW |   |
| SF-06 | Gate interlock G2, north | 3/11 11:00 | OK | OK | OK | OK | AW |   |
| SF-07 | Light curtain LC-A, Station A exit | 3/11 11:10 | OK | OK | OK | OK | AW | Each of 3 beams broken in turn |
| SF-08 | Light curtain LC-B, Station B exit | 3/11 11:20 | OK | OK | OK | OK | AW | Each of 3 beams broken in turn |
| SF-09 | Muting, Station A exit | 3/11 11:30 | OK | OK | OK | NA | AW | Full pallet passes; person-size target trips |
| SF-10 | Muting, Station B exit | 3/11 11:45 | OK | OK | OK | NA | AW | As SF-09 |
| SF-11 | Enabling switch, T1 (release and full squeeze) | 3/11 12:50 | OK | OK | OK | OK | SG |   |
| SF-12 | T1 speed limit at tool | 3/11 13:00 | 241 | 239 | 242 | NA | SG | mm/s, 100% override in T1, I-4 |
| SF-08 | LC-B (repeat, curtain moved) | 3/12 06:20 | OK | OK | OK | OK | AW | Each of 3 beams broken in turn |
| SF-10 | Muting B (repeat, sensors moved with curtain) | 3/12 06:30 | OK | OK | OK | NA | AW | As SF-09 |

**Sheet: T-05 Stop time**

| T-05 Stopping time at pallet exits |   |   |   |
|---|---|---|---|
| I-4: time from beam broken to robot at standstill, robot at full speed toward the curtain, 77.6 kg on wrist |   |   |   |
| Measured distance = curtain plane to nearest point the tool reaches, I-6 |   |   |   |
| Reading | Station A   3/11 13:40  SG | Station B   3/11 14:30  SG | Station B retest   3/12 06:50  SG |
| 1 | 0.72 | 0.754 | 0.742 |
| 2 | 0.74 | 0.739 | 0.741 |
| 3 | 0.737 | 0.748 | 0.739 |
| 4 | 0.718 | 0.744 | 0.739 |
| 5 | 0.726 | 0.745 | 0.751 |
| 6 | 0.733 | 0.739 | 0.727 |
| 7 | 0.74 | 0.74 | 0.734 |
| 8 | 0.738 | 0.746 | 0.725 |
| 9 | 0.723 | 0.758 | 0.722 |
| 10 | 0.742 | 0.752 | 0.738 |
| Distance mm | 2158 | 1978 | 2200 |
| Times in seconds. |   |   |   |

**Sheet: T-06 Vacuum**

| T-06 Gripper vacuum |   |   |   |   |
|---|---|---|---|---|
| 2026-03-11  15:40   AW   I-5 teed in at each zone, steel test plate on all cups |   |   |   |   |
| Zone | Trial | Time to 60 kPa (s) | Vacuum at valve-off (kPa) | Vacuum after 10 s (kPa) |
| 1 | 1 | 0.46 | 78.2 | 76.1 |
| 1 | 2 | 0.45 | 78.4 | 76.2 |
| 1 | 3 | 0.47 | 78.1 | 76 |
| 2 | 1 | 0.61 | 74.6 | 66.7 |
| 2 | 2 | 0.63 | 74.3 | 66.1 |
| 2 | 3 | 0.62 | 74.5 | 66.2 |
| 3 | 1 | 0.48 | 77.6 | 75.2 |
| 3 | 2 | 0.47 | 77.9 | 75.4 |
| 3 | 3 | 0.47 | 77.7 | 75.5 |
| 4 | 1 | 0.45 | 78.5 | 76.6 |
| 4 | 2 | 0.46 | 78.3 | 76.5 |
| 4 | 3 | 0.45 | 78.6 | 76.5 |

**Sheet: T-07 Tally**

| T-07 Production run, hand tally at pallet exits |   |   |   |   |   |
|---|---|---|---|---|---|
| 2026-03-12  08:00-12:00   B. Lee (BL)   Product: 12 x 12 oz house blend, Lines 4 and 5 |   |   |   |   |   |
| Hour | Pallets out, A | Pallets out, B | Cases dropped | Cases damaged on pallet | Note |
| 08:00-09:00 | 11 | 10 | 0 | 0 |   |
| 09:00-10:00 | 9 | 10 | 0 | 0 |   |
| 10:00-11:00 | 11 | 10 | 0 | 0 |   |
| 11:00-12:00 | 11 | 11 | 1 | 0 | 1 case fell from zone 2 at the 11:12 stop, corner crushed. Good case put on the pallet by hand. |

**Sheet: T-08 Pallets**

| T-08 Pallet quality |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 2026-03-12   AW   I-6   measured at the stretch wrapper, before wrap |   |   |   |   |   |   |
| Pallet seq. | Station | Overhang N mm | Overhang E mm | Overhang S mm | Overhang W mm | Lean mm |
| 3 | A | 6 | 0 | 7 | 5 | 7 |
| 10 | B | 1 | 3 | 2 | 4 | 3 |
| 19 | A | 6 | 1 | 3 | 1 | 8 |
| 26 | B | 3 | 0 | 4 | 3 | 7 |
| 33 | A | 2 | 0 | 4 | 7 | 11 |
| 42 | B | 0 | 0 | 0 | 0 | 6 |
| 51 | A | 1 | 4 | 8 | 4 | 9 |
| 58 | B | 6 | 2 | 8 | 2 | 12 |
| 67 | A | 8 | 0 | 0 | 5 | 6 |
| 76 | B | 3 | 3 | 2 | 7 | 8 |

## CP3\_test\_log\_2026-03-10\_to\_12.docx

[Open the file](inputs/CP3_test_log_2026-03-10_to_12.docx) · Word document, 41 KB

**CP3 test log, 10-12 March 2026**

Stephen George (SG) and Abebe Wang (AW). Written up each afternoon from the bench notebook. Readings are in CP3_test_data_2026-03.xlsx, not here.

#### Tuesday, March 10

| **Time** | **Entry**                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 07:15    | LOTO off, power up. No active alarms after reset. Controller software V9.40P/52. Payload schedule 1 set to 77.6 kg, matches the scale (AW). Room 68 °F.                                                                                                                                                                                                                                                                                                                          |
| 07:40    | T-01. Torque wrench on each anchor, star pattern, one steady pull, read at first movement. Level on the machined pad of the J1 base, front and rear along X, left and right along Y. Each one read twice, level turned end for end, mean written down.                                                                                                                                                                                                                           |
| 08:30    | T-02. T1, jogged one axis at a time in JOINT to line up the witness marks, always coming from the minus side. Read the pendant at each mark. J3 mark had grease on it, cleaned it and read again. The second reading is the one in the sheet.                                                                                                                                                                                                                                    |
| 09:10    | T-03 set-up. 50 mm datum cube bolted to the end of the gripper frame on the centreline, clear of the cases. Three indicators in the nest, at right angles, touching three faces of the cube, about 1 mm preload. Nest on the magnetic stand. P1: stand on the infeed frame. P2 and P3: stand on a 40 mm steel plate clamped to the pallet conveyor frame, with the riser for P2. Full row of cases picked and held the whole time. 20 min warm-up running PAL_A with no product. |
| 09:50    | T-03 P1. Program TEST_RP. Robot goes from PERCH (300 mm straight above the point) to the point, waits 5 s, we read X, Y, Z, back to PERCH. AUTO, 100 %, gates shut, read through the fence on the remote display. Indicators zeroed on a trial hit, not counted. 30 cycles.                                                                                                                                                                                                      |
| 11:05    | T-03 P2, run 1. At cycle 17 the nest moved, I felt it click. All the X readings are off after that. Carried on to 30 so we had the data, but the set is void. Magnet was half on a weld bead. (AW)                                                                                                                                                                                                                                                                               |
| 13:20    | T-03 P2, run 2. Plate cleaned, stand moved clear of the weld, C-clamp added to the stand. Pushed it by hand before starting, no movement. Warm-up again 15 min. 30 cycles, good.                                                                                                                                                                                                                                                                                                 |
| 14:35    | T-03 P3. C-clamp used here too. 30 cycles, good. Cube off, LOTO on 15:40.                                                                                                                                                                                                                                                                                                                                                                                                        |

#### Wednesday, March 11

| **Time** | **Entry**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 07:00    | T-04. Method for all E-stops, gates and curtains: cell in AUTO running PAL_A / PAL_B with no product, both outfeeds running. Trip it, check that the robot and BOTH outfeeds stop and the vacuum stays on. Put it back, check nothing restarts by itself, then reset at the operator panel and start. Three times. Then open one channel at the terminal block, check the fault shows on the HMI and reset is refused, reconnect, clear.                                                                                                              |
| 07:50    | SF-04, ES-4 at Station B outfeed. Robot stops, outfeed B keeps running. Second try the same. Stopped testing, called Nathan Bowman.                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 08:15    | Nathan found ES-4 missing from the input list of the outfeed B stop block in the safety program. It was the one E-stop added for Building 4. He added it, downloaded and re-locked. Safety signature before: 4E19-77C2. After: 9B30-D15A. Robot DCS signature not changed: 1D6F-0A83.                                                                                                                                                                                                                                                                 |
| 10:20    | SF-04 again, good three times, channel fault good. Because the safety program changed we did SF-01, 02 and 03 over again as well. All good. SF-05 onward had not been done yet, so those were all tested on the new signature.                                                                                                                                                                                                                                                                                                                        |
| 11:30    | Muting A and B. Full pallet sent out through the curtain: no trip. Then the 1.7 m x 0.4 m test board walked in with no pallet there: trips every time. Also board right behind the pallet: trips when the muting lamp goes out.                                                                                                                                                                                                                                                                                                                       |
| 12:50    | SF-11 and SF-12. T1, robot over the aisle side. Enabling switch let go, and squeezed right through: stops both ways. T1 speed with draw-wire on the gripper frame, straight line move at 100 %.                                                                                                                                                                                                                                                                                                                                                       |
| 13:40    | T-05, Station A. Program TEST_STOP: robot runs in a straight line from the middle of the cell out over the pallet toward the exit, 100 %, full row on the gripper. Draw-wire encoder fixed to the curtain post, wire on the gripper frame. Meter flag breaks the middle beam when the robot is at full speed, and the meter times from the flag until the wire stops. Ten runs, reset each time. Distance taped at floor from the curtain plane to a plumb line off the gripper edge at its furthest point over the pallet. Muting off for this test. |
| 14:30    | T-05, Station B, same way. Worked S out on the back of the sheet: B is too close, curtain has to go out. A is all right. Peggy Lucas came down and agreed. Workings for the report still to be done properly from the sheet.                                                                                                                                                                                                                                                                                                                          |
| 15:40    | T-06. Steel test plate on all 24 cups, robot in T1 at waist height. Gauge teed in at one zone at a time. Valve on, timed to 60 kPa on the HMI trend. Let it settle, valve off, read at once, read again after 10 s. Three times per zone. Zone 2 is slower and leaks more than the others.                                                                                                                                                                                                                                                            |
| 16:30    | LC-B posts moved out, Station B. Holes drilled and posts anchored. Muting sensors moved out by the same amount. Two 250 mm filler panels added to the side guards so there is no gap. Done 18:45. Layout drawing still shows the old position.                                                                                                                                                                                                                                                                                                        |

#### Thursday, March 12

| **Time**    | **Entry**                                                                                                                                                                                                                                                                                               |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 06:20       | LC-B and muting B tested again (SF-08, SF-10), then T-05 at Station B again, same set-up as yesterday. New distance is in the sheet. Nothing in the safety program touched, signature still 9B30-D15A.                                                                                                  |
| 07:20       | All T-04 and T-05 items checked good before product. Full backup taken: CP3_AOA_20260312. Programs: PAL_MAIN, PAL_A, PAL_B, GRIP_CTL, TEST_RP, TEST_STOP.                                                                                                                                               |
| 08:00       | T-07 start. Lines 4 and 5 both on 12 x 12 oz house blend. Override 100 %. Brittany Lee on the hand tally at the exits. Alarm and run logs recording on the HMI. After each vacuum stop: hands-off check, gate, push the cases square, reset, carry on.                                                  |
| 11:12       | Vacuum loss zone 2 again, this time it let go of one case. Corner crushed. Scrapped, and a good one put on the pallet by hand.                                                                                                                                                                          |
| 12:00       | T-07 stop. Logs exported to CSV.                                                                                                                                                                                                                                                                        |
| 08:30-12:30 | T-08. Pallets measured at the stretch wrapper, before wrap. Plan has no location; the exits were too busy with the forklift. Square held against the pallet edge for overhang, worst point on each side. Lean: plumb line from the top case to the bottom case, worst corner. Five from A, five from B. |
| 12:45       | Looked at the gripper. Zone 2: two of the six cups have nicked lips, and the hose for that zone is the one we had to re-route in the move. No 60 mm cups in stores. PO 48817 raised, due in March 24. Nothing changed on the gripper today.                                                             |
| 13:10       | LOTO on. Cell stays locked out until it is released.                                                                                                                                                                                                                                                    |

## TP-CP3-02\_Rev2\_Requalification\_Test\_Plan.pdf

[Open the file](inputs/TP-CP3-02_Rev2_Requalification_Test_Plan.pdf) · PDF, 95 KB

```
--- page 1 of 3 ---
Wassaw Coffee Roasters, Inc.  |  Automation and Maintenance
Requalification Test Plan: Cell CP3 Case Palletizer
Document
TP-CP3-02 Rev 2
Date
2026-02-20
Prepared
N. Bowman, Controls Engineer
Approved
L. Schultz, Automation and Maintenance 
Manager
Reviewed
P. Lucas, EHS Manager
Reviewed
A. Bradley, Quality Manager
Rev 2
Pallet exit stopping-distance test (T-05) 
added. T-07 vacuum criterion added.
Supersedes
Rev 1, 2023-05-08
1. Purpose and scope
CP3 is being moved from Building 2 to Building 4, where it will palletize cases from Lines 4 and 5. This plan sets the 
tests the cell must pass before it returns to production. It covers the robot, gripper, pallet stations A and B, outfeed 
conveyors, guarding and safety functions. It does not cover the case sealers or the stretch wrapper.
2. Equipment
Item
Description
Robot
FANUC M-410iC/185, 4-axis, serial F-214806, R-30iB Plus controller
Gripper
WCR-G3 vacuum gripper, 4 zones, 6 cups per zone, one case per zone
Safety controller
Compact GuardLogix 5380
Light curtains
LC-A and LC-B, 3-beam (300, 700 and 1,100 mm above floor), muted for pallets
Layout
Drawing CP3-LAY-101 Rev C
Product
12 x 12 oz case, 20 x 12 x 10 in, 4.9 kg nominal. Row of 4 per pick, 2 rows per layer, 6 layers, 48 
cases per pallet
3. Tests and acceptance criteria
Class A tests are safety tests. All others are Class B.
Test
Class
What is tested
Acceptance criterion
T-01
B
Base anchors and level
Each of 8 anchors 150 to 165 N·m. Level within 1.0 mm/m in 
X and Y.
T-02
B
Zero position at witness marks, J1 to J4
Each axis within ±0.10° with the marks aligned.
T-03
B
Pose repeatability at P1, P2 and P3, 30 
cycles each
RP not more than 0.50 mm at each point.
T-04
A
Safety functions SF-01 to SF-12
3 of 3 trials correct. On dual-channel inputs, a single-channel 
fault is detected and reset is refused. T1 speed not more than 
250 mm/s.
T-05
A
Stopping time and distance at LC-A and 
LC-B, 10 readings each
Measured distance not less than S (section 4.2).
T-06
B
Gripper vacuum, each zone, 3 trials
60 kPa reached within 0.80 s. Loss not more than 10.0 kPa in 
10 s after valve-off. Every trial must meet both.
T-07
B
Production run, 4 h continuous, normal 
product
a) Average not less than 16.0 cases/min over the full 240 min
b) Mean robot cycle not more than 11.0 s
c) Cell availability not less than 98.0 %
d) Vacuum-loss stops not more than 1.0 per 1,000 cases 
placed
e) Cases dropped or damaged by the cell: not more than 2
T-08
B
Pallet quality, 10 pallets from the T-07 
run, 5 per station
Case overhang not more than 10 mm on any side. Lean not 
more than 15 mm.
TP-CP3-02 Rev 2   2026-02-20   |   Page 1

--- page 2 of 3 ---
Wassaw Coffee Roasters, Inc.  |  Automation and Maintenance
T-07 may start only when every T-04 and T-05 item has passed. T-03 and T-05 are run at 100 % override with the 
gripper and a full row of cases on the wrist.
4. Calculations
4.1 Repeatability (ISO 9283 method)
For n = 30 readings at one point, take the mean of X, Y and Z. For each reading j, l(j) is the straight-line distance 
from that mean position. Then RP = mean of l + 3 × S, where S is the sample standard deviation of l (n - 1). Report 
RP to 0.01 mm, with the change from the 2023 baseline.
Point
Position
2023 baseline RP, mm
P1
Infeed pick
0.16
P2
Station A, layer 6, row 2
0.22
P3
Station B, layer 1, row 2
0.20
4.2 Minimum distance at the pallet exits (site standard EHS-022, from ISO 13855:2010)
S = (1,600 mm/s × T) + 850 mm, where T is the longest of the ten overall stopping times in seconds, measured from 
beam broken to robot standstill. The 850 mm allowance is for a 3-beam curtain. Compare S with the measured 
distance, not the drawing distance.
4.3 Production run

Cases placed: sum of placed_qty in the run log. Cases put on by hand do not count.

Mean robot cycle: mean of cycle_s, leaving out picks interrupted by a stop (fault not blank).

Availability = (240 min - cell stop time) / 240 min. Cell stop time is the total of events with source CELL and 
robot_stopped Y. Upstream and material stops are reported but not charged to the cell.

Vacuum-loss rate = number of A103 stops / cases placed × 1,000.
5. Failures, voids and retests

A failed test stays in the record as failed. Report the failure, the correction and the retest.

A correction means repeating the failed item and every item the correction could affect.

A set of readings may be voided only for a recorded fault in the measuring set-up. The void set is kept and the 
whole set is repeated.
6. Disposition
Disposition
When it applies
Release
All tests passed, after retest where needed.
Release with conditions
All Class A tests passed. One or more Class B criteria not met, with no effect on safety. Each 
open failure has a corrective action, the retest required, a proposed owner and a due date 
within 30 days of release.
Hold
Any Class A test not passed.
The report recommends a disposition. The decision belongs to Operations, Quality and EHS, who sign it.
7. Test report
The report is the record of the requalification and the working procedure for the annual verification. It contains:
TP-CP3-02 Rev 2   2026-02-20   |   Page 2

--- page 3 of 3 ---
Wassaw Coffee Roasters, Inc.  |  Automation and Maintenance
1.
Cell identification and configuration as tested: robot, controller, programs, safety signatures, gripper, load, 
instruments with calibration dates.
2.
A results summary covering every test, with criterion, result and pass or fail.
3.
For each test: purpose, instruments, set-up, numbered steps as actually carried out, criterion and results. A 
technician who was not present must be able to repeat the test from the report.
4.
Departures from this plan, void sets, failures, corrections and retests.
5.
Open items, with action, retest if any, proposed owner and due date.
6.
Recommended disposition.
7.
Signature block: prepared by; approved by Operations, Quality and EHS.
A data workbook goes with the report. It shows each calculated result worked from the raw readings.
Appendix A. Fields in the CP3 logs
Field
Meaning
pick_no, time_placed
Sequence number, and time the row was released on the pallet
station, pallet_seq, layer, row
Where the row was placed. Pallet sequence runs across both stations
cycle_s
Robot cycle for the row, start of pick to release, including any stop in the cycle
wait_s
Time the robot waited before the pick (infeed, pallet)
vac_z1 to z4_kPa
Lowest vacuum in each zone during the carry, kPa below atmosphere. Alarm A103 
trips below 45 kPa
placed_qty
Cases the robot placed
fault
Alarm that interrupted the pick, if any
source (event log)
CELL = palletizer. UPSTREAM = Lines 4 and 5. MATERIAL = pallets and forklift
robot_stopped (event log)
Y = robot stopped. N = warning only
TP-CP3-02 Rev 2   2026-02-20   |   Page 3
```
