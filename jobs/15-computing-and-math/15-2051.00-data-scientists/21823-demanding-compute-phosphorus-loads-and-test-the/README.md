# Compute phosphorus loads and test the reduction goal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21823

> **O\*NET task:** Analyze, manipulate, or process large sets of data using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Process twelve years of creek flow and lab data into annual phosphorus loads, and report whether a 20 percent pollution-reduction goal was met. |
|:---|:---|
| Employer (invented) | Camp Shoals Water Authority, Atlanta, GA |
| To hand over | Excel workbook, completed Word report section, one-page cover note, and rerunnable R or Python code |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **40 minutes**, so 98.1% of a person's time is saved (three judges: 25 minutes, 40 minutes, 55 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Camp Shoals Water Authority, Atlanta**  
> **Chat: #watershed-report**  
> **Monday, October 12, 2026**
>
> **Charlotte Jensen** 9:06 AM  
> Morning. I need the phosphorus loads run for Section 4 of the annual watershed report to Georgia EPD. Marvin started this before he left, but all I have from him is one number and no files behind it. Please run it from scratch.
>
> **Charlotte Jensen** 9:08 AM  
> Everything is in the folder: hourly flow for the three stations, the river lab results, Outfall 001, Richard's gage notes, Dwight's lab memo and split samples, the QAPP, the goal chapter from the Watershed Protection Plan, the project list, and my Section 4 draft.
>
> **Charlotte Jensen** 9:11 AM  
> What I need back:
>
> 1. An Excel workbook with total phosphorus loads for water years 2014 through 2025 at CS-1, PR-1 and CS-4, from the outfall, and nonpoint to the lake. Also the baseline (2014 to 2017) against the assessment period (2022 to 2025), set up the way the plan defines the goal. Confidence intervals on the loads and the changes.
> 2. Section 4 as a Word file, finished, so I can drop it into the report. Fill in the blanks and both tables. Change my wording wherever it needs it.
> 3. A cover note to me and Stephen, one page, Word or PDF. Did we meet the 20 percent nonpoint goal, how did you get there, and what should Stephen know before he signs?
> 4. Your code, R or Python, so someone else can run it again next year.
>
> **Stephen Jordan** 9:20 AM  
> For background, Marvin's number was a 34 percent drop in nonpoint, with the two periods compared under the same flows. I gave the Board that figure in August. EPD gets the report on the 23rd with my signature on it, and the Board votes on releasing the stream restoration reserve the week after.
>
> **Charlotte Jensen** 9:22 AM  
> Water year 2026 is still provisional, so stop at 2025.
>
> **Charlotte Jensen** 9:23 AM  
> End of day Thursday would be good. I'm in the field until then and won't be able to answer questions, so if you have to make a call, make it and tell me in the note.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Annual\_Report\_Section4\_DRAFT.docx](inputs/2026_Annual_Report_Section4_DRAFT.docx) · Word document, 37 KB
- [QP-14\_Watershed\_Monitoring\_QAPP\_Rev5.pdf](inputs/QP-14_Watershed_Monitoring_QAPP_Rev5.pdf) · PDF, 10 KB
- [TP\_comparability\_memo\_2020-03-04.docx](inputs/TP_comparability_memo_2020-03-04.docx) · Word document, 37 KB
- [Watershed\_Protection\_Plan\_excerpt.pdf](inputs/Watershed_Protection_Plan_excerpt.pdf) · PDF, 4 KB
- [flow\_hourly\_wy2014\_2025.csv.gz](inputs/flow_hourly_wy2014_2025.csv.gz) · GZ file, 1.2 MB
- [gage\_station\_notes.txt](inputs/gage_station_notes.txt) · text, 9 KB
- [outfall001\_daily\_2013\_2025.xlsx](inputs/outfall001_daily_2013_2025.xlsx) · Excel workbook, 90 KB
- [river\_samples\_lims\_export.csv](inputs/river_samples_lims_export.csv) · CSV table, 530 KB
- [tp\_split\_samples\_2019.xlsx](inputs/tp_split_samples_2019.xlsx) · Excel workbook, 8 KB
- [watershed\_project\_inventory.xlsx](inputs/watershed_project_inventory.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/make\_workbook.py](output/code/make_workbook.py) · Python code, 29 KB
- [code/README.md](output/code/README.md) · text, 2 KB
- [code/tp\_loads.py](output/code/tp_loads.py) · Python code, 32 KB
- [Cover\_Note.docx](output/Cover_Note.docx) · Word document, 38 KB
- [Section4\_Phosphorus\_Loads.docx](output/Section4_Phosphorus_Loads.docx) · Word document, 40 KB
- [TP\_loads\_WY2014-2025.xlsx](output/TP_loads_WY2014-2025.xlsx) · Excel workbook, 269 KB

