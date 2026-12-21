# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HH-2024-07\_memo.docx

[Open the file](output/HH-2024-07_memo.docx) · Word document, 178 KB

**To:** Natalie Bennett **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
**Re:** Trial HH-2024-07, for the July 28 member milk quality committee

**Bottom line.** The trial does not show that selective is no worse than blanket within the 5-point margin. It does not show that selective is worse, either. I would not ask the committee to approve an all-herd rollout on this evidence.

#### Straight answers

1.  **Infections after calving: no, we can’t say “no worse.”** 30.1% of selective quarters were infected against 28.2% of blanket quarters. After adjustment, selective is 1.6 points higher (95% interval: 3.7 lower to 7.0 higher). The protocol needs the top of that interval to be below 5.

2.  **Cell counts: no clear drift.** The groups are level at 30 days in milk. By 300 days selective is 0.19 linear score units higher (0.12 lower to 0.49 higher), or about 14% more cells. The estimates lean toward a growing gap, but it could be nothing.

3.  **Perch Lake and Maple Hollow: the numbers don’t back leaving them out.** Gaps that size turn up by chance when 12 herds are ranked, and high bulk tank count does not predict a worse result.

[TABLE]

#### 1. Why infections are not the tie you saw

I get your 26.3% and 26.0% exactly from the lab file. Two things change what they mean.

- **The lab file leaves out the cows that got sick first.** Under the protocol, cows treated for clinical mastitis before fresh sampling are not cultured. That removed 88 cows: 61 selective (11.0%) and 27 blanket (5.5%), a difference of 5.6 points (2.1 to 9.0). I counted a quarter with recorded clinical mastitis as infected, and estimated the unsampled quarters from similar cows.

- **Nine of the 12 herds assigned treatment by the day, not by the cow.** Their enrollment sheets show one allocation line used for everyone dried off that day, so the whole day got the same treatment. Only Pinckney Flats, Maple Hollow and Beaver Flow used a new line for each cow. Cows dried off together tend to do alike, so we have far less independent information than the cow count suggests, and the interval is about twice as wide as it would otherwise look.

**Figure 1. Gap in quarters infected, with 95% intervals**

(picture: Figure 1. Gap in quarters infected, with 95% intervals)

**One point someone may raise.** The protocol defines infection by culture only. Read that way, with the day grouping handled correctly, the gap is −0.7 points (−6.1 to +4.7), just inside the margin. I would not rest a “no worse” claim on it, because it passes only by leaving out the early mastitis cows, and selective had twice as many. Counting them was my decision, made after seeing the data, so both versions are in the workbook.

#### 2. Cell counts over the lactation

The gap changes by +0.07 score units per 100 days (−0.04 to +0.18). This uses all 9,076 cell counts from 989 cows.

**Figure 2. Cell count gap, selective minus blanket**

(picture: Figure 2. Cell count gap, selective minus blanket)

The DHI file covers only cows with three or more tests. Another 71 cows calved but left too early to be in it, 52 selective and 19 blanket. Filling in their missing tests with high counts did not create a drift, but it did raise the overall gap.

#### 3. Tyrone’s herd question

| **Herd**         | **Bulk tank SCC (000)** | **Scorecard gap** | **Adjusted gap (95% interval)** | **Best estimate, using all herds** |
|------------------|-------------------------|-------------------|---------------------------------|------------------------------------|
| Perch Lake       | 229                     | +12.1             | +10.6 (−9.9 to +31.0)           | +4.5 (−3.3 to +14.7)               |
| Maple Hollow     | 236                     | +8.0              | +9.5 (−7.0 to +25.9)            | +4.7 (−2.7 to +14.2)               |
| Grindstone Creek | 241                     | −13.9             | −12.7 (−49.0 to +23.6)          | −0.8 (−14.0 to +8.1)               |

*Gaps are percentage points, selective minus blanket. All 12 herds are in the workbook.*

- **Chance can explain it.** If selective worked the same in every herd, the worst of 12 would still look at least 12 points worse about 69% of the time. The spread across herds is what chance alone would give (p = 0.52).

- **Bulk tank count doesn’t fit.** Grindstone Creek has the highest count in the trial and the best selective result.

- **Perch Lake’s groups did not start level.** At dry-off, 23% of its selective quarters were already infected, against 7% of its blanket quarters.

This does not prove every herd responds the same. Each herd is too small to judge on its own.

#### Christina’s two requests

**Adjusting for days dry, calving ease and first-test milk.** I ran it but don’t use it. All three are measured after treatment, and a new infection can itself lower first-test milk, so adjusting could hide part of the effect. The answer barely moves: +1.6 points (−3.7 to +6.9). The main model adjusts for herd, lactation and dry-off culture.

**Only cows that tested to the end.** This drops 120 of the 989 cows with counts, all because they left the herd, and leaving may itself depend on treatment: 6.6% of selective cows left within 60 days of calving, against 2.2% of blanket. The main analysis keeps every cow for as long as she tested. With finishers only, the drift is +0.10 per 100 days (−0.01 to +0.21), still not clear.

#### Before the 28th, and after

- **Nine herds:** please have someone confirm that the crews used one line per dry-off day. The records leave little doubt, but the committee may ask.

- **Christina:** does she agree that clinical mastitis between dry-off and fresh sampling should count as an infection?

- **Vernon:** can he pull DHI records for the 71 cows with fewer than three tests?

- **Next stage:** to meet the 5-point margin, plan on roughly 900 cows assigned one by one if selective is truly equal, and about 2,000 if it is truly 1.6 points worse. These are rough figures.

## HH-2024-07\_model\_results.xlsx

[Open the file](output/HH-2024-07_model_results.xlsx) · Excel workbook, 300 KB

**Sheet: Summary**

