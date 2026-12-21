# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BL24\_Gen2\_light\_engine\_design.xlsx

[Open the file](output/BL24_Gen2_light_engine_design.xlsx) · Excel workbook, 1.7 MB

**Sheet: Summary**

| BL-24 Gen 2 light engine: design workbook |   |   |   |
|---|---|---|---|
| Rita Blanca Livestock Systems, Inc. \| PRS-0417 Revision C \| 2026-09-17 \| Calculated design, for prototype |   |   |   |
| Selected design |   |   |   |
| Item | Selection |   | Detail |
| LED | HO-3030G-50-70-R6, 648 pcs |   | Bodies 3.0 x 3.0 x 0.65 mm; 324 per board |
| Driver | TR-150-C105 |   | Set to 0.85 A; 70.8 mA per LED |
| Circuit | 12 strings of 54 |   | 6 strings on each board, all in parallel |
| LED board | 2 x BLD-20431 Rev A |   | Grid 54 x 6, pitch 10.0 x 19.6 mm |
| Results at 25 °C ambient, minimum flux bin |   |   |   |
| Quantity | Gen 2 (calculated) | Gen 1 (measured) | Requirement |
| Delivered flux, lm | 24062.6 | 24260 | R1: 24,000 to 25,500 |
| Input power at 277 V, W | 133.657 | 180.9 | Lowest that meets R1 to R10 |
| Efficacy at 277 V, lm/W | 180.032 | 134.107 | R2: 170 minimum |
| Efficacy at 120 V, lm/W | 175.918 | 131.5 | R2: 165 minimum |
| LED solder point, 45 °C, dust, °C | 62.0039 |   | R5: 85 maximum |
| L90 that may be reported, h | 60000 |   | R5: 60,000 minimum |
| Driver load | 0.8309 |   | R7: 60% to 90% |
| Cost per luminaire | 84.022 |   | R10: \$85.00 maximum |
| All requirements R1 to R10 | PASS |   | 26 of 26 checks pass; see Requirements |
| Lowest-power arrangement on Search sheet? | YES |   | 168 of 1461 arrangements searched meet everything |
| Where the margin is thin |   |   |   |
| Flux: 63 lm above the minimum at the bottom of the flux bin. This follows from asking for the lowest input power. One 10 mA step adds about 270 lm and 1.6 W (Set current sheet). |   |   |   |
| Cost: \$0.98 under the target. |   |   |   |
| Life: the calculated L90 is 99,868 h, but with 10,000 h of LM-80 data no more than 60,000 h may be reported. R5 is met exactly. |   |   |   |
| Assumptions |   |   |   |
| - Life case L90 is interpolated between the 55 °C and 85 °C LM-80 sets by the TM-21 Arrhenius method. |   |   |   |
| - Cold start voltage: the bin spread at the test current (VF maximum less typical) is taken to hold at the drive current. |   |   |   |
| - Housing pad temperature is the mean of TC1 to TC6, as reported in TH-26-044. The hottest point was up to 0.8 °C above the mean. |   |   |   |
| - Driver data are catalog values at 50 °C case. The Gen 1 driver case ran at 58 °C; the Gen 2 case is to be checked on the prototype. |   |   |   |
| - The LED price is for the 3,000,000 to 5,999,999 tier, on 8,400 luminaires per year and no scrap. |   |   |   |
| Sheets |   |   |   |
| Operating point | Selected design, step by step. Blue cells may be changed |   |   |
| Requirements | Each PRS-0417 item with limit, result and margin |   |   |
| BOM | Costed bill of materials |   |   |
| Comparison | LEDs and drivers compared; ten best arrangements |   |   |
| Set current | Effect of each 10 mA driver step |   |   |
| Layout | LED grid, positions and keepout clearances |   |   |
| Search | All arrangements searched |   |   |
| Inputs, LED data, Driver data, Thermal data, Pricing | Source values (blue) with document references |   |   |

**Sheet: Operating point**

| Operating point of the selected design |   |   |   |   |   |
|---|---|---|---|---|---|
| Change the blue cells to try another arrangement; every sheet except the LED positions follows. Per luminaire unless marked. |   |   |   |   |   |
| 1. Design choice |   |   |   |   |   |
| LED order code | HO-3030G-50-70-R6 |   |   |   |   |
| Driver model | TR-150-C105 |   |   |   |   |
| LEDs in series per string | 54 |   |   |   |   |
| Strings per luminaire | 12 |   |   |   |   |
| Driver set current, A | 0.85 |   |   |   |   |
| LED no. / driver no. in data sheets | 1 | 1 |   |   |   |
| LEDs per luminaire | 648 |   |   |   |   |
| LEDs per board / strings per board | 324 | 6 |   |   |   |
| LED current, mA | 70.8333 |   |   |   |   |
| Same as the lowest-power arrangement on the Search sheet? | YES |   |   |   |   |
| 2. LED values at the drive current (bin test Tj) |   |   |   |   |   |
| Relative flux at IF | 1.0856 |   |   |   |   |
| LED flux at IF, minimum of bin, lm | 42.3367 |   |   |   |   |
| VF typical at IF, V | 2.7317 |   |   |   |   |
| 3. Rating case: 25 °C ambient, clean housing (R1, R2) |   |   |   |   |   |
| Quantity | Start | Pass 1 | Pass 2 | Pass 3 | Pass 4 |
| Junction temperature Tj, °C | 40 | 37.6235 | 37.6172 | 37.6172 | 37.6172 |
| Relative flux at Tj |   | 0.988 | 0.9899 | 0.9899 | 0.9899 |
| Flux per LED, lm |   | 41.8286 | 41.9091 | 41.9093 | 41.9093 |
| VF per LED, V |   | 2.7122 | 2.7153 | 2.7153 | 2.7153 |
| Heat per LED = VF x IF - flux / 318, W |   | 0.0606 | 0.0605 | 0.0605 | 0.0605 |
| Total LED heat, both boards, W |   | 39.2528 | 39.2305 | 39.2305 | 39.2305 |
| Housing pad temperature, °C |   | 36.8057 | 36.7999 | 36.7999 | 36.7999 |
| LED solder point temperature, °C |   | 37.1692 | 37.1632 | 37.1632 | 37.1632 |
| 4. Life case: 45 °C ambient, dust-loaded housing (R5) |   |   |   |   |   |
| Quantity | Start | Pass 1 | Pass 2 | Pass 3 | Pass 4 |
| Junction temperature Tj, °C | 40 | 62.295 | 62.4618 | 62.4632 | 62.4632 |
| Relative flux at Tj |   | 0.988 | 0.9676 | 0.9674 | 0.9674 |
| Flux per LED, lm |   | 41.8286 | 40.9637 | 40.957 | 40.9569 |
| VF per LED, V |   | 2.7122 | 2.6832 | 2.683 | 2.683 |
| Heat per LED = VF x IF - flux / 318, W |   | 0.0606 | 0.0612 | 0.0612 | 0.0612 |
| Total LED heat, both boards, W |   | 39.2528 | 39.685 | 39.6887 | 39.6887 |
| Housing pad temperature, °C |   | 61.4773 | 61.635 | 61.6364 | 61.6364 |
| LED solder point temperature, °C |   | 61.8407 | 62.0025 | 62.0039 | 62.0039 |
| 5. Luminaire, rating case |   |   |   |   |   |
| Quantity | 277 V AC | 120 V AC |   |   |   |
| LED flux, both boards, lm | 27157.2 | 27157.2 |   |   |   |
| Delivered flux through tray and cover, lm | 24062.6 | 24062.6 |   |   |   |
| String voltage, V DC | 146.624 | 146.624 |   |   |   |
| Driver output, W | 124.631 | 124.631 |   |   |   |
| Driver load, of rated output | 0.8309 | 0.8309 |   |   |   |
| Driver efficiency at this load, % | 93.2463 | 91.1154 |   |   |   |
| Input power, W | 133.657 | 136.783 |   |   |   |
| Efficacy, lm/W | 180.032 | 175.918 |   |   |   |
| Power factor | 0.9602 | 0.9849 |   |   |   |
| THD, % | 9.3685 | 6.7302 |   |   |   |
| LED board efficacy (LED flux / LED power), lm/W | 217.902 | 217.902 |   |   |   |
| 6. Voltage range and life |   |   |   |   |   |
| Cold start at -30 °C, maximum bin voltage, V | 156.771 | VF max - VF typ of the bin added at the drive current; LEDs at -30 °C |   |   |   |
| Lowest voltage: 45 °C, dust, minimum bin voltage, V | 138.4 | Life case junction temperature |   |   |   |
| Driver load at cold start voltage, of rated output | 0.8884 | Highest output the driver sees |   |   |   |
| LED solder point, life case, °C | 62.0039 |   |   |   |   |
| Decay rate at that temperature, 1/h | 0 | TM-21 Arrhenius interpolation between 55 and 85 °C |   |   |   |
| L90 calculated, h | 99868 |   |   |   |   |
| L90 that may be reported (6x test duration), h | 60000 | Limited by the 10,000 h LM-80 data, not by the LED |   |   |   |
| Flux if every LED is at the top of its bin, lm | 25296.6 | Must also stay under the R1 maximum |   |   |   |
| Input power saved against Gen 1, W | 47.2426 |   |   |   |   |

