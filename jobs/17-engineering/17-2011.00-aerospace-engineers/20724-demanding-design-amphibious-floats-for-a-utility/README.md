# Design amphibious floats for a utility airplane

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › demanding assignment for O\*NET task 20724

> **O\*NET task:** Formulate conceptual design of aeronautical or aerospace products or systems to meet customer requirements or conform to environmental regulations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Produce a concept design for amphibious floats on a six-seat airplane, with drawings, supporting calculations and a four-page note for management. |
|:---|:---|
| Employer (invented) | South Branch Float Engineering LLC, Chicago, IL |
| To hand over | Two drawings (PDF and DXF), Excel workbook, and PDF concept note of up to four pages |
| Time a person needs from scratch | **80 hours** (three estimates: 80, 80, 80) |
| Left for a person after the AI | **4 hours 30 minutes**, so 94.4% of a person's time is saved (three judges: 3 hours 20 minutes, 4 hours 30 minutes, 6 hours 5 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 59 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Moretti, Chief Engineer, Escanaba Aircraft Company  
> **To:** Adaeze Thibodeaux <adaeze@southbranchfloat.com>  
> **Cc:** John Ellis <john@southbranchfloat.com>  
> **Date:** Monday, March 9, 2026  
> **Subject:** E-41 amphibious floats, concept design
>
> Adaeze,
>
> John tells me you are doing the concept for the E-41 floats. Our request is attached as RFC-41-F-002, with the airplane data, the weight and balance report, Omar's structures memo and the Kishwaukee gear sheet. John said you would scale your SB-12 hull and that Tyler's notes from Northport Bay and your own float records would be in your folder.
>
> I need one concept, not a set of options. It should fix the hull size, the watertight bulkheads, where the floats sit under the airplane, the gear position, and anything that has to be added to the airplane.
>
> Please send:
>
> 1. Drawings, in PDF and DXF, inches. A general arrangement of the E-41 on the floats in side, plan and front views, showing the waterline and the ground line. A float drawing with the lines, sections, bulkheads and wheel boxes. Dimension both so my people can lay them out.
> 2. A workbook (.xlsx) with the calculations behind the concept: flotation, weights and CG, clearances, gear loads and stability. Leave the formulas live where you can. If you ran code, put the inputs and results in the workbook and send the code too.
> 3. A concept note in PDF, four pages at most, for our management review on March 27. Our general manager is not an engineer and will read the first page only. It should say what the airplane on floats will do for Northport Bay.
>
> Go through the RFC line by line in the note. If a requirement cannot be met, say which one, by how much, and what you recommend we do about it. I would like that settled now and not after we have cut tooling.
>
> I need it by Friday, March 20. I am traveling until then, so state any assumption you make and carry on.
>
> Thanks,
>
> Jeanette Moretti

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E41\_airplane\_data\_41-00-001.pdf](inputs/E41_airplane_data_41-00-001.pdf) · PDF, 159 KB
- [E41\_outline\_41-00-002F.dxf](inputs/E41_outline_41-00-002F.dxf) · CAD drawing (DXF), 48 KB
- [E41\_weight\_and\_balance\_WB-41-31.xlsx](inputs/E41_weight_and_balance_WB-41-31.xlsx) · Excel workbook, 9 KB
- [EAC\_memo\_SM-118\_weight\_increase.pdf](inputs/EAC_memo_SM-118_weight_increase.pdf) · PDF, 3 KB
- [Kishwaukee\_AG-380\_installation\_data.pdf](inputs/Kishwaukee_AG-380_installation_data.pdf) · PDF, 70 KB
- [Northport\_visit\_notes\_2026-03-05.eml](inputs/Northport_visit_notes_2026-03-05.eml) · email, 2 KB
- [RFC-41-F-002\_amphibious\_floats.docx](inputs/RFC-41-F-002_amphibious_floats.docx) · Word document, 38 KB
- [SB-12\_parent\_lines.xlsx](inputs/SB-12_parent_lines.xlsx) · Excel workbook, 8 KB
- [SB\_float\_weights\_and\_rigging.xlsx](inputs/SB_float_weights_and_rigging.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/build\_all.sh](output/code/build_all.sh) · shell script, 1 KB
- [code/concept.py](output/code/concept.py) · Python code, 10 KB
- [code/drawings.py](output/code/drawings.py) · Python code, 24 KB
- [code/dxfkit.py](output/code/dxfkit.py) · Python code, 8 KB
- [code/floatlib.py](output/code/floatlib.py) · Python code, 9 KB
- [code/make\_note.py](output/code/make_note.py) · Python code, 23 KB
- [code/make\_workbook.py](output/code/make_workbook.py) · Python code, 54 KB
- [code/results.json](output/code/results.json) · JSON data, 114 KB
- [code/run\_results.py](output/code/run_results.py) · Python code, 3 KB
- [code/tail.py](output/code/tail.py) · Python code, 3 KB
- [code/vlm.py](output/code/vlm.py) · Python code, 2 KB
- [E41\_floats\_C1\_general\_arrangement.dxf](output/E41_floats_C1_general_arrangement.dxf) · CAD drawing (DXF), 165 KB
- [E41\_floats\_C2\_attitudes.dxf](output/E41_floats_C2_attitudes.dxf) · CAD drawing (DXF), 125 KB
- [E41\_floats\_C3\_float\_lines.dxf](output/E41_floats_C3_float_lines.dxf) · CAD drawing (DXF), 200 KB
- [E41\_floats\_calculations.xlsx](output/E41_floats_calculations.xlsx) · Excel workbook, 206 KB
- [E41\_floats\_concept\_note.pdf](output/E41_floats_concept_note.pdf) · PDF, 391 KB
- [E41\_floats\_drawings\_C1-C3.pdf](output/E41_floats_drawings_C1-C3.pdf) · PDF, 1.2 MB

