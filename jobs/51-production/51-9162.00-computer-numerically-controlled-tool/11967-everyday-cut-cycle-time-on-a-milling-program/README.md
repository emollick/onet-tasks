# Cut cycle time on a milling program

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11967

> **O\*NET task:** Modify existing programs to enhance efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a slow four-part CNC milling program so each load runs in 35 minutes or less without changing the part, and update its setup sheet. |
|:---|:---|
| Employer (invented) | Agassiz Ropeway Supply, Inc., Flagstaff, AZ |
| To hand over | Revised CNC program (.nc) and updated setup sheet (.xlsx) |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Harold Nichols <hnichols@agassizropeway.com>  
> **To:** Wei Campbell <wcampbell@agassizropeway.com>  
> **Date:** Tuesday, August 18, 2026, 10:52 AM  
> **Subject:** 40-2217 retainers, need the program faster before Monday
>
> Wei,
>
> Between meetings so this is quick. Sandra has 288 of the 40-2217 bearing retainers going on VF4-2 Monday. That's 72 loads, and the lifts want them before their fall rebuilds. At what it runs now, about 84 minutes of machine time a load, it won't fit in the week she has given me. I need 35 minutes or less per load, same four-station fixture and same standing tools.
>
> Please rework O02217 and give me Rev D. It's been moved from machine to machine since 2017 and nobody has gone back through it. Luz wrote up what she sees on the floor. Deborah's current cutting data is in there too, and you can run right up to her numbers.
>
> The part can't change. And leave the seal bore finish block in T7 exactly as it is. Jean just closed the capability study on it and I'm not reopening that.
>
> What I need from you:
>
> - the complete Rev D program, ready to load (.nc)
> - the setup sheet brought up to Rev D (.xlsx), with the new minutes per load for each tool and the total, figured the PS-104 way so I can give Sandra a number
>
> Thursday end of day please. Luz will prove it out Friday on second shift.
>
> Files attached: the Rev C program and setup sheet, the drawing, the cutting data, July's machine log, Luz's note and PS-104.
>
> Thanks,  
> Harold
>
> Harold Nichols  
> Manufacturing Engineering Manager  
> Agassiz Ropeway Supply, Inc., Flagstaff, AZ

Files that came with it ([all of them as text](inputs-as-text.md)):

