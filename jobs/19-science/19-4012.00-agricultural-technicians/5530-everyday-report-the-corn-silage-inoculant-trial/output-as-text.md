# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS25-03\_workbook.xlsx

[Open the file](output/CS25-03_workbook.xlsx) · Excel workbook, 165 KB

**Sheet: Read me**

| CS25-03 Corn silage inoculant study: workbook behind report FR-26-01 |   |
|---|---|
| Report | FR-26-01, January 20, 2026. Plan: protocol CS25-03 v1.1. |
| To trace a number | Report tables &gt; Statistics &gt; Pail data &gt; Lab raw or Logger raw. The cells are live formulas, so clicking one shows where it came from. |
| Sheets |   |
| Report tables | Tables 1 to 3 and the Figure 1 numbers as printed in the report |
| Pail data | One row per pail, all 40: weights, lab results, DM recovery, log counts, aerobic stability |
| Fresh forage | One row per pile, with mean and standard deviation |
| Statistics | Means, analysis of variance, SEM, LSD and letters for each item at each opening |
| Pair tests | Every pair of treatments against its LSD |
| Above room | Aerobic test, each box minus room temperature by hour; stability result; treatment averages for Figure 2 |
| Lab raw, Logger raw | The two source files, unchanged |
| Treatments |   |
| CON | Water only |
| LP | FC Ferment, L. plantarum, 1 x 10^5 cfu/g fresh forage |
| LB | FC Stable, L. buchneri, 4 x 10^5 cfu/g |
| LPLB | FC Duo, both strains at the rates above |
| How the data were handled |   |
| Pail 23 (LP, 90 d) | Failed seal: cracked lid, dry airlock. Dropped from every 90-day mean and test, so LP has 4 pails at 90 days. Its row is kept on Pail data in gray. The 30-day pail from the same pile (pail 36) was sound and stays in. |
| Pail 17 ammonia | The lab reran NH3-N. The 1/6/2026 FINAL value (7.0) is used. The 12/22/2025 value (14.9) is superseded. |
| Below reporting limit | Entered at half the limit: 50 cfu/g for yeast and mold, 0.025% for acids. Not tested because more than half the pails were below: mold and butyric acid at both openings, propionic acid at both openings. Their means on the Statistics sheet are for reference only. |
| Pail 27 (LB, 90 d) | Never got more than 2.0 °C above room, so it is entered as 240 h. The LB average of 203 h is therefore a minimum. |
| Pail 11 logger gap | Hours 61 to 63 are missing. The box was at room temperature before and after and first crossed the line at hour 172. The treatment average for those hours uses the other four LPLB boxes. |
| "More than 2.0 °C" | Taken literally: a reading of exactly 2.00 does not count (pails 1 and 8 each have one). |
| LP vs LPLB, 90-d DM recovery | The gap is 0.72 points. The LSD for 4 vs 5 pails is 0.75, so they are not different. The 5 vs 5 LSD (0.71) does not apply here because LP has 4 pails. |
| DM not corrected | Oven DM is used as reported (protocol section 5). Some acid and alcohol is lost in the oven, so recovery may read slightly low, most likely for the two high-acetic treatments, LB and LPLB. |
| Fresh yeast | Fresh samples were taken after spraying. LP piles read a little lower in yeast at filling than the rest (about 5.9 against 6.2 log). That would favor LP in the heating test, so it does not explain the LP result. |
| Checks |   |
| Pails on file | 40 |
| Pails used, 30 days | 20 |
| Pails used, 90 days | 19 |
| Letters that fail the pair tests | 0 |

**Sheet: Report tables**

| Tables and Figure 1 numbers as printed in FR-26-01 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every cell is linked to the Statistics, Fresh forage or Pair tests sheet. |   |   |   |   |   |   |   |
| Table 1. Fresh forage at filling, 20 piles |   |   |   |   |   |   |   |
| Item | Mean | SD |   |   |   |   |   |
| DM, % | 34.2 | 0.5 |   |   |   |   |   |
| pH | 5.74 | 0.07 |   |   |   |   |   |
| Water-soluble carbohydrate (WSC), % of DM | 9.0 | 0.6 |   |   |   |   |   |
| Crude protein, % of DM | 8.0 | 0.2 |   |   |   |   |   |
| Neutral detergent fiber (NDF), % of DM | 40.5 | 0.9 |   |   |   |   |   |
| Starch, % of DM | 31.8 | 1.0 |   |   |   |   |   |
| Yeast, log₁₀ cfu/g | 6.12 | 0.17 |   |   |   |   |   |
| Mold, log₁₀ cfu/g | 5.31 | 0.21 |   |   |   |   |   |
| Table 2. Silage at 30 and 90 days, treatment means |   |   |   |   |   |   |   |
| Item | CON | LP | LB | LPLB | SEM | P |   |
| 30 days | n = 5 | n = 5 | n = 5 | n = 5 |   |   |   |
| DM, % | 33.3 | 33.2 | 33.6 | 33.4 | 0.2 | 0.470 |   |
| DM recovery, % | 96.4 b | 97.3 a | 96.2 b | 97.0 a | 0.2 | 0.001 |   |
| pH | 3.88 a | 3.75 c | 3.87 a | 3.79 b | 0.01 | &lt;0.001 |   |
| Lactic acid, % of DM | 4.47 b | 5.48 a | 4.38 b | 5.08 a | 0.15 | &lt;0.001 |   |
| Acetic acid, % of DM | 1.25 b | 1.02 c | 1.44 a | 1.24 b | 0.04 | &lt;0.001 |   |
| Lactic:acetic | 3.58 c | 5.39 a | 3.07 d | 4.12 b | 0.16 | &lt;0.001 |   |
| Ethanol, % of DM | 1.08 a | 0.80 b | 1.00 a | 0.91 ab | 0.06 | 0.033 |   |
| NH₃-N, % of total N | 5.7 | 5.1 | 5.8 | 5.5 | 0.2 | 0.100 |   |
| WSC, % of DM | 2.62 | 2.26 | 2.38 | 2.06 | 0.13 | 0.051 |   |
| Yeast, log₁₀ cfu/g | 5.23 a | 5.38 a | 4.48 b | 4.74 b | 0.16 | 0.003 |   |
| 90 days | n = 5 | n = 4 | n = 5 | n = 5 |   |   |   |
| DM, % | 32.8 | 32.9 | 33.2 | 33.0 | 0.2 | 0.669 |   |
| DM recovery, % | 94.6 b | 96.3 a | 94.5 b | 95.6 a | 0.3 | &lt;0.001 |   |
| pH | 3.79 b | 3.72 c | 3.89 a | 3.79 b | 0.01 | &lt;0.001 |   |
| Lactic acid, % of DM | 5.14 b | 6.08 a | 4.03 c | 4.75 b | 0.16 | &lt;0.001 |   |
| Acetic acid, % of DM | 1.61 c | 1.11 d | 2.97 a | 2.47 b | 0.08 | &lt;0.001 |   |
| Lactic:acetic | 3.22 b | 5.57 a | 1.36 c | 1.93 c | 0.26 | &lt;0.001 |   |
| Ethanol, % of DM | 1.35 a | 0.99 b | 1.30 a | 1.05 b | 0.08 | 0.006 |   |
| NH₃-N, % of total N | 7.5 a | 6.5 b | 7.7 a | 7.3 a | 0.2 | 0.002 |   |
| WSC, % of DM | 1.60 b | 1.93 a | 1.00 d | 1.24 c | 0.08 | &lt;0.001 |   |
| Yeast, log₁₀ cfu/g | 4.62 a | 5.08 a | 2.16 c | 2.77 b | 0.17 | &lt;0.001 |   |
| Aerobic stability, h | 53 c | 40 c | 203 a | 164 b | 7.6 | &lt;0.001 |   |
| Table 3. Go or no-go rule at 90 days (protocol section 9) |   |   |   |   |   |   |   |
| Product | Aerobic stability, h | CON, h | Versus CON | DM recovery, % | CON, % | Versus CON | Decision |
| FC Ferment (LP) | 40 | 52.6 | No real difference | 96.3288 | 94.5676 | Higher | No-go |
| FC Stable (LB) | 203.2 | 52.6 | Longer | 94.4906 | 94.5676 | No real difference | Go |
| FC Duo (LPLB) | 164.4 | 52.6 | Longer | 95.6103 | 94.5676 | Higher | Go |
| Figure 1. DM recovery, % |   |   |   |   |   |   |   |
| Opening | CON | LP | LB | LPLB | SEM (bars) |   |   |
| 30 days | 96.4141 | 97.2551 | 96.2113 | 97.0398 | 0.1676 |   |   |
| 90 days | 94.5676 | 96.3288 | 94.4906 | 95.6103 | 0.2617 |   |   |
| Figure 2 is drawn from the treatment averages on the Above room sheet, columns Y to AB. |   |   |   |   |   |   |   |

**Sheet: Pail data**

