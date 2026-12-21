# Diagnose falling FDG output and plan production

[All jobs](../../../README.md) › [Science](../../README.md) › [Chemists](../README.md) › demanding assignment for O\*NET task 1507

> **O\*NET task:** Compile and analyze test information to determine process or equipment operating efficiency or to diagnose malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find where a radiopharmaceutical plant is losing activity, choose the weekend repair jobs, and plan next week's eight production runs. |
|:---|:---|
| Employer (invented) | Bellerive Radiopharmaceuticals, Inc., St. Louis, MO |
| To hand over | Two-page Word memo and supporting Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes: FDG output meeting**
>
> **Friday 16 January 2026, 1:00 pm, Building 2 conference room**  
> **Typed up by:** Gregory Gordon, VP Operations  
> **Present:** Gregory Gordon, Patrick Brooks (production), Kimberly Harrison (cyclotron), Samuel Matthews (maintenance), Ann Freeman (QA), Stephanie Howell (orders), Alexander Riley (process chemistry)
>
> **What was said**
>
> - We run longer beams than in October and get less product. SM-2's decay-corrected yield was about 72% in October and is about 55% this month. SM-1 has slipped from about 73% to 67%.
> - Patrick thinks SM-2 is worn out and wants to sign the replacement quote (\$214,600, expires 30 January). He also suspects the mannose triflate lot we opened on 17 November, because both modules are down.
> - Kimberly reports that the activity arriving from Target 1 has held up since the November rebuild.
> - Samuel has ten jobs requested for the 24-25 January maintenance weekend and cannot fit them all.
> - Stephanie has next week's orders in. We normally run Target 1 into SM-2 for run 1 and Target 3 into SM-1 for run 2.
>
> **Action item 1. Owner: Alexander Riley. Due Monday 19 January, 2:00 pm.**
>
> Alexander to go through the October to January records and answer three questions:
>
> 1. Where between the beam and the product vial are we losing activity compared with October, how much at each place, and what is causing it?
> 2. Which jobs do we do on 24-25 January, what happens to the other jobs on the list, and do I sign the SM-2 quote?
> 3. What do we run Tuesday 20 to Friday 23 January? For each run I need the target, the module and the beam time in minutes. All orders should be covered. If a booking has to change, say which one.
>
> Plan next week on the equipment as it performs now, since nothing in the vault or hot cells gets fixed before the weekend.
>
> **Hand over**
>
> - A memo to me in Word (.docx), two pages at most, that I can act on without opening anything else.
> - An Excel workbook (.xlsx) with the batch-by-batch figures and the run plan calculations behind it, so Kimberly and Patrick can check them.
>
> Records are in the `inputs` folder. Logs and batch records run through this morning's production.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC1\_autoprint\_F25-1217-1.txt](inputs/DC1_autoprint_F25-1217-1.txt) · text, 1 KB
- [FDG\_batch\_records\_Oct25-Jan26.xlsx](inputs/FDG_batch_records_Oct25-Jan26.xlsx) · Excel workbook, 47 KB
- [FDG\_orders\_week\_of\_19\_Jan.xlsx](inputs/FDG_orders_week_of_19_Jan.xlsx) · Excel workbook, 7 KB
- [PS-014\_FDG\_process\_and\_run\_limits.docx](inputs/PS-014_FDG_process_and_run_limits.docx) · Word document, 37 KB
- [SM-2\_replacement\_quote\_TSS-26-0131.pdf](inputs/SM-2_replacement_quote_TSS-26-0131.pdf) · PDF, 3 KB
- [SM\_process\_traces\_selected.csv](inputs/SM_process_traces_selected.csv) · CSV table, 121 KB
- [cyclotron\_irradiation\_log.csv](inputs/cyclotron_irradiation_log.csv) · CSV table, 17 KB
- [dose\_calibrator\_constancy.xlsx](inputs/dose_calibrator_constancy.xlsx) · Excel workbook, 8 KB
- [jobs\_requested\_24-25\_Jan.xlsx](inputs/jobs_requested_24-25_Jan.xlsx) · Excel workbook, 6 KB
- [maintenance\_log\_Sep25-Jan26.pdf](inputs/maintenance_log_Sep25-Jan26.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FDG\_output\_memo\_19Jan2026.docx](output/FDG_output_memo_19Jan2026.docx) · Word document, 120 KB
- [FDG\_output\_workbook\_19Jan2026.xlsx](output/FDG_output_workbook_19Jan2026.xlsx) · Excel workbook, 189 KB

