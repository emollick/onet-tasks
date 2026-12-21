# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCI-26\_link\_analysis.xlsx

[Open the file](output/CCI-26_link_analysis.xlsx) · Excel workbook, 295 KB

**Sheet: Summary**

| CCI-26 link analysis: what each route can run |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rouge - Hagar, South and North. Work order 4471820. Analysis to OT-REQ-0417 Rev C. July 22, 2026. |   |   |   |   |   |   |
| Answer |   |   |   |   |   |   |
| Route | Run | Tracking | Margin, Rouge to Hagar dB | Margin, Hagar to Rouge dB | Meets OT-REQ-0417 | On November 2 |
| South | 4 x 400G | Fast | 2.5495 | 2.5263 | OK | Full 1.6T, provided closure SC-S2-09 is repaired in September and the repair is accepted |
| North | 8 x 200G | Fast | 5.6695 | 5.7079 | OK | 800G (Tier 1) on four waves. The other four by December 18 |
| Full C-band, worst month in 24, 1 dB aging per span, every penalty applied. This is end-of-life margin. The poorer direction sets the route. |   |   |   |   |   |   |
| Every rate, Fast tracking, poorer direction |   |   |   |   |   |   |
| Route | 400G | 300G | 200G | Waves for 1.6T at chosen rate | 75 GHz slots available | Reading |
| South | 2.5263 | 5.8263 | 10.0263 | 4 | 46 | South can run 400G. |
| North | -1.9305 | 1.3695 | 5.6695 | 8 | 8 | 300G is short by about 0.6 dB. 200G is the highest rate that passes, and it uses every slot North has. |
| Before and after SC-S2-09 (S2, 37.4 km, fiber 2) |   |   |   |   |   |   |
| South, Hagar to Rouge | 400G, Fast | 300G, Fast | Gain needed at Sharon EB, dB | Gain limit, dB |   |   |
| As it stands | 1.046 | 4.346 | 27.04 | 27 |   |   |
| After repair | 2.5263 | 5.8263 | 21.7 | 27 |   |   |
| Fallback if the bend is still there on November 2: 4 x 300G (1.2T) on the same eight modules, with SHA-E-ILA at +1.7 dBm. It then needs 26.94 dB of gain, inside the limit, and margin is 4.3 dB. |   |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |
| Settings | The sheet for signature and return to Corvant. Prints on two pages. |   |   |   |   |   |
| Inputs | Every limit, table value and choice. Change the cream cells. |   |   |   |   |   |
| Spans | Fiber data, worst-month loss, design loss, nonlinear coefficient. |   |   |   |   |   |
| South, North | The link calculation, span by span, both directions, all three rates. |   |   |   |   |   |
| Closures | Real faults against false ones, value of each repair, work order for Homer. |   |   |   |   |   |
| Sensitivity | How far the inputs can be wrong before the answer changes. What the North launch change does to waves in service. |   |   |   |   |   |
| Trial\_fit, OSNR\_check | Calibration to Corvant's trial and traces. |   |   |   |   |   |
| Corvant\_compare | Their margin and ours, line by line. |   |   |   |   |   |
| Random\_hits | All 46 events, matched to the lightning log. |   |   |   |   |   |
| Spectrum | Free slots, assignments, conflict check. |   |   |   |   |   |
| Actions | Orders, clearances and decisions, with dates. |   |   |   |   |   |
| Assumptions | What I assumed and who can confirm it. |   |   |   |   |   |
| Monthly\_loss, OTDR\_bidir, Daily\_loss, OSA\_raw | Source data as used. |   |   |   |   |   |
| To try a change |   |   |   |   |   |   |
| Launch: column D on South or North. Rate, tracking, aging, band fill: Inputs; the number of waves follows the rate. Undo a repair: Closures column L. The Settings tab will not move; it will show CHECK where the analysis no longer matches it. |   |   |   |   |   |   |
| To check the South 300G fallback: Inputs B42 = 2, Closures L6 = 0, South D28 = 1.7. At +1.8 the same amplifier would need 27.04 dB, 0.04 dB over the limit. |   |   |   |   |   |   |

**Sheet: Settings**

