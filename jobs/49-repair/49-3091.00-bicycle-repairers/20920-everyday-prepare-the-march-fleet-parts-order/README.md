# Prepare the March fleet parts order

[All jobs](../../../README.md) › [Repair](../../README.md) › [Bicycle Repairers](../README.md) › everyday assignment for O\*NET task 20920

> **O\*NET task:** Order bicycle parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a delivery fleet's monthly inspection log and stock count into two ready-to-sign supplier purchase orders, with a pull list by unit and an order quantities sheet. |
|:---|:---|
| Employer (invented) | Fort Point Cycle Freight, LLC (cargo-bike delivery company), Boston, MA |
| To hand over | Excel workbook with two purchase orders, a pull list by unit and an order quantities sheet |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order FS-2603-014**  
> **Queue:** Fleet Shop / Parts  
> **Opened:** Wed 03/11/2026, 8:20 AM  
> **Requested by:** Keisha Dubois, Fleet Manager  
> **Assigned to:** Raymond Jordan, Fleet Mechanic  
> **Due:** Thu 03/12/2026, 12:00 noon  
> **Subject:** March parts order, fleet bikes and trailers
>
> Raymond,
>
> Tyrone and Kayla finished the March inspection yesterday and Kayla counted the shelves afterward. I need the parts order for the service weekend, March 21 and 22. Everything has to be on our dock by Thursday, March 19.
>
> Work from the inspection log, the fleet register and the stock count. Both suppliers' lists are this morning's. Arjun's email covers what is still open from February. Nothing is open with Merrimack.
>
> Follow FS-07 Rev. 4 for limits, quantities and supplier choice.
>
> Send me one Excel workbook, built on our PO form, containing:
>
> 1. The PO to Merrimack, number 2603-01.
> 2. The PO to Tri-River, number 2603-02.
> 3. The pull list by unit. Tyrone will bin the parts from it, so it has to cover shelf parts as well as ordered ones. Give the reading or note behind each line.
> 4. An order quantities sheet, one line per item ordered: count, due in, pulled, min, par, quantity ordered, supplier. I check these before I sign.
>
> Date both POs March 12. Every line needs the supplier's item number and net price, and the totals must be final, with freight and tax. Put any cancellation or substitution on the PO itself. Leave the approval line blank.
>
> I will sign and send Thursday afternoon. I don't want to rework quantities or have a box come in with parts that don't fit.
>
> Keisha
>
> **Attachments:** inspection_log_2026-03.xlsx, fleet_register.xlsx, stock_count_2026-03-10.xlsx, FS-07_parts_standard_rev4.pdf, merrimack_dealer_list_2026-03-11.xlsx, tri-river_stock_feed_2026-03-11.csv, tri-river_open_orders.eml, PO_form.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-07\_parts\_standard\_rev4.pdf](inputs/FS-07_parts_standard_rev4.pdf) · PDF, 5 KB
- [PO\_form.xlsx](inputs/PO_form.xlsx) · Excel workbook, 8 KB
- [fleet\_register.xlsx](inputs/fleet_register.xlsx) · Excel workbook, 8 KB
- [inspection\_log\_2026-03.xlsx](inputs/inspection_log_2026-03.xlsx) · Excel workbook, 9 KB
- [merrimack\_dealer\_list\_2026-03-11.xlsx](inputs/merrimack_dealer_list_2026-03-11.xlsx) · Excel workbook, 14 KB
- [stock\_count\_2026-03-10.xlsx](inputs/stock_count_2026-03-10.xlsx) · Excel workbook, 8 KB
- [tri-river\_open\_orders.eml](inputs/tri-river_open_orders.eml) · email, 1 KB
- [tri-river\_stock\_feed\_2026-03-11.csv](inputs/tri-river_stock_feed_2026-03-11.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PO\_2603\_March\_parts\_order.xlsx](output/PO_2603_March_parts_order.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keisha,
>
> The March parts order is ready for your check and signature: both POs, the pull list, and the order quantities, in one workbook built on our PO form. The approval lines are blank.
>
> | PO | Supplier | Lines | Merchandise | Freight | Tax | Total |
> |---|---|---|---|---|---|---|
> | 2603-01 | Merrimack | 13 | \$1,146.00 | \$0.00 | \$71.63 | **\$1,217.63** |
> | 2603-02 | Tri-River | 13 | \$1,297.55 | \$0.00 | \$81.10 | **\$1,378.65** |
>
> **Check before you sign**
> - **Substitution, 2603-01 line 4:** Neither supplier can deliver the long-tail pad, Shimano D03S-RX, in time. I ordered 12 pairs of Shimano N03A-RF, also resin, which both suppliers list for our BR-MT520 brakes. LT-05 gets the new pads front and rear, and the other long-tails use the four pairs on the shelf.
> - **Cancellation, on 2603-02:** The four 11-42 cassettes on PO 2602-02 have slipped to April 20. The PO cancels them, and I ordered four from Merrimack instead.
> - **Backorder kept:** The three e9 chains on PO 2602-02 are due March 18, so I counted them as due in. If they slip, the five from Merrimack still cover the weekend.
> - **One-off part, 2603-01 line 13:** LT-03's rear wheel is 6-bolt, so our stocked Center Lock rotor won't fit. I ordered one RT66 180 for that job.
>
> **Timing:** Tri-River needs three business days, so their order has to ship by Monday, March 16. That is stated on the PO.
>
> **Notes on the sheets**
> - FL-09 is on insurance hold, so nothing is pulled or ordered for it.
> - I added a "Take from" column to the pull list so Tyrone can see whether each part comes from a shelf bin or a PO line.
> - I also added a line on both POs asking the supplier to call before backordering or substituting anything. Strike it if you don't want it.
> - Prices and availability are from the March 11 lists.
>
> The workbook is `output/PO_2603_March_parts_order.xlsx`.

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

- **Nothing**. Parts, quantities, supplier choices, prices and totals agree with the inspection log, stock count and shop rules. The unusual wheel, the substitute brake pads and the cancelled backorder are handled correctly, so the orders can be signed.
- **Nothing** (counts). Every part, quantity, price, supplier choice and total agrees with the inspection log, stock count and shop rules. The cancellation and the substitute brake pad are on the orders, so the manager can check, sign and send.
- **Nothing**. Quantities, part fit, prices, supplier choices and totals agree with the inspection log, stock count, shop rules and supplier lists. The cancellation and substitution are on the orders, which are ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both purchase orders are ready to sign: parts, quantities, prices, freight and tax all match the inspection log, shelf count and supplier lists. The awkward cases, such as the odd rear wheel, out-of-stock pads and late cassettes, are handled correctly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every part, quantity, supplier choice and total checks out against the inspection log, stock count and shop standard, including the awkward exceptions. | Every quantity, price, supplier choice and fit trap checks out, including the 6-bolt rotor, resin pad substitution, cancelled cassettes and old-number pads. | Every quantity, supplier choice and price follows the shop standard, including the awkward cases like the 6-bolt rear wheel and the late cassettes. |
| What holds it back | The pull list never sends Tyrone to the three backordered chains arriving March 18; it points those bikes to the new Merrimack order instead. | The order quantities sheet prints very small, and the pull list never points Tyrone to the three chains arriving on February's order. | The pull list never says which e-bike chains come from the February backorder arriving March 18, so binning those needs a moment's thought. |
| Why this grade | Keisha can sign both orders without rework. It catches the odd six-bolt wheel, out-of-stock pads, late cassettes, bike on hold and double chains, where most mechanics would miss at least one, and shows its reasoning. | The manager could sign both orders as they stand. Parts fit, quantities follow the shop's rules, totals are final, and each line shows its reason. Most experienced mechanics would slip on at least one of the many traps. | Both orders can be signed as they stand. Parts fit, quantities and totals check out, and the cancellation and substitution are on the orders. Most experienced mechanics would slip on at least one of the many traps here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked quantities, item numbers, prices, supplier choices and totals against the inspection log, stock count, shop standard and price lists, and they agree. The substitution and cancellation are on the orders, so they are ready to sign.
- **Nothing** (counts). Quantities, part fits, supplier choices, prices and totals all match the inspection log, stock count and shop standard. The substitution and cancellation are on the orders, and the approval lines are blank, ready to sign.
- **Nothing**. Parts, quantities, prices, supplier choices and totals agree with the inspection log, stock count and shop rules. The substitution, cancellation and odd wheel are handled correctly, so both orders can be signed and sent.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both orders are ready to sign: parts, quantities, prices, suppliers and totals all match the inspection, stock count and price lists. The late cassettes, the out-of-stock pads and the one odd wheel are handled correctly, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Quantities, supplier choices and fit are all correct, including the odd 6-bolt wheel, the pad substitution and the slipped cassette backorder. | Every quantity, part fit and supplier choice follows the shop standard, including the 6-bolt rotor, the substitute resin pads and the cancelled cassettes. | Every quantity, supplier choice and price follows the shop standard, including the odd 6-bolt wheel, the substitute pads and the cancelled cassettes. |
| What holds it back | The order quantities sheet prints very small, and the pull list's long rows are dense for someone binning parts. | The order quantities sheet is wide and prints very small, so checking it on paper is harder than it should be. | The order quantities sheet is wide and prints small, and the supplier notes are plain text that could stand out more. |
| Why this grade | The manager can sign both orders as they stand. Every part fits, the totals are final, and the shop's rules are followed throughout. Most experienced mechanics would slip on at least one of the many exceptions. | The manager can sign both orders without reworking anything. Parts fit, totals are final, and late items are handled properly. Most experienced mechanics would miss at least one of the many small catches here. | The manager can sign both orders as they stand. The parts fit, the counts and totals check out, and the traps in the files were caught. Most experienced mechanics would slip on at least one of them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the pull list from the inspection log, the fleet register and the FS-07 limits: all 73 lines match on unit, position, part and quantity. FL-09 is correctly left out, and so are parts already fitted during inspection.
- Reworked all 49 stock-count lines (count + due in - pulled, against min and par, rounded to the order multiple): the same 25 stock lines need ordering, plus the LT-03 non-stock rotor, with identical quantities.
- Checked supplier choice on every line against net price and full availability: all correct. X10 chain and 62-406 tire go to Tri-River because Merrimack is short. The e9 chain and 11-42 cassette go to Merrimack.
- Compared item numbers, descriptions, units and net prices on both POs with the March 11 lists: all match.
- Recalculated the Merrimack PO: merchandise 1,146.00, freight 0, tax 71.63, total 1,217.63. It matches.
- Recalculated the Tri-River PO: merchandise 1,297.55, freight 0, tax 81.10, total 1,378.65. It matches.
- Checked the pad substitution: D03S-RX is out at both suppliers until after March 19. N03A-RF is resin, is listed for BR-MT520, is cheaper at Merrimack with 22 available, and is marked SUB on the PO.
- Checked the backorders: the cancellation of the 4 cassettes on PO 2602-02 line 3 is noted on the Tri-River PO. The 3 e9 chains due 3/18 are counted as due in and not reordered.
- Checked fit exceptions: LT-03 rear gets a 6-bolt RT66 180 as NS, the front-loader shift inner is the 3100 mm, and the old-number B01S pads are used first. All correct.
- Checked the 'Take from' column: no bin is drawn beyond its count, and every PO line reference points to the right line.
- Traced the formulas on the PO and order quantities sheets: ranges and logic are sound, and stored values agree with them.
- Checked PO headers, dates, accounts, contacts, terms and the blank approval lines against FS-07 and the brief: correct.
- Viewed all five page images: nothing is cut off or overlapping.
- Checked the claims in the message, including the totals, the 3/16 ship-by date and that the Merrimack chains cover the weekend if the backorder slips: all hold.

Inspector 2:

- Built the pull list independently from the inspection log, register and FS-07: all lines match, including the LT-03 6-bolt rotor, FL-07 rotor at minimum with new pads, CU-03 rotor at minimum, two chains per front-loader, and FL-09 left out
- Recalculated count + due in - pulled against min and par for every stock line: all 26 order quantities match, and nothing below min was missed (oil, cleaner and wet lube are included)
- Compared net price, full-quantity availability and order multiple at both suppliers: every line is with the right supplier (X10 chains and 62-406 tires correctly go to Tri-River because Merrimack is short)
- Checked supplier item numbers, units and net prices on both POs against the two price lists: no differences
- Recalculated totals: Merrimack 1,146.00 + 0 freight + 71.63 tax = 1,217.63; Tri-River 1,297.55 + 0 + 81.10 = 1,378.65; both match
- Checked the substitution: N03A-RF is resin, listed for BR-MT520, in stock, and marked SUB for D03S-RX, which is out at both suppliers until after the need-by date
- Checked February open orders: 4 cassettes cancelled with the original PO number, and 3 e9 chains kept and counted as due in on 3/18
- Checked shelf against PO sources on the pull list versus the count: no shelf bin is over-drawn and the PO line references are right
- Checked PO headers, dates, account numbers, contacts, terms and blank approval lines: correct
- Viewed all five page images: no clipped or overlapping text
- Checked the claims in the message (totals, line numbers, 3/16 ship date, e9 chain cover if the backorder slips): all hold

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides both complete POs, a unit-by-unit pull list and the order calculations, with the necessary substitution and cancellation recorded.
- **Muse Ember (Meta): nothing**. Pull list, order quantities and both POs reconcile to the inspection, stock count, FS-07 limits and March 11 supplier lists; totals, freight, tax, substitution, cancellation and blank approval are all correct and ready to sign.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PO 2603-01 to Merrimack has 13 lines, merchandise \$1,146.00, freight \$0 (over \$750), tax \$71.63 (6.25% of 1,146.00 = 71.625), total \$1,217.63. Lines: 5 KMC e9 136L (20-575), 1 CS-HG200-8 11-32 (21-030), 4 CS-M4100-10 11-42 (21-090), 12 N03A-RF pads (21-625), 6 B05S-RX pads (21-570), 1 SM-RT66-M rotor (22-115), 4 Big Ben Plus 55-559 (23-030), 4 Marathon 47-305 (23-090), 20 AV7 (23-540), 10 AV13 (23-555), 4 shift inner 3100 (24-525), 2 wet lube (26-040), 12 disc brake cleaner (26-075).
   - The work **agrees**
2. PO 2603-02 to Tri-River has 13 lines, merchandise \$1,297.55, freight \$0 (over \$1,000), tax \$81.10, total \$1,378.65. Lines: 5 KMC X8 (CHN04417), 15 KMC X10 (CHN04447), 3 CS-HG400-9 11-36 (CAS04584), 1 Gates CDX 122T belt (BLT05133), 13 Magura 8.P (PAD04650), 3 Storm HC 203 (ROT04766), 1 SM-RT56-S (ROT04773), 3 Big Ben Plus 55-406 (TIR04885), 6 Super Moto-X 62-406 (TIR04910), 10 AV3 (TUB05019), 6 bearings 6001-2RS (BRG05225), 3 pair VLG-649 grips (FIT05284), 1 Shimano mineral oil 1 L (FLU05337).
   - The work **agrees**
3. Front-loader chains: FL-01, 03, 04, 06 and 08 read 0.5 or higher on 10-speed and each needs two boxed chains for 186 links, so 10 are pulled. Count 3 less 10 is -7; back to par 8 takes 15. Merrimack is cheaper but has only 9, so all 15 go to Tri-River.
   - The work **agrees**
4. LT disc pads: 6 pairs of D03S-RX pulled against 4 on the shelf, so 12 ordered to reach par 10. D03S-RX is out at both suppliers until after March 19. The resin equivalent that fits BR-MT520 is N03A-RF (D02S and N04C are metal), cheaper at Merrimack at \$17.60, marked SUB on the PO.
   - The work **agrees**
5. Backorders on PO 2602-02: 3 KMC e9 136L land March 18 and count as due in (1 + 3 - 4 = 0, order 5 from Merrimack, as Tri-River has none). The 4 CS-M4100 cassettes are due April 20, so they do not count; 4 are bought from Merrimack and the Tri-River PO notes cancel that line.
   - The work **agrees**
6. LT-03 rear rotor (1.48 mm, minimum 1.5) is on a 6-bolt replacement wheel, so it needs one Shimano SM-RT66-M 180 mm, shown as NS on the pull list, not the stocked Center Lock RT64. No RT64 is ordered.
   - The work **agrees**
7. Limits that change the pull list: FL-07 rear rotor at 1.80 and CU-03 front rotor at 1.50 are at minimum and replaced, with new pads (FL-07 rear pads despite 2.2 mm). FL-10 front pads are replaced for oil. Cassettes go to FL-03, FL-06, LT-03, LT-07 and PB-03 only. LT-02, LT-06 and PB-04 keep their chains at 0.5. FL-09 gets nothing (insurance hold).
   - The work **agrees**
8. Pulled from the shelf but not ordered because stock stays at or above min: V-brake shoes (4 pair), Marathon 37-622, AV17 tube, 2300 mm shift inner, pedals, bell. The 2 old B01S pads are used first for the CU bikes, leaving 0 B05S and an order of 6. Brake cleaner, mineral oil and wet lube are ordered although no unit draws them, because their counts are below min.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
