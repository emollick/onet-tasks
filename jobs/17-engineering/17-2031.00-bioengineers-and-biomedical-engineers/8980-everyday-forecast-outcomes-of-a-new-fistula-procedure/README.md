# Forecast outcomes of a new fistula procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Bioengineers and Biomedical Engineers](../README.md) › everyday assignment for O\*NET task 8980

> **O\*NET task:** Analyze new medical procedures to forecast likely outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast how a new catheter-based dialysis fistula procedure would perform in its first year on the organization's own patients, compared with current surgery. |
|:---|:---|
| Employer (invented) | Sutro Kidney Care, San Francisco, CA |
| To hand over | Two- to three-page Word memo and supporting Excel workbook |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 21) |
| Left for a person after the AI | **75 minutes**, so 93.4% of a person's time is saved (three judges: nothing, nothing, 40 minutes; three more on the confirmed mistakes: 69 minutes, 75 minutes, 1 hour 40 minutes) |
| Judges from other companies say | Gemini 4 Hydrogen: 25 minutes; Muse Ember: 35 minutes; Kimi K3.1 Pro: 37 minutes; GPT-6.1 Terra: 80 minutes; DeepSeek V4.1 Flash: 1 hour 30 minutes |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dennis Choi  
> **To:** Hannah Cox  
> **Date:** Tuesday, December 8, 2026  
> **Subject:** pAVF forecast for the 17th
>
> Hi Hannah,
>
> Susan's percutaneous fistula proposal (NP-26-11) is on the New Procedures Committee agenda for Thursday the 17th, and we're up for the usual outcomes forecast. Can you take this one?
>
> Same deal as always: look at the procedure, look at our own patients, and tell the committee what's likely to happen if we start doing it in April. Section 4 of her proposal has the four questions they want answered, and section 5 has how they count things. The published numbers look very rosy, so I'd like ours to be about our patients and our operators, set next to what those same people would get from surgery.
>
> Two things to hand over:
>
> - A memo to the committee in Word, two to three pages. Lead with the answer. They'll want the expected numbers side by side with the current pathway, a sensible range on the ones that matter, and a plain word on how sure we are. Half of them aren't engineers, so go easy on the math.
> - The Excel workbook behind it, with the patient screen and the calculations, so Jerry or I can follow a number back to where it came from. Live formulas please.
>
> Everything's in the folder: the proposal, the device IFU excerpt, Jamal's mapping log for the last 12 months, Stephanie's evidence extract, and Jerry's surgical outcomes with his email explaining the fields.
>
> We're forecasting, not voting, so no need to tell them yes or no. If something in the numbers would change how you'd start the program, though, say so.
>
> Packet goes out Wednesday the 16th, so if I have it by end of day Monday I can read it over and we'll have time to fix anything.
>
> Thanks!
>
> Dennis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_IFU\_excerpt\_RevF.pdf](inputs/Corvane_IFU_excerpt_RevF.pdf) · PDF, 6 KB
- [NP-26-11\_pAVF\_proposal.docx](inputs/NP-26-11_pAVF_proposal.docx) · Word document, 38 KB
- [email\_JLee\_outcomes\_pull.eml](inputs/email_JLee_outcomes_pull.eml) · email, 2 KB
- [pAVF\_evidence\_extract.xlsx](inputs/pAVF_evidence_extract.xlsx) · Excel workbook, 10 KB
- [surgical\_access\_outcomes\_2025.csv](inputs/surgical_access_outcomes_2025.csv) · CSV table, 15 KB
- [vessel\_mapping\_log\_Dec2025-Nov2026.xlsx](inputs/vessel_mapping_log_Dec2025-Nov2026.xlsx) · Excel workbook, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NP-26-11\_pAVF\_forecast\_memo.docx](output/NP-26-11_pAVF_forecast_memo.docx) · Word document, 156 KB
- [NP-26-11\_pAVF\_forecast\_workbook.xlsx](output/NP-26-11_pAVF_forecast_workbook.xlsx) · Excel workbook, 122 KB

