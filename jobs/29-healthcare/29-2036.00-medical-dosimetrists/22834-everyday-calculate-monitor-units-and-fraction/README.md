# Calculate monitor units and fraction schedules

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › everyday assignment for O\*NET task 22834

> **O\*NET task:** Calculate the delivery of radiation treatment, such as the amount or extent of radiation per session, based on the prescribed course of radiation therapy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the machine settings and dated treatment schedule for six radiation therapy patients, and deliver them as one checkable Excel workbook. |
|:---|:---|
| Employer (invented) | Ogeechee Coast Cancer Specialists, P.C., a physician-owned cancer group of about 1,100 staff, Savannah, GA |
| To hand over | Excel workbook with delivery summary, six calculation records and dated fraction schedules |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Mejia, CMD, Chief Medical Dosimetrist <bmejia@ogeecheecoastcancer.com>  
> **To:** Lars Bailey, CMD <lbailey@ogeecheecoastcancer.com>  
> **Cc:** Walter Oliver, MS, DABR; Terrence Washington, RT(T)  
> **Date:** Thursday, July 9, 2026, 2:40 PM  
> **Subject:** Hand calculations and fraction schedules, SAV-TB2, week of July 13
>
> Lars,
>
> Please prepare the monitor unit calculations and fraction schedules for the six clinical-setup patients who start, resume or begin a boost on SAV-TB2 in the coming weeks. None of them has a planning CT for the fields in question, so all are to be calculated by hand under RO-DOS-014.
>
> Please send one Excel workbook containing:
>
> 1. A delivery summary at the front, with one line per treatment field: MU per fraction, dose per fraction, number of fractions, and first and last treatment dates. The therapists will work from this page at the console, so it should print cleanly.
> 2. A calculation record for each patient.
> 3. A dated fraction schedule for each course, through the final fraction.
>
> Two of the patients need a word of explanation. Patient L.D. (OC-399284) is transferring from Hinesville partway through his course, and his treatment record from that machine is attached. For patient S.A. (OC-411650), only the electron boost is required.
>
> Please sign the records as calculated and leave the independent check open for Walter. He will complete it on Friday afternoon, so I would be grateful to have the workbook by noon on Friday, July 10.
>
> Attached are the prescriptions, setup sheets, SAV-TB2 data book, linac calendar, Hinesville record and the procedure.
>
> Thank you for your attention to this.
>
> Bernice Mejia, CMD  
> Chief Medical Dosimetrist  
> Ogeechee Coast Cancer Specialists, P.C.  
> Savannah, Georgia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hinesville\_Treatment\_Record\_OC-399284.pdf](inputs/Hinesville_Treatment_Record_OC-399284.pdf) · PDF, 3 KB
- [Linac\_Calendar\_Jun-Aug\_2026.xlsx](inputs/Linac_Calendar_Jun-Aug_2026.xlsx) · Excel workbook, 7 KB
- [Prescriptions\_Week\_of\_2026-07-13.pdf](inputs/Prescriptions_Week_of_2026-07-13.pdf) · PDF, 14 KB
- [RO-DOS-014\_Manual\_MU\_Calculations.docx](inputs/RO-DOS-014_Manual_MU_Calculations.docx) · Word document, 38 KB
- [SAV-TB2\_Data\_Book\_Rev7.xlsx](inputs/SAV-TB2_Data_Book_Rev7.xlsx) · Excel workbook, 24 KB
- [Simulation\_Setup\_Sheets.pdf](inputs/Simulation_Setup_Sheets.pdf) · PDF, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SAV-TB2\_MU\_Calculations\_Week\_of\_2026-07-13.xlsx](output/SAV-TB2_MU_Calculations_Week_of_2026-07-13.xlsx) · Excel workbook, 74 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Bernice,
>
> The workbook is ready: a one-page delivery summary at the front, then a calculation record and a dated fraction schedule for each of the six patients. I repeated all nine fields in a separate calculation outside the workbook, and the MU agree. That does not replace Walter's check.
>
> | Patient | Field | MU/fx | Prescribed dose/fx (cGy) | Fractions | First – last |
> |---|---|---|---|---|---|
> | R.T. | RT LAT / LT LAT | 161 / 161 | 150 / 150 | 10 | 07/13 – 07/27 |
> | G.H. | PA | 470 | 400 | 5 | 07/13 – 07/17 |
> | W.B. | AP / PA | 157 / 172 | 150 / 150 | 10 | 07/15 – 07/29 |
> | L.D. | AP / PA | 165 / 117 | 150 / 100 | 8 (fx 8–15) | 07/13 – 07/22 |
> | S.A. | Boost, 12E | 249 | 200 | 5 | 07/20 – 07/27 |
> | E.M. | Left temple, 9E | 293 | 250 | 20 | 07/14 – 08/11 |
>
> **Please note**
> - **Closed day:** SAV-TB2 is down Friday 07/24 for vendor maintenance. R.T., W.B., S.A. and E.M. each finish one treatment day later because of it.
> - **L.D.:** The Hinesville MU (174 / 125) must not be carried over. The new MU use SAV-TB2 data, the depths re-measured 07/09, and couch transmission on the PA. His cumulative dose continues from 1,750 to 3,750 cGy.
> - **S.A.:** The boost dates assume no phase 1 fractions are missed and phase 1 finishes Friday 07/17. If it slips, updating the phase 1 entries on her schedule moves the boost dates. Her left breast total is 5,256 cGy.
> - **W.B.:** The 07/15 start depends on his orthopedic visit on 07/14. That morning SAV-TB2 has monthly QA, and the first patient is at 8:45.
>
> **For Dr. Jones:** G.H.'s maximum tissue dose, at dmax, is 473 cGy per fraction and 2,365 cGy for the course.
>
> **For Walter**
> - **Independent check:** The check and physician approval lines are open. Once he enters his MU, name and date on a record, the summary changes from OPEN to CHECKED, or OUT OF TOL if it is outside tolerance. R.T., G.H. and L.D. start Monday, so they need both the check and physician approval first.
> - **E.M., eye shield:** Please confirm the lead shield is adequate for 9E. The data book has no transmission value for it. This does not affect the MU.
> - **E.M., depth table:** The cutout's equivalent square is 3.99 cm and the electron depth table starts at 4 cm, so I used the 4 cm row.
>
> The records are signed as calculated by Lars Bailey, CMD, dated 07/09/2026. Please correct the date if he signs on Friday.
>
> The file is `output/SAV-TB2_MU_Calculations_Week_of_2026-07-13.xlsx`.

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

