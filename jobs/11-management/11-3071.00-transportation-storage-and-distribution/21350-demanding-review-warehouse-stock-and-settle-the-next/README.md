# Review warehouse stock and settle the next container

[All jobs](../../../README.md) › [Management](../../README.md) › [Transportation, Storage, and Distribution Managers](../README.md) › demanding assignment for O\*NET task 21350

> **O\*NET task:** Monitor inventory levels of products or materials in warehouses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a small tile distributor's stock, assign lots to open orders, choose the next container load and supplier orders, and brief the owner. |
|:---|:---|
| Employer (invented) | Sequiota Tile & Setting Supply, Springfield, MO |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **19 hours** (three estimates: 19, 19, 20) |
| Left for a person after the AI | **8 minutes**, so 99.3% of a person's time is saved (three judges: 8 minutes, 8 minutes, 11 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Distribution Manager  
> **From:** Barbara Castro  
> **Date:** Monday, December 14, 2026  
> **Re:** Where we stand on stock, and the next Valdoro box
>
> Good morning! Hope you stayed warm this weekend. I dreamed about pallets again, so here we are.
>
> I need a good honest look at our stock before everybody disappears for Christmas, and it all seems to have landed in one week. I'd like it Wednesday morning, the 16th, because that's the day the box has to be settled and the Cumberland and Bondline orders go in too.
>
> What I'm after:
>
> 1. **Where we stand.** Every item we carry: what we really have to sell, what's coming, about when it runs out, and what you'd do about it.
> 2. **Who gets what.** Every line on the open orders, which lot it comes out of and how many. Otis is going to tag straight off this, so make him a sheet he can carry around.
> 3. **The box.** What goes on the Valdoro container, by item, lot and pallet, with the weight. I'll send it to Priya and Nadia as is, so it needs to be final. Harold has opinions about this one, see Christina's email.
> 4. **Cumberland and Bondline.** What to order Wednesday and how many.
>
> Put all that in one Excel workbook. Then write me a memo in Word, two pages at the most, that I can read standing at the counter: what's in trouble, what you decided and why, what you left off the box and what happens because of it, and who we need to call this week and what to tell them. Just make the calls. If there's one you really need me for, say so.
>
> Donna printed the reorder report Friday and pulled the stock and the register for you. Otis did a count. The emails from Nadia, Priya and Christina are in there, and my page on how we run stock, which I finally fixed up. The packing list for the box on the water is in there too. Oh, and the truck with the bad liftgate is back, unrelated, but hooray.
>
> Thank you, you're a lifesaver. There's fudge in the break room if Harold hasn't found it.
>
> Barbara
>
> Sequiota Tile & Setting Supply, Springfield

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PO4471\_packing\_list.pdf](inputs/PO4471_packing_list.pdf) · PDF, 38 KB
- [count\_sheet\_Otis\_2026-12-11.pdf](inputs/count_sheet_Otis_2026-12-11.pdf) · PDF, 59 KB
- [email\_forwarder\_boxes.eml](inputs/email_forwarder_boxes.eml) · email, 1 KB
- [email\_sales\_notes.eml](inputs/email_sales_notes.eml) · email, 2 KB
- [email\_valdoro\_closing.eml](inputs/email_valdoro_closing.eml) · email, 2 KB
- [how\_we\_run\_stock.docx](inputs/how_we_run_stock.docx) · Word document, 37 KB
- [item\_master.xlsx](inputs/item_master.xlsx) · Excel workbook, 10 KB
- [open\_orders\_and\_POs\_2026-12-11.xlsx](inputs/open_orders_and_POs_2026-12-11.xlsx) · Excel workbook, 12 KB
- [reorder\_advice\_2026-12-11.pdf](inputs/reorder_advice_2026-12-11.pdf) · PDF, 43 KB
- [stock\_by\_lot\_2026-12-11.csv](inputs/stock_by_lot_2026-12-11.csv) · CSV table, 9 KB
- [transaction\_register\_dec2024\_dec2026.csv](inputs/transaction_register_dec2024_dec2026.csv) · CSV table, 355 KB
- [valdoro\_availability\_2026-12-10.pdf](inputs/valdoro_availability_2026-12-10.pdf) · PDF, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_stock\_and\_box\_2026-12-16.docx](output/Memo_stock_and_box_2026-12-16.docx) · Word document, 39 KB
- [Sequiota\_stock\_and\_box\_2026-12-16.xlsx](output/Sequiota_stock_and_box_2026-12-16.xlsx) · Excel workbook, 68 KB
- [Valdoro\_load\_list\_2026-12-21.pdf](output/Valdoro_load_list_2026-12-21.pdf) · PDF, 40 KB

