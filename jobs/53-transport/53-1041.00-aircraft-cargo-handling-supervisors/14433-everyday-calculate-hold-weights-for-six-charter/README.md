# Calculate hold weights for six charter flights

[All jobs](../../../README.md) › [Transport](../../README.md) › [Aircraft Cargo Handling Supervisors](../README.md) › everyday assignment for O\*NET task 14433

> **O\*NET task:** Calculate load weights for different aircraft compartments, using charts and computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the weight and cube in every baggage hold of six charter flights and complete the airline's compartment weight form for each. |
|:---|:---|
| Employer (invented) | Boggy Creek Aviation Services, Orlando, FL |
| To hand over | Excel workbook: day summary and six flight sheets on Form LC-214 |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; Kimi K3.1 Pro: 3 minutes; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Kim, Manager, Load Control, Laurel Coast Airlines  
> **To:** Hector Soto, Load Supervisor, Boggy Creek Aviation Services, Orlando (hsoto@boggycreekaviation.com)  
> **Cc:** Ashley Williamson, Station Manager (awilliamson@boggycreekaviation.com)  
> **Sent:** Friday, November 20, 2026, 10:52 PM  
> **Subject:** Compartment weights, six MCO departures, Sat 21 Nov
>
> Hector,
>
> I need the compartment load weights for tomorrow's six band charters: LCA 8401, 8403, 8405, 8407, 8409 and 8411. Please send them by 6:00 AM so my desk can start the weight and balance on 8401.
>
> Send one Excel workbook on our Form LC-214. I want the day summary filled in and one sheet per flight, named with the flight number. Use the sheet for the correct aircraft type. Keep your formulas live, because my controllers check the arithmetic.
>
> Attached are GOM Chapter 7, my load plan from Thursday and the blank form. Work from your own final bag counts, scale weights and cargo manifest, and include anything that changed after your bag room closed.
>
> Please be exact on these points:
>
> - Chapter 7 was revised on November 1. Use Rev 14 for every weight and limit.
> - Check each hold on both weight and cube. If one is over, make the move Chapter 7 calls for and show me the hold as you will load it. I do not want a sheet that tells me a hold is over and leaves it there.
> - Complete the floor loading block for every piece over 150 lb.
> - Fill in every line. If there is nothing in it, enter zero.
>
> We work the balance here, so leave that out. The workbook is all I need. Please name it LC-214_MCO_21NOV26.xlsx.
>
> Christine Kim  
> Manager, Load Control  
> Laurel Coast Airlines

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cargo\_Manifest\_LCA\_21NOV26.pdf](inputs/Cargo_Manifest_LCA_21NOV26.pdf) · PDF, 4 KB
- [Equipment\_Scale\_Log\_LCA\_20NOV26.xlsx](inputs/Equipment_Scale_Log_LCA_20NOV26.xlsx) · Excel workbook, 8 KB
- [Form\_LC-214\_blank.xlsx](inputs/Form_LC-214_blank.xlsx) · Excel workbook, 11 KB
- [LCA\_GOM\_Ch7\_Compartment\_Weights\_Rev14.pdf](inputs/LCA_GOM_Ch7_Compartment_Weights_Rev14.pdf) · PDF, 89 KB
- [LCA\_Load\_Plan\_MCO\_21NOV26.pdf](inputs/LCA_Load_Plan_MCO_21NOV26.pdf) · PDF, 4 KB
- [bagroom\_closeout\_LCA\_21NOV26.csv](inputs/bagroom_closeout_LCA_21NOV26.csv) · CSV table, 6 KB
- [bagroom\_late\_changes\_20NOV26.txt](inputs/bagroom_late_changes_20NOV26.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LC-214\_MCO\_21NOV26.xlsx](output/LC-214_MCO_21NOV26.xlsx) · Excel workbook, 50 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christine,
>
> LC-214_MCO_21NOV26.xlsx is ready, with the day summary and one sheet per flight. As loaded, every hold is inside its Rev 14 weight and cube limits, and all combined limits are met.
>
> | Flight | Hold 1 (lb) | Hold 2 (lb) | Hold 3 (lb) | Hold 4 (lb) | Hold 5 (lb) | Total (lb) |
> |---|---|---|---|---|---|---|
> | 8401 | 715 | 2,440 | 4,408 | 668 | N/A | 8,231 |
> | 8403 | 616 | 2,281 | 4,084 | 1,674 | N/A | 8,655 |
> | 8405 | 1,018 | 2,342 | 4,632 | 832 | N/A | 8,824 |
> | 8407 | 1,549 | N/A | 2,184 | 1,904 | 1,160 | 6,797 |
> | 8409 | 1,410 | 2,134 | 4,616 | 656 | N/A | 8,816 |
> | 8411 | 1,904 | N/A | 2,280 | 1,964 | 1,284 | 7,432 |
>
> **Moves to bring a hold inside limits**
> - **8403:** Hold 4 was 121 lb over its weight limit, so 4 standard bags go to hold 3. Hold 4 now has only 7 lb to spare.
> - **8411:** Hold 5 was 14.0 cu ft over its cube, so 3 standard bags go to hold 4. Hold 5 now has only 1.0 cu ft to spare.
>
> **Spreader boards (34 lb each, included above)**
> - **8401:** one under the sound rack in hold 2.
> - **8411:** one under the irrigation pump in hold 1.
>
> **Changes after the bag room closed**
> - **8401:** 9 more standard bags in hold 3.
> - **8405:** cart 8405-03 is in hold 3, not hold 2.
> - **8409:** one bag scaled at 108 lb. It is out of the bag count and on line F at actual weight.
> - **8411:** one sousaphone fewer, and the other five were reweighed at 236 lb.
>
> **Please note**
> - **8409 bag:** I took the 108 lb bag out of the heavy count on its cart, because the bag room called it a heavy bag. If it was tagged standard, hold 3 goes up 28 lb and 1.5 cu ft, still inside limits.
> - **8409 wheel (COMAT 26-1191, hold 1):** it stands 48 in high, and Chapter 7 gives no door or hold heights, so I have not confirmed it fits upright. The floor check of 130.1 lb/sq ft is for the wheel on its stand. If it has to be laid over, that check must be redone.
> - **Time prepared:** this box shows the data cutoff, 2235 on 20 Nov, not a clock time. "Prepared by" shows Hector Soto.
> - **Workings:** the bag counts by cart, scale weights and dimensions are below each form, outside the print area, so your controllers can trace the figures.
>
> Hector Soto  
> Load Supervisor, Boggy Creek Aviation Services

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

