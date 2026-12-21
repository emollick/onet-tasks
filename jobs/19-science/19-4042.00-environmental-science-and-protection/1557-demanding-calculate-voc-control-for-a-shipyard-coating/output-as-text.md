# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AMG-26-041\_Building\_47\_calculations.xlsx

[Open the file](output/AMG-26-041_Building_47_calculations.xlsx) · Excel workbook, 236 KB

**Sheet: Summary**

| Building 47 coating hall: results of engineering test AMG-26-041, 9 June 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Permit APCD2023-PTO-004719. Every figure is a live link to the calculation sheets. Internal engineering test; figures are not for submission to the District. |   |   |   |   |   |   |
| 1. Flow, scfm wet / dscfm dry |   |   |   |   |   |   |
| Location | Run 1 | Run 2 | Run 3 | Cure | Spray mean | Note |
| TL-1 Hall exhaust, scfm | 60786.9 | 61343 | 60502.1 | 45554 | 60877.3 | TL-2 + TL-3. Pitot traverse not valid (swirl) |
| TL-1 Hall exhaust, dscfm | 59807.4 | 60332.4 | 59475.6 | 44768.1 | 59871.8 |   |
| TL-2 Clean-air stack, scfm | 54501.1 | 55004.2 | 54242.1 | 39475.2 | 54582.5 |   |
| TL-2 Clean-air stack, dscfm | 53636.8 | 54112.2 | 53335.8 | 38807.3 | 53694.9 |   |
| TL-3 Oxidizer inlet, scfm | 6285.76 | 6338.78 | 6259.99 | 6078.88 | 6294.84 |   |
| TL-3 Oxidizer inlet, dscfm | 6170.61 | 6220.18 | 6139.84 | 5960.77 | 6176.88 |   |
| TL-4 Oxidizer exhaust, scfm | 6651.37 | 6705.09 | 6625.82 | — | 6660.76 | Not traversed in cure mode |
| TL-4 Oxidizer exhaust, dscfm | 6469 | 6519.8 | 6439.38 | — | 6476.06 |   |
| TL-5 Make-up air, scfm | 46601.6 | 46994.6 | 46563.3 | 34796.4 | 46719.8 |   |
| TL-5 Make-up air, dscfm | 45946.1 | 46313.8 | 45877.6 | 34272.5 | 46045.9 |   |
| 2. VOC mass rate, lb/h (as the compounds) |   |   |   |   |   |   |
| Location | Run 1 | Run 2 | Run 3 | Mean |   | Note |
| TL-1 | 40.5782 | 51.3602 | 53.0185 | 48.319 |   |   |
| TL-2 | 1.6453 | 2.152 | 2.2552 | 2.0175 |   | Run 3 on post-run calibration |
| TL-3 | 37.8928 | 48.5846 | 50.2345 | 45.5706 |   |   |
| TL-4 | 1.1264 | 1.44 | 1.4938 | 1.3534 |   |   |
| 3. Efficiencies and permit comparison |   |   |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Mean or cycle | Limit | Result |
| Rotor removal | 0.9595 | 0.9581 | 0.9575 | 0.9583 | — | — |
| Oxidizer destruction (Condition 6) | 0.9703 | 0.9704 | 0.9703 | 0.9703 | 0.95 | MEETS |
| Control system (Condition 7) | 0.9317 | 0.9301 | 0.9293 | 0.9303 | 0.9 | MEETS |
| Hall capture efficiency (cycle) |   |   |   | 0.8748 | — | — |
| Combined capture and control (Condition 8) |   |   |   | 0.8139 | 0.85 | FAILS |
| VOC emitted over the cycle = day total 9 June, lb (Condition 9) |   |   |   | 50.0084 | 75 | MEETS |
| VOC content as applied, g/L (Condition 10) |   |   |   | 303.779 | 340 | MEETS |
| 4. Permanent total enclosure and make-up air |   |   |   |   |   |   |
| Quantity | Spray | Cure | Limit |   |   | Note |
| Face velocity at present settings, ft/min (spray mean) | 166.952 | 126.859 | 200 |   |   | Hall does not qualify in either mode |
| Present make-up air, scfm | 46719.8 | 34796.4 |   |   |   |   |
| Present make-up fan speed, Hz | 60 | 44.6 |   |   |   | PLC log |
| Highest make-up air that qualifies, scfm | 43542.1 | 28594 |   |   |   | Spray: lowest of three runs |
| Matching fan speed, Hz | 56.1 | 36.6 |   |   |   | No margin |
| Recommended fan speed, Hz | 54 | 35 |   |   |   | With margin |
| Expected face velocity at recommended speed, ft/min | 217.62 | 215.182 | 200 |   |   | To be confirmed by traverse |
| 5. Two blocks a day (Condition 9, 75 lb) |   |   |   |   |   |   |
| Quantity | Present settings | As total enclosure | Limit |   |   | Note |
| VOC emitted for two blocks, lb | 100.017 | 37.4279 | 75 |   |   | Right column only after the demonstration shows it |
| Most mixed primer in a day, gal | 173.221 | 462.89 |   |   |   |   |
| The same in whole kits of 5.25 gal | 32 | 88 |   |   |   |   |
| Sheets: Inputs, Cyclonic, Flow, FID\_cal, Speciation, Emissions, Materials, Capture, Cycle, Enclosure, Production, Checks; raw records in FID\_data and PLC\_data. Blue = entered, black = formula, yellow = key result. |   |   |   |   |   |   |

**Sheet: Inputs**

| Constants, limits and settings |   |   |   |   |
|---|---|---|---|---|
| Blue = entered from the record or a method; black = calculated. Every other sheet refers here. |   |   |   |   |
| Item | Value | Unit | Source |   |
| Standard temperature | 528 | °R | Permit Condition 2; test plan 5 (68 °F) |   |
| Standard pressure | 29.92 | in. Hg | Permit Condition 2 |   |
| Molar volume at standard conditions | 385.3 | ft³/lb-mol | Test plan 5 |   |
| Pitot constant Kp | 85.49 | ft/s units | EPA Method 2 |   |
| Dry molecular weight of ambient air | 28.96 | lb/lb-mol | Ambient composition, all locations except TL-4 (test plan 3) |   |
| Inches of water per inch of mercury | 13.6 |   | EPA Method 2 |   |
| Dry gas meter Y (MB-4) | 1.008 |   | Equipment calibration, 2 June; post-test 1.003 is within 5 % |   |
| Meter volume constant K1 | 17.64 | °R/in. Hg | EPA Method 5, eq. 5-1 |   |
| Water vapor constant | 0.0471 | scf/g | EPA Method 4 |   |
| Limit, oxidizer destruction | 0.95 |   | Permit Condition 6 |   |
| Limit, control system efficiency | 0.9 |   | Permit Condition 7 |   |
| Limit, combined capture and control | 0.85 |   | Permit Condition 8 |   |
| Limit, VOC emitted per calendar day | 75 | lb | Permit Condition 9 |   |
| Limit, VOC content as applied | 340 | g/L | Permit Condition 10 |   |
| Minimum face velocity, natural draft openings | 200 | ft/min | EPA Method 204 |   |
| Hall pressure equivalent to 200 ft/min | 0.007 | in. H2O | EPA Method 204 |   |
| Maximum opening area / enclosure surface | 0.05 |   | EPA Method 204 |   |
| Minimum distance, opening diameters | 4 |   | EPA Method 204 |   |
| Maximum average rotation angle | 20 | deg | EPA Method 1, 11.4 (average of absolute values) |   |
| FID drift limit, fraction of span | 0.03 |   | EPA Method 25A |   |
| Make-up fan speed, spray (present) | 60 | Hz | PLC log, 07:45 to 12:15 |   |
| Make-up fan speed, cure (present) | 44.6 | Hz | PLC log, 12:20 to 15:30. Drawing B47-M-0301 states 45 Hz; the log is used. |   |
| Cycle start (first spray) | 07:45 | PDT | PLC state IDLE to SPRAY; FID-1 rise in the same minute |   |
| Change of flow/bag data, Run 1 to Run 2 | 09:20 | PDT | Middle of the gap between runs |   |
| Change of flow/bag data, Run 2 to Run 3 | 10:43 | PDT | Middle of the gap between runs |   |
| Change to cure flow/bag data | 12:20 | PDT | PLC log: fans turned down |   |
| Cycle end (last minute before release) | 15:34 | PDT | PLC state RELEASED first logged 15:35 |   |
| Run periods |   |   |   |   |
| Period | Start | Last minute | Barometer, in. Hg / note |   |
| Run 1 | 08:10 | 09:09 | 29.94 |   |
| Run 2 | 09:30 | 10:29 | 29.93 |   |
| Run 3 | 10:55 | 11:54 | 29.91 |   |
| Cure (bag 1837-04) | 12:20 | 15:19 | 29.89 |   |
| Each run is the 60 one-minute averages stamped from the start minute. Barometer read at grade; no height correction (under 0.05 in. Hg). |   |   |   |   |
| Compounds |   |   |   |   |
| Compound | Mol. weight | Carbons | FID response factor per carbon (MEL-26-1837, section 2) | VOC? (1 = yes) |
| Xylenes + ethylbenzene | 106.17 | 8 | 0.98 | 1 |
| n-Butanol | 74.12 | 4 | 0.84 | 1 |
| MIBK | 100.16 | 6 | 0.83 | 1 |
| Acetone (exempt) | 58.08 | 3 | 0.68 | 0 |
| Methane (not a VOC) | 16.04 | 1 | 1.06 | 0 |

