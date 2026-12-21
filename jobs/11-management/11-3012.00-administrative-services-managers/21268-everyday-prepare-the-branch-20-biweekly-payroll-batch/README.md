# Prepare the Branch 20 biweekly payroll batch

[All jobs](../../../README.md) › [Management](../../README.md) › [Administrative Services Managers](../README.md) › everyday assignment for O\*NET task 21268

> **O\*NET task:** Oversee payroll functions, such as maintaining timekeeping information and processing and submitting payroll.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of raw time clock punches, correction forms, leave and personnel actions into a finished gross payroll batch for a building services branch. |
|:---|:---|
| Employer (invented) | Red Hills Facility Services, Inc., Tallahassee, FL |
| To hand over | Excel workbook with batch, adjustments and controls tabs |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Anderson <randerson@redhillsfacility.com>  
> **To:** Crystal Khoury <ckhoury@redhillsfacility.com>  
> **Date:** Monday, January 12, 2026, 8:20 AM  
> **Subject:** Branch 20 payroll, PP 2026-02: need the batch by 2:00 PM tomorrow
>
> Crystal,
>
> Brittany is out this week, so please prepare the Branch 20 hourly batch yourself. The period is PP 2026-02, December 28 through January 10, paid Friday, January 16.
>
> Attached:
>
> - Clock export for the period
> - Time correction forms
> - Leave and absence log
> - Personnel action notices
> - Hourly roster as of December 27
> - Payroll guide PR-04
> - Blank batch workbook
>
> Send me one completed Excel workbook, built on the blank, with all three tabs filled in: Batch, Adjustments and Controls. Name it BranchBatch_B20_PP2026-02.xlsx.
>
> Please hold to the following:
>
> 1. Follow PR-04 as written, including the order of the lines.
> 2. Every correction form and personnel action must appear on the Adjustments tab with its reference number. I check these against the forms.
> 3. Controls must be live formulas off the Batch tab, not typed totals. The one exception is figures that come from outside the batch, such as the clock hours and the roster count. The tie-out has to come to zero.
> 4. Gross wages only. Sharon's team at corporate runs taxes and deductions after we release.
>
> The clock export is raw punches. Nobody has rounded it, taken out meals or figured overtime.
>
> I will review it tomorrow afternoon and release it to Sharon Park by 4:00 PM. She funds from the gross on your Controls tab, so that number must be final when it reaches me.
>
> Regina
>
> Regina Anderson  
> Director of Administration  
> Red Hills Facility Services, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BranchBatch\_Blank.xlsx](inputs/BranchBatch_Blank.xlsx) · Excel workbook, 7 KB
- [ClockExport\_B20\_PP2026-02.csv](inputs/ClockExport_B20_PP2026-02.csv) · CSV table, 41 KB
- [LeaveLog\_B20\_PP2026-02.xlsx](inputs/LeaveLog_B20_PP2026-02.xlsx) · Excel workbook, 7 KB
- [PR-04\_Hourly\_Payroll\_Guide.docx](inputs/PR-04_Hourly_Payroll_Guide.docx) · Word document, 38 KB
- [PersonnelActions\_B20\_PP2026-02.pdf](inputs/PersonnelActions_B20_PP2026-02.pdf) · PDF, 7 KB
- [Roster\_B20\_2025-12-27.xlsx](inputs/Roster_B20_2025-12-27.xlsx) · Excel workbook, 10 KB
- [TimeCorrections\_B20\_PP2026-02.pdf](inputs/TimeCorrections_B20_PP2026-02.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BranchBatch\_B20\_PP2026-02.xlsx](output/BranchBatch_B20_PP2026-02.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Regina,
>
> The Branch 20 batch for PP 2026-02 is ready for your review. **Gross wages are \$65,110.45**, and the hours tie-out difference is 0.00.
>
> | Check | Result |
> |---|---|
> | Clock export, after rounding and meals | 3,126.25 hours |
> | Added by time corrections | 74.25 hours |
> | Hours worked in the batch (REG + OT) | 3,200.50 hours, including 110.75 OT |
> | Employees | 54 (53 on roster, plus 2 hires, less 1 on leave) |
>
> All 13 correction forms and 8 personnel actions are on the Adjustments tab by reference number. TC-3342 covers three employees, so it takes three lines.
>
> **One item to confirm before release**
> - **TC-3356 (employee 21467):** The form was signed 01/11, the day after the period closed. I entered it because it is signed and PR-04 sets no cutoff. If you disallow it, gross drops by \$65.45 to \$65,045.00.
>
> **Items that change someone's pay**
> - **Holiday not paid:** 20645, 21761 and 21863 had unexcused absences next to the holiday. 21931 had only 45 days of service.
> - **PTO short (21601):** 40 hours were requested against a balance of 26.50, so 13.50 hours are unpaid.
> - **Separations:** 20873 is paid 23.25 hours of unused PTO, \$363.86. 21863 (job abandonment) gets no payout, and the three no-shows are entered as LWP.
> - **Late raise (20715):** The batch includes \$63.66 retroactive pay for PP 2026-01, and this period is paid at \$18.50.
>
> **How I set it up**
> - PR-04 does not say how to order the pay codes within a job, so I used the order of its section 8 table, which matches the Controls tab.
> - The only typed figures on Controls are the clock hours, the roster count and the one leave of absence. Time corrections, new hires and separations count from the Adjustments tab, and everything else runs from Batch.
> - I added short source and check labels in column C of Controls, sections 3 and 4.
> - "Prepared by" shows Crystal Khoury, per your email.
>
> The file is output/BranchBatch_B20_PP2026-02.xlsx.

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

- **Nothing**. I rebuilt the payroll from the raw punches, forms, leave log and roster. Every line and the \$65,110.45 gross matched. All forms are listed, the totals are live formulas, and the tie-out is zero.
- **Nothing** (counts). I recalculated the payroll from the raw punches, forms and guide. All 360 lines and the \$65,110.45 gross matched. Every form is listed with its number, and the control totals are live and tie to zero.
- **Nothing**. I recalculated the whole payroll from the raw clock punches. All 360 lines and the \$65,110.45 total matched. Every form is listed with its number, and the check totals are live and come to zero.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payroll workbook is correct and ready to release: all 360 pay lines match a fresh calculation from the raw clock records, and gross wages are \$65,110.45. Every correction form and personnel action is listed, and the hours check comes to zero.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every worked-hours, overtime and differential line matched an independent recalculation from the raw punches, so the \$65,110.45 gross can be funded. | Every hour, overtime rate and differential matched my independent rebuild from the raw punches, so the \$65,110.45 gross can be funded as it stands. | Every hour, rate and dollar follows the payroll guide, and the \$65,110.45 gross matches an independent rebuild from the raw punches. |
| What holds it back | The clock-hours figure is typed with no shift-level workings, so the reviewer cannot trace it without redoing the rounding. | The late-signed correction form is explained only in a note on the Adjustments tab, so the reviewer could miss it. | The typed clock-hours figure has no supporting detail, so the reviewer cannot trace how the raw punches became 3,126.25 hours. |
| Why this grade | Payroll from raw punches has many traps: late raises, denied holiday pay, capped leave, blended overtime. This batch gets them all right, logs every form by number, and ties to zero. Most professionals would slip somewhere. | The payroll total is right to the cent, every form is logged with its reference number, and the checks are live and tie to zero. Most people doing this by hand would slip on at least one rule. | Recalculating all 450-odd shifts from the raw clock data gave the same hours, overtime rates and gross. Every form is listed with its reference, and totals are live and tie to zero. Most people would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated pay from the raw punches, forms and guide. All 360 lines and the \$65,110.45 gross matched. Every form is listed, the checks balance, and the one late-signed form is flagged with its dollar effect.
- **Nothing** (counts). I recalculated every pay line from the raw punches, forms and payroll guide. All lines and the \$65,110.45 gross matched. Every form and personnel action is listed, the totals are live, and the one late-signed form is flagged.
- **Nothing**. I recalculated the payroll from the raw clock punches, forms and guide. All 360 lines and the \$65,110.45 total matched. Every form is listed, the controls are live, and the one late-signed form is clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payroll batch is correct and ready to release: recalculating every line from the raw punches, forms and guide gives the same \$65,110.45 gross. Every correction and personnel action is listed, the hours tie to zero, and the one late-signed form is flagged.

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
| What it does best | Every one of the 360 pay lines and the \$65,110.45 gross matched my independent rebuild from the raw punches, forms and guide. | Every worked-hours, overtime and shift-differential line matches an independent rebuild from the raw punches, and the final gross of \$65,110.45 holds. | All 360 pay lines and the \$65,110.45 gross match an independent rebuild from the raw punches, forms, leave log and pay rules. |
| What holds it back | The late-signed correction form is flagged without mentioning that the form itself says to send it before the period closes. | It says no cutoff exists for the late-signed correction form, without mentioning that the form itself says to send it before the period closes. | The late-signed form is left for Regina to confirm, so the gross could still move by \$65.45 at her review. |
| Why this grade | The payroll total is right to the cent, every form and personnel action is logged by number, and the checks are live and tie to zero. Most experienced people would slip somewhere in rules this fiddly. | The payroll total is right, every form is traceable, the checks are live formulas, and the one doubtful item is flagged with its dollar effect. Most people doing this by hand would slip somewhere. | Payroll this intricate usually comes back with a few pay errors. This one is right to the cent, lists every form by number, uses live checking formulas, and clearly flags the one decision the boss must make. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole batch independently from the raw clock export, forms, leave log, roster and PR-04 (rounding, meals, double swipes, OT by hour order, differentials). All 360 lines match on hours, rate and amount, and gross is \$65,110.45.
- Clock hours from complete rows: 3,126.25. Corrections: +74.25. Worked: 3,200.50. The tie-out difference is 0.00, as stated.
- OT and regular rates to four decimals by employee and week: every OT line matches.
- Holiday eligibility (scheduled day, 60 days, shift before and after): only 20645, 21761, 21863 and 21931 are denied, as reported.
- PTO cut for 21601 (26.50 PTO, 13.50 LWP), PTX for 20873 (23.25 h, \$363.86) and RET for 20715 (\$63.66) are all correct.
- All 13 correction forms (TC-3342 on three lines), 8 personnel actions and 2 double swipes are on Adjustments, with the right reference, date and hours.
- Line order is employee, week, job, pay code. There are no duplicate keys, and shifts are combined as PR-04 section 9 requires.
- Controls formulas traced: pay-code and job totals, tie-out and headcount are live. Typed figures are limited to clock hours, roster count and leave of absence, as the message says.
- Headcount: 53 + 2 - 1 = 54, with 2 separated. Agrees with the Batch tab.
- Message claim on TC-3356: removing it lowers gross by \$65.45 to \$65,045.00. Correct.
- Compared with the blank workbook: the three tabs, headings and labels are intact and the file name is right. Pages viewed (1, 10, 11, 12) are readable.

Inspector 2:

- Rebuilt the batch independently in code from the clock export, forms, leave log, roster and PR-04: all 360 batch lines match on hours, rate and amount. Gross is \$65,110.45.
- Clock hours for complete rows came to 3,126.25, time corrections to +74.25, and REG + OT to 3,200.50 (110.75 OT). The tie-out difference is 0.00.
- Rounding, short meals, missing meals, double swipes and meal-worked forms were all applied as PR-04 says.
- OT by order worked, regular rate and OT rate to four decimals, and SD2/SD3 set by rounded shift-in all match.
- Holiday eligibility: only 20645, 21761, 21863 and 21931 lose HOL among rostered staff scheduled that day. The batch agrees.
- PTO cap for 21601 (26.50 paid, 13.50 LWP, latest dates first), PTX for 20873 (23.25 h, \$363.86) and RET for 20715 (\$63.66) are all correct.
- All 13 correction forms (TC-3342 on three lines) and all 8 personnel actions are on Adjustments with the right reference, date and hours. Both dropped rows are there too.
- Batch lines are sorted by employee, week, job and pay code with no duplicates. The blank's labels and layout are unchanged.
- Controls formulas are live, with correct ranges. Only the clock hours, roster count and leave of absence are typed. Headcount is 54.
- Message claims checked, including the TC-3356 effect of \$65.45 (to \$65,045.00). All hold.
- Page images of the first Batch page, the Adjustments tab and the Controls tab are readable, with no cut-off figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Gross wages for the batch are \$65,110.45 for 54 employees (53 on roster + 2 new hires - 1 on leave of absence, 21396). A few cents of rounding difference is acceptable.
   - The work **agrees**
2. Hours worked are 3,200.50: REG 3,089.75 (\$51,281.20) and OT 110.75 (\$2,968.15). Tie-out: 3,126.25 from complete clock rows + 74.25 net from time corrections = 3,200.50, difference 0.00. SD2 is 1,560.75 hours (\$936.45) and SD3 is 1,313.75 hours (\$1,313.75).
   - The work **agrees**
3. OT is paid at base + half the regular rate with shift differential included. Example: 20715, week 2, 48.00 hours at \$18.50, regular rate \$19.4333, OT rate \$28.2167, 8.00 OT hours at job 2022 = \$225.73.
   - The work **agrees**
4. Holiday pay is 324.00 hours (\$5,376.20). It is not paid to 20645 (unexcused 12/31), 21761 (unexcused 1/2), 21863 (no-show 12/31 and 1/2) or 21931 (hired 11/17/2025, under 60 days).
   - The work **agrees**
5. PTO is 134.50 hours (\$2,188.38). Employee 21601 asked for 40.00 hours against a 26.50 balance, so 13.50 go to LWP (5.50 on 1/8, 8.00 on 1/9). Total LWP is 61.50 hours at zero. BRV is 24.00 hours (\$378.00) and JUR 16.00 hours (\$240.80).
   - The work **agrees**
6. Employee 20873 resigned with three weeks' notice and is paid out 31.25 - 8.00 = 23.25 hours x \$15.65 = \$363.86 PTX. Employee 21863 abandoned the job and gets no payout.
   - The work **agrees**
7. Employee 20715 is owed retro pay of \$63.66: \$0.75 x 80.00 (REG 72 + HOL 8) + 1.5 x \$0.75 x 3.25 OT hours. All PP 2026-02 hours are paid at \$18.50.
   - The work **agrees**
8. Hours worked and gross by job: 2011 860.75 / \$16,742.72; 2014 777.75 / \$14,798.06; 2018 861.75 / \$17,891.95; 2022 354.00 / \$7,605.11; 2026 298.25 / \$6,019.97; 2090 48.00 / \$2,052.64. Three shifts move job by correction form: TC-3338, TC-3351 and TC-3358.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
