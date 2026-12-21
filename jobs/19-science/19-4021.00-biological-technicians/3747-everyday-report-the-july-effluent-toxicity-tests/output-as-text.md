# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BML-26-021\_calculation\_workbook.xlsx

[Open the file](output/BML-26-021_calculation_workbook.xlsx) · Excel workbook, 636 KB

**Sheet: Contents**

| BML-26-021 calculation workbook |   |
|---|---|
| Kettle Bend Water Reclamation Plant, outfall SD001. Test WET-26-07, July 7 to 14, 2026. Permit MN0098214. |   |
| Follows SOP-BML-012 rev. 6. Supports report BML-26-021. For QA review. |   |
| Sheet | What it holds |
| Summary | Reported values and the permit decision |
| CD bench | C. dubia bench entries as recorded |
| CD data | Young, broods and survival for each female; male left out of reproduction |
| CD survival | Fisher's exact test |
| CD reproduction | Means, assumptions, Bonferroni t-test, NOEC, LOEC, PMSD |
| CD IC25 | Smoothing, interpolation, confidence limits |
| CD bootstrap | 1,000 resamples behind the confidence limits |
| FHM counts | Fathead live counts as recorded |
| FHM weights | Fathead pan weights as recorded |
| FHM survival | Arcsine transform, assumptions, Steel's test |
| FHM growth | Biomass, assumptions, Dunnett's test, PMSD, IC25 |
| WQ CD | C. dubia daily water quality as recorded |
| WQ FHM | Fathead daily water quality as recorded |
| WQ ranges | Minimum and maximum by concentration |
| Samples | Holding times and effluent chemistry |
| RefTox | NaCl control limits |
| History | Earlier tests, this quarter, and the chloride comparison |
| Acceptability | Each criterion checked against the records |
| Critical values | SOP Tables A and B |
| Checks | Same results computed separately in Python |
| Reading the sheets |   |
| Blue text is an entry or a fixed number. Black text is a formula. Yellow marks a result or a decision. |   |
| Control = moderately hard synthetic water (MHSW). Concentrations are percent effluent. |   |
| 999 in the bootstrap column would mean an IC25 above 100%. None occurred. |   |

**Sheet: Summary**

| Summary of results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All values link to the calculation sheets. |   |   |   |   |   |   |   |
| Species | Endpoint | NOEC, % | LOEC, % | IC25, % | 95% limits, % | TUc | Basis |
| C. dubia | Survival | 100 | &gt;100 | – | – | – | Fisher's exact test |
| C. dubia | Reproduction | 40 | 70 | 63.9 | 53.6 to 73.1 | 1.6 | t-test, Bonferroni adjustment; ICp |
| Fathead minnow | Survival | 100 | &gt;100 | – | – | – | Steel's many-one rank test |
| Fathead minnow | Growth | 100 | &gt;100 | &gt;100 | – | &lt;1.0 | Dunnett's test; ICp |
| Permit MN0098214, Section 7.5 |   |   |   |   |   |   |   |
| Monitoring threshold, TUc | 2.5 |   |   |   |   |   |   |
| C. dubia TUc above threshold? | No |   |   |   |   |   |   |
| Fathead minnow TUc above threshold? | No |   |   |   |   |   |   |
| Result | NOT POSITIVE |   |   |   |   |   |   |
| IC25 that equals the threshold, % | 40 |   |   |   |   |   |   |
| Receiving water concentration, % | 40 |   |   |   |   |   |   |

**Sheet: CD bench**

| Survival and young per female, by day |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entry = live young counted and removed that day.   x = adult dead at that observation (a number before the x = young present that day).   – = no longer in test. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Copied cell for cell from WET-26-07\_Cdubia\_bench.xlsx, sheet "Young production". |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. | Day | Date | Rep 1 | Rep 2 | Rep 3 | Rep 4 | Rep 5 | Rep 6 | Rep 7 | Rep 8 | Rep 9 | Rep 10 | Init. |
| Control (MHSW) | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 4 | 0 | 0 | 5 | 0 | 5 | 0 | 0 | 4 | 0 | LR |
|   | 4 | 2026-07-11 | 0 | 5 | 6 | 0 | 4 | 0 | 8 | 3 | 0 | 5 | LR |
|   | 5 | 2026-07-12 | 10 | 9 | 0 | 11 | 0 | 12 | 13 | 0 | 12 | 0 | KS |
|   | 6 | 2026-07-13 | 15 | 0 | 11 | 14 | 10 | 14 | 0 | 10 | 15 | 11 | KS |
|   | 7 | 2026-07-14 | 0 | 14 | 17 | 0 | 14 | 0 | 0 | 13 | 0 | 14 | LR |
| 10% | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 0 | 4 | 0 | 0 | 5 | 0 | 0 | 5 | 0 | 0 | LR |
|   | 4 | 2026-07-11 | 6 | 0 | 6 | 4 | 0 | 5 | 3 | 0 | 5 | 4 | LR |
|   | 5 | 2026-07-12 | 0 | 10 | 11 | 0 | 11 | 0 | 8 | 10 | 0 | 0 | KS |
|   | 6 | 2026-07-13 | 12 | 14 | 0 | 10 | 0 | 12 | 0 | 13 | 11 | 9 | KS |
|   | 7 | 2026-07-14 | 16 | 0 | 14 | 11 | 14 | 15 | 11 | 0 | 16 | 12 | LR |
| 20% | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 0 | 0 | 5 | 0 | 4 | 0 | 0 | 0 | 0 | 5 | LR |
|   | 4 | 2026-07-11 | 4 | 5 | 0 | 3 | 0 | 6 | 0 | 5 | 4 | 0 | LR |
|   | 5 | 2026-07-12 | 0 | 10 | 12 | 0 | 11 | 0 | 0 | 0 | 7 | 11 | KS |
|   | 6 | 2026-07-13 | 11 | 0 | 15 | 11 | 13 | 12 | 0 | 10 | 0 | 0 | KS |
|   | 7 | 2026-07-14 | 14 | 13 | 0 | 13 | 0 | 15 | 0 | 12 | 9 | 16 | LR |
| 40% | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 0 | 0 | 4 | 0 | 0 | 5 | 0 | 0 | 3 | 0 | LR |
|   | 4 | 2026-07-11 | 4 | 5 | 0 | 4 | 5 | 0 | 4 | 6 | 0 | 4 | LR |
|   | 5 | 2026-07-12 | 0 | 0 | 11 | 0 | 9 | 11 | 0 | 0 | 8 | 0 | KS |
|   | 6 | 2026-07-13 | 10 | 9 | 0 | 9 | 0 | 16 | 9 | 10 | 0 | 8 | KS |
|   | 7 | 2026-07-14 | 14 | 12 | 16 | 12 | 11 | 0 | 12 | 14 | 8 | 14 | LR |
| 70% | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 0 | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 4 | LR |
|   | 4 | 2026-07-11 | 4 | 4 | 0 | 0 | 3 | 4 | 3 | 5 | 3 | 0 | LR |
|   | 5 | 2026-07-12 | 0 | 0 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 8 | KS |
|   | 6 | 2026-07-13 | 7 | 6 | 0 | 0 | 8 | 9 | 6 | 8 | 6 | 0 | KS |
|   | 7 | 2026-07-14 | 9 | 9 | x | 9 | 10 | 12 | 9 | 14 | 8 | 9 | LR |
| 100% | 1 | 2026-07-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 2 | 2026-07-09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 3 | 2026-07-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | LR |
|   | 4 | 2026-07-11 | 3 | 2 | 4 | 4 | 3 | 2 | 0 | 3 | 5 | 3 | LR |
|   | 5 | 2026-07-12 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | x | 0 | KS |
|   | 6 | 2026-07-13 | 5 | 4 | 6 | 3x | 6 | 5 | 0 | 4 | – | 6 | KS |
|   | 7 | 2026-07-14 | 6 | 6 | 7 | – | 7 | 0 | 6 | 6 | – | 6 | LR |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7/13 (day 6): 4 of 10 control females have released third brood. Continue to day 7. KS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7/14 (day 7): 9 of 10 control females have third brood. Test ended. LR |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7/14: 20% rep 7, alive, no young all week. Checked under compound scope: male. LR / confirmed KS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7/14: No fourth broods in any cup. LR |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: CD data**

