# Build the Raft-Up week bar order

[All jobs](../../../README.md) › [Food service](../../README.md) › [Bartenders](../README.md) › everyday assignment for O\*NET task 2233

> **O\*NET task:** Order or requisition liquors and supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a Sunday-night bar count, pars, price sheets and a party plan into purchase orders for four suppliers, with the beer drivers' check amounts. |
|:---|:---|
| Employer (invented) | Ponca Bend Boat Club, Omaha, NE |
| To hand over | Excel workbook with four supplier purchase orders and an order worksheet |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Bar crew group chat, Monday, July 13, 2026**
>
> **Ravi Reyes** 8:31 AM  
> morning!! ok so I'm at my cousin's lake place till tonight and I totally forgot it's order day AND Raft-Up week 😬 can you do the bar order for me?
>
> **Ravi Reyes** 8:32 AM  
> Kayla counted last night, it's in Bar_count_2026-07-12 with the pars, and my ordering notes are on the last tab. Glenda's party sheet is in there too. Saturday's party goes on this same order, there's no other truck before it
>
> **Kayla Medina** 8:34 AM  
> count is good, I did the kegs and the empties too. we are SO low on Tito's
>
> **Ravi Reyes** 8:36 AM  
> price sheets for all four suppliers are in the folder + an email from Sandra this morning about what's out and what's on deal, read that one before you do the liquor
>
> **Ravi Reyes** 8:37 AM  
> what I need back is one Excel file. a tab for each supplier that's a real PO, so I can just forward it: our account #, PO number, delivery day, item numbers, how many cases or bottles or kegs, price, total. they only want to see their own stuff
>
> **Ravi Reyes** 8:39 AM  
> and then a tab for me with the whole list, what we had, par, what the party needs, what you ordered. so I can see how you got there when I'm squinting at my phone lol
>
> **Janice Moreno** 8:45 AM  
> Hi all! I write the beer checks Tuesday night. Could the file also say exactly what each beer driver's check should be, with the keg deposits figured in? And the total for the week, please. 😊
>
> **Ravi Reyes** 8:47 AM  
> yes what Janice said. put that on my tab up top
>
> **Ravi Reyes** 8:48 AM  
> Sandra cuts off at 3 so if I have it by 2 I can send everything from here. you're a lifesaver, thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bar\_count\_2026-07-12.xlsx](inputs/Bar_count_2026-07-12.xlsx) · Excel workbook, 22 KB
- [Dodge\_price\_list\_2026-07.csv](inputs/Dodge_price_list_2026-07.csv) · CSV table, 4 KB
- [LoessHills\_price\_sheet\_July2026.pdf](inputs/LoessHills_price_sheet_July2026.pdf) · PDF, 3 KB
- [Midlands\_price\_sheet\_July2026.xlsx](inputs/Midlands_price_sheet_July2026.xlsx) · Excel workbook, 7 KB
- [PlatteValley\_price\_book\_July2026.pdf](inputs/PlatteValley_price_book_July2026.pdf) · PDF, 10 KB
- [RaftUp\_2026\_bar\_sheet.docx](inputs/RaftUp_2026_bar_sheet.docx) · Word document, 37 KB
- [Sandra\_Thursday\_truck.eml](inputs/Sandra_Thursday_truck.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bar\_order\_2026-07-13.xlsx](output/Bar_order_2026-07-13.xlsx) · Excel workbook, 34 KB
- [PO PDFs/PO\_0713-DS\_Dodge.pdf](output/PO%20PDFs/PO_0713-DS_Dodge.pdf) · PDF, 32 KB
- [PO PDFs/PO\_0713-LH\_Loess\_Hills.pdf](output/PO%20PDFs/PO_0713-LH_Loess_Hills.pdf) · PDF, 30 KB
- [PO PDFs/PO\_0713-MB\_Midlands.pdf](output/PO%20PDFs/PO_0713-MB_Midlands.pdf) · PDF, 31 KB
- [PO PDFs/PO\_0713-PV\_Platte\_Valley.pdf](output/PO%20PDFs/PO_0713-PV_Platte_Valley.pdf) · PDF, 33 KB

PO PDFs/PO\_0713-DS\_Dodge.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PO PDFs/PO_0713-DS_Dodge.pdf, page 1" width="300"></a>

