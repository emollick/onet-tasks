# Redesign the sensor coil fiber for low loss

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 19663

> **O\*NET task:** Design or redesign optical fibers to minimize energy loss.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Redesign the core of an optical fiber so a tightly wound sensor coil loses as little light as possible, then fill in the order form. |
|:---|:---|
| Employer (invented) | Crow Creek Borehole Seismic LLC, Cheyenne, WY |
| To hand over | Completed fiber request form (Word) and design workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Bishop <sbishop@crowcreekseismic.com>  
> **To:** Jin Herrera <jherrera@crowcreekseismic.com>  
> **Date:** Tuesday, August 18, 2026, 8:12 AM  
> **Subject:** CC-80 Rev C fiber for the slim sonde
>
> Jin,
>
> The slim pilots are in. On the 12 mm barrel, Rev B loses over 3 dB a coil. The catalog HN-80-13 fixes the bends but gives it back at the splices, and we still miss the 0.35 dB limit. So we need our own fiber. Please design CC-80 Rev C.
>
> What I want is the lowest lead-to-lead loss on a finished coil, judged on the worst lot Farmington Valley is allowed to ship us. That covers bends, both splices and the fiber itself. It has to come in under 0.35 dB and meet the cutoff note on the winding drawing.
>
> The barrel, the winding, the lead fiber and splice program 14 all stay as they are. So do the 80 µm glass, coating and proof test from Rev B.
>
> Send me two things:
>
> 1. Farmington Valley's request form, filled in completely and ready for me to release (.docx). Order 6 km, 1 km minimum pieces, needed by October 9. You're the engineering contact. Leave the 7c signature to me.
> 2. The design workbook behind it (.xlsx). Show how the model compares with Austin's bend tests and the pilot coils, and how you chose the core. Brian should be able to type in a different Δn and core diameter and see the coil loss and cutoff change, in case they counter.
>
> I need both by end of day Wednesday. The form has to reach Gloria Soto on Thursday to make Monday's preform slot.
>
> Attached: winding drawing, Austin's test data, their capability sheet, the blank form, and the Rev B form as we sent it in 2024.
>
> Stephanie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-80\_RevB\_fiber\_request\_2024-02-06.pdf](inputs/CC-80_RevB_fiber_request_2024-02-06.pdf) · PDF, 109 KB
- [CC-80\_fiber\_test\_data.xlsx](inputs/CC-80_fiber_test_data.xlsx) · Excel workbook, 12 KB
- [CCB-DWG-0412\_slim\_coil\_winding.pdf](inputs/CCB-DWG-0412_slim_coil_winding.pdf) · PDF, 50 KB
- [FVF-CAP-26\_capability\_sheet.pdf](inputs/FVF-CAP-26_capability_sheet.pdf) · PDF, 46 KB
- [FVF-F-014\_custom\_fiber\_request\_BLANK.docx](inputs/FVF-F-014_custom_fiber_request_BLANK.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CC-80\_RevC\_design\_workbook.xlsx](output/CC-80_RevC_design_workbook.xlsx) · Excel workbook, 302 KB
- [FVF-F-014\_CC-80\_RevC\_fiber\_request.docx](output/FVF-F-014_CC-80_RevC_fiber_request.docx) · Word document, 120 KB

