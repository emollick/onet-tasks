# Send the Monday low-stock notice

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › everyday assignment for O\*NET task 2684

> **O\*NET task:** Notify departments when supplies of specific items are low, or when orders would deplete available supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A seed company's order clerk checks stock against open orders and a large new purchase order, then notifies four departments about items that are low or short. |
|:---|:---|
| Employer (invented) | Coburg Ridge Seed Company, Eugene, OR |
| To hand over | Excel stock notice workbook and Word document with four department notes |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **5 minutes**, so 98.3% of a person's time is saved (three judges: nothing, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Order Desk chat, Monday, August 17, 2026**
>
> **Janet Dunn, 8:06 AM**  
> Good morning Dakota! Hope you got out to the river this weekend. Could you take the Monday stock notice today? Fresh reports are in the folder: stock status, open orders and open POs, all run at 7 this morning.
>
> **Janet Dunn, 8:08 AM**  
> One extra. Jonathan Duncan at Tri-River sent us their fall PO on Saturday (PO 60418, also in the folder). It isn't entered yet and it's a big one, so please run it through the New Order Check and count it in the notice, same as you did with Eola last week. I'd like everybody to know what it does to us before we say yes.
>
> **Samuel Taylor, 8:15 AM**  
> Morning, both! I'm on the phone with vendors at 2, so if my note reaches me by 1:30 I can deal with it on those calls. Thank you!!
>
> **Dakota Hicks, 8:17 AM**  
> Happy to. Same format as last week?
>
> **Janet Dunn, 8:20 AM**  
> Yes please. Two things back to me:
>
> 1. The stock notice workbook (.xlsx), with the same three tabs as last week's.
> 2. The notes to Samuel in Purchasing, Albert in the Mixing Room, Pamela in the Seed Lab and Walter in Sales, all four in one Word doc (.docx). I'll give them a quick read and send them out with the workbook.
>
> Last week's workbook and notes are in there to go by, along with the procedure and Albert's mix recipes.
>
> I'll call Jonathan myself once Walter has decided who gets what, so nothing to the customer from you. Thanks so much, you're a gem.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Mix\_Recipes\_2026.xlsx](inputs/Mix_Recipes_2026.xlsx) · Excel workbook, 10 KB
- [Open\_Orders\_081726.csv](inputs/Open_Orders_081726.csv) · CSV table, 26 KB
- [Open\_POs\_081726.csv](inputs/Open_POs_081726.csv) · CSV table, 2 KB
- [Stock\_Notes\_081026.docx](inputs/Stock_Notes_081026.docx) · Word document, 37 KB
- [Stock\_Notice\_081026.xlsx](inputs/Stock_Notice_081026.xlsx) · Excel workbook, 13 KB
- [Stock\_Notice\_Procedure.docx](inputs/Stock_Notice_Procedure.docx) · Word document, 38 KB
- [Stock\_Status\_081726.xlsx](inputs/Stock_Status_081726.xlsx) · Excel workbook, 13 KB
- [TriRiver\_PO\_60418.pdf](inputs/TriRiver_PO_60418.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stock\_Notes\_081726.docx](output/Stock_Notes_081726.docx) · Word document, 39 KB
- [Stock\_Notice\_081726.xlsx](output/Stock_Notice_081726.xlsx) · Excel workbook, 16 KB

