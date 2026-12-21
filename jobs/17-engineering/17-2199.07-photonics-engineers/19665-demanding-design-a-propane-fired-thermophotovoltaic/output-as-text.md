# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Letter\_to\_Crystal\_Dunn\_SP-231.docx

[Open the file](output/Letter_to_Crystal_Dunn_SP-231.docx) · Word document, 38 KB

**Verdugo Radiant Power**

18 September 2026

Crystal Dunn, Field Systems  
San Gabriel Backcountry Communications Cooperative

**Pinyon Saddle power unit, SP-231 rev 2: what we can commit to**

Dear Crystal,

Thank you for asking before you sign. The unit can carry your site, but we need two lines changed. We cannot make 85 W at every temperature on 3.6 kg of propane a day. The unit makes less as the air gets warmer, and the thin air at 2,140 m cools it less well. On 3.6 kg a day we expect about 98 W at -20 °C, just under 85 W at +5 °C and 67 W at +40 °C.

Your own load table shows a way through. The site draws 83 W only when the heaters are on, below +5 °C. Above that it draws 68 W. So we ask for these changes:

[TABLE]

**The 80 W step.** We expect 84 to 90 W there, but I only want to promise what I am sure of. If the unit ever ran right at 80 W with the heaters on, your battery bank would make up 3 W. That is about 72 Wh a day out of roughly 2,560.

**The summer propane.** The extra fuel is what keeps 70 W available on a hot day. At 4.2 kg a day your usable 646 kg lasts about 150 days, so the tanks need filling in May and topping up once before October. Someone also has to change two settings on the unit, fuel and fan, in May and again in October.

**The rest of the spec**

- **180 days unattended:** the propane lasts, to within a couple of kilos, with your 15 % held back. The unit is designed for it, but our longest run of this design so far is four days, so I cannot call it proven.

- **Delivery by 2 November:** yes, if your signed copy reaches us by the end of September. The main parts are on our shelf.

- **Noise and plinth:** not checked yet. We will measure the noise during the 72 hour run and confirm the plinth fit, and send you both before the unit ships.

- **72 hour run at our shop:** our shop is lower and the air is thicker, so the unit does better here. On a 24 °C day, on the winter setting, please count 73 W or more as a pass. We expect about 78 W.

These numbers are calculated. The same calculation comes within 2 % of what we measured on our last unit in June. One part, a glass sleeve around the burner tube, is new in this unit. We will test it before we build, and I will write to you straight away if it changes anything above.

If you agree, please sign below and send a copy back.

Sincerely,

Charlotte Schultz  
Verdugo Radiant Power

Changes to lines 2.1 and 2.4 agreed for the Cooperative: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_

## TR-60\_design\_workbook.xlsx

[Open the file](output/TR-60_design_workbook.xlsx) · Excel workbook, 865 KB

**Sheet: Front**

| TR-60 receiver design, VRP-412 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| San Gabriel Backcountry Communications Co-op, Pinyon Saddle, SP-231 rev 2 |   |   |   |   |   |   |
| Answer |   |   |   |   |   |   |
| 85 W at every temperature on 3.6 kg/day is not possible with this burner. On that fuel the unit makes 98 W at -20 °C, 84.7 W at +5 °C and 67 W at +40 °C. The site only draws 83 W when the heaters are on, below +5 °C, and 68 W above that. So the job works if Crystal splits the power line by … |   |   |   |   |   |   |
| Picks |   |   |   |   |   |   |
| Item | Pick | Why |   |   |   |   |
| Emitter | Bare SiC tube (RT-36-B) | Fits the air-swept cavity and is proven. The tungsten foil would burn up in air. The erbium tube makes about 25 W less. |   |   |   |   |
| Filter | EF-1880 | Light arrives at a slant, which slides the edge down to about 1.74 µm, right where the cells stop. 112 on the shelf. |   |   |   |   |
| Sleeve | Yes (FS-43-108) | Keeps long-wave heat off the cells and the tube hotter. Worth about 21 W at +5 °C. Not yet run on a bench. |   |   |   |   |
| Firing, winter | 150 g/h, fan 3 | The most the 3.6 kg/day allows. Fan 3 gives the best net and keeps the cell bonds under 85 °C. |   |   |   |   |
| Firing, May to October | 175 g/h, fan 4 | Carries the 68 W site load through +40 °C. Fan 4 is needed to hold the cells below 85 °C. |   |   |   |   |
| Wiring | 4 strings of 24, by ring | Two neighbouring rings per string, so cells in series see similar light. Wiring front to back like the TR-40 would cost about 20 W. |   |   |   |   |
| Cells | 96 of 107 usable | 11 of the 118 rejected or on hold, 11 spares. Serials on the Cell map sheet. |   |   |   |   |
| To buy | Nothing | All on the shelf. See Buy list. |   |   |   |   |
| At the battery, W |   |   |   |   |   |   |
| Ambient, °C | Setting | Predicted | Commit | Site load | Margin on commit | Hottest cell, °C |
| -20 | winter | 97.894 | 85 | 83 | 0.1517 | 17.2755 |
| -5 | winter | 89.9687 | 85 | 83 | 0.0585 | 33.9244 |
| 0 | winter | 87.3409 | 80 | 83 | 0.0918 | 39.4926 |
| 5 | winter | 84.7207 | 80 | 83 | 0.059 | 45.0701 |
| 25 | winter | 74.326 | 70 | 68 | 0.0618 | 67.4732 |
| 25 | summer | 83.5832 | 70 | 68 | 0.194 | 64.0311 |
| 40 | summer | 74.881 | 70 | 68 | 0.0697 | 80.41 |
| Check against the bench (TR-40-001) |   |   |   |   |   |   |
|   | Measured | This workbook | Rev C sheet |   |   |   |
| Tube T\_eff, °C | 1176 | 1175.2 | 1180 |   |   |   |
| Mean cell current, A | 2.568 | 2.5788 | 3.43 |   |   |   |
| Net at battery, W | 41.4 | 40.8858 | 78.3 |   |   |   |
| Before we promise |   |   |   |   |   |   |
| The sleeve has never been on a bench. Run tube and sleeve for 3 h before the cells are committed (Notes sheet has the pass number). If it falls short, the +5 °C line goes first. |   |   |   |   |   |   |
| Between -5 and +5 °C we expect 84 to 90 W but commit 80 W, a little under the 83 W the site draws with heaters on. The battery covers that gap. |   |   |   |   |   |   |
| Noise, plinth fit and 180 days of running have no data behind them yet. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are the ones to change. Everything else in the workbook recalculates from them. |   |   |   |
| Picks |   |   |   |
| Emitter | SiC |   | SiC, ErSiC or W\_AR (drop-down) |
| Filter | EF1880 |   | noFilter, EF1720, EF1800, EF1880, EF2050 or EF2300 (drop-down) |
| Silica sleeve | yes |   | yes or no (drop-down) |
| Firing rate, winter setting | 150 | g/h | 150 g/h x 24 h = 3.6 kg/day, the SP-231 line 2.4 limit |
| Fan setting, winter | 3 |   | 1 to 4 |
| Firing rate, summer setting (May to October) | 175 | g/h | Needs Crystal to agree 4.2 kg/day while the road is open |
| Fan setting, summer | 4 |   | 1 to 4 |
| Geometry (VRP-RCV-12-01 rev B, BR-118) |   |   |   |
| Emitter tube OD | 36 | mm | BR-118 note 4 |
| Heated length = receiver length | 108 | mm | BR-118 note 4 |
| Sleeve mean diameter | 42 | mm | 43 OD / 41 ID |
| Facet width, 12 facets | 15 | mm | Interface drawing |
| Cell active area | 1.44 | cm² | CA-G144 data sheet |
| Tube area | 122.145 | cm² | calculated |
| Sleeve area | 142.503 | cm² | calculated |
| Receiver area | 194.4 | cm² | calculated |
| Share of receiver that is live cell | 0.7111 |   | calculated |
| Light on the filter |   |   |   |
| Widest angle of arrival | 90 | ° | 90 = light arrives from every direction, which is what the cavity does and what the bench confirms. Type 8 to get the data sheet condition Rev C used |
| Effective index of the filter stack | 1.85 |   | Brea DS-07 |
| Filter edge offset | 0 | nm | Lot tolerance is +/-10 nm. Use it for what-if |
| Burner |   |   |   |
| Lost out of the open cavity ends | 0.06 |   | BR-118 note 5 |
| Burner map correction | 1 | x | Map repeats within 2 %. 0.98 = 2 % low |
| Heat carried by still air across the gaps | 0 | x | 0 = none, 1 = textbook still air. The TR-40 run fits 0 (see Bench). Not yet checked with a sleeve fitted |
| Hottest spot on tube above T\_eff | 45 | °C | BR-118 note 1 |
| Tube limit, anywhere | 1380 | °C | BR-118 note 4 |
| Sleeve limit | 1050 | °C | Parts list |
| Cooling |   |   |   |
| Site elevation | 2140 | m | SP-231 |
| Shop elevation (heatsink test) | 240 | m | HS-12 test record |
| Room temperature in the heatsink test | 24 | °C | HS-12 test record |
| Resistance that does not depend on air | 0.0227 | K/W | Fit to the four HS-12 points: R = r\_0 + r\_a x (rpm/1000)^-r\_m |
| Air side coefficient | 0.0588 | K/W | same fit |
| Air side exponent | 1.8029 |   | same fit. Thin air is treated as a slower fan, rpm x density ratio |
| Cooling correction | 1 | x | 1.05 = heatsink 5 % worse than the fit |
| Hottest cell above mean cell | 3.5 | °C | Worst facet 2 K + half of the 3 K axial spread |
| Cell and filter bond limit | 85 | °C | CA-G144 data sheet, continuous |
| Cell (CA-G144 data sheet) |   |   |   |
| Saturation current at 25 °C | 0 | A/cm² | data sheet |
| Ideality factor | 1.04 |   | data sheet |
| Series resistance | 0.011 | ohm·cm² | data sheet |
| Voc change with temperature | -0.0015 | V/°C | data sheet |
| Cell current correction | 1 | x | for what-if |
| Isc that goes with the EQE curve | 3.6 | A | data sheet typical at 2.50 A/cm². Each cell is scaled from this by its August flash value |
| Include TR-40 facet pattern (F11 ran 4 % bright) | 0 |   | 0 = assume all facets equal (used). 1 = apply the TR-40 pattern |
| Electrical |   |   |   |
| Wiring, array to charger | 0.98 |   | Parts list, BX-2 tab |
| Charger efficiency | 0.94 |   | BX-2, checked on TR-40-001 |
| Burner blower, igniter, controller | 6 | W | BR-118 note 8 |
| Charger tracking window, low | 6 | V | BX-2 |
| Charger tracking window, high | 11.5 | V | BX-2 |
| Charger absolute maximum | 16 | V | BX-2 |
| Charger input maximum | 10 | A | BX-2 |
| Fan table (HS-12 test record) |   |   |   |
| Fan setting | rpm | Fan power, W | Tested resistance at 240 m, K/W |
| 1 | 1250 | 1.5 | 0.062 |

… (3 more rows in the original file)

**Sheet: Choice**

