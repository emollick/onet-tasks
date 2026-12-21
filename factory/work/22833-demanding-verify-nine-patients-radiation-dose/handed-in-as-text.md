# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRO\_Linac1\_Independent\_Verification.xlsx

[Open the file](output/WRO_Linac1_Independent_Verification.xlsx) · Excel workbook, 84 KB

**Sheet: Summary**

| Summary of independent verification, Linac 1, nine patients |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Figures are linked to the calculation sheets. Data through the close of treatment January 14, 2026. |   |   |   |   |   |   |   |   |
| Chart | Site | Tuesday, January 20 | Our dose, cGy/fx | Your dose, cGy/fx | Composite diff. % | Largest single field diff. % | Total through 1/14, cGy (of Rx to date) | Reason, and the figure I would support |
| WRO-25104 | Pelvis, 15X | MAY PROCEED after output notice | 180.003 | 180 | 0.0018 | -1.1004 | 3,060 of 3,060 | Within PP-14. No change. |
| WRO-26008 | R femur, 15X | MAY PROCEED after output notice | 808.058 | 800 | 1.0073 | 1.1472 | Not started | Within PP-14. No change. |
| WRO-26005 | L-spine, 15X / 6X | MAY PROCEED after output notice | 295.666 | 300 | -1.4448 | -2.1259 | Not started | Within PP-14 at the present or the restored 6X output. No MU change. |
| WRO-26003 | Whole brain, 6X | MAY PROCEED only if the output notice clears WRO-26003 by number | 291.564 | 300 | -2.812 | -2.9996 | 2,041 of 2,100 | Within PP-14 at the output of record, by only 0.2%. The whole difference is the 6X output. Planned MU if the 6X output is restored. If it is left as now, hold unless Mr. Miller and Dr. Moore accept the difference in writing (see 6X output, row 41). |
| WRO-26007 | RUL lung, 6X | MAY PROCEED after output notice | 202.191 | 200 | 1.0957 | 1.6791 | Not started | Within PP-14. The +1.1% comes from a method that reads high in lung. I expect about 194 cGy until the 6X output is restored. With it restored my figure reads +4.2% (largest field +4.8%), within the lung levels: the method reading high, not an overdose. No MU change. |
| WRO-25097 | L breast, tangents | DO NOT TREAT until wedges are corrected and the output notice clears WRO-25097 by number | 200.313 | 200 | 0.1565 | 27.785 | 4,187 of 4,200 | Wedges exchanged in R&amp;V since fraction 14. Composite is right only because the two errors offset. Support: W15 on 1A, W30 on 1B, MU 147 and 191 as planned (composite then -2.7%, or +0.3% with 6X restored). Fraction 22 may be given once corrected, ordered and cleared. If the 6X output is left as … |
| WRO-25097 | L breast, SCV | Hold with the tangents | 195.907 | 200 | -2.0463 | -2.0463 | 4,168 of 4,200 | Field itself is within PP-14. No MU change. |
| WRO-26011 | T-spine, 6X PA | DO NOT TREAT until MU are changed | 357.653 | 400 | -10.5868 | -10.5868 | 715 of 800 | Inverse square from 100 to 106 cm left out. Support: 498 MU at the present 6X output, or 483 MU if the output is restored. |
| WRO-26009 | L preauricular, 9 MeV | DO NOT START until MU are changed | 213.242 | 250 | -14.7034 | -14.7034 | Not started | Not divided by 0.90, and nominal SSD used in place of effective SSD 75.8 cm. Support: 365 MU. No bolus: the skin surface receives about 229 cGy, 92% of 250 (Electron calc, row 23). Dr. Moore to confirm before the first fraction. |
| WRO-25121 | Prostate, VMAT | NOT VERIFIED. Hold until released in writing by Mr. Miller | Not calculated | 250 | Not calculated | Not calculated | 1,942 of 2,000 (estimate) | Control points not supplied, and the QA array was normalized to the planning system. Best estimate 242.7 cGy per fraction (-2.9%), 0.1% inside the 3% level. Release needs the 6X output restored, and either my check of the plan export with contour or depth data, or a chamber measurement with both … |
| All 6X figures are at the output of record. The 6X output was lowered 2.9% on December 27 by setting 1.000 cGy/MU at 100 cm from the source (SSD 90), where the planning system expects it at SSD 100 (101.5 cm). See sheet 6X output. I recommend that Mr. Miller confirm this and restore the output. No … |   |   |   |   |   |   |   |   |
| PP-14 action levels: photon 3% composite, 5% single field; lung 5% and 7%; electron 5% and 5%. |   |   |   |   |   |   |   |   |

**Sheet: Photon calc**

