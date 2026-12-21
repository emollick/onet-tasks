# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exergy\_balance\_2026-01.xlsx

[Open the file](output/Exergy_balance_2026-01.xlsx) · Excel workbook, 99 KB

**Sheet: Summary**

| Exergy balance, January 2026 |   |   |   |   |
|---|---|---|---|---|
| Digestion and CHP plant, Howland Hook Organics Recovery, Inc.  \|  For Rebecca Dominguez, capital planning  \|  Method EM-07 Rev. 2 |   |   |   |   |
| January's feed could have given at most 5,319 MWh of work. The plant got 1,338 MWh of it (25%): 1,251 as net power and 87 as building heat. Another 31% left the plant unused, and 44% was destroyed inside it, mostly in the engines. |   |   |   |   |
| Maximum work (exergy) is what an ideal machine could get from a stream in surroundings at 55 °F. Fuel and power are nearly all work. Heat at 195 °F is worth about a fifth of its energy as work. |   |   |   |   |
| Where the work went | MWh | Mean kW | % of feed | What it is |
| Maximum work in the feed | 5318.6 | 7148.66 | 1 | Almost entirely the chemical energy of the organic matter |
| Got | 1338.49 | 1799.04 | 0.2517 |   |
| Net power | 1251.2 | 1681.72 | 0.2352 | Generation less the plant's own use. Depackaging hall and offices not deducted |
| Building heat | 87.2856 | 117.319 | 0.0164 | Work value of 464 MWh of heat delivered |
| Left the plant unused | 1649.62 | 2217.23 | 0.3102 |   |
| Digestate | 1222.36 | 1642.96 | 0.2298 | Undigested solids. A theoretical ceiling: the material is wet and dilute |
| Flare gas | 229.076 | 307.898 | 0.0431 | Surplus biogas. 72% burned on the 5 days an engine was down for part or all of the day |
| Dump radiator heat | 114.743 | 154.224 | 0.0216 | 601 MWh of heat. Return temperature on 19 and 20 Jan is a handheld reading |
| Stack gas, both engines | 83.4381 | 112.148 | 0.0157 | 393 MWh of heat above 55 °F |
| Destroyed inside the plant | 2330.5 | 3132.39 | 0.4382 |   |
| Engines (CV-2) | 1976.59 | 2656.7 | 0.3716 | Combustion, cooling to 195 °F water, and unmetered aftercooler and radiation heat |
| Digestion (CV-1) | 315.09 | 423.508 | 0.0592 | Turning organic matter into biogas, heating feed, gas conditioning |
| Hot water loop (CV-5) | 28.3924 | 38.1618 | 0.0053 | Mixing, pipe losses, pumps and fans |
| Boiler (CV-3) | 10.432 | 14.0215 | 0.002 | Ran on 4 days only |
| Flare (CV-4) | 0 | 0 | 0 | Zero: EM-07 §7 counts flare gas as rejected, above. §2 gives it no outlet |
| What stands out |   |   |   |   |
| 1.  The engines destroy more work than every unused stream put together (1,977 against 1,650 MWh). Most of that is lost in combustion and in turning hot gas into 195 °F water. It is not a stream that can be piped to other equipment. |   |   |   |   |
| 2.  The flare is the second-largest unused stream. Most of it burned on days an engine was down, so it reflects January's downtime more than a steady surplus. |   |   |   |   |
| 3.  The radiator and both stacks hold 198 MWh of work between them, 3.7% of the feed. At 55 °F, and with temperatures as they ran in January, that is the ceiling for any heat recovery equipment on those streams. |   |   |   |   |
| ORC module quoted for the dump radiator line (CF-26-0117) |   |   |   |   |
| At the quote's rated point | kW |   |   |   |
| Maximum work available | 195.106 | The rated point needs 1,026 kW of heat. The radiator averaged 808 kW in January, and on 4 days it was below the 450 kW the module needs to run. The quote gives no output away from the rated point, so do not read 74 kW as a January average. |   |   |
| Quoted net output | 74 |   |   |   |
| Net output as % of maximum | 0.3793 |   |   |   |
| Efficiency, outdoor temperature and checks |   |   |   |   |
| Exergy efficiency | % |   |   | Outdoor temperature |
| Whole plant | 0.2517 |   |   | At January's mean outdoor temperature of 28.9 °F instead of 55 °F, the radiator would be worth 139.4 MWh (not 114.7) and the stacks 100.0 MWh (not 83.4). The balance stays at 55 °F. |
| Engine 1, electrical (gross) | 0.3857 |   |   |   |
| Engine 2, electrical (gross) | 0.3798 |   |   |   |
| Digestion (CV-1) | 0.9265 |   |   | Closure checks |
| Engines with heat recovery (CV-2) | 0.4527 |   |   | 4 of 4 pass. Gas meters +0.9% (limit 2%), COD +0.1% (limit 5%), loop heat -1.4% (limit 3%), destruction sum exact. |
| Boiler (CV-3) | 0.1454 |   |   |   |
| Hot water loop (CV-5) | 0.5249 |   |   |   |
| Where these numbers depart from EM-07 |   |   |   |   |
| One departure: the dump radiator return temperature on 19 and 20 January is a handheld reading, because the transmitter had failed. One conflict in the method: flare gas is counted as rejected (§7), not destroyed (§2). Engine electrical efficiency is not defined in EM-07 and is gross generation … |   |   |   |   |

**Sheet: Balance**

