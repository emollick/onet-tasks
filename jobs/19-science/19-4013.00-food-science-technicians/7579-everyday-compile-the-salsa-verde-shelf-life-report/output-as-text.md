# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SL-26-014\_shelf\_life\_data.xlsx

[Open the file](output/SL-26-014_shelf_life_data.xlsx) · Excel workbook, 88 KB

**Sheet: Read me**

| SL-26-014 Roasted Salsa Verde, 16 oz: shelf-life data workbook |   |
|---|---|
| Goes with the Word report SL-26-014\_shelf\_life\_report.docx |   |
| Products | A = current formula (potassium sorbate, sodium benzoate), lot CK26131A<br>B = no preservatives (added lime juice, cultured dextrose), lot CK26131B<br>C = same batch as B, with HPP at 600 MPa for 3 min, lot CK26131C |
| To trace a number | Start at End points or Means and click the cell: the formula points to the three cups on Cup data. From there, color goes to three rows on Color readings, and micro goes to one row on Micro results with the lab number. |
| Colors | Blue text = entered from a source file. Black text = formula. Red fill = limit missed, swollen cup or storage above 40 °F. |
| End points | End point for each product, and the first pull at which each limit was missed |
| Means | Mean and SD of the cups for every test, ΔE\*ab, and sensory means with the number of panelists |
| Limit check | Every mean against its limit |
| Cup data | 75 cups, one row each |
| Color readings | All 246 instrument records, including tile checks and the set that was re-read |
| Micro results | 75 samples: as reported, number used, log10 |
| Ballots | 121 ballots with the product decoded, and the code key |
| Pull log | Dates, ages, walk-in temperatures, meter checks and analyst comments |
| Age | Actual days since Day 0 (May 12, 2026). The Day 35 pull was taken on June 17 at 36 days. Its cup IDs still read 35. |
| SD | Sample standard deviation (n - 1) of the cups. No SD is given for sensory. |
| Microbiology | log10 of each cup, then the mean of the logs (protocol 8.4). &lt;10 is counted as 10, so 1.00 means none found. E results are counted as numbers. Cup B-21-3 had no APC count (spreader), so that mean is two cups. |
| Color | Three readings averaged per cup, then the cups (protocol 8.3). Cup B-14-2 uses the re-read, records 4193 to 4195. ΔE\*ab is CIE 1976, calculated from unrounded means against the same product at Day 0. |
| Gaps | TA was not run at Day 14 (no titrant). Cup A-42-2 leaked and was replaced by the spare, A-42-S. B has no sensory at Day 42 (protocol 5.3) and no data after Day 42 (protocol 6.4). |

**Sheet: End points**

| End points |   |   |   |
|---|---|---|---|
| First pull at which any limit in protocol Table 3 was missed (protocol 6.1). All cells are formulas on Limit check and Means. |   |   |   |
|   | Current formula (A) | No preservatives (B) | No preservatives + HPP (C) |
| End point, actual age in days | 49 | 28 | 56 |
| Limit or limits missed at the end point | yeast | yeast, overall quality | free serum |
| Last pull with every limit met, age in days | 42 | 21 | 49 |
| Last pull tested, age in days | 56 | 42 | 56 |
| Free serum at the end point, % | 1.8667 | 1.6333 | 3.2667 |
| Yeast at the end point, log CFU/g | 4.2025 | 4.5785 | 1 |
| Overall quality at the end point | – | 4.9 | 6.4444 |
| First pull at which each limit was missed, actual age in days |   |   |   |
| Test | Current formula (A) | No preservatives (B) | No preservatives + HPP (C) |
| Package check, no swollen cup | not missed | 36 | not missed |
| pH, 4.20 maximum | not missed | not missed | not missed |
| Bostwick, 5.0 to 9.0 cm | not missed | not missed | not missed |
| Free serum, 3.0% maximum | not missed | not missed | 56 |
| a\*, no higher than -2.0 | not missed | not missed | not missed |
| Yeast, 4.00 log maximum | 49 | 28 | not missed |
| Mold, 3.00 log maximum | not missed | not missed | not missed |
| LAB, 6.00 log maximum | not missed | 36 | not missed |
| Overall quality, 6.0 minimum | 56 | 28 | not missed |
| – = not tested at that pull. "Not missed" covers the pulls tested: to Day 56 for A and C, to Day 42 for B (overall quality for B: to Day 28). |   |   |   |

**Sheet: Means**

| Means and standard deviations by product and pull |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean and SD of the cups (protocol 8.2 to 8.5). Ages are actual. Red = limit missed. Micro in log10 CFU/g; 1.00 = none found (&lt;10) in every cup. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pull |   |   |   | Package |   | Bench |   |   |   |   |   |   |   | Color |   |
| Code | Product | Scheduled day | Actual age, days | Cups tested | Swollen cups | pH mean | pH SD | TA mean, % | TA SD | Bost-wick mean, cm | Bost-wick SD | Free serum mean, % | Free serum SD | L\* mean | L\* SD |
| A | Current formula | 0 | 0 | 3 | 0 | 3.8533 | 0.0058 | 0.5833 | 0.0058 | 5.9667 | 0.2517 | 0.6333 | 0.1528 | 48.0256 | 0.1231 |
| A | Current formula | 7 | 7 | 3 | 0 | 3.85 | 0.01 | 0.5867 | 0.0058 | 6.1 | 0.2 | 0.7667 | 0.1528 | 47.4278 | 0.2853 |
| A | Current formula | 14 | 14 | 3 | 0 | 3.85 | 0.01 | not run |   | 6.2667 | 0.1528 | 1.0333 | 0.1528 | 47.0656 | 0.3574 |
| A | Current formula | 21 | 21 | 3 | 0 | 3.8567 | 0.0058 | 0.5733 | 0.0058 | 6.3667 | 0.1155 | 1.1 | 0.1 | 46.7444 | 0.1346 |
| A | Current formula | 28 | 28 | 3 | 0 | 3.8533 | 0.0153 | 0.5867 | 0.0153 | 6.5667 | 0.0577 | 1.2667 | 0.1155 | 46.3978 | 0.3344 |
| A | Current formula | 35 | 36 | 3 | 0 | 3.8433 | 0.0115 | 0.6 | 0.01 | 6.2 | 0.2 | 1.5 | 0.1 | 45.8122 | 0.2936 |
| A | Current formula | 42 | 42 | 3 | 0 | 3.83 | 0.02 | 0.6067 | 0.0058 | 6.7333 | 0.2082 | 1.7 | 0.1 | 45.9322 | 0.1336 |
| A | Current formula | 49 | 49 | 3 | 0 | 3.81 | 0.01 | 0.6233 | 0.0115 | 6.7 | 0.2 | 1.8667 | 0.0577 | 46 | 0.5283 |
| A | Current formula | 56 | 56 | 3 | 0 | 3.7833 | 0.0058 | 0.63 | 0.01 | 7.0667 | 0.1528 | 2.1667 | 0.0577 | 45.6622 | 0.1904 |
| B | No preservatives | 0 | 0 | 3 | 0 | 3.79 | 0 | 0.6233 | 0.0058 | 6.3333 | 0.2517 | 0.6333 | 0.0577 | 48.1411 | 0.2547 |
| B | No preservatives | 7 | 7 | 3 | 0 | 3.79 | 0.01 | 0.63 | 0.01 | 6.2 | 0.2646 | 0.7333 | 0.0577 | 47.4811 | 0.0731 |
| B | No preservatives | 14 | 14 | 3 | 0 | 3.78 | 0.01 | not run |   | 6.5667 | 0.1528 | 1 | 0.1 | 47.2633 | 0.4994 |
| B | No preservatives | 21 | 21 | 3 | 0 | 3.7567 | 0.0153 | 0.66 | 0 | 6.6333 | 0.1155 | 1.3 | 0 | 47.18 | 0.2899 |
| B | No preservatives | 28 | 28 | 3 | 0 | 3.7133 | 0.0058 | 0.69 | 0.01 | 7.1667 | 0.0577 | 1.6333 | 0.0577 | 46.2944 | 0.3855 |
| B | No preservatives | 35 | 36 | 3 | 2 | 3.6133 | 0.0058 | 0.76 | 0 | 7.7333 | 0.0577 | 2.1333 | 0.0577 | 46.4289 | 0.0743 |
| B | No preservatives | 42 | 42 | 3 | 3 | 3.53 | 0.01 | 0.8367 | 0.0058 | 8.3333 | 0.1155 | 2.4 | 0.1 | 46.5189 | 0.2369 |
| C | No preservatives + HPP | 0 | 0 | 3 | 0 | 3.79 | 0.0173 | 0.6333 | 0.0208 | 5.8333 | 0.0577 | 0.8 | 0 | 47.1811 | 0.1091 |
| C | No preservatives + HPP | 7 | 7 | 3 | 0 | 3.8033 | 0.0153 | 0.63 | 0.01 | 5.8 | 0 | 1.1 | 0.1 | 47.1667 | 0.22 |
| C | No preservatives + HPP | 14 | 14 | 3 | 0 | 3.81 | 0.0173 | not run |   | 6.1333 | 0.1528 | 1.3667 | 0.0577 | 46.6289 | 0.4374 |
| C | No preservatives + HPP | 21 | 21 | 3 | 0 | 3.7833 | 0.0115 | 0.6367 | 0.0058 | 6.2667 | 0.1528 | 1.7667 | 0.1528 | 46.4111 | 0.4939 |
| C | No preservatives + HPP | 28 | 28 | 3 | 0 | 3.79 | 0.0265 | 0.64 | 0 | 6.3333 | 0.1155 | 1.9333 | 0.1155 | 45.9622 | 0.325 |
| C | No preservatives + HPP | 35 | 36 | 3 | 0 | 3.7967 | 0.0153 | 0.6367 | 0.0115 | 6.7333 | 0.1528 | 2.2333 | 0.0577 | 45.9122 | 0.4214 |
| C | No preservatives + HPP | 42 | 42 | 3 | 0 | 3.78 | 0 | 0.6367 | 0.0058 | 6.9 | 0.1 | 2.4667 | 0.0577 | 45.7156 | 0.2496 |
| C | No preservatives + HPP | 49 | 49 | 3 | 0 | 3.7733 | 0.0115 | 0.6433 | 0.0058 | 7.2333 | 0.0577 | 2.6667 | 0.1528 | 45.3789 | 0.2416 |
| C | No preservatives + HPP | 56 | 56 | 3 | 0 | 3.7733 | 0.0058 | 0.64 | 0 | 7.4333 | 0.0577 | 3.2667 | 0.1155 | 45.3444 | 0.2877 |

