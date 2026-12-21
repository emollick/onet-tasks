# Program a robot to remove contaminated concrete

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 19667

> **O\*NET task:** Design or program robotics systems for environmental clean-up applications to minimize human exposure to toxic or hazardous materials or to improve the quality or speed of clean-up operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Program a remote floor-shaving robot to strip PCB-contaminated concrete from a former rail shop bay, and draw its path for the site team. |
|:---|:---|
| Employer (invented) | Tinker Creek Dismantling Co., Roanoke, VA |
| To hand over | Robot job file (CSV) and 11 x 17 path drawing (PDF) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Reid <m.reid@halpernlyle.com>  
> **To:** Tariq Singh <t.singh@tinkercreekdismantling.com>  
> **Cc:** Austin Hayes <a.hayes@tinkercreekdismantling.com>; Graciela Stallworth <g.stallworth@halpernlyle.com>  
> **Date:** Monday, January 12, 2026, 8:14 AM  
> **Subject:** Norwich Yards Bldg 12, Bay 4: shaver job file and path drawing
>
> Tariq,
>
> Bay 4 is next. Please program the RS-24 for the PCB floor removal and send me two things by noon Friday, January 16:
>
> 1. The job file, as one CSV Austin can load straight into the machine. Call it `Bay4_job.csv`.
> 2. The path drawing, as one 11 x 17 PDF. Call it `Bay4_path.pdf`.
>
> These are submittals 05-03 and 05-04. I can't release you to mobilize on the 26th without them.
>
> Removal depths are final. Work Plan Section 5 has the site rules and the list of what goes on the drawing.
>
> Let the machine do everything it can reach. Rosa Cox's hand crew gets only what's left, and they will work off your drawing, so mark those areas clearly and give me the square footage by cell. Graciela will set her air monitoring shifts from your run times.
>
> Attached:
>
> - `HL-2519-104_Bay4_floor_plan.dxf` and `.pdf`: surveyed floor plan, Rev B
> - `Bay4_core_results.xlsx`: core results and removal depth by cell
> - `Work_Plan_Section_5.docx`: floor removal rules
> - `RS-24_Auto_Mode_Guide.pdf`: from Austin, so it's all in one place
> - `Bay2_job.csv`: the Bay 2 file that ran in December, for format
>
> Martha
>
> Martha Reid  
> Project Manager, Halpern & Lyle Environmental  
> Roanoke, VA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bay2\_job.csv](inputs/Bay2_job.csv) · CSV table, 1 KB
- [Bay4\_core\_results.xlsx](inputs/Bay4_core_results.xlsx) · Excel workbook, 11 KB
- [HL-2519-104\_Bay4\_floor\_plan.dxf](inputs/HL-2519-104_Bay4_floor_plan.dxf) · CAD drawing (DXF), 88 KB
- [HL-2519-104\_Bay4\_floor\_plan.pdf](inputs/HL-2519-104_Bay4_floor_plan.pdf) · PDF, 6 KB
- [RS-24\_Auto\_Mode\_Guide.pdf](inputs/RS-24_Auto_Mode_Guide.pdf) · PDF, 9 KB
- [Work\_Plan\_Section\_5.docx](inputs/Work_Plan_Section_5.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bay4\_job.csv](output/Bay4_job.csv) · CSV table, 14 KB
- [Bay4\_path.pdf](output/Bay4_path.pdf) · PDF, 70 KB