FVF-F-014\_CC-80\_RevC\_fiber\_request.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FVF-F-014_CC-80_RevC_fiber_request.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FVF-F-014_CC-80_RevC_fiber_request.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The Rev C request form is ready for you to release, and the design workbook is done. I left 7c blank for your signature. The core is **Δn 0.0111 ± 0.0005, diameter 6.25 ± 0.12 µm**.
>
> | | Nominal lot | Worst lot they may ship | Limit |
> |---|---|---|---|
> | Coil loss, lead to lead | 0.268 dB | **0.293 dB** | 0.35 dB |
> | 2 m cutoff | 1414 nm | **1473 nm** | 1480 nm |
>
> In that worst lot, the two splices take 0.266 dB, the fiber 0.027 dB, and the bends almost nothing. The worst lot for bends totals 0.288 dB.
>
> **Model against our data:** It matches all 13 readable bend tests within about 6%. The pilot coils were not used to fit it:
>
> | Pilot coils | Model | Measured |
> |---|---|---|
> | Rev B | 3.37 dB | 3.20 to 3.43 dB |
> | HN-80-13 | 0.38 dB | 0.38 and 0.39 dB |
>
> **The choice to check:** A core of 0.0110 / 6.30 µm would be 0.006 dB lower. Its highest-cutoff lot is predicted at 1478 nm, or 1482 nm using the highest cutoff ratio in our five lots. Farmington Valley could ship a lot that fails the drawing, so I gave up the 0.006 dB for margin.
>
> **Before you release**
> - **Bend acceptance test:** I changed it to a 10 mm mandrel, 100 turns, 0.20 dB max. On a 12 mm mandrel, even the worst lot would read below their measurement floor.
> - **Schedule:** Monday's slot plus six weeks is October 5, four days before your date. The next slot, two weeks later, would miss it.
> - **Rev B:** Line 1d says Rev C replaces Rev B, as the form asks. Keep Rev B for the 20 mm standard sonde, where its coils read about 0.15 dB; Rev C would lose more at the splices.
>
> **Remaining risks**
> - **Splice scatter:** The loss figures are lot averages. If both splices run high (two standard deviations), a coil from the worst lot reads about 0.34 dB.
> - **Lead fiber:** I used the 9.8 µm reel average. A 10.0 µm reel would put the worst lot at about 0.32 dB.
> - **Temperature:** All our bend and splice data are at room temperature, but service goes to 125 °C. I'd run a hot test on the first Rev C coil.
>
> Brian can type a counter-offer into the yellow cells on the Calculator sheet. It shows coil loss, cutoff and pass/fail. The "Form entries" sheet gives the matching form lines.
>
> Files are in output/:
> - FVF-F-014_CC-80_RevC_fiber_request.docx
> - CC-80_RevC_design_workbook.xlsx
>
> Jin

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The form is complete and correct, and my own recalculation matched the design's loss and cutoff. The calculator responds properly to new entries. The two wording slips in the workbook change neither the fiber ordered nor the decision.
- **Nothing** (the middle answer). The order form is complete and correct, and an independent check reproduced the design's losses and cutoff. The calculator works. The two wording slips change neither the fiber ordered nor the pass result.
- **Nothing**. The order form is complete and correct. The chosen core is the best that safely meets both limits, and the model matches the tests. The two wording slips in the workbook change neither the design nor the order.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Correct the Summary sentence and the matching Core choice row and note: 0.34 dB is the combined scatter case, while both splices 2 deviations high gives 0.356 dB, over the limit.
- **12 minutes** (counts). Correct the both-splices-high calculation and its note on the Core choice sheet, then make the Summary say 0.356 dB, over the limit, with 0.34 labelled as combined scatter.
- **12 minutes**. Correct the sensitivity row and Summary sentence to show 0.356 dB, over the limit, when both splices run high, and label 0.34 dB as the combined-scatter case.

**Confirmed mistakes**

Mistakes that matter:

1. The Summary says a worst-lot coil with both splices 2 standard deviations high reads 0.34 dB, which passes. That case is really about 0.356 dB, over the 0.35 dB limit. The 0.34 figure is for the two splices' combined scatter. *(fact or figure)*

Slips that would do no harm:

1. On the Calculator sheet, a fixed line starting "MARGINAL: the top lot passes…" always shows under the results, even when the verdict is PASS. It is meant as a key to the verdict word but reads like a warning about the chosen fiber. *(wording)*

