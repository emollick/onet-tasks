# Test feasibility of a stock keel cooler line

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › everyday assignment for O\*NET task 21913

> **O\*NET task:** Analyze data to determine feasibility of product proposals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze lake test data, engine heat loads, prices and costs to decide whether a proposed stock line of towboat keel coolers should go ahead. |
|:---|:---|
| Employer (invented) | Harwood Marine Cooling, Inc., Dallas, TX |
| To hand over | Excel feasibility workbook with one-page front sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **24 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistakes: 19 minutes, 24 minutes, 25 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Christine,
>
> Between meetings, so this is quick. I fly to Paducah tonight and I'm in a yard till Friday, so PP-26-07 is yours. It's Mark's R16 proposal, the stock keel cooler line. Patricia has the gate review Thursday at 2:00 and wants to know whether it's feasible before any money goes to the foundry. I collected everything but haven't run a single number.
>
> What she needs is the feasibility workbook, one .xlsx:
>
> - Jose's lake runs reduced to U and pressure drop we can size from, both temperature levels.
> - All eight applications sized to ES-114, JW and SCAC. Do it the way Mark wrote it first, one cooler per circuit. Where that doesn't work, see whether a pair does. Show the model picked, area margin, velocity, dP and hull fit for each. Cheapest one that passes is the one we'd sell.
> - Every gate in section 6, G1 to G5, for Mark's version and for whatever version you'd recommend.
> - Front sheet, one printed page: go, go with changes or no-go, what the changes are, and a line per engine saying covered or not and why. Patricia will put that page on the screen and Mark will be in the room, so it has to be readable without you explaining it.
>
> Keep the formulas live. She'll change a price or a heat load in the meeting and expect it to carry through.
>
> Donald's costs are current, use them as they are. Prices are still open, so if a price is what's stopping something, say what number fixes it. Don't redesign the cooler. If an engine is out of reach for the six models, just say so and we'll keep quoting it custom.
>
> In the folder: the proposal, Robert's application sheet, Jose's test data, ES-114, the dimension drawing, Donald's cost file.
>
> Send it to Patricia by Wednesday end of day, copy Mark. Got to go, they're waiting on me.
>
> Kwame

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-114\_Keel\_cooler\_sizing\_revF.pdf](inputs/ES-114_Keel_cooler_sizing_revF.pdf) · PDF, 47 KB
- [PP-26-07\_R16\_product\_proposal.docx](inputs/PP-26-07_R16_product_proposal.docx) · Word document, 38 KB
- [R16-100\_dimension\_drawing.pdf](inputs/R16-100_dimension_drawing.pdf) · PDF, 48 KB
- [R16\_prelim\_standard\_cost.xlsx](inputs/R16_prelim_standard_cost.xlsx) · Excel workbook, 9 KB
- [R16\_target\_applications.xlsx](inputs/R16_target_applications.xlsx) · Excel workbook, 7 KB
- [TR-26-031\_R16\_lake\_test\_data.xlsx](inputs/TR-26-031_R16_lake_test_data.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP-26-07\_R16\_feasibility.xlsx](output/PP-26-07_R16_feasibility.xlsx) · Excel workbook, 174 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kwame, the workbook is ready, but I can't send mail from here, so nothing has gone to Patricia or Mark yet. The note below can go with it.
>
> ---
>
> **To:** Patricia  **Cc:** Mark  
> **Subject:** PP-26-07, R16 feasibility for Thursday's gate
>
> Patricia,
>
> The answer is **go with changes**. The front sheet is the page for the screen.
>
> | | Needed | As proposed | With changes |
> |---|---|---|---|
> | G1 Performance | per engine | 3 of 8 | 6 of 8 |
> | G2 Price | per engine | 3 of 3 | 6 of 6 |
> | G3 Coverage | 75% of kits | 51%, **fails** | 85% |
> | G4 Margin | 35% | 37.6% | 37.1% |
> | G5 Payback | 24 months | 40, **fails** | 20.6 |
>
> G2 counts only the engines that pass G1.
>
> One cooler handles jacket water on six of the eight engines. It handles the aftercooler on only three (A1, A2 and A3).
>
> **Changes**
> 1. **Pairs:** allow two coolers in series on the aftercooler for A4, A5 and A7. ES-114 permits it and the hull has the spots.
> 2. **A4 price:** sell the A4 kit at \$16,800, not the \$17,450 its coolers list for. Without that, A4 drops out, coverage falls to 71% and payback goes to 25.6 months.
> 3. **A6 and A8:** keep these custom. On A6 only the 6 ft cooler fits, and a pair is 31% short on aftercooler area. On A8 a pair in series needs 9.6 psi against 5.0 allowed, and in parallel it is 10% short on area.
>
> **Where it is thin**
> - Losing any one of A1 to A5 fails coverage.
> - Margin fails if tube goes above \$16.68/ft. It is \$15.60 now, and the mill quote ends at year end.
> - The forecast assumes we win every kit on a covered engine at or below the average winning price.
>
> **Questions to settle**
> - **Donald:** can the \$80,000 test stand work wait? It is for the 10 ft coolers, and no engine needs one today. If it can, payback is 17.4 months. The 10 ft is our fallback on A7 if U comes in 10% low.
> - **Mark:** who pays for the jumper pipe between paired coolers? It isn't in the cost file, so I assumed the yard does. We could absorb about \$759 a pair before margin fails.
>
> To try numbers in the meeting, change the blue cells on Inputs or Cost and everything follows, including the front sheet. The A4 kit price is a typed number in Inputs H19, so change it there if the lost-bid price moves. The scenario table on Notes and the grey "as issued" columns on Gates are fixed.
>
> Christine
>
> ---
>
> Files are in /work/output:
> - PP-26-07_R16_feasibility.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 24 minutes | 2 | 0 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The sizing, gate results and front page are sound and ready to show. But prices will be changed live in the meeting, and A4's fixed price could then show \"go\" when the answer is \"no-go\".
  - Make engine A4's kit price drop when its coolers add up to less than the fixed \$16,800, then test it with a price cut and a lower heat load. (12 minutes)
