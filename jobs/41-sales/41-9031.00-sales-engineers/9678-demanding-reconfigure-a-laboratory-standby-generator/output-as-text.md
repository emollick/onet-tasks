# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-26-0417\_RevC\_Configuration.xlsx

[Open the file](output/PS-26-0417_RevC_Configuration.xlsx) · Excel workbook, 213 KB

**Sheet: Summary**

| Rev C configuration, EG-1 and transfer switches |   |   |   |   |   |
|---|---|---|---|---|---|
| Tolliver &amp; Shaw Machinery Company, Power Systems Division. Quotation PS-26-0417 Rev C, April 21, 2026. Ashgrove Institute, Eckington Laboratory Building |   |   |   |   |   |
| Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Approved configuration (Brightwood): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |
| Recommended configuration |   |   |   |   |   |
| Generator | NV1250 + ALT-1 | 1,250 kW standby, 1,563 kVA, 105C rise alternator |   |   | Serves every load on E-701 R3 |
| Enclosure and tank | ENC-L3 + T-4500 | Level 3 enclosure, 4,500 gal tank, platform on breaker side (PLT-48) |   |   | 72 hours on the continuity plan |
| Breakers | CB-1600, TR-LSIA, CB2-600 | 1600 A to EMSB, 600 A to fire pump |   |   | Suits installed F-1 and F-2 |
| Transfer switches | Four, open transition | LS: TS-S-0260-4-B<br>LR: TS-H-0400-3<br>CR: TS-H-1000-4-B<br>OP: TS-D-0600-3 + LSR |   |   | ATS-OP is shed automatically at hour 4 |
| Left out | LBK-500 | Load bank not needed, over weight and over budget if kept |   |   | Monthly exercise sheet |
| Price | 732486 | Released in May 2026, increase included |   |   | Price sheet |
| Checks against every limit |   |   |   |   |   |
| Check | Rev C | Limit | Margin | Result | Limit from |
| Running load, percent of rating | 0.8452 | 0.85 | 0.0048 | OK | Spec 26 32 13, 2.1 A |
| Largest voltage dip at generator | 0.0858 | 0.2 | 0.1142 | OK | Spec 2.2 |
| Largest load step, kW (10% frequency dip) | 493.534 | 690 | 196.466 | OK | Spec 2.2, NV-AD-26 section 4 |
| Voltage drop at fire pump controller, starting | 0.1324 | 0.15 | 0.0176 | OK | NEC 695.7 |
| Usable fuel, gal, against 72 h plus reserve | 4050 | 3954.34 | 95.6566 | OK | COOP-07, NFPA 110 |
| Operating weight, lb | 95370 | 96500 | 1130 | OK | Structural letter |
| Length with clearances, in | 522 | 528 | 6 | OK | A-111 |
| Width with clearances, in | 174 | 210 | 36 | OK | A-111 |
| Height, in | 158 | 168 | 10 | OK | A-111 |
| CB1 handle above platform, in | 51 | 79 | 28 | OK | NEC 240.24, 404.8 |
| Noise at east property line, dBA | 58.528 | 60 | 1.472 | OK | Acoustic letter |
| CB1, A, against installed F-1 | 1600 | 1675 | 75 | OK | NEC 240.4 |
| Smallest transfer switch fault margin, kA | 0.8 | 0 | 0.8 | OK | Study Tables 3 and 5 |
| Transfer switch wall length, in | 160 | 170 | 10 | OK | Site notes, 9 April |
| Lightest monthly exercise, kW | 380.18 | 375 | 5.1802 | OK | NFPA 110, 30 percent |
| Price | 732486 | 750000 | 17514.3 | OK | Board authorization |
| Arrival, against crane permit | 2027-04-16 | 2027-04-24 | 8 | OK | Public space permit |
| Tightest margins: running load (6 kW left for growth), slab weight, the ATS-LR fault rating, the lightest monthly exercise and the delivery date. See open items 4, 8 and 11. |   |   |   |   |   |
| Rev C does not change F-1, F-2, the duct bank, EMSB, the fire pump controller or the slab. Four deviations are listed on the Deviations sheet for approval. |   |   |   |   |   |
| Blue figures are inputs copied from the project documents. Black figures are formulas. |   |   |   |   |   |

**Sheet: Loads**

