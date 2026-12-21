# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SPB-R14\_rust\_analysis.xlsx

[Open the file](output/SPB-R14_rust_analysis.xlsx) · Excel workbook, 139 KB

**Sheet: Summary**

| Rust resistance in SPB-R14: results |   |   |   |
|---|---|---|---|
| Service Agreement PSG-26-014. Every figure on this sheet is linked to the sheet named beside it. |   |   |   |
| Result | Value | Comment | Sheet |
| 1. Inheritance |   |   |   |
| SR1 F2, 3:1: P | 0.3946 | 133 resistant : 51 susceptible; chi-square 0.72 | Segregation |
| SR1 BCS, 1:1: P | 0.4795 | 39 resistant : 33 susceptible; chi-square 0.50 | Segregation |
| SR2 F2, 3:1: P | 0.5901 | 107 resistant : 32 susceptible; chi-square 0.29 | Segregation |
| SR2 BCS, 1:1: P | 0.3853 | 29 resistant : 36 susceptible; chi-square 0.75 | Segregation |
| F2, both crosses pooled, 3:1: P | 0.7725 | 240 resistant : 83 susceptible; chi-square 0.08 | Segregation |
| BCS, both crosses pooled, 1:1: P | 0.9319 | 68 resistant : 69 susceptible; chi-square 0.01 | Segregation |
| SR1 F2:3 families, 1:2:1: P | 0.8258 | 44 : 84 : 47; chi-square 0.38 | Segregation |
| Heterogeneity between crosses, F2: P | 0.3345 | Pooling justified | Segregation |
| Heterogeneity between crosses, BCS: P | 0.2642 | Pooling justified | Segregation |
| 2. Map position |   |   |   |
| SPB04-0247 to gene: r | 0.0208 | LOD 63.8; 2.1 cM Kosambi; 95% limits 0.9% to 4.0% | TwoPoint |
| Gene to SPB04-0293: r | 0.0148 | LOD 67.3; 1.5 cM Kosambi; 95% limits 0.5% to 3.2% | TwoPoint |
| SPB04-0247 to gene, without SR1-001: r | 0.0179 | Sensitivity | TwoPoint |
| Gene to SPB04-0293, without SR1-001: r | 0.0119 | Sensitivity | TwoPoint |
| Support for this interval over the next best (log10 units) | 8.463 | Multipoint | Map |
| 3. Recombinant F2 plants |   |   |   |
| Plants listed | 11 | Ten firm, plus SR1-001 to be confirmed | Recombinants |
| 4. Mexico 309 (Ur-5) |   |   |   |
| AL5 F2 plants, all resistant | 408 |   | Allelism |
| Largest r between the two genes, 95% confidence | 0.1711 | 17.8 cM Kosambi | Allelism |
| June selection |   |   |   |
| Kept seedlings expected not homozygous resistant | 0.0006 | About 1 in 1,570; 0.27% with both r at the upper limit | June\_selection |
| Share of all seedlings kept | 0.2328 |   | June\_selection |
| Blue = entered value, black = formula, yellow = key result. Coding: A = SPB-R14 allele homozygous, H = heterozygous, B = susceptible parent allele homozygous. |   |   |   |

**Sheet: Segregation**

| Question 1. Tests of single dominant gene inheritance |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chi-square without continuity correction. Expected ratios: F2 3:1, F2:3 1:2:1, backcross to susceptible parent 1:1. |   |   |   |   |   |   |   |   |   |   |   |
| a. Parents, F1 and backcrosses to SPB-R14 (no segregation expected) |   |   |   |   |   |   |   |   |   |   |   |
| Population | Resistant | Susceptible |   |   |   |   |   |   |   |   |   |
| SPB-R14 | 16 | 0 |   |   |   |   |   |   |   |   |   |
| SPB-P208 | 0 | 16 |   |   |   |   |   |   |   |   |   |
| SPB-GN31 | 0 | 15 |   |   |   |   |   |   |   |   |   |
| SR1 F1 | 14 | 0 |   |   |   |   |   |   |   |   |   |
| SR2 F1 | 12 | 0 |   |   |   |   |   |   |   |   |   |
| SR1 BCR | 39 | 0 |   |   |   |   |   |   |   |   |   |
| SR2 BCR | 38 | 0 |   |   |   |   |   |   |   |   |   |
| Mexico 309 | 14 | 0 |   |   |   |   |   |   |   |   |   |
| b. Segregating generations, two classes |   |   |   |   |   |   |   |   |   |   |   |
| Population | Resistant | Susceptible |   | Total | Ratio R | Ratio S | Expected R | Expected S | df | Chi-square | P |
| SR1 F2 | 133 | 51 |   | 184 | 3 | 1 | 138 | 46 | 1 | 0.7246 | 0.3946 |
| SR2 F2 | 107 | 32 |   | 139 | 3 | 1 | 104.25 | 34.75 | 1 | 0.2902 | 0.5901 |
| F2, both crosses pooled | 240 | 83 |   | 323 | 3 | 1 | 242.25 | 80.75 | 1 | 0.0836 | 0.7725 |
| SR1 BCS | 39 | 33 |   | 72 | 1 | 1 | 36 | 36 | 1 | 0.5 | 0.4795 |
| SR2 BCS | 29 | 36 |   | 65 | 1 | 1 | 32.5 | 32.5 | 1 | 0.7538 | 0.3853 |
| BCS, both crosses pooled | 68 | 69 |   | 137 | 1 | 1 | 68.5 | 68.5 | 1 | 0.0073 | 0.9319 |
| c. Is pooling justified? Heterogeneity between SR1 and SR2 (sum of the two chi-squares less the pooled chi-square) |   |   |   |   |   |   |   |   |   |   |   |
| Generation | df | Chi-square | P | Pool? |   |   |   |   |   |   |   |
| F2 | 1 | 0.9312 | 0.3345 | Yes |   |   |   |   |   |   |   |
| BCS | 1 | 1.2465 | 0.2642 | Yes |   |   |   |   |   |   |   |
| F2 and BCS are not pooled with each other because their expected ratios differ. SR2 has no F3 families, so the F2:3 test cannot be pooled. |   |   |   |   |   |   |   |   |   |   |   |
| d. SR1 F2:3 families, 1:2:1 |   |   |   |   |   |   |   |   |   |   |   |
| Population | Homozygous resistant | Segregating | Homozygous susceptible | Total | Expected A | Expected H | Expected B |   | df | Chi-square | P |
| SR1 F2:3 families | 44 | 84 | 47 | 175 | 43.75 | 87.5 | 43.75 |   | 2 | 0.3829 | 0.8258 |
| Families sown but not classified | 2 | SR1-126 (10:0) and SR1-132 (7:0): all resistant with fewer than 12 scored |   |   |   |   |   |   |   |   |   |
| e. Plants within the segregating families, 3:1 (supporting test) |   |   |   |   |   |   |   |   |   |   |   |
| Population | Resistant | Susceptible |   | Total | Ratio R | Ratio S | Expected R | Expected S | df | Chi-square | P |
| F3 plants in segregating families | 925 | 319 |   | 1244 | 3 | 1 | 933 | 311 | 1 | 0.2744 | 0.6004 |
| f. Two-gene alternatives against the same counts |   |   |   |   |   |   |   |   |   |   |   |
| Alternative | Resistant | Susceptible |   | Total | Ratio R | Ratio S | Expected R | Expected S | df | Chi-square | P |
| Pooled F2, duplicate dominant 15:1 | 240 | 83 |   | 323 | 15 | 1 | 302.812 | 20.1875 | 1 | 208.468 | 0 |
| Pooled F2, dominant and recessive 13:3 | 240 | 83 |   | 323 | 13 | 3 | 262.438 | 60.5625 | 1 | 10.2311 | 0.0014 |
| Pooled F2, complementary 9:7 | 240 | 83 |   | 323 | 9 | 7 | 181.688 | 141.312 | 1 | 42.778 | 0 |
| Pooled BCS, two dominant genes 3:1 | 68 | 69 |   | 137 | 3 | 1 | 102.75 | 34.25 | 1 | 47.0097 | 0 |
| g. F2 plant score against family result (SR1) |   |   |   |   |   |   |   |   |   |   |   |
| F2 score | Family A | Family H | Family B |   |   |   |   |   |   |   |   |
| Resistant | 44 | 83 | 1 |   |   |   |   |   |   |   |   |
| Susceptible | 0 | 1 | 46 |   |   |   |   |   |   |   |   |
| Disagreements: SR1-074 (scored 3,4; family 0:15) and SR1-087 (scored 4,3; family 11:5). The family result is used for the genotype; the F2 score is left as recorded for the 3:1 test. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TwoPoint**

