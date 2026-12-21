# Plan the Final Test B room layout

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7395

> **O\*NET task:** Analyze information to determine, recommend, and plan layout, including type of computers and peripheral equipment modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out ten product test stations in a new room, assign a computer to each, and list the peripheral changes needed before the move. |
|:---|:---|
| Employer (invented) | Corriveau Scientific Instruments, Burlington, VT |
| To hand over | Layout drawing (DXF and 11x17 PDF) and Excel station schedule |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **30 minutes**, so 97.5% of a person's time is saved (three judges: 25 minutes, 30 minutes, 40 minutes) |
| Judges from other companies say | Gemini 4 Neon: nothing; DeepSeek V4.1 Flash: 65 minutes; GPT-6.1 Terra: 75 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ESR-26-0417: Layout package, Final Test B move to Room 4-118**
>
> | | |
> |---|---|
> | Opened | 02/09/2026 |
> | Requested by | Lori Burton, Manufacturing Test |
> | Assigned to | Ama Hamilton, Test Systems Hardware |
> | Needed by | 02/18/2026 |
> | Site | Burlington, Bldg 4 |
>
> **Request**
>
> Final Test B moves from 2-204 to 4-118 over the weekend of March 14 and 15. We need the layout for the new room: where all ten positions go, which computer each one gets, and what has to change on the computers and peripherals before they move.
>
> The furniture and test equipment we have now are all going. Computers come from what is at the stations or in the cage. Nothing new is being bought, and power and data in 4-118 stay as they are.
>
> **Hand over**
>
> 1. Layout drawing TSH-LAY-4118-01 Rev A, as DXF on the Facilities base, plus an 11x17 PDF plot.
> 2. Station schedule, Excel, one file.
>
> Follow TSH-014 Rev D for both. Section 7 lists what goes in them.
>
> Terry Dunn's crew will set benches from the drawing on Saturday morning. Charles Le in IT will patch ports and Ryan Moretti's techs will build the computers from the schedule during the two weeks before. They need to be able to work from these without calling you. If you had to make a choice somebody might ask about, put it in the notes on the drawing.
>
> **Attached**
>
> - B4-118-EX_existing.dxf and .pdf: room as it stands
> - B4-118_outlets_jacks_2026-02-03.csv: receptacles and jacks with coordinates
> - FTB_position_list_4-118.xlsx: positions, devices, furniture, unit flow
> - TestPC_inventory_2026-02-06.xlsx: computers, cards, cables
> - TSH-014_RevD_station_layout_standard.pdf
> - FW_FTB_move_floor_notes.eml: notes from Ryan and Terry
>
> Lori Burton

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B4-118-EX\_existing.dxf](inputs/B4-118-EX_existing.dxf) · CAD drawing (DXF), 107 KB
- [B4-118-EX\_existing.pdf](inputs/B4-118-EX_existing.pdf) · PDF, 160 KB
- [B4-118\_outlets\_jacks\_2026-02-03.csv](inputs/B4-118_outlets_jacks_2026-02-03.csv) · CSV table, 1 KB
- [FTB\_position\_list\_4-118.xlsx](inputs/FTB_position_list_4-118.xlsx) · Excel workbook, 15 KB
- [FW\_FTB\_move\_floor\_notes.eml](inputs/FW_FTB_move_floor_notes.eml) · email, 2 KB
- [TSH-014\_RevD\_station\_layout\_standard.pdf](inputs/TSH-014_RevD_station_layout_standard.pdf) · PDF, 7 KB
- [TestPC\_inventory\_2026-02-06.xlsx](inputs/TestPC_inventory_2026-02-06.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TSH-LAY-4118-01\_RevA.dxf](output/TSH-LAY-4118-01_RevA.dxf) · CAD drawing (DXF), 309 KB
- [TSH-LAY-4118-01\_RevA.pdf](output/TSH-LAY-4118-01_RevA.pdf) · PDF, 1.0 MB
- [TSH-LAY-4118-01\_RevA\_station\_schedule.xlsx](output/TSH-LAY-4118-01_RevA_station_schedule.xlsx) · Excel workbook, 28 KB

