# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MB-014\_qPCR\_Workbook\_SB-2531.xlsx

[Open the file](output/MB-014_qPCR_Workbook_SB-2531.xlsx) · Excel workbook, 987 KB

**Sheet: Instructions**

| qPCR data reduction workbook |   |   |
|---|---|---|
| For SOP-MB-014 Rev. 3. Fill in the yellow cells and the plate tabs. Everything else is locked and calculates itself. |   |   |
| Status | ALL ACCEPTANCE CHECKS PASSED |   |
| Steps |   |   |
| 1 | Start a new study | Save a copy under the new study number. In Setup, select the yellow cells and press Delete. On each plate tab, select columns C to U and press Delete. Do not delete rows or columns, and never use Cut. |
| 2 | Fill in Setup | Enter the study number, samples (in study list order, which is the plate map order), groups and genes. Give each gene its plate tab, P1 to P12. The columns are in the same order as the study setup file, so blocks can be copied across. |
| 3 | Paste each export | In the QuantStudio file, select columns A to S by their letters and copy. On the plate tab, click C1, then Paste Special &gt; Values. Ordinary Paste also locks the cells you paste into. Do not edit the export (SOP 3.2). |
| 4 | Clear the checks | Every line in the Setup check columns must read OK. The workbook compares the gene and all sample names in each export with Setup, so a plate on the wrong tab or a shifted sample list is caught here. |
| 5 | Read Checks, then Exclusions | Checks shows SOP 6.1 to 6.5 and the study status. Exclusions lists every plate, sample, standard and well not used, with the SOP rule and the reason. Source rows are on Plates, Norm, Sets and Wells. |
| 6 | Use Results | Print it (landscape), or copy the table cells and the chart into the report (paste the chart as a picture). The chart is the one unlocked item, so that it can be copied. Do not set a print area: it follows the number of table rows by itself. |
| What the statuses mean |   |   |
|   | ND | Two or more usable wells but fewer than two detected. The sample is given Ct 38.00 and stays in the tests (SOP 4.4). |
|   | REPEAT | No value for that sample and gene. In a reference gene it removes the sample from every target (SOP 4.3, 4.6, 4.7). |
|   | PLATE FAIL | The curve or the NTC / NRT failed. The gene is not reported. If it is a reference gene, the study is held and no values are shown (SOP 6.1, 6.2). |
|   | HOLD FOR REVIEW | A reference plate or check 6.3, 6.4 or 6.5 failed. For 6.3 to 6.5 the values stay visible for the reviewer, and every table row and the figure title are marked HOLD. |
|   | CHECK INPUT, NOT LOADED | The plate is missing or does not match Setup. No result is shown for that gene until it is fixed. |
| Where the SOP is silent, the workbook does this |   |   |
|   | Tie in rule 4.6 | If the highest and lowest wells are equally far from the median, the later Ct is dropped and the reason says so. |
|   | Omitted or missing NTC / NRT wells | Omitted control wells are not used. If no NTC or no NRT well is usable, check 6.2 fails. |
|   | ND share in rule 7.5 | Counted over all pools listed for the group, including a pool lost to REPEAT. ND pools count in n, because they carry Ct 38.00. |
|   | Comparisons that are n&lt;3 | Fold change is left out along with the interval and p. |
|   | No positive or solvent control group | Check 6.4 or 6.5 reads n/a and does not hold the study. A positive control with no marker gene in Setup fails 6.4. |
|   | geNorm with a missing value | A sample without a value in one of the two reference genes is left out of that pair only. |
| Sheets |   |   |
|   | Setup, P1 to P12 | Input. |
|   | Results, Checks, Exclusions | Output. |
|   | SOP limits | Every limit from the SOP, in one place. To change one after an SOP revision: Review &gt; Unprotect Sheet (no password). |
|   | Plates, Wells, Sets, Norm, Stats, Figure data | Calculation steps in order, open for review. No input. |

**Sheet: Setup**

| Study setup |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Fill in the yellow cells only. Paste with Paste Special &gt; Values. The check columns must read OK before results are used. |   |   |   |   |   |   |   |   |   |
| Study no. | SB-2531 |   |   |   |   |   |   |   |   |
| Title | Zebrafish embryo gene expression, 96 h WAF exposure |   |   |   |   |   |   |   |   |
| Samples (study list order = plate map order) |   |   |   | Groups (report order) |   |   |   |   |   |
| Map position | Sample ID | Group | Check | Group | Full name | Type | Compare to | Pools | Check |
| S1 | 2531-DW-1 | DW | OK | DW | Dilution water control | Primary control |   | 4 | OK |
| S2 | 2531-DW-2 | DW | OK | W10 | WAF, 10 mg/L loading | Test | DW | 4 | OK |
| S3 | 2531-DW-3 | DW | OK | W100 | WAF, 100 mg/L loading | Test | DW | 4 | OK |
| S4 | 2531-DW-4 | DW | OK | W1000 | WAF, 1000 mg/L loading | Test | DW | 4 | OK |
| S5 | 2531-W10-1 | W10 | OK | SC | Solvent control, DMSO 0.01% v/v | Solvent control | DW | 4 | OK |
| S6 | 2531-W10-2 | W10 | OK | PC | β-Naphthoflavone, 0.25 µM in DMSO | Positive control | SC | 4 | OK |
| S7 | 2531-W10-3 | W10 | OK |   |   |   |   |   |   |
| S8 | 2531-W10-4 | W10 | OK |   |   |   |   |   |   |
| S9 | 2531-W100-1 | W100 | OK |   |   |   |   |   |   |
| S10 | 2531-W100-2 | W100 | OK |   |   |   |   |   |   |
| S11 | 2531-W100-3 | W100 | OK | Genes (report order), one gene per plate |   |   |   |   |   |
| S12 | 2531-W100-4 | W100 | OK | Gene | Role | Pathway / use | Positive-control marker | Plate | Check (includes the plate paste) |
| S13 | 2531-W1000-1 | W1000 | OK | eef1a1l1 | Reference | Reference gene |   | P1 | OK |
| S14 | 2531-W1000-2 | W1000 | OK | rpl13a | Reference | Reference gene |   | P2 | OK |
| S15 | 2531-W1000-3 | W1000 | OK | rpl8 | Reference | Reference gene |   | P3 | OK |
| S16 | 2531-W1000-4 | W1000 | OK | cyp1a | Target | AhR activation | Yes | P4 | OK |
| S17 | 2531-SC-1 | SC | OK | gstp1 | Target | Nrf2 / oxidative stress |   | P5 | OK |
| S18 | 2531-SC-2 | SC | OK | hsp70l | Target | Heat shock / proteotoxic stress |   | P6 | OK |
| S19 | 2531-SC-3 | SC | OK | cyp19a1b | Target | Brain aromatase, estrogen responsive |   | P7 | OK |
| S20 | 2531-SC-4 | SC | OK | vtg1 | Target | Vitellogenin, estrogen responsive |   | P8 | OK |
| S21 | 2531-PC-1 | PC | OK |   |   |   |   |   |   |
| S22 | 2531-PC-2 | PC | OK |   |   |   |   |   |   |
| S23 | 2531-PC-3 | PC | OK |   |   |   |   |   |   |
| S24 | 2531-PC-4 | PC | OK |   |   |   |   |   |   |

