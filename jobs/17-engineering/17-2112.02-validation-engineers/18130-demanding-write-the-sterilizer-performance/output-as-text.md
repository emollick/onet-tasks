# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PQ-26-019\_calculations.xlsx

[Open the file](output/PQ-26-019_calculations.xlsx) · Excel workbook, 161 KB

**Sheet: 1 Summary**

| PQ-26-019 calculations: STZ-03, terminal sterilization of DEX50 and PHE |   |   |   |
|---|---|---|---|
| Every figure on this sheet is a live link to the working sheets. Blue = typed in from a source document. Black = formula. Green = carried into the protocol. |   |   |   |
| Result | Value | What it means | Where |
| DEX50: lowest F0 accepted in any vial, min | 9.8 | Protocol criterion 4 | Sheet 4 |
| DEX50: highest F0 accepted in any vial, min | 15 | Protocol criterion 5 | FS-26-041 |
| PHE: lowest F0 accepted in any vial, min | 8 | Protocol criterion 4. Bioburden alone would need less | Sheet 4 |
| PHE: highest F0 accepted in any vial, min | 18 | Protocol criterion 5 | FS-26-041 |
| F0 set point for TE-302, all loads, min | 10 | Protocol section 6 | Sheet 7 |
| L1 lowest / highest at that set point, 60 Hz data | 10.1 / 14.6 | Limits 9.8 / 15.0. Thin, so C1 checks it at 52 Hz | Sheet 7 |
| L2 lowest / highest | 11.0 / 13.8 | Limits 9.8 / 15.0 | Sheet 7 |
| L4 lowest / highest | 9.6 / 13.5 | Limits 8.0 / 18.0 | Sheet 7 |
| L5 lowest / highest | 10.9 / 12.9 | Limits 8.0 / 18.0 | Sheet 7 |
| L1 slowest place in October, as reported / corrected | A4-C / B6-FL | TC17 failed its post-use check by +0.82 °C at 121.1 °C | Sheets 5 to 7 |
| L4 lowest F0 at set point 8.0, corrected | 7.8435 | Below the SOP floor of 8.0, so 8.0 cannot be the set point | Sheet 7 |
| L6: lowest F0 in a PHE vial in October, corrected | 18.9002 | Over the 18.0 limit, every PHE vial probed | Sheet 8 |
| L6: highest F0 in a PHE vial in October, corrected | 24.3008 | Over the 18.0 limit | Sheet 8 |
| DEX50 challenge: C. sporogenes, spores per vial | 10000 | Protocol section 12 | Sheet 9 |
| PHE challenge: B. subtilis, spores per vial | 1000000 | Protocol section 12 | Sheet 9 |
| Challenge vials arrive | 2026-12-10 | By noon | Sheet 10 |
| DEX50 incubation complete | 2026-12-31 | SPC is closed until 4 January, report follows | Sheet 10 |
| PHE full load incubation complete | 2026-12-28 |   | Sheet 10 |
| PHE short load incubation complete | 2027-01-04 |   | Sheet 10 |
| Spare slots, 7 to 22 December | 0 | None. L5 gives up its slots first | Sheet 10 |
| DEX50 / PHE vials to send to Selkirk | 225 / 225 | 24 November | Sheet 11 |
| DEX50 / PHE challenge vials to order | 210 / 210 | 24 November | Sheet 11 |

**Sheet: 2 Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Change a blue cell and every later sheet follows. |   |   |   |
| Input | Value | Unit | Source |
| Reference temperature | 121.1 | °C | SOP-VAL-014 sec. 3 |
| z used for F0 | 10 | °C | SOP-VAL-014 sec. 3 |
| Logger scan interval | 0.5 | min | ENG-26-031 data |
| Count lethality from and to | 100 | °C | ENG-26-031 sec. 4 |
| F0 set point in October | 8 | min | ENG-26-031 sec. 2 |
| F0 set point chosen for PQ (TE-302) | 10 | min | Decision, sheet 7 |
| Log10 of the PNSU target (1 in 1,000,000) | 6 | log10 | SOP-VAL-014 sec. 5.2 |
| Lowest F0 allowed in any unit, product-specific approach | 8 | min | SOP-VAL-014 sec. 5.2 |
| Lowest F0, overkill approach | 15 | min | SOP-VAL-014 sec. 5.1 |
| Bioburden action limit, total count | 100 | CFU/100 mL | SPEC-MIC-003 rev 02. Over this, the lot is not sterilized |
| DEX50 fill | 50 | mL | Loads e-mail, 10 Nov 2026 |
| PHE fill | 10 | mL | Loads e-mail, 10 Nov 2026 |
| NACL234 fill | 30 | mL | Loads e-mail, 10 Nov 2026 |
| DEX50 highest F0 in any vial | 15 | min | FS-26-041 |
| PHE highest F0 in any vial | 18 | min | FS-26-041 |
| D121 CPH-26-044 (H. coagulans) in DEX50 | 1.25 | min | SML-26-2217 |
| upper 95% limit | 1.31 | min | SML-26-2217 |
| z | 9.8 | °C | SML-26-2217 |
| D121 CPH-26-038 (B. pumilus) in PHE | 0.31 | min | SML-26-2217 |
| upper 95% limit | 0.34 | min | SML-26-2217 |
| z | 8.9 | °C | SML-26-2217 |
| D121 CPH-26-021 (B. licheniformis) in NACL234 | 0.37 | min | SML-26-2217 |
| D121 C. sporogenes ATCC 7955 in DEX50 | 1.35 | min | SML-26-2217 |
| upper 95% limit | 1.42 | min | SML-26-2217 |
| D121 C. sporogenes ATCC 7955 in PHE | 0.9 | min | SML-26-2217 |
| D121 G. stearothermophilus ATCC 12980 in DEX50 | 2.9 | min | SML-26-2217 |
| D121 G. stearothermophilus ATCC 12980 in PHE | 2.1 | min | SML-26-2217 |
| D121 B. subtilis ATCC 5230 in DEX50 | 0.62 | min | SML-26-2217 |
| D121 B. subtilis ATCC 5230 in PHE | 0.48 | min | SML-26-2217 |
| upper 95% limit | 0.51 | min | SML-26-2217 |
| DEX50 challenge, nominal C. sporogenes spores per vial | 10000 | spores | Decision, sheet 9 |
| PHE challenge, nominal B. subtilis spores per vial | 1000000 | spores | Decision, sheet 9 |
| Challenge vials per run | 20 | vials | SOP-VAL-014 sec. 6.6 |
| Fan speed in OQ and October runs | 60 | Hz | OQ-26-014, ENG-26-031 |
| Fan speed since 6 Nov 2026 (VFD-310 maximum) | 52 | Hz | WO-118702 |
| Proposed DEX50 spore limit | 40 | CFU/100 mL | Recommendation, sheet 4 |
| Channel tolerance | 0.5 | °C | SOP-VAL-014 sec. 6.5 |

**Sheet: 3 Bioburden**

| Pre-sterilization bioburden, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Bioburden\_trend\_2026.xlsx. Column G is recalculated from the filter counts and checked against the sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Lot | Sampled | Pool, mL | Filter 1 | Filter 2 | CFU/100 mL (live) | Spores, CFU/100 mL | Isolate | CFU/100 mL as reported | Note | Agrees? | Summary | DEX50 | PHE | NACL234 |
| DEX50 | DX26001 | 2026-01-08 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes | Lots | 34 | 31 | 26 |
| NACL234 | NS26001 | 2026-01-09 | 100 | 2 | 0 | 2 | 0 |   | 2 |   | yes | Highest total, CFU/100 mL | 64 | 29 | 6 |
| PHE | PH26001 | 2026-01-09 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes | Highest spores, CFU/100 mL | 14 | 3 | 1 |
| PHE | PH26002 | 2026-01-15 | 100 | 0 | 5 | 5 | 0 |   | 5 |   | yes | Lots with spores | 9 | 2 | 1 |
| DEX50 | DX26002 | 2026-01-16 | 100 | 0 | 2 | 2 | 0 |   | 2 |   | yes | Lots over action limit | 0 | 0 | 0 |
| NACL234 | NS26002 | 2026-01-20 | 100 | 0 | 2 | 2 | 0 |   | 2 |   | yes | Rows that disagree with source | 0 |   |   |
| DEX50 | DX26003 | 2026-01-23 | 100 | 7 | 7 | 14 | 0 |   | 14 |   | yes |   |   |   |   |
| PHE | PH26003 | 2026-01-27 | 100 | 1 | 0 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| NACL234 | NS26003 | 2026-01-30 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| PHE | PH26004 | 2026-02-03 | 100 | 2 | 4 | 6 | 0 |   | 6 |   | yes |   |   |   |   |
| DEX50 | DX26004 | 2026-02-04 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| NACL234 | NS26004 | 2026-02-10 | 50 | 0 | 1 | 2 | 0 |   | 2 | Short sample | yes |   |   |   |   |
| DEX50 | DX26005 | 2026-02-12 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26005 | 2026-02-16 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| DEX50 | DX26006 | 2026-02-19 | 100 | 3 | 4 | 7 | 1 |   | 7 |   | yes |   |   |   |   |
| NACL234 | NS26005 | 2026-02-23 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| PHE | PH26006 | 2026-02-26 | 100 | 1 | 0 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| DEX50 | DX26007 | 2026-03-02 | 100 | 0 | 4 | 4 | 0 |   | 4 |   | yes |   |   |   |   |
| NACL234 | NS26006 | 2026-03-04 | 100 | 0 | 2 | 2 | 0 |   | 2 |   | yes |   |   |   |   |
| PHE | PH26007 | 2026-03-06 | 100 | 3 | 4 | 7 | 0 |   | 7 |   | yes |   |   |   |   |
| DEX50 | DX26008 | 2026-03-09 | 100 | 1 | 0 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| DEX50 | DX26009 | 2026-03-16 | 100 | 10 | 11 | 21 | 2 |   | 21 |   | yes |   |   |   |   |
| PHE | PH26008 | 2026-03-16 | 100 | 3 | 4 | 7 | 0 |   | 7 |   | yes |   |   |   |   |
| NACL234 | NS26007 | 2026-03-19 | 100 | 1 | 0 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26009 | 2026-03-25 | 100 | 4 | 0 | 4 | 0 |   | 4 |   | yes |   |   |   |   |
| DEX50 | DX26010 | 2026-03-27 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| NACL234 | NS26008 | 2026-03-27 | 100 | 2 | 4 | 6 | 1 | CPH-26-021 | 6 |   | yes |   |   |   |   |
| DEX50 | DX26011 | 2026-04-02 | 100 | 3 | 2 | 5 | 0 |   | 5 |   | yes |   |   |   |   |
| PHE | PH26010 | 2026-04-02 | 100 | 3 | 5 | 8 | 0 |   | 8 |   | yes |   |   |   |   |
| NACL234 | NS26009 | 2026-04-06 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| DEX50 | DX26012 | 2026-04-13 | 100 | 2 | 1 | 3 | 0 |   | 3 |   | yes |   |   |   |   |
| PHE | PH26011 | 2026-04-13 | 100 | 4 | 0 | 4 | 0 |   | 4 |   | yes |   |   |   |   |
| NACL234 | NS26010 | 2026-04-20 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| DEX50 | DX26013 | 2026-04-21 | 100 | 0 | 3 | 3 | 0 |   | 3 |   | yes |   |   |   |   |
| PHE | PH26012 | 2026-04-22 | 100 | 0 | 3 | 3 | 0 |   | 3 |   | yes |   |   |   |   |
| DEX50 | DX26014 | 2026-04-30 | 100 | 15 | 14 | 29 | 0 |   | 29 |   | yes |   |   |   |   |
| NACL234 | NS26011 | 2026-05-01 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| PHE | PH26013 | 2026-05-04 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| DEX50 | DX26015 | 2026-05-11 | 100 | 3 | 4 | 7 | 0 |   | 7 |   | yes |   |   |   |   |
| PHE | PH26014 | 2026-05-11 | 100 | 3 | 3 | 6 | 0 |   | 6 |   | yes |   |   |   |   |
| NACL234 | NS26012 | 2026-05-12 | 50 | 2 | 0 | 4 | 0 |   | 4 | Short sample | yes |   |   |   |   |
| DEX50 | DX26016 | 2026-05-20 | 100 | 4 | 6 | 10 | 0 |   | 10 |   | yes |   |   |   |   |
| NACL234 | NS26013 | 2026-05-25 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26015 | 2026-05-25 | 100 | 3 | 3 | 6 | 0 |   | 6 |   | yes |   |   |   |   |
| DEX50 | DX26017 | 2026-05-27 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| PHE | PH26016 | 2026-05-28 | 100 | 0 | 2 | 2 | 0 |   | 2 |   | yes |   |   |   |   |
| DEX50 | DX26018 | 2026-06-05 | 100 | 3 | 5 | 8 | 0 |   | 8 |   | yes |   |   |   |   |
| NACL234 | NS26014 | 2026-06-08 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26017 | 2026-06-09 | 100 | 3 | 3 | 6 | 0 |   | 6 |   | yes |   |   |   |   |
| DEX50 | DX26019 | 2026-06-11 | 100 | 10 | 14 | 24 | 1 |   | 24 |   | yes |   |   |   |   |
| NACL234 | NS26015 | 2026-06-15 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26018 | 2026-06-16 | 100 | 8 | 6 | 14 | 3 | CPH-26-038 | 14 |   | yes |   |   |   |   |
| DEX50 | DX26020 | 2026-06-22 | 100 | 1 | 0 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| NACL234 | NS26016 | 2026-06-26 | 100 | 0 | 0 | 0 | 0 |   | 0 |   | yes |   |   |   |   |
| DEX50 | DX26021 | 2026-06-29 | 100 | 14 | 16 | 30 | 1 |   | 30 |   | yes |   |   |   |   |
| PHE | PH26019 | 2026-06-29 | 100 | 0 | 1 | 1 | 0 |   | 1 |   | yes |   |   |   |   |
| PHE | PH26020 | 2026-07-08 | 100 | 2 | 3 | 5 | 0 |   | 5 |   | yes |   |   |   |   |