| Question 2. Two-point linkage, SR1 F2 (maximum likelihood) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are plants by genotype at locus 1 then locus 2. Likelihood per plant: no crossover (1-r)^2/4, one r(1-r)/2, two r^2/4, double heterozygote ((1-r)^2+r^2)/2. r is solved by EM on sheet EM. LOD is against r = 0.5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kosambi distance = 25 ln((1+2r)/(1-2r)). 95% limits (blue) are profile-likelihood limits found outside the workbook; the two check columns show the fall in ln L at each limit, which should be 1.92 (a limit of 0.5 is the boundary). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| a. Neighbouring loci in map order (used for the map) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Locus 1 | Locus 2 | AA | AH | AB | HA | HH | HB | BA | BH | BB | Plants | One cross-over | Two cross-overs | Double hetero-zygotes | r |
| SPB04-0041 | SPB04-0118 | 46 | 4 | 0 | 2 | 79 | 3 | 0 | 2 | 41 | 177 | 11 | 0 | 79 | 0.0315 |
| SPB04-0118 | SPB04-0196 | 44 | 4 | 0 | 3 | 80 | 5 | 0 | 2 | 42 | 180 | 14 | 0 | 80 | 0.0396 |
| SPB04-0196 | SPB04-0247 | 44 | 2 | 0 | 1 | 81 | 4 | 0 | 3 | 43 | 178 | 10 | 0 | 81 | 0.0285 |
| SPB04-0247 | gene | 41 | 1 | 0 | 2 | 79 | 3 | 0 | 1 | 43 | 170 | 7 | 0 | 79 | 0.0208 |
| gene | SPB04-0293 | 43 | 1 | 0 | 0 | 79 | 2 | 0 | 2 | 43 | 170 | 5 | 0 | 79 | 0.0148 |
| SPB04-0293 | SPB04-0502 | 36 | 10 | 0 | 5 | 75 | 3 | 1 | 10 | 36 | 176 | 28 | 1 | 75 | 0.0893 |
| SPB04-0502 | SPB04-0731 | 35 | 6 | 0 | 7 | 82 | 8 | 0 | 3 | 37 | 178 | 24 | 0 | 82 | 0.07 |
| SPB04-0731 | SPB04-0988 | 39 | 3 | 0 | 4 | 80 | 5 | 1 | 5 | 41 | 178 | 17 | 1 | 80 | 0.0549 |
| b. Each marker with the gene |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Locus 1 | Locus 2 | AA | AH | AB | HA | HH | HB | BA | BH | BB | Plants | One cross-over | Two cross-overs | Double hetero-zygotes | r |
| SPB04-0041 | gene | 37 | 10 | 1 | 7 | 62 | 13 | 0 | 7 | 32 | 169 | 37 | 1 | 62 | 0.1224 |
| SPB04-0118 | gene | 38 | 6 | 1 | 6 | 70 | 10 | 0 | 5 | 36 | 172 | 27 | 1 | 70 | 0.0881 |
| SPB04-0196 | gene | 41 | 3 | 0 | 3 | 75 | 7 | 0 | 4 | 39 | 172 | 17 | 0 | 75 | 0.0507 |
| SPB04-0247 | gene | 41 | 1 | 0 | 2 | 79 | 3 | 0 | 1 | 43 | 170 | 7 | 0 | 79 | 0.0208 |
| SPB04-0293 | gene | 43 | 0 | 0 | 1 | 79 | 2 | 0 | 2 | 43 | 170 | 5 | 0 | 79 | 0.0148 |
| SPB04-0366 | gene | 31 | 13 | 1 | 4 | 45 | 3 | 0 | 8 | 38 | 143 | 28 | 1 | 45 | 0.1096 |
| SPB04-0502 | gene | 33 | 5 | 1 | 11 | 71 | 11 | 0 | 5 | 33 | 170 | 32 | 1 | 71 | 0.1058 |
| SPB04-0731 | gene | 31 | 9 | 1 | 13 | 65 | 9 | 0 | 8 | 37 | 173 | 39 | 1 | 65 | 0.1262 |
| SPB04-0988 | gene | 29 | 11 | 3 | 13 | 60 | 12 | 2 | 9 | 32 | 171 | 45 | 5 | 60 | 0.1762 |
| SPB06-0853 | gene | 5 | 14 | 12 | 27 | 42 | 23 | 12 | 24 | 10 | 169 | 88 | 24 | 42 | 0.5 |
| SPB07-0217 | gene | 15 | 25 | 14 | 21 | 31 | 23 | 8 | 21 | 9 | 167 | 90 | 22 | 31 | 0.4905 |
| SPB11-5064 | gene | 15 | 21 | 16 | 22 | 40 | 18 | 7 | 19 | 12 | 170 | 80 | 23 | 40 | 0.4778 |
| c. The two flanking markers with each other |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Locus 1 | Locus 2 | AA | AH | AB | HA | HH | HB | BA | BH | BB | Plants | One cross-over | Two cross-overs | Double hetero-zygotes | r |
| SPB04-0247 | SPB04-0293 | 43 | 2 | 0 | 2 | 79 | 4 | 0 | 2 | 44 | 176 | 10 | 0 | 79 | 0.0288 |
| d. Gene and flanking markers with SR1-001 left out (sensitivity; see Data\_notes) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Locus 1 | Locus 2 | AA | AH | AB | HA | HH | HB | BA | BH | BB | Plants | One cross-over | Two cross-overs | Double hetero-zygotes | r |
| SPB04-0247 | gene | 41 | 1 | 0 | 2 | 79 | 2 | 0 | 1 | 43 | 169 | 6 | 0 | 79 | 0.0179 |
| gene | SPB04-0293 | 43 | 1 | 0 | 0 | 79 | 2 | 0 | 1 | 43 | 169 | 4 | 0 | 79 | 0.0119 |

