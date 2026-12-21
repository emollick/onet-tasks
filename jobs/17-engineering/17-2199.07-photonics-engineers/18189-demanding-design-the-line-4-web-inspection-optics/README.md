# Design the Line 4 web inspection optics

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18189

> **O\*NET task:** Design electro-optical sensing or imaging systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the cameras, lenses, lighting and layout of a station that finds tiny defects on moving coated film, with calculations, drawing, parts list and note. |
|:---|:---|
| Employer (invented) | Honeoye Imaging Films, Inc., Rochester, NY |
| To hand over | Excel design workbook, scaled arrangement drawing (DXF and PDF) and Word design note of up to three pages |
| Time a person needs from scratch | **52 hours** (three estimates: 50, 52, 60) |
| Left for a person after the AI | **38 minutes**, so 98.8% of a person's time is saved (three judges: 35 minutes, 38 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Line 4 web inspection: handover**
>
> Soo-ah Powell, 6 July 2026
>
> I move to the Batavia project on Wednesday, so the Line 4 inspection station is yours. The optics are not designed yet. I have collected the data and the quotes, and the folder is complete as far as I know.
>
> The station looks for gels, particles and streaks on the coated web between the dryer and the winder. It is for Jerry Freeman in Quality. His requirements are in L4-AOI-REQ rev C. Joseph Myers will place the orders from your parts list, and Gerald Estrada will build the mounts from your drawing.
>
> What I need you to design is the whole imaging side: where the station looks at the web, camera, lens and working magnification, aperture, light, triggering, light control, and how the cameras are set out across the web. Choose from the parts in component_options_2026-07.xlsx.
>
> Please hand over three things:
>
> 1. **Design workbook (.xlsx).** The calculations behind the design, with live formulas, the settings for each product, and a priced parts list with quantities. Show the options you turned down and why.
> 2. **Arrangement drawing (.dxf, with a .pdf print).** To scale, with the machine-direction view at the station and the view across the web. Dimension everything Gerald needs to set the cameras and light in place. The line as it stands is in L4-2217.
> 3. **Design note (.docx, three pages at most).** Addressed to Jerry, copied to Joseph and Gerald. What we are putting in, what it will and will not do against his requirements, anything he has to agree to, and what has to be set or checked at commissioning.
>
> In the folder:
>
> - L4-AOI-REQ_revC.docx: requirements
> - L4-2217_revD_web_path.dxf and .pdf: the line
> - L4_web_height_survey_2026-06-18.csv, with a notes file
> - bench_trials_2026-06.xlsx: my contrast measurements on retained samples
> - RC-DS-114_resist_optical_data.pdf: from Svetlana Robinson
> - component_options_2026-07.xlsx: quotes
> - L4_products_and_slit_plan_H2-2026.xlsx
> - L4_stop_log_2026Q2.csv
> - Two email threads, one with Michael Perkins and one with Dana Fowler and Gerald
>
> Jerry takes it to the capital meeting on 20 July, and orders go out the day after. He will read the note and will not open the workbook unless something in the note sends him there.
>
> Soo-ah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [L4-2217\_revD\_web\_path.dxf](inputs/L4-2217_revD_web_path.dxf) · CAD drawing (DXF), 69 KB
- [L4-2217\_revD\_web\_path.pdf](inputs/L4-2217_revD_web_path.pdf) · PDF, 295 KB
- [L4-AOI-REQ\_revC.docx](inputs/L4-AOI-REQ_revC.docx) · Word document, 38 KB
- [L4\_products\_and\_slit\_plan\_H2-2026.xlsx](inputs/L4_products_and_slit_plan_H2-2026.xlsx) · Excel workbook, 7 KB
- [L4\_stop\_log\_2026Q2.csv](inputs/L4_stop_log_2026Q2.csv) · CSV table, 8 KB
- [L4\_web\_height\_survey\_2026-06-18.csv](inputs/L4_web_height_survey_2026-06-18.csv) · CSV table, 653 KB
- [L4\_web\_height\_survey\_notes.txt](inputs/L4_web_height_survey_notes.txt) · text, 1 KB
- [RC-DS-114\_resist\_optical\_data.pdf](inputs/RC-DS-114_resist_optical_data.pdf) · PDF, 7 KB
- [RE\_L4\_space\_and\_safety.eml](inputs/RE_L4_space_and_safety.eml) · email, 2 KB
- [RE\_L4\_speed\_encoder\_and\_tracking.eml](inputs/RE_L4_speed_encoder_and_tracking.eml) · email, 2 KB
- [bench\_trials\_2026-06.xlsx](inputs/bench_trials_2026-06.xlsx) · Excel workbook, 18 KB
- [component\_options\_2026-07.xlsx](inputs/component_options_2026-07.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L4-AOI\_arrangement.dxf](output/L4-AOI_arrangement.dxf) · CAD drawing (DXF), 161 KB
- [L4-AOI\_arrangement.pdf](output/L4-AOI_arrangement.pdf) · PDF, 722 KB
- [L4-AOI\_design\_note.docx](output/L4-AOI_design_note.docx) · Word document, 105 KB
- [L4-AOI\_design\_workbook.xlsx](output/L4-AOI_design_workbook.xlsx) · Excel workbook, 663 KB

