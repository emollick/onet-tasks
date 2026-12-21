# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-2026-07\_calculations.xlsx

[Open the file](output/TR-2026-07_calculations.xlsx) · Excel workbook, 1.1 MB

**Sheet: Guide**

| TR-2026-07 calculation workbook, Chickasaw flood gate hoists 1 to 4 |   |
|---|---|
| WO 260412, procedure ATP-FH-014 Rev C. Goes with the Word report of the same number. |   |
| Sheet | What is on it |
| Results | Every line of ATP section 8 for every hoist, linked to the sheets below. Start here. |
| Constants | Limits and constants. Change here only. |
| Load\_channel | Certificate, daily shunt readings, correction factor for hoists 3 and 4, and a power check that does not use the load cell. |
| Winding\_insulation | ATP 6.1, 6.2, 6.4. |
| Heat\_run | ATP 6.3, with the resistance readings from the shop log. |
| Hoist4\_curve | Carrying hoist 4 resistance back to 30 s, and the same method tried on hoists 1 to 3. |
| Start\_temperature | How much a warm or cold start still affects the rise after 60 minutes. |
| Speed\_current | ATP 7.1 to 7.3, and the hoist 1 lead-rolling check. |
| Brake | ATP 7.4 to 7.6. |
| Cutout | ATP 7.7. |
| Limits\_transmitter | ATP 7.8 and 7.9. |
| TT1\_H1 to TT1\_H4 | Load tower files, unchanged. Sheet row number = line number in the CSV file. |
| DY2\_1A to DY2\_4 | Dynamometer runs, unchanged. Same rows as Caleb's DY2 workbook. |
| Following a number back |   |
| Blue = typed from the shop log, Clark Landing data sheet, certificate or tower file header. Black = formula. Yellow = a result carried to the report or a key check. |   |
| On Results, click a value and follow the link to its calculation sheet. The formulas there point at the raw sheet, by run number and time. |   |
| Raw sheets are copies of the files Caleb left. Nothing was removed or corrected on them. The load correction is applied only on the calculation sheets. |   |
| Run 1A (stopped at 23 minutes) is not used for acceptance. It is used for hoist 1 cold temperatures and on Start\_temperature. |   |
| Run 2-T11 (hoist 2, brake slipped) is shown on Brake. The result carried forward is the repeat, 2-T12. |   |

**Sheet: Results**

| TR-2026-07: results against ATP-FH-014 Rev C section 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values and the number check are live. The disposition is a judgment, typed, with its reason in the last column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Test, worst case | Limit | Hoist 1 result | Number check | Disposition | Hoist 2 result | Number check | Disposition | Hoist 3 result | Number check | Disposition | Hoist 4 result | Number check | Disposition | Reason where the disposition is not simply the number |
| 6.1 | Winding resistance unbalance | 0.02 | 0.0015 | meets | Pass | 0.0017 | meets | Pass | 0.0012 | meets | Pass | 0.0012 | meets | Pass |   |
| 6.2 | Insulation before heat run, at 40 °C, megohm | 100 | 380.522 | meets | Pass | 468.459 | meets | Pass | 69.1983 | does not | Repeat | 338.246 | meets | Pass | Hoist 3: motor was 8.6 °C and below dew point straight off the yard trailer. Read it again dry and at shop temperature. |
| 6.3 | Winding temperature rise, °C | 80 | 75.2791 | meets | Pass | 72.049 | meets | Pass | 75.731 | meets | Repeat | 83.8428 | does not | Fail | Hoist 1 started 9 °C warm, which reads high, so the pass stands. Hoist 3 started 10 °C cold, which reads low; from a fair start it would be about 80 °C. Hoist 4 is carried back to 30 s. |
| 6.4 | Insulation after heat run, at 40 °C, megohm | 100 | 634.924 | meets | Pass | 688.572 | meets | Pass | 585.932 | meets | Pass | 550.639 | meets | Pass |   |
| 7.1 | Speed, raise, ft/min | 10.8 to 13.2 | 12.01 | meets | Pass | 11.99 | meets | Pass | 12.02 | meets | Pass | 12 | meets | Pass | Band is 10.8 to 13.2 ft/min. |
| 7.1 | Speed, lower, ft/min | 10.8 to 13.2 | 12.46 | meets | Pass | 12.45 | meets | Pass | 12.4343 | meets | Pass | 12.4443 | meets | Pass | Band is 10.8 to 13.2 ft/min. |
| 7.2 | Line current, highest phase, A | 13.2 | 12.6657 | meets | Pass | 11.408 | meets | Pass | 10.9688 | meets | Pass | 10.9563 | meets | Pass | Hoist 1 will be read again with 7.3 because it is the same run. |
| 7.3 | Current unbalance | 0.1 | 0.1239 | does not | Repeat | 0.0181 | meets | Pass | 0.0185 | meets | Pass | 0.0176 | meets | Pass | Hoist 1: over the limit in all three runs, caused by the MCC-4 supply (1.75 % voltage unbalance). Repeat on a balanced supply. |
| 7.4 | Brake stop, longest, in | 2 | 0.94 | meets | Pass | 1.86 | meets | Repeat | 0.97 | meets | Pass | 1.06 | meets | Pass | Hoist 2: number is good but was taken before the brake spring was reset. |
| 7.5 | Brake release voltage, highest | 0.85 | 0.8174 | meets | Pass | 0.7217 | meets | Repeat | 0.8261 | meets | Pass | 0.813 | meets | Pass | Hoist 2: number is good but was taken before the brake spring was reset. A tighter spring needs more voltage. |
| 7.6 | Static hold, lowest true load, % of rated | 1.5 | 1.5017 | meets | Pass | 1.5018 | meets | Pass | 1.4427 | does not | Repeat | 1.4414 | does not | Repeat | Hoists 3 and 4: the load channel read 4.2 % high, so the hold was short of 30,000 lbf. Hoist 2 is run 2-T12, after the brake was reset. |
| 7.6 | Static hold, hook movement, in | 0.05 | 0.01 | meets | Pass | 0.01 | meets | Pass | 0.02 | meets | Repeat | 0.02 | meets | Repeat | Movement was small on 3 and 4, but at too little load to count. |
| 7.7 | Overload cutout, lowest, % of rated | 1.15 | 1.1986 | meets | Pass | 1.189 | meets | Pass | 1.218 | meets | Pass | 1.1157 | does not | Fail | Corrected for the load channel. Hoist 3 is inside the band. Hoist 4 opens early on all three trials. |
| 7.7 | Overload cutout, highest, % of rated | 1.25 | 1.2057 | meets | Pass | 1.1927 | meets | Pass | 1.2254 | meets | Pass | 1.1212 | meets | Fail | Hoist 4: even the highest trial is under the 115 % lower limit. |
| 7.8 | Limit switch, worst deviation, in | 0.25 | 0.123 | meets | Pass | 0.076 | meets | Pass | 0.162 | meets | Pass | 0.062 | meets | Pass |   |
| 7.9 | Position transmitter, worst error, % of span | 0.005 | 0.0015 | meets | Pass | 0.0005 | meets | Pass | 0.0043 | meets | Pass | 0.0014 | meets | Pass |   |
|   | Lines of the ATP table not yet passed (7.6 and 7.7 count once each) |   |   |   | 1 |   |   | 2 |   |   | 3 |   |   | 3 |   |
|   | Release status |   |   |   | Hold |   |   | Hold |   |   | Hold |   |   | Hold |   |
| Pass: the reading stands and meets the limit.   Repeat: the reading does not settle the question, run it again in our shop.   Fail: a good reading outside the limit, goes to Clark Landing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Constants**

| Limits and constants |   |   |   |
|---|---|---|---|
| ATP-FH-014 Rev C section 8, and the few constants the working uses. Change a value here and the results and number checks follow. Dispositions are typed. |   |   |   |
| Item | Value | Unit | Where it comes from |
| 6.1 Winding resistance unbalance, max | 0.02 |   | ATP section 8 |
| 6.2 / 6.4 Insulation resistance at 40 °C, min | 100 | megohm | ATP section 8 |
| 6.3 Winding temperature rise, max | 80 | °C | ATP section 8; Clark Landing data sheet section 1 |
| 7.1 Speed, min | 10.8 | ft/min | ATP section 8 |
| 7.1 Speed, max | 13.2 | ft/min | ATP section 8 |
| 7.2 Line current, max | 13.2 | A | ATP section 8, motor nameplate |
| 7.3 Current unbalance, max | 0.1 |   | ATP section 8 |
| 7.4 Brake stop distance, max | 2 | in | ATP section 8 |
| 7.5 Brake release voltage, max | 0.85 | of 460 V | ATP section 8 |
| 7.6 Static hold load, min | 1.5 | of rated | ATP 7.6 (30,000 lbf) |
| 7.6 Hook movement, max | 0.05 | in | ATP section 8 |
| 7.7 Overload cutout, min | 1.15 | of rated | ATP section 8 (23,000 lbf) |
| 7.7 Overload cutout, max | 1.25 | of rated | ATP section 8 (25,000 lbf) |
| 7.8 Limit switch deviation from average, max | 0.25 | in | ATP section 8 |
| 7.9 Position transmitter error, max | 0.005 | of span | ATP section 8 (0.60 in) |
| Rated line load | 20000 | lbf | ATP section 3 |
| Rated load tolerance, plus or minus | 0.05 |   | ATP section 7 |
| Rated brake coil voltage | 460 | V | ATP section 3 |
| Position transmitter span | 120 | in | ATP section 3 |
| Copper constant for resistance method | 234.5 | °C | IEEE 112 / NEMA MG 1, copper windings |
| Time after shutdown at which resistance counts as the shutdown value | 30 | s | IEEE 112, machines this size. A first reading inside this time is used as it stands; a later one is extrapolated back to it. |
| Steady-travel window starts | 5 | s | Judgment: clear of starting current and acceleration |
| Steady-travel window ends | 40 | s | Judgment: ends before the hoist stops |
| Shop air averaged from this minute of the heat run | 45 | min | Last quarter of the 60 minute run |
| Short-time heat run must start within this much of shop air | 5 | °C | NEMA MG 1, time ratings (quoted from memory of the standard; check against the shop copy) |
| Load channel shunt may differ from its certificate by | 0.005 |   | Same as the channel accuracy in the instrument register |
| Supply voltage unbalance above which motor currents are not a fair test | 0.01 |   | NEMA MG 1. ATP-FH-014 does not set a limit. |

