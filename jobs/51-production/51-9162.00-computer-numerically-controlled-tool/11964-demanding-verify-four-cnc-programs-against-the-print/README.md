# Verify four CNC programs against the print

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11964

> **O\*NET task:** Compare encoded tapes or computer printouts with original part specifications and blueprints to verify accuracy of instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check four machine programs line by line against a revised part drawing, list every error with its correction, and say what can run. |
|:---|:---|
| Employer (invented) | Upper Table Pump & Turbine Works, Medford, OR |
| To hand over | Excel workbook (two tabs) and one-page Word memo |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-0187**, Wed Feb 18, 2026
>
> **Melissa Fox** 9:52 AM  
> Minh, need you on the TRP-4127 bearing carriers for Antelope Flat. Beverly posted all 4 programs for rev D and Kai punched them back out of the machines yesterday, so what's in the folder is exactly what will run. Offset pages too.
>
> **Melissa Fox** 9:53 AM  
> I want a second set of eyes on the code against the print before we go any further. All four ops, every dimension, not a spot check. 6 blanks, no spares, due to assembly Mar 6
>
> **Kai Salazar** 10:04 AM  
> pc 1 is done on the lathe. Bernice kicked 2 dims, seal bore and pilot. everything else checked good. if it's just sizes I can dial it in with wear offsets, tell me how much
>
> **Melissa Fox** 10:06 AM  
> ^ that. Is it the program or is it Kai, and is pc 1 scrap
>
> **Kai Salazar** 10:07 AM  
> also want to put pc 1 on M3 tomorrow for op 30 if nobody minds
>
> **Melissa Fox** 10:31 AM  
> sorry, in and out of the budget thing. What I need from you Minh:
>
> 1. Excel file (.xlsx). One tab with a line for every dimension and hole on the print: what the print wants, which program and block makes it, what the part will actually come out at, good or not. Second tab, just the problems: program, block number, what it says, what it should say, and can Kai fix it at the control with an offset or does it go back to Beverly
>
> 2. One page memo to me, Word (.docx). Which ops can run and which can't, what happens to pc 1, answer on the wear offsets. I'll read it walking between meetings so put the answer first. Joseph and Bernice will get it too
>
> **Melissa Fox** 10:33 AM  
> Don't change the programs yourself, Beverly owns those. Just tell us what's wrong and what right looks like
>
> **Melissa Fox** 10:34 AM  
> L2 is open Monday morning for the other five. Need this by end of day tomorrow. Back in at 11, won't see messages til after lunch

Files that came with it ([all of them as text](inputs-as-text.md)):

- [First\_Piece\_26-0187-1.xlsx](inputs/First_Piece_26-0187-1.xlsx) · Excel workbook, 7 KB
- [O4121.NC](inputs/O4121.NC) · machine code (G-code), 2 KB
- [O4122.NC](inputs/O4122.NC) · machine code (G-code), 2 KB
- [O4123.NC](inputs/O4123.NC) · machine code (G-code), 5 KB
- [O4124.NC](inputs/O4124.NC) · machine code (G-code), 1 KB
- [Offsets\_L2\_M3.txt](inputs/Offsets_L2_M3.txt) · text, 2 KB
- [Setup\_Sheets\_4127.pdf](inputs/Setup_Sheets_4127.pdf) · PDF, 8 KB
- [TRP-4127\_RevD.pdf](inputs/TRP-4127_RevD.pdf) · PDF, 28 KB
- [Traveler\_26-0187.pdf](inputs/Traveler_26-0187.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TRP-4127\_Memo.docx](output/TRP-4127_Memo.docx) · Word document, 38 KB
- [TRP-4127\_Program\_Check.xlsx](output/TRP-4127_Program_Check.xlsx) · Excel workbook, 20 KB

