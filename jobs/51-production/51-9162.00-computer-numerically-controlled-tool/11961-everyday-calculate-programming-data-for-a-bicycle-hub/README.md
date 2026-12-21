# Calculate programming data for a bicycle hub

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11961

> **O\*NET task:** Analyze job orders, drawings, blueprints, specifications, printed circuit board pattern films, and design data to calculate dimensions, tool selection, machine speeds, and feed rates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out pre-anodize cutting dimensions, tool choices, spindle speeds and feed rates for a bicycle hub shell and axle, on the shop's programming data form. |
|:---|:---|
| Employer (invented) | Padden Creek Components, Bellingham, WA |
| To hand over | Excel workbook (programming data sheet, two tabs per part) |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#programming, Monday 13 July 2026**
>
> **Theresa Johnston** 8:06 AM  
> Selam, WO 26114 is released: front hub shell (PC-2204-01 Rev C) and axle sleeve (PC-2204-02 Rev B). I need the F-07 filled in for both parts before any CAM work starts.
>
> **Theresa Johnston** 8:09 AM  
> Every ballooned dimension gets a line. Prints are in mm, we post in inch. Shell print sizes are after anodize, so I want the cut limits and the number to program before anodize. Then every tool in every lathe and mill op, with rpm, feed, depth of cut and overhang, as the form asks.
>
> **Vernon Perez** 8:14 AM  
> I'm typing your numbers straight into CAM Tuesday morning. One figure per box please. If a spindle or holding limit sets the rpm instead of the SFM, say so in the note so I don't "fix" it.
>
> **Theresa Johnston** 8:17 AM  
> Ops and holding are fixed on the traveler. Speeds and feeds from MS-03 Rev 6. Anodize growth from Slater Road's sheet, not from memory. Tools only from Saturday's crib count. I'm not buying anything for this job.
>
> **Theresa Johnston** 8:19 AM  
> Where you passed over an obvious tool in the crib, give the reason in a few words on that line. I'll check it tonight and sign it.
>
> **Theresa Johnston** 8:20 AM  
> One Excel file, four tabs, a Dimensions and a Tools tab for each part. Name it F-07_WO26114.xlsx. Nothing else needed.
>
> *Files: WO_26114_Traveler.pdf, PC-2204-01_RevC_Hub_Shell.pdf, PC-2204-02_RevB_Hub_Axle.pdf, MS-03_Rev6_Cutting_Data.pdf, Slater_Road_Anodizing_PS-212.pdf, Tool_Crib_2026-07-11.xlsx, F-07_Programming_Data_Sheet_BLANK.xlsx*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F-07\_Programming\_Data\_Sheet\_BLANK.xlsx](inputs/F-07_Programming_Data_Sheet_BLANK.xlsx) · Excel workbook, 9 KB
- [MS-03\_Rev6\_Cutting\_Data.pdf](inputs/MS-03_Rev6_Cutting_Data.pdf) · PDF, 45 KB
- [PC-2204-01\_RevC\_Hub\_Shell.pdf](inputs/PC-2204-01_RevC_Hub_Shell.pdf) · PDF, 51 KB
- [PC-2204-02\_RevB\_Hub\_Axle.pdf](inputs/PC-2204-02_RevB_Hub_Axle.pdf) · PDF, 38 KB
- [Slater\_Road\_Anodizing\_PS-212.pdf](inputs/Slater_Road_Anodizing_PS-212.pdf) · PDF, 42 KB
- [Tool\_Crib\_2026-07-11.xlsx](inputs/Tool_Crib_2026-07-11.xlsx) · Excel workbook, 11 KB
- [WO\_26114\_Traveler.pdf](inputs/WO_26114_Traveler.pdf) · PDF, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-07\_WO26114.xlsx](output/F-07_WO26114.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Theresa, the F-07 for WO 26114 is filled in for both parts. It is one Excel file with four tabs, and every balloon and every lathe and mill tool has a line. Every tool comes from Saturday's crib count, so there is nothing to buy. "Checked by" is blank for you. I put S. Wells under "Prepared by" because the traveler assigns the F-07 there.
>
> **Look at these tonight**
> - **Bearing seats (shell items 8 and 18):** cut 1.1805 to 1.1811, program 1.1808. Anodize closes each bore by .0003 to .0005, which fits the two prototype shells scrapped with small bores.
> - **Axle journals (item 4):** the window is only .0003, so program .6689.
> - **Axle item 2:** the window is .0015. Set Z in op 20 from the first shoulder, not the end face.
> - **Spoke holes:** use the #37 drill. The 2.6 mm drill bought for Rev A finishes undersize after anodize. The box shows the drill size, .1040; the middle of the window is .1047.
> - **M5 holes:** I chose the D4 cut tap. The form tap would likely bulge the 1.5 mm wall to the Ø52 boss.
>
> **My assumptions, please confirm**
> - **M5 thread limits:** the print gives only "6H", so I used the standard ISO limits.
> - **M5 depths:** I assumed a 2.5-thread lead on the tap. That puts the tap tip .437 deep and the drill .450 to full diameter, against a .4527 maximum. Measure the lead on the tap before the first hole.
> - **Turning tool overhang:** this shows "—" because MS-03 has no overhang rule for the 3/4 square turning holders.
>
> **Vernon**
> - Where a spindle or holding limit sets the rpm, the note says so. On small diameters the G50 limit takes over; leave it.
> - The scallop feed, 29.5 ipm, is already the tool-center feed. Don't correct it again.
> - Shell item 15 has an extra op 10 line, 2.6142. It is not a print dimension; it locates the inboard flange face for the groove tool.
> - The limits, rpm and ipm boxes are formulas, so type or paste the values only.
>
> The file is `output/F-07_WO26114.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every numbered dimension and every tool is covered. The coating allowances, speeds, feeds and reaches I checked follow the shop's rules, all tools are in stock, and the notes explain limits and passed-over tools. It can be signed and typed in.
- **Nothing** (counts). Every numbered dimension and cutting tool has its line. The figures I checked follow the shop's rules and the anodizer's growth data, tools come from the crib, and speed limits are noted. It is ready to check and sign.
- **Nothing**. Every numbered dimension and cutting tool is covered. The sizes, coating allowances, speeds, feeds and tool choices I checked match the shop's own documents, and notes explain the limits. It is ready for the usual check and sign-off.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sheet is complete and ready to type in: every numbered dimension has correct pre-coating limits and a target, and every tool has speeds, feeds and reach that follow the shop's rules. Limits and passed-over tools are explained, and checking found no real mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It works anodize growth correctly for each feature, including faces that move together, so cut limits and program numbers can be typed straight in. | Works anodize growth correctly for each kind of dimension, so bearing bores and tight fits finish inside print. | Works every ballooned dimension back through anodize growth correctly, including the bearing bores that were scrapped last time, with live formulas. |
| What holds it back | Some notes are dense, and a few lines carry several facts at once, which slows the evening check slightly. | Some notes are dense, and extra lines and shorthand make a few rows slower for the CAM programmer to read. | Notes are dense and terse, and a few lines carry extra derived figures the CAM programmer must read carefully. |
| Why this grade | Every numbered dimension and tool is covered. The sizes, speeds, feeds and reaches I recalculated matched the shop's rules, and the traps were caught. Most experienced programmers would slip somewhere on this much detail. | Every numbered dimension and tool is covered, with figures that follow the shop's rules. It flags where machine limits set spindle speed and explains rejected tools. Most programmers would slip somewhere on this much detail. | Sizes, speeds, feeds and tool choices I checked follow the shop's rules, rpm limits are flagged and passed-over tools explained. The programmer could type it in directly; most professionals would slip somewhere on this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every numbered dimension and cutting tool has a line. The sizes, speeds, feeds and reaches I checked follow the shop's rules, tools come from the stock count, and limits and assumptions are flagged. It is ready for the planned sign-off.
- **Nothing** (counts). Every numbered dimension and cutting tool has a line. The sizes, coating allowances, speeds and feeds I rechecked agree with the drawings and shop rules, the tools are in stock, and assumptions are stated openly.
- **Nothing**. Every numbered dimension and cutting tool has a line. The sizes allow correctly for the coating, speeds follow the shop's rules, and all tools are in stock. The few assumptions are flagged for her planned check and signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sheet covers every numbered dimension and every lathe and mill tool. Its coating allowances, cutting limits, speeds, feeds and tool choices hold up against the drawings, shop rules and tool count. Nothing wrong was found, and its assumptions are clearly flagged.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | Cut limits, speeds, feeds and overhangs all follow the shop's own rules, including the anodize growth that scrapped two prototype shells. | It works coating growth correctly through every dimension, surface by surface, and picks tools that clear the part and hold size after anodize. | Anodize growth is applied with the right sign on every dimension, so the bearing bores that scrapped two prototypes should now finish in tolerance. |
| What holds it back | Some note boxes are crowded, and the thread limits and tap lead rest on assumptions the checker must confirm. | Notes are dense, and limit and speed boxes hold formulas, so the CAM programmer must take care when copying values. | The notes are dense, and a few boxes rest on assumptions, such as tap lead and thread limits, that still need checking at the machine. |
| Why this grade | Every numbered dimension and tool has a usable figure, and the ones I recalculated were right. It avoids the traps in the files, explains rejected tools, and flags its few assumptions. Most programmers would slip somewhere. | Every numbered dimension and tool is covered, the figures I checked follow the shop's rules, and traps such as undersize drills and coated bearing bores are caught. Most programmers would miss a few of these. | Every dimension and tool is listed, the sizes, speeds and feeds checked follow the shop's own rules, and passed-over tools are explained. Most experienced programmers would slip somewhere on a sheet this detailed; no significant error was found here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All balloons are covered: shell items 1-25 and axle items 1-8, checked against both prints. Items cut in two ops have a line for each op.
- Recalculated every cut limit and program-to figure from the print mm, with .00015-.00025 growth per surface (PS-212) and inward rounding to .0001. All match.
- Checked growth direction on each feature: ODs, bores, thicknesses, same-facing faces (0), concave radii, countersinks (.83x) and chamfers (.59x). All correct.
- M5x0.8-6H: minor dia 4.134-4.334 and pitch dia 4.480-4.605 are right. Pitch dia moves 4x growth. D4 tap at .1779-.1784 sits inside the cut window.
- M5 depths: tap tip .437, drill tip .4801 and full diameter .450 against a .4527 max. All recompute.
- Recalculated rpm, G50 and spindle caps, actual SFM and ipm on all 34 tool lines against MS-03. All match, and every capped line says so in the note.
- Finish feeds from Ra = f2/(32r) at 60 % for the .008, .016 and .079 noses. All match the .002, .004 and .006 used, within the table maximums.
- Scallop feed at tool center: 72.9 x (.315-.1875)/.315 = 29.5 ipm. The 3/8 cutter is under 2/3 of R8.
- Deep-hole derate on the 9/16 drill: 32 SFM, .0054 ipr, 220 rpm and 3.857 depth to the tip. All correct.
- Boring bar overhangs (3.57, .377, .375, 1.951) and the 4xD steel / 7xD carbide limits check out. Minimum bores are met.
- Mill stickouts for ops 30 and 40, taken from the highest point under the 1.97 nut, recompute to the sheet values.
- Depths of cut, pass counts, remaining stock and hp recompute and stay inside the MS-03 maximums.
- Every crib number exists with stock on the shelf, inserts fit their holders, and the passed-over tool reasons agree with crib data and clearances.
- Workbook has the right file name, four tabs, form headers kept, no formula errors, and 'Checked by' left blank. Page images are legible with no cut-off text.
- Claims in message.md (windows, D4 tap, spoke drill, item 15 extra line, formulas in boxes) agree with the workbook and the inputs.

Inspector 2:

- Recalculated every cut limit and program-to value on both Dimensions tabs from the print mm, tolerances and PS-212 growth (.00015 to .00025 per surface), rounded inward: all match. The drill, tap and max-only lines that depart from mid-window are explained in their notes.
- Checked the sign and size of each growth effect (OD, bore, same-way faces, opposite faces, fillets, 90° countersinks, chamfers, thread pitch diameter at 4x): all correct.
- Compared balloons 1-25 (shell) and 1-8 (axle), nominals, tolerances, revs, quantities, stock and lots with the prints and traveler: all present and correct.
- Recalculated rpm for every tool line from MS-03 SFM and the 3000/2500/4000/8100/2000 limits: all match, and limit-set lines say so in the note.
- Recalculated finish feeds from 60% of print Ra and nose radius, capped at the table maximum and rounded down to .0005: all match.
- Recalculated ipm, tap feed, scallop tool-center feed (29.5 ipm) and hp: all match.
- Checked depth of cut against MS-03 maximums and the stock removal for facing, boring, seats, grooving and journals: consistent.
- Recalculated overhangs and stickouts (bars, drills, spot, tap, end mill under the Ø1.97 nut) and the 4xD/7xD bar limits: correct, rounded up.
- Applied the deep-hole rule to the 9/16 drill: 6.6xD, 32 SFM, .0054 ipr, 220 rpm is correct.
- Checked every tool against the crib for stock, fit, flute length and minimum bore, and tested the reasons given for rejected tools: they hold up.
- Checked M5 6H minor and pitch limits, D4 tap limits, and tap and drill depths: correct, and the assumptions are disclosed.
- Checked the four tabs, file name, form layout, cached values, page images and the claims in the message: nothing wrong or unreadable found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Shell bearing bores (items 8, 18), Ø30 N7: anodize growth .00015-.00025 in per surface closes the bore .0003-.0005, so cut limits are 1.1805-1.1811 in, program 1.1808 in. Rotor pilot (item 4), Ø34 f7: grows .0003-.0005, cut 1.3364-1.3370, program 1.3367 in.
   - The work **agrees**
2. Shell lengths depend on which way the faces move: shoulder to shoulder 69.00 (item 10) grows by two surfaces, cut 2.7151-2.7172, program 2.7161 in (overall 83.00: program 3.2673; flanges 3.20: .1256). Seat depth 7.00, pilot length 3.00, 14.00 to flange and scallop depth 8.0 do not change, e.g. seat depth .2756-.2775, program .2766 in. The passivated axle has no finish effect: journals .6687-.6690, program .6688 (exact middle .66884); shoulders 2.7197-2.7212, program 2.7205 (or 2.7204); bore .5945-.5984, program .5965 in.
   - The work **differs, and the work is right**: Only 2.7162 and .6689 differ, by .0001. Exact half-way middles, rounded up as the sheet states; both sit inside limits.
3. Spoke holes 2.60 +0.10/-0 after anodize need a .1029-.1065 in hole before anodize: #37 cobalt stub (DR-03, .1040), since the 2.6 mm drill (.1024) and #38 (.1015) finish undersize and #36 (.1065) is on the top limit. 250 SFM asks for 9183 rpm, so the 8100 rpm machine limit governs; .002 ipr gives 16.2 ipm.
   - The work **agrees**
4. M5x0.8-6H blind threads: coating takes .0006-.0010 in off the pitch diameter (4 x growth per surface), so the D4 spiral flute tap (TP-02) with the 4.2 mm drill (DR-06, 8100 rpm limit, 32.4 ipm) at 1160 rpm and 36.54 ipm; the D3 spiral point tap is for through holes and can gauge tight after coating. The D7 form tap TP-03 with #14 drill, 1550 rpm and 48.82 ipm, is an equally valid choice.
   - The work **agrees**
5. Bearing seats need the .008 nose insert (CC-02) because the corner is R0.3 mm max; Ra 0.8 at 60 % gives a finish feed of .0022, rounded down to .002 ipr. 1000 SFM asks for about 3235 rpm, held to 3000 in op 10 (hard jaws) and 2500 in op 20 (soft jaws). Axle journals likewise need DC-04 (.008 nose), 350 SFM, 2000 rpm, .002 ipr.
   - The work **differs, and the work is right**: Journal rpm is 1740, not 2000: the same tool faces the Ø.7677 shoulder, and MS-03 wants rpm at largest diameter.
6. Boring overhang: Ø26 through bore needs at least 83 mm + .10 = 3.37 in, over the 3.0 in limit of the 3/4 steel bar, so the 5/8 carbide bar BB-04 (limit 4.375). Axle bore needs 47 mm + .10 = 1.95 in, over the 1.5 in limit of the 3/8 steel bar, so the 3/8 carbide bar BB-02 (limit 2.625), finish at 1600 rpm, .004 ipr. The valley is 17 mm (.669 in) deep below the disc flange, so groove holder GH-03 (.787 depth) with full radius GR-02.
   - The work **differs, and the work is right**: Same tools. Overhang 3.57 covers the uncut slug length; 1540 rpm is at the chamfer, the largest diameter.
7. Scallops R8.0: cutter radius at most 2/3 of 8 mm, so .420 in diameter at most and the 3/8 three flute EM-04; 1000 SFM asks for 10190 rpm, limited to 8100; edge feed 8100 x 3 x .003 = 72.9 ipm, tool center feed 72.9 x (8 - 4.7625)/8 = 29.5 ipm; radial .187 rough plus .010 finish, axial .315, stickout at least .533 in.
   - The work **agrees**
8. Drills on the lathe: 1.000 indexable in the shell 900 SFM asks for 3438 rpm, held to 3000, .005 ipr, 15.0 ipm, about 3.5 hp. 9/16 cobalt through 3.75 in of 17-4 is over 4xD, so 32 SFM and .0054 ipr: 220 rpm, 1.2 ipm, pecked.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
