# Build the fiscal May billing floor schedule

[All jobs](../../../README.md) › [Office support](../../README.md) › [First-Line Supervisors of Office and Administrative Support Workers](../README.md) › everyday assignment for O\*NET task 9724

> **O\*NET task:** Develop work schedules according to budgets and workloads.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a four-week shift schedule for seven freight billing clerks that covers forecast volume and nightly cutoffs while staying within the month's labor budget. |
|:---|:---|
| Employer (invented) | Swan Creek Motor Freight (less-than-truckload carrier, about 7,400 employees), Toledo, OH |
| To hand over | Excel workbook (schedule, workload, cutoff and budget backup) and a PDF schedule for posting |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 51 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Diana Edwards (Billing Center Manager) and you, Marcus Daniels (Supervisor, PM billing floor)**  
> Tuesday, April 14, 2026
>
> **Diana** 9:12 AM  
> morning! can you build the fiscal May schedule this week? 5/3 thru 5/30, your seven on the PM floor
>
> **Marcus** 9:14 AM  
> sure. is the forecast out?
>
> **Diana** 9:15 AM  
> v2 came out yesterday. I put it in the folder with the May labor budget, your roster and time off log, the scheduling standards, and April's posted schedule
>
> **Diana** 9:17 AM  
> the number to hit is the May total for 4417, at or under. split it between regular, OT and temp however works, I only get asked about the total
>
> **Diana** 9:18 AM  
> volume's running above what we budgeted on so there isn't a ton of room. match people to the busy days. the week Alice is out and the Tuesday after Memorial Day are the ones I'd look at first
>
> **Marcus** 9:20 AM  
> what do you want back?
>
> **Diana** 9:22 AM  
> two things:
> 1. Excel workbook for me. the four-week schedule, who's on what shift each day, then the backup: hours needed vs hours scheduled by day, that we make the 8:00 lock and the other cutoffs each night, and cost against budget
> 2. PDF of just the schedule for the board and the team channel. same look as April is fine
>
> **Diana** 9:23 AM  
> if you want temps, list the dates and times in the workbook and I'll place the order
>
> **Diana** 9:24 AM  
> oh and Ashley's request for the 15th is still sitting there. go by the standards and note your answer in the workbook
>
> **Marcus** 9:25 AM  
> got it. when do you need it?
>
> **Diana** 9:26 AM  
> Thursday end of day, so it goes up Friday. thx!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BC-12\_Scheduling\_Standards\_Rev5.docx](inputs/BC-12_Scheduling_Standards_Rev5.docx) · Word document, 39 KB
- [CC4417\_Labor\_Budget\_FY26.pdf](inputs/CC4417_Labor_Budget_FY26.pdf) · PDF, 4 KB
- [TBC\_FY26\_May\_Volume\_Forecast\_v2.xlsx](inputs/TBC_FY26_May_Volume_Forecast_v2.xlsx) · Excel workbook, 12 KB
- [TBC\_PM\_Roster\_and\_Time\_Off.xlsx](inputs/TBC_PM_Roster_and_Time_Off.xlsx) · Excel workbook, 8 KB
- [TBC\_PM\_Schedule\_FY26\_April\_posted.xlsx](inputs/TBC_PM_Schedule_FY26_April_posted.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TBC\_PM\_Schedule\_FY26\_May\_posted.pdf](output/TBC_PM_Schedule_FY26_May_posted.pdf) · PDF, 25 KB
- [TBC\_PM\_Schedule\_FY26\_May\_workbook.xlsx](output/TBC_PM_Schedule_FY26_May_workbook.xlsx) · Excel workbook, 173 KB