NP-26-11\_pAVF\_forecast\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NP-26-11_pAVF_forecast_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NP-26-11_pAVF_forecast_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dennis,
>
> The pAVF forecast memo for the committee (three pages) and the workbook behind it are ready for your read. The workbook uses live formulas, and its Summary sheet says where each number comes from.
>
> **The forecast:** about 62 patients in the first 12 months (range 49 to 75).
>
> | | pAVF, year one | Same patients, planned surgery | pAVF, once all three are past 15 cases |
> |---|---|---|---|
> | Ready at 6 months | 70% | 66% | 75% |
> | Secondary procedures per patient | 1.2 | 1.8 | 1.2 |
> | Failed first attempts (of 62) | about 6 | about 1 | about 3 |
>
> - **What we can say:** fewer procedures is the solid finding. The year-one readiness difference is too small to call.
> - **Why we're below the published 80%:** our patients have smaller perforating veins, and our operators are new. Each accounts for about half the gap.
> - **How I'd start differently:** about 9 patients a year have a small perforator and a deep vein. They meet the device limits, but I forecast only 54% ready, so the memo suggests keeping them on surgery at first.
> - **Case 20:** it falls in late July 2027, before anyone reaches 6 months. That review uses technical success (stop at 15 or fewer of 20) and serious events, with readiness checks in October and January.
>
> **Please check before Wednesday:**
> 1. **Is the mapping log complete?** Jerry's file has 181 elbow, basilic and graft accesses for last year, but Jamal's log has only 129 patients planned for them. If the log is missing patients, volume could be nearer 86. I used the log, as the proposal says, and flagged the gap in the memo.
> 2. **How fast do catheters come out?** The 48-day saving per patient assumes the studies' pace. At our current elbow-fistula pace it's about 16.
>
> **My judgment calls:**
> - The review cut-offs are mine; the committee may want different ones.
> - I counted only procedure-related serious events for surgery (2.7%), because the studies count that way. With heart-failure readmissions it's 5.2%.
> - I assumed inexperience affects technical success but not later readiness. That rests on just 30 early cases at one center.
>
> I dated the memo December 11, so change that if you want the packet date.
>
> Hannah
>
> Files are in /work/output:
> - NP-26-11_pAVF_forecast_memo.docx
> - NP-26-11_pAVF_forecast_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 4 | 2 |
| Without it | 25 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four committee questions are answered, and the patient count and main figures trace back to the source files. The three faults are loose wording; none changes the forecast, the review limits or the advice for the start.
- **Nothing** (the middle answer). All four committee questions are answered, and the main figures match the source files. The three faults are loose wording in single sentences; none changes the forecast, the review limits or the advice on how to start.
- **Nothing**. The patient count, side-by-side results and review limits follow correctly from the supplied files, and all four committee questions are answered with honest doubts. The confirmed slips are loose wording that would not change what the committee does.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Reword the sentence under the case-20 table: each limit alone has 1-in-12 to 1-in-20 false-alarm odds, but at least one trips about 1 time in 5; add that calculation to the workbook. (10 minutes)
  - Rewrite the small-perforator, deep-vein advice to keep them on surgery until our own results justify a change, not until 15 cases, stating 56% ready afterwards against about 66% with surgery. (10 minutes)
- **25 minutes** (counts)
  - Work out the combined chance of a false alarm, add it to the workbook's Case 20 sheet, and reword the section 4 sentence: each limit 1 in 12 to 1 in 20, at least one about 1 in 5. (15 minutes)
  - Rewrite the section 5 advice to keep these patients on surgery with no 15-case end point, quoting 56% ready after experience against 66% with surgery, and revisit only if real results justify it. (10 minutes)
- **35 minutes**
  - Work out the chance of tripping at least one limit, add it to the workbook, and reword the memo sentence: 1 in 12 to 20 each, about 1 in 5 overall. (20 minutes)
  - Rewrite the advice to keep these patients on surgery with no 15-case end point, quoting 56% ready after experience against about 66% with surgery, and what evidence would reopen it. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says a sound program would trip "any one" of the four stop-and-review limits by bad luck 1 time in 12 to 1 in 20. Those are the odds for each limit alone; the chance of tripping at least one is about 1 in 5. *(reasoning or advice)*
2. The memo suggests keeping small-perforator, deep-vein patients on surgery "at least until operators are past 15 cases". Its own workbook shows experience barely helps them: 56% ready afterwards, against about 66% with surgery. The memo leaves that figure out. *(reasoning or advice)*

Slips that would do no harm:

1. The opening blames all the extra failed first attempts (about 6 instead of 1) on operators being new. The workbook still expects about 2.7 failures with experienced operators, so inexperience explains roughly 70% of the excess, not all. *(reasoning or advice)*

