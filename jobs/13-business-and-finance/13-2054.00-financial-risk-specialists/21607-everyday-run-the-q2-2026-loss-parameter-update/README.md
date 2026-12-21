# Run the Q2 2026 loss parameter update

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21607

> **O\*NET task:** Conduct statistical analyses to quantify risk, using statistical analysis software or econometric models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate default rates, loss severities and one-year loss for an equipment lender's loan book, propose parameter changes, and test whether trucking customers default more than expected. |
|:---|:---|
| Employer (invented) | Callowhill Equipment Finance Corporation, Philadelphia, PA |
| To hand over | Excel workbook (Loss\_Parameters\_2026Q2.xlsx) with summary, parameter, loss distribution and trucking test tabs |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#risk-analytics**, Tuesday 14 July 2026
>
> **Delia Cole** 9:02 AM  
> Ravi, the Q2 loss parameter run for Core Commercial is yours. Wei has moved to pricing. As of 30 June, per CR-STD-014, same workbook as Q1 rolled forward.
>
> **Delia Cole** 9:03 AM  
> Three things went on watch in Q1, so the two-quarter rule matters this time.
>
> **Selam Gibson** 9:08 AM  
> Extracts are in the folder: rating history, default events with cash flows, 30 June tape. Control totals and field notes are in the txt. The history goes back to 2021Q1, so you can tie out to Wei's Q1 PD counts before you roll.
>
> **Delia Cole** 9:14 AM  
> One addition. Austin's transportation team says trucking is being singled out. Homer wants to know whether trucking obligors really default more than their grades say, or whether it's noise. Test all five cohorts together, then the 2024 and 2025 cohorts on their own. Put it on its own tab, with the method stated. If it's real, what would it add to one-year expected loss in dollars?
>
> **Delia Cole** 9:17 AM  
> Homer will read the Summary tab and nothing else, so it has to stand alone. He needs:
> - what changes, what stays on watch, what clears
> - expected loss and the 1-in-100 loss on the approved and proposed sets, against the limit
> - the move from Q1
> - the trucking answer
>
> **Delia Cole** 9:19 AM  
> One file, Loss_Parameters_2026Q2.xlsx. I need it by noon Thursday. Donna closes the Credit Risk Committee packet that afternoon.
>
> ---
>
> *In the folder:*
> - `CR-STD-014_Loss_Parameter_Standard_v3.2.docx`
> - `Loss_Parameters_2026Q1.xlsx`
> - `rating_history_2026Q2.csv`
> - `default_events_2026Q2.xlsx`
> - `portfolio_tape_20260630.csv`
> - `extract_notes_2026Q2.txt`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-STD-014\_Loss\_Parameter\_Standard\_v3.2.docx](inputs/CR-STD-014_Loss_Parameter_Standard_v3.2.docx) · Word document, 40 KB
- [Loss\_Parameters\_2026Q1.xlsx](inputs/Loss_Parameters_2026Q1.xlsx) · Excel workbook, 22 KB
- [default\_events\_2026Q2.xlsx](inputs/default_events_2026Q2.xlsx) · Excel workbook, 105 KB
- [extract\_notes\_2026Q2.txt](inputs/extract_notes_2026Q2.txt) · text, 2 KB
- [portfolio\_tape\_20260630.csv](inputs/portfolio_tape_20260630.csv) · CSV table, 399 KB
- [rating\_history\_2026Q2.csv](inputs/rating_history_2026Q2.csv) · CSV table, 360 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Loss\_Parameters\_2026Q2.xlsx](output/Loss_Parameters_2026Q2.xlsx) · Excel workbook, 103 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Delia, the Q2 workbook is ready: `Loss_Parameters_2026Q2.xlsx`. The Q1 probability of default (PD) counts and loss given default (LGD) estimates rebuild exactly from Selam's extracts. All her control totals tie.
>
> **Parameters**
>
> | Parameter | Approved | Q2 estimate | 95% interval | Action |
> |---|---|---|---|---|
> | Grade 4 PD | 1.80% | 2.57% | 2.06% to 3.15% | Change to 2.57% |
> | Construction LGD | 44.0% | 32.0% | 24.8% to 40.4% | Change to 32.0% |
> | Grade 6 PD | 7.40% | 9.24% | 7.80% to 10.85% | New watch |
> | Grade 3 PD | 1.15% | 0.88% | 0.60% to 1.26% | Watch cleared |
>
> **Expected loss and the limit**
>
> | | Q1 | Q2 approved | Q2 proposed |
> |---|---|---|---|
> | One-year expected loss | \$5.87M | \$5.85M | \$5.80M |
> | 1-in-100 loss (limit 4.25%) | 4.04% | 4.01% | 3.95% |
>
> The two changes nearly cancel, so they should go to the Committee together. With the Grade 4 change alone, the 1-in-100 loss is 4.24%, effectively at the limit.
>
> **Trucking**
> - **It is real.** At the same grade and in the same year, trucking obligors default 1.44 times as often as the rest of the book over five cohorts (1.20 to 1.71). In the 2024 and 2025 cohorts it is 1.80 times (1.41 to 2.29).
> - **It is recent.** In the 2021 to 2023 cohorts the ratio was 1.14, which could be chance. It may not last.
> - **The cost is about \$1.3M** a year in added expected loss at the 2024 and 2025 rate, with a range of \$0.7M to \$2.1M.
> - **It would break the limit.** With that added to the proposed set, the 1-in-100 loss is 4.60%, about \$1.6M over.
> - **It also drives the grade results.** Without trucking, the approved Grade 4 and Grade 6 PDs would both be inside their intervals.
>
> **Before it goes to Donna**
> 1. Does the 4.60% need to go to the Chief Risk Officer? The standard requires same-day reporting of a result above the limit. I read that as applying to the approved and proposed sets, and both are inside. You may still want to tell them before the packet closes.
> 2. The Run Log needs Ravi's surname and your review sign-off. I dated the run 14 July. The Summary leaves out the Committee meeting date because I didn't have it.
>
> I ran 1,000,000 simulation trials instead of Q1's 100,000, because at the lower count simulation noise blurs results this close to the limit. I also added an LGD Events tab so a reviewer can recompute the LGDs.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the default rates, loss severities, expected loss and 1-in-100 loss from the source files, and they match. The Summary answers all of Homer's questions by itself. Only a surname and the reviewer's sign-off are blank.
- **Nothing** (counts). I recalculated the main results from the source files and they match. The rules were followed, the Summary stands alone and answers every question, and the trucking test is sound. Only the preparer's surname and reviewer sign-off are blank.
- **Nothing**. I recalculated the default rates, loss rates, expected loss, simulated losses and trucking comparison from the source files, and they matched. The Summary answers every question asked. Only a surname and the reviewer's sign-off are blank in the log.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be relied on: default rates, loss severities, expected loss, the 1-in-100 loss and the trucking test all held up when recalculated from the source files. The Summary answers every question asked and stands alone. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Every figure ties to the source files and last quarter's counts, and it shows that adopting the Grade 4 change alone would leave losses at the limit. | Every parameter, expected loss and tail loss I recomputed matched, and it warns that adopting the Grade 4 change alone puts the book at the limit. | Every default and loss figure rebuilds from the raw extracts, and it warns that adopting the Grade 4 change alone would sit at the limit. |
| What holds it back | The Summary tab is dense, with small text and several trucking loss figures that a senior reader must work to separate. | The Summary is dense for a reader who sees nothing else, with several trucking dollar figures and small explanatory notes to work through. | The Summary tab is dense, with several trucking loss figures and small-type notes that a senior reader must work through. |
| Why this grade | Default counts and exposures match when recomputed from the source data, the two-quarter rule is applied correctly, and the trucking question gets a sound, sized answer with honest caveats. Most professionals would check and explain less. | The figures I recomputed from the raw files match, the bank's rules are applied correctly, and the trucking question gets a clear, tested dollar answer. It also flags risks most analysts would miss, and is ready for committee. | The numbers match the source files and last quarter's run, the watch rules are applied correctly, and the trucking question gets a tested dollar answer with honest caveats. Few professionals would go this far by the deadline. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main figures from the source data and they match, including the rule-driven changes, losses against the limit and the trucking answer. The \$450 mismatch affects no decision. Only the routine name and review sign-off remain.
- **Nothing** (counts). I rebuilt the default rates, loss rates and expected loss from the source files and they match. The limit results hold in my own simulation. Every question is answered on the Summary; the \$450 slip changes nothing.
- **Nothing**. I recomputed the default rates, loss rates, expected loss and trucking ratios and they match; my simulation agrees closely. Every question is answered on the Summary tab. The \$450 gap changes nothing, and the reviewer's name and sign-off are routine.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Loss Distribution tab, the side case with trucking default rates raised 1.29 times shows expected loss of \$6,268,869. The Trucking tab's own ratio gives \$6,269,319. The \$450 gap changes no conclusion. *(fact or figure)*

