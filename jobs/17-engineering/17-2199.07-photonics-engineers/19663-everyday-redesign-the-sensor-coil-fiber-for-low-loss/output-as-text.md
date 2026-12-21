# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-80\_RevC\_design\_workbook.xlsx

[Open the file](output/CC-80_RevC_design_workbook.xlsx) · Excel workbook, 302 KB

**Sheet: Summary**

| CC-80 Rev C design summary |   |   |   |   |   |
|---|---|---|---|---|---|
| 80 µm coil fiber for the slim sonde, 12 mm barrel, winding CCB-DWG-0412. To be drawn by Farmington Valley Fiber Works (FVF). |   |   |   |   |   |
|   | Design |   |   |   |   |
|   | Core Δn | 0.0111 |   |   |   |
|   | Core diameter in fiber, µm | 6.25 |   |   |   |
|   | Against the drawing |   |   |   |   |
|   |   | Nominal lot | Worst lot allowed | Limit | Result |
|   | Coil loss, lead to lead, dB | 0.268 | 0.2934 | 0.35 | PASS |
|   | 2 m cutoff, nm | 1413.75 | 1473.12 | 1480 | PASS |
|   | Where the loss goes, dB |   |   |   |   |
|   | Lot | Bends | Two splices | Fiber | Coil |
|   | Nominal | 0.0024 | 0.2387 | 0.027 | 0.268 |
|   | Low Δn, small core: worst bends | 0.0372 | 0.2242 | 0.027 | 0.2884 |
|   | High Δn, small core: worst splices | 0.0005 | 0.2659 | 0.027 | 0.2934 |
|   | Against the alternatives |   |   |   |   |
|   | Fiber | Worst-lot coil, dB | Top cutoff, nm | Outcome |   |
|   | CC-80 Rev B, 0.0085 / 6.90 µm | 36.7478 | 1429.33 | Bends |   |
|   | HN-80-13 (catalog), 0.0134 / 5.78 µm | 0.4204 | 1494.18 | Splices, and cutoff |   |
|   | Lower Δn, 0.0110 / 6.30 µm | 0.2874 | 1478.24 | 0.006 dB lower, but no cutoff margin |   |
|   | Selected: Rev C | 0.2934 | 1473.12 | Chosen |   |
|   | Higher Δn, 0.0112 / 6.20 µm | 0.3004 | 1467.87 | More splice loss |   |
|   | How far to trust it |   |   |   |   |
|   | 13 readable mandrel tests: model within 6% on every one, 3.6% RMS, with one fitted constant. |   |   |   |   |
|   | Rev B pilot coils (not used in the fit): model 3.37 dB, measured 3.20 to 3.43 dB. |   |   |   |   |
|   | HN-80-13 pilot coils: model 0.38 dB, measured 0.38 to 0.39 dB. |   |   |   |   |
|   | These are lot averages. With both joints 2 sd high, a coil from the worst lot reads 0.34 dB. |   |   |   |   |
|   | All bend and splice data are at room temperature. The drawing allows service to 125 °C, and nothing here tests that. |   |   |   |   |
|   | Sheets |   |   |   |   |
|   | Calculator | Type a Δn and core diameter, read coil loss and cutoff |   |   |   |
|   | Core choice | The search, the trade-off and the sensitivities |   |   |   |
|   | Model vs tests | Austin's bend tests, splice log, five lots and the pilot coils |   |   |   |
|   | Form entries | Every form line and its basis |   |   |   |
|   | Model / Engine / Data | Constants and equations, the working rows, the source data |   |   |   |

**Sheet: Calculator**

| Calculator: try a different core |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type in the yellow cells. Everything below updates. It opens on the Rev C design. |   |   |   |   |   |   |
|   | Enter |   |   |   |   |   |
|   | Input | Value | Notes |   |   |   |
|   | Core Δn, nominal | 0.0111 | FVF range 0.0040 to 0.0220, steps of 0.0001 |   |   |   |
|   | Core diameter in fiber, nominal, µm | 6.25 | FVF range 3.0 to 12.0, steps of 0.05 |   |   |   |
|   | Δn tolerance, ± | 0.0005 | FVF standard 0.0005. Enter 0 to rate one delivered lot. |   |   |   |
|   | Core diameter tolerance, ± µm | 0.12 | FVF standard 0.12. Enter 0 to rate one delivered lot. |   |   |   |
|   | Attenuation, dB/km |   | Leave blank for the FVF guaranteed maximum. Needed if Δn is above 0.0180. |   |   |   |
|   | Acceptance mandrel OD, mm | 10 | In stock: 8, 10, 12, 16, 20, 25 |   |   |   |
|   | Acceptance test turns | 100 | Up to 100 |   |   |   |
|   | Result |   |   |   |   |   |
|   |   | Your entry, nominal | Your entry, worst lot | Rev C, worst lot | Limit | Verdict on your entry |
|   | Bends, 620 turns, dB | 0.0024 | 0.0005 | 0.0005 |   |   |
|   | Two splices, dB | 0.2387 | 0.2659 | 0.2659 |   |   |
|   | Fiber, 24.52 m, dB | 0.027 | 0.027 | 0.027 |   |   |
|   | Coil loss, lead to lead, dB | 0.268 | 0.2934 | 0.2934 | 0.35 | PASS |
|   | 2 m cutoff, nm (worst lot = highest) | 1413.75 | 1473.12 | 1473.12 | 1480 | PASS |
|   | same, with the highest ratio seen in five lots | 1417.45 | 1476.97 | 1476.97 |   |   |
|   | Worst-loss lot: Δn |   | 0.0116 | 0.0116 |   |   |
|   | Worst-loss lot: core diameter, µm |   | 6.13 | 6.13 |   |   |
|   | MFD at 1550 nm, µm (worst lot = smallest) | 7.0202 | 6.872 | 6.872 |   |   |
|   | NA | 0.1794 |   |   |   |   |
|   | V at 1550.12 nm | 2.2723 |   |   |   |   |
|   | Loss on the acceptance mandrel, dB (worst lot = highest) | 0.0171 | 0.1572 | 0.1572 |   |   |
|   | MARGINAL: the top lot passes at the average cutoff ratio but not at the highest one we have measured. |   |   |   |   |   |
|   | The 1 sd joint scatter in one coil is about 0.02 dB on top of these lot averages. |   |   |   |   |   |
|   | The form lines for your entry are on "Form entries", right-hand column. |   |   |   |   |   |
|   | Entry is within FVF steps and the range of the model. |   |   |   |   |   |

**Sheet: Core choice**

