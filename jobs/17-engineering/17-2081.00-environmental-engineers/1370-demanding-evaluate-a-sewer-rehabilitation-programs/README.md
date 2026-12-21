# Evaluate a sewer rehabilitation program's real progress

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineers](../README.md) › demanding assignment for O\*NET task 1370

> **O\*NET task:** Monitor progress of environmental improvement programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use three winters of sewer flow data to judge how far a leak-reduction program has got, and advise on its next phase and monitoring. |
|:---|:---|
| Employer (invented) | Pitzer Branch Sanitary Authority, Roanoke, VA |
| To hand over | Word memo of up to four pages, with a letter paragraph, and an Excel workbook |
| Time a person needs from scratch | **44 hours** (three estimates: 40, 44, 46) |
| Left for a person after the AI | **55 minutes**, so 97.9% of a person's time is saved (three judges: 50 minutes, 55 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Pitzer Branch Sanitary Authority**  
> **Staff meeting, Tuesday, May 12, 2026. Notes typed by Bonnie Vargas**
>
> Present: Alexis Walker, Ethan Brooks, Marcus McDonald, Bonnie Vargas
>
> **Item 3. Sewer rehab program, interim evaluation**
>
> - The meters came out May 1, so we now have all three winters of flow data. The interim evaluation is due to DEQ on June 1. Alexis signs it.
> - Marcus's tracker has PB-1 at 50 percent and PB-2 at 42 percent. The Order asks for 30.
> - Ethan: no wet weather overflows last winter. FM-4 never went above 2.75 MGD.
> - Ethan handed out his Phase 3 draft. The Board votes on it at the June meeting, and Dwight Rivera has asked whether it is the right next step.
> - Alexis wants the evaluation worked up from the flow data before she signs anything.
>
> **ACTION, environmental engineer, due Friday, May 22**
>
> Work out how far the rehab program has really got, and write it up for Alexis. She needs to know:
>
> 1. Where each measure in Appendix A of the Order stands now, by sub-basin where that applies, and how sure we are.
> 2. Whether the PB-1 work is holding up two winters on.
> 3. Whether to go ahead with Phase 3 as Ethan drafted it. If not, what to do instead between now and December 31, and what it should get us.
> 4. How to run the monitoring next winter so the final evaluation holds up.
>
> Hand over:
>
> - A memo to Alexis in Word, four pages at most including charts. She will copy Dwight, so it has to make sense to someone who is not an engineer. At the end, put the paragraph we can paste into the June 1 letter to DEQ.
> - An Excel workbook with the storm-by-storm numbers behind it, set up so Marcus can follow it and add next winter's storms.
>
> Everything we have is in the folder: the Order appendix, hourly flows for the three winters, rain and well readings, Blue Stem's field log, rehab and work order records, the overflow log, the 2022 smoke test, the system schematic, Marcus's tracker and Ethan's draft.
>
> Questions on the notes: bvargas@pitzerbranchsa.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [II\_tracker\_MM.xlsx](inputs/II_tracker_MM.xlsx) · Excel workbook, 9 KB
- [Order\_Appendix\_A.pdf](inputs/Order_Appendix_A.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [Phase\_3\_scope\_draft2.docx](inputs/Phase_3_scope_draft2.docx) · Word document, 37 KB
- [SSO\_log\_2022-2026.xlsx](inputs/SSO_log_2022-2026.xlsx) · Excel workbook, 6 KB
- [flow\_hourly\_2023-24.csv](inputs/flow_hourly_2023-24.csv) · CSV table, 289 KB
- [flow\_hourly\_2024-25.csv](inputs/flow_hourly_2024-25.csv) · CSV table, 287 KB
- [flow\_hourly\_2025-26.csv](inputs/flow_hourly_2025-26.csv) · CSV table, 287 KB
- [meter\_field\_log\_Blue\_Stem.pdf](inputs/meter_field_log_Blue_Stem.pdf) · PDF, 7 KB
- [rain\_and\_well.xlsx](inputs/rain_and_well.xlsx) · Excel workbook, 173 KB
- [rehab\_and\_work\_orders.xlsx](inputs/rehab_and_work_orders.xlsx) · Excel workbook, 22 KB
- [smoke\_test\_2022.xlsx](inputs/smoke_test_2022.xlsx) · Excel workbook, 9 KB
- [system\_schematic\_2023.pdf](inputs/system_schematic_2023.pdf) · PDF, 36 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PBSA\_II\_evaluation\_workbook.xlsx](output/PBSA_II_evaluation_workbook.xlsx) · Excel workbook, 2.1 MB
- [PBSA\_rehab\_evaluation\_memo.docx](output/PBSA_rehab_evaluation_memo.docx) · Word document, 239 KB