| Monthly exergy balance by control volume |   |   |   |   |   |
|---|---|---|---|---|---|
| January 2026, MWh of maximum work, T0 = 55.0 °F. Mean kW over all calendar hours of the month. |   |   |   |   |   |
| CV-1 Digestion | Tag | In, MWh | Out, MWh | Mean kW | Note |
| Feed | FT-101, TT-101, lab | 5318.6 |   | 7148.66 |   |
| Digester heating | FT-430, TT-431/432 | 70.8351 |   | 95.2085 |   |
| Digestion and gas conditioning power | EQ-110 | 120.087 |   | 161.407 |   |
| Conditioned biogas | FT-210+220+230+240 |   | 3972.08 | 5338.81 | Sum of the four user meters. FT-201 is a check only. |
| Digestate (rejected) | FT-180, TT-180, lab |   | 1222.36 | 1642.96 |   |
| Destroyed (remainder) |   |   | 315.09 | 423.508 |   |
| Total |   | 5509.53 | 5509.53 |   |   |
| CV-2 CHP | Tag | In, MWh | Out, MWh | Mean kW | Note |
| Biogas to Engine 1 | FT-210 | 1918.36 |   | 2578.45 |   |
| Biogas to Engine 2 | FT-220 | 1812.43 |   | 2436.06 |   |
| CHP auxiliaries power | EQ-250 | 33.48 |   | 45 |   |
| Engine 1 gross power | EQ-210 |   | 739.975 | 994.59 |   |
| Engine 2 gross power | EQ-220 |   | 688.342 | 925.191 |   |
| CHP hot water | FT-400, TT-401/402 |   | 275.932 | 370.876 |   |
| Stack gas, Engine 1 (rejected) | FT-210, TT-215, AT-215 |   | 42.2178 | 56.7444 | Physical exergy only. Flow derived, not metered. |
| Stack gas, Engine 2 (rejected) | FT-220, TT-225, AT-225 |   | 41.2203 | 55.4036 | Physical exergy only. Flow derived, not metered. |
| Destroyed (remainder) |   |   | 1976.59 | 2656.7 | Includes engine aftercooler and radiation, not metered. |
| Total |   | 3764.27 | 3764.27 |   |   |
| CV-3 Boiler | Tag | In, MWh | Out, MWh | Mean kW | Note |
| Biogas to boiler | FT-230 | 12.2069 |   | 16.4071 |   |
| Boiler hot water | FT-420, TT-421/422 |   | 1.7749 | 2.3856 |   |
| Destroyed (remainder) |   |   | 10.432 | 14.0215 | Includes the boiler stack, not metered. |
| Total |   | 12.2069 | 12.2069 |   |   |
| CV-4 Flare | Tag | In, MWh | Out, MWh | Mean kW | Note |
| Biogas to flare | FT-240 | 229.076 |   | 307.898 |   |
| Flare gas (rejected) | FT-240 |   | 229.076 | 307.898 | EM-07 §2 lists no outlet for CV-4, §7 lists flare gas as rejected. Counted once, as rejected. See Notes 2. |
| Destroyed (remainder) |   |   | 0 | 0 | Zero because the flare gas is counted as rejected, not destroyed. |
| Total |   | 229.076 | 229.076 |   |   |
| CV-5 Hot water loop | Tag | In, MWh | Out, MWh | Mean kW | Note |
| CHP hot water | FT-400, TT-401/402 | 275.932 |   | 370.876 |   |
| Boiler hot water | FT-420, TT-421/422 | 1.7749 |   | 2.3856 |   |
| Pumps and radiator fans power | EQ-450 | 23.549 |   | 31.6519 |   |
| Digester heating | FT-430, TT-431/432 |   | 70.8351 | 95.2085 |   |
| Building heat | FT-440, TT-441/442 |   | 87.2856 | 117.319 |   |
| Dump radiator (rejected) | FT-450, TT-451/452 |   | 114.743 | 154.224 | 19 and 20 Jan use handheld TT-452 readings, not flow-weighted daily means (EM-07 §4 time basis). See Notes 1. |
| Destroyed (remainder) |   |   | 28.3924 | 38.1618 | Includes pipe losses, not metered. Takes up any error in the handheld readings (Notes 1). |
| Total |   | 301.256 | 301.256 |   |   |
| Whole plant (envelope of the five) | Tag | In, MWh | Out, MWh | Mean kW | Note |
| Feed |   | 5318.6 |   | 7148.66 |   |
| Net power | EQ-210+220−110−250−450 |   | 1251.2 | 1681.72 | EQ-900 (depackaging hall and offices) is outside the plant and not deducted. |
| Building heat |   |   | 87.2856 | 117.319 |   |
| Rejected: digestate |   |   | 1222.36 | 1642.96 |   |
| Rejected: flare gas |   |   | 229.076 | 307.898 | EM-07 §2 lists no outlet for CV-4, §7 lists flare gas as rejected. Counted once, as rejected. See Notes 2. |
| Rejected: dump radiator heat |   |   | 114.743 | 154.224 | 19 and 20 Jan use handheld TT-452 readings, not flow-weighted daily means (EM-07 §4 time basis). See Notes 1. |
| Rejected: stack gas, both engines |   |   | 83.4381 | 112.148 |   |
| Destroyed (remainder) |   |   | 2330.5 | 3132.39 | From the envelope. Equals the sum of the five control volumes (Checks, 4). |
| Total |   | 5318.6 | 5318.6 |   |   |
| Exergy efficiency | EM-07 §7 ratio | Numerator, MWh | Denominator, MWh | Efficiency | Note |
| CV-1 Digestion | Biogas ÷ (feed − digestate + heating + EQ-110) | 3972.08 | 4287.17 | 0.9265 |   |
| CV-2 CHP | (Gross power + hot water) ÷ (biogas + EQ-250) | 1704.25 | 3764.27 | 0.4527 |   |
| CV-3 Boiler | Boiler hot water ÷ biogas | 1.7749 | 12.2069 | 0.1454 | Ran on 12, 13, 14 and 22 January only. |
| CV-5 Hot water loop | (Digester + building heat) ÷ (hot water in + EQ-450) | 158.121 | 301.256 | 0.5249 | EM-07 sets no efficiency for CV-4. |
| Whole plant | (Net power + building heat) ÷ feed | 1338.49 | 5318.6 | 0.2517 |   |
| Engine 1, electrical | Gross power ÷ biogas | 739.975 | 1918.36 | 0.3857 | Not defined in EM-07. Gross, because EQ-250 is not split by engine. See Notes 3. |
| Engine 2, electrical | Gross power ÷ biogas | 688.342 | 1812.43 | 0.3798 | Not defined in EM-07. Gross, because EQ-250 is not split by engine. See Notes 3. |

**Sheet: Rejected streams**

| Rejected streams and the ORC quote |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| January 2026. Maximum work at T0 = 55.0 °F. The table re-sorts itself from the block at the foot of the sheet. |   |   |   |   |   |   |
| Rejected stream, largest first | Energy, MWh | Energy, mean kW | Maximum work, MWh | Maximum work, mean kW | Share of feed exergy | Note |
| Digestate | not stated | not stated | 1222.36 | 1642.96 | 0.2298 | Energy not stated: EM-07 §9 excludes digestate. |
| Flare gas | 218.539 | 293.735 | 229.076 | 307.898 | 0.0431 | Energy is LHV. Maximum work exceeds LHV because methane is 831.6 kJ/mol as exergy and 802.3 as LHV. Placement: Notes 2. |
| Dump radiator heat | 600.822 | 807.556 | 114.743 | 154.224 | 0.0216 | Energy is metered heat. 19 and 20 Jan use handheld TT-452 readings, not flow-weighted daily means (EM-07 §4 time basis). See Notes 1. |
| Stack gas, both engines | 392.712 | 527.839 | 83.4381 | 112.148 | 0.0157 | Energy is sensible heat above T0. Physical exergy only. Flow derived from fuel gas and stack O2. |
| Total rejected |   |   | 1649.62 | 2217.23 | 0.3102 |   |
| of which stack gas, Engine 1 | 199.041 | 267.527 | 42.2178 | 56.7444 | 0.0079 |   |
| of which stack gas, Engine 2 | 193.672 | 260.311 | 41.2203 | 55.4036 | 0.0078 |   |
| ORC module on the dump radiator line: quote CF-26-0117, model HP-85, at its rated point |   |   |   |   |   |   |
| Rated point | Value | Unit |   |   |   | Note |
| Flow, loop fluid | 210 | US gpm |   |   |   | Quote |
| Inlet temperature | 194 | °F |   |   |   | Quote |
| Outlet temperature | 158 | °F |   |   |   | Quote |
| Heat taken from the loop | 1026.18 | kW thermal |   |   |   | Loop density and specific heat from EM-07 §5 |
| Maximum work available | 195.106 | kW |   |   |   | Not an EM-07 stream. Same hot water rule, T0 = 55.0 °F, which is also the ambient in the quote. |
| Gross electrical output | 85 | kW |   |   |   | Quote |
| Module pump and condenser fans | 11 | kW |   |   |   | Quote |
| Net electrical output | 74 | kW |   |   |   | Agrees with the 74 kW net stated in the quote. Factory test tolerance ±3%. |
| Net output as % of maximum work | 0.3793 |   |   |   |   |   |
| January against the rated point |   |   |   |   |   |   |
|   | January mean | Rated point | Unit |   |   | Note |
| Dump radiator heat | 807.556 | 1026.18 | kW thermal |   |   | The quote states output at the rated point only, so 74 kW should not be carried across the month. |
| Maximum work in that heat | 154.224 | 195.106 | kW |   |   |   |
| Minimum heat input to run (quote) |   | 450 | kW thermal |   |   |   |
| Days with mean heat below that minimum | 4 |   | days |   |   | Daily means from Daily exergy. 13 January is zero, radiator valved off. |
| Source block for the sorted table |   |   |   |   |   |   |
| Stream | Energy, MWh |   | Maximum work, MWh |   |   | Note |
| Digestate | not stated |   | 1222.36 |   |   | Energy not stated: EM-07 §9 excludes digestate. |
| Flare gas | 218.539 |   | 229.076 |   |   | Energy is LHV. Maximum work exceeds LHV because methane is 831.6 kJ/mol as exergy and 802.3 as LHV. Placement: Notes 2. |
| Dump radiator heat | 600.822 |   | 114.743 |   |   | Energy is metered heat. 19 and 20 Jan use handheld TT-452 readings, not flow-weighted daily means (EM-07 §4 time basis). See Notes 1. |
| Stack gas, both engines | 392.712 |   | 83.4381 |   |   | Energy is sensible heat above T0. Physical exergy only. Flow derived from fuel gas and stack O2. |