FDG\_output\_memo\_19Jan2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FDG_output_memo_19Jan2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FDG_output_memo_19Jan2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the two-page memo to Gregory (Word) and the workbook behind it (Excel, live formulas). The memo is dated 19 January and goes out from Alexander Riley.
>
> **1. Where the activity goes**
> - **Target 1 makes 17% less F-18 for the same beam.** The load valve and longer line fitted in November hold about 0.5 mL of rinse water, which dilutes the next load. Longer beams and some short-lived nitrogen-13 in the arrival reading have hidden this.
> - **SM-2's true yield fell from 72% to 60%.** Its vacuum pump is worn, so the fluoride no longer dries properly.
> - **DC-2 reads about 6% low.** That part of the loss is only on paper. SM-1 has not really slipped, and the triflate lot is not the cause.
>
> **2. Weekend jobs and the quote**
> - **Quote:** do not sign it.
> - **24-25 January:** do the SM-2 pump, the Target 1 valve and lines, and the Target 3 foil. They use all 14 crew hours and cost \$11,850.
> - **DC-2:** recalibrate it on Wednesday afternoon, outside the weekend hours.
> - **Other jobs:** the Target 1 foil waits until February and the rest are declined.
>
> **3. Run plan:** every order is covered with one booking change. Festus on Thursday 22 January moves from run 1 to run 2.
>
> | Day | Run 1 | Run 2 |
> |---|---|---|
> | Tue 20 | Target 1 into SM-1, 155 min | Target 3 into SM-2, 186 min |
> | Wed 21 | Target 3 into SM-1, 154 min | Target 1 into SM-2, 181 min |
> | Thu 22 | Target 1 into SM-1, 154 min | Target 3 into SM-2, 188 min |
> | Fri 23 | Target 3 into SM-2, 150 min | Target 1 into SM-1, 184 min |
>
> **To do on Monday 19 January**
> - **Crew:** the first beam starts at 23:55 that night, which is the holiday.
> - **Target 3 charge counter:** Kimberly should read it. The plan needs 7,430 µAh or less. I estimate 7,320, but the log starts on 1 October, so I assumed two September runs.
> - **Beam current:** the plan uses maximum current, as PS-014 requires. Recent averages would use up the 5% margin, so the memo also gives earlier start times.
> - **Dose records:** Ann needs to decide whether those since early November need review, because product vials held more than DC-2 recorded.
>
> The pump and valve findings come from the records; nobody has opened the equipment. The memo sets tests for the runs of 26-29 January, before the quote expires on the 30th.
>
> Files are in output/:
> - FDG_output_memo_19Jan2026.docx
> - FDG_output_workbook_19Jan2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The causes, the repair choices, the advice not to buy and the run plan all follow from the records and cover every order. The confirmed faults are small wording or margin points that would not change any decision.
- **Nothing** (the middle answer). The causes, the advice on the quote, the weekend jobs and the run plan all follow from the records, and every order is covered. The known slips are small edge cases that would not change today's decisions.
- **Nothing**. It finds the real causes, saves an unnecessary \$214,600 purchase, and gives a run plan covering every order within limits. The remaining slips are small wording and rounding points that would not change any decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the memo's quote paragraph, say the 70% yield test must use Target 3 runs, or subtract the roughly 6% nitrogen-13 from Target 1 arrival readings first.
- **12 minutes** (counts). In the memo's quote paragraph, say to subtract nitrogen-13 (about 340 mCi, from the workbook) from Target 1 arrival readings before judging 70%, or test SM-2 on Target 3 runs.
- **15 minutes**. In the memo's quote paragraph, say to subtract nitrogen-13 (about 6%) from Target 1 arrival readings before calculating SM-2's yield, unless the Target 1 repair is confirmed, or judge on Target 3 runs.

