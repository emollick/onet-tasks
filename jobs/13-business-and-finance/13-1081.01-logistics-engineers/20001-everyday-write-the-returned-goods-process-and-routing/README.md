# Write the returned-goods process and routing table

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 20001

> **O\*NET task:** Develop or document reverse logistics management processes to ensure maximal efficiency of product recycling, reuse, or final disposal.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write an HVAC parts distributor's returned-goods process, with a workbook that routes every returned item, schedules pickups and checks capacity. |
|:---|:---|
| Employer (invented) | Dorsey & Locke Supply Co., HVAC/R wholesale distributor, about 1,100 employees, Baltimore, MD |
| To hand over | Word process document with flow diagram, and Excel workbook with routing table, pickup calendar and capacity check |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 38) |
| Left for a person after the AI | **48 minutes**, so 97.8% of a person's time is saved (three judges: 45 minutes, 48 minutes, 75 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Ortega, Director of Logistics  
> **To:** Ethan Wright, Logistics Engineer  
> **Date:** Tuesday, November 17, 2026  
> **Subject:** Returns process, LOG-PR-021
>
> Ethan,
>
> I want one written process for returned goods, from the branch counter to the last outlet, in force on Monday, January 4. You and Edward have walked it. Now write it.
>
> I need two files by end of day Tuesday, November 24.
>
> 1. **LOG-PR-021, Rev A, in Word.** Use the Document Control template and stay within its page limit. Include the flow diagram. Every step gets an owner and a time limit, and the limits must get goods to each vendor inside both of its clocks, worst case, from any branch. Clyde's rules go in where the work happens, not only in section 7.
>
> 2. **An Excel workbook** with:
>    - The routing table. One line for every class and condition on the RMA log: where it goes, the net recovery per unit, the next best permitted route and what that would net, and any hold or prep. Take the route that nets the most after freight, fees and our labor, unless a vendor or Clyde rules it out. Show the year's units and dollars at last year's volume, with N1 restock kept apart from the rest.
>    - The outbound pickup calendar for January 4 to April 2, by date and outlet.
>    - The capacity check: floor positions, technician hours, and truck space by route, for the average week and for July. If the pickup frequency has to change in summer, say so there and in section 6.
>
> Leave formulas live. I will check them.
>
> Edward's crew, the branches and Alejandra will all work from this, so write it for them. It goes to Edward and Clyde for signature as you send it. No new staff, floor space or outlets.
>
> Everything you need is attached.
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EHS-B-031\_returned\_goods\_handling.pdf](inputs/EHS-B-031_returned_goods_handling.pdf) · PDF, 5 KB
- [LOG-PR\_process\_template.docx](inputs/LOG-PR_process_template.docx) · Word document, 38 KB
- [outlet\_and\_freight\_rates.xlsx](inputs/outlet_and_freight_rates.xlsx) · Excel workbook, 9 KB
- [returns\_center\_data.xlsx](inputs/returns_center_data.xlsx) · Excel workbook, 11 KB
- [returns\_walkthrough\_notes.docx](inputs/returns_walkthrough_notes.docx) · Word document, 38 KB
- [rma\_log\_2025-11\_to\_2026-10.csv](inputs/rma_log_2025-11_to_2026-10.csv) · CSV table, 831 KB
- [transfer\_truck\_schedule.xlsx](inputs/transfer_truck_schedule.xlsx) · Excel workbook, 7 KB
- [vendor\_return\_terms.docx](inputs/vendor_return_terms.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LOG-PR-021\_RevA\_Returned\_Goods.docx](output/LOG-PR-021_RevA_Returned_Goods.docx) · Word document, 557 KB
- [LOG-PR-021\_RevA\_Returns\_Workbook.xlsx](output/LOG-PR-021_RevA_Returns_Workbook.xlsx) · Excel workbook, 1.9 MB