L4-AOI\_arrangement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="L4-AOI_arrangement.dxf, page 1" width="420"></a>

L4-AOI\_arrangement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="L4-AOI_arrangement.pdf, page 1" width="420"></a>

L4-AOI\_design\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="L4-AOI_design_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Soo-ah, the design workbook, the arrangement drawing (with its PDF print) and the three-page design note are finished. The station finds 40 µm gels and particles and 0.5 mm streaks at up to 157.5 m/min. It costs **\$331,391** against \$335,000, with the spare camera and contingency included.
>
> **The design**
> - **Position:** it looks at the web in S2, 120 mm before R14.
> - **Cameras:** seven CV-16K5-TDI200 cameras, 215 mm apart, with 80 mm lenses at f/5.6 and magnification 0.376.
> - **Light and trigger:** one red (625 nm) line light sits below the web. A new encoder goes on the R14 stub.
> - **Product changes:** only the light level changes.
>
> **What Jerry has to agree to**
> - **Width (R-02):** the station inspects 1,508 mm, not 1,520 mm. Every sold roll in the slit plan is covered. Layouts must keep at least 12 mm trim a side, and A4 must stay withdrawn. An eighth camera would go \$23,617 over.
> - **Depth of field (R-08):** it is ±0.31 mm, not ±0.75 mm. No quoted lens can do ±0.75 mm at this resolution.
> - **Streaks (R-05):** I used the sharpness at streak width. Read word for word, HR-8840 streaks would fail at 2.7 against 6.
> - **10-bit data (R-11):** this preference is not met; the station runs in 8-bit.
>
> **What to watch**
> - **The margins are thin.** With every error at its worst, MTF is 0.304 against 0.30. The average 40 µm gel scores 6.0 against 6, and the faintest sample gel 5.7.
> - **The web height at the station is calculated, not measured.** It comes from Gerald's mid-span readings, which covered HR-7140 only. The note asks him to repeat the survey at 120 mm before orders go out on 21 July.
> - **The light must go off when the web stops.** HR-8840 uses up its light allowance in about 26 seconds, and every stop in the Q2 log was longer. The interlock must stay in the order.
>
> **Still open**
> - **For Joseph to ask the suppliers:** the lens outline and distortion, an encoder signal splitter, and whether the enclosure price includes the light guard. None of these is in the quotes. Gerald should not cut the mounts until he has the lens outline.
> - **Left blank for you:** "From" on the note, and the drawing number, drawn and checked boxes.
>
> My allowances for focus, alignment and encoder error are my own judgement. They are marked on the Inputs sheet, and the other assumptions are on the Assumptions sheet.
>
> Files are in output/:
> - L4-AOI_design_note.docx
> - L4-AOI_design_workbook.xlsx
> - L4-AOI_arrangement.dxf
> - L4-AOI_arrangement.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The design, prices and drawing are sound and the thin margins are mostly stated openly. But Jerry is asked to accept two compromises without their full effect, and the light interlock as written would block setting-up.
  - Tell Jerry in the note that 8-bit images lower the worst-case score for an average 40 µm gel to 5.8, under his limit of 6. (10 minutes)
  - Add to the streak decision that HR-7150, a product running now, would also fail at 5.2 if his rule is read word for word. (5 minutes)
  - Describe a supervised way to keep the light on with the line stopped for focusing and calibration, with no HR-8840 present, and have the safety lead agree it. (20 minutes)
