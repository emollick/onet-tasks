# Order parts for open scale repairs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22097

> **O\*NET task:** Order replacement parts for malfunctioning equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a scale repair shop's open service tickets into supplier purchase orders, and mark on the repair list where each part comes from and when it arrives. |
|:---|:---|
| Employer (invented) | Ninnescah Scale Service, Inc., Wichita, KS |
| To hand over | Four purchase orders in Excel and the completed open repairs workbook |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3.5, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Berry  
> **To:** Olivia Parker  
> **Cc:** Jorge Chavez, Anna Valdez, Justin Willis, Diana Park  
> **Date:** Monday, March 9, 2026, 4:20 p.m.  
> **Subject:** Notes from this morning, and the parts order (Olivia)
>
> Hi all, typing these up before I forget.
>
> - Justin, the test truck pulls left again. Tires are new, so I guess alignment.
> - Wheat harvest is coming faster than anybody thinks. Jorge is starting the elevator schedule.
> - Whoever brought the kolaches, thank you. Bring more.
>
> **Action item, Olivia: get the parts ordered for the open repairs.** We have ten or so jobs sitting on parts and I'd like the whole batch out tomorrow (Tuesday the 10th), in the morning.
>
> What I need from you:
>
> 1. The purchase orders, filled in on our template, one Excel file per PO. One PO per supplier, please, not one per job. Next numbers in Diana's log.
> 2. The open repairs sheet with the last four columns filled in, so the guys can see what's coming off the shelf, what's on which PO and when it lands.
>
> The tickets say what's broken and what each job needs. Use what we have on the shelf first, and while you're ordering, bring the shelf back up (Anna counted Friday). Diana says a couple of things are already on their way, they're in the PO log.
>
> Walnut River has their sale Friday, so that cell has to be here Thursday. Pay for the faster shipping on that one. Everything else can come ground if it makes the date. Justin thinks the Newton board is still under warranty, so let's not pay for it twice. Whitewater hasn't said yes to the quote, so nothing for them yet.
>
> I'll sign first thing tomorrow, you can email them out after that, and Diana will log them. Price lists from all three suppliers are in the folder.
>
> Thanks, you're a lifesaver!  
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cardwell\_service\_parts\_2026.xlsx](inputs/Cardwell_service_parts_2026.xlsx) · Excel workbook, 10 KB
- [Flint\_Ridge\_dealer\_price\_list\_2026.pdf](inputs/Flint_Ridge_dealer_price_list_2026.pdf) · PDF, 42 KB
- [Open\_repairs.xlsx](inputs/Open_repairs.xlsx) · Excel workbook, 10 KB
- [PO\_log.xlsx](inputs/PO_log.xlsx) · Excel workbook, 16 KB
- [PO\_template.xlsx](inputs/PO_template.xlsx) · Excel workbook, 7 KB
- [Service\_tickets\_open\_jobs.pdf](inputs/Service_tickets_open_jobs.pdf) · PDF, 56 KB
- [Shelf\_stock.xlsx](inputs/Shelf_stock.xlsx) · Excel workbook, 8 KB
- [Tallgrass\_price\_list\_2026.pdf](inputs/Tallgrass_price_list_2026.pdf) · PDF, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Open\_repairs.xlsx](output/Open_repairs.xlsx) · Excel workbook, 10 KB
- [PO 26-025 Flint Ridge Transducer.xlsx](output/PO%2026-025%20Flint%20Ridge%20Transducer.xlsx) · Excel workbook, 8 KB
- [PO 26-026 Cardwell Instrument.xlsx](output/PO%2026-026%20Cardwell%20Instrument.xlsx) · Excel workbook, 8 KB
- [PO 26-027 Tallgrass Scale Supply.xlsx](output/PO%2026-027%20Tallgrass%20Scale%20Supply.xlsx) · Excel workbook, 8 KB
- [PO 26-028 Cardwell Instrument WARRANTY.xlsx](output/PO%2026-028%20Cardwell%20Instrument%20WARRANTY.xlsx) · Excel workbook, 8 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Olivia, the four POs are ready for Debra to sign, and the open repairs sheet is filled in. Every part is due by its need-by date if the orders go out Tuesday, March 10.
>
> | PO | Supplier | Freight | Total |
> |---|---|---|---|
> | 26-025 | Flint Ridge | \$38.00 (2nd Day Air, Walnut River cell; the rest is free) | \$1,370.00 |
> | 26-026 | Cardwell | \$18.00 | \$772.00 |
> | 26-027 | Tallgrass | Free | \$826.90 |
> | 26-028 | Cardwell, warranty | None | \$0.00 |
> | | **Total** | | **\$2,968.90** |
>
> **Before you send**
> - **Flint Ridge goes first.** They need it by 1:00 p.m. our time (2:00 Eastern) for the Walnut River cell to ship Tuesday.
> - **Walnut River has no slack.** 2nd Day Air lands Thursday, the same day Justin goes back. Next Day Air would land it Wednesday for \$33 more. If Debra wants that, change line 1, the "Ship via" box, the note and the freight (\$71.00).
> - **Cardwell has two POs.** They require warranty orders on a separate one. The Newton board is covered until 8/12/26.
> - **Newton's failed board has to go back.** It's on Anna's bench. It must be returned within 30 days with Cardwell's RMA number on the box, or they bill us for it (\$312 list).
>
> **Where the part differs from the ticket or tag**
> - **Bluestem:** the old cell is discontinued. I ordered the replacement with 90 ft of cable, because the run is 78 ft and it can't be spliced.
> - **Sunflower:** their older CW-720 can't take the current display board, so I ordered the \$224 retrofit kit. It's due 3/17.
>
> **Not ordered**
> - **Whitewater:** nothing ordered; the sheet says it's waiting on their OK.
> - **Bailey's adapter:** it comes from the three already on 26-021, due 3/11. Please check with Cardwell that they shipped Monday, since Ruth picks up Friday.
> - **Cord grips:** 20 are already coming on 26-024.
>
> **Shelf**
> - **Pulls:** someone needs to set aside the parts marked "Stock" on the sheet. I dated those 3/10.
> - **Restock:** I reordered only what falls below Min after those pulls, in full packs and within Max. The biggest item is a \$345 spool of 6-conductor cable, because Kessler's 35 ft takes us to 85 ft against a Min of 100.
>
> I put you down as "Ordered by" and left Debra's signature and date blank. I didn't change the PO log, since Diana enters those after signing.
>
> Files are in output/:
> - PO 26-025 Flint Ridge Transducer.xlsx
> - PO 26-026 Cardwell Instrument.xlsx
> - PO 26-027 Tallgrass Scale Supply.xlsx
> - PO 26-028 Cardwell Instrument WARRANTY.xlsx
> - Open_repairs.xlsx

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

