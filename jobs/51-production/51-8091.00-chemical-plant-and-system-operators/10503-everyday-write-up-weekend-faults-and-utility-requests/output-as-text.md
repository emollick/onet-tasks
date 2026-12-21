# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MNT-004-F2\_B14\_20Apr2026.xlsx

[Open the file](output/MNT-004-F2_B14_20Apr2026.xlsx) · Excel workbook, 18 KB

**Sheet: Notifications**

| Maintenance notifications: batch entry sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form MNT-004-F2.  One row per notification.  Planning loads this sheet as it stands. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | B14 Alkyd Unit |   | Period covered | 17-Apr-26 18:00 to 20-Apr-26 06:00 | Prepared by | Jesse Richards, B14 board, ext. 4140 |   | Date prepared | 2026-04-20 |   |   |   |   |   |   |
| Item | Action | Existing notification no. | Tag | Short text (40 characters max) | Long text | Found (date and time) | Damage code | Consequence | Timing | Priority | Work centre | Available from | Available to | Needed by | State left, isolation and hazards |
| 1 | NEW |   | BL-1452 | BL-1452 DE vibration 0.34 and rising | Scrubber fume fan rumbles at the drive end (DE). Heard louder than last weekend Sat 18-Apr 12:25. DE vibration (normal max 0.20, alert 0.30, stop 0.50 in/s) and DE bearing (max 160 degF):<br>Fri 17-Apr 20:00: 0.13, 126<br>Sat 18-Apr 12:25: 0.18, 139<br>Sun 19-Apr 00:00: 0.22, 144<br>Sun 19-Apr … | 2026-04-18 12:25 | VIB | A | 2 | 2 | ME-ROT | 2026-04-20 16:00 | 2026-04-21 06:00 | 2026-04-21 06:00 | Running. Must keep running until kettle 2 is empty, Mon 16:00. Both kettles are then empty until the kettle 1 charge Tue 06:00: 14 h. Next opening is only 6 h, Wed 22-Apr 16:00 to 22:00.<br>Board stops the fan and releases it. Lock out the 30 hp motor and block the wheel from turning.<br>Hot: DE … |
| 2 | NEW |   | TE-1401B | TE-1401B false full scale trips hot oil | Kettle 1 thermocouple B jumps to over 999 degF and trips the hot oil (TSHH-1401B, limit 500, closes XV-1401). No real high temp: TI-1401A steady at 465, normal 465 at reflux. Three trips:<br>Sat 18-Apr 02:14, B high for 3 min, reset 02:55<br>Sun 19-Apr 17:22, 2 min, reset 17:45<br>Sun 19-Apr 21:48, … | 2026-04-18 02:14 | INT | A | 2 | 2 | EI-INS | 2026-04-20 13:00 | 2026-04-21 06:00 | 2026-04-21 06:00 | Kettle 1 empty since Mon 04:00. Next charge, A14-0615, Tue 06:00. Thermowell stays in, so the kettle need not be opened.<br>Opening the B loop closes XV-1401: tell the board first. Isolate the B loop only. Do not bypass the trip. Prove TSHH-1401B closes XV-1401 with the board before handing … |
| 3 | NEW |   | ST-14-07 | ST-14-07 failed shut, PA line lost heat | Trap on the PA transfer line tracer passes nothing. Line skin TI-1474 (normal 295 to 320 degF) fell from 313 Sun 19-Apr 00:00 to 303 at 02:00, alarmed at 285 at 03:52, bottomed at 279 about 04:20.<br>Trap stone cold, inlet 139 degF at 03:52. Trap check Sun 11:30 to 12:25: inlet 171, outlet 92, … | 2026-04-19 03:52 | PLG | B | 2 | 2 | ME-PIP | 2026-04-20 13:00 | 2026-04-21 06:00 | 2026-04-21 06:00 | Tracer in service on the cracked bleeder, blowing live steam to the floor drain. Roped off. Temporary.<br>No PA charge until Tue 06:00. Tracer off 2 h at most. Steam back on by Tue 04:00 so the line is above 295 degF for the charge. Tell the board before shutting steam.<br>Shut the tracer steam … |
| 4 | NEW |   | TV-1402 | TV-1402 stem sticks then jumps about 12% | Kettle 2 hot oil valve. Stem sits still, then jumps about 12%: seen at the valve Sat 18-Apr 10:20 with the board stroking it. Air supply 62 psig, positioner output gauge moves smoothly.<br>In AUTO the kettle swings about 10 degF each side of SP 460 (normal +/- 5). TDA-1402 alarmed 5 times Sat 09:03 … | 2026-04-18 09:03 | STK | B | 2 | 2 | EI-INS | 2026-04-20 16:00 | 2026-04-21 18:00 | 2026-04-21 18:00 | In service in MAN. Kettle 2 holds A14-0614 until Mon 16:00: do not touch before then. Empty until the A14-0616 charge, Tue 18:00.<br>No bypass. Shut XV-1402 and the block valves both sides, cool and drain before opening. Leave the main hot oil header running.<br>Hot: oil at 550 degF, under pressure … |
| 5 | NEW |   | SS-1403 | SS-1403 flow alarm not reaching board | Safety shower at PA unloading runs full, 24 gpm, 74 degF, but no flow alarm comes in on the board. Run twice Sat 18-Apr 08:30 and again Sun 19-Apr 09:00: nothing on the board or in the alarm journal. SS-1401 and SS-1402 both alarmed on the same test, 08:31 and 08:37.<br>Suspected flow switch or its … | 2026-04-18 08:30 | NRS | A | 2 | 2 | EI-INS | 2026-04-20 13:00 | 2026-04-22 13:00 | 2026-04-22 13:00 | In service, water on and tagged. The shower itself works. Can be done with the unit running.<br>Isolate the flow switch circuit only and leave the water on. If the water has to go off, tell the board first and stop all work at PA unloading.<br>Run the shower with the board to prove the alarm, then … |
| 6 | CHG | 10048213 | P-1421B | P-1421B seal leak now 62/min, smoking | Raised 8-Apr as seal weeping, 5 drops/min. Now much worse. Seal, drops/min (normal max 10):<br>Fri 17-Apr 20:00: 8<br>Sat 18-Apr 04:00: 11<br>Sat 18-Apr 20:00: 28<br>Sun 19-Apr 00:00: 41<br>Sun 19-Apr 04:00: 62, smoking at the gland<br>Discharge 61 to 63 psig (58 to 66) and bearing 151 to 159 degF … | 2026-04-18 04:00 | LEK | A | 2 | 2 | ME-ROT | 2026-04-20 13:00 | 2026-04-22 13:00 | 2026-04-22 13:00 | Stopped, suction and discharge blocked in since Sun 05:15. Not locked out, not drained. Can be done with the unit running on A.<br>Lock out the 40 hp motor and both block valves. Prove the valves hold, cool and drain before opening.<br>Hot: pump still full of oil that was at 550 degF. Check casing … |
| 7 | NEW |   | LT-1412 | LT-1412 frozen at 31.4%, no high alarm | Thin tank 2 level has not moved from 31.4% since Sat 18-Apr 16:00. It matched the tape at 31% after the solvent precharge, then stuck once resin came in (drop started 19:00). Tape against LI-1412 (normal 10 to 85%):<br>Sat 18-Apr 20:05: tape 48, board 31.4<br>Sat 18-Apr 22:00: tape 83, board … | 2026-04-18 20:05 | NRS | C | 2 | 3 | EI-INS | 2026-04-21 05:00 | 2026-04-22 10:00 | 2026-05-04 13:00 | In service, reading false. T-1412 takes the A14-0614 drop Mon 13:00 to 16:00 and is transferred out by Tue 05:00. Then 12% heel until the solvent precharge Wed 10:00. Next opening: Thu 23-Apr 05:00 to 14:00.<br>Shut the root valve and prove it holds before breaking the flange: there is still liquid … |
| 8 | NEW |   | ST-14-03 | ST-14-03 blowing through, 291 degF out | Trap on the fatty acid tank T-1471 coil is passing live steam. Weekly trap check Sun 19-Apr 11:30 to 12:25: steam 150 psig, inlet 352 degF, outlet 291, steady loud hiss. Working traps on 150 psig read 214 to 224 at the outlet. Return line (5 psig) hot well past the trap.<br>It sounded the same last … | 2026-04-19 11:30 | PAS | C | 1 | 3 | ME-PIP | 2026-04-20 13:00 | 2026-05-04 13:00 | 2026-05-04 13:00 | In service, blowing through. Can be done with the unit running.<br>Shut the isolating valves both sides and bleed down before opening. No bypass, so the T-1471 coil is off for the job: the tank holds heat about 24 h. Tell the board when it goes off and on.<br>Hot: 150 psig steam, about 365 degF. … |
| 9 | NEW |   | LF-1427 | LF-1427 light out on PA tank stair | Light fixture on the PA tank stair, upper landing, is out. Found on the round Fri 17-Apr 20:10.<br>Checked: breaker in LP-14B is on. Suspected failed LED unit or driver.<br>Not the light on 10048240, which is the T-1411 lower landing.<br>Effect: landing is dark at night. The crew is using hand … | 2026-04-17 20:10 | ELE | C | 2 | 3 | EI-ELE | 2026-04-20 13:00 | 2026-05-04 13:00 | 2026-05-04 13:00 | Dead, breaker on. Can be done with the unit running, best in daylight.<br>Lock out the LP-14B breaker and prove dead at the fixture.<br>Not during the PA truck, Thu 23-Apr 08:00 to 12:00. The SS-1403 shower alarm is out: at PA unloading carry a radio and tell the board first.<br>Work at height. … |
| 10 | NEW |   | PI-1433 | PI-1433 stuck at 42 psig, line drained | Local gauge on the F-1431 bag filter inlet reads 42 psig with the pump down and the line drained. It should read 0. Range 0 to 160 psig. Seen Sun 19-Apr 03:20, after the A14-0611 transfer.<br>Tried: tapped it, no change. PDI-1431 is fine.<br>Suspected gauge or diaphragm seal damaged.<br>Effect: … | 2026-04-19 03:20 | NRS | D | 1 | 4 | EI-INS | 2026-04-20 13:00 | 2026-04-21 02:00 | 2026-06-19 13:00 | In service, reading false. Transfer through the filter ends Mon 13:00, next starts Tue 02:00. Line has to be drained first: ask the board. Next opening: Tue 21-Apr 05:00 to Wed 22-Apr 16:00.<br>Lock out P-1431A and B and block in the filter. Do not trust this gauge to show the line is dead: prove … |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Equipment**

