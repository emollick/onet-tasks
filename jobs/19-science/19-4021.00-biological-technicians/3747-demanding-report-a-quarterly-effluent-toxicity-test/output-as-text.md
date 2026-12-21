# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PAT-2607-041\_Calculation\_Workbook.xlsx

[Open the file](output/PAT-2607-041_Calculation_Workbook.xlsx) · Excel workbook, 93 KB

**Sheet: Read me**

| PAT-2607-041 calculation workbook |   |
|---|---|
| Draft for QA review. Travels with the test report PAT-2607-041. Cypress Ridge Poultry Company, Outfall 001, NPDES AR0052999. |   |
| Sheet | What it holds |
| How to follow a number | Start at Results (or DMR). Each value is a live link. The last column names the sheet and cell that calculates it, and that sheet reads the bench copies. |
| CD bench, PP bench | The bench workbooks, copied cell for cell. Not altered. |
| WQ daily CD, WQ daily PP | The daily water quality sheets, copied cell for cell. |
| Decisions | Three switches for the C. dubia calls that decide pass or fail, what each alternative would give, and the other exclusions. |
| CD young, PP calc | One row per cup or beaker: what was counted, what was left out and why. |
| CD tests, PP tests | Hypothesis tests, NOEC, LOEC, PMSD, CV, IC25. |
| Samples, Water quality, Ref tox | Holding times, chemistry summaries, NaCl control limits. |
| Salt and trend | Chloride comparison and the nine-quarter history. |
| Acceptability, DMR | Permit criteria and the ten DMR codes. |
| Script output, Script | Statistics that are not live formulas, the software versions, and the script itself. |
| Colors |   |
| Example | Blue text: bench, custody or history entry, as received |
| Example | Yellow: a setting or judgment entered by hand |
| Example | Green: a live result or a value carried forward |
| Example | Purple: value from the Python script, not a formula |
| Not live |   |
|   | Shapiro-Wilk, Dunnett critical values and p values, the Steel test, and the bootstrap limits on the IC25 are script values. They do not move with the switches. The C. dubia NOEC, LOEC, PMSD, CV and IC25 are fully live. |
| Published constants | EPA PMSD bounds (reproduction 13 and 47 %, growth 12 and 30 %) and the half-male block rule are from EPA-821-R-02-013. The manual was not in the job folder, so check these against the laboratory copy at QA review. |

**Sheet: Results**

| Every number in the results section of the report, and where it is calculated |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live links. Follow the last column back to the bench copy. |   |   |   |   |   |   |   |
| Endpoint | 0 % | 32 % | 42 % | 56 % | 75 % | 100 % | Calculated in |
| C. dubia survival, % | 100 | 100 | 100 | 90 | 100 | 30 | CD tests, row 6 on |
| C. dubia survival, Fisher p |   | 1 | 1 | 0.5 | 1 | 0.0015 | CD tests, column E |
| C. dubia females in reproduction analysis | 9 | 8 | 9 | 8 | 9 | 9 | CD tests, column B |
| C. dubia young per female | 26.5556 | 26.5 | 26.2222 | 25 | 23.4444 | 5.7778 | CD tests, column C |
| C. dubia reproduction SD | 1.3333 | 2.3905 | 2.6352 | 2 | 2.7437 | 5.5628 | CD tests, column D |
| C. dubia reproduction CV, % | 5.0209 | 9.0206 | 10.0496 | 8 | 11.7029 | 96.2788 | CD tests, column E |
| C. dubia reduction from control, % |   | 0.2092 | 1.2552 | 5.8577 | 11.7155 | 78.2427 | CD tests, column F |
| C. dubia reproduction p |   | 1 | 1 | 0.3378 | 0.0126 | not tested | CD tests, column J |
| P. promelas survival, % | 97.5 | 90 | 52.5 | 82.5 | 97.5 | 95 | PP tests, column C |
| P. promelas survival CV, % | 5.7335 | 18.1089 | 59.2852 | 25.3533 | 5.7335 | 7.2069 | PP tests, column E |
| P. promelas survival, Dunnett p |   | 0.5339 | 0.0006 | 0.2285 | 0.838 | 0.7353 | Script output; live check in PP tests, column L |
| P. promelas weight per larva exposed, mg | 0.527 | 0.492 | 0.3078 | 0.468 | 0.5083 | 0.4815 | PP tests, column C |
| P. promelas growth SD, mg | 0.04 | 0.0841 | 0.1658 | 0.1006 | 0.0493 | 0.055 | PP tests, column D |
| P. promelas growth CV, % | 7.5838 | 17.0986 | 53.8693 | 21.4854 | 9.6918 | 11.4232 | PP tests, column E |
| P. promelas growth, Dunnett p |   | 0.4707 | not tested | 0.2499 | 0.6367 | 0.3668 | Script output; live check in PP tests, column L |
| P. promelas weight per survivor, mg | 0.5401 | 0.5482 | 0.6173 | 0.5742 | 0.5204 | 0.5058 | PP tests, column P |
| Endpoint | NOEC, % | LOEC, % | IC25, % | PMSD, % | CV for DMR, % |   | Calculated in |
| C. dubia survival | 75 | 100 |   |   |   |   | CD tests K6:K7 |
| C. dubia reproduction | 75 | 100 | 79.9921 | 9.4564 | 11.7029 |   | CD tests I25:I29, G47 |
| P. promelas survival | 32 | 42 |   |   |   |   | PP tests I14:I15 |
| P. promelas growth | 100 | &gt;100 | &gt;100 | 19.2548 | 9.6918 |   | PP tests I34:I37, G54 |

**Sheet: DMR**

| DMR values by permit code, third quarter 2026 |   |   |   |   |
|---|---|---|---|---|
| Live. Key these only after QA review, signature, and the Division's answer on the holding time deviation. Due October 25, 2026 (a Sunday). |   |   |   |   |
| Code | Species | Permit wording | Enter | Where it comes from |
| TLP6C | Pimephales promelas | NOEC for survival below the critical dilution (75 %): 1, otherwise 0 | 1 | Survival NOEC, PP tests I14 |
| TOP6C | Pimephales promelas | NOEC for survival, % effluent | 32 | PP tests I14 |
| TGP6C | Pimephales promelas | NOEC for growth below the critical dilution: 1, otherwise 0 | 0 | Growth NOEC, PP tests I34 |
| TPP6C | Pimephales promelas | NOEC for growth, % effluent | 100 | PP tests I34 |
| TQP6C | Pimephales promelas | Highest CV, control or critical dilution, growth, % | 9.7 | PP tests I37 (75 % effluent) |
| TLP3B | Ceriodaphnia dubia | NOEC for survival below the critical dilution (75 %): 1, otherwise 0 | 0 | Survival NOEC, CD tests K6 |
| TOP3B | Ceriodaphnia dubia | NOEC for survival, % effluent | 75 | CD tests K6 |
| TGP3B | Ceriodaphnia dubia | NOEC for reproduction below the critical dilution: 1, otherwise 0 | 0 | Reproduction NOEC, CD tests I25 |
| TPP3B | Ceriodaphnia dubia | NOEC for reproduction, % effluent | 75 | CD tests I25 |
| TQP3B | Ceriodaphnia dubia | Highest CV, control or critical dilution, reproduction, % | 11.7 | CD tests I29 (75 % effluent) |

**Sheet: Decisions**

| Data handling decisions and switches |   |   |   |   |
|---|---|---|---|---|
| Change a switch (1 = applied, 0 = not applied) and every C. dubia result in this workbook recalculates. Report values are with all three at 1. |   |   |   |   |
| Switch | Setting | Rule | Where it acts | Effect |
| Leave block 7 out of reproduction | 1 | Half or more of the surviving organisms from one mother are male: drop that block from the reproduction analysis at every concentration. Cup 7 was male at 32, 42, 56 and 100 %, 4 of 6. | CD young, column N | Off: reduction at 75 % becomes 14.8 % and the test fails. |
| Leave fourth broods out | 1 | Method 1002.0 counts the first three broods. Control cups 2, 5 and 9 and 32 % cup 8 released a first brood on D3 and a fourth on D7. | CD young, column M | Off: control mean rises to 30.6 and the test fails. |
| Apply the EPA lower PMSD bound (13 %) | 1 | EPA-821-R-02-013 section 10.2.8: a difference from the control no larger than the lower bound is not treated as significant. | CD tests, column N | Off: 75 % counts as different (p = 0.013), NOEC 56 %, the test fails. |
| What each alternative would have given, C. dubia reproduction (from the script; the first four rows can be reproduced with the switches) |   |   |   |   |
| Handling | Control mean | Reduction at 75 %, %; p at 75 % (Bonferroni) | NOEC after the 13 % bound | IC25, % effluent |
| As reported | 26.5556 | 11.7 %; p = 0.013 | 75 % (pass) | 79.9921 |
| Block 7 females kept, males out | 27 | 14.8 %; p = 0.001 | 56 % (fail) | 78.9919 |
| Fourth broods counted, block 7 out | 30.5556 | 23.3 %; p = 0.002 | 42 % (fail) | 75.7469 |
| Fourth broods counted, block 7 females kept | 30.6 | 24.8 %; p &lt; 0.001 | 42 % (fail) | 75.0726 |
| Bench totals as typed, males scored as zero | 30.6 | 24.8 %; p = 0.090 | 42 % (fail) | 46.3333 |
| Last nine young in 75 % cup 4 dropped | 26.5556 | 15.5 %; p = 0.003 | 56 % (fail) | 78.7917 |
| 100 % kept in the comparison (100 % is left out in the report because survival there is already affected) | 26.5556 | 11.7 %; p = 0.098 | 75 % (pass) | 79.9921 |
| Other exclusions and corrections made in this workbook |   |   |   |   |
| Item |   | What was done | Why | Effect on the result |
| C. dubia 32 % cup 6, lost at D4 transfer |   | Left out of survival and reproduction (n = 9) | Lost in handling while alive. Not a death. | None on the NOEC. 32 % survival is 9 of 9. |
| C. dubia 56 % cup 3, male |   | Left out of reproduction, kept in survival | Males do not produce young. 1 of 5 survivors in block 3, so the block stays. | 56 % mean is of females only. |
| C. dubia 75 % cup 4, four release days |   | All 25 young kept | Log D6 and D7: one third brood released across the transfer (4 + 9), not a fourth brood. | Dropping the last nine would give a 15.5 % reduction and a fail. |
| C. dubia 56 % cup 1, 100 % cup 6, dead on D7 with young |   | Young counted, adult counted dead | Young were live in the cup. | None on the NOEC. |
| P. promelas 75-C, nine larvae |   | Survival and weight divided by 9 | Counted as nine three times on D1: loading error. | Over 8 instead: growth p at 75 % is 0.754 against 0.637. No change. |
| P. promelas 42 % growth |   | Left out of the growth comparison | Survival there is significantly lower, so a low weight per larva exposed reflects deaths. Survivors were heavier than controls. | Kept in: 42 % differs (p = 0.002), growth NOEC would be 32 %. |

