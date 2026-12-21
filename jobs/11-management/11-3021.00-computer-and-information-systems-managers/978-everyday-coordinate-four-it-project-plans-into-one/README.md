# Coordinate four IT project plans into one schedule

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › everyday assignment for O\*NET task 978

> **O\*NET task:** Review project plans to plan and coordinate project activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review four separately prepared IT project plans and combine them into one schedule that respects shared staff hours, warehouse restrictions and contract end dates. |
|:---|:---|
| Employer (invented) | Bay Settlement Cold Storage, Inc., Green Bay, WI |
| To hand over | Excel workbook with coordinated schedule, weekly staff hours, date changes by lead and one-page go-live calendar |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 10 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [IS\_Coordinated\_Schedule\_2027\_H1.xlsx](output/IS_Coordinated_Schedule_2027_H1.xlsx) · Excel workbook, 85 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Goldberg, Ms. Adams,
>
> The coordinated schedule is ready for Monday's meeting. Green Bay goes live on the new WMS on Thursday, 29 April, the earliest date the rules allow. All fixed dates are met, every Operations Calendar restriction is respected, and no one is scheduled beyond their available hours in any week.
>
> | Go-live | Submitted | Coordinated |
> |---|---|---|
> | EDI wave 1 | 26 Jan | 26 Jan |
> | Wireless and handhelds, Kaukauna | 11 Feb | 11 Feb |
> | EDI wave 2 | 5 Feb | 16 Feb |
> | Wireless and handhelds, De Pere | 23 Feb | 23 Feb |
> | EDI wave 3 | 16 Feb | 3 Mar |
> | WMS, Kaukauna | 24 Mar | 8 Apr |
> | Wireless and handhelds, Green Bay | 10 Mar | 13 Apr |
> | WMS, De Pere | 2 Apr | 20 Apr |
> | **WMS, Green Bay** | 13 Apr | **29 Apr** |
> | Timekeeping, all buildings | 15 Mar | 10 May |
>
> Of the 69 tasks, 37 move, all to later dates. Only dates have changed.
>
> **Points for Monday**
> - **Green Bay has no room to slip.** If 29 April is missed, the next workable date is 11 May, and timekeeping would then move to 24 May. If timekeeping stays on 10 May, Green Bay moves to 18 May. Either way, some Green Bay training would have to be repeated.
> - **Your order of preference moves timekeeping by two weeks.** If timekeeping came first, it could go live on 26 April, but Green Bay could not go live until 27 May.
> - **Two people carry the schedule.** Tuan Shaw is close to his limit from January to early March, and Alejandra Vargas from late March to early May. An absence in those weeks is likely to move a go-live.
> - **Signal check at Green Bay (Ms. Adams).** The wireless signal check runs from 14 to 20 April, and the Green Bay count starts on the 20th. I have asked in Aaron Day's list that he finish Green Bay by the 19th.
>
> **My assumptions**
> - The time clock plan does not say which days are at which building. I kept the whole installation clear of the restrictions at all three.
> - After your two preferences, I kept the remaining tasks as close to their submitted dates as possible.
>
> The workbook contains everything you asked for, plus a summary and supporting sheets. The date changes are grouped by project lead. If a start date changes later, the hours, checks and calendar dates update, but the written reasons and summary points do not.
>
> Ms. Adams, the go-live calendar prints on one landscape letter page. Please post it only after the schedule is adopted on Monday.
>
> The file is `output/IS_Coordinated_Schedule_2027_H1.xlsx`.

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

- **Nothing**. Dates, hours and task order hold up, every fixed date is met, and the calendar prints on one page. The one wrong note only errs towards caution, and the counting fault affects no figure delivered.
- **Nothing** (the middle answer). All 69 tasks are scheduled in order, within everyone's hours, and meet every fixed date and building restriction. The two faults change no date: one note is overcautious, and one counter misreads only if someone later moves a task earlier.
- **Nothing**. Every date, weekly hours total and fixed deadline holds, and the go-live calendar prints on one page. One note is slightly too cautious about two support tasks, and one formula fails only if a task is later moved earlier.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the one note to the warehouse lead: take both floor-support tasks off the no-room list and say Kaukauna's can finish two working days late, De Pere's one.
- **8 minutes** (counts). Rewrite the note above the warehouse lead's date changes: drop both floor support tasks from the no-room list and say Kaukauna's can finish two working days late, De Pere's one.
- **10 minutes**. On the Date changes sheet, reword the warehouse lead's note to drop both support tasks from the no-room list and state their slack: Kaukauna two working days, De Pere one.