**Sheet: P1**

| Plate P1 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| eef1a1l1 | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| eef1a1l1 | \* Experiment Barcode | QS5-26-0011 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P1\_eef1a1l1.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P1\_eef1a1l1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0011 | \* Experiment Run End Time | 2026-01-06 10:36:39 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | OWHEELER |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.261 | 17.237 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.204 | 17.237 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.247 | 17.237 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.351 | 17.373 | 0.022 |   | FALSE | 0.2 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.372 | 17.373 | 0.022 |   | FALSE | 0.2 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.395 | 17.373 | 0.022 |   | FALSE | 0.2 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | eef1a1l1 | UNKNOWN | SYBR | None | 17.099 | 17.001 | 0.085 |   | FALSE | 0.2 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | eef1a1l1 | UNKNOWN | SYBR | None | 16.945 | 17.001 | 0.085 |   | FALSE | 0.2 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | eef1a1l1 | UNKNOWN | SYBR | None | 16.958 | 17.001 | 0.085 |   | FALSE | 0.2 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.149 | 17.069 | 0.079 |   | FALSE | 0.2 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.066 | 17.069 | 0.079 |   | FALSE | 0.2 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | eef1a1l1 | UNKNOWN | SYBR | None | 16.991 | 17.069 | 0.079 |   | FALSE | 0.2 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.521 | 17.492 | 0.04 |   | FALSE | 0.2 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.508 | 17.492 | 0.04 |   | FALSE | 0.2 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.447 | 17.492 | 0.04 |   | FALSE | 0.2 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.04 | 17.011 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.031 | 17.011 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | eef1a1l1 | UNKNOWN | SYBR | None | 16.961 | 17.011 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | eef1a1l1 | UNKNOWN | SYBR | None | 17.126 | 17.065 | 0.069 |   | FALSE | 0.2 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | eef1a1l1 | UNKNOWN | SYBR | None | 16.991 | 17.065 | 0.069 |   | FALSE | 0.2 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | eef1a1l1 | UNKNOWN | SYBR | None | 17.079 | 17.065 | 0.069 |   | FALSE | 0.2 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.359 | 17.348 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.293 | 17.348 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.393 | 17.348 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.329 | 17.373 | 0.058 |   | FALSE | 0.2 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.352 | 17.373 | 0.058 |   | FALSE | 0.2 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.439 | 17.373 | 0.058 |   | FALSE | 0.2 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | eef1a1l1 | UNKNOWN | SYBR | None | 16.99 | 17.069 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.133 | 17.069 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | eef1a1l1 | UNKNOWN | SYBR | None | 17.085 | 17.069 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | eef1a1l1 | UNKNOWN | SYBR | None | 16.888 | 16.98 | 0.084 |   | FALSE | 0.2 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | eef1a1l1 | UNKNOWN | SYBR | None | 17.053 | 16.98 | 0.084 |   | FALSE | 0.2 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | eef1a1l1 | UNKNOWN | SYBR | None | 16.999 | 16.98 | 0.084 |   | FALSE | 0.2 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.492 | 17.486 | 0.053 |   | FALSE | 0.2 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.536 | 17.486 | 0.053 |   | FALSE | 0.2 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | eef1a1l1 | UNKNOWN | SYBR | None | 17.43 | 17.486 | 0.053 |   | FALSE | 0.2 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.604 | 17.676 | 0.076 |   | FALSE | 0.2 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | eef1a1l1 | UNKNOWN | SYBR | None | 17.756 | 17.676 | 0.076 |   | FALSE | 0.2 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P2**

