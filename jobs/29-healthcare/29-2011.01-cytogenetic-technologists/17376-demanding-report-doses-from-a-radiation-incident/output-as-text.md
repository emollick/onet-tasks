# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBL-R-26-004\_calculations\_DRAFT.xlsx

[Open the file](output/CBL-R-26-004_calculations_DRAFT.xlsx) · Excel workbook, 367 KB

**Sheet: Read me**

| CBL-R-26-004 calculation workbook |   |
|---|---|
| IR-2025-118, accessions CBL-25-0207 to 0214. DRAFT, for Quality Assurance check. Accession numbers only. |   |
| What it does | Goes from the individual cell counts to every dose and limit quoted in report CBL-R-26-004 and in the Board summary. Every result is a live formula. |
| Order to check | Inputs &gt; Cells &gt; Counts &gt; Dose &gt; Partial body &gt; Position and badge &gt; December &gt; Quoted |
| Colours | Blue text = typed in from a source document. Black = formula or label. Green fill = value that is quoted. |
| 1. Which cells count | First-division (M1) cells with a complete chromosome count. Each sample then gives exactly 500 cells (1,000 for 0210), which matches the scoring target. |
| 2. Column F of Cells | "Centromeres missing" = the count on the scoring sheet subtracted from that sample's own modal (complete) count. 0 = complete. Check it against form CBL-F-011, which holds the raw counts and the readers' comments. Cell numbers are the same. |
| 3. Dicentric equivalents | Dicentric = 1, tricentric = 2, as in certificate CBL-CC-07. Centric rings are counted but not used; the curve was fitted without them. |
| 4. Dose | CBL-CC-07 solved for D: Y = C + aD + G b D². G = 1 for exposures short against the repair time. |
| 5. 95% limits | Merkle method in the IAEA manual: exact 95% Poisson limits on the count, read against the 95% confidence band of the curve (full covariance matrix). This includes both errors, so cover is at least 95%. Each limit is solved by iteration in plain view, with a residual that must be zero. Limits from … |
| 6. 0210 | Exposed for 8.1 h. The squared term is reduced by the G function (repair time constant t0 = 2 h). t0 of 1.5 h and 3 h are run as a sensitivity test. |
| 7. 0207 | Dicentrics are unevenly spread over the cells (u above 1.96), so the contaminated Poisson (Dolphin) method is used as well. |
| 8. 0208 | Cell 31 alone holds 7 of the 8 dicentric equivalents. It is set aside (column K of Cells) and the dose is taken from the other 499 cells. The result with it left in is shown, marked "not reported". |
| 9. 0209 | Counts are given. No dose is calculated, because the count cannot be assigned to the incident. Refer questions to the Laboratory Supervisor. |
| 10. Rounding | SOP-014 section 2.4: two decimals where the estimate is below 1 Gy, one decimal otherwise. Limits follow the estimate. |
| Constants not in the folder | t0 (2 h) and D0 (2.7 to 3.5 Gy) are the usual values in the IAEA manual, entered from general knowledge. Please verify them against the laboratory copy. |
| Checked by / date |   |

**Sheet: Quoted**

