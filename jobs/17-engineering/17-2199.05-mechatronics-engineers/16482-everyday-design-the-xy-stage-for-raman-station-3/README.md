# Design the XY stage for Raman Station 3

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16482

> **O\*NET task:** Design advanced precision equipment for accurate or controlled applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size both axes of a precision XY stage for a gem laboratory's Raman station, choose the parts, and show the positioning error stays within limits. |
|:---|:---|
| Employer (invented) | Maiden Lane Gemological Laboratory, New York, NY |
| To hand over | Excel design workbook with drive sizing, error budget and parts list |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Melissa Papadakis  
> **From:** Marisol Huang, Instrument Engineering  
> **Date:** Monday, November 9, 2026  
> **Re:** XY stage for Raman Station 3
>
> Hi Melissa,
>
> The RS-3 requirements are signed off and Jose's layout is at rev C, so the stage is all yours. Could you do the design workbook for it?
>
> What I'm after is one Excel workbook (.xlsx) with:
>
> - the drive sizing for X and Y, down to a guide, screw, motor, coupling and scale for each
> - the error budget at the stone in X, Y and Z, against Sharon's limits
> - the parts list for both axes, with part numbers, quantities, prices, lead times and a total
>
> Put the picks and the main results on the first sheet. Please keep the formulas live. Jose will tweak the plate masses once he starts detailing, and he'll want to see what moves.
>
> Use DS-07 for the rules and AP-112 for the parts. Jose's layout is fixed, so work to his spans and heights. Danielle pulled a week of temperatures off Station 2 for you. Her email has a question about the zero-expansion scale, and I'd love for the workbook to settle that one too, since Shirley will ask me next.
>
> Jose starts detailing from your numbers, and Barbara will write the POs straight off the parts list, so it needs to be ready to use as it stands. Drives and wiring are with Controls, so leave those out. End of the week is fine.
>
> Thanks!  
> Marisol
>
> Files:
> - RS3-R-001_revB_stage_requirements.docx
> - RS3-L-001_revC_stage_layout.pdf
> - DS-07_rev4_precision_screw_axes.docx
> - AP-112_rev9_approved_motion_parts.xlsx
> - station2_temps_2026-10-19_to_25.csv
> - temps_email_thibodeaux.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-112\_rev9\_approved\_motion\_parts.xlsx](inputs/AP-112_rev9_approved_motion_parts.xlsx) · Excel workbook, 17 KB
- [DS-07\_rev4\_precision\_screw\_axes.docx](inputs/DS-07_rev4_precision_screw_axes.docx) · Word document, 38 KB
- [RS3-L-001\_revC\_stage\_layout.pdf](inputs/RS3-L-001_revC_stage_layout.pdf) · PDF, 43 KB
- [RS3-R-001\_revB\_stage\_requirements.docx](inputs/RS3-R-001_revB_stage_requirements.docx) · Word document, 38 KB
- [station2\_temps\_2026-10-19\_to\_25.csv](inputs/station2_temps_2026-10-19_to_25.csv) · CSV table, 35 KB
- [temps\_email\_thibodeaux.eml](inputs/temps_email_thibodeaux.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RS3\_XY\_stage\_design\_workbook.xlsx](output/RS3_XY_stage_design_workbook.xlsx) · Excel workbook, 210 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Marisol, the RS-3 design workbook is ready. Both axes meet every DS-07 rule and all of Sharon's limits. The parts come to **\$4,780** against the \$5,500 cap. With orders out 30 November, the last parts arrive 25 January, two weeks ahead of the 8 February date.
>
> | | X axis | Y axis |
> |---|---|---|
> | Guide | KGR15-520-2R4B-SP | KGR15-280-2R4B-SP |
> | Screw | BT1610-270-C5 | BT1205-120-C5 |
> | Motor | HV-M06-020 | HV-M04-005 |
> | Coupling | CB-32-14-10 | CB-20-08-08 |
> | Scale | LG-270 (glass) | LG-120 (glass) |
>
> | Error at the stone | Estimate | Limit |
> |---|---|---|
> | X | ±5.30 µm | ±6.0 µm |
> | Y | ±5.23 µm | ±6.0 µm |
> | Z | ±3.28 µm | ±8 µm |
>
> **Zero-expansion scale, for Shirley and Danielle:** don't buy it.
> - **Why it's worse:** the steel tray grows as it warms, and the glass scale grows nearly as much, so most of the error cancels. The zero-expansion scale doesn't grow, so the tray's full growth shows up as error.
> - **X axis:** the error would go from ±5.3 to ±6.5 µm, over the limit.
> - **Cost:** buying it for both axes takes the parts to \$6,736. Even one axis alone breaks the cap.
>
> **For Jose:**
> - **Changing masses:** he can type new plate masses on the Masses sheet and see what moves against today's numbers. There is room for about 3.9 kg more before the X drive gets too soft, and no approved screw would fix that.
> - **Error budget:** plate masses don't affect it.
>
> **For Barbara:** the Parts list is sorted by maker. Each guide line is one full set, so the quantity is 1. If the orders slip, the guides must still go out by 14 December.
>
> **Worth knowing:**
> - **Little slack in accuracy:** a coarser guide or a steel tape scale on either axis breaks the ±6 µm limit.
> - **Temperature:** the data is one October week, with a peak of 22.1 °C. The design holds to about 26 °C at the stage, so check that against a summer week when you can.
> - **My assumption:** I put the cable chain's moving mass on X only, as the drawing seems to group it. Y has plenty of room either way.
>
> The rejected options are in the workbook with the reason for each, along with my other assumptions.
>
> Files are in /work/output:
> - RS3_XY_stage_design_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 20 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The parts, prices, dates and error figures match the source files and rules. The three faults are clumsy wording that appears only after a change breaks a limit, and the first sheet still shows the failure in red.
- **Nothing** (the middle answer). The parts, prices, error figures and scale answer hold up against the rules and catalogue. The faults are clumsy wording that appears only when a design fails, and the first sheet still clearly flags that failure.
- **Nothing**. The parts, prices, sizing and error figures follow the requirements and shop rules. The wording faults appear only after a change breaks a limit, and the front and masses sheets still show that failure in red.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the closing-line formula on all three option sheets to check first whether anything passes and whether the picks pass, then compare prices; test with heavy plates.
- **20 minutes** (counts). Rewrite the closing-line formula on all three option sheets to check first that something passes and the picks pass, then compare prices; test with heavy plates and failing picks.
- **25 minutes**. Rewrite the closing-line formula on all three option sheets to check first that something passes and the picks pass, then compare prices, and test it with failing cases.

