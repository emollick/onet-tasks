# Analyze coated-plate stack durability data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 16419

> **O\*NET task:** Analyze fuel cell or related test data, using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze 1,000-hour fuel cell stack test data to decide whether two new plate coatings hold up as well as the current production coating. |
|:---|:---|
| Employer (invented) | Gravois Surface Technologies, St. Louis, MO |
| To hand over | Excel results workbook, two PNG plots and a rerunnable analysis script |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **45 minutes**, so 93.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 40 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Padilla <rpadilla@gravoissurface.com>  
> **To:** Mason Simpson <msimpson@gravoissurface.com>  
> **Date:** Tuesday, February 10, 2026, 11:52 AM  
> **Subject:** FW: GS-220 / GS-225 durability numbers for Thursday
>
> Mason,
>
> Between meetings, so quick. See Dennis below. All three rainbow stacks are done and the data is attached. Please run the analysis per TP-0187, sections 5 to 7, and get it to me by end of day tomorrow.
>
> What I need back:
>
> 1. One Excel workbook. Pass or fail for GS-220 and GS-225 up front with the numbers behind it. Then the coating comparison for all three responses with intervals, Dennis's two items, the rates for every cell, and the list of what you excluded and why.
> 2. Two plots, as PNGs I can drop into slides: reference voltage over the 1,000 hours by coating, and the candidate-minus-GS-110 differences against the limits.
> 3. Your script. R, Python, whatever you like, as long as we can rerun it when the next stacks come off.
>
> Randy's run log covers the stops and the oddball readings. Stand 6 is on the newer software and exports in mV.
>
> No write-up needed, I'll talk to it.
>
> Thanks,  
> Rachel
>
> ---------- Forwarded message ----------  
> **From:** Dennis Hall <dhall@gravoissurface.com>  
> **To:** Rachel Padilla <rpadilla@gravoissurface.com>  
> **Date:** Tuesday, February 10, 2026, 10:31 AM  
> **Subject:** GS-220 / GS-225 durability numbers for Thursday
>
> Rachel,
>
> Coating review is Thursday at 10. I need to know if we can offer either of the carbon coatings in place of GS-110. The customer will also ask two things: how many hours to 10% voltage loss for each coating, and how much of the voltage loss comes from resistance growth and how much from everything else. Can your group have that ready?
>
> Dennis  
> Product Manager, Fuel Cell Plates
>
> **Attachments:** TP-0187_RevB_protocol.docx, TP-0187_run_log.xlsx, SS-41_42_43_build_record.xlsx, SS-41_42_43_diagnostics.xlsx, SS-41_stand3_ref_export.csv, SS-42_stand4_ref_export.csv, SS-43_stand6_ref_export.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SS-41\_42\_43\_build\_record.xlsx](inputs/SS-41_42_43_build_record.xlsx) · Excel workbook, 9 KB
- [SS-41\_42\_43\_diagnostics.xlsx](inputs/SS-41_42_43_diagnostics.xlsx) · Excel workbook, 11 KB
- [SS-41\_stand3\_ref\_export.csv](inputs/SS-41_stand3_ref_export.csv) · CSV table, 77 KB
- [SS-42\_stand4\_ref\_export.csv](inputs/SS-42_stand4_ref_export.csv) · CSV table, 77 KB
- [SS-43\_stand6\_ref\_export.csv](inputs/SS-43_stand6_ref_export.csv) · CSV table, 72 KB
- [TP-0187\_RevB\_protocol.docx](inputs/TP-0187_RevB_protocol.docx) · Word document, 39 KB
- [TP-0187\_run\_log.xlsx](inputs/TP-0187_run_log.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-0187\_difference\_vs\_limit.png](output/TP-0187_difference_vs_limit.png) · picture, 136 KB
- [TP-0187\_reference\_voltage.png](output/TP-0187_reference_voltage.png) · picture, 354 KB
- [TP-0187\_results.xlsx](output/TP-0187_results.xlsx) · Excel workbook, 33 KB
- [tp0187\_analysis.py](output/tp0187_analysis.py) · Python code, 47 KB

TP-0187\_difference\_vs\_limit.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-0187_difference_vs_limit.png, page 1" width="420"></a>

TP-0187\_reference\_voltage.png:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TP-0187_reference_voltage.png, page 1" width="420"></a>

Covering note. The graders had it too.

