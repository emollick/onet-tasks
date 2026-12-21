# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR-07\_4417\_ASC-2\_design\_review.xlsx

[Open the file](output/DR-07_4417_ASC-2_design_review.xlsx) · Excel workbook, 28 KB

**Sheet: Cover**

| Form DR-07 Rev F   Design Review Record |   |   |   |
|---|---|---|---|
| Tacony Transit Electronics, Inc. |   |   |   |
| Project no. | 4417 | Assembly | ASC-2 speed conditioner card |
| Designer | T. Kowalski | Reviewer | Ann Harper |
| Review date | 2026-07-15 | Build being released | 10 pilot cards for TCLRA |
| Documents reviewed |   |   |   |
| Document no. | Title | Rev | Date or note |
| IRD-4417 | Interface requirements, ASC-2 | B | 2026-05-18 |
| 4417-SCH-001 | Schematic, 2 sheets | A | 2026-07-02 |
| 4417-BOM-001 | Parts list | A | No date on file |
| 4417-CALC-001 | Design calculations, compliance | A | 2026-07-06 |
| 4417-TR-001 | Prototype bench test, unit P-01 | None | Tested 2026-07-07 to 07-09 |
| CDS-4417 | Component data summary | None | 2026-07-01 |
| EDR-012 | Derating and review rules | D | Effective 2025-02-10 |
| Disposition (pick one) | Hold and resubmit |   |   |
| Reasons for disposition | Do not order the pilot boards on Friday. The input half of the card does cure the low-speed dropouts: at 3 km/h and the largest sensor gap the weakest signal is 309 mV, and the worst card needs 230 mV. The rest of the card is not ready. Five Class A comments are open:<br>1. The speed outputs are … |   |   |
| Comment classes |   |   |   |
| A   Must be closed before any board is ordered. |   |   |   |
| B   Must be closed before production release. Pilot cards may be built. |   |   |   |
| C   Correct the paperwork or note for information. Does not hold a build. |   |   |   |

**Sheet: Requirements**

