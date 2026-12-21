# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Solar\_moratoria\_analysis\_workbook.xlsx

[Open the file](output/Solar_moratoria_analysis_workbook.xlsx) · Excel workbook, 877 KB

**Sheet: README**

| Solar moratoria: analysis workbook |   |
|---|---|
|   | Supports the working paper "Why counties adopt solar moratoria: a test of the contagion account" (WO-2026-11487). Records to 30 June 2026. County names are study pseudonyms. |
| To reproduce a figure | Find it on the Reproduce sheet. It gives the figure as printed, a live link to the calculation and a check. Counts, rates and shares are formulas that run back through Results to the data sheets. |
| To reproduce a model | Estimates on the Models sheet come from the script on the Code sheet. Paste its column A into a file run.py and run: python run.py &lt;path to this workbook&gt;. It reads only this workbook. It needs pandas, numpy, scipy, statsmodels and openpyxl. |
| To test a coding decision | Change it on the data sheet (for example, delete a row of Links, or change a date on Counties). Reproduce and Results recalculate. Models changes only when the script is rerun. |
| Sheets |   |
| Reproduce | 186 figures quoted in the paper, each with its source and a check. |
| Results | Live calculations, blocks R1 to R14. |
| Models | Hazard models, random-order test, match checks, survey estimates. |
| Coding | Each coding decision, the reason and whether it matters. |
| Counties | 82 counties: attributes, adoption dates, projects on file. |
| Decisions | The 54 occasions on which a board took up a solar moratorium. |
| Filings | 171 projects with a local filing: owner, size, dates, displaced and re-sited flags. |
| Links | 44 re-sited projects: the one left, the one filed, the evidence. |
| Panel | 6,960 county-months used for the rates and models. |
| Survey | 2,412 interviews with the support measure. |
| Documents | Coding of minutes, interviews, clippings and ordinances. |
| Adjacency, Lines | As supplied, with the neighbor's adoption date added. |
| Code | The script. |
| Conventions | Column headers: dark = as supplied or entered; lighter = calculated. Republican share ratios on Reproduce are per 10 points, the Models value raised to the tenth power. |
| Confidentiality | 72 queue requests without a local filing are left out because they are confidential to Transmission Planning. No result uses them. |
| Open item | The 16 affiliate links were inferred by rule because SP-14 does not require a log of re-sited projects. Siting can confirm or correct them from its own records on the Links sheet. |

**Sheet: Reproduce**

| Figures in the paper, and where each comes from |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "As printed" is typed from the paper. "Workbook" is a live link to the Results or Models sheet. Check = TRUE when the two agree after rounding. |   |   |   |   |   |   |   |   |
| section | statement in the paper | as printed | workbook | decimals | check | source | Figures checked | Agree |
| 2, 4.1 | Counties that adopted | 40 | 40 | 0 | TRUE | Results!\$B\$6 | 186 | 186 |
| 4.1 | Adopters that bordered an earlier adopter | 29 | 29 | 0 | TRUE | Results!\$B\$7 |   |   |
| 4.1 | As a share of the other 39, % | 74 | 74.359 | 0 | TRUE | Results!\$B\$8\*100 |   |   |
| 4.1 | Counties that never adopted | 42 | 42 | 0 | TRUE | Results!\$B\$9 |   |   |
| 4.1 | of which border an adopter | 40 | 40 | 0 | TRUE | Results!\$B\$10 |   |   |
| 4.1 | Expected number bordering an earlier adopter in random order | 27.6 | 27.6462 | 1 | TRUE | Models!\$D\$45 |   |   |
| 4.1 | share of random orders at or above 29 | 0.25 | 0.252 | 2 | TRUE | Models!\$G\$45 |   |   |
| 4.2 | Rate with a recent adopting neighbor, per 1,000 | 9.5 | 9.5002 | 1 | TRUE | Results!\$D\$19 |   |   |
| 4.2 | Rate without | 3.7 | 3.7453 | 1 | TRUE | Results!\$D\$20 |   |   |
| 4.2 | Ratio | 2.5 | 2.5366 | 1 | TRUE | Results!\$D\$21 |   |   |
| 4.2 | 95% interval, low | 1.4 | 1.3551 | 1 | TRUE | Models!\$E\$44 |   |   |
| 4.2 | high | 4.7 | 4.7479 | 1 | TRUE | Models!\$F\$44 |   |   |
| Fig. 2 | No project, neighbor adopted: rate | 1 | 0.9565 | 1 | TRUE | Results!\$D\$25 |   |   |
| Fig. 2 | No project, no neighbor: rate | 0.2 | 0.2408 | 1 | TRUE | Results!\$D\$26 |   |   |
| Fig. 2 | One project, neighbor adopted | 31.6 | 31.6456 | 1 | TRUE | Results!\$D\$27 |   |   |
| Fig. 2 | One project, no neighbor | 16.7 | 16.7224 | 1 | TRUE | Results!\$D\$28 |   |   |
| Fig. 2 | Two or more, neighbor adopted | 93 | 93.0233 | 1 | TRUE | Results!\$D\$29 |   |   |
| Fig. 2 | Two or more, no neighbor | 126.4 | 126.437 | 1 | TRUE | Results!\$D\$30 |   |   |
| Summary, 4.2, Table 4 | Neighbor ratio holding projects constant | 1 | 1.0185 | 1 | TRUE | Models!\$D\$6 |   |   |
| Summary, 4.2, Table 4 | low | 0.5 | 0.5146 | 1 | TRUE | Models!\$E\$6 |   |   |
| Summary, 4.2, Table 4 | high | 2 | 2.0159 | 1 | TRUE | Models!\$F\$6 |   |   |
| 4.2 | Same, by stratification | 1.1 | 1.0648 | 1 | TRUE | Results!\$B\$34 |   |   |
| 4.2 | 43 line counties: neighbor ratio before | 3 | 3.0103 | 1 | TRUE | Models!\$D\$24 |   |   |
| 4.2 | after | 1.1 | 1.1152 | 1 | TRUE | Models!\$D\$25 |   |   |
| Table 3 | No project on file: hearing called | 3 | 3 | 0 | TRUE | Results!\$B\$44 |   |   |
| Table 3 | not adopted | 14 | 14 | 0 | TRUE | Results!\$C\$44 |   |   |
| Table 3 | not adopted and bordering an adopter | 14 | 14 | 0 | TRUE | Results!\$E\$44 |   |   |
| Table 3 | neighbor had acted within 24 months | 13 | 13 | 0 | TRUE | Results!\$F\$44 |   |   |
| Table 3 | One on file: hearing called | 9 | 9 | 0 | TRUE | Results!\$B\$45 |   |   |
| Table 3 | not adopted | 0 | 0 | 0 | TRUE | Results!\$C\$45 |   |   |
| Table 3 | Two or more: hearing called | 28 | 28 | 0 | TRUE | Results!\$B\$46 |   |   |
| Table 3 | not adopted | 0 | 0 | 0 | TRUE | Results!\$C\$46 |   |   |
| 4.2 | Neighbor within 12 months, before | 1.8 | 1.7883 | 1 | TRUE | Models!\$D\$30 |   |   |
| 4.2 | after | 1 | 0.9994 | 1 | TRUE | Models!\$D\$31 |   |   |
| 4.2 | Neighbor at any time, before | 1.8 | 1.8435 | 1 | TRUE | Models!\$D\$34 |   |   |
| 4.2 | after | 1.4 | 1.3827 | 1 | TRUE | Models!\$D\$35 |   |   |
| 4.2 | low | 0.7 | 0.6952 | 1 | TRUE | Models!\$E\$35 |   |   |
| 4.2 | high | 2.7 | 2.75 | 1 | TRUE | Models!\$F\$35 |   |   |
| 4.3 | Raised and not adopted, no project, neighbor acted: occasions | 12 | 12 | 0 | TRUE | Models!\$D\$64 |   |   |
| 4.3 | county-months | 2091 | 2091 | 0 | TRUE | Models!\$E\$64 |   |   |
| 4.3 | Raised and not adopted, no neighbor: occasions | 1 | 1 | 0 | TRUE | Models!\$D\$65 |   |   |
| 4.3 | county-months | 4153 | 4153 | 0 | TRUE | Models!\$E\$65 |   |   |
| 4.4, Fig. 3 | Form A support, % | 37 | 37.4905 | 0 | TRUE | Models!\$D\$56\*100 |   |   |
| 4.4, Fig. 3 | Form B support, % | 38 | 38.0059 | 0 | TRUE | Models!\$D\$57\*100 |   |   |
| 4.4, Fig. 3 | Form C support, % | 53 | 53.0204 | 0 | TRUE | Models!\$D\$58\*100 |   |   |
| 4.4, Fig. 3 | Form D support, % | 57 | 56.9767 | 0 | TRUE | Models!\$D\$59\*100 |   |   |
| 4.4 | Neighbor wording effect, points | 0.5 | 0.5154 | 1 | TRUE | Models!\$D\$50\*100 |   |   |
| 4.4 | low | -5.7 | -5.74 | 1 | TRUE | Models!\$E\$50\*100 |   |   |
| 4.4 | high | 6.8 | 6.7708 | 1 | TRUE | Models!\$F\$50\*100 |   |   |
| 4.4 | Project wording effect, points | 15.5 | 15.5299 | 1 | TRUE | Models!\$D\$51\*100 |   |   |
| 4.4 | low | 8.4 | 8.3916 | 1 | TRUE | Models!\$E\$51\*100 |   |   |
| 4.4 | high | 22.7 | 22.6682 | 1 | TRUE | Models!\$F\$51\*100 |   |   |
| 4.4 | Neighbor added to project, points | 4 | 3.9563 | 1 | TRUE | Models!\$D\$52\*100 |   |   |
| 4.4 | low | -3.2 | -3.1813 | 1 | TRUE | Models!\$E\$52\*100 |   |   |
| 4.4 | high | 11.1 | 11.094 | 1 | TRUE | Models!\$F\$52\*100 |   |   |
| 7 | Had heard, support % | 52 | 52.2496 | 0 | TRUE | Results!\$C\$111\*100 |   |   |
| 7 | Had not heard, support % | 43 | 42.7206 | 0 | TRUE | Results!\$C\$112\*100 |   |   |

… (129 more rows in the original file)

**Sheet: Results**

| Results computed from the data sheets (live formulas) |   |   |   |   |   |
|---|---|---|---|---|---|
| Change a coding decision on a data sheet and these recalculate. Model estimates are on the Models sheet. |   |   |   |   |   |
| R1. Adoption counts |   |   |   |   |   |
| Measure | Value |   |   |   |   |
| Counties that adopted a county-wide solar moratorium | 40 |   |   |   |   |
| Adopters that bordered an earlier adopter (by adoption date) | 29 |   |   |   |   |
| Share of adopters after the first | 0.7436 |   |   |   |   |
| Counties that never adopted | 42 |   |   |   |   |
| of which border at least one adopter | 40 |   |   |   |   |
| Counties on a transmission line | 43 |   |   |   |   |
| of which adopted | 38 |   |   |   |   |
| Counties not on a line | 39 |   |   |   |   |
| of which adopted | 2 |   |   |   |   |
| of which border at least one adopter | 38 |   |   |   |   |
| R2. Rate at which boards called a hearing, by neighbor (the calculation in the contagion note) |   |   |   |   |   |
| Group | Hearings called | County-months | Per thousand county-months |   |   |
| A neighbor adopted in the previous 24 months | 23 | 2421 | 9.5002 |   |   |
| No neighbor adopted in the previous 24 months | 17 | 4539 | 3.7453 |   |   |
| Ratio |   |   | 2.5366 |   |   |
| R3. The same rate, by large projects on file (Figure 2) |   |   |   |   |   |
| Group | Hearings called | County-months | Per thousand county-months |   |   |
| None on file; neighbor adopted | 2 | 2091 | 0.9565 |   |   |
| None on file; no neighbor adopted | 1 | 4153 | 0.2408 |   |   |
| One on file; neighbor adopted | 5 | 158 | 31.6456 |   |   |
| One on file; no neighbor adopted | 5 | 299 | 16.7224 |   |   |
| Two or more on file; neighbor adopted | 16 | 172 | 93.0233 |   |   |
| Two or more on file; no neighbor adopted | 11 | 87 | 126.437 |   |   |
| R4. Neighbor rate ratio, holding the number on file constant (Mantel-Haenszel) |   |   |   |   |   |
| Measure | Value |   |   |   |   |
| Rate ratio, stratified by none, one, two or more on file | 1.0648 |   |   |   |   |
| R5. By large projects on file |   |   |   |   |   |
| On file | Hearings called | County-months | Per thousand county-months |   |   |
| None | 3 | 6244 | 0.4805 |   |   |
| One | 10 | 457 | 21.8818 |   |   |
| Two or more | 27 | 259 | 104.247 |   |   |
| R6. What boards did when the subject came up (Table 3) |   |   |   |   |   |
| Large projects on file that day | Hearing called | Not adopted | Share acting | Not adopted: borders an adopter | Not adopted: neighbor adopted within 24 months |
| None | 3 | 14 | 0.1765 | 14 | 13 |
| One | 9 | 0 | 1 |   |   |
| Two or more | 28 | 0 | 1 |   |   |
| R7. Highest number of large projects on file at one time, and adoption |   |   |   |   |   |
| Counties | Counties in group | Adopted |   |   |   |
| On a line; two or more at once | 31 | 31 |   |   |   |
| On a line; never more than one | 10 | 6 |   |   |   |
| On a line; none | 2 | 1 |   |   |   |
| Not on a line; none | 39 | 2 |   |   |   |
| R8. As a warning: share of county-months followed by a hearing within 12 months (months to July 2025) |   |   |   |   |   |
| Signal | County-months with signal | Followed by a hearing within 12 months | Share | Hearings preceded by the signal (of 40) |   |
| A neighbor adopted in the previous 24 months | 2273 | 254 | 0.1117 | 23 |   |
| At least one large project on file | 698 | 310 | 0.4441 | 37 |   |
| Two or more large projects on file | 257 | 190 | 0.7393 | 27 |   |
| No large project on file | 5786 | 146 | 0.0252 | 3 |   |
| R9. Displaced and re-sited projects (Tables 5 and 6) |   |   |   |   |   |
| Measure | Value |   |   |   |   |
| Large projects displaced by a moratorium | 70 |   |   |   |   |
| affiliate | 21 |   |   |   |   |
| independent | 49 |   |   |   |   |
| Re-sited to another county | 44 |   |   |   |   |
| affiliate | 16 |   |   |   |   |
| independent | 28 |   |   |   |   |

… (73 more rows in the original file)

**Sheet: Models**