- **Nothing**. Every weight, late change, bag move and floor check agrees with the source records, and the formulas are live. The time box shows when the data was current, not when the form was finished, which changes no loading decision.
- **Nothing** (counts). Bag counts, weights, limits, late changes and both bag moves agree with the source records and the manual. The time box shows when the data was current, not when the form was finished, which changes no weight or decision.
- **Nothing**. Weights, late changes, limits, bag moves and floor checks agree with the source records and current manual, and formulas are live. The preparation-time box shows when the data was current, plainly labelled, which changes nothing for load control.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the day summary, the 'Time prepared' box says 'Data as of 2235 20NOV26', which is when the bag room note was written. It should show when the form was completed, and nothing says that time is still to be entered. *(fact or figure)*

The verdict: The weights, volumes, floor checks and bag moves for all six flights are correct, include the late changes and use live formulas. The only fault is a minor one: the 'Time prepared' box shows the bag room note's time instead.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every hold weight, cube, late change and required bag move is right, with live formulas tracing back to carts, scale lines and manifest entries. | Every hold weight, late change, spreader board and bag move is right, with live formulas tracing back to each cart and scale line. | Every hold weight, cube, late change, bag move and spreader board agrees with the source records and Rev 14, with live formulas a controller can trace. |
| What holds it back | The "Time prepared" box gives the bag room note's time instead of when the form was completed. | The "Time prepared" box shows when the bag data was current, not when the form was completed, and does not flag it. | The "Time prepared" box shows the bag room note's data time instead of when the form was completed. |
| Why this grade | All six flights are correct, including the late bag changes, two overfull holds fixed by the manual's rule and two heavy pieces put on spreader boards. Many experienced people would miss one. The only slip is a harmless time entry. | All six flights are correct under the new manual, including late changes and both overloaded holds, and Load Control can check every figure. Most experienced supervisors would slip somewhere; the only fault here is a mislabelled time. | All six flights are right, including the late bag changes, the voided cart, two overloaded holds and two pieces needing floor boards. Most experienced people would slip somewhere; here only a time box is off. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Weights, bag counts, late changes, limits, moves and floor checks agree with the source records and the November rules. The time box shows the data cutoff, is labelled as such, and affects no load figure.
- **Nothing** (counts). Weights, volumes, floor checks, bag moves and late changes agree with the source records and the current manual. The only fault is a time box showing the data cutoff, clearly labelled, which changes no load figure.
- **Nothing**. The hold weights, limits, late changes, bag moves and floor checks agree with the manual and station records. The time box shows when the data was current, is labelled that way, and changes no load figure.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Time prepared" box on the day summary gives the bag-room data cutoff, 2235 on 20 November, not when the form was prepared. It should show the actual time. The entry is labelled "Data as of" and the message explains it, so no load figure is affected. *(fact or figure)*