**Confirmed mistakes**

Mistakes that matter:

1. The note to the warehouse system lead says a late finish on floor support at Kaukauna or De Pere would delay Green Bay. In fact Kaukauna support can finish two working days late, and De Pere support one, without moving any go-live. *(reasoning or advice)*

Slips that would do no harm:

1. The column counting working days moved goes wrong if someone later sets a start earlier than submitted: one day earlier shows as -3 instead of -1. Every figure in the delivered schedule is right, because all moves are to later dates. *(does not work)*

The verdict: The schedule is sound: it meets every fixed date, calendar restriction and weekly hours limit, and gives Green Bay its earliest possible go-live, 29 April. Its faults are small: one note understates the slack on two support tasks, and one formula miscounts earlier moves.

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
| What it does best | All 69 tasks fit every staffing limit, dependency and calendar restriction, with Green Bay live on 29 April, apparently the earliest date the rules allow. | It finds a schedule that breaks no rule, gets Green Bay live at the earliest workable date, and gives a specific reason for every move. | It merges all 69 tasks into a schedule that meets every rule, brings Green Bay live 29 April, and explains each move with actual hours. |
| What holds it back | The note to the warehouse lead wrongly says floor support at Kaukauna and De Pere has no slack, when it has one or two days. | The note to the warehouse lead wrongly says support tasks at Kaukauna and De Pere have no slack, when they have one or two days. | The note to the warehouse system lead wrongly says floor support at Kaukauna and De Pere has no slack, when it has one or two days. |
| Why this grade | My recheck found no overloads, broken task order or clashing go-lives. Every requested piece is there, with specific reasons for each move and a calendar ready to post. The one wrong note is overcautious and changes no date. | All 69 tasks fit staff hours, fixed dates and building restrictions, with live checks, clear reasons and a one-page calendar ready to post. The one wrong note is overcautious and changes no date. Most professionals would miss a conflict somewhere. | Every requested piece is there, dates obey the limits, and the one-page calendar is ready to post. Most professionals would miss a conflict or explain less. The one wrong note is overcautious and changes no date. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every task, limit and fixed date is handled, and the go-live calendar fits one page. The one confirmed slip tells a lead that two tasks have no slack when they have a day or two, which is harmlessly cautious.
- **Nothing** (counts). All 69 tasks keep their agreed lengths and order, nobody exceeds available hours, and every fixed date and closure is respected. One note overstates how tight two support tasks are, which only errs on the cautious side.
- **Nothing**. All 69 tasks fit staff hours, task order, fixed dates and building restrictions, and the one-page calendar is ready to post. One note overstates how tight two support tasks are, which errs on caution and changes no dates.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note to the warehouse system lead says a late finish on WMS-16 or WMS-19 (floor support at Kaukauna and De Pere) delays Green Bay. In fact WMS-16 can finish two working days late and WMS-19 one day late without moving any go-live. *(fact or figure)*

