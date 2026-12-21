# Build a daily river E. coli model

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Scientists and Specialists, Including Health](../README.md) › everyday assignment for O\*NET task 1534

> **O\*NET task:** Plan or develop research models, using knowledge of mathematical and statistical concepts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and test a regression model that estimates each morning's river E. coli from sensor, flow and rain readings, with an Excel tool for staff and a written record. |
|:---|:---|
| Employer (invented) | Rincon Mesa Environmental Laboratories, Las Cruces, NM |
| To hand over | Excel prediction workbook and Word model documentation |
| Time a person needs from scratch | **32 hours** (three estimates: 29, 32, 32) |
| Left for a person after the AI | **30 minutes**, so 98.4% of a person's time is saved (three judges: nothing, 30 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia Huang, River Program Coordinator, Mesilla Valley River Parks District  
> **To:** Virginia Grant, Senior Environmental Scientist, Rincon Mesa Environmental Laboratories, Las Cruces (virginia.grant@rinconmesalabs.com)  
> **Date:** Tuesday, April 14, 2026  
> **Subject:** E. coli model for Picacho Landing
>
> Virginia,
>
> The river is due back at Picacho Landing on May 29. This season we want to stop running the advisory sign off a lab result that is already a day or more old. Please build us a regression model that estimates E. coli at the landing each morning from what we have by 8:00: the sonde readings, the 7:00 flow and the rain gauge.
>
> I need two things:
>
> 1. An Excel workbook for our river aides. They type in the morning's readings and it shows the estimated E. coli, a 90% range, the chance it is over 410 MPN/100 mL, and post or don't post. Plain formulas, no macros. Put the data you fitted and the model fit on other tabs so it can be updated next winter.
> 2. A Word document, 3 to 5 pages, that documents the model: what data you used and left out, which variables you tried, the final equation and its fit, how it performed, and when we should not rely on it. It goes to Edward Andrews and our board's water committee.
>
> Build it on 2022 through 2024 and test it on 2025. Set the posting cutoff so that it would have caught at least 8 of every 10 samples over 410 in 2022 through 2024, with as few unneeded postings as you can. For 2025, show how it did next to our current rule on the same days. If it beats the current rule, refit it on all four seasons and put that version in the workbook, with the same cutoff.
>
> Attached are your lab's results for the project, our hourly sonde file, the morning logs, Theresa's station notes and our advisory procedure.
>
> I need both by Friday, May 8, so we can train the aides before the water arrives.
>
> Thanks,  
> Malia Huang

Files that came with it ([all of them as text](inputs-as-text.md)):

- [advisory\_procedure\_RP-12.docx](inputs/advisory_procedure_RP-12.docx) · Word document, 37 KB
- [lab\_results\_picacho\_2022-2025.xlsx](inputs/lab_results_picacho_2022-2025.xlsx) · Excel workbook, 30 KB
- [picacho\_morning\_log\_2022-2025.xlsx](inputs/picacho_morning_log_2022-2025.xlsx) · Excel workbook, 26 KB
- [picacho\_sonde\_hourly\_2022-2025.csv](inputs/picacho_sonde_hourly_2022-2025.csv) · CSV table, 469 KB
- [picacho\_station\_and\_sonde\_notes.pdf](inputs/picacho_station_and_sonde_notes.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Picacho\_Ecoli\_Model\_2026.xlsx](output/Picacho_Ecoli_Model_2026.xlsx) · Excel workbook, 114 KB
- [Picacho\_Ecoli\_Model\_Report.docx](output/Picacho_Ecoli_Model_Report.docx) · Word document, 151 KB