| How the core was chosen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Goal: lowest coil loss on the worst lot FVF may ship (Δn ± 0.0005, core ± 0.12 µm), with 2 m cutoff at or below 1480 nm on every lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Selected design |   |   | Four facts settle it. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | 1.  Splices want a low Δn and bends want a high one. Both gain from a wider core, so at any Δn the best core is the widest one the cutoff limit allows. |   |   |   |   |   |   |   |   |   |   |   |
|   | Core Δn | 0.0111 |   | 2.  Only two corners of the tolerance box matter. Low Δn with a small core gives the worst bends. High Δn with a small core gives the smallest MFD and the worst splices. |   |   |   |   |   |   |   |   |   |   |   |
|   | Core diameter, µm | 6.25 |   | 3.  Below Δn 0.0110 the bend corner rises steeply. Above 0.0111 the splice corner rises slowly. They cross between the two. |   |   |   |   |   |   |   |   |   |   |   |
|   | Matches the best row of table 2? | Yes |   | 4.  The cutoff limit is checked with the highest ratio seen in our five lots, not the average. Without that guard the pick would be 0.0110 / 6.30: 0.006 dB lower, but its top lot is predicted at 1478 nm, and at 1482 nm with the highest ratio. FVF must ship that lot, and we would have to refuse it. |   |   |   |   |   |   |   |   |   |   |   |
|   | 1. Worst-lot loss budget for the selected design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Lot | Δn | Core d, µm | MFD, µm | Cutoff, nm | Bends, dB | Two splices, dB | Fiber, dB | Coil, dB |   |   |   |   |   |   |
|   | Nominal | 0.0111 | 6.25 | 7.0202 | 1413.75 | 0.0024 | 0.2387 | 0.027 | 0.268 |   |   |   |   |   |   |
|   | Low Δn, small core (worst bends) | 0.0106 | 6.13 | 7.1044 | 1354.9 | 0.0372 | 0.2242 | 0.027 | 0.2884 |   |   |   |   |   |   |
|   | High Δn, small core (worst splices) | 0.0116 | 6.13 | 6.872 | 1417.62 | 0.0005 | 0.2659 | 0.027 | 0.2934 |   |   |   |   |   |   |
|   | Low Δn, large core | 0.0106 | 6.37 | 7.1761 | 1407.95 | 0.0107 | 0.2123 | 0.027 | 0.25 |   |   |   |   |   |   |
|   | High Δn, large core (highest cutoff) | 0.0116 | 6.37 | 6.9532 | 1473.12 | 0.0001 | 0.2507 | 0.027 | 0.2778 |   |   |   |   |   |   |
|   | What moves the worst lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Case | Bend corner, dB | Splice corner, dB | Worst lot, dB |   | Loss figures everywhere in this workbook are lot averages. Single joints scatter around the average, so single coils do too. "2 sd high" is the combined scatter of the two joints in one coil. The limit of 0.35 dB sits about 2.5 sd above the average of the worst lot. The lead reel matters too: each … |   |   |   |   |   |   |   |   |   |
|   | As designed | 0.2884 | 0.2934 | 0.2934 |   |   |   |   |   |   |   |   |   |   |   |
|   | k lower by 1 % | 0.2959 | 0.2935 | 0.2959 |   |   |   |   |   |   |   |   |   |   |   |
|   | Two-parameter bend fit (k 1.2843, amplitude 1.068) | 0.2875 | 0.2933 | 0.2933 |   |   |   |   |   |   |   |   |   |   |   |
|   | Barrel at minimum, 11.98 mm | 0.2894 | 0.2934 | 0.2934 |   |   |   |   |   |   |   |   |   |   |   |
|   | Lead reel MFD 10.0 µm instead of 9.8 | 0.3132 | 0.3205 | 0.3205 |   |   |   |   |   |   |   |   |   |   |   |
|   | Two joints both 2 sd high | 0.3327 | 0.3377 | 0.3377 |   |   |   |   |   |   |   |   |   |   |   |
|   | Candidates side by side, worst lot of each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Fiber | Δn | Core d, µm | Nominal coil, dB | Worst-lot coil, dB | Top cutoff, avg ratio, nm | Top cutoff, high ratio, nm | Loss under 0.35? | Cutoff under 1480? |   |   |   |   |   |   |
|   | CC-80 Rev B | 0.0085 | 6.9 | 4.6468 | 36.7478 | 1429.33 | 1433.07 | No | Yes |   |   |   |   |   |   |
|   | HN-80-13 (catalog) | 0.0134 | 5.78 | 0.3903 | 0.4204 | 1494.18 | 1498.08 | No | No |   |   |   |   |   |   |
|   | Lower Δn | 0.011 | 6.3 | 0.2617 | 0.2874 | 1478.24 | 1482.11 | Yes | No guard |   |   |   |   |   |   |
|   | Selected: Rev C | 0.0111 | 6.25 | 0.268 | 0.2934 | 1473.12 | 1476.97 | Yes | Yes |   |   |   |   |   |   |
|   | Higher Δn | 0.0112 | 6.2 | 0.2746 | 0.3004 | 1467.87 | 1471.71 | Yes | Yes |   |   |   |   |   |   |
|   | Rev B and HN-80-13 are given the standard FVF tolerances around their nominal or sample values. "No guard" means it passes on the average ratio only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Limit line |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.01 | 0.35 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.013 | 0.35 |
|   | 2. Best core at each Δn |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Core diameter is the widest 0.05 µm step whose top lot stays within the cutoff limit. Green row = lowest worst-lot loss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | With cutoff guard (highest ratio) |   |   |   |   |   |   |   | No guard (average ratio) |   |   |   |   |   |
|   | Core Δn | Core d, µm | Top cutoff, avg ratio, nm | Top cutoff, high ratio, nm | Bend corner, dB | Splice corner, dB | Max attenuation, dB/km | Worst lot, dB |   | Core d, µm | Top cutoff, avg ratio, nm | Worst lot, dB |   |   |   |
|   | 0.01 | 6.55 | 1467.26 | 1471.1 | 0.8396 | 0.237 | 0.8 | 0.8396 |   | 6.6 | 1478.26 | 0.7134 |   |   |   |
|   | 0.0101 | 6.55 | 1474.26 | 1478.11 | 0.6447 | 0.2441 | 1.1 | 0.6447 |   | 6.55 | 1474.26 | 0.6447 |   |   |   |
|   | 0.0102 | 6.5 | 1470.12 | 1473.96 | 0.583 | 0.2494 | 1.1 | 0.583 |   | 6.5 | 1470.12 | 0.583 |   |   |   |
|   | 0.0103 | 6.45 | 1465.84 | 1469.67 | 0.5331 | 0.2549 | 1.1 | 0.5331 |   | 6.5 | 1477 | 0.4657 |   |   |   |
|   | 0.0104 | 6.45 | 1472.64 | 1476.49 | 0.4335 | 0.2569 | 1.1 | 0.4335 |   | 6.45 | 1472.64 | 0.4335 |   |   |   |
|   | 0.0105 | 6.4 | 1468.14 | 1471.98 | 0.408 | 0.2631 | 1.1 | 0.408 |   | 6.45 | 1479.4 | 0.3664 |   |   |   |
|   | 0.0106 | 6.4 | 1474.83 | 1478.68 | 0.3511 | 0.266 | 1.1 | 0.3511 |   | 6.4 | 1474.83 | 0.3511 |   |   |   |
|   | 0.0107 | 6.35 | 1470.12 | 1473.96 | 0.3396 | 0.2725 | 1.1 | 0.3396 |   | 6.35 | 1470.12 | 0.3396 |   |   |   |
|   | 0.0108 | 6.3 | 1465.28 | 1469.11 | 0.3311 | 0.2792 | 1.1 | 0.3311 |   | 6.35 | 1476.7 | 0.3078 |   |   |   |
|   | 0.0109 | 6.3 | 1471.78 | 1475.63 | 0.3043 | 0.2827 | 1.1 | 0.3043 |   | 6.3 | 1471.78 | 0.3043 |   |   |   |
|   | 0.011 | 6.25 | 1466.73 | 1470.57 | 0.3024 | 0.2896 | 1.1 | 0.3024 |   | 6.3 | 1478.24 | 0.2874 |   |   |   |
|   | 0.0111 | 6.25 | 1473.12 | 1476.97 | 0.2884 | 0.2934 | 1.1 | 0.2934 |   | 6.25 | 1473.12 | 0.2934 |   |   |   |
|   | 0.0112 | 6.2 | 1467.87 | 1471.71 | 0.2904 | 0.3004 | 1.1 | 0.3004 |   | 6.25 | 1479.48 | 0.2972 |   |   |   |
|   | 0.0113 | 6.2 | 1474.15 | 1478.01 | 0.2838 | 0.3043 | 1.1 | 0.3043 |   | 6.2 | 1474.15 | 0.3043 |   |   |   |
|   | 0.0114 | 6.15 | 1468.7 | 1472.54 | 0.288 | 0.3116 | 1.1 | 0.3116 |   | 6.15 | 1468.7 | 0.3116 |   |   |   |
|   | 0.0115 | 6.15 | 1474.88 | 1478.74 | 0.286 | 0.3156 | 1.1 | 0.3156 |   | 6.15 | 1474.88 | 0.3156 |   |   |   |
|   | 0.0116 | 6.1 | 1469.23 | 1473.07 | 0.2914 | 0.3229 | 1.1 | 0.3229 |   | 6.1 | 1469.23 | 0.3229 |   |   |   |
|   | 0.0117 | 6.1 | 1475.32 | 1479.17 | 0.292 | 0.327 | 1.1 | 0.327 |   | 6.1 | 1475.32 | 0.327 |   |   |   |
|   | 0.0118 | 6.05 | 1469.47 | 1473.31 | 0.2982 | 0.3344 | 1.1 | 0.3344 |   | 6.05 | 1469.47 | 0.3344 |   |   |   |
|   | 0.0119 | 6.05 | 1475.45 | 1479.31 | 0.3004 | 0.3385 | 1.1 | 0.3385 |   | 6.05 | 1475.45 | 0.3385 |   |   |   |
|   | 0.012 | 6 | 1469.41 | 1473.25 | 0.3071 | 0.3461 | 1.1 | 0.3461 |   | 6 | 1469.41 | 0.3461 |   |   |   |
|   | 0.0121 | 6 | 1475.3 | 1479.16 | 0.3101 | 0.3502 | 1.1 | 0.3502 |   | 6 | 1475.3 | 0.3502 |   |   |   |
|   | 0.0122 | 5.95 | 1469.07 | 1472.91 | 0.3171 | 0.3579 | 1.1 | 0.3579 |   | 5.95 | 1469.07 | 0.3579 |   |   |   |

