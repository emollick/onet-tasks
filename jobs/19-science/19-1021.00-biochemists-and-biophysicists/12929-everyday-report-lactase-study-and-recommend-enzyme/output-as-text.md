# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-26-037\_calculations.xlsx

[Open the file](output/TR-26-037_calculations.xlsx) · Excel workbook, 32 KB

**Sheet: Read me**

- TR-26-037 calculations (SP-26-014, NB-2217)
- Supports the tables in the report. Blue = data or input; black = formula.
- Dose: regression points (lactose 1.0 to 0.02 g/L) and the live regression.
- Selection and cost: dose rule, criteria and cost for 20 h and 16 h holds. Change hold, price, discount or volume to recalculate.
- Kinetics: each rate with the fitted value and residual. The constants are the result of a nonlinear fit done outside the workbook (unweighted least squares, competitive inhibition) and are entered as values.

**Sheet: Dose**

| Dose regression: ln(lactose) on dose × actual time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
|   | L1 | L2 | L3 |   |   |   |
| Points | 20 | 22 | 14 |   |   |   |
| Slope | -0.1826 | -0.2778 | -0.6284 |   |   |   |
| Intercept | 3.9067 | 4.9034 | 9.8844 |   |   |   |
| r² | 0.999 | 0.9994 | 0.9985 |   |   |   |
| Target lactose, g/L | 0.1 | 0.1 | 0.1 |   |   |   |
| Dose × time at target | 34.014 | 25.9404 | 19.3944 |   |   |   |
| sample\_id | prep | dose, mL/L | actual h | lactose, g/L | dose × time | ln(lactose) |
| M26-030 | L1 | 1.2 | 18 | 0.944 | 21.6 | -0.0576 |
| M26-031 | L1 | 1.2 | 20 | 0.611 | 24 | -0.4927 |
| M26-032 | L1 | 1.2 | 22 | 0.388 | 26.4 | -0.9467 |
| M26-033 | L1 | 1.2 | 24 | 0.245 | 28.8 | -1.4065 |
| M26-041 | L1 | 1.2 | 18 | 0.959 | 21.6 | -0.0419 |
| M26-042 | L1 | 1.2 | 20 | 0.634 | 24 | -0.4557 |
| M26-043 | L1 | 1.2 | 22 | 0.401 | 26.4 | -0.9138 |
| M26-044 | L1 | 1.2 | 24 | 0.261 | 28.8 | -1.3432 |
| M26-050 | L1 | 1.6 | 14 | 0.846 | 22.4 | -0.1672 |
| M26-051 | L1 | 1.6 | 16.05 | 0.459 | 25.68 | -0.7787 |
| M26-052 | L1 | 1.6 | 18 | 0.26 | 28.8 | -1.3471 |
| M26-053 | L1 | 1.6 | 20 | 0.15 | 32 | -1.8971 |
| M26-054 | L1 | 1.6 | 22 | 0.081 | 35.2 | -2.5133 |
| M26-055 | L1 | 1.6 | 24 | 0.042 | 38.4 | -3.1701 |
| M26-061 | L1 | 1.6 | 14 | 0.851 | 22.4 | -0.1613 |
| M26-062 | L1 | 1.6 | 16.05 | 0.462 | 25.68 | -0.7722 |
| M26-063 | L1 | 1.6 | 18 | 0.26 | 28.8 | -1.3471 |
| M26-064 | L1 | 1.6 | 20 | 0.152 | 32 | -1.8839 |
| M26-065 | L1 | 1.6 | 22 | 0.079 | 35.2 | -2.5383 |
| M26-066 | L1 | 1.6 | 24 | 0.047 | 38.4 | -3.0576 |
| M26-076 | L2 | 0.8 | 22 | 1 | 17.6 | 0 |
| M26-077 | L2 | 0.8 | 24 | 0.628 | 19.2 | -0.4652 |
| M26-087 | L2 | 0.8 | 22 | 1 | 17.6 | 0 |
| M26-088 | L2 | 0.8 | 24 | 0.652 | 19.2 | -0.4277 |
| M26-095 | L2 | 1.2 | 16.05 | 0.642 | 19.26 | -0.4432 |
| M26-096 | L2 | 1.2 | 18 | 0.342 | 21.6 | -1.0729 |
| M26-097 | L2 | 1.2 | 20 | 0.169 | 24 | -1.7779 |
| M26-098 | L2 | 1.2 | 22 | 0.089 | 26.4 | -2.4191 |
| M26-099 | L2 | 1.2 | 24 | 0.042 | 28.8 | -3.1701 |
| M26-106 | L2 | 1.2 | 16.05 | 0.648 | 19.26 | -0.4339 |
| M26-107 | L2 | 1.2 | 18 | 0.334 | 21.6 | -1.0966 |
| M26-108 | L2 | 1.2 | 20 | 0.173 | 24 | -1.7545 |
| M26-109 | L2 | 1.2 | 22 | 0.089 | 26.4 | -2.4191 |
| M26-110 | L2 | 1.2 | 24 | 0.046 | 28.8 | -3.0791 |
| M26-115 | L2 | 1.6 | 12 | 0.654 | 19.2 | -0.4246 |
| M26-116 | L2 | 1.6 | 14 | 0.263 | 22.4 | -1.3356 |
| M26-117 | L2 | 1.6 | 16.05 | 0.107 | 25.68 | -2.2349 |
| M26-118 | L2 | 1.6 | 18 | 0.044 | 28.8 | -3.1236 |
| M26-126 | L2 | 1.6 | 12 | 0.67 | 19.2 | -0.4005 |
| M26-127 | L2 | 1.6 | 14 | 0.269 | 22.4 | -1.313 |
| M26-128 | L2 | 1.6 | 16.05 | 0.108 | 25.68 | -2.2256 |
| M26-129 | L2 | 1.6 | 18 | 0.048 | 28.8 | -3.0366 |
| M26-141 | L3 | 0.8 | 20 | 0.793 | 16 | -0.2319 |
| M26-142 | L3 | 0.8 | 22 | 0.298 | 17.6 | -1.2107 |
| M26-143 | L3 | 0.8 | 24 | 0.108 | 19.2 | -2.2256 |
| M26-152 | L3 | 0.8 | 20 | 0.827 | 16 | -0.19 |
| M26-153 | L3 | 0.8 | 22 | 0.306 | 17.6 | -1.1842 |
| M26-154 | L3 | 0.8 | 24 | 0.112 | 19.2 | -2.1893 |
| M26-160 | L3 | 1.2 | 14 | 0.528 | 16.8 | -0.6387 |
| M26-161 | L3 | 1.2 | 16.05 | 0.116 | 19.26 | -2.1542 |
| M26-162 | L3 | 1.2 | 18 | 0.024 | 21.6 | -3.7297 |

