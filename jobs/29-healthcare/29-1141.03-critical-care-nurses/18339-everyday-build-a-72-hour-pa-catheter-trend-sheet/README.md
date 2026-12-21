# Build a 72-hour PA catheter trend sheet

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Critical Care Nurses](../README.md) › everyday assignment for O\*NET task 18339

> **O\*NET task:** Compile and analyze data obtained from monitoring or diagnostic tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn three days of ICU monitor, lab and infusion data for one heart attack patient into a calculated trend workbook and a one-page summary for two doctors. |
|:---|:---|
| Employer (invented) | Calumet Bend Critical Care Associates, S.C., Chicago, IL |
| To hand over | Excel trend workbook with charts and a one-page Word summary |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Jin Kelley, RN, CCRN  
> **From:** Christina Fields, RN, Lead Nurse, Calumet Bend Critical Care Associates  
> **Cc:** Dr. Vincent Kaplan; Alice Lewis  
> **Date:** Wednesday, June 17, 2026  
> **Re:** 72-hour PA catheter trend sheet, Carlos Greene, ICU-05 at St. Florian
>
> Jin,
>
> Mr. Greene is first on tomorrow's 07:00 case call with Dr. Kaplan and Dr. Rojas (cardiology). I need his trend sheet, June 14 08:00 through this morning's 08:05 set. All 16 cardiac output sets go in.
>
> St. Florian sent the monitor export, the cardiac output record, labs, pump history and the course summary. Our house rules are in the folder too. Follow them for which values to use and how to calculate.
>
> Send me two things:
>
> 1. **The trend workbook (.xlsx).** The flowsheet with measured values, calculated values and infusions for every set, the MAP-below-goal hours, and trend charts. Leave the formulas live so Dr. Kaplan can check a number.
> 2. **A one-page summary (.docx)** to sit on top of it. Both doctors will read this page first, and may read only this page.
>
> The summary needs to answer what Dr. Kaplan asked me this morning:
>
> - How did the shock picture change over the 72 hours? When did it turn, and which numbers moved first?
> - How did the numbers move as the drips were changed?
> - Can we use PA diastolic in place of the wedge on him from here? He would like to stop wedging with every set if the numbers support it.
>
> Include anything about the data they should know before leaning on a number. Leave treatment recommendations out. They will settle the plan on the call.
>
> Alice prints the packets at 06:30, so set both files up to print cleanly, the flowsheet on landscape letter. Have them back to me (cfields@calumetbendcca.com) by end of day.
>
> Christina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ICU\_course\_summary\_Greene.pdf](inputs/ICU_course_summary_Greene.pdf) · PDF, 5 KB
- [PA\_trend\_sheet\_house\_rules.docx](inputs/PA_trend_sheet_house_rules.docx) · Word document, 37 KB
- [infusion\_pump\_events\_ICU05.xlsx](inputs/infusion_pump_events_ICU05.xlsx) · Excel workbook, 8 KB
- [lab\_results\_Greene\_0614-0617.csv](inputs/lab_results_Greene_0614-0617.csv) · CSV table, 27 KB
- [monitor\_trend\_ICU05\_15min.csv](inputs/monitor_trend_ICU05_15min.csv) · CSV table, 17 KB
- [thermodilution\_CO\_record.pdf](inputs/thermodilution_CO_record.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Greene\_ICU05\_PA\_summary\_0614-0617.docx](output/Greene_ICU05_PA_summary_0614-0617.docx) · Word document, 40 KB
- [Greene\_ICU05\_PA\_trend\_workbook\_0614-0617.xlsx](output/Greene_ICU05_PA_trend_workbook_0614-0617.xlsx) · Excel workbook, 104 KB

