# Program a two-op CNC lathe shaft

[All jobs](../../../README.md) › [Production](../../README.md) › [Machinists](../README.md) › everyday assignment for O\*NET task 3110

> **O\*NET task:** Program computers or electronic instruments, such as numerically controlled machine tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two finished Haas lathe programs, one per end, for a feed roll stub shaft and fill in the shop's setup sheet for both operations. |
|:---|:---|
| Employer (invented) | Blue Valley Mill & Roll Service, Kansas City, MO |
| To hand over | Two G-code programs (.nc) and an Excel setup sheet workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#shop-floor**, Thursday, October 15, 2026
>
> **Rosa Parker** 9:42 AM  
> Marcus, got a sec? need the ST-20 programs for WO 26-1187, the feed roll stub shafts for Plains Crown. Always ran these on the manual lathe before so there's nothing to start from
>
> **Rosa Parker** 9:43 AM  
> two ops, roll end then flip and do the drive end. Routing + program numbers are on the traveler. Print is rev C, Benjamin added the ring groove last month. Bar's already sawed
>
> **Rosa Parker** 9:44 AM  
> keyway and grind are their own ops, don't worry about those
>
> **Hassan Baker** 9:51 AM  
> leave my stock on the bearing journal like the traveler says. And last batch the lead chamfer was about gone by the time I ground to size, so watch that
>
> **Rosa Parker** 10:06 AM  
> ^ yes. Sorry, between meetings. Sergio's loading this first thing Monday and I'm in Salina all day so he can't be chasing either of us. He should be able to set up off the sheet, touch off and go
>
> **Rosa Parker** 10:07 AM  
> use what's in the turret, list is from this morning. Not buying tools for 12 pcs and don't pull the boring bar, Josiah still needs it
>
> **Rosa Parker** 10:08 AM  
> Peter's standard is in there plus his O02954 pin program, follow that for format. Blank setup sheet too
>
> **Rosa Parker** 10:15 AM  
> so what I need back by end of day Friday:
> - O03420.nc and O03421.nc, finished, ready to load
> - setup sheet on our form, one xlsx, a tab for each op
>
> gotta run, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BV-3318-04\_RevC\_stub\_shaft.pdf](inputs/BV-3318-04_RevC_stub_shaft.pdf) · PDF, 37 KB
- [BV-F12\_setup\_sheet\_blank.xlsx](inputs/BV-F12_setup_sheet_blank.xlsx) · Excel workbook, 7 KB
- [BV-S07\_ST20\_programming\_standard.docx](inputs/BV-S07_ST20_programming_standard.docx) · Word document, 38 KB
- [O02954.nc](inputs/O02954.nc) · machine code (G-code), 1 KB
- [ST20\_turret\_10-15-26.xlsx](inputs/ST20_turret_10-15-26.xlsx) · Excel workbook, 9 KB
- [WO\_26-1187\_traveler.pdf](inputs/WO_26-1187_traveler.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BV-3318-04\_WO26-1187\_setup\_sheets.xlsx](output/BV-3318-04_WO26-1187_setup_sheets.xlsx) · Excel workbook, 15 KB
- [O03420.nc](output/O03420.nc) · machine code (G-code), 2 KB
- [O03421.nc](output/O03421.nc) · machine code (G-code), 3 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosa, both programs and the setup sheet are done. Neither program has been run on the machine. I checked the tool paths, sizes and clearances with a cut simulation on my computer, not on the Haas. The sheet has Sergio run graphics first, then the setup piece in single block.
>
> **How it's set up**
> - **Op 20:** hard jaws, 1.50 grip, saw-cut end on the spindle stop. Each part comes off 9.600 long, which leaves .100 to face in op 30. The collar is turned past its full length.
> - **Op 30:** new soft jaws, bored 1.750 x 1.30 deep, with a step for the taper-side collar face. The rest is bored 1.56 through so the taper hangs free. Tailstock comes up after the center is in.
> - **Tools:** everything comes from this morning's turret list. Josiah's boring bar stays put. Sergio can bore the soft jaws with it where it sits, as long as the insert and offsets aren't touched.
>
> **Hassan:** the journal is programmed at 1.393, the middle of your 1.391 / 1.395. The lead chamfer is cut .037 deep so it finishes at .030 x 45° once you grind to size.
>
> **Before Monday**
> - **Ring groove width (.063 / .068):** nothing on the crib list measures it. Sergio needs a feeler stack, and the sheet tells him to mic the .065 insert first.
> - **Other items not on the crib list:** he also needs an indicator and a .0015 shim.
>
> **For Sergio to watch, all on the sheet**
> - **Live center:** the roughing and finishing tools pass within about .05 a side of it at the thread chamfer.
> - **Threading insert:** its edge stops .033 short of the seat shoulder, so its Z touch-off matters.
> - **Work stop (T12):** I don't have its length. He needs to check it against the chuck on the dry run.
>
> **My calls**
> - The grind center in the roll end is cut last, so there's no tap burr on it.
> - I added check lines to the op 30 tab because the form didn't have enough for every size.
> - Relief and ring groove edges get broken at the bench in op 45.
> - Cycle times, about 3.5 and 5.5 minutes, are calculated, not timed.
> - The programs and sheet say "Marcus" with 10-15-26. Add a last name if you want it to match Peter's.
>
> Files are in output/:
> - O03420.nc
> - O03421.nc
> - BV-3318-04_WO26-1187_setup_sheets.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the drawing, the traveler and the shop standard, including grinding stock and the deeper chamfer. The setup sheet gives the operator everything needed to load, check the first piece and run without calling anyone.
- **Nothing** (counts). Both machine programs match the drawing and shop rules, leave the grinder his metal, and protect the chamfer he worried about. The setup sheets tell the operator everything he needs, including normal first-piece checks.
- **Nothing**. Both programs cut every size to the drawing and traveler, leave the grinder's stock, protect the lead chamfer and follow shop rules. The setup sheets give the operator what he needs, with normal first-piece checks.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both lathe programs match the drawing, the job traveler and the shop standard, including the extra grinding stock and the deeper lead chamfer. The setup sheets give the operator what he needs to run the job alone. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Both programs check out against print, traveler and shop standard, including the deepened journal chamfer that still measures .03 after grinding. | Both programs cut to the right sizes, including a deepened lead chamfer that still measures .03 after grinding, and the setup sheet anticipates the operator's questions. | Every coordinate I checked works out, including the deeper lead chamfer that still leaves .03 after the journal is ground to size. |
| What holds it back | The setup sheet notes are dense, so the operator must read closely to pick out the critical setup points. | The setup sheet is dense, with small text and long notes that the operator must read carefully at the machine. | The setup sheets are dense, with long notes packed into small boxes that an operator must read carefully at the machine. |
| Why this grade | The cutting positions, depths and clearances I worked through are right, and the known traps are handled. The setup sheet lets the operator work alone, with fuller checks and warnings than most machinists would write down. | The programs follow the shop standard, use only tools already loaded, and handle the grinding stock, chamfer and groove positions correctly. The setup sheet lets the operator work alone, with fuller checks and warnings than most machinists would write. | Both programs follow the shop standard, hit the print and traveler sizes, and stay clear of the jaws and tailstock. The setup sheets let the operator run alone, with fuller checks and restart warnings than most machinists would write. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Programs match the drawing, traveler and shop standard, and the operator can set up from the sheet. The loose groove check changes nothing: correct limits sit beside it, and the cutter that sets the width is measured first.
- **Nothing** (counts). Both programs match the drawing, traveler, tool list and shop standard, and the operator can set up from the sheet. The groove gauge note is .001 loose, but correct limits sit beside it and a measured fixed-width cutter sets the width.
- **Nothing**. Both programs match the drawing and shop rules, and the setup sheet is complete. The loose groove-width note sits beside the correct limits, and the cutter, measured beforehand, sets that width, so parts would come out the same.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The setup sheet checks the snap ring groove width with ".063 goes, .069 does not". The drawing's maximum is .068, so a groove slightly too wide could pass. The upper check should hold it to .068. *(fact or figure)*