| CCI-26 line and wave settings sheet |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Revision 1, July 22, 2026. Reply to Corvant CLA-26-118 issue 1, section 6. |   |   |   |   |   |   |   |   |   |
| Applies to: OLS-2 line system, Rouge - Hagar, South and North. Replaces section 2 of CLA-26-118. Not valid until signed by both parties below. |   |   |   |   |   |   |   |   |   |
| 1. Launch targets: every booster and in-line amplifier (dBm per 75 GHz, at the amplifier output port) |   |   |   |   |   |   |   |   | Not printed. Values at left are typed, so a what-if elsewhere cannot change them. |
| Route | Amplifier | Direction | Site | Type | Feeds span | Today | Load this value | Note | Same as analysis |
| South | ROU-W-BST | WB | Rouge | Booster | S1 | 1.8 | 1.8 | No change | OK |
| South | SHA-W-ILA | WB | Sharon | In-line | S2 | 1.8 | 1.8 | No change | OK |
| South | CVS-W-BST | WB | Convis | Booster | S3 | 1.8 | 1.8 | No change | OK |
| South | OSH-W-ILA | WB | Oshtemo | In-line | S4 | 1.8 | 1.8 | No change | OK |
| South | HAG-E-BST | EB | Hagar | Booster | S4 | 1.8 | 1.8 | No change | OK |
| South | OSH-E-ILA | EB | Oshtemo | In-line | S3 | 1.8 | 1.8 | No change | OK |
| South | CVS-E-BST | EB | Convis | Booster | S2 | 1.8 | 1.8 | No change | OK |
| South | SHA-E-ILA | EB | Sharon | In-line | S1 | 1.8 | 1.8 | No change. +1.7 for 300G (section 3) | OK |
| North | ROU-W-BST | WB | Rouge | Booster | N1 | 1.8 | 1.8 | No change | OK |
| North | HAD-W-ILA | WB | Hadley | In-line | N2 | 1.8 | 1.8 | No change | OK |
| North | COR-W-BST | WB | Corunna | Booster | N3 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | ONE-W-ILA | WB | Oneida | In-line | N4 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | VER-W-BST | WB | Vergennes | Booster | N5 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | TRO-W-ILA | WB | Trowbridge | In-line | N6 | 1.8 | 1.8 | No change | OK |
| North | HAG-E-BST | EB | Hagar | Booster | N6 | 1.8 | 1.8 | No change | OK |
| North | TRO-E-ILA | EB | Trowbridge | In-line | N5 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | VER-E-BST | EB | Vergennes | Booster | N4 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | ONE-E-ILA | EB | Oneida | In-line | N3 | 1.8 | 0.2 | Lower by 1.6 dB (see section 3) | OK |
| North | COR-E-BST | EB | Corunna | Booster | N2 | 1.8 | 1.8 | No change | OK |
| North | HAD-E-ILA | EB | Hadley | In-line | N1 | 1.8 | 1.8 | No change | OK |
| A 50 GHz channel launches 1.8 dB lower than the figure shown. Preamplifiers stay at their fixed +1.0 dBm per 75 GHz. Do not enter +4.0: at full band it asks for 22.1 dBm from a 20.0 dBm amplifier. |   |   |   |   |   |   |   |   |   |
| 2. Waves |   |   |   |   |   |   |   |   |   |
| Wave | Route | Centre THz | Slot low THz | Slot high THz | Line mode | Tracking profile | Clients | Release |   |
| CCI-S-1 | South | 193.6 | 193.562 | 193.637 | 400G DP-16QAM | Fast | 4 x 100GE | Stage 1: after SC-S2-09 passes test, or at 300G as section 3 allows | OK |
| CCI-S-2 | South | 193.675 | 193.637 | 193.713 | 400G DP-16QAM | Fast | 4 x 100GE | Stage 1: after SC-S2-09 passes test, or at 300G as section 3 allows | OK |
| CCI-S-3 | South | 193.75 | 193.713 | 193.787 | 400G DP-16QAM | Fast | 4 x 100GE | Stage 1: after SC-S2-09 passes test, or at 300G as section 3 allows | OK |
| CCI-S-4 | South | 193.825 | 193.787 | 193.863 | 400G DP-16QAM | Fast | 4 x 100GE | Stage 1: after SC-S2-09 passes test, or at 300G as section 3 allows | OK |
| CCI-N-1 | North | 191.613 | 191.575 | 191.65 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 1: with +0.2 targets loaded, or at +1.8 as section 3 allows | OK |
| CCI-N-2 | North | 191.688 | 191.65 | 191.725 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 1: with +0.2 targets loaded, or at +1.8 as section 3 allows | OK |
| CCI-N-3 | North | 192.863 | 192.825 | 192.9 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 1: with +0.2 targets loaded, or at +1.8 as section 3 allows | OK |
| CCI-N-4 | North | 192.938 | 192.9 | 192.975 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 1: with +0.2 targets loaded, or at +1.8 as section 3 allows | OK |
| CCI-N-5 | North | 193.863 | 193.825 | 193.9 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 2: on second module lot | OK |
| CCI-N-6 | North | 194.863 | 194.825 | 194.9 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 2: on second module lot | OK |
| CCI-N-7 | North | 193.012 | 192.975 | 193.05 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 2: second lot, and HMT confirms slot is cleared | OK |
| CCI-N-8 | North | 193.938 | 193.9 | 193.975 | 200G DP-QPSK | Fast | 2 x 100GE | Stage 2: second lot, and HMT confirms slot is cleared | OK |
| Each frequency is used in both directions. Slot width 75 GHz. Set line mode, FEC and tracking profile the same at both ends before enabling. FEC: module default, pre-FEC limit 2.0E-2. |   |   |   |   |   |   |   |   |   |
| 3. Conditions |   |   |   |   |   |   |   |   |   |
| •  Fast tracking (8 Mrad/s) is required on every CCI-26 wave. Do not accept a wave on Standard (factory default). |   |   |   |   |   |   |   |   |   |
| •  North: the six +0.2 targets feed low-dispersion fiber (N3, N4, N5). They go in under an approved HMT change, because in-service and tenant waves ride the same amplifiers. Load them before adding waves. At today's load, expect OSNR as read on in-service waves to fall about 0.8 dB end to end, and … |   |   |   |   |   |   |   |   |   |
| •  South launch targets do not change at 400G, and in-service South waves are not affected. The 300G alternative below lowers one amplifier by 0.1 dB. |   |   |   |   |   |   |   |   |   |
| •  South: if HMT reports that SC-S2-09 has not passed its test by October 16, 2026, first set SHA-E-ILA to +1.7 under an approved HMT change. This keeps it inside its 27 dB gain limit. Then turn up CCI-S-1 to 4 at 300G DP-8QAM, 3 x 100GE each, Fast tracking, on the same frequencies, with every … |   |   |   |   |   |   |   |   |   |
| •  CCI-N-7 (193.0125 THz) and CCI-N-8 (193.9375 THz) overlap channels still in the plan. Do not load before HMT releases them. |   |   |   |   |   |   |   |   |   |
| •  Apart from the two alternatives stated above, a change to any value on this sheet needs a reissued sheet. |   |   |   |   |   |   |   |   |   |
| 4. Acceptance |   |   |   |   |   |   |   |   |   |
|   | Name |   | Title |   | Signature |   | Date |   |   |
| Huron Meridian |   |   |   |   |   |   |   |   |   |
| Corvant |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue on cream = change me. Everything downstream follows. Black = formula. |   |   |   |   |   |   |   |
| Requirement (OT-REQ-0417 Rev C) |   |   |   |   |   |   |   |
| Aging allowance per span, dB | 1 | 4.3 |   |   |   |   |   |
| Minimum residual margin, dB | 2 | 4.5 |   |   |   |   |   |
| Lit spectrum for evaluation, THz | 4.8 | 4.1. Full C-band. Lower it to see a partly filled band |   |   |   |   |   |
| Line system (ED-OLS2-030 issue 9) |   |   |   |   |   |   |   |
| Maximum total output, dBm | 20 | Table 1. Hard limit |   |   |   |   |   |
| Preamplifier output, dBm per 75 GHz | 1 | Section 3. Fixed |   |   |   |   |   |
| Booster input, dBm per 75 GHz | -12 | Section 3 |   |   |   |   |   |
| Booster noise figure, dB | 6 | Table 1 |   |   |   |   |   |
| Booster gain minimum, dB | 10 | Table 1 |   |   |   |   |   |
| Booster gain maximum, dB | 20 | Table 1 |   |   |   |   |   |
| VGA-27 gain minimum, dB | 15 | Table 1 |   |   |   |   |   |
| VGA-27 gain maximum, dB | 27 | Table 1. Output falls by the shortfall above this |   |   |   |   |   |
| Launch target minimum, dBm per 75 GHz | -6 | Section 2 |   |   |   |   |   |
| Launch target maximum, dBm per 75 GHz | 6 | Section 2 |   |   |   |   |   |
| VGA-27 noise figure, worst channel (Table 2) |   |   |   |   |   |   |   |
| Gain, dB | 15 | 17 | 19 | 21 | 23 | 25 | 27 |
| Noise figure, dB | 7.6 | 6.7 | 5.9 | 5.4 | 5.1 | 5 | 5 |
| Line module (PD-CX4-011 issue 5) |   |   |   |   |   |   |   |
| Symbol rate, GBd | 64 | Section 1 |   |   |   |   |   |
| Slot width, GHz | 75 | Section 1 |   |   |   |   |   |
| Noise reference bandwidth, GHz | 12.5 | 0.1 nm |   |   |   |   |   |
| PDL and PMD penalty, dB | 0.5 | Section 2. Links up to 8 WSS passes, 12 ps |   |   |   |   |   |
| Line mode | Required OSNR, dB | Filter, 2 WSS | Filter, 4 WSS | Filter, 6 WSS | Filter, 8 WSS | Clients x100GE |   |
| 400G DP-16QAM | 21 | 0.2 | 0.4 | 0.6 | 0.9 | 4 |   |
| 300G DP-8QAM | 17.8 | 0.2 | 0.3 | 0.5 | 0.7 | 3 |   |
| 200G DP-QPSK | 13.7 | 0.1 | 0.2 | 0.3 | 0.5 | 2 |   |
| Tracking: Standard 0.05 Mrad/s, dB | 0 | Section 3 |   |   |   |   |   |
| Tracking: Fast 8 Mrad/s, dB | 1 |   |   |   |   |   |   |
| Route configuration |   |   |   |   |   |   |   |
| Item | South | North |   |   |   |   |   |
| WSS passes (add 1, express 2 each, drop 1) | 4 | 6 |   |   |   |   |   |
| Line mode selected (1 = 400G, 2 = 300G, 3 = 200G) | 1 | 3 |   |   |   |   |   |
| Tracking selected (1 = Standard, 2 = Fast) | 2 | 2 |   |   |   |   |   |
| Waves per route for 1.6T at that mode | 4 | 8 |   |   |   |   |   |
| Physics and calibration |   |   |   |   |   |   |   |
| Optical frequency, THz | 193.6 | Trial channel |   |   |   |   |   |
| Quantum noise floor h x f x B, dBm in 0.1 nm | -57.9493 | OSNR of one amplifier = input power - noise figure - this |   |   |   |   |   |
| Nonlinear index n2, m2/W x 1E-20 | 2.6 | Textbook value for silica |   |   |   |   |   |
| Effective-area factor (Aeff = k x pi/4 x MFD squared) | 0.95 | Textbook value. Not critical for South: the trial calibrates it out |   |   |   |   |   |
| Nonlinear noise calibration from trial, dB | -0.1954 | Trial\_fit tab |   |   |   |   |   |
| Nonlinear noise what-if, dB (0 = as calibrated) | 0 | Raise to test a pessimistic case |   |   |   |   |   |
| Re-spliced closure residual loss, dB | 0.1 | Assumed. Fleet median closure is 0.05 dB |   |   |   |   |   |
| Reading the sheet: OSNR ratio contributions are added as noise-to-signal ratios, then turned back into dB. |   |   |   |   |   |   |   |

**Sheet: Spans**

| Span data: from loss and fiber to design loss and nonlinear coefficient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per span and direction, in travel order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | Dir | Span | From | To | Fiber no. | Length km | CD 2016 ps/nm | D ps/nm/km | MFD um | Plant record says | Measurements say | Fiber loss OTDR dB/km | Worst month dB (4.2) | Repair gain dB | Repair on 1/0 |
| South | WB | S1 | Rouge | Sharon | 1 | 92.4 | 1546 | 16.7316 | 10.4 | G.652.D | Standard (G.652 type) | 0.2059 | 21.31 | 0 | 0 |
| South | WB | S2 | Sharon | Convis | 1 | 88.1 | 1481 | 16.8104 | 10.4 | G.652.D | Standard (G.652 type) | 0.2098 | 20.59 | 0 | 0 |
| South | WB | S3 | Convis | Oshtemo | 1 | 84.7 | 1412 | 16.6706 | 10.4 | G.652.D | Standard (G.652 type) | 0.2101 | 20.95 | 0.845 | 1 |
| South | WB | S4 | Oshtemo | Hagar | 1 | 79.6 | 1333 | 16.7462 | 10.4 | G.652.D | Standard (G.652 type) | 0.2165 | 19.11 | 0 | 0 |
| South | EB | S4 | Hagar | Oshtemo | 2 | 79.6 | 1342 | 16.8593 | 10.4 | G.652.D | Standard (G.652 type) | 0.2131 | 19.2 | 0 | 0 |
| South | EB | S3 | Oshtemo | Convis | 2 | 84.7 | 1428 | 16.8595 | 10.3 | G.652.D | Standard (G.652 type) | 0.2108 | 19.91 | 0 | 0 |
| South | EB | S2 | Convis | Sharon | 2 | 88.1 | 1480 | 16.7991 | 10.4 | G.652.D | Standard (G.652 type) | 0.2154 | 26.04 | 5.34 | 1 |
| South | EB | S1 | Sharon | Rouge | 2 | 92.4 | 1553 | 16.8074 | 10.4 | G.652.D | Standard (G.652 type) | 0.207 | 21.41 | 0 | 0 |
| North | WB | N1 | Rouge | Hadley | 1 | 90.3 | 1515 | 16.7774 | 10.4 | G.652.D | Standard (G.652 type) | 0.2249 | 22.495 | 0 | 0 |
| North | WB | N2 | Hadley | Corunna | 1 | 86.2 | 1450 | 16.8213 | 10.3 | G.652.D | Standard (G.652 type) | 0.2227 | 21.2 | 0 | 0 |
| North | WB | N3 | Corunna | Oneida | 1 | 88.8 | 400 | 4.5045 | 8.4 | G.652.D | Low-dispersion (G.655 type) | 0.2252 | 22.095 | 0 | 0 |
| North | WB | N4 | Oneida | Vergennes | 1 | 86.5 | 387 | 4.474 | 8.4 | G.652.D | Low-dispersion (G.655 type) | 0.2386 | 22.695 | 0 | 0 |
| North | WB | N5 | Vergennes | Trowbridge | 1 | 89.9 | 392 | 4.3604 | 8.4 | G.652.D | Low-dispersion (G.655 type) | 0.2319 | 22.81 | 0 | 0 |
| North | WB | N6 | Trowbridge | Hagar | 1 | 84.3 | 1420 | 16.8446 | 10.3 | G.652.D | Standard (G.652 type) | 0.2235 | 21.46 | 0.435 | 0 |
| North | EB | N6 | Hagar | Trowbridge | 2 | 84.3 | 1414 | 16.7734 | 10.4 | G.652.D | Standard (G.652 type) | 0.2251 | 21.015 | 0 | 0 |
| North | EB | N5 | Trowbridge | Vergennes | 2 | 89.9 | 396 | 4.4049 | 8.4 | G.652.D | Low-dispersion (G.655 type) | 0.2309 | 22.91 | 0 | 0 |
| North | EB | N4 | Vergennes | Oneida | 2 | 86.5 | 376 | 4.3468 | 8.4 | G.652.D | Low-dispersion (G.655 type) | 0.2347 | 22.585 | 0 | 0 |
| North | EB | N3 | Oneida | Corunna | 2 | 88.8 | 389 | 4.3806 | 8.5 | G.652.D | Low-dispersion (G.655 type) | 0.2258 | 21.99 | 0 | 0 |
| North | EB | N2 | Corunna | Hadley | 2 | 86.2 | 1453 | 16.8561 | 10.4 | G.652.D | Standard (G.652 type) | 0.2205 | 22.05 | 0.855 | 1 |
| North | EB | N1 | Hadley | Rouge | 2 | 90.3 | 1508 | 16.6999 | 10.4 | G.652.D | Standard (G.652 type) | 0.2244 | 22.41 | 0 | 0 |
| Fiber: N3, N4 and N5 are recorded as G.652.D. Their measured dispersion (about 4.5 ps/nm/km) and mode-field diameter (8.4 to 8.5 um) are those of low-dispersion G.655-type glass, and the cables date from 1999 and 2000. The record is wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N4 also holds 5.1 km of new cable (Nov 2025, WO 4460072), km 31.2 to 36.3 from Oneida. The OTDR shows equal and opposite one-way readings at both ends, so it is a different glass from the rest of N4. Its type is not recorded. It sits well away from both launch ends, where power is low, so N4 is … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nonlinear coefficient: Gaussian-noise model, centre channel, every slot carrying the same power density across the lit band. Spans add as noise power. Calibrated to the South trial. Power is taken at the amplifier port in both the trial and the model, so launch-side patch loss is inside the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Worst month for S2 EB (26.04 dB) plus 1.0 dB aging is 27.04 dB, above the 27 dB amplifier gain limit: as it stands S2 EB also fails 4.6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: South**