PBSA\_rehab\_evaluation\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PBSA_rehab_evaluation_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PBSA_rehab_evaluation_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the memo to Alexis (four pages, with the DEQ paragraph on the last page) and the storm-by-storm workbook. The program doesn't yet meet the Order, and I don't recommend going ahead with Phase 3 as Ethan drafted it.
>
> **Where each measure stands**
>
> | Measure | Where | Order asks | Now (likely range) | Finding |
> |---|---|---|---|---|
> | A, storm water volume | PB-1 | 30% lower | 35% (29 to 41) | Achieved, thin margin |
> | A, storm water volume | PB-2 | 30% lower | 15% (8 to 23) | Not achieved |
> | A, storm water volume | PB-4 | 30% lower | 25% (0 to over 50) | Not yet demonstrated |
> | B, peak flow in a 3.2-inch storm | FM-4 | 2.75 MGD or less | 3.2 MGD (2.8 to 3.6) | Not achieved |
> | C, no overflow in a 3.2-inch storm | System | None | None since March 2024, but no storm big enough to test it | Not yet demonstrated |
>
> - **Why the tracker reads higher:** It shows 50 and 42 percent, and Marcus's arithmetic is right. However, the FM-2 sensor has read 14 percent low since January 6, last winter was dry, and one "storm" was snow.
> - **PB-1 is slipping:** It was 46 percent below the baseline winter in the first year after lining and is 35 percent below now. Unsealed house connections are the likely cause, but that isn't proven.
> - **Phase 3:** Disconnect the private roof and lot drains in PB-2 first, then seal connections in PB-1, and leave PB-3 alone. I estimate this gets PB-2 to about 36 percent and the FM-4 peak to about 2.7 MGD. A wetter winter could still put the peak over the limit.
>
> **Before June 1**
> 1. Alexis needs to be comfortable reporting PB-1 as achieved, because the Order then holds us to it in the final evaluation.
> 2. Blue Stem should confirm the FM-2 correction in writing. I used 1.16, from their own hand checks.
> 3. Ethan should confirm whether the February creek break in PB-3 needed its own report to DEQ. The crew also put gasketed lids on four manholes there, and the letter paragraph discloses that.
> 4. The request to DEQ goes in before the Board votes, so the paragraph says "subject to approval by its Board."
>
> **Assumptions to check**
> - The Phase 3 estimates use the 2022 smoke test areas and assume 90 percent of that area is disconnected by November 30. The flow data don't confirm those areas, so the memo calls for dye-testing the biggest sites first.
> - There were no prices in the folder, and the Board will want them.
> - I left the preparer's name off the memo for you to add.
>
> Marcus's steps for adding next winter's storms are on the workbook's first sheet. I tested them with last winter's data and they worked.
>
> Files are in output/:
> - PBSA_rehab_evaluation_memo.docx
> - PBSA_II_evaluation_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The findings are sound and the main advice holds. But the General Manager would certify an overconfident forecast to the regulator, and the Board would vote on a plan comparison that overlooks the contractor's limited capacity.
  - In the regulator paragraph, give the 24 to 47 percent range for PB-2, say it rests on unconfirmed 2022 drain areas, and state which storms the reductions use. (10 minutes)
  - Account for the contractor's half-speed limit when drain removal and PB-1 sealing overlap, then correct the forecasts, schedule and the unfair "half and half" comparison in memo and workbook. (35 minutes)
  - Replace the claim that sealing connections will hold PB-1 near 35 percent with a statement that the benefit is unknown until the camera inspection. (5 minutes)
