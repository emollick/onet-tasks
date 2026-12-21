# Design a two-line robot palletizing cell

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16474

> **O\*NET task:** Design engineering systems for the automation of industrial tasks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out a robot palletizing cell for two packaging lines in an existing bay, with pallet patterns and the sizing calculations behind the layout. |
|:---|:---|
| Employer (invented) | Holabird Sealant Products, Inc., Baltimore, MD |
| To hand over | Cell layout drawing (DXF and D-size PDF) and Excel workbook of pallet patterns and sizing |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 34) |
| Left for a person after the AI | **2 hours**, so 93.8% of a person's time is saved (three judges: 1 hour 35 minutes, 2 hours, 2 hours) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#bay4-palletizer** · Monday, August 17, 2026
>
> **Sophia Bailey** 8:52 AM  
> Morning Vikram! Hope you got out on the water this weekend. The Bay 4 palletizer is funded, and I'd love for you to take the cell design. One robot between Lines 1 and 2, two pallet stations, one per line.
>
> **Sophia Bailey** 8:55 AM  
> The RP-110 and the Tevlin gripper are already on order, so please design around those two. Data sheets are in the folder, along with Noah's drawing of the empty bay, the case and line data, and our cell standard.
>
> **Oscar Perkins** 9:03 AM  
> Hi Vikram! Case sizes are measured off the line, so you can trust them. Reggie and Tasha will swap pallets with the lift from the east aisle. The other line has to keep running while they do. Everyone down here is very ready to stop stacking by hand 😊
>
> **Sophia Bailey** 9:10 AM  
> What I need from you:
>
> 1. The cell layout, drawing M-4110 Rev A, project 26-041. DXF, plus a PDF plotted at D size. Start from Noah's DXF.
> 2. An Excel workbook with the pallet pattern for each of the three case codes, with a picture of each layer and the place position for every pick. Put the sizing behind the layout in there too: payload, reach, robot time, buffer conveyor and light curtain distance.
>
> **Sophia Bailey** 9:12 AM  
> We review it Thursday at 10 with Raymond (EHS) and Gerald (maintenance). After that the drawing goes out to the fence and conveyor vendors for quotes, so they should be able to price from it. The PLC program and panel design come later, no need to touch those.
>
> **Gerald Greene** 9:20 AM  
> I measured the bay myself last Tuesday, after the sealers moved. The old roller tables and hand stack pallets all go.
>
> **Sophia Bailey** 9:21 AM  
> Thank you both! And thanks, Vikram. I'm really glad you're on this one.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Case\_and\_line\_data\_Bay4.xlsx](inputs/Case_and_line_data_Bay4.xlsx) · Excel workbook, 14 KB
- [ENG-STD-014\_RevC\_Robot\_cell\_layout.docx](inputs/ENG-STD-014_RevC_Robot_cell_layout.docx) · Word document, 41 KB
- [M-4102\_Bay4\_existing\_R1.dxf](inputs/M-4102_Bay4_existing_R1.dxf) · CAD drawing (DXF), 78 KB
- [M-4102\_Bay4\_existing\_R1.pdf](inputs/M-4102_Bay4_existing_R1.pdf) · PDF, 166 KB
- [RP-110\_robot\_data\_sheet.pdf](inputs/RP-110_robot_data_sheet.pdf) · PDF, 134 KB
- [VG-2414-2Z\_gripper\_data\_sheet.pdf](inputs/VG-2414-2Z_gripper_data_sheet.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [M-4110\_Bay4\_pallet\_patterns\_and\_sizing.xlsx](output/M-4110_Bay4_pallet_patterns_and_sizing.xlsx) · Excel workbook, 269 KB
- [M-4110\_RevA\_Bay4\_palletizer\_cell.dxf](output/M-4110_RevA_Bay4_palletizer_cell.dxf) · CAD drawing (DXF), 403 KB
- [M-4110\_RevA\_Bay4\_palletizer\_cell.pdf](output/M-4110_RevA_Bay4_palletizer_cell.pdf) · PDF, 1.6 MB

M-4110\_RevA\_Bay4\_palletizer\_cell.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="M-4110_RevA_Bay4_palletizer_cell.dxf, page 1" width="420"></a>

M-4110\_RevA\_Bay4\_palletizer\_cell.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="M-4110_RevA_Bay4_palletizer_cell.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="M-4110_RevA_Bay4_palletizer_cell.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> I've drawn the Bay 4 cell as M-4110 Rev A (DXF and a two-sheet D-size PDF) and built the pallet pattern and sizing workbook. The design meets every ENG-STD-014 Rev C clearance and sizing limit I checked.
>
> | | C24 (Line 1) | Q12 (Line 2) | G4 (Line 2) |
> |---|---|---|---|
> | Cases per pallet | 80 (4 layers of 20) | 64 (8 layers of 8) | 45 (5 layers of 9) |
> | Product weight, max 2,500 lb | 2,432 lb | 2,253 lb | 2,138 lb |
> | Loaded height, max 60 in | 50.5 in | 49.5 in | 46.75 in |
> | Cases per pick | 2 | 1 | 1 |
> | Buffer, needed / drawn | 193 / 198 in | 219 / 222 in | 171 / 222 in |
>
> - **Robot time:** utilization is 53% with both lines running, against the 80% limit.
> - **Light curtains:** they need 28.5 in and have 33 in.
> - **Single picks on Line 2:** pairs of Q12 need a longer pick conveyor and more curtain distance, and then the pallet no longer fits. A pair of G4 is over the weight the robot vendor's cycle formula covers.
> - **Q12 and G4 counts:** one more layer would fit under 60 in but goes over 2,500 lb, by 34 lb for Q12 and 65 lb for G4.
> - **Tight spots:**
>   - The aisle is 144.5 in against 144.
>   - The far top-layer C24 position has 27 mm of reach to spare.
>   - The robot's rear swing clears the Line 2 pick conveyor by 2.2 in.
>
> **Questions for Thursday**
> 1. Gerald: does anyone need to get between the two lines? The new conveyors close off that 74 in strip, so you may want a crossover.
> 2. Raymond and Gerald: is 36 in wide enough for the path to the gate, HMI and panels? It runs between the south pallet stack and the fence.
> 3. Oscar: will one lift serve both lines? It would be at the cell 22 to 27 minutes an hour. Each buffer covers one pallet change, so if both pallets finish together the second line can stop.
> 4. Oscar: is the north pallet stack all right 48 in in from the aisle? That keeps station 1 in view from its request button.
>
> **Before it goes to the vendors**
> - I left Drawn by, Checked and Approved blank.
> - I assumed the pick conveyor end stops are no more than 4 in high. That isn't on the drawing, so please tell the conveyor vendor.
> - The request/reset stations and pallet-present sensors still need models.
> - Open the DXF on the SH1 and SH2 tabs. The Model tab still shows Noah's M-4102 title block because I left his layers unchanged.
>
> Files are in output/:
> - M-4110_RevA_Bay4_palletizer_cell.dxf
> - M-4110_RevA_Bay4_palletizer_cell.pdf
> - M-4110_Bay4_pallet_patterns_and_sizing.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours | 5 | 1 |
| Without it | 2 hours | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 54 minutes**. The layout, clearances and sizing are sound and nearly ready. But one pallet load would stand as two loose halves, one fence detail is mirrored for the vendor, and two statements given to safety reviewers are wrong.
  - Rework the Line 1 (C24) pallet pattern so layers tie across the middle seam, then update its pictures, place positions, reach and robot time figures, and the cases drawn on the layout. (75 minutes)
  - Redraw the fence detail for the Line 2 conveyor opening the right way round, 20 inches left and 16 right, in both the DXF and PDF. (15 minutes)
  - Correct Note 8 so the stated distances from the light curtain opening match where the request stations and emergency stops are drawn, after confirming those positions are safe. (12 minutes)
  - Fix the walking path past the south pallet stack: it is 32 inches at the request station, not 36. Shift something or correct the figure on drawing and summary. (12 minutes)
- **2 hours** (counts). The layout, clearances and sizing are sound and well documented. But one fence detail would get a panel cut wrong, the busiest pallet stacks as two loose halves, and two safety-related statements disagree with the drawing.
  - Rework the Line 1 case stacking so layers tie across the middle seam, then update its pictures, robot positions, reach and time checks, and the drawing. (1 hour 30 minutes)
  - Flip the fence detail for the Line 2 conveyor opening so it shows 20 inches left and 16 right, then reissue the drawing and PDF. (15 minutes)
  - Correct drawing note 8 so the stated distance from the light curtain opening matches where the request stations and emergency stops are actually drawn. (10 minutes)
  - Tell the safety and maintenance reviewers the path past the south pallet stack narrows to 32 inches at the request station, not 36. (5 minutes)
- **2 hours 10 minutes**. The layout, sizing and clearances are sound and complete. But fence vendors would price a mirrored opening, one pallet load splits down the middle despite being called interlocked, and two safety-related statements do not match the drawing.
  - Redraw the fence detail for the Line 2 conveyor opening the right way round, 20 inches left and 16 right, then reissue the drawing file and PDF. (20 minutes)
  - Rework the 24-cartridge case pallet pattern so layers bridge the center seam, updating pictures, place positions, reach and cycle checks, and the pallet shown on the drawing. (1 hour 30 minutes)
  - Correct note 8 so the stated positions of the request stations and emergency stops match where they are drawn, including those at the gate and operator screen. (10 minutes)
  - Tell the safety and maintenance reviewers the path past the south pallet stack narrows to 32 inches at the request station, or shift the station or stack. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The fence detail for the Line 2 conveyor opening is drawn mirrored: looking east it shows 16 in to the left post and 20 in to the right. It should be 20 left, 16 right. A panel cut from it would sit 4 in off the conveyor. *(fact or figure)*
2. The C24 pallet load is called interlocked, but one straight seam runs down the middle through all four layers, leaving two separate half-stacks. The pallet rules ask for interlocked layers, and a 20-case layer that bridges the seam is possible. *(reasoning or advice)*
3. The safety and maintenance reviewers are told the only path to the gate, operator screen and panels is 36 in wide. The request station on the south fence sticks out 4 in opposite the pallet stack, leaving 32 in there. *(fact or figure)*
4. Note 8 says the request stations and emergency stops are 42 in from the light curtain opening. They are drawn about 36 in and 31 in away, and the gate and operator-screen stops are elsewhere. The note contradicts the drawing on safety devices. *(fact or figure)*

Slips that would do no harm:

1. The DRAWN BY box is blank on both drawing sheets. The company's cell standard requires the title block to show who drew it. *(missing)*

The verdict: The layout and sizing are sound: pallet counts, reach, robot time, buffers and safety distances all check out. Before vendors quote, the mirrored fence opening detail must be fixed, and the C24 pallet pattern needs a true interlock. Two stated clearances are also wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The cell layout meets the plant standard's clearances, with full setting-out dimensions, vendor schedules and live calculations checking every robot pick. | A complete, dimensioned cell layout checked clause by clause against the company standard, backed by a live workbook covering patterns, reach, cycle time and buffers. | The layout meets the tight cell standard, with every pick checked for reach and cycle time and every clearance dimensioned and tabulated. |
| What holds it back | The Line 2 fence opening is drawn mirrored, and the cartridge pallet called interlocked has a straight seam through all four layers. | The Line 2 fence opening detail is mirrored and a safety-device note contradicts the plan, on a drawing that goes out to vendors. | The Line 2 fence opening detail is mirrored, and the C24 load called interlocked splits along one seam through all four layers. |
| Why this grade | The layout works, vendors can price from it, and the sizing is thorough. A mirrored detail, a weak pallet pattern and a wrong safety note need correcting, but these are quick fixes at Thursday's review, before anything is built. | The layout works, meets nearly all the standard's clearances and can be priced from. The mirrored detail, the split C24 stack and the wrong note need correcting, but these are quick review fixes that leave the cell design intact. | The robot cell works on paper, and the drawing and workbook are complete enough to review and price. A mirrored fence detail, a weak pallet pattern and a wrong safety note need quick fixes before vendors get it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The layout and sizing are sound and nearly complete. But fence vendors would price a mirrored opening, Excel would break key results, one pallet pattern splits down the middle, and two safety-related distances are misstated.
  - Redraw the Line 2 fence opening detail the right way round, 20 in left and 16 in right, and reissue the DXF and PDF. (15 minutes)
  - Rename the two workbook inputs Excel mistakes for cell addresses, update the formulas using them, and confirm in Excel that reach, cycle time and utilization calculate correctly. (15 minutes)
  - Rearrange the C24 layers so cases bridge the middle joint, then update the pictures, place positions and the reach and cycle results. (45 minutes)
  - Correct drawing note 8 so the stated distances from the light curtain opening to the reset stations and emergency stops match the layout, confirming they stay out of reach. (10 minutes)
  - Tell the safety and maintenance reviewers the south path narrows to 32 in at the request box, correcting the drawing, workbook and message. (10 minutes)
- **2 hours** (counts). The cell layout and sizing are sound and nearly complete. But vendors would price a fence panel drawn backwards, the workbook can break in Excel, and reviewers would rely on wrong statements about pallet stability and safety distances.
  - Redraw the fence detail for the Line 2 conveyor opening the right way round, 20 in left and 16 in right, then reissue the drawing and PDF. (25 minutes)
  - Rename the two workbook inputs that Excel mistakes for cell addresses, update every formula using them, and confirm the results in Excel. (15 minutes)
  - Rework the C24 pallet so some cases tie its two halves together, or state plainly that it is not fully interlocked and get that accepted. (60 minutes)
  - Correct drawing note 8 so the stated distances from the light curtain opening to the request stations and emergency stops match the layout. (10 minutes)
  - Tell the safety and maintenance reviewers the path past the south pallet stack narrows to 32 in, or shift the stack to restore 36 in. (10 minutes)
- **2 hours**. The layout and sizing are sound and nearly complete. But a fence panel would be built wrong, key workbook results can break in Excel, one pallet is not tied together as claimed, and reviewers would see wrong safety distances.
  - Correct the fence detail for the Line 2 conveyor opening, which is drawn mirrored, to 20 in left and 16 in right, then replot the drawing. (15 minutes)
  - Rename the two workbook inputs Excel mistakes for cell addresses, update every formula using them, and check the reach and robot time results in Excel. (15 minutes)
  - Rearrange the C24 pallet layers so cases tie the two halves together, then update positions, pictures, reach and time checks, and the drawing. (70 minutes)
  - Tell the safety and maintenance reviewers the path past the south pallet stack narrows to 32 in, and correct the 36 in figure on the drawing and workbook. (10 minutes)
  - Make drawing note 8 agree with the layout on how far the reset stations and emergency stops are from the light curtain openings. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fence detail for the Line 2 conveyor opening is drawn mirrored: 16 in from the left post and 20 in from the right. Looking east it should be 20 left, 16 right. A panel built to it sits 4 in off and blocks cases. *(fact or figure)*
2. The workbook names two key inputs YL1 and YL2, which Excel reads as cell addresses. Excel will report a fault or use blank cells, breaking the reach, cycle time and utilization results. They need names such as Line1\_Y. *(does not work)*
3. The C24 pallet is called interlocked, but a straight joint runs up the middle through all four layers. No case ties the two halves together, though the site's pallet rules ask for interlocking where the case size allows. *(reasoning or advice)*
4. The safety and maintenance reviewers are asked to approve a 36 in path past the south pallet stack. The request/reset box on the fence sticks out 4 in there, so the narrowest point is 32 in, and nobody is told. *(fact or figure)*
5. Drawing note 8 says the request/reset stations and emergency stops are 42 in from the light curtain opening. As drawn they are about 39 in and 31 in away, so the note contradicts the layout on a safety-related distance. *(fact or figure)*

Slips that would do no harm:

1. The side-view picture of the Q12 pallet shows two cases per layer and an empty space at one end. A third case stands there, set back slightly, and should be visible. The layer plans and positions are right. *(layout or craft)*

The verdict: The layout and sizing are sound: pallet counts, reach, robot time, buffers and safety distances all check out. Before it goes to vendors, fix the mirrored fence detail, the input names that break the workbook in Excel, and several wrong statements.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | about the same | about the same | worse |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It fits the robot, both pallet stations and guarding into a tight bay, with every standard clearance dimensioned, tabulated and backed by calculations. | A complete, dimensioned cell layout that meets the plant standard's limits, with schedules vendors can price from and every pick position listed. | A complete, well-dimensioned cell layout that fits a tight bay, checks each plant clearance, and gives vendors schedules they can price from. |
| What holds it back | Two bad input names can break the workbook's reach and cycle results in Excel, and the Line 2 fence opening detail is mirrored. | The Line 2 fence opening is drawn mirrored, and two workbook input names will make Excel fault or break the reach and cycle calculations. | The workbook's reach and cycle results will break in Excel, and the Line 2 fence opening detail is drawn mirrored for the vendor. |
| Why this grade | The layout works, is thoroughly dimensioned and raises the right questions for Thursday's review. The mirrored fence detail, faulty workbook names and wrong safety-distance note need correcting before vendors quote, but none requires redesigning the cell. | The layout, sizing and pallet counts are sound, and the covering message raises useful questions for the review. The mirrored detail, workbook naming fault and wrong safety note need fixing, but are quick corrections before vendors build anything. | The layout is sound, thorough and usable for Thursday's review. But the spreadsheet faults when opened in Excel, one fence detail is backwards, and two safety-related distances are misstated, so it needs correcting before vendors see it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-solved cases per layer, layers, weight and height for C24, Q12 and G4: 80, 64 and 45 cases are right and within 60 in and 2,500 lb
- Rebuilt every place position (149 picks) from case sizes: no overlaps, no overhang, robot coordinates match the workbook
- Recalculated reach at place and travel height from robot Table 1: least margin 27.2 mm on C24, as stated
- Recalculated the vendor cycle for every pick: averages 4.318, 4.157 and 4.186 s, utilization 52.6% and 52.8%, as stated
- Recalculated payload, stop-time row, light curtain distance (28.46 in), buffer lengths (193.1, 219 and 171 in) and lift time per hour: all right
- Compared the DXF with M-4102: all of Noah's entities and layers are unchanged
- Measured the new DXF geometry: aisle 144.5, hazard lines, fence offsets, panel clear spaces, gate, stacks and setting-out dimensions agree with the tables
- Counted the fence schedule and equipment list: 14 posts, 11 panels, 1 gate and 4 emergency stops agree with the plan
- Compared Details 1 to 3 with the plan coordinates: Detail 1 is mirrored, Details 2 and 3 agree
- Checked the workbook's defined names against Excel naming rules: YL1 and YL2 are cell addresses. Replacing them with those blank cells and recalculating gave wrong results and NO flags
- Checked note 8's 42 in distance against the drawn positions: it does not hold for the emergency stops

Inspector 2:

- Rebuilt all three patterns from the place tables: no overlaps, no overhang, counts 80/64/45, weights and heights all agree.
- Checked each stack for joints that run through every layer: Q12 has none; C24 has one at X = 24 in. through all four layers.
- Recomputed reach and vendor cycle for every pick from the data sheet: averages 4.318/4.157/4.186 s, utilization 52.6%/52.8%, least margins 27/222/237 mm. All match.
- Recomputed buffer (193.1/219/171 in.), light curtain distance (28.46 in.), payload and stop-time row. All match.
- Compared M-4102 with the new DXF entity by entity: all 137 existing entities are unchanged. Viewports are 1:32 and the PDF is 34 x 22 in.
- Measured DXF geometry against ENG-STD-014 clearances (aisle, fence, hazard lines, panels, gate, slab joint, openings). The listed minimums are met.
- Added up the setting-out chains, fence panels, post count and conveyor sections. All close.
- Compared the fence opening details with the plan post positions: Detail 2 is right, Detail 1 is mirrored.
- Measured the path past the south pallet stack and the request station distances. Both differ from the figures stated.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pallet counts: C24 = 20/layer x 4 layers = 80 cases, 2,432 lb, 50.5 in high (a 5th layer would be 61.75 in, over 60). Q12 = 8/layer x 8 layers = 64 cases, 2,252.8 lb, 49.5 in (a 9th layer fits the height but is 2,534 lb, over 2,500). G4 = 9/layer x 5 layers = 45 cases, 2,137.5 lb, 46.75 in (a 6th layer is 2,565 lb). C24 and Q12 layers interlock by turning alternate layers 180 degrees; G4 is a 3 x 3 column stack. Pallets/h at rated speed: C24 3.75, Q12 3.75, G4 5.33.
   - The work **agrees**
2. Payload: worst carried mass is gripper 95 lb + two C24 cases 60.8 lb = 155.8 lb = 70.7 kg, under 110 kg. Gripper load is 30.4 lb per zone, under 75, and 60.8 lb total, under 140. One G4 or Q12 case is lighter. Stop time row is 75 kg = 0.34 s.
   - The work **agrees**
3. Light curtain distance: Ds = 63 x (0.34 + 0.045 + 0.018) + 3.4 x (1.18 - 0.276) = 25.4 + 3.1 = 28.5 in from curtain to hazard line, so 32.5 in or more from the pallet edge (hazard line is 4 in outside the pallet).
   - The work **agrees**
4. Buffer conveyor upstream of the pick position: Line 1 = 5 x 3 = 15 cases x 12.875 = 193.1 in; Line 2 = 4 x 3 = 12 cases x 18.25 = 219 in with Q12 (G4 needs 171 in, so Q12 governs). Existing discharge conveyor does not count. Pick positions therefore start at about x = 253 in or more (Line 1) and x = 255 in or more (Line 2) from the west wall on straight runs.
   - The work **agrees**
5. Robot time: design rates are 5.75 cases/min on Line 1 and 4.6 on Line 2. C24 picked in pairs (10 picks/layer, 2.875 picks/min) and Line 2 in singles gives 7.475 picks/min, or 8.03 s available per cycle. With the vendor formula, pallet-average cycles are about 4.3 to 5.0 s depending on layout, so utilization is about 55 to 60%, under the 80% limit. Single picks on Line 1 would need 10.35 picks/min and about 79 to 83%, at or over the limit.
   - The work **agrees**
6. Reach: the lowest placements govern. The bottom Q12 layer puts the flange 25 in (635 mm) up and the bottom C24 layer 30.75 in (781 mm) up, where the allowed radius is roughly 900-980 to 2,175-2,275 mm. Pallet centers roughly 56 to 68 in north and south of the robot axis satisfy near and far limits and clear the 35.4 in rear swing. Example: axis at (319,198), pallets at (319,260) and (319,136): placement radii 1,211 to 1,999 mm, pick radii about 1,650 to 1,740 mm.
   - The work **agrees**
7. East-west fit: aisle needs 144 in from the guard rail face at x = 522, so nothing fixed east of x = 378. With a 3 in curtain post and 32.5 in distance, the east pallet edge must be at or west of about x = 344 and the 48 in pallet center at or west of about x = 320. Pallets have the 48 in side running east-west because the lift enters the 40 in face. Station openings are at least 64 in wide.
   - The work **agrees**
8. Other clearances the layout must show: fence 24 in or more from the pallet edges and 55.4 in or more from the robot axis; fence 40 in or more upstream of the pick position; 24 in outside the fence, including to column B2 (264,336); robot base 12 in from the slab joint at x = 262; 42 in in front of PP-4, the cell panel and the RC-6; walkway y = 360 to 408 clear; two empty pallet stacks reachable from the aisle. The example layout above meets all of these with fence about x 209 to 377, y 91 to 305.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