| HH-2024-07 selective dry-off trial: results behind the memo |   |   |   |   |   |
|---|---|---|---|---|---|
| All differences are selective (SEL) minus blanket (BLK); a positive number means selective was worse. Intervals are two-sided 95%. pts = percentage points. |   |   |   |   |   |
| Question | Estimate | 95% interval | p | Cows (BLK / SEL) | Reading |
| 1. Quarters infected after calving (primary) | +1.6 pts (28.2% vs 30.1%) | -3.7 to +7.0 pts | 0.5414 | 493 / 557 | Non-inferiority NOT shown: the upper limit is above the 5-pt margin. Not shown to be worse either (interval includes 0). |
| Lab file only, same adjustment | -0.7 pts (26.3% vs 26.0%) | -6.1 to +4.7 pts | 0.8004 | 466 / 494 | Upper limit just under 5, but only because 88 cows with early clinical mastitis have no culture and drop out (27 BLK, 61 SEL). |
| Cows with clinical mastitis, dry-off to fresh sampling | +5.6 pts (5.5% vs 11.0%) | +2.1 to +9.0 pts | 0.0018 | 493 / 557 | About twice as many on selective. Not a pre-planned comparison. |
| 2. Cell count drift over lactation (primary) | +0.07 score units per 100 days | -0.04 to +0.18 | 0.2049 | 478 / 511 | Drift not established. Estimates lean toward selective being higher late in lactation; the interval allows none or a real one. |
| Gap at 30 days in milk | 0.00 score units | -0.14 to +0.14 | 0.9921 | 478 / 511 | Cell count ratio SEL/BLK 1.00 (0.91 to 1.10). |
| Gap at 300 days in milk | +0.19 score units | -0.12 to +0.49 | 0.2259 | 478 / 511 | Cell count ratio SEL/BLK 1.14 (0.92 to 1.41). |
| 3. Do herds differ in how selective worked? | Spread (SD) of the 12 scorecard gaps 8.6 pts | Expected from chance alone: about 8.8 pts | 0.5211 | 466 / 494 | No evidence that they do. No support for leaving out Perch Lake and Maple Hollow on these numbers. |
| Three things to know before checking |   |   |   |   |   |
| 1. Nine of the 12 herds used one allocation line for the whole dry-off day, so every cow dried off that day got the same treatment (see 'Allocation'). The protocol calls for one line per cow. In those herds the day, not the cow, was randomised: 83 days, not about 800 cows. Every interval here … |   |   |   |   |   |
| 2. Cows treated for clinical mastitis before fresh sampling were, by protocol section 7, not cultured. They are missing from the lab file because they were infected, and there are more of them on selective. The primary analysis counts a quarter with recorded clinical mastitis from dry-off to 14 DIM … |   |   |   |   |   |
| 3. DHI report 202 holds only lactations with 3 or more tests. 71 calved cows (19 BLK, 52 SEL), all sold or dead within 94 days of calving, have no cell counts at all. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| Flow | Cow and quarter counts by group; formulas count from the Quarter data sheet |   |   |   |   |
| Q1 Infections | Primary result and 19 alternative versions |   |   |   |   |
| Q1 Model | Coefficients and variance terms of the primary model |   |   |   |   |
| Q2 Cell counts | Primary result, month-by-month gaps, alternative versions |   |   |   |   |
| Q3 Herds | Herd by herd: scorecard, adjusted, and shrunken estimates; chance simulation; bulk tank test |   |   |   |   |
| Mastitis and exits | Clinical mastitis, early exits, missing DHI records, by group |   |   |   |   |
| Allocation | Every herd dry-off day: list lines used, cows per group, infections |   |   |   |   |
| Baseline | Groups before treatment, antibiotic use, tube-log departures |   |   |   |   |
| Methods | Definitions, models, assumptions, rough sizing of a follow-on trial |   |   |   |   |
| Quarter data | One row per working quarter: what the Q1 models used |   |   |   |   |

**Sheet: Flow**

| How many cows and quarters went into each analysis |   |   |   |   |
|---|---|---|---|---|
| Quarter counts are live formulas on 'Quarter data'. Cow counts are values. |   |   |   |   |
| Cows |   |   |   |   |
|   | BLK | SEL | Total | Note |
| Enrolled | 506 | 575 | 1081 | Groups are unequal (506 v 575) because whole days were allocated and days differ in size |
| Left before calving | 9 | 12 | 21 | No after-calving outcome exists; excluded from all analyses |
| Calved | 497 | 563 | 1060 |   |
| Left the herd (sold or died) within a day of calving, never sampled | 4 | 6 | 10 | Excluded from primary; added back in version C5 |
| In the primary infection analysis | 493 | 557 | 1050 |   |
| of which: no culture because of early clinical mastitis | 27 | 61 | 88 | Protocol section 7 |
| of which: no culture, no recorded reason | 0 | 2 | 2 | Cows 11-4406 and 10-2807 |
| Quarters |   |   |   |   |
|   | BLK | SEL | Total | Note |
| Working quarters enrolled | 2014 | 2288 | 4302 | 22 blind quarters left out |
| In a cow that calved | 1978 | 2240 | 4218 |   |
| Quarters in the primary infection analysis | 1963 | 2217 | 4180 |   |
| Culture result from FRESH1 or FRESH2 | 1842 | 1953 | 3795 | Same denominators as the quick pivot and the herd scorecard |
| No culture, clinical mastitis recorded in that quarter | 31 | 76 | 107 | Counted as infected |
| No result; imputed | 90 | 188 | 278 | 244 are other quarters of the 88 mastitis cows; 34 are contaminated or unsampled |
| Culture-positive by the section 8 rule | 484 | 507 | 991 |   |
| Percent infected, lab file only | 0.2628 | 0.2596 | 0.2611 | Matches the quick pivot: 26.3% and 26.0% |
| Percent infected, primary definition (unadjusted) | 0.2817 | 0.3011 |   | Observed 0/1, or the average of 1,000 imputed values where missing |
| Cell count tests |   |   |   |   |
|   | BLK | SEL | Total | Note |
| Cows in the DHI file | 478 | 511 | 989 | Cows that calved but had fewer than 3 tests are not in report 202 |
| Calved cows with no DHI record | 19 | 52 | 71 | All left the herd by 94 DIM |
| Test days in the file | 4366 | 4758 | 9124 |   |
| Tests with milk withheld (code A), no cell count | 19 | 29 | 48 | Left out; filled in under versions D1 to D4 |
| Test days in the primary cell count analysis | 4347 | 4729 | 9076 |   |

**Sheet: Q1 Infections**