**Sheet: Acceptability**

| Test acceptability, permit Condition 9 paragraph 3.a |   |   |   |
|---|---|---|---|
| Live. |   |   |   |
| Criterion | Required | Found | Met? |
| C. dubia control survival, % | 80 or more | 100 | yes |
| C. dubia young per surviving control female | 15 or more | 26.5556 | yes |
| C. dubia surviving control females with three broods, % | 60 or more | 100 | yes |
| C. dubia reproduction CV, control, % | 40 or less | 5.0209 | yes |
| C. dubia reproduction CV, 75 %, % | 40 or less | 11.7029 | yes |
| P. promelas control survival, % | 80 or more | 97.5 | yes |
| P. promelas control dry weight per survivor, mg | 0.25 or more | 0.5401 | yes |
| P. promelas survival CV, control, % | 40 or less | 5.7335 | yes |
| P. promelas survival CV, 75 %, % | 40 or less | 5.7335 | yes |
| P. promelas growth CV, control, % | 40 or less | 7.5838 | yes |
| P. promelas growth CV, 75 %, % | 40 or less | 9.6918 | yes |
| First use within 36 h of last aliquot, longest, h | 36 or less | 8.08 | yes |
| Samples 0 to 6 °C, highest, °C | 6 or less | 4 | yes |
| Holding time at any use, longest, h | 72 or less | 80.17 | NO |
| The holding time deviation is the only item not met. The Division decides whether the tests stand (report section 8). |   |   |   |

**Sheet: CD bench**

| C. dubia bench record as received |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied cell for cell from the bench file. Nothing here is corrected. Blue = bench entry. |   |   |   |   |   |   |   |   |   |   |
| PAT-2607-041\_Cdubia\_bench.xlsx  &gt;  Survival and young |   |   |   |   |   |   |   |   |   |   |
| Palarm Aquatic Toxicology, LLC |   |   |   |   |   |   |   |   |   |   |
| PAT-2607-041  C. dubia - daily survival and neonate counts |   |   |   |   |   |   |   |   |   |   |
| Number = live neonates found and removed at that check. D = adult dead (number before D = young in the cup). M = male. L = lost, not found. Blank = no longer on test. |   |   |   |   |   |   |   |   |   |   |
| 0 % effluent (control) |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Neonates counted | Remarks |
| 0 | 1 | 0 | 0 | 0 | 5 | 0 | 10 | 13 | 28 |   |
| 0 | 2 | 0 | 0 | 3 | 10 | 0 | 14 | 11 | 38 |   |
| 0 | 3 | 0 | 0 | 0 | 4 | 0 | 10 | 15 | 29 |   |
| 0 | 4 | 0 | 0 | 0 | 4 | 9 | 0 | 12 | 25 |   |
| 0 | 5 | 0 | 0 | 4 | 10 | 0 | 13 | 13 | 40 |   |
| 0 | 6 | 0 | 0 | 0 | 6 | 0 | 8 | 11 | 25 |   |
| 0 | 7 | 0 | 0 | 0 | 6 | 11 | 0 | 14 | 31 |   |
| 0 | 8 | 0 | 0 | 0 | 4 | 7 | 0 | 15 | 26 |   |
| 0 | 9 | 0 | 0 | 3 | 11 | 0 | 12 | 12 | 38 |   |
| 0 | 10 | 0 | 0 | 0 | 3 | 9 | 0 | 14 | 26 |   |
| 32 % effluent |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Neonates counted | Remarks |
| 32 | 1 | 0 | 0 | 0 | 4 | 8 | 0 | 15 | 27 |   |
| 32 | 2 | 0 | 0 | 0 | 3 | 0 | 11 | 14 | 28 |   |
| 32 | 3 | 0 | 0 | 0 | 5 | 8 | 0 | 12 | 25 |   |
| 32 | 4 | 0 | 0 | 0 | 4 | 0 | 9 | 13 | 26 |   |
| 32 | 5 | 0 | 0 | 0 | 5 | 0 | 7 | 14 | 26 |   |
| 32 | 6 | 0 | 0 | 0 | L |   |   |   | 0 | L - D4 transfer |
| 32 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 32 | 8 | 0 | 0 | 5 | 12 | 0 | 11 | 12 | 40 |   |
| 32 | 9 | 0 | 0 | 0 | 5 | 9 | 0 | 16 | 30 |   |
| 32 | 10 | 0 | 0 | 0 | 3 | 10 | 0 | 9 | 22 |   |
| 42 % effluent |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Neonates counted | Remarks |
| 42 | 1 | 0 | 0 | 0 | 6 | 0 | 9 | 14 | 29 |   |
| 42 | 2 | 0 | 0 | 0 | 4 | 9 | 0 | 16 | 29 |   |
| 42 | 3 | 0 | 0 | 0 | 2 | 9 | 0 | 16 | 27 |   |
| 42 | 4 | 0 | 0 | 0 | 3 | 0 | 8 | 14 | 25 |   |
| 42 | 5 | 0 | 0 | 0 | 4 | 0 | 6 | 12 | 22 |   |
| 42 | 6 | 0 | 0 | 0 | 4 | 8 | 0 | 15 | 27 |   |
| 42 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 42 | 8 | 0 | 0 | 0 | 4 | 0 | 11 | 14 | 29 |   |
| 42 | 9 | 0 | 0 | 0 | 3 | 9 | 0 | 13 | 25 |   |
| 42 | 10 | 0 | 0 | 0 | 5 | 7 | 0 | 11 | 23 |   |
| 56 % effluent |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Neonates counted | Remarks |
| 56 | 1 | 0 | 0 | 0 | 4 | 0 | 7 | 11D | 22 |   |
| 56 | 2 | 0 | 0 | 0 | 4 | 0 | 8 | 14 | 26 |   |
| 56 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 56 | 4 | 0 | 0 | 0 | 4 | 9 | 0 | 14 | 27 |   |
| 56 | 5 | 0 | 0 | 0 | 5 | 9 | 0 | 13 | 27 |   |
| 56 | 6 | 0 | 0 | 0 | 4 | 0 | 8 | 11 | 23 |   |
| 56 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 56 | 8 | 0 | 0 | 0 | 4 | 8 | 0 | 11 | 23 |   |
| 56 | 9 | 0 | 0 | 0 | 5 | 0 | 9 | 12 | 26 |   |
| 56 | 10 | 0 | 0 | 0 | 4 | 0 | 11 | 11 | 26 |   |
| 75 % effluent |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Neonates counted | Remarks |
| 75 | 1 | 0 | 0 | 0 | 4 | 6 | 0 | 10 | 20 |   |
| 75 | 2 | 0 | 0 | 0 | 5 | 9 | 0 | 13 | 27 |   |
| 75 | 3 | 0 | 0 | 0 | 4 | 5 | 0 | 10 | 19 |   |
| 75 | 4 | 0 | 0 | 0 | 4 | 8 | 4 | 9 | 25 | see log D6, D7 |

… (47 more rows in the original file)

**Sheet: CD young**