| Plate P2 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| rpl13a | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| rpl13a | \* Experiment Barcode | QS5-26-0012 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P2\_rpl13a.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P2\_rpl13a |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0012 | \* Experiment Run End Time | 2026-01-06 13:04:41 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | OWHEELER |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | rpl13a | UNKNOWN | SYBR | None | 19.704 | 19.712 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | rpl13a | UNKNOWN | SYBR | None | 19.745 | 19.712 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | rpl13a | UNKNOWN | SYBR | None | 19.687 | 19.712 | 0.03 |   | FALSE | 0.2 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | rpl13a | UNKNOWN | SYBR | None | 19.607 | 19.561 | 0.049 |   | FALSE | 0.2 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | rpl13a | UNKNOWN | SYBR | None | 19.566 | 19.561 | 0.049 |   | FALSE | 0.2 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | rpl13a | UNKNOWN | SYBR | None | 19.509 | 19.561 | 0.049 |   | FALSE | 0.2 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | rpl13a | UNKNOWN | SYBR | None | 19.488 | 19.462 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | rpl13a | UNKNOWN | SYBR | None | 19.443 | 19.462 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | rpl13a | UNKNOWN | SYBR | None | 19.456 | 19.462 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | rpl13a | UNKNOWN | SYBR | None | 19.4 | 19.409 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | rpl13a | UNKNOWN | SYBR | None | 19.435 | 19.409 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | rpl13a | UNKNOWN | SYBR | None | 19.393 | 19.409 | 0.023 |   | FALSE | 0.2 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | rpl13a | UNKNOWN | SYBR | None | 19.77 | 19.817 | 0.047 |   | FALSE | 0.2 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | rpl13a | UNKNOWN | SYBR | None | 19.864 | 19.817 | 0.047 |   | FALSE | 0.2 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | rpl13a | UNKNOWN | SYBR | None | 19.818 | 19.817 | 0.047 |   | FALSE | 0.2 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | rpl13a | UNKNOWN | SYBR | None | 19.501 | 19.538 | 0.032 |   | FALSE | 0.2 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | rpl13a | UNKNOWN | SYBR | None | 19.561 | 19.538 | 0.032 |   | FALSE | 0.2 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | rpl13a | UNKNOWN | SYBR | None | 19.552 | 19.538 | 0.032 |   | FALSE | 0.2 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | rpl13a | UNKNOWN | SYBR | None | 19.307 | 19.297 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | rpl13a | UNKNOWN | SYBR | None | 19.325 | 19.297 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | rpl13a | UNKNOWN | SYBR | None | 19.26 | 19.297 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | rpl13a | UNKNOWN | SYBR | None | 19.577 | 19.589 | 0.012 |   | FALSE | 0.2 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | rpl13a | UNKNOWN | SYBR | None | 19.6 | 19.589 | 0.012 |   | FALSE | 0.2 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | rpl13a | UNKNOWN | SYBR | None | 19.589 | 19.589 | 0.012 |   | FALSE | 0.2 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | rpl13a | UNKNOWN | SYBR | None | 19.823 | 19.802 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | rpl13a | UNKNOWN | SYBR | None | 19.838 | 19.802 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | rpl13a | UNKNOWN | SYBR | None | 19.744 | 19.802 | 0.051 |   | FALSE | 0.2 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | rpl13a | UNKNOWN | SYBR | None | 19.66 | 19.743 | 0.081 |   | FALSE | 0.2 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | rpl13a | UNKNOWN | SYBR | None | 19.749 | 19.743 | 0.081 |   | FALSE | 0.2 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | rpl13a | UNKNOWN | SYBR | None | 19.821 | 19.743 | 0.081 |   | FALSE | 0.2 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | rpl13a | UNKNOWN | SYBR | None | 19.432 | 19.652 | 0.4 |   | FALSE | 0.2 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | rpl13a | UNKNOWN | SYBR | None | 20.114 | 19.652 | 0.4 |   | FALSE | 0.2 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | rpl13a | UNKNOWN | SYBR | None | 19.411 | 19.652 | 0.4 |   | FALSE | 0.2 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | rpl13a | UNKNOWN | SYBR | None | 19.898 | 19.905 | 0.009 |   | FALSE | 0.2 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | rpl13a | UNKNOWN | SYBR | None | 19.915 | 19.905 | 0.009 |   | FALSE | 0.2 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | rpl13a | UNKNOWN | SYBR | None | 19.903 | 19.905 | 0.009 |   | FALSE | 0.2 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | rpl13a | UNKNOWN | SYBR | None | 19.832 | 19.803 | 0.048 |   | FALSE | 0.2 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | rpl13a | UNKNOWN | SYBR | None | 19.829 | 19.803 | 0.048 |   | FALSE | 0.2 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P3**

| Plate P3 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| rpl8 | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| rpl8 | \* Experiment Barcode | QS5-26-0013 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P3\_rpl8.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P3\_rpl8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0013 | \* Experiment Run End Time | 2026-01-06 15:49:26 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | OWHEELER |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | rpl8 | UNKNOWN | SYBR | None | 19.062 | 19.047 | 0.031 |   | FALSE | 0.2 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | rpl8 | UNKNOWN | SYBR | None | 19.068 | 19.047 | 0.031 |   | FALSE | 0.2 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | rpl8 | UNKNOWN | SYBR | None | 19.011 | 19.047 | 0.031 |   | FALSE | 0.2 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | rpl8 | UNKNOWN | SYBR | None | 18.972 | 18.958 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | rpl8 | UNKNOWN | SYBR | None | 18.919 | 18.958 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | rpl8 | UNKNOWN | SYBR | None | 18.983 | 18.958 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | rpl8 | UNKNOWN | SYBR | None | 18.625 | 18.616 | 0.019 |   | FALSE | 0.2 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | rpl8 | UNKNOWN | SYBR | None | 18.629 | 18.616 | 0.019 |   | FALSE | 0.2 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | rpl8 | UNKNOWN | SYBR | None | 18.595 | 18.616 | 0.019 |   | FALSE | 0.2 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | rpl8 | UNKNOWN | SYBR | None | 18.739 | 18.69 | 0.078 |   | FALSE | 0.2 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | rpl8 | UNKNOWN | SYBR | None | 18.6 | 18.69 | 0.078 |   | FALSE | 0.2 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | rpl8 | UNKNOWN | SYBR | None | 18.732 | 18.69 | 0.078 |   | FALSE | 0.2 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | rpl8 | UNKNOWN | SYBR | None | 19.197 | 19.182 | 0.038 |   | FALSE | 0.2 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | rpl8 | UNKNOWN | SYBR | None | 19.211 | 19.182 | 0.038 |   | FALSE | 0.2 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | rpl8 | UNKNOWN | SYBR | None | 19.139 | 19.182 | 0.038 |   | FALSE | 0.2 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | rpl8 | UNKNOWN | SYBR | None | 18.732 | 18.74 | 0.028 |   | FALSE | 0.2 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | rpl8 | UNKNOWN | SYBR | None | 18.717 | 18.74 | 0.028 |   | FALSE | 0.2 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | rpl8 | UNKNOWN | SYBR | None | 18.772 | 18.74 | 0.028 |   | FALSE | 0.2 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | rpl8 | UNKNOWN | SYBR | None | 18.603 | 18.597 | 0.055 |   | FALSE | 0.2 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | rpl8 | UNKNOWN | SYBR | None | 18.539 | 18.597 | 0.055 |   | FALSE | 0.2 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | rpl8 | UNKNOWN | SYBR | None | 18.648 | 18.597 | 0.055 |   | FALSE | 0.2 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | rpl8 | UNKNOWN | SYBR | None | 18.976 | 19.045 | 0.086 |   | FALSE | 0.2 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | rpl8 | UNKNOWN | SYBR | None | 19.018 | 19.045 | 0.086 |   | FALSE | 0.2 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | rpl8 | UNKNOWN | SYBR | None | 19.142 | 19.045 | 0.086 |   | FALSE | 0.2 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | rpl8 | UNKNOWN | SYBR | None | 19.175 | 19.213 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | rpl8 | UNKNOWN | SYBR | None | 19.26 | 19.213 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | rpl8 | UNKNOWN | SYBR | None | 19.204 | 19.213 | 0.043 |   | FALSE | 0.2 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | rpl8 | UNKNOWN | SYBR | None | 18.765 | 18.833 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | rpl8 | UNKNOWN | SYBR | None | 18.91 | 18.833 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | rpl8 | UNKNOWN | SYBR | None | 18.823 | 18.833 | 0.073 |   | FALSE | 0.2 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | rpl8 | UNKNOWN | SYBR | None | 18.775 | 18.739 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | rpl8 | UNKNOWN | SYBR | None | 18.707 | 18.739 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | rpl8 | UNKNOWN | SYBR | None | 18.735 | 18.739 | 0.034 |   | FALSE | 0.2 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | rpl8 | UNKNOWN | SYBR | None | 19.155 | 19.127 | 0.026 |   | FALSE | 0.2 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | rpl8 | UNKNOWN | SYBR | None | 19.103 | 19.127 | 0.026 |   | FALSE | 0.2 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | rpl8 | UNKNOWN | SYBR | None | 19.123 | 19.127 | 0.026 |   | FALSE | 0.2 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | rpl8 | UNKNOWN | SYBR | None | 19.185 | 19.182 | 0.045 |   | FALSE | 0.2 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | rpl8 | UNKNOWN | SYBR | None | 19.136 | 19.182 | 0.045 |   | FALSE | 0.2 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P4**

