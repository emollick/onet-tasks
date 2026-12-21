# Design a vacuum gripper for panel blanks

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16522

> **O\*NET task:** Design end-of-arm tooling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design one robot-mounted vacuum tool that lifts four different sheet-metal blanks and hangs them on a powder-coating line, with drawings, a cut file and load figures. |
|:---|:---|
| Employer (invented) | Manzano Fluid Power & Automation, Albuquerque, NM |
| To hand over | PDF drawing set with parts list and pick positions, plate DXF, one-page sizing sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 10 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Garcia, Manufacturing Engineer, Alameda Cooler Works  
> **To:** Abebe Franklin, Manzano Fluid Power & Automation (abebe.franklin@manzanofluidpower.com)  
> **Cc:** Lucas Butler  
> **Date:** Tuesday, February 10, 2026, 7:42 AM  
> **Subject:** Vacuum tool for powder line robot, need drawings Thursday
>
> Abebe,
>
> PO 26-0318 is in for the gripper on powder line 1. Please design the vacuum tool that takes flat blanks off the cart and hangs them on the line.
>
> Four blanks, one tool, no changeover. They are the green rows in the schedule, and the DXFs are as they come off the turret press. Station limits are on HS-04. The hook strip grew to 4 inches in rev B, so use that one. Robot sheet and the Kolbrand pages your counter sent me are attached too.
>
> We are cutting the plate here from our own 1/4 aluminum. It is on the laser Friday morning. You supply everything else that goes on it.
>
> By end of day Thursday I need:
>
> 1. Drawing set, PDF. The assembled tool with a parts list (Kolbrand order codes, quantities, hardware), the plate fully dimensioned in inches, and a sheet showing where the cups land on each of the four blanks. Give me the pick position for each blank, flange center measured from the lower left corner of the blank, hook edge up. David Martin will teach from those numbers.
> 2. Plate DXF, ready to cut.
> 3. One page of numbers, PDF: holding force, grip time, tool weight and payload. Lucas needs it for the risk assessment file.
>
> One vacuum circuit or two is your call, as long as it runs on the signals we have at the wrist. Round cups only, and nothing that needs a mill. Hoses and the cable just need to be listed and shown roughly where they run.
>
> Put your drawing number on it and call it rev A.
>
> Carolyn Garcia  
> Alameda Cooler Works

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Blank\_schedule\_powder\_line\_1.xlsx](inputs/Blank_schedule_powder_line_1.xlsx) · Excel workbook, 7 KB
- [Brennholt\_R12\_tool\_flange\_datasheet.pdf](inputs/Brennholt_R12_tool_flange_datasheet.pdf) · PDF, 6 KB
- [EC-2201\_C.dxf](inputs/EC-2201_C.dxf) · CAD drawing (DXF), 17 KB
- [EC-2214\_F.dxf](inputs/EC-2214_F.dxf) · CAD drawing (DXF), 17 KB
- [EC-2226\_D.dxf](inputs/EC-2226_D.dxf) · CAD drawing (DXF), 23 KB
- [EC-2240\_B.dxf](inputs/EC-2240_B.dxf) · CAD drawing (DXF), 17 KB
- [HS-04\_load\_station.pdf](inputs/HS-04_load_station.pdf) · PDF, 6 KB
- [Kolbrand\_vacuum\_catalog\_extract.pdf](inputs/Kolbrand_vacuum_catalog_extract.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MFP-26-0318-1\_plate\_revA.dxf](output/MFP-26-0318-1_plate_revA.dxf) · CAD drawing (DXF), 48 KB
- [MFP-26-0318\_drawings\_revA.pdf](output/MFP-26-0318_drawings_revA.pdf) · PDF, 72 KB
- [MFP-26-0318\_numbers\_revA.pdf](output/MFP-26-0318_numbers_revA.pdf) · PDF, 6 KB

MFP-26-0318-1\_plate\_revA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MFP-26-0318-1_plate_revA.dxf, page 1" width="420"></a>

