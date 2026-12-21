# Write routings for a new tow drawbar

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1394

> **O\*NET task:** Plan and establish sequence of operations to fabricate and assemble parts or products and to promote efficient utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the manufacturing operations for a new dolly drawbar and its eight made components, with standard times, and chart the full build sequence on one page. |
|:---|:---|
| Employer (invented) | Hagler Ground Support, Inc., Charlotte, NC |
| To hand over | Excel routing upload workbook and one-page operation process chart (PDF) |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wed Aug 12, 2026**
>
> **Carol Hall, 10:42 AM**  
> morning, need you on the CD-70 drawbar, 71240. Mason's drawings released Monday and there's nothing in the system to build it with. I'm in and out of the dolly review all day so dumping it here
>
> **Carol Hall, 10:44 AM**  
> what I need: routings for 71240 and every make item under it, 9 in all, on Pamela's upload template, all three tabs filled in. Save as `71240_routings_revA.xlsx`. Plus the operation process chart for the assembly, one page, `71240_process_chart.pdf`
>
> **Carol Hall, 10:45 AM**  
> lot of 60 drawbars, so 120 gussets. Times off the standards, do it all per ME-014
>
> **Carol Hall, 10:51 AM**  
> robot cell is full through December so plan the welding manual. Jerry says weld, bore and tube fixtures are done and on the tool list, use those
>
> **Jerry Salazar, 10:58 AM**  
> yep all 3 in the crib. please write the op text so 2nd shift can run it without calling me
>
> **Carol Hall, 11:20 AM**  
> Pamela loads the file Mon morning so it has to go straight in. The chart goes up on the wall at the pilot kickoff, Jerry and the cell leads will walk through the build from it
>
> **Carol Hall, 11:21 AM**  
> drawings, BOM, work center + standards book, ME-014 and the template are in the folder. Also put in 70655, Ama's chock bracket, so you can see what a loaded one looks like. Need both by noon Fri. thx, back in the meeting

Files that came with it ([all of them as text](inputs-as-text.md)):