- **15 minutes** (counts). The sizing, costs and verdict hold up, and the front page is clear. But prices will be changed live in the meeting, and one fixed price can leave the screen showing \"go\" when the answer is \"no-go\".
  - Make engine A4's kit price fall when its coolers add up to less than \$16,800, then try a few price and heat changes to confirm the verdict follows. (15 minutes)
- **21 minutes**. The sizing, gate results and front page hold up as issued. But Patricia will change prices live, and A4's fixed kit price can then show \"go\" when the true answer is \"no-go\". The repair is small.
  - Make engine A4's kit price fall when its coolers add up to less than \$16,800, then test a price cut and a heat load cut through to the front page. (15 minutes)
  - Correct the notes to say a 95 °F river also needs the 10 ft coolers, on engines A2 and A7, since this bears on postponing the \$80,000 test stand work. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The A4 kit price is fixed at \$16,800 even when its coolers add up to less. Cut a cooler price or A4's heat load in the meeting and profit is overstated; one tested price cut shows "go" when the answer should be "no-go". *(does not work)*

Slips that would do no harm:

1. The notes say only one what-if case uses the 10 ft coolers. The 95 °F river case uses them too, on engines A2 and A7, which bears on the suggestion to postpone the \$80,000 test stand work. *(fact or figure)*
2. The note on cutting the R16-06-2 price to \$5,275 blames the lost profit on engine A5 alone. Engines A1 and A2 also switch to that costlier cooler, which is the larger share: about \$6,700 a year against \$5,200. *(reasoning or advice)*

The verdict: The cooler sizing, gate results and \"go with changes\" recommendation are correct, and the front page is clear. The main flaw is A4's fixed kit price, which can show the wrong profit or decision if prices or heat loads are cut during the meeting.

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
| What it does best | It reaches a sound, traceable "go with changes" and puts the decision, fixes, gates and all eight engines on one readable page. | It reaches the right decision from properly reduced test data, with every engine sized, every gate checked and a one-page answer that stands alone. | A one-page front sheet gives a correct go-with-changes verdict, with specific fixes and a plain reason for each engine, all driven by live sizing. |
| What holds it back | The A4 kit price stays at \$16,800 when its coolers total less, so a live price cut can overstate profit and show a wrong "go". | The A4 kit price is typed in at \$16,800, so cutting cooler prices in the meeting can overstate profit and wrongly show a go. | The A4 kit price is typed in at \$16,800, so cutting cooler prices or A4's heat load in the meeting can overstate profit. |
| Why this grade | The sizing, gates and recommendation hold up as issued, and the one-page summary is ready for the screen. The fixed A4 price can mislead during live changes, but most professionals would leave larger gaps. | The sizing, gates and recommendation are sound as issued, and most price or heat changes carry through live. One fixed kit price can mislead during a price cut, but it is labelled and cleared in one cell. | The sizing, gate results and recommendation hold up, and the front page can go straight on screen. One fixed kit price can mislead under certain live changes, but most professionals would deliver something less complete and less tested. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My own sizing check gave the same cooler picks, and test changes carried through. The A4 price is a deliberate set price, shown on the front sheet. It misleads only if certain cooler prices drop sharply.
- **Nothing** (the middle answer). I re-ran the cooler sizing independently and it matches; the gate results recalculate correctly. The fixed A4 price is a deliberate pricing choice, shown on the front page and flagged in the message, so the meeting can rely on it.
- **10 minutes**. The sizing, gate results and front page hold up. But Patricia will change prices live, and A4's typed price ignores cooler price cuts, so the screen could say go when the answer is no-go.
  - Replace the typed A4 kit price with a formula taking the lower of its coolers' list total and the lost-bid price, test it, and correct the cover note's instruction. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **19 minutes**
  - Make the A4 kit price use the lower of the typed price and the coolers' current list total, relabel the input, then test cooler price and heat load cuts. (15 minutes)
  - Rewrite the message's closing paragraph to say how the A4 price behaves when cooler prices or A4's heat load fall, and when it must be reset by hand. (4 minutes)
