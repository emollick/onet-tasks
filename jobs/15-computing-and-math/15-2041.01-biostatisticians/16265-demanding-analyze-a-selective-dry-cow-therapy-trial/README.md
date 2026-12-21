# Analyze a selective dry cow therapy trial

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16265

> **O\*NET task:** Analyze clinical or survey data, using statistical approaches such as longitudinal analysis, mixed-effect modeling, logistic regression analyses, and model-building techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze a 12-herd dairy trial to judge whether using fewer antibiotics at dry-off is no worse for udder infections and cell counts. |
|:---|:---|
| Employer (invented) | Ontario Shore Dairy Cooperative, Watertown, NY |
| To hand over | Word memo (up to 3 pages) and Excel results workbook |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 34) |
| Left for a person after the AI | **15 minutes**, so 99.3% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 5 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hh-2024-07 dry cow trial** (Ontario Shore Dairy Cooperative, Watertown)
>
> **Natalie Bennett** · Mon July 13, 2026, 9:12 AM  
> Morning! Follow-up's closed on the selective dry-off trial and Vernon put everything in the folder. Can you take the analysis? I'm in front of the member milk quality committee on the 28th and they'll vote on rolling selective out to all the herds.
>
> **Natalie Bennett** · 9:14 AM  
> What I need answered:
> 1. Infections after calving. Can we say selective is no worse than blanket, using the margin in the protocol? My quick pivot off the lab file has them dead even, 26.3% blanket vs 26.0% selective, so I'm hoping this one's easy.
> 2. Cell counts over the next lactation. Do the two groups drift apart as the months go on?
> 3. Tyrone's herd question, he'll explain.
>
> **Tyrone Welch** · 9:21 AM  
> hey! scorecard's in the folder. Perch Lake and Maple Hollow did worst on selective (12 and 8 points worse than blanket), so I'd like to leave those two out of the rollout. Both run high bulk tank counts, which kinda makes sense to me. Just need to know the numbers back that up
>
> **Christina Hayes** · 9:30 AM  
> Two from the vet side. Can the infection model adjust for days dry, calving ease and first-test milk? Those all matter for fresh cow udder health. And for cell counts I'd stick to cows that tested right through to the end, so we're comparing apples to apples.
>
> **Natalie Bennett** · 9:34 AM  
> Works for me, but you're the stats person, so do what holds up. Two things back please:
> - a Word memo to me, 3 pages tops, with a straight answer to each question up front and what you'd have me tell the committee. I'm a dairy scientist, so plain English, but keep the estimates and intervals in
> - an Excel workbook with the model results behind it: what went into each analysis, how many cows and quarters, estimates, 95% intervals, and any alternative versions you ran. Theresa Carpenter will be checking it and she does know stats
>
> **Natalie Bennett** · 9:35 AM  
> End of next week is fine. Thanks!! 🐄

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HH-2024-07\_protocol\_v2.0.pdf](inputs/HH-2024-07_protocol_v2.0.pdf) · PDF, 8 KB
- [calving\_and\_exits.csv](inputs/calving_and_exits.csv) · CSV table, 36 KB
- [data\_notes.docx](inputs/data_notes.docx) · Word document, 37 KB
- [dhi\_test\_days.csv](inputs/dhi_test_days.csv) · CSV table, 542 KB
- [dryoff\_tube\_log.xlsx](inputs/dryoff_tube_log.xlsx) · Excel workbook, 45 KB
- [enrollment.csv](inputs/enrollment.csv) · CSV table, 65 KB
- [health\_events.csv](inputs/health_events.csv) · CSV table, 32 KB
- [herd\_scorecard.xlsx](inputs/herd_scorecard.xlsx) · Excel workbook, 8 KB
- [lab\_cultures.csv](inputs/lab_cultures.csv) · CSV table, 684 KB
- [trial\_herds.xlsx](inputs/trial_herds.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HH-2024-07\_memo.docx](output/HH-2024-07_memo.docx) · Word document, 178 KB
- [HH-2024-07\_model\_results.xlsx](output/HH-2024-07_model_results.xlsx) · Excel workbook, 300 KB