The verdict: The hold weights, volumes, floor checks, bag moves and late changes are correct for all six flights, with live formulas that can be traced. The only slip is the \"Time prepared\" box, which shows the data cutoff instead of a preparation time.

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
| What it does best | Every hold weight and cube is right under Rev 14, including late bag changes, both required bag moves and both spreader boards. | Every hold weight is right, including the late changes, the two required bag moves and both spreader boards, with live formulas traceable to source. | Every hold weight is right, with all late changes, both required bag moves and both spreader boards worked correctly in live, traceable formulas. |
| What holds it back | The "Time prepared" box shows the bag-room data cutoff instead of the time the form was actually prepared. | The "Time prepared" box gives the bag-room data cutoff instead of the actual time the form was prepared. | The "Time prepared" box gives the bag-room data cutoff instead of the time the form was actually prepared. |
| Why this grade | All six flights are correct and as loaded, with live formulas and traceable workings. It catches every late change and rule trap, where most busy supervisors would miss at least one. The only slip is a harmless time entry. | Most people would miss at least one late change, limit breach or floor check across six flights. This caught them all, showed each hold as it will be loaded, and left only one harmless form entry wrong. | All six flights' weights are correct under the new rules, overfull holds are fixed and late changes are included. Most experienced people would miss at least one of these traps. The only slip is a labelled time box. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 24 hold weights and cubes in code from the bag close-out, scale log, manifest, load plan and late-change note; every hold total matches the workbook to the pound and to 0.1 cu ft.
- Late changes: cart 8401-06 (+9 standard bags), 8405-03 moved to hold 3, the 108 lb bag on 8409 and the 8411 reweigh to 236 lb are each applied once and correctly.
- The voided scans of cart 8407-03 are excluded, so the cart is counted once, in hold 4. Tag ranges agree with piece counts throughout.
- Rev 14 program weights, hold limits and combined limits for both aircraft types match Chapter 7.
- Kilogram lines (193, 360 and 260 lb) are converted at 2.2046 and rounded correctly; gross weight is used, not chargeable weight.
- 8403 hold 4 was 1,802 lb against 1,681 lb, so 4 bags to hold 3 is the fewest that works and goes to the correct hold. The before and after figures are right.
- 8411 hold 5 was 222.0 cu ft against 208 cu ft, so 3 bags to hold 4 is the fewest that works and goes to the correct hold. Hold 4 stays inside its limits at 292.5 of 301 cu ft.
- Floor loading: all nine pieces over 150 lb are listed with correct contact areas and lb/sq ft. Only the sound rack (247.2) and the pump (162.0) need boards, and 34 lb is added to the right hold for each.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Formulas are live and the day summary links to the flight sheets.
- Form labels match the blank form. Flight numbers, tails, destinations, departure times, aircraft types and planeside and crew bag counts match the load plan.
- The table and statements in the message match the workbook, including the 28 lb and 1.5 cu ft sensitivity for the 8409 bag.
- Rendered the workbook to seven pages and viewed the day summary and the 8403, 8409 and 8411 sheets: no clipped or overlapping text, and the remarks are readable.

Inspector 2:

- Rebuilt all 24 hold weights and cubes from the close-out CSV, late-change note, scale log, manifest, load plan and Rev 14 tables: every form and message figure matches.
- Late changes (8401 +9 bags, 8405-03 to hold 3, 8409 108 lb bag to line F, 8411 five sousaphones at 236 lb) and the 8407-03 VOID scan: all handled correctly.
- Pound conversions at 2.2046 (193, 360 and 260 lb) and cube with the 15% allowance, rounded to 0.1 per line: correct.
- Limits, margins and combined limits against Tables 7-2A and 7-2B: correct for both aircraft types.
- Section 7.6 moves: 8403 moves 4 bags from hold 4 to 3, 8411 moves 3 bags from hold 5 to 4. Both are the fewest needed, go to the right hold, and leave the receiving hold inside its limits.
- Floor loading: every piece over 150 lb is listed, contact areas and lb/sq ft are right, and boards are needed only for the 8401 sound rack (247.2) and 8411 pump (162.0).
- Tail numbers, STDs, destinations, crew and planeside counts, and AWB and COMAT numbers checked against the inputs: correct.
- Formulas traced and the workbook recalculated in LibreOffice: formulas are live, with no errors and no changed values.
- Form labels compared with the blank form and all seven page images viewed: labels unchanged, correct sheet per type, nothing cut off or overlapping.
- Message caveats checked: the 8409 alternative (+28 lb, +1.5 cu ft) and the 7 lb and 1.0 cu ft spare margins are right.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Kimi K3.1 Pro (Moonshot AI): 3 minutes**. The six flight sheets and day summary are otherwise usable: calculations are live, late changes and required load moves are reflected, and holds and floor-loading checks are completed. Only the actual form-completion time is missing.
  - Confirm the actual form-completion time with Hector Soto and replace “Data as of 2235 20NOV26” in Day summary H4 with that time. (3 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The time box is clearly labelled as the data cut-off and the covering message explains it, so nobody is misled and no load figure changes. The weights can go straight into weight and balance.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. All six flights reconcile exactly with the bag-room, scale and manifest data under Rev 14: holds, limits, moves and floor checks are right and the formulas are live. Only the time-prepared entry is wrong; a five-minute correction makes it usable.
  - Change the day-summary 'Time prepared' entry from the data cutoff to the actual clock time the workbook was completed, and correct the matching note in the covering message. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LCA 8401 (737-800): Holds 1-4 = 715 / 2,440 / 4,408 / 668 lb, total 8,231 lb; cube 109.5 / 510.0 / 660.0 / 109.0 cu ft. Includes the 9 late bags in Hold 3 and one 34 lb spreader board in Hold 2. No move needed.
   - The work **agrees**
2. LCA 8403 (737-800): Hold 4 comes to 1,802 lb against a 1,681 lb limit, so 4 standard bags (128 lb, 20 cu ft) move to Hold 3. Final Holds 1-4 = 616 / 2,281 / 4,084 / 1,674 lb, total 8,655 lb; cube 101.2 / 462.7 / 627.5 / 123.8 cu ft. Before the move, Hold 3 was 3,956 lb / 607.5 cu ft and Hold 4 was 1,802 lb / 143.8 cu ft.
   - The work **agrees**
3. LCA 8405 (737-800): Holds 1-4 = 1,018 / 2,342 / 4,632 / 832 lb, total 8,824 lb; cube 102.2 / 484.4 / 695.0 / 135.0 cu ft. Cart 8405-03 (24 standard, 1 heavy) counts in Hold 3 per the late changes note. No move needed.
   - The work **agrees**
4. LCA 8407 (A320): Holds 1, 3, 4, 5 = 1,549 / 2,184 / 1,904 / 1,160 lb, total 6,797 lb; cube 383.0 / 324.0 / 286.0 / 169.9 cu ft. The voided scan of cart 8407-03 is left out. No move needed.
   - The work **agrees**
5. LCA 8409 (737-800): Holds 1-4 = 1,410 / 2,134 / 4,616 / 656 lb, total 8,816 lb; cube 80.9 / 472.2 / 688.5 / 108.0 cu ft. The 108 lb bag leaves the heavy bag count (9 heavy bags remain in Hold 3) and goes on the cargo line at 108 lb and 10.0 cu ft. No move needed.
   - The work **agrees**
6. LCA 8411 (A320): Hold 5 comes to 222.0 cu ft against 208, so 3 standard bags (96 lb, 15 cu ft) move to Hold 4. Final Holds 1, 3, 4, 5 = 1,904 / 2,280 / 1,964 / 1,284 lb, total 7,432 lb; cube 337.3 / 339.0 / 292.5 / 207.0 cu ft. Before the move, Hold 4 was 1,868 lb / 277.5 cu ft and Hold 5 was 1,380 lb / 222.0 cu ft. Uses 5 sousaphones at 236 lb and one spreader board in Hold 1.
   - The work **differs, and the work is right**: Only Hold 1 cube differs: 337.4, not 337.3. The pump is 17.25 cu ft, which rounds up to 17.3.
7. Floor loading: two of the nine pieces over 150 lb need a spreader board: the 8401 sound rack (412 lb on 1.67 sq ft = 247 lb/sq ft) and the 8411 irrigation pump (486 lb on 3.00 sq ft = 162 lb/sq ft). The other seven pass: 8403 vibraphone 21.5 and towbar head 72.7; 8405 amp rack 118.8; 8407 chime case 11.2 and wheelchair 38.2; 8409 xylophone 20.7 and main wheel 130.1 lb/sq ft.
   - The work **agrees**
8. Day total for the six flights: 48,755 lb, 956 checked bags and 2 spreader boards. All combined hold limits are met.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
