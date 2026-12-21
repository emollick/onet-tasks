# Compute swimsuit pattern dimensions for new fabric

[All jobs](../../../README.md) › [Production](../../README.md) › [Fabric and Apparel Patternmakers](../README.md) › everyday assignment for O\*NET task 12206

> **O\*NET task:** Compute dimensions of patterns according to sizes, considering stretching of material.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out pattern dimensions and elastic lengths for a women's team swimsuit in nine sizes after a change to a less stretchy fabric that shrinks when pressed. |
|:---|:---|
| Employer (invented) | Harbor Lane Swim Co., Los Angeles, CA |
| To hand over | Excel workbook: pattern dimension sheet with calculations |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Harbor Lane Swim Co. – Work Order System**
>
> | | |
> |---|---|
> | **Work order** | WO-26-0718 |
> | **Opened** | Tuesday, July 14, 2026 |
> | **Requested by** | Regina Morales, Production Manager (rmorales@harborlaneswim.com) |
> | **Assigned to** | Willie Papadakis, Pattern Room |
> | **Required by** | Friday, July 17, 2026, 12:00 p.m. |
> | **Subject** | HL-310 women's racer-back suit: pattern dimension sheet, Rev C, for PB-210 |
>
> The mill has discontinued NS-190. Beginning with the fall club orders, HL-310 will be produced in PB-210, a polyester/PBT knit that is printed and heat-pressed in our plant. PB-210 stretches considerably less than NS-190, and it shrinks in the press. The dimensions on the Rev B sheet therefore cannot be used for this fabric.
>
> Please compute the pattern dimensions for PB-210 and issue Pattern Dimension Sheet PDS-310, Rev C, in accordance with PR-07. The sheet is to cover even sizes 24 through 40. Sizes 24 and 40 are new to this style. The points of measure, style data and held widths are unchanged from Rev B.
>
> Kevin Nguyen will enter the cut sizes into CAD on Friday afternoon. Betty Walker will inspect the first pieces against the finished sizes, and the trim room will cut elastic from the same sheet.
>
> **Deliver:** one Excel workbook (.xlsx), PDS-310 Rev C, ready to release, with the calculations included in the workbook. The sheet itself must print legibly on letter paper.
>
> The front lining sheet, PDS-310L, will be revised under a separate work order.
>
> **Attachments**
>
> - HL-310_pattern_dimension_sheet_RevB.pdf
> - HL-SC-W_body_size_chart_rev6.xlsx
> - ACTL_26-4471_fabric_test_report.pdf
> - press_shrinkage_log_2026.csv
> - PR-07_stretch_and_shrinkage_allowances.docx
>
> Regina Morales  
> Production Manager

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACTL\_26-4471\_fabric\_test\_report.pdf](inputs/ACTL_26-4471_fabric_test_report.pdf) · PDF, 4 KB
- [HL-310\_pattern\_dimension\_sheet\_RevB.pdf](inputs/HL-310_pattern_dimension_sheet_RevB.pdf) · PDF, 156 KB
- [HL-SC-W\_body\_size\_chart\_rev6.xlsx](inputs/HL-SC-W_body_size_chart_rev6.xlsx) · Excel workbook, 9 KB
- [PR-07\_stretch\_and\_shrinkage\_allowances.docx](inputs/PR-07_stretch_and_shrinkage_allowances.docx) · Word document, 37 KB
- [press\_shrinkage\_log\_2026.csv](inputs/press_shrinkage_log_2026.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HL-310\_pattern\_dimension\_sheet\_RevC.xlsx](output/HL-310_pattern_dimension_sheet_RevC.xlsx) · Excel workbook, 159 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Regina,
>
> PDS-310 Rev C for HL-310 in PB-210 is done, sizes 24 through 40. The **Issued** and **Released by** boxes are blank for you to complete. I entered W. Papadakis as preparer, from the work order.
>
> **Who uses which page**
>
> The first tab is the sheet and prints on three letter pages. The other tabs hold the inputs and calculations, set up so the next fabric change can be run from them.
>
> | Page | Contents | For |
> |---|---|---|
> | 1 | Cut sizes (before pressing) and the pull-on check | Kevin, for CAD |
> | 2 | Finished sizes (after pressing) and elastic cut lengths | Betty and the trim room |
> | 3 | Points-of-measure sketch, style data, working stretch | Reference |
>
> **Figures used**
>
> - **Available stretch:** crosswise 62%, lengthwise 48%, bias 57%. These are the lab's 10 lbf results.
> - **Press shrinkage:** length 2.4%, width 1.3%, edges 1.85%. These average the six PB-210 swatches pressed at the adopted setting of 390 °F for 50 seconds. I left out the trial settings and the cap knit.
> - **Check on the method:** the same calculation run with the NS-190 figures reproduces all 203 dimensions on Rev B.
>
> **What you should know before releasing**
>
> 1. **The waist is enlarged on sizes 24, 26, 28 and 30.** At the normal working stretch, the hip would not pass through the waist within the 90% limit. I opened the waist until it just passes, as PR-07 requires, and marked those sizes with an asterisk. The full waist grows by about 5/8, 1/2, 3/8 and 1/4 in respectively, so it will fit a little less snugly. All sizes pass at the neck.
> 2. **Those four waists have no room to run small.** Suits cut to the sheet and pressed at the average shrinkage pass at 89–90%. A size 24, 26 or 28 measuring exactly the rounded finished waist would need 90–91%. Please ask Betty not to accept a waist under the finished size on those four.
> 3. **The sheet holds only for 390 °F and 50 seconds.** At 400 °F for 60 seconds, the trial swatches shrank about 3% in length. All stretch and shrinkage data also come from one dye lot, 60318, so check the next lot before cutting.
> 4. **Hold PB-210 suits until the front lining sheet, PDS-310L, is revised.** The current lining was made to match the NS-190 front and will not match these dimensions, including the enlarged waists.
>
> The file is `output/HL-310_pattern_dimension_sheet_RevC.xlsx`. I checked the page layout in LibreOffice, not Excel, so please look at the print preview before printing copies.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every cut size, finished size and elastic length from the source files and all matched. The sheet prints clearly. The two known faults only matter when another fabric or more press tests are entered later.
- **Nothing** (the middle answer). Every cut size, finished size and elastic length for this fabric is right and prints clearly. The two confirmed faults only matter when someone reuses the workbook for another fabric; they change nothing on this sheet.
- **Nothing**. Every cut size, finished size and elastic length matched an independent recalculation from the source files, and the sheet prints clearly. The two confirmed faults only matter when someone reuses the workbook for a different fabric.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the Press log tab, extend the swatch count and both shrinkage averages over spare rows, fill those rows with the per-swatch formulas, and test with an added swatch.
- **10 minutes** (counts). On the Press log tab, extend the swatch count and both shrinkage averages over spare rows with the row formulas copied down, then test with an added swatch.
- **10 minutes**. On the press log, make room for new swatches, copy the row formulas down, stretch the count and both averages over those rows, then test with a dummy swatch.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook tells the next user to add new shrinkage swatches to the press log, but its averages stop at the last existing row. Added swatches are ignored without warning, or a new fabric gives errors. The ranges should cover added rows. *(does not work)*