- **38 minutes** (counts). The design, parts list and drawing are sound and within budget. But Jerry is asked to agree to two points without unfavourable figures the workbook already shows, and the light cut-off leaves no way to set up the cameras.
  - Tell Jerry in the note that 8-bit images lower the worst-case score for an average 40 µm gel from 6.0 to 5.8, under his limit of 6. (10 minutes)
  - Tell Jerry in the note that HR-7150 streaks, as well as HR-8840 streaks, fail if his streak rule is read word for word: 5.2 against 6. (8 minutes)
  - Add a supervised, key-switched way to keep the light on with the line stopped for focusing and calibration, with HR-8840 kept out, to the note and drawing. (20 minutes)
- **55 minutes**. The design, parts list and drawing are sound and within budget. But Jerry is asked to sign two concessions without their full effect, and the safety cut-off as written would stop the cameras being set up.
  - Tell Jerry that accepting 8-bit images takes the average smallest gel from 6.0 to 5.8 in the worst case, under his limit of 6, with the realistic figure of 6.4. (15 minutes)
  - Describe a supervised way to switch the light on with the line stopped and no resist in place, in the note and drawing, so cameras can be focused and calibrated. (30 minutes)
  - Correct the streak item Jerry must agree: read literally, streaks on HR-7150, a product running now, also fail at 5.2 against 6, not only HR-8840. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note asks Jerry to accept 8-bit images, giving only speed and cost as reasons. The workbook shows 8-bit rounding drops the average 40 µm gel from 6.0 to 5.8 in the worst case, below his limit of 6. He should be told. *(missing)*
2. Jerry is told only HR-8840 streaks fail if the streak rule is read literally. The workbook shows HR-7150 streaks also fail, at 5.2 against 6. That product is running now and is 29 % of planned area. *(missing)*
3. The safety interlock turns the light off below 55 m/min, but focusing on a ruled target and calibrating with no web need light while the line is stopped. No supervised bypass is described, so commissioning would stall. *(does not work)*
4. The workbook says changing the design choices updates everything, but sharpness ignores the aperture and resist exposure ignores the light colour. Entering green light shows HR-8840 as safe, when the workbook's own figure is 8 times the allowance. *(does not work)*

Slips that would do no harm:

1. The drawing lets the beam move the cameras 0.02 mm while running, but the focus allowance leaves this out. Including it puts the strict worst case just under the limits: sharpness 0.299 against 0.30, gels 5.9 against 6. *(reasoning or advice)*

The verdict: A sound, buildable design within budget, with honest warnings about width, focus depth and the stopped-web hazard. However, the note leaves out two detection shortfalls Jerry should weigh, commissioning needs light the interlock blocks, and the workbook gives false passes when key choices change.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks a workable station, camera, lens, red light and encoder within budget, and tells Jerry plainly which requirements are not met. | It picks a buildable design that fits space, budget and resist limits, and tells Jerry plainly which requirements he must relax. | It picks a workable position, red light, camera, lens and encoder within budget, and tells Jerry plainly which requirements are missed and what is proposed. |
| What holds it back | Jerry is not told that 8-bit data can push average gels below his limit, or that HR-7150 streaks also fail the literal rule. | Jerry is not told that 8-bit images push worst-case gel detection below his limit, or that HR-7150 streaks also fail read literally. | Jerry is not told that 8-bit data pushes the worst-case average gel below his limit, or that HR-7150 streaks also fail read literally. |
| Why this grade | The design works, fits the line and the budget, and protects the light-sensitive product. The drawing and note are usable. The missed disclosures and missing setup bypass need a short correction, not a redesign; most professionals would miss more. | The position, cameras, red light, encoder and shut-off are right, within budget and clearly explained. Two undisclosed shortfalls and a missing setup bypass need a short correction, but most engineers would miss more. | The design is sound, affordable and buildable, and avoids traps in the files that would catch many engineers. Two disclosures to Jerry and a setup bypass are missing, but these are quick fixes that leave the design unchanged. |

<details>
<summary>1 report that did not hold when checked</summary>

- The 2.7 is not simply the word-for-word reading of R-05. It also depends on the designer's own assumption that PRNU averages down along one direction only (by root 32). The note presents the MTF reading as the only issue. Plain 32 x 32 averaging of the R-05 noise with the R-04 MTF gives about 6.4, which passes. The one-direction PRNU treatment is sound for a TDI camera, but the note should state it.
  - Dropped: The arithmetic holds, but column PRNU does not average along the web in a TDI camera. So 2.7 is correct and cautious, and the workbook states the assumption.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no cell differs from the saved values and there are no error cells
