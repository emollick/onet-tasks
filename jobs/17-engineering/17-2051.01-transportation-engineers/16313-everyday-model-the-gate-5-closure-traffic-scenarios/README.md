# Model the Gate 5 closure traffic scenarios

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Transportation Engineers](../README.md) › everyday assignment for O\*NET task 16313

> **O\*NET task:** Model transportation scenarios to evaluate the impacts of activities such as new development or to identify possible solutions to transportation problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a spreadsheet model of morning queues at an air base's gates during an eleven-week gate closure, compare the relief measures, and recommend one in a short memo. |
|:---|:---|
| Employer (invented) | Kittridge Air Force Base, Civil Engineer Group, Dayton, OH |
| To hand over | Excel gate model with live formulas, and a two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 21) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anna Wagner <anna.wagner@kittridge-afb.us>  
> **To:** Emeka Reed <emeka.reed@kittridge-afb.us>  
> **Date:** Tuesday, August 11, 2026, 7:42 AM  
> **Subject:** Gate 5 closure: gate model runs, need by Friday noon
>
> Emeka,
>
> Gate 5 shuts 28 September for eleven weeks. I need to walk into the working group on the 18th with numbers on where that traffic goes and what we do about it. Please build the gate model and run the weekday morning inbound for:
>
> 0. Today
> 1. Gate 5 closed, nothing else done
> 2. Closed, tandem checks at Gate 1
> 3. Closed, tandem checks at Gate 9
> 4. Closed, Gate 7 open
> 5. Closed, Program Office early start
>
> I doubt any one measure is enough. If none of 2 to 5 passes all three tests in the notes at every open gate, add a scenario 6: the combination that passes with the fewest extra Security Forces people, inside Gabriel's limit. For the one you recommend, also tell me whether it holds with 5% more traffic at every gate, and how low the early start sign-up can drop before it fails, if it depends on that.
>
> Send me two things:
>
> - The model, in Excel, with live formulas. I want to change lanes, rates, sign-up or volume in the meeting and see the queues move. Put all the scenarios side by side on one sheet, including the peak-hour arrivals by gate that Luis needs.
> - A memo to the working group, Word, two pages at most. Recommendation first, then the comparison table and a chart of the queues. Gabriel has to commit people from it, so write it for him, not for us.
>
> Use Joseph's method, TP-24-02. Skip the off-base signals and the afternoon.
>
> Attached: May counts, gate inventory and processing study, badge data, TP-24-02, the 6 August notes, gate map.
>
> Anna
>
> Anna Wagner, P.E.  
> Chief, Transportation & Pavements Section  
> Engineering Flight, Kittridge AFB

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Badge\_data\_Gate5\_and\_Program\_Office.xlsx](inputs/Badge_data_Gate5_and_Program_Office.xlsx) · Excel workbook, 7 KB
- [Gate\_counts\_AM\_May2026.xlsx](inputs/Gate_counts_AM_May2026.xlsx) · Excel workbook, 14 KB
- [Gate\_inventory\_and\_processing\_2026.xlsx](inputs/Gate_inventory_and_processing_2026.xlsx) · Excel workbook, 9 KB
- [Gate\_map\_TP-SK-118.pdf](inputs/Gate_map_TP-SK-118.pdf) · PDF, 37 KB
- [TP-24-02\_Gate\_traffic\_model\_method.pdf](inputs/TP-24-02_Gate_traffic_model_method.pdf) · PDF, 33 KB
- [WG\_notes\_6Aug2026.docx](inputs/WG_notes_6Aug2026.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Gate5\_closure\_gate\_model.xlsx](output/Gate5_closure_gate_model.xlsx) · Excel workbook, 383 KB
- [Gate5\_closure\_memo.docx](output/Gate5_closure_memo.docx) · Word document, 250 KB