| One row per pail: weights, lab results and calculated values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from the pail log. Black = formula. Lab values are looked up on the Lab raw sheet, FINAL lines only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow = below the reporting limit, entered at half the limit. Gray row = pail 23, dropped from every 90-day mean and test (failed seal). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pail | Pile | Treatment | Product | Open day | Lid / airlock check | Used in stats? | Tare, kg | Full at sealing, kg | At opening, kg | Forage in, kg (net) | Silage out, kg (net) | Fresh DM of pile, % | Silage DM, % | DM in, kg | DM out, kg |
| 1 | P15 | LPLB | FC Duo | 90 | OK | Yes | 1.245 | 13.975 | 13.835 | 12.73 | 12.59 | 34.33 | 33.15 | 4.3702 | 4.1736 |
| 2 | P04 | LPLB | FC Duo | 90 | OK | Yes | 1.255 | 14.25 | 14.125 | 12.995 | 12.87 | 33.71 | 32.68 | 4.3806 | 4.2059 |
| 3 | P12 | LPLB | FC Duo | 90 | OK | Yes | 1.255 | 14.16 | 14.03 | 12.905 | 12.775 | 33.95 | 32.81 | 4.3812 | 4.1915 |
| 4 | P05 | CON | None (water) | 90 | OK | Yes | 1.27 | 14.35 | 14.185 | 13.08 | 12.915 | 34.38 | 33.06 | 4.4969 | 4.2697 |
| 5 | P11 | LPLB | FC Duo | 90 | OK | Yes | 1.25 | 14.15 | 14.02 | 12.9 | 12.77 | 34.4 | 33.33 | 4.4376 | 4.2562 |
| 6 | P13 | CON | None (water) | 90 | OK | Yes | 1.25 | 13.99 | 13.8 | 12.74 | 12.55 | 34.52 | 32.8 | 4.3978 | 4.1164 |
| 7 | P06 | LP | FC Ferment | 30 | OK | Yes | 1.275 | 14.385 | 14.295 | 13.11 | 13.02 | 34.56 | 33.81 | 4.5308 | 4.4021 |
| 8 | P18 | LB | FC Stable | 90 | OK | Yes | 1.27 | 13.96 | 13.79 | 12.69 | 12.52 | 33.96 | 32.45 | 4.3095 | 4.0627 |
| 9 | P09 | LP | FC Ferment | 90 | OK | Yes | 1.245 | 14.04 | 13.92 | 12.795 | 12.675 | 34.4 | 33.4 | 4.4015 | 4.2335 |
| 10 | P16 | LB | FC Stable | 90 | OK | Yes | 1.255 | 14.17 | 14.01 | 12.915 | 12.755 | 34.9 | 33.65 | 4.5073 | 4.2921 |
| 11 | P08 | LB | FC Stable | 90 | OK | Yes | 1.25 | 14.3 | 14.12 | 13.05 | 12.87 | 34.92 | 33.41 | 4.5571 | 4.2999 |
| 12 | P06 | LP | FC Ferment | 90 | OK | Yes | 1.24 | 13.935 | 13.83 | 12.695 | 12.59 | 34.56 | 33.63 | 4.3874 | 4.234 |
| 13 | P08 | LB | FC Stable | 30 | OK | Yes | 1.265 | 14.115 | 13.975 | 12.85 | 12.71 | 34.92 | 33.77 | 4.4872 | 4.2922 |
| 14 | P20 | LP | FC Ferment | 30 | OK | Yes | 1.295 | 14.395 | 14.305 | 13.1 | 13.01 | 32.91 | 32.17 | 4.3112 | 4.1853 |
| 15 | P11 | LPLB | FC Duo | 30 | OK | Yes | 1.27 | 14.24 | 14.15 | 12.97 | 12.88 | 34.4 | 33.62 | 4.4617 | 4.3303 |
| 16 | P09 | LP | FC Ferment | 30 | OK | Yes | 1.225 | 14.17 | 14.09 | 12.945 | 12.865 | 34.4 | 33.72 | 4.4531 | 4.3381 |
| 17 | P02 | CON | None (water) | 90 | OK | Yes | 1.28 | 14.385 | 14.225 | 13.105 | 12.945 | 34.49 | 33.13 | 4.5199 | 4.2887 |
| 18 | P01 | CON | None (water) | 90 | OK | Yes | 1.265 | 14.375 | 14.23 | 13.11 | 12.965 | 33.79 | 32.58 | 4.4299 | 4.224 |
| 19 | P03 | LB | FC Stable | 30 | OK | Yes | 1.27 | 14.26 | 14.135 | 12.99 | 12.865 | 34.6 | 33.63 | 4.4945 | 4.3265 |
| 20 | P02 | CON | None (water) | 30 | OK | Yes | 1.265 | 14.345 | 14.24 | 13.08 | 12.975 | 34.49 | 33.66 | 4.5113 | 4.3674 |
| 21 | P03 | LB | FC Stable | 90 | OK | Yes | 1.25 | 14.29 | 14.1 | 13.04 | 12.85 | 34.6 | 32.92 | 4.5118 | 4.2302 |
| 22 | P01 | CON | None (water) | 30 | OK | Yes | 1.26 | 14.35 | 14.23 | 13.09 | 12.97 | 33.79 | 32.86 | 4.4231 | 4.2619 |
| 23 | P14 | LP | FC Ferment | 90 | FAILED | No | 1.24 | 14.035 | 13.67 | 12.795 | 12.43 | 33.89 | 30.91 | 4.3362 | 3.8421 |
| 24 | P13 | CON | None (water) | 30 | OK | Yes | 1.27 | 14.305 | 14.185 | 13.035 | 12.915 | 34.52 | 33.52 | 4.4997 | 4.3291 |
| 25 | P07 | LP | FC Ferment | 90 | OK | Yes | 1.26 | 14.325 | 14.22 | 13.065 | 12.96 | 33.65 | 32.72 | 4.3964 | 4.2405 |
| 26 | P12 | LPLB | FC Duo | 30 | OK | Yes | 1.27 | 14.28 | 14.185 | 13.01 | 12.915 | 33.95 | 33.16 | 4.4169 | 4.2826 |
| 27 | P10 | LB | FC Stable | 90 | OK | Yes | 1.265 | 14.045 | 13.88 | 12.78 | 12.615 | 34.71 | 33.35 | 4.4359 | 4.2071 |
| 28 | P19 | LPLB | FC Duo | 30 | OK | Yes | 1.27 | 14.09 | 13.98 | 12.82 | 12.71 | 34.29 | 33.3 | 4.396 | 4.2324 |
| 29 | P20 | LP | FC Ferment | 90 | OK | Yes | 1.27 | 13.97 | 13.855 | 12.7 | 12.585 | 32.91 | 31.94 | 4.1796 | 4.0196 |
| 30 | P17 | CON | None (water) | 90 | OK | Yes | 1.26 | 14.27 | 14.09 | 13.01 | 12.83 | 33.93 | 32.36 | 4.4143 | 4.1518 |
| 31 | P15 | LPLB | FC Duo | 30 | OK | Yes | 1.255 | 14.25 | 14.18 | 12.995 | 12.925 | 34.33 | 33.73 | 4.4612 | 4.3596 |
| 32 | P05 | CON | None (water) | 30 | OK | Yes | 1.265 | 14.335 | 14.235 | 13.07 | 12.97 | 34.38 | 33.53 | 4.4935 | 4.3488 |
| 33 | P18 | LB | FC Stable | 30 | OK | Yes | 1.265 | 14.275 | 14.165 | 13.01 | 12.9 | 33.96 | 33 | 4.4182 | 4.257 |
| 34 | P04 | LPLB | FC Duo | 30 | OK | Yes | 1.265 | 14.01 | 13.925 | 12.745 | 12.66 | 33.71 | 32.98 | 4.2963 | 4.1753 |
| 35 | P17 | CON | None (water) | 30 | OK | Yes | 1.27 | 14.13 | 14.01 | 12.86 | 12.74 | 33.93 | 32.85 | 4.3634 | 4.1851 |
| 36 | P14 | LP | FC Ferment | 30 | OK | Yes | 1.27 | 14.435 | 14.34 | 13.165 | 13.07 | 33.89 | 33.14 | 4.4616 | 4.3314 |
| 37 | P16 | LB | FC Stable | 30 | OK | Yes | 1.275 | 14.095 | 13.98 | 12.82 | 12.705 | 34.9 | 33.97 | 4.4742 | 4.3159 |
| 38 | P19 | LPLB | FC Duo | 90 | OK | Yes | 1.24 | 14.36 | 14.205 | 13.12 | 12.965 | 34.29 | 32.95 | 4.4988 | 4.272 |
| 39 | P10 | LB | FC Stable | 30 | OK | Yes | 1.26 | 14.44 | 14.325 | 13.18 | 13.065 | 34.71 | 33.73 | 4.5748 | 4.4068 |
| 40 | P07 | LP | FC Ferment | 30 | OK | Yes | 1.28 | 14.425 | 14.35 | 13.145 | 13.07 | 33.65 | 33.01 | 4.4233 | 4.3144 |

… (more columns in the original file)

**Sheet: Fresh forage**

| Fresh forage at filling: one row per pile |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from the pile sheet. Black = formula or looked up on Lab raw. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pile | Treatment | Product | Fresh wt sprayed, kg | Spray applied, mL | Time sprayed | Fresh sample ID | DM, % | pH | WSC, % of DM | Crude protein, % of DM | NDF, % of DM | Starch, % of DM | Yeast, cfu/g | Mold, cfu/g | Yeast, log10 cfu/g |
| P01 | CON | None (water) | 30 | 120 | 10:20 | P01-F | 33.79 | 5.73 | 9.1 | 8.1 | 41.3 | 32.2 | 2200000 | 160000 | 6.3424 |
| P02 | CON | None (water) | 30 | 120 | 10:29 | P02-F | 34.49 | 5.74 | 7.9 | 8 | 40 | 32.4 | 1700000 | 490000 | 6.2304 |
| P03 | LB | FC Stable | 30 | 120 | 10:38 | P03-F | 34.6 | 5.68 | 8.5 | 8.1 | 39.1 | 31.1 | 1500000 | 170000 | 6.1761 |
| P04 | LPLB | FC Duo | 30 | 120 | 10:47 | P04-F | 33.71 | 5.72 | 9.3 | 8.2 | 38.9 | 30.5 | 1100000 | 130000 | 6.0414 |
| P05 | CON | None (water) | 30 | 120 | 10:56 | P05-F | 34.38 | 5.86 | 8.5 | 7.9 | 40.6 | 32.4 | 1900000 | 210000 | 6.2788 |
| P06 | LP | FC Ferment | 30 | 120 | 11:05 | P06-F | 34.56 | 5.74 | 9 | 8.1 | 41.6 | 31.8 | 610000 | 580000 | 5.7853 |
| P07 | LP | FC Ferment | 30 | 120 | 11:14 | P07-F | 33.65 | 5.73 | 8.1 | 7.9 | 40.3 | 31.6 | 760000 | 260000 | 5.8808 |
| P08 | LB | FC Stable | 30 | 120 | 11:23 | P08-F | 34.92 | 5.81 | 9 | 7.8 | 42.4 | 32.7 | 1600000 | 150000 | 6.2041 |
| P09 | LP | FC Ferment | 30 | 120 | 11:32 | P09-F | 34.4 | 5.72 | 8.8 | 8 | 40.8 | 33.1 | 620000 | 330000 | 5.7924 |
| P10 | LB | FC Stable | 30 | 120 | 11:41 | P10-F | 34.71 | 5.67 | 9.4 | 7.7 | 40.8 | 33.2 | 1500000 | 140000 | 6.1761 |
| P11 | LPLB | FC Duo | 30 | 120 | 11:50 | P11-F | 34.4 | 5.82 | 9.9 | 8 | 39.8 | 32.4 | 1400000 | 260000 | 6.1461 |
| P12 | LPLB | FC Duo | 30 | 120 | 11:59 | P12-F | 33.95 | 5.58 | 9.5 | 7.7 | 41.1 | 33.2 | 2100000 | 300000 | 6.3222 |
| P13 | CON | None (water) | 30 | 120 | 12:08 | P13-F | 34.52 | 5.72 | 9.9 | 8.4 | 40 | 30.1 | 880000 | 470000 | 5.9445 |
| P14 | LP | FC Ferment | 30 | 120 | 12:17 | P14-F | 33.89 | 5.75 | 8.9 | 7.8 | 39.8 | 31.8 | 1600000 | 190000 | 6.2041 |
| P15 | LPLB | FC Duo | 30 | 120 | 12:26 | P15-F | 34.33 | 5.86 | 8 | 8.4 | 40 | 32.6 | 1700000 | 130000 | 6.2304 |
| P16 | LB | FC Stable | 30 | 120 | 12:35 | P16-F | 34.9 | 5.77 | 9.5 | 7.6 | 41.2 | 31.6 | 1000000 | 160000 | 6 |
| P17 | CON | None (water) | 30 | 120 | 12:44 | P17-F | 33.93 | 5.76 | 9.3 | 8.1 | 41.7 | 31.4 | 2100000 | 130000 | 6.3222 |
| P18 | LB | FC Stable | 30 | 120 | 12:53 | P18-F | 33.96 | 5.63 | 8.7 | 8.1 | 39.4 | 30.3 | 1300000 | 130000 | 6.1139 |
| P19 | LPLB | FC Duo | 30 | 120 | 13:02 | P19-F | 34.29 | 5.79 | 10 | 8.3 | 40.3 | 30.6 | 1800000 | 150000 | 6.2553 |
| P20 | LP | FC Ferment | 30 | 120 | 13:11 | P20-F | 32.91 | 5.74 | 9 | 8.1 | 41.1 | 31.4 | 1100000 | 140000 | 6.0414 |
| Mean |   |   |   |   |   |   | 34.2145 | 5.741 | 9.015 | 8.015 | 40.51 | 31.82 | use log | use log | 6.1244 |
| Standard deviation |   |   |   |   |   |   | 0.4889 | 0.0694 | 0.6124 | 0.2231 | 0.913 | 0.9584 | use log | use log | 0.1708 |
| Lowest |   |   |   |   |   |   | 32.91 | 5.58 | 7.9 | 7.6 | 38.9 | 30.1 | 610000 | 130000 | 5.7853 |
| Highest |   |   |   |   |   |   | 34.92 | 5.86 | 10 | 8.4 | 42.4 | 33.2 | 2200000 | 580000 | 6.3424 |
| Piles |   |   |   |   |   |   | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 |

