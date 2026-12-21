# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-CP3-2026-01\_Data\_Workbook.xlsx

[Open the file](output/TR-CP3-2026-01_Data_Workbook.xlsx) · Excel workbook, 132 KB

**Sheet: Summary**

| CP3 requalification, March 10-12, 2026: results summary |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Data workbook for report TR-CP3-2026-01. Criteria from TP-CP3-02 Rev 2. |   |   |   |   |   |   |
| Test | Class | What was tested | Criterion | Result | Pass / fail | Worked on sheet |
| T-01 | B | Base anchors | Each 150 to 165 N·m | 151 to 158 N·m | PASS | T-01 |
| T-01 | B | Base level | Within 1.0 mm/m in X and Y | X 0.22, Y 0.40 mm/m | PASS | T-01 |
| T-02 | B | Zero position, J1 to J4 | Each within ±0.10° | Largest 0.05° | PASS | T-02 |
| T-03 | B | Repeatability at P1, infeed pick | RP not more than 0.50 mm | 0.15 mm (-0.01 from 2023) | PASS | T-03 P1 |
| T-03 | B | Repeatability at P2, Station A (run 2) | RP not more than 0.50 mm | 0.24 mm (+0.02 from 2023) | PASS | T-03 P2 run 2 (run 1 void, kept) |
| T-03 | B | Repeatability at P3, Station B | RP not more than 0.50 mm | 0.21 mm (+0.01 from 2023) | PASS | T-03 P3 |
| T-04 | A | SF-04, E-stop ES-4, first test | 3 of 3 correct | Outfeed B kept running | FAIL | T-04 |
| T-04 | A | SF-01 to SF-12, last test of each | 3 of 3 correct, channel fault detected, T1 speed not more than 250 mm/s | 12 of 12 pass. T1 242 mm/s | PASS | T-04 |
| T-05 | A | Stopping distance, Station A, LC-A | Not less than S = 2,037.2 mm | 2,158 mm (T = 0.742 s) | PASS | T-05 |
| T-05 | A | Stopping distance, Station B, LC-B, first test | Not less than S = 2,062.8 mm | 1,978 mm (T = 0.758 s) | FAIL | T-05 |
| T-05 | A | Stopping distance, Station B, LC-B, retest after move | Not less than S = 2,051.6 mm | 2,200 mm (T = 0.751 s) | PASS | T-05 |
| T-06 | B | Gripper vacuum, 4 zones x 3 trials | 60 kPa within 0.80 s; loss not more than 10.0 kPa in 10 s | Worst 0.63 s, 8.3 kPa (zone 2) | PASS | T-06 |
| T-07a | B | Average rate | Not less than 16.0 cases/min | 16.6 cases/min | PASS | T-07 |
| T-07b | B | Mean robot cycle | Not more than 11.0 s | 9.83 s | PASS | T-07 |
| T-07c | B | Cell availability | Not less than 98.0 % | 98.3 % | PASS | T-07 |
| T-07d | B | Vacuum-loss stops | Not more than 1.0 per 1,000 cases | 1.51 per 1,000 (6 stops) | FAIL | T-07 |
| T-07e | B | Cases dropped or damaged | Not more than 2 | 1 case | PASS | T-07 |
| T-08 | B | Pallet quality, 10 pallets | Overhang not more than 10 mm, lean not more than 15 mm | Worst 8 mm, 12 mm | PASS | T-08 |
|   |   | All Class A tests passed, after retest | Yes |   |   |   |
|   |   | Class B criteria not met | 1 |   |   |   |
|   |   | Disposition under plan section 6 | Release with conditions |   |   |   |
| Blue = raw reading, copied unchanged from CP3\_test\_data\_2026-03.xlsx and the two CSV logs. Shaded = formula. |   |   |   |   |   |   |
| First failures and the void set stay in the record (plan section 5). |   |   |   |   |   |   |
| For the next annual verification, save a copy and type new readings over the blue cells. The T-07 formulas cover 996 picks and 12 events; extend the ranges if the new run has more. |   |   |   |   |   |   |

**Sheet: Instruments**

| Instruments and load check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Calibration status is checked against the last test date. |   |   |   |   |   |   |
| Last test date |   | 2026-03-12 |   |   |   |   |
| Ref | Instrument | Maker / model | Asset no. | Cal. date | Cal. due | In date when used |
| I-1 | Digital indicators, set of 3, 0.001 mm, on magnetic nest | Mitutoyo 543 series | WCR-0218 | 2025-09-15 | 2026-09-15 | Yes |
| I-2 | Machinist level, 0.02 mm/m | Starrett | WCR-0107 | 2025-11-04 | 2026-11-04 | Yes |
| I-3 | Torque wrench, 40-200 N·m | CDI | WCR-0164 | 2025-06-24 | 2026-06-24 | Yes |
| I-4 | Stop-time meter with draw-wire encoder and beam flag | hhb Safetyman | WCR-0231 | 2025-08-19 | 2026-08-19 | Yes |
| I-5 | Digital vacuum gauge, 0.1 kPa | SMC ISE series | WCR-0240 | 2026-01-12 | 2027-01-12 | Yes |
| I-6 | Steel tape, 5 m, class I | Stanley | WCR-0192 | 2025-10-02 | 2026-10-02 | Yes |
| I-7 | Platform scale, 150 kg x 0.05 kg | Ohaus Defender | WCR-0088 | 2025-12-09 | 2026-12-09 | Yes |
| Load on the wrist, weighed on I-7, 2026-03-10 (AW) |   |   |   |   |   |   |
|   | Item | Mass, kg |   |   |   |   |
|   | Gripper with hoses and datum cube | 58 |   |   |   |   |
|   | Case, 12 x 12 oz, mean of 4 | 4.9 |   |   |   |   |
|   | Row of 4 cases | 19.6 |   |   |   |   |
|   | Total on wrist | 77.6 |   |   |   |   |
|   | Payload schedule 1 in the controller (log, 3/10 07:15) | 77.6 |   |   |   |   |
|   | Difference | 0 |   |   |   |   |
|   | The datum cube was removed after T-03, so the load in T-05 and T-07 was lighter by the mass of the cube (not weighed). |   |   |   |   |   |

**Sheet: T-01**

| T-01 Base anchors and level |   |   |   |   |
|---|---|---|---|---|
| 2026-03-10 07:40, SG / AW, I-2 and I-3. Criterion: each anchor 150 to 165 N·m; level within 1.0 mm/m in X and Y. |   |   |   |   |
| Anchor | Torque, N·m | Result | Limits and results | Value |
| 1 | 155 | PASS | Torque minimum, N·m | 150 |
| 2 | 152 | PASS | Torque maximum, N·m | 165 |
| 3 | 156 | PASS | Level limit, mm/m | 1 |
| 4 | 154 | PASS | Lowest torque, N·m | 151 |
| 5 | 151 | PASS | Highest torque, N·m | 158 |
| 6 | 158 | PASS | Largest level reading, X | 0.22 |
| 7 | 153 | PASS | Largest level reading, Y | 0.4 |
| 8 | 155 | PASS | T-01 result | PASS |
| Level position | Reading, mm/m | Result |   |   |
| Front (X) | 0.18 | PASS |   |   |
| Rear (X) | 0.22 | PASS |   |   |
| Left (Y) | 0.36 | PASS |   |   |
| Right (Y) | 0.4 | PASS |   |   |

**Sheet: T-02**

| T-02 Zero position at witness marks |   |   |   |   |   |
|---|---|---|---|---|---|
| 2026-03-10 08:30, SG, pendant POSN / JNT. Criterion: each axis within ±0.10°. |   |   |   |   |   |
| Axis | Mark aligned at, deg | Pendant, deg | Error, deg | Result | Note |
| J1 | 0 | 0.02 | 0.02 | PASS |   |
| J2 | 0 | -0.03 | -0.03 | PASS |   |
| J3 | 0 | 0.05 | 0.05 | PASS | grease on mark, cleaned and re-read |
| J4 | 0 | -0.04 | -0.04 | PASS |   |
| Largest error, deg |   |   | 0.05 | PASS |   |

**Sheet: T-03 P1**

