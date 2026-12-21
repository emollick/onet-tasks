# Build quarterly monitoring for a credit scorecard

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21615

> **O\*NET task:** Devise systems or processes to monitor validity of risk assessments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel workbook and written procedure that check each quarter whether a food distributor's customer credit scorecard still works, and complete the first run. |
|:---|:---|
| Employer (invented) | Calloway Pacific Foodservice, Inc., Los Angeles, CA |
| To hand over | Excel monitoring workbook and Word monitoring procedure |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **78 minutes**, so 95.9% of a person's time is saved (three judges: 75 minutes, 78 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Ferguson <a.ferguson@callowaypacific.com>  
> **To:** Kayla Jimenez <k.jimenez@callowaypacific.com>  
> **Cc:** Bryan Knight <b.knight@callowaypacific.com>  
> **Date:** Monday, August 10, 2026, 8:42 AM  
> **Subject:** TCS v3 quarterly monitoring: workbook and procedure
>
> Kayla,
>
> Internal Audit wants quarterly monitoring in place for Trade Credit Scorecard v3 by August 31. Please build it and do the first run, for the quarter ended June 30, 2026. I need two files by end of day Friday, August 14.
>
> 1. The monitoring workbook (.xlsx). It should cover every measure in CR-07 section 5.4, filled in for Q2. Use live formulas and no macros, since IT blocks them. Next quarter you should be able to paste in Bryan's two new files, change the quarter-end date and get new results without rebuilding anything. Put a one-page summary at the front with the status of each area, the figures behind it and what they tell us about the scorecard. I'll take that page to Tammy Moreno's Credit Risk Committee, so it has to print cleanly and make sense to people who don't run models.
>
> 2. The monitoring procedure (.docx), three or four pages, meeting CR-07 section 5.8. Someone who has never seen the workbook should be able to run the quarter from it.
>
> The policy sets limits for stability and ranking power. It leaves calibration and overrides to us. Please propose green, amber and red limits for both, give your reasons in the procedure, and use them in the workbook. Some grades have very few defaults, so the calibration limits need to allow for that. I'll approve the limits or change them when I review, so keep them in cells I can edit.
>
> Where an area comes out amber or red, say what you think is behind it, as far as the data shows, and what you recommend we do.
>
> Attached are the policy sections, the audit observation, the model summary, the reference tables, and Bryan's two extracts with his notes.
>
> Thanks,  
> Agnieszka
>
> Agnieszka Ferguson  
> Director, Enterprise Credit Risk  
> Calloway Pacific Foodservice, Inc., Los Angeles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-07\_policy\_sections\_5-6.pdf](inputs/CR-07_policy_sections_5-6.pdf) · PDF, 6 KB
- [IA-2026-031-02\_audit\_observation.pdf](inputs/IA-2026-031-02_audit_observation.pdf) · PDF, 3 KB
- [TCS3\_model\_summary.docx](inputs/TCS3_model_summary.docx) · Word document, 38 KB
- [TCS3\_reference\_tables.xlsx](inputs/TCS3_reference_tables.xlsx) · Excel workbook, 9 KB
- [default\_events\_to\_2026-06-30.csv](inputs/default_events_to_2026-06-30.csv) · CSV table, 39 KB
- [extract\_notes.txt](inputs/extract_notes.txt) · text, 2 KB
- [tcs3\_scoring\_log\_2024Q3-2026Q2.csv](inputs/tcs3_scoring_log_2024Q3-2026Q2.csv) · CSV table, 732 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TCS3\_monitoring\_procedure.docx](output/TCS3_monitoring_procedure.docx) · Word document, 43 KB
- [TCS3\_monitoring\_workbook\_2026Q2.xlsx](output/TCS3_monitoring_workbook_2026Q2.xlsx) · Excel workbook, 4.2 MB

