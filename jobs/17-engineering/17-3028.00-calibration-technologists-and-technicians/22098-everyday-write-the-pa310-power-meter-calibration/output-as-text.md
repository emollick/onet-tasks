# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-0247\_Ostrander\_PA310\_RevA.xlsx

[Open the file](output/DS-0247_Ostrander_PA310_RevA.xlsx) · Excel workbook, 21 KB

**Sheet: DS-0247**

| DS-0247   Ostrander PA310 digital power meter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lab |   |   | Kilbourn Standby Power, Metrology Lab |   |   |   |   | Asset no. |   |   |   |   |   |   |
| Datasheet rev |   |   | A, 2026-10-22 |   |   |   |   | Serial no. |   |   |   |   |   |   |
| Written by / approved |   |   | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ / J. Huang (pending) |   |   |   |   | Date |   |   |   |   |   |   |
| Accuracy from |   |   | PA310 User's Manual IM PA310-01EN, 3rd Ed., sec. 6.2, 1 year, 23 ± 5 °C |   |   |   |   | Technician |   |   |   |   |   |   |
| Interval |   |   | 12 months |   |   |   |   | Temp / RH |   | \_\_\_\_\_\_\_\_ °C    \_\_\_\_\_\_\_\_ % RH   (read off MS-040) |   |   |   |   |
| Est. bench time |   |   | 1 h 45 min (excludes overnight soak and warm-up) |   |   |   |   | As found / as left |   | ☐ As found   ☐ As left |   |   |   |   |
| A.  Standards |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MS-022 Halden 5524A multi-product calibrator, with power option      Cal due: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| MS-031 Tessmar LP5000 reference power analyzer (Section C, hook-up 2 only)      Cal due: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| MS-040 Sorrel H20 temp / RH logger, lab wall      Cal due: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| B.  Set-up and pre-check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  UUT in the lab at 23 ± 2 °C, 30 to 60 % RH overnight. Power on: UUT 30 min, MS-022 30 min, MS-031 60 min. MS-022 zero cal done within the last week. |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| 2.  Case, seal, terminals and leads undamaged. Display segments all light. Current leads 12 AWG or heavier. |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| 3.  Copy down the user settings before changing anything:   MODE \_\_\_\_\_\_\_\_   V RANGE \_\_\_\_\_\_\_\_   A RANGE \_\_\_\_\_\_\_\_   CF \_\_\_\_   LFIL \_\_\_\_   FFIL \_\_\_\_<br>SYNC \_\_\_\_\_\_\_\_   RATE \_\_\_\_\_\_\_\_   AVG \_\_\_\_\_\_\_\_   SCAL  ON / OFF   CT ratio \_\_\_\_\_\_\_\_   VT ratio \_\_\_\_\_\_\_\_   Other \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| 4.  Set the UUT: V RANGE and A RANGE fixed (AUTO off). In SETUP:  CF 3,  LFIL OFF,  FFIL ON,  SYNC voltage,  RATE 250 ms,  AVG exponential 8,  SCAL OFF. SCALING lamp must be out. Set MS-031: update rate 250 ms, line filter OFF, scaling OFF. |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| 5.  After warm-up, with MS-022 in standby and no current flowing: zero-level compensation on the UUT (SHIFT + CAL, about 5 s) and on MS-031. Repeat if the room moves more than 3 °C or the power is cycled. |   |   |   |   |   |   |   |   |   |   |   |   |   | ☐ |
| C.  Test sequence |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Function | Range | Nominal | Freq (Hz) | Method | Std / range | Reference value | UUT reading | Error | Spec limit ± | U (95 %) ± | TUR | Accept limit ± | P / F |
| Hook-up 1.  MS-022 voltage output to UUT VOLTAGE, MS-022 current output to UUT CURRENT (± terminals to HI). MS-031 stays out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MODE RMS, FFIL ON. Current output off. Read V on display A. Wait 10 s after every step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | AC V | 15 V | 15 | 60 | Direct | MS-022 | 15 |   |   | 0.0225 | 0.0029 | 7.8947 | 0.022 |   |
| 2 | AC V | 30 V | 30 | 60 | Direct | MS-022 | 30 |   |   | 0.045 | 0.0051 | 8.8235 | 0.045 |   |
| 3 | AC V | 60 V | 60 | 60 | Direct | MS-022 | 60 |   |   | 0.09 | 0.0134 | 6.7164 | 0.09 |   |
| 4 | AC V | 150 V | 120 | 60 | Direct | MS-022 | 120 |   |   | 0.195 | 0.0248 | 7.8629 | 0.19 |   |
| 5 | AC V | 150 V | 150 | 60 | Direct | MS-022 | 150 |   |   | 0.225 | 0.0305 | 7.377 | 0.22 |   |
| 6 | AC V | 600 V | 480 | 60 | Direct | MS-022 | 480 |   |   | 0.78 | 0.154 | 5.0649 | 0.78 |   |
| 7 | AC V | 600 V | 600 | 60 | Direct | MS-022 | 600 |   |   | 0.9 | 0.19 | 4.7368 | 0.9 |   |
| 8 | AC V | 300 V | 30 | 60 | Direct | MS-022 | 30 |   |   | 0.18 | 0.0051 | 35.2941 | 0.18 |   |
| 9 | AC V | 300 V | 75 | 60 | Direct | MS-022 | 75 |   |   | 0.225 | 0.0163 | 13.8462 | 0.22 |   |
| 10 | AC V | 300 V | 150 | 60 | Direct | MS-022 | 150 |   |   | 0.3 | 0.0305 | 9.8361 | 0.3 |   |
| 11 | AC V | 300 V | 225 | 60 | Direct | MS-022 | 225 |   |   | 0.375 | 0.0447 | 8.3799 | 0.37 |   |
| 12 | AC V | 300 V | 300 | 60 | Direct | MS-022 | 300 |   |   | 0.45 | 0.059 | 7.6271 | 0.45 |   |
| 13 | AC V | 300 V | 300 | 50 | Direct | MS-022 | 300 |   |   | 0.45 | 0.059 | 7.6271 | 0.45 |   |
| SETUP &gt; FFIL: OFF for the next two steps. Stay at 300 V. Read V on display A, then Hz on display D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | AC V | 300 V | 300 | 1000 | Direct | MS-022 | 300 |   |   | 0.9 | 0.059 | 15.2542 | 0.9 |   |
| 15 | Hz | 300 V | 1000 | 1000 | Direct | MS-022 at 300 V | 1000 |   |   | 0.5 | 0.0025 | 200 | 0.5 |   |
| SETUP &gt; FFIL: back ON. Stay at 300 V and on display D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | Hz | 300 V | 60 | 60 | Direct | MS-022 at 300 V | 60 |   |   | 0.03 | 0.0001 | 200 | 0.03 |   |
| 17 | Hz | 300 V | 50 | 50 | Direct | MS-022 at 300 V | 50 |   |   | 0.025 | 0.0001 | 200 | 0.025 |   |
| MODE DC. Read on display A. For minus values key a minus sign into MS-022, do not swap leads. Hold +30 V through the DC A steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | DC V | 30 V | 3 | DC | Direct | MS-022 | 3 |   |   | 0.033 | 0 | 942.857 | 0.033 |   |
| 19 | DC V | 30 V | 7.5 | DC | Direct | MS-022 | 7.5 |   |   | 0.0375 | 0.0001 | 340.909 | 0.037 |   |
| 20 | DC V | 30 V | 15 | DC | Direct | MS-022 | 15 |   |   | 0.045 | 0.0002 | 225 | 0.045 |   |
| 21 | DC V | 30 V | 22.5 | DC | Direct | MS-022 | 22.5 |   |   | 0.0525 | 0.0003 | 181.035 | 0.052 |   |
| 22 | DC V | 30 V | 30 | DC | Direct | MS-022 | 30 |   |   | 0.06 | 0.0004 | 157.895 | 0.06 |   |
| 23 | DC V | 30 V | -30 | DC | Direct | MS-022 | -30 |   |   | 0.06 | 0.0004 | 157.895 | 0.06 |   |
| 24 | DC A | 10 A | 1 | DC | Direct | MS-022 | 1 |   |   | 0.011 | 0.0002 | 45.8333 | 0.011 |   |
| 25 | DC A | 10 A | 2.5 | DC | Direct | MS-022 | 2.5 |   |   | 0.0125 | 0.001 | 12.6263 | 0.012 |   |
| 26 | DC A | 10 A | 5 | DC | Direct | MS-022 | 5 |   |   | 0.015 | 0.003 | 5 | 0.015 |   |
| 27 | DC A | 10 A | 7.5 | DC | Direct | MS-022 | 7.5 |   |   | 0.0175 | 0.0043 | 4.1176 | 0.017 |   |
| 28 | DC A | 10 A | 10 | DC | Direct | MS-022 | 10 |   |   | 0.02 | 0.0055 | 3.6364 | 0.019 |   |
| 29 | DC A | 10 A | -10 | DC | Direct | MS-022 | -10 |   |   | 0.02 | 0.0055 | 3.6364 | 0.019 |   |
| 30 | DC W | 30 V / 10 A | 30 | DC | Direct | MS-022<br>30 V, 1 A | 30 |   |   | 0.48 | 0.0072 | 66.574 | 0.48 |   |
| 31 | DC W | 30 V / 10 A | 150 | DC | Direct | MS-022<br>30 V, 5 A | 150 |   |   | 0.6 | 0.09 | 6.6652 | 0.6 |   |
| 32 | DC W | 30 V / 10 A | 300 | DC | Direct | MS-022<br>30 V, 10 A | 300 |   |   | 0.75 | 0.165 | 4.5442 | 0.75 |   |
| 33 | DC W | 30 V / 10 A | -300 | DC | Direct | MS-022<br>30 V, −10 A | -300 |   |   | 0.75 | 0.165 | 4.5442 | 0.75 |   |
| Hook-up 2.  MS-022 to standby first. Add MS-031: voltage inputs in parallel with UUT VOLTAGE, current in series, MS-022 HI &gt; MS-031 &gt; UUT ± &gt; MS-022 LO |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MODE RMS, FFIL ON. Hold 150 V, 0° on both meters (150 V ranges) through the AC A steps so they have a sync signal. Read both meters together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 | AC A | 0.5 A | 0.5 | 60 | Comparison | MS-031 / 0.5 A |   |   |   | 0.0008 | 0.0001 | 6 | 0.0008 |   |

… (47 more rows in the original file)
