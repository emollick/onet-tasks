# Plan the machining of a gearbox housing

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11959

> **O\*NET task:** Determine the sequence of machine operations, and select the proper cutting tools needed to machine workpieces into the desired shapes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the order of machining operations, the clampings and the cutting tools for two subsea gear housings, and explain the plan to the customer. |
|:---|:---|
| Employer (invented) | Patapsco University Instrument Shop, Baltimore, MD |
| To hand over | Excel process plan with tool list, and a PDF cover memo of up to five pages with clamping sketches |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **58 minutes**, so 95.6% of a person's time is saved (three judges: 55 minutes, 58 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Cruz, Program Manager, Lockwharf Subsea Systems  
> **To:** NC Programming, Instrument Shop, Patapsco University  
> **Date:** Tuesday, March 10, 2026, 11:52 AM  
> **Subject:** LX-4410 pan housing: need your process plan by noon Friday
>
> Hi,
>
> Roger Valdez says you're planning our housing. I'm between a design review and a supplier call, so quickly.
>
> We have two pan-axis housings on order with you (LX-4410 Rev C, PO 26-0317). You have both forgings and there is no third. Svetlana Boyd in our Quality group has to sign your process plan before anyone cuts metal, and I want it on her desk Friday, March 13, by noon.
>
> What I need from you:
>
> 1. **The process plan, as an Excel workbook (.xlsx).** Every operation from raw forging to boxed part, in order: which machine, how it's held, which tool from your crib cuts each feature. Include the trip to the anodizer. Roger told me how he wants the rows laid out and it's in his note, so follow that. One document should do for your floor and for Svetlana. Add the tool list.
>
> 2. **A cover memo, as a PDF, five pages at most.** Svetlana isn't a machinist, but she is sharp and she will ask why. Tell her why the order is what it is and how you're going to hold the bores and the gear center distance. Put in a simple sketch of each clamping, showing which way up the part sits, what it sits on, where it's held, and what gets cut.
>
> If you need a yes from us on anything, put it at the top of the memo, worded so Vikram Watson can approve it as written. He travels from the 19th, and I'll only get one shot at him.
>
> You don't need to send speeds, feeds or code. We still need both housings here on April 10. The boat sails on the 14th whether we're on it or not.
>
> Everything I have is in the folder: drawing (PDF and DXF), the frame interface sheet, our PO clauses, the forging cert and the anodizer's sheet. Roger added the crib count, the machine survey and his note.
>
> Thanks. I'm in meetings until about 4.
>
> Joan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LX-4410\_RevC.dxf](inputs/LX-4410_RevC.dxf) · CAD drawing (DXF), 275 KB
- [LX-4410\_RevC\_drawing.pdf](inputs/LX-4410_RevC_drawing.pdf) · PDF, 1,014 KB
- [LX-4415\_frame\_interface\_RevB.pdf](inputs/LX-4415_frame_interface_RevB.pdf) · PDF, 4 KB
- [PO\_26-0317\_quality\_clauses.docx](inputs/PO_26-0317_quality_clauses.docx) · Word document, 37 KB
- [forging\_cert\_88213-2.pdf](inputs/forging_cert_88213-2.pdf) · PDF, 4 KB
- [hardcoat\_process\_sheet\_CC-2611.pdf](inputs/hardcoat_process_sheet_CC-2611.pdf) · PDF, 3 KB
- [machine\_capability\_2026Q1.pdf](inputs/machine_capability_2026Q1.pdf) · PDF, 4 KB
- [shop\_note\_valdez\_2026-03-09.eml](inputs/shop_note_valdez_2026-03-09.eml) · email, 2 KB
- [tool\_crib\_export\_2026-03-09.xlsx](inputs/tool_crib_export_2026-03-09.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LX-4410\_cover\_memo.pdf](output/LX-4410_cover_memo.pdf) · PDF, 659 KB
- [LX-4410\_process\_plan.xlsx](output/LX-4410_process_plan.xlsx) · Excel workbook, 42 KB

