# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chickpea\_flour\_Salmonella\_calculations.xlsx

[Open the file](output/Chickpea_flour_Salmonella_calculations.xlsx) · Excel workbook, 77 KB

**Sheet: 0 Start here**

| Chickpea flour and Salmonella: numbers and calculations |   |   |   |   |
|---|---|---|---|---|
| Companion to the Word report. Every result is a live formula; change a blue cell and the answers move. |   |   |   |   |
| Main results | Kill, log | Colour ΔE\* | aw when heated | Meaning |
| Dry flour, made as in the September trial | 1.8571 | 2.0884 | 0.18 | Fails. Needs 5.0 |
| Flour you buy now, lot of 27 October | 2.7424 | 2.1402 | 0.24 | Fails. Shipped to Sweetgrass |
| Flour you buy now, driest usual lot at the line's limit | 5.6546 | 2.2119 | 0.354 | Passes with almost no margin |
| Flour you buy now, interim settings | 7.4775 | 2.7592 | 0.354 | Passes; colour inside RM-104 (3.5) |
| Best possible if dried first | 5 | 3.2726 | 0.22 | Reaches 5 log only by going too dark (limit 2.8) |
| Recommended: heat first, then dry | 6.5978 | 2.4346 | 0.354 | Passes on paper. Cooler and kill still to be proved |
| Sheet | Retrace in this order |   |   | What it does |
| 1 Evidence | first |   |   | What each document gave and whether to trust it |
| 2 Sorption | second |   |   | Turns moisture into aw, and 80 °C aw into 25 °C aw |
| 3 Kill-time model | third |   |   | D-values from the papers, the fit, and three checks |
| 4 Hold time | fourth |   |   | Tracer data to first-flour-out time |
| 5 Colour model | fifth |   |   | Colour constants and the check against real lots |
| 6 Scenarios | sixth |   |   | Kill and colour for every case in the report |
| 7 Lots | seventh |   |   | Every lot, July to October |
| 8 Moisture window | eighth |   |   | Limits for the recommended process |
| 9 Review re-check | ninth |   |   | Why "moisture doesn't matter" is wrong |
| 10 Rules |   |   |   | Newsletter claims |
| 11 Assumptions |   |   |   | What I assumed and what is still unknown |
| Blue = typed in from a document or chosen by me. Black = formula. Yellow = a number used in the report. |   |   |   |   |
| aw25 = water activity at 25 °C. % wb = grams of water per 100 g of flour. "g/100 g dry solids" = per 100 g of dry flour. |   |   |   |   |
| D = minutes to kill 90 % of Salmonella. Kill in log = time ÷ D. 5 log = 99.999 %. |   |   |   |   |
| Worked example, September trial: D at 89.4 °C and aw25 0.18 is 4.3 min. First flour is out after 9 × 3.0/3.4 = 7.9 min. 7.9 ÷ 4.3 = 1.9 log. |   |   |   |   |

**Sheet: 1 Evidence**

