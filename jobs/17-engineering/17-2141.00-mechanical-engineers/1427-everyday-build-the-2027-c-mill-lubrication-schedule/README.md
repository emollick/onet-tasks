# Build the 2027 C Mill lubrication schedule

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 1427

> **O\*NET task:** Establish or coordinate the maintenance or safety procedures, service schedule, or supply of materials required to maintain machines or equipment in the prescribed condition.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set grease amounts, intervals and oil changes for a flour mill's equipment, level the work across 52 weeks, and work out the year's lubricant order. |
|:---|:---|
| Employer (invented) | Fassett Milling Company, Toledo, OH |
| To hand over | Excel workbook with lube schedule, 52-week calendar and lubricant buy list |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 22) |
| Left for a person after the AI | **35 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 33 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Hansen, Maintenance and Reliability, Fassett Milling Company (andrea.hansen@fassettmilling.com)  
> **Date:** Monday, October 19, 2026  
> **Subject:** Notes from this morning's C Mill lube meeting, and the one that's yours
>
> Hi! Typing these up before I lose my own handwriting. Present: me, Samir, Tariq, Maria, Linh (last ten minutes).
>
> - "Everything monthly, three pumps" is officially dead. Nobody cried.
> - December shutdown: Tariq flushes every grease point in C Mill and the Mix House over to the new H1 products and leaves them freshly greased on December 30. That grease is already ordered, so ignore it.
> - Linh is happy as long as nothing non-H1 is in the building after New Year's.
> - Samir says no new down days. What's on his calendar is what we get, and the lube hours on it are the limit for each week and each down day.
>
> **Action item (you): the 2027 lube schedule for C Mill and the Mix House, with the lubricant order to go with it.** Built to ME-STD-014, please, starting the week of January 4.
>
> One Excel workbook with:
>
> 1. The schedule. Every grease point and oil sump, with product, amount (strokes for grease), how often, the first week and whether it needs lockout. Keep Tariq's point IDs, because Rosa loads the CMMS from them.
> 2. The 52-week calendar: what's due each week, with the hours, kept even enough that Tariq isn't buried one week and bored the next. He'll tape it up in the lube room, so it has to print readably on 11x17.
> 3. The buy list for Maria. Packs, dollars, and the last day she can send the PO. One PO for the year, everything on our dock by Friday, December 18.
>
> Attached: Tariq's walkdown, the Q3 PdM readings, the standard, Samir's calendar, Rosa's stock count and the Black Swamp quote.
>
> Friday the 30th would be lovely. Oh, and Tariq brought paczki in October, which I support.
>
> Thanks!  
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BSL-26-4417\_lubricant\_quote.pdf](inputs/BSL-26-4417_lubricant_quote.pdf) · PDF, 41 KB
- [C\_Mill\_lube\_walkdown\_Oct2026.xlsx](inputs/C_Mill_lube_walkdown_Oct2026.xlsx) · Excel workbook, 20 KB
- [C\_Mill\_operating\_calendar\_2027.xlsx](inputs/C_Mill_operating_calendar_2027.xlsx) · Excel workbook, 8 KB
- [ME-STD-014\_Plant\_Lubrication\_Standard\_Rev4.pdf](inputs/ME-STD-014_Plant_Lubrication_Standard_Rev4.pdf) · PDF, 47 KB
- [PdM\_route\_export\_2026Q3.csv](inputs/PdM_route_export_2026Q3.csv) · CSV table, 20 KB
- [Storeroom\_lube\_stock\_2026-10-16.xlsx](inputs/Storeroom_lube_stock_2026-10-16.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C\_Mill\_Mix\_House\_2027\_lube\_schedule.xlsx](output/C_Mill_Mix_House_2027_lube_schedule.xlsx) · Excel workbook, 167 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Andrea,
>
> The 2027 lube schedule workbook for C Mill and the Mix House is ready. **Maria's last day to send the PO is Friday, November 6.** FG-460 is blended to order and takes six weeks; everything else takes two. Black Swamp is closed November 26 and 27. If they don't count those days, the PO has to be in by Wednesday, November 4, so early that week is safest.
>
> - **Schedule:** It covers all 111 grease lines (174 fittings) and 26 sumps under Tariq's point IDs, one row each for Rosa. C-BE-452's sump is listed but has no change due in 2027.
> - **Calendar:** It prints on five 11x17 sheets, and everything fits Samir's limits with no new down days.
>
> | | Hours planned | Samir's limit |
> |---|---|---|
> | Running route, normal weeks | 1.7 to 2.1 | 2.5 |
> | Running route, Tariq's two vacation weeks | 1.5 | 1.5 |
> | C Mill down days | 3.7 to 4.8 | 6 (12 at the two shutdowns) |
> | Mix House down days with lube work | 1.3 to 1.7 | 3 |
>
> - **Buy list:** The PO comes to \$6,319.50 before tax, with freight prepaid.
>
> **Worth knowing**
> - **Close to the one-week limit:** The lift fan drive-side bearing (C-FN-401-G3) and both hammermill rotor bearings (C-HM-481-G3 and G4) are greased weekly. If they run hotter, they fall under one week and have to go to Corporate Engineering. That happens at 175 °F for the fan (161 °F now) and 150 °F for the hammermill (144 and 141 °F now).
> - **No slack for Samir:** The oil changes on C-BL-414 (February 24) and C-BL-413 (April 21) land exactly on their due dates. Those two down days can't slip.
>
> **Questions for you**
> 1. Should Tariq pull the pellet mill gearbox oil sample in the week of December 21? It's due December 22, before this schedule starts. I put it in week 1, about two weeks late. Pulling it on time means adding a fifth kit (\$34).
> 2. Is the oil for the December changes on C-BL-411 and C-BE-452 already ordered? You mentioned only grease. If it isn't, this order covers both with no extra pails.
> 3. Who is clearing the non-H1 stock out of the C Mill crib by December 31? The October 16 count shows 48 cartridges and 57 gallons, and Linh will care.
>
> If you move a task on the Schedule tab, the hours and buy list update. The task wording on the Calendar tab has to be changed by hand.
>
> The workbook is `C_Mill_Mix_House_2027_lube_schedule.xlsx` in output/.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Grease amounts, intervals, lockout flags, calendar entries and order quantities all check out against the plant standard. The misread oil sample date only slightly understates a lateness the notes already flag, with a remedy offered.
- **Nothing** (counts). Rechecked amounts, intervals, hours, down days and order all hold, and the calendar prints clearly. The oil sample date is slightly misread, but the notes already flag it as late and say how to pull it in December.
- **Nothing**. Greasing intervals, amounts, calendar, hours and order quantities all agree with the plant standard when recalculated. The one wrong date concerns an oil sample the notes already flag as late, with a remedy offered.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The notes treat September 22 as the day the pellet mill gearbox oil was sampled. The walkdown gives that as the day the lab result came back, so the next sample was due before December 22 and week 1 is later than the "two weeks" stated. *(fact or figure)*