Greene\_ICU05\_PA\_summary\_0614-0617.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Greene_ICU05_PA_summary_0614-0617.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Christina,
>
> Mr. Greene's trend workbook and one-page summary are ready. All 16 cardiac output sets are in, and the formulas are live.
>
> **Dr. Kaplan's three questions**
> - **Shock picture:** Low output and high wedge improved steadily from June 14 to the morning of June 16. It then turned to low vascular tone between 08:00 and 14:10 that day. SVR and temperature moved first. MAP first fell below 65 at 19:00, and lactate was above range by 20:05.
> - **Drips:** Cardiac index kept rising as dobutamine was cut, while SVR and MAP fell. At this morning's set MAP was 68 and lactate was down to 2.8. The vasoactive score was still 16.3, the same as at 02:00, so total support had not dropped.
> - **PA diastolic for the wedge:** The numbers don't support it. The gap was 2 to 3 through June 16 08:00, then 5 to 9. PA diastolic rose while the wedge did not.
>
> **MAP below 65:** 2.0, 0 and 5.25 hours for the three 24-hour blocks. Five rows were left out of each block for arterial line messages.
>
> **Know before the call**
> - The last set will be about 23 hours old by 07:00. You may want current drips and pressures from St. Florian.
> - There is no wedge for June 15 20:00 and no SvO2 for June 15 04:00. Those cells, and anything calculated from them, are blank.
> - The summary says the evening findings on June 16 fit infection. That is my reading of the record. Cultures were still pending.
> - The house rules don't name a source for temperature, so I used the monitor's blood temperature.
>
> **For Alice**
> - Print the summary, then only the five dark blue tabs of the workbook, which make 7 landscape letter pages. The flowsheet is the first two. Printing the whole workbook gives about 24 pages.
> - I checked the page layout in LibreOffice, not Word or Excel, so a quick print preview is worthwhile.
>
> I can't send email from here, so please pick the files up from the output folder.
>
> Files are in /work/output:
> - Greene_ICU05_PA_trend_workbook_0614-0617.xlsx
> - Greene_ICU05_PA_summary_0614-0617.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 8 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures I checked match the hospital records and house rules, and all three questions are answered correctly. The lung-resistance remark and chart label are loosely worded, but the true figures are shown and no decision would change.
- **Nothing** (the middle answer). It answers all three questions correctly, follows the house rules and prints cleanly. The lung-resistance remark and one chart label are loosely worded, but the true figures are shown and the advice to keep wedging stands.
- **8 minutes**. The figures, calculations and main answers hold up against the hospital records, and it prints properly. One sentence on the page the doctors read first misses a rise in lung vessel resistance, so it should be corrected.
  - Correct the sentence saying lung vessel resistance gives no warning: it rose from 139 to 188 as the gap widened. Change it in the summary and the workbook's wedge page. (8 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Replace the summary's PVR sentence: still under 250, but up from 139 to 188 as the gap widened from 3 to 9; check against the workbook and keep one page.
- **8 minutes** (counts). Replace the summary's last PVR sentence: still under 250, but up from 139 to 188 since June 16 08:00 as the gap widened; check against the workbook and one-page fit.
- **10 minutes**. Rewrite the sentence in the summary and the matching workbook note to say PVR rose from 139 to 188 as the gap widened, though still under 250.

**Confirmed mistakes**

Mistakes that matter:

1. The summary says lung vessel resistance (PVR) stayed under 250 and so "gives no warning" of the gap between PA diastolic and wedge. It actually rose by about a third, 139 to 188, in step with the gap. The doctors should be told that. *(reasoning or advice)*

Slips that would do no harm:

1. The charts page labels its dotted line, June 16 at 19:00, as when mean blood pressure was "first under 65". It had already been under 65 for two hours on June 14, so the label should say "under 65 again". *(wording)*

The verdict: The calculations match the source records, and the one-page summary clearly answers all three of the doctor's questions. Its main fault is saying lung vessel resistance gave no warning as PA diastolic and wedge separated, when it rose by about a third.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It applies the house rules correctly across all 16 sets and answers each of the doctor's three questions plainly, with the supporting figures beside them. | It follows every house rule for choosing values, and gives a clear, well-supported "no" on replacing the wedge with PA diastolic. | All 16 sets follow the house rules with live, traceable formulas, and the one-page summary answers each of Dr. Kaplan's questions directly. |
| What holds it back | It tells the doctors lung vessel resistance gives no warning of the widening gap, when that resistance rose about a third alongside it. | It tells the doctors PVR gives no warning of the widening gap, when PVR rose by about a third alongside it. | It tells the doctors lung vessel resistance gives no warning of the widening gap, when it rose by about a third alongside it. |
| Why this grade | The numbers, the timing of the turn and the answer on the wedge are right, traceable and ready to print. The lung resistance remark is misleading but does not change the correct advice to keep wedging. | All three of the doctor's questions are answered correctly on one page, backed by a checkable, print-ready workbook. The wrong remark about lung vessel resistance misses a useful clue but does not change the safe conclusion. | The numbers, data traps and main answers are right: shock changed type on June 16, and the wedge is still needed. One supporting remark on lung resistance misleads, but the conclusion stands. Most nurses would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The readings I checked match the hospital records and follow the house rules, and all three questions are answered. The mislabelled "first under 65" misleads nobody: the chart, hours table and summary count the earlier low spell.
- **Nothing** (counts). The figures match the hospital records and house rules, and all three questions are answered clearly. The "first under 65" label is loose, but the hours table and chart beside it plainly show the earlier low spell.
- **Nothing**. The figures I checked match the hospital records, all three questions are answered, and it prints cleanly. The "first under 65" label is loose, but the chart title and hours table show the earlier low spell, so nobody is misled.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The charts page labels June 16 at 19:00 as when mean blood pressure was "first under 65", and the cover message says much the same. It had already been under 65 for two hours on June 14, so it should say "under 65 again". *(wording)*