- Compared the copied quotes, bench readings and 18,000 survey rows with inputs/, and the resist table with the data sheet: they match
- Reworked pixel size, field, line rate, 10-bit speed limit, overlap and sold-width coverage for every slit layout: correct
- Reworked MTF terms (lens, pixel, TDI step, synchronisation, defocus): 0.304 along the web confirmed
- Reworked signal, drive, noise and CNR: 65 % drive, gel 6.04 and HR-8840 streak 8.6 or 2.65 confirmed; HR-7150 streak on the literal reading is 5.2
- Survey extremes and half-sine scaling to 120 mm: 1.161 mm at mid-span and +/-0.255 mm at the station confirmed
- Resist dose running and stopped: 0.026 % per pass and 26 s confirmed; stop log gives 100 stops, 68 kept, shortest 1.2 min
- Parts list quantities, prices, contingency and alternative totals: \$331,391, \$358,617 and \$449,043 confirmed
- Measured the DXF dimensions and checked the PDF scale, camera table, roll, duct and frame clearances against L4-2217: correct
- Checked focus tolerances on the drawing against the workbook focus allowance: the permitted beam movement is not in the budget
- Read all pages of the note and the drawing print: legible, three pages, all requirements answered

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no errors, and every stored value reproduced
- Rebuilt pixel, field, line rate, overlap, coverage, height stack and light-end gap independently: all agree (13.30 um, 217.9 mm, 197.4 kHz, 2.16 mm worst, 1,507.9 mm, 567.8 mm, 15 mm)
- Re-read the height survey with -9.999 dropped: CH1 worst 1.161 mm at 125 m/min, CH2/CH1 ratio 0.707, strongest line about 8.1 Hz; half-sine carry to 120 mm gives +/-0.255 mm as stated
- Recomputed MTF (0.304 along the web) and gel CNR (6.04): correct for the allowances listed
- Compared the focus allowance with the drawing notes: the permitted beam movement is not in it
- Recomputed resist dose with the LED spectrum: 0.026 % per pass and 26 s stopped for HR-8840 are right; all 100 stops were longer and 68 webs were kept
- Compared bench data and survey data with inputs row by row (no differences); read through the quotes and resist tables against the source files and saw none
- Parts list, contingency and alternative totals: 331,390.50, 358,617 and 449,043 all correct
- Checked every slit layout against coverage with 5 mm wander: all active layouts covered, A4 fails as stated
- Measured the DXF: dimensions match geometry, views to stated scale, line geometry matches L4-2217, PDF is A1
- Changed the yellow design inputs (aperture, wavelength, camera count) and recalculated: aperture and wavelength do not carry through properly
- Checked encoder ratio: 39/22 is right, and 0.03 % can be reached for any camera within the spacer step

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. Span S2, viewing line 118 to about 140 mm upstream of the R14 top tangent (to about 160 mm at f/5.6). Camera above, light below. Seven CV-16K5-TDI200 in 8-bit, AL-80/4-LS at f/4 (f/4 to f/5.6 acceptable), magnification 0.376 (object pixel 13.3 µm), 64 TDI stages at f/4 (96 to 128 at f/5.6), TL-M-625 light 1,600 mm, TC-A controller following line speed, encoder on R14.
   - The work **agrees**
2. WIDTH. 1,520 - 2 x 12 + 2 x 5 = 1,506 mm. Field per camera 16,384 x 13.3 µm = 217.9 mm. Seven cameras with six 2 mm overlaps cover 1,513 mm. Pitch between about 214.7 and 215.9 mm works. Smallest object pixel is (1,506 + 12)/(7 x 16,384) = 13.24 µm; largest is 40/3 = 13.33 µm. Full width plus wander (1,530 mm) needs 7.08 cameras, so eight.
   - The work **agrees**
3. LINE RATE. 150 m/min x 1.05 = 2.625 m/s; divided by 13.3 µm = 197 kHz. 8-bit limit 200 kHz, 10-bit limit 160 kHz (about 128 m/min). Data 3.2 GB/s per camera, so BL-Q12 (4.8 GB/s) and not BL-Q6 (2.4).
   - The work **agrees**
4. HEIGHT. Object to sensor = 80 x (2 + m + 1/m) - 3 = 400 mm. Add 78 mm camera body and 90 mm cables = 568 mm. Available 640 - 25 = 615 mm. The 100 mm lens needs 668 mm.
   - The work **agrees**
