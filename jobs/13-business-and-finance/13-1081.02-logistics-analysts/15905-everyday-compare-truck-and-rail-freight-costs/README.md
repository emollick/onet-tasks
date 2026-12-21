# Compare truck and rail freight costs

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15905

> **O\*NET task:** Analyze logistics data, using methods such as data mining, data modeling, or cost or benefit analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which of a Kentucky building maker's seven inbound material lanes would cost less by railcar than by truck, and build the workbook that shows it. |
|:---|:---|
| Employer (invented) | Elk Fork Transload & Storage, Guthrie, KY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Raul King, Purchasing, Whippoorwill Creek Buildings LLC (Elkton, KY)  
> **To:** Kavita Banks, Logistics Analyst, Elk Fork Transload & Storage (Guthrie, KY), kavita.banks@elkforktransload.com  
> **Cc:** Andre Porter, andre.porter@elkforktransload.com  
> **Date:** Monday, May 11, 2026  
> **Subject:** Truck vs. rail cost comparison, seven inbound lanes, due May 21
>
> Kavita,
>
> Andre tells me you will be doing our comparison. I need to know which of our seven inbound lanes, if any, should come off flatbed trucks and go by railcar through your yard.
>
> Attached:
> - our receipts for the last twelve months, with freight
> - our ground rules, which Winona Lucas and I have agreed
> - the railroad's quote of May 6
> - your Rate Schedule 14, with the load plans for our items
>
> Send me one Excel workbook. It must have:
>
> 1. A first sheet that prints on one page and that Winona can read on its own. For each lane: annual volume, truck cost and rail cost per unit and per year, net saving or loss, and move or stay. Then the total for the lanes that move.
> 2. The build-up behind it, lane by lane, with every charge on its own line. I do not want a lump called "rail cost." Show inventory carrying cost separately from freight.
> 3. For each lane, the all-in truck freight per load at which truck and rail cost us the same.
> 4. Both stress cases from the ground rules, by lane.
> 5. The extra dollars we would have sitting in inventory on the lanes that move.
> 6. A tie-out of your load count and freight dollars to the total of my export, showing what you left out and why.
>
> Keep the formulas live and put the rates and percentages in one place. I will change them.
>
> You have an interest in the answer, so I will check it. If a lane does not pay, say so.
>
> I need it by end of day Thursday, May 21. I sit down with Winona on Friday morning.
>
> Raul King  
> Purchasing  
> Whippoorwill Creek Buildings LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Elk\_Fork\_Rate\_Schedule\_14.pdf](inputs/Elk_Fork_Rate_Schedule_14.pdf) · PDF, 5 KB
- [PCRR\_rate\_quote\_Q-26-0183.pdf](inputs/PCRR_rate_quote_Q-26-0183.pdf) · PDF, 4 KB
- [WCB\_comparison\_ground\_rules.docx](inputs/WCB_comparison_ground_rules.docx) · Word document, 37 KB
- [WCB\_inbound\_receipts\_May25-Apr26.xlsx](inputs/WCB_inbound_receipts_May25-Apr26.xlsx) · Excel workbook, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WCB\_truck\_vs\_rail\_comparison.xlsx](output/WCB_truck_vs_rail_comparison.xlsx) · Excel workbook, 129 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Raul,
>
> The comparison workbook is attached. Move two of the seven lanes to rail: Lewiston 2x4 and Roseburg plywood. Together they net \$140,135 a year after inventory carrying cost. The other five stay on trucks.
>
> | Lane | Net by rail, per year | Railroad rate +10% | Volume -20% | Truck freight per load today | Break-even per load | Result |
> |---|---|---|---|---|---|---|
> | Lewiston 2x4 | \$86,347 | \$74,033 | \$68,746 | \$5,305 | \$3,506 | Move |
> | Roseburg plywood | \$53,788 | \$44,688 | \$42,381 | \$5,902 | \$4,167 | Move |
> | Cook OSB | \$8,575 | -\$2,082 | \$6,502 | \$2,753 | \$2,615 | Stay |
> | Columbia Falls trim | \$1,995 | \$717 | \$472 | \$5,063 | \$4,664 | Stay |
> | Brewton treated skids | -\$8,881 | -\$10,582 | -\$7,407 | \$1,305 | \$1,827 | Stay |
> | Hayward siding | -\$9,931 | -\$15,795 | -\$9,306 | \$2,120 | \$2,346 | Stay |
> | Warren 2x6 | -\$19,068 | -\$22,779 | -\$15,805 | \$1,223 | \$1,725 | Stay |
>
> - **Cook OSB is the close one.** It clears your \$5,000 minimum but loses money if the railroad's rate rises 10%. It would pass at about \$6,925 a car, against the \$7,050 quoted.
> - **Extra inventory:** you would own about \$171,227 more material on average on the two lanes that move. Its carrying cost, \$15,410 a year, is already in the net figures.
> - **Our interest:** Elk Fork would bill you about \$45,739 a year on those two lanes. Every one of our charges is on its own line on sheet 2.
> - **Tie-out:** your export is 304 lines and \$795,631.50, and it ties to the cent.
>   - The comparison uses 245 loads and \$775,099.31 of billed freight.
>   - I left out 57 lines for other items, plus refused load R40499 and its reversal.
>   - The nine delivered-price loads count in volume. They carry \$20,419 of freight assigned at their lanes' averages, as rule 5 asks.
>
> **Please check before Friday**
> - Receipt numbers run from R40220 to R40580, but 58 of them are not on your export. If any were freight on these seven lanes, the volumes here are low.
> - The railroad's quote ends December 31, 2026. The yearly figures assume those rates hold for twelve months.
>
> **My readings of the rules**
> - I applied the 10% stress to the railroad's rate per car only, not to its fuel surcharge. Including the surcharge changes no decision.
> - Storage follows our actual billing days. At your volumes it falls on Roseburg, Brewton and Columbia Falls only.
> - The remaining choices are on the Notes sheet.
>
> Sheets 1 to 6 follow your numbered list, and sheet 1 is the one-page sheet for Winona. To change a rate or percentage, use the yellow cells on the Inputs sheet. The decisions and the headline update with them.
>
> The file is output/WCB_truck_vs_rail_comparison.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six requested parts are there. I recalculated every route from the original files and got the same savings and the same move-or-stay answers. The totals match the customer's records to the cent, and the rates can be changed.
- **Nothing** (counts). All six requested parts are there. The charges match the quotes, the method follows the agreed rules, and the freight ties to the export to the cent. Changing the rates updates the answer correctly, and losing lanes are plainly shown.
- **Nothing**. All six requested parts are there. The rates match the quotes, the loads and freight tie to the export, the agreed rules are followed, and the results update when a rate is changed. The one-page summary is clear.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly says to move only Lewiston lumber and Roseburg plywood to rail, saving about \$140,135 a year. It follows the agreed rules, ties to the receipts export to the cent, and recalculates when rates change. No mistakes were found.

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
| What it does best | Every charge, stock level and storage billing is worked live by lane, under agreed rules, and ties to the buyer's export to the cent. | Applies every ground rule and charge correctly with live formulas, giving a clear move-or-stay answer that ties to the export to the cent. | Every charge is worked correctly from live formulas, including day-by-day storage billing, and the receipts tie to the cent with each exclusion explained. |
| What holds it back | The first sheet is dense, with two tables and small notes, so a reader outside purchasing must work a little to absorb it. | The first sheet is dense with small type, and the two full stress build-up sheets add a lot for the buyer to check. | The first sheet is dense for a finance reader, with a second table and small notes competing with the main answer. |
| Why this grade | All six requested items are there and correct. It handles the traps, such as the refused load, delivered-price loads and stepped storage, discloses the yard's own interest, and says plainly that five lanes should stay on trucks. | All six requested items are there and the figures hold up. It handles the tricky storage billing, delivered-price loads and refused load correctly, says plainly which lanes do not pay, and discloses the yard's own interest. | All six requested items are there and the numbers hold up. It handles the traps most analysts would slip on, such as refused loads, delivered-price loads and storage timing, and openly states the yard's own interest. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the original records gave the same savings and decisions for every lane. Everything asked for is there and updates when rates change. The Cook figure is only a few dollars off and labelled "about".
- **Nothing** (counts). I recalculated all seven lanes from the raw receipts and every result matched. The formulas update when rates change, and all six requested items are there. The "about \$6,925" figure is only about \$3 a year off.
- **Nothing**. I reworked all seven lanes from the raw receipts and every saving and stress figure matched. All six requested items are there, with live formulas. The Cook price is given as "about" and is off by a trivial amount.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the Cook OSB lane would pass at about \$6,925 a railcar. At exactly \$6,925 it still fails the 10% rate-rise test by about \$3 a year. The figure should have been rounded down, for example to \$6,920. *(fact or figure)*