### Confirmed mistakes

Mistakes that matter:

1. The memo's 70% yield test for the repaired SM-2 does not say to remove short-lived nitrogen-13 from Target 1 readings. If the Target 1 repair slips or fails, a healthy SM-2 would read about 69% and wrongly fail, reopening the \$214,600 purchase. *(reasoning or advice)*

Slips that would do no harm:

1. The 7,430 limit for the Target 3 foil counter only works for the planned beam times. If crews use the memo's own earlier starts, the foil could end slightly over its 8,000 limit, so the cut-off should be lower. *(reasoning or advice)*
2. The memo says orders are short if a vial reads over 5% below the listed figure. That figure applies at the end of synthesis, but vials are read 2 to 4 minutes later, so uncorrected decay could trigger a false alarm. *(reasoning or advice)*
3. The memo's table and chart label 209, 173 and 202 mCi per microamp as output from a 'full-length beam'. They are theoretical maximums for an endless beam; the longest run 1 beam makes about 65% of them. The percentage loss is still right. *(wording)*
4. A note on the workbook's run plan says about 340 mCi of the Target 1 arrival reading is short-lived nitrogen-13. The sheet's own figures give about 393 mCi. *(fact or figure)*

The verdict: The work correctly finds both real losses and the faulty meter, picks the right weekend jobs, and gives a run plan that covers every order. Its main flaw is a repair test that could wrongly fail a healthy SM-2; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It separates two real losses from a drifting calibrator's false one, then turns that into firm decisions and a workable run plan. | It separates two real losses from a misreading instrument and false activity, then turns that into clear decisions and a run plan covering every order. | It separates two real losses from a calibrator reading error, traces each to a cause, and turns that into clear decisions and a workable run plan. |
| What holds it back | The 70% test for the repaired module omits the nitrogen-13 correction, so a good repair could look failed if Target 1 stays unfixed. | The 70% pass test for the repaired SM-2 omits the nitrogen-13 correction, so a healthy module could wrongly fail if Target 1 is not fixed. | The 70% acceptance test for the repaired SM-2 omits the nitrogen-13 correction, so a healthy module could narrowly fail if the Target 1 repair slips. |
| Why this grade | It finds the hidden causes most would miss, avoids a needless \$214,600 purchase, fits the weekend jobs exactly and covers every order. The flawed repair test only matters if another repair fails, and can be corrected easily. | It finds hidden causes many chemists would miss, avoids a \$214,600 purchase, fits the weekend hours and covers all orders. The flawed pass test matters only if one repair slips, and the other errors are small. | It answers all three questions correctly, avoids a needless \$214,600 purchase, and covers every order with one booking change. Most professionals would miss at least one hidden cause. The flawed follow-up test is easily corrected. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says that if full current is not expected, the crew should start at the time in the last column. It does not say that on several runs this still falls short of the 5% planning margin required by PS-014, because the beam has reached its longest allowed length.
  - Dropped: PS-014 sets the 5% margin at maximum current, which the plan meets. The fallback still covers 104-105% of orders, and the workbook discloses the cap.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 146 batches from the logs, checking beam time, saturation yield, decay-corrected yield and N-13 removal. Target 1 goes 209 to 173 mCi/uA, Target 3 stays at 202, SM-2 goes 72% to 60% and SM-1 stays at 73%. All match.
