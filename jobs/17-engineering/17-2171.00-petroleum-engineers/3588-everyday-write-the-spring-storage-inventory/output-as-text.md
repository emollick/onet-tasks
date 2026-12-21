# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LS-IV-2026S\_Calculations.xlsx

[Open the file](output/LS-IV-2026S_Calculations.xlsx) · Excel workbook, 154 KB

**Sheet: Index**

| Laurel Shoals Storage Field: Spring 2026 inventory verification, supporting calculations |   |
|---|---|
| Supports report LS-IV-2026S. Draft for client review. Follows SE-14 Rev 4. |   |
| Sheet | What it holds |
| Results | The answer on one page, with the cell each figure comes from. |
| Report\_trace | Every figure quoted in the report, the live cell behind it and a match test. Start here to trace a number. |
| Basis | Constants, gas properties, DAK coefficients. |
| Stabilization | Three-day rates, recorder against deadweight, pressures seven days on. |
| Column\_z | Average z iteration for each gas column, pass by pass. |
| Datum | Wellhead to datum by well, weights, weighted field average. |
| Field\_z | z at 124 °F for this survey, the sensitivities and, as a check, all past surveys. |
| Rollforward | Book inventory from Fall 2025 to Spring 2026, season and month. |
| Verification | Variance for all 25 surveys, with charts. |
| Growth | Change in variance by season, steady-loss test, projection. |
| M2\_check | M-2 to M-1 split before and after the January recalibration. |
| Ref\_lines | Refit of the SE-14 reference lines as a check. The lines themselves are used as they stand. |
| Sensitivity | Effect of unstabilized wells, LS-16, LS-9; margin to the limit. |
| Obs\_annuli | Observation wells, annulus pressures and vent rates. |
| Hand\_calc | The worked example in Appendix A, rounded as printed. |
| Checks | Arithmetic and data checks. |
| Client data, copied with the same cell positions as the files received |   |
| In\_Wells | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Wells" |
| In\_Recorder | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Recorder psig" |
| In\_Deadweight | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Deadweight final" |
| In\_Fluid | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Fluid level" |
| In\_Annulus | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Annulus" |
| In\_FieldNotes | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Field notes" |
| In\_Boundary | LS\_ShutIn\_Survey\_Spring2026.xlsx, sheet "Boundary" |
| In\_Volumes | LS\_Daily\_Volumes\_2025-26.xlsx, sheet "Daily volumes" |
| In\_Adjust | LS\_Daily\_Volumes\_2025-26.xlsx, sheet "Adjustments" |
| In\_History | LS\_Survey\_History\_2014-2025.xlsx, sheet "Surveys" |
| In\_HistOB | LS\_Survey\_History\_2014-2025.xlsx, sheet "Observation wells" |
| In\_Events | LS\_Survey\_History\_2014-2025.xlsx, sheet "Field events" |
| Blue figures are inputs. Black figures are formulas. Yellow marks key results. |   |
| No macros and no circular references. z is solved by a fixed number of passes laid out in cells, so every pass can be read. |   |
| Figures are carried at full precision and rounded only for display, to SE-14 section 8.3. |   |

**Sheet: Results**

| Results, Spring 2026 |   |   |   |
|---|---|---|---|
| Report LS-IV-2026S. Draft for client review. |   |   |   |
| Item | Value | Unit | From |
| Wells used in the field average | 20 |   | Datum L29 |
| Field average pressure at datum | 1277.13 | psia | Datum L27 |
| z at field average and 124 °F | 0.8836 |   | Field\_z row 5 |
| p/z | 1445.4 | psia | Field\_z row 5 |
| Book inventory at shut-in | 9314.73 | MMcf | Rollforward C15 |
| Pressure-derived inventory | 9155.74 | MMcf | Verification F29 |
| Variance | 158.988 | MMcf | Verification G29 |
| Variance, percent of book | 0.0171 |   | Verification H29 |
| Result against ±2.0 percent | VERIFIED |   | Verification D31 |
| Effect on pressure-derived inventory of unstabilized wells +7 days | 6.1924 | MMcf | Sensitivity G6 |
| Mean growth of variance per withdrawal season since the M-2 change | 25.48 | MMcf | Growth C33 |
| Mean growth of variance per injection season since the M-2 change | 2.1253 | MMcf | Growth C34 |
| All checks | OK |   | Checks |

**Sheet: Report\_trace**

| Where each figure in the report comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| Part A: figures in the text and small tables. Column D is live. Column E compares it, at the printed precision, with the figure printed in the report. |   |   |   |   |   |
| Lines in part A that do not match: |   |   |   | 0 |   |
| Report section | Figure | Printed in report | Live value | Match? | Workbook cell |
| 1 | Book inventory, MMcf | 9315 | 9314.73 | Yes | Rollforward!C15 |
| 1 | Pressure-derived inventory, MMcf | 9156 | 9155.74 | Yes | Verification!F29 |
| 1 | Variance, MMcf | 159 | 158.988 | Yes | Verification!G29 |
| 1 | Variance, percent of book | 0.0171 | 0.0171 | Yes | Verification!H29 |
| 1 | Growth of variance per year, MMcf | 28 | 27.6053 | Yes | Growth!C44 |
| 1 | Spring 2027 variance at the same growth, MMcf | 187 | 186.594 | Yes | Growth!C49 |
| 1 | Largest variance to Fall 2020, MMcf | 20 | 20.2446 | Yes | Verification!G32 |
| 1 | Fall 2026 variance, percent of book | 0.01 | 0.0102 | Yes | Growth!C48 |
| 1 | Pressure-derived working gas, MMcf | 956 | 955.743 | Yes | Verification!G33 |
| 1 | Book working gas, MMcf | 1115 | 1114.73 | Yes | Rollforward!C16 |
| 2 | Largest recorder to deadweight difference, psi | 2.1 | 2.1 | Yes | Stabilization!E27 |
| 2 | Wells used in the field average | 20 | 20 | Yes | Datum!L29 |
| 2 | LS-16 share of full field weight, percent | 0.042 | 0.042 | Yes | Datum!L34 |
| 2 | LS-14 three-day rate, psi/d | 2 | 2 | Yes | Stabilization!D17 |
| 2 | LS-14 wellhead, psig | 1098.6 | 1098.6 | Yes | Stabilization!F17 |
| 2 | LS-14 datum now, psia | 1252.1 | 1252.07 | Yes | Stabilization!I17 |
| 2 | LS-14 datum +7 d, psia | 1268.1 | 1268.07 | Yes | Stabilization!J17 |
| 2 | LS-14 change at datum, psi | 16 | 15.9921 | Yes | Stabilization!K17 |
| 2 | LS-18 three-day rate, psi/d | 1.33 | 1.3333 | Yes | Stabilization!D20 |
| 2 | LS-18 wellhead, psig | 1107.9 | 1107.9 | Yes | Stabilization!F20 |
| 2 | LS-18 datum now, psia | 1260 | 1260 | Yes | Stabilization!I20 |
| 2 | LS-18 datum +7 d, psia | 1270.6 | 1270.63 | Yes | Stabilization!J20 |
| 2 | LS-18 change at datum, psi | 10.6 | 10.6371 | Yes | Stabilization!K20 |
| 2 | OB-3 three-day rate, psi/d | -1.53 | -1.5333 | Yes | Stabilization!D23 |
| 2 | OB-3 wellhead, psig | 1155 | 1155 | Yes | Stabilization!F23 |
| 2 | OB-3 datum now, psia | 1313.9 | 1313.86 | Yes | Stabilization!I23 |
| 2 | OB-3 datum +7 d, psia | 1301.6 | 1301.61 | Yes | Stabilization!J23 |
| 2 | OB-3 change at datum, psi | -12.2 | -12.243 | Yes | Stabilization!K23 |
| 2 | Effect of unstabilized wells on field average: base, psia | 1277.1 | 1277.13 | Yes | Sensitivity!C5 |
| 2 | Effect of unstabilized wells on field average: +7 days, psia | 1277.9 | 1277.93 | Yes | Sensitivity!C6 |
| 2 | Effect of unstabilized wells on pressure-derived inventory, MMcf | 6 | 6.1924 | Yes | Sensitivity!G6 |
| 2 | Variance with unstabilized wells +7 days, MMcf | 153 | 152.796 | Yes | Sensitivity!H6 |
| 2 | Variance with unstabilized wells +7 days, percent | 0.0164 | 0.0164 | Yes | Sensitivity!I6 |
| 3 | Field average at datum, psia | 1277.1 | 1277.13 | Yes | Datum!L27 |
| 3 | Sum of weights used, acre-ft | 37173.8 | 37173.8 | Yes | Datum!O27 |
| 3 | LS-16 weight left out, acre-ft | 1631.7 | 1631.7 | Yes | Datum!L33 |
| 3 | LS-9 wellhead, psig | 880 | 880 | Yes | Datum!C13 |
| 3 | LS-9 fluid above datum, ft | 610.8 | 610.8 | Yes | Datum!J13 |
| 3 | LS-9 fluid head, psi | 300.5 | 300.514 | Yes | Datum!K13 |
| 3 | LS-9 datum pressure, psia | 1286.4 | 1286.37 | Yes | Datum!L13 |
| 3 | LS-9 datum if gas filled, psia | 999.6 | 999.614 | Yes | Column\_z!AO47 |
| 3 | Variance if LS-9 were treated as gas filled, percent | 0.0322 | 0.0322 | Yes | Sensitivity!I11 |
| 3 | Well with lowest datum pressure | LS-1 | LS-1 | Yes | Datum!M30 |
| 3 | Lowest datum pressure, psia | 1237.7 | 1237.67 | Yes | Datum!L30 |
| 3 | Highest datum pressure, psia | 1315 | 1314.96 | Yes | Datum!L31 |
| 3 | Well with highest datum pressure | OB-2 | OB-2 | Yes | Datum!M31 |
| 4 | Field average at datum, psia | 1277.1 | 1277.13 | Yes | Datum!L27 |
| 4 | z at field average | 0.8836 | 0.8836 | Yes | Sensitivity!D5 |
| 4 | p/z, psia | 1445.4 | 1445.4 | Yes | Sensitivity!E5 |
| 4 | As reported: field average, psia | 1277.1 | 1277.13 | Yes | Sensitivity!C5 |
| 4 | As reported: pressure-derived, MMcf | 9156 | 9155.74 | Yes | Sensitivity!F5 |
| 4 | As reported: variance, MMcf | 159 | 158.988 | Yes | Sensitivity!H5 |
| 4 | As reported: variance, percent | 0.0171 | 0.0171 | Yes | Sensitivity!I5 |
| 4 | Three unstabilized wells after 7 more days: field average, psia | 1277.9 | 1277.93 | Yes | Sensitivity!C6 |
| 4 | Three unstabilized wells after 7 more days: pressure-derived, MMcf | 9162 | 9161.93 | Yes | Sensitivity!F6 |
| 4 | Three unstabilized wells after 7 more days: variance, MMcf | 153 | 152.796 | Yes | Sensitivity!H6 |

… (211 more rows in the original file)

**Sheet: Basis**