| South route: span by span, both directions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Launch targets in cream are the analysis inputs. Powers in dBm per 75 GHz at the amplifier port. OSNR in 0.1 nm (12.5 GHz). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Westbound: Rouge to Hagar, fiber 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | Launch amplifier | Type | Launch target | Cap from total output | Short-fall carried in | Launch delivered | Design loss dB | Into next amp dBm | Next amplifier | Type | Output required | Gain needed | Gain applied | Noise figure | Booster noise ratio |
| S1 | ROU-W-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 22.31 | -20.51 | SHA-W-ILA | ILA | 1.8 | 22.31 | 22.31 | 5.2035 | 0.0001 |
| S2 | SHA-W-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 21.59 | -19.79 | CVS-W-PRE | PRE | 1 | 20.79 | 20.79 | 5.4525 | 0 |
| S3 | CVS-W-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 21.105 | -19.305 | OSH-W-ILA | ILA | 1.8 | 21.105 | 21.105 | 5.3842 | 0.0001 |
| S4 | OSH-W-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 20.11 | -18.31 | HAG-W-PRE | PRE | 1 | 19.31 | 19.31 | 5.8225 | 0 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Sum | 0.0002 |
| Margin at Hagar |   |   | 400G | 300G | 200G |   |   |   |   |   |   |   |   |   |   |
| OSNR from amplifier noise |   |   | 26.5297 | 26.5297 | 26.5297 |   | Selected mode and profile |   |   |   |   |   |   |   |   |
| OSNR with nonlinear noise |   |   | 25.4495 | 25.4495 | 25.4495 |   | 400G DP-16QAM, Fast |   |   |   |   |   |   |   |   |
| Required OSNR |   |   | 21 | 17.8 | 13.7 |   | Margin, dB |   | 2.5495 |   |   |   |   |   |   |
| Filter penalty |   |   | 0.4 | 0.3 | 0.2 |   |   |   |   |   |   |   |   |   |   |
| PDL and PMD |   |   | 0.5 | 0.5 | 0.5 |   | Green = meets 2.0 dB. Red = does not. |   |   |   |   |   |   |   |   |
| Margin, Standard tracking |   |   | 3.5495 | 6.8495 | 11.0495 |   | A Standard-tracking margin is shown for reference only: Standard tracking fails 3.1 (see Random\_hits). |   |   |   |   |   |   |   |   |
| Fast tracking |   |   | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| Margin, Fast tracking |   |   | 2.5495 | 5.8495 | 10.0495 |   |   |   |   |   |   |   |   |   |   |
| Eastbound: Hagar to Rouge, fiber 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | Launch amplifier | Type | Launch target | Cap from total output | Short-fall carried in | Launch delivered | Design loss dB | Into next amp dBm | Next amplifier | Type | Output required | Gain needed | Gain applied | Noise figure | Booster noise ratio |
| S4 | HAG-E-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 20.2 | -18.4 | OSH-E-ILA | ILA | 1.8 | 20.2 | 20.2 | 5.6 | 0.0001 |
| S3 | OSH-E-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 20.91 | -19.11 | CVS-E-PRE | PRE | 1 | 20.11 | 20.11 | 5.6225 | 0 |
| S2 | CVS-E-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 21.7 | -19.9 | SHA-E-ILA | ILA | 1.8 | 21.7 | 21.7 | 5.295 | 0.0001 |
| S1 | SHA-E-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 22.41 | -20.61 | ROU-E-PRE | PRE | 1 | 21.61 | 21.61 | 5.3085 | 0 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Sum | 0.0002 |
| Margin at Rouge |   |   | 400G | 300G | 200G |   |   |   |   |   |   |   |   |   |   |
| OSNR from amplifier noise |   |   | 26.4999 | 26.4999 | 26.4999 |   | Selected mode and profile |   |   |   |   |   |   |   |   |
| OSNR with nonlinear noise |   |   | 25.4263 | 25.4263 | 25.4263 |   | 400G DP-16QAM, Fast |   |   |   |   |   |   |   |   |
| Required OSNR |   |   | 21 | 17.8 | 13.7 |   | Margin, dB |   | 2.5263 |   |   |   |   |   |   |
| Filter penalty |   |   | 0.4 | 0.3 | 0.2 |   |   |   |   |   |   |   |   |   |   |
| PDL and PMD |   |   | 0.5 | 0.5 | 0.5 |   | Green = meets 2.0 dB. Red = does not. |   |   |   |   |   |   |   |   |
| Margin, Standard tracking |   |   | 3.5263 | 6.8263 | 11.0263 |   | A Standard-tracking margin is shown for reference only: Standard tracking fails 3.1 (see Random\_hits). |   |   |   |   |   |   |   |   |
| Fast tracking |   |   | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| Margin, Fast tracking |   |   | 2.5263 | 5.8263 | 10.0263 |   |   |   |   |   |   |   |   |   |   |
| Dispersion and PMD, as tested in 2016 (module limits 40,000 ps/nm and 12 ps) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dir |   | Total CD ps/nm |   | Mean DGD ps |   | Check |   |   |   |   |   |   |   |   |   |
| WB |   | 5772 |   | 2.2971 |   | OK |   |   |   |   |   |   |   |   |   |
| EB |   | 5803 |   | 2.9846 |   | OK |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: North**

