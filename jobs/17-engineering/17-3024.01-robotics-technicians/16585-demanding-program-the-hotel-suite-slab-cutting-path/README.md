# Program the hotel suite slab cutting path

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › demanding assignment for O\*NET task 16585

> **O\*NET task:** Develop robotic path motions to maximize efficiency, safety, and quality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete robot saw and waterjet path for a repeated quartz slab, plot it, and report cycle time, schedule and decisions to the manager. |
|:---|:---|
| Employer (invented) | Copper Basin Surfaces, Las Vegas, NV |
| To hand over | Robot path file (CSV), one-sheet path plot (PDF) and two-page note (Word) |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 19) |
| Left for a person after the AI | **2 minutes**, so 99.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 2 minutes, 2 minutes, 3 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Layla Murphy, Operations Manager, Copper Basin Surfaces  
> **To:** Arjun Walsh, Robotics Technician  
> **Date:** Monday, November 16, 2026, 7:42 AM  
> **Subject:** Marisol Tower 2, king suite path program for Cell 2
>
> Good morning Arjun,
>
> I hope you got a proper weekend after that remake mess. Thank you again for staying late Thursday. I told John we would have been sunk without you.
>
> The next one is a nice one. The Marisol job (MR-2261) is signed off, and I would love for you to write the path for it on Cell 2. It is 84 king suites, every suite comes out of one slab, and every slab is the same layout. Whatever you write gets run 84 times, so it is worth doing beautifully.
>
> Bernice's layout R3 is the approved one, so that is the one to program. The part schedule, the table setup, Chris's tooling card, John's edge standard and Alexander's programming guide are all in the job folder. So are Bernice's approval thread, a note from Chris and the Cell 2 calendar.
>
> From the calendar I worked out that we need 37 minutes a slab or better. That is 3,360 minutes over 84 slabs, less the 3 minute table swap.
>
> Please send me three things by Wednesday at 10:00:
>
> 1. **The path file**, MR-2261_path.csv, for the complete slab and ready to load on Cell 2.
> 2. **A path plot**, PDF, one sheet, to scale. Show the slab, the parts and every saw and jet cut with its number in the running order, so Chris and John can check it against the layout without opening the file.
> 3. **A note to me**, Word, two pages at most. Tell me the cycle time and where the minutes go, whether we make our date, and anything you need me to decide. Include what you want Chris to do on Wednesday afternoon, when he proves it out on the reject slab. He sent you some ideas, so please let him know which ones you used and which you didn't, and why.
>
> I will be at the Henderson site most of today and tomorrow, so just use your best judgment. I trust it completely.
>
> Thank you, Arjun. I really am glad this one is in your hands.
>
> Layla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Boudreaux\_cell2\_ideas.eml](inputs/Boudreaux_cell2_ideas.eml) · email, 1 KB
- [Cell2\_Calendar\_Nov-Dec.xlsx](inputs/Cell2_Calendar_Nov-Dec.xlsx) · Excel workbook, 6 KB
- [Cell2\_Path\_Programming\_Guide\_PG-2.pdf](inputs/Cell2_Path_Programming_Guide_PG-2.pdf) · PDF, 51 KB
- [Cell2\_TableB\_Setup\_SU-2B-07.pdf](inputs/Cell2_TableB_Setup_SU-2B-07.pdf) · PDF, 31 KB
- [Cell2\_Tooling\_Card.xlsx](inputs/Cell2_Tooling_Card.xlsx) · Excel workbook, 7 KB
- [Cell2\_path\_format\_example.csv](inputs/Cell2_path_format_example.csv) · CSV table, 1 KB
- [FW\_Marisol\_T2\_layout\_approval.eml](inputs/FW_Marisol_T2_layout_approval.eml) · email, 2 KB
- [MR-2261\_Layout\_R3.dxf](inputs/MR-2261_Layout_R3.dxf) · CAD drawing (DXF), 86 KB
- [MR-2261\_Layout\_R3\_signed.pdf](inputs/MR-2261_Layout_R3_signed.pdf) · PDF, 120 KB
- [MR-2261\_Part\_Schedule.xlsx](inputs/MR-2261_Part_Schedule.xlsx) · Excel workbook, 10 KB
- [QS-07\_Cut\_Edge\_Standard.docx](inputs/QS-07_Cut_Edge_Standard.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MR-2261\_note\_to\_Layla.docx](output/MR-2261_note_to_Layla.docx) · Word document, 39 KB
- [MR-2261\_path.csv](output/MR-2261_path.csv) · CSV table, 13 KB
- [MR-2261\_path\_plot.pdf](output/MR-2261_path_plot.pdf) · PDF, 74 KB