… (more columns in the original file)

**Sheet: Map**

| Question 2. Linkage map of upper Pv04, SR1 F2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Map built from neighbouring two-point estimates; distances are Kosambi and are summed from SPB04-0041. SPB04-0366 is left out (see Marker\_QC). |   |   |   |   |   |   |   |   |
| Locus | Position (bp) | Interval to next: r | LOD | Kosambi cM | Map position (cM) | Multipoint r to next (check) | Interval (bp) | cM per Mb |
| SPB04-0041 | 412806 | 0.0315 | 61.5331 | 3.1588 | 0 | 0.0314 | 770641 | 4.099 |
| SPB04-0118 | 1183447 | 0.0396 | 58.6436 | 3.9728 | 3.1588 | 0.0392 | 776768 | 5.1146 |
| SPB04-0196 | 1960215 | 0.0285 | 63.0172 | 2.8511 | 7.1317 | 0.0279 | 511715 | 5.5718 |
| SPB04-0247 | 2471930 | 0.0208 | 63.7709 | 2.081 | 9.9828 | 0.0194 | 462188 | 7.7079 |
| SPB-R14 gene |   | 0.0148 | 67.2586 | 1.4815 | 12.0638 | 0.0142 |   |   |
| SPB04-0293 | 2934118 | 0.0893 | 39.1414 | 9.0252 | 13.5453 | 0.089 | 2087646 | 4.3231 |
| SPB04-0502 | 5021764 | 0.07 | 44.5021 | 7.0475 | 22.5705 | 0.0686 | 2290325 | 3.0771 |
| SPB04-0731 | 7312089 | 0.0549 | 50.9892 | 5.5103 | 29.618 | 0.0546 | 2572262 | 2.1422 |
| SPB04-0988 | 9884351 |   |   |   | 35.1283 |   |   |   |
| For SPB04-0247 the physical interval and cM per Mb run to SPB04-0293, across the gene. |   |   |   |   |   |   |   |   |
| Where is the gene? a. Crossovers needed in the plants typed at all three loci |   |   |   |   |   |   |   |   |
| Order | Crossovers | Plants |   |   |   |   |   |   |
| 0247 - gene - 0293 | 12 | 167 |   |   |   |   |   |   |
| 0247 - 0293 - gene | 15 | 167 |   |   |   |   |   |   |
| gene - 0247 - 0293 | 17 | 167 |   |   |   |   |   |   |
| Where is the gene? b. Multipoint likelihood with the gene placed in every interval |   |   |   |   |   |   |   |   |
| Hidden Markov model over the eight sound Pv04 markers, all 184 plants, no interference, recombination fractions re-estimated for each placement. Run outside the workbook; values entered. |   |   |   |   |   |   |   |   |
| Gene between | and | log10 L, all plants | Difference from best | log10 L, without SR1-001 | Difference from best |   |   |   |
| (above the first) | SPB04-0041 | -315.994 | -41.041 | -313.168 | -43.384 |   |   |   |
| SPB04-0041 | SPB04-0118 | -336.406 | -61.453 | -332.788 | -63.004 |   |   |   |
| SPB04-0118 | SPB04-0196 | -311.759 | -36.806 | -307.775 | -37.991 |   |   |   |
| SPB04-0196 | SPB04-0247 | -291.368 | -16.415 | -286.745 | -16.961 |   |   |   |
| SPB04-0247 | SPB04-0293 | -274.953 | 0 | -269.784 | 0 |   |   |   |
| SPB04-0293 | SPB04-0502 | -283.416 | -8.463 | -279.026 | -9.242 |   |   |   |
| SPB04-0502 | SPB04-0731 | -327.394 | -52.441 | -323.89 | -54.106 |   |   |   |
| SPB04-0731 | SPB04-0988 | -347.17 | -72.217 | -344.104 | -74.32 |   |   |   |
| SPB04-0988 | (below the last) | -327.387 | -52.434 | -324.008 | -54.224 |   |   |   |
| Physical marker order was also tested by permuting every three neighbouring loci: the next best order of any kind is 8.5 log10 units worse (gene moved to the far side of SPB04-0293). |   |   |   |   |   |   |   |   |

**Sheet: Recombinants**

| Question 3. F2 plants recombined between the gene and SPB04-0247 or SPB04-0293 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Plants selected by the crossover columns U and V of SR1\_data; all values are looked up there. |   |   |   |   |   |   |   |   |   |   |
| Plant | Grade | SPB04-0247 | Gene | SPB04-0293 | F3 resistant | F3 suscep-tible | Crossovers 0247-gene | Crossovers gene-0293 | Recombined in | Remark |
| SR1-001 | 5,6 | H | B | H | 0 | 15 | 1 | 1 | both | TO BE CONFIRMED. Heterozygous at both flanking markers but the family is 0:15 susceptible. Needs a crossover on both sides of the gene, or the DNA was not from this plant. |
| SR1-037 | 2 | A | A | H | 14 | 0 | 0 | 1 | gene - 0293 | Gene A rests on 14 resistant F3 plants. If a heterozygote was missed (about 2% chance for such a family) the crossover is on the other side; the plant is a recombinant either way. |
| SR1-049 | 2,3 | H | H | B | 10 | 6 | 0 | 1 | gene - 0293 |   |
| SR1-050 | 2 | A | H | H | 9 | 6 | 1 | 0 | 0247 - gene |   |
| SR1-057 | 2,3 | H | H | B | 11 | 4 | 0 | 1 | gene - 0293 |   |
| SR1-064 | 2 | H | A | A | 16 | 0 | 1 | 0 | 0247 - gene | As SR1-037: 16 resistant F3 plants (1% chance). Recombinant either way. |
| SR1-076 | 5,4 | B | B | H | 0 | 15 | 0 | 1 | gene - 0293 |   |
| SR1-105 | 2 | H | A | A | 15 | 0 | 1 | 0 | 0247 - gene | As SR1-037: 15 resistant F3 plants (about 1% chance). Recombinant either way. |
| SR1-116 | 3,2 | B | H | H | 13 | 3 | 1 | 0 | 0247 - gene |   |
| SR1-133 | 4,3 | H | B | B | 0 | 16 | 1 | 0 | 0247 - gene |   |
| SR1-164 | 4,5 | H | B | B | 0 | 15 | 1 | 0 | 0247 - gene |   |
| Check |   |   |   |   |   |   | 7 | 5 | listed | Crossover totals here should equal those in SR1\_data |
|   |   |   |   |   |   |   | 7 | 5 | in SR1\_data |   |
| Plants that could not be fully examined |   |   |   |   |   |   |   |   |   |   |
| SR1-026, SR1-028 |   |   |   | No usable DNA; gene genotype known (both heterozygous). |   |   |   |   |   |   |
| SR1-012, SR1-015, SR1-066 |   |   |   | No call at SPB04-0293; not recombined between 0247 and the gene. |   |   |   |   |   |   |
| SR1-032, SR1-051, SR1-100 |   |   |   | No call at SPB04-0247; not recombined between the gene and 0293. |   |   |   |   |   |   |
| SR1-004, 069, 072, 083, 123, 126, 132, 156, 166 |   |   |   | Gene genotype not known (no family, or 7-10 resistant plants only). Both flanking markers agree in every one, so none shows a crossover. |   |   |   |   |   |   |

