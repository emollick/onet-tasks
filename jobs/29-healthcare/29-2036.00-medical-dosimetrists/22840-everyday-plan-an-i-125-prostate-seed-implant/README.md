# Plan an I-125 prostate seed implant

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › everyday assignment for O\*NET task 22840

> **O\*NET task:** Develop treatment plans, and calculate doses for brachytherapy procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the needle-by-needle loading of radioactive seeds for a prostate implant, calculate the resulting doses, and prepare the plan printout and seed order. |
|:---|:---|
| Employer (invented) | Verdigris Urology Group, PLLC (Prostate Brachytherapy Center), Tulsa, OK |
| To hand over | Completed preplan workbook, isodose plan printout (PDF) and seed order form |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams: #ldr-prostate**  
> **Tuesday, February 17, 2026**
>
> **Roger Howard** 8:06 AM  
> Kayla, LDR-2026-007 is yours. I-125 monotherapy, 145 Gy, implant Thursday March 5. I need the full preplan and the seed order.
>
> **Roger Howard** 8:09 AM  
> Everything is in the case folder: Dr. Young's directive, the volume study report and contour export, the LS-125S source data, BT-LDR-04, the blank preplan workbook and the Larkmoor order form.
>
> **Roger Howard** 8:13 AM  
> Back to me, three files:
> 1. LDR-2026-007_preplan.xlsx, every tab filled in. Needle loading, template map, seed coordinates, DVH, summary against the goals. Leave the review signatures blank.
> 2. LDR-2026-007_plan_printout.pdf, laid out as in section 7 of the procedure. Dr. Young approves from this, so the isodose lines have to be readable on every slice.
> 3. Larkmoor_order_form.xlsx, completed. Leave the signature and date for me.
>
> **Natalie Young** 8:21 AM  
> Read my planning notes on the directive before you place a single needle. The right side matters most on this one. And I want the loading to be something Sean and I can actually put in: no stray needles that are only there to buy half a percent.
>
> **Roger Howard** 8:24 AM  
> The three files must agree with each other to the seed. Same needle numbers, same strength, same count. If a goal isn't met, say so in the comments box with the reason. Don't round it into compliance.
>
> **Kayla Peterson** 8:26 AM  
> Got it. When do you need it?
>
> **Roger Howard** 8:27 AM  
> Thursday end of day. Larkmoor closes orders for March 3 delivery at noon Friday, and I want to run my check and have Dr. Young's approval before I sign.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BT-LDR-04\_preplanning\_procedure.docx](inputs/BT-LDR-04_preplanning_procedure.docx) · Word document, 38 KB
- [LDR-2026-007\_TRUS\_volume\_study.pdf](inputs/LDR-2026-007_TRUS_volume_study.pdf) · PDF, 585 KB
- [LDR-2026-007\_contours.csv](inputs/LDR-2026-007_contours.csv) · CSV table, 43 KB
- [LDR-2026-007\_planning\_directive.pdf](inputs/LDR-2026-007_planning_directive.pdf) · PDF, 4 KB
- [LDR-2026-007\_preplan.xlsx](inputs/LDR-2026-007_preplan.xlsx) · Excel workbook, 11 KB
- [LS-125S\_TG43\_source\_data.xlsx](inputs/LS-125S_TG43_source_data.xlsx) · Excel workbook, 8 KB
- [Larkmoor\_order\_form.xlsx](inputs/Larkmoor_order_form.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Larkmoor\_order\_form.xlsx](output/Larkmoor_order_form.xlsx) · Excel workbook, 10 KB
- [LDR-2026-007\_plan\_printout.pdf](output/LDR-2026-007_plan_printout.pdf) · PDF, 551 KB
- [LDR-2026-007\_preplan.xlsx](output/LDR-2026-007_preplan.xlsx) · Excel workbook, 20 KB