| Model, resampling and survey estimates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Produced by the script on the Code sheet, which reads this workbook. Hazard models: outcome = hearing called that month; complementary log-log; time and time squared included; 95% intervals clustered by county (82 clusters). |   |   |   |   |   |   |   |
| model | description | term | estimate | low95 | high95 | p\_value | AIC |
| M1 | Neighbor only | A neighbor adopted in the previous 24 months | 2.0684 | 0.9739 | 4.3929 | 0.0586 | 489.786 |
| M2 | Neighbor and projects on file | A neighbor adopted in the previous 24 months | 1.0185 | 0.5146 | 2.0159 | 0.9579 | 332.403 |
| M2 | Neighbor and projects on file | One large project on file (against none) | 48.1699 | 12.6121 | 183.977 | 0 | 332.403 |
| M2 | Neighbor and projects on file | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 236.903 | 65.3386 | 858.954 | 0 | 332.403 |
| M3 | Projects on file only | One large project on file (against none) | 48.1462 | 12.5991 | 183.986 | 0 | 330.406 |
| M3 | Projects on file only | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 237.933 | 66.8386 | 846.997 | 0 | 330.406 |
| M4 | All together | A neighbor adopted in the previous 24 months | 0.9696 | 0.4543 | 2.0693 | 0.9364 | 332.544 |
| M4 | All together | One large project on file (against none) | 45.3383 | 11.8229 | 173.862 | 0 | 332.544 |
| M4 | All together | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 269.535 | 70.4898 | 1030.63 | 0 | 332.544 |
| M4 | All together | Republican share (per point) | 0.9623 | 0.9322 | 0.9934 | 0.0179 | 332.544 |
| M4 | All together | High-amenity county | 2.0499 | 0.9235 | 4.5501 | 0.0777 | 332.544 |
| M4 | All together | Median income (per \$1,000) | 1.0245 | 0.9955 | 1.0544 | 0.0984 | 332.544 |
| M4 | All together | Solar standards already adopted | 0.7437 | 0.4176 | 1.3244 | 0.3146 | 332.544 |
| M4 | All together | Farmland (per 10,000 acres) | 0.9831 | 0.9269 | 1.0428 | 0.5715 | 332.544 |
| M5 | County traits only | Republican share (per point) | 0.9296 | 0.8836 | 0.978 | 0.0048 | 481.187 |
| M5 | County traits only | High-amenity county | 1.3486 | 0.5871 | 3.098 | 0.4809 | 481.187 |
| M5 | County traits only | Median income (per \$1,000) | 1.076 | 1.0228 | 1.1321 | 0.0047 | 481.187 |
| M5 | County traits only | Solar standards already adopted | 1.9674 | 0.9299 | 4.1622 | 0.0767 | 481.187 |
| M5 | County traits only | Farmland (per 10,000 acres) | 1.028 | 0.931 | 1.135 | 0.5848 | 481.187 |
| M6 | Neighbor only, 43 line counties | A neighbor adopted in the previous 24 months | 3.0103 | 1.3579 | 6.6733 | 0.0067 | 383.897 |
| M7 | Neighbor and two or more on file, 43 line counties | A neighbor adopted in the previous 24 months | 1.1152 | 0.4856 | 2.5612 | 0.7971 | 321.377 |
| M7 | Neighbor and two or more on file, 43 line counties | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 20.7888 | 8.7043 | 49.6505 | 0 | 321.377 |
| M8 | As M2, with two or more measured against one | A neighbor adopted in the previous 24 months | 1.0185 | 0.5146 | 2.0159 | 0.9579 | 332.403 |
| M8 | As M2, with two or more measured against one | At least one on file (against none) | 48.1699 | 12.6121 | 183.977 | 0 | 332.403 |
| M8 | As M2, with two or more measured against one | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 4.9181 | 2.1298 | 11.3564 | 0.0002 | 332.403 |
| M9 | Neighbor within 12 months only | A neighbor adopted in the previous 12 months | 1.7883 | 0.893 | 3.5813 | 0.1009 | 491.438 |
| M10 | with projects on file | A neighbor adopted in the previous 12 months | 0.9994 | 0.4948 | 2.019 | 0.9988 | 332.406 |
| M10 | with projects on file | One large project on file (against none) | 48.1468 | 12.6077 | 183.865 | 0 | 332.406 |
| M10 | with projects on file | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 237.959 | 66.8158 | 847.476 | 0 | 332.406 |
| M11 | Neighbor at any earlier time only | A neighbor adopted at any earlier time | 1.8435 | 0.7276 | 4.6711 | 0.1972 | 492.094 |
| M12 | with projects on file | A neighbor adopted at any earlier time | 1.3827 | 0.6952 | 2.75 | 0.3556 | 331.805 |
| M12 | with projects on file | One large project on file (against none) | 51.5404 | 13.5297 | 196.339 | 0 | 331.805 |
| M12 | with projects on file | Two or more on file (against none; in M7 against fewer than two; in M8 against one) | 233.435 | 64.3773 | 846.45 | 0 | 331.805 |
| C\_council | Adopter in same regional council, 24 months | Same regional council | 1.1363 | 0.4466 | 2.8912 | 0.7886 | 494.154 |
| C\_council\_adj | holding projects on file constant | Same regional council | 1.2771 | 0.6386 | 2.554 | 0.4891 | 332.087 |
| C\_media | Adopter in same media market | Same media market | 0.7421 | 0.2901 | 1.8982 | 0.5336 | 493.803 |
| C\_media\_adj | holding projects on file constant | Same media market | 0.9583 | 0.4229 | 2.1712 | 0.9186 | 332.397 |
| C\_attorney | Adopter with same outside attorney | Same outside attorney | 1.283 | 0.6902 | 2.3849 | 0.4308 | 493.665 |
| C\_attorney\_adj | holding projects on file constant | Same outside attorney | 1.29 | 0.793 | 2.0985 | 0.3051 | 331.851 |
| raw\_rate\_ratio | Rate ratio in the contagion note, no adjustment; Fisher exact p |   | 2.5366 | 1.3551 | 4.7479 | 0.004 |   |
| order\_perm | Adopters bordering an earlier adopter if the 40 had acted in random order: mean, 95% range; p = share of 5,000 orders at or above the observed 29 |   | 27.6462 | 25 | 30 | 0.252 |   |
| match\_displaced | Displaced projects with a successor under the match rule (of 70) |   | 44 |   |   |   |   |
| match\_other | Other withdrawn projects with a successor under the same rule (of 26) |   | 0 |   |   |   |   |
| match\_fisher | Share of displaced with a successor; Fisher exact p against the comparison group |   | 0.6286 |   |   | 0 |   |
| match\_shuffled | Displaced projects matched when owners are shuffled: mean and 95% range of 300 draws |   | 12.4433 | 7 | 17.525 |   |   |
| sv\_B-A | Survey: neighbor wording against none (B - A) |   | 0.0052 | -0.0574 | 0.0677 | 0.8717 |   |
| sv\_C-A | Survey: project wording against none (C - A) |   | 0.1553 | 0.0839 | 0.2267 | 0 |   |
| sv\_D-C | Survey: adding the neighbor to the project (D - C) |   | 0.0396 | -0.0318 | 0.1109 | 0.2773 |   |
| sv\_D-A | Survey: both against none (D - A) |   | 0.1949 | 0.1319 | 0.2578 | 0 |   |
| sv\_nbr\_pooled | Survey: neighbor wording, averaged over project wording |   | 0.0224 | -0.0198 | 0.0646 | 0.299 |   |
| sv\_proj\_pooled | Survey: project wording, averaged over neighbor wording |   | 0.1725 | 0.1288 | 0.2162 | 0 |   |
| sv\_level\_A | Survey: share supporting, form A |   | 0.3749 | 0.3238 | 0.426 | 0 |   |
| sv\_level\_B | Survey: share supporting, form B |   | 0.3801 | 0.3367 | 0.4234 | 0 |   |
| sv\_level\_C | Survey: share supporting, form C |   | 0.5302 | 0.4818 | 0.5786 | 0 |   |
| sv\_level\_D | Survey: share supporting, form D |   | 0.5698 | 0.5206 | 0.619 | 0 |   |
| sv\_heard | Survey: had heard of another county, unadjusted |   | 0.0953 | 0.0448 | 0.1458 | 0.0002 |   |
| sv\_heard\_adj | Survey: had heard, holding form, party, age, education and land constant |   | 0.0994 | 0.051 | 0.1478 | 0.0001 |   |

… (5 more rows in the original file)

**Sheet: Coding**

| Coding decisions |   |   |   |
|---|---|---|---|
| What was decided, why, and whether it matters. |   |   |   |
| item | decision | reason or basis | effect or check |
| Adoption | An adopter is a county whose board of commissioners adopted a county-wide moratorium on solar. First adoption only. | 40 counties. Excluded: 8 municipal moratoria (town limits only), 10 county moratoria on other subjects (landfill, RV parks, short-term rentals, event venues, cryptocurrency, data centers, stand-alone batteries), 8 extensions, 1 re-adoption. | Same count as the contagion note. |
| Hollis | The 2019 ordinance, later declared void, is the adoption date. The April 2020 re-adoption is not a second event. | The board's decision was made in 2019. | Dating Hollis from 2020 would remove one case of a neighbor acting first (Godwin) and add others; no conclusion depends on it. |
| Date of decision | The month the board called the public hearing. | Every hearing in the register led to adoption, so the call is the decision. Filings after it cannot have caused it. | This basis reproduces the 9.5 and 3.7 in the note exactly. Using adoption month gives 9.7 and 3.5. |
| Neighbor exposure | A bordering county adopted (vote date) in one of the 24 calendar months before the month in question. | Follows the contagion note. | 12-month and any-time windows tested: raw ratios 2.2 and 2.0. |
| County-months | 82 counties from January 2017 to the month of the hearing call, or June 2026. 6,960 county-months. | A county leaves the file once it has decided. |   |
| Large project | A request on a transmission line (20 MW or more) with a local filing. Distribution-level projects (7.5 MW or less, 31 to 58 acres) are not counted. | No board record cites a distribution-level project as a reason for a moratorium. | 21 distribution requests, 13 with a local filing, all in counties not on a line. Counting them as projects on file would not change the 14 boards that did not act: none had one pending that day. |
| On file | Filed with the county and not yet approved or withdrawn, whether or not accepted as complete. In the monthly file, measured on the first day of the month; at a hearing, on the day. | What a planning director would list for the board. | On the day of the hearing 28 counties had two or more, 9 one, 3 none. On the first of the month: 27, 10, 3 (one filing in Selwyn fell between). |
| Ownership | Parent = manager or member in the Secretary of State extract, with punctuation, case and corporate suffixes removed. | Names are as filed; the same firm appears in up to four spellings. | 23 parents. Fall Line Renewables is behind 61 of the 243 requests. |
| Displaced | A large project withdrawn between the hearing call and 365 days after adoption, and not accepted complete when the hearing was called. | SP-14 sections 3 and 4.3, interview R-04. Withdrawal codes were not used: they are unchecked, and projects known from the documents to have been displaced carry WD-2 and WD-5 as well as WD-3. | 70 projects. |
| Re-sited | A later project by the same parent, on a line that serves the county left, at 90 to 105 percent of the output, entering the queue from 30 days before to 180 days after the withdrawal. One to one. | No log of re-sited projects is kept (SP-14 section 5), so they were identified by rule. | 44 of 70. The rule finds all 8 of the cross-references in the queue notes. Three ambiguous cases are marked on the Links sheet. Stillhouse Field (from Church Branch) changes line; both lines serve Kimbrel. |
| Unfiled requests | Left out of the workbook and not used in any result. | Requests are confidential to Transmission Planning until a local filing is made, and the paper will be read in Siting. | Nine unfiled requests were also withdrawn under a moratorium. They had no presence in the county record. One fits the match rule, about the rate expected by chance. |
| Survey | Support = strongly or somewhat support. Don't know counted as not supporting. Weighted; intervals clustered by county. |   | The note gives 50 and 43 percent for those who had and had not heard. We find 52 and 43. Excluding don't know: 56 and 46. |
| Order of work | The displacement account was suggested by remarks in the Barrow, Jarrell, Lanark and Edgerton minutes. It was then tested on the queue, the company filings and the register. | Those four counties cannot count as independent confirmation of the idea. | The match rule was chosen after looking at the data. Nine variants were run (windows of 180, 270 and 365 days; bands of exact, 95 to 105 and 90 to 105 percent): 24 to 46 of 70 displaced projects matched, against 0 or 1 of 26 others. |
| Press | Clippings that carry the Cooperative's own figures are one source, not four. | Clippings 5 to 8 all cite the Cooperative's review or the wire story based on it. |   |

**Sheet: Counties**

