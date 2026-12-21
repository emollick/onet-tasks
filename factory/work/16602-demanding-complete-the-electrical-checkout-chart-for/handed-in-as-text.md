# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_E-27\_T-114\_completed.xlsx

[Open the file](output/Form_E-27_T-114_completed.xlsx) · Excel workbook, 19 KB

**Sheet: Conditions**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Vehicle: T-114, 80TT conversion, kit 1 of 12        Schematic: LDS-80TT-100 Rev C |   |   |   |   |   |   |   |   |   |   |
| Condition | Key S1 | Seat | Direction | Park brake lever | Accelerator | Hazard S5 | Work lights S6 | Charger | Disconnect SD1 | Pack voltage at BT1 |
| A | OFF | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| B | OFF | Empty | N | Applied | Released | ON | Off | Unplugged | Out (run) | 82.5 |
| C | ACC | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| D | RUN | Empty | N | Applied | Released | Off | Off | Unplugged | Out (run) | 82.5 |
| E | RUN | Occupied | Forward | Released | Released | Off | ON | Unplugged | Out (run) | 82.5 |
| F | RUN | Occupied | Reverse | Released | Full travel | Off | Off | Unplugged | Out (run) | 82.5 |
| G | OFF | Empty | N | Applied | Released | Off | Off | Plugged in, charging | Out (run) | 87.5 |
| H | RUN | Occupied | Forward | Released | Released | Off | ON | Unplugged | Pushed in | 82.5 |
| Service brake pedal released, horn not pressed and turn switch at 0 in every condition. Drive wheels off the ground for all conditions. |   |   |   |   |   |   |   |   |   |   |
| Enter the reading after the condition has been held until the meter stops moving. Auxiliary battery alone: 12.7 V. Tray temperature 25 C. |   |   |   |   |   |   |   |   |   |   |
| Meter: digital multimeter, DC volts, 10 megohm input. All connectors mated. Readings are taken at the wire side. X2 and X4 are read on the chassis harness half. |   |   |   |   |   |   |   |   |   |   |
| Volts to 0.1 V. Pedal, seat and temperature signals to 0.01 V. Ignore voltage drop in wires, fuses and contacts. If a reading is not a steady number, say what the meter will do. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Chart**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Red lead at the point listed. Enter the black lead point, the wire number and the expected reading in each condition. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Orange = 80 V circuit: black lead on BT1 - post, never the frame. Pink in column B = live or changed with the key OFF because of the hazard switch error in Rev C (see letter). In F the wheels turn: keep clear. Move leads only with pedal up and wheels stopped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Point | Cavity / terminal | Wire no. | Circuit | Black lead at | A | B | C | D | E | F | G | H | Notes |
| 1 | BT1 traction battery | + post | 101 | Pack +, before FU1 (RD) | BT1 - post | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 82.5 | Live with SD1 pushed in. Read this row first. The other 80 V rows follow it. |
| 2 | SD1 disconnect | 2 | 103 | 80 V after disconnect (RD) | BT1 - post | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 0 | H: falls slowly while the controller capacitors drain. Allow 15 minutes. Terminal 1 beside it stays LIVE at pack voltage with SD1 pushed in. |
| 3 | U2 motor controller | B+ stud | 104 | Controller power, after main contactor (RD) | BT1 - post | 74.3 | 74.3 | 74.3 | 74.3 | 82.5 | 82.5 | 78.8 | 0 | LIVE WITH KEY OFF. 74.3 is fed through R1 with the contactor open (0.90 x pack). Pack voltage here in A to D or G = contactor closed or welded. H: allow 15 minutes to reach 0. |
| 4 | U3 DC-DC converter | IN+ | 109 | Converter input, FU3 (OR/RD) | BT1 - post | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 0 | H: falls with row 3. |
| 5 | U3 DC-DC converter | OUT+ | 201 | 12 V supply bus (RD) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 | 12.7 = battery only. 13.8 = converter running. |
| 6 | BT2 aux battery | + post | 200 | Aux battery + (RD) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 | Read this row first for 12 V. H: work lights run off the battery, so it may sag slowly. |
| 7 | X1 VCU | 1 | 205 | VCU battery feed, F4 (RD/BK) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 |   |
| 8 | X1 VCU | 2 | 213 | Key sense, F11 (PK/YE) | G1 | 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | VCU is awake above 7 V. G: diode D1 keeps this at 0. |
| 9 | X1 VCU | 3 | 240 | Ground to G1 (BK) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Ground. Steady 0. |
| 10 | X1 VCU | 4 | 240 | Ground to G1 (BK) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Ground. Steady 0. |
| 11 | X1 VCU | 5 | 301 | CAN H (YE) | G1 | 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6 | Last digit flickers. A, C: allow 40 s for the network to go to sleep. G: only the BMS is sending, so a few tenths higher is normal. |
| 12 | X1 VCU | 6 | 302 | CAN L (GN) | G1 | 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | Last digit flickers. G: a few tenths lower is normal. H plus L should total about 5.0. |
| 13 | X1 VCU | 7 | 310 | 5 V sensor supply (OR/WH) | G1 | 0 | 5 | 0 | 5 | 5 | 5 | 0 | 5 | On only when the VCU is awake. |
| 14 | X1 VCU | 8 | 311 | Sensor ground (BK/WH) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 15 | X1 VCU | 9 | 312 | Pedal signal 1 (BU) | G1 | 0 | 0.75 | 0 | 0.75 | 0.75 | 4.25 | 0 | 0.75 | 15% of 5 V released, 85% at full travel. |
| 16 | X1 VCU | 10 | 313 | Pedal signal 2 (BU/WH) | G1 | 0 | 0.38 | 0 | 0.38 | 0.38 | 2.13 | 0 | 0.38 | Half of row 15. |
| 17 | X1 VCU | 11 | 314 | Seat switch (GY) | G1 | 0 | 3.22 | 0 | 3.22 | 1.18 | 1.18 | 0 | 1.18 | Empty 3.22, occupied 1.18. With VCU awake, 5.00 = open wire, 0.00 = shorted to ground. |
| 18 | X1 VCU | 12 | 321 | Tray temperature (GY/WH) | G1 | 0 | 4.1 | 0 | 4.1 | 4.1 | 4.1 | 0 | 4.1 | At 25 C. Warmer reads lower: 3.95 at 30 C, 4.24 at 20 C. |
| 19 | X1 VCU | 13 | 315 | Park brake switch and H1 lamp (VT/WH) | G1 | 0 | 0 | 0 | 0 | 13.8 | 13.8 | 0 | 12.7 | 0 = lever applied. |
| 20 | X1 VCU | 14 | 316 | Forward (GN/WH) | G1 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7 |   |
| 21 | X1 VCU | 15 | 317 | Reverse (YE/BK) | G1 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0 |   |
| 22 | X1 VCU | 16 | 218 | Charger present (VT) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0 | On only with the charger plugged in. |
| 23 | X1 VCU | 17 | 233 | Stop lamps (WH/RD) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Goes to 12 V only when the brake pedal is pressed. A broken wire also reads 0: do the stop lamp check in the letter. |
| 24 | X1 VCU | 18 | 318 | Work light switch (WH/BK) | G1 | 0 | 13.8 | 0 | 13.8 | 0 | 13.8 | 0 | 0 | 0 with VCU awake = switch ON. A, C, G: VCU asleep and the wire is open, so the reading may drift near 0. |
| 25 | X1 VCU | 19 | 319 | K3 coil, VCU side (BR/GN) | G1 | 0 | 13.8 | 0 | 13.8 | 0.2 | 13.8 | 0 | 0.2 | 0.2 = relay on. 12.7 or 13.8 = relay off, read through the coil. |
| 26 | X1 VCU | 20 | 320 | Reverse alarm (WH/GN) | G1 | 0 | 2.4 | 0 | 2.4 | 2.4 | 13.7 | 0 | 2.2 | 2.4 (2.2 in H) is right with the alarm off: it is the VCU testing for an open wire. F: alarm sounds, 97 dB(A). |
| 27 | X2 dash | 1 | 202 | Key switch feed, F1 (RD/YE) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 |   |
| 28 | X2 dash | 2 | 210 | Key switch IGN out (PK) | G1 | 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | B: LIVE WITH KEY OFF. Feeds back from the hazard switch through 212 and F9. Rev C error, see letter. |
| 29 | X2 dash | 3 | 220 | Key switch ACC out (TN) | G1 | 0 | 0 | 12.7 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | B: 0 is right. Only IGN is fed back, not ACC. |
| 30 | X2 dash | 4 | 204 | Hazard feed, F3 (RD/WH) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 | Always live. |
| 31 | X2 dash | 5 | 212 | Turn flasher feed, F9 (PK/WH) | G1 | 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | B: the feedback enters here from S5. Rev C error, see letter. |
| 32 | X2 dash | 6 | 231 | Left turn lamps (LB/YE) | G1 | 0 | Jumps 0 to 13.8 | 0 | 0 | 0 | 0 | 0 | 0 | B: meter never settles. Jumps between 0 and 13.8, 1.5 times a second. MIN/MAX shows 0.0 and 13.8. |
| 33 | X2 dash | 7 | 232 | Right turn lamps (LB/GN) | G1 | 0 | Jumps 0 to 13.8 | 0 | 0 | 0 | 0 | 0 | 0 | B: same as row 32. |
| 34 | X2 dash | 8 | 214 | Keyed feed, F12 (PK/GN) | G1 | 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | B: feeds the beacon with the key OFF. |
| 35 | X2 dash | 9 | 316 | Forward (GN/WH) | G1 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7 |   |
| 36 | X2 dash | 10 | 317 | Reverse (YE/BK) | G1 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0 |   |
| 37 | X2 dash | 11 | 318 | Work light switch (WH/BK) | G1 | 0 | 13.8 | 0 | 13.8 | 0 | 13.8 | 0 | 0 | Same as row 24. |
| 38 | X2 dash | 12 | 315 | Park brake switch and H1 lamp (VT/WH) | G1 | 0 | 0 | 0 | 0 | 13.8 | 13.8 | 0 | 12.7 | Same as row 19. |
| 39 | X2 dash | 13 | 207 | Stop and horn feed, F6 (RD/BU) | G1 | 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7 | Always live. |
| 40 | X2 dash | 14 | 235 | Horn (GN/BK) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Goes to 12 V only when the horn is pressed. A broken wire also reads 0: do the horn check in the letter. |
| 41 | X2 dash | 15 | 240D | Dash harness ground (BK) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Ground. Steady 0. |
| 42 | X2 dash | 16 | 221 | 12 V outlet, F10 (TN/WH) | G1 | 0 | 0 | 12.7 | 13.8 | 13.8 | 13.8 | 0 | 12.7 | Same as row 29. |
| 43 | X3 motor controller | 1 | 106 | KSI, 80 V keyed (OR/BK) | BT1 - post | 0 | 82.5 | 0 | 82.5 | 82.5 | 82.5 | 0 | 0 | 80 V. B: CONTROLLER IS ON WITH KEY OFF. Rev C error, see letter. |
| 44 | X3 motor controller | 4 | 108 | Motor brake coil, driver side (BR/WH) | BT1 - post | 0 | 82.5 | 0 | 82.5 | 82.5 | 66 | 0 | 0 | 80 V. Pack voltage = driver off, brake applied. F: 66.0 is the average of a fast on-off signal, brake released (0.80 x pack). Within 1 V is good. |
| 45 | X3 motor controller | 6 | 107 | Main contactor coil, driver side (BR) | BT1 - post | 0 | 82.5 | 0 | 82.5 | 57.8 | 57.8 | 0 | 0 | 80 V. Pack voltage = driver off, contactor open. E, F: 57.8 is the average of a fast on-off signal, contactor held in (0.70 x pack). Within 1 V is good. |
| 46 | X3 motor controller | 7 | 100 | Pack -, 80 V return (BK) | BT1 - post | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | About -39 here means the black lead is on the frame. Move it to BT1 - post. |
| 47 | X3 motor controller | 13 | 106 | KSI, 80 V keyed (OR/BK) | BT1 - post | 0 | 82.5 | 0 | 82.5 | 82.5 | 82.5 | 0 | 0 | 80 V. Same wire as X3-1. |
| 48 | X3 motor controller | 22 | 240 (assumed) | Ground to G1 | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No number printed on sheet 8. 240 assumed, as sheet 4. |
| 49 | X3 motor controller | 23 | 301 | CAN H (YE) | G1 | 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6 | Same as row 11. Black lead on G1, not BT1 -. |
| 50 | X3 motor controller | 26 | 111 | Encoder supply (RD/BU) | BT1 - post | 0 | 12 | 0 | 12 | 12 | 12 | 0 | 0 | 12 V, but measured to BT1 -, not the frame. 11.4 to 12.6 is good. Regulated, does not move with the pack. |
| 51 | X3 motor controller | 31 | 112 | Encoder A (WH) | BT1 - post | 0 | 0.0 or 12.0 | 0 | 0.0 or 12.0 | 0.0 or 12.0 | 6 | 0 | 0 | B, D, E: motor stopped, so it rests at 0 or at 12 (the row 50 voltage, 11.4 to 12.6). Both are right. F: motor and drive wheels turning, averages 6.0 (half of row 50, 5.7 to 6.3). |
| 52 | X3 motor controller | 32 | 113 | Encoder B (WH/BU) | BT1 - post | 0 | 0.0 or 12.0 | 0 | 0.0 or 12.0 | 0.0 or 12.0 | 6 | 0 | 0 | Same as row 51. A and B need not agree. |
| 53 | X3 motor controller | 35 | 302 | CAN L (GN) | G1 | 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | Same as row 12. Black lead on G1, not BT1 -. |
| 54 | X4 body | 1 | 231 | Left turn lamps (LB/YE) | G1 | 0 | Jumps 0 to 13.8 | 0 | 0 | 0 | 0 | 0 | 0 | B: jumps between 0 and 13.8, same as row 32. |
| 55 | X4 body | 2 | 232 | Right turn lamps (LB/GN) | G1 | 0 | Jumps 0 to 13.8 | 0 | 0 | 0 | 0 | 0 | 0 | B: same as row 32. |
| 56 | X4 body | 3 | 233 | Stop lamps (WH/RD) | G1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Same as row 23. |

