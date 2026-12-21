# Design a pierce and blank die

[All jobs](../../../README.md) › [Production](../../README.md) › [Tool and Die Makers](../README.md) › everyday assignment for O\*NET task 8504

> **O\*NET task:** Develop and design new tools and dies, using computer-aided design software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a two-station progressive die that punches a steel brace link from coil, and deliver the full build drawings with a stock list. |
|:---|:---|
| Employer (invented) | Rubidoux Hanger & Brace Company, Riverside, CA |
| To hand over | Die drawing set with stock list (DXF and PDF) |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **RUBIDOUX HANGER & BRACE COMPANY**  
> Riverside, California
>
> **MEMORANDUM**
>
> **To:** Floyd Hughes, Tool and Die Maker  
> **From:** Teresa Wright, Tooling Engineering Manager (t.wright@rubidouxhanger.com)  
> **Copies:** John Knight, Toolroom; Kevin Gonzalez, Press Department; Betty Carter, Tool Crib  
> **Date:** March 9, 2026  
> **Subject:** Design of die D-1187, pierce and blank, part RB-4412 Rev B
>
> Tool Request TR-26-031 has been approved. Please design the new two-station progressive pierce and blank die for the RB-4412 brace adapter link, to run on the coil line at Press 14.
>
> I require the complete drawing set, ready for the toolroom to build from:
>
> 1. Assembly, with stock list
> 2. Strip layout, with design data
> 3. Details of every part we will make or modify, including both shoes of the die set
>
> Please follow TS-100 Rev G throughout and use our C-size sheet. Wherever the crib has a suitable item, design around it. Mrs. Carter will pull and order directly from your stock list, so each line must carry its crib or order number and, for purchased punches, pilots and die buttons, the point, diameter or bore size.
>
> Please submit:
>
> - D-1187.dxf, all sheets in the one file, drawn full size
> - D-1187.pdf, a plot of the same sheets, one sheet per page
>
> Leave the Checked and Approved blocks open. Mr. Knight will check the set on Friday, March 13, and steel will be cut the following Monday.
>
> The following are attached:
>
> - Tool Request TR-26-031
> - Part print RB-4412 Rev B, with the flat pattern in DXF
> - TS-100 Rev G, Die Design Standard
> - Press 14 data sheet
> - Tool crib stock, counted March 6
> - C-size sheet in DXF
>
> Teresa Wright

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Press\_14\_data\_sheet.pdf](inputs/Press_14_data_sheet.pdf) · PDF, 4 KB
- [RB-4412\_flat\_revB.dxf](inputs/RB-4412_flat_revB.dxf) · CAD drawing (DXF), 20 KB
- [RB-4412\_revB.pdf](inputs/RB-4412_revB.pdf) · PDF, 139 KB
- [RHB\_C-size\_sheet.dxf](inputs/RHB_C-size_sheet.dxf) · CAD drawing (DXF), 35 KB
- [TS-100\_Die\_Design\_Standard\_RevG.docx](inputs/TS-100_Die_Design_Standard_RevG.docx) · Word document, 40 KB
- [Tool\_Request\_TR-26-031.pdf](inputs/Tool_Request_TR-26-031.pdf) · PDF, 3 KB
- [Tool\_crib\_stock\_2026-03-06.xlsx](inputs/Tool_crib_stock_2026-03-06.xlsx) · Excel workbook, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [D-1187.dxf](output/D-1187.dxf) · CAD drawing (DXF), 590 KB
- [D-1187.pdf](output/D-1187.pdf) · PDF, 3.1 MB

D-1187.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="D-1187.dxf, page 1" width="420"></a>

