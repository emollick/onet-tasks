# Design the Laurel Bluff Sector 3 water mains

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › everyday assignment for O\*NET task 16347

> **O\*NET task:** Design water distribution systems for potable or non-potable water.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the water mains, valves, hydrants and services for a 68-lot subdivision near Birmingham, and prepare the plan sheet and hydraulic calculations for the water utility's review. |
|:---|:---|
| Employer (invented) | Hollis & Crane Homes, Inc., Birmingham, AL |
| To hand over | Water distribution plan sheet (PDF and DXF) and hydraulic calculation workbook (Excel) |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **30 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 30 minutes, 32 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order LDE-26-0218**  
> **Queue:** Land Development Engineering, Utility Design  
> **Project:** Laurel Bluff Sector 3 (Job LB-3), 68 lots  
> **Opened by:** Alexis Papadakis, Land Development Manager, Hollis & Crane Homes, Inc.  
> **Opened:** Tuesday, February 10, 2026  
> **Due:** Friday, February 20, 2026, noon
>
> **Request**
>
> Design the water distribution system for Laurel Bluff Sector 3 and prepare the submittal to Jones Valley Water Board (JVWB). It goes to Vincent Russell at JVWB, Project No. D-26-014. He reviews the plan and the calculations together and will not open one without the other.
>
> Deliver:
>
> 1. **Water distribution plan**, 22x34, on our border, sheet W-1 (W-2 if you need it). PDF and DXF. Everything in Section 10 of the JVWB standards goes on the sheet, tables included.
> 2. **Hydraulic calculations**, Excel workbook, per Section 3.7.
>
> **Requirements**
>
> - Connect at both points in the availability letter.
> - Lots, roads, storm and sanitary are fixed. Dennis Alvarez has released them for construction. If water conflicts with storm or sewer, water moves.
> - I will not pay for 12-inch main unless the workbook includes the run that shows 8-inch failing. Where you use it, show that a shorter length also fails.
> - Junction, hydrant and pipe names must be identical on the plan and in the workbook. Our last submittal came back for this.
> - Kevin Contreras in Purchasing buys from the material schedule and the PRV lot list. Quantities must match what is drawn.
> - Leave the seal, CHECKED BY and utility approval blocks blank. Eric Fernandez, PE, checks and seals.
>
> **Attached**
>
> - LB3_Base.dxf, and LB3_Base.pdf (plot of the same)
> - LB3_Lot_Road_Utility_Tables.xlsx
> - HCH_Border_22x34.dxf
> - JVWB_Availability_Letter_D-26-014.pdf
> - JVWB_Flow_Test_FT-26-003.pdf
> - JVWB_Developer_Water_Main_Standards.pdf
>
> Questions on the request: apapadakis@holliscranehomes.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HCH\_Border\_22x34.dxf](inputs/HCH_Border_22x34.dxf) · CAD drawing (DXF), 64 KB
- [JVWB\_Availability\_Letter\_D-26-014.pdf](inputs/JVWB_Availability_Letter_D-26-014.pdf) · PDF, 4 KB
- [JVWB\_Developer\_Water\_Main\_Standards.pdf](inputs/JVWB_Developer_Water_Main_Standards.pdf) · PDF, 10 KB
- [JVWB\_Flow\_Test\_FT-26-003.pdf](inputs/JVWB_Flow_Test_FT-26-003.pdf) · PDF, 3 KB
- [LB3\_Base.dxf](inputs/LB3_Base.dxf) · CAD drawing (DXF), 261 KB
- [LB3\_Base.pdf](inputs/LB3_Base.pdf) · PDF, 437 KB
- [LB3\_Lot\_Road\_Utility\_Tables.xlsx](inputs/LB3_Lot_Road_Utility_Tables.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LB3\_Hydraulic\_Calculations.xlsx](output/LB3_Hydraulic_Calculations.xlsx) · Excel workbook, 212 KB
- [LB3\_Water\_Distribution\_Plan\_W-1\_W-2.dxf](output/LB3_Water_Distribution_Plan_W-1_W-2.dxf) · CAD drawing (DXF), 757 KB
- [LB3\_Water\_Distribution\_Plan\_W-1\_W-2.pdf](output/LB3_Water_Distribution_Plan_W-1_W-2.pdf) · PDF, 448 KB

LB3\_Water\_Distribution\_Plan\_W-1\_W-2.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LB3_Water_Distribution_Plan_W-1_W-2.dxf, page 1" width="420"></a>