E41\_floats\_C1\_general\_arrangement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="E41_floats_C1_general_arrangement.dxf, page 1" width="420"></a>

E41\_floats\_C2\_attitudes.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="E41_floats_C2_attitudes.dxf, page 1" width="420"></a>

E41\_floats\_C3\_float\_lines.dxf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="E41_floats_C3_float_lines.dxf, page 1" width="420"></a>

E41\_floats\_concept\_note.pdf (the first 1 of 4 pages):

<a href="preview/4.webp"><img src="preview/4.webp" alt="E41_floats_concept_note.pdf, page 1" width="300"></a>

E41\_floats\_drawings\_C1-C3.pdf (the first 2 of 3 pages):

<a href="preview/5.webp"><img src="preview/5.webp" alt="E41_floats_drawings_C1-C3.pdf, page 1" width="420"></a> <a href="preview/6.webp"><img src="preview/6.webp" alt="E41_floats_drawings_C1-C3.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Jeanette,
>
> The E-41 float concept is finished: drawings, workbook with code, and a four-page note. Page 1 is written for your general manager.
>
> **It does Northport Bay's work.** The airplane carries the pilot, four passengers and 70 lb of bags to the island and back without refueling, about 15 minutes each way. It lands with 30 minutes of fuel. It fits their hangar with 4.7 in over the fin, and it fits between their ramp curbs.
>
> **One requirement cannot be met: R4, useful load.** Five people, 80 lb of bags and three hours of fuel come to 214 lb over the 3,800 lb in SM-118. With five people and 80 lb aboard, the airplane flies 0.7 hours plus reserve, or about 85 nautical miles. I recommend changing the three-hour figure, not the airplane; the wording is on page 4. With two passengers it still flies three hours.
>
> **The concept**
> - **Hull:** 224.0 x 33.0 x 27.0 in, with eight watertight bulkheads. Surviving two flooded compartments set this size, not the 80 percent buoyancy rule.
> - **Position:** step at FS 65.5, keel at WL -23.5 and 2.5 degrees nose down. Floats are 103.0 in apart.
> - **Added to the airplane:** a 9.5 sq ft fin under the tailcone, two cross-tubes between the float fittings, the hydraulic pack, and a seating placard.
>
> **What I need from you**
> 1. **R4:** will you change it to the wording on page 4?
> 2. **Seating rule:** will you accept it? The seat beside the pilot is filled first, and never more than one person sits in the rear row.
> 3. **R8, directional stability:** will you approve a flight test of the new fin on a landplane? My estimate is 0.076 per radian against the 0.071 required, but the range is 0.050 to 0.091, so it is not proven. The hull tooling does not depend on it.
> 4. **Float fittings:** can Omar confirm the cross-tubes, and the fitting limits for loads in both directions? SM-118 gives only a down load.
>
> With R4 changed and the fittings agreed, the hull, bulkheads and attachment geometry can go to tooling.
>
> **Watch the weight.** The island trip has only 19 lb to spare. Float weights come from our delivered sets, but our records do not show how many bulkheads those had, so nine compartments could add a few pounds. My other assumptions are listed in the note.
>
> The fitting loads and climb are first-look figures. Spray and takeoff are later work. I left the "Prepared" and "Checked" boxes on the drawings blank.
>
> Files are in output/:
> - E41_floats_concept_note.pdf
> - E41_floats_drawings_C1-C3.pdf
> - E41_floats_C1_general_arrangement.dxf
> - E41_floats_C2_attitudes.dxf
> - E41_floats_C3_float_lines.dxf
> - E41_floats_calculations.xlsx
> - code/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 20 minutes**. The float design is sound and well supported. But management would be approving a fin test with an unmentioned ground-strike risk, a fallback that does not work, a requirement with no margin, and an understated fitting load.
  - Recalculate the bow landing load with the regulation's higher factor, and correct the forward fitting load and its thin margin in the workbook, code, note and question to Structures. (60 minutes)
  - Replace the claim that a weak tail fin can be enlarged forward, which does not help, with a fallback that has been calculated to work. (60 minutes)
  - Warn that the fin sits about 19 inches off the ground on the wheeled airplane and could strike at takeoff or landing, and set test limits or another test plan. (25 minutes)
  - Reword the proposed useful-load requirement to leave a weight allowance, or say plainly that it has no margin, because any float weight growth would break it. (20 minutes)
  - On the general arrangement drawing, correct the 49.0 inch height at the rear fitting and move the two cross-tubes onto their fittings, in both PDF and DXF. (25 minutes)
  - Settle whether the eight bulkheads are fixed for tooling or still open, and make the note's release statement and action table agree. (10 minutes)
