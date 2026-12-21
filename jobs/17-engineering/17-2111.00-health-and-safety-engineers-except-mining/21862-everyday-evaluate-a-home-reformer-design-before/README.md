# Evaluate a home reformer design before tooling

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Health and Safety Engineers, Except Mining Safety Engineers and Inspectors](../README.md) › everyday assignment for O\*NET task 21862

> **O\*NET task:** Evaluate product designs for safety.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate an upright-storing Pilates reformer design against agreed safety limits, decide which tooling orders can go, and write the client report and hazard worksheet. |
|:---|:---|
| Employer (invented) | Sawtelle Product Safety Engineering, Los Angeles, CA |
| To hand over | Design safety evaluation report (Word) and completed F-12 hazard worksheet (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **2 hours 35 minutes**, so 87.1% of a person's time is saved (three judges: 2 hours 23 minutes, 2 hours 35 minutes, 3 hours 5 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Warren <donna@sawtellepse.com>  
> **To:** Abebe Crabtree <abebe@sawtellepse.com>  
> **Date:** Tuesday, May 12, 2026, 10:52 AM  
> **Subject:** Tidepool TR-2 design safety evaluation, need it Thursday
>
> Abebe,
>
> Between calls, so quick. The Tidepool reformer is yours. They want to order tooling on Monday and Otis is on the phone with me Friday at 10, so I need your evaluation of Rev C by end of day Thursday.
>
> Two things, same as always:
>
> 1. The design safety evaluation report, in Word, addressed to Otis Black at Tidepool. Start with whether each tooling package (T1 to T5) can go or has to wait. Then the findings, worst first: what's wrong, the number against our criterion, and the design change, with a dimension or size Thuy can draw to. Give what passed too, briefly. Calcs go in an appendix so Thuy can follow them.
> 2. The F-12 worksheet (the Excel form), filled in, both the hazard list and the criteria check tab. Cover the whole life of the thing: putting it together, using it, changing springs, standing it up, and it sitting in somebody's living room with kids around. Sharon set up the blank.
>
> Judge it against the 26-031 criteria Otis signed, not whatever's in your head from the last job. Thuy's spec has a section on what can't move, so please keep your fixes inside that. Otis also wants to give the report to his retailer's QA person, so it has to make sense to someone who's never met us.
>
> Everything they sent is in the folder: drawings, spec, BOM with masses, Arthur's bench log, and the email thread with Thuy's answers.
>
> You sign it as evaluator and I'll check it Thursday night. I'm in Torrance all afternoon and won't see messages.
>
> Thanks,  
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-031\_design\_safety\_criteria.pdf](inputs/26-031_design_safety_criteria.pdf) · PDF, 6 KB
- [F-12\_hazard\_worksheet\_26-031.xlsx](inputs/F-12_hazard_worksheet_26-031.xlsx) · Excel workbook, 11 KB
- [TR2\_BOM\_mass\_RevC.xlsx](inputs/TR2_BOM_mass_RevC.xlsx) · Excel workbook, 9 KB
- [TR2\_P3\_bench\_log.xlsx](inputs/TR2_P3_bench_log.xlsx) · Excel workbook, 10 KB
- [TR2\_drawings\_RevC.pdf](inputs/TR2_drawings_RevC.pdf) · PDF, 81 KB
- [TR2\_product\_spec\_v1.4.docx](inputs/TR2_product_spec_v1.4.docx) · Word document, 38 KB
- [client\_email\_thread.eml](inputs/client_email_thread.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-12\_hazard\_worksheet\_26-031\_TR-2\_RevC.xlsx](output/F-12_hazard_worksheet_26-031_TR-2_RevC.xlsx) · Excel workbook, 17 KB
- [TR-2\_RevC\_design\_safety\_evaluation.docx](output/TR-2_RevC_design_safety_evaluation.docx) · Word document, 437 KB