**Sheet: Requirements**

| Standing against PRS-0417 Revision C |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live from the Operating point, Layout and BOM sheets. |   |   |   |   |   |   |   |
| No. | Requirement | Limit | Result | Unit | Margin | Status | Basis |
| R1 | Delivered flux, minimum | 24000 | 24062.6 | lm | 62.6288 | PASS | Minimum of flux bin, 25 °C, clean housing, through cover and tray |
| R1 | Delivered flux, maximum | 25500 | 24062.6 | lm | 1437.37 | PASS | Top-of-bin LEDs would give 25,297 lm |
| R2 | Efficacy at 277 V, minimum | 170 | 180.032 | lm/W | 10.0321 | PASS | Driver efficiency at the actual load |
| R2 | Efficacy at 120 V, minimum | 165 | 175.918 | lm/W | 10.918 | PASS | Driver efficiency at the actual load |
| R3 | Color temperature, nominal | 5000 | 5000 | K | 0 | PASS | Data sheet. The Gen 1 cover moved CCT by only -34 K (PTL-26-0318) |
| R3 | CRI, minimum | 70 | 70 | Ra | 0 | PASS | Data sheet minimum |
| R4 | Cold start voltage at -30 °C, maximum | 214 | 156.771 | V DC | 57.229 | PASS | Maximum bin voltage, LEDs at -30 °C |
| R4 | Lowest string voltage, hot, minimum | 72 | 138.4 | V DC | 66.4001 | PASS | 45 °C, dust, minimum bin voltage |
| R5 | L90 by TM-21, minimum | 60000 | 60000 | h | 0 | PASS | Calculated 99,868 h; claim is capped at 6 x 10,000 h, so margin on paper is nil |
| R5 | LED solder point, life case, maximum | 85 | 62.0039 | °C | 22.9961 | PASS | 45 °C ambient, dust-loaded housing |
| R5 | LED current against LM-80 test current | 150 | 70.8333 | mA | 79.1667 | PASS | LM-80 run current |
| R6 | Flux maintenance after H2S 15 ppm, minimum | 0.95 | 0.972 |   | 0.022 | PASS | 15 ppm, 40 °C / 90 % RH, 336 h (not the milder 10 ppm test) |
| R7 | Driver load, minimum | 0.6 | 0.8309 | of rated | 0.2309 | PASS |   |
| R7 | Driver load, maximum | 0.9 | 0.8309 | of rated | 0.0691 | PASS | At cold start voltage the load is 88.8% |
| R7 | Power factor at 277 V, minimum | 0.9 | 0.9602 |   | 0.0602 | PASS | At the operating load |
| R7 | Power factor at 120 V, minimum | 0.9 | 0.9849 |   | 0.0849 | PASS | At the operating load |
| R7 | THD at 277 V, maximum | 15 | 9.3685 | % | 5.6315 | PASS | At the operating load |
| R7 | THD at 120 V, maximum | 15 | 6.7302 | % | 8.2698 | PASS | At the operating load |
| R8 | Equal strings, same number on each board | 0 | 0 | left over | 0 | PASS | Strings per board: 6, 54 LEDs each |
| R8 | Strings per driver, maximum | 16 | 12 |   | 4 | PASS |   |
| R8 | Working voltage, maximum | 250 | 156.771 | V DC | 93.229 | PASS | Cold start is the highest voltage |
| R9 | Pitch along board, maximum | 35 | 10 | mm | 25 | PASS | Drawing BLD-20431 Rev A |
| R9 | Pitch across board, maximum | 35 | 19.6 | mm | 15.4 | PASS | Drawing BLD-20431 Rev A |
| R9 | Gap between LED bodies, minimum | 2 | 7 | mm | 5 | PASS | Smaller of the two directions |
| R9 | Clearance to screw, edge and connector keepouts | 0 | 0.3 | mm | 0.3 | PASS | Smallest over all LEDs on the board (BLD-20417 notes 2 to 4) |
| R10 | Cost per luminaire, maximum | 85 | 84.022 | \$ | 0.978 | PASS | At 8,400 luminaires per year; see BOM |
|   | All requirements |   |   |   |   | PASS |   |
|   | These are calculated results on data sheet and laboratory values. The delivered flux and input power, and the driver case temperature (PRS-0417 section 2), are to be confirmed on the prototype. |   |   |   |   |   |   |

**Sheet: BOM**

| Costed bill of materials, per luminaire |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices: B. Diaz, 2026-09-10, at 8,400 luminaires per year, delivered Dalhart. Cost items are those named in PRS-0417 R10. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Description | Supplier | Quote / source | Valid to | Lead, wk | Qty per luminaire | Unit price, \$ | Extended, \$ | Annual qty | Annual, \$ |
| 1 | HO-3030G-50-70-R6 | LED, 3030, 5000 K, CRI 70, 39.0 lm min. bin | Halvorsen | Q-HO-61182 | 2026-12-31 | 8 | 648 | 0.0405 | 26.244 | 5443200 | 220450 |
| 2 | TR-150-C105 | LED driver, 150 W, set to 0.85 A | Tennant Ridge Power | TRP-88410 | 2026-12-31 | 12 | 1 | 27.6 | 27.6 | 8400 | 231840 |
| 3 | BLD-20431 Rev A | Aluminum board, outline BLD-20417, 560 x 130 x 1.6 mm, white mask | Pecos Circuit | PC-26-5590 |   |   | 2 | 9.85 | 19.7 | 16800 | 165480 |
| 4 | 41226 | Connector, SMT poke-in, 2-pole, 300 V 9 A | Stock item | Stock |   |   | 2 | 0.62 | 1.24 | 16800 | 10416 |
| 5 | - | Thermal pad, 0.25 mm, cut to board | Caliche Converting | CC-4471 |   |   | 2 | 1.35 | 2.7 | 16800 | 22680 |
| 6 | - | Assembly line set-up and panel handling, per board (paste included) | In-house SMT | 2026 rate |   |   | 2 | 1.1 | 2.2 | 16800 | 18480 |
| 7 | - | SMT placement, 3030, per LED | In-house SMT | 2026 rate |   |   | 648 | 0.006 | 3.888 | 5443200 | 32659.2 |
| 8 | - | Driver current programming and label | In-house | 2026 rate |   |   | 1 | 0.45 | 0.45 | 8400 | 3780 |
|   |   | Total per luminaire |   |   |   |   |   |   | 84.022 |   | 705785 |
|   |   | Cost target, PRS-0417 R10 |   |   |   |   |   |   | 85 |   |   |
|   |   | Under target by |   |   |   |   |   |   | 0.978 |   |   |
|   | LED price tier |   |   |   |   |   |   |   |   |   |   |
|   |   | LED annual quantity | 5443200 |   |   |   |   |   |   |   |   |
|   |   | Tier starts at | 3000000 |   |   |   |   |   |   |   |   |
|   |   | Most LEDs per luminaire the target allows, this LED, driver and tier | 669 |   |   |   |   |   |   |   |   |
|   | Not in this total, because R10 does not name them: the wiring from the single driver output lead to the two board connectors, assembly scrap, and the kept parts (housing 30760, tray 30768, cover 30771). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Comparison**

