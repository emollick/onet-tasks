# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MTP-2026-07\_Calculations.xlsx

[Open the file](output/MTP-2026-07_Calculations.xlsx) · Excel workbook, 257 KB

**Sheet: Summary**

| MTP-2026-07: how the numbers were reached |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Attachment 1 to the protocol. Every number in the protocol that is calculated comes from this file. |   |   |   |   |   |   |
| Attribute | 36-month worst case | Room to spec | Limit proposed | Orlando runs | Chance of passing | Where |
| Avobenzone | 92.9 | 2.9 | 2.5 | 5 | 0.8536 | Sheets 4 and 7 |
| Homosalate | 98 | 8 | 2 | 5 | 0.9991 | Sheets 4 and 7 |
| Octisalate | 97.4 | 7.4 | 2 | 5 | 0.996 | Sheets 4 and 7 |
| Octocrylene | 98.6 | 8.6 | 2 | 5 | 0.9999 | Sheets 4 and 7 |
| Benzophenone (ppm; limit in %) | 168 | 32 | 15 | 3 | 0.9158 | Sheets 4, 6 and 7. Room is 19% of the 36-month result |
| All five together |   |   |   |   | 0.7779 | Sheet 7 |
| Other figures | Value | Unit |   |   |   | What it decides |
| Avobenzone shift with nylon filter | -1.2021 | % label |   |   |   | PTFE filter in both laboratories |
| Avobenzone SD after 28 days at 5 °C | 3.9531 | % label |   |   |   | Tubes kept and shipped at 20-25 °C (SD there is 0.6) |
| Gradient early on HPLC-06 by | 0.7083 | min |   |   |   | 0.71 min hold added to the AM-114 gradient |
| SM3112 expected at test | 164.5 | ppm |   |   |   | Range extended from 120 to 250 ppm first |
| Top of extended range | 250 | ppm |   |   |   | Covers 120% of the 200 ppm limit |
| Instrument-days planned | 12 | days |   |   |   | Inside the 14 on the PO |
| Instrument-days in reserve | 2 | days |   |   |   | For invalid runs only |
| SM3112 tubes: used / spare / reserve | 6 / 1 / 1 | tubes |   |   |   | All 8 are committed |
| Finding your way around |   |   |   |   |   |   |
| Sheets 1 and 2 recalculate the validation results from the raw areas and split the variation into between-run and within-run. |   |   |   |   |   |   |
| Sheet 3 is the AM-114 control sample history. Sheets 4 to 6 use the stability file. Sheet 7 puts them together. |   |   |   |   |   |   |
| Sheets 8 to 11 are practical: gradient timing, calendar, tubes, standards. Sheet 12 is blank and waits for the transfer results. |   |   |   |   |   |   |
| Blue = typed in from the source file named at the top of the sheet. Black = formula. Green = result carried into the protocol. |   |   |   |   |   |   |

**Sheet: Inputs**

| Design inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed in. Black = calculated. Change a blue cell and everything downstream follows. |   |   |   |   |   |   |
| Design | AM-114 | AM-127 |   |   |   | Source / reason |
| Runs at Prairie Rim | 3 | 3 |   |   |   | Judith Abebe, 9 Oct: 3, 4 and 5 Nov, one run of each method per day |
| Runs at Orlando | 5 | 3 |   |   |   | AM-114: fewest runs that give 80% for avobenzone. AM-127: SOP minimum, and leaves a spare SM3112 tube |
| Lots in the decision average | 3 | 2 |   |   |   | AM-114: SM6071, SM6083, SM6094. AM-127: aged lots SM3112 and SM4055 |
| Preparations per lot per run | 3 | 3 |   |   |   | AM-127 section 6 uses three. 9 (AM-114) and 12 (AM-127, with 3 spikes) fit Judith's limits of 10 and 12 |
| Lots used for the power calculation | 3 | 1 |   |   |   | AM-127 is calculated on one lot only, which is the cautious side |
| Acceptance limit | Avobenzone | Homosalate | Octisalate | Octocrylene | Benzophenone | Source / reason |
| Limit (+/-) | 2.5 | 2 | 2 | 2 | 15 | Assay: % of label claim. Benzophenone: % of the Prairie Rim mean |
| Lower specification limit | 90 | 90 | 90 | 90 |   | PS-4471 Rev 05 |
| Upper specification limit | 110 | 110 | 110 | 110 | 200 | PS-4471 Rev 05 |
| Instrument budget | Value |   |   |   |   | Source / reason |
| Instrument-days covered by the PO | 14 |   |   |   |   | Jose Yang, 12 Oct |
| Assumptions made because the folder does not say |   |   |   |   |   |   |
| 1. The day-to-day variation found in the 2022 validation also describes each laboratory now. The LCS trend supports this for AM-114 (sheet 3: single-preparation SD 1.08 against 1.12 predicted). |   |   |   |   |   |   |
| 2. Both laboratories have the same between-run and within-run variation. |   |   |   |   |   |   |
| 3. Percentage precision for benzophenone is about the same from 95 to 165 ppm. |   |   |   |   |   |   |
| 4. Three preparations from one tube behave like the within-run preparations in the validation. The hold study supports this: tube to tube at 25 C was 0.61 for avobenzone, against 0.60 within run. |   |   |   |   |   |   |
| 5. "36-month result" means the mean of three runs reported in STB-4471. |   |   |   |   |   |   |

**Sheet: 1 AM-114 precision**

| AM-114: run-to-run and within-run variation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From VR-22-018\_Precision\_Raw\_Data.xlsx: lot SM2017, 6 runs x 6 preparations, PTFE filter. % label recalculated from areas by AM-114 section 11. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard data per run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Analyst | Instrument | Column | Avobenzone area | Avobenzone mg/mL | Avobenzone potency | Homosalate area | Homosalate mg/mL | Homosalate potency | Octisalate area | Octisalate mg/mL | Octisalate potency | Octocrylene area | Octocrylene mg/mL |
| 1 | 2022-04-05 | A. Owens | LC-11 | C114-03 | 1928848 | 0.03 | 0.998 | 1183957 | 0.1004 | 0.991 | 785753 | 0.0497 | 0.996 | 3060606 | 0.1002 |
| 2 | 2022-04-06 | J. Abebe | LC-11 | C114-03 | 1933161 | 0.03 | 0.998 | 1175676 | 0.0993 | 0.991 | 784597 | 0.0499 | 0.996 | 3057318 | 0.1004 |
| 3 | 2022-04-12 | A. Owens | LC-09 | C114-04 | 1896130 | 0.0298 | 0.998 | 1190044 | 0.1005 | 0.991 | 786401 | 0.0496 | 0.996 | 3083856 | 0.1006 |
| 4 | 2022-04-14 | J. Abebe | LC-09 | C114-04 | 1910308 | 0.0298 | 0.998 | 1192366 | 0.0999 | 0.991 | 794700 | 0.0503 | 0.996 | 3036506 | 0.0998 |
| 5 | 2022-04-20 | A. Owens | LC-11 | C114-04 | 1923629 | 0.0301 | 0.998 | 1174138 | 0.0993 | 0.991 | 794296 | 0.0502 | 0.996 | 3047966 | 0.0997 |
| 6 | 2022-04-21 | J. Abebe | LC-11 | C114-03 | 1921720 | 0.03 | 0.998 | 1187572 | 0.1 | 0.991 | 778809 | 0.0496 | 0.996 | 3044682 | 0.0998 |
| Label claim (mg/g) |   |   |   |   | 30 |   |   | 100 |   |   | 50 |   |   | 100 |   |
| Sample preparations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Analyst | Prep | Weight (g) | Avobenzone area | Homosalate area | Octisalate area | Octocrylene area | Avobenzone % label | Homosalate % label | Octisalate % label | Octocrylene % label |   |   |   |   |
| 1 | A. Owens | 1 | 0.96 | 1812472 | 1142297 | 744625 | 2968633 | 97.6209 | 100.005 | 97.8082 | 99.8725 |   |   |   |   |
| 1 | A. Owens | 2 | 0.9951 | 1887817 | 1171081 | 770930 | 3089618 | 98.0926 | 98.9088 | 97.6916 | 100.276 |   |   |   |   |
| 1 | A. Owens | 3 | 0.9639 | 1810998 | 1135498 | 750363 | 3005484 | 97.1469 | 99.0077 | 98.1632 | 100.703 |   |   |   |   |
| 1 | A. Owens | 4 | 1.0317 | 1974998 | 1210077 | 810917 | 3199653 | 98.982 | 98.5767 | 99.1133 | 100.164 |   |   |   |   |
| 1 | A. Owens | 5 | 1.0282 | 1956094 | 1217662 | 808631 | 3226916 | 98.3683 | 99.5323 | 99.1704 | 101.361 |   |   |   |   |
| 1 | A. Owens | 6 | 0.998 | 1881391 | 1181033 | 783800 | 3098778 | 97.4746 | 99.4595 | 99.0339 | 100.281 |   |   |   |   |
| 2 | J. Abebe | 1 | 0.982 | 1854122 | 1161564 | 770456 | 3008757 | 97.5391 | 98.9973 | 99.3387 | 99.3479 |   |   |   |   |
| 2 | J. Abebe | 2 | 1.0323 | 1951425 | 1223381 | 808351 | 3167889 | 97.6558 | 99.1853 | 99.1462 | 99.5055 |   |   |   |   |
| 2 | J. Abebe | 3 | 1.0254 | 1943672 | 1211996 | 800124 | 3121140 | 97.9223 | 98.9235 | 98.7975 | 98.6968 |   |   |   |   |
| 2 | J. Abebe | 4 | 1.0367 | 1957414 | 1217969 | 812667 | 3193878 | 97.5397 | 98.3274 | 99.2525 | 99.8961 |   |   |   |   |
| 2 | J. Abebe | 5 | 1.0095 | 1929552 | 1189154 | 793008 | 3100444 | 98.742 | 98.5878 | 99.4611 | 99.5866 |   |   |   |   |
| 2 | J. Abebe | 6 | 0.9571 | 1806712 | 1137346 | 749567 | 2945998 | 97.5177 | 99.455 | 99.1597 | 99.8064 |   |   |   |   |
| 3 | A. Owens | 1 | 0.9927 | 1878629 | 1185060 | 789772 | 3079145 | 99.0416 | 99.8679 | 99.896 | 99.8696 |   |   |   |   |
| 3 | A. Owens | 2 | 0.9637 | 1828354 | 1146853 | 768519 | 2962364 | 99.2917 | 99.5565 | 100.133 | 98.9732 |   |   |   |   |
| 3 | A. Owens | 3 | 1.0381 | 1955177 | 1242915 | 826540 | 3182913 | 98.5692 | 100.163 | 99.9744 | 98.7203 |   |   |   |   |
| 3 | A. Owens | 4 | 0.976 | 1845079 | 1157493 | 776382 | 3016111 | 98.9372 | 99.2139 | 99.8826 | 99.499 |   |   |   |   |
| 3 | A. Owens | 5 | 0.9554 | 1813684 | 1141234 | 754576 | 2959503 | 99.3507 | 99.9294 | 99.1704 | 99.7366 |   |   |   |   |
| 3 | A. Owens | 6 | 1.0188 | 1934057 | 1200175 | 812453 | 3152429 | 99.3516 | 98.5506 | 100.132 | 99.6271 |   |   |   |   |
| 4 | J. Abebe | 1 | 0.9851 | 1841580 | 1188770 | 764213 | 3053881 | 96.981 | 100.215 | 97.8889 | 100.615 |   |   |   |   |
| 4 | J. Abebe | 2 | 1.0124 | 1918846 | 1208872 | 790635 | 3134037 | 98.3251 | 99.1619 | 98.5424 | 100.472 |   |   |   |   |
| 4 | J. Abebe | 3 | 0.9785 | 1852691 | 1178928 | 766953 | 3027283 | 98.2242 | 100.056 | 98.9025 | 100.412 |   |   |   |   |
| 4 | J. Abebe | 4 | 0.987 | 1869862 | 1181864 | 768545 | 3061227 | 98.2808 | 99.4413 | 98.2543 | 100.663 |   |   |   |   |
| 4 | J. Abebe | 5 | 1.0078 | 1912693 | 1201599 | 786006 | 3107791 | 98.4572 | 99.0152 | 98.4126 | 100.085 |   |   |   |   |
| 4 | J. Abebe | 6 | 0.9972 | 1885004 | 1186715 | 781844 | 3075341 | 98.0633 | 98.8281 | 98.9321 | 100.093 |   |   |   |   |
| 5 | A. Owens | 1 | 1.0039 | 1921729 | 1196789 | 782275 | 3122166 | 99.7776 | 99.9654 | 98.0047 | 100.388 |   |   |   |   |
| 5 | A. Owens | 2 | 0.9816 | 1846383 | 1169201 | 776496 | 3024015 | 98.0434 | 99.8796 | 99.4907 | 99.4408 |   |   |   |   |
| 5 | A. Owens | 3 | 0.9564 | 1825397 | 1134005 | 752629 | 2953283 | 99.483 | 99.4255 | 98.9736 | 99.6737 |   |   |   |   |
| 5 | A. Owens | 4 | 0.9722 | 1850420 | 1146843 | 762807 | 3006501 | 99.2078 | 98.917 | 98.6818 | 99.8207 |   |   |   |   |
| 5 | A. Owens | 5 | 1.0125 | 1926634 | 1195948 | 805800 | 3142120 | 99.1826 | 99.0466 | 100.094 | 100.171 |   |   |   |   |
| 5 | A. Owens | 6 | 0.969 | 1815826 | 1148857 | 765484 | 2990390 | 97.6746 | 99.4179 | 99.3551 | 99.6137 |   |   |   |   |
| 6 | J. Abebe | 1 | 1.0136 | 1979653 | 1214071 | 794216 | 3148205 | 101.26 | 99.9919 | 99.486 | 100.536 |   |   |   |   |
| 6 | J. Abebe | 2 | 1.0201 | 1964210 | 1232585 | 799287 | 3167334 | 99.83 | 100.87 | 99.4833 | 100.502 |   |   |   |   |
| 6 | J. Abebe | 3 | 0.9976 | 1921154 | 1206092 | 787022 | 3071808 | 99.8439 | 100.928 | 100.166 | 99.6692 |   |   |   |   |
| 6 | J. Abebe | 4 | 1.0153 | 1961846 | 1221953 | 793157 | 3129647 | 100.181 | 100.473 | 99.187 | 99.7756 |   |   |   |   |
| 6 | J. Abebe | 5 | 0.9878 | 1908091 | 1180146 | 774059 | 3020196 | 100.149 | 99.7365 | 99.4936 | 98.9668 |   |   |   |   |
| 6 | J. Abebe | 6 | 0.989 | 1928389 | 1189251 | 770579 | 3042645 | 101.091 | 100.384 | 98.9261 | 99.5814 |   |   |   |   |
| Run means and analysis of variance (I to L above) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Run 6 | Grand mean | MS between | MS within | F | p | SD within run | SD between runs | RSD all 36 (%) | Report says |
| Avobenzone | 97.9475 | 97.8194 | 99.0903 | 98.0553 | 98.8948 | 100.393 | 98.7 | 5.775 | 0.36 | 16.0416 | 0 | 0.6 | 0.95 | 1.0787 | 1.1 |
| Homosalate | 99.2484 | 98.9127 | 99.5468 | 99.453 | 99.442 | 100.397 | 99.5 | 1.465 | 0.25 | 5.8601 | 0.0007 | 0.5 | 0.45 | 0.6541 | 0.7 |
| Octisalate | 98.4968 | 99.1926 | 99.8647 | 98.4888 | 99.1001 | 99.457 | 99.1 | 1.75 | 0.25 | 6.9999 | 0.0002 | 0.5 | 0.5 | 0.6876 | 0.7 |
| Octocrylene | 100.443 | 99.4732 | 99.4043 | 100.39 | 99.8513 | 99.8384 | 99.9 | 1.1625 | 0.2025 | 5.7407 | 0.0008 | 0.45 | 0.4 | 0.5834 | 0.6 |
| Reading it: the reported 1.1% for avobenzone is right, but it is one figure for all 36 results. Most of it is run-to-run (0.95), not preparation-to-preparation (0.60). More preparations in the same run do not average that out. More runs do. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2 AM-127 precision**