| C. dubia: young in the first three broods, cup by cup |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the bench copy. Column L (yellow) is the only judgment entered by hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Cup / block | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Bench total | Release days | Same brood split over two checks | Fourth-brood young removed | In reproduction? (1/0) | Young, first three broods | Sex |
| 0 | 1 | 0 | 0 | 0 | 5 | 0 | 10 | 13 | 28 | 3 | 0 | 0 | 1 | 28 | F |
| 0 | 2 | 0 | 0 | 3 | 10 | 0 | 14 | 11 | 38 | 4 | 0 | 11 | 1 | 27 | F |
| 0 | 3 | 0 | 0 | 0 | 4 | 0 | 10 | 15 | 29 | 3 | 0 | 0 | 1 | 29 | F |
| 0 | 4 | 0 | 0 | 0 | 4 | 9 | 0 | 12 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 0 | 5 | 0 | 0 | 4 | 10 | 0 | 13 | 13 | 40 | 4 | 0 | 13 | 1 | 27 | F |
| 0 | 6 | 0 | 0 | 0 | 6 | 0 | 8 | 11 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 0 | 7 | 0 | 0 | 0 | 6 | 11 | 0 | 14 | 31 | 3 | 0 | 0 | 0 | 31 | F |
| 0 | 8 | 0 | 0 | 0 | 4 | 7 | 0 | 15 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 0 | 9 | 0 | 0 | 3 | 11 | 0 | 12 | 12 | 38 | 4 | 0 | 12 | 1 | 26 | F |
| 0 | 10 | 0 | 0 | 0 | 3 | 9 | 0 | 14 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 32 | 1 | 0 | 0 | 0 | 4 | 8 | 0 | 15 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 32 | 2 | 0 | 0 | 0 | 3 | 0 | 11 | 14 | 28 | 3 | 0 | 0 | 1 | 28 | F |
| 32 | 3 | 0 | 0 | 0 | 5 | 8 | 0 | 12 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 32 | 4 | 0 | 0 | 0 | 4 | 0 | 9 | 13 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 32 | 5 | 0 | 0 | 0 | 5 | 0 | 7 | 14 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 32 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | F |
| 32 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 32 | 8 | 0 | 0 | 5 | 12 | 0 | 11 | 12 | 40 | 4 | 0 | 12 | 1 | 28 | F |
| 32 | 9 | 0 | 0 | 0 | 5 | 9 | 0 | 16 | 30 | 3 | 0 | 0 | 1 | 30 | F |
| 32 | 10 | 0 | 0 | 0 | 3 | 10 | 0 | 9 | 22 | 3 | 0 | 0 | 1 | 22 | F |
| 42 | 1 | 0 | 0 | 0 | 6 | 0 | 9 | 14 | 29 | 3 | 0 | 0 | 1 | 29 | F |
| 42 | 2 | 0 | 0 | 0 | 4 | 9 | 0 | 16 | 29 | 3 | 0 | 0 | 1 | 29 | F |
| 42 | 3 | 0 | 0 | 0 | 2 | 9 | 0 | 16 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 42 | 4 | 0 | 0 | 0 | 3 | 0 | 8 | 14 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 42 | 5 | 0 | 0 | 0 | 4 | 0 | 6 | 12 | 22 | 3 | 0 | 0 | 1 | 22 | F |
| 42 | 6 | 0 | 0 | 0 | 4 | 8 | 0 | 15 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 42 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 42 | 8 | 0 | 0 | 0 | 4 | 0 | 11 | 14 | 29 | 3 | 0 | 0 | 1 | 29 | F |
| 42 | 9 | 0 | 0 | 0 | 3 | 9 | 0 | 13 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 42 | 10 | 0 | 0 | 0 | 5 | 7 | 0 | 11 | 23 | 3 | 0 | 0 | 1 | 23 | F |
| 56 | 1 | 0 | 0 | 0 | 4 | 0 | 7 | 11 | 22 | 3 | 0 | 0 | 1 | 22 | F |
| 56 | 2 | 0 | 0 | 0 | 4 | 0 | 8 | 14 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 56 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 56 | 4 | 0 | 0 | 0 | 4 | 9 | 0 | 14 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 56 | 5 | 0 | 0 | 0 | 5 | 9 | 0 | 13 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 56 | 6 | 0 | 0 | 0 | 4 | 0 | 8 | 11 | 23 | 3 | 0 | 0 | 1 | 23 | F |
| 56 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |
| 56 | 8 | 0 | 0 | 0 | 4 | 8 | 0 | 11 | 23 | 3 | 0 | 0 | 1 | 23 | F |
| 56 | 9 | 0 | 0 | 0 | 5 | 0 | 9 | 12 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 56 | 10 | 0 | 0 | 0 | 4 | 0 | 11 | 11 | 26 | 3 | 0 | 0 | 1 | 26 | F |
| 75 | 1 | 0 | 0 | 0 | 4 | 6 | 0 | 10 | 20 | 3 | 0 | 0 | 1 | 20 | F |
| 75 | 2 | 0 | 0 | 0 | 5 | 9 | 0 | 13 | 27 | 3 | 0 | 0 | 1 | 27 | F |
| 75 | 3 | 0 | 0 | 0 | 4 | 5 | 0 | 10 | 19 | 3 | 0 | 0 | 1 | 19 | F |
| 75 | 4 | 0 | 0 | 0 | 4 | 8 | 4 | 9 | 25 | 4 | 1 | 0 | 1 | 25 | F |
| 75 | 5 | 0 | 0 | 0 | 5 | 0 | 8 | 12 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 75 | 6 | 0 | 0 | 0 | 4 | 8 | 0 | 13 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 75 | 7 | 0 | 0 | 0 | 3 | 0 | 6 | 10 | 19 | 3 | 0 | 0 | 0 | 19 | F |
| 75 | 8 | 0 | 0 | 0 | 3 | 0 | 7 | 14 | 24 | 3 | 0 | 0 | 1 | 24 | F |
| 75 | 9 | 0 | 0 | 0 | 4 | 8 | 0 | 13 | 25 | 3 | 0 | 0 | 1 | 25 | F |
| 75 | 10 | 0 | 0 | 0 | 3 | 0 | 8 | 10 | 21 | 3 | 0 | 0 | 1 | 21 | F |
| 100 | 1 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 1 | 3 | F |
| 100 | 2 | 0 | 0 | 0 | 0 | 4 | 5 | 6 | 15 | 3 | 0 | 0 | 1 | 15 | F |
| 100 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | F |
| 100 | 4 | 0 | 0 | 0 | 2 | 5 | 0 | 0 | 7 | 2 | 0 | 0 | 1 | 7 | F |
| 100 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | F |
| 100 | 6 | 0 | 0 | 0 | 0 | 3 | 4 | 0 | 7 | 2 | 0 | 0 | 1 | 7 | F |
| 100 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M |

… (15 more rows and more columns in the original file)

**Sheet: CD tests**

