# Take off and order pump station block

[All jobs](../../../README.md) › [Construction](../../README.md) › [Brickmasons and Blockmasons](../README.md) › everyday assignment for O\*NET task 4774

> **O\*NET task:** Interpret blueprints and drawings to determine specifications and to calculate the materials required.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every block, bar, bag and accessory needed for a small pump station building from its drawings, and prepare the supplier order list. |
|:---|:---|
| Employer (invented) | Big Creek Utility Constructors, Inc., Cleveland, OH |
| To hand over | Excel workbook with takeoff, rebar cut list and order list |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Delgado, Masonry Superintendent, ddelgado@bigcreekutility.example  
> **To:** Samir Willis, Masonry Foreman, swillis@bigcreekutility.example  
> **Cc:** Gerald Huang, Purchasing  
> **Date:** Tuesday, July 14, 2026, 6:52 AM  
> **Subject:** Walworth Run control building, block takeoff and order list
>
> Samir,
>
> I need the full masonry takeoff for the Walworth Run control building. Block starts Monday, August 3. Gerald places the order with Duane Silva at Cuyahoga Block on Thursday, so I want it by noon Wednesday.
>
> Work from the Rev 1 set dated 7/8. Throw out any bid prints you still have.
>
> Give me one Excel workbook with three tabs:
>
> 1. **Takeoff.** Block by type and by wall: south, north, east, west, partition. Show the opening deductions. Then mortar, grout, joint reinforcing, glass block and every accessory, with the math shown. I check these by hand and I want to follow each number.
> 2. **Rebar cut list.** Mark, size, piece length, number of pieces, location, and how they come out of 20-foot stock.
> 3. **Order list.** Duane's part numbers and descriptions, net quantity, waste, yard stock used, and order quantity in the units he sells. Put ready-mix grout on its own line. Give Gerald total cubes and total block weight at the bottom so he can set the trucks.
>
> Use the factors on Form M-4, not your own. Count the specials. Do not give me square feet times 1.125 and a guess at the halves. We ran out of sash block on the last job and I will not have it twice.
>
> Leave out dowels, truss anchors, frames and sealant. Those are covered elsewhere.
>
> Formulas stay live in the sheet. It should print clean on 11x17.
>
> Attached: drawing set, spec section 04 20 00, Cuyahoga's unit list, Form M-4, and Friday's yard count.
>
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cuyahoga\_Block\_Unit\_List\_2026-07.xlsx](inputs/Cuyahoga_Block_Unit_List_2026-07.xlsx) · Excel workbook, 8 KB
- [Form\_M-4\_Masonry\_Takeoff\_Factors.docx](inputs/Form_M-4_Masonry_Takeoff_Factors.docx) · Word document, 37 KB
- [Spec\_04\_20\_00\_Unit\_Masonry.pdf](inputs/Spec_04_20_00_Unit_Masonry.pdf) · PDF, 38 KB
- [WRPS\_Control\_Bldg\_Masonry\_Set\_Rev1.pdf](inputs/WRPS_Control_Bldg_Masonry_Set_Rev1.pdf) · PDF, 54 KB
- [yard\_stock\_2026-07-10.csv](inputs/yard_stock_2026-07-10.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Walworth\_Run\_Control\_Bldg\_Masonry\_Takeoff.xlsx](output/Walworth_Run_Control_Bldg_Masonry_Takeoff.xlsx) · Excel workbook, 48 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The Walworth Run takeoff is done: one workbook with your three tabs, from the Rev 1 set, with Form M-4 factors. Formulas are live, and it lays out to six 11x17 sheets. I checked that layout in LibreOffice, not in Excel.
>
> **For Gerald**
> - **Block:** 17.7 cubes, about 19 pallets, 59,185 lb. That is 1,689 pieces. Duane needs to confirm how he mixes the specials on pallets.
> - **Everything from Cuyahoga:** 71,652 lb, including mortar, steel and glass, not counting pallets.
> - **Ready-mix grout:** 7.0 cy total, on its own line. At the 5'-4" maximum it takes at least three pours, so it is not one truck.
>
> **Specials.** I counted every unit on A-201 course by course. The total also ties to wall area less openings.
>
> | Sash | Net | Order |
> |---|---|---|
> | Smooth full (8SA-WR) | 20 | 21 |
> | Smooth half (8SH-WR) | 24 | 25 |
> | Split-face full (8SF-SA) | 16 | 17 |
> | Split-face half (8SF-SH) | 12 | 13 |
>
> **Watch these**
> - **Lead time:** split-face corners and both split-face sash are 10-day items. Ordered Thursday, ten working days is July 30, and corners and full sash go in the first course August 3. The order can't slip.
> - **Split-face sample:** the spec calls for a sample submittal. I have nothing showing it was approved, so please check before Gerald releases the order.
>
> **How I figured it**
> - **First course:** it is left out at OH-1, D-1 and D-2 because the slab runs through. Those deductions start at 99'-4".
> - **Joint reinforcing:** I stopped the row that lands right at a door or fan head. Leaving it in would not change the order.
> - **Asphalt emulsion:** Form M-4 has no factor, so I counted one gallon can.
> - **Yard stock:** only uncommitted material is used. The yard covers all the #4 bar, so none is ordered.
>
> **Your call**
> 1. **Do you want more than one spare of each sash?** The 3% on Form M-4 leaves exactly one. With a 10-day wait on the split-face sash, I'd add two or three of each, but I left your factor alone.
> 2. **Is a 10'-0" lower and 5'-0" upper piece all right for the exterior verticals?** The partition uppers are 4'-4". That takes 50 #5 bars, with 36 to buy. The catch is lifting block over about 4'-8" of bar after the first pour. Equal halves take 61, so buy 11 more if you want those.
>
> The file is `output/Walworth_Run_Control_Bldg_Masonry_Takeoff.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The block, steel and grout counts I checked match the drawings, and the order follows the company's factors and supplier's pack sizes. The one slip, slightly too much joint wire, leaves the order at four bundles.
- **Nothing** (counts). Block counts, special shapes, steel, grout and yard stock agree with the drawings and the company's factors. The one confirmed slip, joint wire counted twice at corners, still gives the same four bundles, so the order can go.
- **Nothing**. Block, steel, grout and accessory counts match the drawings and company factors, and the order quantities are right. The wire length is slightly overstated at the corners, but the order is four bundles either way.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The joint reinforcing (wire laid between courses) uses full outside lengths for all four walls, so each corner is counted twice. Net should be about 931 feet, not 955. The order is still four bundles either way. *(fact or figure)*

The verdict: A dependable takeoff: block is counted course by course, the math is live and traceable, and order quantities follow the company's factors and the supplier's pack sizes. The one slip, a slightly high joint reinforcing length, does not change what gets ordered.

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
| What it does best | Counts every special block course by course for each wall, then proves the count against wall area less openings. | Counts every special block course by course for each wall, then proves the totals against a separate wall-area check. | It counts every special block course by course, says where each goes, and proves the total against wall area less openings. |
| What holds it back | Joint reinforcing runs full outside wall lengths, counting corners twice, though the order stays at four bundles. | Wire reinforcing is measured on full outside wall lengths, double-counting corners, though the order stays at four bundles. | The takeoff pages are dense with small type, and joint reinforcing counts each corner twice, though the order does not change. |
| Why this grade | Every order quantity holds up, the special blocks are truly counted, and the math can be followed by hand. It also flags the ten-day items that could delay the start. The one slip changes nothing ordered. | Purchasing could order from this as it stands. Special blocks are truly counted, the company's factors are followed, yard stock is used correctly and long-lead items are flagged. The one slip changes nothing ordered. | Every block, bar and accessory is counted from the current drawings with live, checkable math. Yard stock and lead times are handled correctly, and the order can be placed as written. Most foremen would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The counts, bar lengths, waste factors, yard stock and order quantities agree with the drawings, the company's form and the supplier's list. The math is shown, and the choices left to the boss are clearly flagged.
- **Nothing** (counts). Counts, bar lengths, waste, yard stock and order quantities agree with the drawings, the company's factor form and the supplier's list. The sheets print cleanly, and open choices are flagged with workable defaults, so purchasing can order.
- **Nothing**. Block counts, bars, grout and accessories match the drawings and the company's own factors. Yard stock and pack sizes are handled correctly, and the supplier order can be placed from it. Open choices are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The takeoff can be ordered from as it stands. Block, specials, grout, steel and accessories all trace to the drawings and the company's factors, the order quantities are right, and the note flags the ten-day items. No real mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every special block is counted course by course for each wall, then proven against wall area less openings, with live formulas. | Every special block is counted course by course, then proved against wall area less openings, so the sash count can be trusted. | Every block is counted course by course by wall, with sash and other specials listed separately and cross-checked against wall area. |
| What holds it back | The 10-foot lower bars save steel but make masons lift block over tall bar, and that choice is left for Diana to settle. | The takeoff sheets are dense with small print, and only one spare of each sash is ordered, though the message flags that. | The Takeoff tab is dense with small type over four sheets, so checking it by hand takes patience. |
| Why this grade | The counts, factors, yard stock and pack sizes hold up, and each number can be followed by hand. It also flags the 10-day sash wait and thin spares, which most foremen's takeoffs would miss. | The order could be placed from this as it stands. Counts, rebar cuts, waste and yard stock follow her rules and can be checked by hand, and it warns about ten-day items. Few foremen would be this thorough. | The counts, company factors, yard stock and supplier units are right, and the math can be followed. It also warns about ten-day items and thin sash spares, which most foremen would not document this fully. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pulled every unit rectangle off A-201 by code and counted by course. Less corner laps, the drawn counts are 373 south, 444 north, 272 east, 255 west and 243 partition, all matching the takeoff.
- Worked out bond, jambs, corners, lintels and C.J. course by course. All 13 unit types agree by wall, including sash at 20 full and 24 half smooth, 16 full and 12 half split-face.
- Wall area less openings less corner laps comes to 1,494 block equivalents, which ties to the count.
- Opening sizes, sills, heads, the omitted first course at OH-1, D-1 and D-2, and lintel lengths all match A-101, S-101 and S-301.
- Mortar recalculated: 1,494 / 12 plus 10% is 137 bags. Glass block mortar is 2 bags after the one in the yard. Both match.
- Grout recalculated from the S-101 dots (45 full-height cells, 5 A, 2 B), sill courses, bond beams and lintels: 166.29 cf, 6.16 cy net, 7.0 cy to order. Matches.
- Ladder reinforcing rows and cuts checked by elevation: 955.33 lf, 100.56 pieces net, 4 bundles after yard stock. Leaving the head rows in does not change the order, as the message says.
- Accessories checked against details and notes: corners 36, gasket 5, positioners 97, ties 16, screen 120 lf, strips 10, anchors 4, panel reinforcing 2, corner bars 8. All correct.
- Rebar piece lengths, counts and stock cutting checked: 50 #5 and 5 #4, every cutting group fits in 20'-0", and the 61-bar figure for equal halves is right.
- Order list part numbers, pack sizes, weights, cube counts, lead times and waste match the unit list and Form M-4. Yard stock uses only uncommitted material.
- Totals recalculated: 1,689 pieces, 17.69 cubes, 59,185 lb of block, 71,652 lb from Cuyahoga. All match the message.
- Dates checked: ten working days from Thursday July 16 is July 30.
- Formulas are live with no reference errors. LibreOffice lays the workbook out on six 11x17 landscape sheets, and I found no cut-off or overlapping text on the page images.

Inspector 2:

- Pulled every block outline from the A-201 vectors and rebuilt each course: south 373, north 444, east 272, west 255, partition 243. All match the sheet after corner laps.
- Classified corners, jambs, halves, sash, half sash, U-lintels and bond beam by course: all 13 net counts match (1,587 units, 1,494 equivalents). The 72 sash units equal 2 joints x 2 sides x 18 courses.
- Opening deductions, including the course left out at OH-1, D-1 and D-2, and lintel lengths checked against A-101, S-101 and S-301: correct (202 block out, 64 U-lintels, 8 ML-2 bond beam).
- Vertical cells counted on S-101: 13 south, 13 north, 6 east, 7 west, 6 partition, plus 5 A and 2 B bars. All match.
- Grout recalculated with Form M-4 yields: 166.29 cf, 6.16 cy net, 6.77 with waste, 7.0 cy ordered. Correct.
- Joint reinforcing rows and opening cuts recalculated: 955.33 lf, 4 bundles after 16 yard pieces. Keeping the rows at the door and fan heads still gives 4 bundles, as the message says.
- Mortar, glass block, gasket, positioners, ties, grout-stop screen, expansion strips and corner bars recalculated: all correct.
- Rebar lengths and cutting groups checked: every piece is accounted for, no bar runs over 20 ft, 50 #5 and 5 #4. The 61-bar figure for equal halves also holds.
- Order list part numbers, pack sizes, weights, lead times and uncommitted yard stock checked against the supplier list and yard count: all match.
- Truck totals recalculated: 17.69 cubes, 1,689 pieces, 59,185 lb block, 71,652 lb from Cuyahoga. Correct.
- Dates checked: ten working days from Thursday 7/16 is 7/30, and block starts Monday 8/3. Correct.
- Rendered the workbook: three tabs, live formulas, 11x17 landscape, six pages. Nothing cut off or overlapping.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The three-tab takeoff is complete and internally consistent: wall counts, opening deductions, specials, rebar, grout and order quantities tie to the Rev 1 drawings, Form M-4 and the yard count. No correction is needed before Gerald orders.
- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the requested takeoff, cut list and supplier order, with live formulas and the key ordering assumptions explained.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CMU laid totals 1,494 full-block equivalents (halves and 8-inch U-lintels count as half): south 339, north 423, east 267, west 240.5, partition 224.5 with corners counted once (corner split between walls may vary). Check: exterior 76 x 19 = 1,444 less 174.5 openings = 1,269.5; partition 14 x 18 = 252 less 27.5 = 224.5. First course is omitted at OH-1, D-1 and D-2.
   - The work **agrees**
2. Net smooth units: 756 stretchers, 98 plain-end (44 corners, 54 jambs and partition ends), 62 halves, 20 sash, 24 half sash, 98 bond beam (76 exterior, 14 partition, 8 in ML-2), 64 U-lintels. Net split-face units: 359 stretchers, 28 corners, 26 plain-end jambs, 24 halves, 16 sash, 12 half sash. From coursing on A-201; small shifts between plain-end, half and stretcher are acceptable.
   - The work **agrees**
3. CMU order with Form M-4 waste: 810 smooth stretchers (9 full cubes), 390 split-face stretchers (26 layers of 15), specials at +3% rounded up: 101 PE, 64 HF, 21 SA, 25 SH, 101 BB, 66 UL, 29 SF-CR, 27 SF-PE, 25 SF-HF, 17 SF-SA, 13 SF-SH. About 17.7 cubes and 59,185 lb.
   - The work **agrees**
4. Type S mortar with WR: 1,494 / 12 = 124.5 bags, +10% = 137 bags. Glass block: 48 net, +5% = 51, order 9 cartons (54). Glass block mortar: 2.4 bags, +10%, rounds to 3, less 1 in yard, order 2.
   - The work **agrees**
5. Grout: 570.7 lf vertical and sill cells x 0.22, plus 42.7 lf U-lintel x 0.22, plus 130.7 lf bond beam x 0.24 = 166.3 cf = 6.16 cy; +10% = 6.77, order 7.0 cy ready-mix.
   - The work **agrees**
6. Rebar: 39 exterior and 6 partition full-height #5 verticals at 15'-0" and 14'-4" including lap; 5 A bars (3 at 3'-8", 2 at 2'-4") and 2 B bars at 7'-2". Verticals total 701 lf; with BB-1, BB-2 and ML-2 bars about 974 lf of #5. Efficient cutting gives about 50 stock bars (49 is the arithmetic minimum), less 14 in yard = about 36 to order. #4 lintel bars 80 lf net = 5 stock bars, covered by 6 in yard. 8 bent #5 corner bars.
   - The work **agrees**
7. Ladder joint reinforcing: 931.3 lf net after openings (798.7 exterior in 9 rows, 132.7 partition in 8 rows) / 9.5 = 98.0, +5% = 103 pieces, less 16 in yard = 87, order 4 bundles of 25. Prefab corners: 4 x 9 = 36.
   - The work **differs, and the work is right**: Uses full wall lengths, 955.3 lf; M-4 allows no prefab-corner deduction. The order is four bundles either way.
8. Accessories: 97 bar positioners less 35 in yard = 62, order 2 boxes; C.J. gasket 24 lf = 5 pieces (6 if not butted from drops); 16 mesh ties; grout-stop screen 120 lf +5% = 2 rolls less 1 in yard = 1; glass block panel anchors 4, panel reinforcing 2, expansion strips 10, asphalt emulsion 1 gal.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