| Running load, from E-701 R3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every rating, quantity and factor is from E-701 R3 dated 13 April 2026. Motor kW = hp x 0.746 x load factor / efficiency. Blue = input, black = formula |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Load | Switch | Qty inst. | Qty run | Rating each | Unit | Motor eff. | PF | Load factor | Starter | Season | Priority | Fire only | kW each | kW all installed |
| LS-1 | Egress and exit lighting, L1-L5, garage, stairs | ATS-LS | 1 | 1 | 31.5 | kW | - | 0.95 | 1 | - | All | P1 | N | 31.5 | 31.5 |
| LS-2 | Fire alarm, voice evac, FCC | ATS-LS | 1 | 1 | 6 | kW | - | 0.9 | 1 | - | All | P1 | N | 6 | 6 |
| LS-3 | Stair pressurization fans SPF-1, SPF-2 | ATS-LS | 2 | 2 | 15 | hp | 0.924 | 0.86 | 0.9 | DOL | All | P1 | Y | 10.8994 | 21.7987 |
| LS-4 | ERCES radio, genset battery charger, EPS room lighting | ATS-LS | 1 | 1 | 4.5 | kW | - | 0.9 | 1 | - | All | P1 | N | 4.5 | 4.5 |
| FP-1 | Electric fire pump, 1,500 gpm at 150 psi | ATS-FP | 1 | 1 | 200 | hp | 0.954 | 0.88 | 1 | DOL | All | P1 | Y | 156.394 | 156.394 |
| LR-1 | Smoke exhaust fans SEF-1, SEF-2 | ATS-LR | 2 | 2 | 30 | hp | 0.936 | 0.86 | 0.9 | DOL | All | P1 | Y | 21.5192 | 43.0385 |
| LR-2 | Passenger and service elevators EL-1 to EL-3 | ATS-LR | 3 | 2 | 40 | hp | 0.93 | 0.92 | 0.75 | VFD | All | P2 | N | 24.0645 | 72.1935 |
| LR-3 | Sewage ejectors SE-1, SE-2 | ATS-LR | 2 | 1 | 10 | hp | 0.917 | 0.85 | 0.85 | DOL | All | P2 | N | 6.9149 | 13.8299 |
| LR-4 | Elevator machine room split systems | ATS-LR | 2 | 2 | 4.2 | kW | - | 0.88 | 1 | DOL | All | P2 | N | 4.2 | 8.4 |
| CR-1 | Vivarium supply fans AHU-4, AHU-5 | ATS-CR | 2 | 2 | 60 | hp | 0.95 | 0.95 | 0.8 | VFD | All | P2 | N | 37.6926 | 75.3853 |
| CR-2 | Vivarium exhaust fans EF-1 to EF-3 | ATS-CR | 3 | 2 | 50 | hp | 0.945 | 0.95 | 0.85 | VFD | All | P2 | N | 33.5503 | 100.651 |
| CR-3 | Heating hot water pumps HWP-3, HWP-4 | ATS-CR | 2 | 1 | 20 | hp | 0.93 | 0.95 | 0.8 | VFD | All | P2 | N | 12.8344 | 25.6688 |
| CR-4 | Chilled water pumps CHP-5, CHP-6 | ATS-CR | 2 | 1 | 25 | hp | 0.936 | 0.95 | 0.8 | VFD | Summer | P2 | N | 15.9402 | 31.8803 |
| CR-5 | Vivarium chiller CH-3, 80 ton air cooled | ATS-CR | 1 | 1 | 92 | kW | - | 0.91 | 1 | VFD | Summer | P2 | N | 92 | 92 |
| CR-6 | Electric steam humidifiers HU-4, HU-5 | ATS-CR | 2 | 2 | 48 | kW | - | 1 | 1 | SCR | Winter | P2 | N | 48 | 96 |
| CR-7 | Ultra-low freezers, rooms 214 and 216 | ATS-CR | 36 | 36 | 0.9 | kW | - | 0.8 | 0.65 | DOL | All | P2 | N | 0.585 | 21.06 |
| CR-8 | Vivarium and procedure room lighting | ATS-CR | 1 | 1 | 22 | kW | - | 0.95 | 1 | - | All | P2 | N | 22 | 22 |
| CR-9 | UPS-1, 100 kVA, IT and BMS | ATS-CR | 1 | 1 | 88 | kW | - | 0.98 | 1 | UPS | All | P2 | N | 88 | 88 |
| CR-10 | Ventilated cage racks and automatic watering | ATS-CR | 1 | 1 | 14 | kW | - | 0.9 | 1 | - | All | P2 | N | 14 | 14 |
| CR-11 | Biosafety cabinets and bench receptacles | ATS-CR | 1 | 1 | 42 | kW | - | 0.9 | 0.7 | - | All | P2 | N | 29.4 | 29.4 |
| OP-1 | Central chillers CH-1, CH-2, 150 ton | ATS-OP | 2 | 1 | 146 | kW | - | 0.95 | 1 | VFD | Summer | P3 | N | 146 | 292 |
| OP-2 | Central chilled water pumps CHP-1, CHP-2 | ATS-OP | 2 | 1 | 30 | hp | 0.936 | 0.95 | 0.8 | VFD | Summer | P3 | N | 19.1282 | 38.2564 |
| OP-3 | Laboratory AHU-1 supply fan | ATS-OP | 1 | 1 | 75 | hp | 0.954 | 0.95 | 0.8 | VFD | All | P3 | N | 46.9182 | 46.9182 |
| OP-4 | Electric autoclaves AC-1, AC-2 | ATS-OP | 2 | 2 | 48 | kW | - | 1 | 0.6 | Contactor | All | P3 | N | 28.8 | 57.6 |
| OP-5 | Cage and rack washer | ATS-OP | 1 | 1 | 45 | kW | - | 0.95 | 0.5 | Contactor | All | P3 | N | 22.5 | 22.5 |
| OP-6 | Perimeter electric heat, L1 lobby and dock | ATS-OP | 1 | 1 | 40 | kW | - | 1 | 1 | Contactor | Winter | P3 | N | 40 | 40 |
|   | Total, all loads |   |   |   |   |   |   |   |   |   |   |   |   |   | 1450.97 |
| Summary by transfer switch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Group |   | Summer kW |   | Summer kvar |   | Summer kVA |   | Amps at 480 V | Winter kW |   |   |   |   |   |
|   | ATS-LS |   | 63.7987 |   | 28.3735 |   | 69.8236 |   | 83.9847 | 63.7987 |   |   |   |   |   |
|   | ATS-LR |   | 106.482 |   | 54.8597 |   | 119.784 |   | 144.077 | 106.482 |   |   |   |   |   |
|   | ATS-CR |   | 437.72 |   | 160.122 |   | 466.088 |   | 560.617 | 425.78 |   |   |   |   |   |
|   | ATS-OP |   | 292.146 |   | 77.0917 |   | 302.147 |   | 363.426 | 167.018 |   |   |   |   |   |
|   | Through CB1 to EMSB |   | 900.148 |   | 320.447 |   | 955.486 |   | 1149.27 | 763.08 |   |   |   |   |   |
|   | Fire pump through CB2 |   | 156.394 |   | 84.4126 |   | 177.721 |   | 213.765 | 156.394 |   |   |   |   |   |
|   | Total running load on EG-1 |   | 1056.54 |   | 404.859 |   | 1131.46 |   | 1360.93 | 919.474 |   |   |   |   |   |
| Set size |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | NV1250 standby rating, kW |   | 1250 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Worst season running load, kW |   | 1056.54 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Load as percent of rating, limit 85% |   | 0.8452 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Room left under 85%, kW |   | 5.9579 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Same load on NV1000, percent |   | 1.0565 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | All installed units, both seasons, kW |   | 1450.97 |   |   |   |   |   |   |   |   |   |   |   |   |
| Why not 1,500 kW: E-701 note 5 sizes on connected load. The installed total counts standby pumps, fans, the third elevator and the second central chiller, and adds winter loads to summer loads. Spec 2.1 B excludes redundant units and uses one season. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summer governs because the chillers outweigh the humidifiers and heat. DOL start kVA uses code G at 5.9 kVA per hp. For DOL loads given in kW, hp is taken as kW / 0.746. Transformer losses are not on E-701 and are not included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Steps and dips**

