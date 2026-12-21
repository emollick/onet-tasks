# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LC7\_RevD\_calc.xlsx

[Open the file](output/LC7_RevD_calc.xlsx) · Excel workbook, 182 KB

**Sheet: Summary**

| LC7 Rev D sizing: results against REQ-004 r4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number on this sheet is a formula. Change a yellow or green cell on sheet Inputs and it updates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirements across the window (edge loss mean ± 3 sigma, device layer 25.0 ± 0.5 µm, VMOD 2.94 to 3.06 V) |   |   |   |   |   |   |   |   |   |   |   | Across the edge-loss window (25.0 µm layer, 3.00 V) |   |   |   |
| Item | Limit | Rev C nominal | Rev C low | Rev C high | Rev D nominal | Rev D low | Rev D high | Rev D result | Rev D with a further ±0.01 µm lot shift and ±2% stiffness, low | high | Result | Position in window | -3 sigma | -2 sigma | -1 sigma |
| R1 resonance, front end running (Hz) | 2,350 ± 200 | 1591 | 1142.34 | 2043.49 | 2337.59 | 2220.14 | 2455.46 | PASS | 2179.27 | 2498.77 | PASS | Rev D resonance (Hz) | 2447.9 | 2411.15 | 2374.37 |
| R2 electronics noise (µg/√Hz) | ≤ 15, every die | 8.1076 | 4.3874 | 12.7167 | 13.5346 | 12.824 | 14.1889 | PASS | 12.7758 | 14.1889 | PASS | Rev D noise (µg/√Hz) | 13.8196 | 13.7344 | 13.6394 |
| R3 fine trim needed for 200 mV/g | 0.80 to 1.25 | 0.9887 | 0.5351 | 1.5508 | 0.9145 | 0.8665 | 0.9587 | PASS | 0.8632 | 0.9587 | PASS | Rev D fine trim | 0.9338 | 0.928 | 0.9216 |
| R4 release ratio at the stop | above 1 | 0.9468 | 0.6054 | 1.3793 | 1.3823 | 1.3007 | 1.4611 | PASS | 1.2657 | 1.4983 | PASS | Rev D release ratio | 1.4033 | 1.3972 | 1.3902 |
| R5 scale factor (fF/g) | ≥ 45 | 50.5696 | 32.2411 | 93.4491 | 27.3373 | 26.0768 | 28.8521 | FAIL | 26.0768 | 28.9609 | FAIL | Rev D scale factor (fF/g) | 26.7735 | 26.9396 | 27.1273 |
| R6 static pull-in / VMOD | ≥ 1.5 | 1.6267 | 1.3109 | 1.9473 | 2.1343 | 2.0868 | 2.176 | PASS | 2.0658 | 2.1903 | PASS | Rev D pull-in / VMOD | 2.1325 | 2.1339 | 2.1346 |
| R7 capacitance per side (pF) | ≤ 2.0 | 1.7222 | 1.6562 | 1.7925 | 1.8338 | 1.7626 | 1.9098 | PASS | 1.7626 | 1.9098 | PASS | Rev D capacitance (pF) | 1.8807 | 1.8648 | 1.8491 |
| R5 is the one that gives. It was copied from the Rev C median and is not needed for R2 or R3. See sheet Trade\_g1, row 17 on. R4 is the static condition; add the drop test to confirm it. |   |   |   |   |   |   |   |   |   |   |   | Rev C resonance (Hz) | 2035.22 | 1885.72 | 1737.72 |
|   |   |   |   |   |   |   |   |   |   |   |   | Rev C beam +0.7, resonance (Hz) | 2821.77 | 2664.76 | 2509.63 |
| Drawn dimensions (µm) |   |   |   |   |   |   |   |   |   |   |   | R1 lower limit | 2150 | 2150 | 2150 |
| Dimension |   | Rev C | Rev D | Change |   |   |   |   |   |   |   | R1 upper limit | 2550 | 2550 | 2550 |
| Spring beam width |   | 3.6 | 4.4 | 0.8 |   |   |   |   |   |   |   | Sigma | -3 | -2 | -1 |
| Spring beam length |   | 300 | 332 | 32 |   |   |   |   |   |   |   |   |   |   |   |
| Trench, outer beam to field |   | 40 | 4 | -36 |   |   |   |   |   |   |   |   |   |   |   |
| Trench, inner beam to plate |   | 30 | 4 | -26 |   |   |   |   |   |   |   |   |   |   |   |
| Trench, between beams (fold) |   | 20 | 4 | -16 |   |   |   |   |   |   |   |   |   |   |   |
| Truss height |   | 20 | 16 | -4 |   |   |   |   |   |   |   |   |   |   |   |
| Plate width |   | 1252.8 | 1335.2 | 82.4 |   |   |   |   |   |   |   |   |   |   |   |
| Finger pairs per bank |   | 32 | 34 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap g1 |   | 2.8 | 2.7 | -0.1 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap g2 |   | 8 | 8.5 | 0.5 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap |   | 2 | 2 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole side |   | 8 | 8 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Release holes, count |   | 1313 | 1392 | 79 |   |   |   |   |   |   |   |   |   |   |   |
| The suggestions in the thread, same model, worst case in the window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Design |   | Resonance low (Hz) | Resonance high (Hz) | Noise worst (µg/√Hz) | Release ratio worst | Scale factor low (fF/g) | Capacitance worst (pF) | Fails |   |   |   |   |   |   |   |
| Rev D |   | 2220.14 | 2455.46 | 14.1889 | 1.3007 | 26.0768 | 1.9098 | R5 |   |   |   |   |   |   |   |
| Rev C |   | 1142.34 | 2043.49 | 12.7167 | 0.6054 | 32.2411 | 1.7925 | R1 R3 R4 R5 R6 |   |   |   |   |   |   |   |
| Rev C, beam +0.7 only |   | 1900.07 | 2827.74 | 21.9748 | 1.2882 | 16.8375 | 1.7925 | R1 R2 R3 R5 |   |   |   |   |   |   |   |
| Rev D, g1 at 2.4 |   | 2151.54 | 2384.92 | 10.4713 | 0.4248 | 35.3348 | 2.04 | R3 R4 R5 R7 |   |   |   |   |   |   |   |
| What-if column |   | 2220.14 | 2455.46 | 14.1889 | 1.3007 | 26.0768 | 1.9098 | R5 |   |   |   |   |   |   |   |
| What is different from the Rev C calc sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Modulus 169 GPa, not 160. LC7 is single crystal with beams along &lt;110&gt;; 160 was the Rev A polysilicon value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Etched dimensions, not drawn. Each edge takes the loss measured for the trench it faces. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • The 3 V carrier is included. It softens the spring, so a Rev C die that probes at 1,825 Hz with 1 V bias runs near 1,630 Hz in the module. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Latching is checked at the stop, where the sense gap is smallest. The old pull-in check gave Rev C 1.88 and says nothing about this. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Pads, routing and fringe are included in the 2.0 pF check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Finite-element check of one folded spring (plane stress, crystal properties) outside this workbook: the stubbier Rev D beams are 1.2% softer than the beam formula scaled from Rev C, about -14 Hz. That is inside the ±2% stiffness cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs. Drawn dimensions in µm |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are typed in and can be changed. Everything else in the workbook follows. To try a number without touching Rev D, change column G and read sheet WhatIf\_window. |   |   |   |   |   |   |   |
| Parameter | Unit | Rev C | Rev D | Rev C with beam +0.7 | Rev D with g1 = 2.4 | What-if (starts as Rev D) | Source / note |
| Spring beam width | µm | 3.6 | 4.4 | 4.3 | 4.4 | 4.4 | Inner and outer beams the same |
| Spring beam length | µm | 300 | 332 | 300 | 332 | 332 | PM anchor top edge (y = 60) to truss |
| Trench, outer beam to field (FLD) | µm | 40 | 4 | 39.65 | 4 | 4 | OMF rule DEV.3: 4.0 or more |
| Trench, inner beam to plate | µm | 30 | 4 | 29.65 | 4 | 4 | DEV.3 |
| Trench, inner beam to outer beam (fold) | µm | 20 | 4 | 19.3 | 4 | 4 | DEV.3 |
| Truss height (y) | µm | 20 | 16 | 20 | 16 | 16 | Cut from 20 to keep the longer spring clear of the FLD pad |
| PM anchor inner face, x | µm | 680 | 680 | 680 | 680 | 680 | Fixed by METAL1 edge at 690 and MET.1 (10) |
| Plate width (x) | µm | 1252.8 | 1335.2 | 1252.8 | 1335.2 | 1335.2 | Follows from anchor face, fold, beam, plate trench |
| Plate height (y) | µm | 800 | 800 | 800 | 800 | 800 | Held by REQ-004 |
| Tab height (y) | µm | 120 | 120 | 120 | 120 | 120 | Layout |
| Release holes, count |   | 1313 | 1392 | 1313 | 1392 | 1392 | Rev D: 48 x 29, pitch 27.81 x 27.57 |
| Release hole side | µm | 8 | 8 | 8 | 8 | 8 | Kept: this hole and spacing released cleanly on L2607 |
| Finger width | µm | 4 | 4 | 4 | 4 | 4 | Held |
| Finger length | µm | 215 | 215 | 215 | 215 | 215 | Held |
| Finger overlap | µm | 200 | 200 | 200 | 200 | 200 | Held |
| Finger pairs per bank (4 banks) |   | 32 | 34 | 32 | 34 | 34 | Two banks per side |
| Sense gap g1 | µm | 2.8 | 2.7 | 2.8 | 2.4 | 2.7 |   |
| Back gap g2 | µm | 8 | 8.5 | 8 | 8.5 | 8.5 |   |
| Stop gap | µm | 2 | 2 | 2 | 2 | 2 | At OMF minimum trench DEV.1 (no waiver) |
| Fixed-finger busbar length | µm | 620 | 652 | 620 | 652 | 652 | Layout, sets pad and routing capacitance |
| AFE212 gain code |   | 4 | 6 | 6 | 6 | 6 | Set at module calibration |
| Material, electronics and window |   |   |   |   |   |   |   |
| Parameter | Unit | Value |   |   |   |   | Source / note |
| Young's modulus, beam direction | GPa | 169 |   |   |   |   | Single crystal &lt;110&gt;. Beams run along die y, perpendicular to the &lt;110&gt; flat. Rev C sheet used 160, the Rev A polysilicon value |
| Density | kg/m3 | 2330 |   |   |   |   |   |
| Permittivity | F/m | 0 |   |   |   |   |   |
| Standard gravity | m/s2 | 9.8066 |   |   |   |   |   |
| Fringe factor on finger capacitance |   | 1.0437 |   |   |   |   | Fitted: L2607 C1/C2 less pads, over parallel plate (sheet Validation, cell N6) |
| Pads and routing, Rev C busbar | pF | 0.412 |   |   |   |   | Open-pad structure, probe file. Scaled by busbar + pad area for other busbar lengths |
| VMOD typical | V | 3 |   |   |   |   | AFE212 |
| VMOD min | V | 2.94 |   |   |   |   | AFE212 |
| VMOD max | V | 3.06 |   |   |   |   | AFE212 |
| Device layer nominal | µm | 25 |   |   |   |   | OMF-DR-025 |
| Device layer min | µm | 24.5 |   |   |   |   |   |
| Device layer max | µm | 25.5 |   |   |   |   |   |
| Window half width | sigma | 3 |   |   |   |   | REQ-004 section 3: L2607 mean ± 3 sigma over all sites |
| Resonance target | Hz | 2350 |   |   |   |   | REQ-004 R1 |
| Resonance band ± | Hz | 200 |   |   |   |   | REQ-004 R1 |
| Noise limit | µg/√Hz | 15 |   |   |   |   | REQ-004 R2 |
| Module output | mV/g | 200 |   |   |   |   | REQ-004 R3 |
| Scale factor wanted | fF/g | 45 |   |   |   |   | REQ-004 R5 |
| Pull-in / VMOD | x | 1.5 |   |   |   |   | REQ-004 R6 |

