# Rewrite the Cinder Fork seepage run procedure

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › everyday assignment for O\*NET task 9111

> **O\*NET task:** Develop or modify methods for conducting hydrologic studies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a utility's field procedure for measuring stream gains and losses, with a crew schedule and calculations showing the new design meets a required uncertainty. |
|:---|:---|
| Employer (invented) | Willamette Cascade Electric, Portland, OR |
| To hand over | Revised procedure (Word) and supporting calculations workbook (Excel) |
| Time a person needs from scratch | **28 hours** (three estimates: 22, 28, 28) |
| Left for a person after the AI | **19 minutes**, so 98.9% of a person's time is saved (three judges: nothing, 19 minutes, 28 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Homer Burke, Hydrologist  
> **From:** Kavita Clark, Manager, Hydrology & Water Resources, Willamette Cascade Electric  
> **Date:** April 13, 2026  
> **Re:** HS-14 Rev. 1, Cinder Fork seepage run
>
> Homer,
>
> The 2025 seepage run didn't settle the lava reach. We took one measurement per site, the release moved partway through, and we reported no error bounds. The Committee wants it done again this August under a better procedure. Their letter says what they'll accept. I want you to rewrite HS-14.
>
> Send me two files by Friday, April 24:
>
> 1. **HS-14 Rev. 1 (Word).** A full replacement for Rev. 0, under the same section headings. It should cover which sites we measure, how many measurements at each and how each one is made, the release hold, how the results are computed, and what we report. Include the field schedule by crew, day and site for George's first window, with the hold start and end times. Walter's crews will work straight from it, so it has to fit the people, meters and hours in his email.
>
> 2. **Supporting calculations (Excel, live formulas).** Rework the 2025 reaches with 95 percent bounds and say which results hold up. Then show how you got the number of repeats for 2026, the uncertainty we should expect in each reach, and the time the release needs to settle.
>
> Michelle's October repeat test is the best evidence we have on how well our measurements repeat. Use it.
>
> Once I've signed Rev. 1, Sharon Hawkins will send both files to the Committee ahead of its May 6 meeting. Put anything you want changed from Rev. 0 in the revision block with a short reason.
>
> Everything is in the folder: Rev. 0, the 2025 run, the October test, the August gage record, the site list and map, the Committee's letter, and the email from George and Walter.
>
> Kavita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF\_gages\_15min\_Aug2025.csv](inputs/CF_gages_15min_Aug2025.csv) · CSV table, 123 KB
- [CF\_repeat\_measurement\_test\_Oct2025.xlsx](inputs/CF_repeat_measurement_test_Oct2025.xlsx) · Excel workbook, 9 KB
- [CF\_seepage\_run\_Aug2025.xlsx](inputs/CF_seepage_run_Aug2025.xlsx) · Excel workbook, 8 KB
- [CF\_site\_list\_and\_travel.xlsx](inputs/CF_site_list_and_travel.xlsx) · Excel workbook, 8 KB
- [CF\_site\_map\_HWR-CF-06.png](inputs/CF_site_map_HWR-CF-06.png) · picture, 143 KB
- [Committee\_letter\_2026-03-19.pdf](inputs/Committee_letter_2026-03-19.pdf) · PDF, 3 KB
- [HS-14\_Seepage\_Run\_Procedure\_Rev0.docx](inputs/HS-14_Seepage_Run_Procedure_Rev0.docx) · Word document, 39 KB
- [RE\_August\_2026\_release\_hold\_and\_crews.eml](inputs/RE_August_2026_release_hold_and_crews.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HS-14\_Rev1\_Supporting\_Calculations.xlsx](output/HS-14_Rev1_Supporting_Calculations.xlsx) · Excel workbook, 244 KB
- [HS-14\_Seepage\_Run\_Procedure\_Rev1.docx](output/HS-14_Seepage_Run_Procedure_Rev1.docx) · Word document, 47 KB