**Sheet: Load\_channel**

| Load channel LC-101 / SC-204: how far off, and on which days |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Certificate SR-26-0388 (as found 03/17/2026), shunt readings from the header of each tower file. |   |   |   |   |   |   |
| A. Certificate SR-26-0388, readings in tension, lbf |   |   |   |   |   |   |
| Applied | As found | As found / applied | As left | As left / applied |   |   |
| 5000 | 5210 | 1.042 | 5002 | 1.0004 |   |   |
| 10000 | 10420 | 1.042 | 9997 | 0.9997 |   |   |
| 15000 | 15633 | 1.0422 | 15004 | 1.0003 |   |   |
| 20000 | 20842 | 1.0421 | 20006 | 1.0003 |   |   |
| 25000 | 26052 | 1.0421 | 24995 | 0.9998 |   |   |
| 30000 | 31266 | 1.0422 | 30008 | 1.0003 |   |   |
| 35000 | 36470 | 1.042 | 35009 | 1.0003 |   |   |
| 40000 | 41684 | 1.0421 | 39993 | 0.9998 |   |   |
| Average as-found ratio (factor used) |   | 1.0421 |   |   |   |   |
| Spread of the ratio across the range |   | 0.0002 |   |   |   |   |
| Conditioner excitation, as found / nominal, V | 10.421 | 1.0421 | The excitation error explains the whole shift. The cell itself did not change (2.4013 mV/V against 2.4011 in 2025). |   |   |   |
| B. Was the channel off on each test day? |   |   |   |   |   |   |
|   | Reference | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 | Note |
| Tower test date |   | 03/03/2026 | 03/05/2026 | 03/10/2026 | 03/12/2026 |   |
| Zero in file header, lbf |   | 4 | -6 | 3 | 8 |   |
| Shunt in file header, lbf | 15002 | 15004 | 14997 | 15631 | 15634 | Reference = shunt on certificate SR-25-0402, 03/24/2025. As found 03/17/2026: 15,632 |
| Shunt / reference |   | 1.0001 | 0.9997 | 1.0419 | 1.0421 |   |
| Factor applied: true load = indicated load / factor |   | 1 | 1 | 1.0421 | 1.0421 | 1 when the shunt is within 0.5 % of reference, otherwise the as-found ratio above |
| Disagreement between shunt and certificate ratio |   |   |   | -0.0002 | 0 |   |
| The channel moved between 03/05 (shunt 14,997) and 03/10 (15,631). Spreader bars were proofed on this tower on 03/06. |   |   |   |   |   |   |
| C. Second check that does not use the load cell: motor input power raising the same indicated load at the same speed |   |   |   |   |   |   |
|   |   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 | Note |
| Motor input, steady raise, kW |   | 7.3417 | 7.3557 | 7.0499 | 7.0484 |   |
| Indicated load, steady raise, lbf |   | 20060.1 | 20080.1 | 20058.4 | 20061 |   |
| kW per 1,000 lbf indicated |   | 0.366 | 0.3663 | 0.3515 | 0.3513 |   |
| Hoists 3 and 4 against hoists 1 and 2 |   |   |   | 0.9597 |   | The motors had about 4 % less work to do, so the hook load really was about 4 % lower than shown. |
| Expected if the channel reads high by the factor |   |   |   | 0.9596 |   |   |

**Sheet: Winding\_insulation**

| 6.1 winding balance, 6.2 and 6.4 insulation resistance |   |   |   |   |   |
|---|---|---|---|---|---|
| Ohms and megohms typed from the shop log. Winding temperature is TC-3 (stator end turn) at the minute of the reading, looked up from the DY2 sheets. |   |   |   |   |   |
|   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 | Note |
| Shop log page | page 1 | pages 1, 2 | pages 2, 3 | page 3 |   |
| T1-T2, ohm | 1.1413 | 1.144 | 1.0894 | 1.1435 |   |
| T2-T3, ohm | 1.1433 | 1.1432 | 1.091 | 1.146 |   |
| T3-T1, ohm | 1.1401 | 1.1466 | 1.0916 | 1.1444 |   |
| Average, ohm | 1.1416 | 1.1446 | 1.0907 | 1.1446 |   |
| 6.1 Unbalance | 0.0015 | 0.0017 | 0.0012 | 0.0012 |   |
| Time of cold ohms | 07:45:00 | 07:43:00 | 07:36:00 | 07:55:00 |   |
| Winding temperature at that time, TC-3, °C | 20.7 | 22 | 9.4 | 20.7 | Hoist 3 came straight in off the yard trailer and was 9.4 °C, not the 21 °C shop air in the log. |
| T1-T2 moved to 25 °C, ohm | 1.1605 | 1.1574 | 1.1591 | 1.1628 |   |
| Clark Landing reading at 25 °C, ohm | 1.162 | 1.158 | 1.161 | 1.163 |   |
| Difference | -0.0013 | -0.0005 | -0.0017 | -0.0002 | All four agree with Clark Landing within 0.3 %, which confirms the winding temperatures used, hoist 3 included. |
| Time of cold insulation reading | 07:35:00 | 07:35:00 | 07:28:00 | 07:47:00 |   |
| Reading, megohm | 1450 | 1620 | 610 | 1280 |   |
| Winding temperature, TC-3, °C | 20.7 | 22.1 | 8.6 | 20.8 |   |
| Factor KT = 0.5^((40-T)/10) | 0.2624 | 0.2892 | 0.1134 | 0.2643 |   |
| 6.2 Insulation at 40 °C before heat run, megohm | 380.522 | 468.459 | 69.1983 | 338.246 |   |
| Shop air at that time, TC-1, °C | 21 | 21.5 | 20.8 | 21.1 |   |
| Shop RH at start, % | 41 | 44 | 58 | 46 |   |
| Dew point of shop air, °C | 7.2373 | 8.7278 | 12.2304 | 9.0234 | Magnus formula from shop air and RH. |
| Winding above (+) or below (-) dew point, °C | 13.4627 | 13.3722 | -3.6304 | 11.7766 | Hoist 3 was below the dew point of the shop air: moisture will condense on it. |
| What 6.2 would show if shop air were used (wrong for hoist 3) | 388.518 | 449.376 | 161.195 | 345.353 |   |
| Shutdown | 11:41:00 | 09:05:00 | 08:52:00 | 09:20:00 |   |
| Time of hot insulation reading | 11:55:00 | 09:19:00 | 09:06:00 | 09:34:00 |   |
| Minutes after shutdown | 14 | 14 | 14 | 14 | ATP 6.4 allows 30 minutes. |
| Reading, megohm | 52 | 68 | 47 | 24 |   |
| Winding temperature, TC-3, °C | 76.1 | 73.4 | 76.4 | 85.2 |   |
| Factor KT | 12.2101 | 10.1261 | 12.4666 | 22.9433 |   |
| 6.4 Insulation at 40 °C after heat run, megohm | 634.924 | 688.572 | 585.932 | 550.639 |   |

**Sheet: Heat\_run**

