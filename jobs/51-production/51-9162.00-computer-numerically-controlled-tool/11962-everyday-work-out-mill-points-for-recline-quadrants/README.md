# Work out mill points for recline quadrants

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › everyday assignment for O\*NET task 11962

> **O\*NET task:** Determine reference points, machine cutting paths, or hole locations, and compute angular and linear dimensions, radii, and curvatures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate every hole, engraving and cutter-path coordinate for left and right hand backrest brackets on a two-part fixture, and plot the points for the machinist. |
|:---|:---|
| Employer (invented) | Marshall Canyon Cycle Works, Missoula, MT |
| To hand over | Excel point sheet and two-page PDF point plot |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TICKET 1183: Point sheet for MC-2417 rev C, both hands**
>
> **Opened:** Tue 09/15/26, Helen Medina (helen@marshallcanyoncycles.com)  
> **Assigned:** Programming  
> **Work order:** 26-0914  
> **Due:** Thu 09/17/26, noon
>
> Ruth released rev C of the recline quadrant and the new 2-up fixture plate is finished. Hassan has Mill 2 on Friday morning and keys the job at the control, so he needs the point sheet before then.
>
> Please work out all the points for the left and right hand parts as they sit on FX-118:
>
> - every hole
> - the graduation marks
> - slot, window and outside profile, finish and rough passes, with the lead-ons and lead-offs
> - check dims for the first article
>
> Use the blank form. Hassan's rules for Mill 2 are attached and they apply to this job. Cutter sizes are on the traveler. The idler arm sheet from April is there so you can see how he likes it filled in. Don't start from the rev B quadrant points, too much moved.
>
> Send back:
>
> 1. `PS-2417_revC.xlsx`, the filled-in point sheet, both hands in the one file.
> 2. `PS-2417_revC_plot.pdf`, a point plot made from the sheet numbers, one page per hand, with the contours drawn and the point numbers on them. Hassan holds it up against the tool path on the screen before he cuts.
>
> Put both on this ticket. Leave "Checked by" blank, Hassan signs that.
>
> **Attached**
>
> - MC-2417_revC_quadrant_print.pdf
> - FX-118_revA_fixture_plate.pdf
> - WO_26-0914_traveler.pdf
> - Mill2_point_sheet_rules.docx
> - PS_form_blank.xlsx
> - PS-2306_revB_idler_arm.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FX-118\_revA\_fixture\_plate.pdf](inputs/FX-118_revA_fixture_plate.pdf) · PDF, 43 KB
- [MC-2417\_revC\_quadrant\_print.pdf](inputs/MC-2417_revC_quadrant_print.pdf) · PDF, 66 KB
- [Mill2\_point\_sheet\_rules.docx](inputs/Mill2_point_sheet_rules.docx) · Word document, 37 KB
- [PS-2306\_revB\_idler\_arm.xlsx](inputs/PS-2306_revB_idler_arm.xlsx) · Excel workbook, 11 KB
- [PS\_form\_blank.xlsx](inputs/PS_form_blank.xlsx) · Excel workbook, 13 KB
- [WO\_26-0914\_traveler.pdf](inputs/WO_26-0914_traveler.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS-2417\_revC.xlsx](output/PS-2417_revC.xlsx) · Excel workbook, 20 KB
- [PS-2417\_revC\_plot.pdf](output/PS-2417_revC_plot.pdf) · PDF, 249 KB

