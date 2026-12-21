# Figure the week's frit smelter charges

[All jobs](../../../README.md) › [Production](../../README.md) › [Furnace, Kiln, Oven, Drier, and Kettle Operators and Tenders](../README.md) › everyday assignment for O\*NET task 4972

> **O\*NET task:** Calculate amounts of materials to be loaded into furnaces, adjusting amounts as necessary for specific conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the raw material weights for every furnace charge at a tile plant's glaze-frit smelters for one week, plus the materials the warehouse must stage. |
|:---|:---|
| Employer (invented) | Agua Fria Tile & Ceramics, Inc., Phoenix, AZ |
| To hand over | Excel workbook with six charge cards and a week material draw |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER FS-26-0219**
>
> **Agua Fria Tile & Ceramics, Inc. | Plant 2 Frit Smelting, Phoenix, AZ**  
> **Type:** Charge preparation, weekly  
> **Entered:** Friday 2026-02-13, 15:10, by Teresa Henry, Frit Smelting Supervisor (teresa.henry@aguafriatile.com)  
> **Assigned to:** Lead smelter operator  
> **Due:** Monday 2026-02-16, 05:00. First charge is at 06:00.  
> **Priority:** 2
>
> **Work required**
>
> Figure the smelter charges for week 2026-W08, R1, R2 and R3, all runs on the schedule.
>
> 1. Complete one FS-12 charge card for each frit, smelter and charge size. Number the cards 1 up, in smelter and run sequence.
> 2. Complete one FS-13 week draw covering all cards. Walter Santos stages the racks from it and will pull exactly what it says.
>
> Figure per FS-204 Rev 7. Use the Rev 14 formulas, Friday's lab moistures, Friday's inventory count and the smelter status at close of W07.
>
> **Conditions this week**
>
> - R2 is on a new lining and still in break-in.
> - Silo 4 is locked out. No 5-mol borax. Everything runs on 10-mol.
> - Use reclaim to the limit FS-204 allows.
>
> **Hand over**
>
> One Excel workbook, `FS-26-0219_W08_Charges.xlsx`, on the blank forms supplied: one tab per card, then the FS-13 tab. Each card must print on one page, because it gets taped up at the scale. Show the figured weight as well as the scale weight on every line. Jean Wood checks line by line and will send back a card she cannot follow. Leave "Checked by" blank for her.
>
> **Attached**
>
> - Smelt_Schedule_2026-W08.pdf
> - Frit_Formula_Book_Rev14.xlsx
> - FS-204_Figuring_Smelter_Charges.docx
> - Smelter_Heat_Log_W07.xlsx
> - Raw_Material_Moisture_W07.csv
> - Frit_Materials_Inventory_2026-02-13.xlsx
> - FS-12_FS-13_Blank_Forms.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-12\_FS-13\_Blank\_Forms.xlsx](inputs/FS-12_FS-13_Blank_Forms.xlsx) · Excel workbook, 8 KB
- [FS-204\_Figuring\_Smelter\_Charges.docx](inputs/FS-204_Figuring_Smelter_Charges.docx) · Word document, 39 KB
- [Frit\_Formula\_Book\_Rev14.xlsx](inputs/Frit_Formula_Book_Rev14.xlsx) · Excel workbook, 10 KB
- [Frit\_Materials\_Inventory\_2026-02-13.xlsx](inputs/Frit_Materials_Inventory_2026-02-13.xlsx) · Excel workbook, 8 KB
- [Raw\_Material\_Moisture\_W07.csv](inputs/Raw_Material_Moisture_W07.csv) · CSV table, 3 KB
- [Smelt\_Schedule\_2026-W08.pdf](inputs/Smelt_Schedule_2026-W08.pdf) · PDF, 3 KB
- [Smelter\_Heat\_Log\_W07.xlsx](inputs/Smelter_Heat_Log_W07.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FS-26-0219\_W08\_Charges.xlsx](output/FS-26-0219_W08_Charges.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa,
>
> `FS-26-0219_W08_Charges.xlsx` is ready: six charge cards, then the FS-13. Each card prints on one page. Every line shows the figured weight, the scale weight, the lot and the lab sample number. The arithmetic is at the bottom of each card for Jean.
>
> | Card | Smelter | Frit | Heats | Charge factor | Reclaim | On the scale, lb | Maximum, lb | Good packed, lb | Scheduled, lb |
> |---|---|---|---|---|---|---|---|---|---|
> | 1 | R1 | F-1124 | 16 | 2.50 | 10% | 2,598.5 | 2,600 | 33,101 | 32,000 |
> | 2 | R1 | F-2210 | 14 | 2.46 | 8% | 2,594 | 2,600 | 29,756 | 28,000 |
> | 3 | R2 | F-1140, break-in | 13 | 2.01 | 8% | 2,208 | 2,210 | 19,010 | 35,500 with Card 4 |
> | 4 | R2 | F-1140, full charge | 9 | 2.36 | 8% | 2,592 | 2,600 | 16,741 | – |
> | 5 | R2 | F-3305 | 10 | 2.51 | 0% | 2,597.5 | 2,600 | 20,698 | 20,000 |
> | 6 | R3 | F-2218 | 35 | 1.52 | 5% | 1,596 | 1,600 | 44,790 | 44,000 |
>
> At book heat times, every run fits its schedule window.
>
> **Watch on the floor**
> - **R2 changes cards mid-run.** It has 27 heats since the reline, so it stays at 85% through heat 40. Change to Card 4 at heat 41, around 18:30 Tuesday.
> - **R2's first heat is a wash heat.** It goes from opaque F-2210 to clear F-1140. Send that heat to downgrade; it is not in the good packed figure.
> - **F-1140 runs 8% reclaim, not the 10% limit.** Bin 13 holds 3,900 lb. The run would need 4,160 lb at 9%, but takes 3,684 lb at 8%.
> - **Barium carbonate goes on the hopper scale.** It is 212 lb a charge, over the platform limit. The Formula Book's respirator and gloves note only mentions the platform scale, so make sure the hopper crew has them.
>
> **Needs action from you**
> - **Two materials finish the week under minimum:**
>   - Barium carbonate ends at 1,180 lb against a 1,500 lb minimum. PO 48817 still has no ship date.
>   - Zinc oxide ends at 3,272 lb against a 6,000 lb minimum. The inventory sheet shows no open order.
> - **Bay 2 sand may still be drying.** It tested 5.9% Thursday and 5.0% Friday, and the cards use 5.0%. If a newer result comes in lower, refigure the cards. At 4.0%, Card 1 would need about 9 lb less sand per charge.
>
> "Figured by / date" is blank on all the sheets for the lead operator to sign. "Checked by" is blank for Jean. On the FS-13, the five grey lines at the bottom are not used this week.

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

- **Nothing**. I refigured all six cards and the week draw from the source files, and every weight, heat count and package count matched. The new-lining limit, wash heat, borax swap and reclaim limit are handled correctly. Only signatures remain.
- **Nothing** (counts). The weights, heat counts, break-in limit, borax swap, moistures and reclaim limits follow the plant procedure and source files. Each card fits one page, and the week draw adds up and flags both low materials. It only needs signing.
- **Nothing**. I refigured every weight on all six cards and they matched. Heat counts, the new-lining limit, the wash heat, reclaim limits and the week draw also hold. The cards fit one page each and only need signing.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The six charge cards and the week draw are correct: weights, heat counts, the new-lining limit, reclaim and stock warnings all check out against the plant's files. Each card prints on one page with its working shown, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every trap is handled correctly: the break-in split at heat 41, the wash heat, the 10-mol borax swap, newest moistures and the bin-limited 8% reclaim. | Every charge is figured correctly, including the break-in split, wash heat, borax swap and reclaim limited by the bin, with the working shown. | Every charge weight is right, including the break-in split and the reclaim cut to 8%, with the reasoning shown on each card. |
| What holds it back | "Figured by / date" is left blank on every sheet without saying so, and the zinc oxide shortfall is flagged with no suggested action. | "Figured by / date" is left blank on every sheet, and the working notes on the cards are in small, dense print. | "Figured by" is left blank on every sheet, and the explanatory notes at the foot of each card are small and dense. |
| Why this grade | All six cards and the week draw figure correctly under the plant procedure, with live formulas and short notes showing why each number was chosen. The checker can follow every line, and the warehouse can stage from it. | All six cards and the week draw follow the plant procedure and avoid its traps. The checker can trace each number, the warehouse can stage from the draw, and the two low stocks are flagged. Most operators would slip somewhere. | It avoids the traps in this job: new-lining limit, wash heat, borax swap, newest moistures and short reclaim bin. The checker can follow every line, and the stock draw is ready to pull from, with shortages flagged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I refigured all six cards and the week draw from the source files; every weight, heat count and package count matched. Break-in limits, reclaim limits and the borax swap are handled correctly, and each card prints on one page.
- **Nothing** (counts). The recipes, moistures, weight limits, heat counts and stock draws agree with the supplied files and plant procedure. The cards print on one page each, show their working, and only need the normal signatures.
- **Nothing**. I recalculated every weight, heat count and weekly total from the supplied files, and all matched. The new-lining limit, wash heat, borax swap and short reclaim bin are handled correctly, and the cards are clear and print on one page.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All six charge cards and the week's material draw are correct and can be used as they stand. They handle the new lining, the borax swap and the short reclaim bin properly, each card prints on one page, and both low-stock materials are flagged.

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
| What it does best | Every scale weight, charge factor and heat count checks out, including the break-in card split, the wash heat and the reclaim cut to 8%. | Every charge weight, heat count and reclaim percentage follows the plant procedure, including the break-in split, wash heat and borax substitution. | Every charge weight, heat count and reclaim percentage follows the plant procedure, including the break-in card split, the wash heat and the bin-limited 8% reclaim. |
| What holds it back | The Tuesday 18:30 card change ignores turnaround time between heats, and the figuring notes on each card are in small print. | The working notes on each card are small and dense for a sheet taped up at the scale. | The figuring notes on each card are in small, dense type, and the unused grey lines add some clutter to the draw sheet. |
| Why this grade | I refigured all six cards and every weight matched. It handles each trap in the procedure, shows the checker its working, and warns of two materials running short. Most experienced operators would slip somewhere or explain less. | All six cards and the week draw check out against the source files. The usual traps were caught, the checker can follow each line, and the supervisor is told about two material shortages. | All six cards and the material draw are correct and ready to use. The hidden traps were caught, the checker can follow each step, and the supervisor is warned about two low stocks and damp sand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refigured all six cards from the Formula Book, Friday moistures and FS-204 in separate code: every line (material, as-weighed, scale weight) matched, and so did the totals.
- Charge factors 2.50, 2.46, 2.01, 2.36, 2.51 and 1.52: each is the highest two-decimal factor under its maximum, and every rounded total is also under it.
- F-1140 reclaim tested at 10%, 9% and 8%: it needs 4,636, 4,160 and 3,684 lb against 3,900 lb in bin 13, so 8% is right.
- Heat counts 16, 14, 13+9, 10 and 35 cover the schedule. The break-in split at heat 40 and the single wash heat on R2 follow FS-204 3.2 and table 3.
- Recalculated lab moistures from the wet and dry weights: all agree. The cards use the newest result for the lot to be drawn, and the sample numbers are correct.
- Borax 10-mol factor 1.31 is applied to the BX5 book weight on every card that needs it, and the line order follows the Formula Book.
- Traced the FS-13 formulas to the card rows: draws, balances, package counts and under-minimum flags (BAC-1 and ZNO-1) are correct against the inventory.
- Run times at book heat hours fit every window. The change to heat 41 works out to about 18:24 Tuesday, as the message says.
- Checked page setup and PDF output: 7 pages, one per tab, nothing cut off or overlapping. Checked by is blank as asked.
- Checked the figures and claims in message.md against the workbook and inputs: all hold, including about 9 lb less sand at 4.0% moisture.

Inspector 2:

- Refigured all six cards in my own code from FS-204 Rev 7, Formula Book Rev 14 and Friday's moistures. Every dry, figured and scale weight matches.
- Charge factors 2.50, 2.46, 2.01, 2.36, 2.51 and 1.52 are each the highest two-decimal value under the maximum. Rounded totals also stay under it.
- R2 break-in: 27 heats on the status sheet, so heats 28-40 are held to 2,210 lb and Card 4 starts at heat 41. Correct.
- Reclaim: F-1140 needs 4,636 lb at 10%, 4,160 lb at 9% and 3,684 lb at 8%, against 3,900 lb in bin 13. 8% is right, and the other bins cover their book limits.
- Wash heats: only R2 F-2210 (opaque) to F-1140 (clear) needs one. It is charged, drawn and left out of good packed frit. Correct.
- Heat counts 16, 14, 13+9, 10 and 35 cover the scheduled pounds with whole heats and no extra heat.
- Moistures, lots and lab sample numbers are the newest Friday result for the lot or bin to be drawn, including sand bay 2 and kaolin KA-2291.
- 10-mol borax is at 1.31 on the 5-mol book weight, shown on the right line and in Formula Book order on all cards.
- FS-13: the card columns, week draw, balance left, minimum flags (BAC-1 and ZNO-1 only) and package counts all match my figures.
- Formulas: the FS-13 links point to the right card rows and heat counts. Cached values agree with the formulas.
- Print: the workbook gives 7 pages, one per tab. I viewed pages 1 and 3 to 7 and found nothing cut off or overlapping. Checked by is blank.
- Message: the table, schedule-window claim, heat 41 at about 18:30 Tuesday, shortages and 9 lb sand difference (at the same charge factor) all check out.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The six cards and the FS-13 match the schedule, Rev 14 formulas, Friday's moisture and inventory, and the W07 status; charge factors, rounding, heat counts, break-in and reclaim limits all check out.
- **GPT-6.1 Terra (OpenAI): nothing**. The charge cards and week draw are complete, traceable, and ready for the normal checking and staging process.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Six cards and 97 heats: (1) R1 F-1124, 16 heats; (2) R1 F-2210, 14; (3) R2 F-1140 break-in, 13; (4) R2 F-1140 full charge, 9; (5) R2 F-3305, 10; (6) R3 F-2218, 35. Heats = packed lb on the schedule / (charge factor x melt yield x 0.96), rounded up, plus the wash heat.
   - The work **agrees**
2. R2 split: 27 heats were tapped since the reline, so heats 28-40 (13 heats) are limited to 85% of 2,600 = 2,210 lb, and full charge starts at heat 41. The first F-1140 heat is a wash heat (last frit tapped on R2 was opaque F-2210), so only 12 of the 13 count toward the order. No other run needs a wash heat.
   - The work **agrees**
3. Charge factors, card 1 to 6: 2.50, 2.46, 2.01, 2.36, 2.51, 1.52. Scale totals: 2,598.5; 2,594; 2,208; 2,592; 2,597.5; 1,596 lb. Each is the highest two-decimal factor whose as-weighed total, with moisture and reclaim, stays at or under the maximum (2,600 / 2,600 / 2,210 / 2,600 / 2,600 / 1,600).
   - The work **agrees**
4. Reclaim percent: F-1124 10%, F-2210 8%, F-2218 5% (all at book limit), F-3305 none (limit 0). F-1140 is held to 8% by stock: 13 x 156 + 9 x 184 = 3,684 lb of the 3,900 lb in Bin 13, while 9% would need about 4,160 lb.
   - The work **agrees**
5. 10-mol borax replaces 5-mol at 1.31 lb per lb, with 1.3% moisture, and melt yield per book batch is unchanged. Scale weights, card 1 to 6: 144, 306, 604, 708, 126, 150 lb per heat.
   - The work **agrees**
6. Card 1 scale weights, lb: sand 882, feldspar 534, kaolin 97.5, whiting 380, dolomite 144, zinc oxide 140, 10-mol borax 144, niter 27, reclaim 250. Example: sand 372 x 2.50 x 0.90 / (1 - 0.050) = 881.05, to 882. Friday moisture for the lots to be drawn applies: sand SS-0212B 5.0%, kaolin KA-2291 7.8%.
   - The work **agrees**
7. Week draw, lb: sand 68,420; feldspar 34,500; kaolin 11,110; zircon 8,008; whiting 26,748; dolomite 4,789; barium carbonate 2,120; zinc oxide 11,178; 10-mol borax 27,322; boric acid 2,732; niter 1,579.5; reclaim RC-1124 4,000, RC-2210 2,856, RC-1140 3,684, RC-2218 2,712.5.
   - The work **agrees**
8. Every material covers the week. Two finish under minimum: zinc oxide 3,272 lb left against 6,000, and barium carbonate 1,180 lb left against 1,500. Packages to stage: kaolin 6 sacks, zircon 4 sacks, 10-mol borax 14 sacks, dolomite 96 bags, barium carbonate 43, zinc oxide 224, boric acid 55, niter 32.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