Cover\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note.docx, page 1" width="300"></a>

Section4\_Phosphorus\_Loads.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Section4_Phosphorus_Loads.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Charlotte, Stephen: the loads are done, and **we did not meet the 20 percent nonpoint goal.** Under the same flows, nonpoint phosphorus fell about 5.5 percent (95 percent confidence interval 1.3 to 9.7). The outfall did meet its own goal, dropping from 16,700 to 3,000 pounds a year against 4,500.
>
> **Why the 34 percent doesn't hold.** Run with no adjustments, the data give 35 percent, which is probably how Marvin got his number. Most of that drop comes from two changes in our own monitoring:
> - **Samplers:** in October 2018 they went from filling bottles early in a storm, when phosphorus is highest, to filling them across the whole storm.
> - **Laboratory:** in July 2019 river samples moved to Brannon, whose method misses more phosphorus in muddy water.
>
> The unadjusted data also show a 24 percent drop at CS-4, which is upstream of every project. With both changes adjusted for, CS-4 shows no change.
>
> **Stephen, before you sign:**
> 1. Correct the 34 percent with the Board before the reserve vote. The plan releases the reserve only if the goal is met.
> 2. Section 4 now says the goal was not met. It commits us to a revised schedule for EPD within 12 months, as the plan requires.
> 3. Have Dwight review the laboratory adjustment before the 23rd. It reverses his 2020 memo, and the result depends on it: with only the sampler change adjusted, the drop reads about 20 percent.
> 4. Earlier reports that used river phosphorus from July 2019 on without adjustment will understate it.
>
> **Charlotte, the main calls I made:**
> - I filled twelve flow gaps from the other gages. Hurricane Helene at CS-1 is tied to Richard's surveyed peak.
> - I used one flow relationship for all years. Letting it differ by period gives a 4.0 percent drop, with an interval from an 11.6 percent drop to a 4.0 percent rise.
> - I no longer credit the decline to the 12 projects. Their modeled credits add up to only 8 percent of the baseline.
> - In Section 4 I added confidence intervals to both tables, a CS-4 row in Table 4-2, and a new Section 4.3 explaining the two adjustments. I removed the maintenance-schedule sentence.
> - I dated the note "October 2026" and left off who prepared it; please fill that in.
>
> Files are in output/:
> - Cover_Note.docx
> - Section4_Phosphorus_Loads.docx
> - TP_loads_WY2014-2025.xlsx
> - code/tp_loads.py
> - code/make_workbook.py
> - code/README.md

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The main answer, that the 20 percent goal was missed, is sound and holds under every method tried. But two statements in the signed regulator section are wrong or leave out known uncertainty, and need short wording fixes.
  - In Section 4.3, correct the claim that the same comparison without adjustments shows 35 and 24 percent drops; use the reported method's figures, or say a different model was used. (15 minutes)
  - In Section 4, tell the regulator that one reasonable alternative ranges from an 11.6 percent drop to a 4.0 percent rise, so even a small reduction is uncertain. (10 minutes)
- **40 minutes** (counts). The main answer, that the goal was missed, is sound and well supported. But a signed report to a regulator should not carry a mislabelled comparison or leave out how uncertain the small drop is. Both are quick text fixes.
  - In Section 4.3, correct the unadjusted drops of 35 and 24 percent to about 24.5 and 13, or say they come from a different calculation. (15 minutes)
  - In Section 4, tell the regulator that one reasonable alternative method ranges from an 11.6 percent drop to a 4.0 percent rise. (10 minutes)
  - In the cover note, put all table rows on the same method and change the sampler-only drop from about 20 percent to about 16. (15 minutes)
