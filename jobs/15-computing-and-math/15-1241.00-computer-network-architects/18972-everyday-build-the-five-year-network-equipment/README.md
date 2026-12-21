# Build the five-year network equipment replacement plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18972

> **O\*NET task:** Develop plans or budgets for network equipment replacement.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan which routers, switches, access points and UPS units a small network operator replaces from 2027 to 2031, and budget 2027 by line and quarter. |
|:---|:---|
| Employer (invented) | Bethany Falls Networks LLC, Kansas City, MO |
| To hand over | Excel workbook with a one-page summary, 2027 budget and unit-by-unit schedule |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 20) |
| Left for a person after the AI | **50 minutes**, so 95.4% of a person's time is saved (three judges: nothing, 50 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Torres <patricia@bethanyfallsnet.com>  
> **To:** Miguel Tidwell <miguel@bethanyfallsnet.com>  
> **Date:** Monday, November 16, 2026, 9:18 AM  
> **Subject:** equipment replacement plan + 2027 budget
>
> Morning Miguel!
>
> It's that time again. Can you put together the five-year equipment replacement plan, 2027 through 2031, with the 2027 budget worked out in full? Jeff and I sit down on Thursday, December 3 to approve it, and I'd love to have it the Wednesday before Thanksgiving so I can actually read it.
>
> Jeff and I already settled the money. 2027 is \$89,000, all in, and that one is firm. After that I'd like to hold each year to \$72,500. We put off the core switches this year because of the fiber mess, so I know 2027 is going to be crowded. If something has to wait, the policy says how long it can.
>
> One Excel workbook is all I need:
>
> - A first sheet Jeff and I can print on one page: what each of the five years costs, what we're buying in 2027, what's waiting and until when, and anything you need us to decide.
> - The 2027 budget, line by line and by quarter. Last year's layout worked fine, so start from that if you like.
> - Every unit we own, with the year it gets replaced, what replaces it and what that costs. If it isn't being replaced by 2031, just say so.
>
> Oh, and the landlord confirmed they're taking back bay T4 at Truman Ridge on June 30. The tenant is leaving, not moving, so don't spend anything there.
>
> Jerry walked both parks last week. His notes are newer than the inventory sheet, so go with Jerry where they differ. Laura at Kaw Point sent a fresh quote and the end-of-support list, and Mary's email has the tax and contractor rates and how she wants the quarters. It's all in the folder, along with the policy.
>
> Please keep the formulas live. Jeff will want to change a number and see what happens. He always does.
>
> Thank you!!  
> Patricia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_equipment\_budget.xlsx](inputs/2026_equipment_budget.xlsx) · Excel workbook, 8 KB
- [equipment\_replacement\_policy.docx](inputs/equipment_replacement_policy.docx) · Word document, 37 KB
- [jerry\_walkdown\_nov.txt](inputs/jerry_walkdown_nov.txt) · text, 2 KB
- [kaw\_point\_quote\_KPD-26-4417.pdf](inputs/kaw_point_quote_KPD-26-4417.pdf) · PDF, 4 KB
- [lifecycle\_report\_2026-11-09.csv](inputs/lifecycle_report_2026-11-09.csv) · CSV table, 2 KB
- [mary\_budget\_rates.eml](inputs/mary_budget_rates.eml) · email, 2 KB
- [network\_inventory.xlsx](inputs/network_inventory.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Equipment\_Replacement\_Plan\_2027-2031.xlsx](output/Equipment_Replacement_Plan_2027-2031.xlsx) · Excel workbook, 67 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Patricia, the five-year plan is ready as one Excel workbook, and the first sheet prints on one page. 2027 comes to \$88,129 with contingency, \$871 under the \$89,000.
>
> | | 2027 | 2028 | 2029 | 2030 | 2031 |
> |---|---|---|---|---|---|
> | Total | \$88,129 | \$71,096 | \$2,997 | \$5,342 | \$12,060 |
>
> - **2027:** We replace all three core switches, seven access switches, both portal access points, five UPS units and all the old indoor access points. Every quarter stays under Mary's \$30,000, and nothing is planned for Q4.
> - **What waits:** 19 units wait until 2028, all within policy. The biggest is the Randolph Bluffs edge router. Adding it to 2027 would bring the year to about \$100,000. It can't stay in service past November 30, 2028, and the cutover freeze makes that October 14.
> - **After 2028:** 2028 is only \$1,404 under your \$72,500. The later years are light because nearly everything old is gone by then. Costs start coming back in 2032.
> - **T4:** Nothing is bought for it. Its switch becomes our shelf spare, and its UPS replaces the 2015 unit in R3.
>
> **One judgment call:** the policy ranks waiting units by tenants, but the inventory lists tenants only for switches and routers. I ranked access points and UPS units after those. Ranking UPS units by their bay's tenants instead would put the T1 and R2 units in 2027, and the T1 switch would wait.
>
> **For Jeff:** change any blue cell on the Rates or Unit Plan sheet and the totals follow. A line at the bottom of the first sheet warns him if something goes over a limit.
>
> **What I need from you and Jeff:**
> 1. Do you approve the \$88,129 and the Kaw Point order? The Randolph Bluffs core pair has to be ordered by December 18 for a March cutover. Everything else has to be ordered by February 12, when the quoted prices end.
> 2. Can we replace the R6 UPS now with 2026 money? Jerry found its battery swollen and the case stuck. It costs \$1,773, and I recommend doing it. It means taking R6 down briefly during the freeze. 2027 would then drop by \$1,897. If you say no, it's the first job after January 5.
> 3. When is the T4 tenant's last day? Our equipment has to come out between then and June 30, and the Truman Ridge lift week depends on it.
>
> The workbook is `output/Equipment_Replacement_Plan_2027-2031.xlsx`. Jerry's corrections and my other assumptions are on its Notes sheet.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 4 | 3 |
| Without it | 2 hours 10 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The 2027 budget, yearly costs and replacement choices are sound, within the limits and follow the policy. Yearly totals respond to changes. The faults affect only some what-if labels, quarter placement and side remarks, not what the owners approve.
- **Nothing** (the middle answer). The costs, unit choices and dates hold up, and 2027 fits the firm \$89,000. Yearly totals update when numbers change, and a warning usually appears when something slips. The remaining faults would not change what the owners approve.
- **Nothing**. The costs, purchases and waiting dates are right and follow policy, so the owners can approve 2027 from it. Totals update when numbers change. The stale waiting list and catch-all line only show in what-if trials, mostly flagged.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours 5 minutes**
  - Rebuild the front page's waiting list, its counts and the typed "Where" and "When" text as formulas reading the unit sheet, then test by moving units, keeping it to one printed page. (60 minutes)
  - Replace the single third-quarter catch-all with one line per quarter that follows each unit's chosen quarter, recycling included, then relabel it, update linked totals and checks, and test. (40 minutes)
  - Correct the notes to say slipping the gate switches to 2029 requires keeping a working switch of that model, removed elsewhere in 2028, and add a check that fails without one. (25 minutes)