The verdict: Both lathe programs match the drawing, the job routing and the shop's standard, and the setup sheets are complete enough to work from alone. The one slip is a groove-width check that is .001 inch too loose at the top.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | Both programs hit every print and traveler size, leave the grind stock, and cut the lead chamfer deep so it survives grinding. | Both programs cut every feature at the right size and position, including grinding stock and a lead chamfer that survives the grind. | Both programs match the print, traveler and shop standard, including the lead chamfer cut deep so it survives Hassan's grinding. |
| What holds it back | The ring groove width check uses .069 as the no-go when the print maximum is .068, and the sheet's notes are dense. | The ring groove width check says ".069 does not" go, though the print maximum is .068, and the operator notes are dense. | The groove width check uses .069 as the no-go when the print maximum is .068, and the notes are dense for an operator. |
| Why this grade | The programs follow the shop standard with correct sizes and safe tailstock handling. The setup sheet lets the operator work alone and flags missing gages and tight clearances. The only confirmed slip is a minor gage limit. | The programs follow the shop's standard and the numbers check out against the drawing. The setup sheet lets the operator work alone and warns him of the tight spots. The only slip is a minor gauge check. | Both programs are complete and correctly sized, and respect every request about tools, grinding stock and format. The setup sheet lets the operator work alone and warns of tight clearances. The only confirmed slip is minor. |