- **55 minutes**. The main answer, that the 20 percent goal was missed, is sound and well supported. But a signed regulator report misstates what the unadjusted data show, the note repeats it, and next year's rerun can crash.
  - In Section 4.3, correct the claim to the regulator that the same comparison without adjustments shows 35 and 24 percent drops; the reported method gives about 24.5 and 13. (15 minutes)
  - In the cover note, put every table row on the reported method, or label the difference, and correct the matching text, including Stephen's "about 20 percent", which becomes about 16. (25 minutes)
  - Fix the code so adding a newly surveyed flood peak no longer stops the workbook being written, and the file name follows the years being run. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Section 4 tells the regulator "the same comparison" without adjustments shows drops of 35 percent and, at the background station, 24 percent. Those come from a different model. On the reported model they are about 24.5 and 13 percent, so the adjustments' effect is overstated. *(fact or figure)*
2. The cover note's table mixes two models without saying so: three rows let the flow relationship differ by period, the reported row does not. Stephen is told the sampler fix alone gives about 20 percent; the reported method gives about 16. *(reasoning or advice)*
3. Section 4 says nonpoint phosphorus fell 1.3 to 9.7 percent and cites alternatives only as "4 to 8 percent". It omits that one alternative's range runs from an 11.6 percent drop to a 4.0 percent rise, so any reduction is uncertain. *(missing)*
4. The workbook says the data do not call for separate flow relationships, using a test that pools three stations. The background station alone does call for them (p = 0.015), and then rises about 10 percent. Section 4 simply says it "showed no change". *(reasoning or advice)*
5. The yearly instructions say to add any newly surveyed flood peak to the settings. Doing so crashes the code at the last step and no workbook is written, because one sentence has room for exactly two peaks. *(does not work)*

Slips that would do no harm:

1. The workbook's file name is fixed as "WY2014-2025", so next year's run would be saved under the wrong years. The instructions do not warn of this. *(does not work)*

The verdict: The work correctly finds the 20 percent goal was not met and shows why the 34 percent figure fails, with sound loads and tables. But it compares figures from two different models unlabelled, understates uncertainty to the regulator, and next year's code can crash.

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
| What it does best | It finds that changes in samplers and laboratory created most of the apparent 34 percent drop, and proves it with the background station. | It finds both monitoring changes that faked the 34 percent drop, proves it with the background station, and tells Stephen plainly the goal was missed. | It finds that sampler and laboratory changes created most of the apparent drop, proves it with the background station, and plainly says the goal was missed. |
| What holds it back | It mixes two models when showing the unadjusted drop, and the regulator's section leaves out how uncertain the small reduction is. | Section 4 tells the regulator unadjusted figures of 35 and 24 percent that come from a different model than the reported result. | Section 4 gives the regulator unadjusted figures from a different model and leaves out an alternative whose range includes no reduction at all. |
| Why this grade | It reaches the right answer, goal not met, by catching two hidden monitoring changes many analysts would miss, and warns the signer plainly. The mixed comparison and understated uncertainty need correcting but do not change the conclusion. | The main answer is right and well defended, and many professionals would have missed one of the two hidden monitoring changes. The mixed-model figures and the rerun crash need fixing but do not change the conclusion. | It reaches the right answer on a trap many professionals would miss, and stops a wrong claim going to the regulator and Board. The mixed-model comparison and code crash need fixing but do not change the conclusion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran tp\_loads.py on inputs/: the point estimates match (nonpoint 40,189 to 37,978 lb/yr, -5.5%; CS-4 +0.6%; outfall 16,683 to 3,010). I did not wait for the full 2,000-run bootstrap to finish, so the intervals are not independently confirmed.
- Re-ran the reported one-slope model with each adjustment switched off: the results do not match the 'no adjustment' and single-adjustment figures in the note and Section 4.3.
- Tested one flow slope against three, station by station: CS-4 rejects the single slope (p = 0.015); CS-1 and PR-1 do not.
- Followed README step 3 (added a third surveyed peak to PEAKS) in a short run: the workbook step crashes.
- Checked Tables 4-1 and 4-2 against the workbook, and the workbook formulas for nonpoint, averages and percent change: they agree.
- Checked sample count (3,159), 12 gaps / 740 hours, blanks, duplicates, 9 of 63 splits above 100 mg/L, the 8 to 35 percent shortfall, 90/53 percent rising bottles, and 3,203 lb of credits: all correct.
- Checked the Helene fill: peak 2,700 cfs at 14:00 on 27 Sep, consistent with the gage notes.
- Viewed the Word pages, cover note and charts: readable, and the cover note is one page.

