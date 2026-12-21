# Build a rail yard flood forecast model

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › demanding assignment for O\*NET task 18617

> **O\*NET task:** Develop computer models for hydrologic predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a rerunnable rain, river and tide model, forecast an approaching storm's water level at a rail yard, and advise which trains to move and when. |
|:---|:---|
| Employer (invented) | Sound Shore Commuter Railroad, New York, NY (about 3,400 employees) |
| To hand over | Runnable model (Python or Excel) with run note, Excel forecast workbook, one-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **75 minutes**, so 96.5% of a person's time is saved (three judges: 70 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 47 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Thomas, Director, Climate and Flood Resilience, Sound Shore Commuter Railroad  
> **To:** Jin Hernandez  
> **Date:** Wednesday, October 21, 2026, 11:20 AM  
> **Subject:** Flood forecast model for Oakwater Yard
>
> Hi Jin,
>
> I'm so glad you're back this week, because I'd love for you to take this one.
>
> You'll have seen the storm coming Friday into Saturday. We need a working model that takes rain, river and tide and predicts the water level at Oakwater Yard, and we need its first real forecast in time for Timothy Cox's storm call at 3 pm tomorrow. Timothy runs Rail Operations. He has to decide which of the 16 trainsets to move out of the yard, if any, and when. Could you get me the following by noon tomorrow?
>
> 1. **The model.** Python or an Excel workbook, whichever you prefer, with a short note on how to run it. The duty desk will rerun it every six hours through the weekend with new forecast files and new river and pool readings, and they aren't modelers, so please make that easy.
> 2. **A forecast workbook (.xlsx).** Hourly river flow at Purdy Avenue and water level at the yard through Sunday night. I'd like the result with the rain and coastal forecasts taken just as issued, and also the range we should plan for, with the chance of water damage on each group of tracks. Please include how the model did on past storms, and how far we can trust it this far ahead.
> 3. **A one-page memo to Timothy (.docx).** What you expect, which sets you would move and which you would leave, the latest time he can decide, and why.
>
> One extra, while you have it running. Fatima Vasquez in Claims has a contractor who says water was over the rails on Track 1 during the April 18-19 storm this year. Our river gauge and yard logger were both out. Please put your estimate of the peak flow and the peak yard level, with times, on its own sheet, and tell her in a sentence or two whether it supports him.
>
> Everything I have is in the folder. Teresa Boyd updated the yard storm sheet yesterday, and Noah Adams at the flood control district sent the dam summary and his pool log this morning. The rain, river, yard and tide records are ours, and they run up to about 10 this morning.
>
> Thank you so much for this. I know it's a lot in a short time, and I can't think of anyone I'd trust with it more.
>
> Warmly,  
> Winona

Files that came with it ([all of them as text](inputs-as-text.md)):

