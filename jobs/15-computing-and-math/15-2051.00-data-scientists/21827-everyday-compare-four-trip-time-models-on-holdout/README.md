# Compare four trip-time models on holdout data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21827

> **O\*NET task:** Compare models using statistical performance metrics, such as loss functions or proportion of explained variance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Score four trip-duration models on last quarter's medical rides using pinball loss and supporting metrics, then report which one should go into the next software release. |
|:---|:---|
| Employer (invented) | Marshline Dispatch, Inc., Jacksonville, FL |
| To hand over | Word comparison report and Python script |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; GPT-6.2 Sol: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Santos <stephanie.santos@marshlinedispatch.com>  
> **To:** Kayla Robertson <kayla.robertson@marshlinedispatch.com>  
> **Date:** Monday, January 12, 2026, 8:47 AM  
> **Subject:** FW: Q4 holdout scored, four trip-time models
>
> Kayla,
>
> Chidi has scored the Q4 holdout, so the trip-time comparison is ready to run. Please compare the four models the way DS-07 sets out and tell us which one goes into release 26.1.
>
> I need two things by noon Thursday, January 15:
>
> 1. The comparison report, in Word, with the contents listed in DS-07 section 7.
> 2. The Python script that produces every number in it from Chidi's files, so Svetlana can rerun it.
>
> Theresa Hughes and Harold Bishop will decide from the first page. Theresa runs product and Harold looks after the fleets, and neither of them works with loss functions, so say what the result means for pickups and van time. Abebe freezes the release on Friday.
>
> Thanks,  
> Stephanie
>
> Stephanie Santos, Head of Data  
> Marshline Dispatch, Inc., Jacksonville, FL
>
> ---
>
> **From:** Chidi Miller <chidi.miller@marshlinedispatch.com>  
> **To:** Stephanie Santos <stephanie.santos@marshlinedispatch.com>  
> **Date:** Friday, January 9, 2026, 4:58 PM  
> **Subject:** Q4 holdout scored, four trip-time models
>
> Stephanie,
>
> The holdout is done. It covers October 1 to December 31, 8,612 trips, each scored by the current lookup table and the three challengers (linear quantile, boosted trees, Waymark). I haven't calculated any results from it.
>
> Attached:
>
> - holdout_trips_2025Q4.csv
> - holdout_predictions_2025Q4.csv
> - model_registry_trip_time.json
> - README_holdout_export.txt (column notes)
> - DS-07_Comparing_Trip-Time_Models_rev4.docx
>
> Waymark timed out on some trips, mostly on October 21 and December 9. Those predictions are blank in the file.
>
> Chidi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-07\_Comparing\_Trip-Time\_Models\_rev4.docx](inputs/DS-07_Comparing_Trip-Time_Models_rev4.docx) · Word document, 39 KB
- [README\_holdout\_export.txt](inputs/README_holdout_export.txt) · text, 1 KB
- [holdout\_predictions\_2025Q4.csv](inputs/holdout_predictions_2025Q4.csv) · CSV table, 1.1 MB
- [holdout\_trips\_2025Q4.csv](inputs/holdout_trips_2025Q4.csv) · CSV table, 516 KB
- [model\_registry\_trip\_time.json](inputs/model_registry_trip_time.json) · JSON data, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ds07\_trip\_time\_comparison.py](output/ds07_trip_time_comparison.py) · Python code, 18 KB
- [Trip-Time\_Model\_Comparison\_Release\_26.1.docx](output/Trip-Time_Model_Comparison_Release_26.1.docx) · Word document, 121 KB