The verdict: The schedule, weekly calendar and \$6,319.50 order follow the plant standard, stay within every hour limit and agree with each other, so they can be used as they stand. The one slip is a note that understates how overdue one gearbox oil sample is.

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
| What it does best | Every point follows the plant standard, and the weekly work stays level and inside every route and down-day limit. | Every grease interval, stroke count, product and lockout flag matches the plant standard, and the hours and purchase order follow correctly from them. | Every point follows the plant standard, all work fits Samir's hour limits with level weeks, and the calculations are laid out to check. |
| What holds it back | The calendar's task wording is typed text that must be changed by hand, and the overdue gearbox sample's lateness is slightly understated. | It misreads the pellet mill lab result date as the sampling date, so the first oil sample is later than the note says. | It treats the gearbox lab-result date as the sampling date, so the overdue first sample is later than the notes say. |
| Why this grade | All three pieces are ready to use: a correct schedule, an even calendar that can be posted, and an order with the right deadline. It also flags risks most engineers would miss. The one slip is harmless. | My recalculation of all the grease points matched the schedule. Weekly hours are level and within limits, the order is right with a safe send date, and the calendar prints readably. The one slip is minor and already flagged. | The schedule, wall calendar and order can all be used as delivered. Intervals, down days, pack counts and the November 6 order date hold up, and useful warnings are included. The one slip, about a sample date, does no harm. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every greasing interval and amount, and checked the oil dates, hours and order; all hold. The two faults only matter if someone later moves a shutdown day or task, so the schedule, calendar and order work today.
- **Nothing** (the middle answer). Grease intervals, amounts, hours and calendar entries all matched when recalculated, and the order follows from them. The two wording gaps only matter if someone later moves a shutdown or task; the plan itself uses the fixed dates.
- **Nothing**. I recalculated all 111 grease lines and they match the company standard. The calendar fits the fixed shutdown dates, and the order adds up. The two faults matter only if someone later moves a date or task.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **33 minutes**
  - Rewrite the no-slack warning in the message and Notes tab to say none of the 13 C Mill shutdown days can move later, because six sifter bearings are due each time. (8 minutes)
  - Make the Schedule's shutdown dates and second-change notes, and the Calendar's shutdown hours, update by formula; test by moving a task, then correct the instructions in the message and Notes tab. (25 minutes)