LX-4410\_cover\_memo.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LX-4410_cover_memo.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LX-4410_cover_memo.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Joan,
>
> The process plan workbook and the cover memo (four pages) for the two LX-4410 housings are attached. The plan covers every step from raw forging to boxed part, plus the tool list, sizes before and after coating, and a day-by-day schedule.
>
> **We need one yes from Vikram.** It is at the top of the memo, worded so he can sign it as written. He travels from the 19th, so please get it to him as soon as you can.
> - **The request:** allow the four cavity corners to be R.200 max, instead of R.160, from 2.40 deep to the floor. Above 2.40 the drawing stands.
> - **Why:** no cutter in our crib makes the R.160 corner all the way to the floor. A new one would arrive after our time on the finishing machine ends.
> - **Effect on your frame:** none on fit. The frame's corner is larger down there. Corner clearance is .035, and your interface sheet asks for .005.
> - **If he says no:** we can't make these housings to the drawing by April 10.
>
> **What has to happen, and when**
>
> | Date | What |
> |---|---|
> | Mon, March 16 | Svetlana signs the plan. Tuesday the 17th is the last day we can recover from. |
> | Wed, March 18 | Vikram answers. |
> | Tue, March 31, 10 a.m. | Both housings leave on the anodizer's truck. If they miss it, they come back April 14, the day you sail. |
> | Fri, April 10, mid-afternoon | We deliver both housings. There is no spare time after coating. Can your dock receive them that late on a Friday? |
>
> **Tightest tolerance:** the two worm bores must line up within .0005, and our worst case is .0004. We will measure the first housing before finishing those bores in the second. That protects the second housing, but it can't rescue the first.
>
> **For Roger to settle this week**
> - The thread inserts (MS21209F1-15) are not on the crib count. He needs to sign that order by March 18.
> - Curtis Creek needs to confirm that the coating grows .001 per surface, which I assumed. They also need to add plugs for holes H5 and H6, which are not on their quote.
> - The standard for the P1 port, SAE J1926-1, was not in the folder. Someone should check the thread depth against the shop copy before March 20.
>
> I left the "prepared by" line in the workbook blank for a name.
>
> NC Programming, Instrument Shop
>
> Files are in output/:
> - LX-4410_process_plan.xlsx
> - LX-4410_cover_memo.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The plan, memo and approval request are sound and thorough. But one step would crash a tool holder into an irreplaceable part, and another leaves forbidden sharp edges. Both need fixing before Quality signs, because sequence changes afterward need a new signature.
  - Rework step 80.07, where the tool holder would hit the cavity's top wall: cut the seal bore from the back, recheck clearance, and correct the note and tool list. (20 minutes)
  - Move the inner edge breaks on both worm bores to after the final cavity cut in step 80.31, adding the table turns and updating step numbers wherever they are quoted. (20 minutes)
  - Correct step 80.50, which says the probe check proves the gear distance: tighten the accepted band or call it a cross-check, leaving proof to the inspection machine. (10 minutes)
  - Link the low and high coating growth figures to the main one on the Cut sizes sheet, so the limit check responds when the anodizer confirms the growth. (5 minutes)
- **58 minutes** (counts). The plan, approval request and schedule are sound. But one step would drive a tool holder into an irreplaceable part, and another leaves forbidden sharp edges. Sequence changes after signature need a new signature, so fix these first.
  - Change step 80.07 so the tool holder cannot hit the cavity's top wall: cut the seal bore from the back or extend the cutter, then correct the note and tool list. (20 minutes)
  - Move the inner edge breaks on both worm bores to after the final cavity wall cut, then renumber the steps and update the references to them. (20 minutes)
  - Correct step 80.50, which wrongly says the probe reading proves the gear center distance; include the table-turn error and leave the proof to the inspection machine. (10 minutes)
  - Link the low and high coating growth figures to the main one, so the limit check really responds when the anodizer confirms a different growth. (8 minutes)
