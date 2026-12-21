# Write CNC programs for a drive housing

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › demanding assignment for O\*NET task 11956

> **O\*NET task:** Write simple programs for computer-controlled machine tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the machine programs, setup sheet and cover note a small shop needs to mill 24 two-sided aluminum sensor housings on its old machining center. |
|:---|:---|
| Employer (invented) | Agassiz State University, Manufacturing Extension Shop, Fargo, ND |
| To hand over | Two plain-text .nc programs, a PDF setup sheet and a Word note of up to two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **10 minutes**, so 99% of a person's time is saved (three judges: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Walsh, Sheyenne Sampler Works, Casselton  
> **To:** Tuan Choi, Manufacturing Extension Shop, Agassiz State University, Fargo (tuan.choi@agassizstate.edu)  
> **Cc:** Ruth Contreras (ruth.contreras@agassizstate.edu)  
> **Date:** Thursday, March 12, 2026  
> **Subject:** programs for our drive housing (finally!)
>
> Hi Tuan,
>
> Ruth said you're the one to ask and that the extension agreement covers it. Duane retired on us and nobody here writes code, so could you write the programs for our drive housing, SS-4417-2 Rev C? It runs here on our old VF-2, not at your place. I need 24. Cheyenne and Richard already squared up 26 blanks on the manual mill and the sheet with their sizes is attached.
>
> Attached is everything I could find: Nick's print (PDF and the DXF), the sheet for the sensor module that drops in the pocket, Duane's notes on the machine, what's in the tool crib, one of Duane's old programs, and the hard coat quote from Olga. What's in the crib is what we've got. There's no time to order anything.
>
> Oh, and Richard has two vises bolted on the table already. He'd love to load both and have a finished housing come off every time he hits the green button. Set it up that way if it works.
>
> What I need back:
>
> - the programs, ready to load, plain text .nc files, one for each clamping
> - a setup sheet, PDF, that Richard can tape to the machine door. He'll be running it alone, so tools, offsets, how it sits in the vise, where zero is, what to check and what it should measure
> - a note to me, Word, two pages tops, with anything you had to decide or change and anything I need to okay before he cuts
>
> The coating truck comes Friday the 27th, so Richard wants to start Monday the 23rd. I'm at the elevator show in Minot and then at my sister's and won't really be reachable, so use your judgment and put it in the note. I'll read it Sunday night before he starts.
>
> These are the ones for the Hillsboro and Mayville elevators, harvest before last they ate three of the old cast ones, long story.
>
> Thank you thank you. I owe you lunch.
>
> Julia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dakota\_Hardcoat\_Quote\_26-0318.pdf](inputs/Dakota_Hardcoat_Quote_26-0318.pdf) · PDF, 4 KB
- [O04102.nc](inputs/O04102.nc) · machine code (G-code), 1 KB
- [SM-210\_Module\_Outline.pdf](inputs/SM-210_Module_Outline.pdf) · PDF, 31 KB
- [SS-4417-2\_RevC.dxf](inputs/SS-4417-2_RevC.dxf) · CAD drawing (DXF), 40 KB
- [SS-4417-2\_RevC\_Drive\_Housing.pdf](inputs/SS-4417-2_RevC_Drive_Housing.pdf) · PDF, 47 KB
- [VF-2\_notes\_Duane.docx](inputs/VF-2_notes_Duane.docx) · Word document, 38 KB
- [VF2\_tool\_crib\_March.xlsx](inputs/VF2_tool_crib_March.xlsx) · Excel workbook, 10 KB
- [blank\_check\_2026-03-09.csv](inputs/blank_check_2026-03-09.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Julia\_SS-4417-2.docx](output/Note_to_Julia_SS-4417-2.docx) · Word document, 39 KB
- [O04171.nc](output/O04171.nc) · machine code (G-code), 6 KB
- [O04172.nc](output/O04172.nc) · machine code (G-code), 2 KB
- [SS-4417-2\_RevC\_Setup\_Sheet.pdf](output/SS-4417-2_RevC_Setup_Sheet.pdf) · PDF, 21 KB