| Load steps, voltage dip and frequency dip |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Spec 26 32 13, 2.2 and 2.3. Method: NV-AD-26 sections 3 and 4. Fire pump feeder: study Table 7 |   |   |   |   |   |   |
| 1. Load steps on NV1250 with ALT-1 |   |   |   |   |   |   |
|   | ATS-LS | ATS-LR | ATS-CR | ATS-OP | Fire pump |   |
| When it is applied | 8.5 s, limit 10 s | At least 5 s after LS | At least 5 s after LR | At least 5 s after CR | On pressure, any time |   |
| Motors starting across the line, kVA | 177 | 479.434 | 256.247 | 0 | 1155.28 |   |
| Motor starting kW at 0.30 PF | 53.1 | 143.83 | 76.874 | 0 | 346.583 |   |
| Motor starting kvar | 168.847 | 457.351 | 244.444 | 0 | 1102.06 |   |
| Other loads in the step, running kW | 42 | 48.129 | 416.66 | 292.146 | 0 |   |
| Other loads, running kvar | 15.4389 | 20.5029 | 144.327 | 77.0917 | 0 |   |
| Step kW | 95.1 | 191.959 | 493.534 | 292.146 | 346.583 |   |
| Step kVA | 207.377 | 514.969 | 628.266 | 302.147 | 1155.28 |   |
| Voltage dip at generator terminals | 0.0162 | 0.0402 | 0.0491 | 0.0236 | 0.0858 |   |
| Limit, spec 2.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 |   |
| Frequency: block limit for 10% dip, kW | 690 | 690 | 690 | 690 | 690 |   |
| Result | OK | OK | OK | OK | OK |   |
| Worst case for each step: all direct-on-line motors in the group start together, including all 36 freezer compressors and the smoke control fans. NV-AD-26 has no point below 5%, so smaller dips are a straight line to zero. |   |   |   |   |   |   |
| 2. Fire pump start, voltage at the controller |   |   |   |   |   |   |
|   | ALT-0, 125C | ALT-1, 105C | ALT-2, 80C |   |   |   |
| Starting kVA, 1.732 x 460 V x 1,450 A | 1155.28 | 1155.28 | 1155.28 |   |   |   |
| Dip at generator terminals | 0.1265 | 0.0858 | 0.0753 |   |   |   |
| F-2 drop, V line to line = 1.732 x I x (R cos + X sin) x L | 22.3761 | 22.3761 | 22.3761 |   |   |   |
| F-2 drop as percent of 480 V | 0.0466 | 0.0466 | 0.0466 |   |   |   |
| Total drop at fire pump controller | 0.1731 | 0.1324 | 0.1219 |   |   |   |
| Limit, NEC 695.7, motor starting | 0.15 | 0.15 | 0.15 |   |   |   |
| Result | NO | OK | OK |   |   |   |
| ALT-0 passes the 20% generator limit in spec 2.2 but leaves the pump controller short of voltage once the installed 150 ft of F-2 is counted. ALT-1 fixes it with no change to F-2 or the controller. ALT-2 also passes but adds 10 in of length that the yard does not have and 2 more weeks. |   |   |   |   |   |   |
| 3. If the fire pump happens to start in the same 5 seconds as a transfer (information, not a spec case) |   |   |   |   |   |   |
| Coincident with | Step kW | Step kvar | Step kVA | Block limit, kW | Dip at generator | Dip at pump controller |
| ATS-LS | 441.683 | 1286.35 | 1360.07 | 690 | 0.1 | 0.1466 |
| ATS-LR, as transferred | 538.543 | 1579.92 | 1669.18 | 690 | 0.1196 | 0.1662 |
| ATS-CR, as transferred | 840.118 | 1490.84 | 1711.25 | 690 | 0.1222 | 0.1688 |
| ATS-OP | 638.73 | 1179.16 | 1341.04 | 690 | 0.0987 | 0.1453 |
| ATS-LR, SEF-1 and SEF-2 held back | 432.343 | 1242.22 | 1315.31 | 690 | 0.0969 | 0.1435 |
| ATS-CR, CH-3, CHP-5, AHU-4/5 held back, freezers staggered | 600.978 | 1190.25 | 1333.37 | 690 | 0.0982 | 0.1448 |
| The fire pump is not sequenced (spec 2.3). Red values are over 690 kW or over 15%. They clear if the building controls hold back CH-3, CHP-5, AHU-4 and AHU-5 for at least 5 s after ATS-CR transfers, hold back SEF-1 and SEF-2 after ATS-LR and start them one at a time, and stagger the freezer … |   |   |   |   |   |   |

**Sheet: Fuel**

| Fuel endurance, 72 hours |   |   |   |   |
|---|---|---|---|---|
| Load profile from COOP-07 sections 4.2 to 4.4. Consumption from NV-AD-26 section 2, straight line between points |   |   |   |   |
| 1. Fuel for 72 hours on the continuity plan |   |   |   |   |
|   | Hours 0 to 4 | Hours 4 to 72 | Total | Basis |
| What runs | P1, P2 and P3 | P1 and P2 |   | COOP-07 4.2. Fire pump and smoke control fans stand by, 4.3 |
| Summer load, kW | 835.311 | 543.164 |   | Loads sheet, no diversity credit, 4.3 |
| Percent of 1,250 kW | 0.6682 | 0.4345 |   |   |
| Consumption, gal per hour | 58.5926 | 40.2768 |   | NV-AD-26 section 2 |
| Hours | 4 | 68 | 72 |   |
| Fuel burned, gal | 234.37 | 2738.82 | 2973.19 |   |
| 2. Tank choice |   |   |   |   |
|   | T-3600 | T-4500 (offered) | T-6800 | Note |
| Nominal, gal | 3600 | 4500 | 6800 | Nominal T-3600 is also short of the reserve figure |
| Usable, gal | 3240 | 4050 | 6120 | After 95% fill stop and suction lift-off |
| Needed for 72 hours, gal | 2973.19 | 2973.19 | 2973.19 |   |
| Needed with the NFPA 110 reserve, gal | 3954.34 | 3954.34 | 3954.34 | 133 percent of the class quantity |
| Usable covers 72 hours with reserve | NO | OK | OK |   |
| Operating weight with this tank and one platform, lb | 86880 | 95370 | 117400 | Limit 96,500 lb |
| Overall height with ENC-L3, in | 151 | 158 | 176 | Limit 168 in |
| Weight and height within limits | OK | OK | NO |   |
| Hours at full load, 1,250 kW | 37.4566 | 46.8208 | 70.7514 | 72 h at full load needs 6,228 gal usable |
| 3. What the T-4500 gives |   |   |   |   |
| Case | Hours | Gallons |   |   |
| Continuity plan, hours until usable fuel is gone | 98.7353 | 4050 |   | P3 off at hour 4 |
| Same, if the outage starts with the tank at the 95% top-up point | 93.4282 | 3836.25 |   | COOP-07 4.3: topped up when below 95 percent of full |
| P3 never shed | 69.1214 | 4050 |   | Why the automatic shed matters |
| Full load, 1,250 kW | 46.8208 | 4050 |   |   |
| 72 hours at full load, gallons needed | 72 | 6228 |   | The request in the 15 April email |
| Extra fuel for 8 hours of fire pump running, gal | 8 | 79.6734 |   | NFPA 20 fire pump supply. Fits in the 4,500 gal tank on top of the 72 hour plan |
| 4. How P3 is shed |   |   |   |   |
| RLY-8 in the generator controller drives the LSR input on ATS-OP. ATS-OP (TS-D) moves to its center-off position. No one has to be in the building. |   |   |   |   |
| Relay 1: warning at 3 h 30 min, gives lab managers their 30 minutes. Relay 2: shed at 4 h. Relay 3: early shed on high kW. Relay 4: early shed on under-frequency. |   |   |   |   |
| Relays 2 to 4 latch. ATS-OP stays off on generator power until the duty engineer resets it by hand. The sequence goes in the shop drawings for Brightwood to approve. |   |   |   |   |