TBC\_PM\_Schedule\_FY26\_May\_posted.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TBC_PM_Schedule_FY26_May_posted.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Diana, the May schedule and the board PDF are done. May comes to **\$20,017.74 against \$20,279, which is \$261 under**, with v2 pickups 5.7% above what the budget was set on. On the v2 forecast, every night makes the 8:00 lock, the 9:00 and 11:00 cutoffs, and the corrections cutoff.
>
> **Temps to order:** five shifts, 20 hours, \$570, pickup bills only. Without any one of them, that night misses the lock.
>
> | Date | Time | Order by |
> |---|---|---|
> | Fri 5/8 | 4:00p-8:00p | 5/1 |
> | Fri 5/15 | 4:00p-8:00p | 5/8 |
> | Fri 5/15 | 5:00p-9:00p | 5/8 |
> | Fri 5/22 | 4:00p-8:00p | 5/15 |
> | Tue 5/26 | 4:00p-8:00p | 5/18 |
>
> **Ashley, 5/15: not approved.** Alice's PTO that week was approved first, and the standards allow one person on PTO at a time. I gave Ashley a 10:00a-4:00p shift that Friday, which may still get her to the concert. It adds about \$21, and she works 45 hours that week. If you'd rather she work a full Friday, tell me before it posts. I'll let her know before it goes up.
>
> **The two spots you flagged**
> - **Alice's week:** it's covered with 5.5 hours of overtime, the only overtime in the month, plus the two Friday temps.
> - **Tue 5/26:** it's staffed to the full 56 hours needed, even with Theresa on PTO. Angela is on until close.
>
> **Where it's tight**
> - **Budget:** \$261 is about 8 hours of overtime, so a call-out or a heavy week could use it up.
> - **Volume:** if volume runs 2% over every day, the lock still holds. Some late bills and Friday corrections would need extra hours.
> - **Lock timing:** I assumed a bill can be keyed the half hour after it arrives. If bills had to wait for the next full hour, most nights would miss the lock by 8 to 51 bills. Covering that would use all but about \$3 of the budget.
>
> The PDF is dated Friday 4/17 and leaves the temps off. The workbook has pay rates and time-off reasons, so please don't forward it to the floor.
>
> Files are in output/:
> - TBC_PM_Schedule_FY26_May_workbook.xlsx
> - TBC_PM_Schedule_FY26_May_posted.pdf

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

