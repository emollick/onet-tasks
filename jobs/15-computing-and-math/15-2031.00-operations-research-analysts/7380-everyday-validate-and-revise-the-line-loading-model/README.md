# Validate and revise the line loading model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7380

> **O\*NET task:** Perform validation and testing of models to ensure adequacy, and reformulate models, as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Validate a pharmaceutical plant's packaging-line planning model against a quarter of line records, revise it where it fails, and run the next plan. |
|:---|:---|
| Employer (invented) | Franklinton Pharmaceuticals, Inc., Columbus, OH |
| To hand over | Validation record (Word), revised Python model with input workbook, and weekly plan workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 27, 30, 32) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: nothing, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Rivera <leticia.rivera@franklintonpharma.com>  
> **To:** Jeremy Evans <jeremy.evans@franklintonpharma.com>  
> **Cc:** Pedro Kowalski <pedro.kowalski@franklintonpharma.com>  
> **Date:** Wednesday, January 21, 2026, 8:42 AM  
> **Subject:** Annual validation of the line loading model, due Tuesday, January 27
>
> Jeremy,
>
> The Weekly Line Loading Model is due for its annual validation on fourth-quarter data, the first under Revision 3 of OR-STD-04. Please carry it out under that standard.
>
> Pedro has raised a concern that bears on this. Version 2.3 planned no overtime in the fourth quarter, yet at least one line worked Saturday in every full week, and both holiday weeks finished well short of plan. Please establish whether the model is the cause. If it fails the standard, revise it, test the revision, and run it for week 2026-W06.
>
> I would like to receive the following by the close of business on Tuesday, January 27:
>
> 1. The validation record, as a Word document, with the contents listed in section 7 of the standard.
> 2. The revised model as a Python script, with its input workbook for W06. Pedro's planners fill in that workbook by hand each week, so please keep the existing sheets as they are and add only what the revision needs.
> 3. The W06 plan from the revised model, as an Excel workbook. It should give items, bottles and hours by line, with changeovers and overtime shown.
>
> Pedro will use the plan to freeze W06 on Thursday, January 29, and Aisha Holmes will rely on the record to approve the change of version. She will read the first page closely, so please state the result there in plain terms.
>
> The standard speeds and crew costs were confirmed by Packaging Engineering this month and should be taken as given.
>
> Attached:
> - line_loading_v2_3.py
> - line_loading_inputs_2026W06.xlsx
> - OR-MD-011_line_loading_model_v2_3.docx
> - OR-STD-04_model_validation_rev3.pdf
> - packaging_event_log_2025Q4.csv
> - event_log_codes.txt
> - plan_vs_actual_2025Q4.xlsx
>
> Thank you,
>
> Leticia Rivera  
> Director, Operations Research  
> Franklinton Pharmaceuticals, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OR-MD-011\_line\_loading\_model\_v2\_3.docx](inputs/OR-MD-011_line_loading_model_v2_3.docx) · Word document, 38 KB
- [OR-STD-04\_model\_validation\_rev3.pdf](inputs/OR-STD-04_model_validation_rev3.pdf) · PDF, 6 KB
- [event\_log\_codes.txt](inputs/event_log_codes.txt) · text, 2 KB
- [line\_loading\_inputs\_2026W06.xlsx](inputs/line_loading_inputs_2026W06.xlsx) · Excel workbook, 15 KB
- [line\_loading\_v2\_3.py](inputs/line_loading_v2_3.py) · Python code, 4 KB
- [packaging\_event\_log\_2025Q4.csv](inputs/packaging_event_log_2025Q4.csv) · CSV table, 172 KB
- [plan\_vs\_actual\_2025Q4.xlsx](inputs/plan_vs_actual_2025Q4.xlsx) · Excel workbook, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [line\_loading\_inputs\_2026W06.xlsx](output/line_loading_inputs_2026W06.xlsx) · Excel workbook, 16 KB
- [line\_loading\_plan\_v3\_0\_2026W06.xlsx](output/line_loading_plan_v3_0_2026W06.xlsx) · Excel workbook, 12 KB
- [line\_loading\_v3\_0.py](output/line_loading_v3_0.py) · Python code, 23 KB
- [validation\_record\_LLM\_v2\_3\_v3\_0.docx](output/validation_record_LLM_v2_3_v3_0.docx) · Word document, 119 KB
- [validation\_workings\_2025Q4.xlsx](output/validation_workings_2025Q4.xlsx) · Excel workbook, 34 KB