MR-2261\_path\_plot.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MR-2261_path_plot.pdf, page 1" width="420"></a>

MR-2261\_note\_to\_Layla.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MR-2261_note_to_Layla.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Layla,
>
> The path file, the plot and the note are ready. **The slab runs in 39.5 minutes, not 37, so we only make the date with Saturday overtime.**
>
> Your 37 is the right target, because it gives 10 slabs a day. On layout R3, inside John's edge standard, I can only get to 9 a day. Running the sinks at 20, as Chris suggested, would get us under 37. But it leaves marks deeper than the polish line takes off, so I kept them at 12.
>
> | Plan | Slabs by close December 3 (need 84) |
> |---|---|
> | R3, no Saturday | 75 |
> | R3 with Saturday, November 21 | 84, none spare |
> | R3 through Saturday, then a revised layout (R4) from Monday, November 23 | 91 |
>
> **What I need from you**
> 1. **Will you sign the Saturday overtime by noon this Thursday, November 19?** Without it we are 9 suites short.
> 2. **Can Bernice send R4 to Gabriel by Wednesday?** It moves six of the smaller parts and the desk by about an inch or less, and leaves both of his vein pairs alone. It should bring the slab to about 36 minutes, which gives us 7 slabs to spare. We cut R3 until he initials it.
> 3. **Can John be on Cell 2 Wednesday afternoon?** If he signs off the first parts on the reject slab, Thursday can start without waiting.
>
> **Before Chris cuts,** John also needs to rule on one point in the edge standard. In two places the jet has to finish both edges inside a single saw kerf, closer to the neighboring part than the usual quarter inch. R3 can't be cut any other way.
>
> The file has not run on the cell yet. I checked it with a separate program against the part schedule, the table setup and the edge standard, and it came back clean. The times come from Alexander's guide, which he puts within about 1 percent. Chris's steps for Wednesday and the answers to his four ideas are in the note.
>
> Print the plot at 100% on 17 x 11 so the 1:10 scale holds.
>
> Arjun
>
> Files are in output/:
> - MR-2261_path.csv
> - MR-2261_path_plot.pdf
> - MR-2261_note_to_Layla.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The cutting file matches the approved layout, edge rules and clamp clearances, and its timing and slab counts recompute correctly. The covering message miscounts the parts moved, but the note lists them properly, so nobody would act differently.
- **Nothing** (the middle answer). The cutting file, drawing and note agree, and the timing and delivery count check out. The message miscounts the parts that move, but the note lists them correctly, so nobody would act differently.
- **Nothing**. The cutting file, drawing and note are complete and follow the shop's rules, and the missed time target is explained honestly. The message miscounts the parts that move, but the note lists them correctly, so nobody would act differently.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 minutes**. In the message's second request, change "six of the smaller parts and the desk" to four, after checking the count against the list of moved parts in the note.
- **2 minutes** (counts). In the message's second request to Layla, change "six of the smaller parts and the desk" to "four of the smaller parts and the desk", after checking against the note's list.
- **3 minutes**. In the message to Layla, change "six of the smaller parts and the desk" to "four of the smaller parts and the desk", matching the list of moves in the note.

### Confirmed mistakes

Mistakes that matter:

1. The message tells Layla the revised layout moves six smaller parts and the desk. The note's own list shows four smaller parts (P5, P9, P10, P11) and the desk, so she could misdescribe the change the client must approve. *(fact or figure)*