| Every dose and limit quoted, and where it comes from |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| R = report CBL-R-26-004. B = Board summary |   |   |   |   |   |   |   |   |
| Accession | Quantity | Calculated | Lower | Upper | As quoted | 95% limits as quoted | Quoted in | Source |
| CBL-25-0207 | Dose, average over the whole body | 1.0481 | 0.8115 | 1.3048 | 1.0 | 0.8 to 1.3 | R, B | Dose, column B |
| CBL-25-0207 | Dose to the part irradiated | 3.9032 | 2.6645 | 5.0286 | 3.9 | 2.7 to 5.0 | R, B | Partial body |
| CBL-25-0207 | Fraction of body in that part | 0.2696 | 0.2372 | 0.3021 | about a quarter to a third | 24% to 30% | R | Partial body |
| CBL-25-0207 | Skin at 0.2 m, illustration | 4.8172 |   |   | 5 |   | R | Position and badge |
| CBL-25-0208 | Dose | 0.0404 | 0 | 0.3166 | 0.04 | 0 to 0.32 | R, B | Dose, column D |
| CBL-25-0208 | Dose if cell 31 were left in (not a result) | 0.3509 | 0.1437 | 0.616 | 0.35 | 0.14 to 0.62 | R | Dose, column C |
| CBL-25-0208 | Upper limit if spread over the shift |   | 0 | 0.4459 |   | 0 to 0.45 | R | Dose, sensitivity |
| CBL-25-0209 | Dose | No dose given |   |   | none | none | R, B | Read me, item 9 |
| CBL-25-0210 | Dose | 0.9038 | 0.5946 | 1.2707 | 0.90 | 0.59 to 1.27 | R, B | Dose, column G |
| CBL-25-0210 | Dose if it had been a short exposure | 0.6448 | 0.4662 | 0.8395 | 0.64 | 0.47 to 0.84 | R | Dose, comparison |
| CBL-25-0210 | Dose if t0 is 3 h to 1.5 h |   | 0.8325 | 0.9629 |   | 0.83 to 0.96 | R | Dose, sensitivity (range of estimates, not limits) |
| CBL-25-0211 | Dose | 0.5901 | 0.3621 | 0.8496 | 0.59 | 0.36 to 0.85 | R, B | Dose, column J |
| CBL-25-0212 | Dose | 0 | 0 | 0.2345 | 0 | 0 to 0.23 | R, B | Dose, column K |
| CBL-25-0213 | Dose | 0.1038 | 0 | 0.377 | 0.10 | 0 to 0.38 | R, B | Dose, column L |
| CBL-25-0214 | Dose | 0.0403 | 0 | 0.3161 | 0.04 | 0 to 0.32 | R, B | Dose, column M |
| CBL-25-0210 | Position calculation | 0.9408 |   |   | 0.94 |   | R | Position and badge |
| CBL-25-0211 | Position calculation | 0.5429 |   |   | 0.54 |   | R | Position and badge |
| CBL-25-0212 | Position calculation, badge left on hook | 1.326 |   |   | 1.33 |   | R | Position and badge |
| CBL-25-0212 | Position calculation, the person at 1 m | 0.0904 |   |   | 0.09 |   | R | Position and badge |
| CBL-25-0213 | Position calculation | 0.0757 |   |   | 0.08 |   | R | Position and badge |
| CBL-25-0214 | Position calculation | 0.0734 |   |   | 0.07 |   | R | Position and badge |
| CBL-25-0207 | Badge reading, 1 Sv = 1 Gy | 0.612 |   |   | 0.61 |   | R | Position and badge |
| CBL-25-0208 | Badge reading, 1 Sv = 1 Gy | 0.0003 |   |   | 0.0003 |   | R | Position and badge |
| CBL-25-0209 | Badge reading, 1 Sv = 1 Gy | 0.0021 |   |   | 0.0021 |   | R | Position and badge |
| CBL-25-0210 | Badge reading, 1 Sv = 1 Gy | 0.905 |   |   | 0.91 |   | R | Position and badge |
| CBL-25-0211 | Badge reading, 1 Sv = 1 Gy | 0.522 |   |   | 0.52 |   | R | Position and badge |
| CBL-25-0212 | Badge reading, 1 Sv = 1 Gy | 1.31 |   |   | 1.31 |   | R | Position and badge |
| CBL-25-0213 | Badge reading, 1 Sv = 1 Gy | 0.0741 |   |   | 0.07 |   | R | Position and badge |
| All | Smallest dose seen 95% of the time, 500 cells | 0.2931 |   |   | 0.3 |   | R, B | Position and badge |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Typed from the certificate, badge file, chronology and door log |   |   |   |   |   |
| Quantity | Value | Standard error | Source |   |   |
| C (per cell) | 0.001 | 0.0003 | CBL-CC-07 s.2 |   |   |
| a, alpha (per Gy) | 0.0236 | 0.0038 | CBL-CC-07 s.2 |   |   |
| b, beta (per Gy²) | 0.0549 | 0.0024 | CBL-CC-07 s.2 |   |   |
| cov(C,a) | -0 |   | CBL-CC-07 s.2 |   |   |
| cov(C,b) | 0 |   | CBL-CC-07 s.2 |   |   |
| cov(a,b) | -0 |   | CBL-CC-07 s.2 |   |   |
| Confidence level | 0.95 |   | SOP-014 s.2.3 |   |   |
| R² = chi-squared (95%, 3 d.f.) | 7.8147 |   | Simultaneous band, 3 fitted coefficients |   |   |
| R | 2.7955 |   |   |   |   |
| t0, repair time constant (h) | 2 |   | IAEA manual, customary value |   |   |
| D0, low (Gy) | 2.7 |   | IAEA manual, loss of irradiated cells in culture |   |   |
| D0, high (Gy) | 3.5 |   | IAEA manual |   |   |
| Source dose rate at 1 m (Gy/h, in air) | 1.04 |   | Chronology issue 2, s.1 |   |   |
| Badge reading uncertainty, 1 s.d. | 0.1 |   | Badge file, 7 Jan 2026 |   |   |
| Check of the curve against the certificate data |   |   |   |   |   |
| Dose (Gy) | Cells | Dicentric equivalents | Yield | Fitted yield | (obs - exp)²/exp |
| 0 | 10050 | 10 | 0.001 | 0.001 | 0.0128 |
| 0.1 | 5012 | 17 | 0.0034 | 0.0039 | 0.2949 |
| 0.25 | 4020 | 40 | 0.01 | 0.0103 | 0.0454 |
| 0.5 | 3007 | 96 | 0.0319 | 0.0265 | 3.3606 |
| 0.75 | 2016 | 96 | 0.0476 | 0.0495 | 0.1504 |
| 1 | 1510 | 114 | 0.0755 | 0.0795 | 0.2985 |
| 1.5 | 1004 | 153 | 0.1524 | 0.1599 | 0.3527 |
| 2 | 752 | 194 | 0.258 | 0.2678 | 0.2687 |
| 3 | 405 | 228 | 0.563 | 0.5659 | 0.006 |
| 4 | 302 | 299 | 0.9901 | 0.9738 | 0.0825 |
| 5 | 201 | 307 | 1.5274 | 1.4915 | 0.1737 |
| Chi-squared, 8 d.f. (certificate: 5.05) |   |   |   |   | 5.0462 |

**Sheet: Cells**

| Cell-by-cell counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from scoring sheets CBL-F-011. Columns L to O are formulas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | Cell no. | Slide | Reader | Division | Centromeres missing | Dicentric | Tricentric | Centric ring | Acentric | Set aside (multi-aberrant) | Eligible (M1 and complete) | Dicentric equivalents | Eligible dic. equiv. | Squared |
| CBL-25-0207 | 1 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 2 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 3 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 4 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 5 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 6 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 7 | A | CN | M1 | 0 | 2 | 0 | 0 | 2 | 0 | 1 | 2 | 2 | 4 |
| CBL-25-0207 | 8 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 9 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 10 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 11 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 12 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 13 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 14 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 15 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 16 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 17 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 18 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 19 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 20 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 21 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 22 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 23 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 24 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 25 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 26 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 27 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 28 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 29 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 30 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 31 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 32 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 33 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 34 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 35 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 36 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 37 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 38 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 39 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 40 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 41 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 42 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 43 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 44 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 45 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 46 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 47 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 48 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 49 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 50 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 51 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 52 | A | CN | M2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CBL-25-0207 | 53 | A | CN | M1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 54 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 55 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| CBL-25-0207 | 56 | A | CN | M1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CBL-25-0207 | 57 | A | CN | M1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

… (4,715 more rows in the original file)