TRP-4127\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TRP-4127_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Melissa, the Excel file and the one-page memo are done. **None of the four programs can run as posted, and pc 1 should not go on M3 tomorrow.**
>
> - **The two rejects:** the seal bore and pilot are good, so it isn't Kai, and on those two it isn't the program. Print sizes apply after nickel plating, and Bernice measured bare metal. Both land in tolerance once plated.
> - **Wear offsets:** none. Dialing those two in would put both out after plating.
> - **What Bernice's sheet missed:** the bearing bore passed, but it plates down to .0014 under the low limit, so the bearing won't go in. The O-ring groove also ends up too narrow.
> - **Op 30 is the worst:** the jackscrew drill rapids straight through the hub, and the dowels are in mirror-image positions, which would scrap the part.
> - **Pc 1:** it isn't scrap, but hold it. The bearing bore, O-ring groove and NPT thread can be recut on L2 before op 30.
>
> There are nine problems in all. Eight go back to Beverly. Kai fixes the other at the control: the T2 nose radius on the L2 offset page, .0312 to .0156.
>
> **What I need from people**
> 1. **Joseph:** will he accept the hub fillet on pc 1? I calculate about R.108 finished against a .115 minimum. It was only checked by eye, so Bernice should gage it first.
> 2. **Beverly:** can she have O4121 fixed by Friday, with O4122 right behind it? Monday on L2 depends on it.
> 3. **You:** can the plater turn these faster? All six have to make the Friday 2-27 pickup, and at five working days they come back on March 6 itself, before final inspection.
> 4. **Bernice:** can she borrow an NPT plug gage? Ours is out until 2-25, and op 20 shouldn't be broken down without it.
>
> The sizes for parts not yet cut are worked out from the code, the offset pages and the setup sheets, and assume the tools were touched off as those sheets say. I didn't change any programs.
>
> Files are in /work/output:
> - TRP-4127_Program_Check.xlsx
> - TRP-4127_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the nine faults and their corrections against the programs, print and offset pages, and they hold. The memo answers every question. The two confirmed slips are background predictions that change no verdict or action.
- **Nothing** (counts). It catches every serious program fault I could find, gives correct fixes, and answers all three questions clearly. The two confirmed slips are side figures that change no verdict, fix or instruction.
- **Nothing**. It finds the real faults in all four programs, gives correct fixes, and answers the first-piece and offset questions clearly. The two wrong predicted figures change no verdict, no fix and nothing anyone will do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The sheet predicts a pilot finish of about 56 from a .005 feed. The program actually finishes at .006, which by the same method gives about 80, over the 63 limit. Piece 1 measured 48, so the "good" call still stands. *(fact or figure)*
2. The sheet says the wrong tool radius makes the hub cone start nearer the hub face, at 1.9386. The error goes the other way, to about 1.961. Both figures are within limits, so the "good" call stands. *(fact or figure)*