| 6.3 winding temperature rise by resistance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Resistance readings typed from the shop log, T1-T2. Temperatures looked up from the DY2 sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 | Note |   |   |   |   |   |   |   |   |   |   |
| Run | 1B | 2 | 3 | 4 |   |   |   |   |   |   |   |   |   |   |   |
| Cold T1-T2, R1, ohm | 1.1413 | 1.144 | 1.0894 | 1.1435 | Hoist 1: cold ohms from 07:45 the same morning, paired with the winding temperature at 07:45. |   |   |   |   |   |   |   |   |   |   |
| Winding temperature at cold ohms, T1, °C | 20.7 | 22 | 9.4 | 20.7 |   |   |   |   |   |   |   |   |   |   |   |
| Shop air, last 15 minutes, TC-1, °C | 21.29 | 21.7889 | 21.1856 | 21.4967 |   |   |   |   |   |   |   |   |   |   |   |
| First hot reading, s after shutdown | 26 | 24 | 27 | 150 |   |   |   |   |   |   |   |   |   |   |   |
| First hot reading, ohm | 1.4806 | 1.4644 | 1.4803 | 1.5 |   |   |   |   |   |   |   |   |   |   |   |
| Inside the 30 s allowed? | Yes | Yes | Yes | No, extrapolate |   |   |   |   |   |   |   |   |   |   |   |
| Resistance at shutdown, R2, ohm | 1.4806 | 1.4644 | 1.4803 | 1.5228 | Hoist 4 comes from sheet Hoist4\_curve. |   |   |   |   |   |   |   |   |   |   |
| Winding temperature, (R2/R1)(234.5+T1)-234.5, °C | 96.5691 | 93.8379 | 96.9165 | 105.34 |   |   |   |   |   |   |   |   |   |   |   |
| 6.3 Temperature rise, °C | 75.2791 | 72.049 | 75.731 | 83.8428 |   |   |   |   |   |   |   |   |   |   |   |
| End-turn thermocouple TC-3 at end of run, °C | 96.4 | 93.6 | 97 | 107 |   |   |   |   |   |   |   |   |   |   |   |
| TC-3 less shop air, °C | 75.11 | 71.8111 | 75.8144 | 85.5033 |   |   |   |   |   |   |   |   |   |   |   |
| TC-3 less resistance temperature, °C | -0.1691 | -0.2379 | 0.0835 | 1.6605 | Independent check. All within about 2 °C. |   |   |   |   |   |   |   |   |   |   |
| Winding at start of run, TC-3, °C | 30.3 | 21.8 | 10.7 | 20.7 |   |   |   |   |   |   |   |   |   |   |   |
| Shop air at start, TC-1, °C | 20.9 | 21.3 | 20.8 | 21.1 |   |   |   |   |   |   |   |   |   |   |   |
| Start offset from shop air, °C | 9.4 | 0.5 | -10.1 | -0.4 | Hoist 1 restarted warm after the water trip. Hoist 3 started cold. |   |   |   |   |   |   |   |   |   |   |
| Start within 5 °C of shop air? | No | Yes | No | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Share of start offset still there at 60 min | 0.4477 | 0.4477 | 0.4477 | 0.4477 | From the two hoist 1 runs, sheet Start\_temperature. |   |   |   |   |   |   |   |   |   |   |
| Effect on rise, °C | 4.2088 | 0.2239 | -4.5222 | -0.1791 |   |   |   |   |   |   |   |   |   |   |   |
| Estimated rise from a start at shop air, °C | 71.0703 | 71.8252 | 80.2532 | 84.0219 | For judgment only, not the test result. |   |   |   |   |   |   |   |   |   |   |
| If shop air were used for T1 (as logged, 21 °C) | 75.6682 | 70.769 | 91.4933 | 84.2423 | Wrong for hoist 3: gives a false failure. |   |   |   |   |   |   |   |   |   |   |
| If the first reading were used as it stands | 75.2791 | 72.049 | 75.731 | 78.765 | Wrong for hoist 4: gives a false pass, because the motor had 150 s to cool. |   |   |   |   |   |   |   |   |   |   |
| Readings after shutdown |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Hoist 1 |   |   |   | Hoist 2 |   |   |   | Hoist 3 |   |   |   | Hoist 4 |   |   |
|   | Time, s | T1-T2, ohm | Winding °C | Rise, °C | Time, s | T1-T2, ohm | Winding °C | Rise, °C | Time, s | T1-T2, ohm | Winding °C | Rise, °C | Time, s | T1-T2, ohm | Winding °C |
|   | 26 | 1.4806 | 96.5691 | 75.2791 | 24 | 1.4644 | 93.8379 | 72.049 | 27 | 1.4803 | 96.9165 | 75.731 | 150 | 1.5 | 100.262 |
|   | 60 | 1.4711 | 94.4448 | 73.1548 | 60 | 1.4548 | 91.6855 | 69.8966 | 60 | 1.4718 | 95.0135 | 73.828 | 180 | 1.4946 | 99.0566 |
|   | 90 | 1.4643 | 92.9243 | 71.6343 | 90 | 1.4478 | 90.116 | 68.3271 | 90 | 1.4645 | 93.3792 | 72.1936 | 210 | 1.4892 | 97.8514 |
|   | 120 | 1.4583 | 91.5827 | 70.2927 | 120 | 1.441 | 88.5913 | 66.8025 | 120 | 1.458 | 91.9239 | 70.7383 | 240 | 1.485 | 96.9141 |
|   | 150 | 1.4515 | 90.0622 | 68.7722 | 150 | 1.4351 | 87.2685 | 65.4796 | 150 | 1.4519 | 90.5582 | 69.3727 | 270 | 1.4794 | 95.6643 |
|   | 180 | 1.4463 | 88.8994 | 67.6094 | 180 | 1.4298 | 86.0802 | 64.2913 | 180 | 1.4471 | 89.4836 | 68.298 | 300 | 1.4757 | 94.8386 |
|   | 210 | 1.4413 | 87.7814 | 66.4914 | 210 | 1.4255 | 85.116 | 63.3272 | 210 | 1.4415 | 88.2298 | 67.0442 | 330 | 1.4722 | 94.0574 |
|   | 240 | 1.4371 | 86.8423 | 65.5523 | 240 | 1.4204 | 83.9726 | 62.1837 | 240 | 1.4376 | 87.3567 | 66.1711 | 360 | 1.4693 | 93.4102 |
|   | 270 | 1.4324 | 85.7913 | 64.5013 | 270 | 1.4169 | 83.1878 | 61.3989 | 270 | 1.4331 | 86.3492 | 65.1636 | 390 | 1.465 | 92.4506 |
|   | 300 | 1.4285 | 84.9193 | 63.6293 | 300 | 1.4138 | 82.4927 | 60.7039 | 300 | 1.4291 | 85.4536 | 64.2681 | 420 | 1.4629 | 91.9819 |
|   | 330 | 1.4255 | 84.2484 | 62.9584 | 330 | 1.409 | 81.4165 | 59.6276 | 330 | 1.4255 | 84.6477 | 63.4621 | 450 | 1.4594 | 91.2008 |
|   | 360 | 1.422 | 83.4658 | 62.1758 | 360 | 1.4054 | 80.6094 | 58.8205 | 360 | 1.4219 | 83.8417 | 62.6561 | 480 | 1.4571 | 90.6875 |
|   | 390 | 1.4185 | 82.6832 | 61.3932 | 390 | 1.4029 | 80.0488 | 58.2599 | 390 | 1.4196 | 83.3267 | 62.1412 | 510 | 1.455 | 90.2188 |
|   | 420 | 1.4161 | 82.1466 | 60.8566 | 420 | 1.3998 | 79.3538 | 57.5649 | 420 | 1.4162 | 82.5655 | 61.38 | 540 | 1.4523 | 89.6163 |
|   | 450 | 1.413 | 81.4534 | 60.1634 | 450 | 1.3974 | 78.8156 | 57.0268 | 450 | 1.4137 | 82.0058 | 60.8203 | 570 | 1.4497 | 89.036 |
|   | 480 | 1.411 | 81.0062 | 59.7162 | 480 | 1.3952 | 78.3224 | 56.5335 | 480 | 1.4114 | 81.4909 | 60.3053 | 600 | 1.4481 | 88.6789 |
|   | 510 | 1.4085 | 80.4472 | 59.1572 | 510 | 1.3932 | 77.874 | 56.0851 | 510 | 1.4087 | 80.8864 | 59.7008 |   |   |   |
|   | 540 | 1.4071 | 80.1341 | 58.8441 | 540 | 1.3905 | 77.2686 | 55.4797 | 540 | 1.4062 | 80.3267 | 59.1411 |   |   |   |
|   | 570 | 1.4045 | 79.5527 | 58.2627 | 570 | 1.3881 | 76.7305 | 54.9416 | 570 | 1.4045 | 79.9461 | 58.7605 |   |   |   |
|   | 600 | 1.4025 | 79.1055 | 57.8155 | 600 | 1.3869 | 76.4614 | 54.6725 | 600 | 1.4022 | 79.4311 | 58.2456 |   |   |   |

… (more columns in the original file)

**Sheet: Hoist4\_curve**