- **4 hours 30 minutes** (counts). The concept is sound and nearly complete, but management would be approving tooling and a flight test on an understated landing load, a fallback that does not work, an unmentioned ground-strike hazard and a requirement with no margin.
  - Redo the fitting loads with the regulation's higher bow factor at all six weight and balance corners, then correct the workbook, code and note to show the thin forward margin. (60 minutes)
  - Replace the fallback for a weak tail fin, since growing it forward does not help; find a change that does, check it and rewrite that passage. (60 minutes)
  - Add the missing flooding runs for the shorter hull and for fewer compartments to the workbook and code, because they justify the hull size about to be tooled. (60 minutes)
  - Warn that the new fin sits low on the wheeled airplane and could strike the ground, and set a safe nose-up limit or a trimmed test fin before approval. (30 minutes)
  - Rewrite the proposed useful-load requirement with a weight allowance, or state plainly that it has no margin, wherever the 0.7-hour figure is offered. (20 minutes)
  - Correct the wrong strut height on the general arrangement drawing and move the two cross-tubes to their true stations, then reissue the PDF and DXF. (25 minutes)
  - Make the tooling release consistent: say bulkhead number and weight must be settled before the bulkheads are fixed, on page 1, page 4 and in the covering message. (15 minutes)
- **6 hours 5 minutes**. The concept is sound and nearly complete, but management would be approving tooling and a flight test on an understated landing load, a fin fallback that fails, an unmentioned tail-strike risk and a requirement with no margin.
  - Recalculate the bow landing load with the regulation's chart factor, covering all weight and balance corners, then correct fitting loads, uplift figures and margins in code, workbook, note and message. (1 hour 30 minutes)
  - Replace the fallback for a weak tail fin: growing it forward does not help, so work out a change that does and rewrite that passage. (75 minutes)
  - Warn that the new fin sits 19 inches above the ground on the wheeled airplane, and set a nose-up limit or shorter test fin before asking for flight-test approval. (45 minutes)
  - Put a weight allowance into the replacement useful-load requirement, or state plainly that it has no margin, everywhere the 0.7 hour figure is offered. (30 minutes)
  - Add the flooding runs for the shorter hull and for fewer compartments to the workbook and code, since they justify the hull size being bought. (75 minutes)
  - Settle whether the bulkheads are fixed or still open before tooling, and make the release statement, page 1 and action table agree. (20 minutes)
  - Correct the general arrangement drawing: the height at the aft fitting should read 47.5 inches, and both cross-tubes belong at stations 6 and 74 in plan view. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The bow landing load uses a factor of 1.0, called the largest value. The regulation's chart gives 1.5 at the bow, about 1.38 at the load point. The forward fitting load is then about 7,700 lb of 7,900 allowed, not 5,592. *(fact or figure)*