PS-2417\_revC\_plot.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PS-2417_revC_plot.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PS-2417_revC_plot.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The point sheet and plot for ticket 1183 are done, both hands, worked fresh from the rev C print and FX-118. The outlines I calculated match the part drawn on the print and the dashed outlines on the fixture drawing. Nothing has been run on the control.
>
> **How the parts sit (from Z1)**
>
> | Hand | Bore A | B1 | Turned from print |
> |---|---|---|---|
> | -1 LH | X3.0000 Y5.8750 | X5.4000 Y2.6750 | 6.8699° CCW |
> | -2 RH | X10.2500 Y7.3750 | X13.4500 Y9.7750 | flipped left for right, then 156.8699° CCW |
>
> **For Hassan**
> - **Order:** contours run slot, window, outside, per the traveler. FINISH is listed ahead of ROUGH, the way the April sheet has it. Cut ROUGH first.
> - **Window slug:** the window rough pass cuts the center slug loose. Get it out before the finish pass, because the leads run right beside it.
> - **Slot:** one 5/16 pass down the centerline leaves .047 a side, not .015. That follows your slot rule, but the finish cut is heavier.
> - **Bore A:** the print lets the .750 go down to .745, but the locator is .7495. I put ".7500 min" on those rows.
> - **Outside leads:** both hands come on and go off mid-way along the long straight edge between A and B1. The closest the cutter gets to anything is .235, at clamp C1 on the left hand rim. The right hand part stays at least .77 off the left.
> - **Graduations:** the points are the print radii at cutter center, so the .015 flat runs each mark about .007 longer at each end.
>
> **For Helen**
> - **Left blank:** "Checked by" is blank as you asked. "Prepared by" and "Date" are also blank, because the ticket doesn't say whose name goes there.
> - **Form changes:** I added rows to the form where the job needed them, widened one column, and set the page breaks so no contour splits across two pages.
> - **Printing the plot:** print it on 11 x 17 at 100% and the main view is full size. The window points and the outside leads are crowded, so each page has enlarged details for those.
>
> Files are in output/:
> - PS-2417_revC.xlsx
> - PS-2417_revC_plot.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both parts' points, cutting paths and check measurements are there, follow the machinist's rules, and the ones I checked matched the drawings. The blank name and date lines don't affect what he types in or cuts.
- **Nothing** (counts). I recalculated the holes, marks, cutting paths and check dimensions against the drawings, and they agree for both hands. Shop rules are followed and the plots match. The blank name and date lines change nothing at the machine.
- **Nothing**. The hole positions I recalculated match the drawing, and the cutting paths join up for both hands. The sheet follows the operator's rules. The blank preparer name and date change nothing at the machine.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" and "Date" lines on the Setup sheet are blank, and nothing says they still need filling in. Only "Checked by" was to be left empty. No cutting number is affected. *(missing)*