TR-2\_RevC\_design\_safety\_evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-2_RevC_design_safety_evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR-2_RevC_design_safety_evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna,
>
> The Tidepool report (Word, 12 pages with the calcs appendix) and the filled-in F-12 worksheet are ready for your check. "Checked by" is blank on both.
>
> **For Friday: T1 (rail die) and T5 (riser mold) can go Monday. T2, T3 and T4 wait.**
>
> | Package | Why it waits | Main change |
> |---|---|---|
> | T2 casting | Stored upright, it tips at 4.8° against our 10° | Two uprights on the casting, carrying the pad edge out to Z = 470 |
> | T3 footbar and latch | Pin at 195 MPa against 138 allowed; 3 false locks in 20 moves | Latch on both arms, 14 mm pins, red "not locked" band |
> | T4 deck | 10 mm finger gap beside the rails | Trim width 550 instead of 540; one dimension, so this can follow fast |
>
> There are ten High findings, and every fix stays inside Thuy's fixed points. Carriage travel drops to 890 mm; the minimum is 880.
>
> **Please look hardest at these:**
> - **The fixes affect each other.** The new uprights would hit the footbar, so its pivot moves 50 mm. The added weight pushes the one-person lift from 249 N to about 271 N, against our 225 N limit. The stability and lift results use my estimates for the added mass.
> - **The lift fix is the least proven.** I propose a pull-out handle, about 215 N by calculation. It needs a mock-up on prototype P3, including lowering. The fallback is a two-person lift, which changes their spec and our criteria.
> - **Some ratings are my judgment.** The main one is the hanging rope loops, which I rated High as a strangling risk. Our criteria have no number for it.
> - **Two inputs are assumed.** I allowed 10 mm for bumper squash. I also assumed the spring bar's support spacing, which the drawings don't show; it may be overstressed.
>
> **Otis needs to:**
> - Accept three remaining Medium risks in writing: falls in standing work, losing hold while raising or lowering, and a child climbing the stored unit.
> - Send the vinyl phthalate declaration and a fire certificate for the shoulder rests.
> - Get the platform, casting and head-end frame load-tested. Nothing sent shows they hold 340 kg, and T2 needs the casting result.
>
> I left tooling costs and part prices out because the report goes to the retailer.
>
> Abebe
>
> Files are in output/:
> - TR-2_RevC_design_safety_evaluation.docx
> - F-12_hazard_worksheet_26-031_TR-2_RevC.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 35 minutes | 3 | 3 |
| Without it | 3 hours | 4 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 30 minutes**. The order-or-wait decisions and most findings hold up. But some fixes the client would draw from do not fit together around the footbar pivot, and one finger trap over the agreed limit was missed.
  - Rework the spring bar and footbar pivot changes: on the drawing dimensions the springs run into the pivot tube, and the report's changes worsen it. Ask Tidepool how they clear it now. (60 minutes)
  - Add the missed finger trap where the moving deck passes 21 mm above the footbar's pivot tube (limit 25), with a fix, in the report, worksheet and tooling reasons. (45 minutes)
  - Correct the larger latch pin pocket in the rail, which breaks through the rail's top edge at footbar position 1, by moving or resizing it and updating the change list. (25 minutes)
  - Judge the 31 mm closing gap between the footbar and the new storage uprights against the agreed limit, and add it to the report and hazard worksheet. (12 minutes)
  - Correct the Figure 2 label so the new uprights show the same thickness as the text and change list, because the casting will be drawn from it. (8 minutes)
- **3 hours** (counts). The order-or-wait decisions and main findings are sound and well supported. But some recommended dimensions do not fit together, and one finger trap that breaks the agreed limit is missing, so the designer cannot safely draw from it yet.
  - Add the missed finger trap where the moving deck passes 21 mm above the footbar's pivot tube, with a workable fix, in the report, worksheet and tooling conditions. (60 minutes)
  - Rework the spring bar and footbar pivot positions so the springs clear the pivot tube, or flag the clash to the client, and update the dependent figures. (60 minutes)
  - Correct the latch pin pockets in the rails, which would break through the rail's top edge at footbar position 1, and give a size or depth that works. (25 minutes)
  - Judge the 31 mm closing gap between the footbar and the new uprights against the agreed finger or toe limit, adjust if needed, and add it to the worksheet. (25 minutes)
  - Correct the Figure 2 label so the new casting uprights show the same dimensions as the text and change list. (10 minutes)