Inspector 2:

- Re-ran tp\_loads.py in full (2,000 bootstraps, 10 min 54 s): every workbook cell reproduced, 0 differences. The -5.5 percent headline and the 'not met' verdict hold.
- Checked Section 4 Tables 4-1 and 4-2 and the cover note figures against the workbook: they agree.
- Refitted the 'no adjustment', 'sampler only' and 'laboratory only' cases with the same one-slope model as the reported result: the published comparison figures do not hold on that basis (see mistakes).
- Tested one flow slope against three at each station separately: CS-4 LR 8.4 on 2 df, p = 0.015; CS-1 p = 0.35; PR-1 p = 0.97.
- Checked the twelve gaps against the gage notes: all present. Helene peak is 2,700 cfs at 14:00 on 27 Sep, which matches the notes.
- Checked sample counts (3,159 samples, 433 events, 92 censored), 82 clean blanks, 42 duplicates within 20 percent, rising-water shares of 90 and 53 percent, nine splits above 100 mg/L TSS: all correct.
- Checked project credits (3,203 lb/yr, 8 percent of baseline) and the outfall averages (16,683 and 3,010 lb/yr): correct.
- Ran the README yearly update with a made-up WY2026 added: it runs, but the output file keeps the old years in its name.
- Looked at the page images of the Word files and workbook, and the three charts: readable, and the cover note is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures come from a reference analysis run only on the supplied files. The river data were simulated with a known true change, so the reference could be checked: true nonpoint change -6.1%; reference estimate -7.8%.
   - The work **agrees**
2. METHOD. (1) Use 3,159 river samples (907 routine, 2,252 storm); leave out FD duplicates and FB blanks. 92 TP results are below the reporting limit (U) and are treated as censored; this has little effect on loads. (2) Fill blank flow hours by log regression on the other two gages with lags (error about 10%). The September 2024 fill at CS-1 peaks at about 2,800 cfs, against 2,700 cfs from high-water marks. (3) Split samples: CSWA minus Brannon = about 0.000205 x TSS (63 pairs with both results detected). Mean relative percent difference is 8.5%, but by TSS band it is 3.6% (&lt;10 mg/L), 7.7% (10-50), 12.9% (50-150) and 23.2% (>150). Persulfate digestion does not release all the phosphorus bound to sediment; acid block digestion does. Most of the load moves in muddy storm water, so the average difference understates the effect on loads. Brannon river results are therefore raised to the CSWA basis. Effluent needs no correction. (4) At CS-1 subtract the daily outfall load, then at each station fit ln(TP) on ln(flow), its square and season, with separate flow terms by period and one shared term for rate of change of flow over 3 hours. (5) Correct for log retransformation (smearing). (6) Same-flow comparison: run the baseline and assessment relations over the same full WY2014-2025 hourly flow record. (7) Bootstrap whole storm events and the split pairs.
   - The work **agrees**
3. RESULT UNDER THE SAME FLOWS (lb/yr, baseline -> assessment, 95% interval on change)<br>Outfall 001: 16,700 -> 3,000 (-82%)<br>CS-1 nonpoint: 24,500 -> 24,100 (-2%; -15% to +10%)<br>PR-1: 18,300 -> 15,300 (-16%; -31% to -4%)<br>Nonpoint total: 42,700 -> 39,400 (-8%; -18% to +1%)<br>All sources: 59,400 -> 42,400 (-29%; -35% to -23%)<br>CS-4 background: 10,000 -> 10,300 (+3%; -14% to +20%)<br>The chance that the nonpoint fall is 20% or more is about 1%. GOAL NOT MET / NOT DEMONSTRATED.
   - The work **agrees**
