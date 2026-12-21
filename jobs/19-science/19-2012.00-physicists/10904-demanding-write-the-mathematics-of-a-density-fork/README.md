# Write the mathematics of a density fork

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › demanding assignment for O\*NET task 10904

> **O\*NET task:** Describe and express observations and conclusions in mathematical terms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a technician’s plain-English bench observations of a vibrating density probe into equations, coefficients, limits and supportable data sheet statements. |
|:---|:---|
| Employer (invented) | Cherokee Strip Instrument Company, Enid, OK |
| To hand over | Word technical note and Excel workbook with live formulas |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Evelyn Crabtree, Engineering Director, Cherokee Strip Instrument Company <evelyn.crabtree@cherokeestripinstrument.com>  
> **To:** Samantha Abernathy  
> **Date:** Monday, October 12, 2026  
> **Subject:** The mathematics of the FD-40
>
> Hi Samantha,
>
> I hope the weekend in Medicine Park did you good. You'd earned it.
>
> I have a piece of writing for you, and I saved it because nobody here would do it better. Minh has finished the bench runs on the FD-40 density fork and, bless him, he wrote down what he saw in plain English, nine observations in all. What we don't have yet is the mathematics. I'd like you to turn his observations, and what we conclude from them, into equations and numbers that other people can use.
>
> Please send me two things by end of day Tuesday the 20th:
>
> 1. **A technical note in Word (.docx).** It should say mathematically how the fork responds to the liquid it sits in, and give the closed expressions for density and viscosity that Adam will put in the transmitter, with values and uncertainties for the coefficients. Then take Minh's observations O-1 to O-9 and Kimberly's draft data sheet statements K-1 to K-7 one at a time, and restate each as the equation or inequality that the runs support. If a K statement needs different wording from what's there now, give us the wording.
>
> 2. **An Excel workbook (.xlsx)** with the coefficients, and Tammy's six September field readings taken through your equations to density and viscosity, each with its uncertainty. Please leave the formulas live so Adam can check his code line by line.
>
> Adam's interface document, FW-0427, lists what the transmitter measures and what he still needs from you. Kimberly will copy your wording straight into the data sheet, so please make it something she can stand behind with a customer. Both of them will be at the design review on Thursday the 22nd, and so will Scott. He's sent along the old FD-30 formula and is really looking forward to reading this.
>
> Our usual note format is in ENG-012. Take whatever length it needs. I'd guess six to ten pages.
>
> Everything is in the folder. All the runs are on fork 0007, and the field readings were taken with the same fork.
>
> Thank you, truly. I know it's a lot to fit in beside the pressure rig.
>
> Warmly,  
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ENG-012\_technical\_notes.docx](inputs/ENG-012_technical_notes.docx) · Word document, 38 KB
- [FD-40-102\_fork\_tines\_revB.pdf](inputs/FD-40-102_fork_tines_revB.pdf) · PDF, 35 KB
- [FD-40\_data\_sheet\_draft\_C.docx](inputs/FD-40_data_sheet_draft_C.docx) · Word document, 38 KB
- [FD-40\_run\_log.xlsx](inputs/FD-40_run_log.xlsx) · Excel workbook, 12 KB
- [FW-0427\_signal\_interface\_revB.pdf](inputs/FW-0427_signal_interface_revB.pdf) · PDF, 44 KB
- [LN-118\_bench\_notebook.docx](inputs/LN-118_bench_notebook.docx) · Word document, 40 KB
- [Re\_FD-30\_formula.eml](inputs/Re_FD-30_formula.eml) · email, 2 KB
- [Reference\_fluids\_ORM-26-07715\_and\_QA-2231.pdf](inputs/Reference_fluids_ORM-26-07715_and_QA-2231.pdf) · PDF, 47 KB
- [field\_readings\_2026-09.csv](inputs/field_readings_2026-09.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TN-2026-14\_FD-40\_fork\_equations.docx](output/TN-2026-14_FD-40_fork_equations.docx) · Word document, 163 KB
- [TN-2026-14\_FD-40\_fork\_equations\_reading\_copy.pdf](output/TN-2026-14_FD-40_fork_equations_reading_copy.pdf) · PDF, 697 KB
- [TN-2026-14\_FD-40\_workbook.xlsx](output/TN-2026-14_FD-40_workbook.xlsx) · Excel workbook, 58 KB

