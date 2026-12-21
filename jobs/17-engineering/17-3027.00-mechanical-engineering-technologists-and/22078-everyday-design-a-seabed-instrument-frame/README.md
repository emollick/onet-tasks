# Design a seabed instrument frame

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22078

> **O\*NET task:** Design specialized or customized equipment, machines, or structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a three-footed aluminum frame to hold four water-monitoring instruments on the Chesapeake Bay floor, with a general arrangement drawing and supporting calculations. |
|:---|:---|
| Employer (invented) | Patapsco Estuarine Research Institute, Baltimore, MD |
| To hand over | General arrangement drawing (PDF and DXF) and Excel design calculations |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 30) |
| Left for a person after the AI | **1 hour 35 minutes**, so 94.3% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 35 minutes, 1 hour 50 minutes) |
| Judges from other companies say | Muse Ember: 2 hours 10 minutes; Kimi K3.1 Pro: 2 hours 25 minutes; GPT-6.1 Terra: 3 hours 25 minutes |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 46 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Nguyen, Marine Engineering Group Lead  
> **To:** Dakota Franklin  
> **Cc:** Kavita Williamson; Caleb Vandenberg  
> **Date:** Monday, March 9, 2026, 8:12 AM  
> **Subject:** Bottom frame BF-4: design for Thursday's review
>
> Dakota,
>
> I need you to design the new instrument frame for Station CB-7. It has to hold Kavita's four instruments on the bottom from April 21 to mid-October. The layout of the frame is yours to decide, provided it meets every line of DB-2604. Kavita and I review it Thursday at 10:00, and Caleb starts on it once I have signed.
>
> Hand over two things:
>
> 1. **General arrangement drawing BF-2604**, on our border, as PDF and DXF. Use as many sheets as it needs. Show a plan and elevations to scale with all four instruments in place, how each one is held, member sizes, weld sizes, the ADCP clear zone, the lift eyes, and a ballooned parts list. Dimension everything DB-2604 puts a limit on. Caleb will work up the part details himself, so leave those out.
>
> 2. **Design calculations**, one Excel workbook with live formulas: parts list with weight in air and in water, center of gravity, load cases A to F, and a table that takes the DB-2604 requirements one by one with the value you got, the limit, and where it is shown.
>
> The weights in the workbook and on the drawing must agree. I will check.
>
> Build it from what is on Caleb's stock list, and look at the Reserved column before you count on anything. Work all six of Leilani's points into the design. If you assume something, write it next to the number it affects. If a requirement comes out close to its limit, leave it close and say so; don't round it into looking better.
>
> Leave the Checked and Approved boxes blank. Those are mine.
>
> Charlotte
>
> Attached: DB-2604_RevA_design_basis.docx, instrument_data_sheets.pdf, VO-12_RevC_davit_and_gate.pdf, shop_stock_2026-03-05.xlsx, BF-3_recovery_notes_Graham.eml, PERI_B_border.dxf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BF-3\_recovery\_notes\_Graham.eml](inputs/BF-3_recovery_notes_Graham.eml) · email, 2 KB
- [DB-2604\_RevA\_design\_basis.docx](inputs/DB-2604_RevA_design_basis.docx) · Word document, 40 KB
- [PERI\_B\_border.dxf](inputs/PERI_B_border.dxf) · CAD drawing (DXF), 46 KB
- [VO-12\_RevC\_davit\_and\_gate.pdf](inputs/VO-12_RevC_davit_and_gate.pdf) · PDF, 4 KB
- [instrument\_data\_sheets.pdf](inputs/instrument_data_sheets.pdf) · PDF, 9 KB
- [shop\_stock\_2026-03-05.xlsx](inputs/shop_stock_2026-03-05.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BF-2604\_design\_calculations.xlsx](output/BF-2604_design_calculations.xlsx) · Excel workbook, 175 KB
- [BF-2604\_RevA.dxf](output/BF-2604_RevA.dxf) · CAD drawing (DXF), 1.1 MB
- [BF-2604\_RevA.pdf](output/BF-2604_RevA.pdf) · PDF, 2.0 MB

