# Convert bottling star wheel programs to new drawings

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › demanding assignment for O\*NET task 11955

> **O\*NET task:** Implement changes to machine programs, and enter new specifications, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a proven set of CNC milling programs, setup sheets and notes so a small shop can cut bottling-line parts for a new, larger bottle. |
|:---|:---|
| Employer (invented) | Ahtanum Ridge Change Parts, Yakima, WA |
| To hand over | One .nc text file of G-code programs, Excel setup sheets, and a one-page memo (.docx or PDF) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SR-235 / Naches Grade Burgundy: notes from Tues 5/12 shop meeting**  
> Typed up by Angela between calls, sorry for the state of it
>
> There: me, Piotr, Keoni, Liam
>
> - Vincent signed off the drawings Friday. PO is in. He fits the parts Fri 5/22 at 3.
> - Machine is Liam's Thurs 5/21, evening shift, all four part numbers. He has only ever run the Bordeaux set (SR-210) and nobody else is here that night. If something is different from last time it has to be on his sheet, he won't guess.
> - No CAM. The SR-210 files went when the old PC died, so what's in the control is what we have. Liam dumped the memory Monday, plus offsets, and walked the carousel and crib.
> - Keoni says don't bother with new programs, run the SR-210 ones and take .59 out of the cutter diameter offset on the body stars, .60 on the body guide. If that works, great, tell me. If not I want the reason in writing, because he will ask.
> - Steel for the Zillah job: Piotr to chase.
>
> **ACTION (you): get the SR-210 programs changed over to the SR-235 drawings, ready for Liam to load.**
>
> What I need back, by end of day Thurs 5/14:
>
> 1. The programs for all four parts, plus any subs they need, in one .nc text file laid out like the memory dump. Use our number block. Change what has to change and leave the rest looking the way Keoni and Liam are used to.
> 2. Setup sheets for the four parts, .xlsx, same layout as the SR-210 ones, first-piece table filled in with what he should be aiming for.
> 3. One page to me and Keoni (.docx or PDF): what you changed and why, the answer on the offset idea, and what Liam should watch on the first piece.
>
> It all runs on what's in the building. Nothing we order now gets here before the 21st. Speeds and feeds are in the crib list, use those.
>
> I'm in Prosser all day Wed and Piotr is off until Monday, so if you have to make a call, make it and write it down.
>
> Angela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FX-14\_FX-15\_fixture\_sheets.pdf](inputs/FX-14_FX-15_fixture_sheets.pdf) · PDF, 42 KB
- [RE\_Burgundy\_change\_parts.eml](inputs/RE_Burgundy_change_parts.eml) · email, 1 KB
- [SR-210\_drawings\_revB.pdf](inputs/SR-210_drawings_revB.pdf) · PDF, 102 KB
- [SR-210\_setup\_sheets.xlsx](inputs/SR-210_setup_sheets.xlsx) · Excel workbook, 14 KB
- [SR-235\_drawings\_revA.pdf](inputs/SR-235_drawings_revA.pdf) · PDF, 103 KB
- [VF3\_carousel\_and\_crib.xlsx](inputs/VF3_carousel_and_crib.xlsx) · Excel workbook, 9 KB
- [VF3\_memory\_2026-05-11.nc](inputs/VF3_memory_2026-05-11.nc) · machine code (G-code), 19 KB
- [VF3\_offsets\_2026-05-11.txt](inputs/VF3_offsets_2026-05-11.txt) · text, 2 KB
- [VF3\_program\_index.xlsx](inputs/VF3_program_index.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SR-235\_changeover\_note.docx](output/SR-235_changeover_note.docx) · Word document, 70 KB
- [SR-235\_programs.nc](output/SR-235_programs.nc) · machine code (G-code), 15 KB
- [SR-235\_setup\_sheets.xlsx](output/SR-235_setup_sheets.xlsx) · Excel workbook, 17 KB