| Hoist 4: carrying the cooling curve back to 30 s |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fits use ln(ohm) against time, readings from 150 s on. Hoists 1 to 3 are fitted the same way to see how far the method misses a reading we do have. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hoist 1 |   |   |   |   | Hoist 2 |   |   | Hoist 3 |   |   | Hoist 4 |   |   |
| t, s | t squared | ln(ohm) |   |   | t, s | t squared | ln(ohm) | t, s | t squared | ln(ohm) | t, s | t squared | ln(ohm) |
| 150 | 22500 | 0.3726 |   |   | 150 | 22500 | 0.3612 | 150 | 22500 | 0.3729 | 150 | 22500 | 0.4055 |
| 180 | 32400 | 0.369 |   |   | 180 | 32400 | 0.3575 | 180 | 32400 | 0.3696 | 180 | 32400 | 0.4019 |
| 210 | 44100 | 0.3655 |   |   | 210 | 44100 | 0.3545 | 210 | 44100 | 0.3657 | 210 | 44100 | 0.3982 |
| 240 | 57600 | 0.3626 |   |   | 240 | 57600 | 0.3509 | 240 | 57600 | 0.363 | 240 | 57600 | 0.3954 |
| 270 | 72900 | 0.3594 |   |   | 270 | 72900 | 0.3485 | 270 | 72900 | 0.3598 | 270 | 72900 | 0.3916 |
| 300 | 90000 | 0.3566 |   |   | 300 | 90000 | 0.3463 | 300 | 90000 | 0.357 | 300 | 90000 | 0.3891 |
| 330 | 108900 | 0.3545 |   |   | 330 | 108900 | 0.3429 | 330 | 108900 | 0.3545 | 330 | 108900 | 0.3868 |
| 360 | 129600 | 0.3521 |   |   | 360 | 129600 | 0.3403 | 360 | 129600 | 0.352 | 360 | 129600 | 0.3848 |
| 390 | 152100 | 0.3496 |   |   | 390 | 152100 | 0.3385 | 390 | 152100 | 0.3504 | 390 | 152100 | 0.3819 |
| 420 | 176400 | 0.3479 |   |   | 420 | 176400 | 0.3363 | 420 | 176400 | 0.348 | 420 | 176400 | 0.3804 |
| 450 | 202500 | 0.3457 |   |   | 450 | 202500 | 0.3346 | 450 | 202500 | 0.3462 | 450 | 202500 | 0.378 |
| 480 | 230400 | 0.3443 |   |   | 480 | 230400 | 0.333 | 480 | 230400 | 0.3446 | 480 | 230400 | 0.3764 |
| 510 | 260100 | 0.3425 |   |   | 510 | 260100 | 0.3316 | 510 | 260100 | 0.3427 | 510 | 260100 | 0.375 |
| 540 | 291600 | 0.3415 |   |   | 540 | 291600 | 0.3297 | 540 | 291600 | 0.3409 | 540 | 291600 | 0.3731 |
| 570 | 324900 | 0.3397 |   |   | 570 | 324900 | 0.3279 | 570 | 324900 | 0.3397 | 570 | 324900 | 0.3714 |
| 600 | 360000 | 0.3383 |   |   | 600 | 360000 | 0.3271 | 600 | 360000 | 0.338 | 600 | 360000 | 0.3703 |
| Fit results |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |   |   |   |   |   |   |   |   |
| Straight: intercept |   | 0.3806 | 0.3695 | 0.3813 | 0.4138 |   |   |   |   |   |   |   |   |
| Straight: slope |   | -0.0001 | -0.0001 | -0.0001 | -0.0001 |   |   |   |   |   |   |   |   |
| Curve: intercept |   | 0.3918 | 0.3802 | 0.3918 | 0.4248 |   |   |   |   |   |   |   |   |
| Curve: t term |   | -0.0001 | -0.0001 | -0.0001 | -0.0001 |   |   |   |   |   |   |   |   |
| Curve: t² term |   | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Time wanted, s |   | 26 | 24 | 27 | 30 |   |   |   |   |   |   |   |   |
| Straight: ohm |   | 1.4604 | 1.4444 | 1.4612 | 1.5091 |   |   |   |   |   |   |   |   |
| Straight: rise, °C |   | 70.7533 | 67.5601 | 71.4441 | 80.7943 |   | A straight line is the least severe way to read the curve and is still over the limit. |   |   |   |   |   |   |
| Measured rise, °C |   | 75.2791 | 72.049 | 75.731 |   |   | Hoists 1 to 3 have a real reading at 24 to 27 s to compare with. |   |   |   |   |   |   |
| Straight is low by |   | 4.5258 | 4.489 | 4.2869 | 4.4339 |   |   |   |   |   |   |   |   |
| Curve: ohm |   | 1.4742 | 1.4577 | 1.4741 | 1.5228 |   |   |   |   |   |   |   |   |
| Curve: rise, °C |   | 73.8452 | 70.5411 | 74.3368 | 83.8428 |   | Result used in the report. The other figures are checks, and every one of them is over 80 °C. |   |   |   |   |   |   |
| Curve is low by |   | 1.4338 | 1.508 | 1.3942 | 1.4453 |   |   |   |   |   |   |   |   |
| Hoist 4 corrected for method error, °C: |   |   |   |   |   |   |   |   |   |   |   |   |   |
| from straight fit |   |   |   |   | 85.2281 |   |   |   |   |   |   |   |   |
| from curve fit |   |   |   |   | 85.2882 |   | Agrees with the end-turn thermocouple, Heat\_run row 17. |   |   |   |   |   |   |
| Straight, at 0 s |   |   |   |   | 81.5719 |   | For reference: IEEE 112 asks for the 30 s value on this size of motor. |   |   |   |   |   |   |
| Curve, at 0 s |   |   |   |   | 85.2918 |   |   |   |   |   |   |   |   |

**Sheet: Start\_temperature**

| How much of a warm or cold start is still there after 60 minutes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hoist 1 was loaded twice on 03/02: run 1A from 20.7 °C, run 1B from 30.3 °C. Same motor, same load, so the gap between them shows how a start offset fades. |   |   |   |   |   |   |
| Slope of ln(gap), per minute | -0.0134 |   |   |   |   |   |
| Time constant, minutes | 74.6695 |   |   |   |   |   |
| Run length, minutes | 60 |   |   |   |   |   |
| Share of the start offset left at 60 minutes | 0.4477 |   |   |   |   |   |
| Run 1A stopped at 23 minutes, so this is carried forward from 23 to 60 minutes. Good enough to say which way the error goes and roughly how big it is, not to pass or fail a motor. |   |   |   |   |   |   |
| Minutes under load | 1A end turn | 1A shop air | 1B end turn | 1B shop air | Gap, °C | ln(gap) |
| 0.167 | 21.4 | 20.9 | 31 | 20.9 | 9.6 | 2.2618 |
| 0.333 | 22.2 | 20.9 | 31.6 | 21 | 9.3 | 2.23 |
| 0.5 | 22.9 | 20.9 | 32.4 | 20.9 | 9.5 | 2.2513 |
| 0.667 | 23.5 | 21 | 33.1 | 20.8 | 9.8 | 2.2824 |
| 0.833 | 24.3 | 20.9 | 33.8 | 20.9 | 9.5 | 2.2513 |
| 1 | 25 | 20.8 | 34.5 | 21 | 9.3 | 2.23 |
| 1.167 | 25.5 | 20.9 | 34.9 | 21 | 9.3 | 2.23 |
| 1.333 | 26.4 | 21.1 | 35.5 | 20.9 | 9.3 | 2.23 |
| 1.5 | 26.7 | 20.9 | 36.2 | 20.9 | 9.5 | 2.2513 |
| 1.667 | 27.4 | 21 | 36.8 | 21 | 9.4 | 2.2407 |
| 1.833 | 28 | 20.9 | 37.2 | 20.9 | 9.2 | 2.2192 |
| 2 | 28.7 | 20.9 | 37.7 | 21 | 8.9 | 2.1861 |
| 2.167 | 29.2 | 21 | 38.5 | 21 | 9.3 | 2.23 |
| 2.333 | 29.8 | 21 | 39.1 | 21 | 9.3 | 2.23 |
| 2.5 | 30.3 | 20.9 | 39.5 | 20.9 | 9.2 | 2.2192 |
| 2.667 | 30.9 | 21 | 40.1 | 20.9 | 9.3 | 2.23 |
| 2.833 | 31.3 | 20.9 | 40.6 | 21 | 9.2 | 2.2192 |
| 3 | 31.6 | 21 | 41.1 | 20.9 | 9.6 | 2.2618 |
| 3.167 | 32.2 | 20.9 | 41.3 | 21 | 9 | 2.1972 |
| 3.333 | 32.8 | 20.9 | 41.9 | 21.1 | 8.9 | 2.1861 |
| 3.5 | 33.3 | 21 | 42.3 | 21.1 | 8.9 | 2.1861 |
| 3.667 | 33.8 | 21 | 42.8 | 21 | 9 | 2.1972 |
| 3.833 | 34.2 | 21.1 | 43.1 | 20.9 | 9.1 | 2.2083 |
| 4 | 34.6 | 21 | 43.7 | 21.1 | 9 | 2.1972 |
| 4.167 | 34.9 | 21 | 44 | 20.9 | 9.2 | 2.2192 |
| 4.333 | 35.4 | 21 | 44.4 | 21 | 9 | 2.1972 |
| 4.5 | 35.9 | 21 | 44.9 | 21 | 9 | 2.1972 |
| 4.667 | 36.4 | 21 | 45.5 | 21.1 | 9 | 2.1972 |
| 4.833 | 36.8 | 21 | 45.8 | 21.1 | 8.9 | 2.1861 |
| 5 | 37.1 | 21 | 46.1 | 21.1 | 8.9 | 2.1861 |
| 5.167 | 37.6 | 21.1 | 46.3 | 21 | 8.8 | 2.1748 |
| 5.333 | 38 | 21 | 46.8 | 21 | 8.8 | 2.1748 |
| 5.5 | 38.3 | 21 | 47.2 | 21 | 8.9 | 2.1861 |
| 5.667 | 38.7 | 20.9 | 47.4 | 21 | 8.6 | 2.1518 |
| 5.833 | 38.9 | 21.1 | 47.8 | 21.1 | 8.9 | 2.1861 |
| 6 | 39.2 | 21.1 | 48 | 21.1 | 8.8 | 2.1748 |
| 6.167 | 39.7 | 21 | 48.6 | 21 | 8.9 | 2.1861 |
| 6.333 | 40.2 | 21.1 | 48.8 | 21.1 | 8.6 | 2.1518 |
| 6.5 | 40.4 | 21 | 49.2 | 21 | 8.8 | 2.1748 |
| 6.667 | 40.8 | 21 | 49.4 | 21 | 8.6 | 2.1518 |
| 6.833 | 41.2 | 21.1 | 49.7 | 21 | 8.6 | 2.1518 |
| 7 | 41.4 | 21.1 | 50.1 | 21 | 8.8 | 2.1748 |
| 7.167 | 41.8 | 21.1 | 50.4 | 21 | 8.7 | 2.1633 |
| 7.333 | 42.1 | 21.1 | 50.6 | 21.1 | 8.5 | 2.1401 |
| 7.5 | 42.4 | 20.9 | 50.8 | 21.1 | 8.2 | 2.1041 |
| 7.667 | 42.6 | 21 | 51.3 | 21.1 | 8.6 | 2.1518 |
| 7.833 | 42.9 | 21 | 51.4 | 21 | 8.5 | 2.1401 |
| 8 | 43.3 | 21.1 | 51.8 | 21.1 | 8.5 | 2.1401 |
| 8.167 | 43.5 | 21.1 | 52.2 | 21.1 | 8.7 | 2.1633 |
| 8.333 | 43.7 | 21 | 52.2 | 21 | 8.5 | 2.1401 |
| 8.5 | 44.3 | 21.1 | 52.5 | 21.1 | 8.2 | 2.1041 |
| 8.667 | 44.5 | 21.1 | 52.9 | 21.1 | 8.4 | 2.1282 |

