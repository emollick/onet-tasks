# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GE-04\_Labrador\_hip\_evaluation.docx

[Open the file](inputs/GE-04_Labrador_hip_evaluation.docx) · Word document, 39 KB

#### GE-04 Labrador hip evaluation

Covers the genetic evaluation of PennHIP distraction index (DI) in Labradors for the four member schools: MHG (Merrow Hill Guide Dogs), PSD (Pequosset Service Dogs), CAD (Casco Assistance Dogs) and QVP (Quabbin Valley Canine Partners). Released in February, May, August and November.

##### 1. Data

- **Pedigree.** One row per registered dog. A blank or UNK parent is unknown and is treated as an unrelated founder. Dogs donated to a school have no litter number.

- **Trait.** The worse (higher) hip. If only one hip could be read, use that one. DJD, weight and reader are recorded for the vets and are not in the model.

- **Repeat films.** One record per dog. Where a dog was filmed more than once, the latest film counts.

- **Contemporary group.** School where the film was taken by calendar year of film, counted after repeats are removed. Working forward from the earliest year, a year with fewer than five dogs is joined to the year before it at the same school. If it is the first year, it is joined to the year after.

##### 2. Model

Single-trait animal model on the DI scale, untransformed:

> **DI = sex + contemporary group + age at film (months, linear) + animal + residual**

- Sex, contemporary group and age are fixed. Animal is random with the numerator relationship matrix from the full pedigree, inbreeding included.

- Variance components are re-estimated by REML at every release. Any sound software will do. Keep the script with the release.

- A random term is added or dropped on a REML likelihood ratio test with the same records and fixed effects in both models. If a litter term is fitted, each donated dog counts as its own litter.

##### 3. What we publish

| Figure   | Definition                                                                                                                                              |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| EBV (DI) | BLUP of the animal effect minus the mean for the base dogs. Base dogs are all dogs born 2017 to 2019 that have a film. Lower is better. Three decimals. |
| Accuracy | √(1 − PEV / ((1 + F) σ²a)), from the same model. Two decimals.                                                                                          |
| RBV      | 100 − 10 × EBV / SD, where SD is the sample standard deviation of the base dogs' EBVs in this release. Higher is better. One decimal.                   |
| F        | Inbreeding coefficient from the recorded pedigree.                                                                                                      |

Every dog in the pedigree is published, filmed or not.

##### 4. Release workbook

- **EBVs.** All dogs, one row each, columns as in the last release.

- **Movers.** Active breeders whose RBV moved 4.0 points or more, up or down, since the last release, with the main reason.

- **Model.** Terms, record counts, variance components with standard errors, heritability, fixed effects, and the test behind any change to the random terms.

- **Trend.** Mean EBV and RBV by birth year.

- **Breeding list.** February and August only. The candidates on the season's breeding list, ranked by RBV within sex, best first, with accuracy.

- **Pairings.** February and August only. For each proposed mating, the expected litter EBV and RBV (mean of the parents) and the litter's expected inbreeding (COI).

##### 5. COI limit

The schools have agreed not to make matings with an expected litter COI above 6.25%. A mating at exactly 6.25% is allowed. COI uses the full recorded pedigree.

## LAB\_hip\_evaluation\_2025-11\_release.xlsx

[Open the file](inputs/LAB_hip_evaluation_2025-11_release.xlsx) · Excel workbook, 69 KB

**Sheet: EBVs**