**Sheet: Counts**

| Counts per sample |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All formulas, from Cells. Each sample has its own block of rows in Cells |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | First row in Cells | Last row in Cells | Cells examined | Second division (M2), left out | M1 but incomplete, left out | Cells used | Dicentrics | Tricentrics | Centric rings | Acentrics | Dicentric equivalents, X | Yield, X / cells | Variance / mean | u (over 1.96 = uneven) | Cells with 0 |
| CBL-25-0207 | 5 | 534 | 530 | 13 | 17 | 500 | 39 | 2 | 2 | 57 | 43 | 0.086 | 1.8479 | 13.552 | 472 |
| CBL-25-0208 | 535 | 1064 | 530 | 11 | 19 | 500 | 6 | 1 | 1 | 16 | 8 | 0.016 | 6.2465 | 88.5932 | 498 |
| CBL-25-0208 without cell 31 | 535 | 1064 | 529 | 11 | 19 | 499 | 1 | 0 | 0 | 5 | 1 | 0.002 | 1 | n/a | 498 |
| CBL-25-0209 | 1065 | 1595 | 531 | 15 | 16 | 500 | 14 | 0 | 1 | 15 | 14 | 0.028 | 1.6897 | 11.3049 | 490 |
| CBL-25-0210 | 1596 | 2660 | 1065 | 34 | 31 | 1000 | 39 | 0 | 1 | 55 | 39 | 0.039 | 1.0133 | 0.301 | 962 |
| CBL-25-0211 | 2661 | 3190 | 530 | 12 | 18 | 500 | 17 | 0 | 0 | 22 | 17 | 0.034 | 1.0858 | 1.3973 | 484 |
| CBL-25-0212 | 3191 | 3721 | 531 | 10 | 21 | 500 | 0 | 0 | 0 | 3 | 0 | 0 | n/a | n/a | 500 |
| CBL-25-0213 | 3722 | 4250 | 529 | 14 | 15 | 500 | 2 | 0 | 0 | 6 | 2 | 0.004 | 0.998 | -0.0448 | 498 |
| CBL-25-0214 | 4251 | 4776 | 526 | 9 | 17 | 500 | 1 | 0 | 0 | 3 | 1 | 0.002 | 1 | n/a | 499 |
| u tests whether dicentrics are spread over the cells as chance would spread them (Poisson). 0207 fails: many cells carry 2, 3 or 4. 0208 fails only because of cell 31. 0209 also fails; no dose is calculated for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected for even exposure, 0207 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cells with two or more dicentrics, seen |   |   | 11 |   |   |   |   |   |   |   |   |   |   |   |   |
| Cells with two or more, expected if even |   |   | 1.7463 |   |   |   |   |   |   |   |   |   |   |   |   |
| Agreement between readers (eligible cells, dicentric equivalents per cell) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | CN cells | CN dic. equiv. | CN yield | DH cells | DH dic. equiv. | DH yield |   |   |   |   |   |   |   |   |   |
| CBL-25-0207 | 280 | 25 | 0.0893 | 220 | 18 | 0.0818 |   |   |   |   |   |   |   |   |   |
| CBL-25-0208 | 282 | 7 | 0.0248 | 218 | 1 | 0.0046 |   |   |   |   |   |   |   |   |   |
| CBL-25-0208 without cell 31 | 281 | 0 | 0 | 218 | 1 | 0.0046 |   |   |   |   |   |   |   |   |   |
| CBL-25-0209 | 278 | 8 | 0.0288 | 222 | 6 | 0.027 |   |   |   |   |   |   |   |   |   |
| CBL-25-0210 | 505 | 18 | 0.0356 | 495 | 21 | 0.0424 |   |   |   |   |   |   |   |   |   |
| CBL-25-0211 | 284 | 8 | 0.0282 | 216 | 9 | 0.0417 |   |   |   |   |   |   |   |   |   |
| CBL-25-0212 | 283 | 0 | 0 | 217 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| CBL-25-0213 | 281 | 1 | 0.0036 | 219 | 1 | 0.0046 |   |   |   |   |   |   |   |   |   |
| CBL-25-0214 | 286 | 1 | 0.0035 | 214 | 0 | 0 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Dose**