| Photon fields: independent dose at the plan calculation point (TG-71) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dose = MU x output x Sc x Sp x TMR x inverse square x OAR x WF x wedge off-axis. Blue = input from the enclosures. Black = formula. Table look-ups are on the Lookups sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Field | Name | Beam | MU | Jaw X (cm) | Jaw Y (cm) | Eq. sq., jaws | Eq. sq. at 100 cm, MLC | SSD | Depth | Distance to point | Depth, density corr. | Eq. sq. at point | Off-axis X | Off-axis Y |
| WRO-25104: Isocenter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25104 | 1A | PA PELVIS | 15X | 87 | 17 | 17 | 17 | 14.9 | 91.2 | 8.8 | 100 | 8.6 | 14.9 | 0 | 0 |
| WRO-25104 | 1B | RLAT PELVIS | 15X | 110 | 16.5 | 12.5 | 14.2241 | 12.6 | 81.6 | 18.4 | 100 | 18.1 | 12.6 | 0 | 0 |
| WRO-25104 | 1C | LLAT PELVIS | 15X | 110 | 16.5 | 12.5 | 14.2241 | 12.6 | 81.9 | 18.1 | 100 | 17.9 | 12.6 | 0 | 0 |
| WRO-25104 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097: BREAST, wedges as now in R&amp;V |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097 | 1A | MED TANG | 6X | 147 | 11 | 17 | 13.3571 | 11.2 | 89.9 | 8.4 | 98.3 | 7.9 | 11.0096 | 3.5 | -7.5 |
| WRO-25097 | 1B | LAT TANG | 6X | 191 | 11 | 17 | 13.3571 | 11.3 | 93.6 | 8 | 101.6 | 7.6 | 11.4808 | -3.5 | -7.5 |
| WRO-25097 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097: BREAST, wedges as planned |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097 | 1A | MED TANG | 6X | 147 | 11 | 17 | 13.3571 | 11.2 | 89.9 | 8.4 | 98.3 | 7.9 | 11.0096 | 3.5 | -7.5 |
| WRO-25097 | 1B | LAT TANG | 6X | 191 | 11 | 17 | 13.3571 | 11.3 | 93.6 | 8 | 101.6 | 7.6 | 11.4808 | -3.5 | -7.5 |
| WRO-25097 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097: SCV\_3CM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097 | 2A | RAO SCV | 6X | 195 | 16.5 | 9.5 | 12.0577 | 11 | 97 | 3 | 100 | 2.9 | 11 | 1 | 4.5 |
| WRO-25097 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26003: Midline |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26003 | 1A | RLAT BRAIN | 6X | 161 | 19 | 21.5 | 20.1728 | 16.8 | 92.4 | 7.6 | 100 | 7.8 | 16.8 | 0 | 0 |
| WRO-26003 | 1B | LLAT BRAIN | 6X | 160 | 19 | 21.5 | 20.1728 | 16.7 | 92.5 | 7.5 | 100 | 7.7 | 16.7 | 0 | 0 |
| WRO-26003 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26011: 6.0 cm depth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26011 | 1A | PA TSPINE | 6X | 445 | 8 | 14 | 10.1818 | 10.1818 | 100 | 6 | 106 | 6 | 10.7927 | 0 | 0 |
| WRO-26011 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26005: Isocenter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26005 | 1A | AP LSPINE | 15X | 138 | 9 | 14.5 | 11.1064 | 11.1064 | 86.8 | 13.2 | 100 | 13 | 11.1064 | 0 | 0 |
| WRO-26005 | 1B | PA LSPINE | 6X | 209 | 9 | 14.5 | 11.1064 | 11.1064 | 92.2 | 7.8 | 100 | 8.3 | 11.1064 | 0 | 0 |
| WRO-26005 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26007: Isocenter  (low-density path: composite 5%, field 7%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26007 | 1A | AP RUL | 6X | 93 | 7 | 7 | 7 | 5.9 | 90.6 | 9.4 | 100 | 5.3 | 5.9 | 0 | 0 |
| WRO-26007 | 1B | PA RUL | 6X | 75 | 7 | 7 | 7 | 5.9 | 87.3 | 12.7 | 100 | 7.4 | 5.9 | 0 | 0 |
| WRO-26007 | 1C | RPO RUL | 6X | 74 | 6.5 | 7 | 6.7407 | 5.6 | 86.1 | 13.9 | 100 | 6.6 | 5.6 | 0 | 0 |
| WRO-26007 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26008: Mid-thickness, mid-shaft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26008 | 1A | AP R FEMUR | 15X | 638 | 35.5 | 12 | 17.9368 | 15.2 | 120 | 7.6 | 127.6 | 7.4 | 19.3952 | 0 | 0 |
| WRO-26008 | 1B | PA R FEMUR | 15X | 635 | 35.5 | 12 | 17.9368 | 15.2 | 120.2 | 7.4 | 127.6 | 7.3 | 19.3952 | 0 | 0 |
| WRO-26008 |   | Composite |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25121 (VMAT) is not on this sheet. The control point listing was not printed, so there is no independent calculation. See Summary and Basis. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-25097 BREAST appears twice. The first block is the plan as it would treat on the next fraction (wedges as in R&amp;V), the second is the approved plan. Positive wedge distance is toward the heel: the point lies 3.5 cm toward the heel on both tangents. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26007: this method accounts for density along the ray but not for loss of side scatter from the surrounding lung, so it reads high. At the present output I expect the delivered dose to follow the planning system less 2.9%, about 194 cGy, rather than the composite shown. With the 6X output … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WRO-26011: your sheet used output x Sc x Sp x TMR with no inverse square from 100 cm to the 106 cm point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sc uses the jaw opening (the MLC is tertiary). Sp and TMR use the MLC-shaped equivalent square, projected to the calculation point. TMR and OAR use the density corrected depth. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Electron calc**

| WRO-26009: electron field, 9 MeV (TG-71, effective SSD method) |   |   |   |
|---|---|---|---|
| Quantity | Independent | Your sheet | Source or comment |
| Prescribed dose per fraction, to the 90% isodose line (cGy) | 250 | 250 | Signed prescription 01/13/2026 |
| Isodose fraction | 0.9 |   | The sheet did not divide by 0.90. It gives 250 cGy at the depth of maximum dose. |
| Dose required at depth of maximum dose (cGy) | 277.778 | 250 |   |
| Output, 9 MeV, SSD 100, depth of maximum dose (cGy/MU) | 1 | 1 | Calibration 12/13/2025 |
| Applicator factor, 10 x 10 | 1 | 1 | Data Book |
| Insert factor, 5 x 5 | 0.97 | 0.97 | Data Book |
| Effective SSD, 5 x 5 insert, 9 MeV (cm) | 75.8 | 100 | Data Book. The sheet used the nominal 100 cm. |
| Depth of maximum dose (cm) | 2.1 | 2.1 | Data Book |
| Gap beyond SSD 100 (cm) | 10 | 10 | SSD 110, prescription and R&amp;V |
| Distance correction | 0.7854 | 0.8295 | ((SSDeff + dmax) / (SSDeff + dmax + gap))^2 |
| Output at SSD 110, depth of maximum dose (cGy/MU) | 0.7618 | 0.8047 |   |
| MU per fraction for the prescription | 364.61 | 311 | Rounded in the next row |
| MU I would support | 365 | 311 |   |
| Dose at 90% line with the 311 MU now in R&amp;V (cGy) | 213.242 | 250 | Independent dose against planned dose |
| Difference (%) | -14.7034 |   | PP-14 electron level 5%: EXCEEDS |
| Part due to missing 90% (%) | -10 |   |   |
| Part due to distance correction (%) | -5.3203 |   | Outside 5% by itself, even if 250 cGy had been meant at 100% |
| Dose maximum per fraction at 365 MU (cGy) | 278.075 |   | Over 20 fractions about 5,560 cGy at the maximum |
| Depth of 90% line (cm) | 2.8 |   | Lesion depth 1.6 cm (prescription). Its deep edge is inside the 90% line; for the surface see the next row. |
| Dose at the skin surface at 365 MU, no bolus (cGy) | 229.412 |   | Data Book: 82.5% at depth 0 (10 x 10, SSD 100). 92% of 250. The dose is below 250 to a depth of about 0.9 cm. Dr. Moore to confirm without bolus. |
| Output and depth dose were measured at SSD 100. The depth of the 90% line is taken as unchanged at SSD 110. The inverse square effect on percent depth dose between 2.1 and 2.8 cm is +0.2% and is neglected. The penumbra is wider at SSD 110. Please confirm the 5 x 5 cm insert still covers the lesion … |   |   |   |

**Sheet: 6X output**

| 6X output: what the December 27 adjustment did to the delivered dose |   |   |   |
|---|---|---|---|
| Source: Annual Calibration Record Part 2 (12/27/2025), Data Book Reference sheet, Daily Output Log. |   |   |   |
| Quantity | As found 12/27 | As left 12/27 | Source or comment |
| Fully corrected reading, 100 MU (nC) | 15.01 | 14.57 | SSD 90, depth 10, chamber at 100 cm from the source |
| N D,w (cGy/nC) | 5.412 | 5.412 | Calibration record |
| kQ | 0.992 | 0.992 | Calibration record |
| Dose to water at 10 cm depth (cGy/MU) | 0.8058 | 0.7822 | Agrees with the record (0.8057, 0.7821) |
| TMR(10), 10 x 10 | 0.782 | 0.782 | Data Book |
| Dose at d = 1.5 cm, 100 cm from the source (cGy/MU) | 1.0305 | 1.0003 | Agrees with the record (1.030, 1.000) |
| Inverse square from 100.0 to 101.5 cm | 0.9707 | 0.9707 | At SSD 100 the point at d = 1.5 cm is 101.5 cm from the source |
| Dose at d = 1.5 cm, SSD 100 (cGy/MU) | 1.0003 | 0.9709 | Planning system reference condition: SSD 100, d = 1.5 cm, 1.000 cGy/MU |
| Planning system reference dose (cGy/MU) | 1 | 1 | Data Book, Reference sheet, approved 2021-08-28 |
| Machine output against planning system | 0.0003 | -0.0291 | Before the adjustment the two agreed. After it, the machine is low. |
| Second line of evidence: daily output log, 6X | Before 12/27 | From 12/27 | Comment |
| 6X daily device baseline | 20.42 | 19.82 | The baseline was reset the same afternoon, so the log has read about 100% since. |
| Change in baseline |   | -0.0294 | Same size and direction as the result above |
| Values used in this workbook | Output (cGy/MU) | Distance (cm) | Comment |
| 6X now (output of record) | 1 | 100 | As left 12/27/2025: 1.000 cGy/MU at d = 1.5 cm, 100 cm from the source (an SAD value). Used for "present output" in this workbook. PP-14, 2.2. |
| 15X now (output of record) | 1.001 | 103 | 12/13/2025 at SSD 100, so the reference point (d = 3.0 cm) is 103 cm from the source. Not affected. |
| 6X before 12/27 | 1.0305 | 100 | As found 12/27/2025. Applies to WRO-25097 fractions 1 to 9 only. |
| 6X at planning system reference | 1 | 101.5 | 1.000 cGy/MU at SSD 100, d = 1.5 cm. Equal to 1.030 cGy/MU at 100 cm. |
| Readings that show 6X at the planning system reference | Target | As left 12/27 | Comment |
| SSD 90, depth 10, 10 x 10 (cGy/MU) | 0.8056 | 0.7822 | Same setup as 12/27/2025 |
| SSD 100, depth 10, 10 x 10, %dd(10) 67.3 (cGy/MU) | 0.673 | 0.6534 | Recommended: this is the planning system geometry |
| Daily device, 6X, 100 MU (approximate) | 20.42 | 19.82 | Constancy check only |
| Reading the two columns: the December 27 measurement itself is sound. The 1.000 cGy/MU was set at 100 cm from the source, where the planning system expects 1.030. The result is that every 6X field calculated by the planning system has delivered about 2.9% less than planned since December 29. |   |   |   |
| The correction is one of two things, not both. Either return the 6X output to the planning system reference, so that planned MU are right as they stand, which I recommend. Or leave the output as it is, in which case only WRO-26011 needs different MU (498), and WRO-26003, WRO-25097 and WRO-25121 are … |   |   |   |
| If the 6X output is left as now: margin to the PP-14 composite level at planned MU |   |   |   |
| Patient and point | Composite diff. % | Output at limit, % of record | Margin, and the result if the output were at the daily log reading in B43 |
| WRO-25097 breast, wedges as planned | -2.6629 | 99.6537 | 0.3% inside the 3% level. At the log reading: -3.1% |
| WRO-25097 SCV | -2.0463 | 99.0264 | 1.0% inside the 3% level. At the log reading: -2.4% |
| WRO-26003 whole brain | -2.812 | 99.8066 | 0.2% inside the 3% level. At the log reading: -3.2% |
| WRO-25121 prostate VMAT (estimate, output difference only) | -2.9065 | 99.9037 | 0.1% inside the 3% level. At the log reading: -3.3% |
| Daily log, 6X, January 14 (% of baseline) | 99.6 |   | 99.7, 99.7 and 99.6% on January 12, 13 and 14. A constancy check, not an output measurement. |
| Rule for Tuesday. If the 6X output is restored, WRO-26003 and WRO-25097 (wedges corrected) are treated at planned MU. If it is left as now, hold both, and WRO-25121, unless Mr. Miller and Dr. Moore accept the difference in writing. The margins are 0.1 to 0.3%, which is less than an output … |   |   |   |

**Sheet: MU to treat**

| Monitor units I would support |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| MU change only on the written order of the physicist and the treating physician (PP-14, 4.2). |   |   |   |   |   |   |   |   |
| Chart | Field | Beam | MU in R&amp;V | Planned cGy | MU, 6X output restored | MU, 6X output left as now | Action | Comment |
| WRO-26011 | 1A PA TSPINE | 6X | 445 | 400 | 483 | 498 | Change required | 400 cGy per fraction at 6.0 cm. The written order must name one figure, after the 6X output decision. |
| WRO-26011 | Make-up option | 6X | 445 | 428.231 | 517 | 533 | Physician decision | Dose per fraction that brings five fractions to 2,000 cGy, if Dr. Moore chooses to recover the shortfall in the three remaining. |
| WRO-26009 | 1A L PREAURIC E9 | 9E | 311 | 250 | 365 | 365 | Change required | Not affected by the 6X output. |
| WRO-25097 | 1A MED TANG | 6X | 147 | 103 | 147 | 147 | Wedge change, MU as planned | Wedge must be W15. Approved plan MU stand. If the 6X output is left as now, hold unless accepted in writing. |
| WRO-25097 | 1B LAT TANG | 6X | 191 | 97 | 191 | 191 | Wedge change, MU as planned | Wedge must be W30. Approved plan MU stand. If the 6X output is left as now, hold unless accepted in writing. |
| WRO-25097 | 2A RAO SCV | 6X | 195 | 200 | 195 | 195 | No change proposed | Hold with the tangents. |
| WRO-25121 | 1A ARC1 CW | 6X | 341 | 127.6 | 341 | 341 | Not cleared | No independent calculation. Hold until released in writing. |
| WRO-25121 | 1B ARC2 CCW | 6X | 327 | 122.4 | 327 | 327 | Not cleared | No independent calculation. Hold until released in writing. |
| WRO-26003 | 1A RLAT BRAIN | 6X | 161 | 150 | 161 | 161 | No change proposed | Planned MU if the 6X output is restored. If it is left as now, hold unless accepted in writing. See 6X output, row 41. |
| WRO-26003 | 1B LLAT BRAIN | 6X | 160 | 150 | 160 | 160 | No change proposed | Planned MU if the 6X output is restored. If it is left as now, hold unless accepted in writing. See 6X output, row 41. |
| WRO-26005 | 1B PA LSPINE | 6X | 209 | 180 | 209 | 209 | No change proposed |   |
| WRO-26007 | 1A AP RUL | 6X | 93 | 80 | 93 | 93 | No change proposed |   |
| WRO-26007 | 1B PA RUL | 6X | 75 | 60 | 75 | 75 | No change proposed |   |
| WRO-26007 | 1C RPO RUL | 6X | 74 | 60 | 74 | 74 | No change proposed |   |
| WRO-25104 | 1A PA PELVIS | 15X | 87 | 86 | 87 | 87 | No change | 15X, not affected |
| WRO-25104 | 1B RLAT PELVIS | 15X | 110 | 47 | 110 | 110 | No change | 15X, not affected |
| WRO-25104 | 1C LLAT PELVIS | 15X | 110 | 47 | 110 | 110 | No change | 15X, not affected |
| WRO-26005 | 1A AP LSPINE | 15X | 138 | 120 | 138 | 138 | No change | 15X, not affected |
| WRO-26008 | 1A AP R FEMUR | 15X | 638 | 400 | 638 | 638 | No change | 15X, not affected |
| WRO-26008 | 1B PA R FEMUR | 15X | 635 | 400 | 635 | 635 | No change | 15X, not affected |
| Use column F if the 6X output is restored and column G if it is left as now. They differ only for WRO-26011. Never use 498 or 533 MU with a restored output: that overdoses by about 3%. |   |   |   |   |   |   |   |   |
| At the output of record, the planned MU for WRO-26003, 26005 and 26007, and for WRO-25097 with its wedges corrected, are within the PP-14 action levels. WRO-26003 and WRO-25097 are so close to the 3% level that, if the output is left as now, they are held unless Mr. Miller and Dr. Moore accept the … |   |   |   |   |   |   |   |   |
| REFERENCE ONLY. NOT FOR TREATMENT. Planning system 6X fields scaled to the present output |   |   |   |   |   |   |   |   |
| Chart | Field | Beam | Planned MU | Planned cGy | Scaled MU |   |   |   |
| WRO-25097 | 1A MED TANG | 6X | 147 | 103 | 151 |   |   |   |
| WRO-25097 | 1B LAT TANG | 6X | 191 | 97 | 197 |   |   |   |
| WRO-25097 | 2A RAO SCV | 6X | 195 | 200 | 201 |   |   |   |
| WRO-25121 | 1A ARC1 CW | 6X | 341 | 127.6 | 351 |   |   |   |
| WRO-25121 | 1B ARC2 CCW | 6X | 327 | 122.4 | 337 |   |   |   |
| WRO-26003 | 1A RLAT BRAIN | 6X | 161 | 150 | 166 |   |   |   |
| WRO-26003 | 1B LLAT BRAIN | 6X | 160 | 150 | 165 |   |   |   |
| WRO-26005 | 1B PA LSPINE | 6X | 209 | 180 | 215 |   |   |   |
| WRO-26007 | 1A AP RUL | 6X | 93 | 80 | 96 |   |   |   |
| WRO-26007 | 1B PA RUL | 6X | 75 | 60 | 77 |   |   |   |
| WRO-26007 | 1C RPO RUL | 6X | 74 | 60 | 76 |   |   |   |
| Planned MU x 1.030, the MU that would give the planned dose at the present 6X output. I do not support these for Tuesday. They would apply only if the output stays as it is, a field is found outside PP-14, and the physicist and treating physician order the change in writing. |   |   |   |   |   |   |   |   |

**Sheet: Delivered dose**

| Dose delivered to the prescription point through January 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MU are summed from the treatment history (sheet RV history) and multiplied by the cGy/MU that applied on those dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Point | Field | Period | From | To | Wedge | Fractions | MU delivered | cGy/MU | Dose, cGy | Total to date, cGy | Prescribed to date, cGy | Comment |
| WRO-25104 | Isocenter | 1A | All | 2025-12-18 | 2026-01-14 | None | 17 | 1479 | 0.9974 | 1475.09 |   |   |   |
| WRO-25104 | Isocenter | 1B | All | 2025-12-18 | 2026-01-14 | W45 | 17 | 1870 | 0.4226 | 790.208 |   |   |   |
| WRO-25104 | Isocenter | 1C | All | 2025-12-18 | 2026-01-14 | W45 | 17 | 1870 | 0.425 | 794.757 |   |   |   |
| WRO-25104 | Isocenter |   | Total |   |   |   | 17 |   |   |   | 3060.06 | 3060 | 1/6: field 1B held at 71 MU, completed with 39 MU. No treatment recorded 1/8. |
| WRO-25097 | BREAST | 1A | 1-9: before 12/27 output change | 2025-12-15 | 2025-12-26 | W15 | 9 | 1323 | 0.7038 | 931.152 |   |   |   |
| WRO-25097 | BREAST | 1B | 1-9: before 12/27 output change | 2025-12-15 | 2025-12-26 | W30 | 9 | 1719 | 0.5086 | 874.335 |   |   |   |
| WRO-25097 | BREAST | 1A | 10-13: after output change | 2025-12-29 | 2026-01-02 | W15 | 4 | 588 | 0.683 | 401.601 |   |   |   |
| WRO-25097 | BREAST | 1B | 10-13: after output change | 2025-12-29 | 2026-01-02 | W30 | 4 | 764 | 0.4936 | 377.096 |   |   |   |
| WRO-25097 | BREAST | 1A | 14-21: wedges exchanged | 2026-01-05 | 2026-01-14 | W30 | 8 | 1176 | 0.5195 | 610.893 |   |   |   |
| WRO-25097 | BREAST | 1B | 14-21: wedges exchanged | 2026-01-05 | 2026-01-14 | W15 | 8 | 1528 | 0.649 | 991.612 |   |   |   |
| WRO-25097 | BREAST |   | Total |   |   |   | 21 |   |   |   | 4186.69 | 4200 | Point total only. The distribution was altered for fractions 14 to 21: see sheet 25097 wedges. |
| WRO-25097 | SCV\_3CM | 2A | 1-9: before 12/27 output change | 2025-12-15 | 2025-12-26 | None | 9 | 1755 | 1.0353 | 1816.92 |   |   |   |
| WRO-25097 | SCV\_3CM | 2A | 10-21: after output change | 2025-12-29 | 2026-01-14 | None | 12 | 2340 | 1.0047 | 2350.89 |   |   |   |
| WRO-25097 | SCV\_3CM |   | Total |   |   |   | 21 |   |   |   | 4167.81 | 4200 |   |
| WRO-26003 | Midline | 1A | All | 2026-01-06 | 2026-01-14 | None | 7 | 1127 | 0.9072 | 1022.44 |   |   |   |
| WRO-26003 | Midline | 1B | All | 2026-01-06 | 2026-01-14 | None | 7 | 1120 | 0.9094 | 1018.5 |   |   |   |
| WRO-26003 | Midline |   | Total |   |   |   | 7 |   |   |   | 2040.95 | 2100 |   |
| WRO-26011 | 6.0 cm depth | 1A | All | 2026-01-13 | 2026-01-14 | None | 2 | 890 | 0.8037 | 715.306 |   |   |   |
| WRO-26011 | 6.0 cm depth |   | Total |   |   |   | 2 |   |   |   | 715.306 | 800 |   |
| WRO-25121 | PROS\_REF | 1A | All (ESTIMATE, not a calculation) | 2026-01-05 | 2026-01-14 | None | 8 | 2728 | 0.3633 | 991.13 |   |   |   |
| WRO-25121 | PROS\_REF | 1B | All (ESTIMATE, not a calculation) | 2026-01-05 | 2026-01-14 | None | 8 | 2616 | 0.3634 | 950.74 |   |   |   |
| WRO-25121 | PROS\_REF |   | Total |   |   |   | 8 |   |   |   | 1941.87 | 2000 | Estimate: planned dose less the 2.9% output difference. Assumes the plan calculation is correct. |
| Daily output variation (within 0.5% of baseline in this period) is not applied. Prescribed to date = fractions delivered x prescribed dose per fraction. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 25097 wedges**

| WRO-25097: effect of the exchanged wedges away from the BREAST point (estimate) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Dose = dose at the BREAST point x TMR ratio x inverse square ratio, along the line joining the two tangent entry points, present 6X output. |   |   |   |   |   |   |   |   |   |
| Location | Beam | Depth, cm | Density scale | Depth, density corr. | Distance, cm | TMR | Dose, wedges as planned | Dose, wedges as now in R&amp;V | Dose, approved plan (6X at planning ref.) |
| 3 cm from medial skin | 1A medial | 3 | 0.9451 | 2.8354 | 92.9 | 0.9743 | 129.239 | 98.2954 | 133.145 |
| 3 cm from medial skin | 1B lateral | 13.4 | 0.9451 | 12.6646 | 107 | 0.7158 | 70.9011 | 93.2209 | 73.0441 |
| 3 cm from medial skin, total |   |   |   |   |   |   | 200.14 | 191.516 | 206.189 |
| BREAST point | 1A medial | 8.4 | 0.9405 | 7.9 | 98.3 | 0.8474 | 100.4 | 76.3616 | 103.435 |
| BREAST point | 1B lateral | 8 | 0.95 | 7.6 | 101.6 | 0.8581 | 94.274 | 123.951 | 97.1234 |
| BREAST point, total |   |   |   |   |   |   | 194.674 | 200.313 | 200.558 |
| 3 cm from lateral skin | 1A medial | 13.4 | 0.9451 | 12.6646 | 103.3 | 0.7125 | 76.4346 | 58.134 | 78.7448 |
| 3 cm from lateral skin | 1B lateral | 3 | 0.9451 | 2.8354 | 96.6 | 0.9747 | 118.46 | 155.751 | 122.04 |
| 3 cm from lateral skin, total |   |   |   |   |   |   | 194.894 | 213.885 | 200.785 |
| Location | Change from correct wedges, same output, % | Change from approved plan, % |   |   |   |   |   |   |   |
| 3 cm from medial skin | -4.3089 | -7.1163 |   |   |   |   |   |   |   |
| BREAST point | 2.8966 | -0.1223 |   |   |   |   |   |   |   |
| 3 cm from lateral skin | 9.744 | 6.5243 |   |   |   |   |   |   |   |
| Sp and off-axis ratio are held at their BREAST point values, so treat these as good to a percent or two. The near-normal total at the BREAST point hides a tilt from medial to lateral. The planning system should calculate fractions 14 to 21 as treated. The approved plan column is this same … |   |   |   |   |   |   |   |   |   |

**Sheet: Record checks**

| Prescription, plan report, and record and verify (R&amp;V) compared |   |   |   |   |
|---|---|---|---|---|
| Chart | Item | Prescription and plan | R&amp;V and history | Finding |
| WRO-25104 | 1A PA PELVIS | 15X, 87 MU, jaws 8.5/8.5/9/8, no wedge, SSD 91.2 | 15X, 87 MU, jaws 8.5/8.5/9/8, no wedge, SSD 91.2 | Agrees |
| WRO-25104 | 1B RLAT PELVIS | 15X, 110 MU, jaws 8.5/8/6.5/6, W45, SSD 81.6 | 15X, 110 MU, jaws 8.5/8/6.5/6, W45, SSD 81.6 | Agrees |
| WRO-25104 | 1C LLAT PELVIS | 15X, 110 MU, jaws 8.5/8/6/6.5, W45, SSD 81.9 | 15X, 110 MU, jaws 8.5/8/6/6.5, W45, SSD 81.9 | Agrees |
| WRO-25097 | 1A MED TANG | 6X, 147 MU, jaws 1.5/9.5/17/0, W15, SSD 89.9 | 6X, 147 MU, jaws 1.5/9.5/17/0, W30, SSD 90.6 | WEDGE DIFFERS |
| WRO-25097 | 1B LAT TANG | 6X, 191 MU, jaws 9.5/1.5/17/0, W30, SSD 93.6 | 6X, 191 MU, jaws 9.5/1.5/17/0, W15, SSD 92.9 | WEDGE DIFFERS |
| WRO-25097 | 2A RAO SCV | 6X, 195 MU, jaws 8/8.5/0/9.5, no wedge, SSD 97 | 6X, 195 MU, jaws 8/8.5/0/9.5, no wedge, SSD 97.2 | Agrees |
| WRO-26003 | 1A RLAT BRAIN | 6X, 161 MU, jaws 9.5/9.5/11/10.5, no wedge, SSD 92.4 | 6X, 161 MU, jaws 9.5/9.5/11/10.5, no wedge, SSD 92.4 | Agrees |
| WRO-26003 | 1B LLAT BRAIN | 6X, 160 MU, jaws 9.5/9.5/11/10.5, no wedge, SSD 92.5 | 6X, 160 MU, jaws 9.5/9.5/11/10.5, no wedge, SSD 92.5 | Agrees |
| WRO-26011 | 1A PA TSPINE | 6X, 445 MU, jaws 4/4/7/7, no wedge, SSD 100 | 6X, 445 MU, jaws 4/4/7/7, no wedge, SSD 100.0 | Agrees |
| WRO-26005 | 1A AP LSPINE | 15X, 138 MU, jaws 4.5/4.5/7.5/7, no wedge, SSD 86.8 | 15X, 138 MU, jaws 4.5/4.5/7.5/7, no wedge, SSD 86.8 | Agrees |
| WRO-26005 | 1B PA LSPINE | 6X, 209 MU, jaws 4.5/4.5/7.5/7, no wedge, SSD 92.2 | 6X, 209 MU, jaws 4.5/4.5/7.5/7, no wedge, SSD 92.2 | Agrees |
| WRO-26007 | 1A AP RUL | 6X, 93 MU, jaws 3.5/3.5/3.5/3.5, no wedge, SSD 90.6 | 6X, 93 MU, jaws 3.5/3.5/3.5/3.5, no wedge, SSD 90.6 | Agrees |
| WRO-26007 | 1B PA RUL | 6X, 75 MU, jaws 3.5/3.5/3.5/3.5, no wedge, SSD 87.3 | 6X, 75 MU, jaws 3.5/3.5/3.5/3.5, no wedge, SSD 87.3 | Agrees |
| WRO-26007 | 1C RPO RUL | 6X, 74 MU, jaws 3.5/3/3.5/3.5, no wedge, SSD 86.1 | 6X, 74 MU, jaws 3.5/3/3.5/3.5, no wedge, SSD 86.1 | Agrees |
| WRO-26008 | 1A AP R FEMUR | 15X, 638 MU, jaws 18/17.5/6/6, no wedge, SSD 120 | 15X, 638 MU, jaws 18/17.5/6/6, no wedge, SSD 120.0 | Agrees |
| WRO-26008 | 1B PA R FEMUR | 15X, 635 MU, jaws 18/17.5/6/6, no wedge, SSD 120.2 | 15X, 635 MU, jaws 18/17.5/6/6, no wedge, SSD 120.2 | Agrees |
| WRO-25121 | 1A, 1B | 341 and 327 MU, jaws 6.2/5.8/5.5/5.3 and 5.9/6.1/5.5/5.3 | 341 and 327 MU, jaws 6.2/5.8/5.5/5.3 and 5.9/6.1/5.5/5.3 | Agrees |
| WRO-26009 | 1A L PREAURIC E9 | 9 MeV, 10x10 applicator, 5x5 insert, SSD 110, 311 MU (hand sheet) | 9E, CONE10, SSD 110, 311 MU. Insert is not recorded, so R&amp;V would not catch a wrong or missing one. | INSERT NOT RECORDED |
| Chart | Item | Prescription | Plan or hand sheet, and history | Finding |
| WRO-25104 | Dose, energy, fractions | 180 x 25 = 4500 | 180 x 25, 15X. 17 fractions recorded. | Agrees |
| WRO-25097 | Dose, energy, fractions | 200 x 25 = 5000 | 200 x 25, 6X. 21 fractions recorded. | Agrees |
| WRO-25121 | Dose, energy, fractions | 250 x 28 = 7000, 95% of PTV70 to 98% | 250 x 28, 6X VMAT. 8 fractions recorded. | Agrees |
| WRO-26003 | Dose, energy, fractions | 300 x 10 = 3000 | 300 x 10, 6X. 7 fractions recorded. | Agrees |
| WRO-26011 | Dose, energy, fractions | 400 x 5 = 2000 at 6.0 cm | 400 x 5, 6X. 2 fractions recorded. | Agrees |
| WRO-26005 | Dose, energy, fractions | 300 x 10 = 3000 | 300 x 10, 15X and 6X. Not started. | Agrees |
| WRO-26007 | Dose, energy, fractions | 200 x 30 = 6000 | 200 x 30, 6X. Not started. | Agrees |
| WRO-26008 | Dose, energy, fractions | 800 x 1 = 800 | 800 x 1, 15X. Not started. | Agrees |
| WRO-26009 | Dose, energy, fractions | 250 x 20 = 5000 to the 90% isodose line | 250 x 20. Sheet calculates to 100%. Not started. | 90% OMITTED |
| WRO-25097 wedges: R&amp;V shows both tangent entries last modified January 3, 2026, 10:57 (FG). The history shows W15 medial and W30 lateral for fractions 1 to 13 (through January 2) and W30 medial and W15 lateral for fractions 14 to 21 (January 5 to 14). No revised plan or prescription was … |   |   |   |   |
| WRO-25097 SSD: the plan report gives SSD to the calculation point plane and R&amp;V gives SSD on the central axis, so these differ by 0.2 to 0.7 cm. This is expected for points off the axis and is not counted as a discrepancy. |   |   |   |   |
| Scheduled MU equal delivered MU for every fraction in the history (WRO-25104 field 1B on January 6 in two parts, 71 + 39 = 110). |   |   |   |   |
| WRO-25121 patient-specific QA: the diode array was calibrated on Linac 1 at 17:52 on January 2 with the dose assigned from the planning system. That makes the array read "correct" at whatever the machine output was, so the 99.1% pass checks the shape of the dose and not its absolute level. |   |   |   |   |
| WRO-26009 insert: 365 MU depends on the 5 x 5 insert (factor 0.970, effective SSD 75.8 cm). Have a second person check the insert and SSD 110 at the machine before the first beam. |   |   |   |   |

**Sheet: Basis**

| Method, assumptions and items not enclosed |   |   |
|---|---|---|
| No. | Topic | Statement |
| 1 | Method | AAPM TG-71, at the plan calculation point, PP-14 action levels. Percent difference = (independent - planned) / planned x 100 for the MU in R&amp;V on January 14. |
| 2 | Machine output | Current annual calibration record. 6X: 1.000 cGy/MU at 100 cm from the source (SSD 90 setup). 15X: 1.001 cGy/MU at SSD 100, d = 3.0 cm. 9 MeV: 1.000 cGy/MU at SSD 100. |
| 3 | Assumption: output after service | Outputs after the January 15 and 16 service are taken to be those of the calibration record. They must be confirmed before the first beam on January 20. |
| 4 | Assumption: depth | Photon TMR at the density corrected depth from the plan reports. For WRO-26011 no CT exists, so 6.0 cm is taken as water equivalent and has not been verified. |
| 5 | Assumption: wedge factor | Wedge factors measured at 10 cm depth are used at all depths. Effect at the depths here is expected to be 1% or less. |
| 6 | Assumption: extended distance | WRO-26008: inverse square and the 100 cm scatter factors are used at 127.6 cm. There are no measured data at that distance in the data book. |
| 7 | Limitation: lung | WRO-26007: no correction for loss of lateral scatter in lung. The method reads high for small fields in lung, about 4% against the planning system here at equal output. With the 6X output restored the composite reads +4.2% (largest field +4.8%). PP-14 allows 5% composite and 7% per field. |
| 8 | Limitation: couch | The plans state "Couch structure: not included" and the data book has no couch transmission. I applied none. Posterior fields (25104 1A, 26005 1B, 26007 1B and 1C, 26008 1B, 26011 1A, and parts of both 25121 arcs) will deliver somewhat less than shown. This should be measured. |
| 9 | Not enclosed: 25121 | Control point listing or DICOM RT plan export, and contour or depth data (CT and structure set, or depth against gantry angle). Both are needed: without them no independent MU verification is possible. Requested by close of business Friday, January 16. The alternative is a chamber measurement of … |
| 10 | Not enclosed: 6X | Any record that the planning system reference for 6X was changed from SSD 100 on or after December 27. I assumed it was not. |
| 11 | Not enclosed: 25097 | Any signed plan revision that exchanges the wedges. I assumed there is none and that the approved plan of December 11, 2025 governs. |
| 12 | Not enclosed: 26009 | A measured output for this insert at SSD 110. The data book effective SSD was used, so the 365 MU rests on it. |
| 13 | Not enclosed: PP-17 | The patient-specific measurement procedure. PP-14 section 1 refers VMAT measurement to it. The QA report was read against PP-14 and the report alone. Mr. Miller should confirm that the chamber check on WRO-25121 meets PP-17. |
| 14 | Other patients | The 6X difference applies to every 6X patient treated from December 29, 2025, including any who finished before January 14 and are not among these nine. |
| Sheets beginning with "D" are copies of the data book tables. "RV history" is the treatment history as received. |   |   |

**Sheet: Lookups**

| Table look-ups: linear interpolation in Data Book Rev 7 (bilinear for two-way tables) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row shows the bracketing table values, so every factor can be checked by hand against the data sheets that follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| TMR, 6X |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Field | side | depth | Lower side | Upper side | Lower depth | Upper depth | Low y, low x | Low y, high x | High y, low x | High y, high x | Result |
| WRO-25097 | 1A | 11.0096 | 7.9 | 10 | 12 | 7 | 8 | 0.87 | 0.877 | 0.84 | 0.849 | 0.8474 |
| WRO-25097 | 1B | 11.4808 | 7.6 | 10 | 12 | 7 | 8 | 0.87 | 0.877 | 0.84 | 0.849 | 0.8581 |
| WRO-25097 | 1A | 11.0096 | 7.9 | 10 | 12 | 7 | 8 | 0.87 | 0.877 | 0.84 | 0.849 | 0.8474 |
| WRO-25097 | 1B | 11.4808 | 7.6 | 10 | 12 | 7 | 8 | 0.87 | 0.877 | 0.84 | 0.849 | 0.8581 |
| WRO-25097 | 2A | 11 | 2.9 | 10 | 12 | 2 | 3 | 0.991 | 0.991 | 0.97 | 0.972 | 0.973 |
| WRO-26003 | 1A | 16.8 | 7.8 | 15 | 18 | 7 | 8 | 0.885 | 0.891 | 0.859 | 0.867 | 0.8688 |
| WRO-26003 | 1B | 16.7 | 7.7 | 15 | 18 | 7 | 8 | 0.885 | 0.891 | 0.859 | 0.867 | 0.871 |
| WRO-26011 | 1A | 10.7927 | 6 | 10 | 12 | 6 | 7 | 0.898 | 0.903 | 0.87 | 0.877 | 0.9 |
| WRO-26005 | 1B | 11.1064 | 8.3 | 10 | 12 | 8 | 9 | 0.84 | 0.849 | 0.811 | 0.821 | 0.8364 |
| WRO-26007 | 1A | 5.9 | 5.3 | 5 | 6 | 5 | 6 | 0.908 | 0.912 | 0.876 | 0.882 | 0.9025 |
| WRO-26007 | 1B | 5.9 | 7.4 | 5 | 6 | 7 | 8 | 0.841 | 0.849 | 0.806 | 0.815 | 0.8346 |
| WRO-26007 | 1C | 5.6 | 6.6 | 5 | 6 | 6 | 7 | 0.876 | 0.882 | 0.841 | 0.849 | 0.8593 |
| TMR, 15X |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Field | side | depth | Lower side | Upper side | Lower depth | Upper depth | Low y, low x | Low y, high x | High y, low x | High y, high x | Result |
| WRO-25104 | 1A | 14.9 | 8.6 | 12 | 15 | 8 | 9 | 0.923 | 0.926 | 0.902 | 0.907 | 0.9145 |
| WRO-25104 | 1B | 12.6 | 18.1 | 12 | 15 | 18 | 19 | 0.705 | 0.716 | 0.685 | 0.697 | 0.7052 |
| WRO-25104 | 1C | 12.6 | 17.9 | 12 | 15 | 17 | 18 | 0.726 | 0.736 | 0.705 | 0.716 | 0.7093 |
| WRO-26005 | 1A | 11.1064 | 13 | 10 | 12 | 13 | 14 | 0.806 | 0.814 | 0.783 | 0.791 | 0.8104 |
| WRO-26008 | 1A | 19.3952 | 7.4 | 18 | 20 | 7 | 8 | 0.948 | 0.949 | 0.929 | 0.931 | 0.9414 |
| WRO-26008 | 1B | 19.3952 | 7.3 | 18 | 20 | 7 | 8 | 0.948 | 0.949 | 0.929 | 0.931 | 0.9432 |
| Sc: jaw equivalent square |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Field | side | Column | Lower side | Upper side | Value at lower | Value at upper | Result |   |   |   |   |
| WRO-25104 | 1A | 17 | 15X Sc | 15 | 18 | 1.015 | 1.021 | 1.019 |   |   |   |   |
| WRO-25104 | 1B | 14.2241 | 15X Sc | 12 | 15 | 1.007 | 1.015 | 1.0129 |   |   |   |   |
| WRO-25104 | 1C | 14.2241 | 15X Sc | 12 | 15 | 1.007 | 1.015 | 1.0129 |   |   |   |   |
| WRO-25097 | 1A | 13.3571 | 6X Sc | 12 | 15 | 1.007 | 1.016 | 1.0111 |   |   |   |   |
| WRO-25097 | 1B | 13.3571 | 6X Sc | 12 | 15 | 1.007 | 1.016 | 1.0111 |   |   |   |   |
| WRO-25097 | 1A | 13.3571 | 6X Sc | 12 | 15 | 1.007 | 1.016 | 1.0111 |   |   |   |   |
| WRO-25097 | 1B | 13.3571 | 6X Sc | 12 | 15 | 1.007 | 1.016 | 1.0111 |   |   |   |   |
| WRO-25097 | 2A | 12.0577 | 6X Sc | 12 | 15 | 1.007 | 1.016 | 1.0072 |   |   |   |   |
| WRO-26003 | 1A | 20.1728 | 6X Sc | 20 | 25 | 1.025 | 1.031 | 1.0252 |   |   |   |   |
| WRO-26003 | 1B | 20.1728 | 6X Sc | 20 | 25 | 1.025 | 1.031 | 1.0252 |   |   |   |   |
| WRO-26011 | 1A | 10.1818 | 6X Sc | 10 | 12 | 1 | 1.007 | 1.0006 |   |   |   |   |
| WRO-26005 | 1A | 11.1064 | 15X Sc | 10 | 12 | 1 | 1.007 | 1.0039 |   |   |   |   |
| WRO-26005 | 1B | 11.1064 | 6X Sc | 10 | 12 | 1 | 1.007 | 1.0039 |   |   |   |   |
| WRO-26007 | 1A | 7 | 6X Sc | 7 | 8 | 0.985 | 0.991 | 0.985 |   |   |   |   |
| WRO-26007 | 1B | 7 | 6X Sc | 7 | 8 | 0.985 | 0.991 | 0.985 |   |   |   |   |
| WRO-26007 | 1C | 6.7407 | 6X Sc | 6 | 7 | 0.978 | 0.985 | 0.9832 |   |   |   |   |
| WRO-26008 | 1A | 17.9368 | 15X Sc | 15 | 18 | 1.015 | 1.021 | 1.0209 |   |   |   |   |
| WRO-26008 | 1B | 17.9368 | 15X Sc | 15 | 18 | 1.015 | 1.021 | 1.0209 |   |   |   |   |
| Sp: equivalent square at the point |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart | Field | side | Column | Lower side | Upper side | Value at lower | Value at upper | Result |   |   |   |   |
| WRO-25104 | 1A | 14.9 | 15X Sp | 12 | 15 | 1.004 | 1.008 | 1.0079 |   |   |   |   |
| WRO-25104 | 1B | 12.6 | 15X Sp | 12 | 15 | 1.004 | 1.008 | 1.0048 |   |   |   |   |
| WRO-25104 | 1C | 12.6 | 15X Sp | 12 | 15 | 1.004 | 1.008 | 1.0048 |   |   |   |   |
| WRO-25097 | 1A | 11.0096 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0035 |   |   |   |   |
| WRO-25097 | 1B | 11.4808 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0052 |   |   |   |   |
| WRO-25097 | 1A | 11.0096 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0035 |   |   |   |   |
| WRO-25097 | 1B | 11.4808 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0052 |   |   |   |   |
| WRO-25097 | 2A | 11 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0035 |   |   |   |   |
| WRO-26003 | 1A | 16.8 | 6X Sp | 15 | 18 | 1.015 | 1.021 | 1.0186 |   |   |   |   |
| WRO-26003 | 1B | 16.7 | 6X Sp | 15 | 18 | 1.015 | 1.021 | 1.0184 |   |   |   |   |
| WRO-26011 | 1A | 10.7927 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0028 |   |   |   |   |
| WRO-26005 | 1A | 11.1064 | 15X Sp | 10 | 12 | 1 | 1.004 | 1.0022 |   |   |   |   |
| WRO-26005 | 1B | 11.1064 | 6X Sp | 10 | 12 | 1 | 1.007 | 1.0039 |   |   |   |   |
| WRO-26007 | 1A | 5.9 | 6X Sp | 5 | 6 | 0.971 | 0.979 | 0.9782 |   |   |   |   |

… (35 more rows in the original file)

**Sheet: D TMR 6X**

| TMR, 6X, SCD 100 cm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Normalized at d = 1.5 cm. Water tank, CC13, August 2021. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth (cm) / Square field side (cm) | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 1.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 0.988 | 0.989 | 0.989 | 0.99 | 0.99 | 0.99 | 0.991 | 0.991 | 0.992 | 0.992 | 0.992 | 0.993 | 0.993 | 0.993 | 0.993 |
| 3 | 0.962 | 0.964 | 0.966 | 0.967 | 0.968 | 0.969 | 0.97 | 0.972 | 0.974 | 0.975 | 0.976 | 0.977 | 0.978 | 0.979 | 0.979 |
| 4 | 0.933 | 0.937 | 0.94 | 0.942 | 0.945 | 0.946 | 0.948 | 0.951 | 0.954 | 0.956 | 0.957 | 0.96 | 0.962 | 0.963 | 0.964 |
| 5 | 0.902 | 0.908 | 0.912 | 0.916 | 0.919 | 0.922 | 0.924 | 0.928 | 0.933 | 0.936 | 0.938 | 0.942 | 0.944 | 0.946 | 0.948 |
| 6 | 0.868 | 0.876 | 0.882 | 0.887 | 0.891 | 0.895 | 0.898 | 0.903 | 0.91 | 0.915 | 0.917 | 0.922 | 0.926 | 0.928 | 0.931 |
| 7 | 0.832 | 0.841 | 0.849 | 0.856 | 0.861 | 0.866 | 0.87 | 0.877 | 0.885 | 0.891 | 0.894 | 0.901 | 0.906 | 0.909 | 0.912 |
| 8 | 0.794 | 0.806 | 0.815 | 0.823 | 0.83 | 0.835 | 0.84 | 0.849 | 0.859 | 0.867 | 0.871 | 0.879 | 0.885 | 0.889 | 0.892 |
| 9 | 0.757 | 0.771 | 0.782 | 0.791 | 0.798 | 0.805 | 0.811 | 0.821 | 0.833 | 0.842 | 0.847 | 0.856 | 0.863 | 0.868 | 0.872 |
| 10 | 0.722 | 0.737 | 0.749 | 0.759 | 0.768 | 0.775 | 0.782 | 0.793 | 0.807 | 0.818 | 0.823 | 0.834 | 0.841 | 0.847 | 0.852 |
| 11 | 0.689 | 0.705 | 0.718 | 0.729 | 0.738 | 0.746 | 0.753 | 0.766 | 0.781 | 0.793 | 0.799 | 0.81 | 0.819 | 0.826 | 0.831 |
| 12 | 0.656 | 0.673 | 0.687 | 0.698 | 0.708 | 0.717 | 0.724 | 0.738 | 0.754 | 0.767 | 0.774 | 0.787 | 0.796 | 0.804 | 0.81 |
| 13 | 0.625 | 0.642 | 0.656 | 0.668 | 0.678 | 0.688 | 0.696 | 0.71 | 0.728 | 0.742 | 0.749 | 0.763 | 0.773 | 0.781 | 0.788 |
| 14 | 0.595 | 0.613 | 0.627 | 0.639 | 0.65 | 0.659 | 0.668 | 0.683 | 0.702 | 0.716 | 0.724 | 0.739 | 0.75 | 0.759 | 0.766 |
| 15 | 0.567 | 0.585 | 0.599 | 0.612 | 0.623 | 0.632 | 0.641 | 0.657 | 0.676 | 0.692 | 0.7 | 0.716 | 0.728 | 0.738 | 0.745 |
| 16 | 0.54 | 0.558 | 0.573 | 0.585 | 0.596 | 0.606 | 0.615 | 0.632 | 0.652 | 0.668 | 0.677 | 0.694 | 0.706 | 0.716 | 0.725 |
| 17 | 0.515 | 0.533 | 0.547 | 0.56 | 0.571 | 0.581 | 0.59 | 0.607 | 0.628 | 0.645 | 0.654 | 0.671 | 0.685 | 0.696 | 0.704 |
| 18 | 0.491 | 0.508 | 0.523 | 0.536 | 0.547 | 0.557 | 0.566 | 0.583 | 0.605 | 0.622 | 0.631 | 0.65 | 0.664 | 0.675 | 0.685 |
| 19 | 0.468 | 0.485 | 0.5 | 0.512 | 0.524 | 0.534 | 0.543 | 0.56 | 0.582 | 0.6 | 0.609 | 0.628 | 0.643 | 0.655 | 0.665 |
| 20 | 0.446 | 0.463 | 0.477 | 0.49 | 0.501 | 0.512 | 0.521 | 0.538 | 0.56 | 0.578 | 0.588 | 0.608 | 0.623 | 0.636 | 0.646 |
| 21 | 0.425 | 0.442 | 0.456 | 0.469 | 0.48 | 0.49 | 0.5 | 0.517 | 0.539 | 0.557 | 0.567 | 0.588 | 0.603 | 0.616 | 0.627 |
| 22 | 0.405 | 0.422 | 0.436 | 0.449 | 0.46 | 0.47 | 0.479 | 0.497 | 0.519 | 0.537 | 0.547 | 0.568 | 0.584 | 0.598 | 0.609 |
| 23 | 0.386 | 0.403 | 0.417 | 0.429 | 0.44 | 0.451 | 0.46 | 0.477 | 0.499 | 0.517 | 0.528 | 0.549 | 0.565 | 0.579 | 0.591 |
| 24 | 0.368 | 0.384 | 0.398 | 0.411 | 0.422 | 0.432 | 0.441 | 0.458 | 0.48 | 0.498 | 0.509 | 0.53 | 0.547 | 0.561 | 0.573 |
| 25 | 0.351 | 0.367 | 0.381 | 0.393 | 0.404 | 0.414 | 0.423 | 0.44 | 0.462 | 0.48 | 0.49 | 0.511 | 0.529 | 0.543 | 0.556 |
| 26 | 0.335 | 0.35 | 0.364 | 0.376 | 0.387 | 0.397 | 0.406 | 0.422 | 0.444 | 0.462 | 0.472 | 0.494 | 0.511 | 0.526 | 0.539 |
| 27 | 0.319 | 0.335 | 0.348 | 0.36 | 0.37 | 0.38 | 0.389 | 0.405 | 0.426 | 0.444 | 0.454 | 0.476 | 0.494 | 0.51 | 0.523 |
| 28 | 0.304 | 0.32 | 0.333 | 0.344 | 0.355 | 0.364 | 0.373 | 0.389 | 0.41 | 0.427 | 0.438 | 0.459 | 0.478 | 0.493 | 0.507 |
| 29 | 0.29 | 0.305 | 0.318 | 0.33 | 0.34 | 0.349 | 0.358 | 0.373 | 0.394 | 0.411 | 0.421 | 0.443 | 0.461 | 0.477 | 0.491 |
| 30 | 0.277 | 0.292 | 0.304 | 0.315 | 0.325 | 0.335 | 0.343 | 0.358 | 0.378 | 0.395 | 0.405 | 0.427 | 0.445 | 0.462 | 0.476 |
| Copied cell for cell from Linac 1 Data Book, Revision 7, sheet "TMR 6X". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: D TMR 15X**

| TMR, 15X, SCD 100 cm |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Normalized at d = 3.0 cm. Water tank, CC13, August 2021. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth (cm) / Square field side (cm) | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 | 18 | 20 | 25 | 30 | 35 | 40 |
| 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0.984 | 0.985 | 0.986 | 0.987 | 0.988 | 0.988 | 0.989 | 0.989 | 0.99 | 0.99 | 0.991 | 0.991 | 0.991 | 0.991 | 0.991 |
| 5 | 0.965 | 0.968 | 0.97 | 0.972 | 0.973 | 0.974 | 0.975 | 0.976 | 0.978 | 0.979 | 0.979 | 0.98 | 0.98 | 0.981 | 0.981 |
| 6 | 0.942 | 0.947 | 0.951 | 0.953 | 0.956 | 0.957 | 0.959 | 0.961 | 0.963 | 0.964 | 0.965 | 0.966 | 0.967 | 0.968 | 0.969 |
| 7 | 0.917 | 0.924 | 0.929 | 0.932 | 0.935 | 0.938 | 0.94 | 0.942 | 0.945 | 0.948 | 0.949 | 0.951 | 0.952 | 0.954 | 0.955 |
| 8 | 0.89 | 0.898 | 0.905 | 0.91 | 0.913 | 0.917 | 0.919 | 0.923 | 0.926 | 0.929 | 0.931 | 0.934 | 0.936 | 0.938 | 0.939 |
| 9 | 0.862 | 0.872 | 0.88 | 0.886 | 0.891 | 0.895 | 0.898 | 0.902 | 0.907 | 0.91 | 0.912 | 0.916 | 0.919 | 0.921 | 0.923 |
| 10 | 0.835 | 0.847 | 0.856 | 0.863 | 0.868 | 0.873 | 0.876 | 0.881 | 0.887 | 0.891 | 0.893 | 0.898 | 0.901 | 0.904 | 0.906 |
| 11 | 0.808 | 0.821 | 0.831 | 0.839 | 0.845 | 0.85 | 0.854 | 0.86 | 0.866 | 0.871 | 0.873 | 0.878 | 0.882 | 0.885 | 0.888 |
| 12 | 0.781 | 0.795 | 0.806 | 0.814 | 0.821 | 0.826 | 0.83 | 0.837 | 0.844 | 0.849 | 0.852 | 0.858 | 0.862 | 0.866 | 0.868 |
| 13 | 0.754 | 0.769 | 0.78 | 0.789 | 0.796 | 0.802 | 0.806 | 0.814 | 0.821 | 0.827 | 0.83 | 0.837 | 0.841 | 0.845 | 0.848 |
| 14 | 0.727 | 0.743 | 0.755 | 0.764 | 0.772 | 0.778 | 0.783 | 0.791 | 0.799 | 0.805 | 0.809 | 0.816 | 0.821 | 0.825 | 0.828 |
| 15 | 0.702 | 0.718 | 0.731 | 0.74 | 0.748 | 0.755 | 0.76 | 0.768 | 0.778 | 0.784 | 0.788 | 0.795 | 0.801 | 0.806 | 0.809 |
| 16 | 0.678 | 0.695 | 0.707 | 0.717 | 0.726 | 0.732 | 0.738 | 0.747 | 0.757 | 0.764 | 0.768 | 0.776 | 0.782 | 0.787 | 0.791 |
| 17 | 0.655 | 0.672 | 0.685 | 0.695 | 0.704 | 0.711 | 0.717 | 0.726 | 0.736 | 0.744 | 0.748 | 0.757 | 0.764 | 0.77 | 0.774 |
| 18 | 0.632 | 0.649 | 0.663 | 0.673 | 0.682 | 0.689 | 0.695 | 0.705 | 0.716 | 0.725 | 0.729 | 0.739 | 0.746 | 0.752 | 0.757 |
| 19 | 0.611 | 0.628 | 0.641 | 0.652 | 0.661 | 0.669 | 0.675 | 0.685 | 0.697 | 0.705 | 0.71 | 0.721 | 0.729 | 0.735 | 0.741 |
| 20 | 0.59 | 0.607 | 0.621 | 0.632 | 0.641 | 0.648 | 0.655 | 0.666 | 0.678 | 0.687 | 0.692 | 0.703 | 0.711 | 0.718 | 0.724 |
| 21 | 0.57 | 0.587 | 0.601 | 0.612 | 0.621 | 0.629 | 0.636 | 0.647 | 0.659 | 0.669 | 0.674 | 0.685 | 0.694 | 0.701 | 0.708 |
| 22 | 0.551 | 0.568 | 0.582 | 0.593 | 0.602 | 0.61 | 0.617 | 0.628 | 0.641 | 0.651 | 0.656 | 0.668 | 0.677 | 0.685 | 0.691 |
| 23 | 0.532 | 0.549 | 0.563 | 0.574 | 0.583 | 0.591 | 0.598 | 0.61 | 0.623 | 0.633 | 0.639 | 0.651 | 0.661 | 0.669 | 0.675 |
| 24 | 0.514 | 0.531 | 0.545 | 0.556 | 0.565 | 0.573 | 0.58 | 0.592 | 0.606 | 0.616 | 0.622 | 0.635 | 0.645 | 0.653 | 0.659 |
| 25 | 0.497 | 0.514 | 0.527 | 0.538 | 0.548 | 0.556 | 0.563 | 0.575 | 0.589 | 0.6 | 0.606 | 0.619 | 0.629 | 0.637 | 0.644 |
| 26 | 0.48 | 0.497 | 0.51 | 0.521 | 0.531 | 0.539 | 0.546 | 0.558 | 0.572 | 0.584 | 0.59 | 0.603 | 0.613 | 0.622 | 0.629 |
| 27 | 0.464 | 0.481 | 0.494 | 0.505 | 0.515 | 0.523 | 0.53 | 0.542 | 0.556 | 0.568 | 0.574 | 0.588 | 0.598 | 0.607 | 0.615 |
| 28 | 0.449 | 0.465 | 0.478 | 0.489 | 0.499 | 0.507 | 0.514 | 0.526 | 0.541 | 0.552 | 0.559 | 0.573 | 0.584 | 0.593 | 0.601 |
| 29 | 0.434 | 0.45 | 0.463 | 0.474 | 0.483 | 0.492 | 0.499 | 0.511 | 0.525 | 0.537 | 0.544 | 0.558 | 0.569 | 0.579 | 0.587 |
| 30 | 0.419 | 0.435 | 0.448 | 0.459 | 0.469 | 0.477 | 0.484 | 0.496 | 0.511 | 0.522 | 0.529 | 0.544 | 0.555 | 0.565 | 0.574 |
| Copied cell for cell from Linac 1 Data Book, Revision 7, sheet "TMR 15X". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (6 more sheets in the original file: D Sc Sp, D Off-axis, D Wedges, D Electron output, D Electron PDD, RV history)

## WRO\_Linac1\_Verification\_Letter.docx

[Open the file](output/WRO_Linac1_Verification_Letter.docx) · Word document, 42 KB

**Gandy Dosimetry Associates, LLC**

Tampa, Florida

January 15, 2026

Agnieszka Moore, M.D., Medical Director  
Withlacoochee Radiation Oncology, P.A., Dade City, Florida

**Re: Independent verification of dose calculations, nine patients, Linac 1**

Dear Dr. Moore:

Five of the nine patients may proceed on Tuesday, January 20; one of the five, the whole brain, only if Mr. Miller clears it by chart number. Three must not be treated until a correction is made: the left breast (wedges), the T-spine (MU) and the preauricular skin (MU). I could not verify the prostate VMAT plan from the enclosures and ask that it be held; I need two items by the close of Friday, January 16, to release it in time. Separately, the 6X output was set about 2.9% low on December 27. Mr. Miller should confirm and settle that, and no one should be treated on Tuesday until he has told Mr. Gomez in writing which outputs are in effect.

**Table 1. Tuesday, January 20**

[TABLE]

\*Composite, my dose against yours at the MU in record and verify (R&V) on January 14. PP-14 levels: photon 3% composite, 5% field; lung 5% and 7%; electron 5%.

##### 6X output

The planning system expects 1.000 cGy/MU at SSD 100, depth 1.5 cm, which is 101.5 cm from the source. On December 27 Mr. Miller measured at SSD 90 and set 1.000 cGy/MU at 100 cm from the source. At that distance the planning system expects 1.030, which is what was found before the adjustment. The measurement was sound and the machine was already correct. Since then every 6X planned field has delivered about 2.9% less than planned. The daily log agrees: the 6X baseline went from 20.42 to 19.82 (-2.9%) that afternoon and, being reset, has read near 100% since. 15X and electrons are not affected.

I recommend restoring the 6X output to the planning system reference (0.673 cGy/MU at SSD 100, depth 10 cm, 10 x 10) and leaving planned MU alone. **Do not restore the output and also raise the MU.** If it is not restored, only WRO-26011 needs different MU (498). WRO-26005 and WRO-26007 may be treated at planned MU either way.

**If the output is restored, treat WRO-26003 and WRO-25097 (wedges corrected) at planned MU. If it is left, hold both**, and WRO-25121, unless you and Mr. Miller accept the difference in writing. At the December 27 output they are inside the 3% level by only 0.2%, 0.3% and 0.1%, less than an output measurement can settle. If the output has fallen as the daily log suggests (99.6% on January 14), all three are past it.

**Independent output check.** Mr. Miller made the December 27 adjustment, so I recommend that someone else also check the 6X output: a second physicist, or mailed dosimeters. Tuesday’s treatments need not wait for the result.

##### Patients who need a correction

**WRO-25097, left breast.** The plan calls for W15 medial and W30 lateral. R&V has had them exchanged since an edit on January 3 under the initials FG, and fractions 14 to 21 were treated that way. The daily log notes an R&V client update that same weekend, so I cannot say how the change came about. The breast point total looks normal only because the two errors offset. Away from that point I estimate that these fractions gave about 7% less than the approved plan 3 cm from the medial skin and 7% more 3 cm from the lateral skin. With the wedges corrected the breast composite is -2.7% now, or +0.3% with the output restored. Once the wedges are corrected, the order is signed and the output notice clears this patient, fraction 22 may be given on Tuesday without waiting for a recalculation. The planning system should calculate fractions 14 to 21 as treated (W30 medial, W15 lateral, output 2.9% low). Please review that, and decide how to give the last three, before fraction 23 on Wednesday.

**WRO-26011, T-spine.** The hand calculation left out the inverse square correction from 100 cm to the prescription point at 106 cm. At the present 6X output, each fraction gave 358 cGy, not 400. Tuesday is the third fraction, the PP-14 limit for an emergency start, so please write this order first. The MU in Table 1 give 400 cGy. If you wish to recover the 85 cGy shortfall over the three remaining fractions, the dose is 428 cGy each: 533 MU at the present output, 517 if restored. That is your decision.

**WRO-26009, preauricular skin.** You prescribed to the 90% line, but the sheet did not divide by 0.90. It also used the nominal 100 cm for the distance correction; the data book effective SSD for this insert is 75.8 cm. At 311 MU the 90% line would receive 213 cGy, not 250. At 365 MU the maximum is 278 cGy per fraction. Without bolus the skin surface receives about 229 cGy (92% of 250), and the first 0.9 cm or so is below 250. Please confirm before the first fraction that you accept this; adding bolus would need a new calculation. Please also confirm that the 5 x 5 cm insert covers the lesion laterally at SSD 110. R&V records the 10 x 10 applicator but not the insert, so it would not catch a wrong one.

##### WRO-25121, prostate VMAT

The control point listing was not printed, so no independent calculation is possible. The QA result (99.1% passing) supports the shape of the dose but not its level: the array was calibrated that evening on Linac 1 to the planning system’s own dose, and no chamber reading was taken. Release needs the 6X output restored, one of the two checks below passed, and then Mr. Miller’s written release:

- **My check of the plan.** I need the DICOM RT plan export and contour or depth data (the CT and structure set, or depth against gantry angle). The export alone is not enough. If K. Reid, CMD, sends both by the close of Friday, January 16, I will report by noon on Monday, January 19. The limit is the PP-14 3% composite.

- **A chamber measurement of both arcs by Mr. Miller,** after the service and before the patient’s Tuesday appointment, with the 6X output restored. It passes if both arcs combined are within 3% of plan, or within the PP-17 limit (not enclosed) if that is tighter.

If neither check is passed in time, or the output is left as it is, the patient stays on hold unless you and Mr. Miller decide in writing to treat.

##### Patients who may proceed

WRO-25104 and WRO-26008 are 15X only and their composites agree within 1.0%. For WRO-26003 and WRO-26005 the difference is mainly the 6X output. For WRO-26007, my method reads high in lung, so the +1.1% should not be taken as reassurance: I expect about 194 cGy per fraction, not 200, until the output is restored. With it restored my figure becomes +4.2%, within the 5% lung level; that is the method reading high, not an overdose.

**Table 2. Dose delivered to the prescription point through January 14, 2026**

| **Patient and point**     | **Fractions** | **Delivered, cGy** | **Prescribed to date, cGy** | **Difference** | **Full course, cGy** |
|---------------------------|---------------|--------------------|-----------------------------|----------------|----------------------|
| WRO-25104 isocenter       | 17 of 25      | 3,060              | 3,060                       | 0.0%           | 4,500                |
| WRO-25097 breast point    | 21 of 25      | 4,187              | 4,200                       | -0.3%          | 5,000                |
| WRO-25097 SCV, 3 cm       | 21 of 25      | 4,168              | 4,200                       | -0.8%          | 5,000                |
| WRO-25121 reference point | 8 of 28       | 1,942 (estimate)   | 2,000                       | -2.9%          | 7,000                |
| WRO-26003 midline         | 7 of 10       | 2,041              | 2,100                       | -2.8%          | 3,000                |
| WRO-26011 6.0 cm depth    | 2 of 5        | 715                | 800                         | -10.6%         | 2,000                |

##### Before the first patient on Tuesday

1.  **Dr. Moore and Mr. Miller, on receipt:** check the state reporting rules and their deadlines for WRO-25097 (wedges exchanged) and WRO-26011 (10.6% low). I have not assessed reportability.

2.  **Dr. Moore, by the close of Friday, January 16:** have K. Reid, CMD, send me the WRO-25121 plan export and contour or depth data, and recalculate WRO-25097 fractions 14 to 21 as treated. Review that before fraction 23. Have the wedges of other R&V patients checked against their plans. Arrange the independent 6X check.

3.  **Mr. Miller:** after the service work, measure the 6X output at SSD 100 and decide whether to restore it. Confirm 15X and 9 MeV. Reset the daily baseline to match. Tell Mr. Gomez in writing which outputs are in effect and, by number, whether WRO-26003 and WRO-25097 are cleared to treat. If my check has not cleared WRO-25121, make the chamber measurement. Release that patient in writing only if a check is passed.

4.  **Dr. Moore and Mr. Miller:** sign written orders for the WRO-25097 wedges and the WRO-26011 and WRO-26009 MU, each naming one figure (PP-14, 4.2). K. Reid then re-enters the wedges from the approved plan, and someone other than the user who made the January 3 edit verifies them. Inform Dr. Moreno (WRO-26011).

5.  **Mr. Gomez:** treat no one until Mr. Miller’s written output notice is in hand. Treat WRO-26003 and WRO-25097 only if it clears them by number. Treat the three corrected patients only when the signed order is in the chart and R&V matches it. Have a second person check, at the machine, the wedge on each WRO-25097 tangent, and the 5 x 5 insert and SSD 110 for WRO-26009 before its first beam. Hold WRO-25121 until it is released in writing.

##### Not enclosed, and what I assumed

- No control points, contours or depths for WRO-25121. The estimate assumes the plan is correct.

- No record of a changed 6X planning reference or signed change to the WRO-25097 wedges. I assumed neither.

- No CT for WRO-26011. I took 6.0 cm as water equivalent; that depth is unverified.

- No measured output for the WRO-26009 insert at SSD 110 or for WRO-26008 at 127.6 cm. The 365 MU rests on the data book effective SSD, and the femur on inverse square.

- No couch transmission data; no correction made. Posterior fields, including WRO-26011, will deliver less.

- PP-17 was not enclosed. Mr. Miller should confirm that the chamber check on WRO-25121 meets it.

- The January 15 and 16 service is assumed not to change any output.

Other 6X patients since December 29, finished or not, carry the same 2.9% difference and should be reviewed.

Respectfully,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Patricia Stewart, CMD  
Gandy Dosimetry Associates, LLC

Enclosure: WRO_Linac1_Independent_Verification.xlsx  
cc: Arthur Miller, M.S., DABR; Frank Gomez, chief therapist
