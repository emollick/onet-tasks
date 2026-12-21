# Build the weekly carton finishing schedule

[All jobs](../../../README.md) › [Production](../../README.md) › [First-Line Supervisors of Production and Operating Workers](../README.md) › everyday assignment for O\*NET task 8454

> **O\*NET task:** Plan and establish work schedules, assignments, and production sequences to meet production goals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule 22 folding-carton orders across two die cutters, a window patcher and two folder-gluers for one week, with crew assignments and a ship-date check. |
|:---|:---|
| Employer (invented) | Factory Square Carton Co., Inc., Watertown, NY |
| To hand over | Excel workbook: machine schedule, crew assignments and ship-date check |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **4 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **FACTORY SQUARE CARTON CO., INC. | WATERTOWN, NY**  
> **Production Control Work Request PC-26-0088**
>
> | | |
> |---|---|
> | Submitted | Thursday, January 22, 2026, 13:20 |
> | Submitted by | Carol Wallace, Production Control Manager (cwallace@factorysquarecarton.com) |
> | Assigned to | Terrence Fox, Supervisor, Finishing Department |
> | Required by | Friday, January 23, 2026, 12:00 |
> | Subject | Finishing schedule, week of January 26 to 30, 2026 (2026-W05) |
>
> Mr. Fox,
>
> Please prepare the Finishing Department schedule for the week of January 26. It is to cover both die cutters, the window patcher and both folder-gluers on first and second shift, for all 22 orders on the attached open order report.
>
> Please submit one Excel workbook, FIN_Schedule_2026-W05.xlsx, containing:
>
> 1. The machine schedule: the jobs on each machine in running order, with makeready hours, run hours, and start and finish times.
> 2. The crew assignments: the operator and the number of finishers on each machine, for every shift, Monday through Friday.
> 3. The planned finish of each order against its ship date.
>
> The workbook will be printed on 11 x 17 and posted at the Finishing board and at the machines, so the operators must be able to work from it directly. Shipping will book trucks from the order finish times.
>
> All ship dates on the report have been confirmed to customers. No overtime or Saturday work has been authorized for the week. Scheduling Standards FIN-WI-012 apply. The preventive maintenance on DC2 is approved and is to remain on Thursday as shown on the work order.
>
> Attachments:
>
> - PC-210_Finishing_Open_Orders_2026-W05.xlsx (open orders, routing and run hours, work center status)
> - Finishing_Crew_Availability_2026-W05.xlsx
> - FIN-WI-012_Scheduling_Standards_Rev6.pdf
> - PM-26-0117_DC2_Quarterly_PM.pdf
>
> Respectfully,  
> Carol Wallace  
> Production Control Manager

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FIN-WI-012\_Scheduling\_Standards\_Rev6.pdf](inputs/FIN-WI-012_Scheduling_Standards_Rev6.pdf) · PDF, 5 KB
- [Finishing\_Crew\_Availability\_2026-W05.xlsx](inputs/Finishing_Crew_Availability_2026-W05.xlsx) · Excel workbook, 7 KB
- [PC-210\_Finishing\_Open\_Orders\_2026-W05.xlsx](inputs/PC-210_Finishing_Open_Orders_2026-W05.xlsx) · Excel workbook, 13 KB
- [PM-26-0117\_DC2\_Quarterly\_PM.pdf](inputs/PM-26-0117_DC2_Quarterly_PM.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FIN\_Schedule\_2026-W05.xlsx](output/FIN_Schedule_2026-W05.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Wallace,
>
> The Finishing schedule for the week of January 26 is ready. All 22 orders make their ship dates with no overtime or Saturday work, and the DC2 PM stays on Thursday 06:00 to 10:00. I checked the finished workbook against FIN-WI-012, the crew sheet, the sheet release times and the PM order, and found no conflicts.
>
> **Printing:** The workbook prints on seven 11 x 17 pages. There is one page per machine, so each can be posted at its own machine, plus one for crew and one for order finish.
>
> **For Shipping**
> - Book trucks from the "In Shipping by" column on the order finish page.
> - The tightest orders are below; every other order has at least 8 working hours to spare.
>
> | Order | In Shipping by | Due in Shipping | Margin |
> |---|---|---|---|
> | 48205 Lavender bar | Mon 14:45 | Mon 22:00 | 7.25 h |
> | 48233 Skate lace card | Tue 14:45 | Tue 22:00 | 7.25 h |
> | 48207 Cheese stick | Tue 14:30 | Tue 22:00 | 7.50 h |
>
> **How the week runs**
> - **Makeready:** It totals 51.00 hours, the lowest I could get. To reach that, DC1 stays set up with die D-4230 from Tuesday 12:45 until the sheets for 48240 release Wednesday 14:00. This saves 1.50 hours and delays no ship date. The DC1 page tells the operator to leave the tooling in.
> - **DC2:** Its last job finishes Wednesday 14:00, so the machine is clear for the PM and has no work after it.
> - **Crew:** No operator changes machines during a shift. All 5 finishers are in use on Thursday 2nd shift, and all 8 on Wednesday and Thursday 1st shift, so an absence on those shifts would stop a machine.
> - **Friday:** All work finishes by 14:00. The 2nd shift is shown as support and is your recovery time if something slips.
>
> **What the schedule depends on**
> - New die D-4471 must arrive Tuesday 10:00. Order 48219 starts at 13:30.
> - Sheets must release on the PC-210 dates. Orders 48228 (Tuesday 06:00) and 48240 (Wednesday 14:00) start at the moment of release.
> - 48198 and 48190 must stand Friday night as PC-210 projects, with 2.50 and 3.00 hours left to run.
>
> **My assumption:** The standard does not say whether the 2-hour QC release applies to orders that ship flat. I added it to 48233 and 48240.
>
> The start and finish times are fixed entries. If a job slips, the later times will not update themselves and the schedule must be reissued.
>
> The file is `output/FIN_Schedule_2026-W05.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 orders finish before their shipping deadlines without overtime. Times, setup hours, waiting periods, qualified operators and crew numbers agree with the files supplied, maintenance stays on Thursday, and the pages print clearly for posting.
- **Nothing** (counts). All 22 orders finish before they are due, with no overtime. Times, crews, setup hours and the maintenance window agree with the supplied records and rules, and the pages print clearly for posting.
- **Nothing**. All 22 orders finish before their shipping deadlines without overtime. Hours, material timing, operator qualifications, time off and the maintenance stop all checked out against the source files, and the printed pages are clear enough to post.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is sound and ready to post. All 22 orders finish on time in regular hours, every job, crew and maintenance limit is respected, setup time is kept very low, and the printed sheets are clear. No mistakes were found.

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
| What it does best | All 22 orders finish on time with at least 7.25 working hours to spare, within every crew, die, curing and maintenance limit. | Every order makes its ship date within regular hours, while respecting release times, drying times, operator qualifications, finisher counts and the Thursday maintenance. | All 22 orders finish on time within regular hours, obeying the crew, die, release, drying and maintenance limits, with low makeready. |
| What holds it back | It says little about risks, such as what to do if the new hockey puck die arrives late. | Printed text is fairly small for a posted board, and it barely warns which tight jobs or late materials could upset the week. | It barely flags week risks, such as the new die arriving late or single-operator dependence, and gives no fallback. |
| Why this grade | The schedule works as posted: every order is on time without overtime, operators are qualified and present, and setups are grouped to save hours. Each machine gets a clear printed page. Most supervisors would slip on at least one rule. | A hard scheduling puzzle is solved without a significant error. Each machine has its own clear printed page, crews are matched properly, and Shipping gets dependable truck times. Most experienced supervisors would slip on at least one rule. | Every order ships on time without overtime, and staffing matches who is qualified and present. Each machine gets a clear printable page with stop and resume notes. Most supervisors would slip on at least one of these interlocking rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every job, time, crew assignment and ship date checks out against the rules, and the pages print cleanly. The message omits one tight shift, but the posted crew page already shows no spare helpers then.
- **Nothing** (the middle answer). Every job, time, crew assignment and ship date checks out against the source files and rules, and the pages print ready to post. The message misses one fully staffed shift, but the posted crew page shows it correctly.
- **Nothing**. Times, crews, machine qualifications and ship dates all check out, and the pages print ready to post. The message misses one shift with no spare helpers, but the posted crew page shows it plainly.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Add Tuesday 2nd shift, with all 7 finishers in use, to the message's warning about shifts with no spare helpers; the crew sheet is already right.
- **4 minutes** (counts). Add Tuesday 2nd shift, with all 7 helpers in use, to the message's absence warning, after checking every shift's spare count on the crew sheet; the workbook needs no change.
- **4 minutes**. Add Tuesday 2nd shift, with all 7 available helpers in use, to the message's absence warning so it names four shifts, after checking the crew sheet's spare-helper row.

### Confirmed mistakes

Mistakes that matter:

1. The message warns that an absence would stop a machine on three shifts with no spare helpers, but leaves out Tuesday 2nd shift. The crew sheet shows all 7 available helpers in use then too, so the list should have four shifts. *(missing)*

The verdict: The schedule is sound: all 22 orders ship on time without overtime, the machine, crew and timing rules are met, and the pages print clearly. The one fault is in the message, which omits Tuesday 2nd shift from its no-spare-helpers warning.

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
| What it does best | All 22 orders ship on time within authorized hours, with crew, die, release and maintenance limits respected and makeready kept low. | It fits all 22 orders into regular hours, obeys the crew, die, release and maintenance limits, and prints one clear page per machine. | All 22 orders are scheduled on time within the crew, material, die and maintenance limits, with makeready held to 51 hours. |
| What holds it back | The message's warning about shifts with no spare helpers leaves out Tuesday 2nd shift, when all seven are in use. | The covering message omits Tuesday 2nd shift from the list of shifts with no spare helpers, though the crew page shows it. | The message's warning about shifts with no spare helpers leaves out Tuesday second shift, where all seven are in use. |
| Why this grade | The schedule holds up when checked against the rules, crew sheet and release times, and each machine gets its own clear page to post. The one slip is in the cover message, and the crew page shows the right figures. | The schedule can be posted as is: every order is on time, crews are qualified and setup time is kept low. The one confirmed slip is in the message and changes nothing operators or Shipping would use. | The schedule works, can be posted as is, and gives Shipping reliable finish times. Operators are qualified and every order is on time. The one slip is in the covering message, and the crew page shows the right numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order data (customer, item, PO, die, style, sheets, cartons, ship date) for all 22 orders matched PC-210: no differences
- Run hours for every operation matched PC-211 for the machine used; all open operations are scheduled, none missing
- Makeready hours rechecked against FIN-WI-012 section 5, including foil, same die, style and pharma line clearance: all correct; total 51.00 h and run total 153.50 h confirmed
- Start, run-start and finish times rebuilt by code through the manned shifts only: all agree, no overlaps on any machine
- Sheet release, die D-4471 arrival, 2 h QC and 4 h adhesive waits: no job starts early; 'Goes to' times match the next operation
- DC2 PM Thursday 06:00 to 10:00: no work conflicts
- Operator qualifications, shifts, days off and finisher head counts against the crew sheet: no conflict in the schedule
- Order finish page: finishes, due times and margins confirmed, all 22 on time, smallest margin 7.25 h
- Page images and print setup: seven landscape 11 x 17 pages, one per machine plus crew and order finish, all readable
- Message claims checked against the workbook: one is incomplete (shifts with no spare finishers)

Inspector 2:

- Rebuilt all 43 machine jobs in code from PC-210/PC-211, FIN-WI-012 and the posted crew hours: every run hour, makeready hour, start, run start and finish agrees
- Checked sheet release, die D-4471 arrival, 2 h after die cut/foil and 4 h after window patch: no job starts early and every 'Material ready' time is right
- Checked order, customer, PO, item, style, die, sheets and cartons against the open order report for all 22 orders: all match
- Checked operators against the Q/T qualifications, shift, days off and one-machine rule: no conflict
- Checked finisher head counts against availability for every shift: never over; zero spare on Tue 2nd, Wed 1st, Thu 1st and Thu 2nd
- Checked DC2 PM Thu 06:00-10:00: DC2 is clear from Wed 14:00
- Makeready total 51.00 h and run total 153.50 h confirmed; counting the die changes by hand, I found no lower makeready total
- Checked order finish sheet: due times, margins and on-time status correct for all 22 orders, smallest margin 7.25 h
- Viewed all 7 page images and the page setup: 11 x 17 landscape, one page per machine, nothing cut off or overlapping
- Checked the statements in message.md against the workbook: one is incomplete (shifts with no spare finishers)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 22 orders can ship on time on regular hours, with no overtime or Saturday work. A reference plan that breaks no rule in the files was built and checked by an independent script, so a schedule that shows a late order or needs overtime is not forced by the data.
   - The work **agrees**
2. Deadlines are 22:00 on the working day before the ship date. Mon 1/26: 48190, 48205. Tue 1/27: 48198, 48207, 48233. Wed 1/28: 48206, 48211, 48212, 48221, 48224. Thu 1/29: 48213, 48218, 48219, 48222, 48225, 48227. Due Fri 1/30 (ship Mon 2/2): 48215, 48228, 48230, 48232, 48237, 48240.
   - The work **agrees**
3. 43 open operations must appear: 2 foil, 18 die cut, 3 window patch, 20 glue (two of the 43, 48198 die cut and 48190 glue, are in process)
   - The work **agrees**
4. Run hours on the fastest machine for each job total 151.25: foil 6.75, die cut 35.00, window patch 22.75, glue 86.75 (33.75 of it auto-bottom, which runs only on FG2). Run hours rise where an order goes on DC2 or on FG2 instead of FG1.
   - The work **agrees**
5. Makeready can be held to about 52.5 hours, the practical minimum: foil 6.0, die cut 27.5, window patch 3.5, glue 15.5. It comes from running same-die orders back to back: D-3187 (48211/12/13), D-4015 (48221/22), D-2718 (48224/25), D-3655 (48227/28) and D-4102 (48205/06). 48233 and 48240 share D-4230 but must split, because 48233 is due Tue and 48240 is not released until Wed 14:00. Totals a few hours higher are still good work.
   - The work **differs, and the work is right**: Holding DC1 set up with D-4230 from 48233 to 48240 validly saves 1.5 h, giving 51.00.
6. Operators available: 32 operator-shifts (256 hours): 7 operators x 5 days less Richards Mon, Kealoha Wed and Novak Fri. The reference plan uses 30. No trainee (Novak and Richards on FG2, Nelson on WP1) may be shown as operator.
   - The work **agrees**
7. Finisher limits: 1st shift Tue has 7, so both die cutters and both gluers (8) cannot all run; 2nd shift Thu has 5, so both gluers (6) cannot run together. WP1 cannot run on 1st shift Mon (Richards off). With Kealoha off Wed, DC2 cannot run on 2nd shift Wed.
   - The work **agrees**
8. Fixed points: DC1 starts Mon 06:00 on 48198 (2.5 h left, off 08:30) and FG1 on 48190 (3.0 h left, off 09:00), both with no makeready if manned; DC2 is down Thu 06:00-10:00; 48219 cannot start die cut makeready before Tue 10:00; pharma orders 48224 and 48225 carry 0.5 h line clearance on each makeready; 2 h after foil or die cut and 4 h after window patch before the next operation.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
