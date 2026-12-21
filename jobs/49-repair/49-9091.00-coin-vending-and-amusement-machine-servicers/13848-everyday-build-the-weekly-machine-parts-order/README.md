# Build the weekly machine parts order

[All jobs](../../../README.md) › [Repair](../../README.md) › [Coin, Vending, and Amusement Machine Servicers and Repairers](../README.md) › everyday assignment for O\*NET task 13848

> **O\*NET task:** Order parts needed for machine repairs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of repair tickets and a parts room count into three ready-to-sign purchase orders and a sheet showing where each ticket's parts come from. |
|:---|:---|
| Employer (invented) | Mesquite Fork Travel Centers, Inc. (31 travel centers, about 1,900 employees), Dalhart, TX |
| To hand over | Excel workbook with three purchase orders and a WO parts sheet |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket AVS-24417**  
> **Queue:** Amusement & Vending Services, Dalhart shop  
> **Opened:** Mon 9/14/2026, 7:48 AM  
> **Requested by:** Silvia Kowalski, A&V Supervisor  
> **Assigned to:** Shop bench technician  
> **Priority:** 2  
> **Due:** Today, 2:00 PM  
> **Subject:** Weekly parts order
>
> Need this week's parts order built and ready to sign.
>
> Cover every ticket in Awaiting Parts on the attached WO export, plus whatever the parts room needs to get back up to stock. Carolyn's count is from Friday and nothing has been pulled since. Skip tickets in any other status.
>
> Follow AV-07. Prices come from the three vendor lists. The Thunder Haul screen isn't on a list, so use Marilyn's quote.
>
> PO numbers are reserved. Date them all 9/14:
>
> - 26-0918 Brannock
> - 26-0919 Lone Prairie
> - 26-0920 Tri-Lakes
>
> Send back one Excel workbook on the AV-12 form, named `AV_parts_order_2026-09-14.xlsx`, with:
>
> 1. A completed PO tab for each vendor.
> 2. The WO Parts tab filled in, so Carolyn can pull and stage by ticket and the techs can see what's on the shelf and what's coming. If a ticket needs nothing from us, give it a row and say why.
>
> Put "Shop bench tech" for Prepared by. I'll sign mine this afternoon and Helen sends them out before the vendors' cutoff.
>
> **Attached:**
>
> - WO_export_2026-09-14.xlsx
> - Parts_room_stock_2026-09-11.xlsx
> - AV-07_parts_ordering.docx
> - AV-12_PO_form.xlsx
> - LonePrairie_price_list_Aug2026.pdf
> - TriLakes_dealer_prices_Sep2026.xlsx
> - Brannock_factory_parts_2026.pdf
> - TriLakes_quote_Q-20641.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AV-07\_parts\_ordering.docx](inputs/AV-07_parts_ordering.docx) · Word document, 37 KB
- [AV-12\_PO\_form.xlsx](inputs/AV-12_PO_form.xlsx) · Excel workbook, 10 KB
- [Brannock\_factory\_parts\_2026.pdf](inputs/Brannock_factory_parts_2026.pdf) · PDF, 5 KB
- [LonePrairie\_price\_list\_Aug2026.pdf](inputs/LonePrairie_price_list_Aug2026.pdf) · PDF, 10 KB
- [Parts\_room\_stock\_2026-09-11.xlsx](inputs/Parts_room_stock_2026-09-11.xlsx) · Excel workbook, 12 KB
- [TriLakes\_dealer\_prices\_Sep2026.xlsx](inputs/TriLakes_dealer_prices_Sep2026.xlsx) · Excel workbook, 11 KB
- [TriLakes\_quote\_Q-20641.eml](inputs/TriLakes_quote_Q-20641.eml) · email, 1 KB
- [WO\_export\_2026-09-14.xlsx](inputs/WO_export_2026-09-14.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AV\_parts\_order\_2026-09-14.xlsx](output/AV_parts_order_2026-09-14.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Silvia, the parts order is ready to sign: three PO tabs and the WO Parts tab, all on the AV-12 form. It covers all 27 Awaiting Parts tickets plus restock.
>
> | PO | Vendor | Merchandise | Freight | Total | Who signs |
> |---|---|---|---|---|---|
> | 26-0918 | Brannock | \$344.50 | \$16.00 | **\$360.50** | Technician who prepared it |
> | 26-0919 | Lone Prairie | \$729.65 | Free | **\$729.65** | You |
> | 26-0920 | Tri-Lakes | \$933.35 | Free | **\$933.35** | You |
>
> **Before Helen sends them**
> - Brannock is under \$500, so AV-07 has the bench tech sign it, not you. All three signature lines are blank.
> - Tri-Lakes needs the order by 3:00 PM Central to ship today. The other two vendors don't list a cutoff.
>
> **Tickets**
> - **Ready to go from the shelf:** 51806, 51811, 51815, 51817, 51825, 51841 and 51852.
> - **51802:** one motor is on the shelf. Carolyn needs to hold one of the four due 9/16 on 26-0894 for the other.
> - **51809:** this is a duplicate of 51802, so nothing is ordered. Close it with that one.
> - **51858:** nothing new is ordered. The amp is already on 26-0896, due 9/17.
> - **51846:** the coin changer goes in as a \$0 warranty swap. That relies on Ortega's note that it went in new on 11/14/24, which keeps it covered to 11/14/26.
> - **51820:** the validator is a factory exchange with a \$55 core deposit. Brannock must receive the old one within 45 days for the credit.
>
> **Different from what we bought last time**
> - **Belt kits:** Brannock's 5-packs work out to \$11.60 each, against \$13.90 at Lone Prairie.
> - **3A fuses:** Tri-Lakes is cheaper, at \$2.85 a pack against \$3.40.
> - **Replaced item numbers:** the HV-600 evaporator fan motor is now LP-2007, and the .187 microswitch is now TL-4418. Carolyn should update both on the stock sheet.
> - **Validator harness for 51863:** I ordered it from Lone Prairie at \$19.80. Brannock's is \$14.25 but backordered to 10/19.
>
> Full packs put three items slightly over Max: couplers at 34 (Max 30), cleaning cards at 56 (Max 50) and #44 lamps at 68 (Max 60).
>
> I left P1 off the core deposit line because it's a charge, not a part to pick. The validator line above it has P1.
>
> The workbook is `output/AV_parts_order_2026-09-14.xlsx`.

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

- **Nothing**. Every waiting repair ticket is covered. Quantities, prices, vendor choices, freight and approval levels match the shop's rules, the stock count and the price lists. The three orders can be signed and sent today.
- **Nothing** (counts). Every waiting repair ticket is covered. Quantities, prices, freight, warranty swap and approval levels all agree with the shop's rules and vendor lists. The three orders can be signed and sent as they are.
- **Nothing**. Every waiting ticket is covered. Shelf refills, vendor choices, prices, freight and approval levels all match the shop's rules and price lists. The three orders are ready to sign and send, and the parts room can pull from the sheet.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The three purchase orders are ready to sign: parts, quantities, prices, freight and approval levels all check out against the price lists, stock count and procedure. The pull sheet covers all 27 waiting tickets correctly, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every quantity, price, vendor choice, freight charge and approval level checks out against the stock count, price lists and ordering procedure. | Every part, quantity, price, pack size, freight charge and approval level checks out against the tickets, stock count, vendor lists and procedure. | Every ticket, restock quantity, vendor choice, replacement number, warranty swap and freight charge checks out against the shop's procedure and price lists. |
| What holds it back | It comes with no short summary of totals or judgment calls, and some staging remarks are very terse. | Nothing flags the closer calls, such as the cheaper harness being backordered, so the supervisor must check those choices herself. | Reasons for choosing one vendor over another, such as the backordered harness, are not noted, so the supervisor must check those herself. |
| Why this grade | The supervisor can sign it as is. It handles the easy-to-miss points: warranty swap, core deposit, backordered harness, discontinued numbers, duplicate ticket and cheaper vendor. Most experienced technicians would slip on at least one. | All three orders can be signed as they stand. It avoids the traps: the warranty swap, replaced part numbers, the duplicate ticket and a backordered harness. Most experienced technicians would slip on at least one. | The three orders can be signed as they stand. This job has many traps, including pack sizes, backorders, discontinued parts, warranty and a duplicate ticket. Most technicians would miss one or two; this work missed none. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, prices, freight, warranty swap and approval levels all agree with the vendor lists, stock count and ordering procedure. Every waiting ticket is covered, so the orders only need the normal signatures before going out.
- **Nothing** (counts). Every waiting ticket is covered, and quantities, prices, freight and approval levels match the shop's rules and vendor lists. The purchase orders can be signed and sent, and the parts room can pull from the ticket sheet.
- **Nothing**. Every waiting ticket is covered, and the restock quantities, prices, freight, warranty swap and approval levels match the shop's rules and vendor lists. The three orders only need signing and sending.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The order is ready to sign. All 27 waiting repair tickets are covered, and the parts, quantities, prices, freight and approval levels match the vendor lists and the shop's ordering procedure. No mistakes were found.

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
| What it does best | Every quantity, price, vendor choice and restock figure checks out against the count, the price lists and the ordering procedure. | Every ticket, restock quantity, price, freight charge and approval level follows the shop procedure, including the warranty swap, duplicate ticket and replaced part numbers. | Every ticket, restock quantity, vendor choice, price and freight charge checks out against the stock count, price lists and ordering procedure. |
| What holds it back | Some pull-sheet remarks are bare, such as "On order" with no note of when the part might arrive. | The core deposit line has no Priority 1 mark, a small departure from the procedure that the message openly explains. | The core deposit line lacks the P1 mark that the rest of that urgent repair carries, though the message explains why. |
| Why this grade | I recomputed the restock and ticket quantities and found no errors. It caught the duplicate ticket, warranty swap, backordered harness, replaced part numbers and cheaper packs. Most technicians would miss at least one, and it can be signed today. | I checked the orders against the stock count, price lists and procedure and found no real errors. Most technicians would miss at least one trap here. The supervisor can sign today, and the message flags what she needs to know. | The orders can be signed as they stand. It avoids the traps: replaced part numbers, a backordered harness, a warranty swap, a duplicate ticket and cheaper packs. Most experienced technicians would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ticket coverage: all 27 Awaiting Parts tickets are on the WO Parts tab and no tickets in other statuses. Priority, store and asset match the export.
- Part choice against serials and tech notes: correct. Checked 3-wire or 2-wire motors by S/N, 48V claw coil, Lockhart 1994 rebuild kit, left/right gantry motor, BV-211 exchange, 2 PLAYER start button, #161 lamps and 120V 2-stage vac motor.
- Shelf, open PO and new order split: quantities add up on every row. 51802 takes 1 from the shelf and 1 from 26-0894, 51809 is a duplicate, and 51858 is covered by 26-0896.
- Restock recalculated (count less ticket pulls plus on order, against Min and Max): the same 19 stock items and quantities as the POs. Items sitting at Min were correctly left alone.
- Pack rounding: package quantity times pack size equals WO pieces plus stock pieces on every line. The message is right that couplers reach 34, cards 56 and #44 lamps 68.
- Vendor choice per piece: belt kits from Brannock at \$11.60, 3A fuses and #44 lamps from Tri-Lakes, cleaning cards from Lone Prairie at \$0.62, cassette from Brannock. The harness goes to Lone Prairie because Brannock's is backordered.
- Replaced item numbers: LP-2005 to LP-2007 and TL-4417 to TL-4418 are handled correctly.
- Prices, item numbers and packages: all match the three vendor lists and quote Q-20641.
- Totals recalculated: Brannock \$344.50 + \$16.00 = \$360.50, Lone Prairie \$729.65 and Tri-Lakes \$933.35. Both free freight thresholds are met and the formulas are intact.
- Warranty swap on 51846: installed 11/14/24 with 24 months of cover, so it is in warranty. It is entered at \$0 with WARRANTY, serial number and install date, and no core deposit. The 51820 exchange has its \$55 core on its own line.
- Approval levels, account numbers, addresses, emails, terms, PO numbers and dates: all correct, and the signature lines are blank.
- P1 notes: on every part line a Priority 1 ticket is waiting for, and not on restock lines. The core deposit charge line has none, and the message says so and why.
- Page images: all five are readable, with no cut-off or overlapping text.
- Message claims: ready-to-go tickets, 3 PM Central cutoff, 45-day core return and who signs all agree with the files.

Inspector 2:

- Ticket coverage: the export has 27 Awaiting Parts tickets. All 27 are on WO Parts with the right priority, store and asset, and no tickets from other statuses are included.
- Parts choice per ticket checked against tech notes, serial breaks and fit notes (3-wire vs 2-wire motors, 48V claw coil, Lockhart 1992-98 kit, left/right gantry motor, #161 lamps, 2 PLAYER start button, BV-211 exchange): all correct.
- Restock recalculated from Friday's count less ticket pulls plus open POs, against Min/Max: the same items and piece quantities as ordered. Items sitting at Min were correctly left alone.
- Pack rounding: couplers 3 x PK10, cleaning cards 1 x BX50, #44 lamps 6 x BX10, 3A fuses 3 x PK5, belt kits 2 x PK5, hopper belts 1 x PK2. All correct, and the over-Max figures of 34, 56 and 68 in the message are right.
- Vendor choice by price per piece, backorders and replaced items (belt kits, cassette, cleaning cards, fuses, lamps, MDB harness, LP-2007, TL-4418): all correct.
- Unit prices and pack codes matched to the three vendor lists and quote Q-20641: all match.
- PO totals recalculated: Brannock 344.50 + 16.00 = 360.50; Lone Prairie 729.65 with free freight; Tri-Lakes 933.35 with free freight. Formulas and stored values agree.
- Approval levels, account numbers, vendor addresses, emails, terms, PO numbers and dates checked against AV-07 and the brief: correct. Signature lines are blank as AV-07 requires.
- Warranty swap: installed 11/14/24 with 24 months' cover, so still in warranty. Entered at \$0 with WARRANTY, serial number and install date. The core deposit for the 211-X is on its own line.
- P1 notes: on every part line a Priority 1 ticket is waiting for, and not on restock-only lines. Leaving it off the core deposit charge is disclosed and reasonable.
- Shelf pulls, bins and open PO allocations (26-0894 and 26-0896) on WO Parts checked against the stock sheet: correct.
- Page images of all five pages reviewed: readable, with no cut-off or overlapping text.
- Claims in the message (shelf-ready tickets, cutoff time, price comparisons, ticket notes) checked against the files: all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PO 26-0918 Brannock: 5 lines, merchandise \$344.50 + \$16.00 freight = \$360.50, technician signs. 200-BK5 x2 packs (\$116.00, stock 10; \$11.60 per kit beats Lone Prairie's \$13.90); 211-X exchange x1 (\$152.00, WO 51820, P1); 200-CORE x1 (\$55.00, WO 51820); CM6-X x1 at \$0.00, no core (WO 51846, P1, WARRANTY, S/N CM6-0419873, installed 11/14/24, 24 months runs to 11/14/26); 200-C500 x1 (\$21.50, WO 51862).
   - The work **agrees**
2. PO 26-0919 Lone Prairie: 13 lines, \$729.65, free freight (over \$500), A&V Supervisor signs. LP-1012 x8 (stock); LP-1015 x3 PK10 (stock 30); LP-2007 x2 (stock, replaces LP-2005); LP-2020 x2 (stock); LP-2025 x6 (stock); LP-3030 x1 BX50 (stock); LP-4010 x2 (stock); LP-5004 x5, code R118 (WO 51855 x1, stock 4); LP-4020 x1 (51844, P1); LP-1040 x1 (51850, P1); LP-3024 x1 (51863, P1); LP-2030 x2 (51813); LP-2510 x1 PK2 (51849).
   - The work **agrees**
3. PO 26-0920 Tri-Lakes: 17 lines, \$933.35, free freight (over \$750), A&V Supervisor signs. TL-1310 x3, TL-1501 x10, TL-1505 x20, TL-1601 x12, TL-4401 x11, TL-4418 x22 (replaces TL-4417), TL-5101 x3, TL-9003 x3 PK5, TL-9040 x6 BX10 (all stock); TL-1120 x3 (51828 x1, stock 2); TL-1104 x1 (51822, P1); TL-6104 x1, 48V (51830, P1); TL-7731K x1 at \$418.00, quote Q-20641 (51835, P1); TL-6122 x1 (51833); TL-7105 x2 (51837); TL-1340 x1 (51857); TL-4409 x1 (51838).
   - The work **agrees**
4. All three POs total \$2,023.50, 35 lines. 27 tickets are in Awaiting Parts; the other 8 (Open, Waiting on Store, Closed) are skipped.
   - The work **agrees**
5. Nothing is ordered for three tickets or parts already covered: 51809 duplicates 51802; 51858 amplifier is on open PO 26-0896 due 9/17; 51802 needs two 3-wire motors (S/N 18244 is below 22000), one from shelf bin A-01 and one from open PO 26-0894 due 9/16. PR-101 then stands at 3 against Min 2, so no restock.
   - The work **agrees**
6. The MDB harness for 51863 comes from Lone Prairie at \$19.80 because Brannock's \$14.25 harness is backordered to 10/19/26. 3A slow-blow fuses move to Tri-Lakes (\$2.85 vs \$3.40 a pack); cleaning cards stay with Lone Prairie (\$0.62 vs \$0.69 each).
   - The work **agrees**
7. Restock follows on hand minus pulls plus on order, below Min. Parts landing exactly at Min are not ordered: for example MOSFET IRL540N (6 - 1 = 5, Min 5). #44 lamps: 22 - 14 = 8, below 20, so 52 needed, rounded to 6 boxes of 10.
   - The work **agrees**
8. Filled fully from the shelf: 51806 (3 PR-102), 51811 (PR-201, PR-203), 51815 and 51817 (PR-301 each), 51825 (PR-501, PR-523, PR-806), 51841 (PR-710, 2 PR-822 #161 lamps), 51852 (2 PR-209, PR-207). Partly from the shelf: 51828 (14 PR-820), 51830 (PR-601), 51838 (2 PR-701), 51844 (PR-410), 51857 (6 PR-510).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