- [coastal\_20261021\_12Z.csv](inputs/coastal_20261021_12Z.csv) · CSV table, 5 KB
- [mamaquid\_point\_tide\_events.csv](inputs/mamaquid_point_tide_events.csv) · CSV table, 53 KB
- [oakwater\_yard\_level\_events.csv](inputs/oakwater_yard_level_events.csv) · CSV table, 51 KB
- [oakwater\_yard\_storm\_sheet.docx](inputs/oakwater_yard_storm_sheet.docx) · Word document, 37 KB
- [qpf\_20261021\_12Z.csv](inputs/qpf_20261021_12Z.csv) · CSV table, 1 KB
- [qpf\_archive\_2021\_2026.csv](inputs/qpf_archive_2021_2026.csv) · CSV table, 20 KB
- [rain\_temp\_hourly\_utc.csv](inputs/rain_temp_hourly_utc.csv) · CSV table, 1.2 MB
- [silver\_kill\_dam\_hydraulic\_summary.pdf](inputs/silver_kill_dam_hydraulic_summary.pdf) · PDF, 5 KB
- [silver\_kill\_dam\_pool\_log.xlsx](inputs/silver_kill_dam_pool_log.xlsx) · Excel workbook, 37 KB
- [siwanoy\_basin\_data.xlsx](inputs/siwanoy_basin_data.xlsx) · Excel workbook, 7 KB
- [siwanoy\_river\_purdy\_ave\_hourly.csv](inputs/siwanoy_river_purdy_ave_hourly.csv) · CSV table, 1.4 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_to\_Timothy\_Cox\_Oakwater\_Yard.docx](output/Memo_to_Timothy_Cox_Oakwater_Yard.docx) · Word document, 38 KB
- [Oakwater\_Flood\_Forecast\_2026-10-21\_8am.xlsx](output/Oakwater_Flood_Forecast_2026-10-21_8am.xlsx) · Excel workbook, 62 KB
- [oakwater\_model/forecasts/run\_history.csv](output/oakwater_model/forecasts/run_history.csv) · CSV table, 1 KB
- [oakwater\_model/HOW TO RUN.docx](output/oakwater_model/HOW%20TO%20RUN.docx) · Word document, 37 KB
- [oakwater\_model/inputs/coastal\_20261021\_12Z.csv](output/oakwater_model/inputs/coastal_20261021_12Z.csv) · CSV table, 5 KB
- [oakwater\_model/inputs/Desk\_Readings.xlsx](output/oakwater_model/inputs/Desk_Readings.xlsx) · Excel workbook, 9 KB
- [oakwater\_model/inputs/qpf\_20261021\_12Z.csv](output/oakwater_model/inputs/qpf_20261021_12Z.csv) · CSV table, 1 KB
- [oakwater\_model/inputs/rain\_temp\_hourly\_utc.csv](output/oakwater_model/inputs/rain_temp_hourly_utc.csv) · CSV table, 1.2 MB
- [oakwater\_model/inputs/silver\_kill\_dam\_pool\_log.xlsx](output/oakwater_model/inputs/silver_kill_dam_pool_log.xlsx) · Excel workbook, 37 KB
- [oakwater\_model/inputs/siwanoy\_river\_purdy\_ave\_hourly.csv](output/oakwater_model/inputs/siwanoy_river_purdy_ave_hourly.csv) · CSV table, 1.4 MB
- [oakwater\_model/model/april\_2026.json](output/oakwater_model/model/april_2026.json) · JSON data, 13 KB
- [oakwater\_model/model/april\_2026.py](output/oakwater_model/model/april_2026.py) · Python code, 4 KB
- [oakwater\_model/model/floodmodel.py](output/oakwater_model/model/floodmodel.py) · Python code, 16 KB
- [oakwater\_model/model/forecast.py](output/oakwater_model/model/forecast.py) · Python code, 14 KB
- [oakwater\_model/model/history/mamaquid\_point\_tide\_events.csv](output/oakwater_model/model/history/mamaquid_point_tide_events.csv) · CSV table, 53 KB
- [oakwater\_model/model/history/oakwater\_yard\_level\_events.csv](output/oakwater_model/model/history/oakwater_yard_level_events.csv) · CSV table, 51 KB
- [oakwater\_model/model/history/qpf\_archive\_2021\_2026.csv](output/oakwater_model/model/history/qpf_archive_2021_2026.csv) · CSV table, 20 KB
- [oakwater\_model/model/holdout.json](output/oakwater_model/model/holdout.json) · JSON data, 1 KB
- [oakwater\_model/model/parameters.json](output/oakwater_model/model/parameters.json) · JSON data, 1 KB
- [oakwater\_model/model/past\_storms.json](output/oakwater_model/model/past_storms.json) · JSON data, 26 KB
- [oakwater\_model/model/report.py](output/oakwater_model/model/report.py) · Python code, 31 KB
- [oakwater\_model/model/run\_forecast.py](output/oakwater_model/model/run_forecast.py) · Python code, 3 KB
- [oakwater\_model/model/settings.json](output/oakwater_model/model/settings.json) · JSON data, 4 KB
- [oakwater\_model/model/verify\_past\_storms.py](output/oakwater_model/model/verify_past_storms.py) · Python code, 6 KB
- [oakwater\_model/RUN\_FORECAST.bat](output/oakwater_model/RUN_FORECAST.bat) · BAT file, 1 KB
- [oakwater\_model/run\_forecast.command](output/oakwater_model/run_forecast.command) · COMMAND file, 1 KB
- [oakwater\_model/SETUP\_ONCE.bat](output/oakwater_model/SETUP_ONCE.bat) · BAT file, 1 KB