<details>
<summary>1 report that did not hold when checked</summary>

- Neither tab lists or mentions print note 3, taper .002 TIR max to journal A. The OP 30 tab does list the matching .002 TIR requirement for the seat. The taper runout should also be a check line, or at least a note that it is verified after grind.
  - Dropped: The standard asks for sizes each op makes. Journal A does not exist in op 20, and the taper is inside the jaws in op 30.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out both programs' profiles from print Rev C and the traveler: taper 1.375 to 1.500 over 2.000, collar, seat 1.2495, journal 1.393, thread OD .9925 and all shoulders are at the right Z. No errors.
- Journal lead chamfer: 1.3184 at the shoulder leaves .030 x 45 at 1.3784 ground. Correct.
- Hole work: drill point Z-1.467, csk Z-.3811 for .560 dia, center drill Z-.3715 for .400 dia, tap feed .076923. All correct.
- Groove positions from the chuck-side edge: ring groove near wall .6775 from the collar face, reliefs .188 and .125 wide. All correct.
- Thread: K.0498, F.083333 and Z-1.4 leave the insert edge .033 off the seat shoulder; 13 passes from D.014. Correct.
- Workholding: 5.90 stop plus 3.79 stickout equals 9.69. Op 30 jaw step is at Z-7.50 and jaw face at Z-6.20, with .15 left to the jaws on the last cut in both ops. Correct.
- Speeds and feeds against the 1144 row and the rpm caps (2500 chuck, 2000 tailstock): all match.
- Programs against standard BV-S07: header, homing order, safe line, G96/G97 switching, nose radius comp, dwells, M05/M00/M21 and M22 placement. No fault found.
- Rough check of roughing time in both ops: the stated 3.5 and 5.5 minute cycles are plausible.
- Setup sheets against the blank form, print limits, turret list and gage list, plus all page images: complete and readable. One gage limit is wrong.

Inspector 2:

