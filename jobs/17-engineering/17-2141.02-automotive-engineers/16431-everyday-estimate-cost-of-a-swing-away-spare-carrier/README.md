# Estimate cost of a swing-away spare carrier

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16431

> **O\*NET task:** Develop engineering specifications or cost estimates for automotive design concepts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Price a concept spare-tire carrier for a van builder at three yearly volumes, with tooling and engineering costs, on the customer's cost breakdown form. |
|:---|:---|
| Employer (invented) | Halloran Pacific Automotive Group, Riverside, CA |
| To hand over | Excel workbook, completed cost breakdown form |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Earl Montgomery, Juniper Mesa Vans  
> **To:** Vikram Alvarado, Halloran Pacific Automotive Group, Riverside (valvarado@halloranpacific.com)  
> **Cc:** Virginia Okafor  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Numbers on the swing-away spare carrier (SRC-2210)
>
> Hey Vikram,
>
> Good call last week. Here's the Rev A package for the spare carrier: drawings, flats and BOM, plus our blank cost breakdown form. Virginia said she'd put it in a folder with her call notes, your rate book and the supplier quotes, so you should have the lot.
>
> What I need is a cost estimate on our form, the Excel one, for 600, 1,800 and 4,800 a year. Piece price both ways like we talked about, tooling up front and tooling spread over the 36 months, with the tooling and the engineering/test/prototype money on their own tab. Fill in the detail tabs too, please. Alexander goes through these line by line and he'll want to see where each number came from, so leave your formulas live and add tabs if you need room for the math.
>
> Price it the way it's drawn. Weld it however makes sense for each volume, just tell me which way you went and why.
>
> On the Notes tab, give me your assumptions and then the three or four places where the design is costing us money, with a dollar figure per carrier at 1,800. I've got \$415 in my model at 1,800, tooling paid up front. If you land somewhere else that's fine, I'd rather know now. Just tell me how far off I am and whether those changes would get us there.
>
> It's budgetary, nobody's going to hold you to the penny. I do have the concept review on Tuesday the 17th and this goes up on the screen, so Monday the 16th would be great. Just the one workbook back is all I need.
>
> Thanks, man.
>
> Earl
>
> Earl Montgomery  
> Product Engineering, Juniper Mesa Vans  
> Redlands, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HPAG\_Riverside\_rate\_book\_2026.xlsx](inputs/HPAG_Riverside_rate_book_2026.xlsx) · Excel workbook, 17 KB
- [JMV\_CB-4\_cost\_breakdown\_form.xlsx](inputs/JMV_CB-4_cost_breakdown_form.xlsx) · Excel workbook, 15 KB
- [SRC-2210\_concept\_BOM\_RevA.xlsx](inputs/SRC-2210_concept_BOM_RevA.xlsx) · Excel workbook, 7 KB
- [SRC-2210\_concept\_drawings\_RevA.pdf](inputs/SRC-2210_concept_drawings_RevA.pdf) · PDF, 41 KB
- [SRC-2210\_flats\_RevA.dxf](inputs/SRC-2210_flats_RevA.dxf) · CAD drawing (DXF), 23 KB
- [SRC-2210\_kickoff\_call\_notes.docx](inputs/SRC-2210_kickoff_call_notes.docx) · Word document, 37 KB
- [SRC-2210\_supplier\_quotes.pdf](inputs/SRC-2210_supplier_quotes.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SRC-2210\_RevA\_CB-4\_cost\_estimate.xlsx](output/SRC-2210_RevA_CB-4_cost_estimate.xlsx) · Excel workbook, 56 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Earl,
>
> The estimate is done on your CB-4 form. At 1,800 a year with tooling paid up front, the carrier comes to **\$432.58. That is \$17.58 over your \$415**, and design changes can close the gap.
>
> | | 600 / yr | 1,800 / yr | 4,800 / yr |
> |---|---|---|---|
> | Piece price, tooling paid up front | \$509.90 | \$432.58 | \$411.83 |
> | Piece price, tooling spread over 36 months | \$543.73 | \$459.13 | \$422.37 |
> | Tooling price | \$56,376 | \$132,732 | \$140,508 |
> | Weld route | Manual | Robot | Robot |
>
> Engineering, test and prototypes are \$60,543 at any volume. That is a separate PO and is in neither piece price.
>
> **Weld route:** At 1,800 the robot takes about \$38 off each carrier for \$72,468 more tooling, and pays back in about 13 months. At 600, manual wins narrowly. The robot breaks even near 636 a year with tooling paid up front, so tell me if you expect more than 600.
>
> **Where the design costs money, per carrier at 1,800:**
> 1. **Stainless latch to zinc with black topcoat: \$22.33.** You give up corrosion life; the zinc is rated for 240 hours of salt spray.
> 2. **Tapered bearings to bronze bushings: \$9.35.** You give up wear take-up at the nut, and the bushing fit on the spindle needs work.
> 3. **Lighter hub tube, 2.50 x .375 wall: \$9.18.** The wall at the bearing bores drops by about half, so it needs your strength check.
> 4. **Dropping the zinc-rich primer: \$14.67.** I'd leave this alone with a 1,000-hour salt spray test in the plan.
>
> The latch alone gets you to \$410.25. If you keep the stainless latch, 2 and 3 together get you to \$414.06, with almost no room. Doing 1, 2 and 3 gets you to \$391.73. None of these are in the price.
>
> **Check on the drawing before prototypes:**
> - **Gas spring:** By my scaling, the strut tab holes are about 5.5 in apart with the arm closed. The quoted spring is 15 in extended, and it can't close that far.
> - **Hub:** The bores are finished before the arm is welded on. I priced no machining after weld, so if they move, that adds cost.
>
> **Assumptions worth knowing:**
> - I read Cajon's prices as per piece and multiplied by the BOM quantities.
> - Steel and Cajon prices run out May 29, so October production would need a refresh.
>
> The formulas are live, and the tabs I added after Notes show the source of each number for Alexander. You can switch the weld route on the Rates tab and the prices follow.
>
> Vikram
>
> Files are in /work/output:
> - SRC-2210_RevA_CB-4_cost_estimate.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The customer's form is fully filled in with live formulas. Prices trace to the rate book, quotes and drawings, and the \$415 question is answered. Typed weld-route wording only matters if someone later changes the route.
- **Nothing** (counts). Prices match the drawings, rate book and supplier quotes, and the formulas are live. It answers the \$415 question and gives costed design changes. The only fault is fixed wording that matters only if someone switches the welding method.
- **Nothing**. The customer's form is fully filled in, prices trace to the rate book, quotes and drawings, and the \$415 question is answered clearly. The only known flaw is wording that would go stale if someone changed the welding method.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Rates tab says changing the weld route there updates the whole form. The prices and tooling do update, but the sentences naming the route on the Notes and Tooling tabs stay as typed. The wording is correct as delivered. *(does not work)*

