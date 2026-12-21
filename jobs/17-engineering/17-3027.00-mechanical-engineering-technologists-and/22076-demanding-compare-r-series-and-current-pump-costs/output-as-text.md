# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R-series\_cost\_study.xlsx

[Open the file](output/R-series_cost_study.xlsx) · Excel workbook, 193 KB

**Sheet: Summary**

| R-series cost study: results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Regular 2027 production, Cells 1 and 2, Grade 2 labor, standard lots, 2027 planning rates. Every number here is a live link. |   |   |   |   |   |   |   |   |   |   |
| Model | Current, \$/pump | R-series, \$/pump | Difference, \$/pump | Difference, % | Low end | High end (95%) | Limit | Section 5 rule | Recommendation | First R-series month, 2027 |
| BP500 | 8.8226 | 9.5035 | 0.681 | 0.0772 | 0.0562 | 0.0981 | 0.02 | Fails | Stay on current | - |
| BP800 | 10.6056 | 10.4562 | -0.1495 | -0.0141 | -0.0315 | 0.0033 | 0.02 | Passes | Convert | January |
| BP1100 | 12.7181 | 12.4378 | -0.2803 | -0.022 | -0.0384 | -0.0057 | 0.02 | Passes | Convert | July |
| BP1500 | 18.3764 | 18.6149 | 0.2385 | 0.013 | -0.0021 | 0.028 | 0.02 | Not shown | Stay on current; run 8 trial lots | - |
| BP2000 | 24.9148 | 24.5566 | -0.3583 | -0.0144 | -0.0281 | -0.0007 | 0.02 | Passes | Convert | February |
| BP3700 | 49.3979 | 48.1861 | -1.2118 | -0.0245 | -0.0346 | -0.0144 | 0.02 | Passes | Convert | February |
| All six, 2027 volume | 14.3383 | 14.3897 | 0.0514 | 0.0036 |   |   |   |   |   |   |
| Patrick's summary | 20.7772 | 23.5104 | 2.7332 | 0.1315 | Steps between the two are on the Walk sheet. |   |   |   |   |   |
| Where the list leaves the plant |   |   |   |   |   |   |   |   |   |   |
| Virgin resin cut, t/yr | 44.4053 | Goal 42.0 |   |   |   |   |   |   |   |   |
| Margin over the goal, t/yr | 2.4053 |   |   |   |   |   |   |   |   |   |
| P-12 spare hours in 2027 | 38.4197 |   |   |   |   |   |   |   |   |   |
| P-12 spare hours in 2028, full year | -62.0702 | Negative = short; see options on Press |   |   |   |   |   |   |   |   |
| Full-year cost change, \$ | -70761.4 | Negative = saving |   |   |   |   |   |   |   |   |
| One-time learning cost, \$ | 21112.4 |   |   |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |   |   |
| Inputs | Rates, parts, press plan, standards and the what-if switches |   |   |   |   |   |   |   |   |   |
| Orders | One line per work order, from the raw sheets |   |   |   |   |   |   |   |   |   |
| Patrick | His table rebuilt; all 12 totals match |   |   |   |   |   |   |   |   |   |
| Labor | Learning and R-series effect on hours |   |   |   |   |   |   |   |   |   |
| Lots | R65 lot results and MRB repair figures |   |   |   |   |   |   |   |   |   |
| Cost | The cost model, ranges and verdicts |   |   |   |   |   |   |   |   |   |
| Walk, WalkDetail | Step by step from 13.2 percent |   |   |   |   |   |   |   |   |   |
| Press | Press hours, schedule, savings |   |   |   |   |   |   |   |   |   |
| Virgin | Tonnage against the 42 t goal |   |   |   |   |   |   |   |   |   |
| NotConverted | BP1500 trial plan; why BP500 fails |   |   |   |   |   |   |   |   |   |
| Scenarios, StatsNotes | Pasted what-if results, and how the Python work was done |   |   |   |   |   |   |   |   |   |
| raw\_... | Source records as received |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and switches |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue on yellow = typed in from the source named in the last column. Change these and every sheet follows. |   |   |   |   |   |   |   |   |
| Rate or assumption | Value | Unit | Source |   |   |   |   |   |
| Assembler, Grade 2 | 29.6 | \$/hr | 2027 planning rates |   |   |   |   |   |
| Assembler, Grade 3 | 33.4 | \$/hr | 2027 planning rates |   |   |   |   |   |
| Fringe | 0.32 | of wage | 2027 planning rates |   |   |   |   |   |
| Assembly burden, variable | 4.85 | \$/labor hr | 2027 planning rates |   |   |   |   |   |
| Assembly burden, fixed | 36.2 | \$/labor hr | 2027 planning rates; budget does not move with the design |   |   |   |   |   |
| Virgin ABS pellets (Type 1) | 2.58 | \$/kg | 2027 contract, quarterly index |   |   |   |   |   |
| ABS-R65 compound (Type 3) | 2.04 | \$/kg | 2027 quote, firm 12 months |   |   |   |   |   |
| Grinding own virgin scrap for reuse | 0.12 | \$/kg | 2027 planning rates |   |   |   |   |   |
| Sale of surplus virgin regrind | 0.35 | \$/kg | 2027 planning rates |   |   |   |   |   |
| Sale of R65 runners and rejects | 0.18 | \$/kg | 2027 planning rates |   |   |   |   |   |
| Gasket kit for leak rework | 0.42 | each | 2027 planning rates |   |   |   |   |   |
| Regrind limit, Type 1 | 0.2 | of shot weight | MS-114 rev F, 4.1 (R65: none allowed, 4.2) |   |   |   |   |   |
| Virgin share of R65 | 0.35 | by weight | MS-114 rev F, section 2 |   |   |   |   |   |
| Start-up scrap sets per run, virgin ABS | 20 | sets | Press plan note (pilot average 19.5) |   |   |   |   |   |
| Start-up scrap sets per run, R65 | 36 | sets | Press plan note (pilot average 35.5) |   |   |   |   |   |
| Assembly set-up per work order | 1.5 | labor hr | IE sheet 26-31 (pilot average 1.5) |   |   |   |   |   |
| Minor-stop factor on press cycle | 1.045 | x | Press plan (pilot average 1.046) |   |   |   |   |   |
| Conversion limit over current cost | 0.02 |   | PP-26-014 section 5 |   |   |   |   |   |
| Confidence (one-sided) | 0.95 |   | PP-26-014 section 5 |   |   |   |   |   |
| Published virgin resin goal | 42 | t/yr | Sustainability report 2025, p. 14 |   |   |   |   |   |
| Switch (what-if) | Setting |   | What it does |   |   |   |   |   |
| R65 lot 0419 in the lot averages | 1 | 1 = in, 0 = out | Base case 1. 0 drops it from reject and leak averages only; labor orders stay. |   |   |   |   |   |
| Heater-band run MR-26476 set aside | 1 | 1 = aside, 0 = left in | Base case 1 (documented equipment fault, WR 26-0881) |   |   |   |   |   |
| Credit R-series for Cell 4 leak rate | 0 | 1 = yes, 0 = no | Base case 0. Cell 4 also leaked more on current pumps; 1 takes that gap off the R-series rate. |   |   |   |   |   |
| Pumps to finish learning the gasket joint | 3750 | R-series pumps | Best-fitting value from the search described in StatsNotes |   |   |   |   |   |
| Press | Variable \$/hr | Fixed \$/hr | Set-up hr per run | Hours left for BP pumps |   |   |   |   |
| P-08 | 23.5 | 38 | 1.5 | 2150 |   |   |   |   |
| P-12 | 33 | 56 | 2 | 3750 |   |   |   |   |
| P-15 | 47.5 | 81 | 2.5 | 760 |   |   |   |   |
| By model | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | Source |
| 2027 pumps | pumps | 118000 | 96000 | 84000 | 46000 | 41000 | 15000 | Press plan |
| Standard lot | pumps | 2000 | 1600 | 1500 | 900 | 800 | 400 | Press plan |
| Press |   | P-08 | P-08 | P-12 | P-12 | P-12 | P-15 | Press plan |
| Housing sets per cycle | sets | 2 | 2 | 1 | 1 | 1 | 1 | Press plan |
| Cycle, current | s | 46 | 50 | 52 | 64 | 70 | 98 | Press plan |
| Cycle, R-series | s | 50 | 55 | 59 | 69 | 76 | 107 | Press plan |
| Parts weight per set, current | g | 148 | 196 | 248 | 402 | 531 | 1065 | Press plan |
| Parts weight per set, R-series | g | 157 | 206 | 259 | 421 | 553 | 1102 | Press plan |
| Runner per set | g | 41 | 44 | 36 | 48 | 58 | 92 | Press plan |
| Motor (both) | \$ | 1.74 | 2.46 | 3.21 | 6.05 | 9.48 | 21.85 | Purchased parts |
| Impeller (both) | \$ | 0.21 | 0.26 | 0.31 | 0.42 | 0.55 | 1.1 | Purchased parts |
| Shaft seal (both) | \$ | 0.19 | 0.19 | 0.24 | 0.31 | 0.36 | 0.62 | Purchased parts |
| Cable (both) | \$ | 0.48 | 0.52 | 0.61 | 0.98 | 1.35 | 2.42 | Purchased parts |
| Strainer clip (both) | \$ | 0.08 | 0.08 | 0.11 | 0.11 | 0.16 | 0.24 | Purchased parts |
| Carton, label, instructions (both) | \$ | 0.32 | 0.36 | 0.41 | 0.52 | 0.66 | 1.12 | Purchased parts |
| Solvent cement (current) | \$ | 0.055 | 0.065 | 0.075 | 0.105 | 0.13 | 0.215 | Purchased parts |
| Primer wipe, tip (current) | \$ | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.06 | Purchased parts |
| Gasket (R-series) | \$ | 0.105 | 0.115 | 0.13 | 0.165 | 0.195 | 0.31 | Purchased parts |
| Screws (R-series) | \$ | 0.112 | 0.112 | 0.112 | 0.168 | 0.132 | 0.176 | Purchased parts |
| Parts per pump, current | \$ | 3.105 | 3.965 | 4.995 | 8.535 | 12.73 | 27.625 | Sum |
| Parts per pump, R-series | \$ | 3.237 | 4.097 | 5.132 | 8.723 | 12.887 | 27.836 | Sum |
| Assembly standard, current | hr/pump | 0.106 | 0.1185 | 0.131 | 0.162 | 0.198 | 0.332 | IE sheet 26-31 |
| Assembly standard, R-series | hr/pump | 0.113 | 0.11 | 0.122 | 0.165 | 0.1935 | 0.326 | IE sheet 26-31 |
| of which gasket joint | hr/pump | 0.0375 | 0.029 | 0.034 | 0.0595 | 0.063 | 0.11 | IE sheet 26-31 |
| Press rate, variable | \$/hr | 23.5 | 23.5 | 33 | 33 | 33 | 47.5 | Looked up |
| Press rate, fixed | \$/hr | 38 | 38 | 56 | 56 | 56 | 81 | Looked up |
| Press set-up per run | hr | 1.5 | 1.5 | 2 | 2 | 2 | 2.5 | Looked up |