… (23 more rows in the original file)

(1 chart on this sheet)

**Sheet: Model vs tests**

| Model against our test data |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Three things are fitted: one bend constant, the splice line and the cutoff ratio. MFD has no fit at all. The pilot coils were not used in any fit. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Mode field and cutoff, five lots |   |   |   |   |   |   |   |   |   |   |   |
| FVF lot | Δn | Core d, µm | MFD measured | MFD model | Error | Cutoff measured, nm | Ratio to LP11 theory | Cutoff model, nm | Error, nm |   |   |
| FV21-118-02 | 0.0072 | 7.52 | 8.69 | 8.67 | -0.0023 | 1366 | 0.9665 | 1364.29 | -1.7082 |   |   |
| FV24-031-01 | 0.0084 | 6.97 | 7.99 | 8.0141 | 0.003 | 1367 | 0.9637 | 1369.25 | 2.2521 |   |   |
| FV25-077-01 | 0.0086 | 6.88 | 7.92 | 7.9072 | -0.0016 | 1369 | 0.9646 | 1370.05 | 1.0483 |   |   |
| FV-SAMPLE-3306 | 0.0134 | 5.78 | 6.43 | 6.4176 | -0.0019 | 1435 | 0.9639 | 1437.09 | 2.0931 |   |   |
| FV-SAMPLE-3307 | 0.0161 | 5.22 | 5.82 | 5.8353 | 0.0026 | 1427 | 0.9678 | 1423.28 | -3.7209 |   |   |
|   |   |   |   |   |   | Average | 0.9653 |   |   |   |   |
|   |   |   |   |   |   | Highest | 0.9678 |   |   |   |   |
|   |   |   |   |   |   | Lowest | 0.9637 |   |   |   |   |
| 2. Splice loss, program 14 to G.657.A1 lead |   |   |   |   |   |   |   |   |   |   |   |
| Good joints only, averaged by lot. The two REDO joints (627 and 645) are left out. |   |   |   |   |   |   |   |   |   |   |   |
| FVF lot | MFD measured | Joints | Average, dB | Butt-joint mismatch, dB | Model, dB | Error, dB |   |   |   |   |   |
| FV21-118-02 | 8.69 | 10 | 0.0275 | 0.0626 | 0.0281 | 0.0006 |   |   |   |   |   |
| FV24-031-01 | 7.99 | 10 | 0.0531 | 0.1798 | 0.0541 | 0.001 |   |   |   |   |   |
| FV25-077-01 | 7.92 | 10 | 0.0585 | 0.1955 | 0.0576 | -0.0009 |   |   |   |   |   |
| FV-SAMPLE-3306 | 6.43 | 10 | 0.1822 | 0.7494 | 0.1802 | -0.002 |   |   |   |   |   |
| FV-SAMPLE-3307 | 5.82 | 10 | 0.263 | 1.1294 | 0.2643 | 0.0013 |   |   |   |   |   |
|   |   |   |   | Splice fit |   |   |   |   |   |   |   |
|   |   |   |   | Slope: share of the mismatch loss that remains |   |   | 0.2214 |   |   |   |   |
|   |   |   |   | Intercept, dB |   |   | 0.0143 |   |   |   |   |
|   |   |   |   | Joint-to-joint standard deviation, dB |   |   | 0.0157 |   |   |   |   |
| 3. Austin's mandrel tests |   |   |   |   |   |   |   |   |   |   |   |
| FVF lot | Mandrel OD, mm | Turns | Measured, dB | Model, dB | Model / measured | ln(meas/model) | d ln(loss)/dk |   |   | Perfect-fit line |   |
| FV21-118-02 | 25 | 500 | &lt;0.02 | 0.0039 | agrees (&lt;0.02) |   |   |   |   | 0.05 | 0.05 |
| FV21-118-02 | 20 | 500 | 0.19 | 0.1935 | 1.0183 | -0.0182 | -13.0676 |   |   | 5 | 5 |
| FV21-118-02 | 16 | 100 | 0.83 | 0.8616 | 1.0381 | -0.0373 | -10.553 |   |   |   |   |
| FV21-118-02 | 14 | 50 | 1.99 | 2.011 | 1.0105 | -0.0105 | -9.2958 |   |   |   |   |
| FV21-118-02 | 12 | 20 | 3.68 | 3.7173 | 1.0101 | -0.0101 | -8.0385 |   |   |   |   |
| FV24-031-01 | 16 | 500 | 0.13 | 0.1231 | 0.9466 | 0.0549 | -13.3749 |   |   |   |   |
| FV24-031-01 | 14 | 200 | 0.34 | 0.359 | 1.0558 | -0.0543 | -11.7685 |   |   |   |   |
| FV24-031-01 | 12 | 100 | 1.28 | 1.2959 | 1.0124 | -0.0124 | -10.1621 |   |   |   |   |
| FV24-031-01 | 10 | 20 | 1.88 | 1.8458 | 0.9818 | 0.0183 | -8.5557 |   |   |   |   |
| FV25-077-01 | 16 | 500 | 0.06 | 0.0612 | 1.0201 | -0.0199 | -13.928 |   |   |   |   |
| FV25-077-01 | 14 | 300 | 0.28 | 0.2923 | 1.044 | -0.043 | -12.2532 |   |   |   |   |
| FV25-077-01 | 12 | 100 | 0.79 | 0.7678 | 0.9719 | 0.0285 | -10.5784 |   |   |   |   |
| FV25-077-01 | 10 | 20 | 1.23 | 1.1936 | 0.9704 | 0.03 | -8.9035 |   |   |   |   |
| FV25-077-01 | 8 | 2 | 0.97 | 0.9096 | 0.9378 | 0.0643 | -7.2287 |   |   |   |   |
| FV-SAMPLE-3306 | 12 | 100 | &lt;0.02 | 0 | agrees (&lt;0.02) |   |   |   |   |   |   |
| FV-SAMPLE-3306 | 10 | 100 | &lt;0.02 | 0 | agrees (&lt;0.02) |   |   |   |   |   |   |
| FV-SAMPLE-3306 | 8 | 100 | &lt;0.02 | 0.0033 | agrees (&lt;0.02) |   |   |   |   |   |   |
| FV-SAMPLE-3307 | 10 | 100 | &lt;0.02 | 0 | agrees (&lt;0.02) |   |   |   |   |   |   |
| FV-SAMPLE-3307 | 8 | 100 | &lt;0.02 | 0 | agrees (&lt;0.02) |   |   |   |   |   |   |
| Readable tests |   |   | 13 |   |   |   |   |   |   |   |   |
| Largest model error on a readable test |   |   | 0.0622 |   |   |   |   |   |   |   |   |
| RMS error |   |   | 0.0356 |   |   |   |   |   |   |   |   |
| k used (Model sheet) |   |   | 1.278 |   |   |   |   |   |   |   |   |
| k that fits best, live |   |   | 1.2783 |   |   |   |   |   |   |   |   |
| Standard error of k |   |   | 0.001 |   |   |   |   |   |   |   |   |
| 4. Finished coils |   |   |   |   |   |   |   |   |   |   |   |
| None of these coils were used in a fit. Attenuation is the measured value for the lot. |   |   |   |   |   |   |   |   |   |   |   |
| Coil | Barrel, mm | FVF lot | Bends, dB | Two splices, dB | Fiber, dB | Model total, dB | Measured, dB | Model − measured, dB | Error |   |   |
| H20-0187 | 20 | FV25-077-01 | 0.0008 | 0.1165 | 0.0221 | 0.1393 | 0.15 | -0.0107 | -0.0713 |   |   |
| H20-0188 | 20 | FV25-077-01 | 0.0008 | 0.1165 | 0.0221 | 0.1393 | 0.14 | -0.0007 | -0.0049 |   |   |
| H12-P01 | 12 | FV25-077-01 | 3.2394 | 0.1165 | 0.0135 | 3.3693 | 3.2 | 0.1693 | 0.0529 |   |   |
| H12-P02 | 12 | FV25-077-01 | 3.2394 | 0.1165 | 0.0135 | 3.3693 | 3.43 | -0.0607 | -0.0177 |   |   |
| H12-P03 | 12 | FV25-077-01 | 3.2394 | 0.1165 | 0.0135 | 3.3693 | 3.35 | 0.0193 | 0.0058 |   |   |
| H12-P04 | 12 | FV-SAMPLE-3306 | 0 | 0.3633 | 0.0184 | 0.3817 | 0.38 | 0.0017 | 0.0046 |   |   |

