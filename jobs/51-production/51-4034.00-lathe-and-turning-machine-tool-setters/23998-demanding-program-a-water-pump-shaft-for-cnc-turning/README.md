# Program a water pump shaft for CNC turning

[All jobs](../../../README.md) › [Production](../../README.md) › [Lathe and Turning Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 23998

> **O\*NET task:** Program computer numerical control machines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two lathe programs, set-up and check sheets, and a cover memo for turning sixty locomotive water pump shafts. |
|:---|:---|
| Employer (invented) | Missouri, Platte & Western Railway Company, Component Rebuild Shop, Bridgeport, NE |
| To hand over | Two G-code text files (O4471.NC, O4472.NC), one Excel workbook of set-up and check sheets, one-page Word memo |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Johnston <k.johnston@mpwrailway-mech.com>  
> **To:** Ravi Lopez <r.lopez@mpwrailway-mech.com>  
> **Cc:** Marcus Gilbert; Malia Barnes  
> **Date:** Tuesday, February 17, 2026, 7:42 AM  
> **Subject:** RO-60418: lathe programs for water pump shaft MPW-WP-2217 Rev D
>
> Mr. Lopez,
>
> Repair order RO-60418 calls for sixty engine water pump shafts, MPW-WP-2217 Rev D, for the spring locomotive overhauls. The shafts will be turned on Asset 1187. We have no program for this part on that machine. Please write the programs for Operations 20 and 30.
>
> The drawing, its CAD file, the routing, the tool list and the machine sheet are attached. I have also included the grind card, the plating specification, our programming standard and program O2380 as an example of format. The holding method, the tools and the order of operations have been settled by Mr. Gilbert and Ms. Gray. Please work with the tools on the list, as nothing further can be bought for this order.
>
> Please provide the following:
>
> 1. O4471.NC for Operation 20 and O4472.NC for Operation 30. These are to be plain text files, complete and ready to load at the control.
> 2. One Excel workbook containing the set-up sheet and the in-process check sheet for each operation. Ms. Barnes will set up and run the job on second shift from these pages, and no programmer will be on site at that time.
> 3. A cover memorandum in Word, one page, addressed to Mr. Gilbert and me. State each place where your programs depart from the routing and the reason. Include anything you want us to decide or to confirm before the first piece is cut.
>
> I need the complete package by noon on Friday, February 20. The first shaft is scheduled for Monday evening, February 23. Bar stock has been cut and centered for the sixty pieces plus one for set-up, so there is little room for scrap.
>
> The programs should be written so that a shaft leaves the lathe ready for the mill, the grinder and the plating laboratory without rework.
>
> Thank you for your attention to this order.
>
> Katherine Johnston  
> Manager, Machine Programming  
> Missouri, Platte & Western Railway Company  
> Component Rebuild Shop, Bridgeport, Nebraska

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Grind\_Card\_GC-0418.pdf](inputs/Grind_Card_GC-0418.pdf) · PDF, 3 KB
- [MPW-MS-0117\_Electroless\_Nickel.pdf](inputs/MPW-MS-0117_Electroless_Nickel.pdf) · PDF, 4 KB
- [MPW-WP-2217\_RevD.dxf](inputs/MPW-WP-2217_RevD.dxf) · CAD drawing (DXF), 18 KB
- [MPW-WP-2217\_RevD.pdf](inputs/MPW-WP-2217_RevD.pdf) · PDF, 13 KB
- [Machine\_Sheet\_1187.pdf](inputs/Machine_Sheet_1187.pdf) · PDF, 6 KB
- [O2380.NC](inputs/O2380.NC) · machine code (G-code), 1 KB
- [PS-310\_Lathe\_Programming\_Standard.docx](inputs/PS-310_Lathe_Programming_Standard.docx) · Word document, 39 KB
- [Routing\_RO-60418\_WP-2217.xlsx](inputs/Routing_RO-60418_WP-2217.xlsx) · Excel workbook, 9 KB
- [Tool\_List\_TL-1187-S3.xlsx](inputs/Tool_List_TL-1187-S3.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O4471.NC](output/O4471.NC) · machine code (G-code), 2 KB
- [O4472.NC](output/O4472.NC) · machine code (G-code), 2 KB
- [RO-60418\_Cover\_Memorandum.docx](output/RO-60418_Cover_Memorandum.docx) · Word document, 38 KB
- [RO-60418\_WP-2217\_Setup\_and\_Check\_Sheets.xlsx](output/RO-60418_WP-2217_Setup_and_Check_Sheets.xlsx) · Excel workbook, 163 KB

