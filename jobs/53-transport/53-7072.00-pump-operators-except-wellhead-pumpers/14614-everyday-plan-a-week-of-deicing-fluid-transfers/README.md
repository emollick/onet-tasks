# Plan a week of deicing fluid transfers

[All jobs](../../../README.md) › [Transport](../../README.md) › [Pump Operators, Except Wellhead Pumpers](../README.md) › everyday assignment for O\*NET task 14614

> **O\*NET task:** Plan movement of products through lines to processing, storage, and shipping units, using knowledge of interconnections and capacities of pipelines, valve manifolds, pumps, and tankage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan a week of railcar, tank and truck pumping at a liquids terminal, with car order, schedule, valve line-ups and tank gauges, for a deicing fluid supplier. |
|:---|:---|
| Employer (invented) | Kenilworth Liquid Terminals, Washington, DC |
| To hand over | Excel workbook: car placement order, transfer schedule, valve line-ups and tank gauges |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **18 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 16 minutes, 18 minutes, 22 minutes) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Park, Supply Planner, Chesapeake Airfield Fluids  
> **To:** Jerry Payne, Lead Pump Operator, Kenilworth Liquid Terminals <jpayne@kenilworthliquid.com>  
> **Cc:** Matthew Rose, Quality, Chesapeake Airfield Fluids  
> **Date:** Thursday, September 17, 2026, 4:20 PM  
> **Subject:** Pumping plan for our fall fill, week of September 21
>
> Jerry,
>
> Our fall fill at Kenilworth runs Monday, September 21 through Friday, September 25. The nomination is attached: seven railcars waiting at Benning Yard and thirteen trucks. Nothing of ours moves before Monday, so you can plan from tonight's tank gauges.
>
> Please send me your transfer plan for the week as one Excel workbook, with:
>
> 1. The order you want the cars placed: which car, which switch day, which spot.
> 2. The schedule for every move, including blends and flushes: date, start and stop, source, destination, pump, rate and gallons. Give each truck an appointment time inside its window.
> 3. The valve line-up for every move, the way your manual calls for it. Matthew reviews these before product moves.
> 4. Gallons and gauges for each tank, move by move, from opening on Monday to close on Friday.
>
> Two things matter to us. I need at least 20,000 gallons of Type I 55/45 in T-103, released by your lab, at close on Friday, because the airports may call over the weekend. And please keep each railcar in one tank if it will fit, since we track by lot.
>
> I place the car order with CSX at noon tomorrow and confirm the trucks right after, so I need the plan by 10:00 Friday morning. Those appointment times go straight to the carriers.
>
> Thanks,
>
> Kathryn Park  
> Supply Planner  
> Chesapeake Airfield Fluids, Inc.
>
> Attachment: CAF_nomination_2026-39.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAF\_nomination\_2026-39.xlsx](inputs/CAF_nomination_2026-39.xlsx) · Excel workbook, 8 KB
- [Dispatch\_board\_wk39.xlsx](inputs/Dispatch_board_wk39.xlsx) · Excel workbook, 6 KB
- [KLT\_valve\_line\_pump\_list.xlsx](inputs/KLT_valve_line_pump_list.xlsx) · Excel workbook, 9 KB
- [M-102\_transfer\_manifold\_rev7.pdf](inputs/M-102_transfer_manifold_rev7.pdf) · PDF, 41 KB
- [Ops\_Manual\_Sec4\_Transfers.docx](inputs/Ops_Manual_Sec4_Transfers.docx) · Word document, 38 KB
- [Tank\_gauge\_sheet\_2026-09-17.pdf](inputs/Tank_gauge_sheet_2026-09-17.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAF\_transfer\_plan\_2026-39.xlsx](output/CAF_transfer_plan_2026-39.xlsx) · Excel workbook, 51 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The transfer plan for the week of September 21 is attached as one workbook. All seven cars and all thirteen trucks fit, every truck is inside its window, and each car goes to one tank. T-103 closes Friday at 22,100 gal of 55/45. The lab is due to release it at 11:50 that morning.
>
> **Car order for CSX (sheet 1)**
>
> | Switch | Spot 1 | Spot 2 | Spot 3 |
> |---|---|---|---|
> | Mon 9/21 | UTLX 208417 | UTLX 208533 | PROX 41762 |
> | Wed 9/23 | UTLX 208390 | GATX 017735 | GATX 017748 |
> | Fri 9/25 | PROX 73119 | – | – |
>
> Please hold CSX to these days. Our slop tank has room for only one rail header flush before it is pumped out on September 28. All four glycol cars therefore have to unload before the first acetate car. Cars of the same product can trade spots on the same day.
>
> **Truck appointments (sheet 2)**
>
> | Day | Time in lane |
> |---|---|
> | Tue | T01 06:30, T02 06:30, T03 12:00, T04 13:00 |
> | Wed | T05 06:30, T06 08:00 |
> | Thu | T07 06:30, T08 08:00, T09 10:00, T10 12:00 |
> | Fri | T11 06:30, T12 10:30, T13 12:30 |
>
> Two trucks need to be on time:
> - **T02, Tuesday:** Lane 2 is taken from 08:00 to 10:00. If the truck is not in the lane by 07:00, it loads at 10:00.
> - **T11, Friday:** it has to load before we make your weekend stock. That last blend must start by 11:40 to be released Friday. The plan starts it at 07:30.
>
> **Weekend calls:** we are closed Saturday and Sunday. The product will be ready, but a weekend load needs a call-out agreed with our Operations Manager. If you think you will need one, please tell us before Friday.
>
> **For Matthew**
> - The valve line-ups are on sheet 4, with a column for his review.
> - Before T04 unloads on Tuesday, we must confirm what is standing in the Lane 2 unloading line. Acetate receipts use the same line, and our records don't show what it holds now. If it is not Type IV, the truck waits until the line is cleared and he agrees.
> - We also need to confirm that the new stem guard on the T-201 suction valve is not galvanized before the first acetate move.
>
> The plan starts from Thursday's 16:00 gauges. We will re-gauge Monday at 06:00 before anything moves. The schedule is on sheet 3, the gallons and gauges are on sheet 5, and the other hold points and my assumptions are on sheet 8.
>
> The file is output/CAF_transfer_plan_2026-39.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 2 | 1 |
| Without it | 8 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Car order, truck times, valve line-ups, tank levels and weekend stock all hold together and meet the request. The valves missing from one explanatory column are still on the list crews check, and the blend note is merely overcautious.
- **Nothing** (the middle answer). Car order, truck times, tank limits, lab releases and valve routes hold together, and the weekend stock is met. The three valves missing from one column are still listed to be checked closed; the blend note is harmlessly cautious.
- **Nothing**. Car order, truck times, tank levels and the weekend stock all check out against the terminal's rules. The three valves missing from one column are still on the list operators check closed, and the blend remark changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **7 minutes**. On the valve line-up sheet, add V-2 and V-3 (full acetate cars) to Move 10's different-product column, and V-1 (emptied glycol car) to Moves 14 and 15.
- **8 minutes** (counts). On the line-ups sheet, add V-2 and V-3 (acetate cars) to the different-product column for Wednesday's glycol car, and V-1 (emptied glycol car) for both acetate unloadings.
- **10 minutes**. On the valve sheet, add V-2 and V-3 (full acetate cars) to Wednesday's glycol unloading, and V-1 (emptied glycol car) to both acetate unloadings, then check the other railcar rows.