… (2 more rows in the original file)

(2 charts on this sheet)

**Sheet: Form entries**

| Form FVF-F-014 line by line |   |   |   |   |
|---|---|---|---|---|
| Column C is what the form for release says. Column E gives the same lines for whatever is in the Calculator. |   |   |   |   |
| Line | Item | Rev C form entry | Basis | For the Calculator entry |
| 1  Customer and fiber |   |   |   |   |
| 1a | Customer | Crow Creek Borehole Seismic LLC, Cheyenne, WY | As on the Rev B form | same |
| 1b | Engineering contact (name, email) | Jin Herrera, jherrera@crowcreekseismic.com | Stephanie Bishop, 2026-08-18 | same |
| 1c | Customer fiber name and revision | CC-80 Rev C | Stephanie Bishop, 2026-08-18 | same |
| 1d | Replaces (name, revision) | CC-80 Rev B | Previous revision. Rev B is still the lower-loss fiber for the 20 mm standard sonde. | same |
| 1e | Application and smallest service bend | Wound sensing coil, slim borehole sonde. 12 mm barrel, smallest bend radius 6.08 mm to fiber center. Service -20 to 125 °C. | CCB-DWG-0412 winding table and note 7 | same |
| 2  Core and index profile |   |   |   |   |
| 2a | Profile type | Step index, matched clad | Only profile FVF makes (FVF-CAP-26 section 1) | same |
| 2b | Core material / cladding material | GeO2-doped silica / undoped silica | FVF-CAP-26 section 1 | same |
| 2c | Core Δn, nominal and tolerance | 0.0111 ± 0.0005 | Core choice sheet. FVF standard tolerance. | 0.0111 ± 0.0005 |
| 2d | Core diameter in fiber, nominal and tolerance (µm) | 6.25 ± 0.12 | Core choice sheet. FVF standard tolerance. | 6.25 ± 0.12 |
| 2e | NA, nominal (calculated) | 0.179 | √(n\_core² − n\_clad²), n\_clad = 1.4440 | 0.179 |
| 2f | Core V number at operating wavelength, nominal | 2.27 | π·d·NA/λ at 1550.12 nm | 2.27 |
| 3  Optical windows |   |   |   |   |
| 3a | Operating wavelength (nm) | 1550.12 | CCB-DWG-0412 note 5 | same |
| 3b | MFD at 1550 nm, Petermann II: nominal, min, max (µm) | 7.02 nominal, 6.85 min, 7.20 max | Range over the whole tolerance box, plus 0.3 % for the largest model error seen, rounded outward | 7.02 nominal, 6.85 min, 7.20 max |
| 3c | Fiber cutoff, 2 m: nominal, min, max (nm) | 1414 nominal, 1350 min, 1480 max | Max is the drawing limit; the top lot is predicted at 1473, 1477 with the highest ratio. Min is the bottom lot with the lowest ratio, rounded down. | 1414 nominal, 1350 min, 1480 max |
| 3d | Attenuation at 1550 nm, max (dB/km) | 1.1 | FVF guarantee for Δn 0.0100 to 0.0140 | 1.1 |
| 4  Bend acceptance test |   |   |   |   |
| 4a | Mandrel OD (mm) and number of turns | 10 mm, 100 turns | On a 12 mm mandrel even the worst lot reads about 0.01 dB, under the 0.02 dB floor. 10 mm gives a readable figure. | 10 mm, 100 turns |
| 4b | Max added loss at 1550 nm (dB) | 0.20 | Worst allowed lot predicted at 0.157 dB. Plus 7 % for model error (largest seen is 6 %) and 0.02 dB test floor, rounded up to the next 0.05. A fiber right at this limit adds about 0.05 dB of bend loss to a coil. | 0.20 |
| 5  Glass and coating |   |   |   |   |
| 5a | Cladding diameter (µm) | 80 ± 1 | Unchanged from Rev B | same |
| 5b | Cladding non-circularity, max (%) | 1.0 | Unchanged from Rev B | same |
| 5c | Core/clad concentricity error, max (µm) | 0.5 | Unchanged from Rev B | same |
| 5d | Coating type and OD (µm) | High-temperature dual acrylate (150 °C), 165 ± 5 | Unchanged from Rev B. Standard acrylate stops at 85 °C; service goes to 125 °C. | same |
| 5e | Proof test (kpsi) | 200 | Unchanged from Rev B | same |
| 6  Preform |   |   |   |   |
| 6a | Finished preform OD (mm) | 20.0 | FVF-CAP-26 section 6 | same |
| 6b | Core diameter in finished preform (mm) | 1.5625 | 6.25 / 80 × 20.0 | 1.5625 |
| 6c | Core/clad diameter ratio | 0.078125 | 6.25 / 80 | 0.078125 |
| 7  Order |   |   |   |   |
| 7a | Total length and minimum piece length | 6 km total, 1 km minimum piece | Stephanie Bishop, 2026-08-18. One preform yields up to 9 km. | same |
| 7b | Needed by | 2026-10-09 | Stephanie Bishop, 2026-08-18. Slot 2026-08-24 plus six weeks is 2026-10-05. | same |
| 7c | Released by / date | Left blank for signature | Stephanie Bishop signs | same |
| 8  Target index profile |   |   |   |   |
| 8 | Plot of Δn against radius | Step of 0.0111, core edge at r = 3.125 µm | Drawn on the form | redraw |