| B14 equipment register (extract) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| SCE = safety-critical element. |   |   |   |   |   |   |
| Tag | Description | Location | SCE | Installed spare | Area class | Notes |
| R-1401 | Alkyd kettle 1, 6,000 gal | Kettle floor | N | None | Cl I Div 2 |   |
| R-1402 | Alkyd kettle 2, 6,000 gal | Kettle floor | N | None | Cl I Div 2 |   |
| AG-1401 | Kettle 1 agitator, 60 hp, VFD | Kettle floor | N | None | Cl I Div 2 |   |
| AG-1402 | Kettle 2 agitator, 60 hp, VFD | Kettle floor | N | None | Cl I Div 2 |   |
| TE-1401A | Kettle 1 batch thermocouple A, type J, in thermowell | Kettle floor | Y | None | Cl I Div 2 | Control and indication; input to TSHH-1401A hot oil trip |
| TE-1401B | Kettle 1 batch thermocouple B, type J, in thermowell | Kettle floor | Y | None | Cl I Div 2 | Input to TSHH-1401B. A or B alone closes XV-1401. Upscale burnout |
| XV-1401 | Kettle 1 hot oil trip valve | Kettle floor | Y | None | Cl I Div 2 |   |
| XV-1402 | Kettle 2 hot oil trip valve | Kettle floor | Y | None | Cl I Div 2 |   |
| TV-1401 | Kettle 1 hot oil control valve, 3 in, pneumatic, HART positioner | Kettle floor | N | None | Cl I Div 2 | Block valves both sides, no bypass |
| TV-1402 | Kettle 2 hot oil control valve, 3 in, pneumatic, HART positioner | Kettle floor | N | None | Cl I Div 2 | Block valves both sides, no bypass |
| E-1401 | Kettle 1 reflux condenser | Roof deck | N | None | Cl I Div 2 |   |
| E-1402 | Kettle 2 reflux condenser | Roof deck | N | None | Cl I Div 2 |   |
| D-1401 | Kettle 1 decanter | Roof deck | N | None | Cl I Div 2 |   |
| D-1402 | Kettle 2 decanter | Roof deck | N | None | Cl I Div 2 |   |
| T-1411 | Thin tank 1, 9,500 gal, agitated | Ground, north bay | N | None | Cl I Div 2 |   |
| T-1412 | Thin tank 2, 9,500 gal, agitated | Ground, north bay | N | None | Cl I Div 2 |   |
| LT-1411 | Thin tank 1 level, DP, flush diaphragm, root valve | Ground, north bay | N | None | Cl I Div 2 | Indication and LAH-1411 only |
| LT-1412 | Thin tank 2 level, DP, flush diaphragm, root valve | Ground, north bay | N | None | Cl I Div 2 | Indication and LAH-1412 only |
| LSHH-1411 | Thin tank 1 high-high level switch, 90% | Ground, north bay | Y | None | Cl I Div 2 | Independent of LT-1411. Last proof test 11-Mar-26, passed |
| LSHH-1412 | Thin tank 2 high-high level switch, 90% | Ground, north bay | Y | None | Cl I Div 2 | Independent of LT-1412. Last proof test 11-Mar-26, passed |
| H-1420 | Hot oil heater, gas fired, 8 MMBtu/h | Heater pad | N | None | Unclassified |   |
| P-1421A | Hot oil circulation pump A, 40 hp | Heater pad | N | P-1421B | Unclassified | Hot oil at 550 degF |
| P-1421B | Hot oil circulation pump B, 40 hp | Heater pad | N | P-1421A | Unclassified | Hot oil at 550 degF |
| P-1431A | Resin transfer pump A, gear | Ground, north bay | N | P-1431B | Cl I Div 2 |   |
| P-1431B | Resin transfer pump B, gear | Ground, north bay | N | P-1431A | Cl I Div 2 |   |
| F-1431 | Resin bag filter, 4-bag | Ground, north bay | N | None | Cl I Div 2 | Bags changed by operators on PDI-1431 |
| PI-1433 | F-1431 inlet pressure gauge, local, 0-160 psig, diaphragm seal | Ground, north bay | N | None | Cl I Div 2 | Local only. Bags are changed on PDI-1431 |
| PDI-1431 | F-1431 differential pressure | Ground, north bay | N | None | Cl I Div 2 |   |
| C-1450 | Fume scrubber | Roof deck | N | None | Unclassified |   |
| P-1451A | Scrubber recirculation pump A | Roof deck | N | P-1451B | Unclassified | Duplex suction strainer, operator cleaned |
| P-1451B | Scrubber recirculation pump B | Roof deck | N | P-1451A | Unclassified | Duplex suction strainer, operator cleaned |
| BL-1452 | Scrubber fume fan, 30 hp, belt drive | Roof deck | N | None | Unclassified | Air permit: must run whenever a kettle holds a batch or is on boil-out. Vibration alert 0.30 in/s, stop 0.50 in/s |
| PRV-1461 | 150/50 psig steam letdown | Utility alley | N | Manual bypass | Unclassified |   |
| ST-14-01 | Steam trap, 150 psig header drip, east | Utility alley | N | None | Unclassified | Inverted bucket 3/4 in |
| ST-14-02 | Steam trap, 150 psig header drip, west | Utility alley | N | None | Unclassified | Inverted bucket 3/4 in |
| ST-14-03 | Steam trap, fatty acid tank T-1471 coil | Tank row | N | None | Unclassified | Float and thermostatic 1 in. Isolating valves, no bypass |
| ST-14-04 | Steam trap, PA tank T-1472 coil A | Tank row | N | ST-14-05 coil | Cl I Div 2 | Float and thermostatic 1 in |
| ST-14-05 | Steam trap, PA tank T-1472 coil B | Tank row | N | ST-14-04 coil | Cl I Div 2 | Float and thermostatic 1 in |
| ST-14-06 | Steam trap, PA pump P-1473 jacket | Tank row | N | None | Cl I Div 2 | Thermodynamic 1/2 in |
| ST-14-07 | Steam trap, PA transfer line tracer | Pipe bridge, 9 ft | N | None | Cl I Div 2 | Thermodynamic 1/2 in. Strainer and bleeder ahead of trap |
| ST-14-08 | Steam trap, PA vent line tracer | Tank row | N | None | Cl I Div 2 | Thermodynamic 1/2 in |
| ST-14-09 | Steam trap, PRV-1461 outlet drip, 50 psig | Utility alley | N | None | Unclassified | Inverted bucket 3/4 in |
| ST-14-10 | Steam trap, 50 psig boil-out heater | Kettle floor | N | None | Cl I Div 2 | Float and thermostatic 2 in |
| ST-14-11 | Steam trap, unit heater UH-1, 50 psig | Ground, north bay | N | None | Cl I Div 2 | Seasonal |
| ST-14-12 | Steam trap, unit heater UH-2, 50 psig | Ground, north bay | N | None | Cl I Div 2 | Seasonal |
| P-1470A | Fatty acid feed pump A, packed gland | Tank row | N | P-1470B | Unclassified |   |
| P-1470B | Fatty acid feed pump B, packed gland | Tank row | N | P-1470A | Unclassified |   |
| T-1471 | Fatty acid tank, 20,000 gal, coil heated | Tank row | N | None | Unclassified | Holds heat about 24 h with the coil off |
| T-1472 | Molten phthalic anhydride (PA) tank, 12,000 gal | Tank row | N | None | Cl I Div 2 | PA freezes at 268 degF |
| P-1473 | Molten PA pump, steam jacketed | Tank row | N | None | Cl I Div 2 |   |
| LF-1427 | Light fixture, PA tank stair, upper landing | Tank row | N | None | Cl I Div 2 | LED, 120 V, lighting panel LP-14B |
| SS-1401 | Safety shower and eyewash, kettle floor | Kettle floor | Y | None | Cl I Div 2 | Flow switch alarms on the B14 board |
| SS-1402 | Safety shower and eyewash, thin tanks | Ground, north bay | Y | None | Cl I Div 2 | Flow switch alarms on the B14 board |
| SS-1403 | Safety shower and eyewash, PA unloading | Tank row | Y | None | Cl I Div 2 | Flow switch alarms on the B14 board |