Gate5\_closure\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Gate5_closure_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Gate5_closure_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anna,
>
> The gate model (Excel) and the two-page memo (Word) are done. None of measures 2 to 5 passes alone, so I added scenario 6: **open Gate 7 and run the Program Office early start.** It takes five extra Security Forces people per morning, and it is the only combination within Gabriel's six that passes all three tests.
>
> | Scenario | Extra people | Gate 1 queue, ft per lane (limit 1,275) | Gate 9 queue, ft per lane (limit 1,250) | Passes |
> |---|---|---|---|---|
> | 0. Today | 0 | 222 | 0 | Yes |
> | 1. Closed, nothing done | 0 | 3,062 | 3,484 | No |
> | 2. Tandem at Gate 1 | 4 | 430 | 3,484 | No |
> | 3. Tandem at Gate 9 | 3 | 3,062 | 377 | No |
> | 4. Gate 7 open | 5 | 1,863 | 1,741 | No |
> | 5. Early start, 40% sign-up | 0 | 1,484 | 1,465 | No |
> | **6. Gate 7 + early start** | **5** | **690** | **382** | **Yes** |
>
> **Your two questions on scenario 6**
> - **5% more traffic:** it holds, narrowly. Gate 1 reaches 1,188 ft, and the plan fails at about 6% more.
> - **Lowest sign-up:** 20%. With 5% more traffic it needs 38%, so Beatriz's 40% leaves almost no slack.
>
> **Before you walk in**
> - **The fallback is one person over the limit.** Tandem at both Gates 1 and 9 passes with no sign-up at all and holds at 5% more traffic, but takes seven people. The memo asks Gabriel whether Gate 5's own checkers are already counted in his six.
> - **The dates are out of order.** Gabriel confirms posts on 21 August, but the sign-up list is not final until 4 September. The memo proposes what to do at each sign-up level.
> - **Someone may ask about skipping Gate 7.** The early start alone passes at about 47% sign-up, with no extra people and no margin. I left that out of the memo.
> - **Luis needs to add Fenwick Avenue.** Gate 7 puts about 280 vehicles an hour there in the peak, and the gate map shows it meeting Haskell Pike. His peak-hour arrivals are on the Compare sheet.
>
> **Using the model:** change the yellow cells on Compare. A line at the top tells you when the numbers no longer match the memo. I tested it in LibreOffice against a separate calculation, with five sets of changed inputs, and they matched. Please open it once in Excel before the meeting.
>
> **Checks and assumptions**
> - Today's modeled queues are within Joseph's 10-vehicle check at every gate. Gate 1 shows 27 against 20 observed.
> - Gate 14's tube was cut on 13 May, so its bins from 0815 use two days instead of three.
> - I read "gone by 0830" as a modeled queue of zero.
> - The memo is dated 14 August and comes from the Section. Change either if you prefer.
>
> Files are in /work/output:
> - Gate5_closure_gate_model.xlsx
> - Gate5_closure_memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | 25 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the results separately and they match the memo. The recommendation follows, and the spreadsheet responds properly to changes. The status line misses a few less-used cells, but that alters no result or decision.
- **Nothing** (the middle answer). An independent rebuild gave the same queues, waits, pass results and margins. The spreadsheet updates correctly when inputs change, and the memo is clear. The status line misses a few cells, but the calculated results stay right.
- **Nothing**. I recalculated the closure options from the source data and they match the memo. The spreadsheet responds to changes, and every question is answered. The status message misses a few cells, but results still update and no decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. List starting values for the extra-traffic row and the yellow Inputs cells, make the status line compare against them too, then change each group to confirm the warning appears.
- **25 minutes** (counts). Store original values for the extra-traffic row and every yellow input cell, make the status line compare against them too, then change cells to test that the warning appears.
- **25 minutes**. Store original values for the extra-traffic row and the yellow cells on Inputs and Split, extend the status formula to compare them all, then test that each change triggers the warning.

**Confirmed mistakes**

Mistakes that matter:

1. The model's status line can say "results match the memo" when they do not. It ignores the yellow extra-traffic row and the yellow cells on the Inputs sheet, though the Read me says it flags any change. *(does not work)*

The verdict: The gate model and memo are sound: the figures check out, and the recommendation is right, clear and within the staffing limit. The one fault is a status line that can wrongly say results match the memo after some inputs are changed.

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
| What it does best | Every scenario figure I recomputed from the source counts matched, and the memo turns them into a clear staffing request with sign-up trigger points. | Every queue, wait and margin figure I rebuilt from the source files matched, and the memo turns them into a clear staffing request for Gabriel. | Every queue, wait and arrival figure I rebuilt from the raw counts matched, and the memo turns them into a clear five-person commitment for Gabriel. |
| What holds it back | The model's status line can still say results match the memo after the extra-traffic row or the Inputs sheet has been changed. | The model's status line can still say results match the memo after the extra-traffic row or Inputs cells are changed, which could mislead in the meeting. | The model's status line can still say results match the memo after someone changes the extra-traffic row or the Inputs sheet. |
| Why this grade | The recommendation, queues, waits and sign-up limits are right and follow the required method. Gabriel can commit people from page one. The faulty status line could mislead someone in the meeting but changes no results. | The recommendation is right, the numbers check out, and the workbook updates live as asked. The memo gives decisions, dates and a fallback in two pages. The faulty status message is a nuisance, not a wrong result. | The recommendation is right, the numbers check out independently, and the live model responds correctly to changes. It adds sign-up trigger points and a fallback. The faulty status message could mislead in the meeting but changes no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every scenario from the original counts and the results matched. The recommendation, staffing and limits are right. The incomplete warning line and the rounded driver count change no decision, because the memo's decision points are percentages.
- **Nothing** (the middle answer). I recalculated the closure options separately and the queues, waits and sign-up limits matched. The recommendation is sound and clearly written. The incomplete warning line and the rounded "about 400 drivers" would not change anyone's decision.
- **Nothing**. An independent recalculation matched every queue, wait, pass or fail result and sign-up threshold. The memo is clear for Gabriel and runs two pages. The warning-line gap and the rounded driver count would not change anyone's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Store original values for the extra-traffic row and every yellow Inputs cell, extend the top-line warning formula to compare against them, then test by changing each group.
- **25 minutes** (counts). Store original values for the extra-traffic row and the other yellow input cells, including drive times, extend the warning formula to compare against them, then test each group.
- **25 minutes**. Store original values for the extra-traffic row and every yellow Inputs cell, make the top-line warning compare against them too, then change cells to confirm it triggers and clears.