… (2 more rows in the original file)

**Sheet: Orders**

| One line per work order, built from the raw sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sorted by first labor ticket, so the running count of R-series pumps is in the order the team built them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work order | Item | Model | R-series? (1=yes) | Cell | Group | Pumps built | Assembly set-up hr | Assembly run hr | Resin lot | Sets started | Start-up rejects | Running rejects | Press set-up hr | Press run hr | Passed first test |
| WO-46131 | BP1500 | BP1500 | 0 | 2 | Current, Cells 1-2 | 900 | 1.5 | 155.25 | V-2210 | 942 | 19 | 23 | 2 | 17.54 | 871 |
| WO-46142 | BP2000R | BP2000 | 1 | 4 | R-series | 160 | 1.25 | 60.5 | R65-0402 | 197 | 33 | 4 | 2 | 4.29 | 155 |
| WO-46153 | BP800 | BP800 | 0 | 2 | Current, Cells 1-2 | 1600 | 1.5 | 197.25 | V-2210 | 1674 | 20 | 54 | 1.25 | 12.08 | 1565 |
| WO-46161 | BP2000 | BP2000 | 0 | 2 | Current, Cells 1-2 | 800 | 1.5 | 165.25 | V-2210 | 834 | 19 | 15 | 2 | 17.04 | 777 |
| WO-46171 | BP500 | BP500 | 0 | 1 | Current, Cells 1-2 | 2200 | 1.75 | 243.25 | V-2210 | 2278 | 18 | 60 | 1.75 | 14.96 | 2156 |
| WO-46176 | BP2000R | BP2000 | 1 | 4 | R-series | 180 | 1.5 | 53.75 | R65-0402 | 224 | 34 | 10 | 2.5 | 4.9 | 168 |
| WO-46179 | BP1100 | BP1100 | 0 | 2 | Current, Cells 1-2 | 1650 | 1.5 | 228 | V-2210 | 1722 | 19 | 53 | 1.5 | 25.6 | 1614 |
| WO-46184 | BP2000 | BP2000 | 0 | 4 | Current, Cell 4 | 180 | 1.5 | 33.75 | V-2210 | 207 | 23 | 4 | 2.25 | 4.21 | 170 |
| WO-46189 | BP3700 | BP3700 | 0 | 1 | Current, Cells 1-2 | 360 | 1.5 | 124.25 | V-2211 | 389 | 21 | 8 | 2.5 | 11.21 | 349 |
| WO-46197 | BP800 | BP800 | 0 | 2 | Current, Cells 1-2 | 1760 | 1.75 | 224.5 | V-2211 | 1836 | 23 | 53 | 1.5 | 13.14 | 1711 |
| WO-46204 | BP2000R | BP2000 | 1 | 4 | R-series | 200 | 1.5 | 54 | R65-0402 | 249 | 38 | 11 | 2 | 5.57 | 191 |
| WO-46212 | BP1100 | BP1100 | 0 | 2 | Current, Cells 1-2 | 1500 | 1.5 | 206 | V-2211 | 1556 | 18 | 38 | 2.25 | 23.98 | 1460 |
| WO-46223 | BP500 | BP500 | 0 | 1 | Current, Cells 1-2 | 2000 | 1.75 | 219.5 | V-2211 | 2069 | 17 | 52 | 1.25 | 13.96 | 1968 |
| WO-46227 | BP1500 | BP1500 | 0 | 1 | Current, Cells 1-2 | 900 | 1.25 | 155.5 | V-2211 | 939 | 17 | 22 | 1.75 | 17.47 | 880 |
| WO-46234 | BP1100R | BP1100 | 1 | 4 | R-series | 260 | 2 | 42.25 | R65-0402 | 307 | 35 | 12 | 2 | 5.25 | 245 |
| WO-46241 | BP2000 | BP2000 | 0 | 2 | Current, Cells 1-2 | 880 | 1.25 | 182 | V-2211 | 921 | 21 | 20 | 1.75 | 18.65 | 845 |
| WO-46250 | BP3700 | BP3700 | 0 | 1 | Current, Cells 1-2 | 400 | 1.5 | 138 | V-2211 | 428 | 18 | 10 | 2 | 12 | 387 |
| WO-46254 | BP1100R | BP1100 | 1 | 4 | R-series | 280 | 1.25 | 42 | R65-0411 | 324 | 36 | 8 | 2 | 5.64 | 267 |
| WO-46261 | BP1100 | BP1100 | 0 | 2 | Current, Cells 1-2 | 1350 | 1.5 | 183 | V-2211 | 1405 | 18 | 37 | 2.5 | 21.28 | 1304 |
| WO-46268 | BP800R | BP800 | 1 | 4 | R-series | 280 | 1.5 | 36.5 | R65-0411 | 328 | 36 | 12 | 1.5 | 2.67 | 262 |
| WO-46271 | BP1500 | BP1500 | 0 | 1 | Current, Cells 1-2 | 810 | 1.25 | 139.75 | V-2212 | 847 | 18 | 19 | 2 | 15.83 | 793 |
| WO-46291 | BP800 | BP800 | 0 | 2 | Current, Cells 1-2 | 1600 | 1.75 | 202.5 | V-2212 | 1650 | 19 | 31 | 1.5 | 11.87 | 1563 |
| WO-46281 | BP500 | BP500 | 0 | 2 | Current, Cells 1-2 | 1800 | 1.5 | 206.25 | V-2212 | 1857 | 17 | 40 | 1.5 | 12.54 | 1761 |
| WO-46296 | BP800 | BP800 | 0 | 4 | Current, Cell 4 | 300 | 1.5 | 34.25 | V-2212 | 325 | 17 | 8 | 1.5 | 2.36 | 289 |
| WO-46299 | BP500 | BP500 | 0 | 2 | Current, Cells 1-2 | 1800 | 1.5 | 195 | V-2212 | 1872 | 17 | 55 | 1.25 | 12.62 | 1750 |
| WO-46314 | BP800 | BP800 | 0 | 2 | Current, Cells 1-2 | 1600 | 1.5 | 210 | V-2212 | 1650 | 23 | 27 | 1.25 | 12 | 1555 |
| WO-46310 | BP2000 | BP2000 | 0 | 1 | Current, Cells 1-2 | 800 | 1.5 | 174.25 | V-2212 | 847 | 19 | 28 | 1.75 | 17.21 | 788 |
| WO-46317 | BP3700 | BP3700 | 0 | 2 | Current, Cells 1-2 | 400 | 1.25 | 144.75 | V-2212 | 437 | 23 | 14 | 2.5 | 12.7 | 387 |
| WO-46327 | BP800R | BP800 | 1 | 4 | R-series | 300 | 1.5 | 37 | R65-0411 | 349 | 35 | 14 | 1.75 | 2.76 | 289 |
| WO-46334 | BP2000 | BP2000 | 0 | 2 | Current, Cells 1-2 | 880 | 1.75 | 181.5 | V-2212 | 919 | 21 | 18 | 2 | 18.68 | 848 |
| WO-46345 | BP1100R | BP1100 | 1 | 4 | R-series | 280 | 1.75 | 37.75 | R65-0411 | 324 | 34 | 10 | 2 | 5.68 | 270 |
| WO-46355 | BP1100 | BP1100 | 0 | 1 | Current, Cells 1-2 | 1500 | 1.75 | 215.25 | V-2213 | 1567 | 20 | 47 | 2 | 23.85 | 1442 |
| WO-46363 | BP800R | BP800 | 1 | 4 | R-series | 320 | 1.5 | 39.25 | R65-0419 | 415 | 39 | 56 | 1.75 | 3.34 | 275 |
| WO-46374 | BP500 | BP500 | 0 | 1 | Current, Cells 1-2 | 2200 | 1.5 | 240.5 | V-2213 | 2269 | 18 | 51 | 1.5 | 14.84 | 2167 |
| WO-46384 | BP1500 | BP1500 | 0 | 2 | Current, Cells 1-2 | 900 | 1.5 | 151 | V-2213 | 938 | 20 | 18 | 1.75 | 17.36 | 873 |
| WO-46395 | BP800 | BP800 | 0 | 1 | Current, Cells 1-2 | 1600 | 1.75 | 213.25 | V-2213 | 1659 | 21 | 38 | 1.5 | 11.95 | 1540 |
| WO-46416 | BP3700 | BP3700 | 0 | 1 | Current, Cells 1-2 | 400 | 1.25 | 138 | V-2213 | 427 | 17 | 10 | 2.5 | 12.23 | 388 |
| WO-46406 | BP1100 | BP1100 | 0 | 1 | Current, Cells 1-2 | 1500 | 1.5 | 205.25 | V-2213 | 1542 | 22 | 20 | 2.25 | 23.86 | 1458 |
| WO-46419 | BP1500R | BP1500 | 1 | 4 | R-series | 240 | 1.75 | 41 | R65-0419 | 301 | 33 | 28 | 2 | 6.05 | 217 |
| WO-46423 | BP1500 | BP1500 | 0 | 1 | Current, Cells 1-2 | 810 | 1.5 | 142 | V-2213 | 837 | 18 | 9 | 2.25 | 15.54 | 786 |
| WO-46429 | BP1500R | BP1500 | 1 | 4 | R-series | 240 | 1.5 | 40.75 | R65-0419 | 315 | 35 | 40 | 1.75 | 6.29 | 217 |
| WO-46434 | BP2000 | BP2000 | 0 | 1 | Current, Cells 1-2 | 800 | 1.25 | 170.5 | V-2214 | 825 | 17 | 8 | 2 | 17.13 | 775 |
| WO-46443 | BP800 | BP800 | 0 | 2 | Current, Cells 1-2 | 1600 | 1.5 | 203.25 | V-2214 | 1656 | 17 | 39 | 1.5 | 11.93 | 1566 |
| WO-46448 | BP1500 | BP1500 | 0 | 4 | Current, Cell 4 | 220 | 1.5 | 34.25 | V-2214 | 249 | 21 | 8 | 1.75 | 4.71 | 210 |
| WO-46452 | BP500 | BP500 | 0 | 1 | Current, Cells 1-2 | 2000 | 1.25 | 223.5 | V-2214 | 2068 | 17 | 51 | 1.5 | 14.17 | 1952 |
| WO-46463 | BP500 | BP500 | 0 | 1 | Current, Cells 1-2 | 2000 | 1.25 | 235.25 | V-2214 | 2072 | 17 | 55 | 1.25 | 14.02 | 1979 |
| WO-46469 | BP3700R | BP3700 | 1 | 4 | R-series | 120 | 1.25 | 40.25 | R65-0419 | 176 | 36 | 20 | 2.25 | 5.48 | 106 |
| WO-46475 | BP800 | BP800 | 0 | 1 | Current, Cells 1-2 | 1600 | 1.25 | 206.5 | V-2214 | 1671 | 20 | 51 | 1.5 | 12.21 | 1562 |
| WO-46479 | BP1100 | BP1100 | 0 | 1 | Current, Cells 1-2 | 1500 | 1.5 | 209 | V-2214 | 1548 | 19 | 29 | 2 | 23.52 | 1466 |
| WO-46483 | BP1500 | BP1500 | 0 | 1 | Current, Cells 1-2 | 900 | 1.25 | 155.5 | V-2215 | 948 | 20 | 28 | 2 | 17.71 | 881 |
| WO-46486 | BP800R | BP800 | 1 | 4 | R-series | 300 | 1.75 | 34.5 | R65-0427 | 346 | 37 | 9 | 1.75 | 2.8 | 288 |
| WO-46495 | BP3700 | BP3700 | 0 | 1 | Current, Cells 1-2 | 400 | 1.25 | 144.75 | V-2215 | 429 | 20 | 9 | 2.75 | 12.25 | 385 |
| WO-46502 | BP1100 | BP1100 | 0 | 2 | Current, Cells 1-2 | 1500 | 1.25 | 206.5 | V-2215 | 1562 | 21 | 41 | 1.5 | 23.48 | 1457 |
| WO-46517 | BP2000R | BP2000 | 1 | 4 | R-series | 220 | 1.25 | 42.5 | R65-0427 | 267 | 33 | 14 | 2 | 5.85 | 213 |
| WO-46510 | BP2000 | BP2000 | 0 | 2 | Current, Cells 1-2 | 800 | 1.25 | 169.25 | V-2215 | 853 | 23 | 30 | 1.75 | 17.4 | 782 |
| WO-46528 | BP800 | BP800 | 0 | 1 | Current, Cells 1-2 | 1600 | 1.5 | 204.5 | V-2215 | 1642 | 20 | 22 | 1 | 11.94 | 1554 |
| WO-46533 | BP500 | BP500 | 0 | 2 | Current, Cells 1-2 | 2000 | 1.25 | 226 | V-2215 | 2067 | 18 | 49 | 1.75 | 13.77 | 1963 |