… (5 more rows in the original file)

**Sheet: Selection and cost**

| Dose rule, criteria and cost |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Milk per year, L | 38000000 |   |   |   |   |   |
| Allowance on minimum dose | 0.1 |   |   |   |   |   |
| Rounding step, mL/L | 0.05 |   |   |   |   |   |
| Klaralac discount | 0.03 |   |   |   |   |   |
| Discount threshold, kg/year | 70000 |   |   |   |   |   |
| Quantity | L1, 20 h | L2, 20 h | L3, 20 h | L1, 16 h | L2, 16 h | L3, 16 h |
| Hold, h | 20 | 20 | 20 | 16 | 16 | 16 |
| Minimum effective dose, mL/L | 1.7007 | 1.297 | 0.9697 | 2.1259 | 1.6213 | 1.2121 |
| Use dose, mL/L | 1.9 | 1.45 | 1.1 | 2.35 | 1.8 | 1.35 |
| Expected lactose at end of hold, g/L | 0.0483 | 0.0427 | 0.0195 | 0.052 | 0.0452 | 0.025 |
| Arylsulfatase, mU/mL product (L3: detection limit) | 9.1467 | 1.34 | 0.3 | 9.1467 | 1.34 | 0.3 |
| Arylsulfatase, mU/L milk (limit 5) | 17.3787 | 1.943 | 0.33 | 21.4947 | 2.412 | 0.405 |
| Protease, mU/mL product | 3.12 | 2.6433 | 6.3333 | 3.12 | 2.6433 | 6.3333 |
| Protease, mU/L milk (limit 10) | 5.928 | 3.8328 | 6.9667 | 7.332 | 4.758 | 8.55 |
| Activity after 12 weeks at 4 °C, % (limit 90) | 95.4538 | 97.4246 | 98.9976 | 95.4538 | 97.4246 | 98.9976 |
| Meets C1–C4? | No | Yes | Yes | No | Yes | Yes |
| Density, g/mL | 1.18 | 1.18 | 1.17 | 1.18 | 1.18 | 1.17 |
| Price, USD/kg | 14.2 | 19.8 | 37.5 | 14.2 | 19.8 | 37.5 |
| kg per 1,000 L milk | 2.242 | 1.711 | 1.287 | 2.773 | 2.124 | 1.5795 |
| USD per 1,000 L milk, list price | 31.8364 | 33.8778 | 48.2625 | 39.3766 | 42.0552 | 59.2313 |
| kg per year | 85196 | 65018 | 48906 | 105374 | 80712 | 60021 |
| USD per year, list price | 1,209,783.20 | 1,287,356.40 | 1833975 | 1,496,310.80 | 1,598,097.60 | 2,250,787.50 |
| USD per 1,000 L milk with discount where it applies | 31.8364 | 33.8778 | 48.2625 | 39.3766 | 40.7935 | 59.2313 |
| USD per year with discount where it applies | 1,209,783.20 | 1,287,356.40 | 1833975 | 1,496,310.80 | 1,550,154.67 | 2,250,787.50 |
| Change for 16 h vs 20 h, Klaralac: USD per 1,000 L | 6.9157 |   |   |   |   |   |
| Change for 16 h vs 20 h, Klaralac: USD per year | 262798 |   |   |   |   |   |

**Sheet: Kinetics**

