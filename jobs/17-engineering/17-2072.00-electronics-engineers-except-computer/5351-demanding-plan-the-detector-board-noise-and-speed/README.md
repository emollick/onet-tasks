# Plan the detector board noise and speed upgrade

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 5351

> **O\*NET task:** Plan or develop applications or modifications for electronic properties used in components, products, or systems to improve technical performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan changes to a two-channel optical detector board so a recycling sorter can scan faster with less noise, and say which limits cannot be met. |
|:---|:---|
| Employer (invented) | Roaring Brook Sorting Systems, Inc., Scranton, PA |
| To hand over | Word modification plan, Excel calculation workbook and marked-up schematic PDF |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 38) |
| Left for a person after the AI | **75 minutes**, so 96.7% of a person's time is saved (three judges: 75 minutes, 75 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Samantha Patterson, Detection Electronics  
> **From:** Brenda Chavez, Director, Detection Electronics  
> **Date:** Monday, February 9, 2026  
> **Re:** DB-4417 modification for the Series 8 line rate
>
> Samantha,
>
> We are moving the flake sorter to 4,400 lines per second, on new machines and on the 64 Series 7 machines already out there. The two detector channels have to get faster and quieter at the same time, on the board we have. I need a modification plan I can release to the kit team.
>
> The limits and the rework rules are in DSR-0812. The schematic, BOM, harness drawing, photodiode data, approved parts, Minh's notebook pages and measurements, and the summer head log are in the folder. So is last week's email thread, in which everyone has an answer and no two agree.
>
> By Friday, February 13, send me:
>
> 1. **Modification plan (Word, 8 pages at most).** Page one is for me and Caleb: what we change, what we get, what we don't get, and what you need decided. After that, each channel: what limits it today, what you are changing and why, and the predicted performance against every limit in DSR-0812. Give a plain yes or no, with the reason, to each proposal in the thread and to Minh's two recommendations. Tell Piotr what is behind his clamp faults. Include the rework steps in the order the kit tech should do them.
>
> 2. **Calculation workbook (Excel).** Noise, bandwidth and DC limits for both channels, present and modified. Show that your model matches what Minh measured before you use it to predict anything. Keep the inputs where I can change them and see the result move.
>
> 3. **Marked-up schematic (PDF).** Every change to the board, harness and head in red on one sheet, with part numbers and values.
>
> The plan also needs a table for Malia: what she should read at TP1 to TP4 on a good modified board, dark, at 25 °C, with pass limits, and anything she has to do differently from her usual routine.
>
> If a limit can't be met, say so and tell me what you recommend. I would rather hear it now than from Toledo.
>
> Brenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [APL-02\_extract\_parts.xlsx](inputs/APL-02_extract_parts.xlsx) · Excel workbook, 9 KB
- [DB-4417\_RevD\_BOM.xlsx](inputs/DB-4417_RevD_BOM.xlsx) · Excel workbook, 7 KB
- [DB-4417\_RevD\_schematic.pdf](inputs/DB-4417_RevD_schematic.pdf) · PDF, 51 KB
- [DSR-0812\_RevB\_detector\_requirement.docx](inputs/DSR-0812_RevB_detector_requirement.docx) · Word document, 40 KB
- [Notebook\_EL-57\_pp41-46.pdf](inputs/Notebook_EL-57_pp41-46.pdf) · PDF, 43 KB
- [PD\_characterization\_2025-09.xlsx](inputs/PD_characterization_2025-09.xlsx) · Excel workbook, 12 KB
- [RE\_Detector\_noise\_on\_the\_upgrade\_kit.eml](inputs/RE_Detector_noise_on_the_upgrade_kit.eml) · email, 3 KB
- [W3-2206\_RevC\_harness.pdf](inputs/W3-2206_RevC_harness.pdf) · PDF, 37 KB
- [fleet\_head\_log\_2025-Q3.csv](inputs/fleet_head_log_2025-Q3.csv) · CSV table, 87 KB
- [noise\_spectra\_2025-10-14.csv](inputs/noise_spectra_2025-10-14.csv) · CSV table, 7 KB
- [noise\_vs\_signal\_2025-10-21.csv](inputs/noise_vs_signal_2025-10-21.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DB-4417\_calculations\_Series8.xlsx](output/DB-4417_calculations_Series8.xlsx) · Excel workbook, 1.3 MB
- [DB-4417\_markup\_Series8.pdf](output/DB-4417_markup_Series8.pdf) · PDF, 179 KB
- [DB-4417\_modification\_plan\_Series8.docx](output/DB-4417_modification_plan_Series8.docx) · Word document, 223 KB

