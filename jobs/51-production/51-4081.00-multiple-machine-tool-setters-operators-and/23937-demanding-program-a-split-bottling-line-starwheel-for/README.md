# Program a split bottling-line starwheel for milling

[All jobs](../../../README.md) › [Production](../../README.md) › [Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 23937

> **O\*NET task:** Write programs for computer numerical control (CNC) machines to cut metal and plastic materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two ready-to-run CNC milling programs for the halves of a plastic starwheel, with an operator setup sheet and a one-page note explaining the decisions. |
|:---|:---|
| Employer (invented) | Palm River Change Parts, Inc., Tampa, FL |
| To hand over | Two .nc CNC programs, a setup sheet and a one-page note (PDF or Word) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **14 minutes**, so 98.1% of a person's time is saved (three judges: 10 minutes, 14 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** James Sandoval, CNC Supervisor  
> **To:** Mill programming  
> **Date:** Monday, August 17, 2026, 7:10 AM  
> **Subject:** Mill 7 programs for the Alafia 15 pocket star, WO 26-1187
>
> I need the Mill 7 programs for PRC-4731 Rev B, the 15 pocket infeed star for Alafia Grove Juice. It's UHMW, split in two halves, and each half gets its own program. They cover Op 20 only. The blanks are already sawn, planed and bored.
>
> Randy Herrera runs them on second shift Wednesday and Thursday. He'll have the lathe going at the same time, so no more than one M00 per half. Nobody from programming will be here when he starts, so he has to be able to load the programs and run from the paperwork.
>
> Send me:
>
> 1. O47311.nc for the -1 half and O47312.nc for the -2 half. Complete programs, every tool, ready to load.
> 2. One setup sheet covering both halves, PDF or Word. Two pages at most.
> 3. A note to me, one page or less, Word or PDF. Tell me what you decided and why, and anything Randy or Crystal Patel in QC needs to know before the first blank goes on. Randy has sent some ideas about this job. I want a straight answer on each of them.
>
> There are 12 blanks and no spares, and the customer's line is down until these are in. The first half off has to be a good one.
>
> What's in the folder:
>
> - PRC-4731 Rev B drawing, PDF and DXF
> - F-231 fixture sheet
> - Traveler for WO 26-1187
> - Mill 7 tool list, with what Tyler has on hand in the crib
> - PS-14, our programming standard. Mill 7's details are at the back.
> - O44181.nc, the program from the 14 pocket star we ran in February, so you can see the format
> - Crystal's inspection report from that February job
> - Randy's email from Friday
> - Shop temperature log for August
>
> If you need a tool that's in the crib, use it and put it on the setup sheet. Tyler will have it loaded by Wednesday noon.
>
> I need all of it by end of day Tuesday.
>
> James

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-231\_Fixture\_Sheet.pdf](inputs/F-231_Fixture_Sheet.pdf) · PDF, 74 KB
- [FW\_PRC-4418\_star\_radial.eml](inputs/FW_PRC-4418_star_radial.eml) · email, 2 KB
- [Mill7\_Tool\_List.xlsx](inputs/Mill7_Tool_List.xlsx) · Excel workbook, 8 KB
- [O44181.nc](inputs/O44181.nc) · machine code (G-code), 12 KB
- [PRC-4731\_RevB.dxf](inputs/PRC-4731_RevB.dxf) · CAD drawing (DXF), 38 KB
- [PRC-4731\_RevB.pdf](inputs/PRC-4731_RevB.pdf) · PDF, 80 KB
- [PS-14\_Mill\_Programming\_Standard.docx](inputs/PS-14_Mill_Programming_Standard.docx) · Word document, 38 KB
- [QC\_PRC-4418\_Feb2026.xlsx](inputs/QC_PRC-4418_Feb2026.xlsx) · Excel workbook, 11 KB
- [Shop\_Temp\_Log\_Aug2026.csv](inputs/Shop_Temp_Log_Aug2026.csv) · CSV table, 10 KB
- [Traveler\_WO\_26-1187.pdf](inputs/Traveler_WO_26-1187.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_James\_PRC-4731.docx](output/Note_to_James_PRC-4731.docx) · Word document, 38 KB
- [O47311.nc](output/O47311.nc) · machine code (G-code), 18 KB
- [O47312.nc](output/O47312.nc) · machine code (G-code), 18 KB
- [Setup\_Sheet\_PRC-4731\_Mill7.pdf](output/Setup_Sheet_PRC-4731_Mill7.pdf) · PDF, 223 KB

Setup\_Sheet\_PRC-4731\_Mill7.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Setup_Sheet_PRC-4731_Mill7.pdf, page 1" width="300"></a>