TSH-LAY-4118-01\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TSH-LAY-4118-01_RevA.dxf, page 1" width="420"></a>

TSH-LAY-4118-01\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TSH-LAY-4118-01_RevA.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="TSH-LAY-4118-01_RevA.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> I've finished the layout drawing (DXF and 11x17 PDF) and the station schedule for the 4-118 move. All ten positions fit and meet TSH-014 Rev D. Nothing is bought, and power and data stay as they are.
>
> **Layout**
> - **North wall:** T1, the LP1 label printer, T2, T3, the golden unit cabinet and T6, in that order.
> - **Column C4:** T4 is on the west side. T5 and Debug are back to back on the east side.
> - **East wall:** T7 is next to the sink.
> - **South wall:** T9 and LJ1 are nearest the door, then the parts cabinet and burn-in. A cart reaches the racks without moving T9's chair.
>
> **Computers**
> - T6 and T9 keep the PCs they have. The other eight come from the cage, and eight Windows 10 machines come out of service.
>
> **What to know before you issue it**
> 1. **Test a burn-in serial card early.** The inventory doesn't say the MS-8 cards have been tried on Windows 11. Ryan's techs can borrow one from T8 during the day, if burn-in is idle then, and try it in PC-0605. It is step 2 on the Changes sheet.
> 2. **T3 and T8 can't be finished ahead of time.** Their cards are in use at 2-204 until the last run, so that swap is after the last run. T8 also has to wait for its last soak to be unloaded.
> 3. **There is no spare for most PC types.** The plan uses every available small form factor, tower and panel PC. Only one Micro (PC-0613) is left over.
> 4. **Circuit 14 is at 14.5 A of 16 A with T9 and LJ1.** Nothing can be added to it. I put the parts cabinet in front of the unused outlet on that circuit.
> 5. **The north aisle is tight for carts.** It is 84 in. between benches, which meets the standard. With people seated at both T3 and T4, a cart won't pass between them.
>
> **Choices to check**
> - The drawing has two sheets: sheet 1 is for Terry's crew, and sheet 2 has the clearances and the reasons for each choice.
> - The "out" cart is by the door, not beside T9.
> - I dated the drawing 02/18/2026, your need-by date.
> - Drawn and Checked are blank for you to fill in.
>
> Files are in output/:
> - TSH-LAY-4118-01_RevA.dxf
> - TSH-LAY-4118-01_RevA.pdf
> - TSH-LAY-4118-01_RevA_station_schedule.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 1 |
| Without it | 15 minutes | 1 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every bench can be placed, every computer built and every port patched from these documents, and the room rules are met. The slips are small: technicians will see which equipment is still in use, and the shorter cords reach.
- **Nothing** (the middle answer). Every bench, computer, outlet and network port is placed and dimensioned well enough for the crews to work. The faults are small: technicians will see which stands are still in use, and the shorter cords should reach.
- **Nothing**. Every bench, computer, outlet and cable is placed and agrees with the room data and company standard. The remaining slips are small: crews would handle them on the spot, and nothing would be set wrongly or fail.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the Changes sheet, retime mounting the burn-in, firmware and debug computers (steps 16, 7, 19) to after each position's last run, leaving only bench preparation in the two weeks before.
- **15 minutes** (counts). In the change list, keep software setup and bench testing before the move, but reschedule mounting the burn-in and firmware computers until after each position's last run.
- **15 minutes**. In the change list, keep computer preparation in the two weeks, but move mounting on the stand and arms (steps 7, 16, likewise debug's 19) to after each position's last run.

**Confirmed mistakes**

Mistakes that matter:

1. The change list has technicians set up the new burn-in and firmware computers on the stand and monitor arm during the two weeks before the move. Those are still in use in the old room, so this work should wait until each position's last run. *(reasoning or advice)*

Slips that would do no harm:

1. For stations T4 and T5 the network cable run is given as 0.6 ft, counting only the sideways distance. The real run is about 1.5 ft or more, so the standard calls for 7 ft cords, not 5 ft. The shorter cords would probably still reach. *(fact or figure)*
2. The setting-out notes tell the crew to tape floor outlines for three carts, but the drawing gives no cart size and no dimensions locating the outgoing or in-process carts. The crew must scale them off the plot. *(missing)*
3. On sheet 2 the gap between the debug bench and the burn-in computer stand is marked 7'-6". The stand's front edge is actually 7'-4" away. That is still well above the 4 ft minimum. *(fact or figure)*
4. The new bench outlines cover three of the four outlet labels at the central column, leaving only D-C1 readable there. The crew must get the other names from the station callouts. *(layout or craft)*
5. The Drawn / Checked box is blank on both sheets of a first-issue drawing. It should at least name who drew it. *(missing)*

The verdict: A sound, thorough package: computer choices, circuit loads, network ports and clearances all meet the standard. The main fault is that some pre-move steps use a stand and monitor arm still in service in the old room; the rest are small drawing and cable-length slips.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It fits all ten positions within every spacing, circuit and computer rule, and shows the required-versus-actual check on the drawing. | The layout meets every spacing, power and computer-type rule, with a clearance check table and reasons given for the awkward choices. | All ten positions are placed within the room's power, window, airflow and clearance limits, and the right computer is assigned to each. |
| What holds it back | The change list schedules some computer setup on stands and monitor arms that are still in use in the old room. | The change list has technicians mount new burn-in and firmware computers on stands and arms still in use in the old room. | The change list has technicians mounting new burn-in and firmware computers on a stand and arm still in use in the old room. |
| Why this grade | The layout works, the right computers are assigned, and the crew, IT and technicians each get usable instructions. The timing slip on a few setup steps is easily corrected, and the remaining faults are small. | All ten positions are placed within the rules, the right computers are assigned, and three crews can work from it. One sequencing mistake and a few small drawing slips are easily corrected and don't affect the layout. | The layout satisfies nearly every conflicting rule, and the crew, IT and technicians can each work from it. A few setup steps are scheduled too early and cart positions lack dimensions, but those are easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The room layout, power, network and computer choices are sound and usable. But the technicians' list has them fitting equipment to stations still in production, and they are meant to follow it without calling.
  - Split the computer change list so fitting to benches, arms and the stand waits until each station's last run, and tell Lori how much weekend work that leaves. (25 minutes)
- **30 minutes** (counts). The layout, computer choices, power and network details are sound and usable. But technicians following the change list would disturb stations still in production, and the message understates the work left for move weekend.
  - On the Changes sheet, split the early steps so computers are prepared beforehand, but hangers, arms, monitors and the hub are fitted only after each station's last run. (25 minutes)
  - Correct the message to Lori: nearly every station, not just T3 and T8, has finishing work after its last run, so she can plan weekend staff. (5 minutes)
- **40 minutes**. The layout, computer choices, power and network ports hold up. But technicians will follow the change list without calling, and it has them refitting stations still in production. The crew also cannot place the cart outlines exactly.
  - Split the change list so mounting computers, hangers and monitors on benches still in production waits until each station's last run, then tell Lori which stations have weekend work. (25 minutes)
  - Add dimensions from a wall or bench for the three cart outlines on the drawing, in both the DXF and the PDF, so the crew can tape them. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The change list tells technicians to mount computers, hangers and monitors during the two weeks before the move, on benches, arms and a stand still running production in the old room. Those fitting steps should wait until each station's last run. *(reasoning or advice)*
2. The cover message says only stations T3 and T8 cannot be finished early. The schedule itself holds work at T1, T4, T5, T6, T9 and the label printer until after the last run, so more weekend work remains than the message suggests. *(fact or figure)*
3. The setting-out sheet tells the Saturday crew to tape floor outlines for three carts but gives no dimensions locating them. The incoming cart sits exactly at the 48-inch minimum from T1, so each outline should be dimensioned from a wall or bench. *(missing)*

Slips that would do no harm:

1. At the centre column, the new benches cover the printed labels for both power outlets and one data jack, leaving one stray jack label. They should be repeated beside the symbols, though the station callouts still name the right outlets. *(layout or craft)*

The verdict: The layout, computer choices, circuit loads and network ports all check out against the company standard. However, some preparation steps are scheduled on furniture still in production use, and the setting-out sheet does not say where to tape the cart positions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It places all ten stations within every clearance, power and computer rule, and shows the required and actual figures side by side. | Every position, computer, circuit and port is correctly worked out against the standard, with clearances checked and choices explained on a clean, usable drawing. | All ten positions fit the room and meet the company standard, with correct computers, circuits, ports and cords, and reasons noted on the drawing. |
| What holds it back | The change list schedules hanger, arm and monitor fitting before the move, while those benches are still running production. | The change list has technicians fitting computers and monitors on benches still in production, and the message understates the work left for move weekend. | The change list schedules mounting on benches and monitor arms still in production use, and the message understates the work left for the move weekend. |
| Why this grade | The layout, computer choices, circuits and network ports are right, and the crews could work from them. Some fitting steps are timed too early and cart spots lack dimensions, but both are quick fixes that leave the plan intact. | The layout meets the room rules, and the computer choices and power loads are right. Crews could largely work from it, but some fitting steps are timed too early and cart positions lack measurements. | The hard part, a compliant layout with the right computer at every station, is right and usable. Some pre-move steps are timed too early and cart spots lack dimensions, but crews could correct these without redoing the plan. |

<details>
<summary>1 report that did not hold when checked</summary>

- The note and the message say a cart will not pass between people seated at T3 and T4. The same sheet draws a full 44 in. cart route running between those two seated operators. The note and the drawing contradict each other, so one of them needs correcting.
  - Dropped: TSH-014 measures the route furniture to furniture, and 84 in. passes. Operator circles are symbols; the note is a fair warning about occupied chairs.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out computer types from TSH-014 and the inventory before comparing: type, tag, RAM, COM, USB and slot fit agree for all ten positions
- Recalculated every position load and circuit total: 12.0, 6.0, 12.0, 5.0, 0, 11.0, 13.8 and 14.5 A, total 74.3 A. All correct and under 16 A
- Checked jacks, port labels, circuits and the bad D-N2 port B against the CSV: all match
- Recalculated patch cord runs along the wall or bench and the stock lengths: agree using the schedule's method
- Checked pull list quantities and the out of service list against the inventory: correct
- Compared the DXF base layers with B4-118-EX entity by entity: nothing missing or changed, and new work is only on Q- layers
- Measured furniture sizes, dimension chains and all TSH-014 section 4 and 6 clearances from DXF coordinates: all meet the standard and match the sheet 2 table
- Checked plot scale: the viewport is 1:48 on 11x17, correct
- Read both PDF sheets at 200 dpi for hidden or missing labels: three column C4 labels are covered
- Compared the Changes sheet timing with where the benches, arms and stand are before the move: several steps clash

Inspector 2:

- Compared base-layer geometry in the submitted DXF with B4-118-EX: no differences. All new work is on Q- layers.
- Measured furniture from DXF coordinates: sizes match the list, nothing overlaps, and the bench dimension strings add up to the room.
- Checked TSH-014 section 4 and 6 clearances (hipot gap, windows, diffusers, racks, wet zone, aisles, door, panel, radiator): all met, and the sheet 2 values agree with the geometry.
- Recalculated position loads and circuit totals: ckt 1 12.0, ckt 2 6.0, ckt 3 12.0, ckt 7 5.0, ckt 9 11.0, ckt 12 13.8, ckt 14 14.5 A. All correct and under 16 A.
- Checked PC type, RAM, slots, COM and USB counts and availability for all ten positions against the inventory: correct.
- Checked jack and port assignments and patch cord lengths: 12 unique ports, bad port 4118-04 avoided, stock lengths correct.
- Checked pull list quantities and the out-of-service list against the inventory: correct.
- Checked the timing on the Changes sheet against what is in use at 2-204: several build-window steps need parts that are still in service.
- Looked at both PDF sheets at 300 dpi: plotted to scale and readable, with one stray base label by column C4.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Neon (Google): nothing**. The layout and schedule meet every space, power, network, and computer rule. The few small slips, like a blank signature box, minor wording gaps, and undimensioned cart outlines, will not change the move.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 65 minutes**. The layout and schedule meet the standard and would work; four small corrections - fitting timing, an inaccurate cover summary, undimensioned cart outlines, hidden column labels - are needed before issue.
  - Re-time Changes steps 3, 7, 9, 11, 12, 16 and 19 so hangers, arms, monitors and the T8 stand are fitted after each station's last run, software prep staying early. (25 minutes)
  - Correct the cover message: T1, T4, T5, T6, T9 and LP1 also wait for the last run, and so will T2 and Debug after the fitting steps move. (10 minutes)
  - Add dimensions locating the three cart outlines (in, out, work-in-process) from walls or benches to the setting-out notes and sheet 1; the in cart is exactly 48 in. from T1. (20 minutes)
  - Repeat the R-C1, R-C2 and D-C2 labels beside their symbols at column C4, where the new benches hide them and leave one stray D-C1 label. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 75 minutes**. The package is largely complete, but the move sequence could disrupt production and the cart outlines cannot be set out reliably as drawn.
  - Separate advance computer preparation from fitting to operating benches, arms and stands; defer those fittings until each station’s last run. (30 minutes)
  - Correct the cover message to identify all work remaining after the last runs, including the label printer. (5 minutes)
  - Dimension all three cart outlines from walls or benches in the drawing and updated PDF, maintaining the required clearances. (40 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): 30 minutes**. The package is complete and buildable, but the T4/T5 5 ft patch cords will not reach the column jacks. Changing them to 7 ft and updating the drawing, port list and pull list makes it usable.
  - Change the T4 and T5 patch-cord callouts from 5 FT to 7 FT on the drawing and re-plot the 11x17 PDF. (10 minutes)
  - Set the T4/T5 run to 1.3 ft in the schedule, recalculate, and update the port list and pull list to 5 ft x3 and 7 ft x9, including the position lists. (20 minutes)
  - It found one mistake that matters.
- **GPT-6.1 Terra (OpenAI): 4 hours**. The layout and schedule are substantially complete, but the display conflict and unverified electrical margins must be resolved before the move crew can rely on them.
  - Resolve T7’s undersized display with a compliant arrangement or approved exception, then update the drawing and schedule; do not assume the panel PC has video output. (1 hour 30 minutes)
  - Measure or obtain changed equipment loads, including the powered hub; recalculate circuit margins and update the drawing and schedule, changing assignments if necessary. (2 hours 30 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | An inspector of this study | The drawn and checked names are blank on a drawing issued as Rev A. The assigned engineer's name is missing and nothing shows that the checker's entry is still to come. | no | **confirmed**: Both sheets show only "/" under DRAWN / CHECKED. The base drawing fills this field. A small omission on an issued Rev A. | **not confirmed**: Neither the brief nor TSH-014 requires drawn/checker names; the blank field is not a requested deliverable defect. |
| 2 | GPT-6.1 Terra | T7 is given only the panel PC’s 15.6-inch built-in display, below the standard’s 22-inch minimum for monitors. The package gives no compliant display or approved exception for the wet station. | yes | **not confirmed**: TSH-014 itself requires type P, a sealed panel PC, at wet positions. The only available one has a built-in 15.6 in. screen. | **not confirmed**: The Type P sealed panel PC has an integral touch display, not a separate monitor; no external T7 monitor is required. |
| 3 | An inspector of this study | The dimension reads 7'-6" from the DB front to the T8 PC stand, but the actual clearance is 7'-4". The lower end of the dimension lands 2 in. inside the stand. | no | **confirmed**: DXF dimension runs y=114 to y=24, but the stand front is at y=26. True gap is 88 in., not 90. | **confirmed**: The dimension spans 90 inches, but the DB face at y=114 and stand face at y=26 are 88 inches apart. |
| 4 | An inspector of this study | The run from jack to PC is given as 0.6 ft, so both positions get a 5 ft patch cord. That counts only the east-west offset and leaves out the distance along the column face and bench end. The run is about 1.4 ft or more, which under TSH-014 5.4 calls for a 7 ft cord. The pull list should then be 3 x 5 ft and 9 x 7 ft, not 5 and 7. | no | **confirmed**: Jack (232,140) to PC centre (225,157) is 7 in. by 17 in. The schedule counts only the 7 in.; the rule gives 7 ft. | **confirmed**: The shortest column/bench route is about 16 inches, making run plus slack exceed five feet; seven-foot cords are required. |
| 5 | An inspector of this study | The labels for R-C1, R-C2 and D-C2 do not show on the plot. Only D-C1 is labeled beside the column, so the receptacle and jack symbols on the east face and the receptacle on the west face are unnamed where they stand. The reader has to work them out from the T4, T5 and DB callouts. | no | **confirmed**: The plot shows only D-C1 beside C4. The R-C1, R-C2 and D-C2 labels fall under the new bench masks. | **confirmed**: The three base labels lie beneath new bench masks, and the plotted column shows only D-C1 at its symbol. |
| 6 | DeepSeek V4.1 Flash | The HAVE value says 313 in. The T6 bench starts at x = 312 in. and the window wall face is x = 0, so the distance is 312 in. - the same reference the other two window rows use (T4 = 156, T5 = 252). | no | **not confirmed**: Windows end at y=228 and T6 starts at (312,258). The nearest distance is 313.4 in., so 313 is correct. | **confirmed**: T6 starts at x=312 and the window wall is x=0, so the table's 313 inches should be 312. |
| 7 | An inspector of this study | The Drawn / Checked box is blank, showing only a '/'. A Rev A first issue should name at least who drew it, and the revision entry has no initials either. | no | **confirmed**: Same blank DRAWN / CHECKED field on both sheets, confirmed in the DXF text. | **not confirmed**: Drawn/checker names and revision initials were not requested by the brief or TSH-014 section 7. |
| 8 | DeepSeek V4.1 Flash | T7's only display is the panel PC's built-in 15.6 in. screen. TSH-014 3.6 requires monitors 22 in. or larger on arms, and the position list calls for one display at T7; the submission neither fits a 22 in.+ monitor (a 24 in. unit is left in the cage after the pull) nor records the exception among the 'choices somebody may ask about'. | no | **not confirmed**: The standard assigns sealed panel PCs to wet positions, and their display is built in. The schedule states the 15.6 in. screen openly. | **not confirmed**: The integral display belongs to the specified Type P panel PC; the separate-monitor rule does not establish this reported defect. |
| 9 | GPT-6.1 Terra | T7 is specified with only the panel PC’s 15.6-inch display, below the standard’s 22-inch minimum for monitors. Resolve the display requirement before building the station; the inventory lists the panel PC’s video output only as built in. | yes | **not confirmed**: The type P panel PC is the standard's own answer for wet positions. Its built-in screen meets the one-display need. | **not confirmed**: PC-0630 is the appropriate sealed Type P computer with built-in display; no separate external monitor is specified. |
| 10 | An inspector of this study | The note tells the Saturday crew to tape the floor outline of the three cart homes, but sheet 1 gives no dimensions to locate them and no cart size. Cart OUT and the in-process cart have no locating dimension on either sheet. The crew would have to scale them off the plot. | no | **confirmed**: Note 7 says tape three cart homes. Cart OUT and the in-process cart have no locating dimension on either sheet, and no cart size is given. | **not confirmed**: All three 36-by-24 cart homes are drawn to scale; TSH-014 requires setting-out dimensions for benches, not carts. |
| 11 | GPT-6.1 Terra | The circuit totals treat old measured loads as the complete loads for changed equipment and omit the powered hub’s draw. They therefore do not establish the claimed remaining capacity; measure or obtain the new loads and recalculate before relying on the 16 A check. | yes | **not confirmed**: The position list gives 1.5 A for "PC and 2 monitors" at T9. The schedule discloses the unlisted hub draw and the 4 A spare. | **confirmed**: Old computer loads, a zero-amp powered hub, and T9's unchanged allowance despite its added monitor leave actual circuit compliance unestablished. |
| 12 | GPT-6.1 Terra | The circuit checks use the old equipment loads while omitting the powered hub’s load and the added T9 monitor’s load. The stated totals therefore do not establish that the new configurations meet the 16 A limit. | yes | **not confirmed**: Loads match the supplied list, which the standard's sum uses. The schedule says they were taken with old computers and flags the hub. | **confirmed**: The stated totals omit new or changed loads, including the hub and second T9 monitor, so they cannot verify the 16-amp limit. |
| 13 | DeepSeek V4.1 Flash | The run from the column jack to the PC is given as 0.6 ft, which the drawing cannot support, so the 5 ft patch cords are one stock length short of TSH-014 5.4. Against the drawn geometry the run is about 1.3 ft (jack D-C1 at 232,140; PC at 223-227 / 151-163), i.e. 1.3 + 4 = 5.3 ft, which rounds up to 7 ft; both callouts and the pull list (5 ft x5, 7 ft x7) should be 5 ft x3 and 7 ft x9. | no | **confirmed**: Even the nearest PC corner is 12.1 in. from the jack, so 0.6 ft is wrong and the rule gives 7 ft. | **confirmed**: DXF geometry gives a nearest Manhattan route of 16 inches, not 0.6 feet; both cords and pull totals are consequently short. |
| 14 | An inspector of this study | The base labels for R-C1, R-C2 and D-C2 are hidden behind the T4, T5 and DB bench masks. Only 'D-C1' still shows next to the column. The plot therefore does not name three of the four column outlets at their symbols, although T4, T5 and DB all plug in there. | no | **confirmed**: Confirmed on the plot: three of the four column outlet labels are hidden by the T4, T5 and DB benches. | **confirmed**: R-C1, R-C2 and D-C2 are masked by the new benches; only D-C1 remains visible beside C4. |
| 15 | An inspector of this study | The run from jack to PC is given as 0.6 ft with a 5 ft cord. That counts only the east-west offset and leaves out the distance along the column and bench end. The real run is over 1 ft, so TSH-014 5.4 calls for 7 ft cords. The pull list should be three 5 ft and nine 7 ft, not five and seven. | no | **confirmed**: DXF coordinates confirm 7 in. by 17 in. at T4, mirrored at T5. The 0.6 ft run omits the 17 in. | **confirmed**: Both mirror-image routes exceed one foot before the four-foot allowance, requiring seven-foot cords and revised pull quantities. |
| 16 | An inspector of this study | Step 16 has the techs set up PC-0605 on the PC stand and swap the monitor in the build window, 03/02 to 03/13. That stand is still carrying the live burn-in PC until the last soak. Steps 7 and 8 likewise put PC-0611 on T2's monitor arm and run the four-unit load test while T2 is still in production. These should be bench builds in the window, with the stand, arm and load-shelf work after the last run. | yes | **confirmed**: Step 16 uses the only PC stand during 03/02 to 03/13, but step 17 keeps the old burn-in PC running until the last soak. | **confirmed**: The build-window steps occupy T2's arm and live load shelf and T8's in-use stand before production has finished. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Computer types: T1 S, T2 M, T3 T, T4 S, T5 S, T6 T, T7 P, T8 S, T9 M, DB M. Follows from TSH-014 sec. 2 and 3 against each position's cards and RS-232 ports: full-height cards at T3 (CC-4) and T6 (FG-2) need towers; T1, T4, T5 need one native COM; T8 needs two low-profile slots; T7 is wet with 2 COM; T2 and T9 have no serial or cards; DB may use a USB-serial adapter.
   - The work **agrees**
2. Asset tags: T6 keeps PC-0561 (32 GB, Win 11) and T9 keeps PC-0548. T3 gets PC-0621, T7 gets PC-0630, T1/T4/T5/T8 take PC-0602 to PC-0605 (any order), T2 and DB take two of PC-0611 to 0613. Not usable: PC-0606 reserved, PC-0590 on loan, PC-0631 at vendor, PC-0577 in use elsewhere.
   - The work **agrees**
3. Eight Windows 10 machines come out of service: PC-0412, 0415, 0398, 0401, 0402, 0405, 0408, 0419.
   - The work **agrees**
4. Changes before the move: CC-4 card from PC-0398 to PC-0621; both MS-8 serial cards from PC-0405 into T8's S machine with LP brackets; USB-GPIB adapters at T4 and T5 replace PCI cards; powered 7-port hub at T2 (4 units, scanner, keyboard, mouse = 7 plugs on 6 ports); Ethernet kit in LP1 because T1 and T2 share it; sealed keyboard at T7; USB-serial adapter at DB; three stock 24 in. monitors (T1 and T8 replace VGA, T9 second screen) and a dual arm for T9. 11 monitors in use in total, plus the T7 panel.
   - The work **agrees**
5. Fixed placements: T8 racks at R-S1 on ckt 12 on the south wall (13.8 A, the only dedicated circuit, racks 6 in. off the wall); T7 on the east wall within 6 ft of the sink on GFCI R-E1 ckt 2 (6.0 A); T9 and LJ1 on the south wall by the door at R-S3 ckt 14 (5.5 + 9.0 = 14.5 A). T1, T2, T3 fit in order on the north wall with a 36 in. gap after T1 holding LP1.
   - The work **agrees**
6. T6 must be 18 ft from windows, 8 ft from racks and 4 ft from SD-2. With column benches butted to C4 the northeast one passes (252 in. from windows, 114 in. from racks, 61 in. from SD-2) and the southeast one fails (84 in. from racks, about 32 in. from SD-2). T4 and T5 at least 12 ft from windows: west column benches with near edge at x = 156 in. pass. Other compliant arrangements are acceptable.
   - The work **agrees**
7. Circuit totals in the reference layout, limit 16 A: ckt 1 T1+T2+LP1 = 12.0; ckt 3 T3 = 5.5; ckt 7 T4+T5 = 10.0; ckt 9 T6+DB = 12.5; ckt 2 T7 = 6.0; ckt 12 T8 = 13.8; ckt 14 T9+LJ1 = 14.5. T3 cannot also go on ckt 1 (17.5 A).
   - The work **differs, and the work is right**: T6 is on the north wall, so circuits 3, 7 and 9 carry 12.0, 5.0 and 11.0 A, all under 16 A.
8. Twelve network ports are needed: ten computers plus LP1 and LJ1. D-N2 port B (4118-04) is bad and may not be used. Patch cords are jack-to-device distance plus 4 ft, rounded up to 5, 7, 10 or 14 ft.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