| County file with adoption dates and derived measures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per study county. Lighter header = live formula or value derived for this study. Dates are for the first county-wide solar moratorium. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| county | population\_2020 | farmland\_acres\_2017 | median\_hh\_income | two\_party\_rep\_share\_2020 | high\_amenity | solar\_standards\_adopted | transmission\_lines | hosting\_capacity\_mw | regional\_council | media\_market | county\_attorney | on\_line | register\_ref | hearing\_called | adopted |
| Abercorn | 7240 | 98400 | 39700 | 58 | N |   |   | 0 | Region A | Western | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Aldine | 91400 | 85700 | 56600 | 57.6 | Y | 2014 | TL-2301 | 80 | Region A | Western | Ragsdale Coe, P.A. | 1 | MR-2019-015 | 2019-06-18 | 2019-08-20 |
| Amesbury | 30580 | 58500 | 49500 | 65.3 | N |   |   | 0 | Region A | Metro | In-house attorney | 0 |   |   |   |
| Ansley | 42390 | 55600 | 63600 | 68.1 | N |   |   | 0 | Region A | Western | In-house attorney | 0 |   |   |   |
| Barrow | 32290 | 144600 | 51600 | 50.4 | N | 2014 | TL-2301 | 160 | Region A | Metro | In-house attorney | 1 | MR-2018-006 | 2018-05-21 | 2018-08-20 |
| Bascom | 112590 | 92300 | 50800 | 44.1 | N |   | TL-2310 | 40 | Region A | Metro | Lyle &amp; Oakes, PLLC | 1 | MR-2021-038 | 2020-11-17 | 2021-02-16 |
| Belfield | 131310 | 51500 | 60700 | 56 | N |   |   | 0 | Region A | Western | In-house attorney | 0 |   |   |   |
| Birchard | 82210 | 97000 | 54500 | 50.3 | Y |   | TL-2301; TL-2310 | 80 | Region A | Metro | Pruitt &amp; Salley, PLLC | 1 | MR-2020-025 | 2020-03-10 | 2020-05-12 |
| Blanton | 41960 | 108700 | 65400 | 48.8 | Y |   | TL-2304 | 160 | Region D | Western | Lyle &amp; Oakes, PLLC | 1 | MR-2020-033 | 2020-06-09 | 2020-09-08 |
| Bridger | 56010 | 67700 | 43600 | 42.4 | N | 2014 |   | 0 | Region A | Metro | Pruitt &amp; Salley, PLLC | 0 |   |   |   |
| Calloway | 72030 | 74100 | 55800 | 66.9 | N |   |   | 0 | Region B | Metro | Pruitt &amp; Salley, PLLC | 0 |   |   |   |
| Carrick | 15490 | 133400 | 57800 | 62.2 | N |   |   | 0 | Region D | Coastal Plain | In-house attorney | 0 |   |   |   |
| Chatworth | 111340 | 111000 | 56800 | 73.8 | N |   |   | 0 | Region A | Western | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Clement | 37310 | 113800 | 61700 | 59.8 | N |   | TL-2301 | 80 | Region A | Metro | Lyle &amp; Oakes, PLLC | 1 | MR-2020-031 | 2020-07-07 | 2020-08-04 |
| Corbin | 56060 | 103000 | 60700 | 54.8 | N |   | TL-2310 | 120 | Region A | Metro | Pruitt &amp; Salley, PLLC | 1 | MR-2022-053 | 2022-04-12 | 2022-06-14 |
| Creswick | 51430 | 254500 | 52600 | 65.6 | Y |   | TL-2304 | 160 | Region D | Western | In-house attorney | 1 | MR-2019-019 | 2019-07-16 | 2019-09-17 |
| Dabney | 88060 | 63900 | 47700 | 79.2 | Y |   |   | 0 | Region B | Piedmont North | In-house attorney | 0 |   |   |   |
| Danforth | 98720 | 87600 | 60400 | 59.6 | Y |   |   | 0 | Region D | Western | In-house attorney | 0 |   |   |   |
| Delmar | 219530 | 99900 | 52800 | 63 | N |   |   | 0 | Region A | Metro | In-house attorney | 0 |   |   |   |
| Dunmore | 36560 | 104100 | 60300 | 72.2 | N |   | TL-2304 | 120 | Region D | Western | Pruitt &amp; Salley, PLLC | 1 | MR-2022-052 | 2022-01-13 | 2022-05-12 |
| Eastman | 24890 | 44100 | 63500 | 52 | Y |   | TL-2301 | 160 | Region B | Piedmont North | Lyle &amp; Oakes, PLLC | 1 | MR-2017-003 | 2017-10-03 | 2017-12-05 |
| Edgerton | 51600 | 35200 | 54100 | 47.4 | N | 2015 | TL-2307 | 160 | Region D | Western | Lyle &amp; Oakes, PLLC | 1 | MR-2026-080 | 2026-01-13 | 2026-04-14 |
| Elmore | 29750 | 134400 | 45100 | 46.7 | N |   |   | 0 | Region B | Metro | Ragsdale Coe, P.A. | 0 |   |   |   |
| Fairlie | 86040 | 110200 | 50500 | 63.6 | Y |   |   | 0 | Region D | Western | In-house attorney | 0 |   |   |   |
| Fenwick | 26810 | 83000 | 59000 | 67.9 | N |   |   | 0 | Region B | Piedmont North | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Finley | 51810 | 47000 | 50700 | 75.2 | N |   |   | 0 | Region B | Piedmont North | In-house attorney | 0 | MR-2023-062 | 2023-07-11 | 2023-09-05 |
| Garrick | 91230 | 56000 | 62300 | 57.4 | N |   | TL-2310; TL-2304 | 80 | Region D | Metro | In-house attorney | 1 | MR-2021-041 | 2021-02-02 | 2021-04-06 |
| Glenholt | 96190 | 41200 | 53000 | 43 | N |   | TL-2301 | 160 | Region B | Piedmont North | Ragsdale Coe, P.A. | 1 | MR-2017-001 | 2017-04-04 | 2017-06-06 |
| Godwin | 54640 | 43900 | 53800 | 41.4 | N |   | TL-2310; TL-2304 | 220 | Region D | Western | Ragsdale Coe, P.A. | 1 | MR-2019-020 | 2019-09-03 | 2019-10-01 |
| Grantley | 127250 | 115000 | 47600 | 61.5 | Y |   |   | 0 | Region B | Piedmont North | Pruitt &amp; Salley, PLLC | 0 |   |   |   |
| Hadley | 116730 | 98100 | 51900 | 71.8 | N |   |   | 0 | Region D | Western | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Halstead | 14440 | 80600 | 61700 | 64.2 | N |   |   | 0 | Region B | Metro | Pruitt &amp; Salley, PLLC | 0 |   |   |   |
| Harker | 61070 | 90100 | 49900 | 80.7 | N |   | TL-2301 | 160 | Region B | Sandhills | In-house attorney | 1 | MR-2018-007 | 2018-06-04 | 2018-10-01 |
| Hollis | 53930 | 89500 | 50000 | 44.8 | N |   | TL-2310 | 80 | Region D | Western | Ragsdale Coe, P.A. | 1 | MR-2019-018 | 2019-06-17 | 2019-09-16 |
| Huxford | 38600 | 53000 | 46300 | 54.1 | N |   |   | 0 | Region B | Piedmont North | In-house attorney | 0 |   |   |   |
| Ingram | 30480 | 115900 | 59100 | 57 | N | 2012 | TL-2304 | 160 | Region E | Metro | Lyle &amp; Oakes, PLLC | 1 | MR-2020-032 | 2020-08-04 | 2020-09-01 |
| Jarrell | 49150 | 63500 | 40200 | 74.8 | N |   | TL-2301 | 160 | Region C | Sandhills | In-house attorney | 1 | MR-2020-024 | 2020-02-13 | 2020-04-09 |
| Joyner | 62510 | 70700 | 47300 | 69.4 | N |   |   | 0 | Region D | Western | Ragsdale Coe, P.A. | 0 |   |   |   |
| Kershner | 57880 | 57000 | 60100 | 50 | N |   | TL-2307 | 40 | Region D | Metro | Lyle &amp; Oakes, PLLC | 1 | MR-2021-039 | 2020-12-07 | 2021-04-05 |
| Kimbrel | 124230 | 55000 | 64300 | 57.3 | N |   | TL-2307; TL-2310 | 160 | Region D | Metro | In-house attorney | 1 | MR-2022-048 | 2022-01-03 | 2022-04-04 |
| Lanark | 95770 | 94000 | 50800 | 60.8 | N |   | TL-2315 | 40 | Region C | Sandhills | In-house attorney | 1 | MR-2025-078 | 2025-06-02 | 2025-08-04 |
| Langdon | 31660 | 168100 | 60500 | 68.6 | N |   | TL-2304 | 40 | Region E | Metro | In-house attorney | 1 |   |   |   |
| Larkin | 28120 | 121800 | 36300 | 50 | Y | 2016 |   | 0 | Region C | Sandhills | In-house attorney | 0 |   |   |   |
| Ledford | 86590 | 89600 | 58800 | 57 | N |   |   | 0 | Region B | Sandhills | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Lorimer | 29380 | 90900 | 54900 | 66.3 | Y |   | TL-2304 | 40 | Region E | Piedmont North | Lyle &amp; Oakes, PLLC | 1 |   |   |   |
| Mabry | 53780 | 85200 | 42500 | 57 | N |   |   | 0 | Region E | Metro | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Marlow | 66810 | 107000 | 37900 | 48.2 | N |   | TL-2315 | 160 | Region C | Sandhills | In-house attorney | 1 | MR-2024-065 | 2024-01-02 | 2024-03-04 |
| Maxton | 98470 | 91300 | 48400 | 40.6 | N |   | TL-2304 | 40 | Region E | Piedmont North | Pruitt &amp; Salley, PLLC | 1 | MR-2020-030 | 2020-07-06 | 2020-08-03 |
| Merritt | 68760 | 110100 | 54600 | 60.6 | N | 2015 | TL-2315 | 80 | Region C | Sandhills | In-house attorney | 1 | MR-2024-067 | 2024-04-01 | 2024-05-06 |
| Milburn | 131730 | 28000 | 55500 | 53.3 | Y |   |   | 0 | Region E | Piedmont North | In-house attorney | 0 |   |   |   |
| Newsome | 34750 | 140000 | 53400 | 68.3 | N | 2014 | TL-2307 | 160 | Region E | Metro | Pruitt &amp; Salley, PLLC | 1 | MR-2023-061 | 2023-07-11 | 2023-08-01 |
| Norwood | 76650 | 46400 | 58800 | 66.5 | N |   |   | 0 | Region C | Coastal Plain | Lyle &amp; Oakes, PLLC | 0 |   |   |   |
| Oakley | 30260 | 199000 | 58200 | 53.7 | N |   | TL-2301 | 220 | Region C | Coastal Plain | Ragsdale Coe, P.A. | 1 | MR-2019-013 | 2018-12-03 | 2019-04-01 |
| Osgood | 54660 | 141600 | 41100 | 65 | N |   | TL-2307 | 40 | Region E | Piedmont North | In-house attorney | 1 | MR-2025-073 | 2025-02-13 | 2025-03-13 |
| Oxley | 52320 | 65900 | 49300 | 53.8 | N | 2013 | TL-2304 | 160 | Region B | Sandhills | Pruitt &amp; Salley, PLLC | 1 | MR-2022-054 | 2022-05-16 | 2022-06-20 |
| Pelham | 25050 | 146200 | 48300 | 66.5 | N |   |   | 0 | Region E | Piedmont North | Pruitt &amp; Salley, PLLC | 0 |   |   |   |
| Penrose | 7750 | 97100 | 60900 | 61.9 | Y |   |   | 0 | Region E | Piedmont North | Ragsdale Coe, P.A. | 0 | MR-2022-055 | 2022-06-07 | 2022-07-12 |

… (25 more rows and more columns in the original file)

**Sheet: Decisions**

| The 54 occasions on which a county board took up a solar moratorium |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Adopted = date the board called the hearing. Not adopted = date of the meeting. Source: moratorium\_register.xlsx, county boards, solar subjects only. |   |   |   |   |   |   |   |
| county | date | outcome | detail | register\_ref | large\_on\_file | borders\_adopter\_ever | borders\_adopter\_24m |
| Glenholt | 2017-04-04 | Adopted | Hearing called | MR-2017-001 | 1 | 0 | 0 |
| Huxford | 2017-09-14 | Not adopted | No motion | MR-2017-002 | 0 | 1 | 1 |
| Eastman | 2017-10-03 | Adopted | Hearing called | MR-2017-003 | 1 | 1 | 1 |
| Barrow | 2018-05-21 | Adopted | Hearing called | MR-2018-006 | 2 | 0 | 0 |
| Harker | 2018-06-04 | Adopted | Hearing called | MR-2018-007 | 2 | 1 | 1 |
| Fenwick | 2018-11-08 | Not adopted | Motion failed | MR-2018-009 | 0 | 1 | 1 |
| Oakley | 2018-12-03 | Adopted | Hearing called | MR-2019-013 | 2 | 0 | 0 |
| Selwyn | 2019-02-18 | Adopted | Hearing called | MR-2019-014 | 2 | 0 | 0 |
| Hollis | 2019-06-17 | Adopted | Hearing called | MR-2019-018 | 1 | 0 | 0 |
| Aldine | 2019-06-18 | Adopted | Hearing called | MR-2019-015 | 1 | 1 | 1 |
| Sandifer | 2019-07-15 | Adopted | Hearing called | MR-2019-017 | 5 | 0 | 0 |
| Creswick | 2019-07-16 | Adopted | Hearing called | MR-2019-019 | 2 | 0 | 0 |
| Godwin | 2019-09-03 | Adopted | Hearing called | MR-2019-020 | 2 | 0 | 0 |
| Amesbury | 2019-09-03 | Not adopted | No motion | MR-2019-016 | 0 | 1 | 1 |
| Carrick | 2020-01-21 | Not adopted | No motion | MR-2020-021 | 0 | 1 | 1 |
| Jarrell | 2020-02-13 | Adopted | Hearing called | MR-2020-024 | 2 | 1 | 1 |
| Birchard | 2020-03-10 | Adopted | Hearing called | MR-2020-025 | 2 | 1 | 1 |
| Radford | 2020-04-14 | Adopted | Hearing called | MR-2020-028 | 3 | 1 | 1 |
| Prescott | 2020-05-18 | Not adopted | Motion failed | MR-2020-027 | 0 | 1 | 1 |
| Blanton | 2020-06-09 | Adopted | Hearing called | MR-2020-033 | 2 | 1 | 1 |
| Maxton | 2020-07-06 | Adopted | Hearing called | MR-2020-030 | 2 | 0 | 0 |
| Clement | 2020-07-07 | Adopted | Hearing called | MR-2020-031 | 2 | 1 | 1 |
| Ingram | 2020-08-04 | Adopted | Hearing called | MR-2020-032 | 2 | 1 | 1 |
| Mabry | 2020-10-20 | Not adopted | Tabled, no further action | MR-2020-034 | 0 | 1 | 1 |
| Bascom | 2020-11-17 | Adopted | Hearing called | MR-2021-038 | 1 | 1 | 1 |
| Kershner | 2020-12-07 | Adopted | Hearing called | MR-2021-039 | 0 | 1 | 1 |
| Joyner | 2021-01-04 | Not adopted | Motion failed | MR-2021-035 | 0 | 1 | 1 |
| Calloway | 2021-01-05 | Not adopted | Motion failed | MR-2021-036 | 0 | 1 | 1 |
| Garrick | 2021-02-02 | Adopted | Hearing called | MR-2021-041 | 2 | 1 | 1 |
| Lanark | 2021-04-05 | Not adopted | No motion | MR-2021-040 | 0 | 1 | 1 |
| Tilden | 2021-08-17 | Adopted | Hearing called | MR-2021-045 | 2 | 0 | 0 |
| Chatworth | 2021-09-09 | Not adopted | Motion failed | MR-2021-044 | 0 | 1 | 1 |
| Tarleton | 2021-12-06 | Adopted | Hearing called | MR-2022-046 | 3 | 1 | 0 |
| Kimbrel | 2022-01-03 | Adopted | Hearing called | MR-2022-048 | 10 | 1 | 1 |
| Dunmore | 2022-01-13 | Adopted | Hearing called | MR-2022-052 | 1 | 1 | 0 |
| Redmond | 2022-02-07 | Adopted | Hearing called | MR-2022-049 | 4 | 1 | 0 |
| Corbin | 2022-04-12 | Adopted | Hearing called | MR-2022-053 | 1 | 1 | 1 |
| Waddell | 2022-04-14 | Not adopted | Motion failed | MR-2022-051 | 0 | 1 | 1 |
| Oxley | 2022-05-16 | Adopted | Hearing called | MR-2022-054 | 4 | 1 | 1 |
| Penrose | 2022-06-07 | Adopted | Hearing called | MR-2022-055 | 0 | 1 | 1 |
| Upchurch | 2022-07-14 | Adopted | Hearing called | MR-2022-056 | 2 | 1 | 1 |
| Elmore | 2023-01-03 | Not adopted | No motion | MR-2023-058 | 0 | 1 | 1 |
| Newsome | 2023-07-11 | Adopted | Hearing called | MR-2023-061 | 5 | 1 | 1 |
| Finley | 2023-07-11 | Adopted | Hearing called | MR-2023-062 | 0 | 1 | 0 |
| Shelburne | 2023-11-06 | Adopted | Hearing called | MR-2024-064 | 4 | 1 | 1 |
| Abercorn | 2023-11-14 | Not adopted | No motion | MR-2023-063 | 0 | 1 | 0 |
| Marlow | 2024-01-02 | Adopted | Hearing called | MR-2024-065 | 2 | 1 | 0 |
| Merritt | 2024-04-01 | Adopted | Hearing called | MR-2024-067 | 1 | 1 | 1 |
| Wexler | 2024-04-16 | Adopted | Hearing called | MR-2024-068 | 4 | 1 | 1 |
| Osgood | 2025-02-13 | Adopted | Hearing called | MR-2025-073 | 2 | 0 | 0 |
| Lanark | 2025-06-02 | Adopted | Hearing called | MR-2025-078 | 8 | 1 | 1 |
| Quarles | 2025-12-16 | Not adopted | Tabled, no further action | MR-2025-079 | 0 | 1 | 1 |
| Edgerton | 2026-01-13 | Adopted | Hearing called | MR-2026-080 | 2 | 0 | 0 |
| Quarles | 2026-03-17 | Adopted | Hearing called | MR-2026-081 | 1 | 1 | 1 |

**Sheet: Filings**

