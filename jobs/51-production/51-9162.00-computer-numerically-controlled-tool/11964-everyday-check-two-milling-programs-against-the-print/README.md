# Check two milling programs against the print

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11964

> **O\*NET task:** Compare encoded tapes or computer printouts with original part specifications and blueprints to verify accuracy of instructions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check two hand-edited CNC milling programs line by line against the customer's revised drawing and tool list, and red-mark every error before metal is cut. |
|:---|:---|
| Employer (invented) | Red Cedar Change Parts LLC, Cedar Rapids, IA |
| To hand over | Completed Excel check form and red-marked program listings (PDF) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **17 minutes**, so 95.3% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistakes: 17 minutes, 17 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#shop-office, Tuesday, January 13, 2026**
>
> **Denise Arnold** 7:42 AM  
> Douglas, need a program check today. Job 26-0112, the four bearing plates for Wapsie Valley. Pedro loads the first one at 6:30 tomorrow.
>
> **Oscar Roberts** 7:44 AM  
> Two programs, O04417 (Op 10) and O04418 (Op 20). I wrote them in November to Rev B and they never got cut. Rev C came in Thursday and I edited both by hand last night. No backplot since.
>
> **Denise Arnold** 7:45 AM  
> So check the whole thing against the Rev C print, not just what changed. Every dimension, every hole, every tool.
>
> **Pedro Price** 7:47 AM  
> H and D numbers too please. And depths. The four blanks on the cart are all we have and the mill cert goes with them.
>
> **Denise Arnold** 7:49 AM  
> What I want back by end of day:
>
> 1. Our check form filled out, all three tabs, Excel. Show the number the program actually gives, not just a check mark. Mark it release or hold.
> 2. Both listings red-marked, one PDF. Full listings, marks at the block, with what it should say.
>
> **Oscar Roberts** 7:50 AM  
> Don't edit the .nc files. I'll make the fixes from your marks and you can re-check them.
>
> **Denise Arnold** 7:51 AM  
> Files are in the job folder:
>
> - `3120-417_RevC.pdf` (print)
> - `O04417.nc`, `O04418.nc`
> - `Setup_26-0112.pdf` (setup sheet and tool list)
> - `Program_Check_PC-3.xlsx` (blank form)
>
> Call your files `26-0112_Program_Check.xlsx` and `26-0112_Redlines.pdf`.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [3120-417\_RevC.pdf](inputs/3120-417_RevC.pdf) · PDF, 45 KB
- [O04417.nc](inputs/O04417.nc) · machine code (G-code), 6 KB
- [O04418.nc](inputs/O04418.nc) · machine code (G-code), 2 KB
- [Program\_Check\_PC-3.xlsx](inputs/Program_Check_PC-3.xlsx) · Excel workbook, 11 KB
- [Setup\_26-0112.pdf](inputs/Setup_26-0112.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0112\_Program\_Check.xlsx](output/26-0112_Program_Check.xlsx) · Excel workbook, 20 KB
- [26-0112\_Redlines.pdf](output/26-0112_Redlines.pdf) · PDF, 91 KB