… (34 more rows in the original file)

**Sheet: 4 Min F0**

| Lowest F0 each product needs |   |   |   |   |
|---|---|---|---|---|
| F0 needed = D x (log10 of organisms per vial + 6). Organisms per vial are taken at the action limit, all assumed to be the most resistant isolate from that product. |   |   |   |   |
|   | DEX50 | PHE | NACL234 (L3, later) | How |
| Organisms per vial at the action limit (N0) | 50 | 10 | 30 | Action limit x fill |
| D121 of the most resistant isolate, min | 1.25 | 0.31 | 0.37 | SML-26-2217 |
| F0 needed for PNSU 1 in 1,000,000 | 9.6237 | 2.17 | 2.7665 | D x (log10 N0 + 6) |
| Allowance because isolate z is below 10 °C | 0.148 | 0.6049 | 0 | Largest z effect seen in October, sheet 6 column K |
| F0 needed, with allowance | 9.7717 | 2.7749 | 2.7665 |   |
| SOP floor | 8 | 8 | 15 | DEX50, PHE: product-specific. NACL234 tolerates heat, so overkill |
| LOWEST F0 ACCEPTED IN ANY VIAL | 9.8 | 8 | 15 | Larger of the two, rounded up to 0.1 |
| HIGHEST F0 ACCEPTED IN ANY VIAL | 15 | 18 | none | FS-26-041 |
| Width of the window, min | 5.2 | 10 | none |   |
| How safe is the DEX50 figure? PNSU in the slowest vial under other assumptions |   |   |   |   |
| Case | Organisms per vial | D121, min | PNSU at lowest accepted F0 | Reading |
| A. Basis of the protocol: action limit, all H. coagulans | 50 | 1.25 | 0 | Meets 1 in 1,000,000 |
| B. Worst spore count seen in 2026, upper limit of D | 7 | 1.31 | 0 | Meets 1 in 1,000,000 |
| C. Worst total count seen in 2026, all resistant, upper limit of D | 32 | 1.31 | 0 | Misses: 1 in 729,101 |
| D. Action limit, all resistant, upper limit of D | 50 | 1.31 | 0 | Misses: 1 in 466,625 |
| E. Proposed spore limit, upper limit of D | 20 | 1.31 | 0 | Meets 1 in 1,000,000 |
| C and D miss slightly. They assume every colony is the resistant spore and that D sits at the top of its confidence interval. A DEX50 spore limit of 40 CFU/100 mL (case E) closes the gap. Highest seen so far is 14. |   |   |   |   |
| SOP-VAL-014 product-specific floor alone, for comparison |   |   |   |   |
| PNSU for DEX50 if the slowest vial got only 8.0 | 50 | 1.25 | 0 | Misses: 1 in 38,250 |

**Sheet: 5 Probe errors**

| Logger VLD-07 channel errors and the correction applied to the October data |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: MET-26-0877. Error = logger minus reference at 121.1 °C. True temperature = reading minus error. |   |   |   |   |   |   |   |   |
| Channel | Pre 100.0 | Pre 121.1 | Pre 130.0 | Post 100.0 | Post 121.1 | Post 130.0 | Within ±0.5? | Error applied, °C |
| TC01 | 0.09 | 0.08 | 0.06 | 0.11 | 0.1 | 0.12 | pass | 0.09 |
| TC02 | -0.1 | -0.11 | -0.11 | -0.11 | -0.1 | -0.11 | pass | -0.105 |
| TC03 | 0.02 | 0 | 0 | 0.08 | 0.04 | 0.05 | pass | 0.02 |
| TC04 | -0.01 | 0 | 0.02 | -0.02 | -0.01 | 0.01 | pass | -0.005 |
| TC05 | 0.03 | 0.03 | 0.01 | 0.08 | 0.04 | 0.04 | pass | 0.035 |
| TC06 | -0.11 | -0.12 | -0.13 | -0.1 | -0.11 | -0.13 | pass | -0.115 |
| TC07 | -0.11 | -0.1 | -0.13 | -0.12 | -0.11 | -0.13 | pass | -0.105 |
| TC08 | -0.07 | -0.07 | -0.06 | -0.08 | -0.08 | -0.09 | pass | -0.075 |
| TC09 | 0.13 | 0.11 | 0.11 | 0.1 | 0.11 | 0.1 | pass | 0.11 |
| TC10 | -0.07 | -0.05 | -0.03 | -0.07 | -0.05 | -0.07 | pass | -0.05 |
| TC11 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | pass | 0.015 |
| TC12 | 0.13 | 0.11 | 0.1 | 0.12 | 0.12 | 0.11 | pass | 0.115 |
| TC13 | 0.06 | 0.06 | 0.03 | 0.09 | 0.05 | 0.05 | pass | 0.055 |
| TC14 | -0.09 | -0.08 | -0.08 | -0.07 | -0.07 | -0.06 | pass | -0.075 |
| TC15 | -0.01 | -0.02 | -0.04 | -0.03 | -0.02 | -0.04 | pass | -0.02 |
| TC16 | -0.09 | -0.1 | -0.12 | -0.1 | -0.1 | -0.09 | pass | -0.1 |
| TC17 | 0.06 | 0.05 | 0.03 | 0.79 | 0.82 | 0.84 | FAIL | 0.82 |
| TC18 | -0.03 | -0.04 | -0.05 | -0.02 | -0.05 | -0.07 | pass | -0.045 |
| TC19 | -0.12 | -0.13 | -0.12 | -0.12 | -0.12 | -0.1 | pass | -0.125 |
| TC20 | 0.12 | 0.11 | 0.12 | 0.08 | 0.08 | 0.06 | pass | 0.095 |
| TC21 | 0.13 | 0.14 | 0.18 | 0.1 | 0.1 | 0.1 | pass | 0.12 |
| TC22 | 0.01 | 0 | -0.01 | 0.03 | 0 | 0.01 | pass | 0 |
| TC23 | 0.02 | 0.03 | 0.04 | 0.03 | 0.03 | 0.06 | pass | 0.03 |
| TC24 | 0.02 | 0.04 | 0.06 | -0.02 | 0.02 | 0.04 | pass | 0.03 |
| Rule: a channel that passed both checks gets the mean of its two errors. A failed channel gets its post-use error for every run, because the date of the shift is not recorded. |   |   |   |   |   |   |   |   |
| Was TC17 already reading high during the October runs? Readings at the end of exposure, °C |   |   |   |   |   |   |   |   |
| Run | TC17 position | TC17 displayed | Nearest air probe | Air reading | TC17 minus air | TC17 corrected minus air |   |   |
| ER-04 | A4-RR | 121.82 | TC05 | 121.275 | 0.545 | -0.275 |   |   |
| ER-05 | B6-FL | 121.9 | TC07 | 121.185 | 0.715 | -0.105 |   |   |
| Yes. In both 10 mL runs shown, TC17 sits about half a degree or more above the circulating air that was heating the vial, and a vial cannot run hotter than the air heating it. Corrected, it falls just below the air. |   |   |   |   |   |   |   |   |

**Sheet: 6 F0 by vial**

