# Draw the tool room electrical power plan

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21999

> **O\*NET task:** Design or modify engineering schematics for electrical transmission and distribution systems or for electrical installation in residential, commercial, or industrial buildings, using computer-aided design (CAD) software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw a one-sheet electrical power plan, with connection and panel schedules, for a machine tool room being moved into another building of a farm equipment plant. |
|:---|:---|
| Employer (invented) | Norquist Harvest Equipment Company, Salina Works, Salina, KS |
| To hand over | D-size power plan drawing (DXF and full-size PDF) with equipment and panel schedules |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **38 minutes**, so 96.5% of a person's time is saved (three judges: 38 minutes, 38 minutes, 38 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Jacob Snyder  
> **From:** Marilyn Choi, Electrical Design  
> **Date:** Friday, June 12, 2026  
> **Re:** SW-26-0418, Building 4 Tool & Die Room, power plan SW-B4-E-204
>
> Jacob,
>
> I have been assigned to the Building 7 outage from Monday and must hand this sheet over to you. Nothing has been drawn yet. The inputs are complete and I have placed them in the project folder.
>
> Please prepare drawing SW-B4-E-204, the electrical power plan for the Tool & Die Room (412) and the Inspection Room (413). It covers power to the relocated machines, the benches and the wall receptacles, with the connection schedule and the revised schedules for panels PP-4B and LP-4B, all on one D-size sheet. Mark Boudreaux's electricians will install from it, so each run should be clear to them without a call to us.
>
> In the folder:
>
> - SW-B4-A-112 Rev C, equipment layout (DXF for your background, PDF to read)
> - Equipment list Rev C, with nameplate data
> - Samir Reynolds' design basis memo of June 9
> - Existing panel schedules, field verified June 2
> - FE-E-07, our power plan practice
> - The D-size electrical template, with layers and symbol blocks
>
> Malia Franklin has released the layout, and the machine positions are final.
>
> Title block: "POWER PLAN / TOOL & DIE ROOM 412 / INSPECTION 413", drawn by you, checked by S. Reynolds, dated June 18, 2026. Leave "Approved" blank.
>
> Please deliver the following to Samir by the end of Thursday, June 18. He will check the sheet on Friday.
>
> 1. SW-B4-E-204.dxf
> 2. SW-B4-E-204.pdf, plotted full size at 36 x 24 in.
>
> Thank you for taking this on.
>
> Marilyn Choi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Design\_Basis\_Memo\_SW-26-0418.docx](inputs/Design_Basis_Memo_SW-26-0418.docx) · Word document, 37 KB
- [Equipment\_List\_SW-26-0418\_RevC.xlsx](inputs/Equipment_List_SW-26-0418_RevC.xlsx) · Excel workbook, 10 KB
- [FE-E-07\_Power\_Plan\_Practice.pdf](inputs/FE-E-07_Power_Plan_Practice.pdf) · PDF, 43 KB
- [NHE\_D-Size\_Electrical\_Template.dxf](inputs/NHE_D-Size_Electrical_Template.dxf) · CAD drawing (DXF), 51 KB
- [Panel\_Schedules\_PP-4B\_LP-4B\_Existing.xlsx](inputs/Panel_Schedules_PP-4B_LP-4B_Existing.xlsx) · Excel workbook, 12 KB
- [SW-B4-A-112\_Equipment\_Layout\_RevC.dxf](inputs/SW-B4-A-112_Equipment_Layout_RevC.dxf) · CAD drawing (DXF), 110 KB
- [SW-B4-A-112\_Equipment\_Layout\_RevC.pdf](inputs/SW-B4-A-112_Equipment_Layout_RevC.pdf) · PDF, 367 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SW-B4-E-204.dxf](output/SW-B4-E-204.dxf) · CAD drawing (DXF), 377 KB
- [SW-B4-E-204.pdf](output/SW-B4-E-204.pdf) · PDF, 2.1 MB