- **Nothing**. Part numbers, quantities, prices, freight, stock top-ups and arrival dates all match the tickets, price lists and shelf count. The rush, warranty and on-hold jobs are handled as asked. The orders are ready to sign and send.
- **Nothing** (counts). The right parts, quantities, prices, freight and dates are on four orders ready to sign. The rush cell, warranty board, shelf refills and waiting customer are handled as asked, and the repairs sheet matches the orders.
- **Nothing**. Parts, quantities, prices, freight and arrival dates all match the tickets, price lists and shelf count. The rush item, the warranty claim and the customer on hold are handled correctly, so the orders are ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four purchase orders and the repairs sheet are ready to sign and send: parts, prices, freight, restock quantities and arrival dates all match the tickets and price lists. The rush cell arrives Thursday, the warranty board costs nothing, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every part number, restock quantity, freight charge and arrival date checks out against the tickets, price lists, shelf count and PO log. | Every part number, quantity, price, freight charge and arrival date checks out, including the superseded parts, pack sizes and the separate no-charge warranty order. | Every part, quantity, price, freight charge and arrival date checks out, including superseded part numbers, the 90 ft cable and pack-size restocking. |
| What holds it back | No short cover note tells Debra why Cardwell has two orders or which choices to check before signing. | No short note tells Debra why there are four orders, or explains choices such as the 90 ft cable and the display retrofit kit. | No summary for Debra of the total spend or the choices made, such as the retrofit kit replacing a discontinued display board. |
| Why this grade | Debra could sign these orders as they stand. They avoid the traps most people would stumble on: obsolete part numbers, cable length, pack sizes, parts already on order, warranty paperwork and the Thursday air shipment. | The orders can be signed and sent as they stand. They avoid the traps most people would slip on: discontinued parts, stock dropping below minimum after pulls, items already on order, warranty rules and the Thursday deadline. | The four orders can be signed and sent as they are. They avoid the traps in the files: discontinued parts, restock limits, freight thresholds, warranty paperwork and parts already coming. Most experienced people would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Parts, quantities, prices, freight, warranty details and arrival dates all match the tickets and price lists. The message omits one part-number change, but the correct part is ordered and shown on the sheet, so the orders can be signed and sent.
- **Nothing** (counts). Parts, quantities, prices, freight, dates and restocking all match the tickets, price lists and shelf count. The message omits one part-number change, but the correct part is ordered, so the orders can be signed and sent.
- **Nothing**. Parts, prices, quantities, freight, shelf restocking and delivery dates all agree with the price lists, tickets and stock count. The message omits one part substitution, but the correct part is ordered, so the orders can be signed and sent.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message lists two jobs where the ordered part differs from the old one but leaves out a third. Conway Springs' discontinued ST-5K load cell is being replaced by the STS-5K-20. The part ordered is the correct replacement. *(missing)*