SS-4417-2\_RevC\_Setup\_Sheet.pdf (the first 1 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SS-4417-2_RevC_Setup_Sheet.pdf, page 1" width="300"></a>

Note\_to\_Julia\_SS-4417-2.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Julia_SS-4417-2.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> Your two programs, Richard's setup sheet and the note to you are ready. I checked the programs on a computer against Nick's drawing, but they have not run on a machine. Richard starts with blank 17 as a practice piece, then checks one good part per side before running pairs.
>
> **Please settle these before he cuts a good part:**
> 1. **Pocket corners: is R.200 okay instead of the print's R.125?** Nothing in your crib can cut R.125 that deep. The sensor module still drops in with about .010 clearance all around.
> 2. **Can someone call Olga Monday morning?** Ask whether the .0020 coating grows the part .0010 per surface. Every bearing seat, hole and thread is sized on that, and a coated part can't be redone without losing size.
>
> **What else you should know:**
> - **One finished housing per green button doesn't work.** The two bearing seats are different sizes and you have one boring head, which takes about 30 minutes to reset. Instead, both vises run side A two at a time. He resets once, then runs side B the same way. That still averages about one housing per cycle.
> - **Parts will look wrong before coating, and that's correct.** The bearings will be loose and the NO-GO thread gages will go in. Richard's sheet gives him the numbers to hit, so he shouldn't adjust toward the print.
> - **Blank 17 can't be a good part.** It's too thin and may be a different metal. That leaves 25 blanks for 24 housings, so you have one spare.
> - **Friday's truck is doable but tight.** I estimate about 12 hours for side A and 7 for side B, plus setup on Monday. If it slips, ask Olga about Tuesday the 31st.
>
> The note covers the tool and thread choices, plus one small coating question that won't hold up cutting.
>
> Files are in output/:
> - O04171.nc (side A, first clamping)
> - O04172.nc (side B, second clamping)
> - SS-4417-2_RevC_Setup_Sheet.pdf (4 pages, for the machine door)
> - Note_to_Julia_SS-4417-2.docx (2 pages)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The programs, sizes and instructions hold up and suit this shop's machine and tools. One expected setting on the operator's sheet is wrong and could stop him, or leave threads too tight after coating, which cannot be undone.
  - On page 4 of the setup sheet, correct the expected thread cutter setting from .0900 to about .0885, re-centre the stop-and-recheck range around it, and reissue the PDF. (10 minutes)
- **10 minutes** (counts). The programs, setup and sizes hold together and the coating risk is clearly flagged. One wrong expected number on the sheet could halt an operator working alone, or leave threads too tight, so correct it first.
  - On page 4 of the setup sheet, change the expected 1/4-20 thread cutter setting from .0900 to about .0885, shift the stop-and-recheck range to centre on it, and reissue the PDF. (10 minutes)
- **15 minutes**. The programs match the drawing, machine and tools, and the note raises the right decisions. One expected setting on the setup sheet is wrong and could stop Richard, who works alone, while he is doing everything correctly.
  - On page 4 of the setup sheet, correct the expected thread cutter setting and widen its stop-and-recheck range, so Richard is not halted when his gauge steps are right. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The setup sheet says the 1/4-20 thread mill offset should end near .0900. That cuts threads too tight after coating. The sheet's own gage steps lead to about .0885, the edge of its stop-and-recheck range, so Richard could be halted for no reason. *(fact or figure)*

Slips that would do no harm:

1. The note says every hole is cut oversize to allow for coating. The four .281 mounting holes are drilled at print size with no allowance. They should finish near .279, still within the print's limits. *(fact or figure)*

The verdict: The programs, setup sheet and note are thorough and fit the machine, the print and the coating, with the key decisions clearly flagged. The one real flaw is a wrong expected setting for the thread mill, which the gage checks should catch but which could stall the operator.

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
| What it does best | Programs suit the old machine and the tools in the crib, with bores, threads and dowels correctly sized to come out right after coating. | It sizes the bearing seats, threads and dowel holes for coating, and tells Richard plainly which readings will look wrong but are right. | It sizes the critical features for coating growth and works within this old machine's limits, tool crib and memory. |
| What holds it back | The thread mill offset target of .0900 disagrees with the sheet's own gage steps, which could stop or confuse Richard while he works alone. | The expected thread mill offset of .0900 is wrong; the sheet's own steps end near .0885, the edge of its stop-and-recheck range. | The expected thread mill offset of .0900 is wrong, which could confuse Richard or leave threads tight after coating. |
| Why this grade | It catches the traps most would miss: coating growth, the unreachable pocket corner, the odd blank, and a single boring head. Richard gets clear numbers to hit. The thread offset slip would surface on the practice piece, not on good parts. | The programs suit this old machine and its tools, and avoid traps most would miss: coating growth, the odd blank, the single boring head. The thread offset slip could cause a pause, but the gage steps still lead to good threads. | The programs suit the machine and catch the traps: coating growth, bad blank, missing cutter, one boring head. Richard gets clear check numbers. One wrong expected thread offset is a real slip, but the gage steps largely catch it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The programs, sizes and setup hold up against the drawing and the machine's limits. One printed thread setting is wrong, and it could halt a novice working alone or leave threads too tight after a coating that can't be redone.
  - On page 4 of the setup sheet, correct the expected thread-cutter setting to about .0885, acceptable roughly .0873 to .0893, so Richard isn't stopped when his gage reads right. (10 minutes)
- **10 minutes** (counts). The programs, sizes and setup steps hold up, and the open decisions are clearly flagged. One wrong number range could make Richard, working alone, stop when his threads are actually right.
  - On page 4 of the setup sheet, correct the thread-cutter setting to end near .0885, with a stop range around .0870 to .0895, and reprint it. (10 minutes)
- **10 minutes**. The programs, sizes and instructions hold up and suit the shop's machine and tools. One printed range for the thread cutter is wrong and could stop Richard, working alone, when his threads are actually right.
  - On page 4 of the setup sheet, correct the expected thread-cutter setting and its stop limits to about .0873 to .0893, so a correct result does not halt Richard. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The setup sheet says the 1/4-20 thread-cutter offset should end near .0900, within .0885 to .0915. Most of that range cuts threads too tight after coating. The right setting is about .0873 to .0893, so the correct gage result may trigger a false stop. *(fact or figure)*

The verdict: The programs are sound: positions, depths, coating allowances and the two-vise plan all check out, and the note is clear about what needs approval. One setup-sheet number, the expected thread-cutter offset, is wrong and could confuse Richard, though his gage steps still lead to good threads.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It sizes every seat, hole and thread for the coating and gives Richard exact pre-coat numbers, offsets and first-part steps he can follow alone. | It sizes every bore, hole and thread for coating growth using only tools in the crib, and tells Richard exactly what to read before coating. | It sizes every bearing seat, hole and thread for the coating and gives Richard the exact pre-coat numbers to hit, so he won't "correct" good parts. |
| What holds it back | The expected thread-mill offset range is wrong, so Richard could reach the correct gage result and still be told to stop. | The expected range for the 1/4-20 thread-cutter offset is wrong, so Richard, working alone, may stop or doubt a correct setting. | The expected thread-cutter offset range on the setup sheet is wrong, so a correct thread could make Richard stop while working alone. |
| Why this grade | The programs suit this old machine and its tool crib, and the coating, two-vise and bearing-alignment traps are handled. One wrong thread-offset range may cause a needless stop, but the gage steps still lead to good threads. | Programs, door sheet and note are complete and catch the coating, tooling and single-boring-head traps many would miss. One thread offset range is wrong, but the gage steps still lead to good threads on a scrap practice piece. | The programs suit this old machine and the tools on hand, and the setup sheet and note catch nearly every trap. The wrong thread range could cost time, but the gage steps still lead to a good thread. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Hole positions, pocket, groove, channel and 10-32 circle, both programs, checked against the hole table and DXF (rotated 180° for side A, flipped for side B): all match.
- Parsed both programs through a simulator: all arcs close, subprogram calls and L counts resolve, and no rapid moves enter solid stock.
- Pre-coat sizes with .0010 growth per surface: seats 1.8529 and 1.3805, dowels .2525, thickness 1.498, groove .184 and pocket 2.252 x 1.502 all land inside the print after coating.
- 1/4-20 thread mill including single-row helix overcut: pitch diameter is about .2240 before coat and .2200 after, inside 2B. NO-GO first enters near D11 .0905, so the sheet's '.0900' end point is right.
- 10-32 taps: GH11 falls inside 2B after coating; GH3 and GH7 would be too tight. Tap leaves about .12 below it, with at least .375 full thread.
- #7 drill over the wiring channel: .108 wall before coat against the .060 minimum. The .76 depth mic reading is correct for a 118° point.
- Tool reach, flute length and depth per pass against the crib list: all within limits. Pocket corners R.200 clear the SM-210 R.188 corners by about .010.
- Work offsets Z +.565, +.440, +.498 and +.373, the .94 check height, jaw clearance and parallel heights: all correct.
- Offset correction directions on the sheet (X, Y, Z, H, D): all correct.
- Control limits: no G68, macros or rigid tap; pockets 9 and 14 unused; no tool over 20; G84 float tapping. Memory is about 9,300 characters with line ends, against 13,400 free.
- Blank list: 17 is the only unusable blank, leaving 25 for 24. The thickest blank faces off within the .08 limit and the thinnest still cleans up.
- Run time with thread mill feed taken at the tool centre: about 36 minutes per pair on side A and 10 on side B, consistent with the stated 40 and 12.
- Dates March 23, 27 and 31, 2026 fall on the stated weekdays. The note is 2 pages, and all setup sheet pages are legible with drawings in the right orientation.

Inspector 2:

- Worked out the pre-coat sizes from .0010 growth per surface. Seat A 1.8529, Seat B 1.3805, dowels .2525, thickness 1.498, groove .184 and pocket 2.252 x 1.502 all match the programs, the sheet and the note.
- Traced both programs line by line and in a simulator. Hole and feature positions match the print table and DXF, both with side A turned 180 degrees and with side B flipped. No bad arcs found.
- Checked every rapid below Z0. All are either off the part or in groove already cut. Clear.
- Checked reach, flute length and depth per pass for each tool against the crib list (1/2 EM at 1.585, 3/8 at 1.100, thread mill at .70, 1/8 groove). All within limits.
- Modelled the single-profile thread mill, including helix overcut. D11 .0900 gives a pitch diameter of about .224 before coat and .220 after, inside 2B. NO-GO first enters between D11 .0910 and .0905, so the dial-in steps land as the sheet says.
- Checked the 10-32 GH11 tap: pitch diameter .1707 to .1712 after coat, inside 2B. GH3 and GH7 would come out tight, as the note says. Drill and tap depths give .375 full thread with .12 left under the tap.
- Checked the wall over the wiring channel: #7 drill tip at .790, channel floor at .898, about .108 of wall against .060 required. OK.
- Checked the Z offsets (.565/.440 and .498/.373) from parallel height, 2.000 setter and part height. Correct. The directions given for offset corrections are also correct.
- Checked jaw, parallel and stop clearance, and that the 9/32 drill misses the 1/8 parallels. OK.
- Checked control limits: no G68, macros or rigid tapping, pockets 9 and 14 unused, H matches T, M97 and L0 used as in O04102. Files are about 9,300 characters with line ends, against 13,400 free.
- Simulated cycle time: about 41 min per pair on side A and 11 min on side B. The note says 40 and 12.
- Checked R.200 pocket corners against the SM-210's R.188: about .010 clearance at the corners, as stated.
- Checked blank 17, the count of 25 usable blanks, the dates (Fri March 27, Tue March 31) and the quote terms against inputs. All correct.
- Looked at all page images of the setup sheet and note. They are legible, the diagrams match the programs, and the note is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COAT. Total .0018-.0022, half of it outward = .0009-.0011 per surface. A bore closes .0018-.0022. Lowest safe pre-coat size = print minimum + .0022; highest = print maximum + .0018. Seat A print 1.8504-1.8514: cut 1.8526-1.8532, target 1.8529. Seat B print 1.3780-1.3790: cut 1.3802-1.3808, target 1.3805. Dowels print .2500-.2510: cut .2522-.2528, so the .2525 reamer. Groove print .177-.187: cut .179-.189, target .184; a single pass with the 3/16 end mill (.1875) is an acceptable alternative to the 1/8. Groove depth stays .104 because top face and floor both grow equally. Pocket about 2.252 x 1.502 (2.247-2.257 x 1.497-1.507 accepted), depth 1.100. Through bore about 1.202. Thickness 1.498. THREADS. Pitch diameter closes by 4 x build-up = .0036-.0044. 1/4-20 2B pitch diameter .2175-.2224, so cut .2219-.2260, target .2240, which is .0065 over basic; with a full-form cutter the major diameter is then .2500 + .0065 = .2565 (range .2544-.2585). Orbit radius = (.2565 - .180)/2 = .0383 (range .0372-.0393). 10-32 2B pitch diameter .1697-.1736, so cut .1741-.1772. Tap GH numbers are .0005 steps over basic (.1697): GH3 cuts up to .1712, GH7 .1732, GH11 .1752. Only GH11 works. #7 and #21 drills remain right because minor diameter closes only .002. 10-32 drilled about .65 to the point and tapped about Z-.45 to -.50 leaves the .10 the float holder needs. 1/4-20 DEPTH. 1.498 thick - .600 channel - .060 wall = .838 deepest drill point (.840 if figured from 1.500 is acceptable). The #7 118-degree point is .060 long, so full diameter can reach .778. Example: drill Z-.785 (full diameter to .725, wall left .113), thread mill end starts Z-.700, 15 turns at .050. A plug tap would need .625 + .15 to .25 lead + .10 overrun + .06 point = .94 to 1.04. POCKET CORNER. Nominal gap .010 per side. With module corner R.188 its arc center sits .198 from each wall; a pocket corner R.200 has its center at .200, and the module reaches .191 from it, inside .200, so it clears by about .009. Worst-case tolerances still clear up to about R.205. Dog-bone reliefs with the 3/8 tool are acceptable if disclosed and approved. Z PLAN. Example: first side Z0 = 1.550 above the parallels; good blanks (1.612-1.643) stand .062-.093 high and need two facing passes; about .052 is left for the second side. Second side sits on finished face A, Z0 = 1.498 above the parallels. Any split that cleans both faces is fine. Blank 17 at 1.541 would not clean up with this split and its note says it may be different stock, while the coater wants one alloy per load; 25 good blanks remain for 24 parts. Other ways to hold thickness, such as resetting Z per part from a measured blank, are acceptable if stated. SECOND SIDE. From bore center, end-for-end flip: X = 1.625 - print X, Y = print Y - 2.000. Front-to-back flip: X = print X - 1.625, Y = 2.000 - print Y. Channel with 1/2 end mill: slot centers at 1.250 and 2.700 from the bore in X and 1.400 in Y. If zero is restated to a corner, convert before judging. PROGRAM SIZE. A full pair of programs using subprograms was checked by simulation at about 4,500 and 1,600 characters with no gouges or rapid collisions, so 13,400 is generous. JUDGING ORDER. Boring with G76, G85, G86 or G89 is acceptable. Cutter compensation (G41) or tool-center paths are both acceptable. Side B first is acceptable only if the through bore and the second seat pickup follow the same logic. Tool numbers are free choice except pockets 9 and 14. Program count may exceed two only if more than two clampings are used. If the note also suggests gage-checking a coated sample or asking the coater about plugging threads, treat it as a bonus remark, not a requirement.
   - The work **differs, and the work is wrong**: Everything else agrees; thread-mill offset "near .0900" gives .2205 pitch diameter, below the .2219 needed before coating.

</details>

<details>
<summary>Complications built into the files</summary>

- Hard coat growth. The print (notes 2, 3) says sizes apply after a .0020 coat and the quote gives .0018-.0022 total thickness, but nobody says how much size changes. A professional knows about half of a hard coat builds outward: .001 per surface, so bores and slots close by .002, thickness grows .002, thread pitch diameter closes by four times the build-up (.004), and depths between two coated faces that face the same way do not change.
- Blind 1/4-20 holes over the wiring channel. The print needs .625 full thread and a .060 wall; channel depth leaves a deepest drill point of .838. The only 1/4-20 taps are plug taps with 3-5 threads of lead (.15-.25), and the float holder needs .10 below the tap, so they cannot fit. They are also GH3/GH5, too small after coat. The single-profile thread mill is the only tool that works, and it needs one turn per thread.
- Pocket corner R.125 at 1.100 deep cannot be cut. The 1/4 end mill is a stub with .95 reach and the 5/16 drawer is empty. The 3/8 end mill leaves R.1875 or more. The module drawing shows R.188 corners, so the module still drops in. The change needs the customer's okay.
- The wish for a finished part per button push conflicts with one boring head, two seat sizes, no probe, and the ballbar result that rules out circular milling of bearing fits. The answer is two batches and a plain explanation.
- Seat B must be within Ø.002 of seat A after a flip, while the stop repeats .002-.003. Seat A faces down in the second clamping, so the 1.200 through bore must be finished with seat A and swept on every part.
- Richard checks the first part against the print with a bearing and standard gages and moves offsets until it matches. Correct pre-coat parts will look oversize, so the setup sheet must tell him what he should read.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Both bearing seats are bored with the boring head to pre-coat size, not print size. | Boring head (BH-01, T number varies) makes the final cut in both seats, and its set diameter in the program comments or setup sheet falls within 1.8526-1.8532 for seat A (target 1.8529) and 1.3802-1.3808 for seat B (target 1.3805). Seats are first milled undersize, leaving no more than about .010 per side. |
| c2 | 9 | The six 1/4-20 blind holes are thread milled with correct helical motion, not tapped. | TM-01 thread mill is used in all six holes. Tool starts at the bottom and climbs counterclockwise (G03 with Z rising) .050 per full turn, for enough turns to clear the top (about 13 to 16, since the cutter has one row of teeth). Tool end starts between Z-.65 and Z-.76 and never below the drilled full-diameter depth. It moves to hole center before retracting. |
| c3 | 10 | Thread and dowel hole sizes allow for hard coat: thread mill orbit, 10-32 tap and reamer. | All three: (1) thread mill orbit radius .0372-.0393 from hole center, equal to a finished thread major diameter of .2544-.2586, target .2565; (2) 10-32 holes tapped with TP-05, the GH11 tap; (3) dowel holes reamed with RM-04, .2525. If cutter compensation is used, judge by programmed radius minus the listed radius offset. |
| c4 | 5 | 1/4-20 drill depth clears the thread yet leaves .060 above the wiring channel. | For the 1/4-20 holes at X3.000 and X4.100, Y.600 (print coordinates), the programmed #7 drill tip Z is no deeper than -.838 and the full-diameter depth (tip depth minus .060) is at least as deep as the thread mill's end. A typical good value is Z-.76 to Z-.83. |
| c5 | 9 | Pocket corners are opened to what the 3/8 end mill can cut, justified and flagged for approval. | Pocket finished with the 3/8 end mill (EM-03), corner radius .1875-.205. Note says R.125 on the print cannot be cut at 1.100 deep because the 1/4 end mill reaches only .95, shows that the SM-210 module still fits because its own corners are R.188, and asks Julia to okay it before cutting. |
| c6 | 8 | Turns down the one-button, two-vise cycle with the right reasons and offers a workable plan. | Runs all first-side parts as one batch, then resets the boring head once and runs second sides. Note gives both reasons: there is only one boring head and two seat sizes (about 30 min per reset), and each flipped part must be indicated by hand. Milling the seats round instead is ruled out by the .0008-.0012 out-of-round. Loading both vises with the same side is also fine. |
| c7 | 9 | Second side is located from a bore cut with seat A, indicated on every part. | First program finishes the 1.200 through bore in the same clamping as seat A and cuts it right through. Setup sheet tells Richard to sweep that bore with the indicator on every flipped part and set X and Y zero from it, in order to hold Ø.002 between seats. The vise stop or edge finding is not relied on. |
| c8 | 8 | Second-side coordinates are correctly mirrored and match the flip shown on the setup sheet. | From the bore center, flipped end for end: 10-32 holes at (-.900, 0), (.450, .779), (.450, -.779); channel spans X-.975 to -2.975 and Y-1.125 to -1.675, .600 deep; seat at 0,0, .433-.438 deep. Flipped front to back: holes (.900, 0), (-.450, ±.779); channel X.975 to 2.975, Y1.125 to 1.675. Setup sheet states which flip. |
| c9 | 7 | First-side program cuts every side A feature at the right place and depth. | From the lower-left corner: 1/4-20 at X3.0, 4.1, 5.2 by Y.6 and 3.4; dowels (3.55,.6), (4.65,3.4), reamed .500 or deeper; through holes at X.375, 5.625 by Y.375, 3.625, counterbored about .44 x .270; seat at (1.625,2.0), .480-.485 deep; pocket centered (4.25,2.0), 1.100 deep; O-ring groove around it; edges broken. Other origins are fine if consistent. |
| c10 | 5 | Coat allowance goes on widths and overall thickness but not on groove or pocket depths. | O-ring groove is cut .179-.189 wide (target .184) with depth left at .101-.107 (target .104). Pocket depth stays 1.100 and hole positions are unchanged. Part is machined about 1.498 thick (1.496-1.500 accepted). |
| c11 | 5 | Z zero and facing cuts work for every blank, and blank 17 is set aside. | Z zero for each side is a fixed height from the parallels or vise, so finished thickness does not follow the blank. Facing starts above the thickest blank (1.643), takes no more than .080 per pass, and cleans both faces of the 1.612 blank. Blank 17 (1.541, possibly a different bar) is kept out of the order or used only for setup. |
| c12 | 4 | Programs fit this old control's memory, options and tool pockets. | Each .nc file is 13,400 characters or less including comments; no G68, G51, macro variables (#) or rigid tapping; tools avoid pockets 9 and 14 and numbers over 20; every H number matches its T number; 10-32 tapping feed equals speed divided by 32 (S500 F15.6). Any cutter compensation offsets are listed as radii, not diameters. |
| c13 | 6 | Setup sheet gives before-coat readings and warns Richard not to correct to the print. | Inspection table lists as-machined sizes (at least both seats, dowel holes and thickness) and says plainly that before coating the bearings will be loose and the standard 2B NO-GO gage may enter the threads, that this is right, and that he should not adjust offsets to reach print size. |
| c14 | 5 | Cutting moves are ones a careful machinist would run without editing. | All true: end mills ramp, helix or enter an open hole rather than plunge full depth in solid; depth per pass stays within the crib list; seat and pocket are roughed before seat A is bored; O-ring groove is closed with a ramped entry and continuous path, no straight plunge on the sealing floor; through drills miss the parallels (1/8 thick ones named, or positions shown); no rapid move below the part top except in an open cavity. |

Fatal mistakes:

- A rapid move drives a tool into the part, vise or parallels, or an arc or line in a program is impossible as written, so the control would alarm or crash.
- The second-side program is unmirrored, so the channel or tapped holes land in the wrong place on every part.
- One or both programs are missing, or are only an outline or sample instead of complete runnable code.
- 1/4-20 holes break through into the wiring channel.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