| AM-127: run-to-run and within-run variation |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From VR-22-018\_Precision\_Raw\_Data.xlsx: aged lot SM1032, 6 runs x 3 preparations. |   |   |   |   |   |   |   |   |   |
| Run | Date | Analyst | Instrument | Prep | Weight (g) | Solution (µg/mL) | ppm |   |   |
| 1 | 2022-04-26 | A. Owens | LC-14 | 1 | 0.9756 | 3.8836 | 99.5182 |   |   |
| 1 | 2022-04-26 | A. Owens | LC-14 | 2 | 0.9993 | 4.0162 | 100.475 |   |   |
| 1 | 2022-04-26 | A. Owens | LC-14 | 3 | 0.9708 | 3.9791 | 102.47 |   |   |
| 2 | 2022-04-27 | J. Abebe | LC-14 | 1 | 1.0097 | 3.6684 | 90.829 |   |   |
| 2 | 2022-04-27 | J. Abebe | LC-14 | 2 | 1.0429 | 3.7498 | 89.8888 |   |   |
| 2 | 2022-04-27 | J. Abebe | LC-14 | 3 | 1.0332 | 3.8239 | 92.5256 |   |   |
| 3 | 2022-05-03 | A. Owens | LC-14 | 1 | 0.9941 | 3.9848 | 100.211 |   |   |
| 3 | 2022-05-03 | A. Owens | LC-14 | 2 | 0.9656 | 3.8482 | 99.6324 |   |   |
| 3 | 2022-05-03 | A. Owens | LC-14 | 3 | 0.9787 | 3.9663 | 101.316 |   |   |
| 4 | 2022-05-05 | J. Abebe | LC-10 | 1 | 1.0439 | 3.8867 | 93.0812 |   |   |
| 4 | 2022-05-05 | J. Abebe | LC-10 | 2 | 0.9847 | 4.0318 | 102.361 |   |   |
| 4 | 2022-05-05 | J. Abebe | LC-10 | 3 | 0.9899 | 4.1764 | 105.475 |   |   |
| 5 | 2022-05-10 | A. Owens | LC-10 | 1 | 0.9937 | 3.7058 | 93.2324 |   |   |
| 5 | 2022-05-10 | A. Owens | LC-10 | 2 | 0.9873 | 3.6675 | 92.8669 |   |   |
| 5 | 2022-05-10 | A. Owens | LC-10 | 3 | 1.0449 | 4.0362 | 96.569 |   |   |
| 6 | 2022-05-11 | J. Abebe | LC-10 | 1 | 1.0245 | 4.1082 | 100.249 |   |   |
| 6 | 2022-05-11 | J. Abebe | LC-10 | 2 | 0.9833 | 3.9654 | 100.819 |   |   |
| 6 | 2022-05-11 | J. Abebe | LC-10 | 3 | 1.0013 | 4.1045 | 102.479 |   |   |
|   | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Run 6 | Grand mean | MS between | MS within |
| Benzophenone (ppm) | 100.821 | 91.0811 | 100.386 | 100.306 | 94.2228 | 101.182 | 97.9999 | 54.7413 | 8.6435 |
|   | Value | Comment |   |   |   |   |   |   |   |
| SD within run (ppm) | 2.94 |   |   |   |   |   |   |   |   |
| SD between runs (ppm) | 3.9199 |   |   |   |   |   |   |   |   |
| SD within run (% of mean) | 3 | used for power |   |   |   |   |   |   |   |
| SD between runs (% of mean) | 3.9999 | used for power |   |   |   |   |   |   |   |
| RSD all 18 (%) | 4.808 | report says 4.8 |   |   |   |   |   |   |   |

**Sheet: 3 Filter shift**

