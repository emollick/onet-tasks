# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T97\_Booth2\_spray\_recipes.xlsx

[Open the file](output/T97_Booth2_spray_recipes.xlsx) · Excel workbook, 91 KB

**Sheet: S1 mid**

| S1 MIDCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S1 |   |   |   |   |   |   |   |   |
| Coat | midcoat |   |   |   |   |   |   |   |   |
| Product | EP-480 |   |   |   |   |   |   |   |   |
| Tip | 721 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 180 |   |   |   |   |   |   |   |   |
| Stroke count | 68 | Exact need 67.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.3 | Exact 360/68 = 5.2941, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 180 | PR-207 s2 |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S1-01 | 1000 | 3900 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 4.0986 |
| S1-02 | 3900 | 6800 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 4.0845 |
| S1-03 | 6800 | 9700 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 4.0845 |
| S1-04 | 9700 | 12550 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 4.0141 |
| S1-05 | 12550 | 15400 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 4.0141 |
| S1-06 | 15400 | 18200 | 1200 | 1200 | 0.71 | 4300 | 0.71 | 132.002 | 3.9577 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 933 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 18175 | Fan closed at X 18210 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 18267 | Fan full at X 18210 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1025 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| Odd (outward): stroke nos. | 33 | 35 | 37 |   |   |   |   |   |   |
| Even (return): stroke nos. | 32 | 34 | 36 | 38 |   |   |   |   |   |
|   | Extra OFF, rail X | Extra ON, rail X |   |   |   |   |   |   |   |
| Odd: OFF then ON | 1615 | 4493 | Closed at X 1650, full again at X 4550 |   |   |   |   |   |   |
| Even: OFF then ON | 4585 | 1707 | Closed at X 4550, full again at X 1650 |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 34.2213 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 27.0108 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 51.5534 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 680 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 18520 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 175.1 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 67 indexes. Rounded down, the last lap would open to 5.57° and 47.7% overlap. Rounded up, every lap is at least 50.3%. |   |   |   |   |   |   |   |   |   |

**Sheet: S1 top**

| S1 TOPCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S1 |   |   |   |   |   |   |   |   |
| Coat | topcoat |   |   |   |   |   |   |   |   |
| Product | PU-260 |   |   |   |   |   |   |   |   |
| Tip | 719 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 140 |   |   |   |   |   |   |   |   |
| Stroke count | 68 | Exact need 67.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.3 | Exact 360/68 = 5.2941, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 182.65 | Half an index after the midcoat |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S1-01 | 1000 | 3900 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.7308 |
| S1-02 | 3900 | 6800 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.7179 |
| S1-03 | 6800 | 9700 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.7179 |
| S1-04 | 9700 | 12550 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.6538 |
| S1-05 | 12550 | 15400 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.6538 |
| S1-06 | 15400 | 18200 | 1200 | 1200 | 0.78 | 4300 | 0.7773 | 65.7719 | 3.6026 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 927 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 18171 | Fan closed at X 18210 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 18273 | Fan full at X 18210 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1029 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| Odd (outward): stroke nos. | 31 | 33 | 35 | 37 |   |   |   |   |   |
| Even (return): stroke nos. | 32 | 34 | 36 | 38 |   |   |   |   |   |
|   | Extra OFF, rail X | Extra ON, rail X |   |   |   |   |   |   |   |
| Odd: OFF then ON | 1611 | 4487 | Closed at X 1650, full again at X 4550 |   |   |   |   |   |   |
| Even: OFF then ON | 4589 | 1713 | Closed at X 4550, full again at X 1650 |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 31.7545 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 24.5248 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 37.2596 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 622 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 18578 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 177.75 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 67 indexes. Rounded down, the last lap would open to 5.57° and 47.7% overlap. Rounded up, every lap is at least 50.3%. |   |   |   |   |   |   |   |   |   |

**Sheet: S2 mid**

| S2 MIDCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S2 |   |   |   |   |   |   |   |   |
| Coat | midcoat |   |   |   |   |   |   |   |   |
| Product | EP-480 |   |   |   |   |   |   |   |   |
| Tip | 721 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 180 |   |   |   |   |   |   |   |   |
| Stroke count | 68 | Exact need 67.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.3 | Exact 360/68 = 5.2941, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 180 | PR-207 s2 |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S2-01 | 1000 | 3950 | 1200 | 1219 | 0.71 | 4281 | 0.7132 | 132.588 | 4.169 |
| S2-02 | 3950 | 6900 | 1219 | 1237.5 | 0.72 | 4243.5 | 0.7195 | 131.901 | 4.0972 |
| S2-03 | 6900 | 9850 | 1237.5 | 1256.5 | 0.73 | 4206 | 0.7259 | 131.254 | 4.0411 |
| S2-04 | 9850 | 12800 | 1256.5 | 1275.5 | 0.73 | 4168 | 0.7325 | 132.451 | 4.0411 |
| S2-05 | 12800 | 15750 | 1275.5 | 1294 | 0.74 | 4130.5 | 0.7391 | 131.847 | 3.9865 |
| S2-06 | 15750 | 18700 | 1294 | 1313 | 0.75 | 4093 | 0.7459 | 131.281 | 3.9333 |
| S2-07 | 18700 | 21600 | 1313 | 1331.5 | 0.75 | 4055.5 | 0.7528 | 132.495 | 3.8667 |
| S2-08 | 21600 | 24500 | 1331.5 | 1350 | 0.76 | 4018.5 | 0.7597 | 131.956 | 3.8289 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 933 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 24472 | Fan closed at X 24510 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 24571 | Fan full at X 24510 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1025 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 42.9597 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 36.2257 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 67.2648 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 680 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 24860 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 175.1 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 67 indexes. Rounded down, the last lap would open to 5.57° and 47.7% overlap. Rounded up, every lap is at least 50.3%. |   |   |   |   |   |   |   |   |   |

**Sheet: S2 top**

| S2 TOPCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S2 |   |   |   |   |   |   |   |   |
| Coat | topcoat |   |   |   |   |   |   |   |   |
| Product | PU-260 |   |   |   |   |   |   |   |   |
| Tip | 719 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 140 |   |   |   |   |   |   |   |   |
| Stroke count | 68 | Exact need 67.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.3 | Exact 360/68 = 5.2941, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 182.65 | Half an index after the midcoat |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S2-01 | 1000 | 3950 | 1200 | 1219 | 0.78 | 4281 | 0.7808 | 66.0638 | 3.7949 |
| S2-02 | 3950 | 6900 | 1219 | 1237.5 | 0.79 | 4243.5 | 0.7877 | 65.804 | 3.7342 |
| S2-03 | 6900 | 9850 | 1237.5 | 1256.5 | 0.79 | 4206 | 0.7947 | 66.3907 | 3.7342 |
| S2-04 | 9850 | 12800 | 1256.5 | 1275.5 | 0.8 | 4168 | 0.8019 | 66.1585 | 3.6875 |
| S2-05 | 12800 | 15750 | 1275.5 | 1294 | 0.81 | 4130.5 | 0.8092 | 65.935 | 3.642 |
| S2-06 | 15750 | 18700 | 1294 | 1313 | 0.82 | 4093 | 0.8166 | 65.7276 | 3.5976 |
| S2-07 | 18700 | 21600 | 1313 | 1331.5 | 0.82 | 4055.5 | 0.8242 | 66.3354 | 3.5366 |
| S2-08 | 21600 | 24500 | 1331.5 | 1350 | 0.83 | 4018.5 | 0.8318 | 66.1396 | 3.506 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 927 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 24469 | Fan closed at X 24510 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 24577 | Fan full at X 24510 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1029 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 39.8646 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 33.1306 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 48.4041 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 622 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 24922 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 177.75 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 67 indexes. Rounded down, the last lap would open to 5.57° and 47.7% overlap. Rounded up, every lap is at least 50.3%. |   |   |   |   |   |   |   |   |   |

**Sheet: S3 mid**