The verdict: The workbook can be relied on: its default rates, loss severities, expected loss, limit test and trucking answer all hold up when rebuilt from the source files, and the Summary stands alone. The only flaw is a \$450 mismatch in one side case.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Applies the two-quarter rule correctly and answers the trucking question with a sound, stated test, a dollar cost and its effect on the limit. | It applies the two-quarter rule correctly, ties everything to the source data, and answers the trucking question with a tested, dollar-valued result. | It gets every core number right and shows that trucking's extra defaults are real, recent and large enough to breach the loss limit. |
| What holds it back | The Summary tab is dense, with small notes and several trucking figures that a senior reader must work to separate. | The Summary tab is dense for an executive, with small notes and several trucking figures he must sort through. | The Summary is dense with small tables and notes, and shows several trucking cost figures, for an executive who reads only that page. |
| Why this grade | My recount of defaults matched, and its log shows inputs and last quarter's counts tying exactly. It also warns that adopting one change alone reaches the limit and trucking would breach it. The one known slip is trivial. | The default counts, exposures and control totals I checked match the source files. It answers every question asked and warns that one change alone, or trucking losses, would reach or break the limit. The only confirmed slip is trivial. | My recalculation of default counts, loss severities and exposure matched exactly. The two-quarter rule is applied correctly, every question is answered, and it warns of limit risks most analysts would miss. The only confirmed slip is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Extract control totals recomputed from inputs: all tie (6,142 obligors; 555 events, \$90,753,451.25; 2,841 cash flows; 5,002 contracts, \$485,583,093.54).
- 2026Q1 PD counts (every grade and cohort), the 516-event count and all six Q1 LGDs rebuilt from the Q2 extracts: match the Q1 workbook as claimed.
- 2026Q2 PD counts by grade and cohort, and the grade exposures and Clopper-Pearson intervals: counts match exactly, interval formulas are right.
- Two-quarter rule applied to all 13 parameters: Grade 4 PD change, Construction LGD change, Grade 6 new watch, Grade 3 cleared. Correct.
- All 538 rows on LGD Events recomputed (discounting, floor, 24-month aging, treatment): no differences. Class LGDs and simple averages match.
- LGD bootstrap rerun with 20,000 resamples: intervals agree within resampling noise.
- Exposure by grade and class, and the D and NRD removals: match the tape to the cent (\$463,501,751.49, 4,703 contracts, 3,032 obligors).
- Expected loss on both sets, the single-change cases and the Q1 to Q2 bridge: match (\$5,846,138 approved, \$5,798,373 proposed).
- Loss simulation rerun independently with 400,000 trials for all eight cases: 99th percentiles agree within noise (approved 3.99%, proposed 3.94%, Grade 4 only 4.23%, trucking x1.80 4.59%).
- Trucking Mantel-Haenszel ratios, intervals and p-values for every cohort window: match, as do all 35 strata counts.
- Trucking checks rerun (logistic regression, trigger subset, cured left out, other classes, gap test, PDs without trucking): all quoted figures reproduce.
- Trucking exposure and added expected loss: \$133.4 million, 833 obligors, \$1.30 million (\$0.67 million to \$2.11 million) all reproduce.
- Page images for Summary, Approved, PD, LGD, part of Expected Loss, Loss Distribution, Trucking and Run Log viewed: readable, nothing cut off or overlapping. No error cells in the workbook.
- Request checklist: all required tabs, the separate Trucking tab with method, and every Summary item Delia listed are present.

