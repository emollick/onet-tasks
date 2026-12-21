# Estimate a new engine control wiring harness

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › everyday assignment for O\*NET task 18174

> **O\*NET task:** Estimate costs, production times, or staffing requirements for new designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a cost, labor-hour, tooling and staffing estimate for a customer's new wiring harness at three order quantities, working from its drawing and shop standards. |
|:---|:---|
| Employer (invented) | Broad River Harness Co., Columbia, SC |
| To hand over | Excel estimate workbook with live formulas |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **10 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joyce Warren  
> **To:** Kwame Montgomery  
> **Date:** Wednesday, April 15, 2026, 7:50 AM  
> **Subject:** Estimate for Wateree harness 40-2718
>
> Kwame,
>
> I need an estimate on the new engine control harness for Wateree Pump, their 40-2718 Rev B. Rebecca Wang's RFQ and the drawing are attached. The quote goes to her Friday, so I need your numbers by noon Thursday. I will write the quote letter myself from your workbook.
>
> Please give me:
>
> 1. Piece price at 25, 100 and 250, with material and labor behind each one. Show labor by operation, setup and run, so Margaret can check the times against what she sees on the floor.
> 2. The one-time charge, itemized. We have never run the size 12 contacts on J2, so we have to buy a crimp tool. Carmen got prices on a hand tool and a press applicator. Pick the one that makes sense at 500 harnesses a year and tell me why in a line or two.
> 3. Floor hours for a release of 100, and how many people it takes to ship it in 10 working days with the parts already here. I can give this job Mary and Beverly. If that isn't enough, say so.
> 4. Lead time for the pilot lot of 25, and which part is driving it.
>
> Use the Rev 7 standards and rates. Carmen's pricing is from Monday. Take the wire lengths off the drawing, since Wateree doesn't give cut lengths.
>
> Send it as one Excel workbook with the formulas live, because Rebecca may come back with a different quantity. Put what I need for the quote on the first sheet, with anything you had to assume. Number it EST-2634.
>
> Thanks,  
> Joyce
>
> Attached:
> - RFQ_26-0117_Wateree.eml
> - 40-2718_RevB_Harness_Engine_Control.pdf
> - 40-2718_Component_Pricing.xlsx
> - BRH_Labor_Standards_Rev7.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [40-2718\_Component\_Pricing.xlsx](inputs/40-2718_Component_Pricing.xlsx) · Excel workbook, 11 KB
- [40-2718\_RevB\_Harness\_Engine\_Control.pdf](inputs/40-2718_RevB_Harness_Engine_Control.pdf) · PDF, 14 KB
- [BRH\_Labor\_Standards\_Rev7.xlsx](inputs/BRH_Labor_Standards_Rev7.xlsx) · Excel workbook, 12 KB
- [RFQ\_26-0117\_Wateree.eml](inputs/RFQ_26-0117_Wateree.eml) · email, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EST-2634.xlsx](output/EST-2634.xlsx) · Excel workbook, 61 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Joyce,
>
> The Wateree estimate, EST-2634, is ready. The first sheet has everything you need for the quote letter, including my assumptions.
>
> **1. Piece price**
>
> | Per harness | 25 | 100 | 250 |
> |---|---|---|---|
> | Material, with 10% handling | \$86.64 | \$73.74 | \$68.42 |
> | Labor, setup and run | \$68.10 | \$55.58 | \$51.59 |
> | **Piece price** | **\$193.42** | **\$161.65** | **\$150.01** |
>
> If Rebecca comes back with another quantity, type it in the yellow cell on the first sheet. It is set to 500 now, which prices at \$145.88. For Margaret, the two labor sheets show setup, run and count for each operation.
>
> **2. One-time charge: \$2,374.64**
> - **Crimp tool:** Buy the hand tool. The applicator costs \$1,822 more and saves about \$414 a year at 500 harnesses, so it takes over four years to pay back. Its 8-week lead time would also delay the pilot.
>
> **3. Release of 100: 106.9 floor hours, two people**
> - **Staffing:** Mary and Beverly are enough, with about 37 hours to spare.
> - **Tightest point:** The one harness board is busy 7.7 of the 10 days, so lay-up has to start by day 2.
> - **At 250:** Don't extend the 10-day promise to this quantity. With the two of them and one board, it takes about 21 working days.
>
> **4. Pilot lead time: 7 weeks after receipt of order**
> - **Driver:** The J2 plug, DTP06-2S, is a 6-week factory order. The last week is the build and first article.
>
> **Before the letter goes out Friday**
> - **Ask Doug Jackson whether Rev B has been checked.** The drawing's "checked" date is February 24, but Rev B added J8 and lengthened B-C on March 30. My wire lengths use the Rev B dimensions.
> - **Don't hold the quote open past May 13.** Carmen's vendor prices run out then.
> - **Tell Rebecca the 10 days starts with parts on our shelf.** Because of the J2 plug, she needs to release about 8 weeks ahead, or we agree on stock to hold.
> - **Each lot pays for its full buy of non-stock parts, per Rev 7.** Leftovers add \$9.34 of cost per harness at 25 and \$2.12 at 100, before handling and margin. That is your room if she pushes on the pilot price.
>
> The workbook is at `output/EST-2634.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Prices, one-time charge, tool choice, hours for 100 and pilot lead time all match the drawing, standards and vendor prices. The two faults sit in side remarks about other quantities and change nothing in this quote.
- **Nothing** (the middle answer). Prices, one-time charge, staffing for 100 and pilot lead time follow the company's standards, the drawing and vendor prices. The two flaws touch side remarks about other quantities, not anything the quote must promise.
- **Nothing**. Prices, one-time charge, tool choice, staffing for 100 and pilot lead time all follow the company's standards and the drawing. The two slips concern side remarks on other quantities, and the quote does not depend on them.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the boards-needed formula on the hours sheet to allow only 8 board days out of 10, update its note, and check the first sheet now says 3 boards.
- **10 minutes** (counts). Change the boards-needed formula to allow 8 board days, not 10, so 250 harnesses shows 3 boards; update its note and check the first-sheet sentence follows.
- **12 minutes**. Change the boards-needed formula to allow the two days before and after board work, for every lot size, then check the first sheet now says 3 boards at 250.

**Confirmed mistakes**

Mistakes that matter:

1. The first sheet says 250 harnesses can ship in 10 working days with 4 people and at least 2 assembly boards. By the workbook's own scheduling rule, two boards take about 11 days, so 3 are needed. *(reasoning or advice)*

Slips that would do no harm:

1. "Lay-up has to start by day 2" is typed text that does not update with the quantity. It is right for 100, but at 50 there is plenty of slack and at 150 the board work cannot fit in 10 days at all. *(does not work)*

The verdict: A sound, traceable estimate: the prices, one-time charge, tool choice, staffing for 100 and pilot lead time all check out, and prices update with quantity. Its side note on shipping 250 in 10 days understates the assembly boards needed, and one scheduling sentence does not update.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | Prices, labor, one-time charge and lead time trace through live formulas to the drawing and shop standards, with the answers on one page. | Prices, labor, one-time charge and lead time all trace correctly from the drawing and Rev 7 standards through live formulas to a one-page summary. | Prices, labor times, wire lengths and material buys follow the drawing and Rev 7 rules correctly, in a live workbook that reprices any quantity. |
| What holds it back | The side note on shipping 250 in 10 days says at least two boards, when its own scheduling rule needs three. | The side note on shipping 250 in 10 days says two boards are enough, when its own scheduling rule needs three. | The side note on shipping 250 in 10 days says two assembly boards, when the workbook's own scheduling rule calls for three. |
| Why this grade | Every number Joyce asked for is right and checkable, and it flags the board bottleneck and a drawing sign-off problem. The one real mistake concerns 250 units in 10 days, which neither Joyce nor the customer asked about. | Every number the quote needs is right and easy to find, and it catches a drawing-check question and the price expiry date. The one real error concerns a 250-piece schedule nobody asked for. | All four questions are answered correctly on the first sheet, with traceable formulas and useful warnings, such as the drawing's check date. The board-count error concerns 250 units, a case Joyce did not ask about. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Prices, one-time charge, staffing for 100 and pilot lead time follow the drawing, standards and vendor prices. The board-count slip concerns 250 in ten days, which nobody asked for and the estimate already advises against promising.
- **Nothing** (the middle answer). Prices, one-time charge, staffing for 100 and pilot lead time all follow the drawing, standards and vendor prices. The two faults touch only a side remark about 250, which already warns against promising it, and an unused what-if.
- **Nothing**. Prices, one-time charge, hours and lead time follow the drawing, vendor prices and company standards. The two faults sit in side remarks about staffing 250 and changed quantities; the advice not to promise 250 in ten days still holds.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Correct the boards-needed formula to leave out the two days for preparing and finishing, so 250 shows three boards, then check the other quantities and the first-sheet sentence.
- **10 minutes** (counts). Correct the boards-needed formula to allow only 8 board days out of 10, so 250 harnesses shows three boards, then check the first-sheet sentence and other quantities update.
- **10 minutes**. Change the boards-needed formula to allow only 8 board days, keeping two for starting and finishing, so the first sheet says three boards at 250; update its note and recheck other quantities.

### Confirmed mistakes

Mistakes that matter:

1. The first sheet says 250 harnesses in 10 working days takes 4 people and at least 2 assembly boards. By the workbook's own scheduling rule, two boards take about 11 days, so three are needed. *(reasoning or advice)*

Slips that would do no harm:

1. The line saying board work must "start by day 2" is fixed text. If the normal release quantity is changed to 150, it says the board is busy 10.9 of 10 days yet can start by day 2. It is correct at 100. *(does not work)*

The verdict: A sound, well-organized estimate: prices, labor, one-time charge, tool choice, staffing for 100 and pilot lead time all check out. The side note on 250 in 10 days needs three boards, not two, and one scheduling sentence does not adjust when the quantity changes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | Wire lengths, whole-lot buys and labor counts are taken correctly off the drawing and flow through live formulas to traceable prices. | Prices, labor by operation and one-time charges all trace through live formulas to the drawing, shop standards and vendor prices, and they check out. | Piece prices trace cleanly from the drawing, shop standards and vendor minimum buys through live formulas, with every labor count explained for checking. |
| What holds it back | The first sheet says two boards could ship 250 in ten days, when its own scheduling rule requires three. | The first sheet says two assembly boards could finish 250 in ten days, when the workbook's own scheduling rule needs three. | The side note on shipping 250 in ten days says at least two assembly boards, when its own scheduling rule needs three. |
| Why this grade | All four requests are answered correctly, with prices, tool choice, staffing and lead time ready to quote. The board-count error concerns an unrequested 250-piece scenario that the estimate already advises against promising. Most estimators would miss more. | Every number Joyce needs for Friday's quote is right and traceable, and it flags the drawing date conflict and part lead time. The board error concerns a side remark about 250, where it already advises against the promise. | All four questions are answered correctly and the prices can go straight into the quote. It also catches an unchecked drawing revision and the single-board bottleneck. The one real error concerns a 250-piece schedule nobody asked for. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Took all 21 cut lengths off the drawing independently, including SP1, SP2 and the ckt 121 backtrack. Total is 1,517.5 in (126.46 ft), matching the workbook.
- Rebuilt labor from the Rev 7 standards: 48.44 normal min run and 223.5 min setup per lot. All 11 operations match.
- Rebuilt material with attrition, whole-piece rounding, packs, 500 ft spools and price breaks. \$78.77 / \$67.04 / \$62.20 at 25 / 100 / 250 all match.
- Recomputed piece prices: \$193.42, \$161.65, \$150.01, and \$145.88 at 500. All match; margin is correctly taken on selling price.
- Typed 16 other quantities from 5 to 1,000 into the yellow cell and recalculated. Every price agreed with my own model to the cent.
- Rebuilt the one-time charge line by line, including three DT04-2P mates and the 10% adder. \$2,374.64 matches.
- Checked hand tool against applicator: \$1,822 extra cost, \$414 a year saved, 4.4-year payback, 8 weeks against 2. Correct, and the pick is sound.
- Checked floor hours for 100: 106.9 hr, 1.48 people, two people enough, one board busy 7.7 days. Correct.
- Checked pilot lead time: DTP06-2S at 6 weeks is the longest item, plus about one week of build gives 7 weeks. Correct.
- Checked rates, vendor prices, part numbers, the 05/13/2026 validity date and the Rev B 'checked' date question against the inputs. All correct.
- Checked the 250-in-10-days staffing line against the workbook's own scheduling rule. Two boards do not fit.

Inspector 2:

- Worked out all 21 cut lengths from the drawing independently: 126.46 ft per harness and 21 cut codes, both match
- Compared every vendor and stock price, pack size, price break and lead time with Carmen's file: no differences
- Rebuilt material with attrition, pack rounding, whole spools and price breaks: \$78.77 / \$67.04 / \$62.20 per harness, matches
- Rebuilt labor from Rev 7: 223.5 min setup and 48.44 normal min run, matches
- Rebuilt piece prices: \$193.42 / \$161.65 / \$150.01, and \$145.88 at 500, all match
- Rebuilt one-time charge item by item: \$2,374.64, matches
- Checked the crimp tool choice: \$1,822 more, about \$414 a year saved, 4.4 years to pay back; the 8-week applicator is later than the 6-week J2 plug
- Checked hours and staffing: 106.9 hr at 100, 1.48 people, 7.7 board days, 37 hr spare; 248 hr and about 21 days at 250, all match
- Checked pilot lead time: J2 plug DTP06-2S at 6 weeks plus a 1-week build gives 7 weeks, correct
- Checked the Rev B checked-date point and the May 13 price expiry against the inputs: both correct
- Recalculated the workbook at quantities 1, 10, 40, 60, 150, 200, 750 and 1000: prices match my own model, no formula errors
- Typed other quantities into the Normal release cell: the board sentence in section 3 gives wrong advice
- Looked at eight of the nine page images: nothing cut off or overlapping that affects use

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Wire take-off: 21 wires, 21 cut codes, 126.46 ft per harness before 3% attrition. Each cut length is the sum of branches along the route plus 1.0 in per connector/ring end and 1.5 in per splice end (e.g. ckt 101 = 49.5 in, ckt 113 = 128 in, ckt 121 = 51.5 in). Loom: 6.17 ft of 1/2, 2.67 ft of 3/8, 13.67 ft of 1/4, in 15 sections.
   - The work **agrees**
2. Piece price about \$193.42 at 25, \$161.65 at 100, \$150.01 at 250. Material before 10% handling is \$78.77 / \$67.04 / \$62.20 each, including whole 500 ft spools of the four non-stock colors (1 of each at 25; 2 of each at 100; pink 3, tan 5, gray 5, violet 4 at 250). Price = (material x 1.10 + labor at \$52/hr) / 0.80.
   - The work **agrees**
3. Labor: setup 223.5 min (3.73 hr) per lot and 48.44 normal run minutes per harness, x 1.15 PF&D, divided by lot efficiency 0.80 / 0.90 / 0.95. Floor hours are 32.7, 106.9 and 248.1 per lot; labor is \$68.10, \$55.58 and \$51.59 each.
   - The work **agrees**
4. One-time charge about \$2,375 with the hand tool: 23.0 engineering hours x \$78 = \$1,794, plus purchases of \$527.85 (tool \$418, board material \$65, mating connectors \$44.85) x 1.10 = \$580.64.
   - The work **agrees**
5. Buy the hand tool (\$418), not the applicator (\$2,240). At 1,000 size 12 crimps a year the press saves about 6 hours (about \$300) plus roughly \$100-320 in contact cost, so the extra \$1,822 takes about 3 to 4.5 years to recover. It also needs a \$990 reel and has an 8-week lead that would delay the pilot.
   - The work **agrees**
6. Release of 100 takes about 107 floor hours against 72 bench hours per person in 10 working days = 1.48, so two people are needed. Mary and Beverly (144 hours) are enough, with about 37 hours to spare. The single harness board carries about 55 hours, which also fits.
   - The work **agrees**
7. Pilot lead time is about 7 weeks after order: 6 weeks for the J2 plug DTP06-2S, which drives it, then about a week to build 25 (33 floor hours) and do the first article. Every other part and the hand tool are 3 weeks or less.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
