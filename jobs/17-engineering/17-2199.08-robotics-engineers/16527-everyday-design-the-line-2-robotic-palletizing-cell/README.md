# Design the Line 2 robotic palletizing cell

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16527

> **O\*NET task:** Design automated robotic systems to increase production volume or precision in high-throughput operations, such as automated ribonucleic acid (RNA) analysis or sorting, moving, or stacking production materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a one-robot, two-pallet stacking cell for a wood pellet packaging line, with a dimensioned layout drawing, pallet patterns and proof that it keeps up. |
|:---|:---|
| Employer (invented) | Blue River Hardwood Pellet Co., Kansas City, MO |
| To hand over | Cell layout drawing (DXF and PDF) and Excel workbook of pallet patterns, rates and robot selection |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **40 minutes**, so 98% of a person's time is saved (three judges: 40 minutes, 40 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ENG-26-0418**  
> **Opened:** Mon 11/16/2026 **Due:** Fri 11/20/2026  
> **Requested by:** Brian Flores, Capital Projects  
> **Assigned to:** Robotics Engineering  
> **Area:** Finished Goods, Line 2  
> **Subject:** Line 2 robotic palletizing cell, concept design
>
> Hand stacking is holding Line 2 under what the bagger can run. Design the robot cell that replaces it. One robot, two pallet stations, keeping up with the line on all five active formats. It has to be ordered by the end of the month to run before spring load-in.
>
> Robot quotes are in from Halvorsen. Pick one of the four arms, and a riser if it needs one. The gripper is already chosen (Tri-Rivers TR-BC-92), so use it as quoted. ES-114 Rev C governs the design. CV-207, the duct, the rack and the Door 14 egress path all stay where they are.
>
> Hand over:
>
> 1. Cell layout, drawing no. SK-2-131 Rev A. DXF, built on Dakota's A-2-107 Rev D, plus a PDF plot.
> 2. One Excel workbook with the pallet pattern sheets for the five formats, the rate sheet and the robot selection check.
>
> ES-114 section 5 lists what goes on each.
>
> Chidi Sullivan signs it on Monday 11/23. After that the layout goes to Halvorsen and the conveyor vendor for firm quotes, so they need to be able to read every dimension off the drawing.
>
> **Attachments**
>
> - A-2-107_RevD_Line2_existing.dxf and .pdf
> - Line2_formats_and_rates.xlsx (Doris Hanson)
> - Halvorsen_HQ-26-1187_robot_data.pdf
> - TriRivers_Q-60412_gripper_data.pdf
> - ES-114_RevC_Robotic_Palletizing_Cells.docx
> - RE_Line2_floor_walk_2026-11-12.eml
>
> bflores@blueriverpellet.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [A-2-107\_RevD\_Line2\_existing.dxf](inputs/A-2-107_RevD_Line2_existing.dxf) · CAD drawing (DXF), 92 KB
- [A-2-107\_RevD\_Line2\_existing.pdf](inputs/A-2-107_RevD_Line2_existing.pdf) · PDF, 204 KB
- [ES-114\_RevC\_Robotic\_Palletizing\_Cells.docx](inputs/ES-114_RevC_Robotic_Palletizing_Cells.docx) · Word document, 39 KB
- [Halvorsen\_HQ-26-1187\_robot\_data.pdf](inputs/Halvorsen_HQ-26-1187_robot_data.pdf) · PDF, 114 KB
- [Line2\_formats\_and\_rates.xlsx](inputs/Line2_formats_and_rates.xlsx) · Excel workbook, 10 KB
- [RE\_Line2\_floor\_walk\_2026-11-12.eml](inputs/RE_Line2_floor_walk_2026-11-12.eml) · email, 2 KB
- [TriRivers\_Q-60412\_gripper\_data.pdf](inputs/TriRivers_Q-60412_gripper_data.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line2\_palletizing\_cell\_patterns\_rate\_robot\_check.xlsx](output/Line2_palletizing_cell_patterns_rate_robot_check.xlsx) · Excel workbook, 508 KB
- [SK-2-131\_RevA\_Line2\_palletizing\_cell.dxf](output/SK-2-131_RevA_Line2_palletizing_cell.dxf) · CAD drawing (DXF), 274 KB
- [SK-2-131\_RevA\_Line2\_palletizing\_cell.pdf](output/SK-2-131_RevA_Line2_palletizing_cell.pdf) · PDF, 607 KB