- **2 hours 10 minutes** (counts)
  - Rebuild the front page's waiting list, its count and the "Where" descriptions as formulas reading the unit sheet, then move units in and out of 2027 to test, keeping one page. (60 minutes)
  - Replace the single catch-all line with one per quarter, driven by each unit's chosen quarter and including recycling, relabel them, update linked totals and checks, and test several quarter changes. (45 minutes)
  - Plan to keep a working switch removed from another gate or the scale as the spare if these two slip, correct the notes and dates, and add a check for it. (25 minutes)
- **2 hours 20 minutes**
  - Rebuild the front page's waiting list, its count, and the "When" and "Where" descriptions as formulas reading the unit sheet, then test by moving units and confirm it still prints on one page. (60 minutes)
  - Replace the single catch-all line with one per quarter that picks up cost and recycling by each unit's chosen quarter, relabel it, update linked totals and checks, and test several moves. (45 minutes)
  - Limit the gate switches to October 2028 unless a matching spare is kept, correct that date and the 2029 wording on every sheet, and make the policy check test for a spare. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front page's "What is waiting" list is fixed, though live formulas were requested. Move a unit into or out of 2027 and the list, its count of 19 and the "Where" descriptions do not update, so the owners see the wrong units waiting. *(does not work)*
2. The unit sheet says changing a 2027 quarter updates the budget. Often the cost lands in a catch-all line fixed at the third quarter and labelled as moved from a later year, so quarter totals are wrong until someone edits that line by hand. *(does not work)*
3. The plan says the two gate switches can slip to 2029 within policy. Policy requires a working spare of the same model once support ends in October 2028. None is planned, and the workbook's checks still pass. *(reasoning or advice)*