| Solar projects with a filing in the county record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Only requests with a local filing are listed. The other 72 queue requests are confidential to Transmission Planning (data notes, section 3) and are not used in any result. affiliate, large, displaced and resited are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| queue\_no | applicant\_entity | parent | affiliate | county | line\_id | mw\_ac | site\_acres | queue\_entry\_date | local\_filing\_date | accepted\_complete\_date | status | status\_date | withdrawal\_code | large | displaced |
| FLQ-15-001 | Persimmon Farm Energy Center, LLC | Stratus Field Energy | 0 | Norwood | DIST | 5 | 33 | 2015-11-09 | 2016-03-22 | 2016-08-01 | Approved | 2017-07-18 |   | 0 | 0 |
| FLQ-16-003 | Tobacco Gap Solar LLC | Fall Line Renewables | 1 | Delmar | DIST | 7.5 | 58 | 2016-02-26 | 2016-08-15 | 2016-11-03 | Approved | 2017-10-09 |   | 0 | 0 |
| FLQ-16-004 | Rocky Bottom PV, LLC | Westerleigh Solar | 0 | Glenholt | TL-2301 | 74.9 | 565 | 2016-03-08 | 2016-07-18 |   | Withdrawn | 2017-07-21 | WD-2 | 1 | 1 |
| FLQ-16-006 | Heron Knob Solar, LLC | Lodestar Solar Development | 0 | Ingram | TL-2304 | 100 | 734 | 2016-03-21 | 2016-10-28 | 2017-01-31 | Approved | 2017-09-13 |   | 1 | 0 |
| FLQ-16-009 | Flat Hill Solar LLC | Verity Grid Partners | 0 | Joyner | DIST | 7.5 | 51 | 2016-06-09 | 2016-09-08 | 2017-05-22 | Withdrawn | 2018-01-18 | WD-2 | 0 | 0 |
| FLQ-16-011 | Rocky Crossing PV, LLC | Verity Grid Partners | 0 | Harker | TL-2301 | 50 | 378 | 2016-10-03 | 2017-05-16 | 2017-09-25 | Approved | 2018-10-12 |   | 1 | 0 |
| FLQ-16-014 | Gum Field Solar Center, LLC | Tessaly Renewables | 0 | Jarrell | TL-2301 | 100 | 742 | 2016-12-12 | 2017-05-25 | 2017-08-30 | Approved | 2018-10-08 |   | 1 | 0 |
| FLQ-17-001 | Muddy Fork Energy Center, LLC | Saltgrass Power Partners | 0 | Oakley | TL-2301 | 50 | 326 | 2017-02-09 | 2017-05-24 | 2017-09-25 | Approved | 2018-09-13 |   | 1 | 0 |
| FLQ-17-005 | Hickory Fork Solar I, LLC | Corvane Energy Partners | 0 | Jarrell | TL-2301 | 50 | 391 | 2017-03-24 | 2017-05-04 | 2017-08-28 | Approved | 2018-09-03 |   | 1 | 0 |
| FLQ-17-008 | Wolf Run Solar, LLC | Arden Peak Energy | 0 | Redmond | TL-2301 | 35 | 258 | 2017-04-11 | 2017-08-23 | 2017-12-11 | Approved | 2018-09-17 |   | 1 | 0 |
| FLQ-17-012 | Deep Landing Solar LLC | Verity Grid Partners | 0 | Eastman | TL-2301 | 74.9 | 596 | 2017-05-19 | 2017-07-05 |   | Withdrawn | 2017-12-08 | WD-3 | 1 | 1 |
| FLQ-17-014 | Poplar Grove Solar I, LLC | Corvane Energy Partners | 0 | Barrow | TL-2301 | 80 | 659 | 2017-06-16 | 2017-10-16 |   | Withdrawn | 2018-10-10 | WD-3 | 1 | 1 |
| FLQ-17-015 | White Fork Solar Farm, LLC | Hallmark Photovoltaic | 0 | Sandifer | TL-2304 | 50 | 353 | 2017-06-16 | 2017-12-04 | 2018-05-28 | Approved | 2019-02-14 |   | 1 | 0 |
| FLQ-17-016 | Persimmon Pond Solar LLC | Corvane Energy Partners | 0 | Ridley | DIST | 7.5 | 48 | 2017-07-12 | 2018-01-15 | 2018-04-16 | Approved | 2019-01-11 |   | 0 | 0 |
| FLQ-17-020 | Stone Ridge Solar I, LLC | Ironbridge Renewables | 0 | Upchurch | TL-2307 | 35 | 283 | 2017-07-25 | 2018-01-15 | 2018-06-25 | Withdrawn | 2019-03-25 | WD-1 | 1 | 0 |
| FLQ-17-021 | Sweetgum Station Solar LLC | Blue Heron Generation | 0 | Jarrell | TL-2301 | 35 | 247 | 2017-07-26 | 2018-02-07 |   | Withdrawn | 2019-07-02 | WD-1 | 1 | 0 |
| FLQ-17-022 | Poplar Landing Energy Center, LLC | Corvane Energy Partners | 0 | Harker | TL-2301 | 74.9 | 507 | 2017-08-15 | 2017-10-20 |   | Withdrawn | 2019-01-04 | WD-5 | 1 | 1 |
| FLQ-17-023 | Walnut Grove Solar Center, LLC | Fall Line Renewables | 1 | Glenholt | TL-2301 | 20 | 126 | 2017-09-21 | 2018-04-09 | 2018-12-04 | Withdrawn | 2019-03-19 | WD-1 | 1 | 0 |
| FLQ-17-024 | Wolf Ridge Solar I, LLC | Amberline Renewables | 0 | Clement | TL-2301 | 50 | 385 | 2017-10-02 | 2017-12-04 | 2018-04-10 | Withdrawn | 2019-05-01 | WD-2 | 1 | 0 |
| FLQ-17-026 | Laurel Grove Energy Center, LLC | Westerleigh Solar | 0 | Barrow | TL-2301 | 74.9 | 529 | 2017-10-10 | 2017-11-15 |   | Withdrawn | 2018-11-22 | WD-3 | 1 | 1 |
| FLQ-17-029 | Mill Hollow Solar I, LLC | Saltgrass Power Partners | 0 | Kimbrel | TL-2307 | 50 | 365 | 2017-12-13 | 2018-06-19 |   | Withdrawn | 2019-12-11 | WD-2 | 1 | 0 |
| FLQ-18-002 | Deep Bottom Energy Center, LLC | Lodestar Solar Development | 0 | Oxley | TL-2304 | 20 | 156 | 2018-01-15 | 2018-03-19 |   | Withdrawn | 2019-02-25 | WD-1 | 1 | 0 |
| FLQ-18-004 | Beaver Farm Energy Center, LLC | Fall Line Renewables | 1 | Oakley | TL-2301 | 35 | 284 | 2018-01-23 | 2018-03-19 | 2018-09-18 | Approved | 2019-02-22 |   | 1 | 0 |
| FLQ-18-005 | Sandy Gap Solar Farm, LLC | Brightmoor Energy Holdings | 0 | Winslow | DIST | 5 | 32 | 2018-02-05 | 2018-08-06 | 2019-02-08 | Approved | 2019-11-19 |   | 0 | 0 |
| FLQ-18-006 | Church Ridge Solar Center, LLC | Verity Grid Partners | 0 | Jarrell | TL-2301 | 74.9 | 466 | 2018-02-12 | 2018-05-18 | 2018-08-03 | Approved | 2019-06-12 |   | 1 | 0 |
| FLQ-18-008 | Stillhouse Knob Solar Farm, LLC | Corvane Energy Partners | 0 | Tilden | TL-2307 | 80 | 581 | 2018-03-07 | 2018-07-02 | 2018-09-17 | Approved | 2019-10-03 |   | 1 | 0 |
| FLQ-18-010 | Rocky Gap Solar Farm, LLC | Fall Line Renewables | 1 | Oakley | TL-2301 | 74.9 | 522 | 2018-03-16 | 2018-09-03 |   | Withdrawn | 2019-04-19 | WD-3 | 1 | 1 |
| FLQ-18-011 | Walnut Station Solar LLC | Corvane Energy Partners | 0 | Selwyn | TL-2301 | 65 | 476 | 2018-03-19 | 2018-05-11 | 2019-01-28 | Approved | 2019-09-20 |   | 1 | 0 |
| FLQ-18-014 | Poplar Hollow Solar LLC | Lodestar Solar Development | 0 | Redmond | TL-2301 | 65 | 488 | 2018-05-09 | 2018-11-06 | 2019-05-13 | Approved | 2019-10-02 |   | 1 | 0 |
| FLQ-18-015 | Flat Grove Solar I, LLC | Longleaf Merchant Power | 0 | Creswick | TL-2304 | 100 | 761 | 2018-05-18 | 2018-12-10 |   | Withdrawn | 2019-12-04 | WD-3 | 1 | 1 |
| FLQ-18-017 | Crooked Branch Solar Farm, LLC | Corvane Energy Partners | 0 | Sandifer | TL-2304 | 74.9 | 539 | 2018-06-04 | 2018-11-07 |   | Withdrawn | 2019-10-21 | WD-3 | 1 | 1 |
| FLQ-18-019 | White Branch Solar Center, LLC | Fall Line Renewables | 1 | Sandifer | TL-2304 | 120 | 786 | 2018-06-26 | 2019-01-15 | 2019-06-05 | Approved | 2020-04-20 |   | 1 | 0 |
| FLQ-18-021 | Bear Gap Solar Center, LLC | Fall Line Renewables | 1 | Sandifer | TL-2304 | 80 | 565 | 2018-08-03 | 2019-03-08 |   | Withdrawn | 2019-11-04 | WD-5 | 1 | 1 |
| FLQ-18-023 | Walnut Farm Solar Center, LLC | Lodestar Solar Development | 0 | Sandifer | TL-2304 | 35 | 226 | 2018-08-08 | 2019-02-14 |   | Withdrawn | 2019-10-09 | WD-2 | 1 | 1 |
| FLQ-18-025 | Tobacco Station PV, LLC | Fall Line Renewables | 1 | Godwin | TL-2310 | 80 | 630 | 2018-08-24 | 2019-02-12 |   | Withdrawn | 2019-11-12 | WD-3 | 1 | 1 |
| FLQ-18-027 | Bear Station Solar Farm, LLC | Fall Line Renewables | 1 | Radford | TL-2304 | 35 | 285 | 2018-08-24 | 2019-02-22 | 2019-09-04 | Approved | 2020-04-15 |   | 1 | 0 |
| FLQ-18-032 | Broad Landing PV, LLC | Corvane Energy Partners | 0 | Creswick | TL-2304 | 50 | 365 | 2018-09-24 | 2018-11-19 |   | Withdrawn | 2019-11-12 | WD-3 | 1 | 1 |
| FLQ-18-035 | Grassy Field Solar Center, LLC | Stratus Field Energy | 0 | Lorimer | TL-2304 | 120 | 811 | 2018-10-23 | 2019-04-08 | 2019-10-16 | Approved | 2020-04-08 |   | 1 | 0 |
| FLQ-18-037 | Muddy Meadow Solar I, LLC | Corvane Energy Partners | 0 | Aldine | TL-2301 | 76 | 633 | 2018-11-02 | 2018-12-17 |   | Withdrawn | 2019-09-19 | WD-2 | 1 | 1 |
| FLQ-18-038 | Flat Ridge Solar I, LLC | Sablewood Energy Group | 0 | Bascom | TL-2310 | 20 | 162 | 2018-11-05 | 2019-06-03 | 2019-09-20 | Approved | 2020-11-02 |   | 1 | 0 |
| FLQ-18-044 | Red Field Solar Farm, LLC | Verity Grid Partners | 0 | Hollis | TL-2310 | 120 | 845 | 2018-12-18 | 2019-02-26 |   | Withdrawn | 2019-10-02 | WD-3 | 1 | 1 |
| FLQ-19-006 | Fox Landing Solar LLC | Blue Heron Generation | 0 | Maxton | TL-2304 | 74.9 | 557 | 2019-01-25 | 2019-05-13 | 2019-07-16 | Approved | 2020-08-20 |   | 1 | 0 |
| FLQ-19-007 | Gum Creek Solar Farm, LLC | Westerleigh Solar | 0 | Selwyn | TL-2301 | 71.2 | 522 | 2019-01-28 | 2019-02-11 |   | Withdrawn | 2019-08-06 | WD-5 | 1 | 1 |
| FLQ-19-011 | Church Run Solar Farm, LLC | Palisade Sun | 0 | Ingram | TL-2304 | 50 | 324 | 2019-02-25 | 2019-09-16 |   | Withdrawn | 2020-11-10 | WD-3 | 1 | 1 |
| FLQ-19-012 | Cedar Branch Solar LLC | Torrance Bay Power | 0 | Radford | TL-2315 | 120 | 980 | 2019-03-11 | 2019-07-16 |   | Withdrawn | 2020-09-17 | WD-2 | 1 | 1 |
| FLQ-19-013 | Mill Bottom Solar LLC | Tessaly Renewables | 0 | Godwin | TL-2304 | 120 | 895 | 2019-03-28 | 2019-08-27 |   | Withdrawn | 2020-01-24 | WD-3 | 1 | 1 |
| FLQ-19-014 | Red Knob Solar Center, LLC | Blue Heron Generation | 0 | Pickard | DIST | 7.5 | 47 | 2019-04-05 | 2019-06-10 | 2020-01-20 | Withdrawn | 2020-06-08 | WD-1 | 0 | 0 |
| FLQ-19-016 | Briar Hollow Solar LLC | Lodestar Solar Development | 0 | Sandifer | TL-2304 | 80 | 534 | 2019-04-15 | 2019-06-05 |   | Withdrawn | 2019-11-15 | WD-3 | 1 | 1 |
| FLQ-19-022 | Cane Meadow Energy Center, LLC | Verity Grid Partners | 0 | Radford | TL-2315 | 74.9 | 609 | 2019-05-22 | 2019-07-19 | 2020-01-20 | Approved | 2020-09-14 |   | 1 | 0 |
| FLQ-19-025 | Hickory Bottom Solar I, LLC | Fall Line Renewables | 1 | Jarrell | TL-2301 | 74.9 | 504 | 2019-06-27 | 2019-08-26 |   | Withdrawn | 2020-05-04 | WD-3 | 1 | 1 |
| FLQ-19-026 | Persimmon Field PV, LLC | Hallmark Photovoltaic | 0 | Oxley | TL-2304 | 20 | 164 | 2019-07-02 | 2019-11-15 | 2020-01-21 | Approved | 2021-06-18 |   | 1 | 0 |
| FLQ-19-027 | Cotton Landing Solar, LLC | Amberline Renewables | 0 | Osgood | TL-2307 | 20 | 142 | 2019-07-10 | 2020-02-03 |   | Withdrawn | 2021-09-15 | WD-1 | 1 | 0 |
| FLQ-19-030 | Deep Fork Solar Farm, LLC | Saltgrass Power Partners | 0 | Clement | TL-2301 | 74.9 | 587 | 2019-07-23 | 2019-11-26 | 2020-02-10 | Approved | 2020-10-20 |   | 1 | 0 |
| FLQ-19-031 | Sweetgum Creek Solar LLC | Quillon Energy | 0 | Clement | TL-2301 | 120 | 842 | 2019-07-26 | 2020-01-28 |   | Withdrawn | 2020-11-09 | WD-5 | 1 | 1 |
| FLQ-19-035 | Sweetgum Hill PV, LLC | Ironbridge Renewables | 0 | Blanton | TL-2304 | 50 | 334 | 2019-09-11 | 2019-11-14 |   | Withdrawn | 2020-10-07 | WD-2 | 1 | 1 |
| FLQ-19-037 | Pleasant Creek Solar Center, LLC | Corvane Energy Partners | 0 | Jarrell | TL-2301 | 76 | 549 | 2019-09-30 | 2019-12-11 |   | Withdrawn | 2020-06-15 | WD-5 | 1 | 1 |
| FLQ-19-040 | Clay Farm Energy Center, LLC | Ironbridge Renewables | 0 | Amesbury | DIST | 7.5 | 49 | 2019-11-01 | 2020-04-21 | 2020-07-16 | Approved | 2021-06-09 |   | 0 | 0 |