The verdict: A sound, traceable estimate: prices, tooling, weld choice and savings all check out against the drawings, quotes and rate book, and it plainly answers the \$415 question. The only flaw is small: some weld-route wording does not update if the route is changed.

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
| What it does best | Every price traces through live formulas to the rate book, drawings and quotes, with both weld routes costed at every volume. | Every price traces through live formulas to a rate, quote or drawing, and it shows clearly which design changes get under \$415. | Every price traces through live formulas to a drawing, rate or quote, and it says plainly how far off \$415 it lands and how to close the gap. |
| What holds it back | The answer on reaching \$415 sits at the bottom of a dense Notes tab, below a long block of assumptions. | The Notes tab is dense for a screen review, and the sentences naming the weld route do not update if the route is switched. | Notes are dense for a projected review, and sentences naming the weld route do not update if the route is switched. |
| Why this grade | The numbers hold up and the form is complete. It says plainly the part is \$17.58 over target and which changes fix that. It also catches a gas spring that will not fit, which many estimators would miss. | The prices hold up, the weld choice is justified by volume, and the \$17.58 gap to target is answered with costed options. It also flags a gas spring that will not fit, which many estimators would miss. | The prices are right at all three volumes and fully traceable. The welding choice is proven with break-even math, savings come with honest trade-offs, and it flags a gas spring that will not fit. Most estimators would deliver less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The customer's form is complete, formulas are live, and prices match the rate book, quotes and drawings. It answers the \$415 question with costed changes. The typed weld-route wording is correct as delivered.
- **Nothing** (counts). Prices, tooling and savings trace to the rate book, quotes and drawings. The customer's form is filled with live formulas, and the gap to \$415 is answered. The fixed route wording is correct as delivered.
- **Nothing**. The form is complete, the prices follow the rate book, quotes and drawings, formulas are live, and it answers the \$415 question with costed changes. The typed weld-route wording is correct as delivered and changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Rates tab says changing the weld route there updates "the whole form". Prices and tooling do update, but the sentences naming the route on the Notes and Tooling tabs are typed text and keep the old route. They are correct as delivered. *(does not work)*