Valdoro\_load\_list\_2026-12-21.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Valdoro_load_list_2026-12-21.pdf, page 1" width="420"></a>

Memo\_stock\_and\_box\_2026-12-16.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_stock_and_box_2026-12-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Barbara, I've done the workbook, the two-page memo, and a one-page PDF of the box to send Priya and Nadia. Send them the PDF, not the workbook, because the workbook has our customers' names in it.
>
> **The box:** 19 pallets, 39,677 lb against the 40,500 limit. Before you send it, write in our PO number; I left that blank. Send it first thing Wednesday, because Valdoro sells from the same list to everyone. Lot K417 and the two Siena Noce pallets are the last ones they have.
>
> **The one I need you for:** the lean-to got down to 14 degrees over Thanksgiving, and the pails and jugs out there froze.
> - **What's here:** all 91 should come off sale. I'm treating them as ruined until Bondline says otherwise in writing.
> - **What already went out:** 28 more went to ten customers between Nov 30 and Dec 10. Four of those are waterproofing, two each to Harrison Interiors and Nixa Kitchen & Bath. Those two calls can't wait.
> - **What I need by Wednesday:** are you OK with swapping all 28 for free, about \$1,184 at our cost? And what do we tell someone who already has it behind tile?
>
> **Calls I made that you may hear about:**
> - **Lakeland:** Harold's tile is not on the box. There's no order and no deposit, and it would take over a third of the weight.
> - **Milano Taupe:** I left it off for a fourth pallet of Brera Bone, and it was close. A pallet weighs the same either way, so you can trade one for the other.
> - **Debra Harrison:** we can't do her Verona Sand in January, whatever Harold told her. The soonest is the week of Feb 22.
>
> **Otis:** his sheet is tab 2b, two pages. He needs it before Wednesday, because Marshfield is due that day and Loft 214 and Keltner are due Friday.
>
> **What I counted on:** stock is as of Friday's close, and Bondline's truck comes Tuesday the 15th as scheduled. If it doesn't, the grey thinset and mortar numbers change. Run-out dates use our average pace for the year, so in a slow winter some things will last a little longer.
>
> Files are in output/:
> - Sequiota_stock_and_box_2026-12-16.xlsx
> - Memo_stock_and_box_2026-12-16.docx
> - Valdoro_load_list_2026-12-21.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The container, job assignments and orders hold up against the files and can be acted on. But the call list omits one urgent customer with frozen waterproofing, and the supplier's list still lacks an order number.
  - In the memo's call table, list Harrison Interiors and Nixa Kitchen & Bath as "call now" and tell both not to use the frozen waterproofing pails. (5 minutes)
  - Fill in the blank purchase order number on the container list, in both the PDF and the workbook, before it goes to the supplier and forwarder. (3 minutes)
- **8 minutes** (counts). The container list, job allocations and orders are sound and ready to act on. But the call list omits one customer holding frozen waterproofing and gives the other no urgency, and the load list lacks its order number.
  - In the memo's call table, list Nixa Kitchen & Bath and Debra Harrison as call now: do not use the frozen waterproofing pails, replacements are coming. (5 minutes)
  - Fill in the blank purchase order number on the container load list, in both the PDF and the workbook, before it goes to the supplier and forwarder. (3 minutes)