| Comparison of candidate LEDs and drivers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the Search sheet. "Best" means lowest input power at 277 V. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. LEDs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LED | Package | Bin min. flux, lm | LED lm/W at bin test | H2S 15 ppm result | Price at 8,400/yr\*, \$ | Best design meeting R1, R4, R5, R7-R9: fails | Input power, W | LEDs | Cost, \$ | Best meeting all, W | LEDs | Cost, \$ |   |   |
| HO-3030G-50-70-R6 | 3030 | 39 | 220.588 | 0.972 | 0.0385 | R10 | 126.279 | 992 | 107.184 | 133.657 | 648 | 84.022 |   |   |
| CV50-H-507-T3-6V | 5050 | 189 | 217.943 | 0.975 | 0.224 | R10 | 127.415 | 220 | 114.74 | 135.628 | 128 | 83.97 |   |   |
| CX35-C-507-S2 | 3535 | 172 | 182.011 | 0.992 | 0.405 | R2 R10 | 145.073 | 252 | 165.644 | none | - | - |   |   |
| SM28-L2-5070-D4 | 2835 | 36.5 | 222.833 | 0.815 | 0.0235 | R6 R10 | 124.861 | 976 | 91.832 | none | - | - |   |   |
| \* at the LED quantity of the best design meeting R1, R4, R5, R7-R9 (cost, efficacy and corrosion not yet applied). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HO-3030G: selected. Lowest input power inside the cost target; passes the corrosive gas limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CV50-H: about as efficient as the HO-3030G, but at its price the target allows only about 130 pieces, which must then run at 180 mA. It ends about 2 W above the selected design. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CX35-C: best corrosion result, but fails on efficacy and cost. Its flux is binned at 85 °C, so it gains about 5 % at our temperature; this is included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SM28-L2: would give the lowest input power at this cost, but keeps only 81.5 % flux in the H2S 15 ppm test (silver-plated leadframe). It is ruled out by R6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. LED and driver pairs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LED | Driver | Rows searched | Meet all | Lowest power, cost R10 and R2, R6 not applied, W | Cost, \$ | Requirements that design does not meet | Best meeting all, W | LEDs in series | Strings | LEDs | Set current, A | lm/W 277 V | Cost, \$ | Above selected, W |
| HO-3030G-50-70-R6 | TR-150-C105 | 158 | 59 | 129.122 | 98.034 | R10 | 133.657 | 54 | 12 | 648 | 0.85 | 180.032 | 84.022 | 0 |
| HO-3030G-50-70-R6 | TR-150-C210 | 53 | 13 | 137.888 | 77.698 | none | 137.888 | 32 | 16 | 512 | 1.45 | 174.231 | 77.698 | 4.2305 |
| HO-3030G-50-70-R6 | TR-200-C105 | 163 | 27 | 129.119 | 105.334 | R10 | 136.941 | 51 | 10 | 510 | 0.91 | 175.435 | 84.905 | 3.2838 |
| HO-3030G-50-70-R6 | TRX-150-C105 | 158 | 27 | 126.279 | 107.184 | R10 | 135.342 | 59 | 8 | 472 | 0.79 | 177.518 | 84.988 | 1.6845 |
| HO-3030G-50-70-R6 | TRX-150-C210 | 53 | 19 | 134.832 | 86.848 | R10 | 136.591 | 29 | 16 | 464 | 1.61 | 176.009 | 84.616 | 2.9336 |
| CV50-H-507-T3-6V | TR-150-C105 | 48 | 11 | 130.279 | 105.59 | R10 | 135.628 | 32 | 4 | 128 | 0.73 | 177.433 | 83.97 | 1.9704 |
| CV50-H-507-T3-6V | TR-150-C210 | 40 | 9 | 131.065 | 106.53 | R10 | 136.538 | 16 | 8 | 128 | 1.46 | 176.251 | 83.97 | 2.8805 |
| CV50-H-507-T3-6V | TR-200-C105 | 49 | 1 | 130.264 | 112.89 | R10 | 140.899 | 23 | 4 | 92 | 1.04 | 171.569 | 84.098 | 7.2416 |
| CV50-H-507-T3-6V | TRX-150-C105 | 48 | 0 | 127.415 | 114.74 | R10 | none | - | - | - | - | - | - | - |
| CV50-H-507-T3-6V | TRX-150-C210 | 40 | 2 | 128.159 | 115.68 | R10 | 139.561 | 14 | 6 | 84 | 1.71 | 172.267 | 83.956 | 5.9037 |
| CX35-C-507-S2 | TR-150-C105 | 35 | 0 | none | - | load over 90 % (R7) | none | - | - | - | - | - | - | - |
| CX35-C-507-S2 | TR-150-C210 | 31 | 0 | none | - | load over 90 % (R7) | none | - | - | - | - | - | - | - |
| CX35-C-507-S2 | TR-200-C105 | 45 | 0 | 145.073 | 165.644 | R2 R10 | none | - | - | - | - | - | - | - |
| CX35-C-507-S2 | TRX-150-C105 | 35 | 0 | none | - | load over 90 % (R7) | none | - | - | - | - | - | - | - |
| CX35-C-507-S2 | TRX-150-C210 | 31 | 0 | none | - | load over 90 % (R7) | none | - | - | - | - | - | - | - |
| SM28-L2-5070-D4 | TR-150-C105 | 135 | 0 | 127.68 | 82.682 | R6 | none | - | - | - | - | - | - | - |
| SM28-L2-5070-D4 | TR-150-C210 | 33 | 0 | 140.42 | 70.258 | R6 | none | - | - | - | - | - | - | - |
| SM28-L2-5070-D4 | TR-200-C105 | 138 | 0 | 128.787 | 89.038 | R6 R10 | none | - | - | - | - | - | - | - |
| SM28-L2-5070-D4 | TRX-150-C105 | 135 | 0 | 124.861 | 91.832 | R6 R10 | none | - | - | - | - | - | - | - |
| SM28-L2-5070-D4 | TRX-150-C210 | 33 | 0 | 137.308 | 79.408 | R6 | none | - | - | - | - | - | - | - |
| The TRX drivers are about 2 points more efficient but cost \$9.15 more. Inside \$85.00 that money removes about 180 LEDs and drives the rest harder, so the pair ends above the standard TR-150-C105. The TR-200-C105 is slightly more efficient than the TR-150-C105 but costs \$7.30 more, with the same … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. The ten lowest-power arrangements that meet all requirements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LED | Driver | Rank | LEDs in series | Strings | LEDs | Grid that fits, per board | Set current, A | LED mA | Driver load | Flux, lm | Input 277 V, W | lm/W 277 V | lm/W 120 V | Cost, \$ |
| HO-3030G-50-70-R6 | TR-150-C105 | 1 | 54 | 12 | 648 | 6 x 54 | 0.85 | 70.8333 | 0.8309 | 24062.6 | 133.657 | 180.032 | 175.918 | 84.022 |
| HO-3030G-50-70-R6 | TR-150-C105 | 2 | 45 | 14 | 630 | 3 x 105 | 1.02 | 72.8571 | 0.8321 | 24031.9 | 133.847 | 179.547 | 175.441 | 83.185 |
| HO-3030G-50-70-R6 | TR-150-C105 | 3 | 62 | 10 | 620 | 5 x 62 | 0.74 | 74 | 0.8324 | 24004.8 | 133.897 | 179.278 | 175.178 | 82.72 |
| HO-3030G-50-70-R6 | TR-150-C105 | 4 | 46 | 14 | 644 | 7 x 46 | 1 | 71.4286 | 0.833 | 24105.4 | 133.999 | 179.892 | 175.777 | 83.836 |
| HO-3030G-50-70-R6 | TR-150-C105 | 5 | 47 | 14 | 658 | 7 x 47 | 0.98 | 70 | 0.8333 | 24159 | 134.036 | 180.242 | 176.119 | 84.487 |
| HO-3030G-50-70-R6 | TR-150-C105 | 6 | 51 | 12 | 612 | 3 x 102 | 0.9 | 75 | 0.8333 | 24001 | 134.049 | 179.047 | 174.951 | 82.348 |
| HO-3030G-50-70-R6 | TR-150-C105 | 7 | 63 | 10 | 630 | 3 x 105 | 0.73 | 73 | 0.8338 | 24076.5 | 134.119 | 179.517 | 175.409 | 83.185 |
| HO-3030G-50-70-R6 | TR-150-C105 | 8 | 64 | 10 | 640 | 4 x 80 | 0.72 | 72 | 0.8348 | 24138.2 | 134.282 | 179.758 | 175.643 | 83.65 |
| HO-3030G-50-70-R6 | TR-150-C105 | 9 | 65 | 10 | 650 | 5 x 65 | 0.71 | 71 | 0.8355 | 24190 | 134.388 | 180.001 | 175.879 | 84.115 |
| HO-3030G-50-70-R6 | TR-150-C105 | 10 | 53 | 12 | 636 | 3 x 106 | 0.87 | 72.5 | 0.8356 | 24146.2 | 134.415 | 179.64 | 175.525 | 83.464 |
| The grid column shows one grid that fits each quantity, as rows x columns. For the selected design it is the grid that is drawn. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Cost against input power, each at the lowest set current that gives 24,000 lm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Set current**