**Sheet: Weight and fit**

| Operating weight and fit in the yard |   |   |   |   |   |
|---|---|---|---|---|---|
| Limits: structural letter 24 March 2026 and A-111 Rev 2. Package data: NV-AD-26 sections 1, 3, 5 and 6 |   |   |   |   |   |
| 1. Operating weight |   |   |   |   |   |
| Item | Pounds |   |   |   | Source |
| NV1250 genset, dry | 24850 |   |   |   | Section 1 |
| Oil and coolant | 1420 |   |   |   | Section 1 |
| ALT-1 alternator, added | 2150 |   |   |   | Section 3 |
| ENC-L3 enclosure | 17900 |   |   |   | Section 5 |
| T-4500 tank, empty | 15200 |   |   |   | Section 6 |
| Fuel, 4,500 gal at 7.1 lb | 31950 |   |   |   | Section 6. Tank full to nominal, as the structural letter asks |
| PLT-48 platform, one side | 1900 |   |   |   | Section 6 |
| Load bank LBK-500 | 0 |   |   |   | Not offered. It would add 2,350 lb |
| Total operating weight | 95370 |   |   |   |   |
| Slab limit | 96500 |   |   |   | Structural letter. Firm |
| Margin | 1130 |   |   | OK | Breakers, batteries and isolators have no separate published weight. See open item 4 |
| With the Rev B load bank added | 97720 |   |   | NO | Over the slab limit |
| 2. Fit |   |   |   |   |   |
| Check | Needs | Has | Margin | Result | How |
| Length, in | 522 | 528 | 6 | OK | 414 enclosure + 72 intake end + 36 discharge end. The 6 in spare goes to the west end |
| Width, in | 174 | 210 | 36 | OK | 102 + 36 each side. Centered leaves 54 in each side |
| Side with platform, in | 48 | 54 | 6 | OK | 48 in deep platform in the 54 in side space |
| Working depth in front of CB1 and CB2, in | 42 | 48 | 6 | OK | Platform depth. NEC 110.26, masonry wall counts as grounded |
| Height above pad, in | 158 | 168 | 10 | OK | 34 tank + 124 enclosure. Stack outlet excepted by A-111 |
| CB1 handle above platform, in | 51 | 79 | 28 | OK | Platform is at base rail height |
| CB1 handle above pad if no platform, in | 85 | 79 | -6 | NO | Out of reach, so PLT-48 is required |
| Base rail length, ft (at least 28) | 28 | 34.5 | 6.5 | OK | Structural letter. Tank is cut to the enclosure footprint |
| Base rail width, ft (at least 8) | 8 | 8.5 | 0.5 | OK | Structural letter |
| Crane: two picks, tank first (15,200 lb), then genset, alternator, fluids and enclosure (46,320 lb), both straight onto the final footprint. Fuel goes in after the set is down. Nothing is braced to the screen walls. |   |   |   |   |   |
| 3. Layout |   |   |   |   |   |
| Platform is drawn on the south side. Norvane puts the breakers in the left wall at the intake end. The end and side must be matched to the F-1 and F-2 stub-ups, which A-111 does not show. The unit fits and meets the noise limit either way round. See open item 3. |   |   |   |   |   |

**Sheet: Noise**

| Noise at the east property line |   |   |   |
|---|---|---|---|
| Method and limit: Kingman Park Acoustics, 27 March 2026 |   |   |   |
|   | Intake end east (offered) | Discharge end east | Basis |
| Enclosure level at 23 ft, dBA | 64 | 64 | ENC-L3, free field, full load, tank fitted, stack upward |
| Enclosure face to inside of east wall, ft | 6 | 3 | Closest the unit can stand at that end |
| East wall to property line, ft | 55 | 55 | A-111 |
| Distance, nearest face to property line, ft | 61 | 58 |   |
| Distance correction, dB | -8.472 | -8.034 | 20 log (distance / 23 ft) |
| Facade reflection, dB | 3 | 3 | Acoustic letter |
| Level at property line, dBA | 58.528 | 58.966 | No credit for the screen wall |
| Limit during monthly exercise, dBA | 60 | 60 |   |
| Margin, dB | 1.472 | 1.034 |   |
| Result | OK | OK |   |
| Other enclosures for NV1250, each at its best position |   |   |   |
| Enclosure | Best distance, ft | Level, dBA | Result |
| NV1250 ENC-L1 | 68 | 68.5844 | NO |
| NV1250 ENC-L2 | 64 | 64.111 | NO |
| NV1250 ENC-L3 | 61.5 | 58.4571 | OK |
| Best position: discharge end 36 in from the west wall, all remaining length at the east end. Only Level 3 meets 60 dBA. The figures use full-load sound data, and the exercise runs at 30 to 45 percent load. Norvane's octave-band data goes to Kingman Park before shop drawings are approved, as their … |   |   |   |

**Sheet: Transfer switches**

