# Build the Q3 master production schedule

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 11375 of [Production, Planning, and Expediting Clerks](../../../jobs/43-office-support/43-5061.00-production-planning-and-expediting-clerks/README.md)

> **O\*NET task:** Plan production commitments or timetables for business units, specific programs, or jobs, using sales forecasts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/43-office-support/43-5061.00-production-planning-and-expediting-clerks/11375-everyday-build-the-fourth-quarter-bake-plan/README.md).

| What was asked | Turn a salsa and queso maker's sales forecast into a 13-week production schedule for two lines, with stock, line hours and sales commitments. |
|:---|:---|
| Employer (invented) | Singleton Kitchens, Inc., Dallas, TX |
| To hand over | Excel workbook: weekly schedule by line, projected stock, line hours, and a one-page commitment sheet for Sales |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 49 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Sullivan, Planning & Logistics Manager, joan.sullivan@singletonkitchens.com  
> **To:** Selam Holmes  
> **Date:** Monday, June 15, 2026, 9:12 AM  
> **Subject:** Q3 master schedule
>
> Morning Selam,
>
> Hope the weekend was good. It's that time again: can you put together the Q3 master schedule for both lines, weeks 27 through 39, off Liam's sales forecast? I'd like it by end of day Wednesday so we can walk through it at Thursday's S&OP meeting.
>
> Liam sent a few changes Friday after rev 2 went out. They're all good with me, so plan off rev 2 plus his email.
>
> One Excel workbook is fine. In it I need:
>
> - the weekly schedule for each line, by item, so Brandon can print it and run from it
> - the projected stock and the line hours behind it, so we can see it all hangs together
> - one page for Liam's team with what we're committing to: cases by business unit and period, plus every promo, launch and program order with its ship week and the week it'll be packed and ready. If there's anything we can't cover, say so there.
>
> July's a bit of a pain with both lines down for maintenance, and then the school order and all the Labor Day stuff land right behind it. I'd love to get through the quarter without Saturdays. If we can't, show me which line and which dates, so Brandon can give people notice.
>
> I've attached the forecast, Liam's email, last night's inventory, the line schedule for this week and next, the item data, the plant calendar and our scheduling guidelines.
>
> Thanks! Shout if you want to look at it together Wednesday.
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FG\_inventory\_by\_lot\_20260614.csv](inputs/FG_inventory_by_lot_20260614.csv) · CSV table, 4 KB
- [Item\_planning\_data.xlsx](inputs/Item_planning_data.xlsx) · Excel workbook, 8 KB
- [Liam\_Lane\_forecast\_changes\_0612.eml](inputs/Liam_Lane_forecast_changes_0612.eml) · email, 2 KB
- [Line\_schedule\_wk25-26.xlsx](inputs/Line_schedule_wk25-26.xlsx) · Excel workbook, 8 KB
- [PL-104\_Master\_schedule\_guidelines.docx](inputs/PL-104_Master_schedule_guidelines.docx) · Word document, 38 KB
- [Plant\_calendar\_Q3\_FY26.pdf](inputs/Plant_calendar_Q3_FY26.pdf) · PDF, 3 KB
- [Sales\_forecast\_Q3\_FY26\_rev2.xlsx](inputs/Sales_forecast_Q3_FY26_rev2.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q3\_FY26\_master\_schedule\_wk27-39.xlsx](output/Q3_FY26_master_schedule_wk27-39.xlsx) · Excel workbook, 100 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joan,
>
> The Q3 master schedule is done, one Excel workbook for both lines, weeks 27 through 39. It covers all of Liam's forecast (288,050 cases). Every promo, launch and program order is packed by the end of the week before it ships, or earlier.
>
> **Saturdays**
> - **Line 1:** none.
> - **Line 2:** two, **Saturday 7/11 and Saturday 7/25**. Brandon should give notice by Friday 6/26 and Friday 7/10.
> - **Why we need them:** Line 2 has 142.5 regular hours through week 31. The pouches due by then, school order included, need at least 154.6. Weeks 27 and 28 are already full, so there's no room left to build ahead.
>
> **Decision for you by Thursday: are you OK with both Saturdays?** With fewer, we could still ship every order, but some pouch items would fall below safety stock, which our guidelines don't allow. I planned on two.
>
> | Line 2 Saturdays | Below safety stock at end of week 31 | Back to normal |
> |---|---|---|
> | Two (this plan) | None | – |
> | One (7/11) | 4 items, about 490 cases | Week 32 |
> | None | 5 items, about 1,450 cases | Week 33 |
>
> **What to watch**
> - **School order (6,000 cases, ships week 32):** it won't all fit by week 30, so it finishes in week 31. If the sealer job runs late, this order is at risk. I left Saturday 8/1 open as a fallback. Liam should book the truck for midweek, not Monday 8/3, to clear the QA hold.
> - **Chipotle Queso:** it's packed in week 31, the first week allowed. If the labels come a week late, we can swap runs with week 32 and still ship in week 33.
> - **Extra pouch orders:** there's no room for any shipping before week 33.
> - **Warehouse:** it peaks at 693 of 720 pallet positions in week 28.
>
> **Using the workbook**
> - Brandon can print the two line tabs, plus run sheets laid out like the weekly line schedule.
> - The Commitments tab is Liam's page.
> - Stock and line hours have their own tabs. My assumptions are at the bottom of the Summary.
> - If you change a batch count, the numbers and checks update. The Saturday dates and written notes don't.
>
> Happy to go through it together Wednesday.
>
> Selam
>
> Files are in /work/output:
> - Q3_FY26_master_schedule_wk27-39.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule covers every order, follows the plant's rules and includes all four late changes. The slightly wrong reason given for one Saturday shift changes neither the date nor the need for it.
- **Nothing** (counts). The schedule uses the right forecast changes, fits the line hours, keeps stock above minimum and covers every order. The Saturday dates are right; one is explained slightly wrongly, which changes nobody's action.
- **Nothing**. The schedule covers every order, uses all four sales changes, and stays within line hours, stock and warehouse limits. One reason given for the July 25 Saturday shift is loosely worded, but the shift and date are right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary says the Saturday 7/25 shift is needed because the school order is running. By the work's own run sheet that order finishes Friday, and Saturday runs Jalapeno Queso. The shift is still needed for that week's hours. *(wording)*

