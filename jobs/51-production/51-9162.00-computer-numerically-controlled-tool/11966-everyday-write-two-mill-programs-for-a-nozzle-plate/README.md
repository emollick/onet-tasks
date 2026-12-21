# Write two mill programs for a nozzle plate

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11966

> **O\*NET task:** Write programs in the language of a machine's controller and store programs on media, such as punch tapes, magnetic tapes, or disks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the two Fanuc G-code programs, one per side, that machine a stainless nozzle plate on a vertical mill, ready to load from a memory card. |
|:---|:---|
| Employer (invented) | Adirondack Crest Dairy Cooperative, Central Machine Shop, Utica, NY |
| To hand over | Two Fanuc CNC program files (O4118.NC and O4119.NC) |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **10 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Line 4 filler rebuild: notes from Thursday 12/10**  
> Typed up Friday by Guadalupe. There: me, Helen, Emma, Logan, Oscar, Tamika, Dana (by phone from the plant)
>
> - Dana says Line 4 goes down for the holiday shutdown on the 26th and the new nozzle plates have to be at the plant before that. Four plates, no spares this time, she'll ask again in spring.
> - Emma confirmed Rev B is final. The CIP slot got deeper, otherwise it's the plate we quoted.
> - Helen finished the process sheet and the setup sketches. Blanks come off the saw Monday.
> - Tamika has the tools on cart 7, all 14.
> - Coffee fund. Please.
>
> **ACTION: Oscar, programs for the nozzle plate, CF4-2071 Rev B (WO W26-4471)**
>
> Oscar, please write both programs for VM-3, OP10 and OP20, ready for the CF card. Logan wants to load them first thing Tuesday the 15th and prove out on the first blank, so Monday end of day is perfect.
>
> What I need back is two files, **O4118.NC** (OP10) and **O4119.NC** (OP20), plain text, subprograms included, complete enough that Logan can set his offsets and go. No need to write anything up, he'll work from the header and the comments.
>
> Follow Helen's sheet for tool order, speeds and feeds, and the mill standard for how the program is laid out. Numbers are already held for you in the log, with a block for subs. I put your splice bar program in too since Logan liked how that one read. Tariq's DXF is there if you want to check geometry against it, but the print rules.
>
> Everything's in the folder. Thank you!! And whoever took the good edge finder, Logan would like it back.
>
> Guadalupe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF4-2071\_Process\_Sheet.xlsx](inputs/CF4-2071_Process_Sheet.xlsx) · Excel workbook, 10 KB
- [CF4-2071\_RevB.dxf](inputs/CF4-2071_RevB.dxf) · CAD drawing (DXF), 54 KB
- [CF4-2071\_RevB\_Nozzle\_Plate.pdf](inputs/CF4-2071_RevB_Nozzle_Plate.pdf) · PDF, 18 KB
- [CF4-2071\_Setup\_Sketches.pdf](inputs/CF4-2071_Setup_Sketches.pdf) · PDF, 6 KB
- [CMS-STD-07\_Mill\_Programs\_RevF.docx](inputs/CMS-STD-07_Mill_Programs_RevF.docx) · Word document, 40 KB
- [O4092.NC](inputs/O4092.NC) · machine code (G-code), 2 KB
- [Program\_Number\_Log.xlsx](inputs/Program_Number_Log.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O4118.NC](output/O4118.NC) · machine code (G-code), 8 KB
- [O4119.NC](output/O4119.NC) · machine code (G-code), 4 KB

Covering note. The graders had it too.