TCS3\_monitoring\_procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TCS3_monitoring_procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TCS3_monitoring_procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> I've built the monitoring workbook, with Q2 filled in, and a four-page procedure. On the limits I'm proposing, **Trade Credit Scorecard v3 comes out red for Q2**.
>
> | Area | Status | Main figure |
> |---|---|---|
> | Stability | Amber | Stability index 0.13 |
> | Ranking power | Amber | Gini 0.54 against 0.64 at development, a 15.2% fall |
> | Calibration | Red | 284 defaults against 241 expected |
> | Overrides | Red | Upgraded scores: 24 defaults against 7.3 expected |
> | Implementation | Green | 9,792 scores and grades recomputed, no differences |
>
> **What is behind it**
> - **Calibration:** delivery-only kitchens account for 36 of the 43 extra defaults. They are now 17% of scores, against 5% when the scorecard was built. The overall gap has narrowed from 36% to 6% across the four quarters.
> - **Ranking power:** delivery-only kitchens don't explain this fall. Guarantor score and bank balance look weaker than the scorecard assumes, but that is a lead, not proof. On defaults so far, next quarter's group already shows a 21% fall, which would be red.
> - **Overrides:** upgraded customers did no better than their original model grade predicted. Upgrades have risen from 6% to 11% of scores.
>
> **What I recommend:** start an independent revalidation, and have Luis White approve every upgrade until it reports. The reasons and the other actions are on the Summary page.
>
> **Before it goes to Tammy**
> - **Timing:** the policy's 45 days also end on Friday, August 14. Keoni Dunn still has to check the run, and you have to sign it off, before it goes.
> - **June defaults look low:** there were 39 events, against about 52 in a normal month. Please have Bryan confirm nothing is still to post. None of the 284 defaults rests on a June event, so I expect little effect.
> - **Override exceptions:** eight need to go to Luis. Six have no reason code and two moved three grades.
>
> I matched the main results to a separate calculation, and a trial run with made-up Q3 files worked. I tested in LibreOffice, not Excel, so please open it once in Excel before relying on it.
>
> **Questions for you**
> 1. Do you approve judging grades 1 to 3 as one group for calibration? They have few defaults and share the same terms. Judged separately, calibration would be amber, but the model would stay red because of overrides.
> 2. Should poor results on upgraded scores be enough to turn overrides red? I assumed yes. If not, overrides would be amber, and the model's red would rest on calibration alone.
> 3. Do the response deadlines run from your sign-off? CR-07 doesn't say, so I assumed they do.
> 4. Which folder should hold the seven-year records? I left that blank in the procedure.
>
> Someone new to the workbook should also do a trial run from the procedure, because Internal Audit will check that a second person can. There is a line for it in the approval table.
>
> Files are in output/:
> - TCS3_monitoring_workbook_2026Q2.xlsx
> - TCS3_monitoring_procedure.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 78 minutes | 5 | 4 |
| Without it | 54 minutes | 6 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The workbook runs, its figures and statuses hold, and the procedure is complete. But the Committee page leaves out a red result and part of a cause, and some reasons given for the proposed limits are wrong.
  - On the summary page, say that the safest grades (1 to 3) are also red, and that none of their 21 defaults came from delivery-only kitchens. (10 minutes)
  - Report that upgrades for 'guarantee or security taken' passed the work's own red limit, with the likely cause and a recommended action. (15 minutes)
  - Reword the interim proposal for delivery-only kitchens to 'one grade worse', and tell the Committee this would still expect only about 68 defaults against 83 actual. (7 minutes)
  - Correct the stated reasons for the 1.5 times limit and the 3% override limits, and the 25% test figure, in the procedure and on the limits sheet. (20 minutes)
- **54 minutes** (counts). The workbook runs, its figures and colour ratings hold, and the procedure is usable. But the page going to the Committee leaves out part of the explanation and words one decision unclearly, and some reasons for the limits are wrong.
  - On the Committee page, say that the excess defaults in the safest grades (1 to 3) came entirely from customers other than delivery-only kitchens, and adjust the stated cause. (15 minutes)
  - Correct the reasons given for the proposed limits in the procedure and Limits sheet: the 1.5 times rule, the 'twice normal' override claim and the 25% test figure. (20 minutes)
  - In the overrides commentary, report that 'guarantee or security taken' passed its red limit, with a suggested action, and remove the untrue claim that upgrades rose across all analysts. (12 minutes)
  - Reword the proposal on delivery-only kitchens to 'one grade worse', and tell the Committee that even that grade would not fully cover their actual defaults. (7 minutes)