The verdict: The workbook correctly moves only Lewiston and Roseburg to rail, saving about \$140,135 a year, with every charge shown, live formulas and an exact tie-out. The only slip is a Cook OSB pass price rounded a few cents too high.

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
| What it does best | Applies every agreed rule correctly in live formulas, down to storage billing days, and ties freight to the customer's export to the cent. | It applies every agreed rule correctly, in live formulas, and ties all 304 receipt lines to the customer's total to the cent. | Every charge is worked by lane with live formulas, including calendar-based storage and delivered-price loads, and it ties to the export to the cent. |
| What holds it back | The covering message's price at which the Cook lane would pass is rounded a few dollars too high, and the build-up sheets print small. | The message's passing price for the Cook lane, \$6,925 a car, is rounded a few dollars too high and just fails the test. | The Cook OSB passing rate in the message is rounded slightly wrong, and the build-up sheets are dense and small when printed. |
| Why this grade | All six requested items are there and correct, the answer is clear on one page, and the rates can be changed. It declares the yard's own interest and flags missing receipt numbers. The only slip is trivial. | All six requested items are present, correct and easy to check. It recommends only two lanes despite the author's interest, gets the storage and inventory details right, and flags missing receipts. The one slip is trivial. | It answers all six requests correctly, gives clear move-or-stay decisions, discloses the yard's own interest, and flags missing receipt numbers. Most professionals would slip on storage timing, delivered loads or stress recalculation; its only error is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all seven lanes from the receipts, quote, Schedule 14 and ground rules in separate code: net savings match to the cent (\$86,347 / \$53,788 / \$8,575 / -\$9,931 / -\$19,068 / -\$8,881 / \$1,995).
- Recomputed both stress cases for every lane, including the longer storage at 80% volume: all 14 figures match, and so do the move/stay results.
- Checked storage by calendar billing days: 1 load-billing on Roseburg, 3 on Brewton, 13 on Columbia Falls and none on the other four, as stated.
- Checked every quote rate, mileage, transit time, load plan, class rate, zone charge and tarping charge on Inputs against the PDFs: all agree.
- Checked the break-even formula and its proof columns: truck and rail costs are equal at the stated freight per load on every lane.
- Compared the Receipts sheet with the original export cell by cell: all data rows are identical and only the two title lines were reworded.
- Checked the tie-out: 304 lines and \$795,631.50 in total, with 245 loads and \$775,099.31 used, and 57 other-item lines plus R40499 and its reversal left out. It agrees.
- Checked the delivered-price loads: nine count in volume, are left out of the mill price, and carry \$20,419 of assigned freight. Correct under rule 5.
- Checked the extra inventory of \$171,227, its \$15,410 carrying cost and the \$45,739 Elk Fork billing: correct.
- Checked the message's side claims (58 missing receipt numbers, Cook OSB passing at about \$6,925 a car, fuel surcharge stress changing no decision, transit weighting under \$2): all hold.
- Changed inputs in seven scenarios and recalculated: decisions, headline, totals and reasons updated correctly with no formula errors.
- Compared sheets 4a and 4b with the base build-up cell by cell: only the titles and the one stress factor differ.
- Looked at the printed pages: sheet 1 fits on one page and is readable, with no cut-off or overlapping text on the pages viewed.