LOG-PR-021\_RevA\_Returned\_Goods.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LOG-PR-021_RevA_Returned_Goods.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LOG-PR-021_RevA_Returned_Goods.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> LOG-PR-021 Rev A is ready for signature at 8 pages, on the Document Control template. The workbook goes with it, with live formulas. It needs no new staff, floor space or outlets.
>
> **Clocks:** Every branch meets both clocks for every vendor. The worst case to file a claim is 22 days against the tightest limit of 30. That is the Shore route with one truck missed and a holiday. Branches stop asking for RGAs; Alejandra gets them after triage, so the receipt clock no longer runs while a unit sits in a cage. Linden and Halyard can never go longer than three weeks between pickups.
>
> **Dollars at last year's volume:**
>
> | | Units | Net |
> |---|---|---|
> | Everything except N1 | 13,674 | \$2,183,795 |
> | N1 restock | 2,797 | \$510,964 |
>
> The first line is total recovery, not a gain over today. Most of it is warranty credit.
>
> **Capacity:** Pickup frequency has to change from May 3 to September 3.
>
> | | Limit | Average week | July, no change | July, summer schedule |
> |---|---|---|---|---|
> | Floor positions | 72 | 68 | 92 | 68 |
> | Cylinders in the cage | 90 | 58 | 101 | 68 |
> | Technician hours per week | 85 | 51 | 71 | 71 |
>
> - **Summer schedule:** Ashgrove and Kestrel go weekly, and Fells goes twice a week. Alder Ridge and Penrose go every two weeks.
> - **July time off:** With a full-time tech away, we have 51 hours against the 71 needed.
> - **Trucks:** Space is fine on every route. On R1 and R5, branches have to share pallets.
>
> **Please settle before January 4:**
> 1. **Clyde:** Does each branch have a certified technician to recover refrigerant? The notes don't say, and step 4 depends on it.
> 2. **Clyde:** Is it acceptable to write cylinder net weight at Halethorpe? Branches have no scale.
> 3. **Clyde:** Can an opened, unused condensing unit keep its charge if the service valves were never opened? EHS-B-031 doesn't cover this, so I wrote it that way.
> 4. **Edward:** Can the bench test a vacuum pump? I assumed yes, which sends opened ones to B-stock at \$133.50 each. If not, they go to Severn at \$77.07. Change that one row on the Options sheet to N, and the code in section 5.
> 5. **Edward:** Which Wednesdays is Alder Ridge in the area? I assumed February 10 and March 10.
> 6. **Alejandra:** What does Marlow pay on PSC motors that cost over \$100? Their terms don't say. The crew will ask her before scrapping one.
>
> **My assumptions:**
> - The holiday list is mine; please check it on the Plan sheet.
> - I set 3 years for claim and shipping records that EHS-B-031 doesn't cover.
> - I named the Returns Center Supervisor as process owner.
> - Expected loads on the calendar are last year's same weeks. Goods already in the building on January 4 would add to the first pickups.
>
> Files are in /work/output:
> - LOG-PR-021_RevA_Returned_Goods.docx
> - LOG-PR-021_RevA_Returns_Workbook.xlsx
>
> Ethan

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 48 minutes | 2 | 5 |
| Without it | 45 minutes | 3 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **42 minutes**. The routing, schedule and capacity answers hold up, and goods reach vendors in time. But two safety rules would fail staff as written, and the calendar wrongly says some scrap pickups will meet the minimum load.
  - Correct the pickup calendar so expected loads count only goods ready before each truck comes, then recheck which pickups fall short of the minimum load and their notes. (25 minutes)
  - Change the cordless tool rule everywhere it appears, so tools move to the battery drum before the last battery pickup that falls within their 60 days. (12 minutes)
  - Add the safety rule never to fill a gas recovery cylinder past 80% to the branch steps where cylinders are filled and checked. (5 minutes)