| Competitive-inhibition fit, 6.0 °C |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Constant | L1 | L1 low 95% | L1 high 95% | L2 | L2 low 95% | L2 high 95% | L3 | L3 low 95% | L3 high 95% |   |
| Vmax, µmol/min/mg | 14.6111 | 14.3823 | 14.84 | 12.1075 | 11.9218 | 12.2933 | 9.0331 | 8.9354 | 9.1307 |   |
| Km, mM | 21.9738 | 20.8339 | 23.1136 | 17.8489 | 16.8414 | 18.8564 | 9.0528 | 8.5821 | 9.5236 |   |
| Ki galactose, mM | 23.3524 | 22.0072 | 24.6976 | 41.3929 | 38.0177 | 44.7681 | 98.4798 | 85.8121 | 111.147 |   |
| Residual sum of squares | 1.4324 |   |   | 1.5201 |   |   | 1.0993 |   |   |   |
| prep | well | lactose, mM | galactose, mM | glucose, µM | enzyme, µg/mL | time, min | rate, µmol/min/mg | fitted | residual | used in fit |
| L1 | A2 | 2.5 | 0 | 44.8 | 2 | 15 | 1.4933 | 1.4925 | 0.0008 | yes |
| L1 | A3 | 5 | 0 | 78.3 | 2 | 15 | 2.61 | 2.7084 | -0.0984 | yes |
| L1 | A4 | 10 | 0 | 132.9 | 2 | 15 | 4.43 | 4.5697 | -0.1397 | yes |
| L1 | A5 | 20 | 0 | 212.2 | 2 | 15 | 7.0733 | 6.962 | 0.1113 | yes |
| L1 | A6 | 40 | 0 | 286.8 | 2 | 15 | 9.56 | 9.4305 | 0.1295 | yes |
| L1 | A7 | 80 | 0 | 349.8 | 2 | 15 | 11.66 | 11.4626 | 0.1974 | yes |
| L1 | A8 | 160 | 0 | 373.8 | 2 | 15 | 12.46 | 12.8468 | -0.3868 | yes |
| L1 | B2 | 2.5 | 0 | 43 | 2 | 15 | 1.4333 | 1.4925 | -0.0592 | yes |
| L1 | B3 | 5 | 0 | 78.3 | 2 | 15 | 2.61 | 2.7084 | -0.0984 | yes |
| L1 | B4 | 10 | 0 | 142.8 | 2 | 15 | 4.76 | 4.5697 | 0.1903 | yes |
| L1 | B5 | 20 | 0 | 209.8 | 2 | 15 | 6.9933 | 6.962 | 0.0313 | yes |
| L1 | B6 | 40 | 0 | 282.7 | 2 | 15 | 9.4233 | 9.4305 | -0.0072 | yes |
| L1 | B7 | 80 | 0 | 331 | 2 | 15 | 11.0333 | 11.4626 | -0.4293 | yes |
| L1 | B8 | 160 | 0 | 388.7 | 2 | 15 | 12.9567 | 12.8468 | 0.1099 | yes |
| L1 | C2 | 2.5 | 25 | 23.6 | 2 | 15 | 0.7867 | 0.761 | 0.0256 | yes |
| L1 | C3 | 5 | 25 | 43 | 2 | 15 | 1.4333 | 1.4467 | -0.0134 | yes |
| L1 | C4 | 10 | 25 | 78.6 | 2 | 15 | 2.62 | 2.6327 | -0.0127 | yes |
| L1 | C5 | 20 | 25 | 138.7 | 2 | 15 | 4.6233 | 4.4616 | 0.1618 | yes |
| L1 | C6 | 40 | 25 | 209.2 | 2 | 15 | 6.9733 | 6.8358 | 0.1375 | yes |
| L1 | C7 | 80 | 25 | 282.7 | 2 | 15 | 9.4233 | 9.314 | 0.1093 | yes |
| L1 | C8 | 160 | 25 | 340.5 | 2 | 15 | 11.35 | 11.3762 | -0.0262 | yes |
| L1 | D2 | 2.5 | 25 | 22.9 | 2 | 15 | 0.7633 | 0.761 | 0.0023 | yes |
| L1 | D3 | 5 | 25 | 43 | 2 | 15 | 1.4333 | 1.4467 | -0.0134 | yes |
| L1 | D4 | 10 | 25 | 79.4 | 2 | 15 | 2.6467 | 2.6327 | 0.0139 | yes |
| L1 | D5 | 20 | 25 | 134.3 | 2 | 15 | 4.4767 | 4.4616 | 0.0151 | yes |
| L1 | D6 | 40 | 25 | 200.6 | 2 | 15 | 6.6867 | 6.8358 | -0.1491 | yes |
| L1 | D7 | 80 | 25 | 275.7 | 2 | 15 | 9.19 | 9.314 | -0.124 | yes |
| L1 | D8 | 160 | 25 | 354.9 | 2 | 15 | 11.83 | 11.3762 | 0.4538 | yes |
| L1 | E2 | 2.5 | 50 | 15.1 | 2 | 15 | 0.5033 | 0.5107 | -0.0074 | yes |
| L1 | E3 | 5 | 50 | 29.8 | 2 | 15 | 0.9933 | 0.9869 | 0.0064 | yes |
| L1 | E4 | 10 | 50 | 56.3 | 2 | 15 | 1.8767 | 1.849 | 0.0277 | yes |
| L1 | E5 | 20 | 50 | 93 | 2 | 15 | 3.1 | 3.2826 | -0.1826 | yes |
| L1 | E6 | 40 | 50 | 159.9 | 2 | 15 | 5.33 | 5.3608 | -0.0308 | yes |
| L1 | E7 | 80 | 50 | 226.5 | 2 | 15 | 7.55 | 7.8437 | -0.2937 | yes |
| L1 | E8 | 160 | 50 | 304.8 | 2 | 15 | 10.16 | 10.2077 | -0.0477 | yes |
| L1 | F2 | 2.5 | 50 | 14.9 | 2 | 15 | 0.4967 | 0.5107 | -0.0141 | yes |
| L1 | F3 | 5 | 50 | 28 | 2 | 15 | 0.9333 | 0.9869 | -0.0536 | yes |
| L1 | F4 | 10 | 50 | 56 | 2 | 15 | 1.8667 | 1.849 | 0.0177 | yes |
| L1 | F5 | 20 | 50 | 103.9 | 2 | 15 | 3.4633 | 3.2826 | 0.1807 | yes |
| L1 | F6 | 40 | 50 | 163.2 | 2 | 15 | 5.44 | 5.3608 | 0.0792 | yes |
| L1 | F7 | 80 | 50 | 225.7 | 2 | 15 | 7.5233 | 7.8437 | -0.3204 | yes |
| L1 | F8 | 160 | 50 | 320.1 | 2 | 15 | 10.67 | 10.2077 | 0.4623 | yes |
| L1 | G2 | 2.5 | 100 | 9.8 | 2 | 15 | 0.3267 | 0.3081 | 0.0186 | yes |
| L1 | G3 | 5 | 100 | 17.4 | 2 | 15 | 0.58 | 0.6034 | -0.0234 | yes |
| L1 | G4 | 10 | 100 | 37.7 | 2 | 15 | 1.2567 | 1.159 | 0.0977 | yes |
| L1 | G5 | 20 | 100 | 67 | 2 | 15 | 2.2333 | 2.1476 | 0.0857 | yes |
| L1 | G6 | 40 | 100 | 109.8 | 2 | 15 | 3.66 | 3.7448 | -0.0848 | yes |
| L1 | G7 | 80 | 100 | 173.5 | 2 | 15 | 5.7833 | 5.9616 | -0.1783 | yes |
| L1 | G8 | 160 | 100 | 249.5 | 2 | 15 | 8.3167 | 8.4681 | -0.1514 | yes |
| L1 | H2 | 2.5 | 100 | 9.3 | 2 | 15 | 0.31 | 0.3081 | 0.0019 | yes |
| L1 | H3 | 5 | 100 | 17.5 | 2 | 15 | 0.5833 | 0.6034 | -0.0201 | yes |
| L1 | H4 | 10 | 100 | 36.2 | 2 | 15 | 1.2067 | 1.159 | 0.0477 | yes |
| L1 | H5 | 20 | 100 | 65.7 | 2 | 15 | 2.19 | 2.1476 | 0.0424 | yes |

… (115 more rows in the original file)

## TR-26-037\_Sauk\_lactase\_selection.docx

[Open the file](output/TR-26-037_Sauk_lactase_selection.docx) · Word document, 476 KB

| **Title**                 | Selection of a lactase for cold batch hydrolysis of lactose-free milk, Sauk plant |
|---------------------------|-----------------------------------------------------------------------------------|
| **Study plan / notebook** | SP-26-014 / NB-2217                                                               |
| **Prepared by**           | \[name\], Enzymology & Protein Chemistry                                          |
| **Issue date**            | \[date of approval\]                                                              |
| **Distribution**          | J. Payne, D. Barnes, S. Austin, O. Arnold, M. Weber                               |

Table 1. What to run and what it costs with Klaralac P 4400

#### 1. Summary and recommendation

**Buy Klaralac P 4400 (Ostmark Biocatalysts) and dose it at 1.45 mL per liter of milk, which is 1.45 L of enzyme per 1,000 L in the silo, for a 20-hour hold at 6 °C.** The enzyme costs **\$33.88 per 1,000 L of milk, about \$1.29 million a year** at 38 million L. We expect about 0.04 g/L lactose left at 20 hours, against our limit of 0.10 g/L.