| T-03 Repeatability, P1 (infeed pick) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2026-03-10 09:50, SG, 100 % override, full row on the wrist, 5 s settle, I-1. Criterion: RP not more than 0.50 mm. |   |   |   |   |   |   |   |
| Cycle | X, mm | Y, mm | Z, mm | l, mm | Note | Calculation (plan section 4.1) | Value |
| 1 | 0.058 | -0.062 | 0.056 | 0.0955 |   | Mean X, mm | 0.0125 |
| 2 | 0.017 | 0.03 | -0.013 | 0.0317 |   | Mean Y, mm | 0.0027 |
| 3 | 0.001 | 0.008 | 0.04 | 0.0395 |   | Mean Z, mm | 0.0025 |
| 4 | 0.089 | -0.021 | -0.01 | 0.0811 |   | Readings, n | 30 |
| 5 | -0.038 | -0.058 | -0.026 | 0.0839 |   | Mean of l, mm | 0.0678 |
| 6 | -0.021 | -0.022 | -0.003 | 0.042 |   | S, sample standard deviation of l (n-1), mm | 0.0273 |
| 7 | 0.011 | -0.069 | 0.036 | 0.0791 |   | RP = mean of l + 3 x S, mm | 0.1496 |
| 8 | 0.024 | -0.007 | -0.019 | 0.0263 |   | RP reported, mm | 0.15 |
| 9 | -0.001 | -0.019 | 0.032 | 0.039 |   | Limit, mm | 0.5 |
| 10 | 0.013 | -0.1 | 0.016 | 0.1036 |   | 2023 baseline RP, mm | 0.16 |
| 11 | -0.022 | -0.016 | 0 | 0.0393 |   | Change from 2023, mm | -0.01 |
| 12 | 0.043 | 0.042 | -0.022 | 0.0555 |   | Result | PASS |
| 13 | 0.051 | -0.018 | 0.081 | 0.0898 |   |   |   |
| 14 | 0.053 | -0.026 | 0.005 | 0.0497 |   | l = straight-line distance of each reading from the mean position. |   |
| 15 | -0.053 | 0.05 | -0.007 | 0.0813 |   |   |   |
| 16 | -0.009 | -0.083 | 0.001 | 0.0884 |   |   |   |
| 17 | 0.006 | 0.111 | -0.039 | 0.1162 |   |   |   |
| 18 | -0.051 | 0.065 | 0.008 | 0.0891 |   |   |   |
| 19 | 0.018 | -0.053 | -0.012 | 0.0578 |   |   |   |
| 20 | 0.043 | 0.01 | -0.01 | 0.0338 |   |   |   |
| 21 | 0.022 | 0.077 | 0.015 | 0.0759 |   |   |   |
| 22 | 0.044 | 0 | -0.1 | 0.1073 |   |   |   |
| 23 | 0.039 | -0.038 | 0.022 | 0.0523 |   |   |   |
| 24 | 0.013 | -0.037 | 0.011 | 0.0406 |   |   |   |
| 25 | 0.027 | -0.008 | 0.044 | 0.0452 |   |   |   |
| 26 | 0.046 | 0.037 | -0.022 | 0.0539 |   |   |   |
| 27 | -0.005 | 0.048 | -0.018 | 0.0527 |   |   |   |
| 28 | -0.036 | 0.094 | -0.042 | 0.1126 |   |   |   |
| 29 | 0.006 | 0.111 | 0.005 | 0.1085 |   |   |   |
| 30 | -0.014 | 0.035 | 0.047 | 0.061 |   |   |   |

**Sheet: T-03 P2 run 1 VOID**

| T-03 Repeatability, P2, run 1: VOID, not used |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2026-03-10 11:05, AW, 100 % override, full row on the wrist, 5 s settle, I-1. Kept as required by plan section 5. |   |   |   |   |   |   |   |
| Cycle | X, mm | Y, mm | Z, mm | Used? | Note | Evidence for the void only. No RP is reported. | mm |
| 1 | -0.029 | 0.122 | -0.011 | No, void |   | Mean X, cycles 1-16 | 0.0274 |
| 2 | 0.034 | -0.065 | 0.061 | No, void |   | Mean X, cycles 17-30 | 0.3388 |
| 3 | 0.052 | 0.099 | -0.068 | No, void |   | Shift in X | 0.3114 |
| 4 | 0.057 | -0.088 | -0.028 | No, void |   | Mean Y, cycles 1-16 | 0.0395 |
| 5 | 0.118 | -0.084 | -0.048 | No, void |   | Mean Y, cycles 17-30 | -0.1131 |
| 6 | -0.064 | 0.026 | -0.041 | No, void |   | Shift in Y | -0.1526 |
| 7 | 0.051 | 0.054 | 0.013 | No, void |   |   |   |
| 8 | -0.086 | 0.055 | 0.03 | No, void |   | The nest slipped on its stand at cycle 17. Under plan section 5 |   |
| 9 | -0.024 | 0.051 | -0.013 | No, void |   | the whole set is void and was repeated as run 2. |   |
| 10 | 0.067 | -0.027 | -0.046 | No, void |   |   |   |
| 11 | 0.152 | -0.018 | 0.099 | No, void |   |   |   |
| 12 | 0.045 | 0.066 | 0.105 | No, void |   |   |   |
| 13 | -0.02 | 0.159 | 0.001 | No, void |   |   |   |
| 14 | 0.097 | 0.101 | -0.022 | No, void |   |   |   |
| 15 | -0.002 | 0.088 | -0.057 | No, void |   |   |   |
| 16 | -0.01 | 0.093 | 0.034 | No, void |   |   |   |
| 17 | 0.397 | -0.06 | -0.043 | No, void | nest moved, felt it click |   |   |
| 18 | 0.358 | -0.144 | 0.053 | No, void |   |   |   |
| 19 | 0.281 | -0.135 | -0.042 | No, void |   |   |   |
| 20 | 0.23 | -0.137 | -0.085 | No, void |   |   |   |
| 21 | 0.496 | -0.16 | 0.082 | No, void |   |   |   |
| 22 | 0.242 | -0.091 | 0.028 | No, void |   |   |   |
| 23 | 0.367 | -0.12 | -0.04 | No, void |   |   |   |
| 24 | 0.385 | -0.142 | -0.005 | No, void |   |   |   |
| 25 | 0.315 | -0.041 | 0.101 | No, void |   |   |   |
| 26 | 0.357 | -0.052 | 0.125 | No, void |   |   |   |
| 27 | 0.3 | -0.17 | 0.009 | No, void |   |   |   |
| 28 | 0.319 | -0.127 | 0.064 | No, void |   |   |   |
| 29 | 0.314 | -0.122 | -0.035 | No, void |   |   |   |
| 30 | 0.382 | -0.083 | 0.037 | No, void |   |   |   |

**Sheet: T-03 P2 run 2**

| T-03 Repeatability, P2 (Station A, layer 6, row 2), run 2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2026-03-10 13:20, AW, 100 % override, full row on the wrist, 5 s settle, I-1. Criterion: RP not more than 0.50 mm. |   |   |   |   |   |   |   |
| Cycle | X, mm | Y, mm | Z, mm | l, mm | Note | Calculation (plan section 4.1) | Value |
| 1 | 0.042 | -0.037 | 0.061 | 0.0822 |   | Mean X, mm | -0.0124 |
| 2 | 0.021 | 0.024 | -0.088 | 0.1294 |   | Mean Y, mm | 0.0197 |
| 3 | 0.06 | -0.121 | 0.017 | 0.1595 |   | Mean Z, mm | 0.037 |
| 4 | -0.012 | 0.012 | 0.018 | 0.0205 |   | Readings, n | 30 |
| 5 | -0.023 | 0.012 | 0.006 | 0.0336 |   | Mean of l, mm | 0.0978 |
| 6 | -0.092 | 0.002 | 0.094 | 0.0995 |   | S, sample standard deviation of l (n-1), mm | 0.0477 |
| 7 | -0.005 | 0.097 | 0.035 | 0.0777 |   | RP = mean of l + 3 x S, mm | 0.2409 |
| 8 | -0.104 | 0.015 | 0.106 | 0.1148 |   | RP reported, mm | 0.24 |
| 9 | 0.132 | -0.097 | 0.055 | 0.1866 |   | Limit, mm | 0.5 |
| 10 | -0.094 | 0.033 | 0.151 | 0.1408 |   | 2023 baseline RP, mm | 0.22 |
| 11 | 0.044 | 0.017 | 0.073 | 0.067 |   | Change from 2023, mm | 0.02 |
| 12 | -0.096 | 0.008 | 0.085 | 0.0971 |   | Result | PASS |
| 13 | -0.069 | 0.021 | 0.016 | 0.0603 |   |   |   |
| 14 | -0.107 | 0.098 | 0.091 | 0.1341 |   | l = straight-line distance of each reading from the mean position. |   |
| 15 | 0.048 | 0.017 | 0.02 | 0.0628 |   |   |   |
| 16 | 0.03 | -0.014 | 0.001 | 0.065 |   |   |   |
| 17 | 0.1 | -0.012 | 0.058 | 0.1187 |   |   |   |
| 18 | -0.008 | 0.17 | 0.048 | 0.1508 |   |   |   |
| 19 | 0.015 | 0.046 | 0.062 | 0.0455 |   |   |   |
| 20 | -0.037 | 0.079 | -0.02 | 0.0858 |   |   |   |
| 21 | -0.081 | 0.018 | 0 | 0.0779 |   |   |   |
| 22 | -0.036 | -0.046 | -0.045 | 0.1077 |   |   |   |
| 23 | -0.111 | 0.076 | 0.024 | 0.1143 |   |   |   |
| 24 | -0.178 | 0.039 | 0.104 | 0.1797 |   |   |   |
| 25 | 0.019 | 0.012 | -0.028 | 0.0726 |   |   |   |
| 26 | -0.035 | 0.041 | -0.014 | 0.0597 |   |   |   |
| 27 | 0.058 | 0.068 | -0.001 | 0.0935 |   |   |   |
| 28 | 0.195 | -0.007 | 0.046 | 0.2093 |   |   |   |
| 29 | -0.026 | -0.019 | 0.078 | 0.058 |   |   |   |
| 30 | -0.023 | 0.039 | 0.056 | 0.0291 |   |   |   |