| Driver set current around the selected point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For trimming the prototype. Same LED, driver and strings as the Operating point sheet; only the programmed current changes, in the 10 mA steps of the driver. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LED no. | Driver no. | LEDs in series | Strings | LEDs per luminaire | Set current, A | IF, mA | LED flux at bin Tj, lm | VF at bin Tj, V | Heat per LED, W | Tj, 25 °C, °C | Delivered flux, lm | String voltage, V | Driver output, W | Driver load | Input power 277 V, W |
| 1 | 1 | 54 | 12 | 648 | 0.82 | 68.3333 | 40.9067 | 2.7267 | 0.0579 | 37.1308 | 23259 | 146.388 | 120.038 | 0.8003 | 128.796 |
| 1 | 1 | 54 | 12 | 648 | 0.83 | 69.1667 | 41.3833 | 2.7283 | 0.0588 | 37.2928 | 23527 | 146.467 | 121.568 | 0.8105 | 130.416 |
| 1 | 1 | 54 | 12 | 648 | 0.84 | 70 | 41.86 | 2.73 | 0.0597 | 37.4553 | 23794.8 | 146.546 | 123.098 | 0.8207 | 132.036 |
| 1 | 1 | 54 | 12 | 648 | 0.85 | 70.8333 | 42.3367 | 2.7317 | 0.0605 | 37.6182 | 24062.6 | 146.624 | 124.631 | 0.8309 | 133.657 |
| 1 | 1 | 54 | 12 | 648 | 0.86 | 71.6667 | 42.8133 | 2.7333 | 0.0614 | 37.7817 | 24330.3 | 146.703 | 126.164 | 0.8411 | 135.28 |
| 1 | 1 | 54 | 12 | 648 | 0.87 | 72.5 | 43.29 | 2.735 | 0.0623 | 37.9457 | 24597.9 | 146.781 | 127.7 | 0.8513 | 136.904 |
| 1 | 1 | 54 | 12 | 648 | 0.88 | 73.3333 | 43.7667 | 2.7367 | 0.0632 | 38.1102 | 24865.5 | 146.86 | 129.237 | 0.8616 | 138.529 |
| 1 | 1 | 54 | 12 | 648 | 0.89 | 74.1667 | 44.2433 | 2.7383 | 0.0642 | 38.2752 | 25132.9 | 146.938 | 130.775 | 0.8718 | 140.154 |
| 1 | 1 | 54 | 12 | 648 | 0.9 | 75 | 44.72 | 2.74 | 0.0651 | 38.4407 | 25400.3 | 147.017 | 132.315 | 0.8821 | 141.781 |
| 1 | 1 | 54 | 12 | 648 | 0.91 | 75.8333 | 45.1967 | 2.7417 | 0.066 | 38.6067 | 25667.6 | 147.095 | 133.856 | 0.8924 | 143.409 |
| 1 | 1 | 54 | 12 | 648 | 0.92 | 76.6667 | 45.6733 | 2.7433 | 0.0669 | 38.7733 | 25934.8 | 147.173 | 135.399 | 0.9027 | 145.038 |
| The selected setting is the lowest that reaches 24,000 lm with LEDs at the bottom of the flux bin. If the prototype measures low, the current can be raised within the rows that show no unmet requirement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Layout**

| LED layout, one board (two identical boards per luminaire) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Drawing BLD-20431 Rev A. Origin at lower left corner of board, LED side, millimeters. Positions here match the DXF. |   |   |   |   |   |   |   |   |   |   |
| Grid | Value | Unit |   |   |   |   |   | Screw hole no. | X | Y |
| Columns | 54 |   | Each row is one string. All strings start at the + bus on the left and end at the - bus on the right, so every LED has the same orientation: anode to the left (-X), cathode to the right (+X). Neighboring rows are at nearly the same voltage at any X. The - return runs back to the connector between … |   |   |   |   | 1 | 10 | 7 |
| Rows | 6 |   |   |   |   |   |   | 2 | 190 | 7 |
| X of first column | 15 | mm |   |   |   |   |   | 3 | 370 | 7 |
| Pitch along board | 10 | mm |   |   |   |   |   | 4 | 550 | 7 |
| Y of first row | 16 | mm |   |   |   |   |   | 5 | 10 | 123 |
| Pitch across board | 19.6 | mm |   |   |   |   |   | 6 | 190 | 123 |
| LEDs on this grid | 324 |   |   |   |   |   |   | 7 | 370 | 123 |
| LEDs needed per board | 324 |   |   |   |   |   |   | 8 | 550 | 123 |
| Grid matches design | PASS |   |   |   |   |   |   | 9 | 100 | 65 |
| Gap between bodies along board | 7 | mm |   |   |   |   |   | 10 | 280 | 65 |
| Gap between bodies across board | 16.6 | mm |   |   |   |   |   | 11 | 460 | 65 |
| Smaller gap | 7 | mm |   |   |   |   |   |   |   |   |
| Smallest clearance to screw keepout | 1.7765 | mm |   |   |   |   |   | Keepout radius | 6.5 |   |
| Smallest clearance to edge keepout | 8.5 | mm |   |   |   |   |   | Edge keepout | 5 |   |
| Smallest clearance to connector zone | 0.3 | mm |   |   |   |   |   | Board size | 560 | 130 |
| Smallest clearance, all | 0.3 | mm |   |   |   |   |   | Conn. zone X | 5 | 29 |
|   |   |   |   |   |   |   |   | Conn. zone Y | 57 | 73 |
| LED reference | String | Order in string | X, mm | Y, mm | To screw keepout, mm | To edge keepout, mm | To connector zone, mm |   |   |   |
| D101 | 1 | 1 | 15 | 16 | 1.7765 | 8.5 | 39.5 |   |   |   |
| D102 | 1 | 2 | 25 | 16 | 8.9434 | 9.5 | 39.5 |   |   |   |
| D103 | 1 | 3 | 35 | 16 | 18.1678 | 9.5 | 39.7555 |   |   |   |
| D104 | 1 | 4 | 45 | 16 | 27.8293 | 9.5 | 42.0773 |   |   |   |
| D105 | 1 | 5 | 55 | 16 | 37.6418 | 9.5 | 46.4812 |   |   |   |
| D106 | 1 | 6 | 65 | 16 | 47.5231 | 9.5 | 52.4452 |   |   |   |
| D107 | 1 | 7 | 75 | 16 | 46.4953 | 9.5 | 59.5021 |   |   |   |
| D108 | 1 | 8 | 85 | 16 | 42.8812 | 9.5 | 67.309 |   |   |   |
| D109 | 1 | 9 | 95 | 16 | 41.1288 | 9.5 | 75.634 |   |   |   |
| D110 | 1 | 10 | 105 | 16 | 41.1288 | 9.5 | 84.3238 |   |   |   |
| D111 | 1 | 11 | 115 | 16 | 42.8812 | 9.5 | 93.2765 |   |   |   |
| D112 | 1 | 12 | 125 | 16 | 46.4953 | 9.5 | 102.423 |   |   |   |
| D113 | 1 | 13 | 135 | 16 | 47.5231 | 9.5 | 111.716 |   |   |   |
| D114 | 1 | 14 | 145 | 16 | 37.6418 | 9.5 | 121.122 |   |   |   |
| D115 | 1 | 15 | 155 | 16 | 27.8293 | 9.5 | 130.616 |   |   |   |
| D116 | 1 | 16 | 165 | 16 | 18.1678 | 9.5 | 140.18 |   |   |   |
| D117 | 1 | 17 | 175 | 16 | 8.9434 | 9.5 | 149.802 |   |   |   |
| D118 | 1 | 18 | 185 | 16 | 1.7765 | 9.5 | 159.469 |   |   |   |
| D119 | 1 | 19 | 195 | 16 | 1.7765 | 9.5 | 169.176 |   |   |   |
| D120 | 1 | 20 | 205 | 16 | 8.9434 | 9.5 | 178.915 |   |   |   |
| D121 | 1 | 21 | 215 | 16 | 18.1678 | 9.5 | 188.681 |   |   |   |
| D122 | 1 | 22 | 225 | 16 | 27.8293 | 9.5 | 198.47 |   |   |   |
| D123 | 1 | 23 | 235 | 16 | 37.6418 | 9.5 | 208.28 |   |   |   |
| D124 | 1 | 24 | 245 | 16 | 47.5231 | 9.5 | 218.107 |   |   |   |
| D125 | 1 | 25 | 255 | 16 | 46.4953 | 9.5 | 227.948 |   |   |   |
| D126 | 1 | 26 | 265 | 16 | 42.8812 | 9.5 | 237.804 |   |   |   |
| D127 | 1 | 27 | 275 | 16 | 41.1288 | 9.5 | 247.67 |   |   |   |
| D128 | 1 | 28 | 285 | 16 | 41.1288 | 9.5 | 257.547 |   |   |   |
| D129 | 1 | 29 | 295 | 16 | 42.8812 | 9.5 | 267.433 |   |   |   |
| D130 | 1 | 30 | 305 | 16 | 46.4953 | 9.5 | 277.327 |   |   |   |
| D131 | 1 | 31 | 315 | 16 | 47.5231 | 9.5 | 287.229 |   |   |   |
| D132 | 1 | 32 | 325 | 16 | 37.6418 | 9.5 | 297.137 |   |   |   |
| D133 | 1 | 33 | 335 | 16 | 27.8293 | 9.5 | 307.051 |   |   |   |
| D134 | 1 | 34 | 345 | 16 | 18.1678 | 9.5 | 316.971 |   |   |   |
| D135 | 1 | 35 | 355 | 16 | 8.9434 | 9.5 | 326.895 |   |   |   |
| D136 | 1 | 36 | 365 | 16 | 1.7765 | 9.5 | 336.824 |   |   |   |
| D137 | 1 | 37 | 375 | 16 | 1.7765 | 9.5 | 346.757 |   |   |   |
| D138 | 1 | 38 | 385 | 16 | 8.9434 | 9.5 | 356.694 |   |   |   |
| D139 | 1 | 39 | 395 | 16 | 18.1678 | 9.5 | 366.634 |   |   |   |

… (285 more rows in the original file)

**Sheet: Search**

