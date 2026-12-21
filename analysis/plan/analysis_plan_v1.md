> **Copy with one change.** The name that the model under study had when this was written is replaced by "[Claude Opus 5.6]" in 9 places. Nothing else differs from the original, which carries the time stamp. Its checksum is not given here, because that earlier name, which is not public, could be worked out from it.

# Analysis plan: an AI agent attempts every computer task in O*NET

Version 1. Written on 2026-12-11, starting at 01:58 UTC, by the AI assistant ([Claude Opus 5.6]) that prepares the paper. The finished file's SHA-256 hash and time are posted in the project thread. Later changes will be made as dated additions and never by editing this file.

## 1. What was known when this was written

Seen before writing, and used to form the predictions below:

- The pilot (43 ordinary tasks, 14 hard ones).
- The published results of 323 hard assignments, graded with the first method (minutes needed to fix the work). In them, drawings and designs needed the most fixing and records and forms the least; work for jobs with more preparation and higher pay needed more fixing; longer assignments needed more; and results of two tasks from one job differed about as much as those of tasks from different jobs (estimated share of variance between occupations: zero, from 24 jobs with more than one result).
- The comparison with professionals on 98 GDPval tasks under the first two grading methods. Three AI judges preferred [Claude Opus 5.6]'s work to the professional's in every one of 92 tasks, Claude Opus 4.5's in 79 of 97 and Claude Opus 4.7's in 85 of 90. Human experts have published rates of wins plus ties of 63.1% and 80.3% for the last two (on all 220 tasks).
- One sentence about the trial of everyday assignments: the first four, graded with the second method, were "all better than most professionals".

Not seen: any grade given by the third and final grading method (judge3.py, introduced at about 01:40 UTC on 2026-12-11), on any kind of work, and any other grade from the full run of everyday assignments. At 01:46 UTC one task of the full run was finished and 631 had been begun.

## 2. Data

- **Everyday run.** All 5,327 O*NET 31.0 task statements that two AI coders and an AI tie-breaker classed as work that can be done entirely at a computer, in 806 occupations. One assignment per statement, one attempt by [Claude Opus 5.6].
- **Hard run.** About 390 of the same statements, each with a second, much harder assignment (one to two expert days, with traps), regraded with the final method.
- **GDPval.** 98 of the 220 public tasks, each with the deliverable of an experienced professional and with attempts by [Claude Opus 5.6], Claude Opus 4.5 and Claude Opus 4.7.
- **Twins.** One everyday task in 40, picked by a hash of its number, also has an attempt made in a hurry, a copy of the finished work with three planted mistakes, and a second grading from scratch.

## 3. Outcomes

Every piece of work goes through the same steps: two inspectors report mistakes, a checker confirms or rejects each, and three judges who know the confirmed mistakes grade the work. All are [Claude Opus 5.6].

- **Professional standard**: the middle of the three grades is 4 ("what a good, experienced professional would hand in") or 5 ("better than most").
- **Mistake that matters**: the checker confirmed at least one mistake that would mislead, hold up or harm someone who relies on the work.
- **Standing**: 100 minus the middle answer to "how many of 100 experienced professionals would hand in something better".

These three are the main outcomes. Also reported: the full distribution of grades, the share that is at least good enough (grade 3 or higher), the share that is wrong or unsafe (grade 1), and the number and kinds of confirmed mistakes.

## 4. Predictions and tests

Each prediction has one outcome and one test. The nine share Holm's correction at a family-wise 5%. Tests are two-sided, except that predictions 3 and 8 state a range; their p-value is the share of bootstrap draws that fall outside it. Everything else is exploratory and will be called that. Predictions that fail will be reported like those that hold. The code is written and tested on the pilot and the hard run before any grade of the everyday run is read.

1. **Level, standard.** The share of everyday assignments at professional standard is higher than the share of the professionals' GDPval deliverables at professional standard. Difference of shares, bootstrap (occupations resampled for O*NET, tasks for GDPval; 5,000 draws).
2. **Level, mistakes.** The share of everyday assignments with a mistake that matters is lower than among the professionals' GDPval deliverables. Same test.
3. **The frontier is jagged inside jobs.** Job family and occupation together account for less than 25% of the variance in standing that is not grading noise. Mixed model with random intercepts for family and occupation (REML); grading noise is estimated from the tasks graded twice and taken out of the residual; bootstrap interval over occupations.
4. **Kind of work.** Standing is lower for drawings, designs, sound and other things made to be seen or heard than for the other kinds, and higher for records and forms than for the other kinds. Two contrasts, both required, standard errors clustered by occupation. The kind is coded from the statement and the assignment's title, summary and deliverable, by a coder that never sees results.
5. **Size.** Standing falls as the author's estimate of expert hours rises. Slope on log2(hours), clustered by occupation.
6. **Difficulty.** For statements with both a hard and an everyday assignment, standing is lower on the hard one. Paired difference, bootstrap over statements.
7. **Preparation.** Mean standing is lower in occupations with a higher O*NET job zone. Weighted least squares over occupations, weights by the precision of each mean. Also shown with the estimated hours held constant.
8. **Exposure is not performance.** Across occupations, the rank correlation between mean standing and the GPT-4 exposure score of Eloundou and others (2024) is small, between -0.2 and 0.2. Bootstrap over occupations.
9. **AI-written assignments flatter the AI.** In the occupations GDPval covers, [Claude Opus 5.6]'s work has a mistake that matters more often on GDPval's human-written tasks than on the AI-written everyday assignments, holding constant the hours an AI estimated for each. Linear probability model with occupation fixed effects, clustered by occupation.