SR-235\_changeover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SR-235_changeover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Angela,
>
> The SR-235 programs, setup sheets and one-page note are done. I checked the toolpaths by computer against the drawings, crib limits and hold-down washers. Nothing has been on the control, so Liam should run graphics and a dry run on the first one.
>
> **Keoni's offset idea: no.** The pocket comes out right at 3.555, but the offset moves every edge, not just the pocket.
> - **Body star:** the OD drops to 10.905 against a low limit of 11.490, and the tip radii go sharp.
> - **Body guide:** the nose and corner radii go sharp.
> - **Z depths:** these don't change with the offset. On the 1.250 plate the old hub program would crash the spot drill on the first hole.
>
> **Calls I made**
> - **New tool for the body parts:** T4 is too short for a 1.250 plate. I used the .488 regrind 1/2 XL from the crib as T17. H17 and D17 read zero now, so Liam has to set both.
> - **Body star hold-downs:** use 2.50 screws and Ø1.00 washers. The cutters hit the old Ø1.50 washers, and the chamfer tool hits a Ø1.25. He goes back to the old screws and washers for the neck stars.
> - **Body guide blank:** it is 8.00 x 6.95 now, .30 shorter on the filler side.
> - **Neck star hub sub:** it still calls O08012, which is already in memory, so it isn't in the new file. All the SR-210 programs are untouched for Vincent's spares.
>
> Each setup sheet has a shaded "Different from Bordeaux" block for Liam. I left the "by" line blank for you to fill in.
>
> **Need from you before the 21st**
> 1. Do we have 1.250 acetal for two Ø11.75 rounds and the body guide? Nothing I was given shows stock.
> 2. Can someone mic T17 and set it up early? Check that it cuts to center and that there is a spare ER32 holder. It is the only one in the building, and -01 and -03 can't be finished without it.
> 3. Who can Liam call that night? His sheet says to call you if T17 or the pilot bore is out.
>
> Files are in output/:
> - SR-235_programs.nc
> - SR-235_setup_sheets.xlsx
> - SR-235_changeover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The cutting paths match the new drawings, depths and tools suit the thicker plate, and the operator's sheets spell out every difference. The offset question is answered with reasons. Stock and the single long cutter are clearly flagged for checking.
- **Nothing** (counts). The programs match the new drawings, tools and fixtures. The setup sheets tell Liam exactly what differs, and the offset idea is answered with reasons. Stock and cutter checks are flagged as ordinary shop preparation.
- **Nothing**. Cutting paths, depths, tools and clamping hardware match the drawings and what the shop has. The offset question is answered with reasons, and the operator's sheets spell out every difference from last time. It can be loaded as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The programs cut all four parts to the drawings, using only tools and hardware already in the building. The setup sheets warn the operator about each hazard, and the note correctly explains why the offset shortcut fails. No mistakes were found.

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
| What it does best | It finds the hidden traps: short cutter, washer collisions, longer screws, leftover pocket material and shared subs, and gives Liam a clear fix for each. | It catches the linked traps: short cutter, undersize regrind, pilot path, washer and screw changes, shared subs, and puts each on Liam's sheet. | It catches the traps of the thicker plate, including short cutter, washer collisions, screw length and loose slugs, and puts each on Liam's sheet. |
| What holds it back | The one-page note and Liam's sheets are dense, and the body parts depend on a single reground cutter that someone must check beforehand. | The setup sheets and one-page note are dense, and nothing has been run on the control, so Liam must prove it out alone. | The shared hub sub is left out of the new file, and the one-page note is dense for a quick shop read. |
| Why this grade | The programs match the drawings, use only tools in the building and leave old jobs untouched. Keoni's idea gets a clear, numbered answer. Most experienced machinists would miss at least one of the collisions or tool limits caught here. | Programs match the drawings and use only tools in the building. The offset shortcut is refused with clear numbers, and the night operator is warned of every change. Most experienced machinists would miss at least one of these. | The programs match the new drawings and use only tools in the building. The old programs are protected, the offset idea is answered with numbers, and the lone night operator is told exactly what differs. Few would catch this much. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Profile subs O07221-O07224: rebuilt every arc from its endpoints and radius. Arc centers match the drawings within .0003, joints are tangent within .03 deg, and sizes are right: pocket 3.555 / 1.325, OD 11.495, waist 2.870 / 5.110, filler edge 1.126 / 2.246, back edge 4.190 / 5.310.
- Line-by-line diff against the SR-210 memory dump for O07202, O07203, O07204 and O07212: only the needed lines changed. All sub calls resolve. Only O08012 is outside the file; it is already in memory and this is stated.
- Z depths on the 1.250 plates: drills, reamer, c'bores (.88), roughing steps (.256) and T17 steps (.32) are within flute length, crib DOC limits and the .25 skin limit.
- Speeds and feeds match the crib list, including T17 at 4500 RPM and 45 IPM.
- Pilot bore with the .488 cutter: 2 x 1.0065 + .488 = 2.501. The 'cutter dia + 2.013' rule and the .4870-.4890 window are right.
- Pocket hog O07211: the old single loop does leave a loose crescent in a 3.555 pocket, and the added loop clears it.
- Hold-down clearance on SR-235-01: T3 and T17 hit a 1.50 washer, the T6 shank hits a 1.25, and a 1.00 clears by about .07. Cutter and chamfer holders clear the heads.
- Screw lengths through the plate and .500 skin: 2.50 gives .56 of thread on the 1.250 plate, 2.00 gives .06, 3.00 bottoms out. A 2.50 bottoms out on the .750 neck plate. All as stated.
- SR-235-03 blank: the old +2.50 edge leaves a strip of about .10, and the new 8.00 x 6.95 blank clears.
- Offset-idea answer: OD 10.905, tips and noses go sharp, D04 becomes -.090, neck OD 11.395, and the old Z.85 rapid is .40 below the top of a 1.250 plate. All correct.
- Setup sheet first-piece aims, tolerances, wall values (.39 and 1.51), tool data and the D-offset correction directions all check.
- Claims about the tool crib, offsets printout, program index and shared subs match the input files.
- Page images: the note fits on one page, the figure agrees with the text, and the setup sheets are readable and follow the SR-210 layout.