The verdict: The fiber design is sound, matches the test data and pilot coils, and the order form is complete and ready to sign. One Summary line understates the loss when both splices run high, showing a pass where the coil would slightly exceed the limit.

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
| What it does best | It picks the core on the worst lot the supplier may ship, using a model that matches the bend tests and pilot coils closely. | It picks the core on the worst lot the supplier may ship, using a model that closely matches the bend tests and pilot coils. | It picks the core on the true worst shippable lot, using a model that predicts the pilot coils closely without being fitted to them. |
| What holds it back | The Summary says a worst-lot coil with both splices 2 sd high reads 0.34 dB; it is really about 0.356, over the limit. | The Summary says a worst-lot coil with both splices 2 sd high reads 0.34 dB; it is about 0.356, over the limit. | The Summary says a worst-lot coil with both splices 2 sd high still passes at 0.34 dB, when it would read about 0.356 and fail. |
| Why this grade | The form is complete and ready to sign, its limits admit every allowed lot, and the calculator works. One sentence overstates the margin for an unlucky coil, but the fiber choice and form are unaffected. | The form is complete, consistent and ready to sign. The core choice is well proven and the calculator works when new values are typed in. One misworded risk figure overstates margin but changes neither design nor order. | The order form is complete and ready to sign, the fiber choice is sound and well proven against test data, and the calculator works. One overstated margin note does not change the design or the form. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The form is complete and correct, the design holds up when recalculated independently, and the calculator works. The misdescribed splice-scatter figure covers a very rare case and changes neither the fiber ordered nor the decision to release.
- **Nothing** (the middle answer). The form is complete and correct, the design meets both limits on the worst allowed lot, and the calculator works. The 0.34 dB scatter remark is loosely worded, but changes neither the core choice nor the order.
- **Nothing**. The form is complete and ready to sign. My independent recalculation matched its key numbers, and the calculator responds correctly to new entries. The loosely worded splice-scatter remark changes neither the fiber design nor the order.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Correct the both-splices-high case to about 0.356 dB, over the limit, in the workbook's formula, note and summary and the message; label 0.34 as combined scatter if kept.
- **15 minutes** (counts). Correct the workbook formula, summary line and note, plus the message, to say both splices running high gives about 0.356 dB, over the limit; label 0.34 as combined scatter.
- **15 minutes**. Recalculate the both-splices-high case as about 0.356 dB, over the limit, and correct the sensitivity table, its note, the summary line and the message, labelling 0.34 as combined scatter.

### Confirmed mistakes

Mistakes that matter:

1. The message and workbook say that if both splices run two standard deviations high, a worst-lot coil reads 0.34 dB, inside the 0.35 dB limit. That case actually gives about 0.356 dB, a fail. The 0.34 figure describes a milder, combined scatter. *(reasoning or advice)*

The verdict: The fiber design is sound, matches the test data and pilot coils, and the order form is complete and ready to sign. One risk statement is wrong: it says a coil with two poor splices still passes, when it would slightly exceed the loss limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It picks the core by balancing worst-lot bends, splices and cutoff, using a model that closely matches both the mandrel tests and the pilot coils. | The fiber design is sound, checked against every bend test and pilot coil, and carried into a complete form ready to release. | It picks a core that passes loss and cutoff on every shippable lot, using a model that matches the bend tests and pilot coils. |
| What holds it back | It says a worst-lot coil with both splices running high still passes at 0.34 dB, when that case gives about 0.356 dB and fails. | It says a worst-lot coil with both splices running high still passes at 0.34 dB, when that case gives about 0.356 dB. | It says a worst-lot coil with both splices two deviations high still passes at 0.34 dB, when that case gives about 0.356 dB. |
| Why this grade | The form is complete and ready to release, the core choice is sound, and the calculator works from live formulas. The misstated splice-scatter case overstates margin for rare coils but does not change the design or the order. | The form can go out as it stands, and the model matches measured coils closely. The calculator handles counter-offers. The splice-scatter slip understates a rare case but does not change the design or the order. | The order form is complete and consistent, the fiber choice holds up when recalculated, and the calculator works. One side remark understates the risk from bad splices, but it changes neither the design nor the order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the LP01 mode, Petermann II MFD, Marcuse bend loss, splice line and cutoff ratio independently in Python. Best-fit k 1.2783, splice slope 0.2214 and intercept 0.0143 dB all match the workbook.
- Recomputed nominal, edge and corner lots for 0.0111 / 6.25: nominal 0.268 dB, worst 0.293 dB, top cutoff 1473 nm. All match.
- Checked the alternative core 0.0110 / 6.30: 0.287 dB, 1478 nm on the average cutoff ratio and 1482 nm on the highest. Matches, and the trade-off is disclosed.
- Compared the model with the 13 readable bend tests and the 12 mm pilot coils: largest bend error 6.2%, pilots 3.37 and 0.38 dB as claimed.
- Checked every form line against the brief, the Rev B form, the drawing and FVF-CAP-26. NA, V, MFD window, cutoff window, attenuation, preform core and ratio are all correct, and 7c is blank as asked.
- Checked the bend acceptance test: worst lot reads 0.157 dB on 10 mm x 100 turns, under the 0.20 limit, and about 0.01 dB on 12 mm, below the 0.02 dB floor. Claim holds.
- Recalculated the Calculator in LibreOffice with nine different entries. Loss, cutoff, verdicts and form lines all updated correctly.
- Compared the Data sheet with the input test data: values match, and the two REDO splices are excluded properly.
- Checked the schedule: slot Aug 24 plus six weeks is Oct 5, and the next slot gives Oct 19. Correct.
- Looked at the form pages and the workbook page images: the form plot is correct and nothing is unreadable or overlapping.
- Recomputed the splice-scatter case: the 'both joints 2 sd high' figure does not match its description.