SK-2-131\_RevA\_Line2\_palletizing\_cell.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SK-2-131_RevA_Line2_palletizing_cell.dxf, page 1" width="420"></a>

SK-2-131\_RevA\_Line2\_palletizing\_cell.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SK-2-131_RevA_Line2_palletizing_cell.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Brian,
>
> The cell layout (SK-2-131 Rev A, DXF and PDF) and the workbook are ready for Chidi. The design meets ES-114 Rev C and keeps up with the line on all five formats.
>
> **Robot: Halvorsen HP-160/31 on the R300 riser, \$78,050.** With the Tri-Rivers tool it comes to \$116,650.
> - **HP-160/31 without the R300:** on the floor plate it can't reach the B20 and C20 top layers. On the R600 it comes too close to the duct.
> - **HP-300/31 on the R300:** it also passes, but costs \$99,350.
> - **HP-100/24 and HX-180/27:** neither passes on any riser.
>
> | Format | Per pallet (today) | Load height, in. | Robot utilization (limit 85%) | Minutes per pallet |
> |---|---|---|---|---|
> | B40 | 50 (50) | 55.5 | 71.6% | 4.17 |
> | B20 | 91 (78) | 57.5 | 68.1% | 4.55 |
> | C20 | 45 (40) | 59.5 | 67.5% | 3.21 |
> | K12 | 50 (50) | 55.5 | 42.2% | 3.33 |
> | T40 | 16 (16) | 53.5 | 29.1% | 3.20 |
>
> Zach will need to change the B20 and C20 counts in the WMS.
>
> **For Chidi to decide**
> - Is the deeper cell acceptable? ES-114 4.4 measures the curtain distance to the 8 in. lines only. The robot's base swing would then sit closer to the curtain than the 67.6 in. stopping distance. I applied that distance to the base swing too, so it is 68.5 in. from the curtain. The cost is that trucks drive about 110 in. past the curtain to reach a pallet. Read literally, 4.4 would let the cell move up to about 34 in. south.
>
> **To confirm before ordering**
> 1. **Tri-Rivers:** can the tool pick a pair of C20 bags 28 in. across the bags? The quote says 28 x 26 in. but not which way the 28 runs. If it can't, C20 goes to single picks at 83.8%, which still passes.
> 2. **Doris:** can every T40 tray arrive with the printed face leading? I assumed so, and the display pattern depends on it.
> 3. **Zach:** is there enough time for the pallet swap? At his 3-minute worst case, T40 leaves 12 seconds and C20 leaves 13 to pull the full pallet and set an empty.
>
> **Timing:** Halvorsen quotes 12 to 14 weeks. An order on 11/30 would deliver between about 2/22 and 3/8, before installation.
>
> **On the drawing**
> - Dakota's layers are unchanged. The H1–H3 boxes and the "area available" text are only masked where the cell goes.
> - Plot from the layout tab "SK-2-131".
> - Drawn-by, dates and approval are blank for you to fill in.
>
> Files are in output/:
> - SK-2-131_RevA_Line2_palletizing_cell.dxf
> - SK-2-131_RevA_Line2_palletizing_cell.pdf
> - Line2_palletizing_cell_patterns_rate_robot_check.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 2 |
| Without it | 55 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The robot choice, rates, reach and overall layout hold up. But vendors would quote from fork truck openings drawn narrower than the plant standard allows, and one bag pattern breaks the stacking rule it claims to meet.
  - Move the posts or light curtain housings so both fork truck openings are truly at least 64 inches clear, then correct the dimensions and tables and replot the drawing. (35 minutes)
  - Shift the four-bag block on the 20 lb bag pattern so no seam runs up through every layer, then update the placement list, picture and note. (20 minutes)
- **55 minutes** (counts). The robot choice, rates and overall layout hold up. But vendors would quote from a drawing whose truck openings are really 61 inches, below the 64 minimum, and one bag pattern breaks the stacking rule it claims to meet.
  - Move the fence posts or light curtain housings so both fork truck openings are truly at least 64 inches clear, then correct the dimensions and tables and replot the drawing. (35 minutes)
  - Shift the four-bag block on the 20 lb bag pattern about an inch so no seam lines up, then update the placement list, picture and reach figures. (20 minutes)