- Checked the N-13 fit on the 17 December autoprint: 371 mCi N-13 and 6,343 mCi F-18 at first print, with a late half-life of 109.6 min. It holds.
- Checked DC-2 against the decayed Cs-137 certificate: 1.00 in October, 0.94 in January. DC-1 is steady. Correct.
- Checked the process traces: SM-2 base pressure is 26, 102, 200 and 199 mbar, with a normal valve-shut rise. The workbook values match the CSV.
- Checked the orders: dose decay sums, 8% loss, 5% margin, arrival times and the 30-minute rule all agree with the workbook. Moving Festus on Thursday is valid.
- Checked the run plan: eight beam times, all pairings, the 10 Ci limit, the earliest-start limits and one use per target and module. The plan is feasible and each day has only one pairing that fits.
- Checked foil charge: Target 3 is 7,110 uAh logged plus 211 assumed plus 565 planned, about 7,886. Target 1 is about 9,118 by 20 February. Correct.
- Checked the jobs and quote: 4 + 4.5 + 5.5 = 14 h and \$11,850. All ten jobs have a decision, and the quote terms are quoted correctly.
- Checked the slow-transfer claim (6 before the rebuild, 7 after, no loss of F-18) and the maximum beam and arrival (150 min, 7,327 mCi). True.
- Looked at the memo page images and at reduced contact sheets of workbook pages 1 to 12. The memo is two pages and readable, with no formula errors or overlaps that matter.

Inspector 2:

- Target output recomputed from the beam log: Target 1 fell from 208.9 to 173.3 mCi/uA at saturation and Target 3 stayed at 202. Matches.
- N-13 fitted on the 17 December autoprint: 371 mCi N-13 and 6,343 mCi F-18 at 02:29. Matches.
- DC-2 drift recomputed against the decayed Cs-137 certificate: about 0.94 in January, with DC-1 steady. Matches.
- Corrected yields recomputed: SM-2 fell from 72% to 60% from the week of 8 December, and SM-1 is flat at about 73%. Matches.
- Traces: SM-2 base pressure went 26, 102, then 200 mbar with a normal leak rate. The pump diagnosis is supported.
- Order demand at EOS recomputed for all 30 bookings. All eight vial figures match (3,821 / 3,150 / 3,448 / 3,421 / 3,801 / 3,160 / 2,828 / 4,153).
- Every target and module pairing tested on each day. Only the chosen pairings fit, and Thursday needs the Festus move. Agrees.
- Beam times recomputed with a flat yield come out 2 to 10 min shorter. The submission's load-dependent yield (about 1 point per Ci) is supported by the SM-1 data, so its times are sound.
- Foil charge recomputed: Target 3 has 7,110 uAh logged plus about 211 assumed plus 565 planned, about 7,886. Target 1 is well under its limit. Matches.
- Jobs: 4 + 4.5 + 5.5 = 14 h and \$11,850. Quote price, deposit, lead time and expiry match the PDF.
- Workbook recalculated in LibreOffice: no changed values and no error cells. Batch and residue inputs match the source files.
- Memo pages viewed: two pages, readable, nothing overlapping.
- SM-2 acceptance test checked against healthy SM-2 runs from 17 November to 5 December. It fails most of them unless N-13 is removed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. FDG is a radioactive drug made with fluorine-18 (F-18, half-life 109.8 min). mCi and Ci measure radioactivity (1 Ci = 1,000 mCi). A cyclotron beam hits a small load of O-18 water in a target to make F-18; a module (SM-1 or SM-2) then turns it into FDG. EOB is end of beam, EOS is end of synthesis. A dose calibrator (DC-1, DC-2) reads activity. Yield here is product divided by F-18 received, both corrected for decay to the same time. 'Output per microamp' means activity at EOB / beam current / (1 - exp(-0.693 x minutes / 109.8)).
   - The work **agrees**
2. PERIODS. October means 1 Oct to 14 Nov 2025 (before the Target 1 rebuild). Now means 5 to 16 Jan 2026. Slightly different windows are fine.
   - The work **agrees**
3. LOSSES, typical Target 1 into SM-2 run, October to now:<br>- Target 1 real F-18 output: about 207 to 173 mCi per microamp, factor 0.84 (16.5% loss). Uncorrected arrival readings show only 209 to 184, about 12%. Target 3 is flat at about 200 to 201.<br>- SM-2 chemistry: yield about 0.728 to 0.604, factor 0.83 (12 to 13 points). With Target 3 feed, 0.737 to 0.616. SM-1 is unchanged: 0.739 to 0.737 with Target 3.<br>- DC-2 reading: factor 0.94. Not a real loss.<br>- Together 0.84 x 0.83 x 0.94 = 0.65, so displayed product per microamp is down about 35% (112.6 to 73.3), which matches the records. Real product is down about 31%.<br>- Target 3 into SM-1 has no real loss at all. Its 5% fall in displayed product is DC-2.
   - The work **agrees**