| Plate P4 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| cyp1a | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| cyp1a | \* Experiment Barcode | QS5-26-0014 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P4\_cyp1a.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P4\_cyp1a |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0014 | \* Experiment Run End Time | 2026-01-07 10:24:20 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | RHOWARD |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | cyp1a | UNKNOWN | SYBR | None | 28.726 | 28.721 | 0.03 |   | FALSE | 0.15 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | cyp1a | UNKNOWN | SYBR | None | 28.688 | 28.721 | 0.03 |   | FALSE | 0.15 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | cyp1a | UNKNOWN | SYBR | None | 28.748 | 28.721 | 0.03 |   | FALSE | 0.15 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | cyp1a | UNKNOWN | SYBR | None | 28.523 | 28.542 | 0.021 |   | FALSE | 0.15 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | cyp1a | UNKNOWN | SYBR | None | 28.539 | 28.542 | 0.021 |   | FALSE | 0.15 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | cyp1a | UNKNOWN | SYBR | None | 28.564 | 28.542 | 0.021 |   | FALSE | 0.15 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | cyp1a | UNKNOWN | SYBR | None | 28.406 | 28.461 | 0.075 |   | FALSE | 0.15 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | cyp1a | UNKNOWN | SYBR | None | 28.43 | 28.461 | 0.075 |   | FALSE | 0.15 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | cyp1a | UNKNOWN | SYBR | None | 28.546 | 28.461 | 0.075 |   | FALSE | 0.15 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | cyp1a | UNKNOWN | SYBR | None | 28.626 | 28.7 | 0.084 |   | FALSE | 0.15 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | cyp1a | UNKNOWN | SYBR | None | 28.684 | 28.7 | 0.084 |   | FALSE | 0.15 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | cyp1a | UNKNOWN | SYBR | None | 28.791 | 28.7 | 0.084 |   | FALSE | 0.15 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | cyp1a | UNKNOWN | SYBR | None | 28.679 | 28.714 | 0.04 |   | FALSE | 0.15 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | cyp1a | UNKNOWN | SYBR | None | 28.757 | 28.714 | 0.04 |   | FALSE | 0.15 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | cyp1a | UNKNOWN | SYBR | None | 28.707 | 28.714 | 0.04 |   | FALSE | 0.15 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | cyp1a | UNKNOWN | SYBR | None | 28.29 | 28.364 | 0.104 |   | FALSE | 0.15 | TRUE |
|   | 17 | B5 | TRUE | 2531-W10-2 | cyp1a | UNKNOWN | SYBR | None | 31.377 |   |   |   | FALSE | 0.15 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | cyp1a | UNKNOWN | SYBR | None | 28.437 | 28.364 | 0.104 |   | FALSE | 0.15 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | cyp1a | UNKNOWN | SYBR | None | 28.644 | 28.606 | 0.048 |   | FALSE | 0.15 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | cyp1a | UNKNOWN | SYBR | None | 28.552 | 28.606 | 0.048 |   | FALSE | 0.15 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | cyp1a | UNKNOWN | SYBR | None | 28.622 | 28.606 | 0.048 |   | FALSE | 0.15 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | cyp1a | UNKNOWN | SYBR | None | 29.018 | 28.901 | 0.103 |   | FALSE | 0.15 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | cyp1a | UNKNOWN | SYBR | None | 28.865 | 28.901 | 0.103 |   | FALSE | 0.15 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | cyp1a | UNKNOWN | SYBR | None | 28.821 | 28.901 | 0.103 |   | FALSE | 0.15 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | cyp1a | UNKNOWN | SYBR | None | 27.798 | 27.767 | 0.032 |   | FALSE | 0.15 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | cyp1a | UNKNOWN | SYBR | None | 27.735 | 27.767 | 0.032 |   | FALSE | 0.15 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | cyp1a | UNKNOWN | SYBR | None | 27.768 | 27.767 | 0.032 |   | FALSE | 0.15 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | cyp1a | UNKNOWN | SYBR | None | 28.1 | 28.149 | 0.055 |   | FALSE | 0.15 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | cyp1a | UNKNOWN | SYBR | None | 28.139 | 28.149 | 0.055 |   | FALSE | 0.15 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | cyp1a | UNKNOWN | SYBR | None | 28.209 | 28.149 | 0.055 |   | FALSE | 0.15 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | cyp1a | UNKNOWN | SYBR | None | 27.531 | 27.546 | 0.025 |   | FALSE | 0.15 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | cyp1a | UNKNOWN | SYBR | None | 27.533 | 27.546 | 0.025 |   | FALSE | 0.15 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | cyp1a | UNKNOWN | SYBR | None | 27.575 | 27.546 | 0.025 |   | FALSE | 0.15 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | cyp1a | UNKNOWN | SYBR | None | 28.239 | 28.252 | 0.064 |   | FALSE | 0.15 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | cyp1a | UNKNOWN | SYBR | None | 28.322 | 28.252 | 0.064 |   | FALSE | 0.15 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | cyp1a | UNKNOWN | SYBR | None | 28.196 | 28.252 | 0.064 |   | FALSE | 0.15 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | cyp1a | UNKNOWN | SYBR | None | 26.334 | 26.364 | 0.077 |   | FALSE | 0.15 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | cyp1a | UNKNOWN | SYBR | None | 26.451 | 26.364 | 0.077 |   | FALSE | 0.15 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P5**