validation\_record\_LLM\_v2\_3\_v3\_0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="validation_record_LLM_v2_3_v3_0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="validation_record_LLM_v2_3_v3_0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leticia,
>
> Version 2.3 fails the standard, and it is the cause of the overtime Pedro raised. I revised it as version 3.0, which passes all four tests. I recommend approving 3.0 and freezing W06 from its plan.
>
> | Test | Limit | v2.3, full quarter | v3.0, test weeks |
> |---|---|---|---|
> | T1 bias, all lines | ±3% | −12.8% | +0.1% |
> | T2 bias, worst line | ±5% | −22.9% | −2.6% |
> | T3 average miss | 8% | 15.6% | 2.8% |
> | T4 p-value | 0.05 or more | 0.0003 | 0.77 |
>
> **Cause of the overtime**
> - Version 2.3 covers changeovers with a flat 65% efficiency, set when lines averaged 3.3 items a week. They now average 5.4.
> - At version 3.0 hours, the same fourth-quarter plans needed 315 hours of Saturday work; 294 were worked.
> - Re-estimating the efficiency did not pass, so version 3.0 counts each changeover.
>
> **Holiday weeks**
> - The model explains most of the shortfall, but not all of it.
> - Even a version 3.0 plan would have left W48 about 15,700 bottles short. The actual shortfall was 148,800.
>
> **W06 plan**
> - It meets every requirement with 3.5 hours of overtime: 1.3 on Line 3 and 2.2 on Line 4.
> - The version 2.3 plan reports no overtime but would need about 27 hours. On the same basis, version 3.0 costs \$160,219 against \$174,420.
>
> **For Pedro, before Thursday**
> 1. **Is 3.5 hours worth a Saturday call-out?** A plan with none costs \$395 more. To get it, set `max_ot_hrs` to 0 for all lines and rerun. Line 4 would then sit exactly at its limit and could still overrun.
> 2. **Are format parts and crews ready?** The plan uses four pairings not run last quarter: FP-10311, FP-10312 and FP-12105 on Line 2, and FP-18018 on Line 3.
> 3. **Can Line 4 carry the load?** It is planned at 118 hours, and its highest week last quarter was 91. Its hours are the least certain in the plan.
>
> **For Aisha:** if version 3.0 is not approved by Thursday, the version 2.3 plan should be frozen only with Saturday crews booked on Lines 2 and 3.
>
> The planners' five input sheets are unchanged. I added one sheet, LineTimes, which they do not fill in each week. I also added a workbook of test calculations for your review. The sign-off block is unsigned, and OR-MD-011 still needs to be reissued for version 3.0.
>
> Files are in output/:
> - validation_record_LLM_v2_3_v3_0.docx
> - line_loading_v3_0.py
> - line_loading_inputs_2026W06.xlsx
> - line_loading_plan_v3_0_2026W06.xlsx
> - validation_workings_2025Q4.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs and reproduces the plan exactly, and the record follows the company standard. The one confirmed slip understates old-plan Saturday hours, which only makes the case slightly weaker than it is; no decision changes.
- **Nothing** (counts). I recomputed the test results from the raw log and reran the model; both match the record. The understated Saturday figure (315 hours, really about 340) changes neither the approval decision nor the week's plan.
- **Nothing**. I re-ran the model and it gave the same plan and costs; the planners' sheets are unchanged. The 315-hour figure is capped without saying so, but the true figure only strengthens the conclusion and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The first page says the old plans "need 315 hours" of Saturday work. That figure is cut off at each line's 24-hour Saturday limit, which neither the text nor the chart says. The full need was about 340 hours; the conclusion still holds. *(fact or figure)*

The verdict: The old model is correctly failed, the cause is proven, and the revised model runs, passes every test and gives a sound, cheaper plan for the week. The only flaw found is one overtime figure quoted without saying it is capped.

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
| What it does best | It proves the old model ignored changeovers, fixes that with a tested revision, and delivers a W06 plan that reruns exactly from the script. | It proves the old model ignored changeovers, fixes that, passes every required test, and delivers a W06 plan the script reproduces exactly. | It proves the old model ignored changeovers, fixes it with a tested revision, and delivers a working W06 plan with plain first-page results. |
| What holds it back | The first-page 315-hour overtime figure is capped at each line's Saturday limit without saying so, and some sections are dense for a non-specialist. | The record is dense, and its 315-hour Saturday figure is capped at each line's limit without saying so. | The record is dense, and the 315-hour Saturday figure is capped at each line's limit without saying so. |
| Why this grade | It follows the company standard section by section, answers Pedro's question plainly, keeps the planners' sheets untouched, and gives a checked, cheaper plan. The script reran to the same result; the only slip found is harmless. | It answers Pedro's question plainly on page one, follows the company standard section by section, and supplies a working model and a usable plan. The one known slip changes no decision. Few professionals would test alternatives this carefully. | It follows the company standard section by section, answers the planner's complaint with evidence, and compares alternatives fairly. The script runs and reproduces the plan. The one confirmed slip changes no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran cleanly and reproduced the plan, its cost and the old model's result. The record follows the standard. The loose sentences about lines and shared bulk change neither the approval nor the recommended weekly plan.
- **25 minutes** (counts). The tests, revised model and weekly plan are sound, and the plan reproduces when rerun. But the planner's no-Saturday option carries an incomplete readiness warning, and the approver's first page misstates which lines gain work.
  - Describe the no-Saturday plan fully: it also swaps two products between Lines 3 and 4, and six product-line pairings, not four, need parts and crews checked. (15 minutes)
  - Correct the first-page caution, and the later lines repeating it, that says work moves to Lines 2 and 4; only Line 4 gains, Line 2 loses. (10 minutes)
