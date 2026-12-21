# Revise two CNC programs to drawing Rev D

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › everyday assignment for O\*NET task 11955

> **O\*NET task:** Implement changes to machine programs, and enter new specifications, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update the milling programs and setup sheets for a bottling-line star wheel and guide so they match a customer's revised drawing. |
|:---|:---|
| Employer (invented) | Bellwood Engineered Plastics, Inc., Richmond, VA |
| To hand over | Two revised CNC programs and a setup sheet workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 5, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Wheeler, Manager of Packaging Engineering, Chickahominy Beverage Packers, Inc.  
> **To:** Josiah Rojas, CNC Programming <jrojas@bellwoodengineeredplastics.com>  
> **Cc:** James Morrison <jmorrison@bellwoodengineeredplastics.com>  
> **Date:** Tuesday, January 13, 2026, 8:42 AM  
> **Subject:** ECN 0583, drawing 4417 Rev D: revised programs O2417 and O2418
>
> Dear Mr. Rojas,
>
> Please find attached ECN 0583 and drawing 4417 Rev D, covering the infeed star wheel (4417-01) and outer guide (4417-02) for our Line 2 filler. Both parts change to suit the 2.875 in. bottle.
>
> We request that you revise the two machine programs now on file at Rev C to the Rev D drawing, and bring the setup sheets up to the same revision. The parts will run on your machine M6 in the existing fixtures, with the tools standing in that machine, and the work should follow your standard PS-07.
>
> Kindly return the following to me by the close of business on Friday, January 16:
>
> 1. O2417_RevD.nc, the complete program for the star wheel
> 2. O2418_RevD.nc, the complete program for the outer guide
> 3. 4417_Setup_Sheets_RevD.xlsx, with one tab for each program
>
> Under our supply agreement, Packaging Engineering releases the programs and setup sheets before any material is cut. Ms. Zhou will review them against the drawing on Monday, and we expect to authorize the first article set that week. The Rev C files should remain as they are, since we will continue to order spares for the 2.620 in. bottle.
>
> Mr. Morrison has confirmed that your current programs, setup sheets, M6 tool library and PS-07 have been placed in the job folder with our two documents.
>
> Thank you for your attention to this matter.
>
> Yours sincerely,
>
> Regina Wheeler  
> Manager of Packaging Engineering  
> Chickahominy Beverage Packers, Inc.  
> Ashland, Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4417\_RevD\_Infeed\_Star\_and\_Guide.pdf](inputs/4417_RevD_Infeed_Star_and_Guide.pdf) · PDF, 46 KB
- [4417\_Setup\_Sheets\_RevC.xlsx](inputs/4417_Setup_Sheets_RevC.xlsx) · Excel workbook, 12 KB
- [ECN\_0583.pdf](inputs/ECN_0583.pdf) · PDF, 44 KB
- [M6\_Tool\_Library.xlsx](inputs/M6_Tool_Library.xlsx) · Excel workbook, 8 KB
- [O2417\_RevC.nc](inputs/O2417_RevC.nc) · machine code (G-code), 4 KB
- [O2418\_RevC.nc](inputs/O2418_RevC.nc) · machine code (G-code), 2 KB
- [PS-07\_Mill\_Programs\_and\_Setup\_Sheets.docx](inputs/PS-07_Mill_Programs_and_Setup_Sheets.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4417\_Setup\_Sheets\_RevD.xlsx](output/4417_Setup_Sheets_RevD.xlsx) · Excel workbook, 14 KB
- [O2417\_RevD.nc](output/O2417_RevD.nc) · machine code (G-code), 5 KB
- [O2418\_RevD.nc](output/O2418_RevD.nc) · machine code (G-code), 3 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Wheeler,
>
> The two Rev D programs and the setup sheet workbook are ready for Ms. Zhou's review on Monday. All ten ECN 0583 changes are in. The existing fixtures and the tools standing in M6 cover the work.
>
> I checked the programs on the computer by plotting the cutter paths against the Rev D drawing. The star and guide outlines agree within .0002 in., with no gouges. The programs have not been run on M6, so cycle time is shown as FIRST RUN. Nothing will be cut until you release them.
>
> **Changes caused by the 1.000 in. thickness**
> - **End mill:** T17, the long 1/2 in. end mill, replaces T3 in both programs. The through cut is now 1.030 deep, and T3 has only 1.00 of flute. T17 runs at its own library speed and feed, and roughing takes three passes instead of two.
> - **Guide slots:** These take four passes instead of three. Slot size and location are unchanged.
> - **Guide hold-down screws:** These go from 3/8-16 x 2.00 to 2.25. The 2.00 screws would leave only .435 of thread in the fixture, and PS-07 requires .563.
> - **Star hold-down screws:** These stay at 5/16-18 x 1.50 because the deeper counterbore offsets the thicker blank. There are now six, so the spoilboard needs six clearance holes.
>
> **For Ms. Zhou's review**
> - **Change flags:** (D) marks each changed or added cutting block and each changed hole position. For engraving, the flag is on the line above, as PS-07 requires.
> - **Tolerances:** The hub bore is programmed at 3.251, the middle of its band. The dowel hole is finished with the .3765 reamer.
> - **Bracket holes:** The tap runs to .650 and the drill point to .810, which gives the drawing's .600 thread and .750 full-diameter drill depth.
> - **Inspection limits:** Where the drawing gives no tolerance on a new feature, I used its note 1. Points P1 through P4 are listed for reference only.
>
> **Please confirm**
> 1. Is the .600 thread depth a minimum? I listed it for inspection as .600 nominal, .595 minimum, with no upper limit. If you want ±.005, only the setup sheet changes.
> 2. Are the preparer and date acceptable? The programs and sheets show J. Rojas (JR), January 13, 2026, taken from your request. Please tell me if the release record should read differently.
>
> The Rev C files are unchanged and remain available for 2.620 bottle spares.
>
> Files are in output/:
> - O2417_RevD.nc
> - O2418_RevD.nc
> - 4417_Setup_Sheets_RevD.xlsx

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

