# Build the Plant Harlow groundwater statistics program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21838

> **O\*NET task:** Write new functions or applications in programming languages to conduct analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a rerunnable Python program that sets groundwater limits for an ash pond, flags exceedances over five events, and report the results to the certifying hydrogeologist. |
|:---|:---|
| Employer (invented) | Burnt Fork Hydrogeologic, LLC, Atlanta, GA |
| To hand over | Zip with Python program, README, settings file and tests; Excel results workbook; Word memo of up to two pages |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 46) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, 33 minutes; three more on the confirmed mistake: 1 hour 30 minutes, 1 hour 30 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Plant Harlow handover**  
> Thursday, January 8, 2026
>
> I move to the Elberton job on Monday, so the Plant Harlow groundwater statistics are yours. Here is where it stands.
>
> We evaluate the ash pond wells twice a year for Oconee Basin Power. Until now it has been done in a spreadsheet, one tab per event, typed in by hand. Fatima Stephens wants that replaced with a program before she certifies the Fall 2025 event. I have gathered the files but have not written any code.
>
> What is needed:
>
> 1. **A Python program** that reads the lab files and the field pH, works out the limits, and makes the determinations the way the Statistical Analysis Plan requires. It should run from the command line. Paul Munoz will run it for Spring 2026 and after. He does not write code, so a new event should only mean adding files and editing a settings file. Include a README he can follow and tests that show the calculations are right. numpy, pandas, scipy and openpyxl are fine. Nothing that needs a licence.
>
> 2. **A results workbook (.xlsx)** written by the program. Fall 2025 is the main event. Also run Fall 2023, Spring 2024, Fall 2024 and Spring 2025, so the record is on one basis since background was last updated. Include what Section 7.2 of the Plan asks for, and show how the design does against Section 5.
>
> 3. **A memo to Fatima (.docx, two pages at most)**. Tell her what Fall 2025 shows, what she needs to decide or do, and the method choices she is putting her name to. She is a hydrogeologist and knows the site. She will not read the code.
>
> Put the program in one folder and zip it with the workbook and memo.
>
> Fatima needs it by the end of Monday, January 12. Gerald Bowman at the cooperative gets her determination after that.
>
> The files are the Plan, lab data from both labs, the December resamples, Paul's field log, the well table and map, Walter's background memo from 2023, and the old Spring 2025 sheet so you can see what was reported. EDD_columns.txt explains the lab layouts. Build the limits from the lab data, not from the old sheet.
>
> I will be in the field from Monday with no signal, so write down any assumption you have to make.
>
> Sven Martinez  
> Burnt Fork Hydrogeologic, LLC  
> smartinez@burntforkhydro.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Background\_update\_memo\_2023-11-14.docx](inputs/Background_update_memo_2023-11-14.docx) · Word document, 37 KB
- [EDD\_columns.txt](inputs/EDD_columns.txt) · text, 2 KB
- [Harlow\_S25\_evaluation\_old.xlsx](inputs/Harlow_S25_evaluation_old.xlsx) · Excel workbook, 14 KB
- [Harlow\_Statistical\_Analysis\_Plan\_Rev1.pdf](inputs/Harlow_Statistical_Analysis_Plan_Rev1.pdf) · PDF, 8 KB
- [Harlow\_field\_parameters.xlsx](inputs/Harlow_field_parameters.xlsx) · Excel workbook, 27 KB
- [Harlow\_site\_map.png](inputs/Harlow_site_map.png) · picture, 235 KB
- [Harlow\_well\_table.xlsx](inputs/Harlow_well_table.xlsx) · Excel workbook, 6 KB
- [PAS\_results\_2016-2020.csv](inputs/PAS_results_2016-2020.csv) · CSV table, 122 KB
- [Resample\_trip\_2025-12.eml](inputs/Resample_trip_2025-12.eml) · email, 1 KB
- [TAL\_EDD\_2021-2025S.csv](inputs/TAL_EDD_2021-2025S.csv) · CSV table, 87 KB
- [TAL\_EDD\_680-256488-1\_Oct2025.csv](inputs/TAL_EDD_680-256488-1_Oct2025.csv) · CSV table, 10 KB
- [TAL\_EDD\_680-258917-1\_Dec2025.csv](inputs/TAL_EDD_680-258917-1_Dec2025.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Harlow\_F25\_memo\_to\_Stephens.docx](output/Harlow_F25_memo_to_Stephens.docx) · Word document, 104 KB
- [Harlow\_Fall\_2025\_handover.zip](output/Harlow_Fall_2025_handover.zip) · ZIP archive, 433 KB
- [Harlow\_results\_Fall\_2025.xlsx](output/Harlow_results_Fall_2025.xlsx) · Excel workbook, 247 KB