|                                    | **20 h hold (recommended)**       | **16 h hold (Dennis’s question)**                        |
|------------------------------------|-----------------------------------|----------------------------------------------------------|
| Enzyme dose                        | 1.45 L per 1,000 L milk (1.71 kg) | 1.80 L per 1,000 L milk (2.12 kg)                        |
| Enzyme cost per 1,000 L            | \$33.88                           | \$40.79 with the 3% volume discount; \$42.06 without     |
| Enzyme cost per year, 38 million L | \$1.29 million                    | \$1.55 million with the discount; \$1.60 million without |
| Expected lactose at end of hold    | about 0.04 g/L                    | about 0.05 g/L                                           |

Table 2. Preparations tested

**Why this one.** We tested three products. Klaralac is the cheapest that passes all four of our criteria (lactose removed, two unwanted side enzymes, shelf life). Lactorin 5200 would cost about \$2 less per 1,000 L, but at the dose it needs it brings 3.5 times our limit of arylsulfatase, a side enzyme that can give milk a medicinal off-flavor. Bifidex LF also passes and is the backup, at \$48.26 per 1,000 L (\$1.83 million a year).

**Can we cut the hold to 16 hours? (Dennis)** Yes, with the same enzyme at a higher dose, 1.80 L per 1,000 L. That adds \$6.92 per 1,000 L, about \$263,000 a year. It takes yearly purchases to about 81,000 kg, above the 70,000 kg at which Ostmark offered 3% off; without that discount it adds \$8.18, about \$311,000 a year. Whether it pays depends on what the extra silo turns are worth. **Do not shorten the hold at the 1.45 dose:** at 16 hours the milk would still hold about 0.21 g/L lactose, twice the limit.

**Will there be GOS in the finished milk? (Sandra)** Yes, about 3.4 g/L at the recommended dose and hold, roughly 0.8 g in a 240 mL serving (3.7 g/L if the hold is 18 hours, 3.0 g/L if it is 24). Expect about 3.4 g/L at 16 hours with the higher dose too. GOS (galacto-oligosaccharides) are short sugar chains that lactase makes as it works. Bifidex would leave more, about 6 g/L.

**What this rests on.** Half-liter bottles of one lot of Sauk skim at 6 °C, and one lot of each enzyme. Not yet tested: 2% milk, colder milk, and a real silo. The line trial should check these before we commit to a year’s supply. A free pallet sample for the trial takes about two weeks; a commercial order takes five. Yearly costs assume 2% milk needs the same dose as skim.

#### 2. Background and purpose

Sauk will make lactose-free skim and 2% milk by treating pasteurized milk with lactase in the silo at 6 °C, ahead of UHT. The line is sized for 38 million L of milk a year. The current pilot enzyme was chosen on label activity, which suppliers measure at 37 °C on a synthetic substrate (oNPG). That test says little about how an enzyme performs at 6 °C on about 140 mM lactose while galactose, a product of the reaction and an inhibitor of it, builds up.

This study compared three commercial preparations under the conditions of use. It supports two decisions: which lactase to buy and at what dose for the Sauk line trial, and whether the silo hold can be cut from 20 h to 16 h. It also gives QA & Regulatory a GOS figure for the label review.

#### 3. Materials and methods

Methods follow study plan SP-26-014. Work was done between 27 April and 20 July 2026 (NB-2217, pp. 38–57).

| **Code** | **Product (supplier)**                 | **Source**                                                             | **Lot**      | **Protein, mg/mL** | **Density, g/mL** |
|----------|----------------------------------------|------------------------------------------------------------------------|--------------|--------------------|-------------------|
| L1       | Lactorin 5200 (Vestergaard Enzymes)    | *Kluyveromyces lactis*                                                 | VE-5200-0412 | 36.2 ± 0.7         | 1.18              |
| L2       | Klaralac P 4400 (Ostmark Biocatalysts) | *K. lactis*, chromatographically purified                              | OB26-1183    | 30.4 ± 0.5         | 1.18              |
| L3       | Bifidex LF (Kitano Bio-Foods)          | *Bifidobacterium bifidum* enzyme expressed in *Bacillus licheniformis* | KBF-60217    | 23.6 ± 0.5         | 1.17              |

Table 3. Kinetic constants at 6.0 °C, pH 6.70 (95% confidence intervals)

Protein is total protein by BCA against BSA after buffer exchange, mean ± SD, n = 5. Density by pycnometer at 20 °C.

- **Kinetics.** Initial rates in simulated milk ultrafiltrate (SMUF), pH 6.70, 6.0 °C. Seven lactose concentrations (2.5–160 mM) crossed with four galactose concentrations (0–100 mM), in duplicate. Glucose released in 15 min was read by HK/G6PDH. Rates are per mg total protein.

- **Milk.** Pasteurized Sauk skim (code date 21 Jun, pH 6.71), 500 mL bottles at 6 °C (logged 5.8–6.3 °C), 0.8, 1.2 and 1.6 mL/L, duplicate bottles, plus two no-enzyme controls. Sugars by HPAEC-PAD, LOQ 0.02 g/L, lactose as anhydrous. GOS is the sum of tri- and tetrasaccharides, quantified against 4′-galactosyllactose.

- **Side activities.** Arylsulfatase (*p*-nitrophenyl sulfate) and protease (FITC-casein) at 37 °C, pH 6.7, three independent runs.

- **Storage.** Unopened containers at 4 °C and 10 °C for 12 weeks; oNPG activity at 37 °C.

**Data treatment.** Kinetics: all rates for a preparation were fitted together by unweighted nonlinear least squares to the Michaelis-Menten equation with competitive inhibition by galactose,