| How the hot side was chosen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 36 combinations at the winter firing rate and fan, at site elevation. Sort order is as listed, the pick is shaded blue. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Emitter | Filter | Sleeve | Tube T\_eff, °C | Hottest spot, °C | Sleeve, °C | Heat into receiver, W | Mean cell Isc, A | Net at +5 °C, W | Net at +40 °C, W | Hottest cell at +40 °C | Survives outside air? | Tube and sleeve within limits? | Cells within limit? | Filter tiles on hand (need 96) |
| 1 | Bare SiC | No filter | no | 1062.78 | 1107.78 | none | 1185.55 | 2.0095 | 44.5811 | 33.4654 | 90.6121 | yes | yes | NO | none needed |
| 2 | Bare SiC | No filter | yes | 1093.49 | 1138.49 | 842.154 | 1156.68 | 2.2741 | 52.8909 | 40.3169 | 89.1061 | yes | yes | NO | none needed |
| 3 | Bare SiC | EF-1720 | no | 1119.71 | 1164.71 | none | 1132.03 | 1.9343 | 42.8907 | 32.2238 | 88.4483 | yes | yes | NO | 141 |
| 4 | Bare SiC | EF-1720 | yes | 1176.09 | 1221.09 | 837.885 | 1076.59 | 2.4994 | 60.8063 | 47.0328 | 85.4837 | yes | yes | NO | 141 |
| 5 | Bare SiC | EF-1800 | no | 1124.58 | 1169.58 | none | 1127.45 | 2.336 | 55.1372 | 42.2377 | 87.808 | yes | yes | NO | 30 |
| 6 | Bare SiC | EF-1800 | yes | 1179.64 | 1224.64 | 841.75 | 1072.91 | 2.9681 | 75.2629 | 58.8878 | 84.8028 | yes | yes | yes | 30 |
| 7 | Bare SiC | EF-1880 | no | 1127.92 | 1172.92 | none | 1124.31 | 2.609 | 63.4858 | 49.0686 | 87.3718 | yes | yes | NO | 112 |
| 8 | Bare SiC | EF-1880 | yes | 1181.84 | 1226.84 | 844.636 | 1070.64 | 3.2746 | 84.7174 | 66.6408 | 84.3649 | yes | yes | yes | 112 |
| 9 | Bare SiC | EF-2050 | no | 1130.77 | 1175.77 | none | 1121.64 | 2.8359 | 70.4361 | 54.7571 | 87.0071 | yes | yes | NO | 24 |
| 10 | Bare SiC | EF-2050 | yes | 1181.6 | 1226.6 | 849.541 | 1070.88 | 3.4876 | 91.2488 | 71.9881 | 84.1383 | yes | yes | yes | 24 |
| 11 | Bare SiC | EF-2300 | no | 1128.57 | 1173.57 | none | 1123.71 | 2.8121 | 69.6805 | 54.1321 | 87.1207 | yes | yes | NO | 24 |
| 12 | Bare SiC | EF-2300 | yes | 1172.11 | 1217.11 | 861.125 | 1080.69 | 3.3406 | 86.5569 | 68.1041 | 84.7167 | yes | yes | yes | 24 |
| 13 | Er2O3 on SiC | No filter | no | 1309.16 | 1354.16 | none | 911.012 | 2.1884 | 53.2599 | 41.3207 | 78.8723 | not proven | yes | yes | none needed |
| 14 | Er2O3 on SiC | No filter | yes | 1333.94 | 1378.94 | 833.195 | 873.275 | 2.3626 | 59.2603 | 46.39 | 77.0809 | not proven | yes | yes | none needed |
| 15 | Er2O3 on SiC | EF-1720 | no | 1333.43 | 1378.43 | none | 874.051 | 1.9642 | 46.5858 | 35.9013 | 77.5815 | not proven | yes | yes | 141 |
| 16 | Er2O3 on SiC | EF-1720 | yes | 1368.83 | 1413.83 | 782.335 | 816.954 | 2.2113 | 55.1353 | 43.1335 | 74.8901 | not proven | NO | yes | 141 |
| 17 | Er2O3 on SiC | EF-1800 | no | 1334.08 | 1379.08 | none | 873.066 | 2.2342 | 55.1751 | 43.0101 | 77.2229 | not proven | yes | yes | 30 |
| 18 | Er2O3 on SiC | EF-1800 | yes | 1368.32 | 1413.32 | 785.546 | 817.827 | 2.4948 | 64.2362 | 50.6822 | 74.5903 | not proven | NO | yes | 30 |
| 19 | Er2O3 on SiC | EF-1880 | no | 1335.02 | 1380.02 | none | 871.638 | 2.346 | 58.7525 | 45.9746 | 77.0315 | not proven | NO | yes | 112 |
| 20 | Er2O3 on SiC | EF-1880 | yes | 1368.75 | 1413.75 | 788.422 | 817.088 | 2.6117 | 68.0063 | 53.8128 | 74.4206 | not proven | NO | yes | 112 |
| 21 | Er2O3 on SiC | EF-2050 | no | 1336.87 | 1381.87 | none | 868.811 | 2.3947 | 60.3397 | 47.2966 | 76.8553 | not proven | NO | yes | 24 |
| 22 | Er2O3 on SiC | EF-2050 | yes | 1370 | 1415 | 797.714 | 814.978 | 2.6594 | 69.5705 | 55.1177 | 74.2753 | not proven | NO | yes | 24 |
| 23 | Er2O3 on SiC | EF-2300 | no | 1339.2 | 1384.2 | none | 865.268 | 2.4174 | 61.1119 | 47.9466 | 76.6794 | not proven | NO | yes | 24 |
| 24 | Er2O3 on SiC | EF-2300 | yes | 1371.11 | 1416.11 | 826.801 | 813.101 | 2.6721 | 70.0091 | 55.488 | 74.181 | not proven | NO | yes | 24 |
| 25 | W foil, AR coated | No filter | no | 1243.67 | 1288.67 | none | 1000.14 | 4.4968 | 123.857 | 99.0761 | 80.0184 | NO | yes | yes | none needed |
| 26 | W foil, AR coated | No filter | yes | 1250.32 | 1295.32 | 522.993 | 992.203 | 4.4404 | 122.316 | 97.8583 | 79.7428 | NO | yes | yes | none needed |
| 27 | W foil, AR coated | EF-1720 | no | 1330.64 | 1375.64 | none | 878.308 | 4.9766 | 141.992 | 114.734 | 74.2918 | NO | yes | yes | 141 |
| 28 | W foil, AR coated | EF-1720 | yes | 1333.5 | 1378.5 | 503.383 | 873.949 | 4.8422 | 137.896 | 111.385 | 74.2559 | NO | yes | yes | 141 |
| 29 | W foil, AR coated | EF-1800 | no | 1320.08 | 1365.08 | none | 894.387 | 5.4226 | 155.442 | 125.702 | 74.4856 | NO | yes | yes | 30 |
| 30 | W foil, AR coated | EF-1800 | yes | 1322.47 | 1367.47 | 505.716 | 890.74 | 5.2609 | 150.52 | 121.676 | 74.5075 | NO | yes | yes | 30 |
| 31 | W foil, AR coated | EF-1880 | no | 1310.25 | 1355.25 | none | 909.355 | 5.5884 | 160.117 | 129.44 | 74.9451 | NO | yes | yes | 112 |
| 32 | W foil, AR coated | EF-1880 | yes | 1312.43 | 1357.43 | 506.958 | 906.036 | 5.4117 | 154.749 | 125.051 | 74.9961 | NO | yes | yes | 112 |
| 33 | W foil, AR coated | EF-2050 | no | 1292.52 | 1337.52 | none | 935.088 | 5.4437 | 154.855 | 124.933 | 76.2046 | NO | yes | yes | 24 |
| 34 | W foil, AR coated | EF-2050 | yes | 1294.43 | 1339.43 | 512.706 | 932.495 | 5.2617 | 149.312 | 120.4 | 76.2923 | NO | yes | yes | 24 |
| 35 | W foil, AR coated | EF-2300 | no | 1275.68 | 1320.68 | none | 957.884 | 5.0756 | 142.831 | 114.907 | 77.5811 | NO | yes | yes | 24 |
| 36 | W foil, AR coated | EF-2300 | yes | 1276.13 | 1321.13 | 534.308 | 957.274 | 4.8758 | 136.676 | 109.859 | 77.7742 | NO | yes | yes | 24 |
| Why this one |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EF-1880: light reaches the filter from all directions, and at a slant the filter edge moves to shorter wavelength. The 1.88 µm edge lands near 1.74 µm in the cavity, close to the end of the cell response. The 1.72 µm edge lands near 1.59 µm and throws away good light. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sleeve: silica lets the useful light through and stops the long-wave heat. The tube runs hotter on the same propane. The sleeve itself stays some 200 °C under its limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tungsten foil: the numbers are the best on the sheet, but they were measured in argon-hydrogen. Our cavity is swept with outside air (interface drawing note 5). At these temperatures tungsten oxidizes and evaporates, and the oxide would coat the filters. It needs a sealed cavity, which the RCV-12 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Erbium tube: useful light in one narrow band only, so about 25 W less than the pick where it stays within limits. With the sleeve and a filter it runs the tube past 1380 °C. We have one sample with 200 h on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EF-2050 with the sleeve would make about 6 W more. We have 24 tiles and need 72 more at 4 weeks. Ordered 21 September they arrive 19 October, which leaves two weeks to bond, build, run 72 h and ship before 2 November. Not worth missing the gate for. It is the one to order for the 2027 units. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Settings**