| AM-114 control sample (LCS) before and after the nylon filter |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From LCS\_Trend\_AM-114\_Sep2025-Sep2026.csv: 53 runs on LC-11. NY4525 replaced PT4525 on 22 Jun 2026 (AM-114 Rev 04). |   |   |   |   |   |   |   |   |   |
| LCS recovery, % | PTFE mean | PTFE SD | Nylon mean | Nylon SD | Shift | p (t test) |   |   |   |
| Avobenzone | 99.9421 | 1.0832 | 98.74 | 1.0729 | -1.2021 | 0.0006 |   |   |   |
| Homosalate | 100.053 | 0.6484 | 100.02 | 0.6383 | -0.0326 | 0.869 |   |   |   |
| Octisalate | 99.8368 | 0.6922 | 99.8267 | 0.6745 | -0.0102 | 0.9615 |   |   |   |
| Octocrylene | 100.158 | 0.6025 | 100.18 | 0.5809 | 0.0221 | 0.9038 |   |   |   |
| Number of runs | 38 |   | 15 |   |   |   |   |   |   |
| Nylon, old standard WS-25-03 |   |   | 98.8 |   |   | 5 runs |   |   |   |
| Nylon, new standard WS-26-02 |   |   | 98.71 |   |   | 10 runs |   |   |   |
| Predicted single-prep SD, avobenzone | 1.1236 |   |   |   |   | validation |   |   |   |
| Avobenzone LCS alert range (PTFE mean +/- 2 SD) | 97.7757 | 102.109 |   |   |   |   |   |   |   |
| Reading it: avobenzone dropped by 1.2 points when nylon came in, and only avobenzone. The drop was there for five runs before the standard lot changed, so the standard is not the cause. Every run still passed because the LCS limits (96.5-103.5%) are wide enough to hide it. The timing points to the … |   |   |   |   |   |   |   |   |   |
| Run | Date | Analyst | Standard lot | Filter lot | Avobenzone | Homosalate | Octisalate | Octocrylene | Rs |
| LC11-250908 | 2025-09-08 | JA | WS-25-03 | PT4525-2107 | 100.9 | 99.4 | 100.1 | 99.5 | 1.86 |
| LC11-250915 | 2025-09-15 | AO | WS-25-03 | PT4525-2107 | 100.8 | 100 | 99.4 | 99.9 | 1.9 |
| LC11-250922 | 2025-09-22 | AO | WS-25-03 | PT4525-2107 | 101.5 | 100.2 | 100.7 | 100.1 | 1.87 |
| LC11-250929 | 2025-09-29 | AO | WS-25-03 | PT4525-2107 | 99.1 | 99.2 | 100.3 | 100.3 | 1.92 |
| LC11-251006 | 2025-10-06 | AO | WS-25-03 | PT4525-2107 | 99.7 | 100.6 | 100.1 | 100.9 | 1.8 |
| LC11-251013 | 2025-10-13 | AO | WS-25-03 | PT4525-2107 | 99 | 99.5 | 98.8 | 100.2 | 1.85 |
| LC11-251020 | 2025-10-20 | JA | WS-25-03 | PT4525-2107 | 100.3 | 100.9 | 99.7 | 100.2 | 1.8 |
| LC11-251027 | 2025-10-27 | JA | WS-25-03 | PT4525-2107 | 98.9 | 100.7 | 99.6 | 99.9 | 1.87 |
| LC11-251103 | 2025-11-03 | AO | WS-25-03 | PT4525-2107 | 102.3 | 100.6 | 99.5 | 100.9 | 1.87 |
| LC11-251110 | 2025-11-10 | AO | WS-25-03 | PT4525-2107 | 98.3 | 98.8 | 99.5 | 101.1 | 1.86 |
| LC11-251117 | 2025-11-17 | AO | WS-25-03 | PT4525-2107 | 99.5 | 100 | 99.9 | 99.8 | 1.86 |
| LC11-251124 | 2025-11-24 | AO | WS-25-03 | PT4525-2107 | 100.4 | 100.2 | 99.6 | 100.1 | 1.86 |
| LC11-251201 | 2025-12-01 | AO | WS-25-03 | PT4525-2107 | 99.6 | 99.3 | 101.1 | 100.5 | 1.91 |
| LC11-251208 | 2025-12-08 | AO | WS-25-03 | PT4525-2319 | 99 | 101.6 | 99 | 99.5 | 1.77 |
| LC11-251215 | 2025-12-15 | JA | WS-25-03 | PT4525-2319 | 101.1 | 99.6 | 99.8 | 99 | 1.8 |
| LC11-260105 | 2026-01-05 | AO | WS-25-03 | PT4525-2319 | 99.5 | 100 | 98.5 | 101.2 | 1.83 |
| LC11-260112 | 2026-01-12 | AO | WS-25-03 | PT4525-2319 | 99.1 | 100.3 | 99.8 | 99.4 | 1.8 |
| LC11-260120 | 2026-01-20 | JA | WS-25-03 | PT4525-2319 | 99.7 | 100.6 | 101.3 | 100.6 | 1.84 |
| LC11-260126 | 2026-01-26 | JA | WS-25-03 | PT4525-2319 | 97.9 | 100.4 | 98.9 | 99.7 | 1.84 |
| LC11-260202 | 2026-02-02 | AO | WS-25-03 | PT4525-2319 | 100.4 | 100 | 100 | 100.7 | 1.83 |
| LC11-260209 | 2026-02-09 | JA | WS-25-03 | PT4525-2319 | 100.8 | 100 | 100 | 100.7 | 1.86 |
| LC11-260216 | 2026-02-16 | AO | WS-25-03 | PT4525-2319 | 101.4 | 101 | 100.5 | 100 | 1.9 |
| LC11-260223 | 2026-02-23 | AO | WS-25-03 | PT4525-2319 | 99.6 | 99.1 | 98.7 | 100.3 | 1.87 |
| LC11-260302 | 2026-03-02 | AO | WS-25-03 | PT4525-2319 | 100.4 | 101.1 | 99.8 | 99.6 | 1.89 |
| LC11-260309 | 2026-03-09 | JA | WS-25-03 | PT4525-2319 | 100.2 | 100 | 100.5 | 100.3 | 1.9 |
| LC11-260316 | 2026-03-16 | JA | WS-25-03 | PT4525-2319 | 99.1 | 100.9 | 101 | 101.2 | 1.85 |
| LC11-260323 | 2026-03-23 | JA | WS-25-03 | PT4525-2319 | 98.3 | 99.6 | 99.9 | 100.6 | 1.85 |
| LC11-260330 | 2026-03-30 | JA | WS-25-03 | PT4525-2319 | 100.5 | 100.5 | 99.9 | 99.8 | 1.88 |
| LC11-260413 | 2026-04-13 | AO | WS-25-03 | PT4525-2319 | 99.1 | 99.9 | 100.4 | 99.6 | 1.84 |
| LC11-260420 | 2026-04-20 | JA | WS-25-03 | PT4525-2319 | 98.5 | 100 | 98.5 | 100.8 | 1.86 |
| LC11-260427 | 2026-04-27 | AO | WS-25-03 | PT4525-2319 | 100.4 | 100.2 | 100 | 100.6 | 1.91 |
| LC11-260504 | 2026-05-04 | AO | WS-25-03 | PT4525-2319 | 99.8 | 98.8 | 100.8 | 99.5 | 1.92 |
| LC11-260511 | 2026-05-11 | AO | WS-25-03 | PT4525-2319 | 100 | 100.1 | 99.2 | 99.7 | 1.91 |
| LC11-260518 | 2026-05-18 | JA | WS-25-03 | PT4525-2319 | 98.1 | 99.9 | 100.5 | 100.1 | 1.99 |
| LC11-260526 | 2026-05-26 | JA | WS-25-03 | PT4525-2319 | 100.9 | 99.3 | 99.9 | 100.5 | 1.89 |
| LC11-260601 | 2026-06-01 | JA | WS-25-03 | PT4525-2319 | 101.6 | 99.4 | 99.3 | 98.9 | 1.84 |
| LC11-260608 | 2026-06-08 | AO | WS-25-03 | PT4525-2319 | 101.6 | 100.6 | 99.8 | 100.9 | 1.93 |
| LC11-260615 | 2026-06-15 | JA | WS-25-03 | PT4525-2319 | 100.5 | 99.7 | 99.5 | 99.4 | 1.84 |
| LC11-260622 | 2026-06-22 | AO | WS-25-03 | NY4525-0884 | 98.7 | 99.5 | 99.5 | 99.3 | 1.88 |
| LC11-260629 | 2026-06-29 | AO | WS-25-03 | NY4525-0884 | 99.2 | 99.9 | 99.3 | 99.9 | 1.83 |
| LC11-260706 | 2026-07-06 | AO | WS-25-03 | NY4525-0884 | 98.5 | 99.8 | 99.8 | 100 | 1.84 |
| LC11-260713 | 2026-07-13 | AO | WS-25-03 | NY4525-0884 | 97.3 | 100 | 99.8 | 100.6 | 1.91 |
| LC11-260720 | 2026-07-20 | AO | WS-25-03 | NY4525-0884 | 100.3 | 101.2 | 101.1 | 100.8 | 1.91 |
| LC11-260727 | 2026-07-27 | AO | WS-26-02 | NY4525-0884 | 100.2 | 99.1 | 100.8 | 100 | 1.97 |
| LC11-260803 | 2026-08-03 | JA | WS-26-02 | NY4525-0884 | 97.4 | 99.5 | 99.2 | 99.5 | 1.88 |
| LC11-260810 | 2026-08-10 | AO | WS-26-02 | NY4525-0884 | 98.1 | 99.4 | 99.9 | 100.2 | 1.85 |

… (7 more rows in the original file)

(1 chart on this sheet)

**Sheet: 4 Room to spec**

| Room between end of shelf life and the specification |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From STB-4471\_Stability\_Summary.xlsx (36-month lots), with the lots in hand projected forward. SOP 5.4.3: a limit must be smaller than this room. |   |   |   |   |   |   |   |   |
| 36-month result | Avobenzone | Homosalate | Octisalate | Octocrylene | Benzophenone (ppm) |   |   |   |
| SM3021 | 94 | 98 | 97.4 | 98.6 | 149 |   |   |   |
| SM3022 | 92.9 | 98.8 | 98.1 | 98.7 | 168 |   |   |   |
| SM3023 | 93.6 | 98 | 97.5 | 99.1 | 155 |   |   |   |
| Least favorable | 92.9 | 98 | 97.4 | 98.6 | 168 |   |   |   |
| Trend line at 36 months, SM3022 | 92.8906 | 98.7086 | 97.9781 | 98.7106 |   |   |   |   |
| Nearer specification limit | 90 | 90 | 90 | 90 | 200 |   |   |   |
| Room (% label, or ppm) | 2.9 | 8 | 7.4 | 8.6 | 32 |   |   |   |
| Room as % of the 36-month result |   |   |   |   | 19.0476 |   |   |   |
| Limit proposed | 2.5 | 2 | 2 | 2 | 15 |   |   |   |
| Limit smaller than room? | Yes | Yes | Yes | Yes | Yes |   |   |   |
| 36-month result if Orlando reads at the limit | 90.4 | 96 | 95.4 | 96.6 | 193.2 |   |   |   |
| Avobenzone: lots in hand, projected to 36 months at the steepest slope seen |   |   |   |   |   |   |   |   |
| Lot | Last result (% label) | Age when tested (months) | Filter then in use | Filter correction | Corrected result | Projected at 36 months | Room to 90.0 | Comment |
| Steepest slope (% per month) | -0.1634 |   |   |   |   |   |   |   |
| SM6071 | 98.5 | 0.4928 | PTFE | 0 | 98.5 | 92.6995 | 2.6995 |   |
| SM6083 | 97.4 | 0.4928 | Nylon | 1.2021 | 98.6021 | 92.8017 | 2.8017 |   |
| SM6094 | 97.2 | 0.4928 | Nylon | 1.2021 | 98.4021 | 92.6017 | 2.6017 |   |
| SM4055 | 95.2 | 23.2608 | Nylon | 1.2021 | 96.4021 | 94.321 | 4.321 |   |
| SM3112 | 93 | 33.8398 | Nylon | 1.2021 | 94.2021 | 93.8492 | 3.8492 |   |
| Smallest room, lots in hand |   |   |   |   |   |   | 2.6017 | Still above the 2.5 limit |
| Same, with no filter correction |   |   |   |   |   |   | 1.3995 | Below 2.5: the limit depends on the filter being put right |
| The projection uses a single release result per lot and the worst slope, so it is a deliberately harsh check. The governing value is the real 36-month result (92.9, lot SM3022). |   |   |   |   |   |   |   |   |
| Stability data, 25 °C / 60% RH (each value the mean of three runs) |   |   |   |   |   |   |   |   |
| Lot | Month | Avobenzone | Homosalate | Octisalate | Octocrylene | Benzophenone (ppm) |   |   |
| SM3021 | 0 | 98.9 | 99.6 | 99.2 | 99.9 | 22 |   |   |
| SM3021 | 3 | 98.6 | 100.1 | 98.5 | 100.1 | 26 |   |   |
| SM3021 | 6 | 98 | 99.3 | 98.6 | 99.9 | 32 |   |   |
| SM3021 | 9 | 97.6 | 99.3 | 98.4 | 99.7 | 38 |   |   |
| SM3021 | 12 | 97.3 | 99.4 | 98.4 | 99.6 | 46 |   |   |
| SM3021 | 18 | 96 | 99 | 98.3 | 99.2 | 62 |   |   |
| SM3021 | 24 | 95.6 | 99 | 97.6 | 99.1 | 86 |   |   |
| SM3021 | 30 | 94.6 | 98.4 | 98 | 99.1 | 116 |   |   |
| SM3021 | 36 | 94 | 98 | 97.4 | 98.6 | 149 |   |   |
| SM3022 | 0 | 98.8 | 99.6 | 99.7 | 99.9 | 24 |   |   |
| SM3022 | 3 | 98.1 | 99.9 | 99.9 | 99.7 | 29 |   |   |
| SM3022 | 6 | 98 | 99.7 | 99.3 | 99.8 | 35 |   |   |
| SM3022 | 9 | 97.1 | 99.7 | 98.8 | 99.4 | 43 |   |   |
| SM3022 | 12 | 97 | 99.5 | 98.8 | 99.6 | 51 |   |   |
| SM3022 | 18 | 95.7 | 99.2 | 98.8 | 99.7 | 70 |   |   |
| SM3022 | 24 | 95.1 | 99.3 | 98.5 | 99 | 98 |   |   |
| SM3022 | 30 | 93.7 | 98.6 | 98.3 | 98.8 | 131 |   |   |
| SM3022 | 36 | 92.9 | 98.8 | 98.1 | 98.7 | 168 |   |   |
| SM3023 | 0 | 98.5 | 99.6 | 99.2 | 100.1 | 24 |   |   |
| SM3023 | 3 | 98.4 | 99.3 | 98.9 | 99.8 | 28 |   |   |
| SM3023 | 6 | 97.6 | 99.2 | 99.1 | 100.1 | 34 |   |   |
| SM3023 | 9 | 97.4 | 99 | 98.7 | 99.5 | 41 |   |   |
| SM3023 | 12 | 96.7 | 99.3 | 99.1 | 99.7 | 49 |   |   |
| SM3023 | 18 | 96 | 98.4 | 98.8 | 99.2 | 66 |   |   |
| SM3023 | 24 | 94.9 | 98.7 | 98.5 | 99.4 | 91 |   |   |
| SM3023 | 30 | 94.4 | 98.1 | 98.1 | 98.9 | 122 |   |   |
| SM3023 | 36 | 93.6 | 98 | 97.5 | 99.1 | 155 |   |   |

