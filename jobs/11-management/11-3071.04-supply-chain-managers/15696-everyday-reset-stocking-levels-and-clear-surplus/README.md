# Reset stocking levels and clear surplus parts

[All jobs](../../../README.md) › [Management](../../README.md) › [Supply Chain Managers](../README.md) › everyday assignment for O\*NET task 15696

> **O\*NET task:** Analyze inventories to determine how to increase inventory turns, reduce waste, or optimize customer service.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reset minimum and maximum stock for 141 elevator parts from a year of usage, then list orders to cut, surplus to move and parts to buy. |
|:---|:---|
| Employer (invented) | Corbin-Lathrop Elevator Company, New York, NY |
| To hand over | Excel workbook and item parameter load file (CSV) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Friedman, VP Supply Chain  
> **To:** Tunde Salazar, Supply Chain Manager  
> **Cc:** Doris Medina, Donna Vasquez  
> **Date:** Monday, April 6, 2026, 8:12 AM  
> **Subject:** FW: LIC stock at quarter end
>
> Tunde,
>
> See Terrence's note below. Run the Q1 stocking review for the LIC warehouse under SC-12, for every item on the master. I need two files by end of day Wednesday.
>
> 1. An Excel workbook. Open with one summary page I can forward to Terrence as it stands. It should answer his questions and list every write-down he has to sign. Behind it, show the new Min and Max for each item next to the current ones, with the calculation visible, because I will check it. Then give three action lists: PO lines to cut, surplus to move (how, how much, and what we lose), and orders to place now.
> 2. The IMLOAD file as CSV. Donna loads it on Monday, April 13, so use that effective date.
>
> Doris sends the cancellation and return notices on Friday, April 10. Count every vendor deadline from that day.
>
> Leilani's field changes are attached and they are final. Doris's open lines include what she bought in March ahead of the April 1 price increases. Those get cut like anything else if the terms allow it.
>
> Heather
>
> ---
>
> **From:** Terrence Kennedy, CFO  
> **To:** Heather Friedman  
> **Date:** Friday, April 3, 2026, 4:55 PM  
> **Subject:** LIC stock at quarter end
>
> Heather,
>
> LIC closed March at \$1,085,980. A year ago it was \$975,495. In the same twelve months, 291 service requests could not be filled from the shelf. We are carrying more and serving worse.
>
> I want LIC at 3.5 turns. Tell me where we are today, whether the new levels get us there, and what the cleanup will cost. I will not accept a lower service level on criticality 1 parts to make the number.
>
> Terrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Field\_Operations\_Inputs\_2026-04-02.eml](inputs/Field_Operations_Inputs_2026-04-02.eml) · email, 2 KB
- [IMLOAD\_template.csv](inputs/IMLOAD_template.csv) · CSV table, 1 KB
- [LIC\_Issues\_2025-04\_to\_2026-03.csv](inputs/LIC_Issues_2025-04_to_2026-03.csv) · CSV table, 832 KB
- [LIC\_Item\_Master\_2026-03-31.xlsx](inputs/LIC_Item_Master_2026-03-31.xlsx) · Excel workbook, 23 KB
- [LIC\_Open\_POs\_and\_Vendor\_Terms\_2026-03-31.xlsx](inputs/LIC_Open_POs_and_Vendor_Terms_2026-03-31.xlsx) · Excel workbook, 10 KB
- [LIC\_PO\_Receipts\_2025-04\_to\_2026-03.csv](inputs/LIC_PO_Receipts_2025-04_to_2026-03.csv) · CSV table, 30 KB
- [SC-12\_Stocking\_Levels\_and\_Surplus\_Rev5.docx](inputs/SC-12_Stocking_Levels_and_Surplus_Rev5.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IMLOAD\_LIC\_2026-04-13.csv](output/IMLOAD_LIC_2026-04-13.csv) · CSV table, 5 KB
- [LIC\_Q1\_2026\_Stocking\_Review.xlsx](output/LIC_Q1_2026_Stocking_Review.xlsx) · Excel workbook, 1.2 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> The Q1 stocking review workbook and the IMLOAD file are ready. The load file has all 141 items, effective April 13.
>
> **One notice should go today, not Friday.** Ten DR-1034 door operators (LIC-50586, \$28,750) are due April 13. Astoria needs five days' notice, so Wednesday, April 8 is the last day to cancel. We already have 42 on hand against a new Max of 8. The files count from April 10 as you asked, so this line is not in the cuts. If Doris cancels it today:
> - The DR-1034 write-down falls from \$9,487.50 to \$5,175.00.
> - The total write-down falls to \$96,392, and the part Terrence signs falls to \$64,713.
> - The summary page needs those figures updated before you forward it.
>
> **Answers for Terrence**
>
> | | |
> |---|---|
> | Turns today | 2.12 |
> | Turns at the new levels, SC-12 measure | 3.93 |
> | Same, with modernization job stock counted | 3.5, with no margin |
> | Total write-down | \$100,704 |
> | Write-downs he must sign (five items) | \$69,026 |
> | Open orders cut, no charge | \$91,560 (11 lines) |
> | Orders to place now | \$114,654 (18 items) |
>
> - **Job stock:** his month-end figure includes it, but SC-12 leaves it out of expected turns.
> - **Timing:** I estimate the SC-12 run rate passes 3.5 around the end of November. His reported number will lag, at about 2.7 in March 2027.
> - **Service:** 287 of the 291 unfilled requests were on items whose Min was too low.
>
> **Questions for you**
> 1. Will you ask Kessel to drop 8 of the 11 CT-3026 drives on LIC-50399? Their notice deadline was March 31. If they agree, the \$32,096 write-down goes away, the largest on his list. If they refuse, don't sell the eight until the 11 arrive.
> 2. Do you want an SC-12 exception for three slow criticality 1 spares? The policy sets their Min at 1. I estimate that covers BR-6011 at 86%, CT-3027 at 93% and CT-3011 at 94%, all under the 98% Terrence insists on. One more of each adds \$11,430 of stock and removes the \$5,432 CT-3027 write-down. It also takes the job-stock-counted figure just under 3.5. The files follow SC-12 as written, and the summary page tells him about the gap.
>
> **For Doris**
> - Friday is the last day to cancel the HY-2009 valves (LIC-50589, \$12,840).
> - The return windows close April 16 for CT-4001 and CT-4002, and April 20 for LB-9511.
> - I assumed return stock is unopened, so someone should check the shelf first.
> - Cutting RP-7017 leaves 2,000 ft on the line, under Orient's 3,000 ft minimum order. If they object, cancel the whole line.
>
> **For Donna:** enter the cuts and the 18 new orders before Monday's load, or the system may reorder the same items.
>
> Positions are as of March 31. The April 1 price increases were not in the files, so the new orders may cost more than shown. My other assumptions are on the Rules sheet.
>
> Tunde
>
> Files are in output/:
> - LIC_Q1_2026_Stocking_Review.xlsx
> - IMLOAD_LIC_2026-04-13.csv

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