| Operating point and the choice of firing rate and fan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Where the tube settles for the picks, then what each firing rate and fan setting gives. Fuel limit is 3.6 kg/day while the road is shut. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Emitter | Filter | Sleeve | Combination no. | Firing, g/h | Propane, kg/day | Tube T\_eff, °C | Hottest spot on tube, °C | Sleeve, °C | Heat into receiver, W | Photocurrent, A/cm² | Mean cell Isc, A (typical cell) | crossing row | Q-burner below | Q-burner above |
| Winter setting | SiC | EF1880 | yes | 8 | 150 | 3.6 | 1181.84 | 1226.84 | 844.636 | 1070.64 | 2.274 | 3.2746 | 10 | -28.6845 | 76.2181 |
| Summer setting | SiC | EF1880 | yes | 8 | 175 | 4.2 | 1213.81 | 1258.81 | 866.147 | 1174.52 | 2.6476 | 3.8125 | 11 | -65.7219 | 53.2207 |
| TR-40-001 as built | SiC | EF1720 | no | 3 | 190 | 4.56 | 1175.2 | 1220.2 | none | 1307.75 | 1.7996 | 2.5914 | 10 | -0.936 | 117.991 |
| Picks at 130 g/h | SiC | EF1880 | yes | 8 | 130 | 3.12 | 1150.26 | 1195.26 | 823.411 | 975.494 | 1.9451 | 2.801 | 9 | -0.9864 | 95.3955 |
| Picks at 140 g/h | SiC | EF1880 | yes | 8 | 140 | 3.36 | 1166.51 | 1211.51 | 834.334 | 1023.81 | 2.1097 | 3.0379 | 9 | -64.9064 | 33.3555 |
| Picks at 150 g/h | SiC | EF1880 | yes | 8 | 150 | 3.6 | 1181.84 | 1226.84 | 844.636 | 1070.64 | 2.274 | 3.2746 | 10 | -28.6845 | 76.2181 |
| Picks at 155 g/h | SiC | EF1880 | yes | 8 | 155 | 3.72 | 1188.76 | 1233.76 | 849.292 | 1092.53 | 2.3513 | 3.3859 | 10 | -58.177 | 47.5481 |
| Picks at 160 g/h | SiC | EF1880 | yes | 8 | 160 | 3.84 | 1195.57 | 1240.57 | 853.877 | 1114.07 | 2.4293 | 3.4982 | 10 | -87.6695 | 18.8781 |
| Picks at 165 g/h | SiC | EF1880 | yes | 8 | 165 | 3.96 | 1202.1 | 1247.1 | 858.267 | 1135.12 | 2.5058 | 3.6083 | 11 | -9.7919 | 107.036 |
| Picks at 170 g/h | SiC | EF1880 | yes | 8 | 170 | 4.08 | 1208.16 | 1253.16 | 862.343 | 1155.5 | 2.5784 | 3.7129 | 11 | -38.4619 | 79.4232 |
| Picks at 175 g/h | SiC | EF1880 | yes | 8 | 175 | 4.2 | 1213.81 | 1258.81 | 866.147 | 1174.52 | 2.6476 | 3.8125 | 11 | -65.7219 | 53.2207 |
| Picks at 180 g/h | SiC | EF1880 | yes | 8 | 180 | 4.32 | 1219.37 | 1264.37 | 869.885 | 1193.2 | 2.7169 | 3.9123 | 11 | -92.9819 | 27.0182 |
| Picks at 190 g/h | SiC | EF1880 | yes | 8 | 190 | 4.56 | 1229.98 | 1274.98 | 876.996 | 1229.92 | 2.8529 | 4.1082 | 12 | -25.3868 | 101.951 |
| Firing rate and fan trade for the picks, at site elevation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net at battery, W, with the hottest cell in °C. Uses the average cell times the string matching factor. The Range sheet does it string by string. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Firing, g/h | kg/day | Fan | Net at -20 °C | Net at +5 °C | Net at +25 °C | Net at +40 °C | Hottest cell at +40 °C | Cells within limit at +40 °C? |   |   |   |   |   |   |   |
| 150 | 3.6 | 2 | 97.5954 | 83.7325 | 72.7969 | 64.7102 | 96.5083 | NO |   |   |   |   |   |   |   |
| 150 | 3.6 | 3 | 97.9159 | 84.7174 | 74.323 | 66.6408 | 84.3649 | yes |   |   |   |   |   |   |   |
| 150 | 3.6 | 4 | 93.163 | 80.3563 | 70.2841 | 62.846 | 77.2782 | yes |   |   |   |   |   |   |   |
| 160 | 3.84 | 2 | 104.143 | 89.267 | 77.5326 | 68.8569 | 98.5929 | NO |   |   |   |   |   |   |   |
| 160 | 3.84 | 3 | 104.881 | 90.7396 | 79.605 | 71.3768 | 85.9555 | NO |   |   |   |   |   |   |   |
| 160 | 3.84 | 4 | 100.371 | 86.6661 | 75.8891 | 67.9303 | 78.5848 | yes |   |   |   |   |   |   |   |
| 170 | 4.08 | 2 | 110.314 | 94.4573 | 81.9498 | 72.7053 | 100.588 | NO |   |   |   |   |   |   |   |
| 170 | 4.08 | 3 | 111.467 | 96.419 | 84.5702 | 75.8155 | 87.4765 | NO |   |   |   |   |   |   |   |
| 170 | 4.08 | 4 | 107.201 | 92.631 | 81.1757 | 72.7172 | 79.8336 | yes |   |   |   |   |   |   |   |
| 175 | 4.2 | 2 | 113.14 | 96.826 | 83.9596 | 74.4494 | 101.504 | NO |   |   |   |   |   |   |   |
| 175 | 4.2 | 3 | 114.491 | 99.0217 | 86.84 | 77.841 | 88.1753 | NO |   |   |   |   |   |   |   |
| 175 | 4.2 | 4 | 110.341 | 95.3711 | 83.5998 | 74.9092 | 80.4071 | yes |   |   |   |   |   |   |   |
| 180 | 4.32 | 2 | 115.954 | 99.1811 | 85.954 | 76.178 | 102.404 | NO |   |   |   |   |   |   |   |
| 180 | 4.32 | 3 | 117.505 | 101.613 | 89.0983 | 79.8532 | 88.8608 | NO |   |   |   |   |   |   |   |
| 180 | 4.32 | 4 | 113.474 | 98.1014 | 86.0141 | 77.0901 | 80.9696 | yes |   |   |   |   |   |   |   |
| 190 | 4.56 | 2 | 121.399 | 103.724 | 89.7843 | 79.4846 | 104.178 | NO |   |   |   |   |   |   |   |
| 190 | 4.56 | 3 | 123.359 | 106.63 | 93.4624 | 83.7348 | 90.2114 | NO |   |   |   |   |   |   |   |
| 190 | 4.56 | 4 | 119.565 | 103.4 | 90.6917 | 81.3098 | 82.0775 | yes |   |   |   |   |   |   |   |
| Read-out: at 150 g/h fan 3 beats 2 and 4 at every temperature and is the only one of 2 and 3 that keeps the bond line under 85 °C on a +40 °C day. Above 150 g/h fan 3 runs the hottest cells past 85 °C, so the summer setting needs fan 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (83 more rows and more columns in the original file)

**Sheet: Range**

| What the unit makes at the battery terminals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| String by string with the cells as drawn, after wiring, charger, burner electrics and fan. Yellow commitment column is a decision, not a calculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter setting (road closed, about November to April) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ambient, °C | Elevation, m | Firing, g/h | Fan | Air density vs shop test | Cooling, K/W | Heat in, W | Photocurrent, A/cm² | Cell T, first pass | Cell T, second pass | String A, W | String B, W | String C, W | String D, W | Mean cell T, °C | Hottest cell, °C |
| -20 | 2140 | 150 | 3 | 0.9312 | 0.0355 | 1070.64 | 2.274 | 14.6293 | 13.791 | 21.0641 | 32.6982 | 35.243 | 31.3746 | 13.7755 | 17.2755 |
| -15 | 2140 | 150 | 3 | 0.9132 | 0.036 | 1070.64 | 2.274 | 20.0772 | 19.3298 | 20.5714 | 31.9144 | 34.3939 | 30.6254 | 19.3159 | 22.8159 |
| -10 | 2140 | 150 | 3 | 0.8958 | 0.0365 | 1070.64 | 2.274 | 25.5321 | 24.8778 | 20.0804 | 31.1325 | 33.5473 | 29.8776 | 24.8655 | 28.3655 |
| -5 | 2140 | 150 | 3 | 0.8791 | 0.0369 | 1070.64 | 2.274 | 30.994 | 30.435 | 19.5892 | 30.3526 | 32.7034 | 29.1315 | 30.4244 | 33.9244 |
| 0 | 2140 | 150 | 3 | 0.863 | 0.0374 | 1070.64 | 2.274 | 36.4629 | 36.0014 | 19.0993 | 29.575 | 31.8624 | 28.3873 | 35.9926 | 39.4926 |
| 5 | 2140 | 150 | 3 | 0.8475 | 0.0379 | 1070.64 | 2.274 | 41.9387 | 41.5771 | 18.6101 | 28.7999 | 31.0243 | 27.6454 | 41.5701 | 45.0701 |
| 10 | 2140 | 150 | 3 | 0.8326 | 0.0384 | 1070.64 | 2.274 | 47.4214 | 47.162 | 18.1215 | 28.0275 | 30.1894 | 26.9059 | 47.1569 | 50.6569 |
| 15 | 2140 | 150 | 3 | 0.8181 | 0.0389 | 1070.64 | 2.274 | 52.911 | 52.7561 | 17.6342 | 27.2577 | 29.3577 | 26.1687 | 52.753 | 56.253 |
| 20 | 2140 | 150 | 3 | 0.8042 | 0.0394 | 1070.64 | 2.274 | 58.4075 | 58.3594 | 17.1479 | 26.4908 | 28.5292 | 25.434 | 58.3585 | 61.8585 |
| 25 | 2140 | 150 | 3 | 0.7907 | 0.0399 | 1070.64 | 2.274 | 63.9109 | 63.972 | 16.6626 | 25.7269 | 27.7042 | 24.7022 | 63.9732 | 67.4732 |
| 30 | 2140 | 150 | 3 | 0.7776 | 0.0405 | 1070.64 | 2.274 | 69.421 | 69.5939 | 16.1785 | 24.966 | 26.8825 | 23.9732 | 69.5973 | 73.0973 |
| 35 | 2140 | 150 | 3 | 0.765 | 0.041 | 1070.64 | 2.274 | 74.938 | 75.2249 | 15.6956 | 24.2082 | 26.0644 | 23.2471 | 75.2307 | 78.7307 |
| 40 | 2140 | 150 | 3 | 0.7528 | 0.0415 | 1070.64 | 2.274 | 80.4617 | 80.8652 | 15.2141 | 23.4544 | 25.2509 | 22.524 | 80.8734 | 84.3734 |
| 24 | 240 | 150 | 3 | 1 | 0.034 | 1070.64 | 2.274 | 57.1248 | 57.0614 | 17.2604 | 26.6679 | 28.7204 | 25.6042 | 57.0604 | 60.5604 |
| Summer setting (May to October) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ambient, °C | Elevation, m | Firing, g/h | Fan | Air density vs shop test | Cooling, K/W | Heat in, W | Photocurrent, A/cm² | Cell T, first pass | Cell T, second pass | String A, W | String B, W | String C, W | String D, W | Mean cell T, °C | Hottest cell, °C |
| -20 | 2140 | 175 | 4 | 0.9312 | 0.0307 | 1174.52 | 2.6476 | 12.8298 | 11.7523 | 24.8194 | 38.4002 | 41.3567 | 36.8601 | 11.7323 | 15.2323 |
| -15 | 2140 | 175 | 4 | 0.9132 | 0.031 | 1174.52 | 2.6476 | 18.1359 | 17.1478 | 24.2606 | 37.5106 | 40.3932 | 36.0096 | 17.1293 | 20.6293 |
| -10 | 2140 | 175 | 4 | 0.8958 | 0.0313 | 1174.52 | 2.6476 | 23.4469 | 22.5495 | 23.7029 | 36.6235 | 39.4328 | 35.1611 | 22.5327 | 26.0327 |
| -5 | 2140 | 175 | 4 | 0.8791 | 0.0316 | 1174.52 | 2.6476 | 28.7626 | 27.9575 | 23.1459 | 35.739 | 38.4762 | 34.3148 | 27.9423 | 31.4423 |
| 0 | 2140 | 175 | 4 | 0.863 | 0.0319 | 1174.52 | 2.6476 | 34.0831 | 33.3716 | 22.5905 | 34.8575 | 37.5232 | 33.4715 | 33.3581 | 36.8581 |
| 5 | 2140 | 175 | 4 | 0.8475 | 0.0322 | 1174.52 | 2.6476 | 39.4084 | 38.792 | 22.0356 | 33.9791 | 36.5739 | 32.6312 | 38.7802 | 42.2802 |
| 10 | 2140 | 175 | 4 | 0.8326 | 0.0325 | 1174.52 | 2.6476 | 44.7384 | 44.2185 | 21.4825 | 33.1041 | 35.6281 | 31.7936 | 44.2085 | 47.7085 |
| 15 | 2140 | 175 | 4 | 0.8181 | 0.0328 | 1174.52 | 2.6476 | 50.0731 | 49.6513 | 20.9306 | 32.2325 | 34.6863 | 30.9588 | 49.6431 | 53.1431 |
| 20 | 2140 | 175 | 4 | 0.8042 | 0.0331 | 1174.52 | 2.6476 | 55.4125 | 55.0903 | 20.3796 | 31.3644 | 33.7483 | 30.1272 | 55.084 | 58.584 |
| 25 | 2140 | 175 | 4 | 0.7907 | 0.0335 | 1174.52 | 2.6476 | 60.7565 | 60.5354 | 19.8302 | 30.5 | 32.8148 | 29.2988 | 60.5311 | 64.0311 |
| 30 | 2140 | 175 | 4 | 0.7776 | 0.0338 | 1174.52 | 2.6476 | 66.1053 | 65.9868 | 19.2826 | 29.6394 | 31.8857 | 28.4737 | 65.9845 | 69.4845 |
| 35 | 2140 | 175 | 4 | 0.765 | 0.0341 | 1174.52 | 2.6476 | 71.4586 | 71.4444 | 18.7365 | 28.7827 | 30.961 | 27.6521 | 71.4441 | 74.9441 |
| 40 | 2140 | 175 | 4 | 0.7528 | 0.0344 | 1174.52 | 2.6476 | 76.8167 | 76.9082 | 18.192 | 27.9299 | 30.0407 | 26.8346 | 76.91 | 80.41 |
| Where the winter setting crosses the lines that matter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net falls to 85 W at ambient, °C |   |   |   |   |   | 4.467 | 5 |   |   |   |   |   |   |   |   |
| Net falls to the 83 W the site really draws with heaters on, °C |   |   |   |   |   | 8.2937 | 6 |   |   |   |   |   |   |   |   |
| Net falls to 70 W at ambient, °C |   |   |   |   |   | 33.4119 | 11 |   |   |   |   |   |   |   |   |
| Net falls to 68 W, the site load without heaters, °C |   |   |   |   |   | 37.3207 | 12 |   |   |   |   |   |   |   |   |
| Propane |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In the cage, kg (4 x 190) |   |   |   |   |   | 760 |   |   |   |   |   |   |   |   |   |
| Usable after the 15 % Crystal holds back, kg |   |   |   |   |   | 646 |   |   |   |   |   |   |   |   |   |
| 180 days at the winter setting, kg |   |   |   |   |   | 648 |   |   |   |   |   |   |   |   |   |
| Days on the usable gas at the summer setting |   |   |   |   |   | 153.81 |   |   |   |   |   |   |   |   |   |
| May to October (184 days) at the summer setting, kg |   |   |   |   |   | 772.8 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Bench**