**Sheet: Model**

| Model: constants, equations and sources |   |   |   |
|---|---|---|---|
| Every sheet reads these cells. The three fitted items come from our own data on "Model vs tests". |   |   |   |
| Quantity | Value | Unit | Where it comes from |
| Undoped silica index at 1550 nm | 1.444 |   | FVF-CAP-26 section 3 |
| Operating wavelength | 1.5501 | µm | CCB-DWG-0412 note 5 |
| Bend radius multiplier k (elasto-optic) | 1.278 |   | Fitted to the 13 readable mandrel tests. Textbook value for silica is about 1.28. Live best fit is on "Model vs tests". |
| Bend loss amplitude factor | 1 |   | Left at 1: the textbook formula already matches the tests without scaling |
| Lead fiber MFD at 1550 nm | 9.8 | µm | G.657.A1 reel average, test data "Fiber lots" note |
| Splice loss with no MFD mismatch | 0.0143 | dB | Intercept of the program 14 fit |
| Share of the butt-joint mismatch loss that remains | 0.2214 |   | Slope of the program 14 fit. The 4 s taper arc removes the rest. |
| 2 m cutoff / theoretical LP11 cutoff, average | 0.9653 |   | Average of five lots |
| highest of five lots | 0.9678 |   | Used to guard the 1480 nm limit |
| lowest of five lots | 0.9637 |   | Used for the low end of the cutoff window |
| Coil loss limit, lead to lead | 0.35 | dB | CCB-DWG-0412 note 5 |
| 2 m cutoff limit, every lot | 1480 | nm | CCB-DWG-0412 note 6 |
| Fiber length per coil | 24.52 | m | CCB-DWG-0412 winding table |
| Fiber coating radius | 0.0825 | mm | Half of 165 µm. Mandrel bend radius = OD/2 + this. |
| Δn tolerance, lot to lot | 0.0005 |   | FVF-CAP-26 section 2 |
| Core diameter tolerance, lot to lot | 0.12 | µm | FVF-CAP-26 section 2, 80 µm cladding |
| Cladding diameter | 80 | µm | FVF-CAP-26, Rev B |
| Finished preform OD | 20 | mm | FVF-CAP-26 section 6 |
| Blue = typed input. Black = calculated. |   |   |   |
| Winding (CCB-DWG-0412) |   |   |   |
| Layer | Turns | Radius, mm |   |
| Layer 1 | 155 | 6.083 |   |
| Layer 2 | 155 | 6.224 |   |
| Layer 3 | 155 | 6.365 |   |
| Layer 4 | 155 | 6.507 |   |
| Guaranteed attenuation at 1550 nm (FVF-CAP-26 section 4) |   |   |   |
| Nominal core Δn up to and including | Max, dB/km |   |   |
| 0.01 | 0.8 |   |   |
| 0.014 | 1.1 |   |   |
| 0.018 | 1.6 |   |   |
| Above 0.0180, FVF quotes case by case, so no figure is assumed. The Calculator needs a typed value there. |   |   |   |
| Equations |   |   |   |
| Mode | V = π·d·NA/λ, NA = √(n\_core² − n\_clad²). LP01 eigenvalue: U·J1(U)/J0(U) = W·K1(W)/K0(W), U² + W² = V². Solved by three Newton steps from W = 1.1428·V − 0.996. |   |   |
| Mode field diameter | Petermann II for a step core, exact closed form: MFD = d·√2·J1(U) / (W·J0(U)). |   |   |
| 2 m cutoff | Theoretical LP11 cutoff π·d·NA/2.405, times the measured ratio above. |   |   |
| Bend loss | Marcuse, infinite cladding: 2α = √π·κ²·exp(−2γ³·kR/(3β²)) / (2·γ^1.5·V²·√(kR)·K1(W)²), with κ = U/a, γ = W/a. dB = 4.343·2α·length. Summed layer by layer at the drawing radii. |   |   |
| Splice loss | Average joint = intercept + slope × 20·log10((m1² + m2²)/(2·m1·m2)), m1 = coil fiber MFD, m2 = lead MFD. Two joints per coil. Redone joints are excluded because they never ship. |   |   |
| Fiber loss | Guaranteed maximum attenuation × 24.52 m. Measured lots run lower. |   |   |
| Limits of the model | Room-temperature data only. Bend data cover 8 to 20 mm mandrels and Δn 0.0072 to 0.0086; the two higher-Δn samples read below the 0.02 dB floor, which agrees with the model but does not test it. |   |   |

**Sheet: Engine**