DB-4417\_markup\_Series8.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DB-4417_markup_Series8.pdf, page 1" width="420"></a>

DB-4417\_modification\_plan\_Series8.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DB-4417_modification_plan_Series8.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Brenda,
>
> I've done the modification plan (6 pages), the calculation workbook and the marked-up schematic. One kit meets every limit in DSR-0812 except white flake on channel 1.
>
> **What can't be met.** Channel 1 white comes out at 70.6 dB, and DSR-0812 asks for 72 plus 1 dB of margin. The noise is in the 1,550 nm laser, so no board change fixes it. The classifier needs about 62 dB, so I recommend moving the limit to 69 dB and telling Toledo now.
>
> **Predicted at 58.1 °C and the new laser power**
>
> | | Ch 1 today | Ch 1 modified | Ch 2 today | Ch 2 modified |
> |---|---|---|---|---|
> | Bandwidth, MHz | 1.37 | 2.27 | 1.35 | 1.49 |
> | Black SNR, dB | 41.9 | 51.5 | 41.7 | 46.2 |
>
> **The kit**
> - **Op amps:** U-1192 goes in U1 and U-1187 in U2.
> - **Bias:** each photodiode gets its own bias voltage.
> - **Harness:** a new 0.45 m harness with Katherine's bracket. Channel 2 black cannot pass without it.
> - **Board rework:** ten parts swapped and two added, with no track cuts or wire links.
>
> **Piotr's clamp faults** are dark current in the channel 2 photodiode, which doubles every 10 °C. The new bias fixes them.
>
> **Decisions needed**
> 1. Will Caleb accept 69 dB for channel 1 white?
> 2. Do you approve the bracket on all 64 machines? It is about 43 hours of fitting in total.
> 3. Will you release one board first, then the kits? I recommend it, because every modified figure is a prediction. The model does match Minh's bench data closely, including a trial it was not built on.
>
> **Before kits are picked**
> - **Part numbers:** nine resistor and capacitor numbers are marked with an asterisk. I inferred them from the BOM pattern, so Documentation should confirm them.
> - **Channel 2 black margin:** if tolerances and op amp noise all go the wrong way, it falls to 44.7 dB. That meets the 44.5 limit but not the extra 1 dB.
> - **Missing capacitor:** the bench data shows a bypass capacitor at the head that neither drawing shows. The modified board doesn't depend on it, but someone should look when the first head is opened.
> - **Malia:** she must not power a modified board with J1 unplugged, because channel 1 will oscillate. Some of the pass limits in her table are my judgement and are marked so.
> - **Paperwork:** ECN numbers and the new harness drawing are still to be done.
>
> Files are in output/:
> - DB-4417_modification_plan_Series8.docx
> - DB-4417_calculations_Series8.xlsx
> - DB-4417_markup_Series8.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The design, parts, drawing and model are sound and the kit meets every limit it can. But two reasons given to decision-makers are wrong, and one field check would reject good boards on warm machines.
  - Correct the claim that channel 2 black cannot beat 43.1 dB without the bracket; it reaches about 45.4, just short of 45.5. Restate the case in plan, workbook and message. (30 minutes)
  - Rewrite the refusal of Caleb's cooling idea: with better part values it passes without the bracket, so the no must rest on cost, approved parts and the no-detector-change rule. (20 minutes)
  - Give the technician a TP2 power-off limit that changes with head temperature, in the rework steps, test table and drawing, so good boards on warm machines are not rejected. (20 minutes)
  - Replace the first reason given to Piotr: his larger resistor does improve black, but it loses too much bandwidth and overloads the amplifier. (5 minutes)