… (more columns in the original file)

**Sheet: Statistics**

| One-way analysis of variance for each item, each opening day on its own |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEM = square root of (error mean square / smallest n). LSD = t(0.975, error df) x square root of (error mean square x (1/n1 + 1/n2)). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Letters are typed in; the Pair tests sheet checks every one. Items with more than half the pails below the reporting limit are not tested (protocol section 7). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open day | Item | Below limit: pails | Tested? | n CON | n LP | n LB | n LPLB | Mean CON | Mean LP | Mean LB | Mean LPLB | SD CON | SD LP | SD LB | SD LPLB |
| 30 | DM, % | 0 | Yes | 5 | 5 | 5 | 5 | 33.284 | 33.17 | 33.62 | 33.358 | 0.3955 | 0.6593 | 0.368 | 0.3132 |
| 30 | DM recovery, % | 0 | Yes | 5 | 5 | 5 | 5 | 96.4141 | 97.2551 | 96.2113 | 97.0398 | 0.3833 | 0.2103 | 0.3203 | 0.5176 |
| 30 | pH | 0 | Yes | 5 | 5 | 5 | 5 | 3.884 | 3.752 | 3.868 | 3.792 | 0.0182 | 0.0319 | 0.0179 | 0.0205 |
| 30 | Lactic acid, % of DM | 0 | Yes | 5 | 5 | 5 | 5 | 4.466 | 5.482 | 4.376 | 5.078 | 0.3363 | 0.3537 | 0.2345 | 0.3681 |
| 30 | Acetic acid, % of DM | 0 | Yes | 5 | 5 | 5 | 5 | 1.25 | 1.018 | 1.436 | 1.236 | 0.057 | 0.0363 | 0.133 | 0.0907 |
| 30 | Lactic:acetic | 0 | Yes | 5 | 5 | 5 | 5 | 3.5779 | 5.3924 | 3.0697 | 4.1226 | 0.3055 | 0.4171 | 0.3382 | 0.3671 |
| 30 | Ethanol, % of DM | 0 | Yes | 5 | 5 | 5 | 5 | 1.08 | 0.8 | 1.002 | 0.91 | 0.1654 | 0.0846 | 0.153 | 0.1427 |
| 30 | NH3-N, % of total N | 0 | Yes | 5 | 5 | 5 | 5 | 5.7 | 5.06 | 5.82 | 5.5 | 0.6205 | 0.4506 | 0.4382 | 0.3536 |
| 30 | WSC, % of DM | 0 | Yes | 5 | 5 | 5 | 5 | 2.62 | 2.26 | 2.38 | 2.06 | 0.1643 | 0.2074 | 0.4438 | 0.2702 |
| 30 | Yeast, log10 cfu/g | 0 | Yes | 5 | 5 | 5 | 5 | 5.2333 | 5.3787 | 4.4848 | 4.7354 | 0.3389 | 0.4864 | 0.2829 | 0.2345 |
| 30 | Propionic acid, % of DM | 20 | No | 5 | 5 | 5 | 5 | 0.025 | 0.025 | 0.025 | 0.025 |   |   |   |   |
| 30 | Butyric acid, % of DM | 20 | No | 5 | 5 | 5 | 5 | 0.025 | 0.025 | 0.025 | 0.025 |   |   |   |   |
| 30 | Mold, log10 cfu/g | 12 | No | 5 | 5 | 5 | 5 | 1.782 | 2.1384 | 1.775 | 1.8774 |   |   |   |   |
| 90 | DM, % | 0 | Yes | 5 | 4 | 5 | 5 | 32.786 | 32.9225 | 33.156 | 32.984 | 0.3231 | 0.7605 | 0.4744 | 0.2603 |
| 90 | DM recovery, % | 0 | Yes | 5 | 4 | 5 | 5 | 94.5676 | 96.3288 | 94.4906 | 95.6103 | 0.7178 | 0.1752 | 0.5618 | 0.4169 |
| 90 | pH | 0 | Yes | 5 | 4 | 5 | 5 | 3.792 | 3.715 | 3.892 | 3.788 | 0.0228 | 0.0173 | 0.037 | 0.0217 |
| 90 | Lactic acid, % of DM | 0 | Yes | 5 | 4 | 5 | 5 | 5.136 | 6.0775 | 4.03 | 4.752 | 0.1928 | 0.4644 | 0.2233 | 0.3733 |
| 90 | Acetic acid, % of DM | 0 | Yes | 5 | 4 | 5 | 5 | 1.612 | 1.1075 | 2.972 | 2.468 | 0.1494 | 0.1181 | 0.1386 | 0.2179 |
| 90 | Lactic:acetic | 0 | Yes | 5 | 4 | 5 | 5 | 3.2159 | 5.568 | 1.3564 | 1.9338 | 0.4054 | 1.0422 | 0.0538 | 0.176 |
| 90 | Ethanol, % of DM | 0 | Yes | 5 | 4 | 5 | 5 | 1.352 | 0.9925 | 1.298 | 1.052 | 0.1355 | 0.1737 | 0.1283 | 0.1743 |
| 90 | NH3-N, % of total N | 0 | Yes | 5 | 4 | 5 | 5 | 7.48 | 6.475 | 7.72 | 7.32 | 0.4764 | 0.4717 | 0.1483 | 0.3962 |
| 90 | WSC, % of DM | 0 | Yes | 5 | 4 | 5 | 5 | 1.6 | 1.925 | 1 | 1.24 | 0.1 | 0.1708 | 0.1225 | 0.1949 |
| 90 | Yeast, log10 cfu/g | 1 | Yes | 5 | 4 | 5 | 5 | 4.6206 | 5.0753 | 2.1556 | 2.7729 | 0.4625 | 0.1884 | 0.3339 | 0.2835 |
| 90 | Propionic acid, % of DM | 13 | No | 5 | 4 | 5 | 5 | 0.025 | 0.025 | 0.043 | 0.081 |   |   |   |   |
| 90 | Butyric acid, % of DM | 19 | No | 5 | 4 | 5 | 5 | 0.025 | 0.025 | 0.025 | 0.025 |   |   |   |   |
| 90 | Mold, log10 cfu/g | 12 | No | 5 | 4 | 5 | 5 | 2.0946 | 2.0984 | 1.7675 | 1.8102 |   |   |   |   |
| 90 | Aerobic stability, h | 0 | Yes | 5 | 4 | 5 | 5 | 52.6 | 40 | 203.2 | 164.4 | 7.6354 | 4.397 | 23.9937 | 14.5877 |

… (more columns in the original file)

**Sheet: Pair tests**

