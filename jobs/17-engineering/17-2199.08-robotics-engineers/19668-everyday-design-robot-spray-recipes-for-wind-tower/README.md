# Design robot spray recipes for wind tower sections

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 19668

> **O\*NET task:** Design robotics applications for manufacturers of green products, such as wind turbines or solar panels, to increase production time, eliminate waste, or reduce costs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design robot paint recipes, stroke drawings and a paint-savings tally for the exterior midcoat and topcoat of a new four-section wind tower. |
|:---|:---|
| Employer (invented) | Shades Valley Tower & Plate, Birmingham, AL |
| To hand over | Excel recipe workbook and four-sheet stroke drawing (PDF) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Booth 2 robot / T97**  
> Monday, January 12, 2026
>
> **Susan Ivanova** 8:14 AM  
> Morning Ryan! Happy Monday. The first T97 rolls into Booth 2 on Feb 2 and I'd love for the robot to paint it, not four guys with airless guns. Can you work up the spray application for the exterior, midcoat and topcoat, all four sections?
>
> **Susan Ivanova** 8:16 AM  
> Pick the tip and pressure from Justin's December trials. Lowest paint use wins, booth time breaks a tie. We are buying SO much overspray right now
>
> **Justin Kealoha** 8:21 AM  
> Hey Ryan, what I need is a recipe for each section and coat, so 8. Everything that goes in one is in PR-207 section 6. I key them in by hand, so one tab per recipe in Excel please, with the checks against the booth limits somewhere I can see them
>
> **Clyde Sims** 8:29 AM  
> and a stroke drawing for the booth wall!! PDF, 11x17, one sheet per section. Shell unrolled, strokes numbered with direction, where the gun goes on and off, and the door area blocked out on S1. My guys need to see where it starts and where the lap closes
>
> **Susan Ivanova** 8:33 AM  
> Oh and one more tab, sorry: litres and spray time per section and coat, then the tower total against what we'd use by hand. Clyde's T80 log has the hand numbers, just scale it by area. Dollars per tower and for the year, we have 46 T97s on the 2026 build plan. Paint only, leave labor out of the dollars
>
> **Susan Ivanova** 8:35 AM  
> Files are in the channel: drawing, can schedule, coating spec, PR-207, trials, T80 log. So it's one workbook and one PDF. Thursday end of day works, Justin wants Friday to load it. Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-114\_rev4\_exterior\_coating.docx](inputs/CS-114_rev4_exterior_coating.docx) · Word document, 39 KB
- [PR-207\_booth2\_robot\_standard.pdf](inputs/PR-207_booth2_robot_standard.pdf) · PDF, 83 KB
- [T80\_paint\_log\_2025.xlsx](inputs/T80_paint_log_2025.xlsx) · Excel workbook, 12 KB
- [T97-EXT-001\_revB.pdf](inputs/T97-EXT-001_revB.pdf) · PDF, 12 KB
- [T97\_can\_schedule.xlsx](inputs/T97_can_schedule.xlsx) · Excel workbook, 7 KB
- [tip\_trials\_booth2\_2025-12.csv](inputs/tip_trials_booth2_2025-12.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T97\_Booth2\_spray\_recipes.xlsx](output/T97_Booth2_spray_recipes.xlsx) · Excel workbook, 91 KB
- [T97\_Booth2\_stroke\_drawings.pdf](output/T97_Booth2_stroke_drawings.pdf) · PDF, 163 KB

