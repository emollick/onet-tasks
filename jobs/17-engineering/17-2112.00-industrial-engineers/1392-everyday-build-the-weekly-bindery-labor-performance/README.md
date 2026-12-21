# Build the weekly bindery labor performance workbook

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1392

> **O\*NET task:** Develop manufacturing methods, labor utilization standards, and cost analysis systems to promote efficient staff and facility utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel workbook that measures a print bindery's labor and machine hours against standard, explains the cost variances, and issues the first weekly report. |
|:---|:---|
| Employer (invented) | Carillon Print Services, Dayton, OH |
| To hand over | Excel workbook with weekly report page, operation review page, data sheets and instructions |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: nothing, 30 minutes, 37 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Arnold, Director of Industrial Engineering  
> **To:** Katherine Snyder, Industrial Engineer  
> **Cc:** Gary Ferguson, Bindery Superintendent; Brian Young, Production Analyst  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** Dept 420 weekly labor performance and cost workbook
>
> Katherine,
>
> Procedure IE-014 Rev C took effect for Bindery and Finishing on June 29, and the department now needs the reporting system that goes with it. Please build the weekly labor performance and cost workbook for Department 420 and issue the first report from it, for the week ending July 12.
>
> The report page goes to Dennis Austin and is to be reviewed with Gary at the production meeting on Friday, July 17. It should follow Section 7 of the procedure. Please include on that page a few lines of comment giving the main causes of the week's results and the points you would have Gary and Planning act on first.
>
> Brian will run the workbook each Monday from then on. He will paste in the three weekly exports (labor tickets, timekeeping and equipment schedule) and the current roster, and the report should recalculate without further work. Please allow for up to 3,000 tickets in a week, and for changes to standards, which he will add to the standards sheet as they are released. The bindery office has Excel 2019, and macros are blocked on plant computers. Include a short instruction sheet for him.
>
> Attached are the procedure, the standards master, the reference tables (work centers, equipment, activity codes and roster) and the three exports for the week.
>
> Please send me the finished workbook as a single .xlsx file by noon on Thursday, July 16.
>
> Regards,
>
> Folake Arnold  
> Director of Industrial Engineering  
> Carillon Print Services  
> farnold@carillonprintservices.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dept420\_Labor\_Standards\_Master.xlsx](inputs/Dept420_Labor_Standards_Master.xlsx) · Excel workbook, 8 KB
- [Dept420\_Reference\_Tables.xlsx](inputs/Dept420_Reference_Tables.xlsx) · Excel workbook, 11 KB
- [EquipmentSchedule\_WE2026-07-12.csv](inputs/EquipmentSchedule_WE2026-07-12.csv) · CSV table, 2 KB
- [IE-014\_Labor\_Measurement\_and\_Reporting\_RevC.docx](inputs/IE-014_Labor_Measurement_and_Reporting_RevC.docx) · Word document, 39 KB
- [LaborTickets\_WE2026-07-12.csv](inputs/LaborTickets_WE2026-07-12.csv) · CSV table, 159 KB
- [Timekeeping\_WE2026-07-12.csv](inputs/Timekeeping_WE2026-07-12.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dept420\_Weekly\_Labor\_Report\_WE2026-07-12.xlsx](output/Dept420_Weekly_Labor_Report_WE2026-07-12.xlsx) · Excel workbook, 1.9 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Folake,
>
> The Department 420 workbook is finished, with the report for the week ending July 12 on its first sheet. All control checks pass: attendance (2,108.5 hours) agrees with Timekeeping, and labor cost (\$46,001) agrees with hours at roster rates. No ticket lacks an employee, operation or activity code.
>
> | Measure | Week | Target |
> |---|---|---|
> | Performance | 90.4% | 90% |
> | Labor utilization | 84.2% | 85% |
> | Productivity | 76.4% | 77% |
> | Coverage | 97.2% | 95% |
> | Equipment utilization | 80.5% | 80% |
> | Machine performance | 94.0% | 95% |
>
> Labor cost ran \$11,834 over standard, and \$6,460 of that was indirect time. The main causes:
> - **Inserting:** crews spent 78.8 labor hours waiting for material, including part of Saturday's overtime shift.
> - **Saddle stitching:** five people ran jobs with a standard crew of four, which took 46.5 extra hours.
> - **Second-shift kitting:** performance was 78.3%.
> - **FLD-3:** the folder was down 10.2 of its 40 scheduled hours.
>
> The actions for Gary and Planning are in the comments on the report page.
>
> **Before Friday**
> 1. **Do you want to keep the rows that show one person's results?** Section 7 calls for results by shift and by machine, but Cutting second shift, CUT-2 and FLD-2 each had a single operator. That conflicts with the labor agreement's rule against publishing individual results. I followed Section 7 and left them in.
> 2. **The performance figure depends on one old standard.** Welcome kits (4260-20) ran at 124% against a 2019 standard, and the operations page marks that standard for review. Without it, the department would be at 89.1%, below target.
>
> **For later weeks**
> - **Large-format folding:** the tighter standard for 4220-30 took effect July 13, and the workbook applies it automatically. This week's work would have shown about 90% against it, not 96%.
> - **Brian's Monday run:** he pastes the exports and roster, then checks for any STOP before issuing. The workbook takes up to 3,500 tickets.
> - **Comments:** someone in IE must write these each week. Last week's do not carry over.
> - **Distribution:** please send only the two report pages, because the workbook holds pay rates and employee numbers.
>
> I tested it with a 3,000-ticket week, bad data and new standards, but in LibreOffice, not Excel. It uses only functions available in Excel 2019. Please have Brian do one trial paste on a bindery office computer before Monday.
>
> The file is `output/Dept420_Weekly_Labor_Report_WE2026-07-12.xlsx`.
>
> Katherine

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main hours and cost totals from the raw files and they match. The report follows the procedure, its checks caught errors I planted, and the comments and Monday instructions are clear enough to use.
- **Nothing** (counts). I recalculated the week's hours, earned hours and labor cost from the raw files, and they match the report. The page follows the procedure, the comments are useful, and the workbook suits Excel 2019 without macros.
- **Nothing**. The main hours, cost and performance figures matched an independent recalculation. The one-page report follows the procedure, the comments are sound, and a trial run with next week's dates recalculated correctly and applied the new standard.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the procedure. Its hours, costs and machine figures are right, its comments name the real causes, and it recalculated correctly when tested with a following week's dates and about 3,000 tickets. No real mistake was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every procedure measure is correct on one printable page, backed by paste-in sheets and checks that stop a bad report from being issued. | Correct, self-recalculating report with 25 control checks, and comments that trace losses to specific machines, shifts and waiting causes. | Every hour and dollar ties to the source files, and built-in checks stop Brian issuing a report from bad or incomplete data. |
| What holds it back | The report page is dense and set in small type, and the weekly comments must still be written by hand. | The single report page is very dense, with small print and long comment blocks that take effort to read in a meeting. | The one-page report is crowded with small type, and the comments run longer than the few lines requested. |
| Why this grade | The figures agree with timekeeping and the procedure. The comments trace results to real causes, such as overstaffed stitchers and an outdated standard. The weekly paste routine is guarded against common errors, which most professionals would not manage. | The main hours and performance figures matched my own recalculation. The workbook handled a load of nearly 3,000 tickets, follows the procedure, avoids macros, catches bad data and gives specific actions. Most professionals would deliver fewer safeguards and thinner analysis. | Measured and earned hours matched an independent recalculation exactly. The workbook follows the procedure, handles weekly pasting and new standards without macros, and names real causes and actions. Most professionals would miss some of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The report follows the procedure, its figures agree with the records, and the advice is sound. Rows resting on one worker are what the procedure's own layout produces, and the message raises this. Other faults change no decision.
- **30 minutes** (counts). The figures, checks and weekly process are sound and usable. But the two pages to be issued show single workers' results, which the labor agreement forbids, while their footer says they do not.
  - Settle how to treat results resting on one person, including label-stock cutting, which the message missed; then hide or combine those figures on both pages, or correct the footer. (30 minutes)