| Plate P5 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| gstp1 | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| gstp1 | \* Experiment Barcode | QS5-26-0015 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P5\_gstp1.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P5\_gstp1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0015 | \* Experiment Run End Time | 2026-01-07 12:52:20 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | RHOWARD |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | gstp1 | UNKNOWN | SYBR | None | 24.893 | 24.89 | 0.017 |   | FALSE | 0.15 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | gstp1 | UNKNOWN | SYBR | None | 24.872 | 24.89 | 0.017 |   | FALSE | 0.15 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | gstp1 | UNKNOWN | SYBR | None | 24.906 | 24.89 | 0.017 |   | FALSE | 0.15 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | gstp1 | UNKNOWN | SYBR | None | 24.589 | 24.269 | 0.577 |   | FALSE | 0.15 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | gstp1 | UNKNOWN | SYBR | None | 24.615 | 24.269 | 0.577 |   | FALSE | 0.15 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | gstp1 | UNKNOWN | SYBR | None | 23.603 | 24.269 | 0.577 |   | FALSE | 0.15 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | gstp1 | UNKNOWN | SYBR | None | 24.87 | 24.857 | 0.012 |   | FALSE | 0.15 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | gstp1 | UNKNOWN | SYBR | None | 24.85 | 24.857 | 0.012 |   | FALSE | 0.15 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | gstp1 | UNKNOWN | SYBR | None | 24.85 | 24.857 | 0.012 |   | FALSE | 0.15 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | gstp1 | UNKNOWN | SYBR | None | 24.639 | 24.605 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | gstp1 | UNKNOWN | SYBR | None | 24.64 | 24.605 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | gstp1 | UNKNOWN | SYBR | None | 24.535 | 24.605 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | gstp1 | UNKNOWN | SYBR | None | 24.939 | 25.034 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | gstp1 | UNKNOWN | SYBR | None | 25.05 | 25.034 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | gstp1 | UNKNOWN | SYBR | None | 25.113 | 25.034 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | gstp1 | UNKNOWN | SYBR | None | 24.794 | 24.737 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | gstp1 | UNKNOWN | SYBR | None | 24.69 | 24.737 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | gstp1 | UNKNOWN | SYBR | None | 24.726 | 24.737 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | gstp1 | UNKNOWN | SYBR | None | 24.664 | 24.739 | 0.08 |   | FALSE | 0.15 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | gstp1 | UNKNOWN | SYBR | None | 24.731 | 24.739 | 0.08 |   | FALSE | 0.15 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | gstp1 | UNKNOWN | SYBR | None | 24.823 | 24.739 | 0.08 |   | FALSE | 0.15 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | gstp1 | UNKNOWN | SYBR | None | 25.233 | 25.242 | 0.008 |   | FALSE | 0.15 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | gstp1 | UNKNOWN | SYBR | None | 25.245 | 25.242 | 0.008 |   | FALSE | 0.15 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | gstp1 | UNKNOWN | SYBR | None | 25.247 | 25.242 | 0.008 |   | FALSE | 0.15 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | gstp1 | UNKNOWN | SYBR | None | 24.487 | 24.483 | 0.081 |   | FALSE | 0.15 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | gstp1 | UNKNOWN | SYBR | None | 24.401 | 24.483 | 0.081 |   | FALSE | 0.15 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | gstp1 | UNKNOWN | SYBR | None | 24.562 | 24.483 | 0.081 |   | FALSE | 0.15 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | gstp1 | UNKNOWN | SYBR | None | 24.214 | 24.357 | 0.124 |   | FALSE | 0.15 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | gstp1 | UNKNOWN | SYBR | None | 24.437 | 24.357 | 0.124 |   | FALSE | 0.15 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | gstp1 | UNKNOWN | SYBR | None | 24.421 | 24.357 | 0.124 |   | FALSE | 0.15 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | gstp1 | UNKNOWN | SYBR | None | 24.318 | 24.26 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | gstp1 | UNKNOWN | SYBR | None | 24.237 | 24.26 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | gstp1 | UNKNOWN | SYBR | None | 24.225 | 24.26 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | gstp1 | UNKNOWN | SYBR | None | 24.727 | 24.628 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | gstp1 | UNKNOWN | SYBR | None | 24.6 | 24.628 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | gstp1 | UNKNOWN | SYBR | None | 24.558 | 24.628 | 0.088 |   | FALSE | 0.15 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | gstp1 | UNKNOWN | SYBR | None | 23.38 | 23.402 | 0.019 |   | FALSE | 0.15 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | gstp1 | UNKNOWN | SYBR | None | 23.414 | 23.402 | 0.019 |   | FALSE | 0.15 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P6**