- **75 minutes** (counts). The design is sound and its model matches the bench measurements. But the director would approve 64 brackets on an overstated shortfall, Caleb gets a false reason, and technicians could reject good boards on warm machines.
  - Correct the claim that channel 2 black reaches only 43.1 dB on the present cable; about 45.4 is possible, so restate the bracket case in the plan, workbook and message. (40 minutes)
  - Replace the technician's fixed −35 mV power-off limit with one that allows for head temperature, in the rework steps, the test table and the drawing. (20 minutes)
  - Rewrite the answer to Caleb on cooling: it could pass without the bracket at about 45.7 dB, so refuse it on cost, approved parts and the no-change rule. (15 minutes)
- **1 hour 30 minutes**. The design, parts, drawing and test plan hold up, and the model matches the bench data. But one field limit would reject good boards, and two reasons given to decision-makers rest on wrong figures.
  - Make the channel 2 power-off voltage limit depend on head temperature, in the fitting steps, test table and drawing, so good boards on warm machines are not rejected. (25 minutes)
  - Correct the claim that channel 2 black reaches only 43.1 dB without the bracket; about 45.4 is possible, a near miss. Restate the bracket case on page one, in the answers and the workbook. (40 minutes)
  - Rewrite the refusal of Caleb's cooling idea: with better part values it passes without the bracket, so the refusal must rest on cost, approved parts and the requirement's fixed photodiodes. (20 minutes)
  - Replace the first reason given to Piotr for refusing the larger resistor with the true ones: lost speed and an overloaded output. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says that with the present long cable, channel 2 black reaches 43.1 dB at best. Better part values in its own workbook give about 45.4 dB, just short of the 45.5 needed. The case for the bracket on 64 machines is overstated. *(fact or figure)*
2. Caleb is told that cooling, with the new op amp and a retuned filter, stops at 42.7 dB on the present cable. Better part values in the same workbook give 45.7 dB, which passes without the bracket. The performance reason for refusing is false. *(fact or figure)*
3. At the machine, the technician must power off if TP2 is below −35 mV, a limit that holds only at 25 °C. Leakage doubles every 10 °C, so a good board on a head above roughly 32 to 37 °C would be rejected. The limit needs temperature scaling. *(reasoning or advice)*
4. Piotr's larger resistor is refused first because 'the noise grows with the signal'. The workbook shows signal up 2.1 times, noise only about 1.2 times, and black improving by nearly 5 dB. The valid reasons are lost bandwidth and clipping. *(reasoning or advice)*

Slips that would do no harm:

1. The cover message says nine part numbers are marked with an asterisk for checking. The plan and the drawing both mark eight. *(fact or figure)*

The verdict: The modification is sound: the model matches the bench data and the kit meets every limit except one, openly declared. But the plan understates what the alternatives to the bracket can achieve, and one power-off limit would reject good boards on warm machines.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | One buildable kit, modelled closely against bench data, meets every limit but one, and that failure is stated up front with a recommendation. | One buildable kit, backed by a live model that matches the bench data, with the single unmet limit stated plainly on page one. | It gives one buildable kit, backed by a model that matches the bench data, and openly says channel 1 white cannot be met. |
| What holds it back | The field power-off limit at TP2 ignores head temperature, and the cases against cooling and the long cable are overstated. | It overstates the case for the bracket and against cooling, because the long-cable alternatives were not fully optimised before being called impossible. | It overstates how badly the long cable and cooling options fail, and gives the field technician a power-off limit valid only at 25 °C. |
| Why this grade | The design works, follows the rework rules and catches the traps in the files. The mistakes weaken some arguments and one field check, but the kit and main decisions stand, and a first-board trial comes before release. | The design is sound, follows the rework rules and catches traps in the files, such as the wrong harness length. Two rejected alternatives are undersold and one field limit needs temperature scaling, but the recommended kit still stands. | The design is sound, meets every limit but one, and avoids the traps in the files. Some reasons for rejecting alternatives are wrong and one field limit needs temperature correction, but the recommended kit still stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent TIA, filter and noise model in Python: reproduces Rev D bandwidth, overshoot, dark noise and K/N/W SNR, plus trial A. Agrees with the plan's modified figures for both channels within about 0.1 dB and 0.01 MHz.
- DC limits (glint peak, dark clamp with 36 µA bias, worst diode at 58.1 °C, rail currents): recalculated, all correct.
- Design temperature: the 85 °C power-up rows are correctly left out. 54.1 + 4 = 58.1 °C is right.
- Fleet log claims (1,370 fault hours, 63 of 154 Modesto evening readings, faults from 43 °C): confirmed.
- Laser noise fit and the channel 1 white ceiling (71.9 dB, −137.9 dBc/Hz needed): confirmed.
- Workbook live test: changed R1, R2, R11 and cable pF/m and recalculated in LibreOffice. Summary moved correctly.
- Mark-up against change list, harness crossover and J1/TB1 wiring: consistent. D1 gets +5 V, D2 gets 0.50 V. All parts are SOIC-8 or held values in APL-02.
- 'Best possible' and proposal cases re-run with other held parts in the submitted workbook: two 'best' claims are beaten.
- TP2 pass limit checked against head temperatures in the fleet log: the limit only works near 25 °C.