… (85 more rows in the original file)

**Sheet: Speed\_current**

| 7.1 speed, 7.2 line current, 7.3 current unbalance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Averages over the steady part of each run, taken live from the TT1 sheets. |   |   |   |   |   |   |
| A. Raising rated load |   |   |   |   |   |   |
|   | Hoist 1 | Hoist 1 | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |
| Run | 1-T01 | 1-T02 | 1-T03 | 2-T01 | 3-T01 | 4-T01 |
| Motor leads | as wired | rolled 1 | rolled 2 | as wired | as wired | as wired |
| Hook position at window start, in | 13.49 | 13.49 | 13.49 | 13.47 | 13.5 | 13.48 |
| Hook position at window end, in | 97.56 | 97.56 | 97.56 | 97.4 | 97.64 | 97.48 |
| Speed, ft/min | 12.01 | 12.01 | 12.01 | 11.99 | 12.02 | 12 |
| Indicated load, lbf | 20060.1 | 20061 | 20059.9 | 20080.1 | 20058.4 | 20061 |
| True load, lbf | 20060.1 | 20061 | 20059.9 | 20080.1 | 19248.3 | 19250.8 |
| True load, % of rated | 1.003 | 1.0031 | 1.003 | 1.004 | 0.9624 | 0.9625 |
| Volts L1-L2 | 465.884 | 465.885 | 465.893 | 461.405 | 461.996 | 460.699 |
| Volts L2-L3 | 452.997 | 453.008 | 452.971 | 459.776 | 460.585 | 461.879 |
| Volts L3-L1 | 464.3 | 464.315 | 464.289 | 461.911 | 460.414 | 460.177 |
| Voltage unbalance | 0.0175 | 0.0175 | 0.0175 | 0.0027 | 0.0022 | 0.0021 |
| Amps L1 | 12.6657 | 12.5797 | 12.6294 | 11.408 | 10.9688 | 10.6076 |
| Amps L2 | 9.9564 | 9.9916 | 9.918 | 11.0321 | 10.7424 | 10.9563 |
| Amps L3 | 11.187 | 11.2259 | 11.2631 | 11.2671 | 10.5967 | 10.7362 |
| 7.2 Highest phase, average over window, A | 12.6657 | 12.5797 | 12.6294 | 11.408 | 10.9688 | 10.9563 |
| Highest single reading, any phase, A | 12.83 | 12.76 | 12.83 | 11.56 | 11.19 | 11.16 |
| 7.3 Current unbalance | 0.1239 | 0.1166 | 0.1206 | 0.0181 | 0.0185 | 0.0176 |
| Motor input, kW | 7.3417 | 7.3403 | 7.3435 | 7.3557 | 7.0499 | 7.0484 |
| B. Lowering rated load |   |   |   |   |   |   |
|   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |   |   |
| Run | 1-T04 | 2-T02 | 3-T02 | 4-T02 |   |   |
| Hook position at window start, in | 103.83 | 103.84 | 103.85 | 103.84 |   |   |
| Hook position at window end, in | 16.61 | 16.69 | 16.81 | 16.73 |   |   |
| Speed, ft/min | 12.46 | 12.45 | 12.4343 | 12.4443 |   |   |
| Indicated load, lbf | 20060.2 | 20079.9 | 20060.9 | 20059.8 |   |   |
| True load, lbf | 20060.2 | 20079.9 | 19250.8 | 19249.7 |   |   |
| True load, % of rated | 1.003 | 1.004 | 0.9625 | 0.9625 |   |   |
| C. Hoist 1: does the high current stay with the line or move with the motor lead? |   |   |   |   |   |   |
| Amps in each motor lead | 1-T01 | 1-T02 | 1-T03 | Note |   |   |
| Motor lead T1 | 12.6657 | 9.9916 | 11.2631 |   |   |   |
| Motor lead T2 | 9.9564 | 11.2259 | 12.6294 |   |   |   |
| Motor lead T3 | 11.187 | 12.5797 | 9.918 |   |   |   |
| The log gives T1 to L2, T2 to L3, T3 to L1 for run 1-T02 and one more step for 1-T03. The high reading sits on line L1 in all three runs and lands on a different motor lead each time. |   |   |   |   |   |   |
| That puts the cause in the supply (MCC-4), not in the motor. Hoist 1 on DY-2, fed from MCC-2, is in the next block. |   |   |   |   |   |   |
| D. The same motors on DY-2, last 15 minutes of the heat run |   |   |   |   |   |   |
|   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |   |   |
| Amps L1 | 13.024 | 12.9673 | 13.0741 | 13.5239 |   |   |
| Amps L2 | 12.8886 | 12.8304 | 12.9282 | 13.3737 |   |   |
| Amps L3 | 13.0159 | 12.9583 | 13.058 | 13.5148 |   |   |
| Current unbalance | 0.0068 | 0.0068 | 0.0071 | 0.0072 |   |   |
| Input power, kW | 8.5228 | 8.4857 | 8.551 | 8.8502 |   |   |
| Torque, lb-ft | 30.0944 | 30.1067 | 30.1078 | 30.1056 |   |   |
| Voltage unbalance | 0.001 | 0.0011 | 0.0011 | 0.001 |   |   |

**Sheet: Brake**

| 7.4 brake stop, 7.5 brake release voltage, 7.6 static hold |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each value is looked up from the TT1 sheets by run number. |   |   |   |   |   |   |   |
| A. 7.4 Stop distance, lowering rated load: position when the contactor opens less position at rest, in |   |   |   |   |   |   |   |
| Stop |   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |   |   |
| Stop 1 |   | 0.91 | 1.79 | 0.96 | 1.02 |   |   |
| Stop 2 |   | 0.94 | 1.84 | 0.93 | 1.05 |   |   |
| Stop 3 |   | 0.89 | 1.81 | 0.97 | 1.01 |   |   |
| Stop 4 |   | 0.93 | 1.86 | 0.95 | 1.04 |   |   |
| Stop 5 |   | 0.92 | 1.82 | 0.96 | 1.06 |   |   |
| Longest |   | 0.94 | 1.86 | 0.97 | 1.06 |   |   |
| Position is taken at the first 0.02 s scan showing the contactor open. Taking the scan before adds 0.05 in and changes nothing. Hoist 2 stops were made at 1-7/16 in spring length, before the brake was reset. |   |   |   |   |   |   |   |
| Detail | Hoist | Run | Opens at, s | Position then, in | Position at rest, in | Distance, in |   |
| Hoist 1, stop 1 | 1 | 1-T05 | 1.5 | 63.71 | 62.8 | 0.91 |   |
| Hoist 1, stop 2 | 1 | 1-T06 | 1.5 | 61.01 | 60.07 | 0.94 |   |
| Hoist 1, stop 3 | 1 | 1-T07 | 1.5 | 66.09 | 65.2 | 0.89 |   |
| Hoist 1, stop 4 | 1 | 1-T08 | 1.5 | 60.56 | 59.63 | 0.93 |   |
| Hoist 1, stop 5 | 1 | 1-T09 | 1.5 | 59.55 | 58.63 | 0.92 |   |
| Hoist 2, stop 1 | 2 | 2-T03 | 1.5 | 63.33 | 61.54 | 1.79 |   |
| Hoist 2, stop 2 | 2 | 2-T04 | 1.5 | 60.34 | 58.5 | 1.84 |   |
| Hoist 2, stop 3 | 2 | 2-T05 | 1.5 | 60.8 | 58.99 | 1.81 |   |
| Hoist 2, stop 4 | 2 | 2-T06 | 1.5 | 64.1 | 62.24 | 1.86 |   |
| Hoist 2, stop 5 | 2 | 2-T07 | 1.5 | 59.61 | 57.79 | 1.82 |   |
| Hoist 3, stop 1 | 3 | 3-T03 | 1.5 | 62.39 | 61.43 | 0.96 |   |
| Hoist 3, stop 2 | 3 | 3-T04 | 1.5 | 63.66 | 62.73 | 0.93 |   |
| Hoist 3, stop 3 | 3 | 3-T05 | 1.5 | 59.78 | 58.81 | 0.97 |   |
| Hoist 3, stop 4 | 3 | 3-T06 | 1.5 | 64.58 | 63.63 | 0.95 |   |
| Hoist 3, stop 5 | 3 | 3-T07 | 1.5 | 62.59 | 61.63 | 0.96 |   |
| Hoist 4, stop 1 | 4 | 4-T03 | 1.5 | 62.13 | 61.11 | 1.02 |   |
| Hoist 4, stop 2 | 4 | 4-T04 | 1.5 | 61.19 | 60.14 | 1.05 |   |
| Hoist 4, stop 3 | 4 | 4-T05 | 1.5 | 60.26 | 59.25 | 1.01 |   |
| Hoist 4, stop 4 | 4 | 4-T06 | 1.5 | 62.79 | 61.75 | 1.04 |   |
| Hoist 4, stop 5 | 4 | 4-T07 | 1.5 | 61.21 | 60.15 | 1.06 |   |
| B. 7.5 Release voltage: coil volts at the first scan with the release switch made |   |   |   |   |   |   |   |
| Trial |   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 |   |   |
| Trial 1, V |   | 374 | 330 | 380 | 372 |   |   |
| Trial 2, V |   | 372 | 332 | 378 | 374 |   |   |
| Trial 3, V |   | 376 | 330 | 378 | 372 |   |   |
| Trial 1, % of 460 V |   | 0.813 | 0.7174 | 0.8261 | 0.8087 |   |   |
| Trial 2, % of 460 V |   | 0.8087 | 0.7217 | 0.8217 | 0.813 |   |   |
| Trial 3, % of 460 V |   | 0.8174 | 0.7174 | 0.8217 | 0.8087 |   |   |
| Highest |   | 0.8174 | 0.7217 | 0.8261 | 0.813 |   |   |
| C. Hoist 2: what the release voltage may be now that the spring is tighter (estimate, not a result) |   |   |   |   |   |   |   |
| Torque at 1-7/16 in, as found, lb-ft | 25 |   |   |   |   |   |   |
| Torque at 1-1/4 in, as left, lb-ft | 35 |   |   |   |   |   |   |
| Average release voltage at 25 lb-ft | 0.7188 |   |   |   |   |   |   |
| Scaled to 35 lb-ft (pull goes as volts squared) | 0.8505 |   |   |   |   |   |   |
| Hoists 1, 3 and 4 at 35 lb-ft, highest | 0.8261 |   |   |   |   |   |   |
| Spring table: Clark Landing data sheet section 4. The limit is 85 %, so this one could go either way. Hoist 2 gap was 0.036 in against 0.030 to 0.031 on the others, which also pushes the voltage up. |   |   |   |   |   |   |   |
| D. 7.6 Static hold |   |   |   |   |   |   |   |
|   |   | Hoist 1 | Hoist 2, first | Hoist 2, repeat | Hoist 3 | Hoist 4 | Note |
| Run |   | 1-T13 | 2-T11 | 2-T12 | 3-T11 | 4-T11 |   |
| Highest indicated load, lbf |   | 30146 | 27406 | 30140 | 30183 | 30141 |   |
| Hold starts (first scan at 30,000 indicated), s |   | 43 |   | 43 | 43 | 43 |   |
| Hold ends, s |   | 647 |   | 647 | 647 | 647 |   |
| Length of hold, min |   | 10.0667 |   | 10.0667 | 10.0667 | 10.0667 |   |
| Lowest indicated load in hold, lbf |   | 30035 |   | 30036 | 30068 | 30042 |   |
| Lowest true load in hold, lbf |   | 30035 | never reached | 30036 | 28853.7 | 28828.7 |   |
| Lowest true load, % of rated |   | 1.5017 |   | 1.5018 | 1.4427 | 1.4414 | Limit 150 % minimum. Hoists 3 and 4 were only pulled to about 144 %. |
| Average true load, % of rated |   | 1.5046 |   | 1.5045 | 1.4452 | 1.4437 |   |
| Hook position at start of hold, in |   | 40 | 40 | 40 | 40 | 40 |   |