| Dose and 95% limits, whole body |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per estimate. Same formulas in every column. Green = quoted |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | CBL-25-0207 | CBL-25-0208 | CBL-25-0208 | CBL-25-0208 | CBL-25-0210 | CBL-25-0210 | CBL-25-0210 | CBL-25-0210 | CBL-25-0211 | CBL-25-0212 | CBL-25-0213 | CBL-25-0214 | CBL-25-0214 |
| Basis | Whole-body average | All 500 cells | Without cell 31 | Without cell 31, spread over shift | As if short exposure | Spread over 8.1 h | t0 = 1.5 h | t0 = 3 h | Whole body | Whole body | Whole body | Whole body | Spread over 0.72 h |
| Use | Reported | Not reported | Reported | Sensitivity | Comparison | Reported | Sensitivity | Sensitivity | Reported | Reported | Reported | Reported | Sensitivity |
| Cells, N | 500 | 500 | 499 | 499 | 1000 | 1000 | 1000 | 1000 | 500 | 500 | 500 | 500 | 500 |
| Dicentric equivalents, X | 43 | 8 | 1 | 1 | 39 | 39 | 39 | 39 | 17 | 0 | 2 | 1 | 1 |
| Exposure time, h (blank = short) |   |   |   | 8.6269 |   | 8.1417 | 8.1417 | 8.1417 |   |   |   |   | 0.7231 |
| t0, h | 2 | 2 | 2 | 2 | 2 | 2 | 1.5 | 3 | 2 | 2 | 2 | 2 | 2 |
| G | 1 | 1 | 1 | 0.3576 | 1 | 0.3727 | 0.3009 | 0.4834 | 1 | 1 | 1 | 1 | 0.8896 |
| Yield, Y = X/N | 0.086 | 0.016 | 0.002 | 0.002 | 0.039 | 0.039 | 0.039 | 0.039 | 0.034 | 0 | 0.004 | 0.002 | 0.002 |
| Expected background count, C x N | 0.48 | 0.48 | 0.479 | 0.479 | 0.96 | 0.96 | 0.96 | 0.96 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 |
| Chance of X or more from background | 0 | 0 | 0.3806 | 0.3806 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0842 | 0.3812 | 0.3812 |
| DOSE, Gy | 1.0481 | 0.3509 | 0.0404 | 0.0427 | 0.6448 | 0.9038 | 0.9629 | 0.8325 | 0.5901 | 0 | 0.1038 | 0.0403 | 0.0406 |
| Poisson lower limit of X | 31.1193 | 3.4538 | 0.0253 | 0.0253 | 27.7328 | 27.7328 | 27.7328 | 27.7328 | 9.9031 | 0 | 0.2422 | 0.0253 | 0.0253 |
| Poisson upper limit of X | 57.9207 | 15.7632 | 5.5716 | 5.5716 | 53.3143 | 53.3143 | 53.3143 | 53.3143 | 27.2186 | 3.6889 | 7.2247 | 5.5716 | 5.5716 |
| Y lower | 0.0622 | 0.0069 | 0.0001 | 0.0001 | 0.0277 | 0.0277 | 0.0277 | 0.0277 | 0.0198 | 0 | 0.0005 | 0.0001 | 0.0001 |
| Y upper | 0.1158 | 0.0315 | 0.0112 | 0.0112 | 0.0533 | 0.0533 | 0.0533 | 0.0533 | 0.0544 | 0.0074 | 0.0144 | 0.0111 | 0.0111 |
| Counting error only: lower, Gy | 0.8632 | 0.1782 | 0 | 0 | 0.5157 | 0.7043 | 0.7455 | 0.6538 | 0.4091 | 0 | 0 | 0 | 0 |
| Counting error only: upper, Gy | 1.2475 | 0.5616 | 0.2668 | 0.3376 | 0.785 | 1.1237 | 1.2039 | 1.0286 | 0.7952 | 0.1889 | 0.3253 | 0.2664 | 0.275 |
| Lower limit: D where the upper curve band = Y lower |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 0 | 0.8632 | 0.1782 | 0 | 0 | 0.5157 | 0.7043 | 0.7455 | 0.6538 | 0.4091 | 0 | 0 | 0 | 0 |
| Step 1 | 0.8087 | 0.1369 | 0 | 0 | 0.4618 | 0.5753 | 0.5939 | 0.5493 | 0.3567 | 0 | 0 | 0 | 0 |
| Step 2 | 0.8116 | 0.1451 | 0 | 0 | 0.4666 | 0.5981 | 0.6241 | 0.5649 | 0.3627 | 0 | 0 | 0 | 0 |
| Step 3 | 0.8115 | 0.1435 | 0 | 0 | 0.4662 | 0.594 | 0.618 | 0.5626 | 0.362 | 0 | 0 | 0 | 0 |
| Step 4 | 0.8115 | 0.1438 | 0 | 0 | 0.4662 | 0.5947 | 0.6192 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 5 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 6 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 7 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 8 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 9 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 10 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 11 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 12 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 13 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 14 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Step 15 | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| Residual (0 = solved; 0 by rule if limit is zero) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Upper limit: D where the lower curve band = Y upper |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 0 | 1.2475 | 0.5616 | 0.2668 | 0.3376 | 0.785 | 1.1237 | 1.2039 | 1.0286 | 0.7952 | 0.1889 | 0.3253 | 0.2664 | 0.275 |
| Step 1 | 1.3019 | 0.6122 | 0.31 | 0.4217 | 0.8367 | 1.257 | 1.3645 | 1.1338 | 0.8469 | 0.2271 | 0.3712 | 0.3096 | 0.3221 |
| Step 2 | 1.3046 | 0.6157 | 0.3157 | 0.4406 | 0.8393 | 1.2695 | 1.3817 | 1.142 | 0.8495 | 0.2333 | 0.3764 | 0.3153 | 0.3288 |
| Step 3 | 1.3048 | 0.616 | 0.3165 | 0.4448 | 0.8395 | 1.2706 | 1.3835 | 1.1427 | 0.8496 | 0.2343 | 0.377 | 0.316 | 0.3297 |
| Step 4 | 1.3048 | 0.616 | 0.3166 | 0.4457 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3298 |
| Step 5 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 6 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 7 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 8 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 9 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 10 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 11 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 12 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 13 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 14 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Step 15 | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |
| Residual (0 = solved) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RESULT |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dose, Gy | 1.0481 | 0.3509 | 0.0404 | 0.0427 | 0.6448 | 0.9038 | 0.9629 | 0.8325 | 0.5901 | 0 | 0.1038 | 0.0403 | 0.0406 |
| 95% lower, Gy | 0.8115 | 0.1437 | 0 | 0 | 0.4662 | 0.5946 | 0.619 | 0.5629 | 0.3621 | 0 | 0 | 0 | 0 |
| 95% upper, Gy | 1.3048 | 0.616 | 0.3166 | 0.4459 | 0.8395 | 1.2707 | 1.3837 | 1.1427 | 0.8496 | 0.2345 | 0.377 | 0.3161 | 0.3299 |

… (3 more rows in the original file)

**Sheet: Partial body**