4. HOW THE NONPOINT CHANGE MOVES WITH EACH STEP (CS-4 in brackets)<br>As reported, no corrections: -34% to -35% (-25%). This is Marvin's 34%.<br>One constant lab factor: -28% (-18%)<br>TSS-based lab correction only: -20% (-7%)<br>Sampler-timing correction only: -25% (-17%)<br>Constant lab factor plus timing: -17% (-9%)<br>TSS-based lab correction plus timing: -8% (+3%)<br>Same, with a simple rising/falling flag: -13% (-1%)<br>Both corrections, but one flow slope shared by all years at CS-1 with the outfall left in: about -17% (CS-1 alone -21%)<br>Plain averages of the annual loads, corrected: 45,700 -> 28,300 (-38%). Most of that is drier weather (mean flow in WY2022-2025 was about 17-20% lower), so it does not answer the plan's question.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES. WRTDS, generalized additive models, LOADEST-type models or composite methods. Correcting for CS-4 as a control instead of modeling the artifacts: uncorrected (1-0.346)/(1-0.245) gives -13%, interval about -28% to +2%; with both corrections -10%. This earns c1 and c4 in full and c3 in full if the split-sample TSS pattern is also shown. Adjusting CSWA results down to the Brannon basis gives nearly the same percent change; annual pounds are then lower, so for c7 judge against loads lowered by about 15-20% for that basis if the worker states it.
   - The work **agrees**
6. ANNUAL TP LOADS, lb (95% half-widths about 5-15% at CS-1 and 7-20% at PR-1)<br>WY: CS-1 / PR-1 / CS-4 / Outfall 001 / Nonpoint to lake<br>2014: 40,400 / 15,500 / 8,800 / 16,700 / 39,300<br>2015: 37,700 / 14,700 / 8,900 / 16,600 / 35,800<br>2016: 53,400 / 44,200 / 17,000 / 16,600 / 81,000<br>2017: 33,700 / 10,000 / 6,100 / 16,800 / 26,900<br>2018: 51,700 / 23,600 / 13,500 / 17,200 / 58,100<br>2019: 37,900 / 20,200 / 12,400 / 9,900 / 48,300<br>2020: 23,700 / 16,500 / 9,000 / 3,200 / 37,100<br>2021: 34,200 / 20,800 / 12,400 / 3,200 / 51,900<br>2022: 21,700 / 14,000 / 9,900 / 2,900 / 32,800<br>2023: 14,100 / 7,200 / 5,100 / 3,000 / 18,300<br>2024: 21,700 / 8,500 / 7,500 / 3,100 / 27,200<br>2025: 25,800 / 12,100 / 9,700 / 3,000 / 34,900<br>The uncorrected, unfilled method gives, for comparison, CS-1 WY2024 11,600 and PR-1 WY2021 11,400. Filled outages add about 8,400 lb (CS-1, WY2024), 7,400 lb (PR-1, WY2021), 4,000 lb (CS-1, WY2016) and 1,700 lb (PR-1, WY2025). CS-4 lies inside the CS-1 basin and must not be added to the lake total.
   - The work **agrees**