… (44 more rows and more columns in the original file)

**Sheet: Patrick**

| Patrick's summary of August 3, rebuilt from the raw records |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same basis as his PDF: fixed burden in, MRB holds as scrap, Grade 3 wage for Cell 4, pilot lot sizes, no scrap credit. |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Orders | Pumps to stock | Material | Machine | Labor | Purchased parts | Total \$/pump | Patrick's PDF | Check |
| BP500 | Current | 13 | 25485 | 0.5141 | 0.4813 | 9.2257 | 3.1677 | 13.3889 | 13.39 | matches |
| BP500 | R-series | 4 | 1471 | 0.4811 | 0.801 | 10.2154 | 3.3888 | 14.8864 | 14.89 | matches |
| BP800 | Current | 13 | 20435 | 0.659 | 0.5293 | 10.5862 | 4.0669 | 15.8414 | 15.84 | matches |
| BP800 | R-series | 5 | 1414 | 0.655 | 0.9799 | 11.5003 | 4.4041 | 17.5393 | 17.54 | matches |
| BP1100 | Current | 12 | 17370 | 0.7807 | 1.5559 | 11.5778 | 5.133 | 19.0475 | 19.05 | matches |
| BP1100 | R-series | 5 | 1356 | 0.7332 | 2.5361 | 12.62 | 5.3742 | 21.2635 | 21.26 | matches |
| BP1500 | Current | 11 | 9370 | 1.2469 | 1.9816 | 14.2244 | 8.7718 | 26.2247 | 26.22 | matches |
| BP1500 | R-series | 3 | 661 | 1.3041 | 3.152 | 16.1324 | 9.5016 | 30.0902 | 30.09 | matches |
| BP2000 | Current | 11 | 8690 | 1.6623 | 2.1934 | 17.4189 | 13.1255 | 34.4001 | 34.4 | matches |
| BP2000 | R-series | 5 | 937 | 1.6029 | 3.56 | 23.4879 | 13.4784 | 42.1293 | 42.13 | matches |
| BP3700 | Current | 9 | 3478 | 3.3103 | 4.9146 | 29.4122 | 28.594 | 66.2312 | 66.23 | matches |
| BP3700 | R-series | 4 | 515 | 3.481 | 8.1966 | 29.6743 | 29.7278 | 71.0796 | 71.08 | matches |
| All models at 2027 volume |   | Current | R-series | Difference \$ | Difference % |   |   |   |   |   |
| \$ per pump |   | 20.7772 | 23.5104 | 2.7332 | 0.1315 |   |   |   |   |   |

**Sheet: Labor**

| Labor: how the R-series compares once the team had learned the gasket joint |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Regression on LN(run hours per pump), one row per work order. Live LINEST; nothing pasted except the 3,750 on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each model has its own current-design level and its own R-series effect. Cell 4 pace is measured on the six current-design orders that team built. Learning = LN(3,750 / R-series pumps built so far), zero after that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fit results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term | Coefficient | Std error | As a ratio |   | Reading |   |   |   |   |   |   |   |   |   |   |
| Current level, BP500 | -2.1901 | 0.006 | 0.1119 |   |   |   |   |   |   |   |   |   |   |   |   |
| Current level, BP800 | -2.0592 | 0.006 | 0.1276 |   |   |   |   |   |   |   |   |   |   |   |   |
| Current level, BP1100 | -1.9654 | 0.0062 | 0.1401 |   |   |   |   |   |   |   |   |   |   |   |   |
| Current level, BP1500 | -1.7667 | 0.0065 | 0.1709 |   |   |   |   |   |   |   |   |   |   |   |   |
| Current level, BP2000 | -1.5665 | 0.0065 | 0.2088 |   |   |   |   |   |   |   |   |   |   |   |   |
| Current level, BP3700 | -1.0441 | 0.0071 | 0.352 |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP500 | 0.0773 | 0.0155 | 1.0803 |   | R-series hours as a share of current hours, same team, after learning |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP800 | -0.0651 | 0.015 | 0.9369 |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP1100 | -0.0792 | 0.0154 | 0.9238 |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP1500 | 0.019 | 0.0169 | 1.0192 |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP2000 | -0.0212 | 0.018 | 0.9791 |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series effect, BP3700 | -0.0283 | 0.0158 | 0.9721 |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell 4 pace | -0.088 | 0.0095 | 0.9157 |   | Cell 4 team works at this share of the regular cells' hours |   |   |   |   |   |   |   |   |   |   |
| Learning | 0.1763 | 0.0058 | 0.885 |   | Learning rate: hours fall to this share each time output doubles, until 3,750 |   |   |   |   |   |   |   |   |   |   |
| LINEST lists its terms in reverse order, which is why the column index counts down. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual scatter, order to order | 0.0224 |   |   |   | about 2 percent from one work order to the next |   |   |   |   |   |   |   |   |   |   |
| Degrees of freedom | 87 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual sum of squares | 0.0435 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check against the IE standards (sheet 26-31) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R-series hours / current hours |   | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 |   |   |   |   |   |   |   |   |
| Pilot, after learning |   | 1.0803 | 0.9369 | 0.9238 | 1.0192 | 0.9791 | 0.9721 |   |   |   |   |   |   |   |   |
| IE standards |   | 1.066 | 0.9283 | 0.9313 | 1.0185 | 0.9773 | 0.9819 |   |   |   |   |   |   |   |   |
| Work order | Item | Run hr/pump | LN(hr/pump) | Current level, BP500 | Current level, BP800 | Current level, BP1100 | Current level, BP1500 | Current level, BP2000 | Current level, BP3700 | R-series effect, BP500 | R-series effect, BP800 | R-series effect, BP1100 | R-series effect, BP1500 | R-series effect, BP2000 | R-series effect, BP3700 |
| WO-46131 | BP1500 | 0.1725 | -1.7574 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46142 | BP2000R | 0.3781 | -0.9725 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| WO-46153 | BP800 | 0.1233 | -2.0933 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46161 | BP2000 | 0.2066 | -1.5772 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46171 | BP500 | 0.1106 | -2.2021 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46176 | BP2000R | 0.2986 | -1.2086 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| WO-46179 | BP1100 | 0.1382 | -1.9792 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46184 | BP2000 | 0.1875 | -1.674 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46189 | BP3700 | 0.3451 | -1.0638 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46197 | BP800 | 0.1276 | -2.0592 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46204 | BP2000R | 0.27 | -1.3093 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| WO-46212 | BP1100 | 0.1373 | -1.9853 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46223 | BP500 | 0.1098 | -2.2096 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46227 | BP1500 | 0.1728 | -1.7557 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46234 | BP1100R | 0.1625 | -1.8171 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| WO-46241 | BP2000 | 0.2068 | -1.5759 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46250 | BP3700 | 0.345 | -1.0642 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46254 | BP1100R | 0.15 | -1.8971 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| WO-46261 | BP1100 | 0.1356 | -1.9984 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46268 | BP800R | 0.1304 | -2.0375 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| WO-46271 | BP1500 | 0.1725 | -1.7572 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46291 | BP800 | 0.1266 | -2.067 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46281 | BP500 | 0.1146 | -2.1665 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46296 | BP800 | 0.1142 | -2.1701 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46299 | BP500 | 0.1083 | -2.2225 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46314 | BP800 | 0.1313 | -2.0307 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46310 | BP2000 | 0.2178 | -1.5241 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46317 | BP3700 | 0.3619 | -1.0165 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46327 | BP800R | 0.1233 | -2.0929 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| WO-46334 | BP2000 | 0.2062 | -1.5787 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| WO-46345 | BP1100R | 0.1348 | -2.0038 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| WO-46355 | BP1100 | 0.1435 | -1.9414 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (69 more rows and more columns in the original file)

