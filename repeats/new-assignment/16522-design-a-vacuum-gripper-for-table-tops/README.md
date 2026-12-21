# Design a vacuum gripper for table tops

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16522 of [Robotics Engineers](../../../jobs/17-engineering/17-2199.08-robotics-engineers/README.md)

> **O\*NET task:** Design end-of-arm tooling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-2199.08-robotics-engineers/16522-everyday-design-a-vacuum-gripper-for-panel-blanks/README.md).

| What was asked | Design a robot vacuum tool that lifts six sizes of table top and racks them on edge, with drawings, parts list and sizing calculations. |
|:---|:---|
| Employer (invented) | Baird Creek Contract Furniture, Inc., Green Bay, WI |
| To hand over | Drawing set (PDF and DXF) with parts list, and Excel calculation sheet |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 44) |
| Left for a person after the AI | **2 hours 45 minutes**, so 93.5% of a person's time is saved (three judges: 2 hours 20 minutes, 2 hours 45 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER ENG-26-0188**  
> **Opened:** Tue 02/10/2026  **Priority:** 2  **Asset:** R-14 (Plant 1, Line 3, Cell 14)  
> **Requested by:** Sandra Diaz, Manufacturing Engineering Manager, s.diaz@bairdcreekcf.com  
> **Assigned to:** Logan Spencer, Robotics Engineering  
> **Due:** Thu 02/19/2026, 12:00  
> **Subject:** Design tool ET-0417, vacuum end-of-arm tool for six tops
>
> Logan,
>
> Design the end-of-arm tool that lets R-14 unload and rack all six tops on TT-FAM-014 Rev C. One tool, no hand adjustment between part numbers. It replaces ET-0352. The robot, station and carts do not change.
>
> Work to ES-27 Rev 6 and CDS-14 Rev D. Use Layla's crib list of 02/09. ET-STD-011 gives the component dimensions.
>
> Submit:
>
> 1. **Drawing set ET-0417, Rev A.** On our D border, as one PDF, plus one DXF per sheet.
>    - Assembly, with BOM and vacuum schematic
>    - Detail of the adapter plate, and of any other part the toolroom has to make
>    - Cup overlay for all six tops
> 2. **Calculation sheet ET-0417**, .xlsx, per ES-27 Section 7.
>
> Who uses it:
>
> - Luis Hollis has the mill booked for the adapter plate on Mon 02/23. He machines from the detail sheet alone, so it must be complete.
> - Layla Willis pulls parts from the BOM. Crib numbers and quantities must be exact, including screws, fittings and tube.
> - Kayla Kowalski takes the pick positions, the zones to switch on for each part number, and the robot load data straight from your sheets. State them in tool coordinates as CDS-14 defines them.
>
> Robot program, guarding and cell wiring are on other work orders. Leave them out.
>
> Put your name in DESIGNED. Leave CHECKED, TOOLROOM and APPROVED blank. Arthur Cunningham checks the package Thursday afternoon. Install is planned for 03/09, so any purchased item has to arrive before then.
>
> S. Diaz
>
> **Attachments:** TT-FAM-014_revC.pdf, TT-FAM-014_revC.dxf, CDS-14_cell_data_sheet_revD.pdf, ES-27_EOAT_design_rev6.docx, EOAT_crib_list_2026-02-09.xlsx, ET-STD-011_component_dims_revD.pdf, BCF_D_border.dxf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCF\_D\_border.dxf](inputs/BCF_D_border.dxf) · CAD drawing (DXF), 80 KB
- [CDS-14\_cell\_data\_sheet\_revD.pdf](inputs/CDS-14_cell_data_sheet_revD.pdf) · PDF, 49 KB
- [EOAT\_crib\_list\_2026-02-09.xlsx](inputs/EOAT_crib_list_2026-02-09.xlsx) · Excel workbook, 19 KB
- [ES-27\_EOAT\_design\_rev6.docx](inputs/ES-27_EOAT_design_rev6.docx) · Word document, 41 KB
- [ET-STD-011\_component\_dims\_revD.pdf](inputs/ET-STD-011_component_dims_revD.pdf) · PDF, 35 KB
- [TT-FAM-014\_revC.dxf](inputs/TT-FAM-014_revC.dxf) · CAD drawing (DXF), 150 KB
- [TT-FAM-014\_revC.pdf](inputs/TT-FAM-014_revC.pdf) · PDF, 419 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ET-0417\_calc\_sheet\_revA.xlsx](output/ET-0417_calc_sheet_revA.xlsx) · Excel workbook, 51 KB
- [ET-0417\_revA\_drawing\_set.pdf](output/ET-0417_revA_drawing_set.pdf) · PDF, 2.8 MB
- [ET-0417\_sh1\_revA.dxf](output/ET-0417_sh1_revA.dxf) · CAD drawing (DXF), 617 KB
- [ET-0417\_sh2\_revA.dxf](output/ET-0417_sh2_revA.dxf) · CAD drawing (DXF), 160 KB
- [ET-0417\_sh3\_revA.dxf](output/ET-0417_sh3_revA.dxf) · CAD drawing (DXF), 177 KB
- [ET-0417\_sh4\_revA.dxf](output/ET-0417_sh4_revA.dxf) · CAD drawing (DXF), 109 KB
- [ET-0417\_sh5\_revA.dxf](output/ET-0417_sh5_revA.dxf) · CAD drawing (DXF), 219 KB