Note\_to\_James\_PRC-4731.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_James_PRC-4731.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> James,
>
> Both Mill 7 programs, the two-page setup sheet and a one-page note to you are done. I checked the code by computer against the DXF for size, and against F-231 for clamp and holder clearance. It has not been run on the mill, so the setup sheet has prove-out steps for the first star.
>
> **I need your OK on a hold after the first star.** Randy would run one -1 and one -2 Wednesday, then stop. Crystal measures them at 68 F Thursday morning, and the other ten run Thursday night, about 3 hours. That puts two blanks at risk instead of twelve. It's already on the setup sheet, so cross it off if you don't want it.
>
> **What to know first**
> - **The parts are cut big on purpose.** February's parts were right at 79 F on the machine, then shrank .0136 toward center by 68 F. Mill 7's bay averages 88 F on second shift, so February's approach would put these pockets .026 in. The tolerance is ±.008.
> - **Randy should read R 11.9635 on the pocket centers, not 11.937.** The plate has to be 85 to 91 F before he cuts.
> - **The windows are finished before the hub clamp goes on.** The clamp is thicker now, and in February's order the tool holder would hit it. Bolting it on is the only M00.
> - **Run time is about 13 minutes a half with the stop,** by calculation. We quoted 24.
>
> **Randy's ideas**
> - **.013 in the D:** No. It changes the pocket radius and does not move the pocket centers.
> - **Feed down to F12:** No. That is the same thin chip that melted in February. The feed goes up.
>
> **Before Wednesday**
> - **Tyler:** Pull one EM-0500-O1 for T9, and two EM-0375-O1 for T11 and T15. The old T9 comes out.
> - **Crystal:** Check the IR gun against a known temperature. The size correction and the 85 to 91 F limit both depend on it.
> - **You:** The programmer initials line on the setup sheet is blank and needs signing.
>
> Files are in output/:
> - O47311.nc
> - O47312.nc
> - Setup_Sheet_PRC-4731_Mill7.pdf
> - Note_to_James_PRC-4731.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 14 minutes | 1 | 1 |
| Without it | 9 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both programs cut the right shape, allow for heat shrinkage and avoid the clamps. The setup sheet's slips matter only if one cutter is swapped, or are obvious at the machine, and its own checks would catch them.
- **Nothing** (the middle answer). The programs allow for heat shrinkage, avoid the clamps and cut the right shape, and the operator can run from the sheet. The wording slips matter only if one cutter is swapped, or are obvious at the machine.
- **Nothing**. Both programs are complete and correct for heat, clamps and cutters, and the operator can run from the sheet. The slips concern an unlikely tool swap and a half pocket he will plainly see cannot be gaged.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **9 minutes**
  - Reword the swapped-cutter line under the setup sheet's tool table to exclude the chamfer tool, saying D14 stays at .1400 whatever the cutter measures, then reissue the sheet. (5 minutes)
  - Change the section 6 heading on the setup sheet to the 7 full pockets on each half, and say the split pocket is checked by QC with the halves together. (4 minutes)
- **9 minutes** (counts)
  - Reword the tool-swap note under the setup sheet's tool table so it excludes T14, stating D14 stays at .1400 whatever the cutter measures, then reissue the sheet. (5 minutes)
  - Change the setup sheet's section 6 heading to check the 7 full pockets on each half, and say the split pocket is checked by QC with the halves together. (4 minutes)
- **9 minutes**
  - Reword the swapped-cutter line under the setup sheet's tool table so it covers only T9, T11 and T15, and says D14 always stays at .1400. (5 minutes)
  - Change the section 6 heading on the setup sheet to the 7 full pockets on each half, and say the split pocket is checked by QC with the halves together. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The setup sheet says any swapped cutter's measured diameter goes in its D setting. For the chamfer tool, T14, that would leave the edges unbroken. D14 must stay at .1400 whatever the cutter measures. *(reasoning or advice)*
2. The setup sheet tells the operator to check all 8 pockets on each half for center and radius. Each half has only 7 full pockets. The split one cannot be gaged properly until the halves are together, as the note itself says. *(fact or figure)*

Slips that would do no harm:

1. The note claims only one departure from the shop's programming standard. There are others: the program headers name a department instead of a programmer, and the chamfer tool's D value is not its measured diameter. Neither affects the cut. *(fact or figure)*

