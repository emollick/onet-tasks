# Coordinate four IT project plans into one schedule

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 978 of [Computer and Information Systems Managers](../../../jobs/11-management/11-3021.00-computer-and-information-systems-managers/README.md)

> **O\*NET task:** Review project plans to plan and coordinate project activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/11-management/11-3021.00-computer-and-information-systems-managers/978-everyday-coordinate-four-it-project-plans-into-one/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Review four separately prepared IT project plans and combine them into one schedule that respects shared staff hours, warehouse restrictions and contract end dates. |
|:---|:---|
| Employer (invented) | Bay Settlement Cold Storage, Inc., Green Bay, WI |
| To hand over | Excel workbook with coordinated schedule, weekly staff hours, date changes by lead and one-page go-live calendar |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Information Systems Manager, Adaeze Goldberg (Chief Financial Officer), Janet Adams (Vice President of Operations)**
> Tuesday, 17 November 2026
>
> **Adaeze Goldberg, 8:42 AM**  
> Good morning. All four project leads have now submitted their plans for the first half of 2027. Each plan was prepared separately, before Ms. Adams issued her calendar, and all four draw on the same seven people. Please review the plans and bring them into one coordinated schedule that we can adopt at the project meeting on Monday, 23 November.
>
> **Adaeze Goldberg, 8:45 AM**  
> I would like one Excel workbook containing:
> - every task from the four plans, with its submitted dates, its coordinated dates, and the tasks it waits on, including those in other projects
> - each person's project hours by week, set against the hours available
> - the date changes for each project lead, with the reason for each, so that the leads can update their plans
>
> **Adaeze Goldberg, 8:47 AM**  
> The leads have agreed durations, hours, assignments and task order with their staff, so please change dates only, and keep each task in one unbroken run. No one should be scheduled beyond the hours available in any week. The fixed dates in the project register must be met.
>
> **Janet Adams, 8:58 AM**  
> Good morning. Please also include a go-live calendar that prints on one page, which I will post for the shift supervisors at all three buildings. The restrictions in my Operations Calendar are firm. Once the fixed dates are met, my preference is for Green Bay to be live on the new WMS as early as possible. Timekeeping may move later to allow for that.
>
> **Adaeze Goldberg, 9:03 AM**  
> I agree with that order of preference. The plans, the project register, the staff availability workbook and the Operations Calendar are attached. Please send the workbook to both of us by noon on Friday, 20 November. Thank you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EDI\_Migration\_Plan\_2026-11-13.csv](inputs/EDI_Migration_Plan_2026-11-13.csv) · CSV table, 2 KB
- [IS\_Project\_Register\_2027\_H1.docx](inputs/IS_Project_Register_2027_H1.docx) · Word document, 37 KB
- [IS\_Staff\_Availability\_2027\_H1.xlsx](inputs/IS_Staff_Availability_2027_H1.xlsx) · Excel workbook, 9 KB
- [Operations\_Calendar\_2027\_H1.pdf](inputs/Operations_Calendar_2027_H1.pdf) · PDF, 35 KB
- [Timekeeping\_Replacement\_Plan.docx](inputs/Timekeeping_Replacement_Plan.docx) · Word document, 38 KB
- [WMS\_Upgrade\_Plan\_v3.xlsx](inputs/WMS_Upgrade_Plan_v3.xlsx) · Excel workbook, 8 KB
- [Wireless\_Handheld\_Plan\_v2.xlsx](inputs/Wireless_Handheld_Plan_v2.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Coordinated\_Project\_Schedule\_2027\_H1.xlsx](output/Coordinated_Project_Schedule_2027_H1.xlsx) · Excel workbook, 87 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Ms. Goldberg, Ms. Adams,
>
> The coordinated schedule is ready for Monday's meeting in one Excel workbook. Green Bay goes live on the new WMS on **Thursday 29 April**, the earliest date the Operations Calendar and staff hours allow. Timekeeping goes live on **Monday 10 May**. All fixed dates in the register are met, and no one is scheduled beyond the hours available in any week.
>
> | Go-live | Kaukauna | De Pere | Green Bay |
> |---|---|---|---|
> | Wireless and handhelds | 11 Feb | 23 Feb | 13 Apr |
> | New WMS | 8 Apr | 20 Apr | 29 Apr |
>
> The EDI waves go live on 26 January, 16 February and 3 March. Of the 69 tasks, 37 have new dates and none starts earlier than submitted. Only dates have changed.
>
> The workbook has the schedule, the hours by week, the date changes with a reason for each (one printed page per lead), and the one-page go-live calendar. Please post the calendar once the schedule is adopted.
>
> **Points to settle on Monday**
> 1. **If EDI wave 3 slips, what happens?** It has one spare day, 4 March. After that, the Easter peak leaves no go-live date that allows the week of monitoring before the Norvex contract ends on 31 March.
> 2. **If Green Bay slips, does timekeeping move?** Any delay at Kaukauna or De Pere also moves Green Bay. Its next date is 11 May if timekeeping moves to 24 May, or 18 May if timekeeping stays on 10 May.
> 3. **Can Green Bay release staff from the physical count?** WMS training there runs from 21 to 28 April and overlaps the count on 21 and 22 April. The calendar allows this, and the 29 April date depends on it.
>
> **Assumptions**
> - I treated dependencies that appear only in the plans' notes or the register as firm.
> - The time clock plan does not say which days are at which building, so I kept that work clear of restricted dates at all three.
> - The wireless signal check runs from 14 to 20 April, and the Green Bay count starts on 20 April. I read it as a check rather than installation work, and its entry asks Mr. Day to finish Green Bay by 19 April.
>
> The Summary sheet explains why Green Bay cannot go live sooner. If you change a start date on the Schedule sheet, the hours, calendar and rule checks update. The written reasons do not.
>
> The file is `output/Coordinated_Project_Schedule_2027_H1.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked task order, durations and weekly hours, and all hold. Fixed dates and calendar restrictions are met, and the one-page calendar is ready to post. One background sentence explains an unmoved date loosely, but changes no date or decision.
- **Nothing** (counts). All 69 tasks fit the staff hours, the fixed dates and the Operations Calendar, and everything requested is there. One background sentence explains wrongly why the Kaukauna date cannot move, but the conclusion and every date stand.
- **Nothing**. All 69 tasks are scheduled within everyone's hours, and every fixed date and calendar restriction is met. One sentence explaining why a handheld date cannot move is loosely worded, but the conclusion and all dates stand.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Summary says the next openings for both the Kaukauna and De Pere handheld go-lives are in April. Kaukauna actually has open days in late February and early March; it cannot move because De Pere waits on it. No date changes. *(reasoning or advice)*

The verdict: The schedule can be adopted: all 69 tasks are there, every fixed date, calendar rule and weekly hours limit is met, and Green Bay goes live on 29 April, the earliest possible date. One explanatory sentence about Kaukauna's alternative dates is inaccurate but changes nothing.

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
| What it does best | All 69 tasks fit every fixed date, calendar rule and weekly hours limit, with Green Bay live on the earliest workable date and the reasoning shown. | It finds a schedule that breaks no rule, puts Green Bay live on 29 April, and shows why no earlier date works. | All 69 tasks fit the fixed dates, calendar rules and weekly hours, and Green Bay goes live on a well-argued earliest date of 29 April. |
| What holds it back | The Summary's explanation is dense, and it wrongly says Kaukauna's handheld go-live has no opening before April, though no date is affected. | The Summary's explanation is dense, and it wrongly says Kaukauna's next handheld opening is in April, though no date is affected. | The Summary's explanation is dense, and it wrongly says Kaukauna's next handheld opening is in April, though no date depends on that. |
| Why this grade | It untangles four clashing plans without breaking any limit and gives each lead clear reasons for changes. It adds a postable one-page calendar and flags the real risks. Most professionals would miss a hidden dependency or overload. | All 69 tasks fit the fixed dates, the operations calendar and everyone's hours, with a clear reason for each change. Most professionals would miss a hidden dependency or an overloaded week; this has only one harmless wording slip. | I rechecked durations, task order, go-live dates and weekly hours and found no breach. Each lead gets specific reasons, the calendar fits one page, and real risks are flagged. Most professionals would miss a constraint or a better date. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inputs: all 69 tasks, 1,481 h (694/283/249/255), submitted dates, durations, hours, staff and waits (including the nine cross-project waits) match the four plans and the register
- Rebuilt the schedule rules in code: no breach of waits, restricted periods, month-end close, weekday rules, one go-live a week, pay-period starts, ten-day training limit or fixed dates
- Recalculated hours by person and week for the coordinated and submitted plans: all match, no one is over in any week, and the 16 submitted overloads are confirmed
- Ran an independent optimiser: 29 April is the earliest Green Bay WMS date, 10 May is then the earliest for timekeeping, and the total movement of 594 working days is the minimum. It returned the same dates as the submission
- Tested the 'first start that fits' reasons (WMS-06, WMS-12, TKP-07, TKP-10, TKP-11, WLS-05, WLS-12, EDI-10): all hold and the quoted hours are right
- Tested the slip scenarios in 'Points to settle' (11 May with timekeeping on 24 May; 18 May if timekeeping stays on 10 May; EDI wave 3 has one spare day): all confirmed
- Changed dates in the Schedule sheet and recalculated: the Checks sheet flagged all nine bad or shifted dates tried, 156 checks were counted, and there were no formula errors
- Go-live calendar: prints on one page, is legible, and its dates, colours and shading agree with the schedule
- Tested the claim that the Kaukauna and De Pere handheld go-lives cannot move: the conclusion is right, but one supporting statement is inaccurate

Inspector 2:

- Task data: all 69 tasks match the four plans on names, durations, submitted dates, staff, hours and predecessors. Project totals are 694, 283, 249 and 255 h.
- Dependencies: every in-project wait and all nine cross-project waits (including those found only in notes) are listed and satisfied.
- Operations Calendar: no breach of freeze, peak, count, audit, month-end, weekday, pay-period or one-go-live-per-week rules, for go-lives or installation work.
- Fixed dates: handheld delivery, scanner return, EDI monitoring before Norvex ends, Green Bay live and Shiftwell live are all met.
- Hours: I recomputed each person's weekly hours independently. They match the workbook, with no one over availability, rounded or unrounded.
- Submitted-plan comparison: recomputed hours match, and the stated 16 overloads are correct.
- Optimality: an independent constraint solver gave 29 April as the earliest Green Bay go-live and 10 May as the earliest timekeeping go-live after that. With minimum total movement it returned the same 37 changed tasks and dates.
- Slip statements: the solver confirmed 11 May with timekeeping on 24 May, 18 May if timekeeping stays on 10 May, De Pere's one or two days, and EDI wave 3's one spare day.
- Claim that the Kaukauna and De Pere handheld go-lives cannot leave their weeks: confirmed, no feasible schedule exists otherwise.
- Date-change reasons: the quoted hours (47/44, 34.7/22.9, 23.3/19.8, 31 and 30.5) and the 'first start that fits' claims I scanned for WMS-06, WMS-12, WLS-05, TKP-07 and TKP-11 all hold.
- Checks sheet: I changed five dates to break rules and one to a Saturday, then recalculated. Each change was flagged, and there are 156 checks as stated.
- Printing: the go-live calendar fits one page and is legible, with colours and dates matching the schedule. Each lead's change list prints on its own page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 69 tasks appear (WMS 23, wireless 18, EDI 14, timekeeping 14), with durations, hours and assignments unchanged. The links between projects are: WLS-07 before WMS-07; WLS-10, WLS-13 and WLS-16 before WMS-15, WMS-18 and WMS-21 respectively; WMS-06 before EDI-13; EDI-13 before WMS-10; WLS-08, WLS-11 and WLS-14 before TKP-06.
   - The work **agrees**
2. Five submitted go-lives break the Operations Calendar: WMS-15 (24 Mar, Easter freeze), WMS-18 (Fri 2 Apr, a Friday and month-end), WLS-16 (10 Mar, Easter freeze), EDI-08 (Fri 5 Feb, a Friday) and TKP-12 (15 Mar, Easter freeze). Time clock installation TKP-06 (6 to 13 Jan) is also submitted before the switches are installed (WLS-14 finishes 9 Mar).
   - The work **agrees**
3. As submitted, staff are over their available hours in 16 person-weeks: Shaw in weeks of 18 Jan (34.0 of 30), 25 Jan (46.7 of 30), 1 Feb (66.9 of 30, the worst), 8 Feb (43.0 of 30) and 12 Apr (4 of 0, on vacation); Vargas in weeks of 22 Feb (30.3 of 17), 1 Mar, 15 Mar, 29 Mar and 5 Apr; Day in weeks of 4 Jan (34.7 of 24), 11 Jan, 8 Feb and 8 Mar; Fuller in weeks of 4 Jan (30.2 of 22) and 11 Jan (32.2 of 26). Hours are spread evenly over each task's working days.
   - The work **agrees**
4. A schedule meeting every rule exists. The earliest possible Green Bay WMS go-live (WMS-21) is Thu 29 Apr 2027, proven by integer optimization. Reasoning: EDI wave 3 cannot go live before 3 Mar, so EDI-12, EDI-13 and WMS-10 finish no earlier than 23 Mar; Kaukauna training and month-end then push WMS-15 past 2 Apr; five days of floor support and Shaw's vacation (12 to 16 Apr) put WMS-18 on Tue 20 Apr at the earliest; six days of Green Bay training lead to 29 Apr. With WMS-21 on 29 Apr, WMS-15 is Thu 8 Apr and WMS-18 is Tue 20 Apr. A later Green Bay date can still be valid but does not fully meet the stated preference.
   - The work **agrees**
5. EDI wave 3 (EDI-11) must go live on Wed 3 or Thu 4 Mar. Mon 1 and Tue 2 Mar are month-end, 8 to 26 Mar is frozen, and a go-live on 30 Mar would leave no time for the five-day monitoring (EDI-12) before the Norvex contract ends on 31 Mar. EDI-12 then finishes by 10 or 11 Mar. Wave 2 (EDI-08) falls on 16 to 18 Feb, because the week of 8 Feb is needed by Kaukauna wireless.
   - The work **agrees**
6. Wireless go-lives: Kaukauna (WLS-10) is fixed at Thu 11 Feb and De Pere (WLS-13) falls on 23 to 25 Feb in every schedule that meets all fixed dates. With Green Bay WMS on 29 Apr, Green Bay wireless (WLS-16) falls on 13 to 15 Apr, after the freeze and before the 20 to 22 Apr count. The leased scanners are then returned well before 28 May.
   - The work **agrees**
7. Timekeeping go-live (TKP-12) must be a pay-period Monday. With Green Bay WMS on 29 Apr the earliest is Mon 10 May and the latest feasible is Mon 7 Jun, both before the TimeKey contract ends on 30 Jun.
   - The work **agrees**
8. One verified set of go-live dates, one per week: EDI-05 Tue 26 Jan, WLS-10 Thu 11 Feb, EDI-08 Tue 16 Feb, WLS-13 Tue 23 Feb, EDI-11 Wed 3 Mar, WMS-15 Thu 8 Apr, WLS-16 Tue 13 Apr, WMS-18 Tue 20 Apr, WMS-21 Thu 29 Apr, TKP-12 Mon 10 May. Nobody exceeds available hours in any week. Dates of other tasks may differ as long as every link, restriction and weekly limit holds.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