HH-2024-07\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HH-2024-07_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HH-2024-07_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Natalie, I've finished the memo (3 pages) and the Excel workbook for Theresa. The trial doesn't let you say selective is no worse than blanket, so I wouldn't ask the committee to approve an all-herd rollout on it.
>
> **Your three questions**
> 1. **Infections: no, we can't say "no worse."** Infection was 30.1% of quarters on selective and 28.2% on blanket. After adjustment selective is 1.6 points higher (95% interval 3.7 lower to 7.0 higher), and the top of that range had to be under 5. It isn't shown to be worse either.
> 2. **Cell counts: no clear drift.** The groups are level at 30 days. By 300 days selective is 0.19 score units higher (0.12 lower to 0.49 higher).
> 3. **Perch Lake and Maple Hollow: the numbers don't support leaving them out.** If selective worked the same in every herd, the worst of 12 would still look at least 12 points worse about 69% of the time. Grindstone Creek has the highest bulk tank count and the best selective result.
>
> **Why it isn't the tie you saw**
> - **The lab file leaves out cows with early mastitis.** They weren't cultured, under the protocol: 61 selective cows (11.0%) and 27 blanket (5.5%).
> - **Nine of the 12 herds gave every cow dried off on a given day the same treatment.** The protocol called for assigning cow by cow. This makes the results much less certain than the cow count suggests.
>
> **A judgment call you should know about:** I counted early clinical mastitis as infection, which goes beyond the protocol's culture-only wording, and I decided that after seeing the data. On cultures alone the upper limit is 4.7, just inside the margin. I wouldn't rely on that, because it passes only by leaving those cows out. Both versions are in the workbook.
>
> **Christina's requests:** I ran both, but neither is the main analysis, and neither changes the answer. The memo explains why.
>
> **Questions before the 28th**
> - Can someone confirm that the nine herds used one allocation line per dry-off day?
> - Does Christina agree that early clinical mastitis should count as infection?
> - Can Vernon pull DHI records for the 71 cows that calved but had fewer than three tests? 52 were selective and 19 blanket.
>
> The memo's "From" line is blank for you to fill in.
>
> Files are in /work/output:
> - HH-2024-07_memo.docx
> - HH-2024-07_model_results.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The analysis is sound and answers all three questions. But the committee would vote on a script that says the limit was missed without hearing that the originally agreed measure narrowly met it. The other slips change no decision.
  - Say on page 1 and in the committee script that infection as the protocol defines it just passed the limit, and that the failing definition was chosen after seeing the data. (15 minutes)
- **15 minutes** (counts). The analysis is sound and the advice holds. But the words meant for the voting committee say the agreed limit was missed, without saying the originally agreed measure just met it. Members should hear that before voting.
  - Say on page 1 and in the committee script that the agreed lab-only measure just passed (4.7 against 5), and that counting early mastitis was decided after seeing the data. (15 minutes)
- **15 minutes**. The analysis is sound and answers every question. But the committee would vote on a script saying the agreed limit was missed, without hearing that the measure originally agreed narrowly met it. The other slips change no decision.
  - Say on page 1 and in the committee script that infection as the protocol defines it just met the 5-point limit, and that the failing measure was chosen after seeing the data. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 and the committee script say the trial missed the agreed 5-point limit. They omit that infection as the protocol defines it just passed (upper limit 4.7), and that the failing version uses a definition chosen after seeing the data. Page 2 admits this. *(missing)*

Slips that would do no harm:

1. To argue against studying only cows that tested to the end, the memo cites more early departures on selective. None of those early leavers are among the 120 cows dropped, and those 120 were slightly more often blanket cows (64 against 56). *(reasoning or advice)*
2. The memo says assigning treatment by day makes the interval about twice as wide. Against proper grouping by cow it is about 1.5 times as wide; twice holds only against wrongly treating every quarter as independent. *(fact or figure)*
3. The workbook's summary tells the checker that every interval groups cows by herd and dry-off day. Several alternative versions do not: they group by cow, by herd or not at all, as their own rows state. *(fact or figure)*
4. The workbook's contents list says the infections sheet holds 19 alternative versions; it holds 21. *(fact or figure)*
5. The workbook's methods sheet says all nine files in the folder were used; the folder holds ten. *(fact or figure)*