**Sheet: Allelism**

| Question 4. AL5 F2 (SPB-R14 / Mexico 309) and Ur-5 |   |   |
|---|---|---|
| If both parents are homozygous for different linked dominant genes, the F1 is in repulsion and a susceptible F2 plant needs two recombinant gametes: frequency (r/2)^2 = r^2/4. |   |   |
| AL5 F2 plants resistant | 408 |   |
| AL5 F2 plants susceptible | 0 |   |
| Plants scored | 408 | of 416 seeds sown |
| Susceptible plants expected if the genes were independent (15:1) | 25.5 |   |
| Probability of no susceptible plant if independent | 0 | Independence rejected |
| Confidence level | 0.95 | One-sided: the question is how large r can be |
| Largest susceptible frequency allowed, 1-(1-conf)^(1/n) | 0.0073 |   |
| Largest recombination fraction allowed, r = 2 x square root of that | 0.1711 | ANSWER |
| as Kosambi cM | 17.8249 |   |
| check: probability of no susceptible plant at that r | 0.05 | should be 0.05 |
| If one plant was really susceptible (a T-18 plant was graded 3,4): frequency limit | 0.0116 | Entered; solves the line below for 0.05 |
| check: probability of 0 or 1 susceptible | 0.05 | should be 0.05 |
| largest recombination fraction | 0.2152 |   |
| F2 plants, all resistant, needed to bring the limit to r = 0.01 | 119828 | F2 route is impractical |
| Testcross plants (F1 / susceptible parent), all resistant, for r = 0.01 | 597.647 | Susceptible frequency in a testcross is r/2 |

**Sheet: June\_selection**

| Selection of F2 seedlings homozygous for the SPB-R14 allele at both flanking markers |   |   |   |
|---|---|---|---|
| A selected seedling carries two gametes that are SPB-R14 at both markers. Such a gamete lacks the gene only if crossovers fell on both sides of it. No interference is assumed; interference would make the result smaller. |   |   |   |
|   | Best estimate | Without SR1-001 | Both r at upper 95% limit |
| r1, SPB04-0247 to gene | 0.0208 | 0.0179 | 0.04 |
| r2, gene to SPB04-0293 | 0.0148 | 0.0119 | 0.0317 |
| Gametes SPB-R14 at both markers, with the gene: (1-r1)(1-r2)/2 | 0.4823 | 0.4852 | 0.4648 |
| Gametes SPB-R14 at both markers, without the gene: r1 r2/2 | 0.0002 | 0.0001 | 0.0006 |
| Share of such gametes without the gene, d | 0.0003 | 0.0002 | 0.0014 |
| Seedlings kept, as a share of all seedlings | 0.2328 | 0.2355 | 0.2166 |
| Kept seedlings NOT homozygous resistant: 1-(1-d)^2 | 0.0006 | 0.0004 | 0.0027 |
| that is, one seedling in | 1566.65 | 2277.31 | 367.013 |
| heterozygous: 2d(1-d) | 0.0006 | 0.0004 | 0.0027 |
| homozygous susceptible: d^2 | 0 | 0 | 0 |
| For comparison, selection on SPB04-0247 alone: 1-(1-r1)^2 | 0.0412 | 0.0355 | 0.0785 |
| For comparison, selection on SPB04-0293 alone: 1-(1-r2)^2 | 0.0294 | 0.0237 | 0.0624 |

**Sheet: Marker\_QC**

| Marker call rate and 1:2:1 segregation, SR1 F2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Resistance-linked allele = allele carried by SPB-R14. Positions: G19833 reference, v2.1 (laboratory report). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assay | Chr | Position (bp) | FAM / HEX | SPB-R14 call | SPB-P208 call | A | H | B | Missing | Call rate | Chi-square (2 df) | P | Decision |
| SPB04-0041 | Pv04 | 412806 | A/G | A:A | G:G | 50 | 85 | 43 | 6 | 0.9674 | 0.9101 | 0.6344 | Used on the Pv04 map |
| SPB04-0118 | Pv04 | 1183447 | C/T | T:T | C:C | 48 | 88 | 45 | 3 | 0.9837 | 0.2376 | 0.888 | Used on the Pv04 map |
| SPB04-0196 | Pv04 | 1960215 | A/C | C:C | A:A | 47 | 87 | 47 | 3 | 0.9837 | 0.2707 | 0.8734 | Used on the Pv04 map |
| SPB04-0247 | Pv04 | 2471930 | A/G | G:G | A:A | 45 | 86 | 48 | 5 | 0.9728 | 0.3743 | 0.8293 | Used on the Pv04 map |
| SPB04-0293 | Pv04 | 2934118 | G/T | T:T | G:G | 46 | 84 | 49 | 5 | 0.9728 | 0.7765 | 0.6782 | Used on the Pv04 map |
| SPB04-0366 | Pv04 | 3660572 | A/C | A:A | C:C | 49 | 53 | 48 | 34 | 0.8152 | 12.92 | 0.0016 | Excluded: diffuse clusters, too few heterozygotes |
| SPB04-0502 | Pv04 | 5021764 | C/T | C:C | T:T | 42 | 97 | 40 | 5 | 0.9728 | 1.3017 | 0.5216 | Used on the Pv04 map |
| SPB04-0731 | Pv04 | 7312089 | G/T | G:G | T:T | 42 | 92 | 47 | 3 | 0.9837 | 0.326 | 0.8496 | Used on the Pv04 map |
| SPB04-0988 | Pv04 | 9884351 | A/G | A:A | G:G | 45 | 88 | 46 | 5 | 0.9728 | 0.0615 | 0.9697 | Used on the Pv04 map |
| SPB06-0853 | Pv06 | 8530266 | C/T | C:C | T:T | 34 | 96 | 48 | 6 | 0.9674 | 3.3034 | 0.1917 | Sound assay; not linked to the gene |
| SPB07-0217 | Pv07 | 2175903 | C/G | G:G | C:C | 56 | 78 | 42 | 8 | 0.9565 | 4.5 | 0.1054 | Sound assay; not linked to the gene |
| SPB11-5064 | Pv11 | 50641177 | A/T | T:T | A:A | 55 | 84 | 40 | 5 | 0.9728 | 3.1899 | 0.2029 | Sound assay; not linked to the gene |