The verdict: The two programs are sound: they correct for heat shrinkage, cut the right shapes and clear the clamps, and the note answers every question plainly. The setup sheet needs two fixes: the chamfer tool's swap instruction and the pocket check count.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It traces February's error to heat shrinkage, scales both programs correctly, and tells the operator what the larger machine readings should be. | It works out that February's parts shrank as they cooled, scales both programs to suit, and tells the operator what reading to expect. | It traces February's bad parts to heat shrinkage, scales both programs to suit, and works around the thicker clamp that would have hit the holder. |
| What holds it back | Two setup sheet instructions are wrong: the swapped-cutter rule would spoil the chamfer tool's setting, and it calls for eight pocket checks where seven are possible. | The setup sheet's swapped-cutter rule would give the chamfer tool a wrong offset, and it calls for checking eight pockets when seven are whole. | The cutter-swap rule would put the wrong D value on the chamfer tool, and the sheet asks for checks on 8 pockets when only 7 are whole. |
| Why this grade | The programs cut the right shape at the right size, avoid the clamp collision and use one stop. Many programmers would miss one of these traps. The two setup sheet errors are quick to correct and unlikely to spoil parts. | The programs avoid the traps that would scrap irreplaceable blanks: heat shrinkage, clamp collision, mismatched halves and a worn cutter. Randy gets straight answers. Two setup sheet lines need a quick correction, but the cutting itself is sound. | Both programs are complete and corrected for heat, the trap that spoiled the last job. Randy's ideas get straight answers, and a hold protects ten blanks. The two setup-sheet slips need a quick fix but don't affect a normal run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The cutting programs, heat correction and answers to Randy hold up. But Randy works alone from the setup sheet, and two of its instructions are wrong: one blocks the key first-part check, the other could leave edges unbroken.
  - On the setup sheet, tell the operator to remove the two outer clamps and leftover frame before gauging pockets, keeping the part clamped at the hub, and correct the unloading order to match. (7 minutes)
  - On the setup sheet, exempt the edge-breaking tool (T14) from the swapped-cutter rule: its control setting stays at .1400, whatever the cutter measures. (3 minutes)
- **14 minutes** (counts). The programs are sound and correct February's shrinkage problem. But Randy works alone from the setup sheet, and it has him measure pockets still filled with scrap and gives a wrong setting for one replacement cutter.
  - Rewrite the setup sheet's end-of-cycle checks and unloading steps so Randy removes the loose outer frame first, keeps the star half clamped, then gauges the pockets. (10 minutes)
  - Correct the setup sheet's swapped-cutter note so the edge-breaking tool, T14, always keeps its .1400 setting, whatever the replacement cutter measures. (4 minutes)
- **15 minutes**. The cutting programs are sound and correctly allow for heat shrinkage. But the operator works alone from the setup sheet, and two of its instructions are wrong: one cannot be followed, the other could leave edges unbroken.
  - Rewrite the setup sheet's end-of-run checking and unloading steps so the scrap outer frame comes off first, with the star half still clamped, before the pockets are gauged. (10 minutes)
  - Correct the setup sheet's swapped-cutter note so the edge-breaking tool, T14, always keeps its .1400 setting instead of its measured diameter. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The setup sheet has the operator gauge the pockets before unclamping anything, but leftover blank still fills each pocket, so the gage pin cannot go in. It should say to remove the outer frame first, keeping the star half clamped. *(reasoning or advice)*

Slips that would do no harm:

1. The setup sheet says any swapped cutter's measured diameter goes in its D setting. For the edge-breaking tool, T14, that is wrong: its D must stay .1400, and entering .500 would leave the edges unbroken. *(wording)*