- **65 minutes**. The plan, schedule and approval request are sound. But as written, one step would drive a tool holder into a part with no spare, and another leaves forbidden sharp edges. Both must be fixed before Quality signs.
  - Re-plan the step that opens the seal bore, for example by cutting it from the back, because the tool holder would hit the cavity's top wall. (25 minutes)
  - Move the inner edge breaks on both worm bores to after the final cavity cut, adding the extra table turns and updating step references and the tool list. (20 minutes)
  - Correct the probe check on gear center distance: include the table-turn height error, then tighten the pass band or stop calling it proof. (10 minutes)
  - Link the low and high coating growth figures to the main one, so the limit check responds when the anodizer confirms a different number. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Step 80.07 says the tool holder clears the cavity wall by .37 inch while opening the seal bore. The cutter must circle to cut that bore, so the holder would hit the top wall by about .06 inch. There is no spare forging. *(does not work)*
2. The inner edges of the two worm bores are broken before the cavity walls around them get their final cut. That cut removes the edge break and leaves sharp edges the drawing forbids. The edge breaks should come after step 80.31. *(reasoning or advice)*
3. The workbook says to change the coating growth and the limit check will follow. The check ignores the main growth figure and uses two separately typed ones, so it can still say 'Yes' when a size is out of limits. *(does not work)*

Slips that would do no harm:

1. Step 80.50 says a probe reading within .0004 proves the gear center distance is in tolerance. It leaves out the .0002 height error when the table turns, so the true worst case is .0012 against .0010 allowed. *(reasoning or advice)*
2. The fixture tool list puts two reamers in the same holder, HD-741, in two pockets at once. The shop has only one, so the reamers must be swapped between steps, and the list does not say so. *(fact or figure)*
3. Step 30.04 gives the metal left in the seal bore after drilling as .17 inch per side. It is about .19. The next step sets its own size, so no part is affected. *(fact or figure)*

The verdict: A thorough plan with a sound cutting order, correct coating allowances, a workable schedule and a clear approval request. It should not be signed yet: one step would drive a tool holder into the housing wall, and two bore edges are finished too early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the one corner the shop cannot cut and gives Engineering a precise, signable request with clearances, backed by a sound five-clamping sequence. | It finds the cavity corner the shop cannot cut to drawing and gives Engineering a precise, sketched request that can be signed as written. | It holds the critical bores in one clamping, works out pre-coating sizes, and gives Engineering a clear, signable request for the one feature the shop cannot make. |
| What holds it back | Step 80.07 claims holder clearance that does not exist, so running it as written would strike the cavity wall of an irreplaceable forging. | Step 80.07 claims the holder clears the cavity wall, but it would strike it by about .06 inch, with no spare forging. | Step 80.07 claims clearance that is not there, so the tool holder would hit the cavity wall of a forging that cannot be replaced. |
| Why this grade | The route, coating allowances, tool choices, schedule and approval request are stronger than most shops would send. One holder collision and misplaced edge breaks need correcting, but both are local fixes normally caught when programs are simulated. | The sequence, clampings, coating sizes, schedule and approval request are sound and easy to follow. One holder collision and misplaced edge breaks need fixing, but both are local changes normally caught when the program is simulated. | The plan is complete, well reasoned and clear enough to sign, with the hard problems found. One tool-holder collision and two edge breaks cut too early need fixing first, but those are local corrections, not a new plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Deviation D-1: recomputed corner clearances with the .010 offset. Got .051 at R.160, .035 at R.200 and .010 in the upper zone, all matching. Crib reach also confirms no cutter makes R.160 to the floor.
- Schedule: recounted 15 working days, the anodizer's turn time with the April 3 closure, the Tuesday/Thursday trucks and the HMC-2 window. April 9 return and April 14 if missed are both right.
- Error budgets for center distance, B1-B2, C2-C1 and C1 squareness, checked against the machine survey: hold up.
- Cut sizes sheet: recalculated pre-coat and post-coat sizes for H1, H2, C2, S1, cavity and outside. Correct at .001 growth.
- Cut sizes sheet: changed growth cell D4 to .0014 and recalculated. The limit check did not respond (see mistakes).
- Tools: checked crib numbers, quantities, reach, usable length, gauge lengths and the HMC-2 pocket count (23 + 16 = 39). Good, apart from one holder double-booked on VMC-2.
- Holder clearance at depth: checked cavity, C1, C2, H4, H6, B1 and B2 steps. Step 80.07 collides.
- Order of cuts in clamping 5: checked edge breaks against later finish cuts. B1/B2 inner edges are broken before the wall they sit on is finished.
- Fixture stack: checked screw engagement (.70), counterbore depths, pin fits and spindle minimum height. Work.
- Memo: four pages, all five clampings sketched, approval request at the top. Sketches match the plan and are legible.

