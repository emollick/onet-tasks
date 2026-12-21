# Tabulate sprinkler material bids and recommend award

[All jobs](../../../README.md) › [Office support](../../README.md) › [Procurement Clerks](../README.md) › everyday assignment for O\*NET task 2538

> **O\*NET task:** Compare prices, specifications, and delivery dates to determine the best bid among potential suppliers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare four suppliers' quotes for a fire sprinkler job on price, specification and delivery, then recommend which supplier should get each lot. |
|:---|:---|
| Employer (invented) | Roaring Brook Fire Protection, Inc., Scranton, PA |
| To hand over | Excel workbook with a one-page award recommendation, a bid tab and a landed cost comparison |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara Flores, Operations Manager <bflores@roaringbrookfp.com>  
> **To:** Linh Gardner <lgardner@roaringbrookfp.com>  
> **Cc:** Dennis Stone  
> **Date:** Monday, October 19, 2026, 10:15 AM  
> **Subject:** Bid tab and award, RFQ RB-26-118-M1 (Marshwood Carton)
>
> Linh,
>
> The four material quotes for job 26-118 are in the folder, along with the RFQ, the material schedule and Carmen's answer on the equals. I need the bid tab and your award recommendation by noon Wednesday. The orders go out Friday the 23rd.
>
> Send me one Excel workbook:
>
> 1. The award recommendation as the first sheet. One printed page, letter size, ready for me to sign.
> 2. The line-by-line bid tab behind it, all 62 lines and all four bidders, at our units.
> 3. The landed cost comparison that gets you from the bid tab to the award, including the other ways of splitting the lots that came close.
>
> Follow PUR-04 to the letter. It is in the folder too.
>
> I will check your figures against the quotes, so use formulas where a figure is calculated and leave the quoted price and unit visible next to the converted one. If you correct anything on a supplier's quote, say what and by how much. I do not want to find it myself.
>
> Dennis has seen Harbor's total and wants to know why we wouldn't just give them the job. Answer him on the recommendation page, in two or three sentences he can't argue with.
>
> Do not go back to any supplier for a better price. The bids are closed.
>
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_RFQ\_RB-26-118-M1.pdf](inputs/01_RFQ_RB-26-118-M1.pdf) · PDF, 4 KB
- [02\_RFQ\_Material\_Schedule.xlsx](inputs/02_RFQ_Material_Schedule.xlsx) · Excel workbook, 9 KB
- [03\_PUR-04\_Comparing\_Bids.docx](inputs/03_PUR-04_Comparing_Bids.docx) · Word document, 37 KB
- [04\_Quote\_Electric\_City\_Q0448213.pdf](inputs/04_Quote_Electric_City_Q0448213.pdf) · PDF, 9 KB
- [05\_Quote\_Lehigh\_LF-30951.xlsx](inputs/05_Quote_Lehigh_LF-30951.xlsx) · Excel workbook, 10 KB
- [06\_Quote\_Harbor\_7-61842.pdf](inputs/06_Quote_Harbor_7-61842.pdf) · PDF, 10 KB
- [07\_Quote\_Susquehanna\_SV-2291.docx](inputs/07_Quote_Susquehanna_SV-2291.docx) · Word document, 39 KB
- [08\_Email\_Kelley\_Equals\_Review.eml](inputs/08_Email_Kelley_Equals_Review.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RB-26-118-M1\_Bid\_Tab\_and\_Award.xlsx](output/RB-26-118-M1_Bid_Tab_and_Award.xlsx) · Excel workbook, 187 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Barbara,
>
> The workbook is ready. The first sheet is the one-page award recommendation, set up for your signature.
>
> **Recommendation:** award Lots 1 to 3 to Lehigh (\$30,074.50 landed) and Lots 4 to 6 to Susquehanna (\$14,495.15 landed). The total is **\$44,569.65**, and every lot arrives by its release date.
>
> **Correction to a quote:** there is one. Lehigh line 1.7, 1,260 FT at \$2.91, is \$3,666.60, not the \$3,366.60 they show. I added \$300.00 to the line, their Lot 1 and their total. I checked all the other extensions and totals on the four quotes, and they agree. The order should carry the corrected figure.
>
> **Before you sign:**
> - **A cheaper split exists.** Giving Lot 5 to Electric City as a third supplier totals \$44,470.60, which is \$99.05 less. PUR-04 wants at least \$500 to add a supplier, so I passed it over. The next best two-supplier split costs \$251.99 more than the award.
> - **Dennis and Harbor.** Don't argue this one on price alone. With surcharge and freight, Harbor comes to \$37,764.26. Even adding about \$5,000 for the backflow assembly they didn't price, they would still be roughly \$1,800 under this award. They lose because their pipe is imported, their couplings lack FM approval, and Lot 5 is incomplete. The cheapest split that uses Harbor on the lots they can have costs \$307.92 more.
> - **Timing is tight.** Lots 1, 2 and 5 each have one working day to spare. Lehigh's order must go out by Monday, October 26 to make Release 1.
> - **Discounts.** The total counts \$757.61 for paying within 10 days. If we miss them, the cost goes up but the award doesn't change.
>
> **My assumptions:**
> - A week of lead time is five working days, with no holidays taken out.
> - Harbor's Lot 3 fittings are eligible, although they gave no maker's name. This doesn't affect the award.
>
> Behind the award page are the bid tab and the landed cost comparison. I added three backup sheets: eligibility and delivery dates, the check of supplier arithmetic, and all 432 eligible splits.
>
> I did not contact any supplier.
>
> Files are in output:
> - RB-26-118-M1_Bid_Tab_and_Award.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The award, prices, freight, discounts and dates check out against the quotes and company rules. The unflagged guards and wrenches are minor matching accessories for sprinklers the designer already accepted, so the decision would not change.
- **Nothing** (counts). The award is right, the figures match the quotes, and the one supplier error is corrected and explained. The unflagged guards and wrenches are minor accessories matching sprinklers the designer already accepted, so the orders would not change.
- **15 minutes**. Prices, freight, dates and the recommended split match the quotes and company rules. One gap remains: three small sprinkler accessories are an unnamed make without the written approval the rules require, though they are marked as compliant.
  - Get the designer's written acceptance of Susquehanna's Reliable sprinkler guards and wrenches (lines 6.4, 6.6, 6.7), then add it to the award page, bid tab note and eligibility sheet. (15 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Susquehanna's Lot 6 is marked as fully meeting the request. Its Reliable sprinkler guards and wrenches (lines 6.4, 6.6, 6.7) are not a named make, and the designer's written acceptance covers only lines 6.1 to 6.3. The gap should have been flagged. *(missing)*

The verdict: The award, prices, corrections and supplier comparison all check out against the quotes and the purchasing rules, on a clear one-page recommendation ready to sign. The only gap is a small one: some sprinkler accessories lack the designer's written acceptance, and this is not mentioned.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | It reaches the correct award under the company's rules and proves it with live formulas, a line-by-line quote check and every eligible split. | It reaches the correct lowest-cost two-supplier award under company policy, with live formulas, every close alternative costed and the one quote error disclosed. | It reaches the correct two-supplier award under company policy and proves it with live formulas, a correct quote fix and every close alternative. |
| What holds it back | It passes Susquehanna's sprinkler lot without flagging that the guards and wrenches were never covered by the designer's written acceptance. | It marks Susquehanna's Lot 6 fully compliant without flagging that Reliable guards and wrenches fall outside the designer's written acceptance. | It marks Susquehanna's sprinkler lot as fully compliant without flagging that its guards and wrenches lack the designer's written acceptance. |
| Why this grade | The award, freight, discounts, dates and \$300 correction are all right, and the signing page fits one sheet and answers Dennis firmly. The only gap is a small unflagged approval point on minor accessories. | The award is right, the sums trace back to the quotes, the supplier's \$300 error is disclosed, and the Harbor question is answered firmly. One small compliance point went unflagged; most professionals would miss more. | The award, freight, discounts, delivery dates and \$300 correction are all right and traceable. The manager can sign the first page and answer Dennis with it. The one missed compliance note is minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommended split, totals and delivery dates hold up against the quotes and company purchasing rules. The one supplier error is corrected and disclosed, Dennis's question is answered, and the one-page award is ready to sign.
- **Nothing** (counts). I recalculated every possible way of splitting the order and got the same winner and totals. The one supplier error is caught and explained, company rules are followed, and the one-page recommendation is ready to sign.
- **Nothing**. The award is right under the company's rules. I recalculated all 432 ways of splitting the order and got the same winner and savings. The one supplier error is found and explained, and the first page is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook reaches the right award at the right cost, \$44,569.65, follows the purchasing rules, and states the one quote correction clearly. The signing page fits one sheet and answers the Harbor question in three sentences. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It reaches the correct award under the company's bid rules, with every figure traceable by formula from quoted price to landed cost. | It reaches the right award under the company's bidding rules and proves it with live formulas and every eligible way of splitting the lots. | Reaches the correct award under the company's rules, with every figure traceable by formula from quoted price to landed cost. |
| What holds it back | The signing page is dense with small type, and the Harbor answer packs many figures into three long sentences. | The signing page is dense, and the answer to Dennis packs many figures into long sentences without conceding there that Harbor's total is still lower. | The signing page is dense with small type, and the backup sheets run to 19 printed pages. |
| Why this grade | My own recalculation of all 432 possible splits matched its totals. It caught the supplier's \$300 error, followed the \$500 rule, disclosed the slightly cheaper option, and gives the manager one page to sign. | The award, landed costs and delivery dates agree with the quotes. The \$300 supplier error is found and disclosed, the cheaper split is rejected under the \$500 rule, and the one-page sheet is ready to sign. | I recalculated all 432 possible splits and the award, runners-up and savings hold. It catches the \$300 quote error, explains rejecting a \$99 cheaper split, answers Dennis in three firm sentences, and is ready to sign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 62 schedule lines (size, description, quantity, unit) matched the RFQ material schedule, in the same order.
- All quoted prices, units and makes matched the four quotes. Lehigh's pipe is shown as 'Bull Moose (USA)' where the quote says 'domestic', which means the same.
- I recalculated all 216 extensions, the lot totals and the grand totals. The only supplier error is Lehigh line 1.7, \$3,366.60 printed against \$3,666.60 correct. The work reports it and corrects it by \$300.00.
- Lehigh Lot 4 full boxes and bundles: quantities and the \$2,036.84 total are right.
- Eligibility against PUR-04 and the RFQ is right for every bidder and lot. Harbor is out on Lots 1, 2 and 5, and Lehigh is out on Lot 6 (December 4).
- The equals match Carmen Kelley's written acceptance of October 19.
- Working-day counts, on-site dates, days spare, the three-day early window and the October 26 last order date for Lehigh are all right.
- Freight thresholds, per-delivery charges, Harbor's 2.5% surcharge and the 10-day discount rule are applied correctly. Harbor's 2% 5-day discount is correctly left out.
- I worked out all 432 eligible splits independently, and every total matches the All Splits sheet to within a cent of rounding.
- Best award by supplier count: one \$47,716.81, two \$44,569.65, three \$44,470.60, four \$44,877.57. The \$500 rule gives Lehigh Lots 1 to 3 and Susquehanna Lots 4 to 6, as recommended.
- Award page figures (\$251.99, \$3,147.16, -\$99.05, \$307.92, \$311.88, 72%, \$757.61) all recalculate.
- The answer to Dennis on the award page is three sentences and factually supported.
- Claims in the message check out, including Harbor at \$37,764.26, the roughly \$1,800 gap and the award holding if discounts are missed.
- Formulas are live and trace through the sheets, with no error values found.
- Rendered to PDF, the award sheet fits one letter page with signature and date lines. On the pages I viewed, nothing is clipped or overlapping.

Inspector 2:

- Compared all 62 lines of schedule, quoted prices and extensions for all four bidders against the source quotes: they match, except Lehigh 1.7, which is correctly changed from \$3,366.60 to \$3,666.60 (+\$300.00)
- Re-added lot totals and quote totals for all four bidders: they agree with the workbook, and Lehigh 1.7 is the only arithmetic error on any quote
- Worked out Lehigh Lot 4 at full boxes and bundles: \$2,036.84, as shown
- Counted working days from October 23, 2026 for every bidder and lot: arrival dates, days spare and eligibility are all correct (Lehigh Lot 6 lands December 4, late; Harbor is out on Lots 1, 2 and 5)
- Checked the three-day early-arrival limit: Lots 4, 5 and 6 fall inside it, and the footnote covers holding Lot 3 for November 11 to 16
- Built all 432 eligible splits independently with freight by release, surcharge and discount rules: the best two-supplier award is \$44,569.65 (Lehigh \$30,074.50, Susquehanna \$14,495.15), as submitted
- Checked the alternatives: next best two-supplier +\$251.99, Electric City alone +\$3,147.16, best three-supplier -\$99.05 (under the \$500 rule), cheapest split using Harbor +\$307.92; all agree
- Recalculated without discounts: the award becomes \$45,327.26 and still stands, as claimed
- Checked the Harbor answer: \$887.06 surcharge, \$1,395.00 freight and the 72% share are correct, and the stated reasons match the RFQ and Harbor's quote conditions
- Checked designer acceptances against the October 19 email: Shurjoint, Wilkins and Reliable are all accepted as stated
- Traced formulas on the Award, Bid Tab, Landed Cost, Eligibility, Quote Check and All Splits sheets: calculated figures are live and there are no error values
- Rendered the workbook: the Award sheet prints on one letter page with signature and date lines, and the bid tab, landed cost and eligibility pages are readable with no overlaps
- Checked the message's claims against the workbook: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommended award: Lots 1, 2 and 3 to Lehigh Fire & Mechanical Supply; Lots 4, 5 and 6 to Susquehanna Sprinkler & Valve. Total landed cost \$44,569.65.
   - The work **agrees**
2. Lehigh order: material \$23,368.17 + \$3,965.36 + \$3,354.74 = \$30,688.27, less 2% 10-day discount \$613.77, freight allowed (over \$10,000) = \$30,074.50. Susquehanna order: material \$1,675.88 + \$7,670.52 + \$5,037.59 = \$14,383.99, less 1% \$143.84, plus three deliveries at \$85 = \$255 = \$14,495.15.
   - The work **agrees**
3. Electric City is the only bidder eligible for all six lots: \$47,716.81, no freight or discount. The recommended split saves \$3,147.16, well over the \$500 needed to add a second supplier.
   - The work **agrees**
4. The lowest three-supplier award (Lehigh Lots 1-3, Susquehanna Lots 4 and 6, Electric City Lot 5) is \$44,470.60. It saves only \$99.05, under the \$500 rule in PUR-04, so it is not taken. The next best two-supplier split (Lehigh Lots 1-4, Susquehanna Lots 5-6) is \$44,821.64, \$251.99 higher than the award.
   - The work **agrees**
5. Harbor has the lowest quoted total, \$35,482.20, but is not eligible for Lot 1 (imported pipe; RFQ requires US melted and manufactured), Lot 2 (FM approval only pending) or Lot 5 (no quote on line 5.1, the backflow assembly). Its total also leaves out the 2.5% surcharge (\$887.06) and three deliveries at \$465 (\$1,395), which make it \$37,764.26 before any backflow assembly. Its 2% 5-day discount does not count under PUR-04.
   - The work **agrees**
6. Lehigh is not eligible for Lot 6: 5 to 6 weeks ARO from October 23 is December 4, after the November 23 release date, although its Lot 6 price of \$4,858.75 is the lowest.
   - The work **agrees**
7. Correction to Lehigh's quote: line 1.7, 1,260 ft at \$2.91 is \$3,666.60, not \$3,366.60. Lot 1 becomes \$23,368.17 (quoted \$23,068.17) and the full material total \$45,737.62 (quoted \$45,437.62), up \$300.00.
   - The work **agrees**
8. Lehigh Lot 4 is compared on full boxes and bundles, \$2,036.84. Pipe, hanger and some fitting prices quoted per C (100) are converted to FT or EA. Reliable, Wilkins and Shurjoint items are eligible because the designer accepted them in writing on October 19.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