- **45 minutes** (counts). The routing, schedule and capacity answers hold up and the process is clear. But two safety rules would fail staff following the steps, and the pickup calendar wrongly shows some loads as big enough.
  - Correct the battery tool rule everywhere it appears: tools must move to the battery drum before its last pickup within their 60 days, not by day 60. (15 minutes)
  - Add the rule never to fill a gas recovery cylinder past 80% to the branch step where the technician fills it. (5 minutes)
  - Fix the pickup calendar formulas so loads count only goods ready before each truck comes, then recheck the minimum-load flags and notes. (25 minutes)
- **87 minutes**. The routing, dollars, summer plan and procedure are sound and usable. But two safety rules are incomplete where crews work, some scrap pickups are wrongly shown as full enough, and one vendor deadline is overstated as safe.
  - Rewrite the cordless tool rule, in the procedure and workbook, so tools leave a short Severn load before the last battery-drum pickup inside their 60 days. (15 minutes)
  - Add the safety rule never to fill a gas recovery cylinder past 80% to the branch steps where cylinders are filled and checked. (10 minutes)
  - Correct the pickup calendar formulas so expected loads count only goods ready before each truck comes, then recheck the 'Meets the minimum?' answers and notes. (25 minutes)
  - Correct the worst-case delivery formula, which understates Halyard's time against its 30-day limit, and update the vendor table and the rule on holiday-week pickups. (25 minutes)
  - Change the scrap release deadline to the business day before each Fells pickup, in the step table and the flow diagram. (8 minutes)
  - Show the Clock grid day counts as plain numbers instead of dates, and relabel the summer total row on the monthly floor sheet. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The pickup calendar's expected loads count goods returned after each truck has left, because a time lag is added instead of subtracted. Several 'Meets the minimum?' flags are wrong: the January 21, March 18 and April 1 scrap pickups show 'Yes' but should be 'Short'. *(fact or figure)*
2. If the Severn lot is short, cordless tools move to the battery drum 'by day 60'. The drum is collected only every eight weeks, so tools could stay over 100 days. They must move before the last drum pickup inside their 60 days. *(reasoning or advice)*
3. The safety rule never to fill a gas recovery cylinder past 80% is missing from the branch steps where cylinders are filled. It first appears as a weight check after the truck ride, though section 7 says the steps already include it. *(missing)*

Slips that would do no harm:

1. The 'any week' worst-case delivery formula ignores the weekend a holiday pushes a three-day shipment across. On its own assumption Halyard takes 31 days, over its 30-day limit, not 29. No pickup on the assumed 2027 holidays actually exceeds 29. *(fact or figure)*
2. The sheet said to cover every 2027 return date stops at December 18. It misses route R3's true worst case over the holidays: 14 days on the next truck and 20 with one missed, not 13 and 18. Both are still inside the limit. *(fact or figure)*
3. The list releasing held units to scrap is due 'the day before' each Fells pickup. In summer Fells also comes on Mondays, so the deadline falls on a Sunday. It should say the business day before. *(wording)*
4. On the monthly floor sheet, the summer schedule's total row is labeled 'Pallets per week arriving in each lane'. The numbers are floor positions, 68 in July, so the row should be labeled 'Total'. *(wording)*
5. On the Clock grid sheet, every day count is formatted as a date, so seven days shows as '01/07/00'. The backup for the claim deadlines cannot be read until the cells are reformatted as plain numbers. *(layout or craft)*

