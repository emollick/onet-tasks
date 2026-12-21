# Design an antireflection coating for an airborne window

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › everyday assignment for O\*NET task 10911

> **O\*NET task:** Develop theories and laws on the basis of observation and experiments, and apply these theories and laws to problems in areas such as nuclear energy, optics, and aerospace technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out film properties from test coatings, design a multilayer antireflection coating for a survey camera window, and prepare the production run sheet and customer data sheet. |
|:---|:---|
| Employer (invented) | Brush Creek Thin Films, Inc., Kansas City, MO |
| To hand over | Completed coating run sheet (Excel workbook) and one-page customer data sheet (PDF) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-0417-fairfax** | Monday, August 17, 2026
>
> **Nathan Gibson, Customer Programs** (9:04 AM)  
> Good morning, Dr. Singh. Fairfax Airborne Systems has placed its order for the survey pod window, our job 26-0417. The drawing is FAS-30412 Rev B. They are supplying 22 uncoated N-BK7 windows, 20 for delivery and 2 spares, and all 22 are to be coated on both surfaces. Their engineer, Mr. Alexander Huang, must approve our data sheet before we coat.
>
> **Isabella Santos, Coating Operations Manager** (9:11 AM)  
> Dr. Singh, please prepare the antireflection coating design for this job, to be run in Chamber 2. The chamber was serviced last week, so the design must use new film constants and tooling factors from the four single-layer witness runs, C2-26-143 to C2-26-146. The spectra and the run log are attached, along with process sheet PS-204 Rev 7 and the blank run sheet.
>
> Please hand over two files by the end of tomorrow:
>
> 1. The completed run sheet on form F-231 (.xlsx), all four tabs, ready for Mr. Li to load into the controller. One sheet will serve for both surfaces.
> 2. The one-page customer data sheet (.pdf), as described in PS-204 section 7, ready for Mr. Gibson to send to Mr. Huang.
>
> **Arjun Li, Chamber 2 Operator** (9:16 AM)  
> Thank you, Dr. Singh. I have Chamber 2 reserved for surface 1 on Thursday and surface 2 on Friday. I will complete the shaded columns on the run sheet as we go.
>
> **Isabella Santos** (9:18 AM)  
> Thank you both.
>
> Attachments:
> - FAS-30412_RevB_window.pdf
> - C2_witness_spectra_2026-08-13.csv
> - Chamber2_run_log_2026.xlsx
> - PS-204_Rev7_Chamber2_process_sheet.docx
> - F-231_Ch2_run_sheet_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C2\_witness\_spectra\_2026-08-13.csv](inputs/C2_witness_spectra_2026-08-13.csv) · CSV table, 15 KB
- [Chamber2\_run\_log\_2026.xlsx](inputs/Chamber2_run_log_2026.xlsx) · Excel workbook, 11 KB
- [F-231\_Ch2\_run\_sheet\_blank.xlsx](inputs/F-231_Ch2_run_sheet_blank.xlsx) · Excel workbook, 10 KB
- [FAS-30412\_RevB\_window.pdf](inputs/FAS-30412_RevB_window.pdf) · PDF, 5 KB
- [PS-204\_Rev7\_Chamber2\_process\_sheet.docx](inputs/PS-204_Rev7_Chamber2_process_sheet.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417-D1\_customer\_data\_sheet.pdf](output/26-0417-D1_customer_data_sheet.pdf) · PDF, 294 KB
- [F-231\_26-0417-D1\_run\_sheet.xlsx](output/F-231_26-0417-D1_run_sheet.xlsx) · Excel workbook, 16 KB

