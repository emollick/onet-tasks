# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RRI-RM\_2507\_calculations.xlsx

[Open the file](output/RRI-RM_2507_calculations.xlsx) · Excel workbook, 182 KB

**Sheet: Read\_me**

| RRI-RM 2507 certification workbook |   |
|---|---|
| Supports report RRI-RM-R-26-118 and the RRI-RM 2507 certificate |   |
| Sheet | What it holds |
| Summary | Final values, uncertainty, limits and pass ranges on one page |
| Inputs | Dates, moistures, oxide factors, limits. Blue cells are typed, with their source |
| Lab\_data | Every interlaboratory result as returned with its source row, then converted to mg/kg dry, then filtered to released units and accepted sets |
| Decisions | Accept / leave out flag for every set and element, with the cause |
| Assign\_3050B, Assign\_Total, Assign\_Hg | Data-set means, assigned value, characterization uncertainty, reproducibility, Grubbs check |
| Effects | What each exclusion or correction does to the value |
| Prep\_comparison | 3050B against total |
| Homogeneity | Analysis of variance with and without the withdrawn fill |
| Small\_portion | 0.1 g against 0.5 g |
| Short\_term, Long\_term | Stability regressions |
| Uncertainty | Budget, validity period, values not certified |
| Acceptance | Range for one result, laboratories and field XRF |
| Control\_CM19 | Control soil recoveries and the arsenic-on-cadmium estimate |
| Fill\_record, Unit\_ledger, Bottle\_list | Filling checks, where every fill number goes, and the 1,000 for delivery |
| To follow a value back: Summary → Uncertainty → Assign sheet → Lab\_data (same row gives the laboratory sheet and row in RM2507\_interlab\_results.xlsx). |   |
| Blue text = typed or copied from a source file. Black text = formula. Green = carried to the report or certificate. Orange = left out or over a limit. |   |
| Changing a flag on Decisions, a date on Inputs or the first withdrawn number on Inputs updates every result except the Homogeneity block split, the Bottle\_list numbers and the documents. |   |
| Procedure: QP-RM-14 Rev 6. u = standard uncertainty, U = expanded uncertainty, k = coverage factor, char = characterization, bb = between bottles, lts = long-term stability. |   |

**Sheet: Summary**

| Certified values, uncertainty and Task Order 7 limits |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All cells are formulas. Values are carried from sheets Uncertainty and Acceptance. |   |   |   |   |   |   |   |   |   |   |   |   |
| Value | Element | Certified value, mg/kg | U (k = 2), mg/kg | U, % | Task Order 7 limit, % | Meets limit? | Data sets | Compare with | One lab result: low | One lab result: high | One XRF reading: low | One XRF reading: high |
| Acid-extractable, 3050B | As | 740 | 36 | 4.9042 | 5 | Yes | 9 | Laboratories | 689 | 791 |   |   |
| Acid-extractable, 3050B | Cd | 21.4 | 1.2 | 5.5093 | 8 | Yes | 6 | Laboratories | 19.7 | 23.1 |   |   |
| Acid-extractable, 3050B | Cu | 1180 | 48 | 4.03 | 6 | Yes | 9 | Laboratories | 1107 | 1253 |   |   |
| Acid-extractable, 3050B | Pb | 3970 | 180 | 4.4932 | 5 | Yes | 9 | Laboratories | 3710 | 4230 |   |   |
| Acid-extractable, 3050B | Zn | 4340 | 180 | 4.2245 | 6 | Yes | 9 | Laboratories | 4060 | 4620 |   |   |
| Mercury | Hg | 6.13 | 0.41 | 6.6899 | 10 | Yes | 9 | Laboratories | 5.5 | 6.7 |   |   |
| Total | As | 772 | 38 | 4.9717 | 5 | Yes | 7 | Field XRF |   |   | 618 | 926 |
| Total | Cu | 1234 | 49 | 3.9759 | 6 | Yes | 7 | Field XRF |   |   | 987 | 1481 |
| Total | Pb | 4120 | 190 | 4.5226 | 5 | Yes | 7 | Field XRF |   |   | 3300 | 4940 |
| Total | Sb | 117.8 | 8.6 | 7.3012 | 10 | Yes | 8 | Field XRF |   |   | 94 | 141 |
| Total | Zn | 4620 | 200 | 4.2689 | 6 | Yes | 8 | Field XRF |   |   | 3700 | 5540 |
| Valid from |   | 2026-11-30 |   |   |   |   |   |   |   |   |   |   |
| Valid through |   | 2029-11-30 |   |   |   |   |   |   |   |   |   |   |
| Released units |   | 1027 |   |   |   |   |   |   |   |   |   |   |
| For the Trust |   | 1000 |   |   |   |   |   |   |   |   |   |   |
| Information value, not for accepting or rejecting results: total cadmium, mg/kg |   |   |   |   |   |   | 22 |   |   |   |   |   |
| No value is given for antimony by 3050B. Mercury holds only for bottles kept at 2 to 6 °C. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs used across the workbook |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue = typed from a source document. Change a blue cell and everything downstream recalculates. |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   | Source |
| First fill number withdrawn | 1105 |   |   |   |   |   |   | PR-2507 section 4: filled on day 3 after 25 min of bin vibration |
| Last usable fill number | 1187 |   |   |   |   |   |   | PR-2507 section 4 (1188 part filled, scrapped) |
| Coverage factor k | 2 |   |   |   |   |   |   | QP-RM-14 section 6.4 |
| Date of issue | 2026-11-30 |   |   |   |   |   |   | O. Porter, Nov 6, 2026 |
| Valid through (as certified) | 2029-11-30 |   |   |   |   |   |   | Set in this work: longest whole period at which every element meets Task Order 7 Table 1 |
| Period of validity, months | 36 |   |   |   |   |   |   | QP-RM-14 section 6.2: counted from the date of issue |
| Valid through (as asked) | 2031-12-31 |   |   |   |   |   |   | Task Order 7 section 4.3 |
| Period asked for, months | 61 |   |   |   |   |   |   | Task Order 7 section 4.3 |
| Moisture, L04, % | 2.8 |   |   |   |   |   |   | Questionnaire L04: results reported as received |
| Moisture, L13, % | 2.5 |   |   |   |   |   |   | Questionnaire L13: results reported as received |
| Field XRF check criterion, ± % | 20 |   |   |   |   |   |   | EPA Method 6200, calibration verification check. The method text is not in the project file: confirm against your copy. |
| Units to be kept for monitoring | 24 |   |   |   |   |   |   | QP-RM-14 section 7.2 |
| Units for the Trust | 1000 |   |   |   |   |   |   | Task Order 7 section 4.1; C. Silva, Nov 9, 2026 |
| Task Order 7 Table 1: largest expanded uncertainty (k = 2), % of value |   |   |   |   |   |   |   |   |
|   | As | Cd | Cu | Pb | Sb | Zn | Hg |   |
| Limit, % | 5 | 8 | 6 | 5 | 10 | 6 | 10 |   |
| Oxide to element factors (L12 reported oxides in wt %) |   |   |   |   |   |   |   |   |
| Oxide | As2O3 | CuO | PbO | Sb2O3 | ZnO |   |   |   |
| Standard atomic weight of the element | 74.9216 | 63.546 | 207.2 | 121.76 | 65.38 |   |   |   |
| Atomic weight of oxygen | 15.999 |   |   |   |   |   |   |   |
| Factor, element / oxide | 0.7574 | 0.7989 | 0.9283 | 0.8354 | 0.8034 |   |   |   |

**Sheet: Lab\_data**