… (3 more rows in the original file)

**Sheet: Cutout**

| 7.7 overload cutout |   |   |   |   |   |
|---|---|---|---|---|---|
| Load at the first scan with the cutout contact open, then corrected for the load channel. |   |   |   |   |   |
|   | Hoist 1 | Hoist 2 | Hoist 3 | Hoist 4 | Note |
| Trial 1, run | 1-T14 | 2-T13 | 3-T12 | 4-T12 |   |
| Trial 2, run | 1-T15 | 2-T14 | 3-T13 | 4-T13 |   |
| Trial 3, run | 1-T16 | 2-T15 | 3-T14 | 4-T14 |   |
| Trial 1, opens at, s | 16.1 | 15.7 | 18.5 | 14.9 |   |
| Trial 2, opens at, s | 16.2 | 15.8 | 18.4 | 14.8 |   |
| Trial 3, opens at, s | 16 | 15.8 | 18.6 | 15 |   |
| Trial 1, indicated, lbf | 24033 | 23780 | 25493 | 23307 |   |
| Trial 2, indicated, lbf | 24114 | 23854 | 25385 | 23254 |   |
| Trial 3, indicated, lbf | 23973 | 23828 | 25540 | 23368 |   |
| Factor applied | 1 | 1 | 1.0421 | 1.0421 |   |
| Trial 1, true, lbf | 24033 | 23780 | 24463.5 | 22365.7 |   |
| Trial 2, true, lbf | 24114 | 23854 | 24359.8 | 22314.9 |   |
| Trial 3, true, lbf | 23973 | 23828 | 24508.6 | 22424.3 |   |
| Trial 1, true, % of rated | 1.2017 | 1.189 | 1.2232 | 1.1183 |   |
| Trial 2, true, % of rated | 1.2057 | 1.1927 | 1.218 | 1.1157 |   |
| Trial 3, true, % of rated | 1.1986 | 1.1914 | 1.2254 | 1.1212 |   |
| Lowest, % of rated | 1.1986 | 1.189 | 1.218 | 1.1157 | Band is 115 % to 125 %. |
| Highest, % of rated | 1.2057 | 1.1927 | 1.2254 | 1.1212 |   |
| As indicated, average % of rated | 1.202 | 1.191 | 1.2736 | 1.1655 | Uncorrected, hoist 3 looks high and hoist 4 looks good. Corrected, it is the other way round. |

**Sheet: Limits\_transmitter**

| 7.8 geared limit switch, 7.9 position transmitter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the event tables at the end of each TT1 file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. 7.8 Position at trip, in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | H1 upper | H1 lower | H2 upper | H2 lower | H3 upper | H3 lower | H4 upper | H4 lower |   |   |   |   |   |   |   |
| 1 | 111.92 | 5.99 | 112.01 | 6.02 | 112.11 | 6.06 | 111.92 | 6.12 |   |   |   |   |   |   |   |
| 2 | 112 | 5.97 | 112.01 | 6.02 | 112.1 | 5.98 | 111.97 | 6.13 |   |   |   |   |   |   |   |
| 3 | 111.96 | 6.03 | 111.97 | 6.07 | 112.12 | 5.98 | 111.89 | 6.1 |   |   |   |   |   |   |   |
| 4 | 111.87 | 6.01 | 111.99 | 5.92 | 112.12 | 5.98 | 111.94 | 6.07 |   |   |   |   |   |   |   |
| 5 | 112.04 | 5.97 | 112.03 | 6.07 | 112.13 | 5.99 | 111.9 | 6.15 |   |   |   |   |   |   |   |
| 6 | 112.1 | 6 | 112.03 | 5.96 | 111.96 | 6.08 | 111.96 | 6.1 |   |   |   |   |   |   |   |
| 7 | 112.06 | 6.03 | 112.01 | 5.99 | 112.17 | 5.98 | 111.89 | 6.14 |   |   |   |   |   |   |   |
| 8 | 111.98 | 6 | 111.95 | 5.96 | 112.09 | 6 | 111.92 | 6.18 |   |   |   |   |   |   |   |
| 9 | 111.89 | 6.02 | 112 | 5.96 | 112.19 | 6.18 | 111.89 | 6.06 |   |   |   |   |   |   |   |
| 10 | 111.95 | 5.92 | 112.04 | 5.99 | 111.93 | 5.99 | 111.88 | 6.13 |   |   |   |   |   |   |   |
| Average | 111.977 | 5.994 | 112.004 | 5.996 | 112.092 | 6.022 | 111.916 | 6.118 |   |   |   |   |   |   |   |
| Worst, in | 0.123 | 0.074 | 0.054 | 0.076 | 0.162 | 0.158 | 0.054 | 0.062 |   |   |   |   |   |   |   |
| B. 7.9 Transmitter position = (mA - 4) / 16 x 120 in. Error = transmitter less laser LP-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | H1 laser, in | H1 mA | H1 xmtr, in | H1 error, in | H2 laser, in | H2 mA | H2 xmtr, in | H2 error, in | H3 laser, in | H3 mA | H3 xmtr, in | H3 error, in | H4 laser, in | H4 mA | H4 xmtr, in |
| 1 | 0 | 4.012 | 0.09 | 0.09 | 0 | 3.995 | -0.0375 | -0.0375 | 0 | 4.025 | 0.1875 | 0.1875 | 0 | 4.004 | 0.03 |
| 2 | 12.02 | 5.612 | 12.09 | 0.07 | 11.98 | 5.589 | 11.9175 | -0.0625 | 12 | 5.637 | 12.2775 | 0.2775 | 11.94 | 5.586 | 11.895 |
| 3 | 24.02 | 7.219 | 24.1425 | 0.1225 | 24.03 | 7.203 | 24.0225 | -0.0075 | 24.04 | 7.254 | 24.405 | 0.365 | 23.98 | 7.183 | 23.8725 |
| 4 | 35.99 | 8.811 | 36.0825 | 0.0925 | 35.95 | 8.796 | 35.97 | 0.02 | 36 | 8.855 | 36.4125 | 0.4125 | 35.94 | 8.775 | 35.8125 |
| 5 | 48.03 | 10.423 | 48.1725 | 0.1425 | 48.02 | 10.409 | 48.0675 | 0.0475 | 48.03 | 10.468 | 48.51 | 0.48 | 47.95 | 10.374 | 47.805 |
| 6 | 59.95 | 12.016 | 60.12 | 0.17 | 59.98 | 12.005 | 60.0375 | 0.0575 | 60.08 | 12.079 | 60.5925 | 0.5125 | 60.06 | 11.985 | 59.8875 |
| 7 | 71.94 | 13.616 | 72.12 | 0.18 | 71.94 | 13.6 | 72 | 0.06 | 71.98 | 13.66 | 72.45 | 0.47 | 72 | 13.579 | 71.8425 |
| 8 | 84.01 | 15.219 | 84.1425 | 0.1325 | 84.01 | 15.205 | 84.0375 | 0.0275 | 84.06 | 15.271 | 84.5325 | 0.4725 | 84.02 | 15.191 | 83.9325 |
| 9 | 96.01 | 16.814 | 96.105 | 0.095 | 96 | 16.803 | 96.0225 | 0.0225 | 96.04 | 16.855 | 96.4125 | 0.3725 | 96.03 | 16.794 | 95.955 |
| 10 | 108.03 | 18.411 | 108.082 | 0.0525 | 107.97 | 18.391 | 107.933 | -0.0375 | 108.01 | 18.436 | 108.27 | 0.26 | 108 | 18.394 | 107.955 |
| 11 | 120 | 20.007 | 120.052 | 0.0525 | 120 | 19.993 | 119.948 | -0.0525 | 120 | 20.027 | 120.203 | 0.2025 | 120 | 20.003 | 120.022 |
| Worst, in |   |   |   | 0.18 |   |   |   | 0.0625 |   |   |   | 0.5125 |   |   |   |
| % of span |   |   |   | 0.0015 |   |   |   | 0.0005 |   |   |   | 0.0043 |   |   |   |