- **3 hours 5 minutes**. The tooling decisions and most findings are sound and clearly set out. But some recommended dimensions would make parts collide or cut through the rail, and one finger trap over the agreed limit is missing.
  - Check the springs against the footbar's pivot tube, which they run into on the drawings, then revise the spring bar and pivot positions and everything that depends on them. (75 minutes)
  - Add the missed finger trap where the moving deck passes 21 mm above the footbar's pivot tube, with a rating, a fix and a worksheet row. (45 minutes)
  - Change the latch or pivot layout so the larger pin pocket no longer breaks through the top of the rail, and confirm the rail die can still be ordered. (35 minutes)
  - Judge the 31 mm gap between the footbar and the new storage uprights against the finger or toe limit, and add it to the report and worksheet. (20 minutes)
  - Correct the Figure 2 label for the new uprights so it matches the dimensions in the text and change list. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report lowers the spring bar and moves the footbar pivot without checking the springs against the 38 mm tube on that pivot. On the drawing dimensions they already overlap by about 16 mm, and the changes make it about 23 mm. This should have been flagged. *(does not work)*
2. The moving deck's front edge passes only 21 mm above the footbar's pivot tube, less than the 25 mm finger limit and tighter than the spring bar gap the report fails. The report never lists this trap, and its changes do not remove it. *(missing)*
3. The report calls for 14.4 mm pin pockets in the rails. At footbar position 1 the pocket would reach 305.95 mm high, but the rail top is at 305 mm, so it breaks out through the top. The report does not notice. *(does not work)*
4. The new storage uprights leave a 31 mm closing gap to the footbar. The report gives the figure but never judges it against a limit, though it holds the neighboring footbar gap to the 50 mm toe limit. The hazard worksheet omits this trap. *(missing)*

Slips that would do no harm:

1. Figure 2 labels the new casting uprights as running from X −20 to +10. The text, change list and strength check all use −12 to +10; only the pad face sits at −20. *(fact or figure)*
2. The report says the larger latch plate keeps 1.5 pin diameters of metal outside the hole. That distance is measured from the hole's center; the actual metal left is 13.8 mm, about one pin diameter. *(wording)*
3. The report and worksheet cite bench entry M-27 for the 340 kg rail load test. M-27 is a slip reading on the carriage pad; the rail test is M-23. The result quoted is correct. *(fact or figure)*

The verdict: The tooling decisions are right, and the main failures are correctly found, calculated and clearly explained. Several fixes around the footbar pivot were not fully checked: springs clash with a tube, one pin pocket breaks out of the rail, and two pinch gaps go unjudged.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives a clear, correct order-or-wait answer for each tooling package, backed by measured numbers, dimensioned fixes and calculations that can be followed. | It gives clear go or wait calls on all five tooling packages, backed by traceable numbers and fixes with dimensions a designer can draw. | Opens with a clear, well-supported go or wait for each tooling package, then gives ranked findings with numbers, limits and drawable dimensions. |
| What holds it back | Some fixes were not checked against neighboring parts: springs foul the footbar tube, a pin pocket breaks the rail top, and finger traps go unflagged. | Some fixes were not checked against neighboring parts: springs overlap the footbar tube, a pin pocket breaks the rail top, and one finger trap is missed. | Its relocated parts were not fully checked against neighbors, so springs foul the footbar tube, a pin pocket breaks the rail, and one finger trap is missed. |
| Why this grade | The ordering decisions hold up and nearly every real hazard is found, measured and given a drawable fix. Several fixes clash with nearby parts, but those parts can still be changed and affected tools are mostly on hold. | The order-or-wait answers hold up, every signed criterion is checked, and the calculations can be followed. A few fixes clash with nearby parts, but those would surface at the drawing review the report requires for held tools. | The tooling decisions are sound, the main hazards are caught and calculated, and the client can act on it. Some proposed dimensions clash with nearby parts and need another drawing pass, which the held packages allow for. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 23 minutes**. The order-or-wait decisions and main findings are sound and clearly presented. But two recommended fixes would not work as dimensioned, and the client's designer would draw straight from them, so those need correcting first.
  - Rework the spring bar fix so springs and sleeves clear the footbar's cross tube and the hand gap truly reaches 25 mm, then update text, figure, calculations, change list and worksheet. (1 hour 30 minutes)
  - Change the latch hole layout so the enlarged pocket for the lowest footbar position does not break through the rail's top edge, then recheck strength and update the figure and change list. (40 minutes)
  - Correct the Figure 2 label so the new casting uprights show the same dimensions as the text and change list. (8 minutes)
  - Change the rail load test reference from M-27 to M-23 in the report appendix and both worksheet tabs. (5 minutes)