**Confirmed mistakes**

Mistakes that matter:

1. For Wednesday's glycol railcar, the column naming valves that hold back a different product omits V-2 and V-3, with full acetate cars behind them. The two acetate unloadings likewise omit V-1, behind which sits the emptied glycol car. All three are only in the general closed list. *(missing)*

Slips that would do no harm:

1. The notes say concentrate left in the fill line after a railcar could make Blends 2 and 3 slightly strong. Only Blend 2 is affected: its recirculation clears the line, and no glycol car follows before Blend 3. *(reasoning or advice)*

The verdict: A sound, workable plan: car order, truck times, blends, flush and tank levels all check out, and 22,100 gallons are released by Friday. Its one real weakness is that the cross-contamination column omits the valves holding back neighbouring railcars in three moves.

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
| What it does best | Every car, truck, blend and flush fits the crew, lane, tank and lab limits, leaving 22,100 released gallons in T-103 by Friday midday. | It fits all cars, trucks, three blends and the single possible flush into one workable week, with lab releases, crew and tank limits all respected. | A workable week: one header flush, every truck inside its window, each car in one tank, and 22,100 gallons released in T-103 by Friday. |
| What holds it back | For three railcar moves, the column flagging valves that hold back a different product leaves out some car-spot valves Quality would want highlighted. | For three railcar moves, the column flagging valves that hold back a different product misses some, though all appear in the general closed list. | The column flagging valves that hold back other products omits the rail spot valves on three Wednesday unloadings, though they are in the closed list. |
| Why this grade | The car order, truck times and tank figures hold up and can be sent out as they are. The missed valves still appear on the closed list, and the stop-and-check points exceed what most operators would supply. | Car order, appointments, valve routes and gauges can be used as sent, and Friday closes with 22,100 released gallons. The missed warnings sit in a secondary column, and those valves are still listed to check closed. | The schedule, tank levels and valve routes hold up against the manual and bookings, and it adds useful stop-and-check points. The missed warnings matter for quality review, but those valves are still listed to be closed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Car order, truck times, tank limits and Friday's stock all hold up. Every valve that must be shut is in the check-closed list. The remaining slips are small and would not change what anyone does.
- **Nothing** (the middle answer). Car order, truck times, tank limits and Friday's stock all hold up. The valves missing from the reviewer's column are still on the check-closed list, and the gauging and blend-note slips change no car, truck or pumping time.
- **Nothing**. Car order, truck times, tank limits, lab releases and Friday's 22,100 gallons all hold up. The valves missing from one column are still listed to be checked closed, and the other slips change nothing anyone would do.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **16 minutes**
  - On the valve sheet, add the neighbouring cars' valves, with what is behind them, to the reviewer's column: V-2 and V-3 for Move 10, V-1 for Moves 14 and 15. (6 minutes)
  - Arrange for a named person outside the safety talk to gauge the tanks Monday at 06:00, then put that name in the Notes sheet and the cover message. (10 minutes)
