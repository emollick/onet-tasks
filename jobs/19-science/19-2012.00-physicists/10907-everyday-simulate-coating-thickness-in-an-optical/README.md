# Simulate coating thickness in an optical coater

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › everyday assignment for O\*NET task 10907

> **O\*NET task:** Design computer simulations to model physical data so that it can be better understood.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The covering note below is not the whole of it. The AI had sent its note before, and this later message only answers a notice from its own computer.

| What was asked | Build a Python simulation of film thickness in a coating chamber, match it to measured runs, and tell the process manager whether to move or recut the masks. |
|:---|:---|
| Employer (invented) | Castle Island Optics, Inc., Boston, MA |
| To hand over | Python simulation and a 2-3 page PDF of results |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Myers  
> **Date:** Thursday, September 17, 2026  
> **Re:** BX-4 thickness model, yours from today
>
> Sorry, I'm in the San Diego review until Wednesday and this can't wait, so it's yours. Typing between sessions.
>
> BX-4 went out of uniformity after the July drive rebuild. Regina's email has the story and what she has to decide. I'd meant to build a proper simulation of the chamber and never got past collecting the files.
>
> What I need:
>
> 1. **A Python simulation of film thickness vs. radius on the rotating plate**, for both guns, with and without the masks. Set the plume shape for each material from the bare-plate runs, then test it on the masked runs from before and after the rebuild. Plate height, mask height, mask DXF and plume exponent should all be inputs, because we'll want it again the next time someone moves something. Add a few lines at the top on how to run it.
>
> 2. **A short PDF for Regina, two or three pages, mostly plots.** Model against the measured slides, what changed in July and whether the guns had anything to do with it, then her answer: move the hangers or cut new masks. If it's hangers, give the slot for each mask, the uniformity we should expect there, how much room there is either side, and the tooling factors.
>
> Regina and Steven open the chamber Tuesday morning, so she needs it Monday. Send it straight to her and copy me. I'll read it on the plane.
>
> Files:
> - BX4_uniformity_runs_2026.xlsx: run log, Anna's slide measurements, her notes
> - BX4-1100 rev F: chamber layout with all the dimensions
> - BX4-1141 and BX4-1142: the two mask outlines as hanging now
> - Regina's email of the 16th
>
> The usual cos^n source is fine. We run at low enough pressure that I've never needed scattering in there.
>
> Thanks, and sorry again.  
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BX4-1100\_revF\_chamber\_layout.pdf](inputs/BX4-1100_revF_chamber_layout.pdf) · PDF, 30 KB
- [BX4-1141\_M1\_revC.dxf](inputs/BX4-1141_M1_revC.dxf) · CAD drawing (DXF), 37 KB
- [BX4-1142\_M2\_revB.dxf](inputs/BX4-1142_M2_revB.dxf) · CAD drawing (DXF), 37 KB
- [BX4\_uniformity\_runs\_2026.xlsx](inputs/BX4_uniformity_runs_2026.xlsx) · Excel workbook, 10 KB
- [Pena\_2026-09-16\_BX4\_job\_26-118.eml](inputs/Pena_2026-09-16_BX4_job_26-118.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BX4\_mask\_hanger\_answer.pdf](output/BX4_mask_hanger_answer.pdf) · PDF, 785 KB
- [bx4\_thickness.py](output/bx4_thickness.py) · Python code, 19 KB
- [Email\_to\_Regina\_DRAFT.eml](output/Email_to_Regina_DRAFT.eml) · email, 1.0 MB

