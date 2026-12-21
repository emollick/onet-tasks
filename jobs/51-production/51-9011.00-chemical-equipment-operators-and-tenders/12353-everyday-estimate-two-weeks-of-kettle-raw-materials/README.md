# Estimate two weeks of kettle raw materials

[All jobs](../../../README.md) › [Production](../../README.md) › [Chemical Equipment Operators and Tenders](../README.md) › everyday assignment for O\*NET task 12353

> **O\*NET task:** Estimate materials required for production and manufacturing of products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what raw materials a resin plant needs for two weeks of scheduled batches, track daily stock, and fill in the order release form. |
|:---|:---|
| Employer (invented) | Stonington Size & Resin Company, Gladstone, MI |
| To hand over | Excel workbook with stock, requirements, daily balances and completed release form |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Gemini 4 Neon: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, October 16, 2026
>
> Darnell,
>
> I move to the Quality bench on Monday, so the two-week material estimate is yours, starting with this one. It covers the kettle schedule for October 19 to 30, Rev 2. Rebecca Austin places the releases from it today, so treat today as the release date.
>
> Build one Excel workbook named `material_estimate_2026-10-19.xlsx`, with working formulas, not typed-in results. It needs:
>
> 1. Stock on hand this morning, in usable pounds, for every material on Rebecca's list and for the FB-6 base in T-2. Show the tank gauging step by step.
> 2. Pounds required, batch by batch and by material, with totals.
> 3. A running balance for each material and for the base, all ten working days, with open orders and your new orders in it.
> 4. Form P-14, filled in, as a tab in the same workbook. Keep her layout.
>
> Follow the rules on the second sheet of the raw materials list. Rebecca holds us to them and so does Floyd Pierce.
>
> Work from Virginia's gauge sheet and Luis's count, both from this morning. The batch cards are the current revisions.
>
> Give a requested delivery date on every P-14 line. No two bulk trucks can land on the same day. If a material can't be held at its minimum, put it in the remarks: which days, how far under, and whether any batch runs short.
>
> Send the workbook to Rebecca (raustin@stoningtonsize.com) and copy Floyd (fpierce@stoningtonsize.com). No cover report. They read the P-14 first and go to the other tabs when they question a number, so label everything in pounds and keep the codes on it.
>
> Check your arithmetic twice. A truck we can't unload costs us the same as a truck we forgot.
>
> Ingrid Hughes

Files that came with it ([all of them as text](inputs-as-text.md)):