Bay4\_path.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Bay4_path.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> The Bay 4 job file (05-03) and path drawing (05-04) are ready. I checked every row of the job file against the surveyed plan, the core depths and the Section 5 rules, and found no violations. It has not been run on the RS-24 controller.
>
> **Runs, for Graciela**
>
> | Run | Cells | Cut length | Time, HOME to HOME | Bag changes |
> |---|---|---|---|---|
> | 1 | E9, E10, F10, then A7–A9, B7, B8, C7, C8 | 1,354 ft | 5.5 h | 3 |
> | 2 | C3–C5, D3–D5 | 868 ft | 3.5 h | 2 |
>
> The manufacturer says these estimates come within about 10% of logged time. At 10% over, run 1 is about 6.0 hours, still under the 6.5-hour limit. The work fits in two days.
>
> **Hand work, for Rosa: 259 sq ft**
>
> | Cells | Sq ft each | Depth |
> |---|---|---|
> | A7, A8 | 33.75 | 1.5 in |
> | A9 | 7.50 | 0.5 in |
> | B7, B8 | 33.28 | 1.0 in |
> | C7, C8 | 2.06 | 0.5 in |
> | C3, C5, D3, D5 | 7.06 | 0.5 in |
> | C4, D4 | 7.06 | 1.0 in |
> | E9 | 17.06 | 0.5 in |
> | E10 | 33.13 | 1.0 in |
> | F10 | 20.69 | 0.5 in |
>
> These areas are hatched red on the drawing, with dimensioned details. About half is around the pit, where the 2.0 ft setback keeps the machine off. The machine also can't pass between the pit and the pedestals at (60, 20) and (80, 20): the gap is 2.75 ft and the frame is 3.0 ft wide.
>
> **Please note**
> - **Clearances:** In places the path runs right at the 2.0 ft pit limit and the 0.25 ft limit elsewhere, to keep hand work down. There is no extra margin, so Austin should confirm the total station setup before run 1.
> - **Bags:** The machine cuts about 10,800 lb, and no bag is planned over 1,850 lb. This assumes an empty bag on the stand at the start. Hand work adds roughly 3,100 lb that is not in the bag plan.
> - **Overcut:** One lane runs 0.25 ft past the B7/B8 line into C7 and C8 to get the required lap. The limit is 0.5 ft. There is no other overcut.
>
> "Prepared by" and "Date" on the title block are blank and need filling in before this is filed.
>
> Files are in output/:
> - Bay4_job.csv
> - Bay4_path.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Replaying the machine file showed safe clearances, correct depths, and matching run times, bag weights and hand-work areas. The rails share a line style with the removal limit, but the label and red strips make them clear enough.
- **Nothing** (counts). I replayed the machine file: clearances, depths, bag weights, run times and hand-work areas all hold and match the drawing. The rails share a line style with the removal limit, but the label and hatching keep them clear.
- **Nothing**. Replaying the machine file found no clearance, depth or bag-weight violations, and the drawing's run times and hand-work areas match it. The rails' shared line style is cosmetic: they are labelled and their hand-work strips are clearly marked.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the drawing, the two floor rails use the same heavy black line that the legend defines as the removal limit. Only one rail is labelled and the legend has no rail entry. Rails should have their own line style. *(layout or craft)*

The verdict: The job file keeps every clearance, depth, bag and time limit when replayed row by row, and the drawing's figures match it. Hand work is cut to about 259 sq ft, practically the minimum. Only the drawing's rail line style is slightly unclear.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | about the same | about the same |
| What it does best | The job file respects every clearance, depth and bag limit, and the drawing's run times, bag weights and hand-work areas match it. | The job file runs clean: every clearance, pass depth, bag weight and run time checks out, and hand work areas match the drawing. | The job file keeps every clearance, depth, bag and time limit while leaving almost the smallest hand-work area the machine allows. |
| What holds it back | The floor rails share the heavy black line used for removal limits, and the legend has no rail entry. | The drawing is dense, and the floor rails share the heavy black line used for removal limits, with no legend entry. | The floor rails are drawn in the same heavy black line as the removal limit, and the drawing is dense in places. |
| Why this grade | I replayed the machine file against the site rules and found no violations. Extra short lanes keep hand work small, and the one-sheet drawing gives the crew clear areas and details. Most professionals would leave more hand work or errors. | Replaying the machine file showed no collisions, no overdeep passes, no overfilled bags, and hand work areas matching the table. Most professionals would slip somewhere on these rules. The only flaw is a minor line-style issue on the drawing. | Replaying the machine file step by step found no collisions, over-deep passes or overfilled bags. Run times and hand-work areas match the drawing, which shows everything the work plan requires. Only a minor line-style slip remains. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I replayed the job file: clearances, depths, bag weights, run times and hand-work areas all hold. The mislabelled gap is really the space left after safety clearances; the machine still cannot pass, so nobody would act differently.
- **Nothing** (counts). I replayed the machine file: it keeps its clearances, cuts to the right depths, and matches the stated times, bag weights and hand-work areas. The mislabelled gap changes nothing anyone does, since the machine still cannot pass.
- **Nothing**. Replaying the machine file showed safe clearances, correct depths, and matching run times, bag weights and hand-work areas. The misdescribed gap beside the pit changes nothing: the machine still cannot pass, and the hand-work areas are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The drawing and message say the gap between the pit and the nearby pedestals is 2.75 ft. It measures 5.0 ft; 2.75 ft is what remains after the required safety clearances. The machine still cannot fit through. *(wording)*