| CBL-25-0207: dose to the part of the body irradiated |   |   |
|---|---|---|
| Contaminated Poisson (Dolphin) method, IAEA manual |   |   |
| Cells used, N | 500 | Counts |
| Dicentric equivalents, X | 43 | Counts |
| Cells with no dicentric, n0 | 472 | Counts |
| Cells with one or more, N - n0 | 28 |   |
| Mean per damaged cell, m = X/(N - n0) | 1.5357 | m = y / (1 - exp(-y)), solved for y below |
| y, start | 0.5357 | Newton steps: y - \[y - m(1 - e^-y)\] / \[1 - m e^-y\] |
| y, step 1 | 1.5357 |   |
| y, step 2 | 1.0417 |   |
| y, step 3 | 0.9372 |   |
| y, step 4 | 0.9295 |   |
| y, step 5 | 0.9295 |   |
| y, step 6 | 0.9295 |   |
| y, step 7 | 0.9295 |   |
| y, step 8 | 0.9295 |   |
| Residual | 0 | Must be 0 |
| y, yield in the irradiated part | 0.9295 | Dicentrics per cell |
| Standard error of y | 0.2259 | From the zero-truncated Poisson likelihood |
| y lower (95%) | 0.4867 |   |
| y upper (95%) | 1.3722 |   |
| DOSE to the irradiated part, Gy | 3.9032 | CBL-CC-07. Curve range 0 to 5 Gy |
| How much of the body |   |   |
| Fraction of cells used that were irradiated, f = (X/N)/y | 0.0925 | Before allowing for loss of damaged cells in culture |
| Survival to mitosis p = exp(-D/D0), D0 low | 0.2356 |   |
| Survival to mitosis p = exp(-D/D0), D0 high | 0.3279 |   |
| FRACTION OF BODY, D0 low | 0.3021 | (f/p) / (1 - f + f/p) |
| FRACTION OF BODY, D0 high | 0.2372 | Quoted as "about a quarter to a third" |
| 95% limits on dose (same iteration as Dose) |   |   |
| Step | Lower | Upper |
| 0 | 2.7674 | 4.7874 |
| 1 | 2.6554 | 5.0043 |
| 2 | 2.6653 | 5.0261 |
| 3 | 2.6644 | 5.0283 |
| 4 | 2.6645 | 5.0285 |
| 5 | 2.6645 | 5.0286 |
| 6 | 2.6645 | 5.0286 |
| 7 | 2.6645 | 5.0286 |
| 8 | 2.6645 | 5.0286 |
| 9 | 2.6645 | 5.0286 |
| 10 | 2.6645 | 5.0286 |
| 11 | 2.6645 | 5.0286 |
| 12 | 2.6645 | 5.0286 |
| 13 | 2.6645 | 5.0286 |
| 14 | 2.6645 | 5.0286 |
| 15 | 2.6645 | 5.0286 |
| 16 | 2.6645 | 5.0286 |
| 17 | 2.6645 | 5.0286 |
| 18 | 2.6645 | 5.0286 |
| 19 | 2.6645 | 5.0286 |
| 20 | 2.6645 | 5.0286 |
| Residual | 0 | 0 |
| 95% LIMITS, Gy | 2.6645 | 5.0286 |
| The method assumes one part had a uniform dose and the rest had none. The chest badge shows the rest did have some. Treat dose and fraction as a guide to the unevenness. |   |   |

**Sheet: Position and badge**

| Position calculation and badge readings against blood |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inverse square from the source, 1.04 Gy/h at 1 m in air. No allowance for walls, collimator or the body. A cross-check, not a dose reconstruction |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | Place and event | Start | End | Hours | Distance, m | Position calculation, Gy | Badge Hp(10), mSv | Badge, Gy | Blood dose, Gy | Blood 95% lower | Blood 95% upper | Badge within blood limits? (badge ± 2 s.d.) |
| CBL-25-0207 | 118A, at the fixture. Distance not recorded | 07:50 | 08:01 | 0.1853 |   | n/a | 612 | 0.612 | 1.0481 | 0.8115 | 1.3048 | No |
| CBL-25-0208 | Room 120, behind 1.0 m concrete |   |   |   |   | n/a | 0.31 | 0.0003 | 0.0404 | 0 | 0.3166 | Yes |
| CBL-25-0209 | North corridor |   |   |   |   | n/a | 2.1 | 0.0021 | not given | not given | not given | Cannot compare |
| CBL-25-0210 | 118B, bench seat | 08:05 | 16:13 | 8.1417 | 3 | 0.9408 | 905 | 0.905 | 0.9038 | 0.5946 | 1.2707 | Yes |
| CBL-25-0211 | 118A, 0.65 m from collimator | 08:20 | 08:33 | 0.2206 | 0.65 | 0.5429 | 522 | 0.522 | 0.5901 | 0.3621 | 0.8496 | Yes |
| CBL-25-0212 | 118A, badge on coat hook, entry to source return 17:10 | 07:52 | 17:10 | 9.295 | 2.7 | 1.326 | 1310 | 1.31 | 0 | 0 | 0.2345 | No |
| CBL-25-0213 | 118A, film cart | 07:50 | 08:01 | 0.1864 | 1.6 | 0.0757 | 74.1 | 0.0741 | 0.1038 | 0 | 0.377 | Yes |
| CBL-25-0214 | 118B, desk. Not badged | 09:48 | 10:31 | 0.7231 | 3.2 | 0.0734 | none | n/a | 0.0403 | 0 | 0.3161 | No badge |
| CBL-25-0212 | 118A, the person (distance not recorded; 1 m assumed) | 07:52 | 07:57 | 0.0869 | 1 | 0.0904 | none | n/a |   |   |   |   |
| CBL-25-0207 | 118A, skin at 0.2 m (illustration only; distance not recorded) | 07:50 | 08:01 | 0.1853 | 0.2 | 4.8172 | none | n/a |   |   |   |   |
| CBL-25-0208 | Room 120, source stuck to evacuation, upper-limit test only | 07:41 | 16:18 | 8.6269 |   | n/a | none | n/a |   |   |   |   |
| Times: door log for entries and exits of the same day; 17:10 and 07:41 from the chronology. Badge readings: preliminary file of 7 January 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| How small a dose can 500 cells show? |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected background count in 500 cells |   |   |   | 0.48 |   |   |   |   |   |   |   |   |
| Chance of 2 or more from background |   |   |   | 0.0842 |   |   |   |   |   |   |   |   |
| Chance of 3 or more from background |   |   |   | 0.0129 |   |   |   |   |   |   |   |   |
| Smallest count that stands clear of background (chance under 5%) |   |   |   | 3 |   |   |   |   |   |   |   |   |
| True mean count that would reach it 95% of the time |   |   |   | 6.2958 |   |   |   |   |   |   |   |   |
| DOSE SEEN 95% OF THE TIME, Gy |   |   |   | 0.2931 |   |   |   |   |   |   |   |   |
| What other doses would have looked like |   |   |   |   |   |   |   |   |   |   |   |   |
| 0208: dicentrics expected in 500 cells at 1.4 Gy, evenly exposed |   |   |   | 70.802 |   |   |   |   |   |   |   |   |
| 0208: cells expected to carry them |   |   |   | 66.0175 |   |   |   |   |   |   |   |   |
| 0212: dicentrics expected in 500 cells if the badge reading were a short whole-body dose |   |   |   | 63.0449 |   |   |   |   |   |   |   |   |