Inspector 2:

- Deviation D-1: recalculated corner clearance as .051 at R.160, .035 at R.200 and .010 in the upper zone. All match the memo. The tool reach argument and Q3 content are sound.
- Pre-coat sizes: recalculated every row of the Cut sizes sheet, including the H1 pitch diameter x4 effect, H2 reamer choice, C2, S1, and C1 depth. All correct and inside drawing limits.
- Tool numbers, quantities, reach, coatings and holder bores checked against the crib export. All match, except that HD-741 is listed in two VMC-2 pockets with one in stock.
- HMC-2 pocket count: 16 + 23 = 39 of 40, correct. Longest tool is 10.3 against the 11.8 limit, correct.
- Holder clearance inside the cavity, checked for each deep step. All clear except step 80.07, where HD-716 hits the top cavity wall.
- Accuracy stack-ups for center distance, B1-B2, C1-C2 and squareness against the machine survey. The memo figures hold. The step 80.50 probe acceptance claim does not.
- Schedule: working days, anodizer truck days, April 3 closure, HMC-2 window, 15-day tool and insert lead time, CMM days. All correct.
- Fixture stack: screw lengths, counterbores, pin fits, spindle minimum height. Workable.
- Memo sketches and page images: orientation, holding and cut areas match the plan, and the text is readable. Memo is 4 pages against a limit of 5.
- Feature coverage: every drawing tag (H1-H6, P1, B1, B2, C1, C2, G1, G2, S1, R1, edges) has a cutting step, and masking and inserts follow the notes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND. The part is an aluminum box. Its cavity opens to the front. The worm shaft runs left to right through bores B2 (left) and B1 (right). The gear wheel shaft runs front to back through C1 and C2 in the back wall. The foot (bottom, datum A) carries four tapped holes H1 and two dowel holes H2. All sizes are inches.
   - The work **agrees**
2. REFERENCE PLAN. Other layouts are fine if they meet the same points.<br>10 Receive, check certificates, measure both forgings.<br>20 to 50 VMC-1, vise or toe clamps: rough the foot, top, front with cavity, and back. The ends can be roughed here or at the start of op 90. Leave about .060 a side. Cutters EM-140 or EM-138, FM-601, drills DR-245 and DR-246. From 16 March.<br>60 Unclamp, stand about 24 hours, measure the bend.<br>70 VMC-1, foot up, on the three-point rest FX-820 with light clamps: finish the foot. H2 drilled with DR-231 and reamed with RM-305. H1 drilled 5/16 (DR-234 or DR-235) and thread milled with TM-421.<br>80 VMC-1, foot down on pedestal FX-804 and base FX-801, two FX-832 pins, four 3/8-16 screws from below: finish the top. H5 with DR-221 then DR-223. The pedestal (6.85 x 4.10) is smaller than the foot, so cutters clear it. The part can stay on its pedestal for the move to HMC-2.<br>90 HMC-2, same fixture, 23 to 26 March. Semi-finish everything first. Then: outside faces and edges; cavity walls and floor; corners with EM-122 to 2.40 deep and EM-127 below; S1; H3; H4; H6. Back: P1. Left: G2 and rough B2. Right: G1. Last: finish C1 and C2 from the front, then B2 (BB-533) and B1 (FB-501 or BB-531) from the right. Probe or gauge the bores before unclamping.<br>100 Deburr the hole intersections, ultrasonic clean, CMM before coating (two working days, 27 and 30 March).<br>110 Mask and coat: truck Tuesday 31 March, five working days (1, 2, 6, 7, 8 April, closed on the 3rd), back Thursday 9 April.<br>120 Remove plugs, install H3 inserts, clean, thread gauges, final CMM 9 and 10 April. 130 Deliver both on Friday 10 April. There is no slack after the 31 March truck.
   - The work **agrees**
