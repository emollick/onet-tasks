# Correct and re-verify two CNC milling programs

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11960

> **O\*NET task:** Revise programs or tapes to eliminate errors, and retest programs to check that problems have been solved.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and fix the errors in two Haas milling programs for an aluminum adapter plate, then dry-run the revised programs and record the results against the drawing. |
|:---|:---|
| Employer (invented) | Copper State Toolpath, LLC, Phoenix, AZ |
| To hand over | Two corrected CNC program files and a verification record |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa McCoy, Quality Manager, Gila Basin Pump & Machine, Inc.  
> **To:** Andrew Guzman, Copper State Toolpath, LLC, Phoenix (aguzman@copperstatetoolpath.com)  
> **Date:** Friday, October 16, 2026  
> **Subject:** Program correction, P/N 2417 Adapter Plate, WO 26-1188
>
> Dear Mr. Guzman:
>
> We request that your firm correct and re-verify two Haas programs for our part 2417, Motor Adapter Plate, Revision C. The author, Mr. Peterson, is no longer with our company.
>
> The first piece was stopped yesterday during Operation 10. The operator's log and our inspection report describe the problems found. Tools T8 through T12 and all of Operation 20 have not been run. Please check that portion against the drawing with the same care, and correct anything you find there.
>
> The machine remains set up. Please keep the existing tools, offset numbers, workholding, zero points and program numbers, and limit your changes to what is needed to produce the part to drawing. Where a block is changed, please keep its block number.
>
> Please return the following:
>
> 1. O2417.NC and O2418.NC, complete, corrected, marked Program Rev B, and ready to load.
> 2. One verification record, in PDF or Excel. For each correction, it should show the program, block number, the block as it was and as it is now, and the reason. It should then give the result of your dry run or backplot of the revised programs: what they will produce for each of the 21 numbered drawing characteristics, against the drawing limits, and confirmation that all rapid moves clear the part and jaws.
>
> We will file the record with the first article report, and Mr. Richards will work from it when he runs piece 2. We would appreciate receiving everything by noon on Tuesday, October 20.
>
> The drawing, both programs, setup sheet, operator's log and inspection report are attached.
>
> Respectfully,
>
> Teresa McCoy  
> Quality Manager  
> Gila Basin Pump & Machine, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2417\_Setup\_Sheet.xlsx](inputs/2417_Setup_Sheet.xlsx) · Excel workbook, 8 KB
- [DWG\_2417\_RevC.pdf](inputs/DWG_2417_RevC.pdf) · PDF, 17 KB
- [FAI-26-0319\_2417\_piece1.xlsx](inputs/FAI-26-0319_2417_piece1.xlsx) · Excel workbook, 8 KB
- [O2417.NC](inputs/O2417.NC) · machine code (G-code), 7 KB
- [O2418.NC](inputs/O2418.NC) · machine code (G-code), 2 KB
- [Prove-Out\_Log\_2417\_101526.docx](inputs/Prove-Out_Log_2417_101526.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2417\_RevB\_Verification\_Record.pdf](output/2417_RevB_Verification_Record.pdf) · PDF, 783 KB
- [O2417.NC](output/O2417.NC) · machine code (G-code), 7 KB
- [O2418.NC](output/O2418.NC) · machine code (G-code), 2 KB