T97\_Booth2\_stroke\_drawings.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="T97_Booth2_stroke_drawings.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="T97_Booth2_stroke_drawings.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Susan, Justin, Clyde: the workbook and the stroke drawings for the T97 exterior are ready. All eight recipes pass every booth limit on paper; nothing has been run on the robot yet.
>
> **Susan: tips, paint and dollars**
>
> | | Midcoat EP-480 | Topcoat PU-260 | Tower |
> |---|---|---|---|
> | Tip and pressure | 721 at 180 bar | 719 at 140 bar | |
> | Robot, litres | 254 | 183 | 437 |
> | By hand, litres (T80 log by area) | 357 | 244 | 601 |
> | Saved per tower | \$1,419 | \$1,306 | **\$2,725** |
> | Saved per year, 46 towers | \$65,260 | \$60,083 | **about \$125,300** |
>
> - **Tips passed over:** Tip 521 would use about 1 L less midcoat, but it needs 1.22 m/s and the rail stops at 1.00. Tips 513 and 615 would save 1 to 2 L of topcoat, but they run past the paint's open time.
> - **Where the saving comes from:** I estimate about 70% is from thinner film, not less overspray. The hand crews average 166 and 83 µm; the robot aims for 132 and 66. The dollars depend on the robot holding that film.
> - **Spray time:** 5.2 hours per tower against 17.7 by hand. That is not in the dollars.
>
> **Justin: before you key Friday**
> - **Index angle:** Key it as shown (5.30, 5.63, 6.21), which is rounded up. Rounded down, the error adds up and the closing lap drops below 50% overlap.
> - **Signals outside the can zones:** The end triggers fall just outside the first and last cans. Those zones need to hold their speed and R slope out to the turn. Please confirm the panel does that.
> - **S3 topcoat is tight:** It takes 40.6 minutes. Open time is 45 minutes at a 20 °C shell but only 41 at 22 °C, which CS-114 allows. At 22 °C the turnaround can average no more than 6.4 s against your 6.0 s allowance, so please time it first. S2 topcoat is next, at 39.9 minutes.
> - **Door frame clearance:** 171 mm at the frame corner, against 150 needed. I scaled the frame width off the drawing because it isn't dimensioned, so measure it before the first S1 run.
>
> **Clyde: the S1 door**
> - **Blend strip:** Breaking strokes at the hand zone leaves a strip just outside it, above and below the door on the sheet, with only one pass. It is up to 54 mm wide on midcoat and 154 mm on topcoat, and shaded pink on sheet 1. The stripe crew needs to blend out over it or it will read low.
> - **Reading the sheets:** Midcoat is on the left and topcoat on the right. Clock angle increases down the sheet, and the bottom edge joins the top.
>
> The single-reading film estimates assume an even fan, so check DFT on the first S1 before relying on them. I left "Prepared" and "Checked" blank on the drawings.
>
> Files are in output/:
> - T97_Booth2_spray_recipes.xlsx
> - T97_Booth2_stroke_drawings.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight recipes, limit checks, wall drawings and savings figures are there and agree with the source files. One explanatory note is loosely worded, but the numbers to key in are right, so nobody would act differently.
- **Nothing** (counts). The paint settings, gun positions, speeds, limit checks, wall drawings and savings agree with the source files when recalculated. One explanatory note is loosely worded, but the numbers to key in are right, so nobody would act differently.
- **Nothing**. All eight recipes, the booth checks, four wall drawings and the savings figures are there, and the ones I checked hold up. The one wrong note on the recipe tabs changes no number anyone keys in.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on all eight recipe tabs says the gun signals at both ends fall outside the can edges. Only the ON signals do; the OFF signals fall 25 to 38 mm inside. The positions to key in are correct. *(wording)*

The verdict: The eight recipes, limit checks, wall drawings and savings figures are correct, complete and ready to key in. The only fault is one inaccurate sentence about where the gun signals fall, repeated on each recipe tab, which changes no setting.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Eight correct, ready-to-key recipes, each checked against every booth limit, with wall drawings that clearly show start, direction, door and lap closure. | All eight recipes are ready to key in, backed by live checks and a tip choice tested against speed, open time and pattern limits. | All eight recipes are correct and ready to key in, with live checks against every booth limit and stroke drawings that match the numbers. |
| What holds it back | A note on every recipe tab wrongly says all end signals fall outside the can edges, though the positions to key in are right. | A note on every recipe tab wrongly says gun-off signals fall outside the can edges, though the positions to key are right. | A note on every recipe tab wrongly says the gun-off signals fall outside the can edges, and some explanatory text is small and dense. |
| Why this grade | Everything requested is there and correct. It catches traps many engineers would miss, such as index rounding error, paint drying time on a warmer shell and thin strips beside the door. The one slip changes nothing. | Everything asked for is there and correct: recipes, limit checks, wall drawings and savings. It also catches traps many engineers would miss, such as index rounding opening the last lap. The one wrong note changes no setting. | Everything requested is there and the numbers hold up. It handles traps many would miss: index rounding, open time on a warmer shell, door frame clearance and thin strips beside the door. The only slip is a harmless note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight recipes, the limit checks, savings figures and four wall drawings are there and agree with the source files. The two loosely worded notes change no number keyed in, no tip choice and no dollar figure.
- **Nothing** (counts). All eight recipes, the limit checks, the paint and dollar comparison and the four wall drawings are complete and correct. The two wrong side notes change no number keyed in and no decision.
- **Nothing**. All eight recipes, the limit checks, the paint and dollar totals and the four wall drawings are there, and the numbers to key in are right. The two faulty notes change no setting, choice or total.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note on every recipe tab, echoed in the message, says the gun signals at both ends fall outside the can edges. Only the switch-on points do; the switch-off points are about 25 to 40 mm inside. The numbers to key in are correct. *(wording)*
2. A note on the tip choice tab says the trials at 300 mm spray distance need more than 1.00 m/s on the upper S4 cans. One of the four, topcoat tip 615, peaks at 0.85 m/s. It is ruled out anyway, so the choice stands. *(fact or figure)*