**Sheet: Data\_notes**

| Data notes, decisions and assumptions |   |
|---|---|
| Item | What was found and what was done |
| SR1-001 | Heterozygous at every Pv04 marker called except SPB04-0988, yet graded 5,6 with a family of 15 susceptible and none resistant. It needs a crossover on each side of the gene within 0.46 Mb, which is expected in only about 0.05 of a plant among 184. A DNA sample from another plant would explain it at … |
| SPB04-0366 | Excluded. Laboratory reports unseparated clusters; 81.5% call rate; heterozygotes 53 of 150 where 75 are expected. It lies outside the flanking interval, so a redesign is not needed for selection. |
| SR1-074, SR1-087 | F2 score and family disagree. Family used for the genotype, F2 score left unchanged (GH-12 s.3). |
| SR1-126, SR1-132 | All resistant but only 10 and 7 plants scored: gene genotype not classified (GH-12 s.3). Not used for linkage. |
| Seven plants without a family | SR1-004, 069, 072, 083, 123, 156, 166: used in the F2 3:1 test, not for linkage. |
| Six SR1 seeds | SR1-017, 058, 093, 121, 150, 177 gave no scored plant. Not in any count. |
| SR1-026, SR1-028 | No DNA result. Used in the segregation tests, not for linkage. |
| Missed heterozygotes | A heterozygous family of 12 to 16 plants shows no susceptible plant with probability 3% to 1%. About one of the 44 families classed homozygous resistant may therefore be heterozygous. Such a plant would usually show as homozygous resistant with both flanking markers heterozygous, and there is none. |
| Mapping cross | SR1 only. SR2 was neither genotyped nor advanced to F3. That SR2 carries the same gene follows from the shared parent and the equal ratios; it has not been mapped in SR2. |
| AL5 | Taken as given that the F1 was a true hybrid, that Mexico 309 resists RU-22-07 through Ur-5 alone, and that both parents are homozygous. The pedigree sheet does not record an F1 check or the number of F1 plants. |
| Confidence limits | Profile likelihood for recombination fractions; one-sided 95% for the Ur-5 limit. |

**Sheet: SR1\_data**