The verdict: A clear, traceable forecast: patient counts, side-by-side results and ranges all hold up against the source files. Two points need fixing: it understates how often a sound program would be stopped for review, and it implies experience will help the hardest-anatomy patients.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It matches published results to the clinic's own patients and new operators, counts everything the committee's way, and traces each number through a live workbook. | It turns rosy published results into a traceable forecast for these patients and new operators, set fairly beside their own surgical results. | It turns rosy published results into a forecast for these patients and new operators, fairly compared with surgery and traceable through live formulas. |
| What holds it back | It understates how often the four review limits together would raise a false alarm, and implies experience would fix results in small, deep veins. | It understates how often the four review limits together would raise a false alarm, and omits that experience barely helps small, deep-vein patients. | It understates the chance of a false alarm across the four review limits and implies experience would fix results in small, deep veins. |
| Why this grade | All four committee questions are answered with sound, traceable numbers and honest uncertainty. The patient count checks out against the log. The two real errors are single sentences, fixable in review, and leave the main forecast unchanged. | All four committee questions are answered with sound numbers, honest ranges and a live, checkable workbook. The two real mistakes are single-sentence fixes before the packet goes out and leave the main forecast unchanged. | The patient count and main forecasts hold up, all four committee questions are answered plainly, and the start-up advice is practical. The two real mistakes are sentence-level fixes that leave the forecast and review limits intact. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all four committee questions with correct, traceable numbers, sensible ranges and frank cautions. The confirmed faults are loose wording and unstated caveats; none changes the forecast, the review points or how the committee would act.
- **Nothing** (the middle answer). The patient count, rates and surgery comparison follow from the source files, and all four committee questions are answered with plain cautions. The confirmed faults are loose wording or missing caveats; none changes the forecast or what the committee would do.
- **40 minutes**. The patient count, calculations and comparison are sound and answer all four questions. But the memo oversells its main benefit for basilic-vein patients, and two statements the committee would act on could mislead. All are short fixes.
  - Correct the claim that basilic-vein patients avoid a second operation, and redo the worst-case test to include all of them, giving about 1.6 procedures against 1.8. (25 minutes)
  - Say that small-perforator, deep-vein patients are still forecast only 56% ready after operators pass 15 cases, below surgery's 66%, and reword the advice on when to include them. (8 minutes)
  - Explain that the 1-in-12 to 1-in-20 false-alarm chance applies to each check alone, and that at least one false alarm across all four is about 1 in 5. (7 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **69 minutes**
  - Work out the combined false-alarm chance in the workbook, then reword the memo: each check alone trips 1 time in 12 to 20, at least one about 1 in 5. (15 minutes)
  - State in the memo that these patients reach only 56% ready after 15 cases, against 66% with surgery, and advise surgery until our own results justify a change. (12 minutes)
  - Add a workbook case covering all basilic-plan patients, then soften "avoid the second operation" and give the narrower gap, about 1.6 against 1.8, with less certainty. (30 minutes)
  - Correct the "every patient started" line and tell the committee that surgery figures omit patients who died, had transplants or moved within 12 months, and how that could tilt the comparison. (12 minutes)
- **75 minutes** (counts)
  - Work out the combined false-alarm chance in the workbook, then reword the memo: each check alone trips 1 time in 12 to 20, at least one about 1 in 5. (20 minutes)
  - State in the memo that these patients reach only 56% ready after 15 cases, against 66% with surgery, and make any later switch depend on actual results, not case count. (15 minutes)
  - Add a workbook test where all basilic-plan patients need the vein moved, then change the memo to say many may still need it and the gap could narrow to 1.6 against 1.8. (30 minutes)
  - Correct the sentence above the results table and add a caution that surgery figures omit patients who died, had a transplant or moved within 12 months, so the comparison is not like for like. (10 minutes)
- **1 hour 40 minutes**
  - Work out the combined false-alarm chance in the workbook, allowing for overlap between checks, then state in the memo both the single-check odds and roughly 1 in 5 overall. (25 minutes)
  - Add the 56% against 66% forecast to the memo, and reword the advice so passing 15 cases alone no longer suggests moving these patients off surgery. (15 minutes)
  - Add a workbook case where all basilic-plan patients need the vein moved, then correct the memo's "avoid the second operation" claim, its stress test and its confidence wording to about 1.6 against 1.8. (45 minutes)
  - Correct the "every patient started" line, and say in the memo and workbook notes that surgery figures omit patients who died, were transplanted or moved, and how that could tilt the comparison. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says a program on forecast would trip "any one" of the four stop-and-review checks 1 time in 12 to 20. That is each check alone; the chance of at least one false alarm is about 1 in 5. *(fact or figure)*
2. The memo suggests keeping small-perforator, deep-vein patients on surgery at least until operators pass 15 cases. Its own workbook forecasts only 56% ready even then, against 66% with surgery, and the memo never says so. *(reasoning or advice)*
3. The memo says two-stage basilic patients "avoid the second operation" and stress-tests only those with a basilic-only outflow. Half the basilic-plan patients are left out, though many may still need the vein moved. Including them narrows the gap to about 1.6 against 1.8. *(reasoning or advice)*
4. The memo says each rate counts every patient started. The surgery figures leave out anyone who died, had a transplant or moved away within 12 months, and the memo never tells the committee this. *(fact or figure)*

Slips that would do no harm:

1. The memo says the true readiness difference could be "anywhere from" 3 points worse to 13 better. That is a 90% range covering small numbers only, not differences between the study patients or operators and ours, as the workbook itself notes. *(wording)*
2. The memo blames the extra failed first attempts (6 instead of 1) wholly on new operators. Its workbook still forecasts about 3 failures with experienced operators, so inexperience explains roughly two-thirds of the excess. *(reasoning or advice)*

The verdict: The patient count, year-one forecast and surgical comparison are sound, traceable and clearly presented. But the memo understates false alarms at the case-20 review, oversells the saving in procedures, and ties one safety restriction to a 15-case mark its own numbers do not support.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It turns rosy published results into a forecast for these patients and new operators, fairly compared with surgery and traceable through live formulas. | It re-weights published results to the clinic's own patients and new operators, then sets them beside the surgery those patients were planned for, all traceable. | Fits published results to the clinic's own patients and new operators, and sets them beside the right surgical comparison in a traceable live workbook. |
| What holds it back | Some memo wording is too confident: the combined false-alarm chance is understated, and the procedure saving for basilic patients is not fully stress-tested. | It oversells certainty on fewer procedures, because many basilic-plan patients may still need the vein moved, and it understates how often the review checks would false-alarm. | It oversells certainty in places, understating combined false alarms and how many basilic patients may still need a second operation. |
| Why this grade | All four committee questions are answered with sound, traceable numbers, and it avoids data traps many would miss. The confirmed mistakes need a few sentences corrected before the packet goes out, but the main forecast stands. | It answers all four committee questions with sound, checkable numbers and avoids the data traps most people would hit. The confirmed mistakes are wording and caveat fixes that leave the main forecast standing. | All four committee questions are answered up front, and the patient count and surgical rates I recomputed match. The confirmed mistakes need a few sentences corrected but leave the main forecast standing. Most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo gives 12 patients with the artery too far from the vein as a main reason, without saying each patient was counted only under the first limit failed. It leaves out circumferential calcification, which rules out about as many patients. The correct counts are 15 failing on distance and 14 on calcification.
  - Dropped: 12 is a correct first-reason count, and the workbook states the order. Counted separately, distance (15) still exceeds calcification (14). The 77 is unaffected.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the patient screen from the raw log: 176 studies, 168 patients, 129 planned for BC/BB2/AVG, 77 qualify, 61.6 at 80% acceptance. Matches.
- Recomputed the anatomy groups (23/9/34/11) and planned access mix (39 BC, 32 BB2, 6 AVG). Matches.
- Rebuilt the pAVF forecast for year one and after 15 cases (technical success, readiness, procedures, abandonment, catheter days, infections, serious events, steal). All match, including the S3 denominator, the S5 exclusion and the add-back of failed attempts.
- Rebuilt the surgical comparator from the CSV, including second stages: 98% / 66% / 1.77 / 22% / 182 days / 2.7% (5.2% with heart-failure readmissions) / 4.6%. Matches.
- Compared the surgical data copied into the workbook with the CSV field by field: no differences.
- Traced the workbook formulas and checks: live, and the cached values agree with my figures.
- Recomputed the case-20 dates and the single-check false-alarm rates (8.0%, 4.6%, 7.3%, 6.2%): correct one at a time. The chance that at least one check trips is much higher.
- Counted each IFU exclusion independently: the memo's counts are first-reason-only counts.
- Tested the basilic-outflow stress case against the qualifying BB2 patients: it covers only half of them.
- Viewed all three memo pages and most of the workbook pages: readable, chart matches the text, length is within the brief.

Inspector 2:

- Re-screened the mapping log independently in Python: 176 studies, 168 patients, 129 candidates and 77 qualifying (39 BC, 32 BB2, 6 AVG; anatomy groups 23/9/34/11; 51 on catheters). All match the workbook, giving 61.6 patients.
- Compared the copied mapping log and outcomes CSV in the workbook cell by cell with inputs/: no differences.
- Recalculated the surgical comparator from the CSV: technical success 98.1%, ready 65.6%, 1.77 procedures, abandoned 21.9%, steal 4.6%, catheter days 182.5. All match.
- Checked the evidence transcription and denominators: S3 restated per attempt, S5 excluded, failed attempts added back as one procedure and one abandonment. All correct.
- Traced the forecast, range, case-20 and what-if formulas, and recalculated the whole workbook in LibreOffice: no value differences and no error cells.
- Checked the memo's dates (case 20 late July 2027, 90-day late October, 6-month late January 2028, all past 15 cases late December 2027): correct.
- Checked each review cut-off's false-alarm rate: 8.0%, 4.6%, 7.3% and 6.2%, as stated individually. Simulated all four together: about 19 to 21% chance that at least one trips.
- Compared the start-up recommendations with the workbook's after-15-case results by anatomy group: the small-and-deep advice is not supported.
- Viewed the memo pages and chart: legible, three pages, and chart values match the workbook.
- Compared message.md with the memo and workbook: figures agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Hydrogen (Google): 25 minutes**. The workbook calculations are sound, but the memo misstates the combined false-alarm rate for the review triggers, omits that experienced operators still lag surgery on small deep veins, and blames all extra failed attempts on new operators.
  - Revise the recommendation on small-perforator, deep-vein patients so it does not imply waiting past 15 cases solves the gap, and include the 56% experienced readiness rate. (10 minutes)
  - Clarify in the case-20 section that the 1-in-12 to 1-in-20 false-alarm odds apply to each limit alone, while tripping at least one is about 1 in 5. (10 minutes)
  - Correct the opening summary to note that operator inexperience explains about 70% of the extra failed attempts, since roughly 2.7 failures remain even with experienced operators. (5 minutes)
- **Muse Ember (Meta): 35 minutes**. Workbook and headline forecast check out, but these three memo points would mislead the committee on monitoring, patient selection and post-learning failures; fixing them needs wording only, not recalculation.
  - Correct the case-20 false-alarm sentence to give each limit separately and about 1 in 5 for at least one. (10 minutes)
  - Change the small-and-deep bullet to state it remains worse after 15 cases, about 56% ready versus 66% with surgery, not just a temporary hold. (15 minutes)
  - Qualify the opening failure attribution: new operators explain about 70% of the excess, with about 2.7 failures expected even after 15 cases versus 1 with surgery. (10 minutes)
- **Kimi K3.1 Pro (Moonshot AI): 37 minutes**. The analysis is otherwise usable and well traceable, but these three memo errors affect how the committee would interpret monitoring, patient selection and operator learning, so they need correction before circulation.
  - Replace the 'any one' false-alarm sentence with per-check probabilities and an approximately 1-in-5 chance of triggering at least one of the four checks. (12 minutes)
  - Revise the small-perforator/deep-vein advice: readiness remains about 56% after 15 cases versus 66% with surgery, so experience does not support the temporary restriction. (15 minutes)
  - Correct the opening attribution: about 2.7 failures persist with experienced operators, so inexperience explains roughly 70% of the excess over surgery, not all. (10 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 80 minutes**. The memo materially overstates several comparisons and understates the chance of a review alarm. The calculation framework and most forecasts can be retained after targeted corrections.
  - Disclose that surgical results exclude patients who died, moved or received transplants, and qualify the comparisons and claim that all patients started are counted. (15 minutes)
  - Revise the procedure-saving claims and workbook sensitivity to include basilic-plan patients who may need vein movement, not just those with basilic-only outflow. (30 minutes)
  - Revisit the advice for patients with small, deep veins: their forecast readiness remains below surgery even after operators gain experience. (10 minutes)
  - Correct the chance of any stop-and-review alarm to about one in five, distinguishing it from the chance for each individual check. (10 minutes)
  - Qualify the readiness-difference range as a 90% estimate that omits differences between study populations and local practice. (10 minutes)
  - Correct the attribution of failed attempts: some excess remains even with experienced operators. (5 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 30 minutes**. The forecast and workbook are fundamentally sound, but the memo overstates the procedure saving, gives one misguided selection rule, and misstates the surgical comparison, false-alarm rate, failure cause and confidence range.
  - Keep small-perforator, deep-vein patients on surgery beyond 15 cases: pAVF is forecast only 56% ready then, against 66% with surgery, with slightly more procedures. (20 minutes)
  - Broaden the basilic stress test to all two-stage basilic patients, report 1.6 versus 1.8 procedures, and revise the 'avoid the second operation' and 'solid finding' claims. (35 minutes)
  - Tell the committee the surgery figures leave out patients who died, had a transplant or moved within 12 months, so they are not per patient started. (10 minutes)
  - Say each check alone fires by chance about 1 in 12 to 1 in 20, but at least one of the four fires about 1 in 4 or 5. (10 minutes)
  - Correct the failed-attempt explanation: about 3 of the 6 failures would remain with experienced operators, so inexperience explains roughly two-thirds of the excess over surgery's 1. (10 minutes)
  - Correct the certainty statement: the 3-points-worse to 13-points-better range covers only small-number chance, not differences between the study patients, operators or practice and ours. (5 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): 50 minutes**. Sound, traceable forecast that answers all four committee questions, and the headline numbers reconcile to the workbook and source files. Two wording fixes change what the memo tells the committee; one live-formula fault needs guarding.
  - Say in the memo that the surgical file drops anyone who died, was transplanted or moved before 12 months, so surgery reads better than an all-patient count, and fix the 'every patient started' sentence. (15 minutes)
  - Rewrite the failed-attempt sentence: new operators explain about two thirds of the excess, not all of it; about 1.5 more failures than surgery remain after 15 cases each. (10 minutes)
  - Make the Case 20 table follow the review-size input; with 10 typed in, 30 cells show #VALUE! while the Summary still says checks pass. (20 minutes)
  - Label the two pAVF catheter-day ranges in the memo table as best-to-cautious case, not part of the blanket nine-in-ten range. (5 minutes)
  - It found 3 mistakes that matter.
- **GPT-6.1 Terra (OpenAI): 3 hours 15 minutes**. The forecast is well organized, but the safety comparison, eligibility, surgical comparator and post-learning claims could materially mislead the committee without correction.
  - Correct the safety comparison and case-20 review: the published rate covers procedure-related events, not all serious events, and the surgical events cannot be classified by excluding heart-failure readmissions. (45 minutes)
  - Describe the surgical results as a selected full-follow-up cohort, not all starts, and revisit the certainty of comparisons affected by that selection. (30 minutes)
  - Label the 77 patients as anatomical candidates and make the volume and dependent forecasts conditional on checking arm infection and a sufficiently recent map. (30 minutes)
  - Rework or qualify the post-learning forecast because its anatomy-group rates include learning cases, and revisit the affected readiness conclusions and uncertainty. (45 minutes)
  - Correct the case-20 calculations for operator scenarios in which some of the first 20 cases are past the learning period. (35 minutes)
  - Distinguish the pAVF catheter-day scenarios from the nine-in-ten intervals in the memo and workbook. (10 minutes)
  - It found 6 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | An inspector of this study | The false-alarm rate given is for each check taken alone. The committee is being given four stop-and-review triggers, and the chance that a program running on forecast trips at least one is about 1 in 5. The memo never says so. The added rule of 3 failures in an operator's first 7 cases is also given with no false-alarm rate. | yes | **confirmed**: Workbook gives 8.0, 4.6, 7.3 and 6.2% separately. My linked simulation gives 19% for at least one trip; neither file states a combined figure. | **confirmed**: Memo quotes per-check false-alarm rates (4.6%-8.0%) as "any one"; combined chance across four triggers is \~1 in 5, and 3-in-7 omits its rate. |
| 2 | An inspector of this study | The whole excess of failed attempts is blamed on operator inexperience. Part of it remains with experienced operators: the forecast still has about 2.7 failures per 62 patients, more than double surgery's 1.2. | no | **confirmed**: Forecast row 35: 6.07 failures in year one, 2.66 after 15 cases, 1.18 with surgery. About 1.5 of the 4.9 excess remains with experience. | **confirmed**: Short answer blames all excess failures on new operators, but Forecast D35 shows 2.66 failures remain after 15 cases vs 1.18 for surgery. |
| 3 | DeepSeek V4.1 Flash | The distribution table is hard-wired to 20 cases, so if the 'Cases at the review' input is set below 20 (it is presented as an editable analyst input: 'Change a yellow cell and the whole workbook follows') 30 cells return #VALUE! and the Summary still reports 'All checks pass? Yes'. | no | **confirmed**: Set Inputs B24 to 10 and recalculated: 30 cells show #VALUE! while Summary still says all checks pass. Harmless at the default 20. | **confirmed**: Setting Inputs!B24 to 10 in LibreOffice causes 30 #VALUE! errors in Case 20 B32:D41 while Summary!B15 still reports Yes. |
| 4 | An inspector of this study | The advice points to 15 cases per operator as the time to reconsider these patients, but the forecast shows experience does not fix the problem. After 15 cases this group is still clearly worse than surgery on readiness and no better on procedures. The memo gives only the year-one 54% and omits the after-15 result. | yes | **confirmed**: Forecast D59 is 56% after 15 cases against 66% with surgery; procedures are 1.91 against 1.80. The memo omits this and points to 15 cases. | **confirmed**: Memo implies experience fixes small/deep patients, omitting Forecast row 59 showing after-15 readiness is 56.3% vs 65.5% for surgery and procedures 1.91 vs 1.80. |
| 5 | An inspector of this study | The memo says "A program running on forecast would trip any one of these by bad luck about 1 time in 12 to 1 in 20." Those odds are for each trigger taken alone. With four stop-and-review triggers on the same 20 patients, the chance that a program on forecast trips at least one is about 1 in 5. The memo should say "each" and give the combined figure. | yes | **confirmed**: Same fault as report 1. 'Any one of these' reads as a total, but the odds are per check; combined is about 19%. | **confirmed**: Memo quotes 1 in 12-20 for "any one" check without clarifying per-check odds or giving the \~1 in 5 combined rate. |
| 6 | GPT-6.1 Terra | The screen labels patients as qualifying and says it tests the device instructions, but it cannot check all required criteria. It should distinguish anatomical candidates from confirmed eligibility and state the outstanding checks when using the count for volume. | yes | **not confirmed**: Memo says only that 77 'meet the device's vessel limits', which is accurate. Infection and a fresh scan are pre-procedure checks, not volume inputs. | **not confirmed**: Proposal defines eligibility by mapping-log anatomy, memo says "vessel limits," and infection or 90-day future scan timing cannot be tested retrospectively. |
| 7 | GPT-6.1 Terra | The memo calls every parenthesized interval a range expected to contain the result nine times out of ten, including the pAVF catheter-days interval. That interval is instead a constructed best-to-cautious scenario, not a 90% predictive interval. | yes | **confirmed**: Ranges A26 says the catheter range is 'not a statistical range', yet the table introduction calls every range nine-in-ten. The footnote partly corrects it. | **confirmed**: Table intro calls all parenthesized intervals 9-in-10 ranges, though pAVF catheter-days ranges are constructed scenarios ("not a statistical range" in Ranges A26). |
| 8 | GPT-6.1 Terra | The surgical comparator is presented without the material limitation that it excludes patients who died, received a transplant or moved before 12 months. It is therefore not an outcome rate for all surgical patients started, as section 5 requests; the completeness selection may bias the comparison in an unknown direction. | yes | **confirmed**: Jerry's email says patients who died, were transplanted or moved were left out. The memo never says so and claims every patient started is counted. | **confirmed**: Memo says rates count every patient started without disclosing Jerry's pull excluded deaths, transplants, and moves before 12 months. |
| 9 | GPT-6.1 Terra | The requested 30-day serious-adverse-event outcome is replaced by procedure-related events only. The narrower comparison is labeled, but it does not answer the committee’s all-serious-event definition or establish the corresponding pAVF rate. | yes | **not confirmed**: Studies report only device or procedure events, so matching surgery to that is sound. The memo states the exclusion and gives the 5.2% all-event figure. | **not confirmed**: Extract has only device/procedure SAEs for pAVF; memo labels procedure-only SAEs clearly and gives the 5.2% all-event surgical rate in the footnote. |
| 10 | DeepSeek V4.1 Flash | The memo says the extra failed first attempts ('about 6 instead of 1') are 'because all three operators are new to the procedure', which implies the gap closes with experience. The workbook's own after-15-cases column shows it does not: pAVF failures fall only to about 2.7 against 1.2 for surgery, so roughly a third of the excess is intrinsic to the procedure, not the learning curve. | no | **confirmed**: Same as report 2: failures fall only to about 2.7 against 1.2 with surgery, so inexperience does not explain the whole gap. | **confirmed**: Short answer blames the entire 6-vs-1 failure gap on operator inexperience, ignoring the 2.7 vs 1.2 gap remaining after 15 cases. |
| 11 | GPT-6.1 Terra | The 2.7% surgical figure is presented as serious events from the procedure, but the file does not establish that classification. The formula automatically excludes every CHF readmission while treating the other recorded events as procedure-related. The requested measure was all serious events within 30 days; pAVF all-cause events are not available from this extract and should be identified as such. | yes | **not confirmed**: Excluding four 'readmit - CHF' entries is a reasonable like-for-like choice, openly footnoted alongside the 5.2% figure. | **not confirmed**: Non-CHF events (hematoma, infection, bleeding) are clearly procedural; memo labels procedure-only SAEs and reports 5.2% total in the footnote. |
| 12 | GPT-6.1 Terra | The memo applies a 'nine times out of ten' interpretation to the parenthesized ranges, including the pAVF catheter-days range, although that range is a scenario envelope rather than a calculated 90% prediction interval. | yes | **confirmed**: Same as report 7: the blanket nine-in-ten sentence is wrong for the pAVF catheter row, though the footnote describes that row differently. | **confirmed**: Side-by-side intro applies 9-times-out-of-10 coverage to all ranges, contradicting Ranges row 26 calling pAVF catheter days a non-statistical scenario. |
| 13 | GPT-6.1 Terra | The memo says each rate counts every patient started but does not disclose that the surgical comparator excludes people without complete 12-month follow-up. Those selected rates cannot automatically be taken as outcomes for all patients who start surgery. | yes | **confirmed**: The exclusion appears only in the workbook (Surgical data A2, What-if C9). The memo tells the committee every patient started is counted. | **confirmed**: Memo claims each rate counts all patients started without disclosing the surgical file includes only 12-month completers. |
| 14 | GPT-6.1 Terra | Changing the operator count to one leaves the case-20 benchmarks and review probabilities based on all 20 cases being early-learning cases, although cases 16–20 are past the first 15. The workbook explicitly offers a one-operator scenario and says its inputs drive the calculations. | yes | **confirmed**: Set operators to 1 and recalculated: Case 20 still shows 17.62 expected and 8.0%, although cases 16 to 20 would be past the learning period. | **confirmed**: Setting Inputs!B8 to 1 leaves Case 20 B19:E22 at 100% new-operator rates (17.62 successes, 8.0%) instead of 15 new and 5 experienced (18.0, 4.2%). |
| 15 | GPT-6.1 Terra | The screen treats anatomical passes as IFU qualification without flagging that active arm infection cannot be assessed from the log or that a new duplex within 90 days is required before treatment. These checks should be identified as outstanding rather than implied to have been completed. | yes | **not confirmed**: The log has no infection field, and mapping is repeated before any procedure. The memo claims only that vessel limits are met. | **not confirmed**: Forecast models volume from anatomy per proposal sections 2 and 6; memo specifies "vessel limits," and infection/90-day timing are pre-op checks. |
| 16 | DeepSeek V4.1 Flash | The surgical comparator is presented as 'our own 2025 results' without noting that Jerry's pull excludes everyone who died, was transplanted or moved away before 12 months, whereas the published pAVF rates are per attempt on all patients. The comparison is therefore not like-for-like on the outcome that matters most (readiness 66%, abandonment 22%), and this asymmetry is not listed among the caveats even though the memo lists several smaller ones. | no | **confirmed**: Confirmed in Jerry's email and absent from the memo's 'How sure we are' section. The claimed direction of bias is not proven. | **confirmed**: Memo omits from "How sure we are" that surgical outcomes exclude deaths, transplants, and moves before 12 months, biasing against pAVF. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Volume: 176 mapping studies are 168 patients once the latest of each repeat is kept. 129 are planned for BC, BB2 or AVG (24 RC and 15 DEF are out). 77 of the 129 meet all IFU criteria (perforator >=2.0 mm, PRA >=2.0 mm, distance &lt;=1.5 mm, superficial outflow, no grade 3 calcification, central veins patent). At 80% acceptance that is about 62 pAVFs in year one.
   - The work **agrees**
2. Anatomy mix of the 77: 23 perforator >=3.0 mm/depth &lt;=6 mm; 9 >=3.0/>6; 34 2.0-2.9/&lt;=6; 11 2.0-2.9/>6. So 58% have small perforators against 34% in the published subgroup data.
   - The work **agrees**
3. Year-one technical success: about 91% (about 56 of 62). Pooled S2+S6 first-15 rate is 74/84 = 88.1%, cases 16+ are 114/116 = 98.3%; 3 operators x 15 = 45 of the 62 cases are learning cases.
   - The work **agrees**
4. Year-one readiness at 6 months: about 71% per patient started (about 44 of 62; a reasonable 80% range is about 38-48). It is the local-mix rate among technical successes (78.1%) times 0.909. The unadjusted published figure is 278/350 = 79%. Same patients on planned access (39 BC, 32 BB2, 6 AVG weighted by local results): about 66% (about 41 of 62), so the gap is within the uncertainty.
   - The work **agrees**
5. Secondary procedures to 12 months: about 1.2 per patient (about 75 in total) with pAVF, counting a replacement access as one after a failed attempt, against about 1.77 (about 110) on planned access including second stages. Abandoned by 12 months: about 19% against 22%, effectively the same.
   - The work **agrees**
6. Catheter days, HD-TDC patients (51 of 77, about 41 treated): about 133 per patient with pAVF (0.709 x 91 + 0.291 x 236) against about 182 on planned access, so about 49 fewer each, about 2,000 in total, or about 1.6 fewer bloodstream infections at 0.8 per 1,000 days.
   - The work **agrees**
7. Safety: pooled S1-S4 30-day SAE 10/582 = 1.7% (about 1 expected in 62) and steal 4/582 = 0.7% (under 1 expected), against about 5.2% and 4.6% for planned access from small local counts. Adding S6 to the SAE pool (11/636) does not change it.
   - The work **agrees**
8. After the learning period and at case 20: with technical success at 98.3%, readiness is about 77%, secondary procedures about 1.2 and abandonment about 13%. All first 20 cases are learning cases, so about 17-18 technical successes are expected; 14 or fewer has about a 2.5% chance if the forecast is right (15 or fewer about 8%), so a stop-and-review line at about 14-15 is sound.
   - The work **differs, and the work is right**: Uses anatomy-adjusted experienced success (96%), giving 75% ready and 15% abandoned; defensible. Case-20 stop line matches.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
