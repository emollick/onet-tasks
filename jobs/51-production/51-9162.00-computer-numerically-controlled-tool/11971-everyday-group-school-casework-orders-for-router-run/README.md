# Group school casework orders for router run

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11971

> **O\*NET task:** Sort shop orders into groups to maximize materials utilization and minimize machine setup time.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Sort 22 open casework shop orders into board and tooling groups, nest them on the fewest sheets, and schedule the router around two truck pickups. |
|:---|:---|
| Employer (invented) | Skyline Ridge Casework, Inc., Rapid City, SD |
| To hand over | Excel run schedule with sheet list and board tab, plus PDF nest maps |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; DeepSeek V4.1 Flash: 25 minutes; Muse Ember: 30 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Clark, Bearlodge School Interiors, Spearfish  
> **To:** Raul Hudson, raul.hudson@skylineridgecasework.com  
> **Date:** Wednesday, July 15, 2026  
> **Subject:** BSI release 26-07: grouping the school orders + how much board?
>
> Hi Raul,
>
> Hope you're staying cool! I'm hiding in the office until the installers find me.
>
> So, the school orders. Brenda has all 23 lines entered and sent me her list, plus what's on your racks with our name on it. Dmitri says you have Router 2 for us Tuesday and Wednesday. His note and your nesting standard are in the folder too.
>
> Last release ran pretty much order by order. I paid for an awful lot of changeovers, and half my maple went out the door as skinny drops. This time could you group everything across all three schools however makes sense, so we open as few sheets and change over as little as we can? I don't care whose parts share a sheet as long as each truck has its stuff on it.
>
> Oh, the Battle Creek music room is off for now (they're moving a wall, don't ask). Leave it out completely. Brenda has it on hold.
>
> What I need back by Friday noon:
>
> 1. The run schedule in Excel: the groups in running order with their orders, sheets, changeovers and times, then a sheet-by-sheet list of what's cut from each one. Please put a board tab in there with what you'll pull and what I'm short, by board.
> 2. The nest maps as a PDF. Dmitri says he'll run straight off those.
>
> Give me the real short count, no padding. I'll add my own spare when I order, and it'll be on your dock Monday.
>
> Thank you!! And tell Brenda the rhubarb bars were a hit.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BSI\_board\_on\_hand\_071426.csv](inputs/BSI_board_on_hand_071426.csv) · CSV table, 1 KB
- [BSI\_release\_26-07\_shop\_orders.xlsx](inputs/BSI_release_26-07_shop_orders.xlsx) · Excel workbook, 15 KB
- [Router2\_nesting\_changeover\_std\_PG-14F.pdf](inputs/Router2_nesting_changeover_std_PG-14F.pdf) · PDF, 50 KB
- [Router2\_week\_of\_0720.txt](inputs/Router2_week_of_0720.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BSI\_26-07\_Router2\_nest\_maps.pdf](output/BSI_26-07_Router2_nest_maps.pdf) · PDF, 132 KB
- [BSI\_26-07\_Router2\_run\_schedule.xlsx](output/BSI_26-07_Router2_run_schedule.xlsx) · Excel workbook, 70 KB