- **35 minutes** (counts)
  - Rewrite the warning in the message and Notes tab to say none of the 13 C Mill down days can move later, because six sifter bearings reach their four-week limit each time. (10 minutes)
  - Make the shutdown dates, second-change notes and Calendar shutdown hours update when a task moves, test one move, and correct the instructions in the message and Notes tab. (25 minutes)
- **35 minutes**
  - Rewrite the warning in the message and the workbook's Notes tab to say none of the 13 C Mill down days can slip, because of the sifter bearings. (10 minutes)
  - Make the Schedule's shutdown dates, second-change notes and Calendar shutdown hours update by formula, test by moving a task, and correct the instructions in the message and Notes tab. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says only the February 24 and April 21 shutdown days can't slip. In fact none of the 13 C Mill days can: six sifter bearings are greased on each, exactly at the four-week maximum gap, so any delay breaks the company standard. *(reasoning or advice)*
2. The handover says only the Calendar wording needs hand-changing after a task is moved. The Schedule's shutdown date and second-change notes also stay old, and Calendar shutdown hours can stay blank, so a wrong date could be loaded into the maintenance system. *(does not work)*

The verdict: The schedule, calendar and \$6,319.50 order are correct as issued, fit every hour limit and print clearly. The weak spots are in the handover: it understates which shutdown days cannot move, and wrongly says moving a task needs only one manual fix.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Product, strokes, frequency and lockout match the plant standard on all 111 grease lines, and the year stays level inside every hour limit. | Every bearing interval, stroke count, oil due date and pack quantity follows the plant standard, and the year fits inside every hour limit. | Every grease point's product, strokes, interval and lockout status matches the company standard, and all weeks fit the calendar's hour limits. |
| What holds it back | It tells Andrea only two down days cannot slip, when the sifter bearings make all thirteen C Mill down days immovable. | It tells the manager only two shutdown days cannot slip, when sifter greasing makes every C Mill down day equally fixed. | It tells Andrea only two shutdown days cannot slip, when sifter greasing means none of the thirteen C Mill days can. |
| Why this grade | The schedule, calendar and order are correct and usable as delivered, with sensible questions raised. The two errors are in advice about later changes, not in the plan itself. Most professionals would slip somewhere in the calculations. | The schedule, wall calendar and purchase order are right and usable as delivered, with sharp questions raised. The wrong remark about which shutdowns can move, and incomplete editing instructions, matter only if plans change later. | I recalculated all 111 grease lines and the grease order and found no errors. The calendar is level and postable, and the order date is right. The wrong slack warning and incomplete editing advice need a short correction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated interval, frequency, product, strokes and lockout for all 111 grease lines (174 fittings) from the walkdown, the Sept 23 PdM route and ME-STD-014: every line matches the Schedule tab
- Recalculated due dates for all 26 sumps from last-changed dates, area hours and calendar limits: all match, and every scheduled change is on a listed down day on or before its due date
- Rebuilt weekly route hours and down-day hours with the section 8 allowances: all 52 weeks match the workbook and stay within Samir's limits, including 1.5 h in weeks 27 and 31
- Parsed every task typed on the Calendar tab and compared it with the Schedule tab's first week and repeat: no differences in any of the 52 weeks
- Recalculated the buy list (use, 10%, minimums, stock, 28 gal held charge, full packs, prices, freight): packs and the \$6,319.50 total are right
- Checked PO dates: Nov 6 is six calendar weeks before Dec 18, and Nov 4 is right if the two closed days are not counted
- Checked the message's temperature triggers, the non-H1 stock totals, the 17 route hours a year and the spare oil for the December changes: all correct
- Rendered the workbook to PDF: the calendar prints on five readable 11x17 landscape sheets with headers repeated and no clipped text
- Checked the slack on each C Mill down day: the plansifter grease is exactly 4 weeks apart on all 13, so none has slack
- Checked which Schedule cells are formulas: Week of and Times in 2027 recalculate, but Down day and the second-change notes are typed

Inspector 2:

- Recalculated the interval, frequency, product and strokes for all 111 grease lines from the walkdown, the September 23 PdM readings and ME-STD-014: every one matches the Schedule tab.
- Compared point IDs, fitting counts and lockout flags with the walkdown: all 137 IDs are present, there are 174 fittings, and lockout matches the access codes.
- Checked every gap from the December 30 flush through year end against its longest allowed gap: no grease point is overrun.
- Recalculated oil intervals, due dates and second changes, and checked each change lands on a down day by its due date: all correct. The late first C-PM-482 sample is disclosed.
- Compared the typed Calendar text for all 52 weeks with the Schedule (points, strokes, fittings, gun column, oil jobs): no differences.
- Recalculated route and down-day hours for all 52 weeks with the section 8 allowances: they match the workbook and stay inside Samir's limits.
- Recalculated the buy list (strokes to cartridges, plus 10%, minimums, stock on hand, packs, prices): \$6,319.50 is right.
- Checked the PO date: six weeks back from December 18 is November 6, and the November 26-27 closure caveat is correct.
- Checked the message claims on the 175 °F and 150 °F trip points, the no-slack oil changes, and 48 cartridges and 57 gallons of non-H1 stock: all hold.
- Viewed the five Calendar page images and the print setup: 11x17 landscape, repeated headers, readable, nothing cut off.
- Moved two lockout jobs on the Schedule tab and recalculated: the Week grid and Buy list update, but the Down day dates and some Calendar down-day hours do not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grease frequencies for the 111 grease lines (174 fittings), from T = K[14,000,000/(n√d) - 4d], weekly running hours and the next shorter standard frequency: 3 lines at 1W, 5 at 2W, 17 at 4W, 10 at 13W, 35 at 26W, 41 at 52W. None falls below one week.
   - The work **agrees**
2. The weekly points are C-FN-401-G3 (164 h, 1.14 weeks; 161 °F halves it) and both C-HM-481 rotor bearings, G3 and G4 (187 h, 1.95 weeks). The 2W points are C-FN-401-G4, C-FN-403-G3 (0.27 in/s), C-SR-391-G3 (0.23 in/s), C-FN-392-G3 and C-FN-392-G4.
   - The work **agrees**
3. Condition-driven differences between sister roll stands: the fast rolls on C-RS-423 (157 °F) and C-RS-426 (0.25 in/s in September) go to 4W, while the fast rolls on the other six stands are 13W at 17 strokes of FG-220.
   - The work **agrees**
4. Grease amounts follow 0.005·D·B at 1.35 g per stroke: 6318 or NU318 = 30 strokes, 22220 = 31, 22218 = 24, 22216 and 6313 = 17, 6312 and 22215 = 15. Motors take MG-2, other bearings take FG-220 at n·dm of 50,000 or more and FG-460 below that (so slow rolls and plansifters take FG-460).
   - The work **agrees**
5. Oil changes in 2027: two each for the C Mill blower ends (27-week interval) and the three plansifter drives (34-week interval); one each for C-BE-451, C-BE-453, C-SC-461 to 464, M-RB-501, M-RB-502, M-BE-531 and both ends of M-BL-521 and 522; none for C-BE-452. Latest allowable weeks, if none is pulled ahead: BL-411 24 and 48, BL-412 12 and 36, BL-413 16 and 40, BL-414 8 and 32, PS-431/432 8 and 40, PS-433 12 and 44, BE-451 32, BE-453 24, SC-461/462 40, SC-463 24, SC-464 36, RB-501 18, RB-502 40, BE-531 32, BL-521 16, BL-522 28. The 28 gal pellet mill gearbox is sampled every 13 weeks, four times, not changed.
   - The work **agrees**
6. All work fits Samir's limits: running route averages about 2.0 h a week against 2.5 h (1.5 h in weeks 27 and 31), and a level solution holds every other week close to 2.0 h. C Mill lockout work fits 6 h per down day (12 h in weeks 16 and 52), but leaving all oil changes and yearly lockout greasing at their latest dates overloads week 40, so some is pulled ahead. Lockout tasks land only on C Mill Wednesdays in weeks divisible by 4 or Mix House Fridays in even weeks.
   - The work **agrees**
7. 2027 use before the 10%: MG-2 2,246 g (5.7 cartridges), FG-220 13,080 g (32.9), FG-460 5,434 g (13.7), SGO 150 10.4 gal, SGO 220 6.1 gal, SGO 460 20.1 gal, assuming no extra services from pulling work ahead.
   - The work **agrees**
8. Buy list (use × 1.10 + minimum - on hand, full packs): MG-2 1 case, FG-220 5 cases, FG-460 3 cases, SGO 150 3 pails, SGO 220 3 pails, SGO 320 4 pails (28 gal charge less 10 on hand), SGO 460 5 pails, 4 oil sample kits. Total \$6,319.50 before tax, freight prepaid. FG-460's 6-week lead time makes Friday, November 6, 2026 the last day to send the single PO for arrival by December 18.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