The verdict: The two machine programs are sound: sizes are correctly enlarged for shop heat, and the clamping order and tools work. The setup sheet's final pocket check cannot be done as written, because scrap still fills the pockets until a later step.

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
| What it does best | It traces February's bad parts to heat shrinkage, scales both programs to correct it, and reorders cuts so the holder clears the thicker clamp. | It traces February's bad pockets to heat shrinkage, scales both programs to suit, and orders the cuts so the holder clears the thicker clamp. | It traces February's bad parts to heat shrinkage, scales both programs to suit, and reorders the cuts so the tool holder misses the thicker clamp. |
| What holds it back | The end-of-cycle pocket check is written with everything still clamped, but leftover blank fills the pockets, so the gage pin cannot go in. | The setup sheet says to gauge pockets with everything still clamped, but leftover blank fills them, so the operator must work out removing the frame first. | The end-of-cut pocket check cannot be done as written, because leftover blank fills the pockets until the outer frame is removed. |
| Why this grade | Both programs are complete and avoid the traps that would scrap parts: heat, clamp collision, mirrored halves, tight corners. The gauging step is out of order, but the operator would see that at once, with no part lost. | Both programs are complete and solve the real causes of February's rejects. The paperwork is short and usable, and only two blanks are risked first. The gauging-order mistake costs the operator minutes, not parts. | The programs handle the job's real traps: heat shrinkage, clamp collision, tighter corners and two different halves. Randy gets straight answers. The wrong gauging step is a nuisance he would spot at the machine, not a scrapped part. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Heat scale: February pockets came in .0136-.0137 on 11.141 over 11 F. At 88 F that gives 1.00222, R 11.9635 and .026 in. At 85 F and 91 F the centers finish at 11.941 and 11.933. All of these match the work. The second-shift bay average in the temperature log is 88.0 F.
- Parsed both programs against the DXF times 1.00222, with the -2 turned 180 degrees. Rough, finish and chamfer profile paths agree within .00014. The finish and chamfer window paths cover the scaled DXF window outline within .00012. Arc end errors are .00013 or less. The R.500 lead relief is on the clockwise side in both halves.
- Hole positions, counterbore size (G13 I.3207 with D11), drill depth, chamfer width (Z-.1 with D14 .140) and all D values are right.
- Cutter and holder clearance to the toe clamps, center cap, rails and hub clamp, using F-231 sizes and the listed stick-outs: no hits. The February order would hit the new 1.00 clamp, as the note says.
- T7 window clearing: the floor sweep is complete, with no islands or slugs left.
- G-code format, restart blocks, M00 sequence, M83/M84, program names, CRLF plain text and comments, checked against PS-14 and the Mill 7 limits: OK. There is one M00 per half.
- Run time: about 7.4 min of linear and arc motion, plus canned cycles, tool changes and the 2 min stop. About 13 min a half is reasonable.
- Randy's ideas: the D-offset effect (.0065 on pocket radius), the chip loads (.003, .0015, .012) and the .017 oversize from stockroom blanks all check out.
- Setup sheet and note page images: readable, within the page limits, and the half-pocket ends are drawn correctly.
- Walked through the end-of-cycle checks with the blank as it is left after N114. The offcut frame still fills the pockets, so the gage pin cannot go in (see the mistake).

Inspector 2:

- Finish profile and window paths in both programs, compared with the DXF scaled by 1.00222 (the -2 turned 180 degrees): all points within .00014, lead relief on the correct side, half pocket at the correct end
- Thermal correction reworked from the February report: 1.11E-4 per F, which gives 1.00222 at 88 F, centers at 11.9635, 11.941 from an 85 F plate and 11.933 from 91 F. Second shift bay average in the log is 88.0 to 88.2 F. All match the note
- G-code parsed line by line: arc end points close within .0003, every value has a decimal point and no more than four places, no macros, G68 or G51, one M00 with the correct steps before it
- Bolt holes and counterbores: positions within .0001 of scaled print. G13 I.3207 gives .6414 diameter. Drill depth -1.160 stays above the insert tops at -1.300
- Window roughing with T7: full coverage at all three depths, no slug left, .030 left on the walls, nothing cut outside the window
- Holder and clamp clearance against F-231 Rev B: T11 finishes the windows with H off, T9 and T15 clear H, C1, C2, C3 and the rails, and rapids at Z2. clear the 1.375 clamps. February's order would hit the new clamp, as the note says
- Tools checked against the carousel and crib lists: diameters, stick-outs, flute lengths, quantities and D values (.5595, .3748, .1400) are correct
- Chamfer: D14 .140 at Z-.1 gives .030, and up to .035 on a 1.005 blank, as the setup sheet says
- Cycle time: about 7.2 min of moves, plus drilling, counterbores, tool changes and the 2 min stop. The 13 minute figure is reasonable
- Setup sheet target readings recalculated (3.508, .641, 5.011, 8.619, 11.9635, 1.784, 12.227): all correct
- Note and message: every idea from Randy is answered, and the chip load and D offset arithmetic is correct. Note is one page, setup sheet is two pages, and all images are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the two .nc files in any text editor. Coordinates follow X and Y; I and J are the distance from the arc start to its center. PS-14 requires part-edge programming with G41, so finish-pass coordinates should be the part edge and can be compared directly with the tables below. Divide the worker's numbers by their own scale factor first if it is not 1.0022. If arcs use R instead of I and J, compare end points only. The path may be split differently or start elsewhere on the window; that is fine if the points lie on the same shape.
   - The work **agrees**