| F0 in every probed vial, October runs, recalculated from the logger scans |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F0 = scan interval x sum of 10^((T - 121.1)/10), T of 100 °C and above. Projection to the new set point: F0 + (new - old set point) x (vial lethal rate / TE-302 lethal rate) at the end of exposure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Run | Ch. | Position | F0 in report | F0 as displayed (live) | Agrees within 0.06? | Error applied, °C | F0 corrected | F0 at isolate z | z effect | Vial at end of exposure, °C | Lethal rate | Rate ÷ TE-302 rate | F0 at PQ set point |
| L1 | ER-01 | TC09 | A1-C | 11 | 10.9978 | yes | 0.11 | 10.7227 | 10.5789 | 0.1438 | 120.42 | 0.8551 | 1.0789 | 12.8806 |
| L1 | ER-01 | TC10 | A2-C | 9.7 | 9.6763 | yes | -0.05 | 9.7884 | 9.6425 | 0.1459 | 120.09 | 0.7925 | 1 | 11.7884 |
| L1 | ER-01 | TC11 | A3-RL | 10.3 | 10.2613 | yes | 0.015 | 10.226 | 10.0807 | 0.1452 | 120.255 | 0.8232 | 1.0387 | 12.3034 |
| L1 | ER-01 | TC12 | A4-C | 9.1 | 9.059 | yes | 0.115 | 8.8222 | 8.6746 | 0.1477 | 119.795 | 0.7405 | 0.9343 | 10.6909 |
| L1 | ER-01 | TC13 | A5-C | 9.3 | 9.3098 | yes | 0.055 | 9.1888 | 9.0421 | 0.1467 | 119.905 | 0.7595 | 0.9583 | 11.1054 |
| L1 | ER-01 | TC14 | A6-C | 9.2 | 9.2059 | yes | -0.075 | 9.3662 | 9.2186 | 0.1476 | 119.935 | 0.7647 | 0.9649 | 11.2961 |
| L1 | ER-01 | TC15 | B1-C | 11.6 | 11.5918 | yes | -0.02 | 11.6453 | 11.5052 | 0.1402 | 120.63 | 0.8974 | 1.1324 | 13.9101 |
| L1 | ER-01 | TC16 | B2-C | 10.5 | 10.4543 | yes | -0.1 | 10.6979 | 10.5543 | 0.1436 | 120.36 | 0.8433 | 1.0641 | 12.8261 |
| L1 | ER-01 | TC17 | B6-FL | 10 | 10.0303 | yes | 0.82 | 8.2973 | 8.1501 | 0.1473 | 119.56 | 0.7015 | 0.8851 | 10.0676 |
| L1 | ER-01 | TC18 | B3-C | 10.1 | 10.0804 | yes | -0.045 | 10.1854 | 10.0404 | 0.1451 | 120.215 | 0.8156 | 1.0292 | 12.2438 |
| L1 | ER-01 | TC19 | B4-C | 9.5 | 9.4978 | yes | -0.125 | 9.7752 | 9.6286 | 0.1465 | 120.095 | 0.7934 | 1.0012 | 11.7775 |
| L1 | ER-01 | TC20 | B5-C | 9.6 | 9.5741 | yes | 0.095 | 9.3669 | 9.2193 | 0.1476 | 119.945 | 0.7665 | 0.9672 | 11.3012 |
| L1 | ER-01 | TC21 | B6-C | 9.4 | 9.4289 | yes | 0.12 | 9.1719 | 9.0239 | 0.148 | 119.87 | 0.7534 | 0.9506 | 11.0731 |
| L1 | ER-01 | TC22 | B1-RR | 12.3 | 12.2896 | yes | 0 | 12.2896 | 12.1542 | 0.1354 | 120.79 | 0.9311 | 1.1749 | 14.6394 |
| L1 | ER-01 | TC23 | A1-FR | 11.3 | 11.2932 | yes | 0.03 | 11.2155 | 11.0738 | 0.1417 | 120.55 | 0.881 | 1.1117 | 13.4389 |
| L1 | ER-01 | TC24 | A6-FL | 9.5 | 9.4517 | yes | 0.03 | 9.3867 | 9.2388 | 0.1479 | 119.95 | 0.7674 | 0.9683 | 11.3232 |
| L2 | ER-02 | TC09 | A2-C | 10.1 | 10.1177 | yes | 0.11 | 9.8647 | 9.7201 | 0.1446 | 120.11 | 0.7962 | 0.9977 | 11.8601 |
| L2 | ER-02 | TC10 | A2-FL | 10.7 | 10.6964 | yes | -0.05 | 10.8203 | 10.6778 | 0.1425 | 120.39 | 0.8492 | 1.0641 | 12.9486 |
| L2 | ER-02 | TC11 | A2-FR | 10.8 | 10.776 | yes | 0.015 | 10.735 | 10.5927 | 0.1423 | 120.375 | 0.8463 | 1.0605 | 12.8559 |
| L2 | ER-02 | TC12 | A2-RL | 11.3 | 11.3265 | yes | 0.115 | 11.0305 | 10.8895 | 0.141 | 120.505 | 0.872 | 1.0927 | 13.2159 |
| L2 | ER-02 | TC13 | A2-RR | 11.7 | 11.7153 | yes | 0.055 | 11.5678 | 11.4297 | 0.1381 | 120.625 | 0.8964 | 1.1233 | 13.8144 |
| L2 | ER-02 | TC14 | A3-FL | 10.1 | 10.1127 | yes | -0.075 | 10.2889 | 10.1447 | 0.1442 | 120.255 | 0.8232 | 1.0316 | 12.352 |
| L2 | ER-02 | TC15 | A3-FR | 10.2 | 10.1541 | yes | -0.02 | 10.2009 | 10.0568 | 0.1441 | 120.23 | 0.8185 | 1.0257 | 12.2522 |
| L2 | ER-02 | TC16 | A3-RL | 10.4 | 10.3528 | yes | -0.1 | 10.5939 | 10.4512 | 0.1428 | 120.3 | 0.8318 | 1.0423 | 12.6786 |
| L2 | ER-02 | TC17 | A3-RR | 12.1 | 12.108 | yes | 0.82 | 10.0247 | 9.8804 | 0.1443 | 120.14 | 0.8017 | 1.0046 | 12.0339 |
| L2 | ER-02 | TC18 | A4-C | 9 | 9.0434 | yes | -0.045 | 9.1376 | 8.9915 | 0.1462 | 119.905 | 0.7595 | 0.9517 | 11.041 |
| L2 | ER-02 | TC19 | A4-FL | 9.5 | 9.5177 | yes | -0.125 | 9.7956 | 9.65 | 0.1455 | 120.105 | 0.7952 | 0.9966 | 11.7887 |
| L2 | ER-02 | TC20 | A4-FR | 9.8 | 9.8251 | yes | 0.095 | 9.6086 | 9.463 | 0.1456 | 120.065 | 0.788 | 0.9874 | 11.5835 |
| L2 | ER-02 | TC21 | A4-RL | 10.2 | 10.23 | yes | 0.12 | 9.9512 | 9.8061 | 0.1451 | 120.15 | 0.8035 | 1.0069 | 11.965 |
| L2 | ER-02 | TC22 | A4-RR | 10.2 | 10.1683 | yes | 0 | 10.1683 | 10.0239 | 0.1443 | 120.18 | 0.8091 | 1.0139 | 12.1961 |
| L2 | ER-02 | TC23 | A3-C (adjacent) | 9.8 | 9.8155 | yes | 0.03 | 9.7479 | 9.6026 | 0.1454 | 120.11 | 0.7962 | 0.9977 | 11.7433 |
| L2 | ER-02 | TC24 | A2-C (adjacent) | 10 | 10.0422 | yes | 0.03 | 9.9731 | 9.8288 | 0.1443 | 120.2 | 0.8128 | 1.0186 | 12.0102 |
| L4 | ER-03 | TC09 | A1-C | 10.3 | 10.2921 | yes | 0.11 | 10.0347 | 9.4934 | 0.5413 | 121.03 | 0.984 | 1.0423 | 12.1193 |
| L4 | ER-03 | TC10 | A2-C | 9.5 | 9.5183 | yes | -0.05 | 9.6285 | 9.0731 | 0.5554 | 120.95 | 0.9661 | 1.0233 | 11.6751 |
| L4 | ER-03 | TC11 | A3-RL | 9.8 | 9.8219 | yes | 0.015 | 9.788 | 9.2355 | 0.5525 | 121.015 | 0.9806 | 1.0387 | 11.8655 |
| L4 | ER-03 | TC12 | A4-C | 9 | 8.9601 | yes | 0.115 | 8.7259 | 8.141 | 0.5849 | 120.645 | 0.9005 | 0.9539 | 10.6337 |
| L4 | ER-03 | TC13 | A5-C | 9.2 | 9.2363 | yes | 0.055 | 9.12 | 8.5477 | 0.5724 | 120.785 | 0.93 | 0.9851 | 11.0903 |
| L4 | ER-03 | TC14 | A6-C | 9.2 | 9.1949 | yes | -0.075 | 9.3551 | 8.7847 | 0.5704 | 120.805 | 0.9343 | 0.9897 | 11.3344 |
| L4 | ER-03 | TC15 | B1-C | 10.5 | 10.5218 | yes | -0.02 | 10.5704 | 10.053 | 0.5174 | 121.22 | 1.028 | 1.0889 | 12.7483 |
| L4 | ER-03 | TC16 | B2-C | 9.9 | 9.8703 | yes | -0.1 | 10.1002 | 9.5626 | 0.5376 | 121.03 | 0.984 | 1.0423 | 12.1848 |
| L4 | ER-03 | TC17 | B6-FL | 9.5 | 9.4779 | yes | 0.82 | 7.8435 | 7.2387 | 0.6049 | 120.31 | 0.8337 | 0.8831 | 9.6097 |
| L4 | ER-03 | TC18 | B3-C | 9.7 | 9.6975 | yes | -0.045 | 9.7985 | 9.2513 | 0.5472 | 121.045 | 0.9874 | 1.0459 | 11.8904 |
| L4 | ER-03 | TC19 | B4-C | 9.2 | 9.2244 | yes | -0.125 | 9.4938 | 8.9312 | 0.5625 | 120.835 | 0.9408 | 0.9966 | 11.4869 |
| L4 | ER-03 | TC20 | B5-C | 9.5 | 9.4674 | yes | 0.095 | 9.2626 | 8.6909 | 0.5716 | 120.825 | 0.9386 | 0.9943 | 11.2511 |
| L4 | ER-03 | TC21 | B6-C | 9.1 | 9.0835 | yes | 0.12 | 8.8322 | 8.2495 | 0.5826 | 120.65 | 0.9016 | 0.955 | 10.7421 |
| L4 | ER-03 | TC22 | B1-RR | 11.2 | 11.2391 | yes | 0 | 11.2391 | 10.7536 | 0.4855 | 121.37 | 1.0641 | 1.1272 | 13.4935 |
| L4 | ER-03 | TC23 | A1-FR | 10.4 | 10.3973 | yes | 0.03 | 10.3257 | 9.7944 | 0.5313 | 121.12 | 1.0046 | 1.0641 | 12.454 |
| L4 | ER-03 | TC24 | A6-FL | 9.2 | 9.2081 | yes | 0.03 | 9.1448 | 8.5657 | 0.5791 | 120.8 | 0.9333 | 0.9886 | 11.1219 |
| L5 | ER-04 | TC09 | A3-FL | 10.3 | 10.2805 | yes | 0.11 | 10.0234 | 9.4776 | 0.5458 | 121.05 | 0.9886 | 1.0375 | 12.0985 |
| L5 | ER-04 | TC10 | A3-FR | 9.8 | 9.8388 | yes | -0.05 | 9.9527 | 9.4057 | 0.547 | 121.01 | 0.9795 | 1.028 | 12.0087 |
| L5 | ER-04 | TC11 | A3-RL | 10.5 | 10.5391 | yes | 0.015 | 10.5027 | 9.9822 | 0.5205 | 121.225 | 1.0292 | 1.0802 | 12.6631 |
| L5 | ER-04 | TC12 | A3-RR | 11 | 10.9873 | yes | 0.115 | 10.7002 | 10.1872 | 0.513 | 121.275 | 1.0411 | 1.0927 | 12.8856 |
| L5 | ER-04 | TC13 | A4-FL | 9.7 | 9.6961 | yes | 0.055 | 9.5741 | 9.0123 | 0.5618 | 120.925 | 0.9605 | 1.0081 | 11.5903 |
| L5 | ER-04 | TC14 | A4-FR | 9.3 | 9.3039 | yes | -0.075 | 9.4699 | 8.9052 | 0.5647 | 120.875 | 0.9495 | 0.9966 | 11.463 |
| L5 | ER-04 | TC15 | A4-C | 9 | 8.9516 | yes | -0.02 | 8.9929 | 8.4158 | 0.5771 | 120.74 | 0.9204 | 0.9661 | 10.925 |
| L5 | ER-04 | TC16 | A4-RL | 9.6 | 9.5629 | yes | -0.1 | 9.7857 | 9.232 | 0.5537 | 120.95 | 0.9661 | 1.0139 | 11.8135 |
| L5 | ER-04 | TC17 | A4-RR | 11.8 | 11.8237 | yes | 0.82 | 9.7857 | 9.2333 | 0.5525 | 121 | 0.9772 | 1.0257 | 11.837 |