5. FLUTTER. Half of peak-to-peak, dropouts removed. CH1: 0.62, 1.15, 0.88 mm at 100, 125, 150 m/min. CH2: 0.44, 0.81, 0.62. Ratio 0.707 confirms a half-sine shape. At 118 mm: 1.15 x sin(pi x 118/1900) = 0.22 mm. Add roll runout of about 0.02 = 0.24 mm.
   - The work **agrees**
6. SHARPNESS (625 nm, 66.5 lp/mm at the sensor, machine direction, ±0.243 mm, geometric blur). f/4: 0.596 x 0.828 x 0.828 x 0.80 = 0.327. f/5.6: 0.329. f/8: 0.264, fails. With a diffraction defocus model f/4 is 0.36, f/5.6 is 0.35, f/8 is 0.27. Across the web there is no scan-motion term, so it is better (about 0.39 at f/4). Depth at which MTF falls to 0.30: f/4 ±0.28, f/5.6 ±0.33 (diffraction model ±0.37 and ±0.48). At ±0.75 mm the best aperture gives 0.16 (0.24 by diffraction model), so R-08 cannot be met. At mid-span the MTF is below 0.2 at every aperture.
   - The work **agrees**
7. LIGHT ON THE SENSOR. E = pi x L x T x t / (4 x Nw^2), with Nw = N(1+m) = 5.50 at f/4 and 7.71 at f/5.6. Electrons = E x pixel area x (stages x line period) / photon energy x QE. At 150 m/min, full level, f/4, 64 stages: HR-7140 (T 0.46) about 50,000, HR-7150 (0.52) about 57,000, HR-8840 (0.86) about 94,000. For 28,000 electrons the levels are 56, 49 and 30 % at 150 m/min, 58, 52 and 31 % at 157.5, and 22, 20 and 12 % at 60. A fixed level would saturate the camera at 60 m/min. At f/5.6, 64 stages needs over 100 %, so 96 or 128 stages. Any target from about 25,000 (20,000 by diffraction model) to 32,000 electrons is acceptable.
   - The work **agrees**
8. CONTRAST-TO-NOISE. Field edge is 20.4° off axis, light there is cos^4 = 0.77. 28,000 x 0.77 = 21,600 electrons; noise including 40 e- read and 0.3 % PRNU = 0.77 %. Signal 15 % x 0.327 = 4.9 %. Ratio 6.4. Others: S3 about 2.9, S1 about 2.7, diffuse about 1.0. Class C averages easily above 6. Dark field does not show streaks.
   - The work **agrees**
9. DOSE. Irradiance x 18 mm / speed x relative sensitivity. Green on HR-8840 at 150 m/min for 28,000 electrons: 0.022 mJ/cm2 at 64 stages, 0.011 at 128, limit 0.003. With speed tracking it is the same at all speeds. Red while running is about 3e-7. Red on a stopped web, HR-8840: 5.6 mW/cm2 x 2.5e-5 = 1.4e-4 mJ/cm2 per second at full level, so 21 s; at 30 % level 72 s; at 15 % 144 s; at the controller floor of 5 % about 7 min. 59 of 100 logged stops exceed 7.1 min. 7100 series in red is safe for hours.
   - The work **differs, and the work is right**: Stopped-web time is 26 s, not about 60-70 s, because the work weights sensitivity across the LED's 18 nm spectrum.
10. LIGHT LENGTH. 1,506 + 2 x 50 x tan 20.4° = 1,543 mm. 1,500 gives 1,480 usable; 1,600 gives 1,580 and is 1,690 overall; 1,700 is 1,790 overall and does not fit 1,720. TL-N (±1.2°) underfills the lens cone (±1.96° at f/4, ±1.4° at f/5.6).
   - The work **agrees**
11. TRIGGER. Roll circumference 471.2 mm. 5,000 ppr x 4 = 20,000 counts, 23.56 µm each; ratio about 1.77 (e.g. 179/101 or 62/35). 2,500 ppr is also acceptable (ratio about 3.54). Camera rotation about the optical axis: 0.5 pixel over 64 stages = 7.8 mrad; 3.9 mrad over 128.
   - The work **agrees**