PO PDFs/PO\_0713-LH\_Loess\_Hills.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PO PDFs/PO_0713-LH_Loess_Hills.pdf, page 1" width="300"></a>

PO PDFs/PO\_0713-MB\_Midlands.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="PO PDFs/PO_0713-MB_Midlands.pdf, page 1" width="300"></a>

PO PDFs/PO\_0713-PV\_Platte\_Valley.pdf:

<a href="preview/4.webp"><img src="preview/4.webp" alt="PO PDFs/PO_0713-PV_Platte_Valley.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Ravi, the order is ready to send. The Excel file opens on your tab, with the checks up top and the whole list below. The four POs come next, then the party math. I also saved each PO as its own PDF, so you can forward one from your phone without a supplier seeing the others' prices.
>
> **Janice, the beer checks to write Tuesday night:**
>
> | Driver | Beer | New keg deposits | Empties credit | Check |
> |---|---|---|---|---|
> | Midlands, Wed 7/15 | \$1,286.05 | \$60.00 | -\$90.00 | **\$1,256.05** |
> | Loess Hills, Thu 7/16 | \$629.50 | \$120.00 | -\$60.00 | **\$689.50** |
>
> **The week's total is \$4,891.90.** That is the two checks plus Platte Valley at \$2,033.50 and Dodge at \$912.85, which both come as invoices.
>
> **Send by:** Platte Valley 3 pm today, Midlands 4 pm today, Loess Hills 5 pm today, Dodge noon Tuesday.
>
> **Ravi, what to know before you send:**
> - **Juarez is out until the week of July 27.** I ordered 3 Montezuma Blanco, the backup on the count sheet.
> - **Jameson isn't on the PO.** Sandra is sending the 3 bottles you already paid for on Thursday's truck, so you don't need more.
> - **Three items went to full cases because it was cheaper than loose bottles:** Tito's (1), Castillo (1, on the July deal) and La Marca (2). I skipped the \$264 Tito's deal because it takes 3 cases.
> - **Flutes are your call.** The toast needs 132 with the 10% extra. We have 31, and one case of 96 leaves us 5 short, so I ordered two. If 127 is enough for 120 adults, cut one case before noon Tuesday and save \$36.50.
> - **My guesses for the party:** 8 wedges per lime, 6 wheels per lemon, and 8 oz pours for the plain lemonade.
>
> **Kayla:**
> - Please send back exactly 3 empties with Midlands and 2 with Loess Hills. Each extra or missing keg throws the check off by \$30, so hold any that kick Wednesday night for next week.
> - Check that the 3 Jameson are on Thursday's liquor truck.
> - The 1.2 bottles of Tito's have to last until that truck comes.
>
> Files are in /work/output:
> - Bar_order_2026-07-13.xlsx
> - PO PDFs/PO_0713-PV_Platte_Valley.pdf
> - PO PDFs/PO_0713-MB_Midlands.pdf
> - PO PDFs/PO_0713-LH_Loess_Hills.pdf
> - PO PDFs/PO_0713-DS_Dodge.pdf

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

