# Decide make or buy on twelve cart parts

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Cost Estimators](../README.md) › everyday assignment for O\*NET task 86

> **O\*NET task:** Review material and labor requirements to decide whether it is more cost-effective to produce or purchase components.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare in-house cost with vendor quotes for twelve food cart parts, choose make or buy for each, and fit the work to limited welding hours. |
|:---|:---|
| Employer (invented) | Kedzie Cart Works, Inc., Chicago, IL |
| To hand over | Excel workbook with a one-page front sheet, cost backup and purchase list |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Raymond Olson <rolson@kedziecartworks.com>  
> **To:** Emma Contreras <econtreras@kedziecartworks.com>  
> **Cc:** Luz Weber <lweber@kedziecartworks.com>  
> **Date:** Wednesday, November 18, 2026, 8:20 AM  
> **Subject:** Make or buy on the 48s, winter run
>
> Morning Emma,
>
> We're building 60 of the KC-48 vendor carts this winter, so it's time for the make/buy on the usual twelve parts. Luz got fresh quotes on all of them and Duane sent over his shop load and a few notes. It's all attached, along with the routings and our 2027 rates.
>
> What I need is one Excel workbook with a call on every part, make it here or buy it. For each one show what it costs us to make, what it costs to buy with everything in, and the difference, per piece and for the run. Keep the backup behind it with live formulas so I can change a price or an hour and see what moves.
>
> Watch the welding. I don't want a list Duane can't build, so if it doesn't fit, sort that out in the calls and show me how you got there.
>
> For anything we buy, Luz needs the vendor, the quantity to order, the price and the latest date the PO can go out. She's planning to cut POs on Tuesday the 24th.
>
> Put a front sheet on it that prints on one page. I'm taking that to Glenda on Monday and she'll want to see the calls, the total for the 60 carts, what's different from last winter and a line or so on why for each part. She owns the place and doesn't read routings, so keep it plain.
>
> Friday end of day is fine. No need for a separate write-up.
>
> Thanks,  
> Ray
>
> Attachments:
> - KC-48_parts_and_routings.xlsx
> - Estimating_rates_2027.xlsx
> - Shop_load_Jan-Feb_2027.xlsx
> - Fox_email_shop_notes.eml
> - Quote_Pulaski_Laser_Q26-1187.pdf
> - Quote_Lakeshore_Drawn_30518.pdf
> - Quote_Calumet_Tubular_CT-4471.pdf
> - Quote_Prairie_State_Screw_8826.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Estimating\_rates\_2027.xlsx](inputs/Estimating_rates_2027.xlsx) · Excel workbook, 11 KB
- [Fox\_email\_shop\_notes.eml](inputs/Fox_email_shop_notes.eml) · email, 1 KB
- [KC-48\_parts\_and\_routings.xlsx](inputs/KC-48_parts_and_routings.xlsx) · Excel workbook, 13 KB
- [Quote\_Calumet\_Tubular\_CT-4471.pdf](inputs/Quote_Calumet_Tubular_CT-4471.pdf) · PDF, 3 KB
- [Quote\_Lakeshore\_Drawn\_30518.pdf](inputs/Quote_Lakeshore_Drawn_30518.pdf) · PDF, 3 KB
- [Quote\_Prairie\_State\_Screw\_8826.pdf](inputs/Quote_Prairie_State_Screw_8826.pdf) · PDF, 3 KB
- [Quote\_Pulaski\_Laser\_Q26-1187.pdf](inputs/Quote_Pulaski_Laser_Q26-1187.pdf) · PDF, 3 KB
- [Shop\_load\_Jan-Feb\_2027.xlsx](inputs/Shop_load_Jan-Feb_2027.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KC-48\_make\_or\_buy\_winter\_run.xlsx](output/KC-48_make_or_buy_winter_run.xlsx) · Excel workbook, 121 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ray,
>
> The make/buy workbook for the 48s is done. We make five parts and buy seven. The total for the twelve parts on 60 carts is **\$55,981**, or \$933 a cart.
>
> - **Make:** side panels, counter tops, tank drawers, umbrella sockets, burner boxes.
> - **Buy:** access doors, water pans, hand sinks, chassis frames, axles, push handles, hub spacers.
> - **Different from last winter:** doors, frames and handles go from make to buy. Burner boxes go from buy to make. Last winter's calls would cost \$1,901 more at today's prices, and Duane couldn't weld them.
>
> **Welding:** Making everything that's cheaper to make takes 193 hours. Duane has 130 open, or 170 with every Saturday. Buying the frames is the cheapest way to fit. It costs \$599 more than making them, brings welding down to 95 hours and needs no Saturdays. The other stations fit too.
>
> **Things to know before Monday:**
> - **Rent and salaries are left out.** I compared on material, labor and variable burden only, because fixed burden gets paid either way. At the full shop rate, the side panels, tops, drawers, burner boxes and frames would all look cheaper to buy. For pricing the cart, use the full-rate total on the "Make vs buy" tab, \$60,752.
> - **Frames are the date to watch.** That PO can't go later than December 7. If it goes out on the 24th, the frames arrive January 12 and we need them January 25. Luz should ask Calumet about a holiday shutdown, since the quote doesn't mention one.
> - **Doors come without hinges or latches.** We need 60 of each on hand. Their cost and the time to fit them are in the buy number.
> - **Handles:** the \$780 bend die is what tips these to buy, so Duane shouldn't order it.
> - **Closest call:** hub spacers, by \$85, and only if we order 250. We need 228.
>
> I used Duane's 1.0 hour for welding the tops, not the routing's 0.80. The latest PO dates count calendar weeks and have no cushion in them.
>
> The front sheet prints on one page for Glenda, and Luz's list is the second tab: seven lines, four vendors, \$28,607. Change any blue number and the calls, front sheet and PO list all update. You can also force a call on the "Make vs buy" tab. The "Notes" tab is typed text and won't update.
>
> The file is `output/KC-48_make_or_buy_winter_run.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The costs I checked against the quotes, rates and routings are right, the welding fits, and the front sheet is plain. The door date is covered by the November 24 order, and the wording slips only appear if inputs change.
- **Nothing** (counts). The calls, costs, welding fit and order details match the quotes and shop figures. The front sheet is correct and fits one page. The door date is explained in the notes, and the planned November 24 order avoids it.
- **Nothing**. The calls, costs, welding fit and order details agree with the quotes, rates and shop notes. The stale wording appears only if inputs change, and the tight door date doesn't matter with orders going out November 24.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Some front-sheet reasons turn false or show an error when inputs are changed, such as calling the dearer route cheaper or saying frame welding cannot fit when it can. They should follow the new numbers. All are correct as issued. *(does not work)*
2. The latest order date for the access doors, January 18, brings bare doors in on February 15, the day finished ones are needed. It should be a day or two earlier to allow about nine hours of hinge and latch fitting. The planned November 24 order avoids this. *(fact or figure)*

The verdict: The make-or-buy calls, costs, welding fit, \$55,981 total and purchase list are all correct, with a plain one-page front sheet. The flaws are small: some written reasons go wrong when inputs are changed, and the door order deadline is slightly too late.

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
| What it does best | It leaves out fixed overhead, then tests every make/buy mix against the welding hours and correctly lands on buying the chassis frames. | It gets all twelve calls right, leaves out fixed overhead, and proves that buying the frames is the cheapest way to fit the welding. | It gets all twelve calls right and shows plainly why buying the chassis frames is the cheapest way to fit the welding. |
| What holds it back | Some plain-English reasons on the front sheet turn wrong or show errors when inputs are changed, though all are right as issued. | Some front-sheet reasons can turn false when inputs change, and the access door order deadline leaves no time to fit hinges and latches. | Some front-sheet reasons can turn false when inputs change, and the latest door order date leaves no time for fitting hinges. |
| Why this grade | All twelve calls and the \$55,981 total hold up, the welding fits without Saturdays, and the owner gets a plain one-page summary. Many estimators would slip on overhead, order minimums or welding. The remaining flaws are minor. | Every call, cost and order is right as issued, and the welding plan is shown to be buildable and cheapest. The one-page front sheet is plain enough for the owner. The remaining slips do no harm in practice. | The costs leave out rent-type overhead, as they should, and catch the traps in the quotes and shop notes. The plan fits the welders, and the owner's page is plain. The remaining slips do not affect the planned orders. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The costs match the quotes, rates and shop hours, the plan fits the welding time, and the front sheet is plain. The door date is slightly late, but a note says so and orders go out eight weeks earlier.
- **Nothing** (counts). I recalculated the costs, welding hours and cheapest workable mix, and they all match. The door order date is slightly late, but orders go out November 24, eight weeks earlier, so nothing changes.
- **Nothing**. The calls, costs and welding plan hold up, and the workbook updates when inputs change. The door deadline is slightly late, but orders go out eight weeks earlier, so nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The purchase list gives January 18 as the last day to order doors. They would then arrive February 15, the day finished doors are needed, leaving no time for about 9 hours of fitting hinges and latches. The date should be slightly earlier. *(reasoning or advice)*
2. Explanations on the Welding tab do not keep up when inputs change. If more welding time opens up and the workbook switches frames to "make", the text still says frames are the part to give up. It is correct as delivered. *(does not work)*

The verdict: The make-or-buy calls, costs, welding plan and \$55,981 total are all correct, and the front sheet is plain and fits one page. Only two small slips: the last order date for doors leaves no fitting time, and some welding notes go stale when inputs change.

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
| What it does best | It gets all twelve calls right on costs that actually change, and proves buying the frames is the cheapest way to fit the welding. | It leaves fixed overhead out of the comparison and shows, with tested alternatives, why buying the frames is the cheapest way to fit the welding. | It leaves out fixed overhead correctly, then proves buying the frames is the cheapest way to fit the welding, with live formulas behind it. |
| What holds it back | The last order date for doors leaves no time to fit hinges and latches, and some Welding tab explanations do not update with changed inputs. | The latest order date for doors leaves no time to fit hinges and latches, and some Welding tab explanations do not update with inputs. | The last order date for doors leaves no time to fit hinges and latches, and some Welding tab text does not update. |
| Why this grade | Every make-or-buy call and total holds up, the welding limit is properly solved, and the owner's page is plain. Changing an input re-sorts everything. The two slips found would not affect orders placed November 24. | Every call is right, the costs hold up, and the welding limit is solved and explained. The owner's page is plain and the purchasing list is ready to use. The slips found would not affect this run. | Every call and total holds up, the welding problem is solved at the lowest cost, and the owner's page and purchase list are ready to use. The slips are harmless because orders go out November 24. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt make cost, buy cost, best price break, weld hours and latest PO date for all 12 parts from inputs/ in separate code: every figure matches the workbook.
- Run total \$55,981, \$933 a cart, last winter's calls at \$57,882, full-rate total \$60,752 and PO total \$28,606.50 all reproduce.
- Welding: 193.4 hours for every cheaper-to-make part, against 130 open plus 40 Saturday hours. Buying the frames brings it to 95.4 and is the cheapest of the 512 combinations.
- All seven work centres fit their open hours with the final calls.
- Quote data checked against the four PDFs (breaks, minimums, freight, one-time charges, lead times, firm-through dates): all correct.
- Ground rules checked (3% scrap, 3% receiving, tooling charged in full, whole buy charged to the run, overtime premium): applied correctly.
- Duane's notes checked (1.0 hour top weld, 0.35 hour polish, \$780 die, 40 hour Saturday cap): all used.
- Split-frames note tested at 10 and 20 made here: both cost more than buying all 60, as the note says.
- Recalculated about 20 what-if cases in LibreOffice (prices, hours, cart count, forced calls, PO date): calls, totals, front sheet and PO list moved correctly, apart from one text line on the Welding tab, and an error when a part needs zero pieces.
- Front sheet prints on one landscape page with nothing clipped. Make vs buy and Welding pages are readable.

Inspector 2:

- Rebuilt make cost for all 12 parts from the routings, material and rates (3% scrap, one setup per part, top welding at 1.0 hr, \$780 die on the handles): every run total matches the workbook to the cent.
- Rebuilt buy cost from the four PDF quotes (price breaks, minimums, 3% receiving, freight, programming and fixture charges, door hinge/latch and labor, top polish): all 12 match, including 75 sinks and 250 spacers.
- Ran all 4,096 make/buy combinations against 130 open and 40 Saturday weld hours: the cheapest that fits is \$55,980.82 at 95.4 hours, the same five parts made as submitted.
- Checked weld loads: 193.4 hr for the part-by-part list, 203.85 hr for last winter's calls, 95.4 hr final. Punch, brake, finishing, saw, machining and assembly hours also fit.
- Checked last winter's calls at today's prices (\$57,881.81, \$1,901 more) and the full-rate total (\$60,752): both correct.
- Checked PO vendors, quote numbers, contacts, quantities, prices and one-time charges against the PDFs: all correct, and the total is \$28,606.50.
- Checked latest PO dates as need date less lead time, capped by price expiry: Dec 7, Dec 21, Jan 11 and Jan 18 are right.
- Checked the claims in the notes and message (frame split does not pay, \$194 handle saving without the die, \$19 discount, spacers cheaper to make at 228): all hold.
- Changed inputs and recalculated in LibreOffice (forced frames, zero tooling, 40 and 100 carts, higher frame price, more Saturday hours, top hours, PO date): calls, front sheet and PO list updated with no formula errors.
- Viewed the main page images and converted the workbook to PDF: the front sheet prints on one page and is readable, with no ### cells.
- Checked the brief's requests (call on every part, per-piece and run costs and differences, live backup, welding fit, PO list, front sheet with changes and reasons): all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Final calls. MAKE: 48-110 side panel, 48-130 counter top, 48-160 LP tank drawer, 48-185 umbrella socket, 48-210 burner box. BUY: 48-120 door, 48-140 water pan, 48-150 hand sink, 48-170 chassis frame, 48-180 axle, 48-190 push handle, 48-195 hub spacer. Found by testing all 4,096 combinations against the weld limit.
   - The work **agrees**
2. Cost to make vs buy for the run, using labor, fringe and variable burden and leaving out fixed burden, which does not change with the choice: 48-110 \$5,286 vs \$5,845; 48-120 \$5,567 vs \$4,092; 48-130 \$11,712 vs \$13,444; 48-140 \$13,201 vs \$5,469; 48-150 \$5,023 vs \$2,690; 48-160 \$5,421 vs \$5,817; 48-170 \$12,520 vs \$13,119; 48-180 \$1,331 vs \$1,126; 48-185 \$1,139 vs \$1,635; 48-190 \$3,892 vs \$3,306; 48-195 \$972 vs \$887; 48-210 \$1,735 vs \$2,174. Small rounding differences are fine.
   - The work **agrees**
3. Welding: on cost alone six parts would be made (the five above plus the chassis frame), needing 193.4 weld hours against 130 open, 63.4 short. Saturday overtime is capped at 40 hours, so it cannot close the gap. Buying the frame costs \$599 more than making it but frees 98 hours, leaving 95.4 hours needed and no overtime. The cheapest workable plan that still makes the frame costs about \$56,858, or \$878 more.
   - The work **agrees**
4. Total for the 60 carts with the final calls is about \$55,981, or about \$933 per cart.
   - The work **agrees**
5. Comparing at the full shop rate would wrongly turn 48-110, 48-130, 48-160 and 48-210 into buys, and would show the frame as cheaper to buy (\$247.06 vs \$218.65 each) for the wrong reason.
   - The work **agrees**
6. Changes from last winter: door 48-120, frame 48-170 and push handle 48-190 go from make to buy; burner box 48-210 goes from buy to make. The other eight stay the same.
   - The work **agrees**
7. Scope and quantity items: door purchase adds hinge, latch and 0.15 hr assembly; bought counter tops add 0.35 hr polish; counter top weld is 1.0 hr per Duane, not 0.80; making the handle carries \$780 of tooling; hand sink minimum is 75 for 60 needed; hub spacers are cheaper as 250 at \$3.35 (\$837.50) than 228 at \$4.60 (\$1,048.80); umbrella socket net is 46 after 14 on hand.
   - The work **agrees**
8. Purchase list (need date less lead time): frame 60 at \$205.00, Calumet, by 12/7/2026, plus \$450 fixture; water pan 120 at \$42.75 and sink 75 at \$33.40, Lakeshore, by 12/21/2026; axle 60 at \$17.60 and spacer 250 at \$3.35, Prairie State, by 12/21/2026; handle 60 at \$53.50, Calumet, by 1/11/2027; door 60 at \$44.60, Pulaski, by 1/18/2027, plus \$85 programming. All fall after the November 24 PO date and inside the quotes' firm dates.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