2417\_RevB\_Verification\_Record.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="2417_RevB_Verification_Record.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2417_RevB_Verification_Record.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. McCoy:
>
> The corrected programs O2417.NC and O2418.NC, marked Program Rev B, are attached with one verification record (PDF, 6 pages). In the backplot, the 21 characteristics come out within the drawing limits, and every rapid move clears the part and jaws. The 1/4-20 thread depth also depends on your tap (item 2 below).
>
> This was a computer backplot; Rev B has not been run on a machine. The same backplot run on Rev A matched your piece 1 results, including the pilot at 4.0300 against 4.0297 measured. Tool holders and stick-out were not on the setup sheet, so they were not checked.
>
> **Corrections: 11 blocks, with block numbers kept**
> - **Found by your shop, all in O02417:**
>   - N1160: flange floor depth
>   - N1340: pilot cutter offset
>   - N1490: arc alarm
>   - N1600: no spindle start
>   - N2070: hole 4 location
> - **Found in the portion not yet run:**
>   - O02417 N2340: the 1/4-20 drill went .700 deep; the limit is .65.
>   - O02417 N2470: the 1/4-20 tap feed was set for 18 threads per inch.
>   - O02417 N2580: T10 called H09, which would have driven the drill into the flange at rapid.
>   - O02417 N2840: the reamer would have hit the pilot on its way to the second dowel hole.
>   - O02418 N630: the drain slot was on the wrong side.
>   - O02418 N750: a missing decimal point would have put two counterbores beside the bore.
>
> Apart from the Rev B marking, every other line is unchanged.
>
> **Before piece 2**
> 1. The program numbers are the same, so Mr. Richards should delete Rev A from the control first. Section 5 of the record lists what he should check at each corrected block.
> 2. Please have him check the T8 drill point and the T9 tap lead. A full .50 of 1/4-20 thread needs a tap lead of two threads or less.
>
> **Question for you**
> - Do you want the Side A dowel chamfer opened slightly? O02417 N1930 cuts it to Ø.260, the minimum if Note 4 is read on diameter, and short if it is read per side. I left it unchanged because it meets the note on diameter. Changing Z-.38 to Z-.385 would match Side B at Ø.270.
>
> The "Prepared by" and date lines on the record are blank for signature.
>
> Files are in output/:
> - O2417.NC
> - O2418.NC
> - 2417_RevB_Verification_Record.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eleven program errors are properly fixed, nothing else was changed, and the record covers everything requested. The two slips in the clearance table are tiny and change nothing: every move is still safe.
- **Nothing** (counts). Both programs are correctly fixed, with only the faulty lines changed, and the record covers everything requested. Two small slips in the clearance table hide no collision and change nothing the operator does.
- **Nothing**. Both programs are corrected, change only what was needed, and should cut the part to the drawing. The record covers everything asked. Its two small table errors concern moves that are safe, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The rapid-move table says the finishing cutter in the second operation is never over the jaws. Its fast retract at block N660 starts over a soft jaw, .150 above it. The move goes straight up, so nothing is hit. *(fact or figure)*
2. The rapid-move table gives the roughing cutter's side clearance from the part as .677 inch. The program's own coordinates give .6725. The gap is still more than half an inch, so the move is safe. *(fact or figure)*

The verdict: Both programs are correctly fixed and ready to load, including a too-deep drill that is easy to miss, and the record is clear and candid about what to check. Its only errors are two harmless entries in the clearance table.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It corrects all eleven faulty blocks, including six nobody had yet run into, and changes nothing else in either program. | It finds and fixes every fault, including six the shop had not reached, changing only those eleven blocks and keeping all block numbers. | It finds and fixes all eleven faulty blocks, including six nobody had yet run into, and changes nothing else. |
| What holds it back | The rapid-move table has two small misstatements about clearances, and the preparer's signature line is left blank. | The rapid-move table has two small misstatements about clearances, though neither affects whether the programs run safely. | The rapid-move table has two small misstatements about clearances, and the signature lines are left blank. |
| Why this grade | Both programs are safe to load and should make the part to drawing. The record covers every requested item, proves its method against the failed first piece, and gives the operator a practical checklist. Its slips are harmless. | Both programs are ready to load, with every crash and dimension error corrected. The record covers all 21 characteristics, checks its method against the failed first piece, and tells the operator what to watch on piece 2. | Both programs are ready to load, with every crash and dimension error fixed. The record covers all 21 characteristics, tests its method against the failed first piece, and tells the operator what to watch. The slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs are correctly fixed, with nothing else altered, and the record covers everything requested. A few clearance figures and one description are slightly off, but nothing collides and no one would act differently.
- **Nothing** (counts). Both programs are corrected in the right places and nowhere else, and the record covers everything requested. The few misstated clearances and one loose description change no conclusion and nothing the operator will do.
- **Nothing**. Both machine programs are correctly fixed, with only the necessary lines changed, and should produce the part to drawing. The record's few wrong clearance figures and one loose description change nothing the operator or inspector would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The rapid-move table lists the wrong closest approaches for two Operation 10 cutters. It gives .500 and .750 inch; the true closest passes are about .38 (T2, N190) and .55 (T3, N1150). Both still clear the part. *(fact or figure)*
2. The rapid-move table says the Operation 20 finishing cutter is never over the jaws. Its retract at N660 starts over a soft jaw, .150 inch above it. The move goes straight up, so nothing is hit. *(fact or figure)*
3. The record and message say the missing decimal point would have put two counterbores "beside the bore". They would have landed over an inch from the bore's edge, cutting into two tapped bolt holes. The correction itself is right. *(wording)*