*v* = *V*_(max)\[S\] / (*K*_(m)(1 + \[Gal\]/*K*_(i)) + \[S\])

with noncompetitive and mixed inhibition as alternatives. Dose: ln(lactose) was regressed on dose × actual sampling time, all doses pooled, over points from 1.0 down to 0.02 g/L, and solved for 0.10 g/L. The minimum effective dose is that value divided by the hold. The use dose is the minimum plus 10%, rounded up to the next 0.05 mL/L. Prediction: the fitted rate equation was integrated from the mean starting lactose (47.7 g/L, 139 mM), with one galactose freed per lactose consumed. Costs use RFQ 26-0718 prices and the measured densities.

#### 4. Results

##### 4.1 Kinetics at 6 °C

Competitive inhibition describes all three enzymes (Figure 1, Table 3). Residuals are about 3% of the rate, the same as the scatter between duplicates, and there is no significant lack of fit (*p* ≥ 0.6). The noncompetitive model fits much worse, and the mixed model collapses to the competitive one (Appendix, Table A3).

(picture: Three panels of initial rate against lactose at four galactose concentrations with fitted curves. Galactose slows L1 most and L3 least.)

Figure 1. Initial rates at 6.0 °C in SMUF. Points are single wells; lines are the competitive-inhibition fit. The L2 well marked × was not used (section 7).

| **Constant**                             | **L1 Lactorin 5200** | **L2 Klaralac P 4400** | **L3 Bifidex LF** |
|------------------------------------------|----------------------|------------------------|-------------------|
| *V*_(max), µmol min⁻¹ mg⁻¹               | 14.6 (14.4–14.8)     | 12.1 (11.9–12.3)       | 9.0 (8.9–9.1)     |
| *K*_(m) lactose, mM                      | 22.0 (20.8–23.1)     | 17.8 (16.8–18.9)       | 9.1 (8.6–9.5)     |
| *K*_(i) galactose, mM                    | 23.4 (22.0–24.7)     | 41.4 (38.0–44.8)       | 98 (86–111)       |
| *K*_(i)/*K*_(m)                          | 1.1                  | 2.3                    | 10.9              |
| Apparent *K*_(m) at 125 mM galactose, mM | 140                  | 72                     | 21                |
| Rates fitted                             | 56                   | 55                     | 56                |

Table 4. Dose regression and resulting doses

125 mM is about the free galactose at the end of the hold (21–23 g/L). Constants are per mg of total protein in the product, so they describe the preparation and are not turnover numbers.

L1 has the highest *V*_(max) but is also the most strongly inhibited by galactose. L3 has the lowest *V*_(max), the lowest *K*_(m) and the weakest inhibition. L2 lies between. Glucose release was linear with time to 30 min for all three at both 2.5 and 160 mM lactose, so the 15 min readings are initial rates.

##### 4.2 Hydrolysis in milk at 6 °C and the dose

For each preparation the three doses fall on one curve when lactose is plotted against dose × time (Figure 2). Regressed separately, the doses give the same dose × time to 0.10 g/L within 1%. All three enzymes therefore keep their activity through a 24 h hold, and the curve can be used to find the dose for any hold it covers. The no-enzyme controls did not change.

(picture)

Figure 2. Residual lactose in skim milk at 6 °C. Solid line: regression used for the dose. Dashed line: prediction from the fitted kinetics. The number on each panel is the dose × time that reaches 0.10 g/L. Points below the LOQ (0.02 g/L) are not shown.

|                                            | **L1 Lactorin 5200** | **L2 Klaralac P 4400** | **L3 Bifidex LF** |
|--------------------------------------------|----------------------|------------------------|-------------------|
| Points used (1.0–0.02 g/L)                 | 20                   | 22                     | 14                |
| Slope, per mL L⁻¹ h                        | −0.1826              | −0.2778                | −0.6284           |
| Intercept, ln(g/L)                         | 3.907                | 4.903                  | 9.884             |
| *r*²                                       | 0.9990               | 0.9994                 | 0.9985            |
| Dose × time to 0.10 g/L, mL L⁻¹ h (95% CI) | 34.0 (33.9–34.1)     | 25.9 (25.9–26.0)       | 19.4 (19.3–19.4)  |
| Minimum effective dose, 20 h, mL/L         | 1.70                 | 1.30                   | 0.97              |
| **Use dose, 20 h, mL/L**                   | **1.90**             | **1.45**               | **1.10**          |
| Lactose expected at use dose, 20 h, g/L    | 0.05                 | 0.04                   | ≤ 0.02            |
| Minimum effective dose, 16 h, mL/L         | 2.13                 | 1.62                   | 1.21              |
| **Use dose, 16 h, mL/L**                   | **2.35**             | **1.80**               | **1.35**          |

Table 5. Sugars expected at the 20 h use dose, interpolated from the bottle data

The confidence interval covers regression scatter only. It does not cover differences between milk lots, enzyme lots or temperatures.

Bottle results bracket the L2 recommendation directly. At nearly the same dose × time as the recommendation (29.0), the 1.2 mL/L bottles at 24 h and the 1.6 mL/L bottles at 18 h held 0.042–0.048 g/L lactose. For the 16 h case, the 1.6 mL/L bottles at 16 h held 0.107 and 0.108 g/L, just over the limit, so a 16 h hold needs more than 1.6 mL/L.

##### 4.3 GOS and other sugars

All three enzymes make GOS early in the hold and then slowly break it down again (Figure 3). L2 peaked at about 4.6 g/L and L3 at about 6.9 g/L. At the recommended L2 dose and a 20 h hold the milk holds about 3.4 g/L.

(picture)

Figure 3. GOS in skim milk at 6 °C, all doses. Arrows mark each preparation’s use dose at 20 h.

| **g/L (g per 240 mL)**          | **L1 at 1.90 mL/L** | **L2 at 1.45 mL/L** | **L3 at 1.10 mL/L** |
|---------------------------------|---------------------|---------------------|---------------------|
| GOS (tri- and tetrasaccharides) | 2.9 (0.7)           | 3.4 (0.8)           | 6.1 (1.5)           |
| Glucose                         | 23.9 (5.7)          | 23.9 (5.7)          | 22.9 (5.5)          |
| Galactose                       | 22.9 (5.5)          | 22.4 (5.4)          | 20.9 (5.0)          |
| Lactose                         | 0.05 (≤ 0.01)       | 0.04 (≤ 0.01)       | ≤ 0.02 (\< 0.01)    |

Table 6. Side activities of the preparations and per liter of milk at the 20 h use dose

For the label review: the GOS level depends on the hold. At 1.45 mL/L of L2 it would be about 3.7 g/L after 18 h and 3.0 g/L after 24 h. A 16 h hold at 1.80 mL/L gives about 3.4 g/L. The figure leaves out disaccharides other than lactose (allolactose, galactobiose), which were not resolved. Glucose and galactose units add up to within about 1% of the starting lactose late in the hold without them, so they are unlikely to be large.

##### 4.4 Side activities

|                                    | **L1 at 1.90 mL/L** | **L2 at 1.45 mL/L** | **L3 at 1.10 mL/L** |
|------------------------------------|---------------------|---------------------|---------------------|
| Arylsulfatase, mU/mL product       | 9.15 ± 0.51         | 1.34 ± 0.02         | \< 0.3 (all runs)   |
| Arylsulfatase, mU/L milk (limit 5) | **17.4**            | 1.9                 | \< 0.33             |
| Protease, mU/mL product            | 3.12 ± 0.14         | 2.64 ± 0.22         | 6.33 ± 0.21         |
| Protease, mU/L milk (limit 10)     | 5.9                 | 3.8                 | 7.0                 |

Table 7. Lactase activity remaining in unopened containers, % of week 0

Mean ± SD of three runs at 37 °C, pH 6.7. 1 mU = 1 nmol product per min.

L1 would meet the arylsulfatase limit only below 0.55 mL/L, about a third of its minimum effective dose, so no workable L1 dose passes. L3 carries the most protease per mL but its low dose keeps it within the limit.

##### 4.5 Storage

|             | **Week 0, U/mL** | **Week 4** | **Week 8** | **Week 12** | **Criterion (≥ 90%)** |
|-------------|------------------|------------|------------|-------------|-----------------------|
| L1 at 4 °C  | 6,148            | 97.4       | 97.2       | 95.5        | Pass                  |
| L2 at 4 °C  | 4,990            | 98.8       | 99.4       | 97.4        | Pass                  |
| L3 at 4 °C  | 2,893            | 99.7       | 99.8       | 99.0        | Pass                  |
| L1 at 10 °C | 6,148            | 95.3       | 91.5       | 86.8        | information only      |
| L2 at 10 °C | 4,990            | 97.9       | 94.1       | 92.1        | information only      |
| L3 at 10 °C | 2,893            | 98.8       | 98.8       | 98.4        | information only      |

Table 8. Minimum effective dose at 20 h: predicted from kinetics and measured in milk

Means of duplicate assays. Loggers: 3.6–4.5 °C and 9.4–10.8 °C.

All three pass at 4 °C. At 10 °C, L1 lost 13% and showed a slight haze at week 12; L2 lost 8% and L3 under 2%, and both stayed clear.

#### 5. Discussion

**Galactose decides the ranking.** At the start of the hold, with plenty of lactose and no galactose, L1 is the fastest product per mL. By the end, free galactose is about 125 mM and lactose is far below *K*_(m). The rate then depends on *V*_(max) divided by the apparent *K*_(m), and the order reverses: L3 clears the last lactose at 0.63 per mL L⁻¹ h, L2 at 0.28 and L1 at 0.18 (regression slopes). For L1 and L2 more than half of the hold goes on the last 5 g/L of lactose, so finishing speed weighs heavily on the dose.

**Label activity misleads.** L1 has more label units than L2 (5,200 against 4,400 NLU/g) and costs less per kg, yet at the use dose it needs about 11.7 thousand NLU per liter of milk against 7.5 thousand for L2. L3 is labeled in the supplier’s own unit and cannot be compared this way.

**The kinetics explain the milk data well, with one gap.** Table 8 compares the minimum dose predicted from the fitted constants with the dose measured in milk.

|                    | **Predicted, mL/L** | **Measured, mL/L** | **Predicted vs measured** |
|--------------------|---------------------|--------------------|---------------------------|
| L1 Lactorin 5200   | 1.50                | 1.70               | −12%                      |
| L2 Klaralac P 4400 | 1.27                | 1.30               | −2%                       |
| L3 Bifidex LF      | 1.02                | 0.97               | +5%                       |

Table 9. Candidates against the acceptance criteria at the 20 h use dose

L2 and L3 agree within about 5%, which is good for constants measured in a buffer and carried over to skim milk. L1 needs about 13% more enzyme in milk than predicted. Its shortfall is there from the early samples (19% more dose × time than predicted to reach 20 g/L, 13–15% from 5 g/L down), so it looks like lower activity in milk from the outset. Activity loss during the hold, or stronger galactose inhibition, would make the gap grow instead. We did not test the cause. The model ignores GOS, which holds back some galactose and consumes extra lactose; allowing for the lower free galactose would move the L3 prediction closer to the milk data but L1 and L2 further away, so GOS alone does not explain the gaps. None of this affects the recommendation, because the doses come from the milk data.

**How much margin the dose has.** The L2 use dose is 12% above the minimum. Twelve weeks at 4 °C uses about 3 points of that; twelve weeks at 10 °C uses about 8, leaving little for skid error. The same dose reaches 0.10 g/L at about 18 h, so a batch released earlier than that would be out of limit.

#### 6. Selection against criteria, dose and cost

##### 6.1 Criteria

| **Criterion**                                     | **L1 Lactorin 5200**        | **L2 Klaralac P 4400**      | **L3 Bifidex LF**             |
|---------------------------------------------------|-----------------------------|-----------------------------|-------------------------------|
| C1 Lactose ≤ 0.10 g/L after 20 h, dose ≤ 2.5 mL/L | Pass: 0.05 g/L at 1.90 mL/L | Pass: 0.04 g/L at 1.45 mL/L | Pass: ≤ 0.02 g/L at 1.10 mL/L |
| C2 Arylsulfatase ≤ 5 mU/L milk                    | **FAIL: 17.4**              | Pass: 1.9                   | Pass: \< 0.33                 |
| C3 Protease ≤ 10 mU/L milk                        | Pass: 5.9                   | Pass: 3.8                   | Pass: 7.0                     |
| C4 Activity ≥ 90% after 12 weeks at 4 °C          | Pass: 95.5%                 | Pass: 97.4%                 | Pass: 99.0%                   |
| Enzyme cost per 1,000 L milk                      | \$31.84                     | \$33.88                     | \$48.26                       |
| **Outcome**                                       | **Rejected on C2**          | **Recommended**             | **Qualifies, backup**         |

Table 10. Enzyme use and cost, 20 h and 16 h holds, 38 million L of milk a year

##### 6.2 Dose and cost

| **Hold and product**      | **Use dose, mL/L** | **kg per 1,000 L** | **Price, USD/kg** | **USD per 1,000 L** | **kg per year** | **USD per year** |
|---------------------------|--------------------|--------------------|-------------------|---------------------|-----------------|------------------|
| 20 h, L2                  | 1.45               | 1.711              | 19.80             | 33.88               | 65,018          | 1,287,356        |
| 20 h, L3                  | 1.10               | 1.287              | 37.50             | 48.26               | 48,906          | 1,833,975        |
| 20 h, L1 (fails C2)       | 1.90               | 2.242              | 14.20             | 31.84               | 85,196          | 1,209,783        |
| 16 h, L2                  | 1.80               | 2.124              | 19.80             | 42.06               | 80,712          | 1,598,098        |
| 16 h, L2 with 3% discount | 1.80               | 2.124              | 19.206            | 40.79               | 80,712          | 1,550,155        |
| 16 h, L3                  | 1.35               | 1.580              | 37.50             | 59.23               | 60,021          | 2,250,788        |
| 16 h, L1 (fails C2)       | 2.35               | 2.773              | 14.20             | 39.38               | 105,374         | 1,496,311        |

Table 11. Deviations, and what was done about them

Cost = dose × density × price. Prices are delivered Sauk, firm through 31 December 2026. Enzyme only; no handling, dosing or inventory cost.

- **Discount at 20 h.** Expected purchases of 65,018 kg fall short of the 70,000 kg threshold, so the cost above is at full price. Buying extra to reach it would not pay: 70,000 kg at the discounted price is \$1.34 million, more than the \$1.29 million needed at full price. The discount starts to apply by itself if volume passes about 41 million L a year.

- **Backup.** L3 at 20 h costs \$14.38 more per 1,000 L than L2, about \$547,000 a year. It has an 8-week lead time, its halal certificate is pending, and it would leave nearly twice the GOS.

##### 6.3 Cutting the hold to 16 h

This question came in after the study plan was approved; the plan’s dose rule was applied unchanged with a 16 h hold. L2 can do it at 1.80 mL/L. Arylsulfatase would be 2.4 and protease 4.8 mU/L of milk, both within limits, and the dose is below the skid maximum of 2.5 mL/L. Both L2 and L3 still qualify and L2 is still the cheaper. L1 would need 2.35 mL/L and fails C2 by more (21.5 mU/L).

The added cost is \$6.92 per 1,000 L (\$262,798 a year) with the 3% discount, or \$8.18 (\$310,741 a year) without it. The discount was offered on the whole year’s volume for purchases above 70,000 kg, but it is not in the RFQ price and should be confirmed in writing. The yearly figures hold milk volume at 38 million L; if faster turns bring more milk through, use the cost per 1,000 L.

The dose of 1.80 mL/L is above the highest dose tested (1.6 mL/L). The dose × time it relies on (28.8) is inside the tested range, and the three tested doses behaved alike, so we are confident in the estimate, but it should be confirmed in the line trial before Sauk schedules around 16 h.

#### 7. Deviations and limitations

##### 7.1 Deviations and data exclusions

| **What happened**                                                                                                    | **What was done**                                                              | **Effect**                                                                                                  |
|----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| L2 kinetics plate, well F6 (40 mM lactose, 50 mM galactose, rep 2): bubble in the well at the 340 nm read (NB p. 45) | Excluded on the bench record. The duplicate was kept; 55 rates fitted.         | Including it would move *K*_(i) from 41 to 45 mM and widen its interval to 33–57 mM. No effect on the dose. |
| L2 at 1.2 mL/L, bottle 2: 12 h sample quenched late (NB p. 53)                                                       | Actual time, 12.6 h, used.                                                     | None on the dose: at 2.0 g/L it is outside the regression range.                                            |
| L1 at 1.2 mL/L, bottle 2, 8 h: short HPAEC injection (NB p. 55)                                                      | Re-injected from the same vial on 25 Jun; only the good result is in the file. | None on the dose: 8.9 g/L, outside the regression range.                                                    |
| L1 at 0.8 mL/L never fell to 1.0 g/L lactose within 24 h                                                             | L1 regression rests on the 1.2 and 1.6 mL/L bottles.                           | L1 use dose (1.90 mL/L) is above the tested doses, within the tested dose × time.                           |

Table 12. Actions

##### 7.2 What the data do not cover

- **Milk.** One lot of skim from one day. 2% milk was out of scope, yet the yearly cost applies the skim dose to all 38 million L. From the kinetics, 5% more lactose in the milk would need about 5% more enzyme, half of the 10% allowance.

- **Temperature.** Everything was done at 6 °C. Colder milk will hydrolyze more slowly, and we have no data to say by how much.

- **Scale.** Stirred 500 mL bottles, with time counted from dosing. Silo mixing and fill time are untested.

- **Enzyme lots.** One lot of each. Arylsulfatase in L2 depends on the supplier’s purification and could vary between lots.

- **Off-flavor and bitterness.** C2 and C3 are activity limits at 37 °C, not sensory results. Sensory work and survival of side activities through UHT were outside this study, as was silo microbiology.

- **GOS after UHT.** GOS was measured in heat-quenched laboratory samples, not in UHT product.

#### 8. Recommendations and next steps

Take Klaralac P 4400 into the Sauk line trial at 1.45 mL/L and a 20 h hold, with Bifidex LF named as backup.

| **Action**                                                                                                                                                         | **Owner**                  | **When**                      |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|-------------------------------|
| Run the line trial at 1.45 mL/L and 20 h. Add a 16 h batch at 1.80 mL/L if Sauk wants the shorter hold. Measure lactose and GOS before release and after UHT.      | Jason Payne, Dennis Barnes | Plan at the 18 August meeting |
| Request the free Klaralac pallet sample (about two weeks’ notice). The commercial lead time is 5 weeks.                                                            | Opal Arnold                | Once the trial date is set    |
| Ask Ostmark for a per-lot arylsulfatase limit of 3.4 mU/mL or less (2.7 if we go to 16 h); the lot tested was 1.34. Get the 3% discount terms in writing.          | Opal Arnold                | Before the supply contract    |
| Log silo temperature and time from dosing to release in the trial. Set a minimum hold before release.                                                              | Dennis Barnes              | Line trial                    |
| Keep the enzyme cage at 4 °C, or keep stock there short in summer.                                                                                                 | Dennis Barnes              | Before first delivery         |
| Decide whether the extra silo turns are worth about \$263,000 a year in enzyme (\$311,000 without the discount).                                                   | Dennis Barnes, Jason Payne | After the trial               |
| Use 3.4 g/L GOS as the working figure for the label review, and confirm it on line-trial product. Follow up the Bifidex halal certificate so the backup is usable. | Sandra Austin              | Label review                  |
| Repeat the bottle test on 2% milk, a second skim lot and colder milk, and check side activities on a second Klaralac lot.                                          | Nicole Morrison to assign  | Before full-scale supply      |
| Sensory panel on line-trial product, with attention to medicinal and bitter notes.                                                                                 | John Ivanova               | After the trial               |

#### Appendix. Data and records

Table A1. Residual lactose in skim milk at 6 °C, g/L, mean of two bottles (columns: preparation and dose in mL/L)

| **Time, h** | **L1 0.8** | **L1 1.2** | **L1 1.6** | **L2 0.8** | **L2 1.2** | **L2 1.6** | **L3 0.8** | **L3 1.2** | **L3 1.6** |
|-------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|
| 0           | 47.94      | 48.25      | 47.06      | 47.61      | 46.98      | 47.82      | 47.80      | 47.98      | 47.73      |
| 2           | 36.78      | 31.81      | 28.19      | 38.50      | 33.66      | 30.05      | 40.93      | 37.65      | 34.56      |
| 4           | 28.05      | 21.51      | 16.14      | 30.00      | 22.68      | 16.81      | 35.04      | 28.65      | 22.70      |
| 8           | 16.03      | 8.87       | 4.92       | 16.98      | 8.23       | 3.70       | 22.18      | 11.82      | 4.20       |
| 12          | 9.05       | 3.67       | 1.52       | 8.21       | 2.22\*     | 0.662      | 11.67      | 2.06       | 0.120      |
| 14          | 6.68       | 2.30       | 0.849      | 5.61       | 1.27       | 0.266      | 7.50       | 0.526      | \< 0.02    |
| 16          | 4.98       | 1.47       | 0.461      | 3.65       | 0.645      | 0.108      | 4.12       | 0.114      | \< 0.02    |
| 18          | 3.71       | 0.952      | 0.260      | 2.40       | 0.338      | 0.046      | 1.96       | 0.024      | \< 0.02    |
| 20          | 2.74       | 0.623      | 0.151      | 1.58       | 0.171      | \< 0.02    | 0.810      | \< 0.02    | \< 0.02    |
| 22          | 2.05       | 0.395      | 0.080      | 1.00       | 0.089      | \< 0.02    | 0.302      | \< 0.02    | \< 0.02    |
| 24          | 1.51       | 0.253      | 0.045      | 0.640      | 0.044      | \< 0.02    | 0.110      | \< 0.02    | \< 0.02    |

Nominal times; actual times (within 0.05 h) were used in the calculations. \* One bottle sampled at 12 h and one at 12.6 h.

Table A2. GOS in skim milk at 6 °C, g/L, mean of two bottles

| **Time, h** | **L1 0.8** | **L1 1.2** | **L1 1.6** | **L2 0.8** | **L2 1.2** | **L2 1.6** | **L3 0.8** | **L3 1.2** | **L3 1.6** |
|-------------|------------|------------|------------|------------|------------|------------|------------|------------|------------|
| 2           | 1.74       | 2.37       | 2.91       | 1.35       | 1.98       | 2.53       | 1.51       | 2.19       | 2.91       |
| 4           | 2.96       | 3.77       | 4.29       | 2.54       | 3.35       | 3.94       | 2.84       | 4.08       | 4.96       |
| 8           | 4.19       | 4.78       | 4.61       | 3.89       | 4.49       | 4.56       | 5.09       | 6.49       | 6.92       |
| 12          | 4.72       | 4.56       | 4.30       | 4.48       | 4.40\*     | 4.07       | 6.54       | 6.89       | 6.21       |
| 14          | 4.75       | 4.38       | 3.98       | 4.57       | 4.17       | 3.82       | 6.77       | 6.67       | 6.05       |
| 16          | 4.63       | 4.20       | 3.73       | 4.38       | 4.14       | 3.72       | 6.94       | 6.27       | 5.50       |
| 18          | 4.62       | 3.88       | 3.55       | 4.43       | 3.90       | 3.44       | 6.74       | 6.17       | 5.32       |
| 20          | 4.47       | 3.70       | 3.26       | 4.24       | 3.77       | 3.17       | 6.78       | 5.94       | 5.07       |
| 22          | 4.45       | 3.76       | 3.03       | 4.13       | 3.65       | 3.01       | 6.55       | 5.62       | 4.93       |
| 24          | 4.24       | 3.52       | 2.84       | 4.07       | 3.45       | 2.95       | 6.45       | 5.35       | 4.66       |

GOS was below 0.02 g/L in all bottles at 0 h. \* As Table A1.

Table A3. Inhibition models compared, and effect of weighting

|                                                               | **L1**           | **L2**           | **L3**          |
|---------------------------------------------------------------|------------------|------------------|-----------------|
| Competitive (used): residual SS; AICc                         | 1.43; −197       | 1.52; −189       | 1.10; −211      |
| Noncompetitive: residual SS; AICc                             | 23.61; −40       | 13.09; −70       | 5.21; −124      |
| Mixed: residual SS; AICc                                      | 1.43; −194       | 1.52; −186       | 1.10; −209      |
| Competitive, weighted by 1/rate²: *V*_(max); *K*_(m); *K*_(i) | 14.6; 22.4; 24.0 | 12.1; 17.9; 41.5 | 9.1; 9.3; 100.0 |

SS in (µmol min⁻¹ mg⁻¹)². Lower AICc is better. The mixed model’s second inhibition constant runs to infinity, which makes it the competitive model. Weighting changes the predicted doses by less than 0.01 mL/L.

Table A4. Records

| **Record**                                     | **Used for**                                                    | **Notebook NB-2217** |
|------------------------------------------------|-----------------------------------------------------------------|----------------------|
| SP-26-014_study_plan.docx                      | Methods, dose rule, criteria                                    | —                    |
| SP-26-014_kinetics_6C.xlsx                     | Section 4.1                                                     | pp. 41–47            |
| SP-26-014_milk_timecourse_HPAEC.csv            | Sections 4.2, 4.3                                               | pp. 51–56            |
| SP-26-014_side_activity_storage.xlsx           | Sections 4.4, 4.5                                               | pp. 38–40, 48–50, 57 |
| NB-2217_bench_notes_pp38-57.pdf                | Protein, density, deviations                                    | pp. 38–57            |
| RFQ_26-0718_lactase_pricing.pdf (22 July 2026) | Costs                                                           | —                    |
| TR-26-037_calculations.xlsx                    | Kinetic fits, dose regression, criteria and cost, with formulas | —                    |

#### Review

| **Role**         | **Name**        | **Signature** | **Date** |
|------------------|-----------------|---------------|----------|
| Author           |                 |               |          |
| Technical review | Nicole Morrison |               |          |
| Approval         | Miguel Weber    |               |          |