| Plate P6 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| hsp70l | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| hsp70l | \* Experiment Barcode | QS5-26-0016 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P6\_hsp70l.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P6\_hsp70l |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0016 | \* Experiment Run End Time | 2026-01-07 15:31:30 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | RHOWARD |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | hsp70l | UNKNOWN | SYBR | None | 26.282 | 26.332 | 0.043 |   | FALSE | 0.15 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | hsp70l | UNKNOWN | SYBR | None | 26.357 | 26.332 | 0.043 |   | FALSE | 0.15 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | hsp70l | UNKNOWN | SYBR | None | 26.357 | 26.332 | 0.043 |   | FALSE | 0.15 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | hsp70l | UNKNOWN | SYBR | None | 25.647 | 25.625 | 0.049 |   | FALSE | 0.15 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | hsp70l | UNKNOWN | SYBR | None | 25.569 | 25.625 | 0.049 |   | FALSE | 0.15 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | hsp70l | UNKNOWN | SYBR | None | 25.658 | 25.625 | 0.049 |   | FALSE | 0.15 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | hsp70l | UNKNOWN | SYBR | None | 26.467 | 26.431 | 0.031 |   | FALSE | 0.15 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | hsp70l | UNKNOWN | SYBR | None | 26.412 | 26.431 | 0.031 |   | FALSE | 0.15 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | hsp70l | UNKNOWN | SYBR | None | 26.415 | 26.431 | 0.031 |   | FALSE | 0.15 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | hsp70l | UNKNOWN | SYBR | None | 26.163 | 26.183 | 0.054 |   | FALSE | 0.15 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | hsp70l | UNKNOWN | SYBR | None | 26.142 | 26.183 | 0.054 |   | FALSE | 0.15 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | hsp70l | UNKNOWN | SYBR | None | 26.245 | 26.183 | 0.054 |   | FALSE | 0.15 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | hsp70l | UNKNOWN | SYBR | None | 26.824 | 26.755 | 0.108 |   | FALSE | 0.15 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | hsp70l | UNKNOWN | SYBR | None | 26.81 | 26.755 | 0.108 |   | FALSE | 0.15 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | hsp70l | UNKNOWN | SYBR | None | 26.631 | 26.755 | 0.108 |   | FALSE | 0.15 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | hsp70l | UNKNOWN | SYBR | None | 25.801 | 25.766 | 0.038 |   | FALSE | 0.15 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | hsp70l | UNKNOWN | SYBR | None | 25.77 | 25.766 | 0.038 |   | FALSE | 0.15 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | hsp70l | UNKNOWN | SYBR | None | 25.726 | 25.766 | 0.038 |   | FALSE | 0.15 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | hsp70l | UNKNOWN | SYBR | None | 25.188 | 25.191 | 0.041 |   | FALSE | 0.15 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | hsp70l | UNKNOWN | SYBR | None | 25.234 | 25.191 | 0.041 |   | FALSE | 0.15 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | hsp70l | UNKNOWN | SYBR | None | 25.152 | 25.191 | 0.041 |   | FALSE | 0.15 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | hsp70l | UNKNOWN | SYBR | None | 25.977 | 26.013 | 0.046 |   | FALSE | 0.15 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | hsp70l | UNKNOWN | SYBR | None | 25.997 | 26.013 | 0.046 |   | FALSE | 0.15 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | hsp70l | UNKNOWN | SYBR | None | 26.065 | 26.013 | 0.046 |   | FALSE | 0.15 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | hsp70l | UNKNOWN | SYBR | None | 26.614 | 26.591 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | hsp70l | UNKNOWN | SYBR | None | 26.609 | 26.591 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | hsp70l | UNKNOWN | SYBR | None | 26.551 | 26.591 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | hsp70l | UNKNOWN | SYBR | None | 26.504 | 26.543 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | hsp70l | UNKNOWN | SYBR | None | 26.551 | 26.543 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | hsp70l | UNKNOWN | SYBR | None | 26.573 | 26.543 | 0.035 |   | FALSE | 0.15 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | hsp70l | UNKNOWN | SYBR | None | 27.268 | 26.454 | 0.784 |   | FALSE | 0.15 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | hsp70l | UNKNOWN | SYBR | None | 26.391 | 26.454 | 0.784 |   | FALSE | 0.15 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | hsp70l | UNKNOWN | SYBR | None | 25.704 | 26.454 | 0.784 |   | FALSE | 0.15 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | hsp70l | UNKNOWN | SYBR | None | 26.966 | 26.952 | 0.047 |   | FALSE | 0.15 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | hsp70l | UNKNOWN | SYBR | None | 26.9 | 26.952 | 0.047 |   | FALSE | 0.15 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | hsp70l | UNKNOWN | SYBR | None | 26.99 | 26.952 | 0.047 |   | FALSE | 0.15 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | hsp70l | UNKNOWN | SYBR | None | 26.191 | 26.262 | 0.073 |   | FALSE | 0.15 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | hsp70l | UNKNOWN | SYBR | None | 26.258 | 26.262 | 0.073 |   | FALSE | 0.15 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P7**

