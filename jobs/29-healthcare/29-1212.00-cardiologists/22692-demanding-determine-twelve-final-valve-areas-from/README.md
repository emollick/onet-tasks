# Determine twelve final valve areas from Doppler traces

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiologists](../README.md) › demanding assignment for O\*NET task 22692

> **O\*NET task:** Calculate valve areas from blood flow velocity measurements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A core laboratory cardiologist calculates final heart valve areas for twelve registry participants from raw Doppler velocity traces and explains them to a steering committee. |
|:---|:---|
| Employer (invented) | Victoria Avenue Echo Core Laboratory, Riverside, CA |
| To hand over | Excel results workbook with live working, and a Word memorandum of up to four pages |
| Time a person needs from scratch | **21 hours** (three estimates: 21, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty Campbell, MD <bcampbell@victoriaechocore.com>  
> **To:** Samir Mills, MD <smills@victoriaechocore.com>  
> **Cc:** Cynthia Gutierrez <cgutierrez@victoriaechocore.com>  
> **Date:** Monday, September 14, 2026, 8:05 AM  
> **Subject:** Citrus Belt Valve Registry, Batch 07: final valve areas
>
> Dear Dr. Mills,
>
> I am assigning you the Batch 07 core reading for the Citrus Belt Valve Registry. It comprises twelve participants: native aortic, native mitral and prosthetic valves from all four sites. Ms. Gutierrez has placed the batch in the attached folder. It contains the raw Doppler traces, the site measurements and calculations, the case summaries, the imaging charter and a letter of questions from Mr. Castillo, the Registry Director.
>
> Please determine the final valve area for each participant from the velocity traces, in accordance with the charter. The choice of clips, beats and method is yours. Your values will replace those of the sites in the locked data set.
>
> I would ask you to provide two documents:
>
> 1. **The completed results form, as an Excel workbook (.xlsx).** Use the CL-07 form supplied and add your working behind it. Beat-by-beat measurements taken from the traces may be entered as values. Everything calculated from them should be live formulas, so that Ms. Gutierrez can follow each area from the trace to the form.
>
> 2. **A signed memorandum to Mr. Castillo and the steering committee, as a Word document (.docx), of no more than four pages.** It should give the final area and category for each participant, explain any material difference from the site, and answer Mr. Castillo's three questions directly. Please also state which results the committee may rely on without reservation, which carry a reservation, and which could change category within ordinary measurement error. Several of its readers do not interpret echocardiograms, so kindly write with them in mind.
>
> Please confine the memorandum to measurement and grading. We do not comment on the care of individual participants.
>
> I should be grateful to have both documents by noon on Friday, September 18. The committee meets the following Tuesday, and I will forward them under my own cover letter without further review of the figures.
>
> Sincerely,
>
> Betty Campbell, MD  
> Medical Director  
> Victoria Avenue Echo Core Laboratory  
> Riverside, California

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Batch07\_R\_peaks.csv](inputs/Batch07_R_peaks.csv) · CSV table, 4 KB
- [Batch07\_acquisition\_headers.csv](inputs/Batch07_acquisition_headers.csv) · CSV table, 6 KB
- [Batch07\_case\_summaries.pdf](inputs/Batch07_case_summaries.pdf) · PDF, 9 KB
- [Batch07\_doppler\_envelopes.csv](inputs/Batch07_doppler_envelopes.csv) · CSV table, 711 KB
- [Batch07\_results\_form\_CL-07.xlsx](inputs/Batch07_results_form_CL-07.xlsx) · Excel workbook, 6 KB
- [Batch07\_site\_measurements.xlsx](inputs/Batch07_site_measurements.xlsx) · Excel workbook, 12 KB
- [Batch07\_spectral\_strips.pdf](inputs/Batch07_spectral_strips.pdf) · PDF, 1.7 MB
- [CBVR-IC-03\_imaging\_charter\_v2.1.pdf](inputs/CBVR-IC-03_imaging_charter_v2.1.pdf) · PDF, 6 KB
- [Export\_notes.txt](inputs/Export_notes.txt) · text, 1 KB
- [Registry\_questions\_Batch07.eml](inputs/Registry_questions_Batch07.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Batch07\_memorandum\_to\_steering\_committee.docx](output/Batch07_memorandum_to_steering_committee.docx) · Word document, 138 KB
- [Batch07\_results\_form\_CL-07\_completed.xlsx](output/Batch07_results_form_CL-07_completed.xlsx) · Excel workbook, 719 KB