- **37 minutes**. The calculations, checks and weekly workbook are sound. But the pages to be issued reveal individual workers' results while their footer denies it, and one comment points the superintendent at only half of a problem.
  - Decide how to treat the four results that each reveal one worker's performance, including label-stock cutting, then mask or combine them and correct the untrue footer on both pages. (25 minutes)
  - Rewrite the kitting comment and action to say first shift was also weak once the loosely timed welcome kits are set aside, not only second shift. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Both pages to be issued carry the footer "Results are not published by individual employee". That is untrue: Cutting second shift, CUT-2, FLD-2 and operation 4210-40 each show one person's results, which the labor agreement forbids publishing. *(fact or figure)*
2. The message asks the director whether to keep rows showing one person's results but names only three. It misses label-stock cutting (4210-40, 90.8%), run all week by one employee, so removing the named rows would still publish an individual's result. *(missing)*
3. The comments blame weak kitting performance on second shift only. First shift's 95.9% is lifted by welcome kits on a loose 2019 standard; on its other work it ran 86.3%, about 25 hours short against second shift's 29. *(reasoning or advice)*

Slips that would do no harm:

1. The operations page shows the loop-wire stitching trial (4230-70) with five people against a standard four, but no extra crew hours. It should show 4.1 hours, or the note should say jobs without a standard are left out. *(fact or figure)*