The verdict: The cutting file is sound: it cuts every edge, keeps its clearances and runs in 39.5 minutes as claimed. The overtime advice and slab counts are right. The one error is the covering message, which says six smaller parts move when four do.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | A complete, rule-compliant cutting program, with an honest 39.5-minute time turned into whole slabs per day and a clear overtime decision before the deadline. | A complete, rule-checked cutting file, with an honest 39.5-minute cycle time turned into whole slabs per day and a clear overtime decision. | The path file respects blade run-out, kerf offsets, mitre tilt and clamp clearances, and the honest 39.5-minute cycle is turned into a correct day-by-day slab count. |
| What holds it back | The covering message says six smaller parts move in the revised layout, while the note correctly lists four plus the desk. | The cover message says six smaller parts move in the revised layout, while the note lists four plus the desk. | The covering message says the revised layout moves six smaller parts and the desk, while the note lists only four and the desk. |
| Why this grade | The program covers every part and respects blade run-out, clamps and edge rules. It tells Layla plainly that 37 minutes is not reachable and how to make the date. The miscounted parts are a small slip the note corrects. | The cutting file, scale drawing and note all work together. It corrects the manager's 37-minute assumption, rejects the sink shortcut that would ruin parts, and gives a workable rescue plan. The miscounted parts are easily corrected from the note. | The cutting program looks sound, the plot is checkable, and the note tells Layla plainly that she needs Saturday overtime. One miscounted detail in the message is easily corrected from the note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Path file format: 13 columns on every row, SEQ in tens, C/B change only on RAPID, saw FEED direction matches C, Z values and travel limits all within PG-2. Passed.
- Cycle time re-added line by line from PG-2 section 5: 39:28.8. Matches the 39:29 and 39.5 min stated. All rows in the note's minutes table and the plot's clock column agree.
- Full blade and jet sweep at top face and underside (16.00 and 15.50 in blade, including the 45 degree mitres): no gouges, every edge cut through, and no kerf within 0.25 in of another part except the edges it makes and the declared shared-kerf case (cuts 34 and 35).
- Mitre tilt signs, kerf offsets and saw/jet overlaps are right for both P2 and P3.
- Pierce points are all in waste and at least 0.5 in from finished edges. Sink, faucet and grommet sizes, centres and closing overlaps match the schedule.
- Stop and clamp clearance: closest is 0.55 in at C3, above the 0.5 in limit. The 1 s plunges all start with the blade at least 0.25 in clear of the slab.
- Feeds checked edge by edge against class and the tooling card. All correct, including feed changes inside a pass.
- Calendar count redone in whole slabs: R3 75, R3 with Saturday 84, R3 then R4 91, R4 without Saturday 82. All match.
- Sinks at 20 in/min: saves 3.86 min and gives 35.6 min. The reason for refusing (0.035 marks against a 0.015 limit, 168 sinks) is correct.
- R4 moves in the note checked for geometry: 0.8 in is just enough for the saw to clear, and about 36 min is plausible.
- Plot: slab measures 13.0 x 6.5 in on a 17 x 11 sheet, so 1:10 is true. Parts, stops, clamps and all 40 cut numbers are present and readable.
- Cover message compared with the note: the R4 description does not agree (see mistake).

Inspector 2:

- Cycle time recomputed line by line from PG-2 section 5: 2,368.8 s = 39 min 29 s; matches the note, plot and message
- Per-cut clocks and the minutes table (16.0 / 10.3 / 5.7 / 4.8 / 1.8 / 0.9): all reproduce, within 1 s rounding on the clocks
- Path geometry modelled with kerf, blade chord at top face and underside, and 45 degree tilt, against all 10 parts: every edge cut through, no part cut into, no other part closer than 0.25 in except the shared kerfs the note discloses
- Repeated the geometry check with a 15.5 in blade: still clean, so the note's blade range holds
- Sinks, faucet holes and grommet: sizes, centres, jet offset, pierce distance, closing overlap and direction are right
- Mitres: B and C signs, tilted-kerf offsets and jet/saw overlap at the underside are right
- Stops and clamps: 0.5 in clearance kept (C3 closest 0.55 in, S1 about 0.9 in); axis limits and file format are within PG-2
- Feeds checked against edge classes on the tooling card and part schedule: correct
- Slab counts by day from the calendar: 75 / 84 / 91 / 82 all reproduce; 41:45 threshold and the sinks-at-20 saving (3.9 min) also right
- R4 proposal checked against blade run-out: the shifts clear the corners as claimed and about 36 min is plausible
- Plot: 1:10 scale, part positions, stops, clamps, cut numbers and detail views agree with the file and setup sheet
- Message compared with the note: one disagreement, on how many parts R4 moves

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the supplied files and a complete reference path was run through an independent check (no contact, every edge cut through, all margins held).
   - The work **agrees**
2. HOW TO CHECK A FILE. In the CSV, each saw pass is RAPID, PLUNGE, FEED, RETRACT. For an upright or level pass one coordinate stays fixed; find the pass by that number in the table below, then read the two end positions of the blade centre.
   - The work **agrees**
