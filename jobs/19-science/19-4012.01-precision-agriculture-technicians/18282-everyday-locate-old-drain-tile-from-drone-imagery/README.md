# Locate old drain tile from drone imagery

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18282

> **O\*NET task:** Identify spatial coordinates, using remote sensing and Global Positioning System (GPS) data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Tie a drone picture to GPS targets and deliver true coordinates for every old drain pipe in a farm field so new pipe can go between them. |
|:---|:---|
| Employer (invented) | Normanskill Land Drainage, Inc., Albany, NY |
| To hand over | Points CSV, tile lines DXF and 11 x 17 location sheet PDF |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 7.5) |
| Left for a person after the AI | **33 minutes**, so 92.7% of a person's time is saved (three judges: 33 minutes, 33 minutes, 33 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Rojas <krojas@normanskilldrainage.com>  
> **To:** Luz Morris <lmorris@normanskilldrainage.com>  
> **Date:** Tuesday, January 13, 2026, 8:22 AM  
> **Subject:** Fwd: Knight Field 7, where is the old tile?
>
> Good morning Luz,
>
> I hope you had a good weekend. Could you take this one for Bradley? He needs the old tile system in Knight Field 7 located so he can lay out new laterals between the old ones. Andre and Ebony did the field work last year, and everything is in the folder: the April drone picture, the rover export, their two field sheets and the 1984 sketch.
>
> The drone picture was positioned from the drone's own GPS, so please tie it to the ground targets before you read anything off it.
>
> Please make the usual three files from TL-3 under the new job number, 26-014: the points CSV, the lines DXF and the 11 x 17 location sheet as a PDF. Bradley would like them by Friday.
>
> Thank you so much. I always feel good handing these to you.
>
> Karen  
> Mapping and Survey
>
> ---------- Forwarded message ----------  
> **From:** Bradley Dominguez <bdominguez@normanskilldrainage.com>  
> **To:** Karen Rojas <krojas@normanskilldrainage.com>  
> **Date:** Monday, January 12, 2026, 3:47 PM  
> **Subject:** Knight Field 7, where is the old tile?
>
> Hi Karen,
>
> Happy New Year! Kenneth Knight signed for Field 7, and we're splitting the old 66 ft spacing as soon as the frost is out. Before I draw anything I need to know where the old pipe really is: the outlet, the main, every lateral from the main to its upper end, and the line they added in '97. The blowout too, please, since we'll fix it while we're there.
>
> Side to side, I need the old lines within 2 ft, or the plow could cut one. The upper ends can be within 10 ft. If there's any line you can't hold to that, tell me which one and I'll have the crew probe it before we start.
>
> The points go into Kevin Ford's rover and the DXF goes into my design.
>
> Thanks, you two are the best.
>
> Bradley  
> Drainage Design

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TL-3\_tile\_locate\_files.docx](inputs/TL-3_tile_locate_files.docx) · Word document, 37 KB
- [knight\_f07\_1984\_tile\_sketch.pdf](inputs/knight_f07_1984_tile_sketch.pdf) · PDF, 202 KB
- [knight\_f07\_field\_sheets.pdf](inputs/knight_f07_field_sheets.pdf) · PDF, 5 KB
- [knight\_f07\_ortho\_20250424.jgw](inputs/knight_f07_ortho_20250424.jgw) · JGW file, 1 KB
- [knight\_f07\_ortho\_20250424.jpg](inputs/knight_f07_ortho_20250424.jpg) · picture, 1.4 MB
- [knight\_f07\_ortho\_20250424.prj](inputs/knight_f07_ortho_20250424.prj) · PRJ file, 1 KB
- [knight\_f07\_rover\_export.csv](inputs/knight_f07_rover_export.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_location\_sheet.pdf](output/26-014_location_sheet.pdf) · PDF, 2.1 MB
- [26-014\_tile\_lines.dxf](output/26-014_tile_lines.dxf) · CAD drawing (DXF), 27 KB
- [26-014\_tile\_points.csv](output/26-014_tile_points.csv) · CSV table, 3 KB

26-014\_tile\_lines.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-014_tile_lines.dxf, page 1" width="300"></a>