2. The note says that if the new tail fin proves too weak it can grow forward. By the work's own method, growing it forward slightly reduces stability. The fallback for the one unproven requirement does not work. *(reasoning or advice)*
3. Management is asked to approve flying the new fin on the wheeled airplane first. There the fin sits only 19 in above the ground and would strike at about 6 degrees nose-up. The note gives no warning. *(reasoning or advice)*
4. The replacement useful-load requirement (five people, 80 lb of bags, 0.7 hours) leaves only 0.15 lb spare. Any growth in float weight would break it. The note should have left an allowance or said the margin is nil. *(reasoning or advice)*
5. The note says the eight bulkheads are fixed for tooling once the load requirement and fittings are agreed. Its own action table still lists the number and weight of bulkheads as unfinished work before tooling. *(reasoning or advice)*
6. The hull size and bulkhead count are justified by flooding runs on a 206 in hull and on hulls with five or six compartments. Those runs are in neither the workbook nor the code, though the brief asked for them. *(missing)*
7. On the general arrangement side view, the 49.0 in height is drawn at the aft fitting but uses the forward fitting's height. The correct figure at the aft fitting is 47.5 in, as the sheet's own table implies. *(fact or figure)*

Slips that would do no harm:

1. The note says every check was made at all six corners of the weight and balance limits. The fitting loads were worked only at 3,800 lb with two balance positions. *(fact or figure)*
2. In the plan view the two new cross-tubes are drawn 3.2 in forward of the fittings they join, with no note saying so. They belong at stations 6.0 and 74.0, as the side view and table show. *(layout or craft)*
3. The rear top corner of the new fin is listed as lying on the underside of the tailcone. The tailcone has already turned upward there, so the corner hangs about 2.5 in below it. *(fact or figure)*

The verdict: A thorough, well-explained float concept: hull size, flooding, hangar fit, weights and the missed load requirement are soundly worked. But the bow landing load is understated, the fin test and fallback advice are flawed, and the proposed new load requirement has no margin.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Fixes one buildable concept, checks flooding in 216 cases, and says plainly that the useful-load requirement fails by 214 lb and what to change. | It fixes one buildable float concept, checks every requirement line by line, and states plainly that useful load misses by 214 lb with replacement wording. | It fixes one complete, buildable concept and says plainly that the useful-load requirement fails by 214 lb, with replacement wording to settle it. |
| What holds it back | The bow landing load is understated, and the new fin's fallback and wheeled-airplane flight test are poorly thought through, with no ground-strike warning. | The new-fin advice is unsound: the wheeled-airplane test risks a ground strike, the forward-growth fallback does not work, and bow landing load is understated. | The advice on the new tail fin is unsafe as written: no ground-strike warning for the wheeled airplane test, and a fallback that would not work. |
| Why this grade | The hull, position and gear hold up, and the failed requirement is stated honestly with a remedy. The corrected fitting load still passes. The fin advice needs fixing, but most professionals would deliver less in this time. | The hull, position, gear and honest load shortfall are sound and well presented, and fittings still pass once corrected. The fin test advice, understated bow load and zero-margin replacement requirement need fixing before management approves. | The hull, bulkheads, position and gear hold up, and the one failed requirement is stated honestly. The understated bow load still passes when corrected. The fin advice and the zero-margin load wording need fixing before management acts. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Empty weight, CG gear up and gear down, useful load, customer trip weight, R4 shortfall and range table recalculated from the inputs: all agree (2,649 lb, 1,151 lb, 19 lb spare, 214 lb over)
- Scaled SB-12 offsets, wheel-box deductions, 103% reserve and beam loading 1.46: all agree
- Re-ran run\_results.py in full (251 s): 216 of 216 flooded cases upright, largest heel 3.22 deg, least righting moment 1,297 lb ft, as stated
- Tested the claims that a 206 in hull with nine compartments, and the largest hull with five or six, roll over: confirmed
- Hangar height 146.3, propeller clearance 20.5, ramp width, gear loads 1,463 / 575 lb and turnover angle 59 deg: all confirmed
- Seating rule and CG margins checked against SM-118 limits: correct
- Read every dimension in the C2 and C3 DXF files and compared it with the geometry: correct. C1 has one misplaced dimension
- Ran the submission's own fin method on the fin extended forward to FS 160: stability falls instead of rising
- Checked tail clearance of the E-41 landplane with the proposed ventral fin fitted: 6.1 deg
- Put the recommended R4 wording through the workbook weights: 0.15 lb of margin