| S3 MIDCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S3 |   |   |   |   |   |   |   |   |
| Coat | midcoat |   |   |   |   |   |   |   |   |
| Product | EP-480 |   |   |   |   |   |   |   |   |
| Tip | 721 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 180 |   |   |   |   |   |   |   |   |
| Stroke count | 64 | Exact need 62.8, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.63 | Exact 360/64 = 5.6250, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 180 | PR-207 s2 |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S3-01 | 1000 | 3960 | 1350 | 1372.5 | 0.72 | 3977.5 | 0.7224 | 132.445 | 4.125 |
| S3-02 | 3960 | 6920 | 1372.5 | 1394.5 | 0.73 | 3933 | 0.7306 | 132.108 | 4.0548 |
| S3-03 | 6920 | 9880 | 1394.5 | 1417 | 0.74 | 3888.5 | 0.739 | 131.815 | 4 |
| S3-04 | 9880 | 12840 | 1417 | 1439 | 0.75 | 3844 | 0.7475 | 131.563 | 3.9467 |
| S3-05 | 12840 | 15800 | 1439 | 1461.5 | 0.76 | 3799.5 | 0.7563 | 131.352 | 3.8947 |
| S3-06 | 15800 | 18760 | 1461.5 | 1483.5 | 0.77 | 3755 | 0.7652 | 131.183 | 3.8442 |
| S3-07 | 18760 | 21720 | 1483.5 | 1506 | 0.77 | 3710.5 | 0.7744 | 132.756 | 3.8442 |
| S3-08 | 21720 | 24680 | 1506 | 1528 | 0.78 | 3666 | 0.7838 | 132.645 | 3.7949 |
| S3-09 | 24680 | 27600 | 1528 | 1550 | 0.79 | 3622 | 0.7933 | 132.557 | 3.7089 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 932 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 27571 | Fan closed at X 27610 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 27674 | Fan full at X 27610 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1026 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 43.8928 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 37.5608 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 69.5411 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 672 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 27987 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 174.69 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 63 indexes. Rounded down, the last lap would open to 5.94° and 48.2% overlap. Rounded up, every lap is at least 50.9%. |   |   |   |   |   |   |   |   |   |

**Sheet: S3 top**

| S3 TOPCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S3 |   |   |   |   |   |   |   |   |
| Coat | topcoat |   |   |   |   |   |   |   |   |
| Product | PU-260 |   |   |   |   |   |   |   |   |
| Tip | 719 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 140 |   |   |   |   |   |   |   |   |
| Stroke count | 64 | Exact need 62.8, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 5.63 | Exact 360/64 = 5.6250, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 182.82 | Half an index after the midcoat |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S3-01 | 1000 | 3960 | 1350 | 1372.5 | 0.79 | 3977.5 | 0.7909 | 66.075 | 3.7595 |
| S3-02 | 3960 | 6920 | 1372.5 | 1394.5 | 0.8 | 3933 | 0.7998 | 65.9873 | 3.7 |
| S3-03 | 6920 | 9880 | 1394.5 | 1417 | 0.81 | 3888.5 | 0.809 | 65.9185 | 3.6543 |
| S3-04 | 9880 | 12840 | 1417 | 1439 | 0.82 | 3844 | 0.8184 | 65.8684 | 3.6098 |
| S3-05 | 12840 | 15800 | 1439 | 1461.5 | 0.83 | 3799.5 | 0.828 | 65.837 | 3.5663 |
| S3-06 | 15800 | 18760 | 1461.5 | 1483.5 | 0.84 | 3755 | 0.8378 | 65.8242 | 3.5238 |
| S3-07 | 18760 | 21720 | 1483.5 | 1506 | 0.85 | 3710.5 | 0.8478 | 65.8299 | 3.4824 |
| S3-08 | 21720 | 24680 | 1506 | 1528 | 0.86 | 3666 | 0.8581 | 65.8542 | 3.4419 |
| S3-09 | 24680 | 27600 | 1528 | 1550 | 0.87 | 3622 | 0.8685 | 65.8881 | 3.3678 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 926 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 27567 | Fan closed at X 27610 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 27680 | Fan full at X 27610 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1029 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 40.5781 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 34.2461 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 49.8486 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 613 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 28059 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 177.51 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 63 indexes. Rounded down, the last lap would open to 5.94° and 48.2% overlap. Rounded up, every lap is at least 50.9%. |   |   |   |   |   |   |   |   |   |

**Sheet: S4 mid**

| S4 MIDCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S4 |   |   |   |   |   |   |   |   |
| Coat | midcoat |   |   |   |   |   |   |   |   |
| Product | EP-480 |   |   |   |   |   |   |   |   |
| Tip | 721 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 180 |   |   |   |   |   |   |   |   |
| Stroke count | 58 | Exact need 56.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 6.21 | Exact 360/58 = 6.2069, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 180 | PR-207 s2 |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S4-01 | 1000 | 3950 | 1550 | 1585 | 0.73 | 3565 | 0.7305 | 132.082 | 4.0548 |
| S4-02 | 3950 | 6900 | 1585 | 1620 | 0.75 | 3495 | 0.7451 | 131.134 | 3.9333 |
| S4-03 | 6900 | 9850 | 1620 | 1655.5 | 0.76 | 3424.5 | 0.7604 | 132.073 | 3.8816 |
| S4-04 | 9850 | 12800 | 1655.5 | 1690.5 | 0.78 | 3354 | 0.7764 | 131.392 | 3.7821 |
| S4-05 | 12800 | 15750 | 1690.5 | 1725.5 | 0.79 | 3284 | 0.793 | 132.494 | 3.7342 |
| S4-06 | 15750 | 18700 | 1725.5 | 1760.5 | 0.81 | 3214 | 0.8102 | 132.037 | 3.642 |
| S4-07 | 18700 | 21650 | 1760.5 | 1796 | 0.83 | 3143.5 | 0.8284 | 131.745 | 3.5542 |
| S4-08 | 21650 | 24600 | 1796 | 1831 | 0.85 | 3073 | 0.8474 | 131.596 | 3.4706 |
| S4-09 | 24600 | 27550 | 1831 | 1866 | 0.87 | 3003 | 0.8672 | 131.568 | 3.3908 |
| S4-10 | 27550 | 30400 | 1866 | 1900 | 0.89 | 2934 | 0.8875 | 131.636 | 3.2135 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 931 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 30366 | Fan closed at X 30410 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 30482 | Fan full at X 30410 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1026 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 41.1641 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 35.4351 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 65.9169 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 664 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 30879 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 173.97 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 57 indexes. Rounded down, the last lap would open to 6.60° and 48.2% overlap. Rounded up, every lap is at least 51.2%. |   |   |   |   |   |   |   |   |   |

**Sheet: S4 top**