| Transfer switch schedule |   |   |   |   |
|---|---|---|---|---|
| Spec 26 36 23. Fault current and clearing times: study of 6 March 2026, Tables 3 and 5. Ratings and widths: NV-AD-26 section 9 |   |   |   |   |
|   | ATS-LS | ATS-LR | ATS-CR | ATS-OP |
| Norvane code | TS-S-0260-4-B | TS-H-0400-3 | TS-H-1000-4-B | TS-D-0600-3 with LSR |
| Serves | Life safety | Legally required | Vivarium, freezers, IT | Central plant (P3) |
| Type | Open transition, in-phase | Open transition, short-time rated | Open transition, short-time rated | Delayed transition, center-off |
| Ampere rating | 260 | 400 | 1000 | 600 |
| Normal-source breaker trip, A | 200 | 400 | 800 | 600 |
| Summer running load, A | 83.9847 | 144.077 | 560.617 | 363.426 |
| Poles | 4, switched neutral | 3 (load is 3-wire) | 4, switched neutral | 3 (load is 3-wire) |
| Bypass-isolation (spec 2.4) | Yes | Not required | Yes | Not required |
| Normal-source breaker | MDP-3 ckt 2, molded case | MSB ckt 5, insulated case LSI | MSB ckt 3, insulated case LSI | MSB ckt 6, insulated case LSI |
| Breaker instantaneous trip | On | Off | Off | On |
| Available fault current, kA | 28.6 | 41.2 | 51.7 | 48.9 |
| X/R | 4.2 | 5.6 | 7 | 6.6 |
| Breaker total clearing time, s | 0.025 | 0.28 | 0.38 | 0.04 |
| Rating column that covers that time | Any breaker, 0.050 s | Short-time, 0.3 s | Short-time, 0.5 s | Any breaker, 0.050 s |
| Time covered, s | 0.05 | 0.3 | 0.5 | 0.05 |
| Switch rating in that column, kA | 35 | 42 | 65 | 50 |
| Margin, kA | 6.4 | 0.8 | 13.3 | 1.1 |
| Emergency side, 16.0 kA maximum, kA rating at 0.050 s | 35 | 65 | 85 | 50 |
| Result | OK | OK | OK | OK |
| Width, in | 30 | 34 | 60 | 36 |
| Lead time from release, weeks | 16 | 32 | 36 | 22 |
| Why not a cheaper switch | 150 A is below the 200 A trip setting | TS-S, 42 kA, is good for 0.050 s only. The breaker takes 0.28 s | TS-H 800 A is 50 kA at 0.5 s, below 51.7. Its 65 kA rating stops at 0.3 s, and the breaker takes 0.38 s | TS-S has no center-off position, so it cannot shed |
| Wall space |   |   |   |   |
| Four switches side by side, in | 160 |   |   |   |
| B104 north wall clear, in | 170 |   |   |   |
| Margin, in | 10 | OK |   |   |
| Closed transition (TS-C) is not offered. It has no short-time rating, so it cannot be used at ATS-LR or ATS-CR, and E-601 note 6 shows no connection in parallel with the utility. |   |   |   |   |
| ATS-LS and ATS-LR stay separate. NEC 700.5(D) allows an emergency transfer switch to feed emergency loads only. |   |   |   |   |
| Why 4 poles on LS and CR: both feed 277 V neutral loads. The neutral is grounded at MSB and again at EG-1. A solid neutral would join the two grounds and let ground-fault current bypass the 1,200 A ground-fault trip on the MSB main. |   |   |   |   |

**Sheet: Breakers and feeders**

| CB1, CB2 and the feeders already installed |   |   |   |   |
|---|---|---|---|---|
| F-1 and F-2 stay as built. Breakers are chosen to suit the wire in place |   |   |   |   |
| Check | Value | Limit | Result | Basis |
| CB1 rating against F-1 ampacity, A | 1600 | 1675 | OK | 5 sets of 400 kcmil Cu at 75 C = 1,675 A. Above 800 A the breaker may not exceed the wire (NEC 240.4(C)). Norvane would fit 2,000 A by default, so CB-1600 is ordered by code |
| Factory default CB-2000 on F-1, A | 2000 | 1675 | NO | Would leave the installed feeder unprotected |
| Running load through CB1, A | 1149.27 | 1600 | OK | CB1 is 100 percent rated. EMSB bus is 2,000 A |
| CB2 rating for the fire pump, A | 600 | 600 | OK | 250 percent of 240 A full-load current (NEC 695.4 and 430.52). Short-circuit trip only, set above the 1,450 A starting current |
| F-2 ampacity, A needed against A installed | 300 | 310 | OK | 125 percent of 240 A. One set of 350 kcmil Cu |
| F-2 running voltage drop at 115% load | 0.0087 | 0.05 | OK | NEC 695.7. Generator to controller only. Controller to motor is by others |
| CB1 ground fault: alarm, not trip |   |   |   |   |
| TR-LSIA is offered in place of the LSIG in spec 2.9 and on E-601. No EMSB feeder breaker is shown with ground-fault protection, so a ground fault on any one branch could trip CB1 and take life safety, legally required and vivarium loads down together. NEC 700.31 and Article 701 do not require … |   |   |   |   |
| Grounding |   |   |   |   |
| EG-1 stays a separately grounded source as E-601 and the study show. GND-1 bonds the neutral at the set, electrode GES-2. This works only with the 4-pole switches on ATS-LS and ATS-CR. |   |   |   |   |

**Sheet: Monthly exercise**

| Monthly exercise load and the load bank |   |   |   |   |
|---|---|---|---|---|
| Spec 26 32 13, 2.8: ATS-LS, LR and CR transfer. ATS-OP stays on normal power and fire alarm loads do not run |   |   |   |   |
| Case | Load, kW | Percent of 1,250 | Result | Basis |
| NFPA 110 minimum, 30 percent of nameplate | 375 | 0.3 |   | Monthly exercise rule |
| Summer exercise | 543.164 | 0.4345 | OK |   |
| Winter exercise | 531.224 | 0.425 | OK |   |
| Mild day, no chiller and no humidifiers | 435.224 | 0.3482 | OK | Humidifiers lock out above 55 F |
| Mild day, elevators and ejector also idle | 380.18 | 0.3041 | OK | Lowest case. These run on demand |
| Rev B, R2 load on NV1000 | 264 | 0.264 | NO | Rev B note. Needed 300 kW, so the load bank was carried |
| The R3 vivarium load now does the job of the load bank, so spec 2.8 does not call for one. LBK-500 would also put the package over the slab limit (Weight and fit) and over the board's \$750,000 (Price). |   |   |   |   |
| The lowest case clears the minimum by about 5 kW on scheduled load. Log kW at each exercise. If a month falls short, NFPA 110 allows a yearly test with a portable load bank instead. The acceptance test already uses a portable one. |   |   |   |   |

**Sheet: Price**