**Sheet: 5 Sample handling**

| Why the tubes are not chilled |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hold study, lot SM3112, 28 days, six tubes per condition, one preparation per tube, all in one run per method. |   |   |   |   |   |   |   |
| Condition | Tube | Avobenzone | Homosalate | Octisalate | Octocrylene | Benzophenone (ppm) |   |
| Day 0 | 1 | 93.4 | 99.4 | 98.3 | 99 | 141 |   |
| Day 0 | 2 | 92.5 | 98.8 | 97.6 | 98.6 | 140 |   |
| Day 0 | 3 | 92.4 | 98.6 | 99 | 98.1 | 148 |   |
| Day 0 | 4 | 93.5 | 98.9 | 97.7 | 99.3 | 143 |   |
| Day 0 | 5 | 93.5 | 99.3 | 98.1 | 98.3 | 144 |   |
| Day 0 | 6 | 93.9 | 98.6 | 98 | 98.7 | 148 |   |
| 28 d at 5 °C | 1 | 89.4 | 98.6 | 97.1 | 98.3 | 146 |   |
| 28 d at 5 °C | 2 | 95.9 | 98.6 | 97.9 | 98.7 | 147 |   |
| 28 d at 5 °C | 3 | 92.1 | 98.7 | 98.5 | 99.4 | 146 |   |
| 28 d at 5 °C | 4 | 97.2 | 98.5 | 97.8 | 98 | 142 |   |
| 28 d at 5 °C | 5 | 86.8 | 98.8 | 97.4 | 98.9 | 138 |   |
| 28 d at 5 °C | 6 | 94 | 98.8 | 97.9 | 98.5 | 147 |   |
| 28 d at 25 °C / 60% RH | 1 | 93.7 | 98.7 | 98.1 | 98.6 | 150 |   |
| 28 d at 25 °C / 60% RH | 2 | 92.7 | 98.4 | 97.6 | 98.5 | 151 |   |
| 28 d at 25 °C / 60% RH | 3 | 92.8 | 98.8 | 98.7 | 98.9 | 156 |   |
| 28 d at 25 °C / 60% RH | 4 | 92.7 | 98.6 | 98.3 | 98.9 | 150 |   |
| 28 d at 25 °C / 60% RH | 5 | 93.7 | 98.5 | 97.2 | 98.2 | 153 |   |
| 28 d at 25 °C / 60% RH | 6 | 92.2 | 98.3 | 98.2 | 99.1 | 145 |   |
| 28 d at 40 °C / 75% RH | 1 | 91.4 | 98.6 | 97 | 98.3 | 180 |   |
| 28 d at 40 °C / 75% RH | 2 | 92 | 99.3 | 98.4 | 99.3 | 180 |   |
| 28 d at 40 °C / 75% RH | 3 | 93.4 | 98.2 | 98.5 | 99 | 180 |   |
| 28 d at 40 °C / 75% RH | 4 | 92.6 | 98.8 | 98.3 | 99.5 | 175 |   |
| 28 d at 40 °C / 75% RH | 5 | 92.5 | 98.7 | 97.8 | 99.3 | 184 |   |
| 28 d at 40 °C / 75% RH | 6 | 91.9 | 98.6 | 97.7 | 98.3 | 173 |   |
| Condition | Avobenzone mean | Avobenzone SD | Avobenzone low | Avobenzone high | Benzophenone mean | Gain from day 0 | What we do |
| Day 0 | 93.2 | 0.6066 | 92.4 | 93.9 | 144 | 0 |   |
| 28 d at 5 °C | 92.5667 | 3.9531 | 86.8 | 97.2 | 144.333 | 0.3333 | Do not chill. Tubes become uneven: avobenzone 86.8 to 97.2. No gel packs, no 5 °C walk-in, no QC-R2 |
| 28 d at 25 °C / 60% RH | 92.9667 | 0.6055 | 92.2 | 93.7 | 150.833 | 6.8333 | Keep and ship at 20-25 °C |
| 28 d at 40 °C / 75% RH | 92.3 | 0.6928 | 91.4 | 93.4 | 178.667 | 34.6667 | Do not let tubes get hot: benzophenone rises |
| Variance ratio, 5 °C to 25 °C | 42.6182 |   |   |   |   |   |   |
| p (F test) | 0.0004 |   |   |   |   |   | The average hardly moves (92.6 against 93.0), so a check of the mean alone would miss it |

**Sheet: 6 Benzophenone range**

| Benzophenone: working range and drift between the two test weeks |   |   |   |
|---|---|---|---|
| AM-127 is validated from 5 to 120 ppm. The specification went to 200 ppm on 23 Mar 2026. |   |   |   |
| Level | ppm | µg/mL | Status |
| Lowest standard | 5 | 0.2 | Validated 2022 |
|   | 25 | 1 | Validated 2022 |
|   | 50 | 2 | Validated 2022 |
|   | 100 | 4 | Validated 2022 |
| Top of validated range | 120 | 4.8 | Validated 2022 |
| New: at the specification limit | 200 | 8 | Added by this protocol |
| New: 125% of the specification limit | 250 | 10 | Added by this protocol |
| Needed: 120% of the specification limit | 240 | 9.6 | ICH Q2 for impurities |
| Results already reported above 120 ppm (outside the validated range) |   |   |   |
| Lot | 30 months | 36 months |   |
| SM3021 | 116 | 149 |   |
| SM3022 | 131 | 168 |   |
| SM3023 | 122 | 155 |   |
| Drift of aged lot SM3112 between the two laboratories' test dates |   |   |   |
| Item | Value |   | Source |
| Gain in 28 days at 25 °C (ppm) | 6.8333 |   | Hold study |
| Gain per day (ppm) | 0.244 |   |   |
| Last result, 9 Sep 2026 (ppm) | 150.833 |   | Hold study, 25 °C |
| Mean Prairie Rim test date | 2026-11-04 |   | 3, 4, 5 Nov |
| Mean Orlando test date | 2026-11-10 08:00 |   | 9, 10, 12 Nov |
| Expected at Prairie Rim (ppm) | 164.5 |   | Above 120: cannot be read on the current curve |
| Expected at Orlando (ppm) | 166.046 |   |   |
| Built-in difference (% of Prairie Rim) | 0.9396 |   | Carried into the power calculation; results are not corrected for it |

**Sheet: 7 Power**

| Chance of passing when the laboratories truly agree |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two one-sided tests at 5% on run means, pooled variance. SOP 5.4.5 asks for at least 80% for each attribute. |   |   |   |   |   |   |   |   |   |   |   |   |
| The design in the protocol |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Limit +/- | Runs, Prairie Rim | Runs, Orlando | Preps per run | SD between runs | SD within run | True difference | df | t (95%) | SE of difference | Chance of passing | Comment |
| Avobenzone | 2.5 | 3 | 5 | 9 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.709 | 0.8536 |   |
| Homosalate | 2 | 3 | 5 | 9 | 0.45 | 0.5 | 0 | 6 | 1.9432 | 0.3505 | 0.9991 |   |
| Octisalate | 2 | 3 | 5 | 9 | 0.5 | 0.5 | 0 | 6 | 1.9432 | 0.3849 | 0.996 |   |
| Octocrylene | 2 | 3 | 5 | 9 | 0.4 | 0.45 | 0 | 6 | 1.9432 | 0.312 | 0.9999 |   |
| Benzophenone | 15 | 3 | 3 | 3 | 3.9999 | 3 | 0.9396 | 4 | 2.1318 | 3.559 | 0.9158 | Includes the built-in drift |
| All five together, if independent |   |   |   |   |   |   |   |   |   |   | 0.7779 | About 1 chance in 5 that something misses by luck alone |
| Avobenzone: how the limit and the number of runs were chosen |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Limit +/- | Runs, Prairie Rim | Runs, Orlando | Preps per run | SD between runs | SD within run | True difference | df | t (95%) | SE of difference | Chance of passing | Comment |
| ±2.0%, 3 Orlando runs | 2 | 3 | 3 | 9 | 0.95 | 0.6 | 0 | 4 | 2.1318 | 0.7927 | 0.4126 |   |
| ±2.0%, 4 Orlando runs | 2 | 3 | 4 | 9 | 0.95 | 0.6 | 0 | 5 | 2.015 | 0.7415 | 0.5242 |   |
| ±2.0%, 5 Orlando runs | 2 | 3 | 5 | 9 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.709 | 0.6094 |   |
| ±2.0%, 6 Orlando runs | 2 | 3 | 6 | 9 | 0.95 | 0.6 | 0 | 7 | 1.8946 | 0.6865 | 0.6724 |   |
| ±2.0%, 7 Orlando runs | 2 | 3 | 7 | 9 | 0.95 | 0.6 | 0 | 8 | 1.8595 | 0.6699 | 0.7189 | All seven open days from 9 Nov, and AM-127 needs three of those analyst-days |
| ±2.5%, 3 Orlando runs | 2.5 | 3 | 3 | 9 | 0.95 | 0.6 | 0 | 4 | 2.1318 | 0.7927 | 0.6674 |   |
| ±2.5%, 4 Orlando runs | 2.5 | 3 | 4 | 9 | 0.95 | 0.6 | 0 | 5 | 2.015 | 0.7415 | 0.7851 | Just short |
| ±2.5%, 5 Orlando runs | 2.5 | 3 | 5 | 9 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.709 | 0.8536 | CHOSEN: fewest runs that reach 80% |
| ±2.5%, 6 Orlando runs | 2.5 | 3 | 6 | 9 | 0.95 | 0.6 | 0 | 7 | 1.8946 | 0.6865 | 0.8942 |   |
| ±2.5%, 7 Orlando runs | 2.5 | 3 | 7 | 9 | 0.95 | 0.6 | 0 | 8 | 1.8595 | 0.6699 | 0.9196 |   |
| ±2.0%, 10 Orlando runs (for scale) | 2 | 3 | 10 | 9 | 0.95 | 0.6 | 0 | 11 | 1.7959 | 0.6391 | 0.8009 | First to reach 80%, but 17 instrument-days in all (4 + 10 + 3), and not enough open days |
| ±2.5%, 5 runs, 6 preps per run | 2.5 | 3 | 5 | 6 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.7165 | 0.8447 | Preparations matter little |
| ±2.5%, 5 runs, 18 preps per run | 2.5 | 3 | 5 | 18 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.7014 | 0.8624 | Doubling preparations buys almost nothing |
| Avobenzone: what would spoil it |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Limit +/- | Runs, Prairie Rim | Runs, Orlando | Preps per run | SD between runs | SD within run | True difference | df | t (95%) | SE of difference | Chance of passing | Comment |
| One Prairie Rim run lost | 2.5 | 2 | 5 | 9 | 0.95 | 0.6 | 0 | 5 | 2.015 | 0.8123 | 0.685 | No repeat day exists in Gainesville |
| One lost, one extra Orlando run | 2.5 | 2 | 6 | 9 | 0.95 | 0.6 | 0 | 6 | 1.9432 | 0.7927 | 0.7438 | Uses one reserve day; still below 80% |
| Nylon in one laboratory, PTFE in the other | 2.5 | 3 | 5 | 9 | 0.95 | 0.6 | 1.2 | 6 | 1.9432 | 0.709 | 0.4899 | Why both laboratories use PTFE |
| Laboratories really differ by the full limit | 2.5 | 3 | 5 | 9 | 0.95 | 0.6 | 2.5 | 6 | 1.9432 | 0.709 | 0.05 | False pass held to 5%, as the SOP intends |
| Day-to-day variation a quarter higher | 2.5 | 3 | 5 | 9 | 1.1875 | 0.6 | 0 | 6 | 1.9432 | 0.8794 | 0.6191 | The estimate rests on six runs, so this is possible |
| Benzophenone: how the limit and the number of runs were chosen |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Limit +/- | Runs, Prairie Rim | Runs, Orlando | Preps per run | SD between runs | SD within run | True difference | df | t (95%) | SE of difference | Chance of passing | Comment |
| ±10%, 3 Orlando runs | 10 | 3 | 3 | 3 | 3.9999 | 3 | 0.9396 | 4 | 2.1318 | 3.559 | 0.5227 |   |
| ±10%, 4 Orlando runs | 10 | 3 | 4 | 3 | 3.9999 | 3 | 0.9396 | 5 | 2.015 | 3.3291 | 0.6423 |   |
| ±12%, 3 Orlando runs | 12 | 3 | 3 | 3 | 3.9999 | 3 | 0.9396 | 4 | 2.1318 | 3.559 | 0.7298 |   |
| ±12%, 4 Orlando runs | 12 | 3 | 4 | 3 | 3.9999 | 3 | 0.9396 | 5 | 2.015 | 3.3291 | 0.8357 | Passes, but uses the last spare SM3112 tube and one reserve day |
| ±15%, 3 Orlando runs | 15 | 3 | 3 | 3 | 3.9999 | 3 | 0.9396 | 4 | 2.1318 | 3.559 | 0.9158 | CHOSEN: SOP minimum runs, one spare tube kept |
| ±15%, 4 Orlando runs | 15 | 3 | 4 | 3 | 3.9999 | 3 | 0.9396 | 5 | 2.015 | 3.3291 | 0.9654 |   |
| ±15%, one Prairie Rim run lost, one extra in Orlando | 15 | 2 | 4 | 3 | 3.9999 | 3 | 0.9396 | 4 | 2.1318 | 3.7749 | 0.8789 | Uses the spare tube and one reserve day |
| Method: SE = sqrt\[(SD between² + SD within²/preps) x (1/runs PR + 1/runs Orlando)\]. The laboratories pass when \|difference\| + t x SE(estimated) is below the limit. The chance of that is averaged over 1,000 equally likely values of the estimated SD (sheet Power grid). Checked independently by … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 8 Dwell volume**