> Guadalupe, both programs for CF4-2071 Rev B are done and ready for the CF card. I checked them on the computer, not on the machine or in the control. I ran every move against the blank, the jaw heights and the print. There were no rapids into stock, nothing went below Z-.780 outside the profile in OP10, and the finished shape matched the print. Tariq's DXF agrees with the print.
>
> Both are marked PROVE-OUT with OW and Friday's date. Tool order, speeds and feeds are Helen's. The subprograms use O8240 to O8249, so your whole block is taken.
>
> **For Logan before he loads:**
> - **D13 is .0800 for both programs.** It's worked out for the tip at Z-.110 and isn't the tool radius. A bigger D13 makes a smaller chamfer. The other D values are plain radius, and all of them are in the headers.
> - **The vise jaws need to stay clear of the six mounting holes** at X.75, X7.5 and X14.25, because T9 breaks out underneath. Helen's sketch looks that way, but it's not to scale.
> - **OP20 facing stops at Z.150, .080, .015 and 0.** The .080 pass is the one that opens the nozzle holes. I picked that level so it doesn't leave a paper-thin skin.
>
> **Where the sheet left it to me:**
> - **Plus-only tolerances:** the nozzle counterbores and CIP slot are programmed to the middle, at 1.7524 and .5024.
> - **Facing:** it takes four passes at a 1.500 step. Three passes at 1.75 would not cover the 6.25 blank.
> - **O-ring grooves:** they are roughed down the middle, then both walls are finished with comp. Logan can adjust wall size with D14.
>
> Cutting time is roughly 42 minutes for OP10 and 54 for OP20, before tool changes and pecking. About 33 minutes of OP20 is the grooves at Helen's 8 in/min.
>
> The number log still shows both programs as RESERVED, so that needs updating on your end. I don't have the edge finder.
>
> Files are in output/:
> - O4118.NC
> - O4119.NC

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the drawing, process sheet and shop standard, and the cutting moves are sound. The one wrong note overstates a drill depth by a hair on the safe side, so it changes nothing the operator does.
- **Nothing** (counts). Both programs match the drawing, the process sheet and the shop standard, and the cutting paths hold up when traced. The one wrong header note overstates a drill depth by .010 inch and changes nothing the operator does.
- **Nothing**. Both programs match the drawing, the process sheet and the shop standard, and are ready for the planned first-piece trial. One header note misstates a drill depth by .010 inch, which changes nothing the operator does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A header note in the first program says drills T9 and T10 both go down to Z-1.080. T10 is actually programmed to Z-1.070. That depth still goes fully through the blank, so only the note is wrong, by .010 inch. *(fact or figure)*

The verdict: Both programs match the drawing, process sheet and shop standard on positions, depths, speeds, tool order and layout, and look ready for prove-out. The only fault found is a header note that overstates one drill's depth by .010 inch, which does no harm.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Both programs cut every feature to print at the planned speeds, feeds and depths, with correct flipped coordinates and no crash or scrap risk found. | Every position, depth, speed and feed I checked matches the print and process sheet, with tool paths that stay clear of the jaws. | Both programs cut every feature to the right size, depth and position, following the process sheet and shop standard, with no mistake that would scrap a part. |
| What holds it back | One header note gives the T10 drill depth as Z-1.080 when the program runs Z-1.070, which is harmless. | One header comment gives the dowel drill depth .010 inch deeper than the program actually cuts. | One header note gives the T10 drill depth as .010 inch deeper than the program actually runs. |
| Why this grade | Two long hand-written machine programs follow the drawing, process sheet and shop standard almost without fault. The operator can load them and prove out. Most programmers would leave at least one real error to catch at the machine. | Both programs are complete, follow the shop standard closely and should run at prove-out without edits. Most experienced programmers would leave a slip or two in this much hand-written code; here only a harmless comment is off. | The machinist can load both files, set offsets and start. Sizes, depths, tool paths and jaw clearances check out, and the header warns of the real hazards. Most programmers' first versions need a correction or two at prove-out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both programs match the drawing, Helen's sheet and the shop standard. The thin ring at the nozzle holes is cut away on the next pass, and the wrong depth note is harmless. Logan can load them and prove out.
- **Nothing** (the middle answer). Both programs match the drawing, process sheet and shop standard, and the tool paths check out. The thin ring is cut away on the next pass, and the wrong depth note changes nothing. The planned first-piece trial covers the rest.
- **Nothing**. Both programs follow the drawing, process sheet and shop standard, and can be loaded for the planned careful first run. The thin ring is removed by the next pass, and the wrong depth note changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In O4119, change the first two facing heights from .150 and .080 to .145 and .070, correct the header comment and message to match, and recheck the cuts.
- **10 minutes** (counts). In the second program, lower the first two facing cuts to .145 and .070 inch, keeping each within the .075 limit, then correct the program note and message to match.
- **10 minutes**. In O4119, lower the first two facing levels to .145 and .070, keeping cuts within the .075 limit, then correct the header comment and message and recheck the facing moves.