| Norvane codes and prices |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Norvane price book 2026 Issue 2. Net = list x multiplier x (1 + increase), rounded to the cent by line. US dollars, sales tax exempt |   |   |   |   |   |   |   |   |   |
|   | Class | Covers | Mult. | Incr. |   |   |   |   |   |
|   | G | Gensets, alternators, enclosures, tanks, breakers, accessories | 0.72 | 0.04 |   |   |   |   |   |
|   | A | Transfer switches and options | 0.7 | 0.03 |   |   |   |   |   |
|   | S | Services, freight, fuel. Net price | 1 | 0 |   |   |   |   |   |
| The increase applies to orders released on or after May 1, 2026. The board votes May 14, so it is included. |   |   |   |   |   |   |   |   |   |
| Line | Norvane code | Description | Qty | Class | List each | Multiplier | Increase | Net | Note |
| 1 | NV1250 | Diesel genset, 1,250 kW standby, 277/480 V, 60 Hz, 39 L V12, EPA Tier 2 stationary emergency | 1 | G | 398000 | 0.72 | 0.04 | 298022 |   |
| 2 | ALT-1 | Alternator, 105C rise, NV1250 | 1 | G | 31500 | 0.72 | 0.04 | 23587.2 | Fire pump starting voltage |
| 3 | ENC-L3 | Sound enclosure level 3, 64 dBA at 23 ft, NV1250 | 1 | G | 148000 | 0.72 | 0.04 | 110822 | 60 dBA at property line |
| 4 | T-4500 | UL 142 double-wall sub-base tank, 4,500 gal | 1 | G | 96000 | 0.72 | 0.04 | 71884.8 | 72 hours with reserve |
| 5 | PLT-48 | Service platform and stair, 48 in deep, breaker side | 1 | G | 14800 | 0.72 | 0.04 | 11082.2 | Breaker handle reach |
| 6 | CB-1600 | Output breaker CB1, 1600 A, 100% rated electronic trip | 1 | G | 11400 | 0.72 | 0.04 | 8536.32 | Order by code. Default is 2000 A |
| 7 | TR-LSIA | Trip unit functions LSI plus ground-fault alarm contact, no trip | 1 | G | 1650 | 0.72 | 0.04 | 1235.52 | Order by code. Default is LSIG |
| 8 | CB2-600 | Second output breaker CB2, 600 A, short-circuit trip only | 1 | G | 5900 | 0.72 | 0.04 | 4417.92 | Fire pump |
| 9 | CTL-9 | Digital genset controller, NFPA 110 Level 1 alarm set | 1 | G | 0 | 0.72 | 0.04 | 0 |   |
| 10 | RLY-8 | Eight programmable relay outputs (timer, kW or under-frequency) | 1 | G | 1900 | 0.72 | 0.04 | 1422.72 | Drives the ATS-OP shed |
| 11 | ANN-20 | Remote annunciator, 20 light, NFPA 110 Level 1 | 1 | G | 1450 | 0.72 | 0.04 | 1085.76 | Fire command center |
| 12 | ESR-1 | Remote emergency stop station, break glass | 1 | G | 380 | 0.72 | 0.04 | 284.54 | By the yard gate |
| 13 | CHG-20 | Battery charger, 20 A, NFPA 110 alarms | 1 | G | 1780 | 0.72 | 0.04 | 1332.86 |   |
| 14 | BH-125 | Jacket water heater with circulating pump, NV1250 | 1 | G | 2600 | 0.72 | 0.04 | 1946.88 |   |
| 15 | BAT-8D | Starting battery set with rack | 1 | G | 1740 | 0.72 | 0.04 | 1302.91 |   |
| 16 | VIS-125 | Spring vibration isolators, NV1250 | 1 | G | 4150 | 0.72 | 0.04 | 3107.52 |   |
| 17 | FLS-3 | Fuel level, low fuel and interstitial leak switches | 1 | G | 1240 | 0.72 | 0.04 | 928.51 |   |
| 18 | GND-1 | Neutral-to-ground bonding jumper, factory fitted, removable | 1 | G | 210 | 0.72 | 0.04 | 157.25 | Separately grounded source |
| 19 | TS-S-0260-4-B | ATS-LS: 260 A, 4-pole, open transition, bypass-isolation | 1 | A | 19100 | 0.7 | 0.03 | 13771.1 | 3-pole + 4-pole adder + bypass adder |
| 20 | TS-H-0400-3 | ATS-LR: 400 A, 3-pole, open transition, short-time rated | 1 | A | 21600 | 0.7 | 0.03 | 15573.6 |   |
| 21 | TS-H-1000-4-B | ATS-CR: 1000 A, 4-pole, open transition, short-time rated, bypass-isolation | 1 | A | 75600 | 0.7 | 0.03 | 54507.6 | 3-pole + 4-pole adder + bypass adder |
| 22 | TS-D-0600-3 | ATS-OP: 600 A, 3-pole, delayed transition with center-off | 1 | A | 16800 | 0.7 | 0.03 | 12112.8 |   |
| 23 | LSR | Load-shed input for ATS-OP | 1 | A | 850 | 0.7 | 0.03 | 612.85 |   |
| 24 | FRT-1250 | Freight, factory to Washington, DC, NV1250 | 1 | S | 21400 | 1 | 0 | 21400 |   |
| 25 | RIG-1250 | Crane, rigging and set, NV1250 | 1 | S | 27800 | 1 | 0 | 27800 | Saturday, April 24, 2027 |
| 26 | STU-1250 | Startup and NFPA 110 acceptance test, portable load bank included | 1 | S | 18900 | 1 | 0 | 18900 |   |
| 27 | STU-ATS | Transfer switch startup | 4 | S | 1450 | 1 | 0 | 5800 |   |
| 28 | TRN-1 | Operator training, half day | 1 | S | 2400 | 1 | 0 | 2400 |   |
| 29 | FUEL | First fill, No. 2 diesel, per gallon of nominal capacity | 4500 | S | 4.1 | 1 | 0 | 18450 |   |
| Total, Rev C |   |   |   |   |   |   |   | 732486 |   |
| Board authorization |   |   |   |   |   |   |   | 750000 |   |
| Under the authorization |   |   |   |   |   |   |   | 17514.3 |   |
| For information |   |   |   |   |   |   |   |   |   |
| Generator package, class G |   |   |   |   |   |   |   | 541158 |   |
| Transfer switches, class A |   |   |   |   |   |   |   | 96577.9 |   |
| Services and fuel, class S |   |   |   |   |   |   |   | 94750 |   |
| Rev B load bank LBK-500 at May prices, left out of Rev C |   |   |   |   |   |   |   | 34819.2 |   |
| Total if the load bank were kept |   |   |   |   |   |   |   | 767305 |   |
| Rev B total, January 28, 2026 |   |   |   |   |   |   |   | 490407 |   |
| Not in this price: permits, the housekeeping pad, wiring and conduit, the fire pump controller, street closure, changes to building controls, and code or utility filings. |   |   |   |   |   |   |   |   |   |

**Sheet: Deviations**