- **18 minutes** (counts)
  - On the line-up sheet, add the two acetate cars' valves (V-2, V-3) to Move 10's different-product column, and the emptied glycol car's valve (V-1) to Moves 14 and 15. (8 minutes)
  - Arrange for someone outside the safety talk, such as Thursday's gauger, to measure the tanks at 06:00 Monday, then name them in the plan's first hold point and the message. (10 minutes)
- **22 minutes**
  - On the line-ups sheet, add the neighbouring-car valves to the reviewer's column: V-2 and V-3 for Move 10, V-1 for Moves 14 and 15, saying what each holds back. (10 minutes)
  - Arrange for someone other than the two pump operators to gauge the tanks Monday at 06:00, then name that person in the Notes sheet's first hold point and the covering message. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For Wednesday's railcars, the column showing the quality reviewer which valves hold back a different product omits the valves to the neighbouring cars: acetate beside the glycol unload, and the emptied glycol car beside the acetate unloads. They appear only in the general check-closed list. *(missing)*
2. The plan says all tanks will be re-gauged Monday at 06:00 before anything moves. Both pump operators are in a safety talk until 06:30, when the first job starts. It should name someone else to gauge or start the first job later. *(reasoning or advice)*

Slips that would do no harm:

1. The notes say concentrate left in a pipe after a railcar could make Blends 2 and 3 about 0.4 of a point too strong. Only Blend 2 is exposed; its mixing step clears the pipe and no glycol car follows before Blend 3. *(reasoning or advice)*