BSI\_26-07\_Router2\_nest\_maps.pdf (the first 4 of 67 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BSI_26-07_Router2_nest_maps.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BSI_26-07_Router2_nest_maps.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="BSI_26-07_Router2_nest_maps.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="BSI_26-07_Router2_nest_maps.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Janice,
>
> The run schedule and nest maps are done. You're short 4 sheets, with no padding:
>
> | Board | Needed | Usable on rack | **Short** |
> |---|---|---|---|
> | 3/4 Hardrock Maple (MPL34), 49 x 97 | 11 | 9 | **2** |
> | 1/4 white (WM14), 49 x 97 | 16 | 14 | **2** |
>
> They need to be on the dock Monday 7/20 before 3:00. Every other board is covered.
>
> **When you order spares:** maple, 1/4 white and the 1 in. Pewter Gray all get used to the last sheet. The gray isn't short, but it takes all 3 full sheets plus the 61 x 88 offcut, so one bad sheet would stop the tops. I left out the 3 wet-corner sheets of 3/4 white and you still have enough.
>
> **How it runs**
> - All the open orders from the three schools are pooled into 6 groups. Each board goes on the machine once.
> - That comes to 66 sheets (65 full plus the gray offcut) and 84 minutes of changeover, 544.5 minutes in all.
> - Tuesday runs sheets 1 to 58, done about 1:56 pm. Wednesday runs 59 to 66, done about 8:13 am.
> - Truck 1's last part is off about 1:24 pm Tuesday, ahead of the 2:15 cutoff. That includes the Battle Creek library cubbies.
> - If Tuesday runs late, the last 8 sheets are truck 2 only and can finish Wednesday with no extra changeover.
> - The new board is used only for truck 2 parts.
>
> **Drops:** about 87% of the maple ends up in parts, and two usable pieces go back on the rack (22 x 49 and 16-1/2 x 36-3/4). The 1/4 white still leaves eight strips about 13 in. wide, because most of the cabinet backs are 35 in. wide. All the drops are listed on the schedule.
>
> **Please check before Tuesday:** the CU-60 cubby shelves (4401-04, 10 pieces) are entered at 11.125 in. By my math the openings are 11.1 in., so five across comes out 1/8 in. too long. I nested them as entered. If you want them trimmed, the sheet count doesn't change, but Dmitri needs the new size before sheet 22, Tuesday about 9:10 am.
>
> The music room (26-4415) is left out completely. I haven't passed the rhubarb bar message to Brenda, so that one's still yours to deliver.
>
> Files are in output/:
> - BSI_26-07_Router2_run_schedule.xlsx
> - BSI_26-07_Router2_nest_maps.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 561 ordered parts are there at the right size, spacing and grain. Truck deadlines are met and the board shortage is clear. A few small parts near an edge still keep the required margin.
- **Nothing** (counts). Every part is on a map once, at the right size, spacing and grain. Board counts, times and truck deadlines hold up. Three small drawer fronts near a sheet edge are only a preference and cost nothing.
- **Nothing**. Every ordered part is nested once, spacing and grain are right, both trucks are met, and the short count is sound. Three small drawer fronts near a sheet edge are within the margin and can be cut as drawn.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On maple sheets 9, 10 and 11, a small drawer front sits right at the edge margin although there is open room to move it inward. The shop standard says to keep small parts in from the edge where possible. Sheet count and part sizes are unaffected. *(layout or craft)*

The verdict: The schedule and cutting maps are ready to run: all 561 parts fit on 66 sheets, changeovers total 84 minutes, both trucks are met, and the board shortage is right. The only flaw is a few small parts placed closer to the sheet edge than necessary.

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
| What it does best | All 561 open parts are nested correctly on 66 sheets in six board groups, with an exact short count of two maple and two quarter-inch white. | All 561 parts are nested correctly on 66 sheets with only six setups, giving a clear, unpadded shortage of two maple and two thin white sheets. | All 561 parts are nested within the shop's spacing, trim and grain rules, with an exact short count of two maple and two quarter-inch white sheets. |
| What holds it back | A few small maple drawer fronts sit at the sheet's edge margin although there was room to move them inward. | A few small maple drawer fronts sit at the sheet edge where there was room to move them inward, against the shop's preference. | A few small maple drawer fronts sit at the sheet's edge margin when there was open room to move them inward. |
| Why this grade | Every part is accounted for, spacing and grain rules hold, both trucks are met, and the board shortage is exact. The operator can run from the maps, and the only slip is harmless. | My check of every part position found no wrong counts, sizes, spacing or grain. It meets both truck deadlines, avoids the rejected board, uses the right offcut and adds a fallback if Tuesday runs late. | Every part is cut once, the held order is left out, both trucks are met and the board shortage is exact. The operator can run from the maps, and the only slip is harmless part placement. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every ordered part is on a map, correctly sized and spaced, and the shortage count and truck times hold. A few small drawer fronts sit at the permitted edge line, which is a preference and not a barrier to cutting.
- **Nothing** (counts). Every ordered part is nested once at the right size, inside the trim and spacing rules, and the shortage, times and trucks check out. The few small fronts near the edge follow a "where possible" preference and can be cut as drawn.
- **Nothing**. Every ordered part is nested once at the right size, spacing and grain, and the shortages, times and truck deadlines hold up. A few small parts sit at the permitted edge margin, which the shop can still cut.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On maple sheets 9, 10 and 11, small drawer fronts sit right on the bottom trim line although there is open room above. The shop standard says to keep parts this small in from the edge where possible; they could simply move up, with no extra sheet. *(layout or craft)*

The verdict: The schedule and cutting maps are sound: all 561 parts fit on 66 sheets, the 4-sheet shortage is right, changeovers are minimal and both trucks are met. The only flaw is a few small maple fronts placed closer to the sheet edge than necessary.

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
| What it does best | It pools all three schools into six board groups with minimal changeovers, an exact four-sheet shortage, and maps the operator can run from. | All 561 parts are nested within the shop's spacing, trim and grain rules, giving a correct, unpadded shortage of four sheets. | Every open part is nested correctly on 66 sheets with each board loaded once, giving an exact, trustworthy shortage of four sheets. |
| What holds it back | A few small maple drawer fronts sit on the bottom trim line when there was open room to move them inward. | A few small maple drawer fronts sit on the sheet's edge trim line when there was room to move them inward. | A few small maple drawer fronts sit on the bottom trim line when there was room to move them inward. |
| Why this grade | Counts, times and truck deadlines hold up, the on-hold job is left out, and every sheet has a clear map. It also catches a shelf-size error in the order. The only slip is harmless. | Counts, timings and cutting maps hold up, each board is loaded once, and both trucks are met. It also catches a likely shelf-size error in the customer's order. The one slip is harmless. | Part counts, spacing, grain, truck deadlines and board shortages all check out. The maps are ready to run, and the message flags a likely shelf size error. The only slip is minor part placement. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Part count: all 561 open parts on 22 orders are nested once; the held music room (26-4415) is absent; sizes, boards and truck flags match the shop orders.
- Geometry of all 66 maps: 1/2 in. trim, 1/2 or 3/8 in. spacing by package, no overlaps, all maple parts run with the grain. No violations.
- PDF map text and drawn outlines match the Part Positions and Cut List tabs on every sheet.
- Sheet counts: area limits back up the blue, maple and birch counts, and gray needs the 3 full sheets plus the offcut. An independent packing search on 1/4 white also came out at 16, so the short of 2 maple and 2 white holds.
- Changeovers rebuilt from PG-14: 4+4+4+30+12+30 = 84 min; cut time 460.5; total 544.5. All correct.
- Clock times including lunch: Tuesday ends 1:56 pm and Wednesday ends 8:13 am. Last truck 1 part is sheet 50 at 1:24 pm, before the 2:15 cutoff. Correct.
- Drops of 12 x 36 in. or bigger: recomputed the open rectangles on every sheet. The list is complete and the sizes are right.
- Board tab: formulas, tag pulls, rejected sheets left out and offcut use all check.
- Message claims: 87% maple yield, eight 13 in. strips, the cubby shelf 1/8 in. overrun and first use on sheet 22 are all true.
- Looked at all the map pages: readable, with nothing overlapping.

Inspector 2:

- Cut list against shop orders: all 114 open part lines and 561 parts match on size, board, grain, SO, school, room and truck. SO 26-4415 is fully excluded.
- Nest geometry from Part Positions: no overlaps on any of the 66 sheets. The 1/2 in. trim, the 1/2 in. and 3/8 in. spacing and the sheet limits all hold, including the 61 x 88 offcut. No maple part is turned.
- PDF maps against Part Positions: part counts, X/Y labels and sort-to-cart lists match on all 66 maps. The map pages I viewed were readable and had the 0,0 corner, board code and sheet size.
- Sheet counts by area with spacing: BLU34 needs at least 7, MPL34 11 even with the offcut, and BB12 4. GRY100 needs 3 full sheets plus the offcut. WM34 needs at least 24 full sheets.
- WM14 at 16 sheets: several optimiser runs found no 15-sheet nest. This is strong evidence but not a proof.
- Changeovers recalculated to PG-14: 4+4+4+30+12+30 = 84 min. Cutting is 460.5 min and the total is 544.5 min.
- Clock times with lunch: Tuesday ends 1:56:30 pm, truck 1's last part is off at 1:24:30 pm, and Wednesday ends 8:13 am. All are correct.
- Board tab: usable stock, REJECT sheets left out, pulls by tag, and shorts of 2 MPL34 and 2 WM14 all tie to the on-hand list.
- Drops: I worked out every empty rectangle of 12 x 36 in. or more on each sheet. The drops list is complete and its sizes are right.
- Message claims: 87% maple yield, eight WM14 strips, new board used only for truck 2, and the CU-60 shelf being 1/8 in. too long over five openings all check out.
- Small parts under 144 sq in. against the edge rule in PG-14 section 2: some sit on the trim line where there is open room to move them in.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. All 561 parts, short-board counts, truck deadlines, and layouts check out. Three maple sheets leave a small drawer front at the edge despite open room, a minor preference slip that will not affect cutting or board counts.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 25 minutes**. The schedule, board count, run times and all 561 parts check out; only the small maple drawer fronts at the bottom edge of sheets 9–11 need moving up and reissuing.
  - Move the small maple drawer fronts on sheets 9–11 up off the bottom trim line, then update those three nest maps and the matching Position rows. (25 minutes)
- **Muse Ember (Meta): 30 minutes**. Work is otherwise complete and correct — only the three maple nests breach small-part rule and Dmitri runs straight off maps, so those positions must be corrected before Tuesday, with no change to sheet count, board or times.
  - Move the small maple drawer fronts on sheets 9, 10 and 11 up off bottom trim line in both nest map PDF and Excel Part Positions, keeping spacing/trim and rechecking. (30 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 22 open shop orders, 561 parts. SO 26-4415 (Battle Creek music room, on hold) is left out. Parts by board: WM34 237, MPL34 106, BLU34 44, WM14 63, BB12 100, GRY100 11.
   - The work **agrees**
2. Fewest sheets, nesting across all orders with 1/2 in. trim, 1/2 in. spacing (3/8 in. on Package B) and maple grain held: WM34 24, MPL34 11, BLU34 7, WM14 16, BB12 4, GRY100 3 full plus the 61 x 88 offcut. That is 66 loads. WM34, MPL34, BLU34 and BB12 match the area lower bound rounded up (23.03, 10.28, 6.08, 3.09). WM14 16 is the best found (area bound 13.3). One sheet more on WM34 or WM14 is still a reasonable nest. Nested order by order, the same parts take about 96 sheets.
   - The work **agrees**
3. The gray offcut OC-2217 (61 x 88) takes three 60 in. tops (two 29-1/2 wide and one 24-1/2 wide, 84-1/2 in. with gaps). This keeps full gray sheets to the 3 on hand; without it 4 are needed. The maple offcut (24 x 49) cannot save a sheet, so it stays on the rack. The white offcut (25 x 97) is not needed at 24 sheets.
   - The work **agrees**
4. Board short: MPL34 2 sheets (need 11, have 9) and WM14 2 sheets (need 16, have 14; 3 short if nested on 17). Nothing else is short: WM34 has 29 good sheets (8 + 21, the 3 rejects not counted), BLU34 8, BB12 9, GRY100 3 plus offcut.
   - The work **agrees**
5. Running order: the three 3/4 in. boards first on Package A (any order among them), then WM14 and BB12 on Package B, then GRY100 on Package C. Each board is run once.
   - The work **agrees**
6. Least changeover is 84 minutes: 6 board changes x 4 = 24, 3 thickness changes x 8 = 24, 2 package changes x 18 = 36, starting from Package A at 3/4. Taking the orders one by one in SO order costs about 830 minutes.
   - The work **agrees**
7. Run time is 460.5 minutes (180 + 88 + 52.5 + 64 + 32 + 44), so the total with changeovers is 544.5 minutes against 900 available over the two shifts.
   - The work **agrees**
8. Truck 1 (the six Sheridan Lake orders plus SO 26-4411) needs WM34, MPL34, BLU34 and WM14 off the router by 2:15 pm Tuesday 7/21. Those four groups finish at 426.5 of 450 minutes, about 1:52 pm. BB12 and GRY100 carry only Truck 2 parts; left to Wednesday 7/22 they take 118 minutes and finish about 8:13 am. Running gray before 1/4 in. white would push the complete WM14 group past Tuesday's cutoff.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