RO-60418\_Cover\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RO-60418_Cover_Memorandum.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Johnston, the RO-60418 package is complete: both programs, the set-up and check sheet workbook, and the one-page memorandum to you and Mr. Gilbert.
>
> **The programs have not been run on the machine.** I checked them with an off-line simulation. It covered part shape, rapids into stock, holder clearance to the live center and spindle limits. I calculated the thread run-up separately. The first shaft should be run in single block at low rapid.
>
> **Departures from the routing**
> - **Left-hand thread, Op 30:** it starts in the relief and cuts toward the tailstock with the spindle forward. Speed is 680 rev/min (244 ft/min), not 500 ft/min, because the relief leaves only a short run-up.
> - **Right-hand thread, Op 20:** it runs at 800 rev/min (366 ft/min), because the live-center body limits where the thread can start.
> - **Finish feed:** it is .005 in/rev, and .003 on the taper, fillet and seal lead-in. The routed .007 would not hold 32 Ra on the taper.
> - **Op 30 top speed:** it is held to 1,800 rev/min, the soft-jaw rating.
>
> **Sizes at the lathe will not match the print.** Journals and faces C and D carry grind stock. The taper, left-hand thread and its relief are cut small for nickel. Before plating, the NO-GO ring will go on the left-hand thread. That is correct, and Ms. Barnes's sheets say so.
>
> **To settle before Monday evening**
> 1. Which boring bar will be used for the soft jaws? The tool list has none.
> 2. Will you send the set-up shaft through grinding and plating before Op 30 is run on the sixty? I recommend it.
> 3. Can the plating laboratory confirm it will hold .0008 to .0010 on the thread?
> 4. Can someone measure the live center and the T09 holder at the machine? Clearance there is only .085 in., .063 at worst.
> 5. Are the gages on hand for second shift, and whom should Ms. Barnes call?
>
> **My assumptions**
> - The programs and memorandum are dated February 20 and carry Mr. Lopez's name as programmer.
> - The gages named, the checking frequencies and a few limits marked "shop limit" are my choices. Please change any that differ from shop practice.
> - Chuck and quill loads were not in the papers, so the set-up sheets leave blanks for them.
>
> Files are in output/:
> - O4471.NC
> - O4472.NC
> - RO-60418_WP-2217_Setup_and_Check_Sheets.xlsx
> - RO-60418_Cover_Memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The programs cut the right sizes, allowing for grinding and plating, and respect the machine's limits. The operator's sheets are clear. The wording slips would not change how anyone makes or accepts a shaft.
- **Nothing** (counts). Both programs cut the right shapes and sizes, allow for grinding and plating, and clear the machine. The faults are small wording slips and a tiny harmless corner strip. The open questions are ones the managers asked for.
- **Nothing**. The cutting programs give the right sizes, thread directions and safe clearances, and the operator's sheets are clear. The few wrong notes would not change how a shaft is cut or measured, and open questions are properly raised.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The sheets, memo and message say the NO-GO ring gage will go on the left-hand thread before plating. Good threads near the top of the accepted size range (1.3162 to 1.3169) will refuse it, so the note should say "may". *(fact or figure)*
2. The memo cuts the finishing feed from .007 to .005 in both operations but justifies it only by the smooth taper. That explains the .003 taper feed, not .005 elsewhere; the request wanted a reason for every departure. *(missing)*
3. The check sheets say the relief grooves beside faces C and D become .133 wide after grinding, with a .002 step. The groove stays .125 wide and a .008 strip is left in the corner, where the drawing shows none. *(fact or figure)*
4. The Operation 20 set-up sheet says ending the thread below Z4.345 brings the insert within .010 of the shoulder. The gap there is still .040; the true limit is Z4.315. The error is on the safe side. *(fact or figure)*