The verdict: A sound, ready-to-use schedule: every order is covered on time, stock, line hours and warehouse space stay within the rules, and the two Saturday shifts are truly needed. The only slip is a loosely worded reason for the second Saturday.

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
| What it does best | It covers every order within all the planning rules using only two Saturdays, and proves with hours why both are needed. | A fully linked schedule meets every stock, hours and warehouse rule, and it proves exactly why Line 2 needs two Saturdays. | The schedule meets every stock, hours and warehouse limit, and it proves exactly why Line 2 needs two Saturdays, with lower-Saturday options for Joan. |
| What holds it back | The reason given for Saturday 7/25 is slightly off: the school order finishes Friday and another queso runs that day. | The stated reason for the 7/25 Saturday does not match its own run sheet, and Line 2 has almost no slack through week 31. | The stated reason for the 7/25 Saturday is slightly off, and the no-Saturday options are summarized without their workings in the workbook. |
| Why this grade | The schedule meets stock, line-hour and warehouse limits every week and includes all of Liam's changes. It names the two Saturdays with notice dates and adds printable run sheets and a clear sales page. The only slip is harmless. | All four late forecast changes are included, every order is covered and only two Saturdays are used, with notice dates. Run sheets can be printed and the sales page is clear. The one slip is a harmless wording error. | I rebuilt the stock and hours from the source files and found no shortages or overloads. All of Liam's changes are in, the run sheets are printable, and the sales page is clear. The one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule includes all the late forecast changes, follows the plant's rules, covers every order on time, and names the two Saturdays needed with reasons. The line sheets and the sales page are ready to print and use.
- **Nothing** (counts). I recalculated the plan from the original files. Stock, line hours, warehouse space and every order date hold up, Liam's changes are in, and the two Saturdays are justified. It prints cleanly and can go to Thursday's meeting.
- **Nothing**. Recalculating from the original files gave the same stock, line hours and warehouse space. Every order is packed in time, Liam's changes are included, the two Saturdays are truly needed, and the pages are ready to print.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule covers all 288,050 forecast cases, packs every promotion on time, and stays within line hours, safety stock and warehouse space. It correctly shows that the pouch line needs two Saturdays, with dates and notice deadlines. Rechecking the figures turned up no mistakes.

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
| What it does best | It proves that exactly two Line 2 Saturdays are needed, names the dates, and shows what running fewer would cost in safety stock. | The schedule meets every stock, hours, run-size and warehouse rule, and it proves why exactly two Line 2 Saturdays are needed. | A fully feasible schedule that meets every stock, hours and warehouse rule, and proves why exactly two Line 2 Saturdays are needed. |
| What holds it back | Line 2 has almost no spare hours through week 31, and the fewer-Saturday options were tested outside the workbook, so Joan cannot check them. | The fewer-Saturday options were tested outside the workbook, so Joan cannot check those figures herself. | Line 2 has almost no spare time through week 31, and the fewer-Saturdays options are only summarised, not shown in the workbook. |
| Why this grade | The schedule applies all four late changes, keeps every item above its minimum stock, and fits the line hours and warehouse. It gives production printable run sheets and sales a clear one-page commitment, with no significant errors. | I rebuilt stock, hours and pallets from the source files and everything matched. All four forecast changes are in, every order is ready on time, and the Saturday dates, notice deadlines and risks are clearly stated. | I rebuilt stock, hours and pallets from the source files and they matched, with no rule broken. All four late forecast changes are in, the Saturdays are dated and justified, and the sales and print pages are ready to use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Demand: rebuilt from rev 2 plus the four email changes. 234,350 base + 53,700 events = 288,050 cases, and business unit by period totals match.
- Opening stock: rebuilt from the lot report (AVL+QAH, BLK left out), plus wk 25-26 runs, less 2/5 of P6 base. The items I traced match.
- Closing stock against safety stock, next-week events and the wk 39 target: no shortfall in any item or week. Smallest cushion is 0, on R-1120 and F-3130.
- Line hours, setups, minimum runs and 75% to 100% load: all within the guidelines. Line 1 runs 75.0% to 93.9%, Line 2 75.1% to 99.8%.
- Warehouse: peak is 693 of 720 pallet positions in wk 28, as stated.
- Two Line 2 Saturdays as the minimum: an integer program found no feasible plan through wk 31 with a single Saturday. Two work, 8.75 setup hours is the true minimum, and 8/1 can replace either date.
- Fewer-Saturday table: one Saturday gives 4 items and 490 cases short, back in wk 32. None gives 5 items and 1,450 short, back in wk 33. Both reproduce.
- School order cannot finish by wk 30: confirmed. About 124 run hours would be needed against 120 available.
- Chipotle label-slip fallback: swapping with the wk 32 R-1110 run fits (about 74.8 of 75 hours in wk 31).
- All 14 event lines: item, customer, cases, ship week and ready week checked against the inputs, and each is packed by the week before it ships.
- Notice dates, firm/flexible/planned weeks, closures, off-limits Saturdays and salsa-before-queso order: all correct.
- Recalculated the workbook in LibreOffice: no differences from the saved values. Changing batch counts updated stock, commitments and run sheets, and tripped the checks correctly.
- Rendered all 18 print pages: readable, nothing clipped, and the Commitments page fits on one sheet.

