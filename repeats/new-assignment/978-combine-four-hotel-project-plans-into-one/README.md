# Combine four hotel project plans into one schedule

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 978 of [Computer and Information Systems Managers](../../../jobs/11-management/11-3021.00-computer-and-information-systems-managers/README.md)

> **O\*NET task:** Review project plans to plan and coordinate project activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/11-management/11-3021.00-computer-and-information-systems-managers/978-everyday-coordinate-four-it-project-plans-into-one/README.md).

| What was asked | Review four IT project plans for a ten-hotel company, resolve their clashes, and produce one week-by-week schedule with staff assignments and a change list. |
|:---|:---|
| Employer (invented) | Corbett Pacific Hotels, San Francisco, CA |
| To hand over | Excel workbook with combined schedule, weekly staffing and change list |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Young, VP Information Technology  
> **To:** John Elliott, Director, Property Systems  
> **Date:** Tuesday, May 19, 2026  
> **Subject:** four plans, ten hotels, one calendar
>
> Hi John,
>
> Hope Tahoe was fun! So, I finally have plans from all four of the hotel projects: Jesse's network refresh, Sara's front desk system, Christopher's restaurant POS (that one is the vendor's plan) and Madison's time clocks. Each one looks fine by itself. Then I put two of them next to each other and had Brandon in two cities at once, so I stopped there and thought of you.
>
> Can you go through the four plans and turn them into one schedule we can all work from, June 1 through the November freeze? I need one Excel workbook with:
>
> - the combined schedule, hotel by hotel and week by week, all four projects
> - who is where each week: Bruce, Brandon, and how many field techs we're using against how many we have
> - a change list, sorted by project manager: hotel, old week, new week, and why. I'll forward this to the four of them, so it should make sense to someone who only knows their own project. If a date isn't moving, they'd love to hear that too.
>
> Put the finish week for each project at the top somewhere. Lauren is going to ask me that first, and second she'll ask whether the front desk system makes it before support runs out.
>
> The June network dates and Oakland's front desk cutover are already promised to the GMs, so please leave those alone. Past that, move what you need to, but if a date already works I'd rather not touch it.
>
> Lauren's team finalized the hotel blackout calendar on Friday. That's attached, plus your staff availability sheet and our coordination rules. Oh, and the PMs all did these before that calendar came out, so be kind.
>
> I see Lauren on Wednesday the 27th. Could I have it by end of day Friday? Then I can read it over the long weekend with coffee.
>
> Thank you!!  
> Jeanette

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Hotel\_Blackout\_Calendar.xlsx](inputs/2026_Hotel_Blackout_Calendar.xlsx) · Excel workbook, 8 KB
- [HR-2609\_Time\_Clock\_Rollout\_r4.xlsx](inputs/HR-2609_Time_Clock_Rollout_r4.xlsx) · Excel workbook, 9 KB
- [IT-PM-07\_Hotel\_Project\_Coordination\_Rules.docx](inputs/IT-PM-07_Hotel_Project_Coordination_Rules.docx) · Word document, 38 KB
- [IT\_Shared\_Staff\_Availability\_Jun-Nov\_2026.xlsx](inputs/IT_Shared_Staff_Availability_Jun-Nov_2026.xlsx) · Excel workbook, 6 KB
- [NET-2614\_Network\_Refresh\_Plan.xlsx](inputs/NET-2614_Network_Refresh_Plan.xlsx) · Excel workbook, 11 KB
- [PMS-2603\_Project\_Plan\_v3.docx](inputs/PMS-2603_Project_Plan_v3.docx) · Word document, 39 KB
- [POS-2611\_Brightwell\_Implementation\_Plan\_Rev2.pdf](inputs/POS-2611_Brightwell_Implementation_Plan_Rev2.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Combined\_Hotel\_Project\_Schedule\_Jun-Nov\_2026.xlsx](output/Combined_Hotel_Project_Schedule_Jun-Nov_2026.xlsx) · Excel workbook, 53 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Jeanette,
>
> The combined schedule is ready as one workbook. All four projects fit between June 1 and the November freeze, with nobody in two cities at once.
>
> **For Lauren**
>
> | Project | Finish week of | In the original plan |
> |---|---|---|
> | Network | Aug 31 | Aug 17 |
> | Time clocks | Sep 21 | Sep 7 |
> | Front desk | Oct 19 | Oct 19 |
> | Restaurant POS | Nov 2 | Sep 21 |
>
> **Does the front desk system make it before support runs out?** Yes. The last hotel, Granite Cove in Tahoe, cuts over the week of October 12. That is two weeks ahead of the last allowed week, and support ends October 30.
>
> **What moved:** 15 of the 35 hotel dates move and 20 stay, which is the fewest changes that satisfy every rule. The June network dates and Oakland's front desk cutover are untouched. The change list covers every date, including the ones that stay.
>
> **Please watch these**
> 1. **June 4 is the first real deadline.** Sara has to give Lodgepoint (the front desk vendor) notice of the Sacramento and Filbert changes by then. If she misses it, Sacramento is stuck cutting over in State Fair week. Please forward the change list soon after you see Lauren.
> 2. **Napa and Oakland restaurants have a long gap.** The room-charge link only works with the new POS, so I read this as posting room charges by hand until POS arrives. That is about 12 weeks in Napa, through harvest, and 11 in Oakland. Sara and Christopher need a plan before Oakland cuts over on June 22.
> 3. **POS has one spare week before the freeze.** Brandon is booked ten weeks straight, August 31 to November 6, with no backup.
>
> The GMs at the hotels that move still need to confirm their new weeks. The Summary sheet lists the other follow-ups, each with an owner and a date.
>
> **Question for Lauren on the 27th**
> - Can Granite Cove staff start using the new time clocks on Monday, August 3? The install week is clear, so I left it alone, but that first day falls in the hotel's wedding blackout. If she says no, the install can move to the week of September 21 and nothing else changes.
>
> If a date changes later, edit it on the "By hotel" sheet. The schedule, staffing and rule checks update from there, but the change list does not.
>
> Files are in /work/output:
> - Combined_Hotel_Project_Schedule_Jun-Nov_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every date fits the hotel closures, staff availability and order of work, and the promised dates are untouched. Lauren's two questions are answered at the top. Two reminder dates are one day early, which harms nobody.
- **Nothing** (counts). The combined schedule respects hotel closures, staff limits and promised dates, answers Lauren's two questions up front, and explains every move clearly. Two reminder dates are one working day early, which is harmless.
- **Nothing**. The combined schedule follows the hotel closures, staff limits and promised dates, and answers both of Lauren's questions up front. Two reminder dates fall one working day early, which is harmless, so it can be used and forwarded as it is.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Two deadlines counted back from September 7 are one working day early: the time clock vendor notice for Corbett SFO and Oakland's restaurant menus and tax settings. Both say August 21; ten business days before is August 24. Nobody would miss a deadline. *(fact or figure)*