**Sheet: Cyclonic**

| Cyclonic-flow check (EPA Method 1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Null rotation angles from the field sheets. The test is on the average of the absolute angles; the field sheets averaged the signed angles. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| TL-1 | 27 | 31 | 24 | 18 | -12 | -22 | -29 | -25 | 30 | 28 | 21 | 14 | -17 | -24 | -31 |
| TL-2 | 3 | 5 | 2 | 0 | -4 | -6 | -3 | 2 | 4 | 6 | 3 | 0 | -2 | -5 | -7 |
| TL-3 | 6 | 4 | 0 | -3 | -5 | -8 | -6 | 2 | 7 | 5 | 3 | 0 | -4 | -6 | -9 |
| TL-4 | 2 | 3 | 0 | 0 | -2 | -4 | -3 | 1 | 3 | 2 | 0 | -1 | -3 | -5 | -2 |
| TL-5 | 8 | 5 | -3 | -9 | 11 | 6 | -4 | -10 | 9 | 4 | -5 | -8 | 12 | 3 | -6 |
| TL-1 exceeds 20 degrees: its pitot flow is not usable. The hall exhaust flow is taken as TL-2 + TL-3 (drawing B47-M-0301, notes 1 to 4: no air enters or leaves between them; seal leakage under 0.5 %). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Concentration at TL-1 (FID and bag) is not affected by swirl and is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Flow**

| Velocity, moisture and volumetric flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EPA Methods 2, 3 and 4. One column per traverse. Field data in blue, calculation in black. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Location | TL-1 | TL-1 | TL-1 | TL-1 | TL-2 | TL-2 | TL-2 | TL-2 | TL-3 | TL-3 | TL-3 | TL-3 | TL-4 | TL-4 | TL-4 |
| Period | Run 1 | Run 2 | Run 3 | Cure | Run 1 | Run 2 | Run 3 | Cure | Run 1 | Run 2 | Run 3 | Cure | Run 1 | Run 2 | Run 3 |
| ΔP point 1, in. H2O | 0.51 | 0.541 | 0.526 | 0.298 | 0.486 | 0.506 | 0.472 | 0.26 | 0.38 | 0.39 | 0.4 | 0.36 | 0.29 | 0.29 | 0.29 |
| ΔP point 2, in. H2O | 0.815 | 0.839 | 0.8 | 0.468 | 0.694 | 0.709 | 0.693 | 0.372 | 0.54 | 0.55 | 0.56 | 0.51 | 0.39 | 0.4 | 0.39 |
| ΔP point 3, in. H2O | 1.051 | 1.073 | 1.072 | 0.605 | 0.819 | 0.876 | 0.804 | 0.42 | 0.66 | 0.65 | 0.64 | 0.57 | 0.46 | 0.48 | 0.45 |
| ΔP point 4, in. H2O | 1.323 | 1.355 | 1.291 | 0.733 | 0.915 | 0.925 | 0.923 | 0.479 | 0.72 | 0.73 | 0.73 | 0.67 | 0.52 | 0.52 | 0.55 |
| ΔP point 5, in. H2O | 1.445 | 1.465 | 1.448 | 0.824 | 0.907 | 0.902 | 0.93 | 0.48 | 0.74 | 0.76 | 0.7 | 0.7 | 0.53 | 0.54 | 0.55 |
| ΔP point 6, in. H2O | 1.387 | 1.41 | 1.418 | 0.768 | 0.794 | 0.829 | 0.791 | 0.438 | 0.65 | 0.66 | 0.65 | 0.57 | 0.46 | 0.49 | 0.46 |
| ΔP point 7, in. H2O | 1.176 | 1.213 | 1.152 | 0.672 | 0.692 | 0.69 | 0.666 | 0.363 | 0.53 | 0.54 | 0.55 | 0.5 | 0.39 | 0.4 | 0.39 |
| ΔP point 8, in. H2O | 0.77 | 0.791 | 0.788 | 0.422 | 0.49 | 0.49 | 0.509 | 0.255 | 0.39 | 0.39 | 0.39 | 0.36 | 0.29 | 0.29 | 0.28 |
| ΔP point 9, in. H2O | 0.522 | 0.564 | 0.536 | 0.306 | 0.506 | 0.493 | 0.502 | 0.263 | 0.39 | 0.4 | 0.4 | 0.37 | 0.27 | 0.29 | 0.28 |
| ΔP point 10, in. H2O | 0.819 | 0.865 | 0.788 | 0.456 | 0.665 | 0.709 | 0.65 | 0.361 | 0.56 | 0.57 | 0.53 | 0.51 | 0.4 | 0.39 | 0.38 |
| ΔP point 11, in. H2O | 1.112 | 1.111 | 1.037 | 0.607 | 0.779 | 0.797 | 0.776 | 0.411 | 0.62 | 0.63 | 0.61 | 0.61 | 0.45 | 0.46 | 0.48 |
| ΔP point 12, in. H2O | 1.296 | 1.322 | 1.279 | 0.755 | 0.912 | 0.943 | 0.912 | 0.48 | 0.7 | 0.73 | 0.7 | 0.69 | 0.54 | 0.55 | 0.5 |
| ΔP point 13, in. H2O | 1.429 | 1.477 | 1.468 | 0.804 | 0.925 | 0.928 | 0.944 | 0.492 | 0.72 | 0.74 | 0.74 | 0.69 | 0.53 | 0.54 | 0.53 |
| ΔP point 14, in. H2O | 1.319 | 1.331 | 1.376 | 0.745 | 0.813 | 0.837 | 0.785 | 0.41 | 0.64 | 0.64 | 0.61 | 0.62 | 0.46 | 0.46 | 0.45 |
| ΔP point 15, in. H2O | 1.173 | 1.08 | 1.12 | 0.632 | 0.655 | 0.677 | 0.674 | 0.368 | 0.53 | 0.55 | 0.53 | 0.52 | 0.39 | 0.4 | 0.38 |
| ΔP point 16, in. H2O | 0.727 | 0.753 | 0.721 | 0.422 | 0.494 | 0.497 | 0.49 | 0.256 | 0.38 | 0.4 | 0.38 | 0.38 | 0.29 | 0.29 | 0.29 |
| Ts point 1, °F | 76 | 78 | 79 | 79 | 80 | 83 | 84 | 83 | 137 | 140 | 142 | 139 | 243 | 246 | 249 |
| Ts point 2, °F | 76 | 75 | 79 | 79 | 80 | 81 | 84 | 84 | 139 | 139 | 139 | 142 | 247 | 249 | 248 |
| Ts point 3, °F | 77 | 79 | 78 | 81 | 80 | 83 | 82 | 84 | 139 | 138 | 139 | 141 | 240 | 250 | 250 |
| Ts point 4, °F | 74 | 77 | 79 | 80 | 81 | 82 | 84 | 85 | 139 | 140 | 140 | 142 | 248 | 250 | 249 |
| Ts point 5, °F | 78 | 79 | 79 | 80 | 81 | 82 | 83 | 85 | 137 | 140 | 141 | 142 | 246 | 248 | 251 |
| Ts point 6, °F | 76 | 77 | 79 | 79 | 79 | 84 | 84 | 84 | 137 | 140 | 141 | 143 | 245 | 247 | 247 |
| Ts point 7, °F | 75 | 77 | 79 | 81 | 80 | 82 | 83 | 83 | 138 | 138 | 141 | 142 | 245 | 248 | 249 |
| Ts point 8, °F | 75 | 77 | 80 | 79 | 79 | 82 | 86 | 83 | 137 | 138 | 139 | 141 | 250 | 248 | 246 |
| Ts point 9, °F | 77 | 77 | 78 | 81 | 81 | 82 | 83 | 85 | 138 | 138 | 139 | 142 | 245 | 247 | 251 |
| Ts point 10, °F | 77 | 76 | 79 | 80 | 80 | 82 | 84 | 85 | 137 | 138 | 143 | 140 | 242 | 245 | 248 |
| Ts point 11, °F | 77 | 78 | 80 | 83 | 81 | 81 | 84 | 84 | 136 | 141 | 140 | 142 | 244 | 249 | 247 |
| Ts point 12, °F | 77 | 77 | 80 | 79 | 79 | 83 | 84 | 85 | 137 | 139 | 142 | 143 | 245 | 246 | 252 |
| Ts point 13, °F | 76 | 77 | 79 | 81 | 80 | 82 | 84 | 84 | 137 | 139 | 141 | 141 | 246 | 243 | 247 |
| Ts point 14, °F | 76 | 77 | 79 | 83 | 80 | 82 | 83 | 84 | 137 | 139 | 140 | 141 | 246 | 249 | 247 |
| Ts point 15, °F | 77 | 77 | 79 | 79 | 82 | 80 | 83 | 84 | 137 | 138 | 140 | 141 | 247 | 247 | 247 |
| Ts point 16, °F | 75 | 77 | 80 | 81 | 80 | 81 | 82 | 84 | 136 | 138 | 141 | 142 | 245 | 246 | 252 |
| Static pressure, in. H2O | -3.4 | -3.46 | -3.39 | -1.95 | -0.18 | -0.18 | -0.18 | -0.1 | 2.64 | 2.59 | 2.57 | 2.4 | -0.09 | -0.09 | -0.09 |
| Barometer, in. Hg | 29.94 | 29.93 | 29.91 | 29.89 | 29.94 | 29.93 | 29.91 | 29.89 | 29.94 | 29.93 | 29.91 | 29.89 | 29.94 | 29.93 | 29.91 |
| Pitot coefficient Cp | 0.84 | 0.84 | 0.84 | 0.84 | 0.828 | 0.828 | 0.828 | 0.828 | 0.836 | 0.836 | 0.836 | 0.836 | 0.807 | 0.807 | 0.807 |
| Duct area, ft² | 19.635 | 19.635 | 19.635 | 19.635 | 19.635 | 19.635 | 19.635 | 19.635 | 2.6398 | 2.6398 | 2.6398 | 2.6398 | 3.687 | 3.687 | 3.687 |
| Dry bulb, °F | 76.7 | 76.8 | 79.5 | 80.7 | 79.9 | 82 | 83.5 | 83.9 | 137.9 | 139.1 | 140.1 | 141.4 |   |   |   |
| Wet bulb, °F | 64.3 | 64.6 | 66 | 66.6 | 65.4 | 66.4 | 67.3 | 67.6 | 83.1 | 83.6 | 84.1 | 84.5 |   |   |   |
| Meter initial, ft³ |   |   |   |   |   |   |   |   |   |   |   |   | 412.306 | 446.171 | 481.406 |
| Meter final, ft³ |   |   |   |   |   |   |   |   |   |   |   |   | 445.721 | 480.956 | 515.843 |
| Average ΔH, in. H2O |   |   |   |   |   |   |   |   |   |   |   |   | 1 | 1 | 1 |
| Meter temperature, °F |   |   |   |   |   |   |   |   |   |   |   |   | 84 | 83 | 82 |
| Impinger gain, g |   |   |   |   |   |   |   |   |   |   |   |   | 15.6 | 15.9 | 15.8 |
| Silica gel gain, g |   |   |   |   |   |   |   |   |   |   |   |   | 4 | 4.7 | 5 |
| CO2, % dry |   |   |   |   |   |   |   |   |   |   |   |   | 0.8 | 0.8 | 0.8 |
| O2, % dry |   |   |   |   |   |   |   |   |   |   |   |   | 19.5 | 19.4 | 19.5 |
| Calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average √ΔP | 1.0146 | 1.0251 | 1.013 | 0.7624 | 0.8442 | 0.8535 | 0.8431 | 0.614 | 0.7513 | 0.7588 | 0.7505 | 0.7298 | 0.6412 | 0.6474 | 0.6405 |
| Average Ts, °F | 76.1875 | 77.1875 | 79.125 | 80.3125 | 80.1875 | 82 | 83.5625 | 84.125 | 137.375 | 138.938 | 140.5 | 141.5 | 245.25 | 247.375 | 248.75 |
| Absolute stack pressure, in. Hg | 29.69 | 29.6756 | 29.6607 | 29.7466 | 29.9268 | 29.9168 | 29.8968 | 29.8826 | 30.1341 | 30.1204 | 30.099 | 30.0665 | 29.9334 | 29.9234 | 29.9034 |
| Saturation pressure at wet bulb, in. Hg | 0.6073 | 0.6137 | 0.6444 | 0.6579 | 0.6311 | 0.6534 | 0.6741 | 0.6811 | 1.1422 | 1.1608 | 1.1796 | 1.1948 |   |   |   |
| Water vapor pressure, in. Hg | 0.4746 | 0.4832 | 0.5001 | 0.5068 | 0.4746 | 0.4852 | 0.4995 | 0.5056 | 0.552 | 0.5636 | 0.5777 | 0.5842 |   |   |   |
| Dry gas sampled, dscf |   |   |   |   |   |   |   |   |   |   |   |   | 32.7807 | 34.1762 | 33.8741 |
| Water vapor collected, scf |   |   |   |   |   |   |   |   |   |   |   |   | 0.9241 | 0.9713 | 0.9807 |
| Moisture fraction Bws | 0.016 | 0.0163 | 0.0169 | 0.017 | 0.0159 | 0.0162 | 0.0167 | 0.0169 | 0.0183 | 0.0187 | 0.0192 | 0.0194 | 0.0274 | 0.0276 | 0.0281 |
| Dry molecular weight | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.96 | 28.908 | 28.904 | 28.908 |

… (16 more rows and more columns in the original file)

**Sheet: FID\_cal**

| FID calibration error, drift and the FID-2 correction |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| EPA Method 25A: calibration error within 5 % of the gas value; zero and calibration drift within 3 % of span. |   |   |   |   |   |   |   |   |
| A. Pre-test calibration error |   |   |   |   |   |   |   |   |
| Analyzer | Location | Span | Gas | Certified | Response | Error, % of gas | Result |   |
| FID-1 | TL-1 | 250 | Zero air | 0 | 0.25 | — | — |   |
| FID-1 | TL-1 | 250 | Low | 75.2 | 74.72 | -0.0064 | pass |   |
| FID-1 | TL-1 | 250 | Mid | 126 | 126.13 | 0.001 | pass |   |
| FID-1 | TL-1 | 250 | High | 212 | 212.96 | 0.0045 | pass |   |
| FID-2 | TL-2 | 30 | Zero air | 0 | 0.03 | — | — |   |
| FID-2 | TL-2 | 30 | Low | 9.02 | 9 | -0.0022 | pass |   |
| FID-2 | TL-2 | 30 | Mid | 15.1 | 15.12 | 0.0013 | pass |   |
| FID-2 | TL-2 | 30 | High | 25.6 | 25.54 | -0.0023 | pass |   |
| FID-3 | TL-3 | 2500 | Zero air | 0 | 2.5 | — | — |   |
| FID-3 | TL-3 | 2500 | Low | 752 | 749.74 | -0.003 | pass |   |
| FID-3 | TL-3 | 2500 | Mid | 1248 | 1249.25 | 0.001 | pass |   |
| FID-3 | TL-3 | 2500 | High | 2120 | 2122.54 | 0.0012 | pass |   |
| FID-4 | TL-4 | 100 | Zero air | 0 | 0.1 | — | — |   |
| FID-4 | TL-4 | 100 | Low | 30.1 | 30.44 | 0.0113 | pass |   |
| FID-4 | TL-4 | 100 | Mid | 50.4 | 50.45 | 0.001 | pass |   |
| FID-4 | TL-4 | 100 | High | 85.3 | 85.54 | 0.0028 | pass |   |
| B. Post-run drift (change from the pre-test response, as a fraction of span) |   |   |   |   |   |   |   |   |
| Check | Analyzer | Span | Mid gas certified | Zero response | Mid response | Zero drift, % span | Mid drift, % span | Result |
| After Run 1 | FID-1 | 250 | 126 | 0.73 | 125.2 | 0.0019 | -0.0037 | pass |
| After Run 1 | FID-2 | 30 | 15.1 | 0.01 | 15 | -0.0007 | -0.004 | pass |
| After Run 1 | FID-3 | 2500 | 1248 | 9.76 | 1240 | 0.0029 | -0.0037 | pass |
| After Run 1 | FID-4 | 100 | 50.4 | 0.34 | 50.1 | 0.0024 | -0.0035 | pass |
| After Run 2 | FID-1 | 250 | 126 | 0 | 127 | -0.001 | 0.0035 | pass |
| After Run 2 | FID-2 | 30 | 15.1 | 0.06 | 15.2 | 0.001 | 0.0027 | pass |
| After Run 2 | FID-3 | 2500 | 1248 | 2.27 | 1256 | -0.0001 | 0.0027 | pass |
| After Run 2 | FID-4 | 100 | 50.4 | 0.24 | 49.9 | 0.0014 | -0.0055 | pass |
| After Run 3 | FID-1 | 250 | 126 | 0.09 | 124.6 | -0.0006 | -0.0061 | pass |
| After Run 3 | FID-2 | 30 | 15.1 | 0.04 | 13.97 | 0.0003 | -0.0383 | FAIL |
| After Run 3 | FID-3 | 2500 | 1248 | 6.19 | 1233 | 0.0015 | -0.0065 | pass |
| After Run 3 | FID-4 | 100 | 50.4 | 0.05 | 50.9 | -0.0005 | 0.0045 | pass |
| End of day | FID-1 | 250 | 126 | 0.9 | 125.1 | 0.0026 | -0.0041 | pass |
| End of day | FID-2 | 30 | 15.1 | 0.06 | 15 | 0.001 | -0.004 | pass |
| End of day | FID-3 | 2500 | 1248 | 6.27 | 1241 | 0.0015 | -0.0033 | pass |
| End of day | FID-4 | 100 | 50.4 | 0.14 | 50.2 | 0.0004 | -0.0025 | pass |
| C. FID-2, Run 3: result on both calibrations (Method 25A option when drift is exceeded) |   |   |   |   |   |   |   |   |
| Run 3 average as recorded (pre-test calibration), ppm C3 |   |   |   |   |   |   | 13.6822 |   |
| Run 3 average on post-run calibration = (C − zero) × certified ÷ (mid − zero) |   |   |   |   |   |   | 14.788 |   |
| Ratio |   |   |   |   |   |   | 1.0808 |   |
| The post-run value gives the higher emission and is used for the reported result. The bag (1837-07) predicts a value between the two (sheet Speciation), which fits a gradual loss of response during the run. |   |   |   |   |   |   |   |   |

**Sheet: Speciation**

| Bag results and conversion of FID reading to VOC mass |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bag ppmv from MEL-26-1837. The FID reading is the quantity of record; the bag only divides it among compounds. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Location | Period | Xylenes + EB | n-Butanol | MIBK | Acetone | Methane | FID reading the bag predicts, ppm C3 | FID average over bag period, ppm C3 | FID ÷ bag | VOC part of FID signal | M: lb VOC per lb-mol per ppm C3 |
| 1837-01 | TL-1 | Run 1 | 25.5 | 14.6 | 5.1 | 20.2 | 2.05 | 105.918 | 105.585 | 0.9969 | 0.8635 | 40.6002 |
| 1837-02 | TL-1 | Run 2 | 31.9 | 19.2 | 6.05 | 21 | 2.08 | 129.927 | 128.985 | 0.9927 | 0.8844 | 41.6841 |
| 1837-03 | TL-1 | Run 3 | 32.8 | 20.6 | 6.23 | 20.4 | 2.07 | 133.734 | 133.595 | 0.999 | 0.8908 | 42.1226 |
| 1837-04 | TL-1 | Cure | 6.83 | 5.85 | 0.891 | 0.213 | 2.09 | 26.7634 | 26.71 | 0.998 | 0.967 | 46.6303 |
| 1837-05 | TL-2 | Run 1 | 0.968 | 0.94 | 0.249 | 12.5 | 2.09 | 13.2343 | 12.9982 | 0.9822 | 0.3019 | 14.9147 |
| 1837-06 | TL-2 | Run 2 | 1.21 | 1.25 | 0.295 | 12.5 | 2.13 | 14.3044 | 14.3375 | 1.0023 | 0.3532 | 17.5234 |
| 1837-07 | TL-2 | Run 3 | 1.23 | 1.32 | 0.294 | 12.3 | 2.09 | 14.2833 | 13.6822 | 0.9579 | 0.3627 | 18.0543 |
| 1837-08 | TL-3 | Run 1 | 229 | 128 | 46.5 | 90.9 | 2.2 | 881.593 | 887.423 | 1.0066 | 0.929 | 43.623 |
| 1837-09 | TL-3 | Run 2 | 292 | 170 | 55.6 | 93.3 | 2.22 | 1110.02 | 1111.12 | 1.001 | 0.9421 | 44.2974 |
| 1837-10 | TL-3 | Run 3 | 304 | 187 | 57 | 87.6 | 2.18 | 1158.85 | 1151.85 | 0.994 | 0.9479 | 44.7385 |
| 1837-11 | TL-4 | Run 1 | 6.2 | 4.06 | 1.34 | 2.02 | 13.6 | 29.1532 | 28.995 | 0.9946 | 0.7881 | 37.5052 |
| 1837-12 | TL-4 | Run 2 | 7.79 | 5.45 | 1.6 | 2.11 | 15 | 35.8527 | 35.5405 | 0.9913 | 0.8122 | 38.8053 |
| 1837-13 | TL-4 | Run 3 | 8.16 | 5.82 | 1.61 | 1.98 | 13.1 | 36.4909 | 36.2095 | 0.9923 | 0.8363 | 39.9821 |
| I = Σ(ppmv × carbons × response factor) ÷ 3.   M = Σ(ppmv × molecular weight, VOC only) ÷ I.   Acetone and methane are in the FID signal but are not VOC, so they count in I and not in M. |   |   |   |   |   |   |   |   |   |   |   |   |
| FID and bag agree within 2 % everywhere except TL-2 Run 3 (4 % low), the run in which FID-2 lost response. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Emissions**

| VOC mass rates and efficiencies, Runs 1 to 3 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| lb/h = ppm C3 × M × scfm × 60 ÷ (385.3 × 10⁶). Mass is of the compounds themselves (permit Condition 2). |   |   |   |   |   |   |   |   |
| Location and run | FID, ppm C3 | M (Speciation) | Flow, scfm wet | VOC, lb/h | of which xylenes + EB | of which n-butanol | of which MIBK | Acetone, lb/h (exempt) |
| TL-1 Run 1 | 105.585 | 40.6002 | 60786.9 | 40.5782 | 25.5467 | 10.2113 | 4.8201 | 11.0706 |
| TL-1 Run 2 | 128.985 | 41.6841 | 61343 | 51.3602 | 32.118 | 13.4956 | 5.7465 | 11.5665 |
| TL-1 Run 3 | 133.595 | 42.1226 | 60502.1 | 53.0185 | 32.7752 | 14.3705 | 5.8729 | 11.1513 |
| TL-2 Run 1 | 12.9982 | 14.9147 | 54501.1 | 1.6453 | 0.8567 | 0.5808 | 0.2079 | 6.0517 |
| TL-2 Run 2 | 14.3375 | 17.5234 | 55004.2 | 2.152 | 1.1029 | 0.7954 | 0.2537 | 6.2329 |
| TL-2 Run 3, as recorded | 13.6822 | 18.0543 | 54242.1 | 2.0865 | 1.0566 | 0.7916 | 0.2383 | 5.7802 |
| TL-2 Run 3, post-run calibration (reported) | 14.788 | 18.0543 | 54242.1 | 2.2552 | 1.142 | 0.8556 | 0.2575 | 6.2474 |
| TL-3 Run 1 | 887.423 | 43.623 | 6285.76 | 37.8928 | 23.9558 | 9.348 | 4.589 | 5.2019 |
| TL-3 Run 2 | 1111.12 | 44.2974 | 6338.78 | 48.5846 | 30.632 | 12.4502 | 5.5025 | 5.3542 |
| TL-3 Run 3 | 1151.85 | 44.7385 | 6259.99 | 50.2345 | 31.2729 | 13.4298 | 5.5317 | 4.9297 |
| TL-4 Run 1 | 28.995 | 37.5052 | 6651.37 | 1.1264 | 0.6781 | 0.31 | 0.1383 | 0.1209 |
| TL-4 Run 2 | 35.5405 | 38.8053 | 6705.09 | 1.44 | 0.856 | 0.4181 | 0.1659 | 0.1268 |
| TL-4 Run 3 | 36.2095 | 39.9821 | 6625.82 | 1.4938 | 0.887 | 0.4417 | 0.1651 | 0.1177 |
| TL-1 flow is TL-2 + TL-3. TL-1 pitot flow is not used (sheet Cyclonic). |   |   |   |   |   |   |   |   |
| Efficiencies |   |   |   |   |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Mean of 3 | Limit | Result |   |   |
| Rotor removal, 1 − TL-2/TL-1 | 0.9595 | 0.9581 | 0.9575 | 0.9583 | — | — |   |   |
| Oxidizer destruction, 1 − TL-4/TL-3 (Condition 6) | 0.9703 | 0.9704 | 0.9703 | 0.9703 | 0.95 | MEETS |   |   |
| Control system, 1 − (TL-2 + TL-4)/TL-1 (Condition 7) | 0.9317 | 0.9301 | 0.9293 | 0.9303 | 0.9 | MEETS |   |   |
| Rotor removal, Run 3 as recorded | 0.9595 | 0.9581 | 0.9606 | 0.9594 | — | — |   |   |
| Control system, Run 3 as recorded | 0.9317 | 0.9301 | 0.9325 | 0.9314 | 0.9 | MEETS |   |   |
| Check: VOC closure (TL-2 + TL-3)/TL-1 | 0.9744 | 0.9879 | 0.99 | 0.9841 | — | — |   |   |
| Closure of 97 to 99 % supports the TL-2 + TL-3 flow. With the TL-1 pitot flow it would be 9 % lower. |   |   |   |   |   |   |   |   |

**Sheet: Materials**

| VOC introduced, 9 June 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Weights from the mix, flush and waste tickets; composition from lot certificates (EPA 24) and lab report section 3. |   |   |   |   |   |   |   |   |   |   |   |
| VOC weight fractions |   |   |   |   |   |   |   |   |   |   |   |
| Material | Density, lb/gal | Total volatiles, % | Water, % | Acetone, % | VOC, % | Check: sum of VOC species, % |   |   |   |   |   |
| Part A | 12.42 | 21.4 | 0.1 | 3.9 | 17.4 | 17.4 |   |   |   |   |   |
| Part B | 8.31 | 30 | 0 | 0 | 30 | 30 |   |   |   |   |   |
| T-10 | 6.96 | 100 | 0 | 30 | 70 | 70 |   |   |   |   |   |
| Drum W-118 |   | 61.5 | 0.2 | 17.2 | 44.1 | 44.1 |   |   |   |   |   |
| Kits |   |   |   |   |   |   |   |   |   |   |   |
| Kit | Mixed | Part A full, lb | Part A empty, lb | Part B full, lb | Part B empty, lb | T-10 net, lb | Mixed volume, gal | Counted? (1 = yes) | VOC in kit, lb | VOC counted, lb | Remark |
| 1 | 07:38 | 52.4 | 3.3 | 9 | 0.84 | 1.71 | 5.25 | 1 | 12.1884 | 12.1884 |   |
| 2 | 07:49 | 52.8 | 3 | 9.08 | 0.79 | 1.63 | 5.25 | 1 | 12.2932 | 12.2932 |   |
| 3 | 07:59 | 52.5 | 3 | 9.1 | 0.83 | 1.76 | 5.25 | 1 | 12.326 | 12.326 |   |
| 4 | 08:10 | 52.6 | 3.1 | 9.08 | 0.82 | 1.73 | 5.25 | 1 | 12.302 | 12.302 |   |
| 5 | 08:21 | 52.9 | 3.1 | 9.25 | 0.84 | 1.75 | 5.25 | 1 | 12.4132 | 12.4132 |   |
| 6 | 08:33 | 52.7 | 3.1 | 9.22 | 0.82 | 1.77 | 5.25 | 1 | 12.3894 | 12.3894 |   |
| 7 | 08:45 | 52.9 | 3.1 | 9.19 | 0.84 | 1.72 | 5.25 | 1 | 12.3742 | 12.3742 |   |
| 8 | 08:55 | 53.1 | 3.1 | 9.16 | 0.87 | 1.71 | 5.25 | 1 | 12.384 | 12.384 |   |
| 9 | 09:06 | 52.9 | 3.1 | 9.09 | 0.84 | 1.69 | 5.25 | 1 | 12.3232 | 12.3232 | Pail dented, contents OK |
| 10 | 09:16 | 52.8 | 3 | 9.17 | 0.8 | 1.68 | 5.25 | 1 | 12.3522 | 12.3522 |   |
| 11 | 09:26 | 52.7 | 3.2 | 9.16 | 0.81 | 1.8 | 5.25 | 1 | 12.378 | 12.378 |   |
| 12 | 09:38 | 53 | 3 | 9.21 | 0.82 | 1.78 | 5.25 | 1 | 12.463 | 12.463 |   |
| 13 | 09:48 | 52.6 | 3.2 | 9.13 | 0.84 | 1.74 | 5.25 | 1 | 12.3006 | 12.3006 |   |
| 14 | 10:00 | 52.7 | 3.1 | 9.2 | 0.81 | 1.73 | 5.25 | 1 | 12.3584 | 12.3584 |   |
| 15 | 10:12 | 52.9 | 2.9 | 9.1 | 0.8 | 1.72 | 5.25 | 1 | 12.394 | 12.394 |   |
| 16 | 10:22 | 52.4 | 2.9 | 9.05 | 0.82 | 1.75 | 5.25 | 1 | 12.307 | 12.307 |   |
| 17 | 10:32 | 52.9 | 3 | 9.03 | 0.77 | 1.69 | 5.25 | 0 | 12.3436 | 0 | Gelled, not sprayed; left in sealed W-119 |
| 18 | 10:42 | 53.4 | 3.1 | 9.11 | 0.84 | 1.7 | 5.25 | 1 | 12.4232 | 12.4232 |   |
| 19 | 10:54 | 53.1 | 3 | 9.08 | 0.79 | 1.79 | 5.25 | 1 | 12.4574 | 12.4574 |   |
| 20 | 11:06 | 52.9 | 3.2 | 9.1 | 0.87 | 1.72 | 5.25 | 1 | 12.3208 | 12.3208 |   |
| 21 | 11:16 | 52.6 | 3.1 | 9.13 | 0.81 | 1.7 | 5.25 | 1 | 12.299 | 12.299 |   |
| 22 | 11:27 | 52.7 | 3.1 | 9.15 | 0.84 | 1.72 | 5.25 | 1 | 12.3274 | 12.3274 |   |
| 23 | 11:38 | 53.1 | 3.3 | 9.18 | 0.85 | 1.73 | 5.25 | 1 | 12.3752 | 12.3752 | Last kit |
| Total |   |   |   |   |   |   | 115.5 | 22 | 284.093 | 271.75 |   |
| Balance, lb |   |   |   |   |   |   |   |   |   |   |   |
| Item | Full | Empty | Net | VOC, % | VOC, lb |   |   |   |   |   |   |
| Kits used |   |   |   |   | 271.75 |   |   |   |   |   |   |
| + T-10 flush | 41.6 | 7.3 | 34.3 | 70 | 24.01 |   |   |   |   |   |   |
| − Drum W-118 | 109.2 | 47.8 | 61.4 | 44.1 | -27.0774 |   |   |   |   |   |   |
| VOC introduced |   |   |   |   | 268.682 |   |   |   |   |   |   |
| Kit 17 is left out on both sides: it was mixed, not sprayed, and left the hall sealed whole as W-119 (not weighed). Any solvent it lost before the lid was clamped is not counted; that loss would lower capture slightly. |   |   |   |   |   |   |   |   |   |   |   |
| VOC content as applied (Condition 10), all counted kits |   |   |   |   |   |   |   |   |   |   |   |
| Coating volume from weights and densities, gal |   |   |   |   |   |   | 115.515 |   |   |   |   |
| Acetone, lb (density 6.60 lb/gal) |   |   |   |   |   |   | 54.0633 |   |   |   |   |
| Water, lb (density 8.33 lb/gal) |   |   |   |   |   |   | 1.0937 |   |   |   |   |
| VOC less water and exempt compounds, g/L |   |   |   |   |   |   | 303.779 | MEETS |   |   |   |

**Sheet: Capture**

| Capture efficiency, combined efficiency and VOC emitted |   |   |   |   |
|---|---|---|---|---|
| Permit Condition 8 (VOC captured ÷ VOC introduced over one complete cycle) and Condition 9. |   |   |   |   |
| A. Factor from TL-1 reading to lb/min, by period |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Cure |
| Hall exhaust flow, scfm wet | 60786.9 | 61343 | 60502.1 | 45554 |
| M, from the TL-1 bag | 40.6002 | 41.6841 | 42.1226 | 46.6303 |
| Bag | 1837-01 | 1837-02 | 1837-03 | 1837-04 |
| Factor, lb/min per ppm C3 | 0.0064 | 0.0066 | 0.0066 | 0.0055 |
| Minutes in period | 95 | 83 | 97 | 195 |
| VOC captured, lb | 58.1109 | 70.2324 | 79.7726 | 26.9293 |
| Share of minutes that were filled | 0.0947 | 0.2169 | 0.1856 | 0.0205 |
| B. Results |   |   |   |   |
| Quantity | Value | Unit | Limit | Result |
| VOC introduced | 268.682 | lb |   |   |
| VOC captured (through TL-1) | 235.045 | lb |   |   |
| VOC not captured | 33.6373 | lb |   |   |
| Hall capture efficiency | 0.8748 |   |   |   |
| Combined capture and control = capture × control system | 0.8139 |   | 0.85 | FAILS |
| Capture needed for 85.0 % at the measured control efficiency | 0.9136 |   |   |   |
| VOC emitted over the cycle = introduced × (1 − combined) | 50.0084 | lb | 75 | MEETS |
| of which not captured | 33.6373 | lb |   |   |
| of which from the two stacks | 16.3711 | lb |   |   |
| Combined efficiency with Run 3 as recorded | 0.8148 |   | 0.85 | FAILS |
| C. Cross-check: stack emissions summed directly from FID-2 and FID-4 over the cycle (not used in the results) |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Cure |
| TL-2 flow, scfm | 54501.1 | 55004.2 | 54242.1 | 39475.2 |
| TL-4 flow, scfm (cure scaled by TL-3) | 6651.37 | 6705.09 | 6625.82 | 6432.24 |
| VOC and acetone part only: M, TL-1 cure bag |   |   |   | 47.9534 |
| TL-2 reading subtracted (methane, cure only), ppm C3 | 0 | 0 | 0 | 0.7447 |
| TL-4 reading subtracted (methane, cure only), ppm C3 | 0 | 0 | 0 | 5.3987 |
| TL-2 factor, lb/min per ppm C3 | 0.0021 | 0.0025 | 0.0025 | 0.0049 |
| TL-4 factor, lb/min per ppm C3 | 0.0006 | 0.0007 | 0.0007 | 0.0008 |
| Stack VOC summed directly, lb | 16.2835 |   |   |   |
| No bags were taken at TL-2 or TL-4 in cure mode, so the cure part is an estimate. It is compared with row 24 on sheet Checks. |   |   |   |   |

**Sheet: Cycle**

| VOC through TL-1 over the coating cycle, minute by minute |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 07:45 to 15:34. Zero, span and purge minutes are not gas from the hall: they are removed and filled by a straight line between the adjoining sample minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Minute | Valve | Valid | Last valid minute | Next valid minute | TL-1 last | TL-1 next | TL-1 filled, ppm C3 | Period (1-3 spray, 4 cure) | VOC captured, lb/min | Upper fill, lb/min | Lower fill, lb/min | TL-2 last | TL-2 next | TL-2 filled, ppm C3 |
| 2026-06-09 07:45 | 465 | SAMPLE | 1 | 465 | 465 | 12.4 | 12.4 | 12.4 | 1 | 0.0794 | 0.0794 | 0.0794 | 2.39 | 2.39 | 2.39 |
| 2026-06-09 07:46 | 466 | SAMPLE | 1 | 466 | 466 | 22.5 | 22.5 | 22.5 | 1 | 0.1441 | 0.1441 | 0.1441 | 3.81 | 3.81 | 3.81 |
| 2026-06-09 07:47 | 467 | SAMPLE | 1 | 467 | 467 | 30.9 | 30.9 | 30.9 | 1 | 0.1979 | 0.1979 | 0.1979 | 5.02 | 5.02 | 5.02 |
| 2026-06-09 07:48 | 468 | SAMPLE | 1 | 468 | 468 | 38 | 38 | 38 | 1 | 0.2434 | 0.2434 | 0.2434 | 5.97 | 5.97 | 5.97 |
| 2026-06-09 07:49 | 469 | SAMPLE | 1 | 469 | 469 | 44.6 | 44.6 | 44.6 | 1 | 0.2857 | 0.2857 | 0.2857 | 6.86 | 6.86 | 6.86 |
| 2026-06-09 07:50 | 470 | SAMPLE | 1 | 470 | 470 | 49.8 | 49.8 | 49.8 | 1 | 0.319 | 0.319 | 0.319 | 7.64 | 7.64 | 7.64 |
| 2026-06-09 07:51 | 471 | SAMPLE | 1 | 471 | 471 | 54.5 | 54.5 | 54.5 | 1 | 0.3491 | 0.3491 | 0.3491 | 8.39 | 8.39 | 8.39 |
| 2026-06-09 07:52 | 472 | SAMPLE | 1 | 472 | 472 | 59.3 | 59.3 | 59.3 | 1 | 0.3798 | 0.3798 | 0.3798 | 8.87 | 8.87 | 8.87 |
| 2026-06-09 07:53 | 473 | SAMPLE | 1 | 473 | 473 | 62.8 | 62.8 | 62.8 | 1 | 0.4023 | 0.4023 | 0.4023 | 9.34 | 9.34 | 9.34 |
| 2026-06-09 07:54 | 474 | SAMPLE | 1 | 474 | 474 | 66.1 | 66.1 | 66.1 | 1 | 0.4234 | 0.4234 | 0.4234 | 9.82 | 9.82 | 9.82 |
| 2026-06-09 07:55 | 475 | SAMPLE | 1 | 475 | 475 | 68.8 | 68.8 | 68.8 | 1 | 0.4407 | 0.4407 | 0.4407 | 10.19 | 10.19 | 10.19 |
| 2026-06-09 07:56 | 476 | SAMPLE | 1 | 476 | 476 | 70.4 | 70.4 | 70.4 | 1 | 0.4509 | 0.4509 | 0.4509 | 10.56 | 10.56 | 10.56 |
| 2026-06-09 07:57 | 477 | SAMPLE | 1 | 477 | 477 | 73.2 | 73.2 | 73.2 | 1 | 0.4689 | 0.4689 | 0.4689 | 10.81 | 10.81 | 10.81 |
| 2026-06-09 07:58 | 478 | SAMPLE | 1 | 478 | 478 | 74.9 | 74.9 | 74.9 | 1 | 0.4798 | 0.4798 | 0.4798 | 11.06 | 11.06 | 11.06 |
| 2026-06-09 07:59 | 479 | SAMPLE | 1 | 479 | 479 | 76.2 | 76.2 | 76.2 | 1 | 0.4881 | 0.4881 | 0.4881 | 11.21 | 11.21 | 11.21 |
| 2026-06-09 08:00 | 480 | SAMPLE | 1 | 480 | 480 | 78.1 | 78.1 | 78.1 | 1 | 0.5003 | 0.5003 | 0.5003 | 11.47 | 11.47 | 11.47 |
| 2026-06-09 08:01 | 481 | SAMPLE | 1 | 481 | 481 | 79.2 | 79.2 | 79.2 | 1 | 0.5073 | 0.5073 | 0.5073 | 11.49 | 11.49 | 11.49 |
| 2026-06-09 08:02 | 482 | SAMPLE | 1 | 482 | 482 | 79.8 | 79.8 | 79.8 | 1 | 0.5111 | 0.5111 | 0.5111 | 11.54 | 11.54 | 11.54 |
| 2026-06-09 08:03 | 483 | SAMPLE | 1 | 483 | 483 | 79.8 | 79.8 | 79.8 | 1 | 0.5111 | 0.5111 | 0.5111 | 11.62 | 11.62 | 11.62 |
| 2026-06-09 08:04 | 484 | SAMPLE | 1 | 484 | 484 | 80.9 | 80.9 | 80.9 | 1 | 0.5182 | 0.5182 | 0.5182 | 11.63 | 11.63 | 11.63 |
| 2026-06-09 08:05 | 485 | SAMPLE | 1 | 485 | 485 | 81.3 | 81.3 | 81.3 | 1 | 0.5208 | 0.5208 | 0.5208 | 11.86 | 11.86 | 11.86 |
| 2026-06-09 08:06 | 486 | SAMPLE | 1 | 486 | 486 | 83.1 | 83.1 | 83.1 | 1 | 0.5323 | 0.5323 | 0.5323 | 12.09 | 12.09 | 12.09 |
| 2026-06-09 08:07 | 487 | SAMPLE | 1 | 487 | 487 | 84.3 | 84.3 | 84.3 | 1 | 0.54 | 0.54 | 0.54 | 11.91 | 11.91 | 11.91 |
| 2026-06-09 08:08 | 488 | SAMPLE | 1 | 488 | 488 | 85.4 | 85.4 | 85.4 | 1 | 0.547 | 0.547 | 0.547 | 12.02 | 12.02 | 12.02 |
| 2026-06-09 08:09 | 489 | SAMPLE | 1 | 489 | 489 | 87.8 | 87.8 | 87.8 | 1 | 0.5624 | 0.5624 | 0.5624 | 12.11 | 12.11 | 12.11 |
| 2026-06-09 08:10 | 490 | SAMPLE | 1 | 490 | 490 | 88.3 | 88.3 | 88.3 | 1 | 0.5656 | 0.5656 | 0.5656 | 12.04 | 12.04 | 12.04 |
| 2026-06-09 08:11 | 491 | SAMPLE | 1 | 491 | 491 | 88.6 | 88.6 | 88.6 | 1 | 0.5675 | 0.5675 | 0.5675 | 12.19 | 12.19 | 12.19 |
| 2026-06-09 08:12 | 492 | SAMPLE | 1 | 492 | 492 | 90.2 | 90.2 | 90.2 | 1 | 0.5778 | 0.5778 | 0.5778 | 12.45 | 12.45 | 12.45 |
| 2026-06-09 08:13 | 493 | SAMPLE | 1 | 493 | 493 | 91.3 | 91.3 | 91.3 | 1 | 0.5848 | 0.5848 | 0.5848 | 12.39 | 12.39 | 12.39 |
| 2026-06-09 08:14 | 494 | SAMPLE | 1 | 494 | 494 | 92.5 | 92.5 | 92.5 | 1 | 0.5925 | 0.5925 | 0.5925 | 12.68 | 12.68 | 12.68 |
| 2026-06-09 08:15 | 495 | SAMPLE | 1 | 495 | 495 | 94.8 | 94.8 | 94.8 | 1 | 0.6072 | 0.6072 | 0.6072 | 12.87 | 12.87 | 12.87 |
| 2026-06-09 08:16 | 496 | SAMPLE | 1 | 496 | 496 | 97.3 | 97.3 | 97.3 | 1 | 0.6232 | 0.6232 | 0.6232 | 12.97 | 12.97 | 12.97 |
| 2026-06-09 08:17 | 497 | SAMPLE | 1 | 497 | 497 | 98.8 | 98.8 | 98.8 | 1 | 0.6328 | 0.6328 | 0.6328 | 13.18 | 13.18 | 13.18 |
| 2026-06-09 08:18 | 498 | SAMPLE | 1 | 498 | 498 | 99.7 | 99.7 | 99.7 | 1 | 0.6386 | 0.6386 | 0.6386 | 13.3 | 13.3 | 13.3 |
| 2026-06-09 08:19 | 499 | SAMPLE | 1 | 499 | 499 | 99.9 | 99.9 | 99.9 | 1 | 0.6399 | 0.6399 | 0.6399 | 13.47 | 13.47 | 13.47 |
| 2026-06-09 08:20 | 500 | SAMPLE | 1 | 500 | 500 | 102.3 | 102.3 | 102.3 | 1 | 0.6553 | 0.6553 | 0.6553 | 13.67 | 13.67 | 13.67 |
| 2026-06-09 08:21 | 501 | SAMPLE | 1 | 501 | 501 | 103.5 | 103.5 | 103.5 | 1 | 0.6629 | 0.6629 | 0.6629 | 13.6 | 13.6 | 13.6 |
| 2026-06-09 08:22 | 502 | SAMPLE | 1 | 502 | 502 | 105.3 | 105.3 | 105.3 | 1 | 0.6745 | 0.6745 | 0.6745 | 13.62 | 13.62 | 13.62 |
| 2026-06-09 08:23 | 503 | SAMPLE | 1 | 503 | 503 | 106 | 106 | 106 | 1 | 0.679 | 0.679 | 0.679 | 13.71 | 13.71 | 13.71 |
| 2026-06-09 08:24 | 504 | SAMPLE | 1 | 504 | 504 | 105 | 105 | 105 | 1 | 0.6726 | 0.6726 | 0.6726 | 13.69 | 13.69 | 13.69 |
| 2026-06-09 08:25 | 505 | SAMPLE | 1 | 505 | 505 | 106.2 | 106.2 | 106.2 | 1 | 0.6802 | 0.6802 | 0.6802 | 13.67 | 13.67 | 13.67 |
| 2026-06-09 08:26 | 506 | SAMPLE | 1 | 506 | 506 | 107 | 107 | 107 | 1 | 0.6854 | 0.6854 | 0.6854 | 13.8 | 13.8 | 13.8 |
| 2026-06-09 08:27 | 507 | SAMPLE | 1 | 507 | 507 | 106.2 | 106.2 | 106.2 | 1 | 0.6802 | 0.6802 | 0.6802 | 13.88 | 13.88 | 13.88 |
| 2026-06-09 08:28 | 508 | SAMPLE | 1 | 508 | 508 | 106.5 | 106.5 | 106.5 | 1 | 0.6822 | 0.6822 | 0.6822 | 13.74 | 13.74 | 13.74 |
| 2026-06-09 08:29 | 509 | SAMPLE | 1 | 509 | 509 | 106.6 | 106.6 | 106.6 | 1 | 0.6828 | 0.6828 | 0.6828 | 13.6 | 13.6 | 13.6 |
| 2026-06-09 08:30 | 510 | SAMPLE | 1 | 510 | 510 | 105.7 | 105.7 | 105.7 | 1 | 0.677 | 0.677 | 0.677 | 13.6 | 13.6 | 13.6 |
| 2026-06-09 08:31 | 511 | SAMPLE | 1 | 511 | 511 | 105.7 | 105.7 | 105.7 | 1 | 0.677 | 0.677 | 0.677 | 13.53 | 13.53 | 13.53 |
| 2026-06-09 08:32 | 512 | SAMPLE | 1 | 512 | 512 | 106.8 | 106.8 | 106.8 | 1 | 0.6841 | 0.6841 | 0.6841 | 13.42 | 13.42 | 13.42 |
| 2026-06-09 08:33 | 513 | SAMPLE | 1 | 513 | 513 | 107.4 | 107.4 | 107.4 | 1 | 0.6879 | 0.6879 | 0.6879 | 13.3 | 13.3 | 13.3 |
| 2026-06-09 08:34 | 514 | SAMPLE | 1 | 514 | 514 | 109 | 109 | 109 | 1 | 0.6982 | 0.6982 | 0.6982 | 13.22 | 13.22 | 13.22 |
| 2026-06-09 08:35 | 515 | SAMPLE | 1 | 515 | 515 | 106.8 | 106.8 | 106.8 | 1 | 0.6841 | 0.6841 | 0.6841 | 13.1 | 13.1 | 13.1 |
| 2026-06-09 08:36 | 516 | SAMPLE | 1 | 516 | 516 | 105.5 | 105.5 | 105.5 | 1 | 0.6758 | 0.6758 | 0.6758 | 12.9 | 12.9 | 12.9 |
| 2026-06-09 08:37 | 517 | SAMPLE | 1 | 517 | 517 | 105.2 | 105.2 | 105.2 | 1 | 0.6738 | 0.6738 | 0.6738 | 12.89 | 12.89 | 12.89 |
| 2026-06-09 08:38 | 518 | SAMPLE | 1 | 518 | 518 | 104.8 | 104.8 | 104.8 | 1 | 0.6713 | 0.6713 | 0.6713 | 12.98 | 12.98 | 12.98 |
| 2026-06-09 08:39 | 519 | SAMPLE | 1 | 519 | 519 | 104.7 | 104.7 | 104.7 | 1 | 0.6706 | 0.6706 | 0.6706 | 12.94 | 12.94 | 12.94 |
| 2026-06-09 08:40 | 520 | SAMPLE | 1 | 520 | 520 | 104.2 | 104.2 | 104.2 | 1 | 0.6674 | 0.6674 | 0.6674 | 12.91 | 12.91 | 12.91 |
| 2026-06-09 08:41 | 521 | SAMPLE | 1 | 521 | 521 | 105 | 105 | 105 | 1 | 0.6726 | 0.6726 | 0.6726 | 12.9 | 12.9 | 12.9 |

… (413 more rows and more columns in the original file)

**Sheet: Enclosure**

| Permanent total enclosure (EPA Method 204) and make-up air limits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Openings from drawing B47-A-0117 Rev B, taped 2 June 2026. Flows at standard conditions, wet. |   |   |   |   |   |   |   |
| A. Natural draft openings |   |   |   |   |   |   |   |
| Opening | Width, ft | Height, ft | Area, ft² | Equivalent diameter, ft | Distance to spray point, ft | Distance ÷ diameter | At least 4? |
| N1 West roll-up door, gap at sill | 44 | 0.25 | 11 | 3.7424 | 27 | 7.2146 | yes |
| N2 Roof crane hook slot, east | 14 | 1.5 | 21 | 5.1709 | 25 | 4.8348 | yes |
| N3 Roof crane hook slot, west | 14 | 1.5 | 21 | 5.1709 | 25 | 4.8348 | yes |
| N4 North personnel opening, no door | 3 | 7 | 21 | 5.1709 | 28 | 5.4149 | yes |
| N5 South hose pass | 2 | 2 | 4 | 2.2568 | 20 | 8.8623 | yes |
| N6 East cable pass | 2 | 1.4 | 2.8 | 1.8881 | 33 | 17.4775 | yes |
| N7 South scaffold rail slot | 8 | 0.5 | 4 | 2.2568 | 20 | 8.8623 | yes |
| Total |   |   | 84.8 |   |   |   |   |
| Walls, floor and roof, 120 × 70 × 40 ft |   |   | 32000 |   |   |   |   |
| Opening area ÷ surface area (limit 5 %) |   |   | 0.0027 | meets |   |   |   |
| D1 and D2 are closed and interlocked; S1 and E1 are ducted. None is a natural draft opening. |   |   |   |   |   |   |   |
| B. Face velocity at the present settings |   |   |   |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Cure | Spray mean |   |   |
| Hall exhaust, scfm | 60786.9 | 61343 | 60502.1 | 45554 | 60877.3 |   |   |
| Make-up air, scfm | 46601.6 | 46994.6 | 46563.3 | 34796.4 | 46719.8 |   |   |
| Net inflow through openings, scfm | 14185.3 | 14348.4 | 13938.8 | 10757.6 | 14157.5 |   |   |
| Average face velocity, ft/min | 167.28 | 169.203 | 164.372 | 126.859 | 166.952 |   |   |
| Meets 200 ft/min? | NO | NO | NO | NO | NO |   |   |
| Hall pressure from PLC log, in. H2O (mean) | -0.0051 | -0.0051 | -0.0047 | -0.0029 | -0.005 |   |   |
| Meets −0.007 in. H2O? | NO | NO | NO | NO | NO |   |   |
| Make-up fan speed, Hz | 60 | 60 | 60 | 44.6 | 60 |   |   |
| Face velocity if the TL-1 pitot flow were used (not valid) | 233.926 | 236.456 | 230.71 | 176.793 | 233.697 |   |   |
| C. Highest make-up air at which the hall qualifies (exhaust unchanged, openings as they are) |   |   |   |   |   |   |   |
| Quantity | Run 1 | Run 2 | Run 3 | Cure | Governing spray run |   |   |
| Net inflow needed = 200 ft/min × opening area, scfm | 16960 | 16960 | 16960 | 16960 | 16960 |   |   |
| Highest make-up air, scfm | 43826.9 | 44383 | 43542.1 | 28594 | 43542.1 |   |   |
| Matching make-up fan speed, Hz (flow proportional to speed; rounded down) | 56.4 | 56.6 | 56.1 | 36.6 | 56.1 |   |   |
| Change from present make-up air, scfm | -2774.68 | -2611.59 | -3021.25 | -6202.39 | -3021.25 |   |   |
| D. Recommended settings (margin for flow measurement error) |   |   |   |   |   |   |   |
| Quantity | Spray | Cure |   |   |   |   |   |
| Recommended make-up fan speed, Hz (entered) | 54 | 35 |   |   |   |   |   |
| Make-up air at that speed, scfm | 42047.9 | 27306.6 |   |   |   |   |   |
| Hall exhaust (lowest run), scfm | 60502.1 | 45554 |   |   |   |   |   |
| Expected face velocity, ft/min | 217.62 | 215.182 |   |   |   |   |   |
| Assumed error of each flow (judgment) | 0.02 | 0.02 |   |   |   |   |   |
| Resulting error of face velocity, ft/min | 17.377 | 12.5263 |   |   |   |   |   |
| Face velocity less that error, ft/min | 200.244 | 202.656 |   |   |   |   |   |
| Expected hall pressure, in. H2O (scales with velocity squared) | -0.0084 | -0.0083 |   |   |   |   |   |
| E. How to allow more make-up air: close openings (exhaust unchanged; net inflow assumed not to change with opening area) |   |   |   |   |   |   |   |
| Openings closed | Area left, ft² | Spray: max make-up, scfm | Spray: max speed, Hz | Cure: max make-up, scfm | Cure: max speed, Hz | Spray face velocity, present settings | Cure face velocity, present settings |
| None | 84.8 | 43542.1 | 56.1 | 28594 | 36.6 | 164.372 | 126.859 |
| N4 (fit a closed, gasketed door) | 63.8 | 47742.1 | 61.5 | 32794 | 42 | 218.476 | 168.615 |
| N4 and N1 (door, and new sill seal) | 52.8 | 49942.1 | 64.3 | 34994 | 44.8 | 263.991 | 203.743 |
| N4, N1 and one roof slot (N2) | 31.8 | 54142.1 | 66 | 39194 | 50.2 | 438.325 | 338.29 |
| Fan speed is capped at the 66 Hz drive limit. Figures have no margin; confirm by traverse before use. |   |   |   |   |   |   |   |

**Sheet: Production**

| Daily production against Condition 9 (75 lb VOC per calendar day) |   |   |   |
|---|---|---|---|
| Emission = VOC introduced × (1 − combined efficiency). Flush and waste taken in the same proportion as on 9 June. |   |   |   |
| Quantity | Present settings (measured) | Hall as a total enclosure (capture 100 %) | Note |
| Combined capture and control efficiency | 0.8139 | 0.9303 | Second column applies only after the demonstration shows it |
| VOC introduced per block, lb | 268.682 | 268.682 | Block 214-B, 9 June |
| VOC emitted per block, lb | 50.0084 | 18.714 |   |
| VOC emitted for two blocks in a day, lb | 100.017 | 37.4279 |   |
| Limit, lb | 75 | 75 |   |
| Two blocks within the limit? | NO | YES |   |
| Mixed, thinned primer per block, gal | 115.5 | 115.5 | 22 kits sprayed; kit 17 not counted |
| VOC emitted per gallon mixed, lb/gal | 0.433 | 0.162 |   |
| Most mixed primer in a day, gal | 173.221 | 462.89 |   |
| The same in whole kits | 32 | 88 | 5.25 gal per kit |
| Gallons in those whole kits | 168 | 462 |   |
| Combined efficiency needed for two blocks a day | 0.8604 |   |   |
| The right-hand gallon figure is the Condition 9 arithmetic only. It is not a tested production rate. |   |   |   |

… (3 more sheets in the original file: Checks, FID\_data, PLC\_data)

## AMG-26-041\_Building\_47\_memorandum.docx

[Open the file](output/AMG-26-041_Building_47_memorandum.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Latoya Wang, Manager, Environmental Programs

**From:** Air Measurement Group, technician on duty

**Cc:** Gabriel Stewart; Susan Meyer

**Date:** 18 June 2026

**Subject:** Building 47 coating hall: results of the 9 June test and fan settings for the July demonstration (AMG-26-041)

**The demonstration should not go ahead at the present fan settings.** Building 47 meets permit Conditions 6, 7 and 9 but not Condition 8. The make-up fan supplies too much air, so the hall does not qualify as a permanent total enclosure, and on 9 June it captured only 87.5 percent of the VOC. Slowing the make-up fan to **54 Hz in spray and 35 Hz in cure**, with the exhaust fan unchanged, should correct this, and 14 July can be kept. The notice must be given to the District by **Tuesday, 23 June**.

#### 1. Standing against the permit at the present settings

| **Condition**                       | **Run 1** | **Run 2** | **Run 3** | **Result**  | **Limit**      | **Standing** |
|-------------------------------------|-----------|-----------|-----------|-------------|----------------|--------------|
| 6\. Oxidizer destruction            | 97.0 %    | 97.0 %    | 97.0 %    | **97.0 %**  | 95.0 % min.    | Met          |
| 7\. Control system (both stacks)    | 93.2 %    | 93.0 %    | 92.9 %    | **93.0 %**  | 90.0 % min.    | Met          |
| 8\. Combined capture and control    | —         | —         | —         | **81.4 %**  | 85.0 % min.    | **Not met**  |
| 9\. VOC emitted, 9 June (one block) | —         | —         | —         | **50.0 lb** | 75 lb/day max. | Met          |

**Condition 8.** EPA Method 204 requires an average inward air velocity of at least 200 ft/min through the hall’s open areas (84.8 ft²). We found 167 ft/min in spray and 127 ft/min in cure. The hall pressure log agrees: −0.005 and −0.003 in. H2O, where −0.007 is needed. The hall meets the other Method 204 criteria for size and position of openings. Capture therefore cannot be taken as 100 percent and was calculated over the full cycle, 07:45 to release at about 15:35: 235.0 lb captured of 268.7 lb introduced, or 87.5 percent. Multiplied by 93.0 percent control, this is 81.4 percent. Of the 50.0 lb emitted, 33.6 lb was never captured and 16.4 lb left by the two stacks.

This shortfall applies to present production as well as to the demonstration. I suggest the make-up fan be slowed before the next coating. Whether the result has to be reported is for you to decide.

#### 2. Highest make-up air flow

Mr. Oliver’s request cannot be met with the hall as it is. Make-up air has to come down, not up.

| **Exhaust fan unchanged**                | **Spray (exhaust 60 Hz)**  | **Cure (exhaust 45 Hz)**   |
|------------------------------------------|----------------------------|----------------------------|
| Hall exhaust flow                        | 60,900 scfm                | 45,600 scfm                |
| Make-up air now                          | 46,700 scfm at 60 Hz       | 34,800 scfm at 44.6 Hz     |
| **Highest that qualifies (no margin)**   | **43,500 scfm at 56.1 Hz** | **28,600 scfm at 36.6 Hz** |
| **Recommended setting**                  | **54 Hz** (42,000 scfm)    | **35 Hz** (27,300 scfm)    |
| Expected inward velocity at that setting | 218 ft/min                 | 215 ft/min                 |

The margin covers an error of about 2 percent in each measured flow, which is my judgment. The recommended settings are calculated from fan speed and have not been run. Flow should be measured at the clean-air stack (TL-2), oxidizer inlet (TL-3) and make-up duct (TL-5), and the openings smoke-tested, in both modes at 54 and 35 Hz: before the notice goes if possible, and in any case before 14 July. With full capture the rotor will also receive up to 14 percent more VOC than it did on 9 June, a load at which its efficiency has not been measured.

To give the painters more air, close openings. A gasketed door at the north personnel opening (N4) and a new sill seal on the west roll-up door (N1) would raise the limits to about 64 Hz in spray and 44.8 Hz in cure, without margin. Covering one roof slot as well would raise cure to about 50 Hz. These are estimates and would need a new traverse. Until the openings are closed, the hall may feel draftier at the lower make-up flow, because more outdoor air enters through them. Raising the make-up air temperature would help and does not affect the enclosure.

#### 3. Two blocks a day from August

**Not at the present settings.** Two blocks like 214-B would emit 100 lb in a day against the limit of 75 lb. The most mixed, thinned primer that may be sprayed in a day is **173 gallons, which is 32 whole kits (168 gallons)**. Block 214-B took 22 kits (115.5 gallons). This assumes flush solvent and drum waste in the same proportion as on 9 June.

If the July demonstration shows the hall to be a total enclosure and control stays at 93.0 percent, two blocks would emit about 37 lb and the schedule would fit. Condition 9 uses the most recent demonstrated efficiency, so the two-block schedule should wait for that result.

#### 4. For the District notice

Condition 12 requires the notice at least 21 days before the demonstration and requires it to state the operating conditions. The demonstration is due by 17 July, so there is little room to move the date. Operating conditions to state:

- Exhaust fan 60 Hz in spray and 45 Hz in cure; make-up fan **54 Hz in spray and 35 Hz in cure**.

- Oxidizer chamber at or above 1,500 °F (1,549 to 1,577 °F on 9 June); rotor about 3 rev/h; desorption air about 390 °F; desorption fan at its fixed speed.

- Bypass damper BP-1 and doors D1 and D2 closed; three spray stations applying tank primer; three runs of at least 60 minutes.

The efficiencies in this memorandum come from an internal engineering test. Under the test plan they are not submitted to the District.

#### 5. Basis of the results and judgments made

- **Hall exhaust flow is the sum of TL-2 and TL-3.** All hall exhaust leaves by these two ducts. The direct traverse in the exhaust duct (TL-1) is not valid. The flow there swirls: the average rotation angle is 23 degrees, and the EPA Method 1 limit is 20. The field sheet averaged positive and negative angles together, got 0.9 and passed it. TL-1 reads 9 percent high and would wrongly show the hall as an enclosure in spray and Condition 8 as met. **The contractor should not rely on a standard traverse at TL-1.**

- **Run 3 at the clean-air stack (TL-2) uses the post-run calibration.** That analyzer drifted 3.8 percent of span (limit 3). With the readings as recorded, Run 3 control is 93.2 percent instead of 92.9 and combined efficiency is 81.5 percent. No conclusion changes.

- **VOC is the mass of the compounds themselves**, without acetone (exempt) or methane. FID readings were divided among compounds using the bag samples. Mean VOC rates over the three runs were 48.3 lb/h in the hall exhaust, 2.0 at the clean-air stack, 45.6 into the oxidizer and 1.4 at the oxidizer stack. The rotor removed 95.8 percent.

- **VOC introduced** is 22 kits plus flush solvent, less the VOC in waste drum W-118. Kit 17 gelled, was not sprayed and left sealed, so it is not counted.

- **Calibration minutes** in the TL-1 record were filled by straight lines. The extreme alternatives give 80.2 to 82.5 percent combined, still below 85.0.

Calculations: AMG-26-041_Building_47_calculations.xlsx.