- **Nothing**. The summary answers the finance chief's questions, the calculations are visible, the lists are complete and the load file matches the workbook. One side note overstates a possible loss, but the advice to cancel and every total stand.
- **Nothing** (counts). I recalculated every stock level from the raw records and all matched, as did the load file. The summary answers the finance chief's questions. One side note overstates a loss, but no action or total changes.
- **Nothing**. I recalculated the new stock levels for all 141 items and they match the load file exactly. The summary answers the finance chief's questions. The one wrong figure sits in a side note and changes no action or total.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on the order-cut list says missing Friday's deadline on six hydraulic valves would cost \$10,914. That assumes a broker sale. The vendor takes returns for a 20% fee, so the loss would be about \$2,568. Cancelling is still right and no total changes. *(fact or figure)*

The verdict: The review is accurate and ready to use: stock levels, order cuts, surplus, write-downs and the load file all follow the company's policy and match the source data. The only error is a side note that overstates the cost of missing one cancellation deadline.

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
| What it does best | Applies every policy rule and field change with live, traceable formulas, then gives the CFO straight answers on turns, cost and service. | Applies every stocking rule correctly with live formulas, then tells the CFO plainly where turns stand, what cleanup costs and what he must sign. | Applies a dense stocking policy correctly to all 141 items with live formulas, then flags early notices and vendor requests that could avoid losses. |
| What holds it back | The summary page is dense for a CFO, and one note overstates the cost of missing Friday's deadline on six valves. | One note overstates the loss from missing a cancellation deadline, and the summary page is dense for a CFO. | The summary page is dense for a CFO, and one side note overstates the cost of missing a cancellation deadline. |
| Why this grade | All the numbers that matter hold up, and both files are ready to use. It also flags deadlines that can still be met this week and warns that the 3.5 target has no margin. Few professionals would manage all that. | Both files are complete and usable as they stand. The figures hold up, the calculation can be checked, and it flags money-saving deadlines before Friday that most managers would miss. The only slip changes no decision. | It answers every question from the finance chief, shows checkable calculations and gives usable action lists and a load file. Testing found only one harmless slip, where most professionals would make several real errors on rules this intricate. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the stock levels, cuts, orders and write-downs from the source files, and all of them matched. The one wrong figure is in a side note, and the valve order should be cancelled either way.
- **Nothing** (counts). I recalculated all 141 stock levels, the order cuts, surplus quantities and new orders, and they matched. The summary answers the CFO's questions. The one overstated loss in a side note changes no decision, since cancelling is right either way.
- **Nothing**. I recalculated the levels, cuts, surplus and orders from the source files, and all matched. The load file is correct. The one wrong figure is a side note about a missed deadline; cancelling is still right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note on the order-cuts sheet says six hydraulic valves would cost \$10,914 to write off if Friday's cancellation is missed. The vendor takes returns for a 20% fee, so the loss would be about \$2,568. Cancelling is still right. *(fact or figure)*