| Interlaboratory results: as returned, converted, and used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns F-L are copied from RM2507\_interlab\_results.xlsx without change. Everything to the right is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data set | Laboratory | Compared with | Fill no. | Replicate | As as returned | Cd as returned | Cu as returned | Pb as returned | Sb as returned | Zn as returned | Hg as returned | Unit | Source sheet, row | Moisture applied, % | As mg/kg dry |
| L01 | L01 | 3050B | 58 | 1 | 726.8 | 25.2 | 1160 | 3913 | 60.7 | 4547 | 6.37 | mg/kg | L01, row 7 | 0 | 726.8 |
| L01 | L01 | 3050B | 58 | 2 | 734.7 | 26 | 1133 | 3787 | 58 | 4364 | 6.41 | mg/kg | L01, row 8 | 0 | 734.7 |
| L01 | L01 | 3050B | 58 | 3 | 722.6 | 25.3 | 1167 | 3987 | 63.2 | 4440 | 6.23 | mg/kg | L01, row 9 | 0 | 722.6 |
| L01 | L01 | 3050B | 744 | 1 | 746.9 | 25.7 | 1162 | 3944 | 58.7 | 4400 | 6.4 | mg/kg | L01, row 10 | 0 | 746.9 |
| L01 | L01 | 3050B | 744 | 2 | 719.5 | 25.9 | 1152 | 3840 | 59.3 | 4391 | 6.19 | mg/kg | L01, row 11 | 0 | 719.5 |
| L01 | L01 | 3050B | 744 | 3 | 729 | 25.9 | 1188 | 3891 | 59.1 | 4443 | 6.31 | mg/kg | L01, row 12 | 0 | 729 |
| L02-3050B | L02 | 3050B | 129 | 1 | 709.1 | 22.6 | 1169 | 3830 | 71.2 | 4463 | 5.66 | mg/kg | L02, row 7 | 0 | 709.1 |
| L02-3050B | L02 | 3050B | 129 | 2 | 717.4 | 22.3 | 1175 | 3779 | 71.3 | 4520 | 5.98 | mg/kg | L02, row 8 | 0 | 717.4 |
| L02-3050B | L02 | 3050B | 129 | 3 | 713.7 | 22.1 | 1188 | 3831 | 75.7 | 4479 | 5.74 | mg/kg | L02, row 9 | 0 | 713.7 |
| L02-3050B | L02 | 3050B | 815 | 1 | 720.3 | 21.6 | 1183 | 3808 | 75.9 | 4430 | 5.95 | mg/kg | L02, row 10 | 0 | 720.3 |
| L02-3050B | L02 | 3050B | 815 | 2 | 718.4 | 22.1 | 1174 | 3832 | 71.2 | 4469 | 5.76 | mg/kg | L02, row 11 | 0 | 718.4 |
| L02-3050B | L02 | 3050B | 815 | 3 | 717.5 | 22.4 | 1183 | 3770 | 77.4 | 4496 | 6.06 | mg/kg | L02, row 12 | 0 | 717.5 |
| L02-HF | L02 | Total | 129 | 1 | 769.4 | 21.7 | 1268 | 4178 | 124 | 4528 |   | mg/kg | L02, row 16 | 0 | 769.4 |
| L02-HF | L02 | Total | 129 | 2 | 762.5 | 22.1 | 1251 | 4135 | 121 | 4462 |   | mg/kg | L02, row 17 | 0 | 762.5 |
| L02-HF | L02 | Total | 129 | 3 | 755.6 | 21.9 | 1254 | 4132 | 125 | 4495 |   | mg/kg | L02, row 18 | 0 | 755.6 |
| L02-HF | L02 | Total | 815 | 1 | 755.2 | 22.2 | 1261 | 4174 | 124 | 4526 |   | mg/kg | L02, row 19 | 0 | 755.2 |
| L02-HF | L02 | Total | 815 | 2 | 773.9 | 21.9 | 1247 | 4205 | 120 | 4501 |   | mg/kg | L02, row 20 | 0 | 773.9 |
| L02-HF | L02 | Total | 815 | 3 | 775.4 | 21.9 | 1234 | 4192 | 121 | 4591 |   | mg/kg | L02, row 21 | 0 | 775.4 |
| L03 | L03 | 3050B | 276 | 1 | 755.9 | 21.3 | 1191 | 4050 | 47.2 | 4168 | 6.23 | mg/kg | L03, row 7 | 0 | 755.9 |
| L03 | L03 | 3050B | 276 | 2 | 754.6 | 20.7 | 1163 | 4000 | 46.9 | 4216 | 6.43 | mg/kg | L03, row 8 | 0 | 754.6 |
| L03 | L03 | 3050B | 276 | 3 | 759 | 20.7 | 1188 | 4075 | 47.7 | 4229 | 6.19 | mg/kg | L03, row 9 | 0 | 759 |
| L03 | L03 | 3050B | 1131 | 1 | 812 | 21.4 | 1205 | 4270 | 54.6 | 4292 | 6.32 | mg/kg | L03, row 10 | 0 | 812 |
| L03 | L03 | 3050B | 1131 | 2 | 803.6 | 21.3 | 1216 | 4326 | 51.5 | 4306 | 6.18 | mg/kg | L03, row 11 | 0 | 803.6 |
| L03 | L03 | 3050B | 1131 | 3 | 812.3 | 21.9 | 1186 | 4377 | 55.8 | 4343 | 6.15 | mg/kg | L03, row 12 | 0 | 812.3 |
| L04 | L04 | 3050B | 214 | 1 | 673.2 | 21.5 | 1158 | 3959 | 61.5 | 4280 | 5.59 | mg/kg | L04, row 7 | 2.8 | 692.593 |
| L04 | L04 | 3050B | 214 | 2 | 701.8 | 21.1 | 1150 | 3914 | 62.1 | 4181 | 6.07 | mg/kg | L04, row 8 | 2.8 | 722.016 |
| L04 | L04 | 3050B | 214 | 3 | 715.8 | 20.9 | 1096 | 3952 | 56.6 | 4292 | 5.76 | mg/kg | L04, row 9 | 2.8 | 736.42 |
| L04 | L04 | 3050B | 861 | 1 | 719.8 | 20.8 | 1151 | 3947 | 69.4 | 4188 | 5.74 | mg/kg | L04, row 10 | 2.8 | 740.535 |
| L04 | L04 | 3050B | 861 | 2 | 712.8 | 21.2 | 1156 | 3959 | 59 | 4233 | 5.9 | mg/kg | L04, row 11 | 2.8 | 733.333 |
| L04 | L04 | 3050B | 861 | 3 | 718.3 | 21.1 | 1114 | 3911 | 69 | 4217 | 5.89 | mg/kg | L04, row 12 | 2.8 | 738.992 |
| L05-3050B | L05 | 3050B | 365 | 1 | 731.7 | 21.4 | 1152 | 4085 | 14.9 | 4361 | 6.4 | µg/g | L05, row 7 | 0 | 731.7 |
| L05-3050B | L05 | 3050B | 365 | 2 | 735.7 | 20.6 | 1164 | 3981 | 14.3 | 4294 | 6.27 | µg/g | L05, row 8 | 0 | 735.7 |
| L05-3050B | L05 | 3050B | 365 | 3 | 745.2 | 21.6 | 1184 | 4017 | 14.1 | 4411 | 6.24 | µg/g | L05, row 9 | 0 | 745.2 |
| L05-3050B | L05 | 3050B | 988 | 1 | 734 | 21.6 | 1155 | 3991 | 14.8 | 4181 | 6.43 | µg/g | L05, row 10 | 0 | 734 |
| L05-3050B | L05 | 3050B | 988 | 2 | 741 | 20.5 | 1169 | 3983 | 14.5 | 4438 | 6.38 | µg/g | L05, row 11 | 0 | 741 |
| L05-3050B | L05 | 3050B | 988 | 3 | 733 | 20.9 | 1154 | 3964 | 14.8 | 4292 | 6.29 | µg/g | L05, row 12 | 0 | 733 |
| L05-HF | L05 | Total | 365 | 1 | 789 | 21.1 | 1241 | 4115 | 116 | 4565 |   | µg/g | L05, row 16 | 0 | 789 |
| L05-HF | L05 | Total | 365 | 2 | 779.9 | 20.7 | 1232 | 4296 | 114 | 4559 |   | µg/g | L05, row 17 | 0 | 779.9 |
| L05-HF | L05 | Total | 365 | 3 | 764 | 20.9 | 1247 | 4132 | 116 | 4649 |   | µg/g | L05, row 18 | 0 | 764 |
| L05-HF | L05 | Total | 988 | 1 | 776.1 | 20.6 | 1241 | 4143 | 116 | 4716 |   | µg/g | L05, row 19 | 0 | 776.1 |
| L05-HF | L05 | Total | 988 | 2 | 767.7 | 20.8 | 1222 | 4226 | 114 | 4640 |   | µg/g | L05, row 20 | 0 | 767.7 |
| L05-HF | L05 | Total | 988 | 3 | 769.1 | 20.9 | 1274 | 4187 | 116 | 4670 |   | µg/g | L05, row 21 | 0 | 769.1 |
| L06 | L06 | 3050B | 101 | 1 | 756.6 | 22.1 | 1163 | 3983 | 20.5 | 4367 | 5.97 | mg/kg | L06, row 7 | 0 | 756.6 |
| L06 | L06 | 3050B | 101 | 2 | 771 | 21.2 | 1156 | 4104 | 22 | 4264 | 6 | mg/kg | L06, row 8 | 0 | 771 |
| L06 | L06 | 3050B | 101 | 3 | 773.5 | 21.9 | 1157 | 3997 | 20.9 | 4315 | 6.05 | mg/kg | L06, row 9 | 0 | 773.5 |
| L06 | L06 | 3050B | 672 | 1 | 758.4 | 21.6 | 1160 | 3942 | 22.2 | 4367 | 5.87 | mg/kg | L06, row 10 | 0 | 758.4 |
| L06 | L06 | 3050B | 672 | 2 | 755.6 | 21.7 | 1170 | 3983 | 19.9 | 4297 | 6.01 | mg/kg | L06, row 11 | 0 | 755.6 |
| L06 | L06 | 3050B | 672 | 3 | 777 | 21.7 | 1187 | 4002 | 20.5 | 4239 | 5.81 | mg/kg | L06, row 12 | 0 | 777 |
| L07 | L07 | 3050B | 436 | 1 | 744.9 | 24.6 | 1237 | 4094 | 37.2 | 4286 | 5.19 | mg/kg | L07, row 7 | 0 | 744.9 |
| L07 | L07 | 3050B | 436 | 2 | 749.4 | 24.2 | 1253 | 4107 | 40.7 | 4329 | 5.16 | mg/kg | L07, row 8 | 0 | 749.4 |
| L07 | L07 | 3050B | 436 | 3 | 755.7 | 24.8 | 1222 | 4080 | 37.9 | 4296 | 5.2 | mg/kg | L07, row 9 | 0 | 755.7 |
| L07 | L07 | 3050B | 1033 | 1 | 719.4 | 24.9 | 1220 | 3964 | 37.5 | 4266 | 5.18 | mg/kg | L07, row 10 | 0 | 719.4 |
| L07 | L07 | 3050B | 1033 | 2 | 730.9 | 24.7 | 1246 | 3983 | 36.7 | 4313 | 5.27 | mg/kg | L07, row 11 | 0 | 730.9 |
| L07 | L07 | 3050B | 1033 | 3 | 725.4 | 25.1 | 1244 | 3963 | 37.2 | 4184 | 5.12 | mg/kg | L07, row 12 | 0 | 725.4 |
| L08 | L08 | Total | 250 | 1 | 789 | 26 | 1276 | 4095 | 118 | 4823 | 6.14 | mg/kg | L08, row 7 | 0 | 789 |
| L08 | L08 | Total | 250 | 2 | 778.8 | 25.3 | 1254 | 4049 | 119 | 4721 | 6.09 | mg/kg | L08, row 8 | 0 | 778.8 |
| L08 | L08 | Total | 250 | 3 | 790.6 | 25.8 | 1237 | 4103 | 116 | 4911 | 6.26 | mg/kg | L08, row 9 | 0 | 790.6 |

… (51 more rows and more columns in the original file)

**Sheet: Decisions**

| Which result sets are accepted |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = accepted, 0 = left out, blank = not reported. Change a flag and the assigned values recalculate. QP-RM-14 section 3.3: only a technical cause removes data. |   |   |   |   |   |   |   |   |   |   |   |
| Data set | Heading used by the laboratory | Preparation actually used | Measurement | Compared with | As | Cd | Cu | Pb | Sb | Zn | Hg |
| L01 | Total Recoverable Metals | 3050B, HCl step | ICP-OES | 3050B | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| L02-3050B | Total Recoverable Metals | 3050B, HCl step | ICP-OES | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L02-HF | Total Metals | 3052, HF | ICP-OES | Total | 1 | 1 | 1 | 1 | 1 | 1 |   |
| L03 | Total Metals by ICP | 3050B, HCl step | ICP-OES | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L04 | Metals, EPA 6010D | 3050B, HCl step | ICP-OES | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L05-3050B | Total Metals (hot block) | 3050B, no HCl | ICP-MS | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L05-HF | Total Metals (closed vessel) | Closed vessel, HF | ICP-MS | Total | 1 | 1 | 1 | 1 | 1 | 1 |   |
| L06 | Total Metals by ICP-MS | 3050B, no HCl | ICP-MS | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L07 | Total Metals | 3050B, HCl step | ICP-OES | 3050B | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| L08 | Acid Digestible Metals | 3052, HF | ICP-OES | Total | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| L09-3050B | Method A | 3050B, HCl step | ICP-OES | 3050B | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| L09-HF | Method B | Closed vessel, HF | ICP-OES | Total | 1 | 0 | 1 | 1 | 1 | 1 |   |
| L10-3050B | Acid digestion - hot block | 3050B, no HCl | ICP-MS | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| L10-HF | Acid digestion - microwave | 3052, HF | ICP-MS | Total | 1 | 1 | 1 | 1 | 1 | 1 |   |
| L11 | Total Metals by ICP-MS | 3050B, no HCl | ICP-MS | 3050B | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L12 | XRF, major and trace oxides | None, pressed pellet | WDXRF | Total | 1 |   | 1 | 1 | 1 | 1 |   |
| L13 | Neutron activation | None | INAA | Total | 1 | 1 |   |   | 1 | 1 |   |
| L14 | XRF elements | None, pressed pellet | EDXRF | Total | 0 |   | 1 | 1 | 1 | 1 |   |
| Sets are grouped by the preparation in the questionnaire, not by the heading on the return. Mercury is grouped on its own because it was run on separate portions (EPA 7471B or 7473), except L10. |   |   |   |   |   |   |   |   |   |   |   |
| Cause for every 0, and for units and sets handled differently |   |   |   |   |   |   |   |   |   |   |   |
| Item | What | Element |   | Cause shown by the records |   |   |   |   |   |   |   |
| Units 1131, 1148, 1162 | Half the results of L03, L12 and L09 (both sets) | All |   | These units were filled on day 3, after the hopper was vibrated. That fill is withdrawn (sheets Fill\_record, Homogeneity), so they are not the released lot. Each laboratory keeps its released unit, 3 results. |   |   |   |   |   |   |   |
| L01 | Cadmium set mean | Cd |   | Read at Cd 228.802 nm. Arsenic has a line at 228.812 nm. Questionnaire: no interelement correction for Cd. |   |   |   |   |   |   |   |
| L07 | Cadmium set mean | Cd |   | Read at Cd 228.802 nm. Corrections listed are Fe, Al and Ti only. Arsenic not corrected. |   |   |   |   |   |   |   |
| L08 | Cadmium set mean | Cd |   | Read at Cd 228.802 nm. Corrections listed are Fe and Al only. Arsenic not corrected. |   |   |   |   |   |   |   |
| L09 (both sets) | Cadmium set means | Cd |   | Read at Cd 228.802 nm on the manufacturer's default method. Arsenic not corrected. |   |   |   |   |   |   |   |
| L14 | Arsenic set mean | As |   | EDXRF read on As K-alpha, which lies on Pb L-alpha. The lead correction was set up for soils up to 500 mg/kg Pb. This soil holds about 4,100 mg/kg. |   |   |   |   |   |   |   |
| L07 | Mercury set mean | Hg |   | Portions were oven dried at 105 °C overnight before weighing. Mercury is lost on heating (sheet Short\_term shows loss even at 60 °C). |   |   |   |   |   |   |   |
| L10 | Mercury set mean | Hg |   | Measured on the open-vessel 3050B digest, not by a mercury method. Gold was added only at dilution. The same run recovered 83 % on CM-19. |   |   |   |   |   |   |   |
| L06 and L11 | Metals counted once | All but Hg |   | Same preparation batch HB-6031-14, same run M3-260317, same calibration 26-Q1-07: one data set. All results from both are averaged. Mercury was run separately by each and counts twice. |   |   |   |   |   |   |   |
| L04, L13 | Moisture correction | All reported |   | Reported as received. Divided by (1 - moisture), using the moisture each laboratory measured. |   |   |   |   |   |   |   |
| L12 | Oxide conversion | All reported |   | Reported as oxides in wt %. Converted with the factors on Inputs. |   |   |   |   |   |   |   |
| L07 | Copper kept | Cu |   | Highest of nine, and a Grubbs test marks it. No technical cause is in the records, so it stays (QP-RM-14 section 3.3). |   |   |   |   |   |   |   |

**Sheet: Assign\_3050B**