The verdict: A sound, traceable estimate: prices, tooling, weld choice and savings all check out against the drawings, quotes and rate book, and it answers the \$415 question directly. The only flaw is that some wording does not update if the weld route is switched.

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
| What it does best | Every price traces by live formula to a drawing, quote or rate, and it says plainly which design changes reach \$415. | Every cost line traces by live formula to the rate book, quotes or drawings, and it answers the \$415 question with priced, honest design options. | Every price traces through live formulas to the rate book, quotes or drawings, and the gap to \$415 is answered directly with priced design changes. |
| What holds it back | A few typed sentences naming the weld route would go stale if someone switched the route, despite the Rates tab saying everything follows. | Sentences naming the weld route are typed text, so switching the route updates prices but leaves those remarks out of date. | The typed weld-route wording on the Notes and Tooling tabs would not update if someone switched the route. |
| Why this grade | The prices hold up, the customer's form is fully completed, and the gap to his target is answered directly. It also catches a gas spring that will not fit, which many estimators would miss. | The prices hold up, the customer's own form is fully filled in, and savings are priced with their trade-offs. It also spots a gas spring that cannot fit. Most experienced estimators would miss some of this. | The customer's form is complete and correct at all three volumes, with traceable math and a justified weld choice. It also flags a gas spring that cannot fit, which many estimators would miss. The only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole estimate in separate code from the drawings, DXF, rate book, quotes and call notes: piece prices \$509.89 / \$432.59 / \$411.85 and \$543.72 / \$459.14 / \$422.39 with tooling spread. The form matches within 2 cents (rounding).
- Measured every profile and hole in the DXF: perimeters and areas on Plate math all match.
- Checked rates, steel prices, process times, markups and tooling budgets on the Rates tab against the rate book: no differences.
- Checked all 12 purchased parts against the Cajon, Harbor and Norwalk quotes and BOM quantities: totals \$119.41 / \$105.21 / \$94.84 are right.
- Checked weld lengths W1 to W15, fillet sizes and loose piece counts (12 and 10) against sheets 2 and 3 and the BOM: correct.
- Checked tooling (\$56,376 / \$132,732 / \$140,508) and engineering, test and prototypes (\$60,543): correct, and kept out of the piece price as the call notes ask.
- Checked the weld route: \$38.48 saving at 1,800, \$72,468 extra tooling, payback about 12.6 months, break-even about 636 a year at 600. All hold.
- Reworked the four savings (\$22.33, \$9.35, \$9.18, \$14.67) and the \$410.25 / \$414.06 / \$391.73 combinations: correct.
- Worked out the strut tab hole spacing from drawing dimensions: about 5.5 in with the arm closed, so the gas spring warning is valid.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Every preprinted label and formula on the CB-4 form is intact.
- Flipped the weld route switch on Rates: prices, tooling and prototypes follow, but some route wording does not.
- Rendered all sheets and looked at them: nothing cut off or unreadable.