BF-2604\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BF-2604_RevA.dxf, page 1" width="420"></a>

BF-2604\_RevA.pdf (the first 4 of 5 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="BF-2604_RevA.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="BF-2604_RevA.pdf, page 2" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="BF-2604_RevA.pdf, page 3" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="BF-2604_RevA.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The BF-4 arrangement drawing (five sheets) and the calculation workbook are ready for Thursday. The design meets every DB-2604 requirement, but two load cases are close to their limits. Every piece comes from Caleb's unreserved stock, with nothing to buy.
>
> **Frame:** three 16 in feet on a 26 in radius, 1-1/2 sch 40 legs, 1-1/4 and 1 in rails, and nine lead bricks. It weighs 414.47 lb in air and 304.65 lb in water. I compared all 49 parts-list lines on the drawing with the workbook, and they agree.
>
> | Case | Result | Limit |
> |---|---|---|
> | **A, hoisted load at 6 ft** | **481.2 lb** | **500 max** |
> | **B, sliding** | **1.53** | **1.5 min** |
> | C, tipping in current | 4.89 | 2.0 min |
> | D, snagged line | 2.13 | 1.5 min |
> | E, bearing | 76.0 lb/ft² | 85 max |
> | F, lift eye / leg | 2.35 / 2.13 | 2.0 min |
> | F, eye weld | 2,614 psi | 5,000 max |
> | CG offset in air | 0.71 in | 1.0 max |
>
> **What is close**
> - **A and B pull against each other.** Case A has 18.8 lb to spare. Case B has only 5.4 lb of submerged weight to spare, so no brick can come off.
> - **Weigh the finished frame without its bridle.** Over 433 lb, it no longer fits the davit rating. This is note 10 on sheet 1.
> - **The ADCP face is at 24.5 in, against a 24 in minimum.** I kept it low on purpose to help the snag case. It is still 24.25 in at the bottom of tolerance.
>
> **Leilani's six points** are all in, and the Requirements sheet shows where each one is.
>
> **Please confirm**
> 1. Caleb: do 60 in bridle legs suit his splice? I assumed two full buries of 72 rope diameters in each leg.
> 2. Caleb: is the inside length of the 3/8 shackle 1-7/16 in, and are the anode holes at least 2-3/4 in apart? The stock list gives neither, so measure before drilling.
> 3. Caleb: is ER5356 filler on hand? It isn't on the stock list, and I treated it as a shop consumable.
> 4. Kavita: is each instrument's CG at mid-length? The data sheets don't say. If the battery's is 1 in off, the frame CG moves 0.13 in.
>
> I also allowed 1 lb for weld metal, 25 in² of drag area for straps and fasteners, and a 0.4 in ADCP cable diameter. These feed Cases A and B, and each is noted beside its number in the workbook.
>
> Checked and Approved are blank. I dated the drawing 9 March 2026; change that if you want the review date.
>
> Dakota
>
> Files are in /work/output:
> - BF-2604_RevA.pdf
> - BF-2604_RevA.dxf
> - BF-2604_design_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 35 minutes | 3 | 2 |
| Without it | 2 hours 25 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **87 minutes**. The layout, weights and load calculations are sound and meet the limits. But two instrument mountings cannot be assembled as drawn, and one steel part touches aluminum, so the drawing needs correcting before it is signed for building.
  - Move the upper strap bolt or reshape the bracket at both CTD sensor clamps so the bolt clears the pipe, then update the views, drawing files and weights. (45 minutes)
  - Show the nut that fixes each battery bolt to its bar, and change the strap foot or add a spacer so the strap still grips the battery. (20 minutes)
  - Add a pad or sleeve where the stowed stainless lifting link rests against the aluminum rail, and list it in the parts and requirements tables. (12 minutes)
  - Redraw or clearly label the side view of the foot so the two-brick stack appears on the same side as in the view above it. (10 minutes)
- **2 hours 25 minutes** (counts). The design is sound and its calculations meet every limit. But two clamps cannot be bolted together as drawn, the battery fixing is unresolved, and one steel part would rest on bare aluminum for months.
  - Redesign both brackets holding the water-quality instrument so the upper bolts clear the frame pipe, then update the drawings, weights and balance figures. (80 minutes)
  - Rework the battery strap fixing so the nut holding each bolt has room under the strap, and show it on the battery detail. (35 minutes)
  - Show the foot's two-brick stack on the same side in both views, or clearly label the lower view as seen from outside. (15 minutes)
  - Add a pad or sleeve between the stowed steel lifting link and the aluminum rail, in the notes, parts list and requirements table. (15 minutes)
- **2 hours 35 minutes**. The overall design meets its limits and is thoroughly documented. But the workshop could not assemble the CTD clamps as drawn, the battery fixing is incomplete, and one steel part would corrode the aluminum during months underwater.
  - Redesign both CTD sensor clamps so the upper bolt clears the pipe, then update the drawings, parts list, weights and calculations to match. (1 hour 30 minutes)
  - Show the missing nut that fixes each battery strap bolt, and reshape the strap foot or bar so the strap still holds the battery tightly. (35 minutes)
  - Add a plastic sleeve or pad where the steel lifting link is tied against the aluminum rail, and put it in the notes and parts list. (15 minutes)
  - Redraw or label the side view of the foot so the two-brick stack appears on the same side as in the view above it. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. At both CTD clamps the upper strap bolt cannot be fitted: its head is drawn inside the wall of the upper rail pipe that the bracket is welded to. The bracket or bolt position must change so the bolt clears the pipe. *(does not work)*
2. The battery detail leaves out the nut that is meant to fix each bolt to the bar as a stud. The strap foot is drawn flat where that nut must sit, so adding it would lift the strap off the battery. *(does not work)*
3. The stainless lifting link is stowed for months lashed directly against the bare aluminum upper rail. The design basis requires stainless to be isolated from aluminum, yet the requirements table claims "all joints" are isolated. A pad or sleeve is needed. *(missing)*
4. In the foot and ballast detail, the plan shows the two-brick stack on the left but the elevation below shows it on the right. The elevation is an unlabelled view from outside, which breaks third-angle layout and could put ballast on the wrong side. *(layout or craft)*

Slips that would do no harm:

1. The sheet 2 note says the stowed rope lies under the upper rails with its top 19.8 in. high, 4.7 below the ADCP face. The rail underside is at 19.47, so the top is about 19.5, or 5.0 below. *(fact or figure)*
2. The requirements table says the CTD is the instrument closest to the edge of the foot outline, at 3.45 in. That figure belongs to the battery; the CTD has 7.25 in. The requirement is still met. *(wording)*

The verdict: The calculations are thorough, use available stock, match the drawing weights and openly flag tight margins. The drawing is not ready to build from: the CTD clamp bolts hit a pipe, the battery studs lack their fixing nut, and the stowed steel link touches bare aluminum.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It fits the narrow weight window between davit rating and sliding, with live calculations that match the drawing and flag the close results. | The live workbook checks every requirement and load case, its weights match the drawing, and close results are openly flagged as close. | It answers every design-basis line with live calculations, matching weights on drawing and workbook, and openly flags the results that sit close to limits. |
| What holds it back | Some mounting details do not work as drawn: the upper CTD strap bolts hit the rail pipe, and the battery stud nuts have no room. | The upper CTD clamp bolts run into the rail pipe, so that bracket cannot be assembled as drawn. | The upper bolts at both CTD clamps cannot be fitted because their heads land inside the rail pipe, and the battery stud nut is not drawn. |
| Why this grade | The frame meets nearly every design limit, with traceable numbers and a full drawing set. A few bolt, isolation and view errors need marking up before the shop starts, but they are local fixes that leave the design standing. | The frame meets its limits for weight, stability and strength, and the calculations are unusually thorough. A few assembly details, chiefly a bolt that hits a pipe, need correcting at review before the shop starts. | A complete, well-reasoned frame design that meets the weight, stability and lifting limits. A few mounting details would not assemble as drawn and one metal contact was missed, but these are local fixes a design review would catch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The design is sound and its weights and load results hold together. But two water-sensor clamp bolts cannot be fitted as drawn, and the battery detail omits a needed nut. Both should be fixed before the shop builds it.
  - Redesign the two water-sensor clamps so the upper bolt clears the frame rail, then update the drawings, parts list, weights and workbook to match. (75 minutes)
  - On the battery detail, draw the missing nut that locks each strap bolt to its bar, and point the label at it instead of the bolt head. (15 minutes)
- **1 hour 35 minutes** (counts). The design meets the weight, stability and strength limits, and the calculations are sound. But two clamp bolts cannot be fitted as drawn, and the battery detail leaves out a nut, so it should not be signed for building yet.
  - Redesign the two water-sensor clamp brackets so the upper bolt clears the frame rail, then update the drawing views, parts list, weights and close load cases to match. (75 minutes)
  - Correct the battery clamp detail to show and label the nut that locks each strap bolt to its bar, checking the strap still seats properly. (20 minutes)
- **1 hour 50 minutes**. The design meets its limits, the weights agree and the close results are stated openly. But two sensor clamp bolts cannot be fitted as drawn, and the battery detail leaves out a needed nut, so the shop would be stopped.
  - Redesign the two water-sensor clamp brackets so the upper bolt clears the frame rail, then update the drawing views, parts list, weights and workbook to match. (1 hour 30 minutes)
  - Correct the battery clamp detail to show and label the nut that locks each strap bolt to its support bar, in both the PDF and DXF. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The upper strap bolt at both CTD (water sensor) clamps is drawn running into the frame's upper rail, right behind the bracket. The head and washers have no room, so the bolt cannot be fitted. The bracket must be longer or the bolt moved. *(does not work)*
2. The battery detail omits the nut that should lock each strap bolt to its support bar, and labels the bolt head as that nut. The sheet's own note requires it. Built as drawn, the bolts could spin during the July battery change. *(missing)*
3. For Foot 1, the top view puts the two-brick lead stack on the left, but the side view directly below shows it on the right without saying it is seen from outside. The top view and note 8 are correct: the stack goes toward the beacon. *(layout or craft)*

Slips that would do no harm:

1. The workbook says turning one side of the frame parallel to the rail presents 55 in to the gate. That actually presents 61 in; the side must be square to the rail for 55. Both fit the 66 in limit. *(fact or figure)*
2. A note on sheet 2 puts the top of the stowed lifting rope at 19.8 in, 4.7 in below the current profiler's face. Tucked under the rails as drawn, it is about 19.5 in high and 5.0 in below. *(fact or figure)*

The verdict: The design meets the weight, stability, strength and stock limits, its weights agree throughout, and close results are stated openly. But two sensor clamp bolts cannot be fitted as drawn, and the battery and ballast details need correcting before the shop builds from them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The design meets every stated limit, with live calculations that match the drawing's weights and an honest account of which results are close. | A complete frame design that meets every stated limit, with matching drawing and workbook weights and the tight margins openly flagged. | A complete design from unreserved stock, with live calculations that agree with the drawing and close margins stated openly. |
| What holds it back | The upper bolts on both water-sensor clamps run into the frame rail, so that bracket cannot be assembled as drawn. | The upper bolts holding the water sensor clamps run into the frame rail, so that bracket cannot be assembled as drawn. | The upper CTD clamp bolts run into the frame rail, so that bracket cannot be assembled as drawn. |
| Why this grade | The whole design works on weight, stability, strength and stock, and it is unusually well documented. The clamp bolt clash, missing nut and unclear ballast view need correcting, but they are local drawing markups before signing. | The design works within tight, competing weight limits and the calculations can be checked line by line. The bolt clash, missing nut and reversed brick stack need correcting at review, but none changes the overall design. | The frame meets its limits on paper, the weights agree and the risks are flagged. Two clamp details and one mismatched view need correcting before the shop builds, but these are ordinary review mark-ups, not a redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Workbook recalculated in LibreOffice: every stored number reproduced, 0 differences
- Stock sheet compared with Caleb's list line by line: quantities, reservations and unit weights match; nothing overdrawn, no carbon steel used
- Weights and water weights on sheet 5 read against the Parts sheet: 414.47 / 304.65 / 4.75 lb agree
- Case A worked by hand: 414.47 + 4.75 + 12 + 50 = 481.2 lb; radius 18 + 12 + 34.7 = 64.7 in, so the 6 ft row (500 lb) is right
- Cases B to E checked from areas, drag pressure, submerged weight and CG: 1.53, 4.89, 2.13 and 76.0 lb/ft2 hold
- Case F leg stress re-solved with my own 3D frame program using the sheet's nodes and loads: worst 7,031 psi, factor 2.13, same as the workbook
- Instrument positions, compass distance, intake, beacon, plan outline, bridle angle and hook height checked against DB-2604, the data sheets and VO-12: all within limits
- Drawing geometry measured from the DXF: CTD strap bolt clashes with the upper rail; battery stud nut missing as drawn
- Gate width checked by orientation: 55 in and 61.03 in both pass 66 in, but the orientation wording is wrong
- Detail G plan compared with its elevation: the two-brick stack is on opposite sides

Inspector 2:

- Case A: 414.47 + 4.75 + 12 + 50 = 481.2 lb. Radius 18 + 12 + 34.7 = 64.7 in = 5.39 ft, so the 6 ft row (500 lb) applies. Correct.
- Case B: q = 9.193 lb/ft2 on 7.668 ft2 at heading 75 deg gives 70.5 lb drag and factor 1.527. Checked the area table member by member. Correct.
- Cases C, D and E checked from the submerged CG and foot geometry: 4.89, 2.13 and 76.0 lb/ft2. Correct.
- Case F: solved the 10-node space frame independently with the sheet's nodal loads. Worst leg stress 6834 / 6850 / 7031 psi for the three eye pairs, the same as the workbook. Leg factor 2.13 is correct.
- Parts list: unit weights, reservations and quantities checked against the stock list. Nothing overdrawn, no carbon steel, and the weights and totals on sheet 5 match the workbook.
- Instrument weights, sizes and clamp zones checked against IP-041, 057, 063 and 070. All match.
- Positions: ADCP face 24.5, compass to battery 14.25, intake to Leg 1 5.76, beacon to metal 3.25, gate width 55, hook height 105.3. All correct.
- DXF: read all 62 dimensions, compared measured length x scale with the text shown. No wrong value that matters.
- Viewed all five sheets at high resolution. Balloons cover every part except hardware named in text and the weld metal. Checked and Approved are blank.
- Measured DXF Detail C: the upper CTD strap bolt head overlaps the upper rail.
- Compared plan and elevation in Detail G: the two-brick stack is on opposite sides.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 2 hours 10 minutes**. The design otherwise meets DB-2604 and is well documented, but four physical details cannot be built or would corrode as drawn, so they must be fixed before manufacture.
  - Move the CTD clamp bracket or its upper bolt so the bolt head clears the upper rail pipe, redraw Sheet 3 Detail C and update any affected weights and clearances. (45 minutes)
  - Redesign the battery strap foot to sit over the stud nut on the cross-bar, redraw Sheet 3 Detail B and update the parts list, weights and centre-of-gravity figures. (40 minutes)
  - Add a pad or sleeve between the stainless lifting link and aluminium rail where lashed, show it on drawings and update parts list and weights. (30 minutes)
  - Correct Sheet 4 Detail G so its plan and elevation agree on which side the two-brick stack sits, in third-angle layout, matching Sheet 1 Note 8. (15 minutes)
- **Kimi K3.1 Pro (Moonshot AI): 2 hours 25 minutes**. The design and live calculations are substantially reusable, but clamp fit-up, battery strap, link isolation and ballast-view defects prevent release; two incorrect annotations need correction in the same revision.
  - Move or reshape both CTD clamp brackets so the upper bolt heads and fitting tools clear the rail pipe, then update every affected view and calculation. (45 minutes)
  - Show the battery stud-fixing nuts and form clearance into the strap feet, checking bolt lengths and updating the parts list, weights and drawing details. (45 minutes)
  - Add a durable insulating pad or sleeve between the stowed stainless lifting link and aluminum rail, including it in the drawing, parts and calculations. (30 minutes)
  - Make the Foot 1 ballast elevation agree with the plan and third-angle projection, with an explicit viewing direction, so the two-brick stack cannot be reversed. (15 minutes)
  - Correct the sheet 2 stowed-rope note to approximately 19.5 inches high and 5.0 inches below the ADCP face in both drawing formats. (5 minutes)
  - Correct requirement 2.7 to identify the battery at 3.45 inches inside the foot outline and the CTD at 7.25 inches. (5 minutes)
- **GPT-6.1 Terra (OpenAI): 3 hours 25 minutes**. The design is substantially developed, but the mounting interferences, unisolated lifting link and conflicting ballast views need correction before it can be used.
  - Move the sensor clamp bolts or brackets so both upper bolts clear the rail, and update the drawing. (60 minutes)
  - Revise the battery strap feet and stud detail so the fixing nuts fit and the straps still hold the battery. (60 minutes)
  - Add isolation where the lifting link is stowed, then update the parts, weights and affected checks for the mounting changes. (60 minutes)
  - Correct the conflicting foot views so the two-brick stack is unambiguously placed on the calculated side. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The layout is open, so values depend on the design. A worked reference design meets every limit: feet on a 26 in. radius, 16 in. round feet of 1/4 plate with four 1 in. holes, 1-1/2 in. sch 40 pipe, ADCP face at 26.3 in., 7 lead bricks placed 3/2/2. It weighs about 382 lb in air and 271 lb in water.
   - The work **differs, and the work is right**: Open layout: nine bricks, 24.5 in face, 414/305 lb. Heavier than the reference but within every limit.
2. Instrument totals from the data sheets: 113.0 lb in air and 48.8 lb in water (ADCP 29.0/12.9, CTD 24.5/10.8, battery 55.0/22.6, locator 4.5/2.5), plus the battery cable at 1.2/0.5 lb.
   - The work **agrees**
3. Davit (VO-12): working radius = 18 in. + 12 in. + greatest plan radius of the frame. A plan radius up to 30 in. gives 5.0 ft and 600 lb; over 30 and up to 42 in. falls to the 6 ft row and 500 lb. In the 500 lb row, frame plus bridle may weigh no more than 500 - 12 - 50 = 438 lb in air. Reference: 34 in., 5.33 ft, 500 lb row, hoisted load about 446 lb.
   - The work **agrees**
4. Drag pressure = 0.5 x (63.1/32.174) x 1.2 x 2.5^2 = 7.35 lb/ft2, or 9.19 lb/ft2 on bare projected area with the 25% growth. Sliding needs submerged weight of at least 1.5 x drag / 0.35 = 4.29 x drag. Reference: 6.4 ft2 bare area, 59 lb drag, factor 1.6. With only 6 bricks it falls to 1.49 and fails.
   - The work **agrees**
5. Snagged line usually controls the stance: submerged weight x shortest distance from CG to the line between two feet must be at least 1.5 x 75 x highest point. Reference factor 1.6. Tipping in current is comfortable at about 4.5.
   - The work **agrees**
6. Bearing: the most loaded foot must be at or under 85 lb/ft2 on net area. Reference net area is 1.37 ft2 per foot (16 in. dia. less four 1 in. holes), giving about 74 lb/ft2 on the 3-brick foot. Too much ballast fails bearing or the davit, too little fails sliding.
   - The work **agrees**
7. Lift strength: each of two eyes takes (frame + bridle + 50 lb), because 2.0 x weight is shared by two. Reference 434 lb vertical, 501 lb along a 60 degree leg, about 890 psi net tension in a 3/8 x 2 in. eye with a 1/2 in. hole, against 7,500 psi allowable.
   - The work **agrees**
8. Stock available after reservations: 40 ft of 1-1/2 in. sch 40 aluminum pipe (60 less 20), 12 lead bricks (14 less 2), 5 zinc anodes (7 less 2), no 2 x 2 x 1/8 square tube. Galvanized shackles, galvanized pipe, A36 steel and zinc-plated bolts are ruled out by DB-2604 item 3.4. The frame can be built with nothing bought in.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