Slips that would do no harm:

1. The fabric line heading each page has "polyester/PBT, printed and heat-pressed" typed into its formula. Changing the fabric on the inputs tab updates only the code, so the next fabric would be misdescribed. It should read the description and finish entered there. *(does not work)*

The verdict: Every cut size, finished size and elastic length is correct for the new fabric, and the sheet prints clearly with cut and finished sizes kept apart. The weakness is reuse: new shrinkage swatches added as instructed are not counted, and the fabric description does not update.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every cut, finished and elastic size follows the shop standard, and the method is proven by reproducing all 203 figures on the previous sheet. | Cut and finished sizes are correct for all nine sizes, on separate labelled pages, and the method is proven by reproducing every Rev B figure. | Every cut, finished and elastic figure for all nine sizes is correct, and the method is proven by reproducing all 203 Rev B figures. |
| What holds it back | Shrinkage averages stop at the last existing log row, so swatches added for the next fabric would be silently ignored or give errors. | The shrinkage averages stop at the last existing log row, so swatches added below for the next fabric are ignored or cause errors. | New swatches added below the press log are left out of the shrinkage average without warning, so the next fabric change could go wrong. |
| Why this grade | The sizes needed on Friday are right, with cutting and inspection figures on separate, clearly labelled pages and enlarged waists marked. The faults affect only reuse for a future fabric, not this release. | Everything needed on Friday is right: CAD sizes, inspection sizes, elastic lengths and the enlarged waists on four sizes. The formula flaws affect only the next fabric change, not this release. | I recomputed every dimension and all were right, including the enlarged waists on four sizes. Cut and finished sizes print on separate, clearly labelled pages. The flaws affect only the next fabric change, not this release. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every cut size, finished size and elastic length from the source files, and all match. The sheet prints clearly. The known faults affect future fabric changes or a hair's breadth at the waist, which the message already discloses.
- **Nothing** (the middle answer). I recalculated every cut size, finished size and elastic length, and all match the company's rules. The sheet prints clearly. The known faults affect only future fabric changes or a hair's breadth at inspection, not this release.
- **Nothing**. I recalculated every cut size, finished size and elastic length from the source files, and all matched. The sheet prints clearly and follows the house rules. The known faults affect only future fabrics or a tiny inspection margin.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Extend the swatch count and shrinkage averages over spare, formula-filled rows in the press log, add a check for uncounted swatches, and test with a dummy entry.
- **15 minutes** (counts). Extend the three shrinkage summary formulas and row calculations to cover added swatches, add a check for uncounted rows, then test with a dummy swatch and remove it.
- **15 minutes**. Extend the press log's swatch count and both shrinkage averages over spare rows with formulas filled down, add a check for missed swatches, and test with a dummy entry.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says to add new test swatches to the press log, but the shrinkage average stops at the last existing row. Swatches added below are ignored, so cut sizes stay on the old shrinkage while every check still reads OK. *(does not work)*

