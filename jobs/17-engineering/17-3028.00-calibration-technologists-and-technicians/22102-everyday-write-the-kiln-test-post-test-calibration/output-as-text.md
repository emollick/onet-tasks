# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-26-058\_Calculations\_P26-0417.xlsx

[Open the file](output/CR-26-058_Calculations_P26-0417.xlsx) · Excel workbook, 40 KB

**Sheet: Summary**

| Calculation workbook for report CR-26-058 |   |   |   |   |   |
|---|---|---|---|---|---|
| Project P26-0417, Chisholm Clay Products, Waxahachie Plant. Procedure CS-11 Rev. 6. Every value on this sheet is linked to the sheets behind it. |   |   |   |   |   |
| Y to use in the field calculations |   |   |   |   |   |
| Source | Console | Y to use | Change in Y | Basis | Post-test |
| Kiln 1 (EPN K-1), 3 runs | MC-07 | 1.004 | 0.0077 | Within 5 %: keep pre-test Y (CS-11 sec. 7.1) | Pass |
| Kiln 2 (EPN K-2), 3 runs | MC-12 | 0.9413 | -0.0577 | Post-test Y gives the lower total volume (CS-11 sec. 7.2) | Fail |
| Kiln 2 sample volumes |   |   |   |   |   |
| Run | Vm(std) with pre-test Y, dscf | Vm(std) with post-test Y, dscf (use) | Difference, dscf | Difference, % |   |
| K2-M5-R1 | 46.2096 | 43.5424 | -2.6671 | -0.0577 |   |
| K2-M5-R2 | 46.7971 | 44.0961 | -2.701 | -0.0577 |   |
| K2-M5-R3 | 46.1821 | 43.5165 | -2.6655 | -0.0577 |   |
| K-2 total | 139.189 | 131.155 | -8.0337 | -0.0577 |   |
| Every item checked |   |   |   |   |   |
| Item | Train | Result | Limit | Remark | Status |
| Console MC-07, post-test | A | 0.0077 | Y within ±5 % of pre-test | Change in Y | Pass |
| Console MC-12, post-test, as found | B | -0.0577 | Y within ±5 % of pre-test | Change in Y. Use the post-test Y for Kiln 2 | Fail |
| Console MC-12, full cal, as left | B | 1.0031 | Each Y ±0.02, each ΔH@ ±0.20 | Average Y, for later projects only | Pass |
| Stack sensor SK-03 | A | 0.0034 | ±1.5 % absolute | Worst error | Pass |
| Stack sensor SK-06 | B | -0.003 | ±1.5 % absolute | Worst error | Pass |
| Filter box sensor FB-11 | A | 2.2 | ±5.4 °F | Worst error | Pass |
| Filter box sensor FB-15 | B | -1.7 | ±5.4 °F | Worst error | Pass |
| Impinger exit sensor IE-14 | A | 0.8 | ±2.0 °F | Worst error | Pass |
| Impinger exit sensor IE-21 | B | -2.9 | ±2.0 °F | Worst error. Scrapped, replaced by IE-31 | Fail |
| Impinger exit sensor IE-31 | B (new) | 0.3 | ±2.0 °F | Worst error. Replacement, not used on this project | Pass |
| DGM inlet sensor MC-07 in | A | 1.5 | ±5.4 °F | Worst error | Pass |
| DGM outlet sensor MC-07 out | A | 0.6 | ±5.4 °F | Worst error | Pass |
| DGM inlet sensor MC-12 in | B | -1.6 | ±5.4 °F | Worst error | Pass |
| DGM outlet sensor MC-12 out | B | 1.1 | ±5.4 °F | Worst error | Pass |
| Pitot PT-03 | A | Pass | CS-11 sec. 6, Type S pitot | Cp stays 0.84 | Pass |
| Pitot PT-06 | B | Pass | CS-11 sec. 6, Type S pitot | Cp stays 0.84 | Pass |
| Nozzle G-25-4 | A | 0.0003 | ±0.002 in. from pre-test | Post-test minus pre-test average | Pass |
| Nozzle G-25-7 | B | 0 | ±0.002 in. from pre-test | Post-test minus pre-test average | Pass |
| Barometer BAR-05 | A and B | 0.03 | ±0.1 in. Hg | Error | Pass |
| Conventions |   |   |   |   |   |
| Blue = reading, certificate value or limit typed in from the source named on the sheet. Black = formula. |   |   |   |   |   |
| Full precision is carried throughout. The pre-test Y is the issued certificate value (1.004 and 0.999). |   |   |   |   |   |
| The March certificates are recalculated on 'March full cals' and agree with the issued values. |   |   |   |   |   |

**Sheet: Sample volumes**

