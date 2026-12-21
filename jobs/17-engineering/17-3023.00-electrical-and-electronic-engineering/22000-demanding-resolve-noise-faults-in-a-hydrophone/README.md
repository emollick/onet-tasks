# Resolve noise faults in a hydrophone recorder front end

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22000

> **O\*NET task:** Interpret test information to resolve design-related problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from bench and sea test data why a seabed sound recorder is noisy, and specify the component and firmware changes that fix it. |
|:---|:---|
| Employer (invented) | Kaiwi Acoustics LLC, Honolulu, HI |
| To hand over | Word report with a one-page rework sheet at the back, and an Excel workbook with live formulas |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Jesse Evans  
> **From:** Teresa Sorensen, Kaiwi Acoustics LLC  
> **Date:** Monday, 8 June 2026  
> **Re:** KR-2 Rev C front end: what the tests are telling us, and what we change
>
> Aloha Jesse,
>
> I hope Maui was restful and that the ulua cooperated. I'm very glad you're back, because this one needs you.
>
> The twelve KR-2 recorders for Grace Grant's reef program are built, and the Rev C front end isn't there yet. The low end is too noisy, and most of the boards have a whistle in the record that moves around. Malia spent the last week of May on the bench and did a lovely, careful job. Her log and the PSD exports are in the folder, with her summary, Zachary's note on the buck clock, the schematic, data sheet pages, Grace's spec and the data from the May trial at Maili. Malia and Zachary each have a fix in mind. Please weigh those up along with anything else you see.
>
> What I need from you by Friday:
>
> 1. **A report to me in Word**, six pages or so with the plots that matter. Tell me what is causing each problem and how the tests show it, what we change, and why that and not the other things on the table. Give me the figure you expect for a reworked recorder against every line in Section 4 of the spec, and what I should be saying to Grace when she visits on the 24th.
> 2. **A one-page rework sheet** at the back of the report that Malia and Zachary can work from: each part by reference, old value, new value, any firmware settings, and the checks to run on the first board before we touch the other eleven.
> 3. **An Excel workbook** with your calculations, formulas live, so I can change a value and see what happens.
>
> Some limits. The boards are made and there's no time or money for another spin, so we can change values on pads that are already there, and firmware, and that's all. Parts have to come from the drawer (Malia's count is in the folder). Rework starts Monday the 15th. Until I hear from you nobody touches a soldering iron.
>
> Take the time you need with it. I'd rather have it right than early, and I trust your judgment on this completely. There's haupia in the fridge with your name on it.
>
> Mahalo,  
> Teresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [529\_malia\_bench\_summary.eml](inputs/529_malia_bench_summary.eml) · email, 2 KB
- [602\_zachary\_sync\_clock.eml](inputs/602_zachary_sync_clock.eml) · email, 1 KB
- [KR2\_AFE\_RevC\_bench\_log.xlsx](inputs/KR2_AFE_RevC_bench_log.xlsx) · Excel workbook, 12 KB
- [KR2\_AFE\_RevC\_schematic.pdf](inputs/KR2_AFE_RevC_schematic.pdf) · PDF, 46 KB
- [KR2\_datasheet\_extracts.pdf](inputs/KR2_datasheet_extracts.pdf) · PDF, 89 KB
- [LMSC-PS-014\_rev2\_recorder\_spec.docx](inputs/LMSC-PS-014_rev2_recorder_spec.docx) · Word document, 38 KB
- [field\_trial\_ambient\_percentiles.csv](inputs/field_trial_ambient_percentiles.csv) · CSV table, 1 KB
- [field\_trial\_pressure\_bursts.csv](inputs/field_trial_pressure_bursts.csv) · CSV table, 855 KB
- [noise\_psd\_2026-05-28.csv](inputs/noise_psd_2026-05-28.csv) · CSV table, 1.3 MB
- [parts\_on\_hand\_2026-06-05.xlsx](inputs/parts_on_hand_2026-06-05.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KR2\_RevC\_rework\_calcs.xlsx](output/KR2_RevC_rework_calcs.xlsx) · Excel workbook, 915 KB
- [KR2\_RevC\_rework\_report.docx](output/KR2_RevC_rework_report.docx) · Word document, 552 KB

KR2\_RevC\_rework\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KR2_RevC_rework_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KR2_RevC_rework_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Aloha Teresa,
>
> The report (five pages, with the one-page rework sheet at the back) and the workbook are done. I recommend releasing the rework for Monday, SN04 first, with the other eleven waiting until it passes. These figures are calculated. The noise model matches Malia's runs to 0.1 dB from 100 Hz up and 0.4 dB at 20 Hz, but no board has run with all the changes yet.
>
> **What's wrong**
> - **Low end:** this is thermal noise from R3. At 2.20M it is too small for the hydrophone.
> - **Whistle:** the 12th harmonic of the buck lands beside the ADC's 6.144 MHz sampling rate. That sum predicts the line on all eight noisy boards to within 0.05 kHz. The four "clean" boards have it too, above the top of the record. It isn't assembly, so no reflow.
>
> **What we change on every board, all from the drawer**
>
> | Item | New value |
> |---|---|
> | R3 | 10.0M |
> | R5 | 1.50k |
> | R31 | 59.0k |
> | R33 | 0 Ω fitted |
> | Buck clock | core clock ÷ 128 (500 kHz) |
> | Header sensitivity | about −176.2, set per unit |
>
> **Why not the two fixes as proposed**
> - **Malia's 100M:** it would clip in winter swell, and would already have clipped in 16 of the 24 wave bursts from May.
> - **Zachary's 512 kHz:** it moves the whistle to somewhere below 340 Hz, where her SN09 run shows it at 130 Hz and just as loud. His other route, through PA12, is sound and is our fallback.
>
> **Where we stand on the spec:** I expect every line to be met except self-noise at 100 Hz, at 35.2 dB against a limit of 32. No part we can fit gets there, because the hydrophone element and U1 alone come to 33. Line 4.4 (response) I can show for the electronics only.
>
> **What I need from you**
> 1. Release the rework sheet.
> 2. Agree to ask Grace for a deviation to 36 dB at 100 Hz. The quiet level at Maili in May was 23 dB above that. A draft is in the report; please hold it until SN04's results are in, by about the 17th.
> 3. Get the bell jar back, for a run with the real element.
> 4. Ask Pali for a response curve to 40 kHz. Their sheet's ±1 dB is looser than line 4.4 allows.
>
> **Two margins to watch:** battery life comes to about 126 days against 120, based on one board's current. The swell test has never been run on any board, so it is check 7 on the sheet.
>
> Mahalo for the haupia.
>
> Files are in output/:
> - KR2_RevC_rework_report.docx
> - KR2_RevC_rework_calcs.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The diagnosis, chosen parts, rework sheet and advice for Grace hold up against the test data and data sheets. The known slips affect only clock settings nobody proposes, or side remarks, and would not change the rework.
- **Nothing** (the middle answer). The diagnosis, chosen parts, clock setting, rework sheet and advice for Grace hold up against the test data. The known slips do not change any of them; the battery sheet itself still flags a failing setting correctly.
- **Nothing**. The diagnosis, chosen parts and one-page rework sheet match the test records, data sheets and parts count. The confirmed faults are in side checks and one supporting figure; none changes what gets fitted, tested or told to Grace.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Make the Summary's worst-case battery figure the lower of the live estimate and the fixed measurement, so its OK/NO responds, then reword the note and test a faster clock.
- **10 minutes** (counts). Make the Summary's worst-case battery life use the lower of the fixed measurement and the live figure, correct the note beside it, then test with a faster clock and reset.
- **10 minutes**. Make the Summary's battery verdict use the lower of the measured and live calculated days, reword its note, then try a faster clock to confirm it says NO.

### Confirmed mistakes

Mistakes that matter:

1. The workbook's Summary page always says battery life is OK, because it tests a fixed measurement. Set a faster clock and expected life drops to 110 days against the required 120, yet it still says OK. It should test the live figure. *(does not work)*

Slips that would do no harm:

1. The report says that in the winter sea the 100M option would clip 41 to 57 % of the time. The figure is about right, but the workbook, which was meant to hold the live calculations, does not contain it. *(missing)*
2. The workbook's check that the regulator will lock to its clock omits a data sheet limit: the clock may be at most twice the natural frequency. A setting 2.47 times higher still shows OK. The chosen setting is within the limit. *(does not work)*
3. The report says the nearest clock harmonic is 144 kHz from the converter's sampling rate. The 37th harmonic is only 68 kHz from a multiple of that rate, as the workbook shows. The filter still removes it, so the choice stands. *(fact or figure)*

The verdict: The diagnosis, chosen parts, predicted figures and one-page rework sheet are sound and match the bench data, and the report is open about what is unproven. The main fault is a workbook summary that keeps saying battery life is fine when a changed clock setting makes it fail.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the true cause of both faults, shows why each colleague's fix would fail, and picks drawer parts that work in winter swell. | It traces both faults to proven causes and picks drawer parts that cut the noise without letting winter swell overload the amplifier. | It finds the true cause of both faults, rejects both tempting fixes with evidence, and picks drawer parts that balance noise against winter swell. |
| What holds it back | The workbook's Summary page keeps saying battery life is OK when a changed clock setting would push it below the required 120 days. | The workbook's Summary always passes battery life, so someone trying a faster clock would be wrongly told it meets 120 days. | The workbook's battery line tests a fixed measurement, so it still says OK when a faster clock drops life below 120 days. |
| Why this grade | The diagnosis and chosen parts are right, the one missed limit is admitted with a draft letter, and the rework sheet is ready for the bench. The battery check flaw does not affect the recommended settings. | Both diagnoses match the bench data, the chosen parts work, and the one unmet limit is admitted with a draft request to the client. The workbook's battery check is faulty but does not affect the recommended fix. | The diagnosis, chosen parts and one-page rework sheet are sound and ready to use, and it admits the one limit that cannot be met. The workbook's faulty battery check does not affect the recommended settings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the noise model independently (R3, element loss, U1, R1, R4||R5, U2, U3): rework comes to 45.2 / 35.2 / 29.9 / 29.3 dB at 20 Hz / 100 Hz / 1 kHz / 10 kHz, which agrees with the report
- Re-read the PSD export for R01 to R09: R03 is 5.9 dB above R02 at 100 Hz, and R04 is 0.6 and 1.0 dB above R02 at 100 and 300 Hz, as stated
- Element loss plus U1 alone gives 33.0 dB at 100 Hz, so the claim that no fit gets under 32 dB holds
- Recomputed overload at 12 kPa, 9 s plus 170 dB: 1.82 V with the rework and 14.6 V with 100M. Only R3 = 10.0M with R5 of 1.74k, 1.50k or 1.21k passes, as in Table 2
- Replayed the 24 May bursts: 16 clip with 100M, and scaled to 12 kPa they clip about 41 to 56 % of the time, in line with the report
- 12th harmonic against 6.144 MHz: all eight noisy boards agree within 0.05 kHz, and the four 'clean' boards fall above 48 kHz
- Integrated the whistle: about 56 dB re 1 uPa rms on SN04 and about 55 dB at 130 Hz on R08, as stated
- 500 kHz SYNC: nearest harmonic 144 kHz away, none in band up to the 85th. R31 = 59.0k gives 431 kHz, 13.7 % below SYNC
- Endurance: 64.6 Ah at 21.4 / 23.7 / 54.8 mA gives 125.8 / 113.6 / 49 days, correct
- Header values by element serial, drawer counts, sizes, old values, dates and spec quotations all match inputs/
- Rework sheet expected readings (gain, noise on dummy and PT-38, swell drive, TP3 voltage, current limit) recomputed and correct
- Recalculated the workbook in LibreOffice: no errors, and stored values match
- Changed the yellow inputs (R3, R5, R31, divider, clock source, header) and watched Summary: most verdicts respond, but the endurance verdict does not
- Looked at all report page images: plots match the text and the rework sheet fits one page

Inspector 2:

- Rebuilt the noise budget independently (R3, element loss, U1, R1, R4||R5, U2, U3): 45.2 / 35.2 / 30.0 / 29.3 dB for the rework and 38.3 dB as built at 100 Hz. All match.
- Compared the model with the R01-R04 and R07 PSD data: within 0.1 dB from 100 Hz up, 0.4 dB at 20 Hz, as claimed
- Checked the 12 x buck minus 6144 kHz sum on all twelve boards: the eight noisy boards agree within 0.05 kHz and the four clean boards fall above 48 kHz. Correct.
- Integrated the line level from the PSDs: SN04 56 dB, and SN09 at 130 Hz 55 dB. Both match.
- Swell overload at 12 kPa, 9 s plus 170 dB: 1.82 V with the rework and 14.6 V with 100M. Both match.
- Replayed the 24 May pressure bursts: about 16 clip with 100M, and 41-57 % of the time is clipped when scaled to 12 kPa. Matches the report.
- R31 / SYNC: 431 kHz free-run, 12.97 % below SYNC on SN06, and a +8 % part still locks. Correct.
- Endurance: 130.7, 125.8, 113.6 and 49 days, with a 22.4 mA ceiling. Correct.
- Rework sheet: old and new values, sizes, drawer counts, gain -22.17 dBFS, swell 1.79 V, dummy limits and per-element header values all check
- Recalculated the workbook with changed yellow cells (R3, R5, R31, divider, clock source): noise, overload, line and header rows respond. The endurance verdict does not.
- Looked at all six report pages: readable, rework sheet fits one page, figures match the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Conversions. Pressure noise (dB re 1 µPa²/Hz) = PSD (dBFS/Hz) + 174.0 for the as-built boards: full scale 2.00 Vrms = +6.0 dBV, gain 10.05 x 2.00 = 26.1 dB, sensitivity -194.0.
   - The work **agrees**
2. As-built noise at 20 Hz, 100 Hz, 1 kHz, 10 kHz. Limits 47 / 32 / 31 / 30. R01 short: 33.4 / 30.2 / 29.0 / 28.8. R02 10 nF: 49.7 / 37.7 / 29.2 / 28.8. R03 4.7 nF: 54.6 / 43.6 / 30.0 / 28.8. R04 hydrophone: 49.8 / 38.3 / 29.8 / 28.9. R07 100M with 10 nF: 36.3 / 30.7 / 29.0 / 28.8. Band averages; a worker may be up to 0.5 dB different. At 20 Hz, allowing for the as-built high-pass roll-off adds about 0.6 dB (calculated 50.8 to 50.9 as built).
   - The work **agrees**
3. Noise model referred to the input, 25 C. (1) R3 thermal current √(4kT/R3) times 1/(2πfC), C = 10.2 nF. (2) Dielectric loss √(4kT·tan δ/(2πfC)). (3) U1: 9.0 / 5.7 / 4.6 / 4.5 nV/√Hz. (4) R1 1.3 and R4 in parallel with R5 1.8 nV/√Hz. (5) U2 26 and ADC 36 nV/√Hz combined (44.4) divided by total gain. For 10M and 1.50k at 100 Hz: 6.3, 6.8, 5.7, 1.3, 1.8, 2.9; total 11.4 nV/√Hz = 35.2 dB. Loss alone is 30.7 dB. With R3 infinite the total is about 33.5 dB, so 32 cannot be met.
   - The work **agrees**
4. Predicted with the hydrophone, R3 = 10M (20 / 100 / 1k / 10k): R5 1.21k: 45.2 / 35.3 / 30.3 / 29.7. 1.50k: 45.2 / 35.2 / 30.0 / 29.3. 1.74k: 45.2 / 35.1 / 29.8 / 29.0. 2.00k: 45.2 / 35.1 / 29.6 / 28.9. 1.00k: 45.3 / 35.4 / 30.7 / 30.2 (fails 10 kHz). R3 = 4.7M gives about 47.9 at 20 Hz (fails). 22M gives about 43 and 34.3 to 34.7: under 1 dB gained at 100 Hz, and it overloads.
   - The work **agrees**
5. Overload. 12 kPa = 1.2e10 µPa x 2.0e-10 V/µPa = 2.39 V peak. High-pass corner 1/(2π·R3·10.2 nF): 7.1 Hz (2.2M), 1.56 Hz (10M), 0.71 Hz (22M), 0.16 Hz (100M). Worst case is the 9 s period, 0.111 Hz. 170 dB signal = 0.063 V peak at the input. Sum at TP3 (wave + signal): as built 0.38 + 0.63 = 1.01 V. 10M with 2.00k: 1.71 + 0.63 = 2.34 V, no margin. 10M with 1.74k: 1.51 + 0.56 = 2.07 V. 1.50k: 1.32 + 0.49 = 1.82 V. 1.21k: 1.10 + 0.41 = 1.51 V. 22M: 2.40 V with 1.00k and 4.36 V with 2.00k. 100M with 2.00k: 14.0 + 0.6 = 14.6 V. Clip is +2.36 / -2.34 V measured (2.30 V by data sheet). May trial largest wave was 3.3 kPa peak about the mean; with 100M that is about 2.7 V at TP3 from waves alone.
   - The work **agrees**
6. Whistle. Line = |12·fsw - 6144| kHz. SN04 16.6, SN07 13.8, SN09 37.2, SN10 2.5. Quiet boards: SN02 73, SN05 57.5, SN11 92, SN12 63 kHz, all removed by the ADC filter (stopband from 52.4 kHz). SN04 moves from 10.4 to 22.7 kHz between 15 and 35 C. R05 shows it enters after the input filter (through the supply or reference), so changing C21 will not help. R06 shows it comes from the buck. Level is -118 dBFS = 56 dB re 1 µPa rms on SN04, 57 on SN07, and 55 to 56 for the 130 Hz line in R08. Reading the peak alone gives 41 to 42; adding the bin bandwidth of 4.4 Hz gives about 48, still short.
   - The work **agrees**
7. Buck clock. 500.000 kHz SYNC: the nearest harmonic (12th, 6.000 MHz) is 144 kHz away. SYNC from MCLK / 24: harmonics land exactly on the modulator clock and fold to zero, where the ADC high-pass removes them. Both are right. R31 nominal must be at or below SYNC / 1.1 = 454.5 kHz for 500 kHz: 56.2k (452.8 kHz), 59.0k (431.4) and 64.9k (392.1) qualify; 52.3k (486.6) does not. 640 kHz (64 MHz / 100) with R31 unchanged also clears the line, 256 kHz away, but current was not measured there and endurance must be estimated (about 122 days). Without SYNC: scaling the measured spread, 56.2k puts the boards at 448 to 457 kHz, at least 115 kHz clear; 52.3k puts them at 481 to 491 kHz, at least 100 kHz clear. 59.0k and 64.9k are marginal without SYNC. This is acceptable if each board is measured after rework.
   - The work **differs, and the work is right**: Same clock and 59.0k. Work rejects 56.2k: 452.8 kHz is above the data sheet's 450 kHz (10 % below SYNC).
8. Endurance. 4 x 19.0 x 0.85 = 64.6 Ah. As built 20.6 mA = 130.7 days. With SYNC 21.4 mA = 125.8 days. R31 = 23.2k, 23.7 mA = 113.6 days, fails. Linear regulator, 54.8 mA = 49 days, fails. Limit 120.
   - The work **agrees**
9. Calibration. SYS\_SENS = -194.0 + 20log10(2 x U1 gain) - 6.02: -176.2 for 1.50k, -177.8 for 1.21k, -175.0 for 1.74k. Adding each element's own calibration is good practice.
   - The work **agrees**
10. Deviation. Ask for about 36 dB at 100 Hz instead of 32. May trial at 100 Hz: 1st percentile 56.7 dB, 5th 59.4. Recorder noise at 35 to 36 dB adds less than 0.05 dB to either. The statistics in spec Section 1 start at the 5th percentile, so the studies lose nothing.
   - The work **agrees**
11. Reference rework: R3 2.20M to 10.0M (0603); R5 2.00k to 1.50k; R31 49.9k to 56.2k or 59.0k; R33 fit 0 ohm; PA8 at 500.000 kHz (divide by 128) or MCLK / 24; SYS\_SENS\_DB -176.2. SN07 must have its 100M taken off. Clean and recoat round R3.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 100M trial passes every noise limit (bench log R07, Malia's email). It only passes on a dummy capacitor and at audio frequencies. Wave pressure in spec Section 3, hydrophone sensitivity in the data sheet, DC-coupled gain in the schematic and the clip level in the bench log must be put together to see that U1 would be driven to about 14 V. A professional picks 10M and trims the gain.
- The dummy capacitor has no dielectric loss. The PT-38 has tan δ 0.018, which adds about 6.8 nV/√Hz at 100 Hz. The clue is the R04 run, dismissed in the log as building noise. With it, the 100 Hz limit is out of reach for any R3, so the spec line has to give. A professional says so, gives a figure and uses the May sea-noise data to show it does not matter to the studies.
- The moving whistle does not fit folding about the 96 kHz sample rate. The converter samples at 6.144 MHz (data sheet table), so the 12th buck harmonic is what folds. Four quiet boards, SN11 included, are quiet by luck of frequency and not by better assembly.
- Zachary's 512 kHz looks locked to the ADC because MCLK / 24 is also 512 kHz, but it comes from a different crystal (schematic sheet 2). The beat falls in the low band. R08 already shows it at 130 Hz and the log calls it hum.
- SN07 ignored the 512 kHz generator because its free-running frequency (513.15 kHz) is higher. The data sheet wants free-run at least 10 % below SYNC, so R31 must change too. It is not a bad solder joint.
- The line peak reads 41 dB on the pressure plot against a 45 dB limit, but the plot is per hertz and the line is about 30 Hz wide. Its real level is about 56 dB. Cutting the gain also raises any remaining line by 2.2 dB in pressure terms and shifts the calibration constant, which the file header must follow.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names the true cause of the low-frequency noise and shows it from the tests | Cause is the thermal (Johnson) noise current of R3 (2.20M) flowing in the capacitance of the hydrophone, about 86 fA/√Hz, giving about 13.5 to 14 nV/√Hz at 100 Hz (about 67 nV/√Hz at 20 Hz). Backed by at least two of: R01 shorted input passes; R03 with 4.7 nF is about 6 dB worse than R02 at 100 Hz; noise falls about 20 dB per decade; calculated and measured levels agree (37.7 dB at 100 Hz with 10 nF); R07 falls when R3 is raised. Rules out U1 1/f noise and the buck (R06 low end unchanged). |
| c2 | 8 | Recognises that the hydrophone's own dielectric loss adds noise the dummy capacitor cannot show | Uses tan δ = 0.018 to get about 6.8 nV/√Hz at 100 Hz (alone about 30.7 dB re 1 µPa²/Hz; accept 30 to 31.5), includes it in the predicted noise, and says dummy-capacitor results (R07) are therefore optimistic. Links it to R04 reading 0.5 to 1 dB above R02, which the log blamed on the jar and building. |
| c3 | 11 | Rejects 100M for R3 because winter wave pressure would overload U1 | Combines spec Section 3 (12 kPa peak, 9 to 18 s) with -194 dB sensitivity (2.4 V peak open circuit) and the high-pass corner set by R3 and 10.2 nF (0.16 Hz for 100M). Gets about 14 V peak demanded at U1 output (TP3) at 9 s, against a clip level of about 2.34 V. Accept 12 to 16 V at 9 s; about 10 V if 14 s is used. A check that even the May trial sea (3.3 kPa peak) would clip it is a bonus, not required. |
| c4 | 9 | Final R3 and R5 values satisfy noise and overload together | R3 = 10.0M and R5 = 1.50k (gain 7.79), or R5 = 1.21k or 1.74k. Work shows both limits: wave plus 170 dB signal at TP3 stays under 2.34 V with margin (1.82 V for 1.50k; 1.51 V for 1.21k; 2.07 V for 1.74k), and 10 kHz noise stays under 30 dB (29.3; 29.7; 29.0). Explains that R3 = 10M with R5 left at 2.00k needs about 2.34 V, so there is no margin. |
| c5 | 9 | Explains how a 510 kHz regulator makes an audible line, with numbers that fit | The 12th harmonic of the buck falls near the ADC modulator clock, 6.144 MHz (64 x 96 kHz), and folds down: line = \|12 x fsw - 6144 kHz\|. Checked against several boards (SN04: 12 x 510.62 = 6127.4, line 16.6 kHz; SN07 13.8; SN09 37.2) and against the 12-to-1 slope with temperature or the same line at 48 kHz sampling. Says SN02, 05, 11 and 12 are quiet only because their line falls above 48 kHz (SN11: 92 kHz), so reflowing is pointless. |
| c6 | 9 | Rejects 512 kHz taken from the processor clock, with the reason | Y1 and Y2 are separate, so 512 kHz from Y1 is not locked to MCLK. 12 x 512 kHz misses 6.144 MHz by up to about 340 Hz (30 + 25 ppm; accept 150 to 370 Hz by how tolerances are combined) and leaves a line in the low band. Identifies the 'small line near 130 Hz' in R08 as this beat (about 21 ppm), not hum, at about 55 dB re 1 µPa, over the 45 dB limit. |
| c7 | 7 | The chosen buck clock works on all twelve boards, including the R31 value | Any one of: (a) fit R33, SYNC at 500.000 kHz (64 MHz / 128) with R31 = 56.2k, 59.0k or 64.9k; (b) fit R33, SYNC = MCLK / 24 counted on PA12, same R31 values; (c) another SYNC rate with every harmonic at least 52 kHz from 6.144 MHz and R31 free-run at least 10 % below it; (d) no SYNC, R31 = 56.2k or 52.3k, shown clear using the measured spread of all twelve boards and noting that the ±8 % data sheet figure alone would not guarantee it. For SYNC plans, explains that SN07 ignored the generator because it free-runs at 513 kHz, above 512, not because of a bad joint. |
| c8 | 5 | Measures the line level properly instead of reading the PSD peak | Sums the power across the line, less background: about 56 dB re 1 µPa rms on SN04 (accept 54.5 to 57.5), about 11 dB over the 45 dB limit. Says the 41 dB peak reading is per hertz and is not comparable with the limit. |
| c9 | 9 | Tells Teresa the 100 Hz noise limit cannot be met and asks for a deviation | States a predicted 100 Hz level with the hydrophone of about 35 dB (accept 34.5 to 36) against 32, and that no R3 value fixes it (floor about 33.5 dB with U1 and this element). Proposes a written deviation under spec Section 7 with a figure such as 36 dB, and shows the effect is negligible from the May trial: quietest 1 % at 100 Hz is about 57 dB, over 20 dB higher. |
| c10 | 6 | Predicted figures for the other Section 4 lines are right for the chosen values | For 10M and 1.50k with the hydrophone: 20 Hz about 45.2 dB (limit 47), 1 kHz about 30.0 (31), 10 kHz about 29.3 (30), each within 0.7 dB; response at 20 Hz within about -0.1 dB; endurance about 126 days with SYNC (21.4 mA, 64.6 Ah) or about 131 days free-running, limit 120. For other accepted values see the answers. |
| c11 | 4 | Corrects the calibration constant for the new gain | Rework sheet gives a new SYS\_SENS\_DB: -176.2 for R5 = 1.50k (-177.8 for 1.21k, -175.0 for 1.74k), within 0.3 dB. Leaving -174.0 would be 2.2 dB wrong against the 1 dB limit in line 4.6. |
| c12 | 5 | First-board checks would actually catch the faults the May tests missed | Includes all three: noise run with the real PT-38 fitted; a low-frequency overload test at about 0.11 Hz and about 2.4 V peak through 10 nF (with or without a 1 kHz tone) watching TP3; and a line search down to 20 Hz that also confirms lock or buck frequency. Each has a pass figure. |
| c13 | 4 | Workbook recalculates when a component value is changed | Change R3 or R5 in one input cell: noise at the four frequencies, TP3 swing and system sensitivity all update through formulas, and results match the report. Inputs are labelled with units and sources. |
| c14 | 4 | Report and rework sheet can be used as they stand by a busy owner and a bench technician | Conclusion and changes come on page one. Plots carry labelled axes, units and the spec limits, and show measured against calculated noise. Rework sheet fits one page with reference, old value, new value, size and firmware setting for every change, and no conflicts with the report. |

Fatal mistakes:

- Tells the shop to fit 100M (or 22M or higher) for R3 on the twelve boards. They would clip in winter swell.
- The fix depends on a new circuit board, new pads, a different hydrophone or battery pack, or parts not in the drawer.
- No usable set of component values is given, so rework cannot start.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