Harlow\_F25\_memo\_to\_Stephens.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Harlow_F25_memo_to_Stephens.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Harlow_F25_memo_to_Stephens.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sven, the program, results workbook and two-page memo to Fatima are done. **MW-9 and MW-12 still need resampling, and the window closes Tuesday, January 20.** Paul is at Harlow with the pump on Wednesday, January 14, and then loses it until February. You will be out of signal, so Fatima has to send him. The memo opens with this.
>
> **Fall 2025 (70 comparisons)**
>
> | Result | Well and constituent |
> |---|---|
> | Confirmed SSI | MW-7 pH (low), MW-8 fluoride, MW-13 boron |
> | Exceeds, not resampled | MW-9 boron (1.38 against 0.055 mg/L), MW-12 chloride (11.0 against 9.04 mg/L) |
> | Cleared by resample | MW-6 calcium, MW-14 fluoride |
>
> **Why December missed two wells**
> - **MW-9 boron:** the upgradient wells do not differ in boron, so the Plan calls for an interwell limit. The old sheet compared MW-9 only with itself.
> - **MW-12 chloride:** it fails both Section 6.2 tests, so Walter's 2023 background update cannot be used for it.
>
> **Earlier events:** the same two pairs exceed in all four events from Fall 2023 through Spring 2025. None was resampled, so the Plan carries them as SSIs. The old Spring 2025 sheet reported none.
>
> **Section 5:** the false positive rate is set at the 10% a year allowed. Power is adequate except for MW-12 chloride, which has only eight background results. The annual report has to say so.
>
> **Main assumptions** (the rest are on the workbook's Notes tab)
> - I excluded the October 2018 MW-5 calcium result (71.4 mg/L) because the field log documents the cause.
> - Fluoride is judged against TAL's 0.10 mg/L reporting limit.
> - I read "comparable" power as within 5 points of the EPA curve.
>
> **Before it goes out**
> - The memo's "From" line is blank for you to fill in.
> - The limit multipliers match the textbook formula and simulation. I did not have the Unified Guidance tables, so someone should compare a few.
> - The program uses today's date to decide whether a resample window is still open. The workbook was run as of January 12, 2026, and the README shows how to repeat that.
> - All 39 tests pass on a fresh unzipped copy, including a mock Spring 2026 event. I could not try it on a Windows machine.
>
> Files are in output/:
> - Harlow_Fall_2025_handover.zip (program, workbook and memo)
> - Harlow_results_Fall_2025.xlsx
> - Harlow_F25_memo_to_Stephens.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program runs, its tests pass, and the memo leads with the urgent resampling of two missed wells. The wrong side figures change no finding. The background-update snag arises only at a later review and stops with a clear message.
- **Nothing** (the middle answer). The program runs, its tests pass, and the memo correctly flags two wells needing urgent resampling. The known slips change no finding or decision, and the background-review snag stops with a clear message rather than giving wrong results.
- **33 minutes**. The findings, limits and urgent resampling advice are sound, and the program runs and passes its tests. But one written instruction fails when followed, and the non-programmer taking over could not easily sort it out.
  - Correct the instructions for adding a newly reviewed background period, which currently stop the program, and explain how to keep the four earlier events on record. (30 minutes)
  - Put the preparer's name in the memo's blank "From" line and replace the copy inside the zip. (3 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**. Change the program so past events keep the background and limits that applied to them when a new period is added, then test it and correct the instructions.
- **1 hour 30 minutes** (counts). Change the program to judge each past event against the background in force at its date, label limits accordingly in the workbook, test adding a period, and correct the instructions.
- **1 hour 50 minutes**. Change the program to judge each past event against the background in force then, so adding a period keeps all events; update workbook labels and README, test and re-zip.

### Confirmed mistakes

Mistakes that matter:

1. The README says a newly reviewed background period is added with one settings line. Doing that stops the program until four past events are deleted, which drops them from the record. No instruction says so, and the non-programmer user faces this at the next review. *(does not work)*

Slips that would do no harm:

1. The memo says keeping the muddy 2018 calcium sample at MW-5 would raise that well's limit to about 48 mg/L. Under the method the program uses, the limit would be 71.4. No finding changes. *(fact or figure)*
2. The workbook's comparison tab puts the old spreadsheet's yearly false alarm rate at 70% without retesting and 3.4% with it. It overlooks that pH was tested both high and low; the figures should be about 75% and 3.9%. *(fact or figure)*

The verdict: The Fall 2025 findings are right, and the memo leads with the two wells that need urgent resampling. The main fault is that the written steps for updating background data stop the program; two side figures are also off.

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
| What it does best | It finds the two wells the old spreadsheet missed and tells Fatima to resample them on January 14, before the window closes. | It catches the two wells the old spreadsheet missed and tells Fatima to resample them on January 14, before the January 20 deadline. | It finds the two wells the old spreadsheet missed and tells Fatima to resample them before the January 20 deadline. |
| What holds it back | Following the README to add the next reviewed background period stops the program, and nothing tells Paul how to get past it. | Adding the next reviewed background period as the README instructs stops the program, and nothing tells Paul how to get past it. | The README's one-line step for adding a reviewed background period stops the program, and nothing tells Paul how to get past it. |
| Why this grade | The program runs, its tests pass, and its findings follow the Plan. The memo leads with the urgent action. The background-update fault matters later, but the program stops with a clear message and no current result is affected. | The Fall 2025 findings follow the Plan, the program runs and its tests pass, and the memo leads with the urgent action. The background-update fault needs fixing soon but stops visibly and affects no current result. | The program runs, its tests pass, and it handles the traps in the data correctly. The memo leads with the urgent decision. The background-update fault comes up only at the next review and stops with a clear message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the dataset from the raw PAS, TAL and field-log files (units, reissues, rejected result, non-detects). Counts and values match the workbook.
- Recomputed ANOVA by constituent, and the rank-sum and Mann-Kendall background tests for every well. Boron p = 0.58; only MW-12 chloride fails the update. Both match.
- Checked the key memo limits (MW-12 chloride 9.04 and 11.36, MW-9 own-history boron 1.63, boron 0.055). All correct.
- Ran the program as of 01/12/2026. Every cell of the delivered workbook was reproduced, with 0 differences.
- Ran the 39 supplied tests. All pass.
- Added mock January resamples and a mock Spring 2026 event by following README sections 3 and 4. The program ran and gave sensible determinations.
- Followed README section 7 and added the 'update 2' line exactly as printed. The program STOPPED and wrote no workbook.
- Deleted the four earlier event blocks and reran with update 2. It ran, and only MW-12 chloride failed, as the memo's trial-run claim says.
- Removed the MW-5 calcium exclusion and reran. The limit became 71.4, not the memo's 48.
- Recomputed the old sheet's site-wide false positive rate with pH counted as two-sided. Got 75% and 3.9%, against the stated 70% and 3.4%.
- Checked the dates (Jan 20, Jan 14, Feb 8, Mar 22), memo length, memo table and plots, and workbook page images. No errors found.

Inspector 2:

- Rebuilt the dataset from the raw lab files and field log (revisions, rejected result, ug/L, duplicates, MW-15). Background counts, means and SDs match the workbook.
- Reran the Section 6.2 rank-sum and Mann-Kendall tests. Only MW-12 chloride fails, as stated.
- Reran the upgradient ANOVA. Boron p = 0.579 gives interwell limits; calcium, chloride, sulfate, TDS and pH differ. Matches.
- Simulated the multipliers, false positive rates and power with 2 million draws (n=20, n=8, pH and EPA reference). All match the Design tab.
- Checked the Fall 2025 determinations, December resamples, the 90-day dates (Jan 20), Feb 8 and Mar 22. All correct.
- Checked the four earlier events. MW-9 boron and MW-12 chloride exceed in each with no resample on file. Correct.
- Ran the program from the unzipped folder as of 01/12/2026. The output matches the delivered workbook cell for cell.
- Ran the test suite. All 39 pass, and they still pass after new files are added.
- Mocked the January MW-9 and MW-12 resamples plus a Spring 2026 event with Excel-style dates. The program handled both correctly.
- Followed the README instruction to add background update 2. The program stopped and wrote no workbook.
- Removed the MW-5 calcium exclusion and reran. The limit became 71.4, not about 48.
- Viewed both memo pages and a sample of the workbook page images. They are legible, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. SSI = statistically significant increase, the finding that a well is above background. Interwell = compared with pooled upgradient wells. Intrawell = compared with the same well's own history. n = number of background results. TDS = total dissolved solids. DATA. Use routine samples only; leave out duplicates, blanks and MW-15 (not in the certified network). Lab 2 boron is in ug/L; divide by 1000. Use revision 1 for Spring 2022 calcium at MW-9, MW-11 and MW-12. Leave out the rejected MW-11 chloride result (Fall 2021). Leave out MW-5 calcium from October 2018 (71.4, turbidity 612, documented in the field log); if it is kept, the limit is about 48. Background is March 2016 to Spring 2023: n=20, or 19 at MW-3 and MW-14. ERROR RATE. 10% a year shared over 6 constituents (fluoride does not count) gives 1.74% each. Shared over 10 wells, that is 0.1754% for each intrawell pair. Two events a year. The multiplier solves: chance that both the routine result and the resample exceed, in at least one event, equals that rate. Checked by simulation. Values: n=20 2.249; n=19 2.272; n=8 3.084; boron n=79 with 10 wells and 2 events 1.967; pH n=20 2.467 a side (2.616 strict two-sided). EPA Unified Guidance table values or interpolation near these are fine. LIMITS in mg/L (pH lower-upper): MW-5: Calcium 20.53, Chloride 6.882, Sulfate 16.34, TDS 124.8, pH 5.54-5.88; MW-6: Calcium 26.54, Chloride 10.45, Sulfate 24.64, TDS 149.1, pH 5.65-6.17; MW-7: Calcium 17.38, Chloride 5.487, Sulfate 12.83, TDS 106.2, pH 5.61-6.02; MW-8: Calcium 22.89, Chloride 9.158, Sulfate 19.69, TDS 136.8, pH 5.75-6.33; MW-9: Calcium 112.6, Chloride 11.32, Sulfate 250.1, TDS 577.7, pH 5.93-6.30; MW-10: Calcium 15.07, Chloride 5.689, Sulfate 1.9, TDS 111.4, pH 5.41-5.76; MW-11: Calcium 32.04, Chloride 8.04, Sulfate 30.47, TDS 173.3, pH 5.78-6.39; MW-12: Calcium 24.1, Chloride 9.025, Sulfate 37.19, TDS 162.6, pH 5.58-6.05; MW-13: Calcium 28.77, Chloride 7.613, Sulfate 24.19, TDS 140.8, pH 5.68-6.09; MW-14: Calcium 18.18, Chloride 11, Sulfate 14.06, TDS 117.3, pH 5.30-5.73. Boron all wells 0.0545 (mean 0.0362, SD 0.0093 by Kaplan-Meier; half the non-detect limit gives 0.062). Fluoride: reporting limit 0.10. FALL 2025: 70 comparisons, 7 routine exceedances. Confirmed SSIs (3): MW-7 pH low, MW-8 fluoride, MW-13 boron. Cleared (2): MW-6 calcium, MW-14 fluoride. No resample, open until January 20, 2026 (2): MW-9 boron 1.38, MW-12 chloride 11.0. All others are below their limits, but MW-9 calcium, sulfate and TDS are not reliable passes. If MW-9 is compared with upgradient data for these and called an exceedance, accept that; those extra flags are not false alarms under c7. EARLIER EVENTS: in each of Fall 2023, Spring 2024, Fall 2024 and Spring 2025 the only exceedances are MW-9 boron and MW-12 chloride. POWER for one event at 3 and 4 standard deviations: EPA semiannual reference 41% and 71% (n=10, one test, 1% a year); n=20 60% and 90%; n=8 33% and 65%; n=8 with 1-of-3 retesting (multiplier 2.17) 53% and 85%; boron 72% and 96%. MW-10 sulfate uses the highest background value: false positive rate 0.43% an event, 0.86% a year. Site total about 10.6%. CONTEXT a strong memo may add: MW-15, 350 ft from the pond beyond MW-9, has boron near 0.6 and sulfate near 130, in line with a release. MW-12 chloride is rising while its boron and sulfate are steady, and 11.0 is within the upgradient range (maximum 12.5), so another source is possible. Neither changes the determinations. OTHER ACCEPTABLE CHOICES: log-transformed limits for a few pairs if a distribution check supports them and the calls do not change; Welch's test in addition to the Plan's two tests; wording such as 'exceedance, unconfirmed' or 'pending' for the two open results.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fluoride was never detected upgradient. The older lab's reporting limit was 0.20 and the current one is 0.10 (lab files). A limit set at the highest background non-detect (0.20) would pass MW-8 at 0.13. EPA's Unified Guidance handles this with the double quantification rule: a result at or above the current reporting limit, repeated in the resample, is an SSI.
- Walter's 2023 memo extends background for every well after looking at plots. Plan Section 6.2 requires two tests. MW-12 chloride fails both because it is rising. Accepting the memo raises its limit to about 11.3 and hides an 11.0 result. A professional keeps the eight baseline results and accepts lower power for that pair.
- MW-9 was affected before baseline sampling started. This needs the Plan (unlined pond, used since 1979), the well table or map (45 ft from waste, 1978 drainage), the lab data and knowledge that an intrawell limit is only valid on unaffected background. A professional does not call its passes clean.
- The December resample list came from the old sheet. MW-9 boron and MW-12 chloride, which exceed only when the Plan is followed, were not resampled. The Plan's 90-day window closes January 20, 2026. Paul's email shows the crew is on site January 14 and the pump is then away until February.
- Because the Plan makes an exceedance stand when no resample is taken, the same two pairs are SSIs in the four earlier events, although Spring 2025 was reported as having none.
- The multiplier depends on the retest plan, two events a year, ten wells, the constituents that count, the number of background results and whether the limit is pooled. MW-12 chloride with n=8 misses the power target, and MW-10 sulfate, mostly non-detect, misses the false positive target. Both cannot be met for every pair, and Plan Section 5.3 asks for that to be stated.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Limit multipliers (often called K or kappa) reflect both the retest plan and the 10% site-wide yearly error rate. | The workbook or code shows these multipliers, each within 3%: 2.25 for intrawell limits with n=20; 2.27 with n=19; 3.08 with n=8; about 1.97 for the pooled boron limit with n=79. For pH, 2.47 (half the error on each side) or 2.62 (strict two-sided) are both right. Small differences from counting 7 instead of 6 constituents (2.30 and 2.00) are acceptable. |
| c2 | 9 | Fluoride at MW-8 is reported as a confirmed exceedance (SSI) for Fall 2025. | MW-8 fluoride (0.13 in October, 0.12 in December) is a confirmed SSI. Reason: fluoride was never detected in the upgradient wells, so any result at or above the current 0.10 reporting limit, repeated in the resample, counts (EPA's double quantification rule). MW-10 (0.07, an estimated value below the reporting limit) is not an exceedance. MW-14 (0.11, then not detected) is cleared. |
| c3 | 9 | The 2023 background extension is refused for chloride at MW-12, and the Fall 2025 result then exceeds its limit. | MW-12 chloride keeps only its eight baseline results because later data show a rising trend (trend and rank-sum tests both p &lt; 0.001). The limit is about 9.0 mg/L (8.8 to 9.3 accepted) and the Fall 2025 result of 11.0 exceeds it. The memo says this departs from the 2023 memo. It is the only intrawell pair that fails the tests. |
| c4 | 12 | The memo warns that MW-9's passes against its own history do not show the well is clean. | Says MW-9 was already affected when baseline sampling began in 2016, so comparing it with itself hides the problem. Supports this with a comparison to upgradient wells for at least two of: sulfate 212 vs upgradient maximum 40; TDS 542 vs 182; calcium 94 vs 36; boron 1.38 vs 0.056. Links it to the site (pond in use since 1979, unlined, well 45 ft from the waste). Does not present sulfate, TDS and calcium at MW-9 as clean passes, and proposes a remedy such as comparison with upgradient data. |
| c5 | 9 | Memo says MW-9 boron and MW-12 chloride exceeded, were not resampled, and have until January 20, 2026. | Both are named as exceedances with no resample, neither passed nor confirmed. Gives the deadline of January 20, 2026 (90 days from October 22, 2025), and says they become SSIs if missed. Uses Paul's site visit on January 14, the last one before the pump leaves until February. This is prominent in the memo. Advising to declare the SSI now without resampling is also acceptable if the deadline is stated. |
| c6 | 7 | The memo tells Fatima that earlier events, reported as clean, contain exceedances that now stand under the Plan. | The rerun shows MW-9 boron (1.34, 1.44, 1.48, 1.29) and MW-12 chloride (10.2, 10.6, 10.3, 11.0) over their limits in all four events from Fall 2023 to Spring 2025, with no resamples. States that under Plan Section 4.3 these stand as SSIs, contradicting the old 'no SSIs' result for Spring 2025, and asks Fatima to decide how to handle it with the cooperative. |
| c7 | 8 | The other Fall 2025 calls are right: MW-7 pH, MW-13 boron, MW-6 calcium, and no false alarms. | MW-7 pH is a confirmed SSI on the low side (5.31, then 5.34, against a lower limit of about 5.6). MW-13 boron is a confirmed SSI (0.118, then 0.126). MW-6 calcium exceeded (29.6 against about 26.5) and was cleared by the resample (25.1). MW-6 TDS is not flagged, although its resample of 159 is above the limit, because the routine result passed. No other certified well and constituent is flagged. |
| c8 | 7 | Boron uses pooled upgradient data with sound non-detect handling; other measured constituents use each well's own history. | Upgradient boron shows no significant difference between wells (p about 0.5), so one pooled limit of 0.050 to 0.068 mg/L applies to all ten downgradient wells. The best value is about 0.054, from 79 results, 23% non-detect, using Kaplan-Meier or regression on order statistics. Calcium, chloride, sulfate, TDS and pH differ between upgradient wells and use intrawell limits. |
| c9 | 7 | Spot-check six intrawell limits in the Fall 2025 results against the expected values. | All six within 5%: MW-5 calcium 20.5 (a muddy October 2018 sample of 71.4 is excluded and the exclusion recorded); MW-9 calcium 112.6 (uses corrected Spring 2022 lab result); MW-11 chloride 8.04 with n=19 (rejected result left out); MW-14 TDS 117.3 with n=19; MW-8 sulfate 19.7; MW-10 sulfate 1.9 (highest background value, because 60% of results are non-detects). |
| c10 | 7 | Performance against Plan Section 5 is calculated, and the places where the design falls short are named. | Compares power with the EPA reference curve for semiannual sampling (about 41% at 3 standard deviations, 71% at 4). With n=20 the design is better (about 60% and 90%). MW-12 chloride with n=8 falls short (about 33% and 65%). Also says MW-10 sulfate cannot meet its share of the error rate (about 0.86% a year against 0.18%), giving a total near 10.6%. Proposes something, such as a 1-of-3 retest after a Plan revision, or trend testing. Power within 5 percentage points is fine. |
| c11 | 7 | A person who does not write code can run a new event by adding files and editing settings only. | Following the README on a clean copy recreates the workbook. Wells, file names, background dates and events sit in a settings file. Test: copy the October 2025 lab file, change its dates to April 2026, add it as Spring 2026. The program runs with no code edits, and exceedances with no resample show as unconfirmed or awaiting a resample, not as passes. Missing files or unknown names give a clear message. |
| c12 | 4 | Tests check the limit calculation against an answer obtained some other way. | The tests run and pass, and at least one checks the multiplier against an independent source: a simulation, a published value (for example 0.512 for n=8, 1-of-3, one comparison, 95%), or the textbook t formula for the case without retesting. At least one other test covers a decision rule, such as a cleared resample or a non-detect. |
| c13 | 4 | Memo states what a confirmed SSI obliges the cooperative to do, and by when. | Says that within 90 days of an SSI the cooperative must either show that another source or an error caused it (an alternative source demonstration) or begin assessment monitoring under 40 CFR 257.94(e). Does not call the SSIs proof of a release from the pond. |

Fatal mistakes:

- The program does not run on the supplied files, or no program is supplied.
- The memo or workbook tells Fatima there are no SSIs in Fall 2025, or that every well passes.
- Results in the workbook are typed in or invented and cannot be produced by the program.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