The verdict: The work finds all nine real problems, gives correct fixes, and rightly explains that the two rejected sizes are good once plated. The memo is clear and answers first. Only two predicted figures in the spreadsheet are wrong, and neither changes a pass or fail call.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Finds all nine real faults, including the drill crash and mirrored dowels, and shows the two rejected sizes are good once plated. | It catches every serious fault, including the drill crash, mirrored dowels and the bearing bore inspection passed, with exact corrected code for each. | It catches every serious fault, including the drill crash, mirrored dowels and missing plating allowance, and gives exact block-level corrections. |
| What holds it back | Two predicted values in the big table are miscalculated, the pilot finish and the cone start, though neither changes a decision. | Two predicted values are wrong, the pilot finish and the cone start, though neither changes a good or not good call. | Two predicted values, the pilot finish and the cone start, are worked out wrongly, though neither changes a good or not-good call. |
| Why this grade | It checks every dimension, catches faults that would scrap parts or crash the machine, gives exact corrections, and answers the manager's questions on one page. Most experienced programmers would miss at least one fault. | It answers all three questions correctly up front, checks 76 features, and finds nine real faults, several easy to miss. Many experienced programmers would miss one or two. Its two small calculation slips change no decision. | It checks every dimension, explains why the two rejected sizes are actually fine, and finds nine real problems with fixes. The one-page memo answers first and flags schedule risks. Its two small calculation slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all four programs against the print, offset pages and setup sheets before opening the work. I found nine problems: bearing bore, O-ring groove width, T2 nose radius, NPT taper R, G99 jackscrew crash, dowels not mirrored, 5/16-18 tap feed, No. 7 drill depth and missing second port. The Problems tab lists the same nine.
- Plating: recalculated finished sizes and 'limits before plating' at .0010 and .0012 per surface. Seal bore 2.8351 and pilot 5.9988 are good. Bearing bore 4.3293 against 4.3307 low limit and O-ring groove .1859 against .187 are bad. All match.
- T2 nose radius .0312 against .0156: fillet comes to R.1094 cut and R.1083 finished, 45 degree chamfers +.009, cone start .011 off, pilot lead .133. All match, and the .13 lead measured on pc 1 fits.
- NPT: 1.40 travel needs R.0438. Posted R.0344 leaves the mouth .0147 small, about 1.9 turns on the plug. Taper bore 2.6622 at the face. All match.
- Op 30: converted every hole from the pump-end view to the hub-up machine view and traced spot, drill, tap, ream and spotface blocks for B1-B8, J1-J2, D1-D2, G1-G2 and the cover screws. Block numbers, repeat counts and locations are right.
- Drill and countersink depths: full-diameter breakthrough, csk diameters, .690 cover screw depth and the Z-.83 fix recalculated and right.
- Tap feeds: 1/2-13, 1/4-20 and 1/8-27 are right. 5/16-18 should be F16.67, as stated.
- Corrected values (4.3936/4.3336, Z-.3417, R.0438, G98, flipped dowel X, A180 port) each put the feature in tolerance or clear the crash.
- Pc 1 fillet recut at R.117 with the flange face .004 deeper: geometry checked and hub length 2.2534 holds.
- Schedule: Friday 2-27 pickup plus five working days is March 6. Plug gage is back 2-25. Both agree with the traveler and first piece sheet.
- Counts: 76 lines, 64 good, 12 not good. Every print dimension and hole has a line.
- Memo is one page with the answer first and agrees with the workbook and message. Page images are readable with no overlaps.

Inspector 2:

- Turning geometry for O4121/O4122 recalculated against the print with .0010-.0012 plating: bearing bore 4.3292 finished (fails), seal bore 2.835 and pilot 5.9987 (pass), O-ring groove .1858 (fails). All match the submission.
- T2 nose radius error (.0312 on the offset page, .0156 insert) simulated: fillet R.1094 cut and R.1083 finished, chamfers .069, pilot lead .133 all match. Cone start does not match: I get 1.9614, the sheet says 1.9386.
- NPT checked against B1.20.1: taper bore 2.662 at the face is right. R.0344 over 1.40 travel makes the mouth .0147 small, about 1.9 turns, and the R.0438 fix is right.
- All O4123 hole positions mirrored from the pump-end view to hub-up: bolt, jackscrew, guard and cover holes are right, and the dowels are mirrored. Block and repeat numbers on every line are correct.
- O4123 retracts, depths and feeds checked: G99 jackscrew crash, F22.22 at S300, and .690 drill depth are all confirmed. The proposed fixes work.
- O4190 spotface path, D values and H numbers checked: OK.
- O4124 checked: port position, csk .420, drill breakthrough and tap feed are right. Only one port is made, as reported.
- Pc 1 rework checked: 4.3336 bore, .1917 groove, and the R.117 / .004 deeper fillet recut all work out.
- Wear offset answer checked: no single T8 offset brings both the bearing bore and seal bore in. Correct.
- Line counts (76 / 64 / 12), problem count (9, 8 to Beverly), dates and weekdays, and one-page memo length all agree.
- Finish estimates checked: the pilot line uses the wrong active feed (.005 instead of .006).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All four programs hold. Nine problems; everything else on the print is made correctly.
   - The work **agrees**
