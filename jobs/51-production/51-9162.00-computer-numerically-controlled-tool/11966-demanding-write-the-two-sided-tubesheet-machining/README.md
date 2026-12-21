# Write the two-sided tubesheet machining programs

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11966

> **O\*NET task:** Write programs in the language of a machine's controller and store programs on media, such as punch tapes, magnetic tapes, or disks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write complete control programs to machine both sides of a one-off heat exchanger tubesheet, plus a one-page note for the operator running it over a weekend. |
|:---|:---|
| Employer (invented) | Dog River Exchanger Works, Mobile, AL |
| To hand over | Folder of CNC program files and a one-page Word or PDF note |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Wed 8/19
>
> Good morning, and thank you for taking this one. I'm out from noon today until the 31st for my daughter's wedding, and I'm happy it's you picking it up.
>
> It's the stationary tubesheet for Axis Point, job 2617. The plate passed inspection Monday and is sitting at M-14. What's left is the programs: Op 20 with the tube side up and Op 30 with the shell side up. Sven has the route, setup and tools settled, and the tools are already in the changer, so please work to those as they stand.
>
> Dmitri loads the card first thing Friday. After that Oscar is on his own for the weekend, so both sides need to be in the control together and ready to run. What is in there now has to stay. Tammy has other jobs waiting on it.
>
> Please leave me two things:
>
> 1. A folder called CARD with the program files exactly as they go on the memory card. They should be complete for both sides and ready to load, following PS-07 and the M-14 control sheet.
>
> 2. A one-page note for Oscar, Word or PDF, with me on copy. Tell him which program runs which side, where each section starts and how many holes it does, and what goes in each offset he has to fill in. Give him the characters used, about how long each side runs, and how long he can walk away between stops. Put in anything you had to decide, too, so he isn't guessing at 2 in the morning.
>
> Everything I have is in the folder:
>
> - D-2617-03 R2, the drawing, two sheets
> - RT-2617-03, route and tool list
> - SU-2617-03, setup sheets for both sides
> - IR-2617-03-15, Nadia's inspection after Op 10
> - M-14 control sheet, yesterday's program directory, and a printout of the resident O9000 programs
> - PS-07, our programming standard
> - Oscar's email from yesterday
>
> There is one plate and no spare, so take the time you need with it. If something has to be settled, settle it the way you think is right and say so in the note. I trust you on this one.
>
> There's good coffee in my bottom drawer. Help yourself.
>
> Floyd

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D-2617-03\_R2\_tubesheet.pdf](inputs/D-2617-03_R2_tubesheet.pdf) · PDF, 100 KB
- [IR-2617-03-15\_after\_op10.xlsx](inputs/IR-2617-03-15_after_op10.xlsx) · Excel workbook, 7 KB
- [M14\_O9000\_resident.txt](inputs/M14_O9000_resident.txt) · text, 1 KB
- [M14\_control\_sheet.docx](inputs/M14_control_sheet.docx) · Word document, 38 KB
- [M14\_directory\_0818.txt](inputs/M14_directory_0818.txt) · text, 4 KB
- [Oscar\_re\_2617\_weekend.eml](inputs/Oscar_re_2617_weekend.eml) · email, 2 KB
- [PS-07\_programming\_standard.docx](inputs/PS-07_programming_standard.docx) · Word document, 37 KB
- [RT-2617-03\_route\_and\_tools.xlsx](inputs/RT-2617-03_route_and_tools.xlsx) · Excel workbook, 8 KB
- [SU-2617-03\_setup.pdf](inputs/SU-2617-03_setup.pdf) · PDF, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CARD/O4200.NC](output/CARD/O4200.NC) · machine code (G-code), 2 KB
- [CARD/O4220.NC](output/CARD/O4220.NC) · machine code (G-code), 4 KB
- [CARD/O4230.NC](output/CARD/O4230.NC) · machine code (G-code), 1 KB
- [Note\_Oscar\_2617\_M-14.pdf](output/Note_Oscar_2617_M-14.pdf) · PDF, 6 KB