Inspector 2:

- Control totals: 6,142 obligors, 555 events with \$90,753,451.25 exposure at default, 2,841 cash flows netting \$46,024,348.05, and 5,002 contracts at \$485,583,093.54. All tie.
- Q1 rebuild from the Q2 extracts: every pooled and by-cohort PD count, every LGD, the event counts and the bootstrap intervals match Wei's workbook.
- Q2 PDs: recomputed all five cohorts, the pooled counts and the Clopper-Pearson intervals. All 70 cells and all seven intervals match.
- Q2 LGDs: recomputed discounting, the 24-month rule, the floor, weighted and simple averages, and the bootstrap with seed 20260630. All six classes match to the digits shown.
- Two-quarter rule: Grade 4 PD and Construction LGD change, Grade 6 goes on new watch and Grade 3 clears. All correct under section 5.
- Exposure: removing 211 grade D and 88 non-recourse contracts leaves 4,703 contracts, 3,032 obligors and \$463,501,751.49. The grade by class table matches.
- Expected loss: \$5,846,138 on the approved set and \$5,798,373 on the proposed set both reproduce. The bridge from Q1 adds up.
- 1-in-100 loss: my own simulation (about 6 million stratified trials) gives 4.00% approved, 3.95% proposed, 4.24% with Grade 4 only and 4.60% with trucking. These agree with the workbook within simulation noise.
- Trucking test: Mantel-Haenszel ratios of 1.436, 1.797, 1.688, 1.915 and 1.139, with their intervals and p-values, all reproduce.
- Trucking side checks: the logistic odds ratios, bankruptcy and repossession only, cured defaults left out, other classes, the widening p-value and the results without trucking all reproduce.
- Trucking dollars: 833 obligors, \$133.4M of net investment and \$1.30M added expected loss reproduce. So does the 152 against 150 default comparison used to justify it.
- LGD Events tab: all 538 rows match the source on exposure, rate, class, status and default date.
- Run Log claims: open events match grade D obligors exactly, tape grades match the rating history, and there are six NR own-book obligors. All true.
- Request coverage: all required tabs are present, and the Summary answers each of Homer's four items. The page images I viewed show no unreadable or clipped content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PD by grade, five cohorts at 30 June 2021-2025 pooled (defaults/obligors, exact 95% interval): G1 4/1,204 = 0.33% (0.09-0.85); G2 15/2,107 = 0.71% (0.40-1.17); G3 30/3,391 = 0.88% (0.60-1.26); G4 88/3,430 = 2.57% (2.06-3.15); G5 108/2,369 = 4.56% (3.75-5.48); G6 134/1,450 = 9.24% (7.80-10.85); G7 120/746 = 16.09% (13.52-18.92). Total 499/14,697 = 3.40%. The same code at 31 March reproduces the Q1 counts (471/14,589).
   - The work **agrees**