**Sheet: Lots**

| R65 resin lots: molding rejects and leak failures |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each lot counts once: all six are 1,000 kg. Lot 0419 is in unless the switch on Inputs says otherwise. |   |   |   |   |   |   |   |   |   |   |
| R65 lot | Orders | Pumps built | Running rejects | Leak failures | Rejects per good set | Leak rate | In the average? | Melt flow, g/10 min | Izod, kJ/m2 | Ash, % |
| R65-0402 | 4 | 800 | 37 | 41 | 0.0462 | 0.0512 | 1 | 16.4 | 14.9 | 0.62 |
| R65-0411 | 4 | 1140 | 44 | 52 | 0.0386 | 0.0456 | 1 | 15.1 | 14.2 | 0.71 |
| R65-0419 | 5 | 1060 | 166 | 121 | 0.1566 | 0.1142 | 1 | 12.4 | 13.1 | 0.88 |
| R65-0427 | 5 | 1320 | 67 | 57 | 0.0508 | 0.0432 | 1 | 16.9 | 15.3 | 0.58 |
| R65-0508 | 4 | 1140 | 48 | 60 | 0.0421 | 0.0526 | 1 | 14.8 | 14 | 0.74 |
| R65-0522 | 4 | 1270 | 48 | 45 | 0.0378 | 0.0354 | 1 | 15.7 | 14.6 | 0.66 |
| Average of lots |   |   |   |   | 0.062 | 0.057 | 6 |   |   |   |
| MRB results, all R-series leak failures |   |   |   |   |   |   |   |   |   |   |
| Pumps held | 376 |   |   |   |   |   |   |   |   |   |
| Repaired and released | 349 |   |   |   |   |   |   |   |   |   |
| Scrapped after retest | 27 |   |   |   |   |   |   |   |   |   |
| Share of held pumps scrapped | 0.0718 |   |   |   |   |   |   |   |   |   |
| Gasket kits per held pump | 1.0399 |   |   |   |   |   |   |   |   |   |
| Rework labor hr per held pump | 0.0884 |   |   |   |   |   |   |   |   |   |
| Rework cost per held pump, 2027 Grade 2 | 4.3208 |   |   |   |   |   |   |   |   |   |
| Leak rate on current pumps |   |   |   |   |   |   |   |   |   |   |
| Cells 1 and 2 | 0.025 |   |   |   |   |   |   |   |   |   |
| Cell 4 | 0.0392 | Cell 4 leaked more on current pumps too. Base case gives the R-series no credit for that, which leans against converting. |   |   |   |   |   |   |   |   |
| Leak rate used for the R-series | 0.057 |   |   |   |   |   |   |   |   |   |
| Why 0419 stays in: PP-26-014 section 6 lets a run be set aside only for an equipment fault unrelated to the design or its material. 0419 is the material, it passed MS-114, and the dryer, heats and check ring were ruled out (J. Taylor, 07/30/2026). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Regular 2027 production cost per good pump |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cells 1 and 2, Grade 2 labor, standard lots, 2027 planning rates. Only costs that move with the design; fixed burden is a memo at the bottom. |   |   |   |   |   |   |   |   |
| Current design, one standard lot | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | Notes |
| Run labor | hr/pump | 0.1121 | 0.1279 | 0.1396 | 0.1711 | 0.2092 | 0.351 | Actual, Cells 1 and 2 |
| Running molding rejects | per good set | 0.0243 | 0.0251 | 0.0237 | 0.0223 | 0.0227 | 0.0231 | Actual; BP2000 heater-band run set aside |
| Leak failures | of built | 0.0198 | 0.025 | 0.0269 | 0.027 | 0.0301 | 0.0339 | Actual; scrapped complete |
| Sets started | sets/lot | 2068.54 | 1660.23 | 1555.55 | 940.093 | 838.137 | 429.222 |   |
| Press hours | hr/lot | 15.3104 | 13.5482 | 25.4801 | 19.4648 | 19.0305 | 14.7102 |   |
| Assembly hours | hr/lot | 225.75 | 206.08 | 210.891 | 155.449 | 168.821 | 141.917 |   |
| Good pumps | per lot | 1960.38 | 1559.92 | 1459.66 | 875.701 | 775.893 | 386.444 |   |
| Scrap available to regrind | kg/lot | 94.9538 | 84.855 | 69.7751 | 61.2421 | 68.8628 | 70.6101 | Runners and molding rejects |
| Regrind reused | kg/lot | 78.1908 | 79.691 | 69.7751 | 61.2421 | 68.8628 | 70.6101 | Capped at 20% of shot weight; assumes the plant reuses all it may |
| Virgin pellets bought | kg/lot | 312.763 | 318.764 | 372 | 361.8 | 424.8 | 426 |   |
| Resin, net of regrind | \$/good pump | 0.4134 | 0.5322 | 0.6633 | 1.0743 | 1.4232 | 2.866 |   |
| Press, variable | \$/good pump | 0.1835 | 0.2041 | 0.5761 | 0.7335 | 0.8094 | 1.8081 |   |
| Assembly labor | \$/good pump | 5.0579 | 5.8025 | 6.3458 | 7.7967 | 9.5567 | 16.1298 |   |
| Purchased parts | \$/good pump | 3.1677 | 4.0669 | 5.133 | 8.7718 | 13.1255 | 28.594 |   |
| Current design, total | \$/good pump | 8.8226 | 10.6056 | 12.7181 | 18.3764 | 24.9148 | 49.3979 |   |
| R-series, one standard lot | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | Notes |
| Run labor | hr/pump | 0.1211 | 0.1198 | 0.129 | 0.1743 | 0.2048 | 0.3412 | Current hours x R-series effect after learning (Labor) |
| Running molding rejects | per good set | 0.062 | 0.062 | 0.062 | 0.062 | 0.062 | 0.062 | Average of R65 lots |
| Leak failures | of built | 0.057 | 0.057 | 0.057 | 0.057 | 0.057 | 0.057 | Average of R65 lots; repaired |
| Sets started | sets/lot | 2160.04 | 1735.23 | 1629.03 | 991.816 | 885.615 | 460.807 |   |
| Press hours | hr/lot | 17.1753 | 15.3517 | 29.8994 | 21.8653 | 21.5376 | 16.8125 |   |
| Assembly hours | hr/lot | 243.764 | 193.179 | 194.94 | 158.401 | 165.319 | 137.999 | Before rework |
| Good pumps | per lot | 1991.81 | 1593.45 | 1493.86 | 896.313 | 796.723 | 398.361 | First-pass plus repaired |
| Runners and rejects sold | kg/lot | 113.687 | 104.207 | 92.063 | 86.2618 | 98.7104 | 109.404 | No regrind allowed in R65 housings |
| R65 bought | kg/lot | 427.687 | 433.807 | 480.563 | 465.162 | 541.11 | 550.204 |   |
| Resin, net of scrap sale | \$/good pump | 0.4278 | 0.5436 | 0.6452 | 1.0414 | 1.3632 | 2.7681 |   |
| Press, variable | \$/good pump | 0.2026 | 0.2264 | 0.6605 | 0.805 | 0.8921 | 2.0047 |   |
| Assembly labor | \$/good pump | 5.3753 | 5.3248 | 5.7316 | 7.7621 | 9.1138 | 15.2153 |   |
| Purchased parts | \$/good pump | 3.2503 | 4.1139 | 5.1531 | 8.7589 | 12.94 | 27.9505 |   |
| Leak repair | \$/good pump | 0.2475 | 0.2475 | 0.2475 | 0.2475 | 0.2475 | 0.2475 |   |
| R-series, total | \$/good pump | 9.5035 | 10.4562 | 12.4378 | 18.6149 | 24.5566 | 48.1861 |   |
| Difference and confidence | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | Notes |
| R-series minus current | \$/good pump | 0.681 | -0.1495 | -0.2803 | 0.2385 | -0.3583 | -1.2118 |   |
| as % of current | % | 0.0772 | -0.0141 | -0.022 | 0.013 | -0.0144 | -0.0245 |   |
| Std error from labor | \$/pump | 0.0826 | 0.0792 | 0.0874 | 0.1303 | 0.1627 | 0.2373 | Labor regression |
| Cost per point of reject rate | \$ per 100% | 0.541 | 0.6553 | 1.1185 | 1.5396 | 1.8721 | 3.7114 | Helper: one more rejected set |
| Cost per point of leak rate | \$ per 100% | 5.0032 | 5.0717 | 5.214 | 5.6575 | 6.0842 | 7.781 | Helper: one more leak |
| Std error from R65 lots | \$/pump | 0.0686 | 0.0716 | 0.0819 | 0.095 | 0.1063 | 0.1607 | Spread between lots / square root of number of lots |
| Current orders |   | 13 | 13 | 12 | 11 | 11 | 9 |   |
| Std error from current-design scrap | \$/pump | 0.0156 | 0.0141 | 0.0198 | 0.0277 | 0.0611 | 0.0765 | Order-to-order spread in leak scrap |
| Std error, combined | \$/pump | 0.1085 | 0.1077 | 0.1214 | 0.1636 | 0.2037 | 0.2967 |   |
| Degrees of freedom |   | 27.8591 | 23.5942 | 22.4046 | 36.4297 | 49.2599 | 44.4612 | Welch-Satterthwaite |
| t value, one-sided |   | 1.7033 | 1.7139 | 1.7171 | 1.6883 | 1.6766 | 1.6802 |   |
| Low end (95% sure it is above) | % | 0.0562 | -0.0315 | -0.0384 | -0.0021 | -0.0281 | -0.0346 |   |
| High end (95% sure it is below) | % | 0.0981 | 0.0033 | -0.0057 | 0.028 | -0.0007 | -0.0144 | This is the number the protocol tests |
| Section 5 rule |   | Fails | Passes | Passes | Not shown | Passes | Passes | Not shown = the pilot cannot say either way |
| Cost difference at 2027 volume | \$/yr | 80352.6 | -14348.5 | -23547.3 | 10969.3 | -14688.8 | -18176.8 |   |
| Run labor at which the best estimate hits +2.0% | hr/pump | 0.1097 | 0.128 | 0.1411 | 0.1773 | 0.2242 | 0.3911 | Shop-floor check once a team is past 3,750 R-series pumps |
| Best estimate if every R65 lot ran like 0419 | % | 0.1154 | 0.0191 | 0.0097 | 0.0385 | 0.0067 | -0.0084 | Stress test |
| Memo: fixed burden (not part of the decision) | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | Notes |
| Fixed burden spread, current | \$/good pump | 4.4654 | 5.1124 | 6.2077 | 7.6707 | 9.25 | 16.3773 |   |
| Fixed burden spread, R-series | \$/good pump | 4.9413 | 4.9381 | 6.0281 | 7.9469 | 9.2087 | 16.1422 |   |
| Difference with fixed burden in both | % | 0.0871 | -0.0206 | -0.0243 | 0.0198 | -0.0117 | -0.022 | Budget is the same either way, so this is not a real cost |
| High end with fixed burden in both | % | 0.1084 | -0.0029 | -0.0079 | 0.0364 | 0.0041 | -0.01 | Labor error scaled up for the fixed burden; verdicts unchanged |