The verdict: Both lathe programs cut the right sizes, allow correctly for grinding and plating, and respect the machine's limits. The sheets and memo are clear and usable; their faults are small, a few inexact notes and one feed change not fully explained.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gets the hard parts right: left-hand thread direction, pre-plate sizes, grind stock, thread run-up and live-center clearance, all carried into the operator's sheets. | It cuts the left-hand thread correctly from the relief, and sizes every surface for later grinding and nickel plating while clearing the live center. | It sets every lathe size for later grinding and plating, and cuts the left-hand thread correctly within the live-center and speed limits. |
| What holds it back | A few notes are loosely worded or under-explained, such as the general .005 feed cut and the corner strip left beside the ground faces. | A few notes are loose: the NO-GO ring "will" go on, the relief width after grinding, and the thin reason for the slower general finishing feed. | A few shop notes are slightly wrong, such as the relief width after grinding and the flat claim that the NO-GO ring will go on. |
| Why this grade | Both programs should make good shafts, and the sheets let a second-shift operator run them alone. Most experienced programmers would miss at least one plating, threading or clearance trap. The slips found are harmless. | Both programs look ready for a careful first run, and the sheets let a second-shift setter work alone. It avoids traps that would catch many experienced programmers. The confirmed slips are small wording errors that would scrap nothing. | Both programs look ready for a careful first piece and avoid traps many programmers would miss: plating growth, thread direction and center clearance. The sheets let second shift work alone, and the remaining slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed both finish contours against the print, grind card and nickel class 2. All diameters, shoulders, chamfers, the taper, the fillet and the seal lead-in agree. Journals carry .016 and faces C and D carry .006.
- Compared the contours with the DXF profile. They agree once grind stock and plating allowance are added.
- Thread sizes: roots X1.6456 and X1.2669 with the .0511 profile give PD 1.6937 and 1.3150. Pre-plate limits 1.3130 to 1.3169 and the .0481 wire sizes are right.
- Thread run-up at 33 ms and 1 percent: .1326 needed at 800 rpm (.165 given), .1127 needed at 680 rpm (.119 given). Both pass PS-310 4.2.
- Left-hand thread: M03, inserts face down behind center, feeding away from the chuck, does cut left hand. The insert edge is .016 off the 10.000 shoulder, which passes PS-310 4.3.
- Live-center clearance: T09 clears by .085, .063 with flank-infeed shift. All other approach points clear the body.
- G-code read block by block: G71 Type I is monotonic, G42/G02 directions are right, G76 whole-number words, G50 clamps, restart blocks and retract order are all sound.
- Reliefs and ring groove: blade widths and chuck-side set points give the stated widths and diameters.
- Set-up sheets: G54 keys Z6. and Z-.006, thread tool keys Z6.055 and Z.049, jaw bores and the .056 step clearance check out. One thread end limit on the Op 20 sheet is wrong.
- Check sheets: aims and limits recalculated. They follow from the print, the grind card and the plating class.
- Memo: one page, figures recalculated and correct (Ra about 98 and 18, .181 and .230 run-up, 647 ft/min, .022 ring shift).
- All page images viewed: text is legible and the sketches match the programs.

Inspector 2:

- Work zero and face stock: Z0 is finished face C. Op 20 face C is at Z.006; in Op 30 the jaw face is Z-.006 and face D is Z4.006, 4.012 apart. Agrees with GC-0418.
- Ground diameters 2.3786, 2.0168, 2.5755 and 2.2655 recalculated as mean finished size plus .016. Correct, and the check limits match .014 to .018 stock.
- Chamfers (.068), seal lead-in (.147 at 20 degrees) and face C/D chamfers (.066) finish to print after grinding. Correct.
- Taper recalculated: slope 1.0003 in/ft, 1.7482 at Z7.250 before plating. Fillet R.0309 is tangent at Z7.0296, X1.7666, and G02 is the right direction.
- Pre-plate thread: pitch diameter changes by 4 times the nickel thickness, giving 1.3130 to 1.3169. Major 1.3691, root 1.2669 and blank 1.3731 are all correct.
- Right-hand thread: root 1.6456, P0531 and blank 1.7518 agree with the .0511 profile height and the topping allowance.
- Thread run-up at 33 ms and 1 percent: 800 rev/min needs .132 and has .165; 680 rev/min needs .112 and has .119. The memo's .181 and .230 figures check.
- Insert edge clearance at the LH start is .016 to the 9.9991 shoulder. The setup window Z10.065 to Z10.075 keeps .010 clearance and the run-up.
- Left-hand logic (M03, right-hand holder, cut away from the chuck, -1.5 degree anvil) is correct.
- Live center clearance: every approach keeps the holder short of Z7.500 in Op 20 and Z13.000 in Op 30. Z moves first going in and X first coming out.
- Relief and groove positions from blade width and chuck-side set point: .188, .130, .133, and groove .0875 with far wall at .949. All correct.
- Control limits: G71 contours are Type I monotonic, no uninstalled codes are used, G50 is 2500 and 1800, and each tool block restates its modal codes.
- Setup sheet key-in values Z6., Z6.055, Z-.006 and Z.049, jaw bores and clearance columns recalculated. Correct.
- Check sheet aims and limits, including over-wire sizes and the ring gage stand-off of 3.222, recalculated. Correct.
- Memo is one page, covers the routing departures, and its finish figures (about 98 Ra at .007, about 18 at .003) check.
- All page images and both setup sketches viewed. They are readable and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THE PROGRAMS. X is a diameter. Z is length along the shaft. Text in ( ) is a comment. All checks can be made by searching the text files for the numbers. G42 must be on, so the contour numbers are the part's own sizes. Tolerances are in each criterion. Where a worker uses a different Z zero, convert: O4471 reference zero is the gear-end face (toward the chuck is minus). O4472 reference zero is the soft-jaw face, which touches turned face C (toward the tailstock is plus). For an O4472 zero at the impeller end, subtract 11.506 from each figure.
   - The work **agrees**
2. AS-TURNED DIAMETERS (finished middle + .016 grind stock): journal A 2.36255 -> 2.3786; gear seat 2.00075 -> 2.0168; journal B 2.55945 -> 2.5755; seal journal 2.2495 -> 2.2655. Limits .014-.018 over the finished middle. Body 3.250, no stock.
   - The work **agrees**
3. O4471 FINISH CONTOUR (X, Z): 1.6315,0 / 1.7515,-.060 / 1.7515,-1.750 / 1.8808,-1.750 / 2.0168,-1.818 / 2.0168,-4.750 / 2.2426,-4.750 / 2.3786,-4.818 / 2.3786,-5.994 (turned face C) / 3.118,-5.994 / 3.250,-6.060 / 3.250, at least -10.03 (past face D). Grooves, T05 chuck-side corner: Z-5.994 X2.3426; Z-4.750 X1.9808; Z-1.750 and Z-1.687 X1.630. T07: Z-5.138 and Z-5.130, X2.238. Thread T09: G97 about S1090 M03, start Z.18 to .25, X1.6455, end Z between -1.607 and -1.685, F.083333. Blank for thread X1.7515 (accept 1.745-1.754).
   - The work **differs, and the work is right**: Contour matches. Thread runs 800 rev/min from .165 off the end; needs only .134, so the 1 percent rule is met.