The verdict: The corrected programs are sound: every fault is fixed, block numbers are kept, and the part comes out to drawing. The record is clear and candid about its limits. Its only errors are a few misstated clearances and one loose description, none of which changes the result.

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
| What it does best | It finds and correctly fixes all eleven faulty blocks, including six nobody had yet run into, and changes nothing else in either program. | It finds and fixes all eleven bad blocks, six of them never yet run, and changes nothing else except the revision marking. | It finds and fixes all eleven faults, six of them in the portion never run, and changes nothing else in either program. |
| What holds it back | A few closest-clearance figures in the rapid-move table are wrong, though every move still clears the part and jaws. | A few clearance figures in the rapid-move table are wrong, though every move still clears the part and jaws. | A few closest-clearance figures in the rapid-move table are wrong, though every move still clears the part and jaws. |
| Why this grade | Both programs are ready to load, with every fault corrected, including crashes waiting in the unrun portion. The record covers all 21 characteristics, proves its method against piece 1, and guides the operator. The slips are harmless. | Both programs are ready to load, with every fault fixed, including two that would have crashed tools. The record covers all 21 characteristics, checks its method against piece 1, and tells the operator what to watch. Remaining slips are harmless. | Both programs are correct and ready to load. The record covers every correction, all 21 dimensions and the rapid moves, checks its method against piece 1, and tells the operator what to watch. The slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared Rev A and Rev B block by block: exactly 11 numbered blocks plus the two header lines changed, and all block numbers were kept
- Read every tool section of both programs against the drawing and setup sheet (H/D numbers, spindle starts, tap feeds, hole coordinates, depths, decimals, cutter comp sides): no error was left uncorrected
- Checked that every arc closes in both Rev B programs: all do, including N1490
- Recalculated the 21 characteristics: pilot 3.997, height .250, seal bore 2.7526 x .375, slot at X-1.000 and the rest agree with the record
- Recalculated 1/4-20 depths: drill point .650, full diameter to about .608, tap .600; they agree with the record, and the tight lead is disclosed
- Checked the Rev A explanations (D02, .700 drill depth, 18 TPI feed, H09 1.4275 short, reamer at Z-.15, X-.3375): all correct
- Traced every rapid move: none hits the part or jaws, but some entries in the clearance table are wrong
- Checked file hashes, byte sizes and line counts: they match the record
- Viewed the results, rapid-move and backplot pages (2, 3 and 5): readable and consistent with the programs

Inspector 2:

- Diffed both Rev B programs against Rev A: 9 blocks changed in O02417, 2 in O02418, plus the two header lines. Block numbers and CRLF format kept, and the record's was/is text matches.
- Read every block independently against the drawing, setup sheet, log and FAI: all 11 planted or real faults are fixed, and I found no uncorrected fault that puts a characteristic out of limits.
- Arc check by code: all G02/G03 blocks in both Rev B files close within .0002.
- Cutter comp traced with D03 = .500: pilot 3.997, profile 8.000 x 6.000 with R.500, seal counterbore 2.7526. All are in limits.
- Grid cut of Op 10 T1-T3: pilot top at Z0 and flange floor at Z-.25. No step at the base of the pilot and no uncut area.
- Drill, tap, ream and spot depths and feeds recalculated: 1/4-20 drill .650, tap .600 at 20 TPI, 3/8-16 through, dowel chamfer .260 on Side A. All match the record.
- H and D calls checked tool by tool against the offset sheet: all correct in Rev B.
- Drain slot side checked against View B and the Op 20 orientation: X-1.000 running out the Y- edge is correct.
- Rapid-move counts recomputed: 197 and 75, as stated.
- Rapid clearances recomputed: every rapid clears, but some entries in the Section 3 table are wrong.
- SHA-256, byte counts and line counts match the delivered files.
- All six record pages viewed: legible, and the plots match the programs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Alarm 304, O2417 N1490: I-.05 must be I-.5. The arc from X4 Y-2.5 to X3.5 Y-3 needs its center at X3.5 Y-2.5; as written the start radius is .050 and the end radius about .673.
   - The work **agrees**
2. Pilot 4.030 instead of 3.998 +.000/-.002, O2417 N1340: T3 (.500 dia) called D02 (.625), so the finisher stood off .0625 per side and left the rougher's R2.015. Change to D03; pilot then comes out 3.997.
   - The work **agrees**
3. Pilot height .260 instead of .250 +/-.003, O2417 N1160: Z-.26 must be Z-.25. This Z is modal for both the floor and pilot finish passes.
   - The work **agrees**
4. Boring head not turning, O2417 N1600: S1200 has no M03. Add M03 (T7 and all other tools already have it).
   - The work **agrees**
5. Broken 3/8-16 tap, O2417 N2070: hole 4 tap drill at Y-1.205 must be Y-1.25 (X-2.1651), matching the spot (N1760), the tap (N2220) and 2.5 x sin 30 deg. CMM reading of -1.2054 confirms it.
   - The work **agrees**
6. Errors in the part of O2417 not yet run: N2470 1/4-20 tap feed F27.78 must be F25. (500 rpm / 20 tpi; 27.78 is for 18 tpi); N2580 T10 calls H09 and must call H10 (T10 is 1.4275 longer, so it would crash); N2840 reamer G99 must be G98, because at R-.15 the rapid from X-3 to X3 goes through the pilot, whose top is Z0.
   - The work **agrees**
7. Errors in O2418, not yet run: N630 drain slot X1. must be X-1. (the slot is at X+1.000 seen from Side A, X-1.000 with Side B up, per View B); N750 X-3375 must be X-3.375 (no decimal and Setting 162 OFF gives X-.3375, which misplaces corner counterbores 2 and 3, since N760 keeps the same X).
   - The work **agrees**
8. Ten blocks change in all (eight in O2417, two in O2418), plus the revision comment to Rev B. Revised programs give: 8.000 x 6.000, R.500, thickness 1.000, pilot 3.997 x .250, bore 2.0005, 6X 3/8-16 on 5.000 B.C., 4X 1/4-20 at +/-3.250, +/-1.125 with about .50 full thread, corner holes .4062 at +/-3.375, +/-2.375 with .625 x .380 counterbores, dowels at X+/-3.000, seal counterbore 2.7526 x .375, slot .500 x .250 at X-1.000 in Op 20. All are within limits and no rapid move meets the part or jaws.
   - The work **differs, and the work is right**: Eleven blocks: it also shortens N2340, whose drill point reached .700 against the drawing's .65 maximum, and discloses it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