**Sheet: Etch**

| Edge loss against drawn trench width, lot L2607 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Loss per edge = (drawn - average of top and bottom) / 2, LT-5.0 structure, all 39 sites. Rows OMF marked "disregard" are left out and their repeats used. |   |   |   |   |   |   |   |   |
| Drawn trench each side (µm) | ln(trench) | Mean loss per edge (µm) | Sigma over sites (µm) | Taper, top less bottom width (µm) | Sites | Loss at -3 sigma | Loss at +3 sigma | Mean loss at the 12 product sites |
| 2 | 0.6931 | 0.13 | 0.014 | 0.0361 | 39 | 0.088 | 0.172 | 0.1271 |
| 3 | 1.0986 | 0.145 | 0.018 | 0.0477 | 39 | 0.091 | 0.1991 | 0.1399 |
| 5 | 1.6094 | 0.17 | 0.028 | 0.0878 | 39 | 0.086 | 0.2541 | 0.1616 |
| 8 | 2.0794 | 0.205 | 0.038 | 0.16 | 39 | 0.091 | 0.3191 | 0.1941 |
| 12 | 2.4849 | 0.25 | 0.0499 | 0.2506 | 39 | 0.1002 | 0.3999 | 0.2357 |
| 20 | 2.9957 | 0.315 | 0.066 | 0.3814 | 39 | 0.117 | 0.513 | 0.2994 |
| 40 | 3.6889 | 0.39 | 0.085 | 0.4984 | 39 | 0.135 | 0.645 | 0.37 |
| Does the structure predict the product? Rev C features at the 12 sites where both were measured |   |   |   |   |   |   |   |   |
| Feature | Drawn trench, side 1 | Drawn trench, side 2 | Measured loss per edge | Predicted from LT-5.0, same sites | Difference |   |   |   |
| SPR-OUTER | 40 | 20 | 0.3295 | 0.3347 | 0.0051 |   |   |   |
| SPR-INNER | 30 | 20 | 0.3122 | 0.32 | 0.0078 |   |   |   |
| FINGER | 2.8 | 8 | 0.1653 | 0.1659 | 0.0007 |   |   |   |
| GAP-SENSE | 2.8 | 2.8 | 0.1359 | 0.1377 | 0.0019 |   |   |   |
| GAP-STOP | 2 | 2 | 0.1263 | 0.1271 | 0.0009 |   |   |   |
| REL-HOLE | 8 | 8 | 0.1947 | 0.1941 | -0.0006 |   |   |   |
| Reading: a beam edge facing a 20 to 40 µm opening loses two to three times as much as one facing 4 to 5 µm, and varies about three times as much across the wafer. |   |   |   |   |   |   |   |   |
| Each edge follows its own trench, so a beam loses the sum of its two edge losses. Values between measured trenches are interpolated on ln(trench). |   |   |   |   |   |   |   |   |
| Rev D puts 4.0 µm on every beam edge. 4.0 sits between the measured 3.0 and 5.0 structures (0.145 and 0.170 per edge). |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: RevD\_window**