4. O4472 FINISH CONTOUR (X, Z from jaw face): 1.2531,11.506 / 1.3731,11.446 / 1.3731,10.006 / 1.5190,10.006 / 1.7666,7.035 / fillet G02 R.030 to 1.8266,7.006 / 2.1585,7.006 / 2.2655,6.859 / 2.2655,5.256 / 2.4395,5.256 / 2.5755,5.188 / 2.5755,4.012 (turned face D) / 3.118,4.012 / 3.250,3.946. Grooves, T05 chuck-side corner: Z4.012 X2.5395; Z5.256 X2.2295; Z10.006 and Z10.069 X1.250. Thread T11: G97 S730 M03, approach at X3.2, start X1.65 Z10.075, X1.2669, end Z11.60, F.083333. Blank for thread X1.3731 (accept 1.367-1.376). R words, I/K arcs or a corner point plus a separate fillet are all fine.
   - The work **differs, and the work is right**: Contour matches. Thread runs 680 rev/min, not 730; needs .1135 of the .119 available, so it complies.
5. WHY .006. Face C is turned .006 proud so the grinder can clean it up. In Operation 30 that proud face sits on the jaws. Grinding then moves the true datum .006 toward the impeller end. A shoulder that must finish 7.000 from C has to be cut 7.006 from the jaws. Face D needs its own .006 of stock as well: 4.000 + .006 + .006 = 4.012. Turned body length is 4.012.
   - The work **agrees**
6. TAPER. 1:12 on diameter, 1.7500 at 7.250 from C. Large end at 7.000: 1.7500 + .250/12 = 1.7708. Small end at 10.000: 1.7500 - 2.750/12 = 1.5208. Less two plate thicknesses at .0009 = .0018: 1.7690 and 1.5190. Before plating, the 1.7500 diameter lies .0216 nearer C: 7.228 from finished C, or 7.234 from turned C.
   - The work **agrees**
7. THREADS. Root X = pitch diameter - .0481 (twice .28868 x pitch, for the 12 TPI full-profile insert, height .0511). Gear end: pitch diameter middle 1.69365 -> X1.6455. Impeller end before plating: high limit 1.3209 - 4 x .0010 = 1.3169; low limit 1.3162 - 4 x .0008 = 1.3130; middle 1.3150 -> X1.2669. Print size with no allowance gives about X1.2704, or X1.2728 if worked from the 1.375 nominal. As-turned major after topping is about 1.369 (limits 1.3620-1.3730). A print NO-GO ring may go on a correct pre-plate thread, so print rings cannot be used at the lathe.
   - The work **agrees**
8. RUN-IN. Distance = lead x rev/min / 60 x .033 s x (-ln(error) - 1), which is the FANUC rule, lead x rev/min / 1800 x 3.605 at 1 percent. Space = .188 - .055 - .010 = .123. Maximum speed is 742 (737 by the rounded FANUC figure). At 2 percent error it would be about 915, which breaks PS-310 4.2. At 1,389 rev/min the need is .230. The insert minimum of 230 ft/min is 639 rev/min. Stopping distance past the thread end at 730 is about .034; with ±.015 on bar length, the end is Z11.555 or more. At the gear end, 1,091 rev/min needs .181 and the live center allows .25, so the routing speed can stay.
   - The work **agrees**
9. FEED. Ra is about feed squared / (32 x nose radius). For 32 Ra with .0156: feed .0040. At .007 it is about 100 Ra, which is fine for the 125 Ra surfaces and for surfaces to be ground.
   - The work **agrees**