- **2 hours 35 minutes** (counts). The order-or-wait decisions and main findings are sound and well supported. But the designer would draw to these fixes, and the spring bar change makes parts collide and still leaves a hand gap under the agreed limit.
  - Rework the spring bar position so springs and sleeves clear the footbar's cross tube, then update the report text, Figure 2, change list, calculations and worksheet. (1 hour 30 minutes)
  - Recalculate the hand gap above a hooked spring including coil and sleeve, and adjust the fix until it meets the 25 mm limit. (25 minutes)
  - Change the lowest footbar position's pin pocket so it does not break through the rail's top edge, and confirm the rail die can still be ordered. (25 minutes)
  - Correct the Figure 2 label so the new casting uprights show the same dimensions as the text, -12 to +10. (10 minutes)
  - Change the rail load test reference from M-27 to M-23 in the report's appendix and the worksheet. (5 minutes)
- **3 hours 5 minutes**. The order-or-wait decisions and main findings are sound. But two of the recommended fixes clash with neighbouring parts and one misses its own safety limit, so the client's designer would be drawing to wrong dimensions.
  - Rework the lowered spring bar position, because the springs and new sleeves would run into the footbar's cross tube; update the text, figure, change list, calculations and worksheet. (1 hour 30 minutes)
  - Rework the enlarged latch pin pocket for the lowest footbar position, which would break through the rail's top edge, and recheck pin strength and plate dimensions. (50 minutes)
  - Recalculate the hand gap above a hooked spring with the coil and sleeve included, and adjust the fix so it clears the 25 mm limit. (30 minutes)
  - Correct the Figure 2 label so the new casting uprights show the same dimensions as the text and change list. (10 minutes)
  - Change the bench test reference for the 340 kg rail test from M-27 to M-23 in the report and worksheet. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report lowers the spring bar to the same height as the footbar's cross tube, 145 mm in front of it. On the drawings' dimensions the springs and their new sleeves would run into that tube. The report never checks or mentions this. *(does not work)*
2. The report says the hand-trap fix leaves about 30 mm above a hooked spring. That ignores the spring coil and the sleeve the report itself adds. With the sleeve, the gap is about 21 to 23 mm, under the 25 mm limit. *(reasoning or advice)*
3. The enlarged 14.4 mm latch pin pocket for the lowest footbar position reaches a height of 306 mm, but the rail top is at 305 mm. It would break through the rail's top edge, and the report does not notice. *(does not work)*

Slips that would do no harm:

1. The report and worksheet cite bench test M-27 as proof that the rails held 340 kg. M-27 is a slip test on the carriage pad; the rail test is M-23. The quoted result itself is correct. *(fact or figure)*
2. The Figure 2 label says the new casting uprights run from X = -20 to +10. The text, the change list and the drawing itself show -12 to +10; only the pad face sits at -20. *(fact or figure)*
3. The appendix gives the footbar pivot bolt's worst-case stress as 206 MPa. Pushing on the end without the latch raises it to about 264 MPa. The bolt still passes its 369 MPa limit. *(reasoning or advice)*