| Search: every LED and driver arrangement that can deliver 24,000 lm inside the driver window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per LED, driver, series count and string count (2 to 16, even). For each row the sheet finds the lowest 10 mA driver setting that reaches the R1 minimum (and stays inside the LED data table and driver range), then works out the operating point, life case, cold start and cost. More current … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | LED no. | Driver no. | LED | Driver | LEDs in series | Strings | LEDs per luminaire | Grid that fits, per board (rows x columns) | LED flux needed, lm | IF, pass 1, mA | Heat per LED, pass 1, W | Tj, pass 1, °C | IF, pass 2, mA | Heat per LED, pass 2, W | Tj, pass 2, °C |
| 1 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 62 | 4 | 248 | 2 x 62 | 109.22 | 198.07 | 0.2345 | 44.7617 | 198.901 | 0.2359 | 44.8676 |
| 2 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 63 | 4 | 252 | 2 x 63 | 107.486 | 194.662 | 0.229 | 44.5835 | 195.449 | 0.2304 | 44.6846 |
| 3 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 64 | 4 | 256 | 2 x 64 | 105.807 | 191.36 | 0.2238 | 44.41 | 192.105 | 0.2251 | 44.5066 |
| 4 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 65 | 4 | 260 | 2 x 65 | 104.179 | 188.159 | 0.2188 | 44.2408 | 188.865 | 0.22 | 44.3331 |
| 5 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 66 | 4 | 264 | 2 x 66 | 102.601 | 185.056 | 0.2139 | 44.0759 | 185.724 | 0.2151 | 44.1639 |
| 6 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 67 | 4 | 268 | 2 x 67 | 101.069 | 182.045 | 0.2093 | 43.9149 | 182.677 | 0.2103 | 43.999 |
| 7 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 68 | 4 | 272 | 2 x 68 | 99.5829 | 179.123 | 0.2047 | 43.7578 | 179.72 | 0.2057 | 43.8379 |
| 8 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 69 | 4 | 276 | 2 x 69 | 98.1397 | 176.285 | 0.2004 | 43.6043 | 176.85 | 0.2013 | 43.6807 |
| 9 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 47 | 6 | 282 | 3 x 47 | 96.0516 | 172.18 | 0.1941 | 43.3804 | 172.698 | 0.195 | 43.4514 |
| 10 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 48 | 6 | 288 | 2 x 72 | 94.0506 | 168.246 | 0.1881 | 43.1638 | 168.721 | 0.1889 | 43.2297 |
| 11 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 49 | 6 | 294 | 3 x 49 | 92.1312 | 164.472 | 0.1824 | 42.954 | 164.906 | 0.1832 | 43.0151 |
| 12 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 50 | 6 | 300 | 2 x 75 | 90.2885 | 160.849 | 0.177 | 42.7505 | 161.245 | 0.1777 | 42.8069 |
| 13 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 51 | 6 | 306 | 3 x 51 | 88.5182 | 157.369 | 0.1718 | 42.553 | 157.729 | 0.1724 | 42.6049 |
| 14 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 52 | 6 | 312 | 2 x 78 | 86.8159 | 154.022 | 0.1669 | 42.361 | 154.349 | 0.1674 | 42.4087 |
| 15 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 53 | 6 | 318 | 3 x 53 | 85.1779 | 150.801 | 0.1622 | 42.1742 | 151.096 | 0.1627 | 42.2179 |
| 16 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 54 | 6 | 324 | 2 x 81 | 83.6005 | 147.778 | 0.1578 | 42.0065 | 148.037 | 0.1582 | 42.0449 |
| 17 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 55 | 6 | 330 | 3 x 55 | 82.0805 | 144.892 | 0.1537 | 41.8484 | 145.126 | 0.154 | 41.8835 |
| 18 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 56 | 6 | 336 | 2 x 84 | 80.6148 | 142.109 | 0.1497 | 41.6948 | 142.319 | 0.15 | 41.7268 |
| 19 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 57 | 6 | 342 | 3 x 57 | 79.2005 | 139.423 | 0.1459 | 41.544 | 139.611 | 0.1462 | 41.5744 |
| 20 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 58 | 6 | 348 | 2 x 87 | 77.8349 | 136.83 | 0.1423 | 41.3928 | 136.997 | 0.1425 | 41.4201 |
| 21 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 59 | 6 | 354 | 3 x 59 | 76.5157 | 134.325 | 0.1388 | 41.2455 | 134.471 | 0.139 | 41.2698 |
| 22 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 60 | 6 | 360 | 2 x 90 | 75.2405 | 131.903 | 0.1354 | 41.102 | 132.031 | 0.1356 | 41.1233 |
| 23 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 61 | 6 | 366 | 3 x 61 | 74.007 | 129.561 | 0.1322 | 40.9619 | 129.67 | 0.1323 | 40.9804 |
| 24 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 62 | 6 | 372 | 2 x 93 | 72.8133 | 127.294 | 0.1291 | 40.8252 | 127.386 | 0.1292 | 40.8409 |
| 25 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 63 | 6 | 378 | 3 x 63 | 71.6576 | 125.099 | 0.1261 | 40.6916 | 125.175 | 0.1262 | 40.7047 |
| 26 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 64 | 6 | 384 | 2 x 96 | 70.5379 | 122.973 | 0.1232 | 40.561 | 123.034 | 0.1233 | 40.5716 |
| 27 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 65 | 6 | 390 | 3 x 65 | 69.4527 | 120.912 | 0.1204 | 40.4333 | 120.959 | 0.1205 | 40.4414 |
| 28 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 66 | 6 | 396 | 2 x 99 | 68.4004 | 118.947 | 0.1178 | 40.3223 | 118.98 | 0.1179 | 40.3279 |
| 29 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 67 | 6 | 402 | 3 x 67 | 67.3795 | 117.068 | 0.1154 | 40.2254 | 117.091 | 0.1155 | 40.2293 |
| 30 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 68 | 6 | 408 | 2 x 102 | 66.3886 | 115.245 | 0.1132 | 40.1306 | 115.257 | 0.1132 | 40.1328 |
| 31 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 69 | 6 | 414 | 3 x 69 | 65.4265 | 113.474 | 0.1109 | 40.0379 | 113.477 | 0.1109 | 40.0385 |
| 32 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 70 | 6 | 420 | 2 x 105 | 64.4918 | 111.753 | 0.1088 | 39.9471 | 111.748 | 0.1088 | 39.9462 |
| 33 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 71 | 6 | 426 | 3 x 71 | 63.5835 | 110.081 | 0.1067 | 39.8582 | 110.068 | 0.1067 | 39.8558 |
| 34 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 46 | 8 | 368 | 2 x 92 | 73.6048 | 128.797 | 0.1311 | 40.916 | 128.901 | 0.1313 | 40.9335 |
| 35 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 47 | 8 | 376 | 2 x 94 | 72.0387 | 125.823 | 0.1271 | 40.7358 | 125.905 | 0.1272 | 40.7498 |
| 36 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 48 | 8 | 384 | 2 x 96 | 70.5379 | 122.973 | 0.1232 | 40.561 | 123.034 | 0.1233 | 40.5716 |
| 37 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 49 | 8 | 392 | 2 x 98 | 69.0984 | 120.239 | 0.1195 | 40.3913 | 120.281 | 0.1196 | 40.3987 |
| 38 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 50 | 8 | 400 | 2 x 100 | 67.7164 | 117.688 | 0.1162 | 40.2575 | 117.714 | 0.1163 | 40.2619 |
| 39 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 51 | 8 | 408 | 2 x 102 | 66.3886 | 115.245 | 0.1132 | 40.1306 | 115.257 | 0.1132 | 40.1328 |
| 40 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 52 | 8 | 416 | 2 x 104 | 65.1119 | 112.895 | 0.1102 | 40.0074 | 112.895 | 0.1102 | 40.0075 |
| 41 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 53 | 8 | 424 | 2 x 106 | 63.8834 | 110.633 | 0.1074 | 39.8876 | 110.623 | 0.1074 | 39.8857 |
| 42 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 54 | 8 | 432 | 2 x 108 | 62.7004 | 108.456 | 0.1047 | 39.7711 | 108.434 | 0.1047 | 39.7672 |
| 43 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 55 | 8 | 440 | 2 x 110 | 61.5604 | 106.358 | 0.1021 | 39.6576 | 106.326 | 0.102 | 39.6518 |
| 44 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 56 | 8 | 448 | 4 x 56 | 60.4611 | 104.334 | 0.0996 | 39.547 | 104.293 | 0.0995 | 39.5394 |
| 45 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 57 | 8 | 456 | 3 x 76 | 59.4004 | 102.382 | 0.0972 | 39.439 | 102.332 | 0.0972 | 39.4297 |
| 46 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 58 | 8 | 464 | 4 x 58 | 58.3762 | 100.497 | 0.0949 | 39.3337 | 100.439 | 0.0948 | 39.3227 |
| 47 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 59 | 8 | 472 | 4 x 59 | 57.3868 | 98.7033 | 0.0927 | 39.233 | 98.6391 | 0.0926 | 39.2205 |
| 48 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 60 | 8 | 480 | 3 x 80 | 56.4303 | 96.9796 | 0.0906 | 39.1358 | 96.9085 | 0.0905 | 39.1218 |
| 49 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 61 | 8 | 488 | 4 x 61 | 55.5053 | 95.3123 | 0.0886 | 39.0411 | 95.2347 | 0.0885 | 39.0256 |
| 50 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 62 | 8 | 496 | 4 x 62 | 54.61 | 93.6989 | 0.0867 | 38.9488 | 93.6152 | 0.0866 | 38.9319 |
| 51 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 63 | 8 | 504 | 3 x 84 | 53.7432 | 92.1366 | 0.0848 | 38.8587 | 92.0472 | 0.0847 | 38.8405 |
| 52 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 64 | 8 | 512 | 4 x 64 | 52.9034 | 90.6232 | 0.083 | 38.7708 | 90.5284 | 0.0829 | 38.7512 |
| 53 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 65 | 8 | 520 | 4 x 65 | 52.0895 | 89.1564 | 0.0813 | 38.6849 | 89.0565 | 0.0811 | 38.6641 |
| 54 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 66 | 8 | 528 | 3 x 88 | 51.3003 | 87.734 | 0.0796 | 38.601 | 87.6293 | 0.0794 | 38.579 |
| 55 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 67 | 8 | 536 | 4 x 67 | 50.5346 | 86.354 | 0.078 | 38.519 | 86.2449 | 0.0778 | 38.4957 |
| 56 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 68 | 8 | 544 | 4 x 68 | 49.7915 | 85.0147 | 0.0764 | 38.4387 | 84.9013 | 0.0763 | 38.4143 |
| 57 | 1 | 1 | HO-3030G-50-70-R6 | TR-150-C105 | 69 | 8 | 552 | 3 x 92 | 49.0699 | 83.7141 | 0.0749 | 38.3601 | 83.5968 | 0.0747 | 38.3346 |