| Fisher's protected LSD: every pair of treatments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Uses the actual number of pails behind each mean. Pairs are separated only where the treatment P is below 0.05. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open day | Item | A | B | Mean A | Mean B | Difference, A - B | n A | n B | LSD | Treatment P | Verdict | Letter A | Letter B | Letters agree? |
| 30 | DM, % | CON | LP | 33.284 | 33.17 | 0.114 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM, % | CON | LB | 33.284 | 33.62 | -0.336 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM, % | CON | LPLB | 33.284 | 33.358 | -0.074 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM, % | LP | LB | 33.17 | 33.62 | -0.45 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM, % | LP | LPLB | 33.17 | 33.358 | -0.188 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM, % | LB | LPLB | 33.62 | 33.358 | 0.262 | 5 | 5 | 0.6087 | 0.4699 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | DM recovery, % | CON | LP | 96.4141 | 97.2551 | -0.841 | 5 | 5 | 0.5024 | 0.0011 | Different | b | a | Yes |
| 30 | DM recovery, % | CON | LB | 96.4141 | 96.2113 | 0.2027 | 5 | 5 | 0.5024 | 0.0011 | Not different | b | b | Yes |
| 30 | DM recovery, % | CON | LPLB | 96.4141 | 97.0398 | -0.6257 | 5 | 5 | 0.5024 | 0.0011 | Different | b | a | Yes |
| 30 | DM recovery, % | LP | LB | 97.2551 | 96.2113 | 1.0437 | 5 | 5 | 0.5024 | 0.0011 | Different | a | b | Yes |
| 30 | DM recovery, % | LP | LPLB | 97.2551 | 97.0398 | 0.2153 | 5 | 5 | 0.5024 | 0.0011 | Not different | a | a | Yes |
| 30 | DM recovery, % | LB | LPLB | 96.2113 | 97.0398 | -0.8284 | 5 | 5 | 0.5024 | 0.0011 | Different | b | a | Yes |
| 30 | pH | CON | LP | 3.884 | 3.752 | 0.132 | 5 | 5 | 0.0306 | 0 | Different | a | c | Yes |
| 30 | pH | CON | LB | 3.884 | 3.868 | 0.016 | 5 | 5 | 0.0306 | 0 | Not different | a | a | Yes |
| 30 | pH | CON | LPLB | 3.884 | 3.792 | 0.092 | 5 | 5 | 0.0306 | 0 | Different | a | b | Yes |
| 30 | pH | LP | LB | 3.752 | 3.868 | -0.116 | 5 | 5 | 0.0306 | 0 | Different | c | a | Yes |
| 30 | pH | LP | LPLB | 3.752 | 3.792 | -0.04 | 5 | 5 | 0.0306 | 0 | Different | c | b | Yes |
| 30 | pH | LB | LPLB | 3.868 | 3.792 | 0.076 | 5 | 5 | 0.0306 | 0 | Different | a | b | Yes |
| 30 | Lactic acid, % of DM | CON | LP | 4.466 | 5.482 | -1.016 | 5 | 5 | 0.4389 | 0.0002 | Different | b | a | Yes |
| 30 | Lactic acid, % of DM | CON | LB | 4.466 | 4.376 | 0.09 | 5 | 5 | 0.4389 | 0.0002 | Not different | b | b | Yes |
| 30 | Lactic acid, % of DM | CON | LPLB | 4.466 | 5.078 | -0.612 | 5 | 5 | 0.4389 | 0.0002 | Different | b | a | Yes |
| 30 | Lactic acid, % of DM | LP | LB | 5.482 | 4.376 | 1.106 | 5 | 5 | 0.4389 | 0.0002 | Different | a | b | Yes |
| 30 | Lactic acid, % of DM | LP | LPLB | 5.482 | 5.078 | 0.404 | 5 | 5 | 0.4389 | 0.0002 | Not different | a | a | Yes |
| 30 | Lactic acid, % of DM | LB | LPLB | 4.376 | 5.078 | -0.702 | 5 | 5 | 0.4389 | 0.0002 | Different | b | a | Yes |
| 30 | Acetic acid, % of DM | CON | LP | 1.25 | 1.018 | 0.232 | 5 | 5 | 0.117 | 0 | Different | b | c | Yes |
| 30 | Acetic acid, % of DM | CON | LB | 1.25 | 1.436 | -0.186 | 5 | 5 | 0.117 | 0 | Different | b | a | Yes |
| 30 | Acetic acid, % of DM | CON | LPLB | 1.25 | 1.236 | 0.014 | 5 | 5 | 0.117 | 0 | Not different | b | b | Yes |
| 30 | Acetic acid, % of DM | LP | LB | 1.018 | 1.436 | -0.418 | 5 | 5 | 0.117 | 0 | Different | c | a | Yes |
| 30 | Acetic acid, % of DM | LP | LPLB | 1.018 | 1.236 | -0.218 | 5 | 5 | 0.117 | 0 | Different | c | b | Yes |
| 30 | Acetic acid, % of DM | LB | LPLB | 1.436 | 1.236 | 0.2 | 5 | 5 | 0.117 | 0 | Different | a | b | Yes |
| 30 | Lactic:acetic | CON | LP | 3.5779 | 5.3924 | -1.8145 | 5 | 5 | 0.4817 | 0 | Different | c | a | Yes |
| 30 | Lactic:acetic | CON | LB | 3.5779 | 3.0697 | 0.5082 | 5 | 5 | 0.4817 | 0 | Different | c | d | Yes |
| 30 | Lactic:acetic | CON | LPLB | 3.5779 | 4.1226 | -0.5446 | 5 | 5 | 0.4817 | 0 | Different | c | b | Yes |
| 30 | Lactic:acetic | LP | LB | 5.3924 | 3.0697 | 2.3227 | 5 | 5 | 0.4817 | 0 | Different | a | d | Yes |
| 30 | Lactic:acetic | LP | LPLB | 5.3924 | 4.1226 | 1.2698 | 5 | 5 | 0.4817 | 0 | Different | a | b | Yes |
| 30 | Lactic:acetic | LB | LPLB | 3.0697 | 4.1226 | -1.0528 | 5 | 5 | 0.4817 | 0 | Different | d | b | Yes |
| 30 | Ethanol, % of DM | CON | LP | 1.08 | 0.8 | 0.28 | 5 | 5 | 0.1875 | 0.0333 | Different | a | b | Yes |
| 30 | Ethanol, % of DM | CON | LB | 1.08 | 1.002 | 0.078 | 5 | 5 | 0.1875 | 0.0333 | Not different | a | a | Yes |
| 30 | Ethanol, % of DM | CON | LPLB | 1.08 | 0.91 | 0.17 | 5 | 5 | 0.1875 | 0.0333 | Not different | a | ab | Yes |
| 30 | Ethanol, % of DM | LP | LB | 0.8 | 1.002 | -0.202 | 5 | 5 | 0.1875 | 0.0333 | Different | b | a | Yes |
| 30 | Ethanol, % of DM | LP | LPLB | 0.8 | 0.91 | -0.11 | 5 | 5 | 0.1875 | 0.0333 | Not different | b | ab | Yes |
| 30 | Ethanol, % of DM | LB | LPLB | 1.002 | 0.91 | 0.092 | 5 | 5 | 0.1875 | 0.0333 | Not different | a | ab | Yes |
| 30 | NH3-N, % of total N | CON | LP | 5.7 | 5.06 | 0.64 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | NH3-N, % of total N | CON | LB | 5.7 | 5.82 | -0.12 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | NH3-N, % of total N | CON | LPLB | 5.7 | 5.5 | 0.2 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | NH3-N, % of total N | LP | LB | 5.06 | 5.82 | -0.76 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | NH3-N, % of total N | LP | LPLB | 5.06 | 5.5 | -0.44 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | NH3-N, % of total N | LB | LPLB | 5.82 | 5.5 | 0.32 | 5 | 5 | 0.6377 | 0.0999 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | CON | LP | 2.62 | 2.26 | 0.36 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | CON | LB | 2.62 | 2.38 | 0.24 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | CON | LPLB | 2.62 | 2.06 | 0.56 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | LP | LB | 2.26 | 2.38 | -0.12 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | LP | LPLB | 2.26 | 2.06 | 0.2 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | WSC, % of DM | LB | LPLB | 2.38 | 2.06 | 0.32 | 5 | 5 | 0.3909 | 0.0507 | Not separated (P not &lt; 0.05) |   |   | Yes |
| 30 | Yeast, log10 cfu/g | CON | LP | 5.2333 | 5.3787 | -0.1454 | 5 | 5 | 0.4675 | 0.0028 | Not different | a | a | Yes |
| 30 | Yeast, log10 cfu/g | CON | LB | 5.2333 | 4.4848 | 0.7485 | 5 | 5 | 0.4675 | 0.0028 | Different | a | b | Yes |
| 30 | Yeast, log10 cfu/g | CON | LPLB | 5.2333 | 4.7354 | 0.4978 | 5 | 5 | 0.4675 | 0.0028 | Different | a | b | Yes |

… (69 more rows in the original file)

**Sheet: Above room**