Note\_Oscar\_2617\_M-14.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_Oscar_2617_M-14.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Floyd,
>
> Both sides of 2617 are programmed, and Oscar's one-page note is done with you on copy. I checked the programs on a computer against Table 1, Table 2 and the tool list. I also checked a restart from every section start. They have not run on M-14, so the note tells Oscar to single-block the first hole of every tool.
>
> **What goes on the card**
>
> | File | What it is | Characters |
> |---|---|---|
> | O4220.NC | Op 20, tube side up, G54, about 14 hours | 3,417 |
> | O4230.NC | Op 30, shell side up, G55, about 30 minutes | 990 |
> | O4200.NC | Tube hole subprogram, used by both | 1,883 |
>
> Dmitri needs to load all three. They take 6,290 of the 7,040 characters free, and nothing in the control has to come out. Afterwards the directory should read 61 programs, 2 free, 750 characters free.
>
> **Timing:** With a noon Friday start and 10 minutes allowed at each tool stop, side one finishes about 4 am Saturday. Oscar can turn the plate after 6, when his help is in. His longest walk-away is 2 hours 50 minutes, on the first reaming run.
>
> **What I settled**
> - **Op 30 orientation:** The crane roll puts the 0° stamp at the operator, 180° from the drawing's shell-side view. I reversed the Table 2 signs to match, and Oscar has a quick look-check before he starts.
> - **Drilling:** The slow feed holds to .420 deep because Nadia found overlay up to .338. Insert changes come at 94 holes or fewer, figured on the 2.781 plate she measured.
> - **Tube groove feed:** It runs at 2.79 in/min at the tool center. It looks slow, but it gives Sven's .003 per tooth at the wall.
> - **Oscar's two requests:** He can restart at the section where a tool went. Both groove sizes adjust from the offset page. I also added a one-hole groove test with a stop so he can gauge it first.
>
> **One thing for Sven before you leave:** his setup sheet allows the risers anywhere outside Ø32.4. The outer tube holes reach Ø31.8, so that could break the .500 clearance in PS-07. I told Oscar to keep the risers outside Ø32.9.
>
> Enjoy the wedding.
>
> Files are in /work/output:
> - CARD/O4200.NC
> - CARD/O4220.NC
> - CARD/O4230.NC
> - Note_Oscar_2617_M-14.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The hole positions, depths, feeds, tool-life stops and restarts I checked match the drawing and shop rules. All three files fit the machine's memory, and Oscar's one-page note covers everything Floyd asked for.
- **Nothing** (counts). The programs match the drawing, tool list and shop rules, fit the machine's memory and restart at each section. Hole counts, depths and the flipped second side check out, and the note tells Oscar what he needs.
- **Nothing**. All three programs match the drawing, tool list and shop rules. They fit the machine's memory and restart safely at each section. The one-page note gives Oscar everything requested, including the decisions made.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The three programs put all 483 tube holes and six tie rod holes in the right places on both sides, respect tool life, restart cleanly and fit the control's memory. The one-page note is accurate and usable at night. No real mistakes were found.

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
| What it does best | Both sides fit in the control's free memory, with correct flipped-side positions, safe tool-life stops and a clean restart at every section. | Both sides fit the memory left, every section restarts by itself, and groove sizes can be corrected from the offset page with the key locked. | Both sides fit the control's small free memory, restart at every section, and correctly handle the flipped plate, measured overlay and tool life. |
| What holds it back | The one-page note is packed tight in small type, so a tired night operator must hunt for some instructions. | The one-page note is dense with small type, so a tired operator at 2 am has to hunt for some details. | The one-page note is dense with small type, so a tired operator at 2 am must hunt for some instructions. |
| Why this grade | Hole positions, depths, feeds and stops agree with the drawing, inspection and shop rules. It avoids the traps in flipping the plate, overlay thickness and memory, and fixes both of Oscar's old complaints. Few programmers would be this thorough. | Hole counts, depths, feeds, flipped-side positions and memory size all check out. It avoids traps many programmers would hit, such as tool life, thick overlay and riser clearance, and gives Oscar the restarts and adjustments he requested. | The programs are ready to load, follow the shop standard and avoid the traps that would scrap a one-off plate. The note gives Oscar restarts, offsets, times and decisions. Most programmers would miss at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Interpreted O4200 in code for every G65 call in O4220 and O4230. Every section cuts exactly the Table 1 holes: 483 in total, omits respected, no duplicates, and the first position matches each section header.
- Op 30 orientation: rolling about X puts the stamp at the operator, so Table 2 signs reverse on both axes. All 6 tie rod holes land on the omitted positions. The 10-hole and 15-hole row look-check is right.
- Memory count between the % lines with CR dropped: 1,883 + 3,417 + 990 = 6,290, leaving 750 free, 61 programs and 2 numbers. The O numbers are free, all characters are legal, and file names and % lines are correct.
- Tool life on the 2.781 plate: at most 94 holes per insert set (limit 94.9), 253 and 230 per reamer (limit 258), and at most 138 per T3 (limit 160). Spares used are within the crib quantity.
- Depths: drill full diameter is .079 past the far face and reamer full diameter .079 past. Slow feed to .420 covers the .338 overlay plus the .040 point lead. Chamfers come out at 1.112, 1.072 and .56. Groove centers are at .750 and 1.250.
- Tie rods: drill point 1.190 (max 1.20), full thread .888 (min .88), .023 under the tap. Tap feed is 190/13 = 14.62.
- Feeds and speeds match the route for every tool. Tube groove center feed of 2.79 in/min gives .003 per tooth at the wall.
- Partition groove path with G41: climb on all walls, correct sides and corners. D35 at .370 gives .443 wide and .193 deep, and lowering D35 widens the groove as the note says.
- D33 and D35 alarm limits and adjustment directions match the note and the diameter-type comp setting.
- Section restarts: each has its own tool call, modal line, offset, spindle, coolant and 2 s dwell for M51. Retracts clear the 2.40 and 2.65 studs by .500 or more.
- Cycle times recalculated: drilling, reaming and grooving within about 1 to 2 min of the note. Op 20 is about 14 h plus 10 M00 stops, which gives about 4 am from a noon start.
- Riser clearance: outer holes reach about Ø31.8, so Ø32.4 leaves about .3 and Ø32.9 gives about .55. The note is right.
- Note page image: one page, readable, no overlaps, and every item in the brief is covered.

