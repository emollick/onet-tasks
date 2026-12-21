# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GCR-2026-1187\_workbook\_IN\_HOUSE.xlsx

[Open the file](output/GCR-2026-1187_workbook_IN_HOUSE.xlsx) · Excel workbook, 2.4 MB

**Sheet: README**

| Workbook behind the comment letter on Discussion Draft No. 3 (GCR-2026-1187) |   |
|---|---|
| Use | In house only. It holds individual survey records and producer volumes given in confidence. |
| Question | For each Section 2 alternative and for our recommendation: what women 15-44 gain, how much of the corn masa they eat is reached, and what happens to children 1-8. |
| Answer | See Letter\_trace for each number; Results\_intake and UL\_groups for the tables. |
| Colors | Blue = typed input. Black = formula. Sensitivity and a few cells on NTD (marked) are values from Python. |
| To rerun from the survey files |   |
| Step 1 | Join recalls to the food table on FOODCODE. Folic acid per line = GRAMS x folic acid / 100. Sum by PID and DAY. That is Persons J and K (all 42,567 lines). |
| Step 2 | Keep lines where the food table group is MASA (3,188). Flour-equivalent = GRAMS x flour column / 100; fresh-equivalent = GRAMS x fresh column / 100. (Masa\_lines) |
| Step 3 | From the census, for each place of purchase: share from flour, share already enriched, share from cooked-corn producers over each line. Code 3 is the three supermarket companies; code 2 is everyone else selling on the premises. (Source\_map) |
| Step 4 | Apply Sections 2 and 3 of the draft to get the share of fresh masa covered. (Source\_map, rows 15-23) |
| Step 5 | Gain per line = flour-eq x (flour share less already enriched) x level x 2.2046 x 0.86 + fresh-eq x covered fresh share x level x 2.2046 x 0.81. (Level in mg/lb; 2.2046 turns it into mcg per g.) (Source\_map rows 27-35, Masa\_lines M-S) |
| Step 6 | Sum to person and day; average over recalls; weight with WT. Gain = weighted mean. Reach = weighted covered grams / weighted total grams, flour-equivalent. (Persons, Results\_intake) |
| Step 7 | Children and over 50: supplement folic acid = SUPP\_FOL / 1.7 x SUPP\_DAYS / 30. Adjust food folic acid (not supplement) to usual intake by age group, add supplement, compare with the upper level. (UL\_groups, UL\_persons) |
| Step 8 | Check: sum of WT is 864,501; 615 women; 580 children; Association figures 18.5 and 21.7 reproduce; the two routes to reach and gain agree (Section3\_options row 26). |
| Not in the release | Block-group (cluster) identifiers, brand, and whether a tortilla was flour or fresh. Each limits us; see Assumptions. |
| Data notes | Recall file: no orphan records, no duplicate lines, NREC agrees with days present. All supplement amounts and grams are plausible. Census: one producer did not respond and was estimated (note 5). |
| Sheets | Letter\_trace, Assumptions, Census, Masa\_foods, Source\_map, Lab, Results\_intake, Section3\_options, UL\_groups, Association\_check, NTD, Benefit\_cost, Sensitivity, Release\_check; record-level: Masa\_lines, Persons, UL\_persons |

**Sheet: Letter\_trace**

| Every number in the letter, where it comes from, and how firm it is |   |   |   |   |   |
|---|---|---|---|---|---|
| Column D is live. Column C is what the letter prints. If you change an assumption and D no longer rounds to C, the letter has to change. |   |   |   |   |   |
| # | Number in the letter | Printed as | Live value | Where | How firm |
| 1 | Survey: participants | 2,190 | 2190 | Persons | Count |
| 2 | Women 15-44 in the sample | 615 | 615 | Persons | Count |
| 3 | Children 1-8 in the sample | 580 | 580 | Persons | Count |
| 4 | Producers in the census | 46 | 46 | Census | Count |
| 5 | Ours: women's gain, mcg/day | 32 | 32.2368 | Results\_intake | +/- 3 sampling; assumes full compliance and that federal law allows fresh masa |
| 6 | Ours: women's reach | 89 | 0.8943 | Results\_intake | Survey sampling error, plus the flour/fresh split by place of purchase |
| 7 | Ours: Spanish-speaking gain | 49 | 48.8612 | Results\_intake | +/- 5 |
| 8 | Ours: Spanish-speaking reach | 83 | 0.8294 | Results\_intake | Survey sampling error, plus the flour/fresh split by place of purchase |
| 9 | Alt 1: women's gain | 20 | 19.6503 | Results\_intake | +/- 2; moves about 3 if flour share is off by 10 points |
| 10 | Alt 1: women's reach | 58 | 0.5753 | Results\_intake | +/- 3 sampling; about 8 if flour share is off by 10 points |
| 11 | Alt 1: Spanish-speaking gain | 26 | 25.514 | Results\_intake | +/- 4 |
| 12 | Alt 1: Spanish-speaking reach | 46 | 0.4634 | Results\_intake | +/- 5 sampling; about 8 from the split |
| 13 | Alt 2: women's gain | 20 to 30 | 26.8956 | Results\_intake | Range printed to protect two producers |
| 14 | Alt 2: women's reach | 60 to 70 | 0.6803 | Results\_intake | Range, as above |
| 15 | Alt 2: Spanish-speaking gain | 30 to 40 | 33.7066 | Results\_intake | Range, as above |
| 16 | Alt 2: Spanish-speaking reach | 50 to 60 | 0.5368 | Results\_intake | Range, as above |
| 17 | Alt 3: women's gain | 42 | 41.8304 | Results\_intake | +/- 4; only if 1.4 mg/lb were lawful |
| 18 | Alt 3: Spanish-speaking gain | 54 | 54.3817 | Results\_intake | +/- 8; only if lawful |
| 19 | Alt 4: reach | under 10 | 0.0656 | Results\_intake | Two producers; do not print the figure |
| 20 | Children above UL, today | 10.6; "about 11" | 0.1056 | UL\_groups | +/- 3; 10.6 to 11.3 by method |
| 21 | Children above UL, Alt 1 | 12.2 | 0.1223 | UL\_groups | +/- 3 |
| 22 | Children above UL, Alt 2 | 12.4 | 0.1238 | UL\_groups | +/- 3 |
| 23 | Children above UL, Alt 3 | 13.3 | 0.1328 | UL\_groups | +/- 3 |
| 24 | Children above UL, ours | 12.5 | 0.1251 | UL\_groups | +/- 3; 12.5 to 13.7 by method |
| 25 | Share of children over the level who take a supplement | all | 1 | UL\_groups | 57 of 57 in the sample |
| 26 | Rise under ours, points (Alt 3: 2.7) | about 2; almost 3 | 0.0196 | UL\_groups | Same children compared, so firmer than the levels themselves |
| 27 | Children with no supplement over the level, ours | none | 0 | UL\_groups | Zero under every alternative |
| 28 | same, day-to-day variation left in: ours | fewer than 1 percent | 0.0089 | UL\_groups |   |
| 29 | same, Alternative 3 | fewer than 2 percent | 0.0159 | UL\_groups |   |
| 30 | Association figure, reproduced | 18.5 | 0.1846 | Association\_check | Exact match |
| 31 | Same, units corrected | 10.9 | 0.109 | Association\_check | One-day basis |
| 32 | Over 50 above 1,000 mcg, today | between 1 and 2 | 0.012 | UL\_groups | 4 people |
| 33 | Over 50 above 1,000 mcg, ours | between 1 and 2 | 0.0159 | UL\_groups | 5 people |
| 34 | Share of county corn masa products made from cooked corn | 44 | 0.4404 | Census | Self-reported pounds, within about 6% |
| 35 | Births / affected pregnancies, mostly Spanish at home | 38 / 52 | 0.52 | NTD | 2021 HVHS record review; no count given to us, so precision unknown |
| 36 | 100 g of tortilla: flour at 0.7 | 80 | 80.2946 | Lab | +/- 5% retention |
| 37 | 100 g of tortilla: fresh masa at 0.7 | 144 | 143.752 | Lab | +/- 7% |
| 38 | 100 g of tortilla: fresh masa at 0.4 | 82 | 82.1442 | Lab | +/- 7% |
| 39 | Fresh masa moisture | about half water | 53 | Lab | 12 sites |
| 40 | Lots below 0.7, of 18 | 13 | 13 | Lab | One lot misses by under 1 mcg |
| 41 | Lots above 0.7 | 5 | 5 | Lab | Within lab uncertainty of it |
| 42 | Batch-to-batch variation, two mixers; hand mixing | 9 and 12; 24 | 0.24 | Lab | 6 to 8 batches each, at a higher dose |
| 43 | Cooked-corn producers; covered; exempt | 32; 12; 20 | 32 | Census | Count |
| 44 | Share of cooked-corn volume covered | about 85 percent | 0.8463 | Census | Self-reported |
| 45 | Share of fresh masa product exempt under 3(b) | about two-thirds | 0.6677 | Census | Self-reported |
| 46 | Cooked-corn producers between 500,000 and 1,000,000 lb | none | 0 | Census | County only; we know nothing about other counties |
| 47 | INTERNAL NOTE: fallback (500,000 lb, 3(b) closed), women gain | 27 | 27.3715 | Results\_intake | In house only |
| 48 | INTERNAL NOTE: fallback, reach women / Spanish-speaking | 77 / 64 | 0.7711 | Results\_intake | In house only |
| 49 | Corn masa from a tortillería counter, Spanish-speaking women | 29 | 0.2945 | Section3\_options | As reported in the survey; no producer data |
| 50 | all other women | 6 | 0.0617 | Section3\_options | As above |
| 51 | Cost at our line, cents/lb | 2.7 | 2.7 | Benefit\_cost | Association unit costs, unchecked; two sites |
| 52 | as share of price | 2 percent | 0.02 | Benefit\_cost | As above |
| 53 | Tortillas needed for 400 mcg | more than a pound | 1.0983 | Lab |   |
| 54 | NTD 2015-18, cases and rate | 31; 6.1 | 6.1459 | NTD | 95% range 4.2 to 8.7 |
| 55 | NTD 2020-23, same method | 29; 6.4 | 6.3569 | NTD | 95% range 4.3 to 9.1 |
| 56 | NTD 2020-23, all sources | 43; 9.4 | 9.4257 | NTD | 95% range 6.8 to 12.7 |
| 57 | Cases a year | about 11 | 10.75 | NTD |   |