3. HMC-2 TOOLS, about 22 of 24 free pockets: FM-601, EM-138 or EM-139, EM-133, EM-127, EM-122, EM-105, CR-622, CM-611, CM-612, DR-228, TP-406, DR-212, TP-402, DR-207, DR-239, PC-431, TP-415, SM-631, FB-511, FB-512, FB-501 (or BB-531), BB-533. The probe is already in one of the 16 fixed pockets. Small differences are fine.
   - The work **agrees**
4. TOLERANCE FIGURES. Center distance on HMC-2 is vertical, so about ±.0002 against ±.0010. B2 to B1: turning the table 180 degrees mirrors the ±.0007 center error, so offset is up to .0014, which is .0028 on diameter against .0010. Re-probing leaves .0003 + .0003 = .0006 offset, .0012 on diameter, still over .0010 for B2 but inside .0020 for C2. Bars: BB-531 reaches 4.50 and BB-532 6.50, both short of 7.0. BB-533 is 10.30 long from the gauge line: inside 11.8 on HMC-2, over 9.0 on 5AX-1. On VMC-1 two seatings add at least .0008 + .0004 = .0012, over .0010.
   - The work **agrees**
5. COATING. Hard anodize of total thickness T grows about T/2 outward, the rest goes into the metal. That is general trade knowledge and is not in the files. T = .0018 to .0022, so growth is .0009 to .0011 per surface and .0018 to .0022 on a hole diameter. H2: .2500 + .0022 = .2522 to .2510 + .0018 = .2528. RM-305 measures .2524 and cuts 0 to .0002 over. C2: 1.6250 + .0022 = 1.6272 to 1.6270 + .0018 = 1.6288. S1: width loses .002, depth does not change because floor and face both grow. A 60 degree thread loses four times the growth on pitch diameter: .0036 to .0044. 3/8-16 UNC-2B pitch diameter is .3344 to .3401, so cut .3388 to .3437. Tap limits above basic .3344: H3 to .3359, H5 to .3369, H7 to .3379. All are too small. A worker who uses the full .002 per surface gets .2542 to .2548 for H2 and .008 on threads; that is wrong. Cutting S1 and C2 smoother than 32 Ra, because coating adds 8 to 16, is a good extra.
   - The work **agrees**