2. LGD by class, EAD-weighted (events used; approximate bootstrap 95% interval, ends vary by a few tenths of a point with seed): TRK 49.3% (135; 35-62), CON 32.0% (64; 25-41), MHE 46.5% (66; 38-58), FSV 54.9% (48; 41-70), MED 47.5% (47; 40-55), MFG 29.1% (49; 19-42). 409 events used, including 3 open 24 months or more (2 MED, 1 MFG); 129 other open events excluded.
   - The work **agrees**
3. Decisions under the two-quarter rule: Grade 4 PD changes 1.80% to 2.57% and Construction LGD changes 44.0% to 32.0% (both outside in Q1 and Q2). Grade 3 PD watch clears (1.15% is now inside). Grade 6 PD goes on watch for the first time (7.40% is below the 7.80% lower bound) and keeps its approved value. Nothing else moves.
   - The work **agrees**
4. Own-book performing net investment is \$463,501,751 (4,703 contracts, 3,032 obligors) after removing 211 grade D and 88 non-recourse contracts. Expected loss is \$5,846,138 (1.26%) on the approved set and \$5,798,373 (1.25%) on the proposed set, against \$5,869,135 in Q1. Alone, the Grade 4 change adds about \$374,000 and the Construction change takes off about \$392,000; applied together the net is -\$47,765.
   - The work **agrees**
5. 1-in-100 loss by simulation is about \$18.6M (4.0%) approved and \$18.4M (3.97%) proposed, with sampling error of roughly \$0.1M. Both are inside the 4.25% limit; proposed headroom is about 0.28 points or \$1.3M. Q1 was \$18.7M (4.04%). The 99.9th percentile is about \$26.7M approved and \$26.1M proposed.
   - The work **agrees**
6. Trucking, five cohorts: 169 defaults on 4,095 obligor-years (4.13%) against 132 expected at pooled grade PDs, ratio 1.28. Grade-adjusted odds ratio is about 1.48 (95% 1.22-1.80), p below 0.001. The effect is real.
   - The work **agrees**
7. Trucking, 2024 and 2025 cohorts: 95 defaults on 1,652 (5.75%), grade-adjusted odds ratio about 1.93 (95% 1.47-2.54), p below 0.001. The first three cohorts alone show about 1.15 (0.87-1.52), not significant, so the excess is recent.
   - The work **agrees**
8. Dollar effect: trucking expected loss on the proposed set is about \$1.58M by contract class. Scaling by 1.28 adds about \$0.45M; scaling by the recent ratio of 1.49 adds about \$0.77M. Using non-trucking default rates as the base gives higher figures (about \$0.68M and \$1.26M). Any of these is sound if the base is stated. It is not part of the proposed set.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