| Submittal list of deviations |   |   |   |   |   |
|---|---|---|---|---|---|
| Required by spec 26 32 13, 1.4 F and 1.5. Sections as amended by Addendum 2, 20 February 2026 |   |   |   |   |   |
| A. Deviations from the specification |   |   |   |   |   |
| No. | Section, paragraph | Spec asks | We offer | Reason | What has to follow |
| 1 | 26 32 13, 1.3<br>System class | NFPA 110 Level 1, Type 10. Class set by the Owner's endurance requirement. Owner's email of 15 April asks for 72 hours at full load. | Level 1, Type 10. 72 hours on the COOP-07 load profile, with P3 shed at hour 4. 4,500 gal nominal, 4,050 usable. At a steady 1,250 kW it lasts 46.8 hours. | 72 hours at full load needs 6,228 gal usable. The largest tank, T-6800, holds 6,120, and would put the package at 117,400 lb and 176 in against limits of 96,500 lb and 168 in. NFPA 110 defines class at rated load, so the load profile has to be stated. | Owner and Brightwood to accept COOP-07 section 4 as the written basis of class. |
| 2 | 26 32 13, 2.9<br>Breakers | Electronic trip on CB1 with LSIG functions. | CB-1600 with TR-LSIA. Long, short and instantaneous trip, with ground-fault alarm and no ground-fault trip. | CB1 feeds life safety. The feeder breakers below it are not shown with ground-fault protection, so one ground fault could trip the whole board. NEC 700.31 does not require the trip. 700.6(D) asks for indication. CB2 is not affected. Same price. | E-601: change CB1 note to LSIA. Wire the alarm to ANN-20 or the building controls. |
| 3 | 26 36 23, 2.2<br>Poles | 3-pole with solid neutral. | 4-pole with switched neutral on ATS-LS and ATS-CR. ATS-LR and ATS-OP stay 3-pole and need no neutral. | E-601 grounds the neutral at both MSB and EG-1. LS and CR feed 277 V loads. A solid neutral would tie the two grounds together and could defeat the ground-fault trip on the MSB main. Width and fault rating do not change. | E-601: change ATS-LS and ATS-CR from 3P to 4P. |
| 4 | 26 32 13, 2.6<br>Enclosure access | All service access within reach from the working surface. | One PLT-48 platform on the breaker side. The other side is served from pad level, where the base rail is 34 in up. | CB1 and CB2 handles would be 85 in above the pad without a platform, against a 79 in limit. A second platform would bring the package to 97,270 lb, over the slab limit. | Norvane door and service point heights for the side without a platform go in the shop drawings. |
| B. Where Rev C differs from the Owner's email of 15 April |   |   |   |   |   |
| No. | Item | Owner asked | We offer | Reason | Where shown |
| 1 | Set size | 1,500 kW if the first pass is right | 1,250 kW, with every R3 load served | Running load is 1,057 kW, 84.5 percent of 1,250 kW. A 1,500 kW set quiet enough for the property line is too long for the yard, too heavy and too late. | Loads, Changes and ruled out |
| 2 | Fuel | 72 hours at full load | 72 hours on the continuity plan | See deviation 1. | Fuel |
| 3 | Peak shaving and demand response | Closed-transition switches and whatever it takes | Open transition. Emergency and test use only | The set is certified as an emergency engine. 40 CFR 60.4211(f) bars peak shaving and demand response. The Tier 4 set that may do it does not fit the yard, the slab, the schedule or the budget. | Changes and ruled out |
| 4 | Transfer switches | Combine ATS-LS and ATS-LR | Four switches, 160 in on a 170 in wall | NEC 700.5(D). Emergency loads need their own transfer switch. | Transfer switches |
| 5 | Load bank | Keep it | Left out | No longer needed for the monthly exercise. Keeping it would break both the slab limit and the budget. | Monthly exercise, Weight and fit, Price |
| C. Drawing and study updates that follow |   |   |   |   |   |
| - E-601: CB1 1600 A LSIA. ATS-LS 260 A 4P, ATS-LR 400 A 3P, ATS-CR 1000 A 4P, ATS-OP 600 A 3P with center-off. Show the shed signal from EG-1 to ATS-OP. |   |   |   |   |   |
| - A-111: EG-1 outline 34'-6" x 8'-6" x 13'-2" high, end orientation, platform, and the F-1 and F-2 stub-ups. |   |   |   |   |   |
| - E-701 note 5: set size 1,250 kW. |   |   |   |   |   |
| - Study of 6 March: rerun with 1,563 kVA and the Rev C switches. The study used 1,875 kVA, so the 16.0 kA generator contribution should not go up if reactance is similar. |   |   |   |   |   |

**Sheet: Spec check**

| Paragraph by paragraph check |   |   |   |
|---|---|---|---|
| Every paragraph of the two sections, so nothing unlisted is left to find at submittal |   |   |   |
| Section, paragraph | Asks for | Rev C | Status |
| 26 32 13, 1.1 | One packaged set with tank, enclosure, breakers, controls | One package, EG-1 | Complies |
| 1.2 | Codes and references | Section numbers quoted here are from recent NEC and NFPA editions. Brightwood to confirm against the editions DC has adopted | To confirm |
| 1.3 | Level 1, Type 10, class by Owner | Level 1, Type 10. 72 hours on COOP-07 profile | Deviation 1 |
| 1.4 A to F | Submittals | A Price. B Loads, Steps and dips. C Weight and fit. D Noise. E Transfer switches. F Deviations | Complies |
| 1.5 | List every deviation | Deviations sheet, part A | Complies |
| 1.6 | Warranty, two years or 1,000 hours from acceptance | No exception taken. Norvane's written warranty to follow with the submittal | To confirm |
| 2.1 | 277/480 V, 0.8 PF, 104 F, 500 ft | Rating holds to 110 F with any enclosure and to 1,000 ft | Complies |
| 2.1 A, B | Running load 85 percent or less, worst season | 84.5 percent in summer with fire pump running | Complies |
| 2.2 | Dip 20 percent voltage, 10 percent frequency. ATS-LS within 10 s | See Steps and dips. Set ready in 8.5 s | Complies |
| 2.3 | Sequence LS, LR, CR, optional, 5 s apart | Set by transfer time delays on each switch | Complies |
| 2.4 | EPA certified diesel, heater, 20 A charger, batteries | Tier 2 emergency. BH-125, CHG-20, BAT-8D | Complies |
| 2.5 | Class H, PMG, 2/3 pitch, rise to suit starting | PMG and 105C rise confirmed. Class H and 2/3 pitch are not stated in NV-AD-26 | To confirm |
| 2.6 | Aluminum enclosure, 75 dBA at 23 ft or lower, access | 64 dBA at 23 ft. Aluminum is not stated in NV-AD-26 | To confirm |
| 2.6 | Service access within reach | Platform on breaker side only | Deviation 4 |
| 2.7 | UL 142 double wall, leak, overfill, low fuel | T-4500 with 95 percent fill stop, FLS-3 switches | Complies |
| 2.8 | Load bank where the exercise load is too light | At least 380 kW against 375 kW needed. Not required | Complies |
| 2.9 | CB1 to EMSB, LSIG. CB2 600 A to fire pump | CB-1600 with LSIA. CB2-600 | Deviation 2 |
| 2.10 | Controller, annunciator, remote stop | CTL-9, ANN-20, ESR-1 | Complies |
| 3.1 | Spring isolators, lifting points, crane pick | VIS-125. Lifting points and pick weights confirmed before shipment | Complies |
| 3.2 | Two-hour factory full-load test. Site test with portable bank | Site test is in STU-1250. The price book has no code for the factory test. No exception taken. Norvane to confirm in writing | To confirm |
| 3.3 | Half-day training | TRN-1 | Complies |
| 26 36 23, 2.1 | UL 1008, amps not below normal breaker trip | All four comply | Complies |
| 26 36 23, 2.2 | 3-pole, solid neutral | 4-pole on LS and CR | Deviation 3 |
| 26 36 23, 2.3 | Withstand rating suits fault and breaker | All four comply at the breaker's real clearing time | Complies |
| 26 36 23, 2.4 | Bypass on LS and CR | Both | Complies |
| 26 36 23, 2.5 | Adjustable delays, exerciser, sensing | No exception taken. Feature list goes in the shop drawings | To confirm |
| 26 36 23, 2.6 | Fire pump switch by others | Not in this package | Complies |
| 26 36 23, 2.7 | B104 north wall, submit widths | 160 in of 170 in. Order from door: LS, LR, CR, OP | Complies |
| 26 36 23, 3.1 | Startup by dealer, record transfer times | STU-ATS, four switches | Complies |

