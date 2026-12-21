# Check railroad control survey against specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › everyday assignment for O\*NET task 16299

> **O\*NET task:** Analyze control or survey data to ensure adherence to project specifications or land survey standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a consultant's GNSS and leveling control survey against the railroad's Class B specification and clear or hold each of 16 monuments. |
|:---|:---|
| Employer (invented) | Piedmont & Gulf Railway Company, Engineering Surveys, Macon, GA |
| To hand over | Excel workbook with compliance record, monument status and supporting calculations |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order ES-26-0871**  
> **Queue:** Engineering Surveys, Macon  
> **Opened:** Wed 08/12/2026 10:52 AM  
> **Requested by:** Leticia Weaver, Manager Engineering Surveys (l.weaver@pgrailway.com)  
> **Project:** Walden-Byron Second Main Track, AFE 26-40713  
> **Needed by:** Fri 08/14/2026, end of day  
> **Subject:** Compliance check, Flint River control submittal (Task Order 14)
>
> Between meetings so this is quick. Flint River's control for Walden-Byron is in and nobody has checked it against our spec yet. Dylan Hunter's track design crew wants to start on it Monday, and I won't let them touch a monument we haven't cleared.
>
> Please run the ES-07 compliance check, 5.2 through 5.8, Class B per the task order, and fill out the record the way 5.10 says. Work from their data file, not from what the report says about it.
>
> I need one Excel workbook (.xlsx) with:
>
> - the compliance record, clause by clause
> - horizontal and vertical status for all 16 monuments, with the reason for every HOLD. Dylan gets this page, so it has to make sense without the rest
> - the calcs behind it: occupations, repeat vectors, loops, accuracies, level sections, check marks. Floyd Mason has to be able to trace any number if Flint River argues, so keep the formulas live where you can
>
> Barbara Torres already did the 5.9 completeness check and the package is all there. RINEX, raw level files and monument sheets are on the share. You don't need them, and don't reprocess or readjust anything.
>
> No memo needed. I'll write to Luz Mensah at Flint River myself once I see what's on hold.
>
> Attached:
>
> - ES-07_Sec5_Project_Control_Rev6.pdf
> - Task_Order_14_Walden-Byron.docx
> - FRG_26-118-R1_Control_Survey_Report.pdf
> - FRG_26-118_control_data.xlsx
> - published_control.csv (our NGS pull, 05/28/2026)
>
> Thanks, LW

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-07\_Sec5\_Project\_Control\_Rev6.pdf](inputs/ES-07_Sec5_Project_Control_Rev6.pdf) · PDF, 9 KB
- [FRG\_26-118-R1\_Control\_Survey\_Report.pdf](inputs/FRG_26-118-R1_Control_Survey_Report.pdf) · PDF, 208 KB
- [FRG\_26-118\_control\_data.xlsx](inputs/FRG_26-118_control_data.xlsx) · Excel workbook, 30 KB
- [Task\_Order\_14\_Walden-Byron.docx](inputs/Task_Order_14_Walden-Byron.docx) · Word document, 37 KB
- [published\_control.csv](inputs/published_control.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ES-26-0871\_Walden-Byron\_Control\_Compliance\_Check.xlsx](output/ES-26-0871_Walden-Byron_Control_Compliance_Check.xlsx) · Excel workbook, 163 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leticia, the ES-07 compliance check is done in one workbook. Five of the 16 monuments have a HOLD: three horizontal and two vertical. The other 11 are ACCEPT for both.
>
> | Monument | Horizontal | Vertical | Reason for HOLD |
> |---|---|---|---|
> | FV-4A | HOLD | ACCEPT | The two FV-4A to FV-4B vectors differ by 17.2 mm, limit 10.4 (5.5.1). Local accuracy is 0.042 ft, limit 0.025 (5.6.4). |
> | FV-4B | HOLD | ACCEPT | Same two failures as FV-4A. Only one occupation counts because the other has 58 min of data, minimum 90 (5.4.2, 5.4.6). Network accuracy is 0.041 ft, limit 0.035 (5.6.3). |
> | FV-5B, FV-6A | ACCEPT | HOLD | Forward and backward level runs between them differ by 14.3 mm, limit 10.5 (5.7.2). |
> | FV-6B | HOLD | ACCEPT | Its two occupations started 2 h 14 min apart by time of day, minimum 3 h (5.4.6). |
>
> No whole-network test failed.
>
> **For Dylan's Monday start**
> - Pairs 1, 2, 3, 7 and 8 are fully cleared.
> - Between FV-3B (S-202.066) and FV-7A (S-207.020), about 5 miles, only FV-5A is cleared for both.
> - Re-running the failed level section could move accepted elevations by up to about 0.013 ft. A GNSS readjustment could shift accepted positions too; I did not estimate that.
>
> **For your letter to Luz**
> - **FV-6B:** The report says session S10 was added partly to fix FV-6A's late S05 start. FV-6B had the same late start and was not re-observed.
> - **FV-7 pair:** The monuments are 743 ft apart, minimum 800 (5.3.2). This does not change their status, but you will need to decide whether to accept the spacing.
> - **FV-2A and FV-7A:** Each has one rejected occupation, for antenna height and PDOP. Each still has two good ones, so no HOLD.
>
> **Taken from the report**
> - The data file does not have the chi-square sums, the equipment check dates, the static dual-frequency statement, or which control was held.
> - I recomputed the constrained chi-square sum from their vectors and got 121.35 against their 121.31.
> - The minimally constrained figure can't be checked without a readjustment, so I took it as reported.
>
> The formulas are live and trace back to unaltered copies of Flint River's tabs. "Checked by" and the date on the record are blank for you to fill in.
>
> Files are in /work/output:
> - ES-26-0871_Walden-Byron_Control_Compliance_Check.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every hold and clearance matches the contractor's data and the company spec, and the calculations can be traced. The two confirmed slips are wording in the record; neither changes any monument's status or who gets told what.
- **Nothing** (the middle answer). Every hold and clearance I rechecked against the contractor's data is right, and the reasons are clear. The two confirmed slips, an overstated source and an unlisted tie, change no monument's status.
- **Nothing**. Every hold and clearance matches the spec and the contractor's data, and the formulas trace. The two slips, a source overstated on a passing check and an unlisted tie, change no monument's status.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the 5.4.1 entry to say the report states only static GNSS, mark dual-frequency as needing Flint River's confirmation instead of met, and adjust the summary count.
- **12 minutes** (counts). Reword the 5.4.1 entry and its source note to say dual-frequency is not stated, mark it for Flint River to confirm, and update the summary count of checks met.
- **15 minutes**. In the 5.4.1 row, replace the pass with "dual-frequency not stated, Flint River to confirm", then correct the matching source note and the summary count of checks met.