| Aerobic test: box temperature minus the mean of the two room probes, °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orange = more than 2.0 °C above room. Stability = first hour above 2.0 that is followed by three more readings above 2.0; 240 if never. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pail |   |   | PL01 | PL02 | PL03 | PL04 | PL05 | PL06 | PL08 | PL09 | PL10 | PL11 | PL12 | PL17 | PL18 |
| Treatment |   |   | LPLB | LPLB | LPLB | CON | LPLB | CON | LB | LP | LB | LB | LP | CON | CON |
| Used? |   |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Aerobic stability, h |   |   | 185 | 157 | 147 | 63 | 172 | 44 | 210 | 35 | 187 | 201 | 38 | 47 | 52 |
| Elapsed h | Timestamp | Room mean, °C | PL01 | PL02 | PL03 | PL04 | PL05 | PL06 | PL08 | PL09 | PL10 | PL11 | PL12 | PL17 | PL18 |
| 0 | 2025-12-09 14:00 | 20.85 | -1.25 | -1.35 | -0.85 | -0.55 | -1.35 | -0.85 | -0.85 | -1.05 | -1.55 | -1.25 | -0.75 | -1.15 | -0.65 |
| 1 | 2025-12-09 15:00 | 20.9 | -1.1 | -1.2 | -0.8 | -0.6 | -1.2 | -0.7 | -0.8 | -1 | -1.4 | -1.1 | -0.7 | -1 | -0.6 |
| 2 | 2025-12-09 16:00 | 21 | -1.1 | -1.1 | -0.7 | -0.5 | -1.1 | -0.7 | -0.7 | -0.9 | -1.4 | -1 | -0.6 | -0.8 | -0.5 |
| 3 | 2025-12-09 17:00 | 21.15 | -1.05 | -1.05 | -0.75 | -0.55 | -1.05 | -0.65 | -0.65 | -0.85 | -1.25 | -1.05 | -0.55 | -0.65 | -0.55 |
| 4 | 2025-12-09 18:00 | 21.2 | -0.8 | -0.8 | -0.6 | -0.3 | -0.8 | -0.5 | -0.5 | -0.7 | -1.1 | -0.9 | -0.5 | -0.6 | -0.4 |
| 5 | 2025-12-09 19:00 | 21.35 | -0.85 | -0.75 | -0.55 | -0.35 | -0.75 | -0.55 | -0.55 | -0.65 | -1.05 | -0.85 | -0.45 | -0.55 | -0.35 |
| 6 | 2025-12-09 20:00 | 21.5 | -0.8 | -0.7 | -0.5 | -0.3 | -0.7 | -0.5 | -0.5 | -0.6 | -1 | -0.8 | -0.5 | -0.5 | -0.3 |
| 7 | 2025-12-09 21:00 | 21.6 | -0.8 | -0.6 | -0.4 | -0.3 | -0.6 | -0.5 | -0.4 | -0.6 | -0.9 | -0.7 | -0.5 | -0.5 | -0.3 |
| 8 | 2025-12-09 22:00 | 21.7 | -0.7 | -0.4 | -0.4 | -0.3 | -0.6 | -0.4 | -0.4 | -0.4 | -0.9 | -0.7 | -0.3 | -0.4 | -0.4 |
| 9 | 2025-12-09 23:00 | 21.8 | -0.6 | -0.5 | -0.4 | -0.3 | -0.6 | -0.3 | -0.3 | -0.4 | -0.8 | -0.6 | -0.3 | -0.4 | -0.4 |
| 10 | 2025-12-10 | 21.8 | -0.5 | -0.3 | -0.4 | -0.3 | -0.4 | -0.3 | -0.3 | -0.4 | -0.6 | -0.4 | -0.2 | -0.3 | -0.2 |
| 11 | 2025-12-10 01:00 | 21.9 | -0.4 | -0.3 | -0.5 | -0.4 | -0.4 | -0.4 | -0.3 | -0.4 | -0.6 | -0.5 | -0.3 | -0.4 | -0.3 |
| 12 | 2025-12-10 02:00 | 21.8 | -0.3 | -0.2 | -0.4 | -0.3 | -0.3 | -0.3 | -0.2 | -0.2 | -0.4 | -0.4 | -0.1 | -0.2 | -0.2 |
| 13 | 2025-12-10 03:00 | 21.75 | -0.25 | -0.15 | -0.35 | -0.35 | -0.25 | -0.25 | -0.15 | -0.15 | -0.35 | -0.35 | -0.15 | -0.15 | -0.15 |
| 14 | 2025-12-10 04:00 | 21.65 | -0.25 | -0.15 | -0.25 | -0.25 | -0.15 | -0.15 | -0.05 | -0.05 | -0.25 | -0.25 | -0.05 | -0.05 | 0.05 |
| 15 | 2025-12-10 05:00 | 21.55 | -0.15 | -0.05 | -0.15 | -0.25 | -0.05 | -0.15 | -0.05 | 0.05 | -0.25 | -0.15 | -0.05 | 0.05 | -0.05 |
| 16 | 2025-12-10 06:00 | 21.5 | -0.1 | -0.1 | -0.2 | -0.2 | -0.1 | -0.2 | -0.1 | 0 | -0.3 | -0.2 | -0.1 | 0 | -0.1 |
| 17 | 2025-12-10 07:00 | 21.35 | -0.05 | 0.05 | -0.15 | -0.15 | -0.05 | -0.05 | -0.05 | 0.05 | -0.25 | -0.15 | -0.05 | 0.05 | -0.05 |
| 18 | 2025-12-10 08:00 | 21.2 | -0.1 | 0.1 | 0 | -0.1 | 0 | 0.1 | 0 | 0.1 | -0.2 | 0 | 0.1 | 0.1 | 0 |
| 19 | 2025-12-10 09:00 | 21.1 | -0.1 | 0 | 0 | -0.1 | 0 | 0 | 0 | 0.1 | -0.1 | 0 | 0.1 | 0.1 | 0 |
| 20 | 2025-12-10 10:00 | 21.05 | -0.15 | 0.05 | -0.15 | -0.05 | -0.05 | 0.05 | 0.05 | 0.25 | -0.15 | -0.05 | 0.15 | 0.05 | -0.05 |
| 21 | 2025-12-10 11:00 | 21 | -0.1 | 0.1 | -0.1 | 0 | 0 | 0 | 0.1 | 0.3 | -0.1 | 0 | 0.1 | 0 | 0 |
| 22 | 2025-12-10 12:00 | 20.95 | -0.15 | 0.05 | -0.05 | -0.05 | -0.05 | 0.05 | 0.05 | 0.35 | -0.05 | -0.05 | 0.15 | -0.05 | 0.05 |
| 23 | 2025-12-10 13:00 | 20.95 | -0.15 | 0.05 | -0.05 | 0.05 | -0.15 | 0.05 | 0.05 | 0.45 | -0.15 | 0.05 | 0.05 | -0.05 | 0.05 |
| 24 | 2025-12-10 14:00 | 20.95 | -0.15 | 0.15 | -0.05 | 0.05 | -0.05 | 0.05 | 0.15 | 0.55 | -0.15 | 0.15 | 0.15 | -0.05 | 0.05 |
| 25 | 2025-12-10 15:00 | 21.05 | -0.05 | 0.05 | -0.05 | 0.05 | -0.05 | 0.05 | 0.05 | 0.55 | -0.15 | 0.15 | 0.15 | -0.05 | 0.05 |
| 26 | 2025-12-10 16:00 | 21.15 | -0.05 | 0.05 | -0.05 | 0.05 | -0.05 | 0.05 | 0.05 | 0.55 | -0.05 | 0.05 | 0.25 | -0.05 | -0.15 |
| 27 | 2025-12-10 17:00 | 21.2 | 0 | 0 | 0 | 0 | 0 | 0.2 | 0.1 | 0.7 | -0.1 | 0.1 | 0.3 | -0.1 | 0 |
| 28 | 2025-12-10 18:00 | 21.3 | 0 | 0 | 0 | 0 | 0 | 0.2 | 0.1 | 0.9 | 0 | 0.1 | 0.4 | 0 | 0 |
| 29 | 2025-12-10 19:00 | 21.45 | -0.05 | 0.05 | 0.05 | -0.05 | -0.05 | 0.15 | 0.25 | 1.05 | -0.05 | 0.05 | 0.35 | -0.05 | -0.05 |
| 30 | 2025-12-10 20:00 | 21.6 | 0 | 0 | -0.1 | 0 | 0 | 0.1 | 0.1 | 1.2 | -0.1 | 0 | 0.5 | 0 | 0 |
| 31 | 2025-12-10 21:00 | 21.7 | 0.1 | 0 | 0 | -0.1 | 0 | 0.2 | 0.1 | 1.4 | -0.1 | 0 | 0.6 | 0 | 0 |
| 32 | 2025-12-10 22:00 | 21.8 | 0.1 | 0 | 0.1 | 0 | 0 | 0.3 | 0 | 1.6 | 0 | 0 | 0.7 | 0.1 | 0 |
| 33 | 2025-12-10 23:00 | 21.85 | 0.05 | 0.05 | 0.05 | 0.15 | 0.05 | 0.35 | 0.05 | 1.85 | -0.05 | 0.05 | 0.85 | 0.15 | 0.05 |
| 34 | 2025-12-11 | 22 | 0 | -0.1 | -0.1 | -0.1 | -0.1 | 0.3 | -0.1 | 1.9 | -0.1 | -0.1 | 0.9 | 0.2 | 0.1 |
| 35 | 2025-12-11 01:00 | 21.95 | 0.05 | -0.05 | 0.05 | -0.05 | 0.05 | 0.45 | 0.05 | 2.45 | 0.05 | -0.05 | 1.15 | 0.15 | 0.05 |
| 36 | 2025-12-11 02:00 | 21.9 | 0.1 | 0 | 0.1 | 0 | 0.1 | 0.7 | 0.1 | 2.8 | 0.1 | 0 | 1.5 | 0.3 | 0.1 |
| 37 | 2025-12-11 03:00 | 21.85 | 0.05 | 0.15 | 0.05 | -0.05 | 0.15 | 0.75 | 0.15 | 3.25 | 0.15 | -0.05 | 1.85 | 0.35 | 0.15 |
| 38 | 2025-12-11 04:00 | 21.8 | 0.1 | 0.1 | 0.1 | 0 | 0.1 | 0.8 | 0.1 | 3.7 | 0 | 0 | 2.2 | 0.5 | 0.2 |
| 39 | 2025-12-11 05:00 | 21.65 | 0.05 | 0.15 | 0.25 | 0.15 | 0.15 | 1.05 | 0.05 | 4.25 | 0.15 | 0.15 | 2.75 | 0.65 | 0.35 |
| 40 | 2025-12-11 06:00 | 21.65 | -0.05 | 0.05 | 0.05 | 0.05 | 0.15 | 1.15 | -0.05 | 4.65 | 0.05 | -0.05 | 3.15 | 0.65 | 0.35 |
| 41 | 2025-12-11 07:00 | 21.6 | -0.1 | 0 | 0 | 0 | 0.1 | 1.2 | -0.1 | 5.2 | 0 | -0.1 | 3.7 | 0.7 | 0.3 |
| 42 | 2025-12-11 08:00 | 21.45 | -0.05 | 0.05 | 0.05 | 0.05 | 0.15 | 1.55 | 0.05 | 5.75 | 0.05 | -0.05 | 4.45 | 0.75 | 0.35 |
| 43 | 2025-12-11 09:00 | 21.4 | -0.1 | 0 | 0 | 0 | 0 | 1.7 | 0 | 6.4 | 0 | -0.1 | 5.1 | 0.9 | 0.3 |
| 44 | 2025-12-11 10:00 | 21.2 | 0 | 0.1 | 0.1 | 0.1 | 0.1 | 2.2 | 0.1 | 7.2 | 0.1 | 0 | 6.1 | 1.3 | 0.5 |
| 45 | 2025-12-11 11:00 | 21.2 | -0.1 | 0 | 0.1 | 0.1 | 0.1 | 2.5 | 0.1 | 7.8 | 0 | 0 | 6.8 | 1.4 | 0.6 |
| 46 | 2025-12-11 12:00 | 21.1 | 0 | 0.1 | 0.2 | 0.1 | 0.2 | 2.9 | 0.1 | 8.5 | 0 | 0.1 | 7.7 | 1.8 | 0.8 |
| 47 | 2025-12-11 13:00 | 21.1 | 0 | 0.1 | 0.2 | 0.1 | 0.2 | 3.4 | 0.1 | 9.3 | 0 | 0.1 | 8.7 | 2.2 | 0.9 |
| 48 | 2025-12-11 14:00 | 21.15 | 0.05 | 0.05 | 0.05 | 0.05 | 0.15 | 3.85 | 0.05 | 9.95 | 0.05 | 0.05 | 9.55 | 2.65 | 1.15 |
| 49 | 2025-12-11 15:00 | 21.25 | 0.05 | 0.05 | 0.15 | 0.15 | 0.05 | 4.35 | -0.05 | 10.65 | -0.05 | 0.05 | 10.35 | 2.95 | 1.15 |
| 50 | 2025-12-11 16:00 | 21.25 | 0.05 | 0.05 | 0.15 | 0.25 | 0.15 | 4.95 | 0.05 | 11.35 | 0.05 | 0.05 | 11.15 | 3.65 | 1.45 |
| 51 | 2025-12-11 17:00 | 21.35 | 0.05 | 0.05 | 0.15 | 0.35 | 0.05 | 5.55 | 0.05 | 11.95 | 0.05 | 0.15 | 11.95 | 4.15 | 1.75 |
| 52 | 2025-12-11 18:00 | 21.45 | 0.05 | 0.05 | 0.15 | 0.35 | 0.15 | 6.25 | 0.15 | 12.55 | 0.05 | 0.15 | 12.65 | 4.85 | 2.05 |

… (188 more rows and more columns in the original file)

**Sheet: Lab raw**