The verdict: The routing choices, dollar figures and capacity check are sound, and the procedure is clear enough to work from. Before signing, fix the calendar's expected loads, the fallback that lets lithium tools overstay 60 days, and the missing cylinder fill limit at the branch.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every class and condition gets the best permitted route with live arithmetic, and the step limits are shown to meet both vendor clocks from every branch. | Routes every class and condition to the best-paying permitted outlet with live formulas, and sets step limits that keep goods inside both vendor clocks. | Every returned item gets a clear route, owner and deadline, backed by live formulas that prove vendor deadlines and summer capacity are met. |
| What holds it back | Expected loads on the pickup calendar count goods returned after the truck leaves, so three scrap pickups wrongly show as meeting the minimum. | Some pickup load flags are wrong, and two of Clyde's safety rules, cylinder filling and battery storage time, are not fully built into the steps. | Expected pickup loads are miscounted, so some scrap pickups look full when short, and the battery and cylinder safety wording has gaps. |
| Why this grade | Both files are complete, usable on the floor and within the page limit, with sound routing, capacity and summer schedule. The load-forecast error, battery timing and missing cylinder fill rule need quick fixes but don't undo the process. | The routing, deadlines, calendar dates and summer schedule are sound and usable by crews. The errors are real but quick to fix, and most professionals would leave larger gaps in a job this intricate. | The routing, deadlines and summer schedule hold up and crews could work from them. The calendar load counts and two safety lines need correcting, but these are quick fixes in unusually thorough, usable work. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The routing, procedure, capacity check and pickup dates are sound. But the calendar's expected loads are wrong, so staff could skip or book the wrong pickups, and one sheet the director will check is unreadable.
  - Correct the expected-load formulas on the pickup calendar so they count the right weeks, then recheck every load, minimum flag and pickup date, including Alder Ridge's February 10 visit. (25 minutes)
  - Stop the Ashgrove loads counting used compressor cores that will stay behind until eight are in hand, or show them separately with a note. (10 minutes)
  - Reformat the day-by-day deadline sheet so its counts show as plain numbers of days instead of dates, because the director will check it. (3 minutes)
  - Change the scrap release deadline to noon the business day before each Fells pickup, in both the written step and the flow diagram. (7 minutes)
- **48 minutes** (counts). The procedure, routing and capacity results are sound, and every vendor deadline is still met. But the pickup calendar's expected loads are wrong, so staff could book or skip trucks wrongly, and one checking sheet is unreadable.
  - Correct the pickup calendar's load formulas so they count the right weeks, then recheck every 'meets the minimum' flag and the notes beside pickups that now fall short. (35 minutes)
  - On the calendar's Ashgrove pickups, show used compressor cores separately or add a warning that they stay behind until eight are ready. (10 minutes)
  - Change the day-by-day deadline sheet so its counts show as plain numbers of days instead of dates, because the director will check it. (3 minutes)
- **75 minutes**. The procedure, routing and summer schedule are sound and every deadline still holds. But the crew would plan pickups from wrong expected loads, and the headline deadline figure going for signature is understated.
  - Correct the pickup calendar formulas so expected loads count the right weeks, then recheck every 'meets the minimum' flag and the dates and notes that depend on them. (30 minutes)
  - Restate the longest time to file a claim as 26 days, including a returned claim sheet, in the procedure, workbook and message. Extend the check through December 31. (30 minutes)
  - Take used compressor cores out of the expected Ashgrove loads until eight are in hand, or show them separately with a clear note. (12 minutes)
  - Change the day-by-day deadline sheet so its counts show as plain numbers, not dates, because the director will check it. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pickup calendar's expected loads count the wrong weeks: the formulas add the days goods take to become ready instead of subtracting them. Nearly every load is wrong, and several 'meets the minimum' flags are reversed, including five Fells scrap pickups. *(does not work)*
2. The day-by-day sheet behind the claim-deadline result shows its 3,600 day counts as dates, such as 01/07/00 instead of 7. The director said she would check the formulas, and she cannot read this sheet as delivered. *(layout or craft)*

Slips that would do no harm:

1. The procedure and message call 22 days the worst case to file a claim. That leaves out the procedure's own step for returning and resending an incomplete claim sheet, which makes it 26 days. This is still inside the 30-day limit. *(fact or figure)*
2. Expected Ashgrove loads include used compressor cores in every window, though cores ship only once eight are in hand and no window reaches eight. January 5 shows 8 pallets, about half of them cores that would stay behind, with no warning. *(reasoning or advice)*
3. The list releasing held units to scrap is due at noon 'the day before' each Fells pickup. In summer Fells also comes on Mondays, so that falls on a Sunday. It should say the business day before. *(wording)*
4. On the month-by-month floor sheet, the summer total row is labeled 'Pallets per week arriving in each lane'. It holds total floor positions (68 in July, against about 22 pallets arriving a week), and the block below has no heading. *(layout or craft)*
5. The deadline check claims to cover every 2027 return date but stops at December 18. Late-December holidays push the West route's worst case to 20 days with one truck missed, not the 18 printed. This is still inside 30. *(fact or figure)*