> Rachel,
>
> GS-220 passes and GS-225 fails. The workbook, the two plots and the script are done.
>
> | Candidate minus GS-110 | Difference | Upper 95% bound | Limit | Result |
> |---|---|---|---|---|
> | GS-220 irreversible decay (µV/h) | 0.89 | 2.08 | 5.0 | Pass |
> | GS-220 HFR growth (mΩ·cm² per 1,000 h) | 0.61 | 1.15 | 4.0 | Pass |
> | GS-225 irreversible decay (µV/h) | 4.67 | 5.86 | 5.0 | **Fail** |
> | GS-225 HFR growth (mΩ·cm² per 1,000 h) | 3.02 | 3.55 | 4.0 | Pass |
>
> For Dennis's two questions:
>
> | Coating | Load hours to 10% loss (95% range) | Share of loss from resistance growth | Share from everything else |
> |---|---|---|---|
> | GS-110 | 4,905 (4,563 to 5,304) | 30% | 70% |
> | GS-220 | 4,613 (4,309 to 4,963) | 32% | 68% |
> | GS-225 | 3,651 (3,458 to 3,867) | 39% | 61% |
>
> **Before Thursday**
> - **The GS-220 pass depends on one cell.** SS-42 cell 9 is a GS-220 cell, and its hydrogen crossover went over the limit at 800 h. TP-0187 treats that as a membrane failure, so I used its data only through 700 h. With its data kept to 1,000 h, GS-220 would fail at 5.86 against 5.0. It was the only test cell to fail this way, and its MEA is tagged for teardown. I'd want the teardown to rule out the coating as the cause before we offer GS-220.
> - **GS-225 may be questioned.** Its measured difference, 4.67, is under the limit, but the protocol judges the upper bound. It also clearly decays faster than GS-110. The verdict holds with any one cell or any one stack left out.
> - **The hours to 10% are probably optimistic.** They extend a 1,000 h test about 4 to 5 times. Decay was faster in the second half of the test on all three stacks. If that curve continued, the hours would be roughly 2,900 to 3,300. The figures also assume a voltage recovery about every 100 h.
> - **There is only one coating lot per coating**, so lot-to-lot variation isn't covered.
>
> **One protocol reading to confirm:** section 6 drops readings from the first 6 h after "a restart". I applied that after recoveries as well as after stops, because voltage reads high after both. It affects only in-run decay, which has no limit. The Checks sheet shows the result both ways.
>
> To rerun the script, put the new stack files in the input folder. Then add any instrument fault from Randy's log to the list at the top of the script. A trial run with a made-up fourth stack worked.
>
> Files are in output/:
> - TP-0187_results.xlsx
> - TP-0187_reference_voltage.png
> - TP-0187_difference_vs_limit.png
> - tp0187_analysis.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 3 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pass and fail results match my own recalculation from the raw data, and the script reruns cleanly. Everything requested is there, exclusions follow the test rules, and judgment calls are stated openly.
- **Nothing** (counts). I recalculated the pass and fail numbers separately and they match. The script reruns cleanly, exclusions follow the test protocol, both of Dennis's questions are answered, and the two charts are ready for slides.
- **Nothing**. Recalculating separately from the raw data gave the same pass and fail results, and the script reruns to an identical workbook. Everything requested is there, exclusions follow the protocol, and the charts are ready for slides.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work correctly passes GS-220 and fails GS-225, and every main figure held up when recalculated from the raw data. Exclusions follow the protocol and are fully listed, the script reruns cleanly, and the plots are clear. No real mistakes were found.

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
| What it does best | Verdicts are correct and reproducible, and the summary says exactly what they depend on, including the failed-membrane cell that would flip GS-220. | Verdicts follow the protocol exactly, and it shows that GS-220's pass depends on correctly cutting off one failed-membrane cell. | It applies every protocol exclusion correctly, gets both verdicts right, and shows that the GS-220 pass depends on the failed-membrane rule. |
| What holds it back | The workbook holds pasted values rather than live formulas, and the extra checks make some sheets dense for a quick read. | It applies the six-hour restart rule to every recovery, a debatable reading that shifts in-run rates slightly, though it discloses this and shows both results. | Workbook values are pasted numbers without formulas, and new instrument faults must be typed into the script by hand. |
| Why this grade | I recomputed the pass/fail numbers independently and they matched; the script reran cleanly. Everything requested is there, the plots are slide-ready, and it warns about the weak points a customer or manager would probe. | Everything requested is there and correct, and the script reran to identical numbers. It handles the bad readings properly, answers both customer questions with honest caveats, and tests whether the verdicts hold, which most engineers would skip. | Everything requested is there and correct. The script reruns and prints the same verdicts and bounds. It also warns the manager about weak points the customer may raise, which most engineers would leave out on a one-day turnaround. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The verdicts and figures follow the protocol and reproduce when the script is rerun. The one-cell risk is clearly flagged. Remaining faults are loose wording or script crashes in unusual future cases, and none changes Thursday's answer.
- **Nothing** (the middle answer). The pass and fail results follow the protocol, and the script reproduces them. Everything requested is there, and the main risk, one failed cell, is clearly flagged. The remaining faults affect unusual future reruns or minor wording, not Thursday's answers.
- **Nothing**. The pass and fail results follow the test protocol and came out the same when I reran the script. Everything requested is there, and the main risks are flagged. The remaining faults don't change any result or Thursday's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Make the script drop run-log entries for stacks that have no data file, as it already does for the other tables, then rerun with one stack's file removed. (10 minutes)
  - Extend the oddball check to each cell's after-recovery readings, name any it flags on the Checks sheet, test it with a planted bad reading, and regenerate the workbook. (30 minutes)