… (34 more rows in the original file)

**Sheet: Power-off and isolation**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |
|---|---|---|---|---|---|
| Part 1 in ohms. Part 2 in volts. |   |   |   |   |   |
| Row | Red lead | Black lead | Set-up | Expected reading | Notes |
| R1 | X7-C | X7-D | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 40 | Before R1 to R7: wait 15 minutes after pushing SD1, then check B+ stud to BT1 - post reads 0.0 V. Three 120 ohm resistors in parallel: VCU, BMS and R7. This is what Rev C gives, but a CAN bus should have two and read 60. Rev C error, see letter. After R7 is removed, 60 is right. |
| R2 | X2-2 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 159 | K1 coil, 160 ohm, through K2 contact 30-87A, with the VCU key input (22 k) across it. Near 0 = short. Thousands of ohms = K1 coil, K2 contact or F8 open. |
| R3 | XC-4 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 89 | K2 coil, 90 ohm, with the VCU and BMS inputs across it. |
| R4 | KM1 terminal A1 | KM1 terminal A2 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 1000 | Precharge resistor R1 across the open contactor. Expect 995 to 1000, give or take the resistor tolerance. Near 0 = contactor welded or bridged. Open = R1 open. |
| R5 | X3-13 | X3-6 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 26 | Main contactor coil KM1. Red lead on X3-13 as listed. |
| R6 | X3-13 | X3-4 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 19 | Motor brake coil YB1. Red lead on X3-13 as listed. |
| R7 | X1-4 | G1 | Key OFF, S5 off, seat empty, park brake applied, charger unplugged, SD1 pushed in, BT2 negative cable off the post, all connectors mated | 0 | Ground wire 240. Touch the leads together first and subtract that reading. Under 0.5 is good. |
| V1 | BT1 + post | G1 | Condition A, DC volts | 39.3 | Normal. The BMS ties each side of the pack to the frame through 1 megohm to watch for leaks. With a perfect meter it would be 41.3; the 10 megohm meter pulls it to 39.3. |
| V2 | BT1 - post | G1 | Condition A, DC volts | -39.3 | Normal. V1 and V2 should be the same size with opposite signs. If one is near 0 and the other near 82, the pack is leaking to the frame: stop. |