| S4 TOPCOAT |   |   |   | Booth checks | ALL PASS |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T97 exterior, Booth 2 robot. Recipe per PR-207 rev 1 section 6. Rail X and R in mm. |   |   |   |   |   |   |   |   |   |
| Yellow = key in at the panel. | Grey columns on the right are working, not keyed. |   |   |   |   |   |   |   |   |
| 1  Header |   |   |   |   |   |   |   |   |   |
| Section | S4 |   |   |   |   |   |   |   |   |
| Coat | topcoat |   |   |   |   |   |   |   |   |
| Product | PU-260 |   |   |   |   |   |   |   |   |
| Tip | 719 |   |   |   |   |   |   |   |   |
| Pressure (bar) | 140 |   |   |   |   |   |   |   |   |
| Stroke count | 58 | Exact need 56.5, rounded up to even |   |   |   |   |   |   |   |
| Index angle (°) | 6.21 | Exact 360/58 = 6.2069, rounded UP, see note |   |   |   |   |   |   |   |
| Clock angle of stroke 1 (°) | 183.11 | Half an index after the midcoat |   |   |   |   |   |   |   |
| 2  Speed zones, one per can |   |   |   |   |   |   |   |   |   |
| Can | Rail X start | Rail X end | R start | R end | Speed (m/s) | OD mean (mm) | Exact speed (m/s) | Avg DFT at keyed speed (µm) | Seconds per stroke |
| S4-01 | 1000 | 3950 | 1550 | 1585 | 0.8 | 3565 | 0.7997 | 65.974 | 3.7 |
| S4-02 | 3950 | 6900 | 1585 | 1620 | 0.82 | 3495 | 0.8157 | 65.6541 | 3.5976 |
| S4-03 | 6900 | 9850 | 1620 | 1655.5 | 0.83 | 3424.5 | 0.8325 | 66.1984 | 3.5542 |
| S4-04 | 9850 | 12800 | 1655.5 | 1690.5 | 0.85 | 3354 | 0.85 | 65.9995 | 3.4706 |
| S4-05 | 12800 | 15750 | 1690.5 | 1725.5 | 0.87 | 3284 | 0.8681 | 65.8567 | 3.3908 |
| S4-06 | 15750 | 18700 | 1725.5 | 1760.5 | 0.89 | 3214 | 0.887 | 65.7789 | 3.3146 |
| S4-07 | 18700 | 21650 | 1760.5 | 1796 | 0.91 | 3143.5 | 0.9069 | 65.776 | 3.2418 |
| S4-08 | 21650 | 24600 | 1796 | 1831 | 0.93 | 3073 | 0.9277 | 65.8381 | 3.172 |
| S4-09 | 24600 | 27550 | 1831 | 1866 | 0.95 | 3003 | 0.9493 | 65.9544 | 3.1053 |
| S4-10 | 27550 | 30400 | 1866 | 1900 | 0.97 | 2934 | 0.9717 | 66.1136 | 2.9485 |
| Signals at both ends fall outside the can edges, where the fan runs onto the tape. Hold the first zone back to the run-up start and the last zone out to the turn, same speed and R slope. |   |   |   |   |   |   |   |   |   |
| 3  Trigger, outward strokes (odd) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 926 | Fan full at X 990, 50 mm before the coating edge |   |   |   |   |   |   |   |
| Signal OFF, rail X | 30362 | Fan closed at X 30410 |   |   |   |   |   |   |   |
| 4  Trigger, return strokes (even) |   |   |   |   |   |   |   |   |   |
| Signal ON, rail X | 30488 | Fan full at X 30410 |   |   |   |   |   |   |   |
| Signal OFF, rail X | 1030 | Fan closed at X 990 |   |   |   |   |   |   |   |
| 5  Broken strokes |   |   |   |   |   |   |   |   |   |
| None on this section |   |   |   |   |   |   |   |   |   |
| For reference, not keyed |   |   |   |   |   |   |   |   |   |
| Spray time, first on to last off (min) | 38.1078 |   |   |   |   |   |   |   |   |
| Gun-on time (min) | 32.3788 |   |   |   |   |   |   |   |   |
| Paint, fill and flush in (L) | 47.4305 |   |   |   |   |   |   |   |   |
| Run-up start, home end, rail X | 606 |   |   |   |   |   |   |   |   |
| Run-up start, far end, rail X | 30959 |   |   |   |   |   |   |   |   |
| Last stroke clock angle (°) | 177.08 |   |   |   |   |   |   |   |   |
| Index note: the readout is 0.01°, and the error adds up over 57 indexes. Rounded down, the last lap would open to 6.60° and 48.2% overlap. Rounded up, every lap is at least 51.2%. |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks against the booth limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked back from the values on the recipe tabs as keyed. A red cell is outside its limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Rule | Unit | Midcoat limit | S1 mid | S2 mid | S3 mid | S4 mid | Topcoat limit | S1 top | S2 top | S3 top | S4 top | Result |
| Trial runs at this setting with a pattern not OK | ≤ | runs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| Slowest can | ≥ | m/s | 0.5 | 0.71 | 0.71 | 0.72 | 0.73 | 0.5 | 0.78 | 0.78 | 0.79 | 0.8 | PASS |
| Fastest can | ≤ | m/s | 1 | 0.71 | 0.76 | 0.79 | 0.89 | 1 | 0.78 | 0.83 | 0.87 | 0.97 | PASS |
| Speeds off the 10 mm/s step | ≤ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | PASS |
| Reach R, shortest | ≥ | mm | 1000 | 1200 | 1200 | 1350 | 1550 | 1000 | 1200 | 1200 | 1350 | 1550 | PASS |
| Reach R, longest | ≤ | mm | 2150 | 1200 | 1350 | 1550 | 1900 | 2150 | 1200 | 1350 | 1550 | 1900 | PASS |
| Standoff error from 350 mm, all zones | ≤ | mm | 0.5 | 0 | 0 | 0 | 0 | 0.5 | 0 | 0 | 0 | 0 | PASS |
| Clearance, gun to nearest part (S1: door frame corner) | ≥ | mm | 150 | 171.202 | 350 | 350 | 350 | 150 | 171.202 | 350 | 350 | 350 | PASS |
| Lowest rail X, run-up and braking in | ≥ | mm | 0 | 680 | 680 | 672 | 664 | 0 | 622 | 622 | 613 | 606 | PASS |
| Highest rail X, run-up and braking in | ≤ | mm | 31500 | 18520 | 24860 | 27987 | 30879 | 31500 | 18578 | 24922 | 28059 | 30959 | PASS |
| Stroke count | even |   | – | 68 | 68 | 64 | 58 | – | 68 | 68 | 64 | 58 | PASS |
| Overlap at flange A, normal laps | ≥ |   | 0.5 | 0.5028 | 0.5028 | 0.5087 | 0.5123 | 0.5 | 0.5028 | 0.5028 | 0.5087 | 0.5123 | PASS |
| Overlap at flange A, closing lap | ≥ |   | 0.5 | 0.5403 | 0.5403 | 0.5366 | 0.5264 | 0.5 | 0.5403 | 0.5403 | 0.5366 | 0.5264 | PASS |
| Highest overlap at flange B | ≤ |   | 0.65 | 0.5403 | 0.5724 | 0.583 | 0.6185 | 0.65 | 0.5403 | 0.5724 | 0.583 | 0.6185 | PASS |
| Fan run past the flange coating edges, least | ≥ | mm | 50 | 50.2 | 50 | 50 | 50.5 | 50 | 50 | 50 | 50.4 | 50 | PASS |
| Fan run into the hand zone, least | ≥ | mm | 50 | 50.2 | – | – | – | 50 | 50 | – | – | – | PASS |
| Spray time against open time, shell 20 °C | ≤ | min | 75 | 34.2213 | 42.9597 | 43.8928 | 41.1641 | 45 | 31.7545 | 39.8646 | 40.5781 | 38.1078 | PASS |
| Spray time against open time, shell 22 °C | ≤ | min | 67 | 34.2213 | 42.9597 | 43.8928 | 41.1641 | 41 | 31.7545 | 39.8646 | 40.5781 | 38.1078 | PASS |
| Warmest shell that still closes wet (30 = 30 or more) | ≥ | °C | 22 | 30 | 29.0134 | 28.7024 | 29.612 | 22 | 26.6227 | 22.5677 | 22.211 | 23.4461 | PASS |
| Longest average turnaround that still closes wet at 22 °C | ≥ | s | 6 | 35.354 | 27.5286 | 28.0069 | 33.1957 | 6 | 14.2795 | 7.0168 | 6.4019 | 9.0444 | PASS |
| Average DFT, thinnest can | ≥ | µm | 120 | 132.002 | 131.254 | 131.183 | 131.134 | 60 | 65.7719 | 65.7276 | 65.8242 | 65.6541 | PASS |
| Estimated lowest single reading, see note | ≥ | µm | 96 | 131.117 | 122.491 | 117.839 | 104.599 | 48 | 65.3311 | 61.3955 | 58.5727 | 52.5343 | PASS |
| Estimated highest single reading, see note | ≤ | µm | 240 | 196.675 | 196.675 | 193.944 | 191.287 | 120 | 97.9966 | 97.9966 | 96.7562 | 95.5467 | PASS |
| Wet film, thickest can | ≤ | µm | 300 | 165.002 | 165.734 | 165.945 | 165.617 | 150 | 109.62 | 110.651 | 110.125 | 110.331 | PASS |
| Topcoat start off the half index | ≤ | deg | – | – | – | – | – | 0.01 | 0 | 0 | 0.005 | 0.005 | PASS |
| This recipe |   |   |   | PASS | PASS | PASS | PASS |   | PASS | PASS | PASS | PASS | ALL PASS |
| Not a booth limit: S1 blend band for the stripe crew |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Strip beside the hand zone that gets one pass only |   | Unit |   | S1 mid |   |   |   |   | S1 top |   |   |   |   |
| Width on the lower clock side (before 360°) |   | mm |   | 39.1359 |   |   |   |   | 138.576 |   |   |   |   |
| Width on the higher clock side (after 0°) |   | mm |   | 54.1457 |   |   |   |   | 153.586 |   |   |   |   |
| Estimated DFT in the strip before blending |   | µm |   | 65.5585 |   |   |   |   | 32.6655 |   |   |   |   |
| Single readings are estimated for a flat fan of the trial width: thinnest where two fans overlap, thickest where three do. Real fans feather at the edges, so confirm on the first S1. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Door frame clearance: frame top 120 mm above the crest, outer half width 520 mm scaled from drawing sheet 2 (not dimensioned), so the corner sits at radius 2329 mm and passes the gun tip at 2500 mm. At the door centerline the clearance is 230 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PR-207 breaks a stroke only if its centerline is in the hand zone. The broken neighbours leave a strip outside the zone, rail X 1650 to 4550, with one pass. It is below the lowest allowed reading until the stripe crew blends it. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Paint and time**