Stock\_Notes\_081726.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stock_Notes_081726.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Stock_Notes_081726.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Janet, the stock notice workbook and the four notes are ready. **Samuel's note needs to reach him by 1:30**, before his 2:00 vendor calls. Walter's should go early too, because his answer on Tri-River changes how much Samuel buys.
>
> **Tri-River PO 60418 (\$53,435): we can't promise all of it today.** I counted it behind every order already on the books.
>
> | Drop | What we can do |
> |---|---|
> | 9/8, lines 1–4 | Yes, all four. The winter pea depends on PO 7718, which can ship 9/1. |
> | 9/22, hairy vetch, daikon and both inoculants | Yes, if POs 7709 (vetch) and 7728 (pea/vetch inoculant) hold their dates. |
> | 9/22, crimson clover and Winter Cover Mix | Only if the lab releases the 8,000 lb on hold, expected 8/26. If it fails, we have none for either line. |
> | 9/22, phacelia | 12 of 30 bags. None is on order, and seed ordered today could ship 9/23 at the listed lead time. |
>
> **Trouble even without Tri-River**
> - **Hairy vetch:** PO 7709 slipped a week and can't ship until 9/11. Petersen Bros, Muddy Creek and Finley Bottom will be late.
> - **Crimson clover and chicory:** both were low last week. Both are now short for orders from mid-September, with nothing on order.
> - **Tufted hairgrass:** still short. Upper Siuslaw's back order waits until 8/26 unless the lab releases our lot sooner.
> - **Printed 50-lb bags:** at last week's pace they run out about 9/9. An order placed today would be due about 9/14.
>
> In all, 7 items are short and 8 are low. Bluegrass and fiber mulch have cleared since last week.
>
> **Please know before you send**
> - "Can ship" dates for seed not yet ordered use the lead days on the stock report, counted as calendar days. Several open POs were given longer than that, so Samuel should confirm with the vendors.
> - Tri-River's PO adds up, but I had no price list to check its prices against.
> - I left the rep blank for Tri-River because the order isn't entered yet.
> - Quotes aren't counted. Walter's note flags Muddy Creek's quote 48261, which would leave us 40 lb short on crimson clover even if the lot is released and Tri-River is filled.
>
> Files are in output/:
> - Stock_Notice_081726.xlsx
> - Stock_Notes_081726.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 4 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The stock figures and late orders are right, and each department gets clear requests. The miscounted subject line and one-day-loose clover deadline do little harm, because the note puts clover on today's supplier calls.
- **4 minutes** (counts). The workbook and notes are sound and follow last week's format. But one ordering deadline is a day too late for a customer already booked, and the buyer and lab could act on it.
  - In the Purchasing and Seed Lab notes, change the crimson clover ordering deadline to Tuesday 8/18 for Harris Grange's booked order, keeping Wednesday 8/19 for Tri-River only. (4 minutes)
- **5 minutes**. The stock figures, shortages and order check hold up, and the notes are clear. But the only clover ordering deadline given is a day too late for a customer already booked, so the buyer could wait too long.
  - In the Purchasing and Seed Lab notes, say crimson clover must be ordered by Tuesday 8/18 to reach Harris Grange, a booked customer; Wednesday 8/19 only suits Tri-River. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Purchasing and Seed Lab notes give Wednesday 8/19 as the only crimson clover ordering deadline, tied to the unaccepted Tri-River order. Harris Grange, already booked for 9/21, needs seed ordered by Tuesday 8/18; waiting until 8/19 makes it a day late. *(reasoning or advice)*

Slips that would do no harm:

1. The subject line of the Purchasing note says there are four items to buy. The note itself and the workbook list eight items with an amount to buy. *(fact or figure)*

The verdict: The stock figures, shortages, affected orders and Tri-River check are all correct, and each department gets what it needs. The main flaw is a crimson clover ordering deadline one day too late for a booked customer; one subject line also miscounts the items to buy.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All fifteen flagged items and their balances match the raw reports, including seed used in mixes and the uncounted Tri-River order. | All 15 flagged items and their balances match my own recount, and each department gets clear, dated requests it can act on today. | All fifteen flagged items and their balances match a fresh recount of orders, mixes, holds and the uncommitted Tri-River order. |
| What holds it back | It gives Wednesday 8/19 as the crimson clover ordering deadline, though already-booked Harris Grange needs seed ordered by Tuesday 8/18. | The crimson clover ordering deadline of 8/19 is tied to the unaccepted order and misses that Harris Grange needs seed ordered by 8/18. | It gives Wednesday 8/19 as the clover ordering deadline, when booked customer Harris Grange needs seed ordered by Tuesday 8/18. |
| Why this grade | The stock figures checked out completely, and each department gets clear, prioritised actions. The one-day deadline slip matters little because Purchasing is told to raise clover on today's calls. The notes run long for a phone. | The stock math is right throughout, the big new order is tested properly, and the notes are ready to send. The missed one-day deadline matters little because Purchasing is calling vendors that same afternoon. | The stock figures are right, all four notes are ready to send, and the big order is clearly split into what can and cannot be promised. The clover deadline is a day off, but Samuel is calling vendors today. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every shortage, low item and affected order, and all match. The notes tell each person what to do. The clover wording errs on the cautious side, and Purchasing has the buying deadline; the subject-line miscount misleads nobody.
- **5 minutes** (counts). The counts, dates and shortages hold up, and the notes follow the usual format. But Sales must decide on a \$53,435 order, and its note leaves out a buying option that closes Wednesday. One added sentence fixes that.
  - Tell Sales that crimson clover bought by Wednesday 8/19 could also fill Tri-River's clover and cover mix by 9/22, so the lab release is not the only way. (5 minutes)
