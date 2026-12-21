# Calculate next week's ice cream mix batches

[All jobs](../../../README.md) › [Science](../../README.md) › [Food Science Technicians](../README.md) › everyday assignment for O\*NET task 7578

> **O\*NET task:** Compute moisture or salt content, percentages of ingredients, formulas, or other product factors, using mathematical and chemical procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out milk and cream lot tests from raw lab weights, then calculate six ice cream mix batch sheets and a warehouse pull list for the week. |
|:---|:---|
| Employer (invented) | Repetto Hills Creamery, Los Angeles, CA |
| To hand over | Excel workbook with lot results, six batch sheets and a pull list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **5 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Fri 12/11/26, 3:40 pm**
>
> Hi Samir,
>
> Thank you for taking over the mix calcs while I'm out! I ran out of day, so the tests are done but the math isn't. I'm handing you next week's batch sheets.
>
> Six vats on Terry's schedule, Monday through Wednesday, first one at 5 am Monday. Each needs a filled-in L-14 with the pounds to weigh, worked from the actual lot tests and not the nominal 40% cream we all carry in our heads.
>
> Everything is in the folder:
>
> - my bench readings for the milk, condensed and both creams (raw weights only, sorry)
> - SPEC-MIX, and QA-L-07 for how we count and round things
> - Terry's schedule, the lots on hand, and the COAs for yolk, syrup and cocoa
> - the blank L-14
>
> Oh, and I tipped a dish on the new cream solids, so there's a third reading. Use the good two.
>
> Please make it one Excel workbook:
>
> 1. a tab with the lot test results worked out from my readings
> 2. the six batch sheets, one tab each, each printing on one page
> 3. a pull list for Vincent in the warehouse: pounds of each ingredient by lot for each day, the week's total, and what should be left after
>
> Keep the formulas live. If a lot gets retested over the weekend, Maxine wants to change the number once and have the sheets follow. She checks and signs before anything goes to Terry, so leave her line blank, and the operator's columns too.
>
> What else... the rework on Tuesday's chocolate is from a good vanilla batch, nothing odd about it. Vincent likes his list on one page. There are tamales in the break room fridge, please eat them.
>
> Thank you thank you,  
> Alejandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bench\_Readings\_1210-1211.xlsx](inputs/Bench_Readings_1210-1211.xlsx) · Excel workbook, 8 KB
- [COAs\_yolk\_syrup\_cocoa.pdf](inputs/COAs_yolk_syrup_cocoa.pdf) · PDF, 6 KB
- [Form\_L-14\_Mix\_Batch\_Sheet.xlsx](inputs/Form_L-14_Mix_Batch_Sheet.xlsx) · Excel workbook, 6 KB
- [Lots\_On\_Hand\_121126.csv](inputs/Lots_On_Hand_121126.csv) · CSV table, 1 KB
- [Mix\_Schedule\_WK51.xlsx](inputs/Mix_Schedule_WK51.xlsx) · Excel workbook, 6 KB
- [QA-L-07\_Standardizing\_Mix.pdf](inputs/QA-L-07_Standardizing_Mix.pdf) · PDF, 5 KB
- [SPEC-MIX\_rev7.xlsx](inputs/SPEC-MIX_rev7.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mix\_Batch\_Sheets\_WK51.xlsx](output/Mix_Batch_Sheets_WK51.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Alejandra,
>
> The week 51 workbook is ready for Maxine to check. It has the lot test results, the six L-14s and Vincent's pull list, each printing on one page. All six batches come out within 0.01 of target for milkfat, MSNF and total solids (the limit is 0.05), and there is enough of every lot.
>
> **Please act on this first:** Tuesday's 5 am custard needs 3 pails of yolk from freezer 2, thawed. Someone should move them to the cooler today or over the weekend, because Monday may be too late.
>
> **Lot results**
>
> | Lot | Fat, % | Total solids, % | MSNF, % |
> |---|---|---|---|
> | Whole milk WM-1211 | 3.65 | 12.41 | 8.76 |
> | Condensed CS-1210 | 0.34 | 34.88 | 34.54 |
> | Cream CR-1207 | 40.27 | 45.49 | 5.22 |
> | Cream CR-1211 | 38.75 | 44.23 | 5.48 |
>
> All duplicates agree within limits. The tipped dish (T5) is shown as void and left out of the average.
>
> **Pounds to weigh, dairy**
>
> | Batch | Mix | Batch weight, lb | Milk | Condensed | CR-1207 | CR-1211 |
> |---|---|---|---|---|---|---|
> | 26-348-1 | WB-14 | 2,750 | 972 | 419 | 864 | – |
> | 26-348-2 | WB-14 | 2,750 | 972 | 419 | 864 | – |
> | 26-349-1 | FC-13 | 1,830 | 668 | 254 | 528 | – |
> | 26-349-2 | CH-12 | 2,795 | 987 | 330 | 399 | 306 |
> | 26-350-1 | WB-14 | 2,750 | 939 | 415 | – | 901 |
> | 26-350-2 | SS-05 | 1,850 | 1,045 | 356 | – | 137 |
>
> **For Maxine**
> - **Retests:** type the new lot mean in the yellow box on Lot Tests, and the sheets and pull list follow. "All checks" just below should still read OK. Once a vat is made, save a copy before changing anything, because its sheet would change too.
> - **Tuesday's chocolate, cream:** the 399 lb of old cream is what the books say will be left. If the tote holds a different amount, correct the CR-1207 on-hand figure on Inputs and reprint before the new cream is opened.
> - **Tuesday's chocolate, rework:** 135 lb is 4.83% of the batch, just under the 5% limit. There is room for less than 5 lb more.
>
> **Left after Wednesday:** 936 lb of cream (code date 12/25), 1,497 lb of milk (12/26) and 447 lb of condensed (12/28). No mix is scheduled Thursday or Friday, so Terry may want to plan for these.
>
> **What I assumed or added**
> - I took the 12/11 on-hand list as what will be there Monday morning.
> - "% of batch" is figured on the sheet total.
> - Unused ingredients are lined out, and the stabilizer line names which Crestgel to use.
> - I added two tabs, Inputs and Calc, to hold the source numbers and the math.
> - "Calculated by" is blank for the lab to sign. Maxine's line, the operator's columns and "Mix test" are blank too.
>
> The file is output/Mix_Batch_Sheets_WK51.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the lot tests and all six batches independently, and every weight matched. A trial retest updated the sheets and pull list correctly. Each sheet prints on one page, and the signature and operator spaces are blank.
- **Nothing** (counts). I recalculated the lot tests and the milk, cream and condensed pounds, and they match. All six sheets meet their targets, formulas are live with a retest box, stock covers everything, and signature lines are left blank as asked.
- **Nothing**. I recalculated the lot tests and the milk, cream and condensed pounds for all six batches, and they match. The voided reading is excluded, a retest updates every sheet, stock covers the week, and signature lines are blank.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The lot results, six batch sheets and warehouse pull list are correct and follow the creamery's own procedure. Typing in a retest updates every sheet and the pull list, each sheet fits one page, and the signature and operator spaces are blank. No mistakes found.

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
| What it does best | All six batches hit target from actual lot tests, and one retest entry correctly updates every batch sheet and the pull list. | Every pound on all six sheets matches an independent calculation, including the split cream lots and rework on Tuesday's chocolate batch. | All six batch sheets balance to target from the real lot tests, and one retest box updates every sheet and the pull list. |
| What holds it back | The calculation tab's long formulas are dense, so the checker would find the balancing step hard to trace by hand. | The calculation tab is dense, with long formulas that Maxine would find slow to trace by hand when checking. | Nothing in the workbook gives Maxine a short summary of the method and judgment calls; she must read the dense Calc tab. |
| Why this grade | The pounds are right, including the tricky chocolate batch with two creams and rework. Trial retest values flowed through correctly, everything prints on one page, and built-in checks go beyond what most technicians would supply. | All weights are right and follow the plant's procedure. One retest box updates every sheet, unused ingredients are lined out, signature lines are blank, and the warehouse list fits one page with useful thawing and cream-order notes. | The weights are right, including the tricky cream changeover, rework and sugared yolk. The forms print cleanly on one page, formulas stay live, checks are built in, and signature lines are left blank as asked. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The weights, lots and pull list are right and ready for Maxine's check. The loosely worded tip about adjusting old cream only matters if the stock differs, and a wrong entry there would visibly trip the workbook's own check.
- **Nothing** (the middle answer). Lot results, weights and stock figures are right, and retests carry through. The message's loose advice about leftover cream matters only if Tuesday's tote is off, and following it literally trips the workbook's own warning.
- **Nothing**. All six recipes matched an independent recalculation, retests flow through, and stock adds up. The loosely worded cream advice only matters if a tote differs, and typing it wrongly trips the workbook's own warning.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the message's chocolate cream note: raise or lower the 2,655 lb old-cream stock figure by however much the tote differs from 399 lb, with a short example.
- **5 minutes** (counts). Reword the message's instruction: raise or lower the old cream's 2,655 lb starting stock by however much the tote differs from 399 lb, with an example.
- **5 minutes**. Reword the message's old-cream note: raise or lower the 2,655 lb starting stock by the tote's difference from 399, with an example (380 lb found, enter 2,636), and test it.

### Confirmed mistakes

Mistakes that matter:

1. The message says to correct the old cream's on-hand figure if Tuesday's tote doesn't hold 399 lb. That figure is the stock before Monday's batches (2,655 lb), so typing the tote's weight gives wrong sheets. It should be adjusted by the difference from 399. *(reasoning or advice)*

The verdict: The lot results, all six batch sheets and the warehouse list are correct, and they update properly when a lot is retested. The one fault is an unclear instruction for correcting Tuesday's leftover cream, which could produce a wrong chocolate sheet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | All six batch sheets are worked correctly from the real lot tests, with live formulas, correct cream changeover and checks against target. | All six batch sheets are correctly worked from the actual lot tests, with live formulas, retest boxes and built-in checks against the plant's own procedure. | All six batch sheets follow the lab procedure correctly, with live formulas, a simple retest box and checks showing every mix lands on target. |
| What holds it back | The advice for correcting Tuesday's old cream is loosely worded; typing the tote weight as the on-hand figure would throw off the sheets. | The note on correcting the old cream figure if Tuesday's tote differs is misleading; typing the tote weight would throw off the sheets. | The advice for correcting Tuesday's old cream points to the starting stock figure, so typing the tote's weight there would give wrong sheets. |
| Why this grade | The pounds, lot results and warehouse list are right and ready to check and print. Retests carry through, and it warns about thawing the yolk. One contingency instruction could mislead, but the issued sheets are sound. | The weights are right, including the tricky chocolate batch with two creams and rework. Retests flow through, everything prints on one page, and it warns about thawing yolk. One loosely worded instruction matters only if stock differs. | The weights, lot results and pull list are right and ready to check and print. Retests flow through as asked. One loosely worded instruction about leftover cream could mislead, but the sheets themselves are sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lot tests: recalculated all four lots from the raw weights (blank 0.0010 g, T5 left out). Fat, total solids, MSNF and duplicate limits all match.
- Batch weights: worked lb/gal from section 3 (9.16, 9.15, 9.31, 9.25) and got 2,750 / 1,830 / 2,795 / 1,850 lb. All match.
- Six batch sheets: solved every batch on my own, including yolk sugar, cocoa moisture, rework credit and the old-cream/new-cream split. Every rounded weight matches.
- Composition check from the rounded pounds: all within 0.005 of target, and sheet totals are within 1 lb.
- Inputs tab: schedule, SPEC-MIX, COA and lot-list values match the source files. The correct stabilizer lot is on each sheet.
- Pull list: daily pounds, week totals and what is left all match, and no lot runs short.
- Live formulas: entered retests for CR-1207, CR-1211, milk and condensed, then recalculated. Sheets and pull list followed, and checks stayed correct.
- CR-1207 on-hand cell: entered the tote's actual pounds, as the message can be read to say, and the chocolate sheet came out wrong. Entering the Monday opening balance adjusted by the difference works.
- Page images: each batch sheet and the pull list is on one page and readable. QA, operator, actual and initials spaces are blank.

Inspector 2:

- Reworked all four lot means from the raw weights, with the 0.0010 g blank off fat only and T5 left out. Fat, total solids and MSNF all match the workbook and the message.
- Checked duplicate agreement for every lot against the QA-L-07 limits. All are within limits, as stated.
- Recalculated lb/gal and batch weights from SPEC-MIX and the COAs, counting egg and cocoa fat, cocoa moisture and yolk sugar. Got 9.16/9.15/9.31/9.25 lb/gal and 2,750/1,830/2,795/1,850 lb, all matching.
- Solved all six batches independently for weight, milkfat and MSNF, then rounded by scale with milk taking up the difference. Every pound figure on the six sheets matches.
- Checked the rework credit on 26-349-2. All WB-14 components are taken off, and 135 lb is 4.83% of the batch, under the 5% limit.
- Checked the cream sequence. CR-1207 is used up at 864 + 864 + 528 + 399 = 2,655 lb, then CR-1211 balances the batch, as the schedule and QA-L-07 ask.
- Recalculated composition from the rounded pounds. All six batches are within 0.005 of target and total within 1 lb of batch weight.
- Checked the pull list by day, week total and left after against the batch sheets and the on-hand file. All lots, code dates and balances match.
- Entered retest values for each of the four dairy lots and changed the CR-1207 on-hand figure, then recalculated in LibreOffice. The batch sheets and pull list followed correctly and the checks stayed OK. An on-hand figure too low to cover the week was flagged.
- Compared the Inputs tab with the schedule, SPEC-MIX rev 7, the COAs and the lots on hand. No transcription errors found.
- Compared the sheets with the blank L-14. All lines are kept, and the signature lines, operator columns and mix test are blank.
- Viewed page images for the lot tests, four batch sheets, pull list, Inputs and Calc, and checked print settings on every tab. All are set to one page, and the pages viewed are readable.
- Checked the message's figures and claims (yolk pails, rework room, leftovers, lot table, pounds table) against the workbook. All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lot means after 0.0010 g fat blank, voided dish T5 left out (fat / total solids / MSNF %): milk WM-1211 3.65/12.41/8.76; condensed CS-1210 0.34/34.88/34.54; cream CR-1207 40.27/45.49/5.22; cream CR-1211 38.75/44.23/5.48. All duplicates agree within QA-L-07 limits.
   - The work **agrees**
2. Pounds solve milkfat, MSNF and batch weight together with no added water; allow 1-2 lb on dairy for rounding order. 26-348-1 WB-14 (9.16 lb/gal, 2750 lb batch): whole milk 972, condensed 419, cream CR-1207 864, corn syrup 102.7, sugar 385, stabilizer 6.88; 26-348-2 is identical.
   - The work **agrees**
3. 26-349-1 FC-13 (9.15 lb/gal, 1830 lb batch): whole milk 668, condensed 254, cream CR-1207 528, corn syrup 45.6, sugared yolk 72.5, sugar 258.1, stabilizer 2.75, salt 0.92. Yolk = 1.60% of batch / 40.4% sugar-free solids; its 10% sugar comes off the sucrose.
   - The work **agrees**
4. 26-349-2 CH-12 (9.31 lb/gal, 2795 lb batch): whole milk 987, condensed 330, cream CR-1207 399, cream CR-1211 306, corn syrup 99.4, sugar 442.3, stabilizer 5.25, cocoa 89.4, salt 1.68, rework 135. The 399 lb is all that is left of CR-1207 (2,655 - 864 - 864 - 528); rework counted at WB-14 targets for every component, 4.8% of batch.
   - The work **agrees**
5. 26-350-1 WB-14 (9.16 lb/gal, 2750 lb batch): whole milk 939, condensed 415, cream CR-1211 901, corn syrup 102.7, sugar 385, stabilizer 6.88. More cream than Monday because CR-1211 tests 38.75% fat, not 40.27%.
   - The work **agrees**
6. 26-350-2 SS-05 (9.25 lb/gal, 1850 lb batch): whole milk 1045, condensed 356, cream CR-1211 137, corn syrup 92.2, sugar 212.8, stabilizer 6.48, salt 0.93. Stabilizer is Crestgel SS-40.
   - The work **agrees**
7. Week totals pulled / left, lb: milk 5583/1497; condensed 2193/447; CR-1207 2655/0; CR-1211 1344/936; sugar 2068.2/381.8; syrup 545.3/464.7; yolk 72.5/107.5; cocoa 89.4/110.6; IC-30 28.64/59.36; SS-40 6.48/24.52; salt 3.53/38.47; rework 135/0. By day: Mon: milk 1944, condensed 838, CR-1207 1728, CR-1211 0, sugar 770.0, syrup 205.4; Tue: milk 1655, condensed 584, CR-1207 927, CR-1211 306, sugar 700.4, syrup 145.0; Wed: milk 1984, condensed 771, CR-1207 0, CR-1211 1038, sugar 597.8, syrup 194.9.
   - The work **agrees**
8. Check from rounded pounds lands within 0.05 of target on every sheet; total solids targets are WB-14 41.25, FC-13 40.80, CH-12 43.83, SS-05 32.90 (cocoa less 4.2% moisture).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