2. SCALE FACTOR. The February inspection report has two sheets. On the machine at 79 F everything read nominal. At 68 F it was small in proportion to radius: -.0042 at R 3.5, -.006 at 5.0, -.010 at 8.0, -.0135 at 11.141 and -.0142 at 11.4. That is about .00121 per inch over 11 F, or .00011 per inch per degree F, which is the well-known expansion figure for UHMW-PE (published values about .0001 to .00011 near room temperature). The August log shows the mill bay averaging 88.3 F on weekday second shift (range 87.3 to 89.4) and 86.5 F over all hours; the blanks have been racked there since 8/13. So the rise is 18 to 20 F and the factor is 1.0020 to 1.0022. Pocket center radius 11.937 x 1.0022 = 11.963, which is .026 over. Doing nothing leaves the pockets about .026 small at 68 F against a tolerance of +/-.008. Copying February's .0134 leaves them about .013 small, still out. Sensitivity is 11.937 x .00011 = .0013 per degree F, so +/-.008 allows about +/-6 F. Pocket radius goes 1.780 to 1.784. Z depths need no change (about .002). Control scaling (G51), rotation (G68) and macros are not installed, so the factor has to be in the numbers. Any factor from 1.0018 to 1.0026 keeps the part in tolerance with margin. Cutter D values are not scaled.
   - The work **agrees**
3. WHY NOT D. A D change moves every wall the same amount square to the wall. It would make pockets the wrong size and would not move pocket centers or drilled holes.
   - The work **agrees**
4. SEQUENCE THAT WORKS. C1, C2 and C3 on. Spot and drill the four .406 holes, counterbore .640 x .400 deep, clear the windows to chips (T7 .750 three-flute or an O-flute), finish windows with the .375 O-flute. M00: fit hub clamp H with C1, C2 and C3 left on. Then rough and finish the profile with a sharp .500 O-flute, and chamfer. The .375 O-flute may have any T number in an empty pocket. Replacing the welded-up T9 (.4985) with the new crib .500 (.4995) is good practice but not required; whichever is used, D must match it. A reference version of this sequence ran about 9 minutes of feed and rapid time, so about 14 to 16 minutes with tool changes and the 2 minute clamp.
   - The work **agrees**
5. BOLT HOLES at factor 1.0022, both halves: (3.2407, 1.3423), (1.3423, 3.2407), (-1.3423, 3.2407), (-3.2407, 1.3423). At drawing size: (3.2336, 1.3394), (1.3394, 3.2336), (-1.3394, 3.2336), (-3.2336, 1.3394).
   - The work **agrees**
6. -1 FINISH PROFILE at 1.0022, clockwise, part edge: start (-12.2268, 0.0000) > G02 OD (-12.2174, 0.4800) > G02 TIP CCW (-11.9344, 0.7186) > G03 PKT 168 (-10.9921, 4.1239) > G02 TIP CW (-11.2539, 4.7796) > G02 OD (-10.9659, 5.4078) > G02 TIP CCW (-10.6103, 5.5106) > G03 PKT 144 (-8.3644, 8.2383) > G02 TIP CW (-8.3370, 8.9437) > G02 OD (-7.8183, 9.4005) > G02 TIP CCW (-7.4516, 9.3498) > G03 PKT 120 (-4.2905, 10.9282) > G02 TIP CW (-3.9785, 11.5615) > G02 OD (-3.3188, 11.7678) > G02 TIP CCW (-3.0045, 11.5723) > G03 PKT 96 (0.5254, 11.7285) > G02 TIP CW (1.0680, 12.1801) > G02 OD (1.7545, 12.1003) > G02 TIP CCW (1.9622, 11.7939) > G03 PKT 72 (5.2503, 10.5008) > G02 TIP CW (5.9297, 10.6927) > G02 OD (6.5244, 10.3406) > G02 TIP CCW (6.5895, 9.9762) > G03 PKT 48 (9.0675, 7.4575) > G02 TIP CW (9.7662, 7.3564) > G02 OD (10.1663, 6.7929) > G02 TIP CCW (10.0775, 6.4335) > G03 PKT 24 (11.3168, 3.1246) > G02 TIP CW (11.9140, 2.7482) > G02 OD (12.0502, 2.0706) > G02 TIP CCW (11.8230, 1.7784) > G03 PKT 0 (10.1793, 0.0000)
   - The work **agrees**