**Sheet: Sensitivity**

| Sensitivity to outdoor temperature |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Stack gas and dump radiator repeated day by day with T0 at the month's mean outdoor temperature (EM-07 §9). The balance itself stays at 55.0 °F. |   |   |   |   |   |   |   |   |
| Balance T0 | 55.004 | 285.93 |   |   |   |   |   |   |
| Mean of daily TT-001 | 28.8968 | 271.426 |   |   |   |   |   |   |
| Stream | Energy at 55.0 °F, MWh | Energy at outdoor T0, MWh | Max work at 55.0 °F, MWh | Max work at outdoor T0, MWh | Change, MWh | Change, % | Mean kW at 55.0 °F | Mean kW at outdoor T0 |
| Stack gas, Engine 1 | 199.041 | 216.364 | 42.2178 | 50.6198 | 8.4019 | 0.199 | 56.7444 | 68.0373 |
| Stack gas, Engine 2 | 193.672 | 210.451 | 41.2203 | 49.3865 | 8.1662 | 0.1981 | 55.4036 | 66.3797 |
| Dump radiator heat | 600.822 | 600.822 | 114.743 | 139.399 | 24.6567 | 0.2149 | 154.224 | 187.365 |
| Total | 993.534 | 1027.64 | 198.181 | 239.405 | 41.2248 | 0.208 | 266.372 | 321.782 |
| Stack energy changes because it is measured above T0. Radiator heat is metered and does not. Radiator figures use the two handheld TT-452 readings (Notes 1). |   |   |   |   |   |   |   |   |
| Daily calculation at outdoor T0 |   |   |   |   |   |   |   |   |
| Date | Engine 1 stack, sensible heat | Engine 1 stack, max work | Engine 2 stack, sensible heat | Engine 2 stack, max work | Dump radiator, max work |   |   |   |
| MWh |   |   |   |   |   |   |   |   |
| 2026-01-01 | 6.7337 | 1.5547 | 7.3222 | 1.728 | 5.018 |   |   |   |
| 2026-01-02 | 6.9086 | 1.5951 | 7.4833 | 1.7849 | 4.9219 |   |   |   |
| 2026-01-03 | 7.3368 | 1.7165 | 7.7193 | 1.8256 | 5.1169 |   |   |   |
| 2026-01-04 | 7.0123 | 1.6334 | 7.5288 | 1.792 | 5.4418 |   |   |   |
| 2026-01-05 | 7.0797 | 1.6528 | 7.736 | 1.8296 | 5.8758 |   |   |   |
| 2026-01-06 | 7.3078 | 1.706 | 7.8014 | 1.8568 | 6.3705 |   |   |   |
| 2026-01-07 | 7.3445 | 1.7108 | 7.7902 | 1.8384 | 6.6456 |   |   |   |
| 2026-01-08 | 6.5099 | 1.5198 | 7.7937 | 1.8432 | 6.3373 |   |   |   |
| 2026-01-09 | 7.2592 | 1.6872 | 7.8631 | 1.8596 | 7.2327 |   |   |   |
| 2026-01-10 | 7.2969 | 1.7035 | 7.8047 | 1.8616 | 6.9809 |   |   |   |
| 2026-01-11 | 7.2014 | 1.6775 | 7.585 | 1.7939 | 5.9755 |   |   |   |
| 2026-01-12 | 7.4001 | 1.7238 | 3.0801 | 0.7346 | 2.6122 |   |   |   |
| 2026-01-13 | 7.5229 | 1.7754 | 0 | 0 | 0 |   |   |   |
| 2026-01-14 | 7.3044 | 1.694 | 3.5842 | 0.8458 | 3.2568 |   |   |   |
| 2026-01-15 | 7.3451 | 1.7371 | 7.4898 | 1.7485 | 5.323 |   |   |   |
| 2026-01-16 | 7.2682 | 1.7079 | 7.5187 | 1.7591 | 5.2044 |   |   |   |
| 2026-01-17 | 7.3118 | 1.6995 | 7.6702 | 1.7867 | 5.3956 |   |   |   |
| 2026-01-18 | 7.3475 | 1.7153 | 7.6257 | 1.7685 | 5.8625 |   |   |   |
| 2026-01-19 | 7.3414 | 1.7213 | 7.5796 | 1.7617 | 5.2084 |   |   |   |
| 2026-01-20 | 7.3786 | 1.7376 | 7.7349 | 1.7938 | 4.5155 |   |   |   |
| 2026-01-21 | 7.3422 | 1.7141 | 7.4691 | 1.736 | 4.2875 |   |   |   |
| 2026-01-22 | 5.3118 | 1.2455 | 5.2299 | 1.2209 | 2.6061 |   |   |   |
| 2026-01-23 | 7.4602 | 1.7568 | 7.7023 | 1.7981 | 5.6197 |   |   |   |
| 2026-01-24 | 7.4174 | 1.7429 | 7.499 | 1.7353 | 4.291 |   |   |   |
| 2026-01-25 | 6.4002 | 1.5007 | 6.665 | 1.5594 | 3.3247 |   |   |   |
| 2026-01-26 | 5.2228 | 1.2299 | 5.2759 | 1.2263 | 2.2271 |   |   |   |
| 2026-01-27 | 5.3271 | 1.2436 | 5.5927 | 1.3056 | 1.5234 |   |   |   |
| 2026-01-28 | 6.1113 | 1.4298 | 6.3719 | 1.4843 | 1.9609 |   |   |   |
| 2026-01-29 | 6.8899 | 1.6329 | 7.0146 | 1.6483 | 2.677 |   |   |   |
| 2026-01-30 | 7.2148 | 1.7026 | 7.3898 | 1.7214 | 3.3677 |   |   |   |
| 2026-01-31 | 7.4549 | 1.7518 | 7.5298 | 1.7385 | 4.2192 |   |   |   |