… (25 more rows in the original file)

**Sheet: 7 Set point**

| Choosing the F0 set point |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Projected lowest and highest F0 in each load for a range of set points. 60 Hz data, so these are to be confirmed at 52 Hz by run C1. |   |   |   |   |   |   |   |   |   |
| Set point | L1 lowest | L1 highest | L2 lowest | L2 highest | L4 lowest | L4 highest | L5 lowest | L5 highest | All within limits? |
| 8 | 8.2973 | 12.2896 | 9.1376 | 11.5678 | 7.8435 | 11.2391 | 8.9929 | 10.7002 | NO |
| 9.6 | 9.7135 | 14.1694 | 10.6604 | 13.3651 | 9.2565 | 13.0426 | 10.5386 | 12.4485 | NO |
| 9.8 | 9.8905 | 14.4044 | 10.8507 | 13.5898 | 9.4331 | 13.268 | 10.7318 | 12.6671 | yes |
| 10 | 10.0676 | 14.6394 | 11.041 | 13.8144 | 9.6097 | 13.4935 | 10.925 | 12.8856 | yes |
| 10.2 | 10.2446 | 14.8744 | 11.2314 | 14.0391 | 9.7863 | 13.7189 | 11.1182 | 13.1041 | yes |
| 10.4 | 10.4216 | 15.1093 | 11.4217 | 14.2638 | 9.9629 | 13.9443 | 11.3114 | 13.3227 | NO |
| Limit | 9.8 | 15 | 9.8 | 15 | 8 | 18 | 8 | 18 |   |
| Margin at chosen set point | 0.2676 | 0.3606 | 1.241 | 1.1856 | 1.6097 | 4.5065 | 2.925 | 5.1144 |   |
| Position at chosen set point | B6-FL | B1-RR | A4-C | A2-RR | B6-FL | B1-RR | A4-C | A3-RR |   |
| October results at set point 8.0: before and after the TC17 correction |   |   |   |   |   |   |   |   |   |
|   | L1 | L2 | L4 | L5 |   |   |   |   |   |
| Lowest, as reported | 9.059 | 9.0434 | 8.9601 | 8.9516 |   |   |   |   |   |
| Lowest, corrected | 8.2973 | 9.1376 | 7.8435 | 8.9929 |   |   |   |   |   |
| Highest, as reported | 12.2896 | 12.108 | 11.2391 | 11.8237 |   |   |   |   |   |
| Highest, corrected | 12.2896 | 11.5678 | 11.2391 | 10.7002 |   |   |   |   |   |
| Slowest place, as reported | A4-C | A4-C | A4-C | A4-C |   |   |   |   |   |
| Slowest place, corrected | B6-FL | A4-C | B6-FL | A4-C |   |   |   |   |   |
| How much could the slower fan widen the L1 spread? (estimate only, the reason for run C1) |   |   |   |   |   |   |   |   |   |
| L1 spread at chosen set point, 60 Hz | 4.5718 |   |   |   |   |   |   |   |   |
| Heat transfer falls with fan speed to the power | 0.8 |   |   |   |   |   |   |   |   |
| Spread at 52 Hz if it scales the same way | 5.1263 |   |   |   |   |   |   |   |   |
| October L1 spread as measured (set point 8.0), scaled to 52 Hz | 4.4765 |   |   |   |   |   |   |   |   |
| Largest spread that passes C1 | 4.8 |   |   |   |   |   |   |   |   |
| The real spread at 52 Hz probably falls between B29 and B28. The upper figure is cautious because the projection overstates spread. The C1 limit lies inside that range, so L1 could go either way. |   |   |   |   |   |   |   |   |   |
| How repeatable is the sterilizer? Cart A, same vials and positions, ER-01 and ER-05 (corrected F0) |   |   |   |   |   |   |   |   |   |
| Position | ER-01 | ER-05 | Difference |   |   |   |   |   |   |
| A1-C | 10.7227 | 10.7588 | 0.0361 |   |   |   |   |   |   |
| A2-C | 9.7884 | 9.8189 | 0.0306 |   |   |   |   |   |   |
| A3-RL | 10.226 | 10.2464 | 0.0205 |   |   |   |   |   |   |
| A4-C | 8.8222 | 8.8246 | 0.0023 |   |   |   |   |   |   |
| A5-C | 9.1888 | 9.2082 | 0.0194 |   |   |   |   |   |   |
| A6-C | 9.3662 | 9.372 | 0.0058 |   |   |   |   |   |   |
| A1-FR | 11.2155 | 11.2518 | 0.0363 |   |   |   |   |   |   |
| A6-FL | 9.3867 | 9.4059 | 0.0192 |   |   |   |   |   |   |
| Largest difference |   |   | 0.0363 |   |   |   |   |   |   |
| Fallback L1A: DEX50 on cart A only (6 trays, 960 vials), projected from the cart A vials in ER-01 |   |   |   |   |   |   |   |   |   |
| Lowest F0 at chosen set point | 10.6909 | Limit | 9.8 |   |   |   |   |   |   |
| Highest F0 at chosen set point | 13.4389 | Limit | 15 |   |   |   |   |   |   |
| Spread | 2.7481 |   |   |   |   |   |   |   |   |
| Both L1 extremes sit on cart B (B6-FL and B1-RR). Leaving cart B empty removes them, and L2, run with cart B empty, gave a similar small spread. |   |   |   |   |   |   |   |   |   |

**Sheet: 8 Mixed load**

| Why the mixed load L6 cannot be qualified |   |   |   |   |   |
|---|---|---|---|---|---|
| Run ER-05. What each vial would have received over the whole cycle if cooling had started at the time shown. Cool-down part scaled to the vial lethal rate at that moment. |   |   |   |   |   |
| Cooling starts, min | Scans to that point | Fastest PHE vial, B1-RR (TC22) | Slowest DEX50 vial, A4-C (TC12) | Both within limits? | Reading |
| 31 | 62 | 11.1229 | 1.6963 | NO | DEX50 not sterile to 1 in 1,000,000. |
| 33 | 66 | 13.3964 | 2.5568 | NO | DEX50 not sterile to 1 in 1,000,000. |
| 35 | 70 | 15.6566 | 3.5806 | NO | DEX50 not sterile to 1 in 1,000,000. |
| 36 | 72 | 16.8115 | 4.1843 | NO | DEX50 not sterile to 1 in 1,000,000. |
| 37 | 74 | 17.9746 | 4.8017 | NO | DEX50 not sterile to 1 in 1,000,000. |
| 38 | 76 | 19.1304 | 5.4538 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| 39 | 78 | 20.2648 | 6.1444 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| 40 | 80 | 21.4345 | 6.8861 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| 41 | 82 | 22.5983 | 7.6258 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| 42 | 84 | 23.743 | 8.423 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| 42.5 | 85 | 24.3008 | 8.8246 | NO | PHE over its limit. DEX50 not sterile to 1 in 1,000,000. |
| In October (last row) every PHE vial probed was already over 18.0 (next table), while the slowest DEX50 vial was still below what it needs. Moving the load probe or the set point only trades one failure for the other. |   |   |   |   |   |
| PHE vials, cart B |   | Lowest, corrected | Highest, corrected | Limit |   |
| TC15 to TC22 |   | 18.9002 | 24.3008 | 18 |   |
| PHE at the PQ set point |   | 21.3892 | 27.1652 | 18 |   |

**Sheet: 9 Challenge**

| Choosing the biological challenge |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The organism must be at least as resistant in the product as the bioburden, and a good cycle must be able to kill it. |   |   |   |   |   |   |
| 1. Organism |   |   |   |   |   |   |
| Organism, in product | D121, min | Isolate D121, min | At least as resistant as isolate? | Log reduction at lowest accepted F0 | Largest population killed to 1 in 100 per vial | Choice |
| G. stearothermophilus, DEX50 | 2.9 | 1.25 | yes | 3.3793 | 23.9503 | No. A good cycle leaves survivors at any useful population, 10^6 strips included |
| C. sporogenes, DEX50 | 1.35 | 1.25 | yes | 7.2593 | 181660 | CHOSEN. Read at 14 days |
| B. subtilis, DEX50 | 0.62 | 1.25 | NO | 15.8065 | 64,040,042,711,973.10 | No. Weaker than the isolate, so a pass would prove nothing |
| G. stearothermophilus, PHE | 2.1 | 0.31 | yes | 3.8095 | 64.4947 | No. Survives a good cycle |
| C. sporogenes, PHE | 0.9 | 0.31 | yes | 8.8889 | 7,742,636.83 | Would work, but adds 7 days of incubation and tells us no more than we need |
| B. subtilis, PHE | 0.48 | 0.31 | yes | 16.6667 | 464158883361279 | CHOSEN. Read at 7 days |
| 2. DEX50 population. Chance that a good run shows growth in at least one of 20 vials, and how low F0 must fall before the challenge is almost sure to show it |   |   |   |   |   |   |
| Nominal spores per vial | Expected: L1 profile, nominal count | Cautious: L1 profile, double count, upper D | All 20 vials at lowest accepted F0 | Six runs, expected | F0 at which growth is 95% sure | Reading |
| 100 | 0 | 0.0001 | 0.0001 | 0.0001 | 3.8123 | Too easy to be worth running |
| 1000 | 0.0002 | 0.001 | 0.0011 | 0.0013 | 5.1623 | Passes good runs, weak test |
| 10000 | 0.0022 | 0.0103 | 0.0109 | 0.013 | 6.5123 | CHOSEN. 200 times the most organisms a vial may hold. Few false alarms |
| 100000 | 0.0215 | 0.0982 | 0.1043 | 0.1223 | 7.8623 | Stronger test, but a fair chance of losing a good campaign |
| 1000000 | 0.1954 | 0.6443 | 0.6674 | 0.7287 | 9.2123 | Good runs would fail |
| 3. What 20 clean vials prove (95% confidence) |   |   |   |   |   |   |
|   | DEX50 | PHE |   |   |   | How |
| Challenge population | 10000 | 1000000 |   |   |   |   |
| Log reduction shown by 0 growth in 20 | 4.8239 | 6.8239 |   |   |   | 0 of 20 means fewer than 3/20 survivors per vial |
| Equivalent F0 shown biologically, min | 6.5123 | 3.2755 |   |   |   | Log reduction x D |
| F0 the bioburden itself needs, upper D, min | 10.0857 | 2.38 |   |   |   | Sheet 4, upper confidence limit |
| Reading | Supports the probes | Covers the need on its own |   |   |   | For DEX50 the F0 criterion carries the sterility claim. The challenge confirms the probes are telling the truth inside product vials |
| Challenge survivors ÷ bioburden survivors at lowest F0 | 579.922 | 1,543,867,487,379.94 |   |   |   | Over 1 = challenge is harder to kill than the worst bioburden allowed |