- **57 minutes**. The calculations, statuses and workbook are sound and usable. But the Committee page leaves part of the red result unexplained and omits a breached limit, and some reasons given for the limits she must approve are wrong.
  - On the Committee page, say that grades 1 to 3 are red with no delivery-only defaults at all, so fixing that segment will not cure the problem. (12 minutes)
  - Reword the interim terms request as 'one grade worse', and tell the Committee that even that grade expects about 68 defaults against 83 actual. (8 minutes)
  - Correct the stated reasons for the 1.5 times and 3% red limits, and the 25% test figure, in the procedure and the limits sheet. (25 minutes)
  - Report on the Committee page that grade changes for 'guarantee or security taken' passed their own red limit, with a likely cause and an action. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The explanation for the red calibration result blames delivery-only kitchens and mentions grade 5. It never says that grades 1 to 3, also red, had no delivery-only defaults: all 21 came from other customers, against about 10 expected. *(reasoning or advice)*
2. Once the log passes 20,000 scores, following the instruction to copy the last calculation row down breaks the workbook. Every extra score is flagged as a duplicate, a check fails and the Summary shows CHECK DATA. The check's fixed range must be extended too. *(does not work)*
3. Overrides for 'guarantee or security taken' reached 3.2% of scores, above the work's own 3% red limit and up from 1.3%. Neither the summary page nor the commentary mentions this breach, its cause or any action. *(missing)*
4. The ranking-power explanation names only guarantor score and bank balance as weak. The workbook's own table shows an equally strong signal for customers 7 to under 15 years in business: 55 defaults against 31 expected. It should be listed as a lead too. *(reasoning or advice)*
5. The Committee is asked to consider terms 'one grade lower' for delivery-only kitchens. It is not told that the workbook expects only 67.5 defaults at that grade, against 83 actual. 'Lower' is also unclear, because grade 1 is the lowest risk; 'one grade worse' is meant. *(reasoning or advice)*
6. The reason given for the 1.5 times red limit is wrong. It says a group at that level behaves like the next grade down, but most grades' default rates are 1.7 to 2.5 times the one before. It holds only for grade 3. *(reasoning or advice)*

Slips that would do no harm:

1. The procedure says red override limits are about twice normal use. For the six less common reasons, the flat 3% limit is 2.4 to 6.2 times normal, so the stated reason does not explain those limits. *(reasoning or advice)*
2. The commentary says upgrades rose 'across all analysts'. One analyst was essentially flat, at 7.6% then 7.8%, and no sheet shows upgrades by analyst, so the reviewer cannot check the claim. *(fact or figure)*
3. The procedure says its test turns red 50% of the time when default rates are set 25% too low. That figure is for actual defaults running 25% above the set rates, which means rates 20% too low. At 25% too low it is about 89%. *(fact or figure)*

The verdict: The workbook's main figures and statuses match the source files, and the procedure is clear and usable. The weak points are the explanations: a red result in the safest grades and a breached override limit go unexplained, and the instruction for extending the workbook fails.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A correct, reusable workbook covers every policy measure and feeds a one-page committee summary, with tested limits that allow for grades with few defaults. | A live, macro-free workbook computes every policy measure, checks its own input files, and feeds a one-page summary that non-modelers can follow. | The measures are correct and live, with 25 data checks and calibration limits that handle grades with few defaults sensibly. |
| What holds it back | The commentary misses some causes its own tables show: defaults in grades 1 to 3, and the breached limit on guarantee overrides. | The cause commentary leaves out evidence in its own tables, notably the red grades 1 to 3, the guarantee-override breach and the years-in-business signal. | The calibration commentary leans on delivery-only kitchens and never says the red in grades 1 to 3 came entirely from other customers. |
| Why this grade | Headline figures I recalculated from the source files match. The limits are reasoned and editable, and the procedure can be followed. The gaps are in the commentary and a 2028 capacity instruction, all fixable at review. | Both files do what was asked, the results are sound and next quarter can be run by pasting in new data. The gaps are in explanations and one distant capacity instruction, fixable with a few edits at review. | Default counts, populations and override counts matched my recalculation from the source files. The tool is reusable, the summary fits one page and the limits are well reasoned. The commentary gaps need a few edits, not a rebuild. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The calculations, statuses and workbook are sound and meet the policy. But the page for the Committee partly misexplains the red results, one answer to the director is wrong, and auditors will check the limit reasons.
  - On the Committee page, say both red calibration groups stay red without delivery-only kitchens, grades 1 to 3 are unexplained, and the narrowing gap is already widening again. (20 minutes)
  - Rework the stop-gap for delivery-only kitchens: say the lowest grade, with half their defaults, cannot be moved down, and propose something for it, such as smaller lines. (15 minutes)
  - Correct the advice to the director: overrides stay red even if upgraded scores are ignored, because all overridden scores together also fail. Then restate her choice. (10 minutes)
  - Tell the Committee that upgrades for a guarantee or security are the one reason over the proposed red limit, and add an action for them. (10 minutes)
  - Correct the stated reasons for the limits in the procedure and Limits sheet: the 1.5 times argument, the 25% simulation wording, and 'twice normal' for single reasons. (20 minutes)