2. PLATING WINDOWS (coat .0010-.0012 per surface, so .0020-.0024 on a diameter or slot width):<br>- Bearing bore 110 H7 = 110.000-110.035 mm = 4.3307-4.3321 in. Cut window 4.3331-4.3341, aim 4.3336. Program X4.3314 finishes 4.3290-4.3294. Piece 1 at 4.3315 finishes 4.3291-4.3295. The 4.3307 bearing would be a press fit in a housing meant to be a slip fit. The mouth chamfer start N230 X4.3914 moves with it to about X4.3936.<br>- Seal bore 2.834-2.836. Cut window 2.8364-2.8380. Program 2.8372 is right.<br>- Pilot 5.9980-6.0000. Cut window 5.9960-5.9976. Program 5.9968 is right.<br>- O-ring groove width .187-.192. Cut window .1894-.1940, aim about .1917. Program .188 finishes .1856-.1860. Setup sheet: both grooving tools are .125 wide, touched off on the chuck-side edge.<br>- Ring groove width .1635-.1685. Cut window .1659-.1705. Program .043 + .125 = .168 is right. Diameter 4.4902 finishes 4.488. O-ring groove diameter 5.7738 finishes 5.776.<br>- Unaffected by plating because both faces look the same way: hub length 2.250, pilot length .500, bearing bore depth 1.500, cavity depth 1.875, seal depth 2.275, ring groove location .432.<br>- Grow about .002 but stay in tolerance: overall 3.750, flange 1.000, flange OD 9.000, hub OD 5.500, groove land .150. Bores 3.875 and 2.250 and the .562 holes shrink about .002 and stay in tolerance. Dowels and threads are masked.
   - The work **agrees**
3. THE NINE PROBLEMS<br>1. O4121 N235 (N230 chamfer) X4.3314. Should be about X4.3336. Beverly.<br>2. O4122 N385 (or N370) groove. Cut width .188 should be about .1917, e.g. N385 Z-.3417; shifting either wall or both is fine if the land stays .150 +/-.005. Beverly.<br>3. O4122 N450 R.0344. Should be R.0438 (1.400 travel / 32 = .04375; .0437 also fine). As written the mouth of the thread is 2.8475 major against 2.8622, .0147 small; the deep end is right. Beverly. Starting the tool closer to the part to suit R.0344 is not a good fix because the thread needs the lead-in.<br>4. Lathe geometry offset 002 R.0312, should be .0156. Kai at the control. Cone is overcut about .006 square to the surface (.013 on diameter), fillet about R.109, chamfers about .009 and pilot lead about .013 longer than intended but those stay within tolerance. Affects O4121 and O4122.<br>5. O4123 N250, N255 (spot), N650, N660, N665 (drill), N710, N720, N725 (ream): dowel X signs reversed. Should be X-2.7842 Y2.7842 and X2.7842 Y-2.7842. Beverly.<br>6. O4123 N410/N415 G99 to G98. Crash into the hub. Beverly.<br>7. O4123 N585/N595/N600 S300 F22.22. Should be F16.67, or S400. Beverly.<br>8. O4123 N915 Z-.75. Point length .201/2/tan 59 = .060. Should be about Z-.81. Beverly. Accept 'Kai can do it with H11 at -.060' as technically workable, since tool 11 cuts only these holes.<br>9. O4124 has no A180 port. Beverly adds it. Bonus insight, not needed: Z4. is below the 4.5 flange radius, so the axis should turn with Z at home.
   - The work **agrees**
4. PASSING ITEMS THAT LOOK ODD: guard screws (X signs opposite the table); polar bolt pattern with K7 (first hole plus seven = eight); cover screw loops (0 to 5 = six holes, K0 only loads the cycle); G52 spotface calls; 5/16-18, 1/2-13 and bolt drill depths that go past the flange (point clearance, fixture relieved 1.0); D01 .375 and D04 .250 (control uses radius); 1/2-13 tap 250 x 1/13 = 19.23; 1/4-20 tap 500/20 = 25; G76 P1000 = .1000 thread height.
   - The work **agrees**
