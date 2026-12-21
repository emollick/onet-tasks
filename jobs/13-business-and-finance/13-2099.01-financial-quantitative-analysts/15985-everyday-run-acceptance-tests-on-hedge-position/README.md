# Run acceptance tests on hedge position software

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15985

> **O\*NET task:** Collaborate in the development or testing of new analytical software to ensure compliance with user requirements, specifications, or scope.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a release candidate of mortgage hedging software against its approved requirements, log the defects, and recommend whether it should be accepted. |
|:---|:---|
| Employer (invented) | Cuyamaca Home Lending, San Diego, CA |
| To hand over | Completed acceptance test workbook (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Samantha Castillo <samantha.castillo@cuyamacahomelending.com>  
> **To:** Liam Shaw <liam.shaw@cuyamacahomelending.com>  
> **Cc:** Danielle Cooper; Raymond Howell  
> **Date:** Monday, March 9, 2026, 8:42 AM  
> **Subject:** HPE Release 1.0: UAT Cycle 2 on RC2
>
> Liam,
>
> Tariq's team has delivered the second release candidate of the Hedge Position Engine and completed the UAT runs on the frozen February 27 test pack. Please carry out the Cycle 2 acceptance testing against the approved requirements (FRS v1.3).
>
> Danielle has set up the UAT workbook with 34 test cases. Please return it completed as a single Excel file (.xlsx), including:
>
> - expected result, RC2 actual result and status for every case
> - the Cycle 1 defects retested, and any new defects logged in enough detail for Tariq's developers to reproduce and fix them
> - the Summary tab, with your recommendation on whether RC2 should be accepted
> - your expected-value calculations, added as tabs at the back of the workbook, so that Christopher Rice in Model Risk can follow them
>
> The Read Me tab sets out the testing rules, severity definitions and exit criteria. Please leave the other sign-off lines blank.
>
> I would be grateful to have the workbook by noon on Thursday, March 12. Raymond, Tariq and I will use it at Friday's release meeting to decide whether the hedge desk moves off HedgeBook at month end.
>
> Attached:
>
> - HPE_FRS_v1.3.docx
> - HPE_UAT_workbook_RC2.xlsx
> - HPE_RC2_release_notes.txt
> - HPE_RC2_output_20260227.xlsx
> - UAT_pipeline_20260227.csv
> - UAT_tba_trades_20260227.csv
> - UAT_market_params_20260227.xlsx
>
> Thank you,
>
> Samantha Castillo  
> Director, Capital Markets Analytics  
> Cuyamaca Home Lending, San Diego

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HPE\_FRS\_v1.3.docx](inputs/HPE_FRS_v1.3.docx) · Word document, 42 KB
- [HPE\_RC2\_output\_20260227.xlsx](inputs/HPE_RC2_output_20260227.xlsx) · Excel workbook, 48 KB
- [HPE\_RC2\_release\_notes.txt](inputs/HPE_RC2_release_notes.txt) · text, 2 KB
- [HPE\_UAT\_workbook\_RC2.xlsx](inputs/HPE_UAT_workbook_RC2.xlsx) · Excel workbook, 18 KB
- [UAT\_market\_params\_20260227.xlsx](inputs/UAT_market_params_20260227.xlsx) · Excel workbook, 13 KB
- [UAT\_pipeline\_20260227.csv](inputs/UAT_pipeline_20260227.csv) · CSV table, 29 KB
- [UAT\_tba\_trades\_20260227.csv](inputs/UAT_tba_trades_20260227.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HPE\_UAT\_workbook\_RC2\_completed.xlsx](output/HPE_UAT_workbook_RC2_completed.xlsx) · Excel workbook, 442 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Samantha,
>
> The completed Cycle 2 workbook is attached. **I recommend returning RC2 for RC3, and keeping the hedge desk on HedgeBook until RC3 has passed a full retest.** All 34 cases were run: 17 passed and 17 failed. Exit criteria 2, 3 and 4 are not met.
>
> These are the main figures on the February 27 test pack:
>
> | | Correct | RC2 |
> |---|---|---|
> | UMBS15 limit | 105.2%, BREACH | 96.6%, WARNING |
> | Total limit | 85.3%, WARNING | 74.5%, OK |
> | Total net DV01 | \$4,693 | \$4,096 |
> | Total coverage | 85.8% | 54.5% |
> | Net result at -50 bp | -\$15,877 | +\$161,770 |
> | Net result at +50 bp | -\$524,106 | -\$247,841 |
>
> **Open defects, Sev 2**
> - **D002 (reopened):** Par and DV01 on BUY trades are fixed, but mark-to-market still has the wrong sign.
> - **D005:** Locks expiring on the as-of date are dropped from the position. This is what hides the UMBS15 breach.
> - **D007:** CONV15 loans behave as if they use the CONV30 spread. All 34 in RC2's loan detail have the wrong excess, and 11 have the wrong coupon.
> - **D008:** Total coverage is a simple average of the rows.
> - **D009:** Pull-through is not reworked in the rate shocks.
>
> **Open defects, Sev 3**
> - **D006:** The wrong reason code is reported when a loan meets more than one exception condition.
> - **D010:** The parameter set version is missing from the run log.
>
> The other three Cycle 1 defects (D001, D003 and D004) passed retest and are closed. Together, the logged defects account for RC2's position, limit and scenario errors to within about \$1. I inferred the causes from the output, as I have not seen the code.
>
> **Before Friday**
> - **The UMBS15 breach is on test data, not the live book.** The pack includes 20 artificial QA loans; without them UMBS15 is at 89.7%.
> - **Four rules could not be tested because the pack has no case for them.** They are a blank loan amount, a note rate outside the duration table, a trade settling on the as-of date, and daylight-time stamps. I suggest Danielle adds these for RC3.
> - **Please check the dates.** I dated the tests, new defects and Liam Shaw's sign-off line March 9, 2026. Change them if testing should show a later day. The other sign-off lines are blank.
>
> Christopher should start at the Calc_Guide tab. The expected values are live formulas, and they reproduce the worked example in FRS Appendix A. I also added a key-figures table and RC3 notes below the sign-off block on the Summary tab.
>
> Files are in output/:
> - HPE_UAT_workbook_RC2_completed.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 34 tests are completed, the main expected figures match my own recalculation, faults are logged so developers can reproduce them, and the advice to reject this version is well supported. Other sign-offs are left blank as asked.
- **Nothing** (counts). All 34 tests are completed, and the expected totals I recalculated independently matched. Faults are logged clearly enough for developers to fix, and the recommendation to send the software back follows from the agreed rules.
- **Nothing**. All 34 tests are completed, old faults retested, new ones logged with examples developers can repeat, and the advice to reject the build is clear. My spot checks matched, and the logged faults explain the software's wrong figures.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is complete and can be relied on. An independent recalculation matched its expected figures, its 17 failed cases and its logged defects. It rightly recommends sending the build back, and its calculations are easy to follow. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every expected value is rebuilt with live formulas, and each gap in the software's figures is traced to a specific logged defect with almost nothing unexplained. | It traces every wrong RC2 figure to a specific logged defect, using live formulas that Model Risk can follow loan by loan. | Every expected value is recalculated with live formulas, and each wrong RC2 figure is traced to specific defects with almost nothing left unexplained. |
| What holds it back | Some test-case and defect cells are packed with long lists of figures, which makes those tabs slow to scan. | Some test and defect cells are long and dense, so release-meeting readers must lean on the Summary tab. | Test case cells are dense with text and figures, so a busy release meeting must lean on the Summary tab. |
| Why this grade | All 34 tests are completed correctly, the half-fixed old defect is caught and reopened, and six new faults are clearly separated. The rejection advice is well supported, and Model Risk can follow every calculation. | All 34 tests are completed with no material error found. It catches the half-fixed old defect and the hidden limit breach, gives developers reproducible detail, and makes a clear, well-supported recommendation to reject the release. | All 34 cases are completed and my own recalculation matched its loan-side figures. It finds six new defects, catches a half-fixed old one, exposes a hidden limit breach and clearly recommends returning the build. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 34 tests are completed, and recalculating the position, limits and scenarios from the source files gave the same results. The defects are reproducible and the recommendation is sound. The one slip is a few hundredths of a percent.
- **Nothing** (counts). All 34 tests are completed, the faults are traced clearly enough for developers, and the correct figures reconcile to the system's output. The one wrong side figure is off by hundredths of a percent and changes no decision.
- **Nothing**. I recalculated the main position, limit and scenario figures from the source files and they match. All cases, defects and the recommendation are complete. The one known slip, in a side table, changes no status or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A side table showing limit use if only the lock-expiry defect were fixed values one 15-year loan as if the spread defect were fixed too. It shows 104.56% and 85.23%; the right figures are 104.53% and 85.22%. No limit status changes. *(fact or figure)*