**Sheet: December**

| December telephone figures, reproduced |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First 50 cells, counting error only, as CBL-F-022 of 16 December 2025. Superseded by the full count |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | Cells | Dicentrics counted here | Dicentrics on CBL-F-022 | Same? | Dose, Gy | Lower | Upper | Given by telephone, Gy | Limits given | Final dose, Gy | Final 95% limits | What changed |
| CBL-25-0207 | 50 | 2 | 2 | Yes | 0.6553 | 0.127 | 1.4162 | 0.7 | 0.1 to 1.4 | 1.0 | 0.8 to 1.3 | Full count. Uneven exposure found |
| CBL-25-0208 | 50 | 7 | 7 | Yes | 1.3909 | 0.8117 | 2.0835 | 1.4 | 0.8 to 2.1 | 0.04 | 0 to 0.32 | All 7 were in cell 31 |
| CBL-25-0209 | 50 | 1 | 1 | Yes | 0.412 | 0 | 1.2198 | 0.4 | 0 to 1.2 | not given | not given | Withdrawn. No dose given |
| CBL-25-0210 | 50 | 2 | 2 | Yes | 0.6553 | 0.127 | 1.4162 | 0.7 | 0.1 to 1.4 | 0.90 | 0.59 to 1.27 | Full count. 8 h exposure allowed for |
| CBL-25-0211 | 50 | 2 | 2 | Yes | 0.6553 | 0.127 | 1.4162 | 0.7 | 0.1 to 1.4 | 0.59 | 0.36 to 0.85 | Full count |
| CBL-25-0212 | 50 | 0 | 0 | Yes | 0 | 0 | 0.9566 | 0 | 0 to 1.0 | 0 | 0 to 0.23 | Full count |
| CBL-25-0213 | 50 | 0 | 0 | Yes | 0 | 0 | 0.9566 | 0 | 0 to 1.0 | 0.10 | 0 to 0.38 | Full count |
| CBL-25-0214 | 50 | 0 | 0 | Yes | 0 | 0 | 0.9566 | 0 | 0 to 1.0 | 0.04 | 0 to 0.32 | Full count |

## CBL-R-26-004\_report\_DRAFT.docx

[Open the file](output/CBL-R-26-004_report_DRAFT.docx) · Word document, 44 KB

**Report** CBL-R-26-004 **To** Dr. Hiroshi Alexander, Site Occupational Medical Director **Issued** \_\_\_\_\_\_\_\_\_\_\_\_  
Exposure on Wednesday 10 December 2025, sealed Co-60 source. Accessions CBL-25-0207 to 0214, given below by their last four digits. This report replaces the telephone result of 16 December 2025.

#### Act on these first

**The full counts reverse the December order. 0207 has the dose that most needs your review. 0208 shows none.**

1.  **0207 (on monthly counts).** Average 1.0 Gy, but very uneven. About a quarter to a third of the body took about **3.9 Gy**. The skin of the left hip and flank may have had more.

2.  **0208 (hematology on Thursday the 15th).** The 1.4 Gy figure is **withdrawn**. No dose was detected. This result gives no reason for that appointment or for twice-weekly counts.

3.  **0214 (no follow-up, pregnant).** No dose was detected, but the test cannot exclude up to 0.32 Gy. That is above the 0.1 Gy at which harm to a fetus becomes a concern. She wore no badge. She needs a fetal dose assessment from a medical physicist.

4.  **0210 (on monthly counts).** **0.90 Gy** to the whole body, higher than the 0.7 Gy given in December. It is the second-highest dose.

5.  **0211 (on monthly counts).** **0.59 Gy** to the whole body. We also found what looks like an inherited chromosome change that his fertility clinic should know about (page 3).

6.  **0209 (no follow-up).** The 0.4 Gy figure is **withdrawn**. His radiotherapy makes it impossible to give a dose for the incident.

7.  **0212 and 0213 (no follow-up).** No dose was detected. That does not mean they were not exposed.

#### Results

[TABLE]

“Not detected” means the count is no higher than in unexposed people. With 500 cells the test picks up a dose of about 0.3 Gy or more 95 times in 100. Smaller doses are often missed.

#### Person by person

##### 0207: 1.0 Gy average, about 3.9 Gy to part of the body

**How sure.** We found 43 dicentrics (the marker of radiation damage) in 500 cells, where about 0.5 would be normal. Eleven cells held two or more. An even exposure would give about two such cells. So the dose fell mainly on part of the body.

**It tells you** that a substantial part of the body had a dose several times the average, and that the rest had less, so some of the marrow was probably spared. His chest badge read 0.61 Gy. Vomiting that evening and redness of the left hip and flank fit this picture.

