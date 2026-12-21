# Write setup sheets and cutter list for bearing housing

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11970

> **O\*NET task:** Write instruction sheets and cutter lists for a machine's controller to guide setup and encode numerical control tapes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn three finished milling programs, a part drawing and the shop's tool lists into printed setup sheets and a cutter list for the second-shift machinist. |
|:---|:---|
| Employer (invented) | Sugar Creek Textile Machine Works, Inc., Charlotte, NC |
| To hand over | Excel setup sheets and cutter list, plus PDF |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheyenne Jenkins <cjenkins@sugarcreektmw.com>  
> **To:** CNC Programming <programming@sugarcreektmw.com>  
> **Date:** Tue, Jan 13, 2026, 11:52 AM  
> **Subject:** FW: 20716 housings - no setup sheet
>
> Between meetings so this is quick. See Tuan below. Can you do the setup sheets and cutter list for 20716?
>
> Hector posted and verified all three programs Friday, then went out for his shoulder. Code is good, leave it alone. He just never got to the paperwork.
>
> Use our form, the fill-in notes are on the last tab. One setup page per op with a sketch, one cutter list for the whole job. Tuan needs to get from bare vises to a good first piece without calling anybody. Willie updated the carousel and crib list yesterday so go by that.
>
> Send me the filled-in .xlsx and a PDF of the same pages so I can print it for the machine. Need it by 2 tomorrow, second shift starts at 3. I'll sign the OK box.
>
> Attached:
> - 20716_RevC_Housing.pdf
> - Traveler_26-0118.pdf
> - 20716_OP10_O07161.nc, 20716_OP20_O07162.nc, 20716_OP30_O07163.nc
> - VF2_Tooling_and_Crib.xlsx
> - SetupSheet_Form_R5.xlsx (blank)
> - 20588_SetupSheet_LastJob.pdf (Hector's last one, so you can see how we do it)
>
> Thx  
> CJ
>
> ---------- Forwarded message ----------  
> **From:** Tuan Guerrero  
> **Date:** Mon, Jan 12, 2026, 10:48 PM  
> **Subject:** 20716 housings - no setup sheet
>
> Cheyenne, blanks for 26-0118 are on the cart and the programs are on the USB, but there's no setup sheet in the folder. I don't know what parallels he wanted, which way it flips for op 20, or what goes in 11 and up. I can start it Wednesday night if I have the sheets. Leilani says the customer is down and wants the first 4 on the 20th.
>
> Tuan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [20588\_SetupSheet\_LastJob.pdf](inputs/20588_SetupSheet_LastJob.pdf) · PDF, 79 KB
- [20716\_OP10\_O07161.nc](inputs/20716_OP10_O07161.nc) · machine code (G-code), 5 KB
- [20716\_OP20\_O07162.nc](inputs/20716_OP20_O07162.nc) · machine code (G-code), 2 KB
- [20716\_OP30\_O07163.nc](inputs/20716_OP30_O07163.nc) · machine code (G-code), 1 KB
- [20716\_RevC\_Housing.pdf](inputs/20716_RevC_Housing.pdf) · PDF, 42 KB
- [SetupSheet\_Form\_R5.xlsx](inputs/SetupSheet_Form_R5.xlsx) · Excel workbook, 12 KB
- [Traveler\_26-0118.pdf](inputs/Traveler_26-0118.pdf) · PDF, 4 KB
- [VF2\_Tooling\_and\_Crib.xlsx](inputs/VF2_Tooling_and_Crib.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [20716\_RevC\_SetupSheets\_26-0118.pdf](output/20716_RevC_SetupSheets_26-0118.pdf) · PDF, 498 KB
- [20716\_RevC\_SetupSheets\_26-0118.xlsx](output/20716_RevC_SetupSheets_26-0118.xlsx) · Excel workbook, 673 KB

20716\_RevC\_SetupSheets\_26-0118.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="20716_RevC_SetupSheets_26-0118.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="20716_RevC_SetupSheets_26-0118.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheyenne, the setup sheets and cutter list for 20716 are done: the filled-in .xlsx and a 4-page PDF (OP10, OP20, OP30, cutter list). I didn't touch the programs. I did the numbers from the code, the print and Willie's lists; nothing has been tried at the machine.
>
> **One thing to decide before you sign**
> - **Problem:** The OP30 chamfers won't meet print note 3 off the machine. The program spots both holes to Z-.210, which would give .420, but T3 is only a .375 cutter.
> - **What note 3 needs:** .390-.420 on the 3/8-16 and .420-.450 on the 1/8 NPT.
> - **What I put on the sheet:** finish both with a 90° countersink at OP40 bench. The crib list doesn't show a countersink, so please make sure the bench has one. The other way is a program change, which is your call. It doesn't hold up OP10 or OP20.
>
> **Tuan's three questions**
>
> | | Vise | Parallels | Z0 above bed | Grip | Clearance to jaws |
> |---|---|---|---|---|---|
> | OP10 | 1 | 1.375 | 3.025 | .360 | .110 |
> | OP20 | 2 | .750 | 2.250 | .985 | .175 |
> | OP30 | 1 | .875 | 4.375 | .860 | no outside cuts |
>
> - **Parallels:** 1.375 is the only pair we own that works for OP10. OP20 and OP30 had other choices. I picked .875 for OP30 so the jaws stay mostly off the bearing bore.
> - **Flip for OP20:** Roll it over front to back, not end for end. The bearing bore end goes to the stop in all three ops. The OP20 sketch shows the flip.
> - **Pockets 11 and up:** Pull the old tools from 11, 12 and 14, then load T11-T16. Crib numbers, bins, holders and stickouts are on the cutter list. The standing tools all reach.
>
> **Before you print**
> - "Prepared by / date" is blank on all four pages for you to fill in, and the OK box is open for you.
> - I set X0 and Y0 at .125 in from the stop and the fixed jaw for OP10. The blanks came in slightly over, and the extra falls on the front and right, where the program cleans it up.
>
> Files are in output/:
> - 20716_RevC_SetupSheets_26-0118.xlsx
> - 20716_RevC_SetupSheets_26-0118.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The heights, part positions, flip direction, tools and first-piece steps agree with the drawing, programs and tool list. The blank preparer box changes nothing at the machine and can be initialled when the sheets are signed.
- **Nothing** (counts). Heights, part positions, flip direction, cutters and first-piece steps agree with the programs, drawing and tool list, so the operator can set up from it. The blank "prepared by" box changes nothing at the machine.
- **Nothing**. Positions, heights, clearances, tools and flip directions agree with the programs, drawing and crib list, so the operator can set up from these pages. The blank preparer box changes nothing at the machine and can be penned in at sign-off.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by / date" box is blank on all three setup pages and the cutter list. Only the OK box was left for Cheyenne to sign, so the preparer's name and date should have been entered, as on the sample sheet. *(missing)*

The verdict: The setup sheets and cutter list match the programs, drawing and tool crib. They show the operator how to hold, flip, load and measure the part through all three operations. The only fault is that the preparer's name and date are blank on every page.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every parallel, jaw height, offset and tool stickout checks out, and the flip between operations is drawn so it cannot be misread. | Parallels, part zeros, jaw clearances, flip direction and tool stickouts all agree with the posted programs, the print and the crib list. | Parallels, part zeros, jaw clearances and tool stickouts all check out against the programs and crib list, with a clear sketch of the flip. |
| What holds it back | The preparer's name and date are blank on all four pages, and the setup notes are dense small print for a machine operator. | The "Prepared by / date" box is blank on every page, and the notes are dense small print for someone at the machine. | The prepared-by and date boxes are blank on every page, and the setup notes are packed into small, dense text. |
| Why this grade | The night operator could set up all three operations from these pages alone. The numbers match the programs and shop rules, and it catches traps many would miss, such as the undersized chamfer tool. Only a name box is blank. | The night-shift operator could set up all three operations from these pages without calling anyone. The numbers check out, the sketches show the flip, and real traps are flagged. Only the preparer's name is missing. | The night operator could set up all three operations from these pages without calling anyone. The numbers are right, and the traps in the flip, boring head and pipe tap are flagged. Only the preparer's name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The heights, clearances, part flips, tools and measuring steps agree with the programs, drawing and shop lists. The operator's questions are answered, and the one chamfer problem is flagged with a workable bench fix. It only needs her sign-off.
- **Nothing** (counts). The heights, clearances, part flips, tool choices and settings agree with the programs, drawing and shop lists. The operator's questions are answered, and the one chamfer the program cannot cut is flagged with a workable bench fix.
- **Nothing**. Heights, offsets, flip direction, tools and speeds agree with the programs, drawing and shop lists. The operator's questions are answered. The one chamfer problem is flagged with a workable bench fix. Only the normal sign-off remains.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sheets give the operator correct vise setups, part zeros, flips, tools and first-piece steps, all matching the programs, drawing and crib list. They also catch that two threaded holes will come off the machine without the required chamfer. No mistakes were found.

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
| What it does best | Every setup number follows from the code, print and shop lists, and it catches that the spot drill is too small for the required chamfers. | Every setup number checks out against the code and shop rules, and it catches that the spot drill cannot cut the required OP30 chamfers. | Every height, grip, clearance and stickout checks out, and it catches that the OP30 spot drill is too small for the required chamfers. |
| What holds it back | Notes are dense small print for a machine-side sheet, and the "Prepared by / date" box is left blank. | The notes boxes are dense small print, and the preparer line is left blank for the boss to fill in. | Setup notes are dense small print, and the prepared-by box is left blank for the manager to fill in. |
| Why this grade | The operator could set up all three operations from these sheets alone. Heights, grips, flip direction and tool loading check out, the sketches are clear, and it flags a real chamfer problem most people would miss. | The operator could set up all three operations from these sheets without calling anyone. Parallels, flip direction, tool loading and first-piece adjustments are correct and clearly drawn, and a real chamfer problem is flagged with a workable fix. | The night-shift operator could set up all three operations from these pages without calling anyone. The numbers match the programs and shop rules, the flip is drawn clearly, and a hidden chamfer problem is flagged with a workable fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Z0 heights, jaw-top Z, grip and clearance for all 3 ops, recalculated from parallels, 1.735 jaws and stock: 3.025/-1.290/.360/.110, 2.250/-.515/.985/.175 and 4.375/-2.640/.860 all agree
- Parallel choice against the owned list and the form's grip and clearance rules: 1.375 is the only pair that works for OP10; .750 and .875 are valid for OP20 and OP30
- OP20 flip, from the bolt-hole Y positions in O07161 and O07162 (-.625/-2.75 become -2.875/-.75): front-to-back roll with the bore end at the stop is correct
- OP30 orientation, from X1.75/X3.375 and Y-.75 against the print: back on fixed jaw, top edge up, bore end left is correct; the G54-to-G56 shift signs are correct
- Deepest Z, RPM, feeds, tool order and D usage, parsed from all three programs: every row matches
- Cutter list crib numbers, bins, LOC, holders and stickouts against the carousel and crib sheets: all match, and T11-T16 stickouts follow the form rule
- Pockets to pull (11, 12, 14), return bins and holder counts: correct
- Wear comp, boring head preset 1.8454 and target 1.8509, keyway .495 to .501, and the .6245 wall: all recalculated correct
- OP30 chamfer shortfall (T3 is .375 dia; note 3 needs .390-.420 and .420-.450): real, and correctly flagged in the sheet and the message
- Check-at-machine lists against the toleranced sizes and tapped holes on the print: complete for each op
- Skin and band figures (.120, .020, .470 tall, .195 above jaws) and NPT depth limit -.495: correct
- Sketches and page images: readable, views oriented correctly, dimensions match the text; PDF is 4 pages and matches the xlsx tabs

Inspector 2:

- Z0 stack-ups recalculated from parallels and print: OP10 3.025, OP20 2.250, OP30 4.375, all correct
- Jaw top Z, grip and clearance recalculated: OP10 -1.290/.360/.110, OP20 -.515/.985/.175, OP30 -2.640/.860, all correct and within the form's fill-in rules
- Parallel choice: 1.375 is the only owned pair that meets OP10 grip and clearance; OP20 and OP30 had other choices, as the message says
- X0/Y0 and the flip: traced hole, keyway and bore coordinates in all three programs against the print; the front-to-back roll, bore end at stop and OP30 orientation are right
- Sketches: checked jaws, stop, hole positions, end-view handedness and flip diagram at full size; they match the text and print
- Tool sequence, deepest Z, RPM, feeds and comp checked against the posted code for all 14 tools; all match
- Cutter list checked against carousel, crib and holder sheets: crib numbers, bins, flute lengths, stickouts, holder counts and pockets to pull are all correct
- Wear comp direction and first-piece figures: D12 1.495 to 1.500, D9 .495 to .501, boring head 1.8454 to 1.8509, all correct
- Chamfer issue: T3 at Z-.210 is limited to .375 dia, and print note 3 needs .390-.420 and .420-.450, so the flag is correct
- NPT depth warning: 11/32 drill full diameter ends near Z-.497, so the Z-.495 limit is right
- Skin and raw band figures (.120, .020, .470, .195) and the .6245 wall between bore and keyway recalculated; all correct
- Check lists cover every individually toleranced size, overall thickness and all tapped holes
- The xlsx and the 4-page PDF carry the same content, with three setup pages with sketches and one cutter list; the blank Prepared by box is disclosed in the message

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OP10 (O07161, Vise 1, G54): 1.375 parallels is the only owned size that works. Stock bottom is Z-1.650, so grip = 1.735-1.375 = .360 (min .350), jaw top Z-1.290, lowest outside cut Z-1.180 (T2/T12), clearance .110 (min .100). Z0 = finished front face, 1.375+1.650 = 3.025 above vise bed; stock top Z+.100. X0 = finished left end, .125 right of the stop; Y0 = finished rear edge (part Y3.500), .125 toward operator from fixed jaw. Front side up.
   - The work **agrees**
2. OP20 (O07162, Vise 2, G55): front face down, back up. Program has bore at X1.75 and keyway at X3.375, and mounting holes at Y-.750/-2.875, so the part is rolled front-to-back: bearing-bore end stays LEFT at the stop and the print's bottom edge (Y0 on print) goes to the fixed jaw. X0 and Y0 both 0.000 from stop/jaw. Lowest outside cut Z-.340 (T12). .750 parallels: Z0 2.250 above bed, grip .985, jaw top Z-.515, clearance .175. (.875 parallels also meet the rules: Z0 2.375, grip .860, clearance .300.) Stock top Z+.150.
   - The work **agrees**
3. OP30 (O07163, Vise 1, G56, after all OP10/20 done): stands on the print's bottom edge, top edge (print Y3.500) up, back/keyway face against the fixed jaw, bearing-bore end left at the stop. X0, Y0 both 0.000. Z0 = top edge = parallel height + 3.500, e.g. 4.000 with .500 parallels (grip 1.235, jaw top Z-2.265); any owned parallel up to .875 gives the .750 grip. No cut leaves the part outline.
   - The work **agrees**
4. 15 tools in all. Standing: T1-T9 (T10 not used). Load six: T11 13/32 stub drill DS-0406, T12 1/2 3FL 2.0 LOC end mill EM-0500L, T13 boring head BH-2, T14 1/8 jobber drill DJ-0125, T15 11/32 stub drill DS-0344, T16 1/8-27 NPT tap TP-N125. Pull first: old 3/4 rougher in T11, 5/8 drill in T12, 1/4 ball end mill in T14.
   - The work **agrees**
5. Stickout for loaded tools (larger of deepest Z+.100 and flute length, up to next 1/8): T11 needs 1.730, flute 1.9375, set 2.000; T12 needs 1.630, LOC 2.000, set 2.000; T14 needs 1.170, flute 1.625, set 1.625; T15 needs .700, flute 1.6875, set 1.750; T16 1.375 and T13 2.500 from crib list. 1/2 ZrN end mill is plain shank so T12 goes in ER32, not the Weldon holder.
   - The work **agrees**
6. Deepest Z over the job: T1 0, T2 -1.180 (OP10), T3 -.540 (OP10 c'bore floor), T4 -.750, T5 -.600, T6 -.120, T7 -1.000, T8 -.850, T9 -.188, T11 -1.630, T12 -1.530 (OP10 thru bore), T13 -.557, T14 -1.070, T15 -.600, T16 -.470. All standing stickouts reach.
   - The work **agrees**
7. Only T12 (D12, in OP10 and OP20) and T9 (D9, OP20) use G41. D geometry 0.0000, wear +.0050 for first piece. D12 leaves the outside .005 over and the 1.500 bore .005 under; D9 leaves the keyway about .495, then is brought in to .500-.502. Boring head T13: preset 1.8454, finish dial to 1.8509 (middle of 1.8504-1.8514), insert pointing X+ at M19 with Setting 27 at X-.
   - The work **agrees**
8. Machine checks. OP10: bearing bore 1.8504 +.0010/-.0000 (T13), seat depth .560 +/-.003 (H12), bore 1.500 +/-.003 (D12), 4X 1/4-20. OP20: thickness 1.500 (G55 Z), keyway .500 +.002/-.000 (D9), keyway depth .188 +/-.003 (H9), bore to keyway 1.625 +/-.003 (G55 X). OP30: 3/8-16, 1/8-27 NPT L1 flush (H16). Cycle times from program headers: OP10 7:55, OP20 3:50, OP30 1:50.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