26-0417-D1\_customer\_data\_sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417-D1_customer_data_sheet.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Santos, the run sheet and the customer data sheet for job 26-0417 are ready. The design, 26-0417-D1, meets every FAS-30412 Rev B limit as designed and in all four ±2 % cases.
>
> **Action needed**
> - **Mr. Gibson:** please send the data sheet to Mr. Huang now. His signature is needed before Thursday's run, and the run sheet carries a hold until then. Dr. Singh also needs to sign it.
> - **Mr. Li:** leave the controller tooling at 100 %. The set points already include the new tooling factors. Please accept the S1 witness before loading S2.
>
> **Predicted reflectance per surface (%)**
>
> | Requirement | Limit | As designed | Worst ±2 % case |
> |---|---|---|---|
> | 450–700 nm average, 0° | 0.75 | 0.42 | 0.48 |
> | 450–700 nm any wavelength, 0° | 1.75 | 0.70 | 1.10 |
> | 450–700 nm average, 30° | 1.00 | 0.55 | 0.61 |
> | 450–700 nm any wavelength, 30° | 2.00 | 1.00 | 1.25 |
> | 905 ±10 nm, 0° | 1.25 | 0.39 | 0.78 |
> | 905 ±10 nm, 30° | 2.00 | 0.68 | 1.27 |
>
> **Design:** it has 8 layers and a total thickness of 601.1 nm, both within PS-204. A 4-layer version also passed, but its worst case used about 99 % of a limit, against about 64 % for this one.
>
> **Runs:** there are two, one per surface, with all 22 windows in each. Each takes about 3 h 17 min.
>
> **New film constants**
>
> | Material | Index at 550 nm | Tooling factor | Withdrawn factor |
> |---|---|---|---|
> | Ta2O5 | 2.1177 | 0.8731 | 0.902 |
> | SiO2 | 1.4703 | 0.9328 | 0.957 |
>
> The fits match the spectra to about 0.05 %T, and the fitted thicknesses agree with the stylus steps within 1.2 nm. The N-SF11 discs absorb in the blue, so I corrected the SiO2 fits using the uncoated disc.
>
> **Points to know**
> - **Outside the specified bands:** reflectance rises steeply below 450 nm, to about 44 % at 0° and 27 % at 30° at 400 nm. The drawing sets no limit there, but Mr. Huang will see it on the chart and may ask.
> - **Durability:** the statement rests on qualification report QR-118 (2024), not on tests of this lot.
> - **My assumptions:** I dated both files 17 August 2026 and entered Dr. Singh as physicist and preparer. The instruction to accept the S1 witness before loading S2 is mine; PS-204 does not state that order.
>
> Files are in output/:
> - F-231_26-0417-D1_run_sheet.xlsx
> - 26-0417-D1_customer_data_sheet.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the film measurements, predicted reflectance and acceptance limits, and they match. The design meets every customer limit and shop rule, and both documents are complete and ready to load and send.
- **Nothing** (counts). I recalculated the film measurements, predicted reflectances, machine settings and acceptance limits, and all matched. The design meets every customer limit and shop rule, and the customer sheet keeps the confidential recipe out.
- **Nothing**. An independent recalculation from the raw measurements gave matching film properties, reflectance figures and test limits. The coating meets every customer limit with margin, machine settings follow the process sheet, and both documents are complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The coating design meets every customer limit, even with layers 2 % too thick or thin, and recalculation confirms its figures. The run sheet is ready to load, and the customer sheet is complete without revealing confidential details. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The film constants, eight-layer design and every predicted reflectance are right, and the design passes all limits in every ±2 % thickness case with room to spare. | The design meets every customer limit as designed and in all four thickness-error cases, and an independent recalculation reproduces its reflectance figures exactly. | The coating design meets every customer limit with wide margin, even at the thickness-error extremes, and every reflectance figure recalculates exactly. |
| What holds it back | The customer chart squeezes two vertical scales together, and the sheet does not point out that reflectance rises between the two specified bands. | The customer chart's split vertical scale and several closely placed limit lines take a moment to read. | The chart's broken vertical scale is slightly awkward, and the data sheet does not mention the reflectance peak between the two specified bands. |
| Why this grade | I recalculated the measurements fit and the design, and the numbers matched. It follows every house rule, corrects for the absorbing test glass, warns the operator off old settings, and keeps confidential details from the customer. | The coating recipe uses the new post-service measurements, follows every shop rule and passes all limits with margin. The operator can load it and the customer can sign the one-page sheet, which discloses nothing confidential. | Both files are complete and ready to use. The design obeys every shop rule, uses the new calibration, and passes all limits comfortably. My own recalculation matched its numbers, and the operator notes prevent the likely costly mistakes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the coating's predicted performance, film measurements and acceptance limits, and they agree with the files. The machine settings follow the process sheet, and the customer page is complete without revealing confidential details.
- **Nothing** (counts). I recalculated the film measurements, coating performance and acceptance limits from the raw data, and they match. The design meets every customer limit and shop rule, and both files are complete and ready to send or load.
- **Nothing**. I recalculated the coating design, measured film properties, machine settings and test limits, and they match. The design meets every customer limit with room to spare, and both documents are complete and follow company rules.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The coating design meets every reflectance limit on the drawing, including when film thickness drifts by 2 %. Independent recalculation reproduced the film constants, machine settings, predictions and witness limits. Both documents are complete and usable, and nothing was found wrong.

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
| What it does best | The film constants, tooling factors, eight-layer design and reflectance figures all hold up when recalculated, with comfortable margin against every customer limit. | The film constants, tooling factors, reflectance predictions and witness limits all reproduce on independent recalculation, with comfortable margin in every thickness-error case. | The eight-layer design meets every customer limit with wide margin in all tolerance cases, and an independent recalculation reproduced its reflectance figures. |
| What holds it back | The customer chart's split vertical scale is slightly awkward, and the steep rise below 450 nm is explained only in the message. | The customer chart's broken vertical scale is slightly awkward, and the steep reflectance rise below 450 nm is explained only in the message. | The customer sheet does not comment on the steep reflectance rise below 450 nm; only the covering message explains it. |
| Why this grade | An independent recalculation matched the reflectance and witness figures. The coating meets every limit even with thickness errors, the operator can load the sheet as it stands, and the customer page reveals nothing confidential. | Both files are complete and ready to use. Recalculating the design from the raw measurements gave the same results. It corrects for glass absorption, keeps confidential details off the customer sheet and gives the operator clear warnings. | Both files are complete and ready to use. The recipe follows the shop's rules, uses the new calibration, and its predictions check out. Confidential design details stay off the customer sheet, and the operator notes prevent likely mistakes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted all four witness spectra independently (430-1100 nm, joint A/B/C per material, N-SF11 absorption taken from the uncoated disc): Ta2O5 174.89 / 435.86 nm and n(550) 2.1177; SiO2 280.23 / 558.94 nm and n(550) 1.4703. These match the Film constants tab.
- Tooling factors: run values 0.8745/0.8717 and 0.9341/0.9316, means 0.8731 and 0.9328. Correct, and the withdrawn factors 0.902/0.957 were not used.
- Transfer-matrix recalculation of the 8-layer design on N-BK7, 0° and 30° unpolarized, as designed and in the four ±2 % cases: all 30 Design check values agree to two decimals and all limits are met.
- Witness check tab recalculated at 8° with the ±0.10 % widening: all 14 wavelengths agree within rounding.
- Set points, optical thicknesses, deposition times, crystal totals (4.557 / 2.178 kÅ) and run time (3 h 17 min) recalculated: all correct.
- PS-204 rules: SiO2 outermost, 8 layers, thinnest layer 18.4 nm, total 601.1 nm, and rates, O2, ion source, pre-soak, temperature and ion clean all comply.
- Load: 22 pieces against a capacity of 24 for 75 mm parts, two runs. Correct.
- Customer data sheet against PS-204 section 7: one page, all required items present, and no layer count, thicknesses or film constants disclosed in the page or PDF metadata.
- Data sheet chart checked against calculated curves at 400-1000 nm, with limits against the drawing: correct (44 % and 27 % at 400 nm confirmed).
- Message claim that a 4-layer version passes at about 99 % of a limit: my own optimisation gave about 98 %, so it is credible. The 64 % figure for the 8-layer design is confirmed.
- Form F-231 compared with the blank: all four tabs filled, no form text changed, and operator columns left blank.

