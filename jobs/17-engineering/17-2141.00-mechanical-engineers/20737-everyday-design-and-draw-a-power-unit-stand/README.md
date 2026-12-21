# Design and draw a power unit stand

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 20737

> **O\*NET task:** Assist drafters in developing the structural design of products, using drafting tools or computer-assisted drafting equipment or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size a welded steel stand that holds a hydraulic power unit over a sawmill conveyor, then produce the shop fabrication drawing and a short calculation sheet. |
|:---|:---|
| Employer (invented) | Rapid Run Machinery Co., Mifflinburg, PA |
| To hand over | D-size fabrication drawing (PDF and DXF) and PDF calculation sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Lewis <ilewis@rapidrunmachinery.com>  
> **To:** Vikram Burton <vburton@rapidrunmachinery.com>  
> **Date:** Tue, April 14, 2026, 11:52 AM  
> **Subject:** FW: 26-0417 HPU stand, need the structure before I can finish
>
> Vikram,
>
> Between meetings so this is quick. Jeremy is on the green chain drawings the rest of the week and this can't wait for him. Reggie wants to cut tube Monday. Please take it from here: work out the structure and finish the drawing yourself.
>
> Need by Thursday noon, ready for me to check and release:
>
> - Weldment drawing 26-0417-S02, Rev 0, one D sheet on our border, PDF and DXF. Views, details, weld symbols, BOM with cut lengths. Reggie's guys should be able to build from it without calling you.
> - Calc sheet for the job folder, PDF, couple of pages.
>
> Loads, limits and drawing rules are in ES-114. Stay with what's on Ruth's stock list, we're not buying anything for this. Leave CHECKED and APPROVED blank.
>
> Thanks  
> Ingrid
>
> ---
>
> **From:** Jeremy Little  
> **To:** Ingrid Lewis  
> **Date:** Tue, April 14, 2026, 9:17 AM  
> **Subject:** 26-0417 HPU stand, need the structure before I can finish
>
> Ingrid,
>
> The power unit stand for Sinking Valley is as far as I can take it. The layout has the conveyor envelope, walkway line, leg centers, HPU feet and top of pad. Dennis Kennedy at the mill and Danielle Garza at Standing Stone have both agreed to those so they shouldn't move.
>
> What I don't have is tube size, side bracing, base plates, mounting pads and welds.
>
> Attached:
>
> - 26-0417-L02_HPU-stand-layout (DXF, full scale, and PDF)
> - SSH-40-120_HPU-data-sheet.pdf
> - ES-114_Equipment-Support-Stands_RevD.pdf
> - Shop-stock-list_2026-03-30.xlsx
> - RRM_D-border.dxf (blank border, plot size)
>
> Jeremy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0417-L02\_HPU-stand-layout.dxf](inputs/26-0417-L02_HPU-stand-layout.dxf) · CAD drawing (DXF), 98 KB
- [26-0417-L02\_HPU-stand-layout.pdf](inputs/26-0417-L02_HPU-stand-layout.pdf) · PDF, 304 KB
- [ES-114\_Equipment-Support-Stands\_RevD.pdf](inputs/ES-114_Equipment-Support-Stands_RevD.pdf) · PDF, 45 KB
- [RRM\_D-border.dxf](inputs/RRM_D-border.dxf) · CAD drawing (DXF), 56 KB
- [SSH-40-120\_HPU-data-sheet.pdf](inputs/SSH-40-120_HPU-data-sheet.pdf) · PDF, 6 KB
- [Shop-stock-list\_2026-03-30.xlsx](inputs/Shop-stock-list_2026-03-30.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417-S02\_HPU-stand-calc.pdf](output/26-0417-S02_HPU-stand-calc.pdf) · PDF, 99 KB
- [26-0417-S02\_HPU-stand-weldment.dxf](output/26-0417-S02_HPU-stand-weldment.dxf) · CAD drawing (DXF), 261 KB
- [26-0417-S02\_HPU-stand-weldment.pdf](output/26-0417-S02_HPU-stand-weldment.pdf) · PDF, 811 KB

26-0417-S02\_HPU-stand-weldment.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417-S02_HPU-stand-weldment.dxf, page 1" width="420"></a>