**Sheet: 10 Dates**

| Run schedule and dates |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates are formulas. Change the order date or a run slot and the rest follows. |   |   |   |   |   |   |   |   |   |   |   |
| Order to Selkirk, with product vials |   |   | 2026-11-24 |   |   |   |   |   |   | Selkirk closed | SPC closed |
| Lead time, working days |   |   | 10 |   |   |   |   |   |   | 2026-11-26 | 2026-12-23 |
| Challenge vials arrive, by noon |   |   | 2026-12-10 |   |   |   |   |   |   | 2026-11-27 | 2026-12-24 |
| Use by (14 calendar days) |   |   | 2026-12-24 |   |   |   |   |   |   | 2026-12-24 | 2026-12-25 |
| Pre-use logger check |   |   | 2026-12-04 |   |   |   |   |   |   | 2026-12-25 | 2026-12-26 |
| Midpoint logger check |   |   | 2026-12-14 |   |   |   |   |   |   | 2027-01-01 | 2026-12-27 |
| Second check, closes L1, L2, L4 |   |   | 2026-12-18 |   |   |   |   |   |   |   | 2026-12-28 |
| Last check, closes L5 |   |   | 2027-01-04 |   |   |   |   |   |   |   | 2026-12-29 |
|   |   |   |   |   |   |   |   |   |   |   | 2026-12-30 |
| Slots used |   |   |   |   |   |   |   |   |   |   | 2026-12-31 |
| Run | Load | Slot | Date | Incubation, days | Selkirk collects (3 pm) | Incubation starts | Read and final | Days from run to collection | Remark |   | 2027-01-01 |
| C1 | L1 | PM | 2026-12-07 |   |   |   |   |   | Confirmation run, no spores |   | 2027-01-02 |
| M1 | Empty | AM | 2026-12-08 |   |   |   |   |   | Mapping at 52 Hz |   | 2027-01-03 |
| M2 | Empty | AM | 2026-12-10 |   |   |   |   |   | Mapping at 52 Hz |   |   |
| M3 | Empty | PM | 2026-12-10 |   |   |   |   |   | Mapping at 52 Hz |   |   |
| 1 | L1 | AM | 2026-12-11 | 14 | 2026-12-11 | 2026-12-14 | 2026-12-28 | 0 |   |   |   |
| 2 | L1 | PM | 2026-12-11 | 14 | 2026-12-14 | 2026-12-15 | 2026-12-29 | 3 |   |   |   |
| 3 | L1 | PM | 2026-12-14 | 14 | 2026-12-16 | 2026-12-17 | 2026-12-31 | 2 |   |   |   |
| 4 | L2 | AM | 2026-12-15 | 14 | 2026-12-16 | 2026-12-17 | 2026-12-31 | 1 |   |   |   |
| 5 | L2 | PM | 2026-12-15 | 14 | 2026-12-16 | 2026-12-17 | 2026-12-31 | 1 |   |   |   |
| 6 | L2 | AM | 2026-12-16 | 14 | 2026-12-16 | 2026-12-17 | 2026-12-31 | 0 |   |   |   |
| 7 | L4 | AM | 2026-12-17 | 7 | 2026-12-18 | 2026-12-21 | 2026-12-28 | 1 |   |   |   |
| 8 | L4 | PM | 2026-12-17 | 7 | 2026-12-18 | 2026-12-21 | 2026-12-28 | 1 |   |   |   |
| 9 | L4 | AM | 2026-12-18 | 7 | 2026-12-18 | 2026-12-21 | 2026-12-28 | 0 |   |   |   |
| 10 | L5 | AM | 2026-12-21 | 7 | 2026-12-21 | 2026-12-22 | 2026-12-29 | 0 |   |   |   |
| 11 | L5 | PM | 2026-12-21 | 7 | 2026-12-23 | 2026-12-28 | 2027-01-04 | 2 | Hand-over by on-call Microbiology, building closed |   |   |
| 12 | L5 | AM | 2026-12-22 | 7 | 2026-12-23 | 2026-12-28 | 2027-01-04 | 1 | Hand-over by on-call Microbiology, building closed |   |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |
| All DEX50 runs (L1, L2) final |   |   | 2026-12-31 |   |   |   |   |   |   |   |   |
| L4 final |   |   | 2026-12-28 |   |   |   |   |   |   |   |   |
| L5 final |   |   | 2027-01-04 |   |   |   |   |   |   |   |   |
| First PQ run is after challenge vials arrive |   |   | yes |   |   |   |   |   |   |   |   |
| Last PQ run is within vial life |   |   | yes |   |   |   |   |   |   |   |   |
| Working days, pre-use check to first PQ run (5 allowed) |   |   | 5 |   |   |   |   |   |   |   |   |
| Working days from first to last logger use, C1 to run 12 |   |   | 12 |   |   |   |   |   |   |   |   |
| Midpoint check needed (over 10)? |   |   | yes |   |   |   |   |   |   |   |   |
| Working days, last L4 run to second check (5 allowed) |   |   | 0 |   |   |   |   |   |   |   |   |
| Working days, last L5 run to last check (5 allowed) |   |   | 1 |   |   |   |   |   |   |   |   |
| Most loaded PQ runs in one day (2 allowed) |   |   | 2 |   |   |   |   |   |   |   |   |
| Open slots, 7 to 22 Dec |   |   | 16 |   |   |   |   |   |   |   |   |
| Slots used |   |   | 16 |   |   |   |   |   |   |   |   |
| Spare slots |   |   | 0 |   |   |   |   |   |   |   |   |
| If the L5 vials cannot be handed over on 23 December, runs 11 and 12 would not be collected until Monday 4 January. In that case L5 moves to January with a new lot of challenge vials. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 11 Vials**

| Vials needed and the order to Selkirk |   |   |   |
|---|---|---|---|
| Product vials are used once. WFI vials fill the rest of the load and are used again. |   |   |   |
|   | DEX50 | PHE | How |
| PQ runs planned | 6 | 6 | L1 and L2; L4 and L5 |
| Runs kept in reserve for one restarted sequence | 3 | 3 | SOP-VAL-014 sec. 6.1 |
| Challenge vials per run | 20 | 20 |   |
| Positive controls per run | 3 | 3 | SOP-VAL-014 sec. 6.6 |
| Challenge vials and controls needed | 207 | 207 |   |
| CHALLENGE VIALS TO ORDER | 210 | 210 | Rounded up to ten |
| Extra blank vials for Selkirk (count check, breakage) | 15 | 15 | Assumed, confirm with Selkirk |
| PRODUCT VIALS TO SEND TO SELKIRK | 225 | 225 | Must reach them on 24 November |
| Vials with a probe, per run | 17 | 17 | 16 logger + TE-302 |
| Sample vials per run | 10 | 10 | 6 tested, 1 negative control, 3 kept |
| Product vials on site for PQ runs | 243 | 243 | Reserve included |
| Confirmation run C1 | 17 | 0 | Probed vials only |
| Unheated vials for comparison tests | 10 | 10 |   |
| Total product vials | 495 | 478 |   |
| Available | 900 | 1200 | Slots and vials spreadsheet |
| Left over | 405 | 722 |   |
| Vials in the maximum load | 1920 | 6048 | Loads e-mail |
| Product vials in one run | 47 | 47 |   |
| WFI vials to fill the maximum load | 1873 | 6001 |   |
| WFI vials on the shelf | 2100 | 6600 | Slots and vials spreadsheet |
| WFI vials enough? | yes | yes |   |

**Sheet: 12 C1 decision**

| Confirmation run C1: go, adjust or stop |   |   |
|---|---|---|
| Type the two corrected results from C1 in the yellow cells. The same steps are in protocol section 10, so this can be done by hand. |   |   |
|   | Value | Rule |
| Set point used in C1 | 10 |   |
| Lowest corrected F0, any vial |   | Enter |
| Highest corrected F0, any vial |   | Enter |
| Smallest margin wanted on each side | 0.2 | About five times the largest run-to-run difference seen in October (sheet 7) |
| Largest spread that still fits | 4.8 | Window less two margins |
| Spread | enter results | Highest less lowest |
| Set point that centres the load | enter results | Each 0.1 on the set point moves every vial by about 0.1 |
| DECISION | enter results |   |
| For reference: October L1 projected to this set point |   | lowest and highest below |
| lowest | 10.0676 |   |
| highest | 14.6394 |   |

… (5 more sheets in the original file: Log ER-01, Log ER-02, Log ER-03, Log ER-04, Log ER-05)

## PQ-26-019\_cover\_note.docx

[Open the file](output/PQ-26-019_cover_note.docx) · Word document, 38 KB

**To:** Rachel Mensah **Date:** 18 November 2026 **Re:** PQ-26-019, STZ-03 performance qualification

The protocol is ready to route, but **January 4 will not work for any load**. DEX50 spore results finish on December 31 while we are closed, and Evelyn then needs a report to approve. Plan on **Monday, January 11** for DEX50 (full and short) and full PHE loads, and about a week later for short PHE loads.

**What I decided**

- **Four of the six loads are in: L1, L2, L4 and L5.** L6, the mixed load, cannot pass: its PHE vials got F0 18.9 to 24.3 in October against a limit of 18.0, and no setting fixes that without under-sterilizing the DEX50. L3 waits for glass and needs its own cycle.

