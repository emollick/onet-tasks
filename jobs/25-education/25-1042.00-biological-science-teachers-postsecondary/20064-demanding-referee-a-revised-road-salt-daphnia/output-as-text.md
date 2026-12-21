# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NJL-2025-0417.R1\_reanalysis.xlsx

[Open the file](output/NJL-2025-0417.R1_reanalysis.xlsx) · Excel workbook, 285 KB

**Sheet: Summary**

| NJL-2025-0417.R1: main results rerun from the deposited data |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Point numbers D1 to D6 match Section D of the report. Every figure in the "My run" column is live and traces to the sheet named beside it. |   |   |   |   |   |   |
| Point | Question | What the paper says | Where | My run | What it means | Sheet |
| D1 | Has salt history made D. pulicaria more tolerant? | Yes: salted-lake clones 1.30 times as tolerant; repeated independent adaptation in three lakes | L16, L148, L185 | F/F clones: 2,294 salted, 2,298 reference. F/S clones: 3,729 salted, 3,737 reference. Salted-lake effect once clone type is known: x1.00 | Not shown. Tolerance belongs to one clone type (Ldh F/S, probably D. pulex hybrids), and three F/S genotypes recur across lakes. Salted lakes simply have more of them. | D1 Clone type |
| D2 | What do the concentrations measure? | mg Cl/L throughout | L104, L117, all figures | 1,000 = 607 mg Cl/L. Measured conductance 2,267 µS/cm; expected 2,261 if NaCl, 3,490 if chloride | They are NaCl. Every LC50 and EC10 is overstated 1.65-fold as chloride. | D2 Units |
| D2 | Does the EPA chronic criterion (230 mg Cl/L) protect these animals? | Yes: EC10 is 287 (235 to 338) even in reference clones | L21, L165, L211 | EC10 = 174 (143 to 205) mg Cl/L in reference clones; 186 (131 to 241) in salted-lake clones | The conclusion reverses. Reproduction falls by 10% below the criterion. The advice to give 100 to 230 mg/L lakes lower priority is unsafe. | D2 Units; EC10 |
| D3 | Is the LC50 difference significant with lake as the unit? | Yes: F(1,38) = 15.45, P &lt; 0.001, ratio 1.30 (1.14 to 1.49) | L149, Table 2 | F(1,6) = 4.82, P = 0.071, ratio 1.30 (0.97 to 1.75) | Not at 5%. The published F is the one obtained when lake is left out. | D3 Lake test |
| D3 | Does tolerance rise with lake chloride? | Yes: r² = 0.20, P = 0.004, n = 40 | L154, Fig. 3 | r² = 0.31, P = 0.155, n = 8 lakes | Not shown. Chloride was measured per lake, so n is 8. | D3 Lake test |
| D4 | Is tolerance free of cost? | Yes: control R0 57.9 salted, 57.2 reference, P = 0.74 | Title, L157, L199 | Control R0 with all females: 44.4 salted, 55.5 reference (-20%), P = 0.076. Died before breeding: 25% against 3% | "No cost" cannot stand: it rests on dropping the females that died. A cost is suggested, not proved. | D4 Cost |
| D4 | Do salted-lake clones reproduce better at 1,000? | Yes: 28.2 against 19.3 | L162, Table 3 | All females: 19.4 against 12.9, P = 0.025 with lake as the unit | Holds up, counted either way. Like LC50, it reflects the F/S clones. | D3 Lake test |
| D5 | Were all clones three generations in COMBO? | Yes, a minimum of three | L92, response 1.3 | Before the acute test: salted 13 to 16 days, reference 96 to 100 days. Three generations need about 33 days | No, not the salted-lake clones. It does not explain the LC50 pattern but may bear on the control deaths. | D5 Culture |
| D6 | Why is Fallon Lake not tolerant? | Probably salinized more recently | L192 | First year above 200 mg/L: Fallon 2003, Sibley 2012, Culver 2015, Tannery never | The reverse: it has been salty longest. It has no F/S clones. | D6 Fallon |
| - | Do the published numbers come out of the deposit? | - | Tables 2, 3, S4 | 21 of 21 checked figures match; all 40 LC50s refit to within 0.1 mg/L | The laboratory data and arithmetic are sound. | Reproduced |
| How to read this workbook |   |   |   |   |   |   |
| Yellow = my key results. Grey = the authors' figures. Pink = a published test that leaves lake out. LC50s are in the units the paper printed (which are NaCl) unless a heading says chloride; that keeps them comparable with the manuscript. |   |   |   |   |   |   |
| Sheets D1 to D6, EC10 and Reproduced are the working. Clones and R0 by clone are the tables they draw on. Grey tabs (d\_...) are unaltered copies of the deposited data. |   |   |   |   |   |   |
| Worked by formula: everything except the logistic LC50 refits, the EC10 curve parameters and limits, and the genotype codes, which were computed in Python and pasted as values. |   |   |   |   |   |   |
| Assumptions: a female with no day of death was alive at day 21 (deposit README); a female that died before her first clutch has R0 = 0; LC50 is analyzed as its natural log, as in the paper; with five clones in every lake, a test on lake means is the same as the mixed model with a random lake … |   |   |   |   |   |   |

**Sheet: D1 Clone type**

| D1. Tolerance follows clone type (Ldh), not the salt history of the lake |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LC50 as labeled in the paper (mg NaCl/L). The last column of the first table gives chloride. |   |   |   |   |   |   |
| LC50 by Ldh genotype and lake history |   |   |   |   |   |   |
| Ldh | Lake history | Clones | Geometric mean LC50 | Lowest | Highest | Geometric mean as chloride |
| F/F | reference | 18 | 2298.07 | 1901.1 | 2601.2 | 1394.02 |
| F/F | salted | 7 | 2294.21 | 2091.3 | 2547.3 | 1391.68 |
| F/S | reference | 2 | 3736.56 | 3421.7 | 4080.4 | 2266.62 |
| F/S | salted | 13 | 3728.92 | 3387.4 | 4157.2 | 2261.98 |
| Reading: the two clone types do not overlap (highest F/F is below lowest F/S), and within each type salted and reference lakes are the same. The published 1.30 ratio arises because 13 of 20 salted-lake clones are F/S against 2 of 20 reference clones. |   |   |   |   |   |   |
| Both factors in one model (ln LC50, least squares, 40 clones) |   |   |   |   |   |   |
| Term | Effect (ln) | SE | As a ratio | t (37 df) | P |   |
| Salted lake, given clone type | -0.0018 | 0.0305 | 0.9982 | -0.0582 | 0.9539 |   |
| F/S clone, given lake type | 0.4858 | 0.0315 | 1.6255 | 15.4136 | 0 |   |
| Adding lake as a random effect (run separately in Python) gives the same answer: salted-lake effect -0.004 (SE 0.040), F/S effect 0.490 (SE 0.035). |   |   |   |   |   |   |
| The four F/S genotypes and where they were found |   |   |   |   |   |   |
| Genotype code | Clones | Lakes | Number of lakes | Geometric mean LC50 | Seven microsatellites (Dpu6, 7, 30, 40, 45, 46, 122) |   |
| H1 | CUL-1, CUL-3, TAN-2, TAN-4, SIB-5, PIN-4 | Culver, Tannery, Sibley, Pintail | 4 | 3731.65 | 142/150 110/124 153/171 87/105 198/220 121/131 168/180 |   |
| H2 | CUL-2, CUL-5, SIB-1, SIB-3 | Culver, Sibley | 2 | 3711.47 | 142/158 110/118 149/171 87/99 198/220 119/137 168/190 |   |
| H3 | CUL-4, TAN-1, TAN-5, PIN-2 | Culver, Tannery, Pintail | 3 | 3680.81 | 142/150 108/118 153/163 87/105 202/220 121/131 168/184 |   |
| H4 | SIB-2 | Sibley | 1 | 4000.9 | 138/158 110/118 149/163 103/103 202/214 121/133 168/190 |   |
| Reading: 14 of the 15 F/S clones belong to three genotypes, each shared by two to four lakes with no surface connection. That is the spread of a few clones, not separate adaptation in each lake. The remaining 25 clones (F/F) are 25 different genotypes and none is shared between lakes. |   |   |   |   |   |   |
| Why these look like D. pulex x D. pulicaria hybrids |   |   |   |   |   |   |
| Evidence | F/S clones (15) | F/F clones (25) |   |   |   |   |
| Microsatellite loci heterozygous (mean of 7) | 6.9333 | 4.92 |   |   |   |   |
| Loci with exactly one allele that occurs only in F/S clones (mean of 7) | 6.9333 | 0 |   |   |   |   |
| Ldh S/S homozygotes found anywhere | none | none |   |   |   |   |
| Culture log: ephippia with no males | CUL-2, SIB-2, PIN-4 | none noted |   |   |   |   |
| Culture log: males present | none noted | FAL-2, QUA-5 |   |   |   |   |
| Reading: one parental set of alleles at every locus, no S/S offspring, and resting eggs made without males are what obligately asexual hybrids show. This is a strong inference, not a proof; it needs a mitochondrial marker, reference material and a breeding test. The split in LC50 by clone type does … |   |   |   |   |   |   |
| Reproduction at 1,000 (607 mg Cl/L) shows the same split |   |   |   |   |   |   |
| Ldh | Lake history | Clones | R0, breeders only | R0, all females |   |   |
| F/F | reference | 18 | 17.988 | 12.2111 |   |   |
| F/F | salted | 7 | 18.8262 | 14.7429 |   |   |
| F/S | reference | 2 | 31.5 | 18.9 |   |   |
| F/S | salted | 13 | 33.2885 | 21.9538 |   |   |

