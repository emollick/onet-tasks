# Schedule a citrus customer's holiday carton releases

[All jobs](../../../README.md) › [Management](../../README.md) › [Industrial Production Managers](../README.md) › everyday assignment for O\*NET task 34

> **O\*NET task:** Review processing schedules or production orders to make decisions concerning inventory requirements, staffing requirements, work procedures, or duty assignments, considering budgetary limitations and time constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a citrus packer's nine-item carton releases into a machine schedule, crew sheet, paper order and delivery dates, staying within a small overtime allowance. |
|:---|:---|
| Employer (invented) | Alondra Container Corporation, Los Angeles, CA |
| To hand over | Excel workbook: run schedule, crew sheet, paper order, delivery schedule |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Powell, Packaging Buyer, Sespe Valley Citrus Association  
> **To:** Production Manager, Los Angeles plant <la.production@alondracontainer.com>  
> **Cc:** Gerald Kaplan <gkaplan@alondracontainer.com>  
> **Date:** Thursday, November 12, 2026, 2:47 PM  
> **Subject:** Our Nov/Dec cartons, can you lay it all out for me?
>
> Hi there!
>
> Navels are coloring up early, so it's all happening at once. My releases for Nov 19 through Dec 2 are attached. Could you work them into a production schedule and send it back by tomorrow morning? Gerald has put your plant files in with mine: specs, paper, stock, machine hours, crew list, your scheduling rules.
>
> One Excel workbook please, with:
>
> - the run schedule, corrugator and converting, by date and shift, with quantities and hours
> - the crew sheet for those shifts, including any temps (that's for your supervisors, but Gerald says it all goes out together)
> - the paper you need to buy, how many rolls and when it lands
> - a delivery date for every one of my release lines, with pallets and truckloads per day so I can warn the dock
>
> A few things while I think of them. Overtime comes out of our season allowance and there's \$1,940 left, so please stay inside that and show me what you're using.
>
> The 4/5 cartons can't be late, tops or bottoms, or the house stops. Really nothing should be late. But if something has to give, let it be the second gift box drop, the Dec 2 one. I'd want it all in one go on the earliest day you can do, not in dribs and drabs.
>
> Oh, and those old display trays with the wrong bar code, just recycle them. I keep forgetting to tell you.
>
> We had four tenths of an inch Tuesday, hooray. Thank you!!
>
> Peggy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Converting\_crew\_Nov16-Dec04.xlsx](inputs/Converting_crew_Nov16-Dec04.xlsx) · Excel workbook, 8 KB
- [Finished\_goods\_3318\_2026-11-12.csv](inputs/Finished_goods_3318_2026-11-12.csv) · CSV table, 1 KB
- [Item\_specs\_Sespe\_3318.xlsx](inputs/Item_specs_Sespe_3318.xlsx) · Excel workbook, 8 KB
- [Machine\_hours\_held\_3318.xlsx](inputs/Machine_hours_held_3318.xlsx) · Excel workbook, 8 KB
- [Roll\_stock\_2026-11-12.xlsx](inputs/Roll_stock_2026-11-12.xlsx) · Excel workbook, 8 KB
- [Scheduling\_rules\_PC-014.docx](inputs/Scheduling_rules_PC-014.docx) · Word document, 39 KB
- [Sespe\_releases\_Nov19-Dec02.xlsx](inputs/Sespe_releases_Nov19-Dec02.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Sespe\_production\_plan\_Nov19-Dec04.xlsx](output/Sespe_production_plan_Nov19-Dec04.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Subject: RE: Our Nov/Dec cartons, can you lay it all out for me?**
>
> Hi Peggy,
>
> Your schedule is attached. Twenty of your 21 release lines arrive on the day you asked, including every 4/5 bottom and top. The one that moves is the second gift box drop: all 36,000 come on one truck on **Friday, Dec 4** instead of Wednesday, Dec 2.
>
> **Why the gift boxes move:** we need two more rolls of white top paper, and the mill takes 10 working days. They land Dec 1, we make board Dec 2, print and cut Dec 3, and ship Dec 4. There is no slack in that, so if the mill is late, that date moves too.
>
> **Overtime:** \$912 of your \$1,940, leaving \$1,028. It is one four-hour Saturday call on Nov 21, needed to get the 4/5 bottoms to you on Monday, Nov 23.
>
> **Trucks for your dock:**
>
> | Day | Pallets | Trucks |
> |---|---|---|
> | Thu Nov 19 | 200 | 4 |
> | Fri Nov 20 | 242 | 5 (one to the yard gate) |
> | Mon Nov 23 | 300 | 6 |
> | Tue Nov 24 | 100 | 2 |
> | Wed Nov 25 | 40 | 1 |
> | Mon Nov 30 | 378 | 8 |
> | Tue Dec 1 | 136 | 3 |
> | Wed Dec 2 | 40 | 1 (yard gate) |
> | Fri Dec 4 | 48 | 1 |
>
> **Paper:** 29 rolls, which must be ordered by noon Friday, Nov 13. Twenty-seven land Nov 20, and the two white top rolls land Dec 1.
>
> **Temps:** none needed.
>
> **Where it's tight:** the machine that makes your 4/5s and bag masters is full to within a few minutes in every slot from Nov 17 to 21. If a run slips, we can extend that Saturday by up to four hours. That would cost up to another \$912, or \$1,824 in all, still inside your allowance.
>
> The old display trays are marked for recycling, and I didn't count them as stock.
>
> Two questions for you:
> 1. Do both display tray orders get the new bar code ending 4417? Only the Nov 24 one says so; I assumed both. We print the first trays Thursday, Nov 19, so please tell me before then if not.
> 2. If the 4/5s need it, may we use the extra Saturday hours without calling you first? Until you say yes, I'll hold at \$912 and check with you.
>
> Glad you got the rain!
>
> Production Manager, Los Angeles plant  
> Alondra Container
>
> Attachment: output/Sespe_production_plan_Nov19-Dec04.xlsx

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

- **Nothing**. Quantities, machine hours, crews, paper and delivery dates all check out against the plant's files and rules. Only the gift box drop she said could move is late, and overtime stays well inside her allowance.
- **Nothing** (counts). All four requested parts are there. Quantities, machine hours, crew cover, paper and trucks agree with the plant's files and rules. Only the gift box drop she allowed to slip is late, and overtime is \$912 of \$1,940.
- **Nothing**. Everything asked for is there and follows the plant's rules. All 4/5 cartons arrive on time, only the permitted gift box drop moves, in one delivery, and overtime is \$912 of \$1,940.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan can be used as it stands. Quantities, machine hours, crews, paper orders and truck counts all hold up against the plant files. Only the second gift box drop moves, to December 4, and overtime is \$912 of the \$1,940.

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
| What it does best | Every run fits its machine window, paper, crew and shipping rule, so 20 of 21 lines arrive on time for only \$912 of overtime. | Fits every 4/5 carton on time through very tight folder-gluer windows, using one \$912 Saturday call, with paper, crew and trucks all reconciling. | A workable schedule that respects machine windows, paper arrivals, crew sign-offs and time off, with only the permitted gift box drop late. |
| What holds it back | Buyer-facing answers and internal plant instructions share one workbook with no short cover note, and several early machine windows have only minutes of slack. | Folder-gluer windows before Nov 23 have only three to six minutes spare, and that risk is noted on the converting tab rather than plainly on the summary. | Folder-gluer windows through Nov 21 have only minutes to spare, and that risk is noted on the Converting tab, not plainly told to the buyer. |
| Why this grade | It delivers everything asked in one clear workbook. The urgent cartons are all on time, only the permitted gift box drop slips, and overtime is under half the allowance. Most professionals would miss at least one hidden constraint. | It answers every request in one clear workbook, moves only the order the buyer said could move, spends under half the overtime allowance, and no mistake that matters was found. Most professionals would slip somewhere. | Everything requested is there and checks out: 20 of 21 lines on time, \$912 of \$1,940 overtime, correct paper order and truck counts. Most planners would slip on at least one of the interlocking constraints. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated quantities, machine hours, paper, crews, overtime and delivery dates against the plant's files, and they hold. Only the permitted gift box drop moves, overtime stays within the allowance, and open questions are clearly put to the customer.
- **Nothing** (counts). Every item asked for is there. Quantities, machine hours, crews, paper and trucks agree with the plant's files and rules. Only the delivery she said could move is late, and overtime stays well inside her allowance.
- **Nothing**. Every order line has a date, only the permitted gift box drop moves, and overtime stays within the allowance. Machine hours, paper, crews and truck counts agree with the plant's files and rules, so it can be used as sent.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: A complete, dependable plan: 20 of 21 deliveries are on time, only the permitted gift box drop moves, and overtime is \$912 of \$1,940. Quantities, machine hours, crews, paper and truck counts all check out against the plant's files, with nothing wrong found.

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
| What it does best | It fits every run into the available machine, crew and paper limits, with 20 of 21 lines on time for only \$912 overtime. | It fits every run into the held machine hours, crew, paper and overtime limits, delivering 20 of 21 lines on time. | It finds a workable schedule that keeps 20 of 21 lines on time with one minimum Saturday call, and the numbers tie across tabs. |
| What holds it back | The folder-gluer schedule has only minutes of slack before the critical 4/5 deliveries, though the plan says so and offers a fallback. | The folder-gluer has only minutes to spare through Nov 21, so the plan leans on a Saturday extension Peggy has not yet approved. | The folder-gluer has only minutes to spare in each weekday window through Nov 20, with extra Saturday hours as the only cushion. |
| Why this grade | Dates, paper orders, crew assignments and overtime all hold up against the plant's rules. Only the delivery she said could move is late, and it arrives in one drop. The message gives her dock what it needs. | Everything requested is there and checks out against the plant's rules. Only the permitted gift box order slips, by two days, overtime is under half the allowance, and the cover note is clear and honest about risks. | Every part requested is there and the figures check against the plant's files. Only the permitted gift box order moves, overtime is under half the allowance, and the message explains the risks plainly. Most managers would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt sheets, lineal feet and run hours for all 23 corrugator runs from the specs: all match, and every run fits the hours held for its board grade
- Rebuilt sheets, setup and run hours for all 28 converting runs: all match, every window fits (tightest 3.3 minutes spare), and the machines, rates and 0.40 hr plate change are right
- Checked board timing: every converting run uses the right board, made at least one day earlier and in sufficient quantity
- Checked all 21 release lines against the buyer's file for item, quantity, date and pallets: all match, and cumulative output plus OK stock covers each delivery with next-day shipping
- Recalculated pallets and trucks by day: 1,484 pallets and 31 loads, matching the workbook and the message
- Recalculated paper: usable stock, inbound timing, pounds per ply, shortages and whole rolls give 13, 9, 5 and 2 (29 in all), and no paper runs below zero on any board date
- Counted mill lead times around the Thanksgiving closing: Nov 20 for liner and medium, Dec 1 for white top
- Tested the gift box move: white top is short without new rolls, so board Dec 2, converting Dec 3 and delivery Dec 4 is the earliest single drop
- Tested overtime: folder-gluer work due by Nov 23 exceeds weekday hours by about 1.5 hours, so one 4-hour Saturday call at \$912 is the minimum, leaving \$1,028
- Checked the crew sheet for sign-offs, shifts, time off, Saturday sign-up, rest hours and helper head counts: no conflicts, and no temps are needed
- Recalculated the workbook in LibreOffice: no values differ from the saved ones and there are no errors
- Looked at all nine page images: everything is readable, with no overlaps or cut-off text
- Compared the message with the workbook: dates, trucks, rolls, overtime and contingency figures agree

Inspector 2:

- All 21 release lines (item, quantity, need date, release number) match the customer's release file, and pallets per line are right.
- Cumulative stock plus finished production covers demand on every delivery date for all nine items. Only line 20, the second gift box drop, is late.
- Sheets, spoilage, rates, setups and the 0.40 hr plate change were recalculated for all 28 converting runs, and every total matches.
- Every converting and corrugator run sits in a real held window on the right board grade, and the hours fit inside each window.
- Every converting run uses board made at least one day earlier, and sheets made cover sheets fed on every run.
- Corrugator lineal feet and hours were recalculated for all 23 runs and match the sheet.
- Usable paper (on hand less allocated less minimum, plus inbound from the day after landing) matches the stock report. The day-by-day balance never goes negative.
- Paper to buy is right at 13 + 9 + 5 + 2 = 29 rolls. Lead times give Nov 20 for kraft and medium and Dec 1 for white top, with the closing skipped.
- Dec 4 is the earliest single-drop date for the second gift box order: white top is usable Dec 2, board runs Dec 2 and converting runs Dec 3.
- Overtime is \$912 (4 hr x \$228). The folder-gluer is about 1.5 hr short without Saturday, and the \$1,824 ceiling is correct and inside \$1,940.
- Operators were checked against sign-offs, shifts, time off and the Saturday sign-up, with no conflict or double booking.
- Feeders and stackers needed never exceed those available on any shift, so zero temps is right. Agency due dates allow for the closing.
- Pallets and trucks per day were recalculated at 52 per trailer: 1,484 pallets and 31 loads. The message, Summary and Dock tabs agree.
- The old bar code trays are left out of stock and marked for recycling as asked.
- All nine page images were viewed, and nothing is cut off, overlapping or at odds with the cell data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Net cartons to run after using OK stock (the 2,500 display trays on HOLD do not count): SVC-4510B 127,200; SVC-4511L 80,800; SVC-4512L 60,000; SVC-0805M 29,625; SVC-2520D 65,000; SVC-1810D 27,000; SVC-3305G 66,000; SVC-3340T 30,000; SVC-9045P 18,500. Sheets including spoilage are about 131,016; 83,224; 61,800; 30,514; 33,800; 28,080; 34,320; 31,200; 18,685.
   - The work **agrees**
2. Paper to buy: 13 rolls of 56K-87 (need 156,393 lb, usable plus inbound 92,010), 9 rolls of 35K-87 (145,856 vs 102,000), 5 rolls of 23M-87 (68,531 vs 48,300), 2 rolls of 42WT-79 (31,955 vs 23,700). Nothing to buy for 26M-87, 26M-79 or 35K-79. Usable is on hand less allocated less minimum balance. A plan with overruns may need slightly more.
   - The work **agrees**
3. Ordered by noon Friday Nov 13, kraft liner and medium land Friday Nov 20 and can be used from Monday Nov 23. White top lands Tuesday Dec 1 and can be used from Wednesday Dec 2.
   - The work **agrees**
4. The second gift box drop (release 08, 36,000) moves from Dec 2 to Friday Dec 4 in one load. White top left after the first gift box drop and both display tray releases is about 3,070 lb against about 11,320 lb needed. It is corrugated Dec 2, die cut on RDC-4 Dec 3 (5.85 hr run plus 1.25 hr setup = 7.10 hr in a 7.5 hr window) and delivered Dec 4. All 20 other lines can meet their requested dates.
   - The work **agrees**
5. Saturday Nov 21 overtime is needed on FFG-2 only. Goods due by Nov 23 take 24.5 run hours on FFG-2 and the weekday windows through Nov 20 total 27.5 hours, leaving 3.0 hours; one 0.75 hr setup in each of the six windows already takes 4.5. The least possible is the 4 hour minimum, \$912; a 5 hour shift is \$1,140; the full 8 hours is \$1,824. All fit the \$1,940 allowance, but a second machine alongside a full FFG-2 shift would not. The die cutters need no overtime.
   - The work **agrees**
6. Saturday operator on FFG-2 is Janet Woods. Arthur Day is the only one who can cover RDC-4 for Olivia Palmer on Friday Nov 20 swing, which ends at 22:00, so a 06:00 start would give him 8 hours off instead of 10. Logan Pruitt and Sara Li did not sign up; Hannah Wheeler is not signed off on FFG-2. Three of the five Saturday helpers are needed. If RDC-4 is not used on Friday swing, Arthur Day is also possible.
   - The work **agrees**
7. Other cover if the windows are used: Nov 19 day FFG-2 Logan Pruitt, RDC-4 Jordan Aguilar, RDC-5 Janet Woods; Nov 23 to 25 day FFG-2 Janet Woods; Nov 24 and 25 swing FFG-2 Arthur Day. Temps equal helpers needed less helpers available: with every held window in use, 1 on Nov 19 day, 1 on Nov 20 swing, 1 on Nov 24 day, 2 on Nov 24 swing, 2 on Nov 25 day, and none otherwise. Leaving a machine window unused lowers these.
   - The work **agrees**
8. Pallets and 52-pallet loads by delivery day, on the requested dates with the gift boxes moved: Nov 19 200/4; Nov 20 242/5; Nov 23 300/6; Nov 24 100/2; Nov 25 40/1; Nov 30 378/8; Dec 1 136/3; Dec 2 40/1; Dec 4 48/1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