- **78 minutes** (counts). The workbook runs, the main figures hold and the procedure is usable. But the Committee page misplaces part of the cause, one answer the director needs for approving limits is wrong, and auditors will check the stated reasons.
  - Correct the calibration explanation on the Committee page: both red grade groups stay red without delivery-only kitchens, and the cause for grades 1 to 3 is unknown. (15 minutes)
  - Correct the message's question 2: overrides would stay red even if upgraded scores were ignored, because defaults across all overridden scores are also red. (10 minutes)
  - Fix three wrong statements behind the proposed limits in the procedure and Limits sheet: the 1.5 times reason, the 50% simulation result, and 'about twice normal'. (25 minutes)
  - Tell the Committee that the stop-gap for delivery-only kitchens does nothing for grade 8, where about half their defaults sit, and suggest something for that grade. (12 minutes)
  - Add to the Summary that upgrades justified by a guarantee or security are the one reason over its red limit, with a recommended action. (8 minutes)
  - Qualify the claim that the default gap narrowed from 36% to 6%, since next quarter's group is already about 13% over with more defaults to come. (8 minutes)
- **1 hour 35 minutes**. The calculations, statuses and workbook hold up. But the page going to the Committee misplaces the cause of a red result and sounds too reassuring, and some reasons given for the limits, which auditors will check, are wrong.
  - Rewrite the Committee page's explanation of the red default-rate result: grades 1 to 3 and 5 stay red without delivery-only kitchens, and the grades 1 to 3 cause is unknown. (20 minutes)
  - Correct the message's second question: ignoring upgraded scores alone leaves overrides red, because defaults across all overridden scores also trigger red. Set out the director's real choices. (15 minutes)
  - Fix the suggested stop-gap for delivery-only kitchens: say what happens to grade 8, which has no lower grade, and that the step covers only part of the gap. (15 minutes)
  - Add a warning beside the claim that the default gap narrowed from 36% to 6%: next quarter's group is already about 13% over, with more defaults to come. (10 minutes)
  - Tell the Committee that upgrades justified by a guarantee or security are the one reason above the proposed red limit, and cover them in the recommendation. (10 minutes)
  - Correct the stated reasons for the limits in the procedure and Limits sheet: the 1.5 times argument, the 50% detection figure and the 'twice normal' claim for single reasons. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Committee page blames the red calibration result mostly on delivery-only kitchens. Both red groups, grades 1 to 3 and grade 5, stay red without them. Grades 1 to 3 have no delivery-only defaults, and the page never says their cause is unexplained. *(reasoning or advice)*
2. Overrides justified by 'guarantee or security taken' are the only reason over the proposed red limit (3.2% against 3%). The Summary, commentary and message never mention it, and single out only sales requests, which are green. *(missing)*
3. The message tells the director that if poor results on upgraded scores did not count, overrides would drop to amber. They would stay red, because defaults across all overridden scores are a separate red trigger. No editable cell controls this choice. *(fact or figure)*
4. The Summary and message say the gap between actual and expected defaults narrowed from 36% to 6%. They do not warn that next quarter's group is already about 13% over (286 against 252), with more defaults still to come. *(reasoning or advice)*
5. The suggested stop-gap gives delivery-only kitchens the terms of one grade lower. Grade 8 has no lower grade, yet holds 43 of their 83 defaults. Even after the shift only 67.5 defaults would be expected. The Committee is not told either point. *(reasoning or advice)*