| Question 1: quarters infected after calving, SEL minus BLK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin: non-inferior if the upper 95% limit is below 5.0 pts (protocol section 10). Unless stated: linear model on quarters, herd effects, small-sample robust (CR2) intervals. % columns are unadjusted; the difference is the model estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Margin (pts) |   | 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Version | Outcome | Quarters with no result | Adjusted for | Grouping for intervals | Qtrs BLK | Qtrs SEL | Cows BLK | Cows SEL | BLK % | SEL % | Difference (pts) | 95% low | 95% high | SE |
| Primary analysis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A | PRIMARY. Culture or clinical mastitis; missing quarters imputed | Culture or clinical mastitis | Multiple imputation (200 sets) | Herd, lactation, dry-off culture | Dry-off day | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 1.6448 | -3.687 | 6.9767 | 2.6826 |
| A1 | Primary without adjustment | Culture or clinical mastitis | Multiple imputation | Herd only | Dry-off day | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 1.8163 | -3.4784 | 7.111 | 2.664 |
| Lab file only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Quick pivot: lab file only, every quarter treated as independent | Lab cultures only | Dropped | None | None (not valid) | 1842 | 1953 | 466 | 494 | 26.2758 | 25.9601 | -0.3157 | -3.1123 | 2.4809 | 1.4268 |
| B2 | Lab file only, quarters grouped within cow | Lab cultures only | Dropped | Herd only | Cow (not valid) | 1842 | 1953 | 466 | 494 | 26.2758 | 25.9601 | -0.4914 | -4.0593 | 3.0766 | 1.818 |
| B3 | Lab file only, correct grouping | Lab cultures only | Dropped | Herd only | Dry-off day | 1842 | 1953 | 466 | 494 | 26.2758 | 25.9601 | -0.4914 | -5.9011 | 4.9184 | 2.7236 |
| B4 | Lab file only, correct grouping, adjusted | Lab cultures only | Dropped | Herd, lactation, dry-off culture | Dry-off day | 1842 | 1953 | 466 | 494 | 26.2758 | 25.9601 | -0.6915 | -6.1097 | 4.7267 | 2.7277 |
| Other ways of handling mastitis cows and missing quarters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Mastitis quarters counted; other unsampled quarters dropped | Culture or clinical mastitis | Dropped | Herd, lactation, dry-off culture | Dry-off day | 1873 | 2029 | 493 | 555 | 27.496 | 28.7334 | 0.8473 | -4.4843 | 6.179 | 2.6842 |
| C2 | Every unsampled quarter assumed clean | Culture or clinical mastitis | Set to not infected | Herd, lactation, dry-off culture | Dry-off day | 1963 | 2217 | 493 | 557 | 26.2354 | 26.2968 | -0.2385 | -5.2563 | 4.7793 | 2.5262 |
| C3 | Every unsampled quarter assumed infected | Culture or clinical mastitis | Set to infected | Herd, lactation, dry-off culture | Dry-off day | 1963 | 2217 | 493 | 557 | 30.8202 | 34.7767 | 3.7727 | -1.652 | 9.1974 | 2.731 |
| C4 | Only mastitis from calving onward counted; dry-period mastitis quarters imputed | Culture or clinical mastitis (from calving) | Multiple imputation | Herd, lactation, dry-off culture | Dry-off day | 1963 | 2217 | 493 | 557 | 27.4465 | 28.0609 | 0.3173 | -5.0661 | 5.7007 | 2.7081 |
| C5 | Adds back the cows that left before they could be sampled | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Dry-off day | 1978 | 2240 | 497 | 563 | 28.2053 | 30.1114 | 1.657 | -3.6492 | 6.9632 | 2.6696 |
| Other ways of grouping and modelling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Grouped at herd level (12 clusters) | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Herd | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 1.6448 | -3.9912 | 7.2809 | 2.4939 |
| D2 | Grouped by what was actually allocated (day in 9 herds, cow in 3) | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Day or cow | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 1.6448 | -3.6801 | 6.9697 | 2.6866 |
| D3 | Multilevel probit model (herd, day, cow); Bayesian, credible interval | Culture or clinical mastitis | Within model | Herd, lactation, dry-off culture | Herd effect, day, cow | 1963 | 2217 | 493 | 557 | 28.1314 | 30.6347 | 2.5032 | -2.169 | 7.0389 | 2.3921 |
| D4 | Day averages: one number per herd, day and group, equal weight | Culture or clinical mastitis | Multiple imputation | Herd only | Dry-off day | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 2.2255 | -2.3696 | 6.8207 | 2.3113 |
| Subsets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E1 | Nine herds allocated by whole dry-off day | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Dry-off day | 1449 | 1695 | 364 | 426 | 30.3951 | 31.0926 | 0.6568 | -6.1503 | 7.4638 | 3.4055 |
| E2 | Three herds allocated cow by cow (herds 3, 7, 10) | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Dry-off day | 514 | 522 | 129 | 131 | 21.9339 | 26.9617 | 4.3712 | -2.4495 | 11.1918 | 3.285 |
| E3 | Only cows tubed exactly as the protocol says | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture | Dry-off day | 1947 | 1990 | 489 | 500 | 28.3084 | 30.2279 | 1.6416 | -3.7749 | 7.058 | 2.7251 |
| Adjustments asked for by Christina Hayes (measured after treatment; not used) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 | Adds days dry and calving ease | Culture or clinical mastitis | Multiple imputation | Herd, lactation, dry-off culture, days dry, calving ease | Dry-off day | 1963 | 2217 | 493 | 557 | 28.1796 | 30.12 | 1.7296 | -3.4974 | 6.9567 | 2.6298 |
| F2 | Adds days dry, calving ease and first-test milk | Culture or clinical mastitis | Multiple imputation; cows with no DHI test dropped | Herd, lactation, dry-off culture, days dry, calving ease, first-test milk | Dry-off day | 1903 | 2033 | 478 | 511 | 28.2846 | 30.1997 | 1.5858 | -3.7161 | 6.8876 | 2.6672 |
| F3 | Primary model on the same cows as F2 (isolates the effect of dropping cows) | Culture or clinical mastitis | Multiple imputation; cows with no DHI test dropped | Herd, lactation, dry-off culture | Dry-off day | 1903 | 2033 | 478 | 511 | 28.2846 | 30.1997 | 1.7819 | -3.668 | 7.2318 | 2.7419 |
| F4 | As asked: lab file only, plus all three | Lab cultures only | Dropped; cows with no DHI test dropped | Herd, lactation, dry-off culture, days dry, calving ease, first-test milk | Dry-off day | 1788 | 1793 | 452 | 454 | 26.3982 | 26.1015 | -0.686 | -6.1316 | 4.7596 | 2.7412 |
| How to read this. Six versions fall below the margin (B1 to B4, C2, F4). Five of them leave the 88 early-mastitis cows out, and C2 assumes none of their unaffected quarters was infected. B1 and B2 also ignore the way treatment was allocated. Versions that count the mastitis and do not assume the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B3 and B4 follow the literal culture-only outcome in protocol section 9 with correct grouping, and reach 4.9 and 4.7. They compare survivors: the rule that stops sick cows being sampled removed 5.5% of BLK cows and 11.0% of SEL cows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Correct grouping matters: the variance of the lab-only difference is 3.6 times what independent quarters would give (B3 against B1), so 3,795 quarters carry the information of about 1,042. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D3 is Bayesian (posterior mean and 95% credible interval). Its probability that the true gap is under 5 pts is 86%, and that selective is worse at all is 86%. The protocol test needs the equivalent of 97.5%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F2 and F4 drop cows with no DHI test. F3 refits the primary model on the same cows as F2. The added covariates barely move the answer, but they are not valid adjustments: see Methods. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Q1 Model**

| Question 1: primary model, all coefficients |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Linear probability model for infection (1/0) on 4,180 quarters; CR2 robust standard errors grouped on 111 herd dry-off days; pooled over 50 of the 200 imputed sets, so the SEL row can differ from the Q1 sheet in the second decimal. Units are percentage points. |   |   |   |   |   |   |
| Term | Estimate | 95% low | 95% high | SE | df | Note |
| Intercept | 32.481 | 22.5856 | 42.3764 | 4.2595 | 7.6742 | Herd 1, first lactation, clean at dry-off, BLK |
| Selective (SEL) | 1.6229 | -3.7092 | 6.955 | 2.6828 | 87.3523 |   |
| Herd 2 Stone Mills Holsteins | -4.3184 | -22.9519 | 14.3151 | 8.5694 | 12.2219 | Herds against herd 1 |
| Herd 3 Pinckney Flats Farm | -13.9494 | -27.2181 | -0.6807 | 6.1218 | 12.5945 |   |
| Herd 4 Perch Lake Dairy LLC | -11.3078 | -24.0343 | 1.4186 | 5.8534 | 12.2344 |   |
| Herd 5 Grindstone Creek Farms | -0.9307 | -17.4253 | 15.5639 | 7.5854 | 12.2169 |   |
| Herd 6 Four Corners Dairy | -14.5946 | -29.6593 | 0.47 | 6.9282 | 12.2245 |   |
| Herd 7 Maple Hollow Farm | -10.4102 | -21.5232 | 0.7028 | 5.1143 | 12.3002 |   |
| Herd 8 Oxbow Meadows Dairy | -7.0233 | -20.0733 | 6.0267 | 6.0333 | 12.8472 |   |
| Herd 9 Rutland Hill Holsteins | 4.7868 | -7.1115 | 16.685 | 5.4192 | 11.2274 |   |
| Herd 10 Beaver Flow Farm | -15.2203 | -27.7403 | -2.7004 | 5.7376 | 11.8392 |   |
| Herd 11 Chaumont Barrens Dairy | -19.2589 | -30.5339 | -7.984 | 5.1719 | 11.9393 |   |
| Herd 12 Raquette Bend Farms | -6.2474 | -18.0109 | 5.5161 | 5.4231 | 12.5028 |   |
| Lactation 2 | -1.8473 | -6.2688 | 2.5743 | 2.2253 | 89.1595 | Against lactation 1 |
| Lactation 3 | 1.9216 | -2.8111 | 6.6543 | 2.3799 | 83.8517 |   |
| Lactation 4 | 4.9366 | -1.8847 | 11.7579 | 3.4068 | 57.2468 |   |
| Lactation 5+ | 3.8119 | -4.2752 | 11.899 | 3.9954 | 38.1726 |   |
| Quarter infected at dry-off | 16.3702 | 12.139 | 20.6014 | 2.1277 | 84.049 | Against culture-negative |
| Dry-off culture contaminated / unknown | 9.231 | 0.8574 | 17.6045 | 4.1844 | 58.8061 |   |
| Imputation model (also version D3): multilevel probit, posterior mean and 95% credible interval, probit scale |   |   |   |   |   |   |
| Term | Mean | 2.5% | 97.5% |   |   |   |
| Selective (SEL), average herd | 0.1044 | -0.1199 | 0.3205 |   |   |   |
| Quarter infected at dry-off | 0.5469 | 0.4194 | 0.6791 |   |   |   |
| SD between dry-off days within herd | 0.414 | 0.3158 | 0.533 |   |   |   |
| SD between cows | 0.6927 | 0.588 | 0.7964 |   |   |   |
| SD of the selective effect between herds | 0.1686 | 0.0127 | 0.4548 |   |   |   |
| Average infection rate given to imputed quarters |   |   |   |   |   |   |
| Quarter | BLK % | SEL % |   |   |   |   |
| Other quarters of a cow with early clinical mastitis (77 BLK, 167 SEL) | 44.3338 | 46.9054 |   |   |   |   |
| Other missing quarters (13 BLK, 21 SEL) | 30.5679 | 29.6795 |   |   |   |   |