Slips that would do no harm:

1. The message tells the inspector to accept the four enlarged waists down to the printed finished size. On sizes 24, 26 and 28 that size already needs 90.2–91.2% of the stretch, just over the 90% limit. The floor should be up to 1/10 inch higher. *(reasoning or advice)*
2. The fibre and finish in the sheet's heading are typed in, not read from the inputs page. After a fabric change the sheet would show the new fabric code with the old polyester/PBT description. The current PB-210 heading is correct. *(does not work)*

The verdict: The cut sizes, finished sizes and elastic lengths checked are all correct for the new fabric, and the sheet prints clearly. The weak spot is reuse: newly added shrinkage tests are silently ignored, so fix that before the next lot or fabric.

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
| What it does best | Every cut, finished and elastic dimension for all nine sizes is correct, with cut and finished sizes on separate, clearly labeled pages. | Every cut size, finished size and elastic length for all nine sizes matches an independent recalculation, with the four tight waists correctly enlarged and marked. | Every cut, finished and elastic size I checked follows the company procedure, and the four too-tight waists are caught, enlarged and clearly marked. |
| What holds it back | Swatches added below the press log are silently left out of the shrinkage average, so reusing the workbook could give outdated cut sizes. | Press swatches added below the existing log rows are silently ignored, so the next fabric change could be cut on old shrinkage figures. | Press swatches added below the existing log rows are silently ignored, so the next fabric change could carry the old shrinkage. |
| Why this grade | My independent recalculation matched every dimension. It enlarges and marks the four tight waists, proves the method against the old sheet, and warns about the lining. The faults affect future reuse and a hairline inspection limit, not this release. | All dimensions needed for Friday are right, clearly split by user, and the method reproduces the previous sheet exactly. The shrinkage-log fault affects later reuse, not this release, and the waist tolerance slip is tiny. | The sheet can be released for this fabric now: right lab and shrinkage figures, correct sizes, clear separate pages for each user, and useful warnings. The flaws affect later reuse and a small inspection tolerance. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 495 dimensions (cut, finished and elastic, 9 sizes) independently from PR-07, the size chart, the lab report and the press log: 0 differences.
- Ran the same method on the NS-190 figures against Rev B: all 203 printed figures reproduced, as the message claims.
- Available stretch uses the 10 lbf third-cycle means, 62/48/57%, not the 5 lbf figures: correct.
- Shrinkage from the six PB-210 swatches at 390 °F and 50 s is 2.4% length, 1.3% width, 1.85% edges: correct.
- Pull-on check: waist fails at 98/96/94/92% on sizes 24-30 and is enlarged to the 90% limit. Sizes 32-40 pass, and the neck passes on all sizes: correct.
- Waist growth of about 5/8, 1/2, 3/8 and 1/4 in, and the 89-90% and 90-91% figures in the message, confirmed (0.639, 0.502, 0.364, 0.227 in; 91.2, 90.7, 90.2%).
- Formula trace: the size columns are consistent, with no error values and no hard-coded results. Asterisks are driven by the pull-on result.
- Page images: cut, finished and reference pages are legible on letter paper. The sketch and style data match Rev B.
- Re-use test: added a same-fabric swatch below the press log and recalculated. It was ignored.
- Re-use test: changed the fabric block to a nylon/spandex, solid-dyed fabric and recalculated. The sheet heading still said polyester/PBT, printed and heat-pressed.