**Confirmed mistakes**

Mistakes that matter:

1. On the three option sheets, the closing line can say "The picks are the cheapest set that passes" when the picks fail or nothing passes, for example with a 9.9 kg X plate. It compares prices only; it should report the failure. *(does not work)*

Slips that would do no harm:

1. The Summary's count of failing checks counts one failure up to three times. A single broken rule, such as X stiffness with a 9.9 kg plate, is announced as "3 check(s) fail". It should count each failure once. *(does not work)*
2. The Summary's "Tightest result" sentence has fixed wording. With a failing X guide it reads "-1.31 µm inside the limit" when the error is actually 1.31 µm over the limit. *(wording)*

The verdict: The part choices, sizing, error budget, \$4,780 parts list and zero-expansion scale answer are correct and ready to use. The one real flaw appears when masses or parts change: option sheets can still call failing picks the cheapest that pass, though the Summary flags the failure.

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
| What it does best | The error budget uses the right lever arms, the picks are the cheapest that pass, and everything recalculates when plate masses change. | The error budget uses the correct lever arm for every guide error, so the chosen parts really do meet the limits at the lowest cost. | The part picks, lever arms and error budget are right, stay live, and settle the zero-expansion scale question with clear numbers. |
| What holds it back | When a plate gets too heavy, some status lines on the option sheets and Summary word the failure wrongly or count it several times. | When a heavier plate breaks a rule, some fixed wording misleads: option sheets still say the picks pass, and the failure count is inflated. | When a heavier plate breaks a rule, some status sentences mislead: option sheets still say the picks pass, and the Summary overcounts failures. |
| Why this grade | The parts, error figures and costs hold up when recalculated, and the purchase list is ready to order from. It settles the scale question clearly. The faults are misleading messages that appear only after a design change fails. | The parts, sums and order list are right and ready to use, and the zero-expansion scale question is clearly settled. The faults are in message wording after a failed change; the summary still shows red. | My recalculation of the error budget matched, and the picks are the cheapest that pass. Purchasing can order from the list and Jose gets a masses sheet. The wording faults appear only after a failure, which the Summary still flags. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculated sizing, error figures, temperatures and prices all match the source files, and the order list is ready. One side-sheet comment can mislead after heavy changes, but the first and masses sheets clearly turn red.
- **Nothing** (counts). The parts, sums, error figures and order list follow the rules and source files. One misleading line on two back-up sheets appears only after a failing change, when the first sheet and the part's own row show the failure.
- **Nothing**. The sizing, error budget, picks and prices agree with the rules, drawing and catalogue. Mass changes flow through, and failures show red on the first sheet. One misleading line on two back sheets would not mislead anyone.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the two drive-options sheets, a live line keeps saying the picks are "the cheapest set that passes" even after a change makes the pick fail or leaves nothing passing. It should say so; the first sheet does show the failure. *(does not work)*