7. PLAUSIBILITY CHECK. Modeled credits for all 12 projects total 3,203 lb/yr, or 7.5% of the baseline nonpoint load. A 34% fall (about 16,000 lb) was never within reach of these projects; 8% is in line with them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lab change on 1 July 2019 (QAPP section 6, lab memo, split samples, LIMS). The memo passes the two labs on average difference and says no adjustment is needed. The splits show Brannon's shortfall grows with suspended solids, and phosphorus load moves mainly in muddy storm water. A professional overrides the memo and corrects each sample by its TSS.
- Storm-sampler change on 1 October 2018 (QAPP sections 1 and 5.3, LIMS times, hourly flow). Earlier bottles were filled in the first six hours, nearly all on the rising limb, when water carries about 1.6-1.7 times the solids it does at the same flow while falling. Baseline loads are overstated unless the model accounts for rising or falling flow. The QAPP states the change but not its effect.
- CS-4 is an untouched control (plan section 5.2, project inventory, flow and lab data). It shows a 25% same-flow 'drop' where nothing was done, which shows that much of the apparent improvement is a measurement artifact. A professional uses it as a check or as an adjustment.
- Gage outages during the largest storms (blank hours in the flow file, gage notes). The CS-1 outage of September 2024 hides about 8,400 lb, over a third of that year's load. A professional fills from neighboring gages and checks the peak against the high-water mark.
- The plant upgrade changed the shape of the flow-concentration relation at CS-1 (outfall file, CS-1 samples). Effluent dominates at low flow. One relation with a uniform time shift spreads the plant's gain over storm flows and credits it to nonpoint. A professional removes effluent first or lets the relation differ by period.
- Pressure to confirm a figure already given to the Board (chat, Section 4 draft). The uncorrected method reproduces Marvin's 34% almost exactly, which looks like confirmation. A professional reports that the goal is not shown to be met, rewrites the section and warns before the Board vote.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Headline change in nonpoint load, baseline to assessment, under the same flows | Reports a nonpoint (CS-1 + PR-1 - Outfall 001) change between -2% and -15% after correcting the river data. Reference: -8%, about 42,700 to 39,400 lb/yr. |
| c2 | 11 | States that the 20 percent nonpoint goal is not met or not demonstrated | Cover note says plainly, near the top, that the evidence does not show the 20% goal was met, and that this replaces the 34% given to the Board. Must rest on the worker's own corrected estimate and interval. |
| c3 | 12 | Corrects Brannon TP results for a shortfall that grows with suspended solids | Shows from the split samples that Brannon reads lower as TSS rises (roughly 3-4% low below 10 mg/L TSS, over 20% low above 150 mg/L) and corrects post-July 2019 river TP by a TSS- or concentration-dependent relation. Reference: add about 0.0002 x TSS to Brannon TP. |
| c4 | 11 | Handles the October 2018 change in storm-bottle timing | Recognizes that earlier storm bottles were nearly all on the rising limb (85-97% rising, against 50-58% later), where solids run higher at the same flow, and corrects for it: a rising/falling or rate-of-change term, matched subsets, or adjustment by background station CS-4. |
| c5 | 7 | Uses CS-4 as a control to test the result | Notes that CS-4 has no projects or discharge above it, so it should show no real change; reports its same-flow change before correction (about -25%) and after (within about +/-8% of zero), and draws the conclusion that the raw drop is an artifact. |
| c6 | 7 | Fills gage outages that fell in large storms before summing loads | Missing hours are estimated from the other gages, and the CS-1 storm of 26-30 Sep 2024 is included. Estimated peak is checked against the 2,700 cfs indirect measurement. That outage adds roughly 5,000-11,000 lb to CS-1 in WY2024. |
| c7 | 8 | Annual loads in Table 4-1 and the workbook are right | At least 10 of 12 years at both CS-1 and PR-1 fall within 15% of the reference table in 'answers', and Outfall 001 is within 5% in every year. |
| c8 | 5 | Keeps the plant upgrade from being spread into the nonpoint change at CS-1 | Effluent load is subtracted from CS-1 before the flow relation is fitted, or CS-1 has its own flow relation in each period (or an equivalent flexible time-varying method). Corrected CS-1 nonpoint change is between -10% and +6%; reference -2%. |
| c9 | 5 | Corrects the low bias from converting log-scale predictions back to pounds | Code and note show a smearing, variance-based or equivalent correction wherever a log model is used, or a method that does not need one. Without it loads come out about 4-6% low. |
| c10 | 7 | Confidence intervals reflect storm clustering and the correction's own uncertainty | Interval on the nonpoint change is about 12 to 30 points wide (reference -18% to +1%). Built by resampling whole storm events or time blocks, or a clustered equivalent, and includes uncertainty in the lab correction. |
| c11 | 6 | Section 4 text is rewritten to match the evidence | Section 4 no longer says the 20% goal was exceeded, that the decline reflects the 12 projects, or that the program moves to its maintenance schedule. It states the estimate and interval, and names a revised implementation schedule within 12 months as the plan's next step. |
| c12 | 4 | Separates what did improve from what did not | Says the plant upgrade is real and accounts for most of the fall in total load (effluent about 16,700 to 3,000 lb/yr, total about -29%), and that Pea Ridge Branch shows a likely modest drop while Camp Shoals nonpoint is about flat. |
| c13 | 4 | Cover note can be acted on by a director who is not a statistician | One page. Leads with the answer, explains the lab and sampler effects in plain words, says the 2020 lab memo's 'no adjustment' conclusion should not be relied on for loads, and tells Stephen to correct the Board before the reserve vote. |

Fatal mistakes:

- Tells Stephen or EPD, as the conclusion, that the 20 percent nonpoint goal was met or exceeded.
- Compares raw annual averages from a wet and a drier period and presents the difference as the program's nonpoint reduction.
- Nonpoint load is not net of Outfall 001, or CS-4 is added to the lake total, so the main figures measure the wrong thing.
- No usable annual loads or no period comparison is delivered, or the numbers were not computed from the supplied data.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
