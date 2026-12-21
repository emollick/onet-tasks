# Simulate a six-desk pipeline control room

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › demanding assignment for O\*NET task 16382

> **O\*NET task:** Perform statistical analyses, such as social network pattern analysis, network modeling, discrete event simulation, agent-based modeling, statistical natural language processing, computational sociology, mathematical optimization, or systems dynamics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Simulate controller workload to test a draft six-desk split of pipeline segments, find a split that passes, and say what happens at cutover. |
|:---|:---|
| Employer (invented) | Olmos Creek Pipeline Partners, L.P., San Antonio, TX |
| To hand over | Rerunnable simulation model, Excel results workbook and two-page Word note |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 45) |
| Left for a person after the AI | **50 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 50 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 46 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Warren, Human Factors and Control Room Design  
> **Date:** Tuesday, June 9, 2026, 7:52 AM  
> **Subject:** FW: Does Brittany's six-desk split work?
>
> Morning! Stephanie's note is below. Sorry to just lob this at you, I'm at Three Rivers until Friday and the signal is hopeless, so please run with it and don't wait for me.
>
> What I'd like by Wednesday the 17th:
>
> 1. A simulation of the desks that Wayne can rerun without you. A Python script is fine, or whatever you like working in.
> 2. An Excel workbook with the numbers: what went into the model, and what came out by desk and by shift for Brittany's split and whatever you end up recommending.
> 3. A Word note to Stephanie, two pages at most. She's taking it in to Rebecca on the 18th, so it has to stand on its own.
>
> The workload tests are in Section 6 of the CRM plan. Oh, and Karen would like the alarm-rate comparison in 6.6 done for the split you recommend. Last year's assessment is in the folder too in case it's useful. Wayne pulled the logs yesterday and left notes.
>
> Thank you!! Coffee's on me.
>
> Rachel
>
> ---
>
> **From:** Stephanie Reid, Director, Control Center Operations  
> **To:** Rachel Warren  
> **Cc:** Brittany Palmer, Karen Turner  
> **Date:** Monday, June 8, 2026, 5:16 PM  
> **Subject:** Does Brittany's six-desk split work?
>
> Hi Rachel,
>
> As you know, Nueces Bend comes over to us on September 1. That's five more segments on top of our fifteen. I have the furniture, the screens and a crew for one more desk, Desk 6, and that's it.
>
> Brittany has roughed out who takes what (last tab of the segments workbook). I like it. It only needs two training sets and nobody averages more than 40% busy. But I don't want to find out in September that it was wrong, so could your group test it properly before I commit?
>
> What I need to know:
>
> - Does Brittany's split pass, yes or no, and if not, where does it fall down?
> - If it doesn't pass, is there a six-desk split that does? Which segments go where, what has to be trained, and in what order?
> - What exactly happens on the morning of September 1?
> - Or do I have to ask Rebecca for a seventh desk?
>
> One recommendation please, not a menu. Karen's and Nick's emails about training and the transition deal are in the folder.
>
> Thanks so much,  
> Stephanie
>
> Stephanie Reid  
> Olmos Creek Pipeline Partners, L.P., San Antonio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025\_console\_workload\_assessment.pdf](inputs/2025_console_workload_assessment.pdf) · PDF, 3 KB
- [CRM\_Plan\_Section6\_Workload\_Rev4.docx](inputs/CRM_Plan_Section6_Workload_Rev4.docx) · Word document, 40 KB
- [Data\_notes\_Li.txt](inputs/Data_notes_Li.txt) · text, 1 KB
- [Handling\_time\_study\_May2026.xlsx](inputs/Handling_time_study_May2026.xlsx) · Excel workbook, 39 KB
- [NuecesBend\_alarm\_journal.csv](inputs/NuecesBend_alarm_journal.csv) · CSV table, 1.6 MB
- [NuecesBend\_operator\_journal.csv](inputs/NuecesBend_operator_journal.csv) · CSV table, 109 KB
- [Nueces\_Bend\_transition\_Peters\_5Jun.eml](inputs/Nueces_Bend_transition_Peters_5Jun.eml) · email, 2 KB
- [OCP\_alarm\_log\_16Feb-27Apr2026.csv](inputs/OCP_alarm_log_16Feb-27Apr2026.csv) · CSV table, 1.4 MB
- [OCP\_operations\_log.csv](inputs/OCP_operations_log.csv) · CSV table, 577 KB
- [Segments\_and\_desks.xlsx](inputs/Segments_and_desks.xlsx) · Excel workbook, 9 KB
- [Training\_sets\_Turner\_3Jun.eml](inputs/Training_sets_Turner_3Jun.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [desk\_splits.csv](output/desk_splits.csv) · CSV table, 2 KB
- [Desk\_workload\_results.xlsx](output/Desk_workload_results.xlsx) · Excel workbook, 63 KB
- [desk\_workload\_sim.py](output/desk_workload_sim.py) · Python code, 32 KB
- [Note\_to\_Stephanie\_six\_desk\_split.docx](output/Note_to_Stephanie_six_desk_split.docx) · Word document, 39 KB

Note\_to\_Stephanie\_six\_desk\_split.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Stephanie_six_desk_split.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Stephanie_six_desk_split.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel, the simulation, the workbook and Stephanie's two-page note are done. Brittany's split doesn't pass, but another six-desk split does, so Stephanie doesn't need a seventh desk.
>
> **Where Brittany's split fails:** Desks 3 and 4.
> - **Test B, both shifts:** only about 93% of P1 upsets start within 3 minutes, and the limit is 95%. Each desk pairs two segments fed from the same substation, so their P1 upsets arrive together about twice a week.
> - **Test A, nights:** 7.6% and 9.7% of hours are over 42 busy minutes, and the limit is 7.0%.
>
> **What I recommend:**
>
> | Desk | From 1 September | Training order |
> |---|---|---|
> | 1 | OC-01, OC-02, OC-03 | none |
> | 2 | OC-04, OC-05, then NB-4 from 13 October | NB-4, fourth |
> | 3 | OC-06, OC-07, OC-08, OC-09 | OC-06, third |
> | 4 | OC-10, OC-11, OC-12, OC-13 | OC-13, first |
> | 5 | OC-14, OC-15, NB-5 | NB-5, second |
> | 6 | NB-1, NB-2, NB-3 | none |
>
> This needs four training sets, and only three fit before 1 September. The seller therefore keeps NB-4 through October for \$77,000, with written notice due by 31 July. No split that takes all five Nueces Bend segments on 1 September passes with three sets or fewer.
>
> **Before it goes to Stephanie:**
> - **The margin is thin.** The split fails if tasks take about 7% longer than we timed, or if Nueces Bend tasks take about 12% longer than ours. The model does match the 40 watched shifts closely.
> - **Day and night handling times are separate.** The May study says nights are no slower, but task by task they run about 30% longer. Brittany and Wayne may ask about this.
> - **Nueces Bend phone calls are assumed.** We had no records, so I used our own call volumes. The split still passes at twice that volume.
> - **Karen's alarm comparison (6.6):** average rates are manageable, but Desks 2, 5 and 6 go over the 1% flood benchmark. I quoted the ISA-18.2 and API RP 1167 figures from memory, so she should check them against the current editions.
> - **Nick needs to settle one thing.** His email doesn't say how NB-4 passes from the Corpus Christi room to Houston on 1 September.
>
> Wayne can rerun the simulation by editing `desk_splits.csv` and running the script. It takes about a minute, and the instructions are at the top of the script.
>
> Files are in output/:
> - Note_to_Stephanie_six_desk_split.docx
> - Desk_workload_results.xlsx
> - desk_workload_sim.py
> - desk_splits.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 3 |
| Without it | 70 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The answer, plan, costs and dates hold up, and the model reruns cleanly for six desks. The note already warns that late training could cost another \$38,500. The remaining slips would not change any decision.
- **Nothing** (the middle answer). It answers every question, the recommended split passes both tests, and the simulation reruns cleanly. The note already warns that late training costs another \$38,500. The remaining faults would not change the decision on the 18th.
- **30 minutes**. The recommendation, figures and costs hold up, and the script reproduces them. But the note makes one training delay sound harmless when it is not, and the script crashes on layouts Wayne may try alone.
  - In the note, say that if Desk 3's OC-06 training runs late, NB-4 cannot move to Desk 2, risking another \$38,500 and the 30 November cutoff. (10 minutes)
  - Fix the simulation script so it finishes and saves results when a split has a seventh desk or an empty desk, then test both cases. (20 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Say in the note and the workbook's training sheet that NB-4 cannot move until OC-06 leaves Desk 2, giving the 11.2% failure, extra \$38,500 and 30 November cutoff. (25 minutes)
  - Change the script to accept a new desk with no crew record and skip empty desks throughout, then test both cases and confirm existing results are unchanged. (40 minutes)
- **70 minutes** (counts)
  - Say in the note and workbook that NB-4 cannot move until Desk 3 learns OC-06, giving the 11.2% failure, extra \$38,500 and 30 November cutoff, keeping the note within two pages. (35 minutes)
  - Change the script to accept desks with no crew record and desks with no segments, then run both cases and the original splits to confirm results save and existing figures hold. (35 minutes)
- **75 minutes**
  - Say in the note and workbook that late OC-06 training blocks NB-4's move, since Desk 2 would fail at 11.2%, risking \$38,500 more and the 30 November cutoff. (30 minutes)
  - Make the script accept a new desk with no training record and a desk with no segments, then test both cases and confirm the existing results are unchanged. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note says that if Desk 3's training on OC-06 runs late, every desk still passes. It omits that NB-4 then cannot move to Desk 2, which would fail at 11.2% against 7.0%. That risks another \$38,500 and the 30 November cutoff. *(reasoning or advice)*
2. The script claims to test any assignment of segments, but it crashes and saves nothing if a split includes a seventh desk or a desk left empty. Wayne is meant to rerun it alone, and a seventh desk is one of Stephanie's questions. *(does not work)*

Slips that would do no harm:

1. In the training sheet, the row for a late second set is labelled 'OC-13 to Desk 4 only, or none' but shows figures only for 'none'. With OC-13 moved, the worst results are 5.16% and 98.18%, which still pass. *(fact or figure)*
2. The alarm sheet says the company's own alarms arrive at 2.3 to an upset. The workbook's counts give 2.35, which rounds to 2.4. The comparison with Nueces Bend does not change. *(fact or figure)*

The verdict: The work correctly shows the draft split fails and gives a sound six-desk plan, with costs and dates that hold up. It plays down what a late third training set would do, and its script crashes if someone tries a seventh desk.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds that shared substations and slower nights sink the draft, then gives one tested, costed split that fits the training and seller deadlines. | It finds that shared power supplies cause simultaneous emergencies, then gives one tested, costed and dated six-desk plan that passes every workload test. | It finds why the draft fails, shared power trips and slower nights, and gives one tested, costed split with training order and dates. |
| What holds it back | The late-training fallback omits that NB-4 then cannot move to Desk 2, and the script crashes when a seventh desk is entered. | It says late Desk 3 training is harmless, without warning that this blocks NB-4's move, and the script crashes on a seventh desk. | It says late OC-06 training is harmless, without warning that this blocks NB-4's move and could cost another month. |
| Why this grade | It answers every question correctly with one costed recommendation, and its model matches observed shifts. Most professionals would miss a data trap or the staged handover. The two real mistakes affect fallback cases, not the main advice. | It catches traps most would miss, including time zones, slower nights and linked power failures. My rerun gave matching results. The missed training knock-on and the script crash are real, but they do not change the recommendation. | It answers all of Stephanie's questions correctly in two pages and catches data traps many would miss. The script reran cleanly in seconds. The late-training gap and seven-desk crash are real but don't change the recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question with one clear recommendation, a costed plan and a simulation that reran correctly and gave near-identical results. The known faults affect unlikely cases or side remarks, and none changes what Stephanie should decide.
- **Nothing** (the middle answer). It answers every question asked, and its recommended plan passes the company's tests. The script reran cleanly and matched the reported figures. The known faults are minor and would not change the decision, cost or dates.
- **Nothing**. The note answers all of Stephanie's questions with one sound, costed recommendation, and the figures hold up when the script is rerun. The known faults are small side cases that change no decision, date or cost.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Add to the note's training step and late-training warning, and the workbook's training sheet, that NB-4 cannot join Desk 2 until OC-06 leaves, possibly costing another \$38,500. (15 minutes)
  - Change the script so a new desk counts as needing all its training and an empty desk as having no work, then test both cases with every run option. (30 minutes)
- **50 minutes** (counts)
  - Add to the note and the workbook's training steps that NB-4 must wait until OC-06 has moved to Desk 3, with the failing night figure and the possible extra \$38,500. (20 minutes)
  - Change the script to accept a desk with no existing crew record and a desk with no segments, then test both cases and confirm the results workbook is written. (30 minutes)
- **60 minutes**
  - Run the late-training case, then state in the note and workbook that NB-4 cannot join Desk 2 until OC-06 leaves, with the possible extra \$38,500, keeping to two pages. (30 minutes)
  - Change the script to accept a desk with no existing crew record and a desk with no segments, then test both cases and confirm the results workbook is written. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says that if the third training set runs late, OC-06 stays on Desk 2 and every desk still passes. It omits that NB-4 then cannot move there in October: Desk 2 would fail on nights (11.0% against 7.0%), risking another \$38,500 month. *(reasoning or advice)*
2. The script is said to test any assignment of segments to desks, but it crashes if a split includes a seventh desk or an empty desk. No results workbook is written, so Wayne would lose the results for every split in the file. *(does not work)*

Slips that would do no harm:

1. The script's overall PASS ignores segments left off every desk. A split that omits one of the company's own lines, which the seller cannot hold, still shows PASS, though the missing segment is listed beside it. It should fail. *(does not work)*
2. The data-checks sheet says that without the time-zone conversion, Nueces Bend night work would have been counted mostly as day work. Only about 43% would have been. The conversion was done correctly, so no result changes. *(fact or figure)*
3. The alarm sheet says the company's own segments average 2.3 alarms per upset. Its own counts give 2.35, which rounds to 2.4. Nothing depends on it. *(fact or figure)*

The verdict: The analysis is sound: it correctly rejects the draft and gives a six-desk split that passes, with costs, dates and limits clearly stated. Its weak points are an unmentioned knock-on if the third training set is late, and a script that crashes on a seventh desk.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves the draft fails, explains why, and gives one tested six-desk split with training order, cost and dates. | It finds why the draft really fails, shared substations and slower nights, and gives one tested, costed split that passes. | It shows why the draft fails, shared substations and longer night tasks, and gives one tested six-desk plan with dates, costs and training order. |
| What holds it back | The note says late third-set training is harmless, without warning that NB-4 then cannot move in October and may cost another \$38,500. | The note says late third training is harmless, omitting that NB-4 then cannot move in October; the script also crashes on seven-desk or empty-desk splits. | The note's fallback for late third-set training omits that NB-4 then cannot move to Desk 2 in October, risking another \$38,500. |
| Why this grade | Every question gets a clear, correct answer backed by a simulation that reruns and matches watched shifts. It caught data traps many would miss. The late-training omission and the script crash on unusual splits are fixable and leave the recommendation standing. | Every question gets a clear, correct answer backed by a model that reruns and matches watched shifts. It avoids data traps many professionals would miss. The fallback omission and script crash are real but easily fixed. | It answers every question with one sound, affordable plan and catches data traps many professionals would miss. The script reran cleanly on the supplied splits. The fallback gap and the crash on unusual splits are real but fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran desk\_workload\_sim.py (200 runs, seed 2026): every desk/shift Test A and Test B figure in the note and workbook reproduced; run took 27 s
- Reran --search: 25,978 splits with three sets or fewer and none pass; 33 four-set splits pass; counts by seller-held segment match the workbook
- Reran the study-size check: recommended split passes 196 of 200, draft 0 of 200, as stated
- Reran the +7% handling time case: Desk 3 days goes to 7.16% (fail). Nueces Bend +12%: Desk 6 nights goes to 7.15% (fail). Both as stated
- Rebuilt upsets separately from the raw logs (UTC conversion, Table 6-2 priorities, maintenance removed, 5-minute gap): 9,408 and 4,039 upsets, matching
- Counted P1 upsets on paired segments within 3 minutes: the seven same-substation pairs give 17 to 22 each, every other pair 3 at most, matching
- Reproduced Brittany's average busy column (31.6, 30.6, 38.5, 38.5, 29.0, 27.2) to within 0.1 point
- Recounted alarm floods for Desks 2, 5 and 6: 1.75%, 1.68%, 3.69%. Removing repeats within 60 s brings all three under 1%, so the stated cause holds
- Checked the leak-model, HVL, five-segment and training-set rules, the \$77,000, and all dates against the plan and the emails: correct
- Compared the 40 watched shifts with the model: day 221 and 221, night 213 and 212, as stated
- Ran the script with a seven-desk split: it crashes with KeyError: 7
- Ran the script with OC-06 left off every desk: it reports PASS
- Ran Desk 2 holding OC-04, OC-05, OC-06 and NB-4 (third training set late): nights fail Test A at 11.0%
- Looked at both note pages and the workbook page images: note is two pages, nothing cut off or overlapping

Inspector 2:

- Reran desk\_workload\_sim.py on the supplied inputs (200 runs, seed 2026): every Test A, Test B and average-busy figure in the note and workbook reproduced.
- Reran --search: the same counts came out. 25,978 full-takeover splits with three sets or fewer, none pass, closest 1.158 of the limit; 33 four-set splits pass.
- Reran --sensitivity and the time-study resampling: fails at +7% on all tasks, fails at +12% on Nueces Bend tasks, 196 of 200 passes. All reproduced.
- Checked the data handling: UTC conversion, Table 6-2 priorities, maintenance alarms, five-minute upsets, the 24-25 March outage (1,634 scored hours) and day/night standard times. All correct.
- Recounted P1 coincidences between all segment pairs: 17 to 22 for the seven shared-substation pairs, 3 at most for any other pair. Matches the workbook.
- Recomputed Brittany's average-busy column (31.6, 30.6, 38.5, 38.5, 29.0, 27.2): the claim that it can be reproduced holds.
- Checked the rules and terms: HVL endorsement, leak-model pairs, five-segment limit, three sets by 28 August, \$38,500 x 2 = \$77,000, 31 July notice. All right.
- Read the page images of the note (two pages) and most of the workbook: legible, with no overlaps.
- Ran the script on a seven-desk split and on a split with an empty desk: both crash.
- Tested Desk 2 holding OC-04, OC-05, OC-06 and NB-4 (the case if OC-06 training is late): fails Test A on nights at about 11%.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Each desk is one server. Upsets are alarms on one segment with gaps under five minutes, classed by the highest priority. Events are replayed at their logged times; handling times are drawn from the study by task and shift (roughly lognormal, coefficient of variation about 0.45); rounds are 2 minutes per segment per hour; handover is 15 minutes at 05:45 and 17:45. Test A does not depend on the order in which tasks are taken, and Test B depends only on P1 upsets queuing behind other P1 upsets, so honest models agree closely. HANDLING TIMES, minutes, day then night: P1 8.6, 11.2; P2 5.0, 6.5; P3 2.4, 3.1; BATCH 7.4, 9.5; PUMP 4.0, 5.2; CALL 2.6, 3.4. Night factor about 1.29, 95% range 1.22 to 1.38. DRAFT SPLIT, Test A day/night then Test B day/night: D1 1.1%/2.4%, 99.9%/99.8%. D2 1.4%/1.9%, 99.4%/99.3%. D3 3.3%/7.6%, 93.2%/92.9%. D4 3.7%/9.6%, 92.8%/92.7%. D5 0.7%/1.5%, 99.8%/99.8%. D6 0.5%/4.4%, 99.8%/99.1%. Average busy runs from 27% to 43%, which is why averages look harmless. Leaving all five Nueces Bend segments on Desk 6 gives about 42% of night hours over 42 minutes. THREE SETS OR FEWER: none passes. Best three-set split is about 8.4% on the worst desk (95% range about 6.8% to 10.2%). In outline: with either NB-4 or NB-5 still on Desk 6 it is over the limit at night, so both leave; every desk that takes one must give up one of its own, either for load or because of a shared substation. That makes four sets. EXAMPLE OF A FULL ANSWER. D1 OC-01, 02, 03. D2 OC-04, 05, NB-4. D3 OC-06, 07, 08, 09. D4 OC-10, 11, 12, 15. D5 OC-13, 14, NB-5. D6 NB-1, 2, 3. Sets: NB-4 to D2, OC-06 to D3, OC-15 to D4, NB-5 to D5. Test A day/night: D1 1.1%/2.4%, D2 0.9%/3.5%, D3 5.0%/5.3%, D4 2.9%/3.9%, D5 0.9%/4.1%, D6 0.5%/4.4%. Test B lowest 97.3% (D5 night), next 97.7% (D3 day). Upper end of the 95% range on the worst desk is about 6.4%. First three sets by August 28: OC-06, OC-15 and NB-4. NB-5 stays with the seller September 1 to October 9, then goes to Desk 5. Equally good: hold NB-4 and bring NB-5 over first. Interim worst desk 5.2%. Cost \$77,000; notice by July 31. Training order has to be fixed by June 26. No seventh desk. ALL 31 FOUR-SET SPLITS THAT PASS, with the worst desk's Test A figure (moves are from today's desks, with NB-1 to NB-5 starting on Desk 6; anything not named stays put): NB-4 to D2, OC-06 to D3, OC-15 to D4, NB-5 to D5 (5.2%); NB-4 to D2, OC-06 to D3, OC-14 to D4, NB-5 to D5 (5.2%); NB-4 to D2, OC-06 to D3, OC-13 to D4, NB-5 to D5 (5.2%); NB-5 to D1, NB-4 to D2, OC-06 to D3, OC-02 to D4 (5.2%); NB-5 to D1, NB-4 to D2, OC-06 to D3, OC-01 to D4 (5.2%); NB-5 to D1, NB-4 to D2, OC-06 to D3, OC-01 to D5 (5.3%); NB-5 to D1, NB-4 to D2, OC-06 to D3, OC-02 to D5 (5.5%); OC-15 to D1, NB-4 to D2, OC-06 to D3, NB-5 to D5 (5.8%); OC-15 to D1, OC-10 to D2, NB-4 to D4, NB-5 to D5 (6.1%); OC-10 to D2, OC-15 to D3, NB-4 to D4, NB-5 to D5 (6.1%); OC-10 to D2, OC-14 to D3, NB-4 to D4, NB-5 to D5 (6.1%); OC-10 to D2, OC-13 to D3, NB-4 to D4, NB-5 to D5 (6.1%); OC-10 to D2, NB-5 to D3, NB-4 to D4, OC-08 to D5 (6.1%); NB-5 to D1, OC-10 to D2, OC-03 to D3, NB-4 to D4 (6.1%); NB-5 to D1, OC-10 to D2, OC-02 to D3, NB-4 to D4 (6.1%); NB-5 to D1, OC-10 to D2, NB-4 to D4, OC-02 to D5 (6.1%); NB-5 to D1, OC-10 to D2, OC-01 to D3, NB-4 to D4 (6.1%); NB-5 to D1, OC-10 to D2, NB-4 to D4, OC-01 to D5 (6.1%); NB-5 to D1, NB-4 to D2, OC-06 to D3, OC-03 to D4 (6.2%); OC-08 to D1, OC-10 to D2, NB-5 to D3, NB-4 to D4 (6.8%); OC-15 to D1, NB-4 to D2, OC-06 to D4, NB-5 to D5 (6.8%); NB-4 to D2, OC-15 to D3, OC-06 to D4, NB-5 to D5 (6.8%); NB-4 to D2, OC-14 to D3, OC-06 to D4, NB-5 to D5 (6.8%); NB-4 to D2, OC-13 to D3, OC-06 to D4, NB-5 to D5 (6.8%); OC-08 to D1, NB-4 to D2, NB-5 to D3, OC-06 to D4 (6.8%); NB-4 to D2, NB-5 to D3, OC-06 to D4, OC-08 to D5 (6.8%); NB-5 to D1, NB-4 to D2, OC-03 to D3, OC-06 to D4 (6.8%); NB-5 to D1, NB-4 to D2, OC-02 to D3, OC-06 to D4 (6.8%); NB-5 to D1, NB-4 to D2, OC-06 to D4, OC-02 to D5 (6.8%); NB-5 to D1, NB-4 to D2, OC-01 to D3, OC-06 to D4 (6.8%); NB-5 to D1, NB-4 to D2, OC-06 to D4, OC-01 to D5 (6.8%). Random variation can push those near 6.8% just over the limit in an honest model. Credit a split the worker shows at or under 7.0%, but c10 rewards margin. Splits with five or more sets also exist that pass; they cost more training and earn half of c5. ALARM RATES, alarms a day, average per 10 minutes, share of periods with more than 10, for the example split: D1 75, 0.5, 0.0%. D2 152, 1.05, 1.8%. D3 89, 0.6, 0.1%. D4 78, 0.5, 0.0%. D5 145, 1.0, 1.7%. D6 209, 1.45, 3.7%. Per segment a day: NB-1 55, NB-2 81, NB-3 72, NB-4 111, NB-5 103; our own 16 to 31. Some sources also give 144 and 288 a day for the 1 and 2 per 10 minutes levels; accept either. SENSITIVITY. At a night factor of 1.22 the best three-set split is 6.8%, just passing, and the example split is 4.9%. At 1.38 the example split is 6.7%, still passing, and the best three-set split is 10.8%. With half as many Nueces Bend calls again, the example split is 5.8%. Using average times with no spread understates Test A and lets 15 three-set splits pass, which is an error. LIMITS WORTH STATING, though not required: ten spring weeks say nothing about summer storms or hurricane season, night times were measured on our crews and not on the Nueces Bend crew, and busy time is not the whole of mental workload. A re-check after cutover is sensible.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared power. The alarm log shows P1 upsets within two minutes of each other on segments fed from the same substation; the supply column in Segments\_and\_desks.xlsx explains it. Groups: NB-1, NB-5, OC-08; NB-2, OC-03, OC-13; NB-4, OC-10. The draft puts two such pairs on single desks. The 2025 method draws each segment independently, so it hides this: run that way, the draft passes with a worst desk of about 4.4% on Test A and 96.5% on Test B. A professional replays the real log or models shared events.
- Night handling times. The study's Summary sheet says nights are no slower (4.95 minutes against 5.32 on days) and gives one standard time. The raw observations show every task type about 30% slower at night; the night sample simply has more short tasks. With the single standard time, over 100 three-set splits and a few two-set splits appear to pass. The shift-observation sheet exposes the error: that model reads too high on days and too low on nights.
- Training against cutover. The workload tests need four sets, Turner's email allows three by August 28, and Peters's email lets the seller keep single Nueces Bend segments until November 30. Neither email mentions the other. The fourth set must be a Nueces Bend segment. If a move of one of our own segments is left until last instead, a desk is at 9% to 13% of night hours.
- Missing calls. Nueces Bend controllers do not key in phone calls (Data\_notes\_Li.txt, and no CALL rows in the journal). Left out, Nueces Bend desks look lighter and seven three-set splits slip under the limit. A professional estimates them from our own segments and says so.
- Near ties. 31 four-set splits pass, from 5.2% to 6.9% on the worst desk. Day-to-day variation is worth about plus or minus 1 to 1.5 points, so the order within the leading group means little, and a split at 6.9% is not a safe pass.
- Alarm counts. Nueces Bend raises three to five times as many alarms per segment as our lines. The workload tests count upsets and so do not show it. The published benchmarks, which are not in the files, do.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Says the draft split fails and names the desks, shift and tests that fail | Clear 'no'. Desks 3 and 4 both fail. Test B (critical response) fails on both shifts: about 93% on each desk against the 95% minimum (accept 91 to 94.5). Test A (hours over 42 minutes) fails at night: Desk 3 about 7.6% (accept 6.8 to 9), Desk 4 about 9.6% (accept 8 to 11.5), limit 7.0%. The other four desks pass. |
| c2 | 8 | Explains the critical-response failure by segments that trip together on a shared electric supply | Shows that P1 upsets on certain segments start within a minute or two of each other far more often than chance, and ties this to the same substation in the segments list: NB-5 with OC-08 (Choke Canyon) on Desk 3 and NB-4 with OC-10 (Fashing Road) on Desk 4. The model keeps this timing, by replaying the log or by drawing shared events, and does not give each segment its own independent random arrivals. |
| c3 | 12 | Finds that night handling is about 30% slower task for task, and models it | Rejects the study's conclusion that nights are no slower. Compares like task with like and finds night times about 1.3 times day times (accept 1.2 to 1.4) for every task type; explains that the night sample is mostly short P3 upsets and calls. Uses separate day and night times in the model. |
| c4 | 6 | Establishes that no split needing three or fewer training sets passes both tests | States it and backs it with a systematic search of allowed splits (leak-model pairs, HVL desks, five-segment limit). The best three-set split still leaves a desk at about 8% to 9% of night hours, over the 7.0% limit. It also counts as full if the answer adds that some three-set splits would pass were the night slowdown at the low end of its range. |
| c5 | 11 | Recommends one six-desk split that obeys the desk rules and truly passes | One split, four training sets, matching an entry in the list of 31 in 'answers'. In every one, NB-4 and NB-5 both leave Desk 6 and each receiving desk gives up one of its own segments. Figures by desk and shift are shown and fall within about 1.5 points of the key on Test A and Test B. |
| c6 | 10 | Resolves the gap between four sets needed and three possible by September 1 | Finishes three sets by August 28, including both moves of our own segments. Leaves one Nueces Bend segment (NB-4 or NB-5, whichever belongs to the fourth set) with the seller under the transition services until the fourth set finishes on October 9, before the November 30 end date. Says who controls what on the morning of September 1. Does not waive the workload tests or the training rule, and says a seventh desk is not needed and could not arrive before 2027. |
| c7 | 5 | Checks the September interim arrangement and gives its cost and notice date | Runs or otherwise shows that the September 1 to October 9 arrangement passes both tests on all desks. Gives the charge as \$77,000 (two part months at \$38,500) and written notice by July 31. |
| c8 | 6 | Notices Nueces Bend phone calls are missing and adds an estimate for them | States that the Nueces Bend journal has no calls and adds them from our own segments' rate, about 5 calls per segment per day (accept 4 to 6), with the assumption stated openly. Leaving them out would let some three-set splits appear to pass. |
| c9 | 7 | Checks the model against the 40 observed shifts, days and nights separately | Compares modeled with observed busy time for the same desks and dates or for the same desks and shifts. Observed averages are 30.7% on days and 29.6% on nights; a right model is within about 1.5 points on each. Uses the result, for example to show that a single standard time reads about 2 points too high on days and 2 too low at night. |
| c10 | 7 | Gives honest uncertainty and picks a split with room to spare | Ranges reflect variation between days in the log (for example resampling whole days), not only repeated random runs. Tests how the answer moves with the night slowdown. Uses this to prefer a split with margin (worst desk about 5% to 6%) over one that scrapes under at 6.8% or 6.9%, or says that the top few splits cannot be told apart. |
| c11 | 7 | Compares alarm rates with the correct published benchmarks and draws the right conclusion | Counts individual alarms and uses the ISA-18.2 figures: about 150 a day (1 per 10 minutes) acceptable, about 300 a day (2 per 10 minutes) the most manageable, flood above 10 in 10 minutes, under 1% of time in flood. Desk 6 with NB-1, NB-2 and NB-3: about 209 a day, 1.45 per 10 minutes, 3.7% of periods in flood. Every desk holding a Nueces Bend segment is over 1%; desks with only our segments are far below. Concludes that Nueces Bend alarm clean-up should not wait until 2027. |
| c12 | 4 | Prepares the logs correctly before modeling | All four: seller times converted from UTC, including the March 8 clock change; Nueces Bend priority taken from alarm type, not the seller's severity; maintenance alarms removed; March 24 and 25 left out, not counted as quiet. About 13,400 upsets from about 51,800 alarms (accept within 3%). |
| c13 | 4 | The note lets a director decide without opening anything else | Opens with the answer (draft fails, this split instead, no seventh desk). Shows who holds which segment on September 1 and after October 9. Names the decisions needed and their dates. Plain words, two pages or fewer, no method before the answer. |
| c14 | 4 | The model reruns from the supplied files and reproduces the workbook | Runs start to finish from the supplied logs with fixed random seeds and short instructions. The desk split can be changed in one obvious place. Output matches the workbook. |

Fatal mistakes:

- Tells the director that the draft split passes or can go ahead as drawn.
- Recommends a split that breaks a fixed rule: separates OC-04/OC-05, OC-11/OC-12 or NB-2/NB-3, puts an HVL segment (OC-04, OC-05, OC-10, NB-4) on Desk 1, 3 or 5, or has a crew control a segment it is not trained on.
- No simulation was run: the figures come only from averages or are not backed by any model.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