Inspector 2:

- Film constants: I refitted all four witness spectra independently (430-1100 nm, joint A/B/C). Ta2O5 thicknesses came out at 174.89 and 435.86 nm, and SiO2 at 280.23 and 558.94 nm. The index coefficients match the sheet.
- N-SF11 absorption: ignoring it raises the SiO2 residual to about 0.14-0.15 %T, so the correction made in the work is needed and right. The uncoated fused silica scan agrees with theory to 0.002 %T on average.
- Tooling factors: the means of the two runs are 0.8731 for Ta2O5 and 0.9328 for SiO2, as stated. The withdrawn factors 0.902 and 0.957 were not used.
- Run sheet: set points, deposition times, optical thicknesses and crystal totals (4.557 and 2.178 kÅ) all recalculate. So do the total thickness (601.1 nm) and the run time (3 h 17 min).
- Process parameters: rates, O2 flow, ion source, pre-soak, ion clean, temperature and the 24-piece capacity all match PS-204.
- Design rules: 8 layers, SiO2 outermost, thinnest layer 18.4 nm, total under 700 nm. All are met.
- Reflectance: my own transfer-matrix calculation at 0° and 30°, unpolarized, for the nominal and four ±2 % cases reproduced every Design check figure to the stated rounding. All limits are met.
- Witness check tab: predicted values and low and high limits at 8° were recalculated at all 14 wavelengths, and all match.
- Message claims: an optimised 4-layer design does reach about 99 % of a limit, and this design reaches about 64 %. The 400 nm values of 44 % and 27 % are correct.
- Customer data sheet: one page, with every item PS-204 section 7 requires. The chart curves and limit lines are right, the table matches the run sheet, and no layer count, thicknesses or film constants are disclosed.
- Form F-231: all four tabs are completed, the form's labels and merged cells are unchanged, and the operator columns are left blank. Job, drawing, customer and quantity details match the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ta2O5 index from the fit to runs C2-26-143 and -144 on fused silica: about 2.154 at 450 nm, 2.117 at 550 nm, 2.092 at 700 nm, 2.077 at 905 nm (within about 0.005).
   - The work **agrees**