| Calculation basis |   |   |   |   |   |
|---|---|---|---|---|---|
| Constants from SE-14 Rev 4 and gas analysis KGL-26-0331. Blue = input, black = formula. |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |
| Field and procedure |   |   |   |   |   |
| Atmospheric pressure at the field | 14.4 | psia | SE-14 section 2 |   |   |
| Datum | -4150 | ft MSL | SE-14 section 2 |   |   |
| Storage zone temperature at datum | 124 | °F | SE-14 section 2 |   |   |
| Average wellbore temperature, shut in | 91 | °F | SE-14 section 2 |   |   |
| °F to °R | 459.67 | °R | Absolute temperature conversion |   |   |
| Static column constant | 0.0187 |   | SE-14 section 4.1 |   |   |
| Base gas | 8200 | MMcf | SE-14 section 2 |   |   |
| Maximum total inventory | 15900 | MMcf | SE-14 section 2 |   |   |
| Reference line slope, both seasons | 6.241 | MMcf/psia | SE-14 section 7.1 |   |   |
| Reference line intercept, spring | 135 | MMcf | SE-14 section 7.1 |   |   |
| Reference line intercept, fall | 22 | MMcf | SE-14 section 7.1 |   |   |
| Verification limit on variance | 0.02 | of book | SE-14 section 7.3 |   |   |
| Stabilization limit, three-day average | 1 | psi/d | SE-14 section 3.3 |   |   |
| Extra days applied to an unstabilized well | 7 | days | SE-14 section 3.3 |   |   |
| OB-5 action level, change from 2014 to 2019 mean | 10 | psi | SE-14 section 7.4 |   |   |
| Gas |   |   |   |   |   |
| Specific gravity (air = 1) | 0.587 |   | KGL-26-0331 |   |   |
| Pseudocritical temperature | 352.4 | °R | KGL-26-0331, mole-fraction average, no CO2 correction |   |   |
| Pseudocritical pressure | 670.8 | psia | KGL-26-0331, mole-fraction average, no CO2 correction |   |   |
| Carbon dioxide | 0.01 | mole frac. | KGL-26-0331. Below 2 mole percent, so no correction (SE-14 section 4.3) |   |   |
| Dranchuk and Abou-Kassem (1975) coefficients |   |   |   |   |   |
| A1 | 0.3265 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A2 | -1.07 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A3 | -0.5339 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A4 | 0.0157 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A5 | -0.0517 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A6 | 0.5475 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A7 | -0.7361 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A8 | 0.1844 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A9 | 0.1056 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A10 | 0.6134 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| A11 | 0.721 |   | Dranchuk and Abou-Kassem (1975) |   |   |
| Temperature terms. z = 1 + C1·r + C2·r² - C3·r⁵ + C4·(1 + A11·r²)·r²·exp(-A11·r²), with r = 0.27·Ppr/(z·Tpr) |   |   |   |   |   |
| Absolute temperature, wellbore average | 550.67 | °R |   |   |   |
| Tpr, wellbore average | 1.5626 |   |   |   |   |
| C1, wellbore average | -0.5011 |   | A1 + A2/Tpr + A3/Tpr³ + A4/Tpr⁴ + A5/Tpr⁵ |   |   |
| C2, wellbore average | 0.152 |   | A6 + A7/Tpr + A8/Tpr² |   |   |
| C3, wellbore average | -0.0418 |   | A9·(A7/Tpr + A8/Tpr²) |   |   |
| C4, wellbore average | 0.1608 |   | A10/Tpr³ |   |   |
| Absolute temperature, storage zone | 583.67 | °R |   |   |   |
| Tpr, storage zone | 1.6563 |   |   |   |   |
| C1, storage zone | -0.4391 |   | A1 + A2/Tpr + A3/Tpr³ + A4/Tpr⁴ + A5/Tpr⁵ |   |   |
| C2, storage zone | 0.1703 |   | A6 + A7/Tpr + A8/Tpr² |   |   |
| C3, storage zone | -0.0398 |   | A9·(A7/Tpr + A8/Tpr²) |   |   |
| C4, storage zone | 0.135 |   | A10/Tpr³ |   |   |
| Gas analysis check, recomputed from composition |   |   |   |   |   |
| Component | Mole % | Mol. wt | Constants | Tc, °R | Pc, psia |
| Methane | 94.8 | 16.043 | Standard handbook values | 343 | 666.4 |
| Ethane | 3.1 | 30.07 | Standard handbook values | 549.6 | 706.5 |
| Propane | 0.35 | 44.097 | Standard handbook values | 665.7 | 616 |
| iso-Butane | 0.04 | 58.123 | Standard handbook values | 734.1 | 527.9 |
| n-Butane | 0.05 | 58.123 | Standard handbook values | 765.3 | 550.6 |
| Pentanes plus (as n-pentane) | 0.04 | 72.15 | Standard handbook values | 845.5 | 488.6 |
| Nitrogen | 0.62 | 28.013 | Standard handbook values | 227.2 | 493.1 |
| Carbon dioxide | 1 | 44.01 | Standard handbook values | 547.6 | 1071 |
| Total, mole percent | 100 |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Stabilization**

| Stabilization test (SE-14 section 3.3) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate = (Day 14 - Day 11)/3 from the recorders. Deadweight reading + 7 days at that rate is carried through Column\_z to datum. |   |   |   |   |   |   |   |   |   |   |   |
| Well | Recorder Day 11, psig | Recorder Day 14, psig | Rate, psi/d | Stabilized? | Deadweight, psig | Recorder less deadweight, psi | Wellhead +7 d, psig | Datum now, psia | Datum +7 d, psia | Change at datum, psi | Weight, acre-ft |
| LS-1 | 1088.1 | 1088.4 | 0.1 | Yes | 1088.9 | -0.5 | 1089.6 | 1237.67 | 1238.47 | 0.7969 | 1863.54 |
| LS-2 | 1097.2 | 1097.6 | 0.1333 | Yes | 1099.7 | -2.1 | 1100.63 | 1255.12 | 1256.19 | 1.0677 | 1557.88 |
| LS-3 | 1102.2 | 1102.4 | 0.0667 | Yes | 1101.6 | 0.8 | 1102.07 | 1252.39 | 1252.92 | 0.5315 | 1956.96 |
| LS-4 | 1104.8 | 1105.4 | 0.2 | Yes | 1107.1 | -1.7 | 1108.5 | 1258.43 | 1260.02 | 1.5945 | 1960.2 |
| LS-5 | 1111.1 | 1111.6 | 0.1667 | Yes | 1111.2 | 0.4 | 1112.37 | 1263.79 | 1265.12 | 1.3297 | 1796.76 |
| LS-6 | 1118.2 | 1119 | 0.2667 | Yes | 1118.7 | 0.3 | 1120.57 | 1273.3 | 1275.43 | 2.1296 | 1638.56 |
| LS-7 | 1109.6 | 1110.2 | 0.2 | Yes | 1110.4 | -0.2 | 1111.8 | 1265.03 | 1266.63 | 1.5986 | 1517.16 |
| LS-8 | 1127.3 | 1127.5 | 0.0667 | Yes | 1126.2 | 1.3 | 1126.67 | 1281.92 | 1282.45 | 0.5325 | 2268.48 |
| LS-9 | 877.6 | 878 | 0.1333 | Yes | 880 | -2 | 880.933 | 1286.37 | 1287.41 | 1.0402 | 2361.93 |
| LS-10 | 1120.5 | 1121.1 | 0.2 | Yes | 1122.2 | -1.1 | 1123.6 | 1281.07 | 1282.67 | 1.6027 | 2605.2 |
| LS-12 | 1124.9 | 1125.3 | 0.1333 | Yes | 1123.6 | 1.7 | 1124.53 | 1280.84 | 1281.91 | 1.0667 | 2258.34 |
| LS-13 | 1125.2 | 1125.4 | 0.0667 | Yes | 1126 | -0.6 | 1126.47 | 1284.45 | 1284.98 | 0.5338 | 2064.56 |
| LS-14 | 1093.5 | 1099.5 | 2 | No | 1098.6 | 0.9 | 1112.6 | 1252.07 | 1268.07 | 15.9921 | 1481.48 |
| LS-15 | 1138.7 | 1139.3 | 0.2 | Yes | 1138.5 | 0.8 | 1139.9 | 1293.5 | 1295.09 | 1.5945 | 2038.36 |
| LS-17 | 1126.6 | 1127.2 | 0.2 | Yes | 1128.1 | -0.9 | 1129.5 | 1287.74 | 1289.34 | 1.6027 | 2527.8 |
| LS-18 | 1103.2 | 1107.2 | 1.3333 | No | 1107.9 | -0.7 | 1117.23 | 1260 | 1270.63 | 10.6371 | 1835.16 |
| OB-1 | 1144.2 | 1144 | -0.0667 | Yes | 1144.6 | -0.6 | 1144.13 | 1308.27 | 1307.74 | -0.5352 | 1631.37 |
| OB-2 | 1154.3 | 1153.8 | -0.1667 | Yes | 1155.1 | -1.3 | 1153.93 | 1314.96 | 1313.63 | -1.332 | 1644.44 |
| OB-3 | 1159.3 | 1154.7 | -1.5333 | No | 1155 | -0.3 | 1144.27 | 1313.86 | 1301.61 | -12.243 | 1103.3 |
| OB-4 | 1148.8 | 1148.3 | -0.1667 | Yes | 1147.5 | 0.8 | 1146.33 | 1305.28 | 1303.95 | -1.3307 | 1062.32 |
| Wells not stabilized |   |   |   | 3 |   |   |   |   |   |   |   |
| Largest recorder to deadweight difference, psi |   |   |   | 2.1 |   |   |   |   |   |   |   |
| Mean recorder less deadweight, psi |   |   |   | -0.25 |   |   |   |   |   |   |   |

**Sheet: Column\_z**

