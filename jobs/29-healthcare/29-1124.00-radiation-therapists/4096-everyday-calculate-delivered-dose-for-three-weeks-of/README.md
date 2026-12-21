# Calculate delivered dose for three weeks of SRT

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiation Therapists](../README.md) › everyday assignment for O\*NET task 4096

> **O\*NET task:** Calculate actual treatment dosages delivered during each session.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the radiation dose actually delivered at every superficial skin treatment over three weeks, with running totals for each patient's course and out-of-tolerance fractions marked. |
|:---|:---|
| Employer (invented) | Harpeth Bend Dermatology, Nashville, TN |
| To hand over | Excel workbook with a per-fraction sheet and a per-course sheet |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.2 Sol: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#srt-bellevue** · Monday, April 27, 2026
>
> **Luz Gardner** 8:06 AM  
> Morning Anita. I need the delivered dose check for April 6 through April 24, please. Every SRT fraction we treated in those three weeks, calculated from what the console says was actually delivered, not from the prescription.
>
> **Luz Gardner** 8:08 AM  
> Files are in the folder: console export, Abebe and Fatima's treatment log, the Rx and setup workbook, both output certificates, Otis's calc reference, and my last check through 4/3 for the carry-forward totals.
>
> **Otis Vargas** 8:15 AM  
> The new output took effect 4/13, so the period uses both certificates. I'll be tracing individual fractions, so please give each factor its own column and leave the formulas live.
>
> **Anita Medina** 8:19 AM  
> Sure. One workbook?
>
> **Luz Gardner** 8:22 AM  
> Yes, one Excel file with two main sheets, plus a tab for the lookup tables if you want one. First sheet is one row per fraction: delivered dose, percent difference from prescribed, and running total for the course. Second sheet is one row per course: fractions, prescribed and delivered for the period and to date, percent difference, and what's left on the prescription.
>
> **Luz Gardner** 8:23 AM  
> Mark anything over Otis's review levels and put the reason next to it in a few words.
>
> **Robert Sanders** 8:31 AM  
> I'm deciding this week whether to make up the short fraction on the scalp, SRT26-029. I need to know how many cGy that fraction was short and where the course stands. Don't work out a make-up time, I'll write that up with Otis if we do it.
>
> **Luz Gardner** 8:34 AM  
> Noon Wednesday is fine. Otis is here Thursday for chart checks.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [console\_exposures\_0406-0424.csv](inputs/console_exposures_0406-0424.csv) · CSV table, 12 KB
- [course\_rx\_and\_setups.xlsx](inputs/course_rx_and_setups.xlsx) · Excel workbook, 10 KB
- [dose\_calc\_reference.pdf](inputs/dose_calc_reference.pdf) · PDF, 4 KB
- [dose\_check\_thru\_2026-04-03.pdf](inputs/dose_check_thru_2026-04-03.pdf) · PDF, 3 KB
- [output\_cert\_2025.pdf](inputs/output_cert_2025.pdf) · PDF, 3 KB
- [output\_cert\_2026.pdf](inputs/output_cert_2026.pdf) · PDF, 4 KB
- [treatment\_log\_0406-0424.xlsx](inputs/treatment_log_0406-0424.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delivered\_dose\_check\_2026-04-06\_to\_04-24.xlsx](output/delivered_dose_check_2026-04-06_to_04-24.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've built the dose check workbook: 106 fractions on 14 courses, 4/6 through 4/24. One course and two fractions are over Otis's review levels.
>
> **Dr. Sanders: scalp, SRT26-029**
> - **Short fraction:** Fraction 14 on 4/17 delivered 140.3 of 250 cGy, so it was **109.7 cGy short** (-43.9%).
> - **Course through 4/24:** 18 of 22 fractions are done, with 4,388.8 cGy delivered against 4,500 prescribed. That is 111.2 cGy short (-2.5%), nearly all of it from that one fraction.
> - **Left on the prescription:** 4 fractions, or 1,000 cGy as prescribed. Reaching the full 5,500 cGy would take 1,111.2 cGy.
> - **Timing:** On the M/Tu/Th/F schedule, the last fraction falls this Friday, 5/1. If nothing is made up, the course finishes about 2% low.
>
> **Marked for review**
>
> | Item | Difference | Reason |
> |---|---|---|
> | SRT26-029, fraction 14 (4/17) | -43.9% | Beam stopped, patient lightheaded, not resumed |
> | SRT26-029, course to date | -2.5% | That same fraction |
> | SRT26-024, fraction 17 (4/22) | -6.8% (251.6 of 270 cGy) | Gap was 0.9 cm instead of 0.4, helix swollen; Dr. Sanders OK'd treating |
>
> The SRT26-024 course to date is within 2%, at -0.7%.
>
> **Luz: not over a level, but worth knowing**
> - **SRT26-028:** The 4/13 and 4/15 fractions ran on the old console preset, 0.47 min instead of 0.48. Each came out -2.9%. Every other set time matched the setup sheet.
>
> **Otis: for tracing**
> - **Certificates:** Fractions through 4/10 use the 2025 certificate, and fractions from 4/13 on use the 2026 one.
> - **Split fractions:** SRT26-021 fraction 14 and SRT26-027 fraction 16 were each given in two exposures. Both exposure numbers are shown, and the end error is taken on each.
> - **Formulas:** Each factor has its own live column, and your Rev. 3 worked example is on the Lookups tab, where it gives 296.1 cGy.
>
> "Left on prescription" is shown two ways: fractions left times dose per fraction, and Rx total minus delivered. "Calculated by" and "Reviewed by" are blank for you to fill in. Nothing treated since 4/24 is included.
>
> The file is `output/delivered_dose_check_2026-04-06_to_04-24.xlsx`.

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

- **Nothing**. I recalculated all 106 treatments from the machine records and every dose matched. The right ones are flagged with reasons, the formulas are live, and the scalp shortfall (109.7 cGy) and course standing are clear.
- **Nothing** (counts). All 106 treatments match the machine and staff records, and the dose method reproduces the physicist's example. The short scalp treatment (109.7 cGy under) and that course's standing are clear, and the right items are marked for review.
- **Nothing**. I recalculated all 106 treatments from the machine records and every dose matched. The two sheets have what was asked for, with live formulas. The right items are flagged, and the scalp shortfall and course standing are plain.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 106 treatment doses and 14 course totals match a fresh calculation from the source files, with live formulas. It clearly shows the scalp treatment was 109.7 cGy short and that course is 2.5% behind. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every one of the 106 fractions is calculated correctly with live formulas, one factor per column, and the physicist's worked example reproduced as a check. | All 106 fraction doses match an independent recalculation, with every factor in its own live, traceable column. | All 106 fraction doses match an independent recalculation, with every factor in its own live-formula column that the physicist can trace. |
| What holds it back | The doctor's scalp answer sits in highlighted rows on two sheets; no short statement gives him the shortfall and course standing directly. | Dr. Sanders' scalp shortfall of 109.7 cGy sits only in a fraction row, not stated outright in the course note or a summary. | The doctor's scalp answer, 109.7 cGy short, sits in a fraction row and is not stated in the course note or a summary. |
| Why this grade | Doses are right throughout, including split exposures, the mid-period output change and daily gaps. Only the fractions and course that exceed review levels are flagged, with reasons. Most professionals would slip somewhere or leave it harder to trace. | Every dose is right, including split, stopped and mis-timed treatments and the mid-period calibration change. Only the two fractions and one course over the limits are flagged, with short reasons. The physicist can trace everything. | Every dose checks out, including split exposures, the mid-period output change and daily gaps. Only the right fractions and course are flagged, with short reasons. Most professionals would slip somewhere; the only gap is no headline scalp answer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 106 treatments from the machine records and every dose matched. The right items are flagged with reasons, the formulas are live, and the doctor's question about the short scalp treatment is answered clearly.
- **Nothing** (counts). I recalculated all 106 treatments from the machine records and every dose matched. The right items are marked with reasons, the formulas are live, and the doctor's question about the scalp treatment is answered directly.
- **Nothing**. I recalculated all 106 treatments from the machine records and every dose matched. The right treatments are marked with reasons, the formulas are live, and the doctor's question about the short scalp treatment is answered correctly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 106 treatment doses and 14 course totals match a fresh recalculation from the source files. The right items are marked for review, and the doctor gets a clear, correct answer on the short scalp treatment. No mistakes were found.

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
| What it does best | Every fraction is correctly calculated from console times with each factor in its own live column, so the physicist can trace any dose. | All 106 delivered doses match an independent recalculation, with every factor in its own live column so the physicist can trace any fraction. | All 106 delivered doses match an independent recalculation from the console export, with every factor in its own live column for tracing. |
| What holds it back | The fraction sheet is very wide, with 29 columns that print small, so it is hard to read on paper. | The fraction sheet is 29 columns wide, so it prints very small and takes some scrolling to read. | The fraction sheet is 29 columns wide and prints very small, and informational notes share the column with review reasons. |
| Why this grade | All 106 treatments are counted and calculated correctly, including split, stopped and wrongly timed ones. The doctor gets his scalp shortfall, 109.7 cGy, immediately. Most professionals would slip somewhere or explain less. | Every dose checks out, including the split, stopped and wrong-preset treatments that often trip people up. The doctor gets his shortfall figure (109.7 cGy) and course standing immediately, and no make-up time is offered, as he asked. | Every dose checks out, including split treatments, changed equipment settings and the stopped scalp treatment. The doctor gets his shortfall figure and course standing immediately, the right items are flagged, and the physicist can trace each step. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 106 fractions independently from the console export, log, certificates, cutouts and Rev. 3 formula: every delivered dose and running total matches the workbook
- Matched console exposures to treatment log: 106 fractions on 14 courses, no gaps or duplicates; the no-show (SRT26-034, 4/10) and no-ride (SRT26-030, 4/14) are correctly excluded
- Checked exposure numbers, elapsed times, MRNs, dates, cutouts and gaps on every row against the inputs: no differences
- Certificate switch at 4/13, end errors 0.008/0.010 and SSD 15/25 cm: applied correctly on every row
- Split fractions SRT26-021 fx 14 and SRT26-027 fx 16: both exposures summed, end error taken twice, correct
- Lookup tables against both certificates and the calc reference: match; the worked example reproduces 296.1 cGy
- Formula consistency down the Fractions sheet: live and identical in every row; full recalculation in LibreOffice gave no changed values or errors
- Courses sheet: carry-forward, period, to-date, percent difference and remaining dose agree with my figures for all 14 courses
- Review flags: only SRT26-029 fx 14 (-43.9%), SRT26-024 fx 17 (-6.8%) and SRT26-029 course to date (-2.5%) exceed the levels; all are marked with correct reasons
- Scalp figures in the message (140.3 given, 109.7 short, 4,388.8 of 4,500, 1,111.2 left to reach 5,500, last fraction 5/1, about 2% low): all correct
- Set times against setup revisions: only SRT26-028 on 4/13 and 4/15 differ (0.47 vs 0.48 min, -2.9%), as the message says
- Gap notes: every fraction whose measured gap differs from plan is noted correctly
- Page images: all four pages readable, with no cut-off or overlapping content that hides a value

Inspector 2:

- Recalculated all 106 fractions from the console export, treatment log, both certificates and calc reference: every delivered dose matches the Fractions sheet.
- Matched the console, log and sheet for course, fraction, date, MRN and exposure number: 106 in each, none missing or extra. The two no-treatment entries are correctly excluded.
- Certificate change on 4/13: the 2025 output and 0.008 min end error are used through 4/10, and the 2026 output and 0.010 min from 4/13.
- Split fractions SRT26-021 fx 14 and SRT26-027 fx 16: exposures are summed and the end error is taken on each, giving 260.5 and 262.8 cGy. Correct.
- Cutout interpolation, equivalent diameters, standoff factors and SSDs (15 and 25 cm) are correct. The worked example gives 296.1 cGy, as in Rev. 3.
- Course totals, carry-forward from 4/3, running totals, percent differences, fractions left and dose left all agree with my figures for the 14 courses.
- Scalp SRT26-029 fx 14: 140.3 of 250 cGy, 109.7 short (-43.9%). Course is 4,388.8 of 4,500 (-2.5%), with 4 fractions left. All correct.
- Scalp schedule M/Tu/Th/F from 4/27 puts the last fraction on 5/1. Finishing about 2% low is right (about 2.06%).
- Review levels of 5% per fraction and 2% per course: only SRT26-029 fx 14, SRT26-024 fx 17 and the SRT26-029 course exceed them, and all are marked with a reason.
- Set times against the setup sheet: only SRT26-028 on 4/13 and 4/15 differ, as the message says. Each is -2.9%.
- Gap notes: every fraction where the measured gap differs from the planned gap has a correct note.
- Formulas are live, each factor has its own column, and all four page images are readable with no cut-off content.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): nothing**. The workbook reconciles all 106 fractions across 14 courses, keeps the formulas live, and flags all required exceptions with reasons. It shows the scalp fraction’s 109.7 cGy shortfall and the course’s current totals.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 106 fractions recompute exactly from the console export, both certificates and the treatment log; carry-forwards, course totals and both review levels are right, and the message answers Dr. Sanders' questions accurately.
- **Muse Ember (Meta): nothing**. Workbook and message match sources, formulas, carry-forwards and review flags; Sanders' figures for SRT26-029 are correct and no correction would change any decision.

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 106 fractions and 14 courses recompute exactly from the console, log, certificates, cutouts and 4/3 carry-forward; flags, reasons and Robert's shortfall are right. The only flaw is the colour key not covering typed notes, which changes no number or decision.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Independent recalculation of all 106 fractions matches the workbook; both certificates, split/stopped fractions, cutouts, gaps and review flags are correctly handled, with live formulas and the scalp shortfall stated without a make-up time.
  - It found no mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | The legend says 'Blue = typed from a source file. Black = formula', but the 20 reason/note cells on the Fractions sheet and the 2 course notes on the Courses sheet are typed text in the same black font used for formulas. A reader tracing the sheet is told black means calculated, and these are not. | no | **not confirmed**: The notes are black typed text, but they are plainly written remarks, not data. Headings are black too. Every typed number is blue and every formula black. | **not confirmed**: The color legend distinguishes numeric source inputs from formulas; keeping analyst prose notes in black text is normal professional practice, not a mistake. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 106 fractions were treated in 14 courses, using 108 patient exposures: 35 fractions fall under the 2025 certificate (4/6-4/10) and 71 under the 2026 certificate (4/13-4/24). The 2 'No tx' log rows and the WARMUP, QA and PHYSICS console rows are not fractions. Period total is 30,488.4 cGy against 30,725 cGy prescribed.
   - The work **agrees**