The verdict: The tooling decisions are right, and every failure against the agreed safety limits is found with sound numbers. Some proposed fixes clash around the springs and footbar, so those dimensions need reworking before anyone draws them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives correct, reasoned go or wait calls on all five tooling packages, then ranked findings with numbers, limits and dimensions to draw to. | Gives a correct go-or-wait call on each tooling package, backed by traceable numbers and fixes checked against one another. | Gives correct, reasoned go or wait calls on all five tooling packages, with dimensioned fixes and checks on how those fixes affect each other. |
| What holds it back | Some fixes were not checked for fit: the lowered springs run into the footbar tube, and one pin pocket breaks through the rail top. | The lowered spring bar puts the springs into the footbar's cross tube, and the hand gap over a sleeved spring still misses the limit. | Some fix dimensions do not fit the hardware: the lowered springs meet the footbar tube and the enlarged pin pocket breaks the rail's top edge. |
| Why this grade | The order-or-wait decisions and every failed limit are right, and it traces how most fixes affect each other. A few fix dimensions need correcting at the drawing stage, but most professionals would leave more gaps. | The tooling decisions are right, every criterion is checked, and most fixes can be drawn as given. A few fix dimensions clash, but they sit in parts that are easily changed or on hold for recheck. | The tooling decisions and every failed criterion are right, clearly explained and backed by calculations. A few proposed dimensions need correcting, but they affect parts still on hold or cheaply changed, and prototype checks are specified. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt mass and CG from the BOM: 66.8 kg, X 863.2, Y 2.7, Z 281.6. Tip angles 4.8 / 15.0 / 16.8 deg all match.
- Rebuilt the 'all changes' mass model: 70.2 kg, X 881.4, Z 283. Tips at 11.7 deg stowed and 11.3 deg in position 3; lowest passing pad edge is about 450. Matches.
- ST-2 recalculated: 1.55, 1.66, 2.43, and 1.68 after changes. All match.
- Footbar recalculated: pin 195 / 135 / 99 MPa, bearing, arm, cross bar, torque tube, pivot bolt. All match.
- Rails 29 MPa and 2.1 mm, riser 127 MPa, rope limit 3.6 kN, spring bar 517 to 627 MPa. All match.
- Gaps recalculated: deck 8.5-11.5 becoming 3.25-6.75; platform 14 becoming 64/54; spring bar 23 becoming 35; footbar to pad 14 becoming 32/44; bar to upright 31. All match.
- Spring life: 166,400 cycles, 1.19x, 62 weeks, 2.38x at 12 months. All match.
- Lift force: 250 N Rev C, about 271 N after changes, 215 N with handle. Reproduced within a few N.
- Fixed points in spec section 7 (travel 890, platform 190, stored height 2260, rail spacing 560, three footbar angles): all respected.
- Tooling decisions checked against criteria section 6: T1 and T5 go, T2, T3 and T4 wait. Supported.
- Checked the bench-log citations used as evidence: the rail load test is cited under the wrong number; no other wrong citation found.
- F-12: template text and formulas unchanged, risk ratings follow the matrix, and all the life stages asked for are covered.
- Looked at all three figures and the main report and worksheet page images: legible; one dimension label in Figure 2 disagrees with the text.

Inspector 2:

- Rebuilt the mass and CG roll-up: 66.81 kg, X 863.2, Z 281.6. Tip angles 4.8 / 15.0 / 16.8 deg and the required pad edge Z = 437 all match.
- Rebuilt the 'with all changes' CG: about 70.2 kg, X 881, Z 283. Tip angle is 11.7 deg, or 11.3 deg with the bar in position 3. Both match.
- In-use stability ratios 1.55, 1.66, 2.43 and 1.68 reproduce.
- Latch pin shear 195 / 135 / 99 MPa, bearing, arm, cross bar, torque tube, rail and riser stresses reproduce. The pivot bolt figure is not the worst case.
- Spring life ratio 1.19, 166,400 cycles, 62 weeks and 2.38 at 12 months reproduce from the bench log.
- Lift force 250 N on Rev C, 271 N after the changes and 215 N at the handle reproduce. The handle bending stress reproduces.
- Spring bar stress range 517 to 627 MPa reproduces under the stated assumptions.
- Gaps: deck to rail, carriage to platform, footbar to pad and footbar to upright reproduce. The clearance over a hooked spring does not hold once the sleeve is fitted.
- Checked the proposed dimensions against each other: spring bar, torque tube, sleeves, rail pockets and uprights. Found one clash and one hole that breaks out of the rail.
- Tooling decisions (T1 and T5 go; T2, T3 and T4 wait) agree with criteria section 6 and with my own result.
- Worksheet: criteria and ratings text unchanged from the blank, risk formulas intact, all life stages covered, row references in the report correct.
- Viewed the report pages, its figures and the worksheet's hazard and ratings pages: legible, with no overlaps that hide content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tooling decision: T1 rail die and T5 riser bracket mold can go. T2 foot-end casting, T3 footbar/latch and T4 carriage deck must wait. The criteria (section 6) hold a tool only when its own part must change; the rail is unaffected because spacing is fixed at 560 mm and the side gap is fixed in the deck, and rail and riser pass.
   - The work **agrees**