| TR-40-001: what the bench measured and what this workbook says |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cell short circuit current, A, from Josiah's notes (yellow) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F11 | F12 | Ring / mean |
| R1 | 1.67 | 1.72 | 1.69 | 1.65 | 1.72 | 1.72 | 1.75 | 1.67 | 1.61 | 1.59 | 1.74 | 1.64 | 0.6545 |
| R2 | 2.17 | 2.2 | 2.16 | 2.11 | 2.22 | 2.19 | 2.23 | 2.1 | 2.17 | 2.15 | 2.2 | 2.14 | 0.845 |
| R3 | 2.58 | 2.54 | 2.66 | 2.45 | 2.63 | 2.56 | 2.57 | 2.58 | 2.59 | 2.6 | 2.76 | 2.57 | 1.0089 |
| R4 | 2.78 | 2.85 | 2.91 | 2.74 | 2.77 | 2.78 | 2.84 | 2.78 | 2.88 | 2.95 | 2.99 | 2.84 | 1.1069 |
| R5 | 2.89 | 3.04 | 2.9 | 2.99 | 3 | 2.91 | 2.95 | 3.01 | 2.97 | 2.96 | 3.17 | 3.03 | 1.1624 |
| R6 | 2.99 | 3.01 | 2.95 | 2.94 | 3.03 | 2.9 | 3.03 | 2.92 | 2.86 | 2.95 | 3.09 | 2.89 | 1.1539 |
| R7 | 2.86 | 2.74 | 2.79 | 2.76 | 2.69 | 2.82 | 2.87 | 2.65 | 2.83 | 2.82 | 2.95 | 2.73 | 1.0874 |
| R8 | 2.42 | 2.57 | 2.5 | 2.59 | 2.43 | 2.57 | 2.54 | 2.46 | 2.49 | 2.54 | 2.59 | 2.53 | 0.981 |
| Facet / mean | 0.991 | 1.0061 | 1.0008 | 0.9847 | 0.9974 | 0.9954 | 1.0115 | 0.9818 | 0.993 | 1.0008 | 1.046 | 0.9915 |   |
| Comparison |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reading |   |   | Measured | This workbook | Difference | Rev C sheet |   |   |   |   |   |   |   |
| Tube T\_eff, °C |   |   | 1176 | 1175.2 | -0.8032 | 1180 |   |   |   |   |   |   |   |
| Mean cell temperature, °C |   |   | 75 | 75.6174 | 0.6174 | 75 |   |   |   |   |   |   |   |
| Mean cell short circuit current, A |   |   | 2.568 | 2.5788 | 0.0042 | 3.43 |   |   |   |   |   |   |   |
| Array power, W |   |   | 55.2 | 54.6958 | -0.0091 | 95.3 |   |   |   |   |   |   |   |
| Array voltage, V |   |   | 8.53 | 8.4041 | -0.0148 |   |   |   |   |   |   |   |   |
| Array current, A |   |   | 6.47 | 6.5082 | 0.0059 |   |   |   |   |   |   |   |   |
| String A / B / C / D current, A |   |   | 1.66 / 1.64 / 1.59 / 1.58 | 1.67 / 1.65 / 1.61 / 1.59 |   |   |   |   |   |   |   |   |   |
| Net at battery, W |   |   | 41.4 | 40.8858 | -0.0124 | 78.3 |   |   |   |   |   |   |   |
| The tube temperature and the mean current are straight predictions. The ring-to-ring shape is taken from the bench map, so the string result shows that the mismatch explains the loss, not that we could have foreseen the shape. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fan setting on the run | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean April Voc of the pulled cells, V | 0.4913 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean April Isc of the pulled cells, A | 3.5825 |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat into receiver, W | 1307.75 |   |   |   |   |   |   |   |   |   |   |   |   |
| Resistance at shop, K/W | 0.0412 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean cell temperature, °C | 75.6174 |   |   |   |   |   |   |   |   |   |   |   |   |
| Photocurrent in the as-built strings, A/cm² | 1.7909 |   |   |   |   |   |   |   |   |   |   |   |   |
| Array power in facet strings, W | 54.6958 |   |   |   |   |   |   |   |   |   |   |   |   |
| Array voltage, V | 8.4041 |   |   |   |   |   |   |   |   |   |   |   |   |
| Array current, A | 6.5082 |   |   |   |   |   |   |   |   |   |   |   |   |
| Net at battery, W | 40.8858 |   |   |   |   |   |   |   |   |   |   |   |   |
| Same cells, no mismatch at all: array, W | 70.9899 |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the missing half went |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step |   |   | Array, W | Net at battery, W |   |   |   |   |   |   |   |   |   |
| Rev C sheet, filter taken at 8° and every cell at the mean current |   |   | 95.3 | 78.2904 |   |   |   |   |   |   |   |   |   |
| Light hits the filter from all directions, edge slides from 1.72 to about 1.59 µm, cells see a quarter less |   |   | 70.9899 | 55.8959 |   |   |   |   |   |   |   |   |   |
| Strings ran front to back, so each one is held to its R1 cell |   |   | 54.6958 | 40.8858 |   |   |   |   |   |   |   |   |   |
| Bench |   |   | 55.2 | 41.4 |   |   |   |   |   |   |   |   |   |
| Neither guess in the notes holds up. The retest shows the pulled cells are the same as in April (Isc, Voc and FF within 1 %), so they are not tired and not a bad lot. Better grade cells would not have fixed it. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cell map**

| Which cell goes where |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same view as the drawing: unrolled, seen from the emitter side, burner flange at the top. Every busbar (the + edge) faces the next higher facet, which is right in this view. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 | F11 | F12 | String |
| R1 | GS-2215 | GS-2219 | GS-2241 | GS-2250 | GS-2270 | GS-2289 | GS-2293 | GS-2302 | GS-2308 | GS-2316 | GS-2276 | GS-2331 | A |
| R2 | GS-2203 | GS-2210 | GS-2226 | GS-2228 | GS-2265 | GS-2266 | GS-2271 | GS-2301 | GS-2307 | GS-2311 | GS-2257 | GS-2328 | A |
| R3 | GS-2202 | GS-2223 | GS-2230 | GS-2245 | GS-2247 | GS-2251 | GS-2262 | GS-2273 | GS-2279 | GS-2323 | GS-2246 | GS-2327 | B |
| R4 | GS-2218 | GS-2232 | GS-2256 | GS-2258 | GS-2259 | GS-2261 | GS-2274 | GS-2310 | GS-2319 | GS-2321 | GS-2209 | GS-2324 | B |
| R5 | GS-2208 | GS-2213 | GS-2222 | GS-2252 | GS-2253 | GS-2260 | GS-2292 | GS-2294 | GS-2312 | GS-2317 | GS-2214 | GS-2329 | C |
| R6 | GS-2201 | GS-2238 | GS-2239 | GS-2268 | GS-2275 | GS-2278 | GS-2281 | GS-2283 | GS-2305 | GS-2314 | GS-2224 | GS-2315 | C |
| R7 | GS-2204 | GS-2207 | GS-2221 | GS-2234 | GS-2263 | GS-2267 | GS-2269 | GS-2298 | GS-2299 | GS-2304 | GS-2227 | GS-2326 | D |
| R8 | GS-2206 | GS-2225 | GS-2231 | GS-2244 | GS-2248 | GS-2249 | GS-2287 | GS-2303 | GS-2309 | GS-2318 | GS-2243 | GS-2320 | D |
| Why this way: the TR-40 map shows the end rings get far less light than the middle ones. A series string only carries what its dimmest cell makes, so each string stays in two neighbouring rings. Cells were sorted by Isc in blocks of 12 and the stronger block put in the dimmer ring of each pair. … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position list, in string order from + to - |   |   |   |   |   |   |   |   |   |   |   |   |   |
| String | Cell no. | Facet | Ring | Serial | Lot | Isc, A | Voc, V | Light in this ring (1 = mean) | Relative current | Charger input |   |   |   |
| A | 1 | F12 | R1 | GS-2331 | L26-05 | 3.64 | 0.485 | 0.6545 | 0.6618 | 1 |   |   |   |
| A | 2 | F11 | R1 | GS-2276 | L26-05 | 3.64 | 0.497 | 0.6545 | 0.6618 | 1 |   |   |   |
| A | 3 | F10 | R1 | GS-2316 | L26-05 | 3.64 | 0.488 | 0.6545 | 0.6618 | 1 |   |   |   |
| A | 4 | F9 | R1 | GS-2308 | L26-05 | 3.65 | 0.493 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 5 | F8 | R1 | GS-2302 | L26-05 | 3.65 | 0.493 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 6 | F7 | R1 | GS-2293 | L26-05 | 3.65 | 0.492 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 7 | F6 | R1 | GS-2289 | L26-05 | 3.64 | 0.489 | 0.6545 | 0.6618 | 1 |   |   |   |
| A | 8 | F5 | R1 | GS-2270 | L26-05 | 3.66 | 0.495 | 0.6545 | 0.6654 | 1 |   |   |   |
| A | 9 | F4 | R1 | GS-2250 | L26-03 | 3.65 | 0.494 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 10 | F3 | R1 | GS-2241 | L26-03 | 3.65 | 0.494 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 11 | F2 | R1 | GS-2219 | L26-03 | 3.66 | 0.49 | 0.6545 | 0.6654 | 1 |   |   |   |
| A | 12 | F1 | R1 | GS-2215 | L26-03 | 3.65 | 0.492 | 0.6545 | 0.6636 | 1 |   |   |   |
| A | 13 | F1 | R2 | GS-2203 | L26-03 | 3.48 | 0.489 | 0.845 | 0.8168 | 1 |   |   |   |
| A | 14 | F12 | R2 | GS-2328 | L26-05 | 3.46 | 0.489 | 0.845 | 0.8121 | 1 |   |   |   |
| A | 15 | F11 | R2 | GS-2257 | L26-03 | 3.45 | 0.492 | 0.845 | 0.8098 | 1 |   |   |   |
| A | 16 | F10 | R2 | GS-2311 | L26-05 | 3.45 | 0.488 | 0.845 | 0.8098 | 1 |   |   |   |
| A | 17 | F9 | R2 | GS-2307 | L26-05 | 3.45 | 0.487 | 0.845 | 0.8098 | 1 |   |   |   |
| A | 18 | F8 | R2 | GS-2301 | L26-05 | 3.51 | 0.49 | 0.845 | 0.8239 | 1 |   |   |   |
| A | 19 | F7 | R2 | GS-2271 | L26-05 | 3.49 | 0.49 | 0.845 | 0.8192 | 1 |   |   |   |
| A | 20 | F6 | R2 | GS-2266 | L26-03 | 3.51 | 0.491 | 0.845 | 0.8239 | 1 |   |   |   |
| A | 21 | F5 | R2 | GS-2265 | L26-03 | 3.49 | 0.493 | 0.845 | 0.8192 | 1 |   |   |   |
| A | 22 | F4 | R2 | GS-2228 | L26-03 | 3.48 | 0.49 | 0.845 | 0.8168 | 1 |   |   |   |
| A | 23 | F3 | R2 | GS-2226 | L26-03 | 3.48 | 0.49 | 0.845 | 0.8168 | 1 |   |   |   |
| A | 24 | F2 | R2 | GS-2210 | L26-03 | 3.49 | 0.491 | 0.845 | 0.8192 | 1 |   |   |   |
| B | 1 | F12 | R3 | GS-2327 | L26-05 | 3.8 | 0.493 | 1.0089 | 1.0649 | 1 |   |   |   |
| B | 2 | F11 | R3 | GS-2246 | L26-03 | 3.75 | 0.496 | 1.0089 | 1.0509 | 1 |   |   |   |
| B | 3 | F10 | R3 | GS-2323 | L26-05 | 3.86 | 0.493 | 1.0089 | 1.0817 | 1 |   |   |   |
| B | 4 | F9 | R3 | GS-2279 | L26-05 | 3.75 | 0.492 | 1.0089 | 1.0509 | 1 |   |   |   |
| B | 5 | F8 | R3 | GS-2273 | L26-05 | 3.76 | 0.495 | 1.0089 | 1.0537 | 1 |   |   |   |
| B | 6 | F7 | R3 | GS-2262 | L26-03 | 3.81 | 0.49 | 1.0089 | 1.0677 | 1 |   |   |   |
| B | 7 | F6 | R3 | GS-2251 | L26-03 | 3.77 | 0.495 | 1.0089 | 1.0565 | 1 |   |   |   |
| B | 8 | F5 | R3 | GS-2247 | L26-03 | 3.75 | 0.493 | 1.0089 | 1.0509 | 1 |   |   |   |
| B | 9 | F4 | R3 | GS-2245 | L26-03 | 3.79 | 0.496 | 1.0089 | 1.0621 | 1 |   |   |   |
| B | 10 | F3 | R3 | GS-2230 | L26-03 | 3.78 | 0.495 | 1.0089 | 1.0593 | 1 |   |   |   |
| B | 11 | F2 | R3 | GS-2223 | L26-03 | 3.76 | 0.491 | 1.0089 | 1.0537 | 1 |   |   |   |
| B | 12 | F1 | R3 | GS-2202 | L26-03 | 3.77 | 0.496 | 1.0089 | 1.0565 | 1 |   |   |   |
| B | 13 | F1 | R4 | GS-2218 | L26-03 | 3.56 | 0.491 | 1.1069 | 1.0946 | 1 |   |   |   |
| B | 14 | F12 | R4 | GS-2324 | L26-05 | 3.57 | 0.494 | 1.1069 | 1.0977 | 1 |   |   |   |
| B | 15 | F11 | R4 | GS-2209 | L26-03 | 3.56 | 0.491 | 1.1069 | 1.0946 | 1 |   |   |   |
| B | 16 | F10 | R4 | GS-2321 | L26-05 | 3.57 | 0.489 | 1.1069 | 1.0977 | 1 |   |   |   |
| B | 17 | F9 | R4 | GS-2319 | L26-05 | 3.57 | 0.493 | 1.1069 | 1.0977 | 1 |   |   |   |
| B | 18 | F8 | R4 | GS-2310 | L26-05 | 3.56 | 0.491 | 1.1069 | 1.0946 | 1 |   |   |   |
| B | 19 | F7 | R4 | GS-2274 | L26-05 | 3.56 | 0.493 | 1.1069 | 1.0946 | 1 |   |   |   |
| B | 20 | F6 | R4 | GS-2261 | L26-03 | 3.57 | 0.493 | 1.1069 | 1.0977 | 1 |   |   |   |
| B | 21 | F5 | R4 | GS-2259 | L26-03 | 3.57 | 0.49 | 1.1069 | 1.0977 | 1 |   |   |   |
| B | 22 | F4 | R4 | GS-2258 | L26-03 | 3.56 | 0.492 | 1.1069 | 1.0946 | 1 |   |   |   |