… (114 more rows and more columns in the original file)

**Sheet: Links**

| 44 projects withdrawn under a moratorium and filed again in another county |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Match rule: same parent company; a line that serves the county left; output within 90 to 105 percent; new queue entry from 30 days before to 180 days after withdrawal; one new project for each old one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| link | from\_queue\_no | to\_queue\_no | parent | affiliate | from\_county | to\_county | from\_line | to\_line | from\_mw | to\_mw | mw\_ratio | withdrawn | new\_queue\_entry | new\_local\_filing | days\_to\_queue |
| 1 | FLQ-16-004 | FLQ-17-026 | Westerleigh Solar | 0 | Glenholt | Barrow | TL-2301 | TL-2301 | 74.9 | 74.9 | 1 | 2017-07-21 | 2017-10-10 | 2017-11-15 | 81 |
| 2 | FLQ-17-012 | FLQ-18-006 | Verity Grid Partners | 0 | Eastman | Jarrell | TL-2301 | TL-2301 | 74.9 | 74.9 | 1 | 2017-12-08 | 2018-02-12 | 2018-05-18 | 66 |
| 3 | FLQ-17-014 | FLQ-18-037 | Corvane Energy Partners | 0 | Barrow | Aldine | TL-2301 | TL-2301 | 80 | 76 | 0.95 | 2018-10-10 | 2018-11-02 | 2018-12-17 | 23 |
| 4 | FLQ-17-026 | FLQ-19-007 | Westerleigh Solar | 0 | Barrow | Selwyn | TL-2301 | TL-2301 | 74.9 | 71.2 | 0.951 | 2018-11-22 | 2019-01-28 | 2019-02-11 | 67 |
| 5 | FLQ-18-010 | FLQ-19-025 | Fall Line Renewables | 1 | Oakley | Jarrell | TL-2301 | TL-2301 | 74.9 | 74.9 | 1 | 2019-04-19 | 2019-06-27 | 2019-08-26 | 69 |
| 6 | FLQ-18-021 | FLQ-20-007 | Fall Line Renewables | 1 | Sandifer | Radford | TL-2304 | TL-2304 | 80 | 80 | 1 | 2019-11-04 | 2020-02-25 | 2020-05-22 | 113 |
| 7 | FLQ-18-025 | FLQ-19-052 | Fall Line Renewables | 1 | Godwin | Ingram | TL-2310 | TL-2304 | 80 | 76 | 0.95 | 2019-11-12 | 2019-12-10 | 2020-03-09 | 28 |
| 8 | FLQ-18-032 | FLQ-20-010 | Corvane Energy Partners | 0 | Creswick | Blanton | TL-2304 | TL-2304 | 50 | 50 | 1 | 2019-11-12 | 2020-03-02 | 2020-05-19 | 111 |
| 9 | FLQ-18-037 | FLQ-19-037 | Corvane Energy Partners | 0 | Aldine | Jarrell | TL-2301 | TL-2301 | 76 | 76 | 1 | 2019-09-19 | 2019-09-30 | 2019-12-11 | 11 |
| 10 | FLQ-18-044 | FLQ-19-048 | Verity Grid Partners | 0 | Hollis | Birchard | TL-2310 | TL-2310 | 120 | 120 | 1 | 2019-10-02 | 2019-11-15 | 2020-01-20 | 44 |
| 11 | FLQ-19-007 | FLQ-19-047 | Westerleigh Solar | 0 | Selwyn | Redmond | TL-2301 | TL-2301 | 71.2 | 71.2 | 1 | 2019-08-06 | 2019-11-12 | 2020-02-21 | 98 |
| 12 | FLQ-19-011 | FLQ-20-057 | Palisade Sun | 0 | Ingram | Dunmore | TL-2304 | TL-2304 | 50 | 47.5 | 0.95 | 2020-11-10 | 2020-11-30 | 2021-01-22 | 20 |
| 13 | FLQ-19-012 | FLQ-20-042 | Torrance Bay Power | 0 | Radford | Oxley | TL-2315 | TL-2304 | 120 | 120 | 1 | 2020-09-17 | 2020-10-05 | 2020-11-10 | 18 |
| 14 | FLQ-19-013 | FLQ-20-006 | Tessaly Renewables | 0 | Godwin | Birchard | TL-2304 | TL-2310 | 120 | 114 | 0.95 | 2020-01-24 | 2020-02-05 | 2020-04-01 | 12 |
| 15 | FLQ-19-016 | FLQ-19-049 | Lodestar Solar Development | 0 | Sandifer | Oxley | TL-2304 | TL-2304 | 80 | 80 | 1 | 2019-11-15 | 2019-12-02 | 2020-06-10 | 17 |
| 16 | FLQ-19-025 | FLQ-20-030 | Fall Line Renewables | 1 | Jarrell | Redmond | TL-2301 | TL-2301 | 74.9 | 71.2 | 0.951 | 2020-05-04 | 2020-07-06 | 2020-10-19 | 63 |
| 17 | FLQ-19-031 | FLQ-21-014 | Quillon Energy | 0 | Clement | Redmond | TL-2301 | TL-2301 | 120 | 120 | 1 | 2020-11-09 | 2021-04-19 | 2021-05-14 | 161 |
| 18 | FLQ-19-035 | FLQ-21-006 | Ironbridge Renewables | 0 | Blanton | Tarleton | TL-2304 | TL-2304 | 50 | 47.5 | 0.95 | 2020-10-07 | 2021-02-12 | 2021-03-22 | 128 |
| 19 | FLQ-19-048 | FLQ-20-051 | Verity Grid Partners | 0 | Birchard | Kimbrel | TL-2310 | TL-2310 | 120 | 120 | 1 | 2020-07-13 | 2020-10-23 | 2020-12-01 | 102 |
| 20 | FLQ-19-052 | FLQ-20-048 | Fall Line Renewables | 1 | Ingram | Garrick | TL-2304 | TL-2304 | 76 | 76 | 1 | 2020-09-10 | 2020-10-22 | 2020-12-11 | 42 |
| 21 | FLQ-20-001 | FLQ-20-046 | Corvane Energy Partners | 0 | Maxton | Oxley | TL-2304 | TL-2304 | 35 | 33.2 | 0.949 | 2020-09-14 | 2020-10-19 | 2021-01-26 | 35 |
| 22 | FLQ-20-003 | FLQ-20-049 | Dovetail Energy | 0 | Clement | Redmond | TL-2301 | TL-2301 | 100 | 100 | 1 | 2020-08-11 | 2020-10-22 | 2021-01-11 | 72 |
| 23 | FLQ-20-008 | FLQ-21-018 | Lodestar Solar Development | 0 | Bascom | Kimbrel | TL-2310 | TL-2310 | 80 | 80 | 1 | 2021-03-01 | 2021-05-14 | 2021-08-23 | 74 |
| 24 | FLQ-20-010 | FLQ-20-065 | Corvane Energy Partners | 0 | Blanton | Tarleton | TL-2304 | TL-2304 | 50 | 52.5 | 1.05 | 2020-10-19 | 2020-12-18 | 2021-01-05 | 60 |
| 25 | FLQ-20-028 | FLQ-21-048 | Fall Line Renewables | 1 | Garrick | Ingram | TL-2304 | TL-2304 | 50 | 50 | 1 | 2021-07-21 | 2021-10-11 | 2021-12-27 | 82 |
| 26 | FLQ-20-048 | FLQ-21-032 | Fall Line Renewables | 1 | Garrick | Corbin | TL-2304 | TL-2310 | 76 | 68.4 | 0.9 | 2021-05-03 | 2021-06-17 | 2021-09-03 | 45 |
| 27 | FLQ-21-003 | FLQ-22-026 | Verity Grid Partners | 0 | Kimbrel | Newsome | TL-2307 | TL-2307 | 80 | 72 | 0.9 | 2022-06-20 | 2022-09-09 | 2022-10-04 | 81 |
| 28 | FLQ-21-013 | FLQ-22-005 | Sablewood Energy Group | 0 | Tilden | Quarles | TL-2315 | TL-2307 | 100 | 105 | 1.05 | 2021-11-25 | 2022-02-07 | 2022-05-27 | 74 |
| 29 | FLQ-21-018 | FLQ-22-029 | Lodestar Solar Development | 0 | Kimbrel | Newsome | TL-2310 | TL-2307 | 80 | 84 | 1.05 | 2022-06-24 | 2022-09-26 | 2022-11-14 | 94 |
| 30 | FLQ-21-041 | FLQ-22-020 | Fall Line Renewables | 1 | Kimbrel | Newsome | TL-2307 | TL-2307 | 120 | 126 | 1.05 | 2022-04-06 | 2022-06-20 | 2022-09-19 | 75 |
| 31 | FLQ-21-045 | FLQ-22-017 | Fall Line Renewables | 1 | Kimbrel | Newsome | TL-2310 | TL-2307 | 47.5 | 47.5 | 1 | 2022-05-10 | 2022-05-23 | 2022-08-15 | 13 |
| 32 | FLQ-21-050 | FLQ-22-028 | Northgate Clean Energy | 0 | Upchurch | Shelburne | TL-2307 | TL-2307 | 80 | 80 | 1 | 2022-08-26 | 2022-09-19 | 2022-10-18 | 24 |
| 33 | FLQ-21-054 | FLQ-23-001 | Fall Line Renewables | 1 | Upchurch | Shelburne | TL-2307 | TL-2307 | 80 | 80 | 1 | 2022-11-09 | 2023-01-05 | 2023-04-04 | 57 |
| 34 | FLQ-22-017 | FLQ-24-009 | Fall Line Renewables | 1 | Newsome | Osgood | TL-2307 | TL-2307 | 47.5 | 45.1 | 0.949 | 2023-11-14 | 2024-04-15 | 2024-05-09 | 153 |
| 35 | FLQ-22-020 | FLQ-24-001 | Fall Line Renewables | 1 | Newsome | Whitlow | TL-2307 | TL-2307 | 126 | 132.3 | 1.05 | 2023-11-02 | 2024-01-26 | 2024-02-20 | 85 |
| 36 | FLQ-22-029 | FLQ-23-024 | Lodestar Solar Development | 0 | Newsome | Shelburne | TL-2307 | TL-2307 | 84 | 79.8 | 0.95 | 2023-11-06 | 2023-12-25 | 2024-01-19 | 49 |
| 37 | FLQ-23-001 | FLQ-24-011 | Fall Line Renewables | 1 | Shelburne | Osgood | TL-2307 | TL-2307 | 80 | 80 | 1 | 2024-03-27 | 2024-06-12 | 2024-07-26 | 77 |
| 38 | FLQ-23-006 | FLQ-24-013 | Stratus Field Energy | 0 | Shelburne | Quarles | TL-2307 | TL-2307 | 80 | 76 | 0.95 | 2024-06-03 | 2024-06-12 | 2024-08-06 | 9 |
| 39 | FLQ-23-012 | FLQ-24-018 | Corvane Energy Partners | 0 | Merritt | Lanark | TL-2315 | TL-2315 | 65 | 58.5 | 0.9 | 2024-07-11 | 2024-10-14 | 2024-12-12 | 95 |
| 40 | FLQ-23-014 | FLQ-24-017 | Fall Line Renewables | 1 | Wexler | Lanark | TL-2315 | TL-2315 | 50 | 50 | 1 | 2024-08-06 | 2024-10-03 | 2024-12-16 | 58 |
| 41 | FLQ-23-018 | FLQ-24-021 | Verity Grid Partners | 0 | Wexler | Lanark | TL-2315 | TL-2315 | 80 | 80 | 1 | 2024-09-06 | 2024-12-18 | 2025-01-20 | 103 |
| 42 | FLQ-24-003 | FLQ-24-016 | Lodestar Solar Development | 0 | Merritt | Lanark | TL-2315 | TL-2315 | 50 | 52.5 | 1.05 | 2024-08-05 | 2024-09-16 | 2024-12-16 | 42 |
| 43 | FLQ-24-009 | FLQ-25-011 | Fall Line Renewables | 1 | Osgood | Edgerton | TL-2307 | TL-2307 | 45.1 | 45.1 | 1 | 2025-05-07 | 2025-10-27 | 2025-11-14 | 173 |
| 44 | FLQ-24-011 | FLQ-25-004 | Fall Line Renewables | 1 | Osgood | Edgerton | TL-2307 | TL-2307 | 80 | 84 | 1.05 | 2025-03-24 | 2025-04-09 | 2025-05-28 | 16 |

… (more columns in the original file)

**Sheet: Panel**

| County-month file: 82 counties from January 2017 to the month the board called its hearing, or June 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Filings and neighbors are measured on the first day of the month. nbr\_24m = a bordering county adopted in one of the previous 24 months. All columns after month\_start are formulas. |   |   |   |   |   |   |   |   |
| county | month\_no | month\_start | hearing\_called | nbr\_24m | large\_on\_file | resited\_on\_file | on\_file\_group | hearing\_within\_12m |
| Abercorn | 1 | 2017-01-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 2 | 2017-02-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 3 | 2017-03-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 4 | 2017-04-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 5 | 2017-05-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 6 | 2017-06-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 7 | 2017-07-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 8 | 2017-08-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 9 | 2017-09-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 10 | 2017-10-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 11 | 2017-11-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 12 | 2017-12-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 13 | 2018-01-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 14 | 2018-02-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 15 | 2018-03-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 16 | 2018-04-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 17 | 2018-05-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 18 | 2018-06-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 19 | 2018-07-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 20 | 2018-08-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| Abercorn | 21 | 2018-09-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 22 | 2018-10-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 23 | 2018-11-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 24 | 2018-12-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 25 | 2019-01-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 26 | 2019-02-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 27 | 2019-03-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 28 | 2019-04-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 29 | 2019-05-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 30 | 2019-06-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 31 | 2019-07-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 32 | 2019-08-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 33 | 2019-09-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 34 | 2019-10-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 35 | 2019-11-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 36 | 2019-12-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 37 | 2020-01-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 38 | 2020-02-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 39 | 2020-03-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 40 | 2020-04-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 41 | 2020-05-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 42 | 2020-06-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 43 | 2020-07-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 44 | 2020-08-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 45 | 2020-09-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 46 | 2020-10-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 47 | 2020-11-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 48 | 2020-12-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 49 | 2021-01-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 50 | 2021-02-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 51 | 2021-03-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 52 | 2021-04-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 53 | 2021-05-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 54 | 2021-06-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 55 | 2021-07-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 56 | 2021-08-01 | 0 | 1 | 0 | 0 | 0 | 0 |
| Abercorn | 57 | 2021-09-01 | 0 | 0 | 0 | 0 | 0 | 0 |

