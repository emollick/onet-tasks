# Design the Building C meter shop lighting

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21954

> **O\*NET task:** Design electrical systems, such as lighting systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design lighting for a converted water district shop building and deliver a finished lighting plan sheet with schedules, controls and circuiting, plus the updated panel schedule. |
|:---|:---|
| Employer (invented) | Tujunga Wash Municipal Water District, Los Angeles, CA |
| To hand over | 24x36 lighting plan sheet (DXF and PDF) and updated Excel panel schedule |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 17 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Chavez, Senior Electrical Engineer  
> **To:** Dmitri Hamilton  
> **Date:** Thursday, August 13, 2026, 11:47 AM  
> **Subject:** Bldg C meter shop, need the lighting design (E-2.1)
>
> Dmitri,
>
> Between meetings so this is quick. Building C is yours for lighting. The architect's background came in and the old warehouse fixtures all go out under E-1.1 (Elijah has that one), so you're designing new lighting for the whole building: all nine rooms, plus the outside lights at the three exterior doors.
>
> Pick and lay out the fixtures, work out the footcandles and the watts, then do controls, exits and battery units, and circuit it all to LP-C. Section 5 of our standards has the targets and the rules. Fixtures come off the approved list. Homer walked the building Tuesday and his email covers the panel and mounting heights.
>
> What I need back:
>
> 1. Sheet E-2.1, the lighting plan with its schedules and tables. Start from the background DXF, the title block is already in the E-2.1 layout. Send me the DXF and a 24x36 PDF plotted to scale.
> 2. The LP-C panel schedule, updated, in the same Excel file.
>
> Everything goes on the one sheet please, no separate calc package. I'm checking it Wednesday morning and then it goes to Samuel Singh for the permit set, so it has to be finished, not a draft for me to mark up. Put your initials in Drawn By and leave Checked By and the seal blank for me.
>
> No demo, no receptacles and no bench task lights on this sheet.
>
> Thanks, running to the budget thing.
>
> Latoya
>
> Attached:
> - C2611_BldgC_Background.dxf (and .pdf)
> - C2611_Room_Data.xlsx (T24 allowances on the second tab)
> - Eng_Standards_Sec5_Lighting_Rev4.docx
> - Approved_Luminaires_2026.pdf
> - LP-C_Panel_Schedule.xlsx
> - Alvarez_site_walk_2026-08-11.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Alvarez\_site\_walk\_2026-08-11.eml](inputs/Alvarez_site_walk_2026-08-11.eml) · email, 2 KB
- [Approved\_Luminaires\_2026.pdf](inputs/Approved_Luminaires_2026.pdf) · PDF, 24 KB
- [C2611\_BldgC\_Background.dxf](inputs/C2611_BldgC_Background.dxf) · CAD drawing (DXF), 149 KB
- [C2611\_BldgC\_Background.pdf](inputs/C2611_BldgC_Background.pdf) · PDF, 182 KB
- [C2611\_Room\_Data.xlsx](inputs/C2611_Room_Data.xlsx) · Excel workbook, 9 KB
- [Eng\_Standards\_Sec5\_Lighting\_Rev4.docx](inputs/Eng_Standards_Sec5_Lighting_Rev4.docx) · Word document, 40 KB
- [LP-C\_Panel\_Schedule.xlsx](inputs/LP-C_Panel_Schedule.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [C2611\_E-2.1\_Lighting\_Plan.dxf](output/C2611_E-2.1_Lighting_Plan.dxf) · CAD drawing (DXF), 387 KB
- [C2611\_E-2.1\_Lighting\_Plan.pdf](output/C2611_E-2.1_Lighting_Plan.pdf) · PDF, 2.5 MB
- [LP-C\_Panel\_Schedule.xlsx](output/LP-C_Panel_Schedule.xlsx) · Excel workbook, 9 KB

C2611\_E-2.1\_Lighting\_Plan.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="C2611_E-2.1_Lighting_Plan.dxf, page 1" width="420"></a>

C2611\_E-2.1\_Lighting\_Plan.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="C2611_E-2.1_Lighting_Plan.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> Sheet E-2.1 is finished, as the DXF and a 24x36 PDF plotted at 1/4" = 1'-0", and the LP-C schedule is updated in the same Excel file. My initials are in Drawn By. Checked By and the seal are blank.
>
> **Lighting**
>
> | Room | Luminaires | Calc fc | Target fc |
> |---|---|---|---|
> | 101 Meter shop | 14 C90 | 51.2 | 50 |
> | 102 Parts storage | 6 D90 | 21.7 | 20 |
> | 103 Supervisors | 6 A30 | 42.8 | 40 |
> | 104 Crew / break | 6 A30 | 36.3 | 30 |
> | 105 Corridor | 3 B20 | 11.3 | 10 |
> | 106 Restroom / lockers | 8 F10 | 17.8 | 15 |
> | 107 Electrical | 2 E35 | 22.5 | 20 |
> | 108 Electronics bench | 10 A30 | 58.3 | 50 |
> | 109 Instrument storage | 2 E35 | 22.5 | 20 |
>
> - **Power:** The building total is 1,954 W against an allowance of 2,224.8 W. Rooms 107 and 109 run over their own allowances, which Section 5.5 permits.
> - **Daylight:** Only 108 reaches the 75 W trigger. It has two dimmed zones on one photosensor.
>
> **Circuits**
>
> | Ckt | Serves | VA |
> |---|---|---|
> | 1 and 3 | Meter shop, alternating luminaires | 420 and 426 |
> | 5 | 102 | 375 |
> | 9 | 103 to 109 | 745 |
> | 11 | Exterior, through TC-1 | 78 |
>
> - Circuits 13 and 15 stay spare, and 7 is untouched.
> - The phases are within 4.2% of average. Panel demand drops from 47.2 A to 43.4 A.
>
> **Please check these**
> 1. **Room 109:** It has shelves on one wall and no aisles, so I left off the 0.70 shelving factor. If you want it applied, change the two E35s to E55s in the same spots. That gives 24.8 fc and adds 30 W.
> 2. **Meter shop:** 51.2 fc is only 2% over target. Two rows of seven keep the fixtures clear of the monorail and the room under its own allowance.
> 3. **Circuit 11:** Each W30-EM needs an unswitched hot from the line side of TC-1, or its battery sits uncharged while the clock is off. The sheet shows 3 #12 plus ground. The clock itself is not changed.
> 4. **My assumptions:** The standards don't give exit sign height (7'-6" to bottom) or wall control height (4'-0" to top of box), so I set both. The sheet date is 8/13/2026, so change it if you want the issue date.
>
> I moved some room names, door numbers, equipment labels and one EXIT mark so they read clear of the new work. No architectural linework or ceiling grid moved. The background is screened, and the DXF is set to plot with monochrome.ctb.
>
> Files are in output/:
> - C2611_E-2.1_Lighting_Plan.dxf
> - C2611_E-2.1_Lighting_Plan.pdf
> - LP-C_Panel_Schedule.xlsx
>
> Dmitri

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 0 |
| Without it | 25 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The design, calculations, schedules and panel file are complete and usable. But the drawing tells installers to run too few wires in the main shop and seals one controller out of reach, so two quick corrections come first.
  - Mark the correct number of wires between the lights in both meter shop rows, since the sheet's default of two is too few, then reissue the drawing and PDF. (15 minutes)
  - Move the restroom lighting controller above the corridor's lift-out ceiling, or call for an access panel, so it is not sealed above solid plasterboard. (10 minutes)