BX4\_mask\_hanger\_answer.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BX4_mask_hanger_answer.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BX4_mask_hanger_answer.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Linda, a background calculation of mine hit its time limit and was stopped. It doesn't change anything I handed over.
>
> It was the check on how far the predictions could be off, given slide scatter, the plume fit and 1 mm on the heights. It had finished M1 at every slot that matters (up to slot 13) before it stopped. I had already run M2 separately at slots 2, 8, 9, 10 and 15, and that run gave its results. The ranges in the PDF come from those two sets: ±0.55 to ±0.7 % for Ta2O5 at slot 7, and ±0.30 to ±0.35 % for SiO2 at slot 9.
>
> The slots, height ranges and tooling factors come from the delivered script, not from that calculation. There is no need to rerun it.
>
> The email to Regina still has to be sent from your end.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The slots, expected uniformity and tooling factors held up when recalculated, and the model matches the measured runs. The two program faults appear only in unusual later uses, one with a warning, and don't affect Tuesday's decision.
- **Nothing** (the middle answer). The slots, expected uniformity and tooling factors held up when recalculated independently, and the model matches every measured run. The program's two faults affect only unusual future settings, not Tuesday's decision. The email is ready to send.
- **Nothing**. A separate calculation gave the same mask positions, uniformity and tooling factors, and the program matches the measured runs. The two program faults arise only with unusual settings, one is flagged on screen, and neither affects Tuesday's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Make the program recalculate the crystal calibration from the logged runs whenever a plume shape is entered, have 'fit' respect that value, correct the on-screen advice, and retest.
- **30 minutes** (counts). Make the program recalculate the crystal calibration from the recorded runs whenever a plume shape is entered, have 'fit' use that value too, correct the on-screen advice, and retest.
- **30 minutes**. Make the program recalculate the crystal calibration from the measured runs whenever a plume shape is entered, make 'fit' use that value, correct the on-screen advice, and retest.

**Confirmed mistakes**

Mistakes that matter:

1. If the user enters a different plume shape, the program keeps the old crystal calibration and prints a wrong tooling factor (114 % instead of about 107 % in one test). Its advice to run 'fit' does not help, because 'fit' ignores the entered value. *(does not work)*

Slips that would do no harm:

1. With the plate set below 780 mm, the slot scan stops with an obscure error and never reaches the second gun. It should say that no slot has enough clearance and carry on. The plate heights in this job are unaffected. *(does not work)*

The verdict: The answer to Regina is sound: move the hangers to slots 7 and 9, with uniformity, margins and tooling factors that hold up against the measured runs. The reusable program gives wrong tooling factors when someone enters a different plume shape.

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
| What it does best | It gives Regina a correct, well-evidenced answer on page one: move the hangers, with a separate slot, margin and tooling factor for each mask. | It gives a correct, tested decision on page one: separate slots, expected uniformity, margins and tooling factors, plus plots showing the guns did not change. | It gives Regina a clear, checked decision: separate slots for each mask, with margins and tooling factors, from one model that matches all 14 runs. |
| What holds it back | Entering a new plume exponent leaves the old crystal calibration in place, so the program prints a wrong tooling factor with only a misleading note. | Entering a different plume exponent keeps the old crystal calibration, so the program prints a wrong tooling factor with only a misleading note. | Entering a new plume exponent leaves the old crystal calibration in place, so the tooling factor is wrong and the program's advice does not fix it. |
| Why this grade | The slots, uniformity and tooling factors hold up when the program is rerun, and the gun question is settled convincingly. It warns against the obvious wrong fix. The program's flaw affects only later use with a changed plume setting. | The slots, margins and tooling factors match the program's output, and the model matches the year's runs. It warns against the obvious wrong fix. The program's calibration flaw affects later reuse, not Tuesday's decision. | Tuesday's slots, uniformity and tooling factors reproduce when the program is run, and the guns are convincingly cleared. It warns against the tempting wrong fix. The calibration fault affects only later use with a changed plume shape. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, matches the measured coatings and supports the recommended mask positions and settings. The 810 mm limit is a 0.3 mm rounding; the report lists only slots 5 to 8 as safe, so nobody would act differently.
- **Nothing** (counts). The program runs and reproduces the recommended slots, uniformity and tooling factors, and it matches the measured runs. The 810 mm figure is a 0.3 mm rounding; the report lists slots 5 to 8 and calls slot 9 borderline.
- **Nothing**. The program runs, matches the measurements, and supports the slots and settings given. The 810 mm limit is rounded from 809.7; the same table correctly lists slots 5 to 8, so nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The page 1 table says mask M1 stays within the ±1.0 % limit up to 810 mm, with 10 mm of room upward. The calculation puts the limit at 809.7 mm, and 810 mm (slot 9) comes out at ±1.01 %, just over. *(fact or figure)*