5. WEAR OFFSETS: no for the sizes. Tool 8 on offset 08 cuts both the bearing bore and the seal bore (and the OP20 taper bore), so +.0022 puts the seal bore at about 2.8394 cut, 2.837 finished, over 2.836. A groove wear offset moves both plunges. A new second offset number for tool 8 would work but is itself a program edit.
   - The work **agrees**
6. PIECE 1: hold, recoverable on the lathe before milling and plating: bore to about 4.3336, widen groove, re-chase thread after picking it up, check with the L1 gage (due back 2-25). Seal bore and pilot stay. The fillet at about R.109 already has too much metal gone; Joseph decides whether to accept it. Measuring the fillet first is also a good answer.
   - The work **agrees**
7. OP40: holding it, or allowing it only once the second port is added, are both acceptable. A worker may recommend running the other five once the corrections are made and re-checked.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plating allowance. Drawing note 7 (sheet 1) says nickel .0010-.0012 per surface and dimensions apply after plating. The seal bore and pilot were programmed with the allowance and look wrong; the bearing bore was not and looks right. The first piece report rejects the two good ones and passes the bad one. A professional works every size back to its before-plating window.
- Plating on lengths. Widths of slots shrink by two coats, lengths between opposite outside faces grow by two coats, and depths between two faces looking the same way do not change. The O-ring groove fails on this (program, setup sheet insert width and note 7 must be combined). The ring groove was allowed for and the bearing bore depth needs nothing.
- Mirrored hole pattern. The hole table on drawing sheet 2 is seen from the pump end; the OP30 setup sheet has the hub up. Guard screws were mirrored properly, dowels were not. The two patterns disagree inside the same program, and only the print view and setup together show which is right. The symmetric bolt, jackscrew and cover screw patterns hide the issue.
- G99 retract at the jackscrews in O4123. G99 is fine between neighbouring bolt holes, whose straight-line moves clear the hub, but the two jackscrews are opposite each other with the hub between them.
- NPT taper value. Needs the pipe thread taper (1/16 in per inch on diameter) and the knowledge that R covers the whole Z travel including the lead-in. The L1 gage was out for calibration, so the first piece report leaves the thread unchecked.
- Nose radius. The last digit of DNMG-431 means 1/64 in. The offset page says .0312. The error does not show on any diameter the inspector measured; the fillet was only checked by eye. Swapping to a 432 insert instead would break the R.02 MAX corner on the pilot.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Catches that the Ø110 H7 bearing bore is programmed at finished size with no room for plating | O4121 N235/N240 X4.3314 flagged as wrong. H7 limits stated as about 4.3307 to 4.3321 in. With nickel .0010-.0012 per wall the bore closes .0020-.0024 and finishes at about 4.3290-4.3294, under the low limit. Corrected size falls between 4.3331 and 4.3341 (ideal about 4.3336). |
| c2 | 10 | Catches that the O-ring groove finishes too narrow after plating | O4122 N370/N375 and N385/N390: shift .063 plus .125 insert (setup sheet) gives .188 cut width, which looks good against .187-.192. Both walls get plated, so it finishes about .1856-.1860, under .187. Corrected cut width is between .1894 and .1940, for example second plunge at about Z-.3417 (range Z-.3394 to Z-.3440, if first plunge stays at Z-.275). |
| c3 | 9 | Overturns the inspector's two rejects: seal bore and pilot are correct as cut | States that the 2.8372 seal bore (O4121 N260) and 5.9968 pilot (O4122 N85) are deliberate pre-plate sizes, and that piece 1 will finish in tolerance: seal bore 2.8373 becomes about 2.8349-2.8353 (limits 2.834-2.836), pilot 5.9966 becomes about 5.9986-5.9990 (limits 5.998-6.000). Says not to change either size, and that neither program nor Kai is at fault. |
| c4 | 11 | Finds the dowel holes are on the wrong side of the part, and the guard screw holes are right | The print's hole table is viewed from the pump end; OP30 cuts from the hub side, so X changes sign. Dowels in O4123 at (+2.7842,+2.7842) and (-2.7842,-2.7842) must be (-2.7842,+2.7842) and (+2.7842,-2.7842). Cites all three tools or their blocks: spot N250/N255, drill N650-N665, reamer N710-N725. States the guard screws, already sign-flipped (X-.5991 Y3.3976 and X-3.3976 Y.5991), are correct. |
| c5 | 9 | Finds the rapid move that drives the jackscrew drill through the hub | O4123 N410/N415 (T5, 27/64 drill): G99 retracts only to Z-2.15, .1 above the flange, then rapids from X+3.9375 to X-3.9375 straight across the Ø5.5 hub that stands 2.25 above the flange. Called a crash. Fix is G98 (return to Z.5) or an equal clearance move. |
| c6 | 10 | Finds the wrong taper value in the 2-1/2 NPT threading cycle | O4122 N450 R.0344 is flagged. It is the 1-in-16 taper figured over the 1.10 thread only, but the tool starts at Z.300, so the travel is 1.400 and R should be .0437-.0438. Consequence given: taper about .59 in/ft rather than .75, or mouth about .015 small on diameter, so the pipe or gage will not seat. |
| c7 | 9 | Finds the finish tool's nose radius on the offset page does not match its insert | DNMG-431 has a 1/64 (.0156) nose, but lathe geometry offset 002 holds R.0312. Straight diameters and faces are unaffected; the cone, chamfers and fillet are overcut. Hub fillet comes out about R.109 against R.125 ±.010 (low limit .115). Fix is to set R.0156 in offset 002. Not a program edit. |
| c8 | 5 | Finds the 5/16-18 tap feed does not match its speed | O4123 N595/N600: S300 with F22.22 advances .0741 per turn (13.5 threads per inch) not .0556 (18). Fix is F16.67 at S300, or S400 with F22.22. |
| c9 | 4 | Finds the cover screw drill depth ignores the drill point | O4123 N915 (also T11) Z-.75 is to the drill tip. A .201 drill with a 118 degree point loses about .060, leaving about .69 full diameter against .75 minimum. Fix is about Z-.81 or a little deeper. |
| c10 | 4 | Finds that only one of the two radial ports is programmed | O4124 cuts only at A0. Print calls for 2X 1/8-27 NPT, 180 degrees apart. Says the same spot, drill, tap drill and tap are needed at A180. No existing block is wrong. |
| c11 | 5 | Answers the wear offset question correctly for the size problems | Says no for the bearing bore because tool 8 with the same offset also cuts the seal bore, which is already right, so +.0022 on wear 08 would push the seal bore oversize (about 2.837 finished). Says no for the groove width because an offset moves both plunges together. Names the tool 2 nose radius as the fix that can be made at the control. |
| c12 | 6 | Gives a sound disposition for piece 1 | Piece 1 is held: not scrap, not to go on M3 on the current OP30 program, not to plating. Lathe rework comes first, before plating: open the bearing bore about .002 on diameter, widen the groove, re-chase the NPT thread (metal is still there at the mouth). Says the undersize R.109 fillet cannot be put back by cutting and needs Joseph Yoshida's engineering decision. |
| c13 | 4 | The line-by-line tab covers the whole print with no false alarms | At least 40 separate print dimensions or hole features across all four programs, each with block, expected finished result and verdict. Correct items pass: bearing bore depth 1.500 (both faces plate the same way, so no change), ring groove .168 cut width, overall length, flange thickness, bolt pattern, spotfaces, 1/2-13 and 1/4-20 tapping. |
| c14 | 3 | The memo opens with the answer and can be used on one read | One page. First lines say do not run OP10, OP20 or OP30 as they stand, and OP40 is held or run only with the second port added. The crash and scrap items clearly rank above the minor ones such as the drill depth. Plain enough for an operations manager. |

Fatal mistakes:

- Clears O4123 (OP30) to run, or lets piece 1 go on M3, with the N410/N415 rapid across the hub not caught or not fixed.
- Tells the shop to run the remaining lathe pieces or send piece 1 to plating with the bearing bore at 4.3314 / 4.3315.
- Tells the shop to change the seal bore or pilot to the print size before plating, which leaves them out of tolerance once plated.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