Inspector 2:

- Built my own noise and bandwidth model (TIA plus MFB filter). It matches the workbook for Rev D, Trial A and both modified channels: BW 2.28 / 1.50 MHz, K SNR 51.5 / 46.2 dB, ch 1 W 70.6 dB.
- Checked the design temperature against the fleet log: maximum 54.1 °C once the three 85.0 °C power-up rows are excluded, so 58.1 °C is correct.
- Checked the fault figures in the log: 1,370 h, all six machines, Modesto 63 of 154 evening readings, onset 43.1 to 47.1 °C. All correct.
- Recalculated the DC limits: peaks 2.97 V and 2.94 V, dark offsets 0.545 V and 0.211 V, head temperature for a fault 73 °C. All correct.
- Recalculated the workbook in LibreOffice after changing R11, harness length, R1, U2 and design temperature. Results move as expected and there are no formula errors.
- Compared the mark-up with the change list, BOM and harness drawing. Values, K1/K2 crossover and LK1 removal agree. Nothing on the sheet is unreadable.
- Searched channel 2 component values at the 1.40 m harness, then entered the best ones in the submitted workbook. Results beat the stated 'best' figures, both with and without cooling.
- Checked the TP2 dark limit against the PD-2110 I-V data at 25, 35 and 45 °C. The limit only holds near 25 °C.
- Counted the asterisked part numbers: eight in the plan and eight on the mark-up. The message says nine.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. U1 = U-1192, R1 = 16.2k, C1 = 2.2 pF, C3/C4 = 150/33 pF, D1 bias about 4.8 V from +5VA through R15 = 1.00k with C15 = 10 uF. U2 = U-1187, R2 = 68.1k, C2 = 1.0 pF, C5/C6 = 200/43 pF, D2 bias 1.0 V (R11 = 750 ohm with R10 = 3.01k: 5 x 750/3760 = 0.997 V). Harness 0.45 m with bracket K-3391. LK1 removed; pin 5 (VB, 1.0 V) to K2, pin 6 (VB2, about 5 V) to K1. No track cuts. U3 and U4 stay. Rail current rises about 6 mA from 79 and 74 mA, under 100 mA.
   - The work **differs, and the work is right**: Same op amps, harness and split bias; other resistor, capacitor and bias values still meet every limit except channel 1 white.
2. METHOD. Input capacitance = photodiode at bias + 96 pF/m x length + 14 pF board + op amp input. Present: channel 1 480+134+14+3.5 = 632 pF; channel 2 46.5+134+14+3.5 = 198 pF. Modified: channel 1 about 330+43+14+3.7 = 391 pF; channel 2 about 57+43+14+5.2 = 119 pF. Noise: en times noise gain, in, resistor, dark shot, signal shot, laser intensity noise and 110 uV ADC noise, each integrated through amplifier and filter. The capacitance term grows as bandwidth to the power 1.5, not as the square root.
   - The work **agrees**