- **25 minutes** (counts). The layout, light levels, power totals, controls and panel schedule are complete and sound. But the sheet goes into a permit set, and as drawn it seals a controller above a solid ceiling and understates some wiring.
  - Move the restroom lighting controller above the corridor's lift-out ceiling, or call for an access panel, so it is not sealed above solid gypsum board; then reissue the drawing files. (12 minutes)
  - Mark the correct number of wires along both rows of meter shop lights, and correct the three-wire flags in the electrical room. (13 minutes)
- **27 minutes**. The layout, light levels, power totals and panel schedule are sound and complete. Two small drawing faults could mislead installers: a controller sealed in a ceiling, and too few wires shown in the meter shop.
  - Move the restroom lighting controller above the corridor's lift-out ceiling, or call for an access panel, so it is not sealed behind solid plasterboard. (12 minutes)
  - Mark the correct number of wires between the lights in both meter shop rows, then reissue the drawing file and the PDF. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In the meter shop, wiring between the high-bay lights has no wire count, so the sheet's own notes make it two wires plus ground. The rows carry two circuits and mostly need four or five wires plus ground. *(missing)*
2. The restroom's lighting controller (RC-5) is placed above a solid gypsum board ceiling with no access panel called for. It would be sealed in and unserviceable; it needs a panel or a spot above the corridor's lift-out ceiling. *(reasoning or advice)*

