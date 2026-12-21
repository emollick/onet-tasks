# Model wetland water levels for board settings

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16332

> **O\*NET task:** Perform mathematical modeling of underground or surface water resources, such as floodplains, ocean coastlines, streams, rivers, or wetlands.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and calibrate a daily water budget model of a restored wetland, then use it to recommend how high to set the outlet boards. |
|:---|:---|
| Employer (invented) | Dry Fork Land & Water Trust, Cincinnati, OH |
| To hand over | Excel water budget model and Word technical memo |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **20 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, 15 minutes; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 5 minutes; DeepSeek V4.1 Flash: 55 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-2026-031**  
> **Opened:** Tuesday, February 10, 2026  
> **From:** Jose Hansen, Stewardship (jhansen@dryforklandwater.org)  
> **Assigned to:** Noah Willis, Water Resources  
> **Site:** Kiln Run, Cell 2  
> **Needed by:** Friday, February 20
>
> Hey Noah,
>
> The shrub zone at Kiln Run Cell 2 is still too dry. MW-2 has missed the 26-day standard three years running, so we need to raise the boards before the growing season starts. Before anybody touches them, the mitigation plan wants a daily water budget model behind the decision.
>
> Can you build one for Cell 2, calibrate it to the 2025 logger data, and run it on our 2016-2025 weather record? These are the settings I'd consider:
>
> - leave it alone, 540.50
> - swap a 5 for a 7, 540.67
> - add one 5, 540.92
> - add two 5s, 541.33
>
> I'm after the lowest one that fixes the shrub zone without drowning what we planted there. If none of them works, tell me that.
>
> Two things back, please:
>
> 1. The model as an Excel workbook, with live formulas. I'd like to type in a different crest, curve number or seepage rate and watch the results change.
> 2. A memo in Word, 2 to 3 pages with a couple of charts, saying how the model was built and calibrated, how each setting does year by year, and which one to go with. Address it to Margaret Herrera. She'll send it to the Interagency Review Team with the notice, so write it for them.
>
> Everything's attached: plan excerpt, as-built sheet, stage-storage table, logger file, weather record and Jennifer's field log. Her notes on the April storm are worth a look before you calibrate.
>
> Thanks!  
> Jose

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DFT-1\_daily\_climate\_2016-2025.csv](inputs/DFT-1_daily_climate_2016-2025.csv) · CSV table, 82 KB
- [Kiln\_Run\_As-Built\_Sheet\_4.pdf](inputs/Kiln_Run_As-Built_Sheet_4.pdf) · PDF, 76 KB
- [Kiln\_Run\_C2\_level\_logger\_2025.csv](inputs/Kiln_Run_C2_level_logger_2025.csv) · CSV table, 6 KB
- [Kiln\_Run\_C2\_stage\_storage.xlsx](inputs/Kiln_Run_C2_stage_storage.xlsx) · Excel workbook, 5 KB
- [Kiln\_Run\_Mitigation\_Plan\_excerpt.pdf](inputs/Kiln_Run_Mitigation_Plan_excerpt.pdf) · PDF, 6 KB
- [Kiln\_Run\_field\_log\_2025.xlsx](inputs/Kiln_Run_field_log_2025.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Kiln\_Run\_C2\_daily\_water\_budget.xlsx](output/Kiln_Run_C2_daily_water_budget.xlsx) · Excel workbook, 4.3 MB
- [Kiln\_Run\_C2\_stop\_log\_memo.docx](output/Kiln_Run_C2_stop_log_memo.docx) · Word document, 208 KB