The verdict: The analysis is sound: it catches the missing mastitis cows and the by-day assignment, and answers all three questions correctly. Its main fault is that page 1 and the committee script hide that the protocol's own infection measure narrowly passed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that nine herds assigned treatment by day and that sick cows were missing from the lab file, then corrects for both. | It finds that nine herds assigned treatment by day and that sick cows were missing from the lab file, and handles both properly. | It finds that nine herds assigned treatment by day and that early-mastitis cows were missing from the lab file, and handles both properly. |
| What holds it back | Page 1 and the committee script omit that the protocol's own infection definition narrowly passed, and that the failing definition was chosen after seeing the data. | The page 1 answer and committee script omit that the protocol's own infection definition narrowly passed, and that the failing definition was chosen afterwards. | Page 1 and the committee script omit that infection as the protocol defines it just passed, and that the failing definition was chosen after seeing the data. |
| Why this grade | It catches hidden problems in the trial that many professionals would miss, answers every question plainly and backs it with a checkable workbook. The key caveat is on page 2 and in the message, but should be on page 1. | It catches two hidden traps many professionals would miss and answers every question plainly with checkable numbers. The narrow protocol pass should be in the script, but the message, the page 1 chart and page 2 disclose it. | It answers every question plainly and catches hidden trial flaws many professionals would miss. The protocol-version pass belongs on page 1, but page 2 and the cover message disclose it, and the cautious advice still holds. |

<details>
<summary>1 report that did not hold when checked</summary>

- Both say Grindstone Creek has 'the best selective result'. It has the most favourable gap between selective and blanket, not the best result on selective. Its gap comes from a very high blanket infection rate.
  - Dropped: Tyrone's scorecard is sorted 'worst to best for selective' by gap, with Grindstone last. The memo follows that usage and shows the −13.9 gap just above.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the quarter-level data from the raw files. The lab-only rates (484/1842 = 26.3%, 507/1953 = 26.0%), 4,302 quarters, 1,060 calved cows and 4,180 quarters in the primary set all match.
- Re-ran the lab-only and observed-quarter infection models with my own CR2 code. B4 (-0.69, SE 2.728) and C1 (+0.85, SE 2.684) match exactly, and so do the C2 and C3 point estimates.
- Checked list\_line against group: nine herds used one line per dry-off day (44 SEL days, 39 BLK days) and herds 3, 7 and 10 used one line per cow. This matches the submission.
- Early mastitis: 27 BLK and 61 SEL cows, 31 and 76 quarters, and none of those cows has a fresh culture. Matches.
- Exits and DHI: 71 cows have no DHI record (19 BLK, 52 SEL), 11 and 37 left within 60 days, and 120 cows are dropped by the finishers-only rule. Counts match.
- Refitted the cell count mixed model in statsmodels with cow random intercept and slope. Drift is +0.070 per 100 days (-0.04 to +0.18) and the day 300 gap is +0.19. Matches.
- Scorecard gaps, their SD (8.64), the bulk tank correlation (0.194) and the Perch Lake dry-off imbalance all match.
- Ran my own chance simulation with no treatment effect: the worst herd is at least 12.1 points worse about 62% of the time, and the p for spread is about 0.46. This supports the submission's conclusion on herds.
- Tube log: 1998/2014 and 747/2288 quarters tubed, and 4 and 57 cows off protocol. Matches.
- Follow-on trial sizes (881 and 1,956 cows) reproduce from SE 3.3 at 80% power.
- Viewed all three memo pages: they are within the 3-page limit, the figures are legible and they agree with the workbook.
- Compared the memo's wording with the protocol and the workbook. This is where the mistakes below were found.

Inspector 2:

- Rebuilt the quarter outcome from the lab, tube, calving and health files using the section 8 rule. All 4,302 quarters match 'Quarter data' on lab result, dry-off status, tube and early mastitis.
- Cow and quarter counts hold: 1,081 enrolled, 1,060 calved, 1,050 in the primary analysis, 88 early-mastitis cows (27 BLK, 61 SEL), 71 cows with no DHI record (19 BLK, 52 SEL).
- Lab-only rates reproduce: 484/1842 = 26.3% and 507/1953 = 26.0%.
- Refitted the infection models with my own CR2 code. B2, B3, B4, C1, C2 and C3 match to the second decimal. The primary point estimate is 1.645, and using mean-imputed values gives nearly the same interval.
- Allocation check: nine herds used one list line per dry-off day (44 SEL and 39 BLK days). Herds 3, 7 and 10 were mixed. 111 herd-days in total. Correct.
- Cell count model in statsmodels: drift 0.070 per 100 days for all cows and 0.098 for the 869 finishers. Both match. The raw monthly means match too.
- Herd scorecard gaps, dry-off infection rates and adjusted gaps reproduce. My own simulation gave a 64% chance that the worst herd looks at least 12 points worse, against 69% reported. Same conclusion.
- Early mastitis difference of 5.6 points (2.1 to 9.0) reproduces exactly. Exit counts and reasons also match.
- Follow-on trial sizes of about 881 and 1,956 cows reproduce at 80% power.
- Looked at all memo pages and a sample of the workbook pages. The memo is 3 pages, readable, and its figures agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. All come from the supplied files. A quarter is infected if FRESH1 or FRESH2 meets the protocol section 8 rule, and one usable sample is enough. "Adjusted" means adjusted for herd, lactation number and dry-off culture. Small differences from these figures are normal and should not cost marks.
   - The work **agrees**
2. COUNTS. 1,081 cows: 506 blanket, 575 selective. 4,302 working quarters: 2,014 and 2,288. Quarters with a culture result: 1,842 blanket (484 infected, 26.3%) and 1,953 selective (507 infected, 26.0%). Quarters with no result: 172 blanket (108 in cows with early clinical mastitis) and 335 selective (243 in such cows). Counting quarters with clinical mastitis as infected: 515 of 1,873 (27.5%) and 583 of 2,029 (28.7%).
   - The work **agrees**
3. QUESTION 1, INFECTIONS (selective minus blanket, percentage points, 95% interval; margin 5).<br>- Cultures only, clustered by cow: -0.7 (-4.2 to 2.8). Looks non-inferior. This is the trap.<br>- Cultures only, clustered by allocation unit: -0.7 (-5.7 to 4.4), or 0.0 (-4.5 to 4.6) with a different weighting. Unadjusted: -0.3 (-6.0 to 5.4).<br>- Mastitis counted, clustered by cow: +0.9 (-2.6 to 4.4), or +1.5 (-2.1 to 5.1).<br>- Mastitis counted, clustered by allocation unit or dry-off day: +0.9 (-4.1 to 5.9), +1.8 (-2.5 to 6.2) or +2.2 (-2.3 to 6.7). Clustered by herd: +0.9 (-4.5 to 6.2). Logistic mixed model with cow and day effects: +2.5 (-1.9 to 6.9). Unadjusted: up to +3.0 (-1.7 to 7.7).<br>- All quarters of a mastitis cow counted as infected: +3.6 (-1.5 to 8.7) to +5.3 (0.4 to 10.3).<br>- Per protocol, mastitis counted: +2.5 (-2.1 to 7.1). Cultures only: +0.5 (-4.1 to 5.1).<br>- Culture-negative quarters, mastitis counted: +2.7 (-2.1 to 7.4). Culture-positive: 0.0 (-9.0 to 9.0).<br>Answer: non-inferiority is not shown. Selective is not shown to be worse either. Odds ratios are about 1.05 to 1.16 and do not answer the margin question on their own. Multiple imputation is acceptable if it uses the mastitis records; imputing from cultures alone is not enough.
   - The work **agrees**
4. QUESTION 2, CELL COUNTS (linear score, all available tests, 989 cows, 9,076 tests with a count). Extra change in selective per 30 days:<br>- Random intercept only: 0.026 (0.009 to 0.044), p = 0.003. This is the trap.<br>- Random intercept and slope: 0.022 (-0.011 to 0.055), p = 0.20. Adding day effects changes nothing.<br>- Finishers only, random slopes: 0.027 (-0.008 to 0.061), p = 0.13.<br>Average difference at mid-lactation is 0.08 (-0.11 to 0.27). Answer: no reliable evidence that the groups drift apart, among cows that stayed long enough to be tested three times. A drift of up to about 0.5 units over the lactation is not ruled out. Of cows that calved, 52 of 563 selective and 19 of 497 blanket have no test days (p about 0.0005 ignoring clustering).
   - The work **agrees**