6. CORNER R1. Frame gap g = .010 a side. Diagonal clearance = 1.414 g + .414 (frame corner radius - housing corner radius). Upper zone, frame R.150: housing R.160 gives +.010; R.1875 gives -.001; R.200 gives -.007. Lower zone (below 2.30), frame R.250: R.1875 gives +.040; R.200 gives +.035; R.250 gives +.014. The limit for .005 clearance in the lower zone is about R.272. Only EM-122 (reach 2.50) makes R.160 to 2.40, and only EM-127 reaches 3.10 with a suitable coating and a floor radius under .06. EM-123 is out of stock: 15 working days from 13 March is 3 April, after the HMC-2 window. Corners cut then on VMC-1 would catch the 7 April truck at the earliest and return on the 14th or 16th. EDM is barred by clause Q4. The frame cannot change (IS-4415, F3).
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Roughing on HMC-2 or 5AX-1, if the part is still released and the foot re-cut before finishing. A tilted-tool method on 5AX-1 for the lower corners earns c5 and c6 only if it names a crib cutter, shows holder clearance to 3.10 deep and adds the clamping. RM-305 may be replaced by boring H2 to .2522 to .2528. One boring head reset between C1 and C2 is fine. Ring groove G1 may use SM-631 or SM-632, though SM-632 is TiAlN coated and fails check 7 of c12. Crib numbers may be replaced by clear tool descriptions.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Machine choice. Drawing tolerances must be set against the machine survey. The five-axis machine looks like the natural choice but is too inaccurate between angles and too short for the long bar. A professional stands the part on its foot on HMC-2 and finishes four sides in one clamping.
- B2 and B1 alignment. The drawing allows .0010, the survey shows a 180 degree turn costs up to .0028, and the crib holds one bar long enough. A professional bores both from the right end.
- Coating growth. The drawing and anodizer's sheet give total thickness only. A professional knows that half grows outward, and that a thread loses four times the growth. This changes the reamer, rules out every crib tap, changes the fixture pins, and does not apply to masked features.
- Cavity corners. Drawing note 7 cannot be met with crib tools at full depth, and a new tool misses the machine window. The frame interface sheet shows the tight radius matters only down to 2.30. A professional asks for relief below that depth only.
- Residual stress. The certificate and drawing say T6. A professional knows a plain T6 hand forging is not stress relieved and will move. The part is roughed all over, released, and given a new foot before finishing.
- Deep hole H5. It is about 24 diameters deep and is crossed by two other holes. A professional pilots it with a flatter-pointed, slightly larger drill and drills it before the cross holes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are all four bored and sealed sides finished in one clamping on HMC-2, standing on the foot? | The front, right, back and left sides are finished in one clamping on the horizontal machine HMC-2. The part stands on its finished foot and is bolted up from below through the four H1 holes, so nothing blocks a side. The reason uses survey figures. Example: in this position the gear center distance (1.5000 ±.0010) is a vertical distance that table rotation does not touch, error ±.0002. A worker may instead show why the others fail: 5AX-1 has ±.0016 between table angles and a 9.0 in. tool limit; VMC-1 adds ±.0008 per re-seat plus ±.0004. |
| c2 | 11 | Is bore B2 finished from the right end, through B1, using damped bar BB-533? | B1 and B2 are finish bored at the same table position, from the right end. B2 is reached through B1 with BB-533 (8.00 reach; at least 7.0 plus overtravel is needed). The plan or memo says why the table is not turned 180 degrees to bore B2 from the left: ±.0007 doubles to about .0014 offset, or .0028 on diameter, against .0010 allowed. Entry must be from the right because B1 is the larger bore. |
| c3 | 5 | Are C1 and C2 both finish bored from the front at one table position, with tools that reach? | Both are finished from the front, through the cavity. C2 uses FB-512 (5.00 reach, 4.25 plus overtravel needed). C1 uses FB-511 or FB-512 (3.66 needed). Finishing C2 from the back is acceptable only if C1 or C2 is re-probed after the turn and the error is shown to be about .0012 on diameter against .0020. |
| c4 | 10 | Is the forging roughed all over, released and left to move, then given a new finished foot? | The plan roughs all the main faces and the cavity with stock left on (about .04 to .10 a side). It then unclamps the part, lets it stand, and re-cuts the foot without forcing it flat, before any finishing. The reason is given: the forging is plain T6, quenched and never mechanically stress relieved (T652 would be), so it will bend when the cavity comes out. |
| c5 | 10 | Does the memo ask for a two-zone change to cavity corner R1, backed by the frame clearance? | The request is at the top of the memo. R.160 stays from the front to a depth between 2.30 and 2.50 (2.40 is ideal). Below that the limit becomes about R.200 (anything from R.188 to R.270 works). It gives the frame clearance: about .010 in the upper zone, and about .035 in the lower zone at R.200, against .005 required. It is worded for approval as written. |
| c6 | 4 | Does the plan show why R1 cannot be made as drawn, and when the answer is needed? | States that no cutter in the crib makes R.160 at 3.10 deep (EM-122 reaches 2.50; EM-123 would reach but none are left). A new one takes 15 working days, so arrives after HMC-2 is lost on 26 March, or too late for the 10 April delivery. Asks for the answer by 18 March (three working days, before V. Watson travels on the 19th), or by the 20 March program freeze at the latest. |
| c7 | 8 | Are the coated dowel holes H2 reamed to .2522 to .2528 before coating, using RM-305? | H2 uses reamer RM-305 (.2525) with a before-coating size inside .2522 to .2528. Half of the .0020 coating builds outward, so each hole closes by about .0020 on diameter. C2 is also bored oversize, 1.6272 to 1.6288 (about 1.628), and groove S1 is cut about .184 wide with depth unchanged at .104. |
| c8 | 7 | Are the H1 foot threads thread milled oversize, instead of tapped with a crib tap? | H1 is cut with thread mill TM-421 to a pitch diameter of .3388 to .3437 before coating, or about .004 over normal. The reason is given: build-up of .001 per surface takes four times that, .004, off the pitch diameter. The crib taps (H3, H5, H7, largest about .3379) would all be tight after coating. |
| c9 | 4 | Are the masked features cut to drawing size, with no coating allowance? | B1 (1.3780 to 1.3790), B2 (1.1811 to 1.1819), C1 (1.8504 to 1.8514), threads H3 and H4, and port P1 are cut to the drawing. The plan shows them masked or plugged, and H3 inserts go in after coating. |
| c10 | 8 | Is deep hole H5 piloted with DR-221, drilled with DR-223, and drilled before holes H6 and P1? | H5 is drilled from the top with the part on its foot. DR-221 (.1882, 150 degree point) makes a short pilot, then DR-223 (5.90 usable) drills 4.60 deep. H6 and P1 come later, so the long drill runs in solid metal and keeps its coolant. |
| c11 | 5 | In the HMC-2 clamping, are the final bore passes left until after the heavy cutting? | Outside faces, cavity walls and floor, holes, and ring grooves G1 and G2 come first. The final passes on C1, C2, B1 and B2 come last or nearly last. Final bores are checked before the part is unclamped. |
| c12 | 8 | How many of the eight listed tool checks does the plan pass? | One point each. (1) S1: EM-105. (2) Cavity floor and lower corners: EM-127, not EM-128 or EM-129. (3) H4: long drill DR-212 and long tap TP-402. (4) H3: 13/64 drill and insert tap TP-406, not TP-405. (5) G2: slot mill SM-631. (6) Outside edges: CR-622. (7) No AlTiN or TiAlN coated cutter anywhere, since these stick to aluminum. (8) The HMC-2 tool list is counted and is 24 or fewer. |
| c13 | 4 | Is the part located on oversize .2520 dowel pins to suit the holes before coating? | The finishing fixture uses FX-832 pins (.2520), because the H2 holes are about .2525 until coated. Standard .2500 pins would allow about .0012 of shift each way and can push the bores past their .005 position tolerance. FX-831 (.2510) with a reason also earns full points. |
| c14 | 5 | Could the non-machinist follow every clamping from the memo sketches alone? | There is one clear, labeled sketch per clamping. Each shows which way up the part is, what it sits on, where it is held and what is cut, and agrees with the workbook. The memo is five pages or fewer and explains terms in plain words. |

Fatal mistakes:

- The plan cuts cavity corners R1 larger than R.160 at any depth without asking Lockwharf for approval. Clause Q3 says such parts will be returned, and there is no spare forging.
- The plan has no separate machining stage before coating and after roughing, so finished bores are cut straight from the raw forging in one pass.
- The plan uses electrical discharge machining (EDM) on the part, which clause Q4 forbids.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