MFP-26-0318\_drawings\_revA.pdf (the first 1 of 4 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="MFP-26-0318_drawings_revA.pdf, page 1" width="420"></a>

MFP-26-0318\_numbers\_revA.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="MFP-26-0318_numbers_revA.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The vacuum tool for powder line 1 is ready as drawing MFP-26-0318 rev A. You have the drawing set, the plate DXF and the page of numbers for Lucas. I built the drawing number from your PO.
>
> One tool handles all four blanks with no changeover. It uses six Kolbrand OG-60-N cups on spring compensators, and one VE-10 ejector on one vacuum circuit. That takes both wrist outputs and one input, leaving one input spare. All six cups land on solid metal on every blank and clear the 4 in. hook strip.
>
> **Pick positions for David** (flange center from the lower left corner, hook edge up, inches):
>
> | Blank | X | Y |
> |---|---|---|
> | EC-2201 | 17.00 | 17.00 |
> | EC-2214 | 15.00 | 15.50 |
> | EC-2226 | 14.00 | 16.00 |
> | EC-2240 | 12.32 | 8.60 |
>
> The robot flange +Y (dowel hole) points to the hook edge. Robot +X then runs opposite to blank X. Teaching heights are on sheet 2.
>
> **Worst case, all on EC-2201 (calculated, not tested):**
>
> | | Result | Limit |
> |---|---|---|
> | Holding safety factor, vertical, light oil | 3.3 | 2.5 min |
> | Grip time, before valve and signal delay | 0.28 s | 0.5 s max |
> | Tool weight | 6.1 lb | – |
> | Share of robot rating, tool plus blank | 73% | 90% max |
>
> **Friday's plate:** the file is 1:1 with no kerf allowance. Etch the robot side. The only work after the laser is the dowel hole, drilled 5.8 mm and reamed 6 mm H7.
>
> **Please check on your side:**
> 1. Do you have the robot accessory bag, R12-ACC-04? The centering disc and dowel come from it, and they are the only parts besides the plate that we are not supplying.
> 2. Can the stack sit within 0.12 in. of the taught position? EC-2214 and EC-2240 have the least room around the cups.
> 3. Is wrist rotation limited to 120°/s with a blank? The robot's inertia limit assumes it, and HS-04 doesn't show the setting.
>
> **For Lucas:**
> - **Wet oil:** EC-2201 drops to a safety factor of 2.4, under the 2.5 target. Wipe any sheets that come off the press wet.
> - **Double blanks:** two stuck EC-2201 sheets would overload the robot, and the tool can't detect that. The double-blank check at the cart has to be working.
> - **Power or air loss:** the ejector holds vacuum, but Kolbrand gives no hold time. It needs to be measured on the finished tool.
> - **EC-2226:** it overhangs the cups by 9.9 in. against a 10 in. guide for plain sheet, and this one is slotted. Watch it on the first slow cycles.
>
> **Still open with us:** Kolbrand states in print only that the compensators are silicone free. We need the same in writing for the cups, ejector, manifold, tube, fittings and cable before we ship. We also need to check the cable pinout before it is plugged in, because the catalog doesn't give it.
>
> The drawn, checked and approved boxes are blank for signature.
>
> Files are in output/:
> - MFP-26-0318_drawings_revA.pdf
> - MFP-26-0318-1_plate_revA.dxf
> - MFP-26-0318_numbers_revA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The cutting file matches the drawing, and all six cups land on solid metal on all four blanks. Grip, timing and weight are within limits. The one wrong table row understates the spare room and changes nothing.
- **Nothing** (counts). The cut file matches the drawing, the cups land on clear sheet on all four blanks, and the weights and forces hold up. The one wrong table row understates the spare room, so nobody would act differently.
- **Nothing**. The cutting file matches the drawing, the cups land on clear metal on all four blanks, and the pick positions and parts work. The one wrong table row understates clearance, so the tool fits better than stated.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The checks table on sheet 4 gives the plate's clearance inside the station limit as 5.62, 3.62, 2.62 and 0.30 in. The plate as drawn has 6.00, 4.00, 3.00 and 0.68 in. It still fits on all four blanks. *(fact or figure)*

The verdict: A complete, usable gripper design: the cups, pick positions, plate cut file, holding force, grip time and payload all check out against the supplied data. The only error found is one row of clearance figures that understates the plate's room, which does no harm.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | One six-cup tool seals on all four blanks with proven clearances, and the plate file is ready to cut as drawn. | One six-cup tool seals on all four blanks and meets every station, robot and catalog limit, with a plate file ready for the laser. | One six-cup tool clears every hole, slot and edge on all four blanks, with a ready-to-cut plate file and usable pick positions. |
| What holds it back | One row of the checks table understates the plate's clearance, and the drawn, checked and approved boxes are blank. | One row in the checks table understates the plate's clearance, and the drawn, checked and approved boxes are blank. | One row of the clearance table disagrees with the drawn plate, and the drawn, checked and approved boxes are blank. |
| Why this grade | Every cup lands on clean metal, the cut file matches the drawing, and the force, time and payload figures hold up. It also flags real risks such as wet oil and double sheets. The only slip is harmless. | Everything asked for is here and usable on Friday. The design avoids the traps in the files, such as altitude, oil, silicone and the wider hook strip. The only confirmed error is harmless and errs on the safe side. | Everything requested is there and usable on Friday. It handles the easily missed points: thin air at altitude, oily sheets, the mirrored robot flange and the silicone ban. The one wrong table row understates clearance and harms nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The cutting file, dimensions, cup positions and load figures agree with the supplied documents. The two known slips, an understated clearance and one loosely worded note, would not change what anyone cuts, buys, builds or teaches.
- **Nothing** (counts). The cutting file matches the drawing, the cups land on solid metal on all four blanks, and the load figures hold up. The two slips, a cautious clearance row and a loosely worded note, change nothing anyone does.
- **Nothing**. The cut file matches the plate drawing, the cups land on solid metal on all four blanks, and the force and payload figures hold. The two known slips change nothing in cutting, building or teaching.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The checks table on sheet 4 gives the plate's clearance inside the station limit as 5.62, 3.62, 2.62 and 0.30 in. The plate as drawn has 6.00, 4.00, 3.00 and 0.68 in. The error is on the safe side. *(fact or figure)*
2. Assembly note 4 says nothing but the cup lips may stand outside the plate. The plan on the same sheet shows the air union and several tubes outside it. They stay within the station limit, so only the note needs correcting. *(wording)*

The verdict: A sound, complete gripper design: the cups land on solid metal on all four blanks, and the holding force, grip time, payload and cut file check out. Only two harmless slips: one understated clearance row and one assembly note that contradicts its drawing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | One simple six-cup tool clears every hole, edge and the 4-inch hook strip on all four blanks, with a plate file ready to cut. | One six-cup tool fits all four blanks within every station, robot and catalog limit, with a plate file ready to cut and clear pick positions. | One simple six-cup tool lands on solid metal on all four blanks, with a cut-ready plate file and correct teaching positions. |
| What holds it back | Two small drawing slips remain: understated plate clearances on sheet 4, and an assembly note that contradicts the tube runs shown. | Small drawing slips remain: a clearance row that disagrees with the plate as drawn, and an assembly note its own plan view contradicts. | Small drawing inconsistencies remain: understated plate clearances on sheet 4, and an assembly note that contradicts the tube and union routing shown. |
| Why this grade | Everything asked for is there and usable on Friday. It handles traps many would miss, such as altitude, oily sheet, mirrored flange direction and wrist clearance, and warns honestly about remaining risks. The slips are harmless. | Everything requested is there and usable on Friday. It caught the easily missed traps: altitude, oil friction, silicone, the wider hook strip and wrist clearance. It also warns honestly about remaining risks, and its two slips are harmless. | The plate can be cut Friday, the pick positions check out against the blank files, and safety limits are met. It also warns about wet oil, double sheets and robot orientation. The two slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cup positions on all four blank DXFs: every cup lands on solid metal. Minimum lip clearance worked out at 2.65 / 0.45 / 0.54 / 0.47 in., matching sheet 4 and above the 0.315 in. minimum.
- HS-04 hook strip (4.0 in.) and 1.0 in. side limits: cup lips are inside by 5.54 / 3.54 / 2.54 / 0.22 in., matching sheet 4. The 'Plate inside' row did not match (see mistakes).
- Pick positions, cup centres and hook-hole heights: all agree with the DXF geometry and with each other.
- Flange orientation: dowel at +Y to the hook edge, connector (-X) on the right seen from the robot side. Correct against the Brennholt sheet, and the plate is not mirrored.
- Plate DXF: inch units, closed outline, entities only on CUT and ETCH, smallest hole 0.177 in. All holes and dimensions match sheet 3. Plate weight recalculated at 2.88 lb.
- Flange joint: M6 engagement 8.05 mm (7 to 10 allowed), and disc and dowel depths fit. Ejector (79.9 mm) and manifold (78.9 mm) stay outside the 75 mm wrist radius.
- Holding force: 84.3 kPa, 60% switch setting, 121.4 N per cup, 729 N total. Safety factors 3.33 / 3.81 / 6.22 / 8.30, and 2.38 for EC-2201 with wet oil. All confirmed.
- Grip time: 118 cm³ x 2.4 s/L = 0.28 s, confirmed.
- Payload: combined mass, centre-of-mass offset, 73% share, inertia (0.84 / 0.75 / 0.45 / 0.27 kg·m²) and moment all recalculated and confirmed.
- Overhang (9.9 of 10 in. on EC-2226) and cup spacing (18.4 of 20 in.): confirmed within the Kolbrand guide.
- Parts list: order codes, quantities, screw lengths, no silicone cups, and signal count (2 outputs, 1 input) agree with the catalog and HS-04.
- Teaching heights 64.3 / 54.3 / 60.4 mm and the 3/8 in. out-of-level allowance: consistent with the 15 mm stroke and cup heights.
- All page images checked: views are to the stated scale, readable, and every requested item is present.

Inspector 2:

- Pick positions and cup centers: rebuilt all four blanks from the DXFs. All 24 cup centers, the hook-hole heights and the blank weights check out.
- Cup clearances: my lip-to-edge/hole, lip-to-notch-line, lip-to-HS-04 and overhang figures match sheet 4. The smallest lip gap is 0.45 in. against 0.315 in. No cup is in the 4 in. hook strip.
- Plate inside the HS-04 dashed line: the sheet 4 row does not match the plate. True margins are 6.00, 4.00, 3.00 and 0.68 in. All still pass.
- Holding force: 84.3 kPa, 50.6 kPa switch setting, 121.4 N per cup, safety factors 3.33 / 3.81 / 6.22 / 8.30 and wet oil 2.38 all reproduce.
- Grip time: 118 cm3 x 2.4 s/L = 0.28 s. The VE-07 and VE-15 comparisons are also right.
- Tool weight and payload: plate 2.88 lb from DXF area, tool 2.77 kg, offsets 35 to 43 mm, 73% of rating, inertia 0.84 kg·m2 and moment 4.8 Nm all reproduce.
- Plate DXF: inch units, closed CUT profiles, only CUT and ETCH entities, 20 corners of R.50. Hole sizes and positions match the sheet 3 table and the flange, VE-10, MB-6 and LC-15 patterns.
- Flange orientation: seen from the robot side, flange +X runs opposite to blank X and the connector is on the right. The drawing, etch and message agree with the R12 sheet.
- Flange joint: M6 engagement is 8.0 mm, and the disc and dowel stay inside the plate. The ejector and manifold clear the 75 mm wrist radius.
- Teaching heights: 64.3, 54.3 and 60.4 mm are right. The +2.5 / -5 mm window works with a 3/8 in. out-of-level stack.
- Order codes, quantities, screw lengths, signal count and pin table agree with the Kolbrand and R12 sheets. All three requested files are present.
- Page images: all sheets are readable. Assembly note 4 on sheet 1 conflicts with the union and tubes drawn on the same sheet.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Both faults are harmless in practice: clearances are understated yet still pass, and the misworded note does not change the drawn routing, which stays inside the station limit. The plate, pick positions and calculations can be used as issued.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The design, dimensions, DXF and numbers are sound; the sheet-4 plate clearances are conservative and can stand. Only note 4 contradicts the plan and needs rewording before issue.
  - Correct assembly note 4 on sheet 1 so the air union, hoses and cable may stand outside the plate within the HS-04 station limit. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing load: EC-2201, 13.17 lb (5.97 kg), held vertical at 3 m/s2. Required total cup force = 5.97 x (9.81+3.0) x 2.5 / 0.35 = about 547 N, using the OG oil-grip cup on light oil. Horizontal pick (S = 2.0) needs only about 153 N.
   - The work **agrees**
2. Working vacuum: 4,990 ft gives about 84.3 kPa atmosphere; 60% switch setting = about 50.6 kPa. Cup force is 0.843 of catalog: OG-50 = 84.3 N, OG-60 = 121.4 N, OG-80 = 216 N.
   - The work **agrees**
3. Cup choice: 6 x OG-60-N gives 728 N, S = 3.3 (pass); 8 x OG-50-N gives 674 N, S = 3.1 (pass). 6 x OG-50 gives S = 2.3 and 4 x OG-60 gives S = 2.2 (both below 2.5). SF cups are silicone and barred; BL cups are not for vertical use. OG-80 needs a 3.98 in solid strip and the EC-2226 ribs are 3.75 in.
   - The work **agrees**
4. Cup pattern: with OG-60 cups in two vertical columns, columns sit about 18.0 to 18.75 in apart (set by the EC-2226 ribs centered 18.55 in apart) with outer rows at least 12 in apart (22 ga overhang limit of 10 in on the 32 in EC-2226). Checked example: columns at +/-9.25 in, rows at -6.5, 0, +6.5 in, plate 21.5 x 15.5 in.
   - The work **agrees**
5. Pick positions for that example, flange center from lower left corner: EC-2201 (17.0, 17.0), EC-2214 (15.0, 13.875), EC-2226 (14.0, 16.125), EC-2240 (12.25, 9.0). Other patterns give other positions; every one must keep lips 8 mm from edges and openings, tool 1.0 in inside three sides and 4.0 in below the hook edge.
   - The work **agrees**
6. Level compensator: LC-15 (14.5 mm plate hole, 30 N side load). With six cups the side load is 76.5/6 = 12.8 N, over the LC-10 limit of 12 N; stack tilt of 3/8 in is 9.5 mm.
   - The work **agrees**
7. Grip time: about 0.12 liter for six OG-60, compensators, tube and manifold. VE-10 about 0.29 s and VE-15 about 0.17 s meet 0.5 s; VE-07 about 0.74 s does not. One VE ejector uses the 2 outputs and 1 of the 2 inputs at the wrist.
   - The work **agrees**
8. Payload: center of mass is near 35 to 55 mm from the flange face, so the rating is about 12.0 kg and the 90% limit about 10.8 kg. Tool must stay under about 4.8 kg. An uncut 21.5 x 15.5 in plate comes to about 11.0 kg total and fails; an H-shaped or lightened plate gives about 9.5 kg. Flange screws M6 x 16 (about 8 mm engagement with a washer).
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16522-design-a-vacuum-gripper-for-panel-blanks/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16522-design-a-vacuum-gripper-for-table-tops/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