| Plate P7 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| cyp19a1b | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| cyp19a1b | \* Experiment Barcode | QS5-26-0017 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P7\_cyp19a1b.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P7\_cyp19a1b |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0017 | \* Experiment Run End Time | 2026-01-08 10:29:55 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | OWHEELER |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.464 | 29.522 | 0.083 |   | FALSE | 0.15 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.617 | 29.522 | 0.083 |   | FALSE | 0.15 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.484 | 29.522 | 0.083 |   | FALSE | 0.15 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | cyp19a1b | UNKNOWN | SYBR | None | 29.068 | 29.092 | 0.027 |   | FALSE | 0.15 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | cyp19a1b | UNKNOWN | SYBR | None | 29.122 | 29.092 | 0.027 |   | FALSE | 0.15 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | cyp19a1b | UNKNOWN | SYBR | None | 29.087 | 29.092 | 0.027 |   | FALSE | 0.15 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.082 | 29.136 | 0.05 |   | FALSE | 0.15 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.148 | 29.136 | 0.05 |   | FALSE | 0.15 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.179 | 29.136 | 0.05 |   | FALSE | 0.15 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | cyp19a1b | UNKNOWN | SYBR | None | 29.314 | 29.257 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | cyp19a1b | UNKNOWN | SYBR | None | 29.241 | 29.257 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | cyp19a1b | UNKNOWN | SYBR | None | 29.216 | 29.257 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.444 | 29.5 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.511 | 29.5 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | cyp19a1b | UNKNOWN | SYBR | None | 29.544 | 29.5 | 0.051 |   | FALSE | 0.15 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.793 | 28.811 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.878 | 28.811 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.762 | 28.811 | 0.06 |   | FALSE | 0.15 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.28 | 29.296 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.356 | 29.296 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | cyp19a1b | UNKNOWN | SYBR | None | 29.253 | 29.296 | 0.053 |   | FALSE | 0.15 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | cyp19a1b | UNKNOWN | SYBR | None | 29.05 | 29.039 | 0.072 |   | FALSE | 0.15 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | cyp19a1b | UNKNOWN | SYBR | None | 28.962 | 29.039 | 0.072 |   | FALSE | 0.15 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | cyp19a1b | UNKNOWN | SYBR | None | 29.104 | 29.039 | 0.072 |   | FALSE | 0.15 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | cyp19a1b | UNKNOWN | SYBR | None | 28.236 | 28.197 | 0.07 |   | FALSE | 0.15 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | cyp19a1b | UNKNOWN | SYBR | None | 28.117 | 28.197 | 0.07 |   | FALSE | 0.15 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | cyp19a1b | UNKNOWN | SYBR | None | 28.239 | 28.197 | 0.07 |   | FALSE | 0.15 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.211 | 28.2 | 0.067 |   | FALSE | 0.15 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.128 | 28.2 | 0.067 |   | FALSE | 0.15 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | cyp19a1b | UNKNOWN | SYBR | None | 28.26 | 28.2 | 0.067 |   | FALSE | 0.15 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | cyp19a1b | UNKNOWN | SYBR | None | 27.558 | 27.57 | 0.023 |   | FALSE | 0.15 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | cyp19a1b | UNKNOWN | SYBR | None | 27.555 | 27.57 | 0.023 |   | FALSE | 0.15 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | cyp19a1b | UNKNOWN | SYBR | None | 27.597 | 27.57 | 0.023 |   | FALSE | 0.15 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | cyp19a1b | UNKNOWN | SYBR | None | 28.832 | 28.82 | 0.044 |   | FALSE | 0.15 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | cyp19a1b | UNKNOWN | SYBR | None | 28.771 | 28.82 | 0.044 |   | FALSE | 0.15 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | cyp19a1b | UNKNOWN | SYBR | None | 28.857 | 28.82 | 0.044 |   | FALSE | 0.15 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | cyp19a1b | UNKNOWN | SYBR | None | 26.771 | 26.811 | 0.047 |   | FALSE | 0.15 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | cyp19a1b | UNKNOWN | SYBR | None | 26.863 | 26.811 | 0.047 |   | FALSE | 0.15 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P8**