**Sheet: D2 Units**

| D2. The concentrations are sodium chloride, not chloride |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Two independent checks: the stock recipe in SI S1 and the conductance readings in the deposit. |   |   |   |   |   |   |   |
| Constants |   |   |   |   |   |   |   |
| Molar mass NaCl (g/mol) | 58.44 | standard value |   |   |   |   |   |
| Molar mass Cl (g/mol) | 35.45 | standard value |   |   |   |   |   |
| Chloride fraction of NaCl by mass | 0.6066 | multiply any reported concentration by this |   |   |   |   |   |
| EPA acute criterion (mg Cl/L) | 860 | manuscript L210 |   |   |   |   |   |
| EPA chronic criterion (mg Cl/L) | 230 | manuscript L209 |   |   |   |   |   |
| Chloride already in COMBO (mg Cl/L) | 18 | SI S1; not included in the reported values |   |   |   |   |   |
| Check 1. The recipe (SI S1 and Table S1) |   |   |   |   |   |   |   |
| NaCl in stock (g) | 500 |   |   |   |   |   |   |
| Stock volume (L) | 5 |   |   |   |   |   |   |
| Stock strength (mg NaCl per mL) | 100 |   |   |   |   |   |   |
| Treatment (labeled "mg Cl/L") | Stock added (mL/L) | NaCl delivered (mg/L) | Chloride delivered (mg/L) | Chloride incl. COMBO background |   |   |   |
| 250 | 2.5 | 250 | 151.651 | 169.651 |   |   |   |
| 500 | 5 | 500 | 303.303 | 321.303 |   |   |   |
| 1000 | 10 | 1000 | 606.605 | 624.605 |   |   |   |
| 1500 | 15 | 1500 | 909.908 | 927.908 |   |   |   |
| 2250 | 22.5 | 2250 | 1364.86 | 1382.86 |   |   |   |
| 3400 | 34 | 3400 | 2062.46 | 2080.46 |   |   |   |
| 5000 | 50 | 5000 | 3033.03 | 3051.03 |   |   |   |
| Reading: the NaCl delivered equals the label in every row, so the labels are NaCl. Chloride is 61% of what the paper says. |   |   |   |   |   |   |   |
| Check 2. The conductance (deposit, exposure\_QC) |   |   |   |   |   |   |   |
| Treatment | Measured conductance, mean of batches (µS/cm) | Expected if label is NaCl | Expected if label is chloride | Measured / expected, NaCl | Measured / expected, chloride | Molar conductivity used, NaCl reading | Molar conductivity used, chloride reading |
| 0 | 268.909 |   |   |   |   |   |   |
| 250 | 787.625 | 786.534 | 1112.35 | 1.0014 | 0.7081 | 121 | 119.6 |
| 500 | 1289 | 1287.05 | 1921.94 | 1.0015 | 0.6707 | 119 | 117.2 |
| 1000 | 2267 | 2260.7 | 3490.35 | 1.0028 | 0.6495 | 116.4 | 114.2 |
| 1500 | 3194.33 | 3210.39 | 5007.98 | 0.995 | 0.6378 | 114.6 | 112 |
| 2250 | 4604 | 4604.12 | 7231.53 | 1 | 0.6367 | 112.6 | 109.7 |
| 3400 | 6685.33 | 6680.27 | 10531.3 | 1.0008 | 0.6348 | 110.2 | 107 |
| 5000 | 9541 | 9492.04 | 15036.2 | 1.0052 | 0.6345 | 107.8 | 104.7 |
| Expected = control reading + mmol/L x molar conductivity of NaCl at 25 °C (S cm²/mol). Molar conductivities are standard handbook values for 0.0005 to 0.1 mol/L, interpolated on the square root of concentration; the top chloride-reading value (0.14 mol/L) is a slight extrapolation. Reading: every … |   |   |   |   |   |   |   |
| What the conversion does to the paper's conclusions |   |   |   |   |   |   |   |
| Quantity | As reported | As chloride (mg Cl/L) | Criterion (mg Cl/L) | As chloride / criterion | Comment |   |   |
| LC50, salted-lake clones (geometric mean) | 3145.94 | 1908.34 | 860 | 2.219 | Above the acute criterion |   |   |
| LC50, reference clones (geometric mean) | 2412.54 | 1463.46 | 860 | 1.7017 | Matches the published 1,470 for D. pulex that L178-183 tries to explain away |   |   |
| Lowest clone LC50 | 1901.1 | 1153.22 | 860 | 1.3409 | L214 says every clone is more than twice the criterion |   |   |
| Highest clone LC50 | 4157.2 | 2521.78 | 860 | 2.9323 |   |   |   |
| EC10 for R0, reference clones | 286.588 | 173.845 | 230 | 0.7559 | BELOW the chronic criterion; the paper says above |   |   |
| lower 95% limit | 235.096 | 142.611 | 230 | 0.62 |   |   |   |
| upper 95% limit | 338.088 | 205.086 | 230 | 0.8917 | Upper limit is also below 230 |   |   |
| EC10 for R0, salted-lake clones | 306.359 | 185.839 | 230 | 0.808 | BELOW the chronic criterion |   |   |
| lower 95% limit | 215.733 | 130.865 | 230 | 0.569 |   |   |   |
| upper 95% limit | 396.978 | 240.809 | 230 | 1.047 |   |   |   |
| Clones with LC50 more than twice the acute criterion |   | 15 |   |   | of 40, against "all 40" at L214; they are the 15 F/S clones |   |   |
| Adding the 18 mg/L already in COMBO raises each chloride figure by 18 and does not change which side of the criterion either EC10 falls on (192 and 204). |   |   |   |   |   |   |   |

**Sheet: D3 Lake test**