**Sheet: Cavity maps**

| LEEWARD RAMP SERVICES   FORM E-27   ELECTRICAL CHECKOUT CHART |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each map is the plug as the mechanic sees it when reading: wire side, connector mated, latch up. Upper box = cavity number. Lower box = wire number. |   |   |   |   |   |   |   |   |   |   |   |
| X1   VCU harness plug |   |   |   |   |   |   |   |   |   |   |   |
| LATCH |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 205 | 213 | 240 | 240 | 301 | 302 | 310 | 311 | 312 | 313 | 314 | 321 |
| 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| 315 | 316 | 317 | 218 | 233 | 318 | 319 | 320 | Sealed | Sealed | Sealed | Sealed |
| X2   chassis harness half |   |   |   |   |   |   |   |   |   |   |   |
| LATCH |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 5 | 4 | 3 | 2 | 1 |   |   |   |   |   |   |
| 231 | 212 | 204 | 220 | 210 | 202 |   |   |   |   |   |   |
| 12 | 11 | 10 | 9 | 8 | 7 |   |   |   |   |   |   |
| 315 | 318 | 317 | 316 | 214 | 232 |   |   |   |   |   |   |
| 18 | 17 | 16 | 15 | 14 | 13 |   |   |   |   |   |   |
| Sealed | Sealed | 221 | 240D | 235 | 207 |   |   |   |   |   |   |
| X4   chassis harness half |   |   |   |   |   |   |   |   |   |   |   |
| LATCH |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 8 | 9 | 10 | 11 | 12 |   |   |   |   |   |   |
| 314 | 311 | 315 | 214 | Sealed | Sealed |   |   |   |   |   |   |
| 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |
| 231 | 232 | 233 | 234 | 320 | 240B |   |   |   |   |   |   |