Trip-Time\_Model\_Comparison\_Release\_26.1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Trip-Time_Model_Comparison_Release_26.1.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Trip-Time_Model_Comparison_Release_26.1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The comparison report and the script are ready. **Under DS-07, the linear model (tt-linq-1.0) should replace the lookup table in release 26.1.** It is the only challenger that passes all three parts of the rule.
>
> | | Lookup (today) | Linear | Boosted trees | Waymark |
> |---|---|---|---|---|
> | Mean pinball loss, minutes | 1.697 | **1.606** | 1.459 | 1.631 |
> | P90 coverage | 95.3% | **90.2%** | 89.7% | 90.4% |
> | Stretcher loss vs. lookup | – | **−3.0%** | +9.9% | +10.4% |
> | DS-07 result | – | **Pass** | Fail | Fail |
>
> **What Theresa and Harold are agreeing to**
> - **Van time:** vans are held about 3.5 minutes less per trip, or about 6 van-hours a day. That is hold time released, not proven savings.
> - **Pickups:** about 10 trips in 100 will run past their hold, up from about 5. Each one can make the next pickup late. Ten in 100 is the level DS-07 aims for; today's table is more cautious than that.
> - **Arrival estimates:** these stay about the same, so we shouldn't promise riders an improvement.
>
> **Questions you may get**
> - **Why not boosted trees?** It is the most accurate overall, but about one stretcher trip in four would run past its hold, against one in 20 today. Version 1.1 groups stretcher with wheelchair, which is the likely cause. It is the one to fix next, and it will need a new holdout quarter.
> - **Where is the linear model weakest?** Pickups between 4 and 6 PM: 21 trips in 100 run past the hold, against 17 today. DS-07 doesn't test time of day, so this doesn't change the result. Page 1 asks Harold to have schedulers watch that window.
>
> **Trips used:** 8,220 of the 8,612. I dropped 308 that were not flagged OK and 84 more with no Waymark prediction.
>
> **For Svetlana:** put Chidi's two CSV files and the registry file in one folder, then run `python ds07_trip_time_comparison.py --inputs <folder> --out <folder>`. It writes every result in the report to `report_numbers.txt` and redraws the chart. The seed is fixed at 20260112, and repeat runs gave identical output. The notes also suggest two additions to DS-07 for her to consider.
>
> The report doesn't name a preparer, so add one if you want it.
>
> Files are in output/:
> - Trip-Time_Model_Comparison_Release_26.1.docx
> - ds07_trip_time_comparison.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the script and its output matches the report. The company's rule is applied correctly and page one is clear to non-specialists. One follow-up note points to a table lacking some baselines, which doesn't affect the decision.
- **Nothing** (counts). The script reruns cleanly and its results match the report. The company's decision rule is applied correctly, and page one explains the choice plainly. The imprecise table reference in the last note affects no decision.
- **Nothing**. The script reruns cleanly and matches the report's figures. The company's rule is applied correctly, and page one gives the decision and its cost plainly. The loose table reference in the last note changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The last note says to track hold overruns by mobility type and for 4 to 6 PM against Table 1. That table covers only all trips and stretcher trips. Ambulatory and wheelchair rates appear only in the script's output, and the 4 to 6 PM rate is in page 1 text. *(missing)*

The verdict: The report picks the right model, explains the trade-off clearly for non-specialists, and its figures match a fresh run of the script. The one slip is a closing note that sends readers to a table lacking most of the baselines they would need.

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
| What it does best | Page one turns a technical model test into a clear decision, stating both the van time saved and the extra overruns it costs. | Its first page turns a technical model test into a clear decision about van holds, late pickups and stretcher riders, with the trade-off stated openly. | Page one gives non-technical deciders the right choice and its real trade-off: shorter van holds, but about twice as many overruns. |
| What holds it back | The closing advice compares weekly overruns with Table 1, which lacks the ambulatory, wheelchair and 4 to 6 PM rates needed. | The closing monitoring note points to Table 1 for wheelchair, ambulatory and late-afternoon baselines that the table does not contain. | The closing monitoring advice points to Table 1 for baselines by mobility type and late afternoon that the table mostly lacks. |
| Why this grade | It follows the company's rule exactly and picks the right model. The script reran cleanly and matched the report. It explains the trade-off in pickups and van minutes, and flags late-afternoon and stretcher risks many would miss. | It picks the right model under the company's own rule, and the script reruns cleanly and reproduces the figures. Managers get plain consequences, including more overruns. The only slip is a harmless table reference. | It follows the company's comparison rule exactly and picks the right model. The script reran cleanly and matched the report's figures. Page one explains the gains and costs in van time and pickups, with only a trivial cross-reference slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran cleanly and matched the report's figures. The recommendation follows the company's rule, and page one explains it plainly. The small gaps in a tracking note, fleet percentages and daily average would not change the decision.
- **Nothing** (counts). I reran the script and its results match the report. The recommendation follows the company's rule, and page one explains the trade-off plainly. The small gaps found would not change the decision or what anyone does.
- **Nothing**. I reran the script and its results match the report. The company's rule was applied correctly, and page one gives a clear decision with its downsides. The small gaps found would not change what anyone decides.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The last note tells staff to track late-running trips by mobility type and for 4 to 6 PM against Table 1. That table covers only all trips and stretcher trips; the ambulatory and wheelchair starting figures appear nowhere in the report. *(reasoning or advice)*
2. The report and message say the script produces every result. It never outputs the 4.3% to 7.4% improvement by fleet; someone rerunning it must work that out from the printed fleet averages. The figures themselves are correct. *(missing)*
3. Page 1 describes an average day of 105 trips, but that counts only trips kept for scoring. The full export averages about 110 a day, so the daily van-hours and extra overruns are slightly understated, and the basis is not stated. *(fact or figure)*