Inspector 2:

- Card files: CRLF, % lines, names and allowed characters all right. Counted 1,883 + 3,417 + 990 = 6,290 characters, leaving 750. 61 programs, 2 free. O4200, O4220 and O4230 are free numbers.
- Simulated the O4200 row logic both ways up: 483 holes, exact match to Table 1 including the lane and omitted positions. Every section hole count in the program and the note agrees.
- Op 30 orientation: worked the roll about X independently. The tube field mirrors in Y and all six tie rod holes land on the omitted positions. The 10-hole / 15-hole row look-check is right.
- Tool life on the 2.781 plate: T1 is 94 holes at most (21.8 ft), T2 is 253 and 230 holes (limit 258), T3 is 138 at most (limit 160). Crib spares are enough.
- Depths: drill and reamer clear the far face by .079 at full diameter. Overlay feed covers the .338 reading. Groove centers are at .750 and 1.250. Chamfers come out 1.112, 1.072 and .56. Tie rod drill is 1.190 with .888 full thread.
- Feeds: drill 4.55 and 7.8, ream 9, T5 12, T4 5, T6 5.04 and tap 14.62 match the route. Groove center feed of 2.79 is right for .003 per tooth at the wall.
- Partition groove path traced with cutter comp: correct side, climb cut, .443 wide and .193 deep with D35 = .370, open at both ends.
- Offset directions in the note for D33, D35, H4 and H5 are all correct. Both groove sizes adjust from the offset page.
- Restart: every section restores tool, G90, work offset, spindle, length offset and coolant. M00 and M01 placement is sound. First approach clears the studs by .60 and .55.
- Run times recalculated: about 14 h for side one and 28 min for side two. Noon Friday start plus ten 10-minute stops gives about 4 am Saturday.
- Riser check: outer hole edge is at diameter 31.81, so .500 clearance needs 32.81. The note's 32.9 is right.
- Note page image: one page, readable, nothing overlapping, and every item Floyd asked for is there.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open every .NC file in a text editor. Find the hole-pattern program first, then see how each main program calls it. A reference solution was written and simulated; it uses 5 programs and 4,795 characters. Other structures are equally good: G66 or M98 calls, the pattern inside each main, G51.1 instead of a sign argument, different section splits.
   - The work **agrees**