**Sheet: Checks**

| Closure checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EM-07 §8. Month totals unless stated. |   |   |   |   |   |   |   |
| Check | This | Against | Unit | Difference | Tolerance | Result | Note |
| 1  Raw header FT-201 against the four user meters | 23662400 | 23454200 | scf | 0.0089 | 0.02 | PASS | Every day also inside: worst day 1.6%. |
| 2  COD out (methane + digestate) against COD in | 1409.38 | 1407.76 | t COD | 0.0011 | 0.05 | PASS | Holdup change over the month taken as zero (EM-07 §4). |
| 3  Heat to the three loop users against heat from CHP and boiler | 1434.38 | 1454.35 | MWh heat | -0.0137 | 0.03 | PASS | Uses the two handheld TT-452 readings (Notes 1). |
| 4  Sum of CV destruction against destruction from the plant envelope | 2330.5 | 2330.5 | MWh | 0 | Exact | PASS | Difference in MWh, tested to 0.000001 MWh. Holds because flare gas is counted once (Notes 2). |
| Supporting figures |   |   |   |   |   |   |   |
| Daily raw header difference, highest | 0.0159 |   |   |   |   |   |   |
| Daily raw header difference, lowest | 0.0041 |   |   |   |   |   |   |
| Days loaded from the log | 31 |   |   |   |   |   |   |
| Day-and-analyte pairs without exactly one lab result (should be 0) | 0 |   |   |   |   |   |   |
| Days with flow but a missing temperature or O2 (should be 0) | 0 |   |   |   |   |   |   |

**Sheet: Notes**

| Notes: departures from EM-07 and points it leaves open |   |   |   |   |
|---|---|---|---|---|
| Each is also marked beside the number it affects. |   |   |   |   |
| # | Number affected | EM-07 Rev. 2 | What was done | Effect |
| 1 | Dump radiator, 19 and 20 January (monthly radiator total, CV-5, sensitivity, heat check) | §4 works from daily stream values. The log's temperatures are flow-weighted daily means. | DEPARTURE. TT-452 had failed. The handheld return readings in the log, 157 °F and 158 °F, stand for the whole of each day, as instructed. | An error of 2 °F in both readings would move the month's radiator maximum work by 0.4 MWh out of 114.7 MWh. |
| 2 | Flare gas and CV-4 destruction | §2 gives CV-4 no outlet, which would make all flare gas destroyed. §7 lists flare gas as rejected. | Counted once, as rejected. CV-4 destruction is therefore zero. Counting it in both places would break check 4. | Treated as destroyed instead, rejected would be 1,420.5 MWh and destroyed 2,559.6 MWh. Plant efficiency does not change. |
| 3 | Electrical exergy efficiency, Engines 1 and 2 | Not defined in §7. | Gross generation ÷ exergy of the biogas to that engine. CHP auxiliaries (EQ-250) are metered for both engines together, so they are left out. | If EQ-250 were deducted, the two engines together would fall from 38.3% to 37.4%. |
| 4 | Stack gas flow | §6 asks for a combustion balance from fuel gas and dry stack O2. It gives no equation. | Per mol of dry biogas: air = \[y(xCH4+xCO2+xN2) + (1−y)(2xCH4−xO2)\] ÷ (0.2095−y), where y is dry stack O2. Stack gas mass = fuel mass + air mass, so it includes water formed in combustion. | None beyond §6. |
| 5 | Gas constant, molar masses, gallon, °F to K | §5 does not list them. | Standard values, listed apart on Constants. | Below the rounding of the report. |
| 6 | FT-201 check | §8 says "month" for checks 2 and 3 but not for check 1. | Tested on the month and on every day. | Passes both ways. |
| 7 | ORC rated point | Outside the method. | Treated with the §6 hot water rule and §5 loop properties at T0 = 55.0 °F, which is also the quote's ambient. | Rated point only. The quote gives no output at other conditions. |
| 8 | Blank readings in the log | Not covered. | Blank means no flow: Engine 2 and the radiator on 13 January, the boiler on 27 days. Exergy is zero on those days. | None. |

**Sheet: Daily exergy**