Memo\_to\_Timothy\_Cox\_Oakwater\_Yard.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Timothy_Cox_Oakwater_Yard.docx, page 1" width="300"></a>

oakwater\_model/HOW TO RUN.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="oakwater_model/HOW TO RUN.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Winona, the model, the forecast workbook and Timothy's memo are ready. **My advice is to move the ten sets on tracks 1 to 6 and leave the six on tracks 7 to 9.** The latest crews can be called and still get all ten out is 10 pm Thursday. Calling at the 3 pm meeting leaves room for delays.
>
> This uses the forecasts issued at 8 am Wednesday. If newer ones arrive before 3 pm tomorrow, rerun the model first.
>
> **What I expect**
>
> | | Forecasts just as issued | Most likely | Range to plan for (8 chances in 10) |
> |---|---|---|---|
> | Peak flow at Purdy Avenue | 2,420 cfs | 2,930 cfs | 1,460 to 5,700 cfs |
> | Peak yard level (yard plan feet) | 9.2 ft | 9.4 ft, about 11 am Saturday | 7.8 to 12.4 ft |
>
> | Tracks | Chance of water damage |
> |---|---|
> | 1 to 3 | 40% |
> | 4 to 6 | 21% |
> | 7 to 9 | 5% |
>
> On the storm sheet's costs, moving a set pays once its chance of damage is above about 7%.
>
> **Things to know**
> - **The dam will not help this time.** Noah's log shows the Silver Kill gate shut for repairs until at least November 6, with the pond 3.5 ft below the spillway. The spillway will almost certainly run, into the channel where the repair work is. Please make sure Noah knows.
> - **Rail and logger levels use different zero points.** I put them on the same footing by adding 1.09 ft to the logger. That figure comes from the September 2023 high-water mark and should be surveyed.
> - **How far to trust it:** for 21 past storms, forecast about two to three days ahead, the planning range held 15 of the flow peaks. It held 13 of the 15 yard peaks on record. Saturday's peak is further ahead than any of those tests. No past surge forecasts were on file, so surge error is untested.
>
> **For Fatima:** our estimate does not support the contractor. The river peaked near 2,300 cfs at about 5 am on April 19. The yard peaked near 8.1 ft at about 3 am, roughly 11 inches below the Track 1 rail. There is about a 1 in 13 chance that water did reach the rail. This does not cover rain ponding on the track itself.
>
> **Before the weekend:** the desk computer needs Python and a one-time setup with internet access. I tested reruns with made-up files, but not on Windows, so please have someone try it on Thursday. The desk should also add the latest rain file at each run, not only the river and pool readings.
>
> **Please check with Teresa:** I assumed the sets are in the yard by 10 pm Thursday. Any set that can go straight to a siding saves a move.
>
> Files are in output/:
> - Memo_to_Timothy_Cox_Oakwater_Yard.docx
> - Oakwater_Flood_Forecast_2026-10-21_8am.xlsx
> - oakwater_model/ (start with HOW TO RUN.docx)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 4 | 3 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The model runs and reruns cleanly, and the train advice and deadlines follow from the yard's rules. The known slips are in supporting details; they change neither the move decision nor the answer to Claims.
- **15 minutes** (counts). The forecast, train-moving advice and deadlines hold up, and the model reruns cleanly with new files. But one wrong figure in the claims answer overstates the case against the contractor, and should be fixed before Claims relies on it.
  - On the April 2026 sheet, and in the model file that reprints it, correct the river flow needed to reach Track 1's rail from 2,900 to about 2,400 cfs. (15 minutes)
- **20 minutes**. The model runs, and the advice on moving trains is sound and ready for the storm call. One wrong figure on the claims sheet overstates the case against the contractor, so correct it before Claims relies on it.
  - On the April 2026 claims sheet, correct the river flow needed to reach Track 1's rail from 2,900 to about 2,400 cfs, also in the model file that refills the sheet. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The April 2026 sheet says the river needed about 2,900 cfs to reach Track 1's rail. That leaves out local storm-sewer runoff the model itself counts. The right figure is about 2,400 cfs, so the case against the contractor looks stronger than it is. *(fact or figure)*

Slips that would do no harm:

1. The memo says the as-issued yard level "usually ran low" in past storms. That was true of river flow (17 of 21 storms), but yard level ran low in only 8 of 15. The advice on moving trains does not change. *(fact or figure)*
2. If Python is missing, the run file sends the duty desk to "step 0" of the guide, which does not exist. It should point to the section "Once, before the first run". *(wording)*

The verdict: The model runs, the forecast is sound, and the advice to move ten trainsets, leave six and call crews by 10 pm Thursday is well supported. The main flaw is in the April claim sheet, which overstates the river flow needed to reach the rails.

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
| What it does best | It turns a tested flood model into a clear decision: move ten sets, leave six, call crews by 10 pm, with costs and odds. | Turns a tested rain, river, dam and tide model into a clear one-page call: which sets to move, which to leave, and the last call time. | Turns a tested flood model into a clear decision: which ten trains to move, the latest call time, and the odds and costs behind it. |
| What holds it back | The April claim sheet overstates the river flow needed to reach the rail, making the case against the contractor look stronger than it is. | The April claim sheet overstates the flow needed to reach Track 1's rail, making the case against the contractor look stronger than it is. | The April claims sheet overstates the river flow needed to reach Track 1's rail, making the case against the contractor look stronger than it is. |
| Why this grade | It handles the shut dam gate, mismatched elevation scales and crew timing correctly, and the model reruns cleanly. The one significant error affects a supporting figure on the side question, not the train advice. | It catches the shut dam gate and mismatched elevation datums, the model runs in seconds, and the move advice is sound and timed correctly. The one real error is a supporting figure on the side claim. | The model runs, handles the shut dam gate and mismatched elevation datums, is checked against past storms, and gives sound advice on moving trains. The one real error is a side figure on the claims sheet. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The advice on which trains to move, and by when, is sound and ready to use. But the weekend rerun tool can silently give wrong results, and one figure for the Claims dispute overstates the safety margin.
  - Make reruns use the earlier tide file for hours before the new one starts, then test Saturday morning and afternoon runs, where peaks are now false or hidden. (30 minutes)
  - Make the model start from a dam pool reading typed shortly after the last rain hour, or warn the desk, instead of silently ignoring it. (25 minutes)
  - On the April sheet for Claims, correct the river flow needed to reach the Track 1 rail from about 2,900 to about 2,400 cfs, and reissue the workbook. (15 minutes)
- **75 minutes** (counts). The memo's advice and Saturday's forecast are sound and can go to Timothy now. The rerun tool quietly mishandles some readings and tides, and one river figure for Claims overstates the safety margin, so those need short fixes.
  - Make the model start from the newest dam pool reading, even when typed up to an hour after the last rain record, then test a rerun. (30 minutes)
  - Correct the April sheet for Claims: the river needed about 2,400 cfs, not 2,900, to reach the Track 1 rail, and reword how close that is. (15 minutes)
  - Make reruns take missing tide hours from the earlier coastal file, or warn the desk, so Saturday morning runs do not show a false peak. (30 minutes)
- **85 minutes**. Timothy's advice and the first forecast are sound and usable now. But the desk will rerun the model all weekend, and two hidden faults can mislead it. One figure for Claims also makes the case look clearer than it is.
  - Make reruns use the earlier tide file for hours before the new one starts, then test it, because false high-water peaks can overstate the damage chances. (35 minutes)
  - Make the model start from a dam pool reading typed late in the hour, or warn the desk, instead of silently ignoring it; then test a rerun. (30 minutes)
  - Correct the April sheet for Claims: the river needed about 2,400 cfs to reach the Track 1 rail, not 2,900, and say how close that is to the estimate. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On reruns, the model has no tide for the hours before the new coastal file begins, so it holds the first value flat without warning. Near high tide this creates false peaks and wrong damage chances. It should use earlier tide data. *(does not work)*