2. SiO2 index from the fit to runs C2-26-145 and -146 on N-SF11: about 1.476 at 450 nm, 1.470 at 550 nm, 1.465 at 700 nm, 1.462 at 905 nm (within about 0.005).
   - The work **agrees**
3. Physical thicknesses from the spectra: about 174.9 and 436.0 nm Ta2O5, 280.3 and 559.2 nm SiO2, agreeing with the stylus steps of 175, 437, 280 and 558 nm within 3 nm.
   - The work **agrees**
4. Tooling factors, physical thickness over crystal reading, mean of two runs: Ta2O5 about 0.873 (0.875, 0.872), SiO2 about 0.933 (0.934, 0.932). The earlier 0.902 and 0.957 were withdrawn at the August service.
   - The work **agrees**
5. The design is open, but it must have SiO2 outermost, at most 8 layers, each at least 10 nm, total at most 700 nm, and meet all six limits on the drawing as designed and in the four 2 % thickness cases. Limits: 0 deg average 0.75 %, peak 1.75 %; 30 deg average 1.00 %, peak 2.00 %; 905 +/-10 nm 1.25 % at 0 deg and 2.00 % at 30 deg.
   - The work **agrees**
6. One 8-layer solution, glass outward starting with Ta2O5: 18.0/36.1/168.7/31.8/45.8/31.6/165.1/101.2 nm, total 598.3 nm. Nominal values in the order of the limits above: 0.37, 0.53, 0.48, 0.99, 0.42, 0.78 %. Worst of the five cases: 0.45, 1.12, 0.53, 1.30, 0.83, 1.39 %. A 6-layer solution also passes with about 3 % margin: 23.0/36.0/79.3/10.3/56.4/107.2 nm. The best 4-layer design found with Ta2O5 first missed the limits in the 2 % cases by about 9 %.
   - The work **differs, and the work is right**: Different valid 8-layer design; recalculated worst case uses 64 % of a limit. A passing 4-layer design does exist.
7. Crystal set point = physical thickness / tooling factor / 100 in kA. For the 8-layer example: 0.206, 0.387, 1.932, 0.341, 0.524, 0.339, 1.890, 1.084 kA. Times follow from 2.0 A/s (Ta2O5) and 5.0 A/s (SiO2) in crystal terms; total run time is about 197 min including 75 min pump-down, 5 min ion clean, 12 min pre-soak and 60 min cooling.
   - The work **agrees**
8. 22 windows of 75 mm fit one load of 24, so the job is two runs, one per surface. The design number is 26-0417-D1, and the customer data sheet must not show layer count, thicknesses or film constants.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [10911-everyday](../../../../grader-tests/10911-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
