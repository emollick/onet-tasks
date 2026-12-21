# Review the residential peak demand study

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8958

> **O\*NET task:** Evaluate the statistical methods and procedures used to obtain data to ensure validity, applicability, efficiency, and accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review how an electric utility sampled and metered homes to estimate their peak demand, correct the figures, and advise whether they can be filed in a rate case. |
|:---|:---|
| Employer (invented) | Rolling Fork Power & Light Company, Liberty, KY |
| To hand over | Word memorandum of up to five pages and a supporting Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Rolling Fork Power & Light Company**  
> Load Research, Liberty, Kentucky
>
> 13 July 2026
>
> **To:** The statistician assuming the review of LR-2026-03  
> **From:** Grace Carlson, Senior Statistician  
> **Subject:** Methods review of the residential class demand study
>
> I leave this post on Friday and must pass the review of report LR-2026-03 to you. I have gathered the papers but have not begun the work.
>
> The report was prepared by Kenneth Novak. It estimates the demand of our residential customers at the hour of the system peak in each month of 2025. The Company proposes to use these figures to divide production cost among the customer classes in the rate application due on 30 September. Mr. Andrew Willis, Director of Rates and Regulatory Affairs, must decide whether they may be filed, and he will rely on your opinion. He is not a statistician.
>
> Please review the methods and procedures by which the figures were obtained, from the drawing of the sample through metering, data handling, expansion and the statement of precision. Then provide the following by Wednesday, 22 July:
>
> 1. **A memorandum to Mr. Willis** (Word, .docx, no more than five pages). It should state:
>    - whether the twelve monthly demands and their average may be relied upon for the filing;
>    - your findings, in order of consequence, each with its effect in megawatts where the files allow it, or your reasoning where they do not;
>    - the monthly demands, the average and the precision that you would yourself support;
>    - your advice on Mr. Terry Harris's proposal to enlarge the sample;
>    - what the Company should do between now and the filing, and by what dates;
>    - one paragraph on the accuracy of the figures that our witness could adopt in sworn testimony.
>
> 2. **A supporting workbook** (Excel, .xlsx) containing your calculations, arranged so that Mr. Novak can trace each number in the memorandum to its source.
>
> The folder holds the report and its program, the 2023 sampling plan, the substation frame and the selection log, the 2025 meter data with the notes that describe it, system peaks and class sales, and messages from Mr. Harris and Ms. Minh Thibodeaux. Everyone concerned has already sent what they have, so please work from these papers.
>
> I am grateful to you for taking this on.
>
> Grace Carlson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AMI-DOC-017\_Interval\_Export\_Notes.docx](inputs/AMI-DOC-017_Interval_Export_Notes.docx) · Word document, 39 KB
- [Harris\_sample\_expansion.eml](inputs/Harris_sample_expansion.eml) · email, 1 KB
- [LR-2023-01\_Sampling\_Plan.docx](inputs/LR-2023-01_Sampling_Plan.docx) · Word document, 39 KB
- [LR-2026-03\_Residential\_Class\_Demand\_Report.pdf](inputs/LR-2026-03_Residential_Class_Demand_Report.pdf) · PDF, 163 KB
- [Thibodeaux\_use\_of\_CP\_demands.eml](inputs/Thibodeaux_use_of_CP_demands.eml) · email, 2 KB
- [peak\_day\_intervals\_2025.csv](inputs/peak_day_intervals_2025.csv) · CSV table, 592 KB
- [rs\_cp\_2025.sas](inputs/rs_cp_2025.sas) · SAS file, 4 KB
- [site\_monthly\_kwh\_2025.csv](inputs/site_monthly_kwh_2025.csv) · CSV table, 16 KB
- [site\_selection\_log.xlsx](inputs/site_selection_log.xlsx) · Excel workbook, 30 KB
- [substation\_frame\_2023.xlsx](inputs/substation_frame_2023.xlsx) · Excel workbook, 12 KB
- [system\_peaks\_and\_class\_sales\_2025.xlsx](inputs/system_peaks_and_class_sales_2025.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LR-2026-03\_Review\_Workbook.xlsx](output/LR-2026-03_Review_Workbook.xlsx) · Excel workbook, 2.0 MB
- [Memo\_Willis\_LR-2026-03\_Review.docx](output/Memo_Willis_LR-2026-03_Review.docx) · Word document, 151 KB