Inspector 2:

- Rebuilt all seven lanes independently in Python from the receipts, ground rules, quote and Rate Schedule 14: base net, truck freight per load, break-even and extra inventory all match the workbook to the dollar
- Recomputed both stress cases by lane: all match. Adding the fuel surcharge to the 10% stress changes no decision, as claimed
- Counted storage billings car by car on days 31, 61, 91 and so on: base case 1 for Roseburg, 3 for Brewton, 13 for Columbia Falls and 0 for the rest, matching the workbook
- Checked every rate, mileage, transit day, car quantity, weight, class and delivery zone on Inputs against the quote and schedule: no differences
- Compared columns A to T of the Receipts sheet with the original export: every data line is identical
- Tie-out: 304 lines and \$795,631.50; 245 loads and \$775,099.31 included; 57 other-item lines plus the refused pair left out; 58 receipt numbers missing. All confirmed
- Handling of delivered-price loads, short loads and the refused/reversed load R40499 follows the ground rules
- Elk Fork billing of \$45,739 and extra inventory of \$171,227 with \$15,410 carrying cost: confirmed
- Compared formulas across lanes and between the base and stress sheets: consistent. Changed inputs and recalculated in LibreOffice: decisions and headline update, with no error cells
- Rendered the pages: the Summary prints on one page and the pages viewed show no overlaps or cut-off text
- Typed the message's Cook pass rate of \$6,925 into Inputs: the lane still shows STAY

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Move only Lewiston 2x4 and Roseburg plywood. Cook OSB stays: it nets about \$8,575 in the base case but loses about \$2,082 with the rail rate up 10%. Columbia Falls stays: freight alone saves about \$7,095 but only about \$1,995 is left after carrying cost, under the \$5,000 floor. Hayward, Warren and Brewton lose money on rail.
   - The work **agrees**