The verdict: The point sheet and plot are sound: holes, graduation marks, contours, cutter paths and check dimensions match the drawings and the operator's rules for both hands. The only fault is that the preparer's name and the date were left blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every hole, arc and lead point for both hands is worked out correctly from the right zero and follows the machinist's cutting rules. | Every contour on both hands closes, stays tangent and follows Hassan's climb-cut, lead-on and roughing rules, with correct true points for the mirrored right-hand part. | Every hole, mark and contour point for both hands is correct from the right zero, in the operator's own format and cutting direction. |
| What holds it back | The "Prepared by" and "Date" lines are blank, with nothing to say they still need filling in. | The "Prepared by" and "Date" lines are left blank without any note that they still need filling in. | "Prepared by" and "Date" on the Setup sheet are blank, with no note that they still need filling in. |
| Why this grade | The machinist could key these numbers on Friday without correction. Both hands are right, the plot matches the sheet, and the remarks warn about the loose window slug and slot stock. Only two header lines are blank. | The operator can key this straight in: about 180 coordinates checked out, shop rules were followed, and the plots are readable with enlarged details. Most programmers would slip somewhere in this much hand-keyed geometry. Only two header blanks remain. | Hassan could key this in on Friday without a correction. Hundreds of hand-entered numbers are right for both parts, his rules are followed, and the plots are easy to check against. Only two header lines were left blank. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the holes, marks and cutting paths for both parts. They match the drawing, the fixture and the machinist's rules, and the plots agree. Only the preparer's name and date are blank, which stops nobody.
- **Nothing** (counts). The hole positions, engraving marks and cutting paths I recalculated agree with the drawings for both hands. The sheet follows the operator's rules, the plot matches it, and the few judgement calls are clearly flagged.
- **Nothing**. I checked the holes, marks, cutting paths and inspection sizes against the drawings. They agree, and the operator's rules are followed for both hands. The plot matches the sheet, and the blank name and date lines change nothing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The point sheet and plot are ready to use: hole, engraving and contour points for both hands match the drawings and follow the machinist's rules, with safe clearances. No errors found; only the preparer's name and date remain to be filled in.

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
| What it does best | Every hole, mark and contour point for both hands is correct from the Z1 zero and follows Hassan's rules on leads, direction and numbering. | Every point checked for both hands is right from the correct zero, and the operator's own cutting and numbering rules are followed throughout. | Every hole, mark and cutter move for both hands is correct from the right zero and follows Hassan's rules. |
| What holds it back | Finish rows come before rough rows, so the operator must remember to cut them in reverse, and "Prepared by" and "Date" are blank. | Finish rows come before rough rows, so the operator must read a remark to cut in the right order. | "Prepared by" and "Date" are left blank, and the window and lead points are crowded on the main plot view. |
| Why this grade | Hundreds of hand-keyed coordinates, including a flipped and turned second part, hold together with no error that matters. The plot is readable at the machine, and the notes warn of real hazards such as the loose window slug. | The operator could key this in on Friday without rework. Positions, arcs and the mirrored part check out, the plots are readable, and it warns about the loose slug, the heavier slot cut and the locator fit. | The operator can key these numbers as they stand. The mirrored part is worked out correctly, the plot matches the sheet, and the notes warn of real shop hazards such as the loose window slug. Most programmers would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Holes: worked out all 28 from the print and the FX-118 locators, with -2 mirrored then turned 156.8699 deg. Every X and Y agrees within .00005.
- Graduations: worked out all 18 marks, long at D1, D5 and D9 and short elsewhere. All agree to 4 places.
- Finish contours: solved every tangent point and arc center for slot, window and outside on both hands. All agree within .00005.
- Continuity: checked arc radius at both ends and tangency at every joint. The only corners are the slot's straight-out and back moves, which the rule calls for.
- Rough passes: every point sits .265 (outside) or .2025 (window) off the finish path. Cutter leaves .015, and the slot centerline leaves .0467 a side as stated.
- Leads: outside is .300 straight with .500 arc, window is .200 straight with .250 arc, both with .100 overlap on a straight edge. Matches the rules.
- Cut direction: outsides run CW, windows and slots run CCW, cutter on the left, both hands.
- Clearance: closest is .235 at clamp C1, and .774 to the other part. Both match the message and are over the .100 minimum.
- Check dims: recalculated 4.563, 4.813, 4.750, 4.218, .625 and .274. All correct, six per part.
- Hole sizes, reamer limits, tap drill, point numbering (+200), job zero shift and traveler order all match the inputs.
- Plot: 11 x 17 pages, main view measures full size, and detail scales are as labeled. Contours, arrows and point numbers match the sheet and are readable.
- Workbook: 4-place and 3-place formats show correctly, no text is cut off, page breaks fall between contours, and 'Checked by' is blank. The form changes are as the message describes.

Inspector 2:

- Recomputed all 28 hole points from the rev C print and FX-118 (LH turned 6.8699 CCW, RH flipped then turned 156.8699 CCW): all agree to 4-place rounding
- Recomputed both ends of all 18 graduation marks, long and short: all agree to 4-place rounding
- Solved the outside profile and window tangent points and arc centers independently for both hands: all finish points and centers agree within .0001
- Checked every contour move for start and end radius, sweep, direction and tangency: no radius error over about .0001, and no kinks except the 90 degree slot entries and exits his rule calls for
- Checked lead-ons and lead-offs: .500 arc with .300 straight outside, .250 arc with .200 straight in windows, .100 overlap, on straight edges, as the rules ask
- Checked rough passes: cutter center with .015 left on the outside and window; slot centerline pass leaves .047 a side, as the sheet states
- Checked cutter clearance to clamps, pins, bolts and the other part: closest is .235 at C1 and .774 between parts, matching the message
- Recomputed the six check dims per hand (4.563, 4.813, 4.750, 4.218, .625, .274): all correct
- Checked zero shift, point numbering, hole sizes, traveler order, blank Checked by, number formats and page breaks: all in order
- Viewed both plot pages: contours, directions and point numbers match the sheet, main view is full size on 11 x 17, detail scales are right
- Compared the message's claims with the files: no false statement found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Job zero is Z1, so fixture-print values shift by -.7500 in X and Y: LH A = (3.0000, 5.8750), LH B1 = (5.4000, 2.6750); RH A = (10.2500, 7.3750), RH B1 = (13.4500, 9.7750). A to B1 is 4.0000 both hands, matching the print.
   - The work **agrees**