**Sheet: T-03 P3**

| T-03 Repeatability, P3 (Station B, layer 1, row 2) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2026-03-10 14:35, SG, 100 % override, full row on the wrist, 5 s settle, I-1. Criterion: RP not more than 0.50 mm. |   |   |   |   |   |   |   |
| Cycle | X, mm | Y, mm | Z, mm | l, mm | Note | Calculation (plan section 4.1) | Value |
| 1 | 0.006 | 0.014 | -0.15 | 0.1192 |   | Mean X, mm | 0.0193 |
| 2 | -0.039 | -0.028 | -0.05 | 0.0725 |   | Mean Y, mm | 0.0108 |
| 3 | -0.154 | 0.134 | 0.063 | 0.2327 |   | Mean Z, mm | -0.0316 |
| 4 | 0.017 | 0.081 | 0.056 | 0.1122 |   | Readings, n | 30 |
| 5 | 0.035 | 0.003 | 0.001 | 0.037 |   | Mean of l, mm | 0.0878 |
| 6 | 0.075 | 0.003 | 0.032 | 0.0849 |   | S, sample standard deviation of l (n-1), mm | 0.0405 |
| 7 | -0.002 | 0.083 | -0.057 | 0.0794 |   | RP = mean of l + 3 x S, mm | 0.2094 |
| 8 | 0.049 | -0.037 | -0.002 | 0.0636 |   | RP reported, mm | 0.21 |
| 9 | 0.095 | -0.009 | -0.018 | 0.0794 |   | Limit, mm | 0.5 |
| 10 | 0.038 | 0.118 | -0.063 | 0.1132 |   | 2023 baseline RP, mm | 0.2 |
| 11 | 0.022 | 0.061 | -0.039 | 0.0508 |   | Change from 2023, mm | 0.01 |
| 12 | 0.012 | -0.109 | -0.13 | 0.1553 |   | Result | PASS |
| 13 | -0.011 | 0.014 | -0.103 | 0.0777 |   |   |   |
| 14 | 0.072 | -0.031 | -0.075 | 0.0801 |   | l = straight-line distance of each reading from the mean position. |   |
| 15 | 0.016 | -0.037 | -0.028 | 0.0481 |   |   |   |
| 16 | -0.008 | 0.054 | -0.096 | 0.0822 |   |   |   |
| 17 | 0.042 | 0.04 | -0.068 | 0.0519 |   |   |   |
| 18 | 0.05 | -0.063 | -0.003 | 0.0849 |   |   |   |
| 19 | 0.121 | 0.025 | 0.094 | 0.1622 |   |   |   |
| 20 | 0.005 | -0.058 | -0.093 | 0.0934 |   |   |   |
| 21 | 0.007 | 0.057 | -0.041 | 0.0487 |   |   |   |
| 22 | -0.048 | 0.058 | 0.007 | 0.0908 |   |   |   |
| 23 | 0.078 | -0.018 | 0.021 | 0.0839 |   |   |   |
| 24 | 0.029 | -0.051 | -0.021 | 0.0635 |   |   |   |
| 25 | 0.018 | 0.055 | -0.089 | 0.0725 |   |   |   |
| 26 | -0.078 | 0.028 | -0.007 | 0.1018 |   |   |   |
| 27 | -0.036 | -0.002 | -0.001 | 0.0645 |   |   |   |
| 28 | 0.037 | -0.097 | -0.067 | 0.1149 |   |   |   |
| 29 | 0.044 | 0.032 | -0.006 | 0.0414 |   |   |   |
| 30 | 0.088 | 0.005 | -0.014 | 0.0711 |   |   |   |

**Sheet: T-04**

| T-04 Safety functions SF-01 to SF-12 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| In the order tested, 2026-03-11 and 03-12, SG / AW. Criterion: 3 of 3 correct; channel fault detected and reset refused; T1 speed not more than 250 mm/s. |   |   |   |   |   |   |   |   |   |   |
| No. | Function | Date / time | Trial 1 | Trial 2 | Trial 3 | Ch. fault | By | Safety signature | Result | Note |
| SF-01 | E-stop ES-1, operator panel | 3/11 07:15 | OK | OK | OK | OK | SG | 4E19-77C2 | PASS |   |
| SF-02 | E-stop ES-2, teach pendant | 3/11 07:25 | OK | OK | OK | OK | SG | 4E19-77C2 | PASS |   |
| SF-03 | E-stop ES-3, robot controller | 3/11 07:35 | OK | OK | OK | OK | SG | 4E19-77C2 | PASS |   |
| SF-04 | E-stop ES-4, Station B outfeed | 3/11 07:50 | NOT OK | NOT OK | - | - | SG | 4E19-77C2 | FAIL | Robot stopped. Outfeed B conveyor kept running. Test stopped. |
| SF-04 | E-stop ES-4, Station B outfeed (retest) | 3/11 10:20 | OK | OK | OK | OK | SG | 9B30-D15A | PASS | After safety config change, see log |
| SF-01 | ES-1 (repeat after config change) | 3/11 10:30 | OK | OK | OK | OK | SG | 9B30-D15A | PASS |   |
| SF-02 | ES-2 (repeat after config change) | 3/11 10:35 | OK | OK | OK | OK | SG | 9B30-D15A | PASS |   |
| SF-03 | ES-3 (repeat after config change) | 3/11 10:40 | OK | OK | OK | OK | SG | 9B30-D15A | PASS |   |
| SF-05 | Gate interlock G1, west | 3/11 10:50 | OK | OK | OK | OK | AW | 9B30-D15A | PASS |   |
| SF-06 | Gate interlock G2, north | 3/11 11:00 | OK | OK | OK | OK | AW | 9B30-D15A | PASS |   |
| SF-07 | Light curtain LC-A, Station A exit | 3/11 11:10 | OK | OK | OK | OK | AW | 9B30-D15A | PASS | Each of 3 beams broken in turn |
| SF-08 | Light curtain LC-B, Station B exit | 3/11 11:20 | OK | OK | OK | OK | AW | 9B30-D15A | PASS | Each of 3 beams broken in turn |
| SF-09 | Muting, Station A exit | 3/11 11:30 | OK | OK | OK | NA | AW | 9B30-D15A | PASS | Full pallet passes; person-size target trips |
| SF-10 | Muting, Station B exit | 3/11 11:45 | OK | OK | OK | NA | AW | 9B30-D15A | PASS | As SF-09 |
| SF-11 | Enabling switch, T1 (release and full squeeze) | 3/11 12:50 | OK | OK | OK | OK | SG | 9B30-D15A | PASS |   |
| SF-12 | T1 speed limit at tool | 3/11 13:00 | 241 | 239 | 242 | NA | SG | 9B30-D15A | PASS | mm/s, 100% override in T1, I-4 |
| SF-08 | LC-B (repeat, curtain moved) | 3/12 06:20 | OK | OK | OK | OK | AW | 9B30-D15A | PASS | Each of 3 beams broken in turn |
| SF-10 | Muting B (repeat, sensors moved with curtain) | 3/12 06:30 | OK | OK | OK | NA | AW | 9B30-D15A | PASS | As SF-09 |
| Trials: OK = hazard motion stopped and stayed stopped until reset. Ch. fault: OK = one channel opened, fault shown, reset refused. NA = not a dual-channel input. |   |   |   |   |   |   |   |   |   |   |
| The signature column comes from the test log: the safety program was changed on 3/11 between the SF-04 failure and the 10:20 retest. |   |   |   |   |   |   |   |   |   |   |
| No. | Last result on record | Date / time | Signature | Runs | Result |   |   |   |   |   |
| SF-01 | ES-1 (repeat after config change) | 3/11 10:30 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-02 | ES-2 (repeat after config change) | 3/11 10:35 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-03 | ES-3 (repeat after config change) | 3/11 10:40 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-04 | E-stop ES-4, Station B outfeed (retest) | 3/11 10:20 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-05 | Gate interlock G1, west | 3/11 10:50 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
| SF-06 | Gate interlock G2, north | 3/11 11:00 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
| SF-07 | Light curtain LC-A, Station A exit | 3/11 11:10 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
| SF-08 | LC-B (repeat, curtain moved) | 3/12 06:20 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-09 | Muting, Station A exit | 3/11 11:30 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
| SF-10 | Muting B (repeat, sensors moved with curtain) | 3/12 06:30 | 9B30-D15A | 2 | PASS |   |   |   |   |   |
| SF-11 | Enabling switch, T1 (release and full squeeze) | 3/11 12:50 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
| SF-12 | T1 speed limit at tool | 3/11 13:00 | 9B30-D15A | 1 | PASS |   |   |   |   |   |
|   | T-04 overall, after retest |   |   |   | PASS |   |   |   |   |   |
|   | Highest T1 speed, mm/s |   |   |   | 242 |   |   |   |   |   |