2. Net annual saving or loss after carrying cost, base case: Lewiston, ID \$86,347; Roseburg, OR \$53,788; Cook, MN \$8,575; Hayward, WI -\$9,931; Warren, AR -\$19,069; Brewton, AL -\$8,881; Columbia Falls, MT \$1,995. Total for the two lanes that move: about \$140,135 a year (\$155,546 freight saving less \$15,410 added carrying cost). Small differences from averaging method or storage timing are acceptable.
   - The work **agrees**
3. Freight per unit, truck (lane freight dollars / quantity, DLV excluded from the average): Lewiston, ID \$205.77; Roseburg, OR \$7.33; Cook, MN \$2.71; Hayward, WI \$2.20; Warren, AR \$55.10; Brewton, AL \$89.50; Columbia Falls, MT \$187.05. Rail through Guthrie, before carrying cost: Lewiston, ID \$131.00; Roseburg, OR \$4.80; Cook, MN \$2.47; Hayward, WI \$2.18; Warren, AR \$73.70; Brewton, AL \$115.05; Columbia Falls, MT \$134.63. Units are MBF or sheets.
   - The work **agrees**
4. Rail cost per car = rate + \$0.31 x rail miles + \$325 placement + handling per cwt + \$65 dunnage + 4 deliveries at \$285 (plus \$45 tarp on Class C) + storage: Lewiston, ID \$13,624; Roseburg, OR \$15,683; Cook, MN \$10,278; Hayward, WI \$8,620; Warren, AR \$6,633; Brewton, AL \$6,903; Columbia Falls, MT \$14,540. Storage per car arises only on Roseburg \$70.99, Brewton \$111.60 and Columbia Falls \$868.73.
   - The work **agrees**
5. Break-even all-in truck freight per average load: Lewiston, ID \$3,506; Roseburg, OR \$4,167; Cook, MN \$2,615; Hayward, WI \$2,346; Warren, AR \$1,725; Brewton, AL \$1,827; Columbia Falls, MT \$4,664, against today's average of Lewiston, ID \$5,305; Roseburg, OR \$5,902; Cook, MN \$2,753; Hayward, WI \$2,120; Warren, AR \$1,223; Brewton, AL \$1,305; Columbia Falls, MT \$5,063.
   - The work **agrees**
6. Stress net saving. Rail rate +10%: Lewiston, ID \$74,033; Roseburg, OR \$44,688; Cook, MN -\$2,082; Hayward, WI -\$15,795; Warren, AR -\$22,780; Brewton, AL -\$10,582; Columbia Falls, MT \$717. Volume -20%: Lewiston, ID \$68,746; Roseburg, OR \$42,381; Cook, MN \$6,502; Hayward, WI -\$9,306; Warren, AR -\$15,807; Brewton, AL -\$7,407; Columbia Falls, MT \$472. In the volume case storage must be reworked, because cars empty more slowly (Columbia Falls rises to about \$1,203 per car).
   - The work **agrees**
7. Extra inventory on the two lanes that move: about \$171,227 (Lewiston \$68,576, Roseburg \$102,651), from longer transit, half the gap between car and truckload quantity, and 14 days of buffer, at average FOB mill price.
   - The work **agrees**
8. Tie-out: the export has 304 lines and \$795,631.50 of freight. The seven lanes are 247 lines (246 receipts and one reversal, so 245 net loads) and \$775,099.31; 57 lines and \$20,532.19 are other materials. Nine DLV loads (6 Cook, 3 Warren) carry no freight dollars but count in volume; a refused Warren load and its reversal net to zero.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