- **25 minutes**. The model, tests and weekly plan are sound and rerun to the same figures. But the approver's first page misstates which lines gain work, and the planner's no-Saturday option omits changes he must prepare for.
  - Correct the first-page caution and its later repeats: only Line 4 takes on more work, while Line 2's hours fall. (10 minutes)
  - Tell the planner the no-Saturday option also swaps two products between Lines 3 and 4, and list all six product-line pairings needing readiness checks. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The no-Saturday plan is described only as splitting one product between Lines 2 and 4. It also swaps two other products between Lines 3 and 4, and has six product-line pairings not run last quarter. The readiness warning lists only the main plan's four. *(missing)*
2. The first-page caution says the new model moves work to Lines 2 and 4, and later sections repeat it. Line 2 actually loses work, falling from 125 to 102 hours in the planned week. Only Line 4 takes on more. *(fact or figure)*

Slips that would do no harm:

1. The record says the new plan keeps products sharing the same bulk tablets or capsules together. Three of these bulk groups are each run on two lines, so each needs two full cleandowns. Only the claim that no single product is split is true. *(fact or figure)*
2. The record says last quarter's plans needed 315 Saturday hours, close to the 294 worked. That figure cuts each line off at its 24-hour limit without saying so. The full need was about 340 hours, though the finding on cause still holds. *(fact or figure)*

The verdict: The test results, revised model and weekly plan are sound, and they reproduce from the source data. The written explanation slips in places: it wrongly says Line 2 gains work, and it under-describes the no-Saturday option offered to the planner.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It proves the old model ignored changeovers, fixes that with a tested revision, and delivers a plan and script that run as described. | It proves the old model caused the overtime, then delivers a tested replacement that runs and produces a week 6 plan ready to freeze. | It proves the old model caused the overtime and delivers a working replacement that passes all four tests and yields a usable weekly plan. |
| What holds it back | The no-Saturday alternative is under-described, and the first-page caution wrongly says Line 2 gains work when it loses hours in W06. | The no-Saturday alternative is under-described, and the first-page caution wrongly says Line 2 gains work in the planned week. | It understates how much the no-Saturday option changes, and its first-page caution wrongly says work moves to Line 2. |
| Why this grade | It answers every request, follows the company standard closely, and the script reproduced the plan when run. The errors concern an optional alternative and one caution's wording, not the recommended plan or the pass/fail result. | The main answers are right, the program reruns to the same plan, and the record follows the company standard within its page limit. The errors touch a side option and a caution, not the recommended plan. | Everything requested is here and the script runs and reproduces the plan. The result is plain on page one. The errors touch a side option and one caution, not the decision to approve or the recommended plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 52 line-weeks from the event log. Actual hours, 280 changeovers, PM, idle and trial hours match the record, with no gaps or duplicates.
- Recomputed T1 to T4 for v2.3 (full quarter and test weeks) and v3.0 (test weeks and all 52). All match the record.
- Re-estimated E(l), M(l) and m from W40 to W48, with intervals, F-tests and leave-one-week-out error. All match.
- Recomputed alternatives A to E on the test weeks. They match. Form F was not recomputed.
- Ran v3.0 on the submitted W06 workbook: \$160,219.24, 3.5 h overtime, gap 0. The plan workbook matches.
- Ran V1 on W06 and on all 13 Q4 weeks. It equals v2.3 to the cent every time.
- Charged the v2.3 W06 plan at v3.0 hours: \$174,420 and 27.2 h overtime, as stated.
- Charged the Q4 frozen plans at v3.0 hours: the 11 full weeks need 340.4 h of overtime, not the 315 h stated.
- Re-planned Q4 with v3.0: about 11 h overtime, 8.6% lower cost, W48 short 15,700 and W52 in full, as stated.
- Ran the no-overtime option: \$160,614.50, as stated. It changes more of the plan than the record says.
- Checked every W06 item and line pairing against the Q4 log. The four new pairings listed for the main plan are right.
- Stress-tested the script with a holiday week, a line down, heavy load, text in a number cell, a negative, a typed-over total and an unqualified item. It handled all of them sensibly.
- Compared the input workbooks: the five original sheets are unchanged and only LineTimes was added.
- Viewed all five record pages and the plan's Summary and Plan pages. They are legible, within the page limit and have the required sections in order.