| Assigned values, acid-extractable by EPA 3050B |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Unweighted mean of accepted data-set means, released units only (QP-RM-14 section 4) |   |   |   |   |   |   |
| 1. Data-set mean, released units, mg/kg dry |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L01 | 729.917 | 25.6667 | 1160.33 | 3893.67 | 59.8333 | 4430.83 |
| L02-3050B | 716.067 | 22.1833 | 1178.67 | 3808.33 | 73.7833 | 4476.17 |
| L03 | 756.5 | 20.9 | 1180.67 | 4041.67 | 47.2667 | 4204.33 |
| L04 | 727.315 | 21.7078 | 1170.27 | 4053.84 | 64.7462 | 4353.74 |
| L05-3050B | 736.767 | 21.1 | 1163 | 4003.5 | 14.5667 | 4329.5 |
| L06 and L11 (one set) | 763.125 | 21.6417 | 1174 | 3997.83 | 21.675 | 4307.58 |
| L07 | 737.617 | 24.7167 | 1237 | 4031.83 | 37.8667 | 4279 |
| L09-3050B | 741.733 | 26.5 | 1183.33 | 3963.67 | 55.3667 | 4415.67 |
| L10-3050B | 749.033 | 21.0333 | 1169.17 | 3929.67 | 17.7 | 4257 |
| 2. Number of results |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L01 | 6 | 6 | 6 | 6 | 6 | 6 |
| L02-3050B | 6 | 6 | 6 | 6 | 6 | 6 |
| L03 | 3 | 3 | 3 | 3 | 3 | 3 |
| L04 | 6 | 6 | 6 | 6 | 6 | 6 |
| L05-3050B | 6 | 6 | 6 | 6 | 6 | 6 |
| L06 and L11 (one set) | 12 | 12 | 12 | 12 | 12 | 12 |
| L07 | 6 | 6 | 6 | 6 | 6 | 6 |
| L09-3050B | 3 | 3 | 3 | 3 | 3 | 3 |
| L10-3050B | 6 | 6 | 6 | 6 | 6 | 6 |
| 3. Standard deviation of results within the set |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L01 | 9.8378 | 0.3386 | 18.0518 | 71.9491 | 1.8737 | 64.3907 |
| L02-3050B | 4.0332 | 0.343 | 7.1181 | 27.8328 | 2.8548 | 30.5903 |
| L03 | 2.2605 | 0.3464 | 15.3731 | 38.1881 | 0.4041 | 32.1299 |
| L04 | 18.2425 | 0.252 | 26.7312 | 22.6867 | 5.3844 | 47.5189 |
| L05-3050B | 5.2477 | 0.498 | 12.1984 | 43.5144 | 0.3204 | 93.942 |
| L06 and L11 (one set) | 14.4356 | 0.2644 | 13.2528 | 55.6333 | 1.4623 | 50.3415 |
| L07 | 14.4576 | 0.3061 | 13.4164 | 68.6423 | 1.4431 | 51.3576 |
| L09-3050B | 5.116 | 0.5196 | 13.3167 | 29.2632 | 2.3965 | 14.2945 |
| L10-3050B | 8.3708 | 0.2733 | 24.1613 | 92.2728 | 0.6261 | 90.1909 |
| 4. Accepted? (from Decisions) |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L01 | 1 | 0 | 1 | 1 | 1 | 1 |
| L02-3050B | 1 | 1 | 1 | 1 | 1 | 1 |
| L03 | 1 | 1 | 1 | 1 | 1 | 1 |
| L04 | 1 | 1 | 1 | 1 | 1 | 1 |
| L05-3050B | 1 | 1 | 1 | 1 | 1 | 1 |
| L06 and L11 (one set) | 1 | 1 | 1 | 1 | 1 | 1 |
| L07 | 1 | 0 | 1 | 1 | 1 | 1 |
| L09-3050B | 1 | 0 | 1 | 1 | 1 | 1 |
| L10-3050B | 1 | 1 | 1 | 1 | 1 | 1 |
| 5. Means that enter the assigned value |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L01 | 729.917 |   | 1160.33 | 3893.67 | 59.8333 | 4430.83 |
| L02-3050B | 716.067 | 22.1833 | 1178.67 | 3808.33 | 73.7833 | 4476.17 |
| L03 | 756.5 | 20.9 | 1180.67 | 4041.67 | 47.2667 | 4204.33 |
| L04 | 727.315 | 21.7078 | 1170.27 | 4053.84 | 64.7462 | 4353.74 |
| L05-3050B | 736.767 | 21.1 | 1163 | 4003.5 | 14.5667 | 4329.5 |
| L06 and L11 (one set) | 763.125 | 21.6417 | 1174 | 3997.83 | 21.675 | 4307.58 |
| L07 | 737.617 |   | 1237 | 4031.83 | 37.8667 | 4279 |
| L09-3050B | 741.733 |   | 1183.33 | 3963.67 | 55.3667 | 4415.67 |
| L10-3050B | 749.033 | 21.0333 | 1169.17 | 3929.67 | 17.7 | 4257 |
| 6. Assigned value and characterization uncertainty |   |   |   |   |   |   |
|   | As | Cd | Cu | Pb | Sb | Zn |
| Number of data sets | 9 | 6 | 9 | 9 | 9 | 9 |

… (27 more rows in the original file)

**Sheet: Assign\_Total**

| Assigned values, total |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Unweighted mean of accepted data-set means, released units only (QP-RM-14 section 4) |   |   |   |   |   |   |
| 1. Data-set mean, released units, mg/kg dry |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L02-HF | 765.333 | 21.95 | 1252.5 | 4169.33 | 122.5 | 4517.17 |
| L05-HF | 774.3 | 20.8333 | 1242.83 | 4183.17 | 115.333 | 4633.17 |
| L08 | 780.5 | 25.75 | 1248.5 | 4091.83 | 117.5 | 4790 |
| L09-HF | 749.067 | 26.7 | 1204.67 | 4104 | 113 | 4701 |
| L10-HF | 796.45 | 22.3167 | 1228.33 | 4224.83 | 124.833 | 4622.17 |
| L12 | 779.865 |   | 1215.88 | 3983.42 | 119.289 | 4598.4 |
| L13 | 757.299 | 22.6838 |   |   | 116.752 | 4479.83 |
| L14 | 856.667 |   | 1245.33 | 4108.5 | 113 | 4643.17 |
| 2. Number of results |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L02-HF | 6 | 6 | 6 | 6 | 6 | 6 |
| L05-HF | 6 | 6 | 6 | 6 | 6 | 6 |
| L08 | 6 | 6 | 6 | 6 | 6 | 6 |
| L09-HF | 3 | 3 | 3 | 3 | 3 | 3 |
| L10-HF | 6 | 6 | 6 | 6 | 6 | 6 |
| L12 | 3 | 0 | 3 | 3 | 3 | 3 |
| L13 | 6 | 6 | 0 | 0 | 6 | 6 |
| L14 | 6 | 0 | 6 | 6 | 6 | 6 |
| 3. Standard deviation of results within the set |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L02-HF | 8.9075 | 0.1761 | 11.7431 | 29.8507 | 2.0736 | 43.4576 |
| L05-HF | 9.2453 | 0.1751 | 17.5888 | 68.4965 | 1.0328 | 61.0947 |
| L08 | 9.783 | 0.3017 | 16.2327 | 47.4359 | 1.3784 | 76.6055 |
| L09-HF | 4.3593 | 0.2646 | 6.8069 | 44.9778 | 1 | 12.2882 |
| L10-HF | 16.7229 | 0.2137 | 8.7101 | 41.5664 | 3.4303 | 45.4859 |
| L12 | 14.0135 | 0 | 10.3853 | 32.3317 | 0.7969 | 42.6812 |
| L13 | 7.16 | 0.5443 | 0 | 0 | 2.7071 | 76.9393 |
| L14 | 12.4478 | 0 | 20.432 | 43.6245 | 4.0497 | 29.349 |
| 4. Accepted? (from Decisions) |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L02-HF | 1 | 1 | 1 | 1 | 1 | 1 |
| L05-HF | 1 | 1 | 1 | 1 | 1 | 1 |
| L08 | 1 | 0 | 1 | 1 | 1 | 1 |
| L09-HF | 1 | 0 | 1 | 1 | 1 | 1 |
| L10-HF | 1 | 1 | 1 | 1 | 1 | 1 |
| L12 | 1 | 0 | 1 | 1 | 1 | 1 |
| L13 | 1 | 1 | 0 | 0 | 1 | 1 |
| L14 | 0 | 0 | 1 | 1 | 1 | 1 |
| 5. Means that enter the assigned value |   |   |   |   |   |   |
| Data set | As | Cd | Cu | Pb | Sb | Zn |
| L02-HF | 765.333 | 21.95 | 1252.5 | 4169.33 | 122.5 | 4517.17 |
| L05-HF | 774.3 | 20.8333 | 1242.83 | 4183.17 | 115.333 | 4633.17 |
| L08 | 780.5 |   | 1248.5 | 4091.83 | 117.5 | 4790 |
| L09-HF | 749.067 |   | 1204.67 | 4104 | 113 | 4701 |
| L10-HF | 796.45 | 22.3167 | 1228.33 | 4224.83 | 124.833 | 4622.17 |
| L12 | 779.865 |   | 1215.88 | 3983.42 | 119.289 | 4598.4 |
| L13 | 757.299 | 22.6838 |   |   | 116.752 | 4479.83 |
| L14 |   |   | 1245.33 | 4108.5 | 113 | 4643.17 |
| 6. Assigned value and characterization uncertainty |   |   |   |   |   |   |
|   | As | Cd | Cu | Pb | Sb | Zn |
| Number of data sets | 7 | 4 | 7 | 7 | 8 | 8 |
| Assigned value, mg/kg | 771.831 | 21.9459 | 1234.01 | 4123.58 | 117.776 | 4623.11 |
| Standard deviation of set means, mg/kg | 15.9347 | 0.7999 | 18.1656 | 78.6976 | 4.2615 | 97.6783 |
| u(char) = s/√n, mg/kg | 6.0228 | 0.4 | 6.866 | 29.7449 | 1.5067 | 34.5345 |
| u(char), % | 0.7803 | 1.8225 | 0.5564 | 0.7213 | 1.2793 | 0.747 |
| s of set means, % | 2.0645 | 3.6451 | 1.4721 | 1.9085 | 3.6183 | 2.1128 |

… (16 more rows in the original file)

**Sheet: Assign\_Hg**

| Assigned value, mercury |   |   |
|---|---|---|
| Unweighted mean of accepted data-set means, released units only (QP-RM-14 section 4) |   |   |
| 1. Data-set mean, released units, mg/kg dry |   |   |
| Data set | Hg |   |
| L01 (7471B) | 6.3183 |   |
| L02 (7471B) | 5.8583 |   |
| L03 (7473) | 6.2833 |   |
| L04 (7471B) | 5.9928 |   |
| L05 (7473) | 6.335 |   |
| L06 (7471B) | 5.9517 |   |
| L07 (7471B, oven dried) | 5.1867 |   |
| L08 (7473) | 6.165 |   |
| L09 (7471B) | 6.3233 |   |
| L10 (3050B digest, ICP-MS) | 4.245 |   |
| L11 (7473) | 5.9817 |   |
| 2. Number of results |   |   |
| Data set | Hg |   |
| L01 (7471B) | 6 |   |
| L02 (7471B) | 6 |   |
| L03 (7473) | 3 |   |
| L04 (7471B) | 6 |   |
| L05 (7473) | 6 |   |
| L06 (7471B) | 6 |   |
| L07 (7471B, oven dried) | 6 |   |
| L08 (7473) | 6 |   |
| L09 (7471B) | 3 |   |
| L10 (3050B digest, ICP-MS) | 6 |   |
| L11 (7473) | 6 |   |
| 3. Standard deviation of results within the set |   |   |
| Data set | Hg |   |
| L01 (7471B) | 0.0917 |   |
| L02 (7471B) | 0.1593 |   |
| L03 (7473) | 0.1286 |   |
| L04 (7471B) | 0.17 |   |
| L05 (7473) | 0.0782 |   |
| L06 (7471B) | 0.0922 |   |
| L07 (7471B, oven dried) | 0.0497 |   |
| L08 (7473) | 0.0641 |   |
| L09 (7471B) | 0.1704 |   |
| L10 (3050B digest, ICP-MS) | 0.2098 |   |
| L11 (7473) | 0.0717 |   |
| 4. Accepted? (from Decisions) |   |   |
| Data set | Hg |   |
| L01 (7471B) | 1 |   |
| L02 (7471B) | 1 |   |
| L03 (7473) | 1 |   |
| L04 (7471B) | 1 |   |
| L05 (7473) | 1 |   |
| L06 (7471B) | 1 |   |
| L07 (7471B, oven dried) | 0 |   |
| L08 (7473) | 1 |   |
| L09 (7471B) | 1 |   |
| L10 (3050B digest, ICP-MS) | 0 |   |
| L11 (7473) | 1 |   |
| 5. Means that enter the assigned value |   |   |
| Data set | Hg |   |
| L01 (7471B) | 6.3183 |   |
| L02 (7471B) | 5.8583 |   |
| L03 (7473) | 6.2833 |   |
| L04 (7471B) | 5.9928 |   |