| Gradient timing on each instrument |   |   |   |   |   |
|---|---|---|---|---|---|
| Dwell volume = volume between the mixing point and the column head. |   |   |   |   |   |
|   | LC-11 (AM-114) | HPLC-06 | LC-14 (AM-127) | HPLC-03 | Comment |
| Dwell volume (mL) | 1.3 | 0.45 | 1.28 | 1.24 | Judith Abebe 9 Oct; SCT\_QC\_Lab\_Resources |
| Flow (mL/min) | 1.2 | 1.2 | 1 | 1 | AM-114 section 7, AM-127 section 4 |
| Gradient reaches column after (min) | 1.0833 | 0.375 | 1.28 | 1.24 |   |
| Earlier than Prairie Rim by (min) |   | 0.7083 |   | 0.04 | Validation: 0.70 min early gave resolution 1.21 (limit 1.5) and moved assay by 1.9% |
| Action |   | Add 0.71 min hold at 68% B |   | None | AM-127 is unaffected up to 0.35 min |
| AM-114 gradient to enter on HPLC-06 |   |   |   |   |   |
| AM-114 time (min) | HPLC-06 time (min) | % A | % B |   |   |
| (added hold starts) | 0 | 32 | 68 |   |   |
| 0 | 0.71 | 32 | 68 |   |   |
| 12 | 12.71 | 14 | 86 |   |   |
| 18 | 18.71 | 5 | 95 |   |   |
| 22 | 22.71 | 5 | 95 |   |   |
| 22.1 | 22.81 | 32 | 68 |   |   |
| 28 | 28.71 | 32 | 68 |   |   |
| Re-equilibration is run on to 29.00 min on HPLC-06, the injection-to-injection time. |   |   |   |   |   |
| Which instrument can run which method |   |   |   |   |   |
| Instrument | AM-114 | AM-127 |   |   | Why |
| HPLC-03 | No | Yes |   |   | Single-channel detector: no two wavelengths, no UV spectrum for identification. Injects 50 µL |
| HPLC-05 | No | No |   |   | Out of service, PQ lapsed 30 Sep, vendor visit 2 Dec |
| HPLC-06 | Yes | No |   |   | Diode array. Injector stops at 20 µL; AM-127 needs 50 µL |

**Sheet: 9 Instrument-days**

| Who runs what, on which day |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Only days marked Open in Janet's calendar are used. A run fills the instrument for the day; one run per analyst per day. |   |   |   |   |   |   |   |   |   |
| Date | Day | HPLC-03 calendar | HPLC-06 calendar | W. Williams | B. Herrera | HPLC-03: this protocol | HPLC-06: this protocol | Days used | Running total |
| 2026-10-12 | Mon | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-13 | Tue | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-14 | Wed | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-15 | Thu | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-16 | Fri | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-19 | Mon | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-20 | Tue | Niacinamide serum validation | Acne gel release | In | In |   |   | 0 | 0 |
| 2026-10-21 | Wed | Niacinamide serum validation | Open | In | In |   | Q114-1 set-up + filter test (WW) | 1 | 1 |
| 2026-10-22 | Thu | Niacinamide serum validation | Open | In | In |   | Q114-2 practice run (BH) | 1 | 2 |
| 2026-10-23 | Fri | Niacinamide serum validation | Open | In | In |   |   | 0 | 2 |
| 2026-10-26 | Mon | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 2 |
| 2026-10-27 | Tue | Open | Kids mineral line validation | In | In | Q127-1 range (WW) |   | 1 | 3 |
| 2026-10-28 | Wed | Open | Kids mineral line validation | In | In | Q127-2 range (BH) |   | 1 | 4 |
| 2026-10-29 | Thu | Open | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-10-30 | Fri | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-02 | Mon | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-03 | Tue | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-04 | Wed | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-05 | Thu | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-06 | Fri | Niacinamide serum validation | Kids mineral line validation | In | In |   |   | 0 | 4 |
| 2026-11-09 | Mon | Open | Open | In | In | R127-1 (BH) | R114-1 (WW) | 2 | 6 |
| 2026-11-10 | Tue | Open | Open | In | In | R127-2 (WW) | R114-2 (BH) | 2 | 8 |
| 2026-11-11 | Wed | Plant closed | Plant closed | Plant closed | Plant closed |   |   | 0 | 8 |
| 2026-11-12 | Thu | Open | Open | In | In | R127-3 (BH) | R114-3 (WW) | 2 | 10 |
| 2026-11-13 | Fri | Open | Open | In | In | \[reserve, WW\] | R114-4 (BH) | 1 | 11 |
| 2026-11-16 | Mon | Open | Open | In | Leave |   | R114-5 (WW) | 1 | 12 |
| 2026-11-17 | Tue | Open | Open | In | Leave | \[reserve, WW\] | \[reserve, WW\] | 0 | 12 |
| 2026-11-18 | Wed | Open | Open | In | Leave | \[reserve, WW\] | \[reserve, WW\] | 0 | 12 |
| 2026-11-19 | Thu | Open | Open | Stability pulls, not available | Leave |   |   | 0 | 12 |
| 2026-11-20 | Fri | Stability pulls | Acne gel release | Stability pulls, not available | Leave |   |   | 0 | 12 |
| 2026-11-23 | Mon | Stability pulls | Acne gel release | In | In |   |   | 0 | 12 |
| 2026-11-24 | Tue | Stability pulls | Acne gel release | In | In |   |   | 0 | 12 |
| 2026-11-25 | Wed | Stability pulls | Acne gel release | In | In |   |   | 0 | 12 |
| 2026-11-26 | Thu | Plant closed | Plant closed | Plant closed | Plant closed |   |   | 0 | 12 |
| 2026-11-27 | Fri | Plant closed | Plant closed | Plant closed | Plant closed |   |   | 0 | 12 |
| Count |   | Instrument-days |   |   |   |   |   |   |   |
| Stage 1, set-up and range extension |   | 4 |   |   |   |   |   |   |   |
| Stage 2, comparative testing |   | 8 |   |   |   |   |   |   |   |
| Planned total |   | 12 |   |   |   |   |   |   |   |
| PO covers |   | 14 |   |   |   |   |   |   |   |
| Held in reserve for invalid runs |   | 2 |   |   |   |   |   |   |   |
| The reserve is two instrument-days in all, to be spent on any of the reserve slots shown. 23 Oct (HPLC-06) and 29 Oct (HPLC-03) are open if a Stage 1 run has to be repeated, out of the same two days. 19 and 20 Nov have no analyst. |   |   |   |   |   |   |   |   |   |

**Sheet: 10 Tubes**