- [batch\_cards\_current.pdf](inputs/batch_cards_current.pdf) · PDF, 12 KB
- [form\_P-14\_release\_request.xlsx](inputs/form_P-14_release_request.xlsx) · Excel workbook, 6 KB
- [kettle\_schedule\_wk43-44\_rev2.xlsx](inputs/kettle_schedule_wk43-44_rev2.xlsx) · Excel workbook, 9 KB
- [open\_orders\_2026-10-16.csv](inputs/open_orders_2026-10-16.csv) · CSV table, 1 KB
- [raw\_materials\_list.xlsx](inputs/raw_materials_list.xlsx) · Excel workbook, 8 KB
- [tank\_book.xlsx](inputs/tank_book.xlsx) · Excel workbook, 18 KB
- [tank\_gauge\_sheet\_2026-10-16.pdf](inputs/tank_gauge_sheet_2026-10-16.pdf) · PDF, 3 KB
- [warehouse\_count\_2026-10-16.csv](inputs/warehouse_count_2026-10-16.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [material\_estimate\_2026-10-19.xlsx](output/material_estimate_2026-10-19.xlsx) · Excel workbook, 94 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ingrid,
>
> The estimate workbook is ready, but **it has not gone out.** I can't send mail from here. It needs to go to raustin@stoningtonsize.com, copy fpierce@stoningtonsize.com, today, because the lead times count from today's release.
>
> The P-14 is the first tab, with 12 lines to release. Everything holds its minimum except casein, and no batch runs short.
>
> **Casein (RM-150) goes under minimum for one day.**
> - With the 8-day lead, the earliest it can be received is Wed 10/28, usable 10/29.
> - It closes 10/28 at 1,194 lb, which is 306 lb under the 1,500 lb minimum.
> - If Quality releases the HOLD lot (CN-25-118, 2,000 lb, result due 10/23) by 10/27, the minimum holds.
>
> **Bulk trucks, one a day**
>
> | Date | Material | Order |
> |---|---|---|
> | 10/20 | Rosin | Open |
> | 10/21 | Wax | Open |
> | 10/22 | Rosin | New |
> | 10/23 | Caustic | New |
> | 10/27 | Wax | New |
>
> **For Rebecca**
> - Epichlorohydrin, fumaric and stearic can only land on Fri 10/23; that is both the first day and the last.
> - Epichlorohydrin is the tightest. If it is not in by 10/26, P26-300 runs short on 10/27.
>
> **For Floyd**
> - **Rosin trucks:** they only fit in T-1 if R-1 runs on schedule. If B26-212 doesn't run Monday, the 10/20 truck is about 1,700 lb over safe fill. The 10/22 truck needs B26-212, 213 and 214 all run, and then leaves 4,318 lb of room.
> - **FB-6 base:** T-2 stays above its heel and under safe fill all ten days, so there is nothing to take to the scheduler. On Mon 10/26, don't pump B26-216 into T-2 until K-3 has drawn its base, or the tank would go about 5,900 lb over safe fill.
> - **Dock on Fri 10/23:** six packaged lines land the same day as the caustic truck. If that is too much, DETA and adipic can move to 10/26 and lignosulfonate to 10/27.
>
> Biocide and defoamer need no order. They finish at 245 lb and 100 lb, close to their minimums, so expect both on the next estimate.
>
> I ran the balances a second time outside the workbook and they matched. "Prepared by" says only "Darnell", since I had no last name to use. Please add it before it goes.
>
> The file is `output/material_estimate_2026-10-19.xlsx`.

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

- **Nothing**. Stock, requirements, order quantities and delivery dates agree with my own check against the source files and planning rules. No two bulk trucks share a day, each fits its tank, and the one unavoidable shortfall is clearly explained.
- **Nothing** (counts). Stock, requirements, balances and the order form agree with the source sheets and follow the purchasing rules. Trucks fit and never share a day, and the one unavoidable shortfall, casein on October 28, is clearly explained.
- **Nothing**. Stock, requirements, order sizes and delivery dates agree with the source papers and the planning rules. No two trucks share a day, every truck fits its tank, and the one unavoidable shortfall is clearly explained on the order form.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is sound and ready to use: stock, batch needs, daily balances and all twelve orders follow the plant's rules. Trucks fit and never share a day, and the one-day casein shortfall is clearly explained. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every order quantity and delivery date follows the plant's rules, with trucks spaced one a day and each checked to fit its tank. | Every stock, requirement, balance and order figure holds up on recalculation, and the release form gives safe, rule-compliant delivery dates with the consequences of lateness. | All twelve release lines have correct quantities and workable dates, with bulk trucks on separate days and every figure traceable through live formulas. |
| What holds it back | Long remarks on the order form and many dense supporting tabs make it slower to read than it needs to be. | Some form remarks are long, small-print blocks, and the supporting workbook runs to twelve tabs, so a quick reader must hunt a little. | Some P-14 remarks are dense, and twelve tabs with small print make a printed copy slow to read. |
| Why this grade | Stock, usage, orders and dates are all correct and built on live formulas. It avoids the traps in the files, explains the one unavoidable shortfall, and warns which batch delays would stop a truck unloading. | I recalculated the stock, usage and daily balances and they matched. It avoids the traps in the files, spaces the bulk trucks safely, explains the one unavoidable shortfall, and flags a tank overfill risk most people would miss. | It avoids the traps: held casein, weak caustic, rework, the cancelled batch and one truck a day. It states the single unavoidable shortfall exactly. Purchasing could place orders from it today, which many experienced people's versions would not allow. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated stock, requirements, daily balances, order sizes and delivery dates from the source files, and they match. The order form follows the rules and explains the one unavoidable shortfall. It only needs forwarding.
- **Nothing** (counts). Tank stocks recalculated from the gauge sheet match, and the order quantities, lead times and truck dates follow the plant's rules. The one unavoidable shortfall, casein, is clearly explained. The workbook only needs forwarding.
- **Nothing**. Stock, batch needs, order sizes, lead times and truck dates follow the plant's rules and agree with the source sheets. The one unavoidable shortfall is clearly explained. It only needs forwarding, which the message says plainly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook gets stock, requirements, daily balances, order sizes and delivery dates right, with live formulas and the order form's layout kept. It flags the one-day casein shortfall and the tight rosin deliveries clearly. Nothing was found wrong with it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Every order quantity and delivery date traces through live formulas to the gauge readings, batch cards and planning rules, with truck fit checked each day. | Every order, tank level and truck date follows the plant's rules, with live formulas and remarks stating what happens if a delivery fails. | Every stock figure, requirement, order and delivery date I recomputed matched, and each bulk truck is shown to fit its tank. |
| What holds it back | Six packaged deliveries are stacked on the same Friday as the caustic truck, and some P-14 remarks are dense to read. | Six packaged deliveries land on the same Friday as the caustic truck, and that dock crowding is raised only in the message. | Some P-14 remarks are dense small print, and six packaged deliveries are stacked on the same Friday as a caustic truck. |
| Why this grade | The stock, usage and order figures hold up, no two bulk trucks share a day, and the one unavoidable casein shortfall is explained. It also warns about tank overfill risks most people would miss. | It avoids the traps in the files: stock on hold, a cancelled batch, rework, strength corrections and tank room. The order form is ready to use, and the one unavoidable shortfall is explained exactly. Most experienced operators would miss something. | The numbers hold up when recalculated, and the traps in the files were all handled: a cancelled batch, rework, held stock and assay corrections. The one unavoidable shortfall is explained exactly, with useful warnings about tank room. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tank gauging rebuilt from the gauge sheet, charts and density tables: T-1 59,942, T-2 28,076, T-3 19,508 and T-4 49,398 usable lb. All match. The T-1 and T-2 outage readings were converted correctly.
- Packaged stock re-summed from the count: released lots only, partials included, casein HOLD lot left out, received DETA not counted twice. All match.
- Batch requirements recomputed for all 36 scheduled batches, with S26-392 left out, W26-509 cut 10% for rework, 48.8% caustic and 28.2% ammonia corrections, and handling allowances. All totals match.
- Ten-day balances rebuilt for the 14 materials and the FB-6 base. The daily closes match. Casein alone goes under, on 10/28 at 1,194 lb, 306 lb short of its minimum.
- Order quantities, earliest receipt dates and last days to hold minimum recomputed for all 12 lines. All match, and biocide and defoamer need no order.
- Bulk trucks checked for one a day and safe fill: 10/20, 10/21, 10/22, 10/23 and 10/27 all fit. The 4,318 lb room on 10/22 and the 1,696 lb overage if B26-212 does not run are both right.
- The batch named as running short in each P-14 remark was checked against that day's draws. All are right.
- T-2 stays above heel and under safe fill every day. The 10/26 sequence warning (5,900 lb over, then 3,850 lb of room after the K-3 draw) is right.
- Packaged deliveries checked against most allowed on site, HOLD lot included. All are within limits.
- Workbook recalculated in LibreOffice: no cell values changed and there were no error cells. Results are live formulas.
- Strapping charts, materials list and schedule copied into the workbook were compared cell by cell with the inputs. No differences.
- P-14 compared with the blank form: headings, columns and footer are kept. The printed page is readable with no cut-off remarks.
- Figures and dates in the message checked against the workbook. They agree, and it says plainly that the email was not sent.

Inspector 2:

- Worked out tank gauging independently (outage/innage, chart interpolation, density by temperature and 48.8% NaOH, heel): T-1 59,942, T-2 28,076, T-3 19,508, T-4 49,398 usable lb. All match.
- Re-added the warehouse count with REL lots and partials only: every packaged stock figure matches. The casein HOLD lot and off-list items are correctly left out.
- Compared the copied strapping charts, the materials list and all 37 schedule lines cell by cell with inputs/: no differences.
- Recomputed pounds required for all 36 live batches, including the cancelled S26-392, the 10% rework cut on W26-509, the short batches, the assay corrections and the allowances: all 15 column totals match.
- Recomputed the ten-day running balance for 14 materials and the FB-6 base, with receipts counted the next working day: all closing balances match.
- Recomputed order quantities, lead times, last day to hold minimum, and the first batch to run short for each material: all 12 P-14 lines match. Biocide and defoamer need no order.
- Checked bulk trucks: one a day on 10/20, 10/21, 10/22, 10/23 and 10/27. Each fits under safe fill at opening. The rosin truck on 10/22 has 4,318 lb of room.
- Checked casein: under minimum on 10/28 only, at 1,194 lb (306 lb under), with no batch short. The remark and the message are correct.
- Checked T-2 heel and safe fill each day, and the 10/26 pump-in warning (5,900 lb over, then 3,850 lb of room after the K-3 draw): correct.
- Checked most-allowed-on-site limits for every packaged delivery, with HOLD stock counted: all are under.
- Recalculated the whole workbook in LibreOffice: no value changed and there were no errors. The formulas are live and traced correctly.
- Compared the P-14 tab with the blank form: all labels, columns and footer text are kept, and the remarks are readable.
- Checked the message's claims (dates, slack, dock load on 10/23, lines that can move, not sent): all are consistent with the files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Neon (Google): nothing**. Every tank gauge, batch requirement, daily balance, and release line is calculated accurately with working formulas, follows all plant receiving and tank rules, preserves Form P-14's layout, and flags the single unavoidable casein dip clearly.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every stock figure, requirement, daily balance, order quantity and P-14 line checks out against the source data, and the one casein shortfall is disclosed exactly as asked. The workbook can be sent as it stands.
- **Muse Ember (Meta): nothing**. Workbook is complete and usable as handed in: formulas, balances, order timing and P-14 remarks check out, with the casein minimum exception clearly flagged. First-name-only preparation and forwarding to Rebecca/Floyd are routine hand-off, not corrections.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Usable bulk stock on Oct 16, after converting gauge readings to innage, interpolating charts and density, and deducting heels: tall oil rosin T-1 about 59,942 lb (116.5 in, 8,213.5 gal, 8.14 lb/gal); FB-6 base T-2 about 28,076 lb (79.75 in, 8.22 lb/gal); caustic T-3 about 19,508 lb (57.5 in, 12.58 lb/gal); slack wax T-4 about 49,398 lb (62.75 in, 6.61 lb/gal).
   - The work **agrees**
2. Period requirements with assay corrections and handling allowances, in lb: RM-101 119,032; RM-110 7,636; RM-120 14,666; RM-130 96,384; RM-135 4,783; RM-140 1,298; RM-145 4,955; RM-150 4,998; RM-160 10,553; RM-165 15,024; RM-170 11,362; RM-175 2,111; RM-180 610; RM-185 112. The cancelled SR-40 batch S26-392 is left out, and W26-509 fresh charges are cut 10% for rework. Differences of a few pounds from rounding are fine.
   - The work **agrees**
3. New bulk orders are one truck each. Rosin 45,000 lb: receivable Thu Oct 22 or Fri Oct 23 only. Caustic 44,000 lb: Wed Oct 21 to Mon Oct 26 by lead time, room and minimum, but Oct 21 is taken by the open wax truck, so Oct 22 to 26. Slack wax 44,000 lb: Mon Oct 26 to Wed Oct 28. The three requested dates must differ from each other and from the open trucks on Oct 20 and 21; for example rosin Oct 22, caustic Oct 23, wax Oct 27.
   - The work **agrees**
4. New packaged orders: fumaric acid 2 sacks (4,000 lb), stearic acid 80 bags (4,000 lb), aqua ammonia 1 tote (2,000 lb), lignosulfonate 40 bags (2,000 lb), casein 40 bags (2,000 lb), DETA 12 drums (5,280 lb), adipic acid 3 sacks (6,000 lb), epichlorohydrin 12 drums (6,348 lb), sulfuric acid 1 tote (3,500 lb). Biocide and defoamer need no order, ending at about 245 lb and 100 lb against minimums of 180 and 80.
   - The work **agrees**
5. Last receiving day that holds the minimum: fumaric, stearic, ammonia and epichlorohydrin Fri Oct 23; DETA, adipic and sulfuric Mon Oct 26; lignosulfonate Tue Oct 27; casein Tue Oct 27. Earliest receipt is Oct 21 for the 3-day items, Oct 23 for the 5-day items and Oct 28 for casein, so fumaric, stearic and epichlorohydrin have Oct 23 as their only day.
   - The work **agrees**
6. Casein is the one material that cannot be held at minimum. Released stock is 5,050 lb, with lot CN-25-118 (2,000 lb) on HOLD and not counted. The close on Wed Oct 28 is about 1,194 lb, 306 lb under the 1,500 lb minimum, for that one day. The order received Oct 28 counts from Oct 29, and no batch runs short. Release of the hold lot on Oct 23 would close the gap.
   - The work **agrees**
7. FB-6 base: 7 R-1 batches add 123,900 lb, each available the next working day, against 129,663 lb used. T-2 stays above its heel and under safe fill every day. The lowest close is about 9,456 lb usable on Oct 19 and the Oct 30 close is about 22,314 lb, so no schedule change is needed.
   - The work **agrees**
8. Closing balances on Oct 30 with open and new orders, in lb: RM-101 30,910; RM-110 3,704; RM-120 48,843; RM-130 41,015; RM-135 3,167; RM-140 1,847; RM-145 1,345; RM-150 2,052; RM-160 3,303; RM-165 3,856; RM-170 2,702; RM-175 3,470; RM-180 245; RM-185 100.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [12353-everyday](../../../../grader-tests/12353-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