The verdict: The job file obeys every clearance, depth, bag and run-time limit, and leaves very little hand work. The drawing's figures match it. The only slip is calling the pit-to-pedestal gap 2.75 ft without saying clearances were already deducted.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | The job file obeys every clearance, depth and bag limit while using short cross lanes to keep hand work to about 259 square feet. | The job file obeys the clearance, depth and bag rules while using short crosswise lanes to keep hand work to about 259 square feet. | The job file obeys every clearance, depth, bag and run-time rule while using short cross lanes to shrink the hand work. |
| What holds it back | The drawing and message call the pit-to-pedestal gap 2.75 ft, when that is the room left after safety clearances, not the actual 5 ft gap. | The pit-to-pedestal gap is mislabelled as 2.75 ft clear when it measures 5.0 ft, and the path leaves no extra margin at the limits. | The pit-to-pedestal gap is labelled 2.75 ft when it measures 5.0 ft, and some small hand areas lack individual dimensions. |
| Why this grade | Replaying the machine file showed no collisions, over-deep passes or overfilled bags, and its areas and run times match the drawing. The drawing carries everything required. The one mislabelled dimension changes nothing in practice. | The machine file follows the site rules, and the one-sheet drawing carries everything required, including hand areas by cell. Most professionals would leave more hand work or break a clearance somewhere. The one mislabelled gap changes nothing. | Both files are ready to use. The machine path is safe and thorough, and the drawing gives the hand crew and air monitor what they need. The one mislabelled gap changes nothing in practice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated all 353 rows of Bay4\_job.csv: SEQ, RUN, HOME, heading, TURN and note-length format are all valid.
- Swept the 6 x 3 ft frame through every MOVE, CUT, TURN and HOME: no point is closer than 2.0 ft to the pit or 0.25 ft to walls, pedestals or trench, and the trench is never crossed.
- Tracked depth cut by cut: no bite is over 0.25 in, no cut falls within 0.25 ft of a rail, and every machined area finishes at the cell depth.
- Checked overcut: only 0.25 ft into C7 and C8, inside the 0.5 ft limit and as disclosed.
- Checked lane spacing: adjacent lanes are no more than 1.75 ft apart, so the lap is at least 0.25 ft.
- Recalculated run times: 329.8 min (5.5 h) and 210.5 min (3.5 h), with cut lengths of 1,353.9 ft and 868 ft. These match the tables.
- Recalculated bag weights: 1,843, 1,817, 1,780, 1,838 and 1,845 lb, with 1,693 lb at the end and 10,815 lb in total. All match and stay under 2,000 lb.
- Recalculated hand work by cell: every figure and the 258.9 sq ft total match, as do the depth subtotals.
- Worked out the least hand work the machine allows separately: about 258.5 sq ft, so the machine does essentially everything it can reach.
- Checked the drawing at 300 dpi: 11 x 17 sheet, 1/8 in scale correct, lanes, arrows, bag points and hatching match the CSV, and all Section 5.7 items are present.
- Checked pedestals, pit, trench, rails and depths on the drawing against the DXF and the core results: all match.

Inspector 2:

- Job file format: 353 command rows, 9 columns each, SEQ has no gaps, both runs start and end at HOME (6.0, 30.0, heading 0), notes are under 40 characters, every HOLD is marked BAG. Pass.
- Clearance: swept the full 6 x 3 ft frame through every MOVE, CUT, TURN and HOME row. Closest approach is 2.00 ft to the pit and 0.25 ft to walls, pedestals and trench. The trench is never crossed. Pass.
- Cutting rules: no pass exceeds 0.25 in of new depth, every cut follows its heading, no cut enters the 0.5 ft rail strips, and lane laps are at least 0.25 ft. Pass.
- Removal depths: each cell reaches the depth in the core results everywhere outside the stated hand areas. The only overcut is lane 1-42, 0.25 ft into C7 and C8, as disclosed.
- Reach: searched all machine positions at both headings for floor the machine could still cut. Only about 1 sq ft in total is left, as slivers at clearance corners, so hand work is effectively minimal.
- Run figures recalculated: run 1 is 1,353.9 ft, 329.8 min (5.5 h), 3 bag changes. Run 2 is 868 ft, 210.5 min (3.5 h), 2 bag changes. These match the drawing and message, and both runs are under 6.5 h.
- Bag weights recalculated: 1,843, 1,817, 1,780, 1,838, 1,845 and 1,693 lb, with 931 lb carried over and 10,815 lb in total. All match and are under 2,000 lb. Hand work comes to about 3,070 lb, against the stated 'roughly 3,100'.
- Hand work areas recalculated by cell from the geometry: all 16 cells match, the total is 258.93 sq ft, and the split by depth matches.
- Order of work: east cells, then pit area, then rail area, with one run per day, as Section 5.4 requires. Pass.
- Drawing: the sheet is 11 x 17 and the plan measures 1/8 in = 1 ft. Pedestals, pit, trench, rails and doors match the survey. Lane numbers, arrows, bag points, hatching and detail dimensions match the job file. Every item listed in Section 5.7 is present and legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Removal area is 1,505 sq ft in 16 cells after taking out pedestals, pit and trench: 883 sq ft at 0.5 in. (2 passes), 454 sq ft at 1.0 in. (4 passes), 168 sq ft at 1.5 in. (6 passes), at no more than 0.25 in. per pass.
   - The work **agrees**
2. With both headings used, the machine can reach about 1,237 sq ft. The least possible hand work is about 268 sq ft: 78 at 0.5 in., 123 at 1.0 in., 67.5 at 1.5 in. It comes from the 6.0 x 3.0 ft frame, 2.0 ft cut, 0.25 ft clearance, 2.0 ft pit standoff and 0.5 ft rail strips. A sound plan lands near this, up to roughly 300 sq ft if tiny slivers are left.
   - The work **differs, and the work is right**: Replaying the job file leaves about 259 sq ft with no clearance broken, so 268 is not the minimum.
3. Least hand work by cell, sq ft: A7 33.8, A8 33.8, A9 7.5, B7 37.7, B8 37.7, C3 7.1, C4 7.1, C5 7.1, C7 2.1, C8 2.1, D3 7.1, D4 7.1, D5 7.1, E10 33.1, E9 17.1, F10 20.7.
   - The work **differs, and the work is right**: Only B7 and B8 differ: short stepped lanes cut them to about 33.3 each, within all clearances.
4. Concrete cut by machine is about 74 cu ft, or 10,700 lb at 145 lb/cu ft (slightly more with overcut). At 2,000 lb per bag that is 6 bags, so about 5 BAG holds (6 if bags are changed early), each before the running weight passes 2,000 lb.
   - The work **agrees**
5. At least two runs are needed to stay within 6.5 h each. A checked reference plan runs east cells plus pit area in Run 1 (about 1,330 ft of cut, 5.6 h, 3 bag changes) and the rail area in Run 2 (about 870 ft of cut, 3.5 h, 2 bag changes), about 9.2 h in all. Times follow from 6 ft/min cutting, 30 ft/min travel, 10 s per CUT, 1 min per TURN and 20 min per bag.
   - The work **agrees**
6. Closest lane centers: 1.75 ft from walls running alongside; 3.25 ft from walls ahead; Y = 43.25 and 47.75 beside the trench; Y = 2.50 and 17.50 and X = 62.50 and 77.50 beside the pit; Y = 26.25, 28.75, 31.25 and 33.75 beside the rails. Parallel lanes are no more than 1.75 ft apart.
   - The work **agrees**
7. Job file passes a geometric check: every run starts and ends at HOME (6.0, 30.0, heading 0); CUT rows follow the heading; no pass is over 0.25 in.; no cut crosses a rail; the frame never enters the trench, the 2.0 ft pit standoff or the 0.25 ft clearance, including moves and turns; overcut is 0.5 ft or less. The reference file does this in about 380 rows.
   - The work **agrees**
8. Order of work is E9, E10, F10, then A7 to A9, B7, B8, C7, C8, then C3 to C5, D3 to D5. The area north of the trench is reached by going around its west end at X = 62.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