| North route: span by span, both directions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Launch targets in cream are the analysis inputs. Powers in dBm per 75 GHz at the amplifier port. OSNR in 0.1 nm (12.5 GHz). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Westbound: Rouge to Hagar, fiber 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | Launch amplifier | Type | Launch target | Cap from total output | Short-fall carried in | Launch delivered | Design loss dB | Into next amp dBm | Next amplifier | Type | Output required | Gain needed | Gain applied | Noise figure | Booster noise ratio |
| N1 | ROU-W-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 23.495 | -21.695 | HAD-W-ILA | ILA | 1.8 | 23.495 | 23.495 | 5.0752 | 0.0001 |
| N2 | HAD-W-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 22.2 | -20.4 | COR-W-PRE | PRE | 1 | 21.4 | 21.4 | 5.34 | 0 |
| N3 | COR-W-BST | BST | 0.2 | 1.9382 | 0 | 0.2 | 23.095 | -22.895 | ONE-W-ILA | ILA | 0.2 | 23.095 | 23.095 | 5.0953 | 0.0001 |
| N4 | ONE-W-ILA | ILA | 0.2 | 1.9382 | 0 | 0.2 | 23.695 | -23.495 | VER-W-PRE | PRE | 1 | 24.495 | 24.495 | 5.0252 | 0 |
| N5 | VER-W-BST | BST | 0.2 | 1.9382 | 0 | 0.2 | 23.81 | -23.61 | TRO-W-ILA | ILA | 1.8 | 25.41 | 25.41 | 5 | 0.0001 |
| N6 | TRO-W-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 22.46 | -20.66 | HAG-W-PRE | PRE | 1 | 21.66 | 21.66 | 5.301 | 0 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Sum | 0.0003 |
| Margin at Hagar |   |   | 400G | 300G | 200G |   |   |   |   |   |   |   |   |   |   |
| OSNR from amplifier noise |   |   | 22.5073 | 22.5073 | 22.5073 |   | Selected mode and profile |   |   |   |   |   |   |   |   |
| OSNR with nonlinear noise |   |   | 21.1695 | 21.1695 | 21.1695 |   | 200G DP-QPSK, Fast |   |   |   |   |   |   |   |   |
| Required OSNR |   |   | 21 | 17.8 | 13.7 |   | Margin, dB |   | 5.6695 |   |   |   |   |   |   |
| Filter penalty |   |   | 0.6 | 0.5 | 0.3 |   |   |   |   |   |   |   |   |   |   |
| PDL and PMD |   |   | 0.5 | 0.5 | 0.5 |   | Green = meets 2.0 dB. Red = does not. |   |   |   |   |   |   |   |   |
| Margin, Standard tracking |   |   | -0.9305 | 2.3695 | 6.6695 |   | A Standard-tracking margin is shown for reference only: Standard tracking fails 3.1 (see Random\_hits). |   |   |   |   |   |   |   |   |
| Fast tracking |   |   | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| Margin, Fast tracking |   |   | -1.9305 | 1.3695 | 5.6695 |   |   |   |   |   |   |   |   |   |   |
| Eastbound: Hagar to Rouge, fiber 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span | Launch amplifier | Type | Launch target | Cap from total output | Short-fall carried in | Launch delivered | Design loss dB | Into next amp dBm | Next amplifier | Type | Output required | Gain needed | Gain applied | Noise figure | Booster noise ratio |
| N6 | HAG-E-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 22.015 | -20.215 | TRO-E-ILA | ILA | 0.2 | 20.415 | 20.415 | 5.5462 | 0.0001 |
| N5 | TRO-E-ILA | ILA | 0.2 | 1.9382 | 0 | 0.2 | 23.91 | -23.71 | VER-E-PRE | PRE | 1 | 24.71 | 24.71 | 5.0145 | 0 |
| N4 | VER-E-BST | BST | 0.2 | 1.9382 | 0 | 0.2 | 23.585 | -23.385 | ONE-E-ILA | ILA | 0.2 | 23.585 | 23.585 | 5.0708 | 0.0001 |
| N3 | ONE-E-ILA | ILA | 0.2 | 1.9382 | 0 | 0.2 | 22.99 | -22.79 | COR-E-PRE | PRE | 1 | 23.79 | 23.79 | 5.0605 | 0 |
| N2 | COR-E-BST | BST | 1.8 | 1.9382 | 0 | 1.8 | 22.195 | -20.395 | HAD-E-ILA | ILA | 1.8 | 22.195 | 22.195 | 5.2207 | 0.0001 |
| N1 | HAD-E-ILA | ILA | 1.8 | 1.9382 | 0 | 1.8 | 23.41 | -21.61 | ROU-E-PRE | PRE | 1 | 22.61 | 22.61 | 5.1585 | 0 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Sum | 0.0003 |
| Margin at Rouge |   |   | 400G | 300G | 200G |   |   |   |   |   |   |   |   |   |   |
| OSNR from amplifier noise |   |   | 22.5566 | 22.5566 | 22.5566 |   | Selected mode and profile |   |   |   |   |   |   |   |   |
| OSNR with nonlinear noise |   |   | 21.2079 | 21.2079 | 21.2079 |   | 200G DP-QPSK, Fast |   |   |   |   |   |   |   |   |
| Required OSNR |   |   | 21 | 17.8 | 13.7 |   | Margin, dB |   | 5.7079 |   |   |   |   |   |   |
| Filter penalty |   |   | 0.6 | 0.5 | 0.3 |   |   |   |   |   |   |   |   |   |   |
| PDL and PMD |   |   | 0.5 | 0.5 | 0.5 |   | Green = meets 2.0 dB. Red = does not. |   |   |   |   |   |   |   |   |
| Margin, Standard tracking |   |   | -0.8921 | 2.4079 | 6.7079 |   | A Standard-tracking margin is shown for reference only: Standard tracking fails 3.1 (see Random\_hits). |   |   |   |   |   |   |   |   |
| Fast tracking |   |   | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| Margin, Fast tracking |   |   | -1.8921 | 1.4079 | 5.7079 |   |   |   |   |   |   |   |   |   |   |
| Dispersion and PMD, as tested in 2016 (module limits 40,000 ps/nm and 12 ps) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dir |   | Total CD ps/nm |   | Mean DGD ps |   | Check |   |   |   |   |   |   |   |   |   |
| WB |   | 5564 |   | 3.6892 |   | OK |   |   |   |   |   |   |   |   |   |
| EB |   | 5536 |   | 3.045 |   | OK |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Closures**

| Closure openings: what is really wrong, what each repair is worth, and the order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OTDR losses are the mean of the shots from both ends. A one-way reading is not a loss where the two glasses differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Real faults, ranked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closure | Span / fiber | km from A end | 1550 nm A to B | 1550 nm B to A | 1550 nm mean | 1625 nm mean | Worst month dB | Same, after repair | Type of fault | Gain in design loss dB | Repair on 1/0 | Margin before dB | Margin after dB | Finding |
| SC-S2-09 | S2 / 2 (EB) | 37.4 | 0.87 | 0.9 | 0.885 | 3.11 | 26.04 | 20.7 | Bend (tray) | 5.34 | 1 | 1.046 | 2.5263 | Worst fault on either route. Appeared the day after tray 2 was re-dressed (WO 4398127). 3.1 dB at 1625 nm. Grows each winter: 5.3 dB excess in January 2026 against 0.9 dB on the July trace. Not in CLA-26-118, which covered the WB fiber only. |
| SC-S3-12 | S3 / 1 (WB) | 52.8 | 0.95 | 0.94 | 0.945 | 0.945 | 20.95 | 20.105 | Splice | 0.845 | 1 | 2.4221 | 2.5495 | Same loss from both ends and at both wavelengths, all year: a bad splice. Corvant priority 1, confirmed. |
| SC-N2-13 | N2 / 2 (EB) | 61.9 | 0.21 | 0.34 | 0.275 | 1.045 | 22.05 | 21.195 | Bend (tray) | 0.855 | 1 | 5.6468 | 5.7079 | Four times the loss at 1625 nm, and a winter swing. The same signature S2 had in its first weeks, though stable so far. Not in CLA-26-118. |
| SC-N6-05 | N6 / 1 (WB) | 22.6 | 0.56 | 0.51 | 0.535 | 0.555 | 21.46 | 21.025 | Splice | 0.435 | 0 | 5.6695 | 5.6989 | Real but small, stable, worth about 0.03 dB of margin. Corvant priority 3. Leave until spring. |
| Margins are for that direction at the selected mode and tracking, before and after this one repair. Set "Repair on" to 0 to carry a fault through the whole workbook. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Not a fault: take off the list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closure | Span / fiber | km from A end | 1550 nm A to B | 1550 nm B to A | 1550 nm mean |   |   |   |   |   |   |   |   | Finding |
| SC-N4-07 | N4 / 1 (WB) | 31.2 | 0.62 | -0.39 | 0.115 |   |   |   |   |   |   |   |   | Corvant priority 2 (0.62 dB). Reads as a gain from the other end; true loss is about 0.1 dB. New cable of a different glass spliced in. |
| SC-N4-08 | N4 / 1 (WB) | 36.3 | -0.38 | 0.59 | 0.105 |   |   |   |   |   |   |   |   | Same effect. |
| SC-N4-07 | N4 / 2 (EB) | 31.2 | 0.64 | -0.39 | 0.125 |   |   |   |   |   |   |   |   | Same effect. |
| SC-N4-08 | N4 / 2 (EB) | 36.3 | -0.39 | 0.58 | 0.095 |   |   |   |   |   |   |   |   | Same effect. |
| Work order for the three openings (H. Alvarez) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LIVE FIBERS. Do not open any closure without an approved change window and release from the EMS and Protection owners (Actions 8). Opening 1 works on the fiber that carries every South wave toward Rouge. Opening 2 cuts every South wave toward Hagar, including EMS core B, relay pilots and dispatch … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Week of | Closure | Structure | Fiber | Distance |   | Access |   | Do |   |   | Close-out test |   | If it goes wrong |
| 1 | Sep 14 | SC-S2-09 | 345-08/111 | Fiber 2 (EB) | 37.4 km from Sharon, 50.7 km from Convis |   | Tracked lift |   | Re-dress tray 2. Remove the bend on fiber 2. Check fiber 1 and the two Parma drop fibers while open. |   |   | Both ends, both wavelengths. Mean at most 0.15 dB at 1550 nm, and 1625 nm within 0.1 dB of 1550 nm. |   | Use the October opening to go back. South 400G waits for this. If it is still not fixed by October 16, South runs 4 x 300G (1.2T), with SHA-E-ILA at +1.7, until it is. A failed test also triggers an order for four modules (Actions 12). |
| 2 | Sep 14 | SC-S3-12 | 345-41/156 | Fiber 1 (WB) | 52.8 km from Convis, 31.9 km from Oshtemo |   | Bucket truck |   | Cut out and re-splice fiber 1. All South traffic toward Hagar is down until the splice is made. |   |   | Both ends, both wavelengths. Mean at most 0.15 dB. |   | South still meets 2.0 dB without it. |
| 3 | Oct 12 | SC-N2-13 | 345-14/183 | Fiber 2 (EB) | 61.9 km from Hadley, 24.3 km from Corunna |   | Bucket truck |   | Re-dress the tray. Remove the bend on fiber 2. |   |   | As for opening 1. |   | North still meets 2.0 dB without it. First to give way if opening 1 needs a second visit. |
| After-repair loss. Bends: the loss of that fiber with the bend absent, plus the companion fiber's seasonal swing. Splices: measured loss less 0.10 dB for the new splice. OT-REQ-0417 4.2 does not say how to treat a span repaired inside the 24 months; crediting a verified repair is my reading (see … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working for the margin columns |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closure | Launch | Next out | Loss before | Loss after | Gain before | Gain after | NF before | NF after | Noise before | Noise after | Route total, unrepaired |   |   |   |
| SC-S2-09 | 1.8 | 1.8 | 27.04 | 21.7 | 27 | 21.7 | 5 | 5.295 | 0.0017 | 0.0005 | 0.004 |   |   |   |
| SC-S3-12 | 1.8 | 1.8 | 21.95 | 21.105 | 21.95 | 21.105 | 5.2575 | 5.3842 | 0.0006 | 0.0005 | 0.0029 |   |   |   |
| SC-N2-13 | 1.8 | 1.8 | 23.05 | 22.195 | 23.05 | 22.195 | 5.0975 | 5.2207 | 0.0007 | 0.0006 | 0.0077 |   |   |   |
| SC-N6-05 | 1.8 | 1 | 22.46 | 22.025 | 21.66 | 21.225 | 5.301 | 5.3662 | 0.0006 | 0.0006 | 0.0076 |   |   |   |

**Sheet: Sensitivity**