| Labrador hip evaluation, PennHIP DI: release 2025-11 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Released 2025-11-14. EBV in DI units, lower is better. RBV higher is better, base = 100. Accuracy 0 to 1. |   |   |   |   |   |   |   |   |   |   |
| Reg ID | Name | School | Sex | DOB | Status | Own film | F | EBV (DI) | Accuracy | RBV |
| L02104 | Reese | PSD | M | 2008-03-09 | Deceased | N | 0 | 0.114 | 0.66 | 81.9 |
| L02105 | Remy | CAD | M | 2008-06-14 | Deceased | Y | 0 | 0.044 | 0.79 | 93.1 |
| L02106 | Sawyer | MHG | M | 2008-08-28 | Deceased | Y | 0 | -0.004 | 0.86 | 100.7 |
| L02107 | Eliot | MHG | M | 2008-10-15 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02108 | Yvette | MHG | F | 2009-01-11 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02109 | Tilly | MHG | F | 2009-02-12 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02110 | Zion | QVP | M | 2009-01-23 | Deceased | Y | 0 | 0.112 | 0.69 | 82.2 |
| L02111 | Robin | MHG | F | 2009-02-24 | Deceased | Y | 0 | 0.033 | 0.75 | 94.7 |
| L02112 | Dixie | PSD | F | 2009-01-24 | Deceased | Y | 0 | -0.026 | 0.76 | 104 |
| L02113 | Stella | CAD | F | 2009-03-11 | Deceased | Y | 0 | -0.058 | 0.74 | 109.2 |
| L02114 | Isla | CAD | F | 2009-04-01 | Deceased | Y | 0 | 0.075 | 0.69 | 88.1 |
| L02115 | Ursa | CAD | F | 2009-04-25 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02116 | Hattie | MHG | F | 2009-04-02 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02117 | Ruby | PSD | F | 2009-06-03 | Deceased | Y | 0 | 0.018 | 0.7 | 97.1 |
| L02118 | Iris | MHG | F | 2009-04-28 | Deceased | Y | 0 | -0.074 | 0.83 | 111.6 |
| L02119 | Quincy | MHG | M | 2009-05-16 | Deceased | N | 0 | 0.035 | 0.79 | 94.4 |
| L02120 | Jade | MHG | F | 2009-06-09 | Deceased | Y | 0 | 0.082 | 0.71 | 87.1 |
| L02121 | Tulip | QVP | F | 2009-05-17 | Deceased | Y | 0 | 0.04 | 0.76 | 93.7 |
| L02122 | Wendy | PSD | F | 2009-05-26 | Deceased | N | 0 | 0.089 | 0.68 | 85.9 |
| L02123 | Cora | CAD | F | 2009-09-15 | Deceased | Y | 0 | 0.09 | 0.69 | 85.7 |
| L02124 | Alma | MHG | F | 2009-10-02 | Deceased | Y | 0 | -0.022 | 0.78 | 103.4 |
| L02125 | Gemma | QVP | F | 2009-09-14 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02126 | Katie | CAD | F | 2009-09-11 | Deceased | N | 0 | 0.009 | 0.61 | 98.6 |
| L02127 | Ginger | MHG | F | 2009-08-21 | Deceased | Y | 0 | -0.006 | 0.85 | 100.9 |
| L02128 | Wendy | MHG | F | 2009-08-26 | Deceased | N | 0 | 0.02 | 0.65 | 96.8 |
| L02129 | Etta | MHG | F | 2009-10-12 | Deceased | Y | 0 | 0.02 | 0.72 | 96.8 |
| L02130 | Etta | CAD | F | 2009-10-23 | Deceased | Y | 0 | 0.009 | 0.74 | 98.5 |
| L02131 | Yoko | PSD | F | 2009-11-28 | Deceased | Y | 0 | 0.138 | 0.7 | 78.2 |
| L02132 | Katie | CAD | F | 2009-11-23 | Deceased | Y | 0 | 0.03 | 0.82 | 95.2 |
| L02133 | Dexter | PSD | M | 2009-11-23 | Deceased | N | 0 | 0.123 | 0.75 | 80.6 |
| L02134 | Pippa | QVP | F | 2010-01-05 | Deceased | Y | 0 | 0.106 | 0.73 | 83.3 |
| L02135 | Iggy | CAD | M | 2010-02-11 | Deceased | N | 0 | -0.009 | 0.86 | 101.4 |
| L02136 | Abbey | PSD | F | 2010-02-25 | Deceased | N | 0 | 0.07 | 0.7 | 89 |
| L02137 | Flint | QVP | M | 2010-03-13 | Deceased | N | 0 | 0.041 | 0.67 | 93.5 |
| L02138 | Sawyer | MHG | M | 2010-01-11 | Deceased | Y | 0 | 0.103 | 0.72 | 83.7 |
| L02139 | Astrid | MHG | F | 2010-05-05 | Deceased | Y | 0 | 0.063 | 0.72 | 90.1 |
| L02140 | Pearl | QVP | F | 2010-05-25 | Deceased | Y | 0 | 0.063 | 0.77 | 90 |
| L02141 | Greta | MHG | F | 2010-04-24 | Deceased | N | 0 | 0.047 | 0.74 | 92.6 |
| L02142 | Willow | QVP | F | 2010-06-17 | Deceased | Y | 0 | -0.046 | 0.8 | 107.3 |
| L02143 | Yara | MHG | F | 2010-09-18 | Deceased | Y | 0 | 0.079 | 0.82 | 87.5 |
| L02144 | Porter | MHG | M | 2010-07-04 | Deceased | Y | 0 | -0.015 | 0.9 | 102.3 |
| L02145 | Farley | PSD | M | 2010-07-14 | Deceased | Y | 0 | 0.11 | 0.83 | 82.6 |
| L02146 | Ilsa | CAD | F | 2010-10-17 | Deceased | N | 0 | 0.021 | 0.62 | 96.7 |
| L02147 | Kip | QVP | M | 2010-10-18 | Deceased | Y | 0 | -0.068 | 0.89 | 110.7 |
| L02148 | Oscar | CAD | M | 2010-11-09 | Deceased | N | 0 | -0.042 | 0.8 | 106.7 |
| L02149 | Quincy | QVP | M | 2010-10-27 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02150 | Kali | MHG | F | 2011-01-13 | Deceased | N | 0 | -0.01 | 0.71 | 101.5 |
| L02151 | Nico | PSD | M | 2011-01-03 | Deceased | Y | 0 | 0.058 | 0.86 | 90.9 |
| L02152 | Yara | CAD | F | 2011-04-02 | Deceased | Y | 0 | -0.007 | 0.67 | 101.1 |
| L02153 | Astrid | MHG | F | 2011-03-19 | Deceased | Y | 0 | 0.077 | 0.71 | 87.8 |
| L02154 | Robin | QVP | F | 2011-03-03 | Deceased | Y | 0 | 0.026 | 0.81 | 95.8 |
| L02155 | Oscar | PSD | M | 2011-03-15 | Deceased | Y | 0 | 0.153 | 0.86 | 75.8 |
| L02156 | Ruby | QVP | F | 2011-05-28 | Deceased | Y | 0 | 0.055 | 0.7 | 91.3 |
| L02157 | Grady | MHG | M | 2011-04-05 | Deceased | Y | 0 | 0.013 | 0.81 | 98 |
| L02158 | Zora | PSD | F | 2011-05-22 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02159 | Nellie | PSD | F | 2011-05-27 | Deceased | N | 0 | 0.039 | 0 | 93.8 |
| L02160 | Tess | PSD | F | 2011-04-22 | Deceased | Y | 0 | -0.044 | 0.78 | 107 |