**Confirmed mistakes**

Mistakes that matter:

1. The record passes the observation-method clause (5.4.1) by saying Flint River's report states dual-frequency observation. The report says only "static GNSS". The record should have said dual-frequency is not stated and needs confirming. *(fact or figure)*

Slips that would do no harm:

1. The record says the largest sight imbalance at a leveling setup, 4.6 m, occurred only on run L18. Run L03 (FV-1A to FV-1B) has the same value and should be listed too. Both are well inside the 10 m limit. *(missing)*

The verdict: The workbook gives the right accept or hold status for all 16 monuments, with clear reasons and traceable live calculations. Its one notable fault is crediting the surveyor's report with a dual-frequency statement it never makes; one tied leveling location is also left out.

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
| What it does best | Every ACCEPT and HOLD call is right, in plain words for track design, and backed by live formulas traceable to Flint River's own data. | Every monument status is right, with plain reasons for each HOLD, and live formulas trace each figure back to the contractor's unaltered data. | Every monument status is right, with plain reasons for each hold and live formulas tracing back to the contractor's own data. |
| What holds it back | It credits Flint River's report with stating dual-frequency observation, which the report never says, so one clause is passed on a misquoted source. | It says the contractor's report states dual-frequency observation when it says only static GNSS, so one clause is passed on evidence that isn't there. | It passes the observation-method clause by crediting the report with saying "dual-frequency", which the report never states. |
| Why this grade | All 16 monument decisions are correct and every failure is found and explained. The calculations can be traced and go further than most checkers would. The one misquoted source needs a quick correction but changes no decision. | All holds and clearances are correct, the status page stands alone, and the calculations recheck the contractor's work unusually thoroughly. One wrongly attributed statement needs correcting, but it changes no monument's status. | All five holds are correct and clearly explained, and the calculations are independently rebuilt and traceable. One clause cites a statement the report does not make, which needs a quick correction but changes no monument's status. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every hold and clearance I rechecked against the survey data and the company's rules is right. The one loose figure is an optional side note about possible small elevation changes; the workbook states its assumption, and no monument's status depends on it.
- **Nothing** (counts). All five holds and their reasons match my own recalculation from the survey firm's data, and the calculations trace. The one loose figure is a side estimate of quarter-inch size that changes no status or decision.
- **Nothing**. Every monument's status follows the spec and the surveyor's data, the HOLD reasons are clear, and the calculations trace. The understated elevation-shift figure is a side remark that changes no status or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says redoing the failed level section could move accepted elevations by at most about 0.013 ft. That holds only if one existing run is exactly right, which the message omits. An acceptable re-run could move FV-5A about 0.022 ft. *(reasoning or advice)*