Kiln\_Run\_C2\_stop\_log\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Kiln_Run_C2_stop_log_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Kiln_Run_C2_stop_log_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jose,
>
> I've built the water budget workbook and a 3-page memo to Margaret Herrera. **Go with 540.92 ft: add one 5-inch log.** It's the lowest of your four settings that fixes the shrub zone without drowning it, and a spare log is in the barn.
>
> | Crest (ft) | Years MW-2 makes 26 days (need 5 of 10) | Years shrub edge is under water over 14 days (max 2) |
> |---|---|---|
> | 540.50 | 0 | 0 |
> | 540.67 | 1 | 0 |
> | **540.92** | **7** | **0** |
> | 541.33 | 8 | 3 |
>
> **Before you send it**
> - **April storm:** Jennifer's notes show the grate was plugged, so I left April 2–8 out of the calibration. The model then tracks the logger to about 0.03 ft.
> - **Seepage:** it fits at 0.15 in/day, about four times the plan's 0.034. The review team will probably ask why, and I don't know the cause. With the plan's original numbers, 540.67 would have looked good enough.
> - **Dry years:** MW-2 still misses in 2020, 2021 and 2023 weather at 540.92. No setting on your list fixes 2021 or 2023.
> - **A setting not on your list:** seven 5-inch logs with no 7-inch gives 540.75. It passes in exactly 5 years, three of them by only 2 or 3 days. The plan asks for the smallest change that works, so the memo explains why I don't trust it.
> - **Grate checks:** every run assumes a clean grate. The memo recommends checking it within two days of any storm of 1 inch or more.
>
> **Please confirm**
> - I took the 2023 and 2024 MW-2 misses from your work order; I only had 2025 data.
> - The memo is dated "February 2026" and says the boards go in after the notice is sent and before April 5. Change either if that's wrong.
> - I assumed the pool started 2016 at 540.50. Starting half a foot lower costs 540.92 one year (6 of 10), and it still passes.
>
> **Using the workbook:** type in the yellow cells on the Dashboard. Setting E is a free slot for any crest, and a caution appears if your inputs stop matching the 2025 logger. The Sensitivity sheet holds saved results and doesn't update. I checked the recalculation in LibreOffice, not Excel.
>
> Files are in output/:
> - Kiln_Run_C2_daily_water_budget.xlsx
> - Kiln_Run_C2_stop_log_memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | 45 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The model works, matches the 2025 water levels and supports adding one 5-inch board. The known slips, a slightly narrow test range, loose wording about the logger and a wrong source label, do not change that choice.
- **Nothing** (the middle answer). The model works, matches the 2025 water levels, and clearly supports adding one 5-inch board. The known slips, a slightly narrow range, loose logger wording and one wrong source reference, change neither the choice nor what anyone does.
- **Nothing**. The model works, matches the 2025 measurements, and its recommended board height passes in every input pair I tried that fits the measurements. The known slips in a range, a logger remark and a source note change nobody's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Rerun the model on finely spaced input pairs that fit the logger, correct the two ranges in the memo table, and update the workbook's sensitivity sheet and related wording to match.
- **45 minutes** (counts). Rerun the curve number and seepage tests in finer steps, correct the ranges in memo Table 2 to 0–4 and 1–5, and add the finer results to the workbook's Sensitivity sheet.
- **45 minutes**. Rerun the model on finely spaced runoff and seepage values that match the 2025 logger, then correct the ranges in the memo's Table 2 and the workbook's sensitivity sheet.

**Confirmed mistakes**

Mistakes that matter:

1. The sensitivity table claims to cover any inputs that fit the 2025 logger, but only a coarse grid was tested. True ranges are 0 to 4 years met at 540.67 ft (not 0 to 3) and 1 to 5 flooded at 541.33 ft (not 2 to 4). *(fact or figure)*

Slips that would do no harm:

1. The memo says the water level logger 'should stay in through 2026', but it was removed for winter on November 19, 2025. It should say the logger must be put back before the season starts. *(fact or figure)*
2. The workbook's Inputs sheet credits the emergency spillway height to plan Table 5-1, which does not list it. It comes from the text of Section 5.1 and as-built Sheet 4. The height itself is right. *(fact or figure)*