## Letter\_T-114\_Checkout\_and\_Harness\_Release.docx

[Open the file](output/Letter_T-114_Checkout_and_Harness_Release.docx) · Word document, 40 KB

**Keehi Ground Vehicle Engineering**  
Honolulu

November 23, 2026

Rachel Castro, Ground Equipment Maintenance Manager  
Leeward Ramp Services, Honolulu

**Tractor T-114: checkout chart, and a hold on the eleven harness sets**

Rachel,

The completed Form E-27 comes with this letter. **Please do not release the eleven harness sets on December 4 to Rev C, even if T-114 matches the chart.** The chart shows what a tractor wired to Rev C will read. Rev C has two design errors, and T-114 will match the chart with both of them in it. The first one is a safety problem and needs action today (step 1 below).

#### 1. The hazard switch turns the tractor on with the key off

With the hazard switch (S5) on and the key OFF, 12 V runs backward from the flasher feed through wire 212 and fuse F9, and powers everything the key powers: motor controller, vehicle control unit (VCU), DC-DC converter and beacon. If someone then sits down, the main contactor closes. If they release the park brake, pick a direction and press the pedal, the tractor drives, with the key in somebody’s pocket. With the hazards on, turning the key OFF will not stop a moving tractor either. Pushing the emergency disconnect, SD1, still will.