The verdict: The schedule is sound and ready to adopt: it meets every fixed date, calendar restriction and weekly hours limit, and gets Green Bay live on the earliest possible date, 29 April. One note wrongly says two support tasks have no slack, a harmless, over-cautious slip.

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
| What it does best | It finds the earliest workable Green Bay date while meeting every fixed date, calendar restriction and weekly hours limit, with live checks that show it. | It gets Green Bay live on the earliest workable date while meeting every fixed date, restriction and weekly hours limit, and explains each change. | It finds the earliest workable Green Bay date while meeting every fixed date, restriction and weekly hours limit, and explains every move. |
| What holds it back | The note to the warehouse lead overstates how tight two floor-support tasks are; they have a day or two of slack. | The note to the warehouse lead overstates how tight two floor-support tasks are; they have one or two days of slack. | The note to the warehouse lead overstates how tight two floor support tasks are, and the full schedule prints in very small type. |
| Why this grade | All four plans are combined into one schedule that works, with a specific reason for every moved date and a clear one-page calendar. Most professionals would miss a clash or a restriction somewhere; the only slip here is harmless. | All 69 tasks are scheduled within everyone's hours and the calendar rules, with reasons for each lead, live checks and a one-page poster. The only slip is harmless. Most professionals would miss a clash or a better date. | All 69 tasks fit the hours, dates and building restrictions, with Green Bay as early as possible. Each lead gets specific reasons, and the calendar can be posted. Most professionals would miss a conflict somewhere; the one slip here is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 69 tasks with the four source plans: durations, submitted dates, hours, assignments, same-project and cross-project links all match, and hours total 1,481.
- Rebuilt weekly hours per person from the coordinated dates: every cell matches the Hours by week sheet, and no one is over the hours available.
- Checked every go-live and installation against weekday rules, restricted periods, month-end close, one go-live a week, pay-period starts, the ten-day training rule and zero-hour weeks: no breaches.
- Solved the schedule independently with an optimiser: 29 April is the earliest Green Bay WMS date, 10 May is then the earliest timekeeping date, and the total movement of 594 working days is the minimum.
- Tested the what-if claims: 11 May with timekeeping on 24 May, 18 May if timekeeping stays on 10 May, 26 April and 27 May if timekeeping goes first, and what 27 April would take. All are correct.
- Checked the stated reasons and overload figures (46.7, 31.9, 45.9, 30.8, 34.7, 19.9, 23.3, 23.2, 31.0, 30.5, 30.1 h): all are correct.
- Confirmed the counts of 37 tasks moved, 16 person-weeks over and six of ten go-lives on bad dates, and the contractor notice dates.
- Recalculated the workbook in LibreOffice with no differences. Changed two start dates, and the checks, hours and calendar dates updated as claimed.
- Rendered the pages: the go-live calendar fits one landscape page, is legible, and its dates and colours match the schedule.
- Tested the 'no room' list for WMS tasks by finishing each one late: the claim is wrong for WMS-16 and WMS-19.

Inspector 2:

- Rebuilt all four plans from inputs/: 69 tasks and 1,481 h. Submitted dates, durations, hours, staff and predecessors match the Schedule sheet with no differences.
- Checked the 92 links on the Dependencies sheet against the plan columns and notes: the sets are identical, including 9 cross-project links, and every link is in order on the coordinated dates.
- Recomputed weekly hours for all seven people: they match Hours by week, no one is over in any week, and no task runs in a zero-hour week.
- Tested every go-live and installation against weekdays, restricted periods, month-end close, one go-live per week, pay periods and leave: all pass. All fixed dates are met.
- Ran an independent optimiser: the earliest Green Bay WMS go-live is 29 April, the earliest timekeeping with that is 10 May, and the least total movement is 594 working days with 37 tasks moved. The submission matches exactly.
- Tested the what-if claims (29 April missed gives 11 May with timekeeping 24 May, or 18 May with timekeeping 10 May; timekeeping first gives 26 April and Green Bay 27 May; 27 April needs both leaves changed plus extra hours): all confirmed.
- Recomputed the hour figures quoted in the reasons (46.7, 31.9, 23.2, 34.7, 19.9, 23.3, 31.0, 45.9, 30.8, 30.5, 30.1), the 16 overloaded person-weeks and six invalid submitted go-lives: all correct.
- Changed two start dates and recalculated: hours, checks and calendar dates updated and the broken rules were flagged. No formula errors.
- Rendered the workbook: the go-live calendar prints on one landscape letter page, is readable, and its highlighted days match the table.
- Checked the 'no room' list in the Date changes sheet against the calendar: it is wrong for WMS-16 and WMS-19.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The schedule and calendar are usable as delivered. The floor-support warning overstates the risk of a small delay, but does not change the coordinated dates.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. Dates, hours, dependencies and calendar rules all check out; one note misstates slack on two floor-support tasks, which would mislead the WMS lead about where the real risk sits.
  - Rewrite the WMS date-changes note: WMS-16 has two working days of room and WMS-19 one, so only WMS-12, WMS-14, WMS-15, WMS-18 and WMS-20 have none. (10 minutes)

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/978-coordinate-four-it-project-plans-into-one/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/978-combine-four-hotel-project-plans-into-one/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