| Engine: one row per fiber evaluated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All other sheets read from here. Nothing to type on this sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Used by | Δn | Core d, µm | NA | V | W start | W step 1 | W step 2 | W step 3 | U | β, 1/µm | MFD, µm | 2 m cutoff, nm | Bend prefactor | Bend exponent, 1/µm | Layer 1, dB |
| Measured lots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot FV21-118-02 | 0.0072 | 7.52 | 0.1439 | 2.1928 | 1.5099 | 1.5111 | 1.5111 | 1.5111 | 1.5889 | 5.8668 | 8.67 | 1364.29 | 7.5284 | 0.0013 | 28.7871 |
| Lot FV24-031-01 | 0.0084 | 6.97 | 0.1558 | 2.2007 | 1.519 | 1.5202 | 1.5202 | 1.5202 | 1.5913 | 5.8693 | 8.0141 | 1369.25 | 7.9202 | 0.0016 | 2.0067 |
| Lot FV25-077-01 | 0.0086 | 6.88 | 0.1579 | 2.202 | 1.5205 | 1.5217 | 1.5217 | 1.5217 | 1.5916 | 5.8697 | 7.9072 | 1370.05 | 7.9882 | 0.0017 | 1.1889 |
| Lot FV-SAMPLE-3306 | 0.0134 | 5.78 | 0.1972 | 2.3098 | 1.6436 | 1.6446 | 1.6446 | 1.6446 | 1.6218 | 5.8806 | 6.4176 | 1437.09 | 10.3558 | 0.0036 | 0 |
| Lot FV-SAMPLE-3307 | 0.0161 | 5.22 | 0.2162 | 2.2876 | 1.6182 | 1.6193 | 1.6193 | 1.6193 | 1.6158 | 5.8858 | 5.8353 | 1423.28 | 10.5165 | 0.0046 | 0 |
| Rev C selected design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev C: Δn nominal, core nominal | 0.0111 | 6.25 | 0.1794 | 2.2723 | 1.6007 | 1.6019 | 1.6019 | 1.6019 | 1.6116 | 5.8754 | 7.0202 | 1413.75 | 9.3783 | 0.0026 | 0.001 |
| Rev C: Δn nominal, core low | 0.0111 | 6.13 | 0.1794 | 2.2286 | 1.5509 | 1.5521 | 1.5521 | 1.5521 | 1.5993 | 5.8749 | 6.9828 | 1386.61 | 8.831 | 0.0025 | 0.002 |
| Rev C: Δn nominal, core high | 0.0111 | 6.37 | 0.1794 | 2.3159 | 1.6506 | 1.6516 | 1.6516 | 1.6516 | 1.6234 | 5.876 | 7.0596 | 1440.9 | 9.9616 | 0.0027 | 0.0005 |
| Rev C: Δn low, core nominal | 0.0106 | 6.25 | 0.1753 | 2.2203 | 1.5414 | 1.5426 | 1.5426 | 1.5426 | 1.5969 | 5.8738 | 7.1392 | 1381.43 | 8.63 | 0.0023 | 0.0083 |
| Rev C: Δn low, core low | 0.0106 | 6.13 | 0.1753 | 2.1777 | 1.4926 | 1.4939 | 1.4939 | 1.4939 | 1.5845 | 5.8733 | 7.1044 | 1354.9 | 8.1395 | 0.0022 | 0.0153 |
| Rev C: Δn low, core high | 0.0106 | 6.37 | 0.1753 | 2.2629 | 1.5901 | 1.5912 | 1.5912 | 1.5912 | 1.609 | 5.8743 | 7.1761 | 1407.95 | 9.1518 | 0.0024 | 0.0045 |
| Rev C: Δn high, core nominal | 0.0116 | 6.25 | 0.1834 | 2.3231 | 1.6588 | 1.6598 | 1.6598 | 1.6598 | 1.6253 | 5.8771 | 6.9117 | 1445.37 | 10.1732 | 0.0029 | 0.0001 |
| Rev C: Δn high, core low | 0.0116 | 6.13 | 0.1834 | 2.2785 | 1.6078 | 1.609 | 1.609 | 1.609 | 1.6133 | 5.8765 | 6.872 | 1417.62 | 9.5642 | 0.0028 | 0.0002 |
| Rev C: Δn high, core high | 0.0116 | 6.37 | 0.1834 | 2.3677 | 1.7098 | 1.7105 | 1.7105 | 1.7105 | 1.6371 | 5.8776 | 6.9532 | 1473.12 | 10.8235 | 0.003 | 0.0001 |
| Calculator entry |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calculator: Δn nominal, core nominal | 0.0111 | 6.25 | 0.1794 | 2.2723 | 1.6007 | 1.6019 | 1.6019 | 1.6019 | 1.6116 | 5.8754 | 7.0202 | 1413.75 | 9.3783 | 0.0026 | 0.001 |
| Calculator: Δn nominal, core low | 0.0111 | 6.13 | 0.1794 | 2.2286 | 1.5509 | 1.5521 | 1.5521 | 1.5521 | 1.5993 | 5.8749 | 6.9828 | 1386.61 | 8.831 | 0.0025 | 0.002 |
| Calculator: Δn nominal, core high | 0.0111 | 6.37 | 0.1794 | 2.3159 | 1.6506 | 1.6516 | 1.6516 | 1.6516 | 1.6234 | 5.876 | 7.0596 | 1440.9 | 9.9616 | 0.0027 | 0.0005 |
| Calculator: Δn low, core nominal | 0.0106 | 6.25 | 0.1753 | 2.2203 | 1.5414 | 1.5426 | 1.5426 | 1.5426 | 1.5969 | 5.8738 | 7.1392 | 1381.43 | 8.63 | 0.0023 | 0.0083 |
| Calculator: Δn low, core low | 0.0106 | 6.13 | 0.1753 | 2.1777 | 1.4926 | 1.4939 | 1.4939 | 1.4939 | 1.5845 | 5.8733 | 7.1044 | 1354.9 | 8.1395 | 0.0022 | 0.0153 |
| Calculator: Δn low, core high | 0.0106 | 6.37 | 0.1753 | 2.2629 | 1.5901 | 1.5912 | 1.5912 | 1.5912 | 1.609 | 5.8743 | 7.1761 | 1407.95 | 9.1518 | 0.0024 | 0.0045 |
| Calculator: Δn high, core nominal | 0.0116 | 6.25 | 0.1834 | 2.3231 | 1.6588 | 1.6598 | 1.6598 | 1.6598 | 1.6253 | 5.8771 | 6.9117 | 1445.37 | 10.1732 | 0.0029 | 0.0001 |
| Calculator: Δn high, core low | 0.0116 | 6.13 | 0.1834 | 2.2785 | 1.6078 | 1.609 | 1.609 | 1.609 | 1.6133 | 5.8765 | 6.872 | 1417.62 | 9.5642 | 0.0028 | 0.0002 |
| Calculator: Δn high, core high | 0.0116 | 6.37 | 0.1834 | 2.3677 | 1.7098 | 1.7105 | 1.7105 | 1.7105 | 1.6371 | 5.8776 | 6.9532 | 1473.12 | 10.8235 | 0.003 | 0.0001 |
| Named candidates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CC-80 Rev B: nominal | 0.0085 | 6.9 | 0.1569 | 2.1942 | 1.5116 | 1.5128 | 1.5128 | 1.5128 | 1.5894 | 5.8694 | 7.9512 | 1365.2 | 7.8778 | 0.0016 | 1.6423 |
| CC-80 Rev B: low, low | 0.008 | 6.78 | 0.1522 | 2.0915 | 1.3942 | 1.3952 | 1.3952 | 1.3952 | 1.5581 | 5.8675 | 8.1091 | 1301.29 | 6.743 | 0.0013 | 12.5464 |
| CC-80 Rev B: high, low | 0.009 | 6.78 | 0.1615 | 2.2188 | 1.5396 | 1.5408 | 1.5408 | 1.5408 | 1.5965 | 5.8707 | 7.7485 | 1380.47 | 8.2654 | 0.0018 | 0.4095 |
| CC-80 Rev B: low, high | 0.008 | 7.02 | 0.1522 | 2.1655 | 1.4788 | 1.48 | 1.48 | 1.48 | 1.5809 | 5.8682 | 8.1705 | 1347.36 | 7.4599 | 0.0015 | 6.3138 |
| CC-80 Rev B: high, high | 0.009 | 7.02 | 0.1615 | 2.2973 | 1.6294 | 1.6304 | 1.6304 | 1.6304 | 1.6184 | 5.8714 | 7.824 | 1429.33 | 9.2109 | 0.0019 | 0.1769 |
| HN-80-13 (catalog): nominal | 0.0134 | 5.78 | 0.1972 | 2.3098 | 1.6436 | 1.6446 | 1.6446 | 1.6446 | 1.6218 | 5.8806 | 6.4176 | 1437.09 | 10.3558 | 0.0036 | 0 |
| HN-80-13 (catalog): low, low | 0.0129 | 5.66 | 0.1934 | 2.219 | 1.5399 | 1.5411 | 1.5411 | 1.5411 | 1.5966 | 5.8783 | 6.468 | 1380.63 | 9.0501 | 0.0031 | 0 |
| HN-80-13 (catalog): high, low | 0.0139 | 5.66 | 0.2008 | 2.3038 | 1.6368 | 1.6379 | 1.6379 | 1.6379 | 1.6202 | 5.8816 | 6.2957 | 1433.4 | 10.3658 | 0.0037 | 0 |
| HN-80-13 (catalog): low, high | 0.0129 | 5.9 | 0.1934 | 2.3131 | 1.6474 | 1.6485 | 1.6485 | 1.6485 | 1.6227 | 5.8797 | 6.5442 | 1439.18 | 10.305 | 0.0034 | 0 |
| HN-80-13 (catalog): high, high | 0.0139 | 5.9 | 0.2008 | 2.4015 | 1.7485 | 1.749 | 1.749 | 1.749 | 1.6457 | 5.883 | 6.3792 | 1494.18 | 11.8733 | 0.004 | 0 |
| Lower Δn: nominal | 0.011 | 6.3 | 0.1786 | 2.2801 | 1.6096 | 1.6108 | 1.6108 | 1.6108 | 1.6137 | 5.8753 | 7.0591 | 1418.61 | 9.4583 | 0.0026 | 0.0012 |
| Lower Δn: low, low | 0.0105 | 6.18 | 0.1745 | 2.185 | 1.501 | 1.5023 | 1.5023 | 1.5023 | 1.5867 | 5.8732 | 7.1441 | 1359.47 | 8.2023 | 0.0022 | 0.0175 |
| Lower Δn: high, low | 0.0115 | 6.18 | 0.1826 | 2.2871 | 1.6177 | 1.6188 | 1.6188 | 1.6188 | 1.6156 | 5.8764 | 6.9095 | 1422.98 | 9.6579 | 0.0028 | 0.0003 |
| Lower Δn: low, high | 0.0105 | 6.42 | 0.1745 | 2.2699 | 1.598 | 1.5992 | 1.5992 | 1.5992 | 1.6109 | 5.8742 | 7.2166 | 1412.27 | 9.218 | 0.0024 | 0.0053 |
| Lower Δn: high, high | 0.0115 | 6.42 | 0.1826 | 2.3759 | 1.7192 | 1.7199 | 1.7199 | 1.7199 | 1.6392 | 5.8775 | 6.9914 | 1478.24 | 10.9245 | 0.003 | 0.0001 |
| Selected: Rev C: nominal | 0.0111 | 6.25 | 0.1794 | 2.2723 | 1.6007 | 1.6019 | 1.6019 | 1.6019 | 1.6116 | 5.8754 | 7.0202 | 1413.75 | 9.3783 | 0.0026 | 0.001 |
| Selected: Rev C: low, low | 0.0106 | 6.13 | 0.1753 | 2.1777 | 1.4926 | 1.4939 | 1.4939 | 1.4939 | 1.5845 | 5.8733 | 7.1044 | 1354.9 | 8.1395 | 0.0022 | 0.0153 |
| Selected: Rev C: high, low | 0.0116 | 6.13 | 0.1834 | 2.2785 | 1.6078 | 1.609 | 1.609 | 1.609 | 1.6133 | 5.8765 | 6.872 | 1417.62 | 9.5642 | 0.0028 | 0.0002 |
| Selected: Rev C: low, high | 0.0106 | 6.37 | 0.1753 | 2.2629 | 1.5901 | 1.5912 | 1.5912 | 1.5912 | 1.609 | 5.8743 | 7.1761 | 1407.95 | 9.1518 | 0.0024 | 0.0045 |
| Selected: Rev C: high, high | 0.0116 | 6.37 | 0.1834 | 2.3677 | 1.7098 | 1.7105 | 1.7105 | 1.7105 | 1.6371 | 5.8776 | 6.9532 | 1473.12 | 10.8235 | 0.003 | 0.0001 |
| Higher Δn: nominal | 0.0112 | 6.2 | 0.1802 | 2.2642 | 1.5916 | 1.5928 | 1.5928 | 1.5928 | 1.6093 | 5.8756 | 6.9817 | 1408.77 | 9.2961 | 0.0026 | 0.0009 |
| Higher Δn: low, low | 0.0107 | 6.08 | 0.1761 | 2.1701 | 1.484 | 1.4852 | 1.4852 | 1.4852 | 1.5823 | 5.8734 | 7.0651 | 1350.2 | 8.0747 | 0.0023 | 0.0134 |
| Higher Δn: high, low | 0.0117 | 6.08 | 0.1842 | 2.2696 | 1.5977 | 1.5989 | 1.5989 | 1.5989 | 1.6108 | 5.8766 | 6.8349 | 1412.13 | 9.4688 | 0.0028 | 0.0002 |
| Higher Δn: low, high | 0.0107 | 6.32 | 0.1761 | 2.2558 | 1.5819 | 1.5831 | 1.5831 | 1.5831 | 1.607 | 5.8744 | 7.1361 | 1403.5 | 9.0833 | 0.0024 | 0.0038 |
| Higher Δn: high, high | 0.0117 | 6.32 | 0.1842 | 2.3592 | 1.7001 | 1.7009 | 1.7009 | 1.7009 | 1.6349 | 5.8777 | 6.9154 | 1467.87 | 10.7202 | 0.003 | 0 |
| Sensitivity cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| k lower by 1 %: low, low | 0.0106 | 6.13 | 0.1753 | 2.1777 | 1.4926 | 1.4939 | 1.4939 | 1.4939 | 1.5845 | 5.8733 | 7.1044 | 1354.9 | 8.1395 | 0.0022 | 0.0182 |
| k lower by 1 %: high, low | 0.0116 | 6.13 | 0.1834 | 2.2785 | 1.6078 | 1.609 | 1.609 | 1.609 | 1.6133 | 5.8765 | 6.872 | 1417.62 | 9.5642 | 0.0028 | 0.0003 |
| Two-parameter bend fit (k 1.2843, amplitude 1.068): low, low | 0.0106 | 6.13 | 0.1753 | 2.1777 | 1.4926 | 1.4939 | 1.4939 | 1.4939 | 1.5845 | 5.8733 | 7.1044 | 1354.9 | 8.693 | 0.0022 | 0.0149 |
| Two-parameter bend fit (k 1.2843, amplitude 1.068): high, low | 0.0116 | 6.13 | 0.1834 | 2.2785 | 1.6078 | 1.609 | 1.609 | 1.609 | 1.6133 | 5.8765 | 6.872 | 1417.62 | 10.2146 | 0.0028 | 0.0002 |