Larkspur’s own sequence of operation says the tractor cannot be driven with the key OFF (3.1). It also says the hazards were added for parking on the ramp with the key removed, which is exactly when this happens. On the chart, see condition B, rows 28, 31 and 43.

**Fix:** S5 has a spare normally closed pole, terminals 41 and 42. Run wire 212 through it, on the dash side of X2-5, ahead of the point where 212 joins S5 terminal 14 and the flasher. Turning the hazards on then opens that path. It needs no new parts and changes only the dash harness. On paper, the turn signals and hazards then work as Larkspur describes.

#### 2. The data network has one resistor too many

The VCU, motor controller and battery management system (BMS) talk over a two-wire CAN network. It should have two 120 ohm resistors and read 60 ohms. The VCU and the BMS each have one built in, and Rev C added a third, R7, at the diagnostic plug. T-114 will read 40 (row R1). It may seem to run normally, but the signal is weaker, and the likely result is faults that come and go. If the controller loses the VCU’s signal for half a second, the tractor stops. **Fix:** delete R7.

#### What to do now, and before you release the eleven sets

1.  **Today:** push SD1 in, tag it and the hazard switch, and leave both alone until the checkout. While SD1 is out, one press of the hazard switch turns on the motor controller, even with the key OFF.

2.  **This week:** send Larkspur both items and ask for a Rev D schematic and harness drawing. Ask them to confirm that the spare S5 pole opens before the other poles close. I have not contacted them.

3.  **December 1:** check T-114 to the chart as it stands, then do the function checks on page 2. A full match alone does not prove the charge lockout, stop lamps, horn or turn signals. Explain every mismatch or failed check before going on.

4.  **After the checkout:** pull fuse F3 and tag the hazard switch until T-114 is corrected. The hazards will then work only with the key in RUN.

5.  **Correct T-114** to Rev D, put F3 back, and read column B and row R1 again (table below). Then test the lamps, because the turn signals will now run through terminals 41 and 42 and no chart reading will show a bad connection there. With the key in RUN and hazards off, the left and the right turn signals must each flash. With hazards on, all four lamps must flash with the key in OFF and in RUN.

| **Reading**                                | **Rev C (chart now)** | **After both fixes** |
|--------------------------------------------|-----------------------|----------------------|
| Row R1                                     | 40 ohms               | 60 ohms              |
| Column B, pink boxes                       | As charted            | Same as column A     |
| Column B, rows 32, 33, 54, 55 (turn lamps) | Jumps 0 to 13.8 V     | Jumps 0 to 12.7 V    |
| All other chart readings                   | As charted            | No change            |