The verdict: A dependable combined schedule: it breaks no rule, moves only 15 of 35 dates (the fewest possible), keeps the promised dates and shows the front desk system finishing before support ends. The only flaw found is two deadlines shown one working day early, which is harmless.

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
| What it does best | It fits all four projects into one calendar that breaks no rule, moves only 15 of 35 dates, and explains each move plainly. | It fits all 35 hotel dates around every closure, staffing and sequencing rule, moves only 15, and explains each move in plain words. | It combines four conflicting plans into one schedule that breaks no rule, moves only 15 of 35 dates, and explains each move plainly. |
| What holds it back | The Summary's open-items list is dense, and two vendor or menu deadlines are one working day early. | The summary page's list of open decisions is dense, and two notice or menu deadlines are one working day early. | The summary's open-items list is dense, and two notice deadlines are one working day early. |
| Why this grade | The schedule works, promised dates are untouched, and both of Lauren's questions are answered at the top. It also flags the June 4 vendor deadline and the room-charge gap, which many professionals would miss. | The schedule works with no clashes, keeps the promised dates, and answers both of Lauren's questions at the top. It also flags vendor deadlines and risks most managers would miss. The only errors found are harmless. | The schedule works against every closure, vacation and staffing limit. It answers Lauren's two questions at the top, gives each manager clear reasons, and flags urgent notices and decisions most people would miss. The slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule avoids every closed week and double booking, keeps the promised dates, and answers Lauren's two questions. The change list is ready to forward. Two reminder dates fall one day early, which harms nothing.
- **Nothing** (counts). The schedule clears every closed week, staffing limit and promised date, answers both of Lauren's likely questions, and explains each move. One notice deadline is a day early, which is harmless.
- **Nothing**. The schedule respects the closed weeks, staff limits and promised dates, and answers both of Lauren's questions. The only confirmed slip is two reminder dates set one working day early, which is harmless.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change list gives August 21 as the last day to notify the time clock vendor about Burlingame, and as the due date for Oakland's restaurant menus. Ten business days before September 7 is Monday, August 24. The error is one day early, so nothing would be missed. *(fact or figure)*