**Sheet: Walk**

| From 13.2 percent to this study's number |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Per pump, all six models at 2027 volume. Order of steps matters a little to the size of each one; the two ends do not change. |   |   |   |   |   |   |   |
| Step | Change in gap, \$/pump | Gap after step, \$/pump | Current, \$/pump | R-series, \$/pump | Gap, % | Why |   |
| Patrick's summary |   | 2.7332 | 20.7772 | 23.5104 | 0.1315 | As issued August 3 |   |
| Take out fixed burden | -0.8522 | 1.881 | 14.4842 | 16.3651 | 0.1299 | The fixed budgets are set for 2027 and do not move with the design |   |
| Count repaired pumps as good, charge the repair | -0.6274 | 1.2535 | 14.4842 | 15.7377 | 0.0865 | 349 of 376 held pumps were repaired and passed; they are good pumps |   |
| Regular Grade 2 wage instead of Grade 3 | -0.7704 | 0.4831 | 14.4842 | 14.9673 | 0.0334 | Cell 4 was paid Grade 3; Cells 1 and 2 are Grade 2 |   |
| Standard lots instead of 120-400 pumps | -0.4671 | 0.016 | 14.4857 | 14.5017 | 0.0011 | Set-up and barrel clearing are spread over 400-2,000 pumps, not 120-400 |   |
| Team past the learning period | -0.6403 | -0.6243 | 14.4857 | 13.8613 | -0.0431 | None of the team had built the joint before; hours settled after about 3,750 pumps |   |
| Regular cells' pace instead of the volunteer team's | 0.5403 | -0.084 | 14.4857 | 14.4017 | -0.0058 | The volunteers also built current pumps about 8% faster than the regular cells |   |
| Regrind reuse and scrap sales | 0.1317 | 0.0477 | 14.3394 | 14.3871 | 0.0033 | Current design reuses its own scrap; R65 scrap can only be sold cheaply |   |
| Give every R65 lot equal weight | 0.0026 | 0.0503 | 14.3394 | 14.3897 | 0.0035 | BP1500R and BP3700R happened to draw more than their share of lot 0419 |   |
| Set aside the BP2000 heater-band run | 0.0011 | 0.0514 | 14.3383 | 14.3897 | 0.0036 | Documented equipment fault, WR 26-0881 |   |
| This study, all six models | -2.6818 | 0.0514 | 14.3383 | 14.3897 | 0.0036 | Ties to the Cost sheet |   |
| Same walk by model, gap in \$/pump |   | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 |
| Patrick's summary |   | 1.4975 | 1.6979 | 2.216 | 3.8655 | 7.7291 | 4.8484 |
| Take out fixed burden |   | 1.1247 | 1.3126 | 1.4643 | 2.6964 | 4.7524 | 3.4511 |
| Count repaired pumps as good, charge the repair |   | 0.8821 | 0.8452 | 1.0367 | 1.45 | 3.658 | 0.828 |
| Regular Grade 2 wage instead of Grade 3 |   | 0.3049 | 0.2116 | 0.3256 | 0.5714 | 2.3335 | -0.824 |
| Standard lots instead of 120-400 pumps |   | 0.0476 | -0.131 | -0.1875 | 0.0098 | 1.537 | -2.29 |
| Team past the learning period |   | 0.0497 | -0.6248 | -0.9713 | -0.3314 | -1.5016 | -2.4816 |
| Regular cells' pace instead of the volunteer team's |   | 0.4997 | -0.1791 | -0.4934 | 0.3182 | -0.743 | -1.2072 |
| Regrind reuse and scrap sales |   | 0.5913 | -0.0645 | -0.3858 | 0.4692 | -0.5239 | -0.8129 |
| Give every R65 lot equal weight |   | 0.681 | -0.1495 | -0.2803 | 0.2385 | -0.3694 | -1.2118 |
| Set aside the BP2000 heater-band run |   | 0.681 | -0.1495 | -0.2803 | 0.2385 | -0.3583 | -1.2118 |
| Cost sheet |   | 0.681 | -0.1495 | -0.2803 | 0.2385 | -0.3583 | -1.2118 |

**Sheet: WalkDetail**

