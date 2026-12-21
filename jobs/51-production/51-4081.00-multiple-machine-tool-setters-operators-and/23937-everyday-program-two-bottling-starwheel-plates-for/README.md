# Program two bottling starwheel plates for CNC milling

[All jobs](../../../README.md) › [Production](../../README.md) › [Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 23937

> **O\*NET task:** Write programs for computer numerical control (CNC) machines to cut metal and plastic materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write two ready-to-run Haas mill programs that cut the upper and lower plastic plates of a 12-pocket bottle starwheel from the print, CAD files and tool list. |
|:---|:---|
| Employer (invented) | Trout River Change Parts, Inc., Jacksonville, FL |
| To hand over | Two CNC mill programs (O04471.nc and O04472.nc) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 60 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket NC-0642** | Queue: CNC Programming | Priority: Normal  
> **Opened:** Wed 02/11/2026 8:12 AM  
> **Opened by:** Silvia Medina, Production Control  
> **Assigned to:** Jesse Foster  
> **WO:** 26-0318, Okeefe Springs Bottling, Line 2 infeed starwheel  
> **Need by:** Fri 02/13, before second shift
>
> **New programs: SW-4417-U and SW-4417-L**
>
> Hey Jesse,
>
> Got a 12-pocket starwheel for Okeefe's new 500 mL bottle, upper and lower plate, and neither one has a program yet. Can you write them for VF-3SS #2?
>
> - Upper, SW-4417-U: **O04471.nc**
> - Lower, SW-4417-L: **O04472.nc**
>
> Both Rev B. Same pocket profile on both, the hub holes and slots are different. They should be ready to load, posted for the Haas and written to our shop standard. Ngozi is running them Friday night and she's got plenty going on, so she should be able to load one, set her zeros and go without editing anything.
>
> Agnieszka already worked out the process and picked the tools. Please stick with her sequence, speeds and feeds. The tools are in the carousel and the comp values are already on the control. Blanks are cut and planed.
>
> Attached:
> - SW-4417_RevB.pdf: print, sheet 1 upper, sheet 2 lower
> - SW-4417-U_RevB.dxf and SW-4417-L_RevB.dxf: Deepa's geometry, full size, zero at the bore center
> - PS-4417_process_and_tools.xlsx: process, tool list, D offsets
> - FX-2231_setup_sheet.pdf: Nick's fixture sheet with the clamps
> - CNC-STD-03_RevE_mill_programming.docx: shop standard
> - O04388.nc: the neck guide spacer Nick programmed last month. It ran great, so copy the layout if you like.
>
> Just attach the two .nc files to this ticket when you're done. No setup sheet needed, we have Nick's.
>
> Thanks!  
> Silvia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CNC-STD-03\_RevE\_mill\_programming.docx](inputs/CNC-STD-03_RevE_mill_programming.docx) · Word document, 39 KB
- [FX-2231\_setup\_sheet.pdf](inputs/FX-2231_setup_sheet.pdf) · PDF, 42 KB
- [O04388.nc](inputs/O04388.nc) · machine code (G-code), 2 KB
- [PS-4417\_process\_and\_tools.xlsx](inputs/PS-4417_process_and_tools.xlsx) · Excel workbook, 10 KB
- [SW-4417-L\_RevB.dxf](inputs/SW-4417-L_RevB.dxf) · CAD drawing (DXF), 20 KB
- [SW-4417-U\_RevB.dxf](inputs/SW-4417-U_RevB.dxf) · CAD drawing (DXF), 21 KB
- [SW-4417\_RevB.pdf](inputs/SW-4417_RevB.pdf) · PDF, 97 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [O04471.nc](output/O04471.nc) · machine code (G-code), 15 KB
- [O04472.nc](output/O04472.nc) · machine code (G-code), 17 KB

Covering note. The graders had it too.