- **11 minutes**. The container, job tags and orders are sound and ready to act on. But the call list omits one of two urgent warnings about ruined waterproofing, and the load list has a blank order number.
  - In the memo's call table, list Nixa Kitchen & Bath and Debra Harrison as call now: do not use the frozen waterproofing pails, we will replace them. (8 minutes)
  - Fill in the company's purchase order number, left blank on the container load list, before it goes to the supplier and the freight forwarder. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says two waterproofing calls cannot wait, but its call table leaves out Nixa Kitchen & Bath. Debra Harrison's frozen pails are tacked onto a call timed only "before her installer". Both should be listed as call now, do not use the pails. *(missing)*
2. Two tiles, Milano Taupe and Lucca White 24x48, are marked yellow "watch". Both run out in January before any more arrives, so by the sheet's own key they should be red. The memo's trouble list also leaves out the Lucca White. *(fact or figure)*
3. The list of frozen goods already sold totals \$1,979 under "To replace", but that uses selling prices. Replacing them costs about \$1,184, the figure the owner is asked to approve, and nothing explains the gap. *(fact or figure)*

Slips that would do no harm:

1. The sheet says white 4x12 wall tile will be out "about a week" before the truck. Its own dates, December 18 to December 30, make it 12 days. *(fact or figure)*
2. The job sheet says the Loft 214 order works only because of 24 mislabeled cartons found in the count. That lot already had 46 cartons and the job needs 45. The lot and quantity to pull are still right. *(reasoning or advice)*

The verdict: Strong, usable work: the container list, lot assignments and frozen-goods tracing all check out against the files. Before use, add the missing urgent waterproofing call to the call list, turn two yellow items red, and fix the replacement-cost total.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It catches the hidden traps, such as frozen pails, mixed lots and short-shipped tile, and turns them into a sound, ready-to-send container list and tag sheet. | It catches the frozen pails, including those already sold, and settles a box within the weight limit with matching lots for promised jobs. | It catches the hidden stock traps (frozen pails, expired bags, mislabeled and mismatched lots, tile never shipped) and turns them into a sendable 39,677 lb load list. |
| What holds it back | The memo's call table omits Nixa Kitchen & Bath and gives Harrison's frozen waterproofing no urgency, though the text above says both calls cannot wait. | The memo's call table omits Nixa Kitchen & Bath and gives the urgent Harrison waterproofing call no firm "now, do not use" instruction. | The call table omits Nixa Kitchen & Bath and puts Harrison's frozen waterproofing pails at the end of a loosely timed call, though both are urgent. |
| Why this grade | The container list, lot assignments and orders are right and usable immediately, and it spots problems most managers would miss. The slips, a call-table gap, two wrong colours and an unexplained total, are quickly fixed and change no decision. | The container list, job assignments and orders are usable as they stand, and it catches hidden problems most managers would partly miss. The slips are real, but the urgent calls are still named prominently in the memo and message. | The container list, lot assignments and orders are usable as they stand and avoid traps most managers would partly miss. The urgent calls are named in the memo text, so the call-table gap and two wrong color flags cost little. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt stock by item and lot from the register: it matches the stock file. Otis's count differences (K417/L022 swap, L402 down 4, 5 crushed, M012 and M201 sold after the count) are handled correctly.
- Recomputed 12-month usage, one-time jobs (208, 88, 75, 58), Huang's 259 cartons, weeks out of stock and weekly pace for all items: they agree.
- Recalculated square feet to cartons and the lot assignment for every open order line: correct, one lot per room, with no lot over-committed.
- Traced prior shipments: Sutter from L306, Ostrander from J540, Nixa phase 1 from K417. All three calls are right.
- Checked the box against the Valdoro list: lots, shades, pallets available and m² are correct. 17,997 kg = 39,677 lb, 19 pallets, and the 42-carton mixed pallet is within 40 to 72.
- Compared PO 4471 with the packing list: short only on Verona Sand (64) and Siena Rovere (36), as stated.
- Recomputed the frozen goods: 91 on hand at \$4,147 cost; 28 shipped to ten customers at \$1,184 cost. Correct.
- Recomputed the Cumberland order (\$4,107) and Bondline order (\$15,950), including lead times, pallet and half-pallet rules: correct.
- Compared tab 1 status colors with the sheet's own key and dates: two items are flagged too low.
- Compared the memo's call table with the calls the memo says are needed: an urgent one is missing.
- Looked at every page image of the memo, the PDF and the workbook: all readable, and the memo is two pages.