| Ceriodaphnia dubia: young per female |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Days 1-7 read from "CD bench". "3x" counts as 3 young, "x" as 0. Blank repro. value = confirmed male, left out of reproduction but kept in survival. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. | Effluent, % | Rep | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | Day 6 | Day 7 | Total young | Broods | Alive at end (1/0) | Confirmed male (Y) | Repro. value used | Conc. mean |
| Control | 0 | 1 | 0 | 0 | 4 | 0 | 10 | 15 | 0 | 29 | 3 | 1 |   | 29 | 28.8 |
| Control | 0 | 2 | 0 | 0 | 0 | 5 | 9 | 0 | 14 | 28 | 3 | 1 |   | 28 | 28.8 |
| Control | 0 | 3 | 0 | 0 | 0 | 6 | 0 | 11 | 17 | 34 | 3 | 1 |   | 34 | 28.8 |
| Control | 0 | 4 | 0 | 0 | 5 | 0 | 11 | 14 | 0 | 30 | 3 | 1 |   | 30 | 28.8 |
| Control | 0 | 5 | 0 | 0 | 0 | 4 | 0 | 10 | 14 | 28 | 3 | 1 |   | 28 | 28.8 |
| Control | 0 | 6 | 0 | 0 | 5 | 0 | 12 | 14 | 0 | 31 | 3 | 1 |   | 31 | 28.8 |
| Control | 0 | 7 | 0 | 0 | 0 | 8 | 13 | 0 | 0 | 21 | 2 | 1 |   | 21 | 28.8 |
| Control | 0 | 8 | 0 | 0 | 0 | 3 | 0 | 10 | 13 | 26 | 3 | 1 |   | 26 | 28.8 |
| Control | 0 | 9 | 0 | 0 | 4 | 0 | 12 | 15 | 0 | 31 | 3 | 1 |   | 31 | 28.8 |
| Control | 0 | 10 | 0 | 0 | 0 | 5 | 0 | 11 | 14 | 30 | 3 | 1 |   | 30 | 28.8 |
| 10% | 10 | 1 | 0 | 0 | 0 | 6 | 0 | 12 | 16 | 34 | 3 | 1 |   | 34 | 28.7 |
| 10% | 10 | 2 | 0 | 0 | 4 | 0 | 10 | 14 | 0 | 28 | 3 | 1 |   | 28 | 28.7 |
| 10% | 10 | 3 | 0 | 0 | 0 | 6 | 11 | 0 | 14 | 31 | 3 | 1 |   | 31 | 28.7 |
| 10% | 10 | 4 | 0 | 0 | 0 | 4 | 0 | 10 | 11 | 25 | 3 | 1 |   | 25 | 28.7 |
| 10% | 10 | 5 | 0 | 0 | 5 | 0 | 11 | 0 | 14 | 30 | 3 | 1 |   | 30 | 28.7 |
| 10% | 10 | 6 | 0 | 0 | 0 | 5 | 0 | 12 | 15 | 32 | 3 | 1 |   | 32 | 28.7 |
| 10% | 10 | 7 | 0 | 0 | 0 | 3 | 8 | 0 | 11 | 22 | 3 | 1 |   | 22 | 28.7 |
| 10% | 10 | 8 | 0 | 0 | 5 | 0 | 10 | 13 | 0 | 28 | 3 | 1 |   | 28 | 28.7 |
| 10% | 10 | 9 | 0 | 0 | 0 | 5 | 0 | 11 | 16 | 32 | 3 | 1 |   | 32 | 28.7 |
| 10% | 10 | 10 | 0 | 0 | 0 | 4 | 0 | 9 | 12 | 25 | 3 | 1 |   | 25 | 28.7 |
| 20% | 20 | 1 | 0 | 0 | 0 | 4 | 0 | 11 | 14 | 29 | 3 | 1 |   | 29 | 28.4444 |
| 20% | 20 | 2 | 0 | 0 | 0 | 5 | 10 | 0 | 13 | 28 | 3 | 1 |   | 28 | 28.4444 |
| 20% | 20 | 3 | 0 | 0 | 5 | 0 | 12 | 15 | 0 | 32 | 3 | 1 |   | 32 | 28.4444 |
| 20% | 20 | 4 | 0 | 0 | 0 | 3 | 0 | 11 | 13 | 27 | 3 | 1 |   | 27 | 28.4444 |
| 20% | 20 | 5 | 0 | 0 | 4 | 0 | 11 | 13 | 0 | 28 | 3 | 1 |   | 28 | 28.4444 |
| 20% | 20 | 6 | 0 | 0 | 0 | 6 | 0 | 12 | 15 | 33 | 3 | 1 |   | 33 | 28.4444 |
| 20% | 20 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | Y |   | 28.4444 |
| 20% | 20 | 8 | 0 | 0 | 0 | 5 | 0 | 10 | 12 | 27 | 3 | 1 |   | 27 | 28.4444 |
| 20% | 20 | 9 | 0 | 0 | 0 | 4 | 7 | 0 | 9 | 20 | 3 | 1 |   | 20 | 28.4444 |
| 20% | 20 | 10 | 0 | 0 | 5 | 0 | 11 | 0 | 16 | 32 | 3 | 1 |   | 32 | 28.4444 |
| 40% | 40 | 1 | 0 | 0 | 0 | 4 | 0 | 10 | 14 | 28 | 3 | 1 |   | 28 | 26.7 |
| 40% | 40 | 2 | 0 | 0 | 0 | 5 | 0 | 9 | 12 | 26 | 3 | 1 |   | 26 | 26.7 |
| 40% | 40 | 3 | 0 | 0 | 4 | 0 | 11 | 0 | 16 | 31 | 3 | 1 |   | 31 | 26.7 |
| 40% | 40 | 4 | 0 | 0 | 0 | 4 | 0 | 9 | 12 | 25 | 3 | 1 |   | 25 | 26.7 |
| 40% | 40 | 5 | 0 | 0 | 0 | 5 | 9 | 0 | 11 | 25 | 3 | 1 |   | 25 | 26.7 |
| 40% | 40 | 6 | 0 | 0 | 5 | 0 | 11 | 16 | 0 | 32 | 3 | 1 |   | 32 | 26.7 |
| 40% | 40 | 7 | 0 | 0 | 0 | 4 | 0 | 9 | 12 | 25 | 3 | 1 |   | 25 | 26.7 |
| 40% | 40 | 8 | 0 | 0 | 0 | 6 | 0 | 10 | 14 | 30 | 3 | 1 |   | 30 | 26.7 |
| 40% | 40 | 9 | 0 | 0 | 3 | 0 | 8 | 0 | 8 | 19 | 3 | 1 |   | 19 | 26.7 |
| 40% | 40 | 10 | 0 | 0 | 0 | 4 | 0 | 8 | 14 | 26 | 3 | 1 |   | 26 | 26.7 |
| 70% | 70 | 1 | 0 | 0 | 0 | 4 | 0 | 7 | 9 | 20 | 3 | 1 |   | 20 | 20.3 |
| 70% | 70 | 2 | 0 | 0 | 0 | 4 | 0 | 6 | 9 | 19 | 3 | 1 |   | 19 | 20.3 |
| 70% | 70 | 3 | 0 | 0 | 5 | 0 | 8 | 0 | 0 | 13 | 2 | 0 |   | 13 | 20.3 |
| 70% | 70 | 4 | 0 | 0 | 5 | 0 | 8 | 0 | 9 | 22 | 3 | 1 |   | 22 | 20.3 |
| 70% | 70 | 5 | 0 | 0 | 0 | 3 | 0 | 8 | 10 | 21 | 3 | 1 |   | 21 | 20.3 |
| 70% | 70 | 6 | 0 | 0 | 0 | 4 | 0 | 9 | 12 | 25 | 3 | 1 |   | 25 | 20.3 |
| 70% | 70 | 7 | 0 | 0 | 0 | 3 | 0 | 6 | 9 | 18 | 3 | 1 |   | 18 | 20.3 |
| 70% | 70 | 8 | 0 | 0 | 0 | 5 | 0 | 8 | 14 | 27 | 3 | 1 |   | 27 | 20.3 |
| 70% | 70 | 9 | 0 | 0 | 0 | 3 | 0 | 6 | 8 | 17 | 3 | 1 |   | 17 | 20.3 |
| 70% | 70 | 10 | 0 | 0 | 4 | 0 | 8 | 0 | 9 | 21 | 3 | 1 |   | 21 | 20.3 |
| 100% | 100 | 1 | 0 | 0 | 0 | 3 | 0 | 5 | 6 | 14 | 3 | 1 |   | 14 | 11.6 |
| 100% | 100 | 2 | 0 | 0 | 0 | 2 | 0 | 4 | 6 | 12 | 3 | 1 |   | 12 | 11.6 |
| 100% | 100 | 3 | 0 | 0 | 0 | 4 | 0 | 6 | 7 | 17 | 3 | 1 |   | 17 | 11.6 |
| 100% | 100 | 4 | 0 | 0 | 0 | 4 | 0 | 3 | 0 | 7 | 2 | 0 |   | 7 | 11.6 |
| 100% | 100 | 5 | 0 | 0 | 0 | 3 | 0 | 6 | 7 | 16 | 3 | 1 |   | 16 | 11.6 |
| 100% | 100 | 6 | 0 | 0 | 0 | 2 | 0 | 5 | 0 | 7 | 2 | 1 |   | 7 | 11.6 |
| 100% | 100 | 7 | 0 | 0 | 0 | 0 | 4 | 0 | 6 | 10 | 2 | 1 |   | 10 | 11.6 |

… (3 more rows and more columns in the original file)

**Sheet: CD survival**

| Ceriodaphnia dubia: survival |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fisher's exact test, one-tailed, each concentration against the control. All 60 organisms are scored, the male included. |   |   |   |   |   |   |
| Conc. | Started | Alive | Dead | Survival, % | Fisher's p | Significant at 0.05? |
| Control | 10 | 10 | 0 | 100 | – | – |
| 10% | 10 | 10 | 0 | 100 | 1 | No |
| 20% | 10 | 10 | 0 | 100 | 1 | No |
| 40% | 10 | 10 | 0 | 100 | 1 | No |
| 70% | 10 | 9 | 1 | 90 | 0.5 | No |
| 100% | 10 | 8 | 2 | 80 | 0.2368 | No |
| p = probability of at least this many of the deaths falling in the test concentration. With no control deaths, this is the single hypergeometric term shown. |   |   |   |   |   |   |
| NOEC, % | 100 |   |   |   |   |   |
| LOEC, % | &gt;100 |   |   |   |   |   |

**Sheet: CD reproduction**