6.  **Release the eleven to Rev D only, and only after T-114 passes the function checks and step 5.** If that goes past December 4, let the date move. You cannot return the sets once they are cut.

#### For Sara and Guadalupe: before you start on December 1

80 volts is enough to shock you, and a wrench across this pack will burn you. Use insulated tools and rated gloves, and take off rings and watches. Rachel, since neither of them has worked on 80 V, please have someone qualified on it with them that day.

- **Key OFF is not dead.** While SD1 is out, the controller B+ stud has 74 V on it with the key OFF, because the batteries are connected. Pushing SD1 in does not make everything dead either. The battery side of it stays live: the battery posts, SD1 terminal 1 and charge inlet contact XC-1. The controller side takes about 15 minutes to drain. Measure before you touch.

- **There are two electrical systems, and only the 12 V one is grounded to the frame.** For the orange rows, put the black lead on the traction battery negative post (BT1 -). For the rest, use ground stud G1. About 39 V from either pack post to the frame is normal here (V1, V2). Never connect the pack to the frame, and never use a test light on the 80 V side.

- **In condition B the tractor is live with the key OFF.** Stay off the seat and keep clear of the wheels, which must be off the ground. Turn off the hazards or push SD1 to shut it down; the key will not. If B reads the same as A at row 28, fuse F3 or F9 is open or T-114 is not wired to Rev C. Stop and tell Rachel.

- **Do the power-off tab first.** SD1 should already be pushed in and tagged. Take the BT2 negative cable off, wait 15 minutes, and check that the B+ stud reads 0.0 V to BT1 -. After R1 to R7, put BT2 back, check that the hazard switch is off, remove the tags and pull SD1 out. Then read V1, V2 and A to H.

- **For E and F, go in this order:** key to RUN in neutral with the pedal up, sit down, release the park brake, then pick the direction. For F only, press the pedal last. Out of order, the controller may refuse to drive.

- **In F the drive wheels turn, up to full reverse speed.** In E one press of the pedal would do the same. Before either one, check that the tractor is secure on its stands with the drive wheels clear of the ground. One person stays on the seat and works the pedal; the other takes the readings and keeps hands, leads and clothing clear of the wheels and axle. For each F reading, attach the leads with the pedal up and the wheels stopped, step clear, press the pedal and read. Let the pedal up and wait for the wheels to stop before moving the leads. In an emergency push SD1, beside the seat. The reverse alarm is loud in F, so wear ear protection.

- **Function check after G, charge lockout:** leave the charger plugged in, the hazards off and the seat empty, and turn the key to RUN. Row 83 must go to 13.8 V and row 43 must stay at 0. If row 43 shows pack voltage, the lockout has failed: key OFF, stop, tell Rachel. Turn the key OFF before unplugging.

- **Function checks after H, lamps and horn:** leave SD1 pushed in and the key in RUN. Left and right turn signals must each flash, front and rear. The brake pedal must light both stop lamps and bring row 23 to about 12 V. The horn must sound.

- **Give it time.** After SD1 is pulled out, the contactor waits about 16 seconds to close and the B+ stud takes about 80 seconds to settle. The network can take up to 40 seconds to go to sleep, so wait that long after B before you read C.

- **Use the cavity maps on the form, not Larkspur’s connector sheet, for X2 and X4.** Larkspur draws those two from the other face, and X4 with the latch down. The form shows what you see from the wire side.

- **Some odd readings are right:** 2.4 V at the silent reverse alarm (rows 26, 58), 66.0 and 57.8 V at the brake and contactor coil drivers (rows 44, 45), and 0 or 12 V at the stopped motor encoder (rows 51, 52).

**What counts as a match.** Read rows 1 and 6 first in each condition. If the pack or 12 V battery is a little off the chart, the rows fed from it move by the same proportion. In G the pack starts lower and climbs to 87.5 V at the end of charging. After that, my working limits are 1 V on 80 V rows, 0.3 V on 12 V rows, 0.2 V on CAN, 0.05 V on pedal and seat, and 5% on ohms. Where a chart note gives a different limit, use the note. In G, CAN H can read a few tenths high and CAN L a few tenths low (rows 11 and 12, and every row that repeats them). Tray temperature moves with the weather: see the note at row 18.

All of this comes from the Larkspur drawings and data sheets. I have not seen the tractor. Six ground wires have no number on the drawings; I entered 240 and marked them as assumed.

Yours truly,

Yasmin Greene  
Keehi Ground Vehicle Engineering