| Paint, time and dollars |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| T97 exterior shell, robot against manual spray. Mixed litres, hose fill and flush in. Door hand zone is the stripe crew, out of both sides. |   |   |   |   |   |   |   |   |
| 1  Robot, per section and coat |   |   |   |   |   |   |   |   |
| Section | Coat | Coated area (m²) | Strokes | Gun-on time (min) | Spray time, first on to last off (min) | Sprayed (L) | Fill and flush (L) | Total (L) |
| S1 | midcoat | 226.772 | 68 | 27.0108 | 34.2213 | 46.0534 | 5.5 | 51.5534 |
| S2 | midcoat | 305.339 | 68 | 36.2257 | 42.9597 | 61.7648 | 5.5 | 67.2648 |
| S3 | midcoat | 316.582 | 64 | 37.5608 | 43.8928 | 64.0411 | 5.5 | 69.5411 |
| S4 | midcoat | 299.369 | 58 | 35.4351 | 41.1641 | 60.4169 | 5.5 | 65.9169 |
| Tower | midcoat | 1148.06 | 258 | 136.232 | 162.238 | 232.276 | 22 | 254.276 |
| S1 | topcoat | 226.772 | 68 | 24.5248 | 31.7545 | 31.7596 | 5.5 | 37.2596 |
| S2 | topcoat | 305.339 | 68 | 33.1306 | 39.8646 | 42.9041 | 5.5 | 48.4041 |
| S3 | topcoat | 316.582 | 64 | 34.2461 | 40.5781 | 44.3486 | 5.5 | 49.8486 |
| S4 | topcoat | 299.369 | 58 | 32.3788 | 38.1078 | 41.9305 | 5.5 | 47.4305 |
| Tower | topcoat | 1148.06 | 258 | 124.28 | 150.305 | 160.943 | 22 | 182.943 |
| Tower | both coats | – | 516 | 260.513 | 312.543 | 393.219 | 44 | 437.219 |
| 2  Tower total against hand spray |   |   |   |   |   |   |   |   |
|   |   | Midcoat EP-480 | Topcoat PU-260 | Both coats |   |   |   |   |
| T80 log, litres used |   | 2933 | 2004 | 4937 |   | T80 towers in log |   | 10 |
| Hand rate, L per m² |   | 0.311 | 0.2125 | – |   |   |   |   |
| T97 by hand, L per tower |   | 357.08 | 243.978 | 601.059 |   |   |   |   |
| T97 by robot, L per tower |   | 254.276 | 182.943 | 437.219 |   |   |   |   |
| Saved, L per tower |   | 102.804 | 61.0356 | 163.84 |   |   |   |   |
| Saved, share of hand use |   | 0.2879 | 0.2502 | 0.2726 |   |   |   |   |
| Price, USD per mixed litre |   | 13.8 | 21.4 | – |   |   |   |   |
| Hand paint cost per tower |   | 4927.71 | 5221.14 | 10148.8 |   |   |   |   |
| Robot paint cost per tower |   | 3509.01 | 3914.98 | 7423.99 |   |   |   |   |
| Saved per tower, paint only |   | 1418.69 | 1306.16 | 2724.86 |   |   |   |   |
| Saved per year, 46 towers |   | 65260 | 60083.4 | 125343 |   |   |   |   |
| Hand spray time, log start to stop, h per tower |   | 9.7742 | 7.9358 | 17.7099 |   |   |   |   |
| Robot spray time, h per tower |   | 2.704 | 2.5051 | 5.209 |   |   |   |   |
| 3  Where the saving comes from (estimate) |   |   |   |   |   |   |   |   |
|   |   | Midcoat EP-480 | Topcoat PU-260 | Both coats |   |   |   |   |
| Hand average DFT, T80 log, re-sprays out (µm) |   | 165.725 | 83.35 | – |   |   |   |   |
| Robot target average DFT (µm) |   | 132 | 66 | – |   |   |   |   |
| From holding film at target, L per tower |   | 68.1888 | 46.2067 | 114.395 |   |   |   |   |
| From less overspray and no re-sprays, L per tower |   | 34.6152 | 14.8289 | 49.4441 |   |   |   |   |
| Hand use is the whole log (10 T80 towers, 83 lines, 3 of them re-sprays) divided by T80 sprayed area, times T97 sprayed area. Both areas leave out the hand zone and the taped bands. |   |   |   |   |   |   |   |   |
| Dollars are paint only at the 2026 contract prices. Labor, thinner and stripe crew paint are out. The year assumes all 46 towers are robot sprayed with no re-sprays. |   |   |   |   |   |   |   |   |
| Robot litres count paint from full fan to fan closed. The 80 ms the gun takes to open would add at most 0.2 L per recipe. |   |   |   |   |   |   |   |   |
| Section 3 assumes the hand crews also use 5.5 L fill and flush per coat per section, which the log does not split out. |   |   |   |   |   |   |   |   |

**Sheet: Tip choice**

