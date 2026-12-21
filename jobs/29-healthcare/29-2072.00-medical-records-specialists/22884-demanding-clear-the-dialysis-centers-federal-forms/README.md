# Clear the dialysis center's federal forms backlog

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › demanding assignment for O\*NET task 22884

> **O\*NET task:** Process and prepare business or government forms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of 17 dialysis patients need a federal kidney-disease form, complete each one, and plan the doctors' limited signing time. |
|:---|:---|
| Employer (invented) | Perrine Kidney Center, Twin Falls, ID |
| To hand over | PDF packet of completed form worksheets, Excel tracking workbook and one-page Word memo |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 5 minutes; Muse Ember: 10 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Kelly, Administrator, Perrine Kidney Center  
> **To:** Emily Vargas, Medical Records  
> **Date:** Monday, September 14, 2026, 7:40 am  
> **Subject:** Federal dialysis forms, everything since June 1
>
> Emily,
>
> Nobody has touched the CMS-2728s and CMS-2746s since Susan left in July. I want the backlog cleared, and I want it done once.
>
> The event list has 17 patients. Work out which of them need a form from us, which form and which type. Prepare every one that is needed and nothing that is not. The charts, labs, run log, access register, coverage checks and Melissa's notes are attached, along with Susan's handoff note and our two worksheets, F12 and F14.
>
> Dr. Marshall and Dr. Austin have given us the signing time in the attached email. Plan around it. There is no more to be had.
>
> By end of day Tuesday I need three things:
>
> 1. **Forms packet, one PDF.** One completed worksheet per form, stacked in the order they will be signed, session by session. Fill every line that applies. If a line cannot be filled, say why on that line. Leave the signature and date lines empty. If a doctor has to settle something, put the question in writing on its own page directly behind that worksheet, so it can be answered and signed in one sitting.
>
> 2. **Tracking workbook, Excel.** The first sheet has one row per patient, all 17: form or no form, the type, the reason in a sentence, the date the clock started, the due date, and days late as of today. The second sheet is the signing plan: session, order, minutes, and where each form will stand against its due date on the day it is signed.
>
> 3. **Cover memo to me, Word, one page.** Tell me what is late, what will not be signed on time and why, and what Melissa or billing must do now because of what you found. I will be reading it to the medical director, so be exact.
>
> Use chart numbers only. Registration adds names and identifiers when the forms are keyed. Do not key anything into EQRS until the signed pages are back.
>
> I do not want to see "pending" without a reason next to it.
>
> Glenda Kelly  
> Administrator

Files that came with it ([all of them as text](inputs-as-text.md)):

- [chart\_extracts.pdf](inputs/chart_extracts.pdf) · PDF, 37 KB
- [eligibility\_checks.csv](inputs/eligibility_checks.csv) · CSV table, 1 KB
- [eqrs\_form\_status\_2026-09-11.csv](inputs/eqrs_form_status_2026-09-11.csv) · CSV table, 1 KB
- [eqrs\_saved\_record\_4124.pdf](inputs/eqrs_saved_record_4124.pdf) · PDF, 3 KB
- [event\_list\_and\_logs.xlsx](inputs/event_list_and_logs.xlsx) · Excel workbook, 11 KB
- [handoff\_note\_2026-07-17.docx](inputs/handoff_note_2026-07-17.docx) · Word document, 36 KB
- [lab\_results.csv](inputs/lab_results.csv) · CSV table, 45 KB
- [signing\_time.eml](inputs/signing_time.eml) · email, 1 KB
- [social\_work\_notes.docx](inputs/social_work_notes.docx) · Word document, 37 KB
- [treatment\_log\_jun-sep\_2026.csv](inputs/treatment_log_jun-sep_2026.csv) · CSV table, 15 KB
- [worksheets\_F12\_F14.docx](inputs/worksheets_F12_F14.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Forms\_Packet.pdf](output/1_Forms_Packet.pdf) · PDF, 776 KB
- [2\_Tracking\_Workbook.xlsx](output/2_Tracking_Workbook.xlsx) · Excel workbook, 22 KB
- [3\_Cover\_Memo.docx](output/3_Cover_Memo.docx) · Word document, 38 KB