26-014\_location\_sheet.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-014_location_sheet.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Hi Karen,
>
> The three TL-3 files for Knight Field 7 are done under 26-014. They locate the outlet, the main, L1 to L12, the 1997 line (R1) and the blowout on L5.
>
> **For Bradley**
> - **Side to side:** every old line should be within his 2 ft. Nine rover shots weren't used to draw any line, and the lines miss them by 0.42 ft at worst.
> - **Not probed:** L1, L2, L4, L6, L7, L9 and L10 have no probe hit. They come from the picture alone.
> - **Please have the crew probe the upper end of L1.** It's the only end I can't promise within 10 ft. The streak fades out there, and the 1984 sketch has the line about 7 ft longer. The other upper ends should be within 10 ft.
> - **L11 and L12:** rye hid these in the picture, so they are dashed. Each is drawn straight through three probe hits. L11's tie-in to the main was not dug; I carried the line 40 ft from the last hit.
> - **Spacing is not an even 66 ft everywhere.** L7 jogs about 12 ft north around rock. West of the jog, L7 to L8 is only about 54 ft and L6 to L7 is about 77 ft. L2 and L9 also run slightly off parallel. He should split from the drawn lines, not from 66 ft.
> - **Main:** it stops at L12 with an elbow. The bend near the outlet (M-B1) was not dug; I worked it out from the outlet, the bank probe and the main's line in the field.
>
> **Tying the picture down**
> - The drone picture sat about 5.7 ft east and 4.5 ft south of true.
> - I corrected it to all seven ground targets, and the average miss is now 0.11 ft.
> - For GT5 I used the re-shot (GT5A), because the first shot never got a fix.
>
> **Loading the files**
> - Coordinates are State Plane East, US survey feet. The DXF should come in at 1:1 with no unit conversion.
> - The location sheet is 1 in. = 100 ft when printed at 100%.
>
> Files are in output/:
> - 26-014_tile_points.csv
> - 26-014_tile_lines.dxf
> - 26-014_location_sheet.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 33 minutes | 2 | 2 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The old pipes match the photo and probe hits, and all three files agree. But one short stretch of L7 is drawn 2 to 4 ft off, while the sheet promises the 2 ft the designer needs.
  - Move the first bend on old pipe L7 about 21 ft east so the line passes north of the rocks, then update the points file, drawing and sheet. (20 minutes)
- **20 minutes** (counts). Nearly every line matches the photo and the probe hits closely. One short stretch of L7 is 2 to 4 ft off, beyond the 2 ft limit Bradley set, while the sheet says it is within it.
  - Move the first bend on old pipe L7 about 21 ft east so the line passes north of the rocks, then update the points file, drawing and map sheet. (20 minutes)
- **20 minutes**. The outlet, main, blowout and other lines match the picture and probe hits. But one short stretch of L7 is 2 to 4 ft off, while the sheet promises the 2 ft the designer needs to avoid cutting pipe.
  - Move the first bend on old line L7 about 21 ft east so the pipe passes north of the rocks, then update the points file, drawing and map sheet. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The first bend on lateral L7 is about 21 ft too far west, at the edge of the loose rocks. The picture shows the pipe passing north of them, so the line is roughly 2 to 4 ft off there, yet the sheet promises 2 ft everywhere. *(fact or figure)*

The verdict: The picture is tied correctly to the ground targets, and the lines pass within half a foot of the probe hits, with the doubtful L1 end flagged. The one fault is L7's bend at the rock, drawn a few feet off with no warning.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It ties the drone picture to the ground targets correctly and delivers all three standard files, with honest checks against the probe hits. | It corrects the drone picture to the ground targets and locates every line, with probe checks showing misses of 0.42 ft or less. | Ties the picture correctly to the ground targets and delivers all three files to the company standard, with lines checking within half a foot of probe hits. |
| What holds it back | Lateral L7 is drawn 2 to 4 ft off beside the rocks, yet the sheet promises 2 ft everywhere and never sends the crew there. | The first bend on L7 is about 21 ft too far west, yet the sheet promises 2 ft accuracy on every line. | The first bend on lateral L7 is about 21 ft misplaced, putting the line 2 to 4 ft off there while the sheet promises 2 ft everywhere. |
| Why this grade | All the old pipes are mapped, checked and ready for the rover and the design. One short bend is a few feet off and should have been flagged, but new pipe runs about 33 ft away. | All three files are complete, follow the company standard and are ready to use. One short stretch of L7 is 2 to 4 ft off without warning, but new pipe planned midway between old lines should clear it. | The whole old pipe system is located, checked against field probes and ready to load. One short stretch of one line is a few feet off and unflagged, but new pipe goes about 33 ft away. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. Nearly everything is well located and checked. But one old pipe is drawn 3 to 4 ft off beside the rocks, while the designer is told it is within his 2 ft limit, so a plow could cut it.
  - Move the first bend on line L7 about 21 ft east so the pipe passes north of the rock pile, and update the points file, drawing and map sheet. (25 minutes)
  - Correct the promise that every line is within 2 ft, and ask the crew to probe L7 at the rock bend, in the message and on the sheet. (8 minutes)