Memo\_Willis\_LR-2026-03\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Willis_LR-2026-03_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Willis_LR-2026-03_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I have finished the review of LR-2026-03: a four-page memorandum to Mr. Willis and a supporting workbook. My advice is that the twelve demands and their average should not be filed.
>
> **Send one request now, ahead of the memo.** January 2025 hourly meter data are reduced to daily totals on 1 August. A written hold must reach AMI Operations by Friday, 24 July. The wording is in the workbook, sheet "Dates".
>
> | 12-month average | Report | Supported by this review |
> |---|---|---|
> | Demand | 410.6 MW | 390.7 MW |
> | Margin at 90% confidence | ±2.0% | ±13.7% (±54 MW) |
>
> - **Precision:** the program treated 272 accounts at only 14 substations as if they were independent, and the twelve months as separate samples. By my calculation no month meets the ±10% standard.
> - **Level:** the report is about 20 MW too high, or roughly \$6.0 million a year. Most of this (16.5 MW) comes from reading the wrong hour at five substations on Central time. The rest comes from discarding genuine zero readings and from faulty weights.
> - **Mr. Harris's proposal:** I advise against it. Ten more accounts at each of the same 14 substations would only move ±13.7% to ±13.4%.
> - **A better course:** draw 1,500 existing meters at random across the whole system. The extract has no internal charge and can be back before the cost model closes on 28 August. I expect about ±2% on the average and ±3% in each month.
>
> **Points to know before it goes out**
> - The papers do not state the county time zones. I took them from the federal rules, and the substation load records confirm them.
> - The files hold no 2025 demands for the 75 accounts passed over in 2023. Their effect is bounded in the memo but not measured.
> - Bronston accounts for about half the spread between substations, and its peak-day readings look unusually high. I found no error and kept it, but AMI Operations should check it.
> - The testimony paragraph describes the corrected figures from the present sample. Its numbers must change if the new sample is used.
>
> **For you to complete:** the memo is dated 22 July 2026, and the "From" line is blank for the reviewer's name. The action table commits that reviewer to checking the new sample and estimates.
>
> The workbook reproduces every figure in the report's results tables, and its "Memo trace" sheet links the memo's calculated numbers to their cells.
>
> Files are in output/:
> - Memo_Willis_LR-2026-03_Review.docx
> - LR-2026-03_Review_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the twelve demands, the average and its margin from the raw data, and they match. The memo answers every request clearly with workable dates. The known slips are small wording or rounding points that change no decision.
- **Nothing** (counts). I recalculated the twelve demands, the average and the margins from the raw meter data, and they match. The advice, dates and testimony are sound. The known slips change no decision; the reviewer only adds their name.
- **Nothing**. The memo answers every question asked, catches the report's serious errors, and its figures trace to a working spreadsheet. The known slips are a rounding difference and loose wording; none changes the advice. The reviewer just adds their name.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says allowing for the same homes being read every month "alone" raises the margin from ±2.0 to ±5.2 percent. The 5.2 also includes the corrected hours, zeros and weights. Alone, on the report's data, it is about ±5.4. *(reasoning or advice)*
2. The memo and workbook guide say the "Memo trace" sheet lists every number in the memo. It omits some, including the seasonal accounts' "under 1 percent of energy" and the monthly changes. They can be found on other sheets. *(missing)*
3. The memo gives the residential share in the original report as 57.5 percent. The workbook cell it is traced to shows 57.6 percent (57.55 before rounding). *(fact or figure)*