| C. dubia: survival and reproduction tests, PMSD and IC25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All live. Survival: Fisher exact, one-tailed. Reproduction: t tests with Bonferroni adjustment (unequal group sizes), one-tailed, alpha 0.05. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survival (males kept, the lost animal left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Exposed | Alive D7 | Survival % | Fisher p | Significant? | No effect here and below? |   |   |   |   |   |   |   |   |
| 0 | 10 | 10 | 100 |   |   | 1 |   | Survival NOEC, % |   | 75 |   |   |   |   |
| 32 | 9 | 9 | 100 | 1 | no | 1 |   | Survival LOEC, % |   | 100 |   |   |   |   |
| 42 | 10 | 10 | 100 | 1 | no | 1 |   | LC50 by straight line between tested concentrations, % (for the salt comparison only) |   | 92.8571 |   |   |   |   |
| 56 | 10 | 9 | 90 | 0.5 | no | 1 |   |   |   |   |   |   |   |   |
| 75 | 10 | 10 | 100 | 1 | no | 1 |   |   |   |   |   |   |   |   |
| 100 | 10 | 3 | 30 | 0.0015 | yes | 0 |   |   |   |   |   |   |   |   |
| Reproduction: young per female in the first three broods |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Females | Mean | SD | CV % | Reduction from control % | In the comparison? (survival not affected) | Sum of squares | t | p, one-tailed, Bonferroni | Significant? | PMSD % | Over the 13 % bound? | Treated as different? | No effect here and below? |
| 0 | 9 | 26.5556 | 1.3333 | 5.0209 | 0 | 1 | 14.2222 |   |   |   |   |   |   | 1 |
| 32 | 8 | 26.5 | 2.3905 | 9.0206 | 0.2092 | 1 | 40 | 0.0501 | 1 | no | 9.7475 | no | no | 1 |
| 42 | 9 | 26.2222 | 2.6352 | 10.0496 | 1.2552 | 1 | 55.5556 | 0.3098 | 1 | no | 9.4564 | no | no | 1 |
| 56 | 8 | 25 | 2 | 8 | 5.8577 | 1 | 28 | 1.4024 | 0.3378 | no | 9.7475 | no | no | 1 |
| 75 | 9 | 23.4444 | 2.7437 | 11.7029 | 11.7155 | 1 | 60.2222 | 2.8912 | 0.0126 | yes | 9.4564 | no | no | 1 |
| 100 | 9 | 5.7778 | 5.5628 | 96.2788 | 78.2427 | 0 | 247.556 | 19.3092 | not tested | not tested |   | yes | yes (survival) | 0 |
| Comparisons, k |   | 4 |   | Reproduction NOEC, % |   |   |   | 75 |   |   |   |   |   |   |
| Error mean square |   | 5.2105 |   | Reproduction LOEC, % |   |   |   | 100 |   |   |   |   |   |   |
| Error df |   | 38 |   | NOEC without the 13 % bound, % |   |   |   | 56 |   |   |   |   |   |   |
| Critical t, one-tailed, alpha 0.05/k |   | 2.3337 |   | PMSD at the critical dilution, % |   |   |   | 9.4564 |   |   |   |   |   |   |
| EPA lower PMSD bound, % |   | 13 |   | CV for DMR: higher of control and 75 %, % |   |   |   | 11.7029 |   |   |   |   |   |   |
| EPA upper PMSD bound, % |   | 47 |   | Margin under the 13 % bound at 75 %, points |   |   |   | 1.2845 |   |   |   |   |   |   |
| Bartlett chi-square |   | 4.3365 |   |   |   |   |   |   |   |   |   |   |   |   |
| Bartlett p (equal variance if &gt; 0.01) |   | 0.3624 |   |   |   |   |   |   |   |   |   |   |   |   |
| Shapiro-Wilk p (normal if &gt; 0.01) |   | 0.0966 |   |   |   |   |   |   |   |   |   |   |   |   |
| IC25 for reproduction: linear interpolation with monotone smoothing (all six concentrations) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled mean, from \\ to | 0 % | 32 % | 42 % | 56 % | 75 % | 100 % |   | Highest pooled mean to the right | 0 % | 32 % | 42 % | 56 % | 75 % | 100 % |
| 0 | 26.5556 | 26.5294 | 26.4231 | 26.0882 | 25.5349 | 22.1154 |   | 0 | 26.5556 | 26.5294 | 26.4231 | 26.0882 | 25.5349 | 22.1154 |
| 32 |   | 26.5 | 26.3529 | 25.92 | 25.2647 | 21.186 |   | 32 |   | 26.5 | 26.3529 | 25.92 | 25.2647 | 21.186 |
| 42 |   |   | 26.2222 | 25.6471 | 24.8846 | 19.9714 |   | 42 |   |   | 26.2222 | 25.6471 | 24.8846 | 19.9714 |
| 56 |   |   |   | 25 | 24.1765 | 17.8077 |   | 56 |   |   |   | 25 | 24.1765 | 17.8077 |
| 75 |   |   |   |   | 23.4444 | 14.6111 |   | 75 |   |   |   |   | 23.4444 | 14.6111 |
| 100 |   |   |   |   |   | 5.7778 |   | 100 |   |   |   |   |   | 5.7778 |
| Conc. % | Observed mean | Smoothed mean | Crossing, % |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 26.5556 | 26.5556 |   |   | 75 % of control | 19.9167 |   |   |   |   |   |   |   |   |
| 32 | 26.5 | 26.5 |   |   | IC25, % | 79.9921 |   |   |   |   |   |   |   |   |
| 42 | 26.2222 | 26.2222 |   |   | 95 % limits, low | 77.4055 |   |   |   |   |   |   |   |   |
| 56 | 25 | 25 |   |   | 95 % limits, high | 82.0485 |   |   |   |   |   |   |   |   |
| 75 | 23.4444 | 23.4444 | 79.9921 |   |   |   |   |   |   |   |   |   |   |   |
| 100 | 5.7778 | 5.7778 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: PP bench**

| P. promelas bench record as received |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied cell for cell from the bench file. Nothing here is corrected. Blue = bench entry. |   |   |   |   |   |   |   |   |   |   |
| PAT-2607-041\_Ppromelas\_bench.xlsx  &gt;  Daily survival |   |   |   |   |   |   |   |   |   |   |
| Palarm Aquatic Toxicology, LLC |   |   |   |   |   |   |   |   |   |   |
| PAT-2607-041  P. promelas - live larvae at each daily check |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Beaker | Stocked per template | D1 07/15 | D2 07/16 | D3 07/17 | D4 07/18 | D5 07/19 | D6 07/20 | D7 07/21 | Remarks |
| 0 | A | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 0 | B | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 0 | C | 8 | 8 | 8 | 8 | 8 | 8 | 7 | 7 |   |
| 0 | D | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 0 | E | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 32 | A | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 32 | B | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 32 | C | 8 | 8 | 8 | 8 | 7 | 6 | 5 | 5 | morts D4 to D6 |
| 32 | D | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 32 | E | 8 | 8 | 8 | 8 | 8 | 8 | 7 | 7 |   |
| 42 | A | 8 | 8 | 8 | 8 | 8 | 7 | 6 | 6 |   |
| 42 | B | 8 | 8 | 8 | 7 | 5 | 3 | 2 | 2 | morts D3 to D6 |
| 42 | C | 8 | 8 | 8 | 8 | 8 | 7 | 7 | 6 |   |
| 42 | D | 8 | 8 | 8 | 8 | 5 | 2 | 1 | 1 | morts D4 to D6 |
| 42 | E | 8 | 8 | 8 | 8 | 7 | 7 | 6 | 6 |   |
| 56 | A | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 56 | B | 8 | 8 | 8 | 8 | 8 | 7 | 7 | 7 |   |
| 56 | C | 8 | 8 | 8 | 8 | 6 | 5 | 4 | 4 | morts D4 to D6 |
| 56 | D | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 56 | E | 8 | 8 | 8 | 8 | 7 | 7 | 6 | 6 |   |
| 75 | A | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 75 | B | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 75 | C | 8 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | see log D1 |
| 75 | D | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 7 |   |
| 75 | E | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 100 | A | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 100 | B | 8 | 8 | 8 | 8 | 8 | 8 | 7 | 7 |   |
| 100 | C | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 100 | D | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |
| 100 | E | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 7 |   |
| PAT-2607-041\_Ppromelas\_bench.xlsx  &gt;  Dry weights |   |   |   |   |   |   |   |   |   |   |
| Palarm Aquatic Toxicology, LLC |   |   |   |   |   |   |   |   |   |   |
| PAT-2607-041  P. promelas - pan weights, mg, balance AB-3 |   |   |   |   |   |   |   |   |   |   |
| Pan | Conc. % | Beaker | Empty pan, mg | Pan + dry larvae, mg | Larvae on pan |   |   |   |   |   |
| 1 | 0 | A | 1015.98 | 1020.23 | 8 |   |   |   |   |   |
| 2 | 0 | B | 1001.86 | 1006.32 | 8 |   |   |   |   |   |
| 3 | 0 | C | 1028.85 | 1032.51 | 7 |   |   |   |   |   |
| 4 | 0 | D | 1004.89 | 1009.23 | 8 |   |   |   |   |   |
| 5 | 0 | E | 1019.66 | 1024.03 | 8 |   |   |   |   |   |
| 6 | 32 | A | 1016.34 | 1020.82 | 8 |   |   |   |   |   |
| 7 | 32 | B | 1009.26 | 1013.58 | 8 |   |   |   |   |   |
| 8 | 32 | C | 1024.64 | 1027.52 | 5 |   |   |   |   |   |
| 9 | 32 | D | 1016.37 | 1020.72 | 8 |   |   |   |   |   |
| 10 | 32 | E | 1017.47 | 1021.12 | 7 |   |   |   |   |   |
| 11 | 42 | A | 1007.14 | 1010.63 | 6 |   |   |   |   |   |
| 12 | 42 | B | 1015.51 | 1016.89 | 2 |   |   |   |   |   |
| 13 | 42 | C | 1018.75 | 1022.1 | 6 |   |   |   |   |   |
| 14 | 42 | D | 1025.07 | 1025.76 | 1 |   |   |   |   |   |
| 15 | 42 | E | 1004.86 | 1008.26 | 6 |   |   |   |   |   |
| 16 | 56 | A | 1009.31 | 1013.83 | 8 |   |   |   |   |   |
| 17 | 56 | B | 1027.88 | 1031.58 | 7 |   |   |   |   |   |
| 18 | 56 | C | 1005.43 | 1007.99 | 4 |   |   |   |   |   |
| 19 | 56 | D | 1007.07 | 1011.53 | 8 |   |   |   |   |   |
| 20 | 56 | E | 1007.51 | 1010.99 | 6 |   |   |   |   |   |

… (42 more rows in the original file)

**Sheet: PP calc**

| P. promelas: survival, transformed survival and weights, beaker by beaker |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the bench copy. Number exposed is the D1 count, which is 9 in 75-C. |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Beaker | Exposed | Alive D7 | Survival | Arcsine square root | Larvae on pan | Pan count agrees? | Net dry weight, mg | Weight per larva exposed, mg | Weight per survivor, mg | Note |
| 0 | A | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.25 | 0.5312 | 0.5312 |   |
| 0 | B | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.46 | 0.5575 | 0.5575 |   |
| 0 | C | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.66 | 0.4575 | 0.5229 |   |
| 0 | D | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.34 | 0.5425 | 0.5425 |   |
| 0 | E | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.37 | 0.5463 | 0.5463 |   |
| 32 | A | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.48 | 0.56 | 0.56 |   |
| 32 | B | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.32 | 0.54 | 0.54 |   |
| 32 | C | 8 | 5 | 0.625 | 0.9117 | 5 | yes | 2.88 | 0.36 | 0.576 |   |
| 32 | D | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.35 | 0.5438 | 0.5438 |   |
| 32 | E | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.65 | 0.4562 | 0.5214 |   |
| 42 | A | 8 | 6 | 0.75 | 1.0472 | 6 | yes | 3.49 | 0.4363 | 0.5817 |   |
| 42 | B | 8 | 2 | 0.25 | 0.5236 | 2 | yes | 1.38 | 0.1725 | 0.69 |   |
| 42 | C | 8 | 6 | 0.75 | 1.0472 | 6 | yes | 3.35 | 0.4188 | 0.5583 |   |
| 42 | D | 8 | 1 | 0.125 | 0.3614 | 1 | yes | 0.69 | 0.0863 | 0.69 |   |
| 42 | E | 8 | 6 | 0.75 | 1.0472 | 6 | yes | 3.4 | 0.425 | 0.5667 |   |
| 56 | A | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.52 | 0.565 | 0.565 |   |
| 56 | B | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.7 | 0.4625 | 0.5286 |   |
| 56 | C | 8 | 4 | 0.5 | 0.7854 | 4 | yes | 2.56 | 0.32 | 0.64 |   |
| 56 | D | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.46 | 0.5575 | 0.5575 |   |
| 56 | E | 8 | 6 | 0.75 | 1.0472 | 6 | yes | 3.48 | 0.435 | 0.58 |   |
| 75 | A | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.24 | 0.53 | 0.53 |   |
| 75 | B | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.37 | 0.5463 | 0.5463 |   |
| 75 | C | 9 | 9 | 1 | 1.4033 | 9 | yes | 4.57 | 0.5078 | 0.5078 | Nine larvae loaded (log D1) |
| 75 | D | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.39 | 0.4237 | 0.4843 |   |
| 75 | E | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.27 | 0.5337 | 0.5337 |   |
| 100 | A | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.23 | 0.5288 | 0.5288 |   |
| 100 | B | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.58 | 0.4475 | 0.5114 |   |
| 100 | C | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.15 | 0.5187 | 0.5187 |   |
| 100 | D | 8 | 8 | 1 | 1.3931 | 8 | yes | 4.09 | 0.5113 | 0.5113 |   |
| 100 | E | 8 | 7 | 0.875 | 1.2094 | 7 | yes | 3.21 | 0.4013 | 0.4586 |   |
| Blank pans changed by |   |   |   |   |   |   |   | 0.01 | -0.01 | mg. No blank correction. |   |

**Sheet: PP tests**

| P. promelas: survival and growth tests, PMSD and IC25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dunnett, one-tailed, alpha 0.05. Purple cells (Dunnett critical value and p, Shapiro-Wilk, Steel) come from the script; Bonferroni p is a live cross-check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survival (tested on the arcsine square root scale) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Beakers | Mean survival % | SD | CV % | Reduction from control % | In the comparison? | Mean, test scale | Sum of squares, test scale | t | Dunnett p (script) | Live check: Bonferroni p | Significant? | PMSD % | No effect here and below? | Alive of exposed |
| 0 | 5 | 97.5 | 5.5902 | 5.7335 | 0 | 1 | 1.3564 | 0.027 |   |   |   |   |   | 1 | 39 of 40 |
| 32 | 5 | 90 | 16.298 | 18.1089 | 7.6923 | 1 | 1.2601 | 0.177 | 0.7501 | 0.5339 | 1 | no |   | 1 | 36 of 40 |
| 42 | 5 | 52.5 | 31.1247 | 59.2852 | 46.1538 | 1 | 0.8053 | 0.452 | 4.2937 | 0.0006 | 0.0006 | yes |   | 0 | 21 of 40 |
| 56 | 5 | 82.5 | 20.9165 | 25.3533 | 15.3846 | 1 | 1.1656 | 0.264 | 1.486 | 0.2285 | 0.3757 | no |   | 0 | 33 of 40 |
| 75 | 5 | 97.5 | 5.5902 | 5.7335 | 0 | 1 | 1.3584 | 0.0278 | -0.016 | 0.838 | 1 | no |   | 0 | 40 of 41 |
| 100 | 5 | 95 | 6.8465 | 7.2069 | 2.5641 | 1 | 1.3196 | 0.0405 | 0.2862 | 0.7353 | 1 | no |   | 0 | 38 of 40 |
| Comparisons, k |   | 5 |   | Survival NOEC, % |   |   |   | 32 |   |   |   |   |   |   |   |
| Error mean square |   | 0.0412 |   | Survival LOEC, % |   |   |   | 42 |   |   |   |   |   |   |   |
| Error df |   | 24 |   | Steel many-one rank sum at 42 % (n = 5; lowest possible is 15) |   |   |   | 15 |   |   |   |   |   |   |   |
| Dunnett critical value |   | 2.3617 |   | Steel p at 42 % (permutation) |   |   |   | 0.0067 |   |   |   |   |   |   |   |
| Bartlett chi-square |   | 12.532 |   | Survival at least 80 % at 75 % and all lower? |   |   |   | no |   |   |   |   |   |   |   |
| Bartlett p (equal variance if &gt; 0.01) |   | 0.0282 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shapiro-Wilk p (normal if &gt; 0.01) |   | 0.0131 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth: dry weight per larva exposed (42 % left out because survival there is significantly lower) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conc. % | Beakers | Mean per larva exposed, mg | SD | CV % | Reduction from control % | In the comparison? | Mean, test scale | Sum of squares, test scale | t | Dunnett p (script) | Live check: Bonferroni p | Significant? | PMSD % | No effect here and below? | Mean per survivor, mg |
| 0 | 5 | 0.527 | 0.04 | 7.5838 | 0 | 1 | 0.527 | 0.0064 |   |   |   |   |   | 1 | 0.5401 |
| 32 | 5 | 0.492 | 0.0841 | 17.0986 | 6.6414 | 1 | 0.492 | 0.0283 | 0.7948 | 0.4707 | 0.8721 | no | 19.2548 | 1 | 0.5482 |
| 42 | 5 | 0.3078 | 0.1658 | 53.8693 | 41.6034 | 0 | 0.3078 | 0.1099 |   | not tested | not tested | not tested |   | 1 | 0.6173 |
| 56 | 5 | 0.468 | 0.1006 | 21.4854 | 11.1954 | 1 | 0.468 | 0.0404 | 1.3399 | 0.2499 | 0.3906 | no | 19.2548 | 1 | 0.5742 |
| 75 | 5 | 0.5083 | 0.0493 | 9.6918 | 3.5473 | 1 | 0.5083 | 0.0097 | 0.4245 | 0.6367 | 1 | no | 19.2548 | 1 | 0.5204 |
| 100 | 5 | 0.4815 | 0.055 | 11.4232 | 8.6338 | 1 | 0.4815 | 0.0121 | 1.0333 | 0.3668 | 0.6276 | no | 19.2548 | 1 | 0.5058 |
| Comparisons, k |   | 4 |   | Growth NOEC, % |   |   |   | 100 |   |   |   |   |   |   |   |
| Error mean square |   | 0.0048 |   | Growth LOEC, % |   |   |   | &gt;100 |   |   |   |   |   |   |   |
| Error df |   | 20 |   | PMSD at the critical dilution, % (EPA bounds 12 to 30) |   |   |   | 19.2548 |   |   |   |   |   |   |   |
| Dunnett critical value |   | 2.3044 |   | CV for DMR: higher of control and 75 %, % |   |   |   | 9.6918 |   |   |   |   |   |   |   |
| Bartlett chi-square |   | 4.2176 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bartlett p (equal variance if &gt; 0.01) |   | 0.3774 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shapiro-Wilk p (normal if &gt; 0.01) |   | 0.1092 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IC25 for growth: linear interpolation with monotone smoothing (all six concentrations) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pooled mean, from \\ to | 0 % | 32 % | 42 % | 56 % | 75 % | 100 % |   | Highest pooled mean to the right | 0 % | 32 % | 42 % | 56 % | 75 % | 100 % |   |
| 0 | 0.527 | 0.5095 | 0.4423 | 0.4487 | 0.4606 | 0.4641 |   | 0 | 0.527 | 0.5095 | 0.4641 | 0.4641 | 0.4641 | 0.4641 |   |
| 32 |   | 0.492 | 0.3999 | 0.4226 | 0.444 | 0.4515 |   | 32 |   | 0.492 | 0.4515 | 0.4515 | 0.4515 | 0.4515 |   |
| 42 |   |   | 0.3078 | 0.3879 | 0.428 | 0.4414 |   | 42 |   |   | 0.4414 | 0.4414 | 0.4414 | 0.4414 |   |
| 56 |   |   |   | 0.468 | 0.4882 | 0.4859 |   | 56 |   |   |   | 0.4882 | 0.4882 | 0.4859 |   |
| 75 |   |   |   |   | 0.5083 | 0.4949 |   | 75 |   |   |   |   | 0.5083 | 0.4949 |   |
| 100 |   |   |   |   |   | 0.4815 |   | 100 |   |   |   |   |   | 0.4815 |   |
| Conc. % | Observed mean | Smoothed mean | Crossing, % |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 0.527 | 0.527 |   |   | 75 % of control | 0.3953 |   |   |   |   |   |   |   |   |   |
| 32 | 0.492 | 0.492 |   |   | IC25, % | &gt;100 |   |   |   |   |   |   |   |   |   |
| 42 | 0.3078 | 0.4414 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 | 0.468 | 0.4414 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 75 | 0.5083 | 0.4414 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 100 | 0.4815 | 0.4414 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Samples**

| Sample receipt and holding time at every use |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Times from the chain of custody and the two renewal sheets. Permit: 36 h to first use (start of test), 72 h maximum, 0 to 6 °C, counted from the last aliquot. |   |   |   |   |   |   |   |   |
| Sample | Composite start | Last aliquot | Sampler °C | Received | Receipt °C | Aliquots | 0 to 6 °C? |   |
| 26-0713-A | 2026-07-13 07:00 | 2026-07-14 07:00 | 2.8 | 2026-07-14 09:05 | 3.1 | 24 of 24 | yes |   |
| 26-0715-B | 2026-07-15 07:00 | 2026-07-16 07:00 | 3 | 2026-07-16 09:20 | 2.4 | 24 of 24 | yes |   |
| 26-0716-C | 2026-07-16 07:00 | 2026-07-17 07:00 | 3.3 | 2026-07-17 09:10 | 4 | 24 of 24 | yes |   |
| Test day | Sample used | C. dubia, time used | C. dubia, h held | Within 72 h? |   | P. promelas, time used | P. promelas, h held | Within 72 h? |
| D0 | 26-0713-A | 2026-07-14 14:10 | 7.17 | yes |   | 2026-07-14 15:05 | 8.08 | yes |
| D1 | 26-0713-A | 2026-07-15 14:00 | 31 | yes |   | 2026-07-15 15:10 | 32.17 | yes |
| D2 | 26-0715-B | 2026-07-16 14:15 | 7.25 | yes |   | 2026-07-16 15:20 | 8.33 | yes |
| D3 | 26-0715-B | 2026-07-17 13:55 | 30.92 | yes |   | 2026-07-17 14:50 | 31.83 | yes |
| D4 | 26-0716-C | 2026-07-18 10:30 | 27.5 | yes |   | 2026-07-18 11:40 | 28.67 | yes |
| D5 | 26-0716-C | 2026-07-19 10:45 | 51.75 | yes |   | 2026-07-19 11:50 | 52.83 | yes |
| D6 | 26-0716-C | 2026-07-20 13:50 | 78.83 | NO |   | 2026-07-20 15:10 | 80.17 | NO |
| 26-0716-C passed 72 h at 07:00 on Monday 07/20. Both D6 renewals used it after that. See report section 8. |   |   |   |   |   |   |   |   |

… (7 more sheets in the original file: Water quality, WQ daily CD, WQ daily PP, Ref tox, Salt and trend, Script output, Script)

## PAT-2607-041\_Chronic\_WET\_Report.docx

[Open the file](output/PAT-2607-041_Chronic_WET_Report.docx) · Word document, 436 KB

Cypress Ridge Poultry Company, Perry County plant. Outfall 001. Tests run July 14 to 21, 2026.

#### 1. Summary for the plant

**The plant did not pass the July test. The fathead minnow part failed on survival. The water flea part passed, but only just.** The two results have different causes, so they need different fixes. (The permit uses these two animals as stand-ins for stream life.)

##### Did we pass, for each animal?

[TABLE]

Table 1. July 2026 results. The permit judges every mix up to 75 % effluent.

##### Is the brine line showing up, and should we worry about October?

- **The fish failure does not look like brine.** The fish did well in undiluted effluent, where salt is highest, and milder versions of the same pattern showed up in July 2024 and July 2025, before the brine line existed. It looks like an infection carried in warm-weather effluent. We have not proved that.

- **The water fleas are reacting to salt.** The effluent is 1.8 times as salty as in July 2024. The brine line is the leading suspect for the jump since spring, but more than a third of the two-year rise came before it started, so something else was adding salt as well.

- **Yes, worry about October.** At today's salt level the water flea test could go either way. If salt rises about 7 % more, expect a failure.

- **Haul the brine or build a bigger basin?** The results point toward keeping salt out, which hauling does. A basin evens salt out but does not remove it. Price the hauling, hold the basin, and commit to neither until the two checks in section 10 are back.

##### What do we have to do next, and by when?

| **By**                         | **What**                                                                                                                                                                                                       |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon, August 3**              | Write to the Division about the fish failure. The permit gives five business days from the day you receive the signed report. August 3 is right if it arrives Monday, July 27, and safe if it arrives later.   |
| **August, September, October** | Retest the fathead minnow once each month. October also counts as the regular quarterly test. **If any one retest fails, the permit requires a Toxicity Reduction Evaluation,** a formal search for the cause. |
| **Before the August sample**   | Get UV bank B back in service.                                                                                                                                                                                 |
| **Fri, October 23**            | File the quarterly Discharge Monitoring Report (DMR). It is due October 25, a Sunday. The numbers are in section 11.                                                                                           |

Table 2. Next steps and dates.

**One caution.** On July 20 the lab used the third sample 7 to 8 hours past the permit's 72-hour limit. That was our scheduling, not the plant's. We believe the results stand, but the Division decides. If it says no, both animals must be tested again by September 30. We suggest running both in August to cover that.

#### 2. Facility, permit, outfall and test identification

[TABLE]

Table 3. Identification.

#### 3. Samples: collection, receipt, storage and use

Three 24-hour flow-weighted composites were taken from a refrigerated sampler after UV and post-aeration, before the Parshall flume. All arrived on ice with seals intact and were stored at 3 °C in the dark. No sample was treated, and none needed dechlorination.

| **Sample**    | **Composite start** | **Last aliquot** | **Aliquots** | **Sampler °C** | **Received**    | **Receipt °C** |
|---------------|---------------------|------------------|--------------|----------------|-----------------|----------------|
| **26-0713-A** | Mon 07/13 07:00     | Tue 07/14 07:00  | 24 of 24     | 2.8            | Tue 07/14 09:05 | 3.1            |
| **26-0715-B** | Wed 07/15 07:00     | Thu 07/16 07:00  | 24 of 24     | 3.0            | Thu 07/16 09:20 | 2.4            |
| **26-0716-C** | Thu 07/16 07:00     | Fri 07/17 07:00  | 24 of 24     | 3.3            | Fri 07/17 09:10 | 4.0            |

Table 4. Sample collection and receipt, July 2026.

| **Day** | **Sample used** | ***C. dubia*, time** | **Hours held** | ***P. promelas*, time** | **Hours held** |
|---------|-----------------|----------------------|----------------|-------------------------|----------------|
| D0      | 26-0713-A       | Tue 07/14 14:10      | 7.2            | Tue 07/14 15:05         | 8.1            |
| D1      | 26-0713-A       | Wed 07/15 14:00      | 31.0           | Wed 07/15 15:10         | 32.2           |
| D2      | 26-0715-B       | Thu 07/16 14:15      | 7.2            | Thu 07/16 15:20         | 8.3            |
| D3      | 26-0715-B       | Fri 07/17 13:55      | 30.9           | Fri 07/17 14:50         | 31.8           |
| D4      | 26-0716-C       | Sat 07/18 10:30      | 27.5           | Sat 07/18 11:40         | 28.7           |
| D5      | 26-0716-C       | Sun 07/19 10:45      | 51.8           | Sun 07/19 11:50         | 52.8           |
| D6      | 26-0716-C       | Mon 07/20 13:50      | **78.8**       | Mon 07/20 15:10         | **80.2**       |

Table 5. Sample use and holding time, counted from the last aliquot. The limits are 36 hours to first use and 72 hours at any use.

Sample 26-0716-C passed 72 hours at 07:00 on Monday, July 20. Both day 6 renewals were made after that. See section 8, item 1.

#### 4. Test organisms, conditions and methods

| **Item**                  | ***Ceriodaphnia dubia* (water flea)**                | ***Pimephales promelas* (fathead minnow)**                   |
|---------------------------|------------------------------------------------------|--------------------------------------------------------------|
| **Method**                | EPA-821-R-02-013, Method 1002.0                      | EPA-821-R-02-013, Method 1000.0                              |
| **Source**                | In-house culture, board CD-26-28                     | Purchased, lot FM-0714-2, 0.4 % shipment mortality           |
| **Age at start**          | 6 to 13 h (released 01:00 to 08:30 on 07/14)         | 9 to 23 h (hatched 07/13 16:00 to 07/14 06:00)               |
| **Vessel and volume**     | 30 mL cup, 15 mL                                     | 500 mL beaker, 250 mL                                        |
| **Replicates**            | 10 cups, 1 animal each, blocked by mother            | 5 beakers, 8 larvae each, randomized block                   |
| **Renewal**               | Daily, six renewals                                  | Daily, six renewals                                          |
| **Feeding**               | 0.1 mL YCT and 0.1 mL *Raphidocelis* daily           | 0.15 mL *Artemia* nauplii twice daily, none in the last 12 h |
| **Light and temperature** | 16 h light, 8 h dark, 25 ± 1 °C                      | 16 h light, 8 h dark, 25 ± 1 °C                              |
| **Dilution water**        | Moderately hard synthetic water, MHSW-0712           | Moderately hard synthetic water, MHSW-0712                   |
| **Endpoints**             | Survival; young per female in the first three broods | Survival; dry weight per larva exposed                       |

Table 6. Organisms and test conditions.

| **Endpoint**                | **NOEC and LOEC**                                                                                                                                                                  | **IC25**                                                                                                       |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| ***C. dubia* survival**     | Fisher's exact test, as the permit requires                                                                                                                                        | Not required                                                                                                   |
| ***C. dubia* reproduction** | Shapiro-Wilk (p = 0.097) and Bartlett (p = 0.362) support a parametric test. t tests with Bonferroni adjustment, because group sizes differ. EPA lower PMSD bound of 13 % applied. | Linear interpolation with monotone smoothing, all concentrations. 95 % limits from 10,000 bootstrap resamples. |
| ***P. promelas* survival**  | Arcsine square root transform. Shapiro-Wilk p = 0.013, Bartlett p = 0.028, both above 0.01. Dunnett's test. Steel's test gives the same NOEC.                                      | Not required                                                                                                   |
| ***P. promelas* growth**    | Dry weight per larva exposed. Shapiro-Wilk p = 0.109, Bartlett p = 0.377. Dunnett's test.                                                                                          | As for reproduction                                                                                            |

Table 7. Statistical method for each endpoint. All tests are one-tailed at the 95 % confidence level.

Most statistics are live formulas in the calculation workbook. Shapiro-Wilk, Dunnett and Steel values and the bootstrap limits come from a Python 3.13.18 script (scipy 1.18.1) printed in full in that workbook.

#### 5. Results by species

##### 5.1 *Ceriodaphnia dubia*

| **% effluent** | **Alive of exposed** | **Survival %** | **p, survival** | **Females counted** | **Young per female** | **SD** | **CV %** | **Fewer than control %** | **p, young** |
|----------------|----------------------|----------------|-----------------|---------------------|----------------------|--------|----------|--------------------------|--------------|
| 0              | 10 of 10             | 100            | –               | 9                   | 26.6                 | 1.3    | 5.0      | –                        | –            |
| 32             | 9 of 9               | 100            | 1.000           | 8                   | 26.5                 | 2.4    | 9.0      | 0.2                      | 1.000        |
| 42             | 10 of 10             | 100            | 1.000           | 9                   | 26.2                 | 2.6    | 10.0     | 1.3                      | 1.000        |
| 56             | 9 of 10              | 90             | 0.500           | 8                   | 25.0                 | 2.0    | 8.0      | 5.9                      | 0.338        |
| 75             | 10 of 10             | 100            | 1.000           | 9                   | 23.4                 | 2.7    | 11.7     | 11.7                     | 0.013        |
| 100            | 3 of 10              | 30             | 0.002           | 9                   | 5.8                  | 5.6    | 96.3     | 78.2                     | not tested   |

Table 8. *C. dubia* survival and reproduction after seven days.

One 32 % animal was lost in handling and is out of both analyses. Males count in survival but not in reproduction. Reproduction at 100 % is not tested because survival there is already affected.

| **Endpoint**     | **NOEC** | **LOEC** | **IC25 (95 % limits)** | **PMSD**     | **CV, control / 75 %** |
|------------------|----------|----------|------------------------|--------------|------------------------|
| **Survival**     | 75 %     | 100 %    | not required           | not required | not required           |
| **Reproduction** | 75 %     | 100 %    | 80.0 % (77.4 to 82.0)  | 9.5 %        | 5.0 % / 11.7 %         |

Table 9. *C. dubia* endpoints.

**The 75 % result needs explaining.** The drop of 11.7 % is statistically detectable (p = 0.013). This test was unusually precise: it could detect a difference of 9.5 % (the PMSD), and EPA sets a floor of 13 % for this endpoint. Under the EPA method a difference no larger than 13 % is not treated as significant. The permit sends the NOEC calculation to that method, so the NOEC is 75 % and the test passes, with 1.3 percentage points to spare. Without the floor the NOEC would be 56 % and the test would fail.

(picture: Survival and young per female at each effluent concentration for C. dubia. Survival falls to 30 percent and young to 5.8 at 100 percent effluent.)

Figure 1. *C. dubia* response. Open circles are single females, squares are means. The line of 25 % fewer young crosses at 80.0 % effluent, the IC25.

##### 5.2 *Pimephales promelas*

| **% effluent** | **Alive, beakers A to E** | **Survival %** | **CV %** | **p, survival** | **Weight per larva exposed, mg** | **SD** | **CV %** | **p, growth** | **Weight per survivor, mg** |
|----------------|---------------------------|----------------|----------|-----------------|----------------------------------|--------|----------|---------------|-----------------------------|
| 0              | 8, 8, 7, 8, 8             | 97.5           | 5.7      | –               | 0.527                            | 0.040  | 7.6      | –             | 0.540                       |
| 32             | 8, 8, 5, 8, 7             | 90.0           | 18.1     | 0.534           | 0.492                            | 0.084  | 17.1     | 0.471         | 0.548                       |
| 42             | 6, 2, 6, 1, 6             | 52.5           | 59.3     | \< 0.001        | 0.308                            | 0.166  | 53.9     | not tested    | 0.617                       |
| 56             | 8, 7, 4, 8, 6             | 82.5           | 25.4     | 0.229           | 0.468                            | 0.101  | 21.5     | 0.250         | 0.574                       |
| 75             | 8, 8, 9, 7, 8             | 97.5           | 5.7      | 0.838           | 0.508                            | 0.049  | 9.7      | 0.637         | 0.520                       |
| 100            | 8, 7, 8, 8, 7             | 95.0           | 7.2      | 0.735           | 0.482                            | 0.055  | 11.4     | 0.367         | 0.506                       |

Table 10. *P. promelas* survival and growth after seven days.

Eight larvae per beaker, except nine in 75 % beaker C. Growth at 42 % is not tested because survival there is already affected.

| **Endpoint** | **NOEC** | **LOEC**        | **IC25**     | **PMSD**     | **CV, control / 75 %** |
|--------------|----------|-----------------|--------------|--------------|------------------------|
| **Survival** | 32 %     | 42 %            | not required | not required | 5.7 % / 5.7 %          |
| **Growth**   | 100 %    | none (\> 100 %) | \> 100 %     | 19.3 %       | 7.6 % / 9.7 %          |

Table 11. *P. promelas* endpoints.

**This is a lethal test failure under the permit.** Survival at 42 % effluent is significantly below the control, and 42 % is below the critical dilution. The survival results at 32, 56, 75 and 100 % are not significantly different from the control. The smoothed IC25 for growth averages 42 % with the higher concentrations, so it should be read only as "no growth effect that increases with effluent".

(picture: Survival and dry weight at each effluent concentration for fathead minnow. Survival dips to 52.5 percent at 42 percent effluent and recovers at 75 and 100 percent.)

Figure 2. *P. promelas* response. Open circles are beakers, squares are means. The asterisk marks the one significant difference.

##### 5.3 Test acceptability

| **Criterion**                         | **Required**    | ***C. dubia*** | ***P. promelas***            | **Met** |
|---------------------------------------|-----------------|----------------|------------------------------|---------|
| **Control survival**                  | 80 % or more    | 100 %          | 97.5 %                       | Yes     |
| **Young per control female**          | 15 or more      | 26.6           | –                            | Yes     |
| **Control females with three broods** | 60 % or more    | 100 %          | –                            | Yes     |
| **Control weight per survivor**       | 0.25 mg or more | –              | 0.540 mg                     | Yes     |
| **CV in control**                     | 40 % or less    | 5.0 % young    | 5.7 % survival, 7.6 % growth | Yes     |
| **CV in 75 % effluent**               | 40 % or less    | 11.7 % young   | 5.7 % survival, 9.7 % growth | Yes     |
| **First sample used within 36 h**     | 36 h            | 7.2 h          | 8.1 h                        | Yes     |
| **Samples at 0 to 6 °C**              | 0 to 6 °C       | 2.4 to 4.0 °C  | 2.4 to 4.0 °C                | Yes     |
| **Longest holding time**              | 72 h            | **78.8 h**     | **80.2 h**                   | **No**  |

Table 12. Acceptance criteria, permit Condition 9, paragraph 3.a and 3.d.

#### 6. Water quality summary

| **Sample**    | **Conductivity µS/cm** | **Chloride mg/L** | **Ammonia-N mg/L** | **Hardness mg/L** | **Alkalinity mg/L** | **pH** | **Residual chlorine mg/L** |
|---------------|------------------------|-------------------|--------------------|-------------------|---------------------|--------|----------------------------|
| **26-0713-A** | 2,910                  | 760               | 1.3                | 212               | 186                 | 7.8    | \<0.02                     |
| **26-0715-B** | 2,860                  | 745               | 1.1                | 208               | 181                 | 7.9    | \<0.02                     |
| **26-0716-C** | 3,040                  | 815               | 1.5                | 220               | 190                 | 7.8    | \<0.02                     |
| **MHSW-0712** | 310                    | 2                 | \<0.1              | 88                | 62                  | 7.9    | \<0.02                     |

Table 13. Samples and dilution water at receipt.

| **Species**       | **% effluent** | **Temperature °C** | **pH, new**  | **pH, old**  | **Lowest oxygen, new mg/L** | **Lowest oxygen, old mg/L** | **Mean conductivity µS/cm** |
|-------------------|----------------|--------------------|--------------|--------------|-----------------------------|-----------------------------|-----------------------------|
| ***C. dubia***    | 0              | 24.4 to 25.2       | 7.90 to 7.95 | 7.83 to 8.00 | 7.9                         | 6.8                         | 306                         |
|                   | 32             | 24.4 to 25.4       | 7.83 to 7.90 | 8.02 to 8.15 | 7.9                         | 6.7                         | 1,156                       |
|                   | 42             | 24.3 to 25.3       | 7.84 to 7.91 | 8.03 to 8.19 | 7.8                         | 6.7                         | 1,423                       |
|                   | 56             | 24.5 to 25.1       | 7.79 to 7.90 | 8.12 to 8.24 | 7.8                         | 6.6                         | 1,796                       |
|                   | 75             | 24.3 to 25.2       | 7.83 to 7.89 | 8.15 to 8.24 | 7.7                         | 6.6                         | 2,290                       |
|                   | 100            | 24.5 to 25.2       | 7.79 to 7.87 | 8.25 to 8.34 | 7.7                         | 6.6                         | 2,950                       |
| ***P. promelas*** | 0              | 24.5 to 25.2       | 7.84 to 7.97 | 7.75 to 7.89 | 7.9                         | 5.4                         | 307                         |
|                   | 32             | 24.5 to 25.3       | 7.82 to 7.94 | 7.83 to 7.98 | 7.8                         | 5.3                         | 1,155                       |
|                   | 42             | 24.1 to 25.1       | 7.83 to 7.91 | 7.85 to 8.01 | 7.9                         | 5.1                         | 1,414                       |
|                   | 56             | 24.3 to 25.4       | 7.80 to 7.92 | 7.96 to 8.06 | 7.8                         | 4.6                         | 1,789                       |
|                   | 75             | 24.2 to 25.1       | 7.76 to 7.94 | 8.01 to 8.12 | 7.7                         | 5.2                         | 2,292                       |
|                   | 100            | 24.4 to 25.1       | 7.80 to 7.91 | 8.08 to 8.19 | 7.7                         | 5.0                         | 2,948                       |

Table 14. Daily measurements in the test solutions. Ranges cover new and 24-hour-old solutions.

Temperature stayed within 25 ± 1 °C. Oxygen stayed above 4.0 mg/L. The lowest value, 4.6 mg/L, was in old 56 % fish solution on July 19, the day after deaths began there. Conductivity matched the intended mix at every concentration, including 42 % (1,414 µS/cm measured, 1,417 expected), so a dilution error does not explain the fish result.

#### 7. Reference toxicant results

Sodium chloride tests with both species started on July 14, the same day as the effluent tests. Control limits are the mean plus or minus two standard deviations of the 20 monthly tests before this one (November 2024 to June 2026). The July 2026 result is not part of its own limits. Both species were in control.

| **Species and endpoint**         | **July 2026** | **Mean of 20** | **SD** | **Control limits** | **CV %** | **In control** |
|----------------------------------|---------------|----------------|--------|--------------------|----------|----------------|
| ***C. dubia* reproduction IC25** | 1,010         | 1,040          | 106    | 829 to 1,252       | 10.1     | Yes            |
| ***C. dubia* survival LC50**     | 1,395         | 1,436          | 99     | 1,239 to 1,634     | 6.9      | Yes            |
| ***P. promelas* growth IC25**    | 3,240         | 3,052          | 314    | 2,425 to 3,680     | 10.3     | Yes            |
| ***P. promelas* survival LC50**  | 4,860         | 4,758          | 292    | 4,174 to 5,341     | 6.1      | Yes            |

Table 15. NaCl reference toxicant tests, mg/L NaCl.

#### 8. Deviations and data handling decisions

Bench sheets were not altered. Each change below was made in the calculation workbook. **Items 4 to 7 decide whether the water flea test passes,** and Table 18 shows what each alternative would have given.

| **\#** | **What happened**                                                                                                                                                                       | **Decision and reason**                                                                                                                                                                                                                                                                                                                          | **Effect on the result**                                                                                                                                                                                                                                               |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | **Holding time.** Sample 26-0716-C was used for the day 6 renewals at 78.8 h (*C. dubia*) and 80.2 h (*P. promelas*). The permit limit is 72 h. The lab's renewal schedule caused this. | Reported, not excluded. We judge the tests usable. Every numeric acceptance criterion was met, the sample stayed cold and dark, and conductivity rechecked before use was unchanged (3,035 against 3,040 µS/cm). Read strictly, the permit (3.a) calls for a repeat when its requirements are not met, so **only the Division can accept this.** | Fish: 18 of the 19 deaths at 42 % came before this renewal, so the failure stands without it. Water flea: 6 of 7 deaths at 100 % came before it. Salt does not break down in storage. A toxicant that does would have been weaker, so any bias favors the narrow pass. |
| 2      | **Nine larvae in 75 % beaker C.** Counted three times on day 1. One extra was loaded.                                                                                                   | Survival and weight divided by nine, the number exposed.                                                                                                                                                                                                                                                                                         | None. All nine lived. Dividing by eight also gives no significant difference.                                                                                                                                                                                          |
| 3      | ***C. dubia* lost from 32 % cup 6** during the day 4 transfer, alive when last seen.                                                                                                    | Left out of survival and reproduction. A handling loss is not a death.                                                                                                                                                                                                                                                                           | None on the NOEC.                                                                                                                                                                                                                                                      |

Table 16. Deviations from the permit or the bench template.

| **\#** | **Decision**                                                                                      | **Reason**                                                                                                                                                                                                                              | **Effect on the result**                                                                                                                                                |
|--------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4      | **Fourth broods left out.** Day 7 young removed from control cups 2, 5 and 9 and from 32 % cup 8. | These four released a first brood on day 3 and had three broods by day 6. The method counts three broods only.                                                                                                                          | Control mean is 26.6, not 30.6. Counting the fourth broods would fail the test.                                                                                         |
| 5      | **Block 7 left out of reproduction** at every concentration. All ten blocks stay in survival.     | Every cup 7 came from one mother. Four of her six young were male (32, 42, 56 and 100 %). Under the EPA method, when half or more of a block's survivors are male, the whole block is left out.                                         | Reduction at 75 % is 11.7 %. Keeping her two females would make it 14.8 % and fail the test.                                                                            |
| 6      | **One male in 56 % cup 3** left out of reproduction. All 25 young in **75 % cup 4** kept.         | One male of five survivors, so block 3 stays. Cup 4 released 4 young on day 6 and 9 on day 7. The log shows one third brood split by the transfer.                                                                                      | None for the male. Dropping the 9 would make the reduction 15.5 % and fail the test.                                                                                    |
| 7      | **EPA 13 % floor applied** to reproduction.                                                       | EPA-821-R-02-013, section 10.2.8. The permit (3.b.ii) uses that method for the NOEC.                                                                                                                                                    | NOEC is 75 %. Without the floor it is 56 %.                                                                                                                             |
| 8      | **100 % left out of the reproduction comparison,** kept in the IC25.                              | Survival there is already affected. Its wide scatter would hide smaller effects.                                                                                                                                                        | Keeping it in would make 75 % non-significant (p = 0.098) for the wrong reason.                                                                                         |
| 9      | **Fish survival reported as a failure** although higher concentrations showed no effect.          | The permit defines the NOEC as the concentration at and below which no significant effect occurs. The 80 % survival exception (3.b.iii) does not apply, because survival at 42 % was 52.5 %. The permit has no exception for infection. | NOEC is 32 % and the failure code is 1.                                                                                                                                 |
| 10     | **42 % left out of the fish growth comparison.** Growth NOEC reported as 100 %.                   | Weight is per larva exposed, so deaths lower it. The survivors at 42 % were heavier than controls (0.617 against 0.540 mg). There is no growth effect to report.                                                                        | If 42 % is kept in, or if everything above the survival NOEC is left out, the growth NOEC becomes 32 % and code TGP6C becomes 1. The required next steps do not change. |
| 11     | **Young counted in cups where the adult died** (56 % cup 1, 100 % cup 6). Adults counted as dead. | The young were live in the cup at the check.                                                                                                                                                                                            | None on the NOEC.                                                                                                                                                       |
| 12     | **Initials differ** for the day 2 fish renewal: OZ in the log, MW on the renewal sheet.           | Left as recorded. To be settled against notebook 58.                                                                                                                                                                                    | None.                                                                                                                                                                   |

Table 17. Data handling decisions.

| **Handling**                          | **Control mean** | **Fewer young at 75 %** | **p at 75 %** | **NOEC** | **Result** | **IC25** |
|---------------------------------------|------------------|-------------------------|---------------|----------|------------|----------|
| **As reported** (items 4 to 8)        | 26.6             | 11.7 %                  | 0.013         | 75 %     | Pass       | 80.0 %   |
| EPA 13 % floor not applied            | 26.6             | 11.7 %                  | 0.013         | 56 %     | Fail       | 80.0 %   |
| Block 7 females kept                  | 27.0             | 14.8 %                  | 0.001         | 56 %     | Fail       | 79.0 %   |
| Fourth broods counted                 | 30.6             | 23.3 %                  | 0.002         | 42 %     | Fail       | 75.7 %   |
| Both of the above                     | 30.6             | 24.8 %                  | \< 0.001      | 42 %     | Fail       | 75.1 %   |
| Bench totals as typed, males as zero  | 30.6             | 24.8 %                  | 0.090         | 42 %     | Fail       | 46.3 %   |
| Last nine young in 75 % cup 4 dropped | 26.6             | 15.5 %                  | 0.003         | 56 %     | Fail       | 78.8 %   |

Table 18. *C. dubia* reproduction under other handling. The permit result depends on these choices.

#### 9. Interpretation

##### 9.1 The fathead minnow failure: probably infection, not effluent toxicity

A toxic effluent does more harm as its concentration rises. This result did the opposite: survival was 52.5 % at 42 % effluent, 97.5 % at 75 % and 95.0 % undiluted. The rest of the evidence points to a pathogen carried in the effluent:

- **Patchy deaths.** Beakers at 42 % ended with 6, 2, 6, 1 and 6 fish. The survival CV was 59.3 % at 42 % and 5.7 % in the control. A dissolved toxicant would reach every beaker alike.

- **Timing.** Deaths began on day 3 and ran mainly from day 4 to day 6, and 30 of the 34 were at 32 to 56 %.

- **Fungus-like growth.** Two dead fish in 42 % beaker D had pale fuzz around the gill covers on day 4.

- **Healthy survivors.** Fish left in the thinned beakers fed and grew well.

- **A summer pattern.** The same dip appeared in July 2024 and July 2025 and in none of the five tests from other seasons (Figure 3). It was milder then and did not fail.

(picture: Fathead minnow mean survival by concentration in July 2024, July 2025 and July 2026 compared with the range of five tests in other seasons.)

Figure 3. *P. promelas* survival: three Julys against tests in October, January and April.

Brine is not a likely cause. July 2024 and 2025 came before the brine line. Salt, ammonia and every other dissolved constituent were highest at 100 %, where 95 % of the fish lived. Chloride averaged about 780 mg/L, against 2,948 mg/L at the LC50 for this species in our July NaCl test.

**What we have not shown.** No dead fish was examined under a microscope or cultured, so infection is our best explanation, not a finding. Siphons were rinsed in hot water between beakers, not changed, so spread between beakers during cleaning is also possible. The result remains a permit failure either way.

##### 9.2 The water flea response: salt is the likely cause

Conductivity, a measure of total salt, rose from 1,610 µS/cm in July 2024 to a mean of 2,937 µS/cm this month. The water flea effect rose with it (Figure 4, R² = 0.99).

(picture: Effluent conductivity and the reduction in C. dubia young at 75 percent effluent for nine quarters, with the brine line start and the second shift marked.)

Figure 4. Effluent conductivity and *C. dubia* reproduction at 75 % effluent, nine quarters. Earlier quarters are as issued.

Our July NaCl test lets us compare the effluent with salt alone.

| **Endpoint**                                | **In effluent** | **In the July NaCl test** | **NaCl control limits** |
|---------------------------------------------|-----------------|---------------------------|-------------------------|
| **25 % fewer young (IC25)**                 | 624             | 613                       | 503 to 759              |
| **Half the adults die (LC50, approximate)** | 724             | 846                       | 752 to 991              |

Table 19. Chloride at the effect level: effluent against NaCl, *C. dubia*, mg/L chloride.

- **Reproduction matches salt closely.** The effluent does its harm at 624 mg/L chloride and plain NaCl at 613. In the last three quarters the effluent IC25 also fell at a nearly constant conductivity: 2,304, 2,346 and 2,411 µS/cm.

- **Survival does not match as well.** Adults died at somewhat less chloride than NaCl alone predicts. The effluent is also harder than the test water (213 against 88 mg/L), which normally makes chloride less toxic. Something else may be adding to the effect. Potassium, sulfate and phosphate were not measured.

- **Ammonia and chlorine are unlikely.** Ammonia-N was 1.1 to 1.5 mg/L and steady. Residual chlorine was below 0.02 mg/L.

**How much of this is the brine line?** Of the 1,300 µS/cm rise since the 2024 Q3 to 2025 Q1 average, 39 % was already there on October 14, 2025, before the line started. The rise did not speed up when the line began on one shift. The largest single-quarter jump, 377 µS/cm, came after the move to two shifts on June 1. That fits the brine line as a major recent source, but it is timing, not proof. Another source was raising salt before November 2025 and may still be.

##### 9.3 October

The July margin was 1.3 percentage points, and the uncertainty on the 11.7 % is about 4 points. If the same water were tested again, we estimate roughly four chances in ten of a failure. The nine-quarter trend reaches 13 % at about 3,140 µS/cm, only 200 above July. Last quarter the rise was nearly twice that. A water flea failure would bring its own notice to the Division and three more monthly retests.

##### 9.4 Hauling or a bigger equalization basin

- **A basin does not remove salt.** Chloride also passes through biological treatment. Equalization helps when strength swings up and down, and our three composites ranged only from 2,860 to 3,040 µS/cm, about 6 %. There is little swing to even out. All three were weekday samples, so we cannot say whether weekend flow is fresher.

- **Hauling takes salt out, if the brine is where the salt is.** Returning to April's level (2,560 µS/cm, reduction of 8.4 %) means about 13 % less salt. Returning to October 2025 (2,140 µS/cm, IC25 above 100 %) means about 27 % less.

- **The missing number is the brine's share.** We have no flow or chloride figure for the spent brine. Recommendation 6 gets it in a week.

##### 9.5 Other changes Mr. Reynolds listed

| **Change**                              | **Our reading**                                                                                                                                                                                   |
|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

… (the rest is in the original file)