The verdict: The report picks the right model under the company's rule, its figures match a rerun of the script, and page 1 explains the trade-off plainly. Only small slips remain: a tracking baseline missing from Table 1, one unprinted fleet figure, and a slightly low daily trip count.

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
| What it does best | Page one turns a correct rule-based result into van time and late pickups, openly stating the cost of shorter holds. | The first page turns a correct rule-based model choice into van minutes, late-running trips and clear actions for two non-technical decision makers. | Page one turns a technical model test into a clear decision about van holds and late pickups, openly stating that overruns will double. |
| What holds it back | Small traceability gaps: the fleet improvement range is not printed by the script, and weekly tracking lacks starting figures for some groups. | The closing advice to track overruns by mobility and late afternoon points to a table that lacks most of those starting figures. | The follow-up advice points to starting figures by mobility type that the report does not fully give, so staff must look them up. |
| Why this grade | It picks the right model under the company's rule, and the script reruns cleanly and matches the report. Managers get a plain first page with honest trade-offs. The remaining slips would not affect the decision. | It picks the right model under the company's rule, and the script reruns cleanly and matches the report. Page one states the trade-off honestly in everyday terms. The remaining slips are tiny and would not affect the decision. | It picks the right model under the company's rule, and rerunning the script reproduced the figures. Managers can decide from page one, with the downsides stated plainly. The remaining slips are small and change nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted script on inputs/: it finishes cleanly, picks tt-linq-1.0, and its printed results match Tables 1-4 and the chart.
- Rebuilt the trip counts with separate code: 8,612 to 8,304 OK to 8,220 scored, 84 Waymark blanks (39 on Oct 21, 22 on Dec 9), 78 service days. All match.
- Recalculated MPL, P90 coverage, MAE, bias, average hold, median overrun and overruns over 10 minutes with my own code for all four models. All match.
- Checked the DS-07 section 6 rule. Linear passes all three parts; boosted trees (+9.9%) and Waymark (+10.4%) fail on stretcher. The decision is right.
- Checked the bootstrap code against DS-07 section 4: whole service dates resampled, trip-weighted mean, 2,000 resamples, seed fixed and reported. Correct.
- Recalculated the mobility, route-mile, month, fleet and 4-6 PM breakdowns. The figures in the report match, including band edges and the 200-trip minimum.
- Compared the registry facts quoted (training dates, stretcher/wheelchair grouping, 2024 driver survey) with the JSON. Correct.
- Viewed all four page images: nothing overlaps or is unreadable, the chart matches Table 4, and the report is within the 2-4 page limit with every section 7 item present.
- Compared the report's numbers with report\_numbers.txt: the fleet percentage changes are not in the output.

Inspector 2:

- Read DS-07 rev 4, the README, the registry and both CSVs, then recomputed trip counts (8,612 / 8,304 / 8,220), MPL, hold, overrun share and bias with separate code: all match the report.
- Ran the submitted script twice on a clean folder holding only the two CSVs and the registry: it ran without error, the outputs were identical, and its chart is byte-for-byte the one in the Word file.
- Checked the decision rule: the linear model passes all three parts. Boosted trees and Waymark fail part 3 on stretcher (+9.9%, +10.4%). The recommendation is correct under DS-07 section 6.
- Checked the day bootstrap code against DS-07 section 4 (2,000 resamples, whole dates, trip-weighted, fixed seed reported): correct, and the intervals match the report.
- Compared every figure in Tables 1 to 4, the chart labels and the text claims (fleets, 4 to 6 PM, shared rides, stretcher intervals, van-hours per day) with the script output: all agree.
- Checked the DS-07 section 7 contents, the page count (4) and all page images: everything asked for is present, and nothing is cut off or overlapping.
- Checked message.md against the report and the script output: the figures agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): nothing**. The report supports the 26.1 decision, and the script reproduces the result. Table 1 is incomplete as a monitoring reference, but the rates are recoverable from the script output and the gap does not affect model selection.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The recommendation is supported and the script reruns. The fleet percentages can be derived from its output; the monitoring reference and daily-volume approximation do not materially change the decision.
- **Muse Ember (Meta): nothing**. Recommendation, decision-rule results and all material figures are correct and reproducible; the three gaps are small, derivable or rounded away, and would not change the release choice or anyone's actions.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Trips scored: 8,612 delivered; 308 dropped for qa\_flag not OK (171 GPS\_GAP, 114 SHARED, 23 VOID) leaves 8,304; 84 more dropped because Waymark returned blanks leaves 8,220 common trips over 78 service dates. Scoring rate 100% for three models, 98.99% for Waymark.
   - The work **agrees**
2. Mean pinball loss on the 8,220 trips (P50 part / P90 part): lookup 1.697 (2.014 / 1.381); linear 1.606 (1.981 / 1.231), -5.4%; boosted trees 1.459 (1.766 / 1.153), -14.0%; Waymark 1.631 (2.034 / 1.227), -3.9%.
   - The work **agrees**
3. Supporting measures in order lookup, linear, trees, Waymark: P90 coverage 95.3%, 90.2%, 89.7%, 90.4%; MAE 4.03, 3.96, 3.53, 4.07; RMSE 6.72, 6.66, 6.22, 6.78; R2 0.643, 0.649, 0.693, 0.636; bias -0.77, -0.92, -0.82, -1.90; spread 10.5, 7.2, 6.2, 8.5 min.
   - The work **agrees**
4. MPL difference from champion with 95% date-block bootstrap interval (ends vary by about 0.003 with seed): linear -0.091 (-0.118, -0.064); trees -0.238 (-0.265, -0.210); Waymark -0.067 (-0.093, -0.041). All exclude zero, so all three pass parts 1 and 2 of the rule.
   - The work **agrees**
5. Stretcher segment (375 trips, above the 200 minimum): MPL lookup 2.046, linear 1.984 (-3.0%), trees 2.248 (+9.9%), Waymark 2.258 (+10.4%). Trees and Waymark fail part 3. No other mobility or mileage segment is worse than the champion for any challenger.
   - The work **agrees**
6. Decision under DS-07: ship tt-linq-1.0, the only challenger passing all three parts. It is not the lowest-loss model; tt-gbq-1.1 is, but fails on stretcher trips.
   - The work **agrees**
7. What it changes: mean P90 vehicle hold falls from 37.8 to 34.3 minutes (about 3.5 min per trip) while coverage moves from 95.3% to 90.2%, so about 10 in 100 trips overrun the hold instead of about 5. Rider arrival estimates barely change (MAE 4.03 to 3.96); nearly all the gain is in the P90.
   - The work **agrees**
8. Likely cause and next step: the trees group WC with STR, so stretcher P50 runs 4.8 min short and P90 coverage is only 74.1%; splitting STR out is the obvious rework. Waymark's 8.0 min stretcher add-on is too short (bias -5.3 min, coverage 80.8%).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