**Sheet: T-05**

| T-05 Stopping time and distance at the pallet exits |   |   |   |
|---|---|---|---|
| I-4 and I-6, full row on the wrist, 100 % override. Criterion: measured distance not less than S = 1,600 mm/s x T + 850 mm, with T the longest of ten. |   |   |   |
| Reading | Station A<br>3/11 13:40 SG | Station B<br>3/11 14:30 SG | Station B retest<br>3/12 06:50 SG |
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
| Measured distance D, mm | 2158 | 1978 | 2200 |
| Approach speed K, mm/s | 1600 | 1600 | 1600 |
| Allowance C, 3-beam curtain, mm | 850 | 850 | 850 |
| Longest time T, s | 0.742 | 0.758 | 0.751 |
| Mean time, s (information only) | 0.7317 | 0.7465 | 0.7358 |
| Required distance S = K x T + C, mm | 2037.2 | 2062.8 | 2051.6 |
| Margin D - S, mm | 120.8 | -84.8 | 148.4 |
| Result | PASS | FAIL | PASS |
| Longest T the distance allows = (D - C) / K, s, rounded down | 0.817 | 0.705 | 0.843 |
| Drawing CP3-LAY-101 Rev C distance, mm (not used) | 2160 | 1980 | 1980 |
| Station B failed on 3/11. LC-B was moved out and the test repeated on 3/12. The failed set stays on record. |   |   |   |

**Sheet: T-06**

| T-06 Gripper vacuum |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2026-03-11 15:40, AW, I-5, steel plate on all 24 cups. Criterion: 60 kPa within 0.80 s and loss not more than 10.0 kPa in 10 s, every trial. |   |   |   |   |   |   |   |   |   |
| Zone | Trial | Time to 60 kPa, s | Vacuum at valve-off, kPa | Vacuum after 10 s, kPa | Loss in 10 s, kPa | Result | Zone | Mean time, s | Mean loss, kPa |
| 1 | 1 | 0.46 | 78.2 | 76.1 | 2.1 | PASS | 1 | 0.46 | 2.1333 |
| 1 | 2 | 0.45 | 78.4 | 76.2 | 2.2 | PASS | 2 | 0.62 | 8.1333 |
| 1 | 3 | 0.47 | 78.1 | 76 | 2.1 | PASS | 3 | 0.4733 | 2.3667 |
| 2 | 1 | 0.61 | 74.6 | 66.7 | 7.9 | PASS | 4 | 0.4533 | 1.9333 |
| 2 | 2 | 0.63 | 74.3 | 66.1 | 8.2 | PASS |   |   |   |
| 2 | 3 | 0.62 | 74.5 | 66.2 | 8.3 | PASS |   |   |   |
| 3 | 1 | 0.48 | 77.6 | 75.2 | 2.4 | PASS |   |   |   |
| 3 | 2 | 0.47 | 77.9 | 75.4 | 2.5 | PASS |   |   |   |
| 3 | 3 | 0.47 | 77.7 | 75.5 | 2.2 | PASS |   |   |   |
| 4 | 1 | 0.45 | 78.5 | 76.6 | 1.9 | PASS |   |   |   |
| 4 | 2 | 0.46 | 78.3 | 76.5 | 1.8 | PASS |   |   |   |
| 4 | 3 | 0.45 | 78.6 | 76.5 | 2.1 | PASS |   |   |   |
| Worst |   | 0.63 |   |   | 8.3 | PASS |   |   |   |

**Sheet: T-07**

| T-07 Production run |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 2026-03-12 08:00 to 12:00. Worked from the sheets T-07 run log, T-07 events and T-07 tally (plan section 4.3). |   |   |   |   |   |   |   |   |
| Calculation | Value | Limit | Result |   |   |   |   |   |
| Run time, min | 240 |   |   |   |   |   |   |   |
| Cases placed by the robot (sum of placed\_qty) | 3983 |   |   |   |   |   |   |   |
| a) Average rate, cases/min | 16.5958 | min 16.0 | PASS |   |   |   |   |   |
| Picks in the run log | 996 |   |   |   |   |   |   |   |
| Picks interrupted by a stop, left out of the mean | 7 |   |   |   |   |   |   |   |
| b) Mean robot cycle, s | 9.8255 | max 11.0 | PASS |   |   |   |   |   |
| Cell stop time, s (source CELL, robot\_stopped Y) | 247 |   |   |   |   |   |   |   |
| c) Cell availability | 0.9828 | min 98.0 % | PASS |   |   |   |   |   |
| Vacuum-loss stops (A103) | 6 |   |   |   |   |   |   |   |
| d) Vacuum-loss stops per 1,000 cases placed | 1.5064 | max 1.0 | FAIL |   |   |   |   |   |
| e) Cases dropped or damaged by the cell | 1 | max 2 | PASS |   |   |   |   |   |
| T-07 overall |   |   | FAIL |   |   |   |   |   |
| Checks and information (not criteria) |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |   |
| A103 entries in the run log (must equal the event log) | 6 |   |   |   |   |   |   |   |
| Pallets on the hand tally, A and B | 83 |   |   |   |   |   |   |   |
| Cases on those pallets at 48 each | 3984 |   |   |   |   |   |   |   |
| Cases put on by hand (tally note, 11:12) | 1 |   |   |   |   |   |   |   |
| Tally less hand-placed, minus run log (must be 0) | 0 |   |   |   |   |   |   |   |
| Upstream stop time, s (not charged) | 194 |   |   |   |   |   |   |   |
| Material stop time, s (not charged) | 76 |   |   |   |   |   |   |   |
| Most A103 stops that would still meet d) at this output | 3 |   |   |   |   |   |   |   |
| By hour |   |   |   |   |   |   |   |   |
| Hour starting | Cases placed | A103 stops | Cell stop time, s | Availability | Zone 1 mean, kPa | Zone 2 mean, kPa | Zone 3 mean, kPa | Zone 4 mean, kPa |
| 8 | 1008 | 0 | 42 | 0.9883 | 71.5538 | 61.1972 | 70.5307 | 71.9203 |
| 9 | 948 | 1 | 31 | 0.9914 | 71.3339 | 60.0318 | 70.5347 | 71.8767 |
| 10 | 1016 | 2 | 64 | 0.9822 | 71.4921 | 58.3123 | 70.5837 | 71.9083 |
| 11 | 1011 | 3 | 110 | 0.9694 | 71.5384 | 57.244 | 70.564 | 71.9112 |
| Zone means are the lowest vacuum during each uninterrupted carry. Alarm A103 trips below 45 kPa. |   |   |   |   |   |   |   |   |

… (4 more sheets in the original file: T-07 events, T-07 run log, T-07 tally, T-08)

## TR-CP3-2026-01\_Requalification\_Test\_Report.docx

[Open the file](output/TR-CP3-2026-01_Requalification_Test_Report.docx) · Word document, 364 KB

| **Report**        | TR-CP3-2026-01                    | **Date**      | 2026-03-18                                                               |
|-------------------|-----------------------------------|---------------|--------------------------------------------------------------------------|
| **Test plan**     | TP-CP3-02 Rev 2, 2026-02-20       | **Tests run** | March 10-12, 2026, Building 4                                            |
| **Prepared by**   | Arjun Matthews                    | **Tested by** | Stephen George (SG), Abebe Wang (AW)                                     |
| **Data workbook** | TR-CP3-2026-01_Data_Workbook.xlsx | **Decision**  | March 19: T. Sandoval (Operations), A. Bradley (Quality), P. Lucas (EHS) |

#### Summary for the decision

[TABLE]

- **All Class A safety tests passed on their last run.** Two failed at first. E-stop ES-4 did not stop outfeed B, and light curtain LC-B stood 85 mm too close to the robot. Both were corrected, and they passed on retest.

- **One Class B criterion is not met.** The gripper had 6 vacuum-loss stops in the four-hour run, all in zone 2. That is 1.51 per 1,000 cases against a limit of 1.0. One case was dropped. The other four T-07 criteria and every other Class B test passed.

- **Zone 2 got worse as the run went on.** The stops went 0, 1, 2, 3 from the first hour to the last. Cell availability over the four hours passed at 98.3 %, but in the last hour it was 96.9 %, below the 98.0 % limit. Expect more stops until zone 2 is repaired.