- **24 minutes** (counts)
  - Make the kit price formula use the lower of the typed price and the coolers' list total, for every engine, relabel the input, then test with a \$5,000 cooler. (20 minutes)
  - Rewrite the cover message's closing paragraph to say how the typed A4 price behaves, and when to reset it, if cooler prices or A4's heat load fall. (4 minutes)
- **25 minutes**
  - Make the kit price formula use the typed price or the coolers' list total, whichever is lower, for all eight engines, then relabel the column and test with a \$5,000 cooler. (20 minutes)
  - Rewrite the closing note in the cover message to say how the typed A4 price behaves when cooler prices, A4's heat load or the lost-bid price change, and when to reset it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The A4 kit price is typed in at \$16,800 and stays there even when its coolers list for less. Cut one cooler to \$5,000 in the meeting and the front sheet still says go with changes; at list price, margin fails and the answer is no-go. *(does not work)*
2. The cover message says to change any blue cell and everything follows. It warns about the typed A4 price only if the lost-bid price moves; it should also say to reset it when cooler prices or A4's heat load fall. *(reasoning or advice)*

The verdict: The sizing, costs and gate results are correct, and go with changes is the supported answer on a clear one-page front sheet. The flaw is a fixed A4 kit price, which can show a false pass if cooler prices are cut during the meeting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All sixteen circuits are sized correctly from the lake data, and the results feed live into the gates and a clear one-page decision sheet. | Every engine is sized live to the standard, single and paired, and the result feeds a one-page decision with exact fixes and reasons. | Sizing, hull fit, pairs and gates all check out independently, and they lead to a clear go-with-changes page with the exact price fix. |
| What holds it back | The A4 kit price is typed in, so cutting a cooler price in the meeting can leave a wrong "go with changes" on screen. | The A4 kit price is typed in, so cutting a cooler price in the meeting can leave a wrong "go with changes" on screen. | The A4 kit price is typed in, so cutting cooler prices live can leave the front sheet wrongly showing go with changes. |
| Why this grade | My independent sizing gave the same passes, failures and cooler picks. The decision, price fix and risks are sound and clear. The fixed A4 price could mislead in one live test, but most professionals' workbooks would have larger gaps. | The answer, cooler picks and gate results hold up, and the front page reads without explanation. It adds useful margins and what-if tests. One typed price can mislead during live changes, but it is visible and easily reset. | My own recalculation gave the same cooler picks and the same pass or fail on all eight engines. The front page is clear and decisive. One typed price could mislead in a live what-if, but the delivered answer is right. |

<details>
<summary>1 report that did not hold when checked</summary>

- The explanation gives the A5 giveaway of \$650 a kit as the cost of this alternative. It leaves out the larger effect: at \$5,275 the two-pass 6 ft undercuts the single pass, so the workbook switches the A1 and A2 jacket water picks to R16-06-2, which costs more to build and sells for less.
  - Dropped: The A1/A2 switch happens, but the row's 36.0% and 21.4 months already include it, and the note says the two-pass would list below the single pass.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all 35 lake runs to U and dP independently: runs 8 and 28 correctly excluded, U and dP fits agree with mine to within about 2%
