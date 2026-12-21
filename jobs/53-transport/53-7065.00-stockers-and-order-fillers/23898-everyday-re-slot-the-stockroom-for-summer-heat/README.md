# Re-slot the stockroom for summer heat

[All jobs](../../../README.md) › [Transport](../../README.md) › [Stockers and Order Fillers](../README.md) › everyday assignment for O\*NET task 23898

> **O\*NET task:** Determine proper storage methods, identification, and stock location, based on turnover, environmental factors, and physical capabilities of facilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Give every item in a small screen print supply stockroom a suitable storage home, then produce the locator list, the move sheet and shelf labels. |
|:---|:---|
| Employer (invented) | Encanto Screen Print Supply, Phoenix, AZ |
| To hand over | Excel workbook (locator and move sheet) and printable shelf labels (PDF) |
| Time a person needs from scratch | **15 hours** (three estimates: 15, 15, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Arthur Stone, Stockroom  
> **From:** Joan Boudreaux  
> **Cc:** Terrence Henderson, Sergio Price  
> **Date:** Monday, April 13, 2026  
> **Re:** Summer re-slot
>
> Arthur,
>
> The cool room is finished and the heat is coming. We lost emulsion and film on the open shelves last August. I want every item in the right home before May, so this quarter's re-slot covers the whole stockroom.
>
> Work from Saturday's count, the Q1 sales lines, last summer's temperature loggers and the supplier storage sheets. The rules are in Rev. 6. If something already sits in a good home, leave it alone. I don't want stock moved for the sake of it.
>
> The Halcyon water-base line lands Friday the 17th. It's new to us, so give each item a number and a home too. That pallet goes straight to its shelves Friday, so leave it off the move sheet.
>
> I need two files by end of day Thursday:
>
> 1. **An Excel workbook (.xlsx) with two sheets.**
>    - *Locator*: every item we stock, plus the Halcyon items. Show item number, description, Q1 lines, speed class, storage type, home and label marks. Sergio will use this at the counter to find things, so it has to sort and filter.
>    - *Move sheet*: what moves Saturday, in the order we do it. Terrence, Jerry Long and you will work from a printed copy after we close at 2.
> 2. **Shelf labels (.pdf)**, ready to print on our 5163 stock, for every item that moves and every Halcyon item.
>
> Everything's in the folder:
>
> - `item_list_2026-04-11.xlsx`
> - `new_items_PO2231.xlsx`
> - `pos_lines_2026_Q1.csv`
> - `location_master.xlsx`
> - `stockroom_layout.pdf`
> - `stockroom_rules_rev6.docx`
> - `supplier_storage_binder.pdf`
> - `temp_loggers_summer_2025.csv`
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [item\_list\_2026-04-11.xlsx](inputs/item_list_2026-04-11.xlsx) · Excel workbook, 13 KB
- [location\_master.xlsx](inputs/location_master.xlsx) · Excel workbook, 14 KB
- [new\_items\_PO2231.xlsx](inputs/new_items_PO2231.xlsx) · Excel workbook, 6 KB
- [pos\_lines\_2026\_Q1.csv](inputs/pos_lines_2026_Q1.csv) · CSV table, 199 KB
- [stockroom\_layout.pdf](inputs/stockroom_layout.pdf) · PDF, 4 KB
- [stockroom\_rules\_rev6.docx](inputs/stockroom_rules_rev6.docx) · Word document, 39 KB
- [supplier\_storage\_binder.pdf](inputs/supplier_storage_binder.pdf) · PDF, 15 KB
- [temp\_loggers\_summer\_2025.csv](inputs/temp_loggers_summer_2025.csv) · CSV table, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [reslot\_2026-04-18.xlsx](output/reslot_2026-04-18.xlsx) · Excel workbook, 19 KB
- [shelf\_labels\_5163.pdf](output/shelf_labels_5163.pdf) · PDF, 46 KB

shelf\_labels\_5163.pdf (the first 4 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="shelf_labels_5163.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="shelf_labels_5163.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="shelf_labels_5163.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="shelf_labels_5163.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Joan,
>
> The re-slot workbook and the shelf labels are ready. Of the 102 items we stock, 48 move Saturday and 54 stay where they are. An item moves only if its current spot breaks a Rev. 6 rule.
>
> **What's changing**
> - **Cool room:** 16 of our items go in: all emulsion, film, blockout, dye ink and the hot-melt powder. C-01 holds emulsions and other liquids, C-02 is Halcyon, C-03 is film and powders, and C-04 stays open.
> - **Hazard:** The emulsion remover concentrate quarts are in the flammables cabinet with the acetone. They're an oxidizer, so they come out before any aerosols go in. The three aerosols now on open shelves go into the cabinet, which comes to 40 of its 45 gallons at Max.
> - **Front shelves:** Fast sellers go to levels 2 and 3, including black gallons, scarlet and royal quarts, degreaser gallons and pellons. Sales under the old item numbers are counted in.
>
> **Before Friday**
> - **Labels:** Page 1 is the 10 Halcyon labels, so print it first. The other 48 follow in move-sheet order. Print at 100% or "Actual size", with a plain-paper test sheet first.
> - **Halcyon:** The new numbers run WB-2010 to WB-2080. Speed classes come from Sergio's estimates, since there are no Q1 sales. I shortened the descriptions to match our item list.
>
> **For Saturday**
> - **Trays:** We need all four containment trays. The records don't say where the two in use are, so the sheet uses the two under the pack bench and ends with a tray check.
> - **Stacker:** Terrence is needed for line 22 and lines 46 to 48.
> - **Quantities:** These are from the April 11 count, so some will be lower by Saturday.
>
> **Two things to watch**
> - **Cool room temperature:** The two-week test reached 74 F, and the emulsion limit is 75 F. That was in March, and there's no logger in there yet. I'd put one in before the heat comes.
> - **Labels on items that stay:** You asked for labels only on moves and Halcyon. Some items staying put also call for marks, such as CORROSIVE on the haze remover and HEAVY on the 5-gallon pails. The Locator lists them if you want to check those shelves.
>
> Files are in output/:
> - reslot_2026-04-18.xlsx
> - shelf_labels_5163.pdf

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

- **Nothing**. Every item has a home that fits the heat, hazard, weight, size and speed rules. Sales counts match the records, the 48 moves run in a workable order, and the labels cover every item needed.
- **Nothing** (counts). Sales counts, shelf fit, weight, heat and hazard rules all check out. The 48 moves run in a workable order, the item list sorts and filters, and all 58 labels match their shelves and fit the label sheets.
- **Nothing**. Every item has a home that fits and follows the safety and heat rules. Sales counts match the records, each move goes to a free spot, and the labels match and are ready to print.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work is ready to use. All 112 items have homes that meet the heat, hazard, weight, size and speed rules, the 48 moves run in a workable order, and all 58 labels match the locator. No mistakes were found.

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
| What it does best | Every item gets a home that fits the hazard, heat, weight, size and speed rules, and every move lands in an already empty slot. | Every item gets a rule-compliant home, and the 48 moves are ordered so each destination is clear, with hazards first. | Every item gets a home that fits the hazard, heat, weight and speed rules, and the moves are ordered so each slot is empty on arrival. |
| What holds it back | It gives Joan no short summary of why items moved or which judgment calls were made. | Move sheet print is small, and some choices, such as why borderline items moved, are not explained to Joan. | The printed sheets use fairly small type, and the reasons for each move are not spelled out for Joan. |
| Why this grade | I recounted the sales lines and replayed all 48 moves; everything matched and no destination was occupied. Hazard stock is separated, heat-sensitive stock goes to the cool room, and the labels fit the stock. Few stockroom people would be this clean. | Sales counts match the records, heat and hazard rules are followed, moves never collide, and labels are print-ready. Most stockroom people juggling this many rules would slip somewhere; this can be used Saturday as is. | It handles many overlapping rules without a mistake that matters, including chemical separation, summer heat and renumbered items. The crew can work straight down the sheet, and the labels are ready to print. Most experienced stockroom people would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Sales counts, quantities, starting places, shelf fit and move order all matched the source files when checked. Hazard, heat and weight rules are followed, the locator sorts and filters, and the labels are laid out ready to print.
- **Nothing** (counts). Sales counts, shelf fits, heat and hazard placements, and the order of moves all match the source files and house rules. The locator sorts and filters, and the move sheet and labels are ready to print.
- **Nothing**. Sales counts, shelf fit, weight limits and move order all checked out against the source files. Every move has a clear destination, the list filters, and the labels are complete and match the new homes.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work gives every item a home that meets the stockroom rules, moves only the 48 that must move, and lists them in an order that works. The labels match the workbook and are ready to print. Checking found nothing wrong.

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
| What it does best | Every item gets a rule-compliant home, and the 48 moves run in an order where each destination is already empty. | Every sales count, home and move checks out against the rules, and each destination is empty when the crew reaches it. | Every home follows the storage rules, and the move order works top to bottom with each destination already clear. |
| What holds it back | Some move lines need a closer look at equipment or handling, and the printed locator text is rather small. | The printed move sheet is slightly cramped, with some equipment text touching the notes column and a nearly empty third page. | The printed Locator is in small type, and some equipment text on the move sheet runs tight against the next column. |
| Why this grade | Sales counts match the records, the move order works with no blocked slots, hazards are separated, and labels are print-ready. Most experienced stockroom people would slip somewhere across so many interacting rules. | Checked against the source files, counts, homes, fit and move order were right. It catches the oxidizer stored with flammables, plans the trays, and gives print-ready labels. Most stockroom people would slip somewhere in this many interlocking rules. | Sales counts, heat limits, hazard separation and move order all checked out. The labels are ready to print, and the note flags real risks such as trays and cool-room temperature. Most stockroom people would slip somewhere in this many interlocking rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Q1 line counts recomputed from the POS file (SALE lines only, returns and freight out, five old item numbers merged): all 102 counts and speed classes match the Locator.
- Supplier maximums checked against hottest logger readings (A 93.4, B/F 103.6, L 96.8, P1 98.7, P2 107.2, P3 114.1 F): every home passes, and only stock that cannot take Zone A is in the cool room.
- Hazard rules: oxidizers are on level 1 in trays, in a different bay from the corrosives and outside the ruled-out bays. The cabinet holds only flammables and comes to 40 gal at Max.
- Fit, weight and shelf load at Max calculated for every item on A, B and C shelving, with cabinet and pallet items checked by hand: all fit, and the two-slot homes are needed.
- Stay-or-move decision checked for each item against Rev. 6: 48 moves and 54 stays are right.
- Move sheet simulated line by line: every destination is empty on arrival. From, to, description and quantity match the inputs, and the stacker is flagged on every line that needs it.
- Halcyon numbering, size codes, estimated classes, homes and marks checked against the setup sheet, Rev. 6 and the storage sheet: correct.
- All 58 labels compared with the Locator and item list for location, item number, description, unit, Max and marks: no mismatches, none missing and none extra.
- Label positions measured on the PDF pages: text falls inside the 5163 label grid, and the pages I viewed show no clipping or overlap.
- Workbook structure: the Locator is a filterable table with a frozen header. The Move sheet prints on three landscape pages with repeated headings and is readable.
- Claims in message.md (16 cool-room items, stacker lines, label page order, 74 F test reading, trays) checked against the files: true.

Inspector 2:

- Recounted Q1 order lines from the POS file (SALE only, no returns or freight, old numbers merged): all 102 counts and speed classes match the Locator.
- Took the peak reading per logger (A 93.4, B 103.6, L 96.8, P1 98.7, P2 107.2, P3 114.1 F) and compared it with supplier maximums: every assigned home is within its limit, and only stock that can't take Zone A goes to the cool room.
- Checked fit at Max for every home, including both-slot shelves, shared cabinet shelves and supplier stacking limits: all fit.
- Checked shelf and pallet loads at Max and the 15 lb and 35 lb level rules: no breaches.
- Checked hazard rules: the cabinet totals 40 of 45 gal at Max, oxidizers are out of the cabinet and out of B-01 to B-04 and P-01, oxidizers and corrosives are in separate bays on level 1, and four trays are needed.
- Checked speed placement: all fast shelf stock is on levels 2 and 3 unless held to level 1, slow stock is in B or on A levels 1, 4 or 5, and rack levels are correct.
- Simulated the 48 moves in order: every destination is empty when reached except the intended shared cabinet shelves. From, to, quantity and description all match the source files.
- Checked Halcyon numbering, size codes, classes from estimates, and marks (no DATED mark on the 24-month retarder): all correct.
- Compared all 58 labels with the Locator and item list for location, item, description, Max and marks: no differences, none missing and none extra.
- Measured the label layout against Avery 5163 (2 x 4 in, ten to a sheet): text stays inside each label and the location code is the largest type.
- Checked the workbook: the Locator is a filterable table with frozen headers, and the Move sheet prints legibly on three landscape pages with repeating headers.
- Checked the message's figures (48 move, 54 stay, 16 to the cool room, 40 gal, stacker lines 22 and 46 to 48): all agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Speed classes: of the 102 stocked items, 23 are Fast, 34 Medium, 45 Slow (2,568 Q1 sales lines in total). Counted as SALE lines in the POS file, leaving out 34 returns and 298 freight lines, and adding five old item numbers to the new ones. Adding them matters for PL-1040-Q (27 becomes 46), CH-4070-G (25 becomes 45) and EM-3020-Q (31 becomes 50), which are Fast. With Halcyon estimates: 26 Fast, 40 Medium, 46 Slow.
   - The work **agrees**
2. Summer peaks by zone from the logger file: A 93.4 F, B 103.6 F, L 96.8 F, P level 1 98.7 F, P level 2 107.2 F, P level 3 114.1 F. The cool room tested at 68 to 74 F.
   - The work **agrees**
3. Cool room (Zone C): exactly 26 items, because their supplier maximum is under 93.4 F. These are all 9 EM items, all 6 FM items, AD-5050-BG and all 10 Halcyon items. At Max they need 29 of the 40 slots; EM-3010-G, FM-7020-BX and WB-2010-G need two slots each. Fast ones go on levels 2 and 3; film and powders are not below liquids in the same bay.
   - The work **agrees**
4. Flammables cabinet: exactly 6 items: CH-4010-G, CH-4010-5, CH-4020-G, CH-4030-CS, AD-5010-CS, AD-5020-CS. At Max that is 12 + 10 + 4 + 4 + 8 + 2 = 40 gal against the 45 gal rating. CH-4040-Q (oxidizer) must come out of the cabinet to Zone A level 1 in a tray, as must CH-4040-G from B-01, in a bay without CH-4060-G.
   - The work **agrees**
5. Plastisol has a 95 F maximum, so none may stay in Zone B; all of it belongs in Zone A. Twelve Slow items live in Zone A on levels 1, 4 or 5 because B is too hot: PL-1070-G, 1080-G, 1100-Q, 1110-Q, 1130-Q, 1150-Q, 1170-Q, 1180-Q, 1200-G, AD-5030-Q, AD-5070-RL, SQ-6220-RL.
   - The work **agrees**
6. Halcyon item numbers in setup-sheet order: WB-2010-G, WB-2010-Q, WB-2020-G, WB-2020-Q, WB-2030-Q, WB-2040-Q, WB-2050-Q, WB-2060-G, WB-2070-LB, WB-2080-Q.
   - The work **agrees**
7. Moves: 48 items have a current home that breaks a rule and must move; the other 54 stay. A valid order exists with every destination empty on arrival and no staging. Exact slots may vary. Pallet rack moves: AD-5040-RL and SP-8110-CS down to level 1, SP-8120-BD and SP-8130-BD up to level 2 or 3. CH-4090-5 comes down from level 4 to level 1 in Zone B.
   - The work **agrees**
8. Labels: 58 in all (48 moved items plus 10 Halcyon items), which is 6 sheets of Avery 5163.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