The verdict: A sound, clear review. It rightly advises against filing, corrects the average from 410.6 to 390.7 MW with an honest ±13.7 percent margin, and sets a workable plan with dates. Only small slips in rounding, wording and number tracing were found.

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
| What it does best | It finds the hidden time-zone and clustering errors, corrects the figures, and spots that January data will be erased unless held now. | It finds the hidden time-zone error and the understated margin, corrects both in megawatts, and spots a free 1,500-meter sample that meets the deadline. | It finds every serious flaw, including the hidden time-zone error, prices each in megawatts and dollars, and offers a free fix before the deadline. |
| What holds it back | A few technical passages are dense for a non-statistician, and the step from 2.0 to 5.2 percent is slightly misdescribed. | The memo says repeated homes "alone" raise the margin to ±5.2 percent, though that figure includes other corrections, and the trace sheet omits a few numbers. | A few small wording and tracing slips, such as attributing the rise to ±5.2 percent to one cause alone. |
| Why this grade | It gives the director a clear no, corrected figures with honest margins, and a free, workable fix with dates. Most professionals would miss at least one key error or the data-erasure deadline. The slips are trivial. | It gives a clear "do not file", corrected figures with honest margins, and a dated plan that saves January data from erasure. Most professionals would miss at least one of these. The confirmed slips change no decision. | It gives the director a clear "do not file", corrected figures with honest margins, dated actions and usable testimony. Live formulas back the results. Many professionals would miss the time-zone error or the data-erasure deadline. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the report's program in Python from the CSV files: the 12-month average is 410.64 MW, with 153 status-A zeros dropped, 31 readings missing and 66 accounts re-sorted. All agree with the memo and workbook.
- Computed the corrected estimate independently (Central-time hour, zeros kept, substation-stratum design weights): the average is 390.69 MW. All twelve months match to the decimal.
- Computed the between-substation standard error with t on 13 d.f.: ±13.70% (±53.5 MW) on the average and 12.3% to 16.2% by month. All match Section 3.
- Recomputed the step effects: clock -16.47, zeros -1.95, strata -0.92, substation weights -0.61 MW. All match the findings table, and the dollar conversions are right at \$0.29993 million per MW.
- Checked the county time zones for all 81 substations in the workbook: correct for Kentucky. The January telemetry confirms the one-hour shift, and Figure 1 is drawn and described correctly.
- Checked the 2023 selection repeat, the 355 accounts drawn and 75 passed over (18 seasonal, 57 other), and their weighted shares: correct.
- Checked the Harris calculation (13.7 to 13.4, and 12.9 if every account were metered) and the 1,500-account planning figures (2.3% to 3.0% by month, 2.1% on the average): the formulas are sound.
- Checked the retention, hold and extract dates (24 July, 1 August, 12 August, 7 August latest) against AMI-DOC-017 sections 5 and 6: correct.
- Compared the workbook's Intervals and Log sheets with the source files row by row: no differences. No error cells were found, and the formulas are live.
- Viewed all four memo pages: readable, within the five-page limit, and every item in the brief is present.
- Compared Memo trace with the memo text: a few numbers have no entry, and one rounded figure differs.

Inspector 2:

- Re-ran rs\_cp\_2025.sas logic in Python from the CSVs: all 12 report demands, site counts and the 410.6 MW average reproduced, as the memo claims
- Applied the corrections in sequence (Central-time hour, keep status-A zeros, strata as drawn, substation weights): 394.2, 392.2, 391.3, 390.7 MW; every monthly supported figure matches the memo
- Recomputed the precision from the 14 substation totals: 12.7% with z=1.645, 13.7% with t on 13 d.f.; the monthly margins agree at 12.3 to 16.2%
- Checked the alternative variance formulas: successive differences 12.7%, seven pairs 9.7%, with seven months under 10%; all as stated
- Counted 153 genuine zeros dropped (all from stratum 1), 31 missing readings, 66 accounts moved between strata and 99 Central-time accounts; all correct
- Recomputed the passed-over accounts: 75 of 355, 18 seasonal (3.0% of accounts, 0.86% of energy), 57 others (14.0%, 13.0% of energy); the 3.4 and 5.1 MW sensitivities are right
- Repeated the PPS substation selection: the same 14 substations are hit
- Checked the county time zones and the January telemetry: the one-hour shift holds at all five Central substations
- Checked the Bronston and Greensburg figures (368.0 MW without Bronston, 53% of the spread, 2.3 and 0.8 times the average day): correct
- Checked the Harris proposal variance split and the 1,500-account planning precision: the formulas and results are sound
- Checked the retention, hold and extract dates against AMI-DOC-017: 24 July, 1 August, 12 August and 7 August are all correct
- Scanned the workbook for formula errors and compared Memo trace with the memo: no errors, one rounding mismatch
- Compared step 2 of the precision build-up with the same allowance applied to the report's own data: 5.4% against the memo's 5.2%
- Viewed all four memo pages: legible, within the five-page limit, all requested parts present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY FIGURES WERE OBTAINED. All were computed from the supplied files. The main estimates and margins were computed twice by separate programs, and a substation jackknife gives nearly the same margins (13.6% for the average).
   - The work **agrees**
2. PUBLISHED FIGURES (reproducible from the files): Jan 639.6, Feb 565.2, Mar 414.2, Apr 310.5, May 284.9, Jun 381.5, Jul 441.7, Aug 410.7, Sep 354.9, Oct 251.3, Nov 375.2, Dec 498.0; average 410.6 MW; monthly margins 6.0% to 7.7%; average 2.0%.
   - The work **agrees**