- **55 minutes** (counts). The findings on where the program stands are sound and well supported. But the General Manager would certify an overconfident forecast to the regulator, and the Board would choose between plans on an uneven comparison.
  - In the regulator paragraph, replace "will bring PB-2 past 30 percent" with the 24 to 47 percent range and its unconfirmed areas, and say the reductions rest on five storms. (15 minutes)
  - Rework the plan comparison so both options treat the shared contractor's half pace alike, then correct the 36 percent and 2.7 forecasts and the reasons given for the choice. (40 minutes)
- **75 minutes**. The findings on where the program stands are sound and well supported. But the manager would be certifying an overconfident forecast to the regulator, and the Board would vote on a plan comparison that favors the recommendation.
  - In the regulator paragraph, give the 24 to 47 percent range for PB-2, the peak flow range and the unconfirmed drain areas, instead of saying the work "will" pass 30 percent. (15 minutes)
  - Rework the recommended plan's forecast and schedule to allow for one contractor doing both drain removal and PB-1 sealing, which Ethan's draft says halves the pace. (35 minutes)
  - Correct the "half and half" row in the plan comparison to assume biggest sites first, and restate why the recommended plan is still preferred. (20 minutes)
  - Replace the claim that sealing connections will hold PB-1 near 35 percent with a statement that the benefit is unknown until the camera inspection. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The recommended plan removes drains "at full speed" while the same contractor also seals PB-1 pipe connections that fall. The Authority's own draft says doing two jobs halves the pace. The memo never mentions this, so its 36% and 2.7 MGD forecasts may be too hopeful. *(reasoning or advice)*
2. The paragraph for the regulator says Phase 3 "will bring PB-2 past 30 percent" with no range. The memo's own range is 24 to 47 percent and rests on unconfirmed 2022 drain areas. The General Manager would be certifying a forecast that could fail. *(missing)*
3. The plan table makes "half and half" look worse by assuming half speed removes only half the drained area. Doing the biggest sites first would give about 39% and 2.7 MGD, as good as the recommended plan. Only a workbook note admits this. *(reasoning or advice)*
4. The memo expects sealing PB-1 house connections to hold that area near 35 percent, but no calculation supports it and the memo calls the cause unproved. It should say the benefit is unknown until the camera inspection. *(reasoning or advice)*

Slips that would do no harm:

1. To show the dry winter's effect, the memo cites a 36 percent drop in the untouched area, PB-3. Dry ground explains only about 22 percent; the rest came from the February creek repair and a snow event. The final results are not affected. *(fact or figure)*
2. The regulator paragraph implies the 35, 15 and 25 percent reductions use all the storms. They come from only the five storms before the February creek repair. Using the whole winter gives nearly the same figures, but the basis should be stated. *(missing)*

The verdict: The work measures the program's progress correctly, explains why the tracker read too high, and rightly advises against the drafted Phase 3. Its forecasts for the replacement plan are too confident: they ignore the one-contractor limit, and the regulator paragraph omits the risk of falling short.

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
| What it does best | It finds the faulty sensor, snow event, dry winter and creek repair behind the tracker's inflated figures, and corrects each in a traceable workbook. | It finds the faulty meter, dry winter, snow event and creek repair behind the flattering tracker figures, and corrects for each with workings shown. | It finds the faulty sensor, dry winter, snowstorm and creek repair behind the tracker's figures, and corrects for each in a traceable workbook. |
| What holds it back | The regulator paragraph says Phase 3 will bring PB-2 past 30 percent without its 24 to 47 range, and the half-speed limit goes unmentioned. | The Phase 3 forecast ignores the crew's half-pace limit, and the regulator paragraph states the PB-2 result without its 24 to 47 percent range. | Phase 3 forecasts are too confident: the crew's half-pace limit goes unmentioned, and the regulator paragraph promises PB-2 will pass 30 percent without a range. |
| Why this grade | The compliance findings are sound and stop the manager certifying wrong numbers. Most engineers would miss at least one hidden data problem. The Phase 3 forecast is somewhat too confident, but a few sentences would fix that. | The findings the manager must sign are sound, and they catch data faults many engineers would miss. The advice to remove drains before more lining is right. The forecast is somewhat hopeful and needs one sentence softened. | It gets the compliance findings right where the tracker was badly wrong, redirects Phase 3 sensibly and explains it plainly. The Phase 3 forecasts need softening before signature, but most engineers would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 31 storms from the raw flow, rain and well files with my own code. R by winter and the reductions match: PB-1 46.3% then 35.2%, PB-2 15.5%, PB-4 25.1%.
- Checked the FM-2 correction against Blue Stem's three hand checks after the swap (ratios 1.15 to 1.17). The 1.16 factor and the 14 percent low reading are right.
- Refitted the Measure B line through the nine 2025-26 storms: 3.23 MGD at 3.2 inches. Matches.
- Checked the snow event, the overflow add-backs, Phase 1 and 2 lining totals (17,800 and 15,100 LF), lateral counts (156 and 133) and the open drain count (34 in PB-2, 2.91 acres). All match the inputs.
- Followed Marcus's steps with last winter's data pasted into the 2026-27 rows and recalculated. The new rows, Results lines and Peak flow column all worked, with no formula errors.
- Recalculated the Phase 3 plan table and traced its assumptions. The formulas run, but the half-and-half row rests on an assumption that conflicts with the biggest-first order.
- Read all four memo pages and the main workbook page images. Nothing overlaps or is unreadable, and the memo meets the four-page limit.