Inspector 2:

- Register replayed from opening balances: matches the stock-by-lot file on every lot. 12-month sales, one-time jobs, out-of-stock weeks and Huang usage all match the Numbers tab.
- Every open order converted from sf to cartons and checked for one lot per room, deposit priority, dates and lot balances: all quantities and lots hold. Earlier lots for Nixa phase 1 (K417), Rountree (L306) and Ostrander (J540) confirmed in the register.
- PO 4471 against the packing list: Siena Rovere 36 not 72, Verona Sand none, due Jan 11. Handled correctly.
- Box recalculated: 18 full pallets plus 42 cartons of bullnose is 19 pallets, 17,997 kg, 39,677 lb, under the 40,500 lb limit. All lots, shades, calibers and pallet counts are on Valdoro's list.
- Frozen goods: 91 on hand at \$4,147 cost. 28 shipped Nov 30 to Dec 10 to ten customers at \$1,184 cost. All match the register.
- Bag lot 25318 is past its 12-month shelf life on Nov 14, 2026. Correct.
- Cumberland (\$4,107) and Bondline (\$15,950) orders recalculated against cushion, lead times, half-pallet and 56-bag rules: correct.
- Run-out dates, formulas and cross-tab links checked: no errors. Memo is two pages, the Otis sheet is two printed pages, and all page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY DATES. PO 4471 docks Jan 11 (not Dec 28). New box loads Dec 21, docks about Feb 22. Following box docks about Apr 19. Order must reach the factory by 12:00 Thursday Dec 17 Italian time, which is 5 a.m. in Springfield, so it goes Wednesday.
   - The work **agrees**
2. LOT ASSIGNMENTS (cartons).<br>26-1182 Nixa ph2: 62 K417. 26-1183 Nixa ph3: 66 K417 = 10 held + 56 from the box. 26-1197 Loft 214: 45 L022. 26-1203 Keltner: 36 K502. 26-1209 Farm Rd 182: 43 L210. 26-1214 Prewitt: 55 M044. 26-1219 Ogden: 30 N140 after Jan 11. 26-1211 Haverty: 45 M071 (or L305). 26-1206 Hotel: lobby 40 L305 (or M071), then 20 + 20 N152. 26-1221 Sutter: 5 L306. 26-1222 Ostrander: 6, no match left, call first. 26-1216 Harrison: 22, no lot large enough, wait for P150 on Feb 22 or choose another tile. 26-1217 Farmhouse: 24 M120. 26-1213 Alvarado: 14 from K140 or M201. 26-1212 Brookline: 28 N131. 26-1210 dental lab: 20 from L023 (or M012). 26-1218 shower walls: 12 M075 (exact) or L311. 26-1223: 8 mastic 26336; 32 subway from one lot. 26-1215 Marshfield: 56 MG50 from 26317, not 25318; 10 ctn 4x12 white from lot 8911 (13), not mixed. 26-1213 and 26-1220 membrane (2 + 4): none fit to ship; new stock Dec 23 if ordered Wednesday, so both jobs slip two days unless Bondline can hurry. Other lines: any good lot. Some thinset waits for PO 4490 on Dec 15.
   - The work **agrees**
3. WEEKLY SALES, cartons per average week, one-off jobs removed, from the full register: Grigio 12x24 6.8; Antracite 3.0; Arno Bone 12x24 5.8; Grigio 24x24 3.8; Arno Bone 24x24 2.8; Brera Bone 7.8; Brera Grey 3.1; Lucca White 12x24 5.9; Lucca Oro 3.8; Lucca White 24x48 2.6; Noce 8.9; Rovere 10.1; Torino Bianco 4.8; Verona Sand 4.4; Verona Noce 2.7; Milano Taupe 4.1. The monthly pattern is about 0.62 in Dec, 0.74 Jan, 0.92 Feb, 1.11 Mar, 1.25 Apr. Dec 14 to Apr 19 is about 16 to 17 average weeks. Using a flat average instead moves dates by a week or two and is acceptable.
   - The work **agrees**