… (6,903 more rows in the original file)

**Sheet: Survey**

| Resident survey, 3 to 20 October 2024 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: resident\_survey\_2024.csv. support = 1 for strongly or somewhat support; 0 otherwise, including don't know. |   |   |   |   |   |   |   |   |   |   |   |   |
| resp\_id | county | form | weight | age\_group | educ | party | owns\_5\_acres | q2\_solar\_in\_county | q4\_heard\_other\_county | q7\_support\_pause | support | on\_line |
| 10001 | Jarrell | B | 0.725 | 65+ | Some college | R | N | Oppose | Y | Strongly support | 1 | 1 |
| 10002 | Redmond | A | 0.837 | 35-49 | BA+ | I | Y | Unsure | N | Strongly oppose | 0 | 1 |
| 10003 | Kimbrel | A | 1.458 | 18-34 | BA+ | D | N | Oppose | Y | Somewhat oppose | 0 | 1 |
| 10004 | Harker | C | 0.694 | 65+ | Some college | I | N | Oppose | Y | Strongly support | 1 | 1 |
| 10005 | Langdon | D | 0.643 | 50-64 | BA+ | R | N | Oppose | Y | Somewhat support | 1 | 1 |
| 10006 | Upchurch | C | 0.491 | 65+ | BA+ | I | N | Unsure | Y | Strongly oppose | 0 | 1 |
| 10007 | Oakley | D | 0.607 | 50-64 | BA+ | R | N | Oppose | N | Strongly support | 1 | 1 |
| 10008 | Quarles | A | 0.61 | 65+ | BA+ | D | Y | Support | Y | Somewhat oppose | 0 | 1 |
| 10009 | Osgood | A | 0.938 | 65+ | Some college | D | N | Oppose | N | Somewhat oppose | 0 | 1 |
| 10010 | Clement | A | 2.116 | 18-34 | HS or less | D | N | Oppose | Y | Somewhat oppose | 0 | 1 |
| 10011 | Jarrell | B | 0.548 | 50-64 | BA+ | R | N | Support | N | Strongly oppose | 0 | 1 |
| 10012 | Fairlie | D | 0.804 | 65+ | HS or less | R | N | Oppose | N | Somewhat support | 1 | 0 |
| 10013 | Fenwick | C | 1.042 | 65+ | HS or less | R | N | Oppose | Y | DK | 0 | 0 |
| 10014 | Bascom | B | 1.474 | 35-49 | HS or less | R | Y | Oppose | Y | Strongly support | 1 | 1 |
| 10015 | Godwin | B | 0.939 | 65+ | HS or less | R | N | Support | Y | Somewhat oppose | 0 | 1 |
| 10016 | Stockard | A | 0.704 | 50-64 | Some college | I | N | Support | N | Somewhat oppose | 0 | 0 |
| 10017 | Fairlie | B | 0.586 | 50-64 | BA+ | D | N | Support | N | Somewhat oppose | 0 | 0 |
| 10018 | Blanton | C | 2.546 | 18-34 | HS or less | D | N | Support | N | Strongly oppose | 0 | 1 |
| 10019 | Barrow | B | 0.78 | 50-64 | Some college | R | N | Oppose | Y | Somewhat support | 1 | 1 |
| 10020 | Shelburne | C | 0.926 | 35-49 | BA+ | R | N | Oppose | N | Somewhat support | 1 | 1 |
| 10021 | Redmond | D | 2.599 | 18-34 | HS or less | R | Y | Support | N | Somewhat support | 1 | 1 |
| 10022 | Wakely | A | 1.771 | 35-49 | HS or less | I | N | Oppose | N | Strongly support | 1 | 1 |
| 10023 | Maxton | C | 1.399 | 35-49 | HS or less | R | N | Oppose | Y | DK | 0 | 1 |
| 10024 | Pelham | B | 0.745 | 50-64 | Some college | I | N | Oppose | Y | Somewhat support | 1 | 0 |
| 10025 | Newsome | B | 0.451 | 65+ | BA+ | R | N | Support | Y | Somewhat support | 1 | 1 |
| 10026 | Tarrow | C | 1.371 | 18-34 | BA+ | R | N | Unsure | N | Strongly support | 1 | 0 |
| 10027 | Jarrell | D | 0.625 | 65+ | BA+ | R | N | Support | Y | Somewhat support | 1 | 1 |
| 10028 | Radford | D | 1.226 | 50-64 | HS or less | R | Y | Unsure | Y | Strongly support | 1 | 1 |
| 10029 | Glenholt | A | 1.486 | 35-49 | HS or less | I | N | Support | Y | Strongly support | 1 | 1 |
| 10030 | Abercorn | D | 1.081 | 50-64 | HS or less | R | N | Oppose | Y | Somewhat support | 1 | 0 |
| 10031 | Norwood | D | 0.412 | 65+ | BA+ | I | N | Unsure | Y | Strongly support | 1 | 0 |
| 10032 | Joyner | C | 0.809 | 65+ | HS or less | I | Y | Oppose | N | Somewhat oppose | 0 | 0 |
| 10033 | Oxley | C | 0.808 | 50-64 | Some college | R | N | Oppose | N | Strongly oppose | 0 | 1 |
| 10034 | Wakely | B | 0.542 | 65+ | BA+ | I | N | Oppose | N | Somewhat support | 1 | 1 |
| 10035 | Wakely | D | 1.066 | 35-49 | Some college | D | N | Oppose | N | Somewhat oppose | 0 | 1 |
| 10036 | Bridger | A | 0.767 | 65+ | HS or less | I | N | Oppose | N | Somewhat oppose | 0 | 0 |
| 10037 | Elmore | B | 0.714 | 50-64 | BA+ | I | N | Unsure | N | Somewhat oppose | 0 | 0 |
| 10038 | Fairlie | A | 0.726 | 50-64 | BA+ | D | Y | Unsure | N | Somewhat oppose | 0 | 0 |
| 10039 | Godwin | B | 1.249 | 18-34 | BA+ | I | Y | Support | N | Strongly oppose | 0 | 1 |
| 10040 | Osgood | D | 0.572 | 65+ | BA+ | R | N | Support | Y | Strongly support | 1 | 1 |
| 10041 | Edgerton | D | 0.951 | 65+ | HS or less | D | N | Support | N | Strongly support | 1 | 1 |
| 10042 | Corbin | B | 0.889 | 50-64 | Some college | D | N | Unsure | Y | Somewhat oppose | 0 | 1 |
| 10043 | Calloway | A | 1.143 | 50-64 | HS or less | R | N | Support | N | Strongly oppose | 0 | 0 |
| 10044 | Calloway | B | 0.84 | 50-64 | BA+ | I | N | Support | N | Somewhat oppose | 0 | 0 |
| 10045 | Delmar | B | 1.145 | 50-64 | HS or less | I | Y | Oppose | Y | Strongly oppose | 0 | 0 |
| 10046 | Waddell | C | 1.482 | 18-34 | Some college | D | Y | Support | N | Somewhat oppose | 0 | 0 |
| 10047 | Corbin | B | 1.315 | 18-34 | BA+ | R | N | Support | Y | Somewhat oppose | 0 | 1 |
| 10048 | Langdon | D | 1.948 | 18-34 | Some college | R | N | Unsure | Y | Somewhat oppose | 0 | 1 |
| 10049 | Ansley | B | 0.59 | 50-64 | BA+ | I | N | Unsure | N | Strongly oppose | 0 | 0 |
| 10050 | Osgood | B | 0.992 | 65+ | HS or less | I | N | Unsure | N | Strongly oppose | 0 | 1 |
| 10051 | Grantley | D | 0.503 | 65+ | BA+ | R | N | Oppose | N | Strongly support | 1 | 0 |
| 10052 | Maxton | C | 0.717 | 65+ | Some college | D | N | Unsure | N | Strongly oppose | 0 | 1 |
| 10053 | Joyner | C | 0.64 | 50-64 | BA+ | I | N | Oppose | Y | Strongly support | 1 | 0 |
| 10054 | Bridger | D | 0.528 | 65+ | BA+ | I | N | Support | N | Somewhat support | 1 | 0 |
| 10055 | Dunmore | A | 1.023 | 50-64 | HS or less | I | N | Support | Y | Somewhat oppose | 0 | 1 |
| 10056 | Danforth | C | 0.877 | 50-64 | Some college | I | N | Oppose | N | Somewhat oppose | 0 | 0 |
| 10057 | Creswick | A | 0.479 | 65+ | BA+ | R | Y | Oppose | N | Somewhat support | 1 | 1 |

… (2,355 more rows in the original file)

**Sheet: Documents**

| Coding of the documentary evidence |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every minute extract, interview, clipping and ordinance, coded for whether a neighbor is mentioned and whether a large project was on file. |   |   |   |   |   |   |   |   |
| source | item | county | date | type or role | neighbor mentioned | large project on file | what the record shows | coded as |
| Minutes | Extract 1 | Huxford | 2017-09-14 | Board item, not adopted | Yes: prompted the item | No | Item raised because Glenholt had acted. Staff had no application. No motion. | Neighbor puts subject on agenda; no action without a project |
| Minutes | Extract 2 | Barrow | 2018-05-21 | Hearing called | No | Yes: 2 | Two filings a month apart, 1,190 acres. Laurel Grove's engineering was 'already done for another site of the same size'. | Project load; re-siting corroborated |
| Minutes | Extract 3 | Fenwick | 2018-11-08 | Board item, not adopted | Yes: 'on both sides of us now' | No | Harker ordinance handed out. No line, no filing. Failed 1-4. | Direct contagion appeal, rejected for want of a project |
| Minutes | Extract 4 | Jarrell | 2020-02-13 | Hearing called | Text only: Harker ordinance requested | Yes: 2 | 'One was something the county could manage and two was a pattern.' Land agent had been in Aldine under another company name. | Project load; re-siting corroborated; neighbor used for drafting |
| Minutes | Extract 5 | Blanton | 2020-06-09 | Hearing called | Asked about, set aside | Yes: 2 | 'We had one, and we were working with them. Now we have two.' Second filing unusually complete. | Project load; re-siting corroborated |
| Minutes | Extract 6 | Kershner | 2020-12-07 | Hearing called | Yes: the stated reason | No | 'When the last gate on the road is open, that is the one the cows go through.' Carried 3-2 with no application. | Contagion (anticipated deflection) |
| Minutes | Extract 7 | Lanark | 2021-04-05 | Board item, not adopted | Yes: Oakley, Jarrell | No | 'There is nothing before us. If there is, we will take it up.' No motion. | Neighbor puts subject on agenda; no action without a project |
| Minutes | Extract 8 | Chatworth | 2021-09-09 | Board item, not adopted | Yes: Blanton, Creswick | No | Failed 2-3. A member would vote for it 'the day a filing came in'. Line does not cross the county. | Neighbor puts subject on agenda; no action without a project |
| Minutes | Extract 9 | Penrose | 2022-06-07 | Hearing called | No | No | Pause tied to rewrite of the development ordinance; 1998 text has no solar standards. | Planning calendar |
| Minutes | Extract 10 | Newsome | 2023-07-11 | Hearing called | Yes: one member followed Kimbrel | Yes: 5 | Five filings, 2,717 acres in four months. 'We went from nothing to five.' | Project load; neighbor mentioned |
| Minutes | Extract 11 | Finley | 2023-07-11 | Hearing called | No | No | Pause tied to comprehensive plan map. No filings. | Planning calendar |
| Minutes | Extract 12 | Lanark | 2025-06-02 | Hearing called | Asked whether others were in the same position | Yes: 8 | 'There was nothing before us then. Look at the table now.' Two packets carried a Merritt parcel number. | Project load; re-siting corroborated; same board as 2021 |
| Minutes | Extract 13 | Quarles | 2025-12-16 and 2026-03-17 | Tabled, then hearing called | Yes in December; no in March | No in December; yes: 1 in March | The member who moved to table in December moved the hearing in March: 'there was no project, and now there was one'. | Project load; same board, same neighbors |
| Minutes | Extract 14 | Edgerton | 2026-01-13 | Hearing called | No: 'nobody to copy from' | Yes: 2 | Layouts had 'been through design once already'. No adjoining county had acted. | Project load; re-siting corroborated; contradicts contagion |
| Interview | R-01 | Newsome | 2026-08-11 | County commissioner | Yes: Kimbrel, Kershner | Yes | 'I didn't want to be next ... to have them land on us.' Nothing to put on an agenda when Kimbrel acted. Without the filings: 'Probably not.' Opening question asked about other counties. | Names neighbor; attributes the vote to projects |
| Interview | R-02 | Blanton | 2026-08-13 | Planning director | Yes: Creswick made 'the politics easier' | Yes | 'With one, you negotiate. With two ...' Pause came from staff. Ordinance was the attorney's form. | Names neighbor as reassurance; attributes the vote to projects |
| Interview | R-03 | Lanark | 2026-08-19 | County manager | Yes: Jarrell, Marlow | Yes | 2021: 'Nothing ... We had no applications.' 2025: eight. 'If we had had one, I think we would have processed it.' 'Domino effect' was the interviewer's phrase. | Names neighbor; attributes the vote to projects |
| Interview | R-04 | (independent developer) | 2026-08-26 | Land acquisition manager | 'Everyone in the business says they do' | n/a | Sites are chosen by line capacity first. A displaced developer moves rather than waits. Boards have gone against the respondent 40 to 60 miles from the last one. | Supports displacement mechanism |
| Interview | R-05 | Redmond | 2026-09-02 | Organizer, residents' group | Clement named as the origin of a project, not as an example | Yes: 4 | Board declined twice and acted 'after Bear Branch', when four were on file. One company's earlier project was pulled in Clement the summer before. | Project load; re-siting corroborated |
| Interview | R-06 | (several counties) | 2026-09-09 | Contract county attorney | Boards ask 'all the time' | n/a | Asking about neighbors 'makes them comfortable. I don't know that it changes their minds.' Similar text comes from the statute. | Neighbor as reassurance; text explained by statute |
| Interview | R-07 | (affiliate) | 2026-09-15 | Project manager, Fall Line Renewables | No | n/a | Unprotected projects go to the next county on a ranked list under SP-14, against a target date. | Confirms re-siting procedure |
| Interview | R-08 | Kershner | 2026-09-22 | County commissioner | Yes: Godwin, Hollis, Ingram | No | 'Whatever was headed there was going to come to us.' Nothing came. | Contagion (anticipated deflection) |
| Press | Clipping 1 | Barrow | 2018-05-24 | Local reporting | No | Yes | Two plans covering almost 1,200 acres in a month. | Independent; project load |
| Press | Clipping 2 | Jarrell | 2020-02-19 | Local reporting | Harker 'not discussed at length' | Yes | 'One was a curiosity. Two got a vote.' Options like those in Aldine, released in September. | Independent; project load; re-siting corroborated |
| Press | Clipping 3 | Lanark | 2021-04-08 | Local reporting | Yes | No | 'There is nothing before us.' | Independent; no action without a project |
| Press | Clipping 4 | (general) | Summer 2022 | Guest column | Yes | n/a | Author states he has not studied the moratoria systematically. | Opinion, not a finding |
| Press | Clipping 5 | Merritt | 2024-10-22 | Wire story | Yes | n/a | 'Like falling dominoes, according to a review by Fall Line Power Cooperative.' Trade group had circulated the Cooperative's figures. | Derived from Siting's own figures |
| Press | Clipping 6 | Wexler | 2024-10-23 | Wire story with local additions | Yes | n/a | Same wire text. | Derived from Siting's own figures |
| Press | Clipping 7 | (Tri-County) | 2024-10-24 | Rewrite of the wire story | Yes | n/a | Quotes the 'industry manager' from the wire story. | Derived from Siting's own figures |
| Press | Clipping 8 | (regional) | 2024-11-04 | Business report | Yes | n/a | 'According to figures from Fall Line Power Cooperative.' | Derived from Siting's own figures |
| Press | Clipping 9 | Osgood | 2025-02-18 | Local reporting | 'First among the counties around it' | Yes: 2 | Two projects, 861 acres, filed eleven weeks apart. | Independent; project load; contradicts contagion |
| Press | Clipping 10 | Edgerton | 2026-01-15 | Local reporting | 'No county that touches Edgerton' | Yes: 2 | Both designed before the company settled on Edgerton. Same manager for both companies. | Independent; project load; re-siting corroborated; contradicts contagion |
| Ordinance | A-1 | Barrow | 2018-08-20 | Attorney: in-house | No | Yes | One paragraph, no headings. Cites two applications. | Pre-2020 form |
| Ordinance | A-2 | Hollis | 2019-09-16 | Attorney: Ragsdale Coe, P.A. | No | Yes | Three lines. Declared void 24 Feb 2020 for lack of the statutory statements. | Pre-2020 form |
| Ordinance | A-3 | Blanton | 2020-09-08 | Attorney: Lyle &amp; Oakes, PLLC | No | Yes: 2 | Four headings matching the statute. Cites two pending applications. | Statutory form |
| Ordinance | A-4 | Kershner | 2021-04-05 | Attorney: Lyle &amp; Oakes, PLLC | Yes: neighboring counties have paused | No | Four headings matching the statute. The only one of six that cites other counties. | Statutory form; contagion (anticipated deflection) |
| Ordinance | A-5 | Oxley | 2022-06-20 | Attorney: Pruitt &amp; Salley, PLLC | No | Yes: 4 | Four headings. Section 2 refers to 'the unincorporated area of Birchard County', another client of the same firm. | Statutory form; copied through the attorney |
| Ordinance | A-6 | Newsome | 2023-08-01 | Attorney: Pruitt &amp; Salley, PLLC | No | Yes: 5 | Four headings. Same alternatives and Section 4 wording as Oxley. | Statutory form; copied through the attorney |