LDR-2026-007\_plan\_printout.pdf (the first 4 of 15 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LDR-2026-007_plan_printout.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LDR-2026-007_plan_printout.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="LDR-2026-007_plan_printout.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="LDR-2026-007_plan_printout.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Roger, the preplan, the printout and the order form for LDR-2026-007 are ready for your check. All section 5 goals are met. The plan uses 19 needles and 80 seeds, at 0.502 U per seed on March 5 (40.17 U total). I re-read all three files after saving, and needle numbers, seed counts and strength agree.
>
> | Parameter | Goal | Plan |
> |---|---|---|
> | PTV V100 | ≥ 95% | 96.1% |
> | PTV D90 | ≥ 145 Gy | 166.5 Gy |
> | PTV V150 | ≤ 65% | 56.0% |
> | PTV V200 | ≤ 30% | 19.0% |
> | Urethra D10 | ≤ 217.5 Gy | 195.9 Gy |
> | Urethra D30 | ≤ 203 Gy | 188.4 Gy |
> | Rectum D2cc | ≤ 145 Gy | 84.2 Gy |
> | Rectum D0.1cc | ≤ 217.5 Gy | 112.1 Gy |
>
> **For Dr. Young**
> - **Right posterolateral, slices 5–8:** this region is entirely inside the 145 Gy line, with a minimum of 181 Gy. It is hatched on those slices.
> - **Where coverage gives:** 2.0 cm³ of PTV is below 145 Gy, nearly all at the base and apex around the urethra. It includes 0.2 cm³ of prostate, all within 6 mm of midline on slices 3 and 11. V100 is 81% on slice 2, 85% on slice 11 and 71% on slice 12.
> - **Right-side needles:** needle 9 (B2.5) has no match on the left. Without it, the right posterolateral minimum drops to 146 Gy. Needle 5 (B3.0) adds the least, about 1% of V100, but removing it leaves V100 at about 95.0% with no margin.
> - **Uneven needles:** 10, 11, 13 and 14 skip the seed at z = +1.5, leaving a 2.0 cm gap. Filling the gaps would put urethra D10, urethra D30 and V150 over goal. The two-seed end goes in first.
>
> **For your check**
> - **Order:** lot LS26-429, 0.52 U on March 2. It is 80 seeds in needles plus 5 assay and 10 spare seeds, 95 in all (49.40 U at the reference date).
> - **Nomogram:** the total is 4.3% below the center nomogram, inside the ±10% limit.
> - **Lot tolerance:** all goals still hold if the lot assays 3% high or low. V100 is 95.3% at the low end.
>
> **Please confirm**
> - I dated the plan February 17. Change it if you want the review date.
> - "Ordered by" reads Kayla Peterson, for Roger Howard, and "Order date" points to your signature date.
>
> The review signatures, and your signature and date on the order form, are blank. Larkmoor closes at noon Friday, February 20.
>
> Files are in output/:
> - LDR-2026-007_preplan.xlsx
> - LDR-2026-007_plan_printout.pdf
> - Larkmoor_order_form.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My recalculation matches the reported doses, every goal is met, seed positions follow the rules, and the three files agree. Two slightly wrong local minimum doses stay far above the required level and change no decision.
- **Nothing** (counts). My recalculation confirms every dose goal is met, and the plan, printout and order agree seed for seed. Two slightly-off local minimum doses sit far above the required level and change no decision.
- **Nothing**. My own recalculation reproduced the plan's main doses. Every goal is met, and needles, seeds and strength agree across all three files. Two slightly wrong spot doses sit far above the required level and change no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The printout gives the lowest dose in the right rear prostate as 198 Gy on slice 8 and 189 Gy on slice 5. Recalculation gives about 218 and 186 Gy. The area is still well above 145 Gy, and the stated overall minimum of 181 Gy is correct. *(fact or figure)*

The verdict: A sound, usable implant plan: it meets every dose goal and loading rule, protects the right side as the doctor asked, and its three files agree to the seed. The only fault found is two slightly wrong minimum-dose figures, which change no decision.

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
| What it does best | A 19-needle plan meets every dose goal with margin, protects the right side and urethra, and matches seed for seed across all three files. | It meets every dose goal with only 19 sensible needles, protects the cancer-bearing right side, and all three files agree to the seed. | A deliverable 19-needle, 80-seed plan that meets every dose goal, protects the right side, and matches across workbook, printout and order. |
| What holds it back | Two of the per-slice minimum doses quoted for the right rear prostate are slightly off, though all remain far above prescription. | Two per-slice minimum doses quoted for the right rear prostate are slightly off, though both remain far above the required 145 Gy. | Two per-slice minimum doses for the right rear prostate are misstated, and several seeds sit barely inside the target edge. |
| Why this grade | My own dose recalculation matched the plan's figures. It follows the doctor's notes and all loading rules with few needles, the slice drawings are easy to read, and the seed order is ready to sign. | The plan is safe, practical to implant and meets every goal. The printout is easy to approve from, the order is ready to sign, and the comments explain each trade-off. The only slips are harmless. | Every dose goal and placement rule is met with few needles. The three files agree to the seed, the dose pictures are easy to read, and comments explain the trade-offs. The only confirmed slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation matched the reported doses, every goal is met, and the seeds follow the placement rules. The three files agree on needles, seeds and strength. The small errors concern what-if figures and change no decision.
- **Nothing** (counts). My independent recalculation matched the plan's doses. All goals and placement rules are met, and the three files agree on needles, seeds and strength. The small errors concern rejected alternatives or a tolerance check, and change no decision.
- **Nothing**. My own recalculation matched the plan's doses, every goal and placement rule is met, and the three files agree on needles, seeds and strength. The known slips are tiny rounding differences in side comments that change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says removing needle 5 leaves target coverage at "about 95.0% with no margin". It would actually be 94.96%, just under the 95% goal, so it should say the goal is missed. The needle is kept, so the plan is unaffected. *(wording)*
2. The planner comments say filling the four seed gaps would raise the urethra D30 dose to 212 Gy. On the calculation grid the plan states, it is 211 Gy. Either figure is over the 203 Gy limit, so the conclusion stands. *(fact or figure)*
3. The comments and message say target coverage would be 95.3% if the seeds arrive 3% weak. On the plan's stated calculation grid it is 95.2%. The 95% goal is still met. *(fact or figure)*

The verdict: The plan is sound and ready for review: recalculation confirms every dose goal is met, the loading rules are followed, and the three files agree to the seed. Only three side remarks about what-if cases are slightly off, and none changes the plan or order.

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
| What it does best | A buildable 19-needle plan meets every dose goal, fully covers the right-sided cancer region, and matches seed for seed across all three files. | A 19-needle plan meets every dose goal, protects the right side the doctor prioritised, and matches across all three files to the seed. | A 19-needle plan meets every dose goal and covers the right side fully, with the workbook, printout and order form agreeing to the seed. |
| What holds it back | A few what-if figures are slightly off, notably calling coverage without needle 5 "about 95.0%" when it just misses the goal. | A few side figures are slightly off, such as calling coverage without needle 5 "about 95.0%" when it just misses the goal. | Four needles have uneven seed gaps and must go in the right way round, and a few what-if figures are slightly off. |
| Why this grade | The plan meets all dose limits and the doctor's specific instructions with few needles. The slice drawings are easy to read, the seed order is correct, and trade-offs are openly explained. The only errors are tiny and change nothing. | My own dose recalculation matched the reported results. Every loading rule I checked was followed, the dose drawings are readable on every slice, the seed order is correct, and weak spots are openly explained. Only trivial rounding slips remain. | My own dose recalculation matched the reported results. Placement rules, the doctor's right-side instruction and the seed order are all right. The slice drawings are easy to read, and the few slips do not affect the plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the TG-43U1 1D calculation from the source data; it matches all 7 check points.
- Recomputed the DVH from the 80 listed seeds on a 0.5 x 0.5 x 1.25 mm grid. PTV V100 96.1%, D90 166.5 Gy, V150 56.0%, V200 19.0%; urethra D10 195.9 and D30 188.4 Gy; rectum D2cc 84.2 and D0.1cc 112.1 Gy. All agree with the submission.
- Compared every row of the DVH tab with my own; the largest difference is under 0.01 percentage points.
- Checked the loading rules: every seed is on a slice plane and inside the PTV, spacing is at least 1.0 cm, and each needle has at least 2 seeds. The closest seed to the urethral contour is 5.9 mm away. No blocked hole is used, and 19 needles is under the limit of 24.
- Right posterolateral prostate, slices 5 to 8: the minimum is about 181 Gy, so it is entirely inside the 145 Gy line as claimed. Without needle 9 it falls to about 146 Gy, as stated.
- Coverage by slice, cold volumes (2.0 cc PTV, 0.2 cc prostate) and lowest PTV doses all reproduce.
- Sensitivity statements (lot 3% high or low, gaps filled, needle 5 removed) reproduce within the variation caused by grid choice.
- Decay over 3 days takes 0.52 U to 0.502 U. Total is 40.17 U; nomogram is 42.0 U at 36.0 cc, so the plan is 4.3% below. All correct.
- Order form: patterns of 4x3, 9x4, 4x5 and 2x6 seeds give 19 needles and 80 seeds. With 5 assay and 10 spare seeds the total is 95, or 49.40 U and 0.409 mCi per seed. Lot, PO, license, address and dates match the inputs.
- Needle numbers, holes, retractions, seed counts and strength agree across the needle loading, template map, seed coordinates, PDF and order form.
- Viewed all 15 PDF pages. Every PTV slice 2 to 12 is present, isodose lines are labelled and readable, seeds and passing needles are correct, the case number is on each page, and no patient name appears.
- Signature and date fields are blank as asked, and the formulas and their saved values are correct.

Inspector 2:

- Rebuilt the TG-43U1 1D calculation from the source data: all 7 single-seed check points reproduced (80.973 Gy at 0.5 cm, 18.736 Gy at 1 cm, and so on).
- Recomputed the dose-volume values from the 80 listed seeds on a 0.5 x 0.5 x 1.25 mm grid: PTV V100 96.15%, D90 166.5 Gy, V150 56.0%, V200 19.0%; urethra D10 195.9 Gy, D30 188.4 Gy; rectum D2cc 84.1 Gy, D0.1cc 112.0 Gy. All agree with the submission.
- Recomputed all 30 rows of the DVH tab for 4 structures: the largest difference is 0.01 percentage points.
- Checked the loading rules: every seed is on a slice plane and inside the PTV contour, at least 5 mm from the urethra, spaced 1.0 cm or more, with at least 2 seeds per needle and no arch-blocked hole used. All pass.
- Checked the right posterolateral region on slices 5-8: minimum about 181 Gy, on slice 6. It drops to about 146 Gy without needle 9. Both agree with the submission.
- Recomputed V100 and minimum PTV dose slice by slice, plus the volumes below 145 Gy: they match the printout table and comment 2.
- Checked decay (0.52 U x 3 days = 0.502 U), total strength 40.17 U, and nomogram 41.98 U (-4.3%): correct.
- Cross-checked needle numbers, holes, retractions, seed positions and counts across the loading tab, template map, coordinates, printout and order form: 19 needles and 80 seeds in all of them.
- Checked the order form: pattern lines 4/9/4/2 needles, 80 + 5 + 10 = 95 seeds, 49.40 U, 0.409 mCi, lot, PO, licence, address and dates are all correct. Signature and date are blank.
- Viewed the printout pages: one view for each of slices 2-12, with labelled, readable isodose lines that match my dose maps. Case number is on every page and no patient name appears.
- Reran the what-if claims (needle 5 out, needle 9 out, gaps filled, lot at -3% and +3%): the conclusions hold, but three quoted figures are slightly off.
- Compared the workbooks with the blank forms: no pre-printed cell was changed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Volumes from the contour export, area x 0.5 cm over all slices: prostate 36.0 cc, PTV 52.0 cc. Both match the volume study report.
   - The work **agrees**
2. Implant-date strength = lot nominal x 2^(-3/59.4) = nominal x 0.9656 (Mon 2 Mar to Thu 5 Mar). Lots that fall in the directive's 0.45-0.55 U range: 0.48 (0.463 U), 0.50 (0.483 U), 0.52 (0.502 U), 0.54 (0.521 U), 0.56 (0.541 U).
   - The work **agrees**
3. Dose engine check: a single 1 U seed gives 0.911 cGy/h at 1 cm and 18.74 Gy to full decay; 0.186 cGy/h and 3.82 Gy at 2 cm (1D TG-43U1).
   - The work **agrees**
4. All goals can be met together. Worked reference plan, lot 0.50 U: 20 needles, 84 seeds at 0.483 U, 40.6 U total. PTV V100 95.5%, D90 164 Gy, V150 60%, V200 23%; prostate V100 98.8%, D90 188 Gy; urethra D10 208 Gy, D30 200 Gy; rectum D2cc 87 Gy, D0.1cc 120 Gy. Other loadings are equally valid; a good plan should land near these values.
   - The work **agrees**
5. Nomogram strength at 36.0 cc = 41.2 + (1.02/5) x 3.8 = 42.0 U, so 37.8 to 46.2 U passes without comment. The reference plan is 3.4% below.
   - The work **agrees**
6. Loading limits that can be checked from the loading report: every seed on a slice plane inside the PTV contour, none within 5 mm of the urethral contour, columns A, a, B, F, f, G unused at row 4.0 and above, at least 2 seeds per needle, spacing at least 1.0 cm, no more than 24 needles.
   - The work **agrees**
7. The right posterolateral prostate (column b outward, row 2.5 down, z = +1.0 to +2.5) must lie wholly inside 145 Gy. The reference plan's minimum there is 177 Gy.
   - The work **agrees**
8. Order total = implanted seeds + 5 loose non-sterile assay seeds + 10 loose sterile seeds, one lot, stated at the 2 Mar strength. For the reference plan: 99 seeds, lot LS26-426, 0.50 U (0.394 mCi) each, 49.5 U. PO VUG-PO-26-0318, deliver 3 Mar 2026, signature and date left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