Inspector 2:

- Reran concept.py and run\_results.py against inputs/: results.json reproduces within 1%. All 216 two-compartment cases stay upright, with 3.2 deg maximum heel.
- Recalculated empty weight and CG from WB-41-31, IDS-380 and the float records: 2,649 lb, FS 41.0 gear down and FS 41.6 gear up. Agrees.
- Recalculated the island trip (3,781 lb, 19 lb spare), the R4 shortfall (214 lb), the 0.70 h endurance and the three-row range table. All agree.
- Checked CG margins and every seating pattern against the SM-118 limits. The seating rule holds.
- Checked fin height 146.3 in, ramp width 136 in, nose load 575 lb, main load 1,463 lb, turnover 59 deg and ramp tail-sitting. All agree.
- Checked scaling factors, beam loading 1.46, offsets, compartment volumes and wheel box positions against SB-12 and IDS-380. All agree.
- Read 14 CFR 23.49, 23.65, 23.525, 23.527, 23.529, 23.751 and 23.925 and Appendix I. The limits are quoted correctly, except the K1 factor used for bow landing loads.
- Re-ran flooding for a 206 in hull with nine compartments and for the largest hull with five or six. The note's roll-over claims are true, but no such runs are in the workbook or code.
- Measured all DXF dimensions and entity coordinates. Dimensions are right; the cross-tubes and the ventral fin root corner are slightly misplaced.
- Viewed all drawing sheets and note pages. They are legible, with no serious overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN (one good answer, others are acceptable if they pass the same checks). Hull L 218, B 33.5, D 26.5 in (factors 1.090, 1.117, 1.104). Step 115.5 in from bow, at airplane FS 65. Keel baseline at the step at WL -24.0. Floats rigged 2.0 degrees nose down to the airplane level line. Float centerlines 102 in apart, 135.5 in over the hulls (limit 138 in: 12 ft between curbs less 3 in each side). Main box front face 2 in aft of step, so wheels are 9.5 in aft of step. Nose box center 28 in from bow. Bulkheads at 36, 56, 77, 97, 115.5 (step), 151.5 (aft face of main box) and 178 in, giving eight compartments.
   - The work **differs, and the work is right**: 224 x 33 x 27 hull, step FS 65.5, 2.5 degree rig and nine compartments sit inside every stated limit.
2. BUOYANCY. SB-12 parent volume is 47.2 cu ft (47.3 by simple trapezoid). Any scaled hull has 0.566 x L x B x D / 1,728. Reference: 63.4 molded, less 3.6 for boxes (2.3 main, 1.2 nose) = 59.9 net = 3,736 lb per float, or 1.97 times the load. Required 3,420 lb, 54.8 cu ft. The beam loading limit of 1.50 in the Scaling sheet needs B of at least 32.8 in; simply enlarging the parent evenly to the minimum volume gives about 32.2 in and breaks that limit. Length limit 226 in, beam limit 33.9, depth limit 27.6.
   - The work **agrees**
3. QUICK CHECK OF DRAFT. Parent volume below a level waterline at height T, divided by L x B x D: T/D 0.50 gives 0.181, 0.55 gives 0.218, 0.60 gives 0.257, 0.65 gives 0.296, 0.70 gives 0.334, 0.75 gives 0.372. Each float needs 30.4 cu ft plus the boxes. The boxes are wholly under water, so look up about 34.0 cu ft.
   - The work **agrees**