**It does not tell you** the skin dose, or which part of the body was hit. Redness within a day usually points to more than 2 Gy to the skin. At 0.2 m the unshielded source would give about 5 Gy in his 11 minutes in the cell, but his distance was not recorded. Skin changes can appear weeks later, so a fading early redness does not rule them out. His left side was nearest the source, so the dose to the testes may also be above the average.

##### 0208: no dose detected

**How sure.** All seven December dicentrics came from one cell, number 31. It held five dicentrics, a tricentric (counted as two), a ring and 11 fragments. The other 499 cells held one dicentric, which is normal. An even dose of 1.4 Gy would have put about 71 dicentrics in about 66 cells. We have set cell 31 aside. With it left in, the sum gives 0.35 Gy (0.14 to 0.62), but gamma rays do not damage one cell and spare the rest.

**It tells you** that he did not have a significant gamma dose. He was behind 1.0 m of concrete and his badge read 0.31 mSv. If a small dose had been spread over the whole shift, the upper limit would be 0.45 Gy in place of 0.32.

**It does not tell you** why that cell exists. Such cells turn up now and then in people with no known exposure. They are also described after intake of alpha emitters. If he has ever worked with those, Radiation Protection can check his bioassay record. His October CT and his smoking do not explain it.

##### 0214: no dose detected, pregnant

**How sure.** One dicentric in 500 cells, which is normal. The true dose could be anywhere from 0 to 0.32 Gy.

**It tells you** that a large dose to her is very unlikely.

**It does not tell you** the dose to the fetus, or that it was below 0.1 Gy. Published guidance (ICRP 84) does not expect malformation below about that level. She was at a desk 3.2 m from the exposed source for 43 minutes, with only a gypsum wall between. From the source strength that is about **0.07 Gy** in air. The fetal dose is probably somewhat lower, since her body gives some shielding. This is a rough figure, not an assessment. At about 8 weeks by dates she was in the period when organs form.

**Privacy.** She has not told her manager. We have not mentioned the pregnancy in any other document.

##### 0210: 0.90 Gy to the whole body

**How sure.** We counted 39 dicentrics in 1,000 cells, spread as an even exposure would spread them. The door log shows her in 118B without a break from 08:05 to 16:13. Damage partly repairs over 8 hours, so the same count means a larger dose than in a short exposure. Without that allowance the figure would be 0.64 Gy (0.47 to 0.84). With faster or slower repair it moves only between 0.83 and 0.96. Her badge (0.91 Gy) and her position (0.94 Gy) agree with 0.90.

**It tells you** that her whole body, marrow included, had close to 1 Gy. About 0.5 Gy in a short exposure is the usual threshold for a measurable fall in blood counts. Over 8 hours the effect should be milder.

**It does not tell you** whether her dose was over or under 1 Gy, or whether her tiredness is due to it.

##### 0211: 0.59 Gy to the whole body, and an unrelated finding

**How sure.** We counted 17 dicentrics in 500 cells, evenly spread. His badge (0.52 Gy) and his position (0.54 Gy at 0.65 m for 13 minutes) agree.

**It tells you** that he had a real whole-body dose below 1 Gy. A temporary fall in sperm count is described from about 0.15 Gy to the testes, usually some weeks after exposure. He and his wife are with a fertility clinic, so the clinic may need to know the date and the dose.

**It does not tell you** the dose to the testes. He stood close to the source, so it could differ from the average.

**Unrelated finding.** A complete cell in this sample has 45 chromosomes, not 46. Both readers noted one extra-large chromosome and only four D-group chromosomes where six are normal. This is the pattern of a balanced Robertsonian translocation: two D-group chromosomes (13, 14 or 15) joined together. It would have been present from conception, is not caused by radiation, and does not affect the dose. About one person in 1,000 carries one and most are well, but it can cause low fertility, miscarriage and unbalanced pregnancies. We have not confirmed it. That needs a banded karyotype on a new sample. The clinic may already know.

##### 0209: no dose can be given

**Why.** We found 14 dicentrics in 500 cells, far above normal. He finished 70 Gy of pelvic radiotherapy on 22 August 2025, 16 weeks before the sample, and that leaves this kind of damage in the blood. The damage is uneven, as after treatment of one area. Five of the 14 dicentrics had no matching fragment, which suggests those cells had divided since they were damaged. In the other seven samples every dicentric had one.

**It tells you** nothing reliable about 10 December. Please do not use the 0.4 Gy. A FISH translocation test would have the same problem.

**What else there is.** His badge read 2.1 mSv. That and Radiation Protection’s reconstruction are the only routes to his dose. He asked that his treatment stays with you, and we have not mentioned it elsewhere.

##### 0212: no dose detected. Her badge reading is not her dose

**How sure.** No dicentrics in 500 cells. A short whole-body dose equal to her badge reading (1.31 Gy) would have given about 63.

**It tells you** that the badge was almost certainly not on her. It came back in Bag 3 with the coat from the hook by the cell door. That hook is 2.7 m from the source. A badge there from her arrival until the source was shielded would read about 1.33 Gy.

**It does not tell you** that she had no dose. She was in the cell for 5 minutes. At 1 m, for example, that would be about 0.09 Gy, which the test could miss.

##### 0213: no dose detected

**How sure.** Two dicentrics in 500 cells. That can happen by chance in an unexposed person (about 1 in 12).

**It tells you** that his dose was below 0.38 Gy. His badge (0.07 Gy) and position (0.08 Gy at 1.6 m for 11 minutes) are the better guide. He was exposed.

**It does not tell you** the dose with any more precision than that.

#### Badges and positions beside the blood result