| Rev D across the process window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is one corner. Edge loss at mean, ±1, ±2, ±3 sigma, then the eight corners of edge loss, device layer and VMOD. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge loss for each feature (from sheet Etch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge facing | Drawn trench (µm) | Mean loss per edge (µm) | Sigma (µm) | Taper share (µm) |   |   |   |   |   |   |   |   |   |   |   |
| Outer beam / field | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Inner beam / plate | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Between the beams | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap | 2.7 | 0.1411 | 0.017 | 0.0447 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap | 8.5 | 0.2118 | 0.0398 | 0.1735 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap | 2 | 0.13 | 0.014 | 0.0361 |   |   |   |   |   |   |   |   |   |   |   |
| Finger tip and plate top (15 µm) | 15 | 0.2784 | 0.057 | 0.3078 |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   | Inside the REQ-004 window |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge-loss position | sigma |   | -3 | -2 | -1 | 0 | 1 | 2 | 3 | -3 | -3 | -3 | -3 | 3 | 3 |
| Device layer | µm |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 24.5 | 24.5 | 25.5 | 25.5 | 24.5 | 24.5 |
| VMOD | V |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.94 | 3.06 | 2.94 | 3.06 | 2.94 | 3.06 |
| Added loss per edge | µm |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stiffness factor |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Loss, outer beam field side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, inner beam plate side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, fold side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, hole | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, sense gap | µm |   | 0.0902 | 0.1072 | 0.1241 | 0.1411 | 0.1581 | 0.1751 | 0.192 | 0.0902 | 0.0902 | 0.0902 | 0.0902 | 0.192 | 0.192 |
| Loss, back gap | µm |   | 0.0924 | 0.1322 | 0.172 | 0.2118 | 0.2515 | 0.2913 | 0.3311 | 0.0924 | 0.0924 | 0.0924 | 0.0924 | 0.3311 | 0.3311 |
| Loss, stop gap | µm |   | 0.088 | 0.102 | 0.116 | 0.13 | 0.144 | 0.158 | 0.172 | 0.088 | 0.088 | 0.088 | 0.088 | 0.172 | 0.172 |
| Loss, finger tip | µm |   | 0.1075 | 0.1645 | 0.2214 | 0.2784 | 0.3354 | 0.3923 | 0.4493 | 0.1075 | 0.1075 | 0.1075 | 0.1075 | 0.4493 | 0.4493 |
| Outer beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Inner beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Outer beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Inner beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Spring constant, 4 corners | N/m |   | 17.4001 | 16.8221 | 16.257 | 15.7047 | 15.1651 | 14.638 | 14.1232 | 17.0521 | 17.0521 | 17.7481 | 17.7481 | 13.8407 | 13.8407 |
| Moving area, etched | µm2 |   | 1,092,175.64 | 1,088,514.13 | 1,084,837.41 | 1,081,145.49 | 1,077,438.38 | 1,073,716.08 | 1,069,978.57 | 1,092,175.64 | 1,092,175.64 | 1,092,175.64 | 1,092,175.64 | 1,069,978.57 | 1,069,978.57 |
| Moving mass | µg |   | 63.6192 | 63.4059 | 63.1918 | 62.9767 | 62.7608 | 62.544 | 62.3263 | 62.3468 | 62.3468 | 64.8916 | 64.8916 | 61.0797 | 61.0797 |
| Sense gap, etched | µm |   | 2.8804 | 2.9143 | 2.9483 | 2.9822 | 3.0162 | 3.0501 | 3.0841 | 2.8804 | 2.8804 | 2.8804 | 2.8804 | 3.0841 | 3.0841 |
| Back gap, etched | µm |   | 8.6847 | 8.7643 | 8.8439 | 8.9235 | 9.0031 | 9.0827 | 9.1623 | 8.6847 | 8.6847 | 8.6847 | 8.6847 | 9.1623 | 9.1623 |
| Stop gap, etched | µm |   | 2.1761 | 2.2041 | 2.232 | 2.26 | 2.288 | 2.316 | 2.344 | 2.1761 | 2.1761 | 2.1761 | 2.1761 | 2.344 | 2.344 |
| eps0 x overlap area, per side | 1e-18 F.m |   | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 2.9502 | 2.9502 | 3.0706 | 3.0706 | 2.9502 | 2.9502 |
| Electrostatic softening at VMOD | N/m |   | 2.3501 | 2.2696 | 2.1927 | 2.1192 | 2.049 | 1.9819 | 1.9177 | 2.2119 | 2.3962 | 2.3022 | 2.494 | 1.8049 | 1.9552 |
| Resonance, no bias | Hz |   | 2632.1 | 2592.36 | 2552.76 | 2513.31 | 2473.99 | 2434.82 | 2395.8 | 2632.1 | 2632.1 | 2632.1 | 2632.1 | 2395.8 | 2395.8 |
| Resonance, front end running (R1) | Hz |   | 2447.9 | 2411.15 | 2374.37 | 2337.59 | 2300.79 | 2264 | 2227.22 | 2455.46 | 2440.17 | 2455.46 | 2440.17 | 2234.14 | 2220.14 |
| Resonance at wafer probe, 1.0 V bias | Hz |   | 2612.27 | 2572.86 | 2533.56 | 2494.39 | 2455.35 | 2416.44 | 2377.66 | 2612.27 | 2612.27 | 2612.27 | 2612.27 | 2377.66 | 2377.66 |
| Capacitance per side with pads (R7) | pF |   | 1.8807 | 1.8648 | 1.8491 | 1.8338 | 1.8188 | 1.8042 | 1.7899 | 1.8517 | 1.8517 | 1.9098 | 1.9098 | 1.7626 | 1.7626 |
| Scale factor (R5) | fF/g |   | 26.7735 | 26.9396 | 27.1273 | 27.3373 | 27.5701 | 27.8264 | 28.1068 | 26.0768 | 26.4046 | 27.1412 | 27.4824 | 27.3744 | 27.7207 |
| Fine trim needed for 200 mV/g (R3) | x |   | 0.9338 | 0.928 | 0.9216 | 0.9145 | 0.9068 | 0.8984 | 0.8895 | 0.9587 | 0.9468 | 0.9211 | 0.9097 | 0.9133 | 0.9019 |
| Electronics noise (R2) | µg/√Hz |   | 13.8196 | 13.7344 | 13.6394 | 13.5346 | 13.4203 | 13.2967 | 13.1641 | 14.1889 | 14.0127 | 13.6324 | 13.4632 | 13.5163 | 13.3474 |
| Spring force at the stop | µN |   | 37.8639 | 37.0769 | 36.2865 | 35.4933 | 34.6981 | 33.9018 | 33.1048 | 37.1066 | 37.1066 | 38.6212 | 38.6212 | 32.4427 | 32.4427 |
| Electrostatic pull at the stop | µN |   | 26.9824 | 26.5364 | 26.1013 | 25.6768 | 25.2626 | 24.8582 | 24.4634 | 25.3956 | 27.5111 | 26.4322 | 28.634 | 23.0248 | 24.9427 |
| Finger gap left with the mass on the stop | µm |   | 0.7043 | 0.7103 | 0.7162 | 0.7222 | 0.7282 | 0.7341 | 0.7401 | 0.7043 | 0.7043 | 0.7043 | 0.7043 | 0.7401 | 0.7401 |
| Release ratio at the stop, spring / pull (R4) | x |   | 1.4033 | 1.3972 | 1.3902 | 1.3823 | 1.3735 | 1.3638 | 1.3532 | 1.4611 | 1.3488 | 1.4611 | 1.3488 | 1.409 | 1.3007 |
| Static pull-in / VMOD (R6), formula as in Rev C sheet | x |   | 2.1325 | 2.1339 | 2.1346 | 2.1343 | 2.1332 | 2.1313 | 2.1286 | 2.176 | 2.0907 | 2.176 | 2.0907 | 2.172 | 2.0868 |
| Worst case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit |   | Nominal | Window low | Window high | Result | With lot shift and ±2% stiffness, low | high | Result |   |   |   |   |   |   |
| R1 resonance | 2,350 ± 200 Hz |   | 2337.59 | 2220.14 | 2455.46 | PASS | 2179.27 | 2498.77 | PASS |   |   |   |   |   |   |
| R2 electronics noise | ≤ 15 |   | 13.5346 | 12.824 | 14.1889 | PASS | 12.7758 | 14.1889 | PASS |   |   |   |   |   |   |
| R3 fine trim inside 0.80 to 1.25 | 0.80 to 1.25 |   | 0.9145 | 0.8665 | 0.9587 | PASS | 0.8632 | 0.9587 | PASS |   |   |   |   |   |   |
| R4 release ratio at the stop | &gt; 1 |   | 1.3823 | 1.3007 | 1.4611 | PASS | 1.2657 | 1.4983 | PASS |   |   |   |   |   |   |
| R5 scale factor | ≥ 45 |   | 27.3373 | 26.0768 | 28.8521 | FAIL | 26.0768 | 28.9609 | FAIL |   |   |   |   |   |   |
| R6 pull-in / VMOD | ≥ 1.5 |   | 2.1343 | 2.0868 | 2.176 | PASS | 2.0658 | 2.1903 | PASS |   |   |   |   |   |   |
| R7 capacitance per side | ≤ 2.0 pF |   | 1.8338 | 1.7626 | 1.9098 | PASS | 1.7626 | 1.9098 | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: RevC\_window**

| Rev C across the same window, same model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reference. Compare with the L2607 probe data on sheet Validation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge loss for each feature (from sheet Etch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge facing | Drawn trench (µm) | Mean loss per edge (µm) | Sigma (µm) | Taper share (µm) |   |   |   |   |   |   |   |   |   |   |   |
| Outer beam / field | 40 | 0.39 | 0.085 | 0.4984 |   |   |   |   |   |   |   |   |   |   |   |
| Inner beam / plate | 30 | 0.3589 | 0.0771 | 0.4499 |   |   |   |   |   |   |   |   |   |   |   |
| Between the beams | 20 | 0.315 | 0.066 | 0.3814 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap | 2.8 | 0.1425 | 0.0173 | 0.0458 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap | 2 | 0.13 | 0.014 | 0.0361 |   |   |   |   |   |   |   |   |   |   |   |
| Finger tip and plate top (15 µm) | 15 | 0.2784 | 0.057 | 0.3078 |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   | Inside the REQ-004 window |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge-loss position | sigma |   | -3 | -2 | -1 | 0 | 1 | 2 | 3 | -3 | -3 | -3 | -3 | 3 | 3 |
| Device layer | µm |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 24.5 | 24.5 | 25.5 | 25.5 | 24.5 | 24.5 |
| VMOD | V |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.94 | 3.06 | 2.94 | 3.06 | 2.94 | 3.06 |
| Added loss per edge | µm |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stiffness factor |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Loss, outer beam field side | µm |   | 0.135 | 0.22 | 0.305 | 0.39 | 0.475 | 0.56 | 0.645 | 0.135 | 0.135 | 0.135 | 0.135 | 0.645 | 0.645 |
| Loss, inner beam plate side | µm |   | 0.1275 | 0.2046 | 0.2818 | 0.3589 | 0.436 | 0.5131 | 0.5902 | 0.1275 | 0.1275 | 0.1275 | 0.1275 | 0.5902 | 0.5902 |
| Loss, fold side | µm |   | 0.117 | 0.183 | 0.249 | 0.315 | 0.381 | 0.447 | 0.513 | 0.117 | 0.117 | 0.117 | 0.117 | 0.513 | 0.513 |
| Loss, hole | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, sense gap | µm |   | 0.0905 | 0.1078 | 0.1251 | 0.1425 | 0.1598 | 0.1771 | 0.1945 | 0.0905 | 0.0905 | 0.0905 | 0.0905 | 0.1945 | 0.1945 |
| Loss, back gap | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, stop gap | µm |   | 0.088 | 0.102 | 0.116 | 0.13 | 0.144 | 0.158 | 0.172 | 0.088 | 0.088 | 0.088 | 0.088 | 0.172 | 0.172 |
| Loss, finger tip | µm |   | 0.1075 | 0.1645 | 0.2214 | 0.2784 | 0.3354 | 0.3923 | 0.4493 | 0.1075 | 0.1075 | 0.1075 | 0.1075 | 0.4493 | 0.4493 |
| Outer beam width, etched average | µm |   | 3.348 | 3.197 | 3.046 | 2.895 | 2.744 | 2.593 | 2.442 | 3.348 | 3.348 | 3.348 | 3.348 | 2.442 | 2.442 |
| Inner beam width, etched average | µm |   | 3.3554 | 3.2123 | 3.0692 | 2.9261 | 2.783 | 2.6399 | 2.4968 | 3.3554 | 3.3554 | 3.3554 | 3.3554 | 2.4968 | 2.4968 |
| Outer beam mean cubed width | µm3 |   | 37.6893 | 32.8303 | 28.4085 | 24.4035 | 20.7944 | 17.5606 | 14.6816 | 37.6893 | 37.6893 | 37.6893 | 37.6893 | 14.6816 | 14.6816 |
| Inner beam mean cubed width | µm3 |   | 37.9238 | 33.2872 | 29.0454 | 25.1807 | 21.6756 | 18.5123 | 15.6735 | 37.9238 | 37.9238 | 37.9238 | 37.9238 | 15.6735 | 15.6735 |
| Spring constant, 4 corners | N/m |   | 11.8319 | 10.3457 | 8.9894 | 7.7571 | 6.6429 | 5.6408 | 4.7449 | 11.5953 | 11.5953 | 12.0686 | 12.0686 | 4.65 | 4.65 |
| Moving area, etched | µm2 |   | 1,030,253.36 | 1,026,667.77 | 1,023,067.86 | 1,019,453.61 | 1,015,825.03 | 1,012,182.12 | 1,008,524.87 | 1,030,253.36 | 1,030,253.36 | 1,030,253.36 | 1,030,253.36 | 1,008,524.87 | 1,008,524.87 |
| Moving mass | µg |   | 60.0123 | 59.8034 | 59.5937 | 59.3832 | 59.1718 | 58.9596 | 58.7466 | 58.812 | 58.812 | 61.2125 | 61.2125 | 57.5716 | 57.5716 |
| Sense gap, etched | µm |   | 2.9809 | 3.0156 | 3.0503 | 3.0849 | 3.1196 | 3.1543 | 3.1889 | 2.9809 | 2.9809 | 2.9809 | 2.9809 | 3.1889 | 3.1889 |
| Back gap, etched | µm |   | 8.182 | 8.258 | 8.334 | 8.4101 | 8.4861 | 8.5621 | 8.6381 | 8.182 | 8.182 | 8.182 | 8.182 | 8.6381 | 8.6381 |
| Stop gap, etched | µm |   | 2.1761 | 2.2041 | 2.232 | 2.26 | 2.288 | 2.316 | 2.344 | 2.1761 | 2.1761 | 2.1761 | 2.1761 | 2.344 | 2.344 |
| eps0 x overlap area, per side | 1e-18 F.m |   | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.7766 | 2.7766 | 2.8899 | 2.8899 | 2.7766 | 2.7766 |
| Electrostatic softening at VMOD | N/m |   | 2.0185 | 1.9503 | 1.8851 | 1.8229 | 1.7633 | 1.7063 | 1.6518 | 1.8998 | 2.058 | 1.9773 | 2.142 | 1.5546 | 1.6841 |
| Resonance, no bias | Hz |   | 2234.74 | 2093.32 | 1954.72 | 1819.02 | 1686.33 | 1556.73 | 1430.35 | 2234.74 | 2234.74 | 2234.74 | 2234.74 | 1430.35 | 1430.35 |
| Resonance, front end running (R1) | Hz |   | 2035.22 | 1885.72 | 1737.72 | 1591 | 1445.29 | 1300.13 | 1154.86 | 2043.49 | 2026.75 | 2043.49 | 2026.75 | 1167.01 | 1142.34 |
| Resonance at wafer probe, 1.0 V bias | Hz |   | 2213.46 | 2071.29 | 1931.81 | 1795.12 | 1661.27 | 1530.35 | 1402.42 | 2213.46 | 2213.46 | 2213.46 | 2213.46 | 1402.42 | 1402.42 |
| Capacitance per side with pads (R7) | pF |   | 1.7654 | 1.7507 | 1.7363 | 1.7222 | 1.7084 | 1.6949 | 1.6816 | 1.7384 | 1.7384 | 1.7925 | 1.7925 | 1.6562 | 1.6562 |
| Scale factor (R5) | fF/g |   | 33.1671 | 37.7245 | 43.3899 | 50.5696 | 59.8856 | 72.3381 | 89.6402 | 32.2411 | 32.7761 | 33.5571 | 34.1139 | 86.0282 | 89.7844 |
| Fine trim needed for 200 mV/g (R3) | x |   | 1.5075 | 1.3254 | 1.1523 | 0.9887 | 0.8349 | 0.6912 | 0.5578 | 1.5508 | 1.5255 | 1.49 | 1.4657 | 0.5812 | 0.5569 |
| Electronics noise (R2) | µg/√Hz |   | 12.3617 | 10.8683 | 9.4492 | 8.1076 | 6.8464 | 5.6678 | 4.5738 | 12.7167 | 12.5091 | 12.218 | 12.0186 | 4.7659 | 4.5665 |
| Spring force at the stop | µN |   | 25.7471 | 22.8025 | 20.0647 | 17.5313 | 15.1991 | 13.0642 | 11.1221 | 25.2322 | 25.2322 | 26.2621 | 26.2621 | 10.8997 | 10.8997 |
| Electrostatic pull at the stop | µN |   | 19.4371 | 19.1228 | 18.816 | 18.5165 | 18.224 | 17.9384 | 17.6594 | 18.2941 | 19.8179 | 19.0408 | 20.6268 | 16.6209 | 18.0054 |
| Finger gap left with the mass on the stop | µm |   | 0.8049 | 0.8115 | 0.8182 | 0.8249 | 0.8316 | 0.8382 | 0.8449 | 0.8049 | 0.8049 | 0.8049 | 0.8049 | 0.8449 | 0.8449 |
| Release ratio at the stop, spring / pull (R4) | x |   | 1.3246 | 1.1924 | 1.0664 | 0.9468 | 0.834 | 0.7283 | 0.6298 | 1.3793 | 1.2732 | 1.3793 | 1.2732 | 0.6558 | 0.6054 |
| Static pull-in / VMOD (R6), formula as in Rev C sheet | x |   | 1.9083 | 1.8157 | 1.7217 | 1.6267 | 1.5308 | 1.4342 | 1.3371 | 1.9473 | 1.8709 | 1.9473 | 1.8709 | 1.3644 | 1.3109 |
| Worst case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit |   | Nominal | Window low | Window high | Result | With lot shift and ±2% stiffness, low | high | Result |   |   |   |   |   |   |
| R1 resonance | 2,350 ± 200 Hz |   | 1591 | 1142.34 | 2043.49 | FAIL | 1109.31 | 2084.86 | FAIL |   |   |   |   |   |   |
| R2 electronics noise | ≤ 15 |   | 8.1076 | 4.3874 | 12.7167 | PASS | 4.2786 | 12.7818 | PASS |   |   |   |   |   |   |
| R3 fine trim inside 0.80 to 1.25 | 0.80 to 1.25 |   | 0.9887 | 0.5351 | 1.5508 | FAIL | 0.5218 | 1.5588 | FAIL |   |   |   |   |   |   |
| R4 release ratio at the stop | &gt; 1 |   | 0.9468 | 0.6054 | 1.3793 | FAIL | 0.5837 | 1.4196 | FAIL |   |   |   |   |   |   |
| R5 scale factor | ≥ 45 |   | 50.5696 | 32.2411 | 93.4491 | FAIL | 32.0769 | 95.8264 | FAIL |   |   |   |   |   |   |
| R6 pull-in / VMOD | ≥ 1.5 |   | 1.6267 | 1.3109 | 1.9473 | FAIL | 1.2942 | 1.9643 | FAIL |   |   |   |   |   |   |
| R7 capacitance per side | ≤ 2.0 pF |   | 1.7222 | 1.6562 | 1.7925 | PASS | 1.6562 | 1.7925 | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Plus0p7\_window**

| Rev C with 0.7 added to the beam and nothing else (R. Vega) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gain code 6 assumed, the best the AFE212 offers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge loss for each feature (from sheet Etch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge facing | Drawn trench (µm) | Mean loss per edge (µm) | Sigma (µm) | Taper share (µm) |   |   |   |   |   |   |   |   |   |   |   |
| Outer beam / field | 39.65 | 0.389 | 0.0848 | 0.4969 |   |   |   |   |   |   |   |   |   |   |   |
| Inner beam / plate | 29.65 | 0.3576 | 0.0768 | 0.4479 |   |   |   |   |   |   |   |   |   |   |   |
| Between the beams | 19.3 | 0.3105 | 0.0649 | 0.3723 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap | 2.8 | 0.1425 | 0.0173 | 0.0458 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap | 2 | 0.13 | 0.014 | 0.0361 |   |   |   |   |   |   |   |   |   |   |   |
| Finger tip and plate top (15 µm) | 15 | 0.2784 | 0.057 | 0.3078 |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   | Inside the REQ-004 window |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge-loss position | sigma |   | -3 | -2 | -1 | 0 | 1 | 2 | 3 | -3 | -3 | -3 | -3 | 3 | 3 |
| Device layer | µm |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 24.5 | 24.5 | 25.5 | 25.5 | 24.5 | 24.5 |
| VMOD | V |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.94 | 3.06 | 2.94 | 3.06 | 2.94 | 3.06 |
| Added loss per edge | µm |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stiffness factor |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Loss, outer beam field side | µm |   | 0.1348 | 0.2195 | 0.3043 | 0.389 | 0.4738 | 0.5585 | 0.6433 | 0.1348 | 0.1348 | 0.1348 | 0.1348 | 0.6433 | 0.6433 |
| Loss, inner beam plate side | µm |   | 0.1272 | 0.204 | 0.2808 | 0.3576 | 0.4344 | 0.5112 | 0.588 | 0.1272 | 0.1272 | 0.1272 | 0.1272 | 0.588 | 0.588 |
| Loss, fold side | µm |   | 0.1158 | 0.1807 | 0.2456 | 0.3105 | 0.3753 | 0.4402 | 0.5051 | 0.1158 | 0.1158 | 0.1158 | 0.1158 | 0.5051 | 0.5051 |
| Loss, hole | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, sense gap | µm |   | 0.0905 | 0.1078 | 0.1251 | 0.1425 | 0.1598 | 0.1771 | 0.1945 | 0.0905 | 0.0905 | 0.0905 | 0.0905 | 0.1945 | 0.1945 |
| Loss, back gap | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, stop gap | µm |   | 0.088 | 0.102 | 0.116 | 0.13 | 0.144 | 0.158 | 0.172 | 0.088 | 0.088 | 0.088 | 0.088 | 0.172 | 0.172 |
| Loss, finger tip | µm |   | 0.1075 | 0.1645 | 0.2214 | 0.2784 | 0.3354 | 0.3923 | 0.4493 | 0.1075 | 0.1075 | 0.1075 | 0.1075 | 0.4493 | 0.4493 |
| Outer beam width, etched average | µm |   | 4.0494 | 3.8998 | 3.7501 | 3.6005 | 3.4509 | 3.3012 | 3.1516 | 4.0494 | 4.0494 | 4.0494 | 4.0494 | 3.1516 | 3.1516 |
| Inner beam width, etched average | µm |   | 4.0569 | 3.9153 | 3.7736 | 3.6319 | 3.4903 | 3.3486 | 3.207 | 4.0569 | 4.0569 | 4.0569 | 4.0569 | 3.207 | 3.207 |
| Outer beam mean cubed width | µm3 |   | 66.5909 | 59.4919 | 52.9167 | 46.8453 | 41.2576 | 36.1334 | 31.4527 | 66.5909 | 66.5909 | 66.5909 | 66.5909 | 31.4527 | 31.4527 |
| Inner beam mean cubed width | µm3 |   | 66.9418 | 60.1826 | 53.8949 | 48.0615 | 42.6654 | 37.6896 | 33.1169 | 66.9418 | 66.9418 | 66.9418 | 66.9418 | 33.1169 | 33.1169 |
| Spring constant, 4 corners | N/m |   | 20.8953 | 18.7262 | 16.7126 | 14.8487 | 13.1287 | 11.5468 | 10.0972 | 20.4773 | 20.4773 | 21.3132 | 21.3132 | 9.8953 | 9.8953 |
| Moving area, etched | µm2 |   | 1,030,929.16 | 1,027,345.20 | 1,023,746.91 | 1,020,134.29 | 1,016,507.34 | 1,012,866.05 | 1,009,210.43 | 1,030,929.16 | 1,030,929.16 | 1,030,929.16 | 1,030,929.16 | 1,009,210.43 | 1,009,210.43 |
| Moving mass | µg |   | 60.0516 | 59.8429 | 59.6333 | 59.4228 | 59.2116 | 58.9994 | 58.7865 | 58.8506 | 58.8506 | 61.2527 | 61.2527 | 57.6108 | 57.6108 |
| Sense gap, etched | µm |   | 2.9809 | 3.0156 | 3.0503 | 3.0849 | 3.1196 | 3.1543 | 3.1889 | 2.9809 | 2.9809 | 2.9809 | 2.9809 | 3.1889 | 3.1889 |
| Back gap, etched | µm |   | 8.182 | 8.258 | 8.334 | 8.4101 | 8.4861 | 8.5621 | 8.6381 | 8.182 | 8.182 | 8.182 | 8.182 | 8.6381 | 8.6381 |
| Stop gap, etched | µm |   | 2.1761 | 2.2041 | 2.232 | 2.26 | 2.288 | 2.316 | 2.344 | 2.1761 | 2.1761 | 2.1761 | 2.1761 | 2.344 | 2.344 |
| eps0 x overlap area, per side | 1e-18 F.m |   | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.8333 | 2.7766 | 2.7766 | 2.8899 | 2.8899 | 2.7766 | 2.7766 |
| Electrostatic softening at VMOD | N/m |   | 2.0185 | 1.9503 | 1.8851 | 1.8229 | 1.7633 | 1.7063 | 1.6518 | 1.8998 | 2.058 | 1.9773 | 2.142 | 1.5546 | 1.6841 |
| Resonance, no bias | Hz |   | 2968.8 | 2815.39 | 2664.39 | 2515.87 | 2369.89 | 2226.52 | 2085.85 | 2968.8 | 2968.8 | 2968.8 | 2968.8 | 2085.85 | 2085.85 |
| Resonance, front end running (R1) | Hz |   | 2821.77 | 2664.76 | 2509.63 | 2356.39 | 2205 | 2055.44 | 1907.63 | 2827.74 | 2815.67 | 2827.74 | 2815.67 | 1915 | 1900.07 |
| Resonance at wafer probe, 1.0 V bias | Hz |   | 2952.83 | 2799.06 | 2647.64 | 2498.65 | 2352.14 | 2208.17 | 2066.8 | 2952.83 | 2952.83 | 2952.83 | 2952.83 | 2066.8 | 2066.8 |
| Capacitance per side with pads (R7) | pF |   | 1.7654 | 1.7507 | 1.7363 | 1.7222 | 1.7084 | 1.6949 | 1.6816 | 1.7384 | 1.7384 | 1.7925 | 1.7925 | 1.6562 | 1.6562 |
| Scale factor (R5) | fF/g |   | 17.2539 | 18.8914 | 20.8031 | 23.0536 | 25.7284 | 28.9424 | 32.8531 | 16.8375 | 16.9822 | 17.5247 | 17.6753 | 31.9486 | 32.4525 |
| Fine trim needed for 200 mV/g (R3) | x |   | 1.449 | 1.3234 | 1.2017 | 1.0844 | 0.9717 | 0.8638 | 0.761 | 1.4848 | 1.4721 | 1.4266 | 1.4144 | 0.7825 | 0.7704 |
| Electronics noise (R2) | µg/√Hz |   | 21.4445 | 19.5856 | 17.7858 | 16.0495 | 14.381 | 12.784 | 11.2622 | 21.9748 | 21.7876 | 21.113 | 20.9332 | 11.5811 | 11.4013 |
| Spring force at the stop | µN |   | 45.4696 | 41.2737 | 37.3034 | 33.5587 | 30.0388 | 26.7426 | 23.668 | 44.5602 | 44.5602 | 46.3789 | 46.3789 | 23.1946 | 23.1946 |
| Electrostatic pull at the stop | µN |   | 19.4371 | 19.1228 | 18.816 | 18.5165 | 18.224 | 17.9384 | 17.6594 | 18.2941 | 19.8179 | 19.0408 | 20.6268 | 16.6209 | 18.0054 |
| Finger gap left with the mass on the stop | µm |   | 0.8049 | 0.8115 | 0.8182 | 0.8249 | 0.8316 | 0.8382 | 0.8449 | 0.8049 | 0.8049 | 0.8049 | 0.8049 | 0.8449 | 0.8449 |
| Release ratio at the stop, spring / pull (R4) | x |   | 2.3393 | 2.1583 | 1.9825 | 1.8124 | 1.6483 | 1.4908 | 1.3402 | 2.4358 | 2.2485 | 2.4358 | 2.2485 | 1.3955 | 1.2882 |
| Static pull-in / VMOD (R6), formula as in Rev C sheet | x |   | 2.536 | 2.4428 | 2.3476 | 2.2507 | 2.1521 | 2.052 | 1.9506 | 2.5877 | 2.4863 | 2.5877 | 2.4863 | 1.9904 | 1.9123 |
| Worst case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit |   | Nominal | Window low | Window high | Result | With lot shift and ±2% stiffness, low | high | Result |   |   |   |   |   |   |
| R1 resonance | 2,350 ± 200 Hz |   | 2356.39 | 1900.07 | 2827.74 | FAIL | 1860.25 | 2877.73 | FAIL |   |   |   |   |   |   |
| R2 electronics noise | ≤ 15 |   | 16.0495 | 10.9542 | 21.9748 | FAIL | 10.8581 | 21.9764 | FAIL |   |   |   |   |   |   |
| R3 fine trim inside 0.80 to 1.25 | 0.80 to 1.25 |   | 1.0844 | 0.7401 | 1.4848 | FAIL | 0.7337 | 1.4849 | FAIL |   |   |   |   |   |   |
| R4 release ratio at the stop | &gt; 1 |   | 1.8124 | 1.2882 | 2.4358 | PASS | 1.2489 | 2.4993 | PASS |   |   |   |   |   |   |
| R5 scale factor | ≥ 45 |   | 23.0536 | 16.8375 | 33.7771 | FAIL | 16.8362 | 34.076 | FAIL |   |   |   |   |   |   |
| R6 pull-in / VMOD | ≥ 1.5 |   | 2.2507 | 1.9123 | 2.5877 | PASS | 1.893 | 2.6064 | PASS |   |   |   |   |   |   |
| R7 capacitance per side | ≤ 2.0 pF |   | 1.7222 | 1.6562 | 1.7925 | PASS | 1.6562 | 1.7925 | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: g1\_2p4\_window**

| Rev D with the sense gap at 2.4 (A. Nunez) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Springs and plate as Rev D. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge loss for each feature (from sheet Etch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge facing | Drawn trench (µm) | Mean loss per edge (µm) | Sigma (µm) | Taper share (µm) |   |   |   |   |   |   |   |   |   |   |   |
| Outer beam / field | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Inner beam / plate | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Between the beams | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap | 2.4 | 0.1368 | 0.0158 | 0.0413 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap | 8.5 | 0.2118 | 0.0398 | 0.1735 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap | 2 | 0.13 | 0.014 | 0.0361 |   |   |   |   |   |   |   |   |   |   |   |
| Finger tip and plate top (15 µm) | 15 | 0.2784 | 0.057 | 0.3078 |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   | Inside the REQ-004 window |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge-loss position | sigma |   | -3 | -2 | -1 | 0 | 1 | 2 | 3 | -3 | -3 | -3 | -3 | 3 | 3 |
| Device layer | µm |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 24.5 | 24.5 | 25.5 | 25.5 | 24.5 | 24.5 |
| VMOD | V |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.94 | 3.06 | 2.94 | 3.06 | 2.94 | 3.06 |
| Added loss per edge | µm |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stiffness factor |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Loss, outer beam field side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, inner beam plate side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, fold side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, hole | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, sense gap | µm |   | 0.0894 | 0.1052 | 0.121 | 0.1368 | 0.1526 | 0.1684 | 0.1842 | 0.0894 | 0.0894 | 0.0894 | 0.0894 | 0.1842 | 0.1842 |
| Loss, back gap | µm |   | 0.0924 | 0.1322 | 0.172 | 0.2118 | 0.2515 | 0.2913 | 0.3311 | 0.0924 | 0.0924 | 0.0924 | 0.0924 | 0.3311 | 0.3311 |
| Loss, stop gap | µm |   | 0.088 | 0.102 | 0.116 | 0.13 | 0.144 | 0.158 | 0.172 | 0.088 | 0.088 | 0.088 | 0.088 | 0.172 | 0.172 |
| Loss, finger tip | µm |   | 0.1075 | 0.1645 | 0.2214 | 0.2784 | 0.3354 | 0.3923 | 0.4493 | 0.1075 | 0.1075 | 0.1075 | 0.1075 | 0.4493 | 0.4493 |
| Outer beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Inner beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Outer beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Inner beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Spring constant, 4 corners | N/m |   | 17.4001 | 16.8221 | 16.257 | 15.7047 | 15.1651 | 14.638 | 14.1232 | 17.0521 | 17.0521 | 17.7481 | 17.7481 | 13.8407 | 13.8407 |
| Moving area, etched | µm2 |   | 1,092,200.48 | 1,088,573.09 | 1,084,930.50 | 1,081,272.68 | 1,077,599.66 | 1,073,911.41 | 1,070,207.96 | 1,092,200.48 | 1,092,200.48 | 1,092,200.48 | 1,092,200.48 | 1,070,207.96 | 1,070,207.96 |
| Moving mass | µg |   | 63.6207 | 63.4094 | 63.1972 | 62.9841 | 62.7702 | 62.5553 | 62.3396 | 62.3483 | 62.3483 | 64.8931 | 64.8931 | 61.0928 | 61.0928 |
| Sense gap, etched | µm |   | 2.5787 | 2.6103 | 2.6419 | 2.6735 | 2.7051 | 2.7367 | 2.7683 | 2.5787 | 2.5787 | 2.5787 | 2.5787 | 2.7683 | 2.7683 |
| Back gap, etched | µm |   | 8.6847 | 8.7643 | 8.8439 | 8.9235 | 9.0031 | 9.0827 | 9.1623 | 8.6847 | 8.6847 | 8.6847 | 8.6847 | 9.1623 | 9.1623 |
| Stop gap, etched | µm |   | 2.1761 | 2.2041 | 2.232 | 2.26 | 2.288 | 2.316 | 2.344 | 2.1761 | 2.1761 | 2.1761 | 2.1761 | 2.344 | 2.344 |
| eps0 x overlap area, per side | 1e-18 F.m |   | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 2.9502 | 2.9502 | 3.0706 | 3.0706 | 2.9502 | 2.9502 |
| Electrostatic softening at VMOD | N/m |   | 3.2427 | 3.1271 | 3.0169 | 2.9118 | 2.8116 | 2.7159 | 2.6245 | 3.052 | 3.3063 | 3.1766 | 3.4412 | 2.4702 | 2.6759 |
| Resonance, no bias | Hz |   | 2632.07 | 2592.29 | 2552.65 | 2513.16 | 2473.81 | 2434.6 | 2395.55 | 2632.07 | 2632.07 | 2632.07 | 2632.07 | 2395.55 | 2395.55 |
| Resonance, front end running (R1) | Hz |   | 2374.18 | 2338.97 | 2303.65 | 2268.24 | 2232.74 | 2197.17 | 2161.53 | 2384.92 | 2363.17 | 2384.92 | 2363.17 | 2171.28 | 2151.54 |
| Resonance at wafer probe, 1.0 V bias | Hz |   | 2604.68 | 2565.38 | 2526.2 | 2487.14 | 2448.2 | 2409.38 | 2370.69 | 2604.68 | 2604.68 | 2604.68 | 2604.68 | 2370.69 | 2370.69 |
| Capacitance per side with pads (R7) | pF |   | 2.0084 | 1.9903 | 1.9727 | 1.9555 | 1.9386 | 1.9222 | 1.906 | 1.9768 | 1.9768 | 2.04 | 2.04 | 1.8765 | 1.8765 |
| Scale factor (R5) | fF/g |   | 36.383 | 36.5625 | 36.7741 | 37.0184 | 37.2961 | 37.608 | 37.9551 | 35.3348 | 35.9884 | 36.7771 | 37.4573 | 36.8628 | 37.5421 |
| Fine trim needed for 200 mV/g (R3) | x |   | 0.6871 | 0.6838 | 0.6798 | 0.6753 | 0.6703 | 0.6648 | 0.6587 | 0.7075 | 0.6947 | 0.6798 | 0.6674 | 0.6782 | 0.6659 |
| Electronics noise (R2) | µg/√Hz |   | 10.1696 | 10.1197 | 10.0614 | 9.995 | 9.9206 | 9.8383 | 9.7484 | 10.4713 | 10.2811 | 10.0606 | 9.8779 | 10.0372 | 9.8556 |
| Spring force at the stop | µN |   | 37.8639 | 37.0769 | 36.2865 | 35.4933 | 34.6981 | 33.9018 | 33.1048 | 37.1066 | 37.1066 | 38.6212 | 38.6212 | 32.4427 | 32.4427 |
| Electrostatic pull at the stop | µN |   | 83.1695 | 81.6997 | 80.2685 | 78.8746 | 77.5166 | 76.1933 | 74.9036 | 78.2784 | 84.7989 | 81.4735 | 88.2601 | 70.4987 | 76.3712 |
| Finger gap left with the mass on the stop | µm |   | 0.4026 | 0.4062 | 0.4099 | 0.4135 | 0.4171 | 0.4207 | 0.4243 | 0.4026 | 0.4026 | 0.4026 | 0.4026 | 0.4243 | 0.4243 |
| Release ratio at the stop, spring / pull (R4) | x |   | 0.4553 | 0.4538 | 0.4521 | 0.45 | 0.4476 | 0.4449 | 0.442 | 0.474 | 0.4376 | 0.474 | 0.4376 | 0.4602 | 0.4248 |
| Static pull-in / VMOD (R6), formula as in Rev C sheet | x |   | 1.8064 | 1.8089 | 1.8106 | 1.8116 | 1.8119 | 1.8114 | 1.8102 | 1.8433 | 1.771 | 1.8433 | 1.771 | 1.8472 | 1.7747 |
| Worst case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit |   | Nominal | Window low | Window high | Result | With lot shift and ±2% stiffness, low | high | Result |   |   |   |   |   |   |
| R1 resonance | 2,350 ± 200 Hz |   | 2268.24 | 2151.54 | 2384.92 | PASS | 2111.19 | 2427.45 | FAIL |   |   |   |   |   |   |
| R2 electronics noise | ≤ 15 |   | 9.995 | 9.4691 | 10.4713 | PASS | 9.419 | 10.4713 | PASS |   |   |   |   |   |   |
| R3 fine trim inside 0.80 to 1.25 | 0.80 to 1.25 |   | 0.6753 | 0.6398 | 0.7075 | FAIL | 0.6364 | 0.7075 | FAIL |   |   |   |   |   |   |
| R4 release ratio at the stop | &gt; 1 |   | 0.45 | 0.4248 | 0.474 | FAIL | 0.4135 | 0.486 | FAIL |   |   |   |   |   |   |
| R5 scale factor | ≥ 45 |   | 37.0184 | 35.3348 | 39.0745 | FAIL | 35.3348 | 39.2822 | FAIL |   |   |   |   |   |   |
| R6 pull-in / VMOD | ≥ 1.5 |   | 1.8116 | 1.771 | 1.8472 | PASS | 1.7569 | 1.8531 | PASS |   |   |   |   |   |   |
| R7 capacitance per side | ≤ 2.0 pF |   | 1.9555 | 1.8765 | 2.04 | FAIL | 1.8765 | 2.04 | FAIL |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: WhatIf\_window**

| What-if |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reads column G of sheet Inputs, which starts as a copy of Rev D. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge loss for each feature (from sheet Etch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge facing | Drawn trench (µm) | Mean loss per edge (µm) | Sigma (µm) | Taper share (µm) |   |   |   |   |   |   |   |   |   |   |   |
| Outer beam / field | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Inner beam / plate | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Between the beams | 4 | 0.1591 | 0.0237 | 0.0703 |   |   |   |   |   |   |   |   |   |   |   |
| Release hole | 8 | 0.205 | 0.038 | 0.16 |   |   |   |   |   |   |   |   |   |   |   |
| Sense gap | 2.7 | 0.1411 | 0.017 | 0.0447 |   |   |   |   |   |   |   |   |   |   |   |
| Back gap | 8.5 | 0.2118 | 0.0398 | 0.1735 |   |   |   |   |   |   |   |   |   |   |   |
| Stop gap | 2 | 0.13 | 0.014 | 0.0361 |   |   |   |   |   |   |   |   |   |   |   |
| Finger tip and plate top (15 µm) | 15 | 0.2784 | 0.057 | 0.3078 |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   | Inside the REQ-004 window |   |   |   |   |   |   |   |   |   |   |   |   |
| Edge-loss position | sigma |   | -3 | -2 | -1 | 0 | 1 | 2 | 3 | -3 | -3 | -3 | -3 | 3 | 3 |
| Device layer | µm |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 24.5 | 24.5 | 25.5 | 25.5 | 24.5 | 24.5 |
| VMOD | V |   | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2.94 | 3.06 | 2.94 | 3.06 | 2.94 | 3.06 |
| Added loss per edge | µm |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stiffness factor |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Loss, outer beam field side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, inner beam plate side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, fold side | µm |   | 0.0881 | 0.1118 | 0.1354 | 0.1591 | 0.1827 | 0.2064 | 0.23 | 0.0881 | 0.0881 | 0.0881 | 0.0881 | 0.23 | 0.23 |
| Loss, hole | µm |   | 0.091 | 0.129 | 0.167 | 0.205 | 0.243 | 0.281 | 0.3191 | 0.091 | 0.091 | 0.091 | 0.091 | 0.3191 | 0.3191 |
| Loss, sense gap | µm |   | 0.0902 | 0.1072 | 0.1241 | 0.1411 | 0.1581 | 0.1751 | 0.192 | 0.0902 | 0.0902 | 0.0902 | 0.0902 | 0.192 | 0.192 |
| Loss, back gap | µm |   | 0.0924 | 0.1322 | 0.172 | 0.2118 | 0.2515 | 0.2913 | 0.3311 | 0.0924 | 0.0924 | 0.0924 | 0.0924 | 0.3311 | 0.3311 |
| Loss, stop gap | µm |   | 0.088 | 0.102 | 0.116 | 0.13 | 0.144 | 0.158 | 0.172 | 0.088 | 0.088 | 0.088 | 0.088 | 0.172 | 0.172 |
| Loss, finger tip | µm |   | 0.1075 | 0.1645 | 0.2214 | 0.2784 | 0.3354 | 0.3923 | 0.4493 | 0.1075 | 0.1075 | 0.1075 | 0.1075 | 0.4493 | 0.4493 |
| Outer beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Inner beam width, etched average | µm |   | 4.2237 | 4.1764 | 4.1291 | 4.0818 | 4.0345 | 3.9872 | 3.9399 | 4.2237 | 4.2237 | 4.2237 | 4.2237 | 3.9399 | 3.9399 |
| Outer beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Inner beam mean cubed width | µm3 |   | 75.3547 | 72.8514 | 70.4041 | 68.0124 | 65.6754 | 63.3925 | 61.1632 | 75.3547 | 75.3547 | 75.3547 | 75.3547 | 61.1632 | 61.1632 |
| Spring constant, 4 corners | N/m |   | 17.4001 | 16.8221 | 16.257 | 15.7047 | 15.1651 | 14.638 | 14.1232 | 17.0521 | 17.0521 | 17.7481 | 17.7481 | 13.8407 | 13.8407 |
| Moving area, etched | µm2 |   | 1,092,175.64 | 1,088,514.13 | 1,084,837.41 | 1,081,145.49 | 1,077,438.38 | 1,073,716.08 | 1,069,978.57 | 1,092,175.64 | 1,092,175.64 | 1,092,175.64 | 1,092,175.64 | 1,069,978.57 | 1,069,978.57 |
| Moving mass | µg |   | 63.6192 | 63.4059 | 63.1918 | 62.9767 | 62.7608 | 62.544 | 62.3263 | 62.3468 | 62.3468 | 64.8916 | 64.8916 | 61.0797 | 61.0797 |
| Sense gap, etched | µm |   | 2.8804 | 2.9143 | 2.9483 | 2.9822 | 3.0162 | 3.0501 | 3.0841 | 2.8804 | 2.8804 | 2.8804 | 2.8804 | 3.0841 | 3.0841 |
| Back gap, etched | µm |   | 8.6847 | 8.7643 | 8.8439 | 8.9235 | 9.0031 | 9.0827 | 9.1623 | 8.6847 | 8.6847 | 8.6847 | 8.6847 | 9.1623 | 9.1623 |
| Stop gap, etched | µm |   | 2.1761 | 2.2041 | 2.232 | 2.26 | 2.288 | 2.316 | 2.344 | 2.1761 | 2.1761 | 2.1761 | 2.1761 | 2.344 | 2.344 |
| eps0 x overlap area, per side | 1e-18 F.m |   | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 3.0104 | 2.9502 | 2.9502 | 3.0706 | 3.0706 | 2.9502 | 2.9502 |
| Electrostatic softening at VMOD | N/m |   | 2.3501 | 2.2696 | 2.1927 | 2.1192 | 2.049 | 1.9819 | 1.9177 | 2.2119 | 2.3962 | 2.3022 | 2.494 | 1.8049 | 1.9552 |
| Resonance, no bias | Hz |   | 2632.1 | 2592.36 | 2552.76 | 2513.31 | 2473.99 | 2434.82 | 2395.8 | 2632.1 | 2632.1 | 2632.1 | 2632.1 | 2395.8 | 2395.8 |
| Resonance, front end running (R1) | Hz |   | 2447.9 | 2411.15 | 2374.37 | 2337.59 | 2300.79 | 2264 | 2227.22 | 2455.46 | 2440.17 | 2455.46 | 2440.17 | 2234.14 | 2220.14 |
| Resonance at wafer probe, 1.0 V bias | Hz |   | 2612.27 | 2572.86 | 2533.56 | 2494.39 | 2455.35 | 2416.44 | 2377.66 | 2612.27 | 2612.27 | 2612.27 | 2612.27 | 2377.66 | 2377.66 |
| Capacitance per side with pads (R7) | pF |   | 1.8807 | 1.8648 | 1.8491 | 1.8338 | 1.8188 | 1.8042 | 1.7899 | 1.8517 | 1.8517 | 1.9098 | 1.9098 | 1.7626 | 1.7626 |
| Scale factor (R5) | fF/g |   | 26.7735 | 26.9396 | 27.1273 | 27.3373 | 27.5701 | 27.8264 | 28.1068 | 26.0768 | 26.4046 | 27.1412 | 27.4824 | 27.3744 | 27.7207 |
| Fine trim needed for 200 mV/g (R3) | x |   | 0.9338 | 0.928 | 0.9216 | 0.9145 | 0.9068 | 0.8984 | 0.8895 | 0.9587 | 0.9468 | 0.9211 | 0.9097 | 0.9133 | 0.9019 |
| Electronics noise (R2) | µg/√Hz |   | 13.8196 | 13.7344 | 13.6394 | 13.5346 | 13.4203 | 13.2967 | 13.1641 | 14.1889 | 14.0127 | 13.6324 | 13.4632 | 13.5163 | 13.3474 |
| Spring force at the stop | µN |   | 37.8639 | 37.0769 | 36.2865 | 35.4933 | 34.6981 | 33.9018 | 33.1048 | 37.1066 | 37.1066 | 38.6212 | 38.6212 | 32.4427 | 32.4427 |
| Electrostatic pull at the stop | µN |   | 26.9824 | 26.5364 | 26.1013 | 25.6768 | 25.2626 | 24.8582 | 24.4634 | 25.3956 | 27.5111 | 26.4322 | 28.634 | 23.0248 | 24.9427 |
| Finger gap left with the mass on the stop | µm |   | 0.7043 | 0.7103 | 0.7162 | 0.7222 | 0.7282 | 0.7341 | 0.7401 | 0.7043 | 0.7043 | 0.7043 | 0.7043 | 0.7401 | 0.7401 |
| Release ratio at the stop, spring / pull (R4) | x |   | 1.4033 | 1.3972 | 1.3902 | 1.3823 | 1.3735 | 1.3638 | 1.3532 | 1.4611 | 1.3488 | 1.4611 | 1.3488 | 1.409 | 1.3007 |
| Static pull-in / VMOD (R6), formula as in Rev C sheet | x |   | 2.1325 | 2.1339 | 2.1346 | 2.1343 | 2.1332 | 2.1313 | 2.1286 | 2.176 | 2.0907 | 2.176 | 2.0907 | 2.172 | 2.0868 |
| Worst case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Limit |   | Nominal | Window low | Window high | Result | With lot shift and ±2% stiffness, low | high | Result |   |   |   |   |   |   |
| R1 resonance | 2,350 ± 200 Hz |   | 2337.59 | 2220.14 | 2455.46 | PASS | 2179.27 | 2498.77 | PASS |   |   |   |   |   |   |
| R2 electronics noise | ≤ 15 |   | 13.5346 | 12.824 | 14.1889 | PASS | 12.7758 | 14.1889 | PASS |   |   |   |   |   |   |
| R3 fine trim inside 0.80 to 1.25 | 0.80 to 1.25 |   | 0.9145 | 0.8665 | 0.9587 | PASS | 0.8632 | 0.9587 | PASS |   |   |   |   |   |   |
| R4 release ratio at the stop | &gt; 1 |   | 1.3823 | 1.3007 | 1.4611 | PASS | 1.2657 | 1.4983 | PASS |   |   |   |   |   |   |
| R5 scale factor | ≥ 45 |   | 27.3373 | 26.0768 | 28.8521 | FAIL | 26.0768 | 28.9609 | FAIL |   |   |   |   |   |   |
| R6 pull-in / VMOD | ≥ 1.5 |   | 2.1343 | 2.0868 | 2.176 | PASS | 2.0658 | 2.1903 | PASS |   |   |   |   |   |   |
| R7 capacitance per side | ≤ 2.0 pF |   | 1.8338 | 1.7626 | 1.9098 | PASS | 1.7626 | 1.9098 | PASS |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Trade\_g1**

| Why g1 = 2.7: sense gap sweep |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev D springs, plate and comb. Only g1 moves. Each figure is the worst corner of the window. |   |   |   |   |   |   |   |   |   |
| g1 drawn (µm) | g1 etched, -3 sigma | g1 etched, +3 sigma | Scale factor, lowest (fF/g) | Noise, worst (µg/√Hz) | Release ratio, worst | Capacitance, worst (pF) | Resonance, low (Hz) | Resonance, high (Hz) | R1, R2, R4, R7 |
| 2.4 | 2.5787 | 2.7683 | 35.334 | 10.4715 | 0.4248 | 2.04 | 2151.78 | 2384.95 | FAIL R4 R7 |
| 2.5 | 2.6793 | 2.8738 | 31.7476 | 11.6544 | 0.6635 | 1.9933 | 2178.24 | 2412.26 | FAIL R4 |
| 2.55 | 2.7296 | 2.9264 | 30.1637 | 12.2664 | 0.8028 | 1.9713 | 2189.95 | 2424.35 | FAIL R4 |
| 2.6 | 2.7799 | 2.979 | 28.6988 | 12.8925 | 0.9554 | 1.95 | 2200.78 | 2435.52 | FAIL R4 |
| 2.65 | 2.8301 | 3.0316 | 27.3402 | 13.5332 | 1.1214 | 1.9296 | 2210.82 | 2445.86 | PASS |
| 2.7 | 2.8804 | 3.0841 | 26.0768 | 14.1889 | 1.3007 | 1.9098 | 2220.14 | 2455.46 | PASS |
| 2.75 | 2.9307 | 3.1365 | 24.8993 | 14.8599 | 1.4934 | 1.8907 | 2228.8 | 2464.37 | PASS |
| 2.8 | 2.9809 | 3.1889 | 23.7993 | 15.5467 | 1.6995 | 1.8723 | 2236.86 | 2472.66 | FAIL R2 |
| 2.9 | 3.0814 | 3.2936 | 21.804 | 16.9694 | 2.152 | 1.8372 | 2251.4 | 2487.6 | FAIL R2 |
| 3 | 3.1819 | 3.3981 | 20.0428 | 18.4605 | 2.6584 | 1.8044 | 2264.11 | 2500.63 | FAIL R2 |
| Why 45 fF/g (R5) cannot be kept |   |   |   |   |   |   |   |   |   |
| At a fixed resonance the scale factor depends only on the comb. For each g1 the comb below holds as many pairs as the 2.0 pF limit and the die width allow, and the spring is set to hit the resonance in C20. |   |   |   |   |   |   |   |   |   |
| Nominal resonance (Hz) |   | 2350 |   | Back gap g2 (µm) | 8.5 |   |   |   |   |
| g1 drawn (µm) | g1 etched, mean | g2 etched, mean | Pairs allowed by 2.0 pF | Pairs allowed by width | Pairs per bank | Scale factor, nominal (fF/g) | Release ratio, nominal | R5 and R4 |   |
| 2.05 | 2.3119 | 8.9235 | 29 | 35 | 29 | 40.3175 | 0.0092 | FAIL R5 R4 |   |
| 2.1 | 2.3636 | 8.9235 | 30 | 35 | 30 | 39.7703 | 0.0354 | FAIL R5 R4 |   |
| 2.2 | 2.4671 | 8.9235 | 31 | 34 | 31 | 37.4675 | 0.1342 | FAIL R5 R4 |   |
| 2.3 | 2.5704 | 8.9235 | 32 | 34 | 32 | 35.3782 | 0.2877 | FAIL R5 R4 |   |
| 2.4 | 2.6735 | 8.9235 | 33 | 34 | 33 | 33.4731 | 0.4888 | FAIL R5 R4 |   |
| 2.5 | 2.7765 | 8.9235 | 34 | 34 | 34 | 31.728 | 0.732 | FAIL R5 R4 |   |
| 2.6 | 2.8794 | 8.9235 | 35 | 34 | 34 | 29.2621 | 1.0383 | FAIL R5 |   |
| 2.65 | 2.9309 | 8.9235 | 35 | 34 | 34 | 28.1263 | 1.2104 | FAIL R5 |   |
| 2.7 | 2.9822 | 8.9235 | 36 | 34 | 34 | 27.0492 | 1.395 | FAIL R5 |   |
| 2.8 | 3.0849 | 8.9235 | 37 | 33 | 33 | 24.3188 | 1.8498 | FAIL R5 |   |

(2 charts on this sheet)

**Sheet: Linearity**

| Rev D output at 5 g against 1 g |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Static balance k.x = m.a + electrostatic force, solved by repeated substitution. Checks R3 over the ±5 g range. |   |   |   |   |   |   |   |
| Quantity | Unit | -3 sigma, 1 g | -3 sigma, 5 g | Nominal, 1 g | Nominal, 5 g | +3 sigma, 1 g | +3 sigma, 5 g |
| Acceleration | g | 1 | 5 | 1 | 5 | 1 | 5 |
| First estimate | µm | 0.0415 | 0.2073 | 0.0455 | 0.2273 | 0.0501 | 0.2504 |
| Pass 1 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2276 | 0.0501 | 0.2508 |
| Pass 2 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 3 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 4 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 5 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 6 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 7 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 8 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 9 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Pass 10 | µm | 0.0415 | 0.2076 | 0.0455 | 0.2277 | 0.0501 | 0.2509 |
| Output per g, (C1 - C2)/a | fF/g | 26.7814 | 26.9714 | 27.3463 | 27.5645 | 28.1174 | 28.373 |
| 5 g reading against 1 g |   |   | 0.0071 |   | 0.008 |   | 0.0091 |
| The sensor reads high by a little under 1% at 5 g. One trim step is worth about 0.5%, so half a step is another 0.27%. |   |   |   |   |   |   |   |
| Trim to 199 mV/g at 1 g, not 200. That centres the curve and keeps every reading to 5 g inside 200 mV/g ± 1%. |   |   |   |   |   |   |   |
| Worst reading with trim aimed at 199 mV/g at 1 g (mV/g) |   | Low | 198.426 | High | 201.389 | PASS |   |

**Sheet: Total\_noise**

| Electronics noise plus gas noise, estimate |   |   |   |   |
|---|---|---|---|---|
| Outside REQ-004 (R2 is electronics only). Gas damping taken from the Q and resonance probed on L2607 at package pressure, scaled by finger count. |   |   |   |   |
| Quantity | Unit | Rev C | Rev D | Note |
| Moving mass, nominal | ug | 59.3832 | 62.9767 |   |
| Damping | µN.s/m | 1076.92 | 1144.23 | Rev C from lot averages. No trend with gap was seen across the lot |
| Temperature | K | 295 | 295 | Probe condition, assumed |
| Gas noise | µg/√Hz | 7.1927 | 6.991 |   |
| Electronics noise, nominal | µg/√Hz | 8.1076 | 13.5346 | AFE212 guaranteed maximum |
| Total | µg/√Hz | 10.8383 | 15.2335 |   |
| Q with front end running |   | 0.5512 | 0.8084 | At the Rev C backfill pressure |

**Sheet: Rules**

| Rev D against OMF-DR-025 v3.2, drawn dimensions |   |   |   |   |   |
|---|---|---|---|---|---|
| Values marked "layout" were measured on LC7\_RevD\_layout.dxf after export. The others follow Inputs. |   |   |   |   |   |
| Rule | Description | Limit (µm) | Rev D (µm) | Where | Result |
| GRID.1 | Vertices on 0.05 grid | 0.05 | 0.05 | layout, all layers | PASS |
| DEV.1 | Minimum trench | 2 | 2 | stop gap; next is g1 | PASS |
| DEV.2 | Minimum silicon line | 3 | 4 | fingers | PASS |
| DEV.3 | Flexure to neighbouring silicon | 4 | 4 | plate, fold and field sides | PASS |
| DEV.4 | Anchored silicon on different nets | 8 | 8 | layout, PM anchor to FLD | PASS |
| DEV.5 | Finger length / width | 55 | 53.75 | held by REQ-004 | PASS |
| DEV.6 | Release hole side | 5 | 8 |   | PASS |
| REL.1 | Released silicon to nearest etched edge | 15 | 13.9 | layout, centre of four holes | PASS |
| REL.2 | Anchored silicon, minimum width | 50 | 80 | layout, busbars | PASS |
| MET.1 | METAL1 enclosure | 10 | 10 | layout, METAL1 identical to Rev C | PASS |
| DIE.1 | Silicon to die outline | 50 | 100 | layout, FLD | PASS |
| DEV.3 | Truss top to FLD pad | 4 | 7 | FLD pad lower edge at y = 415 | PASS |

… (4 more sheets in the original file: Validation, AFE212, CDSEM\_raw, Probe\_raw)

## LC7\_RevD\_layout.dxf

[Open the file](output/LC7_RevD_layout.dxf) · CAD drawing (DXF), 310 KB

```
Drawing with 1,731 objects on the layers 0, Defpoints, DIE_OUTLINE, SOI_DEVICE, SOI_HOLES, METAL1, TEXT_NONMASK
Text in the drawing:
PM
FLD
C1
FLD
C2
PM
FLD
C2
FLD
C1
LC7 ACCEL DIE - LATAH CREEK SEISMIC
Rev D  2026-07-22  UNITS um  SOI_DEVICE = silicon kept, overlapping shapes merge  SOI_HOLES = etched
DRAWN um: spring beam 4.4 x 332.0 (4 corners, inner + outer), trench 4.0 on every beam side (plate, fold, field), truss 16.0
DRAWN um: plate 1335.2 x 800, 34 pairs/bank, finger 4.0, g1 2.7, g2 8.5, pitch 19.2, stop gap 2.0, holes 1392 x 8.0 sq
Re-cut DEVICE reticle only (SOI_DEVICE, SOI_HOLES). METAL1 unchanged from Rev C. Write as drawn, no bias
```

## LC7\_RevD\_release\_memo.docx

[Open the file](output/LC7_RevD_release_memo.docx) · Word document, 132 KB

**To:** Delia Elliott, Daniel Hussain **From:** MEMS Design **Date:** July 22, 2026

LC7_RevD_layout.dxf is final and ready to go to Owyhee. By calculation, Rev D meets R1, R2, R3, R4, R6 and R7 of REQ-004 over the whole process window. **It does not meet R5: scale factor is 27 fF/g, not 45.** R5 is what gives. Nothing REQ-004 lets us change can deliver 45 together with the resonance and shock requirements. Neither the noise limit nor the recorders need it.

**Delia:** the file must reach Owyhee before noon Mountain, Friday, July 24. **Daniel:** please revise R5 to “25 fF/g or better”, the least that still meets the noise limit (R2), before the file goes.

#### Final drawn dimensions (µm)

|                              | **Rev C** | **Rev D**   |                           | **Rev C** | **Rev D** |
|------------------------------|-----------|-------------|---------------------------|-----------|-----------|
| Spring beam width            | 3.6       | **4.4**     | Finger pairs per bank     | 32        | **34**    |
| Spring beam length           | 300       | **332**     | Sense gap g1              | 2.8       | **2.7**   |
| Trench, outer beam to field  | 40        | **4.0**     | Back gap g2               | 8.0       | **8.5**   |
| Trench, inner beam to plate  | 30        | **4.0**     | Stop gap                  | 2.0       | **2.0**   |
| Trench between the two beams | 20        | **4.0**     | Release holes, 8.0 square | 1,313     | **1,392** |
| Truss height                 | 20        | **16**      | Busbar length             | 620       | **652**   |
| Plate width                  | 1,252.8   | **1,335.2** | PM anchor to field trench | 12        | **8.0**   |

Finger length, width and overlap, plate height, pads and METAL1 are unchanged. The layout passes every OMF-DR-025 rule, so no waiver is needed.

#### What to expect from the parts

| **REQ-004 item**                            | **Limit**      | **Rev C, window**     | **Rev D, nominal** | **Rev D, window** | **Met?** |
|---------------------------------------------|----------------|-----------------------|--------------------|-------------------|----------|
| R1 resonance, front end running             | 2,350 ± 200 Hz | 1,142 to 2,043        | 2,338              | 2,220 to 2,455    | Yes      |
| R2 electronics noise                        | ≤ 15 µg/√Hz    | 4.4 to 12.7           | 13.5               | 12.8 to 14.2      | Yes      |
| R3 module output, fine trim needed          | 0.80 to 1.25   | 0.54 to 1.55 (code 4) | 0.91 (code 6)      | 0.87 to 0.96      | Yes      |
| R4 spring force ÷ carrier pull, on the stop | above 1        | 0.61 to 1.38          | 1.38               | 1.30 to 1.46      | Yes\*    |
| R5 scale factor                             | ≥ 45 fF/g      | 32 to 93              | 27.3               | 26.1 to 28.9      | **No**   |
| R6 static pull-in ÷ VMOD                    | ≥ 1.5          | 1.3 to 1.9            | 2.1                | 2.1 to 2.2        | Yes      |
| R7 capacitance per side                     | ≤ 2.0 pF       | 1.66 to 1.79          | 1.83               | 1.76 to 1.91      | Yes      |

The window is the L2607 edge loss, mean ± 3σ, with 25.0 ± 0.5 µm silicon and VMOD from 2.94 to 3.06 V. All six still pass with a further ±0.01 µm lot shift and ±2% stiffness. The same model reproduces L2607 on 39 dies: resonance within 0.2% on average (1% scatter) and scale factor within 0.1% (3% scatter).

Wafer probe at 1 V will read about 2,495 Hz (2,380 to 2,610), because the 3 V carrier lowers resonance by about 155 Hz. Those are good dies.

#### Why these dimensions

(picture)

**Resonance.** Silicon facing a wide trench etches back more, and less evenly across the wafer. Rev C springs sit in 20 to 40 µm openings. Rev D surrounds every beam with 4.0 µm trenches, which cuts the beam’s width variation to about a third. The wider, longer beam cuts sensitivity further. The old sheet also used the polysilicon modulus (160 GPa, now 169) and left out the carrier. With the carrier on, none of the 39 Rev C dies is inside the R1 band.

**Latching.** The seven units in TR-0342 were held by the 3 V carrier, not by stiction. On the stop, the sense gap is down to about 0.8 µm and the carrier pulls harder than a soft spring. Every unit that latched had a force ratio below 1, every unit that survived was at 0.99 or above, and all seven let go when power was removed. Spare dies W3/7 and W3/11 also calculate below 1, yet came back from the same drop without power. Rev D is at 1.30 or better everywhere.

**Scale factor.** At 2,350 Hz, more signal can only come from a tighter gap or more fingers. Fingers stop at 2.0 pF and the plate width. At the worst corner a g1 of 2.6 latches and 2.8 misses the noise limit, so g1 is 2.7. Even with latching ignored, the comb tops out near 43 fF/g.

#### Answers to the thread

| **Who**     | **Asked for**                                  | **Answer and reason**                                                                                                                                                                                                                                                                          |
|-------------|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Ryan**    | Add 0.7 to the spring, change nothing else     | **No.** It centres the average die at 2,356 Hz but leaves the spread: 1,900 to 2,828 Hz, with noise up to 22 µg/√Hz. The July 24 slot stands. Please write the file as drawn, with no bias.                                                                                                    |
| **Ama**     | g1 down to 2.4                                 | **No.** The spring would have only 0.42 of the force needed to leave the stop, and capacitance would reach 2.04 pF. For calibration, change the gain code from 4 to 6 and trim to 199 mV/g at 1 g. The sensor reads up to 0.9% high at 5 g, and this keeps the full range inside ±1%.          |
| **Jessica** | Anti-stiction coating (OPT-A)                  | **No.** The parts latched electrically. A coating does not touch that pull, and the Rev D dimensions remove it. This saves \$6,800 and two weeks. Please repeat TR-0342 on the first Rev D dies, powered, at VMOD 3.06 V.                                                                      |
| **Heather** | Keep Rev C’s quiet; no change at the recorders | **No** on the noise. Rev C is that quiet because its springs are too soft, which is also why it latches. Typical electronics noise goes from 8 to 13.5 µg/√Hz; with gas noise I estimate 11 to 15 in total. **Yes** on the recorders: output stays at 200 mV/g and nobody needs to visit them. |

#### What is not yet proven

R4 is met by calculation. Only the powered drop test proves it, so hold sonde assembly until Jessica’s retest passes (\* in the table). The edge loss at 4.0 µm is read between OMF’s measured 3.0 and 5.0 µm structures, so please have Owyhee include spring widths in the Rev D CD-SEM data, as they did for L2607. Noise has the least room, 5% at the worst corner. The two Rev C sondes in the Placer Ridge test hole can latch on a nearby blast; if a channel goes to the rail, it will stay there until its power is cycled.