Picacho\_Ecoli\_Model\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Picacho_Ecoli_Model_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Picacho_Ecoli_Model_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Malia,
>
> The workbook for the aides and a 4-page report for Edward Andrews and the water committee are ready. The model beat your current rule in 2025, so I refitted it on all four seasons, kept the same cutoff and put that version in the workbook.
>
> | 29 sample days in 2025 | Model | Current rule |
> |---|---|---|
> | Over 410 and posted | 7 of 8 | 3 of 8 |
> | Posted when not needed | 1 | 5 |
>
> **How it works:** The estimate uses the 8:00 turbidity plus two days of rain: today's 7:00 reading and yesterday's log line. Flow did not help, so the aides enter it only as a range check. The sign goes up when the chance of being over 410 is 33% or more. On 2022 through 2024, that caught 16 of 20 high samples with 6 unneeded postings.
>
> **Limits to know before training:**
> - **The cutoff has no margin.** It meets your 8 in 10 exactly, and 2025 had only 8 high days. The refitted version won't be tested until this season's samples come in.
> - **It has a blind spot.** All five high samples the workbook version misses had turbidity between 90 and 115 FNU.
> - **It needs all three readings.** If turbidity or either rain figure is missing, it shows "NO ESTIMATE" and sends the aide to the lab-result rule.
> - **July 17, 2023 is left out of the fit.** The sonde was fouled that day, and the lab result was 1,702.
> - **One choice was close.** Adding dissolved oxygen would have cut the 2022–2024 unneeded postings from 6 to 1. I left it out because the effect came almost entirely from 2023, and the service log shows no oxygen calibration checks. In 2025 that version caught 6 of 8.
>
> **Needed before May 29:**
> 1. Will Edward revise RP-12? It still says the sign follows the latest lab result. The estimate should replace that rule, which stays as the backup. Using both in 2025 would have caught no more high days and brought back the 5 unneeded postings.
> 2. Does the committee accept 33%? A 25% cutoff would have caught 17 of 20 in 2022–2024, with 9 unneeded postings.
> 3. Can you add samples on May 29, 30 and 31? No season has a sample from the first three days of water, so the aides should use the lab-result rule on those mornings.
>
> The Practice tab has six real mornings with answers for training. I checked the workbook in LibreOffice, not Excel, so please try a few of them on the ramp office laptop first.
>
> Files are in output/:
> - Picacho_Ecoli_Model_2026.xlsx
> - Picacho_Ecoli_Model_Report.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 66 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The model is sound, meets the catch target and clearly beat the current rule in 2025. The faults are small: aides can skip the practice date, sensor fouling mostly causes extra postings, and one misstated check changes no decision.
- **Nothing** (the middle answer). I rebuilt the equation from the original files, and the fit, cutoff and 2025 results all match. The remaining faults are small: a limited sensor warning, a practice date to skip, and one slightly wrong side remark.
- **30 minutes**. The equation, cutoff and 2025 comparison hold up when recalculated, and the daily sheet works. But its dirty-sensor warning would have stayed silent through the one known failure, and the training exercise stops at the date.
  - Loosen the dirty-sensor warning so light rain does not switch it off, test it on July 2023, and state in the report what it still cannot catch. (25 minutes)
  - Fix the practice exercise so aides enter today's date or skip it, because the morning sheet refuses the 2024 and 2025 dates shown. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **56 minutes**
  - Rework the Morning tab's dirty-sensor warning so it also works after rain, test it against all four seasons including July 2023, and state its limits in the report. (50 minutes)
  - Loosen the Morning tab's date cell so it accepts the 2024 and 2025 practice dates, keep the "not today's date" note, then type through the practice mornings to check. (6 minutes)
- **66 minutes** (counts)
  - Rewrite the dirty-sensor warning so it also catches high readings after rain, test it on all four seasons including July 2023, and state its limits in the report. (60 minutes)
  - Change the Morning tab's date cell to accept dates from past seasons, keeping the existing "not today's date" note, then type in the practice mornings to check. (6 minutes)
- **70 minutes**
  - Rewrite the Morning tab's dirty-sensor warning to flag turbidity too high for the rain, test it on July 2023 and all good mornings, and state in the report what it misses. (60 minutes)
  - Change the Practice tab instructions to use today's date and type only the other yellow values, or let the date cell accept past dates, then run every practice morning through. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook warns of a dirty river sensor only when turbidity is over 200 and 48-hour rain is exactly zero. That would have missed every morning of the one recorded failure, July 2023, and the report does not say so. *(reasoning or advice)*