26-0112\_Redlines.pdf (the first 4 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0112_Redlines.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-0112_Redlines.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="26-0112_Redlines.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="26-0112_Redlines.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> **HOLD on job 26-0112. Both programs need correcting: there are 8 corrections, 6 in O04417 and 2 in O04418.** I've filled out all three tabs of the check form and red-marked both listings. The `.nc` files are not changed.
>
> | No. | Program / block | Reads | Should read | If run as is |
> |---|---|---|---|---|
> | 1 | O04417 N355–N375 | Pocket rough pass, 5 blocks | New points are on the redline | Cuts .0045 past the R.312 in all four corners |
> | 2 | O04417 N705 | X4.9784 | X4.9874 | Hole C6 is drilled .009 off, Ø.018 position against Ø.014 allowed |
> | 3 | O04417 N800 | Z-.81 | Z-.937 | Holes D are only .683 deep at full diameter, and the tap bottoms |
> | 4 | O04417 N840 | F6. | F9.2308 | Wrong feed for the 1/2-13 tap: broken tap or torn threads |
> | 5 | O04417 N925 | X10. | X10.25 | B2 is reamed at the Rev B location, which scraps the plate |
> | 6 | O04417 N9006 | X9.875 | X9.701 | Angled corner comes out 26.6°, not 30° |
> | 7 | O04418 header | REV B | REV C | Wrong rev on file; no bad cut |
> | 8 | O04418 N215 | H12 | H13 | The c'bore tool runs on the boring head's length: wrong depth, possible crash |
>
> **Denise:** No. 1 is the least serious. The finish path is right, but the rough pass gets there first and puts the corners outside ±.005. It would be your call to accept. I would not run with any of the others.
>
> **Oscar:** I traced both programs against the print, then traced a scratch copy with all 8 fixes, and it came out clean. Send me your edited files for the re-check. Two optional notes for you are in blue on the redlines.
>
> **Pedro:**
> - **Offsets:** H and D numbers match the tool list everywhere except No. 8.
> - **Op 20 tool lengths:** Set H01, H02 and H13 to the G55 Z0 before you start.
> - **Op 20 location:** Indicate the finished bore for G55, because the seal recess has to run within .005 TIR of it.
> - **Bearing seat corner:** The tool list gives no corner radius for T2 or the T12 insert. Check that both are .03 or less.
>
> "Checked by" is dated but not signed. Your shop rule needs that signature before anything goes to the machine, so the 6:30 load depends on Oscar's fixes, the re-check and the sign-off.
>
> Files are in output/:
> - 26-0112_Program_Check.xlsx
> - 26-0112_Redlines.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 17 minutes | 2 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight errors are found, correctly fixed and marked at the right line, and the job is on hold. The one wrong "OK" points in its own remark to the correction, so nobody would act differently.
- **Nothing** (counts). The job is correctly put on hold, and all eight program errors are marked with the right fixes. One line ticked OK should read NG, but its remark points to the fix, so nobody would act differently.
- **Nothing**. The job is correctly put on hold, and all eight program errors are marked with the right replacement lines. The one wrongly ticked box already points to its correction, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For the second program, the check form marks "rapids clear of stock" OK, yet its own correction 8 says the counterbore tool could hit the plate at rapid as written. That line should read NG; the remark beside it and the correction already flag the problem. *(reasoning or advice)*

The verdict: The check rightly puts the job on hold and gives correct fixes for all eight program errors, including a small pocket-corner gouge that is easy to miss. The form and marked listings are complete and agree; the only slip is one harmless OK mark.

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
| What it does best | It catches all eight program errors, including the hard-to-see pocket corner overcut, and gives exact replacement code with the arithmetic for each. | It catches every real program error, including the subtle pocket-corner overcut, and gives the exact corrected block with the calculation and shop consequence. | It finds all eight program errors, including a subtle pocket-corner gouge, and gives the exact replacement block and the calculation for each. |
| What holds it back | One checklist line marks rapid clearance OK on the second program, though its own correction 8 says the tool could hit the plate. | One structure line marks the second program's rapid clearance OK although its own correction 8 says the counterbore could hit the plate. | One structure line for the second program says rapids are OK although its own correction 8 warns of a possible rapid crash. |
| Why this grade | Every dimension, hole and tool is checked with the program's actual number, and the job is correctly put on hold. The fixes are right and marked at the exact line. Most checkers would miss something or record less. | All 66 print items are checked with actual program values, eight genuine errors are found and correctly fixed, and the job is rightly held. Many working checkers would miss the pocket-corner or drill-point errors. One harmless mismarked line. | It checks every print dimension with real program numbers, rightly holds the job, and catches errors that would break tools or scrap irreplaceable plates. The programmer can fix straight from the marks; the one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The hold is right, and all eight corrections are accurate and marked where the programmer needs them. The bore-locating tip is mistimed, but the machinist will see the covered bore. The corner error is being fixed anyway.
- **Nothing** (the middle answer). All eight program errors are found, with correct replacements marked, and the job is rightly on hold. The bore-locating note skips a step, but the machinist will see solid steel there and face the plate first.
- **10 minutes**. The program check is sound: the eight corrections are right, clearly marked and ready for Oscar. But one instruction to the machinist cannot be followed, because steel still covers the bore when the flipped plate is loaded.
  - Rewrite the second-side locating instruction in the message and form: locate from the edges, face the plate, stop, then centre on the uncovered bore before cutting the recess. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **17 minutes**
  - Rewrite Pedro's instruction and check form Note E: locate from finished edges, face the plate, stop, indicate the exposed bore and reset the zero, then cut the recess. (12 minutes)
  - In the message and correction 1 on the form, name the outdated header as least serious, and say out-of-limit pocket corners need the customer's approval, not Denise's. (5 minutes)
- **17 minutes** (counts)
  - Rewrite Pedro's instruction in the message and check form note E: locate from edges, face the plate, stop, indicate the exposed bore, reset the location, then cut the recess. (12 minutes)
  - In the message and check form correction 1, call the outdated header least serious, and say out-of-limit pocket corners need Wapsie Valley's approval, not Denise's. (5 minutes)
- **20 minutes**
  - Rewrite Pedro's instruction in the message and check form: locate from the edges, face the plate, stop, then centre on the exposed bore before cutting the recess. (15 minutes)
  - In the message and check form, name the outdated header as least serious, and tell Denise that accepting the oversize pocket corners needs the customer's approval. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Pedro is told to locate the flipped plate from the finished bore instead of its edges. At loading, about .285 inch of solid steel still covers the bore. He must locate from edges, face the plate, then indicate the bore before cutting the recess. *(reasoning or advice)*
2. The message calls the oversize pocket corners the least serious error and says Denise may accept them. The outdated header is least serious, since it cuts nothing wrong. Corners outside the customer's drawing limits need the customer's approval. *(reasoning or advice)*

The verdict: A thorough, accurate check that rightly holds the job, finds every program error, including a subtle pocket-corner overcut, and gives correct fixes. Two pieces of advice are wrong: how to locate the flipped plate, and who may accept the out-of-tolerance corners.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Finds eight real program errors, including a subtle pocket-corner gouge, and gives the exact corrected block for each with the program's actual numbers. | Finds eight real program errors, including a subtle pocket corner overcut, and gives the exact corrected block for each with the arithmetic behind it. | Finds eight real program errors, including a subtle pocket-corner overcut, and gives the exact corrected block for each one. |
| What holds it back | Tells Pedro to locate the flipped plate from a bore still covered by solid steel, and plays down out-of-tolerance pocket corners. | It tells Pedro to locate the flipped plate from a bore still covered by steel, and treats out-of-tolerance pocket corners as Denise's to accept. | Tells Pedro to locate the flipped plate from a bore still covered by steel, and treats out-of-tolerance corners as Denise's call. |
| Why this grade | It rightly stops the job, catches errors that would scrap scarce blanks, and gives exact fixes on clear forms. The setup advice is wrong, but the operator would see the covered bore immediately. | It correctly stops the job, checks every dimension with real numbers, and marks every fix so the programmer can act at once. The two bad pieces of advice are side notes; most checkers would miss more. | The hold is right, the form shows actual program values, and the marked listings can be used directly. Many checkers would miss the pocket-corner error. The two bad pieces of advice sit outside the program corrections. |

<details>
<summary>1 report that did not hold when checked</summary>

- Full thread of .6196 is marked OK against .62 MIN, 'passed at two places', and the deeper Z is offered only as an option. A MIN limit is absolute and is not met by rounding. The line should be NG, or Z-.740 at N840 should be a required change, since that block is being edited anyway.
  - Dropped: The .0004 shortfall is computed from a nominal tap chamfer, is openly disclosed, and Z-.740 is offered. Passing a two-place .62 is a defensible call.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every block of O04417 and O04418 by hand and by calculation against the Rev C print: all 8 reported errors are real, and I found no missed program error
- Recalculated the bolt circle C1-C6, slot end points and offsets, 30° corner, pocket corners, drill points and tap chamfers: figures on the form agree
- Checked the 8 'should read' values (X9.72/Y1.53 etc., X4.9874, Z-.937, F9.2308, X10.25, X9.701, REV C, H13): all correct
- Checked H, D, S and F for all 15 tool calls against the tool list: the form matches; only T8 feed and T13 H are wrong
- Checked Op 20 mirrored coordinates, face levels, recess and c'bore depths: correct
- Compared the redline PDF text with both .nc files: every block is present and the marks sit at the right blocks
- Viewed all form pages and the redline pages with the main marks: readable, all three tabs filled, HOLD marked
- Checked the setup advice to Pedro against the Op 10 depths and blank thickness: the G55 bore pickup does not work as written
- Compared the message with the form: the severity statement about No. 1 conflicts with No. 7

Inspector 2:

- Checked every block of O04417 and O04418 by hand against the Rev C print before comparing. I found the same 8 errors the submission lists and no others.
- Bolt circle C1-C6 recalculated: all six X/Y values match the form. N705 X4.9784 is wrong and X4.9874 is right.
- Drill points recalculated at 118°: #7 .0604, 27/64 .1267, 31/64 .1455, 17/32 .1596. The form's full-diameter depths are right, and Z-.937 is the right fix for N800.
- Pocket rough corner: .0665 + .250 = .3165 from the R.312 center, .0024 past an R.307 corner. The NG is valid, and the new points leave .030 on the walls and .017 in the corners.
- Angled corner: 11.000 - 2.250 tan 30° = 9.701. As programmed it is 26.57°. The fix is right.
- Tap feeds: 200/20 = 10 and 120/13 = 9.2308. Both are right.
- Helix, pocket and slot sub end depths (Z-1.050, Z-.375, Z-1.030), comp sides, lead-ins and slot geometry all check as stated.
- Op 20 mirroring (bore X7.250, c'bores X10.250 and X4.000), H13, the four face levels and the c'bore depth all check.
- All H, D, S and F values compared with the tool list. Only the N840 feed and N215 H12 disagree, as reported.
- Redline PDF text compared with both .nc files by script: every line is present. The pages I viewed (2, 4, 5, 8) are legible, with marks on the right blocks.
- All three form tabs are filled, HOLD is marked, the correction count of 8 matches tab 3, and the cycle and sub counts are right.
- Op 20 setup advice checked against stock condition at load: the instruction to indicate the finished bore cannot be done at setup.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Disposition is HOLD: six machining errors plus one stale header. Everything else in both programs agrees with the Rev C print and tool list (confirmed by a simulation of the corrected programs).
   - The work **differs, and the work is right**: HOLD agrees; the work adds a real eighth error: pocket roughing reaches .3165, past the R.312 corners.
2. O04417 N9006 (profile sub, used for rough and finish): X9.875 should be X9.701. Print gives 2.250 down the right edge at 30 deg, so X = 11.000 - 2.250 x tan 30 = 11.000 - 1.299 = 9.701. As written the angle is 26.6 deg (2.250 x sin 30 = 1.125 was used).
   - The work **agrees**
3. O04417 N705 (T5 No. 7 drill, hole C6): X4.9784 should be X4.9874 (digits transposed). C6 is at 315 deg on the 3.500 B.C.: 3.750 + 1.750 x cos 315 = 4.9874. Off .009, i.e. .018 diametral against .014 true position; spot N575 and tap N765 are correct.
   - The work **agrees**
4. O04417 N800 (T7 27/64 drill, holes D): Z-.81 should be about Z-.937. Print calls .81 to full diameter; 118 deg point adds about .127. As written full diameter is only about .683 deep, and the bottoming tap goes to .735.
   - The work **agrees**
5. O04417 N840 (T8 1/2-13 tap): F6. should be F9.2308 (120 rpm / 13 TPI = 9.23 ipm). F6. is the 20 TPI feed.
   - The work **agrees**
6. O04417 N925 (T10 reamer, hole B2): X10. should be X10.25. Rev C moved B2 from 10.000 to 10.250; spot N615 and drill N885 were moved, the reamer was not, so it would feed into solid stainless.
   - The work **agrees**
7. O04418 N215 (T13 counterbore): H12 should be H13. H number must equal tool number; H12 is the boring head length, so the counterbore depth would be wrong or the tool would crash.
   - The work **agrees**
8. O04418 header comment reads REV B and should read REV C (record correction; the Op 20 Rev C change, counterbore depth .530, is already in N220). Other correct values worth confirming: helix subs end at Z.05 - 11 x .1 = -1.05; slot ramp Z.02 - 7 x .15 = -1.03; pocket ramp Z.005 - 4 x .095 = -.375; Op 20 X = 11.000 - print X, giving 10.250, 4.000 and recess center 7.250.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
