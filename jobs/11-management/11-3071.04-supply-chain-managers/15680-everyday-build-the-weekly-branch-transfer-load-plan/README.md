# Build the weekly branch transfer load plan

[All jobs](../../../README.md) › [Management](../../README.md) › [Supply Chain Managers](../README.md) › everyday assignment for O\*NET task 15680

> **O\*NET task:** Select transportation routes to maximize economy by combining shipments or consolidating warehousing and distribution.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine a week of tile transfer orders from a Los Angeles distribution center into the cheapest multi-stop truck and small-shipment plan that meets every delivery date. |
|:---|:---|
| Employer (invented) | Valmonte Tile & Stone, Los Angeles, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** TRN-26-03318  
> **Queue:** Supply Chain, West Region  
> **Opened by:** Michelle Montgomery, Director of Transportation, Valmonte Tile & Stone  
> **Opened:** Thu 03/12/2026 5:21 PM  
> **Priority:** High  
> **Due:** Fri 03/13/2026 2:00 PM  
> **Subject:** Week 12 branch transfer load plan, DC 40
>
> Need you to take the week 12 load plan (pickups Mon 3/16 to Fri 3/20). Gary normally builds it and he's out through next week.
>
> It's every released TO in the export going from the LA DC to the West branches. Combine them onto multi-stop trucks wherever that's cheaper, LTL for whatever isn't worth a truck. I want the lowest total freight we can get with every TO at its branch by the need-by date. Too much has been going out one order at a time.
>
> One Excel workbook please:
>
> - Each truck: load number, carrier, pickup date, stops in order with delivery dates, miles, pallets, weight, cost
> - Each LTL shipment: same idea
> - Every TO with the load and stop it's on. Carmen's crew loads from this
> - Week total against what it would cost if every TO shipped by itself, cheaper of LTL or its own truck (ignore the weekly truck limits for that comparison). I have to show Finance that number Monday
>
> Layout is up to you. Ashley tenders to the carriers straight from it Friday afternoon, so it has to be final, not options.
>
> Attached: TO export, receiving guide, truckload and LTL rates, mileage, Gary's planning rules, and Carmen's note on this week's dock and branch closures. Her note wins where it differs from the rules.
>
> In meetings most of tomorrow. Just attach the file to the ticket.
>
> MM

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Branch\_Receiving\_Guide\_West.xlsx](inputs/Branch_Receiving_Guide_West.xlsx) · Excel workbook, 8 KB
- [DC40\_Load\_Planning\_Rules\_rev7.docx](inputs/DC40_Load_Planning_Rules_rev7.docx) · Word document, 37 KB
- [Dock\_and\_branch\_notes\_wk12.eml](inputs/Dock_and_branch_notes_wk12.eml) · email, 1 KB
- [LTL\_Pricing\_GoldenBasin\_2026.xlsx](inputs/LTL_Pricing_GoldenBasin_2026.xlsx) · Excel workbook, 8 KB
- [Mileage\_DC40\_West\_2026.xlsx](inputs/Mileage_DC40_West_2026.xlsx) · Excel workbook, 11 KB
- [TL\_Rate\_Schedule\_DC40\_2026.pdf](inputs/TL_Rate_Schedule_DC40_2026.pdf) · PDF, 6 KB
- [TO\_Export\_DC40\_20260312.xlsx](inputs/TO_Export_DC40_20260312.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Week12\_Load\_Plan\_DC40.xlsx](output/Week12_Load_Plan_DC40.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Michelle,
>
> The week 12 load plan is attached and final. All 61 released TOs ship, and each one is planned to reach its branch by its need-by date.
>
> | | Every TO by itself | This plan |
> |---|---|---|
> | Trucks | 10 | 11 |
> | LTL shipments | 51 | 9 |
> | **Total freight** | **\$61,560.36** | **\$33,065.23** |
>
> **For Finance:** the saving is \$28,495.13, or 46.3%. It's measured against shipping every TO alone, not against what Gary normally builds. As you asked, the by-itself figure ignores the truck limits, including the dock's.
>
> \$33,065.23 is the lowest total available under the rates, Gary's rules and Carmen's note. I tested the possible truck and LTL combinations and re-checked the finished file against the source documents.
>
> **For Ashley:**
> - **Tightest load:** 40-12-03 (Medford, Portland, Kent) has Portland and Kent both due and delivering Fri 3/20. Kent makes Friday by one mile under the 425-mile-a-day rule. She should get Cascade Juniper to commit to Kent on Friday and ask for 7:00 at Portland.
> - **If they won't commit:** send Medford (T418225) LTL on Monday and put Spokane (T418242) on that truck as the last stop after Kent. That costs \$36.65 more. The truck would then weigh 43,908 lb, just under the 44,000 limit.
> - **Spare trucks:** Desert Meridian and Cascade Juniper are at their weekly limits. Tejon Ridge and Harbor Basin each have one truck left, and the only open dock slots are Friday's two.
> - **Rates:** the workbook shows every carrier's rates, so she should send each carrier only its own loads.
>
> **For Carmen:**
> - The TO list is sorted by load and shows what goes in the nose first.
> - Trucks run 2 Monday, 3 each Tuesday to Thursday, and none Friday.
>
> **Also worth knowing:**
> - 25 TOs deliver on the need-by date itself, so they have no room for a late delivery.
> - San Diego T418218 goes LTL for \$17.40 more than its own truck would cost, because the dock is full on every day that would get it there on time.
> - The two cancelled and three planned TOs are left off and listed under the TO list.
>
> The file is `output/Week12_Load_Plan_DC40.xlsx`.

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

- **Nothing**. All 61 orders are on a load, on time and within the truck, dock and branch limits. Costs and the Finance comparison recalculate exactly, and an independent search found no cheaper plan. It can go to carriers today.
- **Nothing** (counts). All 61 orders are on a load and arrive on time, within truck, dock and closure limits. Rates and totals check out, and an independent calculation found no cheaper plan. It can go to carriers, dock crew and Finance.
- **Nothing**. Every order is covered and arrives on time within truck, dock and branch limits. I recalculated the costs and they match, and an independent search found no cheaper plan. Ashley, Carmen and Finance can use it directly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan ships all 61 released orders once, on time and within every dock, carrier, weight and branch limit. It costs \$33,065 against \$61,560 shipped singly, a 46% saving. Costs, miles and dates all recalculated correctly, and it is ready to tender.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It reaches the lowest possible freight, \$33,065, with every order on time and every dock, branch and carrier limit respected. | It reaches the lowest freight cost the rules allow, \$33,065, with all 61 orders on time and within every dock and carrier limit. | All 61 orders arrive on time within every dock, carrier and branch limit, at a total cost close to the lowest achievable. |
| What holds it back | Several loads have no slack, including one with a single mile to spare, and the notes flag this only briefly. | Many orders arrive on their last allowed day, and the one-mile margin at Kent is flagged but given no fallback. | Several loads have no slack, such as Kent with one mile to spare, and the wide sheets print small for the dock crew. |
| Why this grade | I rebuilt the problem independently and found no cheaper legal plan. The savings figure for Finance matches to within pennies. Carriers and the dock crew can work straight from the sheets, which most planners working by hand would not achieve. | I rebuilt the problem independently and found no cheaper legal plan. Costs, delivery dates and the Finance comparison check out, and the dock crew and carrier desk can work straight from it. Most planners working by hand would spend more. | I rechecked truck dates, weights, limits and the ship-alone total, and all held. The \$33,065 plan beat my own optimiser runs. Most planners working by hand would spend more or miss a closure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Independent recalculation gave the same lowest cost and the same ship-alone figure. All 61 orders arrive on time within the dock, truck and branch limits, and the workbook is clear enough to book and load from.
- **Nothing** (counts). All 61 orders arrive on time within every truck, dock and branch limit. I recalculated every cost and the Finance comparison, and they match. An independent search found no cheaper plan, so it can go to carriers as it is.
- **Nothing**. All 61 orders arrive on time within every truck, dock and branch limit. The costs and Finance comparison recalculate exactly, and an independent check found no cheaper plan. Carriers can be booked and trucks loaded from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The plan ships all 61 released orders by their need-by dates for \$33,065, against \$61,560 if each shipped alone. Costs, delivery dates, truck limits and branch closures all check out against the source files, and nothing was found wrong.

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
| What it does best | It finds the true lowest-cost plan under every rate, dock, weight and delivery rule, with every order on time. | It ships all 61 orders on time within every dock, carrier and branch limit, at a very low total cost with traceable calculations. | All 61 orders arrive on time within every dock, carrier, weight and branch limit, at about half the ship-alone cost. |
| What holds it back | One sheet mixes all carriers' contract costs and wide columns print small, so Ashley must split loads out before tendering. | Some loads run very tight, notably Kent with one mile to spare, and carrier rates sit in the same workbook used for tendering. | The Portland–Kent truck has one mile of slack, and its fallback appears only in the message, not in the workbook. |
| Why this grade | I rebuilt the problem independently and got the same lowest cost, \$33,065, with every delivery on time. Most planners working by hand would miss some savings or a closure. It is ready to tender and load from. | The plan is final and usable as it stands. Dates, limits and costs check out, the Finance saving is clearly shown, and tight spots come with a priced fallback. Most planners working by hand would cost more or miss a rule. | The plan is final and ready to send to carriers. Dates, costs and limits check out, the savings figure is traceable for Finance, and tight spots are flagged. Most planners working by hand would cost more or miss a constraint. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own least-cost optimiser over all 1-3 stop routes, pickup days, carriers and TO subsets, with dock, carrier, weight, pallet and receiving limits. The proven minimum is \$33,065.23, the same as the plan, with the same loads.
- Recalculated the by-itself comparison for all 61 TOs: \$61,560.33 against the stated \$61,560.36 (cent rounding), with 10 trucks and 51 LTL. Matches.
- Recomputed miles, waiting, carrier rate, minimum, fuel, stop-offs and total for all 11 trucks. All match.
- Recomputed truck delivery dates under the 425-mile rule plus 75 miles per earlier stop, weekends, the Tucson 3/18 and Sacramento 3/20 closures, and branch receiving days. All match.
- Recomputed cost (deficit weight, minimum, fuel, liftgate) and delivery date for all 9 LTL shipments. All match.
- Compared every TO row with the export for branch, product, pallets, weight, ready date, need-by date and remarks. There were no differences, all 61 released TOs appear once, and none is picked up early or delivered late.
- Checked addresses and receiving hours on the truck and LTL sheets against the receiving guide. All match.
- Checked truck weight (44,000 lb), 26 pallets, 3 stops, the dock limit of 2/3/3/3/2 and the carrier weekly limits. All are met.
- Checked the message's claims: 25 TOs with zero days in hand, Kent inside the limit by one mile, \$17.40 extra for San Diego LTL, fallback at +\$36.65 and 43,908 lb, and the spare trucks and dock slots. All correct.
- Recalculated the workbook in LibreOffice. Stored values agree and there are no formula errors.
- Looked at all 11 printed pages. They are readable, with nothing cut off or overlapping, and every item requested is present.

Inspector 2:

- Built my own cost optimiser from the inputs (all 1-3 stop routes, pickup days, carriers, TO combinations and LTL groupings, with dock, carrier, weight, pallet and receiving-day limits): the proven minimum is \$33,065.23, the same total and the same loads as submitted.
- Recalculated the ship-alone baseline for all 61 TOs, including deficit weight, minimums, fuel, the liftgate and the cheapest solo carrier: \$61,560.36, with 10 trucks and 51 LTL. It matches line by line; the only carrier differences are exact cost ties.
- Checked the TO list against the export: all 61 released TOs appear once, with pallets, weights, dates, product groups and remarks matching. The 2 cancelled and 3 planned TOs are correctly left off.
- Recomputed truck miles, delivery dates (425 miles a day, 75 miles per prior stop, weekend and closure waits), rates, stop-offs and fuel for all 11 trucks: all match.
- Recomputed charges, transit and delivery dates for all 9 LTL shipments: all match, including next-receiving-day deliveries.
- Checked limits: trucks per day 2/3/3/3/0 against 2/3/3/3/2, carrier counts within commitments, every truck under 44,000 lb and 26 pallets, no truck to Santa Maria, and the Tucson and Sacramento closures respected.
- Checked addresses and receiving hours on the truck and LTL sheets against the receiving guide: all match.
- Checked the message's claims: 25 TOs with zero slack, the one-mile margin at Kent, the \$17.40 San Diego difference, the \$36.65 fallback at 43,908 lb, and the spare carrier and dock capacity. All are correct.
- Recalculated the workbook in LibreOffice: no value changed and there were no errors.
- Viewed page images of the summary, truck, LTL, TO list and comparison sheets: readable, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 61 RELEASED TOs of 66 in the export (2 CANCELLED and 3 PLANNED excluded), 219 pallets, 449,066 lb, 25 branches. Each must appear exactly once in the plan.
   - The work **agrees**
2. Comparison cost, every TO shipped alone at the cheaper of LTL (with deficit weight, minimum, 26.5% fuel, \$95 liftgate at Santa Maria) or its own truck: about \$61,560 (cents vary with rounding). Ten TOs are cheaper or only possible as their own truck: T418214, T418215, T418217, T418218, T418245, T418272, T418282, T418288, T418318, T418337.
   - The work **agrees**
3. Lowest possible plan cost under all the rules is about \$33,065 (proved optimal by integer program): 11 trucks \$27,142 and 9 LTL shipments \$5,923, saving about \$28,495 or 46% against shipping each TO alone. Other plans are acceptable if feasible; a strong manual plan should land under about \$35,500. Combining only within each branch costs \$47,425 and two-stop trucks at most cost \$36,411.
   - The work **agrees**
4. Hard limits any plan must meet: 44,000 lb and 26 pallets per truck, 3 deliveries maximum, 2 trucks Mon and Fri and 3 Tue-Thu, carrier trucks per week TJRT 4, DMLQ 3, HBSN 3, CJTP 3, no pickup before ready date, no TO split, LTL up to 12 pallets or 20,000 lb.
   - The work **agrees**
5. Santa Maria (421) goes LTL only: T418209 and T418275 together, 4,837 lb, 3 pallets, \$554.83 with liftgate. No truck can serve it.
   - The work **agrees**
6. Delivery dates follow 425 route miles a day plus 75 miles per earlier stop, and respect closed days: Tucson closed Wed 3/18, Sacramento closed Fri 3/20, Medford and St. George Tue/Thu only, Flagstaff Mon/Wed/Fri, Palm Desert no Tue, El Paso and Santa Maria no Mon, Santa Rosa and Spokane no Fri.
   - The work **agrees**
7. Best plan, trucks: Mon TL HBSN St. George > Salt Lake City > Denver [T418215, T418235, T418244, T418246, T418282] 40,752 lb, 20 plt, del Tue 03/17, Wed 03/18, Fri 03/20, \$3,542.14 | Mon TL TJRT Hayward > Santa Rosa > Sacramento [T418272, T418217, T418249] 37,377 lb, 15 plt, del Tue 03/17, Wed 03/18, Wed 03/18, \$1,856.35 | Tue TL CJTP Modesto > Sparks > Boise [T418229, T418296, T418256, T418295, T418241, T418298] 36,865 lb, 17 plt, del Wed 03/18, Thu 03/19, Fri 03/20, \$3,064.96 | Tue TL CJTP Medford > Portland > Kent [T418261, T418292, T418225, T418221, T418303] 42,671 lb, 20 plt, del Thu 03/19, Fri 03/20, Fri 03/20, \$3,723.16 | Tue TL DMLQ Phoenix > Mesa > Albuquerque [T418214, T418281, T418262, T418326] 42,905 lb, 18 plt, del Wed 03/18, Thu 03/19, Fri 03/20, \$2,433.92 | Wed TL CJTP Las Vegas > Salt Lake City [T418245, T418288, T418315, T418366] 42,695 lb, 21 plt, del Thu 03/19, Fri 03/20, \$2,170.36 | Wed TL HBSN El Paso > Colorado Springs > Denver [T418260, T418349, T418338, T418347, T418322] 40,645 lb, 19 plt, del Fri 03/20, Mon 03/23, Mon 03/23, \$4,392.82 | Wed TL TJRT Bakersfield > Fresno > Concord [T418250, T418330, T418222, T418306, T418345, T418265, T418318] 40,404 lb, 20 plt, del Thu 03/19, Thu 03/19, Fri 03/20, \$1,387.00 | Thu TL DMLQ San Diego > Palm Desert [T418289, T418312, T418269] 16,846 lb, 10 plt, del Fri 03/20, Fri 03/20, \$1,167.05 | Thu TL DMLQ Phoenix > Tucson [T418337, T418339, T418354, T418365] 36,459 lb, 16 plt, del Fri 03/20, Mon 03/23, \$1,742.96 | Thu TL TJRT San Jose > Hayward > Sacramento [T418334, T418346, T418279, T418299, T418364] 32,154 lb, 18 plt, del Fri 03/20, Mon 03/23, Mon 03/23, \$1,661.05
   - The work **agrees**
8. Best plan, LTL: Mon LTL Santa Maria [T418209, T418275] 4,837 lb, 3 plt, del Tue 03/17, \$554.83 | Mon LTL Palm Desert [T418213] 1,307 lb, 2 plt, del Wed 03/18, \$174.43 | Mon LTL San Diego [T418218] 12,904 lb, 5 plt, del Tue 03/17, \$886.37 | Mon LTL Spokane [T418242] 5,644 lb, 2 plt, del Mon 03/23, \$1,722.09 | Mon LTL Tucson [T418243] 6,575 lb, 3 plt, del Tue 03/17, \$993.93 | Tue LTL Mesa [T418313] 2,344 lb, 5 plt, del Wed 03/18, \$402.67 | Tue LTL Flagstaff [T418293] 4,426 lb, 2 plt, del Fri 03/20, \$700.81 | Wed LTL Kent [T418351] 643 lb, 2 plt, del Mon 03/23, \$317.06 | Wed LTL Santa Rosa [T418360] 613 lb, 1 plt, del Mon 03/23, \$171.30
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