| One line for each requirement in the governing specification |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ref | Requirement (short) | Designer's figure | Reviewer's figure | Limit | Finding | Basis, and comment no. if any |
| 4.1 | Operate continuously, 24 to 45 V | Bench: 5.04 V rail at 24, 37.5 and 45 V | U1 at 150 °C at 45 V, 70 °C air. Within 110 °C only up to 25.5 V | U1 junction 110 °C max | Does not meet | Voltage headroom is fine at both ends. Heat is not, so the card cannot run continuously at 45 V. The bench readings were taken within 30 s of switch on. Checks RH3 to RH9. Comment 2. |
| 4.2 | Survive 100 V peak, 1 ms, 5 ohm source | "Clamped by D2", no figure | 72 V at U1 input, 67 V across U1 | 60 V across U1 | Does not meet | D2 clamps, but not low enough. Not tested. Checks RJ3 to RJ7. Comment 3. |
| 4.3 | Survive reversed supply, 45 V, no time limit | 45 V on D1, rated 1000 V | 45 V on D1, 800 V allowed | 45 V, indefinitely | Meets | D1 blocks and everything else sits behind it. Bench: 0.4 uA for 30 min with 45 V reversed, so nothing heats up. Check RK2. |
| 4.4 | Supply current | 28.4 mA | 41.1 mA | 150 mA max | Meets | Tyler's figure is for running channels. The worst state is all four outputs LOW. Bench read 36.0 mA. Check RG7. Will rise when comment 1 is closed. |
| 4.5 | Meet everything at -25 to +70 °C air, no fan | U1 at 115 °C (37.5 V, running) | U1 at 150 °C hot. Rated from 0 °C, not -25 °C | 110 °C max junction. Rated range to cover -25 °C | Does not meet | Tyler's 115 °C is already over the 110 °C in EDR-012. The chamber runs fed 5 V in at TP1 with B+ open, so U1 has not been tested hot or cold. Checks RH4, RH5, RH12. Comments 2 and 4. |
| 5.1 | One pulse per tooth, 3 to 90 km/h | 46.9 to 1407 Hz (622 mm average wheel) | 44.2 to 1499 Hz (660 mm and 584 mm) | None missed, none extra | Meets | Covers pulse detection at the comparator. It picks up every tooth down to 2.2 km/h on the worst card. Whether the pulse reaches the receivers is 6.1. Bench covered 45 to 1400 Hz at 24 °C. Checks RA4, RA5, RC8, RC10. Comments 8 and 9. |
| 5.2 | Meet 5.1 over the full sensor gap range | 328 mV signal, 162 mV threshold, ratio 2.03. Largest signal 42.2 V | 309 mV signal, 230 mV threshold, ratio 1.35. Largest signal 45.0 V | Ratio 1.25 min (EDR-012) | Meets | Passes with much less margin than Tyler shows. At the smallest gap and top speed R101 runs over our derating rule, but the channel still works. Checks RC5 to RC9, RD6. Comments 6 and 10. |
| 5.3 | No output transitions with 100 mV peak noise, standing | 159 mV, ratio 1.59 | 115 mV lowest threshold, ratio 1.15 | Above 100 mV | Meets | Lowest threshold with every tolerance helping the noise. Noise taken at the card pins. Bench: none in 10 min, all channels, three temperatures. Checks RC11 to RC13. |
| 5.4 | Load on the sensor, any signal level | R101, 10 kohm | 9.9 kohm | 5 kohm min | Meets | R101 is in series with everything, so the load never drops below it even with the clamps fully on. Check RD1. |
| 6.1 | Output LOW, both receivers connected | 5.07 mA available, 4.55 mA load, ratio 1.11 | 2.2 mA available, 9.1 mA load, ratio 0.24. Pin stays near 12 V | 1.5 V max. Ratio 1 min (EDR-012) | Does not meet | Tyler counted one receiver and left out the 0.7 x 0.7 derating. Bench also used one load, so its 0.2 V does not cover this. Checks RE7 to RE15. Comment 1. |
| 6.1 | Leakage when open | Bench 1.3 uA max | 50 uA max at 85 °C | 100 uA max | Meets | Data sheet maximum is half the limit. Check RE16. |
| 6.2 | LOW while SNS+ is positive | LOW (bench test 2) | LOW | LOW | Meets | Traced on sheet 2: SNS+ up, comparator HIGH, Q101 on, LED on, output LOW. Bench agrees. |
| 6.3 | LOW for 40 to 60 % of each period | Bench 49.9 to 55.6 % | 56.4 % at 44 Hz, worst card. 56.0 % at 1499 Hz, but 24 °C and one load only | 40 to 60 % | Not shown | Low speed is proven by calculation. High speed depends on how slowly the opto turns off, which is not known hot, cold or with both receivers. Checks RF1 to RF7. Comment 7. |
| 6.4 | All outputs open with no supply | LED off | No LED current. 50 uA max leakage | Open | Meets | By inspection of sheet 2: the LED is fed only from +5 V. Not bench tested. It is an easy check to add under comment 8. |
| 6.5 | Outputs and COM\_L isolated from B+, B- and sensors | 1500 V rms, 60 s, 3.2 uA | Opto rated 5000 V rms. No other part crosses | 1500 V rms, 60 s | Meets | Holds for the circuit. P-01 is hand wired, so its hipot says nothing about spacing on the real board. Repeat on a pilot card, comment 8. |
| 7 | Card edge pinout, 22 positions | "Meets", schematic sheet 1 | 20 of 22 pins match. Pin 17 carries CH3, pin 18 carries CH4 | Pin for pin. Pin 17 = CH4, pin 18 = CH3 | Does not meet | IRD pinout was buzzed out on car 104. The fixture was wired to the schematic, so the bench could not show the swap. Checks RL1 to RL22. Comment 5. |

**Sheet: Comments**