| Tip and pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trial results averaged per setting, then run through all four sections. Lowest litres among the allowed settings wins; booth time would only break a tie. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Midcoat, EP-480 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Tip | Bar | Standoff (mm) | Runs | Fan (mm) | Flow (L/min) | Transfer eff. (%) | Pattern | Strokes S1 | Strokes S2 | Strokes S3 | Strokes S4 | Slowest can (m/s) | Fastest can (m/s) | Min S1 |
| EP-480 | 521 | 180 | 350 | 2 | 285 | 1.695 | 82.35 | OK | 96 | 96 | 90 | 80 | 1 | 1.22 | 37.0461 |
| EP-480 | 521 | 200 | 350 | 2 | 290 | 1.8 | 79.35 | OK | 94 | 94 | 88 | 78 | 1 | 1.22 | 36.22 |
| EP-480 | 521 | 220 | 350 | 2 | 295 | 1.88 | 76.35 | OK | 92 | 92 | 86 | 78 | 0.99 | 1.23 | 35.8864 |
| EP-480 | 621 | 180 | 350 | 2 | 345 | 1.7 | 81.8 | Tails | 80 | 80 | 74 | 66 | 0.83 | 1.01 | 35.5415 |
| EP-480 | 621 | 200 | 350 | 2 | 350 | 1.79 | 79.4 | OK | 78 | 78 | 72 | 66 | 0.83 | 1.03 | 34.7451 |
| EP-480 | 621 | 220 | 350 | 2 | 355 | 1.885 | 75.95 | OK | 78 | 78 | 72 | 64 | 0.83 | 1 | 34.549 |
| EP-480 | 721 | 180 | 350 | 2 | 400 | 1.705 | 81.9 | OK | 68 | 68 | 64 | 58 | 0.71 | 0.89 | 34.221 |
| EP-480 | 721 | 200 | 350 | 2 | 405 | 1.79 | 78.55 | OK | 68 | 68 | 64 | 56 | 0.71 | 0.86 | 34.0323 |
| EP-480 | 721 | 220 | 350 | 2 | 410 | 1.885 | 75.4 | OK | 66 | 66 | 62 | 56 | 0.7 | 0.87 | 33.5385 |
| EP-480 | 723 | 180 | 350 | 2 | 400 | 2.05 | 81.3 | Tails | 68 | 68 | 64 | 58 | 0.85 | 1.06 | 29.7638 |
| EP-480 | 723 | 200 | 350 | 2 | 405 | 2.16 | 78.55 | OK | 68 | 68 | 64 | 56 | 0.86 | 1.04 | 29.3562 |
| EP-480 | 723 | 220 | 350 | 2 | 410 | 2.24 | 75.45 | OK | 66 | 66 | 62 | 56 | 0.83 | 1.04 | 29.2436 |
| EP-480 | 823 | 180 | 350 | 2 | 460 | 2.05 | 78.2 | Tails | 60 | 60 | 56 | 50 | 0.72 | 0.88 | 29.8728 |
| EP-480 | 823 | 200 | 350 | 2 | 465 | 2.16 | 74.85 | Tails | 60 | 60 | 56 | 50 | 0.73 | 0.89 | 29.6705 |
| EP-480 | 823 | 220 | 350 | 2 | 470 | 2.25 | 71.7 | Heavy edges | 58 | 58 | 54 | 50 | 0.7 | 0.88 | 29.5212 |
| EP-480 | 721 | 180 | 300 | 1 | 346 | 1.71 | 84.6 | OK | 80 | 80 | 74 | 66 | 0.86 | 1.05 | 34.4719 |
| EP-480 | 721 | 180 | 400 | 1 | 455 | 1.7 | 77 | Tails | 60 | 60 | 56 | 50 | 0.59 | 0.72 | 35.2521 |
| EP-480 | 621 | 200 | 300 | 1 | 301 | 1.79 | 82 | OK | 90 | 90 | 84 | 76 | 0.99 | 1.22 | 35.0948 |
| EP-480 | 621 | 200 | 400 | 1 | 398 | 1.8 | 74.2 | OK | 68 | 68 | 64 | 58 | 0.68 | 0.85 | 35.4722 |
| Used in recipes | 721 | 180 |   |   | 400 | 1.705 | 81.9 |   |   |   |   |   |   |   |   |
| Topcoat, PU-260 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Tip | Bar | Standoff (mm) | Runs | Fan (mm) | Flow (L/min) | Transfer eff. (%) | Pattern | Strokes S1 | Strokes S2 | Strokes S3 | Strokes S4 | Slowest can (m/s) | Fastest can (m/s) | Min S1 |
| PU-260 | 513 | 140 | 350 | 2 | 285 | 0.615 | 79.6 | OK | 96 | 96 | 90 | 80 | 0.53 | 0.64 | 61.8184 |
| PU-260 | 513 | 160 | 350 | 2 | 290 | 0.66 | 76.6 | OK | 94 | 94 | 88 | 78 | 0.53 | 0.65 | 59.9611 |
| PU-260 | 513 | 180 | 350 | 2 | 295 | 0.7 | 73.45 | OK | 92 | 92 | 86 | 78 | 0.53 | 0.66 | 58.9145 |
| PU-260 | 615 | 140 | 350 | 2 | 345 | 0.815 | 79.4 | OK | 80 | 80 | 74 | 66 | 0.58 | 0.7 | 47.4827 |
| PU-260 | 615 | 160 | 350 | 2 | 350 | 0.87 | 75.9 | OK | 78 | 78 | 72 | 66 | 0.58 | 0.72 | 46.49 |
| PU-260 | 615 | 180 | 350 | 2 | 355 | 0.92 | 73.05 | OK | 78 | 78 | 72 | 64 | 0.58 | 0.71 | 45.8137 |
| PU-260 | 717 | 140 | 350 | 2 | 400 | 1.045 | 78.55 | Tails | 68 | 68 | 64 | 58 | 0.63 | 0.78 | 37.9072 |
| PU-260 | 717 | 160 | 350 | 2 | 405 | 1.115 | 75.45 | OK | 68 | 68 | 64 | 56 | 0.64 | 0.77 | 37.1506 |
| PU-260 | 717 | 180 | 350 | 2 | 410 | 1.18 | 72.9 | OK | 66 | 66 | 62 | 56 | 0.64 | 0.79 | 36.2794 |
| PU-260 | 719 | 140 | 350 | 2 | 400 | 1.295 | 78.7 | OK | 68 | 68 | 64 | 58 | 0.78 | 0.97 | 31.8413 |
| PU-260 | 719 | 160 | 350 | 2 | 405 | 1.41 | 75.65 | OK | 68 | 68 | 64 | 56 | 0.81 | 0.98 | 30.7232 |
| PU-260 | 719 | 180 | 350 | 2 | 410 | 1.485 | 72.65 | OK | 66 | 66 | 62 | 56 | 0.8 | 0.99 | 30.2512 |
| PU-260 | 817 | 140 | 350 | 2 | 460 | 1.04 | 74.95 | Tails | 60 | 60 | 56 | 50 | 0.52 | 0.64 | 38.7576 |
| PU-260 | 817 | 160 | 350 | 2 | 465 | 1.12 | 71.8 | Tails | 60 | 60 | 56 | 50 | 0.54 | 0.66 | 37.7501 |
| PU-260 | 817 | 180 | 350 | 2 | 470 | 1.18 | 69.3 | Heavy edges | 58 | 58 | 54 | 50 | 0.53 | 0.67 | 37.0207 |
| PU-260 | 719 | 140 | 300 | 1 | 344 | 1.29 | 81.3 | OK | 80 | 80 | 74 | 66 | 0.94 | 1.14 | 32.3385 |
| PU-260 | 719 | 140 | 400 | 1 | 457 | 1.3 | 73.8 | Tails | 60 | 60 | 56 | 50 | 0.65 | 0.79 | 32.6013 |
| PU-260 | 615 | 160 | 300 | 1 | 302 | 0.87 | 78.6 | OK | 90 | 90 | 84 | 76 | 0.69 | 0.85 | 46.3649 |
| PU-260 | 615 | 160 | 400 | 1 | 397 | 0.87 | 70.9 | OK | 70 | 70 | 64 | 58 | 0.48 | 0.59 | 48.4188 |
| Used in recipes | 719 | 140 |   |   | 400 | 1.295 | 78.7 |   |   |   |   |   |   |   |   |
| Minutes are first trigger-on to last trigger-off per section, turnarounds included. Litres include 5.5 L fill and flush per section. Speeds here are before rounding to 10 mm/s, so litres can differ from the Paint and time tab by a few tenths. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open time is taken at 22 °C, the warmest shell CS-114 allows at a 20 °C setpoint. Judged at 20 °C the same two settings win. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 300 mm runs landed more paint, but 300 mm is outside PR-207. It would leave about 121 mm to the door frame (150 needed) and needs more than 1.00 m/s on the S4 upper cans. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every other tab calculates from these cells. Change a value here and the recipes, checks and dollars follow. |   |   |   |   |   |   |   |   |
| Booth and process | Value | Unit | Source |   |   |   |   |   |
| Rail travel, low end | 0 | mm | PR-207 s1 |   |   |   |   |   |
| Rail travel, high end | 31500 | mm | PR-207 s1 |   |   |   |   |   |
| Flange A face on the rail | 1000 | mm | PR-207 s1 |   |   |   |   |   |
| Rail centerline to section axis | 3700 | mm | PR-207 s1 |   |   |   |   |   |
| Reach R, least | 1000 | mm | PR-207 s1 |   |   |   |   |   |
| Reach R, most | 2150 | mm | PR-207 s1 |   |   |   |   |   |
| Spray speed, least | 0.5 | m/s | PR-207 s1 |   |   |   |   |   |
| Spray speed, most | 1 | m/s | PR-207 s1 |   |   |   |   |   |
| Carriage acceleration and braking | 1 | m/s² | PR-207 s1 |   |   |   |   |   |
| Standoff | 350 | mm | PR-207 s1 |   |   |   |   |   |
| Least clearance, gun to section | 150 | mm | PR-207 s1 |   |   |   |   |   |
| Fan overlap at widest point, least | 0.5 |   | PR-207 s2 |   |   |   |   |   |
| Fan overlap at narrow end, most | 0.65 |   | PR-207 s2 |   |   |   |   |   |
| Midcoat stroke 1 clock angle | 180 | deg | PR-207 s2 |   |   |   |   |   |
| DFT target over NDFT | 0.1 |   | PR-207 s3 |   |   |   |   |   |
| Fan run past each coating edge | 50 | mm | PR-207 s4 |   |   |   |   |   |
| Gun delay, signal on to full fan | 0.08 | s | PR-207 s4 |   |   |   |   |   |
| Gun delay, signal off to fan closed | 0.05 | s | PR-207 s4 |   |   |   |   |   |
| Trigger-off to next trigger-on | 6 | s | PR-207 s5 |   |   |   |   |   |
| Hose fill and flush, per coat per section | 5.5 | L | PR-207 s5 |   |   |   |   |   |
| Taped band at each flange | 40 | mm | CS-114 s4, dwg sh 2 |   |   |   |   |   |
| Hand zone starts, from flange A | 600 | mm | Dwg sh 2 |   |   |   |   |   |
| Hand zone length | 3000 | mm | Dwg sh 2 |   |   |   |   |   |
| Hand zone, arc each side of 0° | 750 | mm | Dwg sh 2 |   |   |   |   |   |
| Door frame height above shell crest | 120 | mm | Dwg sh 2 |   |   |   |   |   |
| Door frame outer half width | 520 | mm | Dwg sh 2, scaled 1:25 |   |   |   |   |   |
| Booth setpoint | 20 | °C | CS-114 s3 |   |   |   |   |   |
| Shell may differ from setpoint by | 2 | °C | CS-114 s3 |   |   |   |   |   |
| T97 towers on the 2026 build plan | 46 |   | S. Ivanova, Jan 12 |   |   |   |   |   |
| Paint data | EP-480 midcoat | PU-260 topcoat | Source |   |   |   |   |   |
| NDFT (µm) | 120 | 60 | CS-114 s1 |   |   |   |   |   |
| Volume solids, mixed | 0.8 | 0.6 | CS-114 s2 |   |   |   |   |   |
| Max wet film per coat (µm) | 300 | 150 | CS-114 s2 |   |   |   |   |   |
| Open time at 20 °C (min) | 75 | 45 | CS-114 s2 |   |   |   |   |   |
| Open time at 25 °C (min) | 55 | 35 | CS-114 s2 |   |   |   |   |   |
| Open time at 30 °C (min) | 40 | 25 | CS-114 s2 |   |   |   |   |   |
| Open time at setpoint + 2 °C (min) | 67 | 41 | interpolated |   |   |   |   |   |
| Lowest single DFT reading (µm) | 96 | 48 | CS-114 s5 |   |   |   |   |   |
| Highest single DFT reading (µm) | 240 | 120 | CS-114 s5 |   |   |   |   |   |
| Price (USD per mixed litre) | 13.8 | 21.4 | Paint prices 2025-12-18 |   |   |   |   |   |
| T97 cans (can schedule 2025-12-09, dwg T97-EXT-001 rev B) |   |   |   |   |   |   |   |   |
| Can | Height (mm) | From flange A (mm) | To flange A (mm) | OD lower (mm) | OD upper (mm) | OD mean (mm) | Coated area, hand zone in (m²) | Area the fan passes (m²) |
| S1-01 | 2900 | 0 | 2900 | 4300 | 4300 | 4300 | 38.6353 | 39.3107 |
| S1-02 | 2900 | 2900 | 5800 | 4300 | 4300 | 4300 | 39.1757 | 39.1757 |
| S1-03 | 2900 | 5800 | 8700 | 4300 | 4300 | 4300 | 39.1757 | 39.1757 |
| S1-04 | 2850 | 8700 | 11550 | 4300 | 4300 | 4300 | 38.5002 | 38.5002 |
| S1-05 | 2850 | 11550 | 14400 | 4300 | 4300 | 4300 | 38.5002 | 38.5002 |
| S1-06 | 2800 | 14400 | 17200 | 4300 | 4300 | 4300 | 37.2844 | 37.9599 |
| S2-01 | 2950 | 0 | 2950 | 4300 | 4262 | 4281 | 39.1371 | 39.8095 |
| S2-02 | 2950 | 2950 | 5900 | 4262 | 4225 | 4243.5 | 39.3275 | 39.3275 |
| S2-03 | 2950 | 5900 | 8850 | 4225 | 4187 | 4206 | 38.9799 | 38.9799 |
| S2-04 | 2950 | 8850 | 11800 | 4187 | 4149 | 4168 | 38.6278 | 38.6278 |
| S2-05 | 2950 | 11800 | 14750 | 4149 | 4112 | 4130.5 | 38.2802 | 38.2802 |
| S2-06 | 2950 | 14750 | 17700 | 4112 | 4074 | 4093 | 37.9327 | 37.9327 |
| S2-07 | 2900 | 17700 | 20600 | 4074 | 4037 | 4055.5 | 36.9481 | 36.9481 |
| S2-08 | 2900 | 20600 | 23500 | 4037 | 4000 | 4018.5 | 36.106 | 36.7373 |
| S3-01 | 2960 | 0 | 2960 | 4000 | 3955 | 3977.5 | 36.4874 | 37.1122 |

