# Plan uniform cuts and material needs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22043

> **O\*NET task:** Select material quantities or processing methods needed to achieve efficient production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a cutting plan for a restaurant uniform order and list the fabric and trims needed, on hand and to buy. |
|:---|:---|
| Employer (invented) | Murphy Avenue Sewing Co., Atlanta, GA |
| To hand over | Excel workbook with cut plan and materials list |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Fatima Alvarado, Fieldstone Hospitality Apparel  
> **To:** Justin Whitfield <jwhitfield@murphyavesewing.com>  
> **Cc:** Carlos Andrews <candrews@murphyavesewing.com>  
> **Date:** Tuesday, July 14, 2026, 9:12 AM  
> **Subject:** Tallow & Reed order, PO 26-1184: cut plan and what I need to buy
>
> Hey Justin,
>
> The Tallow & Reed uniforms are a go, 9 restaurants, shirts, pants and aprons. PO is attached. Carlos said you're the one who works out the cuts.
>
> Could you put together the cut plan for all six style/colors and tell me what fabric and trims it takes? Vernon counted the warehouse yesterday, so I'm hoping we've got a fair bit of it already. Whatever we're short on, I'll order Friday morning, so if I could have this by end of day Thursday that'd be great.
>
> One Excel workbook is perfect, with two tabs:
>
> - **Cut plan.** Every lay: which marker, how many plies, auto cutter or knife, pieces by size and yards. Then cut vs. ordered by size for each color. Carlos wants to hand this same tab to Svetlana for the cutting room, so keep it something they can work from.
> - **Materials.** Every fabric color and trim: what the job needs, what we have, and what I should buy in full rolls, cones, boxes or whatever it comes in.
>
> From me you've got the PO, Soo-ah's BOM for the three styles and Vernon's count. Carlos dropped in your marker list and cutting room standards so it's all in one folder. He says you already have enough markers on file from the last couple of runs to cover this one.
>
> No need for a write-up. If something's worth knowing, just stick a note on the tab.
>
> Thanks a bunch!
>
> Fatima

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FHA\_BOM\_4120\_5210\_7015\_revC.xlsx](inputs/FHA_BOM_4120_5210_7015_revC.xlsx) · Excel workbook, 9 KB
- [FHA\_PO\_26-1184.pdf](inputs/FHA_PO_26-1184.pdf) · PDF, 4 KB
- [FHA\_warehouse\_count\_0713.xlsx](inputs/FHA_warehouse_count_0713.xlsx) · Excel workbook, 9 KB
- [cutting\_room\_standards\_rev7.docx](inputs/cutting_room_standards_rev7.docx) · Word document, 37 KB
- [marker\_list\_4120\_5210\_7015.csv](inputs/marker_list_4120_5210_7015.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PO\_26-1184\_cut\_plan\_and\_materials.xlsx](output/PO_26-1184_cut_plan_and_materials.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Fatima,
>
> The cut plan and materials workbook is ready. The markers on file cover the whole order, so no new ones are needed. It comes to 16 lays and 2,306 pieces against 2,214 ordered, inside your overage limit on every size.
>
> **Fabric to order Friday**
>
> | Fabric | Buy |
> |---|---|
> | Ink Navy poplin | 3 rolls (100 yd), see the check below |
> | Black twill | 5 rolls (75 yd) |
> | Olive twill | 2 rolls (75 yd) |
> | Rust canvas | 2 rolls (60 yd) |
> | Oat poplin, Black canvas | none, you have enough |
>
> Most trims need a top-up too. The yellow lines on the Materials tab are the ones to order. Care labels for the apron are at zero.
>
> **Please check before you order**
> - **Ink Navy shade:** Vernon put one roll of lot K2231 on hold because its shade is off next to K2207. Three more rolls from that same lot (R-4408, R-4411 and R-4412) were counted as OK, and I used them. Could he lay them against K2207? If they're off too, buy 6 rolls instead of 3.
> - **Stock on hand:** I assumed everything counted OK is free for this job and that the thread cones are full. If any of it is promised elsewhere, you'll need to buy more.
>
> **Also worth knowing**
> - **Narrow rolls:** The Oat and Olive rolls measure about 57 in, but the BOM says 59 in minimum. That costs about 20 yd of Oat and 17 yd of Olive, and it's why Olive needs a second roll. You may want to raise it with the mill.
> - **Rust short end:** Please send the 9 yd piece (R-4442) with the other rolls. I didn't count it as stock, but it makes one full ply.
> - **Overs:** If every piece we cut ships, the extra 92 pieces would add at most \$838.25 at the CMT rates.
>
> Fabric and trims are due here August 3. The Cut plan tab prints on two pages for Svetlana: the lays on one, cut vs. ordered on the other.
>
> The file is output/PO_26-1184_cut_plan_and_materials.xlsx.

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

- **Nothing**. I recalculated the cutting plan and it matches the shop's own rules. Every size stays within the customer's limits, the buy quantities hold up, and the doubtful fabric rolls are clearly flagged.
- **Nothing** (counts). The cutting plan covers every size within the customer's limits and follows the shop's rules. The buying list matches the stock count and parts lists. Doubtful fabric rolls are clearly flagged, so ordering can go ahead.
- **Nothing**. The cutting plan follows the shop's rules, covers every size within the customer's limits and matches my independent recalculation. The buying list agrees with the stock count, and the doubtful fabric rolls are clearly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The cut plan meets every size limit and cutting room rule, using the quickest lays within 1% of minimum fabric. The buy list is correct for every fabric and trim, and it flags the doubtful dye lot and narrow rolls. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the cut plan the shop's own rules call for in every color checked, then carries it correctly into a ready-to-place buy list. | Every lay follows the shop's rules, balancing fabric against cutting time, and the buy list is correct down to full rolls and cones. | It gives a workable lay plan that follows the shop's rules for every color and feeds live totals into a clear buy list. |
| What holds it back | The notes and figures are dense and print small, and plan-comparison remarks add clutter to a sheet the cutting room must work from. | The Materials tab is dense, with small print and long notes that a buyer must read carefully before ordering. | Notes are dense and small in print, and the Rust canvas buy is tight, relying on a splice or a 9-yard short end. |
| Why this grade | My search for the best plan matched it in five of six colors; the sixth search didn't finish. It avoids the traps on held rolls, narrow fabric and outdated markers, and the buyer can order straight from it. | It avoids the traps most people would hit: narrow rolls, napped-fabric markers, rolls on hold and overage limits. Quantities hold up, the cutting room can work from it, and the buyer can order from it Friday. | Both requested tabs are ready to use. It avoids the traps in the files: narrow rolls, held rolls, outdated markers and overage limits. It also warns the buyer about a doubtful dye lot before she orders. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every size is covered within the customer's limit. An independent recalculation gave the same best cutting plan for all six colors. The buy quantities follow the stock count and shop rules, and the uncertain navy fabric is clearly flagged.
- **Nothing** (counts). The cutting plan follows the shop's rules, and an independent recalculation gave the same plan. Quantities meet the order limits, and stock and purchases match the supplied files. The doubtful navy fabric is clearly flagged with a fallback quantity.
- **Nothing**. The cutting plan follows the shop's rules and stays within the customer's limits on every size. Buy quantities match the stock count and parts list, and the uncertain Ink Navy rolls are clearly flagged with a fallback quantity.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The cut plan follows the cutting room's rules and stays within the customer's limits on every size. The fabric and trim quantities to buy are right, and the doubtful navy rolls are clearly flagged. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It gets the marker, width, ply and buy decisions right, and flags the doubtful navy dye lot with a clear fallback purchase. | All six colors get the best lay plan the shop's own rules allow, and correct full-roll and full-box purchase quantities follow from it. | Every lay follows the shop's own rules, and the buy list correctly turns the cut into full rolls, cones and boxes. |
| What holds it back | The Materials tab is dense and prints small, with most rows highlighted, so the order list takes some effort to pick out. | The Materials tab is dense with small print, and the Ink Navy purchase still depends on a shade check before Friday. | The tabs carry dense small notes, including planning comparisons the cutting room does not need. |
| Why this grade | The cutting room and the buyer can both use it as it stands. It avoids the traps in the files, keeps every size within limits, and catches practical problems many would miss, such as unusable roll ends. | I recalculated the cutting plans and none could be improved under the shop's rules. The purchase quantities are right, and it catches the doubtful navy rolls, narrow fabric and outdated patterns that many professionals would miss. | It avoids the traps in the files: narrow rolls, outdated markers, held fabric and tight overage limits. Quantities tie to live formulas, and it flags a suspect dye lot before money is spent. Fatima could order from it Friday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Solved every color independently as an integer program (marker list, 8-ply minimum, auto/knife ply limits, order+2% minimum, PO overage cap). The submitted plan is the fastest one within 1% of least fabric in all six colors.
- Least-fabric comparison notes (861.5 yd/280 min, 541.0/210, 289.6/104, 171.2/88, and no quicker plan for either pant color) all reproduced.
- Marker codes, lengths, size ratios, 57/59 in width choice and one-way N pant markers match the marker list, roll count and BOM.
- Spread yards, minutes, auto/knife choice lay by lay, ply limits and the 16 yd lay limit all checked out.
- Cut vs. ordered by size: order quantities match the PO, minimum and maximum limits are right, and every size is in range. Totals of 2,306 cut and 2,214 ordered are right.
- Fabric needs, usable stock (HOLD rolls and the short end excluded), shortages and full-roll buys all recalculated correctly.
- All 28 trim lines were checked for BOM quantity, allowance, warehouse count, put-up and buy quantity, including elastic by size and shared black thread. All are correct.
- Roll-by-roll ply check: Rust gives 36 whole plies as stated, and the 9 yd end makes one more. Ink Navy lay 1 fits the old rolls at exactly 41 plies.
- Message claims (6 rolls if K2231 is rejected, about 20 yd Oat and 17 yd Olive extra, 1 Olive roll at 59 in, \$838.25 maximum overs) all reproduced.
- Rendered pages: the Cut plan tab prints on two pages and Materials on one. They are legible, and the yellow highlights match the lines to buy.

Inspector 2:

- Solved all six colors independently with an optimizer (size windows, 8-ply minimum, auto/knife ply limits, width, one-way nap, least fabric then the 1% time rule): the submitted lays match the optimal plan in every color, for yards and minutes.
- Least-fabric comparison notes (861.5/280, 541.0/210, 289.6/104, 171.2/88, and 'nothing quicker' for Black and Olive pants): all reproduced.
- Marker names, lengths, size ratios and widths checked against the marker list, with TB-75 'N' markers used for the pants: all correct.
- Cut vs. ordered: PO quantities, +2% minimum and 5%-or-6 maximum checked for every size: all inside limits.
- Auto or knife choice and minutes for each of the 16 lays recalculated from the standards: correct.
- Fabric needs, HOLD and short-end exclusions, on-hand sums and rolls to buy (3 / 0 / 5 / 2 / 2 / 0): correct.
- All 28 trim lines checked for BOM quantity, allowance, on-hand count, put-up and buy quantity, including elastic by size and shared black thread: correct.
- Whole-ply packing of the actual rolls: every lay fits in the listed order, and Rust gives 36 whole plies exactly as noted, with the remedy stated.
- Message claims (6 rolls of Ink Navy if K2231 is rejected, 20 yd Oat and 17 yd Olive width cost, \$838.25 overs, 16 lays, 2,306 pieces): all reproduced.
- Rendered pages: Cut plan prints on two pages and Materials on one, with no clipping or overlap, and yellow lines match the buy lines.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Limits: each size is cut to at least order x 1.02 rounded up, and at most order + the greater of 5% or 6 pcs. Marker width is 59 in for 4120 INK, 5210 BLK and both aprons, 57 in for 4120 OAT and 5210 OLV (rolls measure 57.25 to 57.5). Pants use only the 1W TB-75 markers (N suffix). Other ply splits are fine if they meet every limit and come within about 1% of minimum yards.
   - The work **agrees**
2. 4120 INK: 4120-03-59 x 41 plies auto, 4120-06-59 x 8 plies auto, 4120-07-59 x 17 plies auto, 4120-09-59 x 24 plies auto. Cuts 25/90/147/147/99/50/25 (XS/S/M/L/XL/2XL/3XL) = 583 pcs; 862.8 spread yd incl. 4 in per ply, 241 min. True minimum is 861.5 yd. Four lays beat the five-lay minimum under the 1% rule.
   - The work **agrees**
3. 4120 OAT: 4120-03-57 x 25 plies auto, 4120-07-57 x 16 plies auto, 4120-09-57 x 11 plies auto. Cuts 16/50/86/86/66/32/16 (XS/S/M/L/XL/2XL/3XL) = 352 pcs; 542.3 spread yd incl. 4 in per ply, 171 min. True minimum is 541.0 yd. Three lays beat the four-lay minimum under the 1% rule.
   - The work **agrees**
4. 5210 BLK: 5210-01-59N x 13 plies auto, 5210-02-59N x 55 plies knife, 5210-06-59N x 18 plies auto, 5210-08-59N x 8 plies auto. Cuts 26/76/123/123/86/44/26 (XS/S/M/L/XL/2XL/3XL) = 504 pcs; 834.5 spread yd incl. 4 in per ply, 241 min. True minimum is 834.5 yd. The 55-ply lay is over the 30-ply auto limit, so one knife lay (50 min fixed) beats two auto lays (about 75 min).
   - The work **agrees**
5. 5210 OLV: 5210-01-57N x 8 plies auto, 5210-02-57N x 30 plies auto, 5210-06-57N x 13 plies auto. Cuts 13/38/68/68/51/26/13 (XS/S/M/L/XL/2XL/3XL) = 277 pcs; 476.6 spread yd incl. 4 in per ply, 157 min. True minimum is 476.6 yd. All lays fit the auto cutter.
   - The work **agrees**
6. 7015 RST: 7015-03-59 x 37 plies knife. Cuts 370 (OS) = 370 pcs; 289.8 spread yd incl. 4 in per ply, 70 min. True minimum is 289.6 yd. 7015 BLK: 7015-03-59 x 22 plies knife. Cuts 220 (OS) = 220 pcs; 172.3 spread yd incl. 4 in per ply, 58 min. True minimum is 171.2 yd. One knife lay is within 1% of the two-lay minimum and about 30 min quicker.
   - The work **agrees**
7. Fabric, need incl. allowance / usable on hand / buy: 4120 INK 881 / 633 yd / 3 rolls; 4120 OAT 554 / 581 yd / 0 rolls; 5210 BLK 856 / 522 yd / 5 rolls; 5210 OLV 489 / 407 yd / 2 rolls; 7015 RST 299 / 185 yd / 2 rolls; 7015 BLK 178 / 225 yd / 0 rolls. HOLD rolls R-4409 and R-4437 and the 9 yd short end R-4442 are left out. Rolls are 100 yd poplin, 75 yd twill, 60 yd canvas.
   - The work **agrees**
8. Trims on cut pieces plus allowance, need / on hand / put-ups to buy (thread in yd, 6,000 yd cones): BT-19-NVY 4204 / 1150 / 3; BT-19-BON 2538 / 3100 / 0; FS-210 156 / 78 / 1; PK-45 195 / 94 / 2; EL-200 713 / 245 / 5; DC-38 1207 / 310 / 7; EY-5 1609 / 2450 / 0; WB-100 1385 / 620 / 8; SL-100 1216 / 760 / 1; TH27-INK 82087 / 30000 / 9; TH27-OAT 49562 / 54000 / 0; TH40-BLK 106480 / 66000 / 7; TH40-OLV 50276 / 18000 / 6; TH40-RST 25234 / 12000 / 3; LB-FH 2353 / 1450 / 1; LS-XS 82 / 140 / 0; LS-S 260 / 185 / 1; LS-M 433 / 610 / 0; LS-L 433 / 390 / 1; LS-XL 309 / 205 / 1; LS-2XL 156 / 60 / 1; LS-3XL 82 / 115 / 0; LS-OS 602 / 480 / 1; LC-4120 954 / 1200 / 0; LC-5210 797 / 260 / 2; LC-7015 602 / 0 / 2; PB-12 1556 / 1150 / 1; PB-14 797 / 700 / 1. Black thread pools pants and black aprons, size labels pool shirts and pants, main labels pool all styles.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