The verdict: The model is sound, matches the 2025 logger closely, and correctly supports adding one 5-inch board (540.92 ft). One sensitivity row understates the uncertainty at the neighboring settings, and the memo wrongly implies the logger is still in the pool; neither changes the recommendation.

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
| What it does best | A live, well-calibrated daily model leads to a clear, correct board setting, with the plugged-grate storm properly excluded and the choice stress-tested. | It excludes the plugged-grate storm, calibrates tightly to the logger, and reaches a well-tested choice of 540.92 ft in a workbook that really recalculates. | It excludes the plugged-grate storm, calibrates closely to the logger, and gives a clear, well-tested crest choice backed by a live workbook. |
| What holds it back | One sensitivity row claims to cover every input pair fitting the logger, but only a coarse grid was tested, so its ranges are slightly narrow. | The sensitivity table claims to cover every input pair that fits the logger, but only a coarse grid was run, so two ranges are too narrow. | The sensitivity table claims to cover every input pair that fits the logger, but a coarse grid understated two ranges sent to regulators. |
| Why this grade | The workbook recalculates properly when inputs change, and the memo gives regulators everything the plan requires in three pages. The overstated sensitivity ranges and small wording slips do not change the recommended 540.92 ft setting. | The recommended setting is right and well supported, and the live model responds correctly to new inputs. The memo gives regulators everything the plan requires in three pages. The confirmed errors are small and do not change the decision. | It answers the question correctly, avoids the plugged-grate trap, and delivers a working model and a concise memo meeting the plan's rules. The understated ranges need correcting, but 540.67 still fails and 540.92 remains the choice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The working model is sound, matches the 2025 readings and clearly supports adding one 5-inch board. The memo openly covers the closer 540.75 option, and its small slips in wording and ranges don't change the decision.
- **Nothing** (the middle answer). The model is live, matches the 2025 readings closely and clearly supports adding one 5-inch board. The memo openly discloses the close alternative, and the attached workbook shows the omitted test. The remaining slips would not change the decision.
- **15 minutes**. The model, calibration and recommended setting hold up. But regulators require the smallest change that works, and the memo shows them only the evidence against a smaller one. Its other slips change nothing anyone would do.
  - In the memo's 540.75 ft paragraph, add the opposite test (7 years met if well water sits slightly higher) and reword why that smaller change is still rejected. (15 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the memo's 540.75 ft paragraph to give both well-level results (2 and 7 years) and the field readings, reword the reason for rejecting it, and add the higher-water test to Table 2.
- **20 minutes** (counts). Rewrite the memo's 540.75 ft paragraph to give both well-level results and the field readings, add the higher-water case to Table 2, and recheck the reason for rejecting it.
- **20 minutes**. In the memo, give both well-water results for 540.75 ft (2 years lower, 7 higher), note the field readings, add the higher case to Table 2, and re-argue the rejection.

### Confirmed mistakes

Mistakes that matter:

1. The memo rejects the smaller 540.75 ft change by citing only the test with lower well water (2 years met). It omits its own opposite test (7 years), although field readings put the well slightly above the pool. Both should be shown. *(missing)*

Slips that would do no harm:

1. Table 2 says "any" inputs that fit the logger give 0 to 3 years met at 540.67 ft and 2 to 4 flooded at 541.33 ft. Only a coarse grid was tested; the true ranges are 0 to 4 and 2 to 5. The recommendation still holds. *(fact or figure)*
2. The memo says the water level logger "should stay in through 2026", but the field log shows it was removed for winter on November 19, 2025. It should say to put the logger back before the boards are changed. *(fact or figure)*