| Ceriodaphnia dubia: reproduction, hypothesis test |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 59 females. No concentration is dropped, because none had a significant effect on survival. |   |   |   |   |   |   |   |   |   |   |   |
| Conc. | n | Mean young | SD | CV, % | Min | Max | Reduction from control, % | Variance | t | p × 5 (Bonferroni) | Significant? |
| Control | 10 | 28.8 | 3.4897 | 12.1169 | 21 | 34 | 0 | 12.1778 |   |   |   |
| 10% | 10 | 28.7 | 3.802 | 13.2475 | 22 | 34 | 0.3472 | 14.4556 | 0.058 | 1 | No |
| 20% | 9 | 28.4444 | 3.9087 | 13.7415 | 20 | 33 | 1.2346 | 15.2778 | 0.2006 | 1 | No |
| 40% | 10 | 26.7 | 3.7727 | 14.13 | 19 | 32 | 7.2917 | 14.2333 | 1.2174 | 0.5721 | No |
| 70% | 10 | 20.3 | 3.9735 | 19.574 | 13 | 27 | 29.5139 | 15.7889 | 4.9276 | 0 | Yes |
| 100% | 10 | 11.6 | 4.1687 | 35.9368 | 5 | 17 | 59.7222 | 17.3778 | 9.9711 | 0 | Yes |
| Error mean square, decision and PMSD |   |   |   |   |   |   |   |   |   |   |   |
| Error sum of squares |   | 788.522 |   |   |   |   |   |   |   |   |   |
| Total n |   | 59 |   |   |   |   |   |   |   |   |   |
| Error df |   | 53 |   |   |   |   |   |   |   |   |   |
| Error mean square |   | 14.8778 |   |   |   |   |   |   |   |   |   |
| k, concentrations compared |   | 5 |   |   |   |   |   |   |   |   |   |
| Critical t (SOP Table A) |   | 2.4 |   |   |   |   |   |   |   |   |   |
| Test used |   | Bonferroni t |   |   |   |   |   |   |   |   |   |
| PMSD, n per group |   | 10 |   |   |   |   |   |   |   |   |   |
| MSD, young per female |   | 4.14 |   |   |   |   |   |   |   |   |   |
| PMSD, % of control |   | 14.3748 |   |   |   |   |   |   |   |   |   |
| PMSD inside 13 to 47%? |   | Yes |   |   |   |   |   |   |   |   |   |
| NOEC, % |   | 40 |   |   |   |   |   |   |   |   |   |
| LOEC, % |   | 70 |   |   |   |   |   |   |   |   |   |
| Equality of variance: Bartlett's test |   |   |   |   |   |   |   |   |   |   |   |
| N |   | 59 |   |   |   |   |   |   |   |   |   |
| Groups |   | 6 |   |   |   |   |   |   |   |   |   |
| Pooled variance |   | 14.8778 |   |   |   |   |   |   |   |   |   |
| Numerator |   | 0.3149 |   |   |   |   |   |   |   |   |   |
| Correction factor |   | 1.0441 |   |   |   |   |   |   |   |   |   |
| Chi-square |   | 0.3016 |   |   |   |   |   |   |   |   |   |
| p |   | 0.9976 |   |   |   |   |   |   |   |   |   |
| Equal at α = 0.01? |   | Yes |   |   |   |   |   |   |   |   |   |
| Normality: Shapiro-Wilk on the pooled residuals (Royston approximation, algorithm AS R94) |   |   |   |   |   |   |   |   |   |   |   |
| i | Sorted residual | Normal score m | Coefficient a | a × residual |   |   |   |   |   |   |   |
| 1 | -8.4444 | -2.3062 | -0.3307 | 2.7928 |   | n | 59 |   |   |   |   |
| 2 | -7.8 | -1.92 | -0.2545 | 1.9854 |   | Σm² | 56.1245 |   |   |   |   |
| 3 | -7.7 | -1.7028 | -0.2227 | 1.7144 |   | u = 1/√n | 0.1302 |   |   |   |   |
| 4 | -7.3 | -1.5449 | -0.202 | 1.4747 |   | a(n) | 0.3307 |   |   |   |   |
| 5 | -6.7 | -1.4182 | -0.1854 | 1.2425 |   | a(n-1) | 0.2545 |   |   |   |   |
| 6 | -6.6 | -1.311 | -0.1714 | 1.1314 |   | φ | 58.4878 |   |   |   |   |
| 7 | -4.6 | -1.2169 | -0.1591 | 0.732 |   | W | 0.9638 |   |   |   |   |
| 8 | -4.6 | -1.1326 | -0.1481 | 0.6812 |   | Mean of ln(1-W) | -3.9821 |   |   |   |   |
| 9 | -3.7 | -1.0556 | -0.138 | 0.5107 |   | SD of ln(1-W) | 0.4644 |   |   |   |   |
| 10 | -3.7 | -0.9844 | -0.1287 | 0.4763 |   | z | 1.4293 |   |   |   |   |
| 11 | -3.3 | -0.9179 | -0.12 | 0.3961 |   | p | 0.0765 |   |   |   |   |
| 12 | -2.8 | -0.8553 | -0.1118 | 0.3131 |   | Normal at α = 0.01? | Yes |   |   |   |   |
| 13 | -2.3 | -0.7958 | -0.1041 | 0.2393 |   |   |   |   |   |   |   |
| 14 | -1.7 | -0.739 | -0.0966 | 0.1643 |   |   |   |   |   |   |   |
| 15 | -1.7 | -0.6845 | -0.0895 | 0.1522 |   |   |   |   |   |   |   |
| 16 | -1.7 | -0.6319 | -0.0826 | 0.1405 |   |   |   |   |   |   |   |
| 17 | -1.6 | -0.5811 | -0.076 | 0.1216 |   |   |   |   |   |   |   |
| 18 | -1.4444 | -0.5317 | -0.0695 | 0.1004 |   |   |   |   |   |   |   |
| 19 | -1.4444 | -0.4836 | -0.0632 | 0.0913 |   |   |   |   |   |   |   |
| 20 | -1.3 | -0.4365 | -0.0571 | 0.0742 |   |   |   |   |   |   |   |
| 21 | -0.8 | -0.3905 | -0.0511 | 0.0408 |   |   |   |   |   |   |   |
| 22 | -0.8 | -0.3452 | -0.0451 | 0.0361 |   |   |   |   |   |   |   |
| 23 | -0.7 | -0.3006 | -0.0393 | 0.0275 |   |   |   |   |   |   |   |
| 24 | -0.7 | -0.2566 | -0.0336 | 0.0235 |   |   |   |   |   |   |   |
| 25 | -0.7 | -0.2131 | -0.0279 | 0.0195 |   |   |   |   |   |   |   |
| 26 | -0.7 | -0.17 | -0.0222 | 0.0156 |   |   |   |   |   |   |   |

… (33 more rows in the original file)

**Sheet: CD IC25**

| Ceriodaphnia dubia: reproduction IC25 |   |   |   |   |
|---|---|---|---|---|
| Linear interpolation (EPA ICp method). |   |   |   |   |
| Conc. | Effluent, % | Mean young | Smoothed mean | % of smoothed control |
| Control | 0 | 28.8 | 28.8 | 100 |
| 10% | 10 | 28.7 | 28.7 | 99.6528 |
| 20% | 20 | 28.4444 | 28.4444 | 98.7654 |
| 40% | 40 | 26.7 | 26.7 | 92.7083 |
| 70% | 70 | 20.3 | 20.3 | 70.4861 |
| 100% | 100 | 11.6 | 11.6 | 40.2778 |
| Point estimate and confidence limits |   |   |   |   |
| Target = 75% of smoothed control |   | 21.6 |   |   |
| Smoothed mean at 100% above target? |   | No |   |   |
| IC25, % effluent |   | 63.9062 |   |   |
| IC25, three significant figures |   | 63.9 |   |   |
| TUc = 100/IC25 |   | 1.6 |   |   |
| Lower 95% bootstrap limit |   | 53.5805 |   |   |
| Upper 95% bootstrap limit |   | 73.1003 |   |   |
| Resamples |   | 1000 |   |   |
| Resamples with IC25 &gt;100% |   | 0 |   |   |
| Worked step: the target lies between the 40% and 70% smoothed means. IC25 = 40 + (mean40 – target) × 30 / (mean40 – mean70). |   |   |   |   |
| The means already fall at every step, so smoothing changes nothing here. |   |   |   |   |

**Sheet: CD bootstrap**

| Ceriodaphnia dubia: bootstrap of the IC25 (1,000 resamples) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row redraws the females within each concentration, with replacement. The blue numbers are how many times each female was drawn (fixed; NumPy PCG64, seed 26021). Means, smoothing and IC25 are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Concentration | Control | Control | Control | Control | Control | Control | Control | Control | Control | Control | 10% | 10% | 10% | 10% | 10% |
| Rep | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 1 | 2 | 3 | 4 | 5 |
| Young | 29 | 28 | 34 | 30 | 28 | 31 | 21 | 26 | 31 | 30 | 34 | 28 | 31 | 25 | 30 |
| Resample |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2 | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 2 | 0 | 0 | 2 | 1 | 3 | 0 |
| 2 | 1 | 1 | 2 | 0 | 0 | 3 | 1 | 0 | 2 | 0 | 0 | 1 | 0 | 3 | 0 |
| 3 | 3 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | 2 | 1 | 2 | 1 | 0 | 2 | 0 |
| 4 | 0 | 0 | 2 | 1 | 1 | 1 | 0 | 1 | 4 | 0 | 1 | 2 | 3 | 2 | 0 |
| 5 | 1 | 1 | 1 | 2 | 2 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 2 | 2 |
| 6 | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 3 | 1 | 1 | 2 | 0 | 1 |
| 7 | 1 | 1 | 1 | 3 | 1 | 0 | 1 | 1 | 0 | 1 | 2 | 1 | 0 | 1 | 1 |
| 8 | 1 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 1 | 2 | 1 | 3 | 1 | 1 | 1 |
| 9 | 1 | 1 | 0 | 0 | 4 | 2 | 1 | 0 | 1 | 0 | 2 | 1 | 2 | 1 | 2 |
| 10 | 1 | 2 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 2 | 1 | 1 | 2 |
| 11 | 2 | 2 | 0 | 1 | 0 | 0 | 2 | 2 | 0 | 1 | 1 | 1 | 3 | 0 | 0 |
| 12 | 0 | 1 | 1 | 2 | 0 | 1 | 2 | 1 | 2 | 0 | 2 | 2 | 2 | 0 | 0 |
| 13 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 3 | 1 | 0 | 1 | 3 | 1 |
| 14 | 2 | 1 | 1 | 0 | 0 | 3 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 2 | 0 |
| 15 | 0 | 1 | 1 | 0 | 1 | 2 | 0 | 1 | 4 | 0 | 1 | 1 | 0 | 0 | 0 |
| 16 | 1 | 2 | 2 | 0 | 1 | 0 | 0 | 1 | 3 | 0 | 2 | 0 | 1 | 0 | 1 |
| 17 | 0 | 3 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 2 | 2 | 2 | 1 | 0 | 1 |
| 18 | 0 | 3 | 1 | 1 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 1 | 3 | 1 |
| 19 | 2 | 1 | 0 | 0 | 2 | 2 | 2 | 0 | 1 | 0 | 0 | 3 | 0 | 2 | 0 |
| 20 | 0 | 2 | 0 | 0 | 1 | 2 | 3 | 0 | 0 | 2 | 0 | 3 | 2 | 0 | 1 |
| 21 | 0 | 0 | 1 | 0 | 1 | 2 | 3 | 2 | 1 | 0 | 1 | 0 | 2 | 1 | 0 |
| 22 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 4 | 2 | 1 | 1 | 2 | 1 | 0 | 0 |
| 23 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | 1 | 3 |
| 24 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 2 | 1 | 2 | 3 | 0 | 0 | 1 | 1 |
| 25 | 0 | 2 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 4 | 3 | 0 | 1 | 1 | 1 |
| 26 | 0 | 1 | 0 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0 | 2 | 0 | 1 |
| 27 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 4 | 0 | 2 | 0 | 0 | 2 |
| 28 | 2 | 2 | 0 | 0 | 1 | 1 | 0 | 3 | 1 | 0 | 2 | 2 | 1 | 2 | 0 |
| 29 | 1 | 5 | 1 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 2 | 1 | 0 | 2 | 0 |
| 30 | 0 | 2 | 1 | 2 | 0 | 0 | 2 | 1 | 1 | 1 | 2 | 0 | 1 | 1 | 1 |
| 31 | 2 | 0 | 0 | 1 | 1 | 0 | 2 | 2 | 1 | 1 | 3 | 0 | 1 | 1 | 0 |
| 32 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 2 | 2 | 3 | 0 | 1 | 0 | 1 |
| 33 | 0 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 1 | 3 | 1 | 0 | 2 | 2 | 1 |
| 34 | 2 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 0 | 0 | 0 | 1 | 2 | 1 | 1 |
| 35 | 2 | 0 | 1 | 0 | 1 | 0 | 4 | 1 | 1 | 0 | 0 | 0 | 2 | 1 | 0 |
| 36 | 2 | 2 | 0 | 2 | 0 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| 37 | 1 | 0 | 0 | 2 | 0 | 2 | 1 | 0 | 2 | 2 | 0 | 0 | 1 | 0 | 1 |
| 38 | 1 | 0 | 2 | 1 | 2 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 2 | 2 |
| 39 | 3 | 0 | 1 | 1 | 1 | 1 | 0 | 2 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| 40 | 2 | 0 | 2 | 1 | 2 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 1 | 1 | 0 |
| 41 | 1 | 0 | 1 | 2 | 1 | 2 | 0 | 1 | 1 | 1 | 0 | 2 | 2 | 1 | 0 |
| 42 | 1 | 1 | 2 | 1 | 2 | 0 | 1 | 1 | 1 | 0 | 2 | 1 | 3 | 2 | 0 |
| 43 | 1 | 0 | 0 | 3 | 1 | 0 | 1 | 2 | 2 | 0 | 2 | 1 | 2 | 1 | 1 |
| 44 | 2 | 2 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 3 | 0 | 0 | 4 | 0 | 0 |
| 45 | 0 | 0 | 1 | 1 | 1 | 0 | 3 | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 2 |
| 46 | 1 | 1 | 2 | 1 | 0 | 1 | 3 | 0 | 0 | 1 | 0 | 2 | 2 | 0 | 0 |
| 47 | 1 | 1 | 1 | 1 | 0 | 3 | 1 | 1 | 1 | 0 | 3 | 0 | 0 | 0 | 2 |
| 48 | 1 | 1 | 1 | 2 | 0 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 1 | 0 |
| 49 | 1 | 0 | 1 | 0 | 2 | 1 | 1 | 1 | 2 | 1 | 0 | 1 | 1 | 1 | 2 |
| 50 | 0 | 2 | 1 | 1 | 2 | 1 | 2 | 0 | 0 | 1 | 0 | 2 | 1 | 2 | 0 |
| 51 | 2 | 0 | 1 | 1 | 0 | 1 | 3 | 0 | 0 | 2 | 2 | 0 | 2 | 0 | 2 |
| 52 | 2 | 2 | 0 | 0 | 1 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| 53 | 1 | 2 | 2 | 1 | 0 | 0 | 2 | 1 | 1 | 0 | 4 | 2 | 1 | 0 | 1 |
| 54 | 1 | 2 | 0 | 0 | 0 | 1 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |

… (946 more rows and more columns in the original file)

**Sheet: FHM counts**

| Live larvae per beaker |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 10 larvae loaded per beaker on day 0. Dead larvae removed at each renewal. |   |   |   |   |   |   |   |   |   |
| Copied cell for cell from WET-26-07\_FHM\_bench.xlsx, sheet "Daily live counts". |   |   |   |   |   |   |   |   |   |
| Conc. | Rep | Day 0<br>7/7 | Day 1<br>7/8 | Day 2<br>7/9 | Day 3<br>7/10 | Day 4<br>7/11 | Day 5<br>7/12 | Day 6<br>7/13 | Day 7<br>7/14 |
| Control (MHSW) | A | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | B | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | C | 10 | 10 | 10 | 10 | 9 | 9 | 9 | 9 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 10% | A | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | B | 10 | 10 | 10 | 9 | 9 | 9 | 9 | 9 |
|   | C | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 20% | A | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | B | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | C | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 9 | 9 |
| 40% | A | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | B | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | C | 10 | 10 | 10 | 10 | 10 | 9 | 9 | 9 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 70% | A | 10 | 10 | 9 | 9 | 9 | 9 | 9 | 9 |
|   | B | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | C | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| 100% | A | 10 | 10 | 10 | 9 | 9 | 9 | 9 | 9 |
|   | B | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
|   | C | 10 | 10 | 10 | 10 | 10 | 9 | 9 | 9 |
|   | D | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Initials |   | KS | LR | LR | KS | KS | KS | KS | LR |
| No abnormal swimming or deformities seen. KS |   |   |   |   |   |   |   |   |   |

**Sheet: FHM weights**

| Larval dry weights |   |   |   |   |   |
|---|---|---|---|---|---|
| Surviving larvae rinsed and pooled by beaker 7/14. Dried 60 °C, 24 h. Desiccated 1 h. Weighed 7/15/2026, balance MX5 #1, KS. |   |   |   |   |   |
| Copied cell for cell from WET-26-07\_FHM\_bench.xlsx, sheet "Dry weights". |   |   |   |   |   |
| Conc. | Rep | Pan no. | Larvae in pan | Pan tare, mg | Pan + dry larvae, mg |
| Control (MHSW) | A | 1 | 10 | 24.62 | 31.05 |
|   | B | 2 | 10 | 24.05 | 29.57 |
|   | C | 3 | 9 | 24.76 | 30.8 |
|   | D | 4 | 10 | 23.72 | 30.6 |
| 10% | A | 5 | 10 | 22.71 | 28.92 |
|   | B | 6 | 9 | 25.39 | 30.86 |
|   | C | 7 | 10 | 24.52 | 31.46 |
|   | D | 8 | 10 | 24.27 | 30.75 |
| 20% | A | 9 | 10 | 23.39 | 29.22 |
|   | B | 10 | 10 | 23.37 | 29.73 |
|   | C | 11 | 10 | 24.98 | 32.03 |
|   | D | 12 | 9 | 23.19 | 29.1 |
| 40% | A | 13 | 10 | 23.25 | 29.82 |
|   | B | 14 | 10 | 24.12 | 30.24 |
|   | C | 15 | 9 | 25.01 | 30.39 |
|   | D | 16 | 10 | 23.8 | 30.59 |
| 70% | A | 17 | 9 | 24.93 | 30.19 |
|   | B | 18 | 10 | 24.48 | 30.52 |
|   | C | 19 | 10 | 23.23 | 29.85 |
|   | D | 20 | 10 | 23.75 | 29.68 |
| 100% | A | 21 | 9 | 23.93 | 28.95 |
|   | B | 22 | 10 | 25.35 | 31.66 |
|   | C | 23 | 9 | 22.62 | 28.19 |
|   | D | 24 | 10 | 24.52 | 30.26 |
| Blank pan | – | 25 | 0 | 23.87 | 23.87 |
| Balance check, 20 mg class 1 weight: 20.00 before, 20.00 after. KS |   |   |   |   |   |

**Sheet: FHM survival**

| Fathead minnow: 7-day survival |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Arcsine square root transform, then the SOP decision path. Ranks use the number alive, which keeps the same order as the transformed values. |   |   |   |   |   |   |   |   |
| Conc. | Rep | Loaded | Alive, day 7 | Proportion alive | Arcsine √p | Conc. mean | Residual | Rank with control |
| Control | A | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | – |
| Control | B | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | – |
| Control | C | 10 | 9 | 0.9 | 1.249 | 1.3713 | -0.1222 | – |
| Control | D | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | – |
| 10% | A | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 10% | B | 10 | 9 | 0.9 | 1.249 | 1.3713 | -0.1222 | 1.5 |
| 10% | C | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 10% | D | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 20% | A | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 20% | B | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 20% | C | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 20% | D | 10 | 9 | 0.9 | 1.249 | 1.3713 | -0.1222 | 1.5 |
| 40% | A | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 40% | B | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 40% | C | 10 | 9 | 0.9 | 1.249 | 1.3713 | -0.1222 | 1.5 |
| 40% | D | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 70% | A | 10 | 9 | 0.9 | 1.249 | 1.3713 | -0.1222 | 1.5 |
| 70% | B | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 70% | C | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 70% | D | 10 | 10 | 1 | 1.412 | 1.3713 | 0.0407 | 5.5 |
| 100% | A | 10 | 9 | 0.9 | 1.249 | 1.3305 | -0.0815 | 2 |
| 100% | B | 10 | 10 | 1 | 1.412 | 1.3305 | 0.0815 | 6 |
| 100% | C | 10 | 9 | 0.9 | 1.249 | 1.3305 | -0.0815 | 2 |
| 100% | D | 10 | 10 | 1 | 1.412 | 1.3305 | 0.0815 | 6 |
| Conc. | n | Mean survival, % | SD, % | Mean arcsine | Variance | Rank sum | Critical rank sum | Significant? |
| Control | 4 | 97.5 | 5 | 1.3713 | 0.0066 |   |   |   |
| 10% | 4 | 97.5 | 5 | 1.3713 | 0.0066 | 18 | 10 | No |
| 20% | 4 | 97.5 | 5 | 1.3713 | 0.0066 | 18 | 10 | No |
| 40% | 4 | 97.5 | 5 | 1.3713 | 0.0066 | 18 | 10 | No |
| 70% | 4 | 97.5 | 5 | 1.3713 | 0.0066 | 18 | 10 | No |
| 100% | 4 | 95 | 5.7735 | 1.3305 | 0.0089 | 16 | 10 | No |
| Test used | Steel |   |   |   |   |   |   |   |
| NOEC, % | 100 |   |   |   |   |   |   |   |
| LOEC, % | &gt;100 |   |   |   |   |   |   |   |
| Equality of variance: Bartlett's test |   |   |   |   |   |   |   |   |
| N |   | 24 |   |   |   |   |   |   |
| Groups |   | 6 |   |   |   |   |   |   |
| Pooled variance |   | 0.007 |   |   |   |   |   |   |
| Numerator |   | 0.1102 |   |   |   |   |   |   |
| Correction factor |   | 1.1296 |   |   |   |   |   |   |
| Chi-square |   | 0.0975 |   |   |   |   |   |   |
| p |   | 0.9998 |   |   |   |   |   |   |
| Equal at α = 0.01? |   | Yes |   |   |   |   |   |   |
| Normality: Shapiro-Wilk on the pooled residuals (Royston approximation, algorithm AS R94) |   |   |   |   |   |   |   |   |
| i | Sorted residual | Normal score m | Coefficient a | a × residual |   |   |   |   |
| 1 | -0.1222 | -1.9469 | -0.4475 | 0.0547 |   | n | 24 |   |
| 2 | -0.1222 | -1.4984 | -0.313 | 0.0383 |   | Σm² | 21.5481 |   |
| 3 | -0.1222 | -1.2359 | -0.255 | 0.0312 |   | u = 1/√n | 0.2041 |   |
| 4 | -0.1222 | -1.0386 | -0.2143 | 0.0262 |   | a(n) | 0.4475 |   |
| 5 | -0.1222 | -0.8752 | -0.1806 | 0.0221 |   | a(n-1) | 0.313 |   |
| 6 | -0.0815 | -0.7324 | -0.1511 | 0.0123 |   | φ | 23.4863 |   |
| 7 | -0.0815 | -0.6032 | -0.1245 | 0.0101 |   | W | 0.6877 |   |
| 8 | 0.0407 | -0.4833 | -0.0997 | -0.0041 |   | Mean of ln(1-W) | -3.2949 |   |
| 9 | 0.0407 | -0.3701 | -0.0764 | -0.0031 |   | SD of ln(1-W) | 0.4904 |   |
| 10 | 0.0407 | -0.2614 | -0.0539 | -0.0022 |   | z | 4.3455 |   |
| 11 | 0.0407 | -0.1557 | -0.0321 | -0.0013 |   | p | 0 |   |
| 12 | 0.0407 | -0.0517 | -0.0107 | -0.0004 |   | Normal at α = 0.01? | No |   |