The verdict: The workbook is reliable: all 34 tests are completed, every defect is found and explained, and the advice to return the build is sound. The only error is a tiny one in a supporting what-if table, and it changes no conclusion.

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
| What it does best | It finds every engine fault, gives developers exact records to reproduce each one, and proves the logged defects explain the wrong figures to about a dollar. | It finds every planted fault, separates overlapping causes, and proves the logged defects explain the engine's wrong figures to about a dollar. | Every reporting error is traced to a specific logged defect, with live formulas that reconcile to the release candidate's figures within about a dollar. |
| What holds it back | A side table on fixing only the lock-expiry defect is off by a few hundredths of a percent, and some test cells are dense. | Test Cases and Defect Log cells are dense with text, and one side table on single-fix limit use is very slightly off. | Test and defect cells are dense with small text, and one side table slightly misstates limit use if only the lock-expiry defect were fixed. |
| Why this grade | All 34 tests are completed correctly, the half-fixed old defect is caught and reopened, and the recommendation is clear. Live formulas let Model Risk trace every figure. Few professionals would also reconcile each error to its cause. | All 34 tests are completed correctly with live, traceable calculations. Defects are clear enough for developers to fix, the hidden limit breach is caught, and the recommendation is firm. Most professionals would miss or blur something here. | All 34 tests are completed correctly, the hidden faults are found and explained so developers can fix them, and the advice to reject is clear and well supported. The one slip changes no conclusion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the FRS v1.3 engine in Python from the pipeline, trade and parameter files: 258 loans in position, 84 exceptions (E01 18, E02 8, E03 34, E04 3, E05 21). Matches the workbook.
- Compared all 254 RC2 Loan\_Detail loans field by field: only the 34 CONV15 loans differ (11 wrong coupon, 34 wrong excess, price, DV01 and TBA equivalent). Matches TC-06 to TC-17.
- Recomputed the trades: 50 open, 5 settled, signed par -75,000,000, MTM -137,929.69, and the 5 open BUY trades have the wrong MTM sign. Matches TC-18 to TC-20 and the reopening of D002.
- Recomputed position rows, coverage (0.8580), month ladder and limits (UMBS15 105.2% BREACH, TOTAL 85.3% WARNING). All match.
- Recomputed the four rate shocks for locked, closed, hedges and net. All match, including -15,877 at -50 bp and -524,106 at +50 bp.
- Tested root causes: a CONV15 spread of 0.625 plus fixed pull-through on RC2's loans reproduces RC2's locked pipeline to within \$1, and the average of the 12 row coverages gives 0.5447.
- Checked reason-code precedence: the same 9 multi-condition records, with RC2 reporting the highest code on each. Matches D006.
- Checked supporting counts: 41 CONV30 and 23 FHA/VA exact half points, 9 deliveries on the settlement date, 15 locks expiring 26 or 27 Feb, 38 of 47 VA30 loans eligible. All correct.
- Checked the statement that the pack has no blank loan amount, no note rate outside the end nodes and no same-day settlement. It is true.
- Recomputed UMBS15 without the 20 QA loans: 89.7%, as stated.
- Checked the run log: PARAMETER\_SET\_VERSION is absent, the volume run took 3 min 41 s, and PST is correct for 5 March 2026.
- Recalculated the workbook (about 22,300 formulas) in LibreOffice: no errors and no changed values.
- Compared with the template: all original text is kept, only the Cycle 1 defect statuses changed, all 34 cases are filled in, and the other sign-off dates are blank.
- Counted statuses and defects: 17 Pass, 17 Fail, 5 open Sev 2, 2 open Sev 3. Exit criteria and recommendation are consistent with these.
- Viewed the first Test Cases page, the Defect Log and the Summary at high resolution: readable, with no cut-off text.

