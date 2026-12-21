# Check bench face angles for quarry walls

[All jobs](../../../README.md) › [Science](../../README.md) › [Geoscientists, Except Hydrologists and Geographers](../README.md) › everyday assignment for O\*NET task 15224

> **O\*NET task:** Analyze and interpret geological data, using computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use joint measurements and stereonet analysis to decide whether three planned quarry walls can stand at 75 degrees, and recommend flatter angles where they cannot. |
|:---|:---|
| Employer (invented) | Nicolet Shore Engineering, Green Bay, WI |
| To hand over | Letter report (PDF) with stereonets, and Excel workbook of joint data and results |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Olga Lynch, Operations Manager, Pike Rapids Stone Company, Amberg  
> **To:** Arjun Contreras, Nicolet Shore Engineering, Green Bay (arjun.contreras@nicoletshoreeng.com)  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** Phase 3 wall angles at Amberg
>
> Hi Arjun,
>
> I hope you're having a good summer down there. Thank you again for coming up in May and showing Danielle and Jason how to run a scanline. They got all six done in June and were pretty proud of themselves.
>
> Now we need your part. We plan to cut the three Phase 3 final walls with 75 degree bench faces. Can you run the joint data through your stereonet software and tell us whether 75 holds on each wall? Where it doesn't, please tell us what bench face angle to use instead, and what that makes the interramp angle.
>
> I've attached everything:
>
> - Danielle's joint mapping workbook. Her notes are on the first tab.
> - Sean's wall design basis, which has the wall directions and the limits we hold ourselves to.
> - Sean's Phase 3 plan, with the walls and scanlines on it.
> - The direct shear report from the lab in Oshkosh.
>
> Could you send back two things?
>
> 1. A letter report (PDF) addressed to me, with the stereonets, the joint sets, the results for each wall and your recommended angles. Please put the answer up front. It will go in our permit amendment, so Victoria Elliott at the county will read it too.
> 2. An Excel workbook with every joint converted to true dip and dip direction and tagged with its set, plus the percentages behind your results at each angle you checked. Sean will load the joints into his pit model.
>
> Friday, July 24 would be perfect. Sean redraws the pit limit the week after.
>
> Thanks so much, Arjun. Come up again once we start Phase 3 and lunch is on me.
>
> Olga
>
> Olga Lynch  
> Operations Manager, Pike Rapids Stone Company  
> Amberg, Wisconsin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Direct\_shear\_report\_26-0418.pdf](inputs/Direct_shear_report_26-0418.pdf) · PDF, 72 KB
- [PRS-ENG-026\_RevB\_wall\_design\_basis.pdf](inputs/PRS-ENG-026_RevB_wall_design_basis.pdf) · PDF, 4 KB
- [PRS-P3-101\_RevB\_Phase3\_plan.pdf](inputs/PRS-P3-101_RevB_Phase3_plan.pdf) · PDF, 46 KB
- [PRS\_Phase3\_joint\_mapping\_June2026.xlsx](inputs/PRS_Phase3_joint_mapping_June2026.xlsx) · Excel workbook, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Amberg\_Phase3\_bench\_face\_angles\_letter.pdf](output/Amberg_Phase3_bench_face_angles_letter.pdf) · PDF, 1.4 MB
- [Amberg\_Phase3\_joints\_and\_kinematics.xlsx](output/Amberg_Phase3_joints_and_kinematics.xlsx) · Excel workbook, 1.7 MB

