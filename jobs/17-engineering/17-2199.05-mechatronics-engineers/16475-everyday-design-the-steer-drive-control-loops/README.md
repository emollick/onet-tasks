# Design the steer drive control loops

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16475

> **O\*NET task:** Design advanced electronic control systems for mechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the current, speed and angle control loops for a reach truck's electric steering, then deliver the controller settings, loop diagram and supporting calculation. |
|:---|:---|
| Employer (invented) | Cordray Lift Truck Corporation, Cleveland, OH |
| To hand over | Completed parameter sheet (Excel), control loop diagram (PDF) and loop calculation (PDF) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** George Thibodeaux <g.thibodeaux@cordraylift.com>  
> **To:** Adaeze Nichols <a.nichols@cordraylift.com>  
> **Cc:** Wei Snyder, Emeka Berry  
> **Date:** Thursday, August 20, 2026, 8:14 AM  
> **Subject:** RS-35 steer drive: control loop design for parameter release
>
> Adaeze,
>
> Please complete the control design for the SDU-4 steer drive unit on the RS-35 reach truck. This covers the current, speed and steer angle loops in the SDC-36 controller, including the filtering needed for the drive train resonance. The design must meet every requirement in CRS-2417 Rev C with one parameter set.
>
> Joe Hernandez completed the frequency response tests on truck P3 last week, and both records are attached. Please use them for the speed loop in preference to the calculated stiffness.
>
> I need three items:
>
> 1. **PS-2417, completed (.xlsx).** Fill in every yellow row on the attached form, with the engineering value, the register value and a short basis. Emeka Berry will load the truck directly from this sheet. Please leave the grey rows as they are.
> 2. **Control loop diagram, drawing 84-21760 (PDF, one 11 x 17 sheet).** Show the three loops from steer command to drive unit, with signal units, sample rates, filters, limits, feedback devices and the released values.
> 3. **Loop calculation, LC-2417 (PDF).** Show how each value was obtained, with the open-loop Bode plots for the speed loop in both test conditions, the step and load responses for the angle loop, and the result against each of R1 to R14. Wei Snyder will check the design from this document, so he must be able to follow it without your working files.
>
> Please send all three to Wei and me by end of day Monday, August 24. Emeka has truck P3 reserved on Tuesday morning.
>
> Attached:
> - CRS-2417 Rev C, control requirements
> - PS-2417 draft parameter sheet
> - ME-2417-04, drive train data
> - BSM-90-20 motor data sheet
> - SDC-36 parameter manual, sections 4 to 8
> - Frequency response records TL-26-0713-A and -B
>
> Thank you,
>
> George Thibodeaux  
> Manager, Steering and Motion Controls  
> Cordray Lift Truck Corporation, Cleveland, Ohio

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BSM-90-20\_Motor\_Data\_Sheet.pdf](inputs/BSM-90-20_Motor_Data_Sheet.pdf) · PDF, 99 KB
- [CRS-2417\_RevC\_Steer\_Control\_Requirements.docx](inputs/CRS-2417_RevC_Steer_Control_Requirements.docx) · Word document, 40 KB
- [FRF\_SDU4\_A\_lifted.csv](inputs/FRF_SDU4_A_lifted.csv) · CSV table, 11 KB
- [FRF\_SDU4\_B\_laden\_rolling.csv](inputs/FRF_SDU4_B_laden_rolling.csv) · CSV table, 11 KB
- [ME-2417-04\_SDU4\_Drive\_Train\_Data.xlsx](inputs/ME-2417-04_SDU4_Drive_Train_Data.xlsx) · Excel workbook, 9 KB
- [PS-2417\_Parameter\_Sheet\_DRAFT.xlsx](inputs/PS-2417_Parameter_Sheet_DRAFT.xlsx) · Excel workbook, 10 KB
- [SDC-36\_Parameter\_Manual\_Extract.pdf](inputs/SDC-36_Parameter_Manual_Extract.pdf) · PDF, 108 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [84-21760\_Control\_Loop\_Diagram.pdf](output/84-21760_Control_Loop_Diagram.pdf) · PDF, 71 KB
- [LC-2417\_Loop\_Calculation.pdf](output/LC-2417_Loop_Calculation.pdf) · PDF, 1.6 MB
- [PS-2417\_Parameter\_Sheet\_Rev1.xlsx](output/PS-2417_Parameter_Sheet_Rev1.xlsx) · Excel workbook, 11 KB

84-21760\_Control\_Loop\_Diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="84-21760_Control_Loop_Diagram.pdf, page 1" width="420"></a>