7. -2 FINISH PROFILE at 1.0022, clockwise, part edge: start (-10.1793, 0.0000) > G03 PKT 180 (-11.6093, 1.7484) > G02 TIP CW (-12.0018, 2.3353) > G02 OD (-11.8506, 3.0097) > G02 TIP CCW (-11.5242, 3.1842) > G03 PKT 156 (-9.8945, 6.3192) > G02 TIP CW (-10.0143, 7.0149) > G02 OD (-9.6019, 7.5696) > G02 TIP CCW (-9.2327, 7.5962) > G03 PKT 132 (-6.4688, 9.7973) > G02 TIP CW (-6.2953, 10.4817) > G02 OD (-5.6930, 10.8206) > G02 TIP CCW (-5.3449, 10.6948) > G03 PKT 108 (-1.9246, 11.5814) > G02 TIP CW (-1.4877, 12.1360) > G02 OD (-0.7997, 12.2007) > G02 TIP CCW (-0.5328, 11.9441) > G03 PKT 84 (2.9524, 11.3629) > G02 TIP CW (3.5770, 11.6919) > G02 OD (4.2319, 11.4711) > G02 TIP CCW (4.3714, 11.1282) > G03 PKT 60 (7.3189, 9.1797) > G02 TIP CW (8.0233, 9.2262) > G02 OD (8.5318, 8.7581) > G02 TIP CCW (8.5197, 8.3881) > G03 PKT 36 (10.4198, 5.4093) > G02 TIP CW (11.0823, 5.1652) > G02 OD (11.3564, 4.5307) > G02 TIP CCW (11.1949, 4.1977) > G03 PKT 12 (11.7191, 0.7035) > G02 TIP CW (12.2250, 0.2110) > G02 OD (12.2268, 0.0000)
   - The work **agrees**
8. -1 PROFILE at drawing size: start (-12.2000, 0.0000) > G02 OD (-12.1906, 0.4790) > G02 TIP CCW (-11.9082, 0.7170) > G03 PKT 168 (-10.9680, 4.1149) > G02 TIP CW (-11.2292, 4.7691) > G02 OD (-10.9418, 5.3959) > G02 TIP CCW (-10.5870, 5.4985) > G03 PKT 144 (-8.3460, 8.2202) > G02 TIP CW (-8.3187, 8.9241) > G02 OD (-7.8011, 9.3799) > G02 TIP CCW (-7.4353, 9.3293) > G03 PKT 120 (-4.2810, 10.9042) > G02 TIP CW (-3.9697, 11.5361) > G02 OD (-3.3116, 11.7420) > G02 TIP CCW (-2.9979, 11.5469) > G03 PKT 96 (0.5242, 11.7027) > G02 TIP CW (1.0656, 12.1534) > G02 OD (1.7506, 12.0737) > G02 TIP CCW (1.9578, 11.7680) > G03 PKT 72 (5.2388, 10.4778) > G02 TIP CW (5.9167, 10.6692) > G02 OD (6.5101, 10.3179) > G02 TIP CCW (6.5751, 9.9543) > G03 PKT 48 (9.0476, 7.4411) > G02 TIP CW (9.7448, 7.3403) > G02 OD (10.1439, 6.7779) > G02 TIP CCW (10.0554, 6.4194) > G03 PKT 24 (11.2919, 3.1178) > G02 TIP CW (11.8878, 2.7421) > G02 OD (12.0238, 2.0661) > G02 TIP CCW (11.7971, 1.7745) > G03 PKT 0 (10.1570, 0.0000)
   - The work **agrees**
9. -2 PROFILE at drawing size: start (-10.1570, 0.0000) > G03 PKT 180 (-11.5838, 1.7446) > G02 TIP CW (-11.9754, 2.3302) > G02 OD (-11.8246, 3.0031) > G02 TIP CCW (-11.4989, 3.1772) > G03 PKT 156 (-9.8727, 6.3053) > G02 TIP CW (-9.9923, 6.9995) > G02 OD (-9.5809, 7.5530) > G02 TIP CCW (-9.2125, 7.5796) > G03 PKT 132 (-6.4546, 9.7758) > G02 TIP CW (-6.2815, 10.4586) > G02 OD (-5.6805, 10.7969) > G02 TIP CCW (-5.3331, 10.6713) > G03 PKT 108 (-1.9204, 11.5560) > G02 TIP CW (-1.4845, 12.1093) > G02 OD (-0.7979, 12.1739) > G02 TIP CCW (-0.5316, 11.9179) > G03 PKT 84 (2.9459, 11.3380) > G02 TIP CW (3.5692, 11.6662) > G02 OD (4.2226, 11.4459) > G02 TIP CCW (4.3618, 11.1038) > G03 PKT 60 (7.3028, 9.1596) > G02 TIP CW (8.0057, 9.2059) > G02 OD (8.5131, 8.7389) > G02 TIP CCW (8.5010, 8.3697) > G03 PKT 36 (10.3970, 5.3974) > G02 TIP CW (11.0579, 5.1538) > G02 OD (11.3315, 4.5208) > G02 TIP CCW (11.1703, 4.1885) > G03 PKT 12 (11.6934, 0.7019) > G02 TIP CW (12.1982, 0.2106) > G02 OD (12.2000, 0.0000)
   - The work **agrees**