2. TUBE HOLES. 483 holes. By pass: 1 = 115, 2 = 115, 3 = 115, 4 = 138. By row 1 to 24: 15, 16, 18, 21, 22, 23, 22, 22, 24, 23, 23, 24, 24, 22, 24, 22, 23, 22, 21, 18, 17, 15, 12, 10. Op 20 uses Table 1 unchanged because the tube side is up and the 0 degree stamp is at Y+.
   - The work **agrees**
3. OP 30 TUBE HOLES (G55), L and R being left and right blocks, before removing omitted positions: row 1: Y -12.1587, X -9.375 to 9.375; row 2: Y -11.0762, X -10 to 10; row 3: Y -9.9938, X -10.625 to 10.625; row 4: Y -8.9112, X -12.5 to 12.5; row 5: Y -7.8287, X -13.125 to 13.125; row 6: Y -6.7462, X -13.75 to 13.75; row 7L: Y -4.8712, X -13.4375 to -0.9375; row 7R: Y -4.8712, X 0.9375 to 13.4375; row 8L: Y -3.7888, X -14.0625 to -1.5625; row 8R: Y -3.7888, X 1.5625 to 14.0625; row 9L: Y -2.7062, X -14.6875 to -0.9375; row 9R: Y -2.7062, X 0.9375 to 14.6875; row 10L: Y -1.6238, X -15.3125 to -1.5625; row 10R: Y -1.6238, X 1.5625 to 15.3125; row 11L: Y -0.5413, X -14.6875 to -0.9375; row 11R: Y -0.5413, X 0.9375 to 14.6875; row 12L: Y +0.5413, X -15.3125 to -1.5625; row 12R: Y +0.5413, X 1.5625 to 15.3125; row 13L: Y +1.6238, X -14.6875 to -0.9375; row 13R: Y +1.6238, X 0.9375 to 14.6875; row 14L: Y +2.7062, X -14.0625 to -1.5625; row 14R: Y +2.7062, X 1.5625 to 14.0625; row 15L: Y +3.7888, X -14.6875 to -0.9375; row 15R: Y +3.7888, X 0.9375 to 14.6875; row 16L: Y +4.8712, X -14.0625 to -1.5625; row 16R: Y +4.8712, X 1.5625 to 14.0625; row 17: Y +6.7462, X -13.75 to 13.75; row 18: Y +7.8287, X -13.125 to 13.125; row 19: Y +8.9112, X -12.5 to 12.5; row 20: Y +9.9938, X -10.625 to 10.625; row 21: Y +11.0762, X -10 to 10; row 22: Y +12.1587, X -9.375 to 9.375; row 23: Y +13.2413, X -7.5 to 7.5; row 24: Y +14.3238, X -5.625 to 5.625. Order does not matter.
   - The work **agrees**