Inspector 2:

- Rebuilt all storm events, dry-day baselines and RDII from the raw rain and flow files: the 30 qualifying storms and winter R values match. 2024-25 gives PB-1 46%; before the PB-3 repair gives PB-1 35%, PB-2 15-16%, PB-4 25%.
- Refitted the FM-4 peak line on nine storms: 3.23 MGD at 3.2 in, 90% range 2.83-3.63. This matches the memo.
- Checked the FM-2 correction against the Blue Stem hand checks: ratios of 1.163, 1.149 and 1.167, so 1.16 is right.
- Re-ran Measure A with 3 and 5 dry days instead of 7: reductions moved by less than 1 point, as the Read me sheet says.
- Compared the workbook's as-exported storm values with Marcus's tracker: they agree, as claimed.
- Recounted the smoke test and work orders: 34 open PB-2 drains covering 2.91 acres, nine biggest = 75%, 42 open sites in PB-1, PB-2 and PB-4, no laterals sealed. All correct.
- Pasted last winter's data into the 2026-27 rows and recalculated: events, storms, results and peak line filled in with no errors.
- Checked the Phase 3 plan against the crew limits in Ethan's draft and the 90-day notice rule: the recommended sequence conflicts with the one-crew limit.
- Compared the DEQ paragraph with the memo and workbook: the headline values match, but the Phase 3 range and the five-storm basis are left out.
- Viewed all four memo pages: within the page limit, and the charts are readable and match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. R is the share of rain that ends up in the sewer. RDII is storm flow less normal dry-day flow. A 'comparison basin' is one left alone, used to see what the weather did. All figures below were worked from the supplied hourly data using the Order's method (events of 0.75 in or more, 72-hour window, dry-day pattern by hour from the nearest seven qualifying dry days). Other sensible choices of dry days move PB-1 and PB-2 by about 2 to 3 points and change no conclusion.
   - The work **agrees**
2. STORMS. 11 in 2023-24, 10 in 2024-25, 9 rain events in 2025-26 plus one snow and ice event (Jan 27, 2026, 0.81 in, air near 30 F) that the Order excludes. Five of the nine fall before the PB-3 repair: Dec 5 (1.18 in), Dec 18 (1.57), Jan 10 (0.96), Jan 19 (1.86), Feb 5 (1.12). Four after: Feb 21 (1.31), Mar 8 (1.66), Mar 24 (0.87), Apr 13 (1.42).
   - The work **agrees**