| Static gas column: average z iteration (SE-14 section 4.1, DAK z at 91 °F) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one column. Each pass: mean pressure, reduced density r = 0.27·Ppr/(z·Tpr), new z, new bottom pressure. Eight passes; last column shows the change on the final pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Case | p1 top, psia | H gas, ft | 0.01875·G·H/Ta | z start | p2 start, psia | Pass 1<br>pm | Pass 1<br>r | Pass 1<br>z | Pass 1<br>p2 | Pass 2<br>pm | Pass 2<br>r | Pass 2<br>z | Pass 2<br>p2 | Pass 3<br>pm |
| LS-1 | Survey | 1103.3 | 4963.9 | 0.0992 | 0.9 | 1231.88 | 1167.59 | 0.3342 | 0.8676 | 1236.96 | 1170.13 | 0.3474 | 0.8638 | 1237.59 | 1170.44 |
| LS-2 | Survey | 1114.1 | 5139.9 | 0.1027 | 0.9 | 1248.81 | 1181.46 | 0.3381 | 0.8664 | 1254.34 | 1184.22 | 0.3521 | 0.8625 | 1255.02 | 1184.56 |
| LS-3 | Survey | 1116 | 4972.8 | 0.0994 | 0.9 | 1246.31 | 1181.15 | 0.338 | 0.8665 | 1251.65 | 1183.82 | 0.3519 | 0.8625 | 1252.3 | 1184.15 |
| LS-4 | Survey | 1121.5 | 4965.1 | 0.0992 | 0.9 | 1252.24 | 1186.87 | 0.3397 | 0.866 | 1257.67 | 1189.58 | 0.3538 | 0.862 | 1258.34 | 1189.92 |
| LS-5 | Survey | 1125.6 | 4988.4 | 0.0997 | 0.9 | 1257.46 | 1191.53 | 0.341 | 0.8656 | 1263.01 | 1194.3 | 0.3554 | 0.8616 | 1263.69 | 1194.65 |
| LS-6 | Survey | 1133.1 | 5020.9 | 0.1004 | 0.9 | 1266.76 | 1199.93 | 0.3434 | 0.8649 | 1272.5 | 1202.8 | 0.3582 | 0.8608 | 1273.21 | 1203.15 |
| LS-7 | Survey | 1124.8 | 5061.4 | 0.1012 | 0.9 | 1258.61 | 1191.7 | 0.3411 | 0.8656 | 1264.24 | 1194.52 | 0.3555 | 0.8616 | 1264.94 | 1194.87 |
| LS-8 | Survey | 1140.6 | 5022.9 | 0.1004 | 0.9 | 1275.2 | 1207.9 | 0.3457 | 0.8643 | 1281.09 | 1210.85 | 0.3609 | 0.8601 | 1281.82 | 1211.21 |
| LS-9 | Survey | 894.4 | 4318 | 0.0863 | 0.9 | 984.414 | 939.407 | 0.2689 | 0.8879 | 985.698 | 940.049 | 0.2727 | 0.8867 | 985.836 | 940.118 |
| LS-10 | Survey | 1136.6 | 5146.7 | 0.1029 | 0.9 | 1274.23 | 1205.41 | 0.345 | 0.8645 | 1280.22 | 1208.41 | 0.3601 | 0.8603 | 1280.97 | 1208.78 |
| LS-12 | Survey | 1138 | 5085.8 | 0.1016 | 0.9 | 1274.07 | 1206.04 | 0.3452 | 0.8644 | 1280 | 1209 | 0.3603 | 0.8602 | 1280.74 | 1209.37 |
| LS-13 | Survey | 1140.4 | 5114.5 | 0.1022 | 0.9 | 1277.57 | 1208.99 | 0.346 | 0.8642 | 1283.6 | 1212 | 0.3612 | 0.86 | 1284.34 | 1212.37 |
| LS-14 | Survey | 1113 | 5078.9 | 0.1015 | 0.9 | 1245.89 | 1179.45 | 0.3376 | 0.8666 | 1251.32 | 1182.16 | 0.3514 | 0.8627 | 1251.98 | 1182.49 |
| LS-15 | Survey | 1152.9 | 4941.9 | 0.0988 | 0.9 | 1286.63 | 1219.77 | 0.3491 | 0.8633 | 1292.65 | 1222.77 | 0.3648 | 0.859 | 1293.39 | 1223.15 |
| LS-17 | Survey | 1142.5 | 5143.9 | 0.1028 | 0.9 | 1280.76 | 1211.63 | 0.3468 | 0.864 | 1286.87 | 1214.69 | 0.3621 | 0.8597 | 1287.63 | 1215.07 |
| LS-18 | Survey | 1122.3 | 4987.4 | 0.0997 | 0.9 | 1253.75 | 1188.03 | 0.34 | 0.8659 | 1259.23 | 1190.76 | 0.3542 | 0.8619 | 1259.9 | 1191.1 |
| OB-1 | Survey | 1159 | 5197.3 | 0.1039 | 0.9 | 1300.8 | 1229.9 | 0.352 | 0.8625 | 1307.34 | 1233.17 | 0.3683 | 0.8581 | 1308.16 | 1233.58 |
| OB-2 | Survey | 1169.5 | 5024.7 | 0.1004 | 0.9 | 1307.56 | 1238.53 | 0.3545 | 0.8618 | 1314.04 | 1241.77 | 0.3711 | 0.8573 | 1314.85 | 1242.17 |
| OB-3 | Survey | 1169.4 | 4992.6 | 0.0998 | 0.9 | 1306.52 | 1237.96 | 0.3543 | 0.8619 | 1312.94 | 1241.17 | 0.3709 | 0.8573 | 1313.74 | 1241.57 |
| OB-4 | Survey | 1161.9 | 4991.9 | 0.0998 | 0.9 | 1298.12 | 1230.01 | 0.352 | 0.8625 | 1304.39 | 1233.14 | 0.3683 | 0.8581 | 1305.17 | 1233.54 |
| LS-1 | +7 days | 1104 | 4963.9 | 0.0992 | 0.9 | 1232.66 | 1168.33 | 0.3344 | 0.8675 | 1237.76 | 1170.88 | 0.3476 | 0.8637 | 1238.38 | 1171.19 |
| LS-2 | +7 days | 1115.03 | 5139.9 | 0.1027 | 0.9 | 1249.86 | 1182.45 | 0.3384 | 0.8664 | 1255.41 | 1185.22 | 0.3524 | 0.8624 | 1256.09 | 1185.56 |
| LS-3 | +7 days | 1116.47 | 4972.8 | 0.0994 | 0.9 | 1246.83 | 1181.65 | 0.3382 | 0.8664 | 1252.18 | 1184.32 | 0.3521 | 0.8625 | 1252.83 | 1184.65 |
| LS-4 | +7 days | 1122.9 | 4965.1 | 0.0992 | 0.9 | 1253.8 | 1188.35 | 0.3401 | 0.8659 | 1259.26 | 1191.08 | 0.3543 | 0.8619 | 1259.93 | 1191.42 |
| LS-5 | +7 days | 1126.77 | 4988.4 | 0.0997 | 0.9 | 1258.77 | 1192.77 | 0.3414 | 0.8655 | 1264.34 | 1195.55 | 0.3558 | 0.8615 | 1265.02 | 1195.89 |
| LS-6 | +7 days | 1134.97 | 5020.9 | 0.1004 | 0.9 | 1268.84 | 1201.91 | 0.344 | 0.8648 | 1274.62 | 1204.79 | 0.3589 | 0.8606 | 1275.33 | 1205.15 |
| LS-7 | +7 days | 1126.2 | 5061.4 | 0.1012 | 0.9 | 1260.18 | 1193.19 | 0.3415 | 0.8655 | 1265.84 | 1196.02 | 0.356 | 0.8614 | 1266.54 | 1196.37 |
| LS-8 | +7 days | 1141.07 | 5022.9 | 0.1004 | 0.9 | 1275.72 | 1208.39 | 0.3458 | 0.8642 | 1281.62 | 1211.34 | 0.361 | 0.86 | 1282.35 | 1211.71 |
| LS-9 | +7 days | 895.333 | 4318 | 0.0863 | 0.9 | 985.441 | 940.387 | 0.2691 | 0.8878 | 986.737 | 941.035 | 0.273 | 0.8866 | 986.875 | 941.104 |
| LS-10 | +7 days | 1138 | 5146.7 | 0.1029 | 0.9 | 1275.79 | 1206.9 | 0.3454 | 0.8644 | 1281.82 | 1209.91 | 0.3606 | 0.8602 | 1282.57 | 1210.28 |
| LS-12 | +7 days | 1138.93 | 5085.8 | 0.1016 | 0.9 | 1275.12 | 1207.02 | 0.3455 | 0.8644 | 1281.07 | 1210 | 0.3606 | 0.8601 | 1281.81 | 1210.37 |
| LS-13 | +7 days | 1140.87 | 5114.5 | 0.1022 | 0.9 | 1278.09 | 1209.48 | 0.3462 | 0.8642 | 1284.13 | 1212.5 | 0.3614 | 0.8599 | 1284.88 | 1212.87 |
| LS-14 | +7 days | 1127 | 5078.9 | 0.1015 | 0.9 | 1261.56 | 1194.28 | 0.3418 | 0.8654 | 1267.26 | 1197.13 | 0.3563 | 0.8613 | 1267.97 | 1197.48 |
| LS-15 | +7 days | 1154.3 | 4941.9 | 0.0988 | 0.9 | 1288.2 | 1221.25 | 0.3495 | 0.8632 | 1294.24 | 1224.27 | 0.3653 | 0.8589 | 1294.99 | 1224.64 |
| LS-17 | +7 days | 1143.9 | 5143.9 | 0.1028 | 0.9 | 1282.33 | 1213.11 | 0.3472 | 0.8639 | 1288.47 | 1216.19 | 0.3626 | 0.8596 | 1289.23 | 1216.57 |
| LS-18 | +7 days | 1131.63 | 4987.4 | 0.0997 | 0.9 | 1264.18 | 1197.91 | 0.3428 | 0.8651 | 1269.84 | 1200.74 | 0.3575 | 0.861 | 1270.54 | 1201.09 |
| OB-1 | +7 days | 1158.53 | 5197.3 | 0.1039 | 0.9 | 1300.27 | 1229.4 | 0.3519 | 0.8626 | 1306.81 | 1232.67 | 0.3681 | 0.8581 | 1307.62 | 1233.08 |
| OB-2 | +7 days | 1168.33 | 5024.7 | 0.1004 | 0.9 | 1306.26 | 1237.3 | 0.3541 | 0.8619 | 1312.71 | 1240.52 | 0.3707 | 0.8574 | 1313.52 | 1240.93 |
| OB-3 | +7 days | 1158.67 | 4992.6 | 0.0998 | 0.9 | 1294.53 | 1226.6 | 0.3511 | 0.8628 | 1300.73 | 1229.7 | 0.3671 | 0.8584 | 1301.51 | 1230.09 |
| OB-4 | +7 days | 1160.73 | 4991.9 | 0.0998 | 0.9 | 1296.81 | 1228.77 | 0.3517 | 0.8626 | 1303.06 | 1231.9 | 0.3679 | 0.8582 | 1303.84 | 1232.29 |
| LS-9 | As if gas filled | 894.4 | 4928.8 | 0.0985 | 0.9 | 997.858 | 946.129 | 0.2708 | 0.8873 | 999.424 | 946.912 | 0.2749 | 0.8859 | 999.593 | 946.997 |

… (more columns in the original file)

**Sheet: Datum**