- **65 minutes**. The robot choice, rates and overall layout hold up. But the truck openings are really 61 inches, under the 64 minimum, and vendors would quote from that. One bag pattern also breaks the stacking rule it claims to meet.
  - Move the posts or light curtain housings so each fork truck opening is truly at least 64 inches clear, then correct the dimensions and tables and reissue both drawing files. (40 minutes)
  - Shift the four-bag block on the 20 lb bag pattern so no seam runs up through all layers, then update the plan, placement list and note and recheck reach. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The drawing labels both fork truck openings 66 in clear and passes them. The light curtain housings are drawn inside the posts, leaving only 61 in, below the 64 in minimum. The posts or housings must move before vendors quote. *(fact or figure)*
2. The 20 lb bag pattern sheet says no joint lies over another. One seam lines up for 7 in through all 13 layers, which the standard says to avoid. Shifting the four-bag block about 1 in off center would fix it. *(fact or figure)*

Slips that would do no harm:

1. The section line on the plan is drawn north of the robot, looking north, so that view could not show the robot and riser the elevation shows. The line belongs south of the robot. The elevation's dimensions are right. *(layout or craft)*
2. The clearance table gives 65.5 in from the robot's base swing to the fence. The nearest fence is actually 67.5 in away. Both are far above the 20 in required. *(fact or figure)*
3. The slip sheet time uses the robot maker's move times for a reach change of about 1,300 to 1,500 mm, though they cover only 1,000 mm. The 4.85 s is slightly optimistic and the workbook does not say so. *(reasoning or advice)*

The verdict: The robot choice, pallet counts, rates and safety distance are sound, and the drawing is thorough. But the fork truck openings are really 61 in wide, not the 66 shown and under the 64 required, and the 20 lb bag sheet wrongly denies a lined-up seam.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the right arm and riser by checking every placement's reach, height, payload and rate with live formulas, then ties that to a fully dimensioned layout. | It picks the right arm and riser by checking every quoted combination with live formulas, then carries that choice into a fully dimensioned, compliant-looking layout. | It tests every quoted arm with every riser using live formulas and picks the cheapest one that passes, in a fully dimensioned, workable layout. |
| What holds it back | The fork truck openings are labelled 66 in clear, but the curtain housings as drawn leave only 61 in, under the 64 in minimum. | The fork truck openings are labelled 66 in clear, but the curtain housings drawn inside them leave only 61 in, under the 64 in minimum. | The fork truck openings are labelled 66 in clear, but the drawn curtain housings leave about 61 in, below the 64 in minimum. |
| Why this grade | The robot choice, rates, curtain distance and layout hold up, and the package is complete. The narrow truck openings and one lined-up bag seam need correcting before quotes, but both are quick local fixes, not a redesign. | The robot choice, rates, pallet counts and layout are sound and thoroughly documented. Two standard-compliance slips, the narrowed truck openings and one aligned bag seam, need quick corrections before vendors quote, but neither upsets the design. | The robot choice, rates and layout are sound and everything requested is there. The narrow truck openings and one lined-up bag seam need correcting before quotes, but both are small local fixes that leave the design intact. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. Robot choice, rates and layout are sound. But the drawing goes out for firm quotes showing 66-inch truck openings that are really 61, below the plant's minimum. The other faults change no decision.
  - Move the light curtain housings or posts so both truck openings are truly at least 64 inches clear, then correct the affected dimensions and tables and reissue both drawing files. (40 minutes)
- **40 minutes** (counts). The robot choice, rates and layout are sound. But the drawing goes out for firm quotes, and its truck openings are really 61 inches clear, not the 66 shown, which breaks the plant's 64-inch minimum.
  - Move the light curtain housings and posts so both fork truck openings are truly at least 64 inches clear, then correct the dimensions, tables and PDF plot. (40 minutes)