| SR1 F2 plants: grade, F2:3 family, inferred gene genotype and recoded markers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = entered from the greenhouse workbook; black = formula. A = homozygous for the SPB-R14 allele, H = heterozygous, B = homozygous for the SPB-P208 allele, - = missing or not classified. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class: first grade 1-3 = R, 4-6 = S (GH-12 s.2). Gene genotype: from the family only (GH-12 s.3). Crossover columns: minimum number of crossovers (0, 1 or 2) needed between the two loci; blank if either is missing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant | Flat | Grade | Class (F2 plant) | F3 plants scored | F3 resistant | F3 suscep-tible | Gene genotype (family) | SPB04-0041 | SPB04-0118 | SPB04-0196 | SPB04-0247 | SPB04-0293 | SPB04-0366 | SPB04-0502 | SPB04-0731 |
| SR1-001 | F-01 | 5,6 | S | 15 | 0 | 15 | B | H | H | H | H | H | - | H | H |
| SR1-002 | F-01 | 2,3 | R | 14 | 11 | 3 | H | H | H | H | H | H | B | H | H |
| SR1-003 | F-01 | 2 | R | 16 | 16 | 0 | A | A | A | A | A | A | A | H | H |
| SR1-004 | F-01 | 2 | R |   |   |   | - | H | A | A | A | A | A | A | A |
| SR1-005 | F-01 | 2,3 | R | 15 | 13 | 2 | H | A | H | H | H | H | H | H | H |
| SR1-006 | F-01 | 2,3 | R | 16 | 11 | 5 | H | H | H | H | H | H | H | - | H |
| SR1-007 | F-01 | 5,6 | S | 16 | 0 | 16 | B | B | B | B | B | B | - | B | B |
| SR1-008 | F-01 | 5 | S | 15 | 0 | 15 | B | B | B | B | B | B | B | B | H |
| SR1-009 | F-01 | 5,4 | S | 14 | 0 | 14 | B | B | B | B | B | B | B | B | B |
| SR1-010 | F-01 | 3 | R | 15 | 11 | 4 | H | H | H | H | H | H | B | B | B |
| SR1-011 | F-01 | 3,2 | R | 16 | 16 | 0 | A | A | A | A | A | A | A | H | H |
| SR1-012 | F-01 | 4,5 | S | 16 | 0 | 16 | B | B | B | B | B | - | B | B | B |
| SR1-013 | F-01 | 5 | S | 9 | 0 | 9 | B | H | B | B | B | B | B | H | B |
| SR1-014 | F-01 | 2,3 | R | 15 | 8 | 7 | H | H | H | H | H | H | A | H | H |
| SR1-015 | F-01 | 3 | R | 15 | 10 | 5 | H | H | H | H | H | - | A | H | H |
| SR1-016 | F-01 | 3,4 | R | 13 | 7 | 6 | H | H | H | H | H | H | H | H | H |
| SR1-017 | F-01 |   |   |   |   |   | - | - | - | - | - | - | - | - | - |
| SR1-018 | F-01 | 3,2 | R | 15 | 15 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-019 | F-01 | 2 | R | 14 | 10 | 4 | H | H | H | H | H | H | H | H | H |
| SR1-020 | F-01 | 2 | R | 14 | 14 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-021 | F-01 | 2 | R | 16 | 16 | 0 | A | A | A | A | A | A | H | H | H |
| SR1-022 | F-01 | 2 | R | 14 | 14 | 0 | A | A | A | A | A | A | - | A | A |
| SR1-023 | F-01 | 2,3 | R | 16 | 10 | 6 | H | H | H | B | H | H | H | H | H |
| SR1-024 | F-01 | 2 | R | 15 | 15 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-025 | F-02 | 2 | R | 14 | 14 | 0 | A | H | H | A | A | A | - | A | A |
| SR1-026 | F-02 | 2 | R | 15 | 12 | 3 | H | - | - | - | - | - | - | - | - |
| SR1-027 | F-02 | 5,6 | S | 16 | 0 | 16 | B | B | B | B | B | B | - | B | B |
| SR1-028 | F-02 | 2 | R | 16 | 14 | 2 | H | - | - | - | - | - | - | - | - |
| SR1-029 | F-02 | 2,3 | R | 15 | 11 | 4 | H | H | H | H | H | H | H | H | H |
| SR1-030 | F-02 | 2 | R | 14 | 14 | 0 | A | A | A | A | A | A | A | H | H |
| SR1-031 | F-02 | 2,3 | R | 16 | 16 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-032 | F-02 | 2 | R | 15 | 15 | 0 | A | A | A | A | - | A | A | H | H |
| SR1-033 | F-02 | 5 | S | 14 | 0 | 14 | B | H | H | B | B | B | B | B | B |
| SR1-034 | F-02 | 5,6 | S | 10 | 0 | 10 | B | H | B | B | B | B | B | B | B |
| SR1-035 | F-02 | 2,3 | R | 16 | 12 | 4 | H | A | H | H | H | H | - | H | H |
| SR1-036 | F-02 | 3,2 | R | 13 | 13 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-037 | F-02 | 2 | R | 14 | 14 | 0 | A | A | A | A | A | H | H | H | H |
| SR1-038 | F-02 | 3 | R | 16 | 11 | 5 | H | H | H | H | H | H | A | H | H |
| SR1-039 | F-02 | 2,3 | R | 16 | 14 | 2 | H | H | H | H | H | H | A | H | H |
| SR1-040 | F-02 | 4,5 | S | 16 | 0 | 16 | B | B | B | B | B | B | H | H | H |
| SR1-041 | F-02 | 3,4 | R | 14 | 13 | 1 | H | H | - | H | H | H | A | A | A |
| SR1-042 | F-02 | 2 | R | 16 | 16 | 0 | A | H | H | H | A | A | A | A | A |
| SR1-043 | F-02 | 3,2 | R | 16 | 9 | 7 | H | - | H | H | H | H | H | H | H |
| SR1-044 | F-02 | 5 | S | 15 | 0 | 15 | B | B | B | B | B | B | B | B | B |
| SR1-045 | F-02 | 2,3 | R | 15 | 9 | 6 | H | A | H | H | H | H | H | H | H |
| SR1-046 | F-02 | 2 | R | 15 | 11 | 4 | H | A | A | A | H | H | H | H | A |
| SR1-047 | F-02 | 3,2 | R | 7 | 6 | 1 | H | H | H | H | H | H | H | H | H |
| SR1-048 | F-02 | 2 | R | 14 | 13 | 1 | H | H | H | H | H | H | B | H | H |
| SR1-049 | F-03 | 2,3 | R | 16 | 10 | 6 | H | B | B | B | H | B | B | B | H |
| SR1-050 | F-03 | 2 | R | 15 | 9 | 6 | H | A | A | A | A | H | - | A | H |
| SR1-051 | F-03 | 5,4 | S | 15 | 0 | 15 | B | B | B | B | - | B | B | B | B |
| SR1-052 | F-03 | 4 | S | 13 | 0 | 13 | B | B | B | B | B | B | B | B | B |
| SR1-053 | F-03 | 3,2 | R | 15 | 10 | 5 | H | H | H | H | H | H | H | H | H |
| SR1-054 | F-03 | 2,3 | R | 14 | 14 | 0 | A | A | A | A | A | A | A | A | A |
| SR1-055 | F-03 | 3 | R | 14 | 12 | 2 | H | B | B | B | H | H | H | H | H |
| SR1-056 | F-03 | 2,3 | R | 16 | 16 | 0 | A | A | A | A | A | A | A | A | A |

… (134 more rows and more columns in the original file)

**Sheet: SR2\_data**

| SR2 F2 plants: grade and class |   |   |   |   |
|---|---|---|---|---|
| Class: first grade 1-3 = R, 4-6 = S (GH-12 s.2). Blank = did not emerge. |   |   |   |   |
| Plant | Flat | Grade | Class | Greenhouse remark |
| SR2-001 | F-09 | 2,3 | R |   |
| SR2-002 | F-09 | 2 | R |   |
| SR2-003 | F-09 | 2,3 | R |   |
| SR2-004 | F-09 |   |   | did not emerge |
| SR2-005 | F-09 | 4,5 | S |   |
| SR2-006 | F-09 | 5 | S |   |
| SR2-007 | F-09 | 2 | R |   |
| SR2-008 | F-09 | 2 | R |   |
| SR2-009 | F-09 | 2,3 | R |   |
| SR2-010 | F-09 | 2 | R |   |
| SR2-011 | F-09 | 2 | R |   |
| SR2-012 | F-09 | 2 | R |   |
| SR2-013 | F-09 | 2,3 | R |   |
| SR2-014 | F-09 | 1,2 | R |   |
| SR2-015 | F-09 | 2 | R |   |
| SR2-016 | F-09 | 2,3 | R |   |
| SR2-017 | F-09 | 2,3 | R |   |
| SR2-018 | F-09 | 2,3 | R |   |
| SR2-019 | F-09 | 3 | R |   |
| SR2-020 | F-09 | 2 | R |   |
| SR2-021 | F-09 | 3 | R |   |
| SR2-022 | F-09 | 2,3 | R |   |
| SR2-023 | F-09 | 4,5 | S |   |
| SR2-024 | F-09 | 3,2 | R |   |
| SR2-025 | F-10 | 2,3 | R |   |
| SR2-026 | F-10 | 3,2 | R |   |
| SR2-027 | F-10 | 3,2 | R |   |
| SR2-028 | F-10 | 2 | R |   |
| SR2-029 | F-10 | 2 | R |   |
| SR2-030 | F-10 | 2 | R |   |
| SR2-031 | F-10 | 2,3 | R |   |
| SR2-032 | F-10 | 2,3 | R |   |
| SR2-033 | F-10 | 2 | R |   |
| SR2-034 | F-10 | 2,3 | R |   |
| SR2-035 | F-10 | 4,5 | S |   |
| SR2-036 | F-10 | 3 | R |   |
| SR2-037 | F-10 | 2,3 | R |   |
| SR2-038 | F-10 | 2,3 | R |   |
| SR2-039 | F-10 | 2,3 | R |   |
| SR2-040 | F-10 | 3,2 | R |   |
| SR2-041 | F-10 | 5,6 | S |   |
| SR2-042 | F-10 | 3 | R |   |
| SR2-043 | F-10 | 5,4 | S |   |
| SR2-044 | F-10 | 3,2 | R |   |
| SR2-045 | F-10 | 5,4 | S |   |
| SR2-046 | F-10 | 6,5 | S |   |
| SR2-047 | F-10 | 5 | S |   |
| SR2-048 | F-10 | 3 | R |   |
| SR2-049 | F-11 | 2,3 | R |   |
| SR2-050 | F-11 | 3,2 | R |   |
| SR2-051 | F-11 | 2,3 | R |   |
| SR2-052 | F-11 | 2,3 | R |   |
| SR2-053 | F-11 | 2,3 | R |   |
| SR2-054 | F-11 | 2 | R |   |
| SR2-055 | F-11 | 5 | S |   |
| SR2-056 | F-11 | 4,5 | S |   |
| SR2-057 | F-11 | 5,4 | S |   |