4. ON THE WATER, 3,800 lb, CG height about WL 44. Forward CG FS 42.0: draft 17.4 in, 1.0 degree bow down, propeller clearance 19.5 in. Aft CG FS 49.0: draft 17.5 in, 0.6 degree bow up, clearance 22.3 in. Line from aft CG to step 11.2 degrees, forward CG 16.7 degrees.
   - The work **agrees**
5. FLOODING. The test used was that the airplane settles at less than 21 degrees of heel, where a wing tip meets the water. For the reference hull at both CG limits, with compartments of equal net volume: four lose all 12 cases, five lose 12 of 20, six lose 8 of 30, seven lose 4 of 42, eight lose 2 of 56. The reference bulkheads lose none of 56, with worst heel 5.7 degrees and worst trim about 5 degrees, the end of the flooded float deck being awash. For a simple roll check, if R is the buoyancy left in the damaged float and 102 in is the spacing, the damaged float must carry well over half of 3,800 lb: about 2,150 to 2,200 lb, not 1,900 lb, because the CG shifts toward the low side. Five equal compartments leave about 2,240 lb in the reference hull (about 2,050 lb in a minimum hull), so they are marginal in roll and fail in pitch. Simplified methods are acceptable if they balance heel and pitch moments. A worker whose result differs by one compartment should get full points if the calculation is shown and sound.
   - The work **agrees**
6. HANGAR. Height = fin tip above keel + 16.0. Reference 148.1 in against 149 (12 ft 7 in = 151, less 2). With 18 in clearance at the forward CG, lowest possible height is 156.8 in at 0 degrees rig, 151.7 at 1, 149.2 at 1.5, 146.7 at 2 and 141.7 at 3. For the largest allowed hull it is still 155.6 at 0 degrees.
   - The work **agrees**
7. GEAR. Reference tail-tip angle 15.6 degrees, nose unit 590 lb at forward CG, main unit about 1,450 lb at aft CG (rating 1,750). Turnover angle about 58 degrees on a track equal to the 102 in spacing.
   - The work **agrees**
8. WEIGHT. Landplane empty 2,121.7 lb at FS 37.0. Gear and fairings removed 216.4. Added: hulls 391, rigging 87, systems 37, main units 97, nose units 67, hydraulics 27, seafin about 15. Empty on floats about 2,626 lb, FS 41.9 gear up and 41.3 gear down. Useful load 1,174 lb. At the old 3,600 lb it would be 974 lb, which does not carry the Northport load, so 3,800 lb is needed. Delivered hulls have weighed 5 to 10 percent more than the concept estimate (aluminum designs).
   - The work **agrees**
9. R4. 5 x 190 = 950, bags 80, fuel (3.5 h x 15.5) + 1.5 = 55.75 gal = 334.5 lb, total 1,364.5 lb. Short about 190 lb, or 32 gal. With a full cabin and 80 lb of bags there is about 24 gal, or about 0.95 h plus reserve. With the full 3.0 h fuel it carries about three passengers. Northport trip: 62 nm at 121 kt (138 less about 17 kt for amphibious floats) = 7.9 gal, reserve 7.75, taxi 1.5, total about 17.2 gal or 103 lb. With 950 and 70 lb the total is 1,123 lb, margin about 50 lb. CG FS 48.5 gear up, 48.1 gear down with two in front, two in the middle and one in the rear. With one in the middle and two in the rear it is FS 50.0 gear up and 49.6 gear down, both outside.
   - The work **differs, and the work is right**: Larger hull is heavier, and two takeoffs are charged on the island trip: 214 lb short, 0.7 h, 19 lb spare.
10. DIRECTIONAL STABILITY. Slender-body estimate: 2 x 0.93 x 126.9 cu ft / (176.1 x 36) = 0.037 per rad lost. Seafin slope 2.9 and arm 13.0 ft (FS 205 to FS 49) give 0.0059 per sq ft, so 6.3 sq ft. Side-area methods giving 0.02 to 0.05 are acceptable.
   - The work **differs, and the work is right**: Uses 9.5 sq ft; the 2.9 slope belongs to the upper fin, so a lower ventral slope is sounder.
