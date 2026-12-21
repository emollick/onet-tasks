# Requisition materials for a water main replacement

[All jobs](../../../README.md) › [Construction](../../README.md) › [First-Line Supervisors of Construction Trades and Extraction Workers](../README.md) › everyday assignment for O\*NET task 11429

> **O\*NET task:** Order or requisition materials or supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a final material list into vendor purchase requisitions and a storeroom reservation for an in-house water main crew's next job. |
|:---|:---|
| Employer (invented) | Raccoon Valley Utility District, Knoxville, TN |
| To hand over | Excel workbook with three purchase requisitions and a storeroom reservation form |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> For: Gabriel Ivanova, Construction Crew 2
>
> Gabriel,
>
> Today's my last day on Crew 2 before I move over to inspection, so Tillery Hollow is yours. Job 26-114, the 8" replacement. Sorry about the pile!
>
> The one thing I didn't get to is the material order. Brittany's list is final (Rev 2, I walked it with her and the culvert bends are in there). It needs to turn into requisitions, one per vendor, on Andrea's PR-7 form, plus the SR-2 so Wayne can set aside what we're taking out of the storeroom. Andrea wants it all by noon Tuesday the 15th so the POs get out before everybody disappears for Christmas.
>
> Stuff to know, in no order:
>
> - Wayne ran the stock report yesterday. It's good, he counted the big items Monday.
> - Hydrants are already bought. Don't order them again.
> - Andrea and Ridgeline both sent emails this week. Read those before you price anything.
> - Pipe goes straight to the job. We've got the gravel lot at Tillery Hollow Baptist, 4180 Tillery Hollow Road, 37918. Put yourself down as the contact, you've got my old crew phone, 865-555-0136. Everything else goes to Wayne.
> - The dates are on the second tab of Brittany's list. The 1/13 one matters most, the tap is first thing we do.
> - I stuck in the last one I did, for Harbin Lane, so you can see how Andrea likes them filled out. Her blank forms are there too. Just copy the tab for each vendor.
>
> So what she needs is one Excel workbook: a filled-out PR-7 tab for each vendor and the SR-2 tab. Date it the 15th and mark who has to sign each one. Leave the signatures blank, Lawrence will walk them around.
>
> I'm only down the hall after this. Coffee's on me once the first stick is in the ground.
>
> Jerry  
> 12/11

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-114\_Material\_List\_Rev2.xlsx](inputs/26-114_Material_List_Rev2.xlsx) · Excel workbook, 10 KB
- [Bid\_26-03\_Award\_Schedule.xlsx](inputs/Bid_26-03_Award_Schedule.xlsx) · Excel workbook, 14 KB
- [Example\_PR-7\_Job\_26-109\_Ridgeline.pdf](inputs/Example_PR-7_Job_26-109_Ridgeline.pdf) · PDF, 34 KB
- [Forms\_PR-7\_SR-2\_blank.xlsx](inputs/Forms_PR-7_SR-2_blank.xlsx) · Excel workbook, 10 KB
- [Holston\_price\_and\_holiday\_notice.eml](inputs/Holston_price_and_holiday_notice.eml) · email, 2 KB
- [Purchasing\_Procedure\_P-4.docx](inputs/Purchasing_Procedure_P-4.docx) · Word document, 38 KB
- [Ridgeline\_8in\_valve\_delay.eml](inputs/Ridgeline_8in_valve_delay.eml) · email, 1 KB
- [storeroom\_stock\_2026-12-10.csv](inputs/storeroom_stock_2026-12-10.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-114\_PR-7\_and\_SR-2.xlsx](output/26-114_PR-7_and_SR-2.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The workbook is ready for Andrea: three PR-7 tabs and the SR-2, all dated 12/15. Signatures, signature dates, PO numbers and Wayne's "Entered by" box are blank.
>
> | Requisition | Total | Who signs |
> |---|---|---|
> | Holston Waterworks Supply | \$101,031.25 | Alice Howard, General Manager |
> | Ridgeline Municipal Supply | \$17,335.60 | Jamal Mensah, Operations Manager |
> | Tellico Contractor Supply | \$2,847.49 | Lawrence Carpenter, Construction Superintendent |
>
> **Walk Holston around first.** General Manager approval means Purchasing takes 5 working days to issue the PO, not 3. If it's complete on Tuesday the 15th, the PO goes out Tuesday 12/22. Holston needs it by 12/23 to deliver the week of 1/11, so there is one day of slack. If Andrea doesn't count it complete until it's signed, Alice has to sign by Wednesday the 16th.
>
> **How I handled the judgment calls**
> - **8" gate valves:** These are split three ways because Ridgeline can't deliver any until 2/9.
>   - Phase 1: one comes from stock and two from Holston, the secondary vendor, at \$1,578 each.
>   - Phase 2: two stay with Ridgeline at \$1,496 each. They need that PO by 1/8.
> - **Tapping sleeve:** I used the 13.10–13.50 size, B-9, to fit the 13.20" pothole measurement.
> - **Copper:** The 3/4" is at the new \$5.61/ft that Andrea accepted. The 1" all comes from stock.
> - **Stock:** I left allocated material, the emergency minimums and the stock replenishment orders alone. Phase 1 got first call on what was available.
> - **Hydrants:** They are not reordered. A line at the bottom of the SR-2 asks Wayne to hold the three due in 1/6.
> - **Phase 2 pipe:** It is marked for delivery 2/23 or 2/24, not earlier, because of space at the church lot.
> - **Freight:** It is zero on all three, since every delivery clears the vendor's prepaid minimum. That depends on the vendors shipping each date's material together.
>
> **Two things to know**
> - Full packs leave some extra, mainly about 730 ft of tracer wire, 500 ft of marking tape and 120 ft of poly wrap.
> - The stock pipe (160 ft of 8" and 140 ft of 6") is in Wayne's yard. I assumed Crew 2 hauls it to the church lot.
>
> Files are in output/:
> - 26-114_PR-7_and_SR-2.xlsx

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

- **Nothing**. Quantities, stock pulls, prices, vendors, dates, freight and signers all match the list, stock report, emails and purchasing rules. The late valves are moved to the second supplier with the reason given. It can go to Andrea.
- **Nothing** (counts). Quantities, stock pulls, prices, vendors, dates and signers all match the list, stock report, emails and purchasing rules. The late valves went to the backup vendor with the reason given. It can go to purchasing as is.
- **Nothing**. Quantities, stock pulls, prices, dates, freight and approval levels all match the material list, stock report, emails and purchasing rules. The delayed valves are handled correctly, and the forms are ready for signature.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to send. Quantities, prices, dates, signers and storeroom reservations all match the source files, and it correctly handles the copper price change, the delayed valves and the hydrants already bought. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every stock deduction, pack rounding, price, vendor choice and approval level checks out against the procedure, stock report and this week's emails. | Every quantity, pack size, price, date and approver is right, including moving the two urgent 8" valves to the secondary vendor with the reason given. | Every quantity, price, pack size, stock deduction and approval level checks out, including the delayed valves moved to the second vendor with the reason stated. |
| What holds it back | Notes boxes are dense running text, and approvers are marked by title only, so key dates take a careful read to pick out. | The Holston notes are a dense block, and they do not say that the General Manager's five-day turnaround leaves only one day before the cutoff. | The notes boxes are dense, so the critical December 23 order deadline sits in a block of small text. |
| Why this grade | Orders the right amounts from the right vendors at current prices, works around the delayed valves, and flags the pre-Christmas order deadline. Most experienced supervisors would slip on at least one of these many small rules. | I recalculated every line against stock, the material list and the price notices, and all of them hold. It avoids each trap in the files, where most experienced supervisors would slip at least once, and can go straight for signature. | The forms can be signed as they stand. They catch the traps most people would miss at least one of: emergency stock, the copper price rise, late valves, the pipe lot limit and who must sign. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, stock deductions, prices, dates, vendors and approval levels all agree with the material list, stock report, emails and purchasing rules. The forms are complete, with signatures left blank as asked, so they can go to Andrea.
- **Nothing** (counts). I checked quantities, stock, prices, vendors, dates, freight and approvals against the files, and they hold up. The delayed valves and new copper price are handled correctly. The forms are ready for signatures.
- **Nothing**. Quantities, stock deductions, pack rounding, prices, dates, freight and approval levels all match the source files. The delayed valves and new copper price are handled correctly. The forms can go to Andrea and out for signature as they are.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three purchase requisitions and the storeroom reservation are ready to send. Quantities, prices, vendors, dates and signers all match the source files, the delayed valves and the copper price change are handled correctly, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every quantity, price, vendor split and approval level checks out, including the delayed 8-inch valves and the correct tapping sleeve. | Every stock, pack-size, price and vendor decision checks out, including splitting the delayed 8-inch valves between stock, Holston and Ridgeline. | Every quantity, price, stock pull and approval level checks out, including the delayed valves split correctly between stock, the secondary vendor and the primary. |
| What holds it back | The notes boxes are dense, and hauling the stock pipe to the church lot is left as an assumption rather than arranged. | The vendor notes are dense blocks of text, and who hauls the stock pipe to the church lot is left as an assumption. | The notes boxes on the Holston and Ridgeline forms are dense, so a vendor or buyer must read closely to find each instruction. |
| Why this grade | The forms can go to Purchasing as they are. Stock, pack sizes, new copper price, valve delay and signers are all handled correctly, and the message flags the tight Holston deadline. Most people would slip somewhere. | All four forms are ready to sign, with correct quantities, prices, dates and approvers. It avoids the traps most busy supervisors would trip on at least once, and warns that the largest order has one day of slack. | The order forms can be signed as they stand. Stock, pack sizes, new copper price, late valves and delivery dates are all handled correctly, and it warns which form must be signed first. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Computed available stock (on hand less allocated less emergency minimum) for all 39 list items and compared it with the SR-2 and PR-7 quantities: every line matches. Phase 1 gets stock first, and bid quantities are rounded up to full packs.
- Compared every PR-7 line with the award schedule for stock number, part number, description, unit and price: all match. The 3/4" copper is correctly at the accepted \$5.61/ft.
- Re-added the extensions and totals: Holston \$101,031.25, Ridgeline \$17,335.60, Tellico \$2,847.49. All are correct and the formulas cover all lines.
- Checked approvals against P-4 section 4: General Manager, Operations Manager and Superintendent are each marked on the right requisition.
- Checked object codes by bid section, needed-by dates against the Schedule tab, and JOB/YARD codes: all correct.
- 8" gate valve split: 1 from stock, 2 from Holston for Phase 1 with the reason in the notes, and 2 from Ridgeline for Phase 2. This fits the delay email and P-4.
- Tapping sleeve: B-9 (13.10 - 13.50) is the right size for the 13.20" measured OD.
- Freight: worked out the value of each delivery date for each vendor. All exceed the prepaid minimums, so zero freight is right.
- PO timing: 5 working days from 12/15 is 12/22, and signing by 12/16 still gives 12/23. The other lead times, including the 12-day sleeve and 20-day setters, also fit.
- SR-2 stock numbers, descriptions, bins and units match the stock report. Hydrants are not reordered and PO 27-0388 is cited correctly.
- Vendor numbers, agreement numbers, addresses, contacts, phones, church lot address and delivery hours match the inputs.
- Viewed all four page images: each form fits one page, the notes are readable, and signatures and PO numbers are blank as asked.
- Checked the message's claims (leftover quantities, dates, prices, totals, signers) against the files: all hold.

Inspector 2:

- Recomputed available stock (on hand less allocated less emergency minimum) for all 39 list items and applied it to Phase 1 first: every SR-2 quantity matched
- Recomputed the balance to buy by phase, rounded up to full packs: every PR-7 quantity matched, including copper 1,000 ft, adapters 20, tracer wire 3 spools, tape 2 rolls and paint 3 cases
- Checked bid item, stock number, part number, description, unit, price and object code on every PR-7 line against the award schedule: all correct, with 3/4" copper at the accepted \$5.61
- Recalculated extensions and totals: Holston \$101,031.25, Ridgeline \$17,335.60, Tellico \$2,847.49, all correct
- Checked the approval tier for each total: General Manager, Operations Manager and Construction Superintendent are marked correctly, with signatures and PO numbers blank
- Checked the 8" gate valve split: 1 from stock, 2 from Holston as secondary at \$1,578, 2 from Ridgeline at \$1,496 for Phase 2, consistent with the delay email
- Checked the tapping sleeve: B-9 (13.10 - 13.50) fits the measured 13.20" OD
- Checked needed-by dates against the Schedule tab, weekdays, yard receiving days, vendor closures and lead times: all workable
- Worked the PO timing: complete 12/15 plus 5 working days is 12/22, and signing by 12/16 gives 12/23, as the message says
- Checked freight by delivery date: every delivery clears its vendor's prepaid minimum, so zero freight is right
- Checked SR-2 descriptions, bins and units against the stock report: all match, and hydrants are not reordered
- Checked the message's overage figures (730 ft wire, 500 ft tape, 120 ft poly wrap): correct
- Viewed all four page images: no cut-off or overlapping text, and all notes are visible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Holston Waterworks Supply requisition totals \$101,031.25 on 13 lines, freight \$0; over \$50,000, so the General Manager signs. It includes 8 in. pipe at \$36.15: 1,100 LF for 1/13 (1,260 less 160 ft available stock) and 1,160 LF for 2/24, delivered to JOB.
   - The work **agrees**
2. Ridgeline Municipal Supply requisition totals \$17,335.60 on 22 lines (\$7,169.10 for 1/13 and \$10,166.50 for 2/24), freight \$0; the Operations Manager signs.
   - The work **agrees**
3. Tellico Contractor Supply requisition totals \$2,847.49 on 6 lines, freight \$0; the Construction Superintendent signs. 29 meter boxes for 2/3 (\$2,066.25) and small supplies for 1/13 (\$781.24: 3 wire spools, 1 box connectors, 2 tape rolls, 1 case lube, 3 cases blue paint).
   - The work **agrees**
4. 8 in. gate valves: 5 needed, 1 from stock (4 on hand - 1 allocated - 2 minimum). The other 2 for Phase 1 go to secondary vendor Holston at \$1,578.00 because Ridgeline cannot deliver until 2/9; the 2 for Phase 2 stay with Ridgeline at \$1,496.00. The reason is noted on the Holston requisition.
   - The work **agrees**
5. 3/4 in. copper: 1,070 LF less 100 available = 970, rounded up to 10 coils = 1,000 LF at the accepted notice price of \$5.61 = \$5,610.00, not the schedule's \$5.28.
   - The work **agrees**
6. Tapping sleeve is bid item B-9 (TS1310-08, OD range 13.10-13.50, \$1,412.00), because the existing 12 in. main measured 13.20 in. OD.
   - The work **agrees**
7. Not purchased: hydrants (3 already on PO 27-0388) and items fully covered by available stock: 6 in. pipe, 6 in. locking gaskets, 8x6 reducer, 6 in. MJ gasket and bolt sets, 1 in. corporation stops, 1 in. copper, 1 in. adapters, chlorine tablets.
   - The work **agrees**
8. SR-2 reserves available stock (on hand - allocated - emergency minimum), Phase 1 first: for example 160 ft of 8 in. pipe, 140 ft of 6 in. pipe, 16 of the 8 in. restraints, 8 of the 6 in. restraints (7 Phase 1, 1 Phase 2), 8 of the 3/4 in. corporation stops, 3 of the 3/4 in. meter setters and 2 meter boxes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