… (38 more rows in the original file)

**Sheet: Effects**

| Effect of every exclusion and correction on the assigned value |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| QP-RM-14 section 3.4. "If restored" puts the one item back and leaves everything else as certified. |   |   |   |   |   |   |
| Item | Value | Element | Mean of the item, mg/kg | Value as certified, mg/kg | Value if restored, mg/kg | Change, % |
| Withdrawn units 1131, 1148, 1162 put back | 3050B | As |   | 739.786 | 745.523 | 0.7755 |
| Withdrawn units 1131, 1148, 1162 put back | 3050B | Cd |   | 21.4277 | 21.4805 | 0.2463 |
| Withdrawn units 1131, 1148, 1162 put back | 3050B | Cu |   | 1179.6 | 1180.97 | 0.1162 |
| Withdrawn units 1131, 1148, 1162 put back | 3050B | Pb |   | 3969.33 | 4002.59 | 0.8379 |
| Withdrawn units 1131, 1148, 1162 put back | 3050B | Zn |   | 4339.31 | 4351.22 | 0.2744 |
| Withdrawn units 1131, 1148, 1162 put back | Mercury | Hg |   | 6.1344 | 6.1249 | -0.154 |
| Withdrawn units 1131, 1148, 1162 put back | Total | As |   | 771.831 | 777.168 | 0.6915 |
| Withdrawn units 1131, 1148, 1162 put back | Total | Cu |   | 1234.01 | 1235.42 | 0.1149 |
| Withdrawn units 1131, 1148, 1162 put back | Total | Pb |   | 4123.58 | 4168.55 | 1.0906 |
| Withdrawn units 1131, 1148, 1162 put back | Total | Sb |   | 117.776 | 118.69 | 0.7763 |
| Withdrawn units 1131, 1148, 1162 put back | Total | Zn |   | 4623.11 | 4640.77 | 0.382 |
| Withdrawn units 1131, 1148, 1162 put back | Total | Cd |   | 21.9459 | 21.9459 | 0 |
| L01 cadmium restored | 3050B | Cd | 25.6667 | 21.4277 | 22.0333 | 2.8261 |
| L07 cadmium restored | 3050B | Cd | 24.7167 | 21.4277 | 21.8975 | 2.1927 |
| L09-3050B cadmium restored | 3050B | Cd | 26.5 | 21.4277 | 22.1523 | 3.3817 |
| L08 cadmium restored | Total | Cd | 25.75 | 21.9459 | 22.7068 | 3.4668 |
| L09-HF cadmium restored | Total | Cd | 26.7 | 21.9459 | 22.8968 | 4.3325 |
| L14 arsenic restored | Total | As | 856.667 | 771.831 | 782.435 | 1.3739 |
| L07 mercury restored | Mercury | Hg | 5.1867 | 6.1344 | 6.0396 | -1.5449 |
| L10 mercury restored | Mercury | Hg | 4.245 | 6.1344 | 5.9454 | -3.08 |
| L01, L07 and L09-3050B cadmium all restored | 3050B | Cd |   | 21.4277 | 22.8277 | 6.5337 |
| L08 and L09-HF cadmium both restored | Total | Cd |   | 21.9459 | 23.3723 | 6.4994 |
| L07 and L10 mercury both restored | Mercury | Hg |   | 6.1344 | 5.8765 | -4.2045 |
| L06 and L11 counted as two sets | 3050B | As |   | 739.786 | 742.12 | 0.3155 |
| L06 and L11 counted as two sets | 3050B | Cd |   | 21.4277 | 21.4583 | 0.1427 |
| L06 and L11 counted as two sets | 3050B | Cu |   | 1179.6 | 1179.04 | -0.0475 |
| L06 and L11 counted as two sets | 3050B | Pb |   | 3969.33 | 3972.18 | 0.0718 |
| L06 and L11 counted as two sets | 3050B | Zn |   | 4339.31 | 4336.14 | -0.0731 |
| L04 left as received (no moisture correction) | 3050B | As | 727.315 | 739.786 | 737.523 | -0.3059 |
| L04 left as received (no moisture correction) | 3050B | Cd | 21.7078 | 21.4277 | 21.3264 | -0.4728 |
| L04 left as received (no moisture correction) | 3050B | Cu | 1170.27 | 1179.6 | 1175.96 | -0.3086 |
| L04 left as received (no moisture correction) | 3050B | Pb | 4053.84 | 3969.33 | 3956.72 | -0.3177 |
| L04 left as received (no moisture correction) | 3050B | Zn | 4353.74 | 4339.31 | 4325.77 | -0.3121 |
| L04 left as received (no moisture correction) | Mercury | Hg | 5.9928 | 6.1344 | 6.1157 | -0.3039 |
| L13 left as received (no moisture correction) | Total | As | 757.299 | 771.831 | 769.126 | -0.3504 |
| L13 left as received (no moisture correction) | Total | Sb | 116.752 | 117.776 | 117.411 | -0.3098 |
| L13 left as received (no moisture correction) | Total | Zn | 4479.83 | 4623.11 | 4609.11 | -0.3028 |
| L07 copper left out (it is kept) | 3050B | Cu | 1237 | 1179.6 | 1172.43 | -0.6082 |

**Sheet: Prep\_comparison**

| Why one value per element does not work: 3050B against total |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Difference between the two assigned values, and the same difference inside the four laboratories that ran both preparations |   |   |   |   |   |   |
|   | As | Cd | Cu | Pb | Sb | Zn |
| 3050B, mean of accepted sets, mg/kg | 739.786 | 21.4277 | 1179.6 | 3969.33 | 43.645 | 4339.31 |
| Total, mean of accepted sets, mg/kg | 771.831 | 21.9459 | 1234.01 | 4123.58 | 117.776 | 4623.11 |
| 3050B as % of total | 95.8482 | 97.6385 | 95.5914 | 96.2593 | 37.0576 | 93.8613 |
| Total above 3050B, % | 4.3316 | 2.4186 | 4.6119 | 3.886 | 169.85 | 6.5402 |
| p, two-sample t (Welch) | 0.0014 | 0.3123 | 0.0001 | 0.002 | 0 | 0 |
| Same laboratory, both preparations: total above 3050B, % (released units) |   |   |   |   |   |   |
| Laboratory | As | Cd | Cu | Pb | Sb | Zn |
| L02 | 6.8802 | -1.0518 | 6.2641 | 9.4792 | 66.0267 | 0.916 |
| L05 | 5.0943 | -1.2638 | 6.8644 | 4.4877 | 691.762 | 7.0139 |
| L09 | 0.9887 | 0.7547 | 1.8028 | 3.5405 | 104.094 | 6.4618 |
| L10 | 6.3304 | 6.1014 | 5.0606 | 7.5112 | 605.273 | 8.578 |
| Cadmium for L09 is affected by arsenic in both sets, so only the difference is informative. |   |   |   |   |   |   |

**Sheet: Homogeneity**