**Sheet: Q2 Cell counts**

| Question 2: test-day linear score over the next lactation, SEL minus BLK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Linear score LS = log2(SCC/100)+3. One unit is a doubling of cell count. Drift is the change in the SEL-BLK gap per 100 days in milk; "gap" columns are the model gap at that day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Version | Model | Cows BLK | Cows SEL | Tests | Drift per 100 d | low | high | p | Gap day 30 | low | high | Gap day 150 | low | high |
| A | PRIMARY: every cow with a cell count | Random intercept + slope per cow and per dry-off day, serial correlation | 478 | 511 | 9076 | 0.0699 | -0.0388 | 0.1786 | 0.2049 | -0.0007 | -0.1366 | 0.1352 | 0.0832 | -0.0919 | 0.2584 |
| A1 | Adds cell count before dry-off | Random intercept + slope per cow and per dry-off day, serial correlation | 478 | 511 | 9076 | 0.0699 | -0.0387 | 0.1786 | 0.2047 | -0.0002 | -0.1364 | 0.136 | 0.0837 | -0.0915 | 0.2589 |
| B1 | As asked: only cows still testing in the last month (271+ DIM) | Random intercept + slope per cow and per dry-off day, serial correlation | 414 | 455 | 8383 | 0.0985 | -0.0133 | 0.2103 | 0.0835 | 0.0181 | -0.1364 | 0.1726 | 0.1363 | -0.052 | 0.3246 |
| B2 | Only cows that never left the herd | Random intercept + slope per cow and per dry-off day, serial correlation | 400 | 443 | 8135 | 0.0877 | -0.0263 | 0.2018 | 0.1302 | 0.0203 | -0.1363 | 0.1769 | 0.1256 | -0.0677 | 0.3189 |
| C1 | Simplest model: one random intercept per cow (not valid here) | Random cow intercept only, model-based intervals | 478 | 511 | 9076 | 0.0843 | 0.0261 | 0.1425 | 0.0045 | -0.0121 | -0.2117 | 0.1875 | 0.0891 | -0.0982 | 0.2764 |
| C2 | Ordinary regression, intervals grouped by dry-off day | No random effects; CR2 robust | 478 | 511 | 9076 | 0.1002 | -0.0095 | 0.2099 | 0.0731 | -0.0133 | -0.1548 | 0.1281 | 0.1069 | -0.0689 | 0.2827 |
| C3 | Month as category, unstructured covariance (no straight-line assumption); trend fitted to monthly gaps | Unstructured 10x10 within-cow covariance | 478 | 511 | 8922 | 0.0532 | -0.0557 | 0.1622 | 0.3346 | 0.028 | -0.1085 | 0.1646 | 0.0919 | -0.0803 | 0.2641 |
| D1 | Cows that left early and withheld tests filled in, assumed like similar cows | Random intercept + slope per cow and per dry-off day, serial correlation; 20 imputations, variance parameters held at primary fit | 493 | 557 | 9215 | 0.0697 | -0.0392 | 0.1785 | 0.2069 | -0.0045 | -0.1472 | 0.1382 | 0.0791 | -0.0995 | 0.2578 |
| D2 | Cows that left early and withheld tests filled in, assumed 1 score units above similar cows | Random intercept + slope per cow and per dry-off day, serial correlation; 20 imputations, variance parameters held at primary fit | 493 | 557 | 9215 | 0.0676 | -0.0413 | 0.1765 | 0.2208 | 0.0375 | -0.1064 | 0.1814 | 0.1187 | -0.0607 | 0.298 |
| D3 | Cows that left early and withheld tests filled in, assumed 2 score units above similar cows | Random intercept + slope per cow and per dry-off day, serial correlation; 20 imputations, variance parameters held at primary fit | 493 | 557 | 9215 | 0.0656 | -0.0435 | 0.1746 | 0.2358 | 0.0795 | -0.0683 | 0.2274 | 0.1582 | -0.0239 | 0.3403 |
| D4 | Cows that left early and withheld tests filled in, assumed 3 score units above similar cows | Random intercept + slope per cow and per dry-off day, serial correlation; 20 imputations, variance parameters held at primary fit | 493 | 557 | 9215 | 0.0635 | -0.0459 | 0.1729 | 0.2521 | 0.1215 | -0.0329 | 0.2759 | 0.1978 | 0.0109 | 0.3846 |
| Month by month (primary covariance model, month as a category) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mo. | Days in milk |   | Tests BLK | Tests SEL |   | BLK mean | SEL mean | Gap | low | high | p |   |   |   |   |
| 1 | 5 to 31 |   | 412 | 441 |   | 3.1367 | 3.2005 | 0.0696 | -0.1236 | 0.2627 | 0.4764 |   |   |   |   |
| 2 | 32 to 61 |   | 459 | 477 |   | 2.7924 | 2.7389 | -0.0384 | -0.21 | 0.1331 | 0.6576 |   |   |   |   |
| 3 | 62 to 92 |   | 468 | 508 |   | 2.5595 | 2.7458 | 0.1877 | 0.014 | 0.3615 | 0.0345 |   |   |   |   |
| 4 | 93 to 122 |   | 442 | 496 |   | 2.6134 | 2.6399 | 0.0008 | -0.2206 | 0.2222 | 0.9942 |   |   |   |   |
| 5 | 123 to 153 |   | 453 | 497 |   | 2.6222 | 2.6384 | 0.0151 | -0.1954 | 0.2256 | 0.8869 |   |   |   |   |
| 6 | 154 to 183 |   | 432 | 473 |   | 2.6518 | 2.7705 | 0.117 | -0.0901 | 0.3241 | 0.2651 |   |   |   |   |
| 7 | 184 to 214 |   | 446 | 481 |   | 2.5917 | 2.8834 | 0.2243 | -0.043 | 0.4917 | 0.0991 |   |   |   |   |
| 8 | 215 to 244 |   | 413 | 460 |   | 2.7015 | 2.8437 | 0.0512 | -0.2137 | 0.3162 | 0.7022 |   |   |   |   |
| 9 | 245 to 275 |   | 430 | 460 |   | 2.8079 | 2.9143 | 0.0829 | -0.2121 | 0.378 | 0.5784 |   |   |   |   |
| 10 | 276 to 305 |   | 392 | 436 |   | 2.6641 | 3.0346 | 0.3159 | 0.0076 | 0.6242 | 0.0447 |   |   |   |   |
| All | Average of the ten months |   |   |   |   |   |   | 0.1026 | -0.0742 | 0.2794 | 0.2523 |   |   |   |   |
| Means are raw; gaps are adjusted for herd, lactation and whether any quarter was infected at dry-off. Months 3 and 10 reach p &lt; 0.05 on their own. With ten months tested, one or two at that level is weak evidence. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 shows why the model matters. With only a random intercept per cow the drift looks clear (p = 0.005). Cows differ a lot in their own slopes, and treatment was given by day, so that model understates the uncertainty. The primary model lets each cow and each dry-off day have its own slope. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 is the version Christina Hayes asked for. It drops 120 of the 989 cows with counts, on the basis of something that happens after treatment (staying in the herd). The estimate is larger than the primary and still not established. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 to D4: 91 tests that 61 cows that left early would have had before leaving, plus 48 withheld tests, filled in from the model and then shifted up by 0 to 3 score units. Raises the overall gap, does not create a drift. Ten of the 71 cows with no DHI record are not in these runs (gone within a day … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variance terms, primary model (REML) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Term |   | Estimate |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Dry-off day: intercept variance |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Dry-off day: slope variance (per 100 d) |   | 0.0021 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cow: intercept variance at day 150 |   | 2.0946 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cow: slope variance (per 100 d) |   | 0.6014 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cow: intercept-slope correlation |   | 0.7391 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Serial variance (exponential decay) |   | 0.0013 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Residual variance |   | 0.9511 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Q3 Herds**

| Question 3: is selective worse in some herds? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Percentages; gaps in points, SEL minus BLK. Scorecard columns match herd\_scorecard.xlsx exactly. Adjusted: primary definition and covariates with a separate SEL effect per herd, CR2 intervals on that herd's few dry-off days. Shrunken: multilevel model D3, which pulls each herd toward the average by … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Herd | Farm | Bulk tank SCC (000) | Allocation | BLK days | SEL days | Infected at dry-off BLK % | Infected at dry-off SEL % | Score-card BLK % | Score-card SEL % | Scorecard gap | Adjusted gap | low | high | Shrunken gap | low |
| 4 | Perch Lake Dairy LLC | 229 | Whole dry-off day | 5 | 5 | 7.3034 | 22.6131 | 16.9492 | 29.0323 | 12.0831 | 10.5641 | -9.9135 | 31.0416 | 4.4858 | -3.3487 |
| 7 | Maple Hollow Farm | 236 | Cow by cow | 9 | 9 | 13.4328 | 23.6111 | 20.8633 | 28.8889 | 8.0256 | 9.456 | -6.9658 | 25.8779 | 4.7418 | -2.6509 |
| 9 | Rutland Hill Holsteins | 177 | Whole dry-off day | 4 | 4 | 32.0513 | 25.9259 | 36.3014 | 43.4783 | 7.1769 | 11.1764 | -6.0708 | 28.4236 | 4.8896 | -4.874 |
| 8 | Oxbow Meadows Dairy | 159 | Whole dry-off day | 5 | 5 | 18.2927 | 19.6532 | 24.026 | 30.625 | 6.599 | 9.0129 | -13.1023 | 31.128 | 3.8829 | -5.2204 |
| 10 | Beaver Flow Farm | 198 | Cow by cow | 9 | 9 | 15.8192 | 20.7447 | 17.0455 | 22.7273 | 5.6818 | 5.8345 | -6.1726 | 17.8417 | 3.7817 | -2.5357 |
| 11 | Chaumont Barrens Dairy | 134 | Whole dry-off day | 4 | 5 | 18.75 | 20.2312 | 14.4654 | 16.5644 | 2.099 | 5.9945 | -11.352 | 23.341 | 2.7506 | -4.5996 |
| 1 | Kettle Ridge Dairy | 168 | Whole dry-off day | 4 | 4 | 12.3377 | 16.7785 | 35.8108 | 34.7222 | -1.0886 | -0.4873 | -23.2063 | 22.2317 | 2.6434 | -8.6405 |
| 2 | Stone Mills Holsteins | 141 | Whole dry-off day | 5 | 4 | 15.2047 | 13.0435 | 30.5732 | 25.4098 | -5.1634 | -3.4106 | -46.1596 | 39.3384 | 1.6108 | -8.4726 |
| 3 | Pinckney Flats Farm | 186 | Cow by cow | 10 | 10 | 30.1075 | 25.5814 | 24.1758 | 16.6667 | -7.5092 | 0.3213 | -14.4913 | 15.134 | 1.2272 | -6.7556 |
| 12 | Raquette Bend Farms | 163 | Whole dry-off day | 4 | 6 | 21.0526 | 24.8756 | 31.746 | 21.8391 | -9.907 | -6.1045 | -22.9451 | 10.7361 | 0.8425 | -10.2656 |
| 6 | Four Corners Dairy | 152 | Whole dry-off day | 4 | 5 | 29.3233 | 27.933 | 26.1905 | 15.8824 | -10.3081 | -8.9557 | -38.2338 | 20.3224 | 0.737 | -10.4736 |
| 5 | Grindstone Creek Farms | 241 | Whole dry-off day | 4 | 6 | 13.4615 | 19.4553 | 42.1053 | 28.2158 | -13.8895 | -12.6811 | -48.9768 | 23.6146 | -0.7684 | -14.0032 |
| Would chance alone give gaps this big? 10,000 simulated trials in which selective has the same effect in every herd |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Worst herd looks at least 12.1 points worse on selective |   |   |   |   |   | 0.6903 |   |   |   |   |   |   |   |   |   |
| Second-worst herd looks at least 8.0 points worse |   |   |   |   |   | 0.6776 |   |   |   |   |   |   |   |   |   |
| Typical (median) gap for the worst herd of 12, points |   |   |   |   |   | 15.001 |   |   |   |   |   |   |   |   |   |
| Typical (median) gap for the best herd of 12, points (trial: -13.9) |   |   |   |   |   | -14.1648 |   |   |   |   |   |   |   |   |   |
| SD of the 12 gaps in the trial, points |   |   |   |   |   | 8.6366 |   |   |   |   |   |   |   |   |   |
| Typical SD of the 12 gaps in simulation, points |   |   |   |   |   | 8.7557 |   |   |   |   |   |   |   |   |   |
| p for herd-to-herd differences (share of simulations with SD at least as large) |   |   |   |   |   | 0.5211 |   |   |   |   |   |   |   |   |   |
| Other checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Perch Lake and Maple Hollow against the other ten, extra gap, points |   |   |   |   |   | +10.1 (-2.8 to +23.0), p = 0.12. The two were picked because they looked worst, so even this p is too small. |   |   |   |   |   |   |   |   |   |
| Change in the selective gap per 50,000 higher bulk tank count, points |   |   |   |   |   | +0.5 (-8.6 to +9.6), p = 0.91; grouped by herd -13.8 to +14.8 |   |   |   |   |   |   |   |   |   |
| Correlation of bulk tank count with the scorecard gap (12 herds) |   |   |   |   |   | 0.1943 |   |   |   |   |   |   |   |   |   |
| Highest bulk tank count in the trial |   |   |   |   |   | Grindstone Creek (241), which has the BEST scorecard gap (-13.9) |   |   |   |   |   |   |   |   |   |
| Perch Lake before treatment |   |   |   |   |   | 7.3% of BLK and 22.6% of SEL quarters were already infected at dry-off, so its groups did not start level |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Mastitis and exits**

| Clinical mastitis, exits and missing DHI records, by group |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cow-level linear model with herd and lactation, CR2 intervals grouped by dry-off day. None of these was a pre-planned comparison. |   |   |   |   |   |   |   |   |   |   |
| Outcome (cows) | BLK yes | BLK cows | SEL yes | SEL cows | BLK % | SEL % | Difference (pts) | low | high | p |
| Clinical mastitis between dry-off and fresh sampling (to 14 DIM) | 27 | 493 | 61 | 557 | 0.0548 | 0.1095 | 5.5561 | 2.126 | 8.9863 | 0.0018 |
| Clinical mastitis after 14 DIM, to 305 days | 102 | 493 | 105 | 557 | 0.2069 | 0.1885 | -2.027 | -6.8977 | 2.8436 | 0.4106 |
| Left the herd within 60 days of calving | 11 | 497 | 37 | 563 | 0.0221 | 0.0657 | 4.5633 | 2.3776 | 6.7491 | 0.0001 |
| Left the herd at any time after calving (305-day follow-up) | 97 | 497 | 120 | 563 | 0.1952 | 0.2131 | 2.5028 | -2.2508 | 7.2564 | 0.2984 |
| No DHI cell count at all (fewer than 3 tests) | 19 | 497 | 52 | 563 | 0.0382 | 0.0924 | 5.663 | 2.8924 | 8.4337 | 0.0001 |
| When the early mastitis happened (cows, first case) |   |   |   |   |   |   |   |   |   |   |
|   | BLK | SEL |   |   |   |   |   |   |   |   |
| Dry period (before calving) | 10 | 30 |   |   |   |   |   |   |   |   |
| Calving day to 4 DIM | 17 | 31 |   |   |   |   |   |   |   |   |
| 5 to 14 DIM | 0 | 0 |   |   |   |   |   |   |   |   |
| Recorded reasons for leaving within 60 days of calving (farm drop-down, not cleaned) |   |   |   |   |   |   |   |   |   |   |
| Reason | BLK | SEL |   |   |   |   |   |   |   |   |
| MASTITIS/UDDER | 2 | 8 |   |   |   |   |   |   |   |   |
| DA | 1 | 6 |   |   |   |   |   |   |   |   |
| LOW MILK | 1 | 6 |   |   |   |   |   |   |   |   |
| LAMENESS | 1 | 6 |   |   |   |   |   |   |   |   |
| INJURY | 2 | 4 |   |   |   |   |   |   |   |   |
| METRITIS | 1 | 2 |   |   |   |   |   |   |   |   |
| REPRO | 0 | 2 |   |   |   |   |   |   |   |   |
| CALVING INJURY | 0 | 1 |   |   |   |   |   |   |   |   |
| MILK FEVER | 2 | 1 |   |   |   |   |   |   |   |   |
| TOXIC METRITIS | 1 | 1 |   |   |   |   |   |   |   |   |

**Sheet: Allocation**

| How treatment was actually allocated: every herd dry-off day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The protocol gives each cow the next unused list line. Herds 3, 7 and 10 did that. In the other nine herds the enrolment sheets show one line per day, and every cow that day is in the same group (44 SEL days, 39 BLK days). Taken from list\_line and group in enrollment.csv. |   |   |   |   |   |   |   |   |   |   |   |
| Infected / with result: primary definition, observed quarters only (imputed quarters not counted). |   |   |   |   |   |   |   |   |   |   |   |
| Herd | Farm | Dry-off date | First list line | Last list line | Cows | SEL cows | Day allocated as | BLK infected | BLK with result | SEL infected | SEL with result |
| 1 | Kettle Ridge Dairy | 2024-09-26 | 1 | 1 | 13 | 0 | All BLK | 23 | 51 | 0 | 0 |
| 1 | Kettle Ridge Dairy | 2024-10-10 | 2 | 2 | 7 | 7 | All SEL | 0 | 0 | 14 | 24 |
| 1 | Kettle Ridge Dairy | 2024-10-24 | 3 | 3 | 8 | 0 | All BLK | 9 | 31 | 0 | 0 |
| 1 | Kettle Ridge Dairy | 2024-11-07 | 4 | 4 | 11 | 11 | All SEL | 0 | 0 | 10 | 38 |
| 1 | Kettle Ridge Dairy | 2024-11-21 | 5 | 5 | 9 | 0 | All BLK | 7 | 31 | 0 | 0 |
| 1 | Kettle Ridge Dairy | 2024-12-05 | 6 | 6 | 13 | 13 | All SEL | 0 | 0 | 15 | 52 |
| 1 | Kettle Ridge Dairy | 2024-12-19 | 7 | 7 | 9 | 0 | All BLK | 15 | 36 | 0 | 0 |
| 1 | Kettle Ridge Dairy | 2025-01-02 | 8 | 8 | 9 | 9 | All SEL | 0 | 0 | 15 | 34 |
| 2 | Stone Mills Holsteins | 2024-09-17 | 1 | 1 | 12 | 12 | All SEL | 0 | 0 | 23 | 42 |
| 2 | Stone Mills Holsteins | 2024-10-01 | 2 | 2 | 10 | 0 | All BLK | 5 | 34 | 0 | 0 |
| 2 | Stone Mills Holsteins | 2024-10-15 | 3 | 3 | 8 | 8 | All SEL | 0 | 0 | 7 | 32 |
| 2 | Stone Mills Holsteins | 2024-10-29 | 4 | 4 | 8 | 0 | All BLK | 3 | 31 | 0 | 0 |
| 2 | Stone Mills Holsteins | 2024-11-12 | 5 | 5 | 8 | 8 | All SEL | 0 | 0 | 4 | 17 |
| 2 | Stone Mills Holsteins | 2024-11-26 | 6 | 6 | 7 | 0 | All BLK | 3 | 24 | 0 | 0 |
| 2 | Stone Mills Holsteins | 2024-12-10 | 7 | 7 | 8 | 0 | All BLK | 20 | 32 | 0 | 0 |
| 2 | Stone Mills Holsteins | 2024-12-24 | 8 | 8 | 9 | 9 | All SEL | 0 | 0 | 2 | 36 |
| 2 | Stone Mills Holsteins | 2025-01-07 | 9 | 9 | 13 | 0 | All BLK | 22 | 41 | 0 | 0 |
| 3 | Pinckney Flats Farm | 2024-09-27 | 1 | 11 | 11 | 5 | Mixed (cow by cow) | 3 | 24 | 2 | 17 |
| 3 | Pinckney Flats Farm | 2024-10-11 | 12 | 19 | 8 | 4 | Mixed (cow by cow) | 7 | 15 | 3 | 12 |
| 3 | Pinckney Flats Farm | 2024-10-25 | 20 | 31 | 12 | 7 | Mixed (cow by cow) | 8 | 20 | 13 | 21 |
| 3 | Pinckney Flats Farm | 2024-11-08 | 32 | 44 | 13 | 6 | Mixed (cow by cow) | 9 | 24 | 3 | 19 |
| 3 | Pinckney Flats Farm | 2024-11-22 | 45 | 51 | 7 | 3 | Mixed (cow by cow) | 1 | 16 | 0 | 8 |
| 3 | Pinckney Flats Farm | 2024-12-06 | 52 | 60 | 9 | 5 | Mixed (cow by cow) | 5 | 16 | 4 | 11 |
| 3 | Pinckney Flats Farm | 2024-12-20 | 61 | 67 | 7 | 4 | Mixed (cow by cow) | 1 | 12 | 2 | 10 |
| 3 | Pinckney Flats Farm | 2025-01-03 | 68 | 79 | 12 | 6 | Mixed (cow by cow) | 3 | 21 | 3 | 21 |
| 3 | Pinckney Flats Farm | 2025-01-17 | 80 | 88 | 9 | 4 | Mixed (cow by cow) | 4 | 20 | 3 | 16 |
| 3 | Pinckney Flats Farm | 2025-01-31 | 89 | 97 | 9 | 5 | Mixed (cow by cow) | 4 | 15 | 1 | 19 |
| 4 | Perch Lake Dairy LLC | 2024-09-25 | 1 | 1 | 7 | 0 | All BLK | 2 | 25 | 0 | 0 |
| 4 | Perch Lake Dairy LLC | 2024-10-09 | 2 | 2 | 8 | 0 | All BLK | 7 | 29 | 0 | 0 |
| 4 | Perch Lake Dairy LLC | 2024-10-23 | 3 | 3 | 7 | 7 | All SEL | 0 | 0 | 15 | 28 |
| 4 | Perch Lake Dairy LLC | 2024-11-06 | 4 | 4 | 12 | 12 | All SEL | 0 | 0 | 6 | 44 |
| 4 | Perch Lake Dairy LLC | 2024-11-20 | 5 | 5 | 10 | 10 | All SEL | 0 | 0 | 15 | 40 |
| 4 | Perch Lake Dairy LLC | 2024-12-04 | 6 | 6 | 10 | 0 | All BLK | 12 | 35 | 0 | 0 |
| 4 | Perch Lake Dairy LLC | 2024-12-18 | 7 | 7 | 13 | 13 | All SEL | 0 | 0 | 16 | 49 |
| 4 | Perch Lake Dairy LLC | 2025-01-01 | 8 | 8 | 12 | 0 | All BLK | 2 | 48 | 0 | 0 |
| 4 | Perch Lake Dairy LLC | 2025-01-15 | 9 | 9 | 11 | 0 | All BLK | 10 | 43 | 0 | 0 |
| 4 | Perch Lake Dairy LLC | 2025-01-29 | 10 | 10 | 10 | 10 | All SEL | 0 | 0 | 7 | 30 |
| 5 | Grindstone Creek Farms | 2024-09-16 | 1 | 1 | 8 | 8 | All SEL | 0 | 0 | 7 | 28 |
| 5 | Grindstone Creek Farms | 2024-09-30 | 2 | 2 | 12 | 0 | All BLK | 29 | 45 | 0 | 0 |
| 5 | Grindstone Creek Farms | 2024-10-14 | 3 | 3 | 10 | 10 | All SEL | 0 | 0 | 8 | 33 |
| 5 | Grindstone Creek Farms | 2024-10-28 | 4 | 4 | 13 | 0 | All BLK | 11 | 49 | 0 | 0 |
| 5 | Grindstone Creek Farms | 2024-11-11 | 5 | 5 | 12 | 12 | All SEL | 0 | 0 | 12 | 41 |
| 5 | Grindstone Creek Farms | 2024-11-25 | 6 | 6 | 13 | 13 | All SEL | 0 | 0 | 17 | 45 |
| 5 | Grindstone Creek Farms | 2024-12-09 | 7 | 7 | 9 | 0 | All BLK | 12 | 32 | 0 | 0 |
| 5 | Grindstone Creek Farms | 2024-12-23 | 8 | 8 | 7 | 0 | All BLK | 14 | 28 | 0 | 0 |
| 5 | Grindstone Creek Farms | 2025-01-06 | 9 | 9 | 13 | 13 | All SEL | 0 | 0 | 4 | 52 |
| 5 | Grindstone Creek Farms | 2025-01-20 | 10 | 10 | 13 | 13 | All SEL | 0 | 0 | 26 | 48 |
| 6 | Four Corners Dairy | 2024-09-26 | 1 | 1 | 11 | 11 | All SEL | 0 | 0 | 16 | 41 |
| 6 | Four Corners Dairy | 2024-10-10 | 2 | 2 | 9 | 9 | All SEL | 0 | 0 | 5 | 30 |
| 6 | Four Corners Dairy | 2024-10-24 | 3 | 3 | 12 | 0 | All BLK | 17 | 43 | 0 | 0 |
| 6 | Four Corners Dairy | 2024-11-07 | 4 | 4 | 9 | 0 | All BLK | 2 | 28 | 0 | 0 |
| 6 | Four Corners Dairy | 2024-11-21 | 5 | 5 | 13 | 13 | All SEL | 0 | 0 | 4 | 52 |
| 6 | Four Corners Dairy | 2024-12-05 | 6 | 6 | 7 | 0 | All BLK | 7 | 28 | 0 | 0 |
| 6 | Four Corners Dairy | 2024-12-19 | 7 | 7 | 9 | 9 | All SEL | 0 | 0 | 4 | 25 |
| 6 | Four Corners Dairy | 2025-01-02 | 8 | 8 | 8 | 0 | All BLK | 11 | 31 | 0 | 0 |
| 6 | Four Corners Dairy | 2025-01-16 | 9 | 9 | 7 | 7 | All SEL | 0 | 0 | 4 | 28 |

… (56 more rows in the original file)

**Sheet: Baseline**

| Groups before treatment, and what went into the quarters |   |   |   |
|---|---|---|---|
| Before treatment | BLK | SEL | Note |
| Cows enrolled | 506 | 575 |   |
| Lactation number, mean | 2.3004 | 2.1217 |   |
| First-lactation cows | 0.3498 | 0.3878 |   |
| Clinical mastitis in the lactation just ended | 0.1324 | 0.1235 |   |
| Linear score, last test before dry-off, mean | 3.1944 | 3.2238 |   |
| Last test milk (lb), mean | 52.4875 | 52.8287 |   |
| Quarters infected at dry-off | 0.192 | 0.2202 | SEL started 2.8 pts higher (0.0 to 5.5); adjusted for in the primary model |
| Days dry, mean (after allocation) | 54.1501 | 54.8779 |   |
| Calving ease, mean (after allocation) | 1.4564 | 1.4776 |   |
| First-test milk, lb, mean (after allocation) | 72.1251 | 70.1268 | Lower on SEL; infection lowers milk, one reason not to adjust for it |
| Tube log (all enrolled cows) | BLK | SEL | Note |
| Working quarters | 2014 | 2288 |   |
| Quarters given an antibiotic tube | 1998 | 747 |   |
| Share of quarters tubed | 0.9921 | 0.3265 | Selective used about two-thirds fewer tubes |
| Cows in primary analysis with any quarter not tubed per protocol | 4 | 57 | BLK: out of tubes. SEL: mostly culture-negative quarters tubed anyway. Analysed as allocated; version E3 drops these cows. |
| Quarters in primary analysis not tubed per protocol | 16 | 170 |   |

**Sheet: Methods**

| Definitions, models and assumptions |   |
|---|---|
| Item | What was done |
| Files used | All nine files in the folder. No value was corrected. Joined on herd plus ear tag; every row matched an enrolled cow. The protocol is version 2.0. |
| Infection, lab part | Section 8 rule applied to each sample: Staph. aureus or Strep. agalactiae at 100 CFU/mL or more, any other organism at 200 or more, either of two organisms. CONTAM = no result. Positive if either FRESH1 or FRESH2 is positive; one usable sample is enough. |
| Infection, mastitis part | Quarter with a MAST event after dry-off and up to 14 DIM (the last possible FRESH2 day) counts as infected. No quarter has both such an event and a fresh culture. Analyst decision, not in the protocol. |
| Who is analysed | Cows as allocated (section 10), that calved and were still there to be sampled. |
| Missing quarters | 278 of 4,180. Multiple imputation, 200 sets, from a multilevel probit model with group, herd, lactation, dry-off culture, random dry-off day and cow effects, and a herd-varying treatment effect. A cow with one quarter infected gives her other quarters a raised chance. Pooled by Rubin's rules with … |
| Primary model, infections | Linear regression of infection on group, with herd, lactation (1 to 5+) and quarter dry-off culture status. The group coefficient is the risk difference the protocol asks for. Lactation and dry-off status are the two adjustments section 10 allows. |
| Intervals | CR2 cluster-robust standard errors with Satterthwaite degrees of freedom, clustered on herd by dry-off day (111 clusters). The day is the randomised unit in nine herds. This also covers correlation of quarters within a cow. |
| Why not adjust for days dry, calving ease, first-test milk | All three are measured after treatment. Days dry and calving could be affected by it, and a fresh infection lowers first-test milk, so adjusting can remove part of the effect being measured. First-test milk is also missing for every cow without DHI tests (61 of the 1,050 cows in the primary … |
| Primary model, cell counts | Linear mixed model (REML) on every test with a cell count, 5 to 305 DIM. Fixed: herd, lactation, any quarter infected at dry-off, lactation curve (linear, quadratic and exp(-0.05 DIM)), separate slope for first-lactation cows, group, group by DIM. Random intercept and slope per cow (correlated) and … |
| Cows that leave early | Their tests up to leaving are used. The mixed model is valid if leaving depends only on what was already recorded. B1, B2 and D1 to D4 probe that. |
| Herd question | Scorecard gaps simulated 10,000 times from the multilevel model with one common treatment effect, the trial's own cluster sizes, and its day-to-day and cow-to-cow variation. |
| Limits of the allocation | In nine herds crews knew the culture results before allocation, and with blocks of four lines the coming day's group could sometimes be worked out. The data cannot show whether this affected which cows were dried off on which day. At dry-off SEL had slightly more infected quarters (Baseline sheet). |
| Who knew the treatment | The protocol describes no blinding. Farm staff who recorded clinical mastitis could know what a cow received, which may affect how readily a case was recorded. The laboratory cultures are less open to this. |
| Multiple comparisons | The primary infection comparison is the only confirmatory test. Nothing else is adjusted for multiplicity. |
| Rough size of a follow-on trial | Using the precision seen in the three cow-by-cow herds (SE 3.3 pts from 260 cows), 80% power to clear a 5-pt margin needs about 881 cows if there is truly no difference, and about 1,956 if selective is truly 1.6 pts worse. Based on three herds, so a guide only. |
| Software | Python (numpy, scipy, pandas, statsmodels). The CR2, multilevel probit and mixed-model routines were written for this analysis; the mixed model was checked against statsmodels (drift 0.070 in both). |

**Sheet: Quarter data**

| One row per working quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fresh and lab columns: 1 = infected by the section 8 rule, 0 = not, blank = no usable result. Imputed chance is the share of 1,000 model draws in which the quarter was infected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Herd | Ear tag | Quarter | Group | Dry-off date | List line | Lactation | Dry-off culture | Tube | FRESH1 | FRESH2 | Lab result | Mastitis day (DIM) | Early mastitis | Observed outcome | Calved |
| 1 | 1142 | LF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1142 | RF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 1142 | LR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1142 | RR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1497 | LF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1497 | RF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1497 | LR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1497 | RR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1538 | LF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1538 | RF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1538 | LR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1538 | RR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1688 | LF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1688 | RF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1688 | LR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1688 | RR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1716 | LF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 1716 | RF | BLK | 2024-09-26 | 1 | 2 | Infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1716 | LR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1716 | RR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1795 | LF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1795 | RF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1795 | LR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1795 | RR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1991 | LF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 1991 | RF | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 1991 | LR | BLK | 2024-09-26 | 1 | 2 | Infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 1991 | RR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 0 |   | 0 |   | 0 | 0 | Y |
| 1 | 2047 | LF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2047 | RF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2047 | LR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2047 | RR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2111 | LF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2111 | RF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2111 | LR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2111 | RR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S |   | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2165 | LF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2165 | RF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2165 | LR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2165 | RR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S |   | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2300 | LF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 2300 | RF | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2300 | LR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2300 | RR | BLK | 2024-09-26 | 1 | 3 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2307 | LF | BLK | 2024-09-26 | 1 | 1 | Infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 2307 | RF | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2307 | LR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2307 | RR | BLK | 2024-09-26 | 1 | 1 | Not infected | AB+S | 0 | 0 | 0 |   | 0 | 0 | Y |
| 1 | 2883 | LF | BLK | 2024-09-26 | 1 | 2 | Infected | AB+S | 0 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 2883 | LR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 0 | 1 |   | 0 | 1 | Y |
| 1 | 2883 | RR | BLK | 2024-09-26 | 1 | 2 | Not infected | AB+S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1414 | LF | SEL | 2024-10-10 | 2 | 2 | Not infected | S |   |   |   |   | 0 |   | N |
| 1 | 1414 | RF | SEL | 2024-10-10 | 2 | 2 | Infected | AB+S |   |   |   |   | 0 |   | N |
| 1 | 1414 | LR | SEL | 2024-10-10 | 2 | 2 | Infected | AB+S |   |   |   |   | 0 |   | N |
| 1 | 1414 | RR | SEL | 2024-10-10 | 2 | 2 | Infected | AB+S |   |   |   |   | 0 |   | N |
| 1 | 1477 | LF | SEL | 2024-10-10 | 2 | 3 | Not infected | S | 1 | 1 | 1 |   | 0 | 1 | Y |
| 1 | 1477 | RF | SEL | 2024-10-10 | 2 | 3 | Not infected | S | 1 | 1 | 1 |   | 0 | 1 | Y |

… (4,245 more rows and more columns in the original file)