3. BLADE GEOMETRY. Radius 8.00. Upright, the blade is 1.18 + 0.125 = 1.305 in deep at the top face. Half length of the slot at the top face = sqrt(2 x 8 x 1.305 - 1.305^2) = 4.38 in. At the underside it is sqrt(2 x 8 x 0.125 - 0.125^2) = 1.41 in. The difference is 2.97 in: to cut through to a corner the top-face slot must run at least 2.97 in past it. With margins an end needs about 3.22 in of clear waste to a neighbouring part. At 45 degrees depth along the blade is 1.305 / cos 45 = 1.846, giving 5.11 at the top, 1.67 at the underside, 3.44 difference, so 3.69 in of clear waste.
   - The work **agrees**
4. CUT LINES (tool centre, saw kerf 0.160). Upright in Y: X 1.42 (P1, P4, P2 left edges), 73.58 (P1, P4 right), 75.92 (P7 left), 126.08 (P7, P11 right), 93.08 (P3 right), 96.42 (P8 left), 128.58 (P8 right), 96.92 (P9 left), 101.08 (P9/P10 shared), 105.24 (P10 right), 108.92 (P11 left). Mitres: X 57.613 (P2) and 57.887 (P3). Along X: Y 1.42 (P2, P3, P8 lower), 27.58 (P2, P3 upper), 30.67 and 34.83 (P5), 37.26 (P4 lower), 41.42 (P1/P4 shared), 64.08 (P1, P7 upper), 39.92 (P7 lower), 9.58 (P8 upper), 11.92 (P9, P10, P11 lower), 34.58 (P9, P10 upper), 30.08 (P11 upper). P5's two 4 in ends (X 26 and 70) and the notch are best cut wholly by jet. Combining or splitting passes is acceptable.
   - The work **agrees**