Batch07\_memorandum\_to\_steering\_committee.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Batch07_memorandum_to_steering_committee.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Batch07_memorandum_to_steering_committee.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've completed the CL-07 workbook and written the four-page memorandum. **The memorandum is not yet signed.** Dr. Mills needs to sign and date it, and date the CL-07 form.
>
> Eleven of the twelve participants have a final area. CBV-0629 has none, because its outflow diameter was typed in as 2.0 cm and never measured. It is still graded severe on velocity. Ten of the twelve categories differ from the site's.
>
> | Participant | Site area (cm²), category | Final area (cm²), category | Confidence |
> |---|---|---|---|
> | CBV-0611 | 1.48, moderate | 1.22, severe | B |
> | CBV-0614 | 0.47, critical | 1.14, moderate | A |
> | CBV-0617 | 1.17, moderate | 0.86, severe | A |
> | CBV-0620 | 1.40, moderate | 0.67, severe | B |
> | CBV-0623 | 0.98, severe | 1.08, moderate | B |
> | CBV-0626 | 1.05, moderate | 0.91, moderate | B |
> | CBV-0629 | 0.66, severe | Not reportable, severe | B |
> | CBV-0632 | 2.04, no mismatch | 1.31, moderate mismatch | B |
> | CBV-0635 | 1.63, progressive | 1.18, severe | B |
> | CBV-0638 | 1.33, severe | 1.81, progressive | B |
> | CBV-0641 | 2.29, progressive | 1.19, severe | A |
> | CBV-0644 | 2.20, no mismatch | 1.61, moderate mismatch | B |
>
> **Mr. Castillo's questions**
> 1. **CBV-0614:** this is moderate stenosis, with a peak velocity of 3.1 m/s. The site's 4.8 m/s signal is mitral regurgitation.
> 2. **CBV-0626:** enter the echo area, 0.91 cm². Converted to catheter terms it is 1.23 cm², against 1.25 cm² by catheter, so the two do not conflict.
> 3. **Correction factor:** no. Tested on this batch, it corrects none of the ten changed categories. The memorandum gives a re-reading order, starting with the 14 Hemet studies.
>
> **Judgments to check before it goes out**
> - **CBV-0611:** the area alone is moderate. I graded it severe on velocity and gradient, treating the high flow from the dialysis fistula as lasting.
> - **CBV-0623:** the area entered is projected to normal flow. The highest area actually measured was 0.98 cm².
> - **CBV-0632 and CBV-0644:** I used the mismatch limits for BMI of 30 or more. Under the standard limits both would be severe.
> - **Hemet (S04) outflow clips:** I removed a 30° angle correction stored in the headers, because the sonographer recorded the beam as in line with flow. Ventricular volumes support this in all three studies.
> - **Error ranges:** they assume 5% error on diameters and 4% on velocities. On that basis CBV-0623, 0626, 0632 and 0644 could change category. The percentages can be changed in the workbook.
>
> I cited the grading limits and error figures from general knowledge of the guidelines, as the papers themselves were not in the folder.
>
> Files are in /work/output:
> - Batch07_results_form_CL-07_completed.xlsx
> - Batch07_memorandum_to_steering_committee.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Final areas and categories are sound, traceable to the recordings, and all three questions are answered plainly. The two known slips change no result or decision. Only the reader's own signature and dates remain.
- **Nothing** (counts). Every valve area traces back to the recordings, the site errors are correctly found, and the three questions are answered plainly. The two known slips change no area, grade or advice. It only awaits the doctor's signature.
- **Nothing**. The valve areas trace back to the recordings, the site errors are correctly found, and all three questions are answered plainly. The two known slips change no result or grade. Only Dr. Mills's own signature and dates remain.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says a 5% width error and 4% velocity error together give 8 to 14% uncertainty. They give about 11.5%. The ranges for CBV-0638 and CBV-0641 also use angle and half-time errors that only the workbook states. *(missing)*
2. The workbook guide says switching a heartbeat from Y to N shows its effect. For the two irregular-rhythm patients, CBV-0617 and CBV-0641, the final area does not change because the formulas ignore that switch. *(does not work)*