- **33 minutes** (counts). Nearly everything checks out well against the field probes. But one old pipe is drawn 3 to 4 ft off beside a rock pile, while the message promises 2 ft, and a plow could cut a pipe there.
  - Move the first bend on old line L7 about 21 ft east so it passes north of the rock pile, and update the points file, drawing and map sheet. (25 minutes)
  - Correct the promise that every line is within 2 ft, and ask the crew to probe L7 at the rock before plowing, on the sheet and in the message. (8 minutes)
- **33 minutes**. Nearly all of the old pipe is well located and checked. But one line is drawn through a rock pile, 3 to 4 ft off, while the designer is told everything is within his 2 ft limit.
  - Move the first bend on old line L7 about 21 ft east so it passes north of the rocks, then update the points file, drawing and map sheet. (25 minutes)
  - Correct the promise in the message and sheet that every line is within 2 ft, and ask the crew to probe L7 at the rocks before plowing. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The first bend on L7 is about 21 ft too far west, so the line is drawn through the rock pile. The picture shows the pipe passing north of it, 3 to 4 ft from the drawn line for a short stretch. *(fact or figure)*
2. The message and sheet promise every old line is within 2 ft side to side. L7 at the rock jog is not, and it was never probed, so it should have been flagged for the crew to probe. *(reasoning or advice)*

Slips that would do no harm:

1. The message says L11 and L12 are each drawn through three probe hits. L11 is drawn through two, and L12 through one hit and the dug elbow. The other hits were checks, missed by under 0.3 ft. *(wording)*
2. The message calls 0.11 ft the average miss at the ground targets. That figure is the root-mean-square; the plain average is about 0.09 ft. *(wording)*

The verdict: The picture is tied down correctly, the three files follow the company standard, and almost every line matches the picture and probe hits. The exception is L7 at the rock, drawn 3 to 4 ft off despite a promise of 2 ft.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It ties the drone picture to all seven ground targets and delivers every old line, checked against independent probe hits to within about half a foot. | It corrects the drone picture properly to the ground targets, locates every line, and shows honest checks against independent probe hits. | It ties the drone picture tightly to the ground targets and proves the drawn lines against nine independent rover shots, missing by at most 0.42 ft. |
| What holds it back | L7 is drawn 3 to 4 ft off through the rock pile for a short stretch, while the message promises every line within 2 ft. | L7's first bend is misplaced, so a short stretch is 3 to 4 ft off while the sheet promises 2 ft everywhere. | L7 is drawn 3 to 4 ft off at the rock jog, yet the message promises every line is within 2 ft. |
| Why this grade | All three files are complete, follow the company standard and are ready to use. One short bend on L7 breaks the 2 ft promise without warning, but new pipe runs roughly midway between old lines, well clear of it. | All three files are complete, follow the house standard and are ready to load. One short stretch of L7 breaks the 2 ft promise unflagged, but new pipe would run roughly 27 ft or more away. | All three files follow the company standard and nearly every old pipe is located well within tolerance. One short stretch of L7 is off and unflagged, but new pipe would run roughly 30 ft away. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tied the drone picture to the 7 targets myself (GT5A, not GT5): residuals matched the sheet's table to 0.01 ft, RMS 0.11 ft. The delivered picture sat 5.7 ft east and 4.5 ft south, as stated.
- Fitted the light streaks on the corrected image against every drawn line (main, L1-L10, R1): mean offset 0.3 ft or less on each, so all are inside 2 ft.
- Checked upper ends against where the streak stops: all picture ends are within 10 ft. L1 is the weakest (about 8 ft) and is already flagged for probing.
- Recalculated all 13 distances from probe hits and the blowout to the finished lines: all match the sheet, worst 0.42 ft. Nine rover shots were not used to draw a line, as stated.
- Converted all 33 points from grid to latitude and longitude using the supplied .prj: all agree to 8 decimals.
- Checked the CSV against TL-3: column order, names, codes, sources, decimals, shared points on their own rows and L5-BLOW naming are all correct.
- Checked the DXF: layers are right, there are 14 open polylines drawn low end to upper end, vertices match the CSV, only L11 and L12 are dashed, units are feet, and the audit is clean.
- Measured the location sheet: 11 x 17, true 1 in. = 100 ft. Bar scale, grid ticks, image position and line positions are correct, and all text is legible.
- Compared line lengths with the 1984 sketch: L1 is 7 ft short, as stated. The others are within about 6 ft and R1 is 479 ft against about 480 ft.
- Checked the message's figures: L7 jog about 12 ft, L7-L8 about 54 ft, L6-L7 about 77 ft, L11 carried 40 ft, R1 41 ft below L1. All are correct.

Inspector 2:

- Found the seven checker centres in the picture and refitted the affine myself: same residual at every target to about 0.01 ft, RMS 0.11 ft, raw shift 5.7 ft east and 4.5 ft south. All match the sheet.
- GT5 (FLOAT) was left out and GT5A (FIXED) used. Correct.
- Laid every picture-read line over my own corrected image in 20 to 60 ft pieces: main, L1 to L10, the L7 jog and R1 all follow the light streaks, with no steady side offset.
- Compared upper ends with where the streaks fade and with the 1984 paced lengths: all reasonable. L1 is the weakest and is flagged for probing.
- Recalculated the misses from all 13 hits to the finished lines: all match the control box, worst 0.42 ft (P3 and P4).
- Reprojected every CSV point to latitude and longitude on NAD83(2011): all agree to 8 decimals within rounding.
- M-B1 lies on the OUT1 to P1 line and on the main's field line. L11-J lies on the P10 to P12 line carried 40.0 ft to the main. All other junctions sit on the main within 0.02 ft.
- Spacing claims hold: jog about 12 ft, L7 to L8 about 54 ft and L6 to L7 about 77 ft west of the jog, R1 41 ft below L1.
- DXF: 14 open polylines drawn low end to upper end, TL-3 layers, L11 and L12 dashed, units code feet, vertices and 33 named points match the CSV, audit shows no errors.
- CSV: TL-3 columns, order, decimals, names, codes and sources all correct.
- Location sheet: 17 x 11 in., measures 1 in. = 100 ft, bar scale and grid ticks correct, all 33 rows match the CSV, nothing unreadable.
- All requested items are present: three files under 26-014, outlet, main, L1 to L12, the 1997 line and the blowout.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Image correction: the image as delivered (world file) sits on average 5.7 ft too far east and 4.5 ft too far south of the rover shots on GT1-GT4, GT5A, GT6, GT7, so it moves about 5.7 ft west and 4.5 ft north. The offset varies 4.6-6.7 ft E and 3.5-5.3 ft S (about 0.13% scale, 0.06 deg rotation). A 7-target affine fit leaves about 0.2 ft RMSE, largest about 0.3 ft. GT5 is a FLOAT shot replaced by GT5A.
   - The work **agrees**
2. System contents: one main (outlet, one bend, end), 12 laterals L1-L12 numbered from the south, one 1997 random R1 with one bend, and one blowout on L5. L7 has two bends at the rock. The dark diagonal strip is the old fence row, and the paired dark lines are wheel tracks, not tile. All coordinates below are N, E in NAD83(2011) NY State Plane East, US survey ft.
   - The work **agrees**
3. Main: M-OUT N 1412044.4 E 623732.7 (GPS, OUT1); M-B1 about N 1412081.3 E 623684.3 (line through OUT1 and P1 meets the main line seen on the image); M-E N 1412851.8 E 623537.9 (GPS, DUG1, same point as L12-J). Length about 845 ft.
   - The work **agrees**
4. L1-L6, main to upper end (image; about 2 ft sideways, 10 ft at ends): L1 1412138.3, 623673.5 to 1412049.0, 623098.1; L2 1412202.4, 623661.3 to 1412109.2, 623080.5; L3 1412268.1, 623648.8 to 1412177.5, 623060.6; L4 1412332.2, 623636.6 to 1412240.1, 623038.5; L5 1412397.4, 623624.3 to 1412301.9, 623024.7; L6 1412463.0, 623611.8 to 1412367.6, 622995.0.
   - The work **agrees**
5. L7-L10 (image): L7 1412526.6, 623599.7, bends near 1412468.8, 623226.0 and 1412473.3, 623170.7, end 1412442.6, 622970.0; L8 1412592.2, 623587.3 to 1412494.4, 622955.7; L9 1412657.8, 623574.8 to 1412554.8, 622933.0; L10 1412721.6, 623562.7 to 1412619.6, 622901.5.
   - The work **differs, and the work is wrong**: L7-B1 is about 21 ft too far west; the picture's streak leaves the drawn line by over 3 ft there.
6. L11 and L12 are hidden by rye and come from probe shots only. L11-J is worked out where the P10-P11-P12 line meets the main (P6 to DUG1): about 1412787.6, 623550.2; L11-E is P10: 1412682.6, 622879.1. L12-J is DUG1: 1412851.8, 623537.9; L12-E is P9: 1412747.2, 622858.5.
   - The work **agrees**
7. R1: ties to the main near 1412099.0, 623680.9 (about 40 ft south of L1), bends near 1412011.9, 623405.7, ends near 1411934.0, 623233.8; about 477 ft. The bend is shallow, so its position along the line is loose. L5-BLOW is GPS shot BO1: 1412359.43, 623386.16.
   - The work **agrees**
8. Checks: finished lines should pass within about 1 ft of P2 (main), P3 (R1), P4 (L3), P5 (L8) and BO1 (L5). A reference solution missed them by 0.1 to 0.7 ft. Latitude/longitude check: M-OUT is 42.708349, -74.010311.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