- [40-2217\_OP20\_setup\_RevC.xlsx](inputs/40-2217_OP20_setup_RevC.xlsx) · Excel workbook, 9 KB
- [40-2217\_RevB.pdf](inputs/40-2217_RevB.pdf) · PDF, 39 KB
- [Luz\_Morrison\_40-2217\_floor\_notes.eml](inputs/Luz_Morrison_40-2217_floor_notes.eml) · email, 1 KB
- [O02217\_C.nc](inputs/O02217_C.nc) · machine code (G-code), 27 KB
- [PS-104\_mill\_program\_standard.pdf](inputs/PS-104_mill_program_standard.pdf) · PDF, 5 KB
- [VF4-2\_approved\_cutting\_data\_6061.xlsx](inputs/VF4-2_approved_cutting_data_6061.xlsx) · Excel workbook, 7 KB
- [VF4-2\_cycle\_log\_O02217\_2026-07-14.csv](inputs/VF4-2_cycle_log_O02217_2026-07-14.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [40-2217\_OP20\_setup\_RevD.xlsx](output/40-2217_OP20_setup_RevD.xlsx) · Excel workbook, 13 KB
- [O02217\_D.nc](output/O02217_D.nc) · machine code (G-code), 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Harold,
>
> Rev D of O02217 and its setup sheet are ready. It comes out at **27.3 minutes of machine time per load**, figured the PS-104 way, against your limit of 35. Rev C is 82.1 on the same basis, and July actually logged 84.5. It has only been checked on the computer, so it stays marked NOT PROVED until Luz runs it Friday.
>
> | Tool | Work | Rev C min | Rev D min |
> |---|---|---|---|
> | T1 | Face top | 12.3 | 2.2 |
> | T2 | Chamfer tapped holes | 3.0 | 0.5 |
> | T3 | Bolt holes | 6.0 | 1.3 |
> | T4 | Rough bore, pockets, counterbores | 29.0 | 7.0 |
> | T5 | 1/4-20 tap drill | 3.1 | 0.6 |
> | T6 | 3/8-16 tap drill | 2.2 | 0.6 |
> | T7 | Finish bore and pockets | 14.2 | 8.4 |
> | T8 | Tap 1/4-20 | 2.0 | 0.9 |
> | T9 | Tap 3/8-16 | 1.8 | 0.8 |
> | T10 | Break edges | 8.5 | 5.0 |
> | **Total** | | **82.1** | **27.3** |
>
> **For Sandra:** 72 loads is about 33 hours of machine time. Load and unload adds 12 hours at July's 10 minutes a load. I allowed 2 minutes a load for the chip stop, which is my guess, not a measured time. That makes about 47 hours in all. PS-104 can be off by about 5 percent, so a load could log nearer 29 minutes.
>
> **What changed**
> - **Tool calls:** each tool is called once and does all four parts. It no longer goes home in X and Y between tools, and the table comes forward only at the end.
> - **Facing:** one pass instead of three.
> - **Drills:** T3, T5 and T6 run straight through on through-spindle coolant, with no pecking.
> - **Speeds and feeds:** they are at Deborah's numbers and never over. Pockets are roughed in two levels to stay inside her depth limit.
> - **Chip stop:** there is one, after T10 and before the taps.
>
> **What did not change**
> - **Seal bore finish:** the block in T7 is copied line for line at 7500 rpm and F18. T4 leaves the same .010 on the wall and floor, so the cut Jean studied is the same.
> - **The part:** I ran Rev C and Rev D through a cutting simulation, and the finished shape matched at all four stations. Tap depths are the same as Rev C.
>
> **For Luz on Friday**
> - **T2 now runs after the drills.** The carbide drills don't need spotting, but T2 still puts the edge break on the six tapped holes. T10 doesn't reach those, so don't skip T2.
> - **Check the drills in the machine.** The Rev C sheet still listed the old HSS drills. Rev D calls for the carbide ones, crib numbers DC-4062-5X, DC-2010-5X and DC-3125-5X.
> - **Watch the first T4 pocket and the first hole from each drill.** Those are the biggest jumps from Rev C.
> - **First-piece checks** are on the setup sheet, with a few added for Rev D.
>
> I dated the revision 08/20/2026, for Thursday. Keep Rev C on the server until Rev D is proved. The second tab of the setup sheet shows how the time was figured.
>
> Wei
>
> Files are in output/:
> - O02217_D.nc
> - 40-2217_OP20_setup_RevD.xlsx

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

- **Nothing**. The program cuts every feature to the drawing, leaves the locked bore block untouched and stays within approved cutting limits. My own recalculation gives about 27 minutes a load, matching the setup sheet and well under 35.
- **Nothing** (counts). The program cuts every feature to the drawing, stays within approved cutting limits, and leaves the locked seal bore block unchanged. My recalculation matches its 27.3 minutes per load, under the 35 asked. The setup sheet agrees, ready for Friday's prove-out.
- **Nothing**. The program cuts the same part in about 27 minutes a load against the 35 asked. It stays within approved cutting limits and leaves the locked block untouched. The setup sheet matches, and the planned Friday prove-out is the normal next step.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The new program cuts machine time from about 84 to 27.3 minutes per load, well under the 35 asked. The finished part and the locked seal bore block are unchanged, the setup sheet matches the program, and no mistakes were found.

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
| What it does best | Cuts machine time from about 84 to 27.3 minutes a load within every approved limit, leaving the locked seal bore block untouched. | Cuts machine time to 27.3 minutes per load, within every approved cutting limit, with the locked seal bore block left exactly as it was. | Cuts machine time from about 84 to 27.3 minutes a load, within every approved cutting limit and with the locked seal bore block untouched. |
| What holds it back | The setup sheet is plain and dense, and no short cover note tells Harold the headline result or what to watch at prove-out. | Tool sections run out of number order, and the many roughing and pocket changes still need a careful first-piece check. | No cover note points out the reordered tools and new toolpaths, so Harold and Luz must find them in the setup sheet. |
| Why this grade | The program is complete and follows the shop's rules. It beats the 35-minute target comfortably, and my own recalculation of its moves matched the stated 27.3 minutes. The setup sheet also gives Sandra's total hours. | It beats the 35-minute target comfortably, keeps the part and locked block unchanged, and follows the shop standard and floor notes. The setup sheet shows how each time was figured and gives hours for all 72 loads. | The program is complete, keeps the part and locked block unchanged, acts on all of Luz's points and beats the 35-minute target comfortably. The setup sheet shows the time per tool and the hours for all 72 loads. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My recalculation gives the same 27.3 minutes per load, well under 35. The protected seal bore block is unchanged, sampled cutting values stay within approved limits, and the setup sheet matches. Friday's trial run was already planned.
- **Nothing** (counts). The program cuts the same part within the approved limits and leaves the locked bore block untouched. My recalculation also gave 27.3 minutes a load, well under 35. Friday's first-piece trial was already planned.
- **Nothing**. The program cuts the same part in about 27 minutes a load against a limit of 35, stays within approved cutting limits, and leaves the locked bore finish untouched. The setup sheet matches. Friday's prove-out was already planned.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new program cuts machine time to about 27.3 minutes a load against the 35-minute limit. The finished part and the locked seal bore cut are unchanged, and the setup sheet matches. Checking found nothing wrong; it still needs Friday's prove-out.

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
| What it does best | Cuts the load to 27.3 minutes within every approved cutting limit, while leaving the locked seal bore cut and the finished part unchanged. | Cuts machine time to 27.3 minutes a load, within every approved cutting limit, with the locked seal bore block copied exactly. | Cuts machine time from 82 to 27.3 minutes a load while keeping the locked seal bore block and staying within every approved cutting limit. |
| What holds it back | The setup sheet prints small and plain, and the two-minute chip-stop allowance in the weekly total is a guess, though labelled as one. | The two-minute chip stop is a guess, and the setup sheet is dense and prints small. | The setup sheet is plain, and the tools run out of number order, so the operator must follow the run-order note closely. |
| Why this grade | The program is complete, restartable at any tool, and well under the 35-minute target. It avoids the usual traps, such as losing the tapped-hole edge breaks. The time breakdown and proving notes are ready to use. | The program beats the 35-minute target comfortably, and I recalculated the time and got the same figure. It keeps the part and locked block unchanged, follows shop rules, and tells the operator what to watch. | The program is complete, follows shop rules, and beats the 35-minute target comfortably. My recalculated cutting times match the sheet, the protected block is unchanged, and the message gives scheduling hours and clear first-run warnings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran Rev C and Rev D through my own toolpath simulation (0.010 grid): finished surfaces are identical at G54, and Rev D is identical at all 4 stations. Pocket floor is -.625, bore floor -.500, top at Z0.
- Compared the T7 seal bore block line by line with Rev C: identical, same S7500, F18 and D07. T4 still leaves .010 on wall and floor.
- Recalculated PS-104 time from the program: 27.4 min per load against 27.3 stated. Every tool is within about 0.1 min.
- Checked every speed and feed against crib Issue 7: none is over. T4 slot depth is .3075 (.350 max), ramp about 7 deg (10 max), face mill width 2.5 (2.60 max), T7 wall stock about .015 at the corners.
- Checked clearances: no rapid into material, no XY rapid below Z.100, all station moves at Z1.000, face mill clears the neighbouring blanks, bore tool clears the clamp by .150.
- Checked drill and tap depths: same as Rev C. Through drills break out fully and stay over .100 off the Z-1.350 relief. Tap feeds match pitch.
- Checked program structure: every N section restarts on its own, all M97 calls resolve, no duplicate N numbers, arcs close, M88/M89 pairs are right, M01 after each tool, one M00 with comment, Y home and M30 at the end.
- Recalculated the July log: 84.46 min machine time, 9.97 min load and unload, 1.32 min chip stop per part. All match what is stated.
- Checked setup sheet: formulas, totals, crib numbers, holders, RPM and feeds, revision lines and the 72-load hours (47.2) are correct. Both pages are readable.
- Checked the message's claims on tool calls, stops, T2 order, dates and drill numbers against the files: they hold.

Inspector 2:

- Parsed and traced Rev C and Rev D line by line, M97 calls included: no duplicate N labels, all arcs close within .0002, no low rapids between stations, no rapid moves into stock.
- Material-removal simulation of Rev C and Rev D at stations 1 and 4: finished shapes identical. Seal bore .500, pockets .625 with a flat floor, counterbores .390, tap drill tip .72, top at Z0, breaks .020.
- Compared the T7 seal bore block with Rev C: identical line for line. T4 leaves the same .010 on wall and floor.
- Checked every speed and feed against crib data Issue 7: none over. Ramps 6.7 deg max, T4 levels .3075 deep max, face mill 2.5 wide max, T7 wall .625 deep with about .010 to .014 stock.
- Recalculated PS-104 time: 26.9 min without the XY travel back to station 1 at Z home, which accounts for the gap to their 27.3. Cutting, tapping, tool change and TSC seconds match for every tool.
- Checked the July log: machine time 84.5 min per load, load and unload 10.0 min, chip stop 1.3 min per part. All match the sheet and message.
- Checked PS-104 structure: self-contained tool sections, safe lines, Z1.000 between stations, .100 or more clearance, M01 after every tool, one commented M00, Y home, M30, old revision lines kept, NOT PROVED. All met.
- Checked the setup sheet: crib numbers, stickouts, H and D numbers, RPM and feeds, formulas, totals, run order, revision block and page images. All consistent with the program and the inputs.
- Checked the message: table sums, 33 and 47 hour figures, change list and floor notes agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: Rev C estimates to 82.0 min per load by the PS-104 method (setup sheet column sums to 82.1); the July log averages 84.5 min excluding M00 and load/unload.
   - The work **agrees**
2. Tool changes: Rev C makes 48 per load (12 calls x 4 stations, T4 three times per part). Running each tool across G54-G57 and merging the T4 work brings this to 10, with one M00 before tapping instead of 4.
   - The work **agrees**
3. Rev D machine time must be 35 min or less per load. A worked reference program, simulated with the PS-104 method, gives about 27.8 min: T1 1.7, T2 0.5, T3 1.2, T4 8.5, T5 0.6, T6 0.5, T7 8.4, T8 0.8, T9 0.7, T10 5.0. Roughly 27 to 35 is reasonable; the stated figure must match the submitted program within about 5 percent.
   - The work **agrees**
4. Facing: blank top is at Z+.030 (max +.035), so the Z.100 and Z.050 levels cut air. One level at Z0 is enough at S3180 F95, width of cut 2.60 max.
   - The work **agrees**
5. Drills T3, T5, T6 are now coolant-thru carbide: G81 with no peck, M88/M89, S4700 F47, S7600 F45.6, S6110 F48.9. The 8 bolt holes need no spot; the 6 tapped holes still need their edge break.
   - The work **agrees**
6. Pocket roughing (.615 deep) goes from 5 levels to 2 of about .3075 (slot limit .350) at S9170 F110, ramp 10 degrees max at F55. Pocket finishing goes from 2 depths to 1 at S10700 F80.
   - The work **agrees**
7. Tapping at approved values must keep feed = rpm x pitch: 1/4-20 S1000 F50, 3/8-16 S800 F50. Chamfer S9000 F72.
   - The work **agrees**
8. Unchanged: the T7 seal bore finish block word for word (S7500, F15 plunge, F18, G41 D07, two full wall passes) so S7500 must be active for it; all finished sizes, depths and hole locations; T/H/D numbers. Station-to-station moves at Z1.000 or higher, each tool section restartable, Rev C setup sheet's HSS drill entries replaced with DC-4062-5X, DC-2010-5X, DC-3125-5X.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