10. In these lists PKT is the pocket arc (R 1.780 x factor), TIP CW the R.500 relief, TIP CCW the R.250 tip, OD the R 12.200 arc.
   - The work **agrees**
11. 90 DEGREE WINDOW at 1.0022, counter-clockwise: start (0.0000, 8.6189) > G03 OUTER (-2.9880, 8.0844) > G03 CNR (-3.1334, 7.7555) > G01 SIDE (-1.9688, 4.8729) > G03 CNR (-1.6538, 4.7302) > G02 INNER (1.6538, 4.7302) > G03 CNR (1.9688, 4.8729) > G01 SIDE (3.1334, 7.7555) > G03 CNR (2.9880, 8.0844) > G03 OUTER (0.0000, 8.6189). The other windows are this one turned to 30 and 150 degrees, the same in both halves.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Subprograms (M97/M98) are fine if the points work out. Slightly different tools, feeds, depths per pass and stock allowances are fine inside the ranges given. Leaving the windows for after the clamp is acceptable only with a tool whose holder stays above Z+1.000 and which still makes the R .250 corner at full depth; no such tool is on the list, since the long .500 is chipped and on hold. Cooling the blanks in the 68 F lab is a reasonable back-up but they warm up at the machine and only the stockroom and lab are cool, so it earns half at most on the scale criterion.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Heat. The QC workbook (79 F on the machine, 68 F on the CMM), drawing note 1, and the August temperature log together show the plastic must be cut about .22 percent large. Randy's email blames cutter compensation. A professional sees that the error grows with radius, works out the factor for August rather than reusing February's, and puts it in the coordinates because PS-14 Appendix A shows scaling is not installed.
- Two different halves. February's star had 14 pockets and one program ran both halves. With 15 pockets the halves differ, and the R.500 lead relief means -2 is not a mirror of -1 either. A professional turns the -2 half 180 degrees into the fixture and keeps relief on the clockwise side. Mirroring also reverses climb cutting.
- Holder against hub clamp. The February program finishes windows after the clamp goes on. Fixture F-231 Rev B doubled the clamp to 1.00 high. Put with the stick-outs in the tool list, the holder now hits it. A professional finishes the windows first.
- One stop, two needs. The brief allows one M00, but both removing window slugs and fitting the hub clamp would each want one. A professional clears the windows to chips so the one stop is kept for the clamp.
- Window corner radius. Drawing Rev B changed corners from R.375 to R.250. The .500 cutter used in February now equals the corner. The crib has a .375 O-flute with just enough flute length; the other .375 tools are too short.
- Melting chips. Randy wants F12. The February feed was only .003 per tooth, so the tool rubbed, and it got worse at half feed. A professional raises the chip load and says so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 15 | Profile, window and hole coordinates in both programs are enlarged for the hot blank. | All X, Y, I, J and R values that describe the part are multiplied by one factor between 1.0018 and 1.0026 (best value 1.0022 = 1 + 0.00011 x 20 F). Quick check: at 1.0022 the -1 profile starts at X-12.2268 (not X-12.2000), the pocket center circle is R 11.963 (not 11.937), and the first bolt hole is X3.2407 Y1.3423 (not X3.2336 Y1.3394). Both programs must do this, in the coordinates themselves. |
| c2 | 7 | The note rejects putting .013 in the D offset and gives the true cause with evidence. | Says no to the .013 and explains that the February plate was cut at 79 F, measured at 68 F and shrank. Cites evidence from the report that rules out the cutter: the error grows with distance from center (about -.004 at R 3.5, -.006 at 5.0, -.010 at 8.0, -.0135 at 11.141, about .0012 per inch), or the drilled bolt holes moved too, or pocket size stayed nearly right. States or implies that a D change alters pocket size and not pocket position. |
| c3 | 7 | Setup sheet or note says what a hot part should measure and what blank temperature is allowed. | Both of these. (1) Pocket centers checked on the machine should read about .026 OVER the drawing, near R 11.963, and Randy must not correct it; final acceptance is at 68 F after soaking. (2) A blank temperature to check before cutting with a usable window around the planned temperature. With +/-.008 and about .0013 in per degree F at the pockets, the limit is about +/-6 F, so any window of +/-3 to +/-6 F around 86 to 89 F is good, with what to do outside it. |
| c4 | 8 | The -1 program cuts the right profile: pocket angles, radii, and relief on the correct side. | In the fixture the -1 pockets are at 0 (half pocket at the right end), 24, 48, 72, 96, 120, 144 and 168 degrees. Every pocket has the R.500 tip on its clockwise side and R.250 on its counter-clockwise side, tangent to the pocket and OD. End points match the -1 table in the answers within .001 after allowing for the worker's own scale factor. |
| c5 | 11 | The -2 program is the true second half, not a copy or mirror image of -1. | In the fixture the -2 pockets are at 12, 36, 60, 84, 108, 132, 156 and 180 degrees (half pocket at the LEFT end), still with R.500 on the clockwise side. Quick check at factor 1.0022: the profile starts at (-10.1793, 0), the first pocket ends at about (-11.609, 1.748), and the profile ends at (12.2268, 0). It is still climb cut, using G41 with the spindle forward. |
| c6 | 10 | Windows are cut to full depth before the hub clamp goes on. | In both programs, all full-depth window cutting that comes within about 1.3 inch of the hub clamp (the R 5.000 side) is done before the M00 where the hub clamp is fitted. Reason, stated or not: at Z-1.03 a .375 tool with 1.50 stick-out puts the holder at about Z+.47, and a .500 tool with 1.75 puts it at about Z+.72. The clamp top is Z+1.000 and the holder reaches in to about R 4.2, under the clamp's R 4.75. Chamfering windows after the clamp with T14 is fine (holder about Z+1.9). |
| c7 | 7 | Window waste cannot come loose against a spinning cutter, with only one M00 in each program. | One M00 per program and the windows are reduced fully to chips (area clearing over the whole opening), or the center piece is positively held until the cutter is clear. No large free slug is left when the cutter goes through. |
| c8 | 5 | Tool and holder clear every clamp and rail, including on rapid moves. | Rapid moves over the hub after the M00 are above Z+1.000 with real clearance (Z1.1 or higher; Z1.5 to 2.0 is typical). Moves over the center cap are above Z+.880 and over toe clamps above Z+1.375. The cutter starts and ends below the split edge only at \|X\| greater than about 9.3, clear of the rails. Corner clamps C1 and C2 and cap C3 stay on throughout, so the outer scrap frame is held while the profile is cut. |
| c9 | 6 | Window corners are finished with a cutter smaller than .500 that reaches through the plate. | Finishes the R .250 window corners with the crib .375 single-flute O-flute (EM-0375-O1, 1.125 flute length), loaded in an empty pocket (T11 or T15) and listed on the setup sheet. Its radius is smaller than the corner, so it rolls through the arc. |
| c10 | 8 | Speeds and feeds make a real chip in UHMW, and the F12 suggestion is turned down. | The .500 and .375 single-flute tools run at a chip load of about .006 to .020 inch per tooth (feed divided by rpm, divided by flutes). For example S6000 to S8000 with F50 to F130. Sharp uncoated tools are used, not the AlTiN-coated ones. The note tells Randy that slowing the feed makes the melting worse, because .003 per tooth at S8100 F24 already rubbed and heated and F12 halves it. The cure is more feed or less rpm, with air. |
| c11 | 5 | Pocket profile is roughed, then finished in one unbroken climb pass from split edge to split edge. | Leaves about .010 to .040 for finish. The finish pass runs clockwise round the outside under G41 at full depth, with no stop, lift or lead-in on any pocket wall. Compensation is switched on and off on straight moves longer than the cutter radius, outside the part beyond the split edge. |
| c12 | 4 | The chamfer tool's depth and D offset together give a .030 edge break. | For the sharp 90 degree T14, D equals 2 x (depth - .030), within .010 on the break. Examples: Z-.100 with D .140, or Z-.150 with D .240. The setup sheet gives that D, and covers both the pocket profile and the windows. |
| c13 | 3 | Through features go fully through without hitting steel or over-cutting the spoilboard. | The .406 drill is programmed between Z-1.13 and Z-1.27, because its 118 degree point is .122 long and the relief and insert allow it. Milled through cuts end between Z-1.01 and Z-1.06. |
| c14 | 4 | Randy could load and run both halves from the setup sheet alone. | Gives G54 and Z0, split edge to the rails with the counterbore side up, and every tool with T, H, D value and stick-out, matching the programs and including crib tools to load. Says exactly what to do at the M00 and which clamps stay. Gives a cycle time consistent with the programmed feeds and under 24 minutes a half (roughly 11 to 20). |

Fatal mistakes:

- Either program is missing, is only an outline or sample, or has no finish profile covering all of its pockets.
- O47312 cuts the same profile as O47311, so the two halves cannot make a 15 pocket star.
- The programs use G51, G68 or macro variables, which Mill 7 does not have, so the control stops with an alarm.
- A programmed move drives a cutter at depth, or a rapid move, plainly into a clamp, rail or finished part.
- The pocket profile is cut free with no hub clamp on, so the half is held by the center cap alone.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