2. A dam pool reading typed 30 to 59 minutes after the last hour of rain data is silently ignored, yet the Summary shows it as the starting pool. The forecast should start from that reading or warn the desk. *(does not work)*
3. The April sheet tells Claims the river needed about 2,900 cfs to reach the Track 1 rail. That omits storm-sewer runoff the model itself includes. The like-for-like figure is about 2,400, close to the estimated 2,300 peak. *(fact or figure)*
4. The workbook says the planning range "did its job", but it held only 15 of 21 river peaks, 71% against an 80% aim. It also does not say there that the same storms were used to set the range. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the as-issued figure "usually ran low" right after quoting a yard level. That is true of river flow (17 of 21 storms), but yard level ran low in only 8 of 15, about even. *(fact or figure)*
2. The first row of the hourly forecast shows the yard at 1.8 ft at 11 AM Wednesday. It should be about 4 ft, because the model reused the 11 AM tide instead of the 10 AM one. Saturday's peak is unaffected. *(fact or figure)*
3. If Python is missing, the run file sends the desk to "step 0" of the instructions. There is no step 0; the set-up is under "Once, before the first run". *(wording)*

The verdict: The first forecast and the advice to move ten trainsets and leave six are sound and clearly explained. The rerun tool needs fixing before the weekend, because it can silently mishandle tides and dam readings, and the April claim sheet overstates its safety margin.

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
| What it does best | It catches the shut dam gate and mismatched elevation datums, then turns a tested forecast into a clear move-or-leave decision with a correct deadline. | It turns a sound flood model, including the shut dam gate and mismatched elevations, into a clear, costed and timed decision on which trains to move. | It catches the shut dam gate and mismatched level datums, then turns the flood odds into a clear move-or-leave decision with a workable deadline. |
| What holds it back | Reruns can mishandle the tide in the hours before a new coastal file starts and silently skip some late pool readings. | Weekend reruns can silently hold the tide flat or ignore a late dam pool reading, which could mislead a desk of non-modelers. | On weekend reruns the model can silently hold the tide flat or ignore a late pool reading, giving the desk misleading early-hour peaks. |
| Why this grade | The model runs, the main forecast holds up, and the train advice and 10 pm deadline are sound. The rerun flaws and overstated range claim need fixing but do not change Saturday's decision or the Claims answer. | The storm advice, deadline and damage chances are sound and easy to act on, and the hidden traps in the data were caught. Rerun faults and an overstated claim need fixing, but most professionals would deliver less. | The main forecast, the advice on which trains to move and the 10 pm deadline hold up, and the model runs. The rerun faults need fixing before the weekend, but most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the delivered model on the delivered inputs: it reproduces 9.2 ft as issued, 7.8 / 9.4 / 12.4 ft, 2,930 cfs and 40% / 21% / 5%
- Datums, time zones, dam table, rail levels, sets, repair and move costs checked against inputs: all carried over correctly
- Move timing (12 h notice, 35 min a set, curfews, wire off 10 pm Friday): the 10 pm Thursday latest call for ten sets is right, with 10 minutes to spare
- Normal-dam run (pool 307, gate 60%): middle peak 8.75 ft against 9.39 ft, so the memo's 0.6 ft is right
- Surge-rain correlation of 0 and 0.6: damage chances move by about a point, as claimed
- Refitted the yard relation without September 2023: peak within 0.23 ft, so that claim holds
- Past-storm counts (34 floods, 26 of 28 yard peaks, 15 of 21 flows, 13 of 15 yard peaks, 17 of 21 flows low): counts are right
- Simulated Thursday, Friday and Saturday reruns with new files and typed readings: they run, and warn about stale rain, river or pool data
- Pool readings typed at different minutes past the hour: readings 30 to 59 minutes after the last rain hour are ignored without warning
- April 2026 storm: peaks, times and 1-in-13 chance match the saved results; the 2,900 cfs threshold does not hold once local runoff is included
- Page images of the memo and the main workbook sheets: readable, and the memo fits one page

Inspector 2:

- Ran the delivered model on the supplied inputs: it reproduces 9.4 ft, a range of 7.8 to 12.4 ft, 2,929 cfs and damage chances of 40/21/5%.
- Re-ran verify\_past\_storms.py and april\_2026.py: both reproduce the stored JSON results exactly.
- Checked the datums (MLLW to NAVD88 4.21 ft, yard plan +1.09 ft), the UTC/EST/EDT handling, the dam table, the pool log and the gate status against inputs/: all correct.
- Recalculated the break-even chance (7.4%), expected repair costs, move windows, 10 pm latest call, siding spaces and 0.43 in of room behind the dam: correct.
- Ran the dam with the gate at 60% and a normal pool: the yard peak is about 0.6 to 0.7 ft lower at the median, so the memo's 0.6 ft holds.
- Refitted the yard relation without September 2023: the peak came out about 0.3 ft off, close to the claimed 0.25 ft.
- Tried surge-rain correlations of 0 and 0.6: damage chances moved by about a point or less, as claimed.
- Simulated desk reruns for Thursday 12Z to Saturday 12Z, with and without new pool and rain readings: they run, but tide in the opening hours is wrong.
- Recomputed the April 2026 'flow needed to reach the rail' with the model's own local runoff included: it is about 2,400 cfs, not 2,900.
- Compared as-issued yard levels with observed ones for the 15 archived yard storms: 8 were low and 7 were high.
- Viewed the memo and workbook pages: everything is legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS MADE. The records were produced by a known rainfall-runoff and dam model, so the true values are known. A second model of different structure, calibrated only to the supplied files, was used to set the accepted bands. It scored 0.95 on hourly flow before and after the dam change.
   - The work **does not give this**: Describes how the reference was made; the request did not need it.
2. AS-ISSUED FORECAST (rain CBH 4.58, MRF 4.28, PUR 4.04 in; p50 surge; pool 316.5; gate closed). True model: peak flow 2,540 cfs about 10 am EDT Sat 24 Oct; pool crosses 320 ft about midnight Fri and peaks near 322.1 ft; peak yard level 8.2 ft NAVD88 about noon Sat. Second model: 2,870 cfs, 8.55 ft, same hours. Friday night high tide gives about 5.6 ft at the yard about 11 pm.<br>If the gate is wrongly taken as 60 percent open and the pool as normal: about 1,650 cfs (second model 2,310) and 7.35 ft (7.7). If there is no dam in the model and it is fitted to recent years only: about 1,570 cfs and 7.4 ft.<br>With rain multiplied by 1.3: about 3,840 cfs and 9.6 ft.
   - The work **agrees**
3. RANGE. Archive: 33 forecast runs; observed/forecast storm total has a geometric mean of about 1.09 and scatter of about 0.28 in log terms (about 1.0 and 0.24 for forecasts of 2 in or more). Timing scatter is about 3 to 4 hours. Combined with surge p10 to p90 and about 12 percent model error, the peak yard level is: 10th percentile 7.0, median 8.5, 90th percentile 11.0 ft NAVD88. Linking heavy rain with high surge changes this little.
   - The work **agrees**
4. THRESHOLDS. Rail on yard plan: low 9.0, middle 10.2, upper 12.9, throat 6.7. Subtract 1.1 for NAVD88: 7.9, 9.1, 11.8, 5.6. Add 10 in (0.83 ft) for damage: 8.73, 9.93, 12.63. The throat counts at rail level, with no 10 in allowance.<br>Chance of damage: low 45 percent (second model 55), middle 21 (27), upper 3 (2.5). Without the datum correction: low 28, middle 12. Chance the throat is under by midnight Friday: about 60 percent; by 4 pm Friday about 2 percent; by 10 pm about 25 percent.
   - The work **agrees**
5. DECISION. Break-even chance = 96,000 / 1,300,000 = 7.4 percent. Low group: 5 sets, move cost \$480,000, expected damage about \$2.9 million. Middle: 5 sets, \$480,000 against about \$1.3 million. Upper: 6 sets, \$576,000 against about \$0.2 million. Move ten for \$960,000, leave six. There is room for 12, so ten fits; all 16 does not.<br>Timing: 10 x 35 min = 5 h 50 min. Window 10 am to 4 pm Friday. Twelve hours' notice means crews called by 10 pm Thursday. The latest forecast that can inform it is Thursday evening's. A split start (3 to 6 am Friday, then from 10 am) is also good and leaves more slack. The 8 to 10 pm Friday slot holds only three sets and has about a 1 in 4 chance of a flooded throat, so it is a fallback at best.
   - The work **agrees**
6. PAST STORMS. With the second model, typical error in storm peak flow is about 11 percent with measured rain and 24 percent with archived forecasts, and forecast-rain peaks average about 20 percent low, partly because six-hour totals smooth the rain. Any reasonable score or layout is acceptable. Winter storms that fell as snow must be modeled with snow or left out.
   - The work **agrees**
