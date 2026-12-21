# Route next week's dealer orders at lowest freight

[All jobs](../../../README.md) › [Office support](../../README.md) › [Shipping, Receiving, and Inventory Clerks](../README.md) › everyday assignment for O\*NET task 20279

> **O\*NET task:** Determine shipping methods, routes, or rates for materials to be shipped.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the method, carrier, load, stop order, dates and freight cost for a week of 33 livestock-equipment orders, and lay out the flatbed loads. |
|:---|:---|
| Employer (invented) | Burnt River Livestock Equipment Co., Baker City, OR |
| To hand over | Excel workbook with routing and load tabs |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Moreno, Traffic Manager <hmoreno@burntriverequip.com>  
> **To:** Kai Hollis, Shipping <khollis@burntriverequip.com>  
> **Date:** Friday, June 12, 2026, 9:48 a.m.  
> **Subject:** Routing for next week, need it today
>
> Kai,
>
> In the budget thing till noon and then on with the Boise people, so sorry, this is quick. I need next week routed. 33 orders, all of it ships the week of the 15th.
>
> Usual rules: cheapest for the whole week, everything there by its date, and nothing sent to somebody who can't get it off the trailer. Ruben has Truck 7 Tuesday through Friday. It's in for brakes Monday. He needs to be home Friday night.
>
> Send me one Excel workbook, two tabs:
>
> 1. Routing. One line per order, all 33: how it goes, carrier, load number if it's on a flatbed, ship date, date it gets there, weight, freight \$. Total at the bottom. Kavita is adding freight to the PPA invoices off this and telling dealers their dates, so no blanks.
> 2. Loads. Each flatbed load, ours or contract: when it leaves, stops in order with the orders and what's coming off at each, miles, weight, deck feet, cost. Omar is staging from this Monday so it has to print clean.
>
> If there's something odd about an order the dock should know, put it in a notes column. I don't need a write-up.
>
> Ann's flatbed rates and Chidi's ready dates are both from this morning. Chidi's dates beat the export. LTL and parcel files have next week's fuel in them already.
>
> Need it by 4 so I can look before I go.
>
> Thanks,  
> Heather
>
> Attached: open_orders_wk_0615.xlsx, item_ship_data_r14.xlsx, TR-02_routing_guide.docx, ltl_rates_2026.xlsx, parcel_ground_2026.xlsx, flatbed_quote_0612.eml, ready_dates_0612.eml, mileage_chart.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TR-02\_routing\_guide.docx](inputs/TR-02_routing_guide.docx) · Word document, 38 KB
- [flatbed\_quote\_0612.eml](inputs/flatbed_quote_0612.eml) · email, 1 KB
- [item\_ship\_data\_r14.xlsx](inputs/item_ship_data_r14.xlsx) · Excel workbook, 8 KB
- [ltl\_rates\_2026.xlsx](inputs/ltl_rates_2026.xlsx) · Excel workbook, 16 KB
- [mileage\_chart.xlsx](inputs/mileage_chart.xlsx) · Excel workbook, 8 KB
- [open\_orders\_wk\_0615.xlsx](inputs/open_orders_wk_0615.xlsx) · Excel workbook, 12 KB
- [parcel\_ground\_2026.xlsx](inputs/parcel_ground_2026.xlsx) · Excel workbook, 16 KB
- [ready\_dates\_0612.eml](inputs/ready_dates_0612.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Routing\_wk\_0615.xlsx](output/Routing_wk_0615.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> Next week is routed in the attached workbook. All 33 orders get there by their dates, for \$13,492.06 total freight. \$7,993.62 of that is PPA for Kavita to bill. The Loads tab prints one load to a page for Omar.
>
> | Load | Truck | Leaves | Stops | Cost |
> |---|---|---|---|---|
> | 0616A | Truck 7 | Tue | La Grande, Pendleton, Hermiston, Moses Lake, Walla Walla | \$1,624.35 |
> | 0617A | Truck 7 | Wed | Burns, Redmond, Prineville, John Day | \$1,639.20 |
> | 0617B | High Lonesome | Wed | Idaho Falls, Dillon, Bozeman, Billings | \$2,787.70 |
> | 0618A | Truck 7 | Thu, home Fri | Ontario, Caldwell, Mountain Home, Twin Falls, Jerome | \$1,883.40 |
>
> The other 14 orders go LTL or parcel, plus the one collect and the one will call.
>
> **Needs you**
> 1. **Is Truck 7 back from brakes Monday afternoon?** Tuesday's load counts on it. If not, every order still makes its date for \$276.36 more:
>    - 0616A's stops move to Wednesday.
>    - The Idaho run goes Thursday as a day trip, with Twin Falls on WMF instead.
>    - 0617A's stops move to Friday.
> 2. **Ann's Wednesday truck isn't booked yet.** Thursday costs the same and still makes the dates. I picked Wednesday so nothing delivers on Juneteenth.
>
> **Watch**
> - **Evening loading:** Ruben is out all day Tuesday and Wednesday, so the Wednesday and Thursday Truck 7 loads go on when he gets back. Omar may need someone to stay late.
> - **Tight days:** Tuesday has about 20 minutes to spare on Ruben's 14 hours, and Wednesday about 35. The chart miles only go to Burns, and Harney Sage's gate may be farther out. I'd check that distance before Wednesday.
> - **Lewistown (61419):** It has to make WMF's 3:00 pickup Monday to be there Thursday. CNF is cheaper but gets there Friday.
>
> **For Kavita:** The two Logan orders (61410 and 61430) ship together for \$937.15. The guide doesn't say how to split LTL, so I split it by what each order rates. The Twin Falls parts order (61425) is \$0 because it rides with 61409.
>
> Kai
>
> Attached: output/Routing_wk_0615.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 33 orders are routed, on time, to places that can unload them. The charges and load totals I rechecked match the rate files, driver hours fit the limits, and the load sheets print cleanly, one per page.
- **Nothing** (counts). All 33 orders are routed, on time and to places that can unload them. I recalculated the freight charges and searched for a cheaper week; none exists. The load sheets print clean for the dock.
- **Nothing**. All 33 orders are routed, on time, to places that can unload them. The freight charges, miles, driver hours and deck space I rechecked all agree with the rate files and rules, and the load sheets print cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 33 orders are routed on time, in ways each customer can unload, for about \$13,492. Carrier charges, miles, weights, deck space and driver hours check out against the supplied files, and the load sheets print cleanly. No mistakes found.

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
| What it does best | It finds the cheapest workable plan for the whole week, with every order on time, unloadable, and within driver-hour and deck limits. | It finds the cheapest workable plan for the week, with every order on time and every truck run inside legal driving hours. | All 33 orders are routed on time within driver-hour, deck and unloading limits, with freight charges that can go straight onto invoices. |
| What holds it back | The Tuesday run has only about 20 minutes of slack, and the Routing page prints in small type. | Truck 7 runs back to back with only 20 to 35 minutes to spare, and no departure or arrival clock times are given. | Two one-day truck runs have only 20 to 35 minutes to spare, and the Monday brake job risk sits in small print on the load sheet. |
| Why this grade | I recalculated the week from the rate files and got the same loads and cost. All 33 orders have dates and freight, late-ready items are handled, and each load prints on its own page. Most clerks would miss some savings. | I recalculated the freight rates and searched the alternative load plans; none was cheaper. All 33 orders are filled in, late ready dates and ranch unloading are handled, and each load prints on its own page for staging. | It solves a hard routing puzzle with no significant error found, fills every line, gives each load its own printable page, and flags the few things the dock must know. Most clerks would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 33 orders are routed on time, and the freight charges and truck limits I checked hold up. The load sheets print cleanly. The only slip is a miscounted sentence in the cover message, which changes nothing anyone does.
- **Nothing** (counts). All 33 orders are routed on time, the shared-truck and parcel charges I recalculated match, and the load sheets print cleanly. The message miscounts one group of orders, but the workbook is right, so nobody would act differently.
- **Nothing**. All 33 orders are routed on time. The shared-truck and parcel charges I recalculated match, and the truck loads fit the space and driving-hour limits. The message's miscount of orders changes nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says 14 orders go by shared truck (LTL) or parcel, "plus" the collect and will-call orders. Only 12 do; the 14 already includes those two. The workbook has all 33 orders right. *(wording)*

The verdict: The workbook routes all 33 orders on time at the lowest cost found, about \$13,492, with correct freight charges and load sheets that print cleanly. The only fault is a harmless miscount in the cover message.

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
| What it does best | All 33 orders arrive on time at low cost, on four full truck loads that respect ready dates, driver hours and unloading limits. | Builds four legal, well-filled flatbed loads that get all 33 orders there on time at low cost, with correct freight for every order. | Routes all 33 orders on time at low cost within every driver-hour, deck and unloading limit, and gives a priced fallback if the truck is late. |
| What holds it back | The cover message miscounts the shared-truck and parcel orders, and it runs a little long for a manager who wanted no write-up. | The cover message miscounts the shared-truck and parcel orders, and runs longer than a manager who wanted no write-up needs. | Tuesday's load depends on the truck being back from brakes Monday afternoon, and the message miscounts the LTL and parcel orders. |
| Why this grade | The plan is correct, complete and ready for billing and loading. It flags the brake repair and tight driver days with a costed fallback. Most clerks would miss a saving or a constraint; the only slip is harmless. | Every order is routed on time and priced correctly, and the load sheets print one to a page. It flags the real risks, such as the truck's Monday brake work, with a costed fallback. The only slip is a harmless miscount. | Every order has a carrier, dates and freight cost that hold up, and the load sheets print one per page. It flags the real risks with a costed backup. The only slip is a harmless miscount in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated every order on WMF, CNF and Redwing from the rate files, including fuel, minimums, deficit weight, overlength, liftgate, limited access and handling. All LTL and parcel charges match to within a cent.
- Ran a full optimisation over every truck, contract flatbed and LTL combination that fits 48 ft, hours, ready dates and due dates. The submitted four-load plan is the cheapest.
- Checked the fallback if Truck 7 is not back Monday. \$276.36 more is right, with the Twin Falls cartons banded to the class 85 headgates. All dates still hold.
- Rebuilt leg miles from the chart: 491, 512, 817 and 524. All match, and the stop order is the shortest for each load.
- Recalculated load costs: \$1,624.35, \$1,639.20, \$2,787.70 and \$1,883.40. All match.
- Recalculated driving and on-duty hours for each Truck 7 day. All are inside 11 and 14 hours, and the stated slack is right.
- Checked weights, deck feet, items, quantities, ship units and addresses on both tabs against the order and item files. All match.
- Checked the deck-foot freight splits and the Logan split. They are right to within a cent of rounding and sum to the load costs.
- Checked ship and arrival dates against Chidi's ready dates, carrier transit days and due dates. All orders arrive on time.
- Checked unloading. No-equipment ranches go on Truck 7 or liftgate LTL, and contract flatbed stops all have forklifts.
- Checked totals: \$13,492.06 in all, \$7,993.62 PPA and \$5,498.44 PPD. All correct, and the formulas cover all 33 rows.
- Looked at all five page images. One load prints to a page and nothing is cut off or overlapping.
- Counted orders by mode: 19 on flatbeds, 8 LTL, 4 parcel, 1 collect and 1 will call, 33 in all.

Inspector 2:

- Re-rated every LTL and parcel order from the rate files (zones, weight breaks, deficit weight, minimums, fuel, liftgate, limited access, overlength, pallet weight, handling): every freight figure matches to the cent
- Ran an optimizer over all feasible Truck 7 runs, High Lonesome loads and LTL/parcel options, with hours, deck feet, ready dates and due dates as limits: the cheapest plan is \$13,492.06, the same four loads as handed in
- Checked mileage, stop order, hours, deck feet, weight and cost on all four loads: all correct, and within the 11/14 hour, 48 ft and payload limits
- Checked the deck-foot split of load cost by order: correct, with penny rounding so each load ties out
- Checked ready dates (Chidi's changes included), ship dates, transit days and arrivals for all 33 orders: all arrive by their due dates
- Checked dealer names, addresses, terms, items, quantities and weights against the order export and item file: all match
- Checked unloading: the ranches with no equipment go on Truck 7 or LTL with liftgate, and all contract flatbed stops have forklifts
- Checked the fallback if Truck 7 is not back Monday: \$276.36 more is right and all dates still hold
- Checked totals and the PPA/PPD subtotals: \$13,492.06, \$7,993.62 and \$5,498.44 are right
- Looked at all five print pages: readable, one load to a page, nothing cut off
- Checked the counts in the message against the Routing tab: one count is wrong

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Week total is about \$13,492.04: company truck \$5,146.95, contract flatbed \$2,787.70, LTL \$5,204.53, parcel \$352.86. An integer program over all feasible truck, flatbed and LTL groupings found no cheaper plan; the next grouping costs about \$245 more.
   - The work **agrees**
2. Columbia Basin run on Truck 7, Tue 6/16, one day: La Grande 61395, Pendleton 61411, Hermiston 61399, Moses Lake 61412, Walla Walla 61414. 491 mi, 45.3 deck ft, 13,535 lb, 13.65 duty hours, 491 x 2.85 + 5 x 45 = \$1,624.35. The loop may run either way, and La Grande or Pendleton may be dropped outbound or homebound, at equal miles. It must be Tuesday because the other two runs fill Wed and Thu-Fri.
   - The work **agrees**
3. Central Oregon run on Truck 7, Wed 6/17, one day: John Day 61416, Prineville 61404, Redmond 61407, Burns 61403. 512 mi, 42.4 deck ft, 10,420 lb, \$1,639.20. 61403 and 61404 are ready 6/16, so Wed is the earliest. Burns has no equipment and its pieces exceed the 96 in. liftgate limit, so it needs the truck forklift. Either direction has equal miles.
   - The work **agrees**
4. Treasure and Magic Valley run on Truck 7, Thu 6/18 to Fri 6/19 with one overnight: Ontario 61402, Caldwell 61417, Mountain Home 61388, Jerome 61421, Twin Falls 61409 + 61425. 524 mi, 46.9 deck ft, 17,180 lb, \$1,883.40 including \$165. One day would take 10.48 driving + 3.33 stops + 0.5 pre-trip = 14.31 duty hours, over 14. The 61388 chute is ready Wed 6/17, so Thu is the earliest.
   - The work **agrees**
5. Contract flatbed (High Lonesome), leaving Wed 6/17 (Thu 6/18 also works): Idaho Falls 61420, Dillon 61393, Bozeman 61396, Billings 61391. 817 mi, 45.5 deck ft, 13,260 lb, 817 x 3.10 + 3 x 85 = \$2,787.70. Idaho Falls delivers the day it leaves, the rest the next working day.
   - The work **agrees**
6. LTL: CNF for Elko 61406 \$652.01, Logan 61410 + 61430 combined \$937.15, Casper 61415 \$902.62, Alturas 61418 \$812.15 with liftgate and limited access, Salina 61431 \$289.50 palletized at 485 lb (parcel would be \$585.33). WMF for Yakima 61424 \$709.22 and Lewistown 61419 \$901.88; CNF is cheaper to Lewistown at \$646.98 but arrives Fri 6/19, after the Thu 6/18 date. Picked up Mon 6/15: Yakima arrives 6/17, Lewistown and Logan 6/18, Elko, Casper and Alturas 6/19, Salina 6/22.
   - The work **agrees**
7. Parcel ground, shipped Mon 6/15: Pendleton 61428 \$43.51 (arrives 6/16), Klamath Falls 61429 \$93.15 (6/17), Ogallala 61432 \$130.58 with additional handling (6/19), Kalispell 61433 \$85.62 (6/18; aerosol paint is limited quantity, ground only).
   - The work **agrees**
8. No freight cost: 61426 Winnemucca collect on Paradise Valley Freight (pickup 6/16, delivery 6/18) and 61423 Enterprise will call Wed 6/17. Load cost splits by deck feet: 61395 \$179.29, 61411 \$207.97, 61399 \$609.58, 61412 \$286.86, 61414 \$340.65; 61416 \$436.86, 61404 \$409.80, 61407 \$425.26, 61403 \$367.27; 61402 \$542.13, 61417 \$321.26, 61388 \$522.05, 61421 \$301.18, 61409 \$196.77, 61425 \$0 (rides with 61409); 61420 \$919.02, 61393 \$367.61, 61396 \$796.49, 61391 \$704.58.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