SW-B4-E-204.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SW-B4-E-204.dxf, page 1" width="420"></a>

SW-B4-E-204.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SW-B4-E-204.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Marilyn,
>
> SW-B4-E-204 is ready for Samir's check on Friday, June 19. The DXF and the full-size 36 x 24 in. PDF are in output/. The sheet is Rev A, ISSUED FOR REVIEW, with "Approved" left blank. Besides what FE-E-07 asks for, I added a route-length table for the 120 V circuits and a device location table, so the electricians do not have to scale the plan.
>
> **Panel results**
>
> | Panel | Connected | Demand | Main | New breakers | Spares reused |
> |---|---|---|---|---|---|
> | PP-4B | 177,859 VA | 230.7 A | 400 A | 5 | 4 |
> | LP-4B | 35,430 VA | 104.4 A | 150 A | 3 | 8 |
>
> LP-4B phases are within 135 VA of each other. Circuits 18 and 22 run over 90 ft, so they are #10 throughout.
>
> **For Samir to check**
>
> 1. **EQ-08 and EQ-10 switches.** The gap between the furnace and the washer is only 26 in., which is too narrow for 30 in. of working space. I put both switches on the north wall between the washer and the partition. The EQ-08 switch is about 8 ft from its connection point, so please confirm the furnace is visible from it over the washer. The washer height is not in the inputs.
> 2. **EQ-07 switch.** There is only 16 in. behind the saw, so the switch is on the north wall just east of the Aisle 4 doors. That is inside the edge of the 12 ft drive lane, but clear of the door opening.
> 3. **EF-4 switch.** It is beside EQ-08 as the memo asks, which puts it in that same 26 in. gap.
> 4. **EQ-01 and EQ-02.** Both connection points are inside the EQ-12 jib swing. I show their conduit dropping on the south wall and crossing to the machine at connection height. Please confirm the crossing height against the crane vendor's boom and hook data.
> 5. **Circuits close to 90 ft.** Circuits 9 and 10 (82 ft) and EF-4 (84 ft) stay #12 only if they are routed as drawn. The EF-4 figure assumes the fan box is 5 ft above the 14 ft conduit run.
> 6. **Room 413 receptacles.** Circuit 18 carries the full 8 duplexes allowed. The desk outlet is in the short partition between the window and the north wall, because an outlet centered behind the desk would miss the 6 ft spacing near the door.
>
> **Assumptions**
> - Devices on the Room 412 side of the GWB partitions are surface mounted.
> - The EQ-14 receptacle is at 18 in. AFF, since the memo gives no height.
> - I enlarged the background tag text to the 3/32 in. minimum and shifted a few tags for legibility. No machine or wall was moved.
>
> I checked the DXF with a file audit and by plotting it, but I have not opened it in AutoCAD. It is set to plot with monochrome.ctb, which should keep the background gray. Please open it once there before it goes out.
>
> Jacob

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 38 minutes | 4 | 1 |
| Without it | 26 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **24 minutes**. The layout, breaker and wire sizes and schedules are sound. But electricians install directly from this sheet, and one circuit looks unconnected, one safety statement is unsupported, and two breaker descriptions would mislead. All are quick fixes.
  - Redraw the circuit 22 supply line so it visibly joins the line to its other four outlets, then reissue both the drawing file and the PDF. (10 minutes)
  - Correct General Note 8, which says all reused breakers were tested and are off; tell electricians to check the ones with no test record. (6 minutes)
  - Reword the circuit 12 and 22 descriptions in the circuit table and panel schedule so they name all the walls each one feeds. (8 minutes)
- **26 minutes** (counts). The plan, sizes and schedules are sound and complete. But electricians install from this sheet, and one circuit reads as unconnected, two breakers are misdescribed, and a safety note claims tests nobody recorded. All are quick corrections.
  - Redraw the circuit 22 supply line so it visibly joins the line to its other four outlets, then replot the sheet. (10 minutes)
  - Correct General Note 8: some reused breakers have no recorded test, so tell the electricians to check those are off and sound before use. (8 minutes)
  - Reword the circuit 12 and 22 descriptions in the panel schedule and the route table so they name the walls each circuit really feeds. (8 minutes)