- Op 20 taper: .750/ft back from 1.5000 at Z-2.000 gives 1.3788 at Z-.06, as programmed. The chamfer lead-in is a true 45° from Z.1, and comp is on.
- Op 20 hole: drill point allowance .087 gives Z-1.467. Tap at Z-1.280 leaves .10. Csk (.56-.12)/2/tan30 = .3811. All match the program.
- Op 20 holding: 9.69 bar, stop at 5.90, Z0 3.70 from the jaws and last cut Z-3.55 leave .15 to the jaws. Parts come off 9.600. All consistent.
- Op 30 lengths: shoulders at Z-1.5, -4.5 and -6.0, jaw step at -7.5 and jaw face at -6.2 all agree with the print. The last cut clears the jaws by .15.
- Journal and lead chamfer: 1.393 is mid-limit. The chamfer starts at 1.3184 dia, which leaves .030 x 45° at 1.3784 ground. Correct.
- Reliefs and ring groove: T03 covers Z-1.312 to -1.500 and Z-5.875 to -6.000. The T05 near wall is .6775 from the collar face. Both match details A, B and C.
- Thread: G76 values give 13 passes, and the pitch dia works out near .941. The insert edge at Z-1.467 is .033 off the shoulder. M24/M23 use is correct.
- Center drill: .1875 pilot plus the cone to .40 dia = .3715 deep, as programmed.
- Speeds and feeds checked against the 1144 row, and rpm limits of 2500, 2000 and 1500. All in line with the shop chart and standard.
- Programming standard: header, home moves, safe line, Z-then-X approach, G96/G97 changes, M01, M05/M00/M21 and M22 before M30 all followed.
- Live center: point and body clearances recalculated. The body sits about 1.9 off the face. T01 clears the .75 point by about .05 a side and T02 by about .04.
- Setup sheet limits, programmed sizes, tools and gages compared with the print, traveler and turret list. All listed values agree.
- Setup sheet coverage of print requirements: taper runout to journal A is not listed on either tab.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Op 20 taper: X1.375 theoretical at Z0 to X1.500 at Z-2.000 (.750 in/ft x 2.000/12 = .125 on diameter). With the .06 x 45 chamfer, about X1.2588 at Z0 to X1.3788 at Z-.06, then a straight line to X1.500 Z-2.000, finished with G42 and T02 tip direction 3.
   - The work **agrees**
2. Op 20 collar: X1.750 with .03 x 45 chamfer starting at X1.690 on the Z-2.000 face; OD must run past Z-3.500 (about Z-3.55), since it is the soft-jaw surface in op 30. That needs stickout of at least about 3.65 from the finished face plus face stock, keeping .10 to the jaws.
   - The work **agrees**
3. Op 20 hole, T06/T07/T09/T08: 27/64 drill with 135 degree point to about Z-1.467 (1.38 full diameter + .087 point). 60 degree countersink to dia .56 with a .12 nose flat touched off on the flat: Z-.381 ((.56-.12)/2/tan30). Tap 1/2-13 at F.0769 (1/13), about 230 rpm (30 SFM), deeper than Z-1.00 by the tap lead but short of the full-diameter bottom, about Z-1.15 to Z-1.25.
   - The work **differs, and the work is right**: Only tap depth differs: Z-1.28 leaves .10 to the drill's full-diameter bottom and better assures 1.00 full thread.
4. Op 30 center drill #5 to dia .40: Z-.3715 (.1875 pilot + (.40-.1875)/2/tan30); .354 to .389 covers the tolerance. Done with tailstock back, then M05, M00, M21; M22 before M30; speed clamp 2000 rpm (2500 in op 20).
   - The work **agrees**
5. Op 30 profile from the drive-end face (middle of tolerance): thread OD X.9925 with .08 chamfer; seat X1.2495 from Z-1.500 to Z-4.500 with .03 chamfer; journal X1.393 (traveler 1.391/1.395, not the 1.3784 print size) from Z-4.500 to Z-6.000; collar face at Z-6.000, X1.690 to X1.750 at Z-6.03.
   - The work **agrees**
6. Journal lead chamfer enlarged for grind stock: start at X1.318 at Z-4.500 and reach X1.393 at about Z-4.5375, so .03 x 45 remains after grinding to 1.3784 (.03 + (1.393-1.3784)/2 = .0373).
   - The work **agrees**
7. Op 30 grooves with Z set on the chuck-side edge: thread relief X.870 with .125 tool in two plunges, Z-1.500 and Z-1.437; journal undercut X1.340 at Z-6.000; ring groove X1.294 with .065 tool at Z-5.325 down to about Z-5.320 (.675/.680 from collar face at Z-6.000).
   - The work **agrees**
8. Thread 1.000-12 UNF-2A: F.083333, G97 about 1500 rpm (400 SFM), root about X.890 to X.896 (depth about .0511 per side), ending in the relief near Z-1.40 to Z-1.43 so the insert edge (.067 from point) clears the seat face at Z-1.500; size confirmed by P.D. .9382/.9441 or go/no-go rings.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