| Walk from Patrick's number to this study, model by model |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block changes only the shaded columns from the block above it. Cost = sets x shot x resin price - scrap credit + press hr x rate + labor hr x rate + parts + rework, divided by good pumps. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0. Patrick's summary |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Pumps built | Sets started | Press hr | Labor hr | Good pumps | Labor \$/hr | Press \$/hr | Resin \$/set | Scrap credit \$ | Rework \$ | Parts \$/pump | \$ per good pump |
| BP500 | Current | 26000 | 26869 | 199.45 | 2934.5 | 25485 | 80.122 | 61.5 | 0.4876 | 0 | 0 | 3.105 | 13.3889 |
| BP500 | R-series | 1540 | 1752 | 19.16 | 176.5 | 1471 | 85.138 | 61.5 | 0.4039 | 0 | 0 | 3.237 | 14.8864 |
| BP800 | Current | 20960 | 21748 | 175.89 | 2700 | 20435 | 80.122 | 61.5 | 0.6192 | 0 | 0 | 3.965 | 15.8414 |
| BP800 | R-series | 1520 | 1816 | 22.53 | 191 | 1414 | 85.138 | 61.5 | 0.51 | 0 | 0 | 4.097 | 17.5393 |
| BP1100 | Current | 17850 | 18508 | 303.67 | 2510 | 17370 | 80.122 | 89 | 0.7327 | 0 | 0 | 4.995 | 19.0475 |
| BP1100 | R-series | 1420 | 1652 | 38.64 | 201 | 1356 | 85.138 | 89 | 0.6018 | 0 | 0 | 5.132 | 21.2635 |
| BP1500 | Current | 9630 | 10063 | 208.62 | 1663.5 | 9370 | 80.122 | 89 | 1.161 | 0 | 0 | 8.535 | 26.2247 |
| BP1500 | R-series | 720 | 901 | 23.41 | 125.25 | 661 | 85.138 | 89 | 0.9568 | 0 | 0 | 8.723 | 30.0902 |
| BP2000 | Current | 8960 | 9506 | 214.16 | 1889.25 | 8690 | 80.122 | 89 | 1.5196 | 0 | 0 | 12.73 | 34.4001 |
| BP2000 | R-series | 980 | 1205 | 37.48 | 258.5 | 937 | 85.138 | 89 | 1.2464 | 0 | 0 | 12.887 | 42.1293 |
| BP3700 | Current | 3600 | 3857 | 133.02 | 1276.75 | 3478 | 80.122 | 128.5 | 2.9851 | 0 | 0 | 27.625 | 66.2312 |
| BP3700 | R-series | 550 | 736 | 32.85 | 179.5 | 515 | 85.138 | 128.5 | 2.4358 | 0 | 0 | 27.836 | 71.0796 |
| 1. Take out fixed burden |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Pumps built | Sets started | Press hr | Labor hr | Good pumps | Labor \$/hr | Press \$/hr | Resin \$/set | Scrap credit \$ | Rework \$ | Parts \$/pump | \$ per good pump |
| BP500 | Current | 26000 | 26869 | 199.45 | 2934.5 | 25485 | 43.922 | 23.5 | 0.4876 | 0 | 0 | 3.105 | 8.9232 |
| BP500 | R-series | 1540 | 1752 | 19.16 | 176.5 | 1471 | 48.938 | 23.5 | 0.4039 | 0 | 0 | 3.237 | 10.0479 |
| BP800 | Current | 20960 | 21748 | 175.89 | 2700 | 20435 | 43.922 | 23.5 | 0.6192 | 0 | 0 | 3.965 | 10.7314 |
| BP800 | R-series | 1520 | 1816 | 22.53 | 191 | 1414 | 48.938 | 23.5 | 0.51 | 0 | 0 | 4.097 | 12.044 |
| BP1100 | Current | 17850 | 18508 | 303.67 | 2510 | 17370 | 43.922 | 33 | 0.7327 | 0 | 0 | 4.995 | 12.8375 |
| BP1100 | R-series | 1420 | 1652 | 38.64 | 201 | 1356 | 48.938 | 33 | 0.6018 | 0 | 0 | 5.132 | 14.3018 |
| BP1500 | Current | 9630 | 10063 | 208.62 | 1663.5 | 9370 | 43.922 | 33 | 1.161 | 0 | 0 | 8.535 | 18.5511 |
| BP1500 | R-series | 720 | 901 | 23.41 | 125.25 | 661 | 48.938 | 33 | 0.9568 | 0 | 0 | 8.723 | 21.2475 |
| BP2000 | Current | 8960 | 9506 | 214.16 | 1889.25 | 8690 | 43.922 | 33 | 1.5196 | 0 | 0 | 12.73 | 25.15 |
| BP2000 | R-series | 980 | 1205 | 37.48 | 258.5 | 937 | 48.938 | 33 | 1.2464 | 0 | 0 | 12.887 | 29.9024 |
| BP3700 | Current | 3600 | 3857 | 133.02 | 1276.75 | 3478 | 43.922 | 47.5 | 2.9851 | 0 | 0 | 27.625 | 49.8445 |
| BP3700 | R-series | 550 | 736 | 32.85 | 179.5 | 515 | 48.938 | 47.5 | 2.4358 | 0 | 0 | 27.836 | 53.2957 |
| 2. Count repaired pumps as good, charge the repair |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Pumps built | Sets started | Press hr | Labor hr | Good pumps | Labor \$/hr | Press \$/hr | Resin \$/set | Scrap credit \$ | Rework \$ | Parts \$/pump | \$ per good pump |
| BP500 | Current | 26000 | 26869 | 199.45 | 2934.5 | 25485 | 43.922 | 23.5 | 0.4876 | 0 | 0 | 3.105 | 8.9232 |
| BP500 | R-series | 1540 | 1752 | 19.16 | 176.5 | 1534 | 48.938 | 23.5 | 0.4039 | 0 | 260.83 | 3.237 | 9.8053 |
| BP800 | Current | 20960 | 21748 | 175.89 | 2700 | 20435 | 43.922 | 23.5 | 0.6192 | 0 | 0 | 3.965 | 10.7314 |
| BP800 | R-series | 1520 | 1816 | 22.53 | 191 | 1512 | 48.938 | 23.5 | 0.51 | 0 | 473.599 | 4.097 | 11.5766 |
| BP1100 | Current | 17850 | 18508 | 303.67 | 2510 | 17370 | 43.922 | 33 | 0.7327 | 0 | 0 | 4.995 | 12.8375 |
| BP1100 | R-series | 1420 | 1652 | 38.64 | 201 | 1418 | 48.938 | 33 | 0.6018 | 0 | 280.272 | 5.132 | 13.8741 |
| BP1500 | Current | 9630 | 10063 | 208.62 | 1663.5 | 9370 | 43.922 | 33 | 1.161 | 0 | 0 | 8.535 | 18.5511 |
| BP1500 | R-series | 720 | 901 | 23.41 | 125.25 | 715 | 48.938 | 33 | 0.9568 | 0 | 256.211 | 8.723 | 20.0012 |
| BP2000 | Current | 8960 | 9506 | 214.16 | 1889.25 | 8690 | 43.922 | 33 | 1.5196 | 0 | 0 | 12.73 | 25.15 |
| BP2000 | R-series | 980 | 1205 | 37.48 | 258.5 | 979 | 48.938 | 33 | 1.2464 | 0 | 184.447 | 12.887 | 28.8079 |
| BP3700 | Current | 3600 | 3857 | 133.02 | 1276.75 | 3478 | 43.922 | 47.5 | 2.9851 | 0 | 0 | 27.625 | 49.8445 |
| BP3700 | R-series | 550 | 736 | 32.85 | 179.5 | 545 | 48.938 | 47.5 | 2.4358 | 0 | 169.267 | 27.836 | 50.6725 |
| 3. Regular Grade 2 wage instead of Grade 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Pumps built | Sets started | Press hr | Labor hr | Good pumps | Labor \$/hr | Press \$/hr | Resin \$/set | Scrap credit \$ | Rework \$ | Parts \$/pump | \$ per good pump |
| BP500 | Current | 26000 | 26869 | 199.45 | 2934.5 | 25485 | 43.922 | 23.5 | 0.4876 | 0 | 0 | 3.105 | 8.9232 |
| BP500 | R-series | 1540 | 1752 | 19.16 | 176.5 | 1534 | 43.922 | 23.5 | 0.4039 | 0 | 260.83 | 3.237 | 9.2281 |
| BP800 | Current | 20960 | 21748 | 175.89 | 2700 | 20435 | 43.922 | 23.5 | 0.6192 | 0 | 0 | 3.965 | 10.7314 |
| BP800 | R-series | 1520 | 1816 | 22.53 | 191 | 1512 | 43.922 | 23.5 | 0.51 | 0 | 473.599 | 4.097 | 10.943 |
| BP1100 | Current | 17850 | 18508 | 303.67 | 2510 | 17370 | 43.922 | 33 | 0.7327 | 0 | 0 | 4.995 | 12.8375 |
| BP1100 | R-series | 1420 | 1652 | 38.64 | 201 | 1418 | 43.922 | 33 | 0.6018 | 0 | 280.272 | 5.132 | 13.1631 |
| BP1500 | Current | 9630 | 10063 | 208.62 | 1663.5 | 9370 | 43.922 | 33 | 1.161 | 0 | 0 | 8.535 | 18.5511 |
| BP1500 | R-series | 720 | 901 | 23.41 | 125.25 | 715 | 43.922 | 33 | 0.9568 | 0 | 256.211 | 8.723 | 19.1225 |
| BP2000 | Current | 8960 | 9506 | 214.16 | 1889.25 | 8690 | 43.922 | 33 | 1.5196 | 0 | 0 | 12.73 | 25.15 |
| BP2000 | R-series | 980 | 1205 | 37.48 | 258.5 | 979 | 43.922 | 33 | 1.2464 | 0 | 184.447 | 12.887 | 27.4835 |
| BP3700 | Current | 3600 | 3857 | 133.02 | 1276.75 | 3478 | 43.922 | 47.5 | 2.9851 | 0 | 0 | 27.625 | 49.8445 |
| BP3700 | R-series | 550 | 736 | 32.85 | 179.5 | 545 | 43.922 | 47.5 | 2.4358 | 0 | 169.267 | 27.836 | 49.0205 |
| 4. Standard lots instead of 120-400 pumps |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Design | Pumps built | Sets started | Press hr | Labor hr | Good pumps | Labor \$/hr | Press \$/hr | Resin \$/set | Scrap credit \$ | Rework \$ | Parts \$/pump | \$ per good pump |

… (84 more rows in the original file)

**Sheet: Press**

| Press hours and conversion schedule |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Load method from Pamela's press plan: starts x cycle x 1.045 plus set-up. Reject, start-up and leak rates from this study. |   |   |   |   |   |   |   |   |   |
| Full-year press hours |   | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 |   |   |
| Current design |   | 921.566 | 833.775 | 1466.32 | 1022.48 | 1005.62 | 570.982 |   |   |
| R-series |   | 1017.51 | 924.891 | 1681.25 | 1122.15 | 1108.34 | 633.064 |   |   |
| Extra hours a year if converted |   | 95.9426 | 91.1153 | 214.934 | 99.6782 | 102.729 | 62.0819 |   |   |
| First month on R-series in 2027 (1-12; 13 = not converted) |   | 13 | 1 | 7 | 13 | 2 | 2 |   |   |
| Share of 2027 on R-series |   | 0 | 1 | 0.5 | 0 | 0.9167 | 0.9167 |   |   |
| 2027 hours |   | 921.566 | 924.891 | 1573.78 | 1022.48 | 1099.78 | 627.89 |   |   |
| 2028 hours (full year, same volume) |   | 921.566 | 924.891 | 1681.25 | 1022.48 | 1108.34 | 633.064 |   |   |
| By press | Hours left for BP | All current, this study | All current, Pamela's plan | 2027 on this schedule | 2027 spare | 2028 full year | 2028 spare | If all its models converted | Spare |
| P-08 | 2150 | 1755.34 | 1754 | 1846.46 | 303.543 | 1846.46 | 303.543 | 1942.4 | 207.601 |
| P-12 | 3750 | 3494.41 | 3499 | 3711.58 | 38.4197 | 3812.07 | -62.0702 | 3911.75 | -161.748 |
| P-15 | 760 | 570.982 | 569 | 627.89 | 132.11 | 633.064 | 126.936 | 633.064 | 126.936 |
| P-12 options |   |   |   |   |   |   |   |   |   |
| BP2000 and BP1100 both on R-series all year (2028) | 62.0702 | hours over |   |   |   |   |   |   |   |
| Mold BP1100R in runs of 3,000 (two assembly lots): hours saved | -73.5647 | change in hours |   |   |   |   |   |   |   |
| BP1500 also converted, full year: hours over | 161.748 | hours over |   |   |   |   |   |   |   |
| BP1500 converted in place of BP1100, full year: hours over | -53.1857 | hours over (negative = spare) |   |   |   |   |   |   |   |
| Earliest BP1100 month that fits 2027 | 5 | month, with BP2000 and the BP1500 lots in the plan |   |   |   |   |   |   |   |
| BP1500R trial lots run on P-12 in 2027 | 8 |   |   |   |   |   |   |   |   |
| extra P-12 hours for them | 15.5379 |   |   |   |   |   |   |   |   |
| Money, converted models |   |   |   |   |   |   |   |   |   |
| Full-year cost change, converted models, \$/yr | -70761.4 |   |   |   |   |   |   |   |   |
| 2027 cost change on this schedule, before learning, \$ | -56249 |   |   |   |   |   |   |   |   |
| Labor hours a year to assemble the converted models | 36303.7 |   |   |   |   |   |   |   |   |
| Labor hours a year per four-person team | 7840 | Assumption: 32 labor hr a day (two 16-hr tickets) x 245 days |   |   |   |   |   |   |   |
| Teams that have to learn the joint | 5 |   |   |   |   |   |   |   |   |
| Extra pump-equivalents of labor to learn, per team | 802.473 | Area under the learning curve above its settled level |   |   |   |   |   |   |   |
| One-time learning cost if each team learns on BP800, \$ | 21112.4 |   |   |   |   |   |   |   |   |
| 2027 net cost change after learning, \$ | -35136.6 |   |   |   |   |   |   |   |   |