… (more columns in the original file)

**Sheet: Limit check**

| Each mean against its limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits are from protocol Table 3, in the two grey rows. Results are read from Means, unrounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Minimum allowed |   |   | – | – | 5 | – | – | – | – | – | 6 |   |   |
|   | Maximum allowed |   |   | 0 | 4.2 | 9 | 3 | -2 | 4 | 3 | 6 | – |   |   |
| Code | Product | Scheduled day | Actual age, days | Package (swollen cups) | pH | Bostwick, cm | Free serum, % | Color a\* | Yeast, log | Mold, log | LAB, log | Overall quality | Any limit missed? | Limits missed |
| A | Current formula | 0 | 0 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| A | Current formula | 7 | 7 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| A | Current formula | 14 | 14 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| A | Current formula | 21 | 21 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| A | Current formula | 28 | 28 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| A | Current formula | 35 | 36 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| A | Current formula | 42 | 42 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| A | Current formula | 49 | 49 | Met | Met | Met | Met | Met | Missed | Met | Met | – | Yes | yeast |
| A | Current formula | 56 | 56 | Met | Met | Met | Met | Met | Missed | Met | Met | Missed | Yes | yeast, overall quality |
| B | No preservatives | 0 | 0 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| B | No preservatives | 7 | 7 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| B | No preservatives | 14 | 14 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| B | No preservatives | 21 | 21 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| B | No preservatives | 28 | 28 | Met | Met | Met | Met | Met | Missed | Met | Met | Missed | Yes | yeast, overall quality |
| B | No preservatives | 35 | 36 | Missed | Met | Met | Met | Met | Missed | Met | Missed | – | Yes | swollen cups, yeast, LAB |
| B | No preservatives | 42 | 42 | Missed | Met | Met | Met | Met | Missed | Met | Missed | – | Yes | swollen cups, yeast, LAB |
| C | No preservatives + HPP | 0 | 0 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| C | No preservatives + HPP | 7 | 7 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| C | No preservatives + HPP | 14 | 14 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| C | No preservatives + HPP | 21 | 21 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| C | No preservatives + HPP | 28 | 28 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| C | No preservatives + HPP | 35 | 36 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| C | No preservatives + HPP | 42 | 42 | Met | Met | Met | Met | Met | Met | Met | Met | Met | No |   |
| C | No preservatives + HPP | 49 | 49 | Met | Met | Met | Met | Met | Met | Met | Met | – | No |   |
| C | No preservatives + HPP | 56 | 56 | Met | Met | Met | Missed | Met | Met | Met | Met | Met | Yes | free serum |
| – in the table = not tested at that pull. Sensory was scheduled every second pull; the no-preservatives product was not served at Day 42 (protocol 5.3) and was stopped after Day 42 (protocol 6.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cup data**

| Cup-level data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per cup. Blue = typed from the bench log. Black = formula or link to Color readings and Micro results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cup ID | Code | Scheduled day | Date pulled | Actual age, days | Package check | pH | TA, % citric | Bostwick, cm/30 s | Free serum, % | L\* | a\* | b\* | APC, log CFU/g | Yeast, log CFU/g | Mold, log CFU/g |
| A-00-1 | A | 0 | 2026-05-12 | 0 | OK | 3.85 | 0.58 | 5.7 | 0.6 | 48.1667 | -7.59 | 27.0767 | 3.0792 | 1 | 1 |
| A-00-2 | A | 0 | 2026-05-12 | 0 | OK | 3.86 | 0.59 | 6.2 | 0.5 | 47.94 | -7.7667 | 27.0467 | 3.2788 | 1 | 1 |
| A-00-3 | A | 0 | 2026-05-12 | 0 | OK | 3.85 | 0.58 | 6 | 0.8 | 47.97 | -7.7733 | 27.1967 | 3.1761 | 1 | 1 |
| A-07-1 | A | 7 | 2026-05-19 | 7 | OK | 3.86 | 0.59 | 5.9 | 0.8 | 47.34 | -6.76 | 26.42 | 3.1761 | 1 | 1 |
| A-07-2 | A | 7 | 2026-05-19 | 7 | OK | 3.84 | 0.58 | 6.1 | 0.6 | 47.1967 | -6.8567 | 26.5633 | 3.1461 | 1 | 1 |
| A-07-3 | A | 7 | 2026-05-19 | 7 | OK | 3.85 | 0.59 | 6.3 | 0.9 | 47.7467 | -6.73 | 26.3133 | 3.2041 | 1 | 1 |
| A-14-1 | A | 14 | 2026-05-26 | 14 | OK | 3.84 | not run | 6.4 | 0.9 | 47.3967 | -5.7733 | 26.6833 | 3.1761 | 1 | 1 |
| A-14-2 | A | 14 | 2026-05-26 | 14 | OK | 3.85 | not run | 6.1 | 1.2 | 47.1133 | -5.8533 | 26.0867 | 3.1761 | 1 | 1 |
| A-14-3 | A | 14 | 2026-05-26 | 14 | OK | 3.86 | not run | 6.3 | 1 | 46.6867 | -5.84 | 26.25 | 3.1139 | 1 | 1 |
| A-21-1 | A | 21 | 2026-06-02 | 21 | OK | 3.86 | 0.58 | 6.3 | 1.2 | 46.8067 | -5.1033 | 25.74 | 3.3424 | 1.301 | 1 |
| A-21-2 | A | 21 | 2026-06-02 | 21 | OK | 3.86 | 0.57 | 6.3 | 1.1 | 46.59 | -5.2533 | 25.6733 | 3.2304 | 1.301 | 1 |
| A-21-3 | A | 21 | 2026-06-02 | 21 | OK | 3.85 | 0.57 | 6.5 | 1 | 46.8367 | -5.2233 | 25.6067 | 3.4472 | 1.301 | 1 |
| A-28-1 | A | 28 | 2026-06-09 | 28 | OK | 3.84 | 0.59 | 6.5 | 1.2 | 46.6967 | -4.59 | 25.35 | 3.4914 | 1.8451 | 1 |
| A-28-2 | A | 28 | 2026-06-09 | 28 | OK | 3.87 | 0.57 | 6.6 | 1.4 | 46.0367 | -4.6733 | 24.8333 | 3.3979 | 1.8451 | 1 |
| A-28-3 | A | 28 | 2026-06-09 | 28 | OK | 3.85 | 0.6 | 6.6 | 1.2 | 46.46 | -4.56 | 25.5133 | 3.4624 | 1.9031 | 1 |
| A-35-1 | A | 35 | 2026-06-17 | 36 | OK | 3.85 | 0.6 | 6.4 | 1.4 | 45.99 | -4.2133 | 25.3633 | 3.4472 | 2.6435 | 1 |
| A-35-2 | A | 35 | 2026-06-17 | 36 | OK | 3.83 | 0.59 | 6 | 1.6 | 45.4733 | -4.08 | 24.6833 | 3.6128 | 2.7404 | 1 |
| A-35-3 | A | 35 | 2026-06-17 | 36 | OK | 3.85 | 0.61 | 6.2 | 1.5 | 45.9733 | -4.2 | 25.4933 | 3.6628 | 2.699 | 1 |
| A-42-1 | A | 42 | 2026-06-23 | 42 | OK | 3.85 | 0.61 | 6.8 | 1.8 | 46.0833 | -3.8067 | 25.0633 | 4.0414 | 3.415 | 1.301 |
| A-42-S | A | 42 | 2026-06-23 | 42 | OK | 3.83 | 0.61 | 6.5 | 1.7 | 45.8833 | -3.9267 | 25.35 | 3.8921 | 3.301 | 1.301 |
| A-42-3 | A | 42 | 2026-06-23 | 42 | OK | 3.81 | 0.6 | 6.9 | 1.6 | 45.83 | -4.0533 | 24.8433 | 3.9638 | 3.4914 | 1.4771 |
| A-49-1 | A | 49 | 2026-06-30 | 49 | OK | 3.8 | 0.61 | 6.7 | 1.9 | 46.3 | -3.6667 | 25.07 | 4.2553 | 4.1761 | 1.4771 |
| A-49-2 | A | 49 | 2026-06-30 | 49 | OK | 3.82 | 0.63 | 6.9 | 1.8 | 45.39 | -3.4867 | 24.7833 | 4.4914 | 4.1761 | 1.6021 |
| A-49-3 | A | 49 | 2026-06-30 | 49 | OK | 3.81 | 0.63 | 6.5 | 1.9 | 46.31 | -3.55 | 25.33 | 4.3979 | 4.2553 | 1.699 |
| A-56-1 | A | 56 | 2026-07-07 | 56 | OK | 3.79 | 0.64 | 7.1 | 2.1 | 45.4433 | -3.5167 | 25.1633 | 4.8388 | 4.7993 | 1.9542 |
| A-56-2 | A | 56 | 2026-07-07 | 56 | OK | 3.78 | 0.62 | 6.9 | 2.2 | 45.7533 | -3.52 | 24.7533 | 4.8865 | 4.8451 | 1.6021 |
| A-56-3 | A | 56 | 2026-07-07 | 56 | OK | 3.78 | 0.63 | 7.2 | 2.2 | 45.79 | -3.3767 | 24.7967 | 4.8129 | 4.6435 | 1.699 |
| B-00-1 | B | 0 | 2026-05-12 | 0 | OK | 3.79 | 0.62 | 6.3 | 0.7 | 48.1867 | -7.4867 | 27.2733 | 3.3424 | 1.4771 | 1 |
| B-00-2 | B | 0 | 2026-05-12 | 0 | OK | 3.79 | 0.63 | 6.6 | 0.6 | 47.8667 | -7.4833 | 27.56 | 3.2553 | 1.301 | 1 |
| B-00-3 | B | 0 | 2026-05-12 | 0 | OK | 3.79 | 0.62 | 6.1 | 0.6 | 48.37 | -7.4333 | 28.0167 | 3.1761 | 1.4771 | 1 |
| B-07-1 | B | 7 | 2026-05-19 | 7 | OK | 3.79 | 0.64 | 6 | 0.8 | 47.5233 | -6.3967 | 26.8433 | 3.3222 | 2.2553 | 1 |
| B-07-2 | B | 7 | 2026-05-19 | 7 | OK | 3.78 | 0.63 | 6.5 | 0.7 | 47.5233 | -6.3133 | 27.1 | 3.3802 | 2.1461 | 1 |
| B-07-3 | B | 7 | 2026-05-19 | 7 | OK | 3.8 | 0.62 | 6.1 | 0.7 | 47.3967 | -6.31 | 26.7867 | 3.2553 | 2.1461 | 1 |
| B-14-1 | B | 14 | 2026-05-26 | 14 | OK | 3.77 | not run | 6.6 | 1 | 46.97 | -5.36 | 26.6367 | 3.7559 | 2.7709 | 1.301 |
| B-14-2 | B | 14 | 2026-05-26 | 14 | OK | 3.79 | not run | 6.7 | 0.9 | 46.98 | -5.45 | 26.62 | 3.6628 | 3.0792 | 1.301 |
| B-14-3 | B | 14 | 2026-05-26 | 14 | OK | 3.78 | not run | 6.4 | 1.1 | 47.84 | -5.41 | 27.0633 | 3.6021 | 2.8261 | 1.301 |
| B-21-1 | B | 21 | 2026-06-02 | 21 | OK | 3.76 | 0.66 | 6.7 | 1.3 | 46.9533 | -4.88 | 26.01 | 4.6435 | 3.3617 | 1.4771 |
| B-21-2 | B | 21 | 2026-06-02 | 21 | OK | 3.77 | 0.66 | 6.5 | 1.3 | 47.08 | -4.83 | 26.2467 | 4.5315 | 3.6532 | 1.301 |
| B-21-3 | B | 21 | 2026-06-02 | 21 | OK | 3.74 | 0.66 | 6.7 | 1.3 | 47.5067 | -5.0067 | 25.87 | no count | 3.5441 | 1.4771 |
| B-28-1 | B | 28 | 2026-06-09 | 28 | OK | 3.72 | 0.69 | 7.2 | 1.6 | 46.4433 | -4.2733 | 25.86 | 5.5798 | 4.5315 | 1.7782 |
| B-28-2 | B | 28 | 2026-06-09 | 28 | SD | 3.71 | 0.7 | 7.1 | 1.7 | 45.8567 | -4.3 | 26.2233 | 5.5185 | 4.6021 | 1.699 |
| B-28-3 | B | 28 | 2026-06-09 | 28 | OK | 3.71 | 0.68 | 7.2 | 1.6 | 46.5833 | -4.3167 | 26.1133 | 5.5682 | 4.6021 | 1.8451 |
| B-35-1 | B | 35 | 2026-06-17 | 36 | SW | 3.61 | 0.76 | 7.7 | 2.1 | 46.5133 | -3.8833 | 26.1 | 6.3424 | 5.6435 | 2.2553 |
| B-35-2 | B | 35 | 2026-06-17 | 36 | SD | 3.62 | 0.76 | 7.8 | 2.1 | 46.4 | -3.8233 | 25.88 | 6.4771 | 5.5911 | 2.1139 |
| B-35-3 | B | 35 | 2026-06-17 | 36 | SW | 3.61 | 0.76 | 7.7 | 2.2 | 46.3733 | -4.0067 | 25.56 | 6.5563 | 5.699 | 2.0792 |
| B-42-1 | B | 42 | 2026-06-23 | 42 | SW | 3.53 | 0.84 | 8.4 | 2.3 | 46.25 | -3.3767 | 25.2367 | 7.2304 | 6.3222 | 2.2788 |
| B-42-2 | B | 42 | 2026-06-23 | 42 | SW | 3.54 | 0.83 | 8.2 | 2.4 | 46.61 | -3.6767 | 24.72 | 7.1461 | 6.4314 | 2.415 |
| B-42-3 | B | 42 | 2026-06-23 | 42 | SW | 3.52 | 0.84 | 8.4 | 2.5 | 46.6967 | -3.5967 | 25.5533 | 7.0792 | 6.4472 | 2.3979 |
| C-00-1 | C | 0 | 2026-05-12 | 0 | OK | 3.78 | 0.61 | 5.8 | 0.8 | 47.2267 | -7.7933 | 27.1 | 2.1139 | 1 | 1 |
| C-00-2 | C | 0 | 2026-05-12 | 0 | OK | 3.81 | 0.65 | 5.8 | 0.8 | 47.26 | -8.09 | 27.3667 | 2 | 1 | 1 |
| C-00-3 | C | 0 | 2026-05-12 | 0 | OK | 3.78 | 0.64 | 5.9 | 0.8 | 47.0567 | -7.7433 | 27.4567 | 2.1761 | 1 | 1 |
| C-07-1 | C | 7 | 2026-05-19 | 7 | OK | 3.82 | 0.62 | 5.8 | 1.2 | 47.3867 | -7.22 | 26.7833 | 2.0414 | 1 | 1 |
| C-07-2 | C | 7 | 2026-05-19 | 7 | OK | 3.8 | 0.63 | 5.8 | 1 | 46.9467 | -7.11 | 26.81 | 2.2041 | 1 | 1 |
| C-07-3 | C | 7 | 2026-05-19 | 7 | OK | 3.79 | 0.64 | 5.8 | 1.1 | 47.1667 | -7.2167 | 27.1567 | 2.1139 | 1 | 1 |
| C-14-1 | C | 14 | 2026-05-26 | 14 | OK | 3.8 | not run | 6 | 1.3 | 46.14 | -6.27 | 26.13 | 2.0792 | 1 | 1 |
| C-14-2 | C | 14 | 2026-05-26 | 14 | OK | 3.83 | not run | 6.3 | 1.4 | 46.9833 | -6.5 | 26.6233 | 2.0792 | 1 | 1 |
| C-14-3 | C | 14 | 2026-05-26 | 14 | OK | 3.8 | not run | 6.1 | 1.4 | 46.7633 | -6.51 | 26.3633 | 2.1139 | 1 | 1 |

… (18 more rows and more columns in the original file)

**Sheet: Color readings**

| Color readings, full instrument export |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| CS-2 benchtop spectrophotometer, 45/0, D65/10. Grey rows are not used in any mean. |   |   |   |   |   |   |   |   |   |   |
| Record | Date | Time | Operator | Sample ID | Reading | L\* | a\* | b\* | Instrument comment | Used in the means? |
| 4118 | 2026-05-12 | 10:33:36 | YR | WHITE TILE | 1 | 93.25 | -0.92 | 1.4 | std check | No, instrument check |
| 4119 | 2026-05-12 | 10:34:34 | YR | WHITE TILE | 2 | 93.23 | -0.92 | 1.39 | std check | No, instrument check |
| 4120 | 2026-05-12 | 10:35:13 | YR | A-00-1 | 1 | 48.08 | -7.49 | 27.11 |   | Yes |
| 4121 | 2026-05-12 | 10:35:52 | YR | A-00-1 | 2 | 48.22 | -7.63 | 27.11 |   | Yes |
| 4122 | 2026-05-12 | 10:36:36 | YR | A-00-1 | 3 | 48.2 | -7.65 | 27.01 |   | Yes |
| 4123 | 2026-05-12 | 10:37:51 | YR | A-00-2 | 1 | 47.97 | -7.73 | 27.02 |   | Yes |
| 4124 | 2026-05-12 | 10:38:44 | YR | A-00-2 | 2 | 47.97 | -7.79 | 27.09 |   | Yes |
| 4125 | 2026-05-12 | 10:39:31 | YR | A-00-2 | 3 | 47.88 | -7.78 | 27.03 |   | Yes |
| 4126 | 2026-05-12 | 10:40:14 | YR | A-00-3 | 1 | 48.08 | -7.7 | 27.22 |   | Yes |
| 4127 | 2026-05-12 | 10:41:25 | YR | A-00-3 | 2 | 47.82 | -7.87 | 27.33 |   | Yes |
| 4128 | 2026-05-12 | 10:42:06 | YR | A-00-3 | 3 | 48.01 | -7.75 | 27.04 |   | Yes |
| 4129 | 2026-05-12 | 10:42:41 | YR | B-00-1 | 1 | 48.32 | -7.44 | 27.18 |   | Yes |
| 4130 | 2026-05-12 | 10:43:23 | YR | B-00-1 | 2 | 48.19 | -7.51 | 27.35 |   | Yes |
| 4131 | 2026-05-12 | 10:44:21 | YR | B-00-1 | 3 | 48.05 | -7.51 | 27.29 |   | Yes |
| 4132 | 2026-05-12 | 10:45:36 | YR | B-00-2 | 1 | 47.72 | -7.5 | 27.52 |   | Yes |
| 4133 | 2026-05-12 | 10:46:39 | YR | B-00-2 | 2 | 47.87 | -7.44 | 27.67 |   | Yes |
| 4134 | 2026-05-12 | 10:47:42 | YR | B-00-2 | 3 | 48.01 | -7.51 | 27.49 |   | Yes |
| 4135 | 2026-05-12 | 10:48:41 | YR | B-00-3 | 1 | 48.43 | -7.34 | 28.04 |   | Yes |
| 4136 | 2026-05-12 | 10:49:49 | YR | B-00-3 | 2 | 48.47 | -7.47 | 28.11 |   | Yes |
| 4137 | 2026-05-12 | 10:50:47 | YR | B-00-3 | 3 | 48.21 | -7.49 | 27.9 |   | Yes |
| 4138 | 2026-05-12 | 10:51:31 | YR | C-00-1 | 1 | 47.07 | -7.83 | 27.08 |   | Yes |
| 4139 | 2026-05-12 | 10:52:27 | YR | C-00-1 | 2 | 47.27 | -7.72 | 27.17 |   | Yes |
| 4140 | 2026-05-12 | 10:53:31 | YR | C-00-1 | 3 | 47.34 | -7.83 | 27.05 |   | Yes |
| 4141 | 2026-05-12 | 10:54:15 | YR | C-00-2 | 1 | 47.23 | -8.13 | 27.38 |   | Yes |
| 4142 | 2026-05-12 | 10:55:10 | YR | C-00-2 | 2 | 47.58 | -8.16 | 27.41 |   | Yes |
| 4143 | 2026-05-12 | 10:55:54 | YR | C-00-2 | 3 | 46.97 | -7.98 | 27.31 |   | Yes |
| 4144 | 2026-05-12 | 10:56:31 | YR | C-00-3 | 1 | 47.1 | -7.76 | 27.43 |   | Yes |
| 4145 | 2026-05-12 | 10:57:17 | YR | C-00-3 | 2 | 47 | -7.81 | 27.63 |   | Yes |
| 4146 | 2026-05-12 | 10:58:30 | YR | C-00-3 | 3 | 47.07 | -7.66 | 27.31 |   | Yes |
| 4147 | 2026-05-19 | 10:15:45 | YR | WHITE TILE | 1 | 93.23 | -0.93 | 1.39 | std check | No, instrument check |
| 4148 | 2026-05-19 | 10:16:40 | YR | WHITE TILE | 2 | 93.22 | -0.89 | 1.39 | std check | No, instrument check |
| 4149 | 2026-05-19 | 10:17:53 | YR | A-07-1 | 1 | 47.37 | -6.8 | 26.39 |   | Yes |
| 4150 | 2026-05-19 | 10:18:40 | YR | A-07-1 | 2 | 47.26 | -6.75 | 26.43 |   | Yes |
| 4151 | 2026-05-19 | 10:19:51 | YR | A-07-1 | 3 | 47.39 | -6.73 | 26.44 |   | Yes |
| 4152 | 2026-05-19 | 10:20:27 | YR | A-07-2 | 1 | 47.27 | -6.87 | 26.54 |   | Yes |
| 4153 | 2026-05-19 | 10:21:34 | YR | A-07-2 | 2 | 47.07 | -6.83 | 26.66 |   | Yes |
| 4154 | 2026-05-19 | 10:22:24 | YR | A-07-2 | 3 | 47.25 | -6.87 | 26.49 |   | Yes |
| 4155 | 2026-05-19 | 10:23:03 | YR | A-07-3 | 1 | 47.86 | -6.75 | 26.42 |   | Yes |
| 4156 | 2026-05-19 | 10:23:44 | YR | A-07-3 | 2 | 47.66 | -6.76 | 26.23 |   | Yes |
| 4157 | 2026-05-19 | 10:24:58 | YR | A-07-3 | 3 | 47.72 | -6.68 | 26.29 |   | Yes |
| 4158 | 2026-05-19 | 10:25:51 | YR | B-07-1 | 1 | 47.56 | -6.48 | 26.73 |   | Yes |
| 4159 | 2026-05-19 | 10:26:46 | YR | B-07-1 | 2 | 47.5 | -6.27 | 26.81 |   | Yes |
| 4160 | 2026-05-19 | 10:27:50 | YR | B-07-1 | 3 | 47.51 | -6.44 | 26.99 |   | Yes |
| 4161 | 2026-05-19 | 10:28:44 | YR | B-07-2 | 1 | 47.61 | -6.28 | 27.12 |   | Yes |
| 4162 | 2026-05-19 | 10:29:28 | YR | B-07-2 | 2 | 47.46 | -6.3 | 27.02 |   | Yes |
| 4163 | 2026-05-19 | 10:30:35 | YR | B-07-2 | 3 | 47.5 | -6.36 | 27.16 |   | Yes |
| 4164 | 2026-05-19 | 10:31:37 | YR | B-07-3 | 1 | 47.57 | -6.3 | 26.74 |   | Yes |
| 4165 | 2026-05-19 | 10:32:23 | YR | B-07-3 | 2 | 47.27 | -6.34 | 26.92 |   | Yes |
| 4166 | 2026-05-19 | 10:32:59 | YR | B-07-3 | 3 | 47.35 | -6.29 | 26.7 |   | Yes |
| 4167 | 2026-05-19 | 10:33:36 | YR | C-07-1 | 1 | 47.35 | -7.25 | 26.71 |   | Yes |
| 4168 | 2026-05-19 | 10:34:35 | YR | C-07-1 | 2 | 47.44 | -7.21 | 26.79 |   | Yes |
| 4169 | 2026-05-19 | 10:35:45 | YR | C-07-1 | 3 | 47.37 | -7.2 | 26.85 |   | Yes |
| 4170 | 2026-05-19 | 10:36:39 | YR | C-07-2 | 1 | 47.05 | -7.18 | 26.97 |   | Yes |
| 4171 | 2026-05-19 | 10:37:37 | YR | C-07-2 | 2 | 46.9 | -7.11 | 26.66 |   | Yes |
| 4172 | 2026-05-19 | 10:38:25 | YR | C-07-2 | 3 | 46.89 | -7.04 | 26.8 |   | Yes |
| 4173 | 2026-05-19 | 10:39:07 | YR | C-07-3 | 1 | 47.18 | -7.24 | 27.03 |   | Yes |
| 4174 | 2026-05-19 | 10:39:47 | YR | C-07-3 | 2 | 47.35 | -7.18 | 27.31 |   | Yes |

… (189 more rows in the original file)

**Sheet: Micro results**

| Outside lab results, Blackland Plains report BP-26-07-1183, issued July 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As reported, then the number used (&lt;10 counted as 10, E counted as a number, SPR = no count), then log10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab no. | Client sample ID | Cup ID | APC as reported | Yeast as reported | Mold as reported | LAB as reported | APC used, CFU/g | Yeast used, CFU/g | Mold used, CFU/g | LAB used, CFU/g | APC log10 | Yeast log10 | Mold log10 | LAB log10 |
| 26058211 | SL26014-A-00-1 | A-00-1 | 1,200 | &lt;10 | &lt;10 | 110 E | 1200 | 10 | 10 | 110 | 3.0792 | 1 | 1 | 2.0414 |
| 26058212 | SL26014-A-00-2 | A-00-2 | 1,900 | &lt;10 | &lt;10 | 90 E | 1900 | 10 | 10 | 90 | 3.2788 | 1 | 1 | 1.9542 |
| 26058213 | SL26014-A-00-3 | A-00-3 | 1,500 | &lt;10 | &lt;10 | 80 E | 1500 | 10 | 10 | 80 | 3.1761 | 1 | 1 | 1.9031 |
| 26058214 | SL26014-B-00-1 | B-00-1 | 2,200 | 30 E | 10 E | 110 E | 2200 | 30 | 10 | 110 | 3.3424 | 1.4771 | 1 | 2.0414 |
| 26058215 | SL26014-B-00-2 | B-00-2 | 1,800 | 20 E | 10 E | 120 E | 1800 | 20 | 10 | 120 | 3.2553 | 1.301 | 1 | 2.0792 |
| 26058216 | SL26014-B-00-3 | B-00-3 | 1,500 | 30 E | 10 E | 100 E | 1500 | 30 | 10 | 100 | 3.1761 | 1.4771 | 1 | 2 |
| 26058217 | SL26014-C-00-1 | C-00-1 | 130 E | &lt;10 | &lt;10 | &lt;10 | 130 | 10 | 10 | 10 | 2.1139 | 1 | 1 | 1 |
| 26058218 | SL26014-C-00-2 | C-00-2 | 100 E | &lt;10 | &lt;10 | &lt;10 | 100 | 10 | 10 | 10 | 2 | 1 | 1 | 1 |
| 26058219 | SL26014-C-00-3 | C-00-3 | 150 E | &lt;10 | &lt;10 | &lt;10 | 150 | 10 | 10 | 10 | 2.1761 | 1 | 1 | 1 |
| 26058414 | SL26014-A-07-1 | A-07-1 | 1,500 | &lt;10 | &lt;10 | 70 E | 1500 | 10 | 10 | 70 | 3.1761 | 1 | 1 | 1.8451 |
| 26058415 | SL26014-A-07-2 | A-07-2 | 1,400 | &lt;10 | &lt;10 | 90 E | 1400 | 10 | 10 | 90 | 3.1461 | 1 | 1 | 1.9542 |
| 26058416 | SL26014-A-07-3 | A-07-3 | 1,600 | &lt;10 | &lt;10 | 110 E | 1600 | 10 | 10 | 110 | 3.2041 | 1 | 1 | 2.0414 |
| 26058417 | SL26014-B-07-1 | B-07-1 | 2,100 | 180 | 10 E | 320 | 2100 | 180 | 10 | 320 | 3.3222 | 2.2553 | 1 | 2.5051 |
| 26058418 | SL26014-B-07-2 | B-07-2 | 2,400 | 140 | 10 E | 210 E | 2400 | 140 | 10 | 210 | 3.3802 | 2.1461 | 1 | 2.3222 |
| 26058419 | SL26014-B-07-3 | B-07-3 | 1,800 | 140 | 10 E | 290 | 1800 | 140 | 10 | 290 | 3.2553 | 2.1461 | 1 | 2.4624 |
| 26058420 | SL26014-C-07-1 | C-07-1 | 110 E | &lt;10 | &lt;10 | &lt;10 | 110 | 10 | 10 | 10 | 2.0414 | 1 | 1 | 1 |
| 26058421 | SL26014-C-07-2 | C-07-2 | 160 E | &lt;10 | &lt;10 | &lt;10 | 160 | 10 | 10 | 10 | 2.2041 | 1 | 1 | 1 |
| 26058422 | SL26014-C-07-3 | C-07-3 | 130 E | &lt;10 | &lt;10 | &lt;10 | 130 | 10 | 10 | 10 | 2.1139 | 1 | 1 | 1 |
| 26059020 | SL26014-A-14-1 | A-14-1 | 1,500 | &lt;10 | &lt;10 | 80 E | 1500 | 10 | 10 | 80 | 3.1761 | 1 | 1 | 1.9031 |
| 26059021 | SL26014-A-14-2 | A-14-2 | 1,500 | &lt;10 | &lt;10 | 100 E | 1500 | 10 | 10 | 100 | 3.1761 | 1 | 1 | 2 |
| 26059022 | SL26014-A-14-3 | A-14-3 | 1,300 | &lt;10 | &lt;10 | 140 E | 1300 | 10 | 10 | 140 | 3.1139 | 1 | 1 | 2.1461 |
| 26059023 | SL26014-B-14-1 | B-14-1 | 5,700 | 590 | 20 E | 1,700 | 5700 | 590 | 20 | 1700 | 3.7559 | 2.7709 | 1.301 | 3.2304 |
| 26059024 | SL26014-B-14-2 | B-14-2 | 4,600 | 1,200 | 20 E | 1,800 | 4600 | 1200 | 20 | 1800 | 3.6628 | 3.0792 | 1.301 | 3.2553 |
| 26059025 | SL26014-B-14-3 | B-14-3 | 4,000 | 670 | 20 E | 2,500 | 4000 | 670 | 20 | 2500 | 3.6021 | 2.8261 | 1.301 | 3.3979 |
| 26059026 | SL26014-C-14-1 | C-14-1 | 120 E | &lt;10 | &lt;10 | &lt;10 | 120 | 10 | 10 | 10 | 2.0792 | 1 | 1 | 1 |
| 26059027 | SL26014-C-14-2 | C-14-2 | 120 E | &lt;10 | &lt;10 | &lt;10 | 120 | 10 | 10 | 10 | 2.0792 | 1 | 1 | 1 |
| 26059028 | SL26014-C-14-3 | C-14-3 | 130 E | &lt;10 | &lt;10 | &lt;10 | 130 | 10 | 10 | 10 | 2.1139 | 1 | 1 | 1 |
| 26059367 | SL26014-A-21-1 | A-21-1 | 2,200 | 20 E | &lt;10 | 170 E | 2200 | 20 | 10 | 170 | 3.3424 | 1.301 | 1 | 2.2304 |
| 26059368 | SL26014-A-21-2 | A-21-2 | 1,700 | 20 E | &lt;10 | 200 E | 1700 | 20 | 10 | 200 | 3.2304 | 1.301 | 1 | 2.301 |
| 26059369 | SL26014-A-21-3 | A-21-3 | 2,800 | 20 E | &lt;10 | 190 E | 2800 | 20 | 10 | 190 | 3.4472 | 1.301 | 1 | 2.2788 |
| 26059370 | SL26014-B-21-1 | B-21-1 | 44,000 | 2,300 | 30 E | 29,000 | 44000 | 2300 | 30 | 29000 | 4.6435 | 3.3617 | 1.4771 | 4.4624 |
| 26059371 | SL26014-B-21-2 | B-21-2 | 34,000 | 4,500 | 20 E | 36,000 | 34000 | 4500 | 20 | 36000 | 4.5315 | 3.6532 | 1.301 | 4.5563 |
| 26059372 | SL26014-B-21-3 | B-21-3 | SPR | 3,500 | 30 E | 24,000 | no count | 3500 | 30 | 24000 | no count | 3.5441 | 1.4771 | 4.3802 |
| 26059373 | SL26014-C-21-1 | C-21-1 | 100 E | &lt;10 | &lt;10 | &lt;10 | 100 | 10 | 10 | 10 | 2 | 1 | 1 | 1 |
| 26059374 | SL26014-C-21-2 | C-21-2 | 170 E | &lt;10 | &lt;10 | &lt;10 | 170 | 10 | 10 | 10 | 2.2304 | 1 | 1 | 1 |
| 26059375 | SL26014-C-21-3 | C-21-3 | 130 E | &lt;10 | &lt;10 | &lt;10 | 130 | 10 | 10 | 10 | 2.1139 | 1 | 1 | 1 |
| 26059677 | SL26014-A-28-1 | A-28-1 | 3,100 | 70 E | 10 E | 310 | 3100 | 70 | 10 | 310 | 3.4914 | 1.8451 | 1 | 2.4914 |
| 26059678 | SL26014-A-28-2 | A-28-2 | 2,500 | 70 E | 10 E | 430 | 2500 | 70 | 10 | 430 | 3.3979 | 1.8451 | 1 | 2.6335 |
| 26059679 | SL26014-A-28-3 | A-28-3 | 2,900 | 80 E | 10 E | 360 | 2900 | 80 | 10 | 360 | 3.4624 | 1.9031 | 1 | 2.5563 |
| 26059680 | SL26014-B-28-1 | B-28-1 | 380,000 | 34,000 | 60 E | 240,000 | 380000 | 34000 | 60 | 240000 | 5.5798 | 4.5315 | 1.7782 | 5.3802 |
| 26059681 | SL26014-B-28-2 | B-28-2 | 330,000 | 40,000 | 50 E | 250,000 | 330000 | 40000 | 50 | 250000 | 5.5185 | 4.6021 | 1.699 | 5.3979 |
| 26059682 | SL26014-B-28-3 | B-28-3 | 370,000 | 40,000 | 70 E | 400,000 | 370000 | 40000 | 70 | 400000 | 5.5682 | 4.6021 | 1.8451 | 5.6021 |
| 26059683 | SL26014-C-28-1 | C-28-1 | 120 E | &lt;10 | &lt;10 | &lt;10 | 120 | 10 | 10 | 10 | 2.0792 | 1 | 1 | 1 |
| 26059684 | SL26014-C-28-2 | C-28-2 | 120 E | &lt;10 | &lt;10 | &lt;10 | 120 | 10 | 10 | 10 | 2.0792 | 1 | 1 | 1 |
| 26059685 | SL26014-C-28-3 | C-28-3 | 130 E | &lt;10 | &lt;10 | &lt;10 | 130 | 10 | 10 | 10 | 2.1139 | 1 | 1 | 1 |
| 26060153 | SL26014-A-35-1 | A-35-1 | 2,800 | 440 | 10 E | 520 | 2800 | 440 | 10 | 520 | 3.4472 | 2.6435 | 1 | 2.716 |
| 26060154 | SL26014-A-35-2 | A-35-2 | 4,100 | 550 | 10 E | 890 | 4100 | 550 | 10 | 890 | 3.6128 | 2.7404 | 1 | 2.9494 |
| 26060155 | SL26014-A-35-3 | A-35-3 | 4,600 | 500 | 10 E | 500 | 4600 | 500 | 10 | 500 | 3.6628 | 2.699 | 1 | 2.699 |
| 26060156 | SL26014-B-35-1 | B-35-1 | 2,200,000 | 440,000 | 180 | 2,200,000 | 2200000 | 440000 | 180 | 2200000 | 6.3424 | 5.6435 | 2.2553 | 6.3424 |
| 26060157 | SL26014-B-35-2 | B-35-2 | 3,000,000 | 390,000 | 130 | 2,100,000 | 3000000 | 390000 | 130 | 2100000 | 6.4771 | 5.5911 | 2.1139 | 6.3222 |
| 26060158 | SL26014-B-35-3 | B-35-3 | 3,600,000 | 500,000 | 120 | 2,700,000 | 3600000 | 500000 | 120 | 2700000 | 6.5563 | 5.699 | 2.0792 | 6.4314 |
| 26060159 | SL26014-C-35-1 | C-35-1 | 160 E | &lt;10 | &lt;10 | 10 E | 160 | 10 | 10 | 10 | 2.2041 | 1 | 1 | 1 |
| 26060160 | SL26014-C-35-2 | C-35-2 | 120 E | &lt;10 | &lt;10 | 10 E | 120 | 10 | 10 | 10 | 2.0792 | 1 | 1 | 1 |
| 26060161 | SL26014-C-35-3 | C-35-3 | 140 E | &lt;10 | &lt;10 | 10 E | 140 | 10 | 10 | 10 | 2.1461 | 1 | 1 | 1 |
| 26060375 | SL26014-A-42-1 | A-42-1 | 11,000 | 2,600 | 20 E | 1,800 | 11000 | 2600 | 20 | 1800 | 4.0414 | 3.415 | 1.301 | 3.2553 |
| 26060376 | SL26014-A-42-S | A-42-S | 7,800 | 2,000 | 20 E | 2,000 | 7800 | 2000 | 20 | 2000 | 3.8921 | 3.301 | 1.301 | 3.301 |
| 26060377 | SL26014-A-42-3 | A-42-3 | 9,200 | 3,100 | 30 E | 1,100 | 9200 | 3100 | 30 | 1100 | 3.9638 | 3.4914 | 1.4771 | 3.0414 |

… (18 more rows in the original file)

**Sheet: Ballots**

| Sensory ballots, decoded |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As entered by the panel lead. Product is looked up from the code key on the right. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session date | Pull day | Panelist | Serving order | Sample code | Product code | Appearance | Flavor | Texture | Overall quality | Comments | Pull day | Sample code | Product code |
| 2026-05-12 | 0 | P01 | 1 | 790 | B | 7 | 6 | 6 | 6 |   | 0 | 703 | C |
| 2026-05-12 | 0 | P01 | 2 | 703 | C | 7 | 7 | 7 | 7 |   | 0 | 790 | B |
| 2026-05-12 | 0 | P01 | 3 | 807 | A | 7 | 8 | 7 | 7 |   | 0 | 807 | A |
| 2026-05-12 | 0 | P02 | 1 | 790 | B | 7 | 6 | 8 | 8 |   | 14 | 164 | B |
| 2026-05-12 | 0 | P02 | 2 | 807 | A | 8 | 7 | 9 | 7 |   | 14 | 425 | A |
| 2026-05-12 | 0 | P02 | 3 | 703 | C | 8 | 8 | 8 | 8 |   | 14 | 736 | C |
| 2026-05-12 | 0 | P03 | 1 | 790 | B | 7 | 7 | 8 | 7 |   | 28 | 531 | C |
| 2026-05-12 | 0 | P03 | 2 | 807 | A | 7 | 8 | 7 | 7 |   | 28 | 704 | B |
| 2026-05-12 | 0 | P03 | 3 | 703 | C | 8 | 8 | 8 | 8 |   | 28 | 839 | A |
| 2026-05-12 | 0 | P04 | 1 | 807 | A | 8 | 9 | 7 | 8 |   | 42 | 650 | A |
| 2026-05-12 | 0 | P04 | 2 | 703 | C | 8 | 8 | 8 | 8 | very fresh | 42 | 766 | C |
| 2026-05-12 | 0 | P04 | 3 | 790 | B | 8 | 7 | 8 | 8 |   | 56 | 306 | C |
| 2026-05-12 | 0 | P05 | 1 | 703 | C | 8 | 8 | 8 | 8 |   | 56 | 785 | A |
| 2026-05-12 | 0 | P05 | 2 | 790 | B | 9 | 8 | 9 | 9 |   |   |   |   |
| 2026-05-12 | 0 | P05 | 3 | 807 | A | 7 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P06 | 1 | 703 | C | 7 | 7 | 6 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P06 | 2 | 790 | B | 7 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P06 | 3 | 807 | A | 8 | 9 | 8 | 9 |   |   |   |   |
| 2026-05-12 | 0 | P07 | 1 | 790 | B | 9 | 7 | 8 | 8 |   |   |   |   |
| 2026-05-12 | 0 | P07 | 2 | 807 | A | 8 | 8 | 9 | 8 |   |   |   |   |
| 2026-05-12 | 0 | P07 | 3 | 703 | C | 8 | 8 | 8 | 8 |   |   |   |   |
| 2026-05-12 | 0 | P08 | 1 | 790 | B | 7 | 8 | 7 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P08 | 2 | 703 | C | 8 | 9 | 8 | 8 |   |   |   |   |
| 2026-05-12 | 0 | P08 | 3 | 807 | A | 8 | 8 | 7 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P09 | 1 | 703 | C | 8 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P09 | 2 | 807 | A | 8 | 8 | 8 | 7 |   |   |   |   |
| 2026-05-12 | 0 | P09 | 3 | 790 | B | 7 | 7 | 7 | 6 |   |   |   |   |
| 2026-05-12 | 0 | P10 | 1 | 807 | A | 9 | 9 | 9 | 8 |   |   |   |   |
| 2026-05-12 | 0 | P10 | 2 | 790 | B | 9 | 9 | 9 | 9 |   |   |   |   |
| 2026-05-12 | 0 | P10 | 3 | 703 | C | 8 | 8 | 8 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P01 | 1 | 736 | C | 8 | 8 | 7 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P01 | 2 | 425 | A | 8 | 8 | 8 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P01 | 3 | 164 | B | 7 | 8 | 7 | 7 | a touch sharp |   |   |   |
| 2026-05-26 | 14 | P02 | 1 | 736 | C | 8 | 9 | 8 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P02 | 2 | 164 | B | 9 | 8 | 9 | 9 |   |   |   |   |
| 2026-05-26 | 14 | P02 | 3 | 425 | A | 8 | 9 | 8 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P03 | 1 | 164 | B | 8 | 8 | 9 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P03 | 2 | 425 | A | 7 | 7 | 8 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P03 | 3 | 736 | C | 7 | 8 | 7 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P04 | 1 | 736 | C | 8 | 9 | 9 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P04 | 2 | 164 | B | 8 | 8 | 8 | 9 |   |   |   |   |
| 2026-05-26 | 14 | P04 | 3 | 425 | A | 8 | 8 | 8 | 8 | bright, limey |   |   |   |
| 2026-05-26 | 14 | P05 | 1 | 425 | A | 7 | 7 | 8 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P05 | 2 | 736 | C | 8 | 8 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P05 | 3 | 164 | B | 6 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P06 | 1 | 164 | B | 6 | 7 | 6 | 6 |   |   |   |   |
| 2026-05-26 | 14 | P06 | 2 | 736 | C | 6 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P06 | 3 | 425 | A | 6 | 8 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P08 | 1 | 164 | B | 8 | 8 | 8 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P08 | 2 | 736 | C | 7 | 8 | 7 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P08 | 3 | 425 | A | 7 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P09 | 1 | 164 | B | 7 | 6 | 7 | 5 |   |   |   |   |
| 2026-05-26 | 14 | P09 | 2 | 425 | A | 7 | 7 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P09 | 3 | 736 | C | 7 | 8 | 7 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P10 | 1 | 425 | A | 7 | 7 | 8 | 7 |   |   |   |   |
| 2026-05-26 | 14 | P10 | 2 | 736 | C | 9 | 8 | 9 | 8 |   |   |   |   |
| 2026-05-26 | 14 | P10 | 3 | 164 | B | 8 | 7 | 7 | 7 |   |   |   |   |

… (64 more rows in the original file)

**Sheet: Pull log**

| Pull log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the header and comments of each bench log sheet. Walk-in 3 target 38 ± 2 °F. |   |   |   |   |   |   |   |   |
| Scheduled day | Date pulled | Actual age, days | Analyst | Walk-in min, °F | Walk-in max, °F | pH meter slope, % | Bostwick sample, °C | Comments on the log |
| 0 | 2026-05-12 | 0 | YR | 37.4 | 38.9 | 98.9 | 20 | Start of study. All cups on the back left rack, walk-in 3. |
| 7 | 2026-05-19 | 7 | YR | 36.8 | 39.2 | 98.7 | 20 |   |
| 14 | 2026-05-26 | 14 | LD | 36.9 | 39.4 | 98.5 | 20 | TA not run, out of 0.1 N NaOH (on back order). Everything else done. |
| 21 | 2026-06-02 | 21 | YR | 37 | 39.1 | 98.6 | 20 | NaOH in, TA back on. |
| 28 | 2026-06-09 | 28 | YR | 36.7 | 39.6 | 97.9 | 20 | B starting to look different from A and C. |
| 35 | 2026-06-17 | 36 | LD | 36.8 | 44.3 | 97.6 | 20 | Storm took the power out Tue 6/16, 1:40 to 4:15 pm. Walk-in peaked at 44.3 F, back under 40 F by 6:30 pm. Pull moved to Wed 6/17, so actual age is 36 days. All three variables pulled and sampled for micro that day. |
| 42 | 2026-06-23 | 42 | YR | 36.9 | 39.3 | 98.8 | 20 | New pH electrode since last pull. A-42-2 had a bad lid seal and was leaking, used the spare. B stopped after this pull per protocol 6.4 (swollen two pulls in a row). Rest of B dumped. |
| 49 | 2026-06-30 | 49 | LD | 37.1 | 39.5 | 98.6 | 20 | A and C only. |
| 56 | 2026-07-07 | 56 | YR | 37 | 39.2 | 98.4 | 20 | Last pull. A and C only. |

## SL-26-014\_shelf\_life\_report.docx

[Open the file](output/SL-26-014_shelf_life_report.docx) · Word document, 472 KB

Roasted Salsa Verde, 16 oz cup: no-preservative formula with and without high pressure processing (HPP)

| **Prepared by** | **Prepared for**                                                                     | **Study dates**        | **Report date** |
|-----------------|--------------------------------------------------------------------------------------|------------------------|-----------------|
| Luz Dixon       | Agnieszka Tanaka, for Rachel Foster (Own Brands) and Kathleen Shaw (Central Kitchen) | May 12 to July 7, 2026 | July 15, 2026   |

#### 1. Summary

**No product met every limit for the full 56 days.** The no-preservative salsa with HPP lasted longest. It met every limit through Day 49 and missed one on Day 56: too much liquid had separated. The current formula met every limit through Day 42. Without preservatives or HPP, the salsa met every limit only through Day 21.

Table 1. Where each product ran out

[TABLE]

The end point is the first pull where any limit in the protocol was missed. Cups were pulled once a week, so each product crossed its limit sometime in the week before its end point.

##### How each one held up

- **Current formula.** Yeast was the first limit missed, on Day 49. By Day 56 it had reached 4.76 log (about 58,000 per gram), and overall quality had dropped to 5.0 against a minimum of 6.0, with comments such as “sour, kind of fermented.” No cup swelled.

- **No preservatives.** On Day 28 tasters called it yeasty, fizzy and sour. At the next pull, Day 36, two of the three cups were swollen. All three were swollen on Day 42, and testing stopped there as the protocol requires.

- **No preservatives + HPP.** The lab found no yeast or mold in any cup at any pull, and no cup swelled. Overall quality was 6.4 on Day 56, above the minimum. Free serum climbed steadily, and all three Day 56 cups were over the limit (3.2% to 3.4%). Tasters noticed it: “watery on top,” “had to stir it,” “tastes good, thin.”

**One storage event.** A power outage on June 16 (Day 35) warmed the walk-in to 44.3 °F at its peak; the target is 38 ± 2 °F. That week’s pull moved by a day, to Day 36. The no-preservative salsa had already passed its end point. The other two reached theirs later, and this study cannot show whether the warm spell brought those forward.

#### 2. The three limits that were missed first

In every chart the dashed red line is the limit, the shaded side is out of limits, and a red ring marks a result that missed. Points are averages, plotted at actual age.

Figure 1. Yeast

Yeast crossed its limit at Day 28 without preservatives and at Day 49 in the current formula. With HPP none was found. Each step up the scale is ten times more yeast.

(picture: Line chart of yeast against age. No preservatives crosses the 4.00 log limit at Day 28, current formula at Day 49, HPP stays at none found to Day 56.)

Figure 2. Free serum (liquid that drains off)

All three got wetter with age. The HPP salsa was highest at every pull and crossed the limit at Day 56.

(picture: Line chart of free serum against age. HPP reaches 3.27 percent at Day 56, over the 3.0 percent limit. Current formula reaches 2.17 percent.)

Figure 3. Overall quality, scored by the taste panel

8 to 10 tasters scored each session; 6 is acceptable and 5 is not. Sessions ran every second pull.

(picture: Line chart of overall quality against age. No preservatives falls to 4.9 at Day 28, current formula to 5.0 at Day 56, HPP is 6.4 at Day 56. Minimum is 6.0.)

#### 3. All the limits

Table 2 shows the first pull where each limit was missed. “Met” means it held at every pull tested.

Table 2. First miss by test

| **Test**                   | **Limit**           | **Current formula (A)** | **No preservatives (B)\*** | **No preservatives + HPP (C)** |
|----------------------------|---------------------|-------------------------|----------------------------|--------------------------------|
| Swollen cups               | None allowed        | Met                     | **Day 36 (2 of 3 cups)**   | Met                            |
| Yeast                      | 4.00 log maximum    | **Day 49 (4.20)**       | **Day 28 (4.58)**          | Met                            |
| Overall quality            | 6.0 minimum         | **Day 56 (5.0)**        | **Day 28 (4.9)**           | Met                            |
| Free serum                 | 3.0% maximum        | Met                     | Met                        | **Day 56 (3.27%)**             |
| Lactic acid bacteria (LAB) | 6.00 log maximum    | Met                     | **Day 36 (6.37)**          | Met                            |
| Mold                       | 3.00 log maximum    | Met                     | Met                        | Met                            |
| pH (acidity)               | 4.20 maximum        | Met                     | Met                        | Met                            |
| Green color, a\*           | No higher than -2.0 | Met                     | Met                        | Met                            |
| Thickness, Bostwick        | 5.0 to 9.0 cm       | Met                     | Met                        | Met                            |

\* No preservatives was tested to Day 42 only, and its last taste session was Day 28.

Figure 4. pH, lactic acid bacteria, color and thickness

Of these four, only lactic acid bacteria (souring bacteria) went over, and only without preservatives or HPP. That salsa also turned more acidic (pH 3.79 to 3.53) and thinner after Day 21. Green color faded in all three and stayed within the limit.

(picture: Legend for Figure 4)

(picture: Four line charts against age. pH: all products below the 4.20 limit. Lactic acid bacteria: no preservatives over the 6.00 limit at Days 36 and 42. Green color a\*: all below the -2.0 limit. Bostwick flow: all between 5.0 and 9.0 cm.)

#### 4. How the study was run

**Products.** All were made May 11, 2026 on kettle line 2 and filled cold into the 16 oz PET cup with peelable film lid. Ages count from Day 0, May 12.

Table 3. Products tested

| **Product**                    | **Formula**                                              | **Lot**  | **Treatment**                                                |
|--------------------------------|----------------------------------------------------------|----------|--------------------------------------------------------------|
| **Current formula (A)**        | Potassium sorbate and sodium benzoate                    | CK26131A | None                                                         |
| **No preservatives (B)**       | No preservatives; added lime juice and cultured dextrose | CK26131B | None                                                         |
| **No preservatives + HPP (C)** | Same batch as B                                          | CK26131C | HPP at 600 MPa (87,000 psi) for 3 minutes, evening of May 11 |

**Storage and pulls.** Cups were held in the dark in walk-in 3 at 38 ± 2 °F. Three cups of each product were opened at each weekly pull. The micro sample came out first, then color and bench tests.

**Tests.** In our lab: package check, pH (TS-102), titratable acidity (TS-104), Bostwick consistency (TS-110), free serum (TS-118, 5-minute drain) and color (TS-121). Blackland Plains Analytical Laboratories ran yeast, mold, lactic acid bacteria and aerobic plate count (report BP-26-07-1183, July 14, 2026). The in-house trained panel scored a 9-point quality scale from separate cups of the same lots (TS-140).

**Averages.** Limits apply to the average of the three cups, except that one swollen cup is a miss. Microbial counts are converted to log10 for each cup and then averaged; one log is a tenfold change. Counts reported as none found (\<10) are entered as 10, or 1.00 log. The “per gram” figures in this report are the log averages converted back.

**What the study covers.** One production day, at refrigerated storage. The protocol tests quality and spoilage; it does not include tests for pathogens.

#### 5. Deviations and data notes

| **Pull** | **What happened**                                                                                                                                              | **Effect on the results**                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Day 14   | Titratable acidity was not run; the lab was out of titrant (0.1 N NaOH).                                                                                       | No acidity result for any product. It has no limit.                                                            |
| Day 14   | Color on cup B-14-2 was re-read because of a bubble under the glass.                                                                                           | The re-read is used and the first set dropped, as the protocol says.                                           |
| Day 21   | Spreading growth covered the aerobic plates for cup B-21-3, so there was no count.                                                                             | That average is from two cups. Aerobic count has no limit.                                                     |
| Day 35   | Power was out June 16 from 1:40 to 4:15 pm. The walk-in peaked at 44.3 °F and was back under 40 °F by 6:30 pm. The pull moved to June 17.                      | Results are reported at their actual age, 36 days. The effect of the warm spell on later results is not known. |
| Day 42   | Cup A-42-2 leaked from a bad lid seal and was not tested.                                                                                                      | Replaced by the spare, so the average is still three cups.                                                     |
| Day 42   | The pH meter had a new electrode, fitted since the Day 35 pull.                                                                                                | None seen. Meter checks were 97.6% before and 98.8% after.                                                     |
| Day 42   | No preservatives was not served to the panel, because cups had swollen and yeast was over 100,000 per gram at the pull before. It was stopped after this pull. | Both steps follow the protocol. There is no taste score for it after Day 28 and no data after Day 42.          |

#### Appendix: full tables

Cup results are mean ± standard deviation of three cups. Shaded red = limit missed. The cup-level data are in SL-26-014_shelf_life_data.xlsx.

Table A1. Package and bench tests

| **Product**       | **Age, days** | **Package check**      | **pH**      | **Titratable acidity, % citric** | **Bostwick, cm in 30 s** | **Free serum, %** |
|-------------------|---------------|------------------------|-------------|----------------------------------|--------------------------|-------------------|
| A, current        | 0             | OK                     | 3.85 ± 0.01 | 0.58 ± 0.01                      | 5.97 ± 0.25              | 0.63 ± 0.15       |
| A, current        | 7             | OK                     | 3.85 ± 0.01 | 0.59 ± 0.01                      | 6.10 ± 0.20              | 0.77 ± 0.15       |
| A, current        | 14            | OK                     | 3.85 ± 0.01 | not run                          | 6.27 ± 0.15              | 1.03 ± 0.15       |
| A, current        | 21            | OK                     | 3.86 ± 0.01 | 0.57 ± 0.01                      | 6.37 ± 0.12              | 1.10 ± 0.10       |
| A, current        | 28            | OK                     | 3.85 ± 0.02 | 0.59 ± 0.02                      | 6.57 ± 0.06              | 1.27 ± 0.12       |
| A, current        | 36            | OK                     | 3.84 ± 0.01 | 0.60 ± 0.01                      | 6.20 ± 0.20              | 1.50 ± 0.10       |
| A, current        | 42            | OK                     | 3.83 ± 0.02 | 0.61 ± 0.01                      | 6.73 ± 0.21              | 1.70 ± 0.10       |
| A, current        | 49            | OK                     | 3.81 ± 0.01 | 0.62 ± 0.01                      | 6.70 ± 0.20              | 1.87 ± 0.06       |
| A, current        | 56            | OK                     | 3.78 ± 0.01 | 0.63 ± 0.01                      | 7.07 ± 0.15              | 2.17 ± 0.06       |
| B, no pres.       | 0             | OK                     | 3.79 ± 0.00 | 0.62 ± 0.01                      | 6.33 ± 0.25              | 0.63 ± 0.06       |
| B, no pres.       | 7             | OK                     | 3.79 ± 0.01 | 0.63 ± 0.01                      | 6.20 ± 0.26              | 0.73 ± 0.06       |
| B, no pres.       | 14            | OK                     | 3.78 ± 0.01 | not run                          | 6.57 ± 0.15              | 1.00 ± 0.10       |
| B, no pres.       | 21            | OK                     | 3.76 ± 0.02 | 0.66 ± 0.00                      | 6.63 ± 0.12              | 1.30 ± 0.00       |
| B, no pres.       | 28            | 1 domed                | 3.71 ± 0.01 | 0.69 ± 0.01                      | 7.17 ± 0.06              | 1.63 ± 0.06       |
| B, no pres.       | 36            | **2 swollen, 1 domed** | 3.61 ± 0.01 | 0.76 ± 0.00                      | 7.73 ± 0.06              | 2.13 ± 0.06       |
| B, no pres.       | 42            | **3 swollen**          | 3.53 ± 0.01 | 0.84 ± 0.01                      | 8.33 ± 0.12              | 2.40 ± 0.10       |
| C, no pres. + HPP | 0             | OK                     | 3.79 ± 0.02 | 0.63 ± 0.02                      | 5.83 ± 0.06              | 0.80 ± 0.00       |
| C, no pres. + HPP | 7             | OK                     | 3.80 ± 0.02 | 0.63 ± 0.01                      | 5.80 ± 0.00              | 1.10 ± 0.10       |
| C, no pres. + HPP | 14            | OK                     | 3.81 ± 0.02 | not run                          | 6.13 ± 0.15              | 1.37 ± 0.06       |
| C, no pres. + HPP | 21            | OK                     | 3.78 ± 0.01 | 0.64 ± 0.01                      | 6.27 ± 0.15              | 1.77 ± 0.15       |
| C, no pres. + HPP | 28            | OK                     | 3.79 ± 0.03 | 0.64 ± 0.00                      | 6.33 ± 0.12              | 1.93 ± 0.12       |
| C, no pres. + HPP | 36            | OK                     | 3.80 ± 0.02 | 0.64 ± 0.01                      | 6.73 ± 0.15              | 2.23 ± 0.06       |
| C, no pres. + HPP | 42            | OK                     | 3.78 ± 0.00 | 0.64 ± 0.01                      | 6.90 ± 0.10              | 2.47 ± 0.06       |
| C, no pres. + HPP | 49            | OK                     | 3.77 ± 0.01 | 0.64 ± 0.01                      | 7.23 ± 0.06              | 2.67 ± 0.15       |
| C, no pres. + HPP | 56            | OK                     | 3.77 ± 0.01 | 0.64 ± 0.00                      | 7.43 ± 0.06              | **3.27 ± 0.12**   |

Limits: no swollen cup; pH 4.20 maximum; Bostwick 5.0 to 9.0; free serum 3.0 maximum. Domed = slight dome, lid still gives; not a miss.

Table A2. Sensory means, 9-point scale

| **Product**       | **Age, days** | **Appearance** | **Flavor** | **Texture** | **Overall quality** | **Panelists** |
|-------------------|---------------|----------------|------------|-------------|---------------------|---------------|
| A, current        | 0             | 7.8            | 8.1        | 7.8         | 7.5                 | 10            |
| A, current        | 14            | 7.2            | 7.6        | 7.7         | 7.4                 | 9             |
| A, current        | 28            | 7.5            | 7.5        | 7.7         | 7.4                 | 10            |
| A, current        | 42            | 6.4            | 6.4        | 6.8         | 6.5                 | 8             |
| A, current        | 56            | 6.0            | 5.1        | 6.6         | **5.0**             | 9             |
| B, no pres.       | 0             | 7.7            | 7.2        | 7.7         | 7.5                 | 10            |
| B, no pres.       | 14            | 7.4            | 7.4        | 7.6         | 7.2                 | 9             |
| B, no pres.       | 28            | 6.4            | 4.6        | 6.5         | **4.9**             | 10            |
| C, no pres. + HPP | 0             | 7.8            | 7.8        | 7.6         | 7.7                 | 10            |
| C, no pres. + HPP | 14            | 7.6            | 8.1        | 7.6         | 7.6                 | 9             |
| C, no pres. + HPP | 28            | 7.7            | 8.0        | 7.7         | 8.0                 | 10            |
| C, no pres. + HPP | 42            | 7.0            | 7.1        | 6.6         | 6.8                 | 8             |
| C, no pres. + HPP | 56            | 6.3            | 6.8        | 5.7         | 6.4                 | 9             |

Limit: overall quality 6.0 minimum. The other scores are for information.

Table A3. Microbiology, log10 CFU/g

| **Product**       | **Age, days** | **Aerobic plate count** | **Yeast**       | **Mold**    | **Lactic acid bacteria** |
|-------------------|---------------|-------------------------|-----------------|-------------|--------------------------|
| A, current        | 0             | 3.18 ± 0.10             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.97 ± 0.07              |
| A, current        | 7             | 3.18 ± 0.03             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.95 ± 0.10              |
| A, current        | 14            | 3.16 ± 0.04             | 1.00 ± 0.00     | 1.00 ± 0.00 | 2.02 ± 0.12              |
| A, current        | 21            | 3.34 ± 0.11             | 1.30 ± 0.00     | 1.00 ± 0.00 | 2.27 ± 0.04              |
| A, current        | 28            | 3.45 ± 0.05             | 1.86 ± 0.03     | 1.00 ± 0.00 | 2.56 ± 0.07              |
| A, current        | 36            | 3.57 ± 0.11             | 2.69 ± 0.05     | 1.00 ± 0.00 | 2.79 ± 0.14              |
| A, current        | 42            | 3.97 ± 0.07             | 3.40 ± 0.10     | 1.36 ± 0.10 | 3.20 ± 0.14              |
| A, current        | 49            | 4.38 ± 0.12             | **4.20 ± 0.05** | 1.59 ± 0.11 | 3.51 ± 0.02              |
| A, current        | 56            | 4.85 ± 0.04             | **4.76 ± 0.11** | 1.75 ± 0.18 | 3.82 ± 0.09              |
| B, no pres.       | 0             | 3.26 ± 0.08             | 1.42 ± 0.10     | 1.00 ± 0.00 | 2.04 ± 0.04              |
| B, no pres.       | 7             | 3.32 ± 0.06             | 2.18 ± 0.06     | 1.00 ± 0.00 | 2.43 ± 0.10              |
| B, no pres.       | 14            | 3.67 ± 0.08             | 2.89 ± 0.16     | 1.30 ± 0.00 | 3.29 ± 0.09              |
| B, no pres.       | 21            | 4.59 ± 0.08†            | 3.52 ± 0.15     | 1.42 ± 0.10 | 4.47 ± 0.09              |
| B, no pres.       | 28            | 5.56 ± 0.03             | **4.58 ± 0.04** | 1.77 ± 0.07 | 5.46 ± 0.12              |
| B, no pres.       | 36            | 6.46 ± 0.11             | **5.64 ± 0.05** | 2.15 ± 0.09 | **6.37 ± 0.06**          |
| B, no pres.       | 42            | 7.15 ± 0.08             | **6.40 ± 0.07** | 2.36 ± 0.07 | **6.87 ± 0.24**          |
| C, no pres. + HPP | 0             | 2.10 ± 0.09             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 7             | 2.12 ± 0.08             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 14            | 2.09 ± 0.02             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 21            | 2.11 ± 0.12             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 28            | 2.09 ± 0.02             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 36            | 2.14 ± 0.06             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.00 ± 0.00              |
| C, no pres. + HPP | 42            | 2.18 ± 0.13             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.20 ± 0.17              |
| C, no pres. + HPP | 49            | 2.17 ± 0.07             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.10 ± 0.17              |
| C, no pres. + HPP | 56            | 2.18 ± 0.09             | 1.00 ± 0.00     | 1.00 ± 0.00 | 1.30 ± 0.00              |

Limits: yeast 4.00, mold 3.00, lactic acid bacteria 6.00 maximum; aerobic count is for information. 1.00 ± 0.00 = none found (\<10 CFU/g), except mold in A at 28 and 36 days, B at 0 and 7 days, and lactic acid bacteria in C at 36 days, where all three cups were estimated at 10 CFU/g. † Two cups.

Table A4. Color

| **Product**       | **Age, days** | **L\***      | **a\***      | **b\***      | **ΔE\*ab from Day 0** |
|-------------------|---------------|--------------|--------------|--------------|-----------------------|
| A, current        | 0             | 48.03 ± 0.12 | -7.71 ± 0.10 | 27.11 ± 0.08 | –                     |
| A, current        | 7             | 47.43 ± 0.29 | -6.78 ± 0.07 | 26.43 ± 0.13 | 1.29                  |
| A, current        | 14            | 47.07 ± 0.36 | -5.82 ± 0.04 | 26.34 ± 0.31 | 2.25                  |
| A, current        | 21            | 46.74 ± 0.13 | -5.19 ± 0.08 | 25.67 ± 0.07 | 3.17                  |
| A, current        | 28            | 46.40 ± 0.33 | -4.61 ± 0.06 | 25.23 ± 0.35 | 3.97                  |
| A, current        | 36            | 45.81 ± 0.29 | -4.16 ± 0.07 | 25.18 ± 0.44 | 4.60                  |
| A, current        | 42            | 45.93 ± 0.13 | -3.93 ± 0.12 | 25.09 ± 0.25 | 4.77                  |
| A, current        | 49            | 46.00 ± 0.53 | -3.57 ± 0.09 | 25.06 ± 0.27 | 5.04                  |
| A, current        | 56            | 45.66 ± 0.19 | -3.47 ± 0.08 | 24.90 ± 0.23 | 5.33                  |
| B, no pres.       | 0             | 48.14 ± 0.25 | -7.47 ± 0.03 | 27.62 ± 0.37 | –                     |
| B, no pres.       | 7             | 47.48 ± 0.07 | -6.34 ± 0.05 | 26.91 ± 0.17 | 1.49                  |
| B, no pres.       | 14            | 47.26 ± 0.50 | -5.41 ± 0.05 | 26.77 ± 0.25 | 2.39                  |
| B, no pres.       | 21            | 47.18 ± 0.29 | -4.91 ± 0.09 | 26.04 ± 0.19 | 3.16                  |
| B, no pres.       | 28            | 46.29 ± 0.39 | -4.30 ± 0.02 | 26.07 ± 0.19 | 3.98                  |
| B, no pres.       | 36            | 46.43 ± 0.07 | -3.90 ± 0.09 | 25.85 ± 0.27 | 4.33                  |
| B, no pres.       | 42            | 46.52 ± 0.24 | -3.55 ± 0.16 | 25.17 ± 0.42 | 4.90                  |
| C, no pres. + HPP | 0             | 47.18 ± 0.11 | -7.88 ± 0.19 | 27.31 ± 0.19 | –                     |
| C, no pres. + HPP | 7             | 47.17 ± 0.22 | -7.18 ± 0.06 | 26.92 ± 0.21 | 0.80                  |
| C, no pres. + HPP | 14            | 46.63 ± 0.44 | -6.43 ± 0.14 | 26.37 ± 0.25 | 1.81                  |
| C, no pres. + HPP | 21            | 46.41 ± 0.49 | -5.78 ± 0.11 | 26.03 ± 0.25 | 2.57                  |
| C, no pres. + HPP | 28            | 45.96 ± 0.33 | -5.36 ± 0.09 | 25.77 ± 0.48 | 3.19                  |
| C, no pres. + HPP | 36            | 45.91 ± 0.42 | -4.98 ± 0.05 | 25.74 ± 0.12 | 3.53                  |
| C, no pres. + HPP | 42            | 45.72 ± 0.25 | -4.74 ± 0.13 | 25.21 ± 0.30 | 4.04                  |
| C, no pres. + HPP | 49            | 45.38 ± 0.24 | -4.15 ± 0.06 | 25.38 ± 0.22 | 4.56                  |
| C, no pres. + HPP | 56            | 45.34 ± 0.29 | -4.09 ± 0.03 | 24.99 ± 0.22 | 4.80                  |

Limit: a\* no higher than -2.0. L\* is lightness, a\* runs green (minus) to red (plus), b\* blue to yellow. ΔE\*ab (CIE 1976) is the total color change from the same product at Day 0.