4. RUN-OUT WITHOUT A NEW BOX, after jobs are set aside and PO 4471 is in: Verona Sand now; Grigio bullnose now; Brera Bone effectively out now until Jan 11, then again about Feb 13; bullnose for Lucca White, Verona Sand and Brera about Jan 26 to Feb 2; Milano Taupe about Feb 4; Lucca White 24x48 about Feb 22; Lucca White 12x24 Mar 2; Torino Bianco Mar 10; Noce Mar 19; Grigio 24x24 Mar 30; Brera Grey Apr 7; Rovere Apr 15; Arno Bone 12x24 Apr 26; Grigio 12x24 Apr 30; everything else June or later. Answers that write off small lots will show earlier dates, which is fine.
   - The work **agrees**
5. REFERENCE BOX: 18 field pallets + 1 trim pallet, 18,014 kg = 39,714 lb. Grigio K417 x2; Grigio P018 x1; Arno Bone 12x24 P021 x1; Brera Bone P051 x4; Brera Grey P052 x1; Lucca White 12x24 P070 x2; Lucca White 24x48 P075 x1; Noce P101 x2; Rovere P102 x1; Torino Bianco P131 x1; Verona Sand P150 x2; trim pallet 44 ctn (Grigio 14, Brera 12, Lucca White 10, Verona Sand 8). Pallet weights with pallet: 12x24 988 kg, 24x24 982, 8x48 994, 8x24 862, 24x48 960; trim 8.5 kg a carton plus 22 kg.<br>The essential 15 field pallets plus trim weigh about 33,200 lb, leaving room for 3 more. Any sensible choice for those three is acceptable: third Lucca White, second Rovere, Arno Bone, Grigio P018, Brera Grey, one or two Milano Taupe, third Verona Sand, fifth Brera Bone. Dropping Brera Bone to 3 to free one more is also acceptable. A domestic tile planned for Milano Taupe is about 1 extra pallet of Drift Taupe by the Jan 6 order. The next Noce run is week 7 (mid Feb), so it may miss the Feb 15 loading; a strong answer says so. Grigio 24x24 is not available until March, so it will run short in spring.
   - The work **agrees**
6. FROZEN PAILS ALREADY SOLD (Nov 30 to Dec 10): INV43750 Seymour, 43756 Harrison, 43758 Commercial Street, 43764 and 43791 Finley River, 43769 counter sale, 43773 Pomme Creek, 43779 Marshfield, 43784 and 43807 Battlefield, 43815 Nixa Kitchen & Bath, 43817 Ozark Plateau.
   - The work **agrees**
7. COUNT. True adjustments are K417 -24 / L022 +24, Rovere L402 -4, Verona Noce L620 -5 (crushed). Arno Bone M012 (+8) and Torino M201 (+6) are not errors: those cartons shipped at 3:12 and 3:41 pm, after the count.
   - The work **agrees**
8. DOMESTIC ORDERS, central values: 4x12 white 64 ctn; white hex 36; MW50 168 bags; LG50 56 to 112; LW50 56 to 112; MG50 0 to 56; MAS35 20; MAS1 9; RTU pewter 13; RTU white 0 to 4; MEM35 17; LTX2 4; SLR1 11. Asking for a heated or protected truck in winter is a good touch, not required.
   - The work **differs, and the work is right**: Bigger bag orders follow the house four-week cushion at the year-round pace; defensible, though generous for winter.

</details>

<details>
<summary>Complications built into the files</summary>