Slips that would do no harm:

1. The reason given for the 1.5 times red limit is wrong. It says a grade at 1.5 times its expected rate behaves like the next grade down, but for nearly every grade the next rate is 1.7 to 2.5 times higher. *(reasoning or advice)*
2. The procedure says calibration turns red 50% of the time when expected default rates are 25% too low. That figure is for actual defaults running 25% above expected. With rates truly 25% too low, it is about 89%. *(fact or figure)*
3. The procedure says red override limits are about twice normal. For most single reasons the 3% limit is roughly three to six times normal, so a reason can more than double, as R07 has, and still show green. *(reasoning or advice)*
4. The Summary says the change in customer mix is 'mainly' growth in delivery-only kitchens. Removing them cuts the index only from 0.13 to 0.09, so about two-thirds of the shift comes from other customers, such as newer businesses and slower payers. *(wording)*

The verdict: The workbook's measures are accurate and match the source files, and the procedure is clear and usable. The weak part is the explanation given to the Committee: it overstates delivery-only kitchens as the cause, omits a red override reason, and misstates one limit choice.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A live, reusable workbook covers every policy measure with correct core figures, 25 data checks, editable limits and a clear one-page Committee summary. | A reusable, live-formula workbook measures every policy area correctly, with 25 data checks, editable limits and a clear one-page summary. | A reusable live-formula workbook covers every policy measure, with 25 input checks, editable limits and a clear one-page Committee summary. |
| What holds it back | The Committee page leans too hard on delivery-only kitchens as the cause, and the message wrongly says overrides could drop to amber. | The Committee page leans too heavily on delivery-only kitchens, leaves grades 1 to 3 unexplained, and omits the one override reason over its red limit. | The Committee page leans on delivery-only kitchens to explain the red calibration result, though both red grade groups stay red without them. |
| Why this grade | The main results I recalculated matched the source files, and the tool and procedure are usable now. Some explanations of causes need correcting before the Committee sees them, but most professionals would deliver less. | The core default figures matched my recalculation, the tool is built for reuse, and the limits are reasoned. Some explanations and one answer to the director need correcting, but most professionals would deliver a less complete, less well-checked package. | The tool, measures and procedure do what was asked, and the statuses hold up. Some explanations and one answer about override limits mislead, so the director must correct a few sentences before it goes to the Committee. |

<details>
<summary>1 report that did not hold when checked</summary>

- Only guarantor score and bank balance are named as weaker than assumed, and the revalidation is told to test those first. The workbook's own attribute table shows an equally strong warning for years in business, 7 to under 15 years, and this is left out.
  - Dropped: Regression on the outcomes shows guarantor score and bank balance are the weakest predictors. Naming those two first, as a lead, is defensible.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 9,792 scores and model grades from the attribute codes: no differences, matches the workbook.
- Rebuilt the Q2 stability indexes (grades 0.1315, segment 0.168, years in business 0.115, the rest): all match.
- Rebuilt 12-month outcomes: 4,658 scores, 284 defaults, 241.1 expected. Gini 0.539 (15.2% fall), KS 0.432 and the four quarterly Ginis all match.
- Recomputed the binomial chances and statuses by grade, for grades 1 to 3 together, and overall: all match. Judged separately, calibration would be amber, as the message says.
- Recomputed override rates by direction and reason, defaults of overridden scores, and the 8 exceptions: all match.
- Removed the 284 defaults' dependence on June events: the count stays at 284, as claimed.
- Loaded made-up Q3 2026 files, changed the date and recalculated in LibreOffice: populations rolled forward, all 25 checks were OK and the Summary updated.
- Removed the upgraded-score test from the Overrides status formula and recalculated: the area stayed Red.
- Split calibration by delivery-only and other customers, by grade and by quarter: the red in grades 1 to 3 owes nothing to delivery-only kitchens.
- Compared each scoring quarter's defaults at the same age: the calibration gap widens again for Q3 2025 scores.
- Re-ran the procedure's simulation with 100,000 trials: the base case is about right, but the '25% too low' case is mislabelled.
- Checked the business-day dates and the day-45 date for Q3 2026: correct.
- Rendered the Summary and the procedure: the Summary fits one page with no cut text, and the procedure is four pages.