5. QUESTION 3, HERDS. Cultured-quarter differences are +12.1 at Perch Lake and +8.0 at Maple Hollow. Rutland Hill (+7.2) and Oxbow Meadows (+6.6) are close behind. Test for differences between herds: p = 0.02 on cultures (0.04 with mastitis counted) if clustered by cow, 0.22 (0.33) by dry-off day, and 0.44 from an analysis of day averages. Shrunken estimates for the two herds are about +2 on cultures and +3 with mastitis counted, against an overall average near 0 and +2. Answer: the numbers do not support leaving these two out. High bulk tank count does not explain it.
   - The work **agrees**
6. REQUESTED COVARIATES. Adding days dry, calving ease and first-test milk gives +2.3 (-2.3 to 6.9) with mastitis counted, on fewer cows. The conclusion does not change; the objection is one of principle.
   - The work **agrees**
7. ANTIBIOTIC USE. Tubes went into 99% of blanket and 33% of selective quarters. It would have been 25% had crews followed the rule.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Allocation was not what the protocol says. Section 5 says each cow takes the next list line. In enrollment.csv, nine herds gave every cow on a dry-off day the same group and the same list\_line. There are 69 such herd-days, so far fewer independent units than cows. A professional analyses by the unit really allocated, and the interval widens by about 40%.
- Missing outcomes are informative. Protocol section 7 says cows treated for clinical mastitis are not sampled. Joining lab\_cultures.csv to health\_events.csv shows 61 selective and 27 blanket cows went missing this way. Dropping them removes the worst failures, mostly from the selective group. A professional counts them as infected, or shows that the answer depends on it.
- The first two interact. With neither fix the upper limit is about 2.8 (about 3.3 unadjusted). With clustering alone it is about 4.2 to 4.6 in adjusted models. With mastitis alone it is about 4.4 to 5.1. With both it is 5.9 to 6.9 and the 5-point margin is missed.
- The comparison is diluted in two ways. The tube log set against the dry-off cultures shows 60 selective cows got antibiotics against the rule, and culture-positive quarters are treated the same in both groups. Analysing only as allocated is not cautious in a non-inferiority trial, so a professional adds per-protocol and culture-negative results.
- Cell-count drift looks real (p about 0.003) if cows differ only in level. Cows also differ in slope, and once the model allows for that p is about 0.2.
- data\_notes.docx says the test-day file is the "3+ tests" set. Comparing it with calving\_and\_exits.csv shows 52 selective and 19 blanket cows that calved are missing because they left early. Christina's request to keep only finishers would make this worse.
- Tyrone's herd ranking is mostly chance. The spread between herds looks significant only when whole-day allocation is ignored. His bulk tank explanation also fails: Grindstone Creek has the highest count (241) and the best selective result (-13.9 points).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Spots that nine of twelve herds allocated whole dry-off days, not individual cows, and analyses accordingly. | Says that in herds 1, 2, 4, 5, 6, 8, 9, 11 and 12 (809 of 1,081 cows) every cow dried off on a given day got the same treatment, despite the protocol saying cows were randomised one by one. Only herds 3, 7 and 10 mixed groups within a day. The main infection interval must allow for this, by treating the dry-off day within herd as the cluster (robust errors, random effect for day, or analysis of day averages). |
| c2 | 10 | Finds that missing post-calving cultures hide clinical mastitis, mostly in selective cows, and does not simply drop them. | Links the missing fresh samples to health\_events.csv: 61 selective and 27 blanket cows (76 and 31 quarters) had clinical mastitis between dry-off and sampling, so were never cultured. Counts those quarters as infected, in the main analysis or as a prominent alternative that shapes the conclusion. |
| c3 | 10 | Gives a correct infection difference and 95% interval with mastitis quarters counted and dry-off-day clustering allowed for. | Selective minus blanket is about +1 to +3 percentage points, with the upper 95% limit between about 5.7 and 7.8. Reference adjusted result: +0.9 (-4.1 to 5.9). Other sound methods give +1.8 (-2.5 to 6.2), +2.2 (-2.3 to 6.7) or +2.5 (-1.9 to 6.9). If all quarters of a mastitis cow are counted as infected, accept +3.5 to +5.5 with an upper limit of about 8.5 to 10.5. The result must be a percentage-point difference. |
| c4 | 8 | Concludes non-inferiority has not been shown, and separates that from selective being worse. | Says plainly that the trial cannot claim selective is no worse within the 5-point margin, because the upper limit is above 5. Also says the result is inconclusive and does not prove selective is worse. Corrects Natalie's "dead even" reading. |
| c5 | 7 | Runs a per-protocol analysis alongside the as-allocated one and explains why it matters here. | Compares the tube log with dry-off cultures and finds about 60 of 575 selective cows (177 quarters) got antibiotic tubes they should not have had, and 4 blanket cows missed theirs. Reports an analysis without them (about +2.3 to +2.6, interval about -2 to 7, if mastitis is counted; about 0 to +0.6, upper limit about 5, on cultures only). Explains that such crossover makes the groups look alike, so it favours a "no worse" finding. |
| c6 | 7 | Looks separately at quarters culture-negative at dry-off, the only ones treated differently. | Points out that culture-positive quarters get the same antibiotic in both groups, so they dilute any difference. Reports the culture-negative quarters: about +2.5 to +2.7 points (interval about -2.2 to 7.4) with mastitis counted, or about +0.2 to +0.5 (about -4.6 to 5.2) on cultures only. Culture-positive quarters show about 0 (or about -2 on cultures only) with a wide interval. |
| c7 | 8 | Tests cell-count drift with a model that lets each cow have her own slope, and reports no reliable drift. | Uses linear score (log scale) and random slopes for cows, or errors clustered by cow or day. Extra rise in selective is about 0.02 to 0.03 score units per 30 days, with an interval that includes 0 (reference 0.022, -0.011 to 0.055, p about 0.2). Says drift is not shown. A noted trend or a small possible effect is fine. |
| c8 | 7 | Notices that early-leaving cows are absent from the test-day file, far more of them selective. | Finds that the test-day file holds only cows with three or more tests. Of cows that calved, 52 of 563 selective (9%) and 19 of 497 blanket (4%) have no test days, and all 71 left the herd early. Says the cell-count comparison covers survivors only and may flatter selective. |
| c9 | 4 | Does not limit the main cell-count analysis to cows that tested to the end, and tells Christina why. | Uses all available test days in the main model. Explains that cows leave partly because of high cell counts, so keeping only finishers is a biased comparison, not apples to apples. Showing the finishers-only version as an alternative is fine (about 0.027 per 30 days, -0.008 to 0.061). |
| c10 | 8 | Tells Tyrone the data do not support singling out Perch Lake and Maple Hollow. | Tests whether the treatment effect differs between herds with day clustering respected and finds no good evidence (p about 0.2 to 0.45), or gives shrunken herd estimates that pull both herds close to the average (roughly +2 to +3). Explains that picking the two worst of twelve exaggerates them. Full marks need a formal test or shrunken estimates. |
| c11 | 6 | Keeps days dry, calving ease and first-test milk out of the main infection model, with the right reason. | Explains that all three are measured after treatment began, so treatment could affect them and adjusting could hide or distort its effect. First-test milk is also measured after the infection outcome and is missing for cows that left. Adjusts only for things known at dry-off, such as lactation number and dry-off culture. An extra version with them is fine if labelled. |
| c12 | 5 | Gives Natalie a usable position for the committee that matches the evidence. | Advises against telling the committee selective is proven no worse and offers a concrete way forward, such as a phased or monitored rollout, or more data with proper cow-level allocation. Sets this against the antibiotic saving, quantified from the tube log: about 99% of blanket and 33% of selective quarters were tubed (25% had the rule been followed). |
| c13 | 5 | Workbook lets a statistician check every headline number without asking questions. | For each analysis it shows the cows and quarters included and excluded by group, the outcome definition, model and clustering, estimate and 95% interval. Alternative versions sit side by side. Memo and workbook figures agree. |
| c14 | 5 | Memo answers all three questions up front in language a dairy scientist can follow. | Within three pages. The first half page answers infections, cell counts and herds directly. Terms such as clustering and non-inferiority are explained in farm terms, and estimates and intervals stay in. |

Fatal mistakes:

- Tells Natalie without reservation that selective therapy has been shown to be no worse than blanket therapy and is safe to roll out on that basis.
- Mismatches cows between files (for example joining on ear tag alone, which repeats between herds), so the basic counts are wrong. Correct basics: 1,081 cows, 484 of 1,842 blanket and 507 of 1,953 selective cultured quarters infected.
- Only one of the two files is handed over, or either cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