3. CORRECTED FIGURES, MW, with margin at 90% confidence (t = 1.771, 13 df): Jan 582.9 (12.3%), Feb 532.2 (13.4%), Mar 387.5 (15.4%), Apr 290.8 (13.0%), May 276.7 (13.9%), Jun 368.9 (16.1%), Jul 433.8 (14.4%), Aug 398.9 (16.2%), Sep 348.8 (14.1%), Oct 246.4 (14.6%), Nov 360.1 (13.1%), Dec 461.2 (15.8%). Average 390.7 MW, standard error 30.2 MW, margin 13.7%, or 53.5 MW; interval 337 to 444 MW. Change from published: average -19.9 MW (-4.9%); January -56.7 MW (-8.9%); July -7.9 MW (-1.8%).
   - The work **agrees**
4. METHOD. (1) For the five Central Time substations use the column one hour earlier than the Eastern peak hour. (2) Keep zeros with status A; drop only status M at that hour. (3) Weight = [121,022 / (14 x accounts in substation)] x [accounts in that substation and original stratum / sites used there that month]. (4) Demand = class energy x weighted kW / weighted kWh. (5) For each site take weight x (kW - ratio x kWh), scale to MW, total by substation, and use variance = 14/13 x sum of squared deviations of the 14 totals. For the average, average each substation's twelve monthly totals first, then apply the same formula.
   - The work **agrees**
5. EFFECT OF EACH CORRECTION ON THE 12-MONTH AVERAGE, made alone: hour -16.5 MW (January -49, July -7); zeros -2.0; original stratum -1.5; original stratum plus substation weights -1.5. Cumulative, in this order: hour and zeros 392.2; plus original stratum 391.3; plus substation weights 390.7. Because effects interact, step sizes depend on order; accept any stated order.
   - The work **agrees**
6. HOW THE 2.0% BECOMES 13.7%. Allowing only for the months being correlated, with no substation effect, gives about 5.2%. Allowing only for substations, with months independent, gives about 4.2%. Both together give 13.7%. The design effect on the average is about 6.
   - The work **agrees**
7. ACCEPTABLE VARIANTS for the margin of the average: 12.7% with 1.645 in place of t; 11.8% to 12.7% with successive differences in frame order; multiply by about 0.91 if a first-stage finite population factor is used; about 15% to 16.5% if substation variance is computed on uncorrected or partly corrected weights. Every defensible version exceeds 10%, so the conclusion does not depend on the choice. NOT acceptable: 8.3%, from crossing usage strata with substations.
   - The work **differs, and the work is right**: Work also reports 9.7% from seven adjacent pairs; it recomputes correctly and is openly set aside as unreliable.
8. MEAN-PER-CUSTOMER ESTIMATE. Multiplying a weighted mean kW by 2025 customers gives about 368 MW. It is legitimate but less suitable than the ratio method; give c2 half if it is explained. The ratio method itself is sound and should be kept.
   - The work **does not give this**: No mean-per-customer estimate is given; the request did not ask for one.
9. THE REPORT'S REPRESENTATIVENESS CHECK (sample average 1,207.5 kWh against 1,222.0) proves little. It tests energy, not demand at one hour, and it depends on the re-sorted strata; with correct weights the sample mean is about 1,153 kWh, 5.6% low. The ratio method adjusts for this.
   - The work **agrees**
10. PASSED-OVER ACCOUNTS. 355 drawn, 280 enrolled; skipped: 33 signal, 18 seasonal, 15 refused, 9 no access. Seasonal accounts are about 3% of accounts and 0.9% of energy when weighted. Worst case is about 0.9% of 390.7, or 3.4 MW. The frame dates from July 2023, and the class has grown about 3.7% since; new accounts are not represented. This is worth a mention and is small.
   - The work **agrees**
11. HARRIS PROPOSAL. About 11% of the variance of the average comes from within substations (16% to 29% in single months). Raising 20 accounts per substation to 30 removes a third of that part only: 13.7% becomes about 13.4%, and monthly margins fall by roughly 3% to 5% of their size (January 12.3% to about 11.8%). With 20 accounts per substation, about 26 substations are needed for the average to reach 10% and about 34 for every month.
   - The work **agrees**
12. NEW SAMPLE. A stratified sample spread directly over the system (no clustering), with the present stratum shares, is expected to give about 5.3% for the average and 6% to 8% by month with 280 accounts; 3.6% and 4% to 5% with 600; 2.3% and 2.5% to 3.3% with 1,500. Timeline: hold by 24 July; draw list from a current frame by end of July; extract back by mid-August (ten working days); figures ready before 28 August; testimony 11 September; filing 30 September. If the new sample cannot be finished, the acceptable fallback is to file the corrected figures with the honest margin of about 14% and the failure to meet the standard disclosed.
   - The work **agrees**