| Plate P8 | \* Block Type | 96-Well 0.2-mL Block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Click C1, then Paste Special &gt; Values | \* Calibration Background is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Calibration Normalization FAM-ROX is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in Setup | \* Calibration ROI is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| vtg1 | \* Calibration Uniformity is expired | No |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene in this export | \* Chemistry | SYBR\_GREEN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| vtg1 | \* Experiment Barcode | QS5-26-0018 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells read | \* Experiment Comment | Panel ZF-ENV-5 / 10 uL rxn / 2 uL cDNA 1:10 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 96 of 96 | \* Experiment File Name | SB-2531\_P8\_vtg1.eds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode | \* Experiment Name | SB-2531\_P8\_vtg1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| QS5-26-0018 | \* Experiment Run End Time | 2026-01-08 12:59:44 CST |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paste check | \* Experiment Type | Relative Standard Curve |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OK | \* Instrument Name | QS5-BENCH2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Serial Number | 272510884 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Instrument Type | QuantStudio(TM) 5 System |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Passive Reference | ROX |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Quantification Cycle Method | Ct |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Signal Smoothing On | true |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* Stage/ Cycle where Analysis is performed | Stage 2, Step 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \* User Name | OWHEELER |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | \[Results\] |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | Well Position | Omit | Sample Name | Target Name | Task | Reporter | Quencher | CT | Ct Mean | Ct SD | Quantity | Automatic Ct Threshold | Ct Threshold | Automatic Baseline |
|   | 1 | A1 | FALSE | 2531-DW-1 | vtg1 | UNKNOWN | SYBR | None | Undetermined | 37.837 | 0.799 |   | FALSE | 0.15 | TRUE |
|   | 2 | A2 | FALSE | 2531-DW-1 | vtg1 | UNKNOWN | SYBR | None | 38.402 | 37.837 | 0.799 |   | FALSE | 0.15 | TRUE |
|   | 3 | A3 | FALSE | 2531-DW-1 | vtg1 | UNKNOWN | SYBR | None | 37.272 | 37.837 | 0.799 |   | FALSE | 0.15 | TRUE |
|   | 4 | A4 | FALSE | 2531-DW-2 | vtg1 | UNKNOWN | SYBR | None | 36.546 | 36.562 | 0.383 |   | FALSE | 0.15 | TRUE |
|   | 5 | A5 | FALSE | 2531-DW-2 | vtg1 | UNKNOWN | SYBR | None | 36.952 | 36.562 | 0.383 |   | FALSE | 0.15 | TRUE |
|   | 6 | A6 | FALSE | 2531-DW-2 | vtg1 | UNKNOWN | SYBR | None | 36.187 | 36.562 | 0.383 |   | FALSE | 0.15 | TRUE |
|   | 7 | A7 | FALSE | 2531-DW-3 | vtg1 | UNKNOWN | SYBR | None | 36.945 | 36.742 | 0.403 |   | FALSE | 0.15 | TRUE |
|   | 8 | A8 | FALSE | 2531-DW-3 | vtg1 | UNKNOWN | SYBR | None | 36.278 | 36.742 | 0.403 |   | FALSE | 0.15 | TRUE |
|   | 9 | A9 | FALSE | 2531-DW-3 | vtg1 | UNKNOWN | SYBR | None | 37.004 | 36.742 | 0.403 |   | FALSE | 0.15 | TRUE |
|   | 10 | A10 | FALSE | 2531-DW-4 | vtg1 | UNKNOWN | SYBR | None | 35.897 | 35.919 | 0.148 |   | FALSE | 0.15 | TRUE |
|   | 11 | A11 | FALSE | 2531-DW-4 | vtg1 | UNKNOWN | SYBR | None | 35.783 | 35.919 | 0.148 |   | FALSE | 0.15 | TRUE |
|   | 12 | A12 | FALSE | 2531-DW-4 | vtg1 | UNKNOWN | SYBR | None | 36.077 | 35.919 | 0.148 |   | FALSE | 0.15 | TRUE |
|   | 13 | B1 | FALSE | 2531-W10-1 | vtg1 | UNKNOWN | SYBR | None | 38.327 | 37.685 | 0.638 |   | FALSE | 0.15 | TRUE |
|   | 14 | B2 | FALSE | 2531-W10-1 | vtg1 | UNKNOWN | SYBR | None | 37.052 | 37.685 | 0.638 |   | FALSE | 0.15 | TRUE |
|   | 15 | B3 | FALSE | 2531-W10-1 | vtg1 | UNKNOWN | SYBR | None | 37.676 | 37.685 | 0.638 |   | FALSE | 0.15 | TRUE |
|   | 16 | B4 | FALSE | 2531-W10-2 | vtg1 | UNKNOWN | SYBR | None | 35.799 | 35.951 | 0.142 |   | FALSE | 0.15 | TRUE |
|   | 17 | B5 | FALSE | 2531-W10-2 | vtg1 | UNKNOWN | SYBR | None | 35.975 | 35.951 | 0.142 |   | FALSE | 0.15 | TRUE |
|   | 18 | B6 | FALSE | 2531-W10-2 | vtg1 | UNKNOWN | SYBR | None | 36.08 | 35.951 | 0.142 |   | FALSE | 0.15 | TRUE |
|   | 19 | B7 | FALSE | 2531-W10-3 | vtg1 | UNKNOWN | SYBR | None | 37.309 | 36.709 | 0.607 |   | FALSE | 0.15 | TRUE |
|   | 20 | B8 | FALSE | 2531-W10-3 | vtg1 | UNKNOWN | SYBR | None | 36.722 | 36.709 | 0.607 |   | FALSE | 0.15 | TRUE |
|   | 21 | B9 | FALSE | 2531-W10-3 | vtg1 | UNKNOWN | SYBR | None | 36.095 | 36.709 | 0.607 |   | FALSE | 0.15 | TRUE |
|   | 22 | B10 | FALSE | 2531-W10-4 | vtg1 | UNKNOWN | SYBR | None | 36.124 | 35.847 | 0.436 |   | FALSE | 0.15 | TRUE |
|   | 23 | B11 | FALSE | 2531-W10-4 | vtg1 | UNKNOWN | SYBR | None | 35.345 | 35.847 | 0.436 |   | FALSE | 0.15 | TRUE |
|   | 24 | B12 | FALSE | 2531-W10-4 | vtg1 | UNKNOWN | SYBR | None | 36.072 | 35.847 | 0.436 |   | FALSE | 0.15 | TRUE |
|   | 25 | C1 | FALSE | 2531-W100-1 | vtg1 | UNKNOWN | SYBR | None | 35.936 | 36.15 | 0.685 |   | FALSE | 0.15 | TRUE |
|   | 26 | C2 | FALSE | 2531-W100-1 | vtg1 | UNKNOWN | SYBR | None | 36.916 | 36.15 | 0.685 |   | FALSE | 0.15 | TRUE |
|   | 27 | C3 | FALSE | 2531-W100-1 | vtg1 | UNKNOWN | SYBR | None | 35.597 | 36.15 | 0.685 |   | FALSE | 0.15 | TRUE |
|   | 28 | C4 | FALSE | 2531-W100-2 | vtg1 | UNKNOWN | SYBR | None | 35.913 | 36.335 | 0.773 |   | FALSE | 0.15 | TRUE |
|   | 29 | C5 | FALSE | 2531-W100-2 | vtg1 | UNKNOWN | SYBR | None | 37.227 | 36.335 | 0.773 |   | FALSE | 0.15 | TRUE |
|   | 30 | C6 | FALSE | 2531-W100-2 | vtg1 | UNKNOWN | SYBR | None | 35.864 | 36.335 | 0.773 |   | FALSE | 0.15 | TRUE |
|   | 31 | C7 | FALSE | 2531-W100-3 | vtg1 | UNKNOWN | SYBR | None | 35.328 | 35.542 | 0.377 |   | FALSE | 0.15 | TRUE |
|   | 32 | C8 | FALSE | 2531-W100-3 | vtg1 | UNKNOWN | SYBR | None | 35.321 | 35.542 | 0.377 |   | FALSE | 0.15 | TRUE |
|   | 33 | C9 | FALSE | 2531-W100-3 | vtg1 | UNKNOWN | SYBR | None | 35.978 | 35.542 | 0.377 |   | FALSE | 0.15 | TRUE |
|   | 34 | C10 | FALSE | 2531-W100-4 | vtg1 | UNKNOWN | SYBR | None | 36.879 | 37.218 | 0.447 |   | FALSE | 0.15 | TRUE |
|   | 35 | C11 | FALSE | 2531-W100-4 | vtg1 | UNKNOWN | SYBR | None | 37.051 | 37.218 | 0.447 |   | FALSE | 0.15 | TRUE |
|   | 36 | C12 | FALSE | 2531-W100-4 | vtg1 | UNKNOWN | SYBR | None | 37.724 | 37.218 | 0.447 |   | FALSE | 0.15 | TRUE |
|   | 37 | D1 | FALSE | 2531-W1000-1 | vtg1 | UNKNOWN | SYBR | None | 32.636 | 32.806 | 0.15 |   | FALSE | 0.15 | TRUE |
|   | 38 | D2 | FALSE | 2531-W1000-1 | vtg1 | UNKNOWN | SYBR | None | 32.919 | 32.806 | 0.15 |   | FALSE | 0.15 | TRUE |

… (58 more rows and more columns in the original file)

**Sheet: P9**

- Plate P9
- Click C1, then Paste Special &gt; Values
- Gene in Setup
- none
- Gene in this export
- none
- Wells read
- none
- Barcode
- none
- Paste check
- Empty

**Sheet: P10**

- Plate P10
- Click C1, then Paste Special &gt; Values
- Gene in Setup
- none
- Gene in this export
- none
- Wells read
- none
- Barcode
- none
- Paste check
- Empty

… (12 more sheets in the original file: P11, P12, Results, Checks, Exclusions, SOP limits, Plates, Wells, Sets, Norm, Stats, Figure data)