- [70655\_chock\_bracket\_routing\_revC.xlsx](inputs/70655_chock_bracket_routing_revC.xlsx) · Excel workbook, 8 KB
- [71240\_drawing\_set\_revA.pdf](inputs/71240_drawing_set_revA.pdf) · PDF, 88 KB
- [71240\_indented\_bom.csv](inputs/71240_indented_bom.csv) · CSV table, 1 KB
- [ME-014\_process\_routings\_revG.docx](inputs/ME-014_process_routings_revG.docx) · Word document, 39 KB
- [plant1\_workcenters\_standards.xlsx](inputs/plant1_workcenters_standards.xlsx) · Excel workbook, 13 KB
- [routing\_upload\_template.xlsx](inputs/routing_upload_template.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [71240\_process\_chart.pdf](output/71240_process_chart.pdf) · PDF, 27 KB
- [71240\_routings\_revA.xlsx](output/71240_routings_revA.xlsx) · Excel workbook, 14 KB

71240\_process\_chart.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="71240_process_chart.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Carol, the 71240 routings and the one-page 11 x 17 process chart are done. Two drawing questions need answers before we weld and paint, and neither holds up Pamela's load on Monday.
>
> **What's in them**
> - The file has 9 make items, 34 operations and all 27 BOM lines issued. The totals tie across the tabs. I haven't test-loaded it.
> - One drawbar is 1.4678 run hours. The whole lot is 97.15 hours, including 9.10 hours of setup.
> - Welding is manual, and the operations use Jerry's three new fixtures (WF-318, BF-127, VF-209). No new tooling is needed.
> - The chart counts 28 in-house operations, 4 inspections and 2 outside operations.
>
> **Questions for Mason**
> 1. **Which side does the stow latch go on?** The 71240 top view and side view show it on opposite sides. I put the tapped holes on the right side, facing the tow eye, per the side views. If that's wrong, 71241 op 10 changes, so Jerry should also check how WF-318 holds the bracket.
> 2. **Should the Ø1.531 tow eye hole be masked for paint?** The weldment drawing doesn't list it, so I left it unplugged. At 2.5-4.0 mils, paint closes the hole by .005-.008 and can put it under the 1.531 minimum. The tool list has no plug for that size, so masking it means a new one.
> 3. **Will the latch threads hold the torque?** 31 ft-lb on a 3/8-16 thread in 7 ga looks close to stripping by my rough estimate. Try a scrap bracket at 34 ft-lb before the pilot.
>
> **Pivot pin, 71248**
> - **Start it first.** It spends 11 working days at outside vendors.
> - **The shop sizes differ from the drawing on purpose.** It is ground to Ø1.2464/1.2475 so it finishes at 1.2470/1.2485 after plating. The heat treater is asked for .068-.106 case so .060-.100 is left after grinding.
> - **It issues to 71240 op 10.** That is where it is first used, to check the bushings, before it gets bagged at op 20.
>
> **My calls**
> - **Tube deburr:** I counted both sawn ends plus the saddle and slot. If you only want the saddle and slot, it drops by 0.0112 hours each.
> - **Template:** I removed the FIELD NOTES tab to match the loaded 70655 file.
> - **NC programs:** The 12 program numbers follow the template rule. I couldn't tell whether the programs themselves are written.
>
> Files are in output/:
> - 71240_routings_revA.xlsx
> - 71240_process_chart.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 25 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Times, totals, parts and the chart are sound and follow the company's rules. But the latch could be welded on the wrong side of all 60, and a key finished distance is never checked after boring.
  - Ask the drawing's author which side the latch goes on, since the two views disagree, then confirm or correct the welding instruction before any of the 60 are welded. (15 minutes)
  - Add the required 49.00 ±.06 inch distance between pivot bore and tow eye hole to the boring step, with a check, keeping the text within the 250-character limit. (10 minutes)
- **25 minutes** (counts). Times, totals, materials and the wall chart are sound and follow the company rules. But one unconfirmed instruction could put brackets on the wrong side of 60 welded parts, and a key final distance goes unchecked.
  - Ask the drawing's designer which side the latch bracket's tapped holes belong on, since two views disagree, then confirm or correct the welding instruction. (15 minutes)
  - Add the required 49.00 ±.06 inch distance between pivot bore and tow eye hole to the boring step, with how and how often to check it. (10 minutes)
- **25 minutes**. Times, tooling, parts and chart hold up, and the file fits the upload template. But one weld instruction rests on an unflagged drawing conflict, and a key finished distance is never checked after boring; both could spoil 60 drawbars.
  - Ask the designer which side the latch bracket's tapped holes go on, since the drawing's two views disagree, then confirm or correct the tacking instruction. (15 minutes)
  - Add the required 49.00 ±.06 inch distance between pivot bore and tow eye hole to the boring step, with a check after boring. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The welding step tells the welder to put the latch bracket's tapped holes on the right side. The drawing's top view shows the latch on the left, its side view on the right. The conflict should have been flagged and confirmed before 60 are welded. *(reasoning or advice)*
2. The boring step, which fixes the final distance between the pivot bore and the tow eye hole, never states or checks the required 49.00 ±.06 inches. It is checked only at tacking, before welding and boring can shift it. *(missing)*

The verdict: The nine routings and the wall chart are complete, follow the plant procedure, and their times and totals tie out. Two things need fixing before welding: an unflagged drawing conflict over the latch bracket's side, and no check of the key 49-inch distance after boring.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Run times match the plant standards on every line I checked, and the working sizes, such as pre-plating grind limits, are correctly worked out. | All 34 operations carry run times that check out against the standards, with correct working sizes, including the pin's before-plating grind limits. | Times, totals and in-process sizes follow the shop's procedure, including the tricky pre-plating grind limits, and the file matches the upload template. |
| What holds it back | It picks a side for the latch bracket without flagging that the drawing views conflict, and never rechecks the 49.00 inch centers at boring. | The boring step never states or checks the 49.00 inch center distance, and the latch side was picked without flagging the drawing conflict. | It picks a side for the latch bracket without flagging the drawing conflict, and never rechecks the 49.00 inch center distance at boring. |
| Why this grade | All nine routings are complete, follow plant rules and should load as is, and the wall chart is clear. Two shop-floor gaps need a quick fix, but most professionals would leave more errors across this many lines. | The file is ready to load, the hours and totals are right, and the chart is clear enough for the wall. Two gaps at welding and boring need a quick fix, but most professionals would leave more errors. | All nine routings are complete, loadable and correctly timed, and the one-page chart is clear enough for the wall. The two gaps are real but quick to fix, and many experienced engineers would miss them too. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All nine parts have complete build steps, the times recompute correctly from the plant standards, and the upload file follows the template. The wall chart is clear and matches. Open drawing questions are flagged and don't block loading.
- **Nothing** (counts). All nine parts have complete build steps. The times I recalculated match the company's standards, totals agree, and the file follows the upload rules. The wall chart is clear, and the open drawing questions are flagged without blocking Monday's load.
- **Nothing**. All nine parts have complete build steps, and the times match the plant's standards. The file fits the upload template, the wall chart is clear and complete, and open drawing questions are flagged without holding up Monday's load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All nine routings follow the plant's procedure, every time and total matches the standards, and the one-page chart agrees with them. It also raises real drawing conflicts, such as which side the latch goes on. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | All 34 operations carry correct times, tools and working sizes, including the pin's pre-plating grind limits and deeper case depth before grinding. | Times, working sizes, masking, tooling and part issues all follow the shop's procedure and tie out, including the pin's before-plating and before-grinding sizes. | Times, working sizes, tools and masking all follow the standards exactly, including the tricky pre-plating grind limits and hardening depth for the pivot pin. |
| What holds it back | Some operation texts are dense, packing several instructions into one block that second shift must read carefully. | The cover message is dense and announces two drawing questions but lists three, and some operation texts are packed tight against the character limit. | Some operation texts cram many clipped instructions into one block, and the message promises two drawing questions but lists three. |
| Why this grade | The file follows the template and house rules, the times I checked and the totals tie, and the wall chart is clean and complete. It also catches real drawing questions most engineers would miss before the pilot. | The upload file is complete, follows the template and shows no meaningful errors. The wall chart is clear and its totals match. It also flags real drawing problems before production, which most engineers would miss. | Every time and total I checked agrees with the company's standards, the file matches the upload layout, and the chart is clear enough for the wall. It also catches real drawing problems most engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 34 run times from the standard time data x 1.12 / 60: every one matches to 4 decimals
- Checked setup hours, crew, active status and capability of every work center against the work center list: all correct, with no inactive, robot or restricted centers used
- Retotalled ITEM\_HDR from ROUTING, including the gusset lot of 120: setup, run, lot hours and OSP days tie. Setup is 9.10 h and the whole lot is 97.15 h, as the message says
- Matched COMP\_ISSUE to the BOM: all 27 lines are present, with the right quantity, unit and description, each issued at the op where it is first used
- Recalculated the pin sizes: before plating 1.2464/1.2475, turned 1.2595/1.2614, as-hardened case .068-.106. All hold the drawing at both extremes
- Checked saw lengths (7.12, 9.12, 44.00, 14.14), weld lengths, torque, bore, slot, saddle, bend and hole dimensions against the 9 drawing sheets: all agree
- Checked bracket, handle, decal and tapped-hole orientation against the 71240 and 71241 views: the latch side conflict is real and is flagged in the message
- Checked masking: 2 x MK-150, 2 x MK-038 and 1 x MK-018 cover the bore, sleeve faces and threads. The unplugged tow eye hole is disclosed, and the .005-.008 paint closure figure is right
- Checked template rules: column headings, number types, text length (longest 238 characters), upper case, no line breaks, 12 NC program numbers, and vendor numbers and days
- Checked every tool number against the tool list for existence and work center: no errors found
- Read the process chart image: one 11 x 17 landscape page, main item on the right, correct symbols, hours and purchased part entry points. The summary of 28 / 4 / 2 and 1.4678 h is correct, with no overlaps or unreadable text
- Checked the message's claims (34 ops, 27 BOM lines, 0.0112 h deburr option, 11 vendor days, thread stripping concern): all hold up

Inspector 2:

- Rebuilt all 32 in-house run times from the standards with the 12% allowance: every one matches to 4 decimals
- Checked setup hours, crew, vendor numbers and OSP days against the work center list: all match, and no inactive or reserved work center is used
- Recalculated ITEM\_HDR totals: setup 9.10 hr, 1.4678 run hr per drawbar and 97.15 lot hr all tie, with gussets at a lot of 120
- Compared COMP\_ISSUE with the BOM: all 27 lines match on parent, description, quantity and UM, and each is issued at its first use
- Checked template rules: OP\_TEXT is 238 characters at most, number formats and sort order are right, and the 12 program numbers follow ITEM-OP on NC centers only
- Checked pin sizes: before plating 1.2464/1.2475, turned 1.2595/1.2614, as-hardened case .068-.106 and the pre-grind chamfer all work out
- Checked saw lengths 44.00, 7.12, 14.14 and 9.12: they follow the facing rule and fit the BOM lengths
- Checked op sequence, tool numbers, masking (5 plugs), hoist notes and drawing notes against the drawings, tool list and ME-014: no conflict found
- Checked the latch side: the 71240 top and side views do disagree, as the message says, and right side matches the side views
- Checked the process chart: one 11 x 17 landscape page, readable, with symbols, joins, purchased parts and hours matching the routings; counts of 28, 4 and 2 are correct
- Checked the message figures: paint closure .005-.008, deburr difference 0.0112 hr, 34 operations and 11 outside days are all correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nine routings, 34 operations following ME-014: 71240 (3), 71241 (6), 71242 (3), 71243 (2), 71244 (2), 71245 (3), 71246 (4), 71247 (3), 71248 (8). On the chart: 28 operations, 4 inspections, 2 outside operations. A justified extra or merged operation is acceptable if totals tie.
   - The work **agrees**
2. Weldment 71241 order: fit and tack WLD-60 (WF-318), weld-out WLD-60, weld visual INS-95, bore 1.500/1.501 and drill/tap 1/8-27 NPT on HBM-48 (BF-127) after welding, mask and blast BLS-70, powder coat PNT-75. Run 0.7269 hr/pc, setup 2.05, lot 45.66 hr. Five plugs: 2 MK-150 flanged (bore and end faces), 1 MK-018, 2 MK-038. The weldment is 49 lb, so hoist.
   - The work **agrees**
3. Pin 71248 order: saw 9.12, turn and center LTH-40 leaving .012-.015 grind stock, cross-drill 2X .203 on VMC-45 while soft, induction harden OSP-91 (5 days), receiving inspection, grind GRD-50, zinc plate and bake OSP-92 (6 days), receiving inspection. Outside total 11 working days. Setup 2.25, run 0.1714, lot 12.53 hr.
   - The work **agrees**
4. Pin before-plate grind limits are 1.2464 to 1.2475: 1.2470 less 2 x .0003 at the thinnest plating, and 1.2485 less 2 x .0005 at the thickest.
   - The work **agrees**
5. Work center choices forced by size and thickness: 1.00 in eye plate 71245 goes to PLS-21 (laser stops at .750) then its 1.531 hole is machined on VMC-45; 44 in tube 71242 slot and saddle go in one setup on VMC-46 (VF-209); bracket 71246 is laser cut, deburred flat and tapped flat before forming on BRK-31 (BT-150). Sleeve saw length is 7.12.
   - The work **agrees**
6. Final assembly 71240: press 2 bushings into the bored, painted weldment at PRS-82 and prove with the pin, then ASY-80 (grease fitting, latch with 2 bolts at 31 ±3 ft-lb, grip, 2 decals, bag and tie pin, washers, cotters), then final inspection. Setup 0.35, run 0.1270, lot 7.97 hr.
   - The work **agrees**
7. Lot hours for the other items (setup + run x lot, 12% allowance): 71242 11.22; 71243 5.05; 71244 1.83 at 120 pieces; 71245 6.62; 71246 3.27; 71247 3.00. All nine total about 97.2 hr per lot, of which setup is 9.10 hr.
   - The work **agrees**
8. Run hours per finished drawbar on the chart are about 1.468 (gussets counted twice). Small differences from rounding or use of reference cut lengths are fine.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