The verdict: A sound, usable plan: all cars and trucks fit, the tank figures add up, and the weekend stock is ready Friday. It needs two small fixes: Wednesday's list of product-separating valves is incomplete, and nobody is free for Monday's 06:00 tank check.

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
| What it does best | It fits every car, truck, blend and the single possible flush into a workable week, with the weekend stock released on Friday. | It fits all seven cars, thirteen trucks, three blends and one flush within crew, tank, lab and slop limits, leaving 22,100 gallons released Friday. | It fits all cars, trucks, blends and the single affordable flush into a workable week, with tank gallons that add up. |
| What holds it back | The quality reviewer's column leaves out valves to neighbouring cars holding the other product on Wednesday, and nobody is free for Monday's 06:00 gauging. | The quality reviewer's column for Wednesday's railcars omits neighbouring-car valves holding a different product, though the check-closed list does include them. | Wednesday's line-ups leave neighbouring-car valves out of the column showing the quality reviewer which valves separate different products. |
| Why this grade | The car order, truck times, tank levels and lab releases all work and can be sent straight out. The two mistakes are quick fixes, and the omitted valves still appear in the check-closed list. | The car order and truck times can go straight out, and the tank figures hold up. It also spots hidden contamination risks most planners would miss. The slips are real but quickly fixed and don't change the schedule. | The car order, truck times and weekend stock can be used as sent, and it catches hazards many would miss. The omitted valves still appear in the check-closed list, and the Monday gauging clash is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Car order: cars run oldest arrival first within each product, the glycol cars all unload before the one flush, and switch days and spots agree. Right.
- Flush: 320 ft x 1.65 gal/ft x 2 = 1,056 gal, against 1,800 gal of room in T-9, so only one changeover fits. Right.
- Pump times and job times for all 24 moves were recalculated from gallons, working rates and manual allowances. All agree.
- Truck appointments: all 13 fit inside their windows gate to gate, with no lane clash with the dispatch board or the Thursday scale calibration. Right.
- Crew: never more than two jobs at once, and one when the board takes an operator. Right.
- Tank balances: T-101 peaks at 57,040 gal, T-102 at 53,890, T-202 at 36,750 and T-104 at 13,500, and T-103 closes at 22,100. All stay within safe fill and heel.
- Every opening, stand-by and stop gauge was recomputed from gallons per inch to the nearest 1/8 in. No errors.
- T-10 with 6 gpm make-up has a low point of 2,399 gal on Wednesday. Right.
- Blends: the 55/45 split, one turnover at 200 gpm, sample times and release times are right. The Friday 11:40 latest start is right.
- Lab holds: no tank is drawn while on hold, and the release times follow the manual.
- Valve line-ups were traced against M-102 Rev 7. The open sequences are right and the check-closed lists cover the shared headers.
- The separate product-segregation column was checked against what is on each spot. Omissions were found on Moves 10, 14 and 15.
- Fallback figures in the Notes (65,290, 41,150 and 4,644 gal) were recalculated. Right.
- Page images of the car order, truck times, schedule, the first line-up page and the week board are readable and match the tables.

Inspector 2:

- Railcar order against the rules (oldest arrival first, three spots, pulled at the next switch, one tank per car, safe fill): all pass
- Rail flush 2 x 320 ft x 1.65 = 1,056 gal against 1,800 gal room in T-9: only one changeover is possible, and the plan has one
- All 13 trucks (35 min + pumping, rounded up to 5) against windows, lane closures and tank releases: all pass
- Pump minutes for every move recalculated from gallons and rate: all agree, rounded up to the minute
- Operators, pumps and the two-transfer limit against the dispatch board: no clash in the pumping schedule. The Monday 06:00 gauging overlaps the toolbox talk
- Blend volumes at 55/45, one-turnover recirculation, sampling and release times: correct. T-103 closes at 22,100 gal, released Friday 11:50
- All valve line-ups traced on M-102 and the valve list: the open order and the closed valves are right for every move
- All tank balances, stand-by gallons and 1/8 in gauges recalculated, with RO make-up: all agree, and none is above safe fill or below heel
- Fallbacks checked (T02 at 10:00, PROX 73119 to T-201, Blend 3 latest start 11:40): all work
- Net lb divided by lb/gal for the seven cars: within 1 gal, as claimed
- Page images viewed for sheets 1, 2, 3, 7 and 8 and parts of sheets 4 and 5: readable, and they match the cells

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): nothing**. The car order, truck times, schedule, gauges and releases all work and meet the Friday stock target. The two slips do not change any valve position, gallons or times, so the plan can be used without rework.
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. Schedule, crew loading, tank balances and the 20,000 gal Friday stock all check out; only three missing entries in the Quality-reviewed cross-product valve column and one wrong basis note stand between it and use.
  - In the valve line-up sheet, add V-2 and V-3 (acetate cars behind them) to Wednesday's glycol car move, and V-1 (emptied glycol car) to the two acetate car moves. (10 minutes)
  - Correct note 5 on the notes sheet: only Blend 2 can be made strong by concentrate left in the fill line, because Blend 2's recirculation clears it before Blend 3. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Car order: Monday UTLX 208417, UTLX 208533 and PROX 41762 (all T1C); Wednesday UTLX 208390 (T1C) first, then GATX 017735 and GATX 017748 (KAC); Friday PROX 73119 (KAC). Follows from three spots, oldest first, and only one header flush being possible. Spot numbers are the planner's choice.
   - The work **agrees**