> Silvia, both programs are done and follow Agnieszka's sequence, speeds and feeds.
>
> - **O04471.nc**: SW-4417-U Rev B, upper
> - **O04472.nc**: SW-4417-L Rev B, lower
>
> **Check before Ngozi loads the upper: the H06 length on the counterbore.** The tool list doesn't say where it was touched off. I programmed the depth from the cutting edge, not the tip of the .50 pilot, and the header says so.
> - If H06 was set at the pilot tip, the tool stops above the part and cuts no counterbore. Nothing gets damaged.
> - To fix it, reset H06 to the cutting edge and restart at N500. No program edit is needed.
>
> **What I checked:** I ran both files through a separate toolpath check against Deepa's DXFs, using the D values on Agnieszka's sheet.
> - The profile, bore and slots came out to size with no gouges.
> - The toolpaths stay clear of the corner clamps and the center clamp.
> - The programs have not been on a control, so please have Ngozi run graphics on each before the first piece.
>
> **Choices I made:**
> - **Tolerances:** I aimed at mid-tolerance on two features with one-sided tolerances. The bore is programmed at 2.501 (print 2.500 +.002/-.000) and the counterbore at .317 deep (print .312 +.010/-.000).
> - **Slots:** One pass down the middle leaves too much for finishing, about .125 per side on the upper. I added a roughing pass along the walls using D29 on the upper and D28 on the lower.
> - **Finish passes:** The bore and slots finish at full depth in one pass, the same way Agnieszka calls out the profile. The depth-of-cut limits are held on all roughing.
> - **Profile start and stop:** The cutter enters and leaves on a tooth tip, so there is no witness mark in the pockets.
> - **Counterbore clearance:** That tool stays at Z.6 between holes instead of the standard .1, so the pilot clears the part.
> - **Header:** The programmer line reads JF 02/11/26, from the ticket. Jesse should change it if he wants it different.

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