… (51 more rows in the original file)

**Sheet: Buy list**

| What Carol has to buy for this unit: nothing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Everything on the parts list for one unit is on the shelf (stock count 2026-09-10). Please set these quantities aside. |   |   |   |   |   |   |   |   |
| Item | Part no. | Needed | On hand | To buy | Left over | Unit cost, USD | Value used, USD | Remark |
| SiC radiant tube, bare | RT-36-B | 1 | 5 | 0 | 4 | 148 | 148 |   |
| Edge filter tile, EF-1880 | EF-1880-124 | 96 | 112 | 0 | 16 | 9.8 | 940.8 | 16 left for breakage. 4 weeks if more are needed, so count them before bonding starts |
| Fused silica sleeve 43 x 41 x 108 | FS-43-108 | 1 | 3 | 0 | 2 | 96 | 96 | Two left as spares. Keep one for Crystal's spares box |
| GaSb cells | CA-G144 | 96 | 107 | 0 | 11 | 21.5 | 2064 | On hand = usable cells only, see Cells sheet. 10 weeks, so handle the 11 spares with care |
| Corner flex jumper, 10 A | FJ-10 | 92 | 120 | 0 | 28 | 1.9 | 174.8 | 88 across corners + 4 ring to ring |
| Dual boost charger | BX-2 | 1 | 4 | 0 | 3 | 134 | 134 |   |
| Heatsink + fan set | HS-12 | 1 | 3 | 0 | 2 | 212 | 212 |   |
| Homerun tape, 15 A | HR-15 | about 1 m | roll | 0 |   |   |   |   |
| Gold mirror strip | AU-STRIP | as needed | roll | 0 |   |   |   |   |
|   |   |   |   |   |   | Total | 3769.6 |   |
| Not buying, and why |   |   |   |   |   |   |   |   |
| EF-2050 tiles: about 6 W better, but 72 short at 4 weeks. Too close to 2 November. If Crystal takes the 2027 option, order 168 (192 less the 24 on hand) in good time. |   |   |   |   |   |   |   |   |
| Better grade cells: the TR-40 cells were fine. The August list has 107 usable. |   |   |   |   |   |   |   |   |
| More tungsten foil: it cannot run in our air-swept cavity. |   |   |   |   |   |   |   |   |
| Not on the stock list, please check they are in the shop: filter bonding silicone, Kapton tape, thermistors, solder, thermal grease, propane for the 72 h run (about 11 kg). |   |   |   |   |   |   |   |   |

**Sheet: Cells**

| August flash list, sorted into use / spare / reject |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits: Isc 3.30 A, Voc 0.470 V, FF 0.69, shunt 8 ohm (data sheet minimums). Cracks, lifted fingers and chips into the active area are out. Cells on hold for Judy N. are left alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Lot | Isc, A | Voc, V | FF | Shunt, ohm | Flash date | Visual | Note | Visual or hold reject? (1 = yes) | Meets data sheet? (live) | Usable? (live) | Where it goes | Reason if not used | Count |   |
| GS-2201 | L26-03 | 3.63 | 0.488 | 0.733 | 21 | 2026-08-20 | ok |   | 0 | yes | yes | F1/R6 |   | Cells in list | 118 |
| GS-2202 | L26-03 | 3.77 | 0.496 | 0.733 | 46 | 2026-08-20 | ok |   | 0 | yes | yes | F1/R3 |   | Usable | 107 |
| GS-2203 | L26-03 | 3.48 | 0.489 | 0.729 | 20 | 2026-08-20 | ok |   | 0 | yes | yes | F1/R2 |   | Placed in receiver | 96 |
| GS-2204 | L26-03 | 3.54 | 0.494 | 0.738 | 41 | 2026-08-20 | ok |   | 0 | yes | yes | F1/R7 |   | Spares | 11 |
| GS-2205 | L26-03 | 3.71 | 0.485 | 0.737 | 30 | 2026-08-18 | crack | hairline, corner to busbar | 1 | yes | NO | Do not use | cracked | Not used | 11 |
| GS-2206 | L26-03 | 3.72 | 0.489 | 0.736 | 40 | 2026-08-18 | ok |   | 0 | yes | yes | F1/R8 |   | Placed but not usable (must be 0) | 0 |
| GS-2207 | L26-03 | 3.53 | 0.494 | 0.735 | 60 | 2026-08-18 | ok |   | 0 | yes | yes | F2/R7 |   |   |   |
| GS-2208 | L26-03 | 3.6 | 0.49 | 0.736 | 23 | 2026-08-19 | ok |   | 0 | yes | yes | F1/R5 |   |   |   |
| GS-2209 | L26-03 | 3.56 | 0.491 | 0.737 | 27 | 2026-08-18 | ok |   | 0 | yes | yes | F11/R4 |   |   |   |
| GS-2210 | L26-03 | 3.49 | 0.491 | 0.74 | 45 | 2026-08-18 | ok |   | 0 | yes | yes | F2/R2 |   |   |   |
| GS-2211 | L26-03 | 3.36 | 0.487 | 0.726 | 57 | 2026-08-20 | ok |   | 0 | yes | yes | Spare 10 |   |   |   |
| GS-2212 | L26-03 | 3.59 | 0.494 | 0.74 | 33 | 2026-08-19 | grid lift | 3 fingers lifted at busbar | 1 | yes | NO | Do not use | grid fingers lifted |   |   |
| GS-2213 | L26-03 | 3.6 | 0.493 | 0.739 | 51 | 2026-08-18 | ok |   | 0 | yes | yes | F2/R5 |   |   |   |
| GS-2214 | L26-03 | 3.57 | 0.491 | 0.735 | 46 | 2026-08-19 | ok |   | 0 | yes | yes | F11/R5 |   |   |   |
| GS-2215 | L26-03 | 3.65 | 0.492 | 0.737 | 25 | 2026-08-20 | ok |   | 0 | yes | yes | F1/R1 |   |   |   |
| GS-2217 | L26-03 | 3.6 | 0.491 | 0.734 | 20 | 2026-08-18 | chip | corner chip runs 1.5 mm into active area | 1 | yes | NO | Do not use | chip runs into active area |   |   |
| GS-2218 | L26-03 | 3.56 | 0.491 | 0.739 | 48 | 2026-08-19 | ok |   | 0 | yes | yes | F1/R4 |   |   |   |
| GS-2219 | L26-03 | 3.66 | 0.49 | 0.734 | 38 | 2026-08-18 | ok |   | 0 | yes | yes | F2/R1 |   |   |   |
| GS-2220 | L26-03 | 3.44 | 0.488 | 0.737 | 49 | 2026-08-19 | ok |   | 0 | yes | yes | Spare 1 |   |   |   |
| GS-2221 | L26-03 | 3.54 | 0.496 | 0.731 | 21 | 2026-08-20 | ok |   | 0 | yes | yes | F3/R7 |   |   |   |
| GS-2222 | L26-03 | 3.6 | 0.496 | 0.738 | 57 | 2026-08-20 | ok |   | 0 | yes | yes | F3/R5 |   |   |   |
| GS-2223 | L26-03 | 3.76 | 0.491 | 0.736 | 54 | 2026-08-20 | ok |   | 0 | yes | yes | F2/R3 |   |   |   |
| GS-2224 | L26-03 | 3.61 | 0.491 | 0.728 | 55 | 2026-08-20 | ok |   | 0 | yes | yes | F11/R6 |   |   |   |
| GS-2225 | L26-03 | 3.74 | 0.493 | 0.737 | 26 | 2026-08-18 | ok |   | 0 | yes | yes | F2/R8 |   |   |   |
| GS-2226 | L26-03 | 3.48 | 0.49 | 0.734 | 19 | 2026-08-20 | ok |   | 0 | yes | yes | F3/R2 |   |   |   |
| GS-2227 | L26-03 | 3.51 | 0.497 | 0.734 | 43 | 2026-08-18 | ok |   | 0 | yes | yes | F11/R7 |   |   |   |
| GS-2228 | L26-03 | 3.48 | 0.49 | 0.735 | 26 | 2026-08-20 | ok |   | 0 | yes | yes | F4/R2 |   |   |   |
| GS-2229 | L26-03 | 3.43 | 0.495 | 0.73 | 48 | 2026-08-19 | ok |   | 0 | yes | yes | Spare 3 |   |   |   |
| GS-2230 | L26-03 | 3.78 | 0.495 | 0.736 | 34 | 2026-08-19 | ok |   | 0 | yes | yes | F3/R3 |   |   |   |
| GS-2231 | L26-03 | 3.72 | 0.491 | 0.73 | 54 | 2026-08-20 | ok |   | 0 | yes | yes | F3/R8 |   |   |   |
| GS-2232 | L26-03 | 3.56 | 0.494 | 0.735 | 38 | 2026-08-19 | ok |   | 0 | yes | yes | F2/R4 |   |   |   |
| GS-2233 | L26-03 | 3.6 | 0.474 | 0.655 | 3 | 2026-08-19 | ok |   | 0 | NO | NO | Do not use | low FF, shunted |   |   |
| GS-2234 | L26-03 | 3.53 | 0.493 | 0.731 | 38 | 2026-08-19 | ok |   | 0 | yes | yes | F4/R7 |   |   |   |
| GS-2238 | L26-03 | 3.62 | 0.497 | 0.729 | 46 | 2026-08-19 | ok |   | 0 | yes | yes | F2/R6 |   |   |   |
| GS-2239 | L26-03 | 3.63 | 0.495 | 0.733 | 52 | 2026-08-18 | ok |   | 0 | yes | yes | F3/R6 |   |   |   |
| GS-2240 | L26-03 | 3.37 | 0.494 | 0.731 | 42 | 2026-08-19 | ok |   | 0 | yes | yes | Spare 9 |   |   |   |
| GS-2241 | L26-03 | 3.65 | 0.494 | 0.732 | 29 | 2026-08-19 | ok |   | 0 | yes | yes | F3/R1 |   |   |   |
| GS-2243 | L26-03 | 3.67 | 0.492 | 0.739 | 28 | 2026-08-19 | ok |   | 0 | yes | yes | F11/R8 |   |   |   |
| GS-2244 | L26-03 | 3.72 | 0.492 | 0.737 | 53 | 2026-08-20 | ok |   | 0 | yes | yes | F4/R8 |   |   |   |
| GS-2245 | L26-03 | 3.79 | 0.496 | 0.73 | 50 | 2026-08-20 | ok |   | 0 | yes | yes | F4/R3 |   |   |   |
| GS-2246 | L26-03 | 3.75 | 0.496 | 0.737 | 35 | 2026-08-18 | ok |   | 0 | yes | yes | F11/R3 |   |   |   |
| GS-2247 | L26-03 | 3.75 | 0.493 | 0.739 | 27 | 2026-08-20 | ok |   | 0 | yes | yes | F5/R3 |   |   |   |
| GS-2248 | L26-03 | 3.68 | 0.495 | 0.739 | 21 | 2026-08-18 | ok |   | 0 | yes | yes | F5/R8 |   |   |   |
| GS-2249 | L26-03 | 3.68 | 0.492 | 0.739 | 45 | 2026-08-19 | ok |   | 0 | yes | yes | F6/R8 |   |   |   |
| GS-2250 | L26-03 | 3.65 | 0.494 | 0.741 | 20 | 2026-08-20 | ok |   | 0 | yes | yes | F4/R1 |   |   |   |
| GS-2251 | L26-03 | 3.77 | 0.495 | 0.73 | 52 | 2026-08-18 | ok |   | 0 | yes | yes | F6/R3 |   |   |   |
| GS-2252 | L26-03 | 3.58 | 0.487 | 0.731 | 23 | 2026-08-19 | ok |   | 0 | yes | yes | F4/R5 |   |   |   |
| GS-2253 | L26-03 | 3.57 | 0.49 | 0.727 | 58 | 2026-08-18 | ok |   | 0 | yes | yes | F5/R5 |   |   |   |
| GS-2254 | L26-03 | 3.41 | 0.493 | 0.743 | 35 | 2026-08-19 | ok |   | 0 | yes | yes | Spare 6 |   |   |   |
| GS-2256 | L26-03 | 3.56 | 0.489 | 0.729 | 57 | 2026-08-19 | ok |   | 0 | yes | yes | F3/R4 |   |   |   |
| GS-2257 | L26-03 | 3.45 | 0.492 | 0.734 | 33 | 2026-08-19 | ok |   | 0 | yes | yes | F11/R2 |   |   |   |
| GS-2258 | L26-03 | 3.56 | 0.492 | 0.734 | 26 | 2026-08-20 | ok |   | 0 | yes | yes | F4/R4 |   |   |   |
| GS-2259 | L26-03 | 3.57 | 0.49 | 0.734 | 44 | 2026-08-19 | ok |   | 0 | yes | yes | F5/R4 |   |   |   |
| GS-2260 | L26-03 | 3.59 | 0.493 | 0.734 | 50 | 2026-08-19 | ok |   | 0 | yes | yes | F6/R5 |   |   |   |
| GS-2261 | L26-03 | 3.57 | 0.493 | 0.73 | 41 | 2026-08-19 | ok |   | 0 | yes | yes | F6/R4 |   |   |   |
| GS-2262 | L26-03 | 3.81 | 0.49 | 0.731 | 41 | 2026-08-19 | ok |   | 0 | yes | yes | F7/R3 |   |   |   |
| GS-2263 | L26-03 | 3.55 | 0.493 | 0.737 | 40 | 2026-08-20 | ok |   | 0 | yes | yes | F5/R7 |   |   |   |