2. ST-1 stored stability fails and is the worst finding. BOM gives 66.8 kg, CG X 863 mm, Z 282 mm; on 20 mm pads the CG is 883 mm high and 73 mm inside the Z = 355 pad edge, so it tips at atan(73/883) = 4.8 deg toward the carriage side against 10 deg. Floor side is 15.0 deg and sideways about 16.8 deg, both pass. Support must reach at least Z = 437 mm, about 82 mm further out (plus margin, for example a locking swing-out foot; a fixed one could foul the footbar). A wall anchor does not count.
   - The work **agrees**
3. SL-1 footbar latch pin fails. 2.5 x 136 kg x 9.81 = 3,335 N at 390 mm gives 1,301 Nm; at 85 mm radius the single pin carries 15.3 kN. A 10 mm pin sees 195 MPa shear against 0.577 x 240 = 138 MPa (about 1.4 times over). Bringing back the RH latch gives about 97 MPa per pin if shared equally. One 12 mm pin is 135 MPa (no margin), one 14 mm is 99 MPa but needs more plate edge distance. The bench hang at 1 x rated weight does not show compliance.
   - The work **agrees**
4. LK-1 latch engagement fails: 3 of 20 moves (trials 6, 13, 20) left the pin off its hole looking locked. Needs a latch that cannot rest between holes or plainly shows it is not in. ED-1 also fails on the quadrant plate (deburr 0.3 mm against R2). Both sit in T3.
   - The work **agrees**
5. GP-1 side gap fails: 10 mm nominal, 8.5 to 11.5 with float (bench 8.7 to 11.3), inside the barred 8 to 25 mm band. With 560 mm between rails and 1.5 mm float, deck width must be at least 547 mm (548 with trim tolerance) or no more than 507 mm. This holds T4.
   - The work **agrees**
6. GP-2 foot-end gap fails: 14 mm at home against 50 mm, because standing users have toes at the gap. Needs 36 mm more: moving the home bumpers 36 mm leaves 904 mm travel (minimum 880), or cutting the platform to 154 mm (minimum 150). No tooling is affected.
   - The work **agrees**
7. SP-1 and SP-2 fail. 5 x 320 x 104 weeks = 166,400 cycles in 24 months, so 332,800 are needed and the shortest sample (R2) lasted 198,400. Longest compliant interval is 62 weeks, so 12 months works (166,400 needed). Open hooks came off 4 times (blue 1, yellow 3); snap hooks plus a retaining cord or sleeve for broken springs are needed.
   - The work **agrees**
8. HN-1 fails slightly: 25.1 to 25.4 kgf measured, about 246 to 249 N, against 225 N (calculation gives about 247 N). Passes: in-use stability 1.66 at the foot end and 2.5 at the head end with carriage out (limit 1.5), one rail at about 58 MPa against 215, riser 127 MPa against 276, rope 5.3 kN against 3.6 kN, slip 0.52 or better. MT-1 stays open until the vinyl phthalate declaration arrives.
   - The work **differs, and the work is right**: Same passes and failures; work's 1.55 and 2.43 stability ratios use the worse footbar position and include spring movement.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