| D3. Salt history tested with the lake as the unit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Four lakes per type. The test of lake type has 1 and 6 degrees of freedom; the paper reports 1 and 38. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ln LC50: lake means and the two geometric means |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lake | Type | Clones | Mean ln LC50 | Geometric mean LC50 (as labeled) | Lake chloride 2020-24 (mg/L) |   |   | Type | Mean of lake means (ln) | Geometric mean LC50 | As chloride |   |   |   |   |
| Culver | salted | 5 | 8.1938 | 3618.47 | 213.22 |   |   | salted | 8.0539 | 3145.94 | 1908.34 |   |   |   |   |
| Tannery | salted | 5 | 8.1325 | 3403.43 | 177.175 |   |   | reference | 7.7884 | 2412.54 | 1463.46 |   |   |   |   |
| Sibley | salted | 5 | 8.1597 | 3497.13 | 230.92 |   |   |   |   |   |   |   |   |   |   |
| Fallon | salted | 5 | 7.7294 | 2274.29 | 263.34 |   |   |   |   |   |   |   |   |   |   |
| Quarry Hollow | reference | 5 | 7.8188 | 2487 | 9.3 |   |   |   |   |   |   |   |   |   |   |
| Pintail | reference | 5 | 7.9173 | 2744.47 | 32.12 |   |   |   |   |   |   |   |   |   |   |
| Wescott | reference | 5 | 7.7481 | 2317.09 | 13.725 |   |   |   |   |   |   |   |   |   |   |
| Deacon | reference | 5 | 7.6695 | 2142.01 | 22.55 |   |   |   |   |   |   |   |   |   |   |
| Analysis of variance for ln LC50 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | SS | df | MS | F | P | Note |   |   |   |   |   |   |   |   |   |
| Lake type | 0.7045 | 1 | 0.7045 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lake within type | 0.8778 | 6 | 0.1463 | 5.4786 | 0.0005 | Lakes of the same type differ strongly, so they cannot be ignored |   |   |   |   |   |   |   |   |   |
| Clone within lake | 0.8545 | 32 | 0.0267 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lake type tested against lakes (correct) |   | 1, 6 |   | 4.816 | 0.0706 | What a mixed model with lake as a random intercept gives for this balanced design |   |   |   |   |   |   |   |   |   |
| Lake type tested against clones (lake ignored) |   | 1, 38 |   | 15.4554 | 0.0003 | Matches the published F = 15.45 (mine is 15.455): lake was not in the reported test |   |   |   |   |   |   |   |   |   |
| Between-lake variance component | 0.0239 |   |   |   |   | Above zero, so software would not have dropped lake and returned 38 df |   |   |   |   |   |   |   |   |   |
| Ratio salted/reference | 1.304 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% limits, lake as unit | 0.9699 | 1.7531 |   |   |   | Published 1.14 to 1.49; with lake as unit the interval includes 1 |   |   |   |   |   |   |   |   |   |
| Life-table traits, same two tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trait | Treatment (as labeled) | Females counted | Culver | Tannery | Sibley | Fallon | Quarry Hollow | Pintail | Wescott | Deacon | Salted mean | Reference mean | Difference | F (1, 6) | P, lake as unit |
| R0 (neonates/female) | 0 | breeders only (as published) | 53.9467 | 53.7033 | 60.58 | 63.2533 | 60.4 | 57.1133 | 57.76 | 53.4 | 57.8708 | 57.1683 | 0.7025 | 0.063 | 0.8103 |
| R0 (neonates/female) | 250 | breeders only (as published) | 56.8667 | 56.2767 | 53.53 | 57.68 | 52.8 | 50.3467 | 53.68 | 55.5833 | 56.0883 | 53.1025 | 2.9858 | 4.4774 | 0.0787 |
| R0 (neonates/female) | 500 | breeders only (as published) | 48.76 | 43.0967 | 45.07 | 40.46 | 41.81 | 39.49 | 38.56 | 43.35 | 44.3467 | 40.8025 | 3.5442 | 2.9599 | 0.1361 |
| R0 (neonates/female) | 1000 | breeders only (as published) | 34.7 | 30.05 | 29.55 | 18.6067 | 17.5667 | 22.91 | 17.88 | 19 | 28.2267 | 19.3392 | 8.8875 | 6.012 | 0.0497 |
| R0 (neonates/female) | 0 | ALL FEMALES | 38 | 39.44 | 41.92 | 58.32 | 60.4 | 50.56 | 57.76 | 53.4 | 44.42 | 55.53 | -11.11 | 4.58 | 0.0761 |
| R0 (neonates/female) | 250 | ALL FEMALES | 52.44 | 42.08 | 40.8 | 57.68 | 50.76 | 42.2 | 49.16 | 44.36 | 48.25 | 46.62 | 1.63 | 0.1284 | 0.7324 |
| R0 (neonates/female) | 500 | ALL FEMALES | 31.04 | 32.56 | 36.16 | 37 | 33.4 | 32.52 | 34.24 | 39.72 | 34.19 | 34.97 | -0.78 | 0.1306 | 0.7302 |
| R0 (neonates/female) | 1000 | ALL FEMALES | 20.96 | 20.2 | 22.12 | 14.44 | 11.4 | 16.52 | 13.48 | 10.12 | 19.43 | 12.88 | 6.55 | 8.8024 | 0.0251 |
| Age at first clutch (d) | 0 | breeders only (as published) | 8.79 | 9.1167 | 8.69 | 8.9867 | 8.84 | 9.0267 | 9 | 9.16 | 8.8958 | 9.0067 | -0.1108 | 0.9081 | 0.3774 |
| Reading: the advantage at 1,000 is the one result that holds with lakes as the unit, counted either way. The difference at 500 does not. Where the between-lake variance is zero (R0 breeders at 250, R0 all females at 500, age at first clutch), software may itself return 38 df, so those published … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Regression of ln LC50 on lake chloride (Figure 3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | n | Slope per mg/L | r² | F | P |   |   |   |   |   |   |   |   |   |   |
| Eight lakes (correct) | 8 | 0.0011 | 0.3062 | 2.6478 | 0.1548 |   |   |   |   |   |   |   |   |   |   |
| Forty clones (as published: 0.20, 9.4, 0.004) | 40 | 0.0011 | 0.1988 | 9.4299 | 0.0039 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: D4 Cost**

| D4. The "no cost" result depends on leaving out the females that died |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| R0 is a lifetime count over all females started. The paper drops those that died before a first clutch (Table 3, note a). |   |   |   |   |   |   |
| Control treatment (no added salt), by lake |   |   |   |   |   |   |
| Lake | Type | Females started | Died before first clutch | % died | R0, breeders only | R0, all females |
| Culver | salted | 25 | 8 | 0.32 | 53.9467 | 38 |
| Tannery | salted | 25 | 7 | 0.28 | 53.7033 | 39.44 |
| Sibley | salted | 25 | 8 | 0.32 | 60.58 | 41.92 |
| Fallon | salted | 25 | 2 | 0.08 | 63.2533 | 58.32 |
| Quarry Hollow | reference | 25 | 0 | 0 | 60.4 | 60.4 |
| Pintail | reference | 25 | 3 | 0.12 | 57.1133 | 50.56 |
| Wescott | reference | 25 | 0 | 0 | 57.76 | 57.76 |
| Deacon | reference | 25 | 0 | 0 | 53.4 | 53.4 |
| All salted |   | 100 | 25 | 0.25 | 57.8708 | 44.42 |
| All reference |   | 100 | 3 | 0.03 | 57.1683 | 55.53 |
| Salted relative to reference |   |   |   |   | 0.0123 | -0.2001 |
| P, lake as unit (1, 6 df) |   |   |   | 0.0146 | 0.8103 | 0.0761 |
| Reading: the early deaths differ clearly between lake types. The fall in R0 is large but, with four lakes a side, P is about 0.08. So the data contradict "no cost" without proving a cost. |   |   |   |   |   |   |
| All treatments: females that died before a first clutch |   |   |   |   |   |   |
| Group | Treatment | Females started | Died before first clutch | % died | R0, breeders only | R0, all females |
| salted | 0 | 100 | 25 | 0.25 | 57.8708 | 44.42 |
| salted | 250 | 100 | 14 | 0.14 | 56.0883 | 48.25 |
| salted | 500 | 100 | 22 | 0.22 | 44.3467 | 34.19 |
| salted | 1000 | 100 | 29 | 0.29 | 28.2267 | 19.43 |
| reference | 0 | 100 | 3 | 0.03 | 57.1683 | 55.53 |
| reference | 250 | 100 | 12 | 0.12 | 53.1025 | 46.62 |
| reference | 500 | 100 | 15 | 0.15 | 40.8025 | 34.97 |
| reference | 1000 | 100 | 32 | 0.32 | 19.3392 | 12.88 |
| Total excluded |   |   | 152 | (paper: 152 of 800) |   |   |
| Control treatment by clone type and history: whose females died? |   |   |   |   |   |   |
| Ldh | Lake history | Females started | Died before first clutch | % died | Days in COMBO before life table |   |
| F/F | reference | 90 | 2 | 0.0222 | 110-114 |   |
| F/F | salted | 35 | 2 | 0.0571 | 27-30 |   |
| F/S | reference | 10 | 1 | 0.1 | 110-112 (Pintail only) |   |
| F/S | salted | 65 | 23 | 0.3538 | 27-30 |   |
| Reading: the deaths are concentrated in F/S clones from salted lakes. That could be a cost carried by these clones, an after-effect of their late move from hard lake water to soft COMBO (D5), or both. The F/F salted clones moved just as late and did not die, which points to the clones; the F/S … |   |   |   |   |   |   |

**Sheet: D5 Culture**

| D5. Salted-lake clones were not kept three generations in COMBO |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the culture log. Methods L92-95 and the response to comment 1.3 say at least three generations for all clones. |   |   |   |   |   |   |   |
| Lake | Type | Moved to COMBO, first | Moved to COMBO, last | Days to acute test, min | Days to acute test, max | Days to life table, min | Days to life table, max |
| Culver | salted | 2025-01-13 | 2025-01-14 | 13 | 16 | 27 | 30 |
| Tannery | salted | 2025-01-13 | 2025-01-14 | 13 | 16 | 27 | 30 |
| Sibley | salted | 2025-01-13 | 2025-01-14 | 14 | 16 | 28 | 30 |
| Fallon | salted | 2025-01-13 | 2025-01-14 | 13 | 16 | 27 | 30 |
| Quarry Hollow | reference | 2024-10-21 | 2024-10-21 | 98 | 100 | 112 | 114 |
| Pintail | reference | 2024-10-23 | 2024-10-23 | 96 | 98 | 110 | 112 |
| Wescott | reference | 2024-10-21 | 2024-10-21 | 98 | 100 | 112 | 114 |
| Deacon | reference | 2024-10-22 | 2024-10-22 | 97 | 99 | 111 | 113 |
| How many generations is that? |   |   |   |   |   |   |   |
| Age at first clutch in COMBO, control (d) | 8.9512 | deposit, all clones |   |   |   |   |   |
| Days between clutches | 3 | up to five clutches fit in 21 d after a first at about 9 d |   |   |   |   |   |
| Age at third clutch (d) | 14.9512 | test animals came from third to fifth broods (L96-97) |   |   |   |   |   |
| Least time for three generations (d) | 32.8537 | first broods used for the first two generations, third brood for the test animals |   |   |   |   |   |
| Longest time any salted-lake clone had before the acute test (d) | 16 |   |   |   |   |   |   |
| Longest time any salted-lake clone had before the life table (d) | 30 |   |   |   |   |   |   |
| Shortest time any reference clone had before the acute test (d) | 96 |   |   |   |   |   |   |
| Reading: the salted-lake animals in the acute test were at most one generation from lake water; those in the life table about two. Reference animals had ample time. Culture history is therefore fully confounded with lake type. |   |   |   |   |   |   |   |
| Does culture time explain the tolerance? No. |   |   |   |   |   |   |   |
| Clones | Ldh | Days in COMBO before acute test | Geometric mean LC50 (as labeled) |   |   |   |   |
| Pintail PIN-2, PIN-4 | F/S | 96-98 | 3736.56 |   |   |   |   |
| Fallon, all five | F/F | 13-16 | 2274.29 |   |   |   |   |
| Reading: long-cultured F/S clones are tolerant, recently moved F/F clones are not. The statement in the Methods is wrong and must be corrected, but it does not account for the LC50 pattern. It may bear on the control deaths (D4). |   |   |   |   |   |   |   |

**Sheet: D6 Fallon**

| D6. Fallon Lake was salted first, not last |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Summer mean chloride (mg/L) from the deposit. L192-194 suggest Fallon was salinized more recently than the others. |   |   |   |   |   |   |   |   |   |
| Year | Culver | Tannery | Sibley | Fallon | First year above | Culver | Tannery | Sibley | Fallon |
| 1994 | 42.9 | 35.1 | 49.6 | 100.6 | 100 | 2005 | 2010 | 2005 | 1994 |
| 1995 | 51 | 35.5 | 56.3 | 103.8 | 150 | 2009 | 2014 | 2008 | 2000 |
| 1996 | 47.6 | 38.6 |   | 120.8 | 200 | 2015 | never | 2012 | 2003 |
| 1997 | 48.9 | 41.4 | 53.5 | 123.3 |   |   |   |   |   |
| 1998 | 56.4 | 40.4 | 54.1 | 144.2 | Reading: Fallon was already at 100 mg/L in 1994 and passed 200 mg/L in 2003, nine years before any other lake. Yet its clones are no more tolerant than reference clones, and none of them is F/S. The monitoring starts in 1994, so the true start of salting is unknown for all four lakes. |   |   |   |   |
| 1999 |   | 41.1 | 62.5 | 143.4 |   |   |   |   |   |
| 2000 | 62 | 41.2 | 59.1 | 170.8 |   |   |   |   |   |
| 2001 | 64.9 | 47.8 | 68.9 | 192.9 |   |   |   |   |   |
| 2002 | 81 | 48.5 | 71.3 | 184.7 |   |   |   |   |   |
| 2003 | 86.9 | 46.7 |   | 206.7 |   |   |   |   |   |
| 2004 | 99.1 | 53.8 | 86.8 | 230 |   |   |   |   |   |
| 2005 | 116.3 | 63.2 | 102.7 | 243.1 |   |   |   |   |   |
| 2006 | 125.3 | 65.6 | 114.8 | 238.2 |   |   |   |   |   |
| 2007 | 149.8 | 81.7 | 126 | 251.6 |   |   |   |   |   |
| 2008 | 141.5 | 92.4 | 151.8 | 242.1 |   |   |   |   |   |
| 2009 | 177.7 | 95.9 | 163.5 | 249.2 |   |   |   |   |   |
| 2010 | 161.7 | 108.8 | 184 | 270.1 |   |   |   |   |   |
| 2011 | 196.5 | 118.4 | 190.4 | 259.8 |   |   |   |   |   |
| 2012 | 183.4 | 127.4 | 202.7 | 260.4 |   |   |   |   |   |
| 2013 | 196.5 | 143 | 207.9 | 268.1 |   |   |   |   |   |
| 2014 | 199.4 | 156.9 | 215.3 | 262.9 |   |   |   |   |   |
| 2015 | 212.3 | 167 | 215.8 | 272.6 |   |   |   |   |   |
| 2016 | 213.6 | 156.5 | 228.2 | 255.5 |   |   |   |   |   |
| 2017 | 212.2 | 158.9 | 237.7 | 259.1 |   |   |   |   |   |
| 2018 | 212.9 | 163 | 237.9 | 242.2 |   |   |   |   |   |
| 2019 | 213 | 172.4 | 252.5 | 272.6 |   |   |   |   |   |
| 2020 | 209.5 |   | 221.8 | 252.3 |   |   |   |   |   |
| 2021 | 217.7 | 183 | 238.9 | 273.2 |   |   |   |   |   |
| 2022 | 214.7 | 177.9 | 219.8 | 255.4 |   |   |   |   |   |
| 2023 | 216.5 | 184.4 | 220.4 | 276.6 |   |   |   |   |   |
| 2024 | 207.7 | 163.4 | 253.7 | 259.2 |   |   |   |   |   |

**Sheet: EC10**

| EC10 for reproduction, refitted |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0 = upper / (1 + (x / EC50)^slope), least squares on 80 clone means per group, delta-method limits (L122-125; SI S5). Fitted in Python; EC10 is recalculated here from the parameters. |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Females counted | Upper limit | EC50 | Slope | EC10 (as labeled) | 95% low | 95% high | EC10 as chloride (mg Cl/L) | 95% low | 95% high | Below 230? | Published EC10 (as labeled) |
| reference clones | breeders only | 57.2499 | 745.074 | 2.2997 | 286.588 | 235.096 | 338.088 | 173.845 | 142.611 | 205.086 | yes | 287 (235-338) |
| salted clones | breeders only | 58.6101 | 949.18 | 1.943 | 306.359 | 215.733 | 396.978 | 185.839 | 130.865 | 240.809 | yes | 306 (216-397) |
| reference clones | all females | 54.7461 | 613.882 | 2.2319 | 229.371 | 165.929 | 292.822 | 139.137 | 100.653 | 177.627 | yes | n/a |
| salted clones | all females | 46.7321 | 843.257 | 2.4045 | 338.145 | 157.806 | 518.491 | 205.12 | 95.726 | 314.519 | yes | n/a |
| Reading: the published fits reproduce exactly. As chloride, all four EC10 estimates fall below the EPA chronic criterion of 230 mg/L. Counting all females lowers the reference estimate further and widens the salted-lake limits so much that its EC10 is poorly known. These fits treat clones as … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Reproduced**

| Do the published numbers come out of the deposit? |   |   |   |   |
|---|---|---|---|---|
| Yes. The arithmetic is sound; the problems are the units, the error term, the exclusions and the interpretation. |   |   |   |   |
| Result | Where | Published | My run | Match |
| Control immobilized, salted (%) | L143, Table 2 | 2 | 2 | yes |
| Control immobilized, reference (%) | L143, Table 2 | 2 | 2 | yes |
| Largest gap, 40 refitted LC50s against deposited | Table S4 | 0 | 0.05 | yes |
| LC50 geometric mean, salted | Table 2 | 3146 | 3145.94 | yes |
| LC50 geometric mean, reference | Table 2 | 2413 | 2412.54 | yes |
| Ratio | Table 2 | 1.3 | 1.304 | yes |
| F for lake type, LC50 (lake ignored) | Table 2 | 15.45 | 15.4554 | yes |
| r² of Figure 3, 40 clones | L154 | 0.2 | 0.1988 | yes |
| R0 at 0, salted (breeders only) | Table 3 | 57.9 | 57.8708 | yes |
| R0 at 0, reference (breeders only) | Table 3 | 57.2 | 57.1683 | yes |
| R0 at 250, salted (breeders only) | Table 3 | 56.1 | 56.0883 | yes |
| R0 at 250, reference (breeders only) | Table 3 | 53.1 | 53.1025 | yes |
| R0 at 500, salted (breeders only) | Table 3 | 44.3 | 44.3467 | yes |
| R0 at 500, reference (breeders only) | Table 3 | 40.8 | 40.8025 | yes |
| R0 at 1,000, salted (breeders only) | Table 3 | 28.2 | 28.2267 | yes |
| R0 at 1,000, reference (breeders only) | Table 3 | 19.3 | 19.3392 | yes |
| Age at first reproduction, salted (d) | Table 3 | 8.9 | 8.8958 | yes |
| Age at first reproduction, reference (d) | Table 3 | 9.01 | 9.0067 | yes |
| Females excluded from R0 | Table 3, note a | 152 | 152 | yes |
| EC10, reference | L165 | 287 | 286.588 | yes |
| EC10, salted | L166 | 306 | 306.359 | yes |

**Sheet: Clones**

| Working table: one row per clone |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deposited LC50s, my refits, and everything else known about each clone. Other sheets read from here. LC50 units are as deposited (mg NaCl/L, see D2) unless marked chloride. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clone | Lake | History | Ldh | Genotype code | LC50 deposited | ln LC50 | LC50 my refit | Refit minus deposited | LC50 as chloride (mg Cl/L) | Multiple of EPA acute criterion | Days in COMBO before acute test | Days in COMBO before life table | Loci (of 7) with one allele seen only in F/S clones | Loci (of 7) heterozygous | Salted = 1 |
| CUL-1 | CUL | salted | F/S | H1 | 3531.3 | 8.1694 | 3531.32 | 0.02 | 2142.1 | 2.4908 | 14 | 28 | 7 | 7 | 1 |
| CUL-2 | CUL | salted | F/S | H2 | 3727.4 | 8.2235 | 3727.35 | -0.05 | 2261.06 | 2.6291 | 15 | 30 | 7 | 7 | 1 |
| CUL-3 | CUL | salted | F/S | H1 | 3924.9 | 8.2751 | 3924.94 | 0.04 | 2380.86 | 2.7684 | 16 | 29 | 7 | 7 | 1 |
| CUL-4 | CUL | salted | F/S | H3 | 3387.4 | 8.1278 | 3387.43 | 0.03 | 2054.81 | 2.3893 | 13 | 27 | 7 | 7 | 1 |
| CUL-5 | CUL | salted | F/S | H2 | 3544.8 | 8.1732 | 3544.79 | -0.01 | 2150.29 | 2.5003 | 14 | 29 | 7 | 7 | 1 |
| TAN-1 | TAN | salted | F/S | H3 | 3467.4 | 8.1512 | 3467.38 | -0.02 | 2103.34 | 2.4457 | 16 | 29 | 7 | 7 | 1 |
| TAN-2 | TAN | salted | F/S | H1 | 3672.1 | 8.2085 | 3672.15 | 0.05 | 2227.51 | 2.5901 | 14 | 28 | 7 | 7 | 1 |
| TAN-3 | TAN | salted | F/F | P1 | 2252.5 | 7.7198 | 2252.49 | -0.01 | 1366.38 | 1.5888 | 15 | 30 | 0 | 4 | 1 |
| TAN-4 | TAN | salted | F/S | H1 | 4157.2 | 8.3326 | 4157.16 | -0.04 | 2521.78 | 2.9323 | 15 | 28 | 7 | 7 | 1 |
| TAN-5 | TAN | salted | F/S | H3 | 3830 | 8.2506 | 3829.99 | -0.01 | 2323.3 | 2.7015 | 13 | 27 | 7 | 7 | 1 |
| SIB-1 | SIB | salted | F/S | H2 | 4088.3 | 8.3159 | 4088.3 | 0 | 2479.98 | 2.8837 | 15 | 30 | 7 | 7 | 1 |
| SIB-2 | SIB | salted | F/S | H4 | 4000.9 | 8.2943 | 4000.93 | 0.03 | 2426.97 | 2.8221 | 16 | 29 | 6 | 6 | 1 |
| SIB-3 | SIB | salted | F/S | H2 | 3512.7 | 8.1641 | 3512.72 | 0.02 | 2130.82 | 2.4777 | 14 | 28 | 7 | 7 | 1 |
| SIB-4 | SIB | salted | F/F | P2 | 2440.8 | 7.8001 | 2440.81 | 0.01 | 1480.6 | 1.7216 | 14 | 29 | 0 | 5 | 1 |
| SIB-5 | SIB | salted | F/S | H1 | 3729.8 | 8.2241 | 3729.81 | 0.01 | 2262.52 | 2.6308 | 15 | 28 | 7 | 7 | 1 |
| FAL-1 | FAL | salted | F/F | P3 | 2091.3 | 7.6455 | 2091.28 | -0.02 | 1268.59 | 1.4751 | 14 | 28 | 0 | 3 | 1 |
| FAL-2 | FAL | salted | F/F | P4 | 2394.8 | 7.7811 | 2394.77 | -0.03 | 1452.7 | 1.6892 | 15 | 30 | 0 | 7 | 1 |
| FAL-3 | FAL | salted | F/F | P5 | 2117.4 | 7.6579 | 2117.37 | -0.03 | 1284.43 | 1.4935 | 16 | 29 | 0 | 5 | 1 |
| FAL-4 | FAL | salted | F/F | P6 | 2547.3 | 7.8428 | 2547.28 | -0.02 | 1545.21 | 1.7968 | 13 | 27 | 0 | 4 | 1 |
| FAL-5 | FAL | salted | F/F | P7 | 2252.5 | 7.7198 | 2252.49 | -0.01 | 1366.38 | 1.5888 | 14 | 29 | 0 | 4 | 1 |
| QUA-1 | QUA | reference | F/F | P8 | 2252.4 | 7.7198 | 2252.43 | 0.03 | 1366.32 | 1.5887 | 100 | 113 | 0 | 5 | 0 |
| QUA-2 | QUA | reference | F/F | P9 | 2601.2 | 7.8637 | 2601.21 | 0.01 | 1577.9 | 1.8348 | 98 | 112 | 0 | 5 | 0 |
| QUA-3 | QUA | reference | F/F | P10 | 2500.6 | 7.8243 | 2500.6 | 0 | 1516.88 | 1.7638 | 99 | 114 | 0 | 5 | 0 |
| QUA-4 | QUA | reference | F/F | P11 | 2500.8 | 7.8244 | 2500.77 | -0.03 | 1517 | 1.764 | 100 | 113 | 0 | 7 | 0 |
| QUA-5 | QUA | reference | F/F | P12 | 2596.8 | 7.862 | 2596.84 | 0.04 | 1575.23 | 1.8317 | 98 | 112 | 0 | 3 | 0 |
| PIN-1 | PIN | reference | F/F | P13 | 2024.5 | 7.6131 | 2024.51 | 0.01 | 1228.07 | 1.428 | 97 | 112 | 0 | 5 | 0 |
| PIN-2 | PIN | reference | F/S | H3 | 4080.4 | 8.314 | 4080.43 | 0.03 | 2475.19 | 2.8781 | 98 | 111 | 7 | 7 | 0 |
| PIN-3 | PIN | reference | F/F | P14 | 2346.4 | 7.7606 | 2346.39 | -0.01 | 1423.34 | 1.655 | 96 | 110 | 0 | 5 | 0 |
| PIN-4 | PIN | reference | F/S | H1 | 3421.7 | 8.1379 | 3421.68 | -0.02 | 2075.62 | 2.4135 | 97 | 112 | 7 | 7 | 0 |
| PIN-5 | PIN | reference | F/F | P15 | 2347.6 | 7.7611 | 2347.62 | 0.02 | 1424.07 | 1.6559 | 98 | 111 | 0 | 6 | 0 |
| WES-1 | WES | reference | F/F | P16 | 2252.3 | 7.7197 | 2252.29 | -0.01 | 1366.26 | 1.5887 | 98 | 112 | 0 | 5 | 0 |
| WES-2 | WES | reference | F/F | P17 | 2162.9 | 7.6792 | 2162.92 | 0.02 | 1312.03 | 1.5256 | 99 | 114 | 0 | 3 | 0 |
| WES-3 | WES | reference | F/F | P18 | 2346.3 | 7.7606 | 2346.33 | 0.03 | 1423.28 | 1.655 | 100 | 113 | 0 | 6 | 0 |
| WES-4 | WES | reference | F/F | P19 | 2541.4 | 7.8405 | 2541.36 | -0.04 | 1541.63 | 1.7926 | 98 | 112 | 0 | 6 | 0 |
| WES-5 | WES | reference | F/F | P20 | 2299.3 | 7.7404 | 2299.32 | 0.02 | 1394.77 | 1.6218 | 99 | 114 | 0 | 4 | 0 |
| DEA-1 | DEA | reference | F/F | P21 | 2252.5 | 7.7198 | 2252.47 | -0.03 | 1366.38 | 1.5888 | 99 | 112 | 0 | 7 | 0 |
| DEA-2 | DEA | reference | F/F | P22 | 2298 | 7.7398 | 2297.96 | -0.04 | 1393.98 | 1.6209 | 97 | 111 | 0 | 4 | 0 |
| DEA-3 | DEA | reference | F/F | P23 | 2299 | 7.7402 | 2298.96 | -0.04 | 1394.59 | 1.6216 | 98 | 113 | 0 | 7 | 0 |
| DEA-4 | DEA | reference | F/F | P24 | 1993.2 | 7.5975 | 1993.25 | 0.05 | 1209.09 | 1.4059 | 99 | 112 | 0 | 4 | 0 |
| DEA-5 | DEA | reference | F/F | P25 | 1901.1 | 7.5502 | 1901.11 | 0.01 | 1153.22 | 1.3409 | 97 | 111 | 0 | 4 | 0 |
| Shaded rows: the 15 Ldh F/S clones. Genotype codes are mine: H1 to H4 are the four F/S multilocus genotypes, P1 to P25 the F/F ones. LC50 refit: two-parameter logistic regression on log10 concentration, controls excluded, four beakers pooled (the method at L112-115), run in Python. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: R0 by clone**

| Working table: reproduction by clone and treatment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted live from d\_life. "Breeders only" is the authors' calculation; "all females" counts a female that died before her first clutch as zero. |   |   |   |   |   |   |   |   |   |
| Clone | Lake | History | Ldh | Treatment (as labeled) | Females started | Died before first clutch | R0, breeders only | R0, all females | Age at first clutch (d) |
| CUL-1 | CUL | salted | F/S | 0 | 5 | 2 | 48 | 28.8 | 8.6667 |
| CUL-2 | CUL | salted | F/S | 0 | 5 | 1 | 61.5 | 49.2 | 8.75 |
| CUL-3 | CUL | salted | F/S | 0 | 5 | 0 | 61.4 | 61.4 | 9.2 |
| CUL-4 | CUL | salted | F/S | 0 | 5 | 3 | 43.5 | 17.4 | 8 |
| CUL-5 | CUL | salted | F/S | 0 | 5 | 2 | 55.3333 | 33.2 | 9.3333 |
| TAN-1 | TAN | salted | F/S | 0 | 5 | 1 | 55.5 | 44.4 | 8.5 |
| TAN-2 | TAN | salted | F/S | 0 | 5 | 3 | 49 | 19.6 | 9.5 |
| TAN-3 | TAN | salted | F/F | 0 | 5 | 0 | 58.6 | 58.6 | 9 |
| TAN-4 | TAN | salted | F/S | 0 | 5 | 1 | 56.75 | 45.4 | 9.25 |
| TAN-5 | TAN | salted | F/S | 0 | 5 | 2 | 48.6667 | 29.2 | 9.3333 |
| SIB-1 | SIB | salted | F/S | 0 | 5 | 1 | 57.25 | 45.8 | 9 |
| SIB-2 | SIB | salted | F/S | 0 | 5 | 3 | 55.5 | 22.2 | 8.5 |
| SIB-3 | SIB | salted | F/S | 0 | 5 | 3 | 62 | 24.8 | 8.5 |
| SIB-4 | SIB | salted | F/F | 0 | 5 | 0 | 71.4 | 71.4 | 8.2 |
| SIB-5 | SIB | salted | F/S | 0 | 5 | 1 | 56.75 | 45.4 | 9.25 |
| FAL-1 | FAL | salted | F/F | 0 | 5 | 0 | 55.2 | 55.2 | 9.2 |
| FAL-2 | FAL | salted | F/F | 0 | 5 | 0 | 60.4 | 60.4 | 9 |
| FAL-3 | FAL | salted | F/F | 0 | 5 | 0 | 73.2 | 73.2 | 9.2 |
| FAL-4 | FAL | salted | F/F | 0 | 5 | 2 | 61.6667 | 37 | 9.3333 |
| FAL-5 | FAL | salted | F/F | 0 | 5 | 0 | 65.8 | 65.8 | 8.2 |
| QUA-1 | QUA | reference | F/F | 0 | 5 | 0 | 73.6 | 73.6 | 8.6 |
| QUA-2 | QUA | reference | F/F | 0 | 5 | 0 | 60.4 | 60.4 | 8.6 |
| QUA-3 | QUA | reference | F/F | 0 | 5 | 0 | 63 | 63 | 9 |
| QUA-4 | QUA | reference | F/F | 0 | 5 | 0 | 51.6 | 51.6 | 8.8 |
| QUA-5 | QUA | reference | F/F | 0 | 5 | 0 | 53.4 | 53.4 | 9.2 |
| PIN-1 | PIN | reference | F/F | 0 | 5 | 2 | 53.6667 | 32.2 | 9.3333 |
| PIN-2 | PIN | reference | F/S | 0 | 5 | 1 | 56.5 | 45.2 | 9 |
| PIN-3 | PIN | reference | F/F | 0 | 5 | 0 | 58 | 58 | 9.2 |
| PIN-4 | PIN | reference | F/S | 0 | 5 | 0 | 58.4 | 58.4 | 9 |
| PIN-5 | PIN | reference | F/F | 0 | 5 | 0 | 59 | 59 | 8.6 |
| WES-1 | WES | reference | F/F | 0 | 5 | 0 | 54 | 54 | 9.6 |
| WES-2 | WES | reference | F/F | 0 | 5 | 0 | 57.4 | 57.4 | 8.8 |
| WES-3 | WES | reference | F/F | 0 | 5 | 0 | 63.8 | 63.8 | 8.8 |
| WES-4 | WES | reference | F/F | 0 | 5 | 0 | 51 | 51 | 9 |
| WES-5 | WES | reference | F/F | 0 | 5 | 0 | 62.6 | 62.6 | 8.8 |
| DEA-1 | DEA | reference | F/F | 0 | 5 | 0 | 60.2 | 60.2 | 8.6 |
| DEA-2 | DEA | reference | F/F | 0 | 5 | 0 | 55.4 | 55.4 | 9.4 |
| DEA-3 | DEA | reference | F/F | 0 | 5 | 0 | 55.2 | 55.2 | 9.4 |
| DEA-4 | DEA | reference | F/F | 0 | 5 | 0 | 47.2 | 47.2 | 9 |
| DEA-5 | DEA | reference | F/F | 0 | 5 | 0 | 49 | 49 | 9.4 |
| CUL-1 | CUL | salted | F/S | 250 | 5 | 0 | 56.6 | 56.6 | 9.2 |
| CUL-2 | CUL | salted | F/S | 250 | 5 | 0 | 53.8 | 53.8 | 8.8 |
| CUL-3 | CUL | salted | F/S | 250 | 5 | 0 | 57.6 | 57.6 | 9 |
| CUL-4 | CUL | salted | F/S | 250 | 5 | 0 | 61 | 61 | 8.8 |
| CUL-5 | CUL | salted | F/S | 250 | 5 | 2 | 55.3333 | 33.2 | 8.6667 |
| TAN-1 | TAN | salted | F/S | 250 | 5 | 0 | 48.2 | 48.2 | 9 |
| TAN-2 | TAN | salted | F/S | 250 | 5 | 3 | 57.5 | 23 | 9 |
| TAN-3 | TAN | salted | F/F | 250 | 5 | 0 | 57.6 | 57.6 | 8.6 |
| TAN-4 | TAN | salted | F/S | 250 | 5 | 1 | 53.75 | 43 | 9 |
| TAN-5 | TAN | salted | F/S | 250 | 5 | 2 | 64.3333 | 38.6 | 9 |
| SIB-1 | SIB | salted | F/S | 250 | 5 | 1 | 59.75 | 47.8 | 8.5 |
| SIB-2 | SIB | salted | F/S | 250 | 5 | 3 | 52.5 | 21 | 9 |
| SIB-3 | SIB | salted | F/S | 250 | 5 | 1 | 47.25 | 37.8 | 9.5 |
| SIB-4 | SIB | salted | F/F | 250 | 5 | 0 | 54.4 | 54.4 | 8.6 |
| SIB-5 | SIB | salted | F/S | 250 | 5 | 1 | 53.75 | 43 | 9 |
| FAL-1 | FAL | salted | F/F | 250 | 5 | 0 | 56.6 | 56.6 | 9 |
| FAL-2 | FAL | salted | F/F | 250 | 5 | 0 | 54.6 | 54.6 | 9.2 |

… (103 more rows in the original file)

**Sheet: d\_acute**

| clone | lake | history | nominal\_mg\_L | beaker | n\_exposed | n\_immobile\_48h |
|---|---|---|---|---|---|---|
| CUL-1 | CUL | salted | 0 | A | 5 | 0 |
| CUL-1 | CUL | salted | 0 | B | 5 | 0 |
| CUL-1 | CUL | salted | 0 | C | 5 | 0 |
| CUL-1 | CUL | salted | 0 | D | 5 | 0 |
| CUL-1 | CUL | salted | 1000 | A | 5 | 1 |
| CUL-1 | CUL | salted | 1000 | B | 5 | 0 |
| CUL-1 | CUL | salted | 1000 | C | 5 | 0 |
| CUL-1 | CUL | salted | 1000 | D | 5 | 0 |
| CUL-1 | CUL | salted | 1500 | A | 5 | 0 |
| CUL-1 | CUL | salted | 1500 | B | 5 | 0 |
| CUL-1 | CUL | salted | 1500 | C | 5 | 1 |
| CUL-1 | CUL | salted | 1500 | D | 5 | 0 |
| CUL-1 | CUL | salted | 2250 | A | 5 | 1 |
| CUL-1 | CUL | salted | 2250 | B | 5 | 1 |
| CUL-1 | CUL | salted | 2250 | C | 5 | 0 |
| CUL-1 | CUL | salted | 2250 | D | 5 | 0 |
| CUL-1 | CUL | salted | 3400 | A | 5 | 2 |
| CUL-1 | CUL | salted | 3400 | B | 5 | 0 |
| CUL-1 | CUL | salted | 3400 | C | 5 | 1 |
| CUL-1 | CUL | salted | 3400 | D | 5 | 4 |
| CUL-1 | CUL | salted | 5000 | A | 5 | 4 |
| CUL-1 | CUL | salted | 5000 | B | 5 | 5 |
| CUL-1 | CUL | salted | 5000 | C | 5 | 4 |
| CUL-1 | CUL | salted | 5000 | D | 5 | 5 |
| CUL-2 | CUL | salted | 0 | A | 5 | 1 |
| CUL-2 | CUL | salted | 0 | B | 5 | 0 |
| CUL-2 | CUL | salted | 0 | C | 5 | 0 |
| CUL-2 | CUL | salted | 0 | D | 5 | 0 |
| CUL-2 | CUL | salted | 1000 | A | 5 | 0 |
| CUL-2 | CUL | salted | 1000 | B | 5 | 0 |
| CUL-2 | CUL | salted | 1000 | C | 5 | 0 |
| CUL-2 | CUL | salted | 1000 | D | 5 | 0 |
| CUL-2 | CUL | salted | 1500 | A | 5 | 0 |
| CUL-2 | CUL | salted | 1500 | B | 5 | 0 |
| CUL-2 | CUL | salted | 1500 | C | 5 | 0 |
| CUL-2 | CUL | salted | 1500 | D | 5 | 0 |
| CUL-2 | CUL | salted | 2250 | A | 5 | 0 |
| CUL-2 | CUL | salted | 2250 | B | 5 | 1 |
| CUL-2 | CUL | salted | 2250 | C | 5 | 0 |
| CUL-2 | CUL | salted | 2250 | D | 5 | 0 |
| CUL-2 | CUL | salted | 3400 | A | 5 | 4 |
| CUL-2 | CUL | salted | 3400 | B | 5 | 1 |
| CUL-2 | CUL | salted | 3400 | C | 5 | 5 |
| CUL-2 | CUL | salted | 3400 | D | 5 | 1 |
| CUL-2 | CUL | salted | 5000 | A | 5 | 4 |
| CUL-2 | CUL | salted | 5000 | B | 5 | 4 |
| CUL-2 | CUL | salted | 5000 | C | 5 | 5 |
| CUL-2 | CUL | salted | 5000 | D | 5 | 1 |
| CUL-3 | CUL | salted | 0 | A | 5 | 0 |
| CUL-3 | CUL | salted | 0 | B | 5 | 1 |
| CUL-3 | CUL | salted | 0 | C | 5 | 0 |
| CUL-3 | CUL | salted | 0 | D | 5 | 0 |
| CUL-3 | CUL | salted | 1000 | A | 5 | 0 |
| CUL-3 | CUL | salted | 1000 | B | 5 | 0 |
| CUL-3 | CUL | salted | 1000 | C | 5 | 0 |
| CUL-3 | CUL | salted | 1000 | D | 5 | 0 |
| CUL-3 | CUL | salted | 1500 | A | 5 | 1 |
| CUL-3 | CUL | salted | 1500 | B | 5 | 0 |
| CUL-3 | CUL | salted | 1500 | C | 5 | 0 |

… (901 more rows in the original file)

… (5 more sheets in the original file: d\_life, d\_QC, d\_culture, d\_geno, d\_chem)

## NJL-2025-0417.R1\_reviewer\_report.docx

[Open the file](output/NJL-2025-0417.R1_reviewer_report.docx) · Word document, 42 KB

**Northeastern Journal of Limnology**

**Reviewer report form: revised manuscripts**

| Manuscript                     | NJL-2025-0417.R1                                                                                              |
|--------------------------------|---------------------------------------------------------------------------------------------------------------|
| Title                          | Rapid evolution of chloride tolerance without a fitness cost in lake *Daphnia pulicaria* exposed to road salt |
| Handling editor                | Theresa Tidwell                                                                                               |
| Reviewer (not sent to authors) | Abigail Howell, Irondequoit Institute of Freshwater Studies                                                   |
| Date of report                 | 18 May 2026                                                                                                   |

##### A. Recommendation

*Not sent to authors. Mark one.*

| ☐   | Accept                           |
|-----|----------------------------------|
| ☐   | Minor revision                   |
| ☒   | **Reject, resubmission invited** |
| ☐   | Reject                           |

Main reason, in one or two sentences: The two headline conclusions fail on the authors’ own data: tolerance belongs to a group of clones, probably *D. pulex* × *D. pulicaria* hybrids, shared among lakes, and the “chloride” concentrations are sodium chloride, which puts the reproductive EC10 below the EPA chronic criterion instead of above it. The data are sound and worth publishing, but putting this right needs new analysis that changes the title and main conclusions, which rules out minor revision.

##### B. Confidential comments to the editor

*Not sent to authors. 400 words maximum.*

**Connection to declare.** The lake records came from C. Singh of our Institute, who also commented on a draft (L234–235). I work at the Institute, and so do you. Wanda should know before you decide. I rely on those records in D6 and for lake chloride in D3.

**Recommendation: reject, resubmission invited.** It rests on two findings, and either is enough.

1\. *Clone type (D1).* All 15 *Ldh* F/S clones are tolerant and none of the 25 F/F clones is. Within each type, salted and reference lakes do not differ. This removes the case for evolved tolerance in *D. pulicaria*.

2\. *Units (D2).* The stock recipe and the conductance readings both show that the doses are NaCl. Corrected, the EC10 is 174 mg Cl⁻ L⁻¹, not 287, against a criterion of 230.

The correct lake-level test (P = 0.07, not \< 0.001) and the “no cost” result, which leaves out the females that died, add to the case.

**Why not the other options.** Minor revision excludes analysis that could alter a main conclusion; this would alter most of them. Outright rejection would waste a good data set: the assays are careful and every published figure I checked can be reproduced.

**What it contributes.** Recast, it would show that salted lakes can hold tolerant clones of a different lineage, that the lake salted longest shows no gain in tolerance within *D. pulicaria*, and that reproduction suffers below the present criterion. That is a more useful paper than the one submitted.

**How sure I am.** Certain: the units, degrees of freedom, excluded females and transfer dates. Probable: that the F/S clones are hybrids; this is inferred from markers and culture notes, but the split in tolerance stands without it. Open: whether the control deaths are a cost of tolerance or an effect of late transfer to COMBO.

**Reviewer 1** says all points were answered. Points 1.3 and 1.6 were not; the deposit contradicts both replies. I see no sign of concealment, since the authors deposited everything that shows this.

**Publicity.** The line the press would pick up, that 230 mg L⁻¹ is protective, is the one that reverses. I would release the September slot and say nothing to the press.

The workbook carries no name or recommendation and may go to the authors.

##### C. Response to first-round comments

*Sent to authors. Mark each comment Met, Partly met, Not met, or Authors’ rebuttal accepted, and give the basis briefly.*

| **No.** | **Subject**                   | **Status**                     | **Basis**                                                                                                                                                                                        |
|---------|-------------------------------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1     | Reciprocal transplant         | **Authors’ rebuttal accepted** | A common garden is the right test of a genetic difference, which is the claim made. The limit is stated at L225–227.                                                                             |
| 1.2     | Lake hardness                 | **Authors’ rebuttal accepted** | All clones were tested in one medium of one hardness, so lake hardness cannot act during the assay. Earlier culture in lake water is a separate matter (1.3).                                    |
| 1.3     | Generations in common medium  | **Not met**                    | The culture log contradicts L92–95. Salted-lake clones entered COMBO on 13–14 January 2025, 13–16 days before the acute tests: one generation at most. Reference clones had 96–100 days. See D5. |
| 1.4     | Clones distinct               | **Partly met**                 | Genotypes are supplied, but the five lines are not all distinct in Culver (3 genotypes), Tannery (3) or Sibley (4), and the paper does not say that three genotypes recur across lakes. See D1.  |
| 1.5     | Animals not fed in acute test | **Authors’ rebuttal accepted** | Not feeding is standard in OECD 202, and control immobilization was 2%.                                                                                                                          |
| 1.6     | Concentrations as chloride    | **Not met**                    | The labels were changed but not the values, which are mg NaCl L⁻¹. The new section on criteria rests on this error. See D2.                                                                      |
| 2.1     | Lake as unit of replication   | **Not met**                    | The Methods describe a random lake effect, but F(1,38) = 15.45 is the result with lake left out. With lake as the unit, F(1,6) = 4.82, P = 0.071. See D3.                                        |
| 2.2     | Fallon Lake                   | **Partly met**                 | Keeping Fallon Lake is right. The explanation offered (L192–194) is contradicted by the authors’ chloride records. See D6.                                                                       |
| 2.3     | Cost of tolerance             | **Not met**                    | A test was added, but it omits the 28 control females that died before breeding, 25 of them from salted lakes. See D4.                                                                           |
| 2.4     | Control mortality             | **Met**                        | 2.0% in each group (8 of 400), confirmed from the deposit and within the 10% limit.                                                                                                              |
| 2.5     | Regression on lake chloride   | **Partly met**                 | Figure and sample size are given, but the sample size is wrong: chloride was measured per lake, so n = 8 (r² = 0.31, P = 0.155). See D3.                                                         |
| 2.6     | “Rapid”                       | **Partly met**                 | The abstract is softened, but “rapid” remains in the title and at L229, and there is still no earlier sample. See D6.                                                                            |
| 2.7     | Citations and axes            | **Met**                        | Citations, reference list and axis units are corrected. The chloride label on the axes is a separate matter (1.6).                                                                               |

##### D. Comments to the authors

*Sent to authors. 1,000 words maximum, no more than six major points.*

This is a substantial, carefully run data set, and the full deposit made a proper check possible. I refitted all 40 LC50s and reproduced Tables 2 and 3. Some clones clearly do tolerate more salt, and they reproduce better in it. My concerns are with the cause, the units and the tests. LC50s below are as printed unless marked Cl⁻.

**Major points**

**1. Tolerance follows clone type, not lake history** (title; L168–198; Tables S3, S4). All 15 *Ldh* F/S clones have LC50s of 3,387–4,157; all 25 F/F clones, 1,901–2,601. Within each type history makes no difference: F/F means are 2,294 (salted) and 2,298 (reference); F/S, 3,729 and 3,737. Fourteen F/S clones belong to three multilocus genotypes, each found in two to four lakes, and two of these occur in Pintail. That is not independent adaptation of resident populations (L185–188). The F/S clones are heterozygous at almost every microsatellite, with one allele per locus never seen in F/F clones; there are no S/S clones; and the culture log notes ephippia without males in three of them. This is the pattern of obligately asexual *D. pulex* × *D. pulicaria* hybrids (see Hebert et al. 1989, Evolution 43:1004–1015), which morphology (L87–88) would not reveal, and not of heterozygote advantage (SI S3).  
*To resolve:* identify the lineages with mitochondrial and nuclear markers against reference material of both species; test for male production; include clone type in every analysis; and rebuild the title and Discussion around which clones occupy salted lakes.

**2. The concentrations are sodium chloride, not chloride** (L104, L117, L208–219; Tables S1, S2; all figures). The stock was 500 g NaCl in 5 L, so 10 mL per liter gives 1,000 mg NaCl, or 607 mg Cl⁻. Conductance agrees: the 1,000 treatment read 2,267 µS cm⁻¹, against about 2,260 expected for NaCl and 3,490 for chloride. Every level fits NaCl. Converted, mean LC50s are 1,908 (salted) and 1,463 (reference) mg Cl⁻ L⁻¹, and the second needs no special explanation beside the published 1,470 (L178–183). EC10s become 174 (95% CI 143–205) for reference and 186 (131–241) for salted-lake clones. The reference EC10 and its upper limit lie below the chronic criterion of 230, not above it, and only 15 clones, not 40, exceed twice the acute criterion (L214).  
*To resolve:* convert every value and figure, add the COMBO background, and withdraw the conclusion that the criterion is protective (L21–25, L215–216) and the advice on lakes at 100–230 mg L⁻¹ (L217–219).

**3. Lake is not the unit in the reported tests** (L132–134, L149; Tables 2, 3; Figure 3). Four lakes per type give 1 and 6 degrees of freedom. I obtain your F(1,38) = 15.45 only by leaving lake out. With lake in, F(1,6) = 4.82, P = 0.071, ratio 1.30 (95% CI 0.97–1.75). For R0, the difference at 500 is not significant (P = 0.14) and that at 1,000 is marginal (P = 0.0497). In Figure 3, n is 8 lakes: r² = 0.31, P = 0.155.  
*To resolve:* refit, report the variance components and denominator df, and deposit the code.

**4. “Without a fitness cost” depends on omitting the dead** (title; L19–20, L157–160, L199–207; Table 3, note a). R0 should count every female started. In the control, 25 of 100 salted-lake females died before a first clutch, against 3 of 100 reference females. Counted as zero, they bring R0 to 44.4 against 55.5, a 20% deficit (F(1,6) = 4.58, P = 0.076). This does not prove a cost, and point 5 may contribute, but “no cost” is not supported. The advantage at 1,000 does hold with all females counted (19.4 against 12.9, P = 0.025). Counting all females also lowers the reference EC10, to 139 mg Cl⁻ L⁻¹.  
*To resolve:* report survival and R0 for all females, by clone type, and remove the claim from title, abstract and Discussion.

**5. Salted-lake clones did not have three generations in COMBO** (L92–97, L170–171). The log shows transfer on 13–14 January for all salted-lake clones, 13–16 days before the acute tests and 27–30 before the life table, against 96 days or more for reference clones. With first broods at 9 days and test animals from third or later broods, three generations need about 33 days. Culture history is thus confounded with lake type. It does not explain the LC50s: the Pintail F/S clones were tolerant after 96–98 days, and Fallon clones were not after 13–16. It could explain some control deaths.  
*To resolve:* correct the Methods, and repeat the control life table after equal culture time or make no claim about cost.

**6. Fallon Lake and “rapid”** (title; L174–176, L191–195, L229). Your records show Fallon salted first: 101 mg Cl⁻ L⁻¹ in 1994 and above 200 from 2003, nine years before any other lake. A simpler explanation is that none of its clones is F/S. The lake exposed longest shows no gain in tolerance within F/F clones, which may be your most interesting result. With one sampling date, neither a rate nor the arrival of the F/S clones can be dated.  
*To resolve:* replace the explanation and drop “rapid”, or date the change from sediment egg banks.

**Minor points**

• L203–204: base the power statement on lakes, not 20 clones per group.

• L160: give survival for all females, not only those that bred.

• L98–101: report genotype sharing among lakes in the main text.

• L237–248: the third author’s employer part-funded the work; say so under conflict of interest.