| Does the answer survive being wrong? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Margin in dB. Live. Requirement is 2.0 dB. |   |   |   |   |   |   |   |
| Case | South WB 400G | South EB 400G | North WB 300G | North EB 300G | North WB 200G | North EB 200G | Reading, as issued July 22 |
| Base case: settings as issued, three repairs done, Fast tracking | 2.5495 | 2.5263 | 1.3695 | 1.4079 | 5.6695 | 5.7079 | South runs 400G. North runs 200G. North at 300G is about 0.6 dB short. |
| Nonlinear noise 2 dB worse than calibrated | 2.0233 | 2.0028 | 0.7434 | 0.7778 | 5.0434 | 5.0778 | South stays at the line. No slack beyond this. |
| Nonlinear noise 2 dB better than calibrated | 2.9176 | 2.8923 | 1.8166 | 1.8583 | 6.1166 | 6.1583 | North 300G still falls short. |
| Amplifier noise 0.5 dB worse (or 0.5 dB more loss in every span) | 2.1547 | 2.131 | 0.9965 | 1.0358 | 5.2965 | 5.3358 | South stays above 2.0 dB. |
| No closure repairs | 2.4221 | 1.046 | 1.3695 | 1.3468 | 5.6695 | 5.6468 | South EB fails. This is why SC-S2-09 goes first. |
| Only SC-S2-09 repaired | 2.4221 | 2.5263 | 1.3695 | 1.3468 | 5.6695 | 5.6468 | All that is needed to pass. The other two add margin or stop a fault growing. |
| Standard tracking | 3.5495 | 3.5263 | 2.3695 | 2.4079 | 6.6695 | 6.7079 | North 300G would pass, and would drop on every direct lightning strike. It fails 3.1. |
| North launch left at today's +1.8 dBm into N3 to N5 | 2.5495 | 2.5263 | 0.9793 | 1.0222 | 5.2793 | 5.3222 | North 200G passes either way. The launch change is worth 0.4 dB and does not hold up November 2. |
| The nonlinear figures rest on one South trial of an isolated wave, extended to a full band and to the low-dispersion spans by theory. The North spans have never been trialed with CX-4. A +/-2 dB spread covers the error I would expect. Not modelled: power tilt across a full band, which the ROADMs … |   |   |   |   |   |   |   |
| Turn-up day against end of life: set aging to 0 and lit spectrum to 3.85 THz (today) on Inputs and North at 300G reads 2.0 dB. It would just pass on the day and drop to 1.4 dB as the band fills and the line ages. |   |   |   |   |   |   |   |
| Working for North launch left at today's level |   |   |   |   |   |   |   |
| Span and amplifier | Launch, today | Next out, today | Gain | Noise figure | Amp noise, today | Nonlinear, today | Change in noise ratio against the settings as analyzed |
| N3 WB, COR-W-BST | 1.8 | 1.8 | 23.095 | 5.0953 | 0.0007 | 0.0011 | 0.0003 |
| N4 WB, ONE-W-ILA | 1.8 | 1 | 22.895 | 5.1158 | 0.0008 | 0.0011 | 0.0002 |
| N5 WB, VER-W-BST | 1.8 | 1.8 | 23.81 | 5.0595 | 0.0008 | 0.0011 | 0.0002 |
| N6 EB, HAG-E-BST | 1.8 | 1.8 | 22.015 | 5.2477 | 0.0006 | 0.0001 | -0 |
| N5 EB, TRO-E-ILA | 1.8 | 1 | 23.11 | 5.0945 | 0.0008 | 0.0011 | 0.0002 |
| N4 EB, VER-E-BST | 1.8 | 1.8 | 23.585 | 5.0708 | 0.0008 | 0.0011 | 0.0002 |
| N3 EB, ONE-E-ILA | 1.8 | 1 | 22.19 | 5.2215 | 0.0007 | 0.0011 | 0.0003 |
| What the North launch change does to waves already in service |   |   |   |   |   |   |   |
| Change in dB from today's launch (Settings column G) to the sheet's (column H), at worst-month loss with no aging. Minus is worse. "OSNR read" is amplifier noise only, which is what an analyzer shows. "Total" adds nonlinear noise and is nearer to signal quality. |   |   |   |   |   |   |   |
| Lit spectrum today, THz | 3.85 |   |   |   |   |   |   |
| In-service waves | OSNR read WB | OSNR read EB | Total WB | Total EB | Reading |   |   |
| End to end: OT-N-01, 02, 06, 07, 11, 13 to 16, 18, and 62 tenant waves | -0.8037 | -0.8421 | 0.5318 | 0.5238 | OSNR read falls about 0.8 dB. Total improves. |   |   |
| Rouge - Vergennes: OT-N-09 | -0.7882 | -0.777 | 0.5364 | 0.5646 | As end to end. |   |   |
| Corunna - Vergennes: OT-N-08 | -1.4019 | -1.3885 | 0.7972 | 0.8382 | Largest drop: rides only the changed spans. |   |   |
| Vergennes - Hagar: OT-N-17, 21 | -0.8344 | -0.9698 | 0.5228 | 0.4436 | As end to end, within 0.2 dB. |   |   |
| Rouge - Corunna: OT-N-03, 04, 05 | 0 | 0 | 0 | 0 | Not touched. |   |   |
| Working: span and amplifier | Loss, no aging | Gain, today | Gain, sheet | Amp noise, today | Amp noise, sheet | Nonlinear, today | Nonlinear, sheet |
| N1 WB, ROU-W-BST | 22.495 | 22.495 | 22.495 | 0.0007 | 0.0007 | 0.0001 | 0.0001 |
| N2 WB, HAD-W-ILA | 21.2 | 20.4 | 20.4 | 0.0005 | 0.0005 | 0.0001 | 0.0001 |
| N3 WB, COR-W-BST | 22.095 | 22.095 | 22.095 | 0.0007 | 0.0009 | 0.0011 | 0.0005 |
| N4 WB, ONE-W-ILA | 22.695 | 21.895 | 23.495 | 0.0007 | 0.0009 | 0.001 | 0.0005 |
| N5 WB, VER-W-BST | 22.81 | 22.81 | 24.41 | 0.0008 | 0.001 | 0.0011 | 0.0005 |
| N6 WB, TRO-W-ILA | 21.46 | 20.66 | 20.66 | 0.0005 | 0.0005 | 0.0001 | 0.0001 |
| N6 EB, HAG-E-BST | 21.015 | 21.015 | 19.415 | 0.0006 | 0.0006 | 0.0001 | 0.0001 |
| N5 EB, TRO-E-ILA | 22.91 | 22.11 | 23.71 | 0.0007 | 0.001 | 0.0011 | 0.0005 |
| N4 EB, VER-E-BST | 22.585 | 22.585 | 22.585 | 0.0007 | 0.001 | 0.0011 | 0.0005 |
| N3 EB, ONE-E-ILA | 21.99 | 21.19 | 22.79 | 0.0006 | 0.0008 | 0.001 | 0.0005 |
| N2 EB, COR-E-BST | 21.195 | 21.195 | 21.195 | 0.0006 | 0.0006 | 0.0001 | 0.0001 |
| N1 EB, HAD-E-ILA | 22.41 | 21.61 | 21.61 | 0.0006 | 0.0006 | 0.0001 | 0.0001 |

**Sheet: Trial\_fit**