… (1,097 more rows in the original file)

**Sheet: Movers**

| Active breeders whose RBV moved 4.0 points or more since release 2025-08 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reg ID | Name | School | RBV 2025-08 | RBV 2025-11 | Change | Main reason |
| L02606 | Lance | PSD | 92.4 | 87.1 | -5.4 | First progeny films in (litter PSD-24-02, 2 dogs filmed Oct 2025, one at 0.66) |
| L03148 | Oats | QVP | 97.6 | 110.8 | 13.3 | Own film 2025-08-04 (worse hip 0.17), first film on this dog |

**Sheet: Model**

| Model and variance components, release 2025-11 |   |
|---|---|
| Trait | PennHIP distraction index, worse hip |
| Model | DI = sex + contemporary group + age at film + animal + residual |
| Film cut-off | 2025-10-31 |
| Pedigree cut-off | Dogs registered by 2025-10-31 |
| Dogs in pedigree | 1154 |
| Dogs with a film used | 774 |
| Contemporary groups | 50 |
| Additive variance (SE) | 0.00638 (0.00137) |
| Residual variance (SE) | 0.00526 (0.00079) |
| Phenotypic variance | 0.01163 |
| Heritability (SE) | 0.55 (0.09) |
| Female minus male (SE) | +0.023 (0.007) |
| Age, per month (SE) | -0.0004 (0.0013) |
| Base dogs | 210 |
| SD of base EBVs | 0.0632 |

**Sheet: Trend**

| Mean EBV by birth year |   |   |   |
|---|---|---|---|
| All dogs in the pedigree |   |   |   |
| Birth year | Dogs | Mean EBV (DI) | Mean RBV |
| 2008 | 4 | 0.048 | 92.4 |
| 2009 | 26 | 0.036 | 94.3 |
| 2010 | 16 | 0.035 | 94.4 |
| 2011 | 21 | 0.038 | 94 |
| 2013 | 66 | 0.024 | 96.2 |
| 2014 | 66 | -0.004 | 100.6 |
| 2015 | 80 | -0.006 | 101 |
| 2016 | 86 | 0.008 | 98.7 |
| 2017 | 97 | 0.004 | 99.3 |
| 2018 | 102 | -0.002 | 100.2 |
| 2019 | 71 | -0.009 | 101.4 |
| 2020 | 85 | -0.034 | 105.4 |
| 2021 | 96 | -0.036 | 105.7 |
| 2022 | 85 | -0.03 | 104.8 |
| 2023 | 105 | -0.035 | 105.6 |
| 2024 | 108 | -0.036 | 105.7 |
| 2025 | 40 | -0.039 | 106.2 |

## labs\_hip\_screens\_2026-02-03.csv

[Open the file](inputs/labs_hip_screens_2026-02-03.csv) · CSV table, 48 KB