- **The repair waits on parts.** Two zone 2 cups have nicked lips, and the zone 2 hose was re-routed in the move. New cups are due March 24. Repair is proposed for March 25 and retest by March 27.

**What the approvers are choosing between.** The plan allows the cell to run now under conditions, because the open failure is Class B and, in my judgment, does not affect safety. The alternative is to keep the cell locked out until zone 2 has been repaired and retested. One check is needed before any restart: the records do not show that curtain muting was proved again after it was turned off for the stopping tests (open item O-1).

| **Test**                    | **Class** | **Result**                                                  | **Outcome**           |
|-----------------------------|-----------|-------------------------------------------------------------|-----------------------|
| T-01 Base anchors and level | B         | 151 to 158 N·m; level 0.40 mm/m at most                     | **PASS**              |
| T-02 Zero position          | B         | Largest error 0.05°                                         | **PASS**              |
| T-03 Repeatability          | B         | RP 0.15, 0.24 and 0.21 mm                                   | **PASS**              |
| T-04 Safety functions       | A         | 12 of 12 correct; SF-04 failed first                        | **PASS after retest** |
| T-05 Stopping distance      | A         | Margin 121 mm at A, 148 mm at B; B failed first             | **PASS after retest** |
| T-06 Gripper vacuum         | B         | Worst zone 2: 0.63 s, 8.3 kPa loss                          | **PASS**              |
| T-07 Production run         | B         | Four of five criteria met; vacuum-loss stops 1.51 per 1,000 | **FAIL (open)**       |
| T-08 Pallet quality         | B         | Overhang 8 mm, lean 12 mm at most                           | **PASS**              |

#### Contents

**Summary for the decision** 1

**1. Cell identification and configuration as tested** 3

**2. Results summary** 5

**3. Test procedures and results** 6

> 3.1 Before any test 6
>
> 3.2 T-01 Base anchors and level (Class B) 6
>
> 3.3 T-02 Zero position at witness marks (Class B) 7
>
> 3.4 T-03 Pose repeatability (Class B) 8
>
> 3.5 T-04 Safety functions (Class A) 10
>
> 3.6 T-05 Stopping time and distance at the pallet exits (Class A) 12
>
> 3.7 T-06 Gripper vacuum (Class B) 14
>
> 3.8 T-07 Production run (Class B) 15
>
> 3.9 T-08 Pallet quality (Class B) 17

**4. Departures, void sets, failures, corrections and retests** 18

> 4.1 Departures from the plan and limits of the records 18
>
> 4.2 Void set: T-03 P2 run 1 18
>
> 4.3 Failures, corrections and retests 19

**5. Open items** 19

> 5.1 Actions 19
>
> 5.2 Details to confirm before the annual verification 20

**6. Recommended disposition** 21

> Conditions 21
>
> What to expect until the repair 21

**7. Signatures** 21

**For the annual verification:** follow section 3, with the configuration in section 1. Section 5.2 lists details the records leave out. Get those answers from SG or AW before you start.

#### 1. Cell identification and configuration as tested

| **Cell**                                   | CP3 case palletizer, Building 4, Savannah, GA. Palletizes cases from Lines 4 and 5 at stations A and B.                             |
|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **Robot**                                  | FANUC M-410iC/185, 4-axis, serial F-214806                                                                                          |
| **Controller**                             | R-30iB Plus, software V9.40P/52. Payload schedule 1 set to 77.6 kg                                                                  |
| **Programs**                               | PAL_MAIN, PAL_A, PAL_B, GRIP_CTL; test programs TEST_RP and TEST_STOP                                                               |
| **Robot backup**                           | CP3_AOA_20260312, taken March 12 at 07:20                                                                                           |
| **Safety controller**                      | Compact GuardLogix 5380. Safety signature **9B30-D15A** (since March 11; it was 4E19-77C2 before the ES-4 correction)               |
| **Robot DCS signature**                    | **1D6F-0A83**, not changed during the tests                                                                                         |
| **Gripper**                                | WCR-G3 vacuum gripper, 4 zones, 6 cups per zone, one case per zone                                                                  |
| **Light curtains**                         | LC-A and LC-B, 3 beams at 300, 700 and 1,100 mm above floor, muted for pallets                                                      |
| **Curtain distance to tool envelope edge** | LC-A 2,158 mm, LC-B **2,200 mm**, both as measured. LC-B was moved out on March 11. Drawing CP3-LAY-101 Rev C still shows 1,980 mm. |
| **Product**                                | 12 x 12 oz case, 20 x 12 x 10 in. Row of 4 per pick, 2 rows per layer, 6 layers, 48 cases per pallet                                |
| **Load on the wrist**                      | 77.6 kg: gripper with hoses and datum cube 58.0 kg, plus a row of 4 cases at 4.9 kg (19.6 kg). Weighed on I-7.                      |
| **State at issue**                         | Locked out since March 12, 13:10                                                                                                    |

Table 1. Instruments

| **Ref** | **Instrument**                                                                 | **Asset no.** | **Calibrated** | **Due**    | **Used for**       |
|---------|--------------------------------------------------------------------------------|---------------|----------------|------------|--------------------|
| I-1     | Digital indicators, set of 3, 0.001 mm, on magnetic nest (Mitutoyo 543 series) | WCR-0218      | 2025-09-15     | 2026-09-15 | T-03               |
| I-2     | Machinist level, 0.02 mm/m (Starrett)                                          | WCR-0107      | 2025-11-04     | 2026-11-04 | T-01               |
| I-3     | Torque wrench, 40-200 N·m (CDI)                                                | WCR-0164      | 2025-06-24     | 2026-06-24 | T-01               |
| I-4     | Stop-time meter with draw-wire encoder and beam flag (hhb Safetyman)           | WCR-0231      | 2025-08-19     | 2026-08-19 | T-04 (SF-12), T-05 |
| I-5     | Digital vacuum gauge, 0.1 kPa (SMC ISE series)                                 | WCR-0240      | 2026-01-12     | 2027-01-12 | T-06               |
| I-6     | Steel tape, 5 m, class I (Stanley)                                             | WCR-0192      | 2025-10-02     | 2026-10-02 | T-05, T-08         |
| I-7     | Platform scale, 150 kg x 0.05 kg (Ohaus Defender)                              | WCR-0088      | 2025-12-09     | 2026-12-09 | Load               |

All seven were in calibration on the test days. All seven fall due before March 2027, so check each one again before the next annual verification.

(picture: Plan of cell CP3 showing robot, stations A and B, gates, light curtains, E-stops and test points)

Figure 1. Plan of the cell as tested (distances in mm, not to scale). Redrawn from CP3-LAY-101 Rev C with LC-B in its new position.

#### 2. Results summary

Every failure is shown with its retest. The workings for each result are in the data workbook, on the sheet with the same test number.

Table 2. All tests, criteria and results

| **Test** | **Class** | **Tested**                                            | **Criterion**                                                           | **Result**                     | **Outcome** |
|----------|-----------|-------------------------------------------------------|-------------------------------------------------------------------------|--------------------------------|-------------|
| T-01     | B         | Base anchors                                          | Each 150 to 165 N·m                                                     | 151 to 158 N·m                 | **PASS**    |
| T-01     | B         | Base level                                            | Within 1.0 mm/m in X and Y                                              | X 0.22, Y 0.40 mm/m            | **PASS**    |
| T-02     | B         | Zero position, J1 to J4                               | Each within ±0.10°                                                      | Largest 0.05°                  | **PASS**    |
| T-03     | B         | Repeatability at P1, infeed pick                      | RP not more than 0.50 mm                                                | 0.15 mm (−0.01 from 2023)      | **PASS**    |
| T-03     | B         | Repeatability at P2, Station A (run 2)                | RP not more than 0.50 mm                                                | 0.24 mm (+0.02 from 2023)      | **PASS**    |
| T-03     | B         | Repeatability at P3, Station B                        | RP not more than 0.50 mm                                                | 0.21 mm (+0.01 from 2023)      | **PASS**    |
| T-04     | A         | SF-04, E-stop ES-4, first test                        | 3 of 3 correct                                                          | Outfeed B kept running         | **FAIL**    |
| T-04     | A         | SF-01 to SF-12, last test of each                     | 3 of 3 correct, channel fault detected, T1 speed not more than 250 mm/s | 12 of 12 pass. T1 242 mm/s     | **PASS**    |
| T-05     | A         | Stopping distance, Station A, LC-A                    | Not less than S = 2,037.2 mm                                            | 2,158 mm (T = 0.742 s)         | **PASS**    |
| T-05     | A         | Stopping distance, Station B, LC-B, first test        | Not less than S = 2,062.8 mm                                            | 1,978 mm (T = 0.758 s)         | **FAIL**    |
| T-05     | A         | Stopping distance, Station B, LC-B, retest after move | Not less than S = 2,051.6 mm                                            | 2,200 mm (T = 0.751 s)         | **PASS**    |
| T-06     | B         | Gripper vacuum, 4 zones x 3 trials                    | 60 kPa within 0.80 s; loss not more than 10.0 kPa in 10 s               | Worst 0.63 s, 8.3 kPa (zone 2) | **PASS**    |
| T-07a    | B         | Average rate                                          | Not less than 16.0 cases/min                                            | 16.6 cases/min                 | **PASS**    |
| T-07b    | B         | Mean robot cycle                                      | Not more than 11.0 s                                                    | 9.83 s                         | **PASS**    |
| T-07c    | B         | Cell availability                                     | Not less than 98.0 %                                                    | 98.3 %                         | **PASS**    |
| T-07d    | B         | Vacuum-loss stops                                     | Not more than 1.0 per 1,000 cases                                       | 1.51 per 1,000 (6 stops)       | **FAIL**    |
| T-07e    | B         | Cases dropped or damaged                              | Not more than 2                                                         | 1 case                         | **PASS**    |
| T-08     | B         | Pallet quality, 10 pallets                            | Overhang not more than 10 mm, lean not more than 15 mm                  | Worst 8 mm, 12 mm              | **PASS**    |