Inspector 2:

- Profile subs O07221-O07224: rebuilt every arc from endpoints and R. Centers, radii and tangency (worst .022 deg) match the SR-235 drawings at mid-tolerance: pocket 3.555 / 1.325, OD 11.495, guide R7.815/13.815 and R6.695/12.695, back edges 4.190 / 5.310. OK
- Line-by-line diff of O07202, O07203, O07204 and O07212 against O07102, O07103, O07104 and O08012, and a read of O07201 against O07101: only the needed changes. All sub calls resolve (O08012 is already in memory). OK
- Z depths on the 1.250 plate: clearances up .50, c'bore floor at Z.37 = .88 deep, drills and reamer through and within .25 of skin. OK
- Crib limits: T3 steps .256 (max .30), T4 c'bore steps about .294 (max .40), T17 steps .32 (max .35), speeds and feeds, flute length and stickout. OK
- Pilot bore: 2 x 1.0065 + .488 = 2.501. The 'cutter dia + 2.013' rule and the .4870-.4890 window hold. OK
- Raster simulation of roughing on -01: the old hog sub leaves 8 loose chunks, the new two-loop O07211 leaves none. OK
- Guide blank: the old 7.25 size leaves a strip on the filler side on -03, the 6.95 size does not. OK
- Washer clearance on -01: T3 and T17 hit a 1.50 washer, the T6 shank hits a 1.25 by .05, a 1.00 clears by .07. OK
- Screw engagement: 2.50 gives .56 on the 1.250 plate, 2.00 gives .06, 3.00 bottoms, and 2.50 bottoms on the .750 plate. OK
- Offset answer: D less .59 gives pocket 3.555, OD 10.905, tip radii gone, D04 = -.090. Less .60 on the guide puts the arcs and back edge on size but loses the nose and corner radii. Necks less .10 give OD 11.395. OK
- T17 choice: 1.280 cut against T4's 1.00 flute, the XL and 5/8 unavailable, pocket 17 empty with H17/D17 at zero, D12 wear -.0040, D13 and D16 in use. OK
- Setup sheets: tool tables, aims, walls (.39 / 1.51), D-correction directions and rerun points (including the second N4 in O07204) checked against the drawings and programs. OK
- Deliverables: one .nc file in dump layout with 072xx numbers, four setup sheets, one-page note. The claims in the note and message match the files. OK

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ: each program starts with a line 'O' plus five digits. X, Y and Z are positions, R on a G02/G03 line is an arc radius, R on a G81/G83/G85/G47 line is the height the tool drops to at full speed. G00 is a full-speed move. G41 D## switches on cutter compensation. Worked values below were checked by simulating both the old and new programs.
   - The work **agrees**