4. OP 30 TIE RODS (G55): A (-6.875, -12.1587), B (7.5, -11.0762), C (14.0625, -1.6238), D (-13.4375, -.5413), E (-8.125, 12.1587), F (5.0, 13.2413). Each is an omitted tube position from Table 1 with Y reversed, which proves the transform.
   - The work **agrees**
5. SPEEDS AND FEEDS. T1 S1300, F4.55 then F7.8. T2 S300 F9.0, in and out. T3 S1400, 16.8 at the edge, about 2.8 at the centre. T4 S500 F5.0 with .2 second dwell (P200). T5 S2000 F12. T6 S720 F5.04 (F5.0 is fine), peck .200. T7 S190 F14.62. If compensation is used with G41, F on this control is still the cutter-centre feed because automatic circular feed change is not fitted.
   - The work **agrees**
6. DEPTHS. Tube side chamfer .050: T4 to Z-.4935, from (1.112 - .125) / 2, accept -.485 to -.505. Shell side chamfer .030: Z-.4735, from (1.072 - .125) / 2, accept -.465 to -.485. Tie-rod countersink .56: Z-.2175. The small end of T4 is a .125 flat, so depths of -.556 and -.536 are wrong. Drill: 2.781 + .04 + .060 = 2.881 minimum. Reamer: 2.781 + .060 + .060 = 2.901 minimum. Tray top is at about Z-5.5, so stay above Z-5.0. Grooves: .750 + .0625 = .8125 and 1.250 + .0625 = 1.3125. Both lie below the thickest overlay, in base steel, as intended.
   - The work **agrees**
7. TOOL LIFE. Drill 22 x 12 / 2.781 = 94.9, so 94. Reamer 60 x 12 / 2.781 = 258.9, so 258. Groove cutter 160. The reference groups rows 1-4, 5-8, 9-12, 13-16, 17-20, 21-24, giving 70, 89, 94, 92, 84 and 54 holes for the drill; groups 1-3 and 4-6 (253 and 230) for the reamer; groups 1-2, 3, 4 and 5-6 (159, 94, 92 and 138) for the groove cutter. Any split inside the limits is right, and more stops than the minimum are fine within the spares (8 insert sets, 2 reamers, 4 groove cutters).
   - The work **agrees**
8. OFFSETS. H1 to H7 by the tool setter. D in 31-60, for example D33 = .870 and D35 = .375, both diameters. A smaller D value makes the groove larger. If a worker programs the cutter-centre path instead, the size cannot be adjusted from the offset page and c9 is zero.
   - The work **agrees**
9. RUN TIME. Simulated reference: Op 20 about 15.6 hours of running, without insert changes: grooves at Y5.8 and X0 0.3 h, drilling 3.7 h, reaming 5.7 h, tube grooves 4.6 h, chamfers 1.2 h. Op 30 about 1.2 hours, nearly all chamfers. The longest stretch in the reference is the first reamer section, about 3 hours. Faster non-cutting moves or other splits move these figures a little.
   - The work **differs, and the work is right**: Simulating the submitted code gives about 14 h and 0.5 h; it rapids into holes before chamfering, saving time.
10. NUMBERS. Directory numbers already used near the top of the range are O4110-O4113, O4118-O4122 and O4127, so O4123-O4126 and O4128 up are free; check any other choice against the directory. To count characters: total file size, less carriage returns, less the two % lines.
   - The work **agrees**