| Field sample volumes at standard conditions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Field\_Equipment\_Log\_P26-0417.xlsx, sheet "Run log". Vm(std) = 17.64 · Vm · Y · (Pb + ΔH/13.6) / (Tm + 460) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Console | Pre-test Y | Post-test Y | Change in Y | Within ±5 %? | Y to use | Basis |   |   |   |   |   |   |   |   |
| K-1 | MC-07 | 1.004 | 1.0118 | 0.0077 | Yes | 1.004 | Within 5 %: keep pre-test Y (CS-11 sec. 7.1) |   |   |   |   |   |   |   |   |
| K-2 | MC-12 | 0.999 | 0.9413 | -0.0577 | No | 0.9413 | Post-test Y gives the lower total volume (CS-11 sec. 7.2) |   |   |   |   |   |   |   |   |
| Run | Date | Source | Console | DGM start, ft³ | DGM stop, ft³ | Vm, dcf | Stop − start = Vm? | ΔH, in. H2O | Tm, °F | Pb, in. Hg | Vm(std) with pre-test Y, dscf | Vm(std) with post-test Y, dscf | Difference, dscf | Difference, % | Vm(std) to use, dscf |
| K1-M5-R1 | 2026-06-02 | K-1 | MC-07 | 812.611 | 856.768 | 44.157 | Yes | 1.62 | 91 | 29.38 | 41.8687 | 42.1928 | 0.3241 | 0.0077 | 41.8687 |
| K1-M5-R2 | 2026-06-02 | K-1 | MC-07 | 857.18 | 901.045 | 43.865 | Yes | 1.58 | 97 | 29.36 | 41.1118 | 41.43 | 0.3182 | 0.0077 | 41.1118 |
| K1-M5-R3 | 2026-06-03 | K-1 | MC-07 | 901.457 | 945.985 | 44.528 | Yes | 1.66 | 88 | 29.44 | 42.5422 | 42.8715 | 0.3293 | 0.0077 | 42.5422 |
| K-1 total |   |   |   |   |   |   |   |   |   |   | 125.523 | 126.494 | 0.9717 | 0.0077 | 125.523 |
| K2-M5-R1 | 2026-06-02 | K-2 | MC-12 | 407.982 | 457.107 | 49.125 | Yes | 1.88 | 93 | 29.38 | 46.2096 | 43.5424 | -2.6671 | -0.0577 | 43.5424 |
| K2-M5-R2 | 2026-06-02 | K-2 | MC-12 | 457.519 | 507.835 | 50.316 | Yes | 1.94 | 99 | 29.36 | 46.7971 | 44.0961 | -2.701 | -0.0577 | 44.0961 |
| K2-M5-R3 | 2026-06-03 | K-2 | MC-12 | 508.247 | 556.981 | 48.734 | Yes | 1.85 | 90 | 29.44 | 46.1821 | 43.5165 | -2.6655 | -0.0577 | 43.5165 |
| K-2 total |   |   |   |   |   |   |   |   |   |   | 139.189 | 131.155 | -8.0337 | -0.0577 | 131.155 |
| The Y to use follows CS-11 sec. 7. The Kiln 2 series was not voided (decision of the project manager and the QA manager), so the Y giving the lower total sample volume is used for all three runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The MC-12 Y measured after repair is not used here. A Y measured after repair or adjustment is never applied to runs already sampled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kiln 2 volumes if the reported Y (three decimals) is typed in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Y as reported | Vm(std), dscf | Less full precision, dscf |   |   |   |   |   |   |   |   |   |   |   |   |
| K2-M5-R1 | 0.941 | 43.5267 | -0.0157 |   |   |   |   |   |   |   |   |   |   |   |   |
| K2-M5-R2 | 0.941 | 44.0802 | -0.0159 |   |   |   |   |   |   |   |   |   |   |   |   |
| K2-M5-R3 | 0.941 | 43.5008 | -0.0157 |   |   |   |   |   |   |   |   |   |   |   |   |
| Bench settings compared with field use (CS-11 sec. 5.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Console | Field average ΔH, in. H2O | Bench ΔH, in. H2O | Highest field vacuum, in. Hg | Bench vacuum, in. Hg | Bench at or above field? |   |   |   |   |   |   |   |   |   |   |
| MC-07 | 1.62 | 1.6 | 7 | 8 | Yes |   |   |   |   |   |   |   |   |   |   |
| MC-12 | 1.89 | 1.9 | 9 | 10 | Yes |   |   |   |   |   |   |   |   |   |   |

**Sheet: MC-07 post**

| MC-07 post-test check (as found) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "MC-07 post". Blue = reading or certificate value, black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date |   |   |   | 2026-06-08 |   |   |   |   |   |   |   |   |   |   |   |
| DGM serial |   |   |   | 8820417 |   |   |   |   |   |   |   |   |   |   |   |
| Barometric pressure Pb (BR-01), in. Hg |   |   |   | 29.41 |   |   |   |   |   |   |   |   |   |   |   |
| WTM-02 factor |   |   |   | 1.002 |   |   |   |   |   |   |   |   |   |   |   |
| Console leak check |   |   |   | 0.000 cfm at 15 in. Hg |   |   |   |   |   |   |   |   |   |   |   |
| Run | ΔH, in. H2O | Vacuum, in. Hg | WTM vol. as read, ft³ | DGM start, ft³ | DGM stop, ft³ | WTM temp Tw, °F | DGM in start, °F | DGM in stop, °F | DGM out start, °F | DGM out stop, °F | Time, min | Time, s | Vw corrected, ft³ | Vd, ft³ | Td average, °F |
| 1 | 1.6 | 8 | 10 | 948.215 | 958.187 | 73.5 | 78 | 84 | 75 | 77 | 13 | 47 | 10.02 | 9.972 | 78.5 |
| 2 | 1.6 | 8 | 10 | 958.924 | 968.93 | 73.5 | 84 | 88 | 77 | 79 | 13 | 52 | 10.02 | 10.006 | 82 |
| 3 | 1.6 | 8 | 10 | 969.804 | 979.866 | 74 | 88 | 91 | 79 | 81 | 13 | 52 | 10.02 | 10.062 | 84.75 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average Y, valid runs |   |   |   |   |   | 1.0118 |   |   |   |   |   |   |   |   |   |
| Average ΔH@, valid runs, in. H2O |   |   |   |   |   | 1.7403 |   |   |   |   |   |   |   |   |   |
| Pre-test Y, certificate FC-26-011 (March 11, 2026) |   |   |   |   |   | 1.004 |   |   |   |   |   |   |   |   |   |
| Change in Y, (post − pre) / pre (limit ±5 %) |   |   |   |   |   | 0.0077 |   |   |   |   |   |   |   |   |   |
| Largest run deviation from average (shop limit 0.02) |   |   |   |   |   | 0.0016 |   |   |   |   |   |   |   |   |   |
| Status |   |   |   |   |   | Pass |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: MC-12 as found**

| MC-12 post-test check (as found, before any adjustment) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "MC-12 post". Blue = reading or certificate value, black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date |   |   |   | 2026-06-08 |   |   |   |   |   |   |   |   |   |   |   |
| DGM serial |   |   |   | 9134062 |   |   |   |   |   |   |   |   |   |   |   |
| Barometric pressure Pb (BR-01), in. Hg |   |   |   | 29.41 |   |   |   |   |   |   |   |   |   |   |   |
| WTM-02 factor |   |   |   | 1.002 |   |   |   |   |   |   |   |   |   |   |   |
| Console leak check |   |   |   | 0.000 cfm at 15 in. Hg |   |   |   |   |   |   |   |   |   |   |   |
| Run | ΔH, in. H2O | Vacuum, in. Hg | WTM vol. as read, ft³ | DGM start, ft³ | DGM stop, ft³ | WTM temp Tw, °F | DGM in start, °F | DGM in stop, °F | DGM out start, °F | DGM out stop, °F | Time, min | Time, s | Vw corrected, ft³ | Vd, ft³ | Td average, °F |
| 1 | 1.9 | 10 | 10 | 561.705 | 572.386 | 74 | 79 | 86 | 76 | 78 | 13 | 6 | 10.02 | 10.681 | 79.75 |
| 2 | 1.9 | 10 | 4.6 | 573.123 | -- | 74 | 86 | -- | 78 | -- | 6 | 10 | void | void | void |
| 2R | 1.9 | 10 | 10 | 584.667 | 595.475 | 74 | 85 | 90 | 79 | 80 | 13 | 11 | 10.02 | 10.808 | 83.5 |
| 3 | 1.9 | 10 | 10 | 596.486 | 607.315 | 74.5 | 90 | 93 | 80 | 82 | 13 | 11 | 10.02 | 10.829 | 86.25 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average Y, valid runs |   |   |   |   |   | 0.9413 |   |   |   |   |   |   |   |   |   |
| Average ΔH@, valid runs, in. H2O |   |   |   |   |   | 1.8662 |   |   |   |   |   |   |   |   |   |
| Pre-test Y, certificate FC-26-014 (March 17, 2026) |   |   |   |   |   | 0.999 |   |   |   |   |   |   |   |   |   |
| Change in Y, (post − pre) / pre (limit ±5 %) |   |   |   |   |   | -0.0577 |   |   |   |   |   |   |   |   |   |
| Largest run deviation from average (shop limit 0.02) |   |   |   |   |   | 0.0024 |   |   |   |   |   |   |   |   |   |
| Status |   |   |   |   |   | Fail |   |   |   |   |   |   |   |   |   |
| Run 2 void: tubing came off the WTM outlet about 6 min into the run. It was reconnected, leak checked at 0.000 and rerun as 2R. Run 2 stays in the record and is left out of the averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cross-check: with the unrounded March average from 'March full cals' in place of the certificate value, the change is: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: MC-12 as left**

| MC-12 full calibration after repair (as left) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "MC-12 six point". For later projects only. Not used in any P26-0417 calculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date |   |   |   | 2026-06-10 |   |   |   |   |   |   |   |   |   |   |   |
| DGM serial |   |   |   | 9134062 |   |   |   |   |   |   |   |   |   |   |   |
| Barometric pressure Pb (BR-01), in. Hg |   |   |   | 29.36 |   |   |   |   |   |   |   |   |   |   |   |
| WTM-02 factor |   |   |   | 1.002 |   |   |   |   |   |   |   |   |   |   |   |
| Console leak check |   |   |   | 0.000 cfm at 15 in. Hg |   |   |   |   |   |   |   |   |   |   |   |
| Run | ΔH, in. H2O | Vacuum, in. Hg | WTM vol. as read, ft³ | DGM start, ft³ | DGM stop, ft³ | WTM temp Tw, °F | DGM in start, °F | DGM in stop, °F | DGM out start, °F | DGM out stop, °F | Time, min | Time, s | Vw corrected, ft³ | Vd, ft³ | Td average, °F |
| 1 | 0.5 | 4 | 5 | 612.33 | 617.323 | 73 | 76 | 77 | 74 | 75 | 12 | 36 | 5.01 | 4.993 | 75.5 |
| 2 | 1 | 4 | 5 | 618.06 | 623.084 | 73 | 78 | 81 | 75 | 76 | 8 | 58 | 5.01 | 5.024 | 77.5 |
| 3 | 1.5 | 5 | 10 | 623.958 | 634.027 | 73.5 | 81 | 87 | 76 | 79 | 14 | 44 | 10.02 | 10.069 | 80.75 |
| 4 | 2 | 5 | 10 | 635.038 | 645.201 | 73.5 | 87 | 92 | 79 | 81 | 12 | 51 | 10.02 | 10.163 | 84.75 |
| 5 | 3 | 6 | 10 | 646.349 | 656.533 | 74 | 91 | 97 | 81 | 84 | 10 | 34 | 10.02 | 10.184 | 88.25 |
| 6 | 4 | 7 | 10 | 657.818 | 668.065 | 74 | 95 | 101 | 83 | 86 | 9 | 13 | 10.02 | 10.247 | 91.25 |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average Y, valid runs |   |   |   |   |   | 1.0031 |   |   |   |   |   |   |   |   |   |
| Average ΔH@, valid runs, in. H2O |   |   |   |   |   | 1.862 |   |   |   |   |   |   |   |   |   |
| Largest Y deviation from average (limit 0.02) |   |   |   |   |   | 0.0038 |   |   |   |   |   |   |   |   |   |
| Largest ΔH@ deviation from average, in. H2O (limit 0.20) |   |   |   |   |   | 0.0402 |   |   |   |   |   |   |   |   |   |
| Status |   |   |   |   |   | Pass |   |   |   |   |   |   |   |   |   |
| Repair, June 9, 2026: tangent arm screw had backed off and the inlet valve seat was gummed up. Seat cleaned, tangent arm reset and locked, new cover gasket. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: March full cals**

| Pre-test full calibrations, recalculated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: certificates FC-26-011 and FC-26-014. The recalculated averages confirm the certificate Y values used as the pre-test Y. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MC-07, certificate FC-26-011, March 11, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pb, in. Hg |   | 29.52 |   | WTM-02 factor on certificate |   |   | 1.002 |   |   |   |   |   |   |   |   |
| Run | ΔH, in. H2O | Vacuum, in. Hg | WTM vol. as read, ft³ | DGM start, ft³ | DGM stop, ft³ | WTM temp Tw, °F | DGM in start, °F | DGM in stop, °F | DGM out start, °F | DGM out stop, °F | Time, min | Time, s | Vw corrected, ft³ | Vd, ft³ | Td average, °F |
| 1 | 0.5 | -- | 5 | 612.408 | 617.395 | 70.5 | 73 | 74 | 71 | 72 | 12 | 11 | 5.01 | 4.987 | 72.5 |
| 2 | 1 | -- | 5 | 618.132 | 623.143 | 70.5 | 75 | 78 | 72 | 73 | 8 | 40 | 5.01 | 5.011 | 74.5 |
| 3 | 1.5 | -- | 10 | 624.017 | 634.096 | 71 | 78 | 84 | 73 | 76 | 14 | 16 | 10.02 | 10.079 | 77.75 |
| 4 | 2 | -- | 10 | 635.107 | 645.257 | 71 | 84 | 89 | 76 | 78 | 12 | 28 | 10.02 | 10.15 | 81.75 |
| 5 | 3 | -- | 10 | 646.405 | 656.558 | 71.5 | 88 | 94 | 78 | 81 | 10 | 16 | 10.02 | 10.153 | 85.25 |
| 6 | 4 | -- | 10 | 657.843 | 668.066 | 71.5 | 92 | 98 | 80 | 83 | 8 | 57 | 10.02 | 10.223 | 88.25 |
| Average Y, recalculated / certificate |   |   |   |   |   | 1.0039 | 1.004 | Agrees |   | Average ΔH@, recalculated / certificate, in. H2O |   |   |   |   | 1.7326 |
| MC-12, certificate FC-26-014, March 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pb, in. Hg |   | 29.38 |   | WTM-02 factor on certificate |   |   | 1.002 |   |   |   |   |   |   |   |   |
| Run | ΔH, in. H2O | Vacuum, in. Hg | WTM vol. as read, ft³ | DGM start, ft³ | DGM stop, ft³ | WTM temp Tw, °F | DGM in start, °F | DGM in stop, °F | DGM out start, °F | DGM out stop, °F | Time, min | Time, s | Vw corrected, ft³ | Vd, ft³ | Td average, °F |
| 1 | 0.5 | -- | 5 | 238.915 | 243.962 | 69.5 | 72 | 73 | 70 | 71 | 12 | 36 | 5.01 | 5.047 | 71.5 |
| 2 | 1 | -- | 5 | 244.699 | 249.741 | 69.5 | 74 | 77 | 71 | 72 | 8 | 58 | 5.01 | 5.042 | 73.5 |
| 3 | 1.5 | -- | 10 | 250.615 | 260.734 | 70 | 77 | 83 | 72 | 75 | 14 | 45 | 10.02 | 10.119 | 76.75 |
| 4 | 2 | -- | 10 | 261.745 | 271.945 | 70 | 83 | 88 | 75 | 77 | 12 | 51 | 10.02 | 10.2 | 80.75 |
| 5 | 3 | -- | 10 | 273.093 | 283.288 | 70.5 | 87 | 93 | 77 | 80 | 10 | 34 | 10.02 | 10.195 | 84.25 |
| 6 | 4 | -- | 10 | 284.573 | 294.805 | 70.5 | 91 | 97 | 79 | 82 | 9 | 13 | 10.02 | 10.232 | 87.25 |
| Average Y, recalculated / certificate |   |   |   |   |   | 0.9985 | 0.999 | Agrees |   | Average ΔH@, recalculated / certificate, in. H2O |   |   |   |   | 1.8507 |

… (more columns in the original file)

**Sheet: Temp sensors**

| Temperature sensors against RT-04, June 9, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "TCs". Error = sensor minus reference. |   |   |   |   |   |   |   |   |   |
| Sensor | ID | Source | RT-04, °F (corrected) | Sensor, °F | Error, °F | Error, % of absolute | Limit, ± | Status | Bench remark |
| Stack TC | SK-03 | Ice bath | 32.1 | 32.8 | 0.7 | 0.0014 | 0.015 | Pass |   |
| Stack TC | SK-03 | Room | 73.9 | 74.6 | 0.7 | 0.0013 | 0.015 | Pass |   |
| Stack TC | SK-03 | Dry block | 400.2 | 403.1 | 2.9 | 0.0034 | 0.015 | Pass |   |
| Stack TC | SK-06 | Ice bath | 32.1 | 31.4 | -0.7 | -0.0014 | 0.015 | Pass |   |
| Stack TC | SK-06 | Room | 73.9 | 73.5 | -0.4 | -0.0007 | 0.015 | Pass |   |
| Stack TC | SK-06 | Dry block | 400.2 | 397.6 | -2.6 | -0.003 | 0.015 | Pass |   |
| Filter box TC | FB-11 | Room | 73.9 | 74.8 | 0.9 | -- | 5.4 | Pass |   |
| Filter box TC | FB-11 | Dry block | 250.1 | 252.3 | 2.2 | -- | 5.4 | Pass |   |
| Filter box TC | FB-15 | Room | 73.9 | 73.2 | -0.7 | -- | 5.4 | Pass |   |
| Filter box TC | FB-15 | Dry block | 250.1 | 248.4 | -1.7 | -- | 5.4 | Pass |   |
| Impinger exit TC | IE-14 | Ice bath | 32.1 | 32.5 | 0.4 | -- | 2 | Pass |   |
| Impinger exit TC | IE-14 | Room | 74.1 | 74.9 | 0.8 | -- | 2 | Pass |   |
| Impinger exit TC | IE-21 | Ice bath | 32.1 | 29.3 | -2.8 | -- | 2 | Fail | Green crud in the connector |
| Impinger exit TC | IE-21 | Room | 74.1 | 71.2 | -2.9 | -- | 2 | Fail | Same. Tagged out, scrapped |
| Impinger exit TC | IE-31 | Ice bath | 32.1 | 31.8 | -0.3 | -- | 2 | Pass | Replacement for IE-21 |
| Impinger exit TC | IE-31 | Room | 74.1 | 74.4 | 0.3 | -- | 2 | Pass | In the Train B kit now |
| DGM inlet | MC-07 in | Room | 74.1 | 75 | 0.9 | -- | 5.4 | Pass |   |
| DGM inlet | MC-07 in | Dry block | 120.3 | 121.8 | 1.5 | -- | 5.4 | Pass |   |
| DGM outlet | MC-07 out | Room | 74.1 | 74 | -0.1 | -- | 5.4 | Pass |   |
| DGM outlet | MC-07 out | Dry block | 120.3 | 120.9 | 0.6 | -- | 5.4 | Pass |   |
| DGM inlet | MC-12 in | Room | 74.1 | 73.1 | -1 | -- | 5.4 | Pass |   |
| DGM inlet | MC-12 in | Dry block | 120.3 | 118.7 | -1.6 | -- | 5.4 | Pass |   |
| DGM outlet | MC-12 out | Room | 74.1 | 74.8 | 0.7 | -- | 5.4 | Pass |   |
| DGM outlet | MC-12 out | Dry block | 120.3 | 121.4 | 1.1 | -- | 5.4 | Pass |   |
| Worst error by sensor |   |   |   |   |   |   |   |   |   |
| Sensor | ID | Worst error, °F | Worst error, % abs. | Status |   |   |   |   |   |
| Stack TC | SK-03 | 2.9 | 0.0034 | Pass |   |   |   |   |   |
| Stack TC | SK-06 | -2.6 | -0.003 | Pass |   |   |   |   |   |
| Filter box TC | FB-11 | 2.2 | -- | Pass |   |   |   |   |   |
| Filter box TC | FB-15 | -1.7 | -- | Pass |   |   |   |   |   |
| Impinger exit TC | IE-14 | 0.8 | -- | Pass |   |   |   |   |   |
| Impinger exit TC | IE-21 | -2.9 | -- | Fail |   |   |   |   |   |
| Impinger exit TC | IE-31 | 0.3 | -- | Pass |   |   |   |   |   |
| DGM inlet | MC-07 in | 1.5 | -- | Pass |   |   |   |   |   |
| DGM outlet | MC-07 out | 0.6 | -- | Pass |   |   |   |   |   |
| DGM inlet | MC-12 in | -1.6 | -- | Pass |   |   |   |   |   |
| DGM outlet | MC-12 out | 1.1 | -- | Pass |   |   |   |   |   |
| Effect of the IE-21 error on Kiln 2 (gas leaving the last impinger must stay at or below 68 °F) |   |   |   |   |   |   |   |   |   |
| Run | Highest reading, °F | Largest IE-21 error, °F | Corrected, °F | Limit, °F | At or below? |   |   |   |   |
| K2-M5-R1 | 59 | -2.9 | 61.9 | 68 | Yes |   |   |   |   |
| K2-M5-R2 | 62 | -2.9 | 64.9 | 68 | Yes |   |   |   |   |
| K2-M5-R3 | 58 | -2.9 | 60.9 | 68 | Yes |   |   |   |   |

**Sheet: Pitots and nozzles**

| Pitot tubes and nozzles, June 9, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "Pitot + nozzle"; pre-test nozzle averages from the field equipment log. A = PA + PB; z = A sin γ; w = A sin θ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pitot | α1, ° | α2, ° | β1, ° | β2, ° | γ, ° | θ, ° | PA, in. | PB, in. | Dt, in. | A, in. | z, in. | w, in. | 1.05 Dt, in. | 1.50 Dt, in. | \|PA − PB\|, in. |
| PT-03 | 2 | 1 | 1 | 2 | 1 | 0.5 | 0.462 | 0.46 | 0.375 | 0.922 | 0.0161 | 0.008 | 0.3937 | 0.5625 | 0.002 |
| PT-06 | 3 | 2 | 2 | 1 | 2 | 1.5 | 0.458 | 0.463 | 0.375 | 0.921 | 0.0321 | 0.0241 | 0.3937 | 0.5625 | 0.005 |
| Face openings: PT-03 clean, no nicks. PT-06 light brown dust, wiped off, no damage. Limits: α ≤ 10°, β ≤ 5°, z ≤ 0.125 in., w ≤ 0.031 in., Dt 0.188 to 0.375 in., PA and PB 1.05 to 1.50 Dt and within 0.010 in. of each other (shop). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nozzle | D1, in. | D2, in. | D3, in. | Post-test average, in. | Max − min, in. | Pre-test average, in. | Post − pre, in. | Condition | Status |   |   |   |   |   |   |
| G-25-4 | 0.25 | 0.251 | 0.25 | 0.2503 | 0.001 | 0.25 | 0.0003 | Good | Pass |   |   |   |   |   |   |
| G-25-7 | 0.252 | 0.251 | 0.253 | 0.252 | 0.002 | 0.252 | 0 | Good | Pass |   |   |   |   |   |   |
| Limits: largest minus smallest diameter ≤ 0.004 in.; average within 0.002 in. of the pre-test average (shop). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Barometer**

| Field barometer against BR-01, June 8, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: Bench\_Sheets\_P26-0417.xlsx, sheet "Baro". |   |   |   |   |   |   |
| Barometer | Reference | BR-01, in. Hg | BAR-05, in. Hg | Error, in. Hg | Limit, ± in. Hg | Status |
| BAR-05 | BR-01 | 29.41 | 29.44 | 0.03 | 0.1 | Pass |

**Sheet: Standards**

| Standards used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Standards\_Register\_2026-06-11.xlsx. Only the standards named on the bench sheets are listed. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Description | Serial | Range | Certificate no. | Calibrated by | Cal date | Due date | Uncertainty (k=2) | Factor / correction | Last day used | In calibration? |
| WTM-02 | Wet test meter, 1 ft3/rev | s/n 23364 | 0 to 2 cfm | LSM-25-3307 | Lone Prairie Metrology | 2025-08-19 | 2026-08-19 | 0.25 % | 1.002 | 2026-06-10 | Yes |
| BR-01 | Reference barometer, digital | s/n B40918 | 26 to 32 in. Hg | LSM-25-4120 | Lone Prairie Metrology | 2025-11-04 | 2026-11-04 | 0.01 in. Hg | Applied at reading | 2026-06-10 | Yes |
| RT-04 | Reference thermometer, PRT | s/n 81903 | -40 to 500 F | LSM-26-1042 | Lone Prairie Metrology | 2026-04-14 | 2027-04-14 | 0.10 F | Applied at reading | 2026-06-10 | Yes |
| SW-03 | Stopwatch, digital | s/n 5517 | 0 to 10 h | LSM-25-3921 | Lone Prairie Metrology | 2025-10-07 | 2026-10-07 | 0.1 s | None | 2026-06-10 | Yes |
| DC-08 | Digital caliper, 6 in. | s/n 1204483 | 0 to 6 in. | TXG-26-0277 | Tri-County Gage Service | 2026-02-10 | 2027-02-10 | 0.001 in. | None | 2026-06-09 | Yes |
| AG-01 | Digital angle gauge | s/n 33870 | 0 to 90 deg | TXG-26-0278 | Tri-County Gage Service | 2026-02-10 | 2027-02-10 | 0.2 deg | None | 2026-06-09 | Yes |
| DB-02 | Dry block calibrator | s/n D2219 | 90 to 660 F | n/a | n/a | n/a | n/a | n/a | n/a | 2026-06-09 | Not a standard |
| DB-02 is a heat source only; every dry block point was read with RT-04. RT-04 and BR-01 readings were recorded already corrected. |   |   |   |   |   |   |   |   |   |   |   |

## CR-26-058\_Post-Test\_Calibration\_Report\_P26-0417.docx

[Open the file](output/CR-26-058_Post-Test_Calibration_Report_P26-0417.docx) · Word document, 50 KB

| **Report no.**     | CR-26-058                                                    | **Report date**       | June 15, 2026      |
|--------------------|--------------------------------------------------------------|-----------------------|--------------------|
| **Project no.**    | P26-0417                                                     | **Field dates**       | June 2 and 3, 2026 |
| **Client**         | Chisholm Clay Products                                       | **Calibration dates** | June 8 to 10, 2026 |
| **Site**           | Waxahachie Plant, 2750 Brickyard Road, Waxahachie, TX        | **Procedure**         | CS-11 Rev. 6       |
| **Sources tested** | Tunnel Kiln 1 stack (EPN K-1), Tunnel Kiln 2 stack (EPN K-2) | **Project manager**   | Sophia Olson       |

#### 1 Results and values to use

All of the sampling equipment passed its post-test check except two items, both on Train B, which sampled Tunnel Kiln 2. They are meter console MC-12 and impinger exit thermocouple IE-21.

**Meter console MC-12.** The dry gas meter (DGM) read high. Its calibration factor Y was 0.941 as found, against 0.999 before the test. That is a change of −5.8 %, outside the ±5 % limit in EPA Method 5. The project manager and the QA manager decided not to void the Kiln 2 runs. Method 5 then calls for whichever Y, pre-test or post-test, gives the lower total sample volume. That is the post-test Y, **0.941**. It applies to all three Kiln 2 runs and makes each sample volume 5.8 % smaller than the pre-test Y would.

**Thermocouple IE-21.** It read up to 2.9 °F low, against a limit of ±2.0 °F. Corrected for that error, the highest Kiln 2 reading is 64.9 °F, still below the 68 °F maximum. This error changes no Kiln 2 result. The sensor was scrapped and replaced.

**Kiln 1.** Everything on Train A passed. The Kiln 1 calculations keep the pre-test Y, **1.004**.

Table 1. Y to use in the field calculations

| **Source**   | **Runs**         | **Console** | **Pre-test Y** | **Post-test Y** | **Change** | **Y to use**          |
|--------------|------------------|-------------|----------------|-----------------|------------|-----------------------|
| Kiln 1 (K-1) | K1-M5-R1, R2, R3 | MC-07       | 1.004          | 1.012           | +0.8 %     | **1.004 (pre-test)**  |
| Kiln 2 (K-2) | K2-M5-R1, R2, R3 | MC-12       | 0.999          | 0.941           | −5.8 %     | **0.941 (post-test)** |

Table 2. Kiln 2 sample volumes, V_(m(std)), with each Y

| **Run**               | **Pre-test Y 0.999, dscf** | **Post-test Y 0.941, dscf (use)** | **Difference, dscf** | **Difference, %** |
|-----------------------|----------------------------|-----------------------------------|----------------------|-------------------|
| K2-M5-R1              | 46.21                      | **43.54**                         | −2.67                | −5.8              |
| K2-M5-R2              | 46.80                      | **44.10**                         | −2.70                | −5.8              |
| K2-M5-R3              | 46.18                      | **43.52**                         | −2.67                | −5.8              |
| **Total, three runs** | **139.19**                 | **131.16**                        | **−8.03**            | **−5.8**          |

Volumes and differences are calculated with unrounded values. Entering Y as 0.941 gives volumes 0.02 dscf lower per run.

MC-12 was repaired after the as-found check and its Y is now 1.003. That value is for later projects. It is not applied to any run in this report.

The other field values stand: Cp 0.84 for both pitot tubes, nozzle diameters 0.250 in. (Kiln 1) and 0.252 in. (Kiln 2), and no correction to field temperatures or barometric pressure.

Table 3. Every item checked

| **Item**                                 | **Train** | **Result**                            | **Limit**                                                           | **Status** |
|------------------------------------------|-----------|---------------------------------------|---------------------------------------------------------------------|------------|
| Console MC-07, post-test                 | A         | Y 1.012, +0.8 %; runs within 0.002    | Average Y within ±5 % of pre-test; each run within ±0.02 of average | Pass       |
| Console MC-12, post-test, as found       | B         | Y 0.941, −5.8 %; runs within 0.002    | Average Y within ±5 % of pre-test; each run within ±0.02 of average | **Fail**   |
| Console MC-12, full calibration, as left | B         | Y 1.003, ΔH@ 1.86 in. H₂O             | Each Y within ±0.02 and each ΔH@ within ±0.20 in. H₂O of average    | Pass       |
| Stack sensor SK-03                       | A         | Largest error +0.3 %                  | ±1.5 % of absolute temperature                                      | Pass       |
| Stack sensor SK-06                       | B         | Largest error −0.3 %                  | ±1.5 % of absolute temperature                                      | Pass       |
| Filter box sensor FB-11                  | A         | Largest error +2.2 °F                 | ±5.4 °F                                                             | Pass       |
| Filter box sensor FB-15                  | B         | Largest error −1.7 °F                 | ±5.4 °F                                                             | Pass       |
| Impinger exit sensor IE-14               | A         | Largest error +0.8 °F                 | ±2.0 °F                                                             | Pass       |
| Impinger exit sensor IE-21               | B         | Largest error −2.9 °F                 | ±2.0 °F                                                             | **Fail**   |
| Impinger exit sensor IE-31               | B, new    | Largest error ±0.3 °F                 | ±2.0 °F                                                             | Pass       |
| DGM inlet sensor, MC-07                  | A         | Largest error +1.5 °F                 | ±5.4 °F                                                             | Pass       |
| DGM outlet sensor, MC-07                 | A         | Largest error +0.6 °F                 | ±5.4 °F                                                             | Pass       |
| DGM inlet sensor, MC-12                  | B         | Largest error −1.6 °F                 | ±5.4 °F                                                             | Pass       |
| DGM outlet sensor, MC-12                 | B         | Largest error +1.1 °F                 | ±5.4 °F                                                             | Pass       |
| Pitot tube PT-03                         | A         | All dimensions within limits; Cp 0.84 | CS-11 sec. 6 (see Table 12)                                         | Pass       |
| Pitot tube PT-06                         | B         | All dimensions within limits; Cp 0.84 | CS-11 sec. 6 (see Table 12)                                         | Pass       |
| Nozzle G-25-4                            | A         | Average 0.250 in.; spread 0.001 in.   | Average within 0.002 in. of pre-test; spread ≤ 0.004 in.            | Pass       |
| Nozzle G-25-7                            | B         | Average 0.252 in.; spread 0.002 in.   | Average within 0.002 in. of pre-test; spread ≤ 0.004 in.            | Pass       |
| Barometer BAR-05                         | A, B      | Error +0.03 in. Hg                    | ±0.1 in. Hg                                                         | Pass       |

#### 2 Equipment and runs

The test was EPA Methods 1 to 5, filterable particulate matter, three 60-minute runs on each stack. Runs 1 and 2 were on June 2 and run 3 was on June 3, 2026. The kit came back to the shop on June 4. Samuel Austin did all of the bench work from June 8 to 10.

Table 4. Equipment used on each stack

| **Item**             | **Train A: Kiln 1 (EPN K-1)** | **Train B: Kiln 2 (EPN K-2)**   |
|----------------------|-------------------------------|---------------------------------|
| Runs                 | K1-M5-R1, K1-M5-R2, K1-M5-R3  | K2-M5-R1, K2-M5-R2, K2-M5-R3    |
| Meter console        | MC-07 (DGM serial 8820417)    | MC-12 (DGM serial 9134062)      |
| Stack sensor         | SK-03                         | SK-06                           |
| Filter box sensor    | FB-11                         | FB-15                           |
| Impinger exit sensor | IE-14                         | IE-21 (since replaced by IE-31) |
| Type S pitot tube    | PT-03                         | PT-06                           |
| Glass nozzle         | G-25-4                        | G-25-7                          |
| Field barometer      | BAR-05, shared                | BAR-05, shared                  |

#### 3 Meter consoles

Each console was run against wet test meter WTM-02. The post-test check is three runs at one orifice setting near the field average, with the vacuum at or above the highest field vacuum. No adjustment is made to the console first. The equations are from CS-11 section 4:

> V_(w) = V_(w,ind) × 1.002 (WTM-02 factor)
>
> Y = \[ V_(w) · P_(b) · (T_(d) + 460) \] / \[ V_(d) · (P_(b) + ΔH/13.6) · (T_(w) + 460) \]
>
> ΔH@ = \[ 0.0319 · ΔH / ( P_(b) · (T_(d) + 460) ) \] · \[ (T_(w) + 460) · θ / V_(w) \]²
>
> V_(m(std)) = 17.64 · V_(m) · Y · (P_(b) + ΔH/13.6) / (T_(m) + 460)

V_(w,ind) is the WTM volume as read, V_(w) is the same volume corrected, and V_(d) is the DGM volume (ft³), P_(b) is barometric pressure (in. Hg), T_(w) is the WTM temperature, T_(d) is the average of the four DGM temperatures (°F), ΔH is the orifice setting (in. H₂O) and θ is the run time (min). V_(m) and T_(m) are the field sample volume (dcf) and average field DGM temperature (°F).

##### 3.1 MC-07 (Train A, Kiln 1)

Table 5. MC-07 post-test check, as found, June 8, 2026. P_(b) 29.41 in. Hg

| **Run** | **ΔH, in. H₂O** | **Vac., in. Hg** | **WTM vol. as read, ft³** | **DGM start, ft³** | **DGM stop, ft³** | **WTM temp., °F** | **DGM in start / stop, °F** | **DGM out start / stop, °F** | **Time, min:s** | **Y** | **ΔH@, in. H₂O** |
|---------|-----------------|------------------|---------------------------|--------------------|-------------------|-------------------|-----------------------------|------------------------------|-----------------|-------|------------------|
| 1       | 1.6             | 8                | 10.000                    | 948.215            | 958.187           | 73.5              | 78 / 84                     | 75 / 77                      | 13:47           | 1.010 | 1.74             |
| 2       | 1.6             | 8                | 10.000                    | 958.924            | 968.930           | 73.5              | 84 / 88                     | 77 / 79                      | 13:52           | 1.013 | 1.75             |
| 3       | 1.6             | 8                | 10.000                    | 969.804            | 979.866           | 74.0              | 88 / 91                     | 79 / 81                      | 13:52           | 1.012 | 1.74             |

The average Y is 1.012 and the average ΔH@ is 1.74 in. H₂O. The last full calibration (certificate FC-26-011, March 11, 2026) gave Y 1.004, so Y has changed by +0.8 %. No run is more than 0.002 from the average. The console leak check was 0.000 cfm at 15 in. Hg. **MC-07 passes, and Kiln 1 keeps the pre-test Y of 1.004.**

##### 3.2 MC-12 as found (Train B, Kiln 2)

Table 6. MC-12 post-test check, as found, June 8, 2026. P_(b) 29.41 in. Hg

| **Run** | **ΔH, in. H₂O** | **Vac., in. Hg** | **WTM vol. as read, ft³** | **DGM start, ft³** | **DGM stop, ft³** | **WTM temp., °F** | **DGM in start / stop, °F** | **DGM out start / stop, °F** | **Time, min:s** | **Y** | **ΔH@, in. H₂O** |
|---------|-----------------|------------------|---------------------------|--------------------|-------------------|-------------------|-----------------------------|------------------------------|-----------------|-------|------------------|
| 1       | 1.9             | 10               | 10.000                    | 561.705            | 572.386           | 74.0              | 79 / 86                     | 76 / 78                      | 13:06           | 0.944 | 1.86             |
| 2       | 1.9             | 10               | 4.600                     | 573.123            | –                 | 74.0              | 86 / –                      | 78 / –                       | 6:10            | void  | void             |
| 2R      | 1.9             | 10               | 10.000                    | 584.667            | 595.475           | 74.0              | 85 / 90                     | 79 / 80                      | 13:11           | 0.939 | 1.87             |
| 3       | 1.9             | 10               | 10.000                    | 596.486            | 607.315           | 74.5              | 90 / 93                     | 80 / 82                      | 13:11           | 0.941 | 1.87             |

The average Y of runs 1, 2R and 3 is 0.941 and the average ΔH@ is 1.87 in. H₂O. The last full calibration (certificate FC-26-014, March 17, 2026) gave Y 0.999, so Y has changed by −5.8 %. (The unrounded March average, 0.9985, gives −5.7 % and the same outcome.) No run is more than 0.002 from the average, so the meter was repeatable but read high. The console leak check was 0.000 cfm at 15 in. Hg. **MC-12 does not pass.**

Run 2 was voided on the bench. Tubing came off the WTM outlet about 6 minutes into the run. It was reconnected, leak checked at 0.000 cfm and the run was repeated as 2R. Run 2 is left out of the averages.

##### 3.3 MC-12 repair and as-left calibration

On June 9 the DGM was opened. The tangent arm screw, which sets how much volume the meter registers, had backed off and the inlet valve seat was gummed up. The seat was cleaned, the tangent arm was reset and locked, and a new cover gasket was fitted. A full six-point calibration followed on June 10.

Table 7. MC-12 full calibration after repair, as left, June 10, 2026. P_(b) 29.36 in. Hg

| **Run** | **ΔH, in. H₂O** | **Vac., in. Hg** | **WTM vol. as read, ft³** | **DGM start, ft³** | **DGM stop, ft³** | **WTM temp., °F** | **DGM in start / stop, °F** | **DGM out start / stop, °F** | **Time, min:s** | **Y** | **ΔH@, in. H₂O** |
|---------|-----------------|------------------|---------------------------|--------------------|-------------------|-------------------|-----------------------------|------------------------------|-----------------|-------|------------------|
| 1       | 0.5             | 4                | 5.000                     | 612.330            | 617.323           | 73.0              | 76 / 77                     | 74 / 75                      | 12:36           | 1.007 | 1.82             |
| 2       | 1.0             | 4                | 5.000                     | 618.060            | 623.084           | 73.0              | 78 / 81                     | 75 / 76                      | 8:58            | 1.003 | 1.84             |
| 3       | 1.5             | 5                | 10.000                    | 623.958            | 634.027           | 73.5              | 81 / 87                     | 76 / 79                      | 14:44           | 1.005 | 1.85             |
| 4       | 2.0             | 5                | 10.000                    | 635.038            | 645.201           | 73.5              | 87 / 92                     | 79 / 81                      | 12:51           | 1.002 | 1.87             |
| 5       | 3.0             | 6                | 10.000                    | 646.349            | 656.533           | 74.0              | 91 / 97                     | 81 / 84                      | 10:34           | 1.003 | 1.89             |
| 6       | 4.0             | 7                | 10.000                    | 657.818            | 668.065           | 74.0              | 95 / 101                    | 83 / 86                      | 9:13            | 0.999 | 1.90             |

The average Y is 1.003 and the average ΔH@ is 1.86 in. H₂O. The largest differences from average are 0.004 in Y and 0.04 in. H₂O in ΔH@. The console leak check was 0.000 cfm at 15 in. Hg. MC-12 passes and is fit for later projects. The meter was not in this condition when Kiln 2 was sampled, so this Y is not used for the Kiln 2 runs.

##### 3.4 Effect on the sample volumes

The bench check cannot show when MC-12 shifted between March 17 and June 8. The post-test Y is therefore applied to the whole Kiln 2 series. The lower volume gives the higher calculated concentration, so this choice does not work in favor of the source.

Table 8. Field readings and V_(m(std)) for each run

| **Run**  | **V_(m), dcf** | **ΔH, in. H₂O** | **T_(m), °F** | **P_(b), in. Hg** | **V_(m(std)) with pre-test Y, dscf** | **V_(m(std)) with post-test Y, dscf** | **V_(m(std)) to use, dscf** |
|----------|----------------|-----------------|---------------|-------------------|--------------------------------------|---------------------------------------|-----------------------------|
| K1-M5-R1 | 44.157         | 1.62            | 91            | 29.38             | 41.87                                | 42.19                                 | **41.87**                   |
| K1-M5-R2 | 43.865         | 1.58            | 97            | 29.36             | 41.11                                | 41.43                                 | **41.11**                   |
| K1-M5-R3 | 44.528         | 1.66            | 88            | 29.44             | 42.54                                | 42.87                                 | **42.54**                   |
| K2-M5-R1 | 49.125         | 1.88            | 93            | 29.38             | 46.21                                | 43.54                                 | **43.54**                   |
| K2-M5-R2 | 50.316         | 1.94            | 99            | 29.36             | 46.80                                | 44.10                                 | **44.10**                   |
| K2-M5-R3 | 48.734         | 1.85            | 90            | 29.44             | 46.18                                | 43.52                                 | **43.52**                   |

Sample calculation, K2-M5-R1: V_(m(std)) = 17.64 × 49.125 × 0.9413 × (29.38 + 1.88/13.6) / (93 + 460) = 43.54 dscf.

#### 4 Temperature sensors

Each sensor was compared with reference thermometer RT-04 on June 9. The points span the average stack and DGM temperatures and the highest impinger exit readings in the field log. The 250 °F filter box point is at the nominal Method 5 filter temperature. Errors are sensor minus reference. For stack sensors the percentage is of the absolute temperature (°F + 460).

Table 9. Temperature sensor checks, June 9, 2026

| **Sensor**    | **ID** | **Source** | **RT-04, °F** | **Sensor, °F** | **Error**        | **Limit** | **Status** |
|---------------|--------|------------|---------------|----------------|------------------|-----------|------------|
| Stack         | SK-03  | Ice bath   | 32.1          | 32.8           | +0.7 °F (+0.1 %) | ±1.5 %    | Pass       |
| Stack         | SK-03  | Room       | 73.9          | 74.6           | +0.7 °F (+0.1 %) | ±1.5 %    | Pass       |
| Stack         | SK-03  | Dry block  | 400.2         | 403.1          | +2.9 °F (+0.3 %) | ±1.5 %    | Pass       |
| Stack         | SK-06  | Ice bath   | 32.1          | 31.4           | −0.7 °F (−0.1 %) | ±1.5 %    | Pass       |
| Stack         | SK-06  | Room       | 73.9          | 73.5           | −0.4 °F (−0.1 %) | ±1.5 %    | Pass       |
| Stack         | SK-06  | Dry block  | 400.2         | 397.6          | −2.6 °F (−0.3 %) | ±1.5 %    | Pass       |
| Filter box    | FB-11  | Room       | 73.9          | 74.8           | +0.9 °F          | ±5.4 °F   | Pass       |
| Filter box    | FB-11  | Dry block  | 250.1         | 252.3          | +2.2 °F          | ±5.4 °F   | Pass       |
| Filter box    | FB-15  | Room       | 73.9          | 73.2           | −0.7 °F          | ±5.4 °F   | Pass       |
| Filter box    | FB-15  | Dry block  | 250.1         | 248.4          | −1.7 °F          | ±5.4 °F   | Pass       |
| Impinger exit | IE-14  | Ice bath   | 32.1          | 32.5           | +0.4 °F          | ±2.0 °F   | Pass       |
| Impinger exit | IE-14  | Room       | 74.1          | 74.9           | +0.8 °F          | ±2.0 °F   | Pass       |
| Impinger exit | IE-21  | Ice bath   | 32.1          | 29.3           | −2.8 °F          | ±2.0 °F   | **Fail**   |
| Impinger exit | IE-21  | Room       | 74.1          | 71.2           | −2.9 °F          | ±2.0 °F   | **Fail**   |
| Impinger exit | IE-31  | Ice bath   | 32.1          | 31.8           | −0.3 °F          | ±2.0 °F   | Pass       |
| Impinger exit | IE-31  | Room       | 74.1          | 74.4           | +0.3 °F          | ±2.0 °F   | Pass       |
| DGM inlet     | MC-07  | Room       | 74.1          | 75.0           | +0.9 °F          | ±5.4 °F   | Pass       |
| DGM inlet     | MC-07  | Dry block  | 120.3         | 121.8          | +1.5 °F          | ±5.4 °F   | Pass       |
| DGM outlet    | MC-07  | Room       | 74.1          | 74.0           | −0.1 °F          | ±5.4 °F   | Pass       |
| DGM outlet    | MC-07  | Dry block  | 120.3         | 120.9          | +0.6 °F          | ±5.4 °F   | Pass       |
| DGM inlet     | MC-12  | Room       | 74.1          | 73.1           | −1.0 °F          | ±5.4 °F   | Pass       |
| DGM inlet     | MC-12  | Dry block  | 120.3         | 118.7          | −1.6 °F          | ±5.4 °F   | Pass       |
| DGM outlet    | MC-12  | Room       | 74.1          | 74.8           | +0.7 °F          | ±5.4 °F   | Pass       |
| DGM outlet    | MC-12  | Dry block  | 120.3         | 121.4          | +1.1 °F          | ±5.4 °F   | Pass       |

##### 4.1 IE-21 replaced by IE-31

**As found.** IE-21 read 2.8 °F low in the ice bath and 2.9 °F low at room temperature, with green corrosion in its connector. The limit is ±2.0 °F. It was tagged out and scrapped.

**As left.** The replacement, IE-31, read within 0.3 °F at both points. It was checked before it went into the Train B kit and was not used on any run of this project.

**Effect on Kiln 2.** IE-21 read low, so the gas leaving the last impinger was warmer than the field log shows. Table 10 adds the full 2.9 °F to the highest reading of each run. All three stay below 68 °F, so no Kiln 2 reading changes from acceptable to unacceptable. This temperature is a limit check and is not used in the sample volume calculation.

Table 10. Kiln 2 impinger exit temperatures, corrected for IE-21

| **Run**  | **Highest reading, °F** | **Corrected, °F** | **Maximum allowed, °F** | **Within limit?** |
|----------|-------------------------|-------------------|-------------------------|-------------------|
| K2-M5-R1 | 59                      | 61.9              | 68                      | Yes               |
| K2-M5-R2 | 62                      | 64.9              | 68                      | Yes               |
| K2-M5-R3 | 58                      | 60.9              | 68                      | Yes               |

#### 5 Nozzles, barometer and pitot tubes

Table 11. Nozzles, June 9, 2026

| **Nozzle** | **D1, in.** | **D2, in.** | **D3, in.** | **Average, in.** | **Pre-test average, in.** | **Spread, in.** | **Condition** | **Status** |
|------------|-------------|-------------|-------------|------------------|---------------------------|-----------------|---------------|------------|
| G-25-4     | 0.250       | 0.251       | 0.250       | 0.250            | 0.250                     | 0.001           | Good          | Pass       |
| G-25-7     | 0.252       | 0.251       | 0.253       | 0.252            | 0.252                     | 0.002           | Good          | Pass       |

Limits: spread (largest minus smallest diameter) 0.004 in.; average within 0.002 in. of the pre-test average (shop).

**Field barometer BAR-05**, June 8: 29.44 in. Hg against 29.41 in. Hg on reference barometer BR-01. The error is +0.03 in. Hg and the limit is ±0.1 in. Hg. Pass.

Table 12. Type S pitot tubes, June 9, 2026

| **Measurement**                 | **PT-03**       | **PT-06**                              | **Limit**                           |
|---------------------------------|-----------------|----------------------------------------|-------------------------------------|
| Face openings                   | Clean, no nicks | Light brown dust, wiped off; no damage | No damage                           |
| α₁ / α₂, °                      | 2 / 1           | 3 / 2                                  | ≤ 10                                |
| β₁ / β₂, °                      | 1 / 2           | 2 / 1                                  | ≤ 5                                 |
| γ / θ, °                        | 1.0 / 0.5       | 2.0 / 1.5                              | used for z and w                    |
| P_(A) / P_(B), in.              | 0.462 / 0.460   | 0.458 / 0.463                          | 0.394 to 0.563 (1.05 to 1.50 D_(t)) |
| P_(A) and P_(B) difference, in. | 0.002           | 0.005                                  | ≤ 0.010 (shop)                      |
| D_(t), in.                      | 0.375           | 0.375                                  | 0.188 to 0.375                      |
| z = (P_(A) + P_(B)) sin γ, in.  | 0.016           | 0.032                                  | ≤ 0.125                             |
| w = (P_(A) + P_(B)) sin θ, in.  | 0.008           | 0.024                                  | ≤ 0.031                             |
| Status                          | Pass, Cp 0.84   | Pass, Cp 0.84                          |                                     |

#### 6 Standards used

All standards were in calibration on the days they were used. Certificates are from ISO/IEC 17025 accredited laboratories and are traceable to NIST.

Table 13. Reference standards

| **ID** | **Standard**                 | **Used for**                         | **Certificate no.** | **Calibrated** | **Due**      | **Uncertainty (k = 2)** |
|--------|------------------------------|--------------------------------------|---------------------|----------------|--------------|-------------------------|
| WTM-02 | Wet test meter, 1 ft³/rev    | Consoles                             | LSM-25-3307         | Aug 19, 2025   | Aug 19, 2026 | 0.25 %                  |
| BR-01  | Reference barometer, digital | Consoles, field barometer            | LSM-25-4120         | Nov 4, 2025    | Nov 4, 2026  | 0.01 in. Hg             |
| RT-04  | Reference thermometer, PRT   | Temperature sensors, WTM temperature | LSM-26-1042         | Apr 14, 2026   | Apr 14, 2027 | 0.10 °F                 |
| SW-03  | Stopwatch, digital           | Console run times                    | LSM-25-3921         | Oct 7, 2025    | Oct 7, 2026  | 0.1 s                   |
| DC-08  | Digital caliper, 6 in.       | Pitot tubes, nozzles                 | TXG-26-0277         | Feb 10, 2026   | Feb 10, 2027 | 0.001 in.               |
| AG-01  | Digital angle gauge          | Pitot tubes                          | TXG-26-0278         | Feb 10, 2026   | Feb 10, 2027 | 0.2 °                   |

WTM-02 carries a certificate factor of 1.002, applied to every WTM volume. BR-01 and RT-04 readings were recorded already corrected. Dry block DB-02 was a heat source only and was read with RT-04.

The calculations are in the workbook filed with this report, CR-26-058_Calculations_P26-0417.xlsx.

[TABLE]