| Between-unit homogeneity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw data copied from RM2507\_homogeneity.xlsx. One-way analysis of variance on 3 portions per unit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw data, mg/kg dry |   |   |   |   |   |   |   |   |   | Unit means, mg/kg dry |   |   |   |   |   |
| Run position | Fill no. | Portion | As | Cd | Cu | Pb | Sb | Zn | Hg | Fill no. | Released? (1/0) | As | Cd | Cu | Pb |
| 1 | 322 | C | 741 | 21.58 | 1160 | 3942 | 116.6 | 4339 | 6.138 | 31 | 1 | 745.8 | 21.7333 | 1166 | 3915.33 |
| 2 | 913 | C | 727.7 | 21.57 | 1180 | 3941 | 116.7 | 4239 | 6.121 | 117 | 1 | 732.633 | 21.3633 | 1171.67 | 3921 |
| 3 | 1017 | A | 742.9 | 21.12 | 1168 | 3931 | 117.4 | 4340 | 5.995 | 169 | 1 | 738.567 | 21.6867 | 1182 | 3940 |
| 4 | 268 | C | 733.8 | 21.64 | 1167 | 3987 | 114.2 | 4277 | 6.134 | 268 | 1 | 740.633 | 21.6167 | 1172 | 3987.67 |
| 5 | 31 | A | 740.3 | 21.82 | 1158 | 3860 | 118.6 | 4270 | 6.148 | 322 | 1 | 746.567 | 21.5133 | 1162 | 3968 |
| 6 | 1017 | C | 742.4 | 22.19 | 1186 | 3830 | 118.1 | 4280 | 5.849 | 409 | 1 | 737.2 | 21.32 | 1174.67 | 3951 |
| 7 | 487 | A | 731.8 | 21.94 | 1162 | 3854 | 119 | 4331 | 5.912 | 487 | 1 | 743.033 | 22.05 | 1166 | 3891 |
| 8 | 409 | C | 746.1 | 21.21 | 1182 | 3895 | 114 | 4305 | 6.137 | 561 | 1 | 752.633 | 21.5733 | 1172.33 | 3974 |
| 9 | 851 | B | 726.1 | 21.57 | 1140 | 3932 | 117.5 | 4339 | 5.745 | 624 | 1 | 741.033 | 21.74 | 1161.33 | 3923.67 |
| 10 | 760 | C | 739.7 | 21.49 | 1154 | 3908 | 111.5 | 4292 | 6.235 | 719 | 1 | 729.033 | 21.46 | 1175 | 3936.67 |
| 11 | 561 | B | 743.8 | 21.68 | 1154 | 4022 | 115.9 | 4283 | 5.748 | 760 | 1 | 732.867 | 21.71 | 1159.33 | 3924.67 |
| 12 | 169 | A | 737.4 | 21.27 | 1171 | 3942 | 121 | 4309 | 5.953 | 851 | 1 | 727.133 | 21.4767 | 1160 | 3931 |
| 13 | 487 | B | 752.2 | 22.28 | 1157 | 3892 | 116.6 | 4351 | 6.052 | 913 | 1 | 734.4 | 21.8433 | 1176 | 3929.33 |
| 14 | 322 | B | 746.8 | 21.76 | 1173 | 3973 | 115 | 4360 | 6.027 | 1002 | 1 | 734.6 | 21.64 | 1173.67 | 3971.67 |
| 15 | 1017 | B | 747.3 | 21.97 | 1175 | 3956 | 116.8 | 4416 | 5.972 | 1017 | 1 | 744.2 | 21.76 | 1176.33 | 3905.67 |
| 16 | 760 | B | 734.4 | 22.08 | 1164 | 3922 | 117.6 | 4381 | 6.16 | 1077 | 1 | 745.767 | 21.6867 | 1175.67 | 3941.33 |
| 17 | 624 | C | 738.2 | 21.36 | 1151 | 3939 | 119.7 | 4261 | 5.887 | 1109 | 0 | 780.733 | 22.04 | 1190.33 | 4228 |
| 18 | 719 | B | 734.3 | 21.25 | 1197 | 3894 | 117.9 | 4339 | 5.728 | 1173 | 0 | 780.1 | 22.2967 | 1201.33 | 4259 |
| 19 | 268 | B | 748.4 | 22.15 | 1175 | 3917 | 119.8 | 4277 | 6.177 |   |   |   |   |   |   |
| 20 | 268 | A | 739.7 | 21.06 | 1174 | 4059 | 119.9 | 4257 | 5.989 |   |   |   |   |   |   |
| 21 | 1173 | B | 774.9 | 21.96 | 1185 | 4213 | 121.7 | 4399 | 6.316 |   |   |   |   |   |   |
| 22 | 169 | C | 744.6 | 21.37 | 1195 | 3953 | 119.4 | 4359 | 6.306 | Variance within each unit |   |   |   |   |   |
| 23 | 409 | A | 727.3 | 21.49 | 1173 | 3975 | 116.4 | 4336 | 6.02 | Fill no. | Released? (1/0) | As | Cd | Cu | Pb |
| 24 | 1077 | B | 738 | 21.79 | 1175 | 4015 | 113 | 4296 | 6.309 | 31 | 1 | 95.79 | 0.0497 | 73 | 2297.33 |
| 25 | 169 | B | 733.7 | 22.42 | 1180 | 3925 | 119.3 | 4253 | 6.271 | 117 | 1 | 289.303 | 0.1752 | 60.3333 | 1083 |
| 26 | 719 | A | 729.3 | 21.65 | 1187 | 3974 | 117 | 4368 | 6.073 | 169 | 1 | 30.7233 | 0.4058 | 147 | 199 |
| 27 | 561 | A | 756.6 | 21.45 | 1185 | 3922 | 113.1 | 4293 | 5.968 | 268 | 1 | 53.9433 | 0.2974 | 19 | 5041.33 |
| 28 | 913 | A | 747.8 | 21.97 | 1179 | 3920 | 114.6 | 4374 | 5.891 | 322 | 1 | 29.7433 | 0.0817 | 103 | 571 |
| 29 | 1002 | B | 734.8 | 21.27 | 1157 | 4060 | 114.9 | 4346 | 5.902 | 409 | 1 | 89.11 | 0.0223 | 44.3333 | 2368 |
| 30 | 1109 | B | 773.1 | 22.11 | 1189 | 4201 | 127.7 | 4485 | 6.074 | 487 | 1 | 107.243 | 0.0397 | 133 | 1333 |
| 31 | 117 | A | 713 | 21.3 | 1174 | 3883 | 116.2 | 4230 | 6.072 | 561 | 1 | 58.7233 | 0.0134 | 264.333 | 2512 |
| 32 | 851 | A | 737.6 | 21.54 | 1166 | 3917 | 119 | 4347 | 6.013 | 624 | 1 | 41.4233 | 0.1099 | 92.3333 | 1265.33 |
| 33 | 624 | B | 748.4 | 21.89 | 1170 | 3949 | 118.9 | 4310 | 6.291 | 719 | 1 | 29.2133 | 0.0403 | 892 | 1621.33 |
| 34 | 719 | C | 723.5 | 21.48 | 1141 | 3942 | 115.1 | 4330 | 5.991 | 760 | 1 | 59.5233 | 0.1039 | 25.3333 | 329.333 |
| 35 | 561 | C | 757.5 | 21.59 | 1178 | 3978 | 114.4 | 4294 | 6.08 | 851 | 1 | 99.8033 | 0.0186 | 316 | 183 |
| 36 | 1002 | C | 727.5 | 22.09 | 1182 | 3971 | 118.6 | 4310 | 6.169 | 913 | 1 | 134.67 | 0.0561 | 37 | 114.333 |
| 37 | 1109 | A | 781.5 | 21.68 | 1174 | 4223 | 125.6 | 4387 | 6.148 | 1002 | 1 | 49.03 | 0.1729 | 208.333 | 7744.33 |
| 38 | 1173 | C | 784.1 | 22.29 | 1224 | 4321 | 121.7 | 4438 | 5.95 | 1017 | 1 | 7.27 | 0.3193 | 82.3333 | 4450.33 |
| 39 | 851 | C | 717.7 | 21.32 | 1174 | 3944 | 116.7 | 4242 | 5.737 | 1077 | 1 | 140.303 | 0.046 | 1.3333 | 10876.3 |
| 40 | 1077 | C | 739.9 | 21.83 | 1175 | 3987 | 114 | 4319 | 6.179 | 1109 | 0 | 53.0033 | 0.1093 | 290.333 | 889 |
| 41 | 1173 | A | 781.3 | 22.64 | 1195 | 4243 | 124.3 | 4416 | 5.929 | 1173 | 0 | 22.24 | 0.1156 | 410.333 | 3108 |
| 42 | 31 | B | 757.1 | 21.9 | 1165 | 3942 | 116.5 | 4309 | 6.391 |   |   |   |   |   |   |
| 43 | 117 | C | 742.9 | 21.81 | 1163 | 3940 | 121.5 | 4400 | 6.022 |   |   |   |   |   |   |
| 44 | 1109 | C | 787.6 | 22.33 | 1208 | 4260 | 122.8 | 4397 | 6.153 | Released lot: 16 units, fill numbers below 1105. These enter the budget |   |   |   |   |   |
| 45 | 1002 | A | 741.5 | 21.56 | 1182 | 3884 | 113.1 | 4326 | 5.958 |   |   | As | Cd | Cu | Pb |
| 46 | 487 | C | 745.1 | 21.93 | 1179 | 3927 | 115.4 | 4382 | 5.934 | Units, a |   | 16 | 16 | 16 | 16 |
| 47 | 913 | B | 727.7 | 21.99 | 1169 | 3927 | 113.6 | 4266 | 5.976 | Mean, mg/kg |   | 739.131 | 21.6358 | 1170.25 | 3938.25 |
| 48 | 409 | B | 738.2 | 21.26 | 1169 | 3983 | 116.4 | 4364 | 5.983 | MS between |   | 149.447 | 0.1021 | 141.711 | 2109.13 |
| 49 | 117 | B | 742 | 20.98 | 1178 | 3940 | 117.6 | 4289 | 6.098 | MS within |   | 82.2385 | 0.122 | 156.167 | 2624.31 |
| 50 | 760 | A | 724.5 | 21.56 | 1160 | 3944 | 114 | 4383 | 6.131 | F |   | 1.8172 | 0.8368 | 0.9074 | 0.8037 |
| 51 | 624 | A | 736.5 | 21.97 | 1163 | 3883 | 119.1 | 4346 | 6.064 | p |   | 0.0766 | 0.633 | 0.5644 | 0.6656 |
| 52 | 1077 | A | 759.4 | 21.44 | 1177 | 3822 | 119.8 | 4339 | 5.977 | Within-unit (repeatability), % |   | 1.2269 | 1.6146 | 1.0679 | 1.3008 |
| 53 | 322 | A | 751.9 | 21.2 | 1153 | 3989 | 119.1 | 4311 | 6.124 | s(bb) = √((MSB-MSW)/3), %, 0 if negative |   | 0.6404 | 0 | 0 | 0 |
| 54 | 31 | C | 740 | 21.48 | 1175 | 3944 | 114.6 | 4307 | 6.216 | u\*(bb), %, smallest effect the design can hide |   | 0.3542 | 0.4661 | 0.3083 | 0.3755 |
|   |   |   |   |   |   |   |   |   |   | u(bb) used = larger of the two, % |   | 0.6404 | 0.4661 | 0.3083 | 0.3755 |
|   |   |   |   |   |   |   |   |   |   | p of trend with fill number |   | 0.4863 | 0.4145 | 0.8126 | 0.8163 |

… (17 more rows and more columns in the original file)

**Sheet: Small\_portion**

| Scatter at 0.1 g and 0.5 g, unit 590 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Raw data copied from RM2507\_homogeneity.xlsx, sheet Small portion check |   |   |   |   |   |   |   |
| Portion mass, g | No. | Test mass, g | As | Cd | Cu | Pb | Zn |
| 0.1 | 1 | 0.1034 | 811 | 20.81 | 1206 | 4004 | 4280 |
| 0.1 | 2 | 0.0975 | 722 | 21.36 | 1166 | 4026 | 4451 |
| 0.1 | 3 | 0.1033 | 668.9 | 22.28 | 1137 | 3459 | 4380 |
| 0.1 | 4 | 0.1028 | 725 | 20.8 | 1200 | 3904 | 4227 |
| 0.1 | 5 | 0.1031 | 697.9 | 22.59 | 1224 | 4367 | 4339 |
| 0.1 | 6 | 0.0984 | 749 | 20.22 | 1170 | 3643 | 4091 |
| 0.1 | 7 | 0.0966 | 763.7 | 22.69 | 1157 | 4211 | 4535 |
| 0.1 | 8 | 0.099 | 766.4 | 22.05 | 1116 | 3865 | 4176 |
| 0.5 | 1 | 0.5022 | 747 | 21.29 | 1181 | 3960 | 4282 |
| 0.5 | 2 | 0.5 | 743.5 | 21.89 | 1161 | 3977 | 4320 |
| 0.5 | 3 | 0.4971 | 754.8 | 22.11 | 1181 | 3926 | 4337 |
| 0.5 | 4 | 0.5037 | 734.4 | 21.39 | 1187 | 3888 | 4357 |
| 0.5 | 5 | 0.502 | 730 | 21.46 | 1163 | 3933 | 4317 |
| 0.5 | 6 | 0.4985 | 729.8 | 21.58 | 1154 | 4013 | 4242 |
| 0.5 | 7 | 0.496 | 736.7 | 21.88 | 1180 | 3950 | 4253 |
| 0.5 | 8 | 0.4962 | 727.8 | 21.21 | 1169 | 3834 | 4372 |
| Statistic |   |   | As | Cd | Cu | Pb | Zn |
| Mean at 0.1 g, mg/kg |   |   | 737.987 | 21.6 | 1172 | 3934.88 | 4309.88 |
| Mean at 0.5 g, mg/kg |   |   | 738 | 21.6013 | 1172 | 3935.12 | 4310 |
| Scatter (RSD) at 0.1 g, % |   |   | 6.0001 | 4.3073 | 3.105 | 7.4002 | 3.396 |
| Scatter (RSD) at 0.5 g, % |   |   | 1.2991 | 1.5 | 1.0127 | 1.3983 | 1.0949 |
| Ratio of variances, F (7, 7) |   |   | 21.3311 | 8.2451 | 9.4016 | 28.0067 | 9.6198 |
| p, one sided |   |   | 0.0003 | 0.0062 | 0.0042 | 0.0001 | 0.0039 |
| 95 % span of one 0.1 g result, ± % (2 × RSD) |   |   | 12.0001 | 8.6146 | 6.21 | 14.8005 | 6.7919 |
| RSD of the mean of five 0.1 g portions, % |   |   | 2.6833 | 1.9263 | 1.3886 | 3.3095 | 1.5187 |
| Smallest result at 0.1 g, mg/kg |   |   | 668.9 | 20.22 | 1116 | 3459 | 4091 |
| Largest result at 0.1 g, mg/kg |   |   | 811 | 22.69 | 1224 | 4367 | 4535 |
| Antimony and mercury were not run in this check. Antimony homogeneity was tested at 0.5 g and mercury at 0.2 g (RM2507\_homogeneity.xlsx, sheet Notes). |   |   |   |   |   |   |   |

… (8 more sheets in the original file: Short\_term, Long\_term, Uncertainty, Acceptance, Control\_CM19, Fill\_record, Unit\_ledger, Bottle\_list)

## RRI-RM\_2507\_certificate.docx

[Open the file](output/RRI-RM_2507_certificate.docx) · Word document, 41 KB

#### Certificate of Analysis RRI-RM 2507

Certified reference material. Kessler Flats smelter soil, below 75 µm. Issued 2026-11-30. **Valid through 2029-11-30.** Unit size 100 g. Applies to fill numbers 1 to 1104 only.

##### Intended use

Checking laboratory results by EPA 3050B with EPA 6010D or 6020B, mercury results by EPA 7471B or 7473, and portable XRF readings by EPA 6200, on soil from lead smelter sites. **Table 1 is for 3050B digests. Table 2 is for XRF and other methods that measure the whole sample.** The two are different quantities and cannot be exchanged.

##### Certified values

Mass fraction, dry basis. U is the expanded uncertainty, k = 2, about 95 % confidence.

**Table 1. Acid-extractable by EPA 3050B, and mercury**

| **Element**                   | **Certified value, mg/kg** | **U, mg/kg** | **Data sets** |
|-------------------------------|----------------------------|--------------|---------------|
| Arsenic                       | 740                        | 36           | 9             |
| Cadmium                       | 21.4                       | 1.2          | 6             |
| Copper                        | 1,180                      | 48           | 9             |
| Lead                          | 3,970                      | 180          | 9             |
| Zinc                          | 4,340                      | 180          | 9             |
| Mercury, EPA 7471B or 7473 \* | 6.13                       | 0.41         | 9             |

\* The mercury value holds only for a bottle kept at 2 to 6 °C since it was received. The 3050B values are defined by that method and hold with or without its hydrochloric acid step.

**Table 2. Total**

| **Element** | **Certified value, mg/kg** | **U, mg/kg** | **Data sets** |
|-------------|----------------------------|--------------|---------------|
| Antimony    | 117.8                      | 8.6          | 8             |
| Arsenic     | 772                        | 38           | 7             |
| Copper      | 1,234                      | 49           | 7             |
| Lead        | 4,120                      | 190          | 7             |
| Zinc        | 4,620                      | 200          | 8             |

**Table 3. Information value. No uncertainty is given. Not for accepting or rejecting results**

| **Element**    | **Value, mg/kg** | **U, mg/kg** | **Data sets** |
|----------------|------------------|--------------|---------------|
| Cadmium, total | 22               | not given    | 4             |

No value is given for antimony by EPA 3050B. Results depend on how the digestion is run and ranged from 14 to 77 mg/kg.

U describes the certified value. It is not the range for passing a single result. Report RRI-RM-R-26-118, Appendix A, gives that range.

##### Storage

Keep tightly closed, in the original bottle.

> • **Bottles used for mercury:** 2 to 6 °C. Mercury falls by about 7 % in a year at 20 °C. A bottle that has been stored warmer is not valid for mercury again.
>
> • **Bottles used only for the other elements:** up to 30 °C. Mark them "not for mercury".
>
> • Shipment of up to one week below 40 °C does not change the values.