| screen\_no | reg\_id | screen\_school | film\_date | age\_mo | weight\_kg | di\_left | di\_right | djd | reader | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| HS13-001 | L02143 | MHG | 2013-01-07 | 27.7 | 30.2 | 0.49 | 0.44 | N | CEH |   |
| HS13-002 | L02154 | QVP | 2013-01-07 | 22.2 | 24.9 | 0.51 | 0.45 | N | AMB |   |
| HS13-003 | L02112 | PSD | 2013-01-08 | 47.5 | 26.6 | 0.39 | 0.39 | N | AMB |   |
| HS13-004 | L02138 | MHG | 2013-01-11 | 36.0 | 30.9 | 0.63 | 0.59 | N | RKL |   |
| HS13-005 | L02105 | CAD | 2013-01-21 | 55.3 | 30.9 | 0.54 | 0.56 | N | JVS |   |
| HS13-006 | L02118 | MHG | 2013-01-21 | 44.8 | 24.8 | 0.31 | 0.33 | N | CEH |   |
| HS13-007 | L02157 | MHG | 2013-01-21 | 21.6 | 27.5 | 0.47 | 0.46 | Y | RKL |   |
| HS13-008 | L02114 | CAD | 2013-01-23 | 45.8 | 27.8 | 0.62 | 0.66 | N | JVS |   |
| HS13-009 | L02117 | PSD | 2013-01-23 | 43.7 | 26.5 | 0.39 | 0.42 | N | AMB |   |
| HS13-010 | L02142 | QVP | 2013-01-23 | 31.2 | 23.9 | 0.49 | 0.36 | N | AMB |   |
| HS13-011 | L02151 | PSD | 2013-02-01 | 25.0 | 30.7 | 0.49 | 0.52 | N | AMB |   |
| HS13-012 | L02106 | MHG | 2013-02-04 | 53.3 | 31.6 | 0.51 | 0.46 | N | RKL |   |
| HS13-013 | L02134 | QVP | 2013-02-08 | 37.1 | 27.9 | 0.61 | 0.63 | N | DWH |   |
| HS13-014 | L02130 | CAD | 2013-02-11 | 39.7 | 28.0 | 0.60 | 0.60 | N | JVS |   |
| HS13-015 | L02140 | QVP | 2013-02-11 | 32.6 | 29.5 | 0.55 | 0.52 | N | AMB |   |
| HS13-016 | L02129 | MHG | 2013-02-14 | 40.1 | 26.9 | 0.43 | 0.50 | N | RKL |   |
| HS13-017 | L02124 | MHG | 2013-02-18 | 40.6 | 26.5 | 0.41 | 0.41 | N | RKL |   |
| HS13-018 | L02161 | PSD | 2013-02-18 | 20.6 | 26.5 | 0.41 | 0.43 | N | AMB |   |
| HS13-019 | L02121 | QVP | 2013-02-25 | 45.3 | 27.5 | 0.47 | 0.53 | N | DWH |   |
| HS13-020 | L02152 | CAD | 2013-02-26 | 22.9 | 27.7 | 0.49 | 0.52 | N | JVS |   |
| HS13-021 | L02131 | PSD | 2013-03-01 | 39.1 | 28.0 | 0.63 | 0.64 | Y | AMB |   |
| HS13-022 | L02123 | CAD | 2013-03-04 | 41.6 | 29.4 | 0.69 | 0.63 | N | JVS |   |
| HS13-023 | L02164 | PSD | 2013-03-04 | 18.7 | 27.3 | 0.19 | 0.20 | N | AMB |   |
| HS13-024 | L02120 | MHG | 2013-03-05 | 44.8 | 23.7 | 0.60 | 0.61 | N | CEH |   |
| HS13-025 | L02139 | MHG | 2013-03-05 | 34.0 | 26.9 | 0.58 | 0.56 | N | RKL |   |
| HS13-026 | L02127 | MHG | 2013-03-08 | 42.5 | 28.6 | 0.51 | 0.49 | N | RKL |   |
| HS13-027 | L02156 | QVP | 2013-03-15 | 21.6 | 27.6 | 0.58 | 0.59 | N | DWH |   |
| HS13-028 | L02110 | QVP | 2013-03-20 | 49.8 | 31.8 | 0.65 | 0.66 | N | AMB |   |
| HS13-029 | L02147 | QVP | 2013-03-26 | 29.2 | 30.8 | 0.30 | 0.33 | N | AMB |   |
| HS13-030 | L02163 | PSD | 2013-03-28 | 20.8 | 26.3 | 0.58 | 0.56 | N | AMB |   |
| HS13-031 | L02132 | CAD | 2013-04-01 | 40.2 | 28.9 | 0.57 | 0.60 | N | JVS |   |
| HS13-032 | L02111 | MHG | 2013-04-02 | 49.2 | 28.1 | 0.50 | 0.45 | N | RKL |   |
| HS13-033 | L02144 | MHG | 2013-04-03 | 33.0 | 32.8 | 0.44 | 0.47 | N | RKL |   |
| HS13-034 | L02155 | PSD | 2013-04-08 | 24.8 | 31.8 | 0.53 | 0.52 | N | AMB |   |
| HS13-035 | L02145 | PSD | 2013-04-15 | 33.1 | 30.0 | 0.51 | 0.44 | N | AMB |   |
| HS13-036 | L02153 | MHG | 2013-04-16 | 24.9 | 27.1 | 0.54 | 0.61 | Y | RKL |   |
| HS13-037 | L02113 | CAD | 2013-04-22 | 49.4 | 27.3 | 0.35 | 0.43 | N | JVS |   |
| HS13-038 | L02160 | PSD | 2013-04-22 | 24.0 | 28.1 | 0.40 | 0.31 | N | AMB |   |
| HS13-039 | L02170 | QVP | 2013-07-29 | 19.5 | 25.4 | 0.67 | 0.71 | N | AMB |   |
| HS13-040 | L02162 | MHG | 2013-08-15 | 24.3 | 26.7 | 0.72 | 0.74 | N | RKL |   |
| HS14-001 | L02171 | MHG | 2014-02-10 | 12.6 | 28.6 | 0.50 | 0.53 | N | CEH |   |
| HS14-002 | L02173 | MHG | 2014-02-10 | 12.6 | 30.6 | 0.60 | 0.56 | N | RKL |   |
| HS14-003 | L02174 | CAD | 2014-03-26 | 13.7 | 27.8 | 0.50 | 0.40 | N | JVS |   |
| HS14-004 | L02177 | CAD | 2014-03-26 | 13.7 | 32.1 | 0.51 | 0.48 | N | JVS |   |
| HS14-005 | L02175 | CAD | 2014-04-07 | 14.1 | 28.4 | 0.35 | 0.42 | N | JVS |   |
| HS14-006 | L02178 | CAD | 2014-04-07 | 14.1 | 28.9 | 0.52 | 0.54 | N | JVS |   |
| HS14-007 | L02176 | CAD | 2014-04-14 | 14.3 | 32.4 | 0.38 | 0.44 | N | JVS |   |
| HS14-008 | L02180 | MHG | 2014-06-06 | 15.0 | 25.7 | 0.56 | 0.56 | N | RKL |   |
| HS14-009 | L02181 | MHG | 2014-06-06 | 15.0 | 32.8 | 0.50 | 0.52 | N | RKL |   |
| HS14-010 | L02184 | MHG | 2014-06-06 | 15.0 | 29.2 | 0.33 | 0.38 | N | RKL |   |
| HS14-011 | L02183 | MHG | 2014-06-18 | 15.4 | 27.6 | 0.45 | 0.49 | N | RKL |   |
| HS14-012 | L02189 | PSD | 2014-06-24 | 15.5 | 33.1 | 0.47 | 0.34 | N | AMB |   |
| HS14-013 | L02195 | QVP | 2014-07-02 | 14.9 | 32.3 | 0.61 | 0.56 | N | DWH |   |
| HS14-014 | L02197 | QVP | 2014-07-02 | 14.9 | 28.9 | 0.55 | 0.44 | Y | DWH |   |
| HS14-015 | L02198 | QVP | 2014-07-02 | 14.9 | 27.5 | 0.45 | 0.46 | N | AMB |   |
| HS14-016 | L02200 | QVP | 2014-07-02 | 14.9 | 25.8 | 0.55 | 0.55 | N | DWH |   |
| HS14-017 | L02187 | PSD | 2014-07-08 | 15.9 | 29.0 | 0.63 | 0.56 | N | AMB |   |
| HS14-018 | L02188 | PSD | 2014-07-08 | 15.9 | 31.5 | 0.56 | 0.49 | N | AMB |   |
| HS14-019 | L02191 | PSD | 2014-07-08 | 15.9 | 34.1 | 0.54 | 0.48 | N | AMB |   |