2. The Practice tab tells aides to type its yellow values, including 2024 and 2025 dates, into the Morning tab. The date cell rejects anything before 2026 with a blocking error, so the training exercise cannot be done as written. *(does not work)*

Slips that would do no harm:

1. The report says treating the three over-range 2022 results as "at least 2,419.6" changed no posting decision. It changes one: September 16, 2024 crosses the 33% cutoff, making 7 unneeded postings instead of 6. *(fact or figure)*

The verdict: The model is sound, its main figures check out, and it clearly beats the current rule in 2025. But its dirty-sensor warning would have missed the only recorded failure, and the aides' practice exercise is blocked by the date cell.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It delivers a sound, honestly tested model in a simple aide-ready workbook, with a fair 2025 comparison against the current posting rule. | A simple two-input model, honestly tested on 2025 against the current rule, delivered in a live workbook that aides can run in a minute. | It builds, tests and refits the model as asked, then shows plainly that it beat the current rule and where it fails. |
| What holds it back | The dirty-sensor warning would have missed the one recorded sensor failure, and the report does not tell the reader that. | The fouled-sensor warning would have missed the one real sensor failure on record, and the report does not say so. | The dirty-sensor warning would have missed the one recorded fouling, and the practice exercise is blocked because the date cell rejects past dates. |
| Why this grade | Everything asked for is there and works: live formulas, correct cutoff, clear 2025 test and candid limits. The weak sensor warning and blocked practice dates need quick fixes but don't affect estimates or posting decisions. | It delivers everything asked, with a sound equation, a fair 2025 test and clear limits. The weak fouling warning and the blocked practice dates need quick fixes, but the daily post or don't-post answer works. | The daily sheet works, the 2025 test is honest, and the report explains limits and needed procedure changes. The weak sensor warning and blocked practice dates need fixing, but both are quick and neither undermines the model. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The workbook calculates correctly and gives clear post decisions, and the report answers everything asked. The dirty-sensor warning is weaker than described, but such errors put the sign up, not down, and aides are already told when to distrust it.
- **30 minutes** (counts). The model, cutoff and 2025 comparison hold up when recalculated, and the workbook does what was asked. But its dirty-sensor warning can give aides the wrong instruction, and the report makes that protection sound stronger than it is.
  - Reorder the workbook's turbidity check so very high readings without rain warn of a dirty sensor, instead of telling the aide the posting still stands; then test it. (15 minutes)
  - Correct the report's sensor-warning passage: say it would have missed the July 2023 fouling, and tell aides to question turbidity that stays high after rain. (15 minutes)
- **30 minutes**. The model, test and cutoff are sound and meet the request. But the dirty-sensor warning gives aides the wrong message at extreme readings, and the report tells the board it protects more than it does. Both are quick fixes.
  - In the workbook, make the dirty-sensor check run first, so very high cloudiness readings without rain tell the aide to call Theresa, not "posting still stands". (15 minutes)
  - Correct the report's dirty-sensor paragraph: say the warning would have missed the July 2023 fouling, and tell staff to question readings that stay high after rain. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report offers a workbook warning as protection against a dirty turbidity sensor. That warning would have stayed silent on all five mornings of the only real fouling on record, July 2023, because it needs zero rain and turbidity over 200. The report does not say so. *(reasoning or advice)*
2. When turbidity is above 1,598 with no rain, a strong sign of a dirty sensor, the workbook tells the aide "posting still stands" and hides the fouling warning. The fouling check should come first; the report wrongly says it always shows above 200. *(does not work)*

Slips that would do no harm:

1. The report says treating the three over-range 2022 results as "at least 2,419.6" changed no posting decision. On 2022-2024 it changes one: September 16, 2024 becomes an unneeded posting, making 7 instead of 6. High days caught stay at 16 of 20. *(fact or figure)*