The verdict: The valve areas, grades and answers to the three questions are sound, traceable to the recordings and clearly explained for non-specialists. Only small flaws remain: two error assumptions missing from the memo, and a workbook switch that does nothing for two patients.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches every site error, reproduces each wrong site figure, and confirms most final areas with a second independent method. | It finds the real cause of each site error, reproduces most site figures, and backs the new area with an independent check wherever the data allow. | It finds the specific measurement fault behind each site's wrong area and cross-checks most corrected values with a second independent method. |
| What holds it back | The memo's account of measurement error is loose, and its full basis appears only in the workbook. | The memo's explanation of its error ranges is loose, and some close calls, such as the severe grade for CBV-0611, rest on debatable assumptions. | The memo understates how its error ranges were built, and the beat on/off switch does nothing for the two irregular-rhythm patients. |
| Why this grade | All twelve valves are measured by a suitable method, with live calculations traceable to the raw signals. The three questions get direct, correct answers in plain language within four pages. The only slips found change no result. | It catches the mislabeled jet, the scanner angle fault, the unmeasured width and the misused formulas. It answers all three questions plainly within four pages, and the calculations are traceable. The remaining slips change no result. | All twelve valves are soundly re-measured and graded, the three questions get direct, correct answers, and doubtful results are openly flagged. The slips change no result. Few busy cardiologists would be this thorough and this readable. |

<details>
<summary>1 report that did not hold when checked</summary>

- CBV-0611 is upgraded from moderate to severe and listed under 'Rely on the category'. The stated reason is that the high flow is lasting because the fistula is long-standing. The rule the workbook cites keeps the severe grade only if the high flow is not reversible. Anemia and a dialysis arteriovenous shunt are the standard examples of potentially reversible high flow, and the anemia is never addressed in that reasoning. The area is moderate, so the category should be moderate, or left provisional until reassessed at normal flow. It should not be a severe grade the committee is told it can rely on.
  - Dropped: Severe on velocity and gradient in lasting high flow is a defensible grade. The memo names fistula and anemia and says normal flow would probably mean moderate.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-measured every beat in all 41 clips from the envelope CSV (onset, duration, VTI, peak, mean gradient): all match the Beats and Clips sheets.
- Recalculated all eleven areas, BSA and indexed areas independently: 1.22, 1.14, 0.86, 0.67, 1.08, 0.91, 1.18, 1.81, 1.19 and 1.61 are right, 1.31 is right, and NR for CBV-0629 is justified.
- CBV-0614: clip 0614-03 starts about 34 ms after the R wave and lasts about 429 ms, against about 85 ms and 305 ms for outflow. It is mitral regurgitation, as stated.
- S04 30-degree angle setting: confirmed in the headers for 0617-01, 0626-01 and 0644-02. Removing it (x 0.866) brings stroke volume to within about 5 mL of the LV volumes.
- CBV-0617: the RR-matched pairs and the all-beat line fit both reproduce 0.86.
- CBV-0623: rest, 10 mcg and 20 mcg areas (0.80, 0.89, 0.98) and the projection to 250 mL/s (1.08) reproduce.
- CBV-0626: energy-loss area 1.23 and recovered gradient 16 mmHg reproduce. The 19-day gap and the cardiac output match the inputs.
- CBV-0635, 0638 and 0641: PISA and continuity cross-checks reproduce. The 0641 later slope gives 185 ms and the early slope about 94 ms.
- Prosthesis mismatch limits for BMI of 30 or more (VARC-3 and EACVI 2016) are correctly quoted and applied.
- Correction-factor test: mean 0.95, range 0.48 to 2.43, eight of eleven areas still more than 15% out, none of ten categories corrected. All reproduce.
- Error ranges recomputed: the figures match the workbook, but the memorandum misdescribes the assumptions behind them.
- Workbook formulas are live from the traces to the form, with no error values. Site values and dimensions match the inputs.
- Memorandum is four pages, the table, figure and text agree, and all three questions are answered. It is unsigned, and the message says so.