Slips that would do no harm:

1. The owners are told 2027 drops by \$1,897 if the R6 battery backup is bought from 2026 money. Policy would spend that room on the next waiting unit, the R2 battery backup, returning 2027 to about \$88,129. The page should say so. *(reasoning or advice)*

The verdict: The budget is sound: 2027 comes to \$88,129, under the firm \$89,000, with the right equipment bought and deferred. Its weakness is what-if use: the front-page waiting list and quarter totals can go wrong when dates change, and one fallback overlooks a policy condition.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It applies the replacement policy, Jerry's notes and Mary's rates unit by unit, landing 2027 at \$88,129 under the firm ceiling. | It fits a crowded 2027 under the firm \$89,000 ceiling, correctly applying the policy, Jerry's walkdown notes, the new quote and Mary's quarterly rules. | It fits 2027 under the firm \$89,000 by following the policy's waiting order, with every unit dated, priced and traceable to the quote and Jerry's notes. |
| What holds it back | Moving a unit between years or quarters leaves the front page waiting list wrong and can put costs in the wrong quarter. | When Jeff moves a unit, the front-page waiting list stays fixed and the cost can land in the wrong quarter. | The front-page waiting list is typed in, and moved units can land in the wrong quarter, so Jeff's what-if changes can mislead. |
| Why this grade | The plan as delivered is sound, within budget and ready to approve, with clear decisions for the owners. It falls short when Jeff moves units around, because some lists and quarter figures do not follow. | The plan as delivered is sound, complete and ready to approve, with a clear one-page summary. Its faults appear mainly when someone changes the plan, which matters because the owners said they would. | The plan as delivered is sound, within budget and ready to approve, with clear decisions for the owners. However, parts of the front page and quarterly budget do not follow when units are moved, which Patricia specifically wanted. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The budget, yearly costs, replacement dates and decisions are sound and within the limits. Yearly totals update when prices or replacement years change. The remaining faults are small side details that would not alter what the owners approve.
- **50 minutes** (counts). The budget, yearly totals and replacement choices are sound and follow the policy. But Patricia asked for live formulas because Jeff changes numbers, and the front page's waiting list goes wrong when he does. One order date also misleads.
  - Make the front page's waiting list, counts and costs follow each unit's replacement year, so it stays right when Jeff moves something. (35 minutes)
  - Say the R6 battery backup must be ordered in late December, and that replacing it early frees money for the next waiting unit instead of cutting 2027. (10 minutes)
  - Correct the instructions: changing how long equipment lasts does not move any unit, so replacement years must then be reset by hand. (5 minutes)
- **75 minutes**. The costs, purchases and timing are sound and fit the budget. But Jeff will change numbers, and the front page and quarterly totals can then mislead him. One decision put to the owners also misstates its effect.
  - Make the front page's waiting list, counts and total follow each unit's replacement year, so it stays right when Jeff moves something. (40 minutes)
  - Correct the battery backup decision: using 2026 money frees room for the R2 backup, so 2028 falls rather than 2027. If refused, order it in late December. (12 minutes)
  - Make a changed 2027 quarter carry its cost into the right quarter, or tell users plainly which second cell they must also change. (15 minutes)
  - Correct the statements that every blue number updates the plan: after changing equipment lifespans, replacement years must be reset by hand. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The front page's waiting list does not update when someone changes the plan. A router moved into 2027 still shows as waiting, and a switch pushed to 2028 never appears. The total stays at 19. It should follow each unit's replacement year. *(does not work)*
2. The workbook and message say changing any blue input updates the totals. Changing how long equipment lasts moves no unit and no cost, and the checks still pass. It should say replacement years must then be reset by hand. *(does not work)*
3. Changing a unit's 2027 quarter can put its cost in the wrong quarter. Moving the Truman Ridge core switch to Q1 drops \$12,594 into Q3, which then shows \$38,393. A warning appears, but the quarterly totals are wrong until another cell is edited. *(does not work)*
4. The owners are told that replacing the R6 battery backup from 2026 money cuts 2027 by \$1,897. Under their policy, the freed money goes to the next unit that fits, the R2 backup. 2027 stays near \$88,129 and 2028 falls instead. *(reasoning or advice)*