Inspector 2:

- Recalculated every cut size, finished size and elastic length independently from the size chart Rev 6, the lab report, the press log and PR-07: all 495 printed figures (sizes 24-40) match, no differences
- Available stretch: 62% crosswise, 48% lengthwise and 57% bias are the 10 lbf third-cycle means, not the 5 lbf figures: correct
- Shrinkage: six PB-210 swatches at 390 °F / 50 s average 2.4% length and 1.3% width, edges 1.85%; trial settings and CK-140 correctly left out
- Pull-on check: waists 24-30 need 98/96/94/92% and are enlarged, 32-40 pass, all necks pass: correct; added waist of 0.64/0.50/0.36/0.23 in agrees with the message
- Ran the same method on NS-190: it reproduces the Rev B figures, so the 203-figure claim holds
- Compared the Inputs, Press log and Body sizes tabs with the source files: no transcription errors found
- Rendered the workbook: the sheet prints on three letter pages, legible, with asterisks on the enlarged waists and a sketch matching Rev B
- Added a new PB-210 swatch at 390 °F / 50 s below the Press log and recalculated: it was ignored
- Changed the fabric block on Inputs and recalculated: the header kept the old fabric description
- Checked the pull-on share at the rounded finished waists: sizes 24, 26 and 28 come out above 90%

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fabric figures: available stretch at 10 lbf, third cycle, is crosswise 62.0%, lengthwise 48.0%, bias 57.0% (lab report section 1). Press shrinkage at 390 F / 50 s, mean of six PB-210 swatches, is 2.4% lengthwise, 1.3% crosswise, 1.85% on bias edges.
   - The work **agrees**
2. Working stretch = share x available: bust 18.6%, waist 13.64%, top of leg 16.12%, lengths 9.6%, leg edge 14.25%, armhole 10.26%, neck 8.55%. Finished = body / (1 + working stretch) x front or back share; cut = finished / (1 - shrinkage).
   - The work **agrees**
3. Pull-on check at waist: limit is 90% x 62% = 55.8%. At the normal waist, extension to the hip is 60.9% (24), 59.6% (26), 58.4% (28), 57.3% (30), so these four fail and the finished waist becomes hip / 1.558 = 20.22, 21.18, 22.14, 23.11 in. Sizes 32 to 40 pass at 55.0, 54.2, 51.5, 49.2, 47.2%. Neck limit is 51.3%; all sizes pass (20.5% to 36.6%).
   - The work **agrees**