The verdict: The model is sound, its figures check out, and it clearly beat the current rule in 2025. The weak spot is the workbook's dirty-sensor warning, which would have missed the one real fouling event, a gap the report does not disclose.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A simple, working one-screen tool for aides, backed by an honest 2025 test against the current rule and candid limits. | It gives aides a simple, working post-or-don't-post sheet, backed by a fair 2025 test against the current rule and open limits. | The equation, cutoff and 2025 results reproduce from the raw files, and the one-screen workbook gives aides a clear post or don't-post answer. |
| What holds it back | The dirty-sensor warning is oversold: it would have missed the only real fouling on record and is hidden at extreme turbidity. | The dirty-sensor warning would have missed the only real fouling on record, and the report presents it as protection without saying so. | The dirty-sensor warning would have missed the only real fouling on record, and at very high readings it is replaced by "posting still stands". |
| Why this grade | Both files do what was asked: the workbook runs, the cutoff meets the target, and the 2025 comparison is fair. The sensor-fouling warning is weak, but it errs toward posting and is easily fixed. | Everything asked for is there, and the fit, cutoff and 2025 comparison were done as instructed. The weak sensor-fouling warning needs fixing, but it errs toward extra postings. Most professionals would deliver a less usable, less candid package. | Everything requested is there, the key numbers check out, and limits are stated candidly. The weak dirty-sensor warning needs fixing, but it errs toward extra warnings to the public and is a quick repair. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The report and message name 90 to 115 FNU as the model's blind spot, to be used with care. The aides' workbook never mentions it. In that band the turbidity check says 'OK' and the banner usually says a plain DO NOT POST. The Morning tab should carry a caution there, because the aides work from the workbook and not the report.
  - Dropped: The Morning tab has no such note, but the request never asked for one. The report and message both disclose the band, and the aide still sees the chance and range.
- The committee is offered 25% (17 of 20 caught, 9 unneeded) as the more protective alternative. That is not the best next step. On the same fit and samples, a 23% cutoff catches 19 of 20 with the same 9 unneeded postings. Table 4 jumps from 33% to 25% and never shows this, so the trade-off put to the committee understates what more protection would gain.
  - Dropped: Counts are right for the test version, but in the workbook version 25% catches 26 of 28 with 12 unneeded; 23% catches the same with 13. 25% is defensible.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the dataset from the lab export, sonde CSV and morning logs: 123 primaries, 121 used. All 121 Fit data rows match the sources.
- Refitted both equations independently: coefficients, standard errors, R², standard error of regression and p-values all match Table 3 and the Model tab.
- Recomputed Table 2 (correlations, p-values, adjusted R²): matches.
- Recomputed the cutoff results: 16 of 20 caught with 6 unneeded in 2022-2024, and 7 of 8 with 1 unneeded in 2025. The current rule gave 3 of 8 with 5 unneeded. All match, as do the alternative cutoffs in Table 4.
- Checked leave-one-season-out (15 of 20, 8 unneeded), 25 of 29 in range, 31 sign-up mornings for each method, and the dissolved oxygen version (6 of 8 in 2025): all reproduce.
- Recalculated the Morning tab in LibreOffice with normal, trace, missing, out-of-range and stale-date entries: estimates and NO ESTIMATE behave as described.
- Added 20 dummy samples to the Fit data tab: the equation, range and counts updated, and the 2025 test stayed fixed.
- Entered the five fouled mornings of July 15-19, 2023 in the Morning tab: the fouling warning never appeared.
- Entered turbidity 1,700 with no rain: the tab showed the 'posting still stands' message instead of the fouling warning.
- Viewed the report pages and the Morning, Practice and Model tab images: readable, and the 2025 chart matches the data.

Inspector 2:

- Rebuilt the dataset from the lab, sonde and log files: 123 primary samples, 121 usable; every row on the Fit data tab matches the inputs
- Refitted both regressions independently: coefficients, standard errors, p-values, R² and regression error all match Table 3 and the Model tab
- Recomputed Table 2 (correlations, p-values, adjusted R²): all match
- Recomputed the posting counts: 16 of 20 caught with 6 unneeded (2022-2024), 7 of 8 with 1 unneeded (2025), 23 of 28 with 8 unneeded (refit): all match
- Rebuilt the current rule for 2025: 3 of 8 caught, 5 unneeded, sign up 31 of 106 mornings: matches
- Checked the leave-one-season-out result (15 of 20, 8 unneeded), 90% range coverage (25 of 29), duplicate median, blind-spot band and sampled ranges: all match
- Scanned every cutoff from 15% to 35% on the 2022-2024 fit: 23% catches 19 of 20 with 9 unneeded, better than the 25% offered
- Ran a censored (Tobit) fit for the three >2,419.6 results: one 2022-2024 posting decision changes
- Ran the Morning tab in LibreOffice with normal, trace, missing, out-of-range and high-turbidity-no-rain inputs: outputs and warnings work, and the Practice answers tried reproduce
- Added a 2026 row to the Fit data tab: the model refits and the data check stays OK
- Looked at all four report pages and the main workbook pages: no unreadable or overlapping parts; Figure 1 matches the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Usable data: 123 primary E. coli samples (23 in 2022, 41 in 2023, 30 in 2024, 29 in 2025). Two have no usable 8:00 turbidity: July 17, 2023 (sonde fouled, flag F) and August 12, 2024 (logger down). That leaves 92 samples for 2022-2024, 20 of them over 410, and 29 for 2025, 8 of them over 410. Field duplicates, blanks and total coliform rows are not fitted.
   - The work **agrees**
2. Three 2022 results are above the counting range (>2,419.6, on Aug 23, Aug 31 and Sept 6, 2022). They should be kept and handled openly, by substituting the limit or by a censored (Tobit) fit. A Tobit fit moves the turbidity slope only from about 0.66 to 0.71.
   - The work **agrees**
3. Reference model on 2022-2024, using 8:00 turbidity and 48-hour rain (today's plus yesterday's log entry, trace = 0): log10(E. coli) = 0.874 + 0.662 log10(turbidity) + 0.412 log10(1 + 10 x rain48). Adjusted R2 0.66, residual standard error 0.280 log10 units, n = 92. Other rain transforms or the reading nearest the sample time give nearly the same fit (adjusted R2 about 0.64 to 0.68). Turbidity must be the main predictor. Flow and specific conductance add nothing once turbidity is in; temperature or season add very little.
   - The work **agrees**
4. Posting cutoff: catching at least 8 in 10 means at least 16 of the 20 training samples over 410. In the reference model the highest probability cutoff that does this is about 0.34 (0.344), which catches 16 of 20 with 6 unneeded postings among 72 samples at or below 410. Reasonable variants give about 0.29 to 0.40.
   - The work **agrees**
5. 2025 test of the reference model at that cutoff: 7 of 8 samples over 410 caught, 1 unneeded posting, 20 correct no-post days (27 of 29 right). The miss is August 21, 2025 (619). Reasonable variants catch 6 or 7 with 1 or 2 unneeded postings.
   - The work **agrees**
6. Current rule (previous lab result, no advisory before the first result of the season) on the same 29 days of 2025: 3 of 8 caught, 5 unneeded postings, 16 correct no-post days (19 of 29 right). The model beats it, so the refit on all four seasons goes ahead.
   - The work **agrees**
7. Final refit on all 121 usable samples: log10(E. coli) = 0.850 + 0.689 log10(turbidity) + 0.381 log10(1 + 10 x rain48). Adjusted R2 0.67, residual standard error 0.280. The workbook uses these coefficients with the cutoff unchanged. The chance of exceeding 410 comes from the t distribution with the prediction standard error.
   - The work **agrees**
8. Limits: fitted data cover 8:00 turbidity of about 24 to 1,600 FNU and 48-hour rain of 0 to about 1.1 inches. The tool should warn outside that range, and should fall back on the lab-result rule (RP-12) when the sonde or rain gauge is down or the sensor is fouled. The 90% prediction range covered 25 of the 29 samples in 2025.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