**Sheet: Codes**

| Codes |   |   |   |
|---|---|---|---|
| From WI-MNT-004 rev 7 |   |   |   |
| Damage code | Meaning | Work centre | Covers |
| LEK | Leaking to outside | ME-ROT | Pumps, fans, agitators, seals, bearings, belts |
| PAS | Passing or blowing through | ME-PIP | Piping, steam traps, hand and relief valves, vessels, gaskets |
| PLG | Plugged or failed shut | EI-INS | Instruments, gauges, control and trip valves with their positioners, alarms |
| STK | Sticking or jerky movement | EI-ELE | Motors, drives, lighting, power |
| NRS | Frozen or no response |   |   |
| INT | Intermittent or erratic signal |   |   |
| VIB | High vibration |   |   |
| OVT | Overheating |   |   |
| ELE | Electrical failure |   |   |
| WRN | Worn or damaged |   |   |
| OTH | Other |   |   |

## PH-7\_B14\_20Apr2026.docx

[Open the file](output/PH-7_B14_20Apr2026.docx) · Word document, 39 KB

Harbeson Rolfe Inks & Resins, Spring Grove Works, Cincinnati. Form PH-7 rev 4. Send to the Chief Engineer, Powerhouse.

| **Unit**           | B14 Alkyd Unit                                                               | **Prepared by**         | Jesse Richards                                       |
|--------------------|------------------------------------------------------------------------------|-------------------------|------------------------------------------------------|
| **Period covered** | Mon 20-Apr-2026 to Sun 26-Apr-2026, 24:00 (section 1: from Fri 17-Apr 18:00) | **Date and time**       | Mon 20-Apr-2026, 12:30. Readings are to 06:00 today. |
| **To**             | Daniel Daniels, Powerhouse                                                   | **Contact at the unit** | B14 board, ext. 4140                                 |

