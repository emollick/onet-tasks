# Cost two fuel cell generator designs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › everyday assignment for O\*NET task 19953

> **O\*NET task:** Evaluate the power output, system cost, or environmental impact of new hydrogen or non-hydrogen fuel cell system designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live cost model comparing two new hydrogen fuel cell stack designs for a portable generator at three production volumes, and recommend which to carry forward. |
|:---|:---|
| Employer (invented) | Lispenard Product Engineering, New York, NY |
| To hand over | Excel cost model with a one-page summary sheet |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **65 minutes**, so 95.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Crystal Kowalski, Quiet Set Power Co.  
> **To:** Soo-ah Bailey <sbailey@lispenardpe.com>  
> **Cc:** Roger Yang <ryang@lispenardpe.com>  
> **Date:** Tuesday, August 4, 2026  
> **Subject:** QS-8 Gen 2: the numbers on both stacks
>
> Hi Soo-ah,
>
> It was such a pleasure having you and Roger at the shop last month. Dakota is still talking about your plate questions!
>
> Everything for the cost study is attached: Dakota's Rev C design pack, Marcus's parts list with prices, the six stack supplier quotes, Roger's process routing, and the ground rules we agreed on July 23.
>
> Could you please build us the cost model for the two Gen 2 designs, the molded graphite stack (A) and the stamped metal stack (B)? We'd like complete systems at 100, 1,000 and 5,000 units a year. From it we need:
>
> - cost per system and per net kW for each design at each volume, broken down far enough that Marcus can see where the money goes
> - which design you would carry forward, and roughly what yearly volume changes the answer
> - how both compare with our target of \$1,600 per net kW at 1,000 a year and, if we're over, what you would go after first
> - what happens to both if platinum is \$1,500 or \$2,500 an ounce
>
> One Excel workbook is perfect. Please keep the formulas live so Marcus can change a price or a yield and watch it move. Please make the first sheet a single printable page with the answers on it. I'll be handing that page to Harold Park, our CEO, and the board. Harold is sharp but he isn't a fuel cell person, so plain words are welcome.
>
> The board meets Wednesday the 12th, so having it by end of day Monday the 10th would be wonderful.
>
> Thank you so much for this. We've been going around in circles on A versus B since May, and it will be a relief to have real numbers in the room.
>
> Warmly,  
> Crystal
>
> Crystal Kowalski  
> VP Product Development, Quiet Set Power Co.  
> Long Island City, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cost\_study\_ground\_rules\_2026-07-24.docx](inputs/Cost_study_ground_rules_2026-07-24.docx) · Word document, 37 KB
- [QS-8\_Gen2\_BOM\_and\_prices\_revC.xlsx](inputs/QS-8_Gen2_BOM_and_prices_revC.xlsx) · Excel workbook, 56 KB
- [QS-8\_Gen2\_design\_pack\_revC.pdf](inputs/QS-8_Gen2_design_pack_revC.pdf) · PDF, 169 KB
- [QS-8\_Gen2\_process\_routing.xlsx](inputs/QS-8_Gen2_process_routing.xlsx) · Excel workbook, 31 KB
- [Stack\_supplier\_quotes\_July2026.pdf](inputs/Stack_supplier_quotes_July2026.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QS-8\_Gen2\_cost\_model.xlsx](output/QS-8_Gen2_cost_model.xlsx) · Excel workbook, 174 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Crystal,
>
> The cost model is ready: one Excel workbook with live formulas. The first sheet is the single printable page for Harold and the board.
>
> **Carry Design B (stamped metal) forward if you expect to build more than roughly 400 systems a year.** Below that, Design A costs less. At 1,000 a year neither design meets the \$1,600 target.
>
> | Systems a year | A per system | B per system | A per net kW | B per net kW |
> |---|---|---|---|---|
> | 100 | \$24,158 | \$25,668 | \$2,946 | \$3,143 |
> | **1,000** | **\$14,620** | **\$14,229** | **\$1,783** | **\$1,742** |
> | 5,000 | \$10,207 | \$9,802 | \$1,245 | \$1,200 |
>
> These figures include the 10% contingency. Net power works out to 8.20 kW for A and 8.17 kW for B.
>
> - **Where the answer changes:** The ground-rule method puts the switch at about 415 systems a year. It is about 480 if you compare per net kW, and about 350 if Marcus orders up to the next price break when that is cheaper.
> - **Target:** At 1,000 a year, B is \$142 per net kW over and A is \$183 over.
> - **What to go after first:** Start with the inverter and DC/DC converter, then the two blowers, then the battery. Getting the 5,000-a-year prices on all of them would bring B to \$1,590 and A to \$1,632. Those are goals to negotiate, not quotes, and B would clear the target by only \$10.
> - **Platinum:** At \$1,500 or \$2,500 an ounce, A moves by \$14 per net kW and B by \$7. The choice stays the same at all three volumes.
>
> **Before you commit to B**
> - **Corrosion test:** B's plate test finishes in October. I would keep A as the fallback and hold the \$415,000 die order until B passes.
> - **Quotes:** All six stack quotes expire on October 30, about when that test ends. Marcus may want to ask for extensions now.
> - **Size of B's lead:** It is only about 2% per net kW at 1,000 a year. If B's cell voltage came in about 2% lower, the two would tie per net kW. B also needs about \$0.6 million more up front.
>
> **Question for Dakota**
> - Is the 10 kW DC/DC converter sized for the full stack output? Both stacks make about 10.0 kW at the rated point, which may leave it no margin. A bigger unit would add the same cost to both designs.
>
> **For Marcus:** Inputs are the blue figures on yellow. Yields are listed separately for each production line, so change both to see all three volumes move. If an input changes, a note at the foot of the board page says to reread the recommendation, because its wording was written for today's figures. Four parts had no 5,000-a-year quote, so I used the agreed learning curve. My other assumptions are on the last sheet.
>
> The workbook is `output/QS-8_Gen2_cost_model.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 65 minutes | 3 | 1 |
| Without it | 5 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The costs match the quotes and agreed rules, and the board page answers every question correctly as issued. The wording faults appear only if prices change a lot, and the page then warns readers to recheck the recommendation.
- **Nothing** (the middle answer). The issued figures, recommendation and one-page summary are sound and answer every question. The wording faults appear only if prices are changed, and the page then warns readers to recheck the recommendation. The scrap note is trivially off.
- **Nothing**. The costs I rechecked match the supplier quotes and agreed rules, and the board page answers every question correctly. The wording faults appear only after large price changes, when the page already warns readers to recheck the recommendation.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Rewrite the formula in cell A44 of the board page so it says B "saves" or "costs more" depending on which is cheaper, then test it with a \$2.50 graphite plate.
- **5 minutes** (counts). Rewrite the formula behind that one sentence so it says B saves or B costs more, whichever is true, then test it with the \$2.50 plate price.
- **6 minutes**. Rewrite the formula behind that one board page sentence so it says "saves" or "costs more" depending on which design is cheaper, then test it with the \$2.50 plate price.

**Confirmed mistakes**

Mistakes that matter:

1. The board page sentence "B saves \$X a system" never changes direction. If a price change makes B dearer, it still says B saves money: with a \$2.50 graphite plate, B costs \$104 more. It should then say B costs more. *(does not work)*

Slips that would do no harm:

1. The headline always says to carry B above a set volume. If changed prices push the switch point outside 100 to 1,000, it reads "more than roughly over 1,000 systems a year". It needs different wording for those cases; it is correct as issued. *(does not work)*
2. The note beside scrap cost (\$61 for A, \$58 for B) says perfect yields would save no more than this. They would save about \$66 and \$64, because labor on scrapped parts is also saved. Scrap is still far too small to close the gap. *(fact or figure)*

The verdict: A sound, complete cost model: its costs, switch point, target gap and platinum results all hold up, and the one-page board summary is clear. Its weak spot is some board-page wording that can turn wrong when someone changes a price.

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
| What it does best | Follows every agreed costing rule correctly and puts a clear, conditional answer for the board on one plain-language page. | It applies the agreed rules and supplier quotes correctly in a live model, then answers all four questions on one plain board page. | A one-page board answer with a clear choice, switch volume and ranked savings, backed by a traceable live model that handles quotes, scrap and tooling correctly. |
| What holds it back | Some board-page sentences do not change direction when prices change, so the page could say B saves money when it costs more. | Some board page sentences do not reverse when prices change, so B can be said to save money when it costs more. | Some board-page sentences do not reverse when prices change, so it can claim B saves money when B actually costs more. |
| Why this grade | The issued figures I rechecked hold up, and every question is answered with live formulas. The fixed-wording fault appears only after inputs change, when the page already warns readers to recheck the recommendation. | The issued figures follow the agreed rules, and the choice, switch volume, savings plan and platinum effect are clear. The wording fault appears only after inputs change, when the page itself warns readers to recheck the recommendation. | Every question is answered with sound figures as issued, on a page a board can read. The fixed wording only misleads after price changes, and a footer then warns readers to recheck the recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The costs, power figures and recommendation follow the supplied quotes and agreed rules, and the board page answers every question. The remaining faults are a missing label and wording that only misleads after later changes; none alters the decision.
- **Nothing** (the middle answer). The costs, recommendation and target comparison are right and follow the agreed rules and quotes. The board page is correct as printed. The known faults are a missing label, a small side note and wording after later edits.
- **Nothing**. The costs, recommendation, switch point, target gap and platinum results are sound and match the supplied prices and rules. The board page prints cleanly. The known faults are a missing label and wording that only misleads after certain later changes.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Record the issued switch points beside the issued costs on the checks sheet, make the warning compare them too, then test it by changing a price-break quantity. (20 minutes)
  - Rewrite the headline and savings sentence formulas so they name whichever design is cheaper, read properly when there is no switch point, and test them with changed prices. (30 minutes)
  - Show the three board-page savings with the 10% contingency included (about \$666, \$433 and \$143), label them so, and mark the supporting sheet's savings as before contingency. (10 minutes)
- **65 minutes** (counts)
  - Store the issued switch-point volumes beside the issued costs, make the change warning compare both, then alter a supplier's price-break quantity to prove the warning appears. (20 minutes)
  - Rewrite the headline, the savings sentence and related advice so they follow whichever design is cheaper, including when there is no switch point, then test with changed prices. (35 minutes)
  - Show the three savings with the 10% contingency included (about \$666, \$433 and \$143), label the column accordingly, and check they lead to \$1,590 per kW. (10 minutes)
- **65 minutes**
  - Record the issued switch points on the checks sheet, make the board page warning compare against them too, then test it by changing a supplier's price-break quantity. (20 minutes)
  - Rewrite the headline and savings sentence formulas so they name whichever design is cheaper, read properly when no switch point exists, and test with prices that reverse the result. (35 minutes)
  - Show the three board page savings with the 10% contingency included, label them so, and check by hand that they lead to \$1,590 per kW. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message promises a warning on the board page if any input changes. Changing a supplier's price-break quantity can move the headline from 400 to 300 systems a year, yet the page still says "Figures as issued." The check should also cover the switch points. *(does not work)*
2. The board page sentence "B saves \$X a system" ignores which design is cheaper. If a price change makes B dearer, it still claims a saving, and the headline still says to carry B, in garbled words. The wording should flip with the result. *(does not work)*
3. In the board page's gap-closing table, the savings (\$605, \$393, \$130) leave out the 10% contingency, but the resulting cost per kW includes it, with no label. Checking by hand gives about \$1,604, a missed target, not the \$1,590 shown. *(layout or craft)*

Slips that would do no harm:

1. A note says perfect yields would save no more than \$61 (A) or \$58 (B) per system. Those figures cover scrapped material only. Counting the wasted labor, the saving is about \$66 and \$64. The conclusion does not change. *(fact or figure)*

The verdict: The costs, switch point, target gap and platinum results are all correct, and the one-page summary is clear and usable for the board. The weak spots are board-page wording and a warning note that can mislead once prices change, and one table with unlabelled savings.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | about the same |
| What it does best | The costs are right: an independent rebuild matched at 100 and 1,000 units, and the board page turns them into a clear, conditional recommendation. | Correct, traceable costs for both designs at all volumes, boiled down to one plain board page with a clear recommendation and its conditions. | It applies every ground rule and supplier price break correctly, giving a sound live cost model and a clear A-versus-B answer with its switch point. |
| What holds it back | Board page wording and its change warning do not fully follow the inputs, so later edits could leave a misleading headline with no alert. | Some board-page wording and the change warning fail when inputs move, and the savings table leaves out contingency without saying so. | Board-page wording does not flip if inputs reverse the result, and the gap-closing savings omit contingency without saying so. |
| Why this grade | Every question is answered with correct figures, live formulas and a one-page summary a chief executive can follow. It also flags real risks. The faults are an unlabeled 10% allowance and wording that can mislead after later edits. | Every question is answered with sound numbers, live formulas and a page the CEO can read. It also flags the corrosion test, expiring quotes and converter size. The flaws affect later edits and one unlabeled table, not the decision. | The issued costs, target gap, platinum cases and switch volume are right and every question is answered. The confirmed faults affect later edits and one unlabeled table, not the decision the board will make. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent model from the BOM, quotes, routing, design pack and ground rules: all six cost-per-system and six cost-per-net-kW figures match the workbook to the dollar (\$24,158/\$25,668, \$14,620/\$14,229, \$10,207/\$9,802).
- Net power recomputed: 8.199 kW for A and 8.168 kW for B. Both match.
- Switch point recomputed unit by unit: about 416 per system (matches) and 477 per net kW using fixed common-part prices (the workbook gives 480 with interpolated prices, which is fine).
- Platinum at \$1,500 and \$2,500 recomputed: A moves \$14 and B moves \$7 per net kW. Both match, and the choice does not change at any volume.
- Price breaks, whole stations, tool sets (A needs 4 mold sets at 5,000), learning-curve prices, euro conversion, scrap and step 40 rework all follow the ground rules.
- Compared the Parts, Quotes, Routing and Inputs sheets with the source files: no transcription errors found.
- Target-gap steps (\$1,661, \$1,608, \$1,590; A at \$1,632), the \$0.6 million extra up front, and the 2% cell-voltage tie all check out.
- Claim that ordering up to the next price break saves nothing at 100, 1,000 or 5,000 a year: checked and true.
- Changed prices, yields, platinum, target and cell voltage and recalculated in LibreOffice: the figures update. The 'inputs have changed' note fires for most changes, but not for price-break quantities or the platinum test prices.
- Rendered all sheets: the board page prints on one page, with no clipped text or error values.

Inspector 2:

- Built an independent cost model from the inputs: all six cost-per-system and cost-per-net-kW figures match the workbook to the cent.
- Net power checked from the design pack: 8.199 kW for A and 8.168 kW for B, both correct.
- Checked scrap, price breaks, tool sets, station counts, equipment annuity, rework, euro conversion and the learning curve against the ground rules: all correct.
- Recalculated B minus A per system at every 5-unit step from 100 to 1,000: matches the Crossover sheet. Switch points of about 415 (agreed method) and about 350 (bulk ordering) confirmed.
- Platinum at \$1,500 and \$2,500: A moves \$14 per kW and B \$7, and the choice is unchanged at all three volumes. Correct.
- Compared parts prices, quote breaks, routing data and design data with the inputs: no transcription errors found.
- Message figures checked (\$142 and \$183 over target, \$1,590 and \$1,632 after savings, about \$0.6 million more up front, 2% voltage tie): all correct.
- Changed prices, yields, price breaks, cell count and target, then recalculated in LibreOffice: the cost tables respond correctly, but one board-page sentence and the change warning fail in some cases.
- Rendered all sheets: the board page prints on one page with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Net AC power at the rated point, beginning of life: A = (76 x 0.660 V x 200 A - 1,120 W) x 0.92 = 8.20 kW; B = (80 x 0.628 V x 200 A - 1,170 W) x 0.92 = 8.17 kW.
   - The work **agrees**
2. Cost per system including 10% contingency, Design A: about \$24,160 at 100/yr, \$14,620 at 1,000/yr, \$10,210 at 5,000/yr, or \$2,946, \$1,783 and \$1,245 per net kW.
   - The work **agrees**
3. Cost per system including 10% contingency, Design B: about \$25,670 at 100/yr, \$14,230 at 1,000/yr, \$9,800 at 5,000/yr, or \$3,143, \$1,742 and \$1,200 per net kW.
   - The work **agrees**
4. A is cheaper at 100/yr by about \$1,510 per system, because B carries the \$415,000 die set and the \$340,000 laser welder. B is cheaper by about \$390 at 1,000/yr and \$405 at 5,000/yr, because of cheaper plates and half the platinum.
   - The work **agrees**
5. Crossover: about 415 systems per year on cost per system, and about 480 on cost per net kW since B makes slightly less power. Anything stated as roughly 400 to 500 per year is right. B is the one to carry forward if the plan is 1,000/yr or more, subject to its plate corrosion test finishing in October.
   - The work **agrees**
6. Both miss the \$1,600 per net kW target at 1,000/yr: A by about \$183/kW (11%, \$1,500 per system), B by about \$142/kW (9%, \$1,160 per system). Both meet it at 5,000/yr.
   - The work **agrees**
7. Where to go first at 1,000/yr: balance of plant and enclosure is \$9,230 of about \$12,900 to \$13,300 before contingency, led by the inverter (\$1,240), DC/DC converter (\$880), air blower (\$760), battery (\$560), H2 recirculation blower (\$545) and acoustic panels (\$520). The CCM without platinum (\$745 to \$784) is the largest stack item in B. Stack choice alone cannot close the gap.
   - The work **agrees**
8. Platinum at \$1,500 / \$2,500 per ozt moves A by about \$115 per system (about \$14/kW) and B by about \$61 (about \$7/kW) each way. At 1,000/yr A is \$1,769 / \$1,797 per kW and B is \$1,735 / \$1,750. The ranking does not change at any of the three volumes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