| Lab file as received, all 61 lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column A is the lookup key. It is empty on the superseded line so that line is never used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lookup key | lab\_no | sample\_id | received | reported | status | DM\_pct | pH | lactic\_pctDM | acetic\_pctDM | propionic\_pctDM | butyric\_pctDM | ethanol\_pctDM | NH3N\_pctTN | WSC\_pctDM | CP\_pctDM |
| P01-F | F25-41871 | P01-F | 2025-09-10 | 2025-09-17 | FINAL | 33.79 | 5.73 |   |   |   |   |   |   | 9.1 | 8.1 |
| P02-F | F25-41872 | P02-F | 2025-09-10 | 2025-09-17 | FINAL | 34.49 | 5.74 |   |   |   |   |   |   | 7.9 | 8 |
| P03-F | F25-41873 | P03-F | 2025-09-10 | 2025-09-17 | FINAL | 34.6 | 5.68 |   |   |   |   |   |   | 8.5 | 8.1 |
| P04-F | F25-41874 | P04-F | 2025-09-10 | 2025-09-17 | FINAL | 33.71 | 5.72 |   |   |   |   |   |   | 9.3 | 8.2 |
| P05-F | F25-41875 | P05-F | 2025-09-10 | 2025-09-17 | FINAL | 34.38 | 5.86 |   |   |   |   |   |   | 8.5 | 7.9 |
| P06-F | F25-41876 | P06-F | 2025-09-10 | 2025-09-17 | FINAL | 34.56 | 5.74 |   |   |   |   |   |   | 9 | 8.1 |
| P07-F | F25-41877 | P07-F | 2025-09-10 | 2025-09-17 | FINAL | 33.65 | 5.73 |   |   |   |   |   |   | 8.1 | 7.9 |
| P08-F | F25-41878 | P08-F | 2025-09-10 | 2025-09-17 | FINAL | 34.92 | 5.81 |   |   |   |   |   |   | 9 | 7.8 |
| P09-F | F25-41879 | P09-F | 2025-09-10 | 2025-09-17 | FINAL | 34.4 | 5.72 |   |   |   |   |   |   | 8.8 | 8 |
| P10-F | F25-41880 | P10-F | 2025-09-10 | 2025-09-17 | FINAL | 34.71 | 5.67 |   |   |   |   |   |   | 9.4 | 7.7 |
| P11-F | F25-41881 | P11-F | 2025-09-10 | 2025-09-17 | FINAL | 34.4 | 5.82 |   |   |   |   |   |   | 9.9 | 8 |
| P12-F | F25-41882 | P12-F | 2025-09-10 | 2025-09-17 | FINAL | 33.95 | 5.58 |   |   |   |   |   |   | 9.5 | 7.7 |
| P13-F | F25-41883 | P13-F | 2025-09-10 | 2025-09-17 | FINAL | 34.52 | 5.72 |   |   |   |   |   |   | 9.9 | 8.4 |
| P14-F | F25-41884 | P14-F | 2025-09-10 | 2025-09-17 | FINAL | 33.89 | 5.75 |   |   |   |   |   |   | 8.9 | 7.8 |
| P15-F | F25-41885 | P15-F | 2025-09-10 | 2025-09-17 | FINAL | 34.33 | 5.86 |   |   |   |   |   |   | 8 | 8.4 |
| P16-F | F25-41886 | P16-F | 2025-09-10 | 2025-09-17 | FINAL | 34.9 | 5.77 |   |   |   |   |   |   | 9.5 | 7.6 |
| P17-F | F25-41887 | P17-F | 2025-09-10 | 2025-09-17 | FINAL | 33.93 | 5.76 |   |   |   |   |   |   | 9.3 | 8.1 |
| P18-F | F25-41888 | P18-F | 2025-09-10 | 2025-09-17 | FINAL | 33.96 | 5.63 |   |   |   |   |   |   | 8.7 | 8.1 |
| P19-F | F25-41889 | P19-F | 2025-09-10 | 2025-09-17 | FINAL | 34.29 | 5.79 |   |   |   |   |   |   | 10 | 8.3 |
| P20-F | F25-41890 | P20-F | 2025-09-10 | 2025-09-17 | FINAL | 32.91 | 5.74 |   |   |   |   |   |   | 9 | 8.1 |
| PL07 | F25-42656 | PL07 | 2025-10-10 | 2025-10-21 | FINAL | 33.81 | 3.79 | 5.61 | 1.03 | &lt;0.05 | &lt;0.05 | 0.91 | 5.6 | 2.4 |   |
| PL13 | F25-42657 | PL13 | 2025-10-10 | 2025-10-21 | FINAL | 33.77 | 3.89 | 4.25 | 1.63 | &lt;0.05 | &lt;0.05 | 1.17 | 6 | 2.3 |   |
| PL14 | F25-42658 | PL14 | 2025-10-10 | 2025-10-21 | FINAL | 32.17 | 3.73 | 5.85 | 1.02 | &lt;0.05 | &lt;0.05 | 0.86 | 4.5 | 2.5 |   |
| PL15 | F25-42659 | PL15 | 2025-10-10 | 2025-10-21 | FINAL | 33.62 | 3.81 | 4.52 | 1.28 | &lt;0.05 | &lt;0.05 | 0.97 | 6 | 2.1 |   |
| PL16 | F25-42660 | PL16 | 2025-10-10 | 2025-10-21 | FINAL | 33.72 | 3.76 | 5.32 | 0.96 | &lt;0.05 | &lt;0.05 | 0.75 | 5.3 | 2.3 |   |
| PL19 | F25-42661 | PL19 | 2025-10-10 | 2025-10-21 | FINAL | 33.63 | 3.84 | 4.76 | 1.44 | &lt;0.05 | &lt;0.05 | 0.78 | 5.2 | 2.4 |   |
| PL20 | F25-42662 | PL20 | 2025-10-10 | 2025-10-21 | FINAL | 33.66 | 3.89 | 4.13 | 1.25 | &lt;0.05 | &lt;0.05 | 1 | 5.6 | 2.5 |   |
| PL22 | F25-42663 | PL22 | 2025-10-10 | 2025-10-21 | FINAL | 32.86 | 3.86 | 4.12 | 1.26 | &lt;0.05 | &lt;0.05 | 1.36 | 6.6 | 2.9 |   |
| PL24 | F25-42664 | PL24 | 2025-10-10 | 2025-10-21 | FINAL | 33.52 | 3.87 | 4.51 | 1.24 | &lt;0.05 | &lt;0.05 | 1.09 | 4.9 | 2.6 |   |
| PL26 | F25-42665 | PL26 | 2025-10-10 | 2025-10-21 | FINAL | 33.16 | 3.81 | 5.31 | 1.24 | &lt;0.05 | &lt;0.05 | 1.04 | 5.5 | 2.2 |   |
| PL28 | F25-42666 | PL28 | 2025-10-10 | 2025-10-21 | FINAL | 33.3 | 3.79 | 5.35 | 1.31 | &lt;0.05 | &lt;0.05 | 0.68 | 5.5 | 1.7 |   |
| PL31 | F25-42667 | PL31 | 2025-10-10 | 2025-10-21 | FINAL | 33.73 | 3.76 | 4.88 | 1.08 | &lt;0.05 | &lt;0.05 | 0.99 | 5 | 2.4 |   |
| PL32 | F25-42668 | PL32 | 2025-10-10 | 2025-10-21 | FINAL | 33.53 | 3.9 | 4.87 | 1.33 | &lt;0.05 | &lt;0.05 | 0.94 | 5.9 | 2.5 |   |
| PL33 | F25-42669 | PL33 | 2025-10-10 | 2025-10-21 | FINAL | 33 | 3.87 | 4.41 | 1.37 | &lt;0.05 | &lt;0.05 | 0.96 | 6.4 | 3.1 |   |
| PL34 | F25-42670 | PL34 | 2025-10-10 | 2025-10-21 | FINAL | 32.98 | 3.79 | 5.33 | 1.27 | &lt;0.05 | &lt;0.05 | 0.87 | 5.5 | 1.9 |   |
| PL35 | F25-42671 | PL35 | 2025-10-10 | 2025-10-21 | FINAL | 32.85 | 3.9 | 4.7 | 1.17 | &lt;0.05 | &lt;0.05 | 1.01 | 5.5 | 2.6 |   |
| PL36 | F25-42672 | PL36 | 2025-10-10 | 2025-10-21 | FINAL | 33.14 | 3.71 | 5.68 | 1.02 | &lt;0.05 | &lt;0.05 | 0.78 | 4.7 | 2.1 |   |
| PL37 | F25-42673 | PL37 | 2025-10-10 | 2025-10-21 | FINAL | 33.97 | 3.87 | 4.15 | 1.47 | &lt;0.05 | &lt;0.05 | 1.12 | 5.8 | 2.2 |   |
| PL39 | F25-42674 | PL39 | 2025-10-10 | 2025-10-21 | FINAL | 33.73 | 3.87 | 4.31 | 1.27 | &lt;0.05 | &lt;0.05 | 0.98 | 5.7 | 1.9 |   |
| PL40 | F25-42675 | PL40 | 2025-10-10 | 2025-10-21 | FINAL | 33.01 | 3.77 | 4.95 | 1.06 | &lt;0.05 | &lt;0.05 | 0.7 | 5.2 | 2 |   |
| PL01 | F25-44311 | PL01 | 2025-12-09 | 2025-12-22 | FINAL | 33.15 | 3.78 | 4.43 | 2.72 | 0.1 | &lt;0.05 | 1.2 | 7.7 | 1.1 |   |
| PL02 | F25-44312 | PL02 | 2025-12-09 | 2025-12-22 | FINAL | 32.68 | 3.77 | 5.22 | 2.61 | 0.09 | &lt;0.05 | 1 | 7.1 | 1 |   |
| PL03 | F25-44313 | PL03 | 2025-12-09 | 2025-12-22 | FINAL | 32.81 | 3.77 | 4.47 | 2.17 | 0.07 | &lt;0.05 | 1.25 | 7 | 1.3 |   |
| PL04 | F25-44314 | PL04 | 2025-12-09 | 2025-12-22 | FINAL | 33.06 | 3.81 | 5.23 | 1.59 | &lt;0.05 | &lt;0.05 | 1.44 | 7.6 | 1.5 |   |
| PL05 | F25-44315 | PL05 | 2025-12-09 | 2025-12-22 | FINAL | 33.33 | 3.8 | 5.09 | 2.5 | 0.12 | &lt;0.05 | 0.99 | 7.8 | 1.5 |   |
| PL06 | F25-44316 | PL06 | 2025-12-09 | 2025-12-22 | FINAL | 32.8 | 3.79 | 4.89 | 1.71 | &lt;0.05 | &lt;0.05 | 1.16 | 7 | 1.5 |   |
| PL08 | F25-44317 | PL08 | 2025-12-09 | 2025-12-22 | FINAL | 32.45 | 3.9 | 3.97 | 2.99 | &lt;0.05 | &lt;0.05 | 1.13 | 7.7 | 1.2 |   |
| PL09 | F25-44318 | PL09 | 2025-12-09 | 2025-12-22 | FINAL | 33.4 | 3.74 | 6.77 | 0.96 | &lt;0.05 | &lt;0.05 | 0.89 | 6.8 | 2 |   |
| PL10 | F25-44319 | PL10 | 2025-12-09 | 2025-12-22 | FINAL | 33.65 | 3.84 | 4.34 | 3.11 | &lt;0.05 | &lt;0.05 | 1.46 | 7.5 | 1 |   |
| PL11 | F25-44320 | PL11 | 2025-12-09 | 2025-12-22 | FINAL | 33.41 | 3.92 | 3.99 | 3.09 | 0.09 | &lt;0.05 | 1.23 | 7.7 | 1 |   |
| PL12 | F25-44321 | PL12 | 2025-12-09 | 2025-12-22 | FINAL | 33.63 | 3.7 | 5.9 | 1.08 | &lt;0.05 | &lt;0.05 | 0.81 | 5.8 | 2.1 |   |
|   | F25-44322 | PL17 | 2025-12-09 | 2025-12-22 | SUPERSEDED | 33.13 | 3.77 | 4.97 | 1.81 | &lt;0.05 | &lt;0.05 | 1.29 | 14.9 | 1.7 |   |
| PL17 | F25-44322 | PL17 | 2025-12-09 | 2026-01-06 | FINAL | 33.13 | 3.77 | 4.97 | 1.81 | &lt;0.05 | &lt;0.05 | 1.29 | 7 | 1.7 |   |
| PL18 | F25-44323 | PL18 | 2025-12-09 | 2025-12-22 | FINAL | 32.58 | 3.77 | 5.27 | 1.51 | &lt;0.05 | &lt;0.05 | 1.51 | 8.1 | 1.7 |   |
| PL21 | F25-44324 | PL21 | 2025-12-09 | 2025-12-22 | FINAL | 32.92 | 3.93 | 4.12 | 2.89 | 0.05 | &lt;0.05 | 1.29 | 7.8 | 0.9 |   |
| PL23 | F25-44325 | PL23 | 2025-12-09 | 2025-12-22 | FINAL | 30.91 | 4.31 | 3.2 | 1.4 | &lt;0.05 | &lt;0.05 | 0.71 | 10.4 | 0.6 |   |
| PL25 | F25-44326 | PL25 | 2025-12-09 | 2025-12-22 | FINAL | 32.72 | 3.71 | 5.78 | 1.24 | &lt;0.05 | &lt;0.05 | 1.19 | 6.5 | 1.9 |   |