3. PRESENT BOARD, 25 C: channel 1 K/N/W = 38.3/56.5/67.4 dB, 1.38 MHz. Channel 2 = 40.1/54.1/65.1 dB, 1.36 MHz. With 0.60 m the model would give 39.5 and 44.3 dB for K, so channel 2 exposes the error. Laser intensity noise from fitting noise squared against signal: channel 1 about -135 dB/Hz, channel 2 about -136 to -137.
   - The work **agrees**
4. DESIGN TEMPERATURE: 54.1 + 4 = 58.1 C. The three 85.0 C readings carry the note power-up and are the sensor default.
   - The work **agrees**
5. PREDICTED AT 58 C:<br>Channel 1: K 51.9 (limit 50, 51 with margin), N 67.4 (64), W 70.8 (72, NOT MET). 2.10 MHz, overshoot 4%, 8 MHz attenuation about 28 dB. K noise 9.9 nA: en 5.6, in 3.8, R 1.6, ADC 6.8, shot 1.7, laser 1.0.<br>Channel 2: K 46.1 (limit 44.5, 45.5 with margin), N 59.8 (57), W 69.3 (66). 1.44 MHz, overshoot 3%, attenuation over 35 dB. K noise 5.9 nA: en 5.4, dark 1.6, ADC 1.6, R 0.6, shot 0.8.
   - The work **agrees**
6. WHITE CEILING, channel 1: 130.5 uA with only laser noise and shot noise at 2.1-2.25 MHz noise bandwidth gives 71.2-71.5 dB. A 0.40% step at five times noise needs SNR 1,250 = 61.9 dB, so the recommended relaxed limit of about 69-70 dB still leaves ample room.
   - The work **agrees**
7. DC. Channel 1 peak 87 x 1.5 x 1.5 = 195.8 uA; at 16.2k = 3.17 V against 3.3 V. Dark offset +0.31 V typical, 0.58 V maximum (bias current flows into the pin, so TP1 goes positive). Channel 2 peak 36 uA plus about 6.7 uA dark; at 68.1k = 2.9 V. Dark offset at 58 C about 0.46 V worst unit (2110-2511-009), 0.034 V typical at 25 C, negative. At the present 2 V and 100k an average unit would give about 1.5 V at 58 C.
   - The work **agrees**
8. ALTERNATIVES SEEN BY SEARCH over parts, resistor, bias, length and capacitors:<br>Channel 1, best K with bandwidth and DC limits met: U-1192 50.5 to 52.7 dB; U-1187 at most 43.9; U-1104 at most 42.6. D1 at 8 V from +12 V adds only about 0.5 dB over 5 V and needs roughly 70-80 dB of ripple filtering (1k and 10 uF gives about 86 dB in theory), so 5 V from the quiet rail is the better choice but a well filtered 8 V is acceptable. 10 V leaves no margin to the D1 rating.<br>Channel 2: U-1187 with 0.45 m gives 45.7-46.6 dB for bias 0.5 to 1.5 V; with 1.40 m at most 42.3. U-1192 at most 43.8. U-1104 at most 44.9, which clears 44.5 but not the 1 dB margin.<br>One shared bias for both diodes fails: at 1 V channel 1 K is 50.0 dB and at 1.5 V 50.6 dB, short of 51.
   - The work **differs, and the work is wrong**: Plan says 43.1 dB best at 1.40 m, answer says 42.3; the workbook itself reaches 45.4. Both understate.
9. PROPOSALS. Piotr 47k: no. Caleb coolers: no; they would stop the clamp faults but so does 1 V bias for almost nothing, and SNR gain is about 0.1 dB in channel 1 and 0.3 dB in channel 2. Malia U-1187 in both: no for U1, yes for U2. Malia 10 V on both: no. Katherine bracket: yes. Minh U-1187 in both: no for U1, yes for U2. Minh no bipolar: no for channel 1, right for channel 2.
   - The work **agrees**
