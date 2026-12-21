# Requisition door and dock parts for the week

[All jobs](../../../README.md) › [Repair](../../README.md) › [First-Line Supervisors of Mechanics, Installers, and Repairers](../README.md) › everyday assignment for O\*NET task 2918

> **O\*NET task:** Requisition materials and supplies, such as tools, equipment, or replacement parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill out one parts requisition per vendor, plus a shelf pull list, from open work orders, a shelf count, open purchase orders and a tool want list. |
|:---|:---|
| Employer (invented) | Saluda Door & Dock Service, LLC, Greenville, SC |
| To hand over | Excel workbook: five vendor requisitions and a shelf pull list |
| Time a person needs from scratch | **4 hours** (three estimates: 4, 4, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 2218: Parts requisition, jobs through 11/24 plus restock**
>
> Opened: Thu 11/12/2026, 7:32 AM  
> From: Julie Begay, Office Manager  
> Assigned: Tiffany Bradley, Service Supervisor  
> Priority: High  
> Due: today, 2:00 PM
>
> Tiffany,
>
> I need this week's requisitions. POs go out at 3:00 today. Cover three things:
>
> 1. Parts for every open work order that's ready to order
> 2. Restock from last night's shelf count
> 3. The want list off the board
>
> Use our form, one tab per vendor. Next number is PR-0412, and go up from there. I type the POs straight off your lines, so give me the full vendor part number, quantity, price, charge-to and dates on each one. Springs need wire, inside diameter, length, wind and cones written out. R and L go on separate lines.
>
> Fill in the shelf pull tab too. Linh starts staging this afternoon.
>
> If a part won't be here in time for the job, put that in the notes box on that requisition with the earliest day we could do the work. Amy will call the customer and move it. If a requisition needs Ingrid's signature, say so in the notes. She's in until 2:30. Leave the signature lines blank.
>
> Send back one Excel file, named `PR_2026-11-12.xlsx`.
>
> Attached:
> - `open_work_orders.pdf`
> - `shelf_count_2026-11-11.xlsx`
> - `open_pos_2026-11-12.csv`
> - `want_list_off_the_board.eml`
> - `vendor_price_book.xlsx`
> - `requisition_form.xlsx`
> - `how_we_order.docx`
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [how\_we\_order.docx](inputs/how_we_order.docx) · Word document, 37 KB
- [open\_pos\_2026-11-12.csv](inputs/open_pos_2026-11-12.csv) · CSV table, 1 KB
- [open\_work\_orders.pdf](inputs/open_work_orders.pdf) · PDF, 10 KB
- [requisition\_form.xlsx](inputs/requisition_form.xlsx) · Excel workbook, 9 KB
- [shelf\_count\_2026-11-11.xlsx](inputs/shelf_count_2026-11-11.xlsx) · Excel workbook, 8 KB
- [vendor\_price\_book.xlsx](inputs/vendor_price_book.xlsx) · Excel workbook, 17 KB
- [want\_list\_off\_the\_board.eml](inputs/want_list_off_the_board.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PR\_2026-11-12.xlsx](output/PR_2026-11-12.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Julie,
>
> The requisitions are in `PR_2026-11-12.xlsx`: five requisitions, one tab each, plus the shelf pull tab for Linh. Signature lines are blank.
>
> | Req | Vendor | Total with freight | Notes |
> |---|---|---|---|
> | PR-0412 | Palmetto | \$2,093.34 | **Ingrid signs, before 2:30** |
> | PR-0413 | Carolina | \$607.60 | includes \$32 freight |
> | PR-0414 | Tri-State | \$1,214.20 | includes \$85 freight |
> | PR-0415 | Ridgeway | \$601.00 | includes \$145 freight; **late for the job** |
> | PR-0416 | Augusta Road | \$905.95 | no freight charge |
>
> **For Amy**
> - **WO 4483, Poinsett Cabinet, won't make Tue 11/24.** The door section gets here Mon 11/30, so the earliest we could do the work is Tue 12/1. Everything else arrives in time.
> - **Matthew is on two jobs Fri 11/20**, WO 4488 and WO 4495. Please check that he can do both.
>
> **Palmetto operator, WO 4478**
> - I put it on Palmetto at \$84 more. Carolina can't get it here until 11/24, and the job is 11/19.
>
> **Left off on purpose**
> - **WO 4499:** still a quote.
> - **WO 4488 gear reducer:** already on PO 8812, due 11/16.
> - **Tek screws:** six boxes are already on PO 8815.
> - **Raul's laser measure:** Ingrid told him January.
>
> **What I assumed**
> - **Rollers, WO 4474:** the work order gives no count. I figured 14 per door, 28 for the two doors.
> - **Door rubber, WO 4485:** I figured exact door widths, 34 ft total with no trim allowance. The new rolls arrive 11/17 if Tuan wants extra.
> - **Need-by dates:** where a stock line covers a short job, I used the business day before that job.
> - **Requested by:** I put Tiffany's name there, since the ticket is hers.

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

- **Nothing**. I checked part numbers, quantities, prices, freight, dates and shelf pulls against the source files, and they hold up. The late job and the needed owner signature are clearly flagged, so orders can be typed straight from it.
- **Nothing** (counts). Parts, quantities, prices, dates, vendors and freight all match the shop's rules and price book. The late job and the owner's signature are clearly flagged, so orders can be typed straight from it.
- **Nothing**. Parts, quantities, prices, dates, freight and restock sums all match the shop's records and rules. The late job and the owner's signature are flagged. The office manager can type the purchase orders straight from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The five requisitions and the shelf pull list are ready to use. Part numbers, quantities, prices, dates and freight all match the source files. The one late job and the one requisition needing the owner's signature are both clearly flagged.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every part number, quantity, price, wind direction and date checks out against the source files, so the purchase orders can be typed straight from it. | Every part number, quantity, price, charge-to and date checks out against the shelf count, open orders, price book and house ordering rules. | Every part number, quantity, price, date and restock calculation checks out against the work orders, shelf count and price book, including the tricky ones. |
| What holds it back | It never says the unapproved quote and the laser measure were left off on purpose, and one operator description is slightly cut off when printed. | It never says why the quoted job and the laser measure were left off, and one operator description is slightly clipped in print. | It never says what was deliberately left off, such as the unapproved quote, the laser measure and items already on order. |
| Why this grade | This job has many traps: spring sizing, restock math, shared shelf stock, vendor choice and holiday lead times. I rechecked them and found no errors. Most experienced supervisors would miss at least one under a same-day deadline. | The office manager can type purchase orders straight from it. It gets the spring sizes, restock math, vendor switch, late door section and owner signature right, where most busy supervisors would slip on at least one. | The office manager can type orders straight from it. It picks the right springs, spots the late door section, flags the owner's signature and gets all restock sums right, where most busy supervisors would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Part numbers, quantities, prices, freight and dates match the job sheets, shelf count and price book. The late job and the owner's signature are flagged, so purchase orders can be typed straight from it.
- **Nothing** (counts). I checked quantities, part numbers, prices, freight, dates and the shelf list against the source files, and they hold up. The late job and the needed owner signature are clearly flagged, so orders can be typed straight from it.
- **Nothing**. Part numbers, quantities, prices, dates and freight agree with the work orders, shelf count and price book. The late job and the owner's signature are flagged, and assumptions are stated. Orders can be typed straight from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The five requisitions and the shelf pull list are ready to use: parts, quantities, prices, freight and dates all check out. The one late job and the one order needing the owner's signature are clearly flagged. Nothing is wrong with it.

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
| What it does best | Every restock quantity, spring specification, price, freight charge and delivery date I recalculated matches the count sheet, price book and shop rules. | Every spring size, wind, restock quantity, price, freight charge and date checks out against the shop's rules, so purchase orders can be typed straight off. | Every part number, spring spec, restock quantity, price and date checks out, so purchase orders can be typed straight from the lines. |
| What holds it back | Assumptions such as the roller count and exact-width door rubber appear only in the message, not on the forms themselves. | Small presentation slips only: one operator description is cut off in its cell, and the need-by rule for stock covering jobs was interpreted. | Form pages are plain, with small type, and the exact-width door rubber leaves no trim allowance, though the message says so. |
| Why this grade | The office manager can type purchase orders straight from it. It handles the late door section, owner signature, vendor switch and parts already on order correctly, where most busy supervisors would slip on at least one. | I rechecked the parts, quantities, prices and dates and found no errors. It caught the late door section, the owner signature and the slow vendor. Most supervisors working to a 2:00 deadline would miss at least one. | It gets the tricky calls right: spring winds, the operator vendor, restock math, the late door section and the owner's signature. Most supervisors working to a same-day deadline would slip on at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Restock rebuilt in code for every item on the count (on hand, minus pulls, plus open POs, against min, max and multiple): all 20 items due for reorder are there with the right quantities, and nothing extra was ordered.
- Job parts worked out from each work order: all present. WO 4499 (a quote), the WO 4488 gear reducer (on PO 8812), tek screws (on PO 8815) and the laser measure were correctly left off.
- Springs: 20-coil readings give .2625 wire for WO 4471, .3625 for WO 4495 and .250 for WO 4497. Inside diameter, length, wind, cones, separate R and L lines, and prices of \$52.60, \$140.44 and \$32.08 all check.
- WO 4478 operator: 3-phase, 14 ft rail. Carolina's 8 business days lands 11/24, after the 11/18 need-by, so Palmetto at \$1,126 is right and the \$84 difference is right.
- Part numbers, descriptions, units and prices compared with the price book: no differences.
- Requisition totals recalculated: \$2,093.34, \$607.60, \$1,214.20, \$601.00 and \$905.95, all correct. Freight charges and the one Ingrid signature flag are right.
- Due-in dates counted in business days with 11/26 and 11/27 closed: all correct. The WO 4483 section is due 11/30, so 12/1 is the earliest work day.
- Need-by dates and charge-to (STOCK, work order or SHOP) checked against the ordering rules: correct.
- Want list: winding bars, Type IA fiberglass ladder, 5.0 battery, SDS-plus bit and lock are ordered. Large gloves are covered by restock, and XL gloves are on the pull list.
- Shelf pull tab: needed, pull-now and still-to-come counts, bins, job order and requisition numbers are correct. The earlier job gets the short stock.
- Form compared with the blank: labels and formulas are intact, signature lines are blank, and the file name and numbering are as asked.
- Page images viewed: all tabs are readable, with no overlaps and no missing content.
- Message claims checked against the files, including Matthew's two jobs on 11/20 and 14 rollers per 6-section door: all true.

Inspector 2:

- Worked out parts for all 11 approved work orders independently: springs by 20-coil gauge (.2625, .3625, .250), 28 rollers, 6 bumpers with 24 anchors, 34 ft astragal, and 4/2/3 perimeter sticks. All match.
- Recalculated restock for all 46 counted items (count, less pulls, plus open POs, against min and max, rounded to vendor multiple). Every order quantity matches and no item is missing or extra.
- Checked every part number, description, UOM, multiple and price against the vendor price book. All match, including spring prices of \$52.60, \$140.44 and \$32.08.
- Re-added extensions, merchandise, freight and totals: \$2,093.34, \$607.60, \$1,214.20, \$601.00 and \$905.95. All correct, and the form formulas are intact.
- Worked out due-in dates from business-day leads with the 11/26-27 closure. All correct, including the Ridgeway section on 11/30 and earliest work day of 12/1.
- Checked need-by dates and charge-to (WO, STOCK, SHOP) against the ordering rules. All correct.
- Checked the Tarrant operator vendor choice: Carolina's 8-day lead lands 11/24, after the 11/18 need-by, so Palmetto at \$84 more is right.
- Checked spring wind: WO 4471 and WO 4495 have R and L on separate lines, and WO 4497 left of center with red cone is right wind. Correct.
- Checked the shelf pull tab: needed, pulled and still-to-come quantities, bins, date order, earlier job first, and req numbers. All correct.
- Checked the want list: every item is ordered, pulled or left off correctly. The ladder is fiberglass Type IA and the laser measure is left off.
- Checked the items left off: WO 4499 is a quote, the WO 4488 reducer is on PO 8812, and tek screws are on PO 8815. Correct.
- Checked notes and signatures: Ingrid flagged on PR-0412 only, late note on PR-0415, signature lines blank.
- Checked the message's claims against the files, including Matthew's double booking on 11/20. All true.
- Looked at all six page images. Everything is readable with no overlaps or cut-off notes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Five requisitions, numbered PR-0412 to PR-0416, one per vendor (any vendor order). Totals with freight: Palmetto 2,093.34 (no freight); Carolina 575.60 + 32.00 = 607.60; Tri-State 1,129.20 + 85.00 = 1,214.20; Ridgeway 456.00 + 145.00 = 601.00; Augusta Road 905.95. Only Palmetto is over \$1,500 and needs Ingrid's signature.
   - The work **agrees**
2. Springs, WO 4471: 20 coils = 5-1/4 in means .2625 wire, 2-5/8 ID, 41 in, 1 in cones. One TS2625-258-R and one TS2625-258-L at 52.60 each. WO 4495: 20 coils = 7-1/4 in means .3625 wire, 3-3/4 ID, 59 in, CN334-125 cones for the 1-1/4 shaft. One TS3625-334-R and one -L at 140.44 each. WO 4497: left of center, red cone, so right wind .250 x 2 x 32, pulled from the shelf (SPR-250-R).
   - The work **agrees**
3. WO 4478 operator: TRV50-3-14 (208V 3-phase, 14 ft rail) from Palmetto at 1,126.00. Carolina's 8 business days lands 11/24, after the 11/18 need-by; Palmetto lands 11/16. It also needs a monitored eye kit (TPE-M), because the old 2-wire eyes will not support one-touch close.
   - The work **agrees**
4. WO 4483 bottom section 3200-B122-24W-S, 456.00, is due 11/30 (10 business days, closed 11/26-27). It misses the 11/24 job; earliest work date is Tue 12/1. No astragal is ordered with it. Bottom brackets come off the shelf.
   - The work **agrees**
5. Other job-charged lines: WO 4495 C316-14 x1 and BRG-125 x1; WO 4485 perimeter seal PS-14 x4, PS-12 x2, PS-10 x3. SHOP lines: WB12-18 x1, LAD-F8-IA x1, BAT18-5 x1, SDS-34-12 x1 (need by 11/18), LOK-RED x1. No laser measure.
   - The work **agrees**
6. Restock, Palmetto: R2S-10B-SS 75, R3S-10B-SS 20, H14-2 30, H14-3 20, C18-12 4, BB-2C 3, BRG-100 9, TS2500-200-R x 32 in 2 at 32.08. Carolina: TPE-M 4, TX-3B 5, RX-24 1. Tri-State: B410-14 10, AST-T4 150 ft, DLR-CH 2, DL-LEDH 2, HF-DK1 4 gal. Augusta Road: WA-34-512 60, LUB-11 36, GLV-A4-L 24, TWL-200 2. Each is max less (count - pulls + open stock POs), rounded up to the vendor multiple.
   - The work **agrees**
7. Not ordered: nylon rollers, 10 ft cable sets and tek screws (open POs 8809 and 8815 bring them above min); anything for WO 4488 (reducer on PO 8812) or WO 4499 (quote not accepted).
   - The work **agrees**
8. Shelf pull shortages: 2 in steel rollers need 28 (14 per door on two 6-section doors), 24 on shelf, 4 to come; bumpers need 6, 2 on shelf, 4 to come; astragal needs 34 ft, 22 on shelf, 12 to come; lube needs 6, 5 on shelf, 1 to come; monitored eyes need 2, the one on the shelf goes to WO 4490 (11/17) and WO 4478 waits for the order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
