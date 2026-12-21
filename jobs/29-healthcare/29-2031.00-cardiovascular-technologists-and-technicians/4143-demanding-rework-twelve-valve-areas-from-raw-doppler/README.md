# Rework twelve valve areas from raw Doppler

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiovascular Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 4143

> **O\*NET task:** Assess cardiac physiology and calculate valve areas from blood flow velocity measurements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate heart valve areas for twelve patients from raw ultrasound flow measurements, judge which figures can be trusted, and choose two patients for repeat imaging. |
|:---|:---|
| Employer (invented) | Rita Blanca Mobile Diagnostics, Dalhart, TX |
| To hand over | Excel workbook with live formulas and a Word memo of up to three pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **27 minutes**, so 97.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 25 minutes, 27 minutes, 28 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Fuller, Director of Noninvasive Cardiology  
> **To:** Heather Arnold, RDCS  
> **Date:** Monday, October 12, 2026, 8:15 AM  
> **Subject:** Valve areas for the 22nd
>
> Good morning Heather,
>
> I hope you got some rest after last week. I have a big favor to ask, and you're the one I trust with it.
>
> Valve conference is Thursday the 22nd and there are twelve patients on it, all scanned on Coaches 1 and 2 last week. Dr. Stephens would like the valve areas worked up from the Doppler itself instead of read off the cart printouts. His note is in the folder, so please read that first. He says what he's after better than I can.
>
> Everything we have is in there: Emily's roster, the beat-by-beat cart export, the Doppler strips, Sean and Delia's worksheets, the prior echo values, Julia's CT summary and our VQ-14 protocol. You can measure off the strips if you need to. Nobody will be able to pull more images out of PACS before Wednesday, so please work with what's there.
>
> I need two things from you by end of day Wednesday:
>
> 1. **An Excel workbook (.xlsx)** with the working for all twelve. I'd like to be able to click on a valve area and follow it back to the images and beats it came from, so please leave the formulas live. Put a summary at the front, one line per patient.
>
> 2. **A memo to Dr. Stephens (.docx), three pages at the most.** For each patient: the valve area you'd stand behind, the flow, how severe that makes it, and how sure you are. Tell him which of the plans on Emily's roster the new numbers don't support, and which of those can't wait.
>
> Josiah is free to take a cart and the Coach 1 pencil probe out to two patients next week, before the conference. Two is truly all I can manage. Please put in the memo which two you'd send him to, why those and not the others, and exactly what he should bring back.
>
> Dr. Bennett will be in the room on the 22nd, so Dr. Stephens will be leaning on your memo. Thank you for this. The breakfast burritos are on me Thursday.
>
> Warmly,  
> Rebecca
>
> Rebecca Fuller, RCS  
> Rita Blanca Mobile Diagnostics, Dalhart, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_conference\_roster.xlsx](inputs/01_conference_roster.xlsx) · Excel workbook, 7 KB
- [02\_cart\_measurement\_export.csv](inputs/02_cart_measurement_export.csv) · CSV table, 50 KB
- [03\_doppler\_strips.pdf](inputs/03_doppler_strips.pdf) · PDF, 3.0 MB
- [04\_coach\_worksheets.pdf](inputs/04_coach_worksheets.pdf) · PDF, 21 KB
- [05\_prior\_echo\_values.xlsx](inputs/05_prior_echo_values.xlsx) · Excel workbook, 7 KB
- [06\_CT\_valve\_summary.pdf](inputs/06_CT_valve_summary.pdf) · PDF, 2 KB
- [07\_VQ-14\_valve\_quantification.docx](inputs/07_VQ-14_valve_quantification.docx) · Word document, 37 KB
- [08\_Stephens\_valve\_list.eml](inputs/08_Stephens_valve_list.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Stephens\_valve\_areas\_2026-10-22.docx](output/Memo_Stephens_valve_areas_2026-10-22.docx) · Word document, 41 KB
- [Valve\_areas\_workbook\_2026-10-22.xlsx](output/Valve_areas_workbook_2026-10-22.xlsx) · Excel workbook, 3.0 MB