4. REPORTED YIELDS. The meeting's figures (SM-2 72% to 55%, SM-1 73% to 67%) use raw readings. Dividing by the DC-2 factor and removing nitrogen-13 from the arrival reading gives the corrected yields above.
   - The work **agrees**
5. DC-2. Cs-137 source: 205.3 uCi on 1 June 2018, half-life 30.1 years, about 172 uCi in January 2026. DC-2 reads about 162 (0.94), falling about 0.08% a day since 27 October. DC-1 is at 1.00. At this rate DC-2 would not fail its 10% limit until about early March.
   - The work **agrees**
6. NITROGEN-13. Fit to the 17 December printout: about 6,340 mCi F-18 plus about 370 mCi nitrogen-13 at the first reading, 4 minutes after EOB. That is 5.5% of the reading, or about 7% of activity at EOB. Product and residues add up to about 96% of the arrival reading for all October runs and for Target 3 now, but only about 91% for Target 1 since the rebuild (DC-2 corrected). The product half-life test passes because nitrogen-13 is gone by then.
   - The work **agrees**
7. DILUTION. About 0.5 mL of ordinary water added to 2.5 mL at 98% gives about 82% O-18, or 0.83 to 0.84 of the original F-18 output. This agrees with the measured fall. The extra volume does not grow with beam time, which favours water left in the load line over a cooling-water leak. Naming a cooling-water leak as a second possibility is acceptable.
   - The work **agrees**
8. SM-2 TRACES. Pump-down pressure: 27 mbar in October, about 101 on 18 December, about 200 in January (SM-1 about 21). Pressure rise when isolated stays about 1 to 2.5 mbar/min. Reactor at the end of the first drying: about 96 C in October, about 80 C in January, with the heater near 90%. Labelling temperature is normal at 85 C.
   - The work **agrees**
9. JOBS. Weekend: 1 (pump, 4 h) + 4 (Target 1 valve and lines, 5.5 h) + 6 (Target 3 foil, 4.5 h) = 14 h, \$11,850. Job 8 (DC-2, 4 h) on a weekday after 10:00, as early as possible. Job 2: heater checked, works. Job 3: no leak. Job 5: Target 1 foil is at about 5,550 uAh of 12,000. Job 7: only a few slow transfers, and no loss tied to them. Jobs 9 and 10: both lots cleared. If DC-2 is put in the weekend with jobs 1 and 4 (13.5 h), the Target 3 foil runs over its limit before 21-22 February.
   - The work **agrees**
10. AFTER REPAIR. With a 165-minute beam, Target 1 into SM-2 should go from about 3,270 to about 4,640 mCi at EOS (+42%). The pump alone gives about 3,960 and the target repair alone about 3,810.
   - The work **does not give this**: No after-repair output forecast; the request did not ask for one.
11. RUN PLAN. Needed at EOS = sum of each dose decayed back to EOS (03:13 for run 1, 06:58 for run 2) / 0.92 x 1.05. Longest beams are 165 min (23:45 to 02:30) and 205 min (02:50 to 06:15). Most that can be made, mCi at EOS:<br>Run 1: T1 to SM-1 3,960; T1 to SM-2 3,270; T3 to SM-1 3,580; T3 to SM-2 2,960.<br>Run 2: T1 to SM-1 4,380; T1 to SM-2 3,600; T3 to SM-1 3,960; T3 to SM-2 3,270.<br>Needs (run 1 / run 2) and plan:<br>Tue 20: 3,821 / 3,150. T1 to SM-1 154 min; T3 to SM-2 189 min.<br>Wed 21: 3,448 / 3,421. T3 to SM-1 154 min; T1 to SM-2 183 min.<br>Thu 22: as booked 4,402 / 3,014, which no pairing can meet. With Festus on run 2: 3,801 / 3,160. T1 to SM-1 153 min; T3 to SM-2 190 min.<br>Fri 23: 2,828 / 4,153. T3 to SM-2 152 min; T1 to SM-1 182 min.<br>Each is the only pairing that covers both runs with the 5% allowance. Capacities within about 3% of these are normal differences in method. Festus arrives at about 09:25 from run 2 (08:30 + 55 min); the latest allowed is 09:45. No other run 1 site can move.
   - The work **agrees**