ET-0417\_sh1\_revA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ET-0417_sh1_revA.dxf, page 1" width="420"></a>

ET-0417\_sh2\_revA.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="ET-0417_sh2_revA.dxf, page 1" width="420"></a>

ET-0417\_sh3\_revA.dxf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="ET-0417_sh3_revA.dxf, page 1" width="420"></a>

ET-0417\_sh4\_revA.dxf:

<a href="preview/4.webp"><img src="preview/4.webp" alt="ET-0417_sh4_revA.dxf, page 1" width="420"></a>

ET-0417\_sh5\_revA.dxf:

<a href="preview/5.webp"><img src="preview/5.webp" alt="ET-0417_sh5_revA.dxf, page 1" width="420"></a>

ET-0417\_revA\_drawing\_set.pdf (the first 1 of 5 pages):

<a href="preview/6.webp"><img src="preview/6.webp" alt="ET-0417_revA_drawing_set.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> The ET-0417 Rev A package is done: a five-sheet drawing set, one DXF per sheet, and the calculation workbook. All checks pass on all six tops. Every BOM item is active and in stock on Layla's 02/09 list, so there is nothing to buy.
>
> **The design**
> - It uses eight Ø80 HNBR cups on spring levelers in two zones of four, each with its own normally open VE-15-NO ejector.
> - The tool weighs 13.4 kg and measures 936 x 376 mm.
> - It has no hand adjustment between part numbers.
>
> | Part number | Zones on | Racking edge to flange axis | C/L to flange axis |
> |---|---|---|---|
> | TT-2026-S, TT-2436-G | A only | 305 | 0 |
> | TT-2460-G, TT-2460-P, TT-3060-TZ | A + B | 305 | 0 |
> | TT-3072-P | A + B | 375 | 0 |
>
> **Tightest margins, for Arthur**
>
> | Check | Actual | Limit |
> |---|---|---|
> | Holding factor S, TT-3072-P with the top vertical | 2.15 | 2.0 min |
> | J4/J5 moment, TT-3072-P | 209 N·m | 232 max |
> | Part end beyond nearest active cup, TT-3072-P | 489.5 mm | 500 max |
> | Cup centroid to center of gravity, TT-2026-S | 51 mm | 60 max |
> | Comb clearance (five tops) | 117 mm | 115 min |
> | Frame deflection at outermost cup | 0.73 mm | 1.0 max |
>
> The deflection figure uses my own estimate of the rail's torsional stiffness, because the crib list gives none. The cross rails sit at X ±390 to stop the main rails twisting.
>
> **What each person needs to know**
> - **Luis:** Sheet 4 is a second made part, two small manifold brackets. They need a little mill time beyond the plate booked for 02/23. ET-STD-011 does not give the ejector's vacuum port height, so slots in the brackets let the distributor line up with it at assembly.
> - **Luis:** The plate comes from the 25.4 blank because 18 plus the 4 mm pilot will not clean up from the 19.
> - **Kayla:** With no signal, suction is on. Zone B must be switched off before picking TT-2026-S or TT-2436-G. The load data is on sheet 2.
> - **Layla:** Non-silicone thread sealant and cable ties are not on the crib list, so they are not on the BOM.
>
> **To confirm before install on 03/09**
> 1. How long does anodizing take? The plate has to be back in time, and none of the documents gives a turnaround.
> 2. What current do the two ejectors draw? The crib list does not say, and the connector allows 2 A in total.
> 3. Does the robot's Ø10 air tube reach the tool? I assumed it pushes straight into the Y fitting, so there is no Ø10 tube on the BOM.
>
> I assumed the nipple and filter lengths, which affect only the fitted position. I dated DESIGNED 02/19/26, the due date. CHECKED, TOOLROOM and APPROVED are blank.
>
> Files are in output/:
> - ET-0417_revA_drawing_set.pdf
> - ET-0417_sh1_revA.dxf
> - ET-0417_sh2_revA.dxf
> - ET-0417_sh3_revA.dxf
> - ET-0417_sh4_revA.dxf
> - ET-0417_sh5_revA.dxf
> - ET-0417_calc_sheet_revA.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 20 minutes**. The tool's sizing, pick positions, load data and adapter plate drawing hold up. But the vacuum parts cannot be put together as drawn, and one tube is routed through a blocked slot, so the assembly drawing needs correcting.
  - Move both vacuum filter and distributor assemblies to the side where the generators' vacuum ports really are, and correct every assembly view, the notes and the matching CAD file. (1 hour 40 minutes)
  - Find a clear path for the tube to cup B1, then recheck the tube lengths and total in the routing notes, schematic, parts list and calculation sheet. (40 minutes)
