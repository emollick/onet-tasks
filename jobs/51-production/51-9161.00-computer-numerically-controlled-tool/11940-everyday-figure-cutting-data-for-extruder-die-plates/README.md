# Figure cutting data for extruder die plates

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › everyday assignment for O\*NET task 11940

> **O\*NET task:** Calculate machine speed and feed ratios and the size and position of cuts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every speed, feed, depth of cut, cut position and machine hour for three stainless extruder die plates, and fill in the shop's cutting data sheet. |
|:---|:---|
| Employer (invented) | Merriton Petcare Company, Flagstaff Plant, Flagstaff, AZ |
| To hand over | Excel workbook (completed cutting data sheet) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Cunningham, Central Machine Shop  
> **To:** Alexis Ortega  
> **Date:** Thursday, December 10, 2026, 1:52 PM  
> **Subject:** FW: Line 3 die plates, WO 61873
>
> Hi Alexis,
>
> This one's yours if you can get to it, and thank you! Same die plate we always do for Line 3, except it's 17-4 now and the pockets are bigger, so the old numbers are no use and we're figuring it fresh.
>
> I need the cutting data sheet filled out for op 20, 30 and 40: every pass on the lathe, every tool on the mill, speeds, feeds, depths, where each cut starts and stops, and X/Y for all the holes. Blank form is attached. Use the MS-014 numbers, and the tools are the ones Yuki put on cart 6.
>
> No programs, Sara is keying those Monday night straight off your sheet. So anything she'd have to stop and ask about, put it in the notes. Oh, and fill in the TIME tab for all 3 plates, setup included. That's what Isabella is after below.
>
> Just the one Excel file back to me, the form filled in, by end of day tomorrow. Print, traveler, cert and tool list are all attached too.
>
> Thanks a bunch,  
> Betty
>
> ---------- Forwarded message ----------  
> **From:** Isabella Schmidt, Extrusion Maintenance  
> **To:** Betty Cunningham  
> **Date:** Wednesday, December 9, 2026, 4:20 PM  
> **Subject:** Line 3 die plates, WO 61873
>
> Hi Betty! Blanks came in yesterday, Diane says they look good. I need all three FD-4471 plates in the Line 3 cage by the 23rd, we pull the extruder apart on the 28th.
>
> Could you tell me how many hours you'll have on the lathe and on the mill? I'm trying to fit this around the gearbox job and my schedule is a mess, sorry.
>
> Isabella  
> isabella.schmidt@merritonpetcare.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CSM-118204\_Mill\_Cert.pdf](inputs/CSM-118204_Mill_Cert.pdf) · PDF, 41 KB
- [Cart6\_Tool\_List\_WO61873.xlsx](inputs/Cart6_Tool_List_WO61873.xlsx) · Excel workbook, 8 KB
- [FD-4471\_RevC\_Die\_Plate.pdf](inputs/FD-4471_RevC_Die_Plate.pdf) · PDF, 55 KB
- [MS-014-F2\_Cutting\_Data\_Sheet\_BLANK.xlsx](inputs/MS-014-F2_Cutting_Data_Sheet_BLANK.xlsx) · Excel workbook, 14 KB
- [MS-014\_RevF\_Speeds\_Feeds.pdf](inputs/MS-014_RevF_Speeds_Feeds.pdf) · PDF, 48 KB
- [WO\_61873\_Traveler.pdf](inputs/WO_61873_Traveler.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-014-F2\_Cutting\_Data\_Sheet\_WO61873.xlsx](output/MS-014-F2_Cutting_Data_Sheet_WO61873.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Betty,
>
> The cutting data sheet for WO 61873 is filled in and ready for Sara: op 20, 30 and 40, X/Y for all 42 holes, and the TIME tab.
>
> **Hours for Isabella, all 3 plates, setup included**
>
> | Machine | Run hr | Setup hr | Total hr |
> |---|---|---|---|
> | Lathe, L-07 | 2.44 | 1.50 | **3.94** |
> | Mill, VM-4 | 2.69 | 1.50 | **4.19** |
>
> That is machine time only. Bench and QC are extra, since the traveler has no hours for them. Backing the reamer and taps out would add about 0.08 hr on the mill, which is not in the total.
>
> **What to know before Monday**
> - **Pocket end mill holders:** at full pocket depth, the T6 and T7 holders come down level with the top of the fixture clamp. They clear it sideways as long as they are under Ø2.37 at the nose. Holder diameters aren't on Yuki's list, so please have someone measure both.
> - **Soft jaws:** they still need to be bored for op 30. I left that inside the traveler's .75 hr setup.
> - **Op 30 starts on raw stock:** op 20 leaves a ring of the raw Ø12.375 on the boss end. The flange passes start from there, not from 12.000.
> - **Op 20 jaw clearance:** the O.D. cut stops only .030 from the jaws, per the traveler.
>
> All of this is in Sara's notes on the JOB tab.
>
> **What I chose where MS-014 gives no number**
> - The bore runs .100 past the back face.
> - The mill clearance plane is Z+1.500, which is .500 over the clamp.
> - T6, T7 and T8 rapid down the already drilled D holes. Feeding down instead adds about 3 minutes a plate, or 0.15 hr for the job.
> - The reamer feeds back out.
>
> Speeds, feeds and depths of cut are straight from MS-014 Rev F, using the 17-4 H1150 row. The cert shows 32 HRC, so that row fits. The heaviest cuts are within power on both machines: 10.2 HP of 17.2 available on the lathe, and 6.5 of 11.6 on the mill.
>
> I put Alexis Ortega under Prepared by and dated it 12/11/2026.
>
> The file is `output/MS-014-F2_Cutting_Data_Sheet_WO61873.xlsx`.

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

- **Nothing**. Every pass, tool, hole position and time is filled in and agrees with the drawing, shop standard and tool list. The notes warn the operator about the tight spots, so programs can be keyed straight from it.
- **Nothing** (counts). Speeds, feeds, depths, hole positions and machine hours agree with the drawing, shop standard and tool list. The notes cover what the programmer would otherwise stop to ask, including clamp clearance and the few choices made.
- **Nothing**. Speeds, feeds, depths, hole positions and machine hours agree with the drawing, shop standard, tool list and traveler. Clearance risks and judgment calls are explained in the notes, so the operator can key programs directly from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sheet is complete and can be keyed as it stands. Speeds, feeds, depths, hole positions and machine hours all match the shop standard, print and tool list. The notes flag the real collision risks and own choices, and nothing wrong was found.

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
| What it does best | Every pass, tool and hole follows the shop standard correctly, including mid-tolerance sizes, corrected pocket feeds, and clearance warnings for jaws, clamp and raw ring. | Every pass, feed, depth and hole position follows the shop standard and print, with corrected centerline feeds and the raw-ring and clamp hazards flagged. | Every pass, feed, depth and hole position follows the shop standard and print, with live formulas and real clearance checks on jaws, clamp and holders. |
| What holds it back | The operator notes are dense, with ten packed paragraphs in small print that the programmer must dig through for key warnings. | The notes are dense, and a few checks, such as the end mill holder diameters, are left for the operator to measure. | The operator notes are dense, so the few must-do warnings sit among routine explanations and take careful reading. |
| Why this grade | The form is complete and the numbers check out against the print and shop standard. It warns of collision risks most people would miss, and gives clear lathe and mill hours, so the programmer can key from it. | The form is complete and the numbers check out against the print, shop standard and tool list. It catches traps many machinists would miss, so the programmer can key from it and the machine hours are usable. | The programmer could key straight from this sheet. The numbers match the shop's rules, machine hours are complete, and it warns about collisions and leftover material that many experienced machinists would leave unmentioned. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every cut, tool, hole position and time is filled in, and the figures I checked match the drawing, shop standard and tool list. The notes warn the programmer about the tight spots, so she can work straight from it.
- **Nothing** (counts). The speeds, feeds, depths, hole positions and hours agree with the shop standard, drawing and traveler. The notes cover the clearance risks, so Sara can key the programs from it and Isabella has her hours.
- **Nothing**. Every pass, tool, hole position and time is filled in and matches the print, shop standard and tool list. Likely collisions and judgement calls are flagged in the notes, so the operator can key programs straight from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sheet is complete and can be keyed from as it stands: speeds, feeds, depths, hole positions and machine hours all match the shop standard, print and traveler. It also warns the operator about the real clearance risks. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the real setup hazards, such as the leftover raw ring, tight jaw gap and holder-to-clamp clearance, alongside correct shop-standard speeds, feeds and depths. | Every pass, feed, depth and hole position follows the shop standard, and it spots the raw ring and holder clearance hazards before cutting starts. | Every pass, tool, feed, depth and hole position follows the shop standard, and holder, clamp and jaw clearances are worked out and flagged. |
| What holds it back | The operator notes are dense and the print is small, so Sara must read closely to pick out the critical warnings. | The operator notes are dense blocks of text, so a programmer on second shift must dig for the critical warnings. | The operator notes are packed into dense paragraphs in small print, so key warnings take some digging to find. |
| Why this grade | Every pass, tool, hole position and hour is filled in on the shop's form and follows its standard. It also warns of collision and leftover-material problems that many experienced machinists would miss. The programmer could work straight from it. | The sheet can be programmed from directly. Its numbers match the shop standard, print and tool list, the hours are right, and it warns of collision risks many experienced machinists would miss. | The operator could key programs straight from this sheet. The numbers check out against the print and shop standard, the hours are ready to forward, and it catches collision risks many experienced people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lathe op 20 and 30: reworked stock removal (1.765 to 1.645 to 1.500), pass splits, finish allowances, Z stops, raw ring at Z-.235 and the .030 jaw gap. All agree with the print, the traveler and MS-014.
- Lathe SFM, IPR, RPM and HP: match the 17-4 H1150 row, Table 5 and the boring bar 80% rule. 10.2 HP needed against 17.2 available is right.
- Lathe cut minutes: recalculated every pass independently. Op 20 is 10.16 and op 30 is 10.77, same as the sheet.
- Mill RPM and feeds: rounding down to 10, chip loads, centerline feed corrections and tap feeds are all correct.
- Mill final Z depths: drill points plus .060, reamer plus .100, tap chamfer lengths, pocket and chamfer depths are all correct.
- Mill clearances: checked holder noses and tool paths against the Ø4.250 x 1.00 clamp, the boss and the .500 fixture relief. The Ø2.37 holder limit, the .04 pass at the clamp and the .142 tap clearance are right.
- Hole positions: recalculated all 42 X/Y from the print hole table, including B2 at 240°. No errors beyond rounding.
- TIME tab: cut time, index and tool changes, 130 hole moves, load, gauge and setup give 3.94 hr on L-07 and 4.19 hr on VM-4. These match the message.
- Time left out: feeding down the open D holes comes to 3.0 min per plate and backing out the reamer and taps to 1.7 min. Both are stated openly with the right amounts.
- Mid-tolerance sizes, chamfer coordinates, material, heat, hardness and blank size match the print, cert and traveler.
- Form and layout: original form kept, all tabs filled, no hidden sheets, rows or columns, and no cut-off text on the JOB and mill pages rendered at full size.

Inspector 2:

- Material row: the cert shows 32 HRC, H1150, so the 28-37 HRC row applies. All SFM, IPR and chip loads match MS-014 Rev F, including boring at 80% and the Table 5 finish feeds by nose radius.
- Op 20 passes: 1.765 to 1.645 overall, O.D. stock split, finish allowances, jaw start at Z-1.295 and cut end at Z-1.265 all check.
- Op 30 passes: the .145 face stock, two .125 flange passes, raw 12.375 ring down to Z-.235, 9.497 boss, 2.501 bore in two equal roughs and chamfer points all check.
- Lathe RPM, HP and cut minutes recalculated: 10.2 HP needed against 17.2 available at 100 RPM. Op 20 is 10.16 min and op 30 is 10.77 min. Both match.
- Mill RPM rounded down, feeds, 140-degree point lengths, thru and blind depths, and reamer and tap depths recalculated. All match.
- Pocket and chamfer interpolation: path radii .303, .313 and .3775, and centerline feeds 13.1, 12.7 and 5.3 IPM, are correct.
- Clearances: T6/T7 holder limit of 2.37 dia, T5 holder .21 above the clamp, T8 .04 from the clamp, and T10 .142 off the relief floor all check.
- All 42 hole X/Y positions recalculated from the print angles and bolt circles, with no errors. Quantities and B at 30 and 240 degrees match Rev C.
- TIME tab: tool changes, 130 hole positions, load and gauge, and setup hours check. Lathe is 3.94 hr and mill is 4.19 hr, matching the message.
- The pocket feed-down (about 3 min per plate) and the reamer and tap back-out (about 1.7 min per plate) are left out of the total. Both are disclosed and the amounts are correct.
- Blank form headings are intact, all tabs are filled in, and the page images viewed (JOB, op 20, 30, 40, first HOLE POSITIONS page, TIME) show no cut-off or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Op 20 lathe passes: cert and print give 17-4 PH H1150 at 32 HRC, so rough 325 SFM / .012 IPR, finish 425 SFM. Face 1.765 to 1.645 (.120 off): one rough at .100 leaving .020, then finish at .0055 IPR (63 Ra, 1/64 nose). OD: rough 12.375 to 12.201 to 12.0275 (two passes about .087 per side), finish to 11.9975 at .0075 IPR (125 Ra), all to Z-1.265. Reference RPM about 100 at 12.375 dia and 552 at 2.25 dia; clamp 800.
   - The work **agrees**
2. Op 30 lathe passes: face .145 off as one .125 rough to Z+.020 plus .020 finish; boss step roughed to 9.527 dia in two .125 passes (Z-.105, Z-.230); finish boss face .0055 IPR, boss OD to 9.497 at .0040 IPR (32 Ra), flange face at Z-.250 at .0075 IPR. Bore at 80% speed: 2.250 to 2.3655 to 2.481 (260 SFM, .008 IPR), finish 2.501 at 340 SFM, .0055 IPR. Heaviest rough is about 10.2 HP (about 430 ft-lb at 100 rpm), within L-07 limits.
   - The work **agrees**
3. Op 40 drills at 160 SFM: 7/8 = 690 rpm, 6.2 IPM, Z-1.719; 17/32 = 1150 rpm, 9.2 IPM, Z-1.657; 31/64 = 1260 rpm, 7.6 IPM, Z-1.648; 27/64 = 1440 rpm, 8.6 IPM, Z-1.637; No. 7 = 3040 rpm, 12.2 IPM, Z-.787. Depths are the 140 degree point length plus .060 past Z-1.500 on through holes. 7/8 drill needs about 6.5 HP.
   - The work **agrees**
4. Pocket D, 1/2 in 5-flute end mill: rough 1910 rpm, 23.9 IPM at the edge = 13.1 IPM at tool centerline, three axial passes of about .248 to Z-.745, rough dia 1.106 (path radius .303). Finish 2290 rpm, 22.9 IPM at the edge = 12.7 IPM at centerline, one pass to Z-.750 at 1.126 dia (path radius .313).
   - The work **agrees**
5. Ream and tap: .5002 reamer 340 rpm, 4.1 IPM, Z-1.600. 1/2-13 tap 150 rpm, 11.538 IPM, Z-1.858. 1/4-20 tap 300 rpm, 15.000 IPM, Z-.625. Chamfer mill 1010 rpm, 8.1 IPM: point at Z-.530 for hole A, Z-.515 for holes B and C, Z-.140 for hole E; pocket D interpolated with the point at Z-.200 on a .3775 path radius at about 5.3 IPM.
   - The work **agrees**
6. Flange holes A, B and C start .250 below Z0, so their R plane is Z-.150; the tool must go up above the boss between widely spaced flange holes (C and B) and above the 1.00 clamp when crossing the center. Pocket D and hole E use R plane Z+.100.
   - The work **agrees**
7. 42 hole positions from X0 Y0 at bore center, radius x cos / sin of the angle CCW from +X. Checks: A at 15 deg = 5.1919, 1.3912; B at 30 deg = 4.6549, 2.6875 and at 240 deg = -2.6875, -4.6549; C at 0 deg = 5.3750, 0; D at 11.25 deg = 3.5553, .7072; E at 45 deg = 1.9445, 1.9445.
   - The work **agrees**
8. Machine time for 3 plates with setup: L-07 about 3.9 h (op 20 about 23.9 min per piece, 1.95 h with setup; op 30 about 24.8 min, 1.99 h), VM-4 about 4.2 h (about 54.7 min per piece, of which 32.9 min is cutting, plus 1.5 h setup). A few minutes either way from how approach and tool changes are counted is fine.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [11940-everyday](../../../../grader-tests/11940-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