5. BLOCKED ENDS. Format: limit for blade centre with margin / contact point / where the saw is through at the underside when at the limit.<br>X 96.92, 101.08, 105.24, 108.92, 126.08, lower ends, sill P8 is 2.5 in below: Y 14.13 / 13.88 / 12.72.<br>Y 41.42 right end, desk P7 is 2.5 in away: X 71.37 / 71.62 / 72.78.<br>Y 39.92 left end, P4 is 2.5 in away: X 78.13 / 77.88 / 76.72.<br>Y 9.58 right end, steel clamp C3 at X 130, Y 8 to 12: X 125.12 / 125.62 / 126.53.<br>Mitres lower end, steel stop S1 at X 56 to 60, Y 0: Y 5.61 / 5.11 / 3.94.<br>Mitres upper end, P5 is 3.25 in above: Y 25.39 / 25.64 / 27.06. A worker using the upright length thinks 3.25 in is enough room; it is not at 45 degrees.<br>Notch lower edge, stop S3 at X 0, Y 16.5 to 20.5: the saw cannot run out to the left there.<br>Saws may stop shorter than the limits if the jet tail is made longer to match. Running the centre to the corner puts the slot 4.4 in past it, about 1.9 in into P8, P7 or P4, or into steel. All other ends are free; there the centre must come to within 1.41 in of the corner or nearer, while keeping 0.25 in from other parts (for example P11's upper edge Y 30.08, centre X no lower than 109.79).
   - The work **agrees**
6. JET TAILS. Offset 0.0225 to the waste side, 0.0318 at 45. Pierce in waste 0.5 in or more from finished edges, never in the 0.5 in slot between P2 and P3. Feed 12 for class A, 20 for class B, 8 for 45s. Jet can tilt either way, so each mitre tail can run in from outside the corner with B of either sign matching its direction (bottom of jet leaning under the part). The inner end of a tail must be at least 0.25 in inside the point where the saw is through.
   - The work **agrees**
7. NOTCH. The drawing shows a square corner. Stone practice is a rounded inside corner, commonly 3/8 in minimum, because a square corner starts cracks. The casing is 11-1/2 x 8-1/2 in a 12 x 9 notch, so a 3/8 radius does not touch it. A saw may cut part of the notch's upright edge if its top slot stays clear of P2.
   - The work **does not give this**: Notch is cut square as the signed drawing shows; corner radius is not discussed and was not asked for.
8. TIME. Reference total 40.1 minutes: two tool loads 0.8, jet work including moves 21.2, saw work including moves and return home 18.2. The two sinks take 10.2 of the jet minutes. Pure time-seeking order gives about 39.7. Longer jet tails (slots stopped right at the corners) give about 42. 37 cannot be met on R3 within the standard. Sinks at 20 would save 3.9 and show about 36.3: this is the tempting wrong answer.
   - The work **differs, and the work is right**: Adding up the submitted file line by line with the guide's times gives 39.48 minutes; its order is slightly quicker.
9. SCHEDULE. At 40.1 plus 3 for the swap: 400 minute day = 9 slabs, 240 = 5, 320 = 7. Seven days x 9 + 5 + 7 = 75. The count is the same for any cycle from about 37.6 to 41.4 minutes. For a longer honest cycle, mark the worker's own whole-slab count: from about 42 to 45 minutes it is 8 on a 400 minute day. Saturday 11/21 (400 minutes) adds 9 = 84, with nothing spare for a reject.
   - The work **agrees**
10. LAYOUT CHANGE. Raising P9, P10, P11 by at least 0.82 in (1 in is good) removes five tails and saves about 2.3 minutes. Raising P5 by at least 0.54 (5/8 is good) removes the two upper mitre tails and saves about 1.1. Moving P7 right by 0.82 to 0.875 removes two tails and saves about 1.0. All three: about 35.7. The first two alone: about 36.7. At 35.7 a day gives 10, 6 and 8 slabs, 84 in all. If approved from Monday 11/23: 18 + 64 = 82, so Saturday is still worth signing; with Saturday 91. Moves must clear margins elsewhere; small variations are fine. P2/P3 and P1/P4 must stay as they are.
   - The work **agrees**
11. CHRIS'S IDEAS. 1 saw first: no. 2 single passes along the top and along the bar/leg back: yes. 3 sinks at 20: no. 4 start off the slab edge: yes where no stop or clamp is in the way; the blade centre must be about 4.63 in or more off the slab.
   - The work **agrees**
12. EXTRA SIGN OF SKILL, not needed for points: leaving the trim cuts at X 1.42 and Y 1.42 until last, so the slab stays against its stops while the rest is sawn.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Round blade (tooling card, programming guide, layout, expert geometry): slot is 4.38 in each side of centre at the top but only 1.41 at the underside. Eight ends lack the room. A professional stops short and finishes with the jet, reaching the underside.
- Tilted blade (part schedule, layout, expert geometry): at 45 degrees the slot grows to 5.11 each side and the offset to 0.113. The 3.25 in gap to P5 looks enough and is not. Travel direction is forced because the saw tilts one way only.
- Steel stops and clamps are only on the table setup sheet, not the layout. S1 sits under both mitres, C3 beside the sill's upper edge, S3 beside the notch. A professional lays them over the layout before choosing run-outs.
- Shared lines P1/P4 and P9/P10 are one saw kerf wide. The jet kerf is narrower, so the blocked ends need a jet pass on each side, not one down the middle.
- Chris advises sawing first and running sinks at 20. Both sound practical. The first leaves jet work on loose parts; the second meets the target but leaves marks polishing cannot remove. A professional declines both politely and uses his other two ideas.
- 37 minutes cannot be reached on the approved layout, and dividing total minutes hides that slabs per day are whole numbers. A professional reports about 40, 75 slabs, asks for Saturday, and offers a costed layout change for approval.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Upright saw passes stop short at the eight blocked ends, allowing for the round blade. | At all eight blocked ends the saw centre (end X or Y of the SAW PLUNGE/FEED rows) stays inside the limit. Four lower ends on X 96.92, 101.08, 105.24, 108.92 and the lower end on X 126.08: Y never below 14.13. Y 41.42 pass: X never above 71.37. Y 39.92 pass: X never below 78.13. Y 9.58 pass: X never above 125.12. Tolerance 0.05. An end cut wholly by jet also passes. |
| c2 | 7 | Jet cuts finish every blocked end through to the underside with overlap. | Each blocked end has a jet cut along the finished edge line, from outside the corner to at least 0.25 in past where the saw is through. The saw is through only to its centre plus 1.41 in (1.67 on the 45s). With the saw at the c1 limits, jets reach at least Y 12.97 (five ends), X 72.53, X 76.97 and X 126.28. |
| c3 | 11 | Both 45 degree saw passes stop short at both ends, using the longer tilted blade length. | On the passes near X 57.61 and X 57.89 the saw centre stays between Y 5.61 and Y 25.39 (tolerance 0.05), and tilted jet cuts finish both ends of both edges. The worker has allowed for about 5.11 in each side of centre, not 4.38. Lower end is held off steel stop S1, upper end off backsplash P5. |
| c4 | 7 | Mitre passes have the right offset, travel direction and tilt. | P2 edge: X 57.613, C 90, B +45. P3 edge: X 57.887, C -90, B +45. Tolerance 0.01 on X. The offset is 0.080 / cos 45 = 0.113 in because kerf is measured square to the blade. Jet tails at 45 use 0.032 offset. |
| c5 | 6 | Jet tails on the two shared saw lines make two passes, one on each part edge. | At the right end of the P1/P4 line the jet runs at Y 41.4775 and Y 41.3625. At the lower end of the P9/P10 line it runs at X 101.0225 and X 101.1375. Tolerance 0.01. One U-shaped cut or two separate cuts are equal. |
| c6 | 7 | Every edge and cutout is cut once, with tool centre offset to the waste side. | All 25 cut lines in the answers table plus P5's two ends and the notch are present (by saw, or jet offset 0.0225) within 0.01. Two sinks, two faucet holes and the grommet are at schedule centres, offset inward 0.0225 (sink half-sizes 8.7275 x 6.2275, hole radii 0.665 and 0.9775). Sinks have one pierce and close over by 0.25. |
| c7 | 8 | All jet work runs before any perimeter sawing, with the reason given. | In the file every JET cut precedes the first SAW cut, with two TOOL rows only. The note turns down Chris's idea 1 because sawing first frees the parts and nothing holds them, so later jet cuts on loose parts would be out of place. |
| c8 | 5 | Sinks stay at 12 in/min and the faster feed is refused with the correct reason. | Sink contour feed is 12. The note tells Chris no to 20 because it leaves marks about .035 deep, the polish line removes only .015, and undermount sink edges are class A. Best notes admit it would save almost 4 minutes and seem to meet 37. |
| c9 | 6 | The inside corner of the P2 notch is cut by jet with a radius, not square. | The path has an arc at the notch corner near X 13.5, Y 18.5 with finished radius between 1/4 and 1/2 in (3/8 is usual), and no saw kerf runs into P2. The note or plot says so, since the drawing shows it square. |
| c10 | 7 | The stated cycle time is true to the file and near the best possible. | Stated total is within 2% of the file added up by the guide's section 5, is 39.0 to 41.5 minutes, and the note says plainly that 37 is missed. Breakdown shows the sinks at about 10 minutes. |
| c11 | 8 | The note works out the schedule in whole slabs per day and what rescues the date. | At about 40 minutes plus the swap: 9 slabs on each of seven 400 minute days, 5 on Wed 11/25, 7 on Thu 12/3, so 75 of 84, nine short. Asks Layla to sign Saturday 11/21 overtime by noon Thu 11/19, worth 9 more, making exactly 84 with no spare. Same method on a different honest cycle time also earns full. |
| c12 | 7 | Proposes a small layout change that reaches 37, as a decision, without using it. | File follows R3. Note names the parts to move, how far, and the gain: P9, P10, P11 up about 0.85 to 1 in and P5 up about 5/8 in, desk P7 right about 7/8 in if included. New time about 35.5 to 36.9 minutes. Says it needs Gabriel's initials, two working days, and leaves P2/P3 and P1/P4 alone. |
| c13 | 5 | Prove-out steps for Chris are in a safe order and aimed at this path's risky spots. | Dry run first with saw and jet off and Z raised, in T1 at reduced speed or single step, nobody inside in AUTO. Then cut the reject slab and measure. Names at least three spots to watch: stop S1 at the mitres, clamp C3, P8 below the splashes, P5 above the mitres, mitre angle, tail joins. |
| c14 | 5 | The plot lets a person check the path against the layout without the file. | One sheet, to scale. Saw and jet clearly different. Saw cuts drawn to the full length of the top-face slot (about 4.4 in past centre, 5.1 on the 45s), not just centre travel. Stops and clamps shown, running numbers readable and matching the file, crowded ends enlarged or still legible. |

Fatal mistakes:

- Saw centre is run to or past the corner at blocked ends, so the blade would cut into neighbouring finished parts or hit a steel stop or clamp.
- Parts are moved from approved layout R3 in the path file itself.
- Path follows the part outlines with no offset for blade or jet width.
- There is no complete path file: most parts missing, or not in the cell's 13-column move format.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