Inspector 2:

- Opening stock rebuilt from lot report (AVL+QAH, no BLK), wk 25-26 schedule and 2/5 of P6 base: all 18 items match
- Demand rebuilt from rev 2 plus Liam's four changes: 288,050 cases, 53,700 of them events; all weeks, business units and periods match
- Weekly closing stock re-simulated for 18 items x 13 weeks: matches the Stock tab; none falls below safety stock, next-week event cover or the wk 39 target
- Line hours recalculated with setups, rates and calendar: Line 1 runs 75.0-93.9%, Line 2 75.1-99.8%; no week is over its hours
- Minimum runs, whole batches, A/B/C run frequency and salsa-before-queso order: all met
- Pallet positions recalculated: peak 693 in wk 28, under 720
- All 14 event lines checked for ready week and ship week: correct, each ready at least a week before it ships
- Optimiser on Line 2: one Saturday cannot meet the guidelines and two can; 8/1 does work in place of either date
- Fewer-Saturdays options re-solved: one Saturday gives 490 cases short on 4 items; none gives about 1,450 on 5 items, back to normal in wk 33; both as stated
- Fallback claims checked: Chipotle Queso/wk 32 swap fits the hours and still ships wk 33; the school order cannot all fit by wk 30
- Notice dates, plant closures, down days and firm/flexible/planned marks agree with the calendar and PL-104
- Run sheets compared with the line tabs, and page images viewed: they match, with nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Opening stock for week 27 (AVL + QAH lots at 6/14, excluding BLK lots of 212 cs R-1012 and 96 cs F-3010, plus weeks 25-26 production, less 2/5 of P6 base) totals 58,690 cs. By item: R-1010 5,860; R-1011 10,040; R-1012 3,350; R-1020 3,260; R-1030 2,080; R-1110 6,310; R-1111 4,160; R-1120 0; P-2010 4,380; P-2011 4,950; P-2050 2,580; P-2110 3,770; F-3010 2,160; F-3020 1,370; F-3030 1,090; F-3110 2,080; F-3111 1,250; F-3130 0.
   - The work **agrees**