4. 1/2 waist: F5 finished 24: 5 1/8; 26: 5 3/8; 28: 5 5/8; 30: 5 7/8; 32: 6 3/16; 34: 6 7/16; 36: 6 7/8; 38: 7 3/8; 40: 7 13/16. F5 cut 24: 5 1/4; 26: 5 1/2; 28: 5 3/4; 30: 6; 32: 6 1/4; 34: 6 9/16; 36: 7; 38: 7 7/16; 40: 7 7/8. B5 finished 24: 4 15/16; 26: 5 3/16; 28: 5 7/16; 30: 5 11/16; 32: 5 15/16; 34: 6 3/16; 36: 6 5/8; 38: 7 1/16; 40: 7 1/2. B5 cut 24: 5; 26: 5 1/4; 28: 5 1/2; 30: 5 3/4; 32: 6; 34: 6 1/4; 36: 6 11/16; 38: 7 1/8; 40: 7 9/16.
   - The work **agrees**
5. 1/2 bust: F4 finished 24: 6 1/2; 26: 6 13/16; 28: 7 3/16; 30: 7 1/2; 32: 7 7/8; 34: 8 3/16; 36: 8 5/8; 38: 9 1/8; 40: 9 9/16. F4 cut 24: 6 9/16; 26: 6 15/16; 28: 7 1/4; 30: 7 5/8; 32: 7 15/16; 34: 8 5/16; 36: 8 3/4; 38: 9 1/4; 40: 9 11/16. B4 cut 24: 5 5/8; 26: 5 7/8; 28: 6 3/16; 30: 6 1/2; 32: 6 3/4; 34: 7 1/16; 36: 7 7/16; 38: 7 7/8; 40: 8 1/4.
   - The work **agrees**
6. Lengths, shoulder to crotch seam: F1 finished 24: 23 3/16; 26: 24; 28: 24 7/8; 30: 25 3/4; 32: 26 9/16; 34: 27 7/16; 36: 28 1/16; 38: 28 3/4; 40: 29 3/8. F1 cut 24: 23 3/4; 26: 24 5/8; 28: 25 1/2; 30: 26 3/8; 32: 27 1/4; 34: 28 1/8; 36: 28 3/4; 38: 29 7/16; 40: 30 1/8. B1 cut 24: 26 3/4; 26: 27 3/4; 28: 28 3/4; 30: 29 3/4; 32: 30 3/4; 34: 31 11/16; 36: 32 7/16; 38: 33 3/16; 40: 33 15/16.
   - The work **agrees**
7. Leg edge: F13 cut 24: 9 5/8; 26: 10; 28: 10 3/8; 30: 10 13/16; 32: 11 3/16; 34: 11 9/16; 36: 11 15/16; 38: 12 3/8; 40: 12 3/4. B13 cut 24: 12 1/4; 26: 12 3/4; 28: 13 1/4; 30: 13 3/4; 32: 14 1/4; 34: 14 3/4; 36: 15 1/4; 38: 15 3/4; 40: 16 1/4. Held widths take shrinkage only: strap 1 1/2 in finished and cut (1.520 rounds to 1 1/2).
   - The work **agrees**
8. Elastic, from finished edges plus 1/2 in lap: leg 24: 20 1/2; 26: 21 3/8; 28: 22 1/8; 30: 23; 32: 23 3/4; 34: 24 5/8; 36: 25 3/8; 38: 26 1/4; 40: 27. Armhole 24: 16 3/8; 26: 16 7/8; 28: 17 1/2; 30: 18; 32: 18 1/2; 34: 19; 36: 19 5/8; 38: 20 3/8; 40: 21. Neck 24: 24 1/2; 26: 25 1/4; 28: 26; 30: 26 3/4; 32: 27 1/2; 34: 28 1/4; 36: 29 1/8; 38: 30; 40: 30 3/4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