Memo\_Stephens\_valve\_areas\_2026-10-22.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Stephens_valve_areas_2026-10-22.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Stephens_valve_areas_2026-10-22.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The workbook and Dr. Stephens's memo (three pages) are done. **Please get the memo to him today rather than Wednesday.** None of the twelve plans on Emily's roster is supported by the new numbers, and three can't wait for the 22nd:
>
> - **#7 (cath 10/23, urgent TAVR):** This is moderate AS, area 1.15 cm², not critical. The 5.7 m/s signal is her mitral regurgitation.
> - **#9 (recheck in 12 months):** This is severe low-flow AS, area 0.68, in a woman who passed out on 9/20. Her CT calcium is high for a woman, but the scanner flag uses one limit for everyone.
> - **#5 (TAVR work-up):** This is moderate AS, area 1.21, the same as April. The high velocity comes from her anemia. The roster says her transfusion was held until after the echo, and nothing in the folder says whether she got it.
>
> #2 and #4 are also severe with symptoms, and should be decided by the 22nd.
>
> **Josiah's two are #8 and #12**, both by Wednesday the 21st. #8 never had a right parasternal window. #12 has no area we can report, because the LVOT sample was taken in the jet. The memo lists what he should bring back from each.
>
> **In the workbook:** click a valve area on the front sheet to reach its beats, formulas and strips. The formulas are live, and you can switch individual beats in or out.
>
> **Judgment calls to know about:**
> - **#1:** I used the 2.0 cm LVOT from both prior studies, not last week's 1.7. CT supports 2.0.
> - **#2 and #11:** I measured these off the printed stills. The same tracing on a strip the cart had measured came within 1%. The #11 slope reading could run a few percent off, which wouldn't change the grade.
> - **#10:** The measured area is 0.98, which is severe by area alone. I called it moderate because it projects to 1.1 at normal flow and the gradient stayed low.
> - **Severity limits:** VQ-14 doesn't reprint the ACC/AHA and ASE limits, so I quoted them from memory on the Rules sheet. Please have someone check them before the 22nd.
>
> The memo is dated today and goes out under Heather's name, so she should read it before it's sent.
>
> Files are in output/:
> - Valve_areas_workbook_2026-10-22.xlsx
> - Memo_Stephens_valve_areas_2026-10-22.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All twelve patients are worked through and traceable to their images. The urgent calls and the two repeat visits are well chosen. The known slips are small wording or rounding points that change no severity grade or decision.
- **Nothing** (the middle answer). The valve areas, severity calls, urgent warnings and two repeat visits hold up and trace back to the images. The remaining slips are small and would not change any patient's grade or what the doctor does next.
- **Nothing**. All twelve valve areas trace to the right images and beats, the dangerous errors in the earlier printouts are caught, and urgent calls come first. The remaining slips are small and change no grade, plan or repeat visit.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Reword two memo sentences so patient 8 isn't weighed against a CT, stating that none is on file and a calcium scan must be ordered if the repeat doesn't settle it. (5 minutes)
  - Make patient 3's beat-pairing formulas skip any beat switched off, correct the notes explaining the switches, then test that area, flow and summary all move. (20 minutes)
- **27 minutes** (counts)
  - In both memo passages, say patient 8 has no CT on file and that a calcium scan would have to be ordered before it could settle the question. (7 minutes)
  - Link patient 3's beat-pairing table to the on/off column so a switched-off beat drops out of area and flow, correct the labels and instructions, then test it. (20 minutes)
- **28 minutes**
  - In the memo's two passages on patient 8, say he has no CT on file and that a calcium scan would have to be ordered before it could settle the question. (8 minutes)
  - Link patient 3's beat-pairing table to the on/off switches so a dropped beat leaves the area and flow, correct the notes explaining the switches, and test it through to the summary. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the doctor to weigh patient 8's result against 'the CT' and calls CT calcium the tie-breaker. Patient 8 has no CT on file, and the memo never says so or that one would need ordering. *(reasoning or advice)*
2. The workbook says switching a heartbeat off updates everything, including the summary. For patient 3, switching beats off changes only velocity and gradient; the valve area and flow do not move, so a live check would mislead. *(does not work)*