D-1187.pdf (the first 4 of 8 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="D-1187.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="D-1187.pdf, page 2" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="D-1187.pdf, page 3" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="D-1187.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Ms. Wright,
>
> The D-1187 drawing set is ready for Mr. Knight's check on Friday: eight sheets, as one DXF and a matching PDF. I found no deviations from TS-100 Rev G. Every stock list line was compared with the March 6 crib count, and nothing is short.
>
> | Sheet | Contents |
> |---|---|
> | 1 | Assembly and stock list |
> | 2 | Strip layout and design data |
> | 3 | Die block |
> | 4 | Blank punch, with order sizes for the purchased punches, pilots and buttons |
> | 5 | Stripper, stock guides, finger stop |
> | 6 | Punch retainer and backing plate |
> | 7, 8 | Lower shoe, upper shoe |
>
> **Main figures**
> - **Strip:** progression is 1.656 on coil C-3875-11, with 64.0% stock utilization.
> - **Load:** 31.0 tons, or 38.8 with the dull-edge allowance, against a limit of 45.
> - **Die set:** DS-0808, with a shut height of 7.69 and a pass line of 3.00.
> - **Center of pressure:** .032 left and .054 rear of the die area center; the limit is .125.
>
> **For Mr. Knight**
> - **Pierce punches:** I used 3.00 long punches with 1.25 points. The 2.75 punches meet the standard when new, but the body would reach the stripper after about .065 of grinding.
> - **Finger stop:** the .250 stop will not slide in a .250 guide, so it is ground to .187 and runs in a slot under the front guide. The crib list gives no slot size for FS-250, so I dimensioned the one we need. Please check it against the actual part.
> - **Button bores:** these assume button ODs of exactly 1.0000 and .7500. Measure the buttons before wiring the block.
>
> **For Mr. Gonzalez**
> - **Guide posts:** the longest post TS-100 allows is 7.00, so the posts leave the bushings on every stroke. This assumes the bushings are flush with the shoe. They re-enter before the pilots touch the strip, but only by about .13. If you want them engaged full time, that needs a deviation from paragraph 7.5.
> - **Clamping:** the lower shoe is 8.00 long, the same as the bolster opening, so it bears only in front of and behind the opening. Clamp at the corners.
> - **Centering:** center the 8 x 8 die area on the ram, not the whole shoe. Otherwise the blanks will not clear the bolster opening.
>
> **Drawing notes**
> - Sheet 1 is full size in the DXF but plots at half size, because the three views and the stock list do not fit a C sheet at full size.
> - Checked and Approved are open. Drawn reads F. Hughes, with the date left to fill in at signing.
>
> Files are in output/:
> - D-1187.dxf
> - D-1187.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The die fits the press, part and company standard, and its sizes, stock numbers and cutting profiles agree throughout. The stop pin still works set flush, and the note and missing date would not change what gets built.
- **Nothing** (the middle answer). The sizes, fits, loads and stock numbers I checked agree, so the toolroom can build from it. The stop pin still works if set flush, the grinding instructions are clear on three sheets, and the missing date changes nothing.
- **10 minutes**. The die design is complete, and the sizes, loads, fits and crib numbers I checked agree with the company standard. One pin lacks a depth the toolroom would have to work out. The other slips would not mislead anyone.
  - On sheet 5, state how deep to press the small pin that holds the starting stop, so it catches the stop securely, then replot that sheet. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. On sheet 5, add a note to press the pin about .11 inch below the stripper's top, so it passes nearly through the stop, then reissue both drawing files.
- **15 minutes** (counts). Work out the pin depth, about .11 inch below the stripper's top face, add it to the stripper detail and assembly notes, and reissue both drawing files.
- **15 minutes**. On sheet 5, add to the pin hole callout that the pin is pressed about .10 inch below the stripper's top face, clearing the die block, then replot the PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The pin that holds the starting finger stop is called out only as a press fit, with no depth given or shown. Set flush, it catches the stop by only about .06 inch. The drawing should state the depth, since the shop does not calculate. *(missing)*

Slips that would do no harm:

1. Sheet 4 says purchased punches and die buttons get no toolroom work except grinding at sharpening. Sheets 1, 3 and 6 require grinding them flush at assembly. The sheet 4 note should allow for that. *(wording)*
2. The Drawn / Date box on all eight sheets has the designer's name but no date. Only the Checked and Approved boxes were to be left open. *(missing)*

The verdict: A complete, carefully worked die drawing set: sizes, loads, hole positions and order numbers check out against the shop standard and crib list. It needs a stated depth for the finger stop pin, plus two small fixes: a conflicting grinding note and missing drawn dates.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Sizes, loads, stack heights and hole positions agree from sheet to sheet and follow the company standard, using the right crib stock throughout. | Complete eight-sheet set whose loads, clearances, hole charts, screw lengths and crib numbers agree with the company standard and with each other. | Cutting sizes, loads, die set choice, shut height and hole charts all agree with the shop standard and the crib stock across eight buildable sheets. |
| What holds it back | The finger stop pin has no stated depth, so the shop could set it flush and barely catch the stop. | The finger stop pin has no stated press depth, so set flush it barely catches the stop. | The finger stop pin has no stated press depth, so set flush it would barely catch the stop it is meant to hold. |
| Why this grade | The toolroom could build this die from the eight sheets. The figures I checked hold up and every stock line can be ordered. The missing pin depth is a one-line fix that Friday's check should catch. | The toolroom could order steel and build this die from these drawings. The sizes and fits that matter are right, and setup warnings are included. The missing pin depth is a one-line fix at Friday's check. | The toolroom could build nearly everything straight from these sheets, and the crib could order from the stock list. The missing pin depth is a one-line fix at Friday's check; most professionals' sets would carry more errors. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The drawings are complete, agree with each other and follow the company standard, so the toolroom can check and build from them. The guide post note misses one detail, but already warns that the posts disengage and offers a remedy.
- **Nothing** (the middle answer). The drawings are complete, agree with each other and follow the company standard, so the shop can order and build from them. The guide posts separating each stroke comes from that standard and was openly flagged.
- **Nothing**. The drawings are complete, agree with each other and follow the company standard, so the toolroom can check and build from them. The message already warns that the guide posts disengage every stroke; the missed detail changes no part.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Recheck the closing heights, then correct the message and sheet 1 setup note to warn that punches enter the stripper .125 inch before the posts engage, and replot.
- **25 minutes** (counts). Correct the message and the sheet 1 setup note to warn that punches enter the stripper .125 inch before the posts re-engage, then reissue both drawing files.
- **25 minutes**. Correct the message and the sheet 1 setup note to warn that punches enter the stripper .125 inch before the posts engage, recommend longer posts, and replot the PDF.

### Confirmed mistakes

Mistakes that matter:

1. The message says the guide posts re-engage before the pilots touch the strip, but misses an earlier contact. The punches enter the close-fitting stripper plate about .125 inch before the posts re-engage, so misalignment could chip them. The press department should have been warned. *(reasoning or advice)*

The verdict: A complete, consistent drawing set: sizes, loads, stock numbers and hole locations check out against the standard and the crib list. Its one real fault is failing to warn that the punches enter the stripper plate before the guide posts re-engage on each stroke.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | A complete eight-sheet set whose sizes, loads, clearances and crib numbers follow the standard, with hole charts the toolroom can build from directly. | A complete, buildable eight-sheet set whose sizes, heights, loads and crib numbers agree with each other and follow the company standard. | A complete, buildable eight-sheet set whose sizes, loads, hole charts and stock numbers follow the company standard and the crib list. |
| What holds it back | It says the posts re-engage in time for the pilots but misses that the punches enter the tight stripper about .125 inch earlier, unguided. | It misses that the punches enter the tight stripper before the guide posts re-engage, so the press department gets false comfort about alignment. | It warns that the guide posts disengage, but misses that the punches enter the tight stripper before the posts re-engage. |
| Why this grade | The drawings are complete, consistent and buildable, and the stock list can be ordered from. The guide post warning is incomplete, but the post length follows the company standard and the issue was raised before steel is cut. | The toolroom could check and build from these drawings as they stand, and the crib could order from the list. The guide post warning is incomplete, but the standard's post rule causes that risk and the message partly flags it. | The toolroom could check and build from this set, and the stock list can be ordered from directly. It catches several traps most would miss. The incomplete guide post warning is a real gap, but the checker can fix it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed blank perimeter (8.455), area, 64.0% / 58.1% utilization, loads (62,078 lb, 31.0 tons, 38.8 with dull-edge allowance) and coil use: all agree
- Recomputed center of pressure: 1.218 right of station 1 and .054 rear, so .032 left of die area center; agrees and is inside the .125 limit
- Checked webs, progression, strip width, punch, die, pilot and stripper sizes against TS-100 sections 2, 3 and 6: all correct
- Stacked heights: shut height 7.69, pass line 3.00, .060 entry, 1.065 retainer-to-stripper opening, .315 punch body clearance, and 7.19 after sharpening: all correct
- Checked pilot full diameter below punch (.163 and .256), pilot entry at .68 and post re-entry .13 earlier: correct
- Checked screw engagement, counterbore depths, dowel lengths and edge distances on every plate: meet TS-100 section 8
- Compared hole coordinates across die block, stripper, guides, retainer, backing plate and both shoes: they line up
- Measured DXF circles on the plate, guide and shoe details against the hole charts: positions and sizes match
- Checked WIRE layer: 22 closed polylines at finished size with correct tangency; template layers, units and C-size sheet kept; audit clean
- Checked DXF dimensions against their measured values: no false overrides
- Checked finger stop geometry: .850 past station 1, .058 clear on stroke 1, full blank with .102 to spare on stroke 2, tip travel +.160 / -.040: works
- Checked drops: at least .062 per side below each opening and all inside the 8 x 5 bolster opening
- Checked stock list numbers, quantities, sizes and lengths against the March 6 crib workbook: all available, order sizes within range
- Viewed all 8 PDF pages: readable, every item ballooned, views agree with the charts, Checked and Approved left open
- Checked the statements in the message against the drawings and inputs: supported

Inspector 2:

- Recomputed cut length, area, loads, utilization and center of pressure: 8.455, 62,078 lb, 31.0 / 38.8 tons, 64.0 / 58.1 %, 1.218 and .054 rear. All match sheet 2.
- Cutting sizes, clearance, button bores, pilot sizes and stripper openings against TS-100 sections 3 and 6: all correct.
- Height stack: pass line 3.00, shut height 7.69, 7.19 after grinding, retainer to stripper 1.065, pilot projection .163 / .256, punch body .315 above stripper. All correct.
- Transferred every hole from die block and retainer coordinates to the lower and upper shoe charts (post datum): all agree within rounding.
- Screw and dowel lengths, engagement, edge distances and counterbores: all meet 8.1 and 8.2 as stacked.
- Stock list against the crib workbook: numbers, sizes, ranges and quantities on hand all check.
- DXF: company layers kept, WIRE profiles closed and at finished size, dimension values match geometry, sheet 1 border inserted at 2x as stated.
- Finger stop travel, strip end positions on strokes 1 and 2, and clearance to the blank opening: correct.
- Slug and blank drops against the 8 x 5 bolster opening: clear with the die area centered on the ram.
- Post re-engagement compared with punch entry into the fixed stripper: the punches enter first. See the mistake reported.
- All eight page images viewed: legible, every item ballooned, Checked and Approved left open.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Strip: progression 1.656 (1.500 part width + .156 web, TS-100 2.1). Calculated strip width 3.500 + 2 x .188 = 3.876, so stocked coil C-3875-11 at 3.875 is used. Width between guides 3.895. Utilization about 64 % on blank outline (4.106 sq in / 6.417), or about 58 % net of the holes.
   - The work **agrees**
2. Clearance: 8 % of .120 = .0096, rounded to .0095 per side. Pierce punch points .565 and .409 (nominal plus half of +.006); die button bores .584 and .428. Pilots .562 and .406.
   - The work **agrees**
3. Blank die opening 1.495 x 3.495 overall (end radii .7475 and .4975 on 2.250 centers). Blank punch 1.476 x 3.476 overall (radii .738 and .488).
   - The work **agrees**
4. Cutting load: blank perimeter 8.455 + holes 1.766 and 1.275 = 11.496 in; x .120 x 45,000 psi = 62,080 lb, about 31.0 tons. With 25 % for dull edges 38.8 tons, under 45 tons (75 % of 60), so the pierce punches are not stepped. Stripping load about 6,200 lb.
   - The work **agrees**
5. Center of pressure: 1.218 from the pierce station toward the blank station, or .438 to the pierce side of the blank station; front to back about .054 from the strip centerline, toward the large end. The stations must be offset so this point is within .125 of the die set center (blank station about .44 right of center, pierce station about 1.22 left).
   - The work **agrees**
6. Shut height 7.44 = lower shoe 1.75 + die block 1.25 - entry .060 + punch 2.75 + backing plate .25 + upper shoe 1.50. Within the allowed 7.00 to 8.75 (press 6.50 to 9.00). Pass line 3.00 above the bolster, within the feed range 2.75 to 5.50.
   - The work **differs, and the work is right**: 7.69 follows from 3.00 punches, which is within limits before and after sharpening; pass line 3.00 matches.
7. Crib and order items: die set DS-0808 (6 x 6 block needs 8 L-R and 7 F-B); guide posts GP-100-650 (6.50 long, limit 6.94); punches 2.75 long with 1.00 points, PP-625-275-100 and PP-500-275-100 (2.75 leaves 1.065 between retainer and stripper, 2.50 leaves only .815; .935 of point is needed below the body); buttons DB-1000-125 and DB-750-125; pilots PL-325.
   - The work **differs, and the work is right**: 3.00 punches with 1.25 points keep bodies clear through .250 sharpening; 7.00 posts and 3.50 pilots follow.
8. Starting finger stop holds the strip lead edge .906 past the pierce station centerline (.750 before the blank station centerline), so stroke one pierces only and stroke two gives a full blank.
   - The work **differs, and the work is right**: Stop at .850 keeps strip .058 clear of the blank opening; stroke two still gives a full blank.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