… (12 more rows in the original file)

**Sheet: FHM growth**

| Fathead minnow: growth (dry biomass per original larva) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Biomass = (pan with larvae – tare) ÷ 10 larvae loaded. |   |   |   |   |   |   |   |   |   |   |
| Conc. | Rep | Tare, mg | Pan + larvae, mg | Dry weight, mg | Larvae loaded | Biomass, mg per original larva | Survivors weighed | Weight per survivor, mg | Conc. mean | Residual |
| Control | A | 24.62 | 31.05 | 6.43 | 10 | 0.643 | 10 | 0.643 | 0.6218 | 0.0213 |
| Control | B | 24.05 | 29.57 | 5.52 | 10 | 0.552 | 10 | 0.552 | 0.6218 | -0.0698 |
| Control | C | 24.76 | 30.8 | 6.04 | 10 | 0.604 | 9 | 0.6711 | 0.6218 | -0.0178 |
| Control | D | 23.72 | 30.6 | 6.88 | 10 | 0.688 | 10 | 0.688 | 0.6218 | 0.0663 |
| 10% | A | 22.71 | 28.92 | 6.21 | 10 | 0.621 | 10 | 0.621 | 0.6275 | -0.0065 |
| 10% | B | 25.39 | 30.86 | 5.47 | 10 | 0.547 | 9 | 0.6078 | 0.6275 | -0.0805 |
| 10% | C | 24.52 | 31.46 | 6.94 | 10 | 0.694 | 10 | 0.694 | 0.6275 | 0.0665 |
| 10% | D | 24.27 | 30.75 | 6.48 | 10 | 0.648 | 10 | 0.648 | 0.6275 | 0.0205 |
| 20% | A | 23.39 | 29.22 | 5.83 | 10 | 0.583 | 10 | 0.583 | 0.6288 | -0.0458 |
| 20% | B | 23.37 | 29.73 | 6.36 | 10 | 0.636 | 10 | 0.636 | 0.6288 | 0.0072 |
| 20% | C | 24.98 | 32.03 | 7.05 | 10 | 0.705 | 10 | 0.705 | 0.6288 | 0.0763 |
| 20% | D | 23.19 | 29.1 | 5.91 | 10 | 0.591 | 9 | 0.6567 | 0.6288 | -0.0377 |
| 40% | A | 23.25 | 29.82 | 6.57 | 10 | 0.657 | 10 | 0.657 | 0.6215 | 0.0355 |
| 40% | B | 24.12 | 30.24 | 6.12 | 10 | 0.612 | 10 | 0.612 | 0.6215 | -0.0095 |
| 40% | C | 25.01 | 30.39 | 5.38 | 10 | 0.538 | 9 | 0.5978 | 0.6215 | -0.0835 |
| 40% | D | 23.8 | 30.59 | 6.79 | 10 | 0.679 | 10 | 0.679 | 0.6215 | 0.0575 |
| 70% | A | 24.93 | 30.19 | 5.26 | 10 | 0.526 | 9 | 0.5844 | 0.5962 | -0.0702 |
| 70% | B | 24.48 | 30.52 | 6.04 | 10 | 0.604 | 10 | 0.604 | 0.5962 | 0.0077 |
| 70% | C | 23.23 | 29.85 | 6.62 | 10 | 0.662 | 10 | 0.662 | 0.5962 | 0.0658 |
| 70% | D | 23.75 | 29.68 | 5.93 | 10 | 0.593 | 10 | 0.593 | 0.5962 | -0.0033 |
| 100% | A | 23.93 | 28.95 | 5.02 | 10 | 0.502 | 9 | 0.5578 | 0.566 | -0.064 |
| 100% | B | 25.35 | 31.66 | 6.31 | 10 | 0.631 | 10 | 0.631 | 0.566 | 0.065 |
| 100% | C | 22.62 | 28.19 | 5.57 | 10 | 0.557 | 9 | 0.6189 | 0.566 | -0.009 |
| 100% | D | 24.52 | 30.26 | 5.74 | 10 | 0.574 | 10 | 0.574 | 0.566 | 0.008 |
| Survivors weighed match day-7 counts? |   |   |   | Yes |   |   |   |   |   |   |
| Conc. | n | Mean, mg | SD | CV, % | Min | Max | Reduction from control, % | Variance | t | Significant? |
| Control | 4 | 0.6218 | 0.0578 | 9.2955 | 0.552 | 0.688 | 0 | 0.0033 |   |   |
| 10% | 4 | 0.6275 | 0.0615 | 9.8087 | 0.547 | 0.694 | -0.9248 | 0.0038 | -0.1406 | No |
| 20% | 4 | 0.6288 | 0.0559 | 8.8955 | 0.583 | 0.705 | -1.1259 | 0.0031 | -0.1712 | No |
| 40% | 4 | 0.6215 | 0.0623 | 10.0177 | 0.538 | 0.679 | 0.0402 | 0.0039 | 0.0061 | No |
| 70% | 4 | 0.5962 | 0.0558 | 9.3524 | 0.526 | 0.662 | 4.1013 | 0.0031 | 0.6236 | No |
| 100% | 4 | 0.566 | 0.0531 | 9.3856 | 0.502 | 0.631 | 8.9666 | 0.0028 | 1.3634 | No |
| Error mean square, decision and PMSD |   |   |   | IC25 (EPA ICp method) |   |   |   |   |   |   |
| Error sum of squares |   | 0.0602 |   | Conc. | Effluent, % | Mean | Smoothed mean | % of smoothed control |   |   |
| Total n |   | 24 |   | Control | 0 | 0.6218 | 0.626 | 100 |   |   |
| Error df |   | 18 |   | 10% | 10 | 0.6275 | 0.626 | 100 |   |   |
| Error mean square |   | 0.0033 |   | 20% | 20 | 0.6288 | 0.626 | 100 |   |   |
| k, concentrations compared |   | 5 |   | 40% | 40 | 0.6215 | 0.6215 | 99.2812 |   |   |
| Critical value, Dunnett (SOP Table A) |   | 2.41 |   | 70% | 70 | 0.5962 | 0.5962 | 95.2476 |   |   |
| Test used |   | Dunnett |   | 100% | 100 | 0.566 | 0.566 | 90.4153 |   |   |
| MSD, mg |   | 0.0985 |   |   |   |   |   |   |   |   |
| PMSD, % of control |   | 15.8499 |   | Target = 75% of smoothed control |   |   | 0.4695 |   |   |   |
| PMSD inside 12 to 30%? |   | Yes |   | IC25, % effluent |   |   | &gt;100 |   |   |   |
| NOEC, % |   | 100 |   | TUc |   |   | &lt;1.0 |   |   |   |
| LOEC, % |   | &gt;100 |   |   |   |   |   |   |   |   |
| Control weight per survivor, mg |   | 0.6385 |   | The 10% and 20% means are slightly above the control, so the first three means are averaged. |   |   |   |   |   |   |
| Equality of variance: Bartlett's test |   |   |   |   |   |   |   |   |   |   |
| N |   | 24 |   |   |   |   |   |   |   |   |
| Groups |   | 6 |   |   |   |   |   |   |   |   |
| Pooled variance |   | 0.0033 |   |   |   |   |   |   |   |   |
| Numerator |   | 0.1139 |   |   |   |   |   |   |   |   |
| Correction factor |   | 1.1296 |   |   |   |   |   |   |   |   |
| Chi-square |   | 0.1008 |   |   |   |   |   |   |   |   |
| p |   | 0.9998 |   |   |   |   |   |   |   |   |
| Equal at α = 0.01? |   | Yes |   |   |   |   |   |   |   |   |
| Normality: Shapiro-Wilk on the pooled residuals (Royston approximation, algorithm AS R94) |   |   |   |   |   |   |   |   |   |   |
| i | Sorted residual | Normal score m | Coefficient a | a × residual |   |   |   |   |   |   |

… (24 more rows in the original file)

… (9 more sheets in the original file: WQ CD, WQ FHM, WQ ranges, Samples, RefTox, History, Acceptability, Critical values, Checks)

## BML-26-021\_Kettle\_Bend\_WET\_report\_2026Q3.docx

[Open the file](output/BML-26-021_Kettle_Bend_WET_report_2026Q3.docx) · Word document, 214 KB

**North Reach Metropolitan Sanitary District**

Biomonitoring Laboratory

Chronic Whole Effluent Toxicity Report

Third quarter 2026

[TABLE]

Table 1. Results by species and endpoint, percent effluent

**Signatures**

[TABLE]

Table 2. Sample collection, receipt and use

#### 1. Summary

**The result is not positive under Section 7.5 of the permit, and no follow-up is required.** The highest toxicity result was 1.6 TUc, for *C. dubia*. The monitoring threshold is 2.5 TUc. Both tests are valid, so Section 7.7 (repeat of an invalid test) does not apply either. One temperature deviation in the fathead minnow bath did not affect validity (Section 5.4).

*C. dubia* produced fewer young at 70% and 100% effluent. The IC25 was 63.9% effluent. At 40% effluent, the receiving water concentration, reproduction did not differ significantly from the control. Fathead minnow survival and growth were not affected at any concentration.