… (3 more sheets in the original file: Changes and ruled out, Schedule and open items, Source data)

## PS-26-0417\_RevC\_Letter\_Ashgrove.docx

[Open the file](output/PS-26-0417_RevC_Letter_Ashgrove.docx) · Word document, 39 KB

**Tolliver & Shaw Machinery Company**

Power Systems Division, Washington, DC

April 21, 2026

Folake Hawkins  
Director of Facilities  
Ashgrove Institute for Comparative Medicine

**Eckington Laboratory Building generator, quotation PS-26-0417 Rev C**

Dear Folake,

Rev C is one 1,250 kW generator with a 4,500-gallon tank and four new transfer switches, for \$732,485.70. That is \$17,514.30 under the board's \$750,000. It carries every load on Vikram's R3 schedule and runs your continuity plan for 72 hours without a fuel delivery. It uses the feeders, fire pump controller and slab exactly as they are built.

Your five points, in order:

**1. Vivarium, freezers and central plant: yes. 1,500 kW: no.** Everything you listed is on the generator. Vikram's first pass adds up all connected equipment, 1,451 kW, including standby pumps and fans, and counts winter and summer loads together. The most that can run at once, on a summer day with the fire pump on, is 1,057 kW. That is 84.5% of 1,250 kW, and the specification allows 85%. A 1,500 kW set quiet enough for your neighbors needs 48 ft 6 in of yard, and you have 44 ft. It would also miss the crane date. The 1,250 kW set is now full: about 6 kW is left for anything new.

**2. 72 hours: yes on your continuity plan, no at full load.** Full load for 72 hours takes 6,228 gallons. The largest tank we can get does not hold that much usable fuel, and it would be too tall for the yard and too heavy for the slab. You get 72 hours on your own plan, COOP-07, with the one-third reserve NFPA 110 asks for. Everything can run for the first four hours. Then the central plant group drops off, and life safety, the vivarium, freezers and IT keep running, about 98 hours in all on the hottest day. The generator controller makes that drop by itself, even if the building is empty, and the central plant stays off until your duty engineer resets it. The vivarium has its own chiller, so it stays cool.

**3. Peak shaving and demand response: no.** This engine is certified for emergency use. Federal rule 40 CFR 60.4211(f) does not allow it to run for peak shaving or demand response, and closed-transition switches would not change that. The version that is allowed to (Tier 4) adds about \$246,000, 14 weeks and more than 5 ft of length. It does not fit the yard, the slab, the crane date or the budget. You get standard open-transition switches and a generator for outages and testing. Your energy manager can still cut demand on hot afternoons by turning equipment down. The central plant group is up to 292 kW in summer, so please ask the demand response program whether it accepts load reduction without a generator.

**4. One switch for ATS-LS and ATS-LR: no.** The electrical code (NEC 700.5) requires life safety loads to have their own transfer switch. You get four switches that fit. Side by side they take 160 in of the 170 in of clear wall in B104.

**5. Load bank: no, you no longer need it.** Rev B had a load bank because the monthly test load was too light. With the new vivarium load, the lightest test is 380 kW against the 375 kW NFPA 110 asks for, so the building does that job. Keeping the load bank would put the package 1,220 lb over the slab limit and bring the price to \$767,304.90. If a monthly test ever falls short, a yearly test with a portable load bank covers it.

"Everything else as in Rev B" holds, except for these changes:

- **Quieter enclosure.** We predict 58.5 dBA at the east property line against the 60 dBA limit in the March acoustic letter. The Rev B enclosure would have been over it.

- **Larger alternator.** Rev B checked the fire pump start at the generator only. With the installed feeder counted, the pump controller would have seen too much voltage drop. Rev C keeps it at 13.2% against a 15% limit.

- **Stronger transfer switches.** Rev B was picked before Vikram's March fault study. ATS-LR and ATS-CR now match it. ATS-LS and ATS-CR also switch the neutral, because the building and the generator are each grounded.

- **Breakers.** The main breaker stays at 1,600 A to protect the feeder you have already installed. A ground fault sounds an alarm and does not shut off life safety. A platform puts the breaker handles within reach above the taller tank.

**Price and dates.** Norvane raises prices on May 1. Your board votes on May 14, so the increase is already in this price. The set takes about 48 weeks to reach Washington, and Norvane starts counting only from a signed order with an approved configuration. Signed on Friday, May 15, it arrives about April 16, 2027, eight days before your crane. An order after Friday, May 22 misses it, and the next crane date you were offered was late August.

**What we need.** To hold that date, we need the following by May 14:

- **Vikram:** approval of the configuration and the four deviations in the attached workbook, including COOP-07 as the basis for 72 hours.

- **Vikram:** two site checks. Where do the generator feeders come up in the yard? And how much clear depth is there in B104 between the switch fronts and EMSB? The site notes say 4 ft from the wall, and the code asks for 4 ft from the switch fronts.

- **Folake:** your agreement that the central plant drops off at hour 4, and your signature on May 15.

We will send Norvane's sound data to Kingman Park Acoustics for their confirmation in the same period. The attached workbook has every calculation, code and price.

Sincerely,

Heather Hill  
Tolliver & Shaw Machinery Company

Copy: Vikram James, Brightwood Engineering Group  
Attached: PS-26-0417 Rev C configuration workbook