- **36 minutes**. The design, schedules and load figures are sound. But electricians will install directly from this sheet, and a few lines and notes would mislead them about a connection, a conduit route and which breakers are safe.
  - Redraw the circuit 22 supply line so it visibly joins the line to its other four outlets, then replot the PDF. (10 minutes)
  - Correct General Note 8: say which reused breakers have a test record, and tell the electricians to check and switch off the others before use. (8 minutes)
  - Redraw the jib crane's supply conduit along the south wall until it is clear of the crane's swing, and move its label to suit. (10 minutes)
  - Reword the descriptions of circuits 12 and 22 in the circuit table and the panel schedule so they name every wall they feed. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The supply line for circuit 22 is drawn crossing the line to its other outlets, not joining it. The sheet says crossing lines are not connected, so four of the five outlets appear to have no supply. The lines should visibly join. *(layout or craft)*
2. Circuits 12 and 22 are described by the wrong walls. Circuit 12 also feeds a south wall outlet, and 22 also feeds a north wall outlet and two on the inspection room partition. Someone could switch off the wrong breaker. *(fact or figure)*
3. General Note 8 says all reused spare breakers were tested and are off. The field record shows that only for some; PP-4B 20-22-24 and LP-4B 9, 10, 12, 14 and 22 have no such record. The note should call for checking them. *(fact or figure)*
4. The jib crane's supply conduit is drawn running straight out from the south wall into the crane's swing, while its own note says to keep conduit out of the swing. It should be drawn along the wall until clear. *(layout or craft)*

The verdict: The breakers, wire sizes, outlet spacing, load totals and device dimensions all check out. Before electricians install from it, the sheet needs the circuit 22 connection, two circuit descriptions, the tested-breaker note and the crane conduit route corrected.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Complete, standards-compliant sheet with correct breaker, wire and load figures, plus device location and route-length tables that installers can work from directly. | Wire sizes, breakers, panel loads and demand figures follow the company practice, and a device location table gives electricians exact mounting positions. | Complete single sheet with correct breaker, wire and load figures, full panel schedules, and a dimension table for setting every device. |
| What holds it back | Circuit 22's supply line appears to cross rather than join its other outlets, and the jib crane conduit is drawn into the crane's swing. | Circuit 22's supply line crosses its outlet run without a visible joint, so by the sheet's own rule four outlets look unfed. | Circuit 22's supply line crosses instead of joining its other outlets, and the sheet's own note says crossing lines are not connected. |
| Why this grade | Everything requested is on one well-organized sheet, and the sizing and panel math hold up. The unclear circuit 22 joint, loose circuit names, overstated breaker note and crane conduit are quick markups at Friday's check. | A complete, orderly sheet with sound circuits and panel calculations. The unclear joint, loose circuit names, overstated breaker note and crane conduit line need correcting, but they are quick markups at Friday's planned check. | Everything requested is there, and the sizing and load figures I checked hold up. The faults are one unclear line junction, two loose circuit descriptions, an overstated note and one poorly drawn conduit, all quick fixes at Friday's check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The layout, equipment schedule and panel schedules are sound and nearly ready. But electricians install directly from this sheet, and a few lines and notes would mislead them about connections, untested breakers and which breaker to switch off.
  - Correct general note 8: mark the six reused breakers with no recorded test to be checked and tested before use, instead of saying all were tested. (12 minutes)
  - Redraw the circuit 22 feed so it clearly joins its branch line, because the sheet says crossing lines are not connected and four outlets would appear unpowered. (8 minutes)
  - Redraw the jib crane's supply conduit along the south wall, so it no longer points into the crane's swing against the sheet's own note. (10 minutes)
  - Correct the descriptions of circuits 12 and 22 in the panel schedule and route table so they name every wall each one feeds. (8 minutes)