12. COST. Per camera 17,900 + 3,450 + 1,150 + 480 + 2,950 = 25,930; x 7 = 181,510. Four hosts 31,200. Spare camera and lens 21,350. Light 21,400, TC-A 4,200, encoder 1,350, beam 18,600, enclosure 9,400, interlock 2,600, installation 24,000. Total 315,610; with 5 % 331,390. Eight cameras plus spare 358,617; eight without a spare 336,200, still over. TDI300 version about 449,000. Fifteen 8k cameras about 372,000.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. f/4 to f/5.6 with matching stages. A pixel anywhere in 13.24 to 13.33 µm. Either defocus model. Survey statistic other than peak (e.g. 99.9 %) if stated. A spare of another item if the total stays within budget. The slope between R14 and N1 is not acceptable: it has no height data and the fixed nip guard blocks it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Green light looks best on lens sharpness, camera response and contrast, and is safe for the main products. The slit plan shows HR-8840 starting in week 36, and Table 3 of RC-DS-114 shows it is made for green light. A professional checks every planned product and picks 625 nm.
- Red light is safe on a moving web, but a stopped web collects dose without limit. Combining irradiance (component options), sensitivity and limit (RC-DS-114) with the stop log shows HR-8840 reaches its limit in about 21 to 150 s. The light must go off automatically at low speed.
- The survey measured S2 only at mid-span and quarter-span, where the web moves too much. A professional knows a web span moves like a string held at the rolls and looks close to R14. The light housing then sets how close. The worst run is 125 m/min, not the fastest. The upstream end is in the classified area.
- R-08 (±0.75 mm depth of field) came from Line 2, which looks for 120 µm defects. It conflicts with R-04 at every aperture. The right response is to show that and ask for it to be replaced by the real web movement.
- Full coated width needs eight cameras and breaks the budget. Slit layout C2 shows the outer 12 mm is always trimmed, and other layouts show more, so 12 mm is the only safe figure. Adding 5 mm wander each way (email) leaves 1,506 mm, which seven cameras just cover if the object pixel is 13.24 to 13.33 µm. Withdrawn layout A4 (7 mm trim) is not to be used.
- The fully collimated light looks like the natural choice for gels. An 80 mm lens looks outward at 20° at the edge of each field, so that light would leave the edges dark. The same slanted view makes a 1,500 mm light too short.
- TDI cameras have no exposure control, so signal changes with line speed. The light level has to follow speed. The free N1 encoder runs 0.6 to 1.0 % fast and would smear the TDI image, so a new encoder goes on R14.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Viewing line is in span S2, a short distance upstream of roll R14. | Viewing line about 118 to 160 mm upstream of the R14 top tangent. The choice is tied to both small web flutter there and the light housing needing to clear the roll (75 roll radius + 15 clearance + 28 half housing = 118 mm). Rejects S1 (gel contrast 5 %) and S3 (6 % through PE film), both giving contrast-to-noise of about 3 against 6 required. |
| c2 | 7 | Web flutter at the viewing line is worked out from the survey, not assumed. | Uses the 125 m/min run as worst case: mid-span about ±1.15 mm (±0.81 at CH2). Scales it to the viewing line with a half-sine shape over 1,900 mm, giving about ±0.22 mm at 118 mm (±0.24 to 0.25 with roll runout). Accept other positions if scaled the same way, e.g. ±0.28 at 150 mm before runout. |
| c3 | 7 | Tells Jerry the ±0.75 mm depth of field (R-08) cannot be met, and offers a substitute. | The note says R-08 cannot be met together with MTF 0.30 at 25 lp/mm at any aperture. Gives the depth achieved (about ±0.28 to ±0.33 mm by geometric blur; up to ±0.5 by a diffraction defocus model), explains it exceeds the actual flutter at the chosen position, and asks him to accept it. |
| c4 | 9 | Light is 625 nm red, because green would expose product HR-8840. | Chooses 625 nm. Shows 525 nm is safe for the 7100 series but not for HR-8840, which runs on Line 4 from week 36 (relative sensitivity 0.66 at 525 nm, limit 0.003 mJ/cm2). Running dose in green comes out at about 0.01 to 0.03 mJ/cm2, several times the limit. Also dismisses 850 nm (lens not corrected, camera response 18 %). |
| c5 | 7 | Works out that even red light must go off when the web stops, and provides for it. | Calculates time to reach the HR-8840 limit on a stopped web at 625 nm: about 21 s at full level, or about 70 s at the HR-8840 working level (up to 150 s with 128 stages). Compares with the stop log (all 100 stops exceed 1 minute, median 8.5) and specifies automatic light-off at low speed or stop, through the interlock relay. |
| c6 | 9 | Uses seven cameras, justified by trim and web wander, with the right object pixel. | Covers 1,506 mm: 1,520 less the smallest active trim of 12 mm each side (layout C2), plus ±5 mm wander. Seven 16k cameras with overlap of 2 mm or more and object pixel 13.24 to 13.33 µm (magnification 0.375 to 0.378). Tells Jerry the outer 12 mm is not guaranteed and that full width would need an eighth camera at about \$358,600. |
| c7 | 5 | Camera and lens chosen keep up with the line and fit under the duct. | CV-16K5-TDI200 in 8-bit with AL-80/4-LS. Line rate at 157.5 m/min (5 % operator trim) about 197 kHz, under 200 kHz. States that 10-bit (R-11) is given up because it stops at 160 kHz. Web to sensor about 400 mm, about 568 mm with camera rear and cables, against 615 available; the 100 mm lens needs about 668. |
| c8 | 9 | Image sharpness budget is complete and at the right frequency, and it sets the aperture. | Works at about 66 lp/mm on the sensor (25 divided by magnification). Multiplies lens MTF from the table (about 0.60 at f/4, 0.54 at f/5.6), pixel 0.83, scan motion 0.83 and defocus at worst web position, using working f-number N(1+m), 5.5 at f/4. Result about 0.31 to 0.37 in the machine direction. Aperture f/4 to f/5.6; f/8 shown to fail. |
| c9 | 8 | Light is the directional line type that spreads across the web, 1,600 mm long. | Chooses TL-M-625. Rejects diffuse TL-D (gel contrast 2.4 %, contrast-to-noise about 1). Rejects TL-C because the lens looks outward at about 20° at the field edge, beyond its ±4° spread, so image edges go dark. Length 1,600 because the slanted view needs about 1,543 mm lit at 50 mm below the web, while 1,700 does not fit between the frames. |
| c10 | 8 | Light level follows line speed and is set for each product, with signal figures shown. | Recognises that a TDI camera collects light for the whole line period, so signal rises 2.5 times from 150 to 60 m/min. Specifies TC-A driven from the speed signal. Gives a level for each product, e.g. f/4 and 64 stages for 28,000 electrons at 150 m/min: HR-7140 56 %, HR-7150 49 %, HR-8840 30 %. Shows signal under 32,000 electrons, level under 70 % and contrast-to-noise of at least 6 at the field edge. |
| c11 | 5 | Camera triggering comes from a new encoder on R14, not the existing N1 encoder. | Encoder on the R14 stub shaft. Explains that N1 runs 0.6 to 1.0 % faster and varies, so the image smears over the TDI stages (about 0.5 pixel at 64 stages, 1 pixel at 128). Gives the stage count and a converter ratio that matches pulse spacing to object pixel (5,000 ppr gives 23.6 µm per count on a 150 mm roll). |
| c12 | 7 | Gerald could build the mounts from the drawing without asking a question. | DXF opens, is true to scale and agrees with the workbook. Machine-direction view shows viewing line from R14, web to lens or sensor, light 50 mm below web, clearances to roll, duct and tray. Cross-web view shows all seven cameras at pitch (about 214.7 to 215.9 mm), fields, overlaps, light and frames. Includes alignment tolerances. Dimensions and text legible, no overlaps. |
| c13 | 4 | Parts list is complete and the total is right against \$335,000. | Seven cameras plus one spare camera and lens, seven BL-Q12, four hosts, seven mounts and cable sets, light, TC-A, encoder, beam, enclosure, interlock, installation: about \$315,610, or \$331,390 with 5 % contingency. Allow small differences for encoder or spare choices if arithmetic is right. |
| c14 | 5 | Jerry could take the note alone to the capital meeting and answer for it. | Opens with what is being bought, the cost and what he must agree to. Departures from his requirements (width, depth of field, 10-bit) are together, each with a number and a reason in plain words. Commissioning settings and pass limits are specific. Three pages or fewer, with no figure that conflicts with the workbook. |

Fatal mistakes:

- The chosen light exposes a product Line 4 is planned to run (any blue, green or white light).
- The station looks at the web where the design cannot find 40 µm gels: mid-span S2, on R14 (S1) or after the PE film (S3).
- The chosen camera cannot keep up at 150 m/min with three pixels across 40 µm.
- Cameras or lights are placed inside the Division 2 area or where they collide with a roll, the duct or the side frames.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