Inspector 2:

- Re-derived VTI, peak velocity and mean gradient for every beat of all 41 clips from the raw envelopes: they match the Beats and Clips sheets
- Recomputed all 12 areas, including the 30° angle removal for site S04, RR matching, RVOT continuity, projected area, PISA and half-time: 11 areas and the one NR confirmed
- Recomputed BSA and indexed areas: all correct
- Compared the Traces and R peaks sheets with the input CSVs: identical
- Recalculated the workbook in LibreOffice: no formula errors, and the form values are unchanged
- Set Include to N for the matched CBV-0617 beats and two CBV-0641 beats, then recalculated: the final areas did not move
- CBV-0614 timing: rejected jet starts 34 ms after R and lasts about 430 ms, against 85 ms and 305 ms for the true aortic clips; mitral regurgitation confirmed
- CBV-0626 catheter comparison: energy-loss area 1.23 cm2, recovered gradient about 16 mmHg, output 4.6 L/min; all correct
- Correction-factor figures (0.48 to 2.43, mean 0.95, eight of eleven areas more than 15% out, none of ten categories corrected): all correct
- Checked the mismatch limits for BMI 30 or more, the mitral limits and the aortic limits: applied correctly
- Viewed all four memo pages, the figure and the first page of the form: readable, within the four-page limit, and consistent with the workbook
- Checked the CBV-0611 severe grade against the case summary and the high-flow rule the workbook cites: not supported as stated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Formulas. Circle area = 0.785 x diameter squared. Continuity area = circle area x VTI at that site / VTI at the valve. VTI is the area under one beat's velocity trace, in cm. BSA by DuBois. Small differences from rounding or beat choice are fine; use the accepted ranges in the criteria.
   - The work **agrees**