Slips that would do no harm:

1. In the electrical room, the three-wire note is flagged past the battery light where the note says to stop, and the run from the switch is unflagged. Both stretches need three wires; other notes make the intent clear. *(wording)*

The verdict: A complete, well-coordinated lighting sheet and panel schedule: light levels, wattage, controls, exit lighting and circuit loads all check out. Before permit it needs wire counts along the meter shop light rows and access to the controller above the restroom's solid ceiling.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every room's fixtures, light levels, watts, controls and circuits are worked out to the office standards and agree across plan, tables and panel schedule. | All nine rooms meet their light targets within the power limit, with consistent tables, tags, controls and panel loads on one complete sheet. | Light levels, watts, controls, exits, battery units and circuits all meet the District standards and agree across the plan, tables and panel schedule. |
| What holds it back | Meter shop fixture rows lack wire counts, so the default note under-wires them, and the restroom controller sits sealed above a solid ceiling. | Meter shop light rows lack wire counts, so the notes call for too few wires, and the restroom controller is sealed above a solid ceiling. | Meter shop light rows carry two circuits but show no wire count, so the default note tells the crew to pull too few wires. |
| Why this grade | A complete, coordinated sheet whose calculations and panel loads hold up and which follows nearly every office rule. The two real faults are quick corrections at the engineer's check; most drafters would leave more to fix. | A complete, carefully calculated lighting sheet and panel schedule that follow the office standards closely. Two real installation errors need correcting before permit, but each is a quick note or a small move, not a redesign. | A complete, well-coordinated sheet with sound calculations and a correct panel schedule. The missing wire counts in the shop and a controller sealed above a hard ceiling need fixing before permit, but both are quick notes, not redesign. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The design, calculations and panel schedule are complete and follow the standards. Two small drawing corrections are needed before permit, because one controller would be sealed above a solid ceiling and two light rows lack wire counts.
  - Move the restroom lighting controller above the corridor's lift-out ceiling, or show an access panel, correct the mounting note, and replot the sheet. (12 minutes)
  - Mark the wire counts along both meter shop light rows: four wires plus ground in the south row, five plus ground in the north. (5 minutes)
- **25 minutes** (counts). The design, light levels, power totals and panel schedule are complete and usable. But one controller would be sealed above a solid ceiling, and the meter shop rows read as having too few wires. Both are quick drawing fixes before permit.
  - Move the restroom lighting controller (RC-5) above the corridor's lift-out ceiling, or show an access panel, then adjust its wiring and mounting note and replot the sheet. (15 minutes)
  - Mark the wire counts along both rows of meter shop lights: four wires plus ground in the south row, five plus ground in the north. (10 minutes)
- **25 minutes**. The lighting design, calculations and panel schedule are sound and complete. But this goes into a permit set, and two small spots would misdirect installers: an unreachable controller and shop wiring that reads as too few wires.
  - Move the restroom lighting controller above the corridor's lift-out ceiling, or show an access panel, so electricians can reach it; then reissue the drawing and PDF. (15 minutes)
  - Label the wiring along both meter shop light rows with the right wire counts, four in the south row and five in the north, plus ground. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In the meter shop, the wiring between lights in both rows has no wire count, so the sheet's default means two wires plus ground. The alternating circuits need four wires in the south row and five in the north row. *(missing)*
2. The restroom's lighting controller (RC-5) is placed above a solid gypsum ceiling with no access panel shown. Electricians could not reach it for service. It needs a panel or a spot above the corridor's lift-out ceiling. *(does not work)*