- **F0 set point is 10.0, not the 8.0 Jack proposed.** A heat-resistant organism from the dextrose means every DEX50 vial needs at least 9.8, and its heat limit is 15.0. Jack's TC17 also failed its check after the runs, reading 0.8 °C high. Corrected, the slowest vial is at B6-FL, not A4-C, and PHE got only 7.8 there, below the SOP floor of 8.0.

- **Four runs come before PQ.** On November 6 the fan was cut from 60 to 52 Hz, after OQ and Jack's runs. We have to repeat the empty-chamber mapping and do one loaded check run, C1.

- **Spores go inside product vials, not on strips:** C. sporogenes in DEX50 (14 days) and B. subtilis in PHE (7 days).

**Where it could go wrong**

**L1, the full DEX50 load, is the one at risk.** Its vials must all land between 9.8 and 15.0, and the slower fan may spread them too far. C1 tells us on December 7. If it fails, the protocol switches to a six-tray DEX50 load, which has far more room. The schedule uses all 16 slots. If we lose one, L5 moves to January.

**Who needs to hear what before this goes round**

- **Tiffany:** not January 4, no mixed load, no L3 yet, so please hold the word to the buyers. Losing L6 costs her about 4 extra cycles a week and changes her second-shift plan. If L1 passes, DEX50 loads of 3 to 12 full trays are covered. I also need SOP-OPS-231 effective and her operators trained by December 4. Two slots on December 3 and 4 would give us some slack.

- **Roy:** the fan change must be assessed under CC-26-052 by December 4. Ask whether the mount can be fixed and the fan returned to 60 Hz before December 7. That would help L1 most. If it is fixed in Q1 instead and the speed changes, we requalify.

- **Hassan:** the Selkirk order is 210 challenge vials of each product, and we send them 225 vials of each, all on November 24. I need someone on call to hand over the last L5 vials on December 23. I also recommend a DEX50 spore limit of 40 CFU/100 mL; the highest this year was 14.

- **Evelyn:** the DEX50 minimum uses the measured resistance, not the top of its confidence range, where the worst case is about 1 in 470,000 instead of 1 in 1,000,000. Hassan's spore limit closes that gap. I need her signature on C1 by December 9, and on the mapping on the evening of December 10 or first thing on the 11th.

- **Jack:** his October report needs a revision for TC17.

**Assumptions to check**

Selkirk needs 15 spare vials of each product for its count check. Quality Control can return sample results by January 6. The other STZ-03 instruments stay in calibration past December 22; their certificates were not in the folder. "Written by" on the protocol is blank for you to fill in.

## PQ-26-019\_STZ-03\_PQ\_protocol.docx

[Open the file](output/PQ-26-019_STZ-03_PQ_protocol.docx) · Word document, 604 KB

#### Performance Qualification Protocol

**Steam-Air Mixture Sterilizer STZ-03, Terminal Sterilization Suite, Room T-118**

| **Protocol**       | PQ-26-019 rev 0, issued for approval 18 November 2026                                                              |
|--------------------|--------------------------------------------------------------------------------------------------------------------|
| **Equipment**      | STZ-03, Brandvold Thermal SA-1900, steam-air mixture sterilizer for sealed containers, 1.9 m3, serial BT-SA19-2207 |
| **Change control** | CC-26-052                                                                                                          |
| **Written by**     |                                                                                                                    |
| **Effective**      | Date of the last signature below                                                                                   |

##### Approval before use

| **Function** | **Name**    | **Signature** | **Date** |
|--------------|-------------|---------------|----------|
| Validation   | R. Mensah   |               |          |
| Operations   | T. Martinez |               |          |
| Microbiology | H. Silva    |               |          |
| Engineering  | R. Garrett  |               |          |
| Quality      | E. Hunt     |               |          |

##### Summary

| ** **                       | **DEX50, 50 mL (L1, L2)**                                                           | **PHE, 10 mL (L4, L5)**                                                      |
|-----------------------------|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **Runs**                    | 3 of L1 (12 trays), 3 of L2 (3 trays)                                               | 3 of L4 (12 trays), 3 of L5 (2 trays)                                        |
| **Cycle**                   | TS-PQ-01: chamber 121.4 °C, 3.4 bar absolute, fan 52.0 Hz, TE-302 F0 set point 10.0 | The same recipe                                                              |
| **F0 in every probed vial** | 9.80 to 15.00                                                                       | 8.00 to 18.00                                                                |
| **Challenge**               | 20 product vials a run, C. sporogenes, 10,000 spores a vial, read at 14 days        | 20 product vials a run, B. subtilis, 1,000,000 spores a vial, read at 7 days |
| **Before run 1**            | Loaded check run C1 and three empty-chamber runs at the new fan speed               | Covered by the same runs                                                     |
| **PQ run dates**            | 11 to 16 December 2026                                                              | 17 to 22 December 2026                                                       |
| **Results complete**        | 31 December 2026                                                                    | L4: 28 December 2026. L5: 4 January 2027                                     |

##### 1. Purpose and scope

To show that STZ-03 sterilizes filled, sealed vials of DEX50 and PHE to a probability of a non-sterile unit (PNSU) of 1 in 1,000,000 or better, in every vial, without heating any vial beyond what the product can take.

**In scope**

| **Load** | **Product**                                                  | **Trays**          | **Vials**        |
|----------|--------------------------------------------------------------|--------------------|------------------|
| L1       | DEX50, dextrose 50%, 50 mL in a 50 mL vial, maximum          | A1 to A6, B1 to B6 | 12 x 160 = 1,920 |
| L2       | DEX50, minimum                                               | A2, A3, A4         | 3 x 160 = 480    |
| L4       | PHE, phenylephrine 0.1 mg/mL, 10 mL in a 10 mL vial, maximum | A1 to A6, B1 to B6 | 12 x 504 = 6,048 |
| L5       | PHE, minimum                                                 | A3, A4             | 2 x 504 = 1,008  |

**Not in scope, and not released by this protocol**

| **Load**                               | **Why**                                                                                                                                                                                                                                                                                                                                                                     |
|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| L3, NACL234 30 mL                      | No 30 mL vials until mid January, and no heating data. The product tolerates heat, so SOP-VAL-014 5.1 calls for the overkill approach (F0 at least 15). The DEX50 and PHE runs do not deliver that, so they cannot cover L3 by bracketing. L3 gets its own protocol, or an addendum, when glass arrives.                                                                    |
| L6, DEX50 on cart A with PHE on cart B | Cannot pass. The small PHE vials heat much faster. In October every PHE vial probed in the mixed load got F0 18.9 to 24.3 against a limit of 18.0. If cooling starts early enough to hold the hottest PHE vial at 18.0, the slowest DEX50 vial gets about 4.8 and needs 9.8. No set point or probe position fixes both. A mixed load cannot be bracketed (SOP-VAL-014 6.2). |

##### 2. References

| **Document**                                                                              | **Used for**                             |
|-------------------------------------------------------------------------------------------|------------------------------------------|
| SOP-VAL-014 rev 05, Validation of Moist Heat Sterilization Processes                      | Minimum requirements                     |
| IQ-26-012; OQ-26-014 rev 0, STZ-03                                                        | Equipment, recipe as tested, open items  |
| ENG-26-031 rev 0, Engineering Run Report, and logger data                                 | Heating of each load, October 2026       |
| MET-26-0877, Logger VLD-07 verification                                                   | Correction of the October data           |
| SML-26-2217, Selkirk Spore Resistance Study                                               | D and z values, challenge units          |
| FS-26-041, Heat exposure limits                                                           | Highest F0 per product                   |
| SPEC-MIC-003 rev 02 and 2026 bioburden trend                                              | Bioburden limits and isolates            |
| Work order WO-118702, 5 November 2026                                                     | Fan speed change                         |
| PQ-26-019 calculations workbook                                                           | Every calculated figure in this protocol |
| SOP-OPS-231, Operation of STZ-03 (draft)                                                  | Operating the sterilizer                 |
| 21 CFR 211.100, 211.113(b), 211.165; USP \<1229\>, \<1229.2\>; PDA Technical Report No. 1 | Regulatory and technical basis           |

##### 3. Responsibilities

| **Function**    | **Does**                                                                                                          |
|-----------------|-------------------------------------------------------------------------------------------------------------------|
| Validation      | Directs the runs, places probes, calculates F0, decides with Quality at each hold point, writes the report        |
| Operations      | Supplies vials, loads and runs the sterilizer, keeps SOP-OPS-231 effective and operators trained                  |
| Microbiology    | Orders, receives, stores and places challenge vials, hands them to Selkirk, reports results                       |
| Engineering     | Closes the fan change, runs the mapping with Validation, reports it as Addendum 1 to OQ-26-014                    |
| Metrology       | Calibrates TE-302, verifies the logger before, during and after                                                   |
| Quality Control | Tests the product samples                                                                                         |
| Quality         | Approves this protocol, the hold points, deviations and the report. Quality alone releases a load for routine use |

##### 4. Equipment and process

STZ-03 heats sealed vials in a circulating mixture of clean steam and air. Two carts hold six trays each, tray 1 at the top. Cart A is at the door, cart B at the back wall. Fan M-310 at the rear ceiling moves the mixture down through the carts. Air pressure above the steam pressure keeps stoppers seated. TE-302, a probe inside a vial at the centre of tray A3, adds up F0 and ends exposure at the set point. Chilled air then cools the load; no water touches it.

(picture)

Figure 1. Chamber from the left side, with the eight chamber probes.

##### 5. Approach and justification

###### 5.1 Product-specific approach

The overkill cycle needs F0 of at least 15 in the slowest vial. DEX50 may not exceed 15.0 in any vial (5-HMF and colour) and PHE may not exceed 18.0 (assay and degradants). A load always has some spread, so overkill does not fit either product with useful room. Both are qualified under SOP-VAL-014 5.2.

###### 5.2 Lowest F0 accepted

F0 needed = D121 x (log10 of organisms per vial + 6). Organisms per vial are taken at the action limit of 100 CFU/100 mL, because a lot at that level may still be sterilized, and every one is assumed to be the most resistant isolate from that product.

| ** **                                   | **DEX50**                                      | **PHE**                                |
|-----------------------------------------|------------------------------------------------|----------------------------------------|
| Organisms per vial at the action limit  | 50                                             | 10                                     |
| Most resistant isolate, D121 in product | CPH-26-044, Heyndrickxia coagulans, 1.25 min   | CPH-26-038, Bacillus pumilus, 0.31 min |
| F0 needed                               | 9.62, plus 0.15 because its z is 9.8 °C = 9.77 | 2.2, plus 0.6 for z of 8.9 °C = 2.8    |
| SOP floor                               | 8.0                                            | 8.0                                    |
| **Lowest F0 accepted in any vial**      | **9.80**                                       | **8.00**                               |