The verdict: The compliance check is sound: all 16 monument statuses, the reasons for each hold and the supporting calculations match the survey data and the spec. The only flaw is a slightly overconfident limit in the message on how far accepted elevations might shift.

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
| What it does best | Every monument status is right, with a plain-language reason for each HOLD and live formulas tracing back to the consultant's own data. | Every hold is correct, explained in plain words for the designer, and traceable through live formulas to untouched copies of the contractor's data. | Every clause and all 16 monument statuses are right, with live formulas tracing each figure back to the consultant's own data. |
| What holds it back | The message understates how far re-running the failed level section could move accepted elevations, and leaves out the assumption behind its figure. | The message understates how far re-running the failed level section might move accepted elevations, because it omits the assumption behind its 0.013 ft figure. | The message understates how far re-running the failed level section could move accepted elevations, omitting the assumption behind its 0.013 ft figure. |
| Why this grade | It catches all the real failures, avoids false alarms, and gives the track designer a clear one-page status sheet. The calculations go deeper than most checkers would go, and the only slip is a side remark in the message. | It catches all the real failures, including one the contractor's report glossed over, and raises no false ones. The status page stands alone and the calculations can be traced. Its only slip is a side estimate in the message. | It finds all the failures, holds the right five monuments, and gives the design crew a page that stands alone. It recomputes more than most checkers would, and its one slip is a side remark in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 40 occupations (usable time, PDOP, antenna mm and feet checks, start separation): only S01-3, S04-2 and S07-1 do not count. FV-4B has 1 conforming occupation and FV-6B has 2 h 14 min separation. Matches the workbook.
- Recomputed all 17 repeat-vector pairs in the local horizon: only FV-4A to FV-4B fails, 17.16 mm against 10.45 mm. Matches.
- Re-summed all 13 loops from the vectors: largest component 0.0352 m (LP01), largest ratio 0.78 ppm (LP13), every mark in a loop. Matches.
- Recomputed the constrained weighted sum of squares (121.35) and the chi-square limits for 126 and 132 degrees of freedom. Matches.
- Recomputed network and local accuracy with the 5.6.3 formula: FV-4B 0.0406 ft and pair FV-4 0.0422 ft are the only failures. Matches.
- Recomputed the 17 level sections, the line closure and all 16 elevations: only section 11 fails (14.30 mm against 10.53 mm), and misclosure is 11.75 mm against 32.20 mm. Matches.
- Recomputed pair spacing, pair gaps, the CORS triangle, combined factors, check marks and GNSS-less-leveled elevations: only the FV-7 spacing (743 ft) fails. Matches.
- Derived the status of all 16 monuments from 5.10.3 to 5.10.5: same three horizontal and two vertical HOLDs as submitted.
- Compared the FRG tabs cell by cell with Flint River's data file, and the NGS tab with the CSV: no differences in the tabs copied.
- Recalculated the workbook in LibreOffice: no changed values and no error cells.
- Viewed the 14 page images: the status page and compliance record are readable, with nothing cut off.
- Checked the message's 0.013 ft re-leveling figure: it holds only if one of the two existing runs is exactly right.

Inspector 2:

- Recomputed all 40 occupations (usable time, PDOP, antenna start/end and feet check, start separation): S01-3, S04-2 and S07-1 do not count; FV-4B has one counting occupation; FV-6B separation is 2 h 14 min. The workbook agrees.
- Recomputed all 17 repeat-vector pairs in the local horizon: only V10/V20 (FV-4A to FV-4B) fails, 17.16 mm against 10.45 mm. The workbook agrees and no pair is missing.
- Re-summed all 13 loops from the vectors: largest component 0.0352 m (LP01), largest total 0.78 ppm (LP13), and every mark is in a loop. The workbook agrees.
- Recomputed the chi-square critical values and the constrained sum (121.35). My own least squares run gave 113.43 for the minimally constrained case, so the reported figure taken by the work is sound.
- Recomputed network and local accuracies: FV-4B 0.0406 ft and pair FV-4 0.0422 ft are the only failures. The workbook agrees.
- Recomputed level sections, line misclosure and adjusted elevations: only section 11 fails (14.30 mm against 10.53 mm); the line misses by 11.75 mm against a limit of 32.20 mm. The workbook agrees.
- Recomputed the check marks (0.028 and 0.047 ft), GNSS less leveled elevations (largest 0.059 ft at FV-4B), combined factors, pair spacing (FV-7 743.2 ft) and pair gaps (largest 1.299 mi). The workbook agrees.
- Compared Table 5-1 Class B limits and the 5.10.3 to 5.10.5 status rules with the workbook's limits and logic: correct, and all 16 horizontal and vertical statuses match mine.
- Compared the eight copied Flint River tabs cell by cell with the source file: no differences.
- Recalculated the whole workbook in LibreOffice: no changed values and no error cells. Changing test inputs moved the statuses as they should.
- Checked the message: HOLD table, the cleared pairs, the gap of about 5 miles, the 0.013 ft effect of section 11, the S10/FV-6B point and the report-sourced items all hold up.
- Looked at the page images of the status page, compliance record, status basis, limits and notes, and the coordinates, occupations and repeat vectors tabs: readable, with no cut-off reasons.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Monument status: horizontal HOLD for FV-4A, FV-4B and FV-6B; vertical HOLD for FV-5B and FV-6A; everything else ACCEPT. 11 of 16 monuments are clear in both components (1A, 1B, 2A, 2B, 3A, 3B, 5A, 7A, 7B, 8A, 8B).
   - The work **agrees**
2. Occupations (5.4.2 to 5.4.5): three do not conform: S01-3 FV-2A (ARP height 1.418 to 1.413 m, 5 mm against 2 mm), S04-2 FV-4B (58 min usable against 90), S07-1 FV-7A (PDOP 5.6 against 4.0). FV-2A and FV-7A still have two conforming occupations at least 3 h apart because of session S10. FV-4B has only one and fails.
   - The work **agrees**
3. Start-time separation (5.4.6): FV-6B starts at 19:15 and 17:01 UTC, 2 h 14 min apart against 3 h, and has no third occupation, so it fails. FV-6A passes through S10 (12:26). FV-4B also has no separation because only one occupation conforms.
   - The work **agrees**
4. Repeat vectors (5.5.1): 17 pairs. FV-4A to FV-4B (V10 and V20) differs 17.2 mm horizontally against 10.4 mm (10 mm + 1 ppm of 0.45 km); up is 9.9 mm against 20.4 and passes. All others pass. This puts FV-4A on hold as well as FV-4B.
   - The work **agrees**
5. Accuracy at 95% from the 1-sigma ellipses (5.6.3, 5.6.4): FV-4B network horizontal is 0.041 ft against 0.035 ft; next largest is FV-4A at 0.030 ft. Ellipsoid height worst is FV-4B at 0.050 ft against 0.060, passes. Local accuracy of pair FV-4 is 0.042 ft against 0.025 ft; all other pairs are about 0.015 to 0.017 ft.
   - The work **agrees**
6. Leveling: section 11, FV-5B to FV-6A, forward and backward differ 14.3 mm against 10.5 mm (8 mm x sqrt 1.732) and fails. Section 5 is closest to the limit of those passing, 9.4 against 10.3 mm. Line misclosure is +11.7 mm against 32.2 mm over 16.199 km, passes. Rejected run L11 is not tested.
   - The work **agrees**
7. Layout (5.3.2): FV-7A to FV-7B is 743 ft apart against the 800 ft minimum. Recorded against the pair, no effect on status. Largest gap between pairs is 6,859 ft (FV-7B to FV-8A) against 7,920 ft, passes.
   - The work **agrees**
8. Network-wide checks all pass: 13 loops, largest component 0.035 m (LP01) against 0.040 m and largest ratio 0.78 ppm (LP13) against 2; chi-square 113.43 on 126 df (bounds about 96.9 to 159) and 121.31 on 132 df (about 102 to 166); largest residual 2.63; check marks WALDEN 2 0.028 ft and POWERSVILLE 0.047 ft against 0.07; worst GNSS less leveled elevation 0.059 ft at FV-4B against 0.10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