- **2 hours 45 minutes** (counts). The plate drawing, cup layout, pick positions, load data and strength checks are sound. But the vacuum parts cannot be assembled as drawn, and one tube has no room where it is routed, so the fitters would be stopped.
  - Correct the two vacuum generators, drawn mirror-imaged, and move the filter, distributor and bracket to meet the real vacuum port, in every assembly view, the notes and the CAD file. (2 hours)
  - Find a clear path for the air tube to cup B1, now sent through a blocked rail slot, then correct the routing note, cut lengths, total tube quantity and vacuum figures. (45 minutes)
- **2 hours 45 minutes**. The adapter plate, cup layout, robot data and strength checks are usable. But the assembly drawing shows the vacuum parts connected at the wrong end, and one tube has no room, so the tool cannot be built as drawn.
  - Redraw the assembly with the vacuum generators the right way round, moving each filter, distributor and bracket to line up, in every view, the PDF and the CAD file. (2 hours)
  - Find a clear path for the long tube blocked by the bracket screws, then correct the routing note, tube lengths, parts list total and vacuum calculation. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The assembly drawing shows both vacuum generators mirror-imaged, so the vacuum filter and distributor line up with the compressed-air port. Mounted as the notes say, the vacuum port is at the opposite end, and the parts cannot be assembled as drawn. *(does not work)*
2. The routing note runs the tube to cup B1 through a rail slot already filled by the manifold bracket's screws and nuts. Only about 3 mm is left for an 8 mm tube, so it needs another path and its cut length rechecked. *(does not work)*

Slips that would do no harm:

1. A note in the calculation sheet says the parts with assumed sizes or positions total 0.6 kg. The parts it lists add up to about 1.03 kg. The tool's total mass and load results do not change. *(fact or figure)*