… (765 more rows in the original file)

## labs\_pedigree\_2026-02-03.csv

[Open the file](inputs/labs_pedigree_2026-02-03.csv) · CSV table, 89 KB

| reg\_id | call\_name | school | sex | dob | coat | sire\_id | dam\_id | litter\_id | registered | status |
|---|---|---|---|---|---|---|---|---|---|---|
| L02104 | Reese | PSD | M | 2008-03-09 | YEL | UNK | UNK |   | 2009-06-22 | Deceased |
| L02105 | Remy | CAD | M | 2008-06-14 | BLK | UNK | UNK |   | 2009-09-21 | Deceased |
| L02106 | Sawyer | MHG | M | 2008-08-28 | BLK | UNK | UNK |   | 2009-10-07 | Deceased |
| L02107 | Eliot | MHG | M | 2008-10-15 | BLK | UNK | UNK |   | 2010-01-22 | Deceased |
| L02108 | Yvette | MHG | F | 2009-01-11 | CHO | UNK | UNK |   | 2010-02-22 | Deceased |
| L02109 | Tilly | MHG | F | 2009-02-12 | YEL | UNK | UNK |   | 2010-03-07 | Deceased |
| L02110 | Zion | QVP | M | 2009-01-23 | BLK | UNK | UNK |   | 2010-03-14 | Deceased |
| L02111 | Robin | MHG | F | 2009-02-24 | BLK | UNK | UNK |   | 2010-04-09 | Deceased |
| L02112 | Dixie | PSD | F | 2009-01-24 | YEL | UNK | UNK |   | 2010-04-17 | Deceased |
| L02113 | Stella | CAD | F | 2009-03-11 | BLK | UNK | UNK |   | 2010-04-23 | Deceased |
| L02114 | Isla | CAD | F | 2009-04-01 | BLK | UNK | UNK |   | 2010-05-25 | Deceased |
| L02115 | Ursa | CAD | F | 2009-04-25 | BLK | UNK | UNK |   | 2010-05-30 | Deceased |
| L02116 | Hattie | MHG | F | 2009-04-02 | BLK | UNK | UNK |   | 2010-06-14 | Deceased |
| L02117 | Ruby | PSD | F | 2009-06-03 | YEL | UNK | UNK |   | 2010-06-19 | Deceased |
| L02118 | Iris | MHG | F | 2009-04-28 | BLK | UNK | UNK |   | 2010-06-25 | Deceased |
| L02119 | Quincy | MHG | M | 2009-05-16 | BLK | UNK | UNK |   | 2010-06-26 | Deceased |
| L02120 | Jade | MHG | F | 2009-06-09 | BLK | UNK | UNK |   | 2010-07-19 | Deceased |
| L02121 | Tulip | QVP | F | 2009-05-17 | BLK | UNK | UNK |   | 2010-08-02 | Deceased |
| L02122 | Wendy | PSD | F | 2009-05-26 | BLK | UNK | UNK |   | 2010-08-04 | Deceased |
| L02123 | Cora | CAD | F | 2009-09-15 | YEL | UNK | UNK |   | 2010-10-15 | Deceased |
| L02124 | Alma | MHG | F | 2009-10-02 | BLK | UNK | UNK |   | 2010-11-04 | Deceased |
| L02125 | Gemma | QVP | F | 2009-09-14 | YEL | UNK | UNK |   | 2010-11-18 | Deceased |
| L02126 | Katie | CAD | F | 2009-09-11 | BLK | UNK | UNK |   | 2010-11-22 | Deceased |
| L02127 | Ginger | MHG | F | 2009-08-21 | BLK | UNK | UNK |   | 2010-12-13 | Deceased |
| L02128 | Wendy | MHG | F | 2009-08-26 | YEL | UNK | UNK |   | 2010-12-13 | Deceased |
| L02129 | Etta | MHG | F | 2009-10-12 | BLK | UNK | UNK |   | 2011-01-09 | Deceased |
| L02130 | Etta | CAD | F | 2009-10-23 | BLK | UNK | UNK |   | 2011-01-13 | Deceased |
| L02131 | Yoko | PSD | F | 2009-11-28 | YEL | UNK | UNK |   | 2011-02-08 | Deceased |
| L02132 | Katie | CAD | F | 2009-11-23 | BLK | UNK | UNK |   | 2011-02-27 | Deceased |
| L02133 | Dexter | PSD | M | 2009-11-23 | BLK | UNK | UNK |   | 2011-03-01 | Deceased |
| L02134 | Pippa | QVP | F | 2010-01-05 | YEL | UNK | UNK |   | 2011-03-18 | Deceased |
| L02135 | Iggy | CAD | M | 2010-02-11 | BLK | UNK | UNK |   | 2011-04-16 | Deceased |
| L02136 | Abbey | PSD | F | 2010-02-25 | BLK | UNK | UNK |   | 2011-04-27 | Deceased |
| L02137 | Flint | QVP | M | 2010-03-13 | BLK | UNK | UNK |   | 2011-04-28 | Deceased |
| L02138 | Sawyer | MHG | M | 2010-01-11 | YEL | UNK | UNK |   | 2011-05-03 | Deceased |
| L02139 | Astrid | MHG | F | 2010-05-05 | YEL | UNK | UNK |   | 2011-06-29 | Deceased |
| L02140 | Pearl | QVP | F | 2010-05-25 | BLK | UNK | UNK |   | 2011-07-19 | Deceased |
| L02141 | Greta | MHG | F | 2010-04-24 | BLK | UNK | UNK |   | 2011-08-16 | Deceased |
| L02142 | Willow | QVP | F | 2010-06-17 | BLK | UNK | UNK |   | 2011-09-29 | Deceased |
| L02143 | Yara | MHG | F | 2010-09-18 | BLK | UNK | UNK |   | 2011-10-08 | Deceased |
| L02144 | Porter | MHG | M | 2010-07-04 | BLK | UNK | UNK |   | 2011-10-26 | Deceased |
| L02145 | Farley | PSD | M | 2010-07-14 | BLK | UNK | UNK |   | 2011-10-26 | Deceased |
| L02146 | Ilsa | CAD | F | 2010-10-17 | YEL | UNK | UNK |   | 2011-11-13 | Deceased |
| L02147 | Kip | QVP | M | 2010-10-18 | BLK | UNK | UNK |   | 2011-12-28 | Deceased |
| L02148 | Oscar | CAD | M | 2010-11-09 | BLK | UNK | UNK |   | 2011-12-29 | Deceased |
| L02149 | Quincy | QVP | M | 2010-10-27 | YEL | UNK | UNK |   | 2011-12-29 | Deceased |
| L02150 | Kali | MHG | F | 2011-01-13 | BLK |   |   |   | 2012-02-06 | Deceased |
| L02151 | Nico | PSD | M | 2011-01-03 | BLK |   |   |   | 2012-04-19 | Deceased |
| L02152 | Yara | CAD | F | 2011-04-02 | BLK |   |   |   | 2012-05-08 | Deceased |
| L02153 | Astrid | MHG | F | 2011-03-19 | BLK |   |   |   | 2012-05-11 | Deceased |
| L02154 | Robin | QVP | F | 2011-03-03 | YEL |   |   |   | 2012-05-13 | Deceased |
| L02155 | Oscar | PSD | M | 2011-03-15 | YEL |   |   |   | 2012-05-19 | Deceased |
| L02156 | Ruby | QVP | F | 2011-05-28 | BLK |   |   |   | 2012-06-16 | Deceased |
| L02157 | Grady | MHG | M | 2011-04-05 | BLK |   |   |   | 2012-06-30 | Deceased |
| L02158 | Zora | PSD | F | 2011-05-22 | YEL |   |   |   | 2012-06-30 | Deceased |
| L02159 | Nellie | PSD | F | 2011-05-27 | BLK |   |   |   | 2012-07-29 | Deceased |
| L02160 | Tess | PSD | F | 2011-04-22 | BLK |   |   |   | 2012-08-06 | Deceased |
| L02161 | Wendy | PSD | F | 2011-06-01 | BLK |   |   |   | 2012-08-23 | Deceased |
| L02162 | Mercy | MHG | F | 2011-08-05 | BLK |   |   |   | 2012-09-21 | Deceased |