- **45 minutes** (counts)
  - Add a line to the script so it ignores run-log entries for stacks with no data file, then test it with one stack's file removed. (10 minutes)
  - Extend the oddball check to each cell's after-recovery readings with a suitable threshold, test it with a planted bad reading, then correct the Checks sheet wording and rerun. (35 minutes)
- **45 minutes**
  - Make the script drop run-log entries for stacks that have no data file before it lists the stops, then test it with one stack's file removed. (10 minutes)
  - Extend the oddball check to the after-recovery readings, flagging any far off its cell's trend; test with a planted bad reading, rerun, and correct the Checks sheet wording. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script crashes with an unexplained error, producing nothing, if the run log lists restarts for a stack whose data file is not in the folder. It should ignore those stacks, since Rachel asked to rerun it on the next ones. *(does not work)*
2. The Checks sheet says none of the readings used are oddballs, but the check skips the after-recovery readings that decide pass or fail. One bad reading there flipped GS-220 to fail with no warning. Today's readings are clean. *(reasoning or advice)*

Slips that would do no harm:

1. The script says it handles membrane failures by itself, but it crashes without results if a cell fails at its first 100-hour check. It should list and drop that cell. No cell in the current data does this. *(does not work)*
2. The Summary's statement that each coating comes from a single production lot is fixed text, not read from the build record. It is true now but would still print, wrongly, when later stacks use new lots. *(does not work)*
3. The Exclusions sheet says the cold-coolant, low-humidity and loose-wire readings were left out of both voltage decay rates. They only ever feed the in-run rate, so nothing was removed from the irreversible rate. *(fact or figure)*

The verdict: The results are right and clearly presented: GS-220 passes, GS-225 fails, and the cautions are sound. The weak spot is the reusable script, which can crash on future stacks and does not screen the readings that decide pass or fail.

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
| What it does best | Gets both verdicts right under the protocol and warns that the GS-220 pass hinges on one failed-membrane cell awaiting teardown. | Reaches the correct verdicts under the protocol and warns plainly that the GS-220 pass hinges on one failed-membrane cell. | The verdicts are correct under the protocol, and it warns that the GS-220 pass hinges on one failed-membrane cell needing teardown. |
| What holds it back | The script can crash on some future stack data, and its oddball check skips the after-recovery readings that decide pass or fail. | The rerun script can crash on incomplete folders, and its oddball check skips the after-recovery readings that decide pass or fail. | The rerun script can crash on future stacks, and its stray-reading check skips the readings that decide pass or fail. |
| Why this grade | Every figure needed Thursday is correct, traceable and easy to find, with honest warnings about what could be challenged. The script reran cleanly; its flaws affect only future data, and few professionals would deliver this much checking overnight. | I recomputed the deciding voltage-decay figures and they match. Everything Rachel asked for is there, with slide-ready plots and useful warnings for Thursday. The faults affect unusual future reruns, not today's answer. | My own recalculation matched every pass/fail figure. Everything requested is there, the plots are slide-ready, and the main risks are flagged before the meeting. The script's weak spots affect only future runs and are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Computed all 36 cell rates (irreversible, in-run, HFR) from the raw files with my own code: every cell matches the Cell rates sheet.
- Refitted the coating + stack model: differences, two-sided CIs and one-sided bounds match (GS-220 2.08 / 1.15, GS-225 5.86 / 3.55). Verdicts PASS and FAIL are right.
- Checked section 5 exclusions against the exports and run log: SS-41 494-498 h coolant, SS-42 432-446 h dewpoint, SS-41 cell 6 208-242 h, SS-42 cell 9 after 700 h. All correct, and no unlogged bad readings found.
- Checked stops, intervals and the 6 h rule against the log and time-stamp gaps: correct. The one ambiguous reading of the rule is disclosed and shown both ways.
- Recalculated hours to 10% (4,905 / 4,613 / 3,651) and ohmic share (30 / 32 / 39%): match.
- Re-ran the sensitivity claims: cell 9 kept gives GS-220 5.86; leaving out any one cell or any one stack keeps both verdicts; the second-half decay is faster in every stack; the curved extrapolation gives 2,916 to 3,307 h. All hold.
- Ran the script on the inputs: it reproduces the submitted workbook with zero cell differences.
- Ran the script with a made-up fourth stack in separate files: it works, as the message says.
- Ran the script with a membrane failure at the first 100 h diagnostic: it crashes with a KeyError.
- Ran the script with a fourth stack on new coating lots: the Summary still says one lot per coating.
- Looked at both plots and the main workbook pages: values and labels match the results and are readable.