The verdict: The cup layout, holding force, robot loads, parts list and adapter plate are sound and meet the plant's rules. The assembly drawing needs correcting before build: both vacuum generators are drawn with their ports reversed, and one vacuum tube is routed through a blocked slot.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | One eight-cup, two-zone layout handles all six tops within every limit, backed by live calculations, an in-stock parts list and a machinable adapter plate sheet. | One fixed cup layout meets every load, spacing and vacuum limit for all six tops, using only stocked parts, with a complete adapter plate drawing. | One eight-cup, two-zone tool meets every load, cup and clearance limit for all six tops, using only in-stock parts and a complete, machinable adapter plate sheet. |
| What holds it back | Both vacuum generators are drawn mirror-imaged, so the filter and distributor meet the wrong port, and one tube route is blocked by bracket screws. | Both vacuum generators are drawn mirror-imaged, so the filter and distributor stack cannot connect as shown, and one tube route is blocked. | The vacuum generators are drawn mirror-imaged, so the filter and distributor do not meet the vacuum port, and one tube route is blocked. |
| Why this grade | The machinist, parts crib and robot programmer can each work from this package. The vacuum generator layout and one tube route need correcting before assembly, but that mainly moves stock parts and leaves the adapter plate unchanged. | The tool design, plate drawing, parts list and robot data are sound and usable. The mirrored vacuum generators and blocked tube need a drawing correction before assembly, but do not affect the plate being machined first. | The plate can be machined, parts pulled and the robot programmed from these sheets. The vacuum generator layout and one tube route need correcting before assembly, but the main plate, cup layout and load figures stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cup layout recomputed for all six tops (edge, hole and cutout gaps, centroid, 500 mm end rule, 115 comb clearance): matches sheet 5 and the Layout tab; all pass
- Holding force, actual S and leveler side load recomputed: match (lowest S is 2.15, TT-3072-P vertical; 60 N against 95 N)
- Part areas, CGs and inertias checked against TT-FAM-014: match
- Combined mass, J4/J5 moment (208.7 against 232 N·m) and inertias recomputed: match and pass
- Zone volumes, evacuation times (0.32 and 0.34 s) and air use (208 L/min): match and pass
- BOM crib numbers, quantities, availability and status checked against the crib list; screws, T-nuts and washers counted joint by joint: correct
- Screw engagements and stack heights (161 / 153 / 156) recomputed: correct
- Adapter plate checked against the CDS-14 flange figure (bolt pattern, dowel side, pilot h7, both view orientations) and DXF measurements against dimension text: correct
- Frame deflection formulas recomputed: arithmetic correct
- Ejector port orientation on sheet 1 checked against ET-STD-011 Fig. 4: ports are drawn on the wrong ends
- Tube routing on sheet 2 checked against the manifold bracket screws and slot depth: B1 path is blocked
- Title blocks checked: DESIGNED filled, CHECKED, TOOLROOM and APPROVED blank, five DXFs present

Inspector 2:

- Holding force, actual S and leveler side load recomputed for all six tops: match. Lowest S is 2.15 for TT-3072-P with the top vertical.
- Cup-to-edge, hole and cutout distances, cup centroid, end overhang and 115 comb clearance recomputed from TT-FAM-014 geometry: match (15 / 117 / 117 / 67 / 71.6 / 23.9 mm).
- Part CG, combined CG, J4/J5 and J6 moment and inertia formulas traced: correct and within limits. Highest J4/J5 moment is 208.7 against 232 N·m.
- Tool mass roll-up, crib unit masses, availability and status checked against the 02/09 crib list: 13.42 kg, no obsolete or short item.
- BOM quantities counted from the joints (T-nuts 48, screws, washers, fittings, tube 6.0 m): match.
- Zone volume, evacuation time (0.32 / 0.34 s), air use (208 L/min) and I/O count: correct.
- Stack heights 161 / 153 / 156, flange screw engagement 9.5, pilot 4 mm h7 and dowel 8 mm proud checked against CDS-14 and ES-27: correct.
- Adapter plate hole table compared with the DXF circle centers in both views, including mirroring and dowel side: match.
- DXF dimension text compared with measured geometry on sheets 1, 3, 4 and 5: all agree.
- Axis directions, zone labels and pick positions compared across sheets 1, 2, 5 and the workbook: consistent.
- Tube routing notes on sheet 2 compared with the frame layout and the rail slot section: the B1 route is blocked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing holding case is TT-3072-P held vertical by friction: 32.4 kg x (9.81 + 5.0) x 2.0 / 0.50 = 1,919 N (horizontal case only 960 N). Vertical requirement for the others: 2026-S 332 N, 2436-G 788 N, 2460-G 1,309 N, 2460-P 1,268 N, 3060-TZ 1,072 N.
   - The work **agrees**