Inspector 2:

- Rebuilt all 52 line-weeks from the event log: T1 to T4 for v2.3 (full quarter and test weeks) and v3.0 (test weeks) match the record
- Re-estimated run efficiency, major and minor changeover hours, their intervals, the F-tests and forms A to F with leave-one-week-out error: all agree
- Reconciled the log: 1,958 rows, 280 changeovers equal to bulk codes and items run, good bottles match the planning file
- Ran line\_loading\_v3\_0.py on the W06 workbook: \$160,219.24, 3.5 h overtime, identical to the plan handed in
- V1: --v1 gives \$154,860.57, the same as v2.3; also equal on all 13 Q4 weeks
- Compared the input workbook cell by cell: the five planner sheets are unchanged and only LineTimes is added
- Costed the v2.3 W06 plan at v3.0 hours: 27.2 h overtime and \$174,420, as stated
- Ran the script with high demand, a line down, a holiday week, no overtime, bad entries and an unknown item: it behaved sensibly each time
- Re-planned all Q4 weeks: 10.6 h overtime and W48 15,700 short confirmed; the 315 h figure holds only with each line-week cut off at 24 h
- Ran the no-Saturday option: \$160,614.50 confirmed, but it moves more items than the record says
- Viewed the five record pages and the plan summary page: readable, five pages, all eight sections present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Version 2.3 fails all four tests on the full quarter (52 line-weeks; commercial hours = RUN, DN and CO rows, excluding PM, IDLE, ENG). T1 bias -12.8% (limit 3%). T2: L1 -5.4%, L2 -12.0%, L3 -15.9%, L4 -22.9% (limit 5%). T3 mean absolute error 15.6% (limit 8%). T4 slope about +1.69 h per changeover, p = 0.0003.
   - The work **agrees**
2. Cause: EFF 0.65 folds changeovers into a figure proportional to run time. Changeovers took about 30% of occupied hours in Q4, and lines averaged 5.4 items per line-week against 3.3 when EFF was set in 2022. Version 2.3 planned 0 overtime hours in Q4; the lines worked about 294.
   - The work **agrees**
3. Re-estimating EFF alone is not enough. EFF by line, fitted on W40-W48 (about 0.62, 0.57, 0.56, 0.50), gives 12.0% mean absolute error on W49-W52 and -7.1% bias on L3. A single re-estimated EFF (about 0.57) also fails T2 and T3. The structure has to change.
   - The work **agrees**
4. Estimates from W40-W48: run efficiency (standard run hours / RUN+DN hours) L1 0.814, L2 0.822, L3 0.802, L4 0.839; major changeover 5.19, 5.59, 6.37, 5.32 h; minor changeover L1 1.57 h, L3 1.89 h, pooled 1.73 h. L2 and L4 had no minor changeovers in those weeks, so they need a pooled or otherwise stated value.
   - The work **agrees**
5. Revised model is a mixed-integer program: binary item-on-line and bulk-code-on-line variables, with each bulk code on a line charged one major changeover and each further item of that code a minor. It is version 3.0 under the standard because variables and constraints change.
   - The work **agrees**
6. Revision with by-line parameters passes on test weeks W49-W52 (16 line-weeks): bias 0.0%; lines +1.4%, +1.1%, -0.6%, -2.6%; mean absolute error 2.8%; slope p about 0.71. Version 2.3 on the same weeks: bias -14.7%, error 18.3%, p about 0.023. Fully pooled parameters narrowly fail T2 on L3 (-5.4%).
   - The work **agrees**
7. Version 2.3 on W06: objective \$154,860.57, 25 item-line runs, nothing short, no overtime, hours 116 / 116 / 116 / 79.8. The revised model with changeover times zero and efficiency 0.65 must return the same objective (check V1).
   - The work **agrees**
8. Version 3.0 on W06: optimal cost about \$160,400 (\$160,000 to \$161,200 depending on rounding and pooling of parameters), 22 runs (no item split), nothing short, about 4 h of overtime in total, mainly on L3 and L4. The version 2.3 plan priced at the revised hours needs about 125 h on L2 and 134 h on L3, so about 27 h of overtime, and costs about \$174,400, roughly \$14,000 more.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