… (395 more rows and more columns in the original file)

**Sheet: Data**

| Test data used in this workbook |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied unchanged from CC-80\_fiber\_test\_data.xlsx (Austin's file). Grey columns are added here. |   |   |   |   |   |   |   |   |   |   |   |
| Fiber lots |   |   |   |   |   |   |   |   |   |   |   |
| Fiber | FVF lot | Received | Length (m) | Delta-n (ESI) | Core dia ESI (um) | NA | Clad dia (um) | Coating OD (um) | MFD 1550 (um) | Fiber cutoff, 2 m (nm) | Atten 1550 (dB/km) |
| CC-80-A | FV21-118-02 | 2021-06-14 | 4180 | 0.0072 | 7.52 | 0.1439 | 80.1 | 165 | 8.69 | 1366 | 0.47 |
| CC-80-B | FV24-031-01 | 2024-04-22 | 5260 | 0.0084 | 6.97 | 0.1558 | 79.9 | 166 | 7.99 | 1367 | 0.54 |
| CC-80-B | FV25-077-01 | 2025-09-09 | 5010 | 0.0086 | 6.88 | 0.1579 | 80.2 | 165 | 7.92 | 1369 | 0.55 |
| HN-80-13 | FV-SAMPLE-3306 | 2026-05-19 | 500 | 0.0134 | 5.78 | 0.1972 | 80 | 165 | 6.43 | 1435 | 0.75 |
| HN-80-16 | FV-SAMPLE-3307 | 2026-05-19 | 500 | 0.0161 | 5.22 | 0.2162 | 80.1 | 164 | 5.82 | 1427 | 0.89 |
| Mandrel bend tests |   |   |   |   |   |   |   |   |   |   |   |
| Date | Fiber | FVF lot | Mandrel OD (mm) | Turns | Added loss (dB) | By | Remark |   |   |   |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 25 | 500 | &lt;0.02 | RS | wound in 3 layers with slip paper, barrel too short |   |   |   |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 20 | 500 | 0.19 | RS |   |   |   |   |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 16 | 100 | 0.83 | RS |   |   |   |   |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 14 | 50 | 1.99 | RS |   |   |   |   |   |
| 2021-07-08 | CC-80-A | FV21-118-02 | 12 | 20 | 3.68 | RS |   |   |   |   |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 16 | 500 | 0.13 | AR |   |   |   |   |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 14 | 200 | 0.34 | AR |   |   |   |   |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 12 | 100 | 1.28 | AR |   |   |   |   |   |
| 2024-05-02 | CC-80-B | FV24-031-01 | 10 | 20 | 1.88 | AR |   |   |   |   |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 16 | 500 | 0.06 | AR |   |   |   |   |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 14 | 300 | 0.28 | AR |   |   |   |   |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 12 | 100 | 0.79 | AR |   |   |   |   |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 10 | 20 | 1.23 | AR |   |   |   |   |   |
| 2026-06-03 | CC-80-B | FV25-077-01 | 8 | 2 | 0.97 | AR | fiber recut after test |   |   |   |   |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 12 | 100 | &lt;0.02 | AR |   |   |   |   |   |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 10 | 100 | &lt;0.02 | AR |   |   |   |   |   |
| 2026-06-04 | HN-80-13 | FV-SAMPLE-3306 | 8 | 100 | &lt;0.02 | AR |   |   |   |   |   |
| 2026-06-04 | HN-80-16 | FV-SAMPLE-3307 | 10 | 100 | &lt;0.02 | AR |   |   |   |   |   |
| 2026-06-04 | HN-80-16 | FV-SAMPLE-3307 | 8 | 100 | &lt;0.02 | AR |   |   |   |   |   |
| Finished coils |   |   |   |   |   |   |   |   |   |   |   |
| Coil S/N | Winding drawing | Barrel OD (mm) | Fiber | FVF lot | Wound | Insertion loss (dB) | Remark |   |   |   |   |
| H20-0187 | CCB-DWG-0388 | 20 | CC-80-B | FV25-077-01 | 2026-03-11 | 0.15 | Standard sonde, shipped |   |   |   |   |
| H20-0188 | CCB-DWG-0388 | 20 | CC-80-B | FV25-077-01 | 2026-03-11 | 0.14 | Standard sonde, shipped |   |   |   |   |
| H12-P01 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-14 | 3.2 | Slim pilot |   |   |   |   |
| H12-P02 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-14 | 3.43 | Slim pilot |   |   |   |   |
| H12-P03 | CCB-DWG-0412 | 12 | CC-80-B | FV25-077-01 | 2026-07-15 | 3.35 | Slim pilot |   |   |   |   |
| H12-P04 | CCB-DWG-0412 | 12 | HN-80-13 | FV-SAMPLE-3306 | 2026-07-22 | 0.38 | Slim pilot, catalog fiber |   |   |   |   |
| H12-P05 | CCB-DWG-0412 | 12 | HN-80-13 | FV-SAMPLE-3306 | 2026-07-22 | 0.39 | Slim pilot, catalog fiber |   |   |   |   |
| Splice log, program 14 |   |   |   |   |   |   |   |   |   |   |   |
| Splice no. | Date | Coil fiber | FVF lot | Loss (dB) | Status | Remark | Squared deviation from lot mean, OK joints |   |   |   |   |
| 611 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.031 | OK |   | 0 |   |   |   |   |
| 612 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.032 | OK |   | 0 |   |   |   |   |
| 613 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.023 | OK |   | 0 |   |   |   |   |
| 614 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.023 | OK |   | 0 |   |   |   |   |
| 615 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.038 | OK |   | 0.0001 |   |   |   |   |
| 616 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.033 | OK |   | 0 |   |   |   |   |
| 617 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.038 | OK |   | 0.0001 |   |   |   |   |
| 618 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.012 | OK |   | 0.0002 |   |   |   |   |
| 619 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.025 | OK |   | 0 |   |   |   |   |
| 620 | 2026-06-08 | CC-80-A | FV21-118-02 | 0.02 | OK |   | 0.0001 |   |   |   |   |
| 621 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.049 | OK |   | 0 |   |   |   |   |
| 622 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.06 | OK |   | 0 |   |   |   |   |
| 623 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.042 | OK |   | 0.0001 |   |   |   |   |
| 624 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.072 | OK |   | 0.0004 |   |   |   |   |
| 625 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.032 | OK |   | 0.0004 |   |   |   |   |
| 626 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.068 | OK |   | 0.0002 |   |   |   |   |
| 627 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.214 | REDO | bad cleave, 80 um side, 1.8 deg | 0 |   |   |   |   |
| 628 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.051 | OK | redo of 627 | 0 |   |   |   |   |
| 629 | 2026-06-08 | CC-80-B | FV24-031-01 | 0.049 | OK |   | 0 |   |   |   |   |

… (33 more rows in the original file)

## FVF-F-014\_CC-80\_RevC\_fiber\_request.docx

[Open the file](output/FVF-F-014_CC-80_RevC_fiber_request.docx) · Word document, 120 KB

**Farmington Valley Fiber Works**

**Custom Single-Mode Fiber Request**

Form FVF-F-014, rev 5. Conventions, tolerances and test options are in capability sheet FVF-CAP-26. Send the completed form to orders@farmingtonvalleyfiber.com. FVF quotes and draws from this form alone, so every line needs an entry.

| **1 Customer and fiber** |                                       |                                                                                                                             |
|--------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| 1a                       | Customer                              | Crow Creek Borehole Seismic LLC, Cheyenne, WY                                                                               |
| 1b                       | Engineering contact (name, email)     | Jin Herrera, jherrera@crowcreekseismic.com                                                                                  |
| 1c                       | Customer fiber name and revision      | CC-80 Rev C                                                                                                                 |
| 1d                       | Replaces (name, revision)             | CC-80 Rev B                                                                                                                 |
| 1e                       | Application and smallest service bend | Wound sensing coil, slim borehole sonde. 12 mm barrel, smallest bend radius 6.08 mm to fiber center. Service -20 to 125 °C. |

| **2 Core and index profile** |                                                    |                                    |
|------------------------------|----------------------------------------------------|------------------------------------|
| 2a                           | Profile type                                       | Step index, matched clad           |
| 2b                           | Core material / cladding material                  | GeO2-doped silica / undoped silica |
| 2c                           | Core Δn, nominal and tolerance                     | 0.0111 ± 0.0005                    |
| 2d                           | Core diameter in fiber, nominal and tolerance (µm) | 6.25 ± 0.12                        |
| 2e                           | NA, nominal (calculated)                           | 0.179                              |
| 2f                           | Core V number at operating wavelength, nominal     | 2.27                               |

| **3 Optical windows** |                                                      |                                  |
|-----------------------|------------------------------------------------------|----------------------------------|
| 3a                    | Operating wavelength (nm)                            | 1550.12                          |
| 3b                    | MFD at 1550 nm, Petermann II: nominal, min, max (µm) | 7.02 nominal, 6.85 min, 7.20 max |
| 3c                    | Fiber cutoff, 2 m: nominal, min, max (nm)            | 1414 nominal, 1350 min, 1480 max |
| 3d                    | Attenuation at 1550 nm, max (dB/km)                  | 1.1                              |

| **4 Bend acceptance test (one per lot)** |                                     |                  |
|------------------------------------------|-------------------------------------|------------------|
| 4a                                       | Mandrel OD (mm) and number of turns | 10 mm, 100 turns |
| 4b                                       | Max added loss at 1550 nm (dB)      | 0.20             |

| **5 Glass and coating** |                                         |                                                  |
|-------------------------|-----------------------------------------|--------------------------------------------------|
| 5a                      | Cladding diameter (µm)                  | 80 ± 1                                           |
| 5b                      | Cladding non-circularity, max (%)       | 1.0                                              |
| 5c                      | Core/clad concentricity error, max (µm) | 0.5                                              |
| 5d                      | Coating type and OD (µm)                | High-temperature dual acrylate (150 °C), 165 ± 5 |
| 5e                      | Proof test (kpsi)                       | 200                                              |

| **6 Preform** |                                        |          |
|---------------|----------------------------------------|----------|
| 6a            | Finished preform OD (mm)               | 20.0     |
| 6b            | Core diameter in finished preform (mm) | 1.5625   |
| 6c            | Core/clad diameter ratio               | 0.078125 |

| **7 Order** |                                       |                                |
|-------------|---------------------------------------|--------------------------------|
| 7a          | Total length and minimum piece length | 6 km total, 1 km minimum piece |
| 7b          | Needed by                             | 2026-10-09                     |
| 7c          | Released by / date                    |                                |

**8 Target index profile**

Plot of Δn against radius, 0 to 40 µm, with the nominal core edge marked.

| (picture: Step index profile: Δn 0.0111 from 0 to 3.125 µm radius, 0 from 3.125 to 40 µm) |
|-----------------------------------------------------------------------------------------------------|