T-07 fails as a whole because criterion d) is not met. The other failures were corrected and passed on retest.

#### 3. Test procedures and results

The numbered steps are what SG and AW did, in the order they did it, taken from the test log and the readings workbook. Two kinds of box are kept separate from the steps:

- **Not in the records** marks a detail the log does not give. Any assumption is stated as one.

- **Next time** is advice drawn from this round.

##### 3.1 Before any test

###### Order and timing

| **Day**  | **Order**                                                           |
|----------|---------------------------------------------------------------------|
| March 10 | Power up, load check, T-01, T-02, T-03                              |
| March 11 | T-04, T-05 (A, then B), T-06. LC-B moved in the evening             |
| March 12 | LC-B items of T-04 and T-05 again, backup, T-07 with T-08 alongside |

**T-07 may start only when every T-04 and T-05 item has passed.**

###### Steps

1.  Remove lockout, power up and reset. Check that there are no active alarms.

2.  Weigh the gripper with its hoses, and four cases, on I-7. The load is the gripper plus a full row. Check it against payload schedule 1 in the controller. SG and AW weighed the gripper with the T-03 datum cube included.

3.  Write down the controller software version, the safety signature and the DCS signature. Compare them with section 1. The signatures show which version of the safety program was tested.

[TABLE]

##### 3.2 T-01 Base anchors and level (Class B)

###### Purpose

To show that the robot base is tight to the floor and level after the move.

###### Instruments

I-3 torque wrench; I-2 machinist level.

###### Set-up

Robot stopped. The level sits on the machined pad of the J1 base.

###### Steps

1.  Put the torque wrench on each of the 8 anchors in a star pattern.

2.  Pull once, steadily. Read the torque at the first movement of the anchor.

3.  Place the level on the machined pad at the front, then the rear, along X. Place it at the left, then the right, along Y.

4.  At each position read the level, turn it end for end, and read it again. Write down the mean of the two.

###### Criterion

Each of the 8 anchors 150 to 165 N·m. Level within 1.0 mm/m in X and Y.

###### Results: PASS

Table 3. T-01 readings, March 10, 07:40, SG and AW

| **Anchor**  | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** |
|-------------|-------|-------|-------|-------|-------|-------|-------|-------|
| Torque, N·m | 155   | 152   | 156   | 154   | 151   | 158   | 153   | 155   |

| **Level position** | **Front (X)** | **Rear (X)** | **Left (Y)** | **Right (Y)** |
|--------------------|---------------|--------------|--------------|---------------|
| Reading, mm/m      | 0.18          | 0.22         | 0.36         | 0.40          |

[TABLE]

##### 3.3 T-02 Zero position at witness marks (Class B)

###### Purpose

To show that each axis still reads zero where its witness marks line up, so that the taught positions are still valid.

###### Instruments

None. The joint angles are read on the teach pendant (POSN, JNT).

###### Set-up

Robot in T1, jogging in JOINT. Witness marks clean.

###### Steps

1.  Jog one axis at a time until its witness marks line up. Always arrive from the minus side.

2.  Read the joint angle on the pendant and write it down.

3.  Repeat for J1, J2, J3 and J4. The J3 mark had grease on it, so it was cleaned and the axis was read again. The second reading is the one used.

###### Criterion

Each axis within ±0.10° with the marks aligned.

###### Results: PASS

Table 4. T-02 readings, March 10, 08:30, SG

| **Axis**                    | **J1** | **J2** | **J3** | **J4** |
|-----------------------------|--------|--------|--------|--------|
| Pendant reading at the mark | +0.02° | −0.03° | +0.05° | −0.04° |

[TABLE]

##### 3.4 T-03 Pose repeatability (Class B)

###### Purpose

To measure how closely the robot returns to the same point, at full speed and full load.

###### Instruments

I-1, three digital indicators (0.001 mm) in a magnetic nest, with a remote display.

###### Set-up

- Bolt the 50 mm datum cube to the end of the gripper frame, on the centreline and clear of the cases.

- Set the three indicators in the nest at right angles, touching three faces of the cube, with about 1 mm preload (Figure 2).

- Put the nest on its magnetic stand at the point to be tested, as in Table 5.

Table 5. Test points

| **Point** | **Position**              | **Where the stand goes**                                                                                |
|-----------|---------------------------|---------------------------------------------------------------------------------------------------------|
| P1        | Infeed pick               | On the infeed frame                                                                                     |
| P2        | Station A, layer 6, row 2 | On a 40 mm steel plate clamped to the pallet conveyor frame, with the riser. Stand held with a C-clamp. |
| P3        | Station B, layer 1, row 2 | On the 40 mm steel plate clamped to the pallet conveyor frame, no riser. Stand held with a C-clamp.     |

(picture: Side view of the cube moving 300 mm between PERCH and the test point, and the three indicators touching the cube)

Figure 2. T-03 set-up (schematic, not to scale)

###### Steps

1.  Run PAL_A with no product to warm up: 20 minutes at the start, and 15 minutes again before P2 run 2.

2.  Clean the surface under the stand. Keep the magnet clear of weld beads. Push the stand by hand and check that it does not move.

3.  Pick a full row of cases and hold it for the whole test.

4.  Shut the gates. Select TEST_RP in AUTO at 100 % override.

5.  TEST_RP moves from PERCH, 300 mm straight above the point, down to the point. It waits 5 s and returns to PERCH.

6.  Make one trial hit and zero the indicators on it. Do not count this cycle.

7.  Run 30 cycles. During each 5 s wait, read X, Y and Z through the fence on the remote display and write them down.

8.  Move the stand to the next point and repeat from step 2. After P3, remove the cube.

Step 2 is how P2 run 2 was done, after run 1 was lost. P1 was measured before that, with the stand on its magnet alone.

###### Criterion and calculation

RP not more than 0.50 mm at each point. Take the mean X, Y and Z of the 30 readings. For each reading, l is the straight-line distance from that mean position. RP = mean of l + 3 × S, where S is the sample standard deviation of l (n − 1).

###### Results: PASS at all three points

Table 6. T-03 results, March 10

| **Point** | **Time, by** | **Mean of l, mm** | **S, mm** | **RP, mm** | **2023 RP, mm** | **Change, mm** | **Outcome** |
|-----------|--------------|-------------------|-----------|------------|-----------------|----------------|-------------|
| P1        | 09:50 SG     | 0.0678            | 0.0273    | 0.15       | 0.16            | −0.01          | **PASS**    |
| P2 run 1  | 11:05 AW     | Void              | Void      | Void       | 0.22            |                | Void        |
| P2 run 2  | 13:20 AW     | 0.0978            | 0.0477    | 0.24       | 0.22            | +0.02          | **PASS**    |
| P3        | 14:35 SG     | 0.0878            | 0.0405    | 0.21       | 0.20            | +0.01          | **PASS**    |

P2 run 1 is void because the nest slipped at cycle 17 (section 4.2). All 120 readings are in the workbook.

[TABLE]

[TABLE]

##### 3.5 T-04 Safety functions (Class A)

###### Purpose

To prove that every safety device stops the hazard, that nothing restarts by itself, and that a single wiring fault is detected.

###### Instruments

I-4 draw-wire encoder, for SF-12 only.

###### Set-up

- Cell in AUTO, running PAL_A / PAL_B with no product. Both outfeeds running.

- For muting (SF-09, SF-10): a full pallet, and a test board 1.7 m x 0.4 m to stand in for a person.

- For SF-11 and SF-12: robot in T1. For SF-12, the draw-wire is fixed to the gripper frame.