26-0417-S02\_HPU-stand-calc.pdf (the first 1 of 3 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-0417-S02_HPU-stand-calc.pdf, page 1" width="300"></a>

26-0417-S02\_HPU-stand-weldment.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="26-0417-S02_HPU-stand-weldment.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ingrid,
>
> The stand drawing (26-0417-S02, Rev 0) and the calc sheet are ready for you to check. CHECKED and APPROVED are blank. Everything comes off Ruth's list, and the 3/30 count covers it.
>
> **Design**
> - **Legs and top frame:** 3 x 3 x 3/16 tube (TS-107). The two side braces and two lower rails are 2 x 2 x 3/16 tube (TS-102).
> - **What sets the size:** sway across the conveyor, 0.16 in. against 0.26 allowed. The next lighter tube we can use, 2-1/2 x 2-1/2 x 3/16, sways 0.29 and fails.
> - **Stress and uplift:** stress is low everywhere and no foot lifts.
> - **Weight:** 405 lb painted.
> - **Clearances:** 3.50 in. to the conveyor each side, 8.25 in. above it, and 3.50 in. inside the walkway line. Jeremy's leg centers, HPU feet and 78.00 top of pad are unchanged.
>
> **Please look at these when you check**
> 1. **Leg K factor:** I used K = 2.0 in both directions. The bracing stops 25 in. above the slab for clean-up, so I did not count that plane as braced full height under ES-114.
> 2. **Pad holes:** the tapped holes are held to ±.03, tighter than the ±.06 in the title block. The HPU feet have only 1/16 in. total clearance on the bolts. The shop order has Reggie weld the pads last, bolted to a template.
> 3. **HPU bolts:** I called 5/8 x 1-3/4. A 1-1/2 falls just short of full thread if a foot needs a 1/8 shim. The longer bolt needs a 3/4 run-out hole in the beam top wall, drilled before the pads go on. It is in the shop order.
> 4. **Anchors:** 1/2 x 5-1/2, because the 4-1/4 leaves no room for a low slab. The stock list gives no load rating, but the shear is only about 60 lb per anchor at worst, with no tension.
>
> **One question for Dennis Kennedy at the mill:** is the slab at least 5 in. thick? Nothing in the job file says, so I assumed it and put it in the drawing notes. It does not hold up cutting tube Monday, but we need the answer before anyone drills for anchors.
>
> DRAWN shows VB, dated 4/16/26; change the date if you release on another day. The DXF is set up like Jeremy's layout: main views are full size in model space, so plot it at 1:8.
>
> Vikram
>
> Files are in output/:
> - 26-0417-S02_HPU-stand-weldment.pdf
> - 26-0417-S02_HPU-stand-weldment.dxf
> - 26-0417-S02_HPU-stand-calc.pdf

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

- **Nothing**. Sizes, cut lengths, clearances and parts list agree with each other and with the company standard. A few welding symbols are untidily drawn, but size and instructions are clear, so the shop would build the same stand.
- **Nothing** (counts). The stand fits the agreed dimensions, uses stock steel and meets the company's strength and clearance limits. The shop can cut and weld from the drawing. A few weld symbols are drawn untidily, but their meaning is clear.
- **Nothing**. The stand fits the agreed layout, the sizes and strength checks hold together, and the shop can cut and weld from the sheet. The untidy weld symbols still give the right size and instructions, so nobody would build it differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Some weld symbols break the required AWS drawing standard. In Details B and E, "NOTE 2" sits above the line instead of in a tail, and several weld triangles overrun the line, circle or tail. Weld size and instructions remain readable. *(layout or craft)*

The verdict: The stand is correctly sized from shop stock, clears the conveyor and walkway, and its dimensions, cut lengths and weights add up, so the shop can build from it. The only fault found is untidy weld symbols that do not strictly follow the drawing standard.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the lightest stock tube that meets every company limit, and proves it with a frame model, a hand check and a table of rejected sizes. | It picks the lightest stock tube that meets every limit, proves it with a hand check, and carries that through to buildable cut lengths. | It picks the lightest stock tube that passes, proves it with a hand-checked model, and gives the shop a complete, buildable drawing. |
| What holds it back | Several weld symbols are drawn loosely against the AWS standard, with notes outside the tail and triangles overrunning the line. | Several weld symbols are drawn untidily and off the AWS standard, with notes outside the tail and triangles overrunning the line. | Several weld symbols are drawn untidily and break the required drawing standard, so the checker would probably mark them up. |
| Why this grade | The stand is sized correctly, fits the agreed clearances and uses only stocked material. The shop has the cut lengths, details and build order it needs. Only cosmetic weld-symbol slips remain, so the manager could check and release it. | The stand is correctly sized, fits around the conveyor, uses only stock material and can be built from one sheet. The calculations are short and checkable. Only minor weld symbol drafting needs tidying before release. | The stand is sized correctly to the company standard, uses only stock material, and can be cut and welded from one sheet. Calculations are short and cross-checked. Only small weld-symbol drafting slips remain, and they stay readable. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The dimensions, cut lengths, weights and strength checks agree with each other, the company standard and the stock list. The shop can build from the drawing. The open floor-thickness question is flagged and does not delay cutting.
- **Nothing** (counts). The drawing gives the shop every size, cut, weld and building step. Dimensions, weights and stock agree with the files, and the calculations follow the company standard. The unknown floor thickness is flagged and doesn't delay cutting.
- **Nothing**. The drawing's dimensions, cut lengths and parts agree with the layout, stock list and company standard, and the calculations support the chosen tube. The floor-thickness question is clearly flagged and does not hold up checking, release or cutting.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The stand is sized correctly, fits around the conveyor and walkway, and uses only stock material. The drawing's dimensions, cut lengths and weights add up, the calculations hold when rerun, and the unknown slab thickness is openly flagged. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Picks the lightest stock tube that meets every limit, proves it against each lighter size, and gives the shop a dimensionally consistent, buildable drawing. | Picks the correct lightest stock tube, proves it against every limit in the standard, and carries it through to consistent, buildable cut lengths and details. | Picks the lightest stock tube that passes, proves it against every lighter size, and gives the shop a buildable, dimensionally consistent drawing with a build sequence. |
| What holds it back | The sheet is crowded in places, with tight dimension text and small weld symbols that run into their tails or nearby lines. | The sheet is dense, with small weld symbols and flush-joint welds explained by note, so the shop must read carefully. | The sheet is tightly packed in places, with some crowded dimensions and small details that take a careful look to read. |
| Why this grade | The stand is sized correctly to the company standard, dimensions add up, and all parts are in stock. Shop sequence, bolt fit and the unknown slab thickness are handled with more care than most engineers would show. | The stand is sized correctly, the dimensions, brace cuts and weights add up, and the shop could build from the sheet. It also catches bolt length, hole tolerance and slab thickness issues many engineers would miss. | The stand is sized correctly to the company standard, the drawing dimensions add up, and the parts come from stock. It also catches practical bolt, hole and slab issues many engineers would miss. The shop could start cutting Monday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loads recalculated from the SSH data sheet and ES-114: 2,443 lb, 3,054 lb with drive factor, 875 and 652 lb per foot, 908 lb worst foot, 244 lb lateral. All match.
- Built an independent 3-D frame model. TS-107 sway across came to 0.155-0.158 in. (sheet 0.163), sway along 0.014, deflection 0.040 (sheet 0.039), leg moment 9,733 in-lb (sheet 9,737). Confirmed.
- Ran the lighter and alternate tubes in the same model. TS-104 sways 0.28 and fails, TS-105 sways 0.23 and passes but is heavier, TS-102 and TS-103 fail. The TS-107 choice is right under ES-114 5.1.
- Uplift, combination C: least leg load by statics is about 57 lb down, so no uplift. Matches.
- Checked leg Fa (about 8.0 ksi), KL/r 137, net section at the run-out hole (1.34 in3), plate bending (2.4 ksi), leg weld (12.8 ksi) and second-order effect (3%). All match.
- Elevation stack .75 + .50 + 73.00 + 3.00 + .75 = 78.00 in. Correct.
- Brace geometry: 45.00 in. run at 42 degrees gives 60.55 edge to edge, 62.35 tip to tip, and 30.50 to 71.02 elevations. Details C, D and F agree.
- Clearances against layout L02: 3.50 in. to conveyor each side, 8.25 above, 3.50 inside the walkway, lower rail 25.00 above slab. All meet ES-114.
- Bill of material: stock numbers, weights each, 400 lb steel total, tube footage and cut nesting against the 3/30 stock list. All correct.
- Bolt engagement, anchor length, washer-to-weld gap and hole edge distance recalculated. All correct.
- DXF: R2010, required layers present, all measured dimensions agree with the displayed text, and drawing text is at least 1/8 in. plotted with bill text at 0.10 in.
- Drawing PDF viewed at high zoom and calc sheet page images viewed: required views, details, weld symbols, phantom clearance view and notes are present and readable. CHECKED and APPROVED are blank.

Inspector 2:

- Loads: 2,443 x 1.25 = 3,054 lb. Feet 875 and 652 lb, worst 908 with the CG offset. Lateral 244 lb, couples 197 and 107 lb. All match ES-114 and the HPU data sheet.
- Built my own 3-D frame model with pinned feet and TS-107: sway across 0.155 in. against 0.163 stated, along 0.014, leg moment about 9,800 in-lb, worst base shear 119 lb. Agrees.
- Same model with TS-104: 0.276 in. against 0.290 stated and 0.260 allowed, so it fails. TS-105 passes but is heavier. The size choice is right.
- Uplift, combination C: least leg load by hand is 57 lb down, so no uplift. Matches.
- AISC Fa values, KL/r, net section at the 3/4 hole, weld throat stress (12.8 ksi), plate bending and the hand sway formula (0.188 in.) all recompute.
- Height stack .75 + .50 + 73.00 + 3.00 + .75 = 78.00. Checks.
- Brace geometry: 45.00 at 42 degrees gives a 40.52 rise (30.50 to 71.02), 60.55 edge length and 62.35 tip to tip. Both cuts are parallel. Checks.
- Clearances: 3.50 to conveyor, 8.25 above it, 3.50 inside the walkway line, lower rail 25.00 above slab. All meet ES-114 and the layout.
- BOM: cut lengths, unit weights, 400 lb steel and 405 lb painted, stock numbers, on-hand quantities and nesting in 24 ft lengths all check against the stock list.
- Bolt engagement (.75, or .624 for the 1-1/2 bolt with a shim), anchor stack-up, hole edge distance 1.35 and washer clearance .27 all recompute.
- DXF: R2010, required layers present, main views full size. Every dimension's shown value equals its measured geometry times the view scale. The audit found no errors.
- Viewed the whole drawing sheet at high zoom and all calc pages: orientation, third angle, weld symbols, item balloons, details A to F, clearance view and notes are present, legible and consistent. CHECKED and APPROVED are blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design loads: operating weight 2,443 lb. CG is 20.5 in from the motor-end holes on a 48 in pattern, so the motor end carries 2,443 x 27.5/48 = 1,400 lb and the other end 1,043 lb. With the 1.25 factor that is about 875 lb per motor-end foot and 652 lb per other foot. Lateral is 10% = 244 lb at 78 + 21 = 99 in above slab. Service load 300 lb at any one point.
   - The work **agrees**
2. Legs and top frame: 3 x 3 x 3/16 square tube (TS-107, 6.87 lb/ft) is the lightest stock size that meets ES-114. Sway across the conveyor governs: limit 78/300 = 0.26 in. With pinned feet, 3x3x3/16 sways about 0.16 to 0.21 in depending on how load is shared and the height used. 2-1/2 x 2-1/2 x 3/16 gives about 0.28 to 0.38 in and fails. 2-1/2 x 2-1/2 x 1/4 is heavier (7.11 lb/ft). 3 x 3 x 1/8 is barred by the 3/16 minimum wall.
   - The work **agrees**
3. Top beam over the conveyor (motor end, simple span 54 in, feet 14 in from each leg center, 300 lb at midspan): moment about 16,500 lb-in including self weight; bending about 10 ksi in 3x3x3/16 against 0.60 x 46 = 27.6 ksi; deflection about 0.07 in against L/360 = 0.15 in. A somewhat lower moment is also right if frame action at the legs is counted.
   - The work **agrees**
4. Leg slenderness with K = 2.0: 2 x 78/1.14 = 137 (131 on 74.5 in), under 200. Worst leg axial about 1.5 kip, fa about 0.8 ksi against about 8 to 9 ksi allowable; lateral bending about 3.2 ksi; interaction well under 1.0.
   - The work **agrees**
5. Uplift: none. Lateral across the stand gives at most 244 x 0.573 x 99/54 = 257 lb per motor-end leg against 0.6 x 1,400/2 = 420 lb; along the stand 244 x 99/48/2 = 252 lb per leg against 0.6 x 1,043/2 = 313 lb at the light end. Two 1/2 in wedge anchors per plate (minimum) are enough; anchor holes are 5/8 in.
   - The work **agrees**
6. Geometry that must hold on the drawing: legs 54.00 x 48.00 in on centers; four mounting holes 26.00 x 48.00 in; top of pad 78.00 in above slab including 3/4 in grout space; underside of top frame at or above 72 in; nothing (base plates included) within 24.00 in of the conveyor centerline below 72 in, or past 33.00 in on the east side; no member across the conveyor below the top frame; bracing at least 24 in clear above slab. A base plate on a leg centerline 27.00 in out can project only 3.00 in toward the conveyor, so plates are 6 in wide or offset outward.
   - The work **agrees**
7. Height stack must close. With 3/4 in grout, 1/2 in base plate, 3 in top tube running over the legs and a 3/4 in pad, leg cut length is 78 - 0.75 - 3 - 0.5 - 0.75 = 73.00 in. With legs running full height to the top of the tube it is 76.00 in. Other pad or plate thicknesses change it one for one.
   - The work **agrees**
8. BOM weight must add up. A typical design (four 73 in legs, two 57 in cross beams, two 45 in side beams, 2x2x3/16 rail and one diagonal each side, 8x8x1/2 bases, 4x4x3/4 pads) comes to about 285 lb of 3x3 tube and about 415 lb in all. Mounting bolts are 5/8-11 in pads at least 5/8 in thick if tapped; 5/8 x 1-1/2 bolts give about 3/4 in engagement through the 1/2 in foot and washers.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