… (4 more rows and more columns in the original file)

**Sheet: Logger raw**

| Logger file as received, °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start 12/9/2025 14:00, one reading an hour. Three empty PL11 cells (hours 61 to 63) are the channel dropout on 12/12. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Timestamp | Elapsed h | AMB1 | AMB2 | PL01 | PL02 | PL03 | PL04 | PL05 | PL06 | PL08 | PL09 | PL10 | PL11 | PL12 | PL17 |
| 2025-12-09 14:00 | 0 | 20.9 | 20.8 | 19.6 | 19.5 | 20 | 20.3 | 19.5 | 20 | 20 | 19.8 | 19.3 | 19.6 | 20.1 | 19.7 |
| 2025-12-09 15:00 | 1 | 21 | 20.8 | 19.8 | 19.7 | 20.1 | 20.3 | 19.7 | 20.2 | 20.1 | 19.9 | 19.5 | 19.8 | 20.2 | 19.9 |
| 2025-12-09 16:00 | 2 | 21.1 | 20.9 | 19.9 | 19.9 | 20.3 | 20.5 | 19.9 | 20.3 | 20.3 | 20.1 | 19.6 | 20 | 20.4 | 20.2 |
| 2025-12-09 17:00 | 3 | 21.2 | 21.1 | 20.1 | 20.1 | 20.4 | 20.6 | 20.1 | 20.5 | 20.5 | 20.3 | 19.9 | 20.1 | 20.6 | 20.5 |
| 2025-12-09 18:00 | 4 | 21.2 | 21.2 | 20.4 | 20.4 | 20.6 | 20.9 | 20.4 | 20.7 | 20.7 | 20.5 | 20.1 | 20.3 | 20.7 | 20.6 |
| 2025-12-09 19:00 | 5 | 21.4 | 21.3 | 20.5 | 20.6 | 20.8 | 21 | 20.6 | 20.8 | 20.8 | 20.7 | 20.3 | 20.5 | 20.9 | 20.8 |
| 2025-12-09 20:00 | 6 | 21.6 | 21.4 | 20.7 | 20.8 | 21 | 21.2 | 20.8 | 21 | 21 | 20.9 | 20.5 | 20.7 | 21 | 21 |
| 2025-12-09 21:00 | 7 | 21.7 | 21.5 | 20.8 | 21 | 21.2 | 21.3 | 21 | 21.1 | 21.2 | 21 | 20.7 | 20.9 | 21.1 | 21.1 |
| 2025-12-09 22:00 | 8 | 21.8 | 21.6 | 21 | 21.3 | 21.3 | 21.4 | 21.1 | 21.3 | 21.3 | 21.3 | 20.8 | 21 | 21.4 | 21.3 |
| 2025-12-09 23:00 | 9 | 21.9 | 21.7 | 21.2 | 21.3 | 21.4 | 21.5 | 21.2 | 21.5 | 21.5 | 21.4 | 21 | 21.2 | 21.5 | 21.4 |
| 2025-12-10 | 10 | 21.9 | 21.7 | 21.3 | 21.5 | 21.4 | 21.5 | 21.4 | 21.5 | 21.5 | 21.4 | 21.2 | 21.4 | 21.6 | 21.5 |
| 2025-12-10 01:00 | 11 | 22 | 21.8 | 21.5 | 21.6 | 21.4 | 21.5 | 21.5 | 21.5 | 21.6 | 21.5 | 21.3 | 21.4 | 21.6 | 21.5 |
| 2025-12-10 02:00 | 12 | 21.9 | 21.7 | 21.5 | 21.6 | 21.4 | 21.5 | 21.5 | 21.5 | 21.6 | 21.6 | 21.4 | 21.4 | 21.7 | 21.6 |
| 2025-12-10 03:00 | 13 | 21.8 | 21.7 | 21.5 | 21.6 | 21.4 | 21.4 | 21.5 | 21.5 | 21.6 | 21.6 | 21.4 | 21.4 | 21.6 | 21.6 |
| 2025-12-10 04:00 | 14 | 21.7 | 21.6 | 21.4 | 21.5 | 21.4 | 21.4 | 21.5 | 21.5 | 21.6 | 21.6 | 21.4 | 21.4 | 21.6 | 21.6 |
| 2025-12-10 05:00 | 15 | 21.6 | 21.5 | 21.4 | 21.5 | 21.4 | 21.3 | 21.5 | 21.4 | 21.5 | 21.6 | 21.3 | 21.4 | 21.5 | 21.6 |
| 2025-12-10 06:00 | 16 | 21.6 | 21.4 | 21.4 | 21.4 | 21.3 | 21.3 | 21.4 | 21.3 | 21.4 | 21.5 | 21.2 | 21.3 | 21.4 | 21.5 |
| 2025-12-10 07:00 | 17 | 21.4 | 21.3 | 21.3 | 21.4 | 21.2 | 21.2 | 21.3 | 21.3 | 21.3 | 21.4 | 21.1 | 21.2 | 21.3 | 21.4 |
| 2025-12-10 08:00 | 18 | 21.2 | 21.2 | 21.1 | 21.3 | 21.2 | 21.1 | 21.2 | 21.3 | 21.2 | 21.3 | 21 | 21.2 | 21.3 | 21.3 |
| 2025-12-10 09:00 | 19 | 21.1 | 21.1 | 21 | 21.1 | 21.1 | 21 | 21.1 | 21.1 | 21.1 | 21.2 | 21 | 21.1 | 21.2 | 21.2 |
| 2025-12-10 10:00 | 20 | 21.1 | 21 | 20.9 | 21.1 | 20.9 | 21 | 21 | 21.1 | 21.1 | 21.3 | 20.9 | 21 | 21.2 | 21.1 |
| 2025-12-10 11:00 | 21 | 21.1 | 20.9 | 20.9 | 21.1 | 20.9 | 21 | 21 | 21 | 21.1 | 21.3 | 20.9 | 21 | 21.1 | 21 |
| 2025-12-10 12:00 | 22 | 21 | 20.9 | 20.8 | 21 | 20.9 | 20.9 | 20.9 | 21 | 21 | 21.3 | 20.9 | 20.9 | 21.1 | 20.9 |
| 2025-12-10 13:00 | 23 | 21 | 20.9 | 20.8 | 21 | 20.9 | 21 | 20.8 | 21 | 21 | 21.4 | 20.8 | 21 | 21 | 20.9 |
| 2025-12-10 14:00 | 24 | 21 | 20.9 | 20.8 | 21.1 | 20.9 | 21 | 20.9 | 21 | 21.1 | 21.5 | 20.8 | 21.1 | 21.1 | 20.9 |
| 2025-12-10 15:00 | 25 | 21.1 | 21 | 21 | 21.1 | 21 | 21.1 | 21 | 21.1 | 21.1 | 21.6 | 20.9 | 21.2 | 21.2 | 21 |
| 2025-12-10 16:00 | 26 | 21.2 | 21.1 | 21.1 | 21.2 | 21.1 | 21.2 | 21.1 | 21.2 | 21.2 | 21.7 | 21.1 | 21.2 | 21.4 | 21.1 |
| 2025-12-10 17:00 | 27 | 21.3 | 21.1 | 21.2 | 21.2 | 21.2 | 21.2 | 21.2 | 21.4 | 21.3 | 21.9 | 21.1 | 21.3 | 21.5 | 21.1 |
| 2025-12-10 18:00 | 28 | 21.4 | 21.2 | 21.3 | 21.3 | 21.3 | 21.3 | 21.3 | 21.5 | 21.4 | 22.2 | 21.3 | 21.4 | 21.7 | 21.3 |
| 2025-12-10 19:00 | 29 | 21.6 | 21.3 | 21.4 | 21.5 | 21.5 | 21.4 | 21.4 | 21.6 | 21.7 | 22.5 | 21.4 | 21.5 | 21.8 | 21.4 |
| 2025-12-10 20:00 | 30 | 21.7 | 21.5 | 21.6 | 21.6 | 21.5 | 21.6 | 21.6 | 21.7 | 21.7 | 22.8 | 21.5 | 21.6 | 22.1 | 21.6 |
| 2025-12-10 21:00 | 31 | 21.7 | 21.7 | 21.8 | 21.7 | 21.7 | 21.6 | 21.7 | 21.9 | 21.8 | 23.1 | 21.6 | 21.7 | 22.3 | 21.7 |
| 2025-12-10 22:00 | 32 | 21.8 | 21.8 | 21.9 | 21.8 | 21.9 | 21.8 | 21.8 | 22.1 | 21.8 | 23.4 | 21.8 | 21.8 | 22.5 | 21.9 |
| 2025-12-10 23:00 | 33 | 21.9 | 21.8 | 21.9 | 21.9 | 21.9 | 22 | 21.9 | 22.2 | 21.9 | 23.7 | 21.8 | 21.9 | 22.7 | 22 |
| 2025-12-11 | 34 | 22.1 | 21.9 | 22 | 21.9 | 21.9 | 21.9 | 21.9 | 22.3 | 21.9 | 23.9 | 21.9 | 21.9 | 22.9 | 22.2 |
| 2025-12-11 01:00 | 35 | 22 | 21.9 | 22 | 21.9 | 22 | 21.9 | 22 | 22.4 | 22 | 24.4 | 22 | 21.9 | 23.1 | 22.1 |
| 2025-12-11 02:00 | 36 | 22 | 21.8 | 22 | 21.9 | 22 | 21.9 | 22 | 22.6 | 22 | 24.7 | 22 | 21.9 | 23.4 | 22.2 |
| 2025-12-11 03:00 | 37 | 21.9 | 21.8 | 21.9 | 22 | 21.9 | 21.8 | 22 | 22.6 | 22 | 25.1 | 22 | 21.8 | 23.7 | 22.2 |
| 2025-12-11 04:00 | 38 | 21.9 | 21.7 | 21.9 | 21.9 | 21.9 | 21.8 | 21.9 | 22.6 | 21.9 | 25.5 | 21.8 | 21.8 | 24 | 22.3 |
| 2025-12-11 05:00 | 39 | 21.8 | 21.5 | 21.7 | 21.8 | 21.9 | 21.8 | 21.8 | 22.7 | 21.7 | 25.9 | 21.8 | 21.8 | 24.4 | 22.3 |
| 2025-12-11 06:00 | 40 | 21.8 | 21.5 | 21.6 | 21.7 | 21.7 | 21.7 | 21.8 | 22.8 | 21.6 | 26.3 | 21.7 | 21.6 | 24.8 | 22.3 |
| 2025-12-11 07:00 | 41 | 21.7 | 21.5 | 21.5 | 21.6 | 21.6 | 21.6 | 21.7 | 22.8 | 21.5 | 26.8 | 21.6 | 21.5 | 25.3 | 22.3 |
| 2025-12-11 08:00 | 42 | 21.6 | 21.3 | 21.4 | 21.5 | 21.5 | 21.5 | 21.6 | 23 | 21.5 | 27.2 | 21.5 | 21.4 | 25.9 | 22.2 |
| 2025-12-11 09:00 | 43 | 21.5 | 21.3 | 21.3 | 21.4 | 21.4 | 21.4 | 21.4 | 23.1 | 21.4 | 27.8 | 21.4 | 21.3 | 26.5 | 22.3 |
| 2025-12-11 10:00 | 44 | 21.3 | 21.1 | 21.2 | 21.3 | 21.3 | 21.3 | 21.3 | 23.4 | 21.3 | 28.4 | 21.3 | 21.2 | 27.3 | 22.5 |
| 2025-12-11 11:00 | 45 | 21.3 | 21.1 | 21.1 | 21.2 | 21.3 | 21.3 | 21.3 | 23.7 | 21.3 | 29 | 21.2 | 21.2 | 28 | 22.6 |
| 2025-12-11 12:00 | 46 | 21.2 | 21 | 21.1 | 21.2 | 21.3 | 21.2 | 21.3 | 24 | 21.2 | 29.6 | 21.1 | 21.2 | 28.8 | 22.9 |
| 2025-12-11 13:00 | 47 | 21.2 | 21 | 21.1 | 21.2 | 21.3 | 21.2 | 21.3 | 24.5 | 21.2 | 30.4 | 21.1 | 21.2 | 29.8 | 23.3 |
| 2025-12-11 14:00 | 48 | 21.2 | 21.1 | 21.2 | 21.2 | 21.2 | 21.2 | 21.3 | 25 | 21.2 | 31.1 | 21.2 | 21.2 | 30.7 | 23.8 |
| 2025-12-11 15:00 | 49 | 21.3 | 21.2 | 21.3 | 21.3 | 21.4 | 21.4 | 21.3 | 25.6 | 21.2 | 31.9 | 21.2 | 21.3 | 31.6 | 24.2 |
| 2025-12-11 16:00 | 50 | 21.3 | 21.2 | 21.3 | 21.3 | 21.4 | 21.5 | 21.4 | 26.2 | 21.3 | 32.6 | 21.3 | 21.3 | 32.4 | 24.9 |
| 2025-12-11 17:00 | 51 | 21.4 | 21.3 | 21.4 | 21.4 | 21.5 | 21.7 | 21.4 | 26.9 | 21.4 | 33.3 | 21.4 | 21.5 | 33.3 | 25.5 |
| 2025-12-11 18:00 | 52 | 21.5 | 21.4 | 21.5 | 21.5 | 21.6 | 21.8 | 21.6 | 27.7 | 21.6 | 34 | 21.5 | 21.6 | 34.1 | 26.3 |
| 2025-12-11 19:00 | 53 | 21.6 | 21.5 | 21.6 | 21.7 | 21.7 | 21.9 | 21.6 | 28.5 | 21.7 | 34.7 | 21.7 | 21.8 | 34.9 | 27.2 |
| 2025-12-11 20:00 | 54 | 21.7 | 21.6 | 21.8 | 21.8 | 21.8 | 22.1 | 21.7 | 29.2 | 21.8 | 35.3 | 21.8 | 21.9 | 35.6 | 28.2 |
| 2025-12-11 21:00 | 55 | 21.9 | 21.7 | 21.8 | 21.9 | 21.9 | 22.3 | 21.9 | 30 | 21.9 | 35.9 | 21.9 | 21.9 | 36.1 | 29.1 |
| 2025-12-11 22:00 | 56 | 21.9 | 21.8 | 21.9 | 22 | 22 | 22.5 | 21.9 | 30.8 | 22 | 36.3 | 22 | 22 | 36.6 | 30.1 |