10. Other values are acceptable when the worker's own numbers satisfy every limit above. Hand formulas instead of a full frequency sweep are acceptable if they match the present board within about 1 dB.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Harness length. Schematic Rev D says 0.60 m; harness drawing Rev C (2023) says 1.40 m. The noise spectra and target data only fit 1.40 m. A professional uses the measurement to settle it.
- Trial evidence points the wrong way. Notebook p.44 makes U-1187 look right for both channels and p.45 says bipolar parts are ruled out. Trial B was done in channel 2 with a 100k resistor. Channel 1 has a large capacitance, large signal and small resistor, so the bipolar part is clearly best there, while the FET part is right for channel 2.
- Bias needs to go opposite ways. D1 benefits from more bias, D2 (extended InGaAs) needs less because dark current at high temperature uses up the clamp range. The photodiode data, head log, DSR-0812 and schematic have to be combined. The same cause explains the field clamp faults.
- Shared cathodes. The schematic does not show LK1; only the harness drawing does. The spare bias pads feed +5VA to pin 6 and the spare wire is white, taped back near K2. Joining it to K2 would put 5 V on a 2.5 V part. The wires must be crossed so pin 6 feeds D1.
- White class limit in channel 1 is above the laser noise ceiling. Doubling bandwidth makes it worse whatever the board does. The target data give the laser noise; DSR-0812 gives the step size that supports relaxing the limit.
- Decompensated op amp and the usual bench routine. Malia unplugs J1 first. With the harness off, U-1192 has too little noise gain to be stable. The files give the part limit, the stray capacitance and the routine; the stability rule is professional knowledge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Rejects cooling both detectors and raising R1 to 47k, using the real noise cause. | Says the dominant noise today is op amp voltage noise acting on total input capacitance (rises with frequency), about 31 of 31.6 nA rms in channel 1 and 9.4 of 9.5 nA in channel 2. Cooling therefore gains almost nothing (under about 0.5 dB on either channel). R1 = 47k clips at 45 mW (about 6 V on white average) and cuts bandwidth below 1 MHz. Both answers are a plain no with numbers. |
| c2 | 8 | Model of the present board matches measurements, using the 1.40 m harness, not 0.60 m. | Uses 1.40 m (harness drawing Rev C, about 134 pF), not the schematic note of 0.60 m. Total input capacitance about 630 pF in channel 1 (accept 600-660) and about 200 pF in channel 2 (accept 185-215). Compares with measured values: K class 38.3 dB and 1.38 MHz (channel 1), about 40.1 dB and 1.36 MHz (channel 2), agreeing within about 1 dB and 10%. |
| c3 | 10 | Chooses bipolar U-1192 for U1 and overturns the notebook conclusion against bipolar parts. | U1 = U-1192. Explains that with about 380 pF or more at the input, 0.85 nV/√Hz beats the FET part by about 9-11 dB at the new bandwidth (U-1187 reaches only about 41-44 dB for K against 50 required). Explains that Trial B failed because 19 µA flowed through 100k in channel 2, which does not apply at about 16k in channel 1. |
| c4 | 7 | Chooses FET part U-1187 for U2, a different op amp from channel 1, with reasons. | U2 = U-1187. Shows why U-1192 is wrong here: 36 µA maximum bias current and the ±0.60 V clamp limit R2 to about 16.7k, where ADC noise (110 µV) dominates and K class reaches only about 43-44 dB, short of 45.5 dB. Keeping U-1104 gives at best about 45 dB, also short. |
| c5 | 8 | R1 is reduced to about 15-16.5 kΩ, satisfying both signal peak and dark clamp. | R1 between 14.7k and 16.5k. Both limits shown: peak current 87 × 1.5 (laser) × 1.5 (glint) = 196 µA, against 3.3 V swing gives R1 ≤ 16.9k; U-1192 maximum bias 36 µA against the 0.60 V clamp gives R1 ≤ 16.7k. Notes that lower R1 is not free because ADC noise grows in input terms, so the value stays near the top. |
| c6 | 10 | Traces channel 2 clamp faults to dark current at 2 V bias and lowers D2 bias. | Explains that D2 dark current about doubles every 10 °C, so at 2 V bias through 100k the offset passes 0.60 V at about 43-46 °C head temperature, matching the log (the 2021 change from 82.5k made it worse). Sets D2 bias to about 1 V (accept 0.5-1.25 V, or 1.5 V with R2 of about 40k). Shows worst unit at about 58 °C near 6.5-7 µA at 1 V, under 0.60 V with the chosen R2 (up to about 80k). |
| c7 | 5 | Bench table gives correct dark readings at 25 °C for the modified board, with limits. | For R1 = 16.2k: TP1 about +0.31 V DC, positive, limit about +0.58 V. For R2 = 68.1k and 1 V bias: TP2 about -0.03 V, limit about -0.05 V. TP3 and TP4 near 0 V after the clamp, with dark noise about 110 µV and 370 µV rms at the pin (about 155 and 385 µV in ADC data). Values scale with the worker's own R1, R2; accept noise within 20%. |
| c8 | 9 | Separates the two detector biases correctly through board, harness and head link LK1. | D1 goes to about 3-9 V and D2 to about 1 V on separate feeds. Removes link LK1 in the head, which ties both cathodes. Wires so D2 never sees more than 2.5 V: for example R15 1k and C15 10 µF fitted, feeding +5VA on pin 6, with the pin 6 wire to K1 (D1) and the pin 5 wire moved to K2 (D2), R11 changed to about 750 Ω. If D1 is fed from +12 V, heavy filtering of the 62 mV, 340 kHz ripple is shown. Rejects 10 V on both. |
| c9 | 5 | Recommends bracket K-3391 and the 0.45 m harness, justified mainly by channel 2. | Adopts 0.45 m and shows its value: about 4 dB in channel 2, where 1.40 m cannot meet the limit (about 42 dB against 45.5 dB), and only about 0.5-0.8 dB in channel 1. |
| c10 | 6 | Feedback and filter capacitors are changed so both channels meet bandwidth, overshoot and 8 MHz attenuation. | Filter capacitors C3-C6 reduced and C1 reduced from 4.7 pF, with the amplifier and filter combined. Channel 1 result 2.0-2.4 MHz, channel 2 1.4-1.7 MHz, overshoot at or below 8%, attenuation at 8 MHz at least 24 dB. Example: C1 2.2 pF, C3/C4 150/33 pF; C2 1.0 pF, C5/C6 200/43 pF gives 2.1 and 1.44 MHz, about 4% and 3%, about 28 and 37-41 dB. |
| c11 | 6 | Predicted K and N class SNR are correct for the chosen design and clear limits. | At about 58 °C (54.1 logged plus 4; the 85.0 °C power-up readings ignored): K about 52 dB and N about 67 dB in channel 1; K about 46 dB and N about 60 dB in channel 2. Accept within ±1 dB of these, or of the correct value for a different valid design. |
| c12 | 9 | States channel 1 white class cannot reach 72 dB with any front end and recommends a way forward. | Predicts about 71 dB (accept 70-71.5). Shows laser intensity noise (about -135 dB/Hz from the target data) plus shot noise sets a ceiling near 71 dB at 2 MHz even with a perfect amplifier. Recommends a definite action, such as relaxing the limit: the classifier needs only about 62 dB for a 0.40% step at five times noise. May add laser reference normalization as later work, not in this kit. |
| c13 | 5 | Warns that the modified channel 1 must not be powered with J1 unplugged. | Explains U-1192 needs a noise gain of at least 12. With the harness off, only about 18 pF remains, so noise gain is about 1 + 18/2.35 = 8.5 and it may oscillate. Changes Malia's routine: skip the open-J1 reading, or fit a dummy capacitor of a few hundred pF in place of the harness. |
| c14 | 6 | Red mark-up is complete, legible and agrees exactly with the plan and workbook. | One sheet showing in red, with values and part numbers: U1, U2, R1, R2, C1, C2, C3-C6, bias parts, harness length and wiring, and LK1 removal. A technician could build from it. Every value matches the plan and workbook. |

Fatal mistakes:

- The modification puts more than 2.5 V reverse bias on photodiode D2 (PD-2110), which can destroy it on every machine.
- The plan releases a board that clips on channel 1 peaks at 45 mW or faults its dark clamp at design temperature (for example R1 kept at 22k or higher, or U-1192 fitted with a feedback resistor far above 16.7k).
- The plan tells management that every limit, including 72 dB for white on channel 1, is met.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
