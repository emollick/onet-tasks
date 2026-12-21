# Program the 4160-6 matchplate for CNC milling

[All jobs](../../../README.md) › [Production](../../README.md) › [Patternmakers, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 12039

> **O\*NET task:** Program computerized numerical control machine tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write complete, ready-to-run CNC milling programs and a setup sheet for a two-sided aluminum foundry matchplate that must be finished in one evening shift. |
|:---|:---|
| Employer (invented) | Carondelet Drainage Products, St. Louis, MO |
| To hand over | CNC program files (.nc) and one PDF setup sheet with a half-page cover note |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER PT-26-0318**
>
> **Carondelet Drainage Products, St. Louis. Pattern Shop**  
> **Opened by:** Carol Banks, Pattern and Tooling  
> **Entered:** Tue 06/16/26, 10:52 am  
> **Priority:** 1  
> **Pattern:** 4160-6 flashing clamp ring, 2-on matchplate, Rev C  
> **Machine:** VF2-2, fixture FX-22  
> **Needed by:** Thu 06/18/26, noon
>
> **Request**
>
> Need the NC for the 4160-6 plate, both sides, out of the solid. Blank B-118 is in the rack with the tooling holes done. Everything you need should be attached. I'm between meetings all day and then at the vendor tomorrow so don't wait on me.
>
> Dakota has VF2-2 Thursday 3:30 to 11:30 pm and that's all we get. Friday we're closed for Juneteenth and Deborah has the plate on the line Monday morning. It has to come off finished Thursday night. Dakota will be by himself, nobody to call.
>
> Run it how we always do, cope complete, turn it over, drag complete. Two programs, one flip. The flatness business on the last two was clamp torque and he's had the refresher, so that's handled.
>
> Use what's in the carousel. Kai has nothing else and can't get anything ground before July.
>
> **What I need back**
>
> - The programs, .nc files, ready to load and run. All of it: roughing, finishing, edges, lettering, gating. Dakota isn't going to be typing anything in except offsets.
> - One setup sheet, PDF, for the whole job. Offsets, tools, clamping, run order, real cutting times so I can see it fits the shift. Put a plot of the finished toolpaths for each side in it so I can look at it on my phone.
> - First page of that PDF: half a page to me. Anything you did different from what I asked, anything I need to decide or tell people. Keep it short, I'll be reading it in a hallway.
>
> Follow PS-114. The old 4145-4 program is in there if you want to see how Margaret laid hers out. Winona's acceptance list is in the email, she is checking every line of it this time.
>
> Thanks, sorry for the rush
>
> CB

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4160-6\_matchplate\_RevC.dxf](inputs/4160-6_matchplate_RevC.dxf) · CAD drawing (DXF), 83 KB
- [4160-6\_pattern\_layout\_RevC.pdf](inputs/4160-6_pattern_layout_RevC.pdf) · PDF, 61 KB
- [FX-22\_tab\_fixture.pdf](inputs/FX-22_tab_fixture.pdf) · PDF, 37 KB
- [O41451\_old\_job\_first\_two\_tools.nc](inputs/O41451_old_job_first_two_tools.nc) · machine code (G-code), 195 KB
- [PS-114\_CNC\_programs\_RevF.docx](inputs/PS-114_CNC_programs_RevF.docx) · Word document, 38 KB
- [QN-26-041\_and\_052\_plate\_flatness.pdf](inputs/QN-26-041_and_052_plate_flatness.pdf) · PDF, 5 KB
- [RE\_4160-6\_plate\_acceptance.eml](inputs/RE_4160-6_plate_acceptance.eml) · email, 2 KB
- [VF2-2\_machine\_card.txt](inputs/VF2-2_machine_card.txt) · text, 1 KB
- [receiving\_plate\_blanks\_2026-06.csv](inputs/receiving_plate_blanks_2026-06.csv) · CSV table, 1 KB
- [tool\_crib\_VF2-2\_2026-06-15.xlsx](inputs/tool_crib_VF2-2_2026-06-15.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4160-6\_setup\_sheet.pdf](output/4160-6_setup_sheet.pdf) · PDF, 1.0 MB
- [O41601.nc](output/O41601.nc) · machine code (G-code), 41 KB
- [O41602.nc](output/O41602.nc) · machine code (G-code), 379 KB
- [O41603.nc](output/O41603.nc) · machine code (G-code), 101 KB