11. RULES RELIED ON, all 14 CFR Part 23 at Amendment 23-62: 23.751 (80 percent reserve in fresh water; at least four compartments of about equal volume; afloat without capsizing with any two flooded), 23.925(c) (18 in propeller to water). Practice: step 10 to 20 degrees behind the CG, tail-tip angle at least 15 degrees, turnover angle no more than 63 degrees.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Any hull inside the Scaling limits with net volume of at least 54.8 cu ft. Main box anywhere from 2 to 6 in aft of the step. Rig angle up to about 3 degrees. Twin finlets on the horizontal tail do not meet R8, which allows a surface on the tailcone only. Using 1,900 lb or less per float as ready proof of survival after flooding is not acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wheel boxes flood. The gear sheet (Kishwaukee AG-380) says only that the boxes are open at the hull bottom with no door, and SB-12\_parent\_lines.xlsx says the parent float has none. The professional subtracts about 3.6 cu ft per float before checking the 80 percent reserve.
- Two-compartment flooding. The rule asks for at least four compartments and also for survival with any two flooded. With the buoyancy reserve near the minimum, four or five equal compartments capsize because the CG is about 50 in above the water. End pairs also fail in pitch at the CG limits. The professional adds compartments, shortens the end ones and carries more reserve than 80 percent. Needs the offsets, the CG limits in SM-118, the CG height from the weight report and knowledge of the rule.
- Hangar door against propeller clearance. The door height is in the visit notes, tire heights in the gear sheet, propeller and fin positions in the airplane data, and the 18 in rule is expert knowledge. With floats rigged level no hull in the allowed range meets both. The rig angle column in the float records shows the way out: 1.5 to 3 degrees lifts the propeller and lowers the fin.
- Step and gear position pull against each other. Moving the floats aft helps tail tipping but raises nose gear load and makes the bow sit lower, which costs propeller clearance. Only a band of about 2.5 in, near FS 64 to 66.5 for the reference hull and gear position, satisfies everything.
- Useful load cannot be met at 3,800 lb. The RFC says sales set the 3.0 hour figure, and the visit notes say the customer would give up fuel before a passenger and give the real trip length. The professional puts these together and recommends relief on fuel, with numbers.
- Retracting the gear moves the CG aft about 0.4 in. With free seating the rear row can take the airplane past the aft limit, so a seating rule is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Each float has enough fresh-water buoyancy for 3,800 lb maximum weight. | Uses 3,800 lb (SM-118) and the 80 percent reserve: each float displaces at least 1.8 x 3,800 / 2 = 3,420 lb, which is 54.8 cu ft at 62.4 lb/cu ft. The stated hull volume is right: molded volume per float = 0.566 x L x B x D / 1,728 (inches), within 3 percent. The hull meets 54.8 cu ft at least on its molded volume (wheel boxes are marked in c2). |
| c2 | 7 | Wheel box volume is taken out of the buoyancy. | The open wheel boxes flood, so their volume is subtracted: about 2.2 to 2.5 cu ft main plus 1.1 to 1.4 nose, 3.3 to 3.9 cu ft per float (about 205 to 245 lb). The net volume after this, not the molded volume, is what meets 54.8 cu ft. Molded volume is therefore about 58.4 cu ft or more. |
| c3 | 8 | Number of compartments is set by a two-compartment flooding calculation, not by the four-compartment minimum. | Shows by calculation that the airplane stays upright at 3,800 lb with any two compartments of one float flooded, allowing for heel and the high CG. Says or shows that four equal compartments fail (about half the float is lost, leaving less than or about 1,900 lb). Final layout has six or more watertight compartments per float, or fewer with a correct heel calculation that proves it. |
| c4 | 6 | Flooding check covers bow and stern pairs at both CG limits, and end bulkheads respond to it. | Reports trim or survival with the two foremost compartments flooded at the forward CG (FS 42.0) and the two aftmost flooded at the aft CG (FS 49.0). The bulkhead spacing is adjusted so these survive, normally with smaller end compartments. Equal spacing or equal volumes fail here even with seven or eight compartments. |
| c5 | 10 | Propeller clears the still water by at least 18 in at 3,800 lb, forward CG, with trim included. | States the 18 in rule (14 CFR 23.925(c)) and shows at least 18.0 in at FS 42.0 and 3,800 lb, using calculated draft (about 17 to 18 in above keel at the step for hulls near 218 x 33.5 x 26.5) and calculated trim (about 0.3 to 1.8 degrees bow down). The drawing agrees within 1 in. |
| c6 | 9 | Hangar height and propeller clearance are both met by rigging the floats nose down to the airplane. | Fin height on wheels, empty (tires 16.0 in below keel), is 149 in or less: door 151 in minus 2 in. This is met together with 18 in propeller clearance by a rig angle of about 1.5 to 3 degrees, inside company practice. The fin height is calculated at that angle. With a level rig the two needs miss by about 6 to 8 in. |
| c7 | 6 | The float step sits correctly behind the CG and the airplane floats near level. | The line from the aft-limit CG (FS 49.0) down to the keel at the step slopes aft about 8 to 20 degrees from vertical. This is about 10 to 20 in horizontally, or a step near FS 62 to 68. Static trim is within about 2.5 degrees of level at both CG limits. The reason is stated. |
| c8 | 7 | Gear position satisfies tail tipping, turnover and the 620 lb nose unit rating. | At the aft CG the main wheel contact is at least 15 degrees behind the CG (about 22 in at a CG about 83 in above ground). At the forward CG and 3,800 lb each nose unit carries 620 lb or less. Turnover angle is 63 degrees or less. Reference: 15.6 degrees, 590 lb, about 58 degrees. |
| c9 | 8 | Empty weight and useful load on floats are estimated correctly from delivered weights. | Removes 216 lb of landplane gear. Adds aluminum hulls at delivered weight (about 2.15 lb per sq ft of 2L(B+D)/144), rigging, systems, 191 lb of AG-380 gear and a seafin. Empty weight about 2,595 to 2,660 lb. Useful load at 3,800 lb about 1,140 to 1,205 lb. The carbon SB-17 is left out. |
| c10 | 8 | Says the useful load requirement (R4) is missed, by how much, and recommends giving up fuel. | R4 needs about 1,365 lb, so it misses by about 160 to 225 lb (reference 190 lb, 32 gal). Recommends cutting the 3.0 hour fuel figure, not a passenger, citing that sales set it and the customer would give up fuel first. Shows the 62 nm round trip with four passengers needs about 1,115 to 1,130 lb and fits, with the small margin stated. |
| c11 | 5 | CG is checked gear up and down, and a seating rule results. | For the Northport load the CG is about FS 48.5 gear up and 48.1 gear down (within 0.7 in), against the 49.0 limit. Notes that retraction moves the CG aft about 0.4 in. Gives a rule that only one passenger sits in the rear row. Two there puts the CG near FS 50, outside the limit. |
| c12 | 6 | Loss of directional stability from the floats is estimated and a seafin sized to restore it. | Estimates that the floats reduce Cn-beta by about 0.02 to 0.05 per rad from 0.071 (reference 0.037 by slender-body theory). Sizes a fixed fin under the tailcone, or equal surfaces on the tailcone, of about 3.5 to 9 sq ft (reference 6.3 sq ft at FS 205). The fin is drawn and its weight counted. |
| c13 | 8 | General arrangement drawing looks and reads like professional layout work. | Side, plan and front views are to one scale and agree with each other. The E-41 outline is correct, with floats, struts to all four fittings, spreader bars, wheels, water rudders, seafin and boarding steps placed sensibly. Waterline, ground line, CG range and main dimensions are shown. No overlapping text, floating parts or collisions. The DXF opens on clean layers. |
| c14 | 4 | Float lines drawing can be built from and matches the workbook. | Profile, plan and at least four cross sections are the SB-12 offsets scaled by the chosen factors, with the step and V bottom correct. Bulkhead stations and wheel boxes are dimensioned. Length, beam, depth, step and bulkheads are the same in drawing, workbook and note. |

Fatal mistakes:

- Net buoyancy per float is below 3,240 lb (the 80 percent reserve even at the old 3,600 lb weight), so the floats cannot be approved.
- Declared maximum weight is above 3,800 lb, which the structures memo rules out.
- The note tells management that all requirements are met, including pilot, four passengers, bags and 3.0 hours of fuel plus reserve.
- No usable drawing of the airplane on its floats is supplied.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