| **Sample** | **Blood, Gy** | **Badge, Gy** | **Position, Gy**  | **Do they agree?**                                                     |
|------------|---------------|---------------|-------------------|------------------------------------------------------------------------|
| **0207**   | 1.0 average   | 0.61          | Distance unknown  | Badge is lower. It sat on the chest, away from the part that took most |
| **0208**   | Not detected  | 0.0003        | Behind concrete   | Nothing conflicts                                                      |
| **0209**   | None given    | 0.0021        | Corridor          | Cannot compare                                                         |
| **0210**   | 0.90          | 0.91          | 0.94              | Yes                                                                    |
| **0211**   | 0.59          | 0.52          | 0.54              | Yes                                                                    |
| **0212**   | Not detected  | 1.31          | 1.33 for the hook | No. The badge was not worn                                             |
| **0213**   | Not detected  | 0.07          | 0.08              | Nothing conflicts. Too small for the blood test                        |
| **0214**   | Not detected  | No badge      | 0.07              | No badge to compare                                                    |

Badge figures are preliminary (7 January), with 10% uncertainty, and are taken here as 1 Sv = 1 Gy. Position figures are our own check: inverse square from 1.04 Gy/h at 1 m, with no allowance for walls, collimator or body. Radiation Protection sets the dose of record.

#### How the estimates were made

| **Sample**       | **Blood drawn** | **Cells** | **Dicentric** | **Tricentric** | **Ring** | **Fragments** | **Dicentric equiv.** | **Spread over cells** |
|------------------|-----------------|-----------|---------------|----------------|----------|---------------|----------------------|-----------------------|
| **0207**         | 11 Dec 10:20    | 500       | 39            | 2              | 2        | 57            | 43                   | Uneven (u = 13.6)     |
| **0208**         | 12 Dec 08:35    | 500       | 6             | 1              | 1        | 16            | 8                    | One cell holds 7      |
| **less cell 31** | as above        | 499       | 1             | 0              | 0        | 5             | 1                    | Too few to test       |
| **0209**         | 12 Dec 08:50    | 500       | 14            | 0              | 1        | 15            | 14                   | Uneven (u = 11.3)     |
| **0210**         | 12 Dec 09:05    | 1,000     | 39            | 0              | 1        | 55            | 39                   | Even (u = 0.3)        |
| **0211**         | 12 Dec 09:20    | 500       | 17            | 0              | 0        | 22            | 17                   | Even (u = 1.4)        |
| **0212**         | 12 Dec 09:40    | 500       | 0             | 0              | 0        | 3             | 0                    | None to test          |
| **0213**         | 12 Dec 09:55    | 500       | 2             | 0              | 0        | 6             | 2                    | Even (u = 0.0)        |
| **0214**         | 12 Dec 10:30    | 500       | 1             | 0              | 0        | 3             | 1                    | Too few to test       |

**Dates.** All were exposed on 10 December 2025. 0207 was cultured from 11 to 13 December and the others from 12 to 14 December, 48 hours each. Reading ended between 30 December and 8 January.

**Counting.** Two readers, coded slides. Only complete first-division cells were used. A tricentric counts as two dicentrics.

**Curve.** CBL-CC-07, Co-60, 0 to 5 Gy: Y = 0.00096 + 0.0236D + 0.0549D², Y in dicentrics per cell.

**Limits.** At least 95%. They combine the counting error (exact Poisson) and the error of the curve (Merkle method). December’s limits used the counting error alone.

**0210.** The squared term was multiplied by 0.373 (G function, 8.14 hours, repair constant 2 hours).

**0207, part of the body.** Contaminated Poisson (Dolphin) method. It assumes one part had an even dose and the rest had none. His badge shows the rest did have some, so treat 3.9 Gy and “a quarter to a third” as a guide. The upper limit is at the top of the curve’s range.

**Use of this report.** The test shows past damage to blood cells. It does not predict one person’s health, give a dose to a single organ, or set a dose of record. It does not advise on treatment.

| **Drafted by**              | I. Stevens                                                     | Date |
|-----------------------------|----------------------------------------------------------------|------|
| **Calculations checked by** | K. Cruz, Quality Assurance                                     | Date |
| **Signed**                  | D. Montgomery, Supervisor, Cytogenetic Biodosimetry Laboratory | Date |

## IR-2025-118\_Board\_summary\_DRAFT.docx

[Open the file](output/IR-2025-118_Board_summary_DRAFT.docx) · Word document, 39 KB

**For** Bonnie Patel, Chair. Board meeting of Friday 16 January 2026, 09:00

Radiation breaks chromosomes in blood cells. We counted the damage in eight blood samples and worked back to a dose, in gray (Gy). People are shown by sample number only. For scale, about 1 Gy to the whole body in a short time is where radiation illness can begin. The range in brackets is where we are 95% sure the dose lies. These figures replace any given in December.

#### 1. How many of the eight received more than 1 Gy?

**One that we can show: 0207.** The dose was uneven. Part of the body took about 3.9 Gy (2.7 to 5.0). The average over the whole body was 1.0 Gy (0.8 to 1.3).

**0210 is too close to call:** 0.90 Gy (0.59 to 1.27). **0209 we can’t say** from the blood. The other five were below 1 Gy.

#### 2. Can we tell the rest that they were not exposed?

**No.** 0210 and 0211 were exposed, and the blood shows it. In 0208, 0212, 0213 and 0214 we saw no sign of a dose. That is not proof of none. The test often misses doses below about 0.3 Gy, and other records show that some of these people were near the source. What you can tell those four is: “The test found no sign of a dose, and any dose was well below 1 Gy.” For 0209 the test cannot answer.

#### 3. Does our work bear out the badge readings, person by person?

**For two people, yes. For one, no. For the other five, only in part or not at all.**

[TABLE]

#### Who could answer what we can’t

Denise Mason’s team in Radiation Protection, by calculating each dose from where the person was, for how long, and the strength of the source. Her chronology of 19 December says this has not started. The Board may wish to ask for it, first for **0209** (no blood result), **0212** (badge not worn) and **0214** (no badge). Radiation Protection also decides the official dose for each person.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ D. Montgomery, Supervisor, Cytogenetic Biodosimetry Laboratory Date: \_\_\_\_\_\_\_\_\_\_