2. Q3 demand after Liam's four changes is 288,050 cs. Retail P7/P8/P9 = 42,600/46,800/82,200 (171,600); Private Label 15,000/25,800/23,000 (63,800); Foodservice 12,800/18,400/21,450 (52,650). All of it can be committed.
   - The work **agrees**
3. Liam's changes applied: Lone Oak ad ships week 34 (P-2110 6,000, P-2011 4,000), chipotle launch 5,000 ships week 33 and packs only in weeks 31-32 before it ships, co-op order 6,000 of F-3130 ships week 32, F-3020 base cut to 400 cs/week from week 31.
   - The work **agrees**
4. Line 1 needs no Saturdays. Available straight time is 900.0 hr; the minimum run time in whole batches is about 728 hr before setups, and a schedule meeting every rule was found at about 787 hr. Weeks 33, 34 and 36 need more than 75 hr if built just in time, so stock has to be built in earlier weeks.
   - The work **agrees**
5. Line 2 needs at least two Saturday shifts by the end of week 31, chosen from weeks 28, 30 and 31 (July 11, July 25, August 1). Through week 31 it has 142.5 straight-time hours but needs 145.9 run hours in whole batches plus at least 5.25 hr of setups, so it is short by 8.6 hr or more and one 7.5 hr shift is not enough. Two are enough, with none needed later.
   - The work **agrees**
6. By the close of week 31 F-3130 stock must be at least 6,600 cs (6,000 order + 600 safety stock), which is 33 batches. By the close of week 32 R-1120 must be at least 6,200 cs (9 batches = 6,660).
   - The work **agrees**
7. Every event must be packed by the week before it ships: BOGO wk 28; co-op and back-to-school wk 31; chipotle launch wk 32; Lone Oak ad wk 33; Labor Day endcap wk 34; Hargis stock-in wk 35; football wk 36; Hispanic Heritage and State Fair wk 37. That week's closing stock covers event cases plus safety stock.
   - The work **agrees**
8. Schedules will vary. A valid one uses whole batches at or above minimum run, stays within weekly hours (Line 2 zero in week 29, Line 1 30.0 in week 30), holds safety stock, stays at or under 720 pallets, and closes week 39 at the higher of safety stock or two weeks of P10 base. The reference solution peaks at 664 pallets in week 28.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
