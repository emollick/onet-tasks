# Build the October four-week plant schedule

[All jobs](../../../README.md) › [Management](../../README.md) › [Biomass Power Plant Managers](../README.md) › everyday assignment for O\*NET task 15474

> **O\*NET task:** Plan and schedule plant activities, such as wood, waste, or refuse fuel deliveries, ash removal, and regular maintenance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule four weeks of fuel deliveries, ash hauling, maintenance and a three-day boiler outage at a small wood-fired power plant, keeping fuel and ash levels within limits. |
|:---|:---|
| Employer (invented) | India Basin Resource Recovery, San Francisco, CA |
| To hand over | Excel workbook with fuel, ash, maintenance and outage schedules and a one-page wall calendar |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **5 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **India Basin Resource Recovery, Power Plant, San Francisco**  
> **October planning meeting, Tuesday September 22, 2026, 1:00 pm**  
> Present: Judith Hunt, Edward Salazar, Patricia Foster, Astrid Smith, Sven Holmes, Andrea Stephens  
> Notes typed by J. Hunt
>
> **Action item 3. Edward Salazar. Due Friday September 25, noon.**
>
> Edward to issue the four-week plant schedule, Monday October 5 through Sunday November 1. One Excel workbook (.xlsx), holding:
>
> 1. **Fuel.** Loads by supplier for every day, BDT received, BDT burned, pile at end of day. Weekly totals against contract minimums and maximums and the three blend limits.
> 2. **Ash.** Fly and bottom ash loads by day, with silo and bunker levels at end of day.
> 3. **Maintenance.** Every work order due in the period: WO number, date, who is on it, hours. Daily hours per person against the cap.
> 4. **Outage F26.** Every job with start and finish, day and hour, and the people on it.
> 5. **Calendar.** All four weeks on one page, 11x17 landscape, for the control room and the scale house wall. Trucks in, ash out, maintenance, and what is out of service. It must read from six feet away and agree with the other sheets.
>
> Agreed in the meeting:
>
> - OPS-014 Rev 7 governs. No exceptions this month.
> - The pile closes November 1 at 1,200 BDT or better. I do not want to go into the rains short.
> - Contract minimums are met every week, the outage week included. We are not paying for loads we did not take.
> - Pile, silo and bunker levels are to be live formulas. Patricia will change load counts as trucks slip, and the levels must follow.
> - Where a job is moved off its due date, put the reason beside it in a few words.
> - No placeholders and no "TBD". Patricia sends loads to suppliers and Sven calls contractors straight from this workbook on Friday afternoon.
>
> Files are in the folder: OPS-014, Q4 fuel terms, Sven's work order list and crew sheet, the F26 scope, Patricia's opening numbers, Andrea's outage approval.
>
> J.H.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMMS\_WO\_List\_2026-09-21.xlsx](inputs/CMMS_WO_List_2026-09-21.xlsx) · Excel workbook, 13 KB
- [Crew\_Availability\_Oct2026.xlsx](inputs/Crew_Availability_Oct2026.xlsx) · Excel workbook, 6 KB
- [Fuel\_Supply\_Terms\_Q4\_2026.xlsx](inputs/Fuel_Supply_Terms_Q4_2026.xlsx) · Excel workbook, 8 KB
- [OPS-014\_Planning\_Basis\_Rev7.pdf](inputs/OPS-014_Planning_Basis_Rev7.pdf) · PDF, 6 KB
- [Outage\_Scope\_F26.docx](inputs/Outage_Scope_F26.docx) · Word document, 38 KB
- [Outage\_window\_and\_bookings.eml](inputs/Outage_window_and_bookings.eml) · email, 1 KB
- [Yard\_opening\_numbers\_and\_notices.eml](inputs/Yard_opening_numbers_and_notices.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Plant\_Schedule\_2026-10-05\_to\_2026-11-01.xlsx](output/Plant_Schedule_2026-10-05_to_2026-11-01.xlsx) · Excel workbook, 74 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The four-week schedule is done, in one Excel workbook with the five sheets Judith asked for. It stays inside every OPS-014 Rev 7 limit. I checked it against the work order list, crew sheet and F26 scope, and all 53 work orders due in the period are in it.
>
> | | Planned | Limit |
> |---|---|---|
> | Pile at close, November 1 | 1,255.5 BDT | 1,200 or better |
> | Highest / lowest day-end pile | 1,505 / 986 BDT | 1,550 / 840 |
> | Urban wood, worst week | 62.5% | 65% |
> | Orchard wood, worst week | 21.2% | 25% |
> | Moisture, worst week | 28.8% | 30% |
> | Highest silo / bunker | 32.3 / 43.8 tons | 40 / 50 |
> | Ash call-outs | 6 days, \$2,460 | |
>
> **Watch these**
> - **Ash before the outage:** the fly ash loads on October 8, 13, 15 and 19 must all go. They bring the silo to 6.3 tons for the rotary valve job, which needs 8 or less. Start-of-day margins are thin: 22.40 tons on October 15 and 22.56 on October 19, against the 22 needed to load.
> - **Outage-week fuel:** Week 3 has no spare loads above the contract minimums, because the pile rises all week. A missed load has to be made up by Saturday October 24.
> - **Refractory:** it finishes at midnight Wednesday, 6 hours ahead of the latest time that still allows 24 hours of cure.
>
> **My decisions; change any you don't like**
> - **Crane inspection:** moved up to October 13, so a finding can be fixed before F26.
> - **Hog hammers:** moved to October 16, so the feed line is running for the infrared survey on October 15.
> - **Cooling tower fan:** moved to October 29, to keep full cooling for the CEMS audit.
> - **Scale calibration and loader service:** both are in outage week, when trucks are fewest.
> - **Contractor arrival times:** I set 07:00 where the files gave none. The call list is on the Maintenance sheet, but the files have no company names or phone numbers, so it shows trades only.
>
> **For Sven:** the work order list has no weekly work orders due October 2, and that includes the fire pump churn test, a regulatory item. It falls before this schedule, but someone should check.
>
> Patricia changes the yellow cells only. Levels, limit checks and the calendar follow, and anything over a limit turns red. If she moves a job, the "Why moved" text has to be retyped by hand. Print the calendar at 11x17 and look at it on the wall before posting; I checked it only on screen.
>
> The workbook is `output/Plant_Schedule_2026-10-05_to_2026-11-01.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Fuel, ash, maintenance and outage plans meet the plant's rules, contracts and fixed bookings, and the wall calendar agrees with them. The two small slips change no load, date or call, and the limit checks flag an overfull Saturday.
- **Nothing** (the middle answer). Loads, ash, repairs, outage jobs and wall calendar agree with each other and meet the plant's rules. The loose Saturday note misleads little: the yard supervisor knows delivery days, and the sheet flags any load that breaks a limit.
- **Nothing**. Fuel, ash, maintenance, outage and wall calendar agree and stay within the plant's rules. The Saturday make-up note is slightly loose, but the fuel supervisor knows delivery days and the sheet flags any overload.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the note under the Fuel sheet tables to say missed outage-week loads must be made up by Friday October 23, because Saturday is full and two suppliers don't deliver then.
- **5 minutes** (counts). Reword the note under the Fuel tables: missed outage-week loads must be made up by Friday October 23, because Saturday is full and two suppliers don't deliver then.
- **5 minutes**. Reword the note under the Fuel tables so missed outage-week loads must be made up by Friday October 23, because Saturday is full and two suppliers don't deliver then.

**Confirmed mistakes**

Mistakes that matter:

1. A note on the Fuel sheet says a load missed in outage week can be made up by Saturday October 24. Saturday is already at its six-truck limit, and two suppliers do not deliver then. The practical deadline is Friday October 23; waiting risks paying for an untaken load. *(reasoning or advice)*

Slips that would do no harm:

1. The Ash sheet's count of hauler days always subtracts four for weekly totals, so it reads one day short if a week has no ash haul. It is correct as issued, and the dollar total stays right. *(does not work)*

The verdict: A thorough, usable plant schedule: fuel, ash, maintenance and outage plans meet the limits, the levels recalculate, and the wall calendar agrees. One note needs correcting before use, because it wrongly offers Saturday October 24 for making up missed fuel loads.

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
| What it does best | Every fuel, ash, crew and outage limit is met at once, with live formulas and checks that flag trouble when a truck slips. | Fuel, ash, crew and outage plans all fit the plant's limits together, with live levels and checks that update when truck counts change. | It meets every fuel, ash, crew and outage limit at once, with live levels and checks that follow when a truck count changes. |
| What holds it back | A Fuel sheet note says missed outage-week loads can be made up Saturday, but Saturday is full and two suppliers do not deliver then. | A fuel note says missed outage-week loads can be made up Saturday October 24, when the scale is full and two suppliers do not deliver. | A fuel note says missed outage-week loads can be made up by Saturday, when the scale is already full and two suppliers do not deliver. |
| Why this grade | The schedule works as issued: contracts met, pile closes at 1,255 tons, all 53 jobs placed legally, outage sequence sound, calendar agrees. One misleading make-up note matters only if a truck slips, and is a one-line fix. | All 53 due jobs are scheduled within the rules, the fuel pile closes at 1,255.5 tons against a 1,200 target, and contract minimums are met. One misleading catch-up note is easily corrected; most managers would miss more. | All five sheets are complete, agree with each other and can be used Friday for supplier and contractor calls. Most managers would break at least one of these interlocking limits. The one wrong note matters only if a load slips. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Fuel, ash, crew, outage and calendar plans agree and stay within the plant's limits. The Saturday make-up date is wrong, but the sheet shows Saturday full and flags extra trucks. Stale notes matter only if jobs move.
- **Nothing** (the middle answer). Fuel, ash, staffing and outage plans stay within the plant's limits, and the sheets agree. The Saturday make-up note is slightly wrong, but Patricia knows the delivery days and the workbook flags any overloaded day.
- **Nothing**. All five sheets are complete, agree with each other and stay inside the plant's limits. The wrong Saturday make-up date is a side note; trying it turns a check red, and the fuel supervisor knows her delivery days.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Change the make-up deadline to Friday October 23 in the Fuel sheet note and the message, adding that Saturday is full and two suppliers do not deliver then.
- **5 minutes** (counts). Change the make-up deadline to Friday October 23 in the Fuel sheet note and the message, adding that Saturday is full and two suppliers don't deliver then.
- **8 minutes**. Change the make-up deadline from Saturday October 24 to Friday October 23 in the Fuel sheet note and the message, saying Saturday is full and two suppliers don't deliver then.

### Confirmed mistakes

Mistakes that matter:

1. The Fuel sheet and message say a fuel load missed in outage week can be made up by Saturday October 24. Saturday is already at its six-truck limit, and two suppliers do not deliver then. The practical deadline is Friday October 23. *(reasoning or advice)*

Slips that would do no harm:

1. The message says only the "Why moved" text needs retyping when a job moves. The Fuel sheet's typed notes on tipper, loader and scale closures also stay on the old date, though the limits and calendar update correctly. *(does not work)*

The verdict: A strong, usable schedule: fuel, ash, maintenance and outage plans meet every limit, and the levels and wall calendar update when loads change. Its one harmful error is naming a full Saturday as the make-up deadline for missed outage-week loads; it should be Friday.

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
| What it does best | It fits fuel, ash, crew hours and outage jobs inside every plant limit at once, with live levels and checks that flag problems. | All five sheets tie together with live levels and limit checks, and every fuel, ash, crew and outage rule is met with reasons given. | It fits fuel, ash, maintenance and outage work inside every plant limit at once, with live levels and checks that turn red. |
| What holds it back | It says missed outage-week fuel loads can be made up by Saturday October 24, but that day is already full. | It says missed outage-week loads can be recovered by Saturday October 24, but Saturday is full and two suppliers do not deliver then. | It says missed outage-week loads can be made up by Saturday October 24, but Saturday is full, so Friday is the real deadline. |
| Why this grade | All five sheets are there, agree with each other and respect the plant's rules, where most managers would miss a clash or two. The one wrong make-up deadline matters only if a truck slips, and the sheet flags an overloaded Saturday. | The schedule keeps every plant limit, places all 53 work orders and the outage correctly, and updates itself when loads change. One catch-up date is a day late, but the plan itself is sound and usable Friday. | All five sheets are complete, agree with each other and obey the plant's rules, so loads and contractor calls can go out Friday. The wrong catch-up day matters only if a truck slips, and the sheet would flag it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Work orders: all 53 open orders due Oct 5 to Nov 1 are in. Due dates, tags, frequency, Reg flags, hours and conditions match the CMMS list. The cancelled duplicate and later-due orders are correctly left out.
- Fuel: the daily pile, weekly contract minimums and maximums, urban, orchard and moisture limits, truck and tipper limits, supplier closures and the 1,255.5 BDT close all check out.
- Ash: silo and bunker levels, 22-ton start-of-day rule, landfill closure, two-day hauler notice, F26 additions (4 and 12 tons) and 6 call-outs at \$2,460 all check out.
- Maintenance: date windows, Reg never late, one FEED job a day, material ETAs, vacation and training, and 6 h and 12 h caps all hold.
- F26: job order, hours, crew overlaps, silo at 6.34 tons before the rotary valve job, 24 h cure, inspector slot and 18:00 close-up all hold.
- Live formulas: I recalculated the workbook with slipped trucks, a lost ash load and a moved tipper job. Levels, checks and calendar followed, and limit breaches were flagged.
- Calendar: one 11x17 landscape page with nothing cut off or overlapping. It agrees with the other sheets.
- Week 3 recovery advice: I moved one load each from East Bay, San Joaquin, Coastside and Bay Tree from Fri Oct 23 to Sat Oct 24. All four gave TRUCKS OVER.

Inspector 2:

- Rebuilt the pile day by day from 1,310 BDT: closes at 1,255.5, high 1,505, low 986. Matches the workbook and message.
- Supplier weekly minimums and maximums, daily maximums, closed days, tipper, loader, scale and Saturday truck limits: all met as planned.
- Blend by week: urban 62.5% worst, orchard 21.2% worst, moisture 28.8% worst. All correct and inside the limits.
- Silo and bunker levels, 22-ton start-of-day rule, landfill closure, F26-02 lockout, 4-ton and 12-ton clean-down additions, and 6 call-outs at \$2,460: correct.
- Work order list: 53 open orders due in the period, all present, with the cancelled duplicate and the November orders left out. Windows, regulatory dates and material dates are met.
- Crew hours against the availability sheet: nobody is over the cap or planned while on vacation, training or start-up support.
- F26 sequence, 24-hour cure, inspector slot and door closing by 18:00 Thursday: all scope conditions met.
- Changed loads, ash trucks and job dates in a copy and recalculated: levels, checks and calendar followed. Typed notes did not.
- Added one load to Saturday October 24 in a copy: the day went to 7 trucks against 6 and flagged TRUCKS OVER. An East Bay load that day flagged SUPPLIER DAY.
- Calendar: one 11x17 landscape page, nothing cut off or overlapping, and it agrees with the other sheets.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fuel burn for Oct 5 to Nov 1 is 4,050 BDT: 23 full days at 168, 126 on Oct 19, 0 on Oct 20-22, 60 on Oct 23. From an opening pile of 1,310, receipts must total at least 3,940 BDT to close at 1,200 or better. The Nov 1 close can be at most about 1,304 without breaking the 1,550 high limit earlier that week.
   - The work **agrees**
2. The pile must be drawn down before the outage, to 1,048 BDT or less at the end of Sunday Oct 18 (and never under 840). Contract minimums in the outage week are 47 loads, 788 BDT (IBL 17, EBP 10, SJO 8, CFF 8, BTC 4), against only 522 BDT burned, and the pile peaks on Friday Oct 23.
   - The work **differs, and the work is right**: Drawdown to 986 and Friday peak fit, but the outage-week minimums total 778 BDT, not 788.
3. Every week must hold contract minimums and maximums and the blend limits: urban (IBL+EBP) 65% of BDT or less, orchard 25% or less, moisture 30% or less. At bare minimums the outage week is 63% urban, 18% orchard and about 26.5% moisture. No EBP or BTC on Oct 12, no SJO on Oct 8-9, no EBP or SJO on the tipper service day, no Sunday loads.
   - The work **agrees**
4. Fly ash needs 5 or 6 loads of 20 tons. Four must be gone before the rotary valve job, leaving 6.3 tons in the silo against the 8-ton limit for starting it. One workable set is Oct 8, 13, 16, 20 (before the valve lockout) and 27, closing at 37.5 tons; a sixth on Oct 30 closes at 17.5.
   - The work **agrees**
5. Bottom ash needs 3 or 4 loads of 22 tons, including the 12 tons from the pit clean-out. Four on Oct 8, 16, 20 and 27 all pair with fly ash loads and close at 25.1 tons. No ash trucks on Oct 12 (landfill closed).
   - The work **agrees**
6. Maintenance carries 53 work orders: 39 outside the outage scope and 14 in F26. Left out are the September rows, the cancelled C-2 duplicate and the three due Nov 4-6 (C-1, CWP-A, FD-1). Hog hammers go on Oct 14 or later and compressor AC-1 on Monday Oct 26 or later because of parts. The reclaim house vacuum clean (8 h) must go in the Oct 20-22 outage because feed can be down only 5 h with the unit on.
   - The work **agrees**
7. Fixed or bounded jobs: crane inspection by Oct 16, hydrant test by Oct 14, infrared survey, generator run and DCS backup before the Oct 19 shutdown, CEMS audit Oct 28, ash composite sample on a day with both fly and bottom loads between Oct 9 and Oct 16 at full load, week of Oct 19 weekly tasks for the day crew on Monday Oct 19. Tipper service fits best on Oct 12 (EBP closed) and not on a FEED job day.
   - The work **agrees**
8. Outage critical path: open doors Oct 20 12:00-15:00, water wash 15:00 to Oct 21 01:00, grate Oct 21 06:00-16:00, refractory 16:00-24:00 (done by 06:00 Oct 22 for 24 h cure), inspection Oct 22 08:00-11:00, close-up 4 h done by 18:00 Oct 22. Rotary valve comes before the baghouse clean-down. Mechanics' outage hours total 72 of 108 available; E&I 14 of 36.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