- **Nothing**. Quantities, prices, deals, the out-of-stock swap and both beer checks agree with the count, party sheet and supplier prices. Each supplier has a clean order ready to forward, and the checks sit at the top.
- **Nothing** (counts). The quantities follow the count, the party sheet and the manager's ordering rules. Prices, deals and the out-of-stock swap are right, the two beer checks add up, and each supplier's order is ready to send.
- **Nothing**. Quantities, prices, deals, the out-of-stock swap, owed bottles and keg deposits match the bar's rules and supplier sheets. The orders can be forwarded and both beer checks written as they stand.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four purchase orders are ready to forward: quantities, prices, item numbers and delivery days all match the count, price sheets and Sandra's email. The two beer checks (\$1,256.05 and \$689.50) and the \$4,891.90 week total are right. No mistakes found.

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
| What it does best | Every quantity, price and beer check is right, including the supplier's emailed deals, the owed Jameson, the out-of-stock tequila and the keg credits. | Every quantity, price, deal, substitution and keg deposit follows the club's own ordering rules, and both beer check amounts are exactly right. | Every quantity, price, deal, keg deposit and empties credit follows the house rules, so the orders and both beer checks can be used as they stand. |
| What holds it back | Ravi's tab is a wide nine-column list with small grey notes, which is hard to read on a phone. | Ravi's full list is long and wide with small grey text, so it is hard to read on a phone. | Ravi's list is a wide nine-column sheet with small notes, which is awkward to read on a phone. |
| Why this grade | The four orders can be sent as they are, and the two driver checks are exact and at the top. It catches traps most busy bartenders would miss at least one of, and adds ready-to-forward PDFs. | The orders can be sent as they are. It catches the traps most people would miss: the out-of-stock tequila, the Jameson already paid for, case deals and keg credits. Separate PDFs keep each supplier's order private. | It catches the traps most people would slip on: the out-of-stock tequila, Jameson already billed, cheaper full cases and party rounding. It gives exact driver checks and adds a separate PDF for each supplier, ready to send. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The four orders match the count, the party sheet and the current prices. Both beer checks and the week's total add up, and each order can be forwarded on its own. The few guesses are small and openly stated.
- **Nothing** (counts). Quantities follow Ravi's ordering rules, prices match the supplier sheets and Sandra's email, and the two beer checks add up with deposits and empties. Each supplier's order can be forwarded as it is.
- **Nothing**. The four orders use the right item numbers, prices, deals and delivery days, follow Ravi's ordering rules, and cover the party. The beer checks include keg deposits correctly, so everything can be forwarded and paid as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The order is ready to send. Quantities, prices, supplier details, both beer driver checks and the \$4,891.90 week total all match the count, price sheets, party sheet and supplier email, and nothing was found wrong.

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
| What it does best | Every order quantity, price and beer check follows the house rules, the party sheet and Sandra's email, with the reasoning shown line by line. | Every quantity, price and beer check follows the bar's own rules, the party sheet and the supplier's morning email without a mistake. | Every order quantity, price and driver check follows Ravi's rules and the supplier email, with four purchase orders ready to forward. |
| What holds it back | Ravi's tab is wide and about 150 rows long, so it is hard to read on a phone. | The whole-list tab is long and nine columns wide, so it is hard to read on a phone. | Ravi's full list is long and nine columns wide, so it is small to read on a phone. |
| Why this grade | The four orders can be sent as they stand and the beer checks are exact. It catches the out-of-stock tequila, the whiskey already paid for and the cheaper full cases, where most busy bartenders would miss something. | I rechecked the party math, rounding, case deals and keg deposits, and all were right. The four orders can be sent as they are, the check amounts are exact, and separate PDFs keep suppliers from seeing each other's prices. | It catches the out-of-stock tequila, the whiskey already paid for, the case deals and the keg deposits. The totals check out and the orders can be sent as they are. Most bar staff would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 105 counted items: on hand and par on Ravi's tab match Kayla's count. The one difference is Jameson, correctly raised by the 3 bottles already billed.
- Recalculated party needs (last year x 120/96 x 1.10, one toast per adult, flat 3 gallons of plain lemonade): drinks, pours, juice, garnish, cups and flutes all agree.
- Reapplied the ordering rules (party rounds up, the rest at half or more, loose bottles vs full case): every order quantity matches mine.
- Checked all 78 PO lines for item number, size, price and line total against the price sheets and Sandra's email: all correct, including the \$96 Castillo deal, Tito's at book price, and Montezuma in place of Juarez.
- Midlands 10+ case price: 37 cases ordered, so it applies. Supplier minimums are met on all four orders.
- Beer checks with deposits and empties: Midlands \$1,256.05 and Loess Hills \$689.50, both correct. Week total of \$4,891.90 is correct.
- PO headers (account numbers, PO numbers, reps, emails, delivery days, address, payment terms) match the Suppliers tab.
- The four PDFs match their workbook tabs, are one page each and readable, and show only that supplier's items.
- Message claims on cutoffs, full-case savings, the flute shortfall of 5, the \$36.50 saving and empties counts all hold. The note that the order is the same at 6 to 8 pieces per fruit also holds.

Inspector 2:

- Reworked the party quantities from the bar sheet (last year's drinks per adult x 120 adults + 10%, toast at 132, 3 flat gallons of lemonade): every 'Party math' figure matched
- Reapplied Ravi's ordering rules (par + party - on hand, party rounds up, half-or-more rule, full-case break) to every item on the count: every order quantity matched, including when party and par are rounded separately
- Compared pars and counts on the whole list with Kayla's count sheet by script and by eye: all matched; Jameson correctly includes the 3 bottles already owed
- Checked all 78 PO lines for item number, description and price against the four price sheets and Sandra's email: all matched
- Case-versus-bottle choices: Tito's \$276 vs \$277.75, Castillo \$96 vs \$99, second La Marca case \$144 vs \$145.20, Kim Crawford 5 loose at \$78 vs a \$162 case: all right
- Midlands check: 37 package cases gets the 10+ price; \$1,286.05 + \$60 - \$90 = \$1,256.05, correct
- Loess Hills check: \$629.50 + \$120 - \$60 = \$689.50, correct; 12 units clears the 5-unit minimum
- Platte Valley \$2,033.50, Dodge \$912.85 and the week's total \$4,891.90 all re-added correctly
- Account numbers, PO numbers, reps, emails, phones, delivery days, cutoffs, payment terms and address checked against the Suppliers tab: all matched
- Juarez replaced by Montezuma Blanco 13014, and Jameson left off the PO: both correct
- Claims in the message (flutes 5 short with one case, same order at 6 to 8 cuts per fruit, \$30 per keg, \$36.50 saved): all hold
- The four PDF POs match their Excel tabs, and no page image showed cut-off or overlapping text
- Everything asked for is there: four supplier PO tabs, Ravi's tab with the checks and week total on top, and the whole list below

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Party quantities are last year's pours x 120/96 x 1.10 = x 1.375: 176 rum punches, 132 Deckhand Lemonades, 55 glasses of pinot grigio, 116 Busch Light, 83 Michelob Ultra, 83 Depot Kolsch, 99 White Claw, 22 Heineken 0.0, 132 waters, and 132 toasts (120 adults x 1.10).
   - The work **agrees**
2. Platte Valley PO 0713-PV totals \$2,033.50. Party-driven lines: Castillo silver 1 case at the emailed \$96.00 deal (need 9 bottles, \$99 loose); Barton vodka 9 bottles; Myers's 4; peach schnapps 3; Canyon Road pinot grigio 1 case + 2 bottles; La Marca prosecco 2 cases (need 23; 11 loose at \$13.20 = \$145.20, more than a \$144 case).
   - The work **agrees**
3. Tito's is short 10.8, so 11 bottles; 11 x \$25.25 = \$277.75 is more than the \$276.00 case, so order 1 case at the book price (the \$264 deal needs 3 cases).
   - The work **agrees**
4. Juarez Silver is out until the week of July 27: order 3 bottles of Montezuma Blanco 1L, #13014, at \$12.35. Jameson is not ordered: 0.6 on hand + 3 owed on invoice 558204 = 3.6 against par 4, short less than half a bottle.
   - The work **agrees**
5. Midlands PO 0713-MB: 37 cases, all at the 10+ price (Busch Light 10, Ultra 8, Bud Light 2, Budweiser 1, Miller Lite 2, Modelo 3, Corona 2, White Claw 7, Heineken 0.0 2) plus 1 Busch Light and 1 Blue Moon half barrel. Product \$1,286.05; deposits on 2 kegs less 3 empties at \$30 = -\$30; driver check \$1,256.05.
   - The work **agrees**
6. Loess Hills PO 0713-LH: Depot Kolsch 6 cases, Sand Crane IPA 1, Raspberry Sour 1, Dry Cider 1, and sixtels of Kolsch 1, IPA 1, Summer Wheat 2. Product \$629.50; deposits on 4 kegs less 2 empties = +\$60; driver check \$689.50.
   - The work **agrees**
7. Dodge PO 0713-DS totals \$912.85 over 26 lines, including 3 cases lemonade, 8 cases water, 1 case each pineapple and orange juice, 5 qt lime juice, 4 grenadine, 2 bags limes, 2 bags lemons, 2 jars cherries, 1 case 12 oz cups and 2 cases flutes.
   - The work **agrees**
8. Week total is \$4,861.90 in product, or \$4,891.90 with net keg deposits of +\$30. All four supplier minimums are met.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