3. RAIN-WEIGHTED R, % (PB-1 / PB-2 / PB-3 / PB-4).<br>2023-24: 5.70 / 5.39 / 4.82 / 4.30 (PB-4 includes the overflow volumes; 3.7 without).<br>2024-25: 3.42 / 6.07 / 5.36 / 4.40.<br>2025-26, five events before the repair, FM-2 corrected: 2.91 / 3.57 / 3.88 / 2.51.<br>2025-26, four events after the repair: 3.07 / 3.78 / 2.45 / 2.74. PB-1 and PB-2 rise about 5%, PB-3 falls 37%, so the repair cut PB-3 by about 40% (factor 0.60).
   - The work **agrees**
4. ADJUSTED REDUCTION = 1 - (basin R this winter / basin R baseline) / (PB-3 R this winter / PB-3 R baseline).<br>PB-3 ratio: 1.11 in 2024-25, 0.80 in 2025-26 before the repair.<br>PB-1: 46% in 2024-25, 36.5% in 2025-26 (95% range about 32 to 42). Achieved, thin margin, slipping.<br>PB-2: about -1% in 2024-25, before its work, which shows the method is sound; 18% in 2025-26 (95% range about 14 to 21). Not achieved.<br>PB-4: 8% in 2024-25, before its work, which shows how noisy it is; 27% in 2025-26. A 2% error in FM-4 in one winter moves it to about 17 or 37%. Without the overflow volumes about 14%. Not yet demonstrated.<br>A regression of R on OW-1 depth is an acceptable alternative. It gives about 41% for PB-1 and 23% for PB-2, with the same conclusions.
   - The work **agrees**
5. WRONG ANSWERS TO RECOGNISE. Tracker: PB-1 50%, PB-2 42%. Same without the snow event: 48% and 40%. Adjusted with all nine storms and FM-2 corrected: PB-1 22%, PB-2 about 0%. Adjusted correctly but FM-2 not corrected: PB-2 25%, PB-4 14%.
   - The work **agrees**
6. MEASURE B. Highest FM-4 hour in 2025-26 was 2.34 MGD, in the 1.86-in storm. A straight line of peak-hour flow against event rain gives 3.2 MGD at 3.2 in using all nine events, 3.1 using the first five and 3.4 using the last four (90% range roughly +/-0.4). Taking RDII in proportion to rain and adding dry-day flow gives about 3.8 to 4.2. All exceed 2.75, so not achieved. A wet winter would be worse. A baseline fit must leave out or correct the Jan 9 and Mar 23, 2024 storms, when the full trunk capped FM-4 near 3.5 MGD. Uncapped baseline storms project to about 4.3 MGD, so there is real improvement, but not enough.
   - The work **agrees**
7. MEASURE C. Wet-weather overflows were at 2.71, 2.58, 3.04 and 2.52 in. Storms of 2.18 in (Dec 2023, before any work) and 2.37 in (Feb 2025) caused none. The largest rain in 2025-26 was 1.86 in. The projected peak is close to the full-pipe capacity of the 18-in trunk (about 3.5 MGD from its size and slope), so an overflow in the 3.2-in storm cannot be ruled out. Not yet demonstrated.
   - The work **agrees**
8. PB-2 DIAGNOSIS. Peak-hour RDII per inch, baseline to 2025-26 before the repair: PB-2 0.398 to 0.362 MGD, PB-3 0.316 to 0.301. Adjusted peak reduction is about 5% against 18% for volume. PB-1, where two storm inlets were cut off as well, fell about 38% at the peak. Any sound measure of the fast part of the response is acceptable.
   - The work **agrees**
9. SIZING. Smoke-test sources in PB-2 total 129,650 sq ft. Two (ST-015 and ST-016, 2,860 sq ft) were disconnected, leaving 126,790 sq ft or 2.91 acres. With 90% runoff that is 2.91 x 0.9 / 210 = 1.25 points of R. PB-2 would drop from 3.57 to about 2.3 against a weather-adjusted baseline of 5.39 x 0.804 = 4.33, a reduction near 46%. Removing half gives about 32%. The three largest (Orchard Terrace Apartments 31,500, church lot 22,400, former market 13,800; 67,700 sq ft) give about 33%, just past 30%. Runoff of 0.8 to 0.95 is acceptable. Lining the remaining 5,900 ft in proportion to the first 15,100 ft (18%) adds about 7 points, for about 25%, still short. Removing all the sources would cut the FM-4 peak by roughly 0.4 to 0.5 MGD, which brings Measure B close to 2.75 but does not assure it; saying so is a sign of strong work.
   - The work **agrees**