### Confirmed mistakes

Mistakes that matter:

1. The model's top line is meant to warn when results no longer match the memo. It ignores the yellow extra-traffic row and the yellow cells on the Inputs sheet, so changing those can turn the recommended plan to FAIL while it still says "results match the memo." *(does not work)*

Slips that would do no harm:

1. The memo says that with 5% more traffic the plan needs 38% sign-up, "about 400 drivers". The model's own figure is about 416, because the driver pool grows too. At 400 the plan would just fail. *(fact or figure)*

The verdict: The model and memo are sound: every scenario result checks out, and the recommendation to open Gate 7 with the early start is right and clearly put. The main fault is a warning line in the spreadsheet that misses some changes; one driver count is slightly low.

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
| What it does best | It finds the right plan, gets the queue numbers right, and turns them into clear commitments, dates and a fallback for the Security Forces lead. | It finds the right plan with correct queue numbers and turns them into a clear two-page decision memo with sign-up thresholds and a fallback. | It gives a correct, clear recommendation with its head count, tested margins and a fallback the Security Forces lead can act on. |
| What holds it back | The model's "results match the memo" line ignores some yellow input cells, so it can falsely reassure during live changes in the meeting. | The model's status line can still say results match the memo after some yellow cells are changed, which could mislead during the meeting. | The model's "results match the memo" line misses some yellow cells, so it could falsely reassure Anna when she changes inputs live. |
| Why this grade | My separate recalculation matched the closure-scenario queues, waits and peak-hour arrivals I checked. The memo is short, decisive and honest about thin margins. The faulty warning line and one rounded driver count do not change the recommendation. | An independent recalculation reproduced the main queue, wait and sign-up results. The recommendation is right, the live model does what was asked, and the memo speaks to the person committing staff. The faulty status line is a limited nuisance. | Every scenario is run by the required method, the right combination is found, and both follow-up questions are answered in a short, readable memo. The faulty warning line and one rounded driver figure do not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I rebuilt the TP-24-02 model independently from inputs/ (bin averages, pooled rates, logit split, early start shift, queue, wait, delay). All 11 Compare columns matched on queue, wait, clearance time, peak hour, delay and pass/fail.
- Processing rates of 395/500, 390, 360, 385/485 and 375 are confirmed from the timed runs. The 'Counts data' sheet matches the source file, and the Gate 14 NC bins are handled as two-day averages.
- Scenario 6 (Gate 7 + early start, 5 people) passes. No other combination within six people passes at 40% sign-up. Tandem at Gates 1 and 9 passes with seven people.
- Scenario 6 with 5% more traffic passes: 1,188 ft at Gate 1 and 831 ft at Gate 9. It fails at about 5.8% more, so the memo's 'about 6%' is right.
- Lowest sign-up is 19.6% (memo says 20%), and 37.3% with 5% more traffic (memo says 38%). Early start alone passes from 46.3% (message says about 47%).
- I recalculated the workbook in LibreOffice with changed sign-up, traffic, Gate 1 lanes, Gate 7 lanes and Gate 7 rate. Queues, head counts, pass/fail and margins all moved, and the sign-up and traffic cases I compared matched my own model.
- Field check: 26.7 vehicles modeled at Gate 1 against 20 observed, with every gate within 10 vehicles.
- The memo is two pages, recommendation first, with table and chart present. Chart peaks and times match the model. Dates, names and post counts match the 6 August notes.
- I changed yellow cells on the Inputs sheet to test the status line on Compare. It did not respond.

Inspector 2:

- Rebuilt the TP-24-02 model independently in Python from the raw inputs (bin averages, pooled rates, home-area split, early-start shift, bin-by-bin queue). Every queue, wait, clear time and peak-hour arrival on Compare, in the memo table and in the message matched for scenarios 0-6, 6 at +5% and tandem at Gates 1 and 9.
- Checked the combinations within six people: at 40% sign-up only Gate 7 + early start (5 people) passes. Tandem at Gate 1 + early start fails at Gate 9 (1,465 ft), and tandem at Gate 9 + early start fails at Gate 1 (1,484 ft).
- Checked the margins: lowest sign-up is 20%, or 38% with 5% more traffic. Scenario 6 fails at about 6% extra traffic. Early start alone passes from 47%. The fallback holds at +5%. All match what was stated.
- Field check: Gate 1 is 26.7 modeled against 20 observed, and all gates are within 10 vehicles. Gate 14 bins from 0815 correctly use two days.
- Recalculated the workbook in LibreOffice with changed sign-up, traffic, lanes, rates, storage and per-column extra traffic. Queues, PASS/FAIL and Margins moved with the inputs, and the combined-change case matched my own model for scenario 6.
- Tested the 'results match the memo' line on Compare row 3. It turns for sign-up, traffic, lanes and rate changes, but not for the yellow row 25 or the yellow cells on Inputs.
- Checked the memo: two pages, recommendation first, table and chart present and consistent with the model. Dates, names, storage, head counts and the Fenwick Ave / Haskell Pike junction agree with the notes and gate map.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Inputs derived from the files. Pooled lane rates (veh/h per lane): Gate 1 single 395, tandem 500; Gate 5 390; Gate 7 360; Gate 9 single 385, tandem 485; Gate 14 375. Gate 5 drivers split 42.4% Gate 1, 43.2% Gate 9, 14.5% Gate 14; while Gate 7 is open (0600-0830) the split is 28.1% Gate 1, 31.5% Gate 7, 30.4% Gate 9, 10.0% Gate 14.
   - The work **agrees**
2. Scenario 0, today: only Gate 1 queues, longest about 27 vehicles (222 ft) at 0715. The observed daily maximums average 20, so the model is inside the 10-vehicle check. Peak-hour arrivals: Gate 1 1,507; Gate 5 1,039; Gate 9 978; Gate 14 522. The blank Gate 14 bins on 13 May are averaged over the two good days.
   - The work **agrees**
3. Scenario 1, closed with no action: fails at two gates. Gate 1 queue 368 vehicles, 3,062 ft against 1,275 ft storage, 14.0 min wait. Gate 9 queue 279 vehicles, 3,484 ft against 1,250 ft, 14.5 min wait, about 10 vehicles still queued at 0830. Gate 14 has no queue. Total delay about 725 vehicle-hours.
   - The work **agrees**
4. Scenarios 2 to 5 each fail. Tandem at Gate 1 leaves Gate 9 at 3,484 ft. Tandem at Gate 9 leaves Gate 1 at 3,062 ft. Gate 7 open: Gate 1 1,863 ft and Gate 9 1,741 ft. Early start at 40%: Gate 1 1,484 ft and Gate 9 1,465 ft. Scenarios 4 and 5 fail on storage only; their waits are under 10 min and queues clear by 0815.
   - The work **agrees**
5. Scenario 6 is Gate 7 open plus the Program Office early start, 5 extra people, within the limit of 6. Gate 1 longest queue 83 vehicles, 690 ft, 3.1 min wait. Gate 9 31 vehicles, 382 ft, 1.6 min. Gates 7 and 14 have no queue. All clear by 0800. Total delay about 77 vehicle-hours. Peak-hour arrivals: Gate 1 1,625; Gate 7 283; Gate 9 1,159; Gate 14 587.
   - The work **agrees**
6. It is the only combination that passes within the limit. Tandem at Gate 1 plus early start (4 people) fails at Gate 9, 1,465 ft. Tandem at Gate 9 plus early start (3 people) fails at Gate 1, 1,484 ft. Tandem at both gates passes but needs 7 people. Tandem at Gate 1 plus Gate 7 needs 9; tandem at Gate 9 plus Gate 7 needs 8.
   - The work **agrees**
7. With 5% more traffic at every gate, scenario 6 still passes, with little room at Gate 1: 1,188 ft of 1,275 ft and 5.4 min wait; Gate 9 is 831 ft and 3.5 min. It fails at about 6% growth.
   - The work **agrees**
8. Scenario 6 holds until early start sign-up drops just below 20% (break point 19.6%), when the Gate 1 queue passes 1,275 ft. In the other direction, the early start alone would pass with no extra people if sign-up reached about 46 to 47%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