**Sheet: Virgin**

| Virgin resin bought for housings |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Goal counts all virgin polymer bought: own pellets plus the 35 percent virgin inside R65. Annual rate at 2027 volume. |   |   |   |   |   |   |   |   |
|   | Unit | BP500 | BP800 | BP1100 | BP1500 | BP2000 | BP3700 | All six |
| Virgin bought, current design | t/yr | 18.8259 | 19.6172 | 21.4077 | 19.0051 | 22.4474 | 16.5354 | 117.839 |
| R65 bought, R-series | t/yr | 25.3373 | 26.1355 | 27.0222 | 23.8727 | 27.846 | 20.7175 | 150.931 |
| virgin inside that R65 | t/yr | 8.8681 | 9.1474 | 9.4578 | 8.3555 | 9.7461 | 7.2511 | 52.8259 |
| Virgin cut if converted | t/yr | 9.9579 | 10.4698 | 11.9499 | 10.6497 | 12.7013 | 9.2842 | 65.0128 |
| Converted by 12/31/2027? (1 = yes) |   | 0 | 1 | 1 | 0 | 1 | 1 |   |
| Counts toward the goal | t/yr | 0 | 10.4698 | 11.9499 | 0 | 12.7013 | 9.2842 | 44.4053 |
| Goal |   |   |   |   |   |   |   | 42 |
| Margin over goal |   |   |   |   |   |   |   | 2.4053 |
| If one listed model drops out |   |   |   |   |   |   |   |   |
| Total without it | t/yr |   | 33.9355 | 32.4554 |   | 31.7039 | 35.121 |   |
| Total without it, with BP1500 added | t/yr |   | 44.5851 | 43.105 |   | 42.3536 | 45.7707 |   |
| From Samantha's rough 98 t to the figure here, all six models |   |   |   |   |   |   |   |   |
| Her rough count: 150 t of R65 x 65 percent recycled | 97.5 |   |   |   |   |   |   |   |
| R65 tonnage from shot weights and scrap instead of 150 | 0.6053 |   |   |   |   |   |   |   |
| R-series shots are heavier and scrap more, so it takes more plastic | -9.8697 |   |   |   |   |   |   |   |
| Current design already feeds back its own scrap, so it buys less virgin than it molds | -23.2228 |   |   |   |   |   |   |   |
| This study, all six models | 65.0128 |   |   |   |   |   |   |   |
| Check (should be 0) | 0 |   |   |   |   |   |   |   |
| R65 lots of 1,000 kg a year, converted models | 101.721 |   |   |   |   |   |   |   |

**Sheet: NotConverted**

| Models not converted: what would settle them |   |   |   |
|---|---|---|---|
| BP1500 is unresolved. BP500 is settled: it fails. |   |   |   |
| BP1500: trial in regular cells |   |   |   |
| Trial lots, standard 900 | 8 | Cells 1 and 2, Grade 2, after each team has built about 3,750 R-series pumps |   |
| Current-design BP1500 orders alongside | 24 | Plan has about 51 lots a year, so these are ordinary production |   |
| Further R65 lots seen by then | 20 | From the converted models, at no extra cost |   |
| Scatter between orders | 0.0224 | From the labor fit |   |
| Std error, labor | 0.0699 | Trial lots judged alone; no Cell 4 or learning correction needed |   |
| Std error, R65 lots | 0.0456 | If lots keep varying as they did in the pilot |   |
| Std error, current scrap | 0.0277 |   |   |
| Std error, combined | 0.088 |   |   |
| Margin needed for 95% | 0.0081 |   |   |
| Highest result that passes | 0.0119 | Trial average at or below this: convert |   |
| Lowest result that fails outright | 0.0281 | Trial average above this: the R-series is shown to miss the limit |   |
| Passing result in \$ per pump | 0.2182 | over the current design |   |
| Passing labor, hr per pump | 0.1739 | Run hours per pump, if rejects and leaks match the pilot average |   |
| current design runs at | 0.1711 |   |   |
| Chance of passing if the pilot result is right | 0.409 | True difference as the pilot measured it |   |
| Chance of passing if bad lots are screened out | 0.7968 | Uses the figure in the next row |   |
| BP1500 difference without lots like 0419 | 0.0079 | From the Scenarios sheet (0419 out of the lot averages) |   |
| Does running more lots help? |   |   |   |
| Trial lots | Margin needed | Highest result that passes | Chance of passing, pilot result right |
| 4 | 0.0099 | 0.0101 | 0.3096 |
| 6 | 0.0088 | 0.0112 | 0.3678 |
| 8 | 0.0081 | 0.0119 | 0.409 |
| 12 | 0.0074 | 0.0126 | 0.4633 |
| 16 | 0.0071 | 0.0129 | 0.4974 |
| 24 | 0.0066 | 0.0134 | 0.5378 |
| BP500: what it would take to pass |   |   |   |
| R-series over current, \$/pump | 0.681 |   |   |
| Low end of the range | 0.0562 | Already above 2.0 percent, so more pilot lots cannot rescue it |   |
| Screw-driving and gasket step, standard hr | 0.0375 | Driven by hand; the spindle will not clear the boss |   |
| Same step on BP800, with the power spindle | 0.029 |   |   |
| Difference if BP500 matched the BP800 step | 0.0318 | Still over the limit |   |
| Step time needed for the best estimate to reach +2.0% | 0.0268 | Faster than any model in the line |   |

… (7 more sheets in the original file: Scenarios, StatsNotes, raw\_Tickets, raw\_Molding, raw\_Leak, raw\_MRB, raw\_Resin)

## R-series\_cost\_study\_report.docx

[Open the file](output/R-series_cost_study_report.docx) · Word document, 341 KB

**To:** Elizabeth Chapman, VP Operations **From:** Cheyenne Baker **Date:** August 19, 2026

**Copies:** Pamela Haddad, Samantha Carter, Patrick Patel, Dakota Fontenot

**Workbook:** R-series_cost_study.xlsx

#### The answer

**Convert four models in 2027: BP800, BP2000, BP3700 and BP1100, in that order. Keep BP500 and BP1500 on the current housing.** In regular production the four cost 1.4 to 2.5 percent less to make as R-series pumps, and each meets the pilot protocol’s rule: 95 percent sure the R-series is no more than 2.0 percent above the current design.

- **Money.** The four save about \$71,000 a year. Training the regular teams on the gasket joint costs about \$21,000 once, so 2027 nets about \$35,000.

- **Virgin resin goal.** The four cut 44.4 tons a year against the published 42 (all tons here are metric). All four are needed. Drop any one and the total falls to about 35 tons or less.

- **Press hours.** The plan fits 2027 if BP1100 waits until July. From 2028, press P-12 is 62 hours a year short, and that needs an answer before BP1100 converts.

- **Patrick’s 13.2 percent.** It is a correct count of what the pilot cost. Regular production is different, and there the same six models come out +0.4%, or 5 cents a pump. Section 2 walks through it.

Table 1. Cost per good pump, regular 2027 production

| **Model** | **Current** | **R-series** | **Difference, \$** | **Difference, %** | **95% sure it is below** | **2.0% rule** | **Action**             |
|-----------|-------------|--------------|--------------------|-------------------|--------------------------|---------------|------------------------|
| BP800     | \$10.61     | \$10.46      | −\$0.15            | −1.4%             | +0.3%                    | Passes        | Convert, January       |
| BP2000    | \$24.91     | \$24.56      | −\$0.36            | −1.4%             | −0.1%                    | Passes        | Convert, February      |
| BP3700    | \$49.40     | \$48.19      | −\$1.21            | −2.5%             | −1.4%                    | Passes        | Convert, February      |
| BP1100    | \$12.72     | \$12.44      | −\$0.28            | −2.2%             | −0.6%                    | Passes        | Convert, July          |
| BP1500    | \$18.38     | \$18.61      | +\$0.24            | +1.3%             | +2.8%                    | Not shown     | Keep; run 8 trial lots |
| BP500     | \$8.82      | \$9.50       | +\$0.68            | +7.7%             | +9.8%                    | Fails         | Keep                   |

These are costs that change with the design: resin, press running cost, assembly labor, purchased parts, and leak scrap or repair. Fixed plant cost is left out because it is the same either way; putting it back changes no verdict.

Decisions needed on Thursday