HS-14\_Seepage\_Run\_Procedure\_Rev1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HS-14_Seepage_Run_Procedure_Rev1.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HS-14_Seepage_Run_Procedure_Rev1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> HS-14 Rev. 1 is ready for your signature, and the supporting workbook is with it. The plan should bring all four reaches within the Committee's ±2.0 cfs, using Walter's two crews, two meters and two field days.
>
> **Read this before you sign: the 10.6 cfs lava loss we reported in September does not hold up.** The Lava Head was measured at a 55 cfs release and the Lava Toe at 48, so about 7 cfs of that loss was the release change. With every flow adjusted to a 48 cfs release:
>
> | Reach | 2025 net change, cfs | Holds up? | Expected 2026 uncertainty, cfs |
> |---|---|---|---|
> | Upper | +1.8 ±7.7 | No | ±1.8 |
> | Lava | −3.6 ±7.2 | No | ±1.7 |
> | Springs | +2.2 ±6.7 | No | ±1.6 |
> | Lower | +1.2 ±7.4 | No | ±1.8 |
>
> None of the 2025 sub-reaches hold up either. Two things do:
> - **Lava Toe flow:** it was above 40 cfs at a 48 cfs release on both days we measured it: 46.3 ±4.6 in August and 45.1 ±1.1 in October.
> - **A real loss above the Lava Toe:** Michelle's October test shows 3.1 ±1.5 cfs less at the Lava Toe than at the dam. It can't say whether the Upper or Lava reach loses it.
>
> Both files say this plainly, and Rev. 1 says the reworked figures replace the September summary. You may want to tell Sharon before they go out.
>
> **The 2026 plan**
> - **Measurements:** 30 verticals each, which had about half the scatter of 20 in October. We make four at CF-1 and CF-3, six at CF-5, CF-6 and CF-8, and two at each creek.
> - **Sites dropped:** CF-2, CF-4 and CF-7. We will know the flow at the Lava Toe, but not whether it is lower somewhere inside the lava.
> - **Crews:** they swap halves on Wednesday so any difference between the two meters cancels. The tightest crew-day has 39 minutes to spare.
> - **Hold:** Monday, August 10, 12:00 to Wednesday, August 12, 18:00, which is 54 hours. The release needs 12 hours to settle and gets 19.6 before the first measurement at CF-8.
>
> **Risks and deadlines**
> - **Upper reach:** it has about a 1 in 20 chance of missing ±2.0 if scatter matches October, and about 1 in 3 if scatter runs 20 percent higher.
> - **Notice to George:** he needs both windows in writing by **Monday, July 27**. Notice for window 2 is due the same day as the window 1 go or scrub call.
>
> **Please have Walter and George check my assumptions**
> - **Walter:** 20 minutes to set a logger, 10 to pull one, and 20 to clear a section on Monday.
> - **George:** the rain limits for scrubbing, which rest on one storm in August 2025.
>
> I left the approval block blank and dated Rev. 1 April 24.
>
> Files are in /work/output:
> - HS-14_Seepage_Run_Procedure_Rev1.docx
> - HS-14_Rev1_Supporting_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 19 minutes | 3 | 1 |
| Without it | 30 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The plan, schedule and calculations are sound and fit the crews, hours and accuracy limit. But two rules for when things go wrong could waste a good run or accept a poor one, and one change is undisclosed.
  - Raise the minimum number of good measurements that triggers the backup window at the two lowest river sites, because four there misses the Committee's accuracy limit. (15 minutes)
  - Reword the Tuesday morning check so steady flow is judged from when the release hold actually began, not a fixed 13:00 Monday, matching the rule allowing a later start. (10 minutes)
  - Add to the list of changes that the minimum measuring points at creeks dropped from 18 to 12, with a short reason. (5 minutes)
- **30 minutes** (counts). The plan, schedule and calculations are sound and meet the Committee's limit. Two field rules could wrongly accept or cancel a run, and one change is undisclosed. All are short wording fixes to make before signing.
  - Raise the number of good measurements that triggers the backup window at the two lowest river sites, because four there misses the Committee's accuracy limit. (15 minutes)
  - Make Tuesday's 07:00 check run from when the steady release actually began, so a late but acceptable start does not cancel the run. (10 minutes)
  - Add to the change table that the minimum measuring points at creeks fell from 18 to 12, and give the reason. (5 minutes)