Inspector 2:

- Rebuilt FR-01 to FR-18 in a separate Python script from the pipeline, trade and parameter files. All 258 loans, the trades and every report total match the Calc\_ tabs.
- Compared RC2 Loan\_Detail, Exceptions, Trade\_Detail, ladder, limits and scenarios with my own values. The 34 Pass/Fail results (17 pass, 17 fail) are all correct.
- Exceptions: expected 18/8/34/3/21, RC2 14/11/35/4/24, with 9 multi-condition records and 4 locks expiring on the as-of date. All as reported.
- D007: using MIN\_SPREAD 0.625 for CONV15 reproduces RC2 on all 34 loans, with 11 coupons wrong. Confirmed.
- D008: the simple average of the 12 coverage rows is 0.5447, and FR-15 on RC2's own totals gives 0.8765. Confirmed.
- D009: holding pull-through fixed on RC2's own loans reproduces all four LOCKED\_PIPELINE figures. Confirmed.
- D002 retest: MTM sign is reversed on the 5 open BUY trades, while par and DV01 are right. Reopening the defect is correct.
- Headline figures: UMBS15 105.2%, TOTAL 85.3%, net DV01 4,693, coverage 85.8%, -50 bp -15,877, +50 bp -524,106, and 89.7% without the QA loans. All confirmed.
- Run log, run time (3 min 41 s) and time zone checked against NF-01 to NF-03. Correct.
- Coverage gaps claimed (blank LOAN\_AMT, note rate outside nodes, same-day settlement, PDT) are true of the pack.
- Recalculated the workbook in LibreOffice: no changed values and no error cells. Template text is intact and the other sign-off dates are blank.
- Viewed the Test Cases and Defect Log pages at higher resolution. No text is cut off or overlapping.
- Cmp\_RootCause table 4: the 'only D005 fixed' column is very slightly off. The statuses are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: 34 cases run, 17 pass and 17 fail (50%). Fails are TC-03, 04, 05, 08, 14, 16, 17, 20, 21, 23, 25, 26, 27, 28, 29, 31, 32. Exit criteria 2, 3 and 4 are not met, so the recommendation is to return the build for RC3. Open defects: five Sev 2 (one of them reopened) and two Sev 3.
   - The work **agrees**