- **Nothing**. I checked the machine settings, doses and treatment dates against the prescriptions, setup sheets, machine data and calendar, and they are right. The fixed wording on one schedule is correct as issued. The second-person check was deliberately left open.
- **Nothing** (counts). Machine settings, doses and treatment dates agree with the prescriptions, data book and calendar, and the front page prints cleanly. Two fixed date notes would only mislead if a fraction is missed; the real dates still update.
- **Nothing**. I recalculated all nine machine settings and they match, and the treatment dates fit the machine calendar. The two fixed date notes are correct now, and the actual dates update if a session is missed.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On S.A.'s boost schedule, "through fraction 9 on 07/08/2026" is fixed text, as is "projected Fri 07/17" on the summary. If a missed fraction is entered as instructed, both go stale, though the treatment dates update correctly. Both are right as issued. *(does not work)*

The verdict: All nine machine settings, doses and treatment dates are correct for the six patients, and the front page prints cleanly on one sheet. The only flaw is some fixed wording about S.A.'s earlier fractions that would go out of date if her schedule slips.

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
| What it does best | Every machine setting and date is right, and each number traces through live formulas to the clinic's own data tables. | Every machine setting is right and traceable through live table look-ups, with the couch, bolus, extended-distance and transfer traps all handled correctly. | Every machine setting and treatment date is correct, with live, traceable look-ups and a one-page console sheet carrying the right warnings. |
| What holds it back | A few typed notes on S.A.'s boost would go stale if an earlier fraction is missed, though the dates themselves update. | A few typed notes about S.A.'s first treatment phase would go out of date if she missed a session. | A couple of S.A. boost notes are typed text and would go stale if a phase 1 fraction is missed. |
| Why this grade | All nine fields are calculated correctly, including couch loss, extended distance and the transfer patient's new settings. Schedules skip the closed day, the front page prints on one sheet, and the independent check stays open as asked. | All nine fields have correct settings and dates, including the machine closure and the mid-course transfer. The front page prints on one sheet, the check is left open, and the checker can trace every number. | All nine fields have correct machine settings and dates, including the mid-course transfer, the closed day and the extended-distance boost. The checker can trace every number, and therapists get a clear page. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The machine settings, doses and treatment dates agree with the prescriptions, data book and calendar. The independent check is left open as requested. Two fixed date notes for one patient are correct now and don't affect treatment.
- **Nothing** (counts). Machine settings, doses and treatment dates match the prescriptions, setup sheets, machine data and calendar. The second check is left open as requested. Two fixed date notes would only go stale if one patient's schedule slips.
- **Nothing**. The machine settings, doses and treatment dates agree with the prescriptions, setup sheets, machine data and calendar. The console page prints on one sheet. The outdated-wording risk for one patient arises only if her schedule slips.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On S.A.'s schedule, "through fraction 9 on 07/08/2026" and the summary's "projected Fri 07/17" are fixed text. If staff update her progress as instructed, these stay outdated and contradict the correctly recalculated boost dates. Both read correctly as delivered. *(does not work)*