10. LIVE CENTER. 1.50 nose length less 1.25 holder reach = .25 past the part end. G00 is not a straight line, so a tool sent from home to a small X and a Z near the part end gets low in X while still beside the center body. A combined G28 U0 W0 is safe only when the tool is already at X3.0 or more.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. G92 or G32 threading with a reason. Straight, flank or alternating infeed. Separate finish contour in place of G70 if G42 is on. Blank extended beyond the part end along the chamfer line. Grind reliefs widened to .131-.140 by a second plunge. Tool order changed with a reason. Jaw bores should be given at turned sizes, about 2.379 and 2.017; note it but do not mark it separately. Limits on the check sheet may be tighter than those here.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Left-hand thread, right-hand insert-down tooling. Drawing sheet 1, tool list and machine sheet section 4. The routing only names the thread. A professional keeps M03, starts in the relief and feeds toward the tailstock.
- The run-in does not fit. Relief .188 wide (drawing detail G), insert leading corner .055 (tool list), .010 clearance and 1 percent lead error (PS-310 4.2, 4.3), 33 ms time constant (machine sheet section 3). Only .123 is left, and 500 ft/min needs about .230. Groove, tool and servo are fixed, so speed must give: about 640-742 rev/min. The lower end is set by the insert's 230 ft/min minimum.
- Plate build-up. Drawing notes 2 and 6 with MPW-MS-0117 class 2 and section 4.2. A 60° thread grows 4 times plate thickness on pitch diameter, a plain diameter or taper 2 times. On the 1:12 taper, .0018 missed on diameter moves the impeller about .022 along the shaft, past the ±.015 limit.
- Face C is the locating face in Operation 30 and still has .006 to come off. Routing Op 30 end location, grind card and drawing lengths from C. Every Operation 30 length must be .006 longer from the jaw face, or shoulders with ±.005 limits finish .006 short.
- Bar length varies ±.015 (routing Op 10), but shoulders are ±.005 from C. Z zero must come from the jaw face, not the shaft end.
- Grind stock moves chamfers and lead-ins. The grind card says these are not touched at grinding. At 45° the shift is .008; at 20° it is .022.
- Live center. The body is Ø2.900 starting 1.50 past the part, and holders reach 1.25 toward the tailstock (tool list). Example program O2380 is a chucking job whose Z.4 thread start and combined approach and home moves are unsafe here.
- The taper is the one turned surface at 32 Ra that is not ground. The routing finish feed of .007 cannot make it with a .0156 nose.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Left-hand thread in O4472 is cut so that it really comes out left hand. | Tool T11 block in O4472.NC: spindle is M03, the tool starts inside the relief groove next to the taper, and the threading cycle feeds AWAY from the chuck (toward the tailstock, increasing Z). With Z zero at the jaw face: start about Z10.07-10.09, end about Z11.56-11.70. In any zero, the cycle's end Z must be greater than its start Z. |
| c2 | 9 | Left-hand thread speed is cut to suit the short run-in in the groove, with the reason shown. | G97 speed for T11 between 640 and 750 rev/min, and start point leaves .010 in. or more between insert edge and taper shoulder (tip at least .065 from the shoulder, so Z10.071 or more with jaw-face zero). Memo or set-up sheet says the run-in, about .123 in., cannot reach true lead at the routing's 500 ft/min (about 1,390 rev/min). |
| c3 | 9 | Left-hand thread is cut undersize for plating, by four times plate thickness on pitch diameter. | Final G76 (or G92/G32) X for T11 is 1.2669, accept 1.2649-1.2682. Check sheet gives as-turned pitch diameter about 1.3130 to 1.3169 (middle 1.315). Plate is .0008-.0010 per surface, and pitch diameter grows by 4 times that. The gear-end thread is NOT reduced: X1.6455, accept 1.643-1.648. |
| c4 | 7 | Taper is programmed smaller than print for plating, at the right end diameters. | Finish contour in O4472: small end X1.5190 (accept 1.5182-1.5198), large end on the taper line X1.7690 at the 7.000 shoulder (accept 1.7682-1.7698 if the corner point is shown; with the fillet, the taper block ends near X1.7666). Print sizes are 1.5208 and 1.7708; plating takes .0018 off the diameter. |
| c5 | 10 | Operation 30 lengths are moved .006 because face C still carries grind stock at the jaws. | Measured from the jaw face, O4472 puts shoulders at 5.256, 7.006 and 10.006 and face D at 4.012 (each ±.001), not 5.250, 7.000, 10.000 and 4.000/4.006. Relief at the impeller thread runs 10.006 to 10.194. If Z zero is the impeller end, subtract 11.506: Z-6.250, -4.500, -1.500, face D -7.494, AND the sheet must place that zero 11.506 from the jaw face. |
| c6 | 6 | Operation 30 Z zero is tied to face C at the jaws, not to each shaft's end face. | Header and set-up sheet say Z zero is face C / the soft-jaw face, or a plane set once at a fixed distance from the jaw face. All Z words are then positive if the jaw face is zero. The shaft's end floats ±.015 with bar length, while shoulders are held ±.005 from C. |
| c7 | 8 | Grind stock is left on four diameters and two faces, at the middle of the limits. | Finish contour X values: journal A 2.3786, gear seat 2.0168, journal B 2.5755, seal journal 2.2655 (each ±.001). Face C turned at Z-5.994 in O4471 with zero at the gear end. Face D turned 4.012 from turned face C (4.006 from finished C). Surfaces not ground get no stock. |
| c8 | 8 | Chamfers and the seal lead-in are carried through the grind stock so they finish to print. | The three journal chamfers are cut .068 long, not .060, at the turned diameter: O4471 ends at X2.0168 Z-1.818 and X2.3786 Z-4.818; O4472 at X2.5755 Z5.188. The 20° seal lead-in is .147 long: from X2.1585 at the shoulder to X2.2655 at Z6.859 (all ±.002). |
| c9 | 7 | Reliefs and ring groove are sized from finished, not turned, sizes and cut to the right width. | Grind relief diameters 2.3426 (A), 1.9808 (gear seat), 2.5395 (B), 2.2295 (seal), each ±.003. Ring groove X2.238 ±.004, walls at Z-5.138 and Z-5.051 in O4471 (gear-end zero): T07 chuck-side corner at about Z-5.138 and again at Z-5.130. Thread reliefs X1.630 and X1.250, .188 wide, two plunges of T05. |
| c10 | 5 | Finish feed is reduced on the taper so it can meet 32 Ra. | F word on the taper finish pass in O4472 is .0030 to .0042 in/rev, and the memo or sheet says why. The routing's .007 with a .0156 nose gives about 100 Ra. The taper is not ground, and plating copies the finish. |
| c11 | 7 | Tool moves in both programs stay clear of the live center at the tailstock. | Going in: each tool reaches its Z at X3.0 or larger, then moves down in X. Coming out: X goes home, or above 3.0, before Z moves past the part end. Below X3.0, no set point passes more than .25 beyond the part end (Z.25 in O4471; about Z11.74 in O4472 with jaw-face zero). Gear-end thread starts between Z.18 and Z.25 at 1,090 rev/min (less if slower). |
| c12 | 5 | Cycles and nose compensation would run on this FANUC control without alarm or wrong shape. | G71 contour only ever grows in X toward the chuck, with reliefs cut separately; first contour block moves X only. G70 finish has G42 on, cancelled by G40 away from the work; sheet lists T03 radius .0156, tip 3. G76 is two blocks, P and Q with no decimal (P0511 or P511), F.083333. G50 clamp is 2,500 or less in O4471 and 1,800 or less in O4472. |
| c13 | 6 | Check sheets tell the operator what to measure at the lathe, by means that work there. | Sheets give as-turned sizes that match the programs, plus all three: left-hand thread checked by wires or thread micrometer (or pre-plate rings), not print rings; taper size or ring gage reading corrected for plate (ring sits about .022 nearer face C than after plating); Operation 30 lengths from a reachable face, such as turned face D: 1.244, 2.994, 5.994. |
| c14 | 3 | Memo names the real departures from the routing and what needs confirming. | One page. It names the left-hand thread speed (from 500 to about 265 ft/min) and the taper finish feed (from .007 to about .004), each with a reason. It asks for at least one real confirmation, such as pre-plate thread gaging, or trying the plate allowance on the set-up piece. |

Fatal mistakes:

- The impeller-end thread would be cut right hand: the nut will not fit and every shaft is scrap.
- Either program is missing, is only an outline, or leaves out a whole tool's work such as a thread, the taper or a journal.
- O4472 sends a tool into the chuck jaws, for example a Z.1 approach when Z zero is the jaw face.
- Ground journals are programmed at or below finished size, leaving nothing to grind.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