4160-6\_setup\_sheet.pdf (the first 4 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="4160-6_setup_sheet.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="4160-6_setup_sheet.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="4160-6_setup_sheet.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="4160-6_setup_sheet.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> The 4160-6 programs and the setup sheet are done, and the job fits Dakota's shift. Cutting is 4 h 09 m. With setups and my allowance for checks he finishes about 10:34 pm, with about 55 minutes to spare. I ran the programs through a computer simulation; nothing has been cut. It showed no crashes or gouges, and surfaces came out within .003 apart from the small corners noted on page 8.
>
> **What I did differently**
> - **Three programs and two flips, not two and one.** Both bad plates read flat in the clamps and went .017 to .019 out when let go. The second was clamped at a witnessed 25 ft-lb. That points to the blank moving as metal comes out, not torque, so the old order would likely do it again. The new order is:
>   1. Rough the cope and flip.
>   2. Rough the drag, let the plate go and reclamp, then finish the drag and flip.
>   3. Finish the cope.
> - **Lettering redrawn.** Cut as drawn, USA-1 and USA-2 would cast backwards. The letter cutter also doesn't fit inside the 4 or the A. The wording, height and location are the same, but the 4 is now open at the top.
> - **Offsets are for B-118 only.** It measures 2.462, not 2.500. There is enough metal.
>
> **What I need from you**
> 1. **Who finishes the plate before Monday?** It comes off Thursday night with the tabs on and no bushing or mounting holes. Sawing, jig boring, Winona's check and her sand pull are all still to do, and Friday is closed. Deborah should know.
> 2. **Talk to Dakota before Thursday.** He'll be expecting two programs. Stop 1 in the second program, where he lets the plate go and reclamps, is the step he can't skip.
> 3. **Tell Winona** that QN-26-052 looks like stress in the blank, not torque.
> 4. **Programmer's name.** PS-114 wants it in each program header and on the sheet. I left it for you to fill in.
>
> This order should fix the flatness, but it hasn't been proven on a plate here. Dakota's last check is a sweep with the clamps off. If it's out more than .005, the sheet tells him to write down the readings and leave it, not press it.
>
> Files are in output/:
> - O41601.nc
> - O41602.nc
> - O41603.nc
> - 4160-6_setup_sheet.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The programs and cutting order are sound. But one wrong check number would make a lone night operator stop a good job or cut the ring oversize, and this is the only shift available.
  - Correct the expected ring size at the last wall check on the top side, about 6.595 not 6.602, on the setup sheet and in the third program's notes. (15 minutes)
  - Tell Carol in the note that the raised lettering now curves around the ring, moving end characters about 1/8 inch, instead of saying it is in the same place. (5 minutes)
- **20 minutes** (counts). The programs and plan are sound, but one wrong check figure would make a lone operator stop the job or cut the part oversize on the only night available. Correct that and it can run.
  - Correct the outside size the operator should find at the last wall check on the top side: about 6.596, not 6.602, or alter that cut to leave 6.602. (20 minutes)
- **25 minutes**. The programs and plan are sound and fit the shift. But one wrong check size near the end would make a lone operator stop the job or cut the ring oversize, with no spare machine time.
  - Correct the expected ring size at the last wall check, about 6.595 not 6.602, in the setup sheet and in the third program's notes, including the correction rule. (20 minutes)
  - Put the programmer's name in the top of all three programs and on the setup sheet, as the shop standard requires. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. At the last wall check on the cope side, the operator is told the ring should measure 6.602 in. The program actually leaves 6.594 to 6.597. Following the correction rule would make the casting oversize or stop the job, with nobody to call. *(fact or figure)*
2. The note tells Carol the redrawn lettering is in the same place as the print. The print sets each line straight; the programs bend it around the ring, moving the end characters about 1/8 in. She should have been told. *(fact or figure)*

Slips that would do no harm:

1. The tool table lists the 1/4 in. end mill at 22 and 25 inches per minute. In the drag program it mostly cuts at 10. The program controls the feed and the times are right, so no harm results. *(fact or figure)*

The verdict: The programs cut the right shape, fit the shift, and sensibly change the order to prevent another warped plate. But one wrong check size on the last set-up could make the operator spoil or stop the job, and a lettering layout change goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It saw that stress in the blank, not clamp torque, bent the last two plates, and reordered the job to release it before finishing. | It reads the two failed plates correctly as stress in the blank and re-orders the job, with a release and reclamp, to fix it. | It sees that stress in the blank, not clamp torque, warped the last two plates, and reorders the job to release it before finishing. |
| What holds it back | The last cope wall check gives the wrong target size, so a lone operator could stop the job or cut the casting slightly oversize. | The last cope wall check gives a wrong target size, which could stop a lone operator late in the only available shift. | The cope-side wall check gives 6.602 when the program leaves about 6.595, so Dakota could stop or wrongly correct late in the shift. |
| Why this grade | Complete programs and a clear setup sheet that fit the shift and tackle the real cause of two failed plates. One wrong check number late in the night, and an undisclosed lettering change, keep it from the top grade. | Complete programs, a clear setup sheet, and a sound fix for the warping that spoiled two earlier plates. One wrong check size near the end could halt the night's work, so it falls short of the top grade. | Complete programs and a clear setup sheet that fix the real cause of two scrapped plates and catch backwards lettering. One wrong check figure could stall a lone operator, and the lettering shift went unmentioned, so it falls short of top marks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all three programs: no bad arcs, H matches T everywhere, G41/G40 only in G01, X/Y inside soft limits, and Z home before every tool change, M00 and program end. All passed.
- Simulated material removal on a .005 grid from the 2.462 blank: no rapid cuts, no holder, shank or clamp hits, and the steepest T01 ramp is 2.87 deg against a 3 deg limit. Passed.
- Compared the finished surfaces with the DXF and the layout: parting planes, tops, walls, draft, bores and fillets came out right. The only excess is at the gate and lug corners that page 8 already notes.
- Recalculated G54, G55 and G56, jack heights, tab-to-parting checks, finished diameters and the sign of the D and G56 corrections: all correct.
- Worked out the Stop 2 diameters from the semi-finish paths: drag ring 6.546, drag bore 4.789 and cope bore 4.705 are right. The cope outside diameter is wrong: it comes to 6.594 to 6.597, not 6.602.
- Added up cutting time from distances and feeds: about 247 min against 248.7 stated. The shift table adds up to 10:34 pm.
- Compared the cut lettering with the DXF: it reads right on both faces, with correct height and about .065 stroke. It is laid on a curve, not on the print's straight line.
- Compared the tool table speeds and feeds with the programs: they match except for T04.
- Looked at the page images: setup diagrams, jack positions and flip orientation agree with the programs.

Inspector 2:

- Wrote a cutter simulation of all three programs (measured crib tools, shanks, holders, clamps, 2.462 blank): no holder or shank contact, no clamp hits, no rapid into metal, every rapid-down stops at least .050 clear
- Parting planes, casting, lug, runner, gate and well tops against Rev C: all on size (.350, .625, 1.100, .600, .200, .500)
- Walls against the DXF at several heights: ring, lugs, bores, runner, gates and well within about .001, apart from the fillets, rounded edges and gate corners
- Travel limits at G54/G55/G56: largest Y is 7.82 from center, so it stays inside the Y 0 to -16 travel. T01 ramps are 2.9 deg at most against the 3 deg limit
- Work offsets, jack heights (1.672, 1.150, 1.750) and the .672 and 1.250 checks: recomputed, correct
- Stop 2 wall sizes (6.546, 4.789, 6.602, 4.705), finish sizes, and the sign of the D and G56 corrections: correct
- Cutting time re-added from feeds and distances: 34.3, 160.4 and 52.5 min against 34.4, 161.2 and 53.1 stated. The shift schedule adds up
- PS-114: safe starts, H and D numbers, comp on and off in G01, G28, M01, file size and names all follow it. Programmer name is blank, and the sheet and message both say so
- Lettering: USA-1, USA-2 and 4160-6 all read right on the cut face, .060 high. Positions compared with the DXF do not match, see mistake
- All eight PDF pages viewed: readable, and the plots match the programs

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Plot each .nc file from above with a G-code viewer or a short script that tracks T, X, Y, Z, G0/G1/G2/G3. Work in tool-center coordinates with D = 0. If the programmer let D hold the tool radius, use the D values on the setup sheet to get the center path; that is against PS-114 but mark geometry on the real center path. Z0 is the parting plane of the side being cut. If another program zero was chosen, shift the figures below.
   - The work **agrees**
2. TARGET SHAPE (height above parting plane). Cope: ring with lugs .350, letters to .410, runner .625. Drag: ring 1.100, letters to 1.160, lugs .600, ingates .200, well .500. Outlines are at the foot; ring foot radius 3.300, bore 2.350, lug .550 on 3.600, blends .25. Draft: outside 2°, bore 3°, gating and letters 10°.
   - The work **agrees**
3. LOCATIONS. Cope file = drawing coordinates. Drag file = same X, Y sign changed: ring centers (-4.75,-1.60) and (4.75,-1.60); ingates X-6.35/-5.45, -4.00/-3.10, 3.25/4.15, 5.35/6.25, from Y+4.90 down to the ring; well (0,+4.60). An older ingate 2 position (-3.93/-3.03) is superseded.
   - The work **agrees**
4. CENTER DISTANCES. Closest safe tool-center distance from cavity center outside the drag ring with the tip at Z0: T02 3.675, T03 3.550, T04 3.425, T06 3.547, T07 3.461, T08 3.393, T09 3.569, T10 3.530. Formula: the largest value of (tool radius at height h) minus (h x tan 2°) for h from 0 to 1.100, plus 3.300. T10: radius .125 at the tip, .257 at .75 high. Bore, center may go out to: T09 2.100, T03 2.100, T04 2.225. Ring wall above ingates (Z.200): T06 3.540, T08 3.387. Ring wall above lugs (Z.600): T05 3.529. Rounding cutter T11 on the ring outside edge: about 3.387 at Z about 1.04 drag, 3.413 at Z about .29 cope; bore edge 2.283 drag, 2.243 cope.
   - The work **agrees**
5. OFFSETS. X: pin -27.350 + 12.250 = -15.100. Y -7.850. Z (cope plane .725 below the top tab face): cope up 2.462 - .725 = 1.737; drag up .725 + .500 = 1.225. Sum always 2.962. Wrong answer from the nominal blank: 1.775 and 1.225, sum 3.000, plate .538 thick. Roughing and finishing the same face use the same Z.
   - The work **differs, and the work is right**: Uses Z 1.750 and 1.212; still sums to 2.962, gives a .500 plate and leaves clean-up metal both sides.
6. TRAVEL. Y travel 0 to -16.000 with Y zero at -7.850 gives program Y -8.150 to +7.850. X is not a limit.
   - The work **agrees**
7. CLAMPS. Tops are .80 above the blank face: 1.525 above the cope plane, 2.037 above the drag plane. Noses at |X| 11.45, |Y| 3 to 5.
   - The work **agrees**
8. RUN ORDER AND TIME. A trial solution was written and simulated; it cut the full shape with no gouge beyond .006 and no holder or travel trouble. It used T01 and T04 to rough, T03 and T04 for floors, T06 and T08 outside walls, T05 lug fillets, T09 bores, T10 gating, T11 edges, T12 letters. Cutting time was about 49 min rough cope, 131 min rough and finish drag, 44 min finish cope, about 225 min in all. With 105 to 125 min of set-ups that is about 6 hours, inside the 8-hour window. Faster or slower is fine if the figures match the code.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Drag roughed first instead of cope. Finishing the cope before the drag, as long as both were roughed first. Four programs instead of three. Small areas cut with T07 on the cope side (walls only .350 high, so it clears). Fillet at the lug cut with T13. Corners finished by a small cutter in fine steps on gating only. Drag letters turned either way up if right-reading and centered. The tiny triangles inside the 4 and A may stay filled. Ingate sides within about .25 of the ring may have 2° instead of 10° (Hiroshi's email allows less draft there).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Carol's 'two programs, one flip' order (brief) and the 'clamp torque' cause in both quality notices conflict with the evidence in the same notices: second plate at a witnessed 25 ft-lb, .017 bow; blanks flat before; flat while clamped. Winona's email checks flatness unclamped. A professional roughs both faces, lets the plate move, then finishes, and tells Carol. One more turn-over costs 30 minutes and fits the shift.
- The drag is drawn looking through the plate (layout and DXF notes), and the fixture keeps the A end on the left pin either face up, so the turn is about the X axis and only Y changes sign. The drag letters are drawn right-reading in that see-through view, so mirroring everything makes them backward. Letter outlines must be moved to the mirrored spot but kept right-reading. Pattern lettering reads the same way as casting lettering. Mirroring code also reverses climb cutting.
- 'Fillets .12R unless noted' (layout sheet 2) with a .12-radius 2° tool in the carousel invites a fillet round the foot of every wall. Trade knowledge: pattern walls meet the plate sharp at the parting line. Only the lug-to-ring corner on the drag gets the fillet.
- The tapered tools are wider higher up. The 10° gating cutter run to the ring at tip radius digs about .10 into the ring wall; T07 has the right tip for the ingate 2 gap but only .75 of flute on a 1.100 wall, so its shank digs in about .036. Crib list plus layout heights must be put together. T08 is the tool that fits. The same geometry means wall paths shift inward where they run above a shelf.
- The blank is 2.462, not 2.500 (a line in the receiving log), and offsets are heights above the fixture rail (fixture sheet). Using the layout's nominal stack-up gives a .538 plate against .500 +/- .005 in the email.
- The fixture pin is at machine Y-7.850 (fixture sheet) on 16.000 of Y travel (machine card), so a cutter cannot start outside the plate at the back, and T01 cannot plunge. Entries must ramp inside the limits. At the ends, tabs and clamps block overrun, and stubby T02's holder hits the clamps on the deeper drag side.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Both faces are roughed before either is finished, the plate is released in between, and Carol is told why. | Run order roughs cope AND drag, leaving stock, before any parting plane or wall is finished on either side, with a release/reclamp before finishing. Usual answer: O41601 rough cope; turn over; O41602 rough drag, release, finish drag; turn over; O41603 finish cope (four programs is equally good). The front page says plainly this is not the 'two programs, one flip' she asked for, and that clamp torque is not the cause: the second plate was torqued to 25 ft-lb with a witness and still bowed .017 (the first was at about 40 and bowed .019), both blanks were flat before cutting and flat while clamped, so metal removal released stress. |
| c2 | 9 | The drag program is mirrored top to bottom (Y sign changed, X unchanged). | In the drag program(s), with X0 Y0 at plate center: cavity 1 center X-4.750 Y-1.600, cavity 2 center X+4.750 Y-1.600; lug centers cavity 1 (-3.818,-5.077) (-8.227,-0.668) (-2.204,+0.946), cavity 2 (4.750,-5.200) (1.632,+0.200) (7.868,+0.200); ingates and sprue well on the +Y side, well at (0,+4.600), ingates reaching Y+4.900. Cope programs use the drawing coordinates unchanged (Y+1.600). Setup sheet keeps A end on the left pin for both faces. |
| c3 | 7 | Drag lettering USA-1 and USA-2 is cut right-reading, at the mirrored location. | Plot the letter-cutter moves of the drag program looking straight down. The text reads normally (it may be tilted or upside down, but must not be a mirror image). USA-1 is centered near X-6.72 Y-3.57 on cavity 1 and USA-2 near X2.33 Y-3.00 on cavity 2, within about .05. The cope text 4160-6 also reads normally near (-2.06,+2.32) and (7.17,+3.00). |
| c4 | 9 | Walls meet the plate in a sharp corner; the .12 fillet is cut only where lug meets ring. | Every final wall pass at Z0 on both sides uses a sharp-cornered cutter (T06, T07, T08, T09 or T10, not T05, T13 or T16). T05 (or a ball cutter giving about .12 radius) is used only on the drag, running along the ring wall across the top of the six lugs at Z.600. Reason: the fillet note is for inside corners of the casting; a fillet at the parting line would leave a fin all round the casting. |
| c5 | 9 | No cutter body digs into the 1.100-high drag ring wall around ingates and the lug gap. | At Z near 0 in the drag program, no tool center comes closer to a cavity center, on the outside, than: T10 3.530, T07 3.461, T06 3.547, T08 3.393, T04 3.425, T03 3.550 (allow .005). The gating cutter T10 must therefore stop about .23 short of the ring, not .125, because its 10° cone is wider higher up. T07 must not be run tip-to-wall at 3.425, as its shank rubs above .75. The last bit of ingate side and the corners by the ring are finished with T08 (2° there is allowed by Hiroshi's email). The gap between ingate 2 and the 315° lug (about .35 wide) is cleaned to the plate. |
| c6 | 8 | Wall contours use the right tapered tool and correct center offsets at every level. | Outside casting walls use a 2° tool, bore the 3° tool T09, gating the 10° tool T10. Tool-center radius from cavity center at Z0: T06 on ring 3.547 (it uses the measured .4935 tip, not .500, which would give 3.550), T08 3.393; bore with T09 2.100 both sides; lug with T06 .797 from lug center. Where the ring wall is cut above a shelf the path moves in by height x tan 2°: over the ingates at Z.200, T06 3.540 or T08 3.387; across lugs at Z.600, T05 3.529. Allow .003. A wear value of -.0065 in D06 with a .500-based path is an equal answer if stated. |
| c7 | 8 | Z work offsets give a .500 plate from the actual 2.462 blank. | Z offsets are numbers on the setup sheet, as heights above the rail. Cope-up Z plus drag-up Z must equal 2.962 (2.462 + .500). With .725 taken above the cope parting plane: cope-up G54 Z1.737, drag-up Z1.225. Any other split with the same sum is right if both faces still clean up (cope plane at least .625 below the top face; drag plane at least 1.160 below the other). X and Y offsets are X-15.100 Y-7.850 for both faces. |
| c8 | 7 | Every move stays inside machine travel and every entry suits the tool. | All programmed Y values lie between -8.150 and +7.850 in every program (Y travel is 16.000 and the fixture sits off center). No spindle speed above 7500. T01 is never fed straight down into metal; it ramps or helixes at 3° or less. No G51, G68, macro or sub call to another file. |
| c9 | 6 | Toolholders and tools clear the clamps and the full-height tabs. | First Z after each tool change is above the clamps (at least 2.04 above the drag parting plane, 1.53 above the cope plane, with the .725 split). No cutter edge passes \|X\| 11.250. T02, sticking out only 1.900, is not used at the drag parting plane with its center beyond about \|X\| 10.46 while \|Y\| is between 2.0 and 6.0, because the 1.97 holder would hit a clamp whose top is 2.037 up. T03 there is right, or T02 with a longer stickout written on the setup sheet. |
| c10 | 8 | Simulated result leaves every surface on both sides machined, with nothing missed. | Plot or simulate all programs. Cut to final size: plate on both sides out to \|X\| 11.0 and \|Y\| 8.0 at Z0, inside both bores; cope casting tops .350, runner top .625; drag ring tops 1.100, lug tops .600, ingate tops .200, well top .500; .06 edge rounds on ring outside, bore and lug tops; letters .06 proud with the floor cleared round them; runner, ingates and well with 10° sides. No islands or ridges left between passes. |
| c11 | 5 | Wall finishing is one full-height climb pass, with smooth entry, using wear-only comp. | Final wall passes run in a single lap with the tip at the foot of the wall, so no horizontal step lines lie across the direction the pattern is drawn from sand. Outside walls are traveled clockwise and bores counter-clockwise in BOTH cope and drag (climb cutting, G41, not G42). G41 with its D number starts and ends on a straight G01 move off the wall. D registers are listed as zero or a small wear value. |
| c12 | 4 | Speeds and feeds are ones an experienced machinist would run in 6061 with these cutters. | Each tool has its own S and F. Reasonable ranges: T01 3000-7500 rpm at .004-.010 in. per tooth; T03 5000-7500 at .002-.006; half-inch HSS tapers T05, T06, T09 about 1200-4600 rpm at .001-.004; T08 4000-7500 at .0005-.002; T12 6000-7500 at no more than about .0015 (30 ipm or so). Per tooth = F / (rpm x flutes). Roughing depth with T01 is within its .60 insert length. |
| c13 | 4 | Cutting times on the setup sheet match the code, and the whole job fits the shift. | Times are given per tool and per program and agree within about 15% with distance divided by feed worked out from the .nc files. The sheet adds set-ups from the fixture card (45 + 30 + 30 min, plus 20 if reclamped same side up) and shows the total against the 8 hours from 3:30 to 11:30. A sound job totals roughly 4 to 7.5 hours all in. |
| c14 | 4 | The setup sheet tells Dakota how to support and check the plate in each set-up. | After the first face is cut the .5 plate spans 22 in. between rails, so jacks are called for underneath with positions and heights, worked from the 1.000 sub-plate. With the .725 split: cope face down, about 1.375 under the ring flange and 1.100 under the runner when finished (less by any stock left on); drag face down, about 1.137 under the ring tops. They are to touch, not lift. It also says not to pull a bowed plate flat with the clamps, and to check plate thickness .500 before release. |

Fatal mistakes:

- The drag side is cut unmirrored or mirrored left to right, so cope and drag do not match and the plate is scrap.
- A path cuts through the pattern (gouge over .030 into ring, lug, letters or runner), or rapids into solid metal, a clamp or a tab.
- The casting walls have no draft, or draft the wrong way, so the pattern cannot be drawn from the sand.
- The programs are samples, outlines or templates, not code that cuts the whole plate; or they cannot run as written (missing tool calls, tool length offsets, spindle start or feeds).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