| **Species**    | **Endpoint** | **NOEC** | **LOEC** | **IC25 (95% limits)** | **TUc** |
|----------------|--------------|----------|----------|-----------------------|---------|
| *C. dubia*     | Survival     | 100      | \>100    | –                     | –       |
| *C. dubia*     | Reproduction | 40       | 70       | 63.9 (53.6 to 73.1)   | 1.6     |
| Fathead minnow | Survival     | 100      | \>100    | –                     | –       |
| Fathead minnow | Growth       | 100      | \>100    | \>100                 | \<1.0   |

Table 3. Sample chemistry on receipt

NOEC: highest concentration with no significant effect. LOEC: lowest concentration with a significant effect. IC25: concentration causing a 25% reduction. TUc = 100/IC25. The IC25 applies to reproduction and growth; the more sensitive endpoint sets the TUc for each species.

This is the largest effect in the 11 quarterly tests under this permit. The only other measurable effect was 1.1 TUc in the first quarter of 2025. Effluent chloride was also the highest on record, 633 mg/L against an earlier average of 258 mg/L. Chloride is a plausible contributor, but the data do not show that it was the only cause (Section 6.3).

#### 2. Facility and samples

SD001 discharges final effluent to the Little Elm River, Class 2B. The permit sets the receiving water concentration (RWC) at 40% effluent, from a design flow of 18.0 mgd and a 7Q10 river flow of 27.0 mgd. Three 24-hour flow-proportional composites were collected after UV disinfection. Plant operations reported no treatment upset during the sampling week.

|                                            | **26-1187**    | **26-1203**    | **26-1219**      |
|--------------------------------------------|----------------|----------------|------------------|
| Composite start                            | 7/6/2026 07:30 | 7/8/2026 07:30 | 7/10/2026 07:30  |
| Composite end                              | 7/7/2026 07:30 | 7/9/2026 07:30 | 7/11/2026 07:30  |
| Plant flow, 24-h, mgd                      | 14.6           | 14.2           | 14.9             |
| Received                                   | 7/7/2026 08:50 | 7/9/2026 08:50 | 7/11/2026 09:05  |
| Temperature on receipt, °C                 | 3.8            | 6.9 (see note) | 4.2              |
| Used to prepare solutions                  | 7/7, 7/8       | 7/9, 7/10      | 7/11, 7/12, 7/13 |
| End of composite to first use (limit 36 h) | 6.7 h          | ≤ 16.5 h       | ≤ 16.5 h         |
| End of composite to last use (limit 72 h)  | ≤ 40.5 h       | ≤ 40.5 h       | ≤ 64.5 h         |

Table 4. Test conditions

All samples arrived on ice with seals and containers intact. Sample 26-1203 was warmer than 6 °C but arrived on fresh ice 80 minutes after collection ended, which the SOP permits within 4 hours. Renewal clock times were not recorded, so the holding times marked ≤ run to midnight on the day of use. All are within the limits.

| **Parameter**                 | **26-1187** | **26-1203** | **26-1219** | **Mean** | **Dilution water** |
|-------------------------------|-------------|-------------|-------------|----------|--------------------|
| Conductivity at 25 °C, µS/cm  | 2,540       | 2,710       | 2,690       | 2,647    | 305                |
| pH, s.u.                      | 7.52        | 7.47        | 7.49        | 7.49     | 7.86               |
| Dissolved oxygen, mg/L        | 7.9         | 7.7         | 8.0         | 7.9      | 8.3                |
| Hardness, mg/L as CaCO₃       | 334         | 341         | 338         | 338      | 88                 |
| Alkalinity, mg/L as CaCO₃     | 212         | 208         | 210         | 210      | 62                 |
| Total residual chlorine, mg/L | \<0.02      | \<0.02      | \<0.02      | \<0.02   | \<0.02             |
| Ammonia-N, total, mg/L        | 0.5         | 0.6         | 0.4         | 0.5      | \<0.1              |
| Chloride, mg/L                | 602         | 655         | 641         | 633      | 2.1                |

Table 5. *C. dubia* survival and reproduction by concentration

Dilution water: moderately hard synthetic water (MHSW), batch MH-26-29. Chloride and ammonia by District Analytical Services, work order AS-26-3308. Other parameters by this laboratory.

#### 3. Test methods and conditions

Both tests followed EPA-821-R-02-013, Fourth Edition, October 2002.

|                        | ***Ceriodaphnia dubia***                                                                                                            | **Fathead minnow**                                                                                        |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **Method**             | 1002.0, three-brood survival and reproduction                                                                                       | 1000.0, 7-day larval survival and growth                                                                  |
| **Start and end**      | 7/7/2026 14:10 to 7/14/2026 13:40                                                                                                   | 7/7/2026 15:05 to 7/14/2026 14:30                                                                         |
| **Test type**          | Static renewal, daily                                                                                                               | Static renewal, daily                                                                                     |
| **Concentrations**     | Control, 10, 20, 40, 70, 100% effluent                                                                                              | Control, 10, 20, 40, 70, 100% effluent                                                                    |
| **Dilution water**     | MHSW, batch MH-26-29                                                                                                                | MHSW, batch MH-26-29                                                                                      |
| **Organisms**          | In-house culture, board CD-26-13. Under 24 h old, released within 8 h. Ten brood females, each giving one neonate per concentration | Bluestem Aquatic Cultures, lot FM070626. Under 24 h old. Received 7/7/2026 10:30 at 23.8 °C, no mortality |
| **Test chambers**      | 30-mL cups, 15 mL solution, 1 organism per cup                                                                                      | 500-mL beakers, 250 mL solution, 10 larvae per beaker                                                     |
| **Replicates**         | 10 per concentration, randomized (template 6)                                                                                       | 4 per concentration, randomized (template 2)                                                              |
| **Food**               | 0.1 mL YCT and 0.1 mL *Raphidocelis subcapitata* per cup, daily                                                                     | *Artemia* nauplii, 0.15 mL per beaker twice daily; none in the final 12 h                                 |
| **Light**              | 16 h light, 8 h dark, 50–100 ft-c                                                                                                   | 16 h light, 8 h dark, 50–100 ft-c                                                                         |
| **Temperature**        | 25 ± 1 °C, incubator \#3                                                                                                            | 25 ± 1 °C, water bath B                                                                                   |
| **Sample preparation** | Warmed to 25 °C, passed through 60-µm mesh. No aeration, dechlorination or pH adjustment                                            | Same                                                                                                      |
| **Endpoints**          | Survival; live young per female                                                                                                     | Survival; dry biomass per original larva                                                                  |
| **Analysts**           | L. Ramos (setup, days 1–4, 7); K. Smith (days 5, 6)                                                                                 | K. Smith (setup, days 3–6, weighing); L. Ramos (days 1, 2, 7)                                             |
| **Reference toxicant** | NaCl, same culture, started 7/7/2026                                                                                                | NaCl, same lot, started 7/7/2026                                                                          |

Table 6. Fathead minnow survival and growth by concentration

**Statistics.** Data were analyzed under SOP-BML-012, rev. 6. Tests against the control were one-tailed at α = 0.05. Normality (Shapiro-Wilk) and equality of variance (Bartlett) were tested at α = 0.01. The IC25 was calculated by linear interpolation (the EPA ICp method), with 95% confidence limits from 1,000 bootstrap resamples. The calculations are in the accompanying Excel workbook. Python (NumPy, SciPy) was used to draw the resamples and to check the key statistics.

#### 4. Results

##### 4.1 *Ceriodaphnia dubia*

| **Effluent** | **Alive, day 7** | **Females counted** | **Mean young** | **SD** | **CV, %** | **Range** | **Reduction, %** | ***t*** | **Significant?** |
|--------------|------------------|---------------------|----------------|--------|-----------|-----------|------------------|---------|------------------|
| Control      | 10/10            | 10                  | 28.8           | 3.5    | 12        | 21–34     | –                | –       | –                |
| 10%          | 10/10            | 10                  | 28.7           | 3.8    | 13        | 22–34     | 0.3              | 0.06    | No               |
| 20%          | 10/10            | 9                   | 28.4           | 3.9    | 14        | 20–33     | 1.2              | 0.20    | No               |
| 40%          | 10/10            | 10                  | 26.7           | 3.8    | 14        | 19–32     | 7.3              | 1.22    | No               |
| 70%          | 9/10             | 10                  | 20.3           | 4.0    | 20        | 13–27     | 29.5             | 4.93    | Yes              |
| 100%         | 8/10             | 10                  | 11.6           | 4.2    | 36        | 5–17      | 59.7             | 9.97    | Yes              |

Table 7. Acceptability criteria

Critical *t* = 2.40 (SOP Table A, k = 5, 53 df). One organism at 20% was a confirmed male. It is counted for survival and left out of reproduction.