2. Lock expiry boundary (FR-02, Sev 2): the four LOCKED loans expiring on 27 Feb 2026 (990001 to 990004, \$1,770,750) are wrongly sent to Exceptions as E02. Loan\_Detail has 254 loans; 258 are expected. Expected exceptions are 84: E01 18, E02 8, E03 34, E04 3, E05 21. RC2 shows 88: 14, 11, 35, 4, 24.
   - The work **agrees**
3. CONV15 spread (FR-05, Sev 2): the engine uses 0.625 (the CONV30 value) and not 0.500 for CONV15. EXCESS and price are wrong on all 34 CONV15 loans in Loan\_Detail, and 11 map one coupon too low (for example 990018: 4.5, should be 5.0). It carries into DV01, TBA equivalent, position, ladder, limits and scenarios.
   - The work **agrees**
4. Scenario pull-through (FR-18, Sev 2): locked pipeline results hold pull-through at its base-case level under each shock. Expected net for -50/-25/+25/+50 bp is about -\$15,877 / +\$50,681 / -\$190,440 / -\$524,106; RC2 shows +\$161,770 / +\$91,644 / -\$113,161 / -\$247,841. TBA hedge results are correct.
   - The work **agrees**
5. Total coverage (FR-15, Sev 2): RC2 shows 54.5%, the simple average of the row ratios. Expected is 85.8% (\$75,000,000 / \$87,415,144); even on RC2's own totals it would be 87.7%.
   - The work **agrees**
6. Cycle 1 retests: HPE-D001, D003 and D004 pass and close. HPE-D002 fails and is reopened: signed par and DV01 are right on BUY trades but MTM still has the wrong sign on all five open BUYs (T26-08962, 08989, 08992, 08997, 08998). Total MTM should be -\$137,929.69; RC2 shows -\$144,023.42.
   - The work **agrees**
7. Limit status (FR-17), as a result of the first two defects: UMBS15 net DV01 should be \$894.36, 105.2% of limit, BREACH (RC2: \$821.18, WARNING). Total should be \$4,693.06, 85.3%, WARNING (RC2: \$4,096.10, OK). UMBS30 stays OK and GN2\_30 stays WARNING.
   - The work **agrees**
8. Two Sev 3 defects: all nine exception records that meet more than one condition carry the highest code and not the lowest (FR-03; for example 990006 shows E03, should be E01), and the run log does not record PARAMETER\_SET\_VERSION (NF-01; should be UAT-20260227-P04). With the known defects reproduced, no unexplained difference is left in the position or scenario reports.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