… (87 more rows in the original file)

**Sheet: Tally\_by\_flat**

| Parents, F1, backcrosses and allelism cross: plant counts by flat |   |   |   |   |   |
|---|---|---|---|---|---|
| Entered from the greenhouse workbook. |   |   |   |   |   |
| Entry | Flat | Seeds sown | Resistant | Susceptible | Range of grades |
| SPB-R14 | T-01 | 16 | 16 | 0 | 2; 2,3 |
| SPB-P208 | T-01 | 16 | 0 | 16 | 5; 5,4 |
| SPB-GN31 | T-02 | 16 | 0 | 15 | 5,6; 5 |
| SR1 F1 | T-02 | 14 | 14 | 0 | 2,3; 3,2 |
| SR2 F1 | T-03 | 12 | 12 | 0 | 2,3; 3 |
| SR1 BCS | T-04 | 40 | 21 | 18 | 2,3 to 5,6 |
| SR1 BCS | T-05 | 36 | 18 | 15 | 2 to 5 |
| SR1 BCR | T-06 | 40 | 39 | 0 | 2 to 3 |
| SR2 BCS | T-07 | 36 | 14 | 20 | 2,3 to 6,5 |
| SR2 BCS | T-08 | 32 | 15 | 16 | 2,3 to 5,6 |
| SR2 BCR | T-09 | 40 | 38 | 0 | 2 to 3,2 |
| Mexico 309 | T-10 | 14 | 14 | 0 | 1,2; 2 |
| AL5 F2 | T-11 | 52 | 51 | 0 | 1,2 to 3 |
| AL5 F2 | T-12 | 52 | 50 | 0 | 2 to 3 |
| AL5 F2 | T-13 | 52 | 52 | 0 | 1 to 3,2 |
| AL5 F2 | T-14 | 52 | 52 | 0 | 2 to 2,3 |
| AL5 F2 | T-15 | 52 | 49 | 0 | 1,2 to 3 |
| AL5 F2 | T-16 | 52 | 52 | 0 | 1,2 to 3,2 |
| AL5 F2 | T-17 | 52 | 51 | 0 | 2 to 3 |
| AL5 F2 | T-18 | 52 | 51 | 0 | 2 to 3,4 |

… (2 more sheets in the original file: Calls\_raw, EM)

## SPB-R14\_rust\_report.docx

[Open the file](output/SPB-R14_rust_report.docx) · Word document, 184 KB

Prepared for Marilyn Begay, Snake Plain Bean Improvement Association, and its cooperating breeding programs. Contract Genetics Services, Perrine Seed Group. Service Agreement PSG-26-014. March 2026. Calculations are in the workbook SPB-R14_rust_analysis.xlsx.

#### Findings

- **Inheritance.** Resistance to isolate RU-22-07 is inherited as a single dominant gene in both crosses.

- **Position.** The gene lies on Pv04 between SPB04-0247 (2.1 cM) and SPB04-0293 (1.5 cM). These are the closest usable markers, and both should be ordered.

- **Recombinants.** Eleven F2 plants have recombined between the gene and one or both of these markers (Table 4). Ten are firm; SR1-001 must be confirmed.

- **Ur-5.** The gene is either Ur-5 (or an allele of it) or a separate gene linked to it. The largest recombination fraction still allowed at 95% confidence is 17.1%, so the result does not show that the gene is Ur-5.

- **June selection.** Of the seedlings kept, about 0.06% (1 in about 1,600) should be expected not to be homozygous resistant.

**Table 1. Markers to order**

| **Assay**  | **Position on Pv04 (bp)** | **FAM / HEX** | **SPB-R14: keep** | **SPB-P208** | **Distance from gene** |
|------------|---------------------------|---------------|-------------------|--------------|------------------------|
| SPB04-0247 | 2,471,930                 | A/G           | G:G               | A:A          | 2.1 cM                 |
| SPB04-0293 | 2,934,118                 | G/T           | T:T               | G:G          | 1.5 cM                 |

Positions: G19833 reference, v2.1. G marks resistance at SPB04-0247 but susceptibility at SPB04-0293. The laboratory report gives no primer sequences; quote Treasure Valley Genotyping report TVG-25-1187.

**Before ordering, type your own susceptible parent at both markers.** Each works only where that parent carries the other allele. This is known for SPB-P208 only; SPB-GN31 was not genotyped. **Do not order SPB04-0366**: its heterozygotes cannot be called reliably, and it lies outside the interval.

#### 1. Inheritance

Every segregating generation fits a single dominant gene (Table 2). Both F1s and all 77 plants of the backcrosses to SPB-R14 were resistant, as expected. The two crosses do not differ, so pooling is justified for the F2 (heterogeneity P = 0.33) and for the backcross to the susceptible parent (P = 0.26). The pooled counts reject the two-gene ratios tested (F2 15:1, 13:3 and 9:7; backcross 3:1; all P \< 0.002).

**Table 2. Tests of single-gene ratios (resistant : susceptible unless shown)**

| **Generation**                             | **Expected** | **Observed** | **Total** | **df** | **Chi-square** | **P**    |
|--------------------------------------------|--------------|--------------|-----------|--------|----------------|----------|
| SR1 F2                                     | 3:1          | 133 : 51     | 184       | 1      | 0.72           | 0.39     |
| SR1 F2:3 families (RR : Rr : rr)           | 1:2:1        | 44 : 84 : 47 | 175       | 2      | 0.38           | 0.83     |
| SR1 F1 × SPB-P208                          | 1:1          | 39 : 33      | 72        | 1      | 0.50           | 0.48     |
| SR2 F2                                     | 3:1          | 107 : 32     | 139       | 1      | 0.29           | 0.59     |
| SR2 F1 × SPB-GN31                          | 1:1          | 29 : 36      | 65        | 1      | 0.75           | 0.39     |
| **F2, both crosses**                       | **3:1**      | **240 : 83** | **323**   | **1**  | **0.08**       | **0.77** |
| **Backcross to susceptible, both crosses** | **1:1**      | **68 : 69**  | **137**   | **1**  | **0.01**       | **0.93** |

