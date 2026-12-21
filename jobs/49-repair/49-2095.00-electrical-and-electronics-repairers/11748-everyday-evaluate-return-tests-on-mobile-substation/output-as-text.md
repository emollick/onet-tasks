# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-07\_Return\_Test\_Calculations\_2026-08.xlsx

[Open the file](output/MS-07_Return_Test_Calculations_2026-08.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| MS-07 return test evaluation - results summary |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 26-118. Every value here is a live link to the test sheets. Blue = reading or limit typed in from a source document; black = formula. |   |   |   |   |   |   |   |
|   | Component | Category |   | Basis |   |   |   |
|   | Transformer T1 | 3 |   | DETC contact needs tank entry; active gassing from a source not yet repaired |   |   |   |
|   | Breaker 52-1 | 2 |   | First trip slow; corrected from outside by mechanism service |   |   |   |
|   | Relay 50/51-1 | 1 |   | All tests in limits; settings to be loaded for the next site |   |   |   |
|   | MS-07, highest of the three | 3 |   | Hold. Not sent out, on any DETC position or at reduced load, until repaired and retested |   |   |   |
| Group | Test | Worst case | Return value | Limit | Last outgoing | Result | Note |
| T1 | Turns ratio | Largest deviation, all phases, all positions | 0.0013 | 0.5% | 0.0011 | PASS |   |
| T1 | HV winding resistance, DETC 2, as received | H2-H1 against factory | 0.101 | 2% | 0.0005 | FAIL | 1.6888 ohm at 85 C against 1.5339 |
| T1 | HV winding resistance, DETC 2, as received | H1-H3 and H3-H2 against factory | 0.0251 | 2% | 0.0011 | FAIL | Same fault seen through the delta; windings A and C are sound |
| T1 | HV winding resistance, DETC 2, after working switch | H2-H1 against factory | 0.0617 | 2% | 0.0005 | FAIL | Improved, not cured |
| T1 | HV winding resistance, DETC 1, 3, 4, 5 | Largest deviation, both sets | 0.0011 | 2% | 0.0011 | PASS |   |
| T1 | LV winding resistance | Largest deviation | 0.0015 | 2% | 0.0014 | PASS |   |
| T1 | Excitation current | Largest change; phase pattern kept | 0.0111 | 10% | (reference) | PASS |   |
| T1 | Short-circuit impedance | Largest against factory | 0.0039 | 3% | 0.0052 | PASS |   |
| T1 | Short-circuit impedance | Largest change from outgoing | 0.004 | 2% | (reference) | PASS |   |
| T1 | Insulation power factor CH | % at 20 C | 0.2737 | 0.50% and 1.5 x outgoing | 0.2623 | PASS |   |
| T1 | Insulation power factor CHL | % at 20 C | 0.2457 | 0.50% and 1.5 x outgoing | 0.2378 | PASS |   |
| T1 | Insulation power factor CL | % at 20 C | 0.3434 | 0.50% and 1.5 x outgoing | 0.3309 | PASS |   |
| T1 | Insulation capacitance | Largest change | 0.0013 | 2% | (reference) | PASS |   |
| T1 | Bushing C1 power factor | Highest multiple of nameplate | 1.1154 | 1.5 x | 1.0769 | PASS |   |
| T1 | Bushing C1 capacitance | Largest deviation from nameplate | 0.0059 | 5% | 0.0029 | PASS |   |
| T1 | Bushing C2 power factor | H3, % | 0.44 | 1.0% | 0.37 | PASS | Moved up on all three, most on H3 |
| T1 | LV bushing hot collar | X3, W | 0.019 | 0.10 W | 0.011 | PASS | X3 up 73%; all four up |
| T1 | Insulation resistance HV | 1 min at 20 C, Mohm | 17800 | 5,000 min | 19528.7 | PASS |   |
| T1 | Insulation resistance LV | 1 min at 20 C, Mohm | 11400 | 2,000 min | 12667.3 | PASS |   |
| T1 | 10 min to 1 min ratio | Lowest of three | 1.5965 | 1.3 min | 1.6339 | PASS |   |
| T1 | Core to ground | Mohm, uncorrected | 960 | 100 min | 1480 | PASS | Fall is the effect of warmer oil |
| T1 | Oil quality | Water 11 ppm, 54 kV, IFT 37, acid 0.02 | 4 of 4 pass | TS-04 Table 2 | not in file | PASS |   |
| T1 | Dissolved gas, ethylene | ppm | 287 | High above 100 | 6 | FAIL | Duval T3, thermal over 700 C |
| T1 | Dissolved gas, methane | ppm | 173 | High above 150 | 8 | FAIL |   |
| T1 | Dissolved gas, acetylene | ppm | 1 | Normal to 1 | ND | PASS | Rules out arcing |
| T1 | Gas growth, ethylene | ppm per 30 energized days, 04/15 to 07/30 | 25.7547 | 10 | no data | FAIL | 41.2 in the period before |
| 52-1 | Opening, first trip | Last pole, ms | 69.2 | 25 to 38 | 34.1 | FAIL | 14 days idle |
| 52-1 | Opening, second trip | Last pole, ms | 44.8 | 25 to 38 | 33.5 | FAIL |   |
| 52-1 | Opening, third and fourth trips | Last pole, ms | 36.7 | 25 to 38 | 33.5 | PASS | Passes only after exercise |
| 52-1 | Trip latch release | First trip, ms | 32.1 | 12 max | 8.9 | FAIL | Second trip 15.8, also over |
| 52-1 | Closing | Last pole, ms | 54.1 | 45 to 65 | 52.4 | PASS |   |
| 52-1 | Pole spread | ms | 0.9 | 3 max | 0.6 | PASS |   |
| 52-1 | Minimum trip voltage | Vdc, after exercise | 66 | 70 max | 52 | PASS | Up 14 V; 4 V of margin left |
| 52-1 | Minimum close voltage | Vdc | 84 | 100 max | 82 | PASS |   |
| 52-1 | Contact resistance | Pole C, microhm | 42 | 60 max | 39 | PASS |   |
| 52-1 | Contact erosion | Pole C, mm | 0.4 | 3.0 max | 0.3 | PASS |   |
| 52-1 | Vacuum integrity | 27 kV 1 min, all poles | 3 of 3 pass | Pass | Pass | PASS |   |
| 52-1 | Spring charge | s | 7.4 | 10 max | not recorded | PASS |   |
| 50/51-1 | Pickup | Largest deviation, all elements | 0.0092 | 3% | 0.01 | PASS |   |
| 50/51-1 | Timing | Largest deviation from curve as found | 0.0155 | 5% | 0.0147 | PASS | 51G judged at time dial 2.00 |
| 50/51-1 | Metering | Largest deviation | 0.0025 | 2% | not recorded | PASS |   |
| 50/51-1 | Settings | Differences from fleet default | 1 | List | 0 | Listed | 51G time dial 2.00, default 3.00. Reload before the unit leaves. |

**Sheet: Limits**

| Limits and correction tables |   |   |   |
|---|---|---|---|
| From TS-04 revision 6 and equipment data sheet ED-07 revision 5. |   |   |   |
| TS-04 Table 2 and section 2 |   |   |   |
| Item | Limit | Unit | Source |
| Turns ratio, deviation from nameplate | 0.005 |   | Table 2 |
| Winding resistance, deviation from factory at 85 C | 0.02 |   | Table 2 |
| Excitation current, change from last outgoing | 0.1 |   | Table 2 |
| Impedance, deviation from factory | 0.03 |   | Table 2 |
| Impedance, change from last outgoing | 0.02 |   | Table 2 |
| Insulation power factor at 20 C, maximum | 0.5 | % | Table 2 |
| Insulation power factor, multiple of last outgoing | 1.5 | x | Table 2 |
| Insulation capacitance, change from last outgoing | 0.02 |   | Table 2 |
| Bushing C1 power factor, multiple of nameplate | 1.5 | x | Table 2 |
| Bushing C1 capacitance, deviation from nameplate | 0.05 |   | Table 2 |
| Bushing C2 power factor, maximum | 1 | % | Table 2 |
| LV hot collar, maximum | 0.1 | W | Table 2 |
| HV insulation resistance at 20 C, minimum | 5000 | Mohm | Table 2 |
| LV insulation resistance at 20 C, minimum | 2000 | Mohm | Table 2 |
| 10 min to 1 min ratio, minimum | 1.3 | x | Table 2 |
| Core to ground, minimum (not corrected) | 100 | Mohm | Table 2 |
| Water, maximum | 20 | ppm | Table 2 |
| D1816 2 mm, minimum | 40 | kV | Table 2 |
| Interfacial tension, minimum | 30 | dynes/cm | Table 2 |
| Acid number, maximum | 0.1 | mg KOH/g | Table 2 |
| Hydrocarbon gas growth, active above | 10 | ppm/30 d | Section 3, below Table 4 |
| Relay pickup, deviation from setting | 0.03 |   | Table 3 |
| Relay time, deviation from curve | 0.05 |   | Table 3 |
| Relay metering | 0.02 |   | Table 3 |
| Breaker opening time, minimum | 25 | ms | ED-07 section 2 |
| Breaker opening time, maximum | 38 | ms | ED-07 section 2. Any operation, coil energized to last pole parted |
| Breaker closing time, minimum | 45 | ms | ED-07 section 2 |
| Breaker closing time, maximum | 65 | ms | ED-07 section 2 |
| Pole spread, maximum | 3 | ms | ED-07 section 2 |
| Trip latch release, maximum | 12 | ms | ED-07 section 2 |
| Arcing time after parting, maximum | 9 | ms | ED-07 section 2 |
| Rated interrupting time | 50 | ms | ED-07 section 2 (3 cycles) |
| Minimum trip voltage, maximum | 70 | Vdc | ED-07 section 2 |
| Minimum close voltage, maximum | 100 | Vdc | ED-07 section 2 |
| Contact resistance per pole, maximum | 60 | microhm | ED-07 section 2 |
| Contact erosion, maximum | 3 | mm | ED-07 section 2 |
| Spring charge time, maximum | 10 | s | ED-07 section 2 |
| Copper constant | 234.5 | C | Section 2 |
| Winding resistance reference temperature | 85 | C | Section 2 |
| TS-04 Table 1 - power factor correction to 20 C |   |   |   |
| Oil temperature (C) | Factor |   |   |
| 16 | 1.07 |   |   |
| 18 | 1.04 |   |   |
| 20 | 1 |   |   |
| 22 | 0.97 |   |   |
| 24 | 0.94 |   |   |
| 26 | 0.91 |   |   |
| 28 | 0.88 |   |   |
| 30 | 0.85 |   |   |
| 32 | 0.82 |   |   |
| 34 | 0.79 |   |   |
| 36 | 0.76 |   |   |
| 38 | 0.73 |   |   |
| 40 | 0.7 |   |   |
| TS-04 Table 4 - dissolved gas, ppm |   |   |   |
| Gas | Normal, up to | Caution, up to |   |

… (7 more rows in the original file)

**Sheet: Winding R**

| T1 winding resistance |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Return sheet "Winding Res", outgoing report section 2, factory values ED-07. R85 = Rm x (234.5 + 85) / (234.5 + Tm). Copper. |   |   |   |   |   |   |   |   |   |   |   |
| Factory values at 85 C, ohm |   |   |   |   |   |   |   |   |   |   |   |
| DETC position | HV volts | H1-H3 | H2-H1 | H3-H2 |   |   |   |   |   |   |   |
| 1 | 69300 | 1.5695 | 1.5684 | 1.5692 |   |   |   |   |   |   |   |
| 2 | 67650 | 1.535 | 1.5339 | 1.5347 |   |   |   |   |   |   |   |
| 3 | 66000 | 1.5004 | 1.4994 | 1.5001 |   |   |   |   |   |   |   |
| 4 | 64350 | 1.4659 | 1.4649 | 1.4656 |   |   |   |   |   |   |   |
| 5 | 62700 | 1.4314 | 1.4304 | 1.4311 |   |   |   |   |   |   |   |
| Set 1 - 08/11/2026, as received (DETC 2 read first, before the switch was moved) |   |   |   |   |   |   |   |   |   |   |   |
| Average oil temp (C) | 30 |   |   |   |   |   |   |   |   |   |   |
| Factor to 85 C | 1.2079 |   |   |   |   |   |   |   |   |   |   |
| DETC position | H1-H3 measured (ohm) | H2-H1 measured (ohm) | H3-H2 measured (ohm) | H1-H3 at 85 C (ohm) | H2-H1 at 85 C (ohm) | H3-H2 at 85 C (ohm) | H1-H3 vs factory | H2-H1 vs factory | H3-H2 vs factory | Worst | Result |
| 1 | 1.2992 | 1.2981 | 1.2986 | 1.5694 | 1.568 | 1.5686 | -0.0001 | -0.0002 | -0.0004 | -0.0004 | PASS |
| 2 | 1.3026 | 1.3981 | 1.3011 | 1.5735 | 1.6888 | 1.5717 | 0.0251 | 0.101 | 0.0241 | 0.101 | FAIL |
| 3 | 1.2408 | 1.2404 | 1.2405 | 1.4988 | 1.4983 | 1.4984 | -0.0011 | -0.0007 | -0.0011 | -0.0011 | PASS |
| 4 | 1.2135 | 1.2137 | 1.2146 | 1.4658 | 1.4661 | 1.4672 | -0 | 0.0008 | 0.0011 | 0.0011 | PASS |
| 5 | 1.1859 | 1.183 | 1.186 | 1.4325 | 1.429 | 1.4326 | 0.0008 | -0.001 | 0.0011 | 0.0011 | PASS |
| Set 2 - 08/12/2026, after the DETC was worked 1 to 5 and back ten times |   |   |   |   |   |   |   |   |   |   |   |
| Average oil temp (C) | 26 |   |   |   |   |   |   |   |   |   |   |
| Factor to 85 C | 1.2265 |   |   |   |   |   |   |   |   |   |   |
| DETC position | H1-H3 measured (ohm) | H2-H1 measured (ohm) | H3-H2 measured (ohm) | H1-H3 at 85 C (ohm) | H2-H1 at 85 C (ohm) | H3-H2 at 85 C (ohm) | H1-H3 vs factory | H2-H1 vs factory | H3-H2 vs factory | Worst | Result |
| 2 | 1.2702 | 1.3278 | 1.2693 | 1.5579 | 1.6285 | 1.5568 | 0.0149 | 0.0617 | 0.0144 | 0.0617 | FAIL |
| 3 | 1.2228 | 1.2215 | 1.2234 | 1.4997 | 1.4982 | 1.5005 | -0.0004 | -0.0008 | 0.0003 | -0.0008 | PASS |
| Last outgoing - 08/2025 (after the DETC was worked five times) |   |   |   |   |   |   |   |   |   |   |   |
| Average oil temp (C) | 24 |   |   |   |   |   |   |   |   |   |   |
| Factor to 85 C | 1.236 |   |   |   |   |   |   |   |   |   |   |
| DETC position | H1-H3 measured (ohm) | H2-H1 measured (ohm) | H3-H2 measured (ohm) | H1-H3 at 85 C (ohm) | H2-H1 at 85 C (ohm) | H3-H2 at 85 C (ohm) | H1-H3 vs factory | H2-H1 vs factory | H3-H2 vs factory | Worst | Result |
| 1 | 1.2699 | 1.2698 | 1.2686 | 1.5696 | 1.5694 | 1.568 | 0 | 0.0007 | -0.0008 | -0.0008 | PASS |
| 2 | 1.241 | 1.2417 | 1.2431 | 1.5338 | 1.5347 | 1.5364 | -0.0008 | 0.0005 | 0.0011 | 0.0011 | PASS |
| 3 | 1.2153 | 1.2135 | 1.215 | 1.5021 | 1.4999 | 1.5017 | 0.0011 | 0.0003 | 0.0011 | 0.0011 | PASS |
| 4 | 1.1856 | 1.1864 | 1.1861 | 1.4654 | 1.4664 | 1.466 | -0.0004 | 0.001 | 0.0003 | 0.001 | PASS |
| 5 | 1.1583 | 1.1565 | 1.1572 | 1.4316 | 1.4294 | 1.4303 | 0.0002 | -0.0007 | -0.0006 | -0.0007 | PASS |
| LV windings, mohm |   |   |   |   |   |   |   |   |   |   |   |
| Set | Factor to 85 C | X1-X0 measured | X2-X0 measured | X3-X0 measured | X1-X0 at 85 C | X2-X0 at 85 C | X3-X0 at 85 C | X1-X0 vs factory | X2-X0 vs factory | X3-X0 vs factory | Result |
| Factory at 85 C |   |   |   |   | 20.91 | 20.86 | 20.95 |   |   |   |   |
| Return, 30 C | 1.2079 | 17.287 | 17.254 | 17.369 | 20.8817 | 20.8418 | 20.9807 | -0.0014 | -0.0009 | 0.0015 | PASS |
| Outgoing, 24 C | 1.236 | 16.894 | 16.892 | 16.953 | 20.8806 | 20.8781 | 20.9535 | -0.0014 | 0.0009 | 0.0002 | PASS |
| Delta solution at DETC 2 - which phase winding holds the extra resistance? |   |   |   |   |   |   |   |   |   |   |   |
| A terminal pair on a delta reads its own winding in parallel with the other two in series. Solving for the separate windings shows whether one fault or three is present. |   |   |   |   |   |   |   |   |   |   |   |
| Case at 85 C | Terminal H1 | Terminal H2 | Terminal H3 | Winding A (H1-H3) | Winding B (H2-H1) | Winding C (H3-H2) | A vs factory | B vs factory | C vs factory | Extra in B at 85 C (ohm) | Extra in B at test temp (ohm) |
| Factory | 0.7671 | 0.7668 | 0.7679 | 2.3032 | 2.2999 | 2.3023 |   |   |   |   |   |
| Set 1, as received | 0.8453 | 0.8435 | 0.7281 | 2.3032 | 2.6681 | 2.2982 | -0 | 0.1601 | -0.0018 | 0.3682 | 0.3048 |
| Set 2, after working | 0.8148 | 0.8137 | 0.7431 | 2.302 | 2.5208 | 2.2988 | -0.0005 | 0.0961 | -0.0015 | 0.2209 | 0.1801 |
| Last outgoing | 0.7661 | 0.7687 | 0.7678 | 2.299 | 2.3016 | 2.3068 | -0.0018 | 0.0008 | 0.002 | 0.0017 | 0.0014 |
| Windings A and C come back to factory value. All of the excess is in winding B, in the DETC 2 path. The +2.5% on H1-H3 and +2.4% on H3-H2 are the same fault seen through the delta. |   |   |   |   |   |   |   |   |   |   |   |
| Heat at the contact (estimate from the dc reading; contact resistance under load will vary) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Expected load, San Pedro | Highest month, Mar 2026 | Unit |   |   |   |   |   |   |   |   |
| Load | 19 | 21 | MVA |   |   |   |   |   |   |   |   |
| HV supply | 67.6 | 67.6 | kV |   |   |   |   |   |   |   |   |
| HV line current | 162.273 | 179.354 | A |   |   |   |   |   |   |   |   |
| Current in each delta winding | 93.6884 | 103.55 | A |   |   |   |   |   |   |   |   |
| Heat, as received | 2.6752 | 3.2681 | kW |   |   |   |   |   |   |   |   |
| Heat, after working the switch | 1.581 | 1.9314 | kW |   |   |   |   |   |   |   |   |
| Heat if H2-H1 read exactly at the 2% limit | 0.6054 | 0.7395 | kW |   |   |   |   |   |   |   |   |
| The last row is first-order. It is why the report asks for 0.5% on the repaired contact: a joint that only just passed at 2% would still run hot. |   |   |   |   |   |   |   |   |   |   |   |
| Acceptance band after repair, at 85 C, DETC 2 |   |   |   |   |   |   |   |   |   |   |   |
| Band | H1-H3 low | H2-H1 low | H3-H2 low | H1-H3 high | H2-H1 high | H3-H2 high |   |   |   |   |   |
| TS-04 limit, 2% | 1.5043 | 1.5032 | 1.504 | 1.5657 | 1.5646 | 1.5654 |   |   |   |   |   |
| Shop target (ours) | 0.005 |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

(1 chart on this sheet)

**Sheet: Ratio-Exc-Z**

| T1 turns ratio, excitation current, short-circuit impedance |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Turns ratio, HV line-to-line to LV line-to-neutral (nameplate = HV volts / 7,200) |   |   |   |   |   |   |   |   |   |   |
| DETC position | Nameplate ratio | H1-H3 return | H2-H1 return | H3-H2 return | H1-H3 dev. | H2-H1 dev. | H3-H2 dev. | Result | Outgoing worst dev. |   |
| 1 | 9.625 | 9.6304 | 9.6348 | 9.6332 | 0.0006 | 0.001 | 0.0009 | PASS | 0.001 |   |
| 2 | 9.3958 | 9.4009 | 9.4058 | 9.4002 | 0.0005 | 0.0011 | 0.0005 | PASS | 0.0007 |   |
| 3 | 9.1667 | 9.1743 | 9.1787 | 9.171 | 0.0008 | 0.0013 | 0.0005 | PASS | 0.0007 |   |
| 4 | 8.9375 | 8.9436 | 8.9487 | 8.9402 | 0.0007 | 0.0013 | 0.0003 | PASS | 0.0011 |   |
| 5 | 8.7083 | 8.7135 | 8.718 | 8.7127 | 0.0006 | 0.0011 | 0.0005 | PASS | 0.0007 |   |
| Outgoing |   | H1-H3 | H2-H1 | H3-H2 |   |   |   |   |   |   |
| 1 |   | 9.6317 | 9.6351 | 9.6293 |   |   |   |   |   |   |
| 2 |   | 9.4002 | 9.4021 | 9.4028 |   |   |   |   |   |   |
| 3 |   | 9.1731 | 9.1731 | 9.1704 |   |   |   |   |   |   |
| 4 |   | 8.941 | 8.9475 | 8.9442 |   |   |   |   |   |   |
| 5 |   | 8.712 | 8.7144 | 8.7099 |   |   |   |   |   |   |
| Excitation current at 10 kV, mA |   |   |   |   |   |   |   |   |   |   |
| DETC position | H1-H3 return | H2-H1 return | H3-H2 return | H1-H3 outgoing | H2-H1 outgoing | H3-H2 outgoing | H1-H3 change | H2-H1 change | H3-H2 change | Result |
| 2 | 27.4 | 18.9 | 27 | 27.1 | 18.8 | 26.8 | 0.0111 | 0.0053 | 0.0075 | PASS |
| 3 | 28.7 | 19.8 | 28.3 | 28.4 | 19.7 | 28.1 | 0.0106 | 0.0051 | 0.0071 | PASS |
| Pattern: H2-H1 is on the center core leg and reads lowest, both years. The result cell tests the pattern as well as the 10% limit. |   |   |   |   |   |   |   |   |   |   |
| Short-circuit impedance, DETC 3. %Z = (1/30) x (E/I) x kVA / kV^2 |   |   |   |   |   |   |   |   |   |   |
| Base kVA | 15000 |   |   |   |   |   |   |   |   |   |
| HV kV, DETC 3 | 66 |   |   |   |   |   |   |   |   |   |
| Factory %Z | 7.62 |   |   |   |   |   |   |   |   |   |
| HV pair | Return volts | Return amps | Return %Z | Outgoing volts | Outgoing amps | Outgoing %Z | vs factory | vs outgoing | Result |   |
| H1-H3 | 99.45 | 1.5 | 7.6102 | 99.19 | 1.502 | 7.5802 | -0.0013 | 0.004 | PASS |   |
| H2-H1 | 100.17 | 1.503 | 7.65 | 99.58 | 1.498 | 7.6303 | 0.0039 | 0.0026 | PASS |   |
| H3-H2 | 98.99 | 1.497 | 7.5902 | 99.65 | 1.505 | 7.6002 | -0.0039 | -0.0013 | PASS |   |

**Sheet: PF-Bushings**

| T1 insulation power factor, capacitance, bushings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Insulation power factor |   |   |   |   |   |   |   |   |   |   |   |   |
| Return temp | 30 | Factor | 0.85 |   |   |   |   |   |   |   |   |   |
| Outgoing temp | 24 | Factor | 0.94 |   |   |   |   |   |   |   |   |   |
| Measures | Mode | kV | mA | Watts | Cap (pF) | PF measured (%) | PF from W, mA, kV (%) (check) | PF at 20 C (%) | Outgoing PF measured (%) | Outgoing PF at 20 C (%) | Times outgoing | Result |
| CH + CHL | GST-Ground, HV | 10 | 31.603 | 0.9538 | 8383 | 0.302 | 0.3018 | 0.2567 | 0.263 | 0.2472 | 1.0383 | sum check |
| CH | GST-Guard, HV | 10 | 11.883 | 0.383 | 3152 | 0.322 | 0.3223 | 0.2737 | 0.279 | 0.2623 | 1.0436 | PASS |
| CHL | UST, HV | 10 | 19.72 | 0.5707 | 5231 | 0.289 | 0.2894 | 0.2457 | 0.253 | 0.2378 | 1.0329 | PASS |
| CL + CHL | GST-Ground, LV | 8 | 39.665 | 1.1365 | 13152 | 0.358 | 0.3582 | 0.3043 | 0.313 | 0.2942 | 1.0343 | sum check |
| CL | GST-Guard, LV | 8 | 23.889 | 0.7712 | 7921 | 0.404 | 0.4035 | 0.3434 | 0.352 | 0.3309 | 1.0378 | PASS |
| CHL | UST, LV | 8 | 15.776 | 0.3653 | 5231 | 0.289 | 0.2894 | 0.2457 | 0.253 | 0.2378 | 1.0329 | PASS |
| Capacitance | Return (pF) | Outgoing (pF) | Change | Result |   |   |   |   |   |   |   |   |
| CH | 3152 | 3148 | 0.0013 | PASS |   |   |   |   |   |   |   |   |
| CHL | 5231 | 5236 | -0.001 | PASS |   |   |   |   |   |   |   |   |
| CL | 7921 | 7912 | 0.0011 | PASS |   |   |   |   |   |   |   |   |
| HV bushings (not temperature corrected) |   |   |   |   |   |   |   |   |   |   |   |   |
| Bushing | Test | PF return (%) | PF outgoing (%) | PF nameplate (%) | Times nameplate | Cap return (pF) | Cap outgoing (pF) | Cap nameplate (pF) | Cap vs nameplate | PF change from outgoing | Result |   |
| H1 | C1 | 0.28 | 0.27 | 0.26 | 1.0769 | 272.5 | 271.9 | 271.4 | 0.0041 | 0.037 | PASS |   |
| H2 | C1 | 0.27 | 0.26 | 0.25 | 1.08 | 270.3 | 270.1 | 269.8 | 0.0019 | 0.0385 | PASS |   |
| H3 | C1 | 0.29 | 0.28 | 0.26 | 1.1154 | 274.2 | 273.4 | 272.6 | 0.0059 | 0.0357 | PASS |   |
| H1 | C2 | 0.37 | 0.34 | 0.31 | 1.1935 | 3944 | 3936 | 3920 | 0.0061 | 0.0882 | PASS |   |
| H2 | C2 | 0.34 | 0.31 | 0.29 | 1.1724 | 4021 | 4009 | 3985 | 0.009 | 0.0968 | PASS |   |
| H3 | C2 | 0.44 | 0.37 | 0.33 | 1.3333 | 3885 | 3878 | 3870 | 0.0039 | 0.1892 | PASS |   |
| LV bushings, hot collar at 10 kV |   |   |   |   |   |   |   |   |   |   |   |   |
| Bushing | mA return | Watts return | mA outgoing | Watts outgoing | Watts change | Result |   |   |   |   |   |   |
| X1 | 0.084 | 0.015 | 0.081 | 0.011 | 0.3636 | PASS |   |   |   |   |   |   |
| X2 | 0.085 | 0.014 | 0.083 | 0.012 | 0.1667 | PASS |   |   |   |   |   |   |
| X3 | 0.083 | 0.019 | 0.08 | 0.011 | 0.7273 | PASS |   |   |   |   |   |   |
| X0 | 0.08 | 0.013 | 0.078 | 0.01 | 0.3 | PASS |   |   |   |   |   |   |

**Sheet: IR-Core**

| T1 insulation resistance and core ground |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| R20 = Rm x 2^((Tm - 20)/10). Core is not corrected under TS-04. |   |   |   |   |   |   |   |   |   |   |
| Return temp | 30 | Outgoing temp | 24 |   |   |   |   |   |   |   |
| Connection | 1 min return (Mohm) | 10 min return (Mohm) | 1 min at 20 C | 10 min at 20 C | 10/1 ratio | 1 min outgoing (Mohm) | 10 min outgoing (Mohm) | 1 min outgoing at 20 C | Change at 20 C | Result |
| HV to LV+Gnd | 8900 | 14600 | 17800 | 29200 | 1.6404 | 14800 | 24900 | 19528.7 | -0.0885 | PASS |
| LV to HV+Gnd | 5700 | 9100 | 11400 | 18200 | 1.5965 | 9600 | 15700 | 12667.3 | -0.1 | PASS |
| HV+LV to Gnd | 6700 | 10800 | 13400 | 21600 | 1.6119 | 11200 | 18300 | 14778.5 | -0.0933 | PASS, ratio only |
| Core to Gnd | 960 |   |   |   |   | 1480 |   |   | -0.3514 | PASS |
| Core, if put to 20 C | 1920 |   |   |   |   | 1952.87 |   |   | -0.0168 |   |
| For information only. The fall in the core reading (1,480 to 960) is what 6 C warmer oil would do. The limit is applied to the uncorrected reading. TS-04 sets no minimum for HV+LV to ground. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Oil-DGA**

| T1 dissolved gas and oil quality |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pacific Crest report 26-07713. ND entered as 0. T1 energized 10/06/2025 10:20; it stayed energized on 05/19/2026 when only 52-1 opened. |   |   |   |   |   |   |   |
| Gas, ppm | 08/27/2025 | 01/14/2026 | 04/15/2026 | 07/30/2026 | TS-04 column, 01/14 | TS-04 column, 04/15 | TS-04 column, 07/30 |
| Hydrogen | 12 | 27 | 49 | 66 | Normal | Normal | Normal |
| Methane | 8 | 46 | 118 | 173 | Normal | Caution | High |
| Ethane | 10 | 21 | 42 | 61 | Normal | Normal | Normal |
| Ethylene | 6 | 71 | 196 | 287 | Caution | High | High |
| Acetylene | 0 | 0 | 1 | 1 | Normal | Normal | Normal |
| Carbon monoxide | 208 | 226 | 241 | 252 | Normal | Normal | Normal |
| Carbon dioxide | 1640 | 1780 | 1860 | 1950 | Normal | Normal | Normal |
| Growth per 30 energized days |   |   |   |   |   |   |   |
| Item | Energized 10/06/25 to 01/14/26 | 01/14/26 to 04/15/26 | 04/15/26 to 07/30/26 |   |   |   |   |
| From | 2025-10-06 | 2026-01-14 | 2026-04-15 |   |   |   |   |
| To | 2026-01-14 | 2026-04-15 | 2026-07-30 |   |   |   |   |
| Energized days | 100 | 91 | 106 |   |   |   |   |
| Methane, ppm/30 d | 11.4 | 23.7363 | 15.566 |   |   |   |   |
| Ethane, ppm/30 d | 3.3 | 6.9231 | 5.3774 |   |   |   |   |
| Ethylene, ppm/30 d | 19.5 | 41.2088 | 25.7547 |   |   |   |   |
| Acetylene, ppm/30 d | 0 | 0.3297 | 0 |   |   |   |   |
| Result | Active | Active | Active |   |   |   |   |
| Growth was fastest before the 05/19/2026 cable fault and slower in the period that contains it. The fault did not start the gassing. |   |   |   |   |   |   |   |
| Fault type |   |   |   |   |   |   |   |
| Duval Triangle 1 | 01/14/2026 | 04/15/2026 | 07/30/2026 | Added gas, 04/15 to 07/30 |   |   |   |
| CH4 + C2H4 + C2H2, ppm | 117 | 315 | 461 | 146 |   |   |   |
| CH4 % | 39.3162 | 37.4603 | 37.5271 | 37.6712 |   |   |   |
| C2H4 % | 60.6838 | 62.2222 | 62.256 | 62.3288 |   |   |   |
| C2H2 % | 0 | 0.3175 | 0.2169 | 0 |   |   |   |
| Zone | T3 | T3 | T3 | T3 |   |   |   |
| T3 = thermal fault over 700 C. T2 = 300 to 700 C, T1 = below 300 C, D1/D2 = discharge, DT = mixed, PD = partial discharge. |   |   |   |   |   |   |   |
| Gas ratio | 01/14/2026 | 04/15/2026 | 07/30/2026 | T3 range (IEC 60599) | 07/30 result |   |   |
| C2H2 / C2H4 | 0 | 0.0051 | 0.0035 | below 0.2 | Agrees |   |   |
| CH4 / H2 | 1.7037 | 2.4082 | 2.6212 | above 1 | Agrees |   |   |
| C2H4 / C2H6 | 3.381 | 4.6667 | 4.7049 | above 4 | Agrees |   |   |
| CO2 / CO | 7.8761 | 7.7178 | 7.7381 | information | CO and CO2 Normal, small rise |   |   |
| The C2H4/C2H6 ratio was 3.4 in January (ethane was still near its starting level) and has been above 4 since April. |   |   |   |   |   |   |   |
| Oil quality, 07/30/2026 |   |   |   |   |   |   |   |
| Test | Result | Limit | Result against TS-04 |   |   |   |   |
| Water, ppm | 11 | 20 | PASS |   |   |   |   |
| D1816 2 mm, kV | 54 | 40 | PASS |   |   |   |   |
| Interfacial tension, dynes/cm | 37 | 30 | PASS |   |   |   |   |
| Acid number, mg KOH/g | 0.02 | 0.1 | PASS |   |   |   |   |

(1 chart on this sheet)

**Sheet: Breaker**

| Breaker 52-1 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Return sheet "Breaker 52-1", outgoing report section 8, relay SER readout 08/13/2026. |   |   |   |   |   |   |   |   |   |
| Timing, ms, in the order performed |   |   |   |   |   |   |   |   |   |
| Operation | Pole A | Pole B | Pole C | Last pole | Pole spread | Latch release | Last pole less latch | Result, time and spread | Result, latch |
| O1 open, 14 days idle | 68.3 | 68.8 | 69.2 | 69.2 | 0.9 | 32.1 | 37.1 | FAIL | FAIL |
| C1 close | 53.4 | 53.8 | 54.1 | 54.1 | 0.7 |   |   | PASS |   |
| O2 open | 44 | 44.3 | 44.8 | 44.8 | 0.8 | 15.8 | 29 | FAIL | FAIL |
| C2 close | 52.9 | 53.2 | 53.6 | 53.6 | 0.7 |   |   | PASS |   |
| O3 open | 36.1 | 36.3 | 36.7 | 36.7 | 0.6 | 10.6 | 26.1 | PASS | PASS |
| C3 close | 52.7 | 53.1 | 53.3 | 53.3 | 0.6 |   |   | PASS |   |
| O4 open | 35 | 35.3 | 35.6 | 35.6 | 0.6 | 9.5 | 26.1 | PASS | PASS |
| Outgoing O1, 31 days idle | 33.6 | 33.9 | 34.1 | 34.1 | 0.5 | 8.9 | 25.2 | PASS | PASS |
| Outgoing O2 | 33.1 | 33.3 | 33.5 | 33.5 | 0.4 | 8.6 | 24.9 | PASS | PASS |
| Outgoing O3 | 33 | 33.4 | 33.5 | 33.5 | 0.5 | 8.6 | 24.9 | PASS | PASS |
| Outgoing C1 | 51.8 | 52.1 | 52.4 | 52.4 | 0.6 |   |   | PASS |   |
| Outgoing C2 | 51.6 | 52 | 52.2 | 52.2 | 0.6 |   |   | PASS |   |
| O1 delay over outgoing O1 |   |   |   | 35.1 |   | 23.2 | 11.9 |   |   |
| About two thirds of the O1 delay is the latch; the rest comes after the latch is free, so the main linkage is stiff too. All three service points need attention. |   |   |   |   |   |   |   |   |   |
| The sheet says nothing was operated before O1, but the relay shows 52-1 left open on 07/30/2026, so it must have been closed once in between. A close is not recorded. It does not change the finding. |   |   |   |   |   |   |   |   |   |
| Openings recorded by the relay in service (52a follows the main contacts within 2 ms) |   |   |   |   |   |   |   |   |   |
| Opening | Previous operation | Date of opening | Days idle | Trip or open output, s | 52a open, s | Opening time (ms) | Over 38 ms limit | Result |   |
| Relay checks (exercised same day) | 2025-10-03 | 2025-10-03 | 0 | 39.973 | 40.009 | 36 | 0 | PASS |   |
| Cable fault trip | 2025-10-06 | 2026-05-19 | 225 | 7.667 | 7.745 | 78 | 40 | FAIL |   |
| Shutdown | 2026-05-19 | 2026-07-30 | 72 | 40.201 | 40.272 | 71 | 33 | FAIL |   |
| Seconds are within the minute logged. The 10/03/2025 previous operation is the same-day test recorded on the site log. |   |   |   |   |   |   |   |   |   |
| Closing recorded by the relay | Close command, s | 52a closed, s | Closing time (ms) | Result |   |   |   |   |   |
| 10/06/2025 11:05 | 12.594 | 12.655 | 61 | PASS |   |   |   |   |   |
| 05/19/2026 17:26 | 31.846 | 31.907 | 61 | PASS |   |   |   |   |   |
| Trip circuit, return tests |   |   |   |   |   |   |   |   |   |
| Trip | Volts before | Lowest volts | Peak amps | Voltage drop | Outgoing peak amps |   |   |   |   |
| O1 | 128.6 | 127.4 | 5.9 | 1.2 | 5.8 |   |   |   |   |
| O2 | 128.8 | 127.5 | 5.9 | 1.3 | 5.8 |   |   |   |   |
| O3 | 128.7 | 127.5 | 5.8 | 1.2 | 5.8 |   |   |   |   |
| O4 | 128.7 | 127.4 | 5.9 | 1.3 |   |   |   |   |   |
| Voltage and current are the same on the slow and the fast trips. The battery, wiring and coil are not the cause. |   |   |   |   |   |   |   |   |   |
| Other readings |   |   |   |   |   |   |   |   |   |
| Item | Pole A | Pole B | Pole C | Worst return | Outgoing worst | Limit | Result |   |   |
| Contact resistance, microhm | 36 | 38 | 42 | 42 | 39 | 60 | PASS |   |   |
| Contact erosion, mm | 0.3 | 0.3 | 0.4 | 0.4 | 0.3 | 3 | PASS |   |   |
| Minimum trip voltage, Vdc | 66 |   |   | 66 | 52 | 70 | PASS |   |   |
| Minimum close voltage, Vdc | 84 |   |   | 84 | 82 | 100 | PASS |   |   |
| Spring charge time, s | 7.4 |   |   | 7.4 | not recorded | 10 | PASS |   |   |
| Vacuum integrity, 27 kV 1 min | Pass | Pass | Pass |   | Pass |   | PASS |   |   |
| Insulation to ground, closed, Mohm | 21000 | 19500 | 22400 | 19500 | not recorded | none set |   |   |   |
| Minimum trip voltage was taken after O4, with the mechanism already freed by seven operations. On a first trip it would probably be higher. |   |   |   |   |   |   |   |   |   |
| Mechanism service |   |   |   | Trip | Last pole, ms | Limit, ms |   |   |   |
| Last service | 2023-06-01 |   |   | O1 | 69.2 | 38 |   |   |   |
| Interval, years | 3 |   |   | O2 | 44.8 | 38 |   |   |   |
| Due | 2026-06-01 |   |   | O3 | 36.7 | 38 |   |   |   |
| Operations counter | 412 |   |   | O4 | 35.6 | 38 |   |   |   |
| Overdue at test 08/13/2026? | Yes |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Relay**

| Relay 50/51-1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Curve U3: t = TD x (0.0963 + 3.88 / (M^2 - 1)). Timing is judged against the settings as found, not the fleet default. |   |   |   |   |   |   |   |
| Settings as found against fleet default FS-07 rev 3 |   |   |   |   |   |   |   |
| Setting | Fleet default | As found | Difference? |   |   |   |   |
| 51P pickup, A | 5 | 5 | Same |   |   |   |   |
| 51P curve | U3 | U3 | Same |   |   |   |   |
| 51P time dial | 3.5 | 3.5 | Same |   |   |   |   |
| 51G pickup, A | 2 | 2 | Same |   |   |   |   |
| 51G curve | U3 | U3 | Same |   |   |   |   |
| 51G time dial | 3 | 2 | DIFFERENT |   |   |   |   |
| 50P pickup, A | 25 | 25 | Same |   |   |   |   |
| 50G / 79 | OFF / OFF | OFF / OFF | Same |   |   |   |   |
| CT ratio | 240 |   |   |   |   |   |   |
| Pickup |   |   |   |   |   |   |   |
| Element | Setting (A sec) | Return pickup | Deviation | Outgoing pickup | Outgoing deviation | Result |   |
| 51P Ph A | 5 | 4.98 | -0.004 | 5.04 | 0.008 | PASS |   |
| 51P Ph B | 5 | 4.96 | -0.008 | 4.98 | -0.004 | PASS |   |
| 51P Ph C | 5 | 5.03 | 0.006 | 4.97 | -0.006 | PASS |   |
| 51G | 2 | 2 | 0 | 2.02 | 0.01 | PASS |   |
| 50P Ph A | 25 | 24.84 | -0.0064 | 24.79 | -0.0084 | PASS |   |
| 50P Ph B | 25 | 24.84 | -0.0064 | 25 | 0 | PASS |   |
| 50P Ph C | 25 | 24.77 | -0.0092 | 25.05 | 0.002 | PASS |   |
| Timing |   |   |   |   |   |   |   |
| Element | Test current (A sec) | Multiple M | Curve time, as found (s) | Return time (s) | Deviation | Outgoing deviation | Result |
| 51P Ph A | 10 | 2 | 4.8637 | 4.829 | -0.0071 | 0.0048 | PASS |
| 51P Ph A | 15 | 3 | 2.0345 | 2.041 | 0.0032 | -0.0086 | PASS |
| 51P Ph A | 25 | 5 | 0.9029 | 0.903 | 0.0001 | 0.0057 | PASS |
| 51P Ph B | 10 | 2 | 4.8637 | 4.9 | 0.0075 | 0.0015 | PASS |
| 51P Ph B | 15 | 3 | 2.0345 | 2.013 | -0.0106 | 0.0115 | PASS |
| 51P Ph B | 25 | 5 | 0.9029 | 0.913 | 0.0112 | -0.0121 | PASS |
| 51P Ph C | 10 | 2 | 4.8637 | 4.939 | 0.0155 | 0.0147 | PASS |
| 51P Ph C | 15 | 3 | 2.0345 | 2.052 | 0.0086 | -0.0081 | PASS |
| 51P Ph C | 25 | 5 | 0.9029 | 0.911 | 0.009 | 0.0101 | PASS |
| 51G | 4 | 2 | 2.7793 | 2.812 | 0.0118 | 0.0017 | PASS |
| 51G | 6 | 3 | 1.1626 | 1.151 | -0.01 | 0.011 | PASS |
| 51G | 10 | 5 | 0.5159 | 0.516 | 0.0001 | -0.0076 | PASS |
| Metering, 5.00 A injected |   |   |   |   |   |   |   |
| Phase | Expected (A primary) | Displayed | Deviation | Result |   |   |   |
| A | 1200 | 1203 | 0.0025 | PASS |   |   |   |
| B | 1200 | 1198 | -0.0017 | PASS |   |   |   |
| C | 1200 | 1201 | 0.0008 | PASS |   |   |   |
| 50P trip time at 1.5 x setting |   |   |   |   |   |   |   |
| Phase | Trip time (s) | Note |   |   |   |   |   |
| A | 0.024 | No limit set |   |   |   |   |   |
| B | 0.023 |   |   |   |   |   |   |
| C | 0.024 |   |   |   |   |   |   |

**Sheet: Event 05-19**

| Cable fault of 05/19/2026, relay event 17 |   |   |   |   |   |
|---|---|---|---|---|---|
| Samples on sheet "Event data", times in ms from 51G pickup (14:42:07.318). RMS is taken over whole cycles. |   |   |   |   |   |
| Currents, A rms primary |   |   |   |   |   |
| Window | Phase A | Phase B | Phase C | Residual (3I0) | Note |
| Before the fault, 2 cycles | 881.108 | 879.759 | 879.527 | 5.163 | Load current |
| During the fault, 4 cycles from 100 ms | 880.212 | 879.654 | 4106.77 | 3411.47 | Agrees with relay summary: 880 / 880 / 4107 / 3412 |
| During the fault, A secondary | 3.6676 | 3.6652 | 17.1115 | 14.2145 |   |
| Load before the fault, MVA at 12.47 kV | 19.0097 |   |   |   |   |
| Highest phase C peak |   |   | 6753 |   |   |
| Was the relay right? |   |   |   |   |   |
| Element | Current (A sec) | Multiple of pickup | Time expected (s) | Time in event (s) | Reading |
| 51G as found, time dial 2.00 | 14.2145 | 7.1072 | 0.3493 | 0.349 | Operated on its curve |
| 51G if time dial had stayed at 3.00 | 14.2145 | 7.1072 | 0.524 |   | The 11/18/2025 change cleared the fault sooner |
| 51P, phase C | 17.1115 | 3.4223 | 1.6048 |   | Slower than 51G, so correctly did not trip first |
| 50P, phase C | 17.1115 | 0.6845 |   |   | Below pickup, correctly did not operate |
| Was the breaker right? |   |   |   |   |   |
| Step | ms | Limit |   | Result | Source |
| Fault starts | -11.46 |   |   |   | First sample with residual over 500 A |
| Trip output | 349 |   |   |   | SER 25 less SER 23 |
| 52a opens (contacts part, within 2 ms) | 427 |   |   |   | SER 26 less SER 23 |
| Last sample with phase C over 50 A | 435.42 |   |   |   | Samples |
| Current gone in all phases | 436.462 |   |   |   | Next sample |
| Opening time, trip output to 52a | 78 | 38 |   | FAIL | Maker's limit, any operation |
| Arcing time after parting | 9.4617 | 9 |   | PASS, within 2 ms | 52a can differ from the contacts by 2 ms; the interrupter cleared at the next phase C current zero |
| Interrupting time, trip output to current gone | 87.4617 | 50 |   | FAIL | Rated 3 cycles |
| Total fault duration | 447.922 |   |   |   | Relay time plus breaker time |
| Added by slow opening, over the 38 ms limit | 40 |   |   |   |   |
| What T1 carried |   |   |   |   |   |
| Item | Winding B (H2-H1, X2-X0) | Winding C (H3-H2, X3-X0) |   |   | Note |
| LV current, A | 879.654 | 4106.77 |   |   | A phase C to ground fault loads core leg 3 (ED-07 winding pairs) |
| HV winding current on DETC 2, A | 93.6217 | 437.084 |   |   | The DETC contact with the high reading is in winding B, which saw load current only |
| Through-fault limit set by 7.62% impedance, A LV | 9114 |   |   |   | Most the transformer can let through to a bolted 12 kV fault |
| Phase C fault current as share of that limit | 0.4506 |   |   |   |   |
| Winding force as share of worst case (current squared) | 0.203 |   |   |   |   |

**Sheet: Event data**

| Relay event 17 samples |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| MS-07\_Event\_2026-05-19.csv, unchanged. Amps primary, instantaneous. 16 samples per cycle. |   |   |   |   |   |   |   |
| TIME\_MS | IA | IB | IC | IG | 51G\_PU | TRIP\_OUT | 52A |
| -50 | -1247 | 660 | 582 | -5 | 0 | 0 | 1 |
| -48.96 | -1138 | 1015 | 108 | -14 | 0 | 0 | 1 |
| -47.92 | -842 | 1214 | -364 | 8 | 0 | 0 | 1 |
| -46.88 | -433 | 1228 | -796 | -1 | 0 | 0 | 1 |
| -45.83 | 46 | 1054 | -1105 | -6 | 0 | 0 | 1 |
| -44.79 | 519 | 721 | -1239 | 1 | 0 | 0 | 1 |
| -43.75 | 912 | 282 | -1189 | 6 | 0 | 0 | 1 |
| -42.71 | 1165 | -209 | -959 | -3 | 0 | 0 | 1 |
| -41.67 | 1242 | -664 | -574 | 4 | 0 | 0 | 1 |
| -40.62 | 1131 | -1015 | -113 | 3 | 0 | 0 | 1 |
| -39.58 | 852 | -1214 | 366 | 4 | 0 | 0 | 1 |
| -38.54 | 439 | -1231 | 794 | 2 | 0 | 0 | 1 |
| -37.5 | -46 | -1046 | 1098 | 6 | 0 | 0 | 1 |
| -36.46 | -527 | -717 | 1238 | -7 | 0 | 0 | 1 |
| -35.42 | -914 | -274 | 1190 | 1 | 0 | 0 | 1 |
| -34.38 | -1166 | 208 | 961 | 3 | 0 | 0 | 1 |
| -33.33 | -1239 | 663 | 579 | 3 | 0 | 0 | 1 |
| -32.29 | -1128 | 1017 | 112 | 1 | 0 | 0 | 1 |
| -31.25 | -847 | 1217 | -368 | 1 | 0 | 0 | 1 |
| -30.21 | -433 | 1227 | -795 | 0 | 0 | 0 | 1 |
| -29.17 | 48 | 1047 | -1096 | -1 | 0 | 0 | 1 |
| -28.12 | 521 | 717 | -1236 | 1 | 0 | 0 | 1 |
| -27.08 | 914 | 276 | -1186 | 4 | 0 | 0 | 1 |
| -26.04 | 1174 | -208 | -953 | 13 | 0 | 0 | 1 |
| -25 | 1250 | -666 | -582 | 2 | 0 | 0 | 1 |
| -23.96 | 1133 | -1021 | -116 | -4 | 0 | 0 | 1 |
| -22.92 | 849 | -1210 | 370 | 9 | 0 | 0 | 1 |
| -21.88 | 426 | -1220 | 797 | 3 | 0 | 0 | 1 |
| -20.83 | -45 | -1052 | 1096 | -1 | 0 | 0 | 1 |
| -19.79 | -524 | -723 | 1245 | -2 | 0 | 0 | 1 |
| -18.75 | -916 | -276 | 1188 | -4 | 0 | 0 | 1 |
| -17.71 | -1165 | 211 | 958 | 4 | 0 | 0 | 1 |
| -16.67 | -1247 | 654 | 581 | -13 | 0 | 0 | 1 |
| -15.62 | -1130 | 1019 | 115 | 4 | 0 | 0 | 1 |
| -14.58 | -847 | 1215 | -373 | -5 | 0 | 0 | 1 |
| -13.54 | -435 | 1224 | -794 | -5 | 0 | 0 | 1 |
| -12.5 | 54 | 1055 | -1097 | 12 | 0 | 0 | 1 |
| -11.46 | 521 | 720 | -2926 | -1686 | 0 | 0 | 1 |
| -10.42 | 912 | 268 | -4064 | -2884 | 0 | 0 | 1 |
| -9.38 | 1163 | -207 | -4344 | -3388 | 0 | 0 | 1 |
| -8.33 | 1247 | -659 | -3750 | -3162 | 0 | 0 | 1 |
| -7.29 | 1134 | -1010 | -2370 | -2246 | 0 | 0 | 1 |
| -6.25 | 849 | -1214 | -434 | -799 | 0 | 0 | 1 |
| -5.21 | 432 | -1229 | 1770 | 973 | 0 | 0 | 1 |
| -4.17 | -49 | -1052 | 3875 | 2773 | 0 | 0 | 1 |
| -3.12 | -514 | -715 | 5576 | 4347 | 0 | 0 | 1 |
| -2.08 | -916 | -276 | 6592 | 5400 | 0 | 0 | 1 |
| -1.04 | -1166 | 211 | 6753 | 5798 | 0 | 0 | 1 |
| 0 | -1247 | 667 | 6050 | 5471 | 1 | 0 | 1 |
| 1.04 | -1135 | 1013 | 4560 | 4438 | 1 | 0 | 1 |
| 2.08 | -849 | 1217 | 2521 | 2890 | 1 | 0 | 1 |
| 3.12 | -428 | 1227 | 222 | 1021 | 1 | 0 | 1 |
| 4.17 | 46 | 1060 | -1980 | -874 | 1 | 0 | 1 |
| 5.21 | 517 | 723 | -3761 | -2521 | 1 | 0 | 1 |
| 6.25 | 913 | 280 | -4864 | -3670 | 1 | 0 | 1 |
| 7.29 | 1168 | -213 | -5111 | -4156 | 1 | 0 | 1 |
| 8.33 | 1241 | -660 | -4475 | -3893 | 1 | 0 | 1 |

… (472 more rows in the original file)

## MS-07\_Return\_Test\_Evaluation\_2026-08.docx

[Open the file](output/MS-07_Return_Test_Evaluation_2026-08.docx) · Word document, 409 KB

Harbor Basin Mobile Substations, Inc., Test Shop. Return tests, job 26-118, after rental 25-061 (Dominguez Industrial Gases, Carson)

| **To**     | Patricia Little, Operations Manager           | **Date**         | August 18, 2026                             |
|------------|-----------------------------------------------|------------------|---------------------------------------------|
| **From**   | Yasmin Clark, Substation Test Technician      | **Standard**     | TS-04 revision 6                            |
| **Review** | Edward Wagner, Test Shop Supervisor (pending) | **Calculations** | MS-07_Return_Test_Calculations_2026-08.xlsx |

#### 1. Decision

**MS-07 is Category 3, Hold. Do not release it for San Pedro Marine Terminals on August 31. Please reassign the rental to MS-04**, and let Priya Weaver know by Wednesday, August 19.

The main transformer has an overheating contact in its tap changer (the DETC), on position 2, the same position this rental needs. The contact is inside the tank. TS-04 does not allow the unit out on another position or at reduced load until it is repaired and retested. Separately, the 12 kV breaker opens too slowly on its first trip after standing idle.

| **Component**  | **Category**             | **Why**                                                                                               | **What clears it**                                                         |
|----------------|--------------------------|-------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| Transformer T1 | **3 Hold**               | High-resistance contact on DETC position 2, phase B. Active gassing in the oil from metal over 700 C. | Open the tank, repair the contact, process the oil, retest                 |
| Breaker 52-1   | **2 Correct and retest** | First trip took 69.2 ms against a limit of 38 ms. Stiff grease in the trip mechanism.                 | Mechanism service from outside, then a first-trip test after standing idle |
| Relay 50/51-1  | **1 Release**            | All tests within limits. One setting differs from fleet default.                                      | Load the next site's settings before the unit leaves                       |
| **MS-07**      | **3 Hold**               | The unit takes the highest of the three.                                                              | All of the above                                                           |

#### 2. Answers to the Rental Coordinator

**1. May MS-07 be released?** No. The transformer contact must be repaired inside the tank, the breaker mechanism serviced, and both retested (section 5). I would not plan on August 31: the extent of the contact damage is unknown until the tank is open, and the breaker's idle test alone needs about two weeks after its service.

**2. Did the May 19 cable fault damage our equipment, and did it operate as it should?** We found no damage from the fault. The transformer gassing began months earlier, and the fault current did not pass through the bad contact. The relay operated correctly, on its set time. **The breaker did not**: it took 78 ms to open against a limit of 38 ms. It still cleared the fault, about 0.04 s late in a total of 0.45 s. The slowness comes from its grease, not from the fault.

#### 3. Findings

##### 3.1 Transformer T1: overheating contact on DETC position 2, phase B

**Readings.** As received, winding H2-H1 on position 2 read 1.6888 ohm at 85 C against a factory 1.5339, **10.1% high; the limit is 2%**. The reading took about 4 minutes to settle and wandered. Working the switch ten times brought it down only to 6.2% high. Positions 1, 3, 4 and 5 are all within 0.2%. Ethylene in the oil rose from 6 to 287 ppm and methane from 8 to 173 ppm, both High. Ethylene grew by 19.5, 41.2 and 25.8 ppm per 30 energized days over the three sampling periods; over 10 is active gassing.

**Diagnosis.** A poor contact on the position 2 path of the phase B switch deck, hot enough under load to break down the oil. Duval Triangle 1 gives T3 for every sample since energizing, and the July gas ratios agree (C2H2/C2H4 0.003, CH4/H2 2.6, C2H4/C2H6 4.7). H1-H3 and H3-H2 also fail on position 2, at 2.5% and 2.4%, but this is **one fault, not three**: in a delta each reading includes the other two windings. Solved separately, windings A and C are at factory value and winding B carries about 0.30 ohm extra. At 19 MVA that is an estimated 2.7 kW of heat at one contact, and about 1.6 kW even after the switch was worked.

(picture: Three charts: winding resistance deviation by DETC position, dissolved gas over time, and Duval Triangle 1 with all samples in zone T3)

Figure 1. Position 2 stands out, the gas has climbed since the unit was energized, and all samples fall in zone T3 (thermal, over 700 C).

**What the other tests rule out.** Turns ratio and excitation current are normal, so there are no shorted turns. (The ratio test cannot see a bad contact, because it carries almost no current.) Impedance and capacitance have not moved, so the windings have not shifted. Core to ground is 960 Mohm, so a second core ground is not the heat source. Acetylene is 1 ppm, so there is no arcing. CO and CO2 are Normal, so paper is not involved to any extent. Oil quality is good.

**When it began.** Position 2 read normal in the shop in August 2025. The switch was moved from 3 to 2 at site on October 2, and only the ratio was checked afterwards. The January 14 sample was already gassing.

##### 3.2 Breaker 52-1: slow first trip

**Readings.** The first trip after 14 idle days took 69.2 ms and the second 44.8 ms; the limit is 25 to 38 ms for any operation. The third and fourth passed at 36.7 and 35.6 ms. The relay's own record shows the same in service: 78 ms on May 19 and 71 ms on July 30.

(picture: Bar chart of breaker opening times from August 2025 to August 2026 against the 25 to 38 ms limit)

Figure 2. Time to open. The breaker is slow after standing and recovers only when exercised.

**Diagnosis.** Hardened grease. The trip latch took 32.1 ms to release (limit 12), and the linkage after it was about 12 ms slower than last year, so both need service. The grease on the latch and roller is brown and stiff. The three-year mechanism service fell due in June 2026. **The later passing trips do not clear the breaker**: a protective trip is nearly always a first trip.

**What the other tests rule out.** Coil current (5.9 A) and control voltage were the same on slow and fast trips, so it is not the battery, wiring or coil. Contact resistance, erosion and vacuum are good. Minimum trip voltage is inside its 70 V limit at 66 V, but it was 52 V last year, and 66 V was read after the mechanism had been freed.

##### 3.3 The cable fault of May 19, 2026

(picture: Waveform of the three phase currents during the May 19 fault with relay and breaker times marked)

Figure 3. Relay event 17. The relay took its set time; the breaker took twice its limit.

**Relay: correct.** The fault was phase C to ground, 4,107 A in phase C and 3,412 A residual. At the 2.00 time dial then set, the 51G curve gives 349 ms, and the relay tripped in 349 ms. The instantaneous element was correctly silent (17.1 A against a 25 A setting). At the fleet default dial of 3.00 the relay would have taken 524 ms, so the November 18 change shortened the fault.

**Breaker: slow.** It took 78 ms to open and about 87 ms to stop the current, against a 50 ms rating. Once the contacts parted it interrupted normally. The plant's report that the lights stayed dim "longer than expected" fits a 0.45 s fault, but most of that was the relay's set time.

**Transformer: no damage found.** The fault passed through winding C at about 45% of the most the transformer can let through. Winding B, with the bad contact, carried only load current. LV resistance, impedance, excitation and capacitance are unchanged, acetylene was 1 ppm before and after, and gas grew more slowly in the period after April 15 than before it.

##### 3.4 Relay settings, and readings inside limits that have moved

**Relay.** The 51G time dial is 2.00; fleet default is 3.00. It was changed on November 18, 2025 at the customer's written request and must not go to the next site by default.

**Moved, but within limits.** Hot collar on X3 rose from 0.011 to 0.019 W (limit 0.10), and the other three rose less; clean the bushings and repeat. Bushing H3 C2 power factor rose from 0.37% to 0.44% (limit 1.0%); watch it. Core insulation fell from 1,480 to 960 Mohm, which the warmer oil explains. HV and LV insulation resistance are 9% and 10% lower at 20 C, still far above minimum.

#### 4. Results

| **Test**                                               | **Return value**           | **Limit**                           | **Last outgoing**          | **Result** |
|--------------------------------------------------------|----------------------------|-------------------------------------|----------------------------|------------|
| **Transformer T1**                                     |                            |                                     |                            |            |
| Turns ratio, worst deviation                           | 0.13%                      | 0.5%                                | 0.11%                      | Pass       |
| HV resistance, position 2, H2-H1, as received          | +10.1%                     | 2% of factory                       | +0.1%                      | **Fail**   |
| HV resistance, position 2, other two pairs, worst      | +2.5%                      | 2% of factory                       | +0.1%                      | **Fail**   |
| HV resistance, position 2, H2-H1, after working switch | +6.2%                      | 2% of factory                       | +0.1%                      | **Fail**   |
| HV resistance, positions 1, 3, 4, 5, worst             | 0.11%                      | 2% of factory                       | 0.11%                      | Pass       |
| LV winding resistance, worst                           | 0.15%                      | 2% of factory                       | 0.14%                      | Pass       |
| Excitation current, worst change, pattern kept         | 1.1%                       | 10% of outgoing                     | reference                  | Pass       |
| Impedance, worst against factory / outgoing            | 0.39% / 0.40%              | 3% / 2%                             | 0.52% / reference          | Pass       |
| Power factor at 20 C: CH / CHL / CL                    | 0.274 / 0.246 / 0.343 %    | 0.50%; 1.5 x outgoing               | 0.262 / 0.238 / 0.331 %    | Pass       |
| Capacitance, worst change                              | 0.13%                      | 2% of outgoing                      | reference                  | Pass       |
| Bushing C1, worst: power factor / capacitance          | 1.12 x / 0.6%              | 1.5 x / 5% of nameplate             | 1.08 x / 0.3%              | Pass       |
| Bushing C2 power factor, worst (H3)                    | 0.44%                      | 1.0%                                | 0.37%                      | Pass       |
| LV bushing hot collar, worst (X3)                      | 0.019 W                    | 0.10 W                              | 0.011 W                    | Pass       |
| Insulation resistance at 20 C, 1 min: HV / LV          | 17,800 / 11,400 Mohm       | 5,000 / 2,000 min                   | 19,529 / 12,667            | Pass       |
| Insulation resistance at 20 C, HV+LV to ground         | 13,400 Mohm                | none set                            | 14,778                     | No limit   |
| 10 min to 1 min ratio, lowest                          | 1.60                       | 1.3 min                             | 1.63                       | Pass       |
| Core to ground                                         | 960 Mohm                   | 100 min                             | 1,480 Mohm                 | Pass       |
| Oil: water / D1816 / IFT / acid number                 | 11 ppm / 54 kV / 37 / 0.02 | 20 max / 40 min / 30 min / 0.10 max | not in file                | Pass       |
| Dissolved gas: ethylene / methane                      | 287 / 173 ppm              | High above 100 / 150                | 6 / 8                      | **Fail**   |
| Dissolved gas: H2 / C2H6 / C2H2 / CO / CO2             | 66 / 61 / 1 / 252 / 1,950  | 80 / 90 / 1 / 900 / 9,000           | 12 / 10 / ND / 208 / 1,640 | Pass       |
| Ethylene growth, ppm per 30 energized days, latest     | 25.8                       | 10                                  | no data                    | **Fail**   |
| **Breaker 52-1**                                       |                            |                                     |                            |            |
| Opening, first trip                                    | 69.2 ms                    | 25 to 38 ms                         | 34.1 ms                    | **Fail**   |
| Opening, second trip                                   | 44.8 ms                    | 25 to 38 ms                         | 33.5 ms                    | **Fail**   |
| Opening, third and fourth trips, worst                 | 36.7 ms                    | 25 to 38 ms                         | 33.5 ms                    | Pass       |
| Trip latch release, first trip                         | 32.1 ms                    | 12 ms                               | 8.9 ms                     | **Fail**   |
| Closing / pole spread, worst                           | 54.1 / 0.9 ms              | 45 to 65 / 3 ms                     | 52.4 / 0.6                 | Pass       |
| Minimum trip / close voltage                           | 66 / 84 Vdc                | 70 / 100 max                        | 52 / 82                    | Pass       |
| Contact resistance / erosion, worst                    | 42 microhm / 0.4 mm        | 60 / 3.0 max                        | 39 / 0.3                   | Pass       |
| Vacuum integrity / spring charge                       | Pass, all poles / 7.4 s    | 27 kV 1 min / 10 s                  | Pass / not recorded        | Pass       |
| Insulation to ground, closed, lowest pole              | 19,500 Mohm                | none set                            | not recorded               | No limit   |
| **Relay 50/51-1**                                      |                            |                                     |                            |            |
| Pickup, worst deviation                                | 0.9%                       | 3% of setting                       | 1.0%                       | Pass       |
| Timing, worst deviation, settings as found             | 1.5%                       | 5% of curve                         | 1.5%                       | Pass       |
| Metering, worst deviation                              | 0.25%                      | 2%                                  | not recorded               | Pass       |
| Settings against fleet default                         | 51G time dial 2.00         | 3.00 default; list                  | 3.00                       | Listed     |

#### 5. Recommended work, in order

|     | **Work**                                                                                                                                                                                                                    | **Retest and reading that accepts it**                                                                                                                                                                                                                                                                                                   |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Now.** Tag MS-07 out of service. Lock the DETC; it was left on position 3, unlocked.                                                                                                                                      | Tag and lock in place.                                                                                                                                                                                                                                                                                                                   |
| 2   | **Service the 52-1 mechanism.** Clean and lubricate trip latch, close latch and main linkage. Can run alongside item 3.                                                                                                     | Let it stand closed and untouched for at least 14 days, then time the first trip: every pole 25 to 38 ms, latch 12 ms or less. Minimum trip voltage 70 V or less, and near last year's 52 V.                                                                                                                                             |
| 3   | **Repair the DETC.** Draw the oil down, enter by manhole MH-2 under the tank entry procedure, and inspect all three decks and their leads. Repair or replace the phase B position 2 contact and anything else found heated. | Before closing the tank: winding resistance on all pairs and positions within 2% of factory at 85 C. For H2-H1 on position 2 that is 1.5032 to 1.5646 ohm, settling in normal time. **I recommend we aim for 0.5%** (1.5262 to 1.5416), as the sound positions read; a contact just passing at 2% would still make about 0.6 kW of heat. |
| 4   | **Refill and degas the oil,** so that old gas does not hide new gas. Clean the LV bushings.                                                                                                                                 | Full TS-04 transformer tests within Table 2. New oil sample: every gas Normal (Table 4), water 20 ppm or less, D1816 40 kV or more. X3 hot collar back near 0.011 W.                                                                                                                                                                     |
| 5   | **Load relay settings for the next site.** Return the 51G time dial to 3.00 unless that site's study calls for another value.                                                                                               | Readout matches the settings sheet. 51G timing within 5% of curve at 4, 6 and 10 A.                                                                                                                                                                                                                                                      |
| 6   | **Confirm under load on the next rental.** Oil samples at about 3, 14 and 30 days, sent to us.                                                                                                                              | No hydrocarbon gas growing more than 10 ppm per 30 energized days.                                                                                                                                                                                                                                                                       |

**To keep this from recurring.** (a) Measure winding resistance after the DETC is set at site, not only ratio. (b) Have customers' oil results sent to us: the April sample was High for ethylene, but it was filed at site and reached us only in August. (c) Do breaker service before a rental that will run past its due date.

#### 6. Assumptions and open points

The contact diagnosis rests on electrical and oil tests; the inspection will confirm whether the contact face or its lead is at fault. The heat figures are estimates from a 10 A dc reading. The 14-day idle period, the 0.5% target and the sampling days are my proposals; TS-04 does not set them. I had no records for MS-04. Before it is confirmed to the customer, the shop should check that it holds a current Category 1 release and suits 67.6 kV and 19 MVA.