The verdict: The four purchase orders and the repairs sheet are ready to use: parts, prices, freight, restock quantities and arrival dates all check out. The only slip is a cover note that omits one correctly chosen replacement part from its list of substitutions.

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
| What it does best | It catches every ordering trap: discontinued parts, the 90 ft cable, the serial-limited display kit, the separate warranty order and restocking after pulls. | Every part number, price, restock quantity, freight charge and due date checks out, including the discontinued cells, the retrofit kit and the separate warranty order. | Every part, price, quantity, freight charge and arrival date checks out, including the tricky substitutions, the separate warranty order and the shelf restock. |
| What holds it back | The message does not mention that Conway Springs' discontinued load cell is also being replaced with a newer part number. | The message does not mention that Conway Springs' old load cell was also replaced by a newer part number. | The message is dense and omits that Conway Springs' discontinued load cell is also being replaced by a newer part number. |
| Why this grade | Every part, price, freight charge, restock quantity and due date I checked against the price lists and stock count was right. The orders can be signed and sent as they are, and most professionals would miss something here. | The orders can be signed and sent as they are. They avoid traps most people would partly miss, such as obsolete parts, pack sizes, warranty rules and shipping cutoffs, and the message flags the real deadline risks. | The orders can be signed and sent as they stand. It avoids the traps that catch most people: discontinued parts, cable length, warranty rules, pack sizes and parts already coming. It also flags the tight Thursday delivery. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out part numbers for all 21 sheet rows from the tickets, tags and price lists: all match, including DSB3-75K-90 for the 78 ft run, the 72-4199 kit for serial 720-11872, and STS-5K-20 with 5/8-18 thread.
- Recalculated restock from Anna's count, less job pulls, plus open POs 26-021 and 26-024, against Min, Max and pack size: the same 8 items and quantities as ordered, none missed and none over Max.
- Checked every unit price, quantity break and unit of sale against the three price lists: all correct, including RE-M58 at the 6+ price of \$17.80.
- Recalculated PO totals: \$1,370.00, \$772.00, \$826.90 and \$0.00, or \$2,968.90 in all. Formulas are intact and the saved values agree.
- Checked freight: Flint Ridge \$1,332 is over \$1,250, so ground is free plus \$38 air; Cardwell is \$18 flat; Tallgrass is free over \$400. All correct.
- Worked out due dates from lead times and transit days: 3/11, 3/12, 3/13, 3/16, 3/17, 3/18 and 3/26 all match and all meet the need-by dates.
- Checked the warranty PO against Cardwell's rules and the 2025 log: separate PO, PO 25-097, invoice C-88214 dated 8/12/25, both serials and the fault are all present and correct. Coverage runs to 8/12/26.
- Checked PO numbers, supplier addresses, contacts, account numbers and terms against the log and Suppliers tab: all correct.
- Compared Open\_repairs.xlsx with the original: only the last four columns changed. Whitewater is not ordered and Bailey is correctly tied to 26-021.
- Viewed the page images of all four POs and page 1 of the repairs sheet: notes and text are readable and nothing is cut off.
- Checked the message's claims: the 1:00 p.m. Central cutoff, \$33 more for Next Day Air, cable falling to 85 ft and the \$312 board are right. One list is incomplete.

Inspector 2:

- Worked out all 20 orderable repair lines from the tickets, price lists, shelf count and PO log before comparing. Every part number, quantity, source and due date on the sheet matches.
- Superseded and special parts: DB-75K-3 with a 78 ft run becomes DSB3-75K-90, ST-5K becomes STS-5K-20, 72-4110 on serial 720-11872 becomes kit 72-4199, and JB4-SS has signal trim. All correct.
- Restock recalculated after pulls against Min, Max and full packs: SSB-A-2.5K-20 x2, 48-1200 x2, RE-M58 x7, BAT-6V12 x4, WC6-22 x1 spool, DES-10 x1, RBN-220 x1 box, FUS-05 x2. All match, with nothing missed or over Max.
- Items already on order: 48-0075 on 26-021 and CG-PG9 on 26-024 were correctly left off the new POs.
- Unit prices and price breaks checked against the three 2026 lists, including RE-M58 at the 6+ price of \$17.80. All correct.
- Freight and totals recalculated: Flint Ridge \$1,332 + \$38 = \$1,370; Cardwell \$754 + \$18 = \$772; Tallgrass \$826.90 with free freight; warranty PO \$0; sum \$2,968.90. All correct, and the template formulas are intact.
- Delivery dates recalculated from ship lead time plus transit. All land by the need-by dates, and 2nd Day Air puts the Walnut River cell in the shop Thursday 3/12.
- Warranty PO checked against Cardwell's rules: separate PO, original PO 25-097, invoice C-88214 dated 8/12/25, board and indicator serials, and fault are all present and correct.
- Supplier addresses, contacts, emails, account numbers, terms and PO numbers 26-025 to 26-028 match the supplier tab and the log.
- Open\_repairs.xlsx compared cell by cell with the original: only the four requested columns changed. Whitewater was not ordered.
- Viewed the page images of all four POs and the open repairs sheet: readable, with nothing cut off.
- Claims in the message (1:00 p.m. Central cutoff, \$33 more for Next Day Air, warranty to 8/12/26, 85 ft of cable left after the pull) all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Four POs numbered 26-025 to 26-028 in any order (last logged is 26-024), dated 3/10/2026: Flint Ridge, Cardwell, Tallgrass, and a separate Cardwell WARRANTY PO, because Cardwell's ordering terms require warranty orders on their own PO.
   - The work **agrees**
2. Flint Ridge: DSB3-75K-90 x1 \$496 (W-6127; replaces DB-75K-3, 3 mV/V, 90 ft cable because the run is 78 ft), SSB-S-5K-20 x1 \$228 (W-6131), JB4-SS x1 \$186 (W-6133), STS-5K-20 x1 \$198 (W-6142; replaces ST-5K), SSB-A-2.5K-20 x2 \$224 (stock). Merchandise \$1,332.00; ground free at \$1,250 and over; one 2nd Day Air package (3 lb) \$38.00 for SSB-S-5K-20 only; total \$1,370.00.
   - The work **agrees**
3. Cardwell paid PO: 72-4199 x1 \$224 (W-6136; s/n 720-11872 is below 13000 and 72-4110 is NLA), 60-2210 x1 \$142 and 60-1130 x1 \$38 (W-6140), 90-3110 x1 \$268 (W-6145; complete hook, latch included), 48-1200 x2 \$82 (stock). Merchandise \$754.00, freight \$18.00, total \$772.00. Indicator serial number shown for the display kit.
   - The work **agrees**
4. Cardwell WARRANTY PO: 72-2050 x1 at \$0.00, no freight, for W-6143. Cites PO 25-097, invoice C-88214 dated 8/12/25 (inside 12 months), failed board S/N 2050-25-0713, indicator S/N 720-14206, and the fault (A/D drops out when warm).
   - The work **agrees**
5. Tallgrass: CBS-50 x1 \$64 (W-6127), SC-38-36 x1 \$22.50 (W-6142), TP220-HD x1 \$148 (W-6150), and stock lines RE-M58 x7 at \$17.80 = \$124.60, BAT-6V12 x4 \$56.80, WC6-22 x1 spool \$345, DES-10 x1 pack \$18, FUS-05 x2 packs \$9, RBN-220 x1 box \$39. Total \$826.90, freight free at \$400 and over.
   - The work **agrees**
6. Pulled from the shelf, not bought for the job: flex conduit LTF-12 10 ft (W-6131), cable WC6-22 35 ft and desiccant 1 (W-6133), gasket 72-0300 x1 (W-6136), battery BAT-6V12 x1 (W-6138), rod ends RE-M58 x6 (W-6142; male 5/8-18 to suit the female cell threads), ribbon RBN-220 x1 (W-6150). Restock quantities follow from count less pulls, Min, Max and pack size.
   - The work **agrees**
7. Not ordered: W-6146 Whitewater (quote Q-1187 not approved). W-6148 adapter 48-0075 comes from open PO 26-021, due 3/11; the other 2 leave the shelf above Min. Cord grips CG-PG9 are covered by open PO 26-024 (20 each, due 3/10).
   - The work **agrees**
8. Due in shop, if sent the morning of 3/10: Walnut River cell 3/12 by 2nd Day Air; other Flint Ridge parts 3/13; Cardwell stock parts 3/12, 72-4199 3/17, hook 3/26, warranty board by 3/16; Tallgrass stock parts 3/11, printhead 3/18. Every date meets the need-by date.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