2. MID-TOLERANCE: pocket 3.550 +.010/-.000 aims at 3.555, so R1.7775. OD 11.500 +.000/-.010 aims at 11.495, R5.7475. Neck pocket 1.320 +.010 aims at 1.325, R.6625. Guide radii +.010/-.000 aim .005 over. The old programs follow the same habit (R1.4825 for a 2.960 pocket), so the files show it.
   - The work **agrees**
3. BODY STAR OUTLINE, first pocket at 0 degrees, running clockwise from mid-land (X5.31 Y2.1995): G02 X5.4114 Y1.9367 R5.7475; G02 X5.2776 Y1.6241 R.25; G03 X5.2776 Y-1.6241 R1.7775; G02 X5.4114 Y-1.9367 R.25; G02 X5.1959 Y-2.4569 R5.7475. The other seven are the same points turned by 45 degrees.
   - The work **agrees**
4. NECK STAR OUTLINE, first pocket: G02 X5.697 Y.7606 R5.7475; G02 X5.6001 Y.5282 R.25; G03 X5.6001 Y-.5282 R.6625; G02 X5.697 Y-.7606 R.25; G02 X4.5662 Y-3.4906 R5.7475. The rest repeat every 45 degrees.
   - The work **agrees**
5. BODY GUIDE OUTLINE, from X0 Y-4.19, clockwise; the right side mirrors the left: G01 X-2.3195 Y-4.19; G02 X-2.4823 Y-3.908 R.188; G03 X-1.591 Y1.5537 R7.815; G02 X-1.4553 Y1.7029 R.125; G03 X1.4553 Y1.7029 R13.815; G02 X1.591 Y1.5537 R.125; G03 X2.4823 Y-3.908 R7.815.
   - The work **agrees**
6. NECK GUIDE OUTLINE, from X0 Y-5.31: G01 X-4.6521 Y-5.31; G02 X-4.7777 Y-4.9821 R.188; G03 X-3.2418 Y2.9537 R6.695; G02 X-3.0991 Y3.1301 R.125; G03 X3.0991 Y3.1301 R12.695; G02 X3.2418 Y2.9537 R.125; G03 X4.7777 Y-4.9821 R6.695.
   - The work **agrees**
7. Start point, direction and order may differ, I/J may replace R, and macro or rotated code is acceptable if it gives the same shape. A lead-in must be straight and longer than the cutter offset radius (.395 for the rougher).
   - The work **agrees**
8. BODY STAR HEIGHTS (Z0 bottom, top Z1.25): old R.85, Z.80 and Z.85 become about 1.30-1.35; old retract Z1.0 about 1.5; spot .65 to 1.15; engrave .74 to 1.24; chamfer .59 to 1.09. Unchanged: drill Z-.15 and Z-.11, ream Z-.06, counterbore floor .37, through cuts -.03. Existing Z2.0 tool-change heights still clear. Rough passes, for example .994, .738, .482, .226, -.03.<br>BODY GUIDE (Z0 top): heights and chamfer unchanged; rough to -1.28, for example -.256, -.512, -.768, -1.024, -1.28; finish -1.28; counterbore -.88, in three steps.
   - The work **agrees**
9. PILOT BORE: path radius = 1.2505 - .244 = 1.0065. Left at 1.0005 the bore is 2 x (1.0005 + .244) = 2.489 against 2.500 minimum.<br>ROUGHING GAP: outline pass path radius = 1.7775 - .395 = 1.3825, less .375 = 1.0075. The old ring clears to .40 + .375 = .775. A gap of .2325 is left. Rings at .40 and .80 clear it.
   - The work **agrees**
10. TOE CLAMPS for the first stage need step blocks .50 higher on the 1.25 blanks; worth a line on the setup sheet, no separate points.
   - The work **agrees**
11. HOLD-DOWNS: pocket bottom = 6.000 - 1.7775 = 4.2225. Washer edges from center: 1.50 gives 4.250, 1.25 gives 4.125, 1.00 gives 4.000. The chamfer cutter runs .10 off the wall with a .25 body radius, so it reaches in .15, to 4.0725, at the height of the washers. Screws: 2.50 button head gives about .56 thread engagement; 2.00 gives .06; 3.00 bottoms in the .75 tapped hole. In the hub counterbores the 1.50 cap screw gives about .63. The neck star keeps its old hold-downs (pocket bottom 5.3375).
   - The work **agrees**