… (3 more sheets in the original file: Adjacency, Lines, Code)

## Solar\_moratoria\_working\_paper.docx

[Open the file](output/Solar_moratoria_working_paper.docx) · Word document, 1.0 MB

Working paper, WO-2026-11487. Public Affairs Research, Charlotte. Records to 30 June 2026. County names are study pseudonyms.

#### Summary

**With one clear exception, boards in our area have not adopted solar moratoria because their neighbors did. They have adopted when large solar projects were on file in their own county, usually two or more.** One moratorium does help bring about the next, but what travels is projects, not example. When a county closes, developers file the same projects in another county on the same transmission line. Our affiliate, Fall Line Renewables, does this under procedure SP-14.

**What the record shows**

- **A neighbor’s moratorium gets the subject discussed but not adopted.** Fourteen times, a board took up a moratorium and let it drop. All 14 counties bordered one that had already adopted. None had a large project on file. In the 37 cases where at least one was on file, the board went ahead.

- **The note’s main statistic is correct but misleading.** Boards with a recently adopting neighbor did act at about 2.5 times the rate of others. Among counties with the same number of projects on file, the two groups acted at about the same rate.

- **Residents respond to projects, not neighbors.** In our 2024 survey, telling people that a neighboring county had paused solar did not change support for a pause (38 percent against 37). Telling them a company had applied to build in their county raised it to 53.

- **Displaced projects turn up elsewhere.** Of 70 large projects withdrawn under a moratorium, 44 can be traced to a new filing in another county, 16 of them the affiliate’s. Of 26 withdrawn in other circumstances, none can.

- **Moratoria have followed the affiliate’s projects to counties with no adopting neighbor.** In Osgood and Edgerton, which adopted in 2025 and 2026, the only large projects on file were ones the affiliate had moved there. Neither county bordered an earlier adopter.

**How strong the evidence is.** It is strong that projects on file, not neighbors, drive adoption, and that displaced projects are filed again along the line. It is moderate that moved projects caused particular moratoria: 18 of the 40 boards had at least one on file, but we cannot know what else would have been filed.

**Where the explanation does not hold.** Kershner adopted with no project on file because its neighbors had, as the contagion account predicts. Penrose and Finley adopted to fit a planning schedule. Nine counties acted on a single project. A modest effect of neighbors, up to a doubling of the rate, cannot be ruled out.

**What this means for the premise of SP-14 section 4.4.** The section assumes that a county is at risk because it borders an adopter. The evidence does not support that. The risk comes from projects on file, and a moved project adds to it wherever it goes. Keeping projects out of adjoining counties has changed where they arrive, not what has happened after they arrive.

#### 1. The question and the record

Since July 2024 Siting has worked from the view that county solar moratoria spread by contagion. The Executive Committee has asked whether that view is sound. This paper states it as a theory, sets it against the alternatives, and tests them all on the same record: the moratorium register, the interconnection queue, company filings with the Secretary of State, county data, the 2024 resident survey, and the minutes, interviews, clippings and legal file.

Five terms are used throughout. The workbook lists every coding decision and its effect.

- An **adopter** is a county whose board adopted a county-wide solar moratorium. There are 40. Town moratoria, moratoria on other subjects, extensions and re-adoptions are not counted.

- The **decision** is dated to the meeting at which the board called the public hearing. Every hearing in the register led to adoption, so the call is where the choice was made.

- A **large project** connects to one of the five transmission lines (20 MW or more) and has a local filing. It is **on file** from that filing until it is approved or withdrawn.

- A project is **displaced** if it is withdrawn under a moratorium before the county has accepted it as complete.

- It is **re-sited** if the same parent company then files a project of about the same size in another county on the line.

#### 2. The contagion account as a theory

Stated so that it can be wrong, the theory is this: *a board’s adoption of a moratorium raises the chance that the boards of adjoining counties will adopt, through its example and whether or not those counties face a project of their own.* Mr. Lane’s note gives two routes. Boards see that it can be done, and residents hear of it and ask for the same. The Kershner minutes suggest a third: a board may act because it expects its neighbors’ projects to be turned toward it.

All three need a shared border or close contact, and none needs a project on file. That last clause matters. If boards act only when they have projects, then nearby counties could act one after another simply because projects arrive in nearby counties. Table 1 sets out what should and should not be seen.

| **If contagion is true**                                                                         | **Found?** | **Evidence**                                                                               |
|--------------------------------------------------------------------------------------------------|------------|--------------------------------------------------------------------------------------------|
| We should see adopters border earlier adopters more often than the map alone would produce       | No         | 29 of 39 did. If the same 40 counties had acted in random order, about 28 would have (4.1) |
| We should see a neighbor’s adoption raise the rate among counties with the same projects on file | No         | Ratio 1.0, with a 95% interval of 0.5 to 2.0 (4.2)                                         |
| We should see some boards adopt on example alone                                                 | One case   | Kershner (section 8)                                                                       |
| We should see residents support a pause more when told a neighbor has one                        | No         | 38 percent against 37 (4.4)                                                                |
| We should not see boards with adopting neighbors repeatedly decline to act                       | Seen       | 14 occasions, all in counties bordering an adopter (4.3)                                   |
| We should not see moratoria start in counties with no adopting neighbor, years after the first   | Seen       | Osgood in 2025 and Edgerton in 2026 (6.3)                                                  |

Table . Predictions of the contagion account, and what the record shows

“We should see” rows support contagion if found. “We should not see” rows count against it if seen.

#### 3. The alternatives

Table 2 lists the other explanations. The note considers the first two and project filings. We add planning schedules, other routes by which boards could influence one another, and a two-part account that we developed from the record.

| **Explanation**               | **What it predicts**                                                                                            | **Result**                                                                                             |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| **Party**                     | Adoption rises with Republican share                                                                            | No. Adopters are somewhat less Republican (5.3)                                                        |
| **Scenery and second homes**  | High-amenity counties adopt more                                                                                | No clear difference: 20 percent of adopters and 19 percent of others are high-amenity (5.3)            |
| **Planning schedule**         | Adoption coincides with a plan or code rewrite, with no project on file                                         | Yes, in two counties: Penrose and Finley                                                               |
| **Influence by other routes** | Counties that share a regional council, media market or outside attorney follow one another                     | No. With projects held constant the ratios are 1.3 (0.6 to 2.6), 1.0 (0.4 to 2.2) and 1.3 (0.8 to 2.1) |
| **Project load**              | Boards act when large projects are on file, more so when there are several, and do not act otherwise            | **Yes, strongly** (5.1)                                                                                |
| **Displacement**              | Projects stopped in one county reappear in others on the same line, adjoining or not, and add to the load there | **Yes** (section 6)                                                                                    |

Table . Alternative explanations, what each predicts, and the result

Ratios compare the rate at which boards called a hearing. 95 percent intervals in parentheses.

**The displacement account.** Load explains why a board acts. Displacement explains where some of the load comes from. A line gains capacity, developers file along it, and boards facing several projects adopt. Projects not yet accepted as complete must stop. Their design, studies and equipment are still good, so the developer files again on the same line. The new filing adds to the load in that county.

This account is wrong if displaced projects mostly disappear, if projects withdrawn for other reasons reappear just as often, if boards are unmoved by the number of projects on file, or if re-sited projects arrive and nothing follows. We did not begin with it. Remarks in the Barrow, Jarrell, Lanark and Edgerton minutes suggested it: a planner in Lanark, for example, noticed that two packets “still had a Merritt County parcel number on one sheet.” It was then tested on sources that played no part in suggesting it, chiefly the queue, the company filings and the register.

#### 4. Testing contagion

##### 4.1 Borders

The note reports that 29 of the 39 adopters after Glenholt (74 percent) bordered an earlier adopter. The count is right. But by June 2026, 40 of the 42 counties that had *never* adopted bordered an adopter too. With 40 of 82 counties adopting, and most of them strung along five lines, nearly everyone has an adopting neighbor (Figure 1).

The fair comparison is with chance. We kept the same 40 adopters and shuffled the order in which they acted 5,000 times. On average 27.6 bordered an earlier adopter, and a quarter of the shuffles gave 29 or more. The map shows where adoption happened. It does not show that neighbors caused it.

Figure . Adoption follows the transmission lines

(picture: Map of the 82 study counties shaded by year of adoption, with five transmission lines. Thirty-eight of 40 adopters lie on a line. Twelve counties, all off the lines, raised a moratorium and never adopted.)

Drawn from Map 1 in the data notes. Lanark and Quarles raised the subject once without acting and adopted later. They are shown as adopters.

##### 4.2 Rates

The note’s second item can be reproduced exactly. Counties with a neighbor that adopted in the previous 24 months called hearings at 9.5 per thousand county-months, against 3.7 for the rest. The ratio is 2.5, with a 95 percent interval of 1.4 to 4.7.

Counties next to adopters, however, also tend to have more projects on file. Figure 2 separates the two. With no large project on file, almost no one acts, whatever the neighbors have done. With two or more on file, boards act often, and those *without* an adopting neighbor act at least as often as those with one. Once the number of projects is held constant, the ratio falls from 2.5 to 1.0 (0.5 to 2.0). Among only the 43 counties on a line, it falls from 3.0 to 1.1. Other windows tell the same story. The ratio falls from 1.8 to 1.0 for adoptions in the previous 12 months, and from 1.8 to 1.4 (0.7 to 2.7) for a neighbor that adopted at any earlier time.

Figure . Projects on file, not neighbors, separate boards that act from boards that do not

(picture: Bar chart of hearings called per thousand county-months. None on file: 1.0 with an adopting neighbor and 0.2 without. One on file: 31.6 and 16.7. Two or more: 93.0 and 126.4.)

82 counties, January 2017 to June 2026, each followed until its board called a hearing. Hearings and county-months in parentheses. Projects are counted on the first of the month.

##### 4.3 Boards that talked and did not act

The register records 54 occasions on which a board took up a solar moratorium. Table 3 sorts them by what was on file that day.

| **Large projects on file** | **Called a hearing** | **Did not adopt** | **Of those not adopting, bordered an adopter** |
|----------------------------|----------------------|-------------------|------------------------------------------------|
| None                       | 3                    | 14                | 14                                             |
| One                        | 9                    | 0                 | n/a                                            |
| Two or more                | 28                   | 0                 | n/a                                            |

Table . What boards did when the subject came up

In 13 of the 14, a neighbor had adopted within the previous 24 months. The register covers agenda items and motions. Informal requests are not recorded: a Redmond organizer says the board turned her group away twice while projects were on file (R-05).

In these 14 cases the contagion account had everything it needs. In Fenwick a commissioner handed out Harker’s ordinance and said, “We have them on both sides of us now.” Staff said the county had no solar filing of any kind, and the motion failed 1 to 4. In Chatworth a member said she would vote for a moratorium “the day a filing came in.”

Two boards were in this position twice. Lanark took no action in 2021, with adopters next door and nothing on file, and adopted in 2025 with eight projects on file. “There was nothing before us then,” a commissioner said. “Look at the table now.” Quarles tabled the matter in December 2025. The same commissioner moved the hearing in March 2026, after a project had been filed in January. No neighbor had adopted in between. What had changed was the project on file.

Neighbors do matter at one stage. Where nothing was on file, boards with a recently adopting neighbor raised the subject and let it drop 12 times in 2,091 county-months, against once in 4,153 for the rest. Attention spreads across borders. Adoption does not follow from attention.

##### 4.4 Residents

The 2024 survey contains an experiment. Before being asked whether they would support a one-year pause, residents were randomly given one of four introductions. Because assignment was random, differences between the groups can be read as effects of the wording.

Figure . A local project moves opinion and a neighbor’s moratorium does not

(picture: Support for a one-year pause by question wording: none 37 percent, neighboring county paused 38, company applied here 53, both 57, with 95 percent intervals.)

2,412 interviews, weighted. “Don’t know” counts as not supporting. Interviews ended on 20 October 2024, two days before the “dominoes” press stories began.

Mentioning a neighbor’s pause moved support by 0.5 points (-5.7 to 6.8). Mentioning a local project moved it by 15.5 points (8.4 to 22.7). Adding the neighbor to the project gained a further 4.0 points, which is within the range of chance (-3.2 to 11.1).

#### 5. What does explain adoption

##### 5.1 Projects on file

Boards called hearings at a rate of 0.5 per thousand county-months with no large project on file, 22 with one, and 104 with two or more. Two or more brings about five times the rate of one (4.9, interval 2.1 to 11.4). All 31 counties that at any time had two or more on file adopted. Of the 10 line counties that never had more than one, six did.

Officials describe the same threshold. In Jarrell a commissioner said one project “was something the county could manage and two was a pattern.” Blanton’s planning director put it this way: “With one, you negotiate.” With two on the same road she had a cumulative question “and I had no text for that” (R-02). Asked whether the Newsome board would have adopted without the filings, a commissioner said, “Probably not” (R-01). Lanark’s manager said that with one project, “I think we would have processed it” (R-03).