Slips that would do no harm:

1. The work says everything except the Randolph Bluffs core switches can be ordered by February 12. The R6 battery backup, with its swollen battery, is planned as the first job after January 5. With two weeks' delivery, it needs ordering in late December. *(reasoning or advice)*
2. The notes say the two gate switches could slip to 2029 "within policy". Policy also requires a working spare of that model on the shelf once support ends in October 2028. The plan recycles the units that could serve, and never mentions this. *(missing)*
3. The first-quarter recycling line is labelled Randolph Bluffs only, but one of its four units is a Truman Ridge switch. It should say "Both". The \$56 cost is correct. *(wording)*

The verdict: The plan is sound: costs, timing and policy choices are right, and 2027 comes to \$88,129 against the \$89,000 limit. Its weak spot is changing numbers: the front-page waiting list, equipment lifetimes and some quarterly totals do not update as promised.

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
| What it does best | It gets the 2027 plan right: correct units, prices, quarters and policy order, \$871 under a firm ceiling, with the reasoning shown. | It applies the replacement policy, Jerry's corrections and the quote correctly to every unit and lands 2027 at \$88,129, under the firm ceiling. | It applies the policy, Jerry's corrections, the quote and Mary's rates correctly to all 80 units, landing 2027 at \$88,129 within every limit. |
| What holds it back | When Jeff changes a replacement year, quarter or useful life, the waiting list, quarterly totals or plan may not follow, despite the promise. | Parts of the workbook do not follow changes: the front-page waiting list stays fixed, and moving a quarter can misplace costs. | Some what-if changes mislead: the front-page waiting list stays fixed, useful-life inputs move nothing, and a changed quarter can misplace costs. |
| Why this grade | The owners can approve this budget as delivered. It applies the policy, Jerry's corrections and supplier prices correctly, which many professionals would partly miss. The faults appear mainly when someone experiments with the spreadsheet, and the yearly totals hold. | The plan and budget are right and ready to approve, with clear decisions on one page. Yearly totals respond to price and year changes. The faults show up mainly when Jeff experiments, and warnings usually appear. | The owners can approve this plan as it stands: costs, timing and waiting items are right and clearly shown. The flaws appear mainly when Jeff experiments with numbers, where most people's workbooks would also fall short. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt due years, policy limits and the must-do 2027 list from the inventory, Jerry's notes, the end-of-support list and the policy: agrees with the plan (\$76,664.02 must-do, \$6,513.55 left to place)
- Checked all 80 units against the inventory for park, location, type, model, install date, ports and tenants: the only differences are Jerry's corrections
- Checked quote prices, 9.1% tax, 1.5% freight, licenses, support, contractor, lift and recycler rates: all correct
- Recalculated the workbook in LibreOffice: 2027 \$88,129.20, 2028 \$71,096.07, 2029 \$2,996.74, 2030 \$5,342.15, 2031 \$12,060.13, no errors
- Quarters \$28,202 / \$28,363 / \$25,799 / \$0, all under \$30,000. Capital \$44,206.66 and expense \$38,157.08 follow Mary's rule
- Policy fill order and the alternative UPS ranking described in the message: both check out
- 2026 actuals of \$24,162, the R6 UPS at \$1,773 and the \$1,897 drop in 2027: correct
- Moved the RB router to 2027: total goes to \$100,044 and the warning fires, but the 'What is waiting' table still counts the router
- Moved the T1 48-port switch to 2028: totals move, but the waiting table does not add it
- Changed useful life on Rates (UPS 8 to 12, indoor AP 6 to 9, access switch 8 to 10): no cost or replace year changed and all checks still pass
- Looked at the page images: the first sheet prints on one page and nothing is cut off

Inspector 2:

- Rebuilt due years and wait limits for all 80 units from the policy, inventory, Jerry's notes and end-of-support list: all match the Unit Plan
- Checked quote prices, 9.1% tax and 1.5% freight on hardware only, licenses and support: all landed prices are correct
- Recomputed 2027: must-do \$76,664.02, subtotal \$82,363.74, total \$88,129.20, with the capital/expense split and quarters: correct
- Recomputed 2028-2031 with 5% compounding, lift weeks, recycler timing and 7% contingency: correct
- Walked the policy order for the leftover 2027 money: R4-1 and T1-1 fit and the edge router does not. The alternative UPS ranking in the message is also correct
- Checked Jerry's corrections (R5, AP-07, T2-1, T2-2, the T4 reuse, R6): all applied
- Checked the message claims (\$100,000 with the router, \$24,162 of 2026 spending, \$1,773, \$1,897, 19 units waiting): the arithmetic is right
- Recalculated the workbook in LibreOffice under 12 what-if changes: yearly totals and the warning line respond, but the Summary waiting table and the quarter for moved units do not
- Set the R6 UPS to a 2026 replacement as the Notes instruct: 2027 falls to \$86,232.58, and the Fill Order sheet then shows the R2 UPS as fitting in 2027
- Looked at the Summary, 2027 Budget, Unit Plan and Fill Order page images: the Summary fits on one readable page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Without any deferral, everything due or overdue by 2027 costs about \$147,000 all in (quote prices, 9.1% tax and 1.5% freight on hardware, licenses, first-year support, four cutover nights, lifts, recycling, 7% contingency), so it cannot all fit under \$89,000 and has to be phased by policy section 4.
   - The work **does not give this**: The work never states a no-deferral total, and the request did not ask for one.
2. Units that cannot wait past 2027 come to about \$82,000 all in: 3 core switches (support ends 10/31/2027), both 2960S, 2960X units RB-SW-R1-1, RB-SW-R6-1 and TR-SW-T2-1, 13 indoor APs (10 MR33/MR42 at RB, 3 at TR; 12 months past support ends 7/21/2027), outdoor RB-AP-21 and 22, and UPS MDF-A, R6, TR-MDF, T2 and T3, plus one spare indoor AP. The R3 UPS is also swapped, using the T4 unit.
   - The work **agrees**
3. The roughly \$7,000 of room in 2027 goes, by policy order, to the 2026-due units: the RB edge router (about \$11,900) does not fit, so RB-SW-R4-1 and TR-SW-T1-1 (3 tenants each, about \$3,060 each) are next. 2027 total is about \$88,200 (\$82,400 before contingency).
   - The work **agrees**
4. 2028 total is about \$71,000, under \$72,500, at 5% escalation: both edge routers (support ends 11/30/2028, cut over before 10/15/2028), the remaining seven 2960X (by 10/31/2028), four outdoor APs, four gate/scale compact switches, four RB MR36 APs and five UPS units (R2, R4, R7, T1, T5).
   - The work **agrees**
5. Later years are light if 2028 clears everything due: about \$3,000 in 2029 (3 TR MR36), \$5,300 in 2030 (3 TR-T5 APs, plus the 2022 UPS moved to R3), \$12,100 in 2031 (2 C9200L-24P and 2 UPS at R8/R9). Five-year total is about \$179,600. Units may instead be spread into 2029-2030 within policy limits, which shifts the later years a little.
   - The work **agrees**
6. Not bought: R5 switch (already a C9200L since 6/18/2026), TR-SW-T2-2 (pulled), anything in T4, a new UPS for R3 (takes the T4 2022 unit), and a spare C9200L-24P (the T4 switch becomes the spare). RB-SW-R2-1 (16 ports) and TR-SW-T1-1 (17 ports) drop from 48 to 24 ports; R1-1 (37) and R6-1 (31) stay at 48.
   - The work **agrees**
7. 2027 capital versus expense: capital about \$44,200 (3 core switches and 2 C9200L-48P with license, tax, freight, plus two cutover nights at \$3,300); expense about \$38,200 (C9200L-24P at \$2,310 is under \$2,500, APs, UPS, lifts, recycling, all first-year support); contingency about \$5,770 separate.
   - The work **agrees**
8. A quarter plan that meets the \$30,000 limit before contingency: Q1 about \$27,500 (APs and two lifts, five UPS, both 2960S), Q2 about \$28,700 (RB core pair and one 48-port), Q3 about \$26,300 (TR core, one 48-port, three 24-port, R3 UPS swap after 6/30), Q4 nothing. The order must be placed by 2/12/2027 to hold quote prices; core lead time is 10 weeks.
   - The work **differs, and the work is right**: Jobs are arranged differently, but \$28,202, \$28,363, \$25,799 and \$0 all stay under \$30,000 and meet the deadlines.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