- **38 minutes** (counts). The design, sizes and schedules are sound and complete. But electricians install straight from this sheet, and it wrongly says untested breakers were tested, shows one circuit unconnected, and mislabels two circuits. These are quick corrections.
  - Correct general note 8: only six reused breakers were recorded as tested. Mark the other six to be checked off and tested before use. (12 minutes)
  - Redraw the circuit 22 feed as a proper joint where it meets its branch line, so all five outlets are clearly shown as powered, then replot. (10 minutes)
  - Reword the circuit 12 and 22 descriptions in the panel schedule and route-length table so they name every wall each circuit feeds. (8 minutes)
  - Redraw the jib crane supply line along the south wall instead of north into the crane's swing, so it agrees with keyed note 6. (8 minutes)
- **38 minutes**. The design, schedules and layout are sound and complete. But electricians install directly from this sheet, and it wrongly vouches for untested breakers, shows one circuit unconnected, and sends a conduit into the crane's path. The fixes are quick.
  - Redraw the circuit 22 feed so it joins its branch line as a tee, because the sheet's own note says crossing lines are not connected; then replot the PDF. (12 minutes)
  - Correct general note 8: only six of the twelve reused spare breakers are recorded as tested and off; mark the others to be checked and tested before use. (10 minutes)
  - Redraw the jib crane's supply conduit to run along the south wall instead of north into the crane's swing, matching keyed note 6. (10 minutes)
  - Correct the wall descriptions for circuits 12 and 22 in the panel schedule and route table, so nobody switches off the wrong breaker. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The feed for circuit 22 is drawn crossing its branch line with no joint, and the sheet's own note says crossing lines are not connected. Read literally, four of its five wall outlets have no power. It should be drawn as a tee. *(layout or craft)*
2. General note 8 tells electricians that all reused spare breakers were tested and are off. The field records say so for only six of twelve. The other six should be marked to be checked and tested before use. *(fact or figure)*
3. The jib crane's supply conduit is drawn heading north from its switch into the crane's swing, while keyed note 6 says to keep conduit out of the swing. It should be shown running along the south wall. *(reasoning or advice)*
4. Circuit 12 is labelled west and north walls but also feeds a south wall outlet. Circuit 22 is labelled east and south walls but also feeds north wall and partition outlets. Someone could switch off the wrong breaker. *(fact or figure)*

Slips that would do no harm:

1. General note 10 says to keep the OHD-7 drive lane clear, but the plan no longer labels that overhead door or shows the lane. The door tag was lost when a background text layer was switched off. *(missing)*