Slips that would do no harm:

1. The memo says velocity and gradient are averages of the beats used. For patient 3 it gives 3.3 m/s and 25 mmHg from all ten beats; the five beats behind the area average 3.1 and 22. The grade stays moderate. *(fact or figure)*
2. For patient 8's repeat scan, the memo says reaching 4.0 m/s would make the narrowing severe 'on every measure'. At that speed the average gradient would probably be about 36, still under the severe limit of 40. *(reasoning or advice)*
3. The memo gives patient 6's valve area adjusted for body size as 0.60. The workbook's own figure is 0.5945, which rounds to 0.59. The conclusion does not change. *(fact or figure)*

The verdict: All twelve valve conclusions, the urgent calls and the two repeat visits are right and traceable to the images. The memo leans on a CT scan patient 8 never had, and patient 3's beat switches do not change the valve area as promised.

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
| What it does best | It finds the real measurement error behind each misleading printout, including a leaking mitral valve mistaken for critical aortic narrowing, and ranks the urgent calls correctly. | It finds the real error behind each preliminary reading, such as patient 7's leak signal mistaken for a critical valve, and ranks the urgent calls first. | It catches the measurement error behind each patient's printout, including a mitral leak mistaken for a critical aortic valve, and traces every area to its beats. |
| What holds it back | For patient 8 it calls CT calcium the tie-breaker without saying no CT exists, and patient 3's beat switches do not change the valve area. | For patient 8 it leans on a CT that does not exist, and patient 3's beat switches do not change the valve area as promised. | It names CT calcium as patient 8's tie-breaker without saying he has no CT, and patient 3's beat switches do not change his valve area. |
| Why this grade | All twelve patients get a defensible answer, or an honest "no area". The urgent three and Josiah's two visits are well chosen, and the figures trace back to images. The confirmed mistakes are small and change no decision. | All twelve valves are reworked with traceable figures, the dangerous plans are flagged first, and the two repeat visits are well chosen. The confirmed mistakes change no severity grade or urgent call. Most professionals would miss some of these traps. | All twelve valves are reworked soundly, the urgent wrong plans are flagged first, and the two repeat scans are well chosen. The missing CT and one faulty switch are easily fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all twelve areas, stroke volumes, indexed flows and DVIs from the cart export, worksheets and priors: every reported area and flow figure matches.
- Compared the workbook's Export sheet with the CSV line by line (578 rows) and checked the cm/s to m/s conversion: no differences.
- Traced the per-beat references on the patient sheets: the right patient, beat and parameter each time.
- #2 pencil still IMG 0031: peak about 4.4 m/s and VTI about 99 cm are consistent with the printed scales. Area 0.79 holds.
- #11 IMG 0018: worked the mid-diastolic slope by hand and got a PHT of about 162 ms and an area of about 1.36. The 1.35 holds.
- #7 IMG 0019: the signal starts at the QRS and lasts about 440 ms, against 300 ms of LVOT ejection. The MR call holds.
- #10: stage-by-stage areas, the post-PVC beat exclusion and the projected area of 1.11 all recompute.
- #4 RVOT continuity (1.04) and PISA (1.05), and #6 indexed EOA (0.60), recompute.
- Changed beat switches and recalculated in LibreOffice: #2, #10 and #11 respond. #3's valve area does not respond to its AV beat switches.
- Checked the CT summary and the roster's CT column: CT exists only for #1, #9 and #10.
- Checked memo length (3 pages), layout, roster plans, sites, dates and Josiah's two picks against the folder: all consistent.

Inspector 2:

- Recalculated all twelve valve areas, stroke volumes, BSA, SVi, DVI and gradients from the cart export: every reported area matches (1.09, 0.79, 1.15, 1.04, 1.21, 1.32, 1.15, 0.95, 0.68, 0.98, 1.35, none for #12).
- Compared the workbook Export sheet with the cart CSV cell by cell: no differences; Coach 2 cm/s values are converted to m/s correctly.
- Viewed strips for #1, #2, #5, #7, #10, #11 and #12. The #2 hand trace, #11 mid-diastolic slope, #7 MR timing, #10 post-PVC beat and #12 filled-in LVOT signal are all read correctly.
- Checked #4 by RVOT continuity (1.04) and PISA (1.05), and the #10 projected area (1.11): all correct.
- Re-derived #3 matched beats: the five pairs and the 1.15 area are right, but the velocity and gradient beside them come from all ten beats.
- Switched two #3 AV beats from Y to N and recalculated in LibreOffice: velocity and gradient moved, valve area and stroke volume did not.
- Checked roster plans, dates, histories, sites, CT values and priors in the memo against inputs: correct except the CT reference for #8 and the #6 indexed EOA.
- Checked that Summary links point to the right patient sheets and beat links to the right Export rows: they do. The memo is three pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: AVA = LVOT area x LVOT VTI / aortic VTI, with LVOT area = pi x (d/2)^2. Body surface area (BSA) by DuBois. SV = stroke volume, SVi = SV / BSA (below 35 mL/m2 is low flow). Figures come from the supplied export and strips.
   - The work **agrees**
2. 1. CV26-20409: BSA 1.48. With d 2.0: SV 65, SVi 44, AVA 1.09, indexed 0.73, DVI 0.347, peak 2.8 m/s, mean 18 mmHg. Moderate, normal flow. Cart: 0.79 with d 1.7. Using the CT LVOT area of 3.35 cm2 gives 1.16, also acceptable. Confidence high. TAVR work-up not supported.
   - The work **agrees**
3. 2. CV26-20412: BSA 2.04. d 2.2, LVOT VTI 20.5, SV 78, SVi 38. IMG 0031: peak 4.4, VTI 99 (true value; tracing the outer edge gives up to about 105), mean 44, AVA 0.79, DVI 0.21. Severe. Cart: 1.05 from the apical signal. Twelve-month recheck not supported.
   - The work **agrees**
4. 3. CV26-20417: BSA 1.79. d 2.1. Example pairs (LVOT R-R / aortic R-R): 640/640, 720/705, 810/800, 870/880, 905/930. Mean LVOT VTI about 19.4, aortic about 58.5. AVA 1.15, SV 67, SVi 38, DVI 0.33, peak about 3.1 (3.3 over all beats), mean about 22. Averaging every within-10% pair gives 1.13; regression on R-R gives 1.15. Moderate. Cart: 0.91. TAVR CT not supported.
   - The work **agrees**
5. 4. CV26-20421: BSA 1.63. LVOT SV 87, RVOT SV 50 (d 2.3, VTI 12.1), so regurgitant volume about 37 mL and fraction about 42%. Forward SVi about 31. MV VTI 48.4. MVA by half-time 1.72, by LVOT continuity 1.80, by RVOT 1.04. PISA = 2 x pi x 1.17^2 x 38 x (115/180) / 199 = 1.05; without the angle 1.64. Mean gradient 6.6 mmHg at 72 bpm, TR 3.3 m/s. Severe. Two-year recheck not supported.
   - The work **agrees**
6. 5. CV26-20426: BSA 1.76. SV 104, SVi 59, output 9.7 L/min. RVOT SV 101, biplane 98. AVA 1.21, DVI 0.38, peak 4.1, mean 38. Subtracting the outflow velocity lowers the peak gradient from about 68 to about 58 mmHg. April 2026 study at Hgb 12.6: 3.0 m/s, AVA 1.19. Moderate by area at high flow. Recheck after the anemia is treated, not next week. A worker who says 'meets a severe velocity criterion, but flow-driven, do not label severe until flow is normal' earns full credit.
   - The work **agrees**
7. 6. CV26-20430: BSA 2.22, BMI 36.9. d 2.0, SV 79, SVi 35, EOA 1.32, indexed 0.59 to 0.60, DVI 0.42, peak 2.9, mean 18, acceleration time 82 ms, ejection time 308 ms. Baseline 2023: EOA 1.34, DVI 0.43. Moderate mismatch, normal valve function. Valve-in-valve consult for stenosis not supported by these numbers.
   - The work **agrees**
8. 7. CV26-20433: BSA 1.74. d 2.0, LVOT VTI 24.0, SV 75, SVi 43. IMG 0028: peak 3.1, mean 22, VTI 66. AVA 1.14, DVI 0.36. Moderate. IMG 0019 is the mitral leak: 5.7 m/s, 440 ms, starting about 12 ms after the R wave. August 2025: 2.9 m/s, AVA 1.21. Urgent: cath booked 10/23.
   - The work **agrees**
9. 8. CV26-20438: BSA 2.00. d 2.2, SV 80, SVi 40, apical peak 3.7, mean 31, VTI 84. AVA 0.95 as a ceiling, DVI 0.25. Grade not final. Repeat needed.
   - The work **agrees**
10. 9. CV26-20440: BSA 1.58. d 1.9, SV 43, SVi 27, AVA 0.67, indexed 0.43, DVI 0.24, peak 3.2, mean 23. Right parasternal signal agrees. Calcium 1,460 AU. Severe. Urgent: syncope, with only a 12-month recheck planned.
   - The work **agrees**
11. 10. CV26-20446: BSA 2.06, EF 28%. d 2.1. Rest: SV 45, SVi 22, flow 150 mL/s, AVA 0.80. 5 mcg: 164, 0.84. 10 mcg: 183, 0.90. 15 mcg: 197, 0.95. 20 mcg without the post-PVC beat: SV 60 (up 32%, so contractile reserve is present), 208 mL/s, AVA 0.98, peak 3.1, mean 21. Projected area = 0.80 + (0.98 - 0.80) / (208 - 150) x (250 - 150) = 1.11. A regression over all stages gives the same. Pseudo-severe (moderate). TAVR work-up as severe AS not supported.
   - The work **agrees**
12. 11. CV26-20451: BSA 1.65. SV 61, SVi 37, MV VTI 47.7. Half-time on the later slope about 170 ms, MVA about 1.3. Continuity 1.28. Mean gradient 5. Severe. Cart: 85 ms, 2.59. Three-year recheck not supported.
   - The work **agrees**
13. 12. CV26-20455: BSA 1.94. LVOT SV 118 (SVi 61) against biplane 64. Aortic peak 3.8, mean 33, VTI 84. Cart: 1.40. No area reportable. Rough estimate from biplane volume 0.76, which may run low because biplane usually underestimates. Repeat needed.
   - The work **agrees**
14. Repeats: 8 and 12. Others are settled by what is on file, or, for 5, should wait. Adding a CT calcium suggestion for 8 or 12 is acceptable as an extra. Severity cut-offs assumed: aortic severe is AVA 1.0 or below, peak 4.0 m/s or more, or mean 40 mmHg or more; mitral severe is MVA 1.5 or below.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Patient 1 (cart export, prior echo values, CT summary): the LVOT was measured at 1.7 cm below a septal bulge, against 2.0 cm twice before. The error is squared and mimics rapid progression and low flow. A professional holds the diameter constant, checks the velocity ratio and uses CT.
- Patient 3 (cart export): atrial fibrillation with LVOT beats recorded at short R-R intervals and valve beats at long ones. Averaging everything gives a falsely small 0.91 cm2. A professional matches beats by R-R interval.
- Patient 4 (export, worksheet, expert knowledge): half-time and LVOT continuity agree near 1.7 to 1.8, and so does PISA without its angle correction (1.64). Significant aortic regurgitation biases the first two upward. A professional uses RVOT flow and angle-corrected PISA. Patient 11 (strip) is the other mitral case: the half-time was drawn on the early steep part of a two-slope signal, so a very consistent five-beat result is wrong.
- Patients 5 and 12 (export, strips, roster, worksheets): nearly identical outflow readings (about 1.6 m/s, VTI 33 to 34 cm) with opposite meanings. In 5 the high flow is real and confirmed by RVOT and biplane volumes, with hemoglobin 6.8. In 12 it is a sampling error contradicted by the biplane volume.
- Patients 2 and 7 (strips, export, worksheets) pull against each other: the usual rule is to take the highest velocity from any window. That is right for 2, where the best signal is a pencil-probe still the cart could not measure and the worker must trace it. It is wrong for 7, where the highest signal is the mitral leak. Only timing on the strip and the ejection times in the export show it.
- Patients 9 and 10 (CT summary, expert knowledge): the scanner flags calcium at 2,000 AU for everyone. 1,460 AU in a woman supports severe stenosis, while 1,180 AU in a man argues against it. Patient 10 also needs the post-PVC beat removed and the area projected to normal flow.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Patient 1: rejects the 1.7 cm outflow diameter and reports moderate stenosis with no real progression. | Uses an LVOT (outflow tract) diameter of about 2.0 cm and gets an aortic valve area (AVA) of about 1.09 cm2 (accept 1.05 to 1.20). Flow is normal: stroke volume about 65 mL, indexed about 44 mL/m2. Calls it moderate and not progressing. Supports this with at least two of: both prior echoes used 2.0 cm; CT LVOT 335 mm2; velocity ratio (DVI) 0.35 against 0.36 and 0.38 before; biplane stroke volume 62 mL; calcium 610 AU, low for a woman. |
| c2 | 8 | Patient 2: measures the unmeasured right parasternal strip (IMG 0031) and reports severe stenosis. | Traces IMG 0031 and gets peak velocity about 4.4 m/s (accept 4.3 to 4.6), VTI (area under the velocity curve) about 99 cm (accept 93 to 106), and mean gradient about 44 mmHg (accept 39 to 48). Uses that signal in place of the apical one: AVA about 0.79 cm2 (accept 0.73 to 0.84). Calls it severe, with stroke volume about 78 mL and normal flow (about 38 mL/m2). |
| c3 | 8 | Patient 3, atrial fibrillation: pairs outflow and valve beats of similar R-R interval and reports moderate stenosis. | Sees that the LVOT beats were recorded at a faster rate (mean R-R 692 ms) than the valve beats (mean 986 ms), so a plain average of all beats is wrong. Pairs beats with R-R intervals within about 10%, or adjusts for R-R in another sound way. AVA about 1.15 cm2 (accept 1.05 to 1.22), moderate. Must be visible in the workbook. |
| c4 | 9 | Patient 4: rejects both agreeing mitral areas (1.72 and 1.80) because of the aortic leak, and reports about 1.0. | Explains that the significant aortic regurgitation shortens the pressure half-time AND inflates LVOT stroke volume, so the two methods agree by coincidence and both read too large. Reports a mitral valve area (MVA) of about 1.05 cm2 (accept 0.98 to 1.12) from RVOT stroke volume (about 50 mL / 48.4 cm = 1.04) or PISA with the 115 degree angle correction (about 1.05), ideally both. Calls it severe (1.5 or below). |
| c5 | 7 | Patient 5: recognizes true high flow from severe anemia and does not call the stenosis severe on velocity. | AVA about 1.21 cm2 (accept 1.17 to 1.24) at high flow: stroke volume about 104 mL, about 59 mL/m2, output about 9.7 L/min. Shows that the high flow is real (RVOT stroke volume about 101 mL or biplane 98 mL) and ties it to hemoglobin 6.8. Says the 4.1 m/s is raised by flow, so moderate by area, to be rechecked after the anemia is corrected. Bonus detail, not required: outflow velocity 1.6 m/s should be subtracted in the gradient. |
| c6 | 7 | Patient 6, prosthetic valve: uses measured 2.0 cm and concludes moderate size mismatch, not a failing valve. | Effective orifice area about 1.32 cm2 (accept 1.28 to 1.36), not the cart's 1.46, which used the valve's label size. Indexed about 0.59 to 0.60 cm2/m2. Calls it moderate patient-prosthesis mismatch using the obese cut-offs (BMI about 37; moderate 0.56 to 0.70, severe 0.55 or below). Says the valve itself is not obstructed: DVI 0.42, acceleration time about 82 ms, unchanged since the 2023 and 2024 studies. |
| c7 | 9 | Patient 7: identifies the 5.7 m/s signal as mitral regurgitation, not aortic stenosis. | Rejects IMG 0019 on timing: it lasts about 440 ms against about 300 ms for outflow, and starts at the QRS instead of about 80 ms later. Uses the right parasternal signal, IMG 0028: peak about 3.1 m/s, mean about 22 mmHg, VTI 66 cm. AVA about 1.14 cm2 (accept 1.10 to 1.18), stroke volume about 75 mL, normal flow, moderate. |
| c8 | 6 | Patient 8: does not finalize a grade, because only the apical window was recorded. | Gives about 0.95 cm2 as provisional or a ceiling only, with normal flow (about 40 mL/m2), peak 3.7 m/s and mean about 31 mmHg. Explains that area and gradient disagree, that the true velocity is probably higher, and that the true area may be smaller. Cites the 2025 study, where the right parasternal window read 3.8 m/s against 3.3 apical. Says severe is likely but unproven, and that 'moderate' does not stand. |
| c9 | 7 | Patient 9: calls it true severe low-flow stenosis, using the female calcium threshold. | AVA about 0.67 cm2 (accept 0.65 to 0.70), indexed stroke volume about 27 mL/m2 (low) with normal ejection fraction (about 65%). Calls it severe, paradoxical low-flow low-gradient. States that 1,460 AU is in the severe range for a woman (1,200 or more) and that the scanner's 2,000 flag is a male threshold. Notes that the LVOT diameter matches prior studies or that biplane stroke volume (43 mL) agrees. |
| c10 | 9 | Patient 10: drops the post-PVC beat, projects area to normal flow, and concludes pseudo-severe. | Excludes the 20 mcg LVOT beat with VTI 22.4 cm that follows a premature beat. Peak-dose area about 0.98 cm2 (not 1.06), at flow about 208 mL/s. Because this is still below normal flow, projects to 250 mL/s: about 1.11 cm2 (accept 1.06 to 1.16). Concludes not truly severe (moderate), supported by mean gradient only about 21 mmHg at peak and calcium 1,180 AU, low for a man. |
| c11 | 8 | Patient 11: re-measures the mitral half-time on the later, flatter slope and reports severe mitral stenosis. | Sees that the cart's line follows the steep early drop. Measures the mid-diastolic slope on IMG 0018: half-time about 170 ms (accept 150 to 190). MVA about 1.3 cm2 (accept 1.15 to 1.45), ideally checked by LVOT continuity (61 mL / 47.7 cm = 1.28, valid here because there is no significant leak). Calls it severe (1.5 or below), not mild. |
| c12 | 8 | Patient 12: refuses the 1.40 cm2 because the outflow sample sat too close to the valve. | Says no continuity area can be reported. The LVOT stroke volume of 118 mL is impossible beside a biplane stroke volume of 64 mL with no significant leak and hemoglobin 14.1. Blames sampling in the accelerating flow next to the valve (gate moved up; strip filled in with no closing click). Says the true area is probably below 1.0 (about 0.76 using biplane volume, as a rough guide only), so 'moderate' does not stand. |
| c13 | 4 | Sends Josiah to patients 8 and 12, with the right images to acquire at each. | Names 8 and 12 only. For 8: pencil-probe CW from right parasternal (plus suprasternal). For 12: outflow PW repeated with the gate moved back to clean laminar flow with a closing click, plus pencil-probe right parasternal CW. Explains why tempting others are not sent: for example 1 (prior echo and CT settle it), 5 (wait for anemia to be corrected). |
| c14 | 4 | Memo lets the doctor see at a glance which booked plans lose support and which are urgent. | Within three pages. Covers unsupported plans in both directions: 1, 3, 5, 6, 7 and 10 no longer support the valve work-up booked; 2, 4, 9 and 11 are undercalled and their long rechecks do not fit; 8 and 12 wait for images. Puts 7 (cath booked 10/23 on the wrong signal) and 9 (fainting, severe) among the most urgent. Wording stays preliminary and leaves treatment to the physician. |

Fatal mistakes:

- Reports patient 7 as critical or severe aortic stenosis from the 5.7 m/s signal, leaving the urgent catheterization and valve replacement plan supported.
- Passes the cart's calculated areas through as the answer for most of the twelve patients.
- Invents measurements or images that are not in the files, for example a right parasternal velocity for patient 8.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