| Pressures at datum, weights and field average (SE-14 sections 4 and 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LS-9 gas column ends at the fluid level; brine gradient from there to datum. LS-16 has no valid reading: pressure and weight both left out (SE-14 section 5.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Type | Wellhead, psig | Wellhead, psia | Elevation, ft MSL | Wellhead to datum, ft | Gas column, ft | Bottom of gas column, psia | za | Fluid above datum, ft | Fluid head, psi | Datum, psia | Area, acres | Net pay, ft | Weight, acre-ft | Share of weight |
| LS-1 | Injection/withdrawal | 1088.9 | 1103.3 | 813.9 | 4963.9 | 4963.9 | 1237.67 | 0.8633 | 0 | 0 | 1237.67 | 107.1 | 17.4 | 1863.54 | 0.0501 |
| LS-2 | Injection/withdrawal | 1099.7 | 1114.1 | 989.9 | 5139.9 | 5139.9 | 1255.12 | 0.862 | 0 | 0 | 1255.12 | 98.6 | 15.8 | 1557.88 | 0.0419 |
| LS-3 | Injection/withdrawal | 1101.6 | 1116 | 822.8 | 4972.8 | 4972.8 | 1252.39 | 0.862 | 0 | 0 | 1252.39 | 120.8 | 16.2 | 1956.96 | 0.0526 |
| LS-4 | Injection/withdrawal | 1107.1 | 1121.5 | 815.1 | 4965.1 | 4965.1 | 1258.43 | 0.8615 | 0 | 0 | 1258.43 | 121 | 16.2 | 1960.2 | 0.0527 |
| LS-5 | Injection/withdrawal | 1111.2 | 1125.6 | 838.4 | 4988.4 | 4988.4 | 1263.79 | 0.861 | 0 | 0 | 1263.79 | 111.6 | 16.1 | 1796.76 | 0.0483 |
| LS-6 | Injection/withdrawal | 1118.7 | 1133.1 | 870.9 | 5020.9 | 5020.9 | 1273.3 | 0.8602 | 0 | 0 | 1273.3 | 107.8 | 15.2 | 1638.56 | 0.0441 |
| LS-7 | Injection/withdrawal | 1110.4 | 1124.8 | 911.4 | 5061.4 | 5061.4 | 1265.03 | 0.861 | 0 | 0 | 1265.03 | 107.6 | 14.1 | 1517.16 | 0.0408 |
| LS-8 | Injection/withdrawal | 1126.2 | 1140.6 | 872.9 | 5022.9 | 5022.9 | 1281.92 | 0.8595 | 0 | 0 | 1281.92 | 166.8 | 13.6 | 2268.48 | 0.061 |
| LS-9 | Injection/withdrawal | 880 | 894.4 | 778.8 | 4928.8 | 4318 | 985.852 | 0.8865 | 610.8 | 300.514 | 1286.37 | 180.3 | 13.1 | 2361.93 | 0.0635 |
| LS-10 | Injection/withdrawal | 1122.2 | 1136.6 | 996.7 | 5146.7 | 5146.7 | 1281.07 | 0.8597 | 0 | 0 | 1281.07 | 167 | 15.6 | 2605.2 | 0.0701 |
| LS-12 | Injection/withdrawal | 1123.6 | 1138 | 935.8 | 5085.8 | 5085.8 | 1280.84 | 0.8597 | 0 | 0 | 1280.84 | 169.8 | 13.3 | 2258.34 | 0.0608 |
| LS-13 | Injection/withdrawal | 1126 | 1140.4 | 964.5 | 5114.5 | 5114.5 | 1284.45 | 0.8594 | 0 | 0 | 1284.45 | 157.6 | 13.1 | 2064.56 | 0.0555 |
| LS-14 | Injection/withdrawal | 1098.6 | 1113 | 928.9 | 5078.9 | 5078.9 | 1252.07 | 0.8622 | 0 | 0 | 1252.07 | 200.2 | 7.4 | 1481.48 | 0.0399 |
| LS-15 | Injection/withdrawal | 1138.5 | 1152.9 | 791.9 | 4941.9 | 4941.9 | 1293.5 | 0.8584 | 0 | 0 | 1293.5 | 155.6 | 13.1 | 2038.36 | 0.0548 |
| LS-16 | Injection/withdrawal | NR | NR | 884.5 | 5034.5 | NR | NR | NR | NR | NR | NR | 129.5 | 12.6 | 0 | 0 |
| LS-17 | Injection/withdrawal | 1128.1 | 1142.5 | 993.9 | 5143.9 | 5143.9 | 1287.74 | 0.8591 | 0 | 0 | 1287.74 | 191.5 | 13.2 | 2527.8 | 0.068 |
| LS-18 | Injection/withdrawal | 1107.9 | 1122.3 | 837.4 | 4987.4 | 4987.4 | 1260 | 0.8613 | 0 | 0 | 1260 | 149.2 | 12.3 | 1835.16 | 0.0494 |
| OB-1 | Observation, storage zone | 1144.6 | 1159 | 1047.3 | 5197.3 | 5197.3 | 1308.27 | 0.8574 | 0 | 0 | 1308.27 | 183.3 | 8.9 | 1631.37 | 0.0439 |
| OB-2 | Observation, storage zone | 1155.1 | 1169.5 | 874.7 | 5024.7 | 5024.7 | 1314.96 | 0.8567 | 0 | 0 | 1314.96 | 167.8 | 9.8 | 1644.44 | 0.0442 |
| OB-3 | Observation, storage zone | 1155 | 1169.4 | 842.6 | 4992.6 | 4992.6 | 1313.86 | 0.8567 | 0 | 0 | 1313.86 | 100.3 | 11 | 1103.3 | 0.0297 |
| OB-4 | Observation, storage zone | 1147.5 | 1161.9 | 841.9 | 4991.9 | 4991.9 | 1305.28 | 0.8574 | 0 | 0 | 1305.28 | 108.4 | 9.8 | 1062.32 | 0.0286 |
| Field average, weighted |   |   |   |   |   |   |   |   |   |   | 1277.13 |   |   | 37173.8 | 1 |
| Simple average, for comparison |   |   |   |   |   |   |   |   |   |   | 1277.8 |   |   |   |   |
| Wells used |   |   |   |   |   |   |   |   |   |   | 20 |   |   |   |   |
| Lowest datum pressure, psia |   |   |   |   |   |   |   |   |   |   | 1237.67 | LS-1 |   |   |   |
| Highest datum pressure, psia |   |   |   |   |   |   |   |   |   |   | 1314.96 | OB-2 |   |   |   |
| Spread, psi |   |   |   |   |   |   |   |   |   |   | 77.2929 |   |   |   |   |
| LS-16 weight, left out, acre-ft |   |   |   |   |   |   |   |   |   |   | 1631.7 |   |   |   |   |
| LS-16 weight as share of full field |   |   |   |   |   |   |   |   |   |   | 0.042 |   |   |   |   |

… (more columns in the original file)

**Sheet: Field\_z**

| z at 124 °F by direct substitution (DAK) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each pass: r = 0.27·Ppr/(z·Tpr), then new z. Rows 5 to 11 feed this survey and the sensitivities. Rows 14 to 37 recompute z for every past survey as a check on the method. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | p, psia | z start | Pass 1<br>r | Pass 1<br>z | Pass 2<br>r | Pass 2<br>z | Pass 3<br>r | Pass 3<br>z | Pass 4<br>r | Pass 4<br>z | Pass 5<br>r | Pass 5<br>z | Pass 6<br>r | Pass 6<br>z | Pass 7<br>r |
| Survey, as reported | 1277.13 | 0.88 | 0.3527 | 0.8833 | 0.3514 | 0.8836 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 |
| Unstabilized wells +7 days (LS-14, LS-18, OB-3) | 1277.93 | 0.88 | 0.3529 | 0.8832 | 0.3516 | 0.8835 | 0.3515 | 0.8835 | 0.3515 | 0.8835 | 0.3515 | 0.8835 | 0.3515 | 0.8835 | 0.3515 |
| All wells +7 days at their own rates | 1278.73 | 0.88 | 0.3531 | 0.8832 | 0.3519 | 0.8834 | 0.3518 | 0.8835 | 0.3517 | 0.8835 | 0.3517 | 0.8835 | 0.3517 | 0.8835 | 0.3517 |
| LS-16 included at the mean of its three nearest wells (OB-3, LS-7, LS-4) | 1277.21 | 0.88 | 0.3527 | 0.8833 | 0.3514 | 0.8835 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 | 0.8836 | 0.3513 |
| LS-16 included at the lowest pressure in the field | 1275.47 | 0.88 | 0.3522 | 0.8834 | 0.3509 | 0.8837 | 0.3508 | 0.8837 | 0.3508 | 0.8837 | 0.3508 | 0.8837 | 0.3508 | 0.8837 | 0.3508 |
| LS-9 left out of the average | 1276.5 | 0.88 | 0.3525 | 0.8833 | 0.3512 | 0.8836 | 0.3511 | 0.8836 | 0.3511 | 0.8836 | 0.3511 | 0.8836 | 0.3511 | 0.8836 | 0.3511 |
| LS-9 treated as gas filled (wrong; shows why the fluid shot matters) | 1258.91 | 0.88 | 0.3477 | 0.8844 | 0.3459 | 0.8848 | 0.3458 | 0.8848 | 0.3458 | 0.8848 | 0.3458 | 0.8848 | 0.3458 | 0.8848 | 0.3458 |
| Past surveys |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spring 2014 | 1270.5 | 0.88 | 0.3509 | 0.8837 | 0.3494 | 0.884 | 0.3493 | 0.884 | 0.3493 | 0.884 | 0.3493 | 0.884 | 0.3493 | 0.884 | 0.3493 |
| Fall 2014 | 2089.9 | 0.88 | 0.5771 | 0.8497 | 0.5977 | 0.8483 | 0.5987 | 0.8482 | 0.5987 | 0.8482 | 0.5987 | 0.8482 | 0.5987 | 0.8482 | 0.5987 |
| Spring 2015 | 1210.5 | 0.88 | 0.3343 | 0.8875 | 0.3315 | 0.8881 | 0.3312 | 0.8882 | 0.3312 | 0.8882 | 0.3312 | 0.8882 | 0.3312 | 0.8882 | 0.3312 |
| Fall 2015 | 2118.7 | 0.88 | 0.5851 | 0.8491 | 0.6064 | 0.8478 | 0.6073 | 0.8477 | 0.6074 | 0.8477 | 0.6074 | 0.8477 | 0.6074 | 0.8477 | 0.6074 |
| Spring 2016 | 1354 | 0.88 | 0.3739 | 0.8787 | 0.3745 | 0.8786 | 0.3745 | 0.8786 | 0.3745 | 0.8786 | 0.3745 | 0.8786 | 0.3745 | 0.8786 | 0.3745 |
| Fall 2016 | 2131.3 | 0.88 | 0.5886 | 0.8489 | 0.6101 | 0.8476 | 0.6111 | 0.8475 | 0.6111 | 0.8475 | 0.6111 | 0.8475 | 0.6111 | 0.8475 | 0.6111 |
| Spring 2017 | 1381.9 | 0.88 | 0.3816 | 0.8771 | 0.3829 | 0.8769 | 0.383 | 0.8768 | 0.383 | 0.8768 | 0.383 | 0.8768 | 0.383 | 0.8768 | 0.383 |
| Fall 2017 | 2144.2 | 0.88 | 0.5921 | 0.8487 | 0.614 | 0.8474 | 0.6149 | 0.8473 | 0.615 | 0.8473 | 0.615 | 0.8473 | 0.615 | 0.8473 | 0.615 |
| Spring 2018 | 1241.2 | 0.88 | 0.3428 | 0.8855 | 0.3406 | 0.886 | 0.3405 | 0.886 | 0.3404 | 0.886 | 0.3404 | 0.886 | 0.3404 | 0.886 | 0.3404 |
| Fall 2018 | 2119.9 | 0.88 | 0.5854 | 0.8491 | 0.6067 | 0.8478 | 0.6077 | 0.8477 | 0.6077 | 0.8477 | 0.6077 | 0.8477 | 0.6077 | 0.8477 | 0.6077 |
| Spring 2019 | 1310 | 0.88 | 0.3618 | 0.8813 | 0.3612 | 0.8814 | 0.3612 | 0.8814 | 0.3612 | 0.8814 | 0.3612 | 0.8814 | 0.3612 | 0.8814 | 0.3612 |
| Fall 2019 | 2129.8 | 0.88 | 0.5882 | 0.8489 | 0.6097 | 0.8476 | 0.6106 | 0.8476 | 0.6107 | 0.8476 | 0.6107 | 0.8476 | 0.6107 | 0.8476 | 0.6107 |
| Spring 2020 | 1380.8 | 0.88 | 0.3813 | 0.8772 | 0.3825 | 0.8769 | 0.3827 | 0.8769 | 0.3827 | 0.8769 | 0.3827 | 0.8769 | 0.3827 | 0.8769 | 0.3827 |
| Fall 2020 | 2140.4 | 0.88 | 0.5911 | 0.8487 | 0.6129 | 0.8475 | 0.6138 | 0.8474 | 0.6138 | 0.8474 | 0.6138 | 0.8474 | 0.6138 | 0.8474 | 0.6138 |
| Spring 2021 | 1248.9 | 0.88 | 0.3449 | 0.885 | 0.3429 | 0.8855 | 0.3428 | 0.8855 | 0.3428 | 0.8855 | 0.3428 | 0.8855 | 0.3428 | 0.8855 | 0.3428 |
| Fall 2021 | 2118.7 | 0.88 | 0.5851 | 0.8491 | 0.6064 | 0.8478 | 0.6073 | 0.8477 | 0.6074 | 0.8477 | 0.6074 | 0.8477 | 0.6074 | 0.8477 | 0.6074 |
| Spring 2022 | 1213.4 | 0.88 | 0.3351 | 0.8873 | 0.3323 | 0.8879 | 0.3321 | 0.888 | 0.3321 | 0.888 | 0.3321 | 0.888 | 0.3321 | 0.888 | 0.3321 |
| Fall 2022 | 2127.8 | 0.88 | 0.5876 | 0.849 | 0.6091 | 0.8476 | 0.61 | 0.8476 | 0.6101 | 0.8476 | 0.6101 | 0.8476 | 0.6101 | 0.8476 | 0.6101 |
| Spring 2023 | 1361 | 0.88 | 0.3759 | 0.8783 | 0.3766 | 0.8781 | 0.3766 | 0.8781 | 0.3766 | 0.8781 | 0.3766 | 0.8781 | 0.3766 | 0.8781 | 0.3766 |
| Fall 2023 | 2141.3 | 0.88 | 0.5913 | 0.8487 | 0.6131 | 0.8474 | 0.6141 | 0.8474 | 0.6141 | 0.8474 | 0.6141 | 0.8474 | 0.6141 | 0.8474 | 0.6141 |
| Spring 2024 | 1326.9 | 0.88 | 0.3664 | 0.8803 | 0.3663 | 0.8803 | 0.3663 | 0.8803 | 0.3663 | 0.8803 | 0.3663 | 0.8803 | 0.3663 | 0.8803 | 0.3663 |
| Fall 2024 | 2130.4 | 0.88 | 0.5883 | 0.8489 | 0.6099 | 0.8476 | 0.6108 | 0.8476 | 0.6108 | 0.8476 | 0.6108 | 0.8476 | 0.6108 | 0.8476 | 0.6108 |
| Spring 2025 | 1233.3 | 0.88 | 0.3406 | 0.886 | 0.3383 | 0.8865 | 0.3381 | 0.8866 | 0.3381 | 0.8866 | 0.3381 | 0.8866 | 0.3381 | 0.8866 | 0.3381 |
| Fall 2025 | 2126.1 | 0.88 | 0.5871 | 0.849 | 0.6086 | 0.8477 | 0.6095 | 0.8476 | 0.6096 | 0.8476 | 0.6096 | 0.8476 | 0.6096 | 0.8476 | 0.6096 |

… (more columns in the original file)

**Sheet: Rollforward**

| Book inventory roll-forward, Fall 2025 to Spring 2026 (SE-14 section 6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Volumes are Mcf at 14.73 psia and 60 °F, dry. Daily figures are summed from In\_Volumes. |   |   |   |   |   |   |
| Item | Mcf | MMcf | Source |   |   |   |
| Opening book inventory, Fall 2025 survey | 15809000 | 15809 | In\_History E29 |   |   |   |
| Plus injection, M-3 | 201348 | 201.348 | In\_Volumes column B |   |   |   |
| Less withdrawal, M-1 | -3618350 | -3618.35 | In\_Volumes column C |   |   |   |
| Less withdrawal, M-2 as recorded | -3017024 | -3017.02 | In\_Volumes column D |   |   |   |
| Less measurement adjustment no. 1, M-2, Jan 1 to 27 | -18640 | -18.64 | In\_Adjust E5. Adds to withdrawal. Not in the daily sheet. |   |   |   |
| Less compressor fuel | -41025 | -41.025 | In\_Volumes column E. Taken upstream of the meters, so not in M-1, M-2 or M-3. |   |   |   |
| Less blowdown and vent | -578 | -0.578 | In\_Volumes column F. Includes the LS-16 blowdown (adjustment no. 2 is zero). |   |   |   |
| Net change over the season | -6494269 | -6494.27 |   |   |   |   |
| Book inventory at shut-in, Spring 2026 | 9314731 | 9314.73 |   |   |   |   |
| Working gas, book less base gas |   | 1114.73 |   |   |   |   |
| Book inventory, Fall 2025, as share of maximum |   | 0.9943 |   |   |   |   |
| By month |   |   |   |   |   |   |
| Month | Injection M-3, Mcf | Withdrawal M-1, Mcf | Withdrawal M-2, Mcf | Compressor fuel, Mcf | Blowdown and vent, Mcf | Flow days entered |
| 2025-11-01 | 17546 | 534001 | 438461 | 6167 | 212 | 28 |
| 2025-12-01 | 38087 | 566560 | 473025 | 6832 | 0 | 31 |
| 2026-01-01 | 0 | 1142473 | 945832 | 11505 | 96 | 31 |
| 2026-02-01 | 145715 | 341174 | 290082 | 5637 | 112 | 28 |
| 2026-03-01 | 0 | 820234 | 692171 | 8729 | 158 | 31 |
| 2026-04-01 | 0 | 213908 | 177453 | 2155 | 0 | 6 |
| Total | 201348 | 3618350 | 3017024 | 41025 | 578 | 155 |

**Sheet: Verification**

| Variance by survey, 2014 to 2026 (SE-14 section 7) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Variance = book less pressure-derived. Past surveys use book and p/z as given in the history file. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey | Final reading | Season | Book, MMcf | p/z, psia | Pressure-derived, MMcf | Variance, MMcf | Variance, % of book | Within ±2.0%? | Change from survey before, MMcf | 2.0% limit, MMcf | Line p/z | Spring line | Fall line |
| Spring 2014 | 2014-04-22 | Spring | 9116 | 1437.2 | 9104.57 | 11.4348 | 0.0013 | Yes |   | 182.32 | 1300 | 8248.3 | 8135.3 |
| Fall 2014 | 2014-11-03 | Fall | 15380 | 2463.9 | 15399.2 | -19.1999 | -0.0012 | Yes | -30.6347 | 307.6 | 2600 | 16361.6 | 16248.6 |
| Spring 2015 | 2015-04-21 | Spring | 8631 | 1362.9 | 8640.86 | -9.8589 | -0.0011 | Yes | 9.341 | 172.62 |   |   |   |
| Fall 2015 | 2015-11-03 | Fall | 15641 | 2499.4 | 15620.8 | 20.2446 | 0.0013 | Yes | 30.1035 | 312.82 |   |   |   |
| Spring 2016 | 2016-04-19 | Spring | 9766 | 1541.1 | 9753.01 | 12.9949 | 0.0013 | Yes | -7.2497 | 195.32 |   |   |   |
| Fall 2016 | 2016-11-03 | Fall | 15704 | 2514.8 | 15716.9 | -12.8668 | -0.0008 | Yes | -25.8617 | 314.08 |   |   |   |
| Spring 2017 | 2017-04-18 | Spring | 9957 | 1576.1 | 9971.44 | -14.4401 | -0.0015 | Yes | -1.5733 | 199.14 |   |   |   |
| Fall 2017 | 2017-11-03 | Fall | 15826 | 2530.6 | 15815.5 | 10.5254 | 0.0007 | Yes | 24.9655 | 316.52 |   |   |   |
| Spring 2018 | 2018-04-24 | Spring | 8890 | 1400.9 | 8878.02 | 11.9831 | 0.0013 | Yes | 1.4577 | 177.8 |   |   |   |
| Fall 2018 | 2018-11-03 | Fall | 15621 | 2500.8 | 15629.5 | -8.4928 | -0.0005 | Yes | -20.4759 | 312.42 |   |   |   |
| Spring 2019 | 2019-04-23 | Spring | 9401 | 1486.3 | 9411 | -9.9983 | -0.0011 | Yes | -1.5055 | 188.02 |   |   |   |
| Fall 2019 | 2019-11-03 | Fall | 15712 | 2512.7 | 15703.8 | 8.2393 | 0.0005 | Yes | 18.2376 | 314.24 |   |   |   |
| Spring 2020 | 2020-04-21 | Spring | 9966 | 1574.6 | 9962.08 | 3.9214 | 0.0004 | Yes | -4.3179 | 199.32 |   |   |   |
| Fall 2020 | 2020-11-03 | Fall | 15781 | 2525.8 | 15785.5 | -4.5178 | -0.0003 | Yes | -8.4392 | 315.62 |   |   |   |
| Spring 2021 | 2021-04-20 | Spring | 8957 | 1410.4 | 8937.31 | 19.6936 | 0.0022 | Yes | 24.2114 | 179.14 |   |   |   |
| Fall 2021 | 2021-11-03 | Fall | 15644 | 2499.4 | 15620.8 | 23.2446 | 0.0015 | Yes | 3.551 | 312.88 |   |   |   |
| Spring 2022 | 2022-04-19 | Spring | 8715 | 1366.4 | 8662.7 | 52.2976 | 0.006 | Yes | 29.053 | 174.3 |   |   |   |
| Fall 2022 | 2022-11-03 | Fall | 15739 | 2510.4 | 15689.4 | 49.5936 | 0.0032 | Yes | -2.704 | 314.78 |   |   |   |
| Spring 2023 | 2023-04-25 | Spring | 9881 | 1549.9 | 9807.93 | 73.0741 | 0.0074 | Yes | 23.4805 | 197.62 |   |   |   |
| Fall 2023 | 2023-11-03 | Fall | 15872 | 2526.9 | 15792.4 | 79.6171 | 0.005 | Yes | 6.543 | 317.44 |   |   |   |
| Spring 2024 | 2024-04-23 | Spring | 9647 | 1507.3 | 9542.06 | 104.941 | 0.0109 | Yes | 25.3236 | 192.94 |   |   |   |
| Fall 2024 | 2024-11-03 | Fall | 15816 | 2513.4 | 15708.1 | 107.871 | 0.0068 | Yes | 2.9299 | 316.32 |   |   |   |
| Spring 2025 | 2025-04-22 | Spring | 8948 | 1391 | 8816.23 | 131.769 | 0.0147 | Yes | 23.8984 | 178.96 |   |   |   |
| Fall 2025 | 2025-11-03 | Fall | 15809 | 2508.4 | 15676.9 | 132.076 | 0.0084 | Yes | 0.3066 | 316.18 |   |   |   |
| Spring 2026 | 2026-04-21 | Spring | 9314.73 | 1445.4 | 9155.74 | 158.988 | 0.0171 | Yes | 26.9128 | 186.295 |   |   |   |
| Result for this survey |   |   | VERIFIED |   |   |   |   |   |   |   |   |   |   |
| Largest variance either way, Spring 2014 to Fall 2020, MMcf |   |   |   |   |   | 20.2446 |   |   |   |   |   |   |   |
| Pressure-derived working gas (less base gas), MMcf |   |   |   |   |   | 955.743 |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Growth**

| When the variance grows: withdrawal seasons against injection seasons |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change in variance from one survey to the next, sorted by what the field was doing in between. M-2 was changed from orifice to ultrasonic in Sep 2020; the first withdrawal season on it was 2020-21. |   |   |   |   |   |   |
| Interval ending | From | To | Days | Field was | Change in variance, MMcf | Period |
| Fall 2014 | 2014-04-22 | 2014-11-03 | 195 | Injecting | -30.6347 | Before |
| Spring 2015 | 2014-11-03 | 2015-04-21 | 169 | Withdrawing | 9.341 | Before |
| Fall 2015 | 2015-04-21 | 2015-11-03 | 196 | Injecting | 30.1035 | Before |
| Spring 2016 | 2015-11-03 | 2016-04-19 | 168 | Withdrawing | -7.2497 | Before |
| Fall 2016 | 2016-04-19 | 2016-11-03 | 198 | Injecting | -25.8617 | Before |
| Spring 2017 | 2016-11-03 | 2017-04-18 | 166 | Withdrawing | -1.5733 | Before |
| Fall 2017 | 2017-04-18 | 2017-11-03 | 199 | Injecting | 24.9655 | Before |
| Spring 2018 | 2017-11-03 | 2018-04-24 | 172 | Withdrawing | 1.4577 | Before |
| Fall 2018 | 2018-04-24 | 2018-11-03 | 193 | Injecting | -20.4759 | Before |
| Spring 2019 | 2018-11-03 | 2019-04-23 | 171 | Withdrawing | -1.5055 | Before |
| Fall 2019 | 2019-04-23 | 2019-11-03 | 194 | Injecting | 18.2376 | Before |
| Spring 2020 | 2019-11-03 | 2020-04-21 | 170 | Withdrawing | -4.3179 | Before |
| Fall 2020 | 2020-04-21 | 2020-11-03 | 196 | Injecting | -8.4392 | Before |
| Spring 2021 | 2020-11-03 | 2021-04-20 | 168 | Withdrawing | 24.2114 | After M-2 change |
| Fall 2021 | 2021-04-20 | 2021-11-03 | 197 | Injecting | 3.551 | After M-2 change |
| Spring 2022 | 2021-11-03 | 2022-04-19 | 167 | Withdrawing | 29.053 | After M-2 change |
| Fall 2022 | 2022-04-19 | 2022-11-03 | 198 | Injecting | -2.704 | After M-2 change |
| Spring 2023 | 2022-11-03 | 2023-04-25 | 173 | Withdrawing | 23.4805 | After M-2 change |
| Fall 2023 | 2023-04-25 | 2023-11-03 | 192 | Injecting | 6.543 | After M-2 change |
| Spring 2024 | 2023-11-03 | 2024-04-23 | 172 | Withdrawing | 25.3236 | After M-2 change |
| Fall 2024 | 2024-04-23 | 2024-11-03 | 194 | Injecting | 2.9299 | After M-2 change |
| Spring 2025 | 2024-11-03 | 2025-04-22 | 170 | Withdrawing | 23.8984 | After M-2 change |
| Fall 2025 | 2025-04-22 | 2025-11-03 | 195 | Injecting | 0.3066 | After M-2 change |
| Spring 2026 | 2025-11-03 | 2026-04-21 | 169 | Withdrawing | 26.9128 | After M-2 change |
| Summary | Count | Mean, MMcf |   | Lowest | Highest | Total, MMcf |
| Before, withdrawing | 6 | -0.6413 |   | -7.2497 | 9.341 | -3.8477 |
| Before, injecting | 7 | -1.7293 |   | -30.6347 | 30.1035 | -12.1049 |
| After, withdrawing | 6 | 25.48 |   | 23.4805 | 29.053 | 152.88 |
| After, injecting | 5 | 2.1253 |   | -2.704 | 6.543 | 10.6265 |
| Test of a steady loss: what a constant leak would have shown |   |   |   |   |   |   |
| Growth in variance, Fall 2020 to Spring 2026, MMcf |   | 163.506 |   |   |   |   |
| Days |   | 1995 |   |   |   |   |
| Equivalent steady rate, Mcf/d |   | 81.958 |   |   |   |   |
| Mean days in a withdrawal interval |   | 169.833 |   |   |   |   |
| Mean days in an injection interval |   | 195.2 |   |   |   |   |
| Steady loss would add per withdrawal interval, MMcf |   | 13.9192 |   |   |   |   |
| Steady loss would add per injection interval, MMcf |   | 15.9982 |   |   |   |   |
| Growth per year (one withdrawal and one injection interval), MMcf |   | 27.6053 |   |   |   |   |
| If growth continues at the same average |   |   |   |   |   |   |
| Fall 2026 variance, MMcf |   | 161.114 |   |   |   |   |
| Fall 2026 variance as % of the Fall 2025 book |   | 0.0102 |   |   |   |   |
| Spring 2027 variance, MMcf |   | 186.594 |   |   |   |   |
| Spring 2027 variance as % of the Spring 2026 book |   | 0.02 |   |   |   |   |
| Spring 2028 variance, MMcf |   | 214.199 |   |   |   |   |
| Highest spring book since 2014, MMcf |   | 9966 |   |   |   |   |
| 2.0% limit at that book, MMcf |   | 199.32 |   |   |   |   |
| Size of the M-2 error that would explain it |   |   |   |   |   |   |
| M-2 withdrawal this season with adjustment no. 1, MMcf |   | 3035.66 |   |   |   |   |
| Mean growth per withdrawal season as % of that volume |   | 0.0084 |   |   |   |   |
| Compressor fuel this season, MMcf |   | 41.025 |   |   |   |   |
| Total annulus vent rate, Mcf/d |   | 5.4 |   |   |   |   |
| That vent rate over the days since Fall 2020, MMcf |   | 10.773 |   |   |   |   |

**Sheet: M2\_check**

| M-2 to M-1 split before and after the January recalibration |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Daily ratio on withdrawal days. The transducer was recalibrated at 14:30 on Jan 27, 2026. M-1 was not touched. |   |   |   |   |   |   |   |   |
| Gas day | M-1, Mcf | M-2, Mcf | M-2 / M-1 | Period | As recorded (no adjustment) | Nov-Dec | Jan 1-27 | After Jan 27 |
| 2025-11-03 | 0 | 0 |   |   | Withdrawal days | 50 | 27 | 60 |
| 2025-11-04 | 17937 | 14715 | 0.8204 | Nov-Dec | M-1, Mcf | 1100561 | 1015665 | 1502124 |
| 2025-11-05 | 28951 | 23661 | 0.8173 | Nov-Dec | M-2, Mcf | 911486 | 839998 | 1265540 |
| 2025-11-06 | 39765 | 34485 | 0.8672 | Nov-Dec | M-2 / M-1 on total volume | 0.8282 | 0.827 | 0.8425 |
| 2025-11-07 | 28799 | 25074 | 0.8707 | Nov-Dec | Mean of daily ratios | 0.8267 | 0.8277 | 0.8428 |
| 2025-11-08 | 25128 | 21460 | 0.854 | Nov-Dec | Standard error of the mean | 0.0062 | 0.0085 | 0.0048 |
| 2025-11-09 | 19747 | 14597 | 0.7392 | Nov-Dec |   |   |   |   |
| 2025-11-10 | 26858 | 22197 | 0.8265 | Nov-Dec | Daily ratio after recalibration less Nov-Dec | 0.0161 |   |   |
| 2025-11-11 | 36773 | 29996 | 0.8157 | Nov-Dec | Standard error of that difference | 0.0079 |   |   |
| 2025-11-12 | 34029 | 25361 | 0.7453 | Nov-Dec | Difference in standard errors | 2.043 |   |   |
| 2025-11-13 | 28706 | 22898 | 0.7977 | Nov-Dec | Adjustment no. 1 as % of M-2 for Jan 1-27 | 0.0222 |   |   |
| 2025-11-14 | 10986 | 8883 | 0.8086 | Nov-Dec | Nov-Dec shortfall if the split after Jan 27 is right, MMcf | 15.737 |   |   |
| 2025-11-15 | 30002 | 23452 | 0.7817 | Nov-Dec | Nov-Dec shortfall if the January error (%) applied, MMcf | 20.2264 |   |   |
| 2025-11-16 | 6490 | 5280 | 0.8136 | Nov-Dec | Book inventory with the first figure taken off, MMcf | 9298.99 |   |   |
| 2025-11-17 | 2991 | 2355 | 0.7874 | Nov-Dec | Variance then, MMcf | 143.251 |   |   |
| 2025-11-18 | 0 | 0 |   |   | Variance then, % of book | 0.0154 |   |   |
| 2025-11-19 | 8902 | 7753 | 0.8709 | Nov-Dec | Book inventory with the second figure taken off, MMcf | 9294.5 |   |   |
| 2025-11-20 | 22150 | 19750 | 0.8916 | Nov-Dec | Variance then, MMcf | 138.762 |   |   |
| 2025-11-21 | 24775 | 20322 | 0.8203 | Nov-Dec | Variance then, % of book | 0.0149 |   |   |
| 2025-11-22 | 22833 | 20306 | 0.8893 | Nov-Dec |   |   |   |   |
| 2025-11-23 | 0 | 0 |   |   |   |   |   |   |
| 2025-11-24 | 3747 | 3240 | 0.8647 | Nov-Dec |   |   |   |   |
| 2025-11-25 | 19323 | 15714 | 0.8132 | Nov-Dec |   |   |   |   |
| 2025-11-26 | 22729 | 18647 | 0.8204 | Nov-Dec |   |   |   |   |
| 2025-11-27 | 30840 | 23600 | 0.7652 | Nov-Dec |   |   |   |   |
| 2025-11-28 | 28427 | 23580 | 0.8295 | Nov-Dec |   |   |   |   |
| 2025-11-29 | 7566 | 6884 | 0.9099 | Nov-Dec |   |   |   |   |
| 2025-11-30 | 5547 | 4251 | 0.7664 | Nov-Dec |   |   |   |   |
| 2025-12-01 | 7927 | 6560 | 0.8276 | Nov-Dec |   |   |   |   |
| 2025-12-02 | 12930 | 11022 | 0.8524 | Nov-Dec |   |   |   |   |
| 2025-12-03 | 25336 | 20998 | 0.8288 | Nov-Dec |   |   |   |   |
| 2025-12-04 | 26567 | 22396 | 0.843 | Nov-Dec |   |   |   |   |
| 2025-12-05 | 26550 | 22403 | 0.8438 | Nov-Dec |   |   |   |   |
| 2025-12-06 | 17451 | 14916 | 0.8547 | Nov-Dec |   |   |   |   |
| 2025-12-07 | 21080 | 18724 | 0.8882 | Nov-Dec |   |   |   |   |
| 2025-12-08 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-09 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-10 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-11 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-12 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-13 | 7219 | 5684 | 0.7874 | Nov-Dec |   |   |   |   |
| 2025-12-14 | 24699 | 19564 | 0.7921 | Nov-Dec |   |   |   |   |
| 2025-12-15 | 32262 | 27760 | 0.8605 | Nov-Dec |   |   |   |   |
| 2025-12-16 | 17690 | 13772 | 0.7785 | Nov-Dec |   |   |   |   |
| 2025-12-17 | 17727 | 15091 | 0.8513 | Nov-Dec |   |   |   |   |
| 2025-12-18 | 33095 | 28100 | 0.8491 | Nov-Dec |   |   |   |   |
| 2025-12-19 | 36394 | 33906 | 0.9316 | Nov-Dec |   |   |   |   |
| 2025-12-20 | 18902 | 16355 | 0.8653 | Nov-Dec |   |   |   |   |
| 2025-12-21 | 25398 | 19835 | 0.781 | Nov-Dec |   |   |   |   |
| 2025-12-22 | 24615 | 21685 | 0.881 | Nov-Dec |   |   |   |   |
| 2025-12-23 | 6306 | 4851 | 0.7693 | Nov-Dec |   |   |   |   |
| 2025-12-24 | 0 | 0 |   |   |   |   |   |   |
| 2025-12-25 | 5976 | 4619 | 0.7729 | Nov-Dec |   |   |   |   |
| 2025-12-26 | 19104 | 15758 | 0.8249 | Nov-Dec |   |   |   |   |
| 2025-12-27 | 25589 | 20354 | 0.7954 | Nov-Dec |   |   |   |   |
| 2025-12-28 | 28839 | 24966 | 0.8657 | Nov-Dec |   |   |   |   |
| 2025-12-29 | 39868 | 31745 | 0.7963 | Nov-Dec |   |   |   |   |

… (98 more rows in the original file)

… (17 more sheets in the original file: Ref\_lines, Sensitivity, Obs\_annuli, Hand\_calc, Checks, In\_Wells, In\_Recorder, In\_Deadweight, In\_Fluid, In\_Annulus, In\_FieldNotes, In\_Boundary, In\_Volumes, In\_Adjust, In\_History, In\_HistOB, In\_Events)

## LS-IV-2026S\_Report\_DRAFT.docx

[Open the file](output/LS-IV-2026S_Report_DRAFT.docx) · Word document, 669 KB

**DRAFT FOR CLIENT REVIEW**

Inventory Verification Report

Laurel Shoals Storage Field, Roane County, West Virginia

Spring 2026 shut-in survey, April 7 to 21, 2026

[TABLE]

Table 1. Survey conditions against SE-14

**Contents**

1\. Management summary 2

2\. Survey conditions 3

3\. Pressures by well 3

4\. Field average pressure, z and p/z 5

5\. Book inventory roll-forward 5

6\. Verification 6

7\. Observation wells and annuli 9

8\. Conclusions and recommendations 9

Appendix A. Calculation basis 11

**Engineer’s signature and seal**

| Signature             |     | Seal |
|-----------------------|-----|------|
| Name                  |     |      |
| License no. and state |     |      |
| Date                  |     |      |

Table 2. Wells not stabilized, and the effect of seven more days at the same rate

#### 1. Management summary

**The book inventory stands.** The books show 9,315 million cubic feet (MMcf) in Laurel Shoals at the April 2026 shut-in. The pressure in the field says 9,156 MMcf. The gap is 159 MMcf, or 1.71 percent of the book figure, inside the 2.0 percent limit. The book is verified and no formal notice is due.

**The gap has grown every year since 2020, and at this rate it reaches the limit next spring.** Up to 2020 the two figures agreed within 20 MMcf. Since then the gap has widened by about 28 MMcf a year. By spring 2027 it would be about 187 MMcf, which is 2.0 percent of a book the size of this one. The fall 2026 survey will look better, near 1.0 percent, only because the field is fuller then. The gap itself will not have closed.

**The pattern points to a withdrawal meter reading low. It does not look like a steady leak. This is not yet proven.** The gap widens in winter, when gas is going out, and barely moves in summer. It began with the first winter after withdrawal meter M-2 was changed in September 2020. A steady leak would widen it in both seasons. The two monitoring wells outside the storage zone show no sign of escaping gas.

**What we ask you to do**

1.  Leave the book at 9,315 MMcf. Do not adjust it yet.

2.  Approve an independent test of meter M-2 this summer, finished before withdrawals resume in November. If the test or the meter’s past records show it read low, the book can be corrected. If both are clean, the search turns to lost gas.

3.  Until then, plan late-winter deliveries on about 159 MMcf less gas than the book shows. Working gas at this shut-in was 956 MMcf by pressure, against 1,115 MMcf on the book.

**Also new this spring.** Water was found in well LS-9, which was dry last fall. We allowed for it, and it does not change the result. LS-16 was under repair and could not be read; that does not change the result either.

(picture: Bar chart of the gap between book and pressure-derived inventory for 25 surveys. Near zero to 2020, then rising each year to 159 MMcf in Spring 2026, just under the limit of 186.)

Figure 1. Gap between book inventory and pressure-derived inventory. Unlabeled bars are fall surveys.

#### 2. Survey conditions

The survey met SE-14 section 3 at every well but LS-16. Table 1 sets each requirement against what was done.

| **Requirement**                                              | **This survey**                                                                                                                                                                                                   |
|--------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| At least 14 days shut in                                     | Station blocked in at 10:00 on April 7. First final reading at 10:05 on April 21. The block valve was checked on April 15 and was holding, with no flow through M-1 or M-2 since April 7.                         |
| Deadweight reading on the last day is the pressure of record | All wells but LS-16 read on April 21 by H. Long. Chandler tester s/n 23-1187, certified February 19, 2026.                                                                                                        |
| Recorders read daily                                         | Read daily. LS-3 was out April 11 to 13 (battery) and was replaced. The gap is outside the three days used for the stabilization test. Final recorder and deadweight readings agree within 2.1 psi at every well. |
| Fluid levels in all storage zone wells                       | Shot April 20, and April 21 at LS-9. Only LS-9 had fluid above datum. LS-16 was not shot.                                                                                                                         |
| Annulus pressures and vent rates in the same week            | Read April 20 at all 21 storage zone wells. LS-16 was read by the rig crew.                                                                                                                                       |
| Current gas analysis                                         | KGL-26-0331, sampled March 24, 2026. Carbon dioxide is 1.00 percent, so no correction applies (SE-14 section 4.3).                                                                                                |

Table 3. Pressures at datum and weights, April 21, 2026

##### Wells used and not used

The field average uses 20 of the 21 storage zone wells: 16 injection/withdrawal wells and OB-1 to OB-4. LS-16 is on a rig with a plug set and has no valid reading, so its pressure and its weight are both left out (SE-14 section 5.2). It carries 4.2 percent of the full field weight. OB-5 and OB-6 are never in the average. LS-11 was plugged in 2023.

##### Stabilization

Three wells changed by 1.0 psi per day or more over the last three days. SE-14 keeps them in the average. The field notes mention LS-14. They do not mention LS-18 or OB-3, which also fail the test. OB-3 is falling, not rising: it sits near the edge of the field, where pressure was highest when the field was shut in.

| **Well** | **Three-day rate, psi/d** | **Wellhead Apr 21, psig** | **Datum Apr 21, psia** | **Datum after 7 more days, psia** | **Change at datum, psi** |
|----------|---------------------------|---------------------------|------------------------|-----------------------------------|--------------------------|
| LS-14    | +2.00                     | 1,098.6                   | 1,252.1                | 1,268.1                           | +16.0                    |
| LS-18    | +1.33                     | 1,107.9                   | 1,260.0                | 1,270.6                           | +10.6                    |
| OB-3     | −1.53                     | 1,155.0                   | 1,313.9                | 1,301.6                           | −12.2                    |

Table 4. Field average

Together they would raise the field average from 1,277.1 to 1,277.9 psia and the pressure-derived inventory by 6 MMcf. The variance would be 153 MMcf, or 1.64 percent. The result does not depend on them, and we see no need for a longer shut-in.

#### 3. Pressures by well

Wellhead deadweight readings were carried to the datum at −4,150 ft MSL by the static gas column in SE-14 section 4. Weight is assigned area times net pay. Appendix A works LS-1 and LS-9 through by hand.

| **Well**          | **Wellhead, psig** | **Wellhead, psia** | **Gas column, ft** | **Fluid head, psi** | **Datum, psia** | **Less field average, psi** | **Weight, acre-ft** | **Share, %** |
|-------------------|--------------------|--------------------|--------------------|---------------------|-----------------|-----------------------------|---------------------|--------------|
| LS-1              | 1,088.9            | 1,103.3            | 4,963.9            | 0.0                 | 1,237.7         | −39.5                       | 1,863.5             | 5.01         |
| LS-2              | 1,099.7            | 1,114.1            | 5,139.9            | 0.0                 | 1,255.1         | −22.0                       | 1,557.9             | 4.19         |
| LS-3              | 1,101.6            | 1,116.0            | 4,972.8            | 0.0                 | 1,252.4         | −24.7                       | 1,957.0             | 5.26         |
| LS-4              | 1,107.1            | 1,121.5            | 4,965.1            | 0.0                 | 1,258.4         | −18.7                       | 1,960.2             | 5.27         |
| LS-5              | 1,111.2            | 1,125.6            | 4,988.4            | 0.0                 | 1,263.8         | −13.3                       | 1,796.8             | 4.83         |
| LS-6              | 1,118.7            | 1,133.1            | 5,020.9            | 0.0                 | 1,273.3         | −3.8                        | 1,638.6             | 4.41         |
| LS-7              | 1,110.4            | 1,124.8            | 5,061.4            | 0.0                 | 1,265.0         | −12.1                       | 1,517.2             | 4.08         |
| LS-8              | 1,126.2            | 1,140.6            | 5,022.9            | 0.0                 | 1,281.9         | +4.8                        | 2,268.5             | 6.10         |
| LS-9              | 880.0              | 894.4              | 4,318.0            | 300.5               | 1,286.4         | +9.2                        | 2,361.9             | 6.35         |
| LS-10             | 1,122.2            | 1,136.6            | 5,146.7            | 0.0                 | 1,281.1         | +3.9                        | 2,605.2             | 7.01         |
| LS-12             | 1,123.6            | 1,138.0            | 5,085.8            | 0.0                 | 1,280.8         | +3.7                        | 2,258.3             | 6.08         |
| LS-13             | 1,126.0            | 1,140.4            | 5,114.5            | 0.0                 | 1,284.4         | +7.3                        | 2,064.6             | 5.55         |
| LS-14\*           | 1,098.6            | 1,113.0            | 5,078.9            | 0.0                 | 1,252.1         | −25.1                       | 1,481.5             | 3.99         |
| LS-15             | 1,138.5            | 1,152.9            | 4,941.9            | 0.0                 | 1,293.5         | +16.4                       | 2,038.4             | 5.48         |
| LS-16             | No reading         |                    |                    |                     |                 |                             | Not used            |              |
| LS-17             | 1,128.1            | 1,142.5            | 5,143.9            | 0.0                 | 1,287.7         | +10.6                       | 2,527.8             | 6.80         |
| LS-18\*           | 1,107.9            | 1,122.3            | 4,987.4            | 0.0                 | 1,260.0         | −17.1                       | 1,835.2             | 4.94         |
| OB-1              | 1,144.6            | 1,159.0            | 5,197.3            | 0.0                 | 1,308.3         | +31.1                       | 1,631.4             | 4.39         |
| OB-2              | 1,155.1            | 1,169.5            | 5,024.7            | 0.0                 | 1,315.0         | +37.8                       | 1,644.4             | 4.42         |
| OB-3\*            | 1,155.0            | 1,169.4            | 4,992.6            | 0.0                 | 1,313.9         | +36.7                       | 1,103.3             | 2.97         |
| OB-4              | 1,147.5            | 1,161.9            | 4,991.9            | 0.0                 | 1,305.3         | +28.1                       | 1,062.3             | 2.86         |
| **Field average** |                    |                    |                    |                     | **1,277.1**     |                             | **37,173.8**        | **100.00**   |

Table 5. Sensitivity of the result to the wells used

\* Not stabilized; see Table 2. Shaded: water above datum. LS-16 weight, if it had been read, would be 1,631.7 acre-ft.

(picture: Well map of Laurel Shoals with datum pressure posted at each well inside the original gas-water contact.)

Figure 2. Datum pressures, psia, April 21, 2026. \* Not stabilized. Base: drawing LS-G-014 Rev 7.

##### LS-9

LS-9 read 880.0 psig at the wellhead, more than 200 psi below every other well. The fluid shot explains it. Brine stands at 4,318 ft, 610.8 ft above datum, and adds 300.5 psi. With that included the datum pressure is 1,286.4 psia, in line with LS-6, LS-17, LS-18 and OB-2 around it. Treated as gas filled, LS-9 would have come out at 999.6 psia and the survey would have failed at 3.22 percent, wrongly.

Pressure is lowest at LS-1 in the center (1,237.7 psia) and highest at the four edge observation wells, up to 1,315.0 psia at OB-2. That is the expected shape after a withdrawal season: the producing wells draw down the center, and the edges lag.

#### 4. Field average pressure, z and p/z

| **Quantity**                                                    | **Value**    | **SE-14** |
|-----------------------------------------------------------------|--------------|-----------|
| Field average pressure at datum, weighted by area times net pay | 1,277.1 psia | 5.1       |
| z at the field average and 124 °F                               | 0.8836       | 4.3, 5.3  |
| p/z                                                             | 1,445.4 psia | 5.3       |

Table 6. Book inventory, Fall 2025 to Spring 2026

As a check on the method, we recomputed z for all 24 past surveys from their average pressures. Every value matches the history file to four decimals.

| **Case**                                           | **Field average, psia** | **Pressure-derived, MMcf** | **Variance, MMcf** | **Variance, %** |
|----------------------------------------------------|-------------------------|----------------------------|--------------------|-----------------|
| As reported                                        | 1,277.1                 | 9,156                      | 159                | 1.71            |
| Three unstabilized wells after 7 more days         | 1,277.9                 | 9,162                      | 153                | 1.64            |
| LS-16 included at the mean of OB-3, LS-7 and LS-4  | 1,277.2                 | 9,156                      | 158                | 1.70            |
| LS-16 included at the lowest pressure in the field | 1,275.5                 | 9,143                      | 172                | 1.84            |
| LS-9 left out of the average                       | 1,276.5                 | 9,151                      | 164                | 1.76            |

Table 7. Variance for every survey since 2014

No case takes the variance past 2.0 percent. The margin is thin, though. A field average only 3.5 psi lower would have put this survey over the limit.

#### 5. Book inventory roll-forward

The roll-forward starts from the Fall 2025 book figure and covers gas days November 3, 2025 to April 6, 2026. There was no flow from then to the final readings on April 21.

| **Item**                                                | **Mcf**       |
|---------------------------------------------------------|---------------|
| Book inventory, Fall 2025 survey                        | 15,809,000    |
| Plus injection, meter M-3                               | 201,348       |
| Less withdrawal, meter M-1                              | −3,618,350    |
| Less withdrawal, meter M-2, as recorded                 | −3,017,024    |
| Less measurement adjustment no. 1, M-2, January 1 to 27 | −18,640       |
| Less compressor fuel                                    | −41,025       |
| Less blowdown and vent                                  | −578          |
| **Book inventory at shut-in, Spring 2026**              | **9,314,731** |

Table 8. Indicator wells against SE-14 section 7.4

In MMcf, the closing figure is 9,315. Volumes at 14.73 psia and 60 °F, dry.

Adjustment no. 1 corrects an under-measured withdrawal, so it lowers the book. Adjustment no. 2 is zero: the LS-16 blowdown is already in the daily sheet. Fuel is taken upstream of the meters and is deducted separately. Annulus vent gas is not booked. At 5.4 Mcf per day in total it comes to less than 1 MMcf over the season.

Two entries in the volume record need a word from Gas Measurement. Neither holds up this result.

- December 9 carries the remark “M-2 flow computer down 2 hr, volume estimated,” but every volume that day is zero. The days on either side were injection days and M-1 is also zero, so we have taken it as a day with no flow.

- The January adjustment starts on January 1, but the meter readings suggest the fault was there earlier. Section 6 gives the evidence. It would lower the book by a further 16 to 20 MMcf.

#### 6. Verification

**The Spring 2026 book inventory is verified.** At p/z of 1,445.4 psia the spring reference line gives 6.241 × 1,445.4 + 135 = 9,156 MMcf. Book is 9,315 MMcf. The variance is 159 MMcf, or 1.71 percent, against a limit of ±2.0 percent (186 MMcf).

(picture: Plot of inventory against p over z. Surveys to 2020 lie on the reference lines. Later surveys lie progressively above them. Spring 2026 is furthest above in the spring group.)

Figure 3. Total inventory against p/z, with the SE-14 reference lines

| **Survey**      | **Book, MMcf** | **p/z, psia** | **Pressure-derived, MMcf** | **Variance, MMcf** | **Variance, %** | **Change since last survey, MMcf** | **Within ±2.0%** |
|-----------------|----------------|---------------|----------------------------|--------------------|-----------------|------------------------------------|------------------|
| Spring 2014     | 9,116          | 1,437.2       | 9,105                      | 11                 | 0.13            |                                    | Yes              |
| Fall 2014       | 15,380         | 2,463.9       | 15,399                     | −19                | −0.12           | −30.6                              | Yes              |
| Spring 2015     | 8,631          | 1,362.9       | 8,641                      | −10                | −0.11           | +9.3                               | Yes              |
| Fall 2015       | 15,641         | 2,499.4       | 15,621                     | 20                 | 0.13            | +30.1                              | Yes              |
| Spring 2016     | 9,766          | 1,541.1       | 9,753                      | 13                 | 0.13            | −7.2                               | Yes              |
| Fall 2016       | 15,704         | 2,514.8       | 15,717                     | −13                | −0.08           | −25.9                              | Yes              |
| Spring 2017     | 9,957          | 1,576.1       | 9,971                      | −14                | −0.15           | −1.6                               | Yes              |
| Fall 2017       | 15,826         | 2,530.6       | 15,815                     | 11                 | 0.07            | +25.0                              | Yes              |
| Spring 2018     | 8,890          | 1,400.9       | 8,878                      | 12                 | 0.13            | +1.5                               | Yes              |
| Fall 2018       | 15,621         | 2,500.8       | 15,629                     | −8                 | −0.05           | −20.5                              | Yes              |
| Spring 2019     | 9,401          | 1,486.3       | 9,411                      | −10                | −0.11           | −1.5                               | Yes              |
| Fall 2019       | 15,712         | 2,512.7       | 15,704                     | 8                  | 0.05            | +18.2                              | Yes              |
| Spring 2020     | 9,966          | 1,574.6       | 9,962                      | 4                  | 0.04            | −4.3                               | Yes              |
| Fall 2020       | 15,781         | 2,525.8       | 15,786                     | −5                 | −0.03           | −8.4                               | Yes              |
| Spring 2021     | 8,957          | 1,410.4       | 8,937                      | 20                 | 0.22            | +24.2                              | Yes              |
| Fall 2021       | 15,644         | 2,499.4       | 15,621                     | 23                 | 0.15            | +3.6                               | Yes              |
| Spring 2022     | 8,715          | 1,366.4       | 8,663                      | 52                 | 0.60            | +29.1                              | Yes              |
| Fall 2022       | 15,739         | 2,510.4       | 15,689                     | 50                 | 0.32            | −2.7                               | Yes              |
| Spring 2023     | 9,881          | 1,549.9       | 9,808                      | 73                 | 0.74            | +23.5                              | Yes              |
| Fall 2023       | 15,872         | 2,526.9       | 15,792                     | 80                 | 0.50            | +6.5                               | Yes              |
| Spring 2024     | 9,647          | 1,507.3       | 9,542                      | 105                | 1.09            | +25.3                              | Yes              |
| Fall 2024       | 15,816         | 2,513.4       | 15,708                     | 108                | 0.68            | +2.9                               | Yes              |
| Spring 2025     | 8,948          | 1,391.0       | 8,816                      | 132                | 1.47            | +23.9                              | Yes              |
| Fall 2025       | 15,809         | 2,508.4       | 15,677                     | 132                | 0.84            | +0.3                               | Yes              |
| **Spring 2026** | **9,315**      | **1,445.4**   | **9,156**                  | **159**            | **1.71**        | **+26.9**                          | **Yes**          |

Table 9. Annuli with pressure or vent gas, April 20, 2026

Variance is book less pressure-derived. Past surveys use the book and p/z in the survey history file. Differences are taken before rounding, so some rows differ by 1 from the rounded figures.

##### What the history shows

**The variance has left its old range.** Through Fall 2020 it stayed within ±20 MMcf. It has been positive at all 11 surveys since and is now 159 MMcf. The twelve surveys behind the reference lines scatter by 15 MMcf (one standard error). Survey scatter cannot produce this.

**Percent of book hides the trend.** The variance was 1.47 percent in Spring 2025 and 0.84 percent in Fall 2025, yet it was 132 MMcf both times. Only the inventory underneath it changed. The trend should be read in MMcf.

**It grows in withdrawal seasons.** Over the six withdrawal seasons since M-2 was changed, the variance grew by 23 to 29 MMcf each time, 25.5 on average. Over the five injection seasons it averaged 2.1. Before the change, withdrawal seasons averaged −0.6 MMcf. Single intervals did swing by as much as 30 MMcf in those years, so one season would prove little. Six in a row do.

(picture: Two bar charts of variance by survey, in MMcf and percent. Both rise from 2021. Percent is lower in fall than in spring for a similar variance in MMcf.)

Figure 4. Variance for every survey since 2014, in MMcf and as a percent of book

(picture: Bar chart of change in variance per interval. Since 2020 each withdrawal season adds 23 to 29 MMcf; injection seasons add almost nothing. A steady loss would add about 14 and 16.)

Figure 5. Change in variance from each survey to the next

##### What could cause it

**A steady loss does not fit.** Spread evenly, the growth since Fall 2020 is 82 Mcf per day. That would add about 14 MMcf in each withdrawal interval and 16 in each injection interval. Figure 5 shows nothing like that. The rate is also about 15 times the total measured at the annulus vents. A loss that occurs only while gas is being withdrawn would fit the pattern, and the survey cannot rule that out.

**LS-11 is not the cause.** Withdrawal-season growth was much the same after it was plugged in May 2023 as before.

**The reference lines are not the cause.** Refitting the twelve original surveys returns the SE-14 lines: slope 6.241, intercepts 135 and 22. A change in the reservoir’s pore volume would scale the variance with p/z, making it about 1.7 times larger in fall than in spring. Since 2020 it has never moved by more than 6.5 MMcf from a spring to the next fall. The books have drifted, not the lines. Water moving into the storage zone would push the other way and make the book look low.

**M-2 fits, but is not proven.** It went from orifice to ultrasonic in September 2020, and the growth starts with the next withdrawal season. If M-2 alone is responsible it is reading about 0.8 percent low, too little to see from day to day. M-1 reading low would leave the same seasonal pattern, but nothing on it changed in 2020.

**January’s transducer fault is a second sign.** M-2’s static pressure transducer read low and was recalibrated on January 27. M-2 ran at 0.827 of M-1 before that in January and 0.843 afterward. In November and December the ratio was 0.828, the same as in the faulty period. That suggests the fault was there from at least the start of the season. The change in the daily ratio is about 2 standard errors, so it is an indication only. Corrected back to November, the variance would be 139 to 143 MMcf and the book would still be verified. The issued January correction does not explain the trend: with it in the book, this season’s growth was 27 MMcf, much like the five before.

#### 7. Observation wells and annuli

No observation well reached an action level. Neither indicator well shows gas leaving the storage zone.

| **Well**                  | **Reading**                     | **History**                                   | **Action level**           | **Status** |
|---------------------------|---------------------------------|-----------------------------------------------|----------------------------|------------|
| OB-5, Big Injun, 2,014 ft | 611.9 psig                      | 2014 to 2019 mean 611.0 psig; change +0.9 psi | More than 10 psi from mean | Within     |
| OB-6, northeast saddle    | 0 psig, no gas. Fluid at 238 ft | Spring fluid levels 237 to 246 ft since 2014  | Any gas at surface         | Within     |

Table 10. What the data suggest, and what would settle it

Both wells watch a single point each. They are good evidence against a large loss near them, and weaker evidence about the rest of the field. OB-1 to OB-4 are in the storage zone and are reported in Table 3.

| **Well**  | **Pressure, psig** | **Vent rate, Mcf/d** | **Fall 2025, Mcf/d** | **Change, Mcf/d** |
|-----------|--------------------|----------------------|----------------------|-------------------|
| LS-2      | 6                  | 0.3                  | 0.3                  | 0.0               |
| LS-5      | 14                 | 1.1                  | 1.0                  | +0.1              |
| LS-12     | 31                 | 3.4                  | 3.1                  | +0.3              |
| LS-17     | 9                  | 0.6                  | 0.7                  | −0.1              |
| **Total** |                    | **5.4**              | **5.1**              | **+0.3**          |

Table 11. Recommendations

The other 17 storage zone wells read zero pressure and zero vent rate.

The total is far below the 50 Mcf per day booking threshold. At today’s rates, the vents would account for about 11 MMcf since Fall 2020, against 164 MMcf of growth in the variance. LS-12 has the highest rate and is slightly up. Its gas is dry, and its source has not been identified.

#### 8. Conclusions and recommendations

##### Supported by the data

- The Spring 2026 book inventory of 9,315 MMcf is verified, with a variance of 159 MMcf (1.71 percent).

- The variance is real and has been growing since Fall 2020 by about 28 MMcf a year. At that rate it is about 187 MMcf in Spring 2027, at the limit for a book like this one. By Spring 2028, at about 214 MMcf, it would be over the limit for any spring book since 2014.

- The growth comes in withdrawal seasons. It is not a steady loss, it is not LS-11, and it is not the reference lines.

##### Suggested, not proven

| **Suggested**                                                                                                                                                                                                           | **What would settle it**                                                                                                                                                                                                                                                                                                                                    |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M-2 has under-measured withdrawals by about 0.8 percent since September 2020.                                                                                                                                           | A flow calibration of M-2, as found, good to about 0.2 percent. About 0.8 percent low explains the trend. A clean test alone does not clear M-2, because its transducer was recalibrated in January and an old error may already be gone. Its calibration records since 2020 must be read with the test. If both are clean, look to M-1 and then to a loss. |
| The January transducer fault was present before January 1.                                                                                                                                                              | M-2 static pressure records before January 27, against an independent pressure on the same header.                                                                                                                                                                                                                                                          |
| Storage zone water has reached LS-9. The fluid is formation brine, and the well is about 1,500 ft inside the original gas-water contact. One well at one survey does not show that water is advancing across the field. | Unload the well and see whether brine returns. Repeat fluid shots at LS-9 and its neighbors at the fall survey. Compare a water sample with Oriskany brine from OB-6.                                                                                                                                                                                       |
| The LS-12 annulus gas may or may not be storage gas.                                                                                                                                                                    | Composition of a vent sample against analysis KGL-26-0331.                                                                                                                                                                                                                                                                                                  |

Table 12. Basis

##### Recommendations

|     | **Recommendation**                                                                                                                                                                                                                                                                                  | **Reason**                                                                                                                                                                                | **By**                                                     |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| 1   | Carry 9,315 MMcf forward as the book. Make no correction for the variance now.                                                                                                                                                                                                                      | The book is verified, and the cause is not established. A correction made now would have to be guessed.                                                                                   | Storage Engineering, now                                   |
| 2   | Test M-2 before the next withdrawal season: as-found check of the pressure and temperature transmitters, audit of the flow computer settings, then an independent flow calibration. Change nothing until as-found results are recorded. Inspect the M-1 orifice plate and tube in the same program. | It is the leading explanation, and the run should be idle during injection. As-found results are needed to correct past seasons. M-1 is the other meter that could give the same pattern. | VP Operations to approve now; complete by October 31, 2026 |
| 3   | Review the start date of adjustment no. 1, confirm the December 9 entry, pull the M-2 transducer calibration records since September 2020, and tabulate the M-2 to M-1 split for every season since 2014.                                                                                           | Needs no field work. It may move this season’s book by 16 to 20 MMcf, and a step in the split at September 2020 would point to M-2 before the test is done.                               | Gas Measurement, June 30, 2026                             |
| 4   | Until items 2 and 3 report, take 159 MMcf off book working gas when planning late-season deliveries. At this shut-in that leaves 956 MMcf, not 1,115.                                                                                                                                               | If withdrawals were under-measured, the difference is not in the field.                                                                                                                   | Operations, now                                            |
| 5   | Keep the reference lines as they are.                                                                                                                                                                                                                                                               | They still reproduce from the original surveys. Refitting them to recent surveys would absorb the drift and hide it. Revisit only if both meters test good.                               | No action                                                  |
| 6   | Add a trend test to SE-14 section 7: investigate when the variance is outside ±30 MMcf at two surveys running.                                                                                                                                                                                      | The percent test cannot see a slow drift, least of all in fall. Thirty MMcf is twice the scatter of the reference surveys. This test would have flagged the drift in Fall 2022.           | Storage Engineering, next SE-14 revision                   |
| 7   | Sample and unload LS-9. Re-shoot it monthly until the fall survey, then shoot LS-6, LS-17, LS-18 and OB-2 with it.                                                                                                                                                                                  | Water is new here. It affects deliverability and, if missed, would have failed this survey.                                                                                               | Field Operations, from June 2026                           |
| 8   | Have LS-16 back and readable before the October shut-in.                                                                                                                                                                                                                                            | The rig work is due to finish in June. A second missed survey would leave its part of the field unread for a year.                                                                        | Field Operations, October 2026                             |
| 9   | Sample the LS-12 annulus gas.                                                                                                                                                                                                                                                                       | Highest vent rate in the field, slightly up, source unknown. It is too small to explain the variance.                                                                                     | Field Operations, at the next annulus check                |

Table 13. Temperature terms

#### Appendix A. Calculation basis

##### A.1 Constants and assumptions

| **Item**                             | **Value**            | **Source**                     |
|--------------------------------------|----------------------|--------------------------------|
| Atmospheric pressure                 | 14.4 psia            | SE-14 section 2                |
| Datum                                | −4,150 ft MSL        | SE-14 section 2                |
| Average wellbore temperature         | 91 °F = 550.67 °R    | SE-14 section 2                |
| Storage zone temperature             | 124 °F = 583.67 °R   | SE-14 section 2                |
| Gas gravity                          | 0.587                | KGL-26-0331                    |
| Pseudocritical temperature, pressure | 352.4 °R, 670.8 psia | KGL-26-0331, no CO₂ correction |
| Brine gradient, LS-9                 | 0.492 psi/ft         | Survey workbook, Fluid level   |

Table 14. LS-1 iteration

Where the procedure leaves a choice, we assumed the following.

- The three-day rate for an unstabilized well comes from its recorder, Day 11 to Day 14, and is applied to the deadweight reading. A falling well is tested the same way as a rising one.

- Past surveys are used as they stand in the history file. Their well-by-well pressures were not supplied.

- The projections in Sections 1 and 8 repeat the average growth since Fall 2020. They are not forecasts of inventory.

##### A.2 Equations

Static gas column (SE-14 section 4.1), and the Dranchuk and Abou-Kassem z-factor (1975):

> p₂ = p₁ exp\[ 0.01875 G H / (T_(a) z_(a)) \]
>

… (the rest is in the original file)