… (61 more rows in the original file)

**Sheet: Strings**

| String current-voltage tables |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each string is 24 real cells in series. V(I) = sum of cell Voc + nkT·ΣLN(1 - I/Isc) - I·Rs, current capped at the weakest cell. Column pairs: relative current, ΣLN(1 - I/Isc). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A |   | B |   | C |   | D |   | Facets F1-F3 |   | Facets F4-F6 |   | Facets F7-F9 |   | Facets F10-F12 |
|   | as drawn |   | as drawn |   | as drawn |   | as drawn |   | if wired like the TR-40 |   | if wired like the TR-40 |   | if wired like the TR-40 |   | if wired like the TR-40 |
| ΣVoc, V  \|  ΣLN(rel) | 11.782 | -7.3598 | 11.825 | 1.7871 | 11.811 | 3.5595 | 11.82 | 0.8929 | 11.818 | -0.2481 | 11.816 | -0.2775 | 11.81 | -0.2728 | 11.794 |
| weakest cell, relative | 0.6618 |   | 1.0509 |   | 1.1527 |   | 1.0001 |   | 0.6636 |   | 0.6618 |   | 0.6636 |   | 0.6618 |
| share of weakest |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.7 | 0.4633 | -24.4405 | 0.7356 | -27.5884 | 0.8069 | -28.5518 | 0.7 | -26.9981 | 0.4645 | -16.1268 | 0.4633 | -16.083 | 0.4645 | -16.1505 | 0.4633 |
| 0.703 | 0.4652 | -24.6278 | 0.7388 | -27.8115 | 0.8103 | -28.7881 | 0.703 | -27.2136 | 0.4665 | -16.2314 | 0.4652 | -16.1871 | 0.4665 | -16.2553 | 0.4652 |
| 0.706 | 0.4672 | -24.8168 | 0.7419 | -28.0367 | 0.8138 | -29.0267 | 0.706 | -27.431 | 0.4685 | -16.3365 | 0.4672 | -16.2918 | 0.4685 | -16.3606 | 0.4672 |
| 0.709 | 0.4692 | -25.0073 | 0.7451 | -28.2641 | 0.8173 | -29.2678 | 0.709 | -27.6505 | 0.4705 | -16.4422 | 0.4692 | -16.397 | 0.4705 | -16.4666 | 0.4692 |
| 0.712 | 0.4712 | -25.1995 | 0.7483 | -28.4936 | 0.8207 | -29.5113 | 0.712 | -27.8719 | 0.4725 | -16.5485 | 0.4712 | -16.5028 | 0.4725 | -16.5731 | 0.4712 |
| 0.715 | 0.4732 | -25.3934 | 0.7514 | -28.7254 | 0.8242 | -29.7573 | 0.715 | -28.0955 | 0.4745 | -16.6554 | 0.4732 | -16.6093 | 0.4745 | -16.6803 | 0.4732 |
| 0.718 | 0.4752 | -25.589 | 0.7546 | -28.9594 | 0.8276 | -30.0058 | 0.718 | -28.3212 | 0.4765 | -16.763 | 0.4752 | -16.7163 | 0.4765 | -16.7881 | 0.4752 |
| 0.721 | 0.4772 | -25.7863 | 0.7577 | -29.1957 | 0.8311 | -30.2569 | 0.721 | -28.5491 | 0.4785 | -16.8712 | 0.4772 | -16.824 | 0.4785 | -16.8965 | 0.4772 |
| 0.724 | 0.4791 | -25.9855 | 0.7609 | -29.4344 | 0.8345 | -30.5107 | 0.724 | -28.7791 | 0.4805 | -16.98 | 0.4791 | -16.9323 | 0.4805 | -17.0056 | 0.4791 |
| 0.727 | 0.4811 | -26.1864 | 0.764 | -29.6756 | 0.838 | -30.7672 | 0.727 | -29.0114 | 0.4824 | -17.0895 | 0.4811 | -17.0413 | 0.4824 | -17.1153 | 0.4811 |
| 0.73 | 0.4831 | -26.3891 | 0.7672 | -29.9191 | 0.8415 | -31.0265 | 0.73 | -29.246 | 0.4844 | -17.1996 | 0.4831 | -17.1509 | 0.4844 | -17.2257 | 0.4831 |
| 0.733 | 0.4851 | -26.5938 | 0.7703 | -30.1652 | 0.8449 | -31.2886 | 0.733 | -29.4829 | 0.4864 | -17.3104 | 0.4851 | -17.2611 | 0.4864 | -17.3368 | 0.4851 |
| 0.736 | 0.4871 | -26.8004 | 0.7735 | -30.4138 | 0.8484 | -31.5536 | 0.736 | -29.7223 | 0.4884 | -17.4219 | 0.4871 | -17.3721 | 0.4884 | -17.4485 | 0.4871 |
| 0.739 | 0.4891 | -27.0089 | 0.7766 | -30.6651 | 0.8518 | -31.8215 | 0.739 | -29.964 | 0.4904 | -17.5341 | 0.4891 | -17.4837 | 0.4904 | -17.561 | 0.4891 |
| 0.742 | 0.4911 | -27.2194 | 0.7798 | -30.919 | 0.8553 | -32.0925 | 0.742 | -30.2082 | 0.4924 | -17.647 | 0.4911 | -17.5961 | 0.4924 | -17.6741 | 0.4911 |
| 0.745 | 0.493 | -27.432 | 0.7829 | -31.1757 | 0.8588 | -32.3666 | 0.745 | -30.455 | 0.4944 | -17.7606 | 0.493 | -17.7091 | 0.4944 | -17.788 | 0.493 |
| 0.748 | 0.495 | -27.6467 | 0.7861 | -31.4351 | 0.8622 | -32.6439 | 0.748 | -30.7044 | 0.4964 | -17.8749 | 0.495 | -17.8229 | 0.4964 | -17.9026 | 0.495 |
| 0.751 | 0.497 | -27.8635 | 0.7892 | -31.6974 | 0.8657 | -32.9243 | 0.751 | -30.9564 | 0.4984 | -17.99 | 0.497 | -17.9374 | 0.4984 | -18.018 | 0.497 |
| 0.754 | 0.499 | -28.0824 | 0.7924 | -31.9626 | 0.8691 | -33.2082 | 0.754 | -31.2111 | 0.5004 | -18.1059 | 0.499 | -18.0526 | 0.5004 | -18.1341 | 0.499 |
| 0.757 | 0.501 | -28.3036 | 0.7955 | -32.2307 | 0.8726 | -33.4954 | 0.757 | -31.4686 | 0.5024 | -18.2225 | 0.501 | -18.1686 | 0.5024 | -18.251 | 0.501 |
| 0.76 | 0.503 | -28.5271 | 0.7987 | -32.5019 | 0.876 | -33.786 | 0.76 | -31.7289 | 0.5043 | -18.3399 | 0.503 | -18.2854 | 0.5043 | -18.3687 | 0.503 |
| 0.763 | 0.505 | -28.7529 | 0.8019 | -32.7763 | 0.8795 | -34.0803 | 0.763 | -31.9921 | 0.5063 | -18.458 | 0.505 | -18.4029 | 0.5063 | -18.4872 | 0.505 |
| 0.766 | 0.5069 | -28.981 | 0.805 | -33.0538 | 0.883 | -34.3782 | 0.766 | -32.2582 | 0.5083 | -18.577 | 0.5069 | -18.5213 | 0.5083 | -18.6065 | 0.5069 |
| 0.769 | 0.5089 | -29.2116 | 0.8082 | -33.3346 | 0.8864 | -34.6798 | 0.769 | -32.5274 | 0.5103 | -18.6969 | 0.5089 | -18.6405 | 0.5103 | -18.7266 | 0.5089 |
| 0.772 | 0.5109 | -29.4447 | 0.8113 | -33.6187 | 0.8899 | -34.9853 | 0.772 | -32.7996 | 0.5123 | -18.8175 | 0.5109 | -18.7605 | 0.5123 | -18.8476 | 0.5109 |
| 0.775 | 0.5129 | -29.6803 | 0.8145 | -33.9063 | 0.8933 | -35.2947 | 0.775 | -33.075 | 0.5143 | -18.9391 | 0.5129 | -18.8813 | 0.5143 | -18.9695 | 0.5129 |
| 0.778 | 0.5149 | -29.9185 | 0.8176 | -34.1973 | 0.8968 | -35.6082 | 0.778 | -33.3537 | 0.5163 | -19.0615 | 0.5149 | -19.003 | 0.5163 | -19.0922 | 0.5149 |
| 0.781 | 0.5169 | -30.1594 | 0.8208 | -34.492 | 0.9002 | -35.9258 | 0.781 | -33.6357 | 0.5183 | -19.1848 | 0.5169 | -19.1256 | 0.5183 | -19.2158 | 0.5169 |
| 0.784 | 0.5188 | -30.403 | 0.8239 | -34.7903 | 0.9037 | -36.2477 | 0.784 | -33.921 | 0.5203 | -19.309 | 0.5188 | -19.2491 | 0.5203 | -19.3404 | 0.5188 |
| 0.787 | 0.5208 | -30.6494 | 0.8271 | -35.0924 | 0.9072 | -36.5739 | 0.787 | -34.2099 | 0.5223 | -19.4341 | 0.5208 | -19.3735 | 0.5223 | -19.4659 | 0.5208 |
| 0.79 | 0.5228 | -30.8987 | 0.8302 | -35.3984 | 0.9106 | -36.9047 | 0.79 | -34.5023 | 0.5243 | -19.5602 | 0.5228 | -19.4989 | 0.5243 | -19.5923 | 0.5228 |
| 0.793 | 0.5248 | -31.151 | 0.8334 | -35.7084 | 0.9141 | -37.2401 | 0.793 | -34.7984 | 0.5262 | -19.6873 | 0.5248 | -19.6252 | 0.5262 | -19.7198 | 0.5248 |
| 0.796 | 0.5268 | -31.4062 | 0.8365 | -36.0224 | 0.9175 | -37.5802 | 0.796 | -35.0982 | 0.5282 | -19.8154 | 0.5268 | -19.7525 | 0.5282 | -19.8482 | 0.5268 |
| 0.799 | 0.5288 | -31.6646 | 0.8397 | -36.3407 | 0.921 | -37.9252 | 0.799 | -35.4019 | 0.5302 | -19.9445 | 0.5288 | -19.8808 | 0.5302 | -19.9776 | 0.5288 |
| 0.802 | 0.5308 | -31.9261 | 0.8428 | -36.6632 | 0.9245 | -38.2752 | 0.802 | -35.7096 | 0.5322 | -20.0746 | 0.5308 | -20.0101 | 0.5322 | -20.1081 | 0.5308 |
| 0.805 | 0.5327 | -32.191 | 0.846 | -36.9902 | 0.9279 | -38.6305 | 0.805 | -36.0213 | 0.5342 | -20.2057 | 0.5327 | -20.1404 | 0.5342 | -20.2397 | 0.5327 |
| 0.808 | 0.5347 | -32.4591 | 0.8491 | -37.3217 | 0.9314 | -38.9911 | 0.808 | -36.3371 | 0.5362 | -20.338 | 0.5347 | -20.2719 | 0.5362 | -20.3723 | 0.5347 |
| 0.811 | 0.5367 | -32.7308 | 0.8523 | -37.6579 | 0.9348 | -39.3571 | 0.811 | -36.6573 | 0.5382 | -20.4714 | 0.5367 | -20.4044 | 0.5382 | -20.5061 | 0.5367 |
| 0.814 | 0.5387 | -33.006 | 0.8554 | -37.9989 | 0.9383 | -39.7289 | 0.814 | -36.9819 | 0.5402 | -20.6059 | 0.5387 | -20.538 | 0.5402 | -20.641 | 0.5387 |
| 0.817 | 0.5407 | -33.2849 | 0.8586 | -38.3449 | 0.9417 | -40.1065 | 0.817 | -37.311 | 0.5422 | -20.7416 | 0.5407 | -20.6728 | 0.5422 | -20.7771 | 0.5407 |
| 0.82 | 0.5427 | -33.5675 | 0.8618 | -38.696 | 0.9452 | -40.4901 | 0.82 | -37.6447 | 0.5442 | -20.8785 | 0.5427 | -20.8088 | 0.5442 | -20.9145 | 0.5427 |
| 0.823 | 0.5447 | -33.854 | 0.8649 | -39.0523 | 0.9487 | -40.88 | 0.823 | -37.9833 | 0.5462 | -21.0166 | 0.5447 | -20.9459 | 0.5462 | -21.053 | 0.5447 |
| 0.826 | 0.5466 | -34.1446 | 0.8681 | -39.4141 | 0.9521 | -41.2763 | 0.826 | -38.3268 | 0.5481 | -21.1559 | 0.5466 | -21.0843 | 0.5481 | -21.1928 | 0.5466 |
| 0.829 | 0.5486 | -34.4392 | 0.8712 | -39.7814 | 0.9556 | -41.6792 | 0.829 | -38.6753 | 0.5501 | -21.2966 | 0.5486 | -21.224 | 0.5501 | -21.3339 | 0.5486 |
| 0.832 | 0.5506 | -34.7381 | 0.8744 | -40.1545 | 0.959 | -42.0891 | 0.832 | -39.0292 | 0.5521 | -21.4386 | 0.5506 | -21.365 | 0.5521 | -21.4764 | 0.5506 |
| 0.835 | 0.5526 | -35.0414 | 0.8775 | -40.5335 | 0.9625 | -42.506 | 0.835 | -39.3884 | 0.5541 | -21.5819 | 0.5526 | -21.5073 | 0.5541 | -21.6202 | 0.5526 |
| 0.838 | 0.5546 | -35.3493 | 0.8807 | -40.9187 | 0.966 | -42.9304 | 0.838 | -39.7532 | 0.5561 | -21.7267 | 0.5546 | -21.651 | 0.5561 | -21.7655 | 0.5546 |
| 0.841 | 0.5566 | -35.6618 | 0.8838 | -41.3103 | 0.9694 | -43.3624 | 0.841 | -40.1238 | 0.5581 | -21.8729 | 0.5566 | -21.7961 | 0.5581 | -21.9122 | 0.5566 |
| 0.844 | 0.5586 | -35.9792 | 0.887 | -41.7084 | 0.9729 | -43.8023 | 0.844 | -40.5003 | 0.5601 | -22.0206 | 0.5586 | -21.9427 | 0.5601 | -22.0604 | 0.5586 |
| 0.847 | 0.5605 | -36.3016 | 0.8901 | -42.1133 | 0.9763 | -44.2504 | 0.847 | -40.883 | 0.5621 | -22.1698 | 0.5605 | -22.0907 | 0.5621 | -22.2102 | 0.5605 |
| 0.85 | 0.5625 | -36.6292 | 0.8933 | -42.5252 | 0.9798 | -44.7071 | 0.85 | -41.272 | 0.5641 | -22.3206 | 0.5625 | -22.2404 | 0.5641 | -22.3616 | 0.5625 |
| 0.853 | 0.5645 | -36.9623 | 0.8964 | -42.9444 | 0.9832 | -45.1726 | 0.853 | -41.6676 | 0.5661 | -22.4731 | 0.5645 | -22.3916 | 0.5661 | -22.5146 | 0.5645 |
| 0.856 | 0.5665 | -37.3009 | 0.8996 | -43.3711 | 0.9867 | -45.6473 | 0.856 | -42.07 | 0.5681 | -22.6272 | 0.5665 | -22.5445 | 0.5681 | -22.6693 | 0.5665 |