- **Nothing**. Both programs and setup sheets match the new drawing, the change notice and the shop standard. Depths, tools, screw lengths and inspection limits check out, so they can go straight to the customer's planned review.
- **Nothing** (counts). Every drawing change is in both machine programs, with correct depths, tools, screw lengths and positions. The setup sheets match the programs and the shop standard, so the customer can review them as they stand.
- **Nothing**. Both programs and the setup sheets carry every change on the new drawing. Cutting depths, tools, speeds, screw lengths and inspection limits agree with the shop standard and tool list, so they can go to review as they are.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both programs and the setup sheets carry every Rev D change correctly, including the longer cutter and longer guide screws that the thicker material requires. Coordinates, depths, speeds and inspection limits match the drawing and shop standard, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every drawing change is carried correctly into both programs, including depths, equal passes, the longer end mill and the guide's longer screws. | It catches the knock-on effects of thicker stock: a longer end mill, re-split depth passes, and longer guide screws with the thread engagement worked out. | It catches the knock-on effects of thicker stock: a longer cutter, recalculated drill depths and passes, and longer guide screws with thread engagement worked out. |
| What holds it back | It has no short cover note telling the customer's reviewer about the tool swap, longer screws and new spoilboard holes. | It carries no short note telling the reviewer about the tool and screw changes; these appear only in the headers, setup steps and history. | Spindle speed and tool-change lines altered for the new cutter carry no revision flag, and no short note points the reviewer to the tool and screw changes. |
| Why this grade | The programs match the new drawing and shop rules, and the setup sheets agree with them. It avoids the traps, such as a too-short cutter and screws, where many experienced programmers would slip at least once. | Every drawing change is in the programs with correct coordinates and depths, and the setup sheets agree. It also avoids the traps of short cutter flutes and short screws, where many experienced programmers would slip at least once. | Every drawing change is in both programs, and depths, offsets and speeds follow the shop standard. The setup sheets match the programs and cover the new inspections. Most programmers would miss at least one of the hidden consequences. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every drawing change is in both programs. Depths, tool choice, screw lengths and inspection limits follow the shop's standard, and the setup sheets match the programs. It can go to the customer's planned review as it stands.
- **Nothing** (counts). All ten drawing changes are in both programs. Depths, tools, speeds and screw lengths follow the shop standard, and the setup sheets match the programs. The two questions raised don't stop the review.
- **Nothing**. Both programs carry all ten drawing changes, with correct depths, tools, speeds and screw lengths under the shop standard. The setup sheets match the programs, so they can go straight to the customer's planned review.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both machine programs and the setup sheets carry all ten drawing changes correctly, including the knock-on ones: a longer cutter, extra passes and longer guide screws. Checked against the drawing, tool list and shop standard, nothing was found wrong.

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
| What it does best | It catches the knock-on effects of the thicker blank: a longer cutter, extra passes, longer guide screws and new spoilboard holes. | It carries all ten drawing changes through correctly and catches the knock-on effects of thicker material on cutter, passes and screw length. | It catches the knock-on effects of thicker stock: a longer end mill, extra depth passes and longer guide screws, all carried consistently through programs and sheets. |
| What holds it back | Small judgment calls, such as the thread depth limit and the preparer's name and date, are left for the customer to confirm. | Long inspection and history entries are cramped, and the thread-depth limit is left for the customer to confirm. | The thread depth limit is left as an open question for the customer, and some setup sheet cells are dense to read at the machine. |
| Why this grade | All ten drawing changes are correctly made, and depths, tools and screws follow the shop standard. Setup sheets match the programs. Many experienced programmers would miss at least one of these hidden consequences. | Every depth, coordinate, tool and screw length I checked matches the drawing and shop standard. It avoids traps many programmers would miss, such as a too-short cutter and screws, and explains them clearly for the reviewer. | All ten drawing changes are correct, and the hidden problems caused by thicker material were found and fixed. Programs, setup sheets and shop rules agree. Many experienced programmers would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed pocket tangent points P1/P2 and guide lead-in points P3/P4 from the radii: they match the drawing tables and the programs to four decimals. Programmed arcs solve to centres within .0003 of nominal.
- Compared both Rev D programs line by line with Rev C: all ten ECN 0583 changes are present, nothing unrelated changed, and no (C) flags or T3/H03/D3/D53 calls remain.
- Checked hole positions: dowel at X1.9486 Y1.125, lightening holes on 9.750 BC at 4.875 and 2.4375/4.2219, 6X hub holes by G70 L6, bracket holes at X2.0/3.5 Y9.9. All correct.
- Recalculated depths to PS-07 section 4: T2 1.1331, T11 1.1378, T12 1.100, T7 .8103, tap .650, through cuts 1.030. All correct.
- Checked depth per pass and flute length: T17 takes 3 x .3433 (limit .400), T6 takes 4 x .2575 (limit .300). Flutes of 1.50 and 1.125 both exceed 1.030.
- Checked speeds, feeds, plunge rates, H and D numbers and D values against the M6 tool library for every tool used: all match.
- Checked screw engagement: star .600 against .469 required, guide with 2.25 screws .685 against .563 required, and the 2.00 screw would give .435. M00 messages match the setup sheets.
- Checked hub bore programmed at 3.251 mid-band, roughing D leaving .015 per side, and (D) flags, including flags on the line above each G47 block: all to PS-07.
- Checked both setup sheet tabs against the programs, drawing and PS-07 section 8: tool order, offsets, inspection limits, FIRST RUN and history agree. Page images are readable.
- Checked the figures and claims in the message against the files: the ones that can be checked are correct.