The verdict: The simulation runs, matches all 14 measured runs to about 0.2 %, and correctly shows the plate moved, not the guns. The hanger slots and tooling factors are sound; the only slip is a height limit rounded up by a fraction of a millimeter.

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
| What it does best | It gives Regina a clear, correct slot for each mask, backed by one model that matches every run before and after July. | Gives a clear, correct slot and tooling factor for each mask, backed by one model that matches all 14 measured runs. | One model with fixed gun settings matches every run before and after July, and gives a clear slot and tooling factor for each mask. |
| What holds it back | The covering message to Linda discusses a stopped side calculation instead of summarising the result, and the 810 mm limit is rounded slightly the wrong way. | The covering message dwells on a stopped background calculation instead of summarising the result, and M1's upper limit is rounded just past the pass line. | The M1 upper limit is rounded to 810 mm, where the script gives ±1.01 %, and the cover message dwells on a stopped calculation. |
| Why this grade | The script runs and reproduces the report's figures. The report answers the hanger question, shows the guns did not change, warns against the obvious wrong fix, and gives usable Tuesday instructions. Its one slip is harmless. | The program runs and reproduces the measurements. Regina gets a usable decision, proof the guns did not change, a warning against the obvious wrong fix, and a check plan. The one slip is a harmless rounding. | The program runs, matches the measurements and supports the decision. Regina gets slots, margins, tooling factors, proof the guns are unchanged, and a warning against the obvious wrong fix. The one slip is tiny and harmless. |

<details>
<summary>1 report that did not hold when checked</summary>

- The page says the August masked slides cannot be matched by a gun change with the plate at 800, and quotes misses of 2.1 % (plume shape) and 1.7 % (sideways move) for G2. It does not say that for SiO2 those misses come almost entirely from the slides at 50 and 70 mm, outside the 90 to 370 mm clear aperture. Inside the aperture a gun change does look like the fault. The evidence that rules it out is the inner slides, the bare-plate runs and the slide/crystal ratio, and the paragraph should say so.
  - Dropped: Refit reproduces the quoted misses over all measured slides, so the statement is true. The bare-plate evidence is in the table above it, and the conclusion stands.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent cos^n, finite-source, projected-mask simulation from BX4-1100, the two DXFs and the workbook. Bare-plate fits gave n = 2.27 (March) and 2.33 (August) for G1, and 1.24 and 1.21 for G2, matching the PDF.
- Masked runs, model against slides: rms residual 0.14 to 0.21 % on all eight runs before and after the rebuild. The nonuniformities in the page 2 table agree with the workbook and my model.
- Slot scan at plate 850: the best slots are M1 slot 7 (0.62 %) and M2 slot 9 (0.32 %). Slot 11 gives 1.43 % and 0.48 %. All match the PDF.
- Tooling factors: I get about 106.9 % for G1 and 153.4 % for G2, against 106.8 and 153.4 handed in. The pre-July factors (116 and 167) and the rate setpoints (3.2 and 9.2 Å/s) are also right.
- Mask blocking at 90 and 370 mm (31.5 to 28.7 %, 9.3 to 12.1 %) reproduced. Moving M1 2 mm inward gives 1.14 %, and M2 moved 3 mm either way still passes, as stated.
- Gun-fault test with the plate held at 800: the best plume change misses by about 1.5 % (G1) and 2.0 % (G2), and the best sideways move by about 0.95 % and 1.66 %, over all slides. This is consistent with the PDF. The best-fit plate height is 850 to 851 mm.
- Monte Carlo of the check-run reading with 0.2 % slide scatter gives about 0.44 to 0.77 % for Ta2O5 and 0.35 to 0.65 % for SiO2, consistent with page 3.
- Ran the script's run, scan, fit and validate commands, with changed plate height, mask height, DXF, n and data folder. All worked, and the clearance and crystal warnings fired.
- Script profiles agree with my brute-force calculation to 0.01 % for normal, reversed and rotated outlines.
- Read all three PDF pages as images: legible, and the plots match the text and the data.
- The PDF attached to the email draft is byte-identical to the submitted one. Addressees, slots and factors are correct, and the message says plainly that the email has not been sent.

Inspector 2:

- Built an independent ray-traced cos^n model from the drawing, DXFs and workbook before reading the submission. Got n = 2.29 (G1) and 1.23 (G2), matching the submission.
- Recomputed nonuniformity at all 15 slots with the plate at 850. M1 is best at slot 7 (0.62 %) and M2 at slot 9 (0.32 %). Slot 11 gives 1.43 % and 0.48 %. All match the PDF.
- Checked the height windows: 786.8 to 809.7 mm for M1 and 774.1 to 840 mm for M2. These match the stated room either side.
- Checked tooling factors against measured slide/crystal ratios, excluding the failed-crystal run 26-0810. Got 106.8 % and 153.4 %; they change by no more than about 0.1 point over nearby slots.
- Ran the script's run, scan, fit and validate commands with changed plate height, mask height, DXF and n. They work, and the clearance and crystal warnings fire.
- Compared the model with all 14 runs. RMS residual is 0.14 to 0.21 %, as claimed. The measured nonuniformities quoted on page 2 are correct.
- Checked the blocked fractions (31.5 to 28.7 % at 90 mm, 9.3 to 12.1 % at 370 mm) and the plate height that best fits the August masked runs (about 850 mm). Both are correct.
- Checked sensitivity to radial mask shift. M1 moved 2 mm inward gives 1.14 %, and M2 moved 3 mm either way stays inside 1 %. Matches page 3.
- Simulated 0.2 % slide scatter for the check run. The expected reading ranges on page 3 are reasonable.
- Checked the raise/lower remedy directions, the new-factor formula and the 3.2 and 9.2 Å/s setpoints. All are correct.
- Repeated the gun-fault fits with the plate held at 800. Reproduced the quoted misses over all slides, then repeated them over the clear aperture only (see the mistake reported).
- Checked the draft email: figures match the PDF, the attached PDF is identical to the delivered one, and the addressees are correct.
- Looked at all three page images. Plots and tables are readable and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ta2O5 (G1) plume exponent n is about 2.29 +/- 0.03, from a joint fit of thickness proportional to cos^n(theta)\*cos(theta)/R^2, averaged over rotation, to bare runs 26-0312, 26-0319 and 26-0817 (free scale per run). Residuals are about 0.2 %, the slide repeatability.
   - The work **agrees**
2. SiO2 (G2) plume exponent n is about 1.23 +/- 0.03 (true value 1.25), from bare runs 26-0313, 26-0320 and 26-0818. Residuals are about 0.2 %.
   - The work **agrees**
3. The guns did not change. Bare runs before and after July give the same n within error (G1 about 2.27 and 2.26 before, 2.33 after; G2 about 1.25 and 1.22 before, 1.21 after), and the March-June fits carry over to August with only plate height changed. Raising the plate from 800 to 850 mm opened the mask-to-plate gap from 30 to 80 mm, so each mask's shadow is projected to a different radius (magnified 850/770 instead of 800/770).
   - The work **agrees**
4. With no refit, the model reproduces all masked runs to about 0.2 % rms. Nonuniformity over r = 90-370 mm: Ta2O5 about +/-0.8 % before and +/-2.1 % after (measured 2.0-2.1); SiO2 about +/-0.3 % before (measured about 0.5 with slide noise) and +/-1.3 % after (measured 1.2-1.3).
   - The work **agrees**
5. Move the hangers; no new masks are needed. M1 goes to slot 7 (mask plane 800 mm), predicted Ta2O5 nonuniformity about +/-0.6 %. Slot 6 (795 mm) is nearly equal at +/-0.67 %.
   - The work **agrees**
6. M2 goes to about slot 7 to 9 (800-810 mm), predicted SiO2 nonuniformity about +/-0.3 to 0.4 %. The optimum is flat, so using slot 7 for both masks is equally sound.
   - The work **agrees**
7. Room within the +/-1.0 % limit at plate height 850: M1 slots 5 to 8 (790-805 mm) are safely inside, with slot 4 at about 1.09 % and slot 9 at about 1.0 % (borderline). M2 is inside from about slot 2 (0.94 %) to slot 15 (0.96 %), comfortably so from slot 3 to 14.
   - The work **agrees**
8. Tooling factors at r = 230 mm with the hangers moved: G1 about 107 % (106-107.5) and G2 about 153 % (152.5-154), from thickness per crystal nm over the runs times the model ratio. Moving the hangers changes them by under 0.3 %, so they agree with August masked runs 26-0804/0809 (106.6, 106.1) and 26-0805 (152.9). Run 26-0810 has no valid crystal reading.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