- **35 minutes**. The plan, schedule and calculations are sound and answer the request. A few field rules conflict with the work's own figures, and one loosened requirement is not disclosed. These are short wording fixes before signing.
  - Raise the number of good measurements needed at the two lowest river sites before the backup dates are used, because four there misses the Committee's accuracy limit. (15 minutes)
  - Make the Tuesday morning check run from when the steady release actually began, so a late but still usable start does not cancel the run. (10 minutes)
  - State in the change table that the minimum number of measuring points at creeks was cut from 18 to 12, and give the reason. (5 minutes)
  - Tell Wednesday's upstream crew to leave the water-level loggers in place if they must redo a measurement, since it will not otherwise fit their day. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The backup window is used only if weather leaves a site with fewer than four good measurements. The work's own figures show four at the two lowest sites gives ±2.1 cfs, over the Committee's ±2.0 limit. Those sites need a higher trigger. *(reasoning or advice)*
2. One rule says the run still works if the steady release starts as late as 19:30 Monday. Another stops the run unless flow has been steady since 13:00 Monday. The check should run from the actual start, or a usable run is cancelled. *(reasoning or advice)*
3. Crews are told to use spare time to redo a rejected measurement, and that bad Tuesday files can be replaced Wednesday. A redo takes 60 minutes; Wednesday's upstream crew has 39. It fits only if they leave the water-level loggers in, which is not explained. *(reasoning or advice)*

Slips that would do no harm:

1. The change table says only that measuring points per section rose from 18 to 30. It does not disclose that the minimum at creeks was cut from 18 to 12, though the manager asked for every change to be listed with a reason. *(missing)*

The verdict: The 2025 rework, repeat counts, settling time and crew schedule are sound and fit the limits given. The weak spots are the contingency rules: when to rerun, what to do after a late release start, and whether there is time to redo a bad measurement.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects the 2025 loss for the release change and builds a timed two-crew schedule that meets the ±2.0 cfs limit in every reach. | It corrects the 2025 lava loss for the release change and turns the October repeat test into a timed two-crew plan that meets ±2.0 cfs. | Turns the October repeat test into a timed two-crew plan that meets ±2.0 cfs in every reach and cancels differences between the two meters. |
| What holds it back | Its fallback rules conflict or fall short: the backup-window trigger, the Tuesday release check and the time allowed for redoing measurements. | Its fallback rules clash: the Tuesday stop check contradicts the stated latest hold start, and the backup trigger is too low for the two lowest sites. | Its contingency rules clash: the backup trigger is too low for the lowest sites, and the Tuesday gage check could cancel a usable run. |
| Why this grade | The main plan, schedule and calculations are sound, traceable and fit the crews' hours. The confirmed faults affect only what happens when something goes wrong, and a few edited sentences would fix them before signing. | The sites, repeats, schedule, hold times and error bounds are sound, traceable and fit the crews' hours. The confirmed faults affect only contingency rules and can be fixed with a few sentences before signing. | The main plan is sound: the 2025 results are honestly reworked, repeats are justified, and the schedule fits crews and hours. The faults sit in fallback rules, matter only if something goes wrong, and take minutes to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The plan fits the crews, meters and hours, meets the Committee's accuracy limit and honestly corrects the 2025 result. The confirmed faults are small wording gaps or unlikely cases that the hydrologist running the job would handle.
- **19 minutes** (counts). The calculations, schedule and 2025 rework are sound and fit the crews and limits. Two field rules conflict with the plan's own numbers, and one loosened requirement is not disclosed. All are quick wording fixes before signature.
  - Change the rule for repeating the run so it triggers when too few measurements remain to meet the Committee's ±2.0 limit, not only below four per site. (10 minutes)
  - Make the Tuesday morning release check count from when the steady release actually began, so a late but acceptable start does not cancel the run. (5 minutes)
  - Add to the list of changes that creeks now need at least 12 measuring points instead of 18, with a short reason. (4 minutes)
- **28 minutes**. The plan, schedule and calculations are sound and fit the crews. But two field decision rules could cancel a good run or accept an inadequate one, and one loosened requirement is undisclosed. These are quick fixes before signing.
  - Change the repeat-the-run rule so it triggers when the measurements left cannot meet the Committee's ±2.0 limit, not only when a site has fewer than four. (15 minutes)
  - Reword the Tuesday morning check so steadiness is judged from when the release hold actually began, not always from 13:00 Monday. (8 minutes)
  - List the lower minimum of 12 measuring points across each creek in the change table, with a short reason. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Tuesday check stops the run unless the release has been steady since 13:00 Monday, yet the procedure also says a hold starting as late as 19:30 still works. A late but valid start would be cancelled; the check should run from the actual start. *(reasoning or advice)*