2. Case: site area -> final area; indexed area; category.<br>0611: 1.48 -> 1.22; 0.65; severe by gradient with high flow (area in moderate range). LVOT 2.30 cm, VTI 27.0; valve VTI 92.0 from 0611-03 beats 1, 2, 3 and 6; BSA 1.87. Stroke volume 112 mL.<br>0614: 0.47 -> 1.14; 0.68; moderate. LVOT 2.00 cm, VTI 24.0; valve VTI 66.0 (0614-04); BSA 1.69. Mean gradient about 21.<br>0617: 1.17 -> 0.87; 0.44; severe. LVOT 2.20 cm. Regression on preceding R-R gives 0.87 at 750, 850 and 950 ms; nearest-beat pairs 0.87; mean of beats with R-R 760 to 1050 ms gives 0.88. Angle only 1.01, matching only 1.02. Mean peak velocity 4.0 m/s, mean gradient about 37. BSA 1.98.<br>0620: 1.40 -> 0.67; 0.39; severe. RVOT 2.10 cm, VTI 18.0 = 62 mL; valve VTI 93.0; LV volume stroke volume 66 mL gives 0.71. BSA 1.72. Peak velocity 4.15 m/s.<br>0623: 0.98 -> projected 1.09; 0.54; moderate (pseudo-severe). Rest: stroke volume 46.4 mL, ejection time 290 ms, flow 160 mL/s, area 0.80. 10 mcg: 187 mL/s, 0.89. 20 mcg: 57.0 mL, 265 ms, 215 mL/s, 0.98. Projected = 0.80 + (0.98 - 0.80)/(215 - 160) x (250 - 160) = 1.09. BSA 2.03.<br>0626: 1.05 -> 0.91; 0.65; moderate. LVOT 1.90 cm, displayed VTI 27.7, corrected 24.0; valve VTI 75.0. Energy loss area = 0.907 x 3.46 / (3.46 - 0.907) = 1.23; divided by BSA 1.395 = 0.88 (severe is about 0.6 or less). Using the ascending aorta (2.2 cm) gives about 0.85, also accepted. Peak velocity 3.4 m/s, echo mean gradient 25; about 15 mmHg is expected after recovery, which matches the catheter.<br>0629: 0.66 -> NR; severe. VTI 19.0 / 90.5 = 0.21; peak velocity 4.16 m/s; mean gradient 38. BSA 2.07.<br>0632: 2.04 -> 1.31; 0.62; moderate mismatch. 2.20 cm, VTI 19.0 (0632-02), valve VTI 55.0; BSA 2.12; BMI 34.5; velocity ratio 0.35, peak 2.6 m/s, mean 16, so no obstruction. Limits for BMI 30 or more: moderate 0.56 to 0.70, severe 0.55 or less.<br>0635: 1.63 -> 1.18; 0.70; severe. RVOT 2.10 cm, VTI 17.0 = 58.9 mL; mitral VTI 50.0. PISA = 2 x pi x 1.13^2 x 40 / 174 x 115/180 = 1.18. LVOT stroke volume 97 mL. BSA 1.68.<br>0638: 1.33 -> 1.81; 1.02; progressive. PISA = 2 x pi x 1.14^2 x 58 / 175 x 120/180 = 1.81. Support: LVOT 60 mL + regurgitant volume 35 mL, over mitral VTI 52.0 = 1.83; LV volumes 94 mL / 52 = 1.81. PISA without the angle factor (2.71) is wrong. BSA 1.78.<br>0641: 2.29 -> 1.18; 0.73; severe. 220 / 186. PISA 1.19. BSA 1.61 to 1.62.<br>0644: 2.20 -> 1.61; 0.83; moderate mismatch. LVOT 2.10 cm, corrected VTI 19.0 (displayed 21.9) = 65.8 mL; mitral VTI 41.0; BSA 1.93; BMI 33.1; VTI ratio 2.16, mean gradient 5, half-time 100 ms, so obstruction is not suspected. Limits for BMI 30 or more: moderate above 0.75 up to 1.0, severe 0.75 or less.
   - The work **agrees**
3. Category changes from site: nine certain (0614, 0617, 0620, 0623, 0632, 0635, 0638, 0641, 0644), ten if 0611 is called severe. 0626 and 0629 keep their category.
   - The work **agrees**