The verdict: The part choices, error estimates, costs and delivery dates are all correct, and the workbook updates properly when masses change. The only fault is a status line on two back sheets that can stay positive after a change makes the design fail.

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
| What it does best | Every design rule is checked live for both axes, with correct lever arms, justified cheapest picks and a purchase-ready parts list. | Every pick, lever arm and rule check is right and live, so masses or parts can be changed and the effects seen at once. | Every lever arm, mass and rule check is right and live, so the picks hold and can be bought and detailed from directly. |
| What holds it back | A line on the drive-options sheets still calls the picks the cheapest passing set after a change makes them fail. | A line on the two drive-options sheets still calls the picks the cheapest passing set after a change makes them fail. | The drive-options sheets still call the picks the cheapest passing set after a mass change makes them fail. |
| Why this grade | The parts chosen meet every rule, the cost cap and the delivery date. The error figures hold up, the zero-expansion scale question is settled clearly, and colleagues can detail and order from it. The only slip is harmless. | The parts chosen meet every rule, the accuracy figures handle the tricky geometry correctly, the scale question is settled with numbers, and purchasing can order straight from the list. Most engineers would miss something here. | The parts chosen meet every rule, budget and date. The sums follow the drawing correctly, the scale question is settled with figures, and the buyer and designer can each use their sheet at once. Only a trivial label slip remains. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt travel, moving mass, inertia, torque, axial mode, life and coupling checks from the inputs: X 14.48 kg, 247.8 Hz, inertia ratio 4.00; Y 4.61 kg, 391 Hz, ratio 2.94. All match the workbook.
- Enumerated all 168 screw and motor pairs per axis independently: cheapest passing sets are BT1610-270-C5 + HV-M06-020 + CB-32-14-10 (\$1,051) and BT1205-120-C5 + HV-M04-005 + CB-20-08-08 (\$773). No pass/fail mismatch with the Opt sheets.
- Worked out every lever arm from the drawing (120, 105, 165, 114, 62, 56, 70, 44 mm) and the error budget: X 5.30, Y 5.23, Z 3.28 µm. Matches.
- Checked Station 2 data: T2 peak 22.10 °C on 22 Oct 16:40, 5 blank readings, 1,003 used. The sheet copy is identical to the CSV.
- Compared all five AP-112 sheets cell by cell with the source: no differences.
- Checked parts list prices, lead times, dates and totals: \$4,780, last arrival 25 Jan 2027, latest guide order 14 Dec 2026. All correct.
- Checked the zero-expansion scale answer: X 6.49 µm, parts \$6,736 for both axes, \$5,842 or \$5,674 for one axis. Correct.
- Recalculated the workbook in LibreOffice: stored values reproduce with no differences and no error cells.
- Changed masses, picks, peak temperature, cost cap and order date in 16 scenarios: main results and red/green checks follow correctly, and the 3.9 kg and 26 °C limits hold. One status sentence on the Opt drive sheets is wrong when nothing passes or the pick fails.
- Looked at the page images for Summary, Parts list, Masses, Error budget and Scale question: readable, chart matches its table.

Inspector 2:

- Worked out travel, rail, stroke and scale lengths from RS3-R-001, the layout and DS-07 1.1-1.2: X 260 / 468 mm, Y 108 / 276 mm. They match the workbook.
- Recomputed moving masses from the layout table and AP-112, with the whole Y axis riding on X: X 14.48 kg, Y 4.61 kg. They match.
- Coded the DS-07 section 2 rules for all 168 screw and motor pairs on each axis. Inertia ratio, peak and RMS torque and pass/fail agreed on every pair, and the cheapest passing sets (\$1,051 X, \$773 Y) are the picks.
- Built the X, Y and Z error budgets independently, with lever arms 120, 105, 62, 165, 114, 56, 70 and 44 mm. I got 5.30, 5.23 and 3.28 µm, the same as submitted.
- Checked the temperature file: T2 peak is 22.10 °C on 22 Oct at 16:40, 5 blank rows, 2.1 K departure. The copied data matches the CSV exactly.
- Compared the AP-112 copies in the workbook with the input file: no differences in guides, screws, motors, couplings or scales.
- Checked guide grades and scale types: a coarser guide or a steel tape on either axis breaks ±6 µm, and ultra precision guides miss the delivery date. The claims hold.
- Checked the zero-expansion figures: X 6.49 µm, Y 5.84 µm, totals \$6,736, \$5,842 and \$5,674, and a crossover near 0.9 K. All are right.
- Checked the parts list: part numbers, quantities, prices, lead times, arrival dates, totals by maker, the \$4,780 total and the 14 Dec latest order date are all correct.
- Recalculated the workbook in LibreOffice: no value changed and there were no formula errors.
- Changed plate masses, picks, the cost cap, a temperature reading and the step time. Results, flags and the 3.9 kg mass margin responded correctly.
- Checked the Summary, Parts list, Masses, Error budget, Scale question (with its chart) and Turned down pages: readable, and they match the cell values.
- Checked the message against the workbook: the picks, errors, costs, dates, 26 °C limit and mass margin agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Travel and lengths: X needs 260 mm (-70 to +170 plus 10 each end), Y needs 108 mm (88 plus 20). Minimum rail is 468 mm in X and 276 mm in Y, so the 520 mm and 280 mm size 15 sets; scales of 270 mm and 120 mm.
   - The work **agrees**
2. Y axis: BT1205-120-C5 screw, HV-M04-005 50 W motor, CB-20-08-08 coupling. Moving mass 4.61 kg, 2,880 rpm on the 88 mm move, 3.6 m/s2 on the 18 mm step, inertia ratio 2.9, peak torque about 0.084 Nm, RMS about 0.029 Nm, first axial mode about 391 Hz.
   - The work **agrees**
3. X axis: BT1610-270-C5 screw, HV-M06-020 200 W motor, CB-32-14-10 coupling. Moving mass about 14.5 kg including all Y parts, 2,400 rpm, inertia ratio 4.0, peak torque about 0.28 Nm, RMS about 0.098 Nm, first axial mode about 248 Hz.
   - The work **agrees**
4. X options ruled out: 5 mm lead runs at 4,800 rpm, over the 3,000 rpm rated speed; the 12 mm, 10 mm lead screw gives about 196 Hz, under 220 Hz; the 100 W motor with the 16 x 10 screw gives an inertia ratio of about 13.5, over 5; the C7 rolled screw has axial play.
   - The work **agrees**
5. Guides and scales: SP grade guides with glass scales (KGR15-520-2R4B-SP, KGR15-280-2R4B-SP, LG-270, LG-120). P grade fails at about 8.6 um in X and 9.5 um in Y with glass scales. UP grade takes 18 weeks against a limit of 10.
   - The work **agrees**
6. Error budget, average of straight sum and RSS, with 2.1 K from the stage channel maximum of 22.10 C: X 5.3 um (sum 7.73, RSS 2.87) and Y 5.2 um (sum 7.45, RSS 3.00) against 6.0 um; Z 3.3 um (sum 4.43, RSS 2.13) against 8 um.
   - The work **agrees**
7. Zero-expansion scale: with SP guides it gives about 6.5 um in X and fails, because the steel tray expands 9.9 ppm/K x 140 mm x 2.1 K = 2.9 um against the scale, compared with 0.56 um for glass. It also costs \$1,993 against \$931 for the 270 mm length. Steel tape fails at about 6.9 um in X and 6.3 um in Y.
   - The work **agrees**
8. Parts total is \$4,780 for both axes against a \$5,500 limit; the longest lead time is 8 weeks (SP guides), inside the 10 weeks to 8 Feb 2027.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