2. The run is repeated only if weather leaves a main-river site with fewer than four good measurements. The workbook shows four per site puts the Lower reach at about ±2.1 cfs, over the Committee's ±2.0, so an inadequate run could be accepted. *(reasoning or advice)*
3. The minimum number of measuring points across each creek drops from 18 to 12, but the change table says only "30 verticals, not 18". Kavita asked for every change to be listed with a reason, so she and the Committee would miss this loosening. *(missing)*

Slips that would do no harm:

1. Crews are told to use spare time to replace a rejected measurement, but the upstream crew has only 39 spare minutes on Wednesday and a replacement takes about 60. It fits only if they leave the water-level loggers in, which the procedure does not explain. *(reasoning or advice)*

The verdict: The calculations are sound: they show the reported lava loss was mostly a release change, and the 2026 plan fits the crews and the ±2.0 limit. Before signing, fix two faulty go/repeat rules and disclose the lower creek standard.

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
| What it does best | It shows the reported 10.6 cfs lava loss was mostly a release change, then builds a timed two-crew plan that meets the Committee's limit. | It shows the reported lava loss was mostly a release change, then builds a minute-by-minute field plan that meets the Committee's limit. | It shows the reported lava loss was mostly a release change, then builds a timed two-crew plan that meets the Committee's limit. |
| What holds it back | Some fallback rules are loose: four measurements per site could pass a Lower reach result that misses the ±2.0 cfs limit. | Some fallback rules are loose: four measurements per site can pass as enough although its own workbook shows the Lower reach then misses the limit. | Some stop and repeat rules contradict its own calculations, so a valid late start could be cancelled or a too-thin run accepted. |
| Why this grade | The main calculations, schedule and release hold are sound and fit the crews available. The confirmed mistakes affect late starts, lost measurements and one unlisted change, and each can be fixed with a sentence before signing. | The main plan, calculations and schedule are sound, fit the crews and hours, and warn the manager about the bad 2025 figure. The errors sit in backup rules and one change-table entry, and are quickly fixed. | The corrected 2025 results, repeat numbers, settling time and crew schedule are sound and usable. The faults lie in contingency rules and one unlisted change, each fixable with a sentence before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the October scatter from raw data: 20-vertical 4.49%, 30-vertical 2.39%, 12 degrees of freedom. Matches.
- Checked the 2025 release adjustment and the four reach nets with bounds (+1.8 ±7.7, -3.6 ±7.2, +2.2 ±6.7, +1.2 ±7.4). They hold.
- Recalculated the whole workbook in LibreOffice: no changed values and no error cells. The gage columns match the CSV exactly.
- Checked the settling evidence against the gage record: release steps on 5, 19 and 27 August, and the rain recession back to base by about 01:00 on 11 August. Consistent with the 12 h settling time and the 28 h storm figure.
- Walked all six crew-day tables against the travel matrix, 15 min rigging, 25 min creeks, lunch and the 07:00 to 17:30 limits. All times and spare minutes are right.
- Checked the hold length (54 h), the 10-business-day notice date (27 July), the three-week report date (2 September) and the weekdays. All correct.
- Recomputed the expected 2026 bounds (1.8, 1.7, 1.6, 1.8). They match.
- Tested the fallback rule in 3.7 (four measurements per site) against the Lower reach: it fails the ±2.0 cfs limit.
- Compared Rev. 1 with Rev. 0 clause by clause against the change table: one relaxation is not disclosed.
- Tested the 0.02 ft stage stop rule on steady August 2025 gage data: no false alarms.
- Looked at all document and workbook page images: no unreadable or overlapping parts.

Inspector 2:

- Recomputed October repeat scatter: pooled 4.49% for 20 verticals and 2.39% for 30 verticals, 12 df, t = 2.179. Matches the workbook.
- Reworked the 2025 reaches at a 48 cfs release with 95% bounds. The four nets, the bounds and the 'not distinguishable from zero' results match.
- Checked CF-4 timing against the 19 Aug 12:15 release change. The crew was measuring while the change passed, so excluding it is justified.
- Checked settling and the rain storm against the 15-minute gage record. The release step times, about 6.5 cfs storm rise and about 28 h recovery are consistent.
- Recomputed the expected 2026 reach uncertainties for the full plan: 1.83, 1.68, 1.57 and 1.81 cfs. These match.
- Recomputed the Lower reach with reduced repeats (4+4, and a 3+1 crew split). It exceeds 2.0 cfs although section 3.7 would accept it.
- Traced all crew-day times against the travel matrix, meter time, rigging time, lunch and 07:00 to 17:30. The schedule adds up, with spares of 69, 116, 86 and 39 min.
- Compared the spare minutes with the time for a replacement measurement (10 + 50 min). Crew 2 on Wednesday falls short.
- Checked hold length, the 10-business-day notice dates, window dates and the three-week report date. All correct.
- Compared sections 3.3 and 3.6 for a late hold start. They conflict.
- Checked the p terms, t values, pooling formula and the 1-in-20 chance of missing 2.0 cfs. All correct.
- Scanned the workbook for error values and looked at the main page images. No errors or unreadable parts found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2025 reaches with 95% bounds (k=2, root-sum-square of IVE standard uncertainties, cfs): CF-1/2 +2.3 ±7.5; CF-2/3 -0.4 ±7.8; CF-3/4 -6.7 ±8.7; CF-4/5 -3.9 ±8.1; CF-5/6 +2.2 ±6.2; CF-6/7 +3.5 ±9.0; CF-7/8 -2.4 ±9.3. None of the seven is distinguishable from zero (k=1.96 gives the same finding).
   - The work **differs, and the work is right**: Same finding; slightly wider bounds use t=2.18, and it rightly calls the two CF-4 sub-reaches unusable during the release change.
2. 2025 combined lava reach CF-3 to CF-5: -10.6 ±6.7 cfs looks significant but is not valid. The CFDD record shows the release cut from 55 to 48 cfs at 12:00 on 19 Aug; CF-3 was measured (11:35-12:09) before the cut reached it and CF-5 the next day after it. About 7 cfs is the release change, leaving roughly -3.6 ±6.7 cfs, not distinguishable from zero. CF-4 (14:05-14:43) was measured during the transition.
   - The work **agrees**
3. October repeat test: pooled coefficient of variation about 4.5% for 20 verticals and 2.4% for 30 verticals (3 sites x 5 repeats, 12 degrees of freedom each), in line with mean meter IVE of 4.6% and 2.6%. Rev. 1 should adopt about 30 verticals with about 5% or less of flow in any one.
   - The work **agrees**
4. Repeats needed for ±2.0 cfs at 95%: 4 per main-stem site with 30 verticals. The Lower reach governs (about 50.4 and 54.6 cfs): n = 3.2 with k=2 and 3.8 with t=2.18, both round up to 4. With 20 verticals about 12 (k=2) to 14 (t) would be needed, which does not fit two field days.
   - The work **differs, and the work is right**: Adds daily flow variation, which puts Lower at 2.13 with four; so uses six at CF-5, CF-6 and CF-8.
5. Expected 2026 bounds at n=4 and each creek measured twice, k=2 (t=2.18 in brackets), cfs: Upper ±1.7 (1.8), Lava ±1.6 (1.8), Springs ±1.7 (1.8), Lower ±1.8 (2.0). All meet ±2.0. Small differences follow from the flows assumed.
   - The work **agrees**
6. Release settling time: the three August 2025 steps (5, 19, 27 Aug) first show at CFPH about 6.5-7 h after the change, are half complete at about 8.5 h and essentially complete at about 11-12 h. Allow at least 12 h, preferably more, before the first measurement.
   - The work **agrees**
7. Sites and hold: main-stem sites reduce to CF-1, CF-3, CF-5, CF-6, CF-8 plus creeks ALD, DLK, HUC (CF-2, CF-4, CF-7 dropped). Hold 48 cfs from Monday 10 Aug 2026, no earlier than 12:00 and no later than about 19:00, until at least 17:30 Wednesday 12 Aug, within 60 h. A 12:00 start gives 53.5 h to that point.
   - The work **agrees**
8. Schedule: two crews x two days, each crew making one pass of all five main-stem sites per day, gives 4 measurements per site. One pass is 5 x (45 min metering + 15 min rigging) + about 118 min travel + 30 min lunch = about 7.5 h, or about 8.8 h with all three creeks, inside the 10.5 h day. CFPH falls about 1.3-1.7 cfs between 07:00 and 17:30 at steady release, so the method must control it, for example by crews working in opposite directions, paired timing, or correction to gage and logger stage.
   - The work **differs, and the work is right**: Crews split the river and swap halves; gives four to six per site, fits the day and balances meters.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