LB3\_Water\_Distribution\_Plan\_W-1\_W-2.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LB3_Water_Distribution_Plan_W-1_W-2.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="LB3_Water_Distribution_Plan_W-1_W-2.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Alexis,
>
> The water plan (W-1 and W-2) and the hydraulic workbook for JVWB D-26-014 are ready for Eric to check. Send both to Vincent together. The design meets every limit in Table 3-1, but two margins are thin.
>
> | Check | Result | Limit |
> |---|---|---|
> | Fire flow, 1,500 gpm at FH-5 (Quarryman bulb) | 20.8 psi | 20 psi minimum |
> | Peak hour, lowest lot (Lot 158) | 35.9 psi | 35 psi minimum |
> | Highest velocity, fire flow | 9.6 ft/s | 10 ft/s maximum |
>
> **Main sizes**
> - **12-inch:** 757 ft, from Old Tramway Road to Quarryman Court.
>     - All 8-inch gives 16.7 psi at FH-5, which fails.
>     - All nine shorter 12-inch layouts also fail. The best of them gives 19.6 psi. Every run is in the workbook.
> - **8-inch:** 2,941 ft.
> - **4-inch:** 261 ft, in Slate Hollow Cove.
>
> **Storm and sewer conflicts:** Water moves; storm and sewer stay as released.
> - The 12-inch main drops under the 30-inch storm at Laurel Bluff Drive Sta 11+15.
> - The 8-inch main passes under the 24-inch storm and over the sewer at Slate Hollow Cove.
>
> **For you**
> - Hold the finished floors on Lots 154–158. They sit near 36 psi at peak hour, and raising Lot 158 about 2 ft puts it below 35 psi.
> - Keep driveways 5 ft clear of the eight hydrants. Driveways are not on the base drawing.
>
> **For Kevin**
> - The material schedule and the list of 35 PRV lots are on W-1 and repeated in the workbook.
> - I measured pipe and copper lengths and counted services and PRV lots back from the drawing, and they match.
> - Pipe quantities have no waste allowance. PRVs are not in the schedule because JVWB makes them the builder's item.
>
> **For Eric**
> - FH-5 passes at the required C = 130. It drops below 20 psi at C = 125.
> - FH-1 is 495 ft from existing hydrant EH-2217, against a 500 ft limit. Don't let it shift north in the field.
> - The sheets state that JVWB opens the closed 8-inch valve at Sector 2 when the main goes into service. The availability letter says only that the valve stays in place, so please confirm this with Vincent.
> - I ran the 4-inch main 40 ft past the bulb center so the blow-off sits behind the curb. I did not have Standard Detail W-14 to check it against.
>
> The seal, CHECKED BY and utility approval blocks are blank. I also left DRAWN BY blank for you to fill in. I dated the sheets 02/20/2026, the due date; change it if you issue on another day.
>
> Files are in /work/output:
> - LB3_Water_Distribution_Plan_W-1_W-2.pdf
> - LB3_Water_Distribution_Plan_W-1_W-2.dxf
> - LB3_Hydraulic_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 45 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The design meets the water board's rules, calculations and drawings agree, and the larger pipe is justified. One missing gasket, one unexplained pipe-joint spacing and a clipped label are small slips that would not stop submission.
- **Nothing** (the middle answer). The design meets the water board's pressure, fire flow and clearance rules, the larger pipe is justified, and plan and workbook agree. One missing gasket, one unexplained pipe joint and one clipped label are ordinary slips that stop nobody.
- **Nothing**. The design meets the water board's limits, the larger pipe is justified, and names match between plan and workbook. One missing gasket, one pipe-joint note and a clipped label are small slips that change nothing important.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **37 minutes**
  - Add one 6 in. restrained gasket for the FH-5 hydrant pipe to item 30 of the material schedule, raise the total to 158, and reissue the drawing and PDF. (12 minutes)
  - Work out pipe lengths and joint positions for C-3 and C-4, such as cut pipes meeting midway, add the exception to the plan, and adjust the 8 in. gasket count if needed. (25 minutes)
- **45 minutes** (counts)
  - Work out the joints on the 22 ft hydrant pipe, add one 6 in. restrained gasket to schedule item 30, raise its total to 158, and reissue the drawing and PDF. (15 minutes)
  - Work out a pipe layout for C-3 and C-4, such as two cut lengths meeting midway, add it to the notes and Detail C, and recheck the 8 in. gasket count. (30 minutes)
