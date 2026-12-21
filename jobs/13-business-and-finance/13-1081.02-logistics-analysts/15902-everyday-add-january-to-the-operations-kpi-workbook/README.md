# Add January to the operations KPI workbook

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15902

> **O\*NET task:** Compute reporting metrics, such as on-time delivery rates, order fulfillment rates, or inventory turns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute January 2026 on-time delivery, fill, OTIF and inventory turns for a medical supply distributor and add them to its monthly KPI workbook. |
|:---|:---|
| Employer (invented) | Citrus Bend Medical Supply, McAllen, TX |
| To hand over | Excel workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Schultz <jschultz@citrusbendmedical.com>  
> **To:** Ronald Tran <rtran@citrusbendmedical.com>  
> **Date:** Monday, February 9, 2026, 8:47 AM  
> **Subject:** FW: January numbers for Thursday
>
> Hi Ronald,
>
> Happy Monday! Raymond's note is below. This is the monthly KPI workbook Oscar kept up before he moved over to purchasing, so it's yours now (congratulations?).
>
> His December version is in the folder, plus the exports he pulled for us last Wednesday, the 4th: order lines, ship lines and deliveries. Mark's inventory and COGS file is in there too, January is closed.
>
> What I need back is the same Excel workbook with January added, saved as Ops_KPI_Workbook_2026-01.xlsx. So a Jan-26 column next to December on every tab that runs by month, and the Late Deliveries tab swapped over to January's list. Please keep the rates as formulas off the Counts tab like he has them, and leave the 2025 columns as they are, those have already gone out.
>
> Oscar's write-up on what counts and what doesn't is in there as well. Please stick with it so January lines up with last year.
>
> Oh, and noon Wednesday would be great so I can look it over before the meeting. And thank you for covering the phones on Friday, you saved us!
>
> Jeanette
>
> ---------- Forwarded message ----------  
> **From:** Raymond Gonzalez <rgonzalez@citrusbendmedical.com>  
> **To:** Jeanette Schultz <jschultz@citrusbendmedical.com>  
> **Date:** Friday, February 6, 2026, 4:32 PM  
> **Subject:** January numbers for Thursday
>
> Jeanette,
>
> Can I have January for the ops review on Thursday the 12th? The usual: on-time, fill rates, OTIF and turns, for the company and by branch. Homer will want on-time by delivery mode and the list of late ones so he can go through it with the route leads. Yasmin needs line fill and turns by product class.
>
> Targets stay the same for 2026. Anything short of target in red, like always.
>
> Thanks,  
> Raymond

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Inventory\_COGS\_thru\_Jan2026.xlsx](inputs/Inventory_COGS_thru_Jan2026.xlsx) · Excel workbook, 17 KB
- [KPI\_Definitions\_RevC.docx](inputs/KPI_Definitions_RevC.docx) · Word document, 38 KB
- [Ops\_KPI\_Workbook\_2025-12.xlsx](inputs/Ops_KPI_Workbook_2025-12.xlsx) · Excel workbook, 40 KB
- [deliveries\_1215-0204.csv](inputs/deliveries_1215-0204.csv) · CSV table, 334 KB
- [order\_lines\_1215-0131.csv](inputs/order_lines_1215-0131.csv) · CSV table, 935 KB
- [ship\_lines\_1215-0204.csv](inputs/ship_lines_1215-0204.csv) · CSV table, 408 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ops\_KPI\_Workbook\_2026-01.xlsx](output/Ops_KPI_Workbook_2026-01.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jeanette,
>
> The January workbook is ready. Every monthly tab has a Jan-26 column next to December, and Late Deliveries now shows January's list. The rates are still formulas off Counts, and the 2025 columns are unchanged.
>
> Only dollar fill made target. On-time, OTIF and turns are all lower than any month in 2025.
>
> | Company | Target | Dec | Jan |
> |---|---|---|---|
> | On-time | 95.0% | 95.0% | **92.9%** (short) |
> | Line fill | 96.0% | 96.1% | **95.6%** (short) |
> | Order fill | 90.0% | 89.2% | **88.1%** (short) |
> | Dollar fill | 96.0% | 96.6% | 96.1% |
> | OTIF | 86.0% | 85.6% | **82.4%** (short) |
> | Turns | 7.00 | 6.91 | **6.86** (short) |
>
> **What Raymond, Homer and Yasmin may ask about**
> - **Weather:** 26 of the 120 late shipments are coded weather, all promised January 26–27. Oscar's rules keep weather in, so I did. Without them, on-time would be 94.3%, still short.
> - **Laredo:** It is short on all six measures, with on-time at 83.7% (93.1% in December) and OTIF at 68.6%.
> - **Delivery mode:** Parcel fell from 96.3% to 87.3%, while route vans held at 96.2%. Only 37 of the 120 late shipments were on our vans, and 9 of those were on R32 in Laredo.
> - **Product class:** Gloves & PPE line fill fell from 95.4% to 92.8%, and DME from 95.0% to 91.6%.
> - **Close calls:** Red goes by the unrounded figure. McAllen order fill just misses at 89.9%, and Corpus Christi on-time just makes it at 95.03%.
>
> **Before it goes to Homer**
> - **No proof of delivery:** 444997-01 (Harlingen) and 445540-01 (Laredo) had none as of February 4. They count as late and show "open", with days late left blank.
> - **Nothing shipped:** Orders 444937 (Laredo) and 445133 (McAllen) had not shipped as of February 4. They count as fill and OTIF misses, but they aren't on the late list because there is no shipment to show.
> - **No reason code:** 17 late shipments have a blank exception code, as 16 did in December. I left them blank.
>
> **Checks:** I counted January two separate ways and the results matched. Using the same rules on late December gave the same late shipments as Oscar's list, wherever the new exports cover them. December turns also matched Mark's file. I couldn't test the fill rates against December, because the order export only starts December 15.
>
> The file is `output/Ops_KPI_Workbook_2026-01.xlsx`.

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

- **Nothing**. I recalculated every January count from the raw files under the written rules, and all matched. The 120 late deliveries match too, 2025 is untouched, rates are still formulas, and misses show in red.
- **Nothing** (counts). Recounting January from the raw files gave the same figures throughout, including all 120 late deliveries. Last year's columns are untouched, rates are still live formulas, and misses show in red. It can go to the meeting.
- **Nothing**. January was added on every monthly tab. Recounting from the raw exports under the written rules gave the same figures throughout. The 120 late deliveries match, the rates are still live formulas, and the 2025 columns are unchanged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The January column is correct on every monthly tab, with rates still running as formulas, 2025 untouched and shortfalls in red. The late list correctly shows all 120 shipments, including two still open. Nothing wrong was found; it is ready to use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every January count, dollar, turn and late shipment matches an independent rebuild from the raw exports under the written counting rules. | Every January count I recomputed from the raw exports matched exactly, including the 120 late shipments and the tricky fill-rate and OTIF exclusions. | Every January count I recomputed from the exports and accounting file matched, including tricky rules on cancellations, customer-caused exceptions and first releases. |
| What holds it back | It comes with no short note pointing out January's drops, such as Laredo and parcel on-time, or the two deliveries still open. | It comes with no note pointing out January's sharp drops, such as Laredo on-time and parcel, or the weather-related lates. | It comes with no note pointing out January's big moves, such as Laredo and parcel on-time dropping sharply, or the two open shipments. |
| Why this grade | The counting rules hold many traps that usually trip someone up. This workbook gets every January figure right, keeps the formulas and red flags working, leaves 2025 untouched, and is ready to forward. | The counting rules are full of traps that usually catch someone. This workbook gets them all right, leaves 2025 untouched, keeps live formulas and red flags, and can go straight to the meeting. | January is added on every monthly tab with live formulas and red flags working, 2025 is untouched, and all 120 late shipments are right. Most people would slip on at least one of the fiddly counting rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recounted January from the raw exports and every count, rate and late shipment matched. The written counting rules were followed, 2025 is untouched, red flags work, and the cover note explains the oddities.
- **Nothing** (counts). I recounted January from the raw exports using the company's written rules, and every figure matched, including all 120 late shipments. The 2025 columns are unchanged, the rates are still formulas, and misses show in red.
- **Nothing**. I recounted January from the raw exports and every figure matched. The 2025 columns are unchanged, rates are still formulas, red flags work, and the late list is complete. The message flags the points people will ask about.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The January workbook is right and ready to use: every figure matches a fresh count from the source files, the 2025 columns are untouched, rates remain formulas, and the late list is complete. The covering message is accurate and flags what managers will ask about.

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
| What it does best | Every January count matches an independent recount under the written rules, and the rates stay as live formulas off the Counts tab. | Every January count I rebuilt from the raw exports matched exactly, including all 120 late shipments, under the company's detailed counting rules. | Every January count follows the written counting rules exactly, and my own recount from the raw exports matched throughout. |
| What holds it back | The open and unshipped orders and the weather effect are explained only in the message, not in the workbook Raymond and Homer will open. | The open and never-shipped orders are explained only in the message, so someone opening the workbook alone would miss that context. | The open shipments, unshipped orders and weather effect are explained only in the message, not in the workbook itself. |
| Why this grade | The January figures and all 120 late shipments checked out exactly against tricky counting rules. Last year's columns are untouched, and the short cover note flags what managers will ask about. Most professionals would slip on at least one rule. | The numbers are right, last year's figures are untouched and the rates remain live formulas. The short cover note tells the manager what will be questioned and why. Most professionals would slip on at least one counting rule. | January is added correctly on every tab, formulas and red flags carry over, and 2025 is untouched. The message tells the manager what people will ask. Most professionals would slip on at least one counting rule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted January from the raw exports under Rev C: all 88 hard-coded Jan-26 cells on Counts match (shipments, lines, orders, dollars, OTIF, COGS, average inventory).
- Traced the Jan-26 formulas on Summary, By Branch, and By Mode & Class: each points to the correct Counts rows in column P, and the cached values agree.
- Compared every 2025 cell (formulas and values) and the targets with the December workbook: nothing changed.
- Checked red formatting: the conditional format ranges extend to Jan-26 on Summary and By Branch, and test the unrounded rates. The page images I viewed show the right cells in red.
- Late Deliveries: the 120 shipments are exactly the set I derived. Branch, mode, route, customer, dates, days late and exception code match on every row, the sort order holds, and the two with no POD show 'open'.
- Turns: trailing 12 months of GL 5010 over 13 month-end GL 1310 balances matches Mark's file for January by branch and class, and for December by branch.
- Message claims on weather (26 late, promised Jan 26-27, 94.3% without them), Laredo, R32, parcel, vans, product class, close calls, 17 blank codes and the two unshipped orders all hold.
- Reran the rules on late December: the late shipments match Oscar's list wherever the new exports cover it, as the message says.
- Export quality: no duplicate keys. The only January-promised shipments without an order record are 9 on-time -02 releases, which do not affect fill or OTIF.
- Viewed the page images for Summary, By Branch, By Mode & Class, the first page of Late Deliveries and the first page of Counts: all legible, nothing cut off.

Inspector 2:

- Rebuilt January shipments measured and on time from the delivery export using Rev C rules. Company is 1,564 / 1,684, and every branch and mode matches Counts.
- Rebuilt lines, orders and dollars ordered and filled from the order and ship lines. Company is 5,299 / 5,540 lines, 1,478 / 1,678 orders and \$1,185,684.06 / \$1,234,235.93. All branch and class cuts match.
- Rebuilt OTIF for type S orders, with customer-caused exceptions out and no-ship or no-POD counted as misses. Result is 1,266 / 1,537, and all branches match.
- Recomputed trailing 12-month GL 5010 COGS and the 13-point average of GL 1310 inventory by branch and class. All match, and company turns are 6.86.
- Compared the Late Deliveries tab with my own list. Same 120 shipments, with branch, mode, route, customer, dates, days late and exception codes all matching; the 2 open PODs are shown correctly.
- Compared every 2025 cell and formula on the monthly tabs with the December workbook. No differences.
- Checked the January rate formulas on Summary, By Branch and By Mode & Class. They all point to the right Counts rows in column P, and company totals are SUM formulas.
- Checked the red-for-short-of-target formatting. It extends over the Jan-26 column on Summary and By Branch, and it compares unrounded figures.
- Checked the claims in the message: weather 26 of 120, 94.3% on-time without weather, 37 late on vans with 9 on R32, 17 and 16 blank codes, two unshipped orders, and lowest-since-2025 statements. All hold.
- Re-ran late December from the new exports. It gives the same late shipments as Oscar's list wherever the exports cover them, as the message says.
- Looked at the page images I opened for Summary, By Branch, By Mode & Class, Late Deliveries and Counts. Nothing is cut off, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. On-time delivery 92.9% (1,564 of 1,684 shipments; target 95%, short): modes RTE/PCL/LTL/CRR promised in January, customer-caused exceptions CC/CR/CA removed, no POD counted late. Branches: McAllen incl. Edinburg 663/701 = 94.6%, Harlingen 347/370 = 93.8%, Laredo 210/251 = 83.7%, Corpus Christi 344/362 = 95.0% (meets target).
   - The work **agrees**
2. On-time by mode: route van 931/968 = 96.2%, parcel 324/371 = 87.3%, LTL 236/266 = 88.7%, courier 73/79 = 92.4%.
   - The work **agrees**
3. Line fill 95.6% (5,299 of 5,540 lines; target 96%, short): type S and W orders promised in January, no class 99, no CU/CE lines with nothing shipped, full quantity on release -01 shipped by the promised date. Branches: 2,296/2,382 = 96.4%, 1,219/1,279 = 95.3%, 741/789 = 93.9%, 1,043/1,090 = 95.7%. Classes 10 to 80: 1,115/1,202, 1,036/1,062, 904/947, 428/448, 495/507, 307/335, 441/452, 573/587.
   - The work **agrees**
4. Order fill 88.1% (1,478 of 1,678 orders; target 90%, short). Branches: 642/714 = 89.9%, 330/372 = 88.7%, 199/241 = 82.6%, 307/351 = 87.5%.
   - The work **agrees**
5. Dollar fill 96.1% (\$1,185,684.06 of \$1,234,235.93 at order price; target 96%, met). Branches 96.7%, 95.6%, 94.0%, 96.7%.
   - The work **agrees**
6. OTIF 82.4% (1,266 of 1,537 type S orders; target 86%, short): order filled and release -01 delivered by the order promised date, orders whose -01 has CC/CR/CA removed. Branches: 554/647 = 85.6%, 286/337 = 84.9%, 153/223 = 68.6%, 273/330 = 82.7%.
   - The work **agrees**
7. Inventory turns 6.86 and days on hand 53.2 (target 7.00 turns, short): Feb-25 to Jan-26 GL 5010 COGS \$11,174,696 / average of the 13 month-ends Jan-25 to Jan-26, \$1,628,940.54. Branches (3 decimals) 6.429, 7.650, 6.414, 7.485. Classes 10 to 80: 8.395, 6.066, 9.543, 5.261, 7.650, 3.547, 9.115, 6.790. The same method reproduces the published December 6.91.
   - The work **agrees**
8. Late Deliveries tab lists 120 January shipments: RTE 37, PCL 47, LTL 30, CRR 6. Two have no POD and show as open: 444997-01 and 445540-01.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