Amberg\_Phase3\_bench\_face\_angles\_letter.pdf (the first 2 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Amberg_Phase3_bench_face_angles_letter.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Amberg_Phase3_bench_face_angles_letter.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Olga,
>
> The letter report and the workbook are ready. 75 degrees holds on the Southeast wall, but not on the North or East walls.
>
> | Wall | Highest percent critical at 75° (limit 20) | Use this bench face | Interramp angle | Highest percent critical at that angle |
> |---|---|---|---|---|
> | North | 81% | **60°** | 40.3° | 10% |
> | East | 65% | **65°** | 43.2° | 7% |
> | Southeast | 9% | **75°** | 49.0° | 9% |
>
> The main joints dip south and west at about 70 degrees, so a 75 degree face on the North or East wall undercuts most of them.
>
> **For Sean's redraw**
> - **Crest:** If the floor toe stays put, the crest moves out 37 ft on the North wall and 24 ft on the East wall. Please check that against your property and permit lines.
> - **Southeast wall:** Keep it facing 332. If it turns clockwise past 335, 75 degrees no longer passes.
> - **Northeast corner:** If it is rounded, carry 60 degrees around it until the face dips toward 261.
> - **Joint coordinates:** I scaled the scanline start pins off his drawing, so they are good to a few feet. Surveyed pins would be better if he has them.
>
> **Before you cut**
> - **Mapping:** None of the six scanlines is on a final wall. Please have Danielle and Jason map the top bench of each wall before the second bench is cut.
> - **Water:** Seven joints were dripping or flowing in June, but the design basis treats the walls as dry. Sean should confirm that still holds.
> - **Drills:** Please confirm the rigs can hold 60 and 65 degrees on the final line.
>
> **About the letter**
> - **Before it goes to Ms. Elliott:** It is dated July 24 and is not signed yet. Please ask the county whether the amendment needs a professional seal.
> - **Method:** I ran the stereonets and counts with a Python script, not a commercial stereonet program. The workbook formulas repeat the counts and match.
> - **What it covers:** This checks the bench faces only, not the stability of the full 120 ft wall.
>
> Danielle and Jason did good work. Leaving out any one of their six lines gives the same three angles.
>
> Arjun
>
> Files are in output/:
> - Amberg_Phase3_bench_face_angles_letter.pdf
> - Amberg_Phase3_joints_and_kinematics.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommended angles follow the quarry's own rules, and an independent recount of the joint data gave the same answers. The letter leads with the answer, and the workbook is ready to load.
- **Nothing** (counts). The answer comes first and follows the quarry's own rules. My separate recalculation from the field readings matched all 275 joints and the percentages behind each recommended angle. The letter and workbook can go out as they are.
- **Nothing**. It answers the question up front, wall by wall. Recalculating from the raw field data gave the same recommended angles, every joint was converted correctly, and the letter and workbook suit the permit and the redraw.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The letter and workbook correctly answer which walls can stand at 75 degrees and give sound replacement angles of 60 (North) and 65 (East). Recalculating from the field data reproduced the joint conversions, percentages and recommended angles, and no real mistakes were found.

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
| What it does best | Gives correct angles for each wall up front, backed by traceable counts, sensitivity checks and practical advice for redrawing the pit. | Gives correct, rule-based angles for each wall up front, backed by a live workbook holding every joint, intersection and percentage. | Gives correct, defensible angles for each wall up front, backed by live workbook counts that Sean can check and extend. |
| What holds it back | The letter carries no signature or professional seal, and the small wedge plots are crowded, with large blank areas on several pages. | Small stereonets, some half-empty pages and a dense run of late sections make it slightly heavy for a non-technical county reader. | The letter carries no professional seal or signature, leaves large blank areas on several pages, and shows small stereonets. |
| Why this grade | The wall angles are right and follow the company's own rules. The letter answers first in plain words, and the workbook loads directly and can be checked. It also covers corners, crest shifts and field cautions most would omit. | It converts the compass data correctly, follows the quarry's own rules and answers plainly on page one. It also tells the planner how far the crest moves, how to treat corners and what to check in the field. | It converts every joint correctly, follows the quarry's own rules, and answers plainly on page one. It also adds crest shifts, corner guidance, sensitivity checks and field cautions that most professionals would leave out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 275 joints and the wall results from the field data, and they match. The angles follow the company's own rules, the answer comes first, and the limits are stated plainly. Only a routine signature remains.
- **Nothing** (counts). I recalculated the results from the raw field readings and got the same wall angles, joint sets and friction values. The letter answers the question first, follows the company's own rules, and states its limits plainly.
- **Nothing**. I recalculated the wall percentages from the workbook's joint list and they match. The angles follow the quarry's own rules, the answer comes first, limits are stated plainly, and the joint list is ready to load. Only a routine signature remains.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The letter and workbook correctly show that 75 degrees holds only on the Southeast wall, and that the North wall needs 60 and the East wall 65. Recalculating from the field data gave the same percentages, and no mistakes were found.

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
| What it does best | It gives correct, traceable bench angles for each wall up front, then tells the mine planner how far the pit crest moves. | Gives correct, checkable angles for each wall up front, then tells the planner how far the crest moves and how to handle corners. | Every wall percentage is right and traceable, and the first page gives usable angles plus the crest shifts the mine planner needs for his redraw. |
| What holds it back | The wedge plots are small and crowded, some pages are half empty, and the letter is left unsigned with the seal question open. | Several pages leave large blank areas, and the letter is unsigned with the professional seal question left for the client to ask. | The letter is unsigned and unsealed, and some pages are left part empty with small stereonets. |
| Why this grade | The angles follow the company's own rules, compass and friction corrections are right, and the workbook recalculates every percentage. It also covers corners, sensitivity and field checks that most consultants would leave out. | My recount of the sliding and wedge results from the field data supports every recommended angle. The letter answers first in plain words, tests how firm the answer is, and the workbook is ready for the planner to load. | I recalculated the percentages from the raw field data and they matched. The answer comes first in plain words, the workbook is live and loadable, and it adds corner, wall-direction and field checks many professionals would omit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 275 joints with Danielle's workbook, including Jason's quadrant bearings on SL-5: ID, distance, type, strike, dip, true dip direction (mag minus 4, plus 90), trace, fill, water and remarks all match.
- Re-ran the set assignment independently (25 degree cone, Terzaghi weighted and unweighted): 107 / 80 / 66 with 11 random and 11 blast, and no joint changes set.
- Refit the residual friction through the origin: 31.05 and 35.07 degrees, so 31 and 35. Peak fits are 39.3 and 46.4, as the letter says.
- Coded planar, wedge and toppling checks from scratch for three walls at 75, 70, 65 and 60 degrees: every percentage in Table 3 and on the Results tab reproduced.
- Recomputed all 20,902 intersection trends and plunges: no differences.
- Interramp angles (49.0, 46.1, 43.2, 40.3) and crest shifts (37.1 and 23.8 ft) are correct by the design basis formula.
- Sensitivity claims (friction range, 15/20/30 degree set limits, leaving out each scanline, leaving out seams, veins and dike contact, 63 and 68 degree 1-degree limits) all reproduced.
- Face directions tab and corner advice (18.7% worst at 60 degrees, 65 from 261, 70 from 292, 75 from 316 to 335, over the limit at 336) all reproduced.
- Changed wall directions and friction on the Inputs tab and recalculated: the Results formulas match my independent counts, with no error cells in the workbook as delivered.
- Joint coordinates fit the start pins and trends on the plan. The 140 to 180 ft distance to the nearest scanlines is right.
- Remarks quoted in the letter (slide scars, three sheared seams, seven wet joints, two flat joints) match the field logs.
- Looked at letter pages 1 to 6 and the first workbook pages: the stereonets, wall plan and section agree with the numbers and are readable.
- Letter, stereonets, sets, wall results, recommended angles, joint table and percentages are all present as requested.

Inspector 2:

- Converted all 275 field readings myself (4 deg W declination, right-hand rule, SL-5 quadrant bearings): every dip, dip direction, strike, trace, fill, water code and remark on the Joints tab matches
- Built the joint sets myself with a 25 degree limit: 107 foliation, 80 J1, 66 J2, 11 random and 11 blast, with every set tag matching. Terzaghi weights and weighted set means also match
- Refitted residual friction through the origin: 31.05 and 35.07 degrees, so 31 and 35 are right. Peak values of 39 and 46 are also right
- Recalculated planar, wedge and toppling percentages for all three walls at 75, 70, 65 and 60 degrees: all match the letter and the Results tab
- Applied the design basis rule (20 percent limit, 5 degree steps): North 60, East 65 and Southeast 75 are correct
- Interramp angles 40.3, 43.2 and 49.0 and crest shifts of 37 ft and 24 ft recalculate correctly
- Reran the robustness claims (friction range, 15/20/30 degree set limits, dropping each scanline, dropping seams, veins and dike, 1 degree steps to 63 and 68): all true
- Checked the corner and wall direction limits (261, 291/292, 315/316, 335/336, 18.7 percent maximum): all match
- Scaled start pins, scanline trends and distances to the crest against the plan: they agree within a few feet
- Changed wall directions and a face angle in the workbook and recalculated in LibreOffice: formulas update correctly, with no error cells
- Looked at all 7 letter pages and the Summary, Results and first Joints page images: stereonets, critical zones, captions and tables are readable and agree with the text
- Checked the request: stereonets, sets, wall results, angles up front, converted and tagged joints, and percentages at each angle are all there

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data reduction: 275 logged features, 11 blast fractures (BF) excluded, 264 natural features left. True dip direction = magnetic RHR strike + 90 - 4 (declination 4 W). SL-5 quadrant bearings are converted first, then also corrected by -4.
   - The work **agrees**
2. Friction from residual points, best fit through the origin: foliation 31 deg (31.05), joints 35 deg (35.07). Wedges with one foliation plane use 31.
   - The work **agrees**
3. Three sets, mean true dip direction/dip: Set 1 foliation about 272/72 (107 poles); Set 2 joints about 191/69 (80 poles); Set 3 joints about 226/72 (66 poles); about 11 random. Counts shift by a few with the set window. Sets 2 and 3 are separate concentrations about 33 deg apart.
   - The work **agrees**
4. North wall (face 183): 75 fails. At 75, planar on Set 2 is about 81% and wedge Sets 2x3 about 80%, Sets 1x2 about 76%, Sets 1x3 about 25%. At 70, 58% planar and 57% wedge 2x3. At 65 it still fails: planar about 24%, wedge 2x3 about 30%. At 60, planar about 3% and the worst wedge about 10%. Recommended bench face angle 60 deg.
   - The work **agrees**
5. East wall (face 275): 75 fails. At 75, planar on foliation Set 1 is about 64%, wedge Sets 1x3 about 65% and 1x2 about 62%. At 70, about 30% planar and 32% wedge 1x3. At 65, planar about 6% and the worst wedge about 7%. Recommended bench face angle 65 deg.
   - The work **agrees**
6. Southeast wall (face 332): 75 holds. Planar 0%, flexural toppling on Set 2 about 8%, worst wedge (Sets 1x3) about 9%, all under the 20% limit. Keep 75 deg.
   - The work **agrees**
7. Flexural toppling does not control any wall: 0% on North and East, about 8% on Southeast (Set 2) at 75.
   - The work **agrees**
8. Interramp angles toe to toe with H = 40 ft and W = 24 ft: North at 60 deg = 40.3 deg; East at 65 deg = 43.2 deg; Southeast at 75 deg = 49.0 deg (the original plan value for all three walls).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
