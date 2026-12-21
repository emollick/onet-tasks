# Prepare the PP09 field crew payroll report

[All jobs](../../../README.md) › [Farming](../../README.md) › [First-Line Supervisors of Farming, Fishing, and Forestry Workers](../README.md) › everyday assignment for O\*NET task 23362

> **O\*NET task:** Prepare and maintain time or payroll reports, as well as details of personnel actions, such as performance evaluations, hires, promotions, or disciplinary actions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a seven-person forestry crew's two-week payroll workbook from time punches, crew sheets and signed personnel forms, updating leave balances and the personnel log. |
|:---|:---|
| Employer (invented) | Piney Branch Forestry, LLC, Washington, DC |
| To hand over | Excel workbook (six-tab payroll report) |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Field Ops chat, Monday, April 20, 2026**
>
> **Denise Yoshida** 8:24 AM  
> Morning Thomas! 310 more trees in the ground on Saturday! Please tell the crew how proud we all are.
>
> **Denise Yoshida** 8:26 AM  
> When you get your coffee, could you put together the Field Crew 1 payroll report for PP09 (April 6 to 19)? The nursery's is already in, so yours is the last one I need. Same workbook as PP08, same six tabs, with the log carried forward and this period's items added.
>
> **Thomas Henderson** 8:31 AM  
> Will do. Is everything in the folder?
>
> **Denise Yoshida** 8:34 AM  
> Yes, all there:
> - time clock export
> - the crew sheets from Harold, Barbara, Christina and Minh
> - the signed personnel forms and leave requests
> - our pay rules
> - your PP08 report, for the layout and the opening balances
>
> **Denise Yoshida** 8:37 AM  
> It was a busy two weeks, with the rainout, Emancipation Day, Brandon starting and Jason moving up. So please go day by day. I key gross pay straight from the Summary tab and bill the planting contracts from Job Hours, so those two need to tie to the daily time.
>
> **Denise Yoshida** 8:39 AM  
> Just send me the one Excel file, payroll_report_PP09.xlsx. Put your name on the prepared line and leave the approval line for me. The payroll service closes at noon tomorrow for Friday's payday, so first thing Tuesday would be perfect. Thank you, you're the best!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [crew\_day\_sheets\_PP09.pdf](inputs/crew_day_sheets_PP09.pdf) · PDF, 82 KB
- [field\_pay\_and\_time\_rules.docx](inputs/field_pay_and_time_rules.docx) · Word document, 37 KB
- [payroll\_report\_PP08.xlsx](inputs/payroll_report_PP08.xlsx) · Excel workbook, 25 KB
- [personnel\_forms\_PP09.pdf](inputs/personnel_forms_PP09.pdf) · PDF, 67 KB
- [timeclock\_export\_PP09.csv](inputs/timeclock_export_PP09.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [payroll\_report\_PP09.xlsx](output/payroll_report_PP09.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Denise, the PP09 payroll report for Field Crew 1 is ready: `payroll_report_PP09.xlsx`. It has the same six tabs as PP08. The prepared line is filled in and dated 04/20/2026, and the approval line is blank for you.
>
> **Total gross pay is \$16,172.41.** The 531.50 worked hours match on Daily Time, Weekly Pay, Job Hours and Summary.
>
> | Employee | Worked hrs | OT hrs | Gross pay |
> |---|---|---|---|
> | Harold | 69.50 | 6.50 | \$3,047.63 |
> | Barbara | 66.50 | 0.00 | \$2,413.88 |
> | Christina | 82.00 | 2.00 | \$2,663.08 |
> | Minh | 89.50 | 9.50 | \$2,672.43 |
> | Jason | 83.75 | 3.75 | \$2,275.44 |
> | Samir | 67.00 | 0.00 | \$1,505.41 |
> | Brandon | 73.25 | 6.00 | \$1,594.54 |
>
> **Job hours for billing**
> - Oxon Run (26-104): 190.50
> - Watts Branch (26-107): 80.00
> - Ward 5 (26-110): 219.25
> - Fort Dupont (26-112): 31.75
> - Yard overhead (26-090): 10.00
>
> **Please confirm before you key it: Jason as acting lead on Friday, April 10.** Barbara left at 11:00 for her appointment, and her crew sheet says "Jason ran the truck from there." Rule 5 pays the differential on all hours worked that day, so I paid him 9.0 hours. If you don't count that as acting lead, clear his 9.00 in the Acting lead hrs column on Daily Time and delete log item 26-10. His gross drops by \$23.46 to \$2,251.98, and the total becomes \$16,148.95.
>
> **Pay items to know about**
> - **Samir:** He gets no Emancipation Day pay. His April 15 no call/no show was the last scheduled workday before the holiday, and it was unexcused.
> - **Brandon:** He is paid for his 6 hours on the holiday but gets no holiday pay, because he is seasonal.
> - **Minh:** He gets 6 worked hours plus 8 holiday hours for April 16. His raise to \$26.40 starts April 20, so it is not in this report.
> - **Jason:** He is paid \$22.50 for week 1 and \$24.75 from April 13, including his holiday pay.
> - **Rainout, April 9:** Minh, Jason, Samir and Brandon each get 1.75 show-up hours. Harold and Barbara worked 5 hours, so none is due.
>
> **Punches corrected from the crew sheets** (each is noted on Daily Time)
> - Jason had no OUT punch on April 7, so I used 4:00.
> - Samir punched out from home at 5:52 PM on April 10, so I used 4:30.
> - Barbara had no IN punch on April 13, so I used 7:00.
> - Brandon's double IN punch on April 8 made no difference to his time.
>
> The personnel log carries forward 26-01 to 26-06 and adds 26-07 to 26-16. Opening leave balances and year-to-date pay come from the PP08 closing figures.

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

- **Nothing**. Hours, pay rates, overtime, holiday pay, leave balances and log entries match the time clock, crew sheets, signed forms and pay rules. Gross pay and job hours tie to the daily time, so payroll can be keyed from it.
- **Nothing** (counts). Hours match the time clock and crew sheets, the pay rules are applied correctly, and the opening balances carry over. Gross pay and job hours tie to the daily time, so payroll can be keyed from it.
- **Nothing**. Every day's hours match the clock and crew sheets, the pay rules are applied correctly, and the summary and job hours tie to the daily time. Only Denise's own approval line is open, as she asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payroll report is ready to use: hours, pay, job totals, leave balances and the personnel log all match the time records and company rules. It also catches the easily missed extra pay Jason Bryant earned covering for his absent crew lead on April 10.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every punch, pay rule and personnel form is applied correctly, and the Summary and Job Hours tie by formula to the daily time. | Every tricky pay rule is applied correctly, and gross pay of \$16,172.41 and 531.50 job hours tie back to the daily time. | Every punch, differential, holiday and overtime rule is applied correctly, so gross pay and job hours tie exactly to the daily time. |
| What holds it back | It offers no short list of the judgment calls for Denise; she has to find them in the daily notes and the log. | Judgment calls, such as Jason's full-day lead pay and Samir's lost holiday pay, sit in row notes rather than being flagged up front for Denise. | Judgment calls, such as Jason's all-day lead pay and Samir's lost holiday pay, sit in row notes rather than being flagged up front. |
| Why this grade | Payroll can be keyed straight from it. Missing punches, the rainout, the holiday, the mid-period raise and acting-lead pay are all handled correctly, where most supervisors would slip on at least one. | Denise can key pay and bill contracts straight from it. The missed punches, rainout, holiday, mid-period promotion and unexcused absence are all handled correctly, where most supervisors would slip on at least one. | The pay period was full of traps: missed punches, a rainout, a holiday, a mid-period raise. This report handles all of them correctly in the required six-tab layout, where most supervisors would slip at least once. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Hours, rates, overtime, holiday and leave pay match the time clock, crew sheets, signed forms and pay rules, and totals agree across all tabs. The one judgement call follows the written rule and is clearly flagged.
- **Nothing** (counts). Hours match the time clock and crew sheets, pay follows the company's rules, and the totals agree across tabs. The one judgment call, Jason's lead pay, is clearly flagged with the alternative figure.
- **Nothing**. Hours, pay, job totals, leave balances and log entries agree with the punches, crew sheets, signed forms and pay rules. The one judgement call, Jason's lead pay, follows the written rule and is clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payroll report is accurate and ready to use: hours, overtime, leave, holiday pay and job billing all tie to the daily records. The one judgement call, \$23.46 for Jason covering as lead, follows the pay rules and is clearly flagged for confirmation.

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
| What it does best | Every tricky pay rule across two messy weeks is applied correctly, and gross pay and job hours tie to daily time through live formulas. | Every hour, rate, overtime and leave figure follows the pay rules, and the totals tie across all tabs through live formulas. | Every tricky pay item is handled by the written rules, and hours tie across daily time, weekly pay, job hours and summary. |
| What holds it back | The judgment call on Jason's acting-lead pay is flagged only in the message, though the workbook notes the basis for it. | The covering message is somewhat long and repeats details already noted in the workbook. | The cover message is fairly long, repeating details already noted in the workbook. |
| Why this grade | The pay, overtime, holiday, rainout and leave figures check out against the punches, crew sheets and rules. Most supervisors would slip somewhere in a period this messy; this can be keyed straight in, with one fair question flagged. | Pay and billing hours check out against the punches, crew sheets and rules, including the tricky holiday, rainout and mid-period raise cases. It flags the one real judgment call with its exact dollar effect. | Pay, hours, leave and log entries match the time clock, crew sheets and rules, with live formulas in last period's layout. It flags the one debatable payment and its exact dollar effect. Most supervisors would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rounded every punch in the clock export by the 7/8-minute rule and compared it with Daily Time: all match except the four missing, doubled or wrong punches, which follow the crew sheets and are noted
- Checked lunch deductions: correct, including no lunch on the rainout yard work and on the 4/16 straight-through shifts
- Compared job, spray and acting-lead hours with the 12 crew sheets: all agree; job totals are 190.50 / 80.00 / 219.25 / 31.75 / 10.00, which sum to 531.50
- Recomputed base pay, differentials, regular rate and half-time overtime premium by week for all seven employees: all lines agree, gross \$16,172.41
- Checked show-up pay (1.75 hrs at \$17.95 = \$31.41 for four people; none for Harold or Barbara): correct
- Checked holiday pay: Samir excluded for the unexcused 4/15 absence, Brandon excluded as seasonal, Minh paid 6 worked plus 8 holiday hours, Jason paid at \$24.75: correct
- Checked rate dates: Jason's raise applies from 4/13 and Minh's 4/20 raise is left out: correct
- Checked leave: openings equal PP08 closings, PTO accruals, sick accrual at hours/43, and usage match the leave forms
- Checked YTD: openings equal the PP08 YTD gross, and the new total is \$119,462.62
- Traced all formulas for range and row consistency, then recalculated in LibreOffice: no differences from the saved values
- Cleared Jason's 9.00 acting-lead hours as the message describes: his gross becomes \$2,251.98 and the total \$16,148.95, as stated
- Checked the personnel log: 26-01 to 26-06 carried forward unchanged, and 26-07 to 26-16 match the forms and crew sheets with no required entry missing
- Looked over the rendered pages: all six tabs are present and readable, the prepared line is filled in and the approval line is blank
- Checked the statements and figures in message.md against the workbook and inputs: all hold

Inspector 2:

- Rounded every clock punch by rule 2 and compared it with Daily Time: all rows match except the four punch problems, which follow the crew sheets and are noted.
- Checked the job split, spray hours and acting-lead hours on Daily Time against all 12 crew sheets: all agree. Each day's job hours add up to its worked hours.
- Checked lunch deductions, including the straight-through days on April 9 and April 16: correct.
- Recalculated weekly pay for all 7 employees (base, differentials, regular rate, half-time overtime premium, show-up, leave and holiday): total gross \$16,172.41, and every line matches.
- Checked holiday pay: Samir is excluded for the unexcused absence on April 15, Brandon is excluded as seasonal, Minh gets worked hours plus holiday pay, and Harold qualifies. All correct.
- Checked rates: Jason is paid \$22.50 then \$24.75 from April 13, Minh's raise is held to April 20, and Brandon is paid \$20.50. All correct.
- Checked show-up pay: 1.75 hrs x \$17.95 = \$31.41 for the four employees sent home. Harold and Barbara are correctly left out.
- Tied 531.50 worked hours across Daily Time, Weekly Pay, Job Hours and Summary, with job totals of 10 / 190.5 / 80 / 219.25 / 31.75: all tie.
- Compared Leave opening balances and year-to-date pay with the PP08 closing figures, and recalculated accruals at 4.62, 3.08 and hours/43: correct.
- Compared the personnel log with the signed forms, the crew sheets and rule 9: items 26-01 to 26-06 carry forward unchanged, and 26-07 to 26-16 are complete and accurate.
- Compared formula patterns with PP08 and recalculated the workbook in LibreOffice: ranges were extended correctly, there are no errors, and no values changed.
- Recalculated the message's alternative for Jason without the April 10 lead differential: a \$23.46 drop, to \$2,251.98 and a total of \$16,148.95. Correct.
- Viewed page images of Summary, Daily Time, Weekly Pay and Personnel Log: readable, the prepared line is filled in and the approval line is blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Crew gross pay is \$16,148.95: Cruz \$3,047.63; Greene \$2,413.88; Hart \$2,663.08; Hunter \$2,672.43; Bryant \$2,251.98; Weber \$1,505.41; Arnold \$1,594.54. Found week by week from rounded punches, differentials, half-time overtime premium, show-up pay and leave. A cent or two of rounding difference is fine.
   - The work **differs, and the work is right**: Adds \$23.46 for Bryant covering Greene on 4/10; rule 5 supports it, and the message flags it with the alternative.
2. Worked hours total 531.50: Cruz 69.50 (46.50 + 23.00); Greene 66.50 (33.50 + 33.00); Hart 82.00 (41.50 + 40.50); Hunter 89.50 (43.75 + 45.75); Bryant 83.75 (43.75 + 40.00); Weber 67.00 (35.00 + 32.00); Arnold 73.25 (27.25 + 46.00). Three punches come from crew sheets: Bryant out 4:00 on 4/7, Weber out 4:30 on 4/10, Greene in 7:00 on 4/13.
   - The work **agrees**
3. Overtime hours total 27.75: Cruz 6.50, Hart 2.00 (1.50 + 0.50), Hunter 9.50 (3.75 + 5.75), Bryant 3.75, Arnold 6.00; Greene and Weber none. Leave, holiday and show-up hours do not count toward 40. The premium is half the regular rate including differentials, e.g. Hart week 2 regular rate \$27.4538. Total premium \$355.65.
   - The work **differs, and the work is right**: Overtime hours match; premium is \$356.61, as Bryant's week 1 regular rate includes his 4/10 acting-lead pay.
4. Differentials total \$101.75: spray 29.0 hrs (Hart 10.0, Hunter 16.0, Bryant 3.0) at \$2.00, and acting lead 17.5 hrs (Hart, 4/13 and 4/14) at \$2.50.
   - The work **differs, and the work is right**: Adds 9.0 acting-lead hours for Bryant; the 4/10 sheet says he ran the truck after Greene left.
5. The 4/9 rainout gives Hunter, Bryant, Weber and Arnold 1.75 show-up hours each at \$17.95, \$31.41 apiece. Cruz and Greene worked 5.0 hours and get none.
   - The work **agrees**
6. Emancipation Day: 8 holiday hours each for Cruz, Greene, Hart, Hunter and Bryant. Weber gets none because of his unexcused absence on 4/15; Arnold gets none as a seasonal. Hunter and Arnold are also paid 6.0 worked hours. Bryant is paid \$22.50 in week 1 and \$24.75 in week 2 including the holiday; Hunter stays at \$25.50 because his raise starts 4/20.
   - The work **agrees**
7. Job hours: 26-090 10.00; 26-104 190.50; 26-107 80.00; 26-110 219.25; 26-112 31.75; total 531.50, equal to worked hours.
   - The work **agrees**
8. Closing balances (PTO / sick): Cruz 50.60 / 13.79; Greene 34.42 / 19.07; Hart 25.56 / 26.24; Hunter 25.80 / 12.99; Bryant 20.64 / 13.32; Weber 22.18 / 10.19; Arnold 0 / 1.70. The log carries forward 26-01 to 26-06 and adds Arnold's hire, Weber's 4/8 tardy, 4/15 no-show and 4/17 written warning, Bryant's promotion and pesticide card, Hart's acting-lead days, and Hunter's review and raise effective 4/20. Crew YTD gross is \$119,439.16.
   - The work **differs, and the work is right**: Balances and other log items match; YTD is \$23.46 higher and Bryant's acting-lead day is logged, both following rule 5.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