… (more columns in the original file)

… (9 more sheets in the original file: TT1\_H1, TT1\_H2, TT1\_H3, TT1\_H4, DY2\_1A, DY2\_1B, DY2\_2, DY2\_3, DY2\_4)

## TR-2026-07\_Chickasaw\_gate\_hoists.docx

[Open the file](output/TR-2026-07_Chickasaw_gate_hoists.docx) · Word document, 154 KB

**Test Report TR-2026-07**

Rebuilt flood gate hoists 1 to 4, Chickasaw

| Equipment              | Four 10 ton wire rope gate hoists, s/n CL-26-0117 to 0120, tags FGH-2201 to FGH-2204 |
|------------------------|--------------------------------------------------------------------------------------|
| Rebuilt by             | Clark Landing Hoist and Motor Works, job CL-26-011                                   |
| Work order / procedure | WO 260412 / ATP-FH-014 Rev C                                                         |
| Tested                 | 03/02/2026 to 03/12/2026, DY-2 and TT-1                                              |
| Tested by / report by  | C. Edwards / J. Spencer                                                              |
| Distribution           | D. Nichols, G. Li, K. Patel                                                          |

#### 1 Summary

**None of the four can be hung today. Plan on hoists 1 and 2 for the crane on Thursday, March 26.** Each needs a short repeat test in our shop on Monday or Tuesday first. **Hoists 3 and 4 will not make that date**, so leave those two gates blocked and chained.

This changes Caleb's note of March 12. Hoist 4 is not good to hang, and hoists 1 and 3 do not go back to Clark Landing.

[TABLE]

**The crane.** Keep the March 26 booking, but do not load a hoist until Gloria Li has signed it off. We should be able to tell you yes or no on both by the end of Tuesday, March 24. Hoist 2 is the less certain one: its brake release test may land close to the limit, which is why it goes first. There is no spare if one of them fails.

**Ours, not his.** The uneven power (hoist 1), the wet storage (hoist 3) and the tower that read high (hoists 3 and 4) are ours. Section 5 sets out what to give Tariq Turner for hoist 4.

#### 2 Results

Every value below is worked in TR-2026-07_calculations.xlsx, sheet Results, which links back to the readings. Loads for hoists 3 and 4 are corrected (section 3.1).

[TABLE]

**Pass:** the reading stands and meets the limit. **Repeat:** the reading does not settle the question and has to be run again in our shop. **Fail:** a good reading outside the limit.

**Why some readings are marked Repeat:** hoist 1, 7.3, section 3.4. Hoist 2, 7.4 and 7.5, section 3.5. Hoist 3, 6.2 and 6.3, section 3.3. Hoists 3 and 4, 7.6, section 3.1. The 7.6 result for hoist 2 is the second run; on the first the brake slipped at about 27,300 lbf.

#### 3 Findings and working

##### 3.1 The tower load channel read 4.2 % high for hoists 3 and 4

Salt River found channel LC-101 / SC-204 out of tolerance on March 17 (certificate SR-26-0388). It read 1.0421 times the true load across the whole range, because the excitation supply in the conditioner had gone from 10.000 V to 10.421 V. The load cell had not changed. The shunt readings in our own tower files show which days are affected:

|                                              | **Hoist 1, 03/03** | **Hoist 2, 03/05** | **Hoist 3, 03/10**    | **Hoist 4, 03/12**    |
|----------------------------------------------|--------------------|--------------------|-----------------------|-----------------------|
| Shunt reading, lbf (15,002 expected)         | 15,004             | 14,997             | 15,631                | 15,634                |
| Channel                                      | Correct            | Correct            | 4.2 % high            | 4.2 % high            |
| Static hold, lowest, lbf: shown / true       | 30,035 / same      | 30,036 / same      | 30,068 / 28,854       | 30,042 / 28,829       |
| Cutout opens, average of rated: shown / true | 120.2 % / same     | 119.1 % / same     | 127.4 % / **122.2 %** | 116.5 % / **111.8 %** |

True load = indicated load / 1.0421. Three things follow:

- **Hoist 3 cutout passes.** It opens at 24,360 to 24,509 lbf, inside 23,000 to 25,000. Leave the adjuster alone.

- **Hoist 4 cutout fails.** It opens at 22,315 to 22,424 lbf. It only looked good because the tower read high.

- **The static holds on hoists 3 and 4 do not count.** They held, but at 144 % of rated load, not 150 %.

A check that does not use the load cell agrees. Lifting the same indicated load at the same speed, the motors on hoists 3 and 4 drew 7.05 kW against 7.35 kW on hoists 1 and 2. That is 96.0 %, and 1 / 1.0421 is also 96.0 %. The rated-load runs on hoists 3 and 4 were really at 19,250 lbf (96 %), which is inside the 5 % the procedure allows, so 7.1 to 7.4 stand.

**Spreader bars.** The channel moved some time between March 5 and March 10. Earl's crew proofed the new spreader bars on this tower on March 6. If it had already moved, the bars saw about 4 % less than the reading. Earl should check his shunt reading for that day before the bars are used.

##### 3.2 Heat runs

Rise = (R2 / R1) x (234.5 + T1) - 234.5 - shop air. R1 is the cold T1-T2 resistance and R2 the resistance at shutdown. T1 is the winding temperature when R1 was read, from the end-turn thermocouple. Shop air is the average over the last 15 minutes under load.

|                                                 | **Hoist 1, run 1B** | **Hoist 2**    | **Hoist 3**   | **Hoist 4**      |
|-------------------------------------------------|---------------------|----------------|---------------|------------------|
| R1, ohm, at T1, °C                              | 1.1413 at 20.7      | 1.1440 at 22.0 | 1.0894 at 9.4 | 1.1435 at 20.7   |
| First hot reading, s after shutdown             | 26                  | 24             | 27            | 150              |
| R2, ohm                                         | 1.4806              | 1.4644         | 1.4803        | 1.5228 (at 30 s) |
| Shop air, °C                                    | 21.3                | 21.8           | 21.2          | 21.5             |
| **Rise, °C (limit 80)**                         | **75.3**            | **72.0**       | **75.7**      | **83.8**         |
| Check: end-turn thermocouple above shop air, °C | 75.1                | 71.8           | 75.8          | 85.5             |
| Winding / shop air at start, °C                 | 30.3 / 20.9         | 21.8 / 21.3    | 10.7 / 20.8   | 20.7 / 21.1      |

**Hoist 4 fails.** A clip broke and the first reading was not taken until 150 s after shutdown. For a motor this size IEEE 112 accepts a first reading inside 30 s as the shutdown value; a later one has to be carried back to 30 s along the cooling curve. Used as it stands, the 150 s reading gives 79 °C and looks like a pass. Carried back, it gives 84 °C.

(picture)

Figure 1. Cooling after shutdown. The dashed line carries hoist 4 back to 30 s.

The answer does not depend on how the curve is drawn:

- A straight line on the log plot, the mildest reading of the data, gives 80.8 °C.

- The same curve fitted to the late readings of hoists 1 to 3, where we do have an early reading, comes out about 1.4 °C low. On that basis hoist 4 is nearer 85 °C.

- The end-turn thermocouple was 85.5 °C above shop air at shutdown. The log calls it normal, but it reached 107 °C against 94 to 97 °C on the other three.

- At the same torque this motor took 8.85 kW and 13.5 A, against 8.5 kW and 13.0 to 13.1 A for the others. Nameplate is 13.2 A.

- Clark Landing's own sheet shows burn damage at slots 14 to 17, and core loss up from 2.9 to 3.6 W/lb after stripping. The other three moved by 0.1 or less. A damaged core would cause this heating.

**Hoist 1 passes.** Run 1A stopped at 23 minutes on low cooling water. Run 1B was a full hour but started with the winding 9 °C above shop air. That makes the result read high, by about 4 °C, so 75 °C is on the safe side.

##### 3.3 Hoist 3 was tested cold and wet

The motor went from the yard trailer to the bench at 06:50 on March 9 after a wet weekend. The log gives 21 °C, which is shop air. The thermocouples in the winding read 8.6 °C at the insulation test and 9.4 °C at the cold ohms.

- **Insulation, 6.2.** 610 megohms at 8.6 °C corrects to 69 megohms at 40 °C, under the 100 limit. At 58 % humidity the dew point in the shop was about 12 °C, so moisture was condensing on the winding. Hot and dry after the heat run it read 586 megohms corrected, so the insulation itself looks sound.

- **Temperature rise, 6.3.** The right cold temperature gives 76 °C. Using 21 °C would have given 91 °C and a false failure. Corrected to 25 °C, the cold reading is 1.159 ohm against Clark Landing's 1.161, which confirms 9.4 °C.