###### Steps for E-stops, gates and curtains (SF-01 to SF-08)

1.  Trip the device: press the E-stop, open the gate, or break a beam. On the curtains, break each of the three beams in turn.

2.  Check three things: the robot stops, **both** outfeeds stop, and the gripper vacuum stays on.

3.  Put the device back. Check that nothing restarts by itself.

4.  Reset at the operator panel and start the cell again.

5.  Repeat steps 1 to 4 until you have three trials.

6.  Open one channel of the device at the terminal block. Check that the fault shows on the HMI and that reset is refused.

7.  Reconnect the channel and clear the fault.

If any trial is wrong, stop testing that function and report it, as was done for SF-04.

###### Steps for muting (SF-09, SF-10)

1.  Send a full pallet out through the curtain. It must not trip.

2.  With no pallet there, walk the test board in through the curtain. It must trip every time.

3.  Walk the test board in directly behind a pallet that is leaving. It must trip when the muting lamp goes out.

4.  Do this three times at each exit. There is no channel fault test, because these are not dual-channel inputs.

###### Steps for the enabling switch and T1 speed (SF-11, SF-12)

1.  In T1, with the robot over the aisle side, hold the enabling switch and move the robot. Let the switch go. The robot must stop.

2.  Move again and squeeze the switch right through. The robot must stop. Do both three times.

3.  With the draw-wire on the gripper frame, run a straight-line move in T1 at 100 % override. Read the speed. Do this three times.

###### Criterion

3 of 3 trials correct. On dual-channel inputs, a single-channel fault is detected and reset is refused. T1 speed not more than 250 mm/s.

###### Results: PASS after retest

Table 7. T-04 in the order tested, March 11 and 12

| **No.** | **Function**                                   | **Date, time** | **Trials**           | **Channel fault** | **Safety signature** | **By** | **Outcome** |
|---------|------------------------------------------------|----------------|----------------------|-------------------|----------------------|--------|-------------|
| SF-01   | E-stop ES-1, operator panel                    | 3/11 07:15     | 3 of 3 OK            | OK                | 4E19-77C2            | SG     | **PASS**    |
| SF-02   | E-stop ES-2, teach pendant                     | 3/11 07:25     | 3 of 3 OK            | OK                | 4E19-77C2            | SG     | **PASS**    |
| SF-03   | E-stop ES-3, robot controller                  | 3/11 07:35     | 3 of 3 OK            | OK                | 4E19-77C2            | SG     | **PASS**    |
| SF-04   | E-stop ES-4, Station B outfeed                 | 3/11 07:50     | NOT OK / NOT OK / -  | \-                | 4E19-77C2            | SG     | **FAIL**    |
| SF-04   | E-stop ES-4, Station B outfeed (retest)        | 3/11 10:20     | 3 of 3 OK            | OK                | 9B30-D15A            | SG     | **PASS**    |
| SF-01   | ES-1 (repeat after config change)              | 3/11 10:30     | 3 of 3 OK            | OK                | 9B30-D15A            | SG     | **PASS**    |
| SF-02   | ES-2 (repeat after config change)              | 3/11 10:35     | 3 of 3 OK            | OK                | 9B30-D15A            | SG     | **PASS**    |
| SF-03   | ES-3 (repeat after config change)              | 3/11 10:40     | 3 of 3 OK            | OK                | 9B30-D15A            | SG     | **PASS**    |
| SF-05   | Gate interlock G1, west                        | 3/11 10:50     | 3 of 3 OK            | OK                | 9B30-D15A            | AW     | **PASS**    |
| SF-06   | Gate interlock G2, north                       | 3/11 11:00     | 3 of 3 OK            | OK                | 9B30-D15A            | AW     | **PASS**    |
| SF-07   | Light curtain LC-A, Station A exit             | 3/11 11:10     | 3 of 3 OK            | OK                | 9B30-D15A            | AW     | **PASS**    |
| SF-08   | Light curtain LC-B, Station B exit             | 3/11 11:20     | 3 of 3 OK            | OK                | 9B30-D15A            | AW     | **PASS**    |
| SF-09   | Muting, Station A exit                         | 3/11 11:30     | 3 of 3 OK            | NA                | 9B30-D15A            | AW     | **PASS**    |
| SF-10   | Muting, Station B exit                         | 3/11 11:45     | 3 of 3 OK            | NA                | 9B30-D15A            | AW     | **PASS**    |
| SF-11   | Enabling switch, T1 (release and full squeeze) | 3/11 12:50     | 3 of 3 OK            | OK                | 9B30-D15A            | SG     | **PASS**    |
| SF-12   | T1 speed limit at tool                         | 3/11 13:00     | 241 / 239 / 242 mm/s | NA                | 9B30-D15A            | SG     | **PASS**    |
| SF-08   | LC-B (repeat, curtain moved)                   | 3/12 06:20     | 3 of 3 OK            | OK                | 9B30-D15A            | AW     | **PASS**    |
| SF-10   | Muting B (repeat, sensors moved with curtain)  | 3/12 06:30     | 3 of 3 OK            | NA                | 9B30-D15A            | AW     | **PASS**    |

SF-04 failed because outfeed B kept running when ES-4 was pressed. After the correction, SF-01 to SF-04 were tested on the new safety signature. SF-05 onward had not yet been tested, so all twelve functions have passed on 9B30-D15A. SF-08 and SF-10 were tested again after LC-B was moved.

In the muting test, the board following a pallet is detected only when muting ends. The log does not say how far through the curtain it had moved by then. This met the method used, but EHS may want to know it.

[TABLE]

##### 3.6 T-05 Stopping time and distance at the pallet exits (Class A)

###### Purpose

To show that each light curtain stands far enough from the robot. The robot must be at a standstill before a person who breaks the beam can reach it.

###### Instruments

I-4 stop-time meter with draw-wire encoder and beam flag; I-6 steel tape; a plumb line.

###### Set-up

- Full row of cases on the gripper. 100 % override.

- Draw-wire encoder fixed to the curtain post, with its wire on the gripper frame.

- Meter flag set to break the middle beam (700 mm) when the robot is at full speed.

- Muting off at the curtain.

(picture: Side view of the gripper moving toward the curtain post, with draw-wire, beam flag and the floor distance measured from a plumb line)

Figure 3. T-05 set-up (schematic, not to scale)

###### Steps

1.  Run TEST_STOP. The robot moves in a straight line from the middle of the cell, out over the pallet, toward the exit.

2.  The flag breaks the middle beam at full speed. The meter times from the flag until the wire stops. Write down the time.

3.  Reset and repeat until you have ten readings.

4.  Hang a plumb line from the gripper edge at its furthest point over the pallet. Tape the distance D along the floor, from the curtain plane to the plumb line.

5.  Work out S from the longest of the ten times. Compare it with D. Do not use the distance on the drawing.

6.  Repeat at the other exit.

###### Criterion and calculation

D not less than S, where S = (1,600 mm/s × T) + 850 mm and T is the longest of the ten times in seconds. The 850 mm is the allowance for a 3-beam curtain (EHS-022, from ISO 13855:2010).

###### Results: PASS after retest

Table 8. T-05 readings. Station A March 11, 13:40; Station B March 11, 14:30, and March 12, 06:50. All SG

| **Reading, s**          | **Station A** | **Station B, first** | **Station B, retest** |
|-------------------------|---------------|----------------------|-----------------------|
| 1                       | 0.720         | 0.754                | 0.742                 |
| 2                       | 0.740         | 0.739                | 0.741                 |
| 3                       | 0.737         | 0.748                | 0.739                 |
| 4                       | 0.718         | 0.744                | 0.739                 |
| 5                       | 0.726         | 0.745                | 0.751                 |
| 6                       | 0.733         | 0.739                | 0.727                 |
| 7                       | 0.740         | 0.740                | 0.734                 |
| 8                       | 0.738         | 0.746                | 0.725                 |
| 9                       | 0.723         | 0.758                | 0.722                 |
| 10                      | 0.742         | 0.752                | 0.738                 |
| **Longest time T, s**   | **0.742**     | **0.758**            | **0.751**             |
| Required distance S, mm | 2,037.2       | 2,062.8              | 2,051.6               |
| Measured distance D, mm | 2,158         | 1,978                | 2,200                 |
| Margin D − S, mm        | +120.8        | −84.8                | +148.4                |
| Outcome                 | **PASS**      | **FAIL**             | **PASS**              |

Station B failed by 84.8 mm. LC-B was moved out 222 mm and the test was repeated with ten new readings. At Station A nothing was changed.

All three sets are slower than the 0.70 s on the layout drawing (Building 2, 2023). The cause was not examined. At the present distances, S is still met up to a stopping time of 0.817 s at Station A and 0.843 s at Station B. If next year’s times are closer to those figures, find out why before they are reached.

[TABLE]

[TABLE]

##### 3.7 T-06 Gripper vacuum (Class B)