- Sized all 16 circuits against 6 models as single, series and parallel with my own code: same picks and same pass/fail on every circuit
- Hull fit, 2 to 8 ft/s velocity, tested range and spot count checked against ES-114, the drawing and the application sheet: all correct
- Inputs, prices, forecast, lost bids and Donald's costs compared with the source files: all match
- Gates recomputed by hand: 51%/85% coverage, 37.6%/37.1% margin, 40.0/20.6 months payback, all confirmed
- Break-even figures (\$16.68/ft tube, \$759 per pair jumper, 17.4 months without the test stand, 25.6 months without A4): confirmed
- Re-ran the 11 what-if rows on the Notes sheet in LibreOffice: every one reproduces
- Changed heat loads, river temperature, lost bid and costs live: picks, gates and front sheet text follow correctly
- Cut list prices live: A4 kit price does not follow, and the gate decision can come out wrong
- Front sheet print setup and page images: one letter page, readable, nothing cut off

Inspector 2:

- Reduced all 35 lake runs to U and dP independently. Runs 8 and 28 are correctly excluded, and U, tube velocity and the dP fits match the workbook. Its U fit is within 1.8% of every run.
- Sized all 16 circuits across 6 models, single, series and parallel, to ES-114 with my own code. Same cheapest passing picks, and the same failures on A6 and A8.
- Checked hull length, width and spot counts against the application sheet and drawing R16-100. All correct.
- Checked costs, prices, kits and lost bids against the source files. All copied correctly.
- Recomputed G1 to G5 for both versions: 51.5% / 37.6% / 40.0 months and 85.3% / 37.1% / 20.6 months. They match.
- Recomputed the thresholds: tube \$16.68/ft, jumper \$759 a pair, payback 17.4 months without the test stand, and 25.6 months if A4 drops out. They match.
- Re-ran every scenario row on Notes in LibreOffice. All the figures reproduce.
- Live-changed prices, heat loads, bids and dP limits. Picks, gates and front sheet update with no formula errors, except that the A4 kit price stays fixed at \$16,800.
- Viewed the front sheet as printed. It is one landscape page, readable, with nothing clipped.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Test reduction: area 20 ft² (8 tubes x 0.5 ft²/ft x 5 ft), flow area per tube 0.00620 ft². Runs 8 (2.3 °F drift) and 28 (air) are excluded. Clean U near 5 ft/s in Series A is about 131, 187 and 229-236 Btu/h·ft²·°F at 1, 2 and 3 kt. Near 4.2 ft/s in Series B it is about 113, 156 and 189. The 320+ figure in the proposal is run 16, at 5 kt and 7.5 ft/s, and is not a design condition.
   - The work **agrees**
2. As proposed, one cooler per circuit: only A1, A2 and A3 pass both circuits, each with R16-06-1 on JW and R16-08-2 on SCAC, kit \$11,850. JW alone works with one cooler on all but A6 and A8. The SCAC circuit fails with one cooler on A4 to A8.
   - The work **agrees**
3. As proposed, gates: coverage 35 of 68 kits = 51.5% (fails 75%), margin 37.6% (passes), annual gross profit about \$156,100, payback about 40 months (fails 24). No-go as written.
   - The work **agrees**
4. With pairs allowed by ES-114: A4 = R16-08-1 plus two R16-06-2 in series, kit \$17,450. A5 = the same set, \$17,450. A7 = R16-08-1 plus two R16-08-1 in series, \$18,750 (two R16-06-2 in series exceed the 4.5 psi limit at about 5.4 psi). SCAC area margins over required are roughly 9 to 16% beyond the 10% already in ES-114.
   - The work **agrees**
5. A6 is out: 92 in spots take only the 6 ft cooler, and two on the SCAC give only about 75% or less of required area at 1 kt. A8 is out: JW needs a pair (single is 8.4 ft/s), and the best SCAC pair inside the 5 psi limit gives about 90% of required area, while two R16-10-2 in series have the area but drop about 9.6 psi.
   - The work **agrees**
6. A4 meets performance but its \$17,450 kit is \$650 over the \$16,800 lost-bid price. Without a price change, coverage is 48 of 68 = 70.6% (fails), gross profit about \$243,900 a year, payback about 25.6 months (fails).
   - The work **agrees**
7. With the A4 kit set at \$16,800 or less (35.2% margin at \$16,800): coverage 58 of 68 = 85.3%, revenue \$816,100, gross profit about \$303,100 a year, blended margin 37.1%, payback about 20.6 months. All gates pass, so the supported result is Go with changes: allow SCAC pairs, set the A4 kit price, leave A6 and A8 as custom quotes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