SR1 = SPB-P208 / SPB-R14; SR2 = SPB-GN31 / SPB-R14. Two families with only resistant plants but fewer than 12 scored (SR1-126, SR1-132) are unclassified under Protocol GH-12. SR2 has no F3 families.

#### 2. Map position

The map uses the family-based gene genotypes of the SR1 F2. The gene falls between SPB04-0247 and SPB04-0293, an interval of 0.46 Mb. Placing it anywhere else is at least 8.5 LOD units worse. The 95% limits on the recombination fractions are 0.9–4.0% to SPB04-0247 and 0.5–3.2% to SPB04-0293. The assays on Pv06, Pv07 and Pv11 are unlinked to the gene (LOD below 0.1).

(picture: Linkage map of upper Pv04 with eight markers and the SPB-R14 gene, above the physical map)

**Figure 1. Linkage map of upper Pv04 in the SR1 F2, with physical positions below.** Red: the gene and its flanking markers.

**Table 3. Marker order, recombination fractions (r), LOD scores and Kosambi distances**

| **Locus**        | **Position (bp)** | **Map (cM)** | **To next locus: r (%)** | **LOD**  | **cM**  | **To the gene: r (%)** | **LOD**  | **cM**  |
|------------------|-------------------|--------------|--------------------------|----------|---------|------------------------|----------|---------|
| SPB04-0041       | 412,806           | 0.0          | 3.2                      | 61.5     | 3.2     | 12.2                   | 31.1     | 12.5    |
| SPB04-0118       | 1,183,447         | 3.2          | 4.0                      | 58.6     | 4.0     | 8.8                    | 39.6     | 8.9     |
| SPB04-0196       | 1,960,215         | 7.1          | 2.8                      | 63.0     | 2.9     | 5.1                    | 51.7     | 5.1     |
| **SPB04-0247**   | **2,471,930**     | **10.0**     | **2.1**                  | **63.8** | **2.1** | **2.1**                | **63.8** | **2.1** |
| **SPB-R14 gene** | **–**             | **12.1**     | **1.5**                  | **67.3** | **1.5** | **–**                  | **–**    | **–**   |
| **SPB04-0293**   | **2,934,118**     | **13.5**     | **8.9**                  | **39.1** | **9.0** | **1.5**                | **67.3** | **1.5** |
| SPB04-0502       | 5,021,764         | 22.6         | 7.0                      | 44.5     | 7.0     | 10.6                   | 33.4     | 10.7    |
| SPB04-0731       | 7,312,089         | 29.6         | 5.5                      | 51.0     | 5.5     | 12.6                   | 30.4     | 12.9    |
| SPB04-0988       | 9,884,351         | 35.1         | –                        | –        | –       | 17.6                   | 20.4     | 18.4    |

SPB04-0366 (3,660,572 bp) is left out: diffuse clusters, 81.5% call rate, and 53 heterozygotes where 75 were expected.

#### 3. Recombinant F2 plants

Please keep the F3 seed of all eleven plants in Table 4.

**Table 4. Plants recombined between the gene and a flanking marker**

| **F2 plant** | **SPB04-0247** | **Gene** | **SPB04-0293** | **F3 family (R:S)** | **Crossover between**   |
|--------------|----------------|----------|----------------|---------------------|-------------------------|
| **SR1-001**  | **H**          | **B**    | **H**          | **0:15**            | **Both sides: confirm** |
| SR1-037      | A              | A        | H              | 14:0                | Gene and SPB04-0293     |
| SR1-049      | H              | H        | B              | 10:6                | Gene and SPB04-0293     |
| SR1-050      | A              | H        | H              | 9:6                 | SPB04-0247 and gene     |
| SR1-057      | H              | H        | B              | 11:4                | Gene and SPB04-0293     |
| SR1-064      | H              | A        | A              | 16:0                | SPB04-0247 and gene     |
| SR1-076      | B              | B        | H              | 0:15                | Gene and SPB04-0293     |
| SR1-105      | H              | A        | A              | 15:0                | SPB04-0247 and gene     |
| SR1-116      | B              | H        | H              | 13:3                | SPB04-0247 and gene     |
| SR1-133      | H              | B        | B              | 0:16                | SPB04-0247 and gene     |
| SR1-164      | H              | B        | B              | 0:15                | SPB04-0247 and gene     |

A = homozygous for the SPB-R14 allele; H = heterozygous; B = homozygous for the susceptible parent’s allele.

**SR1-001** was susceptible, as was its whole family (0:15), yet it is heterozygous at both markers. That needs a crossover on each side of the gene, which is very rare over so short a distance. A DNA sample from another plant is at least as likely. Typing about ten of its F3 plants at both markers would settle it: if the original call is right, both markers will segregate. The plant is kept in the estimates; without it the recombination fractions are 1.8% and 1.2%, and the order is unchanged.

Plants SR1-026 and SR1-028 gave no DNA result. Six others (SR1-012, 015, 032, 051, 066 and 100) lack a call at one flanking marker. A crossover in these eight cannot be ruled out.

#### 4. Mexico 309 and Ur-5

All 408 F2 plants of SPB-R14 / Mexico 309 were resistant. Two independent dominant genes would have given 25.5 susceptible plants on average, so independence is rejected (P = 4 × 10⁻¹²). Linked genes remain possible. With the two resistance alleles coming from different parents, a susceptible F2 plant appears with frequency r²/4, and none in 408 allows r up to **17.1% (17.8 cM)**. On this map a second gene could lie anywhere from the top marker down to about SPB04-0731, so **the gene should not yet be called Ur-5**.

This assumes that the F1 was a true hybrid, which the pedigree sheet does not record, and that Mexico 309 resists this isolate through Ur-5 alone. At least one plant in flat T-18 was graded 3,4, and one SR1 plant with that grade proved homozygous susceptible. If one AL5 plant was really susceptible, the limit rises to 21.5%. A cross of the F1 to a susceptible parent is the efficient next test: about 600 plants, all resistant, would bring the limit down to 1%.

#### 5. Selection in June

About 23% of seedlings will be homozygous for the SPB-R14 allele at both markers. A kept seedling lacks a copy of the gene only if a gamete had crossovers on both sides of it. The expected proportion is **0.06%**, nearly all heterozygous, and 0.27% if both recombination fractions are at their upper limits. Selecting on one marker alone would give 4.1% (SPB04-0247) or 2.9% (SPB04-0293). Sample mix-ups and calling errors are not included and may well be the larger risk, so confirm selected lines with a rust test of their progeny.