2. Exactly one rail header flush, glycol to acetate, Wednesday after the fourth T1C car: header 320 ft x 1.65 = 528 gal, two volumes = 1,056 gal. T-9 has 5,700 - 3,900 = 1,800 gal of room, so a second flush (2,112 total) does not fit before the 9/28 pump-out. T-9 ends at 4,956 gal.
   - The work **agrees**
3. Three blends are needed. Trucks take 30,000 gal and 20,000 must remain, so at least 43,900 gal must be blended; T-103 safe fill of 24,700 cannot do that in two. First before Tuesday's first truck, second after Wednesday's truck and before Thursday's second, third Friday after the morning truck, sampled by 1500 Friday. Each batch is 55% T1C / 45% DI water, e.g. 18,600 = 10,230 + 8,370; 15,000 = 8,250 + 6,750. T-10 gives at most 9,000 gal at a time plus 360 gal/h make-up.
   - The work **agrees**
4. All seven cars fit whole. Monday: one T1C car to T-101 (21,400 gal, room 37,500) and two to T-102 (9,800 gal, room 49,100). The Wednesday T1C car then fits T-101 only if about 6,400 gal or more has been drawn for blending (or it must go after equivalent draw from T-102). GATX 017735 and 017748 cannot both go into T-202 (5,600 + 35,640 = 41,240 against 39,900).
   - The work **agrees**
5. Friday close totals: T1C = 31,200 + 87,980 less 55% of gallons blended (92,450 if 48,600 is blended); KAC 31,200 + 5,600 + 53,400 - 17,600 = 72,600; Type IV in T-104 3,900 + 9,600 - 4,500 = 9,000; T-103 20,000 to 24,700, released.
   - The work **agrees**
6. Pump times: T1C cars 73 to 74 min at 300 gpm on P-1; KAC cars 89 to 90 min at 200 gpm on P-4; 55/45 trucks 25 min plus 35 in lane = 60; KAC trucks 22 + 35 = 57, booked 60; Type IV in 54 + 35, booked 90; Type IV out 50 + 35 = 85.
   - The work **agrees**
7. Line-ups from M-102: T1C car to T-101: V-1/2/3, V-11, P-1, V-31, V-101F. KAC car to T-201: V-1/2/3, V-42, P-4, V-43, V-201F. Flush: V-10S, P-5, V-14, RH, V-15, T-9. Blend: V-101S or V-102S, V-22, P-2, V-33, V-103F, plus V-10S, P-5, V-16; recirculate V-103S, V-22, P-2, V-33, V-103F. 55/45 truck: V-103S, V-22, P-2, V-34, V-71. KAC truck: V-201S or V-202S, V-41, P-4, V-44, V-72. Type IV in: V-74, V-51, P-3, V-104F; out: V-104S, P-3, V-53, V-73, always on P-3 (low shear) with V-45 closed. P-1 may replace P-2 through V-21/V-31/V-32.
   - The work **agrees**
8. A checked workable week: Mon blend 0630-1013 (18,600, T-101), cars 1015-1516; Tue T01 and T02 0600, T03 1200, T04 1300; Wed T05 and T06 0600, T1C car 0800-0914, flush 0934-1019, KAC cars 1049-1403, blend 15,000 from T-102 alongside; Thu T07 0600, T08 0700, T09 1000, T10 1200; Fri T11 0600, blend 0700-1027, KAC car 0800-0929, T12 1030, T13 1200. Never more than two transfers at once, one only during Tue 0800-1000, Thu 0700-1100 and Fri 1500-1700. Lane 2 is taken Tue 0800-1000; Lane 1 is closed Thu 1300-1530.
   - The work **differs, and the work is right**: Different start times and tank order, but every window, crew limit, release and lane closure is still met.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