- **Nothing**. The schedule covers every day, meets the nightly deadlines when rechecked, respects time off, and comes in about \$261 under budget. The temp order, the answer to Ashley and a clean copy for posting are all there.
- **Nothing** (counts). The schedule follows the staffing rules and approved time off, meets every nightly deadline on forecast, and comes in about \$261 under budget. The notice-board copy matches the workbook, and temps and Ashley's request are answered.
- **Nothing**. The month costs \$20,018 against a \$20,279 budget, every nightly deadline is met, time off is honored, and Ashley's request is answered by the rules. The notice-board copy matches the workbook and shows no private details.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A sound, ready-to-use schedule: it meets every nightly cutoff and staffing rule, comes in about \$261 under the \$20,279 budget, and correctly declines Ashley's day off. The posted PDF matches the workbook and shows no pay or time-off reasons. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every shift obeys the staffing rules, each nightly cutoff is proven half hour by half hour, and the month lands \$261 under budget. | Meets every nightly cutoff and staffing rule while landing \$261 under budget, with a half-hour check that proves it. | It fits seven people's limits, every nightly cutoff and the fixed budget into one workable schedule, and proves each with live formulas. |
| What holds it back | Start times shift almost daily and slack is thin, and the workbook has no short summary up front for the manager. | Start times and shift lengths change almost daily, and staffing is cut so fine that one sick call would threaten a cutoff. | Hours are matched so tightly, with start times changing daily, that a slower keying assumption would miss the 8:00 lock most nights. |
| Why this grade | Both files are ready to use. Time off, closing limits, coverage, cutoffs and budget all check out, Ashley's request is correctly declined with a considerate alternative, and temps are listed to order. Most supervisors would test far less. | Hours and cost recompute exactly, approved time off is honored, and Ashley's request is correctly declined with a workable alternative. Temps are ready to order and the posted copy is clean. Few supervisors would test each night this closely. | The schedule comes in \$261 under budget, honors all approved time off, meets every cutoff on forecast volume, and answers Ashley's request correctly. Most supervisors would not test each night this closely or state the risks so openly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule respects everyone's time off, availability and the floor rules, meets the nightly deadlines on the forecast, and comes in \$261 under budget. The poster matches the workbook and shows no private details.
- **Nothing** (counts). The schedule covers every night's deadlines, respects time off and staffing rules, and comes in \$261 under budget. The temp order and Ashley's answer are clear, and the board copy shows no pay or private reasons.
- **Nothing**. The schedule follows the staffing rules and approved time off, covers each night's deadlines and comes in \$261 under budget. My recalculated cost matches, the board copy agrees with the workbook, and the temp list is ready to order.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule can be posted as it stands: it comes in \$261 under budget, meets every nightly deadline on the forecast, and respects time off and staffing rules. The temp order and the answer on Ashley's request are clear and correct. No mistakes found.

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
| What it does best | It meets every staffing rule and nightly cutoff, tested half hour by half hour, and still lands \$261 under a tight fixed budget. | It builds a rule-compliant schedule under budget and proves, night by night, that each cutoff is met on the forecast volumes. | Every shift obeys the staffing rules and approved time off, every nightly cutoff is tested by the half hour, and cost lands \$261 under budget. |
| What holds it back | Staffing has almost no slack, and the 8:00 lock depends on an optimistic assumption about how soon arriving bills can be keyed. | Staffing is so tight that the 8:00 lock depends on bills being keyed within half an hour of arrival, though this is disclosed. | Staffing has almost no slack and start times change daily, so one call-out or slower keying would put the 8:00 lock at risk. |
| Why this grade | My recheck of shifts, time off, coverage and cost found no errors. The total is under budget, the temp order is ready to place, Ashley's request is answered by the rules, and the risks are stated openly. | The schedule respects every time-off, coverage and shift rule, comes in \$261 under budget, gives exact temp orders and answers Ashley's request correctly. Most supervisors would miss a rule or not test the nightly deadlines this closely. | I recalculated hours, cost and main coverage rules, and they held. The schedule is ready to post, temps are ready to order, Ashley's request is answered correctly, and risks are stated plainly. Most supervisors would test far less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-entered every shift and recomputed paid hours and cost from roster rates: 887.5 clerk hours, 5.5 OT hours, \$19,447.74 clerks plus \$570 temps = \$20,017.74, \$261.26 under \$20,279. Matches.
- Checked forecast, cross-border, corrections, rates, budget and hourly shares on the Inputs tab against the source files: all match. 5.7% above budget volume is right.
- Built an independent half-hour simulation of keying: the 8:00p lock, 9:00p, 11:00p and corrections cutoffs are met on all 19 nights, with the same spare-at-lock figures as the Cutoffs tab.
- Reran the sensitivity claims: at 2% over volume the lock still holds, about 41 late bills fall short, and Friday corrections run 36 to 48 short. With a full-hour wait, 17 of 19 nights miss the lock by 8 to 51 bills. Both as stated.
- Removed each temp in turn: lock missed by about 28, 45, 32, 49 and 35 bills, as stated.
- Checked temp order deadlines at five business days with Memorial Day excluded, the four-hour minimum, the rate and pickup-only use: all correct.
- Checked BC-12 rules: 10:00a and 11:00a coverage, two closers, certified clerk 1:00p-9:00p, lead or backup through the lock, shift lengths, meals outside 5:00p-8:00p, and closes per week and Friday closes. No breaches.
- Checked the time-off log and availability for Alice, Theresa, Frances, Angela, Emily and Wei: all honored. The denial of Ashley's 5/15 request follows section 6.
- Checked weekly hours including PTO and holiday: full-time staff at 40 or more, part-time staff within 20 to 29 except Emily's allowed finals week.
- Compared all 224 schedule cells in the PDF with the workbook: identical. No pay, cost, reasons or temps on the posted copy, and the 4/17 posting date meets the 14-day rule.
- Recalculated the workbook in LibreOffice: no differences from saved values and no errors. The page images I viewed are readable.
- Could not independently confirm two stated estimates: the \$21 extra for Ashley's short Friday and the \$3 left if the full-hour reading were covered.

Inspector 2:

- Cost: traced the Cost tab formulas and checked pay rates, the 1.5x overtime and the \$28.50 temp rate against the source files. \$20,017.74 against a \$20,279 budget, \$261.26 under, is right. PTO and holiday pay are correctly left out.
- Inputs: volumes, hourly receipt shares, work rates, pay rates, certifications and budget lines all match the files in inputs/. Pickups at 5.7% above the budget basis is right.
- Hours needed against hours scheduled by day: the volumes divided by the BC-12 rates agree with the tab. Temps are correctly converted at 22/30.
- Cutoffs: I wrote a separate half-hour simulation. It reproduced the 8:00p lock, 9:00p cross-border, 11:00p pickup and corrections results on all 19 nights, with the same spare bills at the lock.
- Sensitivity claims: at 2% over volume the lock holds all 19 nights, with about 41 late bills and 35 to 48 corrections left each Friday. With a full-hour wait, 17 of 19 nights miss by 8 to 51 bills. Both match what was stated.
- Temps: removing each one in turn misses the lock by about 28, 45, 32, 49 and 35 bills, as stated. The four-hour minimum is met, and the order-by dates are right, including the Memorial Day adjustment.
- BC-12 rules: shift lengths, weekly hours, coverage at 10:00a, 11:00a and close, certified cover 1:00p to 9:00p, lead or backup through 8:00p, no meals 5:00p to 8:00p, and the weekly and Friday close limits all pass.
- Time off and availability: Alice, Frances, Theresa, Angela, Emily and Wei are all scheduled within their approved time off and roster limits.
- Ashley's 5/15 request: the denial follows the rule of one person on PTO at a time, with approved requests standing. It is noted in the workbook.
- PDF against workbook: every shift and weekly total matches. It is one readable page with no pay, cost, temps or time-off reasons, and its 4/17 posting date is more than 14 days ahead.
- Looked over the page images of the PDF and the main workbook tabs (Schedule through Shift detail): no cut-off text, overlaps or errors seen.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The schedule, hours by day, cutoff checks and cost all reconcile with the sources, the posted PDF matches the workbook, and the one assumption behind the lock test is stated. Nothing needs fixing before it posts.
- **Muse Ember (Meta): nothing**. Workbook and posted PDF meet the request: shifts match, all cutoffs and BC-12 rules pass, cost is \$20,017.74 against \$20,279, temps and Ashley's denied PTO are correctly stated. Ready to post and order temps as the message directs.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Employee hours needed for the month: about 900.3 (19,980 pickup bills / 30 = 666.0; 874 cross-border / 8 = 109.3; 1,500 corrections / 12 = 125.0). By week: 229.7, 229.2, 233.6, 207.8.
   - The work **agrees**
2. Heaviest day is Tue 05/26 at 56.0 hours (1,210/30 + 52/8 + 110/12), with Theresa Lee off; lightest is Mon 05/18 at 38.8. Corrections may slide one business day but must be cleared by each Friday.
   - The work **agrees**
3. Budget ceiling is \$20,279.00 for cost center 4417 (only the total binds, not the line split): regular 870 h \$18,879.00, overtime 8 h \$260.00, temp 40 h \$1,140.00. PTO and holiday pay are outside it.
   - The work **agrees**
4. A compliant schedule under the ceiling exists. Reference solution: \$19,920.65 = 893 regular hours \$19,495.25, 6 overtime hours \$197.40, 8 temp hours \$228.00, about \$358 under. It passes every daily cutoff and coverage rule. Other valid schedules should land between roughly \$19,800 and \$20,279.
   - The work **agrees**
5. Week of 05/11 (Alice Soto out) cannot be covered at straight time: four full-timers at 40 plus both part-timers at 29 gives 218 hours against 229.2. The 11.2-hour gap needs overtime, temp hours (a temp hour is worth 22/30 of an employee hour) or both, e.g. about 12 OT hours, or 16 temp hours, or 6 OT plus 8 temp.
   - The work **agrees**
6. Running everyone at the maximum does not fit: full-timers at 40 paid and part-timers at their top hours cost \$19,919.90, and 16 temp hours in week 2 bring it to \$20,375.90, which is \$96.90 over. Part-time hours have to be trimmed, mainly in the week of 05/18, when full-timers supply 192 of the 233.6 hours.
   - The work **does not give this**: The request did not need an everyone-at-maximum costing; the schedule trims part-time hours in the week of 05/18.
7. Ashley Lockhart's PTO request for 05/15 is declined: one person on PTO at a time, and Alice Soto's 05/11 to 05/15 was approved first. Ashley is scheduled that day.
   - The work **agrees**
8. Holiday week: closed Mon 05/25. Holiday and PTO hours are not hours worked, so full-timers can go above 32 worked hours at straight time, with no overtime until 40. The posted PDF shows OFF without reasons and carries no pay rates or cost.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