| **Who**                       | **What**                                                                           |
|-------------------------------|------------------------------------------------------------------------------------|
| Elizabeth                     | Approve the four conversions and the order.                                        |
| Pamela                        | Confirm BP1100 from July 2027, and how P-12 finds 62 hours a year from 2028.       |
| Samantha                      | Carry 44.4 tons, with 2.4 tons of margin, in place of the 98 ton estimate.         |
| Ann Wright, through Elizabeth | Add a check on incoming R65 before January (section 5). She is not in the meeting. |

#### 1. How sure we are

Figure 1. Best estimate (dot) and range (bar, 5 percent chance beyond each end). The rule tests the right end.

(picture: Range chart of R-series cost difference by model against the 2.0 percent limit)

**BP1100, BP2000 and BP3700 are solid.** They passed every alternative reading of the data we tried, including virgin resin falling back to its 2024 low of \$2.28 a kilogram.

**BP800 passes, but it is the least certain of the four.** Its result depends on how we treat learning (Figure 3). Two rougher treatments put its high end at 2.5 and 3.1 percent. I kept the pass because the learning curve we used fits the records clearly better, and the time standards, set independently, give nearly the same answer. If BP800 did land at 3.1 percent, it would cost about \$32,000 a year. **Check it at the end of March:** once a team has built about 3,750 R-series pumps, BP800R should take less than 0.128 labor hours a pump, which is what the current pump takes now.

**BP500 fails, and more pilot lots would not change that. BP1500 is not settled:** the best estimate is inside the limit, but the range crosses it.

The ranges come from order-to-order scatter in labor and scrap and from the spread between resin lots. I checked them with 10,000 simulated repeats of the pilot, and the right-hand ends agreed within 0.2 points. The workbook’s StatsNotes sheet says how.

#### 2. From 13.2 percent to 0.4 percent

Patrick priced the pilot as it was booked: small lots, a new team on a higher wage, and every leaker counted as scrap. I rebuilt his table from the raw records and all 12 of his totals match. Each step below changes one thing about the pilot to match regular production.

Figure 2. R-series over current design, \$ per pump, all six models at 2027 volume

(picture: Waterfall from plus 2.73 dollars to plus 0.05 dollars per pump)

Table 2. The same walk, with the reason for each step

| **Step**                                       | **Change**  | **Gap after** | **Why**                                                                                                                     |
|------------------------------------------------|-------------|---------------|-----------------------------------------------------------------------------------------------------------------------------|
| Patrick’s number, 13.2% of \$20.78             |             | +\$2.73       |                                                                                                                             |
| Take out fixed plant cost                      | −\$0.85     | +\$1.88       | These budgets are set for 2027 and do not move with the design.                                                             |
| Count repaired pumps as good                   | −\$0.63     | +\$1.25       | The cost system scrapped all 376 leakers. MRB repaired 349 of them at about \$4.32 each. Repair cost is now charged.        |
| Use the Grade 2 wage                           | −\$0.77     | +\$0.48       | Cell 4 was paid Grade 3. Cells 1 and 2 are Grade 2.                                                                         |
| Use standard lots                              | −\$0.47     | +\$0.02       | Set-up and barrel clearing spread over 400 to 2,000 pumps, not 120 to 400.                                                  |
| Take the team past learning                    | −\$0.64     | −\$0.62       | Nobody had built this joint before. The first order took twice the settled hours.                                           |
| Use the regular cells’ pace                    | +\$0.54     | −\$0.08       | The volunteers were also about 8% quicker on current pumps. Regular teams will not be. This step goes against the R-series. |
| Count regrind and scrap sales                  | +\$0.13     | +\$0.05       | The current design reuses its own scrap. R65 scrap can only be sold, at a low price. Also against the R-series.             |
| Even out resin lots; set aside one faulted run | under 1¢    | +\$0.05       | By chance BP1500 and BP3700 got more than their share of bad lot 0419. The faulted run is in section 5.                     |
| **This study, 0.4% of \$14.34**                | **−\$2.68** | **+\$0.05**   | **For the four converted models alone: 1.4 to 2.5% below current**                                                          |

BP2000 shows why this matters. It looked worst in Patrick’s table, at 22.5 percent over, mostly because the pilot team built BP2000R first, while they were still learning.

Figure 3. Each dot is one R-series order in the pilot. Extra labor was gone by about 3,750 pumps.

(picture: Labor hours above settled level against cumulative R-series pumps built)

#### 3. What to convert, and when

Table 3. Conversion schedule

| **First month** | **Model** | **Press** | **Saves a year** | **Virgin cut, t/yr** | **Extra press hr/yr** | **Why then**                                                                                                                            |
|-----------------|-----------|-----------|------------------|----------------------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| January         | BP800     | P-08      | \$14,349         | 10.5                 | 91                    | Press has room. High volume and short build time, so teams learn fastest and cheapest here.                                             |
| February        | BP2000    | P-12      | \$14,689         | 12.7                 | 103                   | Most resin cut for each extra P-12 hour.                                                                                                |
| February        | BP3700    | P-15      | \$18,177         | 9.3                  | 62                    | Press has room.                                                                                                                         |
| July            | BP1100    | P-12      | \$23,547         | 11.9                 | 215                   | Needs 215 hours a year on the tightest press. May is the earliest that fits; July leaves 38 hours spare with the BP1500 trial included. |
| **Total**       |           |           | **\$70,761**     | **44.4**             |                       |                                                                                                                                         |

Figure 4. Where the list leaves P-12 and the resin goal

(picture: P-12 spare hours by plan, and virgin resin cut against the 42 ton goal)

**For Pamela.** With the conversions in place all year, P-08 keeps 304 hours spare and P-15 keeps 127. P-12 is the limit, because the R-series runs a longer cycle and needs more plastic to clear the barrel. BP2000R and BP1100R together fit in 2027 only because BP1100 converts mid-year. In a full year they run 62 hours over. Molding BP1100R in runs of 3,000 sets, two assembly lots at a time, would save about 74 hours. That just covers it, so a little time from other P-12 work would be a safer answer.

**For Samantha.** The goal counts a model in full if it has converted by December 31, 2027. This list reaches 44.4 tons, so BP1100 could slip from July to December and still count. The margin is thin: BP volume more than about 5 percent under plan would also put us below 42.

All six models would cut about 65 tons, not 98. The 98 counts the recycled plastic we would buy. The goal counts the virgin plastic we would stop buying, which is less. The current design already feeds its own scrap back in, so it buys 118 tons of virgin a year, not the 141 it molds. R65 scrap cannot be reused and R65 parts are heavier, so the R-series uses more plastic. Any three models, half the line, would get us only about 30 to 35 tons.

#### 4. The two models we keep

**BP1500: run eight trial lots, then decide once.** The R-series costs an estimated 1.3 percent more, and the true figure could be as high as 2.8. This model kept the old six-screw base, which takes extra screws and time.

- **How many, where, when:** eight standard lots of 900, four each in Cells 1 and 2, Grade 2 teams, April to June 2027. Use teams that have already built about 3,750 R-series pumps, and a different R65 lot for each. Compare them with the ordinary BP1500 orders running alongside.

- **Convert if** the eight lots average no more than +1.2% over current, which is \$0.22 a pump. On the floor that is about 0.174 labor hours a pump, with rejects and leaks at the pilot average.

- **Drop it if** they average more than +2.8%. In between, keep the current design and stop testing.

- **The odds:** about 41 percent that it passes if the pilot estimate is right, and about 80 percent if bad resin lots are kept out. Running 24 lots only raises the first figure to 54 percent, so more lots are not worth it. A four-screw base like the other models’ may be the better fix, and Product Engineering should price one.

The trial is worth running as insurance. BP1500 is worth 10.6 tons, enough to stay above 42 if any one of the four drops out. It cannot be added to them: P-12 would be 162 hours short. If P-12 cannot find the 62 hours for BP1100, BP1500 in its place would fit, if it passes.

**BP500: leave it alone, no more lots.** It costs \$0.68 a pump more, about \$80,000 a year, and even the low end of its range is 5.6 percent over. The screws are driven by hand because the power spindle will not clear the boss. Fixing that alone would still leave it about 3 percent over, so it needs a redesign.

#### 5. Resin lot 0419, and what was set aside

**Lot 0419 is in every number in this report.** Jerry Taylor asked to leave it out because it molded badly on three models. His own note shows why it has to stay. The protocol allows a run to be set aside only for an equipment fault unrelated to the design or its material. He checked the dryer, the heats and the check ring and found nothing, and the trouble came back when the lot was used again. The resin was the cause, and the lot had passed incoming inspection. One bad lot in six is what we know about R65 today, and we would buy about 100 lots a year.

The choice matters. With 0419 out of the reject and leak rates, the same four models pass, but BP1500’s high end drops from 2.8 to 2.0 percent, right on the limit. It would have looked settled when it is not. The four are safe on this point: if every lot ran like 0419, their best estimates would still be under 2.0 percent.

**Action before January:** 0419 had the lowest melt flow (12.4), the lowest impact strength (13.1) and the highest ash (0.88) of the six lots, all inside MS-114 limits. I suggest a short gasket-seat molding trial before releasing any R65 lot with melt flow under 14 or ash over 0.80. Those cut-offs rest on one bad lot, so Ann should set the final ones.

**One run was set aside:** MR-26476, current-design BP2000, May 29. A heater band failed (WR 26-0881) and 149 sets were rejected. Only its molding rejects are excluded. With it left in, BP2000 moves from −1.4 to −1.5 percent and still passes.

#### 6. What this rests on

- **Regular teams learn as the pilot team did.** Five teams would need to learn the joint. Keep the work in as few teams as possible; each new one costs about \$4,200 in extra hours.

- **A rework step exists by January.** The routing has none, and the repair saving depends on it.

- **Leaks.** R-series rates are as Cell 4 measured them. Cell 4 also leaked more on current pumps, so this probably overstates R-series cost a little.

- **Regrind.** I assumed the current design reuses all the scrap MS-114 allows. If it reuses less, both the savings and the resin cut are larger.

- **Not covered:** warranty, service and the R-series molds already bought, as the protocol says.