2. Cups must be non-marking HNBR flat. Eight VC-1280 (Ø80, 258 N each) give 2,064 N, actual S 2.15 on TT-3072-P, and 12 are available. Six Ø80 (1,548 N) fail. Six VC-1295 (Ø95, 365 N each) give 2,190 N, S 2.28, and also pass, using all six in stock. NBR marks HPL, silicone is banned, and bellows cups drop too far when idle and fold in shear.
   - The work **agrees**
3. At least two zones are needed; no single fixed pattern meets every part. The 500 mm overhang rule on TT-3072-P puts the outer cup centers at |X| >= 414.5, which is off TT-2026-S and over the edge of TT-2436-G. So inner zone only on TT-2026-S and TT-2436-G, inner plus outer on the other four.
   - The work **agrees**
4. One layout that works with Ø80 cups (OD 86): X = ±220 and ±430, rows 280 apart (Y = ±140). Flange axis from racking edge, allowed range: 2026-S 298-314, 2436-G 298-362, 2460-G 298-362, 2460-P 298-358, 3072-P 314-432, 3060-TZ 298-328, X offset 0. Other layouts pass if they keep 115 mm from the racking edge, 10 mm cup margin, centroid within 60 mm of CG, and 500 mm overhang. Part CG from racking edge: 254, 304, 304, 299, 374, 294 mm in the same order.
   - The work **agrees**
5. Vacuum: one VE-15-NO per zone (suction ON with no power, check valve). With four Ø80 cups, about 2.2 m of Ø8 tube, distributor and filter, zone volume is about 0.20 L x 1.55 s/L = 0.31 s, within 0.5 s. Two use 208 L/min of the 300 available. Two VE-20 need 372 L/min and fail; VE-10 takes about 0.6 s and fails. Two ejectors use all 4 outputs and 2 inputs.
   - The work **agrees**
6. Wrist limits after ES-27: 51 kg total (85 % of 60), so the tool may weigh at most 18.6 kg; J4/J5 232 N·m and 24 kg·m²; J6 120 N·m and 14.4 kg·m². A typical design is about 12 kg: 44 kg total, about 200 N·m on J5 with the top vertical and (g + a), about 14 kg·m² on J5 and 11.4 kg·m² on J6, all with TT-3072-P.
   - The work **agrees**
7. Leveler LC-14-25 on LB-40B brackets: side load on TT-3072-P is 60 N per cup with eight cups (80 N with six) against 95 N. LC-10-15 fails at 40 N. Press down 8 mm is within half the 25 mm stroke. With a 15 mm plate and one 40 mm rail layer, flange to gripped face is about 145 mm (158 mm free), above the 140 mm minimum.
   - The work **agrees**
8. Adapter plate: 6061-T6, at least 15 mm thick, Ø63 h7 pilot 3 to 5 mm high, six M8 clearance holes on Ø100 starting at 30° from +X, Ø8 H7 dowel hole at 0° on Ø100, clear anodized. Screw length and counterbore must leave 8 to 12 mm in the flange with a 2.5 mm wedge-lock washer, for example M8x20 with 6.5 mm left under the counterbore giving 11 mm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