##### Instructions for use

> • Let a cold bottle reach room temperature before opening. **Roll and invert it for two minutes** before each sampling. The powder can settle in transit.
>
> • **Smallest portion: 0.5 g** for digestion, 0.2 g for mercury by EPA 7473. For XRF fill a cup with at least 5 g. The values do not hold for a 0.1 g portion.
>
> • Determine moisture on a separate portion at 105 °C (2.4 to 2.8 % in this work) and correct results to a dry basis. Do not dry the portion that is to be measured. Heating drives off mercury.
>
> • Cadmium by ICP-OES: arsenic overlaps the 228.802 nm line. Without an arsenic correction this soil reads 3 to 5 mg/kg too high. Use 214.439 or 226.502 nm, or correct for arsenic.
>
> • Arsenic by XRF: the lead L-alpha line lies on arsenic K-alpha. Use K-beta, or a lead correction that has been checked at 4,000 mg/kg lead.

##### Methods

Fourteen laboratories. Table 1: EPA 3050B, 0.5 g, with ICP-OES or ICP-MS; mercury by EPA 7471B (cold vapor) and EPA 7473 (thermal decomposition). Table 2: digestion with hydrofluoric acid followed by ICP-OES or ICP-MS, wavelength-dispersive and energy-dispersive XRF, and neutron activation. XRF was not used for cadmium or mercury. Each value is the unweighted mean of the accepted data-set means.

##### Traceability

Values are traceable to the SI (kilogram). ICP, mercury and neutron activation calibrations used solutions traceable to NIST, and XRF calibrations used reference soils and ores. Each value rests on at least five independent data sets and two measurement principles. The 3050B values are also traceable to that method as written, because the method defines what is extracted.

##### Homogeneity and stability

Between-bottle variation was tested on 16 released bottles at 0.5 g (mercury 0.2 g). Storage was tested for 12 months at 4 and 20 °C, and for 4 weeks at 40 and 60 °C. U includes the between-bottle variation and the storage term for the whole period of validity. The Institute keeps 24 bottles for monitoring and may extend the period by issuing a new version of this certificate.

##### Safety

Toxic dust: about 0.4 % lead and 0.08 % arsenic. Open in a hood or with dust control, wear gloves, do not breathe or swallow the powder, and wash hands after use. Dispose of it as lead-contaminated waste. The soil was gamma irradiated to kill organisms. This does not make it radioactive.

##### Approval

|                    | **Name**       | **Signature** | **Date** |
|--------------------|----------------|---------------|----------|
| Certifying chemist | Mei Pena       |               |          |
| Quality            | David Peterson |               |          |

Report RRI-RM-R-26-118 describes the work in full. Contact: Olivia Porter, Program Manager, Rimrock Research Institute, Billings, Montana, olivia.porter@rimrockresearch.org

## RRI-RM\_2507\_certification\_report.docx

[Open the file](output/RRI-RM_2507_certification_report.docx) · Word document, 281 KB

#### Summary: reference soil RRI-RM 2507, Kessler Flats

Certification report RRI-RM-R-26-118. Rimrock Research Institute, November 30, 2026

The Institute made and tested one lot of reference soil from the Kessler Flats site. **The soil is fit for the Trust's use, and 1,000 bottles are set aside for delivery.** The tests do not support four statements in the draft quality plan. They need to change before the plan is final.

| **The draft plan says**              | **The tests show**                                                                                                                                                                                                                                   |
|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One certified value for each element | **Two sets of values.** The laboratories' acid method (EPA 3050B) leaves part of each metal behind. Field XRF sees all of it. For arsenic, copper, lead and zinc the total is 4 to 7 % higher. Each user compares with the value for its own method. |
| Good through the end of 2031         | **Good through November 30, 2029.** We have one year of storage data. Carried to 2031, the uncertainty exceeds the Trust's limit for every element. We will keep testing and can extend the date if the results allow.                               |
| Bottles stay in the field trailers   | **Yes for field XRF. No for mercury.** At 20 °C the soil loses about 7 % of its mercury in a year. Bottles the laboratories use for mercury must be refrigerated from the day they arrive.                                                           |
| 0.1 g is enough for a test           | **0.5 g is needed.** A single 0.1 g lead result can be off by 15 % from grain-to-grain differences alone. At 0.5 g it is 3 %.                                                                                                                        |

**Certified values, mg/kg of dry soil**

|              | **Arsenic** | **Cadmium** | **Copper** | **Lead**    | **Zinc**    | **Antimony** | **Mercury** |
|--------------|-------------|-------------|------------|-------------|-------------|--------------|-------------|
| Laboratories | 740 ± 36    | 21.4 ± 1.2  | 1,180 ± 48 | 3,970 ± 180 | 4,340 ± 180 | none         | 6.13 ± 0.41 |
| Field XRF    | 772 ± 38    | none        | 1,234 ± 49 | 4,120 ± 190 | 4,620 ± 200 | 117.8 ± 8.6  | none        |

The ± is the uncertainty of the value itself. The range a test result must fall in to pass is wider and is in Appendix A.

**Two gaps.** The laboratories have no antimony value: depending on how the acid method is run, it recovers 12 to 63 % of the antimony. The field crew has no cadmium value, because too few laboratories measured total cadmium reliably. Mercury here is below what field XRF can measure.

**Bottles withdrawn.** The last bottles filled, numbers 1105 to 1187, hold about 8 % more lead than the rest. They are withdrawn and will not be sent. The quantity ordered is still met.

**What we ask of the Trust**

> 1\. Amend Task Order 7 in writing: sections 4.2 (one value), 4.3 (date), 4.4 (test portion) and 4.5 (storage).
>
> 2\. Replace the four statements in the quality plan. Text is in Appendix A.
>
> 3\. Arrange refrigerated space (2 to 6 °C) for the laboratories' bottles before pickup.
>
> 4\. Agree with the state how antimony results from the laboratories will be checked.

#### Certification of RRI-RM 2507, Kessler Flats smelter soil

| **Report** | **RRI-RM-R-26-118, November 30, 2026**                                         |
|------------|--------------------------------------------------------------------------------|
| Client     | Kessler Flats Custodial Trust, Task Order 7 to agreement KFCT-2023-04          |
| Procedure  | QP-RM-14 Rev 6, with ISO 17034 and ISO 33405                                   |
| Goes with  | Certificate of Analysis RRI-RM 2507 and workbook RRI-RM_2507_calculations.xlsx |

|                    | **Name**       | **Signature** | **Date** |
|--------------------|----------------|---------------|----------|
| Certifying chemist | Mei Pena       |               |          |
| Quality            | David Peterson |               |          |

**Where to find it**

| **Question**                                 | **Section** | **Workbook sheet**                 |
|----------------------------------------------|-------------|------------------------------------|
| What are the values?                         | 1           | Summary                            |
| Which Task Order 7 requirements are not met? | 2           | Uncertainty, Small_portion         |
| Why were the last bottles withdrawn?         | 3, 4        | Fill_record, Homogeneity           |
| Why 0.5 g?                                   | 5           | Small_portion                      |
| Why 2029, and why refrigerate?               | 6, 8        | Short_term, Long_term, Uncertainty |
| Which laboratory data were used, and why?    | 7           | Lab_data, Decisions, Effects       |
| What goes into the QAPP?                     | Appendix A  | Acceptance                         |
| Which bottles does the Trust receive?        | Appendix B  | Bottle_list, Unit_ledger           |
| What did each laboratory return?             | Appendix C  | Lab_data                           |
| Homogeneity and stability by bottle          | Appendix D  | Homogeneity, Short_term, Long_term |

Laboratories are shown by code only. "3050B" means the mass fraction extracted by EPA 3050B. "Total" means the whole content of the soil. All values are on a dry basis unless marked.

#### 1. Assigned values

**Table 1. Certified values. U is the expanded uncertainty, k = 2**

| **Value**     | **Element** | **Certified, mg/kg** | **U, mg/kg** | **U, %** | **Task Order 7 limit, %** | **Data sets** |
|---------------|-------------|----------------------|--------------|----------|---------------------------|---------------|
| 3050B         | Arsenic     | 740                  | 36           | 4.90     | 5                         | 9             |
| 3050B         | Cadmium     | 21.4                 | 1.2          | 5.51     | 8                         | 6             |
| 3050B         | Copper      | 1,180                | 48           | 4.03     | 6                         | 9             |
| 3050B         | Lead        | 3,970                | 180          | 4.49     | 5                         | 9             |
| 3050B         | Zinc        | 4,340                | 180          | 4.22     | 6                         | 9             |
| 7471B or 7473 | Mercury     | 6.13                 | 0.41         | 6.69     | 10                        | 9             |
| Total         | Arsenic     | 772                  | 38           | 4.97     | 5                         | 7             |
| Total         | Copper      | 1,234                | 49           | 3.98     | 6                         | 7             |
| Total         | Lead        | 4,120                | 190          | 4.52     | 5                         | 7             |
| Total         | Antimony    | 117.8                | 8.6          | 7.30     | 10                        | 8             |
| Total         | Zinc        | 4,620                | 200          | 4.27     | 6                         | 8             |

**Information value. Not for accepting or rejecting results**

| **Value** | **Element** | **Value, mg/kg** | **U**     | **Data sets**                    |
|-----------|-------------|------------------|-----------|----------------------------------|
| Total     | Cadmium     | 22               | not given | 4 (QP-RM-14 section 5.1 needs 5) |

**No value.** Antimony by 3050B. Section 7.5 gives the reason.

**Conditions.** Fill numbers 1 to 1104. Valid November 30, 2026 through November 30, 2029. Test portion 0.5 g or more (0.2 g for mercury by EPA 7473). Mercury only from bottles kept at 2 to 6 °C.

#### 2. Departures from Task Order 7

Section 6 of the task order asks for each requirement in section 4 that is not met, the reason, and what the Institute offers.

| **Requirement**                                    | **Result**                          | **Why**                                                                                                                                                                     | **What the Institute offers**                                                                                                                                           |
|----------------------------------------------------|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1 At least 1,000 units                           | **Met**                             | 1,027 units released after 77 were withdrawn from stock                                                                                                                     | 1,000 to the Trust, 24 kept for monitoring, 3 spare                                                                                                                     |
| 4.2 One certified value for each of seven elements | **Not met**                         | 3050B and total differ by 4 to 7 % for As, Cu, Pb and Zn, as much as the uncertainty allowed. Antimony by 3050B depends on how it is run. Total cadmium has four data sets. | A 3050B value for five elements, a total value for five, and one mercury value. At least one certified value for every element.                                         |
| 4.2 Uncertainty limits                             | **Met** for all 11 certified values | Met because the period of validity was shortened                                                                                                                            |                                                                                                                                                                         |
| 4.3 Valid through December 31, 2031                | **Not met.** November 30, 2029      | One year of stability data. At 61 months all 11 values exceed their limit (U 6.5 to 11.6 %). Total arsenic reaches 5 % just after 36 months.                                | Yearly tests of kept bottles, and a new certificate with a later date if the data support it                                                                            |
| 4.4 Smallest portion 0.1 g                         | **Not met.** 0.5 g                  | Scatter at 0.1 g is 3 to 7 %, against 1.0 to 1.5 % at 0.5 g                                                                                                                 | 0.5 g portions of RM 2507 in both laboratories. A check at 0.25 g can be run on one of the spare bottles.                                                               |
| 4.5 Storage in trailers, 12 to 29 °C               | **Met** for all but mercury         | Mercury falls 0.59 % a month at 20 °C. No loss is seen at 4 °C.                                                                                                             | Trailer storage for XRF bottles. Refrigerated storage for bottles used for mercury. The Institute can hold the laboratories' bottles in CS-2 until they are called for. |

QP-RM-14 section 5.4 would let a value above its limit be certified with the Trust's written agreement. We did not assume that agreement.

#### 3. Material and bottling

Soil was collected on May 6 and 7, 2025 from pasture parcels KF-114 and KF-117 (0 to 5 cm) and yard stockpile SP-3, 194 kg wet. It was air dried below 30 °C, milled, sieved through 75 µm, gamma irradiated at 27 kGy or more, and blended in one load of 120.3 kg (record PR-2507). The median grain size is 19 µm. Lead is in sulfates, iron oxide coatings and slag glass, with a few free grains of lead oxide and metallic lead up to 40 µm. Part of the zinc, copper and antimony is in slag glass and spinel, which 3050B does not fully dissolve.

Bottling took three days, June 17 to 19, 2025. There are 1,188 fill numbers in filling order. Three were scrapped (388, 902, 1188). All bottles went to cold store CS-2 at 4 °C on June 20, 2025.

#### 4. Homogeneity and the withdrawn bottles

##### 4.1 Fill numbers 1105 to 1187 differ from the rest