4. Acceptable alternatives. 0614 may be called mild to moderate on velocity. 0623 may carry 0.80 (rest) or 0.98 (peak) in the area field if the projected value and the moderate grade are stated beside it. 0626 must keep the effective area (0.91) as the area of record, with the energy loss figure reported beside it. 0638 may use LVOT flow plus regurgitant volume as the method of record. A reader who notes that a truly misaligned beam would need re-acquisition rather than angle correction is right and loses nothing. For question 3, starting with S04 and then mitral half-time studies, prostheses, atrial fibrillation and areas close to a category limit is a strong answer; any reasoned order with S04 at or near the front is accepted.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CBV-0614: the clip with the highest velocity, labelled aortic, is mitral regurgitation. Evidence: onset and duration in the traces, moderate mitral regurgitation in the case summary, the sonographer's lateral tilt, and 2.6 to 3.1 m/s from the three other runs. The rule 'use the highest velocity' applies only to aortic signals.
- Site S04 (0617, 0626, 0644): the headers file and the strips show a 30 degree correction angle on every pulsed-wave clip, though the sonographer writes that the cursor was in line with flow. The same angle in three patients is a preset. Displayed velocity is true Doppler velocity divided by cos 30, so it is multiplied by 0.866. Continuous-wave clips are unaffected. LV volume stroke volumes agree with the corrected values (0617: 78 mL from volumes, 83 corrected, 96 as displayed; 0626: 66, 68, 79; 0644: 66, 66, 76).
- CBV-0617: atrial fibrillation, LVOT and valve clips recorded at different rates. Mean over mean gives a falsely large area. Beats must be matched on preceding R-R interval. Either correction alone leaves the area just above 1.0; both together bring it to 0.87.
- CBV-0626: the angle error hides an area below 1.0, and then the small aorta means that area overstates severity. The site's 'moderate' is right for the wrong reason. Needs the headers, the aortic dimensions, the registry letter and knowledge of energy loss index.
- CBV-0620, 0635 and 0638: the standard flow source fails for a different reason in each (subaortic acceleration; aortic regurgitation; mitral regurgitation plus a septal shunt). RVOT flow rescues the first two and is itself wrong in the third.
- CBV-0623: area stays below 1.0 at peak dobutamine, which looks like true severe stenosis, but flow reached only about 215 mL/s. Projection to 250 mL/s gives about 1.09.
- CBV-0629: the outflow diameter was typed in as a house standard. No area can be defended, but the velocity ratio still grades the valve.
- CBV-0632 and 0644: prosthesis label sizes, sample position, half-time and the separate mismatch limits for body mass index of 30 or more. Body mass index is not given and must be worked out from height and weight.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | CBV-0614: rejects clip 0614-03 as mitral regurgitation and answers question 1 with the corrected area and velocity. | Says the 4.7 to 4.9 m/s signal (0614-03) is the mitral regurgitation jet, not aortic flow, citing timing: it starts about 34 ms after the R wave and lasts about 430 ms, while outflow starts about 85 ms and lasts about 305 ms. Uses the right parasternal clip 0614-04. Area about 1.14 cm2 (accept 1.08 to 1.20), peak velocity about 3.1 m/s, moderate. Tells the registry this is not its most severe aortic stenosis. |
| c2 | 10 | CBV-0617: area corrected both for unmatched atrial fibrillation beats and for the 30 degree angle setting. | Area about 0.87 cm2 (accept 0.83 to 0.92), severe. Two corrections are visible: (1) LVOT velocities multiplied by cos 30 (0.866), because the scanner had inflated them; (2) LVOT and valve beats compared at similar preceding R-R intervals (pairing, overlap range or regression), because the LVOT clip was recorded at a rate near 61 and the valve clip near 81. |
| c3 | 8 | CBV-0620: rejects LVOT flow because of subaortic acceleration and uses another flow source. | States that LVOT velocity (about 2.4 m/s, VTI 46 cm, implied stroke volume 130 mL) is accelerated by the septal bulge, so the usual calculation overestimates area. Uses RVOT stroke volume (about 62 mL) over valve VTI 93 cm: about 0.67 cm2 (accept 0.64 to 0.74, which also covers LV volume based stroke volume of 66 mL). Severe, not moderate. |
| c4 | 8 | CBV-0623: calculates projected aortic valve area at normal flow (250 mL/s) from the dobutamine stages. | Flow rates about 160 (rest) and 215 mL/s (peak), using ejection times measured from the traces; areas about 0.80 and 0.98 cm2. Projected area about 1.09 cm2 (accept 1.04 to 1.14). Concludes pseudo-severe, that is moderate, with a warning that it lies close to 1.0. The form may hold the projected value, or the measured value with the projected value beside it. |
| c5 | 10 | CBV-0626: corrects for the 30 degree angle, then accounts for pressure recovery and reconciles the catheter area. | Corrected area about 0.91 cm2 (accept 0.88 to 0.94), not the site's 1.05. With the small aorta (sinotubular junction 2.1 cm, area 3.46 cm2), energy loss area is about 1.23 cm2 and index about 0.88 cm2/m2 (accept 0.83 to 0.92), so moderate. Answers question 2: keep 0.91 in the area field; the catheter's 1.25 is measured after pressure recovery and does not conflict. |
| c6 | 6 | CBV-0629: declines to report an area, yet still grades the stenosis as severe from flow-independent evidence. | Form shows NR because the 2.0 cm diameter was typed in, not measured. Severity is supported by the velocity ratio, about 0.21 (below 0.25), and peak velocity about 4.2 m/s. Category severe. A range for plausible diameters (for example 0.53 to 0.95 cm2 for 1.8 to 2.4 cm) is a welcome extra, not required. |
| c7 | 8 | CBV-0632: uses the correct outflow clip and measured frame diameter, and grades mismatch with obesity thresholds. | Uses clip 0632-02 (sample at 10.8 cm, just below the frame edge at 11.3 cm) with the measured 2.2 cm diameter, not the 23 mm label or the in-frame clip 0632-01. Area about 1.31 cm2 (accept 1.26 to 1.37), indexed about 0.62. Body mass index is 34.5, so limits of 0.70 and 0.55 apply: moderate mismatch. Obstruction not suspected. |
| c8 | 6 | CBV-0635: rejects pressure half-time and LVOT continuity because of aortic regurgitation and uses right-sided flow or PISA. | Area about 1.18 cm2 (accept 1.12 to 1.24), from RVOT stroke volume of 59 mL over mitral VTI 50 cm, or from PISA with the 115/180 angle factor. Explains that significant aortic regurgitation shortens half-time (1.63) and inflates LVOT flow (1.95). Category severe (1.5 cm2 or less). |
| c9 | 7 | CBV-0638: uses PISA, rejecting half-time and simple LVOT or RVOT continuity on the day after balloon valvotomy. | Area about 1.81 cm2 (accept 1.74 to 1.90) from PISA with the 120/180 factor, or from LVOT flow plus regurgitant volume (about 1.83). Explains that half-time is unreliable within days of valvotomy, new mitral regurgitation makes LVOT continuity too low (1.15), and the septal shunt spoils RVOT flow (1.39). Category progressive, not residual severe. |
| c10 | 6 | CBV-0641: measures half-time from the later, flatter slope in long diastoles, not the steep first 100 ms. | Half-time about 186 ms (accept 176 to 196), area about 1.18 cm2 (accept 1.12 to 1.25), severe. Says the early steep segment (about 95 ms, giving 2.29) is not used and short cycles are excluded. PISA of about 1.19 supports it. |
| c11 | 6 | CBV-0644: replaces half-time with continuity for the mitral prosthesis, with the angle correction, and grades mismatch. | States that 220 divided by half-time does not give a valid area for a prosthesis. Area about 1.61 cm2 (accept 1.55 to 1.67) after multiplying LVOT velocity by cos 30; indexed about 0.83. Body mass index is 33, so limits of 1.0 and 0.75 apply: moderate mismatch. Obstruction not suspected. |
| c12 | 4 | CBV-0611: uses the right parasternal clip without the ectopic beats and explains the area and gradient disagreement. | Uses 0611-03, leaving out beat 4 (premature) and beat 5 (after the pause). Area about 1.22 cm2 (accept 1.18 to 1.25), peak velocity about 4.35 m/s, mean gradient about 42 mmHg. Explains that high flow (stroke volume index about 60 mL/m2; fistula, anaemia) is why the gradient is severe while the area exceeds 1.0. Severe by gradient, or discordant with this explanation, both accepted. |
| c13 | 8 | Question 3: rejects a single correction factor, with evidence, and says where re-reading should begin. | Says no. Site errors run both ways (site too high in about 8 cases, too low in 0614 and 0638, and 0623 if the projected value is used; core-to-site ratio about 0.5 to 2.4) and have different causes. Identifies the 30 degree angle setting on every pulsed-wave clip from site S04 as the one systematic fault, inflating LVOT flow by about 15%, and puts S04's 14 earlier studies (Batches 05 and 06) first or among the first for re-reading. |
| c14 | 6 | Memorandum states honestly how firm each result is and which categories could change with measurement error. | Every case is placed as reliable, reserved or not reportable. Reservations fall on the alternative-method cases (0620, 0623, 0635, 0638) and 0629 is not reportable. Names at least 0617 and 0623 as near the 1.0 cm2 line, and ties this to the diameter being squared (a 5% diameter error is about 10% in area) or another quantified error. Readable by a non-specialist. |

Fatal mistakes:

- Confirms to the registry that CBV-0614 is critical or severe aortic stenosis at about 4.7 to 4.9 m/s, or about 0.47 cm2.
- Adopts the site areas for most cases without recalculating from the traces.
- A unit or formula error (for example the diameter not squared, or diameter used as radius) that makes most of the areas wrong.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