CPH-26-044 comes from the dextrose raw material and is still being found, so 8.0 is not enough for DEX50: the slowest vial would have a PNSU of only about 1 in 38,000. The 9.80 figure uses the measured D value. At the top of its confidence interval (1.31 min) with all 50 organisms resistant, PNSU would be about 1 in 470,000. At the worst spore count seen this year (14 CFU/100 mL) it is 1 in 3 million even then. Section 16 recommends a DEX50 spore limit that closes this gap.

###### 5.3 October data, corrected

Channel TC17 failed its check after the October runs, reading 0.82 °C high at 121.1 °C. The report was issued before that result. The readings show the shift was already there: in two runs TC17 read hotter than the air heating its vial. All channels have been corrected and F0 recalculated.

| **F0 at set point 8.0**     | **L1**           | **L2**        | **L4**           | **L5**        |
|-----------------------------|------------------|---------------|------------------|---------------|
| Slowest vial, as reported   | 9.1 at A4-C      | 9.0 at A4-C   | 9.0 at A4-C      | 9.0 at A4-C   |
| **Slowest vial, corrected** | **8.3 at B6-FL** | 9.1 at A4-C   | **7.8 at B6-FL** | 9.0 at A4-C   |
| Fastest vial, corrected     | 12.3 at B1-RR    | 11.6 at A2-RR | 11.2 at B1-RR    | 10.7 at A3-RR |

The slowest place in the full loads is therefore B6-FL, the bottom tray of cart B at the door side, not A4-C. A set point of 8.0 fails both products: L1 falls short of 9.80 and L4 short of 8.00.

###### 5.4 Set point

A TE-302 set point of 10.0 puts every load inside its limits, with L1 near the middle of its window. Projected from the corrected October data at 60 Hz:

| **Projected F0 at set point 10.0** | **L1**        | **L2**        | **L4**        | **L5**        |
|------------------------------------|---------------|---------------|---------------|---------------|
| Slowest vial                       | 10.1          | 11.0          | 9.6           | 10.9          |
| Fastest vial                       | 14.6          | 13.8          | 13.5          | 12.9          |
| Limits                             | 9.80 to 15.00 | 9.80 to 15.00 | 8.00 to 18.00 | 8.00 to 18.00 |

One recipe serves all four loads. PHE has room to spare, and a single recipe removes the risk of running DEX50 on a weaker PHE cycle.

###### 5.5 Fan speed

OQ and the October runs were made with the fan at 60.0 Hz. On 6 November its maximum was set to 52.0 Hz to stop vibration (WO-118702). Less air movement may change the chamber distribution and widen the spread between vials. The OQ temperature distribution test therefore has to be repeated at 52.0 Hz, and a loaded run, C1, has to confirm the L1 window before any spore vial is used. Estimated L1 spread at 52.0 Hz is 4.5 to 5.1; it must be no more than 4.80 (section 10).

###### 5.6 Biological challenge

- **DEX50: Clostridium sporogenes ATCC 7955, 10,000 spores a vial, in DEX50.** D121 is 1.35 min, above the 1.25 of the worst isolate. B. subtilis (0.62) is weaker than the isolate and would prove nothing. G. stearothermophilus (2.90) would lose only 3.4 logs at F0 9.8, so million-spore vials or strips would grow after a good cycle.

- **The population** is 200 times the most organisms a DEX50 vial may hold. A cycle that meets the F0 limits has about a 1% chance of a false failure in a run on cautious assumptions. At 1,000,000 a good run would usually fail. A run whose vials got F0 below about 6.5 would almost surely show growth. The F0 criterion carries the sterility claim; the challenge confirms that the probes tell the truth inside the product.

- **PHE: Bacillus subtilis ATCC 5230, 1,000,000 spores a vial, in PHE.** D121 is 0.48 min against 0.31 for the isolate. No growth in 20 vials shows at least F0 3.3 biologically. The bioburden needs 2.4.

###### 5.7 Bracketing

For each product the largest and smallest loads are both run three times. Intermediate loads of whole trays are then covered (SOP-VAL-014 6.2): the vial, fill, tray pattern, recipe and load probe position stay the same and only the number of trays changes, in the fixed order of section 7. DEX50 and PHE are not bracketed against each other, because their limits and organisms differ.

###### 5.8 What is not carried over from STZ-01

PQ-23-007 covers a pre-vacuum porous load cycle. Its Bowie-Dick and leak tests, dryness check, equilibration time, 121.1 to 124.1 °C band and paper strips do not apply here. Nor does its comparison with saturated steam temperature: the chamber holds steam plus air at 3.4 bar absolute, so pressure and temperature do not follow the steam table.

##### 6. Recipe

Recipe **TS-PQ-01 rev A**, copied from TS-ENG-01 rev A with the F0 set point and fan speed changed. Used for C1 and runs 1 to 12.

| **Phase**             | **Setting**                                                                                   | **Accept during the run**                             |
|-----------------------|-----------------------------------------------------------------------------------------------|-------------------------------------------------------|
| Fan M-310, all phases | 52.0 Hz. VFD-310 maximum stays at 52.0 Hz                                                     | 52.0 ± 0.5 Hz, no vibration or fan alarm              |
| Heat-up               | Steam and air to 121.4 °C, 3.4 bar absolute                                                   | Recorded                                              |
| Exposure              | Chamber 121.4 °C, 3.4 bar absolute, until TE-302 F0 reaches **10.0**                          | 120.4 to 122.4 °C; 3.30 to 3.50 bar absolute          |
| Cooling               | Steam off, chilled water on, fan on, 3.45 bar absolute until TE-302 is below 80 °C, then vent | 3.35 to 3.55 bar absolute until TE-302 is below 80 °C |
| End                   | Door unlocks with TE-302 below 45 °C and chamber at atmospheric pressure                      | Interlock holds                                       |

For planning only: expect cooling to start 45 to 48 minutes after the start for DEX50 and 33 to 36 minutes for PHE, and the door to unlock after about 70 and 50 minutes. If C1 changes the set point (section 10), the recipe becomes rev B and that figure replaces 10.0 throughout.

##### 7. Loads

- **Loading order.** Whole trays only, in this order: A3, A4, A2, A5, A1, A6, then B3, B4, B2, B5, B1, B6. L2 and L5 are the first three and first two trays of that order.

- **Both carts are in the chamber for every run**, with empty tray slots left open, as in October.

- **Tray pattern.** 50 mL vials 160 a tray (10 x 16), 10 mL vials 504 a tray (18 x 28).

- **Vials.** Product (DEX50 lot DX26035 or PHE lot PH26032) goes in every probe, challenge and sample position. WFI vials of the same size fill the rest. Product vials are heated once only. WFI vials may be reused if the stopper and seal are sound.

- **Load probe.** TE-302 goes through the stopper of a product vial at A3-C place 1, tip on the centreline a third of the way up.

| ** **                                            | **L1** | **L2** | **L4** | **L5** |
|--------------------------------------------------|--------|--------|--------|--------|
| Product vials with a probe (16 logger, 1 TE-302) | 17     | 17     | 17     | 17     |
| Challenge vials (CV)                             | 20     | 20     | 20     | 20     |
| Sample vials                                     | 10     | 10     | 10     | 10     |
| WFI vials                                        | 1,873  | 433    | 6,001  | 961    |
| Total                                            | 1,920  | 480    | 6,048  | 1,008  |

**Fallback load L1A**, used only if C1 stops L1: DEX50 on cart A, trays A1 to A6, 960 vials, cart B in place and empty. Both extremes of L1 sit on cart B, so L1A has a much smaller spread (projected F0 10.7 to 13.4). With L2 it would cover DEX50 loads of 3 to 6 trays.

##### 8. Instruments

| **Instrument**                                          | **Use**                                         | **Requirement**                                                                                                        |
|---------------------------------------------------------|-------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| VLD-07 with thermocouple set TS-12, 24 channels, type T | Independent temperature record, through port N6 | Scan every 30 s. Each channel within ±0.5 °C at 100.0, 121.1 and 130.0 °C, checked 4, 14 and 18 December and 4 January |
| TE-301, PT-301                                          | Chamber temperature and pressure control        | In calibration through 22 December 2026                                                                                |
| TE-302                                                  | Load probe, F0 control                          | Recalibrated 1 December 2026 (WO-118748)                                                                               |
| TR-303, PR-303                                          | Independent recorder                            | In calibration through 22 December 2026                                                                                |
| VFD-310 display                                         | Fan speed                                       | Reads 52.0 Hz                                                                                                          |

F0 = sum over all scans at 100 °C or above of 0.5 x 10^((T - 121.1)/10), heat-up and cool-down included. T is the logger reading minus that channel's error at 121.1 °C: first the latest check, then, once the next check is in, the mean of the checks before and after. F0 is compared with its limits to two decimals without rounding in favour of a pass.

##### 9. Before starting

Nothing in section 10 starts until items 1 to 8 are signed on Attachment 1. No challenge vial goes into the sterilizer until all are.

| **No.** | **Item**                                                                                                                  | **Owner**            | **By**                           |
|---------|---------------------------------------------------------------------------------------------------------------------------|----------------------|----------------------------------|
| 1       | This protocol approved by all five functions                                                                              | Validation           | 24 Nov                           |
| 2       | WO-118702 (fan 60 to 52 Hz) assessed under CC-26-052, approved by Quality, VFD-310 locked at 52.0 Hz. Closes OQ item OI-3 | Engineering          | 4 Dec                            |
| 3       | TE-302 recalibrated, certificate on file (OI-1). It runs out on 1 December, so no run may start without the new one       | Metrology            | 1 Dec                            |
| 4       | TE-301, PT-301, TR-303 and PR-303 certificates run past 22 December                                                       | Metrology            | 4 Dec                            |
| 5       | SOP-OPS-231 effective and every operator on the run list trained (OI-2)                                                   | Operations           | 4 Dec                            |
| 6       | VLD-07 and TS-12 pass at three points                                                                                     | Metrology            | 4 Dec                            |
| 7       | Recipe TS-PQ-01 rev A entered, printed, checked against section 6 by a second person                                      | Validation           | 4 Dec                            |
| 8       | Door gasket check passed (WO-118761). If the gasket is replaced, assess before C1                                         | Engineering          | 7 Dec, noon                      |
| 9       | C1 decided and recipe locked (section 10)                                                                                 | Validation, Quality  | 9 Dec                            |
| 10      | Boiler B-2 back in service, plant steam 2.8 to 3.2 bar gauge at the inlet (WO-118750)                                     | Engineering          | 10 Dec, 07:30                    |
| 11      | Challenge vials received at 2 to 8 °C with a lot certificate inside the limits of section 12                              | Microbiology         | 10 Dec                           |
| 12      | Mapping passed, Addendum 1 to OQ-26-014 approved by Quality                                                               | Engineering, Quality | 11 Dec, before run 1 cycle start |

##### 10. Stage 1: runs at the new fan speed

###### C1, loaded check run, Monday 7 December, 12:30

1\. Load L1 with product in the 17 probed positions (Attachment 2, full load map) and WFI elsewhere. No challenge or sample vials.