Inspector 2:

- Star pocket P1/P2 worked out independently for R1.4675, R.125 tips, R7.125 OD: 6.9833/1.4139 and 6.9219/1.2801. Matches the drawing table and N6000.
- Guide P3/P4 worked out independently for R9.137 and the R.500 lead-in: 6.8052/6.8052 and 6.1169/6.7873. Matches the drawing and N4000.
- Traced all arcs in N6000 and N4000: directions and radii are consistent. The finish, rough and chamfer offsets on the star pocket showed no gouge.
- Hole positions: lightening holes on 9.750 BC, dowel at 30 degrees (1.9486, 1.1250), 6X G70 bolt circle and bracket holes at X2.0/X3.5 Y9.9 are all correct.
- Drill depths under PS-07 4.2: 1.1331, 1.1378 and .8103 are correct. Reamer depth 1.100 and tap depth .650 are correct.
- Pass depths: 1.03/3 = .3433 (limit .400) and 1.03/4 = .2575 (limit .300). Both are within limits and equal.
- Flute length: T17 at 1.50 and T6 at 1.125 both exceed 1.030. Replacing T3 (1.00) was necessary.
- Speeds, feeds, plunge rates and H and D numbers for every tool match the M6 library, including D17/D67 and the S7500 F60 F15 values.
- Screw engagement: star 1.50-.40-.50 = .600 (minimum .469). Guide 2.25-1.565 = .685 (minimum .563), and 2.00 would give .435. The M00 messages match.
- Mid-band programming: hub bore I1.6255 gives 3.251, and the .3765 reamer suits .376 +.001/-.000.
- Line-by-line comparison with the Rev C programs: all ten ECN changes are in, unlisted features are unchanged, old (C) flags are removed, (D) flags are placed correctly, and G47 flags sit on the line above.
- Clearances: engraving, lightening holes, pockets, screw heads and corner clamps do not interfere at the new sizes.
- Setup sheets: header, steps, tool order, offsets, inspection limits and history agree with the programs, drawing and PS-07. Page images are readable with nothing cut off.
- Statements in message.md checked against the files: they hold, and the assumptions on thread depth limits and preparer/date are disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Through contours, bores and slots go to Z-1.030 (1.000 thickness + .030, PS-07 4.1). Equal passes: three for the 1/2 end mill (about Z-.3433, -.6867, -1.03; max .400) and four for the 3/8 end mill slots (Z-.2575, -.515, -.7725, -1.03; max .300). T6 stays, flute length 1.125.
   - The work **agrees**