13. DOLLARS. \$0.30 million per MW: 19.9 MW is about \$6.0 million a year; 53.5 MW is about \$16 million. Residential share of the system average falls from 57.5% to 54.8%.
   - The work **agrees**
14. THINGS THAT ARE SOUND and should not be called faults: the ratio estimator, the stratum boundaries, the systematic draw of substations, the straight-line filling of one- and two-hour gaps (11 to 14 site-months at the peak hour), and the 10%/90% standard itself.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Time zones. system\_peaks\_and\_class\_sales\_2025.xlsx gives peak hours in Eastern Prevailing Time. AMI-DOC-017 section 1 says meter hours are local time with no zone field. The county of each substation is in the frame file and in Appendix B of the report. No file says which counties are on Central Time; the professional must know that Green, Adair, Metcalfe, Clinton and Russell Counties are, while Taylor, Boyle, Marion, Casey, Lincoln, Pulaski and Rockcastle are on Eastern. The January substation telemetry confirms it: at those five substations the metered load matches the sample profile only when shifted one hour. Fix: read one column earlier for those sites.
- Two-stage sample analyzed as a simple stratified one. The plan (section 5) and frame file show 14 substations drawn with probability proportional to size. The report's Appendix A and program step 6 ignore this. Fix: estimate variance from the 14 substation totals with 13 degrees of freedom. A second trap: telling software that usage stratum is the STRATA and substation the CLUSTER treats the four groups in one substation as independent. It gives about 8% for the average and appears to pass.
- Twelve months treated as independent samples. Program step 7 adds monthly variances. The same sites and substations are used all year and substation-level errors correlate about 0.9 from month to month, so averaging hardly reduces the error.
- Weights. The program (step 2, changed 04/14/2026) re-sorts sites by 2025 use, which the report text does not disclose plainly; Table 1 site counts of 53, 78, 68 and 73 do not match the plan's design. The substation's selection probability is left out as well. The right call is to correct both and say the effect is small.
- Data handling that looks alarming but is minor. True zeros were dropped as failed readings (about 2 MW), and seasonal accounts were skipped (at most about 1% of class energy). The obvious response is to condemn the sample for selection bias. The better response is to bound it from the selection log and rank it low.
- The obvious fix is the wrong one, and a better one is expiring. Mr. Harris's 140 accounts go to the same substations and begin after the test year. Stored 2025 data for every meter makes a far better sample possible before 28 August, but January 2025 hourly data is erased on 1 August 2026 under the retention rule in AMI-DOC-017 section 5.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that meters in Central Time counties were read at the wrong hour | States that system peaks are in Eastern Prevailing Time while meter hours are local, and names the five Central Time substations in the sample: Greensburg (Green Co.), Cane Valley (Adair), Center (Metcalfe), Cumberland City (Clinton), Russell Springs (Russell). Says their correct reading is one column EARLIER (H07 for an 8 a.m. Eastern peak, H17 for a 6 p.m. peak). Gives the effect: the published 12-month average is about 16 to 19 MW too high from this cause and January about 49 to 53 MW too high. It is the largest error in the point figures. |
| c2 | 10 | Corrected monthly demands and 12-month average match the key | All twelve months within about 1% of: Jan 582.9, Feb 532.2, Mar 387.5, Apr 290.8, May 276.7, Jun 368.9, Jul 433.8, Aug 398.9, Sep 348.8, Oct 246.4, Nov 360.1, Dec 461.2 MW; 12-month average 390.7 MW (accept 388 to 391.5). |
| c3 | 13 | Recalculates monthly precision treating the 14 substations as the sampling units | Explains that accounts were drawn inside only 14 sampled substations, so customers within a substation are alike and the report's simple stratified formula understates the error. Recomputes from variation BETWEEN substation totals (ultimate cluster, linearized or jackknife). Monthly margins are about 12% to 16% with t on 13 degrees of freedom: Jan 12.3, Feb 13.4, Mar 15.4, Apr 13.0, May 13.9, Jun 16.1, Jul 14.4, Aug 16.2, Sep 14.1, Oct 14.6, Nov 13.1, Dec 15.8. Concludes that NO month meets the 10% standard. Accept 10.5% to 19% if substation-level variance was used and the choices (1.645 or 1.771, finite population factor, successive differences) are stated. |
| c4 | 9 | Corrects the claimed 2.0% precision of the 12-month average | Explains that the same customers and substations are measured every month, so monthly errors move together and do not average out. Gives about plus or minus 13.7% (accept 11.5% to 16.5%), or about 54 MW either side of 390.7 (roughly 337 to 444 MW). States that the average also fails the 10% standard. |
| c5 | 7 | Finds both weighting faults: sites moved between strata, and substation selection ignored | (a) The program re-sorts sites into strata by 2025 use but applies 2023 population counts; a site must keep the stratum it was drawn from. About 24% of the 272 active sites moved. (b) The weight must reflect the chance of the substation being chosen: 121,022/(14 x substation accounts) x (stratum accounts in substation / sites used there). Shows the combined effect is small, about 1.5 to 2 MW on the average. |
| c6 | 4 | Separates true zero readings from missing readings | Notes that the program drops every zero. Zeros with status A are real (barns, wells, empty homes) and must stay; only status M is missing. About 154 true-zero and 31 missing site-months at the peak hour. The effect is small, about 2 MW on the average, and the fault pushes the published figure up. |
| c7 | 7 | Judges the passed-over accounts in proportion, with a bound on seasonal exclusion | Recognizes that seasonal accounts are in the population but were skipped (18 of 355 drawn). Uses their logged frame-year energy to show they carry only about 1% of class energy (0.9% weighted, 1.4% unweighted), so even if they used nothing at the peak the error is at most about 3 to 6 MW. Concludes this is a coverage flaw to fix but not a reason by itself to reject the figures. Also mentions the other 57 skipped accounts (signal, refusal, access) as an unmeasured risk or compares their frame-year use. |
| c8 | 9 | Advises against Mr. Harris's 140 accounts for the right reasons, with numbers | Says no. Adding ten accounts at each of the SAME 14 substations barely helps because most error lies between substations: the 12-month margin goes only from about 13.7% to about 13.4% (accept any figure showing an improvement of 5% or less of the margin for the average), not the fifth he expects. It also yields readings only from September 2026, so it cannot repair the 2025 test year. May add that about 26 substations would be needed for the average and 34 for every month (accept roughly 22 to 40). |
| c9 | 8 | Spots that January 2025 hourly data is about to be erased and calls for a hold | Works out from the 18-month retention rule that January 2025 hourly readings are lost on 1 August 2026, and February's on 1 September. Recommends a written hold to AMI Operations (Steven Hughes) by about 24 July, allowing five working days, and treats it as the first and most urgent action. |
| c10 | 8 | Recommends a new 2025 sample drawn directly from all substations using stored meter data | Recognizes that all districts have had hourly meters since November 2024, so the 2023 reason for clustering is gone. Recommends drawing a fresh stratified sample of Rate RS accounts across the whole system, including seasonal and post-2023 accounts, and pulling the twelve 2025 peak days. Fits it to the service limits (up to 1,500 meters, ten working days, no charge) and to the 28 August model closing. Gives an expected precision: about 6% to 8% a month with only 280 scattered accounts, about 3% to 4% with 1,000 to 1,500, or similar reasoning. |
| c11 | 5 | Gives Mr. Willis a clear decision and what it means in dollars | Opens with a plain answer: do not file the published figures. Puts the correction of about 20 MW at about \$6.0 million a year less residential cost responsibility, and the uncertainty of about 54 MW at about \$16 million either way (\$0.30 million per MW). Findings are ranked with precision and time zone first, small ones last. Readable by a non-statistician. |
| c12 | 5 | Testimony paragraph is accurate and safe to swear to | One self-contained paragraph giving the estimate, the margin and confidence level, the two-stage sample of 14 substations and 272 accounts, and an open statement that the 10% standard is NOT met. No claim of 2% precision or of representativeness based on matching average energy use. Wording a lay witness could say. |
| c13 | 4 | Workbook reproduces the published figures and traces each correction step by step | The workbook reproduces the report's Table 2 and 410.6 MW / 2.0% from the raw files, then shows the corrections one at a time to the final figures, with visible formulas or clearly labeled site-level and substation-level calculations Mr. Novak could follow. |

Fatal mistakes:

- Advises that the published figures (410.6 MW average, plus or minus 2.0%) may be filed as they stand.
- Tells Mr. Willis, or has the witness swear, that the sample meets the 10 percent at 90 percent standard.
- Presents as established fact results that were invented or cannot be traced to the supplied files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