On day 2 the powder stopped flowing after bottle 1104. The next morning the last 9 kg was shaken down with a bin vibrator for 25 minutes and filled as 1105 to 1187. The records show that this fill changed:

> • **Fill height.** The same 100 g stands 67 mm high in all five check bottles, against 71 mm in all 28 earlier ones. The powder is 6 % denser.
>
> • **Homogeneity study.** Bottles 1109 and 1173 are 7.8 % higher in lead, 6.2 % in antimony and 5.6 % in arsenic than the other 16.
>
> • **Stability study.** Bottle 1139 is high by the same amount. Left in, it would look like a gain in lead and arsenic at 20 °C.
>
> • **Laboratories.** L03, L09 and L12 each received one bottle from this fill (1131, 1162, 1148) and found 7 to 8 % more lead than in their other bottle. L09 noted that 1162 looked darker.

(picture: Lead and arsenic by fill number. Bottles up to 1104 scatter within 2 percent of the mean. Three bottles from 1105 on are 5 to 8 percent high.)

**Figure 1.** Bottle means from the homogeneity and stability studies (same method), each against the mean of released bottles in its own study. Shaded: withdrawn.

The likely cause is segregation: vibration moved dense, lead-rich grains. All 83 bottles are withdrawn under QP-RM-14 section 7.1. Six had been used in tests and 77 are in stock. Results from the six are left out of every calculation.

**Where the line falls.** Flow was already slow from about 1090. Bottles 1088 and 1098 were tested and match the rest. Bottles 1099 to 1104 were not tested. The line is therefore at the vibration, and the three bottles nearest to it (1102 to 1104) are kept by the Institute as spares. The last fill-height check before the stop was at 1081, so the height of 1082 to 1104 is to be measured before packing. Any bottle near 67 mm is to be replaced from the spares. If more than three fail, the Trust will receive fewer than 1,000.

##### 4.2 The released lot

**Table 2. Analysis of variance, 16 released bottles, three 0.5 g portions each (mercury 0.2 g)**

|                             | **Arsenic** | **Cadmium** | **Copper** | **Lead** | **Antimony** | **Zinc** | **Mercury** |
|-----------------------------|-------------|-------------|------------|----------|--------------|----------|-------------|
| F, between / within bottles | 1.82        | 0.84        | 0.91       | 0.80     | 1.79         | 0.94     | 2.18        |
| p                           | 0.077       | 0.633       | 0.564      | 0.666    | 0.082        | 0.530    | 0.032       |
| Scatter within a bottle, %  | 1.2         | 1.6         | 1.1        | 1.3      | 1.8          | 1.0      | 2.2         |
| s(bb), %                    | 0.64        | 0.00        | 0.00       | 0.00     | 0.93         | 0.00     | 1.36        |
| u\*(bb), %                  | 0.35        | 0.47        | 0.31       | 0.38     | 0.52         | 0.30     | 0.63        |
| **u(bb) used, %**           | **0.64**    | **0.47**    | **0.31**   | **0.38** | **0.93**     | **0.30** | **1.36**    |
| F with 1109 and 1173 kept   | 8.6         | 1.5         | 1.9        | 12.2     | 5.4          | 2.5      | 1.9         |

s(bb) is the between-bottle variation that was measured. u\*(bb) is the smallest the test could have detected. The larger enters the uncertainty, significant or not (QP-RM-14 section 6.1). There is no trend with fill number (p above 0.06 for every element). The study used 3050B, with a hydrofluoric acid digest for antimony and EPA 7473 for mercury. Its relative results are applied to the total values as well.

#### 5. Smallest test portion

Bottle 590 was measured with eight portions at each mass. The means agree, but the scatter at 0.1 g is three to five times larger.

**Table 3. Scatter of single portions, bottle 590, % (one standard deviation)**

| **Portion**                             | **Arsenic** | **Cadmium**  | **Copper**     | **Lead**       | **Zinc**       |
|-----------------------------------------|-------------|--------------|----------------|----------------|----------------|
| 0.1 g                                   | 6.0         | 4.3          | 3.1            | 7.4            | 3.4            |
| 0.5 g                                   | 1.3         | 1.5          | 1.0            | 1.4            | 1.1            |
| 0.1 g results, lowest to highest, mg/kg | 669 to 811  | 20.2 to 22.7 | 1,116 to 1,224 | 3,459 to 4,367 | 4,091 to 4,535 |

Free lead grains up to 40 µm explain this: a 0.1 g portion catches few of them, and a few more or less moves the result. The smallest portion supported by the data is 0.5 g. Laboratory 2 should keep 0.5 g for RM 2507 when it changes to small vessels in 2027. The same grains are in the site soil, so 0.1 g portions of project samples can be expected to scatter at least as much.

Mercury homogeneity was tested at 0.2 g and that is its smallest portion. XRF cups should hold 5 g or more, the smallest pellet used in the study.

#### 6. Storage, transport and stability

Bottles were held at each temperature for set times and then all measured together. Straight lines were fitted to bottle means. Bottle 1139 is left out.

**Table 4. Twelve months of storage: slope in % per month**

|                       | **Arsenic** | **Cadmium** | **Copper** | **Lead** | **Antimony** | **Zinc** | **Mercury** |
|-----------------------|-------------|-------------|------------|----------|--------------|----------|-------------|
| Slope, 4 °C           | 0.013       | −0.023      | −0.029     | −0.005   | −0.021       | 0.007    | −0.019      |
| p, 4 °C               | 0.81        | 0.71        | 0.56       | 0.93     | 0.79         | 0.89     | 0.82        |
| Slope, 20 °C          | 0.032       | −0.005      | −0.034     | −0.033   | 0.034        | 0.043    | −0.591      |
| p, 20 °C              | 0.6284      | 0.9408      | 0.5336     | 0.5932   | 0.7203       | 0.4637   | **0.0004**  |
| Standard error, 4 °C  | 0.054       | 0.059       | 0.047      | 0.051    | 0.075        | 0.048    | 0.080       |
| Standard error, 20 °C | 0.063       | 0.071       | 0.052      | 0.059    | 0.091        | 0.055    | 0.093       |

(picture)

**Figure 2.** Mercury, bottle means. At 20 °C the loss is 7 % in 12 months. At 4 °C there is none.

> • **Mercury** is stable at 4 °C only. The short test agrees: after 4 weeks the loss is 4 % at 40 °C and 13 % at 60 °C. It is certified for bottles kept at 2 to 6 °C.
>
> • **The other six elements** show no change in 12 months at 20 °C or in 4 weeks at 40 and 60 °C. Storage up to 30 °C is supported, which covers the 12 to 29 °C logged in the trailers.
>
> • **Transport.** The truck takes about a day and a half. After one week at 40 °C mercury had changed by less than 0.5 %. No transport term is added (QP-RM-14 section 6.3). Cold packs are not needed.

#### 7. Laboratory results and assigned values

##### 7.1 Data sets, grouped by the preparation actually used

Fourteen laboratories returned 18 data sets. Several headings do not describe the preparation, so the sets were grouped from the questionnaires. L03 and L07 headed 3050B results "Total Metals". L08 headed a hydrofluoric acid digest "Acid Digestible Metals".

**Table 5. Data sets**

| **Set**   | **Heading on the return**    | **Preparation**      | **Measured by** | **Used for** | **Cd line**           | **Mercury, EPA** | **Bottles** |
|-----------|------------------------------|----------------------|-----------------|--------------|-----------------------|------------------|-------------|
| L01       | Total Recoverable Metals     | 3050B, HCl step      | ICP-OES         | 3050B        | 228.802               | 7471B            | 58, 744     |
| L02-3050B | Total Recoverable Metals     | 3050B, HCl step      | ICP-OES         | 3050B        | 226.502               | 7471B            | 129, 815    |
| L02-HF    | Total Metals                 | 3052, HF             | ICP-OES         | Total        | 226.502               | –                | 129, 815    |
| L03       | Total Metals by ICP          | 3050B, HCl step      | ICP-OES         | 3050B        | 228.802, As corrected | 7473             | 276, 1131\* |
| L04       | Metals, EPA 6010D            | 3050B, HCl step      | ICP-OES         | 3050B        | 214.439               | 7471B            | 214, 861    |
| L05-3050B | Total Metals (hot block)     | 3050B, no HCl        | ICP-MS          | 3050B        | mass 111              | 7473             | 365, 988    |
| L05-HF    | Total Metals (closed vessel) | Closed vessel, HF    | ICP-MS          | Total        | mass 111              | –                | 365, 988    |
| L06       | Total Metals by ICP-MS       | 3050B, no HCl        | ICP-MS          | 3050B        | mass 114              | 7471B            | 101, 672    |
| L07       | Total Metals                 | 3050B, HCl step      | ICP-OES         | 3050B        | 228.802               | 7471B            | 436, 1033   |
| L08       | Acid Digestible Metals       | 3052, HF             | ICP-OES         | Total        | 228.802               | 7473             | 250, 777    |
| L09-3050B | Method A                     | 3050B, HCl step      | ICP-OES         | 3050B        | 228.802               | 7471B            | 307, 1162\* |
| L09-HF    | Method B                     | Closed vessel, HF    | ICP-OES         | Total        | 228.802               | –                | 307, 1162\* |
| L10-3050B | Acid digestion - hot block   | 3050B, no HCl        | ICP-MS          | 3050B        | mass 111              | on 3050B digest  | 523, 1071   |
| L10-HF    | Acid digestion - microwave   | 3052, HF             | ICP-MS          | Total        | mass 111              | –                | 523, 1071   |
| L11       | Total Metals by ICP-MS       | 3050B, no HCl        | ICP-MS          | 3050B        | mass 114              | 7473             | 180, 906    |
| L12       | XRF, major and trace oxides  | None, pressed pellet | WDXRF           | Total        | not reported          | –                | 412, 1148\* |
| L13       | Neutron activation           | None                 | INAA            | Total        | 528 keV               | –                | 479, 949    |
| L14       | XRF elements                 | None, pressed pellet | EDXRF           | Total        | not reported          | –                | 606, 1008   |

\* Bottle from the withdrawn fill. The laboratory's other bottle is used.

##### 7.2 Conversions and counting

> • **Moisture.** L04 and L13 reported as received. Their results are divided by (1 − 0.028) and (1 − 0.025), using their own moistures. All others reported dry.
>
> • **Oxides.** L12 reported oxides in wt %. Factors: As 0.7574, Cu 0.7989, Pb 0.9283, Sb 0.8354, Zn 0.8034.
>
> • **L06 and L11 count once for metals.** Both sets come from one preparation batch (HB-6031-14), one run (M3-260317) and one calibration (26-Q1-07). Their 12 results are averaged into one data set. They ran mercury separately, so it counts twice.

##### 7.3 Results left out

Each item has a technical cause in the records (QP-RM-14 section 3.3). No result was left out for being an outlier. "Effect" is the change in the assigned value if the item were put back.

**Table 6. Results left out**

[TABLE]

(picture)

**Figure 3.** Cadmium set means, with the line or mass used. L03 used the same line as the five high sets but corrected for arsenic, and it agrees with the rest.

Control soil CM-19 did not reveal the arsenic effect because it holds only 41 mg/kg arsenic. There the error is about 0.2 mg/kg, or 1 % of its cadmium. Here it is 3 to 5 mg/kg. **Project samples with high arsenic will have the same error if a laboratory reads cadmium at 228.802 nm without an arsenic correction.**

**Kept.** L07 copper (1,237 mg/kg) is the highest of nine and a Grubbs test marks it (2.51 against 2.22). The questionnaire shows no cause, so it stays. Without it the value would be 0.6 % lower.

##### 7.4 Set means

**Table 7. 3050B, mg/kg. Brackets: left out. Antimony is shown for information**

| **Set**           | **Arsenic** | **Cadmium** | **Copper** | **Lead**  | **Antimony** | **Zinc**  |
|-------------------|-------------|-------------|------------|-----------|--------------|-----------|
| L01               | 729.9       | (25.67)     | 1,160      | 3,894     | 59.8         | 4,431     |
| L02-3050B         | 716.1       | 22.18       | 1,179      | 3,808     | 73.8         | 4,476     |
| L03               | 756.5       | 20.90       | 1,181      | 4,042     | 47.3         | 4,204     |
| L04               | 727.3       | 21.71       | 1,170      | 4,054     | 64.7         | 4,354     |
| L05-3050B         | 736.8       | 21.10       | 1,163      | 4,004     | 14.6         | 4,330     |
| L06/L11           | 763.1       | 21.64       | 1,174      | 3,998     | 21.7         | 4,308     |
| L07               | 737.6       | (24.72)     | 1,237      | 4,032     | 37.9         | 4,279     |
| L09-3050B         | 741.7       | (26.50)     | 1,183      | 3,964     | 55.4         | 4,416     |
| L10-3050B         | 749.0       | 21.03       | 1,169      | 3,930     | 17.7         | 4,257     |
| **Mean**          | **739.8**   | **21.43**   | **1,180**  | **3,969** | no value     | **4,339** |
| Sets accepted     | 9           | 6           | 9          | 9         | 9            | 9         |
| s of set means, % | 2.0         | 2.3         | 1.9        | 2.0       | 49.9         | 2.0       |
| u(char), %        | 0.67        | 0.95        | 0.65       | 0.67      | 16.65        | 0.68      |