| What each document is, what I took from it, and how far it can be trusted |   |   |   |   |
|---|---|---|---|---|
| Only documents in the folder are cited. "Lean on" means I used its numbers in the decision. |   |   |   |   |
| Document | Verdict | What I took (with place) | Strengths | Weak points and limits |
| Haldorsen et al. 2023<br>J. Low-Moisture Food Saf. 14:211–213 | LEAN ON<br>aw25 0.35–0.60 | 12 Salmonella and 12 E. faecium D-values (Table 4, p.212); moistures (Table 1, p.211); eq. 1 constants (p.212). | Five-strain cocktail incl. resistant strains; lawn-grown; sealed cells; aw re-checked at 25 °C before and after; injured cells recovered; 3 replicates; 5-log curves straight. | One commercial lot. Authors say not to use below aw 0.35 or outside 75–90 °C. Its E. faecium endorsement stops at 0.35. |
| Quispe-Lang et al. 2025<br>Food Therm. Lett. 11:58–59 | LEAN ON<br>after converting aw | 9 Salmonella and 9 E. faecium D-values (Table 2, p.58); moistures (Table 1, p.58). | Cocktail; moisture confirmed unchanged; injury checked; 3 replicates; the only sound data on flour as dry as RM-117. | Its aw was measured at 80 °C (Methods, "Water activity", p.58), not 25 °C. Read on your scale, "0.37" is about 0.17. The authors missed this when comparing with Haldorsen. One flour, no values above 90 °C. |
| Oduya &amp; Strand 2022<br>Cereal Pulse Process. Sci. 29:140–141 | LEAN ON | GAB constants (Table 2) and check points (Table 1), p.140; hysteresis (Table 3, p.141). | Three mills, no difference between them; reproduces Haldorsen at 25 °C, Quispe-Lang at 80 °C and Line 2 finished aw. | Says nothing about Salmonella. Adsorption curve; small offset for flour being dried. |
| Vasquez-Thorne et al. 2024<br>Cereal Pulse Process. Sci. 31:402–403 | LEAN ON<br>for colour only | Colour and protein rate constants and z-values (Table 1, p.402); lipoxygenase (Table 2, p.403). | 3 replicates; predicts the colour of 23 chickpea lots on Line 2 within about 7 %. | No microbiology. One flour. |
| Tran-Whitlock &amp; Demirel 2026<br>Front. Notes Food Process. 6:19 | DO NOT USE | Nothing for the decision. Values used only to show the error (sheet 3, check 2). | Moisture before inoculation is clearly stated, which lets the error be traced. | 1 mL of broth went into 20 g of flour and the aw was not re-measured. The flour heated was near aw 0.57, not 0.20. Also: LT2 is a laboratory strain known for low heat resistance; broth-grown; XLD agar misses injured cells; 2 replicates; flour used within 1 h. Funded by a dry-mix equipment maker. |
| Arceneaux et al. 2026 and Table S1<br>Int. Rev. Food Process Microbiol. 41:77–78 | DATA YES<br>CONCLUSION NO | 56 D-values (Table S1) re-analysed on sheet 9. | Open data; values for the three studies in the folder match the originals. | Mixes aw measured at 25 and 80 °C; includes Tran-Whitlock as "0.20"; ignores that studies differ; drops aw because p &gt; 0.05; sizes the treatment from the average flour. Its 90 °C for 10 min gives about 2.4 log in flour at aw25 0.17. |
| Norquay report NPV-23-118, Nov 2023 | NO LONGER COVERS THE LINE | Settings (sec. 3), sampling times (secs. 4–5), D and hold used (secs. 2, 6), conclusion and revalidation advice (sec. 7). | Real in-plant test; three runs; more than 5.6 log on every sample taken; flour left the hold at 7.5 % moisture, like usual lots today. | Run at 3.0 rpm; line now runs 3.4. Samples at 18, 22, 26 min, though flour starts to leave at 9. Calculated with the 22 min average. No moisture limit. Coldest test reading 89.7 °C, limit claimed 89.0. Chickpea only, but claims pea and lentil. Advises revalidation after equipment change (4 Mar … |
| Line 2 records, Jul–Oct 2026 | LEAN ON | All lots (sheet 7); tracer (sheet 4); trial trace (lowest outlet 89.4 °C at 10:35 and 10:38); line notes. | Finished aw agrees with Oduya from the recorded moisture to within 0.005. | Moisture is by NIR, checked weekly. No tracer at 3.4 rpm. Cooler performance is a supplier figure only. |
| RM-117 rev. C draft 3 | REQUIREMENT | aw 0.22 max at 25 °C, ΔE\* 2.8 max, soluble protein 75 % min, 5-log; RM-104 limits. | Limits have shelf-trial and consumer-panel reasons behind them. | Accepts a "letter of support" for the 5-log. A letter does not show the conditions were met. See report section 3. |
| High Plains Addendum 7, rev. 4 | REQUIREMENT | B1–B4, C1–C3, D1–D2. | In force 1 Feb 2026. Part of your vendor agreement. | Scope A is dry products eaten without cooking. Check whether refrigerated dough is inside it. |
| Dry Goods Weekly, 4 Nov 2026 | NOT A SOURCE | Three claims, checked on sheet 10. |   | No citations. Says itself it is not legal advice. |

**Sheet: 2 Sorption**

| Moisture to water activity (Oduya 2022) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Links flour moisture to water activity (aw) at any of three temperatures. This is what lets the two chickpea studies be compared. GAB: M = M0·C·K·aw / \[(1–K·aw)(1–K·aw+C·K·aw)\]. Inverse used throughout: aw = \[–B + √(B²+4AM)\] / (2AK), where A = M(C–1), B = M0·C – M(C–2). M is g water per 100 g dry … |   |   |   |   |   |   |   |
| Temperature, °C | M0 | C | K | Source |   |   |   |
| 25 | 6.5 | 15 | 0.8 | Oduya Table 2, p.140 |   |   |   |
| 50 | 5.5 | 11.2 | 0.83 | Oduya Table 2, p.140 |   |   |   |
| 80 | 4.6 | 8 | 0.86 | Oduya Table 2, p.140 |   |   |   |
| A. The equation reproduces the paper's own measurements (Oduya Table 1) |   |   |   |   |   |   |   |
| aw | Measured 25 °C | Equation 25 °C | Measured 80 °C | Equation 80 °C |   |   |   |
| 0.11 | 4.17 | 4.215 | 2.34 | 2.3132 |   |   |   |
| 0.23 | 6.17 | 6.148 | 3.82 | 3.8052 |   |   |   |
| 0.33 | 7.3 | 7.4474 | 4.84 | 4.8826 |   |   |   |
| 0.43 | 8.86 | 8.7909 | 6.12 | 6.0174 |   |   |   |
| 0.53 | 10.49 | 10.3476 | 7.31 | 7.3551 |   |   |   |
| 0.65 | 12.69 | 12.7566 | 9.67 | 9.4945 |   |   |   |
| 0.75 | 15.64 | 15.5585 | 12.07 | 12.1237 |   |   |   |
| B. The same flour has two water activities: one at 25 °C, one at 80 °C |   |   |   |   |   |   |   |
| Flour | Moisture, g/100 g dry solids | Moisture, % wet basis | aw printed in paper | Equation aw at 80 °C | Equation aw at 25 °C | Paper measured aw at | Reading |
| Quispe-Lang, Dry | 5.3 | 5.0332 | 0.37 | 0.3681 | 0.171 | 80 °C | Printed value matches the 80 °C curve |
| Quispe-Lang, Medium | 6.1 | 5.7493 | 0.44 | 0.4368 | 0.2265 | 80 °C | Printed value matches the 80 °C curve |
| Quispe-Lang, Upper | 7.2 | 6.7164 | 0.52 | 0.5195 | 0.3108 | 80 °C | Printed value matches the 80 °C curve |
| Haldorsen, driest | 7.8 | 7.2356 | 0.35 | 0.5587 | 0.3571 | 25 °C | Printed value matches the 25 °C curve |
| Haldorsen, middle | 9 | 8.2569 | 0.45 | 0.626 | 0.4445 | 25 °C | Printed value matches the 25 °C curve |
| Haldorsen, wettest | 11.7 | 10.4745 | 0.6 | 0.7365 | 0.602 | 25 °C | Printed value matches the 25 °C curve |
| Your RM-117 limit and every Line 2 "Finished aw" are at 25 °C. So Quispe-Lang's "0.37" flour is about 0.17 on your scale, drier than RM-117 asks for. |   |   |   |   |   |   |   |
| C. Moisture at key water activities, 25 °C |   |   |   |   |   |   |   |
| What | aw 25 °C | Moisture, g/100 g dry solids | Moisture, % wet basis |   |   |   |   |
| RM-117 maximum | 0.22 | 6.0119 | 5.671 |   |   |   |   |
| Upper shelf-trial point in RM-117 | 0.31 | 7.1901 | 6.7078 |   |   |   |   |
| Bottom of Haldorsen range | 0.35 | 7.7066 | 7.1552 |   |   |   |   |
| RM-104 maximum | 0.42 | 8.6496 | 7.961 |   |   |   |   |
| 2023 test feed (Norquay) | 0.48 | 9.5325 | 8.7029 |   |   |   |   |
| Hysteresis: when flour is dried down (desorption) it holds up to 0.5 g/100 g more water at the same aw near 0.4, and 0.14 at 0.23 (Oduya Table 3). The adsorption curve used here therefore slightly overstates the drying needed, which is the safe side for hitting 0.22. |   |   |   |   |   |   |   |

**Sheet: 3 Kill-time model**

| How long it takes to kill 90 % (D-value), from both usable chickpea studies |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 21 Salmonella D-values from Haldorsen 2023 (Table 4) and Quispe-Lang 2025 (Table 2), with water activity put on the 25 °C scale. Fit: log10 D = a + b·(T–80) + c·aw25, ordinary least squares, live LINEST. Use inside 80–90 °C and aw25 0.17–0.31 (Quispe-Lang), 75–90 °C and aw25 0.35–0.60 … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Moisture, g/100 g dry solids | aw as printed | aw at 25 °C (used) | T, °C | D Salmonella, min | SE | log10 D | T – 80 | aw25 | D from fit, min | Measured / fit | D E. faecium, min | E. faecium / Salmonella |
| Haldorsen 2023 | 7.8 | 0.35 | 0.35 | 75 | 12.4 | 0.79 | 1.0934 | -5 | 0.35 | 12.5049 | 0.9916 | 14.1 | 1.1371 |
| Haldorsen 2023 | 7.8 | 0.35 | 0.35 | 80 | 6.04 | 0.32 | 0.781 | 0 | 0.35 | 5.7824 | 1.0445 | 5.77 | 0.9553 |
| Haldorsen 2023 | 7.8 | 0.35 | 0.35 | 85 | 2.85 | 0.22 | 0.4548 | 5 | 0.35 | 2.6739 | 1.0659 | 2.7 | 0.9474 |
| Haldorsen 2023 | 7.8 | 0.35 | 0.35 | 90 | 1.3 | 0.07 | 0.1139 | 10 | 0.35 | 1.2364 | 1.0514 | 1.36 | 1.0462 |
| Haldorsen 2023 | 9 | 0.45 | 0.45 | 75 | 6.21 | 0.48 | 0.7931 | -5 | 0.45 | 6.364 | 0.9758 | 8.24 | 1.3269 |
| Haldorsen 2023 | 9 | 0.45 | 0.45 | 80 | 2.97 | 0.13 | 0.4728 | 0 | 0.45 | 2.9428 | 1.0092 | 4.01 | 1.3502 |
| Haldorsen 2023 | 9 | 0.45 | 0.45 | 85 | 1.34 | 0.09 | 0.1271 | 5 | 0.45 | 1.3608 | 0.9847 | 1.77 | 1.3209 |
| Haldorsen 2023 | 9 | 0.45 | 0.45 | 90 | 0.64 | 0.05 | -0.1938 | 10 | 0.45 | 0.6292 | 1.0171 | 0.75 | 1.1719 |
| Haldorsen 2023 | 11.7 | 0.6 | 0.6 | 75 | 2.39 | 0.1 | 0.3784 | -5 | 0.6 | 2.3105 | 1.0344 | 4.4 | 1.841 |
| Haldorsen 2023 | 11.7 | 0.6 | 0.6 | 80 | 1.04 | 0.05 | 0.017 | 0 | 0.6 | 1.0684 | 0.9734 | 1.73 | 1.6635 |
| Haldorsen 2023 | 11.7 | 0.6 | 0.6 | 85 | 0.48 | 0.02 | -0.3188 | 5 | 0.6 | 0.494 | 0.9716 | 0.87 | 1.8125 |
| Haldorsen 2023 | 11.7 | 0.6 | 0.6 | 90 | 0.23 | 0.01 | -0.6383 | 10 | 0.6 | 0.2285 | 1.0068 | 0.35 | 1.5217 |
| Quispe-Lang 2025 | 5.3 | 0.37 | 0.171 | 80 | 19.3 | 0.98 | 1.2856 | 0 | 0.171 | 19.377 | 0.996 | 14.6 | 0.7565 |
| Quispe-Lang 2025 | 5.3 | 0.37 | 0.171 | 85 | 9.36 | 0.76 | 0.9713 | 5 | 0.171 | 8.9601 | 1.0446 | 7.05 | 0.7532 |
| Quispe-Lang 2025 | 5.3 | 0.37 | 0.171 | 90 | 4.15 | 0.22 | 0.618 | 10 | 0.171 | 4.1433 | 1.0016 | 3.51 | 0.8458 |
| Quispe-Lang 2025 | 6.1 | 0.44 | 0.2265 | 80 | 13 | 1.07 | 1.1139 | 0 | 0.2265 | 13.3208 | 0.9759 | 10.9 | 0.8385 |
| Quispe-Lang 2025 | 6.1 | 0.44 | 0.2265 | 85 | 6.05 | 0.54 | 0.7818 | 5 | 0.2265 | 6.1597 | 0.9822 | 4.89 | 0.8083 |
| Quispe-Lang 2025 | 6.1 | 0.44 | 0.2265 | 90 | 2.76 | 0.23 | 0.4409 | 10 | 0.2265 | 2.8483 | 0.969 | 2.42 | 0.8768 |
| Quispe-Lang 2025 | 7.2 | 0.52 | 0.3108 | 80 | 7.14 | 0.52 | 0.8537 | 0 | 0.3108 | 7.5369 | 0.9473 | 7.74 | 1.084 |
| Quispe-Lang 2025 | 7.2 | 0.52 | 0.3108 | 85 | 3.72 | 0.33 | 0.5705 | 5 | 0.3108 | 3.4851 | 1.0674 | 3.73 | 1.0027 |
| Quispe-Lang 2025 | 7.2 | 0.52 | 0.3108 | 90 | 1.46 | 0.08 | 0.1644 | 10 | 0.3108 | 1.6116 | 0.9059 | 1.63 | 1.1164 |
| Fitted constants (used by every kill calculation in this workbook) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Constant | Value | Std error |   |   |   |   |   |   |   |   |   |   |   |
| a, at 80 °C and aw 0 | 1.7888 | 0.0123 | Two laboratories, two seed types, two millings, and one line fits all 21 points (R² shown left). That is why I rely on them together. |   |   |   |   |   |   |   |   |   |   |
| b, per °C | -0.067 | 0.0008 | Caution on the prediction factor: it is within-sample scatter only. Sheet 6 tests a round 10 % longer D as well as an earlier first exit. |   |   |   |   |   |   |   |   |   |   |
| c, per unit aw25 | -2.9335 | 0.029 |   |   |   |   |   |   |   |   |   |   |   |
| R² | 0.9988 |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual SD, log10 D | 0.0187 |   |   |   |   |   |   |   |   |   |   |   |   |
| z, °C (temperature rise that cuts D tenfold) | 14.9267 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fall in aw that doubles D | 0.1026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Approx. 95 % prediction factor on D | 1.0945 |   |   |   |   |   |   |   |   |   |   |   |   |
| Check 1. The apparent contradiction between the two papers disappears once aw is on one scale (80 °C, Salmonella) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quispe-Lang flour | aw printed (80 °C) | aw at 25 °C | Measured D80, min | Haldorsen eq. 1 using printed aw | Haldorsen eq. 1 using aw25 |   |   |   |   |   |   |   |   |
| Dry | 0.37 | 0.171 | 19.3 | 5.1641 | 20.4492 | Haldorsen eq. 1: D80 ref 2.97 min, zaw 0.333 (p.212). This extends it below its stated 0.35 floor, as a cross-check only. |   |   |   |   |   |   |   |
| Medium | 0.44 | 0.2265 | 13 | 3.1826 | 13.9337 |   |   |   |   |   |   |   |   |
| Upper | 0.52 | 0.3108 | 7.14 | 1.8304 | 7.778 |   |   |   |   |   |   |   |   |
| Check 2. Tran-Whitlock 2026: the flour was wetted with broth and never re-dried or re-measured |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flour per batch, g | 20 |   | Methods, p.19 |   |   |   |   |   |   |   |   |   |   |
| Moisture before inoculation, % wet basis | 5.4 |   | Methods, p.19 |   |   |   |   |   |   |   |   |   |   |
| Broth culture added, mL (taken as 1.0 g water) | 1 |   | Methods, p.19; broth is about 97 % water |   |   |   |   |   |   |   |   |   |   |
| Dry solids, g | 18.92 |   |   |   |   |   |   |   |   |   |   |   |   |
| Water after inoculation, g | 2.08 |   |   |   |   |   |   |   |   |   |   |   |   |
| Moisture before, g/100 g dry solids | 5.7082 |   |   |   |   |   |   |   |   |   |   |   |   |
| aw at 25 °C before | 0.1983 |   | Agrees with the 0.20 they report |   |   |   |   |   |   |   |   |   |   |
| Moisture after, g/100 g dry solids | 10.9937 |   |   |   |   |   |   |   |   |   |   |   |   |
| aw at 25 °C of the flour actually heated (once evened out) | 0.566 |   | Not 0.20 |   |   |   |   |   |   |   |   |   |   |
| T, °C | Their D, min | Model D at the wetted aw | Model D at aw 0.20 |   |   |   |   |   |   |   |   |   |   |
| 70 | 6.04 | 6.2851 | 74.4862 | Their numbers fit damp flour, not dry flour. They also run a little lower than the model, as expected from a weak strain (LT2) and an agar (XLD) that misses heat-injured cells. 70 °C is outside the model range. |   |   |   |   |   |   |   |   |   |
| 75 | 2.53 | 2.9063 | 34.4433 |   |   |   |   |   |   |   |   |   |   |
| 80 | 1.29 | 1.3439 | 15.927 |   |   |   |   |   |   |   |   |   |   |
| 85 | 0.51 | 0.6214 | 7.3648 |   |   |   |   |   |   |   |   |   |   |
| Check 3. E. faecium against Salmonella, mean ratio by flour (below 1 = the stand-in dies first, so it overstates the kill) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flour | aw at 25 °C | Mean ratio | Lowest ratio |   |   |   |   |   |   |   |   |   |   |
| Quispe-Lang Dry | 0.171 | 0.7852 | 0.7532 |   |   |   |   |   |   |   |   |   |   |
| Quispe-Lang Medium | 0.2265 | 0.8412 | 0.8083 |   |   |   |   |   |   |   |   |   |   |
| Quispe-Lang Upper | 0.3108 | 1.0677 | 1.0027 |   |   |   |   |   |   |   |   |   |   |
| Haldorsen driest | 0.35 | 1.0215 | 0.9474 |   |   |   |   |   |   |   |   |   |   |

… (13 more rows in the original file)

**Sheet: 4 Hold time**

| How long flour stays in the Line 2 hold screw |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Salt-pulse data of 11 and 12 Oct 2023 (Line 2 records, "Hold tracer"), 3.0 rpm and 1,100 kg/h. The kill is judged on the first flour out, not the average, because a customer eats one pouch. Times are scaled by screw speed (3.0 / rpm); no tracer has been run at 3.4 rpm. |   |   |   |   |   |   |   |   |   |
| Sodium background readings | 84 | 91 | 79 | 88 | 83 |   |   |   |   |
| Background mean, mg/kg | 85 |   |   |   |   |   |   |   |   |
| Detection line (mean + 3 SD) | 98.9104 |   |   |   |   |   |   |   |   |
| First salt seen, min (each pulse in C:E) | 9 | 9 | 9 | 9 |   |   |   |   |   |
| Last reading with no salt, min | 8 |   | The true first exit lies between this reading and the next; sheet 6 tests it as the pessimistic case. |   |   |   |   |   |   |
| Average time in hold, min | 21.9311 |   | Norquay used this average (22 min) as "the hold time". |   |   |   |   |   |   |
| Share of flour out by first-salt reading | 0.0034 |   |   |   |   |   |   |   |   |
| Tracer screw speed, rpm | 3 |   |   |   |   |   |   |   |   |
| Current screw speed, rpm (since 4 Mar 2024) | 3.4 |   |   |   |   |   |   |   |   |
| First flour out at current speed, min | 7.9412 |   | Norquay sampled at 18, 22 and 26 min after first appearance at the hold INLET, so never tested flour leaving between 9 and 18 min. |   |   |   |   |   |   |
| Last no-salt time at current speed, min | 7.0588 |   |   |   |   |   |   |   |   |
| Average at current speed, min | 19.3509 |   |   |   |   |   |   |   |   |
| Salt recovered, kg of 2.0 kg added | 1.9924 |   | Close to 2.0 kg, so the tracer data are sound. |   |   |   |   |   |   |
| Share of flour already out before Norquay's first sample (18 min) | 0.3527 |   |   |   |   |   |   |   |   |
| Norquay lethality as printed: 22 min ÷ D of 1.5 min, log | 14.6667 |   | Their D matches Haldorsen at aw 0.35 and 89 °C. The time is what was wrong. |   |   |   |   |   |   |
| Same D with the first flour out at 2023 speed, log | 6 |   |   |   |   |   |   |   |   |
| Minutes | Pulse 1 | Pulse 2 | Pulse 3 | Mean above background | Share of flour (E) | Cumulative | First salt, pulse 1 | Pulse 2 | Pulse 3 |
| 0 | 90 | 86 | 82 | 0 | 0 | 0 |   |   |   |
| 1 | 91 | 87 | 77 | 0 | 0 | 0 |   |   |   |
| 2 | 83 | 89 | 83 | 0 | 0 | 0 |   |   |   |
| 3 | 89 | 81 | 86 | 0 | 0 | 0 |   |   |   |
| 4 | 87 | 77 | 87 | 0 | 0 | 0 |   |   |   |
| 5 | 77 | 86 | 90 | 0 | 0 | 0 |   |   |   |
| 6 | 83 | 87 | 84 | 0 | 0 | 0 |   |   |   |
| 7 | 88 | 88 | 90 | 0 | 0 | 0 |   |   |   |
| 8 | 87 | 83 | 82 | 0 | 0 | 0 |   |   |   |
| 9 | 324 | 195 | 175 | 146.333 | 0.0034 | 0.0034 | 9 | 9 | 9 |
| 10 | 823 | 687 | 632 | 629 | 0.0147 | 0.0181 | 10 | 10 | 10 |
| 11 | 1336 | 1204 | 1178 | 1154.33 | 0.027 | 0.0451 | 11 | 11 | 11 |
| 12 | 1776 | 1663 | 1694 | 1626 | 0.038 | 0.0832 | 12 | 12 | 12 |
| 13 | 2176 | 1991 | 2038 | 1983.33 | 0.0464 | 0.1296 | 13 | 13 | 13 |
| 14 | 2327 | 2397 | 2411 | 2293.33 | 0.0536 | 0.1832 | 14 | 14 | 14 |
| 15 | 2276 | 2495 | 2477 | 2331 | 0.0545 | 0.2377 | 15 | 15 | 15 |
| 16 | 2511 | 2656 | 2516 | 2476 | 0.0579 | 0.2956 | 16 | 16 | 16 |
| 17 | 2571 | 2513 | 2494 | 2441 | 0.0571 | 0.3527 | 17 | 17 | 17 |
| 18 | 2299 | 2450 | 2372 | 2288.67 | 0.0535 | 0.4063 | 18 | 18 | 18 |
| 19 | 2303 | 2505 | 2460 | 2337.67 | 0.0547 | 0.4609 | 19 | 19 | 19 |
| 20 | 2322 | 2332 | 2347 | 2248.67 | 0.0526 | 0.5135 | 20 | 20 | 20 |
| 21 | 2176 | 2084 | 2178 | 2061 | 0.0482 | 0.5617 | 21 | 21 | 21 |
| 22 | 2096 | 1986 | 2018 | 1948.33 | 0.0456 | 0.6073 | 22 | 22 | 22 |
| 23 | 1737 | 1712 | 1931 | 1708.33 | 0.04 | 0.6473 | 23 | 23 | 23 |
| 24 | 1624 | 1812 | 1862 | 1681 | 0.0393 | 0.6866 | 24 | 24 | 24 |
| 25 | 1585 | 1537 | 1686 | 1517.67 | 0.0355 | 0.7221 | 25 | 25 | 25 |
| 26 | 1474 | 1419 | 1518 | 1385.33 | 0.0324 | 0.7545 | 26 | 26 | 26 |
| 27 | 1243 | 1323 | 1324 | 1211.67 | 0.0283 | 0.7828 | 27 | 27 | 27 |
| 28 | 1210 | 1177 | 1259 | 1130.33 | 0.0264 | 0.8093 | 28 | 28 | 28 |
| 29 | 1040 | 1098 | 1030 | 971 | 0.0227 | 0.832 | 29 | 29 | 29 |
| 30 | 962 | 1004 | 1034 | 915 | 0.0214 | 0.8534 | 30 | 30 | 30 |
| 31 | 874 | 886 | 892 | 799 | 0.0187 | 0.8721 | 31 | 31 | 31 |
| 32 | 777 | 782 | 786 | 696.667 | 0.0163 | 0.8884 | 32 | 32 | 32 |
| 33 | 688 | 725 | 720 | 626 | 0.0146 | 0.903 | 33 | 33 | 33 |
| 34 | 609 | 655 | 635 | 548 | 0.0128 | 0.9158 | 34 | 34 | 34 |
| 35 | 537 | 584 | 556 | 474 | 0.0111 | 0.9269 | 35 | 35 | 35 |
| 36 | 476 | 500 | 501 | 407.333 | 0.0095 | 0.9364 | 36 | 36 | 36 |
| 37 | 445 | 476 | 455 | 373.667 | 0.0087 | 0.9452 | 37 | 37 | 37 |
| 38 | 400 | 415 | 434 | 331.333 | 0.0077 | 0.9529 | 38 | 38 | 38 |
| 39 | 353 | 366 | 361 | 275 | 0.0064 | 0.9594 | 39 | 39 | 39 |
| 40 | 299 | 327 | 341 | 237.333 | 0.0056 | 0.9649 | 40 | 40 | 40 |

… (30 more rows in the original file)

**Sheet: 5 Colour model**

| Does the hold explain the colour change? (Vasquez-Thorne 2024) |   |   |
|---|---|---|
| ΔE\* = kE × average time at temperature. kE at 90 °C is read from the paper at aw 0.20 and 0.45, interpolated on aw, and moved to other temperatures with z = 24 °C. Checked against every chickpea lot on sheet 7. |   |   |
| kE at 90 °C, aw 0.20, ΔE\*/min | 0.098 | Table 1, p.402 |
| kE at 90 °C, aw 0.45, ΔE\*/min | 0.112 | Table 1, p.402 |
| z for colour, °C | 24 | Table 1 footnote |
| Average of recorded / predicted ΔE\*, chickpea lots | 0.9928 | Near 1: the paper predicts Line 2 well |
| Lowest ratio | 0.9328 |   |
| Highest ratio | 1.0372 |   |
| Fall from hold inlet to outlet average, usual chickpea lots, °C | 1.8 | Average of sheet 7; Line notes say 1 to 2 |
| Outlet average minus outlet minimum, usual chickpea lots, °C | 0.9 | Average of sheet 7; Line notes say about 1 |
| So average hold temperature sits above outlet minimum by, °C | 1.8 | Used for colour on sheet 6 |
| kP at 90 °C, aw 0.45, 1/min | 0.0088 | Table 1, soluble protein |
| z for soluble protein, °C | 30.1 | Table 1 footnote |
| Soluble protein kept at the recommended setting (average 91.8 °C), % | 82.2483 | RM-117 needs 75 or more. Uses the aw 0.45 rate, the harsher one |

**Sheet: 6 Scenarios**

| Kill and colour for each way of running Line 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue cells can be changed. Kill = first flour out ÷ D, at the coldest temperature in the hold and the driest flour in the hold (the outlet). No credit is taken for the heat-up screw (no probe along it) or the cooler. Pass needs kill ≥ 5.0 and, for RM-117, ΔE\* ≤ 2.8 and aw ≤ 0.22 after any drying. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Coldest T, °C | aw25 of flour in hold | Screw, rpm | D, min | First flour out, min | KILL, log | If first out at 8 min | If D is 10 % longer | Both | Whole-stream average | Using average hold (wrong) | Average hold T, °C | ΔE\* predicted | What this row shows |
| Dry flour made as in the September trial |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sept trial, coldest recorded temperature | 89.4 | 0.18 | 3.4 | 4.2762 | 7.9412 | 1.8571 | 1.6507 | 1.6882 | 1.5007 | 3.1372 | 4.5253 | 91.2 | 2.0884 | What lot T2-26259-1 got |
| Sept trial method at the 89.0 °C divert limit | 89 | 0.18 | 3.4 | 4.5484 | 7.9412 | 1.7459 | 1.5519 | 1.5872 | 1.4109 | 2.9842 | 4.2545 | 90.8 | 2.0097 | What the line is allowed to do |
| Sept trial, crediting the average hold temperature | 91.4 | 0.18 | 3.4 | 3.141 | 7.9412 | 2.5282 | 2.2473 | 2.2984 | 2.043 | 4.0231 | 6.1607 | 91.4 | 2.1288 | Generous case. Still fails |
| Flour you buy now |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot H2-26300-1 (27 Oct), coldest recorded temperature | 89.3 | 0.24 | 3.4 | 2.8957 | 7.9412 | 2.7424 | 2.4377 | 2.4931 | 2.2161 | 4.2948 | 6.6828 | 91.1 | 2.1402 | Shipped to Sweetgrass |
| Lot H2-26300-1, crediting the average hold temperature | 91.4 | 0.24 | 3.4 | 2.0944 | 7.9412 | 3.7916 | 3.3703 | 3.4469 | 3.0639 | 5.5717 | 9.2394 | 91.4 | 2.2027 | Generous case. Still fails |
| Usual lots, driest (7.2 % at hold outlet), at 89.0 °C limit | 89 | 0.354 | 3.4 | 1.4044 | 7.9412 | 5.6546 | 5.0263 | 5.1406 | 4.5694 | 7.697 | 13.7791 | 90.8 | 2.2119 | Just passes; no room for error |
| Usual lots, dampest (7.6 %), at 89.0 °C limit | 89 | 0.3891 | 3.4 | 1.1075 | 7.9412 | 7.1701 | 6.3734 | 6.5183 | 5.794 | 9.3471 | 17.472 | 90.8 | 2.2527 |   |
| Driest usual flour, fastest speed the notes allow | 89 | 0.354 | 3.6 | 1.4044 | 7.5 | 5.3405 | 4.7471 | 4.855 | 4.3155 | 7.3476 | 13.0136 | 90.8 | 2.089 | No speed limit on the HACCP sheet |
| 2023 settings (3.0 rpm), driest usual flour, 89.0 °C | 89 | 0.354 | 3 | 1.4044 | 9 | 6.4086 | 5.6965 | 5.826 | 5.1787 | 8.5245 | 15.6163 | 90.8 | 2.5068 | Why 2023 was probably fine for usual flour |
| INTERIM for RM-104: 3.0 rpm, 90.0 °C, 7.2 % floor | 90 | 0.354 | 3 | 1.2036 | 9 | 7.4775 | 6.6467 | 6.7977 | 6.0424 | 9.676 | 18.221 | 91.8 | 2.7592 | Uses the speed the tracer was run at; RM-104 colour limit is 3.5 |
| Fixes that keep drying first (do not work) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pre-dried to 0.18, slowest screw, same temperature | 89 | 0.18 | 2 | 4.5484 | 13.5 | 2.9681 | 2.6383 | 2.6983 | 2.3985 | 4.5764 | 7.2326 | 90.8 | 3.4166 | Fails kill and colour |
| Pre-dried to 0.18, 3.4 rpm, hot enough for 5 log | 95.8206 | 0.18 | 3.4 | 1.5882 | 7.9412 | 5 | 4.4444 | 4.5455 | 4.0404 | 6.9654 | 12.1839 | 97.6206 | 3.8666 | Temperature solved for 5 log; too dark |
| Pre-dried to 0.18, 3.6 rpm, hot enough for 5 log | 96.1911 | 0.18 | 3.6 | 1.5 | 7.5 | 5 | 4.4444 | 4.5455 | 4.0404 | 6.9654 | 12.1839 | 97.9911 | 3.784 | Best speed for colour; still too dark |
| Pre-dried only to 0.22, 3.6 rpm, hot enough for 5 log | 94.4396 | 0.22 | 3.6 | 1.5 | 7.5 | 5 | 4.4444 | 4.5455 | 4.0404 | 6.9654 | 12.1839 | 96.2396 | 3.2726 | Best case of all; still too dark. Above the tested 90 °C |
| Recommended: heat at normal moisture, then dry in the cooler |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Driest allowed (7.2 % at hold outlet), 90.0 °C, 3.4 rpm | 90 | 0.354 | 3.4 | 1.2036 | 7.9412 | 6.5978 | 5.8647 | 5.998 | 5.3315 | 8.73 | 16.0774 | 91.8 | 2.4346 | Passes on every column |
| Dampest allowed (7.6 %), 90.0 °C, 3.4 rpm | 90 | 0.3891 | 3.4 | 0.9492 | 7.9412 | 8.366 | 7.4365 | 7.6055 | 6.7604 | 10.618 | 20.3863 | 91.8 | 2.4795 | Passes |
| Moisture meter reads 0.3 point high (true 6.9 %) | 90 | 0.3272 | 3.4 | 1.4422 | 7.9412 | 5.5063 | 4.8945 | 5.0058 | 4.4496 | 7.5325 | 13.4178 | 91.8 | 2.4003 | Passes; fails only if both pessimistic cases apply too |
| Same, screw at 3.6 rpm | 90 | 0.354 | 3.6 | 1.2036 | 7.5 | 6.2312 | 5.5389 | 5.6648 | 5.0353 | 8.3312 | 15.1842 | 91.8 | 2.2993 | Spare lever if colour runs high |
| Same, screw at 3.0 rpm | 90 | 0.3891 | 3 | 0.9492 | 9 | 9.4815 | 8.428 | 8.6196 | 7.6618 | 11.7857 | 23.1044 | 91.8 | 2.8101 | More kill, but darker than 2.8 |
| Red = below 5 log, or above the RM-117 colour limit of 2.8. RM-104 allows 3.5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column L shows why the average hold misleads: it makes the 27 October lot look like a pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Colour for the hotter pre-dried cases uses the paper's range (80–110 °C). The kill part extends beyond 90 °C, the hottest tested; the constants would need checking before anyone relied on them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7 Lots**

| Every Line 2 lot, 1 Jul to 31 Oct 2026, with the kill calculated for chickpea |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A–N are copied from the Line 2 run summary. The kill model is for chickpea flour only, so yellow pea and red lentil are listed but not calculated. Kill uses the hold outlet moisture (driest point), the outlet minimum temperature and the first flour out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Run date | Product | Ship-to | Feed kg/h | Hold rpm | Inlet avg °C | Outlet avg °C | Outlet min °C | Feed moist. % wb | Inlet moist. % wb | Outlet moist. % wb | Finished aw 25 °C | ΔE\* recorded | Outlet moist., g/100 g dry | aw25 calc. |
| H2-26184-1 | 2026-07-03 | Yellow pea flour HT | SGD | 1345 | 3.4 | 92.6 | 90.3 | 89.5 | 8.9 | 7.9 | 7.5 | 0.38 | 2.3 | 8.1081 | 0.3804 |
| H2-26188-1 | 2026-07-07 | Red lentil flour HT | SGD | 1340 | 3.4 | 92.2 | 90.4 | 89.3 | 9.9 | 8.9 | 8.5 | 0.46 | 2.8 | 9.2896 | 0.4641 |
| H2-26191-1 | 2026-07-10 | Chickpea flour HT | NWB | 1360 | 3.4 | 91.7 | 90.4 | 89.3 | 8.7 | 7.8 | 7.5 | 0.38 | 2.2 | 8.1081 | 0.3804 |
| H2-26194-1 | 2026-07-13 | Chickpea flour HT | PCF | 1340 | 3.4 | 93 | 90.3 | 89.5 | 8.5 | 7.6 | 7.2 | 0.35 | 2.3 | 7.7586 | 0.354 |
| H2-26195-1 | 2026-07-14 | Chickpea flour HT | SGD | 1345 | 3.4 | 92.1 | 90.4 | 89.6 | 8.7 | 7.9 | 7.6 | 0.39 | 2.3 | 8.2251 | 0.3891 |
| H2-26198-1 | 2026-07-17 | Red lentil flour HT | HVM | 1340 | 3.4 | 92 | 90.8 | 89.2 | 9.5 | 8.7 | 8.3 | 0.45 | 2.8 | 9.0513 | 0.448 |
| H2-26199-1 | 2026-07-18 | Red lentil flour HT | SGD | 1355 | 3.4 | 92.7 | 90.5 | 89.8 | 8.8 | 7.9 | 7.4 | 0.37 | 2.8 | 7.9914 | 0.3717 |
| H2-26210-1 | 2026-07-29 | Yellow pea flour HT | SGD | 1345 | 3.4 | 93.1 | 90.6 | 89.8 | 9.9 | 8.9 | 8.5 | 0.46 | 2.3 | 9.2896 | 0.4641 |
| H2-26211-1 | 2026-07-30 | Chickpea flour HT | NWB | 1350 | 3.4 | 92.8 | 90.5 | 89.4 | 8.6 | 7.7 | 7.3 | 0.36 | 2.4 | 7.8749 | 0.3628 |
| H2-26212-1 | 2026-07-31 | Chickpea flour HT | PCF | 1345 | 3.4 | 91.3 | 90.3 | 89 | 8.7 | 7.8 | 7.5 | 0.38 | 2.3 | 8.1081 | 0.3804 |
| H2-26213-1 | 2026-08-01 | Chickpea flour HT | SGD | 1345 | 3.4 | 91.5 | 90.6 | 89.6 | 8.5 | 7.7 | 7.4 | 0.37 | 2.3 | 7.9914 | 0.3717 |
| H2-26219-1 | 2026-08-07 | Chickpea flour HT | HVM | 1350 | 3.4 | 91.6 | 90 | 89.6 | 8.5 | 7.7 | 7.3 | 0.36 | 2.3 | 7.8749 | 0.3628 |
| H2-26220-1 | 2026-08-08 | Chickpea flour HT | SGD | 1340 | 3.4 | 92.4 | 90.7 | 89.6 | 8.6 | 7.7 | 7.2 | 0.35 | 2.4 | 7.7586 | 0.354 |
| H2-26231-1 | 2026-08-19 | Yellow pea flour HT | SGD | 1355 | 3.4 | 92.1 | 90.5 | 89.2 | 9.4 | 8.5 | 8.1 | 0.43 | 2.2 | 8.8139 | 0.4316 |
| H2-26233-1 | 2026-08-21 | Red lentil flour HT | NWB | 1345 | 3.4 | 92.1 | 90.5 | 89.6 | 9.6 | 8.7 | 8.3 | 0.45 | 2.8 | 9.0513 | 0.448 |
| H2-26236-1 | 2026-08-24 | Red lentil flour HT | PCF | 1355 | 3.4 | 91.5 | 90.4 | 89.5 | 8.9 | 7.9 | 7.5 | 0.38 | 2.5 | 8.1081 | 0.3804 |
| H2-26243-1 | 2026-08-31 | Yellow pea flour HT | SGD | 1345 | 3.4 | 92.2 | 90.4 | 89.3 | 9.3 | 8.4 | 8 | 0.42 | 2.2 | 8.6957 | 0.4233 |
| H2-26244-1 | 2026-09-01 | Chickpea flour HT | HVM | 1340 | 3.4 | 93 | 90.1 | 89.6 | 8.7 | 7.8 | 7.5 | 0.38 | 2.5 | 8.1081 | 0.3804 |
| H2-26246-1 | 2026-09-03 | Red lentil flour HT | SGD | 1360 | 3.4 | 91.4 | 90.6 | 89.4 | 9.5 | 8.7 | 8.3 | 0.45 | 2.7 | 9.0513 | 0.448 |
| H2-26247-1 | 2026-09-04 | Yellow pea flour HT | SGD | 1360 | 3.4 | 92.1 | 90.1 | 89.6 | 9 | 8.1 | 7.7 | 0.4 | 2 | 8.3424 | 0.3978 |
| H2-26250-1 | 2026-09-07 | Chickpea flour HT | NWB | 1355 | 3.4 | 91.7 | 89.9 | 89.2 | 8.6 | 7.8 | 7.4 | 0.37 | 2.3 | 7.9914 | 0.3717 |
| H2-26251-1 | 2026-09-08 | Red lentil flour HT | PCF | 1350 | 3.4 | 91.9 | 90.3 | 89.4 | 9.7 | 8.8 | 8.5 | 0.46 | 2.8 | 9.2896 | 0.4641 |
| H2-26253-1 | 2026-09-10 | Chickpea flour HT | SGD | 1345 | 3.4 | 92.5 | 90.4 | 89.5 | 8.7 | 7.8 | 7.5 | 0.38 | 2.4 | 8.1081 | 0.3804 |
| H2-26254-1 | 2026-09-11 | Chickpea flour HT | HVM | 1360 | 3.4 | 91.9 | 90.5 | 90 | 8.7 | 7.8 | 7.5 | 0.38 | 2.3 | 8.1081 | 0.3804 |
| T2-26259-1 | 2026-09-16 | Chickpea flour HT (low aw) | trial | 1345 | 3.4 | 92 | 90.8 | 89.4 | 6 | 5.3 | 5.2 | 0.18 | 2.1 | 5.4852 | 0.1831 |
| H2-26260-1 | 2026-09-17 | Chickpea flour HT | SGD | 1345 | 3.4 | 92 | 90.4 | 89.3 | 8.5 | 7.7 | 7.3 | 0.36 | 2.4 | 7.8749 | 0.3628 |
| H2-26261-1 | 2026-09-18 | Red lentil flour HT | NWB | 1355 | 3.4 | 92.1 | 90.3 | 89.4 | 9.3 | 8.4 | 7.9 | 0.41 | 2.8 | 8.5776 | 0.4149 |
| H2-26264-1 | 2026-09-21 | Yellow pea flour HT | PCF | 1340 | 3.4 | 91.4 | 90.1 | 89.4 | 9.2 | 8.1 | 7.6 | 0.39 | 2 | 8.2251 | 0.3891 |
| H2-26271-1 | 2026-09-28 | Chickpea flour HT | SGD | 1350 | 3.4 | 92.2 | 90.3 | 89.4 | 8.7 | 7.8 | 7.5 | 0.38 | 2.2 | 8.1081 | 0.3804 |
| H2-26272-1 | 2026-09-29 | Yellow pea flour HT | HVM | 1345 | 3.4 | 92.4 | 90.6 | 89.8 | 9.5 | 8.6 | 8.1 | 0.43 | 2.3 | 8.8139 | 0.4316 |
| H2-26273-1 | 2026-09-30 | Yellow pea flour HT | SGD | 1350 | 3.4 | 92.1 | 90.7 | 89.3 | 9 | 8.1 | 7.6 | 0.39 | 2.1 | 8.2251 | 0.3891 |
| H2-26276-1 | 2026-10-03 | Chickpea flour HT | SGD | 1345 | 3.4 | 92.5 | 90.4 | 89.4 | 8.7 | 7.8 | 7.5 | 0.38 | 2.4 | 8.1081 | 0.3804 |
| H2-26278-1 | 2026-10-05 | Chickpea flour HT | NWB | 1355 | 3.4 | 92 | 90.4 | 89.5 | 8.5 | 7.7 | 7.3 | 0.36 | 2.3 | 7.8749 | 0.3628 |
| H2-26280-1 | 2026-10-07 | Yellow pea flour HT | PCF | 1350 | 3.4 | 92.7 | 90.6 | 89.6 | 9.5 | 8.6 | 8.1 | 0.43 | 2.2 | 8.8139 | 0.4316 |
| H2-26282-1 | 2026-10-09 | Chickpea flour HT | SGD | 1350 | 3.4 | 92.8 | 90.5 | 89.5 | 8.8 | 7.9 | 7.6 | 0.39 | 2.4 | 8.2251 | 0.3891 |
| H2-26285-1 | 2026-10-12 | Yellow pea flour HT | HVM | 1355 | 3.4 | 91.8 | 90.7 | 89.4 | 9.6 | 8.8 | 8.4 | 0.46 | 2.2 | 9.1703 | 0.4561 |
| H2-26287-1 | 2026-10-14 | Yellow pea flour HT | SGD | 1350 | 3.4 | 92.3 | 90.1 | 89.5 | 10.3 | 9.4 | 9.1 | 0.51 | 2.2 | 10.011 | 0.51 |
| H2-26292-1 | 2026-10-19 | Chickpea flour HT | SGD | 1360 | 3.4 | 92.6 | 90.4 | 89.5 | 8.4 | 7.6 | 7.2 | 0.35 | 2.3 | 7.7586 | 0.354 |
| H2-26295-1 | 2026-10-22 | Chickpea flour HT | NWB | 1350 | 3.4 | 91.3 | 90.4 | 89.3 | 8.5 | 7.7 | 7.3 | 0.36 | 2.3 | 7.8749 | 0.3628 |
| H2-26297-1 | 2026-10-24 | Yellow pea flour HT | PCF | 1340 | 3.4 | 92 | 90.7 | 89.1 | 9.4 | 8.4 | 8 | 0.42 | 2.3 | 8.6957 | 0.4233 |
| H2-26299-1 | 2026-10-26 | Red lentil flour HT | SGD | 1350 | 3.4 | 91.9 | 90.8 | 89.5 | 9.4 | 8.6 | 8.2 | 0.44 | 2.8 | 8.9325 | 0.4399 |
| H2-26300-1 | 2026-10-27 | Chickpea flour HT | SGD | 1355 | 3.4 | 92.6 | 90.2 | 89.3 | 7.1 | 6.2 | 5.9 | 0.24 | 2.3 | 6.2699 | 0.2391 |
| H2-26302-1 | 2026-10-29 | Chickpea flour HT | NWB | 1360 | 3.4 | 92.4 | 90.3 | 89.2 | 7.3 | 6.4 | 6.1 | 0.26 | 2.2 | 6.4963 | 0.2562 |
| H2-26304-1 | 2026-10-31 | Chickpea flour HT | SGD | 1350 | 3.4 | 91.6 | 90.1 | 89.6 | 8.7 | 7.8 | 7.3 | 0.36 | 2.2 | 7.8749 | 0.3628 |
| Summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chickpea lots shipped to Sweetgrass (SGD) |   |   |   |   |   | 11 |   |   |   |   |   |   |   |   |   |
| of which below 5 log |   |   |   |   |   | 1 |   |   |   |   |   |   |   |   |   |
| lowest kill among usual chickpea lots, all accounts (aw25 ≥ 0.35) |   |   |   |   |   | 6.108 |   |   |   |   |   |   |   |   |   |
| All chickpea lots below 5 log, including the trial |   |   |   |   |   | 3 |   |   |   |   |   |   |   |   |   |
| Pea and lentil lots shipped to Sweetgrass |   |   |   |   |   | 11 |   |   |   |   |   |   |   |   |   |
| Highest kill, usual chickpea lots |   |   |   |   |   | 7.8882 |   |   |   |   |   |   |   |   |   |
| Average inlet-to-outlet fall, usual chickpea lots, °C |   |   |   |   |   | 1.775 |   |   |   |   |   |   |   |   |   |
| Average outlet avg minus min, usual chickpea lots, °C |   |   |   |   |   | 0.88 |   |   |   |   |   |   |   |   |   |
| Codes SGD = Sweetgrass; NWB, PCF, HVM = other accounts. The two low lots were simply fed drier flour (7.1 and 7.3 % against the usual 8.4 to 8.8). Nothing on the line stops that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 8 Moisture window**

| Recommended process: how wet the flour must be in the hold, and how much the cooler must dry it |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Two limits squeeze the hold-outlet moisture. Too dry and Salmonella survives. Too wet and the cooler cannot reach aw 0.22. The cooler figure is the supplier's "up to", not a Line 2 measurement. |   |   |   |   |   |   |   |   |
| Hold outlet divert, °C | 90 |   |   |   |   |   |   |   |
| Screw, rpm (maximum) | 3.4 |   |   |   |   |   |   |   |
| RM-117 maximum aw, 25 °C | 0.22 |   |   |   |   |   |   |   |
| Moisture at that aw, % wb | 5.671 |   |   |   |   |   |   |   |
| Cooler: most it removes, points | 2 |   | Line notes, "Cooler": up to 2.0 points, warm flour, up to 1,100 kg/h. Installed Aug 2026, never used in production. |   |   |   |   |   |
| Highest hold outlet moisture, % wb | 7.671 |   |   |   |   |   |   |   |
| Hold outlet moisture, % wb | aw25 in hold | D at divert T, min | KILL, log | Both pessimistic (8 min, D +10 %) | Drying needed to reach limit, points | aw if cooler removes full 2.0 | Meets both? | Note |
| 6.6 | 0.3004 | 1.729 | 4.5929 | 3.7115 | 0.929 | 0.1419 | no |   |
| 6.7 | 0.3093 | 1.6277 | 4.8789 | 3.9426 | 1.029 | 0.1483 | no |   |
| 6.8 | 0.3183 | 1.5321 | 5.1831 | 4.1884 | 1.129 | 0.1549 | no |   |
| 6.9 | 0.3272 | 1.4422 | 5.5063 | 4.4496 | 1.229 | 0.1616 | no |   |
| 7 | 0.3362 | 1.3576 | 5.8493 | 4.7267 | 1.329 | 0.1686 | no |   |
| 7.1 | 0.3451 | 1.2782 | 6.2129 | 5.0205 | 1.429 | 0.1758 | yes |   |
| 7.2 | 0.354 | 1.2036 | 6.5978 | 5.3315 | 1.529 | 0.1831 | yes | Floor: driest flour Haldorsen tested (aw25 0.35) |
| 7.3 | 0.3628 | 1.1337 | 7.0048 | 5.6604 | 1.629 | 0.1907 | yes |   |
| 7.4 | 0.3717 | 1.0681 | 7.4347 | 6.0078 | 1.729 | 0.1983 | yes |   |
| 7.5 | 0.3804 | 1.0067 | 7.8882 | 6.3743 | 1.829 | 0.2062 | yes |   |
| 7.6 | 0.3891 | 0.9492 | 8.366 | 6.7604 | 1.929 | 0.2142 | yes | Ceiling: 0.1 below the cooler's stated reach |
| 7.7 | 0.3978 | 0.8954 | 8.869 | 7.1669 | 2.029 | 0.2224 | no |   |
| 7.8 | 0.4064 | 0.845 | 9.3979 | 7.5942 | 2.129 | 0.2307 | no |   |
| 7.9 | 0.4149 | 0.7979 | 9.9532 | 8.043 | 2.229 | 0.2391 | no |   |
| 8 | 0.4233 | 0.7537 | 10.5358 | 8.5138 | 2.329 | 0.2476 | no |   |
| Usual chickpea lots in July to October left the hold at 7.2 to 7.6 % (sheet 7), so the window is where the line already runs. Feed at 8.4 to 8.8 % gave that. Feed loses about 1.2 points on the way. |   |   |   |   |   |   |   |   |
| Flour between 6.8 and 7.1 % still calculates above 5 log in column D, which is the safety margin under the 7.2 % floor, not extra room to run in. |   |   |   |   |   |   |   |   |
| Line time: 15 t a month at 1,100 kg/h is, hours per month: |   |   |   |   |   | 13.6364 | of about 60 h free per week |   |
| If the cooler falls short, slow the feed: the same month at 800 kg/h, hours: |   |   |   |   |   | 18.75 |   |   |

**Sheet: 9 Review re-check**

| Arceneaux 2026: redoing the "moisture doesn't matter" result with its own data (Table S1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The review pooled 56 D-values and found aw not significant. I reproduced that exactly, then (1) compared each study with itself instead of mixing studies, and (2) corrected the Quispe-Lang aw to 25 °C and left out Tran-Whitlock. In both cases aw is a very strong effect. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study | Matrix | aw printed | T, °C | D, min | log10 D | T – 80 | aw printed | aw corrected (25 °C) | Within-study log10 D | Within-study T | Within-study aw (printed) | 10 min at 90 °C gives, log | T – 80 | aw corrected |
| Brandvold 2016 | wheat flour, soft | 0.44 | 75 | 7.72 | 0.8876 | -5 | 0.44 | 0.44 | 0.3161 | -5 | 0 |   | -5 | 0.44 |
| Brandvold 2016 | wheat flour, soft | 0.44 | 80 | 4.17 | 0.6201 | 0 | 0.44 | 0.44 | 0.0486 | 0 | 0 |   | 0 | 0.44 |
| Brandvold 2016 | wheat flour, soft | 0.44 | 85 | 1.61 | 0.2068 | 5 | 0.44 | 0.44 | -0.3647 | 5 | 0 |   | 5 | 0.44 |
| Brandvold 2018 | wheat flour, hard red | 0.42 | 75 | 9.48 | 0.9768 | -5 | 0.42 | 0.42 | 0.4446 | -4 | -0.052 |   | -5 | 0.42 |
| Brandvold 2018 | wheat flour, hard red | 0.42 | 80 | 3.81 | 0.5809 | 0 | 0.42 | 0.42 | 0.0487 | 1 | -0.052 |   | 0 | 0.42 |
| Brandvold 2018 | wheat flour, hard red | 0.42 | 85 | 1.98 | 0.2967 | 5 | 0.42 | 0.42 | -0.2355 | 6 | -0.052 |   | 5 | 0.42 |
| Brandvold 2018 | wheat flour, hard red | 0.55 | 75 | 4.08 | 0.6107 | -5 | 0.55 | 0.55 | 0.0785 | -4 | 0.078 |   | -5 | 0.55 |
| Brandvold 2018 | wheat flour, hard red | 0.55 | 80 | 1.57 | 0.1959 | 0 | 0.55 | 0.55 | -0.3363 | 1 | 0.078 |   | 0 | 0.55 |
| Castellanos-Roy 2017 | almond meal | 0.47 | 80 | 7.08 | 0.85 | 0 | 0.47 | 0.47 | 0.3798 | -2.5 | -0.055 |   | 0 | 0.47 |
| Castellanos-Roy 2017 | almond meal | 0.47 | 85 | 2.95 | 0.4698 | 5 | 0.47 | 0.47 | -0.0004 | 2.5 | -0.055 |   | 5 | 0.47 |
| Castellanos-Roy 2017 | almond meal | 0.58 | 80 | 2.6 | 0.415 | 0 | 0.58 | 0.58 | -0.0553 | -2.5 | 0.055 |   | 0 | 0.58 |
| Castellanos-Roy 2017 | almond meal | 0.58 | 85 | 1.4 | 0.1461 | 5 | 0.58 | 0.58 | -0.3241 | 2.5 | 0.055 |   | 5 | 0.58 |
| Dufresne 2019 | oat flour | 0.41 | 80 | 4.09 | 0.6117 | 0 | 0.41 | 0.41 | 0.3361 | -5 | 0 |   | 0 | 0.41 |
| Dufresne 2019 | oat flour | 0.41 | 85 | 1.85 | 0.2672 | 5 | 0.41 | 0.41 | -0.0084 | 0 | 0 |   | 5 | 0.41 |
| Dufresne 2019 | oat flour | 0.41 | 90 | 0.887 | -0.0521 | 10 | 0.41 | 0.41 | -0.3277 | 5 | 0 | 11.274 | 10 | 0.41 |
| Emmerich 2020 | nonfat dry milk | 0.25 | 80 | 6.6 | 0.8195 | 0 | 0.25 | 0.25 | 0.3849 | -5 | 0 |   | 0 | 0.25 |
| Emmerich 2020 | nonfat dry milk | 0.25 | 85 | 2.46 | 0.3909 | 5 | 0.25 | 0.25 | -0.0437 | 0 | 0 |   | 5 | 0.25 |
| Emmerich 2020 | nonfat dry milk | 0.25 | 90 | 1.24 | 0.0934 | 10 | 0.25 | 0.25 | -0.3412 | 5 | 0 | 8.0645 | 10 | 0.25 |
| Fjelstad 2021 | lentil flour | 0.45 | 75 | 5.86 | 0.7679 | -5 | 0.45 | 0.45 | 0.3013 | -5 | 0 |   | -5 | 0.45 |
| Fjelstad 2021 | lentil flour | 0.45 | 80 | 3.06 | 0.4857 | 0 | 0.45 | 0.45 | 0.0191 | 0 | 0 |   | 0 | 0.45 |
| Fjelstad 2021 | lentil flour | 0.45 | 85 | 1.4 | 0.1461 | 5 | 0.45 | 0.45 | -0.3205 | 5 | 0 |   | 5 | 0.45 |
| Gbeho 2021 | peanut flour, defatted | 0.52 | 80 | 3.87 | 0.5877 | 0 | 0.52 | 0.52 | 0.3357 | -5 | 0 |   | 0 | 0.52 |
| Gbeho 2021 | peanut flour, defatted | 0.52 | 85 | 1.81 | 0.2577 | 5 | 0.52 | 0.52 | 0.0057 | 0 | 0 |   | 5 | 0.52 |
| Gbeho 2021 | peanut flour, defatted | 0.52 | 90 | 0.814 | -0.0894 | 10 | 0.52 | 0.52 | -0.3414 | 5 | 0 | 12.285 | 10 | 0.52 |
| Haldorsen 2023 | chickpea flour | 0.35 | 75 | 12.4 | 1.0934 | -5 | 0.35 | 0.35 | 0.8358 | -7.5 | -0.1167 |   | -5 | 0.35 |
| Haldorsen 2023 | chickpea flour | 0.35 | 80 | 6.04 | 0.781 | 0 | 0.35 | 0.35 | 0.5234 | -2.5 | -0.1167 |   | 0 | 0.35 |
| Haldorsen 2023 | chickpea flour | 0.35 | 85 | 2.85 | 0.4548 | 5 | 0.35 | 0.35 | 0.1972 | 2.5 | -0.1167 |   | 5 | 0.35 |
| Haldorsen 2023 | chickpea flour | 0.35 | 90 | 1.3 | 0.1139 | 10 | 0.35 | 0.35 | -0.1437 | 7.5 | -0.1167 | 7.6923 | 10 | 0.35 |
| Haldorsen 2023 | chickpea flour | 0.45 | 75 | 6.21 | 0.7931 | -5 | 0.45 | 0.45 | 0.5354 | -7.5 | -0.0167 |   | -5 | 0.45 |
| Haldorsen 2023 | chickpea flour | 0.45 | 80 | 2.97 | 0.4728 | 0 | 0.45 | 0.45 | 0.2151 | -2.5 | -0.0167 |   | 0 | 0.45 |
| Haldorsen 2023 | chickpea flour | 0.45 | 85 | 1.34 | 0.1271 | 5 | 0.45 | 0.45 | -0.1306 | 2.5 | -0.0167 |   | 5 | 0.45 |
| Haldorsen 2023 | chickpea flour | 0.45 | 90 | 0.64 | -0.1938 | 10 | 0.45 | 0.45 | -0.4515 | 7.5 | -0.0167 | 15.625 | 10 | 0.45 |
| Haldorsen 2023 | chickpea flour | 0.6 | 75 | 2.39 | 0.3784 | -5 | 0.6 | 0.6 | 0.1207 | -7.5 | 0.1333 |   | -5 | 0.6 |
| Haldorsen 2023 | chickpea flour | 0.6 | 80 | 1.04 | 0.017 | 0 | 0.6 | 0.6 | -0.2406 | -2.5 | 0.1333 |   | 0 | 0.6 |
| Haldorsen 2023 | chickpea flour | 0.6 | 85 | 0.482 | -0.317 | 5 | 0.6 | 0.6 | -0.5746 | 2.5 | 0.1333 |   | 5 | 0.6 |
| Haldorsen 2023 | chickpea flour | 0.6 | 90 | 0.235 | -0.6289 | 10 | 0.6 | 0.6 | -0.8866 | 7.5 | 0.1333 | 42.5532 | 10 | 0.6 |
| Hallgrimson 2022 | soy flour | 0.4 | 80 | 4.78 | 0.6794 | 0 | 0.4 | 0.4 | 0.267 | -2.5 | -0.05 |   | 0 | 0.4 |
| Hallgrimson 2022 | soy flour | 0.4 | 85 | 2.39 | 0.3784 | 5 | 0.4 | 0.4 | -0.034 | 2.5 | -0.05 |   | 5 | 0.4 |
| Hallgrimson 2022 | soy flour | 0.5 | 80 | 2.81 | 0.4487 | 0 | 0.5 | 0.5 | 0.0363 | -2.5 | 0.05 |   | 0 | 0.5 |
| Hallgrimson 2022 | soy flour | 0.5 | 85 | 1.39 | 0.143 | 5 | 0.5 | 0.5 | -0.2694 | 2.5 | 0.05 |   | 5 | 0.5 |
| Ishikawa-Dunn 2024 | cocoa powder | 0.46 | 75 | 11.5 | 1.0607 | -5 | 0.46 | 0.46 | 0.3442 | -5 | 0 |   | -5 | 0.46 |
| Ishikawa-Dunn 2024 | cocoa powder | 0.46 | 80 | 5.43 | 0.7348 | 0 | 0.46 | 0.46 | 0.0183 | 0 | 0 |   | 0 | 0.46 |
| Ishikawa-Dunn 2024 | cocoa powder | 0.46 | 85 | 2.26 | 0.3541 | 5 | 0.46 | 0.46 | -0.3624 | 5 | 0 |   | 5 | 0.46 |
| Quispe-Lang 2025 | chickpea flour | 0.37 | 80 | 19.3 | 1.2856 | 0 | 0.37 | 0.171 | 0.53 | -5 | -0.0733 |   | 0 | 0.171 |
| Quispe-Lang 2025 | chickpea flour | 0.37 | 85 | 9.36 | 0.9713 | 5 | 0.37 | 0.171 | 0.2157 | 0 | -0.0733 |   | 5 | 0.171 |
| Quispe-Lang 2025 | chickpea flour | 0.37 | 90 | 4.15 | 0.618 | 10 | 0.37 | 0.171 | -0.1375 | 5 | -0.0733 | 2.4096 | 10 | 0.171 |
| Quispe-Lang 2025 | chickpea flour | 0.44 | 80 | 13 | 1.1139 | 0 | 0.44 | 0.2265 | 0.3584 | -5 | -0.0033 |   | 0 | 0.2265 |
| Quispe-Lang 2025 | chickpea flour | 0.44 | 85 | 6.05 | 0.7818 | 5 | 0.44 | 0.2265 | 0.0262 | 0 | -0.0033 |   | 5 | 0.2265 |
| Quispe-Lang 2025 | chickpea flour | 0.44 | 90 | 2.76 | 0.4409 | 10 | 0.44 | 0.2265 | -0.3147 | 5 | -0.0033 | 3.6232 | 10 | 0.2265 |
| Quispe-Lang 2025 | chickpea flour | 0.52 | 80 | 7.14 | 0.8537 | 0 | 0.52 | 0.3108 | 0.0981 | -5 | 0.0767 |   | 0 | 0.3108 |
| Quispe-Lang 2025 | chickpea flour | 0.52 | 85 | 3.72 | 0.5705 | 5 | 0.52 | 0.3108 | -0.185 | 0 | 0.0767 |   | 5 | 0.3108 |
| Quispe-Lang 2025 | chickpea flour | 0.52 | 90 | 1.46 | 0.1644 | 10 | 0.52 | 0.3108 | -0.5912 | 5 | 0.0767 | 6.8493 | 10 | 0.3108 |
| Tran-Whitlock 2026 | chickpea flour | 0.2 | 70 | 6.04 | 0.781 | -10 | 0.2 | 0.566 | 0.53 | -7.5 | 0 |   |   |   |
| Tran-Whitlock 2026 | chickpea flour | 0.2 | 75 | 2.53 | 0.4031 | -5 | 0.2 | 0.566 | 0.1521 | -2.5 | 0 |   |   |   |
| Tran-Whitlock 2026 | chickpea flour | 0.2 | 80 | 1.29 | 0.1106 | 0 | 0.2 | 0.566 | -0.1404 | 2.5 | 0 |   |   |   |
| Tran-Whitlock 2026 | chickpea flour | 0.2 | 85 | 0.512 | -0.2907 | 5 | 0.2 | 0.566 | -0.5417 | 7.5 | 0 |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: 10 Rules**

| Newsletter claims and the rules behind them |   |   |   |   |
|---|---|---|---|---|
| The regulations are NOT in the folder. This is from working knowledge and Wanda should confirm each one against the current text before relying on it. |   |   |   |   |
| Claim | Verdict | What the rule says | Where to check | What it means for Sweetgrass |
| 1. A January 2025 FDA document makes a 5-log kill step the law for flour in no-cook foods | Wrong as law. Right as your contract. | The January 2025 document is a DRAFT guidance on sanitation programs and corrective actions after contamination in low-moisture ready-to-eat foods. Guidance does not bind, and this one sets no 5-log rule for flour. The law (preventive controls) asks you to find the hazards, control them and show … | FDA: "Establishing Sanitation Programs for Low-Moisture Ready-to-Eat Human Foods and Corrective Actions Following a Pathogen Contamination Event", draft, Jan 2025. 21 CFR 117.130, 117.135, 117.160. | You still need 5 log. High Plains Addendum 7 B1 requires it, at every allowed running condition (B2), and so does your own spec. |
| 2. Flour is on the traceability list and the 20 January 2026 date has passed | Wrong | Flour is not on the FDA Food Traceability List. 20 January 2026 was the original date; FDA proposed moving it to 20 July 2028 and Congress told FDA not to enforce before then. | 21 CFR Part 1 Subpart S; FDA Food Traceability List and the compliance-date page. Confirm current status. | No traceability lot code is needed for flour under this rule. Ordinary one-step-back, one-step-forward records still apply. Check your other ingredients: nut butters are on the list. |
| 3. Once the mill heat-treats the flour, you can drop Salmonella and file a COA | Wrong, and the risky one | You may rely on a supplier to control a hazard, but it stays in your hazard analysis and needs a supply-chain program: an approved supplier, verification activities and records. For a hazard that can cause serious illness or death the default is an on-site audit before first use and every year. You … | 21 CFR 117.130(c)(1)(ii) (environmental pathogens), 117.135(c)(3)–(4), 117.165(a)(3), Subpart G: 117.405, 117.410, 117.420, 117.435(b). | Keep Salmonella in the plan. Audit Beartooth, review validation and line records, test incoming lots, and run environmental monitoring. Addendum C3 also says testing does not replace the kill step. |
| True in the newsletter |   | Flour has had recalls and outbreaks; the FDA document exists; 20 January 2026 was once the date; a mill's treatment can be the control you rely on, if you verify it. |   |   |
| Why a clean COA does not prove a lot safe |   |   |   |   |
| Sample tested, g | 375 |   |   |   |
| If the lot held this many Salmonella per kg | 1 |   |   |   |
| Chance the test misses it | 0.6873 | Poisson, evenly spread cells and a perfect method. Clumping makes a miss more likely. |   |   |

**Sheet: 11 Assumptions**

| Assumptions and what is still unknown |   |   |
|---|---|---|
| In order of how much each could change the answer. |   |   |
| Assumption or gap | Why I made it | What would change / how to close it |
| First flour out = 9 min at 3.0 rpm | First reading with salt in all three pulses. Under 0.5 % of flour has left by then. | At 8 min the kill falls about 11 %. Shown on sheet 6, columns H and J. |
| Hold time shortens in step with screw speed | Full-pitch conveying screw; standard scaling. | No tracer at 3.4 rpm, or at 3.4 rpm with a lighter 1,100 kg/h load. Must be run before the process is approved. |
| The whole hold is at the outlet minimum and the outlet moisture | Coldest and driest point. Addendum B2 asks for the worst allowed condition. | Crediting the average temperature raises the September trial to about 2.5 log and the 27 October lot to about 3.8. Neither reaches 5. Averaged over all flour as well (sheet 6, column K), the trial reaches 4.0 and the October lot 5.6; I still judge on the fastest flour, because a customer eats one … |
| No kill credited to the heat-up screw or cooler | No probe along the heat-up screw; nothing to calculate from. | A challenge test that inoculates at the line inlet would capture it. Norquay did this but did not sample the fast flour. |
| Cooler removes up to 2.0 points | Supplier figure in the line notes; never used in production. | The biggest unknown in the recommendation. A trial with ordinary flour settles it. |
| One chickpea D-value model for all lots | Two studies agree across desi and kabuli seed. | Yellow pea and red lentil are not covered. Table S1 has lentil D-values at aw 0.45 close to chickpea; there is nothing on yellow pea. |
| Moisture figures from NIR are right | Checked weekly against an oven. | A 0.3 point error is tested on sheet 6. Tighten checks at the window edges. |
| Lots before July and after October were not seen | Records cover 1 Jul to 31 Oct 2026. | Any lot since 4 Mar 2024 that left the hold below 7.2 % needs the same check. A COA for ordinary flour with finished aw under 0.35 is the sign to look for. |
| Refrigerated dough may be eaten raw | RM-104 asks for heat-treated flour with 5 log. | Marisol and Wanda to confirm, and to decide what happens to dough made with lot H2-26300-1. |
| Which flour went into the lemon samples | Not recorded in the folder. | If it was trial lot T2-26259-1 (status "hold"), stop handing them out. |

## Chickpea\_flour\_Salmonella\_report.docx

[Open the file](output/Chickpea_flour_Salmonella_report.docx) · Word document, 334 KB

One-page answer for Anthony Wagner. Detail for Marisol Bergstrom and Wanda Lee starts on page 2.

**Not the way it was made in September. Please don't sign yet.** The September trial dried the flour first and heated it second. That order leaves too much Salmonella alive for a mix people eat without cooking. Heating first and drying second should work, and should still meet your moisture and colour limits, but Beartooth has to prove it on the line before anything ships.

**Why it matters.** Nobody cooks the bite mix, so the mill's heat step is the only thing that kills Salmonella. The target is to kill 99,999 of every 100,000. Dry flour protects the bacteria: the drier it is, the longer the heat takes.

| **Flour**                                                       | **Salmonella left alive from every 100,000 (target: 1 or fewer)** | **Safe enough?**                                            |
|-----------------------------------------------------------------|-------------------------------------------------------------------|-------------------------------------------------------------|
| Dry flour, made the September way                               | about 1,400                                                       | **No**                                                      |
| Flour you buy now: lot H2-26300-1, made 27 October              | about 180                                                         | **No**                                                      |
| Flour you buy now: the other ten chickpea lots, July to October | fewer than 1, by calculation                                      | **Yes on paper**, but the line's safety test is out of date |
| Dry flour, heated first and dried second                        | fewer than 1, by calculation                                      | **Expected yes.** Must be tested first                      |

These figures are for the flour that passes through the heater fastest. They do not mean any flour is contaminated. Every lot tested clear, but such a test can easily miss a low level.

**What Sweetgrass should do this week**

1.  **Set aside lot H2-26300-1** and anything made with it, until Wanda decides what to do with it.

2.  **Find out which flour was in the lemon samples.** If it came from the September trial, stop handing them out.

3.  **Ask Beartooth to run the "heat first, dry second" process,** and hold your signature until it passes.

**Can you still launch in March?** Yes, if two tests pass on time: the new drying step by 18 December and the Salmonella kill test by 22 January. If either slips, the launch slips. There is no safe shortcut.

**About the newsletter.** None of its three "rules" is right as written. You still need the same level of kill, because High Plains' own supplier agreement requires it.

#### 1. What the research says about dry flour

**Salmonella gets much harder to kill as chickpea flour dries.** Each drop of 0.10 in water activity (aw) roughly doubles the time needed. Two sound studies, from different laboratories, agree on this once their aw values are put on the same scale.

| **Flour aw at 25 °C** | **What it corresponds to** | **5 log at 80 °C, min** | **5 log at 89 °C, min** | **5 log at 90 °C, min** |
|-----------------------|----------------------------|-------------------------|-------------------------|-------------------------|
| 0.45                  | Haldorsen's middle flour   | 15                      | 3.7                     | 3.1                     |
| 0.38                  | Typical flour you buy now  | 24                      | 5.9                     | 5.0                     |
| 0.35                  | Driest usual lot           | 29                      | 7.2                     | 6.2                     |
| 0.24                  | Lot of 27 October          | 61                      | 15                      | 13                      |
| 0.22                  | RM-117 maximum             | 70                      | 17                      | 15                      |
| 0.18                  | September trial            | 91                      | 23                      | 19                      |

Calculated from one equation fitted to all 21 chickpea values in Haldorsen and Quispe-Lang (R² 0.999; workbook sheet 3). 89 °C is Line 2's low-temperature limit.

(picture: Chart of kill time at 80 degrees against water activity, showing the two sound studies on one line after conversion)

**Figure 1.** Filled points show aw on the 25 °C scale your spec uses. Both good studies fall on one line. Tran-Whitlock's result fits the line only as damp flour.

##### Why the good papers seem to disagree

At an aw of about 0.45, Haldorsen needs 2.97 minutes for a 90 % kill at 80 °C and Quispe-Lang needs 13.0. The authors could not explain it. The reason is in the methods: Haldorsen measured aw at 25 °C and Quispe-Lang at 80 °C. The same flour reads much higher when hot. Using the moisture contents and Oduya's isotherms, Quispe-Lang's "0.37, 0.44 and 0.52" become **0.17, 0.23 and 0.31** on your scale. So this paper does cover flour as dry as RM-117, and it is the only sound one that does.

##### "Five logs in six minutes" (Tran-Whitlock 2026): don't use it

The flour was at aw 0.20 until they stirred 1 mL of broth into each 20 g. They did not dry it again or re-measure it. That brings it to about **aw 0.57**, where a fast kill is expected. They also used a laboratory strain known to be heat-sensitive (LT2), an agar that misses injured cells, and only two replicates. An equipment maker funded the work.

##### "Moisture doesn't matter" (Arceneaux 2026): the data are useful, the conclusion is not

I reproduced their result from their Table S1 and then compared each study with itself, using the same 56 numbers. Water activity becomes a very strong effect: D doubles for each 0.10 drop, as Haldorsen found. The review lost this by mixing aw values taken at 25 and 80 °C, counting Tran-Whitlock as dry flour, and ignoring differences between studies. Its "90 °C for 10 minutes" gives only about **2.4 log** in Quispe-Lang's driest flour.

##### What you can lean on

| **Paper**                    | **Use it?**                | **For what, and where it stops**                                                                                                                                 |
|------------------------------|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Haldorsen et al. 2023        | **Yes**                    | Usual flour, aw 0.35 to 0.60, 75 to 90 °C. The authors say not to go drier. Its advice on the stand-in organism *E. faecium* stops at 0.35 too.                  |
| Quispe-Lang et al. 2025      | **Yes, with aw converted** | Dry flour, aw 0.17 to 0.31 on your scale, 80 to 90 °C. Also shows *E. faecium* dies faster than Salmonella in dry flour, so a test using it would look too good. |
| Oduya & Strand 2022          | **Yes**                    | Converting moisture to aw at 25 or 80 °C. It also matches Line 2's own aw readings to within 0.005.                                                              |
| Vasquez-Thorne et al. 2024   | **Yes, for colour**        | Colour and protein change, aw 0.20 to 0.45. Predicts the colour of all 23 chickpea lots on Line 2 to within about 7 %. No microbiology.                          |
| Tran-Whitlock & Demirel 2026 | **No**                     | The flour heated was damp, not dry.                                                                                                                              |
| Arceneaux et al. 2026        | **Data only**              | Table S1 is sound for the papers I could check. Don't use the conclusion or the 90 °C for 10 minutes.                                                            |

#### 2. Does Line 2 give 5 log?

**Dry flour made as in the trial: no, about 1.9 log. Flour you buy now: usually, by calculation, but the line does not guarantee it and one lot fell to about 2.7.** High Plains asks for 5 log across every condition the line is allowed to run (Addendum 7, B2). Neither flour meets that today.

| **Case**                             | **Coldest °C** | **aw in hold** | **Min. for 1 log** | **First flour out, min** | **Kill, log** | **If less favourable**\* | **5 log?** |
|--------------------------------------|----------------|----------------|--------------------|--------------------------|---------------|--------------------------|------------|
| September trial lot                  | 89.4           | 0.18           | 4.3                | 7.9                      | **1.9**       | 1.5                      | No         |
| September method at the 89 °C limit  | 89.0           | 0.18           | 4.5                | 7.9                      | **1.7**       | 1.4                      | No         |
| Lot H2-26300-1, 27 October           | 89.3           | 0.24           | 2.9                | 7.9                      | **2.7**       | 2.2                      | No         |
| Driest usual lot at the 89 °C limit  | 89.0           | 0.35           | 1.4                | 7.9                      | **5.7**       | 4.6                      | Just       |
| Dampest usual lot at the 89 °C limit | 89.0           | 0.39           | 1.1                | 7.9                      | **7.2**       | 5.8                      | Yes        |

\*First flour out a minute earlier on the tracer, and Salmonella 10 % more resistant. Kill = time of the first flour out ÷ minutes for 1 log. Crediting the warmer average temperature lifts the trial to only 2.5 and the October lot to 3.8.

##### Why the time is 8 minutes, not 22

Flour does not move through the hold screw as one block. In the October 2023 salt test the average was 22 minutes, but the first flour left after 9. The screw now turns faster (3.4 rpm instead of 3.0), which makes that **about 7.9 minutes**. A shopper eats one pouch, so the fastest flour has to be safe. Using the average would make even the 27 October lot look like a pass, at 6.7 log.

(picture: Curve of flour leaving the hold screw over time with first flour at 9 minutes and average at 22 minutes)

**Figure 2.** Salt test on Line 2. About a third of the flour had left before the 2023 report's first sample.

##### The 2023 validation report no longer covers the line

- **The line changed.** On 4 March 2024 it went from 1,100 to 1,350 kg/h and from 3.0 to 3.4 rpm, with a second oil heater. The report calls for revalidation after an equipment change, which happened in 2024, and after three years, which is up this month.

- **It missed the fast flour.** Samples were taken at 18, 22 and 26 minutes. With its own D-value, the first flour out gets 6.0 log, not the 14.7 it states.

- **It says nothing about dry flour.** The test flour left the hold at 7.5 % moisture. The report sets no moisture limit, and the line has none.

##### Flour you buy now

Of 11 chickpea lots made for you from July to October, ten calculate at 6.1 log or better. The other, **H2-26300-1**, went in at 7.1 % moisture instead of the usual 8.4 to 8.8 % and reached only 2.7. Its temperature was normal, so no alarm sounded and it was released. This one is closer than the trial: averaged over all its flour, at the average temperature, it would reach about 5.6. I still count it as a miss, because its fastest flour falls well short. One lot for another account did the same that week, and Keith will need to deal with that. Feed moisture follows the weather, so it can happen again.

To find others, look for an ordinary-flour COA with finished aw **below 0.35**, going back to 4 March 2024. I saw records only for July to October 2026. You also took 11 yellow pea and red lentil lots. None ran dry, but this model is for chickpea, and the 2023 test did not include them.

#### 3. What to do instead

##### For the dry flour: heat first, then dry

Heat the flour at its usual moisture, when Salmonella is easiest to kill, then take the water out in the enclosed cooler after the hold. Line 2 has had a desiccant air unit on that cooler since August. It has not been used in production.

| **Setting**                                | **Limit**                                 | **Why**                                                                                                                    |
|--------------------------------------------|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Hold outlet temperature                    | **90.0 °C minimum** (divert), now 89.0    | About 1 °C hotter than now. Adds margin and stays inside the tested range                                                  |
| Hold screw speed                           | **3.4 rpm maximum**                       | Keeps the first flour in for about 7.9 min; slower makes it darker                                                         |
| Moisture at hold outlet, before the cooler | **7.2 to 7.6 %**, with divert outside     | Below 7.2 % leaves the range Haldorsen tested. Above 7.6 % the cooler can't reach aw 0.22. The usual lots already ran here |
| Feed rate                                  | **1,100 kg/h maximum**                    | The cooler supplier's figure (up to 2.0 points removed) stops there                                                        |
| Finished flour                             | **aw 0.22 maximum**, about 5.7 % moisture | Needs 1.5 to 1.9 points removed, close to the most the cooler is said to do                                                |

On paper this gives **6.6 log** at the driest, coldest limit (5.3 if less favourable), ΔE\* of **2.4 to 2.5** against your 2.8, and about 82 % soluble protein against 75. Past lots varied, so some may reach 2.7. Your 15 tonnes a month needs about 14 hours of line time.

(picture: Chart of kill against colour change, showing only heating at normal moisture meets both limits)

**Figure 3.** Each line shows what happens as the heat goes up (dried-first lines at the fastest screw speed, 3.6 rpm). Flour dried first reaches 5 log only after it is too dark.

| **Other routes**                                | **Verdict**                                                                                            |
|-------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Dry first, then heat hotter                     | **No.** At best it needs about 94 °C at the outlet and gives ΔE\* 3.3; from 0.18, about 96 °C and 3.8. |
| Dry first, then hold longer                     | **No.** At the slowest screw speed: 3.0 log and ΔE\* 3.4.                                              |
| Heat first, then use the existing dryer (FBD-1) | **No.** It sits in the raw flour area and could put Salmonella back.                                   |
| Rely on testing each lot                        | **No.** A 375 g test misses 1 cell per kg about 69 % of the time. High Plains rules it out too (C3).   |
| Add steam or water on Line 2                    | **Not possible.** No supply and no room.                                                               |

##### What has to be proved before first shipment

- **Drying trial, ordinary flour.** Does the cooler bring 7.6 % flour to aw 0.22 or below at 1,100 kg/h, with ΔE\* within 2.8? This is the weakest link. If it falls short, slow the feed; at 800 kg/h a month still takes only 19 hours.

- **New salt test** at 3.4 rpm and 1,100 kg/h, to confirm when the first flour leaves.

- **Kill test** with *E. faecium*: three runs at the limits (90 °C, 7.2 %, 3.4 rpm), sampled every minute from the first flour out. Start at 7.5 log or more and ask for at least **5.3 log** in every sample. At this moisture it is about as tough as Salmonella; in dry flour it is not, so never use it to pass a dried-first process.

- **Clean cooler.** Swab the cooler, sifter and pack-off for Salmonella, because nothing after them kills it.

| **Latest date** | **Step**                                                                                        | **If it fails**                                                                              |
|-----------------|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| 18 Dec 2026     | Drying trial and salt test done                                                                 | Launch moves. Line 2 can't make this flour as it stands, and you need another treated source |
| 22 Jan 2027     | Kill test runs finished                                                                         | Adjust and repeat. Launch moves                                                              |
| 29 Jan 2027     | Tell High Plains about the new process (30 days' notice, D2)                                    | First shipment moves day for day                                                             |
| 12 Feb 2027     | Validation report in. Science summary sent to High Plains (B3). Wanda's audit of Beartooth done | No shipment before all three (B3, B4)                                                        |
| From 15 Feb     | First lots made, held until you have seen COA and line record                                   | Lot not released                                                                             |
| 1 Mar 2027      | First shipment to High Plains (my assumption)                                                   |                                                                                              |

These dates are my estimates, worked back from 1 March. Keith needs to confirm line and laboratory time.

##### For the flour you buy now

Until the line is retested, ask Beartooth to make your RM-104 flour at the 2023 speed (3.0 rpm, 1,100 kg/h), with a 90.0 °C divert and at least 7.2 % moisture at the hold outlet. That calculates at 7.5 log, at the only speed that has been salt-tested. ΔE\* would be about 2.8, and up to about 3.1, inside your 3.5.

For **H2-26300-1**, heating it again won't help because it is still dry. Wanda should run this as a corrective action: find what it went into, then destroy it or send it to a product with a proven cook step. If that dough may be eaten raw, get recall advice now. If any of it reached High Plains, their 24-hour notice (D1) applies. Their addendum is written for dry products, so check whether your dough falls under it.

##### Changes to RM-117 before you sign

| **Line**                   | **Draft 3 says**         | **Change to**                                                                                                                                         |
|----------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pathogen reduction         | 5-log; letter of support | 5-log at the worst settings allowed, shown by an in-plant validation report that matches the current settings                                         |
| Process (new)              | Nothing                  | Heated to 5 log before any drying. No pre-dried feed                                                                                                  |
| Record with each lot (new) | Nothing                  | Lowest hold outlet °C, highest rpm and feed rate, and **moisture at the hold outlet before the cooler**. Finished aw can't show which step came first |
| Change notice (new)        | Nothing                  | 45 days from Beartooth, so you can give High Plains 30                                                                                                |

Keep aw 0.22, ΔE\* 2.8 and protein 75 %. Add the same lot record, with the 7.2 % minimum, to RM-104.

#### 4. The newsletter Luis keeps sending

The rules below are from working knowledge, not from your folder. Wanda should check each one against the current text.

| **It says**                                                                 | **True?**                                                                                                                                                                                                                                                                                   | **What it means for you**                                                                                                                          |
|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Five-log is now the law** (FDA, January 2025)                             | **No, but you need it anyway.** That document is a draft guidance on sanitation and on what to do after contamination. It isn't binding and sets no 5-log for flour. Federal rules require you to control the hazard and show the control works (21 CFR 117.135, 117.160).                  | High Plains requires 5 log by contract (B1), over all allowed conditions (B2), and so does your spec.                                              |
| **Flour is on the traceability list,** and the January 2026 date has passed | **No.** Flour is not on FDA's Food Traceability List. 20 January 2026 was the original date. FDA proposed moving it to 20 July 2028, and Congress told it not to enforce sooner.                                                                                                            | No traceability lot code is needed for flour. Keep normal lot records. Check the mix's other ingredients; nut butters are on the list.             |
| **Treated flour takes you off the hook**                                    | **No, and this one could hurt you.** You may rely on the mill to control Salmonella, but it stays in your hazard analysis. You need a supply-chain program, normally with a yearly on-site audit for a hazard this serious (21 CFR 117.130, 117.405 to 117.435). A COA alone is not enough. | Wanda keeps Salmonella in the plan, audits Beartooth, reviews lot records, and swabs your own plant, since the mix is open there and never cooked. |

**What is true in it:** flour has had recalls, the FDA paper exists, 20 January 2026 was once the date, and a mill's treatment can be the control you rely on if you verify it.

**A reply you could send Luis,** once you know whether lot H2-26300-1 reached High Plains (if it did, that notice goes first): *"Thanks, Luis. The FDA paper is a draft and doesn't make 5-log the law, but your Addendum 7 does require it and we will meet it. Our mill is changing and retesting its process for this flour. We won't ship until you have the science summary and the in-plant validation is done (B3, B4). Flour isn't on FDA's traceability list, though we can give you lot codes. Salmonella stays in our own food safety plan. We'll confirm the March date once the January test is in."*

#### 5. How sure I am, and what I assumed

- **Sure:** the dried-first flour fails. Even averaged over all the flour, at the average temperature, the trial reaches only about 4 log. Nor is there a route to 5 log within your colour limit.

- **Fairly sure:** usual lots reach 5 log. The margin is thin at the line's limits, and no test at today's speed backs it up.

- **Not yet known:** whether the cooler does what its supplier says. The whole recommendation rests on that.

- **Assumed:** hold time shortens in step with screw speed; no kill is credited to the heat-up screw, which has no probe along it; NIR moistures are right (a reading 0.3 points high still leaves 5.5 log at the new settings).

- **Interest to note:** Beartooth sells this flour and runs Line 2. Wanda should have someone outside both companies check workbook sheets 3, 4 and 6.

**Sources.** Haldorsen et al. 2023, *J. Low-Moisture Food Saf.* 14:211–213. Quispe-Lang et al. 2025, *Food Therm. Lett.* 11:58–59. Oduya & Strand 2022, *Cereal Pulse Process. Sci.* 29:140–141. Vasquez-Thorne et al. 2024, same journal, 31:402–403. Tran-Whitlock & Demirel 2026, *Front. Notes Food Process.* 6:19. Arceneaux et al. 2026 and Table S1, *Int. Rev. Food Process Microbiol.* 41:77–78. Also Norquay report NPV-23-118, Line 2 records July to October 2026, RM-117 draft 3, High Plains Addendum 7 rev. 4, and Dry Goods Weekly of 4 November 2026. Page and table references are on workbook sheet 1.