- **65 minutes**. The robot choice, rates and overall layout hold up. But the truck openings are drawn narrower than the plant standard allows and labelled as compliant, and this drawing gets signed and sent out for firm quotes.
  - Widen both fork truck openings to at least 64 inches between the light curtain housings, then correct the fence posts, dimensions, tables and PDF to match. (45 minutes)
  - Shift some bags in the 20 lb pellet bag pattern so the mid-pallet joint no longer lines up through every layer, then update its picture, placement list and note. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing labels both fork truck openings 66 in clear, but the light curtain housings are drawn inside that gap. The real clear width is 61 in, below the plant standard's 64 in minimum, so the layout does not comply as claimed. *(fact or figure)*
2. The 20 lb pellet bag (B20) pattern sheet says no joint lies over another. In fact one joint at the pallet's mid-width lines up for 7 in through all 13 layers, which the standard tells designers to avoid; a small shift would fix it. *(fact or figure)*

Slips that would do no harm:

1. The message says the larger HP-300/31 robot also passes. At this layout its base would swing within 3.6 in of the pick station stop, under the 4 in minimum, and the check never tests this. The chosen robot is unaffected. *(reasoning or advice)*
2. The slip sheet time uses the supplier's 0.85 s for a move that changes reach by 1,300 to 1,500 mm, though the quoted times cover only 1,000 mm. The time is slightly low and this is not noted; the chosen robot still passes easily. *(reasoning or advice)*

The verdict: The robot choice, pallet counts and rate figures are sound, and the drawing is thorough and readable. But both fork truck openings are really 61 in wide, not 66, which breaks the 64 in minimum, and one pallet pattern wrongly claims no joints line up.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Picks the right robot and riser, backed by a live check of every arm, riser and placement, on a fully dimensioned layout. | It picks the right robot and riser with a live check of every quoted option, and flags the real decisions for the approver. | It picks the right robot and riser, proving it with a live check of every arm and riser at every pick and place position. |
| What holds it back | Fork truck openings are labelled 66 in. clear, but the drawn curtain housings cut them to 61 in., under the 64 in. minimum. | The fork openings are labelled 66 in clear, but the drawn curtain housings leave 61 in, below the plant's 64 in minimum. | The fork truck openings are labelled 66 in clear, but the curtain housings cut them to 61 in, below the 64 in minimum. |
| Why this grade | The robot choice, rates and layout hold up, and the open questions are the right ones. The narrow truck openings and one misdescribed bag pattern need correcting before quotes, but both are small fixes that leave the design standing. | The robot choice, rates, layout and dimensions are sound and nearly ready for quotes. The narrow fork opening and one false claim about bag joints need correcting, but both are quick fixes that leave the design intact. | The robot choice, rates and layout hold up, and the message raises the right questions before ordering. The narrow truck openings and one lined-up bag joint need correcting before quotes, but both are small fixes that leave the design intact. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated payload, reach, height and price for all 12 arm/riser combinations: HP-160/31 on R300 is the cheapest that passes, at \$78,050. Agrees.
- Recalculated cycle times, utilization, minutes per pallet and the C20 singles case: agree with the workbook.
- Checked curtain distance S = 1,600 x 0.542 + 850 = 1,717 mm = 67.6 in: agrees. Drawn distances are 102 in and 68.5 in.
- Rebuilt all five patterns from the placement lists: no overlaps, no overhang, and counts, heights and weights are right.
- Compared joints between odd and even layers: the B40 and K12 coincidences are disclosed, C20 has none, B20 has one that is not disclosed.
- Compared the DXF with A-2-107 Rev D: all 139 original entities are present and unchanged, the new layers are right, and dimensions are live with no overrides.
- Measured fence, aisle, egress, rack, tunnel, gate, controller and magazine clearances in the DXF: all agree with the table except the curtain opening.
- Read the PDF plot at 150 dpi: ANSI D, dimensions legible.
- Checked the move-time table's stated scope against the radii used: the magazine leg is outside it.

Inspector 2:

- Recomputed layers, pieces per pallet, load height and gross weight for all five formats: all match the workbook.
- Recomputed J1 sweeps, cycle time, slip sheet time and utilization from the placement lists for stations A and B: 71.6 / 68.1 / 67.5 / 42.2 / 29.1%, all match.
- Recomputed reach for every arm and riser at top, bottom, pick and magazine, with and without 8 in. arrival: HP-160/31 on R300 passes everywhere and is the cheapest that passes.
- Checked prices (\$78,050, \$116,650, \$99,350), curtain distance S = 67.6 in. and delivery dates: correct.
- Compared the DXF with A-2-107 Rev D entity by entity: all original entities are present and unchanged, with new work on N- layers.
- Compared the new DIMENSION entities and the schedule X/Y values with the geometry: they agree, and the PDF plots at 1/2 in. = 1 ft on ANSI D.
- Measured the pallet openings in the DXF, including the curtain housings: 61 in. clear, not 66 in.
- Overlaid the odd and even layers for B20 and C20: C20 has no coincident joints, B20 has one 7 in. long.
- Checked the HP-300/31 base swing at the drawn layout against ES-114 4.2: 3.6 in. to the PS-48 end stop, 4 in. needed.
- Viewed the pattern images and zoomed into most of the drawing: the dimensions seen are legible and the images match the placement lists.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Robot: HP-160/31 on the R300 (300 mm) riser, \$78,050 together. HP-100/24 fails payload (92 kg tool + about 19 kg product = 111 kg, limit 90 kg) and reach. HX-180/27 fails reach at the top layers and the 85% rate limit on B20 and C20. HP-300/31 reaches but fails the rate limit on B20 (about 90%) and C20 (about 89%).
   - The work **agrees**
2. Riser: with no riser the top-layer approach needs the flange about 2,121 mm above the mounting plane, beyond the HP-160 envelope (ends at 2,000 mm). R300 brings it to about 1,821 mm, where 95% of maximum radius is about 2,433 mm (95.8 in). R600 puts the arm at 120.1 in, over the 114 in limit under the 10 ft duct. R300 gives 108.3 in.
   - The work **agrees**
3. Pallet patterns (per layer x layers = per pallet, load height, gross weight with 48 lb pallet): B40 5x10=50, 55.5 in, 2,068 lb; B20 7x13=91, 57.5 in, 1,895 lb; C20 5x9=45, 59.5 in, 971 lb; K12 10x5=50, 55.5 in, 758 lb; T40 4x4=16, 53.5 in, 728 lb, column stacked with printed faces on both 48 in sides. Discontinued B30 is left out.
   - The work **agrees**
4. Picks per layer: B40 5 (singles only: a pair is 32 x 24 in and 36.7 kg, over the tool's 28 x 26 in and 25 kg limits); B20 4 (3 pairs + 1 single); C20 4 (1 pair + 3 singles); K12 5 pairs; T40 4 singles. Picks per minute: 12.0, 11.4, 11.2, 7.5, 5.0.
   - The work **agrees**
5. HP-160 cycle at 90 degree sweeps: 1.45 + 1.25 + 0.55 + 0.45 + 0.20 = 3.90 s for bags, 3.60 s for cases and trays. Slip sheet adds about 4.2 s per pallet. Utilization is about B40 80%, B20 76%, C20 75%, K12 47%, T40 32%, all under 85%. Other sweep angles shift these slightly.
   - The work **differs, and the work is right**: Uses actual sweeps of its own layout, mostly under 90 degrees, giving about 3.5 s and 71.6% at most.
6. Curtain distance for HP-160: T = 0.48 + 0.022 + 0.040 = 0.542 s, S = 1,600 x 0.542 + 850 = 1,717 mm = 67.6 in from curtain to the nearest 8 in line, so at least 99.6 in south of the pallet center.
   - The work **agrees**
7. Minutes per pallet: B40 4.2, B20 4.6, C20 3.2, K12 3.3, T40 3.2, all longer than the worst-case 3 min fork truck response.
   - The work **agrees**
8. A layout that meets every clearance exists (others do too). In plan coordinates (origin column line 3 x south aisle line): robot at (150, 280), pallet centers at (74, 280) and (226, 280), pick station y 338 to 386 on CV-207's centerline x = 150, magazine northeast at about (212, 363), guarding about x 26 to 274 and y 163 to 418. A magazine south of the robot between the openings would sit inside the 67.6 in curtain distance.
   - The work **differs, and the work is wrong**: Its different arrangement is otherwise valid, but curtain housings cut both pallet openings to 61 in, under 64.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
