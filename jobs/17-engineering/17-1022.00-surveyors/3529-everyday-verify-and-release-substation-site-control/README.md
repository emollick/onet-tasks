# Verify and release substation site control

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveyors](../README.md) › everyday assignment for O\*NET task 3529

> **O\*NET task:** Verify the accuracy of survey data, including measurements and calculations conducted at survey sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a contractor's traverse and level notes against the raw field data, find the errors, and release corrected control coordinates for foundation layout. |
|:---|:---|
| Employer (invented) | Palmera Electric Delivery Company, McAllen, TX |
| To hand over | Excel Control Verification Record and CSV control point file |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tiffany Rivera, Project Manager, Llano Grande Constructors  
> **To:** Rachel Drummond, Survey and Right of Way, rdrummond@palmeradelivery.com  
> **Cc:** Dwight Schmidt, dschmidt@palmeradelivery.com  
> **Date:** Tuesday, June 16, 2026, 11:52 AM  
> **Subject:** North Ware 138 kV sub: need our site control checked and released before the drill rig shows up Friday
>
> Rachel,
>
> Typing this between meetings, sorry. The rig for the dead-end and bus piers mobilizes Friday morning and your spec says we can't drill off our control until your group has checked it and released it. So I need that from you.
>
> Here's the problem. Josh Mitchell ran the traverse Thursday and the levels Friday, and neither one closes on paper. His traverse sheet is 35 seconds out on the angles and about 1 in 15,000 on distance. The level book comes back to BM-1 0.13 high. He swears the field work is good and thinks your BM-2 is a tenth off. He's been through it twice and can't find it, and I've got him on another job now.
>
> Please go through his raw data and his math and tell us what's really wrong. What I need back, by end of day Wednesday:
>
> 1. The Control Verification Record your spec calls for (Excel), covering all six points, 301 to 306.
> 2. The release file (CSV, P,N,E,Z,D) that my layout crew can load straight into the data collector.
>
> If something can't be released, put in the record exactly what the crew has to go reshoot, so I can send them out Thursday. And please give me a straight answer on BM-2, because Josh wants to quit using it.
>
> Attached:
>
> - PEDC_Control_Data_Sheet_CD-1.pdf (yours)
> - Spec_01_71_23_Construction_Control.pdf (yours)
> - NW138_traverse_061126.rw5 (raw file off the collector)
> - NW138_level_book_061226.pdf
> - NW138_traverse_calcs_JM.xlsx
> - NW138_control_submitted.csv (the values we've been planning to use)
>
> Thanks, gotta run.
>
> Tiffany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NW138\_control\_submitted.csv](inputs/NW138_control_submitted.csv) · CSV table, 1 KB
- [NW138\_level\_book\_061226.pdf](inputs/NW138_level_book_061226.pdf) · PDF, 38 KB
- [NW138\_traverse\_061126.rw5](inputs/NW138_traverse_061126.rw5) · RW5 file, 6 KB
- [NW138\_traverse\_calcs\_JM.xlsx](inputs/NW138_traverse_calcs_JM.xlsx) · Excel workbook, 12 KB
- [PEDC\_Control\_Data\_Sheet\_CD-1.pdf](inputs/PEDC_Control_Data_Sheet_CD-1.pdf) · PDF, 4 KB
- [Spec\_01\_71\_23\_Construction\_Control.pdf](inputs/Spec_01_71_23_Construction_Control.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NW138\_control\_released.csv](output/NW138_control_released.csv) · CSV table, 1 KB
- [NW138\_Control\_Verification\_Record.xlsx](output/NW138_Control_Verification_Record.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tiffany,
>
> **Points 301 to 305 can be released at our values. 306 cannot, and your crew needs to reshoot it Thursday.** Josh is right that his field work is good, but he's wrong about BM-2. Both misclosures come from four mistakes in the office math and the level book.
>
> **BM-2 is good. Keep using it at 104.215.** The level book was already a tenth high before the crew got there. With that fixed, Josh's own rod readings hit BM-2 within 0.006 ft, against a limit of 0.017.
>
> **What went wrong**
>
> | Where | Written | Should be |
> |---|---|---|
> | Angles tab, station 303 | Averaged in set 2, which the crew had marked no good after the tripod was kicked | Sets 1 and 3 only |
> | Traverse tab, 302 to 303 | 352.244 | 352.424 (digits swapped) |
> | Level book p. 32, HI at 301 | 108.015 | 107.915 |
> | Level book p. 32, elevation at 305 | 102.608 | 102.578 |
>
> **How it closes now**
>
> | | Josh's sheets | Corrected | Limit |
> |---|---|---|---|
> | Angles | 35" | 5" | 26" |
> | Distance | 1 in 15,140 | 1 in 60,394 | 1 in 20,000 |
> | Level loop back to BM-1 | 0.132 ft | 0.002 ft | – |
>
> Both level sections, BM-1 to BM-2 and BM-2 to BM-1, also pass.
>
> **Before anyone drills**
> - **Signature:** the checked-by and released-by lines on the record are blank for Rachel Drummond. The release isn't in effect until she signs.
> - **Old file:** delete `NW138_control_submitted.csv` from every collector. It uses the same point numbers, and it is off by up to 0.10 ft horizontally and 0.13 ft in elevation.
> - **Existing stakes:** recheck anything already staked from the old values.
> - **306:** don't lay out anything from it. It is left out of the release file.
>
> **Thursday's reshoot, 306 only**
> - 306 was a single side shot and one rod reading, which the spec doesn't accept as control.
> - Move the rebar first, then occupy P-1, 306 and P-2, with two full sets at each and distances from both ends.
> - Run levels from BM-1 to BM-2, turning through 306.
> - I couldn't confirm from the notes that P-1 and P-2 can both see 306, so the "306 reshoot" sheet includes a backup route. It also has the limits and approximate readings to check against.
> - Send us the raw file, book pages and computations. 306 stays out of use until we release it.
>
> Files are in output/:
> - NW138_Control_Verification_Record.xlsx
> - NW138_control_released.csv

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

- **Nothing**. I recomputed the survey from the raw data: released positions and heights match, all four arithmetic errors are found, and BM-2 and point 306 are answered correctly. The slightly wrong side-table figure changes no decision.
- **Nothing** (counts). I recomputed the released positions and heights from the raw field data and they hold. The four real mistakes are found, the benchmark question is answered and the reshoot is clear. The one wrong side-table figure changes nothing.
- **Nothing**. It finds all four calculation mistakes, shows BM-2 is good, releases five points with correct values and tells the crew how to re-measure 306. The one slip, in an explanatory side table, changes nothing anyone will do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the side table showing each traverse error fixed alone, the "distance corrected only" row gives 0.042 ft and 1 in 50,550. It should be 0.043 ft and about 1 in 49,950. The figures were typed in; the pass result and released values are unaffected. *(fact or figure)*

The verdict: The record finds all four calculation errors, shows BM-2 is good, releases five correct points and holds back 306 with clear reshoot instructions. The only fault is a slightly wrong typed figure in a side table, which affects nothing released.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds all four bookkeeping errors, proves each from independent measurements, and releases correct coordinates with a plain answer that BM-2 is good. | It finds all four arithmetic errors behind the bad closures, proves each from the raw notes, and releases correct values for 301 to 305. | It finds all four arithmetic errors, locates each one exactly, and proves them with an independent height check from the traverse data. |
| What holds it back | One typed-in side-table row is slightly off, and there is no short cover note to the project manager. | The record is dense with small print and long notes, and one side table carries a trivially wrong typed closure figure. | The printed pages are dense with small type, and one side table has slightly wrong typed-in figures that affect nothing. |
| Why this grade | It explains exactly why the survey would not close, corrects it under the spec, holds back the one unproven point with clear reshoot instructions, and supplies a load-ready file. The only slip found is harmless. | It explains exactly why the survey did not close, clears the disputed bench mark, withholds the one unproven point with clear reshoot instructions, and supplies a correct load-ready file. The only slip found is harmless. | The release file holds correct values for five points and properly leaves out 306. The record explains every error, clears BM-2 plainly, and gives the crew a ready reshoot order. Most surveyors would supply less checking and guidance. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw field data gives the same released positions and heights. The four real mistakes, the good benchmark and the point needing a reshoot are all correctly identified. One slightly wrong illustrative figure affects nothing.
- **Nothing** (counts). Recalculating from the raw field data gives the same released positions and heights. All four mistakes are correctly found, and the BM-2 and reshoot answers are clear. The one wrong side figure affects nothing. Rachel's signature is the normal sign-off.
- **Nothing**. I recalculated the released positions and heights from the raw field data and they match. All four mistakes are found, BM-2 is settled and the reshoot is clear. The one wrong figure is a side illustration that changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the errors sheet, the row showing only the 302 to 303 distance corrected gives a 0.042 ft misclosure, 1 in 50,550. It should be 0.043 ft, about 1 in 49,950. The figures were typed in; no conclusion or released value changes. *(fact or figure)*

The verdict: The work finds all four errors behind the misclosures, clears BM-2, releases correct values for 301 to 305, and holds back 306 with a usable reshoot order. The only fault is a slightly wrong figure in a side table, which affects nothing released.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds all four office and level-book mistakes, proves each from the raw data, and releases correct values for 301 to 305. | Finds all four office and level-book errors, recomputes everything from raw field data, and confirms the level fixes independently from the traverse zenith angles. | It finds all four office and level-book errors, proves each from the raw data, and releases correctly adjusted values for 301 to 305. |
| What holds it back | Some supporting sheets are dense and print small, and one typed-in comparison figure is off by a thousandth of a foot. | The table of what-if closures was typed in by hand, and one row is off by a thousandth of a foot. | One typed-in figure in a side comparison is slightly off, and the record sheets are dense with small text. |
| Why this grade | Every error is traced to its exact cell or line, the released coordinates are right, and the unsafe point is withheld. BM-2 gets a straight answer, and the crew gets a ready work order. Few would deliver this much. | It correctly releases five points, withholds the sixth with a clear reshoot order, settles the benchmark dispute and traces each error to its line. The load file is ready to use, and the one slip is harmless. | It finds every real error, clears BM-2 with evidence, holds back the one unproven point with clear reshoot orders, and supplies a load-ready file. The only slip changes no result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the traverse from the .rw5 file: angular misclosure -5", linear 0.035 ft, 1 in about 60,400. N and E for 301 to 305 match the record and the CSV to 0.001 ft.
- Recomputed both level sections from the rod readings: +0.006 ft over 1242 ft and -0.004 ft over 1351 ft. Limits are 0.017 and 0.018 ft. All adjusted elevations match.
- Checked the four listed errors (set 2 at 303, 352.244 for 352.424, HI 108.015, elevation 102.608) against the inputs. All are real and correctly located, and they explain both misclosures.
- Compared all 61 raw observation rows (angles, zeniths, slope distances, HI, HR) with the collector file. No differences.
- Checked submitted-minus-Owner differences, the release tolerances and the status of each point against spec 3.2.4B. All correct.
- Checked the 306 reshoot sheet: angles 39°42', 37°52' and 102°26', distances 670.7 and 438.7 ft, and the angle, linear and level limits. All correct and consistent with the spec.
- Checked the CSV: P,N,E,Z,D header, surface coordinates to 0.001 ft, and 306 left out as the spec requires.
- Re-ran the 'each one corrected alone' table. The as-submitted, angle-only and both-corrected rows hold. The distance-only row is slightly off.
- Looked at page images 1 to 7. They are readable and nothing important is cut off.

Inspector 2:

- Reduced every rw5 set independently. The means match the Angles sheet. Set 2 at 303 is 120" off and correctly rejected. Misclosure is -5" against a 26.5" limit.
- Reduced all slope distances. Forward and back agree within 0.0014 ft. The 352.244 for 352.424 transposition is confirmed in Traverse!F7.
- Reran the balance and compass rule with my own code. Linear misclosure is 0.0353 ft, 1 in 60,394. Coordinates for 301 to 305 match the record and the CSV to 0.001 ft.
- Recomputed the level book line by line. The only arithmetic failures are the HI at 301 (+0.100) and the elevation at 305 (+0.030).
- Closed the level sections separately: +0.006 ft over 1,242 ft and -0.004 ft over 1,351 ft, limits 0.017 and 0.018. Adjusted elevations match the record and the CSV.
- Checked the BM-2 answer. The corrected book reaches 104.221 against 104.215 published, so holding BM-2 is right.
- Applied the 3.2.4B release tolerances. All five points fail N/E or Z, including 301 by 0.026 ft in N, so releasing at Owner value is right.
- Checked 306. It is a side shot and an intermediate foresight only, so withholding it is right. The comparison position and elevation recompute correctly.
- Checked the 306 reshoot sheet. Expected angles (39°42', 37°52', 102°26'), distances (670.7 and 438.7 ft) and the angle, linear and level limits are all correct.
- Reran the one-error-at-a-time closure table: 1 in 10,550 and about 1 in 50,000, consistent with the record.
- Checked the release CSV. The header is P,N,E,Z,D, values are to 0.001 ft in surface coordinates, 306 is left out, and descriptions match the submitted file.
- Checked cited cells, collector file line numbers, spec clauses and control values against inputs. All agree.
- Viewed the main record pages. They are readable, with no overlaps or cut-off content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Traverse angle error: at station 303 the calc sheet averages in set 2 (168-53-55.0), which the raw file notes as no good (tripod kicked) and which is about 2 minutes off sets 1 and 3 (168-51-56.0, 168-51-54.0). Using sets 1 and 3 the mean is 168-51-55.0 and the angular misclosure drops from +35 sec to -5 sec, within the limit of 10\*sqrt(7) = 26 sec.
   - The work **agrees**
2. Traverse distance error: leg 302-303 is entered on the Traverse tab as 352.244; the raw shots and the sheet's own Distances tab give 352.424 (transposed digits, 0.180 ft short). With both errors fixed, linear misclosure is about 0.035 ft in 2,132.03 ft, about 1:60,000, against a 1:20,000 limit (submitted sheet: 0.141 ft, 1:15,140).
   - The work **agrees**
3. Level book errors, two: HI at 301 is 102.618 + 5.297 = 107.915, booked 108.015 (0.100 high, carried through everything after); elevation of 305 is booked 0.030 high (107.905 - 5.327 = 102.578, booked 102.608). Together 0.130 of the 0.132 ft bust; page check sum BS 71.056 - sum FS 71.054 = +0.002.
   - The work **agrees**
4. BM-2 is good: the corrected run from BM-1 gives 104.221 against published 104.215, +0.006 ft over 1,242 ft (limit 0.017). Section BM-2 to BM-1 closes -0.004 ft over 1,351 ft (limit 0.018). Keep using BM-2; the tenth is the HI slip at 301.
   - The work **agrees**
5. Adjusted values to release (surface N, E, elev; about +/-0.002 ft for rounding): 301 = 16649458.402, 1063703.809, 102.616; 302 = 16649494.507, 1064040.555, 103.361; 303 = 16649845.975, 1064066.543, 103.882; 304 = 16650182.654, 1064025.767, 103.118; 305 = 16650208.408, 1063677.913, 102.474. Equal angle balance, compass rule, levels adjusted by section in proportion to distance.
   - The work **agrees**
6. Submitted minus Owner (N, E, Z): 301 +0.026, +0.003, +0.002; 302 +0.06, +0.01, +0.103; 303 -0.09, -0.03, +0.105; 304 -0.07, 0.00, +0.105; 305 -0.03, 0.00, +0.134. Every point exceeds 0.02 ft in N, so all five are released at Owner values, none as submitted, and no re-observation is needed for them.
   - The work **agrees**
7. 306 is not released and is left out of the CSV: it was located by one side shot from 304 and an intermediate foresight, which spec 3.2.2.A and 3.2.3.A do not accept. Unverified check values are about 16650010.467, 1063796.182, 104.903. Crew must clear the rebar, occupy 306 in a traverse between Owner monuments (two D/R sets, legs measured both ways; tying to released points such as 304 and 305 would need Owner's agreement) and turn through it in a level circuit between BM-1 and BM-2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