… (1,404 more rows and more columns in the original file)

**Sheet: Inputs**

| Inputs: requirement limits and fixed values |   |   |   |
|---|---|---|---|
| Blue = typed from the source document. Black = calculated. |   |   |   |
| Item | Value | Unit | Source |
| Delivered flux, minimum | 24000 | lm | PRS-0417 R1 |
| Delivered flux, maximum | 25500 | lm | PRS-0417 R1 |
| Efficacy at 277 V, minimum | 170 | lm/W | PRS-0417 R2 |
| Efficacy at 120 V, minimum | 165 | lm/W | PRS-0417 R2 |
| Color temperature, nominal | 5000 | K | PRS-0417 R3 |
| CRI, minimum | 70 | Ra | PRS-0417 R3 |
| Lowest ambient (cold start) | -30 | °C | PRS-0417 R4 |
| Highest ambient (life case) | 45 | °C | PRS-0417 R4, R5 |
| Rating ambient | 25 | °C | PRS-0417 R1 |
| L90 life, minimum | 60000 | h | PRS-0417 R5 |
| LED solder point, maximum in life case | 85 | °C | PRS-0417 R5 |
| TM-21 projection limit, multiple of test duration | 6 | x | PRS-0417 R5; 25 samples per set supports 6x |
| Flux maintenance after H2S 15 ppm, 336 h, minimum | 0.95 |   | PRS-0417 R6 |
| Driver load, minimum | 0.6 | of rated | PRS-0417 R7 |
| Driver load, maximum | 0.9 | of rated | PRS-0417 R7 |
| Power factor, minimum | 0.9 |   | PRS-0417 R7 |
| THD, maximum | 15 | % | PRS-0417 R7 |
| Strings per driver, maximum | 16 |   | PRS-0417 R8 |
| Working voltage, maximum | 250 | V DC | PRS-0417 R8 |
| LED pitch, maximum | 35 | mm | PRS-0417 R9 |
| Gap between LED bodies, minimum | 2 | mm | PRS-0417 R9 |
| Cost target | 85 | \$ | PRS-0417 R10 |
| Annual quantity | 8400 | luminaires | PRS-0417 R10 |
| Boards per luminaire | 2 |   | PRS-0417 section 2 |
| Gen 1 flux, complete luminaire, 277 V | 24260 | lm | PTL-26-0318 Table 1 |
| Gen 1 flux, bare engine, 277 V | 27380 | lm | PTL-26-0318 Table 1 |
| Gen 1 input power, 277 V | 180.9 | W | PTL-26-0318 Table 1 |
| Optical efficiency of cover and tray | 0.886 |   | Same unit, same setting, with and without cover and tray (PTL-26-0318 remark 1) |

**Sheet: LED data**

| LED data |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From LED\_shortlist\_data\_extracts.pdf (manufacturer extracts 1 to 4). Blue = typed from source. |   |   |   |   |   |   |   |   |   |
| Parameter | 1 | 2 | 3 | 4 |   |   |   |   |   |
| Order code | HO-3030G-50-70-R6 | CV50-H-507-T3-6V | CX35-C-507-S2 | SM28-L2-5070-D4 |   |   |   |   |   |
| Manufacturer | Halvorsen | Corvane | Corvane | Sunmere |   |   |   |   |   |
| Source document | DS-3030G Rev 1.7 | CLD-CV50H Rev 4 | CLD-CX35C Rev 9 | SM28-L2 issue 5 |   |   |   |   |   |
| Package type | 3030 | 5050 | 3535 | 2835 |   |   |   |   |   |
| Body, mm | 3.0 x 3.0 x 0.65 | 5.0 x 5.0 x 0.75 | 3.45 x 3.45 x 2.0 | 2.8 x 3.5 x 0.7 |   |   |   |   |   |
| Body size along board X, mm | 3 | 5 | 3.45 | 2.8 |   |   |   |   |   |
| Body size along board Y, mm | 3 | 5 | 3.45 | 3.5 |   |   |   |   |   |
| Color temperature, K | 5000 | 5000 | 5000 | 5000 |   |   |   |   |   |
| CRI minimum | 70 | 70 | 70 | 70 |   |   |   |   |   |
| Flux bin minimum, lm | 39 | 189 | 172 | 36.5 |   |   |   |   |   |
| Flux bin maximum, lm | 41 | 197 | 180 | 38.5 |   |   |   |   |   |
| Bin test current, mA | 65 | 160 | 350 | 60 |   |   |   |   |   |
| Bin test Tj, °C | 25 | 25 | 85 | 25 |   |   |   |   |   |
| VF in bin, minimum, V | 2.6 | 5.2 | 2.55 | 2.6 |   |   |   |   |   |
| VF in bin, typical, V | 2.72 | 5.42 | 2.7 | 2.73 |   |   |   |   |   |
| VF in bin, maximum, V | 2.82 | 5.62 | 2.85 | 2.83 |   |   |   |   |   |
| VF temperature coefficient, V/°C | -0.0013 | -0.0024 | -0.0016 | -0.0014 |   |   |   |   |   |
| Thermal resistance junction to solder point, °C/W | 7.5 | 2.2 | 3 | 12 |   |   |   |   |   |
| Absolute maximum IF, mA | 200 | 800 | 1500 | 180 |   |   |   |   |   |
| Absolute maximum Tj, °C | 125 | 125 | 150 | 115 |   |   |   |   |   |
| Luminous efficacy of radiation, lm/W optical | 318 | 318 | 318 | 318 |   |   |   |   |   |
| LM-80 test current, mA | 150 | 640 | 1000 | 150 |   |   |   |   |   |
| LM-80 test duration, h | 10000 | 10000 | 10000 | 10000 |   |   |   |   |   |
| Decay rate at 55 °C, 1/h | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Decay rate at 85 °C, 1/h | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Decay rate at 105 °C, 1/h | 0 | 0 | 0 | 0 |   |   |   |   |   |
| B at 55 °C | 1.001 | 1.001 | 0.998 | 1.002 |   |   |   |   |   |
| B at 85 °C | 1.003 | 1.002 | 0.999 | 1.004 |   |   |   |   |   |
| B at 105 °C | 1.004 | 1.003 | 1 | 1.006 |   |   |   |   |   |
| Flux maintenance, H2S 10 ppm, 504 h | 0.981 | 0.984 | 0.995 | 0.94 |   |   |   |   |   |
| Flux maintenance, H2S 15 ppm 40 °C / 90 % RH, 336 h | 0.972 | 0.975 | 0.992 | 0.815 |   |   |   |   |   |
| Solder point to housing pad, °C/W per LED (TH-26-029) | 6 | 2.6 | 3.2 | 6.5 |   |   |   |   |   |
| SMT placement, \$ per LED | 0.006 | 0.011 | 0.0095 | 0.006 |   |   |   |   |   |
| Lowest tabulated relative flux | 0.624 | 0.633 | 0.597 | 0.68 |   |   |   |   |   |
| Lowest tabulated current, mA | 40 | 100 | 200 | 40 |   |   |   |   |   |
| Current dependence. Straight line between points: value = a + b x IF |   |   |   |   |   |   |   |   |   |
| LED | IF, mA | Relative flux | VF typ, V | Lookup key | Flux a | Flux b | VF a | VF b | Flux key |
| HO-3030G-50-70-R6 | 40 | 0.624 | 2.66 | 10040 | 0.0224 | 0.015 | 2.564 | 0.0024 | 10.624 |
| HO-3030G-50-70-R6 | 65 | 1 | 2.72 | 10065 | 0.0467 | 0.0147 | 2.59 | 0.002 | 11 |
| HO-3030G-50-70-R6 | 80 | 1.22 | 2.75 | 10080 | 0.068 | 0.0144 | 2.59 | 0.002 | 11.22 |
| HO-3030G-50-70-R6 | 100 | 1.508 | 2.79 | 10100 | 0.098 | 0.0141 | 2.64 | 0.0015 | 11.508 |
| HO-3030G-50-70-R6 | 120 | 1.79 | 2.82 | 10120 | 0.15 | 0.0137 | 2.62 | 0.0017 | 11.79 |
| HO-3030G-50-70-R6 | 150 | 2.2 | 2.87 | 10150 | 0.22 | 0.0132 | 2.66 | 0.0014 | 12.2 |
| HO-3030G-50-70-R6 | 200 | 2.86 | 2.94 | 10200 | 0.22 | 0.0132 | 2.66 | 0.0014 | 12.86 |
| CV50-H-507-T3-6V | 100 | 0.633 | 5.33 | 20100 | 0.0213 | 0.0061 | 5.18 | 0.0015 | 20.633 |
| CV50-H-507-T3-6V | 160 | 1 | 5.42 | 20160 | 0.044 | 0.006 | 5.22 | 0.0013 | 21 |
| CV50-H-507-T3-6V | 200 | 1.239 | 5.47 | 20200 | 0.064 | 0.0059 | 5.22 | 0.0013 | 21.239 |
| CV50-H-507-T3-6V | 240 | 1.474 | 5.52 | 20240 | 0.106 | 0.0057 | 5.28 | 0.001 | 21.474 |
| CV50-H-507-T3-6V | 320 | 1.93 | 5.6 | 20320 | 0.21 | 0.0054 | 5.3 | 0.0009 | 21.93 |
| CV50-H-507-T3-6V | 480 | 2.79 | 5.75 | 20480 | 0.42 | 0.0049 | 5.36 | 0.0008 | 22.79 |
| CV50-H-507-T3-6V | 640 | 3.58 | 5.88 | 20640 | 0.42 | 0.0049 | 5.36 | 0.0008 | 23.58 |
| CX35-C-507-S2 | 200 | 0.597 | 2.62 | 30200 | 0.0597 | 0.0027 | 2.5133 | 0.0005 | 30.597 |
| CX35-C-507-S2 | 350 | 1 | 2.7 | 30350 | 0.125 | 0.0025 | 2.5367 | 0.0005 | 31 |
| CX35-C-507-S2 | 500 | 1.375 | 2.77 | 30500 | 0.2125 | 0.0023 | 2.57 | 0.0004 | 31.375 |
| CX35-C-507-S2 | 700 | 1.84 | 2.85 | 30700 | 0.3933 | 0.0021 | 2.6167 | 0.0003 | 31.84 |
| CX35-C-507-S2 | 1000 | 2.46 | 2.95 | 31000 | 0.3933 | 0.0021 | 2.6167 | 0.0003 | 32.46 |
| SM28-L2-5070-D4 | 40 | 0.68 | 2.67 | 40040 | 0.04 | 0.016 | 2.55 | 0.003 | 40.68 |