The verdict: The combined schedule breaks no rule, moves only 15 of 35 dates, which is the fewest possible, and answers both of Lauren's questions correctly. Reasons and follow-ups are clear. The only error is two deadlines set one business day early, which does no harm.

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
| What it does best | It finds a schedule that breaks no rule, moves only 15 of 35 dates, and explains each move in plain words to its project manager. | It delivers a conflict-free schedule that obeys every rule, moves only 15 of 35 dates, and explains each one in plain words. | It fits all four projects into one conflict-free calendar, moving only 15 of 35 dates and explaining each move in plain words. |
| What holds it back | The Summary sheet is text-heavy below the finish table, and two notice or due dates are a day early, which does no harm. | The Summary's follow-up list is dense, and the change list does not update if someone later edits a date. | The Summary sheet's follow-up list is dense with text, and one or two vendor notice dates are a day early. |
| Why this grade | The combined calendar works under every staffing, closure and vendor rule. It answers Lauren's two questions first, gives reasons for every date, and flags the June 4 notice deadline and room-charge gap most people would miss. | Every date fits the closures, staff limits and order of work, and promised dates are untouched. It answers Lauren's two questions first and flags the June 4 vendor deadline most people would miss. The only slip is harmless. | The schedule obeys every hotel closure, staffing limit and work-order rule, keeps promised dates, and answers Lauren's two questions first. It also flags the June 4 vendor deadline and room-charge gap, which many professionals would miss. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The change list tells the four PMs that where two projects wanted the same week, 'the order was front desk, then POS, then time clocks'. Two front desk rows show the reverse: the front desk gave way to time clocks and POS. This departs from the priority order in IT-PM-07, and neither the workbook nor the message says so. The Summary still says the dates 'satisfy every rule', and the Rule checks sheet has no line for this rule. The front desk should have had those weeks, or the exception should have been disclosed for Jeanette to approve.
  - Dropped: The same note first says working dates stayed put. San Jose and Embarcadero were blocked by unmoved dates, as the brief preferred. No scheduling rule is broken.
- The header tells the four project managers that where two projects wanted the same week, 'the order was front desk, then POS, then time clocks.' That is not how San Jose and the Embarcadero were decided. There, front desk gave way to time clocks and POS dates that were left in place. The note should say that dates that already worked were kept even when front desk wanted the week.
  - Dropped: The note already says 'Dates that already worked stayed put' before giving the priority order. Sara's rows are consistent with that.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the schedule rules in a solver (blackouts, one project per hotel, network first, hypercare before POS, staff limits, pay periods, vendor windows). All submitted dates are feasible.
- Minimised the number of moved dates under those rules. 15 is the true minimum, so '15 move, 20 stay' holds, though neither my model nor the Rule checks sheet includes the 'when projects collide' priority order.
- Compared all 35 old weeks with the four plans. All match, and the promised June network dates and Oakland's front desk cutover are unchanged.
- Compared every closed week on the Reference sheet with the blackout calendar, and the staff and tech numbers with the availability sheet. All match.
- Recomputed the finish weeks (Aug 31, Oct 19, Nov 2, Sep 21) and the original finish weeks. Correct.
- Recomputed the weekly Bruce, Brandon and field tech usage. No double booking, and techs never exceed the number available.
- Tested the fallbacks: Granite Cove clocks to Sep 21, the Oakland/Union Square POS swap, and a one- or two-week Granite Cove slip. All are feasible.
- Edited dates on the By hotel sheet and recalculated. The schedule, finish weeks and rule checks updated, and deliberate conflicts were flagged.
- Recounted vendor notice dates and menu due dates in business days. All are right except the two that count back from Labor Day.
- Checked each 'Why' on the Change list against the stated priority order. The San Jose and Embarcadero front desk rows contradict it.
- Viewed all 10 rendered pages. They are readable, with no cut-off or overlapping text.

Inspector 2:

- Closed weeks: rebuilt all hotel-weeks from the blackout calendar and compared with the Reference sheet. No differences. Staff availability also matches.
- Schedule: checked all 35 hotel dates against the blackout, one-project-per-hotel, work order, Bruce, Brandon, field tech, pay period, vendor-ready and freeze limits. No breaks.
- 'Fewest changes' claim: ran a separate solver on the hard limits. The minimum is 15 moves, so 15 moved and 20 stayed is correct.
- Old weeks in the change list match the four source plans. The per-project move counts (2, 5, 5, 3) are right.
- Finish weeks (Aug 31, Oct 19, Nov 2, Sep 21) and the original finish weeks are right. Front desk does finish before Oct 30.
- Promised dates: the June network weeks and Oakland's Jun 22 cutover are unchanged.
- Vendor notice and menu due dates: recounted in business days. All are right except two that count back from Labor Day, Sep 7.
- Room-charge gaps (Oakland 11 weeks, Napa 12, others 3 or 4), Brandon's ten straight weeks, and full tech use in six of eight weeks all confirmed.
- Alternatives offered: Granite Cove clocks to Sep 21, and the Oakland and Union Square POS swap. Both pass every check when entered in the workbook.
- Workbook: changed dates on By hotel and recalculated. The schedule, staffing, finish weeks and rule checks updated, bad dates were flagged, and there were no formula errors.
- Page images: the Summary, Schedule, Who is where, Rule checks and Change list pages are readable, with no cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 35 remaining hotel installs (network 9, front desk 10, POS 6, time clocks 10) fit before the November 16 freeze with no rule broken. Many valid schedules exist. Any schedule must satisfy every rule: one project per hotel per week, blackout weeks closed (including front desk hypercare weeks), network then front desk plus hypercare then POS, clocks after network and only in the second week of a pay period (Jul 13, Jul 27, Aug 10 and so on), at most two clock hotels a week, Bruce and Brandon at one hotel a week and never when out, field techs within the weekly count.
   - The work **agrees**
2. Network plan as submitted breaks rules at two hotels: SFO (starts week of Jul 20, Bruce on PTO) and SJC (second week, Aug 17, is a citywide blackout). With June fixed and Bruce out Jul 20, the network cannot finish before Aug 28 against the planned Aug 21; in the fewest-moves schedule it finishes Sep 4.
   - The work **agrees**
3. Front desk plan as submitted fails on its own at five hotels: SAC Jul 6 (State Fair), SFN Jul 27 (hypercare week hits the festival blackout), SFW Aug 10 (Brandon PTO), SJC Aug 17 (blackout and network unfinished), NAP Sep 14 (harvest).
   - The work **agrees**
4. POS plan as submitted fails on its own or on sequence at three hotels: OAK Aug 10 (Brandon PTO), NAP Sep 14 (harvest, and same week as its front desk cutover), TAH Sep 21 (before its Oct 12 front desk cutover). Time clocks fail at SAC Jul 13 (State Fair) and MRY Aug 10 (Car Week).
   - The work **agrees**
5. Cross-project clashes as submitted: Brandon is double-booked in the weeks of Aug 10, Aug 17, Aug 31 and Sep 14. Field techs are over in the weeks of Jul 27 (5 needed, 3 available), Aug 10 (7 against 4) and Aug 17 (5 against 4). Two projects share a hotel at SAC Jul 13, SJC Aug 17, SFW Aug 24, SFO Sep 7 and NAP Sep 14.
   - The work **does not give this**: The request asked for a combined schedule and reasons for moves, not a tally of original clashes.
6. At least 15 of the 35 installs have to move (optimizer result, confirmed dates held). One valid 15-move schedule, week-of dates. Network: SFO Aug 10, SJC Aug 24, rest unchanged. Front desk: OAK Jun 22, SFN Jul 6, SFU Jul 20, SAC Jul 27, NAP Aug 3, SFW Aug 31, SJC Sep 14, SFO Sep 21, MRY Sep 28, TAH Oct 12. POS: SFU Aug 17, OAK Sep 7, SJC Oct 5, SFW Oct 19, NAP Oct 26, TAH Nov 2. Clocks: MRY Jul 13 and SAC Aug 10 move, rest unchanged. A few more than 15 moves is still good work.
   - The work **agrees**
7. The front desk system makes the October 30 support date. Last cutover is the week of Oct 12 in the schedule above, and no valid schedule needs the final week of Oct 26; the earliest possible last cutover is the week of Sep 7.
   - The work **agrees**
8. POS cannot finish in the planned week of Sep 21; the earliest possible last install is the week of Sep 28, and later is normal. Time clocks can still finish in the planned week of Sep 7. The four June network dates (SAC Jun 1, NAP Jun 8, MRY Jun 15, TAH Jun 22) and the OAK front desk cutover (Jun 22) stay as they are.
   - The work **differs, and the work is right**: POS agrees. Clocks finish Sep 21 because front desk kept its Burlingame date; valid, and still 15 moves.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