| Daily stream exergy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MWh per plant day, T0 = 55.0 °F. Control volumes are closed on the monthly totals in row 39 only (EM-07 §4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Slurry |   |   |   |   |   | Biogas |   |   |   |   | Electric power |   |   |   |
| Date | Feed, chemical | Feed, physical | Feed, total | Digestate, chemical | Digestate, physical | Digestate, total | Biogas to Engine 1 | Biogas to Engine 2 | Biogas to boiler | Biogas to flare | Conditioned biogas, total | Engine 1 gross power | Engine 2 gross power | Digestion and gas conditioning | CHP auxiliaries |
|   | volume × COD × 13.6 | m·cp·\[(T−T0)−T0·ln(T/T0)\] |   | volume × COD × 13.6 | m·cp·\[(T−T0)−T0·ln(T/T0)\] |   | FT-210 | FT-220 | FT-230 | FT-240 | sum of the four | EQ-210 | EQ-220 | EQ-110 | EQ-250 |
|   | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh | MWh |
| 2026-01-01 | 138.021 | 0.0112 | 138.032 | 35.2172 | 0.2475 | 35.4647 | 61.0866 | 62.2337 | 0 | 1.434 | 124.754 | 23.679 | 23.582 | 3.777 | 1.107 |
| 2026-01-02 | 183.026 | 0.0136 | 183.04 | 35.5402 | 0.2551 | 35.7953 | 62.2506 | 63.0941 | 0 | 2.2943 | 127.639 | 23.916 | 24.036 | 3.88 | 1.158 |
| 2026-01-03 | 181.404 | 0.0176 | 181.422 | 38.6057 | 0.2725 | 38.8782 | 63.5665 | 64.9498 | 0 | 1.6364 | 130.153 | 24.574 | 24.614 | 4.041 | 1.142 |
| 2026-01-04 | 162.918 | 0.0129 | 162.931 | 40.0231 | 0.2813 | 40.3044 | 61.9807 | 63.6677 | 0 | 1.1809 | 126.829 | 23.954 | 24.101 | 3.935 | 1.127 |
| 2026-01-05 | 185.325 | 0.0089 | 185.333 | 41.5076 | 0.2913 | 41.7989 | 63.7554 | 65.1839 | 0 | 1.5986 | 130.538 | 24.652 | 24.705 | 3.946 | 1.102 |
| 2026-01-06 | 182.566 | 0.0076 | 182.573 | 40.9721 | 0.2839 | 41.2561 | 64.9288 | 66.0682 | 0 | 3.0271 | 134.024 | 25.226 | 25.137 | 3.954 | 1.098 |
| 2026-01-07 | 187.1 | 0.0043 | 187.104 | 40.497 | 0.2794 | 40.7764 | 65.456 | 66.3063 | 0 | 4.2005 | 135.963 | 25.213 | 25.238 | 3.966 | 1.149 |
| 2026-01-08 | 174.044 | 0.0061 | 174.05 | 40.7914 | 0.2851 | 41.0765 | 57.4462 | 66.1362 | 0 | 10.4417 | 134.024 | 22.122 | 25.195 | 3.866 | 1.049 |
| 2026-01-09 | 185.789 | 0.0078 | 185.797 | 40.6241 | 0.2827 | 40.9069 | 65.3369 | 66.2552 | 0 | 4.4896 | 136.082 | 25.135 | 25.278 | 3.872 | 1.111 |
| 2026-01-10 | 174.836 | 0.0091 | 174.845 | 39.6671 | 0.2749 | 39.942 | 65.7111 | 66.8164 | 0 | 1.4965 | 134.024 | 25.396 | 25.234 | 3.925 | 1.105 |
| 2026-01-11 | 170.193 | 0.0126 | 170.205 | 38.4758 | 0.2666 | 38.7424 | 64.1805 | 65.2689 | 0 | 1.7516 | 131.201 | 24.815 | 24.713 | 3.9 | 1.126 |
| 2026-01-12 | 175.03 | 0.0114 | 175.041 | 38.7294 | 0.2636 | 38.993 | 65.559 | 26.2099 | 1.7599 | 36.9058 | 130.435 | 25.345 | 9.985 | 3.967 | 0.806 |
| 2026-01-13 | 154.445 | 0.0106 | 154.455 | 38.6541 | 0.262 | 38.916 | 65.8837 | 0 | 4.4253 | 54.5898 | 124.899 | 25.294 | 0 | 3.806 | 0.542 |
| 2026-01-14 | 160.687 | 0.0089 | 160.696 | 40.5515 | 0.2748 | 40.8263 | 65.559 | 30.5327 | 1.4181 | 24.5868 | 122.097 | 25.304 | 11.601 | 3.872 | 0.852 |
| 2026-01-15 | 201.385 | 0.0132 | 201.399 | 40.2775 | 0.2707 | 40.5481 | 64.568 | 65.6957 | 0 | 1.4352 | 131.699 | 25.008 | 24.982 | 3.935 | 1.141 |
| 2026-01-16 | 177.194 | 0.0144 | 177.208 | 41.5447 | 0.2828 | 41.8275 | 64.9098 | 65.747 | 0 | 1.9991 | 132.656 | 24.914 | 24.971 | 3.942 | 1.138 |
| 2026-01-17 | 189.068 | 0.0132 | 189.081 | 42.1064 | 0.2829 | 42.3894 | 65.8666 | 66.55 | 0 | 3.5026 | 135.919 | 25.246 | 25.317 | 3.858 | 1.133 |
| 2026-01-18 | 171.506 | 0.0125 | 171.519 | 41.3598 | 0.2803 | 41.6401 | 64.8927 | 66.1058 | 0 | 3.3147 | 134.313 | 25.14 | 25.229 | 3.862 | 1.124 |
| 2026-01-19 | 183.193 | 0.0112 | 183.204 | 42.7195 | 0.291 | 43.0106 | 65.212 | 65.8552 | 0 | 4.4513 | 135.518 | 25.174 | 25.065 | 3.858 | 1.135 |
| 2026-01-20 | 184 | 0.0157 | 184.016 | 42.2606 | 0.2916 | 42.5522 | 65.1443 | 66.9384 | 0 | 3.4527 | 135.535 | 25.169 | 25.329 | 4.048 | 1.133 |
| 2026-01-21 | 189.538 | 0.0306 | 189.569 | 41.5856 | 0.2821 | 41.8677 | 65.1782 | 66.2614 | 0 | 6.3638 | 137.803 | 25.294 | 25.243 | 3.854 | 1.149 |
| 2026-01-22 | 173.81 | 0.0101 | 173.821 | 42.8545 | 0.297 | 43.1515 | 46.8653 | 45.4775 | 4.6036 | 37.9797 | 134.926 | 18.101 | 17.29 | 3.83 | 0.816 |
| 2026-01-23 | 178.757 | 0.0033 | 178.761 | 38.2782 | 0.2653 | 38.5434 | 64.9751 | 66.0413 | 0 | 3.5035 | 134.52 | 25.129 | 25.211 | 3.854 | 1.104 |
| 2026-01-24 | 182.225 | 0.0099 | 182.235 | 33.1821 | 0.2319 | 33.414 | 65.6859 | 66.4814 | 0 | 2.708 | 134.875 | 25.204 | 25.241 | 3.799 | 1.135 |
| 2026-01-25 | 110.981 | 0.0144 | 110.995 | 32.2843 | 0.2199 | 32.5043 | 56.8511 | 57.3757 | 0 | 1.7602 | 115.987 | 21.829 | 21.813 | 3.61 | 1.129 |
| 2026-01-26 | 80.6554 | 0.0069 | 80.6623 | 31.9855 | 0.2312 | 32.2167 | 45.7276 | 46.7301 | 0 | 1.1361 | 93.5938 | 17.544 | 17.641 | 3.535 | 1.162 |
| 2026-01-27 | 148.252 | 0.016 | 148.268 | 32.7615 | 0.2368 | 32.9983 | 47.2146 | 48.217 | 0 | 1.2363 | 96.6679 | 18.131 | 18.226 | 3.735 | 1.128 |
| 2026-01-28 | 188.344 | 0.02 | 188.364 | 35.9894 | 0.2601 | 36.2495 | 54.3653 | 54.7161 | 0 | 1.6874 | 110.769 | 20.886 | 20.776 | 3.794 | 1.134 |
| 2026-01-29 | 189.81 | 0.0183 | 189.828 | 40.4824 | 0.2852 | 40.7676 | 59.7784 | 60.7641 | 0 | 1.3533 | 121.896 | 23.028 | 23.108 | 3.834 | 1.132 |
| 2026-01-30 | 180.886 | 0.0265 | 180.912 | 43.1951 | 0.3095 | 43.5047 | 63.4039 | 64.3562 | 0 | 1.8879 | 129.648 | 24.423 | 24.308 | 4.112 | 1.147 |
| 2026-01-31 | 173.218 | 0.0201 | 173.238 | 41.2062 | 0.2903 | 41.4965 | 65.0245 | 66.3945 | 0 | 1.6707 | 133.09 | 25.13 | 25.173 | 3.92 | 1.166 |
| Month | 5318.21 | 0.3988 | 5318.6 | 1213.93 | 8.4296 | 1222.36 | 1918.36 | 1812.43 | 12.2069 | 229.076 | 3972.08 | 739.975 | 688.342 | 120.087 | 33.48 |
| Shaded: dump radiator on 19 and 20 January uses the handheld TT-452 readings (157 °F and 158 °F), not a flow-weighted daily mean. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Daily working**

| Daily working: properties, masses and temperatures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per plant day. Each lab composite applies to every day in its sampling period (EM-07 §4). Exergy itself is on Daily exergy. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Lab composite for the day |   |   |   |   |   |   |   | Biogas |   |   | Slurry |   |   |   |
| Date | Feed COD | Feed specific gravity | Digestate COD | Digestate specific gravity | CH4 | CO2 | N2 | O2 | Biogas chemical exergy | Biogas LHV | Biogas molar mass | Feed mass | Feed temperature | Digestate mass | Digestate temperature |
|   |   |   |   |   |   |   |   |   | Σx·b + R·298.15·Σx·ln x | x CH4 × LHV |   | FT-101 × SG | TT-101 | FT-180 × SG | TT-180 |
|   | g/L | - | g/L | - | % dry | % dry | % dry | % dry | kJ/mol | kJ/mol | g/mol | kg | K | kg | K |
| 2026-01-01 | 186 | 1.041 | 46.1 | 1.014 | 60.4 | 38.3 | 1.1 | 0.2 | 508.093 | 484.589 | 26.918 | 204478 | 280.594 | 205048 | 311.261 |
| 2026-01-02 | 186 | 1.041 | 46.1 | 1.014 | 60.4 | 38.3 | 1.1 | 0.2 | 508.093 | 484.589 | 26.918 | 271154 | 280.817 | 206929 | 311.539 |
| 2026-01-03 | 186 | 1.041 | 46.1 | 1.014 | 60.4 | 38.3 | 1.1 | 0.2 | 508.093 | 484.589 | 26.918 | 268750 | 280.094 | 224777 | 311.317 |
| 2026-01-04 | 186 | 1.041 | 46.1 | 1.014 | 60.4 | 38.3 | 1.1 | 0.2 | 508.093 | 484.589 | 26.918 | 241363 | 280.65 | 233030 | 311.261 |
| 2026-01-05 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 267884 | 281.761 | 238293 | 311.428 |
| 2026-01-06 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 263897 | 282.039 | 235219 | 311.261 |
| 2026-01-07 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 270451 | 283.039 | 232491 | 311.206 |
| 2026-01-08 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 251578 | 282.372 | 234182 | 311.372 |
| 2026-01-09 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 268556 | 282.039 | 233221 | 311.317 |
| 2026-01-10 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 252723 | 281.594 | 227727 | 311.261 |
| 2026-01-11 | 191 | 1.043 | 46.8 | 1.015 | 60.9 | 37.9 | 1 | 0.2 | 512.185 | 488.601 | 26.7941 | 246011 | 280.761 | 220888 | 311.261 |
| 2026-01-12 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 249330 | 281.039 | 217452 | 311.317 |
| 2026-01-13 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 220006 | 280.928 | 217029 | 311.261 |
| 2026-01-14 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 228898 | 281.428 | 227682 | 311.261 |
| 2026-01-15 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 286874 | 281.039 | 226144 | 311.15 |
| 2026-01-16 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 252412 | 280.483 | 233259 | 311.317 |
| 2026-01-17 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 269327 | 280.872 | 236412 | 311.15 |
| 2026-01-18 | 194 | 1.044 | 47.9 | 1.016 | 61.2 | 37.5 | 1.1 | 0.2 | 514.596 | 491.008 | 26.6942 | 244311 | 280.761 | 232220 | 311.261 |
| 2026-01-19 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 268771 | 281.261 | 243172 | 311.15 |
| 2026-01-20 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 269955 | 280.428 | 240560 | 311.317 |
| 2026-01-21 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 278080 | 278.372 | 236718 | 311.094 |
| 2026-01-22 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 255005 | 281.372 | 243941 | 311.372 |
| 2026-01-23 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 262263 | 283.372 | 217891 | 311.372 |
| 2026-01-24 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 267351 | 281.539 | 188882 | 311.483 |
| 2026-01-25 | 188 | 1.042 | 47.2 | 1.015 | 60.6 | 38.2 | 1 | 0.2 | 509.746 | 486.194 | 26.878 | 162825 | 279.15 | 183772 | 311.15 |
| 2026-01-26 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 121333 | 280.483 | 188274 | 311.483 |
| 2026-01-27 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 223021 | 279.817 | 192842 | 311.483 |
| 2026-01-28 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 283334 | 279.872 | 211842 | 311.483 |
| 2026-01-29 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 285538 | 280.15 | 238288 | 311.15 |
| 2026-01-30 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 272114 | 278.817 | 254256 | 311.372 |
| 2026-01-31 | 183 | 1.04 | 45.6 | 1.014 | 59.8 | 38.8 | 1.1 | 0.3 | 503.187 | 479.775 | 27.0737 | 260579 | 279.594 | 242549 | 311.15 |
| Shaded: TT-452 from handheld readings, 19 and 20 January. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Constants**

| Constants |   |   |   |   |
|---|---|---|---|---|
| Blue = entered value. Every calculation refers to these cells by name. |   |   |   |   |
| Quantity | Value | Unit | Source | Name in formulas |
| Reference environment |   |   |   |   |
| T0, balance | 285.93 | K | EM-07 §3 (55.0 °F) | T0\_K |
| Temperature of mixing term | 298.15 | K | EM-07 §3 | Tmix\_K |
| Chemical exergy and heating value |   |   |   |   |
| Methane, CH4 | 831.6 | kJ/mol | EM-07 §5 | bch\_CH4 |
| Carbon dioxide, CO2 | 19.87 | kJ/mol | EM-07 §5 | bch\_CO2 |
| Nitrogen, N2 | 0.72 | kJ/mol | EM-07 §5 | bch\_N2 |
| Oxygen, O2 | 3.97 | kJ/mol | EM-07 §5 | bch\_O2 |
| Lower heating value of CH4 | 802.3 | kJ/mol | EM-07 §5 | LHV\_CH4 |
| Organic matter in slurry and digestate | 13.6 | kJ per g total COD | EM-07 §5 | bch\_COD |
| COD of methane | 64 | g/mol | EM-07 §5 | COD\_CH4 |
| Flow and heat |   |   |   |   |
| Standard cubic foot | 1.1953 | mol | EM-07 §5 | mol\_scf |
| Specific heat, feed slurry | 3.9 | kJ/kg·K | EM-07 §5 | cp\_feed |
| Specific heat, digestate | 4.1 | kJ/kg·K | EM-07 §5 | cp\_dig |
| Specific heat, hot water loop | 3.9 | kJ/kg·K | EM-07 §5 | cp\_loop |
| Density, hot water loop | 993 | kg/m³ | EM-07 §5 | rho\_loop |
| Specific heat, stack gas | 1.09 | kJ/kg·K | EM-07 §5 | cp\_stack |
| Water density for specific gravity | 1 | kg/L | EM-07 §6 | rho\_ref |
| O2 in dry combustion air | 0.2095 | mol/mol | EM-07 §5 | xO2\_air |
| Molar mass, dry combustion air | 28.96 | g/mol | EM-07 §5 | MM\_air |
| Not given in EM-07, standard values added |   |   |   |   |
| Gas constant | 0.0083 | kJ/mol·K | Standard value | R\_gas |
| Molar mass, CH4 | 16.043 | g/mol | Standard value | MM\_CH4 |
| Molar mass, CO2 | 44.01 | g/mol | Standard value | MM\_CO2 |
| Molar mass, N2 | 28.014 | g/mol | Standard value | MM\_N2 |
| Molar mass, O2 | 31.998 | g/mol | Standard value | MM\_O2 |
| US gallon | 3.7854 | L | Exact conversion, rounded | L\_gal |
| °F to K: offset | 459.67 | °F | (°F + 459.67) ÷ 1.8 | F\_abs |
| Time |   |   |   |   |
| Days in month | 31 | d | Log | n\_days |
| Hours in month | 744 | h | EM-07 §9, all calendar hours | h\_month |

**Sheet: Log**

| Howland Hook Organics Recovery, Inc. \| Digestion and CHP plant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Historian daily export, 1 to 31 January 2026, plant day 00:00 to 24:00. Exported 02 Feb 2026 07:40 by C. Henderson |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals are midnight to midnight. Temperatures are flow-weighted daily means. Blank = no flow. \* = see Remarks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Copied unchanged from plant\_log\_2026-01.xlsx. TT-452 on 19 and 20 January (marked \*) are the handheld readings in Remarks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | TT-001 | FT-101 | TT-101 | FT-180 | TT-180 | FT-201 | FT-210 | FT-220 | FT-230 | FT-240 | HR-210 | EQ-210 | TT-215 | AT-215 | HR-220 |
|   | Outdoor air, daily mean | Feed slurry to digesters, total | Feed slurry temperature | Digestate out, total | Digestate temperature | Raw biogas header, total | Biogas to Engine 1, total | Biogas to Engine 2, total | Biogas to boiler, total | Biogas to flare, total | Engine 1 run hours | Engine 1 gross generation | Engine 1 stack, after exhaust HX | Engine 1 stack O2, dry | Engine 2 run hours |
|   | °F | gal | °F | gal | °F | scf | scf | scf | scf | scf | h | kWh | °F | % vol | h |
| 2026-01-01 | 29.2 | 51890 | 45.4 | 53420 | 100.6 | 742900 | 362100 | 368900 | 0 | 8500 | 24 | 23679 | 349 | 7.8 | 24 |
| 2026-01-02 | 30.6 | 68810 | 45.8 | 53910 | 101.1 | 759700 | 369000 | 374000 | 0 | 13600 | 24 | 23916 | 349 | 7.9 | 24 |
| 2026-01-03 | 30.1 | 68200 | 44.5 | 58560 | 100.7 | 782900 | 376800 | 385000 | 0 | 9700 | 24 | 24574 | 355 | 8.2 | 24 |
| 2026-01-04 | 33.4 | 61250 | 45.5 | 60710 | 100.6 | 762500 | 367400 | 377400 | 0 | 7000 | 24 | 23954 | 353 | 8 | 24 |
| 2026-01-05 | 36.3 | 67850 | 47.5 | 62020 | 100.9 | 771100 | 374900 | 383300 | 0 | 9400 | 24 | 24652 | 354 | 7.7 | 24 |
| 2026-01-06 | 39.3 | 66840 | 48 | 61220 | 100.6 | 792600 | 381800 | 388500 | 0 | 17800 | 24 | 25226 | 354 | 7.9 | 24 |
| 2026-01-07 | 40.9 | 68500 | 49.8 | 60510 | 100.5 | 804900 | 384900 | 389900 | 0 | 24700 | 24 | 25213 | 353 | 7.9 | 24 |
| 2026-01-08 | 43.7 | 63720 | 48.6 | 60950 | 100.8 | 793600 | 337800 | 388900 | 0 | 61400 | 21 | 22122 | 354 | 8 | 24 |
| 2026-01-09 | 46.7 | 68020 | 48 | 60700 | 100.7 | 804300 | 384200 | 389600 | 0 | 26400 | 24 | 25135 | 352 | 7.8 | 24 |
| 2026-01-10 | 42.9 | 64010 | 47.2 | 59270 | 100.6 | 800200 | 386400 | 392900 | 0 | 8800 | 24 | 25396 | 354 | 7.7 | 24 |
| 2026-01-11 | 36.2 | 62310 | 45.7 | 57490 | 100.6 | 775100 | 377400 | 383800 | 0 | 10300 | 24 | 24815 | 353 | 7.9 | 24 |
| 2026-01-12 | 31.9 | 63090 | 46.2 | 56540 | 100.7 | 772400 | 383700 | 153400 | 10300 | 216000 | 24 | 25345 | 353 | 8 | 9.5 |
| 2026-01-13 | 29.9 | 55670 | 46 | 56430 | 100.6 | 734300 | 385600 | 0 | 25900 | 319500 | 24 | 25294 | 359 | 7.9 | 0 |
| 2026-01-14 | 33.7 | 57920 | 46.9 | 59200 | 100.6 | 722700 | 383700 | 178700 | 8300 | 143900 | 24 | 25304 | 351 | 7.9 | 11 |
| 2026-01-15 | 30.7 | 72590 | 46.2 | 58800 | 100.4 | 776800 | 377900 | 384500 | 0 | 8400 | 24 | 25008 | 360 | 7.8 | 24 |
| 2026-01-16 | 27.6 | 63870 | 45.2 | 60650 | 100.7 | 782300 | 379900 | 384800 | 0 | 11700 | 24 | 24914 | 357 | 7.7 | 24 |
| 2026-01-17 | 29.6 | 68150 | 45.9 | 61470 | 100.4 | 803500 | 385500 | 389500 | 0 | 20500 | 24 | 25246 | 352 | 7.8 | 24 |
| 2026-01-18 | 33.2 | 61820 | 45.7 | 60380 | 100.6 | 791600 | 379800 | 386900 | 0 | 19400 | 24 | 25140 | 354 | 8 | 24 |
| 2026-01-19 | 28.8 | 68140 | 46.6 | 63290 | 100.4 | 809700 | 385300 | 389100 | 0 | 26300 | 24 | 25174 | 356 | 7.8 | 24 |
| 2026-01-20 | 22.3 | 68440 | 45.1 | 62610 | 100.7 | 809100 | 384900 | 395500 | 0 | 20400 | 24 | 25169 | 358 | 7.8 | 24 |
| 2026-01-21 | 20.9 | 70500 | 41.4 | 61610 | 100.3 | 823400 | 385100 | 391500 | 0 | 37600 | 24 | 25294 | 354 | 7.9 | 24 |
| 2026-01-22 | 27 | 64650 | 46.8 | 63490 | 100.8 | 809200 | 276900 | 268700 | 27200 | 224400 | 17.2 | 18101 | 356 | 7.9 | 16.4 |
| 2026-01-23 | 29.8 | 66490 | 50.4 | 56710 | 100.8 | 803200 | 383900 | 390200 | 0 | 20700 | 24 | 25129 | 358 | 8 | 24 |
| 2026-01-24 | 18.7 | 67780 | 47.1 | 49160 | 101 | 800200 | 388100 | 392800 | 0 | 16000 | 24 | 25204 | 357 | 7.8 | 24 |
| 2026-01-25 | 16.7 | 41280 | 42.8 | 47830 | 100.4 | 691000 | 335900 | 339000 | 0 | 10400 | 24 | 21829 | 356 | 7.8 | 24 |
| 2026-01-26 | 21.1 | 30820 | 45.2 | 49050 | 101 | 563000 | 273700 | 279700 | 0 | 6800 | 24 | 17544 | 358 | 7.9 | 24 |
| 2026-01-27 | 20.2 | 56650 | 44 | 50240 | 101 | 581800 | 282600 | 288600 | 0 | 7400 | 24 | 18131 | 354 | 7.9 | 24 |
| 2026-01-28 | 16.8 | 71970 | 44.1 | 55190 | 101 | 668900 | 325400 | 327500 | 0 | 10100 | 24 | 20886 | 355 | 7.8 | 24 |
| 2026-01-29 | 13.8 | 72530 | 44.6 | 62080 | 100.4 | 734300 | 357800 | 363700 | 0 | 8100 | 24 | 23028 | 361 | 7.9 | 24 |
| 2026-01-30 | 15 | 69120 | 42.2 | 66240 | 100.8 | 788300 | 379500 | 385200 | 0 | 11300 | 24 | 24423 | 359 | 7.8 | 24 |
| 2026-01-31 | 18.8 | 66190 | 43.6 | 63190 | 100.4 | 806900 | 389200 | 397400 | 0 | 10000 | 24 | 25130 | 357 | 8 | 24 |

… (more columns in the original file)

**Sheet: Lab**

| sample\_id | period\_from | period\_to | stream | analyte | result | unit | method | qualifier |
|---|---|---|---|---|---|---|---|---|
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | COD, total | 186 | g/L | SM 5220 D |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Total solids | 12.8 | % w/w | SM 2540 G |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Volatile solids | 11.6 | % w/w | SM 2540 G |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Specific gravity | 1.041 | - | SM 2710 F |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | pH | 4.6 | s.u. | SM 4500-H |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | COD, total | 46.1 | g/L | SM 5220 D |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Total solids | 4.9 | % w/w | SM 2540 G |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile solids | 3.2 | % w/w | SM 2540 G |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Specific gravity | 1.014 | - | SM 2710 F |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Ammonia as N | 3910 | mg/L | SM 4500-NH3 |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile fatty acids | 1120 | mg/L as HAc | SM 5560 C |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Methane | 60.4 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Carbon dioxide | 38.3 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Hydrogen sulfide | 25 | ppmv | ASTM D5504 |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | COD, total | 191 | g/L | SM 5220 D |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Total solids | 13.1 | % w/w | SM 2540 G |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Volatile solids | 11.9 | % w/w | SM 2540 G |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Specific gravity | 1.043 | - | SM 2710 F |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | pH | 4.4 | s.u. | SM 4500-H |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | COD, total | 46.8 | g/L | SM 5220 D |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Total solids | 5 | % w/w | SM 2540 G |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile solids | 3.3 | % w/w | SM 2540 G |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Specific gravity | 1.015 | - | SM 2710 F |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Ammonia as N | 3980 | mg/L | SM 4500-NH3 |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile fatty acids | 1060 | mg/L as HAc | SM 5560 C |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Methane | 60.9 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Carbon dioxide | 37.9 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Nitrogen | 1 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Hydrogen sulfide | 31 | ppmv | ASTM D5504 |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | COD, total | 194 | g/L | SM 5220 D |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Total solids | 13.3 | % w/w | SM 2540 G |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Volatile solids | 12 | % w/w | SM 2540 G |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Specific gravity | 1.044 | - | SM 2710 F |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | pH | 4.5 | s.u. | SM 4500-H |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | COD, total | 47.9 | g/L | SM 5220 D |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Total solids | 5.1 | % w/w | SM 2540 G |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile solids | 3.4 | % w/w | SM 2540 G |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Specific gravity | 1.016 | - | SM 2710 F |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | pH | 7.7 | s.u. | SM 4500-H |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Ammonia as N | 4050 | mg/L | SM 4500-NH3 |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile fatty acids | 1240 | mg/L as HAc | SM 5560 C |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Methane | 61.2 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Carbon dioxide | 37.5 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Hydrogen sulfide | 40 | ppmv | ASTM D5504 |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | COD, total | 188 | g/L | SM 5220 D |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Total solids | 12.9 | % w/w | SM 2540 G |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Volatile solids | 11.7 | % w/w | SM 2540 G |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Specific gravity | 1.042 | - | SM 2710 F |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | pH | 4.4 | s.u. | SM 4500-H |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | COD, total | 47.2 | g/L | SM 5220 D |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | Total solids | 5 | % w/w | SM 2540 G |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | Volatile solids | 3.3 | % w/w | SM 2540 G |   |

… (26 more rows in the original file)

**Sheet: Remarks**

| Date | Shift | Remark | Initials |
|---|---|---|---|
| 2026-01-01 | Day | Holiday, reduced receiving. Feed from equalization tank only until 14:00. | CH |
| 2026-01-08 | Day | Engine 1 oil and filter change, 3 h down. | CH |
| 2026-01-12 | Day | Engine 2 tripped 09:30, cylinder 6 misfire. Left down. Boiler started on biogas 10:15. | AG |
| 2026-01-13 | Day | Engine 2 down all day, waiting on valve seat kit. Boiler on. Dump radiator valved off. Excess gas to flare. | CH |
| 2026-01-14 | Day | Engine 2 back on line 13:00. Boiler off 15:30. | CH |
| 2026-01-15 | Day | Engine 2 exhaust HX tubes were brushed during the outage. Stack running cooler. | CH |
| 2026-01-19 | Night | TT-452 transmitter failed. Handheld at the return flange 157 °F for the day, entered by hand. | AG |
| 2026-01-20 | Day | TT-452 still out, handheld 158 °F entered by hand. New transmitter fitted 16:00. | AG |
| 2026-01-22 | Day | Utility feeder relay operated 06:50, both engines off. E1 back 13:40, E2 back 14:25. Boiler on biogas in between. | CH |
| 2026-01-25 | Day | Snow. Receiving closed at noon. | CH |
| 2026-01-26 | Day | Snow. No inbound loads, feed cut to stretch the equalization tank. Engines derated to hold gas holder level. | AG |
| 2026-01-28 | Day | Receiving back to normal, catching up on feed. | CH |

## Exergy\_flow\_diagram\_2026-01.pdf

[Open the file](output/Exergy_flow_diagram_2026-01.pdf) · PDF, 47 KB

```
Exergy flow (Grassmann) diagram, January 2026
Howland Hook Organics Recovery, Inc.  Digestion and CHP plant, PFD-100 Rev. C.  MWh of maximum work for the month, T0 = 55.0 °F, method EM-07 Rev. 2
CV-1  DIGESTION
FEED
5,318.6
maximum work in
Conditioned biogas
3,972.1
to engines 3,730.8
CV-4 FLARE
REJECTED  Flare gas
229.1
Destroyed 0.0
REJECTED  Digestate
1,222.4
DESTROYED in digestion
315.1
CV-2  CHP ENGINES
Gross power
1,428.3
GOT  Net power
1,251.2
Power to digestion
120.1
CHP auxiliaries
33.5
Power used by the plant 177.1
REJECTED  Stack gas
83.4
DESTROYED
in engines 1,976.6
CHP hot water
275.9
CV-5  HOT WATER LOOP
Pumps and fans
23.5
CV-3 BOILER
Biogas to boiler 12.2
DESTROYED
in boiler 10.4
Boiler hot water 1.8 *
Digester heating 70.8
GOT  Building heat
87.3
REJECTED  Dump radiator
114.7 **
DESTROYED in loop
28.4
Band width to scale
= 500 MWh
Slurry
Biogas
Hot water
Power
Stack gas
Destroyed
* Drawn at the 0.5 pt minimum so that it shows. To scale it would be 0.09 pt.
** 19 and 20 January use handheld return temperatures, not daily means. Departure from EM-07 §4.
Flare gas is counted once, as rejected (EM-07 §7), so nothing is destroyed in CV-4.
Destroyed in CV-2 includes engine aftercooler and radiation losses, which are not metered.
Values from Exergy_balance_2026-01.xlsx, sheet Balance.
Feed
5,318.6
100.0%
Got
1,338.5
25.2%
Rejected
1,649.6
31.0%
Destroyed
2,330.5
43.8%
```