… (18 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and constants |   |   |   |   |
|---|---|---|---|---|
| Blue = typed input; change it and everything downstream moves. Black = formula. |   |   |   |   |
| Item | Value | Unit | Source and reasoning | Range name |
| Grams in a pound | 453.592 | g | Definition | G\_LB |
| mcg per 100 g for each 1 mg per lb | 220.462 | mcg/100 g | So 0.7 mg/lb = 154.3 and 0.4 mg/lb = 88.2 mcg/100 g, as is (no moisture correction, per draft Section 2) | MCG |
| Alternative 1, flour | 0.7 | mg/lb | Draft Section 2 | LVL\_ALT1 |
| Alternative 2, flour | 0.7 | mg/lb | Draft Section 2 | LVL\_ALT2F |
| Alternative 2, fresh masa | 0.7 | mg/lb | Draft Section 2 | LVL\_ALT2M |
| Alternative 3, flour | 1.4 | mg/lb | Draft Section 2 | LVL\_ALT3 |
| Recommended, flour | 0.7 | mg/lb | Same as the federal ceiling as we understand it (21 CFR 172.345). Counsel to confirm. | LVL\_RECF |
| Recommended, fresh masa | 0.4 | mg/lb | Level that gives a tortilla the same folic acid either way; derived on sheet Lab (0.39, rounded) | LVL\_RECM |
| Retained to the plate, flour products | 0.86 | fraction | Lab report Table 3 (SD 0.04, 10 batches). Applied to all corn masa foods, including fried chips and atole, which the lab did not test. | RETF |
| Retained to the plate, fresh masa products | 0.81 | fraction | Lab report Table 3 (SD 0.06, 10 batches). Same caution. | RETM |
| Level in flour already enriched | 0.7 | mg/lb | Lab Table 1: the three labeled brands are dosed to 0.7. Found average is 0.665; see Sensitivity. | LENR |
| Take already-enriched flour out of the gain? (1 yes, 0 no) | 1 | switch | The survey food table gives every corn masa food zero folic acid, but two census producers already enrich. Their folic acid is in "Today", not in what the bill adds. Set to 0 to see the gain if this is ignored. | NET |
| Exemption line in the draft, Section 3(a) | 500000 | lb/yr | Draft Section 3(a) | THR\_D |
| Exemption line we recommend | 250000 | lb/yr | Judgment. See Section3\_options: it takes in nine more producers and most of the corn masa that reaches Spanish-speaking homes; sits in a natural gap between producers. | THR\_R |
| mcg DFE in 1 mcg of folic acid | 1.7 | ratio | Survey documentation sections 4 and 5 and food table formula. SUPP\_FOL is in mcg DFE; divide by 1.7 for folic acid. | DFE |
| Upper level, folic acid, age 1-3 | 300 | mcg/day | National Academies (IOM 1998). Folic acid only; natural food folate does not count. | UL\_AGE1\_3 |
| Upper level, age 4-8 | 400 | mcg/day | As above | UL\_AGE4\_8 |
| Upper level, age 19 and over | 1000 | mcg/day | As above | UL\_ADULT |
| Recommended folic acid for women who could become pregnant | 400 | mcg/day | Standing public health recommendation (folic acid from supplements or fortified food) | REC\_400 |
| Fall in NTD risk for each extra 200 mcg/day of folic acid | 0.2 | fraction | BORROWED, NOT OURS. Wald et al., Lancet 2001, as recalled; check the paper before signing. Applied log-linearly. | WALD |
| Dosing equipment per line | 14000 | \$ | Producers Association letter, Oct 7, 2026. Not independently checked. | C\_EQ |
| Equipment life | 5 | years | As above | C\_LIFE |
| Testing per producer | 1150 | \$/yr | As above | C\_TEST |
| Price of finished product | 1.35 | \$/lb | As above | C\_PRICE |
| Assumptions that are not a single number |   |   |   |   |
| 1. Flour or fresh masa: the recall does not say. Each MASA\_SRC code gets the flour, enriched and fresh shares of the census producers selling that way (sheet Source\_map). One share is used for every food and every person in a code. This is the softest step in the workbook. |   |   |   |   |
| 2. Code 9 (does not know) gets the county-wide average of codes 1 to 7, weighted by what all residents eat. |   |   |   |   |
| 3. Code 7 (brought from Mexico) is treated as unfortified and out of reach of any Texas law. |   |   |   |   |
| 4. Census pounds are used as they stand. A pound of chips and a pound of tortillas hold different amounts of flour; the census does not split them. Tested in Sensitivity. |   |   |   |   |
| 5. Reach = share of corn masa eaten (grams, flour-equivalent) that the draft would require to be fortified, whether or not it is enriched today. Flour-equivalent puts tortillas, tamales and atole on one footing. |   |   |   |   |
| 6. Reach and gain for our version are at full phase-in (September 2029) and assume the fresh masa part becomes lawful and producers comply. |   |   |   |   |
| 7. Women 15-44 means everyone female aged 15-44 in the file, including pregnant and breastfeeding. Gain is the mean per day across all of them, including those who ate no corn masa. |   |   |   |   |
| 8. Means for a group use each person's average over the recalls she gave. Percent above an upper level uses usual intake (sheet UL\_groups), then adds the supplement as folic acid x days taken / 30. |   |   |   |   |
| 9. Standard errors use weights but not block-group clustering, because the release carries no cluster identifier. True margins are somewhat wider. |   |   |   |   |
| 10. Adult energy intake is probably underreported, so adult gains are more likely low than high. |   |   |   |   |

**Sheet: Results\_intake**

| Gain and reach by group |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Survey-weighted. +/- is 1.96 standard errors, weights only (see Assumptions note 9). |   |   |   |   |   |   |   |   |
| Women 15-44 | 615 |   |   |   |   |   |   |   |
|   | Gain, mcg folic acid/day | +/- | Reach, % of corn masa eaten | +/- | Average from food, mcg | Average food + supplement, mcg | At or above 400 mcg, all sources | At or above 400, food only |
| Today, and Alternative 4 | 0 |   | 0.0656 |   | 180.862 | 261.942 | 0.159 | 0.012 |
| Alternative 1 as drafted | 19.6503 | 2.0068 | 0.5753 | 0.0327 | 200.512 | 281.593 | 0.1762 | 0.0208 |
| Alternative 2 as drafted | 26.8956 | 2.8023 | 0.6803 | 0.0389 | 207.758 | 288.838 | 0.1812 | 0.0245 |
| Alternative 3 as drafted | 41.8304 | 4.3466 | 0.5753 | 0.0327 | 222.692 | 303.773 | 0.1924 | 0.034 |
| RECOMMENDED: Alternative 2 as amended in our letter | 32.2368 | 2.9221 | 0.8943 | 0.0195 | 213.099 | 294.179 | 0.1819 | 0.0245 |
| Fallback: as recommended, but with the line left at 500,000 lb | 27.3715 | 2.6657 | 0.7711 | 0.0336 | 208.234 | 289.314 | 0.1802 | 0.0236 |
| Women 15-44, mostly Spanish at home | 260 |   |   |   |   |   |   |   |
|   | Gain, mcg folic acid/day | +/- | Reach, % of corn masa eaten | +/- | Average from food, mcg | Average food + supplement, mcg | At or above 400 mcg, all sources | At or above 400, food only |
| Today, and Alternative 4 | 0 |   | 0.0538 |   | 167.108 | 242.982 | 0.1478 | 0.0099 |
| Alternative 1 as drafted | 25.514 | 3.5486 | 0.4634 | 0.0471 | 192.622 | 268.496 | 0.1508 | 0.0128 |
| Alternative 2 as drafted | 33.7066 | 5.0255 | 0.5368 | 0.0559 | 200.815 | 276.689 | 0.1542 | 0.0162 |
| Alternative 3 as drafted | 54.3817 | 7.6537 | 0.4634 | 0.0471 | 221.49 | 297.364 | 0.1912 | 0.047 |
| RECOMMENDED: Alternative 2 as amended in our letter | 48.8612 | 5.3876 | 0.8294 | 0.032 | 215.97 | 291.844 | 0.157 | 0.0162 |
| Fallback: as recommended, but with the line left at 500,000 lb | 36.492 | 4.7956 | 0.6356 | 0.0519 | 203.6 | 279.474 | 0.1508 | 0.0128 |
| Children 1-8 | 580 |   |   |   |   |   |   |   |
|   | Gain, mcg folic acid/day | +/- | Reach, % of corn masa eaten | +/- | Average from food, mcg | Average food + supplement, mcg | At or above 400 mcg, all sources | At or above 400, food only |
| Today, and Alternative 4 | 0 |   | 0.0569 |   | 148.763 | 203.073 | 0.086 | 0.001 |
| Alternative 1 as drafted | 12.6429 | 1.2753 | 0.5578 | 0.0384 | 161.406 | 215.716 | 0.0943 | 0.003 |
| Alternative 2 as drafted | 17.4752 | 1.8063 | 0.6647 | 0.0467 | 166.238 | 220.548 | 0.0991 | 0.0041 |
| Alternative 3 as drafted | 26.7209 | 2.7211 | 0.5578 | 0.0384 | 175.484 | 229.794 | 0.1069 | 0.0056 |
| RECOMMENDED: Alternative 2 as amended in our letter | 21.2926 | 2.0408 | 0.8926 | 0.0241 | 170.055 | 224.366 | 0.1023 | 0.0041 |
| Fallback: as recommended, but with the line left at 500,000 lb | 17.9388 | 1.8396 | 0.7628 | 0.0398 | 166.702 | 221.012 | 0.1007 | 0.0041 |
| Residents over 50 | 374 |   |   |   |   |   |   |   |
|   | Gain, mcg folic acid/day | +/- | Reach, % of corn masa eaten | +/- | Average from food, mcg | Average food + supplement, mcg | At or above 400 mcg, all sources | At or above 400, food only |
| Today, and Alternative 4 | 0 |   | 0.0536 |   | 197.044 | 285.598 | 0.2026 | 0.0299 |
| Alternative 1 as drafted | 21.9666 | 2.4858 | 0.5309 | 0.0427 | 219.01 | 307.564 | 0.2405 | 0.0523 |
| Alternative 2 as drafted | 30.0117 | 3.4937 | 0.6285 | 0.0521 | 227.055 | 315.609 | 0.2518 | 0.0601 |
| Alternative 3 as drafted | 46.3992 | 5.2637 | 0.5309 | 0.0427 | 243.443 | 331.997 | 0.272 | 0.0804 |
| RECOMMENDED: Alternative 2 as amended in our letter | 38.6479 | 4.2893 | 0.885 | 0.0272 | 235.692 | 324.245 | 0.2659 | 0.0621 |
| Fallback: as recommended, but with the line left at 500,000 lb | 32.0482 | 3.8674 | 0.7449 | 0.0506 | 229.092 | 317.646 | 0.2542 | 0.0587 |
| "Reach" in the Today row is corn masa already enriched (two producers: do not release the figure). The 400 mcg columns use plain recall averages, not usual intake, so they are rough. |   |   |   |   |   |   |   |   |
| Cross-check: these person-level results must equal the source-level route on sheet Section3\_options. |   |   |   |   |   |   |   |   |
| Women 15-44 who take any supplement with folate | 0.2408 |   |   |   |   |   |   |   |
| in mostly-Spanish homes | 0.2011 |   |   |   |   |   |   |   |

**Sheet: UL\_groups**

| Usual intake adjustment and percent above the upper level |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One day is not a habit. Two-day records give day-to-day variance; each person is pulled toward the group average by the share of variance that is day-to-day. |   |   |   |   |   |   |   |   |   |   |   |
| Case and group | n | Weighted mean | Mean day1-day2 | Day-to-day variance | Variance of person means | Average 1/recalls | Person-to-person variance | Shrink, 1 recall | Shrink, 2 recalls |   |   |
| TODAY: age 1-3 | 250 | 125.605 | -4.5419 | 3652.34 | 3433.05 | 0.5859 | 1293.24 | 0.5114 | 0.6439 |   |   |
| TODAY: age 4-8 | 330 | 162.227 | 6.0052 | 6075.35 | 4997.66 | 0.5947 | 1384.51 | 0.4308 | 0.5595 |   |   |
| TODAY: over 50 | 374 | 197.044 | -3.9249 | 10925.3 | 8208.94 | 0.5948 | 1710.64 | 0.3679 | 0.4883 |   |   |
| ALT1: age 1-3 | 250 | 136.776 | -5.5287 | 3663.76 | 3450.22 | 0.5859 | 1303.72 | 0.5123 | 0.6448 |   |   |
| ALT1: age 4-8 | 330 | 175.725 | 4.2477 | 5856.59 | 4934.41 | 0.5947 | 1451.36 | 0.4456 | 0.5757 |   |   |
| ALT1: over 50 | 374 | 219.01 | -2.6342 | 11191.3 | 8988.45 | 0.5948 | 2331.9 | 0.4153 | 0.5424 |   |   |
| ALT2: age 1-3 | 250 | 141.148 | -5.816 | 3828.73 | 3580.34 | 0.5859 | 1337.19 | 0.5088 | 0.6413 |   |   |
| ALT2: age 4-8 | 330 | 180.825 | 3.5997 | 5955.39 | 5056.25 | 0.5947 | 1514.44 | 0.4503 | 0.5806 |   |   |
| ALT2: over 50 | 374 | 227.055 | -1.4751 | 11844 | 9638.01 | 0.5948 | 2593.24 | 0.4238 | 0.5519 |   |   |
| ALT3: age 1-3 | 250 | 149.281 | -6.4673 | 4387.71 | 3864.24 | 0.5859 | 1293.6 | 0.4772 | 0.609 |   |   |
| ALT3: age 4-8 | 330 | 190.718 | 2.2313 | 6648.67 | 5487.26 | 0.5947 | 1533.15 | 0.4329 | 0.5618 |   |   |
| ALT3: over 50 | 374 | 243.443 | -1.3906 | 13179.9 | 11080.8 | 0.5948 | 3241.45 | 0.4443 | 0.5742 |   |   |
| REC: age 1-3 | 250 | 143.366 | -7.0767 | 3634.62 | 3471.91 | 0.5859 | 1342.49 | 0.5194 | 0.6518 |   |   |
| REC: age 4-8 | 330 | 185.572 | 3.4731 | 6024.87 | 4925.32 | 0.5947 | 1342.19 | 0.4268 | 0.5552 |   |   |
| REC: over 50 | 374 | 235.692 | -2.1104 | 11665.8 | 9625.65 | 0.5948 | 2686.88 | 0.4327 | 0.5616 |   |   |
| ALT2A: age 1-3 | 250 | 140.977 | -6.857 | 3679.52 | 3517.46 | 0.5859 | 1361.73 | 0.5197 | 0.6522 |   |   |
| ALT2A: age 4-8 | 330 | 181.658 | 3.0817 | 5945.72 | 4983.3 | 0.5947 | 1447.24 | 0.4424 | 0.5722 |   |   |
| ALT2A: over 50 | 374 | 229.092 | -2.4996 | 11850.4 | 9784.52 | 0.5948 | 2735.99 | 0.4331 | 0.562 |   |   |
| Percent above the upper level | Age 1-3 | Age 4-8 | Children 1-8 | +/- | People above, 1-8 (unweighted) | Children who take no supplement | Children who take one | Over 50 | People above, over 50 | Supp. users among children above | No supplement, recalls not adjusted |
| Today, and Alternative 4 | 0.1183 | 0.0982 | 0.1056 | 0.0279 | 57 | 0 | 0.362 | 0.012 | 4 | 1 | 0.0021 |
| Alternative 1 as drafted | 0.1263 | 0.12 | 0.1223 | 0.0297 | 66 | 0 | 0.4193 | 0.0159 | 5 | 1 | 0.0074 |
| Alternative 2 as drafted | 0.1304 | 0.12 | 0.1238 | 0.0298 | 67 | 0 | 0.4246 | 0.0159 | 5 | 1 | 0.0089 |
| Alternative 3 as drafted | 0.1454 | 0.1255 | 0.1328 | 0.0304 | 74 | 0 | 0.4555 | 0.0159 | 5 | 1 | 0.0159 |
| RECOMMENDED: Alternative 2 as amended in our letter | 0.1304 | 0.1221 | 0.1251 | 0.0299 | 68 | 0 | 0.4291 | 0.0159 | 5 | 1 | 0.0089 |
| Fallback: as recommended, but with the line left at 500,000 lb | 0.1304 | 0.12 | 0.1238 | 0.0298 | 67 | 0 | 0.4246 | 0.0159 | 5 | 1 | 0.0089 |
| Over 50: the percentages rest on four or five people. Print "1 to 2 percent" and no closer. |   |   |   |   |   |   |   |   |   |   |   |
| Rise in percentage points, recommended over today |   |   | 0.0196 |   |   |   |   |   |   |   |   |
| Children 1-8 who take any supplement with folate |   |   | 0.2916 |   |   |   |   |   |   |   |   |
| Average folic acid over 50, food + supplement, today and recommended: see Results\_intake. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Section3\_options**

| Where to draw the Section 3 exemption |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Second route to the same numbers: grams by source (below) times the share of each source covered. Flour 0.7, fresh masa at the recommended level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corn masa eaten per day by source | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | Total |   |   |   |   |   |   |
| Women 15-44, flour-eq g | 12.3038 | 4.8127 | 3.154 | 2.4544 | 1.1262 | 3.5921 | 1.0625 | 0.5424 | 29.048 |   |   |   |   |   |   |
| Women 15-44, fresh-eq g | 23.3847 | 9.1623 | 5.9966 | 4.667 | 2.1411 | 6.8288 | 2.0191 | 1.0292 | 55.2287 |   |   |   |   |   |   |
| Spanish-speaking women, flour-eq g | 13.5049 | 13.8219 | 5.3339 | 3.9462 | 2.287 | 4.2753 | 2.8145 | 0.956 | 46.9396 |   |   |   |   |   |   |
| Spanish-speaking women, fresh-eq g | 25.67 | 26.3075 | 10.1446 | 7.5072 | 4.3485 | 8.1291 | 5.3468 | 1.8185 | 89.2722 |   |   |   |   |   |   |
| Women: share of flour-eq by source | 0.4236 | 0.1657 | 0.1086 | 0.0845 | 0.0388 | 0.1237 | 0.0366 | 0.0187 | 1 |   |   |   |   |   |   |
| Spanish-speaking women: share by source | 0.2877 | 0.2945 | 0.1136 | 0.0841 | 0.0487 | 0.0911 | 0.06 | 0.0204 | 1 |   |   |   |   |   |   |
| Flour share of source | 0.811 | 0.1291 | 0.3416 | 1 | 0 | 0.6334 | 0 | 0.5628 |   |   |   |   |   |   |   |
| Already enriched | 0.0747 | 0 | 0 | 0.3176 | 0 | 0.049 | 0 | 0.0575 |   |   |   |   |   |   |   |
| All other women: share by source | 0.5333 | 0.0617 | 0.1045 | 0.0848 | 0.0307 | 0.15 | 0.0177 | 0.0173 | 1 |   |   |   |   |   |   |
| Exemption design: share of each source that is covered fresh masa | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9 | Line, lb | Counter sales and dough exempt? (1 yes) | Cooked-corn producers at or above line | Women: reach | Women: gain | Spanish-speaking: reach | Spanish-speaking: gain |
| Flour only (Alternative 1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 99999999 | 1 | 0 | 0.5753 | 19.6503 | 0.4634 | 25.514 |
| Association: 1,000,000 lb, 3(b) kept | 0.189 | 0 | 0 | 0 | 0 | 0.1855 | 0 | 0.1073 | 1000000 | 1 | 3 | 0.6803 | 23.7905 | 0.5368 | 30.1955 |
| Draft line, 3(b) kept (Alternative 2, but at 0.4 in fresh masa) | 0.189 | 0 | 0 | 0 | 0 | 0.1855 | 0 | 0.1073 | 500000 | 1 | 3 | 0.6803 | 23.7905 | 0.5368 | 30.1955 |
| 1,000,000 lb, 3(b) closed | 0.189 | 0 | 0.6584 | 0 | 0.4485 | 0.1855 | 0 | 0.2093 | 1000000 | 0 | 3 | 0.7711 | 27.3715 | 0.6356 | 36.492 |
| 500,000 lb, 3(b) closed (fallback) | 0.189 | 0 | 0.6584 | 0 | 0.4485 | 0.1855 | 0 | 0.2093 | 500000 | 0 | 3 | 0.7711 | 27.3715 | 0.6356 | 36.492 |
| 250,000 lb, 3(b) kept | 0.189 | 0 | 0 | 0 | 0 | 0.3204 | 0 | 0.1234 | 250000 | 1 | 12 | 0.6973 | 24.4603 | 0.5494 | 30.9996 |
| 250,000 lb, 3(b) closed (RECOMMENDED) | 0.189 | 0.5574 | 0.6584 | 0 | 0.7546 | 0.3204 | 0 | 0.3337 | 250000 | 0 | 12 | 0.8943 | 32.2368 | 0.8294 | 48.8612 |
| 200,000 lb, 3(b) closed | 0.189 | 0.637 | 0.6584 | 0 | 0.7863 | 0.3333 | 0 | 0.3502 | 200000 | 0 | 14 | 0.9106 | 32.881 | 0.8559 | 50.5518 |
| 100,000 lb, 3(b) closed | 0.189 | 0.7693 | 0.6584 | 0 | 0.8522 | 0.3573 | 0 | 0.3785 | 100000 | 0 | 19 | 0.9386 | 33.9857 | 0.9009 | 53.4187 |
| Every shop | 0.189 | 0.8709 | 0.6584 | 0 | 1 | 0.3666 | 0 | 0.4033 | 0 | 0 | 32 | 0.9628 | 34.9408 | 0.9393 | 55.8746 |
| Cross-check against Results\_intake (should be zero) | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| What decides reach in this county is 3(b), not the pound figure alone. With 3(b) kept, lowering the line does little, because the shops sell over their own counters. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Moving the line from 500,000 to 1,000,000 changes nothing here: no cooked-corn producer falls between. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Going from 500,000 to 250,000 with 3(b) closed adds nine producers and lifts reach among Spanish-speaking women by about 19 points. Going on to every shop adds 20 more producers for about 11. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Source\_map**

| From where a food was bought to what the bill would put in it |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shares come from census pounds. Coverage follows the text of Sections 2 and 3. |   |   |   |   |   |   |   |   |   |   |   |   |
| MASA\_SRC | Meaning | County volume, lb | Flour share | Already enriched (part of flour) | Fresh, producer at or above draft line | Fresh, producer at or above our line | Fresh, all producers | Eaten by all residents, flour-eq g/day | Weight for code 9 |   |   |   |
| 1 | Packaged, store shelf | 11775000 | 0.811 | 0.0747 | 0.189 | 0.189 | 0.189 | 13.9586 | 0.4509 |   |   |   |
| 2 | Tortillería or tamalería counter | 4672000 | 0.1291 | 0 | 0 | 0.5574 | 0.8709 | 5.2892 | 0.1709 |   |   |   |
| 3 | Supermarket in-store tortillería | 4830000 | 0.3416 | 0 | 0.6584 | 0.6584 | 0.6584 | 3.8914 | 0.1257 |   |   |   |
| 4 | Home, from bagged flour | 740000 | 1 | 0.3176 | 0 | 0 | 0 | 1.75 | 0.0565 |   |   |   |
| 5 | Home, from fresh dough | 379000 | 0 | 0 | 0.4485 | 0.7546 | 1 | 1.3256 | 0.0428 |   |   |   |
| 6 | Restaurant or food service | 4285000 | 0.6334 | 0.049 | 0.1855 | 0.3204 | 0.3666 | 3.6901 | 0.1192 |   |   |   |
| 7 | Brought from Mexico |   | 0 | 0 | 0 | 0 | 0 | 1.0499 | 0.0339 |   |   |   |
| 9 | Does not know |   | 0.5628 | 0.0575 | 0.2093 | 0.3337 | 0.4033 | 1.0685 |   |   |   |   |
| Fresh masa covered by each alternative (share of the code) |   |   |   |   |   |   |   |   |   |   |   |   |
| MASA\_SRC | Reasoning | ALT1 | ALT2 | ALT3 | REC | ALT2A | All shops |   |   |   |   |   |
| 1 | Packaged lines: producer size decides | 0 | 0.189 | 0 | 0.189 | 0.189 | 0.189 |   |   |   |   |   |
| 2 | ALT2: exempt, Section 3(b), and every one is also under the draft line | 0 | 0 | 0 | 0.5574 | 0 | 0.8709 |   |   |   |   |   |
| 3 | ALT2: exempt, Section 3(b), whatever the size of the company | 0 | 0 | 0 | 0.6584 | 0.6584 | 0.6584 |   |   |   |   |   |
| 4 | No fresh masa | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| 5 | ALT2: dough sold to the consumer is exempt, Section 3(b) | 0 | 0 | 0 | 0.7546 | 0.4485 | 1 |   |   |   |   |   |
| 6 | Sold to restaurants, not to the consumer on the premises: producer size decides | 0 | 0.1855 | 0 | 0.3204 | 0.1855 | 0.3666 |   |   |   |   |   |
| 7 | Out of reach | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| 9 | Average of the rest | 0 | 0.1073 | 0 | 0.3337 | 0.2093 | 0.4033 |   |   |   |   |   |
| mcg of folic acid on the plate per gram eaten: columns C-H per g of flour-equivalent, columns I-N per g of fresh-masa-equivalent |   |   |   |   |   |   |   |   |   |   |   |   |
| MASA\_SRC | How | Today (already enriched) | ALT1 | ALT2 | ALT3 | REC | ALT2A | ALT2 fresh | REC fresh | ALT2A fresh | All shops 0.7, flour not netted | All shops 0.7, fresh |
| 1 | share x level x MCG/100 x retention | 0.0992 | 0.9772 | 0.9772 | 2.0536 | 0.9772 | 0.9772 | 0.2362 | 0.135 | 0.135 | 1.0764 | 0.2362 |
| 2 | share x level x MCG/100 x retention | 0 | 0.1713 | 0.1713 | 0.3426 | 0.1713 | 0.1713 | 0 | 0.3981 | 0 | 0.1713 | 1.0887 |
| 3 | share x level x MCG/100 x retention | 0 | 0.4534 | 0.4534 | 0.9068 | 0.4534 | 0.4534 | 0 | 0.4703 | 0.4703 | 0.4534 | 0.823 |
| 4 | share x level x MCG/100 x retention | 0.4215 | 0.9057 | 0.9057 | 2.2329 | 0.9057 | 0.9057 | 0 | 0 | 0 | 1.3272 | 0 |
| 5 | share x level x MCG/100 x retention | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.539 | 0.3204 | 0 | 1.25 |
| 6 | share x level x MCG/100 x retention | 0.065 | 0.7756 | 0.7756 | 1.6162 | 0.7756 | 0.7756 | 0.2319 | 0.2289 | 0.1325 | 0.8406 | 0.4583 |
| 7 | share x level x MCG/100 x retention | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | share x level x MCG/100 x retention | 0.0763 | 0.6706 | 0.6706 | 1.4175 | 0.6706 | 0.6706 | 0.1342 | 0.2384 | 0.1495 | 0.7469 | 0.5042 |
| The last two columns exist only to reproduce the 21.7 percent in the Association letter. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Census**

| Producer census 2025, El Paso County market (IN HOUSE: producer volumes were given in confidence) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from masa\_producer\_census\_2025.xlsx, Rev. 2. Columns N and O are added here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Producer | Location | Process | Total sales, all markets, lb | Packaged, lb | On premises, lb | Restaurants, lb | Dough, lb | Retail flour, lb | Lines or sites | Adds folic acid | Remarks | Survey code for on-premises sales | Cooks own corn (1/0) |
| M-103 | Molinos Tres Ríos Foods, Inc. | San Antonio, TX | Flour | 61400000 | 4310000 | 0 | 610000 | 0 | 0 | 9 | No | Uses own-mill flour | 2 | 0 |
| M-106 | Pan Am Tortilla &amp; Snack Co. | Dallas, TX | Flour | 48900000 | 2940000 | 0 | 340000 | 0 | 0 | 7 | No | Tortillas and chips | 2 | 0 |
| M-109 | Harinera Monclova USA | Laredo, TX | Flour | 33200000 | 0 | 0 | 0 | 0 | 505000 | 3 | No | Retail bags of corn masa flour, home use; lb of flour | 2 | 0 |
| M-113 | Maizal Brand Foods | Houston, TX | Flour | 12750000 | 0 | 0 | 0 | 0 | 235000 | 2 | Yes | Retail bags, labeled enriched since 2019; lb of flour | 2 | 0 |
| M-115 | Desert Sun Snacks LLC | El Paso, TX | Flour | 9850000 | 1420000 | 0 | 95000 | 0 | 0 | 4 | No | Chips, taco shells | 2 | 0 |
| M-118 | La Norteña Dorada Tortilla Co. | El Paso, TX | Cooked corn | 8640000 | 1615000 | 0 | 405000 | 0 | 0 | 4 | No | Cooks own corn, packaged line | 2 | 1 |
| M-121 | MercaFresco Supermarkets (19 in-store tortillerías) | El Paso, TX | Cooked corn | 7950000 | 0 | 3180000 | 0 | 118000 | 0 | 19 | No | Made and sold in store; central masa plant, delivered daily | 3 | 1 |
| M-125 | Tortillas Doña Elvira | Las Cruces, NM | Flour | 7300000 | 880000 | 0 | 210000 | 0 | 0 | 3 | Yes | Enriched flour in packaged line since March 2024 | 2 | 0 |
| M-127 | Lone Star Grocers (11 in-store tortillerías) | El Paso, TX | Flour | 5120000 | 0 | 1040000 | 0 | 0 | 0 | 11 | No | Store bakeries, flour from distributor | 3 | 0 |
| M-130 | El Molino de Ysleta | El Paso, TX | Cooked corn | 2310000 | 610000 | 0 | 390000 | 52000 | 0 | 2 | No | Cooks own corn | 2 | 1 |
| M-133 | Restaurants pressing their own (132 licensees, estimate) | County | Flour | 1340000 | 0 | 0 | 1340000 | 0 | 0 |   | No | From 2025 food-establishment permit survey; none cooks corn. Treat as users of purchased flour | 2 | 0 |
| M-137 | Bodega del Pueblo (4 stores) | El Paso, TX | Flour | 690000 | 0 | 610000 | 0 | 0 | 0 | 4 | No |   | 3 | 0 |
| M-139 | Tortillería San Elizario | San Elizario, TX | Cooked corn | 482000 | 0 | 372000 | 88000 | 9000 | 0 | 2 | No |   | 2 | 1 |
| M-142 | Tortillería La Espiga Azul | El Paso, TX | Cooked corn | 471000 | 0 | 338000 | 112000 | 7000 | 0 | 2 | No |   | 2 | 1 |
| M-145 | Tortillería Hermanos Quiroz | Socorro, TX | Cooked corn | 438000 | 0 | 351000 | 61000 | 14000 | 0 | 2 | No |   | 2 | 1 |
| M-149 | Molino Segundo Barrio | El Paso, TX | Cooked corn | 416000 | 0 | 322000 | 64000 | 22000 | 0 | 2 | No |   | 2 | 1 |
| M-151 | Tortillería Alameda | El Paso, TX | Cooked corn | 389000 | 0 | 301000 | 75000 | 6000 | 0 | 2 | No |   | 2 | 1 |
| M-154 | Tortillería Montana Avenue | El Paso, TX | Flour | 356000 | 0 | 281000 | 66000 | 0 | 0 | 1 | No | Switched from cooked corn 2021 | 2 | 0 |
| M-157 | Tortillería y Tamales Doña Chuy | El Paso, TX | Cooked corn | 342000 | 0 | 238000 | 52000 | 41000 | 0 | 2 | No |   | 2 | 1 |
| M-161 | Nixtamal Lomaland | El Paso, TX | Cooked corn | 297000 | 0 | 243000 | 43000 | 8000 | 0 | 2 | No |   | 2 | 1 |
| M-163 | Tortillería Horizonte | Horizon City, TX | Cooked corn | 281000 | 0 | 236000 | 31000 | 5000 | 0 | 2 | No |   | 2 | 1 |
| M-166 | Tortillería El Puente | El Paso, TX | Cooked corn | 264000 | 0 | 203000 | 52000 | 4000 | 0 | 2 | No |   | 2 | 1 |
| M-169 | Tortillería Los Girasoles | Clint, TX | Cooked corn | 233000 | 0 | 194000 | 22000 | 9000 | 0 | 1 | No |   | 2 | 1 |
| M-173 | Tortillería Zaragoza Road | El Paso, TX | Cooked corn | 218000 | 0 | 178000 | 33000 | 3000 | 0 | 1 | No |   | 2 | 1 |
| M-175 | La Canasta Tortillería | Anthony, TX | Cooked corn | 197000 | 0 | 121000 | 38000 | 4000 | 0 | 1 | No |   | 2 | 1 |
| M-178 | Tortillería Fabens | Fabens, TX | Cooked corn | 176000 | 0 | 148000 | 17000 | 8000 | 0 | 1 | No |   | 2 | 1 |
| M-181 | Tortillería Buena Vista | El Paso, TX | Flour | 172000 | 0 | 139000 | 25000 | 0 | 0 | 1 | No |   | 2 | 0 |
| M-185 | Tortillería Dyer | El Paso, TX | Cooked corn | 158000 | 0 | 131000 | 22000 | 2000 | 0 | 1 | No |   | 2 | 1 |
| M-187 | Tortillería Monte Vista | El Paso, TX | Cooked corn | 141000 | 0 | 120000 | 14000 | 5000 | 0 | 1 | No |   | 2 | 1 |
| M-190 | Tortillería Eastlake | Horizon City, TX | Flour | 124000 | 0 | 103000 | 16000 | 0 | 0 | 1 | No |   | 2 | 0 |
| M-193 | Tortillería Rancho Nuevo | Socorro, TX | Cooked corn | 118000 | 0 | 98000 | 12000 | 6000 | 0 | 1 | No |   | 2 | 1 |
| M-197 | Tortillería Delta | El Paso, TX | Cooked corn | 88000 | 0 | 74000 | 9000 | 3000 | 0 | 1 | No |   | 2 | 1 |
| M-199 | Tortillería La Milpita | El Paso, TX | Cooked corn | 76000 | 0 | 66000 | 6000 | 2000 | 0 | 1 | No |   | 2 | 1 |
| M-202 | Antojitos y Masa Carmela | El Paso, TX | Cooked corn | 71000 | 0 | 49000 | 7000 | 13000 | 0 | 1 | No |   | 2 | 1 |
| M-205 | Tortillería Canutillo | Canutillo, TX | Cooked corn | 64000 | 0 | 57000 | 4000 | 2000 | 0 | 1 | No |   | 2 | 1 |
| M-209 | Tortillería El Trompo | El Paso, TX | Flour | 58000 | 0 | 44000 | 11000 | 0 | 0 | 1 | No |   | 2 | 0 |
| M-211 | Tortillería Tornillo | Tornillo, TX | Cooked corn | 52000 | 0 | 47000 | 2000 | 3000 | 0 | 1 | No |   | 2 | 1 |
| M-214 | Tortillería Pebble Hills | El Paso, TX | Cooked corn | 47000 | 0 | 42000 | 4000 | 0 | 0 | 1 | No |   | 2 | 1 |
| M-217 | Masa Fresca Trowbridge | El Paso, TX | Cooked corn | 41000 | 0 | 21000 | 3000 | 16000 | 0 | 1 | No |   | 2 | 1 |
| M-221 | Tortillería Mission Trail | Socorro, TX | Flour | 39000 | 0 | 36000 | 1000 | 0 | 0 | 1 | No |   | 2 | 0 |
| M-223 | Tortillería San Judas | Socorro, TX | Cooked corn | 36000 | 0 | 33000 | 1000 | 2000 | 0 | 1 | No |   | 2 | 1 |
| M-226 | Tortillería Vinton | Vinton, TX | Cooked corn | 31000 | 0 | 26000 | 2000 | 1000 | 0 | 1 | No |   | 2 | 1 |
| M-229 | Tortillería Carolina Drive | El Paso, TX | Cooked corn | 27000 | 0 | 25000 | 1000 | 1000 | 0 | 1 | No |   | 2 | 1 |
| M-233 | Tamales Abuela Cuca | El Paso, TX | Cooked corn | 22000 | 0 | 9000 | 1000 | 11000 | 0 | 1 | No |   | 2 | 1 |
| M-235 | Tortillería Sparks | Sparks, TX | Cooked corn | 16000 | 0 | 15000 | 0 | 1000 | 0 | 1 | No |   | 2 | 1 |
| M-238 | Molinito Northeast | El Paso, TX | Cooked corn | 12000 | 0 | 11000 | 0 | 1000 | 0 | 1 | No |   | 2 | 1 |
|   | Total |   |   |   | 11775000 | 9502000 | 4285000 | 379000 | 740000 |   |   |   |   |   |
|   | Finished product and dough sold in county, lb |   |   | 25941000 |   |   |   |   |   |   |   |   |   |   |
|   | of which made by producers who cook their own corn |   |   | 11424000 |   |   |   |   |   |   |   |   |   |   |
|   | cooked-corn share of finished product |   |   | 0.4404 |   |   |   |   |   |   |   |   |   |   |
|   | flour share |   |   | 0.5596 |   |   |   |   |   |   |   |   |   |   |
|   | Producers in census |   |   | 46 |   |   |   |   |   |   |   |   |   |   |
|   | Producers who cook their own corn |   |   | 32 |   |   |   |   |   |   |   |   |   |   |
|   | at or above the draft line (500,000) |   |   | 3 |   |   |   |   |   |   |   |   |   |   |
|   | between our line and the draft line |   |   | 9 |   |   |   |   |   |   |   |   |   |   |
|   | below our line (exempt) |   |   | 20 |   |   |   |   |   |   |   |   |   |   |
|   | between 500,000 and 1,000,000 |   |   | 0 |   |   |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Lab**

| What the lab report supports |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Report CFG-26-0718, July 22, 2026 |   |   |   |   |   |   |
| Table 1. Lots dosed to 0.7 mg/lb | Moisture, % | Folic acid, mcg/100 g | mg/lb | Below 0.7? | Below 0.5 floor? |   |
| A7375 | 10.6 | 137 | 0.6214 | 1 | 0 |   |
| A7691 | 10.3 | 148 | 0.6713 | 1 | 0 |   |
| A6112 | 10.5 | 153 | 0.694 | 1 | 0 |   |
| A7522 | 10.9 | 128 | 0.5806 | 1 | 0 |   |
| A5865 | 10.9 | 156 | 0.7076 | 0 | 0 |   |
| A6505 | 9.5 | 147 | 0.6668 | 1 | 0 |   |
| B6599 | 10.6 | 156 | 0.7076 | 0 | 0 |   |
| B6248 | 9.7 | 148 | 0.6713 | 1 | 0 |   |
| B6470 | 9.8 | 162 | 0.7348 | 0 | 0 |   |
| B7096 | 10.6 | 128 | 0.5806 | 1 | 0 |   |
| B5014 | 11.6 | 172 | 0.7802 | 0 | 0 |   |
| B7045 | 11.4 | 163 | 0.7394 | 0 | 0 |   |
| C5896 | 10.3 | 134 | 0.6078 | 1 | 0 |   |
| C5951 | 10.3 | 154 | 0.6985 | 1 | 0 |   |
| C6575 | 10.2 | 151 | 0.6849 | 1 | 0 |   |
| C6871 | 11 | 115 | 0.5216 | 1 | 0 |   |
| C6748 | 11.6 | 153 | 0.694 | 1 | 0 |   |
| C6169 | 10.9 | 134 | 0.6078 | 1 | 0 |   |
| Average | 10.5944 | 146.611 | 0.665 | 13 | 0 |   |
| SD, lot to lot |   | 14.5284 | 0.0659 |   |   |   |
| Found as share of the 0.7 target |   |   | 0.95 |   |   |   |
| Lots below 0.7 (adulterated under draft 5(b)) and lots at or above it | 13 | 5 |   |   |   | The lots at or above 0.7 are over the federal ceiling as assayed. The same number cannot be both floor and ceiling. All 18 clear a 0.5 floor. One lot (154) is under by a fraction of a microgram, far inside the 8 percent lab uncertainty. |
| Why 0.4 in fresh masa | Flour | Fresh at 0.7 | Fresh at 0.4 |   |   |   |
| g in 100 g of plain corn tortilla (food table) | 60.5 | 115 | 115 |   |   |   |
| Level, mg/lb as is | 0.7 | 0.7 | 0.4 |   |   |   |
| Retained | 0.86 | 0.81 | 0.81 |   |   |   |
| mcg folic acid in 100 g of tortilla | 80.2946 | 143.752 | 82.1442 |   |   |   |
| Fresh masa level that matches flour at 0.7, mg/lb | 0.391 |   |   |   |   |   |
| Average fresh masa moisture, 12 sites, % (Table 2) | 53 |   |   |   |   |   |
| Check from moisture alone: flour 0.7 on the same dry solids, with retention | 0.3907 |   |   |   |   |   |
| Tortillas a woman would have to eat to get 400 mcg, g/day | 498.166 |   |   |   |   |   |
| in pounds | 1.0983 |   |   |   |   |   |
| Floors and dosing: share of lots that would fail | Paddle mixer | Horizontal mixer | Stone mill, hand-mixed | Flour at 0.7 |   |   |
| Found / added (Table 4; flour from Table 1) | 0.9455 | 0.9182 | 0.8727 | 0.95 |   |   |
| Between-batch CV | 0.09 | 0.12 | 0.24 | 0.0991 |   |   |
| Within-batch CV | 0.05 | 0.08 | 0.19 | 0 |   |   |
| Lab uncertainty, 1 SD (8% expanded, k=2) | 0.04 | 0.04 | 0.04 | 0 |   |   |
| Floor for flour, mg/lb (judgment) | 0.5 |   |   |   |   |   |
| Floor for fresh masa, mg/lb (judgment) | 0.3 |   |   |   |   |   |
| Expected failures at the floor, average of five units | 0.0203 | 0.0817 | 0.2927 | 0.0061 |   | Lot-to-lot SD for flour already contains lab error. Trials were at 110 mcg/100 g, above the 88 we propose, with 6 to 8 batches each; CVs at the lower dose are assumed, not measured. |
| Ceiling for fresh masa, mg/lb (judgment) | 0.5 |   |   |   |   |   |
| Expected share of lots over the ceiling | 0.0007 | 0.003 | 0.0467 |   |   |   |

**Sheet: Association\_check**

| Where the Association's 18.5 and 21.7 percent come from |   |   |
|---|---|---|
| Children 1-8, first recall only, survey-weighted. We match both figures to the decimal. |   |   |
| Step | Percent above | Comment |
| A. Day 1 food + supplement in mcg DFE x days/30, treated as if it were folic acid | 0.1846 | Matches the Association's 18.5. The error: SUPP\_FOL is in mcg DFE; the upper level is in folic acid. |
| B. As A, plus every shop fortified at 0.7, enriched flour not netted out | 0.2169 | Matches the Association's 21.7. |
| C. Fix the units: DFE / 1.7 | 0.109 | Units alone take it from 18.5 to 10.9. |
| D. Also replace one day with usual intake, and count flour enriched today | 0.1056 | One day overstates the extremes; here the supplement dose dominates, so it moves little. |
| E. Food alone, day 1, no supplement | 0.0104 | A single high day. After adjusting for day-to-day variation this is about zero. |
| F. What every shop at 0.7 adds on the corrected basis, day 1 | 0.1559 | Compare with C. |
| G. Alternative route to 18.5: DFE / 1.7 but days ignored | 0.1852 | Also rounds to 18.5, but this route does not give 21.7 with every shop fortified; A is what they did. |

**Sheet: NTD**

| Neural tube defects: what our surveillance can and cannot say |   |   |   |   |   |
|---|---|---|---|---|---|
| Extract PS-0926-04, run September 22, 2026. IN HOUSE: yearly counts by type or by source include cells of 1 to 4. Only multi-year totals leave the building. |   |   |   |   |   |
| Year | Live births | All cases | Delivery record | Prenatal only |   |
| 2014 | 13120 | 8 | 8 | n/c |   |
| 2015 | 12960 | 7 | 7 | n/c |   |
| 2016 | 12710 | 9 | 9 | n/c |   |
| 2017 | 12480 | 7 | 7 | n/c |   |
| 2018 | 12290 | 8 | 8 | n/c |   |
| 2019 | 11940 | 10 | 7 | 3 |   |
| 2020 | 11520 | 11 | 8 | 3 |   |
| 2021 | 11410 | 10 | 6 | 4 |   |
| 2022 | 11460 | 11 | 8 | 3 |   |
| 2023 | 11230 | 11 | 7 | 4 |   |
| 2024 | 11050 | 10 | 6 | 4 |   |
| Pooled | Births | Cases | Rate per 10,000 | 95% low | 95% high |
| 2015-2018, delivery records (the only source then) | 50440 | 31 | 6.1459 | 4.1759 | 8.7236 |
| 2020-2023, delivery records only (like for like) | 45620 | 29 | 6.3569 | 4.2573 | 9.1295 |
| 2020-2023, all sources | 45620 | 43 | 9.4257 | 6.8214 | 12.6963 |
| 2019-2024, all sources | 68610 | 63 | 9.1823 | 7.056 | 11.7482 |
| Rise the Coalition reports (mixes the two methods) | 0.5337 |   |   |   |   |
| Change counted the same way | 0.0343 |   |   |   |   |
| two-sided p, exact, conditional on births (value from Python) | 0.9 |   |   |   |   |
| Cases a year, 2020-2023 | 10.75 |   |   |   |   |
| Birth prevalence does not rule out a small true change in either direction. Delivery-only counts could also drift if more pregnancies are now diagnosed early. |   |   |   |   |   |
| Section 6(c) test | Value |   |   |   |   |
| Expected cases in a three-year period, no change | 31.5 |   |   |   |   |
| Rounded baseline used below | 30 |   |   |   |   |
| Later three-year count | Two-sided p against 30, equal births |   |   |   |   |
| 12 | 0.0079 |   |   |   |   |
| 13 | 0.0137 |   |   |   |   |
| 14 | 0.0226 |   |   |   |   |
| 15 | 0.0357 |   |   |   |   |
| 16 | 0.0541 |   |   |   |   |
| 17 | 0.0789 |   |   |   |   |
| 18 | 0.1114 |   |   |   |   |
| 19 | 0.1524 |   |   |   |   |
| Largest later count that passes p &lt; 0.05 | 15 |   |   |   |   |
| as a fall from 30 | 0.5 |   |   |   |   |
| True effect of the Act | Chance 6(c) is met (baseline exactly 30) | Exact, both periods vary (Python value) |   |   |   |
| 0 | 0.0019 | 0.019 |   |   |   |
| 0.035 | 0.0034 | 0.026 |   |   |   |
| 0.05 | 0.0042 | 0.03 |   |   |   |
| 0.09 | 0.0077 | 0.042 |   |   |   |
| 0.3 | 0.1111 | 0.203 |   |   |   |
| 0.5 | 0.5681 | 0.563 |   |   |   |
| Mothers speaking mostly Spanish at home: share of births (survey documentation section 7) | 0.38 |   |   |   |   |
| share of affected pregnancies | 0.52 |   |   |   |   |
| risk relative to other mothers | 1.7675 |   |   |   |   |

**Sheet: Benefit\_cost**

| What benefit can be promised, and what it costs a shop |   |   |   |   |   |
|---|---|---|---|---|---|
| The benefit figure uses a borrowed dose-response. It is an order of magnitude, not a forecast. |   |   |   |   |   |
| Benefit | ALT1 | ALT2 | ALT3 | REC | ALT2A |
| Gain, women 15-44, mcg/day | 19.6503 | 26.8956 | 41.8304 | 32.2368 | 27.3715 |
| Gain, Spanish-speaking women | 25.514 | 33.7066 | 54.3817 | 48.8612 | 36.492 |
| Gain, all other women (implied; weights by survey population) | 17.41 | 24.2935 | 37.0351 | 25.8853 | 23.887 |
| Fall in risk, all women at the average gain | 0.0217 | 0.0296 | 0.0456 | 0.0353 | 0.0301 |
| Fall in cases, weighted by where cases occur (52% / 48%) | 0.0238 | 0.032 | 0.05 | 0.0413 | 0.0334 |
| Affected pregnancies prevented per year in the county | 0.2561 | 0.3443 | 0.538 | 0.4435 | 0.3587 |
| Years per pregnancy prevented | 3.904 | 2.9044 | 1.8589 | 2.2549 | 2.7876 |
| Share of women 15-44 in mostly-Spanish homes | 0.2764 |   |   |   |   |
| If the effect per mcg were double |   |   |   | 0.887 |   |
| Alternative 3 is shown as drafted. If the federal ceiling holds at 0.7, what can lawfully be delivered under it is Alternative 1. |   |   |   |   |   |
| Cost to a shop (Association unit costs) | Pounds a year | Lines | \$/year | Cents/lb | % of price |
| Association example (exempt under the draft and under ours) | 60000 | 1 | 3950 | 6.5833 | 0.0488 |
| At our line, two sites | 250000 | 2 | 6750 | 2.7 | 0.02 |
| At our line, one site | 250000 | 1 | 3950 | 1.58 | 0.0117 |
| At the draft line, two sites | 500000 | 2 | 6750 | 1.35 | 0.01 |
| Every shop between our line and the draft line reports two lines or sites. Labor, premix and label changes are not included; the Association calls the folic acid itself "next to nothing". |   |   |   |   |   |

… (6 more sheets in the original file: Sensitivity, Release\_check, Masa\_foods, Persons, Masa\_lines, UL\_persons)

## HVHS\_comment\_letter\_Discussion\_Draft\_3.docx

[Open the file](output/HVHS_comment_letter_Discussion_Draft_3.docx) · Word document, 43 KB

**Hueco Valley Health System**

October \_\_\_\_, 2026

Jeanette Dubois, Legislative Director  
Office of Representative Judith Alvarado, Texas House of Representatives

**Discussion Draft No. 3, folic acid in corn masa products**

Dear Ms. Dubois:

**Hueco Valley Health System supports Alternative 2, with changes.** Corn masa flour should carry 0.7 milligrams of folic acid per pound. Fresh masa should carry 0.4, not 0.7. Small producers should be exempt by size alone, wherever their product is sold.

In El Paso County this would give women aged 15 to 44 about 32 more micrograms (mcg) of folic acid a day and reach about 89 percent of the corn masa they eat. A flour-only rule would give them about 20 and reach 58 percent. The benefit is worth having but it is small: our best estimate is one affected pregnancy prevented in this county every two to three years. Women who could become pregnant will still need 400 mcg a day from a supplement.

You should know that two members of the Border Tortilla and Masa Producers Association supply our kitchens.

##### County figures

These come from the Paso del Norte Community Nutrition Survey 2024-25, release 1.2 (2,190 residents, including 615 women aged 15 to 44 and 580 children aged 1 to 8), our 2025 census of 46 producers, and laboratory tests done for us.

|                                               | **All women 15 to 44** |                       | **Women 15 to 44, mostly Spanish at home** |                       | **Children 1 to 8**       |
|-----------------------------------------------|------------------------|-----------------------|--------------------------------------------|-----------------------|---------------------------|
|                                               | **Gain, mcg a day**    | **Corn masa reached** | **Gain, mcg a day**                        | **Corn masa reached** | **Above the upper level** |
| Today, and Alternative 4 (voluntary)          | 0                      | under 10%             | 0                                          | under 10%             | 10.6%                     |
| Alternative 1 (flour, 0.7)                    | 20                     | 58%                   | 26                                         | 46%                   | 12.2%                     |
| Alternative 2 as drafted (both, 0.7)          | 20 to 30               | 60 to 70%             | 30 to 40                                   | 50 to 60%             | 12.4%                     |
| Alternative 3 (flour, 1.4), if it were lawful | 42                     | 58%                   | 54                                         | 46%                   | 13.3%                     |
| **Ours (flour 0.7, fresh masa 0.4)**          | **32**                 | **89%**               | **49**                                     | **83%**               | **12.5%**                 |

**How firm these are.** Gains are averages for all women, over and above what some brands already add, and assume every producer complies. Ours is for September 2029, when every part would be in force. Sampling error alone is 2 to 4 mcg and 2 to 4 points for all women, up to 8 mcg and 6 points for Spanish-speaking women, and 3 points for children. The survey’s response rate was 47 percent, and adults probably under-report what they eat. Alternative 2 is given as ranges to protect producers’ confidential volumes. The softest step behind the table is this: the survey does not record whether a tortilla began as flour or fresh masa, so we assigned it by where the food was bought, using producers’ sales. If flour’s share were off by 10 points, the flour-only reach would move about 8 points and its gain about 3 mcg. The gain under our version would move by less than 1.

##### 1. Which alternative, at what level, and can producers meet it?

**Flour alone is not enough here.** Statewide, about 80 percent of corn masa products are made from flour. In El Paso County, producers who cook their own corn make 44 percent. The families a flour rule misses are the ones at most risk. In our 2021 maternity review, women who spoke mostly Spanish at home had 38 percent of births but 52 percent of pregnancies affected by a neural tube defect. Flour reaches 46 percent of the corn masa they eat.

**Alternative 3 does not fix that.** It doubles the dose in food a flour rule already reaches and adds nothing to the rest. On paper its average gain is larger than ours. But federal rules, as we read them (21 CFR 172.345), allow no more than 0.7 milligrams per pound in corn masa flour, so mills could not lawfully meet it.

**The same number is not the same dose.** Fresh masa is about half water. At 0.7 in both, 100 grams of tortilla would hold about 80 mcg if made from flour and 144 if made from fresh masa. At 0.4 in fresh masa it holds about 82. That is why we ask for 0.4.

**Producers cannot meet the draft as written.** A floor of 0.7 and a federal ceiling of 0.7 leave no room. We tested 18 lots of flour that millers dose to 0.7. Thirteen were below 0.7 and five were above it. All 18 were above 0.5. A target with a floor of 0.5 would work. In fresh masa, batch-to-batch variation was 9 and 12 percent in two kinds of mixer, which is workable, and 24 percent when mixed by hand at the stone mill, which is not. Those were short trials at four tortillerías, at a higher dose than we propose.

**One legal point is open.** The federal rule names corn masa flour. It does not name fresh masa. Our wording for Section 5 makes the fresh masa rule wait for a written federal answer. If the answer is no, what remains is Alternative 1. **Replace Section 2 with:**

> \(a\) Corn masa flour sold or offered for sale in this state, whether at retail or to a producer, shall have folic acid added at a target of 0.7 milligrams per pound, and shall contain at least 0.5 milligrams per pound.
>
> \(b\) Fresh masa used to make a corn masa product for sale in this state, or sold as dough, shall have folic acid added at a target of 0.4 milligrams per pound, and shall contain at least 0.3 and not more than 0.5 milligrams per pound.
>
> \(c\) The amount contained is the average found by assay of at least five units from one lot, as sold or used, without correction for moisture.
>
> \(d\) Nothing in this section requires or permits more folic acid than federal law allows.

##### 2. Are the exemptions in the right place?

No. Section 3(b) exempts any producer, of any size, that finishes the product where it is sold. Together with dough sold to the consumer, which it also exempts, that is about two-thirds of the fresh masa product sold in this county. A producer’s size should decide, not where its counter is. We would set the line at 250,000 pounds. Shops just above it matter most to the women at most risk: in homes that speak mostly Spanish, 29 percent of the corn masa women eat comes from a tortillería counter, against 6 percent in other homes. Our line covers 12 of the 32 producers here that cook their own corn, and about 85 percent of what they sell in the county. Twenty small shops stay exempt. What we would still miss is their product and the tortillas families bring home from Mexico, which no Texas law can reach. Raising the line to 1,000,000 pounds instead of 500,000 would change nothing here, because no producer that cooks its own corn falls between. We have no figures for other counties.

At the producers’ own cost figures, a shop at our line with two sites would pay about 2.7 cents a pound, or 2 percent of a \$1.35 price. The 6.6 cents you have been quoted is for a 60,000-pound shop, which is exempt under the draft and under ours. We have not confirmed that the shops between 250,000 and 500,000 pounds own a suitable mixer, so we give them an extra year. **Replace Section 3(a) and (b) with:**

> \(a\) Section 2 does not apply to fresh masa made by a producer whose total annual sales of corn masa products, at all locations and in all markets, are less than 250,000 pounds.
>
> \(b\) Fresh masa made by any other producer is subject to Section 2 whether it is sold packaged, over the counter where it was made, to a restaurant, or as dough.

**Replace Section 5 with:**

> \(a\) Sections 2(a) and 4 take effect September 1, 2027. Section 2(b) takes effect September 1, 2028, for producers with annual sales of 500,000 pounds or more, and September 1, 2029, for all others it covers, but not before the department has written confirmation from the United States Food and Drug Administration that folic acid may lawfully be added to fresh masa at that level.
>
> \(b\) On first finding a lot outside the limits in Section 2, the department shall give the producer written notice and 60 days to correct. A lot found outside the limits in the 12 months after those 60 days is adulterated, and the department may assess a civil penalty of not more than \$2,500 for that lot.

##### 3. Is the label right?

No. “Prevents birth defects” promises more than the product can do. A woman would have to eat more than a pound of fortified tortillas a day to get 400 mcg from them. Some mothers who do everything right still have an affected child, and this label would seem to blame them. Federal rules, as we read them (21 CFR 101.79), allow a statement that enough folate **may reduce the risk**, not that a food prevents the defect, and they set how folate is declared. **Replace Section 4 with:**

> \(a\) A packaged corn masa product subject to Section 2 shall list folic acid as an ingredient and declare it in the Nutrition Facts in the form federal law prescribes. A product that does not is misbranded.
>
> \(b\) No statement about birth defects is required. Any such statement shall follow 21 CFR 101.79 and shall not say or imply that the product prevents birth defects.
>
> \(c\) The department shall publish this notice in English and Spanish for display where corn masa products are sold: “Folic acid before and early in pregnancy lowers the chance of some birth defects of the brain and spine. Fortified tortillas help, but they do not supply enough. If you could become pregnant, take 400 micrograms of folic acid every day.”
>
> \(d\) The department shall give clinics guidance on folic acid doses in children’s supplements and on testing older adults for vitamin B12 deficiency.

##### 4. Is there a safety concern for children or older adults?

**Children.** About 11 percent of children aged 1 to 8 are already above the upper level for folic acid (300 mcg a day at ages 1 to 3, 400 at ages 4 to 8). Every one of them in our sample takes a supplement. Our version would raise the figure by about 2 points, to 12.5 percent; Alternative 3 would raise it by almost 3. Among children who take no supplement, we find none above the level under any alternative once day-to-day variation is taken out, and if it is left in, fewer than 1 percent under our version and fewer than 2 percent under Alternative 3. The level for children is scaled down from the adult one, not set from harm seen in children. We still take it seriously, and it is one reason we would not go above 0.7 and 0.4.

A figure of 18.5 percent has been drawn from our survey. We can reproduce it. It counts supplement amounts in dietary folate equivalents as if they were folic acid (1 mcg of folic acid is 1.7 mcg of equivalents). With the units corrected, the same method gives 10.9 percent.

**As drafted, Section 6(b) would suspend the Act in this county on its first day,** for intake the Act did not cause. Suspension county by county would not work either, because flour is milled and sold across the state. Our replacement is under Question 5.

**Older adults.** Between 1 and 2 percent of residents over 50 are above the adult level of 1,000 mcg, today and under our version; the sample is too small to say more. The concern behind that level is that folic acid can correct the anemia of B12 deficiency while nerve damage goes on. The deficiency is real, and our survey did not measure it. The answer is to test for it, which Section 4(d) would support. The Act should keep folic acid as the form, because it is the form shown in trials to prevent these defects.

##### 5. Are the measures of success right, and what can honestly be promised?

**Our surveillance does not show a rise.** It has been cited as showing a 53 percent increase, from 6.1 to 9.4 per 10,000 births. On January 1, 2019, clinics began sending us prenatal diagnoses that we did not have before. Counted the same way in both periods, from delivery records, there were 31 cases in 2015-2018 and 29 in 2020-2023, or 6.1 and 6.4 per 10,000. Numbers this small cannot rule out a modest change either way. The fuller count for 2020-2023 is 43, or 9.4 per 10,000. That is about 11 cases a year, and each one matters.

**What can be promised is modest.** Published research (Wald and others, Lancet, 2001) suggests about 20 percent fewer defects for each extra 200 mcg a day. Applied to our gains, that is about 4 percent, or one affected pregnancy prevented every two to three years in this county. This is the softest number in the letter. It rests on other people’s studies, and the true figure could be near zero or as high as one a year. Nobody should promise that cases will be halved.

**Section 6(c) would end the Act even if it works.** With about 30 cases in three years, cases would have to fall to 15 to meet the test. If the Act did what we expect, it would have less than a 5 percent chance of passing. The report would also come after the 2031 regular session, and the Act would expire before the 2033 one. We would judge the Act on what can be measured: whether the folic acid is in the food, and whether women are getting it. The 15 mcg test below is about half the gain we expect, and a survey the size of ours can detect it. **Replace Section 6 with:**

> \(a\) Not later than December 1, 2032, the department shall report, for El Paso County and for the state: (1) the share of tested lots that met Section 2; (2) the usual intake of folic acid, including supplements, of women 15 through 44 and children one through eight years of age, from a representative survey; (3) folate measured in blood in a sample of women 15 through 44; and (4) the prevalence of neural tube defects in multi-year periods, with confidence intervals, counted the same way in every year and including prenatal diagnoses.
>
> \(b\) If the survey shows that more than 5 percent of children one through eight who take no folic acid supplement have a usual folic acid intake above the Tolerable Upper Intake Level, or that this Act has raised the share of all children of those ages above it by more than 5 percentage points, the commissioner shall by rule lower the levels in Section 2 statewide within 180 days. Food folate that occurs naturally is not counted, and amounts in dietary folate equivalents shall be converted to folic acid.
>
> \(c\) This Act expires September 1, 2033, unless the report finds that at least 80 percent of tested lots met Section 2 and that this Act gives women 15 through 44 in El Paso County, on average, at least 15 more micrograms of folic acid a day.

Thank you for asking for county figures. We would be glad to go through ours with the working group.

Sincerely,

Deborah Parker  
President and CEO, Hueco Valley Health System

## Internal\_note\_to\_L\_Willis\_IN\_HOUSE.docx

[Open the file](output/Internal_note_to_L_Willis_IN_HOUSE.docx) · Word document, 38 KB

**Internal note, not for release. GCR-2026-1187, folic acid in corn masa**

To: Lori Willis, Director, Government and Community Relations. From: Senior Public Health Dietitian, Community Nutrition. October 2026

**Our position:** Alternative 2 with changes: 0.7 mg/lb in flour, 0.4 in fresh masa, and exemption by size only (under 250,000 lb). Women gain 32 mcg a day; 89 percent of their corn masa is reached. **Do not sign on with the Coalition.** It backs a level that we believe federal rules do not allow, misreads our surveillance, and accepts a clause that would end the law.

**Where we part company, and what you can say on the phone**

|                           | **Where and why we differ**                                                                                                                                                                                                                                                                                                                                                                                                                                                | **In a sentence or two**                                                                                                                                                                        |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Producers Association** | Flour: 80 percent is the state; here it is 56, and flour reaches 58 percent of what women eat (46 in Spanish-speaking homes). Children: their 18.5 percent read supplement labels in the wrong unit; corrected, 10.9. Size line: 1,000,000 lb changes nothing here; the on-premises exemption is what matters, and we would end it above 250,000 lb. Label: they accept it, we do not. We agree that fresh masa needs more time.                                           | “Flour is not four in five here. The children over the limit all take supplements. Your 60,000-pound shop is exempt in our version, and fresh masa gets until 2028 or 2029.”                    |
| **Coalition (Ms. Silva)** | The 53 percent rise came from counting prenatal diagnoses from 2019. Like for like it is 6.1 and 6.4. On paper 1.4 mg adds more than our version (42 mcg against 32), and I would concede that. But it brings the average woman to 223 mcg from food, not 400, and family tortillerías, where the women at most risk shop, are left out. We expect about 4 percent fewer cases, not half. “Prevents” overpromises. 6(b) would suspend the Act here at once.                | “We want the same thing. But the rise is a change in how we count, and 6(c) would very likely end the law even if it worked. We will send our own letter.”                                      |
| **Dr. Crawford**          | He would oppose or stay out. Over-50s above 1,000 mcg: about 1.2 percent now (4 of 374 people), 1.6 with our version (5). All take high-dose supplements. Corn masa would add about 39 mcg a day on average. He is right that B12 deficiency is missed; the survey did not measure it, and our letter asks for testing guidance. People with the MTHFR variant do use folic acid, with somewhat lower blood levels, and folic acid is the form the prevention trials used. | “You asked for numbers: one to two in a hundred, with or without the bill, and it is the pills. You are right on B12, and we say so. Methylfolate has not been shown to prevent these defects.” |

**What is weakest in our position**

1.  **Fresh masa may not be lawful to fortify.** The federal rule names flour only. If FDA says no, we are left with Alternative 1: 20 mcg, 58 percent.

2.  **The 250,000 lb line is my judgment.** It adds nine shops; I do not know whether they own a mixer that doses evenly. If you must trade, go back to 500,000 (27 mcg; 77 percent, 64 in Spanish-speaking homes) but keep the on-premises exemption closed.

3.  **The benefit is small and borrowed.** One affected pregnancy every two to three years rests on one published paper, not our data.

4.  **More children go over the limit:** 10.6 to 12.5 percent. All take supplements, but expect that to be the headline.

5.  **Flour or fresh is inferred** from where food was bought. An error moves the flour-only figures (58 could be 49 to 66), hardly ours.

**To confirm before Ms. Parker signs**

- **Counsel:** 21 CFR 172.345 (0.7 cap; silence on fresh masa), 21 CFR 101.79 and the label wording, and the bill text. I worked from memory with nothing to look up. I recall that California’s law sets 0.7 and 0.4; I left it out of the letter. If it checks out, add it.

- **Keoni Sanders:** rerun the workbook, and clear what we release. The step from Alternative 1 to 2 rests on two companies, so the letter gives ranges. The real figures are 27 mcg and 68 percent (34 and 54 in Spanish-speaking homes). Do not quote them, or the 500,000 lb figures above.

- **Me or a librarian:** the Wald paper (Lancet 2001), the upper levels, and the MTHFR and trial statements, against the sources.

- **You and Ms. Parker:** the kitchen supplier disclosure (taken from the Association’s letter; check with purchasing), comfort with the 250,000 lb line, and the date. Ms. Silva wants an answer by the 23rd; tell her before our letter corrects her figure in public.