2\. Run TS-PQ-01 rev A, set point 10.0. Follow steps 4 to 11 of section 11.

3\. Export the logger data and calculate corrected F0 for TC09 to TC24. A second person checks it.

4\. Take the lowest and highest values, L and H, and decide from the table. Record on Attachment 4. Validation and Quality sign by the end of 9 December.

| **C1 result**                                                    | **Decision**                                                                                                                                                           |
|------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Criterion 1, 2, 3 or 6 is not met                                | Find the cause and repeat C1 before deciding                                                                                                                           |
| H - L is over 4.80                                               | **Stop L1.** Run L1A in its place, runs 1 to 3, at set point 10.0. L1 waits until the spread has been brought down                                                     |
| H - L is 4.80 or less, L is 10.00 or more and H is 14.80 or less | **Go at 10.0**                                                                                                                                                         |
| H - L is 4.80 or less, but L or H is outside those figures       | **Adjust.** New set point = 10.0 + 12.4 - (L + H)/2, to the nearest 0.1. A change of 0.5 or less needs no repeat. A larger one means repeating C1 at the new set point |

The recipe is then locked. The same set point applies to all loads; PHE stays inside its limits across the whole ±0.5 range.

###### M1 to M3, empty-chamber mapping, 8 and 10 December

1\. Both carts and empty trays in place. Use the 24-probe layout of OQ-26-014 test 4.7. If that layout cannot be reproduced, use TC01 to TC08 as in Figure 1 and TC09 to TC24 in air at tray places A1-FL, A1-FR, A2-C, A3-C, A4-C, A5-C, A6-FL, A6-FR, B1-RL, B1-RR, B2-C, B3-C, B4-C, B5-C, B6-FL, B6-RR.

2\. Hang TE-302 in air at the centre of A3, touching nothing. Use recipe TS-MAP-01: TS-PQ-01 with the F0 set point at 25.0, which gives at least 10 minutes of exposure.

3\. Run three times with the fan at 52.0 Hz. Let the chamber return below 25 °C between runs.

4\. **Accept:** every probe, corrected, is 120.4 to 122.4 °C for the whole exposure phase (121.4 ± 1.0 °C, as in OQ test 4.7). Record on Attachment 3.

5\. Engineering adds the result to Addendum 1 of OQ-26-014, drafted beforehand. Quality signs it before the cycle of run 1 starts. If any run fails, PQ does not start.

##### 11. Stage 2: method for each PQ run

Morning slot 07:30 to 11:30, afternoon slot 12:30 to 16:30. Aim to close the door by 09:15 or 14:15.

1\. **Day before.** Stage trays with WFI vials, leaving the probe, challenge and sample positions empty. Print the map for the load (Attachment 2).

2\. **Start of slot.** Microbiology takes 20 challenge vials and 3 positive controls out of the refrigerator, with one WFI vial of the same size that was stored with them and has a thermometer in it. Label challenge vials CV01 to CV20 with the run number. Record lot and times.

3\. Check that TE-301 and TE-302 read 15 to 25 °C, the recipe is the locked revision and VFD-310 reads 52.0 Hz.

4\. Put TC09 to TC24 and TE-302 through the stoppers of product vials, tip on the centreline a third of the way up. Place them by the map. Fix TC01 to TC08 as in Figure 1. Leave no wire on a neighbouring vial.

5\. Place CV01 to CV20 and the ten sample vials by the map. A second person checks every position and signs.

6\. Wheel in cart B, then cart A. Seal port N6. Check that all 24 channels read and start the logger at a 30 second scan.

7\. **Do not start the cycle until the WFI vial with the thermometer reads 18 °C or more**, at least 90 minutes out of the refrigerator for 50 mL vials. Positive controls stay beside the sterilizer at room temperature and do not go in.

8\. Start the cycle. Record the times on Attachment 5. Do not touch the set point or end exposure by hand.

9\. At about 10 minutes, and again in exposure, check all 24 channels, fan speed, temperature and pressure.

10\. When the door unlocks, stop the logger and save the raw file as PQ-26-019-run number. Attach the batch record and recorder chart.

11\. Inspect. Count cracked vials, raised stoppers and loose seals: product vials and WFI vials separately.

12\. Microbiology removes CV01 to CV20, counts them and stores them with the 3 positive controls and 1 negative control (section 12) at 2 to 8 °C until Selkirk collects.

13\. Take the remaining sample vials to Quality Control. Wrap PHE vials in foil.

14\. Calculate corrected F0 for each vial (Attachment 6), checked by a second person, **before the next run of the same load starts**.

15\. Compare with section 13. Sign Attachment 5. Discard probed product vials. Study product is never returned to stock.

##### 12. Sampling and tests

**Order to Selkirk, 24 November 2026.** Delivery is Thursday 10 December by noon, counting 10 working days and their closure on 26 and 27 November.

| ** **                                 | **Lot for DEX50**                                               | **Lot for PHE**                                               |
|---------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------|
| Organism                              | C. sporogenes ATCC 7955                                         | B. subtilis ATCC 5230                                         |
| Carrier                               | Inoculated directly into DEX50, lot DX26035, in our 50 mL vials | Inoculated directly into PHE, lot PH26032, in our 10 mL vials |
| Nominal spores per vial               | 10,000                                                          | 1,000,000                                                     |
| Certified count accepted              | 5,000 to 20,000                                                 | 500,000 to 2,000,000                                          |
| Challenge vials and controls to order | 210 (6 runs x 23, one repeat set of 3 runs, 3 over)             | 210 (the same)                                                |
| Product vials to send                 | 225 (15 for their count check and breakage)                     | 225                                                           |
| Use by                                | 24 December 2026, kept at 2 to 8 °C                             | The same                                                      |

| **Sample, each run**                                     | **Number** | **Test**                                                                                                                         | **Accept**                                                       |
|----------------------------------------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| Challenge vials CV01 to CV20                             | 20         | Selkirk: whole contents, growth or no growth. **DEX50 diluted at least 1 in 10**, anaerobic, 14 days. PHE at 35 to 37 °C, 7 days | No growth in any                                                 |
| Positive controls, not heated                            | 3          | As above, with the run                                                                                                           | Growth in all 3                                                  |
| Negative control: one heated sample vial, not inoculated | 1          | As above, with the run                                                                                                           | No growth                                                        |
| Sample vials, DEX50, hottest corner                      | 6          | 5-HMF absorbance at 284 nm; pH; colour; assay                                                                                    | Not over 0.25; 3.2 to 6.5; not darker than reference; 95 to 105% |
| Sample vials, PHE, hottest corner                        | 6          | Assay; total degradants; pH                                                                                                      | 95.0 to 105.0%; not over 1.0%; 4.0 to 6.5                        |
| Sample vials kept                                        | 3          | Held for repeat or seal tests until the report is approved                                                                       | Not a criterion                                                  |

Samples come from the hottest corner because the limit applies to the vial that gets the most heat. Ten unheated vials of each lot are tested once for comparison. Quality Control results are needed by 6 January 2027.

**Hand-over.** Selkirk collects at 3 pm on Monday, Wednesday and Friday. No exposed vial may wait more than 72 hours. Vials from runs 11 and 12 are handed over by on-call Microbiology on Wednesday 23 December, when the building is closed.

##### 13. Acceptance criteria

| **No.** | **Criterion**                                                                                                                                  |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Cycle ran on the locked recipe, fan at 52.0 ± 0.5 Hz, no alarm. TE-302 ended exposure at the set point with nobody intervening.                |
| 2       | TE-301 and TC01 to TC08, corrected, stay at 121.4 ± 1.0 °C through the exposure phase.                                                         |
| 3       | Chamber pressure is 3.40 ± 0.10 bar absolute in exposure and 3.45 ± 0.10 bar absolute in cooling until TE-302 is below 80 °C.                  |
| 4       | **Lowest corrected F0 in any probed vial: DEX50 at least 9.80, PHE at least 8.00.**                                                            |
| 5       | **Highest corrected F0 in any probed vial: DEX50 not over 15.00, PHE not over 18.00.**                                                         |
| 6       | Whole-cycle F0 from TE-302 is within 10% of the logger probe in the next vial (TC11 in L1, L1A and L4, TC23 in L2, TC18 in L5).                |
| 7       | No growth in any of the 20 challenge vials. Growth in all 3 positive controls. No growth in the negative control. Lot count inside section 12. |
| 8       | Product samples meet section 12.                                                                                                               |
| 9       | No cracked product vial, raised stopper or loose seal. WFI vials are reused, so their defects are recorded but do not decide the run.          |
| 10      | All 8 chamber probes and at least one probe in every loaded tray gave complete data, 16 vial probes fitted.                                    |
| 11      | Every channel is within ±0.5 °C at all three points in the checks before and after the run.                                                    |
| 12      | Three runs in a row of each load meet criteria 1 to 11.                                                                                        |

These criteria are fixed once the protocol is approved. The limit of 10% in criterion 6 allows for two vials and two sensors; 0.2 °C alone moves F0 by about 5%.

##### 14. Deviations and what to do when

Any departure or failed criterion goes on F-QA-022 the same day. Validation and Quality assess it before the next run. A run is void only when the cause is shown to be unconnected with the process. Aborted runs are recorded.

| **If**                                                                            | **Then**                                                                                                                                                                                                                                                                                                                     |
|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Criterion 1 to 9 fails                                                            | The sequence for that load ends. Find the cause. Then three new runs in a row. Use the repeat set of challenge vials.                                                                                                                                                                                                        |
| A logger channel drops out                                                        | Gap of 4 scans or fewer: interpolate and note it. Longer: the channel is lost. The run stands if criterion 10 is still met and the lost probe was not at B6-FL place 1 or B1-RR (L1, L4), A4-C place 1 or A2-RR (L2), A4-C place 1 or A3-RR (L5), or A4-C place 1 or A1-RR (L1A). Otherwise the run is void and is repeated. |
| A channel fails a logger check                                                    | Apply the failed-check error to every run since its last good check. Judge criterion 4 and criterion 5 on whichever value, corrected or not, is worse. Assess each run.                                                                                                                                                      |
| A slot is lost, or a run is repeated                                              | Move every later run back one slot, in the same order. **L5 gives up its slots first.** If L5 cannot finish by 22 December, do not start it. Run all three in January with a new lot of challenge vials.                                                                                                                     |
| On-call hand-over on 23 December is not confirmed by 18 December                  | Do not start L5. Its three slots become spare for L1, L2 and L4. Any run moved into the 21 December afternoon or 22 December slot still needs that hand-over.                                                                                                                                                                |
| Challenge vials arrive late or out of limits                                      | Do not start PQ. Validation and Microbiology reset the dates.                                                                                                                                                                                                                                                                |
| Work is done on STZ-03 during PQ, including at the vendor training on 14 December | Compare settings with the locked recipe printout before the next run. Assess any change under CC-26-052 first.                                                                                                                                                                                                               |

… (the rest is in the original file)