#### 1. Supply out of range at the unit

| **Supply**               | **Read at** | **Needed**        | **Worst reading and time**                     | **Since when, and now**                                                                                                                                      | **Effect on the unit**                                                                                                                                                              | **What we need done**                                                                                                                                                                               |
|--------------------------|-------------|-------------------|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 150 psig steam           | PI-1460     | 145 to 155 psig   | 125 psig, Sat 18-Apr 15:20                     | Fell from 150 after 14:00 Sat, when a boil-out went on. Alarm at 135 at 14:24. 125 to 138 until the boil-out ended at 22:00. Now in range: 150 at Mon 06:00. | Boil-out on kettle 1 took 2 h 10 min to reach 200 degF, normally 1 h 15 min. Unit load then was 7,500 lb/h by our load table. Pressure has held at 3,800 lb/h (Sun 18:00 to 22:00). | Hold 145 to 155 psig at two heavier loads: 9,400 lb/h on Thu 23-Apr and 8,300 lb/h on Sat 25-Apr. First step on is Thu 06:00. See sections 3 and 4.                                                 |
| Tower water temperature  | TI-1466     | 85 degF or lower  | 91.4 degF, Sun 19-Apr 16:00 and 18:00          | Over 85 between 11:00 and 12:00 Sun (86.5 at 12:00). Still out: 87.3 at Mon 06:00, against 78.8 at 06:00 Sun.                                                | Reflux condenser outlets, max 120 degF: kettle 1 reached 125 Sun 16:00 and 18:00. Kettle 2 at 120 at Mon 06:00, its alarm in and out since 02:39. No batch lost.                    | 85 degF or lower as soon as you can. Kettle 2 needs it today until 16:00. Must be there by Tue 21-Apr 13:00, next reflux. Your No. 2 cell fan was reported down Sun 15:10: tell us when it is back. |
| Instrument air dew point | AI-1465     | -30 degF or lower | -12 degF, Mon 20-Apr 06:00, the latest reading | Was -43 Fri 18:00. Rising since Sat 12:00. Over -30 from Sun 08:00 (-28). Alarm at -20 Sun 19:31. Still out and rising, about 1 degF an hour.                | None yet. Air pressure in range, 91 to 93 psig. Drip leg at the B14 header blown Sun 20:10, dry. Wet air would reach the hot oil control and trip valves on both kettles.           | Bring it back to -30 degF or lower today. Tell the board what you find and when it will be in range.                                                                                                |
| None other               | \-          | \-                | \-                                             | \-                                                                                                                                                           | \-                                                                                                                                                                                  | \-                                                                                                                                                                                                  |