12. OFFSET SHORTCUT: .500 - .59 = -.09. Pocket radius would be 1.7775, but OD = 11.495 - .59 = 10.905, and the R.25 tips go sharp because .295 is more than .25. On the body guide the arcs and back edge would be right, but the R.125 noses and R.188 corners go sharp. Depth, roughing and engraving would still be wrong.
   - The work **agrees**
13. FIRST-PIECE AIMS: body star pocket 3.555, wall to hand hole .3945, OD 11.495, bore 2.501, counterbore .88, thickness 1.250. Neck star pocket 1.325, wall 1.5095. Body guide waist 2.870 (2.880 +.000/-.020), filler edge to upper hole 1.126, back edge 4.190, counterbore .88. Neck guide waist 5.110, filler edge to upper hole 2.246, back edge 5.310.
   - The work **agrees**
14. ENGRAVING should read SR-235-0x 750 BUR in all four. A missed one is an error but not fatal; take it off c10. The two neck parts keep T4, .750 thickness and the old depths.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Z zero differs by part. Stars use the bottom of the plate (setup sheets, program headers, FX-14 sheet); guides use the top. Going from .750 to 1.250 leaves star floor and through depths alone but makes every clearance height wrong, including those inside hub sub O08012. For guides the reverse holds. A professional treats the two families separately and searches every Z and R.
- Cutter reach. T4 (carousel list: 1.00 cutting length, 1.25 stickout) cannot cut 1.28 deep. The only long cutter on hand is a .488 regrind. That in turn breaks the pilot bore, which is coded on a fixed center path for a .500 cutter, and pockets 13 and 16 only look free. A professional follows the chain through: tool, pocket, D value, bore code, setup sheet.
- Hold-down clash. The larger pocket reaches to 4.2225 from center; the 1.50 washers on the old setup sheet reach 4.250. The 1.25 washers clear the end mill but not the body of the chamfer cutter. A professional works out the swept path of every tool, then uses the hub counterbores or the 1.00 washers.
- Incomplete roughing. With the bigger pocket, the single roughing ring and the outline pass no longer overlap, so eight loose crescents about .23 wide and 1.25 thick are left to be thrown by the cutter. A professional adds a ring.
- Shared subprograms. The index says only SR-210 calls O08012 and O07111, but the memory dump shows O06604 and O06812 call them too, and the customer wants spare Bordeaux stars. A professional copies to new numbers.
- The offset shortcut. It sounds right, and the arcs really would come out at the right radius, but it moves every edge, so the OD shrinks and the small outside radii vanish. A professional says why in terms the shop will accept.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the body star (SR-235-01) outline match the new drawing, aimed at mid-tolerance? | In its outline subprogram all 8 pocket arcs are R1.7775 (accept 1.776-1.779), tips R.25, outer arcs R5.7475 (accept 5.746-5.749), and the end points match the list in 'answers' within about .002. Points repeat correctly every 45 degrees. |
| c2 | 10 | Do both center guide outlines (SR-235-03 and -04) match the new drawings, aimed at mid-tolerance? | Body guide: star arcs R7.815, filler arc R13.815, back edge Y-4.19. Neck guide: R6.695, R12.695, Y-5.31. Radii within .002. Nose R.125 and base corner R.188 kept and tangent. End points match 'answers' within about .002. |
| c3 | 5 | Does the neck star (SR-235-02) outline match the new drawing while staying a .750 plate? | Pocket arcs R.6625 (accept .661-.664), tips R.25, outer R5.7475, end points as in 'answers'; every depth and height stays as in O07102 and it still calls the existing hub subprogram O08012 (or an exact copy). |
| c4 | 12 | In the 1.250 body star programs, is every rapid, retract and R height above the plate top? | Z0 is the BOTTOM of the star, so the plate top is now Z1.25. No G00 move, R value or between-hole retract over the plate is below Z1.25; typical values are 1.35 and 1.5. Check four places: hub subprogram (old R.85, Z.80, Z.85), engraving (old R.85), profile approach (old Z.85), profile retract (old Z1.0). Spot Z1.15, engrave Z1.24 and chamfer Z1.09 also move up by .5. |
| c5 | 9 | Is the stub cutter T4 replaced by the long .488 regrind wherever 1.25 plate is cut deep? | T4 has 1.00 of cutting length and 1.25 stickout; the cut is 1.28 deep, so its holder would hit the part. Crib item EM-500-3XR (.488 dia, 2.00 length) is used in both body programs and the hub subprogram, with matching T, H and D numbers, in pocket 12 or 17. Pockets 13 and 16 look empty but their D registers are in use (.7900 and .2000). T4 stays in its own pocket. |
| c6 | 8 | Is the 2.500 pilot bore corrected for the .488 cutter? | The old code cuts the bore on a fixed center path (X1.0005, I-1.0005) that only suits a .500 cutter. The new one is either a path radius of about 1.0065 (1.006-1.007), or is cut with cutter compensation D12/D17 to a programmed radius of 1.250-1.251. Result is 2.500-2.502. |
| c7 | 9 | Does roughing clear the whole of the bigger body pocket, leaving no loose piece? | The old roughing subprogram O07111 makes one pass at radius .40, clearing to .775. The new outline pass starts clearing at 1.0075. At least one further pass fills the gap, for example a second at radius .80 (anything from about .64 to 1.15). It is a new subprogram, with no uncut core left either. |
| c8 | 11 | Does the body star setup move the hold-downs out of the cutters' way? | The old 1.50 washers reach 4.250 from center; the new pocket bottom is at 4.2225, and the chamfer cutter reaches in to about 4.07. Solution: six 3/8-16 x 1.50 cap screws in the hub counterbores (holes J1-J6), or 1.00 washers with 2.50 button heads. The setup sheet states it, and the M00 message in the program agrees. |
| c9 | 6 | Are the existing programs left untouched and the new ones given their own numbers? | New work uses O072xx (and O08014-8019 for a new hub subprogram, though O072xx is acceptable for it). O07101-O07124, O08012 and O07111 are not altered or reused. The memo says O08012 and/or O07111 are also called by the other customers' programs O06604 and O06812, which the index does not show. |
| c10 | 6 | Are counterbore and hole depths right for each part's own Z zero? | Body star counterbore floor stays at Z.37, the same number as before, because Z0 is the bottom. Body guide floor becomes Z-.88, because Z0 is the top. Body guide through depths go to about Z-1.40 (.406 drill), Z-1.36 (.242 drill), Z-1.31 (reamer) and Z-1.28 (profile). Body guide chamfer stays Z-.16. |
| c11 | 6 | Does the memo refuse the cutter-offset shortcut for the correct reason? | It says no and explains that the offset moves the WHOLE outline by about .295-.30, not only the pockets. Star OD would drop to about 10.905 and the R.25 tips, or the guide's R.125 noses, would go sharp. It may fairly note the guide arcs alone would come out right. It also mentions a negative offset (about -.09) or that thickness is not dealt with. |
| c12 | 5 | Could Liam set up the body parts from the sheets alone? | Body sheets show the new cutter with pocket, 2.25 stickout and D value .488, wear offset zeroed if pocket 12 is used (a leftover -.0040 is there), 1.250 blanks, and five or more roughing depths. First-piece aims are recalculated: pocket 3.555, OD 11.495, bore 2.501, pocket-to-hand-hole wall about .395, body guide waist 2.870, neck guide waist 5.110. |
| c13 | 3 | Do the body programs' depth steps and the new cutter's speeds follow the crib list? | 3/4 rougher steps are .30 or less, down to Z-.03 on the star and Z-1.28 on the guide (normally five passes). New cutter runs S4500 F45, with counterbore and bore steps of .35 or less. |

Fatal mistakes:

- Any rapid move or R height in the 1.250 body star programs, or their hub subprogram, is below Z1.25 over the plate: the tool crashes into solid material.
- The body star or body guide is sent out with the old SR-210 outline, or relies on the .59/.60 offset change instead of new geometry.
- Existing programs O08012 or O07111 are changed under their own numbers, which would wreck other customers' parts.
- The .nc file cannot run: called subprograms are missing, or the profile has broken arcs or missing cancels of compensation or rotation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