The verdict: The model is sound, matches the 2025 logger closely, and supports adding one 5-inch board (540.92 ft). The memo is clear, but it gives reviewers only the unfavorable test of a smaller 540.75 ft change and slightly understates two uncertainty ranges.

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
| What it does best | It spots the plugged-grate storm, calibrates a fully live daily model to 0.03 ft, and reaches a clear, well-tested stop log choice. | A live, correctly calibrated daily model excludes the plugged-grate storm and supports a clear, tested choice of 540.92 ft. | It leaves the plugged-grate storm out of calibration, fits the logger closely, and reaches a clear, well-tested 540.92 ft recommendation in a live workbook. |
| What holds it back | The memo dismisses the smaller 540.75 ft option using only the unfavorable well-level test, leaving out its own favorable result. | The memo dismisses the smaller 540.75 ft option using only the unfavorable well test, leaving out the favorable one that field readings lean toward. | The memo dismisses the smaller 540.75 ft option using only the unfavorable well-level test, leaving out its own favorable result. |
| Why this grade | The workbook recalculates, the calibration avoids the storm trap, and the recommendation is right among the four settings. Few professionals would test it this thoroughly. The one-sided case against 540.75 ft needs a sentence added before regulators see it. | My separate rebuild of the model gave the same pass and fail counts for every setting. The workbook recalculates properly and the memo is nearly ready to send. One argument is one-sided, but the recommendation among the four settings stands. | The workbook recalculates as asked, the storm trap was caught, and the memo answers every plan requirement in three pages. The one-sided treatment of 540.75 ft needs a sentence added, but the choice among Jose's four settings stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a separate daily water budget in Python from the inputs (Hargreaves-Samani ET, curve number runoff, weir solved for end-of-day level). With CN 80 and 0.15 in/day it reproduced all 120 values in memo Table 1 for the four crests, and the 540.75 ft run.
- Recalibrated to the 2025 logger: best fit CN 80 and 0.15 in/day, RMSE 0.032 ft on 244 days. The plan inputs give 0.26 ft. Both match the memo.
- Repeated the split-sample check: fitting through July 15 gives 80.5 and 0.145 in/day, and a 0.052 ft miss on the rest of the season. Matches.
- Checked the field log and logger: 19 visits, MW-2 within 0.09 ft of the gauge and 0.03 ft above it on average, pool peak 0.84 ft over the crest, 6 days over 541.0 ft, longest logger run 10 days. All correct.
- Checked crests against the board inventory and structure floor: 540.50, 540.67, 540.92, 541.33 and 540.75 ft are all right, and the logs are on hand.
- Reran the Table 2 tests for ET, drainage area, well offset, starting level and seepage limits. They match. The row for 'any pair that fits' does not hold (see mistakes).
- Ran a sub-daily routing check: 540.92 ft still meets the standard in 7 years with 0 flooded, and 541.33 ft still fails on flooding.
- Changed the curve number, seepage and crests in the workbook and recalculated in LibreOffice: results, caution text and lowest-setting line all updated, with no error cells. The water balance closes to 0.
- Looked at all three memo pages and at the Dashboard, Notes and board-check pages of the workbook: readable, and the charts match the tables.

Inspector 2:

- Built an independent daily model in Python from inputs/ (Hargreaves-Samani ET, curve number runoff, level-pool weir). It matched every year-by-year value for all five crests, for MW-2, the shrub edge and MW-1.
- Calibration: RMSE 0.032 ft at CN 80 and 0.15 in/day over 244 days, and 0.26 ft with the plan inputs. Both match the memo. My own best fit was CN 80.06 and 0.148 in/day.
- Holdout check: fitting through July 15 gave CN 80.5 and 0.145 in/day, with a 0.052 ft miss on the rest of the season. Matches.
- Sensitivity sheet: all four 81-cell grids reproduced with no mismatches. The ET, drainage area, start level, well offset and 3x seepage rows in memo Table 2 also reproduced.
- Finer curve number and seepage grid (0.25 CN by 0.0025 in/day): two of the ranges in memo Table 2 are slightly too narrow.
- Workbook recalculated in LibreOffice with changed crests, curve number and seepage: results matched my model, the caution and 'none meets' messages appeared, the water balance closed to zero, and there were no error cells.
- Source facts checked: logger, gauge and well datums, April 2 to 8 grate plugging, August battery outage, board inventory and stack heights, plan standards and section references, trace and missing climate days, and storms of 1 inch or more (7.4 per season). All agree.
- Memo and workbook page images and charts: readable and consistent with the tables. The memo is 3 pages with two charts, addressed to Margaret Herrera for the review team.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 5 minutes**. The crest recommendation is supported, but the follow-up assumes the logger is still installed and could leave the new setting unmonitored.
  - Correct the memo to say the logger was removed for winter and must be reinstalled before the 2026 growing season. (5 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 55 minutes**. The model and the 540.92 ft recommendation are sound, but the memo misstates the logger's winter removal and the sensitivity table understates the fitting-input range. A wrong spillway citation is a minor slip only.
  - Correct the sensitivity table to 0–4 years at 540.67 ft and 1–5 flooded years at 541.33 ft, and note the workbook grid is coarser than the full search. (45 minutes)
  - Say the logger was pulled on 19 November 2025 and must be put back before the 2026 season, not that it stays in through 2026. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommended setting: add one 5-inch board, crest 540.92 ft. It is the lowest listed setting that meets both standards (7.1 saturation in at least 5 of 10 years; 7.2 inundation over 14 days in no more than 2 of 10 years).
   - The work **agrees**
2. Calibration to the 2025 logger (elevation = 538.42 + depth), leaving out the plugged-grate period 4/3 to about 4/9 and the 8/12-8/19 gap: curve number about 79-80 and seepage about 0.13-0.14 in/day (reasonable range 77-82 and 0.11-0.16), RMSE about 0.06 ft. The design values (CN 74, 0.034 in/day) sit about 0.2 ft too high on average, RMSE about 0.25 ft.
   - The work **agrees**
3. Shrub zone saturation at MW-2 (level at or above 541.40 - 1.0 = 540.40 ft for 26+ straight days, Apr 5-Oct 31), years met out of 10 with calibrated inputs: 540.50 = 0; 540.67 = 1 to 3; 540.92 = 7; 541.33 = 8. Longest spells 2016-2025 at 540.92 are about 48, 56, 39, 35, 17, 0, 35, 3, 32, 36 days (CN 79, 0.13 in/day, weir outflow).
   - The work **agrees**
4. Shrub zone inundation (level above 541.0 ft for more than 14 straight days), years out of 10: 0 at 540.50, 540.67 and 540.92 (longest spell about 2 days at 540.92); 4 to 5 at 541.33, which fails the limit of 2. Longest spells at 541.33 are about 22, 6, 11, 24, 2, 0, 25, 0, 0, 17 days.
   - The work **differs, and the work is right**: Independent rebuild at the best fit gives 3 flooded years at 541.33 ft; 2016's long spell needs a higher starting pool.
5. Emergent zone at MW-1 (level at or above 540.70 - 1.0 = 539.70 ft) meets the 26-day standard in all 10 years at every setting with calibrated inputs.
   - The work **agrees**
6. Measured 2025 spell from the logger: MW-2 threshold met for 10 straight days (Apr 5-14), inflated by the plugged grate, so it misses 26 days; MW-1 threshold met for 50 straight days, so it passes.
   - The work **agrees**
7. Sensitivity: 540.92 still passes with CN 76-82 at 0.13 in/day (6 to 8 years) and with 0.10 in/day (8 years), and is marginal at 0.17 in/day (4 to 5 years). With the uncalibrated design inputs 540.67 would wrongly appear to pass (8 years), so the calibration drives the choice.
   - The work **agrees**
8. A crest of 541.08 ft (one added 7-inch board) also meets both standards with calibrated inputs, but plan Section 9.2 calls for the smallest adjustment, so 540.92 stands.
   - The work **does not give this**: 541.08 ft was not among the requested settings; the workbook's free slot can test it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