### Confirmed mistakes

Mistakes that matter:

1. The message says the .080 facing level avoids leaving a paper-thin skin at the nozzle holes. It leaves a ring .010 inch thick around all six until the next pass. Facing to .070 or lower would avoid it. *(reasoning or advice)*

Slips that would do no harm:

1. A header note in the first program says drills T9 and T10 both go down to Z-1.080. T10 is actually programmed to Z-1.070. Both still break through the blank safely. *(fact or figure)*

The verdict: Both programs are complete, follow the shop's process sheet and standard, and cut the plate to the print. The one real flaw is telling the operator a facing level avoids a thin skin at the nozzle holes, when it briefly leaves one.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Both programs cut every feature on the print correctly, follow the process sheet and shop standard closely, and can be loaded as they stand. | Both programs are complete, hand-readable and match the print, process sheet and shop standard, with correct cutter compensation and the odd chamfer offset explained. | Both programs match the print, process sheet and shop standard closely, with sound cutter-comp moves and clear header warnings for the operator. |
| What holds it back | The message claims the .080 facing pass avoids a thin skin, but it leaves a .010 ring at each nozzle hole until the next pass. | The message wrongly claims the .080 facing level avoids a thin skin; a .010 inch ring remains at each nozzle hole until the next pass. | The .080 facing level leaves a .010 ring at each nozzle hole, while the message claims that level avoids a thin skin. |
| Why this grade | I checked positions, depths, cutter offsets, speeds and clearances against the print and process sheet and found no cutting error. The special chamfer setting and jaw warnings are clear. The confirmed slips are in notes and should not spoil a part. | The operator can set offsets and start proving out. I found no wrong positions, depths or crash moves, and the layout follows shop rules closely. The thin ring clears on the next pass; the header slip is harmless. | The operator can load both files, set offsets and prove out. Sizes, positions, depths and speeds check out. The one real misjudgment leaves a thin ring that the next pass removes, so the finished part is unaffected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traced every move in both programs with a script. All nozzle, tap, mounting, dowel and port positions match the hole table, with Y correctly negated in OP20.
- Checked all 12 tapped-hole positions (1.100 radius at 45 deg, so .7778 offsets): correct.
- Checked depths against the print and sheet: csk .220 and .435, drill points, tap Z-.460 (.382 full thread), ream, bore, cbores, slot .312 and groove .077. All correct.
- Checked cutter comp geometry (lead-in lengths, arc tangency, G41 side, minimum arc radii) on the profile, cbores, slot, grooves and chamfers: good.
- D13 .0800 with the tip at Z-.110 gives a .030 x 45 chamfer on the profile and bores: correct.
- Compared RPM and feeds with the process sheet for every tool: match.
- Facing coverage and step depths in both ops: the blank is covered, and OP20 cuts are .070, .070, .065 and .015, within limits.
- Jaw and stop clearances, rapids, and the Z-.780 limit outside the profile in OP10: no violation found.
- Format against CMS-STD-07 (CR/LF, 60 characters, capitals, % lines, header, sub numbers, pre-staging, program end): conforms.
- DXF geometry agrees with the print. My cutting times were about 44 and 54 min, with grooves about 33 min, close to the message.
- Compared OP10 hole-bottom depths with the OP20 facing levels: the Z.080 level leaves a .010 skin ring around each nozzle hole, contrary to the message.

Inspector 2:

- Traced every move in both files with a script: all arcs close, and there are no rapids into stock. Rapids below .100 are either off the blank or in space already cut.
- Hole positions: all 6 nozzle, 12 tapped, 6 mounting, 2 dowel and 2 port locations match the print table, the 2.200 bolt circle at 45 degrees, and the DXF. The OP20 Y signs are right for the turn-over.
- Depths and sizes: profile, counterbores, slot, csks, drill tip allowance, tap, ream, bore, grooves and chamfers all agree with the print and process sheet.
- Plus-only tolerances: counterbore 1.7524 and slot .5024 sit at mid-tolerance to four places.
- Cutter comp: every G41/G40 is on a straight G01 move clear of the wall, the direction is climb, and lead-in radii are larger than the D values.
- D13 .0800 at tip Z-.110 gives a .030 x 45 chamfer on the profile and on the bores.
- Facing: four passes at 1.500 step cover the 6.25 blank in both ops. OP20 cuts are .070, .070, .065 and .015, all within the sheet limits.
- Speeds, feeds and tool order match the process sheet for every tool.
- Mill standard: CR/LF, 60 characters max, capitals, % lines, header order, tool block layout, pre-staging, unique sub numbers O8240 to O8249, M29 before G84, and G52 cancelled. All pass.
- Cutting time: about 44 min for OP10 and 54 min for OP20 (grooves 33 min), in line with the message.
- Checked OP20 facing levels against OP10 hole depths: the .080 level leaves a .010 ring at each nozzle hole, contrary to the message.
- Checked header notes against the code: the T10 break-out depth in the O4118 header does not match the cycle.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Files: O4118.NC (OP10, G54) and O4119.NC (OP20, G55), ASCII, CR/LF, % first and last, lines of 60 characters or fewer, header in the standard's order with status PROVE-OUT. Subprograms sit after M30 in the same file, come from O8240-O8249, and no number is used in both files.
   - The work **agrees**
2. OP10 tool order T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13. OP20 order T1, T14, T13, T6. Each tool block restarts from its own N number, with H and D equal to T.
   - The work **agrees**
3. OP20 coordinates: part is turned about X, so X is unchanged and Y = minus drawing Y. Nozzles at X1.875, 4.125, 6.375, 8.625, 10.875, 13.125, all Y-2.625. Dowels X0.5 Y-2.625 and X14.5 Y-4.125. Part lies in Y0 to Y-6.
   - The work **agrees**
4. 12 tapped holes: 1.100 x cos 45 = .7778, so each nozzle centre +.7778/+.7778 and -.7778/-.7778. First pair X2.6528 Y3.4028 and X1.0972 Y1.8472; last pair X13.9028 Y3.4028 and X12.3472 Y1.8472.
   - The work **agrees**
5. Depths in OP10: csk .220 at 90 deg = Z-.110; csk .435 = Z-.2175; #21 drill .500 full dia plus .029 point = about Z-.529; tap Z-.460 with M29 S400 and F12.5 (400/32); 13/32 and 23/64 drills through the blank, past Z-.970 plus .074 and .065 point (about Z-1.05 or deeper, above Z-1.47); ream Z-.850; nozzle drill Z-.840, rough Z-.820, bore Z-.790 with G76 Q.010; profile Z-.780, jaws at Z-.820.
   - The work **agrees**
6. Finish walls use G41 climb to the part line at mid-tolerance: nozzle cbore about 1.7525 dia (radius .8763), slot about .5025 wide. External profile runs clockwise, internal walls counterclockwise. OP10 lead-on is mid front edge, overlap about .100.
   - The work **agrees**
7. O-ring groove with the .125 cutter: tool-centre radius .8775 for the OD wall (1.880/2 - .0625) and .8625 for the ID wall (1.600/2 + .0625), Z-.077 in about 4 passes, F8.
   - The work **agrees**
8. Chamfer .030 x 45 with the sharp 90 deg tool: D13 = tip depth minus .030 (tip Z-.100 gives D13 = .070), value in the header. OP20 facing removes .220 in at least 4 passes, e.g. Z.150, .080, .015, 0, none over .075 and the last .010 to .020.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