The verdict: The trend sheet and one-page summary are accurate, follow the house rules and answer all three of the doctor's questions clearly. The only slip is a chart label calling the June 16 low blood pressure the first, when the workbook itself shows an earlier spell.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Answers all three of the doctor's questions with correct, house-rule numbers, live traceable formulas, and a clear evidence-backed "no" on replacing the wedge. | It answers all three of the doctor's questions with correct, traceable numbers, including a firm, well-supported no on replacing the wedge with PA diastolic. | It follows every house rule with live, traceable formulas and gives a clear, evidence-backed no on replacing the wedge with PA diastolic. |
| What holds it back | The one-page summary is dense with small type and many figures, and one chart label wrongly calls June 16 the first low blood pressure. | The one-page summary is dense with small type and many figures, so a doctor must work to absorb it quickly. | The one-page summary is packed with small type and many numbers, and June 16 is mislabelled as the first low blood pressure. |
| Why this grade | Every tricky data rule was followed, the turn from weak heart to low vessel tone is correctly timed, and the limits are stated plainly. Most nurses would miss something here; the only slip is a harmless label. | All 16 sets follow the house rules with live formulas, the shift in the patient's shock is dated correctly, and data gaps are disclosed. The only confirmed slip is one harmless label. Most nurses would deliver less checking and analysis. | All 16 sets are handled by the rules, the doctors' three questions get direct, correct answers, and data gaps are disclosed. Only a harmless wording slip and a dense page count against it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 295 monitor rows and all 59 pump events in the workbook with the source files: no differences.
- Re-derived cardiac output averaging for all 16 sets (bad curves out first, then the 10% from median rule). The five dropped injections and all the means are right.
- Checked monitor row choice, including the next clean row for 06/14 16:00 and 06/16 02:05, and arterial and mixed venous gas matching: right.
- Checked CI, SV, SVI, SVR, SVRI, PVR, cardiac power output, PAPi, PA diastolic minus wedge, DO2I, O2 extraction, estimated Fick CI and vasoactive score formulas against the house rules: right, unrounded and live, with blanks left where a value is missing.
- Recounted MAP under 65 by block: 8, 0 and 21 rows, which is 2.0, 0 and 5.25 h, with 5 rows left out of each block. This matches.
- Checked infusion doses and ventilator settings at each set time against the pump history and course summary: right.
- Checked the summary's table, percentages, dates, gap values (2 to 3, then 5, 7, 8, 9, 8), labs, echo and culture statements against the inputs: they match.
- Viewed the summary page and workbook pages 1 to 10. The summary fits one page, the flowsheet is landscape letter on two pages, the five main tabs make 7 pages, and nothing is cut off.
- Checked chart ranges and missing-value handling: ranges are right and missing values show as gaps.

Inspector 2:

- Cardiac output averaging, all 16 sets: the bad-curve and 10% outlier rules are applied correctly. The same five injections drop out, and every set keeps three.
- Monitor row matching, including the next clean row at 06/14 16:00 and 06/16 02:05: correct for all sets.
- Lab matching by collection time, using co-oximeter tHb, with the clotted SvO2 left blank: correct.
- Infusion doses at each set time, checked against the pump history: correct, including norepinephrine off at 06/16 20:05 and vasopressin only at the last set.
- Calculated values (BSA, CI, SV/SVI, SVR/SVRI, PVR, power output, PAPi, DO2I, extraction, Fick CI, vasoactive score): they follow the house rules. Both 16.3 scores are right.
- MAP under 65, recounted from the CSV: 8, 0 and 21 rows, which is 2.0, 0 and 5.25 h, with 5 ABP INOP rows left out of each block. This matches.
- Source tabs against inputs: all 295 monitor rows and 59 pump rows are identical. The gases, other labs and vent settings also match.
- Formulas: live and traced back to the source tabs, with no error values.
- PA diastolic minus wedge: 2 to 3 at ten paired sets, then 5, 7, 8, 9 and 8. This matches.
- Summary statements on drips, events, echo, infection work-up and timing: checked against the course summary, pump history and labs. They are supported.
- Print check in LibreOffice: the summary is one letter page. The workbook is 24 pages, with the flowsheet on two landscape letter pages. This is as the message says.
- Page images of the summary, flowsheet, MAP tab and charts: readable, with no overlaps, and range shading is correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BSA (Mosteller, 178 cm, 92.0 kg) = 2.13 m2, fixed. All 16 sets keep three injections. Dropped: 06/14 08:05 #3 (3.94), 06/14 16:00 #1 (marked), 06/15 04:00 #2 (5.31), 06/16 14:10 #2 (marked), 06/17 02:00 #4 (7.79).
   - The work **agrees**
2. CO (L/min) by set: 3.21, 3.59, 4.00, 4.19, 4.39, 4.49, 4.71, 4.81, 4.90, 4.91, 5.18, 5.72, 6.31, 6.58, 6.81, 6.48. CI: 1.51, 1.68, 1.87, 1.96, 2.06, 2.11, 2.21, 2.25, 2.30, 2.30, 2.43, 2.68, 2.96, 3.09, 3.19, 3.04.
   - The work **agrees**
3. SVR (dynes) by set: 1295, 1180, 1101, 1088, 1058, 1069, 1052, 1065, 1045, 1026, 941, 811, 659, 693, 634, 716. The 06/14 16:00 and 06/16 02:05 sets use the 16:15 and 02:15 monitor rows because the nearest row has an ABP INOP.
   - The work **agrees**
4. Pattern: cardiogenic shock at the start (CI 1.51, PCWP 26, SVR 1295, SvO2 49, lactate 5.2, CPO 0.47), recovered by 06/15-06/16 02:05 (CI 2.2-2.3, PCWP 16-18, lactate 1.4-1.9), then high-flow, low-resistance (distributive, septic-looking) picture, with CI 3.19, SVR 634, SvO2 71, lactate 3.3 at 06/17 02:00. CPO was 0.64 at 12 h, above the 0.6 call-back line.
   - The work **agrees**
5. The turn shows at the 06/16 14:10 set, with an early drift at 08:00. SVR had fallen 1026 to 941 to 811 and CI risen 2.30 to 2.43 to 2.68 although dobutamine was halved from 5 to 2.5; HR 101, T 38.1, SvO2 68. MAP was still 66 and lactate 1.6. MAP under 65 and lactate over 2.0 at a set came only at 20:05 (MAP 60, SVR 659, lactate 2.3). CXR consolidation, bandemia, procalcitonin 6.8 and gram-negative rods fit but cultures are pending.
   - The work **agrees**
6. PA diastolic cannot replace the wedge now. PAD minus PCWP was 2-3 mmHg on every paired set through 06/16 08:00, then 5, 7, 8, 9, 8. PAD rose 18 to 22 while PCWP stayed 13-15, so PAD would wrongly suggest rising filling pressure. The 06/15 20:00 wedge was not obtained: PCWP, PVR and the gradient stay blank.
   - The work **agrees**
7. MAP under 65, rows without an ABP INOP: block 1 (from 06/14 08:00) 8 rows = 2.0 h; block 2 0 rows = 0 h; block 3 (from 06/16 08:00) 21 rows = 5.25 h. Five of 96 rows are left out in each block.
   - The work **agrees**
8. Vasoactive-inotropic score by set: 12.0, 18.0, 18.0, 15.9, 13.7, 11.5, 10.4, 9.3, 7.2, 5.0, 4.0, 2.5, 2.5, 10.9, 16.3, 16.3 (norepinephrine mcg/min divided by 92 kg). Estimated Fick CI is within about 11% of thermodilution through 06/16 14:10 and reads 9-18% high after that as assumed VO2 fits less well. SvO2, O2ER and Fick are blank at 06/15 04:00 (clotted specimen).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