###### Purpose

To show that each gripper zone pulls down quickly and holds vacuum after the valve closes.

###### Instruments

I-5 digital vacuum gauge. The time is read from the vacuum trend on the HMI.

###### Set-up

- Robot in T1 at waist height.

- Steel test plate on all 24 cups.

- Gauge teed into one zone at a time.

###### Steps

1.  Turn the valve on. Time how long the zone takes to reach 60 kPa, from the HMI trend.

2.  Let the vacuum settle.

3.  Turn the valve off and read the gauge at once.

4.  Read the gauge again after 10 s. The loss is the difference between the two readings.

5.  Do this three times, then move the gauge to the next zone.

###### Criterion

60 kPa reached within 0.80 s. Loss not more than 10.0 kPa in 10 s after valve-off. Every trial must meet both.

###### Results: PASS

Table 9. T-06, trials 1 / 2 / 3, March 11, 15:40, AW

| **Zone** | **Time to 60 kPa, s** | **At valve-off, kPa** | **After 10 s, kPa** | **Loss, kPa**   | **Outcome** |
|----------|-----------------------|-----------------------|---------------------|-----------------|-------------|
| 1        | 0.46 / 0.45 / 0.47    | 78.2 / 78.4 / 78.1    | 76.1 / 76.2 / 76.0  | 2.1 / 2.2 / 2.1 | **PASS**    |
| 2        | 0.61 / 0.63 / 0.62    | 74.6 / 74.3 / 74.5    | 66.7 / 66.1 / 66.2  | 7.9 / 8.2 / 8.3 | **PASS**    |
| 3        | 0.48 / 0.47 / 0.47    | 77.6 / 77.9 / 77.7    | 75.2 / 75.4 / 75.5  | 2.4 / 2.5 / 2.2 | **PASS**    |
| 4        | 0.45 / 0.46 / 0.45    | 78.5 / 78.3 / 78.6    | 76.6 / 76.5 / 76.5  | 1.9 / 1.8 / 2.1 | **PASS**    |

**Zone 2 passed, but it is not like the others.** It lost 7.9 to 8.3 kPa, against 1.8 to 2.5 kPa in zones 1, 3 and 4. The next day it caused every vacuum-loss stop in T-07. A pass here does not prove that a zone will hold cases in production.

[TABLE]

[TABLE]

##### 3.8 T-07 Production run (Class B)

###### Purpose

To show that the cell holds its rate, cycle time and reliability over four hours of normal production.

###### Instruments

None. The HMI run log and alarm log, and a hand tally.

###### Set-up

- Every T-04 and T-05 item passed, and a full backup taken.

- Lines 4 and 5 both on 12 x 12 oz house blend. Override 100 %.

- One person at the pallet exits with a tally sheet (Brittany Lee). Run log and alarm log recording on the HMI.

###### Steps

1.  Start the run and note the time (08:00). Run for 240 minutes.

2.  Each hour, tally the pallets out at A and B, the cases dropped and the cases damaged on the pallet.

3.  After each vacuum-loss stop: do a hands-off check, open the gate, push the cases square, reset and carry on.

4.  If a case is dropped, scrap it, put a good one on the pallet by hand and note it on the tally. The hand-placed case does not count as placed by the robot.

5.  Stop at 240 minutes (12:00). Export both logs to CSV.

6.  Work out the five results as in Table 10. Check the total against the tally.

[TABLE]

###### Criteria and results: FAIL on criterion d)

Table 10. T-07 results, March 12, 08:00 to 12:00

| **Criterion**                                           | **How it is worked out**                                              | **Result**     | **Outcome** |
|---------------------------------------------------------|-----------------------------------------------------------------------|----------------|-------------|
| a\) Average not less than 16.0 cases/min                | 3,983 cases placed / 240 min                                          | 16.6 cases/min | **PASS**    |
| b\) Mean robot cycle not more than 11.0 s               | Mean of cycle_s for 989 picks. The 7 picks with a fault are left out. | 9.83 s         | **PASS**    |
| c\) Cell availability not less than 98.0 %              | (14,400 s − 247 s of cell stops) / 14,400 s                           | 98.3 %         | **PASS**    |
| d\) Vacuum-loss stops not more than 1.0 per 1,000 cases | 6 A103 stops / 3,983 × 1,000                                          | 1.51 per 1,000 | **FAIL**    |
| e\) Cases dropped or damaged: not more than 2           | Hand tally                                                            | 1 case         | **PASS**    |

The counts agree. The tally shows 83 pallets, or 3,984 cases. Less the one placed by hand, that is the 3,983 in the run log. The event log and run log both show six A103 stops.

Table 11. Robot stops in T-07

| **Start** | **Code** | **Event**                  | **Source** | **Duration, s** | **Charged to cell, s** |
|-----------|----------|----------------------------|------------|-----------------|------------------------|
| 08:41:10  | CP3-A117 | Row not square at pick     | Cell       | 42              | 42                     |
| 09:17:13  | CP3-A103 | Vacuum loss zone 2         | Cell       | 31              | 31                     |
| 09:36:13  | L5-A044  | Case sealer jam - Line 5   | Upstream   | 194             | \-                     |
| 10:08:07  | CP3-A103 | Vacuum loss zone 2         | Cell       | 28              | 28                     |
| 10:29:12  | CP3-W030 | No empty pallet at station | Material   | 76              | \-                     |
| 10:51:09  | CP3-A103 | Vacuum loss zone 2         | Cell       | 36              | 36                     |
| 11:12:07  | CP3-A103 | Vacuum loss zone 2         | Cell       | 47              | 47                     |
| 11:33:16  | CP3-A103 | Vacuum loss zone 2         | Cell       | 30              | 30                     |
| 11:49:08  | CP3-A103 | Vacuum loss zone 2         | Cell       | 33              | 33                     |
| **Total** |          |                            |            | **517**         | **247**                |

The upstream stop (194 s) and the material stop (76 s) are reported but not charged to the cell. Three “pallet magazine low” warnings did not stop the robot.

###### Zone 2 during the run

The run log shows the lowest vacuum in each zone for every pick. Zone 2 fell in every hour, while zones 1, 3 and 4 stayed level at 70 to 72 kPa. The stops increased as it fell.

Table 12. T-07 by hour

| **Hour from** | **Cases placed** | **A103 stops** | **Cell stop time, s** | **Availability** | **Zone 2 mean vacuum, kPa** |
|---------------|------------------|----------------|-----------------------|------------------|-----------------------------|
| 08:00         | 1,008            | 0              | 42                    | 98.8 %           | 61.2                        |
| 09:00         | 948              | 1              | 31                    | 99.1 %           | 60.0                        |
| 10:00         | 1,016            | 2              | 64                    | 98.2 %           | 58.3                        |
| 11:00         | 1,011            | 3              | 110                   | 96.9 %           | 57.2                        |

(picture: Scatter chart of zone 2 vacuum falling from an hourly mean of 61.2 to 57.2 kPa with six alarm stops below 45 kPa)

Figure 4. Lowest zone 2 vacuum in each pick, T-07

After the run AW found nicked lips on two of the six zone 2 cups. The zone 2 hose is the one re-routed in the move. Either could be the cause, and neither has been tested separately. Nothing was changed on the gripper.

##### 3.9 T-08 Pallet quality (Class B)

###### Purpose

To show that finished pallets are square and upright.

###### Instruments

I-6 steel tape, a square and a plumb line.

###### Set-up

Ten pallets from the T-07 run, five from each station. They were measured at the stretch wrapper, before wrap, because the forklift kept the exits busy.

###### Steps

1.  Hold the square against the pallet edge. On each side, find the worst point and measure how far the cases overhang.

2.  Drop a plumb line from the top case to the bottom case at the worst corner. Measure the lean.

3.  Write down the pallet sequence number and station with the readings.

###### Criterion

Case overhang not more than 10 mm on any side. Lean not more than 15 mm.

###### Results: PASS

Table 13. T-08 overhang by side and lean, mm. March 12, 08:30 to 12:30, AW

| **Pallet** | **Station** | **North** | **East** | **South** | **West** | **Lean** | **Outcome** |
|------------|-------------|-----------|----------|-----------|----------|----------|-------------|
| 3          | A           | 6         | 0        | 7         | 5        | 7        | **PASS**    |
| 10         | B           | 1         | 3        | 2         | 4        | 3        | **PASS**    |
| 19         | A           | 6         | 1        | 3         | 1        | 8        | **PASS**    |
| 26         | B           | 3         | 0        | 4         | 3        | 7        | **PASS**    |
| 33         | A           | 2         | 0        | 4         | 7        | 11       | **PASS**    |
| 42         | B           | 0         | 0        | 0         | 0        | 6        | **PASS**    |
| 51         | A           | 1         | 4        | 8         | 4        | 9        | **PASS**    |

… (the rest is in the original file)