… (30 more rows in the original file)

… (2 more sheets in the original file: Tip trials, T80 log)

## T97\_Booth2\_stroke\_drawings.pdf

[Open the file](output/T97_Booth2_stroke_drawings.pdf) · PDF, 163 KB

```
--- page 1 of 4 ---
T97 SECTION S1 (BASE): ROBOT STROKES, EXTERIOR SHELL UNROLLED
Seen from outside, standing at the robot. Strokes step down the sheet. The bottom edge joins the top edge.
MIDCOAT  EP-480
Tip 721   180 bar   68 strokes   index +5.30°
01
0.71
1000
02
0.71
3900
03
0.71
6800
04
0.71
9700
05
0.71
12550
06
0.71
15400
18200
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
180.00°
2
185.30°
3
190.60°
4
195.90°
5
201.20°
6
206.50°
7
211.80°
8
217.10°
9
222.40°
10 227.70°
11
233.00°
12 238.30°
13
243.60°
14 248.90°
15
254.20°
16 259.50°
17
264.80°
18 270.10°
19
275.40°
20 280.70°
21
286.00°
22 291.30°
23
296.60°
24 301.90°
25
307.20°
26 312.50°
27
317.80°
28 323.10°
29
328.40°
30 333.70°
31
339.00°
32 344.30°
33
349.60°
34 354.90°
35
0.20°
36 5.50°
37
10.80°
38 16.10°
39
21.40°
40 26.70°
41
32.00°
42 37.30°
43
42.60°
44 47.90°
45
53.20°
46 58.50°
47
63.80°
48 69.10°
49
74.40°
50 79.70°
51
85.00°
52 90.30°
53
95.60°
54 100.90°
55
106.20°
56 111.50°
57
116.80°
58 122.10°
59
127.40°
60 132.70°
61
138.00°
62 143.30°
63
148.60°
64 153.90°
65
159.20°
66 164.50°
67
169.80°
68 175.10°
1 again
START  stroke 1 at 180.00°
LAP CLOSES HERE  stroke 68 at 175.10° onto wet stroke 1
DOOR
GUN OFF
HAND ZONE 1500 x 3000, strokes 32 to 38 broken
Blend strip, one pass only: 54 mm this side, 39 mm the other
Spray time 34.2 min, no stop.  Open time 75 min at 20 °C shell, 67 min at 22 °C.  Paint 51.6 L with fill and flush.
TOPCOAT  PU-260
Tip 719   140 bar   68 strokes   index +5.30°
01
0.78
1000
02
0.78
3900
03
0.78
6800
04
0.78
9700
05
0.78
12550
06
0.78
15400
18200
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
182.65°
2
187.95°
3
193.25°
4
198.55°
5
203.85°
6
209.15°
7
214.45°
8
219.75°
9
225.05°
10 230.35°
11
235.65°
12 240.95°
13
246.25°
14 251.55°
15
256.85°
16 262.15°
17
267.45°
18 272.75°
19
278.05°
20 283.35°
21
288.65°
22 293.95°
23
299.25°
24 304.55°
25
309.85°
26 315.15°
27
320.45°
28 325.75°
29
331.05°
30 336.35°
31
341.65°
32 346.95°
33
352.25°
34 357.55°
35
2.85°
36 8.15°
37
13.45°
38 18.75°
39
24.05°
40 29.35°
41
34.65°
42 39.95°
43
45.25°
44 50.55°
45
55.85°
46 61.15°
47
66.45°
48 71.75°
49
77.05°
50 82.35°
51
87.65°
52 92.95°
53
98.25°
54 103.55°
55
108.85°
56 114.15°
57
119.45°
58 124.75°
59
130.05°
60 135.35°
61
140.65°
62 145.95°
63
151.25°
64 156.55°
65
161.85°
66 167.15°
67
172.45°
68 177.75°
1 again
START  stroke 1 at 182.65°
LAP CLOSES HERE  stroke 68 at 177.75° onto wet stroke 1
DOOR
GUN OFF
HAND ZONE 1500 x 3000, strokes 31 to 38 broken
Blend strip, one pass only: 154 mm this side, 139 mm the other
Spray time 31.8 min, no stop.  Open time 45 min at 20 °C shell, 41 min at 22 °C.  Paint 37.3 L with fill and flush.
GUN SIGNALS, RAIL X (mm)
Midcoat
Topcoat
ON
OFF
ON
OFF
Odd strokes, outward
933
18175
927
18171
Even strokes, return
18267
1025
18273
1029
OFF
ON
OFF
ON
At the hand zone
Odd, broken
1615
4493
1611
4487
Even, broken
4585
1707
4589
1713
Flange A face is rail X 1000. Full fan 80 ms after ON, shut 50 ms after OFF.
GUN ON AND OFF AT FLANGE A (midcoat)
tape 40
coating
shell
flange face, X 1000
ON 933
opening
OFF 1025
fan runs 50 past the edge
Flange B is the mirror image, rail X in the table. Tape the face too.
HOW THE LAP CLOSES (at flange A)
stroke 67
stroke 68
stroke 1
stroke 2
201 mm
216 mm
normal lap 50.3 %
closing lap 54.0 %
Fan 400 mm, both coats alike. The last gap is the small one, 4.90°.
KEY AND NOTES
gun ON
gun OFF
odd
even
Number and clock angle sit where the stroke starts.
Clock angles count clockwise seen from flange A.
Section turns +5.30° after each stroke, same way every time.
Topcoat starts half an index later, between midcoat strokes.
Pink: outside the hand zone but sprayed once only.
Stripe crew blends out over it, rail X 1650 to 4550.
Frame clears the gun by 171 mm (150 needed).
SHADES VALLEY TOWER & PLATE, PLANT 2
T97 S1 STROKE DRAWING
Booth 2 robot, midcoat and topcoat
Scale: along 1:107, around 1:79. Dimensions in mm.
From T97-EXT-001 rev B, PR-207 rev 1, CS-114 rev 4
Numbers match T97_Booth2_spray_recipes.xlsx
Prepared
Checked
First issue, January 2026
SHEET 1 OF 4

--- page 2 of 4 ---
T97 SECTION S2: ROBOT STROKES, EXTERIOR SHELL UNROLLED
Seen from outside, standing at the robot. Strokes step down the sheet. The bottom edge joins the top edge.
MIDCOAT  EP-480
Tip 721   180 bar   68 strokes   index +5.30°
01
0.71
1000
02
0.72
3950
03
0.73
6900
04
0.73
9850
05
0.74
12800
06
0.75
15750
07
0.75
18700
08
0.76
21600
24500
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
180.00°
2
185.30°
3
190.60°
4
195.90°
5
201.20°
6
206.50°
7
211.80°
8
217.10°
9
222.40°
10 227.70°
11
233.00°
12 238.30°
13
243.60°
14 248.90°
15
254.20°
16 259.50°
17
264.80°
18 270.10°
19
275.40°
20 280.70°
21
286.00°
22 291.30°
23
296.60°
24 301.90°
25
307.20°
26 312.50°
27
317.80°
28 323.10°
29
328.40°
30 333.70°
31
339.00°
32 344.30°
33
349.60°
34 354.90°
35
0.20°
36 5.50°
37
10.80°
38 16.10°
39
21.40°
40 26.70°
41
32.00°
42 37.30°
43
42.60°
44 47.90°
45
53.20°
46 58.50°
47
63.80°
48 69.10°
49
74.40°
50 79.70°
51
85.00°
52 90.30°
53
95.60°
54 100.90°
55
106.20°
56 111.50°
57
116.80°
58 122.10°
59
127.40°
60 132.70°
61
138.00°
62 143.30°
63
148.60°
64 153.90°
65
159.20°
66 164.50°
67
169.80°
68 175.10°
1 again
START  stroke 1 at 180.00°
LAP CLOSES HERE  stroke 68 at 175.10° onto wet stroke 1
0° MARK
Spray time 43.0 min, no stop.  Open time 75 min at 20 °C shell, 67 min at 22 °C.  Paint 67.3 L with fill and flush.
TOPCOAT  PU-260
Tip 719   140 bar   68 strokes   index +5.30°
01
0.78
1000
02
0.79
3950
03
0.79
6900
04
0.80
9850
05
0.81
12800
06
0.82
15750
07
0.82
18700
08
0.83
21600
24500
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
182.65°
2
187.95°
3
193.25°
4
198.55°
5
203.85°
6
209.15°
7
214.45°
8
219.75°
9
225.05°
10 230.35°
11
235.65°
12 240.95°
13
246.25°
14 251.55°
15
256.85°
16 262.15°
17
267.45°
18 272.75°
19
278.05°
20 283.35°
21
288.65°
22 293.95°
23
299.25°
24 304.55°
25
309.85°
26 315.15°
27
320.45°
28 325.75°
29
331.05°
30 336.35°
31
341.65°
32 346.95°
33
352.25°
34 357.55°
35
2.85°
36 8.15°
37
13.45°
38 18.75°
39
24.05°
40 29.35°
41
34.65°
42 39.95°
43
45.25°
44 50.55°
45
55.85°
46 61.15°
47
66.45°
48 71.75°
49
77.05°
50 82.35°
51
87.65°
52 92.95°
53
98.25°
54 103.55°
55
108.85°
56 114.15°
57
119.45°
58 124.75°
59
130.05°
60 135.35°
61
140.65°
62 145.95°
63
151.25°
64 156.55°
65
161.85°
66 167.15°
67
172.45°
68 177.75°
1 again
START  stroke 1 at 182.65°
LAP CLOSES HERE  stroke 68 at 177.75° onto wet stroke 1
0° MARK
Spray time 39.9 min, no stop.  Open time 45 min at 20 °C shell, 41 min at 22 °C.  Paint 48.4 L with fill and flush.
GUN SIGNALS, RAIL X (mm)
Midcoat
Topcoat
ON
OFF
ON
OFF
Odd strokes, outward
933
24472
927
24469
Even strokes, return
24571
1025
24577
1029
Flange A face is rail X 1000. Full fan 80 ms after ON, shut 50 ms after OFF.
GUN ON AND OFF AT FLANGE A (midcoat)
tape 40
coating
shell
flange face, X 1000
ON 933
opening
OFF 1025
fan runs 50 past the edge
Flange B is the mirror image, rail X in the table. Tape the face too.
HOW THE LAP CLOSES (at flange A)
stroke 67
stroke 68
stroke 1
stroke 2
201 mm
216 mm
normal lap 50.3 %
closing lap 54.0 %
Fan 400 mm, both coats alike. The last gap is the small one, 4.90°.
KEY AND NOTES
gun ON
gun OFF
odd
even
Number and clock angle sit where the stroke starts.
Clock angles count clockwise seen from flange A.
Section turns +5.30° after each stroke, same way every time.
Topcoat starts half an index later, between midcoat strokes.
Strokes slant here only because the flat shell tapers.
The shell narrows, so strokes close up to flange B:
overlap 50.3 % at A, 53.7 % at B.
No door or hand zone on this section.
SHADES VALLEY TOWER & PLATE, PLANT 2
T97 S2 STROKE DRAWING
Booth 2 robot, midcoat and topcoat
Scale: along 1:147, around 1:79. Dimensions in mm.
From T97-EXT-001 rev B, PR-207 rev 1, CS-114 rev 4
Numbers match T97_Booth2_spray_recipes.xlsx
Prepared
Checked
First issue, January 2026
SHEET 2 OF 4

--- page 3 of 4 ---
T97 SECTION S3: ROBOT STROKES, EXTERIOR SHELL UNROLLED
Seen from outside, standing at the robot. Strokes step down the sheet. The bottom edge joins the top edge.
MIDCOAT  EP-480
Tip 721   180 bar   64 strokes   index +5.63°
01
0.72
1000
02
0.73
3960
03
0.74
6920
04
0.75
9880
05
0.76
12840
06
0.77
15800
07
0.77
18760
08
0.78
21720
09
0.79
24680
27600
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
180.00°
2
185.63°
3
191.26°
4
196.89°
5
202.52°
6
208.15°
7
213.78°
8
219.41°
9
225.04°
10 230.67°
11
236.30°
12 241.93°
13
247.56°
14 253.19°
15
258.82°
16 264.45°
17
270.08°
18 275.71°
19
281.34°
20 286.97°
21
292.60°
22 298.23°
23
303.86°
24 309.49°
25
315.12°
26 320.75°
27
326.38°
28 332.01°
29
337.64°
30 343.27°
31
348.90°
32 354.53°
33
0.16°
34 5.79°
35
11.42°
36 17.05°
37
22.68°
38 28.31°
39
33.94°
40 39.57°
41
45.20°
42 50.83°
43
56.46°
44 62.09°
45
67.72°
46 73.35°
47
78.98°
48 84.61°
49
90.24°
50 95.87°
51
101.50°
52 107.13°
53
112.76°
54 118.39°
55
124.02°
56 129.65°
57
135.28°
58 140.91°
59
146.54°
60 152.17°
61
157.80°
62 163.43°
63
169.06°
64 174.69°
1 again
START  stroke 1 at 180.00°
LAP CLOSES HERE  stroke 64 at 174.69° onto wet stroke 1
0° MARK
Spray time 43.9 min, no stop.  Open time 75 min at 20 °C shell, 67 min at 22 °C.  Paint 69.5 L with fill and flush.
TOPCOAT  PU-260
Tip 719   140 bar   64 strokes   index +5.63°
01
0.79
1000
02
0.80
3960
03
0.81
6920
04
0.82
9880
05
0.83
12840
06
0.84
15800
07
0.85
18760
08
0.86
21720
09
0.87
24680
27600
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
182.82°
2
188.45°
3
194.08°
4
199.71°
5
205.34°
6
210.97°
7
216.60°
8
222.23°
9
227.86°
10 233.49°
11
239.12°
12 244.75°
13
250.38°
14 256.01°
15
261.64°
16 267.27°
17
272.90°
18 278.53°
19
284.16°
20 289.79°
21
295.42°
22 301.05°
23
306.68°
24 312.31°
25
317.94°
26 323.57°
27
329.20°
28 334.83°
29
340.46°
30 346.09°
31
351.72°
32 357.35°
33
2.98°
34 8.61°
35
14.24°
36 19.87°
37
25.50°
38 31.13°
39
36.76°
40 42.39°
41
48.02°
42 53.65°
43
59.28°
44 64.91°
45
70.54°
46 76.17°
47
81.80°
48 87.43°
49
93.06°
50 98.69°
51
104.32°
52 109.95°
53
115.58°
54 121.21°
55
126.84°
56 132.47°
57
138.10°
58 143.73°
59
149.36°
60 154.99°
61
160.62°
62 166.25°
63
171.88°
64 177.51°
1 again
START  stroke 1 at 182.82°
LAP CLOSES HERE  stroke 64 at 177.51° onto wet stroke 1
0° MARK
Spray time 40.6 min, no stop.  Open time 45 min at 20 °C shell, 41 min at 22 °C.  Paint 49.8 L with fill and flush.
GUN SIGNALS, RAIL X (mm)
Midcoat
Topcoat
ON
OFF
ON
OFF
Odd strokes, outward
932
27571
926
27567
Even strokes, return
27674
1026
27680
1029
Flange A face is rail X 1000. Full fan 80 ms after ON, shut 50 ms after OFF.
GUN ON AND OFF AT FLANGE A (midcoat)
tape 40
coating
shell
flange face, X 1000
ON 932
opening
OFF 1026
fan runs 50 past the edge
Flange B is the mirror image, rail X in the table. Tape the face too.
HOW THE LAP CLOSES (at flange A)
stroke 63
stroke 64
stroke 1
stroke 2
203 mm
215 mm
normal lap 50.9 %
closing lap 53.7 %
Fan 400 mm, both coats alike. The last gap is the small one, 5.31°.
KEY AND NOTES
gun ON
gun OFF
odd
even
Number and clock angle sit where the stroke starts.
Clock angles count clockwise seen from flange A.
Section turns +5.63° after each stroke, same way every time.
Topcoat starts half an index later, between midcoat strokes.
Strokes slant here only because the flat shell tapers.
The shell narrows, so strokes close up to flange B:
overlap 50.9 % at A, 55.8 % at B.
No door or hand zone on this section.
SHADES VALLEY TOWER & PLATE, PLANT 2
T97 S3 STROKE DRAWING
Booth 2 robot, midcoat and topcoat
Scale: along 1:166, around 1:74. Dimensions in mm.
From T97-EXT-001 rev B, PR-207 rev 1, CS-114 rev 4
Numbers match T97_Booth2_spray_recipes.xlsx
Prepared
Checked
First issue, January 2026
SHEET 3 OF 4

--- page 4 of 4 ---
T97 SECTION S4 (TOP): ROBOT STROKES, EXTERIOR SHELL UNROLLED
Seen from outside, standing at the robot. Strokes step down the sheet. The bottom edge joins the top edge.
MIDCOAT  EP-480
Tip 721   180 bar   58 strokes   index +6.21°
01
0.73
1000
02
0.75
3950
03
0.76
6900
04
0.78
9850
05
0.79
12800
06
0.81
15750
07
0.83
18700
08
0.85
21650
09
0.87
24600
10
0.89
27550
30400
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
180.00°
2
186.21°
3
192.42°
4
198.63°
5
204.84°
6
211.05°
7
217.26°
8
223.47°
9
229.68°
10 235.89°
11
242.10°
12 248.31°
13
254.52°
14 260.73°
15
266.94°
16 273.15°
17
279.36°
18 285.57°
19
291.78°
20 297.99°
21
304.20°
22 310.41°
23
316.62°
24 322.83°
25
329.04°
26 335.25°
27
341.46°
28 347.67°
29
353.88°
30 0.09°
31
6.30°
32 12.51°
33
18.72°
34 24.93°
35
31.14°
36 37.35°
37
43.56°
38 49.77°
39
55.98°
40 62.19°
41
68.40°
42 74.61°
43
80.82°
44 87.03°
45
93.24°
46 99.45°
47
105.66°
48 111.87°
49
118.08°
50 124.29°
51
130.50°
52 136.71°
53
142.92°
54 149.13°
55
155.34°
56 161.55°
57
167.76°
58 173.97°
1 again
START  stroke 1 at 180.00°
LAP CLOSES HERE  stroke 58 at 173.97° onto wet stroke 1
0° MARK
Spray time 41.2 min, no stop.  Open time 75 min at 20 °C shell, 67 min at 22 °C.  Paint 65.9 L with fill and flush.
TOPCOAT  PU-260
Tip 719   140 bar   58 strokes   index +6.21°
01
0.80
1000
02
0.82
3950
03
0.83
6900
04
0.85
9850
05
0.87
12800
06
0.89
15750
07
0.91
18700
08
0.93
21650
09
0.95
24600
10
0.97
27550
30400
Can
Speed, m/s
Rail X, mm
FLANGE A  (home end)
FLANGE B
1
183.11°
2
189.32°
3
195.53°
4
201.74°
5
207.95°
6
214.16°
7
220.37°
8
226.58°
9
232.79°
10 239.00°
11
245.21°
12 251.42°
13
257.63°
14 263.84°
15
270.05°
16 276.26°
17
282.47°
18 288.68°
19
294.89°
20 301.10°
21
307.31°
22 313.52°
23
319.73°
24 325.94°
25
332.15°
26 338.36°
27
344.57°
28 350.78°
29
356.99°
30 3.20°
31
9.41°
32 15.62°
33
21.83°
34 28.04°
35
34.25°
36 40.46°
37
46.67°
38 52.88°
39
59.09°
40 65.30°
41
71.51°
42 77.72°
43
83.93°
44 90.14°
45
96.35°
46 102.56°
47
108.77°
48 114.98°
49
121.19°
50 127.40°
51
133.61°
52 139.82°
53
146.03°
54 152.24°
55
158.45°
56 164.66°
57
170.87°
58 177.08°
1 again
START  stroke 1 at 183.11°
LAP CLOSES HERE  stroke 58 at 177.08° onto wet stroke 1
0° MARK
Spray time 38.1 min, no stop.  Open time 45 min at 20 °C shell, 41 min at 22 °C.  Paint 47.4 L with fill and flush.
GUN SIGNALS, RAIL X (mm)
Midcoat
Topcoat
ON
OFF
ON
OFF
Odd strokes, outward
931
30366
926
30362
Even strokes, return
30482
1026
30488
1030
Flange A face is rail X 1000. Full fan 80 ms after ON, shut 50 ms after OFF.
GUN ON AND OFF AT FLANGE A (midcoat)
tape 40
coating
shell
flange face, X 1000
ON 931
opening
OFF 1026
fan runs 50 past the edge
Flange B is the mirror image, rail X in the table. Tape the face too.
HOW THE LAP CLOSES (at flange A)
stroke 57
stroke 58
stroke 1
stroke 2
205 mm
211 mm
normal lap 51.2 %
closing lap 52.6 %
Fan 400 mm, both coats alike. The last gap is the small one, 6.03°.
KEY AND NOTES
gun ON
gun OFF
odd
even
Number and clock angle sit where the stroke starts.
Clock angles count clockwise seen from flange A.
Section turns +6.21° after each stroke, same way every time.
Topcoat starts half an index later, between midcoat strokes.
Strokes slant here only because the flat shell tapers.
The shell narrows, so strokes close up to flange B:
overlap 51.2 % at A, 60.7 % at B.
No door or hand zone on this section.
SHADES VALLEY TOWER & PLATE, PLANT 2
T97 S4 STROKE DRAWING
Booth 2 robot, midcoat and topcoat
Scale: along 1:184, around 1:66. Dimensions in mm.
From T97-EXT-001 rev B, PR-207 rev 1, CS-114 rev 4
Numbers match T97_Booth2_spray_recipes.xlsx
Prepared
Checked
First issue, January 2026
SHEET 4 OF 4
```