Inspector 2:

- Rebuilt all CR-07 5.4 measures from the two CSVs in Python: grade PSI 0.1315, six characteristic PSIs, Gini 0.5394 against 0.6358 (15.2% fall), KS 0.432. All match the workbook.
- Recomputed default flags for 4,658 performance scores: 284 defaults against 241.1 expected. Every grade, quarter and binomial probability matches.
- Recomputed override rates by direction and reason, defaults of overridden scores and the 8 exceptions. All match.
- Score and grade recomputation, voids, row counts, deadline of August 14 and the Q3 business-day dates are all correct.
- Re-ran calibration and stability without delivery-only kitchens: grades 1-3 and grade 5 both stay red, and the grade PSI is still 0.085.
- Re-ran the 100,000-quarter simulation: 14% amber and 0.02% red with PDs right. The '25% too low' figures match actual default rates 1.25 times PD, not a PD 25% too low.
- Compared each limit's stated reason with the PD table and the July-December 2024 reason shares. Two of the reasons do not hold.
- Rolled the workbook to September 30, 2026 with made-up data in LibreOffice: all sheets updated, no errors, no failed checks.
- Printed Summary to PDF: one page, no text cut off. Checked cell locks on the input cells and they work as described.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stability is amber. Current population is 1,322 valid scores dated Q2 2026 (1,329 rows less 7 voids). Grade PSI against the 14,000-score development sample is 0.131. Characteristic indexes: seg 0.168 and yib 0.115 (both amber), dbt 0.087, cbs 0.044, bnk 0.011, pgs 0.001. Delivery-only kitchens rose from 5.1% to 17.0% of scores, and customers under one year in business from 9.7% to 17.9%.
   - The work **agrees**
2. Ranking power is amber. Performance population is the 4,658 valid scores from Q3 2024 to Q2 2025, with 284 defaults inside 12 months. Gini is 0.539 against 0.636 in development, a relative fall of 15.2%. KS is 0.432 against 0.500. Gini by quarter: 0.564, 0.635, 0.498, 0.469 (defaults 70, 67, 77, 70).
   - The work **agrees**
3. Calibration: 284 observed defaults against 241.1 expected from assigned PDs, or 6.10% against 5.18%, ratio 1.18, one-sided binomial p about 0.003. Observed and expected by grade 1 to 8: 6/1.3, 6/2.8, 9/6.9, 18/11.7, 39/20.6, 28/33.6, 66/50.2, 112/114.1. Grade 5 is the clearest miss (5.12% against 2.7%, p about 0.0002). Grade 7 is also high (p about 0.014). Grades 1 and 2 have under 3 expected defaults, so need a small-count rule. Status depends on the limits proposed, but a sound test should not give green.
   - The work **agrees**
4. Likely cause of the calibration miss: delivery-only kitchens had 83 defaults against 46.9 expected on 554 scores (15.0% against 8.5%). All other segments together had 201 against 194.3 (4.90% against 4.73%). The fall in Gini is not explained by this segment, since Gini without it is 0.500.
   - The work **agrees**
5. Overrides in Q2 2026: 197 of 1,322 valid scores, 14.9%, with 141 to a better grade (10.7%) and 56 to a worse grade (4.2%). The rate was 7.8% in Q3 2024 and 8% in the parallel run. By reason: R01 49, R02 42, R03 22, R04 23, R05 20, R06 21, R07 14, no code 6.
   - The work **agrees**
6. Override outcomes on the performance population: 316 overrides to a better grade had 24 defaults, 7.6%, against 7.3 expected (2.3%) from the final-grade PD and 16.9 from the model-grade PD. The 118 overrides to a worse grade had 6 defaults against 9.6 expected from the final grade. Better-grade overrides are not supported by results, so amber or red is expected under sensible limits.
   - The work **agrees**
7. Override exceptions for Q2 2026 total eight. No reason code: S427946, S428193, S428475, S428911, S429290, S429806. More than two grades: S428308 and S429791 (both grade 7 to 4).
   - The work **agrees**
8. Implementation is green. Recomputing 365 plus the six point values matches the score on all 9,792 rows, and every model grade matches its score range. Model status is the worst area, so at least amber under policy limits alone.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