… (60 more rows and more columns in the original file)

**Sheet: Sensitivity**

| How far the prediction could move |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each line is this workbook recalculated with one input changed. The results are pasted values, so they do not follow later edits. To repeat one, type the change in Inputs. |   |   |   |   |   |   |   |
| Change | Input to change | Winter, +5 °C, W | Change, W | Winter, +25 °C, W | Change, W | Summer, +40 °C, W | Change, W |
| As designed |   | 84.7 |   | 74.3 |   | 74.9 |   |
| Burner map 2 % low \* | b\_adj 0.98 | 82.5 | -2.2 | 72.4 | -1.9 | 73 | -1.9 |
| Filter lot 10 nm short \* | edge\_off -10 | 84.2 | -0.6 | 73.8 | -0.5 | 74.4 | -0.5 |
| Filter lot 10 nm long | edge\_off +10 | 85.2 | 0.5 | 74.8 | 0.4 | 75.3 | 0.4 |
| Heatsink 5 % worse \* | r\_adj 1.05 | 83.8 | -0.9 | 73.4 | -0.9 | 73.9 | -1 |
| Cell current 1 % low \* | i\_adj 0.99 | 83.7 | -1 | 73.4 | -0.9 | 73.9 | -1 |
| Light arrives within 60° only, not from all directions | th\_max 60 | 90.3 | 5.5 | 79.3 | 5 | 79.9 | 5 |
| Filter taken at 8°, the Rev C way (known to be wrong) | th\_max 8 | 94.4 | 9.7 | 83 | 8.7 | 83.4 | 8.5 |
| Air in the gaps carries a quarter of the textbook heat | gas\_k 0.25 | 81.1 | -3.7 | 71 | -3.3 | 71.8 | -3.1 |
| Air in the gaps carries half of the textbook heat | gas\_k 0.5 | 77.4 | -7.3 | 67.8 | -6.6 | 68.8 | -6.1 |
| Air in the gaps carries all of the textbook heat (the bare TR-40 run rules this out) | gas\_k 1 | 70.7 | -14 | 61.7 | -12.6 | 62.7 | -12.2 |
| No sleeve | pick\_sl no | 63.5 | -21.2 | 55.2 | -19.1 | 56.3 | -18.6 |
| EF-2050 tiles instead | pick\_fl EF2050 | 91.2 | 6.5 | 80.2 | 5.8 | 80.5 | 5.6 |
| Winter firing 155 g/h (22 kg more gas over 180 days) | g\_win 155 | 87.7 | 3 | 77 | 2.6 | 74.9 | 0 |
| Everyday tolerances combined (root sum square of the downside lines marked \*) |   |   | -2.6476 |   | -2.3409 |   | -2.4207 |
| The commitments sit about 5 % (4 to 5 W) under the prediction. That covers the everyday tolerances. It does not cover the sleeve behaving much worse than calculated, which is why the first fire check in the Notes sheet comes before the cells go in. |   |   |   |   |   |   |   |

**Sheet: Notes**