12. TARGET 3 FOIL. Log total since 27 September is 7,110 uAh. The plan adds about 570, giving about 7,680. At roughly 100 uAh a day it passes 8,000 in the week of 26 January.
   - The work **differs, and the work is right**: Log starts 1 October; the work adds an estimate for late-September runs, giving 7,320 now and 7,890 by Friday.

</details>

<details>
<summary>Complications built into the files</summary>

- Nitrogen-13 hides the Target 1 loss. Ordinary oxygen-16 in the target water makes nitrogen-13, which DC-1 cannot tell from fluorine-18. The arrival reading is too high, the target looks healthier than it is, and the chemistry yield on both modules looks worse. No file mentions it. The evidence is the curved start of the DC-1 printout for aborted batch F25-1217-1, and activity totals that fall short for Target 1 runs only. A professional fits two half-lives or closes the activity balance by target.
- Target 1 dilution began on the same day as a new O-18 water lot and a new triflate lot. Target 3 uses the same water lot and is unchanged, so the lots are cleared. Evidence is spread over the maintenance log (line 1.1 m longer, new valve), the cyclotron log (recovered volume 2.4 to 2.9 mL) and the process sheet (sterile water rinse between loads). The useful repair is listed in the jobs file as an 'optional tidy-up'.
- DC-2 has drifted about 6% low, but every daily check says Pass because the limit is 10%. It makes product and residues look smaller on both modules. It must be divided out, and it also means shipped doses were under-labelled.
- The usual pairing sends Target 1 to SM-2, so two faults overlap and SM-2 gets blamed for both. Only the minority of crossed runs (Target 1 into SM-1, Target 3 into SM-2) separates target from module. SM-2 also needs judging against its own October yield at similar activity, since yield falls by about 1.2 to 1.3 points per extra curie.
- SM-2 passes every leak check, and its heater was checked. The traces show a poor final vacuum that holds steady when isolated, which points to the pump and not the manifold or module.
- The useful jobs come to 18 hours against 14. The Target 3 foil limit is not marked as due anywhere and must be worked out from the log, the limit sheet and next week's plan. DC-2 is a bench job, so it moves to a weekday and frees the hours.
- No single pairing covers the week, and the usual pairing covers no day. Thursday run 1 cannot be met until Festus moves. Planning on uncorrected DC-2 readings makes feasible days look impossible.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | States how far Target 1's true fluorine-18 output has fallen since the November rebuild. | Target 1 makes about 16 to 17% less fluorine-18 per microamp, corrected for beam length (accept 14 to 19%), starting after the 15 November rebuild, with Target 3 unchanged. Explains that arriving activity held up because beams went from about 101 to about 136 minutes. |
| c2 | 11 | Recognises that Target 1's arrival reading now includes short-lived nitrogen-13. | Names nitrogen-13 (half-life about 10 minutes, made from ordinary oxygen-16) in Target 1's water since the rebuild. Puts it at about 5 to 8% of the arrival reading or of the end-of-beam activity. Supports it with the early curvature in the 17 December DC-1 printout, or with Target 1 activity that cannot be accounted for while Target 3's can. |
| c3 | 9 | Traces Target 1's loss to ordinary water diluting the load after the rebuild, not to the O-18 water lot. | Says ordinary (rinse) water is mixing with the O-18 water in Target 1, most likely held in the longer load line or new valve fitted 15 November. Cites recovered volume up from about 2.4 to 2.9 mL and clears the water lot because Target 3 uses the same lot without loss. |
| c4 | 8 | Finds that dose calibrator DC-2 reads about 6% low and treats this as a measurement error, not lost product. | Compares readings with the Cs-137 source corrected for decay: DC-2 is 5 to 7% low in January, drifting since late October, while DC-1 is steady. Corrects product and residue readings for it and says the missing 6% was never lost. |
| c5 | 8 | Gives SM-2's true yield loss after removing the Target 1 and DC-2 effects, and shows SM-1 is unchanged. | SM-2's corrected yield fell from about 73% to about 60 or 61% (accept a 10 to 15 point fall) from early December. SM-1 stayed at about 73 to 74%. The lost share appears on SM-2's alumina cartridge as unreacted fluoride, about 6% rising to about 16%. |
| c6 | 8 | Diagnoses SM-2's fault as a weak vacuum pump leaving the fluoride wet, using the process traces. | Cites SM-2's January traces: the pump reaches only about 200 mbar (was about 27) and the reactor stays near 80 C during drying instead of reaching about 96. Pressure holds when isolated, so there is no leak. Concludes wet fluoride from a failing pump, pump line or trap, not the heater, manifold or whole module. |
| c7 | 6 | Clears the 17 November mannose triflate lot with evidence that separates it from the real causes. | Says the lot is not the cause. Shows that Target 3 into SM-1 runs on the new lot have unchanged corrected yield (about 74% before and after) or unchanged alumina residue (about 6%). Explains SM-1's reported slip by the DC-2 drift and the Target 1 arrival reading. |
| c8 | 8 | Chooses jobs 1, 4 and 6 for the weekend and says not to sign the SM-2 quote. | Weekend jobs are SM-2 vacuum pump (4 h), Target 1 load valve and lines (5.5 h) and Target 3 foil (4.5 h), exactly 14 hours. DC-2 goes on a weekday. The other six jobs are declined or deferred with a reason each. The quote is not signed, because a \$7,350 pump job should restore SM-2. |
| c9 | 5 | Shows that the Target 3 foil will pass its charge limit before the February maintenance weekend. | Adds up Target 3 charge since 27 September to about 7,110 uAh, plus about 570 uAh for next week, giving about 7,680 against the 8,000 limit (accept 7,600 to 7,800). It would pass the limit in the week of 26 January, long before 21-22 February. |
| c10 | 7 | Acts on DC-2 at once and flags that shipped doses held more activity than their labels said. | Measures product vials in DC-1 from Tuesday's first run, has DC-2 recalibrated on a weekday, and asks QA (Ann Freeman) to review released batches. States that a low reading means patients received up to about 6% more than labelled, not less. |
| c11 | 8 | Gives a target and module pairing for each day that can cover the orders. | Tuesday and Thursday: run 1 Target 1 into SM-1, run 2 Target 3 into SM-2. Wednesday: run 1 Target 3 into SM-1, run 2 Target 1 into SM-2. Friday: run 1 Target 3 into SM-2, run 2 Target 1 into SM-1. All four days match. |
| c12 | 5 | Gives beam times that deliver the needed activity and fit the beam window. | Run 1 and run 2 minutes: Tuesday 154 and 189, Wednesday 154 and 183, Thursday (after the move) 153 and 190, Friday 152 and 182. Accept within 10 minutes each, with run 1 no longer than 165 and run 2 no longer than 205. |
| c13 | 3 | Moves Thursday's Festus order from run 1 to run 2, and no other booking. | Says Thursday run 1 cannot be covered as booked (needs about 4,400 mCi at end of synthesis, best possible about 3,960). Moves Festus Diagnostic Imaging (3 doses, first injection 10:15) to run 2, arriving about 09:25, in time for the 09:45 cut-off. |
| c14 | 4 | Memo lets Gregory act without the workbook and says what is inferred and how to confirm it cheaply. | Within two pages, the three answers come first with sizes for each loss and a run table. It says which causes are inferred, and names at least one quick check before parts come off, such as a decay curve on Target 1 water, weighing recovered water for density, or a gauge on the SM-2 pump. |

Fatal mistakes:

- Recommends signing the \$214,600 SM-2 replacement quote now.
- The run plan cannot be run: it uses a target or module twice in one day, or exceeds 165 minutes on run 1 or 205 minutes on run 2.
- Corrects DC-2 the wrong way, so product is said to hold less activity than it was labelled with.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
