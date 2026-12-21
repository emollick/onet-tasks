# Schedule the PD-4 Rev C prototype build

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16485

> **O\*NET task:** Plan or schedule engineering research or development projects involving microelectromechanical systems (MEMS) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the schedule, Gantt chart and tool bookings for a prototype microfluidic chip build, and pick the cheapest way to meet the November review date. |
|:---|:---|
| Employer (invented) | Cross Bayou Instruments, Shreveport, LA |
| To hand over | Excel workbook with schedule, one-page Gantt chart and tool booking list |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **15 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roy McDonald <rmcdonald@crossbayouinst.com>  
> **To:** Yuki Palmer <ypalmer@crossbayouinst.com>  
> **Date:** Wednesday, July 15, 2026, 2:24 PM  
> **Subject:** PD-4 Rev C schedule
>
> Hey Yuki,
>
> Can you put the Rev C build schedule together? Everything's in the folder: Julia's kickoff notes, Kevin's traveler, Floyd's cleanroom calendar, Marcus's lead times, the mask quote, and the Rev B schedule with what things really took.
>
> Take it from Monday the 20th through the design verification review. Charlotte wants that review held by Friday, November 20. See where we land with nothing rushed. If that's too late, pick the cheapest thing on the "ways to buy time" list that gets us in, and make that the plan.
>
> One Excel workbook is all I need:
>
> - The schedule, set up more or less like the Rev B one. Every traveler step on its own line, plus the design work, orders, assembly, test and review, with owners, what each one waits on, days, start and finish. Mark the critical path.
> - A Gantt that prints on one 11x17 page. I'll pin it up by the gowning room.
> - A list of tool days by tool and date, so Floyd can go ahead and book us.
>
> At the top of the schedule, give me a few lines I can read out to Charlotte: the review date with nothing rushed, the date on the plan you picked and what it costs, what's driving it, and the one or two places where a small slip would really hurt us.
>
> Friday's good. Marcus wants to cut the first PO Monday morning.
>
> Thanks, man. No need to make it fancy.
>
> Roy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cleanroom\_calendar\_Jul-Dec\_2026.xlsx](inputs/Cleanroom_calendar_Jul-Dec_2026.xlsx) · Excel workbook, 13 KB
- [PD4B\_schedule\_as-run.xlsx](inputs/PD4B_schedule_as-run.xlsx) · Excel workbook, 8 KB
- [PD4C\_kickoff\_notes\_14Jul2026.docx](inputs/PD4C_kickoff_notes_14Jul2026.docx) · Word document, 38 KB
- [PD4C\_lead\_times\_Contreras.eml](inputs/PD4C_lead_times_Contreras.eml) · email, 2 KB
- [PD4C\_traveler\_draft0.3.xlsx](inputs/PD4C_traveler_draft0.3.xlsx) · Excel workbook, 8 KB
- [Sabine\_Photomask\_quote\_Q26-0718.pdf](inputs/Sabine_Photomask_quote_Q26-0718.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PD4C\_schedule.xlsx](output/PD4C_schedule.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="362"></a>

Covering note. The graders had it too.

> Roy,
>
> The Rev C schedule is done: one workbook with the schedule, the Gantt on one 11x17 page, and Floyd's 34 tool days. The lines for Charlotte are at the top of the first tab.
>
> - **Nothing rushed:** the review lands Wednesday, December 2, six working days late.
> - **The plan:** rush only the nozzle mask (NZ1), for \$780. The review moves to Thursday, November 19, with Charlotte's full contingency week still in it. A Saturday on the DRIE also gets us to November 19, but costs \$1,450.
> - **What's driving it:** the SOI wafers land August 31. Both lots then have to clear the DRIE before its annual service on September 23.
>
> **Where a small slip hurts**
> - **SOI wafers:** one day late is fine. Two days late puts the review at December 2. Rev B's came a day late.
> - **Nozzle short loop:** the recipe has to freeze in two passes by August 14, before Kevin's week off. A third pass also means December 2.
> - **Fallback:** if one of these happens, Saturday, September 19 on the DRIE gets us back to November 19. That makes \$2,230 in total. If both happen, we'd need September 12 too, for \$3,680.
>
> **What has to happen**
> - **Monday, July 20:** Marcus's first PO is the standard Norlund SOI order, not the distributor stock.
> - **Friday, July 24:** the NZ1 mask PO goes out marked rush. No POs fall on the days Marcus is out.
> - **By July 31:** I put the nozzle lot's clean and oxidation on August 3 and 4, so Kevin's traveler needs to be at 1.0 by then. Those two steps can move later if it isn't.
>
> **Two things to ask Floyd; both are free**
> - Can he hold the DRIE for us on September 17 and 18? Those are the only spare days before the service, and they aren't in the 34.
> - Can he run the chamber litho (C-30) as one long day? It's 36 minutes over a tool day, so it books as two. In one day, the SOI could be three days late and we'd still make November 19.
>
> Dates are typed in, like Rev B, so if something moves, the later lines need rechecking against Floyd's calendar. I added a Backup tab with every option's cost and date, the assumptions, and the nothing-rushed dates.
>
> The file is `output/PD4C_schedule.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The dates, cost and tool bookings hold up against the cleanroom calendar, and the cheapest fix was chosen. The August 14 trial deadline is stated too strictly, but that errs safe and changes no booking, order or decision.
- **Nothing** (counts). It picks the cheapest fix that meets the deadline, every machine booking falls on an open day, and all requested parts are there. The August 14 trial deadline is slightly overstated, but nobody would act differently.
- **Nothing**. The dates, costs and tool bookings I checked match the source files, and the cheapest workable option was chosen. The August 14 trial deadline is stated a little too strictly, but that changes no booking, order or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary says the nozzle etch trials must work by August 14, and line 17 says the recipe "has to freeze here". Finishing as late as August 25 still holds the November 19 review, as the sheet's own spare-days column shows. The real limit is no third pass. *(wording)*

The verdict: A dependable schedule: the review dates, the \$780 fix, tool bookings, spare days and one-page chart all hold up against the source files. Its one flaw is calling August 14 a hard deadline for the etch trials, when two working days can be absorbed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds the cheapest fix, one \$780 rushed mask, and proves it by dating every alternative against the real tool and staff calendars. | It finds the cheapest fix, one \$780 rush mask, and proves it against every tool closure, absence and lead time in the folder. | It finds the cheapest fix that works, a \$780 rush on one mask, and backs it with day-by-day tool dates that fit every closure. |
| What holds it back | Dates are typed in rather than calculated, so any slip means reworking by hand, and the August 14 etch-trial deadline is overstated. | It calls August 14 a hard deadline for the nozzle trials, though its own spare-days column shows a little slack. | Dates are typed in rather than calculated, so any slip means reworking later lines by hand, and the August 14 etch deadline is overstated. |
| Why this grade | The dates respect tool closures, absences and lead times, and the plan meets the deadline for \$780. The summary, one-page chart and booking list are ready to use. Most professionals would miss a constraint or test fewer options. | The dates hold up against the calendar and lead times, and the plan is the cheapest that works. The summary can be read aloud, the chart fits one page, and the slip tests go beyond what most would provide. | The dates hold up against tool closures, absences and lead times. It picks the cheapest rush that meets November 20, prices a fallback, and gives Roy all three sheets. Most professionals would miss some of these constraints. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The dates, costs, bookings and chosen option hold up against the source files. The August 14 recipe deadline is stricter than necessary, but it is still the planned date, and a third trial would indeed miss November 20.
- **Nothing** (the middle answer). The dates, costs, bookings and one-page chart fit the source files, and the cheapest fix is right. The August 14 recipe deadline is stricter than necessary, but it is the planned date and errs safely.
- **Nothing**. Dates, costs and tool bookings I checked fit the calendar and vendor lead times, and the cheapest fix was chosen. The August 14 recipe deadline is slightly too strict, but it errs safe and changes no order or booking.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Re-trace the dates, then reword Charlotte's line, the line 17 comment and the message: August 14 is planned, August 25 is the latest, and a third pass still means December 2.
- **15 minutes** (counts). Check the later steps against the cleanroom calendar, then reword the Charlotte line, line 17 comment and message: August 14 is planned, August 25 is the latest, a third pass still misses.
- **20 minutes**. Confirm August 25 against the cleanroom calendar, then reword the lines for Charlotte, the line 17 comment and the message: planned August 14, latest August 25, third pass still too late.

### Confirmed mistakes

Mistakes that matter:

1. The lines for Charlotte, the line 17 comment and the message say the nozzle etch recipe must be frozen by August 14. It can freeze as late as August 25 and the review still holds November 19, as the sheet's own two spare days show. *(reasoning or advice)*

The verdict: A dependable schedule: the dates, cheapest fix (\$780 for one rushed mask), tool bookings and one-page chart all check out against the source files. Its one error is calling August 14 the last day to settle the nozzle recipe, when August 25 still works.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the cheapest fix, one \$780 rushed mask, and proves it by comparing every option against tool closures and people's absences. | It finds the cheapest fix, a \$780 rush on one mask, and backs it with a schedule that respects every tool and staff conflict. | It picks the cheapest fix, a \$780 rush on one mask, and backs it with a schedule whose bookings all fall on open tool days. |
| What holds it back | It tells Charlotte the nozzle recipe must freeze by August 14, when August 25 would still hold the review date. | It tells Charlotte the nozzle recipe must freeze by August 14, when the schedule could absorb a freeze as late as August 25. | It tells Charlotte the etch recipe must freeze by August 14, when it could slip to August 25 without moving the review. |
| Why this grade | Dates, chosen plan, cost and tool bookings hold up and can be used Monday. The one confirmed error overstates a deadline, which errs on the safe side. Most professionals would miss some calendar conflicts or skip the slip analysis. | The dates, cost and tool bookings hold up against the calendar, and the cheapest workable option was chosen. Fallbacks are tested too. The one confirmed error overstates a deadline on the cautious side and does not change the plan. | The dates, cost and choice of fix are right, and all 34 tool bookings fit the cleanroom calendar. The chart fits one page. The one real error overstates a deadline, which errs on the safe side. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the schedule in code from the traveler, calendar, lead times and Rev B actuals: every start and finish I compared in the plan matches, with the review on Thu 19-Nov
- Nothing-rushed case: review on Wed 2-Dec, six working days past 20-Nov, as stated
- All ways to buy time re-run (NZ1 rush, other masks, each Saturday, second rig, distributor SOI): dates and costs match, and \$780 is the cheapest that makes the date
- Slip cases re-run (SOI 1, 2, 4 and 5 days late, third pass, both together, with and without Saturdays): results match. The 4-days-late case with 19-Sep holds only if N-100 gives up the wet bench on 8-Sep
- Room (days) column: every value matches my own slip runs
- Tool days: all 34 recalculated from setup + loads x min / 360. They fall on open calendar days with no double booking and none on Kevin's PTO
- Order lead times counted from the day after the PO with Labor Day excluded: 31-Jul, 19-Aug, 31-Aug, 10-Sep and 24-Aug are all correct
- Endurance: 1E9 cycles at 2 kHz is 5.8 days; loads and unloads fall on days Julia is in
- Gantt: every bar's cell colours checked against the schedule dates, all match; it prints on one 11x17 landscape page and is readable
- Deliverables: schedule with every traveler step, owners, waits-on and critical path, plus Gantt, tool-day list and Charlotte summary are all present

Inspector 2:

- Built an independent scheduler from Floyd's calendar, the traveler, lead times, people out and Rev B actuals. All plan dates and nothing-rushed dates matched the workbook line for line.
- Job times: (setup + loads x min)/360 rounded up for every traveler step. All match, total 34 tool days.
- Tool days list: every date is open on the calendar, with no Kevin DRIE in his week off and no double booking.
- Options table: all 10 cost and review-date pairs reproduced. NZ1 rush at \$780 is the cheapest option that makes 20 Nov.
- Slip table: SOI +1, +2, +4 and +5 days, third pass, both together, and C-50 overruns all reproduced, with and without the Saturdays.
- Claim that C-30 in one day allows the SOI to be 3 days late: reproduced.
- Room column: recomputed by extending each line until the review passes 20 Nov. All values match.
- Order dates: 5, 10, 20, 30 and 35 business-day counts correct with Labor Day excluded. No PO falls on 30 or 31 July.
- Endurance: 1E9 cycles at 2 kHz is 5.79 days. Load and unload dates fall on working days when Julia is in.
- Gantt: bar cells checked against start and finish for every row, all correct. Page setup is 11x17 landscape, fit to one page, and readable.
- Headline text compared with the Room column: one conflict, on the 14 August freeze date.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nothing rushed: design verification review lands Wednesday 2 December 2026, past the 20 November target. Follows from 6 h tool days, next-day moves, tool calendar, people out, Rev B actual days and 5 days of contingency.
   - The work **agrees**
2. Why the standard plan is late: NZ1 mask arrives 7 Aug, short loop pass 2 etch misses Kevin's week out (17-21 Aug) and moves to 26 Aug, recipe freezes 28 Aug. The nozzle lot then shares the DRIE with the chamber lot, they need one day more than is open before the 23-25 Sep maintenance, and the last chamber etch day falls on 30 Sep.
   - The work **agrees**
3. Cheapest fix: rush the NZ1 mask only, \$780 (Sabine quote). Review moves to Thursday 19 November 2026. One DRIE Saturday (\$1,450) or distributor SOI (\$3,900) also gives 19 Nov but costs more; the second endurance rig alone (\$2,400) gives 24 Nov and misses; rushing only PL1, CH1 or ME1 changes nothing.
   - The work **agrees**
4. Multi-day tool jobs from the traveler (setup + loads x minutes, 6 h days, rounded up): plenum DRIE N-90 16.0 h = 3 days; chamber DRIE C-50 23.4 h = 4 days; thick resist litho C-30 6.6 h = 2 days; dicing B-70 16.8 h = 3 days; die inspection B-80 10.5 h = 2 days. All other tool jobs are 1 day.
   - The work **agrees**
5. Endurance: 1E9 cycles at 2 kHz is 138.9 h, about 5.8 days, so 6 calendar days per batch. Two batches in series; in the picked plan 27 Oct to 2 Nov and 2 Nov to 9 Nov.
   - The work **agrees**
6. Key dates in the picked plan: NZ1 PO 24 Jul, mask in 31 Jul; recipe frozen 14 Aug; SOI in 31 Aug; chamber DRIE 9, 10, 11 and 16 Sep; bond 18 Sep; anneal 21 Sep; dice 29 Sep to 1 Oct; assembly 6 to 19 Oct; report done 11 Nov; contingency 12 to 18 Nov.
   - The work **agrees**
7. Critical path in the picked plan: SOI wafers, chamber lot, bond, anneal, metal, dice, assembly, test, report, contingency, review. The nozzle lot finishes 8 Sep, about 7 working days before the chamber lot. PZT plates (10 Sep) and manifolds (24 Aug) have weeks of slack.
   - The work **agrees**
8. Where a small slip hurts: SOI wafers or the chamber lot before its etch slipping 2 working days pushes the last chamber etch past the 23-25 Sep DRIE maintenance and the review to 2 Dec (1 day is absorbed). A third short loop pass, or the recipe freezing 3 or more working days late, also gives 2 Dec.
   - The work **differs, and the work is wrong**: Wafer slip and third pass agree; but it calls 14 August the freeze limit, when 25 August still works.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