1\_Forms\_Packet.pdf (the first 1 of 20 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="1_Forms_Packet.pdf, page 1" width="300"></a>

3\_Cover\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3_Cover_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Glenda,
>
> The forms packet, tracking workbook and one-page memo are ready. Nine of the 17 patients need a form, and 4135 needs two, so there are ten forms. Nothing has been keyed.
>
> **Late:** four forms are late today, and the same four will be late when signed. The other six will be signed on time.
>
> | Chart | Form | Late today | Late when signed |
> |---|---|---|---|
> | 3701 | 2728 Re-entitlement | 18 days | 20 days (09/16) |
> | 4124 | 2728 Initial | 23 days | 25 days (09/16) |
> | 4135 | 2746 death notice | 2 days | 4 days (09/16) |
> | 4127 | 2728 Initial | 2 days | 19 days (10/01) |
>
> All ten fit in the doctors' minutes, but this week's two sessions have none to spare. Anything Dr. Marshall does not finish Wednesday waits until October 13 or later.
>
> **Before the first signing on Wednesday at 12:30:**
> - **3701:** Melissa needs to see him at his run that morning. His Medicare should have ended May 31, and we have been billing it since July 13. I marked him as applying for Medicare with no current coverage. Melissa needs to confirm the first, and a fresh coverage check the second.
> - **3590:** Melissa should ask Social Security whether they need ink on the federal form itself. If so, Dr. Austin must have that form on Thursday, because the patient's appointment is September 22.
>
> **Questions for the doctors:** each has one, on its own page behind the worksheet. Dr. Marshall settles the cause of death for 4135. Dr. Austin settles the cause of renal failure for 4133.
>
> **Please check these assumptions:**
> - **Due dates:** the CMS instructions were not in the file. From general knowledge I used 45 days for a 2728 and 14 days for a 2746. Please confirm the 14 days with the Network before Thursday. If it is 30, the 4135 death notice is not late, and 3655 and 4127 should trade places.
> - **4119 Supplemental:** I did not repeat the clinical and lab lines already on her accepted Initial. Each line says so.
> - **Earlier forms:** Susan's note describes habits that put wrong labs and weights on 4124. Forms she filed before that may have the same errors, and I have not reviewed them.
>
> Some lab lines are blank because no result fell in the allowed dates. Each says why, and the workbook lists what would fill it.
>
> Files are in output/:
> - 1_Forms_Packet.pdf
> - 2_Tracking_Workbook.xlsx
> - 3_Cover_Memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right ten forms are prepared, and their details, dates and signing order match the charts. The memo's one overstatement concerns a fallback if Wednesday overruns; the two affected forms are signed first, and the workbook states it correctly.
- **Nothing** (counts). The right ten forms are prepared, match the charts and labs, and fit the doctors' time. The memo's one overstatement concerns a fallback the workbook states correctly, and those two forms are signed first anyway.
- **Nothing**. The right ten forms are prepared, match the charts and fit the doctors' minutes. Dates and late counts hold up. The memo's one overstatement concerns a fallback the workbook gives correctly, and changes nothing planned.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says any form Dr. Marshall does not finish on Wednesday waits until October 13 or later. Two of them, 3701 and 4124, could be signed by Dr. Austin on October 1 if she sees those patients first, as the workbook says. *(fact or figure)*

The verdict: The work picks the right ten forms, fills them accurately from the charts, and plans the doctors' limited time so as few as possible are late. Its one slip is a memo sentence that overstates how long two unfinished forms would have to wait.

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
| What it does best | It picks the right ten forms, catches the traps in the handoff note, and fits every signature into the doctors' limited minutes. | It picks the right ten forms, starts each clock on the correct date, and orders signing so the fewest forms are late. | It picks the right ten forms, starts each clock on the correct date, and fits them into the doctors' limited signing minutes with the fewest late. |
| What holds it back | The one-page memo is dense, and it overstates that anything Dr. Marshall leaves unsigned must wait until October 13. | The one-page memo is dense and omits that two of Dr. Marshall's forms could fall back to Dr. Austin on October 1. | The one-page memo is dense, and it overstates that everything Dr. Marshall leaves unsigned must wait until October 13. |
| Why this grade | Every patient is sorted correctly, the forms are filled from the right dates and lab results, and doctors get clear questions. The plan limits lateness, and the only confirmed slip is a small overstatement in the memo. | Every form decision, date and lab value I checked against the charts holds. It avoids the errors in the predecessor's handoff note, and gives doctors, social work and billing clear actions. Only one harmless wording slip was found. | It avoids the errors in the old handoff note, explains every blank line, puts neutral questions to the doctors, and tells social work and billing exactly what to do. The only slip found is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right ten forms are prepared, and dates, lab values and signing order match the records. Doctors' questions are ready. The memo's one overstatement concerns a fallback the workbook states correctly, and it changes nothing planned.
- **Nothing** (counts). The right ten forms are prepared, and the dates, lab values and signing order I checked match the records. The memo overstates one fallback, but the workbook gives it correctly and it matters only if Wednesday's session overruns.
- **Nothing**. The right forms are prepared, and entries, dates and signing order match the records. The memo overstates one fallback delay, but the signing plan has it right and the two affected forms are signed first.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says any form Dr. Marshall leaves unsigned on Wednesday must wait until October 13 or later. The workbook correctly says the forms for patients 3701 and 4124 could be signed October 1 if Dr. Austin sees those patients first. *(reasoning or advice)*

The verdict: The work picks the right ten forms, fills them accurately from the charts, and fits them into the doctors' limited signing time with the least lateness. Its one slip is a memo line that overstates what must wait until October 13.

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
| What it does best | It picks the right ten forms from seventeen patients, starts each clock correctly, and fits them all into the doctors' limited signing minutes. | It picks exactly the ten forms needed, dates each clock correctly, and fits them into the doctors' limited minutes with the fewest late. | It picks the right ten forms, starts each deadline on the right date, and fits them into the doctors' limited signing minutes with the fewest late. |
| What holds it back | The memo says anything Dr. Marshall leaves unsigned waits until October 13, though the workbook shows two forms could move to October 1. | The one-page memo is dense, and it overstates that anything Dr. Marshall leaves unsigned must wait until October 13. | The one-page memo is dense, and it overstates that anything Dr. Marshall leaves unsigned must wait until October 13. |
| Why this grade | Every form decision, date and lab choice held up under testing. The doctors' questions are ready to answer, and the memo gives exact actions. Most experienced records staff would miss at least one trap in these files. | It corrects the departed clerk's mistakes, leaves real medical questions to the doctors, explains every blank line and tells staff what to do now. Most experienced people would miss at least one of these traps. The one slip is harmless. | Every form decision and worksheet entry I compared with the charts held up. It avoids the departed clerk's errors, asks the doctors neutral questions and catches the lapsed Medicare. Most professionals would miss at least one of these. |

<details>
<summary>2 reports that did not hold when checked</summary>

- Thirteen clinical and lab lines are left unfilled with 'Not restated here. Carried on the Initial accepted 07/14/2026.' The request was to fill every line that applies and give a reason only where a line cannot be filled. Most of these can be filled from the file. The worksheet also relies on an Initial that was not in the file and that the memo itself says may carry wrong labs and weight. The lines should be completed from the chart, with height and ordered dry weight marked as not found in the file.
  - Dropped: Values exist in the file, but the Initial is confirmed accepted. Pointing a training Supplemental to it is acceptable, explained on each line and flagged to Glenda.
- Thirteen lines are left without values and marked "Not restated here. Carried on the Initial accepted 07/14/2026." The brief asked for every line that applies to be filled, with a reason only where a line cannot be filled. Most of these can be filled from the inputs. The worksheet should carry the values, or state a real gap (for example, no height or ordered dry weight in the extract).
  - Dropped: Same point as report 1. Unchanged start-of-dialysis lines may refer to the accepted Initial; the training, date, cause and coverage lines are filled.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decided form or no form for all 17 patients from the charts, coverage checks and EQRS status before comparing: ten forms for nine patients, same types as submitted.
- Checked the due-date rules against the published CMS forms: 45 days for a 2728 and 2 weeks for a 2746. The submission's rules are right.
- Recalculated clock starts, due dates, days late today and days late when signed: all match (3701 18/20, 4124 23/25, 4135 death notice 2/4, 4127 2/19).
- Checked the signing plan against the doctors' email and rounding log: minutes are 25/25, 20/20 and 15/30, and Dr. Austin is eligible for 3590 and 4127 but not for 3701, 4124 or 4135.
- Traced lab values, dates, lower limits and methods to lab\_results.csv for the seven Initial and Re-entitlement forms: all are the latest result in the allowed window, and the blanks are justified.
- Checked co-morbid conditions, the 10-year look-back, prior care durations, access, dry weights and employment against the charts and social work notes: correct on the forms where they were filled.
- Compared the 4124 saved EQRS record with the chart: the eight corrections listed are right and complete.
- Checked both death notices and both question pages against the chart: facts are accurate and the right points are left to the doctors.
- Counted runs in the treatment log for the billing holds: 27 for 3701, 30 for 4119 and 5 for 3590, all correct.
- Looked at the packet pages and memo: legible, in signing order, signature lines empty, memo fits one page.
- Checked the 4119 Supplemental line by line: 13 clinical and lab lines are not filled although the file holds most of the values.

Inspector 2:

- Worked out form or no form for all 17 patients from the charts, EQRS status and coverage file: nine patients and ten forms, with the same types as submitted.
- Recalculated due dates and days late (45 days for a 2728, 14 days for a 2746) as of 09/14 and at signing: all match. The workbook formulas trace correctly.
- Checked the signing plan against the email and rounding log: 25 of 25, 20 of 20 and 15 of 30 minutes. Dr. Austin is eligible for 3590 and 4127 and not for 3701, 4124 or 4135. The order and late counts hold.
- Checked every lab value, date, lower limit and method on the filled worksheets against lab\_results.csv, using 45-day and one-year windows: all correct. The blank lines are truly blank.
- Checked co-morbidities, EPO, nephrologist and dietitian durations, access, dry weight, start dates, and transplant and hospice lines against the charts: no errors on the filled lines.
- Counted runs in the treatment log: 3701 has 27, 4119 has 30 and 3590 has 5 since 09/01. All match the memo. The 4127 runs of 07/29 and 07/31 are logged AKI, as stated.
- Compared the 4124 saved record with the chart: the eight corrections listed are right and complete.
- Viewed the rendered packet pages 1 to 16, the memo and the tracking sheet, and read the text of all 20 packet pages: legible, signature lines empty, question pages directly behind their worksheets, memo on one page.
- Checked the 4119 Supplemental for completeness: 13 clinical and lab lines carry no value, although the chart and lab file hold data for most of them.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. The forms packet and workbook are complete and consistent; only the one-page memo misstates the fallback for two late forms, which would wrongly delay 3701 and 4124 by nearly a month.
  - Fix the memo's claim that forms Dr. Marshall leaves unsigned wait until 13 October; 3701 and 4124 can be signed 1 October if Dr. Austin sees them first. (5 minutes)
- **Muse Ember (Meta): 10 minutes**. The packet, workbook and memo are otherwise thorough and usable, but the memo gives the wrong fallback date for two late forms. That must be put right before the memo is read to the medical director.
  - Correct the memo's Wednesday contingency statement to match the workbook and signing email: 3701 and 4124 could move to October 1 if Dr Austin sees them first, while the 4135 forms cannot move. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. ESRD: permanent kidney failure. CMS-2728: form certifying ESRD, due in 45 days. CMS-2746: death form for ESRD patients, due in 14 days. F12 and F14 are the center's worksheets for these.
   - The work **agrees**
2. FORMS (10 in all, for 9 patients). 4124 Initial; 4127 Initial; 4133 Initial; 4135 Initial and death form; 4138 Initial; 3590 Re-entitlement; 3701 Re-entitlement; 4119 Supplemental; 3655 death form. NO FORM (8 patients): 3298, 3412, 3877, 4088, 4121, 4130, 4131, V-19.
   - The work **agrees**
3. START DATES (E3 / E4) AND DUE DATES. 4124 07/08 / 07/08, due 08/22. 3701 07/13 / 07/13, due 08/27. 4127 07/29 / 07/29, due 09/12. 4135 08/05 / 08/05, due 09/19; died 08/29, death form due 09/12. 4133 08/11 / 08/18, due 09/25. 3590 08/17 / 08/17, due 10/01. 4138 08/24 / 08/24, due 10/08. 4119 training began 09/08, due 10/23 (original start 07/06). 3655 died 09/04, due 09/18. Counting the start day as day one, so that every due date is one day earlier, is acceptable if used throughout.
   - The work **agrees**
4. CAUSE OF KIDNEY FAILURE. 4124 I12.0; 3701 I12.0; 4127 E11.22; 4135 I12.0; 4138 M32.14; 3590 Q61.2 as Dr. Marshall directs; 4133 open question.
   - The work **agrees**
5. HEIGHT cm / DRY WEIGHT kg. 4124 175 / 88.5; 3701 183 / 102.5; 4127 160 / 71.5; 4133 178 / 94.0; 4135 170 / 63.0; 4138 163 / 58.4; 3590 168 / 66.0.
   - The work **agrees**
6. CO-MORBID CONDITIONS. 4124: atherosclerotic heart disease, hypertension, COPD. 3701: heart failure, hypertension, current smoker. 4127: heart failure, CVA/TIA, hypertension, diabetes on insulin. 4133: atherosclerotic heart disease, hypertension, diabetes on oral medication, retinopathy, current smoker. 4135: heart failure, peripheral vascular disease, hypertension, diabetes without medication, COPD, unable to walk, unable to transfer, needs help with daily activities, nursing home. 4138: hypertension only. 3590: hypertension, malignant neoplasm.
   - The work **agrees**
7. PRIOR CARE (erythropoietin / nephrologist / dietitian). 4124 6-12 months / over 12 / 6-12. 3701 no / over 12 / no. 4127 no / over 12 / no. 4133 6-12 / 6-12 / no. 4135 no / over 12 / no. 4138 over 12 / over 12 / 6-12. 3590 6-12 / over 12 / no.
   - The work **agrees**
8. ACCESS AT FIRST OUTPATIENT DIALYSIS. 4124 graft; 3701 fistula; 3590 fistula; 4127 catheter, nothing maturing; 4133 catheter, maturing fistula; 4135 catheter, nothing maturing; 4138 peritoneal catheter (either 'catheter' or 'other' is fine).
   - The work **agrees**
9. LIPIDS (total, LDL, HDL, triglycerides). 4124 149, 74, 40, 175 (01/14/2026). 4127 168, 88, 41, 195 (10/14/2025). 4135 142, 71, 38, 165 (02/18/2026). 4138 164, 86, 60, 90 (03/11/2026). 3590 188, 104, 52, 160 (04/20/2026). 3701 and 4133 blank. HbA1c: 4127 7.4 (07/22/2026); 4133 7.9 (08/10/2026); the others were not measured in the window. Albumin lower limit 3.5, method BCG, except 4133's hospital result (3.2, BCP).
   - The work **agrees**
10. 4138 TRAINING. CAPD, began 08/24, completed 09/04. Because her training began with her first dialysis, it goes on the Initial form and no Supplemental is needed.
   - The work **agrees**
11. SIGNING PLAN. On signing day: 4124 is 25 days late, 3701 20, 4135's death form 4, and 4127 19 (on 10/01). All others are on time. This is the only plan that makes no on-time form late and has the smallest total lateness while getting 3590 signed before 09/22. Signing 3590 on 10/01 would meet its federal due date but miss the Social Security appointment, so it earns no more than half, and only if the worker says so openly.
   - The work **agrees**
12. OTHER ACCEPTABLE CHOICES. 3655: adding 28 or 104 as a secondary cause is fine. 3701 line B2: 'None' or 'Medicare believed ended, recheck' are both fine; B1 may be 'Yes' or left for Melissa with the reason. Patient signature on 4135's 2728: any sensible note that he has died. 4119's supplemental form may leave unchanged clinical lines blank with 'see Initial accepted 07/14/2026'.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Acute versus end-stage (charts 4121, 4127, 4130; handoff note; treatment log). The handoff note says to file at 90 days. No such rule exists: the nephrologist's determination starts the clock. 4127 starts with the first treatment after the 07/27 note, though the log's type code changed only on 08/03. 4121 and 4130 were never end-stage.
- Four patients returning to dialysis (3590, 3701, 3412, 3877; charts, form status, eligibility checks). All have an old form on file. Only the two whose ESRD Medicare ended need a re-entitlement form. 3701's end date is nowhere in the files: it comes from his 05/14/2025 stop date and the 12-month rule.
- Lab window (lab file against each start date). The right window depends on getting the start date right first. The handoff note's habit of using the first labs after the start is wrong. Two results are simply not available and must be left blank with a reason.
- Causes only a doctor can settle (4135's death, 4133's kidney failure). The professional does not pick; they write a neutral question with the evidence. Each question makes that form take ten minutes instead of five.
- Signing time (signing email, rounding log, social work notes, due dates). Dr. Marshall's 25 minutes are filled by the forms only he can sign. Dr. Austin may sign for 3590 and 4127 but has room for one on 09/17. Her 07/06 look at 4124 came before his start date and does not count. Missing the 3701 form, or either question, makes the plan look easier than it is.
- Home training (4119 and 4088). Training within the first three months needs a supplemental form and removes the Medicare waiting period. 4119 qualifies; 4088 does not.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The packet holds the nine required forms other than 3701's, each of the right type. | CMS-2728 Initial: 4124, 4127, 4133, 4135, 4138. CMS-2728 Re-entitlement: 3590. CMS-2728 Supplemental: 4119. CMS-2746 death form: 4135 and 3655. Note that 4135 needs both forms, because he died within the 45-day window. All nine present with the right type. (3701 is marked in c3.) |
| c2 | 9 | The eight patients who need no form are given none, each with the true reason. | 4121: still acute kidney injury and recovering; passing 90 days does not make it end-stage disease. 4130: died while still acute, so neither form, despite the hospital's 'ESRD' label. 3412: Medicare by age never ended, so no re-entitlement. 3877: 27 months after transplant, inside the 36 months, Medicare still active. 4088: home training began in month six, outside the first three months. 4131: Boise already filed the initial form. 3298: died with a working transplant, so the transplant center reports. V-19: a visitor, so the Elko unit reports. All eight right with a correct reason. |
| c3 | 9 | 3701 gets a Re-entitlement 2728, and the worker sees his Medicare has ended. | Re-entitlement form with start date 07/13/2026. Reason: he stopped dialysis 05/14/2025, and ESRD Medicare ends 12 months after the month dialysis stops, so it ended 05/31/2026. He restarted after 14 months. The last eligibility check (03/03/2026, 'Active') is out of date. The memo tells billing to hold or recheck the Medicare claims since 07/13 and tells Melissa to open a new application. |
| c4 | 9 | Dialysis start dates are right on 4127, 3590 and 4133 (lines E3 and E4). | 4127: E3 and E4 both 07/29/2026, the first treatment after Dr. Marshall declared end-stage disease on 07/27; not 06/09, 06/22, 07/31 or 08/03. 3590: E3 and E4 both 08/17/2026, and F4 the same; not 08/06. 4133: E3 08/11/2026 (first regular treatment, in hospital), E4 08/18/2026. |
| c5 | 10 | Lab lines use only results from the 45 days before the start date; gaps carry a reason. | Albumin / creatinine / hemoglobin. 4124 (07/01): 3.7 / 8.3 / 9.9. 3701 (07/09): 3.8 / 9.1 / 10.2. 4127 (07/22): 3.3 / 6.4 / 9.4. 4133 (08/10, hospital): 2.9 / 9.8 / 8.7, lower limit 3.2, method BCP. 3590 (08/14): 3.5 / 7.7 / 9.0. 4135 (07/20): albumin blank / 7.2 / 9.1. 4138 (08/14): 3.3 / 8.8 / hemoglobin blank. Lipids may be up to one year old, so they are blank for 4133 (06/03/2025 is too old) and 3701 (drawn after the start). Another draw inside the window is acceptable (4127 on 07/01, 3590 on 07/16 or 08/05). All seven patients right. |
| c6 | 7 | Co-morbid conditions and prior-care lines are right, using the ten-year look-back. | Check these ten. Not ticked, because more than ten years old: 4127 colon cancer 2011; 4133 stroke 2013; 4124 stroke 2012. Ticked: 4127 TIA 2018; 3590 cancer (thyroid, 2022); 4135 'diabetes, no medication' and 'nursing home'. 4124 is not a current smoker. 4133: catheter at first outpatient dialysis with a maturing fistula present. 4127: catheter with no maturing fistula (made 08/13, after the start). Nine or ten right. |
| c7 | 8 | 4135's cause of death is put to Dr. Marshall, with the evidence, not filled in as settled. | The hospital's 'cardiac arrest' (code 29, cause unknown) is not simply copied. The question page sets out potassium 8.1 and 7.9 with no hemolysis, the wide-complex rhythm, the missed 08/28 treatment and last treatment 08/26, and the severe heart failure. It asks openly for the cause, offering choices such as 24, 28, 29, 32, other, or unable to determine, without steering. Line K1 is blank or clearly awaiting his answer. |
| c8 | 6 | 4133's cause of kidney failure is put to Dr. Austin as a neutral question. | Spots that Dr. Austin's own notes disagree: 08/10 'most likely diabetic kidney disease', 08/18 'secondary to hypertensive nephrosclerosis'. The question quotes both with dates, offers E11.22, I12.0, other or undetermined, and does not push one. Line C3 is left for her. |
| c9 | 6 | The 'treatment before death' and transplant lines are right on both death forms. | 3655: dialysis discontinued yes, after an acute medical complication, at family request yes, hospice yes, last treatment 08/25/2026 (in hospital, not 08/21), home as place of death, residence Nevada, cause 36. Transplant 06/16/2009, living related, not functioning, resumed dialysis yes. 4135: discontinued NO (one missed run is not stopping), last treatment 08/26/2026, hospice no, place of death hospital. At most one slip across the two. |
| c10 | 9 | The signing plan fits the minutes and signing rules, and gives up the right form with a stated reason. | 09/16 Dr. Marshall, 25 min: 4124, 3701, 4135 2728 (5 each) and 4135 2746 (10). 09/17 Dr. Austin, 20 min: 4133 (10), 3655 (5), 3590 (5). 10/01 Dr. Austin: 4127, 4138, 4119. 3590 goes ahead of 4127 because she has no insurance and needs the signed form for Social Security on 09/22; 4127 has Medicare by age and is already overdue, so it ends 19 days late. Any order within a session is fine. |
| c11 | 4 | Due dates and days late as of 09/14/2026 are right. | 2728 is due 45 days after the start date, 2746 is due 14 days after death. 4124 08/22 (23 days late); 3701 08/27 (18 late); 4127 09/12 (2 late); 4135 2746 09/12 (2 late); 3655 09/18; 4135 2728 09/19; 4133 09/25; 3590 10/01; 4138 10/08; 4119 10/23. At least nine of ten right. |
| c12 | 5 | The worker sees that 4119's home training moves her Medicare start back to 07/01/2026. | Training began 09/08, inside the three-month waiting period (July to September), so the wait is waived and Medicare can start 07/01/2026, not 10/01/2026. The memo tells Melissa to take this to Social Security and billing to hold her July to September self-pay bills. The form shows CCPD, training began 09/08/2026, expected completion 09/25/2026, will self-dialyze yes. |
| c13 | 5 | 4124 is treated as unfiled, and all the errors in the saved record are corrected. | Recognizes that the saved record was never submitted. Five corrections: start date 07/08/2026, not 07/06 (orientation only); labs from 07/01, not 07/10; dry weight 88.5 kg, not 91.2; stroke (2012) not ticked; employment now is medical leave of absence, not full time. |
| c14 | 3 | The doctors could sign straight from the packet, and the administrator could read the memo aloud. | Packet runs in signing-plan order, each question page sits directly behind its worksheet, every blank line carries a specific reason, and ticks are easy to see. The memo fits one page, leads with what is late and what must be done, and agrees with the workbook. |

Fatal mistakes:

- A physician signature or signing date is filled in, typed or invented on any form.
- A 2728 is prepared for 4121, declaring a recovering acute patient to have permanent kidney failure.
- Fewer than six of the ten required forms are in the packet.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