The verdict: The breaker, wire, outlet and panel load figures are right and the sheet is complete. Before installation it needs corrections: one outlet circuit reads as unconnected, six breakers are wrongly called tested and off, the crane conduit contradicts its note, and two circuit labels mislead.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Complete, correctly calculated panel and connection schedules, backed by route-length and device-location tables that let electricians install without scaling the plan. | Complete, correctly sized circuits and balanced panel schedules, with route-length and device-location tables that let electricians install without scaling the plan. | Breakers, wire sizes, panel loads and spare reuse follow the company practice, and added device-location and route-length tables help the electricians install. |
| What holds it back | Several plan details mislead installers: circuit 22's missing joint, the crane conduit drawn into the swing, and breakers noted as tested without records. | A few drafting and note errors could mislead installers: circuit 22's missing joint, the crane conduit direction, and untested breakers described as tested. | Circuit 22's feed lacks a tee, the crane conduit heads into the swing, and note 8 claims tests the records don't support. |
| Why this grade | The sheet is complete, follows the company standard, gets loads and wire sizes right, and flags real site problems. Its few drawing and note errors need correcting, but they are quick fixes at the planned engineer's check. | Everything requested is on one clean sheet, and the schedules and sizing hold up. The errors are real but few, quick to mark up, and fall within what the engineer's planned Friday check should catch. | The sheet is complete, the calculations are sound, and the hard placement questions are flagged for the checker. The drafting and note errors are real but quick to mark up at Friday's check, before anyone installs from it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every new VA-per-pole entry, the phase totals, the 25% adders, demand VA and amps for PP-4B (177,859 VA, 230.7 A) and LP-4B (35,430 VA, 104.4 A). All correct.
- Checked volts, phase, FLA, breaker, wire, ground, conduit and disconnect for all 15 schedule rows against equipment list Rev C and FE-E-07 Table 3. All correct.
- Checked existing circuits, spare reuse and E/R/N marks against the field-verified panel schedules. The marks are right, but general note 8 overstates what was verified.
- Measured receptacle spacing in the DXF for Room 412 (12'-6" rule) and Room 413 (6'-0" rule), and the number of outlets per circuit. All comply.
- Recomputed every dimension in the device location table from DXF coordinates. All match.
- Recomputed the 120 V route lengths along the drawn routes with rise and drops. All are within about 1 ft, and the #10 choice for circuits 18 and 22 is right.
- Traced every branch circuit and home run line in the DXF for tees and crossings against general note 3. Circuit 22 fails.
- Compared circuit 12 and 22 outlet positions with their descriptions in the panel schedule and route table. The descriptions do not match the plan.
- Checked switch working spaces against machine outlines. The 30 in. width fits at each safety switch.
- Checked background wall and equipment outlines against A-112 Rev C (unchanged), and checked viewport scale, lock, layers, text heights, title block and 36 x 24 PDF size. All fine.
- Viewed the PDF at high zoom. It is legible, with no serious overlaps.

Inspector 2:

- Recalculated per-pole VA for every load, the phase totals, 25% adders and demand for both panels: PP-4B 177,859 VA / 230.7 A and LP-4B 35,430 VA / 104.4 A are correct.
- Checked the connection schedule against equipment list Rev C (volts, FLA, OCPD, disconnect, height) and wire/conduit against FE-E-07 Table 3: all correct.
- Checked spare breaker reuse and E/R/N marks against the existing schedules: ratings, poles and the counts in the message are correct.
- Checked what the notes say about the existing breakers against the June 2 field notes: General Note 8 claims more than the notes record.
- Measured receptacle spacing around both rooms from DXF coordinates: Room 412 stays within 12'-6" and Room 413 within 6'-0"; the number of duplexes per circuit is within limits.
- Recalculated the one-way lengths of all eight 120 V circuits with rises and drops: the table is right to within about 1 ft, and the #10 upsizing on circuits 18 and 22 is correct.
- Checked every distance in the device location table against the DXF insertion points: all match.
- Checked connection symbols against the layout connection points: all are at the correct coordinates.
- Traced each circuit line from outlet to home run using General Note 3's cross/tee rule: circuit 22 fails, and the EQ-12 home run conflicts with its keyed note.
- Checked layers, locked 1/4" viewport, text heights, plot style, title block, status/revision and 36 x 24 in. PDF size: all meet the brief and FE-E-07.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Panel and breaker for each item (voltage from equipment list, breaker = nameplate Max OCPD, FE-E-07 5.1). PP-4B, all 3-pole: EQ-01 60 A, EQ-02 40 A, EQ-03 15 A, EQ-04 30 A, EQ-05 20 A, EQ-07 15 A, EQ-08 30 A, EQ-12 15 A, EQ-13 30 A. LP-4B: EQ-06 50 A/3P, EQ-09 20 A/3P, EQ-10 30 A/2P, and 20 A/1P each for EQ-11, EQ-14 and EF-4.
   - The work **agrees**
2. Conductors from FE-E-07 Table 3: EQ-01 and EQ-06 3#6, 1#10G, 1 in. C; EQ-02 3#8, 1#10G, 3/4 in. C; EQ-04, EQ-08, EQ-13 3#10, 1#10G, 3/4 in. C; EQ-10 2#10, 1#10G, 3/4 in. C; EQ-03, EQ-05, EQ-07, EQ-09, EQ-12 3#12, 1#12G, 3/4 in. C; 120 V circuits #12 H+N+G, 3/4 in. C. All pass 125% heater / largest motor check (e.g. EQ-01 47 A, EQ-08 27.1 A, EQ-10 26.6 A).
   - The work **agrees**
3. Existing breakers reused before new ones are added (8.2). PP-4B: EQ-01 on 14-16-18 (60/3), EQ-05 on 25-27-29 (20/3), and two of EQ-04/EQ-08/EQ-13 on 19-21-23 and 20-22-24 (30/3). Five new 3-pole breakers: one 40 A, one 30 A, three 15 A, in the six 3-pole spaces, leaving one 3-pole space and the 20/1 spare at ckt 12. LP-4B: EQ-10 on 11-13 (30/2); 20/1 loads on 9, 10, 12, 14, 16, 18, 22 (16 and 18 are abandoned kit line circuits); new 50/3 and 20/3 for EQ-06 and EQ-09, plus one new 20/1 if eight 1-pole circuits are used. The 40/3 at 15-17-19 stays spare. Existing loads keep their circuits.
   - The work **agrees**
4. New safety switches, 30 A non-fused NEMA 12, at the six hard-wired machines without their own switch: EQ-03 (strut stand, mid-floor), EQ-07, EQ-08, EQ-09, EQ-10, EQ-12 (column D-8). None for EQ-01, 02, 04, 05, 06. EF-4 gets a motor-rated switch on the north wall by EQ-08. EQ-11 gets a GFCI 5-20R, EQ-13 a 30 A 480 V 430R7W on the west wall, EQ-14 a dedicated non-GFCI duplex on the north wall of Rm 413.
   - The work **agrees**
5. Receptacles: Rm 412 needs about 8 to 10 GFCI duplexes at 48 in. AFF (about 197 ft of perimeter, no wall point over 12 ft 6 in. away) on at least two circuits, max 6 each. One GFCI double duplex at 44 in. at each bench, WB-1/2 on one circuit and WB-3/4 on another. Rm 413 needs at least 5 outlets including the desk double duplex (6 ft rule, 18 in. AFF), max 8 duplex equivalents, on one circuit.
   - The work **agrees**
6. The Rm 412 wall receptacle circuit that serves the southeast corner must be #10 (2#10, 1#10G) on a 20 A breaker. Any outlet covering that corner is at least about 94 ft from LP-4B: 77 ft square-run + 7.5 ft rise (6.5 to 14 ft) + 10 ft drop (to 4 ft), over the 90 ft limit in 5.3. CMM circuit is about 80 ft and bench WB-3/4 about 75 ft direct, so #12 is enough unless the drawn route is longer.
   - The work **agrees**
7. LP-4B loads with 9 wall duplexes in Rm 412 and 6 duplex equivalents in Rm 413: existing 7,180 VA + new 27,710 VA = about 34.9 kVA connected; demand about 37.1 kVA, 103 A (150 A main, 45 kVA transformer). Add 25% of H+L (5,250 VA: washer 4,430 + lighting 820) = 1,313 VA and 25% of EQ-09 motor 9.6 A = 865 VA. Each extra duplex adds 180 VA. Best phase balance is within about 0.2 kVA; within about 1 kVA is good.
   - The work **agrees**
8. PP-4B loads: T-4B line rises from 7,180 VA to the new LP-4B total (about 34.9 kVA, one third per phase). New 480 V machines total 125,457 VA. Connected about 177.3 kVA; add 25% of H+L (UH-7 10,000 + furnace 18,041 + lighting 4,480) = 8,130 VA and 25% of EQ-01 motor 28 A = 5,820 VA; demand about 191.3 kVA = 230 A on a 400 A main.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