… (184 more rows and more columns in the original file)

## FR-26-01\_CS25-03\_report.docx

[Open the file](output/FR-26-01_CS25-03_report.docx) · Word document, 245 KB

Study CS25-03. January 20, 2026  
Prepared by Forage Research for Beatriz Tanaka and Robert Sims

#### Summary

Two of the three products qualify for the 2026 silage catalog. After 90 days of storage, FC Stable (LB) and FC Duo (LPLB) kept corn silage from heating in open air for 203 and 164 hours. Untreated silage (CON) lasted 53 hours. FC Duo also saved feed: dry matter (DM) recovery was 95.6%, against 94.6% untreated.

- **FC Stable: go.** Longest time before heating, about 8½ days. DM recovery was the same as untreated.

- **FC Duo: go.** Nearly 7 days before heating, and about 1 point more DM recovered than untreated.

- **FC Ferment: no-go for corn silage.** It recovered almost 2 points more DM than untreated, but it did not delay heating (40 hours, no real difference from 53), and delaying heating is what the rule requires.

#### What we did

We chopped a 104-day dual-purpose hybrid on September 10, 2025, at 34% DM. One wagon load was split into 20 piles, five per treatment, assigned at random:

- **Untreated (CON):** water only

- **FC Ferment (LP):** *L. plantarum* at 1 x 10⁵ cfu/g fresh forage

- **FC Stable (LB):** *L. buchneri* at 4 x 10⁵ cfu/g

- **FC Duo (LPLB):** both strains, each at the rate above

Each pile filled two 20 L pails, one opened at 30 days (October 10) and one at 90 days (December 9).

- **DM recovery** is the share of the dry matter sealed in the pail that was still there at opening.

- **Aerobic stability** is how many hours the silage sat in open air in a 70 °F room before it ran more than 2.0 °C (3.6 °F) above the room and stayed there. It was measured on the 90-day pails only, for 240 hours.

**One pail was dropped.** Pail 23 (FC Ferment, 90 days) had a cracked lid, a dry airlock and mold. The protocol leaves out failed seals, so FC Ferment has four pails at 90 days. Every other mean has five.

Means were compared by one-way analysis of variance and Fisher's protected LSD at 0.05.

#### Results

Table 1. Fresh forage at filling, 20 piles

| **Item**                                  | **Mean** | **Standard deviation** |
|-------------------------------------------|----------|------------------------|
| DM, %                                     | 34.2     | 0.5                    |
| pH                                        | 5.74     | 0.07                   |
| Water-soluble carbohydrate (WSC), % of DM | 9.0      | 0.6                    |
| Crude protein, % of DM                    | 8.0      | 0.2                    |
| Neutral detergent fiber (NDF), % of DM    | 40.5     | 0.9                    |
| Starch, % of DM                           | 31.8     | 1.0                    |
| Yeast, log₁₀ cfu/g                        | 6.12     | 0.17                   |
| Mold, log₁₀ cfu/g                         | 5.31     | 0.21                   |

Log₁₀ scale: each step of 1.0 is ten times as many. Yeast at 6.12 is about 1.3 million per gram.

The load was even from pile to pile, so the treatments started from the same forage.

Table 2. Silage after 30 and 90 days in the pail, treatment means

[TABLE]

**Reading the table.** Within a row, means with different letters are really different (P \< 0.05). Means that share a letter are not. No letters: treatment was not significant. † Tendency only (P from 0.05 to 0.10). P is how likely a gap this big would be if the treatments were all alike. SEM shows how far a mean could shift from pail-to-pail variation alone.

\* One FC Stable box (pail 27) never heated and is entered as 240 hours, so the FC Stable average is a minimum.

Below the lab reporting limit in more than half the pails, so not tested: mold (12 of 20 pails at 30 days, 12 of 19 at 90), propionic acid (20 of 20, 13 of 19) and butyric acid (20 of 20, 19 of 19).

**Fermentation.** FC Ferment made the most lactic acid and the lowest pH. FC Stable turned more of the lactic acid into acetic acid, which holds yeast down. At 90 days FC Stable had 2.97% acetic acid and FC Duo 2.47%, against 1.61% untreated. Yeast is what starts silage heating. It averaged about 140 per gram with FC Stable and 590 with FC Duo, against about 42,000 untreated. FC Ferment had no less yeast than untreated.

**DM recovery.** At 90 days FC Ferment (96.3%) and FC Duo (95.6%) both beat untreated (94.6%), and FC Stable (94.5%) matched it (Figure 1). The gap between FC Ferment and FC Duo is too small to call. The pattern at 30 days was the same. On 100 tons of DM put up, FC Duo leaves about 1 more ton of DM to feed than no treatment.

(picture: Bar chart of dry matter recovery at 30 and 90 days for untreated silage, FC Ferment, FC Stable and FC Duo)

Figure 1. DM recovery at both openings. Bars show SEM. Within an opening, different letters differ (P \< 0.05).

**Heating.** Untreated and FC Ferment silage heated on day 2 or 3. FC Duo held for nearly 7 days and FC Stable for about 8½ (Figure 2). FC Stable outlasted FC Duo by 39 hours, a real difference. FC Ferment heated 13 hours sooner than untreated on average, but that gap is within normal pail-to-pail variation, so we cannot say it shortens bunk life.

(picture: Line chart of average box temperature above room temperature over 240 hours for the four treatments with a line at 2.0 degrees C)

Figure 2. Average box temperature above room temperature, 90-day silage. Hours in Table 2 are worked out box by box, so they will not match exactly where an average line crosses 2.0 °C.

#### Go or no-go

The rule was set before the study: at 90 days, a product must stay cool significantly longer than untreated silage, and its DM recovery must not be significantly lower.

Table 3. Each product against the rule, 90 days

[TABLE]

#### What it means for customers

- **FC Duo** is the better all-round fit. It is the only product that both saved DM and delayed heating.

- **FC Stable** fits where heating is the main problem, such as slow feed-out or warm-weather feeding. It gives the longest bunk life but recovered 1.1 points less DM than FC Duo.

- **FC Ferment** should not be sold to stop corn silage heating. For customers who want its DM savings on corn silage, offer FC Duo. This does not change its go for haylage (FR-25-02).

**What not to claim.** Heating was tested only after 90 days of storage, so we have no bunk-life figure for silage opened sooner. At 30 days FC Stable had only half the acetic acid it had at 90, which suggests the protection takes time to build. This was one hybrid from one field in hand-packed pails. Use the ranking, but do not promise these exact hours or tons on a farm. The study did not look at price or animal performance.