| Review comments |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Document and location | Comment | Class | What closes it | Designer response | Closed (initial, date) |
| 1 | SCH-001 sheet 2, R104 and OK101 (all channels). CALC-001 lines D3 to D8. TR-001 test 4 | The outputs cannot be relied on to pull both receivers LOW. Both pull-ups load the output together, so it must sink 9.1 mA. With the lowest LED current (4.5 mA), 100 % CTR and the EDR-012 factors for temperature and aging, 2.2 mA is available. With that current the pin would only come down to about … | A | A revised output stage and calculation showing available current at or above the load with both receivers, per EDR-012: minimum CTR at the actual LED current, x 0.7 x 0.7, rail and LED at their worst, logic rail 15.75 V, pull-ups 3135 ohm. Work it together with comment 2, because any extra LED … |   |   |
| 2 | SCH-001 sheet 1, U1 and note 2. CALC-001 lines E1 to E9. TR-001 tests 6 and 7 | U1 runs too hot. At 45 V with all four outputs LOW it dissipates 1.6 W and reaches 150 °C in 70 °C air. At 37.5 V it reaches 135 °C. The limit is 110 °C (EDR-012) and the part's maximum is 125 °C. Hector's own 36.0 mA at 45 V gives 141 °C. A standing car can hold this state for hours. CALC-001 uses … | A | A revised supply and calculation showing every junction at or below its EDR-012 limit at 45 V, 70 °C air, all outputs LOW, using the LED current that closes comment 1. As drawn, U1 may dissipate only 0.80 W, about 20 mA at 45 V, so there is no room for more load. |   |   |
| 3 | SCH-001 sheet 1, D2 and U1. CALC-001 line F3 | The 100 V transient over-stresses U1. Through 5 ohm, D2 takes about 5.4 A and clamps at up to 72 V. That leaves 67 V from U1 input to output against an absolute maximum of 60 V. If U1 fails short, the 5 V circuits see the battery. CALC-001 says only "Clamped by D2". | A | A revised protection scheme and calculation showing that no part exceeds its absolute maximum during the IRD 4.2 transient, using the TVS's highest clamping voltage at the surge current. With the LM317HVT as drawn, its input must stay at or below 64.7 V. The TVS standoff must still be 45 V or more. … |   |   |
| 4 | SCH-001 sheet 1, U1. CDS-4417. TR-001 Setup | U1 is not rated for the cold end. The LM317HVT operating junction range starts at 0 °C, and the card must start and run at -25 °C. The -25 °C runs did not exercise U1, since 5.00 V was fed in at TP1 with B+ open. | A | A regulator whose data sheet range covers -25 °C air at switch on, shown in the parts list and CDS-4417. It is Class A because it concerns the same part as comments 2 and 3, and all three need to be settled together. |   |   |
| 5 | SCH-001 sheet 1, J1 pins 17 and 18. Sheet 2, channel table. Compliance line 7 | Axle 3 and axle 4 outputs are swapped. Slot A5 has pin 17 = CH4 and pin 18 = CH3. The schematic has pin 17 = SPD\_OUT3 and pin 18 = SPD\_OUT4. The propulsion logic and the wheel slip card would each read axle 3 as axle 4 and the reverse, so a slip would be charged to the wrong axle. Fixture FX-31 was … | A | Both schematic sheets corrected to IRD-4417 section 7, then all 22 pins checked against the IRD by someone other than the person who made the change. Rewire FX-31 from the IRD, not from the schematic. |   |   |
| 6 | SCH-001 sheet 2, R101, R201, R301, R401. BOM item 10. CALC-001 section C | The input resistors run over our derating rule. At 90 km/h, smallest gap and a 584 mm wheel, R101 dissipates 76 mW. It is a 100 mW part and EDR-012 allows 50 mW. CALC-001 checks the clamp current but not the resistor. It is Class B because the part stays inside its full rating, so pilot cards would … | B | A calculation showing each input resistor at or below 50 % of rating at 90 km/h with a 45.0 V peak sensor signal. If the part size changes, so does the board, so do it in the same revision as comments 1 to 5. Recheck thresholds (IRD 5.2, 5.3) if the value changes. |   |   |
| 7 | SCH-001 sheet 2, OK101 (all channels). TR-001 tests 2 and 3 | LOW time at top speed is not shown over temperature. On the bench the opto adds about 40 us of LOW time, which gives 56 % at 1499 Hz. The limit of 60 % is reached at 67 us. The sweeps were run at 24 °C with one load, and CDS-4417 gives typical switching times only. Closing comment 1 will also … | B | Measured LOW time with the revised output stage at 1500 Hz, at -25, 24 and +70 °C, with both receiver loads. Add a short argument that a high-CTR part (300 %) also stays within 40 to 60 %. |   |   |
| 8 | TR-001, Setup and tests 1 to 9 | The bench conditions miss the corners of the IRD. One 3.3 kohm load, not two. Hot and cold runs with U1 bypassed. Supply readings within 30 s of switch on. U1 temperature at 37.5 V and 24 °C, not all outputs LOW. No sensor coil. 45 to 1400 Hz, not 44 to 1500. Pulse counts at 24 °C only. No surge … | B | A revised test plan written from the IRD, not from CALC-001, run on a pilot card: B+ at J1 in the chamber, two loads, 0.35 H and 860 ohm in series with the source, 44 to 1500 Hz at -25 and +70 °C, U1 soaked at 45 V with all outputs LOW, the IRD 4.2 surge, outputs open with no supply, and hipot. I … |   |   |
| 9 | CALC-001 lines A1 to A6, B9, C1 | The frequency range uses an average wheel (622 mm). The new wheel sets the lowest frequency and the worn wheel the highest: 44.2 and 1499 Hz, not 46.9 and 1407. Signal limits become 309 mV and 45.0 V. No requirement fails because of this alone. | C | CALC-001 corrected to use 660 mm for the low end and 584 mm for the high end, and carried through sections B and C. |   |   |
| 10 | CALC-001 lines B6 to B11 | The threshold calculation leaves out coil resistance, comparator offset, bias current, and the rail, reference and resistor tolerances. The worst threshold is 230 mV, not 162 mV, so signal margin is 1.35, not 2.03. Noise margin is 1.15, not 1.59. Both still pass. | C | CALC-001 section B redone at worst case. My checks RC1 to RC13 can be used for comparison, not as a replacement. |   |   |
| 11 | CALC-001 section E and Compliance sheet | The compliance sheet says "Meets" on every line, several of them on nominal figures or on tests that did not cover the requirement. Examples: 4.1 on a 30 s reading, 4.5 on chamber runs that bypassed U1, 6.1 on one load, 7 on the schematic itself. Card current is worst with all outputs LOW (41 mA), … | C | Compliance sheet reissued with the revised calculation. Each line to give the worst-case figure and, where a test is quoted, how its conditions differ from the IRD (EDR-012 sec. 4). |   |   |
| 12 | CDS-4417. BOM-001 items 9 to 23 | Two gaps in the paperwork. CDS-4417 gives no full temperature range for D1, D2, DS1, the 2N7002s, the BAV99s, resistors or capacitors, so the EDR-012 temperature rule cannot be checked for them. The BOM gives value and maker but no part number for DS1, the resistors and the capacitors. | C | CDS-4417 reissued with the missing ranges (through J. Henderson) and a BOM with full part numbers for items 9 to 23. |   |   |