… (1,107 more rows in the original file)

## spring\_2026\_breeding\_list.xlsx

[Open the file](inputs/spring_2026_breeding_list.xlsx) · Excel workbook, 10 KB

**Sheet: Candidates**

| Spring 2026 Labrador breeding list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Compiled by Gloria Tucker from the schools' returns, 5 February 2026 |   |   |   |   |   |   |   |   |   |
| School | Reg ID | Name | Sex | DOB | Status | Litters so far | Last litter | In season | Notes |
| CAD | L02770 | Vera | F | 2020-04-04 | Active breeder | 0 |   | early Mar |   |
| CAD | L02901 | Yoko | F | 2021-09-01 | Active breeder | 0 |   | mid Apr |   |
| CAD | L02998 | Cedar | F | 2022-10-13 | Active breeder | 1 | 2024-07-26 | early Mar |   |
| CAD | L03131 | Fannie | F | 2024-02-21 | Active breeder | 0 |   | early Apr |   |
| CAD | L03165 | Hickory | F | 2024-07-26 | Active breeder | 0 |   | mid Apr | 20 months in April, MHG and CAD both interested |
| MHG | L02697 | Mazie | F | 2019-07-21 | Active breeder | 2 | 2023-04-15 | mid Mar |   |
| MHG | L02699 | Nellie | F | 2019-07-24 | Active breeder | 1 | 2022-03-31 | mid Mar | One litter only, 2022. MHG want her used or retired |
| MHG | L02713 | Orchid | F | 2019-08-29 | Active breeder | 0 |   | mid Mar |   |
| MHG | L02722 | Orion | F | 2019-08-29 | Active breeder | 2 | 2024-08-26 | late Apr | Third and last litter planned |
| MHG | L02740 | Polly | F | 2020-02-17 | Active breeder | 2 | 2025-05-27 | late Apr | Back in season late April at the earliest |
| MHG | L02823 | Etta | F | 2020-01-07 | Active breeder | 0 |   | early Apr | Donated, no pedigree behind her |
| MHG | L02828 | Velvet | F | 2021-03-11 | Active breeder | 1 | 2023-09-09 | late Mar |   |
| MHG | L02893 | Zara | F | 2021-08-10 | Active breeder | 0 |   | early Mar |   |
| MHG | L02936 | Alder | F | 2022-03-31 | Active breeder | 0 |   | early Mar |   |
| MHG | L03012 | Echo | F | 2023-02-23 | Active breeder | 0 |   | late Mar |   |
| MHG | L03100 | Hattie | F | 2023-09-09 | Active breeder | 0 |   | early Apr |   |
| MHG | L03177 | Jenny | F | 2024-09-10 | In training | 0 |   | TBC | Film booked 24 Feb |
| PSD | L02804 | Maple | F | 2020-08-04 | Active breeder | 1 | 2023-07-23 | mid Mar |   |
| PSD | L02817 | Nina | F | 2020-12-12 | Active breeder | 0 |   | late Mar |   |
| PSD | L02846 | Opal | F | 2021-04-07 | Active breeder | 1 | 2024-02-13 | mid Mar |   |
| PSD | L03063 | Vivi | F | 2023-08-02 | Active breeder | 0 |   | late Mar |   |
| PSD | L03077 | Willa | F | 2023-08-05 | Active breeder | 0 |   | late Apr |   |
| PSD | L03117 | Zoe | F | 2024-02-13 | Active breeder | 0 |   | late Mar |   |
| QVP | L02680 | Dolly | F | 2019-04-21 | Active breeder | 1 | 2023-12-17 | mid Apr |   |
| QVP | L02684 | Daisy | F | 2019-04-21 | Active breeder | 3 | 2024-02-18 | early Mar |   |
| QVP | L02687 | Etta | F | 2019-05-08 | Active breeder | 3 | 2025-01-30 | mid Mar |   |
| QVP | L02785 | Flora | F | 2020-05-03 | Active breeder | 0 |   | early Mar |   |
| QVP | L02916 | Iris | F | 2021-12-16 | Active breeder | 0 |   | mid Apr |   |
| QVP | L03118 | Nova | F | 2024-02-18 | Active breeder | 0 |   | late Mar |   |
| QVP | L03200 | Pippa | F | 2024-10-15 | In training | 0 |   | TBC | Film booked 3 March |
| CAD | L02995 | Calvin | M | 2022-10-13 | Active breeder | 1 | 2024-10-15 |   |   |
| MHG | L02546 | Falcon | M | 2017-08-15 | Active breeder | 4 | 2025-02-02 |   | Frozen semen, 11 straws |
| MHG | L02715 | Oscar | M | 2019-08-29 | Active breeder | 5 | 2025-05-21 |   | Heavily used already, five litters |
| MHG | L02876 | Warren | M | 2021-06-09 | Active breeder | 1 | 2025-07-03 |   |   |
| MHG | L02940 | Buddy | M | 2022-04-10 | Active breeder | 1 | 2024-09-10 |   | Available to all schools |
| MHG | L03102 | Henry | M | 2023-09-09 | Active breeder | 0 |   |   |   |
| MHG | L03198 | Liberty | M | 2024-10-11 | In training | 0 |   |   | Film booked 24 Feb |
| PSD | L02606 | Lance | M | 2017-04-14 | Active breeder | 1 | 2024-07-13 |   | PSD asking whether to keep him |
| PSD | L02737 | Kirby | M | 2019-12-07 | Active breeder | 3 | 2025-10-20 |   |   |
| PSD | L02780 | Leo | M | 2020-04-27 | Active breeder | 3 | 2024-04-18 |   |   |
| PSD | L02909 | Quincy | M | 2021-09-17 | Active breeder | 0 |   |   | Not used yet. Semen check fine Dec 2025 |
| PSD | L03072 | Waldo | M | 2023-08-05 | Active breeder | 0 |   |   |   |
| QVP | L02656 | Boomer | M | 2018-08-31 | Active breeder | 4 | 2024-12-02 |   | Frozen only |
| QVP | L03087 | Liberty | M | 2023-08-29 | Active breeder | 0 |   |   |   |
| QVP | L03148 | Oats | M | 2024-05-16 | Active breeder | 0 |   |   | Young, natural only |