The verdict: The workbook's hours, performance, cost and equipment figures are all correct, and its comments are mostly sound. However, the pages publish some single-person results under a footer denying it, the warning about them is incomplete, and first-shift kitting's shortfall goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The weekly figures are right, and the workbook recalculates from pasted exports, with strong checks that catch bad data before the report goes out. | A formula-only workbook that recalculates from pasted exports, applies standards by date, and catches bad data with 25 checks before issue. | The workbook recalculates from pasted exports, reconciles hours and cost exactly, and blocks issue when bad data is pasted in. |
| What holds it back | The footer says no individual results are published, yet several rows show one person's results, and the message flags only three of them. | Issued pages show single-employee results under a footer denying it, and the warning to the director misses one of the rows. | Report pages still show some single employees' results under a footer saying they do not, and the message names only three of the four cases. |
| Why this grade | The totals matched my own recalculation, the one-page report is ready for Friday, and Brian can run it each week. The privacy conflict was raised before issue, though incompletely; most professionals would miss it altogether. | The figures reconcile, the one-page report follows the procedure, and Brian can run it weekly. The privacy conflict was raised with the director, though incompletely; a footer edit and one more row fix it before Friday. | The figures reconcile, the tool is sturdier than most engineers would build, and the comments lead to action. The privacy conflict was mostly raised before issue, and the one-sided kitting comment is a modest flaw. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all Section 5 measures from the raw exports with my own code. Attendance 2,108.5, measured 1,726.3, earned 1,561.17, indirect 303.5, and every work center and shift line match.
- Recalculated the cost statement. Actual is \$46,000.92 and standard \$34,166.99, and all five variance lines match by work center and in total.
- Recalculated scheduled, makeready, running and D-code hours, utilization and machine performance for all 12 machines. All match.
- Recalculated performance for all 25 operation codes. All match, and 4260-20 (124.0%) is the only one that meets the review rule.
- Checked the comment figures: 78.8 h of D20 in inserting, 6.6 of 16 Saturday machine hours, 46.5 extra crew hours, \$1,170 agency cost, FLD-3 down 10.2 h on four days, 89.1% without 4260-20, and about 90% for 4220-30 on Rev C. All are right.
- Counted the distinct employees behind each published line. 4210-40 on the Operations page is one person's result, and the message does not list it.
- Split kitting performance by shift and operation. First shift is 86.3% once welcome kits are taken out.
- Simulated next week's paste in LibreOffice, with dates moved 7 days and operation codes turned into dates. It recalculated correctly, used 4220-30 Rev C, and did not carry over the old comments.
- Simulated a mid-week standard revision, a new standard for 4230-70, and bad employee, activity and operation codes. The revisions applied by work date and the bad data raised STOP.
- Rendered the Report page. It fits one letter landscape sheet with nothing cut off or overlapping.

Inspector 2:

- Rebuilt all hours, earned hours and the four labor measures by work center and shift from the raw exports: every figure on the Report page agrees, including 9 voided tickets excluded and the July 12 revision of 4220-30.
- Rebuilt the cost statement: actual \$46,001, standard \$34,167, variance \$11,834 and all five variance lines by work center agree.
- Rebuilt the machine table and the indirect hours by activity: all rows and totals agree (80.5% equipment utilization, 94.0% machine performance).
- Rebuilt performance by operation: all 25 rows agree, and only 4260-20 (124%, 66.4 hours) qualifies for review.
- Checked the comment claims (78.8 D20 hours, 6.6 of 16 Saturday machine hours, waits mostly mid-job, 46.5 hours over crew, 95.4% stitchers, D30 timing, \$1,170 agency, FLD-3 10.2 hours on four days, 89.1% without 4260-20, about 90% on new 4220-30): all hold.
- Simulated the next week in LibreOffice with 3,000 tickets, operation codes turned into dates, times as Excel times, a new operation and a mid-week revision with no End date: hours and earned hours matched an independent calculation, and the checks flagged the deliberate faults.
- Reviewed the formulas and functions: MAXIFS and MINIFS are available in Excel 2019, and there are no macros or dynamic arrays.
- Counted the distinct employees behind each published row: Cutting shift 2, CUT-2, FLD-2 and also operation 4210-40 rest on one person.
- Viewed the Report and Operations pages at print resolution: each fits one letter page with no clipping or overlap.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Department labor, week ending 07/12/2026: attendance 2,108.5 h (REG + OT only) = measured direct 1,726.3 + unmeasured direct 49.1 + indirect 303.5 + unreported 29.6. Nine voided tickets are excluded. Earned hours 1,561.2 (good quantity x run standard by UOM plus completed makereadies x makeready standard, all x standard crew, revision in effect on the work date). Performance 90.4%, labor utilization 84.2%, productivity 76.4%, coverage 97.2%.
   - The work **agrees**
2. Performance / utilization / productivity by work center: 4210 94.7/86.0/81.5%; 4220 95.2/84.2/80.2%; 4230 86.2/88.9/77.1%; 4240 91.2/91.9/83.8%; 4250 91.1/71.0/64.7%; 4260 89.8/86.6/78.3%. 4260 second shift performs at 78.3% against 95.9% on first.
   - The work **agrees**
3. Cost statement: actual labor \$46,000.92, standard \$34,166.99, total unfavorable variance \$11,833.94 = labor rate 869.44 + overtime premium 421.20 (40.0 OT h) + performance 3,467.92 + indirect 6,459.83 + unreported 615.55. Totals by work center: 4210 544.67; 4220 1,575.75; 4230 2,545.72; 4240 746.95; 4250 3,373.91; 4260 3,046.93 (rounding to the cent).
   - The work **agrees**
4. Equipment, from lead tickets only: department utilization 80.5% (594.1 of 738.0 scheduled h), machine performance 94.0%. Utilization by machine: CUT-1 91.0, CUT-2 58.8, FLD-1 88.0, FLD-2 90.5, FLD-3 68.5, FLD-4 88.2, INS-1 71.5, INS-2 70.9, INS-3 56.0, PBD-1 91.9, STI-1 91.8, STI-2 83.8%.
   - The work **agrees**
5. Indirect hours by code: D10 50.0, D20 111.8, D30 22.8, D40 5.4, I50 44.8, I60 56.8, I70 1.0, I80 2.9, R90 8.0; total 303.5 (rounded). Inserting (4250) has 78.8 of the 111.8 h waiting on material, while 32 h of Saturday overtime (\$332.80 premium) were worked on the inserters, with a further 13.2 h of waiting on the Saturday itself.
   - The work **agrees**
6. Saddle stitching: STI-1 second shift and STI-2 ran with five people on operations with a standard crew of four. Machine performance is 95.7% (STI-1) and 94.6% (STI-2), so the 86.2% labor performance is mainly crewing: about 44.7 crew hours net over standard, about \$970 of the \$1,396 performance variance.
   - The work **agrees**
7. Operation review: only 4260-20 (welcome kit, 2019 standard) is marked, at 124.0% on 66.4 measured hours. It indicates a loose standard that flatters 4260 performance. 4260-40 (80.9%) and 4260-30 (82.9%) are just inside the limit.
   - The work **agrees**
8. 4260 labor rate variance of \$1,248.17 comes mainly from agency bill rates (\$21.15 and \$22.45) against the \$17.90 standard. FLD-3 lost 10.2 machine hours to recorded downtime, mostly mechanical.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