**Sheet: Check calcs**

| Reviewer's check calculations |   |   |   |   |
|---|---|---|---|---|
| Worst case to EDR-012 sec. 2. Blue = input, black = formula. Item numbers start with R so they do not clash with the line numbers in 4417-CALC-001. |   |   |   |   |
| Item | Quantity | Value | Unit | Working and source |
| RA. Tooth frequency and signal (IRD 5.1, 5.2) |   |   |   |   |
| RA1 | Wheel diameter, new | 660 | mm | IRD 5.1. The largest wheel turns slowest, so it sets the lowest frequency |
| RA2 | Wheel diameter, condemning limit | 584 | mm | IRD 5.1. The smallest wheel sets the highest frequency |
| RA3 | Teeth per turn | 110 |   | IRD 3 |
| RA4 | Lowest tooth frequency, 3 km/h | 44.2097 | Hz | v / (pi x D) x teeth, new wheel. CALC A5 has 46.9 (average wheel) |
| RA5 | Highest tooth frequency, 90 km/h | 1498.89 | Hz | Same, worn wheel. CALC A6 has 1407. Bench stopped at 1400 |
| RA6 | Smallest signal | 309.468 | mV pk | 7.0 mV/Hz x RA4, largest gap. CALC B9 has 328 |
| RA7 | Largest signal | 44.9667 | V pk | 30 mV/Hz x RA5, smallest gap. CALC C1 has 42.2 |
| RB. +5 V rail and reference limits |   |   |   |   |
| RB1 | U1 reference, min | 1.2 | V | CDS-4417 |
| RB2 | U1 reference, max | 1.3 | V | CDS-4417 |
| RB3 | U1 adjust pin current, max | 100 | uA | CDS-4417. Taken as 0 for the low rail |
| RB4 | Resistor tolerance | 0.01 |   | CDS-4417, ±1 % |
| RB5 | +5 V rail, min | 4.7287 | V | Vref min x (1 + R2 min / R1 max) |
| RB6 | +5 V rail, max | 5.3515 | V | Vref max x (1 + R2 max / R1 min) + Iadj x R2 max |
| RB7 | VREF\_2V5, min | 2.475 | V | VR1 ±1 %, CDS-4417 |
| RB8 | VREF\_2V5, max | 2.525 | V | Same |
| RB9 | Comparator common mode, worst case | OK |   | VREF max 2.525 V must stay below rail min - 2.0 V = 2.73 V. The (-) input is always in range, so a clamped (+) input does no harm |
| RC. Input threshold with the sensor connected (IRD 5.2, 5.3) |   |   |   |   |
| RC1 | Coil resistance, max | 989 | ohm | IRD 5.2. EDR-012 sec. 2: include the source resistance. The 0.35 H coil adds under 100 ohm at 44 Hz, so it is left out |
| RC2 | Comparator offset, max over temperature | 15 | mV | CDS-4417 |
| RC3 | Input bias current, max over temperature | 0.5 | uA | CDS-4417, 500 nA. Taken in whichever direction is worse |
| RC4 | Comparator output LOW, max | 0.4 | V | CDS-4417, at 4 mA. Here it sinks about 1.1 mA |
| RC5 | Source + R101, max | 11089 | ohm | R101 max + coil max |
| RC6 | Rising threshold, highest | 210.215 | mV | Offset + Rs x \[(VREF max + offset - 0) / R102 min + Ib\], output LOW taken as 0. CALC B7 has 159 |
| RC7 | Falling threshold, highest (size) | 229.903 | mV | Offset + Rs x \[(rail max - VREF min + offset) / (R102 + R103) min + Ib\]. This one governs. CALC B8 has 162 |
| RC8 | Smallest signal / highest threshold | 1.3461 |   | RA6 / larger of RC6 and RC7. CALC B10 has 2.03 |
| RC9 | Signal margin, EDR-012 needs 1.25 | OK |   | The input picks up every tooth at 3 km/h, which cures the fault TCLRA is seeing |
| RC10 | Speed at which an axle would drop out | 2.2287 | km/h | 3 km/h x threshold / signal. Worst card, largest gap, new wheel |
| RC11 | Lowest threshold, rising | 114.664 | mV | Offset and bias now helping the noise, R101 min. Noise taken at the card pins, so no coil resistance |
| RC12 | Lowest threshold, falling (size) | 118.73 | mV | Same idea with rail min and VREF max |
| RC13 | Noise: 100 mV peak stays below both | OK |   | IRD 5.3 and EDR-012. The filter gives extra margin above 3 kHz, not counted here |
| RD. Input load, clamps and R101 heating (IRD 5.4, EDR-012) |   |   |   |   |
| RD1 | Lowest input resistance | 9.9 | kohm | R101 min with D101 or D102 fully on. IRD 5.4 needs 5 kohm |
| RD2 | Coil resistance, min | 731 | ohm | IRD 5.2 |
| RD3 | Clamp voltage, two diodes | 1.43 | V | CDS-4417: 2 x 0.715 V at 1 mA |
| RD4 | Coil reactance at highest frequency | 3296.23 | ohm | 2 pi x RA5 x 0.35 H |
| RD5 | Peak current through R101 | 3.9116 | mA | (RA7 - clamp) / impedance. BAV99 is good for 200 mA |
| RD6 | R101 power, 90 km/h, smallest gap, worn wheel | 75.7363 | mW | I pk squared / 2 x R101. A time-step simulation of the input gave 75 mW, or 81 mW without the coil inductance |
| RD7 | R101 power, EDR-012 allows 50 mW | FAILS |   | 0603 is rated 100 mW, derated to 50 %. Not in CALC-001. Comment 6 |
| RE. Output LOW with both receivers (IRD 6.1) |   |   |   |   |
| RE1 | One pull-up, min | 3135 | ohm | IRD 6 |
| RE2 | Logic rail, max | 15.75 | V | IRD 6 |
| RE3 | Opto LED forward voltage, max | 1.3 | V | CDS-4417 |
| RE4 | CTR, GR rank minimum | 1 |   | CDS-4417, 100 % at 5 mA. It falls a little at lower current, not counted here |
| RE5 | Derating for temperature | 0.7 |   | EDR-012 sec. 3 |
| RE6 | Derating for LED aging | 0.7 |   | EDR-012 sec. 3 |
| RE7 | Current the output must sink at 1.5 V | 9.0909 | mA | (RE2 - 1.5) / (3135 / 2). Two pull-ups in parallel. CALC D7 has 4.55 for one |
| RE8 | LED current, min | 4.4815 | mA | (rail min - VF max - Q101 drop) / R104 max. Q101: 7.5 ohm x 4.5 mA = 0.034 V. CALC D3 has 5.07 |
| RE9 | Collector current to count on | 2.1959 | mA | RE8 x CTR x 0.7 x 0.7 |
| RE10 | Available / required | 0.2416 |   | Must be 1 or more. CALC D8 has 1.11 |
| RE11 | Output LOW, both receivers | FAILS |   | Comment 1 |
| RE12 | Pin voltage with that collector current | 12.3079 | V | RE2 - RE9 x (3135 / 2). The output hardly moves |
| RE13 | CTR the opto would need | 413.991 | % | The GR rank runs from 100 to 300 %, so no part in the rank passes the rule at this LED current |
| RE14 | CTR needed with no derating at all | 202.856 | % | A new part at 25 °C. The rank starts at 100 %, so even some new cards would not pull LOW |
| RE15 | Tyler's method with both receivers | 0.5573 |   | CALC D5 / (2 x D7). Below 1 on nominal figures |
| RE16 | Leakage when open | OK |   | CDS-4417: dark current 50 uA max at 85 °C. IRD limit 100 uA. Bench 1.3 uA at +70 °C |

… (74 more rows in the original file)