| South trial: calibration of the nonlinear model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corvant CLA-26-118 section 4. The trial gives the nonlinear coefficient of a single isolated wave on four spans. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Amplifier noise seen by the trial wave |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In-service waves held the line at today's target, +1.8 dBm per 75 GHz (0 dBm per 50 GHz channel), so amplifier gains did not change when the trial wave was moved. Its noise is fixed and its OSNR moves 1 dB per dB. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Span (WB) | Loss, June 10 to 22 median | Gain | Noise figure | Booster noise at 0 dBm | Next amp noise at 0 dBm | Own-channel NLI 1/mW2 |   |   |   |   |   |   |   |   |   |
| S1 | 21 | 21 | 5.4 | 0.0002 | 0.0007 | 0 |   |   |   |   |   |   |   |   |   |
| S2 | 20.32 | 19.52 | 5.77 | 0 | 0.0007 | 0 |   |   |   |   |   |   |   |   |   |
| S3 | 20.67 | 20.67 | 5.4825 | 0.0002 | 0.0007 | 0 |   |   |   |   |   |   |   |   |   |
| S4 | 18.84 | 18.04 | 6.284 | 0 | 0.0005 | 0 |   |   |   |   |   |   |   |   |   |
| Sum |   |   |   | 0.0003 | 0.0025 | 0.0001 |   |   |   |   |   |   |   |   |   |
| OSNR at +2 dBm | 27.4654 | Published noise figures. The trace with the trial laser off gives the same answer (OSNR\_check). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Module back-to-back curve (PD-CX4-011 section 4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OSNR dB | 19 | 20 | 20.5 | 21 | 21.5 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 30 | 32 | 35 |
| Pre-FEC BER | 0.0404 | 0.029 | 0.0242 | 0.02 | 0.0164 | 0.0133 | 0.0085 | 0.0053 | 0.0033 | 0.002 | 0.0012 | 0.0008 | 0.0003 | 0.0002 | 0.0001 |
| log10 BER | -1.3936 | -1.5376 | -1.6162 | -1.699 | -1.7852 | -1.8761 | -2.0696 | -2.2733 | -2.4855 | -2.7011 | -2.9136 | -3.1192 | -3.4921 | -3.7959 | -4.1158 |
| C. Fit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NLI fit |   | 0.0001 | 1/mW2, four spans, isolated wave. Least-squares value. Change it and watch the residuals. |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixed offset |   | 0.07 | dB. Implementation offset of the loaner pair. Least-squares value. |   |   |   |   |   |   |   |   |   |   |   |   |
| Calibration |   | -0.1954 | dB, fitted against Gaussian-noise theory. Within a few tenths of zero, so theory and trial agree. |   |   |   |   |   |   |   |   |   |   |   |   |
| Launch dBm | BER x1E-3 (Corvant) | OSNR read from curve | Predicted: amp noise only | Predicted: with NLI | Residual dB |   | Full band: amp noise + NLI\* |   |   |   |   |   |   |   |   |
| -1 | 4.51 | 24.3419 | 24.3954 | 24.3352 | -0.0068 |   | 24.1904 |   |   |   |   |   |   |   |   |
| 0 | 2.83 | 25.291 | 25.3954 | 25.276 | -0.015 |   | 24.9954 |   |   |   |   |   |   |   |   |
| 1 | 1.85 | 26.1491 | 26.3954 | 26.1603 | 0.0112 |   | 25.6309 |   |   |   |   |   |   |   |   |
| 2 | 1.26 | 26.9341 | 27.3954 | 26.9383 | 0.0043 |   | 25.9838 |   |   |   |   |   |   |   |   |
| 3 | 0.96 | 27.5064 | 28.3954 | 27.5267 | 0.0203 |   | 25.9247 |   |   |   |   |   |   |   |   |
| 4 | 0.84 | 27.7885 | 29.3954 | 27.8063 | 0.0177 |   | 25.3658 |   |   |   |   |   |   |   |   |
| 5 | 0.9 | 27.6428 | 30.3954 | 27.6502 | 0.0074 |   | 24.3199 |   |   |   |   |   |   |   |   |
| 6 | 1.24 | 26.9668 | 31.3954 | 26.9879 | 0.0211 |   | 22.8906 |   |   |   |   |   |   |   |   |
| 7 | 2.11 | 25.8821 | 32.3954 | 25.854 | -0.0281 |   | 21.2076 |   |   |   |   |   |   |   |   |
| 8 | 4.46 | 24.3647 | 33.3954 | 24.363 | -0.0017 |   | 19.3756 |   |   |   |   |   |   |   |   |
| RMS residual |   |   |   |   | 0.0156 |   |   |   |   |   |   |   |   |   |   |
| Best launch |   |   |   | 4.179 |   |   | 2.3818 |   |   |   |   |   |   |   |   |
| \* Same losses and amplifiers, band filled. The best launch falls by about 1.8 dB because each wave now also collects nonlinear noise from its neighbors. The trial wave had none within 1.6 THz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: OSNR\_check**

| Measured OSNR, re-read from the June 16 traces |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Why the reported figures are 3 to 5 dB high, and a check that the published noise figures are right. |   |   |   |   |   |   |
| A. South, trial wave at 193.600 THz, +2 dBm |   |   |   |   |   |   |
| Signal plus noise over the slot, dBm (trace A) | -19.4626 |   |   |   |   |   |
| Noise beside the slot, +/-60 GHz, dBm (trace A) | -50.2174 |   |   |   |   |   |
| Noise inside the slot, laser off, dBm (trace B) | -46.949 |   |   |   |   |   |
| OSNR the way it was reported, dB | 30.7329 |   |   |   |   |   |
| OSNR with the noise that is actually under the wave, dB | 27.4397 |   |   |   |   |   |
| Predicted from published noise figures, dB (Trial\_fit) | 27.4654 |   |   |   |   |   |
| The filters at Convis block unassigned spectrum. Noise beside the slot therefore comes only from the amplifiers after Convis, while the noise under the wave comes from all of them. |   |   |   |   |   |   |
| B. North, OT-N-07 at 192.000 THz (50 GHz channel, 0 dBm) |   |   |   |   |   |   |
| Signal plus noise over the slot, dBm (trace C) | -21.3454 |   |   |   |   |   |
| Noise beside the slot, +/-50 GHz, dBm | -48.7523 |   |   |   |   |   |
| Noise between adjacent occupied slots in block A, median of 14 gaps, dBm | -44.03 |   |   |   |   |   |
| OSNR the way it was reported, dB | 27.3753 |   |   |   |   |   |
| OSNR with the noise of all nine amplifier stages, dB | 22.59 |   |   |   |   |   |
| Prediction from published noise figures | N1 | N2 | N3 | N4 | N5 | N6 |
| Loss, June 10 to 22 median | 22.23 | 20.93 | 21.84 | 22.47 | 22.55 | 21.19 |
| Gain | 22.23 | 20.13 | 21.84 | 21.67 | 22.55 | 20.39 |
| Noise figure | 5.2155 | 5.6175 | 5.274 | 5.2995 | 5.1675 | 5.5525 |
| Noise ratio, amplifier after span | 0.0009 | 0.0007 | 0.0008 | 0.001 | 0.0009 | 0.0008 |
| Noise ratio, booster before span | 0.0002 | 0 | 0.0002 | 0 | 0.0002 | 0 |
| Predicted OSNR, dB | 22.5462 |   |   |   |   |   |
| Both routes agree with the published noise figures within about 0.2 dB once the noise is read in the right place. OT-REQ-0417 4.7 therefore stays on published data. |   |   |   |   |   |   |

**Sheet: Corvant\_compare**

| Where Corvant's margin goes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same route, same modules. The two calculations side by side. |   |   |   |   |   |   |   |
| dB | South: Corvant | South WB: ours | South EB: ours | North: Corvant | North WB: ours | North EB: ours | Why it differs |
| OSNR used | 30.7 | 26.5297 | 26.4999 | 27.3 | 22.5073 | 22.5566 | The reported OSNR reads the noise beside the wave, where filters had removed most of it (OSNR\_check). Ours is the noise under the wave at worst-month loss plus 1 dB per span. |
| Less nonlinear noise, full band | 0 | 1.0802 | 1.0736 | 0 | 1.3378 | 1.3487 | Not in the assessment. The trial wave had no near neighbors. |
| Less required OSNR at 400G | 21 | 21 | 21 | 21 | 21 | 21 | Same. |
| Less filter, PDL and PMD | 0.9 | 0.9 | 0.9 | 1.1 | 1.1 | 1.1 | Same. |
| Less aging allowance | 2 | 0 | 0 | 2 | 0 | 0 | Ours is inside the OSNR line, per span as 4.3 requires. |
| Less Fast tracking | 0 | 1 | 1 | 0 | 1 | 1 | Needed for 3.1. Standard tracking loses lock on direct lightning strikes. |
| Margin at 400G | 6.8 | 2.5495 | 2.5263 | 3.2 | -1.9305 | -1.8921 | South EB was not measured by Corvant. Ours assumes SC-S2-09 repaired. |
| What +4.0 dBm would do on North, westbound |   |   |   |   |   |   |   |
| Total output asked of each amplifier, full band, dBm | 22.0618 |   |   |   |   |   | Limit is +20.0 dBm. The amplifier turns every channel down together. |
| Same, with the 76 to 77 channels lit on North today, dBm | 21.104 |   |   |   |   |   | Over the limit on the day it is loaded, not only at full band. |
| Launch delivered, full band, dBm per 75 GHz | 1.9382 |   |   |   |   |   | So +4.0 cannot be reached. |
| At the delivered launch | N1 | N2 | N3 | N4 | N5 | N6 |   |
| Gain | 23.495 | 21.2618 | 23.095 | 22.7568 | 23.81 | 21.5218 |   |
| Noise figure | 5.0752 | 5.3607 | 5.0953 | 5.1365 | 5.0595 | 5.3217 |   |
| Amplifier noise ratio | 0.0008 | 0.0006 | 0.0008 | 0.0008 | 0.0009 | 0.0006 |   |
| Nonlinear noise ratio | 0.0002 | 0.0002 | 0.0012 | 0.0011 | 0.0012 | 0.0002 |   |
| OSNR with nonlinear noise, dB | 20.7175 |   |   |   |   |   |   |
| Margin at 400G, Standard tracking, dB | -1.3825 |   |   |   |   |   | Corvant reported +3.2 dB. |
| Margin at 400G, Fast tracking, dB | -2.3825 |   |   |   |   |   |   |

**Sheet: Random\_hits**

| Random hits: every event on OT-N-07 and OT-S-03 against the lightning log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Log times are UTC; lightning times are Eastern prevailing and were converted before matching. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wave | Events | Change work | Direct strike | Other |   |   | Most in any 12 months\* | Same, less strikes |   |   |   |   |   |   |   |
| OT-N-07 | 28 | 3 | 23 | 2 |   |   | 16 | 2 |   |   |   |   |   |   |   |
| OT-S-03 | 18 | 2 | 15 | 1 |   |   | 10 | 1 |   |   |   |   |   |   |   |
| \* Excludes approved change work. OT-REQ-0417 3.1 allows two. Of 913 logged strokes, 38 hit within 60 m of a line, all 48 kA or more, and all 38 dropped the wave on that route within 0.7 s. The other 875 landed 90 m or more away and dropped nothing. That is why many storms leave no mark. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receive power moved by no more than 0.1 dB in any of the 38, and the Q margin just before was normal. OT-S-03 has 3 dB more margin than OT-N-07 and still dropped on 15 of 15 direct strikes on its route. More light does not help: the receiver loses polarization lock, then takes 7 to 34 s to find it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start UTC | Wave | Route | Ends that saw it | Duration s | Rx power change dB | Q margin before dB | Cause | Span | Structure | Distance m | Current kA | Stroke to event s | Ticket / note | 12-month count | less strikes |
| 2024-07-10 17:29 | OT-N-07 | North | Both | 9 | 0 | 5.7 | Direct strike | N5 | 265 | 12 | -111.1 | 0.45 | INC closed - no fault found | 16 | 0 |
| 2024-07-12 20:21 | OT-N-07 | North | Both | 31.1 | 0 | 5.6 | Direct strike | N6 | 218 | 54 | -97.8 | 0.18 |   | 15 | 0 |
| 2024-07-14 17:37 | OT-S-03 | South | Both | 11.2 | 0 | 8.9 | Direct strike | S1 | 199 | 21 | -48.2 | 0.34 |   | 6 | 0 |
| 2024-07-15 18:37 | OT-N-07 | North | Both | 16.9 | 0 | 5.9 | Direct strike | N2 | 209 | 5 | -148.5 | 0.4 |   | 14 | 0 |
| 2024-07-26 23:07 | OT-N-07 | North | Hagar only | 24.2 | 0 | 5.8 | Direct strike | N6 | 124 | 23 | -83.9 | 0.06 |   | 14 | 0 |
| 2024-07-27 16:10 | OT-N-07 | North | Both | 24.2 | 0 | 5.6 | Direct strike | N5 | 49 | 37 | -102.8 | 0.37 | INC closed - no fault found | 13 | 0 |
| 2024-07-28 17:01 | OT-S-03 | South | Both | 7.4 | 0 | 8.9 | Direct strike | S1 | 155 | 38 | -68.6 | -0.04 |   | 6 | 0 |
| 2024-08-22 22:18 | OT-S-03 | South | Both | 8.4 | 0 | 9.1 | Direct strike | S1 | 57 | 26 | -131 | -0.24 |   | 6 | 0 |
| 2024-08-23 22:02 | OT-N-07 | North | Both | 16.1 | 0 | 5.8 | Direct strike | N4 | 224 | 36 | -134.9 | -0.44 | INC closed - no fault found | 14 | 0 |
| 2024-08-24 19:51 | OT-N-07 | North | Both | 28.2 | 0 | 5.7 | Direct strike | N1 | 232 | 58 | -59.4 | -0.56 |   | 13 | 0 |
| 2024-08-28 22:48 | OT-S-03 | South | Both | 16.7 | 0 | 8.8 | Direct strike | S3 | 67 | 39 | -140.2 | -0.45 |   | 5 | 0 |
| 2024-08-28 22:52 | OT-N-07 | North | Rouge only | 34.2 | -0.1 | 5.9 | Direct strike | N2 | 166 | 48 | -120.6 | -0.5 | INC closed - no fault found | 12 | 0 |
| 2024-10-08 13:44 | OT-N-07 | North | Rouge only | 210.3 | -3.8 | 5.9 | Change work |   |   |   |   |   | CHG-24-0931 ODF relabel Hagar | 0 | 0 |
| 2025-02-19 15:31 | OT-N-07 | North | Hagar only | 654.8 | -6.1 | 5.7 | Change work |   |   |   |   |   | CHG-25-0207 patch panel work Rouge | 0 | 0 |
| 2025-04-14 21:45 | OT-N-07 | North | Hagar only | 28.6 | 0 | 5.7 | Direct strike | N1 | 243 | 17 | -110.7 | -0.21 |   | 14 | 0 |
| 2025-05-05 19:51 | OT-S-03 | South | Both | 23.8 | 0 | 8.8 | Direct strike | S1 | 204 | 34 | -97.2 | -0.24 |   | 10 | 0 |
| 2025-05-06 15:48 | OT-N-07 | North | Both | 28.1 | 0 | 5.7 | Direct strike | N4 | 237 | 40 | -80.5 | -0.27 |   | 13 | 0 |
| 2025-05-16 22:02 | OT-N-07 | North | Rouge only | 16.2 | 0 | 5.9 | Direct strike | N3 | 243 | 47 | -50.4 | 0.36 |   | 12 | 0 |
| 2025-06-06 18:16 | OT-N-07 | North | Both | 31.6 | 0 | 5.8 | Direct strike | N2 | 107 | 20 | -114.7 | -0.52 | INC closed - cleared before test | 12 | 0 |
| 2025-06-10 14:05 | OT-S-03 | South | Both | 379.9 | -4.9 | 8.8 | Change work |   |   |   |   |   | CHG-25-0612 connector cleaning Hagar ODF | 0 | 0 |
| 2025-06-16 19:28 | OT-S-03 | South | Both | 22.5 | -0.1 | 8.9 | Direct strike | S3 | 6 | 38 | -158.2 | -0.32 |   | 10 | 0 |
| 2025-06-23 22:42 | OT-N-07 | North | Rouge only | 7.9 | 0 | 5.8 | Direct strike | N5 | 184 | 36 | -160.3 | 0.54 | INC closed - no fault found | 13 | 0 |
| 2025-07-04 18:05 | OT-N-07 | North | Both | 22.7 | 0 | 5.8 | Direct strike | N4 | 236 | 30 | -99 | 0.08 |   | 12 | 0 |
| 2025-07-04 19:25 | OT-N-07 | North | Both | 10.3 | 0 | 5.8 | Direct strike | N2 | 169 | 21 | -148.6 | 0.3 |   | 11 | 0 |
| 2025-07-07 17:35 | OT-N-07 | North | Both | 27.4 | 0 | 5.7 | Direct strike | N5 | 213 | 50 | -57.3 | -0.26 |   | 10 | 0 |
| 2025-07-17 22:09 | OT-S-03 | South | Both | 26 | 0 | 8.8 | Direct strike | S4 | 45 | 33 | -114.2 | 0.19 |   | 10 | 0 |
| 2025-07-20 23:12 | OT-N-07 | North | Rouge only | 31.7 | 0 | 5.7 | Direct strike | N2 | 25 | 35 | -119.5 | -0.09 |   | 9 | 0 |
| 2025-08-13 16:59 | OT-N-07 | North | Both | 9.8 | -0.1 | 5.9 | Direct strike | N1 | 11 | 50 | -63.6 | 0.26 |   | 8 | 0 |
| 2025-08-14 18:59 | OT-S-03 | South | Both | 31.1 | -0.1 | 8.9 | Direct strike | S1 | 186 | 46 | -65.6 | -0.09 |   | 9 | 0 |
| 2025-08-18 18:02 | OT-N-07 | North | Rouge only | 27.1 | 0 | 5.7 | Direct strike | N6 | 169 | 21 | -73.3 | -0.56 |   | 7 | 0 |
| 2025-08-27 12:58 | OT-N-07 | North | Hagar only | 325 | -4.1 | 6 | Change work |   |   |   |   |   | CHG-25-0799 Corunna ODF | 0 | 0 |
| 2025-09-06 19:17 | OT-S-03 | South | Both | 8.6 | 0 | 8.9 | Direct strike | S1 | 97 | 14 | -77.4 | -0.04 |   | 8 | 0 |
| 2025-09-18 22:56 | OT-S-03 | South | Both | 29.8 | 0.1 | 8.8 | Direct strike | S2 | 53 | 25 | -159.9 | 0.18 | INC closed - cleared before test | 7 | 0 |
| 2025-09-27 19:32 | OT-N-07 | North | Hagar only | 33.1 | 0 | 5.8 | Direct strike | N5 | 200 | 59 | -89.3 | -0.63 |   | 6 | 0 |
| 2025-11-14 09:12 | OT-N-07 | North | Both | 141300 | -38.2 | 5.7 | Cable down |   |   |   |   |   | INC-25-1180 OPGW down, str 94-97 line 345-22 | 5 | 2 |
| 2025-12-09 03:16 | OT-N-07 | North | Both | 92.4 | 0.1 | 5.7 | Equipment reset |   |   |   |   |   | INC-25-1266 Vergennes shelf controller reset | 4 | 1 |
| 2026-03-03 18:02 | OT-S-03 | South | Hagar only | 13.9 | 0 | 8.8 | Unexplained |   |   |   |   |   | INC-26-0188 no fault found. No stroke within 2 km of the South route in the 30 days before or after. | 6 | 1 |
| 2026-04-22 14:20 | OT-S-03 | South | Rouge only | 470.4 | -5.5 | 8.8 | Change work |   |   |   |   |   | CHG-26-0340 ODF work Rouge | 0 | 0 |
| 2026-04-23 15:45 | OT-S-03 | South | Rouge only | 30.3 | 0 | 8.8 | Direct strike | S2 | 143 | 52 | -98.8 | 0.05 |   | 5 | 0 |
| 2026-05-03 23:46 | OT-S-03 | South | Both | 23.8 | 0 | 8.9 | Direct strike | S4 | 74 | 24 | -92.5 | -0.23 |   | 4 | 0 |
| 2026-05-04 22:47 | OT-S-03 | South | Both | 31.1 | 0 | 8.9 | Direct strike | S2 | 236 | 59 | -162.5 | -0.34 |   | 3 | 0 |
| 2026-05-21 19:15 | OT-N-07 | North | Both | 26.3 | 0 | 5.8 | Direct strike | N3 | 258 | 50 | -73.1 | -0.49 | INC closed - no fault found | 3 | 0 |
| 2026-05-26 16:04 | OT-S-03 | South | Both | 10.9 | -0.1 | 8.9 | Direct strike | S1 | 91 | 21 | -156.4 | -0.67 | INC closed - cleared before test | 2 | 0 |
| 2026-06-10 22:26 | OT-N-07 | North | Both | 15.3 | 0 | 5.9 | Direct strike | N2 | 85 | 15 | -97.9 | -0.41 |   | 2 | 0 |
| 2026-06-14 23:40 | OT-N-07 | North | Both | 22.7 | 0 | 5.8 | Direct strike | N3 | 144 | 43 | -57.6 | 0.19 |   | 1 | 0 |
| 2026-06-18 15:59 | OT-S-03 | South | Both | 10.1 | -0.1 | 9 | Direct strike | S3 | 166 | 35 | -132.8 | -0.49 |   | 1 | 0 |

… (7 more sheets in the original file: Spectrum, Actions, Assumptions, Monthly\_loss, OTDR\_bidir, Daily\_loss, OSA\_raw)

## CCI-26\_memo\_Patterson.docx

[Open the file](output/CCI-26_memo_Patterson.docx) · Word document, 158 KB

**Memorandum**

**To** Harold Patterson

**From** Cheryl Carter, Manager, Optical Transport Engineering

**Date** July 22, 2026

**Subject** CCI-26: what Rouge to Hagar can carry on November 2

**Not both. On November 2 South can carry the full 1.6T. North can carry 800G, which is all of Tier 1 (control center traffic), and will reach 1.6T by December 18.** Until North gets there, Tier 2 (wholesale) runs on South alone and a South outage takes it down; Wholesale Services has to agree to that by July 31. South’s 1.6T depends on one splice closure being repaired in September, and on Eric Johnston accepting that repair under our requirement. If either falls through, South carries 1.2T on November 2: Tier 1 and half of Tier 2. North’s fiber cannot run 400G per wave for the life of the system. It needs eight waves at 200G instead of four at 400G, so we are eight modules short. I need your approval Thursday for up to \$136,800: \$91,200 for those eight, ordered Friday, and \$45,600 for four more, bought only if the South repair fails or is not accepted.

##### What each route can run

| **Route**         | **Waves** | **Margin, Rouge to Hagar** | **Margin, Hagar to Rouge**     | **November 2**               | **December 18**                                  |
|-------------------|-----------|----------------------------|--------------------------------|------------------------------|--------------------------------------------------|
| **South**, 345 km | 4 x 400G  | 2.5 dB                     | 2.5 dB (1.0 dB until repaired) | **1.6T** if the repair holds | **1.6T** if the repair holds; may be 1.2T if not |
| **North**, 526 km | 8 x 200G  | 5.7 dB                     | 5.7 dB                         | **800G** (4 waves)           | **1.6T** (8 waves)                               |

Margin is the signal quality left over at end of life: spectrum full, the worst month of the last two years, aging allowed for on every span. Our requirement is at least 2.0 dB, in the poorer direction. North at 300G would just pass on turn-up day, then drop to 1.4 dB as the line fills and ages. The full calculation, span by span in both directions, is held by Optical Transport Engineering.

(picture)

Left: dark bars are the rates we will run; red bars fail. South is shown after the repair. Right: monthly median loss of the two fibers in the same cable.

##### Why North is different

Three of North’s six spans (Corunna to Trowbridge) are an older low-dispersion fiber. In it, waves disturb each other at light levels that standard fiber tolerates, so we have to launch less light there, and less light means a lower rate. Our own plant record lists these spans as standard fiber, and Corvant relied on that record. The 2016 acceptance tests show otherwise. We are correcting the record.

##### What South depends on

A closure between Sharon and Convis has had a bend in fiber 2 since its tray was reworked in September 2024. The loss grows each winter and reached 5.3 dB above normal in January. With the bend, 400G from Hagar to Rouge has 1.0 dB of margin and fails. Homer Alvarez has three closure openings before November 2. They go in this order:

| **Opening**         | **Where**                                   | **What**                   | **Why**                                                                              |
|---------------------|---------------------------------------------|----------------------------|--------------------------------------------------------------------------------------|
| 1\. Week of Sept 14 | S2, 37.4 km from Sharon, fiber 2 (SC-S2-09) | Re-dress tray, remove bend | South cannot run 400G without it                                                     |
| 2\. Week of Sept 14 | S3, 52.8 km from Convis, fiber 1 (SC-S3-12) | Re-splice                  | Bad splice, 0.95 dB. Lifts South’s other direction                                   |
| 3\. Week of Oct 12  | N2, 61.9 km from Hadley, fiber 2 (SC-N2-13) | Re-dress tray, remove bend | Same kind of bend, still small. Goes back to opening 1 if that repair fails its test |

Two closures on Corvant’s list are left out. N4 at 31.2 km needs no work: it reads 0.62 dB from one end and a gain from the other because two kinds of glass meet there. The true loss is about 0.1 dB. N6 at 22.6 km is a real splice loss of 0.54 dB, but it is stable and worth only about 0.03 dB of margin, so it waits until spring.

All three openings are on fibers in service. Opening 2 cuts every South wave toward Hagar while the splice is made, control center and relay circuits included. No closure is opened without an approved work window.

**If the repair fails.** If opening 1 fails its test on September 18, we use the October opening to go back, and order four more modules that day (\$45,600) unless we already have them coming. If the bend is still there on October 16, South starts at 4 x 300G on the same modules. That is 1.2T with 4.3 dB of margin, with the amplifier at Sharon turned down 0.1 dB toward Rouge to keep it inside its gain limit. The other 400G of Tier 2 then has no route until North’s last four waves are up, and after that it has North only. The four extra modules would take South to 6 x 300G and 1.6T, but they would not be ready until about December 25. South could therefore still be at 1.2T after December 18, with one week to turn up two waves before the single-route period ends on January 1. That is tight.

**If the repair is not accepted.** Our requirement rates each span on its worst month in two years and does not say how to treat a span repaired since. If Eric rules that the old readings stand, South needs six waves at 300G and the order becomes 12 modules, \$136,800. South then starts at 1.2T and reaches 1.6T when the new modules are in. The order goes Friday either way, because North needs eight whatever he rules. If he has not ruled by then, we order 12. If he later accepts the repair, the extra four are spares, and cover if the repair fails.

##### Where our figures differ from Corvant’s

Corvant’s assessment shows 400G on both routes, with 6.8 dB of margin on South and 3.2 dB on North. Their trial and their published amplifier data are sound, and our analysis is built on both. The difference comes from five things:

- **Noise reading.** The noise was read beside the wave, where the route’s filters have already removed most of it. Under the wave it is 3.3 dB higher on South and 4.7 dB higher on North.

- **Full spectrum.** The trial wave had no close neighbors. With the spectrum full, waves disturb each other, which costs 1.1 to 1.3 dB and lowers the best launch level.

- **Amplifier limit.** With the spectrum full, the recommended +4.0 dBm would need 22.1 dBm from amplifiers limited to 20.0 dBm. We will run +1.8 dBm on standard fiber, which is today’s level, and +0.2 dBm into the three low-dispersion spans.

- **Lightning.** We need a receiver setting that costs 1.0 dB (next section).

- **Direction and record.** The assessment covered Rouge to Hagar only, and the South bend is on the other fiber. The fiber type was our error.

The North figures rest on calculation, since no CX-4 has been tried there. The conclusion holds if the wave-to-wave effect is 2 dB better or worse than we calculate. On South, 2 dB worse would use up all the spare margin. The signed settings sheet, sent to Corvant separately, replaces section 2 of the assessment, and we would welcome Corvant’s check of it.

##### The random hits are lightning, and more power will not fix them

In two years the two 100G waves had 39 drops with no known cause. Of these, 38 came within a second of lightning striking the line that carries the fiber. All 38 strikes within 60 m of a line caused a drop. The other 875 strokes in the log landed 90 m or more away and caused none, which is why many storms pass without a hit. One drop, on March 3, 2026, has no lightning near it and stays unexplained.

The pattern fits a strike twisting the polarization of the light faster than the receiver can follow. The receiver loses lock, and these drops lasted 7 to 34 seconds before it recovered. Received light changed by no more than 0.1 dB in any of them. South’s wave has 3 dB more margin than North’s and still dropped on every strike to its route. The remedy we expect to work is the module’s Fast tracking setting in place of the factory default. That rests on Corvant’s published tracking rate, which is 160 times faster. We have seen no test of it against a strike. We are asking Corvant to confirm in writing that it holds, and until then we should not call the hits solved. Our limit is two drops a year per wave; these waves have had as many as 16 in twelve months. The existing 100G waves will keep dropping until their traffic moves or they get a similar setting.

##### What we run until December 18

South carries both tiers. North carries Tier 1 on four waves, using modules already on order. Tier 2 has no second route. If the order goes in Friday, the extra modules arrive October 23 and are tested by October 30, a Friday. That leaves one weekend before November 2, so we are not promising that date. Our working date for the last four waves is November 13. December 18 allows for a late shipment. We are asking for a single-route period to January 1, so that a failed repair on South is covered too.

North’s first four waves do not have to wait for the lower launch. That change moves six amplifiers that also carry live control center, relay and leased waves, so it needs an approved change and notice to the tenants. The signal-to-noise reading (OSNR) on those waves will fall by about 0.8 dB, 1.4 dB on one of them, while calculated signal quality improves by about 0.5 dB. Each owner should check its own margin first. If it is not approved by October 16, the four waves start at today’s +1.8 dBm, with 5.3 dB of margin instead of 5.7.

##### What has to happen

| **What**                                                                                                                                                                                   | **Who**                                       | **By**                           |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|----------------------------------|
| Rule on whether the repaired South span can be credited. A refusal means 6 x 300G on South                                                                                                 | E. Johnston                                   | Thu, July 23                     |
| Approve the two-route plan and up to \$136,800 for modules                                                                                                                                 | H. Patterson                                  | Thu, July 23                     |
| Place the order: eight modules if the repair credit is accepted, 12 if it is refused or not yet ruled on (13 weeks from receipt; July 27 is the last day that could still meet November 2) | F. Lockhart                                   | Fri, July 24                     |
| Agree the Tier 2 single-route period, with January 1 as its end date, and the 1.2T case in which 400G of Tier 2 starts with no route                                                       | A. Lane                                       | Fri, July 31                     |
| Return signed settings to Corvant                                                                                                                                                          | C. Carter                                     | Fri, July 31                     |
| Confirm Fast tracking performance in writing                                                                                                                                               | B. Miller, Corvant                            | Fri, Aug 14                      |
| Get work windows approved for all three closures and for the North launch change, after checking the margin of each live wave; give tenants and wholesale customers notice                 | D. Santos, EMS and Protection owners, A. Lane | Mon, Aug 31                      |
| Clear two unused channels on North (needed for the last four waves)                                                                                                                        | D. Santos                                     | Mon, Aug 31                      |
| Repair closures 1 and 2, then closure 3                                                                                                                                                    | H. Alvarez                                    | Sept 18, Oct 16                  |
| If the first South repair failed and only eight modules were ordered: order four more, \$45,600, ready about December 25 for turn-up by January 1                                          | F. Lockhart                                   | Fri, Sept 18                     |
| If the first South repair failed: set South’s starting rate, 400G or 300G                                                                                                                  | C. Carter                                     | Fri, Oct 16                      |
| Turn up South, then the first four North waves                                                                                                                                             | Corvant, D. Santos                            | Oct 9, Oct 23                    |
| Turn up the last four North waves                                                                                                                                                          | Corvant, D. Santos                            | Nov 13 working, Dec 18 committed |