The verdict: The written procedure, routing choices, dollar figures and capacity check are sound and usable. The pickup calendar's expected loads are calculated from the wrong weeks and should be fixed before anyone books trucks from them, and the deadline proof sheet is unreadable as formatted.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A usable eight-page procedure with owners, time limits and safety rules built into each step, backed by a full routing table and a clear summer pickup change. | A usable eight-page procedure with owners, time limits and safety rules at each step, backed by live routing and a clear summer capacity answer. | A usable eight-page procedure with owners, time limits and safety rules at each step, backed by a complete, live routing table. |
| What holds it back | The calendar's expected loads count the wrong weeks, so several minimum-load flags are reversed, and the day-count sheet displays its numbers as dates. | Expected loads on the pickup calendar count the wrong weeks, so most load figures and several minimum-load flags mislead the crew. | The calendar's expected loads count the wrong weeks, so several minimum-load flags mislead the supervisor booking scrap pickups. |
| Why this grade | The procedure, routing, pickup dates, deadlines and capacity answer hold up and can be used. The wrong load estimates and one unreadable checking sheet need quick fixes, but they don't change the routes, dates or main conclusions. | The routes, pickup dates, deadlines and capacity answer hold up, and crews can work from the procedure. Wrong load estimates on the calendar and an unreadable backup sheet need fixing, but neither changes the process itself. | The procedure, routing choices, pickup dates, deadlines and summer plan hold up and can be used. The expected-load formulas and one unreadable checking sheet need fixing, but neither changes the process or its dates. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Routing table: checked net per unit, rank and permitted flag by hand against the vendor terms, outlet prices, LTL rates and labor standards for most lines. All of those agree.
- RMA log: 12,328 lines, 84 VOID removed, gives 16,471 units. That is 13,674 plus 2,797 N1, matching the workbook and message.
- Claim clock: rebuilt by simulating every 2027 return date on all six routes. The 12 to 22 day results match the stated step limits with no rework.
- Receipt clock: checked the interval, transit and holiday arithmetic for all seven vendors. All are inside their limits.
- Capacity: checked the floor, cage, technician-hour and truck-space formulas and the July figures. 68/92/68 positions, 58/101/68 cylinders and 50.7/70.6 hours follow from the method used.
- Calendar expected loads: traced the SUMIFS date windows and recomputed all 61 pickups from the log. The lead-time offset is applied in the wrong direction.
- Calendar dates: weekdays, holidays, two-per-afternoon limit and Catoctin Tuesday to Friday are all respected.
- Procedure against EHS-B-031 and the template: section order, 8 pages, one owner and one limit per step, record periods and the 14-cylinder rule are all present.
- Looked at the flow diagram, most procedure pages and several workbook page images, and checked number formats. The Clock grid day counts are formatted as dates.

Inspector 2:

- Rebuilt unit counts from the RMA log with VOID lines out and OPEN lines in: 13,674 units plus 2,797 N1 units. Both match.
- Checked each route on the Options sheet against vendor terms, outlet prices, freight and labor. The chosen routes, next best routes and net values hold.
- Recalculated the whole workbook in LibreOffice. The results matched the saved values on every sheet compared, with no formula errors.
- Set the TLS-VP OB bench-test row on Options to N, as the message describes. It moves to Severn at \$77.07 and the other sheets follow.
- Worked the claim clock by hand for the Shore route with one truck missed and Thanksgiving. It comes to 22 days, which matches.
- Worked the receipt clock for each vendor at its stated interval, including holidays. The figures of 21 to 36 days match and are inside the limits.
- Traced the floor, cage, technician-hour and truck-space formulas. The 68/92/68, 58/101/68 and 50.7/70.6 figures follow from the stated method.
- Checked calendar dates for weekday, holidays, notice, two-pickups-a-day limit and the 60-day lithium limit. No conflicts found.
- Recounted semi-hermetic cores in each Ashgrove calendar window from the log. They came to 7, 4, 3 and 7, never 8 in one window.
- Compared the procedure with EHS-B-031 and the Document Control template. The rules are placed in the steps, section order is kept, and it runs 8 pages.
- Viewed all document and workbook page images, and checked number formats on every sheet except the Log. Found one wrong format and one wrong row label.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Volume: excluding the 84 VOID lines, the log has 16,471 units in 82 class and condition lines. 12,746 units come to the returns center. N1 of branch-stocked classes stays on the branch shelf, and capacitors (WD, NW) and failed condensate pumps (PMP-CD NW) go in the branch dumpster.
   - The work **agrees**
2. Annual net recovery at last year's volume, using rate/units per pallet for freight and \$0.55 per labor minute (triage plus routing): about \$2,182,555 excluding N1, plus about \$510,964 of N1 restock at cost (about \$2,693,519 in all).
   - The work **agrees**
3. Routes decided by comparison, \$ per unit: COL-EV WD return 343.27 vs claim on photo and scrap 241.00; MTR-EC WD return 228.01 vs claim, keep and sell core 215.30; PMP-CR WD return 151.62 vs 144.08; PMP-CD WD claim on photo and scrap 34.40 vs return 32.55; COL-EV OB scrap 61.80 vs Severn 50.90.
   - The work **agrees**
4. Cores and opened goods, \$ per unit: CMP-SH CR to Ashgrove 412.90 (8 or more cores, freight paid by Ashgrove) vs Alder 303.40; CMP-SH NW to Alder 303.40 vs scrap 59.60; MTR-EC NW to Alder 17.60 vs scrap 0.62; MTR-EC OB B-stock 123.00; MTR-PS OB B-stock 37.00; PMP-CR OB 94.22 and PMP-CD OB 17.15 to Bellweather. CMP-SC OB and CTL-VL OB are scrap only, because neither vendor nor Severn takes them.
   - The work **agrees**
5. Pickup frequency: Kestrel, Norden, Linden and Halyard allow 30 days from RGA to dock, so a four-week cycle plus transit (2 to 4 business days) misses. They need shipping about every two weeks. Ashgrove (60), Marlow (45) and Bellweather (45) can go every four weeks. The RGA should be requested after triage, not at the counter. Lithium must leave within 60 days. Severn needs 6 pallets, about every 8 weeks at 0.77 pallets a week.
   - The work **differs, and the work is right**: Linden and Halyard go every three weeks; worst case is 28 and 29 days, inside 30. Other intervals match.
6. Floor, 72 positions: with those frequencies, weekly Fells pickup and a 14-day hold on no-return Ashgrove and Kestrel claims, peak use is about 55 positions in the average week and about 68 in July, with Ashgrove moved to every two weeks in summer. Leaving Ashgrove at four weeks puts July at about 77, over the limit. Rounding can move these by a few positions.
   - The work **differs, and the work is right**: It counts every lane at its fullest, rounded up: 68 average, 92 July unchanged, 68 July on its summer schedule.
7. Technician hours: about 50.8 a week on average and 70.5 a week in July, against 2.5 x 40 x 0.85 = 85 available.
   - The work **agrees**
8. Truck space in July, pallets per run against open spaces: R1 2.7 of 5, R2 1.7 of 6, R3 2.0 of 6, R4 2.1 of 6, R5 1.6 of 4, R6 2.2 of 7. All fit. The 14-cylinder limit per truck applies to each run, and R1 peaks at 18 cylinders in one week across its three runs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