- **50 minutes**
  - Add one 6 in. restrained gasket for the FH-5 hydrant pipe to line 30 of the material schedule, correct the total, and reissue the PDF and DXF drawings. (15 minutes)
  - Work out where pipe joints fall at C-3 and C-4, add that layout as an exception on both sheets, and adjust the 8 in. gasket count if cut pipes add joints. (35 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The material schedule lists no 6 in. restrained gasket. The 22 ft pipe to hydrant FH-5 is longer than one 18 ft length, so it needs at least one. Purchasing, which buys from this list, would come up short. *(missing)*
2. The plan says to center a full 18 ft pipe length on every sewer and storm crossing. Crossings C-3 and C-4 are only 14 ft apart, so this is impossible there. The plan gives no joint layout or exception, though it does for C-6 and C-7. *(reasoning or advice)*

Slips that would do no harm:

1. On sheet W-1 the label for an existing sewer manhole is cut off at the edge of the plan view and reads 'EX M'. It should read 'EX MH 204'. *(layout or craft)*

The verdict: The design is sound: pressures, pipe sizes, hydrants, crossings and the proof for 12-inch pipe all check out, and names match between plan and workbook. It needs small fixes: a missing gasket, an unworkable pipe-centering instruction at one pair of crossings, and a clipped label.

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
| What it does best | The workbook solves every hydrant run live and shows 8-inch pipe and all nine shorter 12-inch options failing before adopting 757 feet. | The live workbook shows 8-inch main failing, tests all nine shorter 12-inch options, and uses the same names as the plan. | The hydraulic workbook is live and checks out, proving 8-inch fails and every shorter 12-inch option fails, with names matching the plan. |
| What holds it back | The material schedule omits a 6-inch restrained gasket, and the pipe-centering note cannot be followed where crossings C-3 and C-4 sit 14 feet apart. | The buying list omits 6-inch restrained gaskets, and the full-pipe-length rule cannot be met at crossings C-3 and C-4. | The material schedule omits the 6-inch restrained gasket for the FH-5 lead, and pipe joints at crossings C-3 and C-4 are left unresolved. |
| Why this grade | The design meets the water board's pressure, hydrant and clearance rules, proves the costly larger pipe is needed, and uses matching names throughout. The missing gasket and one unworkable joint note are quick fixes before sealing. | The design meets the water board's pressure, hydrant and clearance rules and proves the costly 12-inch pipe is needed. The missing gasket and one unresolved joint layout are small fixes the checking engineer could make quickly. | The design works, a separate check closely matched its critical pressures, and the plan carries every table the water board requires. The missing gasket and one unresolved joint layout are small fixes the checking engineer could mark up. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The design meets the water board's limits, and the plan and calculations agree. The missing cut-pipe note, one small gasket and a clipped label are minor slips that crews or purchasing settle routinely. It can go to Eric now.
- **Nothing** (the middle answer). The design meets the water board's limits, the 12-inch pipe is justified, and plan and workbook agree. One missing gasket, a missing pipe-cutting note and a clipped label would not stop checking, submittal or purchasing.
- **Nothing**. My own rerun of the fire-flow pressures and pipe sizing matched the workbook, and the pressure-valve lot list is right. One missing gasket, one unwritten pipe-cutting note and a clipped label would not stop checking, review or buying.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Work out shortened pipe lengths centered on crossings C-3 and C-4 with a joint midway, add that note to the plan, check the 8-inch gasket count, and reissue both drawing files. (20 minutes)
  - Add at least one 6-inch restrained gasket to the material schedule and raise the total of 157 to match, on sheet W-1 and in the workbook. (10 minutes)
- **30 minutes** (counts)
  - Add a note on the plan for crossings C-3 and C-4: cut two pipes to about 14 ft, each centered on its crossing, joint midway; then reissue PDF and DXF. (20 minutes)
  - Add one 6-inch restrained gasket for the FH-5 pipe and raise the total from 157 to 158, on the plan schedule and in the workbook. (10 minutes)
- **32 minutes**
  - Measure the gap between the two Quarryman Court crossings, add a note calling for two pipes cut to about 14 ft with the joint midway, and reissue the drawings. (20 minutes)
  - Add at least one 6-inch restrained gasket for the FH-5 pipe and raise the total, in both the plan's material schedule and the workbook's copy. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says to center a full pipe length on every sewer and storm crossing. At Quarryman Court the two crossings are only 14 ft apart, so 18 ft pipes cannot fit. It needs a cut-length note like the one given for Chert Ridge Loop. *(missing)*
2. The material schedule lists no 6-inch restrained gaskets. The 22 ft pipe to hydrant FH-5 is longer than one 18 ft length, so it has a joint that needs one. Purchasing would be at least one short. *(fact or figure)*

Slips that would do no harm:

1. On the printed sheet W-1, the label for an existing sewer manhole behind Lots 182 and 183 is cut off and reads "EX M". It should read "EX MH 204". The manhole itself is drawn correctly. *(layout or craft)*

The verdict: The design is sound: pressures, pipe sizes, hydrants, crossings and the pressure-valve lot list all check out, and plan and workbook agree. It needs small fixes: a pipe-cutting note at one pair of crossings, a missing gasket size and a clipped label.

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
| What it does best | It proves the 12-inch main is needed with live runs of all-8-inch and every shorter option, using names that match the plan. | The hydraulic design holds up on an independent check, and the workbook proves 8-inch and every shorter 12-inch layout fail. | It proves the 757 ft of 12-inch main is the shortest that works, with live calculations whose names and lengths match the drawings. |
| What holds it back | The Quarryman Court crossings need a cut-length pipe note, and the material schedule omits a 6-inch restrained gasket for the FH-5 lead. | The material schedule omits a 6-inch restrained gasket, and the Quarryman Court crossings lack the cut-length note needed for pipes 14 ft apart. | The pipe-joint instruction cannot be built at the Quarryman Court crossings, and the purchasing list omits a 6-inch restrained gasket. |
| Why this grade | The design meets every pressure and velocity limit, justifies the costly pipe, and resolves the storm and sewer conflicts. Plan and workbook agree. The confirmed errors are a missing note and one gasket, both easily fixed at the engineer's check. | The design meets the water board's limits, the plan and calculations match, and thin margins are stated openly. The missing gasket and one missing pipe-cutting note are quick fixes during the engineer's check. | The design meets every pressure, velocity and clearance limit, justifies the costly pipe, and includes all required tables. The two real mistakes need one note and one small part, which the checking engineer can fix quickly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent network model from the pipe table, supply curves and demands. All eight hydrant runs match the workbook. FH-5 gives 20.84 psi, and 16.75 psi with all 8-inch main.
- Checked supply: static HGL 884.32 and 883.98 less 15.9 ft, drops of 25.41 and 60.06 ft, flows of 2,176 and 856 gpm. All correct.
- Checked the peak hour sheet for continuity and loop closure. It balances, and Lot 158 at 35.92 psi is the lowest lot.
- Reviewed the 12-inch justification. All nine shorter combinations that change size only at street intersections are run, and all fail.
- Changed C to 125 in the workbook and recalculated. FH-5 drops to 19.92 psi, as the message says. Changed pipe sizes and demand also carry through.
- Assigned all 68 lots and both irrigation meters to the nearest junction myself. No errors.
- Recomputed static pressure by lot. 35 lots are above 80 psi, and the same 35 are tagged and listed on the plan.
- Measured the DXF. Pipe lengths, 19 ft offset, stations, 1,892 ft of copper and 70 services match the tables.
- Intersected the mains with every storm and sewer run. There are exactly seven crossings, and their elevations and clearances recompute correctly.
- Checked hydrant spacing (495 ft maximum), lot coverage (284 ft maximum), valve count and spacing, and cul-de-sac rules. All comply.
- Counted fittings, valves and MJ glands from the drawing. All match the schedule (22, 69, 32 and 4 glands).
- Checked joints on the hydrant leads. The 22 ft FH-5 lead has no 6-inch restrained gasket in the schedule.
- Checked the full-pipe-length rule at crossings. C-6 and C-7 are handled; C-3 and C-4 are not.
- Viewed both PDF sheets and rendered both DXF layouts. They are 22x34 on the company border, readable, with the seal, checked and approval blocks blank.

Inspector 2:

- Independent network solve (15 pipes, two supply curves, C=130): peak hour low is 35.9 psi at Lot 158. All eight hydrant runs match the workbook to 0.01 psi (FH-5 20.84 psi, top velocity 9.61 ft/s in P-8).
- Supply curves from FT-26-003: test flows, the 15.9 ft tank adjustment, and the 868.42 and 868.08 ft HGLs are all correct.
- 12-inch justification: I ran all-8-inch (16.75 psi) and every shorter 12-inch combination that changes size at an intersection. All nine fail, the best at 19.61 psi. 757 ft is the shortest that passes.
- Workbook recalculated in LibreOffice: no errors, and results update and close when C or diameter is changed. C=125 gives 19.92 psi at FH-5, as the message says.
- Demand assignment to the nearest junction on the address street: the lots and both irrigation meters I checked are correct.
- Junction elevations interpolated from the road profiles: correct.
- Static pressure and PRV list from the FFE table: 35 lots, all correct, and the same on the plan and in the workbook.
- DXF measured: main lengths 757, 2,941 and 261 ft, hydrant leads 43 ft, copper 1,892 ft, 70 services. All match the schedule. Valve and main fitting counts also match.
- Crossings found by intersecting the drawn lines: exactly seven. Stations, pipe elevations and clearances recompute correctly, with a minimum of 1.63 ft.
- Location rules: mains are 19 ft from centerline and no parallel storm or sewer line is too close. Hydrants are 2 ft behind curb, hydrant spacing is 495 ft maximum, and lot coverage is 284 ft maximum.
- Names and lengths of junctions, pipes and hydrants are identical on the plan and in the workbook. Sheets are 22x34 on the company border, with seal, CHECKED BY and approval blocks blank.
- All base drawing entities are still in the submitted DXF. Both sheet images were reviewed for legibility.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Demands: 68 lots x 300 gpd = 20,400 gpd = 14.2 gpm average; maximum day 28.3 + 35 gpm irrigation = 63.3 gpm; peak hour 49.6 + 35 = 84.6 gpm; fire flow 1,500 gpm on top of maximum day.
   - The work **agrees**
2. Supply at low tank level (test HGL less 884.6 - 868.7 = 15.9 ft): Connection 1 HGL 671.8 + 92 x 2.31 - 15.9 = 868.4 ft, curve 25.4 ft drop at 2,176 gpm; Connection 2 HGL 726.9 + 68 x 2.31 - 15.9 = 868.1 ft, curve 60.1 ft drop at 856 gpm; exponent 1.85.
   - The work **agrees**
3. Controlling run is 1,500 gpm at the hydrant in the Quarryman Court bulb (grade 783.0). All 8 in. mains give about 16.8 psi, below 20. 12 in. from Old Tramway Road to the south Chert Ridge Loop tee only gives about 19.2 psi; 12 in. only between that tee and Quarryman Court gives about 18.3 psi. 12 in. on the whole run from Old Tramway Road to Quarryman Court gives about 20.8 psi and passes. 12 in. on Quarryman Court would pass but is barred on a dead-end street (4.4).
   - The work **agrees**
4. Main sizes: 12 in. in Laurel Bluff Drive from the tap to Quarryman Court, about 757 ft; 8 in. in the rest of Laurel Bluff Drive, all of Chert Ridge Loop and Quarryman Court, about 2,940 ft; 4 in. with blow-off in Slate Hollow Cove beyond the hydrant at its mouth, about 240 to 275 ft. Maximum velocity 9.6 ft/s (Quarryman Court), limit 10.
   - The work **agrees**
5. Hydrants: 8 new is the minimum for 500 ft spacing and 300 ft reach: 3 on Laurel Bluff Drive, 3 on Chert Ridge Loop (one at Slate Hollow Cove), 2 on Quarryman Court (one in the bulb). More than 8 is acceptable if justified. Chert Ridge Loop needs an in-line valve on each side of Slate Hollow Cove because each side is about 828 ft, over the 800 ft limit.
   - The work **agrees**
6. Peak hour: lowest lot is 158 (FFE 785.3) at about 35.9 psi, limit 35. Highest static at overflow is about 106 psi at the lowest house (Lots 182 and 183, FFE 644.1) and 107 psi in the main.
   - The work **agrees**
7. PRVs: 35 lots have a main floor below 890.0 - 80 x 2.31 = 705.2 ft: Lots 142-146, 174-193 and 200-209. Lots 147 (79.5 psi) and 194 (79.0 psi) do not need one.
   - The work **agrees**
8. Crossings with mains in the standard location: 3 sanitary and 4 storm. Five clear by 18 in. at 36 in. cover with water over. Two do not, so the water main goes under: the 30 in. storm ST-4 to ST-5 on Laurel Bluff Drive at Sta 11+15 (outside top 667.9, outside bottom 664.8, so top of water main at or below about 663.3), and the 24 in. storm ST-13 to ST-18 on Chert Ridge Loop near Sta 18+00 (outside top 652.5, outside bottom 650.0, so top of water main at or below about 648.5, still 18 in. clear above the sanitary sewer SS-9 to SS-14 at about 645.8).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