… (35 more rows in the original file)

**Sheet: Driver data**

| Driver data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Tennant Ridge Power catalog sheet TRP-C-26 rev. B, March 2026 (case 50 °C). Blue = typed from source. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Rated output, W | Min. current, A | Max. current, A | Min. voltage, V | Max. voltage, V | Max. start-up, V | Price, \$ |   |   |   |   |   |   |   |   |
| TR-150-C105 | 150 | 0.7 | 1.05 | 72 | 214 | 214 | 27.6 |   |   |   |   |   |   |   |   |
| TR-150-C210 | 150 | 1.4 | 2.1 | 36 | 107 | 107 | 27.6 |   |   |   |   |   |   |   |   |
| TR-200-C105 | 200 | 0.7 | 1.05 | 95 | 285 | 285 | 34.9 |   |   |   |   |   |   |   |   |
| TRX-150-C105 | 150 | 0.7 | 1.05 | 72 | 214 | 214 | 36.75 |   |   |   |   |   |   |   |   |
| TRX-150-C210 | 150 | 1.4 | 2.1 | 36 | 107 | 107 | 36.75 |   |   |   |   |   |   |   |   |
| Performance against load. Straight line between points: value = a + b x load (load as fraction of rated output) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Load | Eff. 277 V, % | PF 277 V | THD 277 V, % | Eff. 120 V, % | PF 120 V | THD 120 V, % | Lookup key | Eff277 a | Eff277 b | PF277 a | PF277 b | THD277 a | THD277 b | Eff120 a |
| TR-150-C105 | 0.4 | 90.2 | 0.861 | 18.9 | 88.6 | 0.903 | 13.6 | 10.4 | 85.8 | 11 | 0.727 | 0.335 | 31.1 | -30.5 | 84.8 |
| TR-150-C105 | 0.6 | 92.4 | 0.928 | 12.8 | 90.5 | 0.962 | 9.2 | 10.6 | 90 | 4 | 0.838 | 0.15 | 22.4 | -16 | 88.7 |
| TR-150-C105 | 0.8 | 93.2 | 0.958 | 9.6 | 91.1 | 0.984 | 6.9 | 10.8 | 92 | 1.5 | 0.902 | 0.07 | 15.6 | -7.5 | 90.7 |
| TR-150-C105 | 1 | 93.5 | 0.972 | 8.1 | 91.2 | 0.99 | 5.8 | 11 | 92 | 1.5 | 0.902 | 0.07 | 15.6 | -7.5 | 90.7 |
| TR-150-C210 | 0.4 | 89.6 | 0.858 | 19.2 | 88 | 0.9 | 13.8 | 20.4 | 85.2 | 11 | 0.722 | 0.34 | 31.4 | -30.5 | 84.4 |
| TR-150-C210 | 0.6 | 91.8 | 0.926 | 13.1 | 89.8 | 0.96 | 9.4 | 20.6 | 89.4 | 4 | 0.836 | 0.15 | 23 | -16.5 | 88 |
| TR-150-C210 | 0.8 | 92.6 | 0.956 | 9.8 | 90.4 | 0.982 | 7.1 | 20.8 | 91.8 | 1 | 0.896 | 0.075 | 15.8 | -7.5 | 90 |
| TR-150-C210 | 1 | 92.8 | 0.971 | 8.3 | 90.5 | 0.989 | 6 | 21 | 91.8 | 1 | 0.896 | 0.075 | 15.8 | -7.5 | 90 |
| TR-200-C105 | 0.4 | 91.4 | 0.884 | 16.8 | 89.6 | 0.926 | 12.1 | 30.4 | 87.8 | 9 | 0.778 | 0.265 | 27 | -25.5 | 86.4 |
| TR-200-C105 | 0.6 | 93.2 | 0.937 | 11.7 | 91.2 | 0.971 | 8.4 | 30.6 | 91.1 | 3.5 | 0.859 | 0.13 | 20.4 | -14.5 | 89.7 |
| TR-200-C105 | 0.8 | 93.9 | 0.963 | 8.8 | 91.7 | 0.989 | 6.3 | 30.8 | 92.7 | 1.5 | 0.915 | 0.06 | 14.4 | -7 | 91.3 |
| TR-200-C105 | 1 | 94.2 | 0.975 | 7.4 | 91.8 | 0.993 | 5.3 | 31 | 92.7 | 1.5 | 0.915 | 0.06 | 14.4 | -7 | 91.3 |
| TRX-150-C105 | 0.4 | 92.9 | 0.896 | 14.6 | 91.3 | 0.938 | 10.5 | 40.4 | 89.5 | 8.5 | 0.798 | 0.245 | 24 | -23.5 | 88.3 |
| TRX-150-C105 | 0.6 | 94.6 | 0.945 | 9.9 | 92.8 | 0.979 | 7.1 | 40.6 | 92.5 | 3.5 | 0.879 | 0.11 | 17.4 | -12.5 | 91.3 |
| TRX-150-C105 | 0.8 | 95.3 | 0.967 | 7.4 | 93.3 | 0.993 | 5.3 | 40.8 | 94.5 | 1 | 0.923 | 0.055 | 12.2 | -6 | 92.9 |
| TRX-150-C105 | 1 | 95.5 | 0.978 | 6.2 | 93.4 | 0.996 | 4.5 | 41 | 94.5 | 1 | 0.923 | 0.055 | 12.2 | -6 | 92.9 |
| TRX-150-C210 | 0.4 | 92.2 | 0.894 | 14.9 | 90.6 | 0.936 | 10.7 | 50.4 | 88.6 | 9 | 0.794 | 0.25 | 24.5 | -24 | 87.6 |
| TRX-150-C210 | 0.6 | 94 | 0.944 | 10.1 | 92.1 | 0.978 | 7.3 | 50.6 | 91.9 | 3.5 | 0.878 | 0.11 | 17.9 | -13 | 90.3 |
| TRX-150-C210 | 0.8 | 94.7 | 0.966 | 7.5 | 92.7 | 0.992 | 5.4 | 50.8 | 93.9 | 1 | 0.922 | 0.055 | 12.3 | -6 | 92.3 |
| TRX-150-C210 | 1 | 94.9 | 0.977 | 6.3 | 92.8 | 0.995 | 4.5 | 51 | 93.9 | 1 | 0.922 | 0.055 | 12.3 | -6 | 92.3 |