#### 2. Supply conditions needed for the period

| **Supply**     | **Condition needed at the unit**                                  | **In range now? (Y or N)** | **Remarks**                                                                                                                                                                                                                                                                                                                             |
|----------------|-------------------------------------------------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 150 psig steam | 145 to 155 psig at PI-1460, all hours                             | Y                          | 150 psig at Mon 06:00. Needed at up to 9,400 lb/h Thu 06:00 to 14:00 and 8,300 lb/h Sat 08:00 to 16:00. Outside those hours our highest all week is 4,400 lb/h, Tue 08:00 to 10:00. For your 24 h notice: first step on is Thu 06:00, so 24 h before is Wed 22-Apr 06:00. Loads are from our load table rev 6 and the week 17 schedule. |
| Tower water    | 85 degF or lower at TI-1466. 40 to 50 psig at PI-1467             | N                          | Temperature out, 87.3 degF at Mon 06:00. Pressure in range, 45 psig. Our lightest load is 120 gpm from Mon 16:00 to Tue 13:00. Highest is 1,190 gpm.                                                                                                                                                                                    |
| Instrument air | 85 to 100 psig at PI-1464. Dew point -30 degF or lower at AI-1465 | N                          | Dew point out, -12 degF at Mon 06:00 and rising. Pressure in range, 93 psig.                                                                                                                                                                                                                                                            |
| Nitrogen       | 60 to 75 psig at PI-1468                                          | Y                          | 68 psig at Mon 06:00. In range all weekend, 67 to 70.                                                                                                                                                                                                                                                                                   |
| Electric power | 480 V, normal feed at MCC-14                                      | Y                          | No loss of supply logged. Voltage is not read on our rounds.                                                                                                                                                                                                                                                                            |