The note calls filings “the occasion for the vote and not its cause, since counties have dealt with applications for years.” The queue shows otherwise. Two large projects were filed in 2016 and 28 in 2020. Half of the 37 counties that acted with projects on file did so within 14 months of their first large filing, and the 14 boards with no filing had the same example in front of them and did nothing.

##### 5.2 Where and when

Large projects go where a line has room. An independent developer ranks sites “wire first” (R-04), and SP-14 gives hosting capacity the most weight. Of the 43 counties on a line, 38 adopted. Of the 39 that are not, two did, although 38 of those 39 bordered an adopter.

The order of adoption follows the same logic (Figure 4). Each line gained capacity at a different date. Of 114 first filings, 69 came in the 24 months after capacity was added on their line and 18 before. Hearings follow the filings. Re-sited filings come later: 40 of 44 arrived a year or more after the capacity did. This second wave is what makes adoption appear to move from county to county.

Figure . Filings follow new capacity, hearings follow filings, and re-sited projects extend the sequence

(picture: Timeline for each of the five lines from 2016 to 2026 showing when capacity was added, first filings, re-sited filings, and hearings called.)

One mark per large project. A hearing is shown on each line on which the county had a project on file. Penrose and Finley are not on a line. Hollis and Godwin acted on filings made before TL-2310 gained capacity.

##### 5.3 Other explanations together

Table 4 enters the explanations side by side. County traits alone explain little. Projects on file improve the fit greatly, and adding the traits does not improve it further. Once projects are included, the neighbor term is 1.0 in both models.

|                                         | **Neighbor only** | **Traits only**     | **Neighbor and projects** | **All**             |
|-----------------------------------------|-------------------|---------------------|---------------------------|---------------------|
| Neighbor adopted in previous 24 months  | 2.1 (1.0 to 4.4)  |                     | 1.0 (0.5 to 2.0)          | 1.0 (0.5 to 2.1)    |
| One large project on file, against none |                   |                     | 48 (13 to 184)            | 45 (12 to 174)      |
| Two or more on file, against none       |                   |                     | 237 (65 to 859)           | 270 (70 to 1,031)   |
| Republican share, per 10 points         |                   | 0.48 (0.29 to 0.80) |                           | 0.68 (0.50 to 0.94) |
| High-amenity county                     |                   | 1.3 (0.6 to 3.1)    |                           | 2.0 (0.9 to 4.6)    |
| Solar standards already in place        |                   | 2.0 (0.9 to 4.2)    |                           | 0.7 (0.4 to 1.3)    |
| Fit (AIC, lower is better)              | 490               | 481                 | 332                       | 333                 |

Table . Rate of calling a hearing: ratios from four models

6,960 county-months, 40 hearings. Complementary log-log models with a time trend; 95 percent intervals clustered by county. 1.0 means no difference. The project ratios are very large and imprecise because so few boards act with nothing on file. The trait models also include income and farmland (workbook, Models sheet).

One trait stands out. Republican counties were *less* likely to adopt (the average two-party share was 56.7 percent among adopters and 62.5 among others), and this persists with projects held constant. We have no tested explanation. Whether a county already had solar standards made no clear difference. In Barrow and Newsome officials said their standards had been written for much smaller sites.

#### 6. How one moratorium leads to another

##### 6.1 Displaced projects are filed again

SP-14 does not require a log of re-sited projects, so we identified them by rule. The new project must have the same parent company in the Secretary of State filings, a line that serves the county left, 90 to 105 percent of the output, and a queue entry between 30 days before and 180 days after the withdrawal. The project company’s name changes every time, so the link does not show in the queue.

Of 70 displaced projects, 44 (63 percent) have a match. Of 26 large projects withdrawn in other circumstances, none does. Shuffling owners at random among the displaced projects still yields about 12 matches, so a few of the 44 may be coincidences. But 17 are supported by a separate record: eight by cross-references in the queue notes, all of which the rule finds, and nine by minutes, interviews, press or the Hollis order.

Most of the moves, 27 of 44, were to counties that do *not* adjoin the one left. Contagion cannot account for a link of that kind. The line can.

|                                                   | **Fall Line Renewables** | **Independent developers** | **All** |
|---------------------------------------------------|--------------------------|----------------------------|---------|
| Displaced by a moratorium                         | 21                       | 49                         | 70      |
| Re-sited to another county                        | 16                       | 28                         | 44      |
| to an adjoining county                            | 8                        | 9                          | 17      |
| to a county that does not adjoin                  | 8                        | 19                         | 27      |
| Re-sited projects since approved                  | 1                        | 10                         | 11      |
| Other withdrawn projects matched by the same rule | 0 of 7                   | 0 of 19                    | 0 of 26 |

Table . Projects displaced and re-sited

Status at 30 June 2026. Fourteen of the affiliate’s 16 re-sited projects were later withdrawn and one was still active.

##### 6.2 What they add at the other end

When the 40 boards called their hearings, 95 large projects were on file among them and 31 of those were re-sited. Eighteen boards had at least one. In five counties (Aldine, Corbin, Edgerton, Jarrell and Osgood) re-sited projects were all there was. In 11, removing them would have left fewer than two. Their part has grown: 3 of 11 hearings before 2020 involved a re-sited project, and 15 of 29 since.

Boards do not treat re-sited projects differently. With one on file, the rate was 33 per thousand county-months if it was re-sited and 20 if not. With two or more it was 95 if any were re-sited and 119 if none were. These differences are within chance. A re-sited project counts because it is one more project, not because of its history.

Figure 5 follows six of the affiliate’s designs. One 80 MW design passed through Godwin, Ingram, Garrick and Corbin, and each board called a hearing while it was on file. Independent developers show the same pattern, including one design that went from Bascom to Kimbrel, Newsome and Shelburne.

Figure . Six of the affiliate’s project designs, from county to county

(picture: Timeline of six affiliate designs moving between counties from 2018 to 2026, with a marker where each county called a hearing.)

Each row is one design, labeled with its first output. Gaps run from withdrawal to the next local filing. The affiliate’s other two moves were single steps.

##### 6.3 Since July 2024

Revision 3 of SP-14 took effect on 1 July 2024. Under section 4.4 a displaced affiliate project may not be filed in an adjoining county until 12 months after the moratorium. This makes a useful test. If moratoria spread by example, projects sent past the neighboring counties should find boards at no special risk. If they spread by displacement, moratoria should follow the projects.

The rule did change where projects went. Before it, 8 of the affiliate’s 12 re-sited projects went to an adjoining county. Under it, none of 4 did. Those four were filed in Osgood, Lanark and Edgerton (two). All three counties then adopted.

| **County** | **Hearing called** | **Bordered an earlier adopter** | **Large projects on file** | **Re-sited** | **Affiliate, re-sited** |
|------------|--------------------|---------------------------------|----------------------------|--------------|-------------------------|
| Osgood     | February 2025      | No                              | 2                          | 2            | 2                       |
| Lanark     | June 2025          | Yes                             | 8                          | 4            | 1                       |
| Edgerton   | January 2026       | No                              | 2                          | 2            | 2                       |
| Quarles    | March 2026         | Yes                             | 1                          | 0            | 0                       |

Table . The four counties that adopted after July 2024

Osgood’s first project was filed in May 2024, before the rule, and its second on 26 July 2024.

Osgood and Edgerton are the clearest cases in the record. Neither bordered an adopter, so there was no neighbor to follow. “So there is nobody to copy from,” an Edgerton commissioner said. Both projects on file in Edgerton had been in Osgood before, and earlier in Newsome, Shelburne, Upchurch and Kimbrel. Whitlow is the exception. It received a re-sited project in February 2024 and did not adopt. It has never had more than one large project on file at a time.

##### 6.4 The affiliate’s part

SP-14 sections 4.3 and 4.4 direct what Table 5 shows: withdraw the unprotected project, move it along the same line, and file within 180 days. Fourteen of the 16 affiliate moves met that target. Nothing in sections 4.1 to 4.4 refers to how many projects the receiving county already has.

The affiliate’s share should not be overstated. Independent developers account for 28 of the 44 moves and follow no procedure of ours. A re-sited affiliate project was on file at 9 of the 40 hearings. First filings, not re-sited ones, set off most early moratoria.

#### 7. The evidence in Mr. Lane’s note

| **Item in the note**                                                                    | **What we found**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | **What it supports**                                |
|-----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| 1\. Geography: 29 of 39 bordered an earlier adopter                                     | Correct. Random order gives about 28, and 40 of 42 non-adopters also border an adopter.                                                                                                                                                                                                                                                                                                                                                                                                                      | Nothing either way                                  |
| 2\. Rate: 9.5 against 3.7                                                               | Correct. The difference disappears when projects on file are held constant.                                                                                                                                                                                                                                                                                                                                                                                                                                  | Project load                                        |
| 3\. Language: four ordinances share headings, two share wording, no common author known | State law requires four statements, and the headings match them. After Hollis lost in court in February 2020, the county attorneys’ association circulated a form. The two that match, Oxley and Newsome, **do have a common author**: the attorney of record for both is Pruitt & Salley, PLLC. They do not adjoin. Oxley’s text names Birchard, another county the firm serves. Blanton and Kershner also share a firm. Only Kershner’s ordinance cites other counties as a reason.                        | A shared legal form, used once the decision is made |
| 4\. Press: at least four newspapers independently                                       | Not independent. All four (22 October to 4 November 2024) report the Cooperative’s own review, and the trade group quoted in support was circulating our figures. The guest column of 2022 says its author had not studied the question. Local reporting on Barrow, Jarrell, Osgood and Edgerton points to projects.                                                                                                                                                                                         | Project load, where reporters looked for themselves |
| 5\. Interviews: four of five named another county                                       | Correct, but naming is not explaining. Newsome: without the filings, “Probably not.” Lanark: “If we had had one, I think we would have processed it.” Blanton: Creswick made the politics easier, but the second application was the reason. Only Kershner credits the neighbors. “Domino effect” was the interviewer’s phrase. “Didn’t want to be next” meant next “to have them land on us.” All five came from adopting counties, from a list supplied by Siting, so boards that declined were not heard. | Project load in three, contagion in one             |
| 6\. Residents: 50 percent against 43                                                    | We find 52 against 43. People were not assigned to hear, and those who had were likelier to live in a line county (72 percent against 39). The gap remains after adjusting for age, party, education and land, so it may reflect who pays attention. The experiment, a better test of cause, shows no effect.                                                                                                                                                                                                | Attention, not cause                                |
| Other explanations: party, scenery, filings                                             | We agree on party and scenery. We do not agree that filings are only the occasion (5.1).                                                                                                                                                                                                                                                                                                                                                                                                                     | Project load                                        |
| Results of the rule: every displaced project re-sited to a non-adjoining county         | Correct for the projects we can trace. Five affiliate projects have been displaced since July 2024. Three were re-sited, none to an adjoining county. Two (from Lanark and Edgerton) had no new filing by 30 June 2026. The note reports where projects went but not what followed: each receiving county adopted.                                                                                                                                                                                           | Displacement                                        |

Table . Each item, what we found, and what it supports

Interview codes: Newsome R-01, Blanton R-02, Lanark R-03, Redmond R-05, Kershner R-08. The Redmond organizer is the fifth from an adopting county. She named Clement only as the place one project had come from.

#### 8. Where the explanation does not hold, and how sure we are

- **Kershner is a case of contagion.** It adopted in 2021, 3 to 2, with no project on file, and its ordinance cites its neighbors. Its reason was that projects turned away elsewhere would come to it. That reasoning is sound as a description of displacement, though no large project was filed there before or since.

- **Penrose and Finley adopted for planning reasons**, one for a code rewrite and one for a comprehensive plan. Neither account covers them.

- **One project was enough for nine boards.** Two or more is a strong tendency, not a threshold that must be met.

- **Load predicts which boards act better than when.** Half acted within about seven months of first having two projects on file, but Oxley took more than two years. Quarles had two on file in 2022 and 2023, did nothing, and adopted in 2026 with one.

- **A modest neighbor effect is possible.** Our estimate is none, but the interval runs from half the rate to double. Blanton’s planning director said Creswick’s example made the politics easier. Example may help a board that already has projects. We cannot detect it.

- **The re-siting links are inferred.** If only the 17 documented links are counted, 13 boards rather than 18 had a re-sited project on file. Osgood and Edgerton are unaffected. We settled the matching rule after looking at the data. Across nine versions of it, 24 to 46 of the 70 displaced projects matched and at most 1 of the other 26. Siting can check the 16 affiliate links against its own files.

- **We cannot observe what would have happened otherwise.** Without the re-sited projects, other developers might have used the same capacity and led to the same votes. By 2026, 38 of 43 line counties had adopted, including most that never received one.

- **Small numbers and gaps.** Only four counties have adopted since the rule changed. Projects connecting to other utilities are not in the queue. The theory and its tests come from the same 40 adoptions, so the next few cases will be a fairer test than any here.

| **Finding**                                              | **Confidence**   | **Why**                                                                                                        |
|----------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------|
| Example from neighbors is not the main cause of adoption | High             | Four different tests agree: rates, boards that declined, residents, and cases with no adopting neighbor        |
| Large projects on file are the main cause                | High             | Holds across counties and within Lanark and Quarles, and matches the survey experiment and officials’ accounts |
| Displaced projects are filed again along the line        | High             | 44 of 70 against 0 of 26, and 17 documented                                                                    |
| Re-sited projects contributed to later moratoria         | Moderate         | 18 boards had one on file, but what would have been filed otherwise is unknown                                 |
| In Osgood and Edgerton they were the immediate cause     | Moderate to high | No other large project on file and no adopting neighbor, but only two cases                                    |

Table . Confidence in each finding

#### 9. What the findings mean for the premise of the procedure

Section 4.4 rests on two ideas: that a moratorium next door is the best available warning that a county is about to close, and that keeping projects out of adjoining counties therefore keeps them out of the path of the next one.

**On the first,** a neighbor’s moratorium is a weak warning. Table 9 compares it with what is on file in the county itself.

| **Situation in the county**                  | **County-months followed by a hearing within 12 months** | **Of 40 hearings, number preceded by it** |
|----------------------------------------------|----------------------------------------------------------|-------------------------------------------|
| A neighbor adopted in the previous 24 months | 11%                                                      | 23                                        |
| At least one large project on file           | 44%                                                      | 37                                        |
| Two or more large projects on file           | 74%                                                      | 27                                        |
| No large project on file                     | 3%                                                       | 3                                         |

Table . Possible warnings that a board will act

First column: county-months to July 2025, so that each has a full 12 months of follow-up.

**On the second,** the record since July 2024 runs against the idea. The affiliate’s displaced projects were kept out of adjoining counties, as intended. They went to three others, and each adopted. In two of those, our projects were the only large ones on file. The hold changes which county receives a displaced project. It does not change the effect of adding a project to that county’s load.

These findings do not show that the rule caused those moratoria, or that other counties on the line would have stayed open. The ranked lists were not in the record, so we cannot say where the projects would have gone without the rule. The findings show that the reason given for the rule, that risk lies next door, is not supported. The proposed extension to all new affiliate filings rests on the same reason.

Mr. Lane’s note is right that one moratorium makes others more likely, and that this was worth acting on. The evidence differs on the route: it runs along the transmission line, in the form of projects, some of them ours.