| Tube count and split |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts from Transfer\_Sample\_Inventory.xlsx (2 Oct 2026). Tube numbers are put on at Prairie Rim after mixing each lot's tubes. |   |   |   |   |   |   |   |   |
| Use | SM6071 | SM6083 | SM6094 | SM4055 | SM3112 | ST6012 | All | Comment |
| On hand at Prairie Rim | 24 | 24 | 24 | 12 | 8 | 10 | 102 | 6 more SM6094 tubes already in Orlando are used for Stage 1 only (seals were worked in the cap trial) |
| Prairie Rim, AM-114 (3 runs) | 3 | 3 | 3 | 0 | 0 | 0 | 9 | One fresh tube per lot per run |
| Prairie Rim, AM-127 (3 runs) | 3 | 0 | 0 | 3 | 3 | 0 | 9 | AM-127 section 6: fresh container for each run |
| Prairie Rim, spare | 1 | 1 | 1 | 1 | 0 | 0 | 4 | No spare for SM3112 |
| Orlando, AM-114 (5 runs) | 5 | 5 | 5 | 0 | 0 | 0 | 15 |   |
| Orlando, AM-127 (3 runs) | 3 | 0 | 0 | 3 | 3 | 0 | 9 |   |
| Orlando, spare | 3 | 2 | 2 | 1 | 1 | 0 | 9 | For a repeat of an invalid run |
| Orlando, physical first-use check | 0 | 3 | 0 | 0 | 0 | 0 | 3 |   |
| Orlando, microbial method suitability | 0 | 2 | 0 | 0 | 0 | 0 | 2 |   |
| Reserve, kept sealed | 2 | 2 | 2 | 2 | 1 | 0 | 9 | SOP 5.2: at least one of every lot used |
| Held for the Tinted validation | 0 | 0 | 0 | 0 | 0 | 10 | 10 | Not tested under this protocol |
| Not assigned | 4 | 6 | 11 | 2 | 0 | 0 | 23 | To Orlando in the closing shipment |
| Total allotted | 24 | 24 | 24 | 12 | 8 | 10 | 102 |   |
| Left over (must be 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Split by tube number |   |   |   |   |   |   |   |   |
| Where | SM6071 | SM6083 | SM6094 | SM4055 | SM3112 | ST6012 | Tubes | When |
| Stays at Prairie Rim for testing | 01-07 | 01-04 | 01-04 | 01-04 | 01-03 | - | 22 | Kept at 25 °C / 60% RH |
| First shipment to Orlando, two boxes | 08-18 | 05-11, 14-18 | 05-11 | 05-08 | 04-07 | 01-10 | 48 | Packed Wed 21 Oct |
| Closing shipment to Orlando | 19-24 | 12-13, 19-24 | 12-24 | 09-12 | 08 | - | 32 | Packed Mon 9 Nov, with any unused spares |
| Total |   |   |   |   |   |   | 102 | Must equal H5 |

… (3 more sheets in the original file: 11 Standards, 12 Evaluation, Power grid)

## MTP-2026-07\_Note\_to\_Jose.docx

[Open the file](output/MTP-2026-07_Note_to_Jose.docx) · Word document, 39 KB

**To:** Jose Yang, Saltmarsh Sun Co. **From:** Daniel Lawson, Shingle Creek QC **Date:** October 16, 2026

**Subject:** SPF 50 testing move to Orlando: what we propose

Jose, the Daily can move on your dates: protocol attached, report signed by November 25, 12 of your 14 instrument-days planned and 2 held for repeats. The Tinted can't come along on this one. **I need all signatures by Wednesday, October 21; Monday, October 26 is the last workable day.**

##### **The plan**

Set-up in Orlando October 21 to 28. Alan runs both methods November 3, 4 and 5. We run November 9 to 16. Physical tests need no comparison. Our microbiology lab has to show its methods work on this lotion before the first release; no HPLC time.

##### **What won't go the way you described**

> • **Tinted is separate, and extra.** The methods were never validated with pigment in the lotion, and the one pilot read low (94.6% avobenzone). Tinted placebo isn't made until the week of November 23. I estimate 6 to 8 more instrument-days from December, to be ready for late January.
>
> • **It can't be as light as 2023.** Our procedure changed in March: comparing means within 2% no longer counts. Avobenzone moves about 1% from day to day, so we need more days, not more preps: three runs at Prairie Rim and five here, with a ±2.5% limit for avobenzone instead of the usual ±2.0%, and ±15% for benzophenone.
>
> • **No cold shipping or cold storage.** In your own hold study, tubes kept at 5 °C went uneven (87 to 97% avobenzone). They travel and stay at room temperature.
>
> • **The June filter switch looks like a mistake.** Since Prairie Rim went to nylon, avobenzone reads about 1.2% low, including the release results for SM6083 and SM6094 (still in spec). Both labs will use the original PTFE filter.
>
> • **Benzophenone was validated to 120 ppm; your limit is now 200.** The 36-month results behind that limit (149 to 168 ppm) are above the validated range. We extend the range to 250 ppm first.

##### **What I need from you**

| **Decide or arrange**                                                                                                                                            | **By** |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| Sign, and tell Judith: ship at room temperature, no gel packs, tube split in Appendix A                                                                          | Oct 21 |
| Who signs the report for Prairie Rim. Judith leaves November 13. I wrote in Tariq; the alternative is keeping Judith on for a few hours                          | Oct 21 |
| Approve changing AM-114 back to PTFE, and have Tariq look at the results reported since June 22 and the benzophenone results above 120 ppm                       | Nov 13 |
| Extra instrument-days for the Tinted; tinted placebo and the beige color standard to us                                                                          | Nov 25 |
| A plan for the December 7 batch if a result misses. Nobody can test SPF 50 from November 6 until you accept the transfer in writing. I suggest holding the batch | Nov 6  |

##### **The risk**

Alan's three days can't be repeated. Even if the labs agree perfectly, there is about a 1 in 5 chance that one of the five results misses by luck, mostly avobenzone. We would investigate, but if no lab error is found we would most likely have to revalidate here, and December 7 would slip.

**I assumed:** Alan can add the extra benzophenone standards within his three days, Tariq can sign for Prairie Rim's data, and our microbiology lab can start the week of October 26. The workbook shows Tariq every calculation.

## MTP-2026-07\_SPF50\_Transfer\_Protocol.docx

[Open the file](output/MTP-2026-07_SPF50_Transfer_Protocol.docx) · Word document, 59 KB

#### Method Transfer Protocol: Release and Shelf-Life Testing of SPF 50 Daily Lotion (AM-114 and AM-127)

| Client               | Saltmarsh Sun Co., New Smyrna Beach, FL                                                                                 |
|----------------------|-------------------------------------------------------------------------------------------------------------------------|
| Sending laboratory   | Prairie Rim Analytical, LLC, Gainesville, FL                                                                            |
| Receiving laboratory | Shingle Creek Topicals QC, Orlando, FL                                                                                  |
| Product              | SPF 50 Daily Lotion, formula 4471-A, 89 mL tube                                                                         |
| Procedures           | AM-114 Rev 04 (UV filter assay and identification) and AM-127 Rev 02 (benzophenone), each with the changes in section 5 |
| Specification        | PS-4471 Rev 05                                                                                                          |
| SOP in force         | QC-SOP-031 Rev 03                                                                                                       |
| Attachment 1         | MTP-2026-07_Calculations.xlsx                                                                                           |
| Report               | MTR-2026-07                                                                                                             |

##### **At a glance**

[TABLE]

Bench staff: your instructions are Appendix A (which tube for which run), Appendix B (AM-114), Appendix C (AM-127) and Appendix D (shipping and storage). **Do not refrigerate the tubes. Do not use nylon filters.**

#### 1. Objective and scope

To show, with documented evidence, that the Orlando QC laboratory can run the release and shelf-life tests in PS-4471 Rev 05 for SPF 50 Daily Lotion with results equivalent to those of Prairie Rim, which stops testing on 5 November 2026.

**SPF 50 Tinted Lotion (4471-T).** The physical tests on the Tinted are covered here by waiver. AM-114, AM-127 and the microbial tests on the Tinted are not, and may not be used for Tinted release or stability on the strength of this protocol. The reasons:

> • Neither procedure has been validated for 4471-T. The formula adds iron oxides, titanium dioxide and polyhydroxystearic acid, which can hold back avobenzone during extraction or interfere with it. A transfer moves a validated procedure; there is none to move.
>
> • The one AM-114 result on the Tinted (pilot ST6012) was 94.6% avobenzone with the full 3.0% charged. Daily lots normally start near 98.5%. The nylon filter explains about 1.2 points of the gap. The rest is unexplained.
>
> • Specificity and recovery need placebo without UV filters. Tinted placebo will not exist until the week of 23 November.

The Tinted will be covered by a separate validation protocol in Orlando, numbered by QA. It will test specificity against tinted placebo, extraction recovery from tinted placebo at 80, 100 and 120% of label, benzophenone recovery up to 250 ppm, filter recovery, precision by two analysts, and microbial method suitability. The ten ST6012 tubes are sent to Orlando and held for it.

#### 2. Responsibilities

| **Who**                                       | **Does what**                                                                                                                                                                                  |
|-----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Prairie Rim: Judith Abebe, Alan Owens         | Alan Owens: sample split and packing, three runs of each procedure, worksheets. Judith Abebe: reviews and signs this protocol; signs the Prairie Rim data package by 12 November (section 14). |
| Orlando QC: Daniel Lawson                     | Writes protocol and report, checks data, runs the evaluation. Not on the bench.                                                                                                                |
| Orlando QC: Winona Williams, Benjamin Herrera | Stage 1 and Stage 2 runs.                                                                                                                                                                      |
| Orlando Microbiology                          | Method suitability (section 12).                                                                                                                                                               |
| Janet Day, QC Manager                         | Approves protocol and report. Instrument and analyst time.                                                                                                                                     |
| Virginia Little, QA Manager                   | Approves protocol, report and deviations. Holds the Prairie Rim results unopened by the Orlando analysts until R114-5 and R127-3 are complete.                                                 |
| Saltmarsh: Jose Yang                          | Approves protocol and report. Accepts the transfer in writing, as PS-4471 section 3 requires.                                                                                                  |
| Saltmarsh: Tariq Campbell                     | Technical contact. Signs the report for the sending laboratory if Judith Abebe is no longer available (section 14).                                                                            |

#### 3. Transfer option for each test

| **Test (PS-4471)**                              | **Procedure**           | **Daily 4471-A**                                     | **Tinted 4471-T**                                        | **Reason**                                                                                       |
|-------------------------------------------------|-------------------------|------------------------------------------------------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Appearance, color, odor                         | QC-SOP-010              | Waiver                                               | Waiver, once Saltmarsh supplies the beige color standard | In routine use in Orlando for all lotions                                                        |
| pH, viscosity, specific gravity                 | QC-SOP-012, -014, -015  | Waiver, with first-use check                         | Waiver, with first-use check on the first Tinted lot     | Compendial or standard instrument tests in routine use for all lotions; no product-specific step |
| Identification, four actives                    | AM-114                  | Comparative                                          | Excluded: validate                                       | New to Orlando. Part of every AM-114 run                                                         |
| Avobenzone, homosalate, octisalate, octocrylene | AM-114                  | Comparative                                          | Excluded: validate                                       | New to Orlando. Both laboratories can test the same lots                                         |
| Benzophenone                                    | AM-127                  | Comparative, after partial revalidation of the range | Excluded: validate                                       | New to Orlando. The validated range stops at 120 ppm; the limit is 200 ppm                       |
| TAMC, yeasts and molds                          | MB-SOP-005 (USP \<61\>) | Suitability test                                     | Excluded: suitability later                              | Compendial and in routine use, but neither SPF 50 product has a suitability file                 |
| S. aureus, P. aeruginosa                        | MB-SOP-006 (USP \<62\>) | Suitability test                                     | Excluded: suitability later                              | As above                                                                                         |

#### 4. Readiness and differences between laboratories

##### **4.1 Review of procedures, validation and history**

| **Found**                                                                                                                                                                   | **Why it matters**                                                                                                                                                                                                                               | **Done about it**                                                                                             |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **Syringe filter.** AM-114 Rev 04 (15 June 2026) changed PTFE PT4525 to nylon NY4525 as "like for like", with no laboratory work. Only PTFE was validated (VR-22-018, 3.5). | Control sample recovery for avobenzone fell from 99.9% (38 runs, PTFE) to 98.7% (15 runs, nylon), p = 0.0006. The other three actives did not move. The fall came five runs before the standard lot changed. Every run still passed 96.5-103.5%. | PTFE PT4525 in both laboratories. Side-by-side filter test in Stage 1. Change AM-114 back before routine use. |
| **Benzophenone range.** AM-127 is validated from 5 to 120 ppm. PS-4471 Rev 05 raised the limit to 200 ppm.                                                                  | The 36-month results (149, 168, 155 ppm) and SM3112 (151 ppm) lie above the validated range.                                                                                                                                                     | Range extended to 250 ppm, 125% of the limit, in Stage 1 and on LC-14 in Stage 2.                             |
| **Cold storage.** Hold study, SM3112, 28 days.                                                                                                                              | At 5 °C the tubes became uneven: avobenzone 86.8 to 97.2%, SD 4.0, against 0.6 at 25 °C. At 40 °C benzophenone rose 35 ppm.                                                                                                                      | Store and ship at 20-25 °C. No cold packs, walk-in or refrigerator.                                           |
| **Run-to-run variation.** VR-22-018 gives one RSD (1.1%) for avobenzone over 36 results.                                                                                    | Split by run, the SD is 0.95 between runs and 0.60 within a run. Extra preparations do not reduce the first.                                                                                                                                     | Design uses more runs, not more preparations.                                                                 |
| **Avobenzone at end of shelf life** is 92.9% (SM3022).                                                                                                                      | It leaves 2.9% above the 90.0% limit.                                                                                                                                                                                                            | Limit set below 2.9% (section 9).                                                                             |
| **History lists reported runs only.** One entry (11 May 2026) notes a failed first attempt.                                                                                 | The true suitability failure rate is not known.                                                                                                                                                                                                  | Prairie Rim to list failed runs since September 2025 in the data package.                                     |

##### **4.2 Comparison of laboratories**

| **Item**            | **Prairie Rim**                                        | **Orlando**                                                                                                                                        | **Action**                                                                                                                                              |
|---------------------|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| AM-114 system       | LC-11, Alliance e2695 / 2998 PDA, dwell volume 1.30 mL | HPLC-06, Agilent 1290 Infinity II, diode array, 10 mm cell, dwell volume 0.45 mL, PQ to May 2027                                                   | Gradient would arrive 0.71 min early. In validation, 0.70 min early gave resolution 1.21 and moved assay 1.9%. Add a 0.71 min starting hold (section 5) |
| AM-127 system       | LC-14, Alliance e2695 / 2489 UV, dwell volume 1.28 mL  | HPLC-03, Agilent 1260 Infinity II, single-wavelength UV, dwell volume 1.24 mL, PQ to Aug 2027                                                      | None. 0.04 min difference; no effect up to 0.35 min in validation                                                                                       |
| Other Orlando HPLCs | \-                                                     | HPLC-03 cannot run AM-114 (one wavelength, no spectra). HPLC-06 cannot run AM-127 (injects 20 µL at most, 50 µL needed). HPLC-05 is out of service | No back-up instrument for either procedure                                                                                                              |
| Columns             | As procedures                                          | Zorbax Eclipse Plus C18, 2 on hand. Kinetex EVO C18, 1 on hand, second due 30 October                                                              | None                                                                                                                                                    |
| Filter              | NY4525 in current use                                  | PT4525 lot PT4525-2402, 6 boxes                                                                                                                    | Two boxes sent to Prairie Rim                                                                                                                           |
| Reference standard  | In-house WS-26-02                                      | USP RS, benzophenone CRM BP-0426                                                                                                                   | Same USP RS and CRM lots in both                                                                                                                        |
| Sample storage      | 25 °C / 60% RH chamber                                 | QC-C1 cabinet, 20-25 °C                                                                                                                            | Not the 5 °C walk-in, not QC-R2                                                                                                                         |
| Analysts            | Alan Owens                                             | Winona Williams, Benjamin Herrera                                                                                                                  | Training, section 7                                                                                                                                     |

#### 5. Changes to the procedures under this protocol

Signing this protocol approves these changes for the runs in it. Everything not listed is done as written in AM-114 Rev 04 and AM-127 Rev 02.

| **No.** | **Change**                                                                                                                                     | **Laboratory** | **Basis**                                                     |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------|----------------|---------------------------------------------------------------|
| 1       | AM-114 step 6: filter through **PTFE PT4525, lot PT4525-2402; discard the first 2 mL**. Nylon NY4525 only in the Stage 1 filter test.          | Both           | VR-22-018, 3.5; section 4.1                                   |
| 2       | AM-114 gradient: **0.71 min hold at 32% A / 68% B before the gradient**; all later times 0.71 min later; run time 29 min. Table in Appendix B. | Orlando        | (1.30 - 0.45 mL) / 1.2 mL/min. AM-114 section 12; USP \<621\> |
| 3       | AM-114 mixed standard: USP RS, weights in Appendix B. LCS: spiked from WS-26-02.                                                               | Both           | AM-114 gives concentrations but no weights                    |
| 4       | AM-127 calibration: **two more levels, 8.00 and 10.00 µg/mL** (200 and 250 ppm). Seven levels in all.                                          | Both           | PS-4471 limit of 200 ppm; ICH Q2                              |
| 5       | AM-127: three placebo spikes (150, 200, 250 ppm) and one closing standard in each run.                                                         | Both           | Supports the added range                                      |
| 6       | AM-127 sampling: knead the tube and discard the first 1 g, as in AM-114.                                                                       | Both           | Same sampling in both laboratories                            |

#### 6. Materials, samples and standards

##### **6.1 Samples**

| **Lot** | **Made**    | **Latest avobenzone / benzophenone** | **Tubes** | **Used for**                | **Why**                                                                                                    |
|---------|-------------|--------------------------------------|-----------|-----------------------------|------------------------------------------------------------------------------------------------------------|
| SM6071  | 24 Mar 2026 | 98.5% / 22 ppm                       | 24        | AM-114, AM-127              | Commercial lot. Low benzophenone, as at release                                                            |
| SM6083  | 14 Jul 2026 | 97.4% / 24 ppm                       | 24        | AM-114, physical, microbial | Commercial lot                                                                                             |
| SM6094  | 18 Aug 2026 | 97.2% / 23 ppm                       | 24 (+6)   | AM-114                      | Commercial lot. The 6 tubes already in Orlando went through a cap torque trial, so they serve Stage 1 only |
| SM4055  | 8 Oct 2024  | 95.2% / 95 ppm                       | 12        | AM-127                      | Middle of the range                                                                                        |
| SM3112  | 14 Nov 2023 | 93.0% / 151 ppm                      | 8         | AM-127                      | 36 months old on 14 November; about 165 ppm expected. No more exists                                       |
| ST6012  | 25 Aug 2026 | 94.6% / 23 ppm                       | 10        | Held                        | Tinted pilot, for the later validation                                                                     |

SM6083, SM6094, SM4055, SM3112 and ST6012 were last tested with nylon filters, so their avobenzone figures probably read about 1.2% low. Aged lots are not used for AM-114: three 2026 lots meet the SOP, and AM-114 is linear from 50 to 150% of label. Tube numbers for every run are in Appendix A. At least one sealed tube of each lot used is kept back.

##### **6.2 Standards and placebo**

| **Material**                  | **Lot**    | **Split**                                                  |
|-------------------------------|------------|------------------------------------------------------------|
| Avobenzone USP RS             | R142D0     | 3 x 500 mg in Orlando: 1 vial to Prairie Rim, 2 stay       |
| Homosalate USP RS             | R09880     | As above                                                   |
| Octisalate USP RS             | R11240     | As above                                                   |
| Octocrylene USP RS            | F1H061     | As above                                                   |
| Benzophenone CRM, 99.9%       | BP-0426    | 2 x 1 g in Orlando: 1 vial to Prairie Rim, 1 stays         |
| In-house standards (LCS only) | WS-26-02   | About 5 g of each in Gainesville: 1.5 g of each to Orlando |
| White placebo                 | PL-4471-07 | 500 g already in each laboratory. Expires March 2027       |

Both laboratories apply the same stated potency, as is. Homosalate and octocrylene USP RS are enough for the planned runs and two repeats in Orlando, with 100 mg to spare; do not weigh the LCS from them. Orlando orders one more vial of each as cover.

##### **6.3 Storage and shipping**

All tubes stay at 20-25 °C from now until opened (25 °C / 60% RH chamber in Gainesville, cabinet QC-C1 in Orlando) and travel in insulated boxes **without cold packs**, each with a temperature logger. Instructions and excursion rules are in Appendix D.

#### 7. Training

> • Each Orlando analyst reads AM-114, AM-127 and this protocol, with a signed record, before a first run.
>
> • Each makes one Stage 1 run of each procedure. The analyst is qualified for Stage 2 when that run meets section 8.1.
>
> • Questions for Alan Owens go by e-mail after Stage 1. Prairie Rim has no bench time before 3 November, so there is no joint session.
>
> • Alan Owens reads this protocol, with a signed record, before 3 November. The new points for him are section 5, changes 1, 3, 4, 5 and 6.

#### 8. Experimental design

A run is one analyst, one instrument, one day, with its own standards, preparations and system suitability. One run per Orlando analyst per day. Each run fills the instrument.

##### **8.1 Stage 1: set-up and range extension (Orlando, 4 instrument-days)**

| **Run** | **Date**   | **Analyst** | **System**        | **Content**                                                                                                 |
|---------|------------|-------------|-------------------|-------------------------------------------------------------------------------------------------------------|
| Q114-1  | Wed 21 Oct | Williams    | HPLC-06, column 1 | Suitability, placebo, LCS, six preparations of SM6094, filter test                                          |
| Q114-2  | Thu 22 Oct | Herrera     | HPLC-06, column 2 | Suitability, placebo, LCS, six preparations of SM6094                                                       |
| Q127-1  | Tue 27 Oct | Williams    | HPLC-03           | Seven-level calibration, placebo, nine spikes (150, 200, 250 ppm, three each), three preparations of SM6094 |
| Q127-2  | Wed 28 Oct | Herrera     | HPLC-03           | As Q127-1                                                                                                   |

**Must be met before Stage 2 starts:**

| **Check**                                                                 | **Limit**                                                                                                                                                       |
|---------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| AM-114 system suitability                                                 | AM-114 section 10, both runs                                                                                                                                    |
| AM-114 retention times on HPLC-06                                         | Each within ±0.3 min of AM-114 section 7. If not, change the hold by no more than 0.2 min, repeat the standard injections, then fix the hold for all later runs |
| AM-114 placebo                                                            | No peak above 0.5% of the working standard at any active (validation: 0.1%)                                                                                     |
| Filter recovery, PTFE lot PT4525-2402, standard and lotion extract, n = 3 | 99.0 to 101.0% of centrifuged only, each active. Nylon is measured beside it and reported only                                                                  |
| AM-114 LCS; SM6094 repeatability (n = 6)                                  | 96.5 to 103.5%; RSD NMT 2.0%, each active                                                                                                                       |
| AM-127 system suitability                                                 | AM-127 section 7, with r NLT 0.998 over all seven levels                                                                                                        |
| AM-127 calibration, each level against the line                           | 95 to 105% at 1.00 µg/mL and above; 85 to 115% at 0.20 µg/mL                                                                                                    |
| AM-127 spike recovery at 150, 200 and 250 ppm                             | Mean of both runs 90.0 to 110.0% at each level; RSD of all 18 NMT 10%                                                                                           |

Daniel Lawson records the Stage 1 outcome in a one-page memo, approved by QA by 30 October and sent to Prairie Rim the same day. Set-up runs Q114-1 and Q114-2 may go ahead before the protocol is fully signed (SOP section 6). **Q127-1 may not**, because its results support the range. If a Stage 1 run has to be repeated, 23 October (HPLC-06) and 29 October (HPLC-03) are open; each day used comes out of the two held in reserve.

##### **8.2 Stage 2: comparative testing**

| **Date**           | **Prairie Rim (Alan Owens)**     | **HPLC-06, AM-114** | **HPLC-03, AM-127** |
|--------------------|----------------------------------|---------------------|---------------------|
| Tue 3 Nov          | S114-1 on LC-11; S127-1 on LC-14 |                     |                     |
| Wed 4 Nov          | S114-2; S127-2                   |                     |                     |
| Thu 5 Nov          | S114-3; S127-3                   |                     |                     |
| Mon 9 Nov          |                                  | R114-1 Williams     | R127-1 Herrera      |
| Tue 10 Nov         |                                  | R114-2 Herrera      | R127-2 Williams     |
| Thu 12 Nov         |                                  | R114-3 Williams     | R127-3 Herrera      |
| Fri 13 Nov         |                                  | R114-4 Herrera      | Reserve, Williams   |
| Mon 16 Nov         |                                  | R114-5 Williams     |                     |
| Tue 17, Wed 18 Nov |                                  | Reserve, Williams   | Reserve, Williams   |

|                          | **AM-114**                                            | **AM-127**                                       |
|--------------------------|-------------------------------------------------------|--------------------------------------------------|
| **Lots in each run**     | SM6071, SM6083, SM6094                                | SM3112, SM4055, SM6071                           |
| **Preparations per lot** | 3, from one fresh tube                                | 3, from one fresh tube                           |
| **Preparations per run** | 9, plus placebo and LCS                               | 9, plus placebo and 3 spikes (150, 200, 250 ppm) |
| **Runs**                 | Prairie Rim 3, Orlando 5 (Williams 3, Herrera 2)      | Prairie Rim 3, Orlando 3 (Herrera 2, Williams 1) |
| **Columns, Orlando**     | Column 1 for R114-1 to -3, column 2 for R114-4 and -5 | One column; the second is the spare              |

**Instrument-days in Orlando:** Stage 1 uses 4 and Stage 2 uses 8, so 12 are planned. Two of the 14 on the purchase order are held back for repeats of invalid runs, on any of the reserve slots above.

**The three Prairie Rim days cannot be repeated.** LC-11 and LC-14 are crated on 6 November. See section 11.

#### 9. Acceptance limits

| **Attribute** | **36-month worst case** | **Room to specification** | **Limit**                        | **Chance of passing if the laboratories agree** |
|---------------|-------------------------|---------------------------|----------------------------------|-------------------------------------------------|
| Avobenzone    | 92.9% (SM3022)          | 2.9%                      | **±2.5% of label**               | 85%                                             |
| Homosalate    | 98.0%                   | 8.0%                      | **±2.0% of label**               | Over 99%                                        |
| Octisalate    | 97.4%                   | 7.4%                      | **±2.0% of label**               | Over 99%                                        |
| Octocrylene   | 98.6%                   | 8.6%                      | **±2.0% of label**               | Over 99%                                        |
| Benzophenone  | 168 ppm (SM3022)        | 32 ppm, or 19% of 168     | **±15% of the Prairie Rim mean** | 92%                                             |

> 1\. **Avobenzone, ±2.5% instead of the usual ±2.0% (SOP 5.4.3).** Prairie Rim can give three runs. With three, ±2.0% would need ten Orlando runs to reach the 80% the SOP requires, and 17 instrument-days in all; the calendar does not have them. ±2.5% reaches 85% with five. It stays below the 2.9% room: a lot at 92.9% read 2.5% low would still be 90.4%.
>
> 2\. **Benzophenone, ±15% (SOP 5.4.4).** Set below the 19% room. A lot at 168 ppm read 15% high would be 193 ppm. A ±12% limit would need a fourth Orlando run and the last spare tube of SM3112.
>
> 3\. **The avobenzone limit depends on the filter.** Projected at the steepest slope on file, the lots in hand reach 92.6% or more at 36 months once the nylon shift is allowed for. Without that allowance SM6094 would reach only 91.4%. If the Stage 1 filter test shows that nylon does not read low, this limit is reviewed and, if needed, changed by signed amendment before 3 November.

**Other requirements**

| **Check**                                                  | **Limit**                                                                                                                 |
|------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Identification, each sample in each run                    | Retention time within ±2% of the standard, and UV spectrum 200-400 nm matching the standard, for all four actives         |
| Precision, each laboratory, all valid results for each lot | RSD NMT 2.0% for each active; NMT 10% for benzophenone in SM3112 and SM4055 (the limits used in VR-22-018)                |
| Benzophenone in SM6071 (low level)                         | Difference between laboratory means within ±5 ppm, the quantitation limit                                                 |
| Spike recovery on LC-14, three runs                        | Mean 90.0 to 110.0% at each of 150, 200 and 250 ppm                                                                       |
| Each lot on its own                                        | If any single-lot difference is outside the limit for that attribute, it is investigated before the conclusion is written |

#### 10. Data evaluation

> 1\. **Run value, assay:** the mean of the three lot means in that run, % of label.
>
> 2\. **Run value, benzophenone:** for SM3112 and SM4055 separately, the lot mean in that run as a percentage of the Prairie Rim mean for that lot over all valid Prairie Rim runs; then the average of the two.
>
> 3\. **Difference D** = mean of Orlando run values minus mean of Prairie Rim run values.
>
> 4\. **Standard error** SE = s x √(1/nP + 1/nO), where nP and nO are the numbers of valid runs and s² = \[Σ(Prairie Rim run value - its mean)² + Σ(Orlando run value - its mean)²\] / (nP + nO - 2).
>
> 5\. **90% confidence interval** = D ± t x SE, with t the one-sided 95% value for nP + nO - 2 degrees of freedom: 1.943 for AM-114 (3 and 5 runs), 2.132 for AM-127 (3 and 3 runs).
>
> 6\. **Equivalent** when the whole interval lies inside the limit. This is the same as two one-sided tests at the 5% level (SOP 5.3).

Use unrounded values; report D and the interval to two decimals. All valid runs are used. No result is removed as a statistical outlier. If one preparation is lost to a recorded bench accident, the lot mean uses the other two. Benzophenone rises about 0.24 ppm a day in SM3112, so Orlando is expected to read about 0.9% higher a week later; this is included in the power calculation and is not corrected. The evaluation sheet is sheet 12 of Attachment 1.

AM-114 is accepted when all four actives and the identification pass. AM-127 is judged separately.

#### 11. Invalid runs, deviations and failure to meet limits

##### **Invalid runs**

> • A run that misses system suitability is invalid. The cause is recorded before any repeat. No other reason makes a run invalid unless an investigation proves a laboratory error. A result that looks wrong is not a cause.
>
> • Suitability injections come first in every sequence. If they fail, stop, correct the instrument and inject the same solutions again within 24 h of preparation. This is still the same run, and no new tube is needed.
>
> • **Orlando:** repeat an invalid run on a reserve day with the spare tubes in Appendix A. Two instrument-days are available. More needs Saltmarsh's agreement first.
>
> • **Prairie Rim:** there is no reserve day. If a run is lost, the evaluation goes ahead with two Prairie Rim runs and the same limits, and one reserve day is used for an additional Orlando run of that procedure. This is decided by 6 November, before any results are compared. The chance of passing then falls to about 74% for avobenzone and stays near 88% for benzophenone.
>
> • **AM-127 top range.** If the seven-level line fails but the five levels up to 4.80 µg/mL pass AM-127 section 7, use those five. Dilute any extract above 4.80 µg/mL 5.0 to 10.0 mL with methanol, inject within 24 h and multiply by 2. The run is valid. Treat the spikes the same way.
>
> • **LCS alert.** An avobenzone LCS outside 97.8 to 102.1% (mean ± 2 SD with PTFE) but inside 96.5 to 103.5% does not invalidate a run. Check the filter part number and lot, and record it.

##### **Deviations**

Any departure from this protocol is written up on the day, assessed by Daniel Lawson and approved by QA. Changes to lots, runs or limits need a protocol amendment signed by all approvers before the work is done.

##### **If a limit is not met**

> 1\. The attribute is reported as "equivalence not shown", and investigated under QA-SOP-007. Start with the LCS, spikes, calibration, tube and shipping records, then the difference by lot and by analyst.
>
> 2\. If a laboratory error is proven, the affected run is invalid and is repeated on a reserve day.
>
> 3\. If not, all results stand. Further testing happens only under a signed amendment that states the number of added runs and how all results will be combined. Runs are not added until the result passes.
>
> 4\. Prairie Rim cannot test again. If the gap cannot be closed with the data in hand, the procedure is revalidated in Orlando under a separate protocol (USP \<1224\>). Until then Orlando does not report SPF 50 results with it.

#### 12. Physical and microbial tests

**Physical, first-use check.** One Orlando analyst tests SM6083 tubes 14 to 16 once for appearance, pH, viscosity and specific gravity by the Orlando SOPs, by 13 November. Viscosity settings are those in PS-4471: RV spindle 5, 10 rpm, 25 °C, 1 min. Results must be inside PS-4471 for 4471-A. Combine tubes if the vessel needs more sample.

**Microbial method suitability.** Orlando Microbiology shows that MB-SOP-005 and MB-SOP-006 recover the test organisms in the presence of 4471-A, using SM6083 tubes 17 and 18. The lotion contains phenoxyethanol and caprylyl glycol, so neutralization has to be shown. Limits are those of USP \<61\> (counts within a factor of 2 of the control) and USP \<62\> (S. aureus and P. aeruginosa detected). Start the week of 26 October. It must be complete before any Daily lot is tested for release, and is reported in MTR-2026-07 or, if later, in an addendum.

#### 13. Schedule

| **Date**       | **Step**                                                                  | **Who**           |
|----------------|---------------------------------------------------------------------------|-------------------|
| Fri 16 Oct     | Protocol issued for signature                                             | Lawson            |
| Mon 19 Oct     | Standards, filters and loggers leave Orlando. WS-26-02 leaves Gainesville | Lawson; Owens     |
| Wed 21 Oct     | Signatures wanted. Tubes packed at Prairie Rim; arrive Thu 22 Oct         | All; Owens        |
| 21 and 22 Oct  | Q114-1, Q114-2, filter test                                               | Williams, Herrera |
| **Mon 26 Oct** | **Last day for all signatures.** Microbial suitability starts             | All; Microbiology |
| 27 and 28 Oct  | Q127-1, Q127-2, range extension                                           | Williams, Herrera |
| Fri 30 Oct     | Stage 1 memo approved and sent to Prairie Rim                             | Lawson, Little    |
| 3 to 5 Nov     | Prairie Rim runs                                                          | Owens             |
| Mon 9 Nov      | Closing shipment leaves Prairie Rim                                       | Owens             |
| 9 to 16 Nov    | Orlando runs (plant closed Wed 11 Nov). Reserve 13, 17, 18 Nov            | Williams, Herrera |
| Thu 12 Nov     | Prairie Rim data package signed and with QA                               | Abebe             |
| Fri 13 Nov     | Prairie Rim closes                                                        | \-                |
| Fri 20 Nov     | Report draft to QC, QA and the sending-laboratory signatory               | Lawson            |
| **Wed 25 Nov** | **Report signed, and transfer accepted in writing by Saltmarsh**          | All               |

… (the rest is in the original file)