- Method, assumptions and open points
- Method
- Tube temperature: the tube settles where the burner map (less 6 % out of the ends) meets the heat the receiver will take. Solved on a 25 °C grid in Hot side and interpolated.
- Radiation: diffuse grey-by-wavelength exchange between three nested surfaces (tube, sleeve, receiver). Without a sleeve this is the Rev C formula. Each wavelength is solved in closed form on the Exchange sheet.
- Sleeve: 1 mm silica wall, transmission and reflection from the file, what is left is absorbed. It floats to the temperature where it sheds what it absorbs.
- Filter: curves averaged over all directions (cosine weighted), edge at λ·√(1-sin²θ/1.85²). Rev C used the 8° curves as they stand. The uncoated and silica curves are not shifted.
- Cells: the Rev C diode model. Each cell is scaled by its August Isc and uses its August Voc. Voc moves -1.55 mV/°C. The small gain in current with temperature is left out.
- Strings: current limited by the weakest cell in each string. Light in each ring taken from the TR-40-001 map.
- Cooling: thin air carries less heat, so the fan is treated as turning slower in proportion to air density (pressure and temperature). At 2,140 m and +40 °C that takes fan 3 from 0.034 to 0.042 K/W.
- Changes from Rev C
- Filter angle, 6 % end loss, tube temperature solved instead of typed in, strings instead of one average cell, elevation, sleeve, and cell temperature solved instead of typed in.
- Assumptions to check
- The ring pattern of the TR-40 carries over to the TR-60. Same housing, same burner, but there was no sleeve then.
- No heat is carried by air across the gaps. The bare TR-40 fits that within the repeatability of the bench. The tube to sleeve gap is only 2.5 mm, so this is the largest unproven point. See Sensitivity.
- Firing rate and fan setting can be changed on site by whoever is there in May and October.
- HR-15 tape can be cut to length and tapped through an opening in the Kapton. The parts list does not say so in words.
- First fire check of the sleeve
- Fit a tube and a sleeve in the TR-40 housing with its EF-1720 boards, 150 g/h, 3 h. The tube should read T\_eff 1176 °C. 15 °C or more below that means air in the gaps is carrying heat and the finished unit will be about 7 W short at +5 °C: stop and recalculate with gas\_k before bonding cells.
- If the TR-40 boards can no longer be used, do the same check as the first firing of the TR-60. The number there is 1182 °C.
- Not covered by anything in the folder
- Noise at 10 m, fit to the plinth, and 180 days of running. The longest run of this design so far is the four day TR-40-001 test.
- Sources
- SP-231 rev 2, BR-118, TR-40-001 notes, Rev C sheet, parts/heatsink/charger file 2026-09-10, cell flash list 2026-08, optical data 2026-09-09, Brea DS-07 rev 5, CA-G144 rev 9, KRF-W50-AR 2025-11, VRP-RCV-12-01 rev B.

… (7 more sheets in the original file: Optical data, Burner, Angle, Filters, Exchange, Hot side, Planck)

## TR-60\_receiver\_wiring.dxf

[Open the file](output/TR-60_receiver_wiring.dxf) · CAD drawing (DXF), 331 KB

```
Drawing with 1,535 objects on the layers 0, Defpoints, SHEET, OUTLINE, CELL_CHIP, CELL_SITE, BUSBAR_POS, JUMPER_FJ10, TAPE_POS, TAPE_NEG, TAP, TERMINAL, TEXT, SERIAL, POLARITY, STRING_A, STRING_B, STRING_C, STRING_D, TUBE, SLEEVE, FILTER, DIM, CENTER
Text in the drawing:
VERDUGO RADIANT POWER
TR-60, VRP-412
RECEIVER CELL MAP AND WIRING, UNROLLED
SHEET 1 OF 2   2026-09-18   MODEL 1:1, PRINT 2:1 ON A3   DRAWN:          CHECKED:
F1
F2
F3
F4
F5
F6
F7
F8
F9
F10
F11
F12
R1
R1
R2
R2
R3
R3
R4
R4
R5
R5
R6
R6
R7
R7
R8
R8
A12
GS-2215
+
-
A13
GS-2203
+
-
B12
GS-2202
+
-
B13
GS-2218
+
-
C10
GS-2208
+
-
C23
GS-2201
+
-
D10
GS-2204
+
-
D23
GS-2206
+
-
A11
GS-2219
+
-
A24
GS-2210
+
-
B11
GS-2223
+
-
B24
GS-2232
+
-
C9
GS-2213
+
-
C22
GS-2238
+
-
D9
GS-2207
+
-
D22
GS-2225
+
-
A10
GS-2241
+
-
A23
GS-2226
+
-
B10
GS-2230
+
-
B23
GS-2256
+
-
C8
GS-2222
+
-
C21
GS-2239
+
-
D8
GS-2221
+
-
D21
GS-2231
+
-
A9
GS-2250
+
-
A22
GS-2228
+
-
B9
GS-2245
+
-
B22
GS-2258
+
-
C7
GS-2252
+
-
C20
GS-2268
+
-
D7
GS-2234
+
-
D20
GS-2244
+
-
A8
GS-2270
+
-
A21
GS-2265
+
-
B8
GS-2247
+
-
B21
GS-2259
+
-
C6
GS-2253
+
-
C19
GS-2275
+
-
D6
GS-2263
+
-
D19
GS-2248
+
-
A7
GS-2289
+
-
A20
GS-2266
+
-
B7
GS-2251
+
-
B20
GS-2261
+
-
C5
GS-2260
+
-
C18
GS-2278
+
-
D5
GS-2267
+
-
D18
GS-2249
+
-
A6
GS-2293
+
-
A19
GS-2271
+
-
B6
GS-2262
+
-
B19
GS-2274
+
-
C4
GS-2292
+
-
C17
GS-2281
+
-
D4
GS-2269
+
-
D17
GS-2287
+
-
A5
GS-2302
+
-
A18
GS-2301
+
-
B5
GS-2273
+
-
B18
GS-2310
+
-
C3
GS-2294
+
-
C16
GS-2283
+
-
D3
GS-2298
+
-
D16
GS-2303
+
-
A4
GS-2308
+
-
A17
GS-2307
+
-
B4
GS-2279
+
-
B17
GS-2319
+
-
C2
GS-2312
+
-
C15
GS-2305
+
-
D2
GS-2299
+
-
D15
GS-2309
+
-
A3
GS-2316
+
-
A16
GS-2311
+
-
B3
GS-2323
+
-
B16
GS-2321
+
-
C1
GS-2317
+
-
C14
GS-2314
+
-
D1
GS-2304
+
-
D14
GS-2318
+
-
A2
GS-2276
+
-
A15
GS-2257
+
-
B2
GS-2246
+
-
B15
GS-2209
+
-
C12
GS-2214
+
-
C13
GS-2224
+
-
D12
GS-2227
+
-
D13
GS-2243
+
-
A1
GS-2331
+
-
A14
GS-2328
+
-
B1
GS-2327
+
-
B14
GS-2324
+
-
C11
GS-2329
+
-
C24
GS-2315
+
-
D11
GS-2326
+
-
D24
GS-2320
+
-
+
TB1 +
TAP
TAP
-
TB1 -
+
TB2 +
-
TB2 -
to F1
to F12
to F1
to F12
to F1
to F12
to F1
to F12
to F1
to F12
to F1
to F12
BURNER FLANGE END
EXHAUST END.  SEEN FROM THE EMITTER SIDE.  LEFT EDGE JOINS RIGHT EDGE AT CORNER F12/F1.
TB1 + tape again
Busbar, cell front, PLUS. Faces the next higher facet on all 96 cells (right in this view)
FJ-10 jumper, 92 off: 88 across corners, 4 ring to ring (F1: R1-R2, R3-R4. F11: R5-R6, R7-R8)
HR-15 tape PLUS
HR-15 tape MINUS
Tap: tape soldered to string end, 8 off. No jumper there
A1 to A24 = order along string A from + to -. Same for B, C, D. TB1 carries A and B. TB2 carries C and D.
Black tap on a tape = the only contact. Everywhere else jumpers pass over the tape on its Kapton.
VERDUGO RADIANT POWER
TR-60, VRP-412
SECTION, DETAILS, CONNECTION LIST, BUILD NOTES
SHEET 2 OF 2   2026-09-18   MODEL 1:1, PRINT 2:1 ON A3   DRAWN:          CHECKED:
F1
F2
F3
F4
F5
F6
F7
F8
F9
F10
F11
F12
TB1 +
TB1 -
TB2 +
TB2 -
Tube RT-36-B
OD 36.0
Sleeve FS-43-108
OD 43 / ID 41, fitted
SECTION A-A, SEEN FROM BURNER FLANGE
Filter face 56.0, board face 60.0 across flats. Dots = HR-15 tapes
DETAIL B: CORNER JUMPER, SECTION, NOT TO SCALE
AlN board, Fn
cell
EF-1880 tile
AlN board, Fn+1
cell
EF-1880 tile
FJ-10: busbar of Fn to back pad of Fn+1
busbar, PLUS
back pad, MINUS
HR-15 tape, where fitted
DETAIL C: RING TO RING ON F1 AND F11, SEEN FROM THE EMITTER, TWICE MODEL SIZE
upper cell (R1, R3, R5, R7)
lower cell (R2, R4, R6, R8)
back pad of the upper cell, 0.9 mm into the gap
between rings. Keep it off the upper busbar
FJ-10 trimmed, down onto the first 3 mm of the lower
busbar. Kapton under it at the chip edge, so it does
not touch the side of the lower cell
STRINGS TO TERMINALS
TB1 +
TB1 -
A: 24 cells
R1 then R2
B: 24 cells
R3 then R4
TB2 +
TB2 -
C: 24 cells
R5 then R6
D: 24 cells
R7 then R8
TB1 to charger input 1, TB2 to input 2.
Minus joins in the charger, not here.
DETAIL D: ONE SITE, mm
site 15.0 wide x 13.5 along the tube
active 12 x 12, centred on the site
chip 13.2 x 12.4: edge to site edge
1.3 left, 0.5 right (busbar side)
CONNECTION LIST (current path followed from + to -, facet numbers count DOWN)
String
+ end, tap
First ring, 11 corner jumpers
Ring jumper
Second ring, 11 corner jumpers
- end, tap
Tapes
A
F12/R1 busbar
F12, F11 ... F2, F1 / R1
F1: R1 to R2
F1, F12, F11 ... F2 / R2
F2/R2 back pad
+ F12/F1, - F1/F2
B
F12/R3 busbar
F12, F11 ... F2, F1 / R3
F1: R3 to R4
F1, F12, F11 ... F2 / R4
F2/R4 back pad
+ F12/F1, - F1/F2
C
F10/R5 busbar
F10 ... F1, F12, F11 / R5
F11: R5 to R6
F11, F10 ... F1, F12 / R6
F12/R6 back pad
+ F10/F11, - F11/F12
D
F10/R7 busbar
F10 ... F1, F12, F11 / R7
F11: R7 to R8
F11, F10 ... F1, F12 / R8
F12/R8 back pad
+ F10/F11, - F11/F12
BUILD NOTES
1  Every cell the same way round: busbar toward the next higher facet, right when you face the cell with the burner end up.
2  Check the serial on each cell against sheet 1 before it is soldered. One wrong cell holds back 24.
3  Tapes first: lay HR-15 in its groove from the flange end and cut it just past its last tap (TB1 + R3, TB1 - R4,
    TB2 + R7, TB2 - R8). Open the Kapton only at the taps, on the side of the cell that is tapped. Then jumpers over the top.
4  Corners left without a jumper: F12/F1 at R1, R3.  F1/F2 at R2, R4.  F10/F11 at R5, R7.  F11/F12 at R6, R8.
5  Tile: one EF-1880 per cell, centred on the 12 x 12 active area, clear of the jumper. Cell and tile bond: 85 °C maximum.
6  Gold strip goes on last, in the gaps. It conducts. Kapton under it, and no contact with pads, busbars or jumpers.
7  Keep the thermistor holes at F1, F5, F9 between R4 and R5 open.
8  Sleeve on the saddles, tube inside it. Clean gloves, no fingerprints on the silica.
CHECKS BEFORE AND AT FIRST FIRE
a  Lamp on one string at a time, before its tap is closed: about 24 x one cell, + at the tap end shown.
b  Meter: TB1 to TB2 plus, open. Any terminal to heatsink, open. Gold strip to any pad, open.
c  First fire in shop (24 °C room, 150 g/h, fan 3, 3 h): tube T_eff 1182 °C, thermistors near 57 °C,
    TB1 near 8.3 V 5.3 A, TB2 near 8.3 V 6.6 A, 78 W at the battery.
d  Tube 15 °C or more low, or either input 5 % low: stop and tell Charlotte.
SPARES, in this order: 2220, 2330, 2229, 2264, 2306, 2254, 2285, 2300, 2240, 2211, 2288 (all GS-)
DO NOT USE: 2205, 2212, 2217, 2233, 2290, 2295, 2313, 2322.  HOLD FOR JUDY N.: 2272, 2282, 2325
```

## TR-60\_receiver\_wiring.pdf

[Open the file](output/TR-60_receiver_wiring.pdf) · PDF, 2.7 MB

2 drawn or scanned pages (2,761 KB).