LC-2417\_Loop\_Calculation.pdf (the first 1 of 13 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="LC-2417_Loop_Calculation.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> I've completed the parameter sheet (PS-2417 Rev 1), the control loop diagram (84-21760) and the loop calculation (LC-2417). One parameter set meets R1 to R14 by calculation, but R13 holds only if motor current is removed between moves.
>
> | Requirement | Wheel lifted | Laden, rolling | Limit |
> |---|---|---|---|
> | Speed loop crossover | 18.7 Hz | 18.7 Hz | at least 16 Hz |
> | Speed loop phase margin | 56.4° | 61.2° | at least 50° |
> | Speed loop gain margin | 13.8 dB | 13.7 dB | at least 10 dB |
> | Highest gain from 50 Hz up, mode moved ±6 % | −10.1 dB | −10.0 dB | −6 dB or lower |
> | 5° step, settling time | 0.235 s | 0.234 s | 0.30 s or less |
> | 150 N·m load, deflection | 0.22° | 0.21° | 0.5° or less |
>
> The laden 180° move at 28 V finishes in 2.28 s against the 2.5 s limit. I set the two filters as notches at 91 and 107 Hz, because the resonance is at 96.2 Hz lifted and 102.6 Hz laden.
>
> **Please act on these:**
> 1. **Holding current (R13), before Tuesday's test.** RMS motor torque is 1.68 N·m against 2.2 N·m, using the CRS-2417 assumption of no current at rest.
>    - The SDC-36 manual extract shows no function that removes this current. In simulation it stays on, up to about 82 A peak, and RMS torque rises to 2.7–2.8 N·m.
>    - Please ask Norvane whether firmware 4.12 has a standstill function.
>    - Emeka should record motor current for at least 10 s after one laden 180° move, before any repeated moves.
> 2. **Current limit (P2.04).** Please do not raise it above 103 A peak on the truck. The planetary reducer's 85 N·m peak rating sets this limit.
> 3. **Reducer life.** The laden move loads the planetary reducer to 57–64 N·m for 28 % of the duty, and its continuous rating is 45 N·m. CRS-2417 does not cover this, so the supplier should confirm it.
> 4. **ME-2417-04.** The measured laden stiffness is 724,000 N·m/rad, 11 % above the calculated value and just outside its ±10 % band. The data sheet should be updated.
>
> **For Emeka:** load each filter's coefficients before setting its enable to 1. The grey rows are unchanged.
>
> I dated the documents August 24. The prepared, checked and approved fields are blank for signature. The step times do not include CAN delay. Backlash is also left out, as CRS-2417 directs.
>
> Files are in output/:
> - PS-2417_Parameter_Sheet_Rev1.xlsx
> - 84-21760_Control_Loop_Diagram.pdf
> - LC-2417_Loop_Calculation.pdf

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

- **Nothing**. All settings are filled in, agree across the three documents, and the key ones I recalculated came out right. The understated gearbox torque changes no setting, and the supplier check it prompts is already flagged.
- **Nothing** (counts). The settings are complete, convert correctly and match across all three documents. My own recalculation of the main results agreed. The understated gearbox torque changes nothing: it already exceeds the rating and the supplier check is already requested.
- **Nothing**. All settings are filled in and convert correctly, and my recalculation of the speed loop from the test records matches. The understated gearbox torque leaves the advice unchanged: ask the supplier. Open risks are clearly flagged.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary says gearbox torque during the laden 180° move is 57 to 64 N·m. That covers only the steady-speed part; while accelerating it reaches about 61 to 69 N·m. Either way it exceeds the 45 N·m continuous rating, so the supplier check still stands. *(fact or figure)*

The verdict: The settings are ready to load: recalculating from the test records reproduces the main stability, timing, torque and voltage results, and all limits are met. It openly flags the holding-current and gearbox-life risks. The only slip is a slightly understated gearbox torque range in the summary.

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
| What it does best | One loadable parameter set meets all fourteen requirements using the measured records, with tolerance checks and a calculation the checker can follow. | One parameter set meets all fourteen requirements on the measured data, with margins shown clearly enough for a checker to reproduce them. | One loadable parameter set meets all 14 requirements on the measured data, with every value traceable and tolerance cases checked. |
| What holds it back | The summary understates gearbox torque during acceleration, and the holding-current problem at standstill is flagged but left for others to resolve. | The summary gives gearbox torque only for steady speed, slightly understating the load on the reducer while the drive accelerates. | The summary understates gearbox torque in the laden move by quoting only the steady-speed range, not the higher acceleration figure. |
| Why this grade | All three items are complete, agree with each other and can be used on the truck. It avoids the unit and resonance traps, and warns of motor-heating and gearbox risks that many engineers would miss. | All three documents are complete and agree, and the key stability figures held up when recalculated from the test records. It also warns of motor heating at standstill and gearbox overload, which many engineers would miss. | All three items are complete, consistent and ready to load and check. It also warns that motor current may persist at rest and that the gearbox exceeds its continuous rating, which many engineers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All settings are filled in and agree across the three documents. My recheck of the speed loop against the test records matched. The two known slips change no setting, result or warning, and the open risks are clearly flagged.
- **Nothing** (counts). All settings are filled in and agree across the three documents. My recalculation from the test records confirmed the speed loop results. The two known slips change no setting, and the gear reducer warning still stands.
- **Nothing**. All three documents are complete and agree on the released settings. My recalculation from the test records matched the speed loop results. The two confirmed slips change no setting or conclusion, and the real risks are clearly flagged.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The calculation and message say the gear reducer carries 57 to 64 N·m for 28% of the duty. That range covers only the constant-speed part, about 19%. Over the whole move it is about 54 to 67 N·m, still above the 45 N·m continuous rating. *(fact or figure)*
2. One row of the current loop table is labelled as the data sheet tolerance on winding resistance and inductance. The data sheet gives no such tolerances, so the row is the author's own what-if case. The requirement is met without it. *(fact or figure)*

The verdict: The design is sound: one set of controller settings meets all 14 requirements, the key results hold up when recalculated, and the standstill current risk is clearly flagged. Only two small slips remain: an understated gearbox load range and a mislabelled table row.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | One correct, loadable parameter set meets all fourteen requirements from the measured records, with working a checker can follow and real risks flagged. | One loadable parameter set meets all fourteen requirements with sound margins, and the measured test records reproduce its speed loop results when recalculated. | One parameter set meets all fourteen requirements using the measured truck data, with working a checker can follow and exact values ready to load. |
| What holds it back | The reducer's overload is quoted over the whole move using only its constant-speed range, and one table row cites a data sheet tolerance that doesn't exist. | The gear reducer overload note gives a torque range covering only the constant-speed part of the move, though its conclusion still holds. | The calculation is dense, and the gear reducer overload figure describes only the constant-speed part of the move. |
| Why this grade | All three items are complete and ready to use. My own recalculation of the speed loop matched its figures. It also warns of motor heating at standstill and reducer overload, which many engineers would miss. The slips are harmless. | All three documents are complete, agree with each other and can be used on Tuesday. The numbers check out, and it warns of motor heating and gearbox wear risks that most engineers would miss. | All three items are complete, agree with each other and can be used on the truck. It also warns of motor overheating at rest and gearbox overload, which many engineers would miss. The known slips change no released value. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the motor model from the data sheet: 4 pole pairs, 25 mΩ, 80/62 µH, 6.49/6.51 mWb, 51.2 A pk, ratio 120. All agree.
- Compared PS-2417 with the draft cell by cell: all 30 yellow rows are filled, grey rows are unchanged, and registers equal value × scale within min/max.
- Recalculated both notches from f0, ζn, ζd at 2 kHz: all ten coefficient registers match exactly, with correct signs for the manual's equation.
- Current loop: 536 Hz / 69.0° and 690 Hz / 64.2° reproduced; R1 and R2 are met.
- Speed loop on the raw FRF records: A 18.7 Hz / 56.4° / 13.8 dB and B 18.7 Hz / 61.2° / about 13.6 dB. R5 worst case is −10.1 dB (A) and −10.0 dB (B) with the mode moved ±6 %.
- Fitted the two-inertia model independently: 96.2 Hz and 102.6 Hz, k = 636,000 and 724,000 N·m/rad. Matches.
- Exact sampled speed loop: 57.9° / 15.0 dB (A) and 62.3° / 14.9 dB (B). Matches the independent check in LC-2417.
- Angle loop: 3.50 Hz / 80.1° / 14.6 dB and 3.35 Hz / 78.7° / 15.6 dB. Matches.
- Own multi-rate time simulation: R6 2.281 s; R7 0.235/0.234 s; R9 0.09°; R10 0.22°/0.21° with return in 0.115/0.118 s. All match.
- R11 to R14 recalculated: 3.463 N·m peak, ratio 1.16, gearbox 80.3 N·m, RMS 1.68 N·m, 9.6 V needed against 15.4 V. All match.
- Holding current after the move simulated: about 82 A pk and 2.75 N·m RMS. This supports the R13 warning.
- Appendix B check points: all ten frequencies reproduced from the CSV files.
- Drawing 84-21760: 11 × 17 page, signal path agrees with manual Figure 5-1, values agree with PS-2417, and it is legible with no overlaps.

Inspector 2:

- Refitted both FRF records with a two-inertia model: k = 636,000 and 724,000 N·m/rad, modes 96.2 and 102.6 Hz, inertias as stated. Agrees.
- Current loop recalculated at 80 and 62 µH, 20 and 120 °C: 536 Hz / 69.0° and a lowest margin of 64.2° at 690 Hz. R1 and R2 agree.
- Speed loop recalculated on the measured data from the register values: 18.7 Hz in both conditions, margins within about 0.2° and 0.2 dB, worst gain from 50 Hz up −10.1 dB (A) and −10.0 dB (B) with the ±6 % shift. R3 to R5 agree.
- Notch coefficients recalculated from f0 and ζ, with prewarping at 2 kHz: all ten register values match, signs follow the manual, poles are stable.
- Angle loop recalculated: 3.50 Hz / 80.1° / 14.6 dB (A) and 3.35 Hz / 78.7° / 15.5 dB (B). R8 agrees.
- Wrote an independent multirate time simulation: R6 2.281 s, R7 0.235 / 0.234 s with 0.06° / 0.09° overshoot, R9 0.09°, R10 0.217° / 0.210° with return in 0.115 / 0.118 s. All agree.
- Simulated standstill with Coulomb friction: RMS torque 2.73 N·m, or 2.81 N·m with quantized sensors. The holding-current warning is right.
- Torque, current limit, RMS torque and voltage recalculated: 3.463 N·m, 97.7 to 109 A window, 80.3 N·m, 1.68 N·m, 9.6 V of 15.4 V. R11 to R14 agree.
- Parameter sheet compared cell by cell with the draft: all 30 yellow rows filled, register = value × scale, all in range, grey rows unchanged.
- Drawing 84-21760 checked: one 11 x 17 sheet, signal path matches manual Figure 5-1, table values match PS-2417, all legible.
- All LC-2417 pages viewed: required Bode plots, step and load responses and the R1 to R14 table are present and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Motor model: 4 pole pairs; phase R = 50/2 = 25.0 mOhm (register 2500); phase L = 0.160/2 = 80.0 uH (800); flux linkage about 6.50 mWb (about 6500) from kT or kE; continuous current 36.2 x sqrt2 = 51.2 A pk (512); winding time constant 38 s; gear ratio 20 x 102/17 = 120 (1200). Torque constant is 0.0390 N.m per A peak.
   - The work **agrees**
2. Current loop: with Kpi = L\*wc and Kii = R\*wc, crossover must lie between 500 and about 615 Hz. The upper end is set by 60 deg margin at saturated L of 62 uH and 20 C. Example at 540 Hz: Kpi 0.271 V/A (2714), Kii 84.8 V/(A.s) (848), phase margin 69 deg nominal and 64 deg worst case.
   - The work **agrees**
3. Plant: total inertia at motor 1.98e-4 + 4.48/120^2 = 5.09e-4 kg.m2, confirmed by the records (about 5.14e-4). Measured resonance is about 97 Hz (A) and 103 Hz (B); antiresonance about 60 and 64 Hz.
   - The work **agrees**
4. Speed loop: no single fixed answer. Without a filter the resonance reaches about +11 dB, so a notch near 97-100 Hz is required. Worked example: Kpn 1.64 A/(rad/s), Tn 50 ms, feedback filter 0.25 ms, notch 98 Hz with damping 0.07/1.0 gives crossover about 18 Hz, phase margin at least 51 deg, gain margin at least 15 dB and gain above 50 Hz no more than -7.6 dB, in A and B including +/-6 % mode shift.
   - The work **agrees**
5. Example notch coefficients (98 Hz, 0.07/1.0, 2 kHz, prewarped bilinear): b0 0.783718, b1 -1.462707, b2 0.751160, a1 -1.462707, a2 0.534878; registers 210377755, -392642394, 201637886, -392642394, 143580185. In any valid set b0+b1+b2 = 1+a1+a2 and the signs follow the manual's equation.
   - The work **agrees**
6. Current limit: scrub torque 330/(120 x 0.90 x 0.96) = 3.18 N.m plus about 0.42 N.m to accelerate at 360 deg/s2 gives 3.60 N.m, or 92 A pk. With 10 % margin the minimum is about 102 A; the gearbox limit 85/20 = 4.25 N.m gives a maximum of 108.9 A pk. The range shifts slightly with the chosen acceleration.
   - The work **agrees**
7. Angle loop: no single fixed answer. Worked example Kv 20 1/s, Kff 80 %, 88 deg/s, 360 deg/s2: 180 deg move about 2.2-2.3 s, 5 deg step settles in about 0.20 s with overshoot under 0.05 deg, phase margin about 78 deg, following error about 0.8 deg, 150 N.m load deflects about 0.23 deg and returns within 0.1 deg in about 0.12 s. With no feedforward, following error is about rate/Kv and fails R9 unless Kv is near 60.
   - The work **agrees**
8. Heating and voltage at that example: RMS torque about 1.65 N.m against 2.2 N.m allowed; peak phase voltage needed about 9.7 V against 0.95 x 28/sqrt3 = 15.4 V available. Motor speed is 184 rad/s at 88 deg/s, so the speed command limit belongs between that (with correction room) and the 230 rad/s trip.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