2. LH is turned +6.8699 deg from the print (A-B1 line is -60 deg on the print, -53.1301 deg on the fixture). RH is mirrored, then turned +156.8699 deg (equivalently -203.1301).
   - The work **agrees**
3. Holes LH: B2 (4.6500, 3.6750), H1 (4.0209, 5.3433), H2 (4.4169, 4.7064), D1 (7.0142, 7.9088), D5 (5.4594, 9.6434), D9 (3.2457, 10.3683). RH: B2 (12.4500, 9.0250), H1 (11.3790, 7.5996), H2 (11.9375, 8.1002), D1 (13.5341, 4.2985), D5 (11.5559, 3.0687), D9 (9.2278, 2.9926). Graduations: LH D1 mark (7.2104, 8.0083) to (7.4780, 8.1439); RH D1 mark (13.6947, 4.1481) to (13.9136, 3.9430).
   - The work **agrees**
4. LH outside finish tangent points, CW: (2.1261, 5.8312), (1.8953, 10.4352), (2.3292, 10.9559), (7.8915, 7.4043), (7.6549, 6.9376), (6.0307, 6.3824), (5.7149, 3.2149), (4.9244, 2.2695), (2.3342, 5.3073). Centers: R.500 (2.3947, 10.4602), R.375 (7.5336, 7.2924), R1.750 (6.5966, 4.7265); the R1.750 is the only CCW arc apart from the leads.
   - The work **agrees**
5. RH outside finish tangent points, CW (reverse order of the mirrored LH): (9.4233, 7.6618), (9.7698, 8.1064), (13.1070, 10.2975), (13.6011, 9.1686), (13.0173, 6.0393), (14.4211, 5.0516), (14.5176, 4.5372), (8.1834, 2.6851), (7.9126, 3.3065). Centers: R1.750 (14.0244, 7.4705), R.375 (14.2054, 4.7449), R.500 (8.3850, 3.1427).
   - The work **agrees**
6. Window finish points, CCW, LH: (4.5771, 6.5461), (5.4180, 6.8336), (5.5597, 7.1839), (2.8561, 8.7464), (2.6189, 8.4842), (2.6627, 7.6103), (2.9249, 7.3731), (4.2825, 6.6530). RH: (11.5761, 6.2891), (11.2633, 6.2690), (9.7584, 5.9578), (9.4403, 5.8036), (9.1536, 4.9769), (9.3078, 4.6588), (12.3409, 5.4017), (12.3029, 5.7777). The R1.500 arc runs CW within the CCW circuit, the other arcs CCW.
   - The work **agrees**
7. Slot end centers: LH (6.2006, 7.2913) and (3.0079, 9.3750); RH (12.9260, 5.1192) and (9.2776, 4.0128). These are the rough pass end points, on R3.500 about A. Finish walls are R3.703 (CCW) and R3.297 (CW) with R.203 ends.
   - The work **agrees**
8. Rough cutter-center offsets are cutter radius plus .015: outside .265 (radii 1.140, .765, 5.390, .640, 1.485, .890; lead arcs .235), window .2025 (corners .0475, large arcs 2.6725 and 1.7025; lead arcs .0475). Leads on any of the three straight outside edges are acceptable; mid-edge leads clear clamps, pins and the other part by more than .100. Useful check dims: D1-D9 centers 4.500, D1-D2 centers .589, B1-D1 centers 5.477, slot end to end outside 4.218.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