Inspector 2:

- Remeasured all ten DXF flats (perimeter and area): they match Plate math to about 0.0001.
- Checked rates, times, steel prices, markups, tooling budgets and engineering hours against the rate book: all match.
- Checked supplier prices and BOM quantities against the four quotes: all match, and 2 bearings, 2 bumpers, 3 studs and 3 lug nuts are multiplied correctly.
- Checked the 15 weld table lines, the 12 and 10 loose-piece counts, and the manual and robot cycle times: all correct.
- Recalculated the whole workbook in LibreOffice: every stored value reproduced, including \$509.90 / \$432.58 / \$411.83 and \$543.73 / \$459.13 / \$422.37.
- Checked tooling totals, the 8% administration, the 8% carry over 36 months, and the \$60,543.20 engineering, test and prototype total: all correct.
- Checked the robot break-even (1,907 carriers, 636 a year at 600) and the 13-month payback at 1,800: correct.
- Reworked the four savings (\$22.33, \$9.35, \$9.18, \$14.67) and the combined prices against \$415: correct.
- Worked out the closed strut tab hole spacing from the drawing: about 5.5 in, so the gas spring warning is right.
- Compared the submission with the blank CB-4 form: no form labels or formulas were changed, and all required sections are filled.
- Switched the weld route cells on Rates and recalculated: prices and tooling follow, but some route wording does not.
- Looked at the page images: no unreadable or overlapping content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Piece price, tooling paid up front: about \$510 at 600/yr (manual weld), \$433 at 1,800/yr and \$412 at 4,800/yr (robot weld). Built from material, purchased parts, 4% material burden, processing at 85% efficiency plus monthly-lot setups, finishing, scrap, carton, 8.5% SG&A and 9% markup. Small nesting and rounding choices move it a few dollars.
   - The work **agrees**
2. Piece price with tooling spread over 36 months: about \$544, \$459 and \$422. Tooling adds \$33.83, \$26.55 and \$10.54 per carrier, being the tooling price x 1.08 over 1,800, 5,400 and 14,400 units.
   - The work **agrees**
3. Tooling price including 8% administration: \$56,376 at 600 (manual fixtures, one rack set), \$132,732 at 1,800 (robot, two rack sets), \$140,508 at 4,800 (robot, four rack sets).
   - The work **agrees**
4. Weld route: manual at 600, robot at 1,800 and 4,800. With tooling spread, 600/yr is \$544 manual against \$549 robot; 1,800/yr is \$483 manual against \$459 robot. Weld cycle is about 51 min manual and 14 min robot per carrier after efficiency.
   - The work **agrees**
5. Main per-carrier inputs: net raw material about \$104.5 at all volumes; purchased parts \$119.41, \$105.21 and \$94.84; finished fabricated weight about 95 lb; coated area about 15.1 sq ft, two-coat finish with three masked places about \$31.4.
   - The work **agrees**
6. Engineering, test and prototypes, separate PO: about \$60,544. Engineering \$37,976 using HP-1987 hours as closest job, lab \$16,448 (quote \$15,230 plus 8%), three prototypes \$6,119 at 4.0 x the 600/yr piece price.
   - The work **agrees**
7. Against the \$415 figure at 1,800/yr, the estimate is about \$18 over with tooling up front.
   - The work **agrees**
8. Cost drivers at 1,800/yr in price terms: 316 stainless latch instead of zinc about \$22, zinc-rich primer coat about \$15, tapered bearings instead of bronze bushings about \$8. Together about \$45, enough to reach \$415; the latch alone gets just under it. Other well-supported drivers (machined hub and spindle, heavy tube, weld length) are equally valid.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