The verdict: A thorough, nearly finished lighting sheet: light levels, power, exits, controls and panel loads all check out. Before it goes for permit, it needs wire counts on the meter shop rows and a reachable location for the restroom's lighting controller.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | All nine rooms meet their light targets within the power limit, and the plan, schedules, controls and panel loads agree with each other. | One complete, coordinated sheet where layout, footcandles, watts, controls, circuits and panel schedule all agree and follow the office standards. | All nine rooms and the exterior are fully designed on one sheet, with light levels, watts, controls and panel loads that agree with each other. |
| What holds it back | Wire counts are missing between the meter shop lights, and the restroom controller sits above a solid ceiling with no access panel. | Meter shop rows lack conductor counts between fixtures, and the restroom controller sits above hard ceiling with no access panel. | Meter shop rows lack conductor counts, so the default note gives too few wires, and the restroom controller sits above solid gypsum without access. |
| Why this grade | A complete, consistent sheet that follows the office standards and openly flags its judgment calls. The two real mistakes are quick corrections at the engineer's check, and most professionals would leave more to fix on a job this size. | Everything requested is there, the numbers hold together, and judgment calls are flagged for the checker. Two installation details need a quick correction before permit, but neither upsets the design. | A complete, coordinated sheet that meets the light, power and emergency rules and flags its judgment calls honestly. Two installation errors need correcting before permit, but both are quick fixes that leave the design intact. |

<details>
<summary>1 report that did not hold when checked</summary>

- Room 109 Instrument Storage is figured without the 0.70 shelving factor and is shown as 22.5 fc, 113% of target. Standards 5.3 applies the factor to shelved storage rooms and makes no exception for shelves on one wall or rooms without aisles. With the factor, the two E35s fall below the 20 fc target. The room needs two E55s, or equivalent. The sheet, circuit 9 and the panel schedule would then change too.
  - Dropped: Room data calls out obstructing shelving only in 102; 109 has one wall of shelves. The choice is defensible and disclosed on sheet and in message, with a fix.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated RCR, interpolated CU, LLF and footcandles for all nine rooms: every figure matches the sheet, and all fall within 100-130% of target.
- Rebuilt the installed watts (1,954 W) and the Title 24 allowance (2,224.8 W) room by room: both match, and the building complies.
- Counted the luminaire, exit sign and control blocks in the DXF against the luminaire, room, control and device schedules: all quantities match.
- Checked catalog numbers, lumens, watts and mounting heights against the approved list and the site-walk email: correct.
- Measured lay-in fixture positions against the ceiling grid, diffusers, grilles and sprinkler heads: all sit in full modules, correctly oriented and clear.
- Checked fixture spacing and wall offsets against the spacing criteria and Section 5.4, including aisle centring in 102 and the 18 in. monorail clearance: all pass.
- Checked daylight zones from window geometry: 103 is 46/46 W, 104 is 69/69 W and 108 is 115/115 W, so only 108 needs a photosensor, as shown.
- Walked the egress path: every interior point is within 15 ft of a battery unit. Rooms 106 and 107 each have one, and exit signs are at all four marks.
- Checked sensor coverage in 101, 102, 105, 106 and 108: each room is fully covered. DIM, OSW and S locations are at the correct entrances and latch sides.
- Summed circuit VA from the luminaire tags: ckt 1 = 420, ckt 3 = 426, ckt 5 = 375, ckt 9 = 745, ckt 11 = 78. These match the sheet and the panel schedule.
- Recalculated the panel: phases A 11,540, B 11,061 and C 10,643 VA, demand 43.4 A (was 47.2 A). Formulas are intact, ckt 7 is unchanged and ckts 13 and 15 stay spare.
- Checked conductor counts, homeruns, the unswitched feeds for battery units and exit signs, and the TC-1 line-side tap: consistent.
- Checked the plot: 24x36 sheet, viewport at 1/4 in. = 1 ft, smallest text at least 3/32 in., DH in Drawn By, and Checked By and seal blank.
- Compared the DXF with the background: only labels and one EXIT mark were moved, as the message says. Walls, doors and grid are unchanged.
- Room 109 without the 0.70 shelving factor: treated as a judgment call, since it has shelves on one wall and no aisles. It is stated on the sheet and in the message, and the E55 alternative (24.8 fc, +30 W) calculates correctly.

Inspector 2:

- Recalculated RCR, interpolated CU, LLF and fc for all nine rooms: the arithmetic matches the table. Only the factor used for room 109 is in question.
- Installed watts (1,954 W) and T24 allowance (2,224.8 W) recomputed: both correct.
- Counted luminaires, exit signs and control devices from the DXF blocks and tags: they match the luminaire, control and device schedules.
- Circuit loads summed from the tags (420, 426, 375, 745, 78 VA): they match the sheet and the panel schedule.
- Panel schedule formulas, phase balance (+4.1% / -4.0%) and demand (47.2 A before, 43.4 A after): correct.
- Spacing criteria, wall offsets, full grid modules, and clearance from diffusers, sprinklers and the monorail measured from DXF coordinates: all pass.
- Daylight zones and the 75 W trigger checked for 103, 104 and 108: correct. Only 108 needs a photosensor.
- Battery unit coverage within 15 ft along the egress path, and OSH/OSC coverage radii: pass.
- Catalog numbers, lumens, watts and mounting heights checked against the approved list, room data and site walk email: correct.
- Background compared with the original DXF: only labels and one EXIT mark moved, as the message says. Viewport is 1:48, the PDF is 24x36, and text is at least 3/32 in.
- Conductor counts checked against the circuits on each run: the meter shop rows are not labelled.
- RC mounting note checked against ceiling types: RC-5 falls above a hard gypsum ceiling.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Layouts may vary; every room must calculate to 100-130% of its Section 5.2 target. RCR and interpolated CU from the files: 101 3.11/0.731 (Type C); 102 5.35/0.619 (D); 103 4.18/0.686 (A); 104 3.71/0.726 (A); 105 8.91/0.424 (B); 106 6.88/0.566 (F); 107 and 109 7.36/0.426 (E); 108 3.85/0.713 (A). LLF 0.85 finished ceilings, 0.80 open; 102 takes a further 0.70.
   - The work **agrees**
2. One verified set that meets targets, spacing and grid: 101 12-C120 58.5 fc; 102 6-D90 (3 per aisle) 21.7 fc; 103 6-A30 42.8 fc; 104 4-A40 32.2 fc; 105 3-B20 11.3 fc; 106 8-F10 17.8 fc; 107 2-E35 22.5 fc; 108 8-A40 62.2 fc; 109 2-E35 22.5 fc. Others also work, e.g. 14-C90 in 101 (51.2 fc) or 10-D60 in 102 (24.1 fc).
   - The work **differs, and the work is right**: Uses 14 C90, 6 A30 in 104, 10 A30 in 108; all rooms calculate 102-121% and meet spacing.
3. Title 24 building allowance = sum of area x W/sq ft = 2,224.8 W. The set above totals 2,078 W (0.55 W/sq ft over 3,786.75 sq ft), so it complies. Rooms 101, 107 and 109 exceed their own room allowance, which Section 5.5 permits. Exit signs and exterior lights are excluded.
   - The work **differs, and the work is right**: Same 2,224.8 W allowance; its different layout correctly totals 1,954 W, and only 107 and 109 exceed theirs.
4. Daylight control follows the 75 W per zone test with a 7 ft head height (primary 0-7 ft, secondary 7-14 ft). In 108 with 8-A40 in two columns, each zone is 124 W, so both are separate zones on a photosensor. 103 with 6-A30 in 2 columns (46 W per zone) and 104 with 4-A40 (62 W per zone) need none; other choices, such as 4-A50 in 103 at 80 W primary, would.
   - The work **agrees**
5. Egress: four exit signs (inside 101A, shop side of 101B, storage side of 102A, inside 105A); battery units within 15 ft of all points on the marked path in 101, 102 and 105, plus at least one each in 106 and 107. W30-EM at doors 101A and 105A at 9'-0", W30 north of roll-up 101C at 10'-0". Room 107 has a manual switch only, no occupancy shutoff.
   - The work **agrees**
6. Circuits: reuse LP-C 1, 3, 5, 9 and 11 (old lighting removed); 11 is exterior through TC-1, 78 VA; keep 7 (yard poles, 680 VA) and spares 13 and 15. Shop is split over at least two circuits with alternate luminaires; each other room is on one circuit.
   - The work **agrees**
7. Panel check with the set above and 4 exit signs at 3 W: ckt 1 storage 375, ckts 3 and 5 shop 480 and 486, ckt 9 rooms 103-109 749, ckt 11 exterior 78 VA. Phases A 11,495, B 11,119, C 10,754 VA; spread 6.7% of average (limit 10%). Total connected 33,368 VA, 40.1 A; demand with lighting at 125% 36,255 VA, 43.6 A on the 100 A main.
   - The work **differs, and the work is right**: Different layout and circuit order; phases 11,540/11,061/10,643 VA and 43.4 A demand add up correctly, within 10%.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