- **Nothing**. Both programs match the drawing geometry, the planned tools, speeds, depths and sequence, the clamp clearances and the shop standard. The operator can load them, set zeros and run without editing.
- **Nothing** (counts). Both machine programs match the drawings, the planned tools, speeds and cutting depths, and the shop's rules. They stop for the clamp change and stay clear of the clamps, so the operator can load and run them unedited.
- **Nothing**. Both programs match the drawings, the planned sequence, tools, speeds and depths. Tool moves stay clear of the clamps, and the operator stop is in the right place. Ngozi can load them, set her zeros and run.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both programs match the drawings, process sheet and shop standard on shape, hole positions, depths, speeds and order of work. The mid-program stop and clamp clearances are handled safely. I found no mistakes, and both look ready to load.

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
| What it does best | Both programs match the drawing geometry, process sheet, depth limits and clamp clearances, so the operator can load and run them without editing. | Both programs match the drawing geometry, process sheet and shop standard closely enough to load and run without any editing. | Both programs match the drawing geometry, the process sheet and the shop standard, so the operator can load, set zeros and run without edits. |
| What holds it back | The long profile is written out in full four times instead of using a local subprogram, which makes any later edit slower. | Profile moves are written out in full three or four times per file, making the programs long to scroll and check at the control. | Long repeated toolpath blocks, with no subprograms, make the files longer to read or correct at the machine. |
| Why this grade | Both machine programs are complete and follow the specified tools, speeds and shop rules. They avoid easy traps such as the counterbore pilot hitting the plate, cutting too deep or striking clamps. Most programmers would slip somewhere. | Every profile, slot and hole position matches the supplied geometry. Depths, speeds, offsets and the clamp stop follow the paperwork, including easily missed traps. Most programmers would leave at least one slip for the night operator. | Every contour point matches the CAD file, and depths, speeds, offsets and clamp stop follow the instructions. It also avoids easy traps, such as dragging the counterbore pilot between holes. Most programmers would leave at least one slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the drawings, process sheet, clamp limits and shop standard, so the operator can load and run them. The one open question, how one tool's length was set, is flagged clearly and fails harmlessly.
- **Nothing** (counts). Both programs match the drawings, process sheet, clamp limits and shop standard. Cuts, depths and speeds check out. The one uncertainty, how the counterbore tool was measured, is clearly flagged and does no damage if wrong.
- **Nothing**. Both programs match the drawings, the planned tools, speeds and depths, and the shop's rules. Clamps are avoided. The counterbore tool length query is a quick look during normal setup and needs no program change.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both machine programs match the drawings, process sheet, clamp layout and shop standard, and no mistakes were found. The message rightly asks for one tool-length check on the upper plate and a graphics run before the first piece.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Both programs match the drawing geometry, process sheet, clamp limits and shop standard, so the operator can load and run them unedited. | Both programs follow the print, process sheet, clamp limits and shop standard closely enough to load and run without editing. | Both programs match the drawing geometry, follow the planned tools, speeds and feeds, and respect every clamp, depth and shop-standard rule. |
| What holds it back | The counterbore tool length reference is left for someone to confirm before the upper plate runs, and neither program has been on a control. | The counterbore tool's length reference is left for the shop to confirm before the upper plate runs, and the covering message is long. | The counterbore tool's length reference is left for someone to confirm before running, so the upper is not quite load-and-go. |
| Why this grade | The cutting paths match the drawings, and speeds, depths, clamps and stops follow the shop's rules. It also catches a tool-setting question many would miss and explains the fix. Most programmers would leave a slip or two. | Sizes, depths, speeds, clamp clearances and the operator stop all match the paperwork. It catches traps many programmers miss, such as the counterbore pilot's clearance and slot stock, and honestly says the programs are unproven on a machine. | The cutting paths match the supplied drawings to within a few ten-thousandths, and the easy-to-miss traps are handled. Most working programmers would slip somewhere across two parts; this can go to the machine after a normal graphics check. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed both DXFs and simulated the compensated toolpaths with the D values on the process sheet. Finished profile is within .0001 of the DXF and the rough pass leaves .015 per side.
- Slots on both plates finish within about .00015 of the DXF with no gouge. Roughing clears the middle with no islands.
- Bore G13 roughs to .015 per side and finishes at 2.501 diameter, inside 2.500 +.002/-.000. Direction is climb.
- Hole positions match the DXF. Spot sizes are .30 on the upper bolt holes, .34 on the lower, .27 on the dowels and .125 on the index mark.
- Drill, ream and tap depths allow for the point or lead and stay above Z-1.35. Tap feed 50.0 equals 900/18.
- Counterbore depth .317 is in tolerance. R.6 keeps the .50 pilot .1 above the part, and what the message says about the H06 length works out.
- Depth per pass is .3875 for T9 and .2583 to .2584 for T8, inside the roughing limits. Break-through is Z-.775.
- Speeds, feeds, pecks, dwells, and H and D numbers match the tool list for every tool.
- Chamfer with D21 at Z-.100 gives .030 and the path does not gouge.
- Profile cuts clear the corner clamp zones by more than 1.1 in and the 5.00 washer by more than 2.1 in. The leftover frame stays in one piece.
- Arc start and end radii agree within .0002 on every arc. No compensated radius goes negative, and lead-in and lead-out fall on a tooth tip.
- Checked against CNC-STD-03: header, tool list, safe lines, staging, air codes, M00 block, G53 Y0 and end of program all conform. Files are plain upper-case ASCII.
- Engraving text, start point, height and depth match each print sheet.
- The profile sections of the two programs are identical, as the print requires.

Inspector 2:

- Simulated the compensated toolpath of both files against the Rev B DXFs (D09, D29, D08, D28, D21): profile arcs match within .0001 and slot arcs within .0002. Pocket R is 1.330 (Rev B). No real gouge and no uncut wall.
- Rough stock: .015/side on the profile and upper slots, and .010/side on the lower slots, as the process sheet calls for.
- Arc I/J start and end radius mismatch is .00014 at worst. All arc words have decimals and at most four places.
- Comp on/off: always a G01 move at least one tool radius long. Finish cuts arc on and off and climb. Profile entry and exit are on a tooth tip, not in a pocket.
- Hole positions: 6 bolt, 2 dowel and the index mark match both DXFs.
- Hole depths: drill points clear .750, the tap gives full thread out the bottom (Z-1.03 with a 4-thread lead), spots give .34, .27 and .125 diameters, and the upper bolt spot is .30, under the .34 limit.
- Counterbore: Z-.317 is inside .312 +.010/-.000. The R.6 plane keeps the .50 pilot .10 above the part. The message is right about what happens if H06 was set at the pilot tip.
- Bore G13: roughing steps clear all of the core with no slug. The finish is 2.501, inside 2.500 +.002/-.000.
- Speeds, feeds, pecks, dwells, tap feed (900/18 = 50.0), roughing depth of cut (.3875 and .2583) and Z-.775 breakthrough all match the process sheet.
- Clamps: the profile path stays more than 1.1 in. from the corner clamp zones and more than 2.1 in. from the center washer. Nothing crosses the hub after the M00.
- Shop standard: header, tool lists, safe lines, tool staging, dry air codes, G47 text and start point, M00 block and end of program all conform in both files.
- Message claims (slot stock about .125 per side, tolerance targets, clearances, no gouges) agree with the files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. Both programs match print, process, fixture and shop standard; the flagged H06 touch-off is a safe, normal setup check disclosed in the message, not a program defect. Ngozi can load, graphics-check as instructed, and run them as stands.
- **GPT-6.1 Terra (OpenAI): 60 minutes**. The bore and slot finishes exceed the process sheet’s stated depth limits. The upper program also depends on an unconfirmed counterbore tool-length setting.
  - Revise the bore and slot finishing passes in both programs to meet the specified cutting-depth limits, or obtain approval for the deeper passes. (50 minutes)
  - Confirm how the installed counterbore is measured and align its tool-length setting with the upper program before running it. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Profile (both plates): 12 pockets R1.330 centered on a 12.000 dia circle, OD 11.500, R.125 tangent blends, 30 deg apart, pocket 1 at X0 Y6. Pocket 1 nodes: OD/blend X±1.3812 Y5.5816, blend center X±1.3512 Y5.4603, blend/pocket X±1.2351 Y5.5067; other pockets are rotations of these. OD land between blends is about .221 of arc.
   - The work **agrees**
2. Hub holes: six at (±2.25, 0), (±1.125, ±1.9486); two dowels at (1.9486, 1.125) and (-1.9486, -1.125); index mark at (0, 4.300) spotted to Z-.0625. Upper: .344 drill thru (T3) plus C'bore .531 to Z-.312 to -.322 (T6, G82). Lower: .257 drill thru (T2) then 5/16-18 tap (T7).
   - The work **agrees**
3. Tap feed: 900 rpm / 18 TPI = F50. Full thread out the bottom means tap past about Z-.98 (.755 max plate + .22 lead), no deeper than Z-1.35.
   - The work **agrees**
4. Thru depths: full diameter clears .755 plus the 118 deg point, about Z-.86 for T3 (.103 point), Z-.83 for T2 (.077) and Z-.825 for T4 (.070) or deeper, limit Z-1.35. Lower C'sinks: Z-.17 for .34 dia, dowels Z-.135 for .27 dia. End mills finish at Z-.775 and never pass Z-.800.
   - The work **agrees**
5. Slots: centerline R3.500, arc end centers ±10 deg about 90, 210 and 330 deg, e.g. (±.6078, 3.4468). Upper .750 wide with T9 / D09; lower .406 wide with T8 / D08, with at least 3 depth passes (max .260 each).
   - The work **agrees**
6. Depth passes: T9 needs two roughing levels of .390 or less to reach Z-.775 (e.g. Z-.3875, Z-.775) using D29, then one full-depth climb pass (clockwise around the wheel with G41) with D09. Chamfer with T1 at S8000, D21, Z-.100.
   - The work **agrees**
7. Sequence: holes, bore, slots and engraving first, then M00 with air and spindle off, Z home and table forward, to add the center clamp; then rough, finish and chamfer the profile. After the M00, moves over the hub or the corner clamps (tops Z+1.05 and Z+1.10) stay at Z1.5 or higher; Z2. per the standard. The tool stays out of the corner zones beyond X±5.25 / Y±5.25.
   - The work **agrees**
8. Shop standard: dry with M83/M84 and no M08, a safe line and N number at each tool, separate N numbers for rough and finish, I/J arcs, comp on and off on G01 moves at least a tool radius long off the part, tangent arc on and off, only the tools used listed in the header (upper has no T2, T7 or T8; lower has no T3 or T6), G47 text 'SW-4417-U 500ML' / 'SW-4417-L 500ML' at X-1.4 Y-3.6, .188 high, Z-.010.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