- **5 minutes**. The stock figures, flags and order lists are right and the notes are clear. But Sales, who decides on the big order, is wrongly told its clover depends only on the lab, hiding a buying option that closes Wednesday.
  - Correct the note to Sales: Tri-River's crimson clover and cover mix could also be filled with seed ordered by Wednesday 8/19, not only if the lab releases the held lot. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Sales note and the message to Janet say Tri-River's crimson clover and cover mix can be filled only if the lab releases the held lot. Clover bought by Wednesday 8/19 could also ship by 9/22, as the Purchasing note itself says. *(reasoning or advice)*

Slips that would do no harm:

1. The subject line of the Purchasing note says there are four items to buy. The note itself lists eight with quantities, or seven besides the late hairy vetch. The list in the body is complete and correct. *(wording)*

The verdict: The stock counts, shortages, dates and buying quantities are all correct, and the four notes are clear. The one real fault is that Sales and Janet aren't told crimson clover for Tri-River could still be bought by Wednesday 8/19.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 15 flagged items and their balances match my recount from the raw reports, including mix components and the new Tri-River order. | Counts every order, mix and incoming shipment correctly, then tells each department exactly what is short, when, and what it needs to do. | Counts every order, mix, held lot and incoming PO correctly, and turns them into dated, specific requests for each department. |
| What holds it back | Sales and Janet are told Tri-River's clover depends only on the lab, though clover ordered by Wednesday could also arrive in time. | Sales is told Tri-River's clover depends only on the lab, when seed bought by Wednesday could also arrive in time. | Tells Sales and Janet that Tri-River's clover depends only on the lab, when seed bought by Wednesday could also arrive in time. |
| Why this grade | The counts are right, last week's format is followed, and each department gets clear dates and requests. One buying option is missing from the Sales note, but Purchasing has it. Most clerks would slip more on this much counting. | The stock figures hold up, last week's format is followed, and all four notes are usable today. One missed option on the clover is cautious rather than harmful, and most clerks would slip more on this count. | The stock figures, affected orders and dates are right in a job where miscounts are common, and all four notes are usable today. One missed option on clover needs a one-line fix before Sales decides. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all balances from stock status, open orders (O/R/B/H, no quotes), recipes and the Tri-River PO: all 15 flagged items, 7 SHORT and 8 LOW, match the workbook, and none is missing
- Recalculated formulas and 'to get back to reorder pt' figures: all correct
- Rebuilt the run-out sequence for each SHORT item: all 21 Orders Affected rows match on order, rep, date, quantity and short-by
- Checked PO can-ship dates (revised due date plus two working days, closed Labor Day): all correct
- Checked the New Order Check for all 11 lines plus mix components: figures and results correct; Tri-River PO total of \$53,435 adds up
- Checked the lead-day dates in the notes (9/18 clover, 9/23 chicory and phacelia, 8/19 last clover order day, 9/14 bags): arithmetic correct
- Checked the without-Tri-River buy figures, lot-release effects, bag usage and quote 48261 effect: correct
- Checked Albert's six mix runs to hold against SHORT seeds: complete and correct
- Compared the four notes and the message with each other: the clover outlook given to Walter and Janet conflicts with Samuel's note
- Viewed the workbook page images and pages 1 and 3 of the notes: readable, with the three tabs and four notes present

Inspector 2:

- Rebuilt all balances from stock status, open orders, recipes, POs and the Tri-River PO (quotes excluded, finished mix bags to the earliest orders): all 7 SHORT and 8 LOW items and every quantity match
- Recomputed the running balance by ship date and order number: all 21 Orders Affected lines, 'Short by' amounts and PO coverage match
- Recomputed PO can-ship dates (two working days, Labor Day closed, revised dates used): all match
- Recomputed the New Order Check lines, including the 150-bag mix breakdown: all match. The PO total of \$53,435 adds up
- Checked the pounds to get back to the reorder point, with and without Tri-River and with the lots released: all match
- Checked reorder timing: crimson clover ordered 8/17 can ship 9/18 and ordered 8/19 can ship 9/22; chicory and phacelia ordered 8/17 can ship 9/23. Samuel's note is right, but Walter's note and the message contradict it on clover
- Checked customers, order numbers, bags, reps, lots and lab dates in the four notes against the inputs: all match
- Checked the workbook layout, formulas and page images against last week's file: same three tabs, nothing unreadable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fifteen items are flagged: 7 SHORT and 8 LOW. Balance = on hand - QA hold - open direct orders (O, R, B, H; quotes excluded) - mix component needs beyond finished bags - Tri-River PO 60418. SHORT: crimson clover raw -6,040 lb; hairy vetch -9,450; Austrian winter pea -8,600; phacelia -430; tufted hairgrass -600; chicory -245; pea/vetch inoculant -65 EA.
   - The work **agrees**
2. LOW (balance / reorder point): common vetch 3,030 / 6,000; cereal rye 11,000 / 20,000; daikon radish 1,650 / 3,000; creeping red fescue 3,897.5 / 5,000; orchardgrass 2,750 / 4,000; blue wildrye 522.5 / 800; printed 50-lb poly bags 4,150 / 6,000; tag stock 5 / 8 rolls.
   - The work **agrees**
3. Hairy vetch: PO 7709 (10,000 lb) slipped to 9/9 and can ship 9/11. Orders 48199 Petersen Bros (9/1), 48235 Muddy Creek (9/3) and 48253 Finley Bottom (9/10) will be late; 48269 Mohawk Valley (9/17) and Tri-River (9/22) are covered. After the PO, 550 lb is left, 3,450 lb under the reorder point.
   - The work **agrees**
4. Tri-River PO 60418: rye, oats, annual ryegrass, radish and clover inoculant can be filled from stock (rye and radish go LOW). Winter peas depend on PO 7718 (can ship 9/1), hairy vetch on PO 7709 (9/11) and pea/vetch inoculant on PO 7728 (9/4). Crimson clover (4,000 lb), phacelia (430 lb short of 750) and Winter Cover Mix (short on crimson clover) have nothing on order to cover them.
   - The work **agrees**
5. Needed to get back to the reorder point, open POs counted: crimson clover 11,040 lb; hairy vetch 3,450; phacelia 930; chicory 545; daikon radish 1,350; orchardgrass 1,250; creeping red fescue 1,102.5; printed poly bags 1,850. All other flagged items are restored by open POs (0 needed).
   - The work **agrees**
6. Seed Lab: crimson clover lot C6-0418 (8,000 lb, result expected 8/26) would turn -6,040 into +1,960, covering every order but still LOW; first order short is 48269 on 9/17. Creeping red fescue lot T5-1177 (2,500 lb, 8/21) would lift 3,897.5 to 6,397.5 and clear the flag. Tufted hairgrass lot N5-0092 (350 lb, 8/25) would fill the overdue 150 lb back order and part of the bioswale mix.
   - The work **agrees**
7. Mixing Room runs to hold: for crimson clover, MX-5010 on 48269 and 48274 (40 bags each), MX-5018 on 48293 (20) and Tri-River's 150 bags of MX-5010; for chicory, MX-5032 on 48260 (60) and 48269 (20); for tufted hairgrass, MX-5044 on 48164 (40 bags, ship 8/27) until PO 7702 can ship on 8/26. Also told: printed bags and tag stock are low.
   - The work **agrees**
8. Cleared since the 8/10 notice: Kentucky bluegrass (PO 7706 received 8/12) and wood fiber mulch (PO 7712 received 8/11); Purchasing and Sales should be told.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
