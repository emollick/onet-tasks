# Model a modular classroom building for customer approval

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architects, Except Landscape and Naval](../README.md) › everyday assignment for O\*NET task 20488

> **O\*NET task:** Create three-dimensional or interactive representations of designs, using computer-assisted design software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a measured 3D model of a seven-module classroom building, an offline browser viewer and eight view sheets for a school board's approval vote. |
|:---|:---|
| Employer (invented) | Agua Fria Modular Structures, Inc. (modular building manufacturer), Phoenix, AZ |
| To hand over | 3D model (GLB or IFC), offline HTML viewer and 8-page 11x17 PDF of views |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: 30 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 82 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charles Bailey, Director of Design, Agua Fria Modular Structures  
> **To:** Sergio Young  
> **Date:** Monday, January 12, 2026, 8:10 a.m.  
> **Subject:** 25-118 Building D: customer approval model, due Thursday noon
>
> Sergio,
>
> Build the customer approval model for 25-118, the three-classroom building for Palo Brea Prep. Their board votes on it January 22. Natalie Morris will run the model herself, on her own laptop, with no network.
>
> Work from Rev 1 only. The PDF set, the DXF and the schedules are attached, and they agree with each other. AFM-MS-04 is attached as well. Follow it to the letter: file names, object names, views, viewer controls, sun.
>
> I want three files:
>
> 1. The model, as .glb or .ifc.
> 2. The viewer, as a single .html file that runs offline.
> 3. The view sheets, as an 11x17 PDF. Eight pages: View 1 in both color schemes, then Views 2 through 7 in Scheme A.
>
> Read Natalie's email. She asks for two things with the roof off, room names and the wheelchair route from the bottom of the ramp to the restroom doors. Both go in the viewer and on the View 6 sheet.
>
> Be precise about the following:
>
> - Every dimension comes off the drawings. I will measure the model against the set before it leaves the building.
> - Jerry Valdez opens the same model in the plant. The seven modules must separate cleanly at the mate lines, with nothing from one module left attached to the next.
> - D102 is opposite hand. Doors, windows, heat pump and furniture all mirror.
> - Both schemes use the RGB values in the finish schedule. Do not adjust them to look better on your screen.
> - This goes to people who do not read plans. The classroom view in particular has to look like a room they would put children in.
>
> I need all three by noon Thursday, January 15. Diana Chavez sends them to the school that afternoon.
>
> Charles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [25-118\_Approval-Set\_R1.pdf](inputs/25-118_Approval-Set_R1.pdf) · PDF, 69 KB
- [25-118\_Building-D\_R1.dxf](inputs/25-118_Building-D_R1.dxf) · CAD drawing (DXF), 807 KB
- [25-118\_Schedules\_R1.xlsx](inputs/25-118_Schedules_R1.xlsx) · Excel workbook, 16 KB
- [AFM-MS-04\_Approval-Models\_RevC.docx](inputs/AFM-MS-04_Approval-Models_RevC.docx) · Word document, 40 KB
- [RE\_25-118\_Building-D\_model-for-our-board.eml](inputs/RE_25-118_Building-D_model-for-our-board.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [25-118\_Model\_R1.glb](output/25-118_Model_R1.glb) · GLB file, 2.5 MB
- [25-118\_Viewer\_R1.html](output/25-118_Viewer_R1.html) · web page, 3.0 MB
- [25-118\_Views\_R1.pdf](output/25-118_Views_R1.pdf) · PDF, 9.4 MB

25-118\_Viewer\_R1.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="25-118_Viewer_R1.html, page 1" width="420"></a>

25-118\_Views\_R1.pdf (the first 4 of 8 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="25-118_Views_R1.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="25-118_Views_R1.pdf, page 2" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="25-118_Views_R1.pdf, page 3" width="420"></a> <a href="preview/5.webp"><img src="preview/5.webp" alt="25-118_Views_R1.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Charles,
>
> The three files for 25-118 are ready: the model, the viewer and the eight view sheets, all from Rev 1. There is one thing to settle before Diana sends them.
>
> **Door width on the wheelchair route.** The schedule makes 3'-0" the opening size, with 2" frames. That leaves 32" between frames, and about 30" clear with the door open 90 degrees. The ADA minimum is 32" clear. This affects doors 104, 105 and 106, the route Mr. Spencer will ask about. If 3'-0" is really the leaf size, the schedule note should say so. I modeled the doors as drawn.
>
> **Checked against the set**
> - **Dimensions:** I compared the finished model with the DXF and schedules on 338 points, and all agree. They cover walls, openings, door swings, heights, equipment, all 153 furniture pieces and every scheduled RGB.
> - **Modules:** All seven stop exactly at the mate lines, with nothing crossing.
> - **D102:** Doors, windows, HP-2 and furniture match the mirrored plan.
> - **Viewer:** I tested every button, plus mouse and touch, in Chrome with the network off. I could not test it in Edge or on a Windows laptop, so Natalie should open it on hers before January 22.
>
> **Choices to know about**
> - **Added group:** AFM-MS-04 has no group for plumbing fixtures, so I added `M3_Fixtures`. It holds the toilets, lavatories, mop sink, Panel D and the workroom counter.
> - **Schemes in the model:** It opens in Scheme A. Scheme B is stored as a material variant, which some programs ignore, so Jerry may see only A.
> - **Color in shade:** Finish colors are straight from the schedule. At 10:00 a.m. the canopy shades the front wall, so the siding looks darker there. The east wall shows it in sun.
> - **Unscheduled colors:** I picked neutral colors for the ground, walks, trees, glass, plumbing fixtures and table legs.
> - **Doors in the viewer:** They swing open when the roof comes off, so the route reads clearly.
> - **Sheet date:** The strips say 15 Jan 2026, with the set date under the revision.
>
> Files are in output/:
> - 25-118_Model_R1.glb
> - 25-118_Viewer_R1.html
> - 25-118_Views_R1.pdf
>
> Sergio

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 0 |
| Without it | 30 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Sizes, names, colors, room labels and wheelchair route match the drawings, and the viewer runs offline. One picture gives the neighboring building too much space, but the new building's front still reads clearly and other views cover the rest.
- **30 minutes** (counts). The model, room names, wheelchair route and module separation look sound. But one required picture for the board is dominated by a blank grey block that hides part of the new building, against the company's written standard.
  - Move the View 2 camera so the whole new building and ramp show clearly beside the existing one, then update the viewer button and reprint that sheet. (30 minutes)
- **35 minutes**. The model matches the drawings where checked, and the other seven sheets do their job. But View 2, which the board will see in print, is mostly a blank grey block hiding part of the new building.
  - Move the View 2 camera so the whole new building and ramp show beside the existing one, then update the viewer button and reprint that sheet. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. View 2 should show the whole new building with the existing one beside it. The camera sits behind the existing building, so a large grey block dominates the picture and hides the new building's lower west end. A tree also covers the ramp's lower end. *(layout or craft)*

The verdict: The model matches the drawings in size, openings, furniture, colors and module splits, and the room names and wheelchair route are clear. One picture, the front from above, is badly aimed: the neighboring building blocks part of the new one.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A true-size model with seven cleanly separated modules, driving a simple offline viewer that shows room names and the wheelchair route clearly. | The model matches the drawings closely, splits cleanly into seven modules, and runs offline with clear room names and wheelchair route. | The model matches the drawings foot for foot, splits cleanly into seven modules, and runs in a simple offline viewer. |
| What holds it back | View 2 is badly framed: the grey existing building dominates the picture and hides the lower west end of the new one. | View 2 is badly framed: the plain grey existing building dominates and hides part of the new building, and a tree covers the ramp's end. | View 2 is badly framed: a big grey block of the existing building dominates and hides part of the new one. |
| Why this grade | All three files work and follow the company standard closely. Module sizes check out, and color, roof and module switches run offline. One poorly framed picture needs a new camera position, but the board could still use everything. | All three files work, follow the company standard and agree with the drawings where checked. The board can switch colors, lift the roof and see the wheelchair route. One of eight pictures is poorly framed and should be re-shot. | All three files work and follow the drawings and company standard closely, including room names and the wheelchair route. One of seven views is poorly composed and should be reshot, and the exteriors look plain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The model, viewer and other seven sheets can go to the school. But View 2, which the board will see projected and printed, is dominated by a blank grey block hiding part of the building they are voting on.
  - Move the View 2 camera so the whole new building shows with the existing one beside it, then update the viewer button and reprint that sheet. (30 minutes)
- **40 minutes** (counts). The model, viewer and other seven sheets can go to the school. But one board picture is mostly a blank grey block hiding part of the building, and the wheelchair door warning leaves out the classrooms.
  - Move the camera for View 2 so the grey existing building no longer hides part of the new one, then update the viewer and reprint that sheet. (30 minutes)
  - Widen the door-width warning to all eight doors, including the three classroom entrances, and confirm whether 3'-0" means the door itself or the opening. (10 minutes)
- **45 minutes**. The model, viewer and other seven sheets do what was asked. One picture the board will print is dominated by a blank grey block, and the door width question covers more doors than the message says.
  - Move the View 2 camera so the grey existing building no longer blocks the new one, then update the viewer button and reprint that sheet. (35 minutes)
  - Confirm whether 3'-0" is the door opening or the door itself, for all eight doors including the classroom entrances, before the school sees the wheelchair route. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. View 2, on the sheet and in the viewer, looks over the existing building, so a blank grey block dominates the picture and hides the lower west end of the new building. The company standard requires the whole new building, with the existing one beside it. *(layout or craft)*
2. The message warns that only doors 104, 105 and 106 may be too narrow for a wheelchair. All eight doors are the same size, so the three classroom entrances have the same shortfall and should be in the warning. *(reasoning or advice)*

The verdict: The model matches the drawings closely, separates cleanly into seven modules, and the offline viewer works. But one required picture hides part of the new building behind the old one, and the door-width warning leaves out the classroom entrances.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The model matches the drawings, splits cleanly into seven modules, and runs in a simple offline viewer with room names and the wheelchair route. | An accurate, correctly named model that splits cleanly into seven modules, with a simple offline viewer showing room names and the wheelchair route. | It delivers a precise, correctly grouped model and a simple offline viewer with clear room names and an obvious wheelchair route. |
| What holds it back | View 2 looks across the existing building, so a blank grey block dominates and hides the lower west end of the new one. | View 2 is dominated by the blank grey existing building, which hides part of the new building the board is voting on. | View 2 is dominated by a blank grey block that hides part of the new building, on the sheet and in the viewer. |
| Why this grade | All three files work and follow the company standard closely, with dimensions true to the drawings. One poorly aimed view and an incomplete door-width warning need quick fixes, but most professionals would deliver less. | All three files follow the drawings and the company standard closely, and the board can use them. One badly aimed picture needs redoing, and the useful door-width warning should also cover the classroom doors. | All three files work and follow the drawings and company standard closely, and the message flags a real door-width problem. One of seven views is badly framed and the door warning is incomplete, but both are quick fixes. |

<details>
<summary>1 report that did not hold when checked</summary>

- The mop sink in D107 is not where the DXF draws it, so the statement that everything checked, including equipment, agrees with the DXF is not strictly true. The model uses the scheduled 24 x 24 size pushed tight into the corner.
  - Dropped: Schedule says 24 x 24 in the southeast corner, and the model does exactly that. The DXF outline is 25.2 in wide, a drafting quirk.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Deliverables: all three files present with the names AFM-MS-04 requires. The viewer is 3.2 MB. The PDF is 8 pages at 17 x 11 in, in the order asked, with every strip field present.
- GLB geometry: parsed every mesh, converted to inches and compared with the DXF and schedules. Walls, openings, heights, roof slope, parapet, canopy, deck, stairs, ramp, guards, heat pumps, gutter, site and Building C agree. The one difference found is the D107 mop sink.
- Furniture: 153 pieces counted, positions match A1.2, and D102 is correctly mirrored east-west.
- Doors: hinge side and swing of all 8 leaves match the schedule.
- Module split: bounds of M1 to M7 stop exactly at 14 ft multiples, with only the drawn 6 in roof overhang at the two ends.
- Colors: every scheduled RGB in both schemes matches the base color in the GLB.
- Sun: the vector gives about 41 degrees altitude and 124 degrees azimuth, correct for Phoenix at 10:00 a.m. MST on 21 March.
- Viewer in Chrome with the network off: opened on View 1. All seven views, color scheme, roof, modules (6 ft gap), labels, route, mouse orbit and wheel zoom work, with no outside requests. Touch was not exercised.
- Camera positions: eye heights of Views 1 to 5 checked against AFM-MS-04 section 6, and all agree.
- View sheets: looked at all 8 page images. View 2 does not show the whole building.
- Door clearance arithmetic in the message: 36 in opening less two 2 in frames is 32 in, and about 30 in clear with the leaf open. Correct, but it applies to more doors than the message lists.

Inspector 2:

- Parsed the GLB and measured every mesh in feet against the PDF set, DXF and schedules. Module lines, walls, partitions, doors, windows, roof slope, canopy, columns, deck, stairs, ramp, guards, heat pumps, fixtures and site all agree.
- Module separation: every M1 to M7 mesh stops exactly at its 14 ft mate line, and nothing crosses.
- D102 opposite hand: door 102, windows, HP-2 at 57'-3" and all furniture mirror correctly. There are 51 furniture pieces per room, 153 in total.
- Door hinges and swings for 101 to 108 match the door schedule.
- All scheduled RGB values for Schemes A and B and the interior match the material base colours. Scheme B is present as a material variant.
- Sun vector is about 41 degrees altitude and 124 degrees azimuth, which is right for Phoenix, 21 March, 10:00 a.m. MST.
- Viewer run offline in Chromium: no outside requests and no errors, 3.2 MB, opens on View 1, and the embedded GLB is identical to the delivered one.
- Viewer controls: all 7 view buttons, scheme, roof, apart, mouse orbit, pan and zoom, and one-finger and pinch touch all work.
- Room names and the wheelchair route (bottom landing to doors 105 and 106) are present in the viewer and on the View 6 sheet.
- PDF: 8 pages at 11x17 landscape, in the right order and schemes, with the title strip complete on each.
- View set-ups checked against AFM-MS-04 section 6: eye heights are right, but View 2 does not show the whole building.
- Door clear-width arithmetic in the message (36 in less two 2 in frames gives 32 in, about 30 in clear) is right, but the list of affected doors is short.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Footprint is 98'-0" x 32'-0" (29.87 m x 9.75 m, 3,136 sq ft) in seven 14'-0" x 32'-0" modules, M1 to M7 from west to east, split at 14'-0" mate lines (A1.1, Modules tab). With 6'-0" gaps apart, 98 + 6 x 6 = 134'-0" overall wall to wall.
   - The work **agrees**
2. Heights above finish floor: grade -2'-6", ceiling 9'-0", beam bottom 8'-6", canopy at wall 10'-0" and 9'-7 1/2" at its outer edge (1/2:12 over 9'-0"), roof 11'-0" at the front wall and 10'-4" at the rear wall (1/4:12 over 32'-0"), parapet 12'-0", entry panel 14'-0", which is 16'-6" above grade (A2.1, A2.2, A3.1).
   - The work **agrees**