2. T3 (1.000 flute length) cannot cut 1.030 deep, so T17 replaces it in both programs: H17, finish D17 = .500, rough D67 = .530, S7500, F60, plunge F15 from the tool library.
   - The work **agrees**
3. Star pocket: R1.4675 in both the G13 rough (K1.4675) and the profile. Tangent points X6.9833 Y+/-1.4139 and X6.9219 Y+/-1.2801. Outside diameter, OD lead points and chamfer Z-.1 with D9 are unchanged.
   - The work **agrees**
4. Star hub: bore programmed to mid-tolerance 3.251 diameter (K/I 1.6255). Bolt holes 6X (G70 L6) in spot, drill (Z-1.133) and counterbore (Z-.600). Dowel hole added at X1.9486 Y1.1250: spot, T11 23/64 drill to Z-1.138, T12 .3765 reamer G85 to Z-1.100, S800 F10.
   - The work **agrees**
5. Star lightening holes move to a 4.875 radius: X+/-4.875 Y0 and X+/-2.4375 Y+/-4.2219.
   - The work **agrees**
6. Guide: face radius R9.137 with points X+/-6.8052 Y6.8052 and X+/-6.1169 Y6.7873. Outer points X+/-7.5952 Y7.957 and X+/-7.5993 Y7.5993 are unchanged.
   - The work **agrees**
7. Guide bracket holes added at X2.000 and X3.500, Y9.900: T1 spot Z-.1, T7 No. 7 drill G83 to Z-.810 (.750 + .3 x .201), T10 tap G84 to Z-.650 (.600 + .050 pitch) at S500 F25.
   - The work **agrees**
8. Text, flags and setup sheets: engraving reads REV D and 2.875 BTL on both parts; changed blocks are flagged (D) and old (C) flags removed; blanks 1.000 thick; star M00 calls 6X 5/16-18 x 1.50 (.60 engagement, length unchanged); guide screws go from 2.00 to 2.25 long (2.00 gives only .435 engagement against .563 required); inspection limits updated, e.g. hub bore 3.250-3.252, pocket R 1.4625-1.4725, guide R 9.132-9.142, thickness .985-1.015, counterbore .595-.605, dowel .376-.377; cycle time FIRST RUN.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