The verdict: The review is accurate and ready to use: stock levels, turns, cuts, surplus, orders and the load file all follow the policy and match the source files. The only error found is one side note that overstates the cost of missing a cancellation deadline.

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
| What it does best | It applies the stocking policy correctly to all 141 items with live formulas and flags money-saving vendor deadlines before they pass. | It applies the stocking policy correctly to all 141 items with live formulas, and flags a \$28,750 order that must be cancelled before Friday. | It applies the stocking policy correctly to all 141 items with live formulas, and flags the one cancellation that must go out before Friday. |
| What holds it back | The summary page is dense, and its write-down figures need updating if the urgent door operator order is cancelled in time. | The summary page is dense, and its figures need updating before forwarding if the door operator order is cancelled early. | The summary page is dense, and its write-down figures must be edited by hand if the urgent door-operator cancellation goes ahead. |
| Why this grade | Everything requested is there, traceable and usable. It answers the finance chief honestly, including the thin margin on turns, and spots a \$28,750 order still cancellable today. The only confirmed slip is one harmless overstated cost in a note. | Both files are complete, traceable and usable. The finance chief's questions get straight answers, including the awkward ones. Testing found only one harmless misstatement in a note, where most professionals would slip on several policy rules. | Both files are ready to use. The CFO gets straight answers, including the awkward ones, every figure can be traced, and the action lists are practical. The only confirmed slip is a side note that changes no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt SC-12 independently in Python (demand, exclusions, supersessions, lead times, z, EOQ, caps, ABC). All 141 IMLOAD rows match on stock code, crit, ABC, Min, Max and lead days.
- IMLOAD format: header and column order match the template, item order matches the master, effective date is 2026-04-13, and ABC is blank for N and Z. Correct.
- Actual turns 2.12 (\$2,228,247 / \$1,050,447) and expected turns 3.93 (\$2,064,696 / \$525,374) both reproduced.
- Re-derived PO cuts: the same 11 lines, \$91,560, and every notice deadline checks from April 10.
- Re-derived surplus, return, broker and scrap split: the same 31 items, write-down \$100,704.38, and the same five items over \$5,000 (\$69,025.75).
- Return windows checked against the receipt dates for returned items. All correct.
- Re-derived orders to place now: the same 18 items and quantities, \$114,654.
- Summary claims checked: 287 of 291 unfilled requests, 79 items over Max by \$592,011, 80 criticality 1 calculated items, and coverage of 86%, 93% and 94%. All reproduced.
- Job stock in month-end values rebuilt from job receipts and issues: the opening \$27,928 and the March 31 allocated \$46,145.50 both tie.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no formula errors. Moving the notice date to April 8 gives the DR-1034 figures quoted in the message (\$96,392 and \$64,713) and trips the list checks.
- Source data in the workbook (issues, master fields, balances) compared with inputs/: no mismatches.
- Viewed the Summary, PO cuts, Surplus and Orders pages: readable, with the summary on one page.
- Tested the contingency notes on the action lists against the vendor terms: the HY-2009 note is wrong, the others hold.

Inspector 2:

- Rebuilt the whole review in Python from inputs/: demand exclusions, supersessions, vendor lead times, ABC, safety stock, EOQ and caps, Min and Max. All 141 IMLOAD rows match on code, crit, ABC, Min, Max and lead days.
- IMLOAD layout, item order, effective date (2026-04-13) and blank ABC for N and Z: correct.
- PO cuts: the same 11 lines and quantities, \$91,560. Notice deadlines and 'past notice' reasons are correct.
- Surplus: the same 31 items, routes and return quantities. Write-down is \$100,704.38, of which \$69,025.75 on five items needs signature. Return window dates agree with the receipts file.
- Orders: the same 18 items at or below Min, \$114,654. Multiples and vendor minimums are respected.
- Turns: 2.12 actual, 3.93 expected and 3.51 with job stock all reproduced. Job stock average of \$63,521 was rebuilt month by month and ties.
- Path to 3.5: the months I recomputed (September, October, November 2026 and March 2027) match, and the run rate crosses 3.5 in November 2026.
- Narrative claims checked and correct: 287 of 291 unfilled requests, 79 items over Max by \$592,011, 80 crit-1 calculated items, spare coverage of 86%, 93% and 94%, and job usage of DR-1034 and CT-3026.
- DR-1034 what-if with notice on April 8: \$5,175, \$96,392 and \$64,713 all reproduce.
- Recalculated the workbook in LibreOffice: no differences from stored values and no error cells.
- Changed the notice date to April 13 and to April 8: the figures recalculate and the list checks flag as described.
- Viewed the summary page and the Min-Max page images: the summary fits on one page and is readable.
- HY-2009 late-notice note tested against Beckwith's return terms: the dollar figure is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Actual turns today are about 2.01: service issues less returns, all accounts, at current cost = \$2,228,247, divided by the average of the 13 month-end values, \$1,050,447.
   - The work **differs, and the work is right**: \$2,228,247 divided by \$1,050,447 is 2.12, not 2.01; both inputs match the files.
2. Expected turns at the new levels are about 3.9 (3.94; 3.9 to 4.0 depending on rounding and SD convention), so the 3.5 target is met once excess is worked off, with criticality 1 held at 98%. Annual recurring demand for codes S and I is \$2,064,696 and expected average stock about \$524,600. Demand excludes PRJ/PRT/ADJ, accounts 3060-3062 and work order S-25071258. Safety stock = z x sqrt(LT x SDdemand^2 + demand^2 x SDLT^2).
   - The work **agrees**
3. Measured lead time (average / SD, days) replaces the system figure: V101 18.4/5.2, V104 26.5/4.0, V108 44.0/11.5, V112 47.7/13.0, V115 5.1/2.5, V119 39.3/8.9, V123 24.8/8.4, V127 4.9/3.0, V131 80.6/15.9, V136 17.6/6.1, V140 28.4/7.3, V144 5.3/1.7, V149 92.7/17.8. Split receipts count to the completing receipt.
   - The work **agrees**
4. New Min/Max examples (within 1 or 2 units, or about 1% on rope): DR-1044 94/114 (was 35/65), CT-3003 22/28 (was 5/16), DR-1034 5/8 (was 8/40), RP-7001 about 12,880/17,880 ft (was 3,500/9,500), BR-6008 30/90 at criticality 1, DR-1048 36/76 at criticality 1, DR-1190 30/40 on five months of history, DR-1046 65/85 with DR-1045 history combined. EL-9721 stays 8/20 (two full months only).
   - The work **agrees**
5. Stock codes across 141 rows: S 119, I 9 (CT-3011, CT-3027, HY-2022, BR-6005, BR-6011, SF-9002, SF-9016, GD-8016, EL-9718), N 4 (DR-1069, SG-5010, SG-5030, SF-9019), Z 9 (six Series 40 items plus DR-1045, DR-1073, GD-8006). Effective date is 2026-04-13.
   - The work **agrees**
6. PO cuts from the April 10 notice date total about \$91,560 on 11 items: CT-3026 3, HY-2009 6, RP-7017 1,000 ft, CT-3036 4,000 ft, RP-7003 5,000 ft, SG-5009 20, CT-3047 20, HY-2036 4, SG-5002 100, DR-1048 60, SG-5027 5. The 11-piece CT-3026 line due April 30 is inside the 30-day notice and cannot be cut. Job-tagged lines are untouched.
   - The work **agrees**
7. Surplus is about \$203,200 at cost on 31 items: about \$104,400 returned to vendors for \$87,700 credit, \$98,300 sold by broker lot for \$14,700, and about \$505 scrapped. Total write-down is about \$100,700. Five items need the CFO's signature, \$69,026 in all: CT-3026 \$32,096 (8), SF-9019 \$13,698 (11), DR-1034 \$9,487.50 in restocking fees (22 returned), HY-2015 \$8,313 (3), CT-3027 \$5,431.50 (1).
   - The work **agrees**
8. Orders to place now cover 18 items, about \$133,500 (roughly \$129,000 to \$136,000 by convention), because their available position is at or below the new Min. They include RP-7001 10,000 ft, DR-1044 60, CT-3003 20, CT-3002 6, CT-3030 11, SG-5003 125 and DR-1013 300.
   - The work **differs, and the work is right**: Same 18 items, \$114,654. SC-12 says order up to the new Max; rounding up would overshoot it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