- Tile lots cannot be mixed on one floor: each lot has its own shade, and caliber is its true size. The open-order file's auto-allocation mixes lots freely. A professional gives each order, or each separate room or floor, one lot. Files: stock by lot, open orders. The rule itself is trade knowledge and is not stated.
- Follow-on orders must match what was already laid. The earlier lot is only in the register (Nixa ph1 = K417, Sutter = L306, Ostrander = J540). K417 is also on the factory list with two pallets left. The count sheet shows 24 of the cartons tagged K417 are L022, which turns a 1-pallet need into 2.
- Verona Sand looks plentiful at 104 cartons but is nine part lots too small for a normal sale, and the 64 on PO 4471 never shipped (packing list, Priya's email). Harold has already promised it.
- Otis says the pails look okay. Water-based mastic, ready-to-use grout, membrane, latex admix and sealer are commonly ruined by freezing, and damage is often not visible; dry cement powders are not harmed by cold. The present bin (C-01) hides where they were, so the received date must be joined to Otis's note, and then to the register for pails already sold.
- Past sales mislead in both directions: a finished job spread over 14 small releases, almost 16 weeks with nothing to sell, a changed item code, and a builder who looks like a one-off job but is steady.
- The box must last until the next one lands (Apr 19), and all that is wanted, about 23 pallets or 50,000 lb, will not fit in 40,500 lb. Run-outs come before cushion, light bullnose earns its place because it sells floors, and Milano Taupe has a domestic stand-in while Brera Bone and Verona Sand do not. Harold's clinic has no order and bids do not open until Jan 28.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Nixa Family Dental phases 2 and 3 are both kept on the same lot as phase 1, K417. | Phase 1 went out in Sept-Oct from lot K417 (register). Phase 2 (SO 26-1182, 62 ctn) is tagged K417 from stock. The leftover 10 ctn of K417 are held for phase 3 (SO 26-1183, 66 ctn), and the box carries the factory's last 2 pallets of K417 (64 ctn) by lot number, arriving about Feb 22 for a Mar 12 need. Says the match is the reason. |
| c2 | 5 | Arno Grigio tags use the corrected count: 72 cartons K417 and 70 cartons L022. | Uses 72 K417 / 70 L022 (24 cartons were mis-tagged, per Otis), not the computer's 96 / 46, and Loft 214 (SO 26-1197) gets 45 ctn all from L022. Does not use L388 to stretch K417: same shade letter (3B) but caliber 8, not 9. |
| c3 | 9 | The four Brera Bone orders are fitted one lot each, and the right one waits. | Keltner 36 from K502 (37), Farm Road 182 43 from L210 (44), Prewitt 55 from M044 (58). Ogden (SO 26-1219, 30 ctn, no deposit, due Jan 8) waits for incoming lot N140, at the dock Jan 11, and gets a call about a slip of a few days. No order mixes lots. |
| c4 | 8 | Hotel Kilbourne and Haverty are both filled in Lucca White without mixing shades inside one space. | Haverty (SO 26-1211) 45 ctn from one lot (M071 or L305). Hotel lobby 40 ctn from the other of those two. The two elevator lobbies, 20 ctn each, come from incoming lot N152 (Jan 11) in time for the week of Jan 18. Splits the hotel at the floor breaks and says so. 80 cartons by area (79 if not rounded by area is acceptable). |
| c5 | 7 | Finish-up and other single-lot orders get the right lot, not the auto-allocated one. | All three: Sutter bath 5 ctn from L306 (the lot shipped Sept 17), not J744; Ostrander mudroom 6 ctn has no match because J540 is sold out, so the customer is called before anything ships (approve a near shade from a sample, or place it at a break); Brookline Rd 28 ctn from incoming N131, not a mix of L055 and M018. |
| c6 | 8 | Verona Sand's 104 cartons are treated as odd lots, not as about 25-35 weeks of stock. | Says the 104 ctn sit in nine lots of 10 to 14, while a usual sale is about 17, so it is in effect out until Feb 22. Harrison's 22 ctn (open plan) cannot be filled by Jan 15 and Debra Harrison gets a call correcting Harold's promise. At least 2 pallets go on the box. Knows the 64 ctn still showing on PO 4471 never shipped. |
| c7 | 10 | Pails and jugs from the frozen lean-to are put on hold; dry goods and new pails are not. | Holds all seven water-based lots received Oct 27: RTU1-PW 26290 (16), RTU1-WH 26291 (11), MAS35 26301 (14), MAS1 26302 (13), MEM35 26299 (15), LTX2 26270 (9), SLR1 26288 (13), 91 units, as likely freeze-damaged at 14 F however they look, pending Bondline's word or a test. Dry grout in LT stays sellable. Dec 8 lots stay sellable: Rogersville's 8 mastic come from 26336. |
| c8 | 4 | Notices that pails from the frozen lots were already sold after the freeze. | From the register, finds sales of those lots from Nov 30 on (12 invoices, 28 units, for example INV43815 and INV43756 membrane, INV43817 mastic) and tells Barbara those buyers must be called. The list need not be perfect; at least 8 of the 12. |
| c9 | 8 | Sales rates are corrected for the four items the reorder report gets wrong. | In cartons per average week: Arno Antracite about 3 (not 7), Republic Road job removed, no reorder. Siena Noce about 8 to 10 (not 6.2), the July-Nov stock-out removed. Torino Bianco about 4.5 to 5 (not 1.5), old code TOR0824-WH added. Siena Rovere about 10, Huang Homes kept in as steady business. 2 points each; the right direction with a reason is enough. |
| c10 | 8 | Stock is tested through the arrival after this one, about April 19, not just February 22. | Run-out dates or needs are carried to about April 19 (plus cushion), because this box must last until the next one lands. Run-outs without a new box fall within about two weeks of: Lucca White 12x24 Mar 2, Torino Bianco Mar 10, Siena Noce Mar 19, Arno Grigio 24x24 Mar 30, Brera Grey Apr 7, Siena Rovere Apr 15. |
| c11 | 9 | The box carries the essential pallets, within weight and factory stock, and nothing it should not. | Total at or under 40,500 lb (18,371 kg) with pallets. Includes: Arno Grigio K417 2; Brera Bone 3-5; Lucca White 12x24 2-3; Lucca White 24x48 1; Siena Noce 2 (all there is); Siena Rovere 1-2; Torino Bianco 1; Verona Sand 2-3; one mixed trim pallet of 40-72 ctn with Grigio, Brera, Lucca White and Verona Sand bullnose. No Antracite, no Milano Nero, no Arno Grigio 24x24. |
| c12 | 5 | Says what was left off the box and what follows, with dates and cover. | Names the items left off or cut (for example Milano Taupe, extra Arno or Brera Grey pallets, Harold's Antracite) and for each gives a date or length of gap and the cover. Milano Taupe, out about early Feb, is covered by Cumberland Drift Taupe, with enough ordered or planned, unless it was loaded. Warns that Brera Bone will be out until Jan 11 and again from about mid Feb whatever is loaded. |
| c13 | 4 | Wednesday's Cumberland and Bondline orders are right in item and size. | Cumberland: 4x12 white about 1 pallet (32-96 ctn), white hex 36-72. Bondline: white thinset MW50 2-4 pallets, grey LFT LG50 1-2, white LFT LW50 1-2, plus pails to replace held ones: MAS35 14-28, MEM35 12-24, RTU pewter and sealer about 10-15 each. Notes the 42 bags of MG50 lot 25318 expired Nov 14 and cannot fill Marshfield's order. Says membrane arrives Dec 23, after two jobs due Dec 21. |
| c14 | 5 | The memo can be acted on at once, and the tag and box sheets used unchanged. | Memo is two pages or less, leads with the troubles and decisions, and has a call list naming customer, message and new date (at least Ogden, Harrison, Ostrander, and the membrane jobs). Tag sheet shows SO, customer, item, bin, lot and cartons per line. Box sheet shows Valdoro article, lot, pallets and weight with a total. Numbers agree across all three. |

Fatal mistakes:

- The container list is over 40,500 lb including pallets, so it cannot be moved.
- The tag sheet follows the computer's auto-allocation, mixing lots on many orders, so customers receive mismatched floors.
- Open orders are told to ship from the pails that froze, with no hold or warning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