**Survival.** One organism died at 70% and two at 100%. Neither result differs significantly from the control (Fisher's exact test, p = 0.50 and 0.24). The NOEC is 100%, so all concentrations stay in the reproduction analysis.

**Reproduction.** The residuals were normal (Shapiro-Wilk W = 0.964, p = 0.076) and the variances equal (Bartlett χ² = 0.30, p \>0.99). Replicates were unequal because of the male, so the test was the *t*-test with Bonferroni adjustment (error mean square 14.88). Reproduction was significantly lower at 70% and 100% effluent. The NOEC is 40% and the LOEC is 70%.

**IC25.** A 25% reduction corresponds to 21.6 young per female, which falls between the 40% and 70% concentrations. The IC25 is 63.9% effluent (95% limits 53.6 to 73.1%), or 1.6 TUc. No smoothing was needed.

**Concentration–response.** The response follows the concentration series. Mean young falls at every step: slightly up to 40% effluent, then steeply to a 60% reduction at 100%.

(picture: Young per female against effluent concentration. Means fall from 28.8 in the control to 11.6 at 100 percent; IC25 is 63.9 percent.)

Figure 1. *C. dubia* reproduction against effluent concentration

##### 4.2 Fathead minnow

| **Effluent** | **Survival, %** | **SD** | **Rank sum** | **Mean biomass, mg** | **SD** | **CV, %** | **Reduction, %** | **Dunnett *t*** | **Either significant?** |
|--------------|-----------------|--------|--------------|----------------------|--------|-----------|------------------|-----------------|-------------------------|
| Control      | 97.5            | 5.0    | –            | 0.622                | 0.058  | 9.3       | –                | –               | –                       |
| 10%          | 97.5            | 5.0    | 18           | 0.627                | 0.062  | 9.8       | −0.9             | −0.14           | No                      |
| 20%          | 97.5            | 5.0    | 18           | 0.629                | 0.056  | 8.9       | −1.1             | −0.17           | No                      |
| 40%          | 97.5            | 5.0    | 18           | 0.622                | 0.062  | 10.0      | 0.0              | 0.01            | No                      |
| 70%          | 97.5            | 5.0    | 18           | 0.596                | 0.056  | 9.4       | 4.1              | 0.62            | No                      |
| 100%         | 95.0            | 5.8    | 16           | 0.566                | 0.053  | 9.4       | 9.0              | 1.36            | No                      |

Table 8. Percent minimum significant difference (PMSD)

Four beakers per concentration. Biomass is dry weight of survivors divided by the 10 larvae loaded. A negative reduction means growth above the control. Critical values: rank sum 10 or below; Dunnett *t* 2.41 (k = 5, 18 df).

**Survival.** Survival was 95% or higher at every concentration. The transformed residuals were not normal (Shapiro-Wilk W = 0.688, p \<0.001), though the variances were equal (Bartlett p \>0.99). Steel's many-one rank test showed no significant effect. The NOEC is 100%.

**Growth.** The residuals were normal (W = 0.933, p = 0.12) and the variances equal (Bartlett χ² = 0.10, p \>0.99), with equal replicates. Dunnett's test (error mean square 0.00334) showed no significant effect. The NOEC is 100%.

**IC25.** The control, 10% and 20% means were smoothed to 0.626 mg. The mean at 100% effluent is 90% of that value, above the 75% cut-off. The IC25 is therefore \>100% and the TUc \<1.0.

**Concentration–response.** There is no clear response to concentration. Growth at 10% and 20% was slightly above the control. It was 9% below the control at 100% effluent, which is within the variability of the test.

(picture: Dry biomass per original larva against effluent concentration. Means stay between 0.57 and 0.63 mg, all above 75 percent of the control.)

Figure 2. Fathead minnow growth against effluent concentration

#### 5. Quality assurance

##### 5.1 Acceptability criteria

Both tests are valid. One criterion, fathead minnow temperature, had a deviation that does not invalidate the test.

| **Criterion**       | **Requirement**                                                            | ***C. dubia***     | **Fathead minnow** | **Met?**             |
|---------------------|----------------------------------------------------------------------------|--------------------|--------------------|----------------------|
| Control survival    | ≥ 80%                                                                      | 100%               | 97.5%              | Yes                  |
| Control performance | ≥ 15 young per surviving female; ≥ 0.25 mg per surviving larva             | 28.8 young         | 0.639 mg           | Yes                  |
| Test end            | ≥ 60% of control females with three broods, 8 days at most; fathead 7 days | 90%, day 7         | 7 days             | Yes                  |
| Temperature         | 25 ± 1 °C                                                                  | 24.6 to 25.4 °C    | 24.6 to 26.4 °C    | Fathead: deviation   |
| Temperature spread  | ≤ 3 °C                                                                     | 0.8 °C             | 1.8 °C             | Yes                  |
| Dissolved oxygen    | ≥ 4.0 mg/L                                                                 | 7.1 mg/L or higher | 5.4 mg/L or higher | Yes                  |
| pH                  | 6.0 to 9.0                                                                 | 7.66 to 8.54       | 7.60 to 8.15       | Yes                  |
| Sample holding      | First use ≤ 36 h; last use ≤ 72 h                                          | ≤ 16.5 h; ≤ 64.5 h | ≤ 16.5 h; ≤ 64.5 h | Yes                  |
| Sample temperature  | 0 to 6 °C, or warmer if on ice within 4 h                                  | 3.8 to 6.9 °C      | Same samples       | Yes, by the 4-h rule |

Table 9. NaCl reference toxicant, IC25 in g/L

Temperatures are meter readings of new and 24-hour-old solutions. The incubator recorder for *C. dubia* ran from 24.4 to 25.6 °C.

##### 5.2 Test sensitivity

| **Endpoint**            | **Critical value**    | **Error mean square** | **PMSD** | **Method bounds** | **Within bounds?** |
|-------------------------|-----------------------|-----------------------|----------|-------------------|--------------------|
| *C. dubia* reproduction | 2.40 (Bonferroni *t*) | 14.88                 | 14.4%    | 13 to 47%         | Yes                |
| Fathead growth          | 2.41 (Dunnett)        | 0.00334               | 15.8%    | 12 to 30%         | Yes                |

Table 10. Deviations and data notes

##### 5.3 Reference toxicant

Both July NaCl tests were within control limits. Organism sensitivity was in its normal range.

| **Species and endpoint** | **July 2026 test** | **IC25** | **Mean of 20 earlier tests** | **Control limits (mean ± 2 SD)** | **CV** | **Within limits?** |
|--------------------------|--------------------|----------|------------------------------|----------------------------------|--------|--------------------|
| *C. dubia* reproduction  | RT-CD-26-07        | 0.87     | 0.89                         | 0.72 to 1.06                     | 9.5%   | Yes                |
| Fathead growth           | RT-FHM-26-07       | 3.09     | 3.26                         | 2.69 to 3.83                     | 8.7%   | Yes                |

Table 11. Chronic WET results and effluent chemistry at SD001 since 2024

One of the 20 earlier *C. dubia* tests, RT-CD-26-02 (0.71 g/L, February 2026), lies just below the current lower limit. It is kept in the calculation, as the SOP uses all 20 tests.

##### 5.4 Deviations and data notes

| **Item**                                      | **Record**                                                                                                                                                                                                            | **Effect on the result**                                                                                                                                                          |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fathead bath temperature, July 11 (deviation) | All six solutions read 26.2 to 26.4 °C at renewal. The recorder shows the bath above 26.0 °C from 03:10 to 06:50, maximum 26.4 °C. The chiller set point was corrected at 07:05 and the bath was at 25.2 °C by 08:00. | None expected. All beakers shared the bath, the spread over the test was 1.8 °C (limit 3 °C), the fish were active and feeding, and control survival and weight met the criteria. |
| Sample 26-1203, 6.9 °C on receipt (note)      | Received on fresh ice, still cooling, 80 minutes after collection ended. In the cooler at 4 °C by 08:55.                                                                                                              | None. Permitted by the SOP within 4 hours of collection.                                                                                                                          |
| *C. dubia*, 20% effluent, rep 7 (note)        | Alive, no young all week. Identified as male under the microscope by two analysts.                                                                                                                                    | Left out of reproduction, kept in survival. Replicates became unequal, which set the choice of test.                                                                              |
| *C. dubia* deaths (note)                      | 70% rep 3 (day 7), 100% rep 4 (day 6), 100% rep 9 (day 5).                                                                                                                                                            | Kept in reproduction with the young released before death: 13, 7 and 5.                                                                                                           |
| Renewal times (note)                          | Clock times of daily renewals are not on the bench sheets.                                                                                                                                                            | None. Holding limits are met even at the latest possible time of use.                                                                                                             |

Table 12. *C. dubia*: total live young per female

#### 6. Discussion

##### 6.1 Result against the permit

A test is positive if the TUc for either species is greater than 2.5, which is an IC25 below 40% effluent. The *C. dubia* IC25 was 63.9%, and its lower confidence limit, 53.6%, is also above 40%. The result is not positive.

Section 7.6 is therefore not triggered: no written notice to the Agency, no monthly repeat tests, and no toxicity reduction evaluation plan. The significant reductions at 70% and 100% do not change this, because Section 7.5 states that the NOEC and LOEC are not used to determine a positive result. The next quarterly test is due in the fourth quarter of 2026. Section 7.8 requires this report to be attached to the July Discharge Monitoring Report, due August 21, 2026.

##### 6.2 Comparison with earlier tests

The outfall had ten earlier tests under this permit. Nine showed no effect on either species. In the first quarter of 2025, during a week of snowmelt, *C. dubia* reproduction had an IC25 of 92.4% (1.1 TUc). This quarter's 1.6 TUc is the highest so far, and the reproduction NOEC of 40% is the lowest; the previous low was 70%. Fathead minnow results have not changed.

| **Quarter** | ***C. dubia* reproduction NOEC, %** | ***C. dubia* IC25, %** | ***C. dubia* TUc** | **Fathead TUc** | **Chloride, mg/L** | **Conductivity, µS/cm** | **Hardness, mg/L** | **Ammonia-N, mg/L** |
|-------------|-------------------------------------|------------------------|--------------------|-----------------|--------------------|-------------------------|--------------------|---------------------|
| 2024 Q1     | 100                                 | \>100                  | \<1.0              | \<1.0           | 268                | 1,480                   | 352                | 0.4                 |
| 2024 Q2     | 100                                 | \>100                  | \<1.0              | \<1.0           | 226                | 1,310                   | 324                | 0.6                 |
| 2024 Q3     | 100                                 | \>100                  | \<1.0              | \<1.0           | 214                | 1,270                   | 306                | 0.3                 |
| 2024 Q4     | 100                                 | \>100                  | \<1.0              | \<1.0           | 231                | 1,340                   | 318                | 0.5                 |
| 2025 Q1     | 70                                  | 92.4                   | 1.1                | \<1.0           | 412                | 1,930                   | 366                | 0.7                 |
| 2025 Q2     | 100                                 | \>100                  | \<1.0              | \<1.0           | 245                | 1,390                   | 330                | 0.5                 |
| 2025 Q3     | 100                                 | \>100                  | \<1.0              | \<1.0           | 219                | 1,290                   | 309                | 1.3                 |
| 2025 Q4     | 100                                 | \>100                  | \<1.0              | \<1.0           | 228                | 1,330                   | 315                | 0.4                 |
| 2026 Q1     | 100                                 | \>100                  | \<1.0              | \<1.0           | 301                | 1,560                   | 349                | 0.6                 |
| 2026 Q2     | 100                                 | \>100                  | \<1.0              | \<1.0           | 238                | 1,360                   | 322                | 0.4                 |
| 2026 Q3     | 40                                  | 63.9                   | 1.6                | \<1.0           | 633                | 2,650                   | 338                | 0.5                 |

Table 13. *C. dubia*: number of broods released by day 7

Chemistry is the mean of the three composites. Survival NOEC was 100% in every test for both species. Shaded rows are the two quarters with a measurable effect.

##### 6.3 Effluent chemistry as an explanation

**What the chemistry supports.** Chloride is the one measured constituent that stands out. It averaged 633 mg/L, 2.5 times the mean of the earlier tests.

- The two tests with an effect on reproduction are the two with the highest chloride. Chloride at the IC25 was similar in both: about 405 mg/L this quarter and 381 mg/L in the first quarter of 2025.

- The NaCl reference toxicant reduced *C. dubia* reproduction by 25% at 0.87 g/L, which is 528 mg/L chloride. Undiluted effluent exceeded that level. For fathead minnow the figure is 1,874 mg/L, far above the effluent, and no fathead effect was seen.

- Conductivity averaged 2,650 µS/cm. The trend between chloride and conductivity in the earlier tests, extended to this quarter's chloride, predicts about 2,660 µS/cm. The added dissolved solids therefore appear to be chloride salts. Hardness did not rise, so calcium and magnesium are unlikely to be the main partner ions.

**What it does not support.**

- *Chloride as the only cause.* Chloride at the effluent IC25 (405 mg/L, or 340 to 463 at the confidence limits) is 77% of the level that had the same effect as NaCl in dilution water. The effluent therefore appears somewhat more toxic than its chloride alone would predict. The gap is not conclusive: the NaCl control limits equal 439 to 644 mg/L chloride, which overlaps the effluent range slightly. The effluent is also harder than the dilution water, and hardness usually lessens chloride toxicity, so the true gap may be wider. Other ions or another constituent may have contributed.

- *Ammonia.* At 0.4 to 0.6 mg/L it was within the earlier range (0.3 to 1.3 mg/L). The highest earlier value, in the third quarter of 2025, came with no effect.

- *Chlorine, oxygen, pH or hardness.* Residual chlorine was below 0.02 mg/L. Dissolved oxygen and pH stayed within limits in all solutions. Hardness was within its earlier range.

**What remains unknown.** A chronic WET test measures toxicity. It does not identify the toxicant. Sodium, potassium, sulfate, metals and organic compounds were not measured. The source of the chloride is also not known. The 2025 event came with snowmelt and higher influent conductivity. Snowmelt does not apply in July, and influent data for this quarter were not available to the laboratory. The absence of a treatment upset does not rule chloride out, because conventional treatment does not remove it. Measuring the major ions in next quarter's samples would show whether the salt explanation holds. The permit does not require this.

#### Appendix A. Replicate results

| **Effluent** | **Rep 1** | **Rep 2** | **Rep 3** | **Rep 4** | **Rep 5** | **Rep 6** | **Rep 7** | **Rep 8** | **Rep 9** | **Rep 10** | **Mean** |
|--------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|------------|----------|
| Control      | 29        | 28        | 34        | 30        | 28        | 31        | 21        | 26        | 31        | 30         | 28.8     |
| 10%          | 34        | 28        | 31        | 25        | 30        | 32        | 22        | 28        | 32        | 25         | 28.7     |
| 20%          | 29        | 28        | 32        | 27        | 28        | 33        | male^(b)  | 27        | 20        | 32         | 28.4     |
| 40%          | 28        | 26        | 31        | 25        | 25        | 32        | 25        | 30        | 19        | 26         | 26.7     |
| 70%          | 20        | 19        | 13^(a)    | 22        | 21        | 25        | 18        | 27        | 17        | 21         | 20.3     |
| 100%         | 14        | 12        | 17        | 7^(a)     | 16        | 7         | 10        | 13        | 5^(a)     | 15         | 11.6     |

Table 14. Fathead minnow: survival, dry weight and biomass by beaker

a: died during the test; young released before death are counted. b: confirmed male, alive at test end, no young; left out of reproduction. All other organisms were alive at test end.

| **Effluent** | **Rep 1** | **Rep 2** | **Rep 3** | **Rep 4** | **Rep 5** | **Rep 6** | **Rep 7** | **Rep 8** | **Rep 9** | **Rep 10** |
|--------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|------------|
| Control      | 3         | 3         | 3         | 3         | 3         | 3         | 2         | 3         | 3         | 3          |
| 10%          | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3          |
| 20%          | 3         | 3         | 3         | 3         | 3         | 3         | male      | 3         | 3         | 3          |
| 40%          | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3         | 3          |
| 70%          | 3         | 3         | 2         | 3         | 3         | 3         | 3         | 3         | 3         | 3          |
| 100%         | 3         | 3         | 3         | 2         | 3         | 2         | 2         | 3         | 1         | 3          |

Table 15. *C. dubia*: water quality by concentration

Nine of ten control females had released a third brood. No fourth broods were seen.

| **Effluent** | **Beaker** | **Larvae loaded** | **Alive, day 7** | **Pan tare, mg** | **Pan + larvae, mg** | **Dry weight, mg** | **Biomass per original larva, mg** | **Weight per survivor, mg** |
|--------------|------------|-------------------|------------------|------------------|----------------------|--------------------|------------------------------------|-----------------------------|
| Control      | A          | 10                | 10               | 24.62            | 31.05                | 6.43               | 0.643                              | 0.643                       |
| Control      | B          | 10                | 10               | 24.05            | 29.57                | 5.52               | 0.552                              | 0.552                       |
| Control      | C          | 10                | 9                | 24.76            | 30.80                | 6.04               | 0.604                              | 0.671                       |
| Control      | D          | 10                | 10               | 23.72            | 30.60                | 6.88               | 0.688                              | 0.688                       |
| 10%          | A          | 10                | 10               | 22.71            | 28.92                | 6.21               | 0.621                              | 0.621                       |
| 10%          | B          | 10                | 9                | 25.39            | 30.86                | 5.47               | 0.547                              | 0.608                       |
| 10%          | C          | 10                | 10               | 24.52            | 31.46                | 6.94               | 0.694                              | 0.694                       |
| 10%          | D          | 10                | 10               | 24.27            | 30.75                | 6.48               | 0.648                              | 0.648                       |
| 20%          | A          | 10                | 10               | 23.39            | 29.22                | 5.83               | 0.583                              | 0.583                       |
| 20%          | B          | 10                | 10               | 23.37            | 29.73                | 6.36               | 0.636                              | 0.636                       |
| 20%          | C          | 10                | 10               | 24.98            | 32.03                | 7.05               | 0.705                              | 0.705                       |
| 20%          | D          | 10                | 9                | 23.19            | 29.10                | 5.91               | 0.591                              | 0.657                       |
| 40%          | A          | 10                | 10               | 23.25            | 29.82                | 6.57               | 0.657                              | 0.657                       |
| 40%          | B          | 10                | 10               | 24.12            | 30.24                | 6.12               | 0.612                              | 0.612                       |
| 40%          | C          | 10                | 9                | 25.01            | 30.39                | 5.38               | 0.538                              | 0.598                       |
| 40%          | D          | 10                | 10               | 23.80            | 30.59                | 6.79               | 0.679                              | 0.679                       |
| 70%          | A          | 10                | 9                | 24.93            | 30.19                | 5.26               | 0.526                              | 0.584                       |
| 70%          | B          | 10                | 10               | 24.48            | 30.52                | 6.04               | 0.604                              | 0.604                       |
| 70%          | C          | 10                | 10               | 23.23            | 29.85                | 6.62               | 0.662                              | 0.662                       |
| 70%          | D          | 10                | 10               | 23.75            | 29.68                | 5.93               | 0.593                              | 0.593                       |
| 100%         | A          | 10                | 9                | 23.93            | 28.95                | 5.02               | 0.502                              | 0.558                       |
| 100%         | B          | 10                | 10               | 25.35            | 31.66                | 6.31               | 0.631                              | 0.631                       |
| 100%         | C          | 10                | 9                | 22.62            | 28.19                | 5.57               | 0.557                              | 0.619                       |
| 100%         | D          | 10                | 10               | 24.52            | 30.26                | 5.74               | 0.574                              | 0.574                       |

Table 16. Fathead minnow: water quality by concentration

Blank pan: no weight change. Balance check with the 20-mg weight: 20.00 mg before and after.

#### Appendix B. Water quality

Ranges of seven daily readings. New = fresh solution before use. Old = 24-hour solution at renewal.

| **Effluent** | **Temp. new, °C** | **Temp. old, °C** | **DO new, mg/L** | **DO old, mg/L** | **pH new** | **pH old** | **Conductivity new, µS/cm** |
|--------------|-------------------|-------------------|------------------|------------------|------------|------------|-----------------------------|
| Control      | 24.8–25.2         | 24.6–25.4         | 8.2–8.4          | 7.5–7.6          | 7.81–7.88  | 7.95–8.04  | 299–308                     |
| 10%          | 24.7–25.3         | 24.7–25.3         | 8.1–8.4          | 7.3–7.6          | 7.81–7.85  | 8.11–8.17  | 525–546                     |
| 20%          | 24.8–25.2         | 24.6–25.2         | 8.1–8.4          | 7.3–7.6          | 7.78–7.85  | 8.15–8.22  | 753–789                     |
| 40%          | 24.7–25.3         | 24.6–25.3         | 8.1–8.3          | 7.2–7.5          | 7.75–7.83  | 8.24–8.31  | 1,200–1,260                 |
| 70%          | 24.7–24.9         | 24.6–25.3         | 8.0–8.2          | 7.1–7.3          | 7.71–7.78  | 8.36–8.40  | 1,870–1,990                 |
| 100%         | 24.7–25.3         | 24.8–25.4         | 7.9–8.2          | 7.1–7.4          | 7.66–7.74  | 8.45–8.54  | 2,520–2,720                 |

| **Effluent** | **Temp. new, °C** | **Temp. old, °C** | **DO new, mg/L** | **DO old, mg/L** | **pH new** | **pH old** | **Conductivity new, µS/cm** |
|--------------|-------------------|-------------------|------------------|------------------|------------|------------|-----------------------------|
| Control      | 24.8–25.2         | 24.7–26.4         | 8.2–8.4          | 5.7–6.6          | 7.83–7.88  | 7.60–7.68  | 299–309                     |
| 10%          | 24.8–25.0         | 24.6–26.3         | 8.1–8.4          | 5.5–6.6          | 7.82–7.86  | 7.72–7.81  | 527–548                     |
| 20%          | 24.7–25.1         | 24.6–26.3         | 8.2–8.4          | 5.7–6.7          | 7.80–7.86  | 7.81–7.87  | 748–792                     |
| 40%          | 24.7–25.3         | 24.8–26.2         | 8.1–8.3          | 5.7–6.7          | 7.75–7.81  | 7.86–7.94  | 1,190–1,260                 |
| 70%          | 24.7–25.3         | 24.8–26.3         | 8.0–8.1          | 5.5–6.5          | 7.71–7.76  | 7.97–8.06  | 1,880–2,000                 |

… (the rest is in the original file)