**Table 8. Total, mg/kg. Brackets: left out. Cadmium is an information value**

| **Set**           | **Arsenic** | **Cadmium** | **Copper** | **Lead**  | **Antimony** | **Zinc**  |
|-------------------|-------------|-------------|------------|-----------|--------------|-----------|
| L02-HF            | 765.3       | 21.95       | 1,252      | 4,169     | 122.5        | 4,517     |
| L05-HF            | 774.3       | 20.83       | 1,243      | 4,183     | 115.3        | 4,633     |
| L08               | 780.5       | (25.75)     | 1,248      | 4,092     | 117.5        | 4,790     |
| L09-HF            | 749.1       | (26.70)     | 1,205      | 4,104     | 113.0        | 4,701     |
| L10-HF            | 796.5       | 22.32       | 1,228      | 4,225     | 124.8        | 4,622     |
| L12               | 779.9       | –           | 1,216      | 3,983     | 119.3        | 4,598     |
| L13               | 757.3       | 22.68       | –          | –         | 116.8        | 4,480     |
| L14               | (856.7)     | –           | 1,245      | 4,108     | 113.0        | 4,643     |
| **Mean**          | **771.8**   | **21.95**   | **1,234**  | **4,124** | **117.8**    | **4,623** |
| Sets accepted     | 7           | 4           | 7          | 7         | 8            | 8         |
| s of set means, % | 2.1         | 3.6         | 1.5        | 1.9       | 3.6          | 2.1       |
| u(char), %        | 0.78        | 1.82        | 0.56       | 0.72      | 1.28         | 0.75      |

**Table 9. Mercury, mg/kg. Brackets: left out**

| **Set** | **L01** | **L02** | **L03** | **L04** | **L05** | **L06** | **L07** | **L08** | **L09** | **L10**      | **L11** |
|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|--------------|---------|
| Method  | 7471B   | 7471B   | 7473    | 7471B   | 7473    | 7471B   | 7471B   | 7473    | 7471B   | 3050B digest | 7473    |
| Mean    | 6.32    | 5.86    | 6.28    | 5.99    | 6.33    | 5.95    | (5.19)  | 6.17    | 6.32    | (4.25)       | 5.98    |

Mean of accepted sets 6.134 mg/kg, nine sets, u(char) 1.03 %. The two methods agree: 6.09 by 7471B (five sets) and 6.19 by 7473 (four sets).

##### 7.5 Why 3050B and total are certified separately

(picture: Set means for arsenic, copper, lead and zinc by 3050B and total. Total is higher for each.)

**Figure 4.** Accepted set means and their averages (bars).

Total is higher than 3050B by 4.3 % for arsenic, 4.6 % for copper, 3.9 % for lead and 6.5 % for zinc (p below 0.002 for each). The four laboratories that ran both preparations see the same direction for all four. A single value midway would be wrong for every user by about half that gap. For the same reason, field XRF results on site soil can be expected to run above laboratory 3050B results without either being in error.

**3050B with and without hydrochloric acid.** Both contract laboratories can use the same value. The sets without the HCl step (ICP-MS) differ from those with it by 2.0 % for arsenic, −1.6 % for cadmium, −1.4 % for copper, 0.3 % for lead and −1.4 % for zinc, within the spread between laboratories.

**Antimony is the exception.** Set means run from 15 to 74 mg/kg: 15 to 22 without HCl and 38 to 74 with it. Total antimony is 118 mg/kg. No single number describes this, so none is given. A 3050B antimony result on site soil can miss most of the antimony present. To check antimony a laboratory can digest RM 2507 with hydrofluoric acid and compare with the total value.

#### 8. Uncertainty and period of validity

U = k·√(u(char)² + u(bb)² + u(lts)²), with k = 2. u(char) is the standard deviation of the set means divided by √n. u(lts) is the standard error of the 12-month slope times the 36 months from issue to expiry (QP-RM-14 section 6.2). The 20 °C slope is used for the metals and the 4 °C slope for mercury.

**Table 10. Uncertainty budget, % of value**

| **Value** | **Element** | **Mean, mg/kg** | **u(char)** | **u(bb)** | **u(lts)** | **u combined** | **U** | **Limit** | **Months to limit** | **U at 61 months** |
|-----------|-------------|-----------------|-------------|-----------|------------|----------------|-------|-----------|---------------------|--------------------|
| 3050B     | Arsenic     | 739.8           | 0.67        | 0.64      | 2.27       | 2.45           | 4.90  | 5         | 37                  | 7.9                |
| 3050B     | Cadmium     | 21.43           | 0.95        | 0.47      | 2.54       | 2.75           | 5.51  | 8         | 55                  | 8.9                |
| 3050B     | Copper      | 1,180           | 0.65        | 0.31      | 1.88       | 2.01           | 4.03  | 6         | 56                  | 6.5                |
| 3050B     | Lead        | 3,969           | 0.67        | 0.38      | 2.11       | 2.25           | 4.49  | 5         | 41                  | 7.3                |
| 3050B     | Zinc        | 4,339           | 0.68        | 0.30      | 1.98       | 2.11           | 4.22  | 6         | 53                  | 6.9                |
| Mercury   | Mercury     | 6.134           | 1.03        | 1.36      | 2.88       | 3.34           | 6.69  | 10        | 59                  | 10.3               |
| Total     | Arsenic     | 771.8           | 0.78        | 0.64      | 2.27       | 2.49           | 4.97  | 5         | 36                  | 8.0                |
| Total     | Copper      | 1,234           | 0.56        | 0.31      | 1.88       | 1.99           | 3.98  | 6         | 56                  | 6.5                |
| Total     | Lead        | 4,124           | 0.72        | 0.38      | 2.11       | 2.26           | 4.52  | 5         | 40                  | 7.3                |
| Total     | Antimony    | 117.8           | 1.28        | 0.93      | 3.29       | 3.65           | 7.30  | 10        | 52                  | 11.6               |
| Total     | Zinc        | 4,623           | 0.75        | 0.30      | 1.98       | 2.13           | 4.27  | 6         | 53                  | 6.9                |

The period was set at 36 months because total arsenic reaches its 5 % limit first, at 36.2 months. The stability term is the largest for every value. It comes from a short study, not from any change seen, so a longer study will shrink it.

**The arsenic margin is small.** Total arsenic has U = 4.97 % against 5 %. Fitting the slope to the means at each time, in place of bottle means, would give 5.1 %. Fitting it to single portions would give 4.8 %. Bottle means were used because the bottle is the unit that was stored.

#### 9. Traceability

Every ICP, mercury and neutron activation calibration used solutions traceable to NIST. The two XRF laboratories calibrated with reference soils and ores. The total values are traceable to the SI. The 3050B values are traceable to the SI through the calibrations and to EPA 3050B as written, since the method defines what is extracted. They should not be compared with results from another digestion.

Results on blind control soil CM-19 were within 10 % of its assigned values for every accepted set and element that has one.

#### 10. Release and monitoring

| **Bottles**                                                  | **Number** |
|--------------------------------------------------------------|------------|
| Fill numbers used                                            | 1,188      |
| In the unit log: archived, tested, shipped, lost or scrapped | 84         |
| In cold store CS-2                                           | 1,104      |
| Withdrawn, 1105 to 1187                                      | 77         |
| **Released**                                                 | **1,027**  |
| For the Trust (Appendix B)                                   | 1,000      |
| Kept for monitoring                                          | 24         |
| Spare (1102, 1103, 1104)                                     | 3          |

The 24 monitoring bottles are spread evenly over the released fill numbers (Appendix B). The Institute proposes to test them each year, with some held at 20 °C, and to reissue the certificate before November 30, 2029 if the data support a later date. If a test shows a change, certificate holders will be told.

**Before bottles leave the Institute**

> 1\. Sign this report and the certificate.
>
> 2\. Measure the fill height of bottles 1082 to 1104 (section 4.1).
>
> 3\. Agree with the Trust how many bottles are for laboratories. Mark the trailer bottles "not for mercury".
>
> 4\. Enclose the safety data sheet. It was not in the certification file.

#### 11. Assumptions and limits

> • **Mercury methods.** QP-RM-14 section 5.2 asks for two measurement principles. We count EPA 7471B (acid digestion, cold vapor) and EPA 7473 (thermal decomposition, amalgamation) as two. Both end in atomic absorption. Quality accepts this reading by signing.
>
> • **Field XRF range.** No portable XRF took part in the study. The ± 20 % in Appendix A is the check-sample criterion of EPA 6200, quoted from general knowledge of the method and not from a document in the file. Confirm it against the edition the QAPP cites. After about 20 readings the crew can set a tighter range of its own.
>
> • **Choice of homogeneity bottles.** The study notes say one bottle was drawn from each block of 66 fill numbers. The fill numbers used do not fit that: blocks 199–264, 331–396 and 925–990 have none, and three blocks have two. The 16 released bottles still run from 31 to 1077, and the stability bottles fill the gaps (Figure 1). The conclusions do not change.
>
> • **Stability.** No year-long test was run above 20 °C: the 30 °C limit rests on 12 months at 20 °C and 4 weeks at 40 and 60 °C without change. The period of validity is three times the length of the study. The uncertainty carries this, and monitoring is there to confirm it.

#### Appendix A. Text for the QAPP

*Sections A.1 to A.4 can be pasted as they stand. They replace the four draft statements listed in the Summary. The rule in A.4 is our suggestion, for the Trust and the state to accept.*

##### A.1 Reference material

RRI-RM 2507 is a certified reference material made by Rimrock Research Institute from Kessler Flats smelter soil, dried, milled below 75 µm, and bottled in 100 g units. Both contract laboratories and the field crew use it. It is valid through November 30, 2029 (certificate RRI-RM 2507, report RRI-RM-R-26-118). It has two sets of values because EPA 3050B extracts only part of each metal, while XRF measures all of it.

##### A.2 Values and pass ranges

Each result is compared with the value for the method used. A single result passes if it is inside the range. Units are mg/kg, dry basis.

| **Element** | **Laboratories 1 and 2: certified value** | **Laboratories 1 and 2: pass range** | **Field crew: certified value** | **Field crew: pass range** |
|-------------|-------------------------------------------|--------------------------------------|---------------------------------|----------------------------|
| Arsenic     | 740                                       | 689 to 791                           | 772                             | 618 to 926                 |
| Cadmium     | 21.4                                      | 19.7 to 23.1                         | none                            | no check                   |
| Copper      | 1,180                                     | 1,107 to 1,253                       | 1,234                           | 987 to 1,481               |
| Lead        | 3,970                                     | 3,710 to 4,230                       | 4,120                           | 3,300 to 4,940             |
| Antimony    | none                                      | no check                             | 117.8                           | 94 to 141                  |
| Zinc        | 4,340                                     | 4,060 to 4,620                       | 4,620                           | 3,700 to 5,540             |
| Mercury     | 6.13                                      | 5.5 to 6.7                           | none                            | no check                   |

Laboratory 1 (EPA 3050B, 6010D) and laboratory 2 (EPA 3050B, 6020B) use the 3050B values, with or without the HCl step. Both use the mercury value with EPA 7471B. The field crew (portable XRF, EPA 6200) uses the total values. Laboratory ranges cover about 95 % of single results from laboratories that perform like those in the certification study: certified value ± 2·√(uc² + sR²). Field ranges are the certified value ± 20 %, the EPA 6200 check criterion. The ± on the certificate is not a pass range.

RM 2507 does not check antimony by EPA 3050B, or cadmium and mercury by portable XRF. Those results need another control.

##### A.3 Use and storage

> • Use at least 0.5 g for EPA 3050B and 7471B, and at least 5 g in an XRF cup. A 0.1 g portion is not valid.
>
> • Roll and invert the bottle for two minutes before each sampling. Measure moisture on a separate portion at 105 °C. Never dry a portion that will be analyzed for mercury. XRF readings need no moisture correction: the bottle holds under 3 % moisture and the range allows for it.
>
> • Keep laboratory bottles at 2 to 6 °C from receipt. Bottles in the field trailers may be kept at up to 30 °C, are marked "not for mercury", and are not passed on to a laboratory for mercury.
>

… (the rest is in the original file)
