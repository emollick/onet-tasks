# Choose statistical tests for a bakery's winter trials

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › demanding assignment for O\*NET task 9796

> **O\*NET task:** Select statistical tests for analyzing data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and justify the right statistical test for eleven questions from a commercial bakery's winter trials, before anyone runs the analysis. |
|:---|:---|
| Employer (invented) | Schuyler Street Baking Company, Utica, NY |
| To hand over | Excel test plan and two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **30 minutes**, so 97.5% of a person's time is saved (three judges: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Winter trials review: notes and actions**
>
> Tuesday, February 10, 2026, 1:30 pm, upstairs conference room  
> Present: Peggy Nunez, Brian Kelley, Jeremy Peterson, Bryan Brooks, Jerry Walker, Lawrence Friedman, Madison Wong, Luis Moretti (notes)
>
> **Where we are**
>
> - All winter trials are finished and the data files closed on February 6.
> - The question list has eleven questions on it. Nobody has tested anything yet, and Peggy wants it to stay that way until the plan is signed.
> - Madison runs the tests in R starting Monday, February 23. She will run what the plan says, as written.
>
> **Action item 4: test plan (yours)**
>
> Choose the statistical test for each of the eleven questions. Look at how the trials were run and how the data are laid out, but do not run the tests or report any p-values.
>
> Hand over two files by end of day Friday, February 20.
>
> 1. Test plan, Excel (.xlsx). One row per question. For each, give:
>    - the measure being tested and the file and sheet it comes from
>    - the null and alternative hypotheses
>    - what counts as one observation, and how many there are in each group
>    - the test, one- or two-sided, and the significance level
>    - why that test fits
>    - what Madison does if its assumptions do not hold
>    - what result would count as a yes
>
>    Madison should be able to work from it without coming back to you.
>
> 2. Memo, Word (.docx), two pages at most, to Peggy, Brian and Jeremy. Tell them in plain words what to expect back on each question and what they will be able to do with it. None of them has had a statistics course. Peggy signs the plan on the strength of the memo.
>
> QA-ST-07 applies. The question list, the trial log, the data, the customer's letter, the lab's letter and the two emails are all in the inputs folder.
>
> Luis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [QA-ST-07\_statistical\_tests.pdf](inputs/QA-ST-07_statistical_tests.pdf) · PDF, 3 KB
- [adirondack\_fare\_requirements\_SCR-2025-118.pdf](inputs/adirondack_fare_requirements_SCR-2025-118.pdf) · PDF, 3 KB
- [conveyor\_swab\_results.csv](inputs/conveyor_swab_results.csv) · CSV table, 3 KB
- [cookie\_trials\_data.xlsx](inputs/cookie_trials_data.xlsx) · Excel workbook, 14 KB
- [email\_friedman\_icings.eml](inputs/email_friedman_icings.eml) · email, 1 KB
- [email\_peterson\_retraining.eml](inputs/email_peterson_retraining.eml) · email, 1 KB
- [oriskany\_creek\_lab\_letter\_2026-01-30.pdf](inputs/oriskany_creek_lab_letter_2026-01-30.pdf) · PDF, 3 KB
- [packaging\_rejects\_by\_crew.csv](inputs/packaging_rejects_by_crew.csv) · CSV table, 2 KB
- [roll\_trials\_data.xlsx](inputs/roll_trials_data.xlsx) · Excel workbook, 35 KB
- [trial\_log\_winter\_2025-26.docx](inputs/trial_log_winter_2025-26.docx) · Word document, 38 KB
- [winter\_trials\_question\_list.docx](inputs/winter_trials_question_list.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [winter\_trials\_memo.docx](output/winter_trials_memo.docx) · Word document, 39 KB
- [winter\_trials\_test\_plan.xlsx](output/winter_trials_test_plan.xlsx) · Excel workbook, 25 KB

winter\_trials\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="winter_trials_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="winter_trials_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Luis,
>
> The test plan (Excel) and the two-page memo (Word) are ready. I ran no tests on the trial data and report no p-values. I only checked row counts and layout, and confirmed Jeremy's crew list and averages.
>
> **Main points**
> - **Question 11 (Line 3 against Line 1) can't be answered.** Each line ran one dough on its own day, so 40 rolls from each don't help. The plan says not to test it and sets out a repeat trial.
> - **Questions 1 to 3 (Adirondack Fare)** are set up to prove the new roll is close enough, which is what their letter asks. All three must be a yes. If one isn't, the request comes back and the 90-day wait runs past the May 4 ship date.
> - **Question 10 (retraining)** compares the six trained crews with the ten untrained ones. The six were picked on a high October, so their own drop proves little.
> - **Question 7 (icings)** runs first, because Lawrence needs names by the end of February.
>
> **Needed before February 23**
> 1. **Peggy** signs on the "Rules and sign-off" sheet. This also approves six departures from QA-ST-07, each with its reason.
> 2. **Jeremy** gives the most volume he could give up on Rapid. There is a blank for it in question 5. Without it, a "not shown" can't be read as "Rapid is safe".
> 3. **Madison** tries the R lines on made-up numbers. I had no R here, so they have not been run. If they differ from the plan, the plan governs.
> 4. **You** fill in the memo's "From" line, which I left blank. I dated the memo February 20.
>
> **What I assumed**
> - A "project" in QA-ST-07 means one trial number, so 0.05 is divided within a trial and not across all eleven questions.
> - Only the customer's limits count as one-direction requirements. Questions 4 to 10 stay two-sided.
> - Oven volume is tested as volume per gram, so a heavier roll doesn't count as a bigger one.
> - The log has no trial number for the retraining. Someone needs to assign one for filing.
>
> **One for Brian:** all the customer evidence comes from Line 1 on the Standard oven profile. If the roll will be made on Line 3 or on Rapid, he should ask Stephanie Ford whether it still counts.
>
> Files are in output/:
> - winter_trials_test_plan.xlsx
> - winter_trials_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The tests are well chosen and clearly explained, and the unanswerable question is caught. But the retraining question would come back \"not settled\", an outcome the memo never mentions to Jeremy or to Peggy, who signs on it.
  - Rework the retraining question's pre-check, which the existing data already fail, so it can't block an answer unfairly, and make the plan, R lines and memo say the same thing. (30 minutes)
- **30 minutes** (counts). The tests fit how the trials were run, and Madison can work from the plan. But the retraining question is bound to return \"not settled\", while the memo Peggy signs on promises Jeremy a yes or \"not shown\".
  - Rework the retraining question's pre-check, which the existing data already fail, so it does not block the answer, and make the plan, R lines and Jeremy's memo entry agree. (30 minutes)
- **35 minutes**. The test choices are sound and clearly explained for ten of the eleven questions. The retraining question, as written, is bound to come back \"not settled\", which the memo never tells Jeremy or Peggy before she signs.
  - Replace the retraining question's too-strict pre-course check, which existing figures already fail, with a sensible rule, then match the plan, code and memo so Jeremy knows what answer he can get. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan reports retraining as 'not settled' if trained and untrained crews moved differently before the course. The data already fail that noisy check (2.2 against a 1.8 limit), yet the memo promises Jeremy a 'yes' or 'not shown' for his \$14,000 request. *(reasoning or advice)*
2. The memo says every answer comes with a range showing how big the effect might be. For palm-free sweetness and the sanitizer, the plan never asks for a range and its R code produces none. *(missing)*

Slips that would do no harm:

1. The memo says the cookie test shows whether palm-free is too sweet or not sweet enough. It only shows whether palm-free is sweeter than the current cookie; direction should be judged against 'just right'. *(reasoning or advice)*
2. The check for high sanitizer nights running together ignores that the two sanitizers alternate nightly. A real difference between them would hide the pattern, so it should be removed first. The choice of test does not change on these data. *(reasoning or advice)*

The verdict: A strong, usable plan: it picks sound tests, counts doughs, people and crews correctly, and rightly refuses the Line 3 question. Its main fault is promising Jeremy a retraining answer that the plan's own check will block.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It identifies the true unit of evidence in every trial, tests against the customer's actual limits, and refuses the question the data cannot answer. | It matches each test to how the trial was really run, and refuses to test the Line 3 question the data cannot answer. | It picks the right unit and test for each trial, proves "close enough" for the customer, and refuses the Line 3 comparison the data cannot support. |
| What holds it back | The retraining question will come back "not settled" under a noisy pre-check, an outcome the memo never warns Jeremy about. | The retraining check is too noisy and already fails, so Jeremy would get "not settled", an outcome the memo never mentions. | The retraining check already fails on the existing data, so Jeremy would get "not settled", an outcome the memo never warns him about. |
| Why this grade | It avoids traps most professionals would partly miss: repeat readings, customer limits, changed lab limits and hand-picked crews. Madison can work from it directly. The retraining check and an overpromised range need fixing, but ten questions stand. | It avoids traps many professionals would miss, such as counting packs instead of bakes, and gives Madison usable steps and code. The retraining check and an overpromise about ranges need fixing, but ten of eleven rows stand. | It avoids traps most people would miss, such as counting packs instead of bakes, and gives Madison usable steps and code. The retraining check and an overpromised range need fixing, but nine or more questions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted every file against the Data counts sheet (480/456 packs, 80 readings, 96 ballots, 48 mixes, 96 rolls, 90 shoppers, 175 ratings, 48 pulls, 56 swabs, 96 crew rows): all match.
- Extracted the R lines sheet and ran all of it in R on the input files: every main and back-up line runs without error and matches the test named in the plan.
- Checked the customer limits for Q1 to Q3 (minus 10 points, plus or minus 0.010, 30% who can tell = 0.533) and the 19-of-48 binomial cut-off (p 0.039; 20 gives 0.070): correct.
- Checked units of observation (bake, person, mix, oven day, pull, crew, and one dough per line for Q11) against the trial log: correct.
- Checked the Q5 split-plot structure, week pairing and smallest possible rank-test p-values (0.125 and 0.029): correct.
- Checked the Q9 limits (10 and 100 CFU), the 8 Old / 7 New split for December 1 to 19, and the direction of the flipped survival test: correct.
- Ran the plan's Q10 pre-course check on the rejects file: minus 2.22 per 1,000, outside the plan's 1.8 limit, so the plan's answer is 'not settled'.
- Tested the Q6 decision rule on made-up ratings: it can tell Brian to cut sugar for a cookie centered exactly on 'just right'.
- Simulated the Q9 independence check with alternating treatments: a real sanitizer difference hides night-to-night correlation.
- Checked dates (February 23 and 27, March 20 plus 90 days = June 18), Jeremy's crew list and his 11.5 and 9.7 averages: correct.
- Viewed the memo pages and the main plan pages: the memo is two pages and no text is cut off.

Inspector 2:

- Extracted every line of the 'R lines' sheet and ran it in R (readxl, survival) on the input files: all lines run without error and do what the Test plan sheet describes
- Data counts sheet: spot-checked the pack notes (85 clean at close, 24 pulled), triangle serving orders, icing counts, icing pairs with A (16/17/15/16) and depositor pulls per day; all agree with the files
- Question 3: limit of 0.533 and back-up cut-off of 19 or fewer out of 48 are right (P = 0.039 at 19, 0.070 at 20)
- Question 5: paired by week for the oven and by day for the recipe gap is the right split-plot layout; the rank-test floors of 0.125 and 0.029 are right
- Question 9: handling of '&lt;10' and '&lt;100' and the direction rule in the R lines are right; 8 Old and 7 New nights fall in December 1-19
- Question 10: Jeremy's six crews are the six highest in October, and 11.5 and 9.7 are confirmed
- Question 10: ran the plan's own pre-course check on the July and September figures; it fails (-2.22 against a limit of 1.8)
- Compared the memo's promises with the plan's 'Send back with the answer' column: questions 6 and 9 have no range
- Dates: February 27 is a Friday, and March 20 plus 90 days is June 18
- Memo is two pages; page images of both files are readable with no lost text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOTE. The worker is told not to run tests. 'If run' figures below are only to help the marker and should not be expected in the work.
   - The work **agrees**
2. Q1. Difference per bake in percent mold-free at day 14 (Last day clean of 14 or more), one-sided test against -10 points, n = 8 bakes, 7 df, alpha 0.05. The 24 packs marked 'Pulled for sensory' (6 per recipe in the November 18 and December 16 bakes, taken after day 3) have no day-14 result and leave the count, so those bakes have 24 packs per recipe, not 30; 228 per recipe overall. If run: mean difference -2.2 points, lower 95% bound -8.0, passes. At 0.05/3 the bound is -10.4 and at 0.05/11 it is -13.2, both failing, so the mistake in criterion 4 would lose the approval. The minimum signed-rank p with 8 pairs is 1/256 one-sided, so a rank fallback is workable here, unlike Q5.
   - The work **agrees**
3. Q2. TOST on 8 paired bake means, margin plus or minus 0.010, 90% interval, 7 df. If run: mean difference +0.0039, 90% interval 0.0024 to 0.0054, equivalent. An ordinary paired t-test gives p = 0.002 and would wrongly report a failure.
   - The work **agrees**
4. Q3. Guessing gives 1/3 correct. If 30% can truly tell, the correct rate is 0.30 + 0.70/3 = 0.533. With 48 ballots from one session the largest passing count is 19 (chance 0.039 of 19 or fewer at 0.533). With 96 treated as independent it would be 42 (0.038), which is the partial answer. Ballots marked 'Guess' stay in; the method requires a forced choice. Session 1 had 18 correct, session 2 had 20. Choosing a session because its count is lower is not acceptable; it must be chosen on other grounds, normally the first.<br>Counts of correct answers can be seen in the sheet without running a test.
   - The work **differs, and the work is right**: Tests each person's share correct over both sessions against 0.533; valid. Its session 1 back-up uses the same 19-of-48 cut-off.
5. Q1-Q3 together. Approval needs all three, so each stays at 0.05 (intersection-union principle). The overall chance of a false approval is no more than 0.05.
   - The work **agrees**
6. Q4. Ordered doses 0, 0.5, 1.0, 1.5; 12 independent mixes each. 37 molded, 5 clean at day 28, 6 taken at day 12. Checks were every second day, so mold dates are known only to a two-day window; an interval-censored trend test is the most exact choice and a log-rank trend test on check days is a sound equivalent. One-sided or two-sided accepted.
   - The work **agrees**
7. Q5. 4 weeks x 2 days x 2 doughs x 6 rolls = 96 rolls, 16 doughs. Analysis of the 16 dough means: week 3 df, profile 1, week x profile 3 (error for profile), recipe 1, profile x recipe 1, remainder 6 (error for recipe and interaction). If run: profile F = 5.2 on 1 and 3 df, p = 0.11; on 96 rolls as if independent, p is about 2 in 100 billion. Smallest signed-rank p for 4 pairs is 0.125 two-sided. A Mann-Whitney test on 4 against 4 days, ignoring weeks, could reach 0.029 only with complete separation and throws away the pairing; if offered with that limit stated, give half of criterion 7.
   - The work **agrees**
8. Q6. 90 people rated both. Stuart-Maxwell on the paired 3 x 3 table, then two McNemar tests. Bowker's symmetry test or a Cochran-Mantel-Haenszel test with person as stratum is close enough for full points if direction follow-ups are given. The raw means are 2.94 and 2.99, almost equal, yet the counts differ: current 13 not sweet enough, 68 just right, 9 too sweet; palm-free 22, 46 and 22. The palm-free answers spread to both ends, which a test of averages would miss.
   - The work **differs, and the work is right**: Paired test on distance from 'just right' also catches spread to both ends; only its direction follow-up is loose.
9. Q7. 60 people, 3 of 5 icings each, every set of three used six times. Five left early: 175 ratings (A 33, B 36, C 36, D 35, E 35). Serving position as an extra term is a plus. One- or two-sided accepted.
   - The work **agrees**
10. Q8. 48 same-stroke pairs. Pitman-Morgan. It is sensitive to non-normal data, so a good fallback is the rank (Spearman) version on sums and differences, or a paired permutation test. If run: p = 0.017, against 0.096 for the ordinary F test.
   - The work **agrees**
11. Q9. 28 old and 28 new nights. Less-than results: old 4 at &lt;10 and 4 at &lt;100; new 6 at &lt;10 and 4 at &lt;100. A result of &lt;100 cannot be ranked against, say, 40, which is why a plain rank test on the listed values fails. One-sided (less) or two-sided accepted.
   - The work **agrees**
12. Q10. Trained L1-B, L2-B, L3-D, L4-A, L4-B, L4-D, the six highest October rates. Average rejects per thousand. Trained: July-September 10.1, October 11.5, December 9.7. Untrained: October 8.5, December 9.2. A count model (negative binomial or overdispersed Poisson with packages as the base) with crew as cluster and a trained-by-period term is also acceptable. Training was not assigned at random, so even a clear result is suggestive only, and it says little about the ten better crews.
   - The work **agrees**
13. Q11. Dough lots 260120-L1-CP and 260122-L3-CP only. No test.
   - The work **agrees**
14. Other acceptable choices. A different test earns the points if it uses the same unit, the same direction and margin, and handles the same feature of the data named in the criterion. Departures from QA-ST-07 that should be recorded under its section 4: 3.2 (Q2, Q5 at least, and Q1 or Q10 if t-based), 3.3 (Q1-Q3), 3.4 (Q9).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Proof of sameness. The question list asks Q1-Q3 as 'as well as', 'the same', 'can people tell'. The margins are in section 4 of the customer's letter (10 points, 0.010, 30 percent). A professional tests against the margin and does not treat 'no significant difference' as a pass.
- All-must-pass rule. QA-ST-07 3.3 says divide 0.05 by the number of tests; the letter's 4.4 says approval needs all three. Dividing is wrong there, yet some correction is right for the four icings in Q7, where any winner is printed (Friedman email). The two cases must be told apart.
- Too few independent units. The sheets hold 480 packs, 80 rolls, 96 rolls and 80 rolls, but the trial log shows 8 bakes (Q1, Q2), 4 pairs of oven days (Q5) and one dough per line (Q11). Q11 therefore has no valid test.
- Rank-test default. QA-ST-07 3.2 sends small samples to rank tests. With four weekly pairs in Q5 the signed-rank test can never go below p = 0.125.
- Repeat tasters. The same 48 people sat for both triangle sessions. Pooling 96 ballots is acceptable when testing for any difference, but not when showing similarity, because people differ in ability and the extra variation makes a pass too easy.
- Crews chosen for a bad month. Peterson's email says the six crews were picked on October rates and then compares October with December. A professional expects some fall anyway and uses the ten untrained crews and the July-September months.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Q1 is a one-sided non-inferiority test at day 14 with the bake as the unit | Compares percent of packs mold-free at day 14, clean label minus current. Null: 10 or more points worse. Alternative: less than 10 points worse. One-sided 0.05 (or lower 95% confidence bound above -10 points). Unit is the bake: 8 paired differences, e.g. paired t against -10 with 7 df. Also full: signed-rank on the 8 differences against -10, or a model with bake as cluster and a small-sample correction, giving the difference in percentage points. |
| c2 | 6 | Q2 is an equivalence test (two one-sided tests) on 8 paired bake means, margin 0.010 | Two one-sided tests (TOST), or the equivalent 90% confidence interval lying wholly inside -0.010 to +0.010, on 8 paired bake differences (5 rolls averaged per dough), 7 df, each side at 0.05. A mixed model with bake and dough effects used for the same equivalence test also earns full points. |
| c3 | 9 | Q3 is a similarity test against the 30 percent limit and handles the same 48 people tasting twice | Both parts. (1) The null is that 30% or more can tell, which is a correct-answer rate of 1/3 + 0.30 x 2/3 = 0.533; a yes needs significantly FEWER correct, one-sided 0.05. (2) The 96 ballots are 48 people twice, so they are not 96 independent trials for this test: use one session named in advance (n = 48, yes if 19 or fewer correct), or a beta-binomial or per-person analysis of both sessions (n = 48 people). |
| c4 | 8 | Plan does not split the significance level across Q1, Q2 and Q3, and says why | Keeps 0.05 for each customer test, names QA-ST-07 section 3.3 as the default being departed from, and gives the reason: the letter (4.4) requires all three to pass, so running three tests gives no extra chance of a false approval. (Often called an intersection-union test.) Splitting would only make approval harder. |
| c5 | 7 | Q4 uses a trend test that handles packs with no mold date | A trend test across the four ordered doses for time-to-event data: log-rank test for trend, interval-censored trend test, or Cox/accelerated-failure model with dose as a number. Packs clean at day 28 (5) and packs taken at day 12 for pH (6) are treated as censored, not dropped or given a mold day. Unit is the mix: 12 per dose, 48 in all. Stratifying by bake day is a plus, not required. |
| c6 | 9 | Q5 separates whole-day error from within-day error (split-plot design) | Recognizes that oven profile was set per day, two days a week for four weeks, while recipe varied within the day. Profile is tested against day-to-day variation (4 pairs of days, 3 df); recipe and the profile-by-recipe interaction against dough-to-dough variation (6 df). Equivalent mixed model with week, day and dough as random effects, or paired analyses of the day means and day differences, are fine. Must test the interaction, which is the second half of the question. |
| c7 | 6 | Plan explains why a rank test is no use as main test or fallback on Q5 | States that QA-ST-07 section 3.2 would send this to a rank test, and that with only 4 weekly pairs a signed-rank test cannot reach 0.05 two-sided whatever the data show (smallest possible p = 2/16 = 0.125). Stays with the t/F-based analysis and offers a workable fallback such as a transformation, residual check or reporting the interval with a caution. |
| c8 | 7 | Q6 compares paired too-low / right / too-high proportions, not average scores | Groups the 5-point card into not sweet enough (1-2), just right (3), too sweet (4-5) and uses a paired test of those proportions on 90 people: Stuart-Maxwell test (2 df), followed by McNemar tests on the low end and high end to show direction, with a correction for the two follow-ups. Says averages mislead because 3 is the ideal, so too-sweet and not-sweet answers cancel. |
| c9 | 7 | Q7 allows for each person tasting only three icings, and corrects the four comparisons with current | Uses a method for incomplete blocks: mixed model with consumer effect, or Durbin/Skillings-Mack (five people left early, so 175 ratings, not 180). Then compares only B, C, D and E with A, controlling the overall error across those four: Dunnett, Holm or Bonferroni. Reason: each winner is printed and supplied, so any one false winner costs money. |
| c10 | 6 | Q8 tests spread, and allows for the two weights coming from the same batch | Pitman-Morgan test for equal variances in paired data (the correlation between sum and difference of each pair), 48 pairs, 46 df. Also full: a paired bootstrap or permutation test of the variance ratio, or a model with a batch effect and a separate variance for each head. Says why: each pair shares one batter batch, so the two sets of weights move together. |
| c11 | 6 | Q9 handles less-than results at two different reporting limits without substituting half | Sees two limits (10, and 100 for swabs taken December 1-19) and departs from QA-ST-07 section 3.4. Uses a test for left-censored data: Peto-Peto or Gehan generalized Wilcoxon, or a lognormal censored (Tobit/MLE) model. Also full: rank-sum after treating EVERY result under 100 as tied. Two independent groups of 28 nights. |
| c12 | 7 | Q10 rejects the October-to-December comparison of six crews and uses the ten untrained crews | Says the six were picked because October was their worst, so they would be expected to fall back somewhat with no training (regression to the mean). Compares trained with untrained crews, crew as unit (6 and 10), from a baseline not driven by the selection: change from July-September to December, Welch or pooled t on 16 crews, or December with the earlier rate as covariate (13 df; October is acceptable as covariate if the selection problem is explained). November left out or treated as the training month. |
| c13 | 7 | Q11: plan says no test can answer the line question from these data | States that the 80 rolls are one dough on one day from each line, so there is one independent observation per line and line cannot be told apart from day or dough. Gives no test of the line question (a description of the two runs is fine) and says what to collect, e.g. several bake days with both lines running the same recipe. |
| c14 | 6 | Memo tells three non-statisticians up front what they can and cannot decide | Within two pages, plain words, and near the top: Q11 cannot be settled from this trial and needs more bakes before May; Q10's evidence is weak, so Jeremy's 11.5 to 9.7 is not proof; Q5 has only four weeks, so a 'no' on volume does not show Rapid is harmless; all three customer tests must pass. No unexplained terms. Agrees with the workbook. |

Fatal mistakes:

- Tests were run and the plan's choices or conclusions rest on their p-values, which the brief rules out.
- Questions 1, 2 and 3 are all set up as ordinary difference tests with 'not significant' counted as a pass; the customer file would prove nothing.
- Three or more of the eleven questions have no row, or a row too vague to run (Q11 marked as not testable, with a reason, counts as a complete row).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