… (more columns in the original file)

**Sheet: Thermal data**

| Thermal data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TH-26-044 housing runs (L. Mendoza, August 2026) and TH-26-029 coupons. Pad rise is recalculated here from the thermocouple readings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Fins | Heat, W | TC1 | TC2 | TC3 | TC4 | TC5 | TC6 | A1 | A2 | Pad rise, °C | Reported | Slope, °C/W | Hottest TC above mean, °C |
| C1 | Clean | 30 | 33.7 | 34.2 | 34.6 | 34.5 | 34.1 | 33.5 | 24.8 | 24.6 | 9.4 | 9.4 | 0.26 | 0.5 |
| C2 | Clean | 50 | 39.4 | 40 | 40.5 | 40.4 | 39.9 | 39.2 | 25.2 | 25.4 | 14.6 | 14.6 | 0.245 | 0.6 |
| C3 | Clean | 70 | 43.6 | 44.2 | 44.7 | 44.6 | 44.1 | 43.4 | 24.7 | 24.5 | 19.5 | 19.5 | 0.225 | 0.6 |
| C4 | Clean | 90 | 48 | 48.7 | 49.3 | 49.2 | 48.6 | 47.8 | 24.6 | 24.6 | 24 | 24 | 0.22 | 0.7 |
| C5 | Clean | 110 | 52.9 | 53.7 | 54.4 | 54.3 | 53.6 | 52.7 | 25.3 | 25.1 | 28.4 | 28.4 | 0.22 | 0.8 |
| D1 | Dust | 30 | 37.5 | 38 | 38.4 | 38.3 | 37.9 | 37.3 | 24.8 | 24.8 | 13.1 | 13.1 | 0.365 | 0.5 |
| D2 | Dust | 50 | 44.7 | 45.3 | 45.8 | 45.7 | 45.2 | 44.5 | 24.9 | 24.7 | 20.4 | 20.4 | 0.335 | 0.6 |
| D3 | Dust | 70 | 52 | 52.6 | 53.1 | 53 | 52.5 | 51.8 | 25.3 | 25.5 | 27.1 | 27.1 | 0.32 | 0.6 |
| D4 | Dust | 90 | 57.6 | 58.3 | 58.9 | 58.8 | 58.2 | 57.4 | 24.8 | 24.6 | 33.5 | 33.5 | 0.3 | 0.7 |
| D5 | Dust | 110 | 64.2 | 65 | 65.7 | 65.6 | 64.9 | 64 | 25.3 | 25.5 | 39.5 | 39.5 | 0.3 | 0.8 |
| LED solder point to housing pad (TH-26-029, vendor land patterns, 1.6 mm board, 0.25 mm pad) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Package | Coupons | °C/W per LED | Spread ± |   |   |   |   |   |   |   |   |   |   |   |
| 2835 | 5 | 6.5 | 0.4 |   |   |   |   |   |   |   |   |   |   |   |
| 3030 | 5 | 6 | 0.3 |   |   |   |   |   |   |   |   |   |   |   |
| 3535 ceramic | 5 | 3.2 | 0.2 |   |   |   |   |   |   |   |   |   |   |   |
| 5050 | 5 | 2.6 | 0.2 |   |   |   |   |   |   |   |   |   |   |   |
| Cross-check of the thermal method against the Gen 1 measurement (PTL-26-0318 Table 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Driver output, W |   | 166.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| LED quantity |   | 144 |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical power = bare flux / 318, W |   | 86.1006 |   |   |   |   |   |   |   |   |   |   |   |   |
| LED heat, W |   | 80.6994 |   |   |   |   |   |   |   |   |   |   |   |   |
| Predicted mean pad temperature, °C |   | 46.9074 |   |   |   |   |   |   |   |   |   |   |   |   |
| Predicted solder point, °C |   | 48.7007 |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured solder point, hottest of 4, °C |   | 49.7 |   |   |   |   |   |   |   |   |   |   |   |   |
| Difference, °C |   | 0.9993 |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Pricing)

## BLD-20431\_RevA\_LED\_placement.dxf

[Open the file](output/BLD-20431_RevA_LED_placement.dxf) · CAD drawing (DXF), 201 KB

```
Drawing with 761 objects on the layers 0, Defpoints, OUTLINE, HOLES, KEEPOUT_SCREW, KEEPOUT_EDGE, CONN_ZONE, CENTER, DIM, TEXT, TITLE, LED_BODY, LED_CATHODE, STRING, CONNECTOR, VPORT
Text in the drawing:
CONNECTOR
ZONE 24 x 16
NOTES
1. DIMENSIONS IN MILLIMETERS. ORIGIN AT LOWER LEFT CORNER OF BOARD. VIEW ON LED SIDE.
2. 11 HOLES DIA 4.5 FOR M4 PAN HEAD SCREWS WITH WASHER. KEEPOUT DIA 13 AT EACH HOLE: NO COMPONENT BODY INSIDE.
3. NO COMPONENT BODY CLOSER THAN 5 TO THE BOARD EDGE (KEEPOUT_EDGE).
4. CONNECTOR PART 41226 (12 x 10 BODY) TO SIT INSIDE CONNECTOR ZONE, WIRE ENTRY TO THE LEFT. NO LED IN THIS ZONE.
5. MATERIAL: 5052 ALUMINUM BASE 1.6, 75 um DIELECTRIC, 1 oz COPPER, WHITE SOLDER MASK.
6. ONE BOARD PART NUMBER, TWO BOARDS PER LUMINAIRE, HOUSING 30760. OUTLINE AND HOLES ARE FIXED BY THE HOUSING.
RITA BLANCA LIVESTOCK SYSTEMS, INC.   DALHART, TX
BL-24 GEN 2 LED BOARD, LED PLACEMENT
DWG BLD-20431   REV A   2026-09-17
DRAWN: G. LE    CHECKED:                  SCALE 1:1
+
-
S1
STRING 1:  D101 (+) TO D154 (-)
S2
STRING 2:  D201 (+) TO D254 (-)
S3
STRING 3:  D301 (+) TO D354 (-)
S4
STRING 4:  D401 (+) TO D454 (-)
S5
STRING 5:  D501 (+) TO D554 (-)
S6
STRING 6:  D601 (+) TO D654 (-)
FOR PROTOTYPE.  BUILT ON BLD-20417 REV B.  PER PRS-0417 REV C.
7. LED HO-3030G-50-70-R6, 324 PER BOARD, 648 PER LUMINAIRE. BODY 3.0 x 3.0 x 0.65. GRID 54 COLUMNS x 6 ROWS.
8. 6 STRINGS OF 54 LEDS IN SERIES, STRINGS IN PARALLEL. D101 = STRING 1, FIRST LED FROM +. D154 = STRING 1, LAST LED, AT -.
9. ALL LEDS HAVE THE SAME ORIENTATION: ANODE TO -X (LEFT), CATHODE TO +X (RIGHT). MARK DRAWN AT +X +Y CORNER.
10. STRING LAYER: ORDER FROM + TO -. SHARED + AND - RUNS ARE A GUIDE FOR ONE COPPER LAYER WITHOUT CROSSINGS.
11. 0.43 A PER BOARD, 70.8 mA PER STRING. 157 V DC MAXIMUM BETWEEN + AND - (COLD START AT -30 C).
12. CONNECTOR POLES SHOW POLARITY ONLY. PAD POSITIONS AND POLE MARKING PER LAND PATTERN OF PART 41226.
13. CONFIRM NOTCH CORNER AND PAD POLARITY OF THE LED FOOTPRINT AGAINST HALVORSEN DS-3030G BEFORE COPPER RELEASE.
A
K
+
-
LED ORIENTATION, 10:1, ALL LEDS
A = ANODE, K = CATHODE
CORNER MARK = CATHODE END
BODY 3.0 x 3.0
VIEW ON LED SIDE, +X TO THE RIGHT
```

## BLD-20431\_RevA\_LED\_placement.pdf

[Open the file](output/BLD-20431_RevA_LED_placement.pdf) · PDF, 308 KB

1 drawn or scanned page (308 KB).