#### 3. Highest hourly demand by day

[TABLE]

#### 4. Steam load steps of 1,500 lb/h or more

| **Day and date** | **Time** | **On or off** | **Step, lb/h** | **Unit total before, lb/h** | **Unit total after, lb/h** | **Cause**                        |
|------------------|----------|---------------|----------------|-----------------------------|----------------------------|----------------------------------|
| Thu 23-Apr       | 06:00    | On            | 4,800          | 2,700                       | 7,500                      | Kettle 1 caustic boil-out starts |
| Thu 23-Apr       | 08:00    | On            | 1,900          | 7,500                       | 9,400                      | PA truck unloading starts        |
| Thu 23-Apr       | 12:00    | Off           | 1,900          | 9,400                       | 7,500                      | PA truck unloading ends          |
| Thu 23-Apr       | 14:00    | Off           | 4,800          | 7,500                       | 2,700                      | Kettle 1 boil-out ends           |
| Sat 25-Apr       | 08:00    | On            | 4,800          | 3,500                       | 8,300                      | Kettle 2 caustic boil-out starts |
| Sat 25-Apr       | 16:00    | Off           | 4,800          | 7,500                       | 2,700                      | Kettle 2 boil-out ends           |
| No other steps   | \-       | \-            | \-             | \-                          | \-                         | \-                               |
|                  |          |               |                |                             |                            |                                  |

#### 5. Powerhouse reply

| Accepted as requested, or changes: |               |
|------------------------------------|---------------|
| Name                               | Date and time |