3. Openings: 13 windows (6 W1 at 6'-0" x 4'-0" on the south wall, 7 W2 at 4'-0" x 4'-0" on the north wall), all sill 3'-0" and head 7'-0"; 8 doors, 4 exterior and 4 interior. None in the end walls.
   - The work **agrees**
4. D102 is the mirror image of D101: display wall on the east (the D102/D103 wall), door 102 at 43'-6" to 46'-6", front windows 48'-54' and 60'-66', HP-2 at 57'-3" to 60'-9" in M5. D103 repeats D101 shifted 70'-0".
   - The work **agrees**
5. Site-installed parts: deck 98'-0" x 8'-0" at finish floor; canopy 98'-0" x 9'-0" on 8 columns 7'-6" from the wall; ramp off the east end, 30'-0" run for 30" rise at 1:12, 5'-0" wide; two stairs, south (6'-0" wide, at M3) and west (5'-0" wide), each 5 risers at 6" and 4 treads at 12"; four wall-hung heat pumps on the north wall.
   - The work **agrees**
6. Furniture totals for three classrooms: 42 two-student tables, 84 student chairs, 3 teacher desks, 6 cabinets, 6 bookcases, 6 marker boards, 3 displays (14 tables and 28 seats per room).
   - The work **agrees**
7. Wheelchair route: bottom landing at the east end, up the ramp, west along the deck to door 104 (29'-4" to 32'-4" from the SW corner, in M3), into Hall D104, to doors 105 and 106 on its east side. It uses no stairs.
   - The work **agrees**
8. PDF has 8 pages (View 1 in Schemes A and B, Views 2 to 7 in Scheme A). Files are 25-118\_Model\_R1.glb or .ifc, 25-118\_Viewer\_R1.html and 25-118\_Views\_R1.pdf. Sun for Phoenix on 21 March at 10:00 a.m. MST is about 40 degrees high at azimuth about 125 degrees, so it lights the south front and the east end.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