**Sheet: Proposed pairings**

| Proposed pairings, spring 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Not confirmed. Final list goes to the schools after the evaluation is out. |   |   |   |   |   |   |   |   |   |
| Plan no. | Dam school | Dam ID | Dam | Sire ID | Sire | Sire school | Window | Method | Notes |
| SP26-01 | MHG | L02722 | Orion | L02909 | Quincy | PSD | late Apr | Chilled |   |
| SP26-02 | MHG | L02936 | Alder | L02995 | Calvin | CAD | early Mar | Chilled | MHG to collect semen from CAD |
| SP26-03 | MHG | L02713 | Orchid | L02546 | Falcon | MHG | mid Mar | Frozen | AI appointment held 11 March |
| SP26-04 | MHG | L03012 | Echo | L02715 | Oscar | MHG | late Mar | Natural |   |
| SP26-05 | MHG | L02893 | Zara | L02876 | Warren | MHG | early Mar | Natural | Both MHG dogs, easy logistics |
| SP26-06 | MHG | L03100 | Hattie | L02940 | Buddy | MHG | early Apr | Natural | Temperament match, MHG keen |
| SP26-07 | MHG | L02828 | Velvet | L02909 | Quincy | PSD | late Mar | Chilled |   |
| SP26-08 | PSD | L02817 | Nina | L02940 | Buddy | MHG | late Mar | Chilled |   |
| SP26-09 | PSD | L03063 | Vivi | L02715 | Oscar | MHG | late Mar | Chilled |   |
| SP26-10 | PSD | L03117 | Zoe | L03072 | Waldo | PSD | late Mar | Natural |   |
| SP26-11 | CAD | L03165 | Hickory | L02909 | Quincy | PSD | mid Apr | Chilled | If she is old enough in time |
| SP26-12 | CAD | L02901 | Yoko | L02995 | Calvin | CAD | mid Apr | Natural |   |
| SP26-13 | QVP | L02687 | Etta | L02940 | Buddy | MHG | mid Mar | Chilled |   |
| SP26-14 | QVP | L02785 | Flora | L02656 | Boomer | QVP | early Mar | Frozen | First litter for her |
| SP26-15 | QVP | L02916 | Iris | L02546 | Falcon | MHG | mid Apr | Frozen |   |