Prediction 3 says nothing about why tasks inside a job differ. Differences between assignments and between attempts at the same assignment are part of it. If machine time allows, a random 150 statements get a second, independent assignment and attempt, and the same 150 get a second attempt at the first assignment. The variance will then be split into statement, assignment, attempt and grading.

## 5. Correcting for graders that lean toward AI

The graders are AI and grade AI work, so their view of AI against people needs a correction. Two older models serve as anchors, because human experts have compared their GDPval work with the professionals' and the rates are published.

- For each anchor, find the number of points d to take off the standing of the AI's work so that the share of tasks on which it is at least as good as the professional's equals the published rate of wins plus ties. Use the mean of the two values of d, and report both. The bootstrap interval resamples tasks and adds the sampling error of the published rates.
- Apply d to [Claude Opus 5.6]'s GDPval work to get a corrected share that is at least as good as the professional's. Apply it to the everyday run to get the share with a corrected standing at least as high as the typical (median) professional's GDPval deliverable.
- Both anchors are weaker than [Claude Opus 5.6], and published work finds that AI judges overrate models as strong as themselves more than weaker ones. The correction may therefore be too small. So the paper will also report the tipping point: how many points the lean would have to be for the corrected share to fall to one half.
- Repeat with wins only for Opus 4.5 (about 48%, read off the published chart), and with each anchor alone.

## 6. Do the grades mean anything?

- Share of twin pairs in which the careful attempt has the higher standing than the hurried one and than the sabotaged one (ties count one half).
- Share of planted mistakes that the checker confirmed, separately for the serious one and the two moderate ones. The matching of planted to confirmed mistakes is done by an AI and a sample is checked by hand.
- Agreement between the two separate gradings of the same work: intraclass correlation for standing, kappa for the two yes/no outcomes. The agreement of the three judges with each other is reported but not used as reliability, because they are copies of one model reading the same list of mistakes.
- Agreement of Claude Opus 5.5 and Claude Sonnet 5.5 with [Claude Opus 5.6] wherever their votes exist from the earlier methods.
- If the careful attempt beats the sabotaged one in fewer than 70% of pairs, or the intraclass correlation is below 0.5, the paper will draw no conclusion from single tasks or single occupations and will report only totals.
- The share of work with a mistake that matters will also be shown corrected for mistakes the graders miss (Rogan-Gladen estimator, with the detection rate of serious planted mistakes). Planted mistakes may be easier to find than natural ones, so this is a lower bound on the correction.

## 7. Weights, missing results and an unfinished run

- The main numbers give every statement the same weight. Two other weightings are reported: by O*NET importance and relevance within occupations, and by employment across occupations, with the employment of a six-digit occupation divided equally among its O*NET sub-occupations.
- Attempts in which another model did part of the work are left out and counted.
- Tasks that never finish are counted by the stage at which they stopped. The level is also reported with all of them counted as below standard and as containing a mistake that matters.
- If the run ends early, the analysis uses the positions in the pre-set order up to the last one before which at least 99% of tasks are finished, so that quick tasks are not over-represented.
- Occupation results are shrunken toward their job family (empirical Bayes) and shown with 90% intervals. Occupations are not ranked on fewer than five tasks.
- If the GDPval work is graded without the answer list that the checker has for O*NET assignments, predictions 1, 2 and 9 are repeated on a random 300 everyday tasks checked again without that list.

## 8. What this study cannot show, whatever the results

No person has graded any of this work. The assignments are written by the model that attempts them, from one-line statements. The results describe single, self-contained pieces of simulated work, and not jobs. A check by people would be needed before the level (predictions 1 and 2) could be claimed for real work. With 205 everyday assignments, each judged blind by an expert, the share of work at professional standard could be pinned down to within 7.5 points if experts and AI graders disagreed on 30% of them (5 points would need about 460).