Inspector 2:

- Rebuilt all three rates for 36 cells from the raw exports with my own code: every irreversible, in-run and HFR rate and reading count I compared matched the Cell rates sheet.
- Fitted coating + stack (31 df) independently: means, two-sided CIs and one-sided bounds match (GS-220 2.08 / 1.15 pass; GS-225 5.86 / 3.55 fail).
- Hours to 10% (4,905 / 4,613 / 3,651) and ohmic shares (30 / 32 / 39%) reproduced.
- Exclusions checked against tolerances, run log and crossover table: 494-498 h, 432-446 h, cell 6 at 208-242 h, SS-42 cell 9 after 700 h, and 6 h after stops are all correct. The counts add up.
- Robustness claims checked: the cell 9 kept case gives 5.86 (fail), and leaving out any one cell keeps both verdicts. Half-test slopes, curvature p = 0.09 and the 5.1-5.2 mV recovery offset all reproduce.
- Reran the script on the supplied inputs: the workbook matches the submitted one cell for cell, and the PNG file sizes match.
- Ran the script with a made-up fourth stack plus its own log, build and diagnostics files: it works, as the message says.
- Ran the script with a run log that covers stacks not in the exports, and with a 'Restarted' entry just before a recovery: it crashes in both cases.
- Ran the script with an unlisted bad REF\_POST reading: the verdict flips and the oddball check still reports 0.
- Viewed both plots and the main workbook pages: readable, and the values match the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GS-220 passes both limits. Irreversible decay difference vs GS-110 is +0.89 µV/h (95% CI -0.55 to 2.32), one-sided 95% upper bound 2.08, limit 5.0. HFR growth difference is +0.61 mΩ·cm²/1,000 h (CI -0.04 to 1.26), upper bound 1.15, limit 4.0. From OLS of per-cell slopes on coating + stack, 36 cells, 31 df.
   - The work **agrees**
2. GS-225 fails. Irreversible decay difference is +4.67 µV/h (CI 3.24 to 6.10), upper bound 5.86, over the 5.0 limit even though the point estimate is under it. It meets the HFR limit (+3.02, CI 2.37 to 3.66, upper bound 3.55 vs 4.0), but both limits are required.
   - The work **agrees**
3. Coating mean irreversible decay rates (95% CI): GS-110 13.49 (12.47-14.50), GS-220 14.37 (13.36-15.39), GS-225 18.16 (17.14-19.17) µV/h, from REF\_POST slopes. A mixed model on the readings gives the same verdicts (upper bounds about 2.0 and 5.8).
   - The work **agrees**
4. In-run decay rates, information only: GS-110 66.8, GS-220 70.4, GS-225 73.4 µV/h; differences +3.62 (1.28 to 5.96) and +6.63 (4.29 to 8.97). One slope per cell, separate intercept per interval, first 6 h after each restart dropped.
   - The work **agrees**
5. HFR growth: GS-110 4.05, GS-220 4.66, GS-225 7.07 mΩ·cm²/1,000 h (each about ±0.46). At 1.0 A/cm² this makes the ohmic share of irreversible decay about 30%, 32% and 39%; the remaining 9.4, 9.7 and 11.1 µV/h is non-ohmic.
   - The work **agrees**
6. Hours to 10% voltage loss: GS-110 about 4,900 (4,560-5,310), GS-220 about 4,610 (4,310-4,960), GS-225 about 3,650 (3,460-3,870). 10% of BOT mean (661.7, 663.1, 662.9 mV) divided by mean irreversible rate; straight-line extrapolation well beyond 1,000 h.
   - The work **agrees**
7. Exclusions: end cells 1 and 14; SS-42 cell 9 (GS-220) after 700 h because crossover is 12.1, 14.8 and 17.7 mA/cm² at 800, 900 and 1,000 h (limit 10); SS-41 cell 6 at 208-242 h (loose sense lead); SS-41 all cells at 494-498 h (coolant below 79 °C); SS-42 all cells at 432-446 h (cathode dewpoint low); readings under 6 h after a restart, for the in-run rate. SS-43 HFR at 600 h was never taken.
   - The work **agrees**
8. Leaving SS-42 cell 9 in to 1,000 h would raise the GS-220 decay rate to 16.2 µV/h and its upper bound to 5.86, wrongly failing GS-220.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
