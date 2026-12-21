# Run the stock check on fifteen dealer orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › everyday assignment for O\*NET task 2674

> **O\*NET task:** Check inventory records to determine availability of requested merchandise.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 15 flooring dealers' orders against stock, roll and inbound records, and fill in the form showing what is available, from where and when. |
|:---|:---|
| Employer (invented) | Truax-Lund Flooring Distributors, Madison, WI |
| To hand over | Excel workbook (stock check form, two tabs) |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4, 4.5, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Harper, Order Desk Supervisor  
> **To:** Order Desk, Madison  
> **Date:** Monday, July 13, 2026, 8:41 AM  
> **Subject:** stock check on the weekend orders
>
> Morning!
>
> Hope the weekend was good. We've got 15 orders that came in between Friday afternoon and this morning, desk # 4471 to 4485. Could you run the stock check on them today? They're all in the one PDF, in the order they came in.
>
> Stock status and open POs were both run at 8:30. None of these orders are keyed yet, so nothing on them shows up in the allocated numbers.
>
> I need our usual form filled in, both tabs: every line on the Stock Check tab (what we have, which lot or roll, which DC it's coming from, when it's ready and when it can go out), then one row per order on the Roll-up. Just send me back the one Excel file.
>
> It's going to Tuan Shaw and Aisha Nguyen. They'll be calling dealers off the roll-up this afternoon, so if something is late or we're short, put down what we could do instead so they have something to offer. Please don't swap anything or split up a ship-complete order on your own, that's the dealer's call.
>
> The guide is in there too if you need the transfer days or the truck routes. If you can get it to me by 1:30 or so that'd be great, so the transfer requests make the 2:00 cutoff.
>
> Thanks a bunch,  
> Diana
>
> Attached:
> - orders_inbox_2026-07-13.pdf
> - stock_status_2026-07-13.xlsx
> - open_pos_madison_2026-07-13.xlsx
> - item_master.xlsx
> - stock_check_guide.docx
> - stock_check_form.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [item\_master.xlsx](inputs/item_master.xlsx) · Excel workbook, 14 KB
- [open\_pos\_madison\_2026-07-13.xlsx](inputs/open_pos_madison_2026-07-13.xlsx) · Excel workbook, 8 KB
- [orders\_inbox\_2026-07-13.pdf](inputs/orders_inbox_2026-07-13.pdf) · PDF, 156 KB
- [stock\_check\_form.xlsx](inputs/stock_check_form.xlsx) · Excel workbook, 9 KB
- [stock\_check\_guide.docx](inputs/stock_check_guide.docx) · Word document, 38 KB
- [stock\_status\_2026-07-13.xlsx](inputs/stock_status_2026-07-13.xlsx) · Excel workbook, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [stock\_check\_form\_2026-07-13.xlsx](output/stock_check_form_2026-07-13.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The stock check form is filled in on both tabs: all 51 lines, and one roll-up row for each of the 15 orders. Eleven orders make their need-by date and four don't.
>
> **The four for Tuan and Aisha to call first (shaded on the roll-up)**
>
> | Desk # | Dealer | Problem | What we can offer |
> |---|---|---|---|
> | 4476 | Coulee Region | The Saddle wood is discontinued. We have 39 cartons in two lots and they need 45 in one. | Chestnut, the listed replacement. Madison has it, and a yes today makes the Thu 7/16 truck. |
> | 4479 | Capitol Square | The carpet tile comes from Maple Grove, so the order goes Thu 7/16, one day late. | Everything Thursday, or adhesive and base Wed 7/15 with the tile Thursday if they OK a split. |
> | 4481 | Hughes Tile | We have 1 of the 4 bags of Haystack grout, and the vendor has no date. The rest makes it. | Ten 10 lb boxes of the same grout, in stock at Madison. |
> | 4482 | Lake Ripley | The plank makes it on Fri 7/17. The quarter round is on PO 61988 and goes Wed 7/29. | Plank now and trim later, or hold both for 7/29. |
>
> Nothing was swapped or split, and the substitutes offered are not held.
>
> **Transfer requests for the 2:00 cutoff**
> - **Appleton**
>   - 4472: ARD-1224-GR lot L6031, 12 ctn
>   - 4474: BAS-4C-BK, 4 coils
>   - 4478: HBL-103-RD, 2 pc
>   - 4479: ADH-PS4, 2 pails
>   - 4481: CBB-12, 14 sheets
>   - 4484: CVL-606 roll R274290, 2 cuts at 46'3"
>   - 4485: BAS-4C-BK, 4 coils
> - **Maple Grove**
>   - 4475: ARD-22-CH lot L6038, 5 ctn
>   - 4479: NGT-415 lot 48251, 47 ctn
>   - 4482: HBL-107 lot 26D233, 33 ctn
> - **Ankeny**
>   - 4482: HBL-107 lot 26D233, 4 ctn
>
> **Also today:** the mill order for Driftless's Moss carpet (4483, PTW-71, one cut at 26'3") needs to go in. The 8/5 truck date counts three weeks from today.
>
> **Worth watching**
> - **4472 and 4478:** both ride the Thu 7/16 truck, the last one that makes their date. Each is waiting on an Appleton transfer due Wednesday.
> - **4474 (Arbor):** the Sandrift depends on PO 62017 docking 7/16. No single run in stock is big enough to back it up.
>
> **How I filled it in**
> - Truck dates on the Stock Check tab are for each line by itself. Ship-complete orders go by the roll-up date.
> - I treated Hart's "one trip" pickup (4475) as ship complete and matched her item numbers from her descriptions. The roll-up has a read-back for the call.
> - I added dealer phone numbers to the roll-up where the order had one.
> - "Checked by" is blank for you to fill in.
>
> The file is `output/stock_check_form_2026-07-13.xlsx`.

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

- **Nothing**. I checked quantities, lots, transfer days and truck dates against the stock report and guide, and they hold up. Late and short orders carry clear options for the dealer. Only the "Checked by" name is blank, which stops nobody.
- **Nothing** (counts). All 15 orders are checked correctly against stock, incoming shipments and truck days. Late or short orders come with sensible alternatives for the dealer, and nothing was swapped or split without permission. The callers can use it as is.
- **Nothing**. Every order line is there. Stock, lots, dates and truck days agree with the reports and the guide. Late or short orders carry options for the dealer, and nothing was swapped or split. Only the "Checked by" box is blank.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 15 orders and 51 lines are checked correctly, with the right stock, lots, transfers and truck dates. Late and short items come with sound options that are left for the dealer to decide. No errors found; it is ready to call from.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every line is allocated correctly in order of receipt, with lots, rolls, transfers and truck days right and a running balance shown. | Every line is allocated correctly in order received, with the right lot, warehouse and truck date, and usable offers for each late or short order. | Every line is allocated in order of receipt with correct lots, rolls and dates, and each problem order has a real option to offer. |
| What holds it back | Notes are dense in small type, and the "Checked by" box is left blank on both tabs. | Notes are dense with running stock balances in small type, and the "Checked by" box is left blank. | The notes are wordy, with running stock balances on nearly every line, and the "Checked by" box is blank on both tabs. |
| Why this grade | All 51 lines and 15 orders are filled in, and the tricky stock, lot and date rules are handled correctly. Callers get clear options for late or short orders, and nothing is swapped or split without the dealer's say. | All 51 lines and 15 orders are filled in, and the stock, lots and dates I checked against the reports hold up. Callers get clear wording and real alternatives, with nothing swapped or split without the dealer's approval. | All 15 orders are checked with no mistake that matters, including the easy-to-miss traps. Callers get phone numbers, dates and clear alternatives for late or short orders, and nothing was swapped or split without the dealer's say. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both tabs are complete. The quantities, lots, transfers and dates I checked against the stock report, purchase orders and guide hold up. The four problem orders carry real options, and nothing was swapped or split without the dealer's say.
- **Nothing** (counts). Every order line is checked against stock and delivery rules, and the dates and quantities I compared with the source files hold up. The four problem orders come with clear options, so callers can start straight away.
- **Nothing**. Every order line is filled in. Quantities, lots, transfer dates and truck days agree with the stock reports and the guide. The four problem orders are flagged with options to offer, and nothing was swapped or split.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 51 order lines have the right stock source, quantity and delivery date, and the four late or short orders come with workable offers for the dealers. Nothing was swapped or split without permission, and no mistakes were found.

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
| What it does best | Every line is allocated in order of receipt to the right lot, warehouse and truck, with workable offers for the four problem orders. | It allocates all 51 lines correctly in order received, catching the lot, hold, discontinued, renumbered and truck-day traps, with workable offers for late orders. | Every line is allocated in received order with the correct lots, cuts, transfers and truck dates, and late orders carry options callers can offer. |
| What holds it back | Some notes are dense, and the printed form comes out in very small type, so callers must read closely. | Notes are dense, and line-level truck dates on ship-complete orders differ from the roll-up date, so a quick reader could be misled. | Notes cells are dense with running stock balances in small print, so the stock tab takes some effort to scan. |
| Why this grade | The stock, lots and dates I checked against the source files were right. Callers get clear options for late or short orders, and the message adds a ready transfer list. Most experienced clerks would slip somewhere across 51 lines. | Stock, lots and dates checked against the source files hold up. Callers get clear wording, phone numbers and real options, and the supervisor gets a ready transfer list. Most clerks would slip on at least one trap. | All 51 lines and 15 orders are filled in, and the tricky stock, lot and date checks I made held up. Callers get workable alternatives, and the supervisor gets a ready transfer list. Most clerks would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 15 orders (text and page images) and compared them with the form: 51 of 51 lines and 15 of 15 roll-up rows are present; POs, towns, quantities, need-by dates, shipping terms and phone numbers match.
- Recalculated carton conversions and cut lengths with 3 inches per cut: all quantities needed and square footages are right.
- Ran allocation in received order against available stock (shared items HBL-103, HBL-103-RD, HBL-103-QR, BAS-4C-BK, ADH-PS4, PTW-44, EVL-51858, BVW-36-WHG): the starting and remaining balances are right.
- Checked lot and roll choices against the guide (one lot per line, smallest lot that covers, hold stock excluded, same dye lot): all comply. The two-roll split on 4473 is one acceptable way to do it.
- Checked sources against alternatives at other DCs and open POs, including ready dates (PO 62017 to 7/20, PO 61988 to 7/28, PO 62121 to 8/17): the earliest source was used each time.
- Checked truck and will call dates against the route table: every date falls on a valid run day, and ship-complete dates follow the last line.
- Checked the four problem orders (4476, 4479, 4481, 4482): the late or short finding is right, the offered substitutes are in stock in the quantities stated, and nothing was swapped or split.
- Checked the special order on 4483: 3 weeks from 7/13 is 8/3, and the next Dodgeville truck is Wed 8/5, ahead of 8/12.
- Compared the transfer list and counts in message.md with the form: they agree, including 11 orders on time and 4 not.
- Looked at all five page images and the cell fills: the text is readable and the shading is where the message says it is.

Inspector 2:

- Transcription: all 51 lines on the 15 orders match the PDF for item, quantity, PO, need-by date, terms, town and phone number
- Carton rounding: recalculated every SF and SY line from the item master pack sizes; all agree
- Allocation: re-ran all lines first come, first served, taking off alloc and hold; lots, DCs, quantities and running balances all agree
- Roll cuts (4473, 4480, 4483, 4484): 3 inch allowance, roll capacity and single dye lot all hold
- Dates: transfer days, inbound dock date plus two working days, 3-week mill lead time and truck route days are all correct
- Shorts and lates (4476, 4479, 4481, 4482): correctly identified, and the options offered are real and in stock as stated
- Special cases: the renumbered base, discontinued Saddle, special-order Moss and 10 lb grout pack are handled as the guide says
- Message: the transfer list, the 11 yes / 4 no count and the watch items match the workbook
- Form: both tabs are filled in, the template layout is kept, and the text is readable on the page images I viewed (1, 4 and 5 of 5)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 15 orders, 51 order lines. 36 lines STOCK, 10 TRANSFER, 2 INBOUND, 1 SPECIAL, 2 SHORT.
   - The work **agrees**
2. Orders that can go out whole, with truck or will call date: 4471 Tue 7/14; 4472 Thu 7/16; 4473 Tue 7/14; 4474 Mon 7/20; 4475 will call Thu 7/16; 4477 Tue 7/14; 4478 Thu 7/16; 4480 Tue 7/14; 4484 Wed 7/15; 4485 Wed 7/15. All make the need-by date. Follows from the latest ready date on each order and the route days.
   - The work **agrees**
3. 4479 Capitol Square misses its Wed 7/15 need-by by one day. 410 SY of NGT-415 is 47 ctns (80 SF each); Madison lots have only 34 and 29, so it comes from Maple Grove lot 48251 (52 avail), ready and delivered Thu 7/16. The 8 pails of ADH-PS4 are 6 Madison + 2 Appleton because order 4477 takes 4 of Madison's 10 first. Option for the dealer: adhesive and base on Wed 7/15, tile Thu.
   - The work **agrees**
4. 4476 Coulee Region: TML-5-SAD is SHORT. 1,260 SF is 45 ctns; the item is discontinued with 22 at Madison (T5-1109) and 17 at Appleton (T5-1014), different lots, 39 in total, nothing on order. Replacement TML-5-CHS has 70 in lot T6-0417 at Madison (stair nose TML-SN-CHS 14) and would make the Thu 7/16 truck, if the dealer agrees. The saddle stair nose and adhesive are in stock.
   - The work **agrees**
5. 4481 Hughes: grout GRS-25-HS is SHORT, 4 bags wanted, 1 at Madison, none elsewhere, PO 62009 has no vendor date. Same color in 10 lb boxes (GRS-10-HS) has 22 at Madison; 10 boxes equal 100 lb. Unit A 50 ctns from lot L6040, Unit B 40 ctns from L6029. Backer board is 26 Madison + 14 Appleton, Wed 7/15. Tile and thinset can go Tue 7/14.
   - The work **agrees**
6. 4482 Lake Ripley: 860 SF of HBL-107 is 37 ctns of lot 26D233, 33 Maple Grove + 4 Ankeny, ready and on the truck Fri 7/17, makes 7/20. Quarter round waits on PO 61988 (ETA 7/24, ready Tue 7/28, truck Wed 7/29), misses 7/20.
   - The work **agrees**
7. 4474 Arbor: 6,750 SF of EVL-51858 is 150 ctns in one run. No on-hand run covers it (largest is 110 at Maple Grove), so it comes from PO 62017, 280 open, ETA 7/16, ready and delivered Mon 7/20, ahead of 7/22. Cobalt (20 ctns) and adhesive can go Tue 7/14; base is 6 Madison + 4 Appleton, Wed 7/15.
   - The work **agrees**
8. Lot and roll picks, smallest that covers, in order received: 4471 HBL-103 51 ctns lot 26D204; 4478 43 ctns lot 26E051 (only 13 left in 26D204); 4472 ARD-1224-GR 42 ctns lot L6031 (30 Madison + 12 Appleton); 4473 PTW-44 68.5 LF with cut allowance from rolls R881599 and R881626, dye lot 7731; 4480 STW-310 30.58 LF from R530541, as the 30 ft roll is too short; 4483 PTW-44 40.25 LF from R881639, truck Wed 7/15, and PTW-71 special order 3 weeks, about 8/3, truck Wed 8/5, makes 8/12; 4484 CVL-606 185 LF from R274286 (Madison) and R274290 (Appleton), lot 4437, two cuts each.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