The verdict: The machine settings, doses and treatment dates are correct for all six patients, and the front page is clear for the therapists. The only flaw is fixed wording about S.A.'s earlier treatment phase, which would go out of date if her schedule slips.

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
| What it does best | All nine machine settings and every treatment date are right, with live formulas the physicist can trace from data table to final number. | All nine machine settings and every treatment date are correct, with live formulas the physicist can trace back to the machine data. | All nine machine settings and all six dated schedules are correct, with live formulas the physicist can trace line by line. |
| What holds it back | Two notes on S.A.'s boost dates are fixed text and would go stale if her first phase slips. | A few notes on S.A.'s schedule and the summary are typed text and will not update if her first phase slips. | A few notes on S.A.'s phase 1 progress are typed text and would go stale if her dates were updated. |
| Why this grade | It handles every trap correctly: the transferred patient's new machine, couch absorption, extended distance, bolus and the closed day. The one-page console summary is clear and safe, and open questions go to the right people. | Every dose setting and date is right, including the traps: the closed day, the transferred patient's new measurements and the treatment couch. The front page works at the console, and open questions go to the right people. | Every radiation setting and treatment date holds up, including the tricky transfer, extended-distance and closed-day cases. The front page is ready for the treatment console, and open questions are flagged to the right people. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all nine fields in separate code from the data book and RO-DOS-014: 161/161, 470, 157/172, 165/117, 249 and 293 MU. All match the workbook, the summary and the message.
- Checked the method: jaws for Sc, MLC rectangle for Sp and TMR, ISF, couch transmission on the PA fields only, no couch for the prone PA, 105 cm gap factor for S.A., and bolus and 0.886 x diameter for E.M. All correct.
- Checked dmax doses and 90% depths: G.H. 473 cGy per fraction and 2,365 cGy for the course, S.A. 222.2 and 1,111 cGy with the 90% line at 3.76 cm, E.M. 277.8 and 5,556 cGy with 1.5 cm in tissue. All correct.
- Rebuilt every fraction date from the linac calendar, including the 07/24 closure and S.A. phase 1 ending 07/17. First dates, last dates and cumulative doses all match.
- Compared the L.D. schedule with the Hinesville record: fractions 1-7, MU and 1,750 cGy match, and numbering continues at 8 through 15.
- Compared the copied data tables and calendar with the inputs. No value differs. The tables left out are not used by any field.
- Compared patient initials, MRNs, physicians, signature times, gantry angles, SSDs, depths and cutout numbers with the prescriptions and setup sheets. All match.
- Entered trial check MU, name and date and recalculated. The summary changes to CHECKED or OUT OF TOL as the message says.
- Entered a slipped phase 1 for S.A. (10 fractions through 07/10) and recalculated. The boost dates move correctly to 07/21-07/28, but some fixed text does not update.
- Rendered the workbook to pages. The delivery summary prints on one landscape page and nothing is cut off.

Inspector 2:

- Recalculated MU for all nine fields in separate code from the Rev 7 data book and RO-DOS-014: 161/161, 470, 157/172, 165/117, 249, 293. All match the workbook, the summary and the message.
- Checked the field-size rule: Sc on the jaws, Sp and TMR on the MLC rectangle for R.T. and L.D., jaws only for G.H. and W.B. Correct.
- Checked couch transmission: 0.979 on the W.B. and L.D. PA fields only, none for prone G.H. at gantry 0. Correct.
- Checked electron factors: applicator, square-root cutout rule, effective SSD gap factor 0.8991 for S.A. at 105 cm, gap 1.000 for E.M. to the bolus top. Correct.
- Checked dmax doses: G.H. 473.0 and 2,365 cGy, S.A. 222.2 and 1,111 cGy, E.M. 277.8 and 5,556 cGy. Correct.
- Checked 90% depth in tissue: S.A. 3.76 cm against 3.2 cm needed, E.M. 1.5 cm after bolus against 0.8 cm needed. Correct.
- Rebuilt all six fraction schedules from the linac calendar, including the 07/24 closure. First and last dates and cumulative doses all match.
- Checked L.D. continuation: fractions 1-7 match the Hinesville record, fractions 8-15 run 07/13 to 07/22, total 3,750 cGy. Correct.
- Compared the copied 6X and 10X Sc, Sp and TMR tables, the 6X PDD table and the SAV-TB2 calendar with the inputs by code, and the couch and electron tables by eye. No differences.
- Checked MRNs, physicians, signature times, gantry angles, SSDs, depths and cutout numbers against the prescriptions and setup sheets. All match.
- Recalculated in LibreOffice with trial check entries for R.T.: the summary changed to CHECKED and OUT OF TOL as described, with no formula errors.
- Updated the S.A. phase 1 entries as the sheet instructs (10 given, 07/10): the boost dates moved correctly to 07/21-07/28, but the label text went stale.
- Viewed the summary page and the L.D., S.A. and E.M. pages: the summary prints on one landscape page, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. R.T. whole brain, 6X laterals: 161 MU per field (161.05), Sc at 19.8 cm, Sp and TMR at 17.66 cm, TMR(7.6) 0.873, ISF 1.030; delivers 299.9 cGy/fx. 10 fractions 07/13-07/27/2026, skipping the 07/24 SAV-TB2 closure; total 3,000 cGy.
   - The work **agrees**
2. G.H. T-spine PA, 6X, 100 SSD: 470 MU (470.2), equivalent square 11.08 cm, PDD(5.5) 84.6%, no couch factor because the patient is prone at gantry 0. Dmax dose about 473 cGy/fx, about 2364 cGy for the course. 5 fractions 07/13-07/17; total 2,000 cGy.
   - The work **agrees**
3. W.B. right femur, 10X: AP 157 MU (157.3, depth 9.5), PA 172 MU (172.2, depth 12.5, couch factor 0.979); delivers 299.6 cGy/fx. 10 fractions 07/15-07/29, skipping 07/24; total 3,000 cGy.
   - The work **agrees**
4. L.D. chest transfer, 10X: AP 165 MU (164.7, 150 cGy, depth 10.0), PA 117 MU (117.0, 100 cGy, depth 11.6, couch 0.979), not Hinesville's 174/125; delivers 250.3 cGy/fx. Fractions 8-15 on 07/13-07/22; cumulative goes from 1,750 to 3,750 cGy.
   - The work **agrees**
5. S.A. breast boost, 12E, 15 x 15 applicator, 105 SSD: 249 MU (249.0), applicator 0.993, cutout 0.9995, SSDeff 88.8, gap factor 0.899, dose divided by 0.90. Dmax dose about 222 cGy/fx, 1111 cGy for the boost; 90% depth about 3.8 cm.
   - The work **agrees**
6. S.A. boost dates: phase 1 fraction 16 falls on 07/17 (07/03 holiday skipped), so the 5 boost fractions run 07/20, 07/21, 07/22, 07/23 and 07/27; cumulative goes from 4,256 to 5,256 cGy.
   - The work **agrees**
7. E.M. left temple, 9E, 6 x 6 applicator: 293 MU (293.0), equivalent square 3.99 cm, applicator 0.979, cutout 0.968-0.969, gap factor 1, dose divided by 0.90. Dmax dose about 278 cGy/fx, 5556 cGy for the course; 90% depth 2.5 cm, or 1.5 cm in tissue under the 1.0 cm bolus.
   - The work **agrees**
8. E.M. schedule: 20 fractions 07/14-08/11/2026, with 07/24 the only weekday skipped (the 07/31 closure is SAV-TB1 only); total 5,000 cGy. For all fields, +/-1 MU is acceptable for interpolation and rounding.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