2. SRT26-029 fraction 14 on 4/17 was stopped at 0.64 of 1.13 min: 228.8 x (0.64 - 0.010) x 0.9736 x 1.000 = 140.3 cGy against 250, which is 109.7 cGy short (-43.9%). Over the 5% level, marked.
   - The work **agrees**
3. SRT26-029 course: 18 of 22 fractions, 2,887.6 cGy in the period plus 1,501.2 carried forward = 4,388.8 cGy against 4,500 to date (-111.2 cGy, -2.5%). It is the only course over the 2% level. 1,111.2 cGy and 4 fractions remain on the 5,500 cGy prescription.
   - The work **agrees**
4. SRT26-024 fraction 17 on 4/22 had a 0.9 cm measured gap (0.4 planned) because the helix was swollen: 604.8 x (0.50 - 0.010) x 0.9539 x (15/15.9)^2 = 251.6 cGy against 270 (-6.8%). Over the 5% level, marked. These two are the only fractions over 5%.
   - The work **agrees**
5. Fractions given in two exposures take the end error twice: SRT26-021 on 4/9 (0.19 + 0.31 min) = 260.5 cGy (-1.7%), and SRT26-027 on 4/21 (0.28 + 0.20 min) = 262.8 cGy (-2.7%).
   - The work **agrees**
6. SRT26-028 on 4/13 and 4/15 ran the old 0.47 min preset against the new output: 559.3 x (0.47 - 0.010) = 257.3 cGy each (-2.9%), within the 5% level.
   - The work **agrees**
7. Delivered to date through 4/24 (cGy, % from prescribed to date): 021 5,292.4 (-0.1); 022 5,274.7 (-0.5); 024 4,824.9 (-0.7); 025 5,335.4 (+0.7); 027 4,822.0 (-0.8); 028 4,237.3 (-0.1); 029 4,388.8 (-2.5); 030 3,196.5 (-0.1); 032 3,152.8 (-0.9); 033 1,792.9 (-0.4); 034 2,121.6 (+0.1); 035 1,797.8 (-0.1); 036 2,157.0 (-0.1); 038 1,327.2 (+0.2).
   - The work **agrees**
8. Courses finished in the period: SRT26-021, 022, 025, 033 and 035. The other nine are still on treatment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