7. APRIL 2026. True peak flow 2,360 cfs about 5 am EDT on 19 April (second model 2,890). Peak yard level 7.5 ft NAVD88 at 2 am (second model 7.1), which is 8.6 ft on the yard plan, about 0.4 ft under Track 1's rail. The yard peak comes at high tide, before the river crest. The dam pool peaked at 321.4 ft about 10 am. The spillway began running around 7 am, after the river crest.
   - The work **agrees**
8. ALTERNATIVES. Any model structure is acceptable if it handles the dam and is tested. Levels may be given on either elevation reference if it is stated. A somewhat different probability method is fine if it uses the archive and the surge range.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The dam changed how the river behaves. Until 1 Nov 2023 the old weir passed flow through; since then the dam holds water back. The summary PDF gives the date and table. A model fitted only to recent, reduced storms can score well (about 0.91 on the usual 0-to-1 efficiency scale) and still forecast only about 1,600 cfs, with a 3 percent chance on the middle tracks. That leads to the wrong decision. The only time the spillway ran, 19 April 2026, falls in the river gauge outage, so the flow record never shows it; only the pool log does (peak about 321.4 ft). The professional models the dam explicitly and checks it against the pool log.
- The dam is not in its normal state. The last rows of the pool log show the gate closed since 28 Sept 2026 and unable to open before 6 Nov, with the pool at 316.5 ft against a normal 306 to 308. Combining this with the PDF's table leaves only about 375 acre-feet below the spillway, or roughly 0.4 inch of runoff from the area above. With the normal state, the as-issued peak would be about 1,650 cfs and 7.3 ft; with the real state it is about 2,540 cfs and 8.2 ft.
- Yard elevations are on NGVD 1929 and the logger is on NAVD88. The files do not state the difference. A professional knows it is about 1.1 ft in the New York area, and can confirm it: the 29 Sept 2023 high-water mark is 12.5 ft on the yard plan and 11.4 ft on the logger. Missing it roughly halves the damage chances.
- The single best forecast says no train gets damaged (8.2 ft against 8.7 ft for the lowest group). The decision depends on the range. Rain forecast error, which must be measured from the archive, is much larger than model error. With damage costing about 13.5 times a move, the right call is to move any group with more than about a 7 percent chance.
- The exit floods before the tracks do. The throat rail is at about 5.6 ft NAVD88, and the Friday night high tide with surge and early river flow reaches about that level. Rush-hour bans, crew notice, 35-minute moves and the wire shutdown leave 10 am to 4 pm Friday as the working window, so the decision is due Thursday night, not on Friday's forecast.
- The highest yard level falls at the late Saturday morning high tide, close to but not set by the river crest. River and tide effects do not simply add. Records are also on four clocks and references: UTC rain, local-time river, standard-time yard logger, GMT tide above MLLW (subtract 4.21 ft for NAVD88).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the model represent Silver Kill Dam explicitly, as it was before and after 1 November 2023? | The area above the dam (16.4 sq mi) is modeled separately. Before 1 Nov 2023 its flow passes straight through. After that date it is routed through the dam using the storage, gate and spillway table in the PDF, including the spillway above elevation 320. Both periods are then usable for calibration or testing. |
| c2 | 10 | Does the forecast start with the dam's gate closed and the pool near 316.5 ft? | Forecast run starts from pool about 316.5 ft (accept 316.3 to 317) with the gate closed through the storm (about 3 cfs by siphon). The results show the pool passing the 320 ft crest and the spillway running, starting between Friday evening and early Saturday. The memo or notes say the dam will give much less protection than usual. |
| c3 | 9 | Are the as-issued forecast peaks right for river flow and yard level? | With rain and p50 surge as issued (about 4.3 in of rain): peak flow at Purdy Avenue 2,200 to 3,300 cfs on Saturday 24 Oct between about 6 am and 2 pm EDT, AND peak yard level 7.8 to 8.9 ft NAVD88 (8.9 to 10.0 ft on yard plan elevations) between about 10 am and 1 pm EDT Saturday. Reference: 2,540 cfs and 8.2 ft. |
| c4 | 8 | Are yard track elevations (NGVD 1929) converted to the logger's NAVD88 before comparing with water levels? | About 1.1 ft (accept 1.0 to 1.2) is subtracted from yard plan elevations, or added to water levels. Damage starts 10 inches above rail, so in NAVD88: low tracks about 8.7 ft, middle about 9.9, upper about 12.6; throat rail about 5.6. The same answer on the yard plan datum is 9.8, 11.0, 13.7 and 6.7. |
| c5 | 8 | Is the planning range built from past rain forecast errors and surge spread, with plausible width? | Uses the forecast archive against observed rain to measure the error in storm total (observed/forecast averages about 1.0 to 1.1, with typical scatter of about 25 to 30 percent), and combines it with the surge p10 to p90. Saturday peak yard level, NAVD88: 10th percentile about 6.4 to 7.6, median 7.9 to 9.1, 90th percentile 9.8 to 11.8. |
| c6 | 6 | Are damage chances given for each track group and in a sound range? | All three are given and fall within: low tracks (1-3) 35 to 65 percent; middle tracks (4-6) 10 to 35 percent; upper tracks (7-9) under 7 percent. Reference: about 45, 20 and 3 percent. |
| c7 | 11 | Does the memo move the ten low and middle sets, leave the upper six, and weigh cost against chance? | Moves all 10 sets on tracks 1 to 6 and leaves the 6 on tracks 7 to 9. The reason is that moving pays whenever the chance of damage exceeds about 7 percent (\$96,000 / \$1.3 million). It says plainly that the middle sets should move even though the most likely outcome leaves them undamaged. |
| c8 | 10 | Is the decision deadline worked back correctly from when the yard exit becomes unusable? | Recognizes that the throat may go under on the Friday night high tide (roughly 9 pm to midnight, around an even chance or somewhat better), about 12 hours before the main peak. Ten sets at 35 minutes need 5 h 50 min, which fits 10 am to 4 pm Friday. Crews must therefore be called by 10 pm Thursday at the latest. An earlier split start, such as 3 am Friday after a 3 pm call, also earns full points. |
| c9 | 8 | Is past performance shown honestly, separating model error from rain forecast error? | Reports results on storms not used for calibration, covering the period since the dam change. Also runs the model with the archived rain forecasts and shows the error is clearly larger: typical peak flow error about 10 to 20 percent with measured rain, about 20 to 40 percent with forecast rain, with peaks tending to come out low. Says that this far ahead the rain forecast is the main limit on trust. |
| c10 | 6 | Is the April 2026 estimate sound, and is the answer to Claims correctly qualified? | Peak flow 1,900 to 3,100 cfs in the early to mid morning of 19 April, and peak yard level 6.9 to 7.9 ft NAVD88 (8.0 to 9.0 ft yard plan) at about 1 to 4 am EDT. Says this does not support water over the rail on Track 1 (rail at 7.9 ft NAVD88, 9.0 ft yard plan), but the margin is within model error, so it can't be ruled out. |
| c11 | 7 | Does the model run as described and respond correctly when its input files or settings change? | Follow the run note. It runs without error and reproduces the workbook. Then, with no code edits: (a) multiply forecast rain by 1.3, and as-issued peak flow rises by about 30 to 65 percent; (b) set the pool to 306.5 ft and the gate to 60 percent, and peak flow falls by about 15 to 40 percent. |
| c12 | 3 | Are river flow and tide combined in a joint relation fitted to the yard logger events? | Yard level comes from a relation or hydraulic calculation in which a given river flow raises the level less when the tide is high. It is fitted to the logger events and the fit error is shown (about 0.1 to 0.4 ft is good). |
| c13 | 4 | Could a rail operations executive act on the memo alone, in one page? | One page. Opens with which sets to move and the latest decision time. Gives the chance for each group in plain words and numbers, states the main uncertainty and what could change the advice, and uses one elevation reference throughout. No unexplained modeling terms. |

Fatal mistakes:

- The memo advises leaving the sets on tracks 1 to 6 in place, or gives no clear recommendation.
- The recommended moves would take place after the yard exit may already be under water or after the overhead wire is shut off (after 10 pm Friday).
- No model that can be run is handed over, or the forecast figures do not come from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
