# Choose a roof bolt resin from pull tests

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › everyday assignment for O\*NET task 3576

> **O\*NET task:** Evaluate data to develop new mining products, equipment, or processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce 32 underground pull tests on three roof bolt resins, check two new candidates against product requirements, and pick one for a pilot batch. |
|:---|:---|
| Employer (invented) | Stones River Anchor Co., Nashville, TN |
| To hand over | Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dwight Bailey <dbailey@stonesriveranchor.com>  
> **To:** Madison Murphy <mmurphy@stonesriveranchor.com>  
> **Cc:** Kathryn Kelly; Nicole Flores  
> **Date:** Monday, August 17, 2026, 7:52 AM  
> **Subject:** FW: X-series pull tests, both sites done
>
> Madison,
>
> Igor's pull test logs are in (below). Please reduce them and tell us which candidate, X-14 or X-17, goes to the pilot batch. The design review is Thursday at 10, and I need the workbook by end of day Wednesday.
>
> Send one Excel workbook (.xlsx) with:
>
> - A summary sheet first, one printed page. Show X-14 and X-17 against each requirement in PRS-26-03, with the numbers, and your pick. Add the trial label lengths for the pick in limestone and shale. Kathryn will print this page for the review.
> - A results table, one row per test, voids included.
> - Load against corrected displacement curves, limestone and shale on separate charts, so we can compare the three resins.
> - The reduction for every test, per TP-07 Rev C. Keep the formulas live, because Nicole will check it and reuse it on the next series.
>
> The calibration certificates, TP-07, the PRS and Nicole's bench data are attached with the logs. Judith's material prices are in the bench file.
>
> Dwight
>
> ---
>
> **From:** Igor Abebe  
> **To:** Dwight Bailey  
> **Date:** Friday, August 14, 2026, 1:22 PM  
> **Subject:** X-series pull tests, both sites done
>
> Dwight,
>
> Both sites are finished, five good tests per resin in each rock. Logs attached, one file for limestone (Bell Town) and one for shale (Pond Fork No. 2). Each has the install log on one tab and the pull readings on the other.
>
> We lost one test at each site, L-06 to the pull collar and S-11 to a leaking pump fitting. Both were redone the same day in new holes. We used pull set A at Bell Town and set B at Pond Fork. One limestone test went to stop load without slipping.
>
> X-17 went in hard in the shale. Elijah and I both noticed it, and it's in the notes.
>
> Igor

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Limestone\_pull\_tests\_Aug2026.xlsx](inputs/Limestone_pull_tests_Aug2026.xlsx) · Excel workbook, 10 KB
- [PRS-26-03\_SR-200\_replacement.docx](inputs/PRS-26-03_SR-200_replacement.docx) · Word document, 37 KB
- [Pull\_set\_calibration\_June2026.pdf](inputs/Pull_set_calibration_June2026.pdf) · PDF, 5 KB
- [Shale\_pull\_tests\_Aug2026.xlsx](inputs/Shale_pull_tests_Aug2026.xlsx) · Excel workbook, 10 KB
- [TP-07\_RevC\_Short\_Encapsulation\_Pull\_Test.pdf](inputs/TP-07_RevC_Short_Encapsulation_Pull_Test.pdf) · PDF, 57 KB
- [X-series\_bench\_data.xlsx](inputs/X-series_bench_data.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [X-series\_pull\_test\_reduction\_Aug2026.xlsx](output/X-series_pull_test_reduction_Aug2026.xlsx) · Excel workbook, 243 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dwight,
>
> The pull test workbook is attached, and the pick for the pilot batch is **X-14**. It meets every requirement in PRS-26-03 in both rocks. X-17 fails R1 and R2 in the shale, so it can't be the one product R7 asks for.
>
> | | Limit | X-14 | X-17 |
> |---|---|---|---|
> | Mean grip vs. SR-200, limestone | at least 95% | 99.2% | over 116.5% |
> | Mean grip vs. SR-200, shale | at least 95% | 99.0% | **77.4%, fails** |
> | Lowest test, limestone (ton/in) | 1.00 | 1.332 | 1.551 |
> | Lowest test, shale (ton/in) | 0.60 | 0.702 | **0.526, fails** |
> | Cost saving vs. SR-200 | at least 5% | 7.1% | 14.2% |
>
> Both candidates pass on stiffness, gel time and cube strength.
>
> **Trial label for X-14**
>
> | Rock | Minimum anchorage | Cartridge length |
> |---|---|---|
> | Limestone | 13 in | 10 in |
> | Shale | 24 in | 18 in |
>
> These follow the PRS rule, which has no safety factor beyond using the lowest test.
>
> **Before Thursday**
> - **X-17 in shale:** Two of its five tests are under the limit, S-03 at 0.526 and S-10 at 0.597. S-10 rounds to 0.60, so I show grip factors to three decimals.
> - **Hard insertion:** Igor's log marks all five X-17 shale bolts as hard to push. Two stopped short of the back of the hole but are still valid under TP-07. The tests don't show the cause. X-17 gels slowest of the three, so early gel is unlikely.
> - **X-14 shale label:** It rests on one test, S-05, which was a close call on the stiffness cut-off. A dial reading 0.002 in lower would make the anchorage 22 in, with the same 18 in cartridge. I used the value as measured.
> - **L-03 (X-17, limestone):** This is the test that held at stop load. It counts as a minimum value, so the X-17 limestone mean is shown with a ">".
>
> **For Nicole**
> - **Anchor stiffness:** TP-07 4.7 doesn't say how to take the slope, so I used a straight line between the 800 and 1,800 psi readings. A least squares fit gives the same passes.
> - **Checks:** I recomputed all 30 valid tests separately and they match the workbook. I checked the file in LibreOffice, not Excel, so please look at the charts and the Summary print preview before Kathryn prints it.
> - **Reuse:** The steps for the next series are on the Notes sheet.
>
> The prepared by, checked by and date lines on the Summary are blank for you to fill in.
>
> Files are in /work/output:
> - X-series_pull_test_reduction_Aug2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 30 valid tests from the raw logs; every strength, average, pass or fail and label length matched. The pick is sound, the summary fits one page, and the formulas are live and reusable.
- **Nothing** (counts). I recalculated every test from the raw logs and the results, the X-14 pick and the label lengths all matched. The one-page summary, results table, charts and live calculations asked for are all there and ready to use.
- **Nothing**. I recalculated all 32 tests from the raw logs, and the strengths, averages, label lengths and choice of X-14 all match. The one-page summary, results table, charts and live formulas asked for are all there.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly picks X-14, and its pull test results and label lengths match a fresh calculation from the field logs. It has the one-page summary, full results table, separate rock charts and live formulas that were asked for. No mistakes were found.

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
| What it does best | Every grip factor, stiffness and label length matched my independent recalculation, and the one-page summary gives a clear, correctly supported pick of X-14. | Every test is reduced correctly with live formulas, leading to a clear, right pick of X-14 on a one-page summary. | Every grip factor, stiffness and label length follows the test procedure exactly, and leads to a clear, correct pick on one printable page. |
| What holds it back | Some summary wording and chart captions are typed text that must be rewritten for the next series, and the wide results table prints very small. | Individual curves are not labelled by test, and some summary and caption text must be retyped for the next series. | Some summary text must be retyped for the next series, and same-colour curves do not identify individual tests. |
| Why this grade | It picks the right resin, follows the test procedure exactly and catches the 0.597 near-miss that rounding would hide. Formulas stay live, with checks and reuse instructions that most engineers would not include. | I recalculated all 30 valid tests and every result matched. The pick and label lengths are right, the summary prints on one page, and the workbook includes checks and reuse notes most engineers would not add. | I recalculated all 30 valid tests from the raw logs and the results matched. The pick and label lengths are right, formulas are live, voids are handled properly, and the checker gets unusually useful notes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 30 valid tests from the raw logs and every result matched, as did the averages, label lengths and choice of X-14. The one-page summary, results table, charts and live formulas are all there.
- **Nothing** (counts). I recalculated all 30 valid tests from the raw logs and they match. The X-14 pick, label lengths and pass/fail results are right, the formulas are live, and the summary fits one page.
- **Nothing**. I recalculated all 30 valid tests from the raw logs and they match. The pick of X-14 and its label lengths follow the company's rules. The summary fits one page, the charts are clear, and the formulas are live.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly picks X-14, and its test results, pass/fail table and label lengths all match an independent recalculation from the field logs. Formulas are live, void tests are listed but excluded, and the summary fits one page. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | Every test is reduced correctly with live formulas, leading to a clear, well-supported pick of X-14 on a one-page summary. | Every grip factor, average and label length is right, the formulas are live, and the one-page summary gives a clear, defensible pick. | Every test is reduced correctly with live formulas, leading to a clear one-page pick of X-14 with correct trial label lengths. |
| What holds it back | Curves for five tests per resin overlap heavily and are not labelled by test, and the charts were never checked in Excel itself. | Curves for the same resin share one colour without test labels, and the formula-heavy reduction sheets take Nicole some effort to trace. | Same-resin curves cannot be told apart on the charts, and the file was never opened in Excel before sending. |
| Why this grade | The pick, grip figures and label lengths agree with the logs and the test procedure. It catches the near-miss that rounding would hide, flags the one borderline test, and gives the checker a reusable workbook with built-in checks. | My own recalculation of all 30 valid tests matched the workbook. It picks the right resin, handles the awkward tests correctly, flags the close calls honestly, and can be printed and reused as asked. | The pick is right and well supported, and the procedure's traps (stop-load test, voids, separate calibrations, slip criterion) are handled correctly. The summary prints on one page, and the checker gets live formulas, checks and reuse steps few would supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all 30 valid tests independently in Python from the original logs, to TP-07 Rev C: bond length, free length, stretch, tangent stiffness, bond strength, grip factor and stiffness. All match the workbook.
- Compared every install log and pull reading cell with the input files: no differences. Calibration equations, pull set by site and bench data also agree.
- Recalculated PRS R1 to R7 for both candidates. X-14 passes all. X-17 fails R1 in shale (77.4%) and R2 in shale (0.526). The pick of X-14 is right.
- Recalculated the trial label lengths with the mean hole diameter over all valid tests in each rock. Limestone 13 in and 10 in, shale 24 in and 18 in: correct.
- Checked void and special cases. L-06 and S-11 are listed but left out of averages. L-03 is shown as >1.811 and kept in the average. The L-14 reading-resolution step is handled correctly.
- Checked the S-05 sensitivity claim: 0.002 in less gives a step of about 61.6 ton/in, a grip factor of 0.761 and 22 in anchorage, with the same 18 in cartridge. True.
- Tested reuse in LibreOffice: added a 17th limestone test, set an over-limit gap, changed the shale pull set and swapped the candidate names. Results, pick, labels and checks all updated correctly.
- Viewed the Summary, Results and chart pages. The Summary prints on one page. Limestone and shale are on separate charts with the three resins distinguishable, and the plotted points match the reductions.
- Checked the figures and statements in the message and the Notes sheet against the logs, bench data and TP-07: no errors found.

Inspector 2:

- Recomputed all 30 valid tests from Igor's logs in separate code (calibration, bond length, stretch, tangent stiffness, bond strength, grip factor, 800-1,800 psi stiffness): bond strengths, grip factors and stiffnesses match the workbook
- Means, minimums and shares of SR-200: X-14 is 99.2% in limestone and 99.0% in shale, X-17 is 116.5% and 77.4%; R1 to R3 results match
- R4 to R6 checked against the bench file: gel times, cube strengths, and cost savings of 7.1% and 14.2% are correct
- Trial label: 13 in anchorage / 10 in cartridge in limestone and 24 in / 18 in in shale, using the mean hole diameter over all 15 valid tests per rock; matches
- Void and limit rules: L-06 and S-11 are listed and excluded, gaps and set-to-pull times are within TP-07, and L-03 is shown as a '>' value and kept in the mean
- S-05 sensitivity claim: dropping the 2,600 psi dial reading by 0.002 in and recalculating gave 0.761 ton/in, 22 in anchorage and 18 in cartridge, as stated
- Log and readings sheets compared cell by cell with the inputs: no differences; calibration slopes, intercepts and certificate numbers match the PDF
- All 40 reduction blocks use the same live formulas; no error values found
- Reuse test: removed one test, changed one reading and recalculated in LibreOffice; results updated and the Checks sheet flagged the short test count
- Charts: limestone and shale are separate, series point to the right ranges, the three resins are distinguishable, and captions match the data
- Summary prints on one page with both candidates against every requirement, the pick and the label lengths
- Message and Notes statements (hard insertion, short bolts, gel order, filler content, L-14 'rigid' step, alternate-method checks) agree with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pick X-14. It meets R1 to R7. X-17 fails R1 and R2 in shale and so also fails R7 (one product for both rocks), although it is strongest in limestone and cheapest.
   - The work **agrees**
2. Mean grip factor, limestone (n=5 each, TP-07 4.5 stiffness criterion, set A calibration 7.14 x psi - 110): SR-200 1.44, X-14 1.43 (99% of control), X-17 1.68 ton/in (116%, includes one minimum value).
   - The work **agrees**
3. Mean grip factor, shale (n=5 each, set B calibration 7.06 x psi - 85): SR-200 0.795, X-14 0.787 (99% of control), X-17 0.615 ton/in (77%, below the 95% limit).
   - The work **agrees**
4. Lowest single grip factors: X-14 is 1.33 in limestone (L-09) and 0.70 in shale (S-05), both pass. X-17 is 1.55 in limestone (L-14, pass) and 0.53 in shale (S-03, below 0.60; S-10 is also just below at 0.597).
   - The work **agrees**
5. L-03 (X-17) reached the 4,200 psi stop load (14.94 tons) without slip over 8.25 in, so it is shown as >1.81 and kept in the mean. L-06 and S-11 are void, listed but left out of averages; L-06R and S-11R replace them.
   - The work **agrees**
6. Mean anchor stiffness (800 to 1,800 psi, stretch-corrected), ton/in: limestone SR-200 212, X-14 214, X-17 225; shale SR-200 143, X-14 163, X-17 126. All pass the 100 minimum.
   - The work **agrees**
7. Bench items: gel at 55 F X-14 16.4 s, X-17 18.5 s (limit 12 to 20 s); cube mean about 13,180 and 14,080 psi, lowest 12,760 and 13,740; material cost \$0.2490 and \$0.2299 per ft against \$0.2679, which is 7.1% and 14.2% lower. Both candidates pass R4 to R6.
   - The work **agrees**
8. Trial label for X-14: limestone anchorage 16.5/1.332 = 12.4, rounded up to 13 in, cartridge 8.7 rounded up to 10 in (mean hole 1.029 in); shale anchorage 16.5/0.702 = 23.5, rounded up to 24 in, cartridge 17.5 rounded up to 18 in (mean hole 1.051 in).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
