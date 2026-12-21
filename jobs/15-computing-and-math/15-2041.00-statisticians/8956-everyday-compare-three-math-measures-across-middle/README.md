# Compare three math measures across middle schools

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8956

> **O\*NET task:** Analyze and interpret statistical data to identify significant differences in relationships among sources of information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test whether a winter benchmark and course marks line up with state math scores the same way across nine schools and language groups, and report it to principals. |
|:---|:---|
| Employer (invented) | Mount Rubidoux Unified School District, Riverside, CA |
| To hand over | Word memo (2 to 3 pages, with charts) and Excel results workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **45 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 40 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Secondary Math Placement group: notes from Tues 9/15/26**  
> (typed up by Sharon Moreno, sorry for the fragments)
>
> There: Bernice Larson, Kevin Salazar, Richard Dunn, Donna Estrada, me. Paul Nelson sent regrets, and bagels.
>
> - State scores are in! So last year's seventh graders now have three pieces of information each: winter benchmark, Semester 1 mark, state math score.
> - Kevin: "a B at my school is not a B down the road." Donna says her grading survey backs him up. Richard wonders if a 500 on the benchmark means the same thing for English learners.
> - Bernice: before we argue about the Support rule, find out if any of that is true.
> - Other grades later. Parking lot is still a mess.
>
> **ACTION ITEM: you (Research and Evaluation), by Fri 9/25, for our 9/29 meeting**
>
> Compare the three and tell us where they line up differently and where they don't:
>
> 1. Does the benchmark line up with the state score the same way at all nine schools? And for English learners, reclassified and English-only kids?
> 2. Same two questions for the Semester 1 mark.
> 3. Which one is the closer match to the state score, overall and at each school? Is the gap real or just noise?
>
> Then the bottom line: can 500 and "B or better" each stand as one line for everybody? If not, where does it break, and by how much? (We'll decide what to do about the rule. We just need to know what's true.)
>
> Please send:
> - a Word memo to the group, 2 to 3 pages, with a chart or two. Mostly principals reading, so go easy on us.
> - an Excel workbook with the full results behind it. Minh Walsh will check it before it goes out.
>
> Joyce Powell already cleaned and matched the data, so you shouldn't have to. Attached: her file and its layout, your office's conventions, Donna's grading survey, and the Support placement rule.
>
> Thank you!! Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE-07\_analysis\_conventions.docx](inputs/RE-07_analysis_conventions.docx) · Word document, 38 KB
- [SM-12\_math8\_support\_placement.pdf](inputs/SM-12_math8_support_placement.pdf) · PDF, 3 KB
- [g7\_math\_sources\_2526.csv](inputs/g7_math_sources_2526.csv) · CSV table, 160 KB
- [g7\_math\_sources\_2526\_layout.xlsx](inputs/g7_math_sources_2526_layout.xlsx) · Excel workbook, 9 KB
- [math7\_grading\_practices\_2526.docx](inputs/math7_grading_practices_2526.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [math7\_three\_measures\_memo.docx](output/math7_three_measures_memo.docx) · Word document, 262 KB
- [math7\_three\_measures\_reproduce.py](output/math7_three_measures_reproduce.py) · Python code, 15 KB
- [math7\_three\_measures\_results.xlsx](output/math7_three_measures_results.xlsx) · Excel workbook, 49 KB

math7\_three\_measures\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="math7_three_measures_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="math7_three_measures_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sharon, the memo (3 pages, two charts) and the Excel workbook are ready. I also added a short script so Minh can rerun the numbers while checking.
>
> **Can each line stand for everybody?** All gaps are in state math points. Our office's working line for a gap that matters is 15 points.
>
> | | Nine schools | English learners | Reclassified |
> |---|---|---|---|
> | **500 on the benchmark** | Yes, nearly. The largest gaps from average are Prenda (+11) and Tequesquite (−12). Both are real but under 15. | No, 23 points lower | Yes |
> | **B or better** | No. Mockingbird Canyon is +39, Prenda +37, Magnolia Row −39 and Tequesquite −58. | No, 72 points lower, or 53 compared with students at the same school | No clear difference |
>
> **Which is the closer match to the state score?** The benchmark, overall (correlation 0.82 against 0.52 for the mark) and at all nine schools. The gap is well beyond noise.
>
> **Before the meeting:**
> - **Schools are named.** Our conventions allow that for principals and district staff. Please code them before anything goes to the Board or the public.
> - **Sycamore Canyon is borderline on the B.** It comes out at +22 one way and +13 to +17 other ways.
> - **The 23 points for English learners has limits.** Part of it could be ordinary test error, or the state test understating what these students know. The data can't separate those.
> - **Teachers are not in our files.** We couldn't account for students who share one, so the true uncertainty is somewhat wider than shown, mostly for marks.
> - **The grading survey shows a pattern, not a cause.** The two schools where tests count for 50% have the lowest results at a B, but the middle schools don't line up neatly.
>
> **Choices I made:**
> - I used the 3,230 students who have all three measures and left out 239.
> - "English-only" includes students who were already fluent when they enrolled, which is our standard practice.
> - I checked Joyce's file against its layout and found no problems.
> - I added one thing you didn't ask for. At the same mark, students with disabilities score 32 points lower. At the same benchmark score there is no clear difference.
> - The memo is dated September 25. It makes no recommendation about the rule.
>
> Files are in output/:
> - math7_three_measures_memo.docx
> - math7_three_measures_results.xlsx
> - math7_three_measures_reproduce.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 3 |
| Without it | 30 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question clearly, and the supplied script ran and matched the workbook figures I compared. The gaps are small: some missing ranges and cautions kept in the workbook. None changes what the group would conclude.
- **Nothing** (the middle answer). It answers every question clearly, and the main results I re-ran matched the workbook. The gaps are small: a few missing ranges and cautions, mostly covered in the workbook. None changes what the group would conclude.
- **Nothing**. It answers every question plainly, and the benchmark figures I re-ran match the workbook. The missing ranges and caveats are small, mostly covered in the workbook, and would not change what the group concludes.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - Rewrite the memo's test-error caveat to say about 9 of the 23 points could be error, leaving 14, if benchmark reliability were 0.90 (an assumption), and qualify the opening summary. (15 minutes)
  - Copy the 95% intervals already in the workbook into the memo text for the 20-point gap, the 19 and 73 endpoints, and each school gap at a B, then check page length. (12 minutes)
- **30 minutes** (counts)
  - Rewrite the test-error passage to say it could explain about 9 of the 23 points, leaving 14, if benchmark reliability were 0.90 (an assumption), and add a short caution to the opening summary. (15 minutes)
  - Copy the 95% ranges from the workbook into the memo text for the 20-point gap, the 19 and 73 school extremes, and each school's gap at a B, then check page length. (15 minutes)
- **40 minutes**
  - Rewrite the memo's test-error passage and qualify its headline: assuming 0.90 benchmark reliability, about 9 of the 23 points could be error, leaving 14, just under the 15-point line. (20 minutes)
  - Copy the 95% intervals from the workbook into the memo beside the 20-point gap, the 19 and 73 extremes and each school's B gap, noting the 19 could be zero. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says ordinary test error may make English learners look "a little lower" at 500. The office's own workbook shows it could explain about 9 of the 23 points, leaving 14, just under the 15-point working line. Readers should have been told. *(reasoning or advice)*
2. Office rules require a 95% interval with every difference. The memo gives none for the 20-point same-school English learner gap (14 to 26) or the 19-to-73 range, whose low end could be zero. School gaps at a B have only chart bars. *(missing)*

Slips that would do no harm:

1. The memo warns that Sycamore Canyon's result at a B depends on the method but not that Pachappa's does too. Pachappa students who actually earned a B averaged 17 points below the nine-school average, past the 15-point line, though this could be chance. *(missing)*
2. The memo reports Tequesquite as 12 points below average at 500 without saying the whole school took the benchmark in the last week of testing. School and test date cannot be separated there; only the workbook's notes say so. *(missing)*
3. The workbook says Sycamore Canyon's gap at a B is "13 to 17 in the checks", but its Checks tab shows 22. The 13 to 17 comes from other tables on the Semester 1 mark tab. *(wording)*

The verdict: The analysis is sound and reproducible, and it answers every question plainly: 500 holds across schools but not for English learners, and a B does not hold. The memo leaves out some cautions its own workbook gives, chiefly how much test error could shrink the English learner gap.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers the group's questions up front in plain points, with correct figures that a colleague can trace and rerun from the workbook and script. | Answers each question up front in plain points, with correct figures, two clear charts and a workbook another analyst can check line by line. | Answers every question up front in plain points principals can use, backed by two clear charts and a thorough workbook that can be checked. |
| What holds it back | The memo plays down how much of the 23-point English learner gap at 500 could be ordinary test error, though its own workbook estimates it. | It plays down that test error could explain about 9 of the 23-point English learner gap, which would put it just under the office's line. | The memo plays down how much of the English learner gap at 500 could be test error, though its own workbook estimates about 9 of 23 points. |
| Why this grade | The main figures matched when I reran them, and every question gets a clear answer principals can use. The understated test-error caution and a few missing intervals are real gaps, but they don't overturn the conclusions. | The main figures matched when I recomputed them from the data, and principals get direct answers with sizes. The English learner finding at 500 is stated too firmly and a few ranges are missing, but the conclusions are usable. | It gives correct, clear answers to all the questions, sized in points and fully documented. The English learner finding at 500 needed a stronger caution and a few ranges are missing, but the main conclusions hold. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question clearly with correct figures, and flags the main doubts. The missing ranges and the fuller test-error estimate are in the workbook, and none of the gaps would change what the group concludes.
- **Nothing** (the middle answer). Every question is answered clearly with correct figures, and the main gaps carry error ranges. The test-error caution is stated, with detail in the workbook. The remaining gaps are small and would not change what the group concludes.
- **Nothing**. It answers every question plainly, the figures are correct and the main cautions are stated. The gaps are small omissions of detail, mostly covered in the workbook, and would not change what the group concludes.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Say in the memo's summary, English learner section and cover note that, assuming 0.90 test reliability, error could explain about 9 of the 23 points, leaving 14, just under 15. (20 minutes)
  - Copy the 95% ranges already in the workbook into the memo beside the 20-point gap, the 19 and 73 extremes (noting the small groups), and each school's gap at a B. (20 minutes)
- **45 minutes** (counts)
  - State in the memo and cover message that plausible test error could explain about 9 of the 23 points, leaving about 14, and soften the English learner conclusion to match. (25 minutes)
  - Copy the 95% ranges from the workbook into the memo for the 20-point gap, the 19-to-73 spread (noting small groups) and each school's gap at a B. (20 minutes)
- **45 minutes**
  - Replace 'a little lower' with the workbook's what-if: at an assumed reliability of 0.90, about 9 of 23 points are test error, leaving 14; qualify the summary and cover message. (25 minutes)
  - Copy the 95% intervals already in the workbook into the memo for the same-school gap, the 19 and 73 extremes (noting small groups) and each school's gap at a B. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says test error makes English learners look only 'a little lower' at a 500 and gives no size. The author's own workbook shows it could explain about 9 of the 23 points, leaving 14, just under the office's 15-point line. *(reasoning or advice)*
2. Office rules require a 95% confidence interval with every difference. The memo gives none for the 20-point same-school English learner gap or the 19-to-73 range across schools, which rests on groups as small as 35. School gaps at a B have only unlabelled chart bars. *(missing)*

Slips that would do no harm:

1. The memo and message name only Sycamore Canyon as depending on the method used. The workbook says Pachappa does too: 8 points below average on the main method, but 17 below when only actual B students are compared. *(missing)*
2. The memo says predictions 'typically' miss by 57 points (benchmark) and 86 (mark), and the workbook says 'for a typical student'. Those figures are pulled up by large misses; the middle student's miss is 39 and 58. The benchmark still wins. *(wording)*
3. The workbook and script say the script prints every estimate in the workbook. It does not print the average scores and percent English learners by group, or the three missing-score counts, so the checker must work those out separately. The figures themselves are correct. *(does not work)*

The verdict: The analysis is sound and answers every question correctly in plain language, with a thorough workbook behind it. The memo plays down how much of the English learner gap at 500 could be test error, and leaves out some required confidence intervals.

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
| What it does best | It answers every question up front in plain state-test points, separating real gaps from noise, with a reproducible workbook behind it. | It answers every question up front in plain state-score points, backed by a traceable workbook that follows the office's statistical rules. | Answers every question up front in plain state-score points, with correct figures, a clear two-panel chart and a workbook a checker can rerun. |
| What holds it back | It tells principals test error might explain only a little of the 23-point English learner gap, though its own workbook suggests about 9 points. | The memo plays down how much test error could shrink the 23-point English learner gap, though its own workbook suggests perhaps 9 points. | The memo plays down how much of the 23-point English learner gap could be test error, though its own workbook puts it near nine points. |
| Why this grade | The main answers are correct, clear and usable at the meeting, with two good charts and a checkable workbook. It understates one caution and omits a few ranges, but most professionals would leave larger gaps. | Principals get a clear, correct answer on both lines, with sizes, ranges and honest limits. A few missing ranges and an understated caution on English learners need a sentence or two, not a redo. | The numbers are right, the answers come first, and principals can follow them. It understates one caution about English learners and omits a few error ranges, but most professionals would leave larger gaps than these. |

<details>
<summary>3 reports that did not hold when checked</summary>

- The memo tells principals that Tequesquite's 12-point shortfall at a 500 is a difference 'by more than chance'. It never says that Tequesquite took the benchmark in a different, later week from the other schools. The gap cannot be separated from test timing, and the memo should say so next to the figure. The caveat appears only in a row of the workbook's Notes tab.
  - Dropped: The 12-point figure is correct and Notes row 17 discloses the dates. No one asked for it in the memo; late testers at other schools show no shift.
- The memo says a 500 'means about the same thing at all nine schools' but breaks for English learners because they are 23 points lower. The gap between the highest and lowest school at a 500 is also 23 points, and this is never stated. Only distances from the average (+11 and -12) are given, so readers are not told that a 500 at Prenda and a 500 at Tequesquite differ by as much as the gap the memo calls a break.
  - Dropped: Office conventions require comparing each school with the nine-school average, which the memo does. Both +11 and −12 are stated and charted, so nothing is wrong.
- The memo reports Tequesquite's 12-point shortfall at 500 as a difference 'by more than chance' without saying the school took the benchmark later than the others. The caveat appears only in the workbook notes, which principals are unlikely to read.
  - Dropped: Same point as report 1. The dates are right, but the memo's figure is correct, stays under 15, and the caveat is in the notes tab.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 3,230 / 239 matched sample from the CSV: it agrees, and so do school row counts, missing counts, score ranges, state levels and duplicate keys.
- Ran the reproduce script on the CSV: it runs cleanly. Its school and language-group gaps, intervals, Holm p-values, correlations, Williams tests and met-standard shares match the memo and workbook.
- Recalculated the workbook in LibreOffice and compared 1,368 numeric cells: no differences and no formula errors.
- Checked the memo's text, table and both charts against the workbook: the figures agree after rounding.
- Checked RE-07 rules (same students, IFEP with EO, HC3, Holm, plain site average, 15-point line, n&lt;11, memo length): followed.
- Compared the grading survey and SM-12 rule statements with the source files: they are quoted correctly.
- Checked benchmark dates by school: all 331 Tequesquite students used tested 1/26 or later, while at the other schools only make-ups did. The memo does not say so.
- Tested the highest school against the lowest at a 500: Prenda minus Tequesquite is 23 points (95% CI 12 to 34).
- Computed the actual size of prediction misses: mean 46 and median 39 for the benchmark, mean 68 and median 58 for the mark.
- Compared the script's printout with the 'Who is counted' tab: several figures there are never printed.

Inspector 2:

- Read the brief, RE-07, SM-12, the grading survey and the data layout. Checked the CSV: site counts, missing-score counts, levels, ranges and duplicate keys all agree with the layout.
- Ran the submitted script on the CSV. It runs cleanly and its estimates match the workbook and memo (3,230 used, 239 left out).
- Recomputed the benchmark gaps at 500 and the mark gaps at a B, by school and language group, with HC3 errors, plain-average contrasts and Holm. All match.
- Refitted the same-school EL gap at a B with slopes free to differ: -55, against the -53 reported. The conclusion holds.
- Checked correlations (0.82 and 0.52), the Williams tests and the rule counts (730 students, 23%, 12%, 46%, 74%). All match.
- Compared the survey figures with the source document. The weights and comments are transcribed correctly.
- Recomputed actual B-student means by school. Pachappa is 16.8 below average, which the memo does not say.
- Computed the actual size of prediction misses. The median is 39 points for the benchmark and 58 for the mark, not 57 and 86.
- Tabulated benchmark dates by school. 327 of Tequesquite's 331 students tested 1/26 to 1/29, while other schools' main testing was finished by 1/23.
- Viewed all memo and workbook pages. Charts are readable and match the numbers, the memo is three pages, and there are no formula errors.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Analysis group: 3,230 of 3,469 students are valid on all three measures (239 left out: benchmark or state status not V, or mark P/I/NM). EO+IFEP 1,948, EL 567, RFEP 715. Site n: 412=318, 415=372, 418=403, 421=347, 424=288, 427=426, 430=384, 433=331, 436=361.
   - The work **agrees**
2. Benchmark to state by school: slopes do not differ (school x benchmark F(8,3212)=0.84, p=0.57 HC3; common slope about 2.5 state points per benchmark point). Levels differ slightly (p&lt;0.001), expected state score at 500 runs from about 2546 (Tequesquite) to 2570 (Prenda). Versus the average of sites, only Prenda (+11, 95% CI 4 to 18, Holm p=0.010) and Tequesquite (-12, CI -20 to -5, Holm p=0.013) are significant, and both are under the 15-point working line. Parallel-lines model gives +12 and -11. So 500 holds across schools.
   - The work **agrees**
3. Benchmark to state by language group: slopes do not differ (p=0.81). At the same benchmark English learners score about 21 points lower than EO/IFEP (parallel lines: -21, CI -27 to -16; separate lines at 500: -23, CI -31 to -16; p&lt;0.001), about -20 after adding school. RFEP does not differ (-1, p=0.80). Expected score at 500: EO/IFEP 2562, EL 2539, RFEP 2561. The EL gap is past 15 points, so 500 does not mean the same for English learners: it overstates their expected state score, and an EL needs about 9 more benchmark points (21/2.46) for the same expected score.
   - The work **agrees**
4. Semester 1 mark to state by school: both slopes (F=4.44, p&lt;0.001 HC3) and levels (p&lt;0.001) differ. Expected state score for a B by separate lines: Gavilan 2554, Magnolia Row 2516, Mockingbird Canyon 2593, Pachappa 2547, Prenda 2592, Quail Run 2563, Sycamore Canyon 2577, Tequesquite 2497, Washington Grove 2552, a spread of about 96 points. Versus the site average (2555), significant after Holm and over 15 points: Tequesquite -58, Magnolia Row -39, Mockingbird Canyon +39, Prenda +37, Sycamore Canyon +22. Other four are not significant. Slopes are flattest at Tequesquite (31 per letter) and Magnolia Row (34), against 47 to 56 elsewhere. Kevin's claim holds.
   - The work **agrees**
5. Semester 1 mark to state by language group: at a B, English learners are expected at 2494, EO/IFEP at 2566 and RFEP at 2559. EL gap is -72 (CI -83 to -62), about -53 to -58 with school in the model. Overall slope test p=0.023 without school, p=0.11 with school. RFEP gap at B is about -8, not significant (p=0.06).
   - The work **agrees**
6. Closer match: benchmark r=0.82 with state, mark r=0.52 (benchmark to mark r=0.52), n=3,230. Dependent-correlation test (Meng or Steiger) z about 28, p&lt;0.001. Benchmark is closer at every school, all Holm p&lt;0.001: benchmark r 0.79 to 0.83; mark r 0.36 at Magnolia Row, 0.38 at Tequesquite, 0.55 to 0.62 elsewhere. Benchmark correlations do not differ between schools (p=0.54), mark correlations do (p&lt;0.001).
   - The work **agrees**
7. Bottom line: 500 can stand as one line for all nine schools but not for English learners (about 21 to 23 points lower). 'B or better' cannot stand as one line across schools or for English learners. Magnolia Row and Tequesquite, the two low schools, report the lowest test weight (50%), no retakes and a 50% minimum, which fits the pattern but is nine schools of unaudited self-report, not proof of cause. Teacher clustering cannot be accounted for and should be noted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