TN-2026-14\_FD-40\_fork\_equations\_reading\_copy.pdf (the first 1 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="TN-2026-14_FD-40_fork_equations_reading_copy.pdf, page 1" width="300"></a>

TN-2026-14\_FD-40\_fork\_equations.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TN-2026-14_FD-40_fork_equations.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Evelyn,
>
> I've finished the technical note (TN-2026-14, nine pages) and the workbook. I also added a PDF of the note. The equations in the Word file are native Word equations, but I could not open them in Word itself, so please page through it once before it goes round. If an equation doesn't show, the PDF has it.
>
> **The result.** The bandwidth measures the layer of liquid that viscosity drags along with the tines, and that is the correction the frequency needs for density. Density and viscosity both come out in a single pass, with no viscosity typed in, using exactly Adam's eight coefficients. On the bench, density agrees with the reference values within 0.1 kg/m³ for thin liquids and 1.0 kg/m³ at 513 mPa·s. Viscosity agrees within 2.5 %.
>
> **Please tell Kimberly before Thursday.** Only K-4 stands, once it says "Newtonian". Replacement wording for all seven is in Table 6.
> - **K-1, accuracy:** ±1.0 kg/m³ holds to 50 mPa·s, or to 80 mPa·s for liquids up to 1000 kg/m³. At 500 mPa·s it is ±2.0 kg/m³, again for liquids up to 1000 kg/m³.
> - **K-3, pressure:** Minh's frequency did hold still, but water gets denser under pressure, so the fork must be stiffening to hide it. Uncorrected, density reads 4.5 kg/m³ low at 100 bar. The line pressure has to be entered at commissioning.
> - **K-7, suspensions:** the batch Minh tested read 23.7 kg/m³ low, and the transmitter cannot detect this. Suspension fertilizers should come off the sheet for now, and Enid Farmers should hear that too.
>
> **Field readings (95 %)**
>
> | Reading | Density, kg/m³ | Viscosity, mPa·s |
> |---|---|---|
> | FR-1 UAN-32 | 1329.4 ± 0.6 | 3.64 ± 0.12 |
> | FR-2 Condensate | 737.2 ± 0.5 | 0.616 ± 0.024 |
> | FR-3 Crude oil | 893.5 ± 0.7 | 38.6 ± 1.2 |
> | FR-4 Heavy crude | 951.4 ± 1.6 | 321 ± 10 |
> | FR-5 Suspension | 1392.4, **not valid** | 128, apparent only |
> | FR-6 Produced water | 1081.4 ± 0.5 | 0.638 ± 0.023 |
>
> **For Adam:** the status bit 4 test is equation (11). Bandwidth must go in as a positive number; his definition may give a negative one.
>
> **For Scott:** Section 6 shows where each term of his FD-30 formula comes from.
>
> **What I assumed**
> - The entered line pressure is within 2 bar of the true value.
> - The crude oils are Newtonian.
> - The compressibility of water, the properties of air and the expansion of 316L are handbook values, because they were not in the folder.
>
> **Limits**
> - Everything rests on one fork. The note lists the runs still needed, starting with a second fork and pressure in a liquid other than water.
> - The data sheet offers Class 150 and 300 flanges beside a 100 bar maximum. From memory, neither class is rated that high, and Class 600 in 316L may also fall short. Please have someone check ASME B16.5.
>
> Files are in output/:
> - TN-2026-14_FD-40_fork_equations.docx
> - TN-2026-14_FD-40_fork_equations_reading_copy.pdf
> - TN-2026-14_FD-40_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The equations, coefficients, field results and live workbook are sound and answer the request. But one sentence meant for the customer data sheet promises a warning the instrument cannot give, and one test is misdescribed. Both are quick text fixes.
  - Reword the K-1 customer statement so the status bit claims only to flag viscosity, temperature and pressure limits, not trapped gas or a wrongly entered line pressure. (10 minutes)
  - Correct the suspension paragraph: the records show one pour read three times, not three fills, so trapped air remains a possible cause of the low reading. (10 minutes)
- **20 minutes** (counts). The equations, coefficients and field results are sound and answer everything asked. But one sentence meant for customers promises a warning the instrument cannot give, and one explanation rests on repeat fills that never happened.
  - Reword the K-1 data sheet text so the status bit promises only viscosity, temperature and entered-pressure limits, not trapped gas or a pressure nobody entered. (10 minutes)
  - Correct the suspension paragraph: the three readings came from one pour, not three fills, so trapped air remains a possible cause of the low reading. (10 minutes)
- **25 minutes**. The equations, coefficients, field results and main data sheet verdicts are sound and usable. But one sentence customers will read promises a warning the instrument cannot give, and two statements misreport the bench records.
  - Reword the K-1 data sheet text so the status bit claims only to flag viscosity, temperature and entered-pressure limits, not trapped gas or a pressure nobody entered. (10 minutes)
  - Correct the suspension paragraph: one stirred pour was read three times, not three fills, so trapped air remains a possible cause of the low density reading. (10 minutes)
  - Change the pressure inequality, equation (16), from 3 to 5 parts per million, which is what the logged runs show, and refresh the PDF copy. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The customer wording for K-1 says a status bit shows when ±1.0 kg/m³ no longer applies. It stays clear with trapped gas (52.5 kg/m³ low on the bench) or an unentered line pressure (3 kg/m³ low). It should claim only the viscosity, temperature and pressure limits. *(reasoning or advice)*
2. The note plays down trapped air as a cause of the low suspension reading because "three fills" agreed. The records show one stirred pour read three times, so agreement proves little and trapped air remains a possible cause. *(fact or figure)*

Slips that would do no harm:

1. Equation (16) says frequency stayed within 3 ppm from 0 to 100 bar. The logged runs differ by up to 4.5 ppm, matching the technician's "within 5 ppm". The tighter figure needs a temperature correction the note never mentions. *(fact or figure)*
2. The 0.58 kg/m³ ceiling on the fixed part of the density uncertainty, and the "worst case" table, were worked out at zero pressure without saying so. At 100 bar the ceiling is about 0.60. The accuracy limits still hold. *(fact or figure)*
3. The frequency slope for the thickest oil is given as 7.4 Hz per decade with no temperature. The note's own formula gives 7.5 at 25 °C, and about 9.2 at the 20 °C of the table directly above. *(fact or figure)*
4. The Figure 1 caption gives bandwidth repeatability as ±0.9 % at 95 %, but Appendix A's 0.40 % standard deviation makes it ±0.8 %. The two should match. *(fact or figure)*

The verdict: The equations, coefficients and six field readings are right, and the workbook is live and checkable. Before release, fix the customer sentence that overpromises what the status bit detects and the unsupported \"three fills\" argument against trapped air; the other slips are small.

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
| What it does best | It derives one single-pass density and viscosity solution from the physics, fits the eight available coefficients exactly, and matches the bench runs within 1 kg/m³. | It derives simple one-pass density and viscosity formulas that match 75 bench runs closely, and catches the hidden pressure effect the technician missed. | It derives one physical model giving density and viscosity in a single pass, fits the eight slots, and exposes the hidden pressure effect. |
| What holds it back | The customer wording for K-1 promises a status bit that stays silent with trapped gas or an unentered line pressure, so it needs correcting before release. | The customer wording for K-1 promises a status bit that stays clear with trapped gas or an unentered line pressure, so it overclaims. | The customer wording for K-1 promises a status bit that stays clear with trapped gas or an unentered line pressure. |
| Why this grade | It finds the hidden pressure effect and the suspension error, answers all sixteen statements, and gives a live, checkable workbook. One data sheet sentence overclaims and one cause is dismissed too easily, but both are quick fixes. | The formulas, coefficients, field results and live workbook are sound and directly usable, and every observation and claim is answered. One customer sentence needs narrowing and one argument about trapped air is weak, but most professionals would miss more. | The equations, coefficients, field results and live workbook are usable as they stand, and unsafe data sheet claims are caught. One customer sentence overclaims and trapped air is dismissed too easily, but both are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own two-equation model (frequency and bandwidth) and refitted the 85 runs: the coefficients agree with C1 to C8 within their stated uncertainties.
- Ran all 89 logged runs through equations (6) to (9) with the submitted coefficients: the Table 7 maxima (0.10, 0.24, 0.60 and 0.95 kg/m³; viscosity within 2.5 %) are reproduced.
- Recalculated the workbook in LibreOffice: every stored value matches its live formula, and the covariance matrix is valid (C1/C4 correlation 0.98).
- Recomputed the six field readings: densities, viscosities, uncertainties and bit 4 all agree with Table 3 and the message.
- Repeated the model checks: the ratio of G from frequency and bandwidth is 1.000, the oils are predicted with their frequencies left out, the exponents are 0.500, and the extra-drag term is about 8 %. All agree.
- Checked O-1 to O-9 against the run log and notebook: the numbers hold except the pressure limit in (16), the upper slope in O-2 and the 'three fills' claim in O-9.
- Checked the FD-30 section (K1, K18, K19, KV and the 10 heavy / 218 light figures): reproduced within the choice of averaging.
- Reran the 'Data sheet limits' sheet at 100 bar instead of 0: all verdicts stay the same, but U0 rises above the stated ceiling.
- Set LINE\_P to 0 for FR-2 in the workbook: density falls to 734.2 and bit 4 stays at 0.
- Viewed note pages 1 to 6 as images: the PDF equations are legible. The Word file holds 138 native equation objects; they are blank only in a viewer without a maths component.

Inspector 2:

- Refitted all eight coefficients myself to the 85 valid runs: the results agree with Table 2, and the sum of squares is 164 for 162 degrees of freedom, as claimed.
- Ran all 89 bench runs through equations (6) to (9): largest errors of 0.10, 0.24, 0.60 and 0.95 kg/m³ and 2.5 % viscosity match Table 7.
- Recomputed the six field readings: densities, viscosities and bit 4 match the note, the workbook and the message.
- Rederived the sensitivity formulas for frequency, bandwidth, temperature and pressure: correct. The field uncertainties follow from FW-0427.
- Checked the theory (layer mass and drag, G for a cylinder, C4 and the added-mass factor, layer thickness): correct.
- Reproduced O-1 to O-4 (10,289 and 7,297; 0.48 and 0.46; −197 and −178 ppm/°C) and the note's explanations of them: correct except the 7.4 Hz per decade slope.
- Checked O-5 against the run log: the raw frequencies spread by 4 to 4.5 ppm, not 3. The 4.5 kg/m³ pressure effect is right.
- Checked O-6 to O-9: the numbers reproduce, but the log does not show three separate fills of the suspension.
- Tested the bit 4 rule on the void bubble run R-422 and on FR-2 with LINE\_P at 0: the bit stays clear in both cases although density is wrong.
- Recalculated the data sheet limits at 100 bar: the U0 bound of 0.58 is slightly exceeded, and the K-1 limits still hold.
- Word equations: blank in the page images only because the converter lacks a maths module. The file holds 138 well-formed native equations, and the PDF shows them.
- Workbook: formulas are live and trace to the coefficient sheet. No errors found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MODEL. Let t = T − 20 (°C), P = bar gauge, ω = 2πf, K = (1 + k1·t + k2·t²)(1 + z·P), R = K(f0/f)². Frequency: R = 1 + A(1 + a·t)ρ + B√(ρη/ω). Damping: R·BW/f = D0·f0/f + B√(ρη/ω). Subtracting gives ρ = [R(1 − BW/f) − 1 + D0·f0/f]/[A(1 + a·t)]. With V = R·BW/f − D0·f0/f, η = (2πf/ρ)(V/B)². COEFFICIENTS from a joint least squares fit to all valid runs except the suspension (95 %): f0 = 1187.463 ± 0.002 Hz; A = 1.36201e-4 ± 0.00004e-4 m³/kg; B = 0.06331 ± 0.00003 m²/kg; D0 = 1.300e-4 ± 0.004e-4; k1 = −3.859e-4 ± 0.003e-4 per °C; k2 = −2.02e-7 ± 0.08e-7 per °C²; a = 4.7e-5 ± 0.2e-5 per °C; z = 5.5e-6 ± 0.1e-6 per bar. Those uncertainties are fit only; somewhat larger ones that include the reference liquids are equally good. Fitted residuals: thin liquids and water within 0.1 kg/m³, VS-200 within 1 kg/m³. Separate fits give B = 0.06332 from damping and 0.06331 from mass. FIELD READINGS (density kg/m³; viscosity mPa·s; Q = f/BW). FR-1: 1329.4 ± 0.55; 3.63 ± 0.12; Q 650. FR-2: 737.2 ± 0.5; 0.616 ± 0.024; Q 1712 (density 734.2 if pressure is ignored). FR-3: 893.5 ± 0.7; 38.6 ± 1.2; Q 246. FR-4: 951.4 ± 1.55; 321 ± 10; Q 85, outside ±1.0. FR-5: equations give 1392.4 and 128, not valid (suspension). FR-6: 1081.4 ± 0.55; 0.640 ± 0.024; Q 1483 (1083.3 if A is held constant with temperature). PRESSURE. Water at 20 °C: 998.2 × 4.59e-10 × 1e7 Pa ≈ 4.5 kg/m³ at 100 bar; A × 4.5 / 1.137 ≈ 5.4e-4 in f², cancelled by the fork, so z ≈ 5.5e-6 per bar. Error if omitted = (R/A)·z ≈ 0.045 kg/m³ per bar, reading low. ERROR BUDGET at 95 %. R/A ≈ 8,300 kg/m³. Frequency 4 ppm gives 0.07. Temperature 0.15 °C gives about 0.49. Bandwidth 1.5 % gives 0.015 × (R/A) × BW/f: 0.10 in water, 0.50 at FR-3, 1.47 at FR-4, 1.77 at 500 mPa·s. Combined in quadrature (as ENG-012 requires), the total reaches 1.0 at BW/f ≈ 0.0071, Q ≈ 141, ρη ≈ 107 kg·Pa·s/m³ for an 870 kg/m³ oil (123 mPa·s), and at Q ≈ 152, ρη ≈ 101 for a 1,320 kg/m³ liquid (76 mPa·s). A safe bit 4 test is BW/FRES > about 0.0065 to 0.007, or computing the full uncertainty and comparing it with 1.0. Adding errors directly instead gives a limit near Q 280 and about 30 mPa·s; accept it if the choice is explained. SUSPENSION. R-487 to R-489 give 1388.5 to 1388.7 kg/m³ against 1412.3 by cup. Bit 4 happens to trip on FR-5 because its bandwidth is wide, but that is not a test for non-Newtonian liquid: two signals are fully used up by two unknowns. ORIENTATION. Raw horizontal minus vertical is −10.8 ppm; horizontal runs were 0.05 to 0.08 °C warmer and water runs move −177 ppm/°C near 20 °C, leaving +0.7 ± 2.1 ppm, or about 0.00 ± 0.05 kg/m³. One ppm is about 0.017 kg/m³. Drive level 4 against 1: about +1 ppm with a 95 % spread of about 2 to 4 ppm. O-3. Plotting V against ρη/ω gives a slope of 0.500 ± 0.001. O-1. The line’s 3 kg/m³ scatter is the neglected viscous mass. O-2. The excess is (B/A)√(ρη/ω), about 465√(ρη/ω). ACCEPTABLE ALTERNATIVES. Any algebraically equivalent form, including period in place of frequency. A fork loss term D0 that scales as (f0/f)² or as a constant changes density by less than 0.1. Including the next-order terms (of order 1/(4Q²), up to about 0.3 kg/m³ at Q = 85) is a bonus, and stating them as the limit of the model is good practice. Fitting in stages is fine if the viscous term is kept in the thin-liquid fit. A pressure coefficient stated per pascal is 5.5e-11. From the drawing, isolated solid tines would give A ≈ 1.25e-4 and B ≈ 0.056, so the fitted values are physically sensible.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Viscosity loads the fork as mass as well as damping (run log R-430 to R-449 with certificate ORM-26-07715). Minh describes the two effects separately in O-2 and O-3. A professional recognises the oscillating boundary layer, uses one coefficient for both, and uses bandwidth to cancel the viscous part of density. Fitting A to the thin liquids with a straight line first and adding viscosity later counts it twice.
- The null pressure result (O-5, R-456 to R-465). The files never mention compressibility; the certificates only say values are at atmospheric pressure. A professional knows water gains about 4.5 kg/m³ by 100 bar and deduces an equal and opposite fork effect. It matters for FR-2 at 68 bar, and FW-0427 says there is no pressure transmitter.
- The ±1.0 kg/m³ claim to 500 mPa·s (draft data sheet K-1) conflicts with the ±1.5 % bandwidth accuracy in FW-0427, once that is carried through the density equation. The bench scatter looks good enough to hide it. The professional gives a limit on BW/f and on ρη.
- The empty cell is not vacuum (O-8). Air at the Enid barometer reading is about 1.16 kg/m³, and the fork’s own loss is worth a further 1 kg/m³. Each is as large as the accuracy being claimed.
- Two temperature slopes (O-4). Only the air slope belongs to the fork. Warm water then still shows a residual of up to 1.9 kg/m³ at 60 °C, which is the tines’ thermal expansion acting on A. It matters for FR-6 at 57.7 °C.
- The suspension fertilizer (O-9, R-487 to R-489, FR-5, K-7). The spindle readings show shear thinning. The less obvious point is that density is wrong too, by about 24 kg/m³, because the equal mass and loss rule holds only for Newtonian liquids. Related trap: in O-6 the horizontal runs were 0.06 °C warmer, which explains the 11 ppm.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does one stated response law cover both frequency and bandwidth, with a shared viscous coefficient? | Gives two linked equations equivalent to (f0/f)²·K(T,P) = 1 + Aρ + B√(ρη/ω) for frequency and (f0/f)²·K·(BW/f) = D0·(f0/f) + B√(ρη/ω) for damping, with ω = 2πf. Says that the SAME B appears in both because the oscillating (Stokes) boundary layer adds equal mass-like and loss-like parts, and shows the runs agree (B fitted separately from frequency and from bandwidth both come to about 0.0633, or an equivalent test). Other symbols or scaling are fine. |
| c2 | 10 | Are density and viscosity given as one-pass closed forms using only FRES, BW, TEMP and LINE\_P? | Density equivalent to ρ = [R(1 − BW/f) − 1 + D0·f0/f] / A(T), where R = K(T,P)(f0/f)²; then η = (2πf/ρ)·[(R·BW/f − D0·f0/f)/B]². No viscosity input to density, no iteration, no lookup table, no more than eight coefficients. Symbols may differ. |
| c3 | 7 | Are the four main coefficients right, with 95 % uncertainties and enough digits? | At 20 °C and 0 bar gauge: f0 (vacuum) = 1187.463 Hz within 0.010; A = 1.362×10⁻⁴ m³/kg within 0.1 %; B = 0.0633 m²/kg within 0.5 %; D0 = 1.30×10⁻⁴ within 3 %. Each has a 95 % uncertainty and six or seven significant digits for f0 and A. Equivalent re-scaled coefficients count if they convert to these. |
| c4 | 10 | Does it find that the unchanged frequency under pressure hides a real pressure effect on the fork? | Rejects "the fork doesn’t feel pressure". Uses water’s compressibility (about 4.6×10⁻¹⁰ per Pa, so about +4.5 kg/m³ at 100 bar), which alone should lower the frequency about 270 ppm; the steady frequency therefore means the fork stiffens by about 5.5×10⁻⁶ per bar in f² (2.7 ppm per bar in f; accept ±5 %). States the cost of leaving it out: about −0.045 kg/m³ per bar, roughly −4.5 at 100 bar. Rewords K-3 to require line pressure to be entered (LINE\_P) or to limit the pressure range. |
| c5 | 8 | Is temperature handled through the fork alone, with curvature and expansion of the tines? | Says the air runs give the fork’s own stiffness change, and the water figure (−178 ppm/°C) also contains the water’s own density and viscosity changes, so neither an average nor the water figure is used. Stiffness in f²: linear −3.86×10⁻⁴ per °C (±1 %) and quadratic about −2.0×10⁻⁷ per °C² (±10 %). Also finds that A rises about 4.7×10⁻⁵ per °C (accept 4 to 5.5), matching three times the thermal expansion of 316L. Without it hot water reads about 1.9 kg/m³ wrong at 60 °C. |
| c6 | 6 | Does it correct O-8, treating the empty cell as air with built-in fork damping, not zero density? | States that the empty cell holds air of about 1.15 to 1.16 kg/m³ (lab barometer near 97 kPa), so the zero-density frequency is about 1187.46 Hz, not 1187.36; the mistake is worth about 1.2 to 1.3 kg/m³. Also treats the 0.158 Hz empty bandwidth as the fork’s own loss and subtracts it from the viscous term; leaving that out shifts density by about 1 kg/m³. |
| c7 | 9 | Are the densities right for field readings FR-1, FR-2, FR-3 and FR-6? | FR-1 1329.4, FR-2 737.2, FR-3 893.5, FR-6 1081.4 kg/m³, each within ±0.5. FR-2 needs the 68 bar pressure term (734.2 without it). FR-6 needs the tine expansion term (1083.3 without it). |
| c8 | 5 | Are the field viscosities right, and do all readings carry sound uncertainties? | FR-1 3.63, FR-2 0.616, FR-3 38.6, FR-4 321, FR-6 0.640 mPa·s, each within 3 %. FR-4 density 951.4 within ±1.0. Uncertainties at 95 % near: density ±0.55, ±0.5, ±0.7, ±1.55, ±0.55 kg/m³ for FR-1, 2, 3, 4, 6 (each within about 25 %); viscosity about ±3 to 4 %. |
| c9 | 10 | Does it show K-1 fails at high viscosity and give the limit as an inequality? | Carries the FW-0427 accuracies through the density equation and finds the bandwidth error dominates: about (8,300 kg/m³)×0.015×(BW/f). With about ±0.5 from temperature, ±1.0 kg/m³ holds only for BW/f below about 0.007 (Q above about 140 to 150), that is ρη below about 100 to 107 SI units, or about 120 mPa·s for an 870 kg/m³ oil (accept 100 to 150). At 500 mPa·s it is about ±1.8. Gives Adam a status bit 4 test in BW and FRES, and rewords K-1. A stricter limit from adding errors directly is accepted if explained. |
| c10 | 8 | Does it rule out both density and viscosity for suspension fertilizer, with the physical reason? | Says K-7 and the FR-5 outputs (about 1392 kg/m³ and 128 mPa·s by the equations) are not valid measurements. Supports this from R-487 to R-489: the equations give about 1388.6 kg/m³ against 1412.3 by cup, about 24 low. Explains that a clay suspension is non-Newtonian, so at about 1 kHz its viscosity differs from the spindle values and its elastic part makes the mass-like and loss-like terms unequal, which breaks the density correction. Says these runs are kept out of the coefficient fit, and that the transmitter’s own signals cannot reveal the fault. |
| c11 | 5 | Are "no difference" results O-6 and O-7 restated as limits, with O-6 corrected for temperature? | Notices that the six horizontal runs were about 0.06 °C warmer, which accounts for the 11 ppm. After correction the difference is zero within about 2 to 4 ppm, so the density effect is below about 0.1 kg/m³ at 95 %. O-7 is also given as a limit (a few ppm, below about 0.1 kg/m³, over drive levels 1 to 4 in water). K-5 is reworded to a limit of this kind. |
| c12 | 4 | Are K-2, K-4 and K-6 limited to what the runs show? | K-2: raw frequency does depend on viscosity (up to about 112 kg/m³ on Minh’s line); only the corrected density is free of it, within the stated uncertainty. K-4: ±5 % is supported for Newtonian liquids, about 0.4 to 500 mPa·s (about ±3 to 4 %). K-6: liquids were run only from 5 to 60 °C (air 5 to 70 °C), so −10 °C is not supported. |
| c13 | 3 | Do the workbook’s live formulas reproduce the note’s results from the raw signals? | Changing a coefficient or a signal cell changes density, viscosity and uncertainty. Intermediate quantities have their own labelled cells so code can be checked step by step. Values agree with the note. |
| c14 | 4 | Could Adam code, and Kimberly quote, from the note without asking a question? | Every symbol is defined once with its unit and the units balance. Equations are real Word equations, numbered, and readable. All nine O and seven K items are answered one by one, the K items with finished customer-ready wording. It explains O-3: the slope becomes 0.50 once the fork’s own loss is removed and ρη is used in place of η. |

Fatal mistakes:

- The density equation ignores viscosity, or needs the customer to type viscosity in, so thick oils read tens of kg/m³ wrong (a 320 mPa·s crude reads about 90 high).
- The note confirms the draft data sheet as written, including ±1.0 kg/m³ to 500 mPa·s and no pressure effect.
- The expressions given to firmware do not reproduce the note’s own worked values, or have units that do not balance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