11. OTHER POINTS. Routine details such as M01 at the end of each tool are ordinary and need no reward. If G51.1 is used it must be cancelled before each M06, because O9001 sends Z home with G28, which is not allowed while mirroring. G90 is needed after every M06 because O9001 ends in G91. M98 or G65 calls deeper than four levels would alarm.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three orientations. Drawing sheet 1 shows the tube rows from the tube side. Sheet 2 gives tie rods from the shell side. The setup sheet rolls the plate about X, so the 0 degree stamp ends at the operator. Tube rows become (X, -Y) and tie rods become (-X, -Y) of their own tables. Check: the tie rods must fall on the six omitted positions. Applying one change to both tables puts tie rods into tube holes or beside them. Mirroring X looks harmless, because the rows are the same left to right, but puts rows 23 and 24 into solid plate.
- Overlay depth. The drawing says .25 minimum and the route only says 'in overlay'. The inspection report peaks at .338 (point 13). The drill tip also leads its corner by .04. The slow feed must last to about .38. A standard drilling cycle holds one feed, so a small macro or plain G1 moves are needed, shared by 483 holes.
- Tool life against the natural layout. Life is given in feet for the drill and reamer, and in holes for the groove cutter. At the measured 2.781 thickness that is 94, 258 and 160 holes. The passes hold 115, 115, 115 and 138 holes, so stopping at each pass overruns the drill. 483 grooved holes is 3 more than three cutters can do, so a fourth is needed. The shared hole pattern has to be callable in pieces.
- Memory. Only 7,040 characters and 5 program numbers are free, card running is not fitted, nothing may be deleted and both sides must be resident. A plain list of 483 holes per tool, or even one full X Y list plus a second flipped list, will not fit. A row-loop macro with a sign argument does.
- Groove milling. The .870 cutter orbits inside a 1.043 groove, so its centre travels about one sixth as far as its edge. The route gives the edge feed. Offset memory A puts H and D values in one table, so D must be a different number, and parameter 5004 makes the D value a diameter. Oscar's email and the standard both call for adjustability.
- Blind tapping window. The drawing asks for .88 full thread and 1.20 maximum to the drill point. The tool list gives a 135 degree point (.087 long) and a 2.5 thread lead (.192). The full-size hole ends at 1.113 and the tap must reach at least 1.072, leaving about .04 to work in.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Op 20 drills, reams, grooves and chamfers exactly the 483 tube holes in drawing Table 1. | Row data (first X, Y, count, 1.2500 pitch) matches Table 1 for all 24 rows, rows 7-16 split by the centre lane, and the same 483 holes are run by T1, T2, T3 and T4. No tube hole at the six omitted positions: (-6.875, 12.1587), (7.5, 11.0762), (14.0625, 1.6238), (-13.4375, .5413), (-8.125, -12.1587), (5.0, -13.2413). Rows at or within .001 of the table. |
| c2 | 10 | Op 30 tube-hole chamfers are at (X, minus Y) of the tube-side table. | In G55 every chamfer position has the Table 1 X and the opposite Y sign. Quick checks: row 24 (10 holes, X -5.625 to 5.625) is at Y +14.3238; row 1 is at Y -12.1587 and skips X -6.875; nothing at all at Y -13.2413 or Y -14.3238. Any method counts (sign argument, G51.1, separate list). All 483 holes. |
| c3 | 10 | Op 30 tie-rod holes land on the six undrilled positions, turned 180 degrees from Table 2. | G55 positions are A (-6.875, -12.1587), B (7.5, -11.0762), C (14.0625, -1.6238), D (-13.4375, -.5413), E (-8.125, 12.1587), F (5.0, 13.2413), used by the countersink, drill and tap alike. Any order. |
| c4 | 9 | The drill holds overlay feed past the thickest measured overlay, then changes to steel feed in the same stroke. | T1 feeds at about 4.55 in/min from above the face to between Z-.34 and Z-.50, then about 7.8 in/min to the bottom, with no retract or re-entry between. The depth comes from the .338 inch reading in the inspection report, ideally plus the .04 tip lead. |
| c5 | 9 | Stops for worn tools fall inside each life limit, counted in holes at measured thickness. | No drill section exceeds 94 holes (22 ft x 12 / 2.781), so at least 6 sections and 5 stops. No reamer section exceeds 258 holes, so at least 1 stop. No groove cutter section exceeds 160 holes, so at least 4 cutters and 3 stops. Each stop is with the tool home, using M00 and a message. |
| c6 | 7 | Every section, including those after a stop, can be started cold from its N number. | After each tool call and each M00 there is a searchable N number followed by T and M06, G90 (the resident O9001 leaves G91 on), G54 or G55, spindle speed and M03, length offset G43 with H, and coolant. After M51 there is a wait of about 2 seconds before cutting. The hole group to run is also set in that section. |
| c7 | 8 | Tube-groove feed is cut down for the small circle the cutter centre travels. | The route's 16.8 in/min (1400 x 4 x .003) is the cutting-edge feed. The F word on the orbit is about 2.8 in/min (accept 2.5 to 3.1): 16.8 x (1.043 - .870) / 1.043. The control has no automatic circular feed change, so the program has to do it. |
| c8 | 6 | Tube grooves have the right diameter and depths, and the cutter returns to centre before moving up or down. | Groove diameter 1.042 to 1.045 (path radius about .5216 with compensation). Cutter bottom at Z-.8125 and Z-1.3125, since T3 is set on its bottom edge and is .125 wide. One full circle per groove, counterclockwise for climb milling. Back at hole centre before every Z move. |
| c9 | 8 | Groove and slot sizes use cutter compensation on their own offset numbers, entered as diameters. | T3 and T5 use G41 with D numbers between 31 and 60 that differ from the H numbers, because this control keeps length and cutter values in one table. The note tells Oscar to enter about .870 for T3 and .375 for T5, as diameters, and which way to change them to open up a groove. |
| c10 | 8 | Tie-rod drill and tap depths give .88 full thread without passing the 1.20 depth limit. | Drill tip stops at Z-1.20, or at most .02 shallower. Tap goes to between Z-1.07 and Z-1.11, which is .88 plus the 2.5 thread lead (.192), and stays above the end of the full-size hole at about 1.113. Tapping is M29 S190 with G84 at F14.62 (accept 14.61 to 14.62). Countersink about Z-.2175. |
| c11 | 5 | The whole set loads beside the existing programs: 7,040 characters, 5 programs, unused numbers. | At most 5 files, totalling 7,040 characters or fewer by the control sheet's count (count it: file size without carriage returns and % lines). All numbers are O4000-O4999 and absent from the directory. Files are capitals only, start and end with %, are named like O4125.NC, and the note gives a true total. |
| c12 | 4 | Partition grooves are cut as an H with both walls climb-finished to size. | Two horizontal grooves centred at Y +5.8087 and -5.8087, running out past the raised face at both ends (centre past about X 16.1), and one vertical at X0 joining them. Z-.188 to -.195. Both walls finished with G41 at .219 to .224 from centreline, with the wall on the right of travel. F about 12. |
| c13 | 4 | Through-hole depths, chamfer depths and clearance heights suit the measured plate, tool shapes and studs. | (1) Drill bottom at Z-2.88 or deeper and reamer at Z-2.90 or deeper, both above Z-5.0. (2) T4 chamfers at about Z-.49 tube side and Z-.47 shell side, allowing for its .125 flat end. (3) First approach and last retract at Z2.9 or higher in Op 20 and at Z3.15 or higher in Op 30, because studs stand 2.40 and 2.65 above the face. |
| c14 | 3 | The note gives Oscar usable run times, stop times and hole counts that agree with the programs. | About 13 to 19 hours of running for Op 20, not counting insert changes, and 1 to 1.6 hours for Op 30. Longest stretch between stops is given and fits the section sizes. Section start numbers and hole counts match the programs. About one page. |

Fatal mistakes:

- Op 30 holes or chamfers are placed without accounting for the plate being rolled over, so the cutter plunges into solid plate or damages finished holes. The one plate is scrap.
- Through tube holes are drilled in Op 20 at any of the six tie-rod positions.
- The programs cannot run on this control: they need more memory or program numbers than are free, rely on running from the card, or only a fragment or description is supplied instead of full code.
- The tube-groove cutter is sent up or down while off centre in the hole.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