Inspector 2:

- Wrote an independent LP01 solver (Petermann II MFD, Marcuse bend loss). Nominal 0.268 dB, worst lot 0.293 dB, bend corner 0.288 dB and top cutoff 1473 nm all reproduced.
- Refitted k (1.2783), splice slope and intercept (0.2214 / 0.0143), cutoff ratio (0.9653) and pooled joint sd (0.0157 dB) from the inputs. All match the workbook.
- Searched the Δn and diameter grid. 0.0111 / 6.25 is best with the highest-ratio cutoff guard, and 0.0110 / 6.30 is best without it, as stated.
- Checked every form line against the capability sheet, drawing, Rev B form and brief. NA, V, MFD and cutoff windows, attenuation, preform core, ratio, order and dates are correct, and 7c is blank as asked.
- Recalculated the bend acceptance test. The worst lot gives 0.157 dB on 10 mm and 0.010 dB on 12 mm, so the 10 mm mandrel and 0.20 dB limit hold.
- Recalculated the workbook in LibreOffice and tried 7 Calculator entries, including a failing cutoff, Δn above 0.018 and zero tolerance. Results, verdicts and form lines updated correctly.
- Compared the Data sheet with Austin's file. All readings were copied correctly and the REDO splices were excluded.
- Checked the schedule. The Aug 24 slot plus six weeks is Oct 5, and the next slot misses Oct 9.
- Checked the splice-scatter claim. The arithmetic does not match the wording (see mistake).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bend model: the standard step-index (Marcuse) bend loss formula with an effective radius of about 1.28 x R reproduces the bend tests to about 4% rms. With no elasto-optic correction it overpredicts Rev B loss many times over.
   - The work **agrees**
2. Model check on pilots: Rev B lot FV25-077-01 (delta-n 0.00861, core 6.88 µm) on the 12 mm barrel predicts about 3.3 dB (measured 3.20 to 3.43). HN-80-13 predicts about 0.38 dB (measured 0.38, 0.39), nearly all of it splice loss.
   - The work **agrees**
3. Fitted inputs: splice loss with program 14 is about 0.014 + 0.22 x the Gaussian MFD-mismatch loss to a 9.8 µm lead, excluding the two REDO joints. Measured 2 m cutoff runs about 50 nm below theoretical LP11 cutoff. Attenuation is about 0.15 + 45 x delta-n dB/km.
   - The work **agrees**
4. Optimum core: delta-n 0.0111 ± 0.0005 and core diameter 6.25 ± 0.12 µm (NA 0.179, V 2.27). The minimum is flat: delta-n 0.0108 to 0.0114 with the core about 6.15 to 6.35 µm, set by the cutoff limit, is within about 0.02 dB of it.
   - The work **agrees**
5. Coil loss at that design: about 0.26 dB nominal (bend 0.002, two splices 0.24, fiber 0.016) and about 0.28 dB in the worst tolerance corner, under the 0.35 dB limit. Using the guaranteed 1.1 dB/km adds about 0.01 dB.
   - The work **agrees**
6. Windows at that design: 2 m cutoff about 1415 nm nominal, 1354 min, 1476 max (limit 1480). MFD at 1550 nm about 7.0 µm nominal, 6.87 min, 7.18 max. Attenuation max 1.1 dB/km from the capability sheet.
   - The work **agrees**
7. Bend acceptance test: 100 turns on the 12 mm mandrel gives only about 0.01 dB in the weakest conforming lot, below the 0.02 dB floor, so a tighter mandrel is needed. 100 turns on 10 mm gives about 0.15 dB worst case, so a limit near 0.15 to 0.20 dB. On 8 mm it is about 2.4 dB.
   - The work **agrees**
8. Preform and carried-over lines: 20.0 mm finished OD, core 1.5625 mm (6.25/80 x 20), ratio 0.0781. Cladding 80 ± 1 µm, high-temperature dual acrylate 165 ± 5 µm, 200 kpsi proof, 6 km total in 1 km minimum pieces, needed by 2026-10-09, 7c signature left for Stephanie Bishop.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