- **But 76 °C cannot be accepted either.** NEMA MG 1 wants a short-time heat run started within 5 °C of shop air. This one started 10 °C below it, which makes the result read low. The two hoist 1 runs show about 45 % of a start offset is still there after an hour, so a fair start would give **about 80 °C, right on the limit**. It has to be run again.

##### 3.4 Hoist 1 current unbalance came from the supply

The reading is 12.4 % against a limit of 10 %. Caleb moved the motor leads round twice. The high current stayed on line L1 and landed on a different motor lead each time:

| **Run**             | **L1, A** | **L2, A** | **L3, A** | **Unbalance** | **Highest motor lead** |
|---------------------|-----------|-----------|-----------|---------------|------------------------|
| 1-T01, as wired     | 12.7      | 10.0      | 11.2      | 12.4 %        | T1                     |
| 1-T02, rolled once  | 12.6      | 10.0      | 11.2      | 11.7 %        | T3                     |
| 1-T03, rolled twice | 12.6      | 9.9       | 11.3      | 12.1 %        | T2                     |

Tower volts were 465.9 / 453.0 / 464.3, an unbalance of 1.75 %. The fab shop's preheat blankets were on the same feeder, MCC-4. Two days later, with the blankets off, it was 0.27 % and hoist 2 read 1.8 %. On the bench, fed from MCC-2, the hoist 1 motor was within 0.7 %. The motor is good, but the line has not been met, so it needs a run on a balanced supply.

##### 3.5 Hoist 2 brake was reset partway through

The first static hold slipped at about 27,300 lbf and the hook ran down 1.74 in. The spring was at 1-7/16 in, which is 25 lb-ft on Clark Landing's table, not 35. Caleb set it to 1-1/4 in (35 lb-ft) and the repeat held for ten minutes at 150 % with 0.01 in of movement.

The stops (7.4) and release voltage (7.5) were run before that change. A tighter spring stops the hook sooner but takes more voltage to release. Scaling the 72 % measured at 25 lb-ft gives about 85 % at 35 lb-ft, right at the limit. Hoists 1, 3 and 4 at 35 lb-ft needed 81 to 83 %, with a slightly smaller armature gap (0.030 to 0.031 in against 0.036). If the repeat comes out over 391 V, reset the gap to 0.030 in, check the spring is still at 1-1/4 in, and run 7.4, 7.5 and 7.6 again.

#### 4 Repeat tests before release

DY-2 and TT-1 are both open all week, and the load channel is back with certificate SR-26-0388. The order puts the two crane hoists first and leaves time to add hoist 3 to the claim if it needs it. It allows one hoist a day on the tower, the pace in Caleb's log.

| **Day**   | **Stand** | **Hoist** | **What to run**                                                                                    | **Done when**                                         |
|-----------|-----------|-----------|----------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| Mon 03/23 | TT-1      | 2         | 7.4 and 7.5 with the brake as it is now, spring 1-1/4 in. Measure and record spring and gap first. | All stops 2.00 in or less, all releases 391 V or less |
| Mon 03/23 | DY-2      | 3         | Motor off the hoist, thermocouples on, stand indoors overnight to dry and warm up.                 | Winding within 5 °C of shop air                       |
| Tue 03/24 | TT-1      | 1         | 7.2 and 7.3. Keep the fab shop off MCC-4. Check line volts before lifting.                         | Volts within 1 %, current unbalance 10 % or less      |
| Tue 03/24 | DY-2      | 3         | 6.1 to 6.4 complete, first hot reading inside 30 s.                                                | Limits in section 2                                   |
| Tue 03/24 |           | 1, 2      | Gloria Li signs or holds. Kathleen Patel told by end of day.                                       |                                                       |
| Wed 03/25 | TT-1      | 4         | 7.7 only, adjuster not touched, on the recalibrated channel. Supports the claim.                   | Readings in the claim file                            |
| Thu 03/26 | TT-1      | 3         | Motor back on and brake set, then 7.4, 7.5, 7.6 at a true 30,000 lbf, and 7.7 as a check.          | Limits in section 2                                   |
| Thu 03/26 | DY-2      | 4         | Heat run again, spare clips ready, first reading inside 30 s. Supports the claim.                  | Readings in the claim file                            |
| Fri 03/27 |           | 4         | Claim goes to Clark Landing, whether or not the two supporting runs are done.                      | Received by March 31                                  |

On every tower day, compare the shunt with the certificate (15,003 lbf as left) before any load goes on. Hoist 4 gets the whole procedure again after Clark Landing has worked on it, so its static hold is not repeated now. All four hoists should carry HOLD tags now; the log shows tags only on 1 and 3.

#### 5 What goes to Clark Landing and what does not

Their warranty covers failure to meet the ATP-FH-014 limits. An acceptance claim must reach them in writing, with the readings, by March 31, 2026. It excludes our power supply, test equipment, handling and storage.

[TABLE]

**Ask for:** the motor core and winding repaired or the motor replaced, at his cost. The cutout is a field adjustment, about 1 % a flat, so roughly eight flats to get back to 120 %. If he agrees in writing we can do that here. Do not touch it before then.

**Send with the claim:** shop log page 3, bench run 4, the hoist 4 tower file, certificate SR-26-0388, and workbook sheets Heat_run, Hoist4_curve, Load_channel and Cutout.

| **Not a claim**                                      | **Why**                                                                                                                                                                           |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hoist 2, brake spring at 25 lb-ft; his sheet says 35 | Tell him. It is fixed and cost us about an hour. We cannot prove how it left his shop: we had the motor off on March 4 and did not record the spring length when it went back on. |
| Hoist 1, current unbalance                           | Our supply. Section 3.4.                                                                                                                                                          |
| Hoist 3, low insulation reading                      | Our storage. Section 3.3.                                                                                                                                                         |
| Hoist 3, cutout                                      | Inside the band. Section 3.1.                                                                                                                                                     |
| Hoist 3, temperature rise                            | Open until the March 24 run. Over 80 °C from a proper start, add it to the claim.                                                                                                 |

#### 6 Departures from the procedure

- **Hoist 1, 6.3.** Run 1A stopped at 23 minutes on low cooling water. Run 1B restarted from zero with the winding 9 °C above shop air.

- **Hoist 1, 7.2 and 7.3.** Run three times, with the leads rolled twice, then put back.

- **Hoist 2, 7.6.** Stopped when the brake slipped (run 2-T11). Brake reset, then repeated (2-T12). 7.4 and 7.5 were not repeated after the reset.

- **Hoist 3, 6.2 and 6.3.** Motor tested at 8.6 to 10.7 °C, straight from outdoor storage.

- **Hoist 4, 6.3.** First resistance reading at 150 s.

- **Hoists 3 and 4, 7.1 to 7.7.** Load channel out of tolerance. Loads corrected in this report.

#### 7 Points for the Reliability Engineer

These are judgments the results rest on. Please accept or change them.

- **Hoist 3 cutout** is passed on a corrected reading. It will be run again on March 26 while the hoist is on the tower.

- **Hoist 1 heat run** is passed although it started warm, because the error is against the hoist.

- **Hoist 4 rise** is reported as 84 °C, from a second-order fit of log resistance against time, carried to 30 s.

- **Standards.** The 30 s rule (IEEE 112), the 5 °C start rule and the 1 % voltage figure (NEMA MG 1) are from working knowledge. Neither standard was in the job file. Please check them against the shop copies before they are quoted to Clark Landing.

- **Winding temperature** for the corrections is the end-turn thermocouple at the minute of the reading.

- **Steady travel** for 7.1 to 7.3 is 5 to 40 s into each run.

Worth adding to ATP-FH-014 at the next revision: a limit on supply voltage unbalance for 7.2 and 7.3; a limit on the daily shunt reading; a start temperature for 6.3; and a rule that 7.4 to 7.6 are all repeated if the brake is adjusted.

#### 8 Instruments

All were inside their calibration interval on the test dates. LC-101 / SC-204 was inside its interval but out of tolerance from some time between 03/05 and 03/10. The register printed 03/13 still shows it in tolerance.

| **ID**          | **Instrument**             | **Used for**            | **Calibration due**                  |
|-----------------|----------------------------|-------------------------|--------------------------------------|
| LC-101 / SC-204 | Tower load channel         | 7.1 to 7.4, 7.6, 7.7    | 03/31/2026 when used; now 03/17/2027 |
| TQ-07           | Torque transducer          | 6.3                     | 09/12/2026                           |
| PA-03           | Power analyzer             | 6.3, 7.2, 7.3           | 06/18/2026                           |
| TCM-12          | Thermocouple module        | 6.1 to 6.4              | 11/05/2026                           |
| MO-02           | Micro-ohmmeter             | 6.1, 6.3                | 07/22/2026                           |
| IR-05           | Insulation tester, 500 V   | 6.2, 6.4                | 05/06/2026                           |
| HG-08           | Shop thermo-hygrometer     | Shop humidity           | 09/30/2026                           |
| CT-11, 12, 13   | Tower current transformers | 7.2, 7.3                | 10/02/2027                           |
| LP-06           | Laser position sensor      | 7.1, 7.4, 7.6, 7.8, 7.9 | 12/03/2026                           |
| VM-09           | Voltmeter, brake coil      | 7.5                     | 06/25/2026                           |
| MA-04           | Loop calibrator            | 7.9                     | 10/21/2026                           |
| FG-02           | Feeler gauges              | Brake gap               | 01/12/2027                           |

#### 9 Signatures

|          | **Name**   | **Signature** | **Date** |
|----------|------------|---------------|----------|
| Prepared | J. Spencer |               |          |
| Reviewed | D. Nichols |               |          |
| Accepted | G. Li      |               |          |