10. PHASE 3. Model answer: written notices in June, largest three sources first, the rest by fall. Use the lining capacity of about 8,500 ft that remains on PB-1 (6,800 ft of mains unlined, laterals never sealed) or on the PB-2 remainder, after camera or flow checks. Leave PB-3 unlined until the winter 2026-27 data are in. Other plans are acceptable if they put the disconnections first, fit the capacity limit and keep a credible way to adjust for weather, such as keeping one branch of PB-3 unlined with its own meter. The revision needs DEQ's written agreement, requested with the June 1 evaluation.
   - The work **agrees**
11. MONITORING. Keep PB-3 as comparison with a new baseline of about 4.82 x 0.60 = 2.9%, or tie it to OW-1. Check every meter by hand at installation, after each sensor change and after large storms, and correct beyond a set limit such as 5 or 10%. Improve the FM-4 calibration or meter PB-4 directly. Keep a log of repairs by basin.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The last winter was dry. Groundwater at well OW-1 was about 2.5 to 3 ft lower than in the baseline winter, so every basin leaked less, including PB-3, where nothing was built. The professional uses PB-3 as a comparison basin. No file says to do so; the Order only says ground conditions must be accounted for.
- PB-3 stopped being an untouched basin on Feb 12, 2026. A creek-crossing pipe was replaced and four manholes sealed (WO 26-010, one row among about 200 in rehab\_and\_work\_orders.xlsx; FM-3 note of 3/17/26 supports it). R in PB-3 drops about 40% overnight. Using all the winter's storms pulls PB-1 down to about 22% and PB-2 to about zero, so a half-careful answer fails PB-1 wrongly. Use the five rain events before the repair, or rescale.
- FM-2's velocity sensor was swapped on Jan 6, 2026 and then read 14% low. The field log gives meter and hand readings but no comment. FM-2 dry-day flow drops from 0.166 to 0.144 MGD the same day, while the PB-4 difference rises from 0.115 to 0.140. Divide by 0.86 from that hour on.
- PB-1 looks better each winter in the tracker (40% then 50%) but, adjusted, it is slipping (46% then 36%). 2024-25 was wet and hid the full gain; 2025-26 was dry and hid the loss.
- The large storms that would test peak flow and overflows did not happen in 2025-26 (largest rain 1.86 in). In the baseline winter FM-4 topped out near 3.5 MGD because the trunk was full and the rest overflowed at MH 4-06, so baseline peaks from the two largest storms are capped and their lost volume must be added back.
- The draft Phase 3 puts first the work that does least for PB-2, holds back the work that would do most, removes the comparison basin before the final evaluation, and leaves out PB-1. Crew capacity does not allow everything, so something must be deferred. PB-3 lining is the best thing to defer: PB-2 shows lining alone hardly lowers the peak.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | PB-1 reduction for winter 2025-26, adjusted for the drier winter, and its status. | States a PB-1 reduction of about 36% (accept 32 to 41%) against the baseline winter, called achieved at the interim stage, with a range or other uncertainty and a remark that the margin over 30% is thin. |
| c2 | 10 | PB-2 reduction for winter 2025-26, adjusted, and its status. | States a PB-2 reduction of about 18% (accept 13 to 23%), called not achieved, and says why the tracker's 42% is wrong. |
| c3 | 12 | Uses PB-3 as the untouched comparison basin, and only for storms before its February 2026 repair. | Measures PB-1, PB-2 and PB-4 against PB-3 (R fell about 20% there with no work) AND finds the creek-crossing repair of Feb 9-12, 2026 (WO 26-010, MH 3-22 to 3-23), so uses only the five rain events of Dec 5 to Feb 5, or corrects PB-3 for later ones (a factor near 0.6). |
| c4 | 7 | Finds and corrects the FM-2 sensor that read low from January 6, 2026. | Says FM-2 velocity and flow read about 14% low (meter/hand ratio 0.86, accept 0.85 to 0.88) from 11:00 on Jan 6, 2026 to season's end, and divides only those flows by that ratio. |
| c5 | 7 | Treats PB-4 as not yet demonstrated and explains why the number is weak. | Reports PB-4 as not yet demonstrated, central value about 27% (accept 12 to 35%), because it is a small difference between large meter readings. Shows the effect of meter error, e.g. 2% on FM-4 moves the answer about 10 points, or that PB-4 showed about 8% 'reduction' in 2024-25 before any work. Adds the 305,000 and 155,000 gallon overflows to the baseline. |
| c6 | 8 | Projects peak-hour flow at FM-4 for the 3.2-inch storm and compares it with 2.75 MGD. | Estimates about 3.2 to 3.4 MGD (accept 3.0 to 4.2) from winter 2025-26 storms, states Measure B is not achieved, gives an uncertainty, and says the winter's highest reading (2.34 MGD) came from a storm of only 1.86 inches. |
| c7 | 5 | Rejects 'no overflows last winter' as proof that the overflow measure is met. | Reports Measure C as not yet demonstrated (or not achieved), because the largest 2025-26 storm was 1.86 inches while logged wet-weather overflows all came at 2.5 inches or more, and storms up to about 2.2 inches passed without overflow even before any work. |
| c8 | 8 | Sees that PB-1's gain is shrinking, the opposite of what the tracker shows. | Shows adjusted PB-1 reduction fell from about 46% in 2024-25 (accept 43 to 49%) to about 36% in 2025-26, while raw figures rose from 40% to about 48 to 50%. Warns that the same loss again would put it under 30% by the final evaluation. Offers a likely cause, e.g. groundwater moving to unsealed laterals and unlined mains. |
| c9 | 8 | Explains that PB-2's remaining problem is fast roof and yard drainage, which lining mains cannot fix. | Shows from flow data that PB-2's storm peaks barely fell (about 5% after adjustment, accept 0 to 12%) while volume fell about 18%, and concludes that what is left is largely direct inflow from roof leaders and drains found in the 2022 smoke test and still connected. |
| c10 | 8 | Moves the PB-2 roof and yard drain disconnections to first place, with a sized benefit. | Puts item 3-4 ahead of 3-1; totals open PB-2 connections at about 127,000 to 130,000 sq ft (2.9 to 3.0 acres); estimates PB-2 would pass 30% (about 35 to 47% if most are removed, about 33% for the three largest). Says lining the other 5,900 feet would reach only about 22 to 27%. |
| c11 | 6 | Gives a Phase 3 that fits the crew limits and does not spoil PB-3 as the comparison basin. | Recommends leaving PB-3, or a metered part of it, unlined until after winter 2026-27 because lining removes the comparison basin. Fits disconnections plus no more than about 8,500 feet of lining before Dec 31, allows for the 90-day notice (sent by about September), and notes DEQ must agree in writing. Work in PB-1 is a strong use of the lining capacity. |
| c12 | 5 | Gives specific monitoring changes for winter 2026-27 that fix the weaknesses found. | Includes at least three: reset the PB-3 baseline after the February repair; check meters by hand before and after any sensor change with a set limit for correction; calibrate FM-4 better or measure PB-4 directly; a backup comparison basin or well-based method; log every repair by basin; a plan for capturing or projecting a large storm. |
| c13 | 3 | The DEQ paragraph is ready to paste, short and true to the findings. | One self-contained paragraph using the Order's own terms for Measures A (PB-1, PB-2, PB-4), B and C, with key figures and the uncertainty, the Phase 3 revision request, and no claim the memo does not support. |
| c14 | 3 | Memo is clear to a lay board chair and the workbook can be extended by Marcus. | Memo leads with the answers, explains terms such as R in plain words, and has at least one chart that shows the adjusted result against 30%. Workbook has a row per storm, visible inputs for corrections, and live formulas from storm rows to results. |

Fatal mistakes:

- Tells Alexis or DEQ that both PB-1 and PB-2 have achieved the 30% reduction, or that all measures are met.
- The DEQ paragraph certifies Measure B or Measure C as achieved because of last winter's readings or lack of overflows.
- No results worked from the hourly flow data: the memo only repeats the tracker's figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