The verdict: The eight recipes, wall drawings and savings figures are correct and ready to use, with tight spots such as the S3 topcoat timing clearly flagged. The only errors are two loosely worded notes, which change no setting, drawing or dollar figure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All eight recipes can be keyed in as they stand, with live checks against every booth limit and practical warnings about the tight spots. | All eight recipes can be keyed as they stand, with live checks against every booth limit and drawings whose numbers match the workbook. | All eight recipes are correct and ready to key in, with live booth checks and early warning of index drift and tight topcoat open time. |
| What holds it back | A note on every recipe tab wrongly says all end signals fall outside the cans, though the numbers to key are right. | A note on every recipe tab wrongly says the switch-off signals also fall outside the can edges, which could briefly puzzle the person keying. | A note repeated on every recipe tab wrongly says all end signals fall outside the can edges, which could briefly puzzle the person keying. |
| Why this grade | The settings are right, the wall drawings are clear and the savings are worked out honestly. It also catches traps many engineers would miss, such as index rounding, warm-shell open time and the thin strip around the door. | Everything asked for is there and the numbers to key in are right. It also catches traps many would miss: index rounding, tight topcoat timing, door clearance and thin strips beside the door. The slips are only in notes. | Everything requested is there, and the numbers to key in are right. It also catches traps many engineers would miss, such as rounding error in the turn angle and thin paint beside the door. The slips are harmless wording. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tip choice: I averaged the 350 mm trial runs and ran all 30 settings through the four sections. 721 at 180 bar (254.2 L) and 719 at 140 bar (182.9 L) are the lowest-paint settings that pass pattern, speed and open time. This agrees with the workbook.
- All 8 recipes: stroke count, index angle, stroke 1 angle, zone X, R and speed were recalculated from the can schedule. There were no differences.
- Trigger signals at the flanges and at the hand zone were recalculated with the 80 ms and 50 ms delays. They are correct and give at least 50 mm of overrun.
- Broken strokes on S1: 32 to 38 for midcoat and 31 to 38 for topcoat are correct. The blend strips of 39/54 mm and 139/154 mm are correct.
- Index rounding: the closing laps, the 47.7% overlap if rounded down, and the flange B overlaps are all correct.
- Door frame: the 520 mm half width scales correctly from drawing sheet 2, and the 171 mm clearance is correct.
- Open time: 40.6 min for S3 topcoat against 41 min at 22 °C, and the 6.4 s turnaround limit, are both correct.
- Hand comparison: T80 log totals, areas, 357 L and 244 L by hand, \$2,725 per tower, about \$125,300 per year, and 17.7 h against 5.2 h are all correct.
- The copied trial, log and can data match the inputs with no differences. A full recalculation of the workbook changed no values and showed no errors.
- Stroke drawings: there are 4 sheets at 11x17. Direction, orientation, angles, signal tables, scales, door block-out, start and lap closure were checked on the page images and match the recipes.

Inspector 2:

- Recomputed all 8 recipes from the can schedule, trials and PR-207 in Python: stroke counts (68/68/64/58), index angles, can speeds, R and rail X all match
- Recomputed the trigger and broken-stroke signals with the 80/50 ms delays and 50 mm overrun: all match, and strokes 32-38 (midcoat) and 31-38 (topcoat) are the right ones to break
- Ran every 350 mm tip and pressure setting through all four sections: 721 at 180 bar and 719 at 140 bar are the lowest-paint settings that meet pattern, speed and open time
- Spray times against open time at 20 and 22 °C: all pass; S3 topcoat 40.6 min and the 6.4 s turnaround limit confirmed
- Robot litres 254.3 + 182.9 = 437.2 L confirmed
- Hand litres from the T80 log with re-sprays, scaled by area: 357.1 + 244.0 = 601.1 L confirmed; \$2,725 per tower and \$125,343 per year confirmed
- About 70% of the saving from thinner film: 114.4 of 163.8 L, confirmed
- Door frame clearance 171 mm and the blend strip widths (39/54 and 139/154 mm) confirmed
- Compared the trial and T80 log copies in the workbook with the originals: no differences
- Recalculated the whole workbook in LibreOffice: no changed values and no errors
- Viewed all four drawing sheets: 11x17, one per section, with stroke numbers, direction, clock angles, scales, start, lap close, gun on/off and door block-out present and matching the recipes
- Checked the unrolled view: flange A left and clock angle increasing down the sheet is correct seen from outside

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tip settings, from the 350 mm trials averaged over two runs: midcoat EP-480 uses tip 721 at 180 bar (400 mm fan, 1.705 L/min, 81.9 % transfer). Topcoat PU-260 uses tip 719 at 140 bar (400 mm fan, 1.295 L/min, 78.7 %). They use the least paint of all settings that have an OK pattern, 0.50 to 1.00 m/s speed and fit the open time. Midcoat 521 at 180 bar and topcoat 513 and 615 at 140 bar use similar or less paint, but 521 is too fast and the others overrun the 45 min open time on every section.
   - The work **agrees**
2. Stroke count and index, both coats: S1 68 (5.294 deg), S2 68 (5.294 deg), S3 64 (5.625 deg), S4 58 (6.207 deg). Circumference at the widest OD divided by 200 mm, rounded up to an even number. Highest overlap is about 61 % at the S4 top, under the 65 % limit.
   - The work **agrees**
3. Speed per can = flow x volume solids x transfer / (target DFT x local index), with targets of 132 and 66 um, local index = pi x mean can OD / strokes. Midcoat: S1 0.71, S2 0.71 to 0.76, S3 0.72 to 0.79, S4 0.73 to 0.89 m/s. Topcoat: S1 0.78, S2 0.78 to 0.83, S3 0.79 to 0.87, S4 0.80 to 0.97 m/s. Speed rises toward flange B.
   - The work **agrees**
4. Coat time, first trigger-on to last trigger-off with 6.0 s per turnaround: midcoat S1 34.2, S2 42.9, S3 43.9, S4 41.1 min (limit 75). Topcoat S1 31.7, S2 39.8, S3 40.5, S4 38.1 min (limit 45 at 20 C). Tower total about 162 and 150 min.
   - The work **agrees**
5. S1 door: centerlines within 750 mm of arc from 0 deg are broken. Midcoat strokes 32 to 38 (7, stroke 1 at 180 deg). Topcoat strokes 31 to 38 (8, stroke 1 at 182.65 deg). Midcoat outward extra signals: off at rail X 1614.5, on at 4493 mm. Return: off at 4585.5, on at 1707 mm.
   - The work **agrees**
6. Trigger signals on rail X (flange A at 1000, edge 40 mm in, 50 mm overrun, 80 ms on and 50 ms off delay): S1 midcoat outward on 933, off 18174 or 18175; return on 18267, off 1025 or 1026. R = 3350 - OD/2: 1200 mm at OD 4300, 1900 mm at OD 2900. All travel stays within 0 to 31 500 mm, including S4 with braking distance.
   - The work **agrees**
7. Paint including 5.5 L hose fill and flush per coat per section: midcoat S1 51.6, S2 67.3, S3 69.5, S4 65.9, total 254 L. Topcoat S1 37.3, S2 48.4, S3 49.8, S4 47.4, total 183 L.
   - The work **agrees**
8. Hand paint from the T80 log, re-sprays counted: midcoat 2933 L and topcoat 2004 L over 10 towers of 943 m2, so 0.311 and 0.2125 L/m2. On the T97 area of about 1148 m2 that is 357 L and 244 L. Savings are about 103 L and 61 L, or about \$2,725 per tower and \$125,000 for 46 towers (at \$13.80 and \$21.40 per litre). Hand spray time scales to about 586 and 476 min.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
