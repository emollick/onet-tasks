# Choose a tiny scanning mirror design to build

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16497

> **O\*NET task:** Investigate characteristics such as cost, performance, or process capability of potential microelectromechanical systems (MEMS) device designs, using simulation or modeling software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Model five candidate MEMS scanning mirrors for performance, process capability and cost, then tell the VP of Engineering which one to build. |
|:---|:---|
| Employer (invented) | Guanella Ranging Systems, Denver, CO |
| To hand over | Word memo of up to four pages, plus a rerunnable model (Excel workbook, or Python script with CSV results) |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 48) |
| Left for a person after the AI | **85 minutes**, so 96.9% of a person's time is saved (three judges: 80 minutes, 85 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Kennedy <fkennedy@guanellaranging.com>  
> **To:** Maxine Jackson <mjackson@guanellaranging.com>  
> **Cc:** Steven Singh, Mason Mendez  
> **Date:** Mon, 11 May 2026 08:06  
> **Subject:** MM4 mirror: which one do we tape out?
>
> Maxine,
>
> Frank Ryan picks the MM4 scan mirror on Thursday 21 May. There are five concepts, A to E, and we can afford one mask set. I need you to model all five and tell him which one to build.
>
> For each concept, cover three things:
>
> - Performance against Amy's requirements, MM4-REQ-003 rev C.
> - What Tierra Alta's process will really give us on scan resonance, and what that means for yield.
> - Cost of an accepted module over the programme.
>
> Mason has frozen the layouts except for hinge length. If a concept needs a different length, give him the number, and judge the concept at that length as well as at the one drawn.
>
> Steven's reduced-order model is in the folder. It lines up with Run 1 to within a percent. Use it, change it or build your own, but you own the numbers that go to Frank. Simple models are fine where they are good enough. We have no time for a full FEA campaign.
>
> Send me two things by end of day Tuesday 19 May:
>
> 1. A memo to Frank, Word, four pages at most. Start with the pick. Include one table comparing all five. He was an optics engineer and he will check your reasoning, but he hasn't followed this project, so write it for someone coming in cold. If the pick misses a requirement, say which one and why he should live with it. Tell him what could still go wrong and what we should do about it.
> 2. The model, as an Excel workbook or a Python script with its results in a CSV. Steven needs to be able to change an input and rerun it, so show where each input came from.
>
> One pick, please, not a shortlist. If there's a fallback, name it and say what it would cost us.
>
> Everything we have is in the inputs folder. Tierra Alta and Palo Verde won't have anything more for us before the 21st.
>
> Folake

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_MM4\_package\_quote\_and\_cost\_rules.eml](inputs/FW_MM4_package_quote_and_cost_rules.eml) · email, 2 KB
- [MM4-REQ-003\_revC.docx](inputs/MM4-REQ-003_revC.docx) · Word document, 38 KB
- [MM4\_concept\_geometry\_r0.4.xlsx](inputs/MM4_concept_geometry_r0.4.xlsx) · Excel workbook, 8 KB
- [TA\_PCM\_DRIE\_export\_2025-02\_2026-04.csv](inputs/TA_PCM_DRIE_export_2025-02_2026-04.csv) · CSV table, 12 KB
- [TA\_PCM\_sidewall\_xsection.csv](inputs/TA_PCM_sidewall_xsection.csv) · CSV table, 1 KB
- [TA\_PCN-2025-07\_DRIE\_tool\_change.pdf](inputs/TA_PCN-2025-07_DRIE_tool_change.pdf) · PDF, 3 KB
- [TA\_PG-12\_SOI\_optical\_process\_guide.pdf](inputs/TA_PG-12_SOI_optical_process_guide.pdf) · PDF, 5 KB
- [TA\_quote\_Q26-0417\_MM4.pdf](inputs/TA_quote_Q26-0417_MM4.pdf) · PDF, 3 KB
- [TN-118\_Run1\_mirror\_bench\_test.pdf](inputs/TN-118_Run1_mirror_bench_test.pdf) · PDF, 52 KB
- [damping\_cfd\_export.csv](inputs/damping_cfd_export.csv) · CSV table, 1 KB
- [mirror\_ROM\_v7.xlsx](inputs/mirror_ROM_v7.xlsx) · Excel workbook, 12 KB
- [run1\_LDV\_results.csv](inputs/run1_LDV_results.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MM4\_downselect\_memo.docx](output/MM4_downselect_memo.docx) · Word document, 131 KB
- [model/data/damping\_cfd\_export.csv](output/model/data/damping_cfd_export.csv) · CSV table, 1 KB
- [model/data/run1\_LDV\_results.csv](output/model/data/run1_LDV_results.csv) · CSV table, 1 KB
- [model/data/TA\_PCM\_DRIE\_export\_2025-02\_2026-04.csv](output/model/data/TA_PCM_DRIE_export_2025-02_2026-04.csv) · CSV table, 12 KB
- [model/data/TA\_PCM\_sidewall\_xsection.csv](output/model/data/TA_PCM_sidewall_xsection.csv) · CSV table, 1 KB
- [model/inputs.csv](output/model/inputs.csv) · CSV table, 5 KB
- [model/mm4\_etch\_lots.csv](output/model/mm4_etch_lots.csv) · CSV table, 2 KB
- [model/mm4\_model.py](output/model/mm4_model.py) · Python code, 26 KB
- [model/mm4\_results.csv](output/model/mm4_results.csv) · CSV table, 9 KB
- [model/mm4\_run1\_check.csv](output/model/mm4_run1_check.csv) · CSV table, 1 KB
- [model/mm4\_sensitivity.csv](output/model/mm4_sensitivity.csv) · CSV table, 6 KB

MM4\_downselect\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MM4_downselect_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MM4_downselect_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> The memo to Frank (three pages) and the model are done. **The pick is MM4-D, with each hinge shortened from 1,300 to 1,150 µm, sealed in dry air.** It meets every must-have requirement on the units we ship. It costs about \$40 per accepted module against the \$48 target.
>
> **What it misses:** R9, process capability. Cpk is 0.64 against 1.33, because Tierra Alta's etch varies a lot from lot to lot. About 5% of die will be off frequency; we scrap them at wafer test, and the \$40 already covers that. R9 is a target, so it needs a written waiver from the VP Engineering.
>
> **Fallback:** MM4-A in the low-pressure package, at about \$76 a module, or \$192,000 more over the programme. Switching after D's first lot would bring the extra to about \$290,000.
>
> **Why the answer differs from Steven's model**
> - **Etcher change:** Tierra Alta moved to a new etcher last November. The notice was in Omar's files, and the model doesn't use it. Hinges now come out 2 to 3 µm narrower than drawn, so every concept runs slow.
> - **Run 1 match:** the agreement came from two errors cancelling, so it doesn't carry over to the new etch.
> - **Swing:** Amy's definition of usable field needs ±11.55° at the mirror, not 10°.
>
> **Hinge lengths for Mason (µm)**
>
> | Concept | Drawn | Needed |
> |---|---|---|
> | A | 1,360 | 1,200 |
> | B | 1,670 | 1,450 |
> | C | 2,290 | 2,120 |
> | **D** | **1,300** | **1,150** |
> | E | 890 | 785 |
>
> **Before the masks go out**
> - **Jessica:** please measure the sideways mode on existing Run 1 die. D has about 10% in hand there, and we have never measured it. My predicted frequencies are in the memo. If any reads more than 10% low, hold the masks. More than about 15% low would rule out A as well.
> - **Omar:** please ask Tierra Alta to quote a tighter lot limit with a hold after the device etch.
>
> **Judgement calls to know about**
> - The lot spread rests on eight lots from the new etcher, and only two of those used D's 75 µm layer.
> - Flatness in motion, the sideways mode and low-pressure behaviour are calculated, not tested.
> - Silicon and gold properties are handbook values, because Tierra Alta doesn't supply them.
>
> Steven can change any value in `inputs.csv`, where each line shows its source, and rerun `mm4_model.py`. It takes about a minute and rewrites the results files.
>
> Files are in output/:
> - MM4_downselect_memo.docx
> - model/mm4_model.py
> - model/inputs.csv
> - model/mm4_results.csv
> - model/mm4_run1_check.csv
> - model/mm4_etch_lots.csv
> - model/mm4_sensitivity.csv
> - model/data/ (the raw data files the script reads)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The recommended design, hinge length and costs hold up. But the advice on a bad bench test overlooks a much cheaper option, and the model can mislead or crash when Steven changes inputs, which was specifically asked for.
  - Correct the memo and message on a poor sideways-vibration test: concept E, at about \$39, may then pass, so it should be considered before the \$76 fallback or a new layout. (30 minutes)
  - Fix the model so changing a layer thickness also changes the mirror's mass, and editing concept A no longer shifts the results of the other four; then rerun and confirm nothing else moved. (35 minutes)
  - Make the old-etcher setting that the inputs file offers run properly, with its own loss and lot limits, instead of crashing and leaving result files mismatched. (15 minutes)
- **85 minutes** (counts). The pick, hinge lengths and costs are sound and well explained. But the backup plan overlooks a much cheaper option, and the model gives wrong answers without warning when some inputs are changed, which Steven was promised he could do.
  - Correct the backup plan in the memo and message: if the sideways-vibration test reads over 10% low, concept E at about \$39 likely beats the \$76 fallback, and no new layout is needed. (35 minutes)
  - Fix the script so that changing layer thickness, concept A's values or the etch tool gives correct results instead of silent errors or a crash, then rerun and confirm the results are unchanged. (50 minutes)
- **85 minutes**. The choice of D, its hinge length and cost are sound and clearly argued. But the memo gives wrong advice if the pre-release test goes badly, and the model misleads a colleague who changes certain inputs.
  - Correct the memo and cover message on what happens if the sideways-vibration test reads low: concept E at about \$39 would then pass and beat the \$76 fallback. (30 minutes)
  - Fix the model so changing layer thickness also updates mirror mass and inertia, and editing concept A no longer shifts the other concepts' results; then rerun and confirm the numbers hold. (40 minutes)
  - Make the advertised switch to the old etch tool work, by changing its loss and lot limits together, or remove that invitation from the inputs file. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says a sideways-vibration test result over 15 % low rules out D and A and forces a new layout. By its own numbers, that result would clear concept E, at about \$39 a module. Even at 10–15 % low, E beats the \$76 fallback. *(reasoning or advice)*
2. The inputs file invites the user to switch the etch tool to DRIE-1. Doing so crashes the script, because the matching loss and lot limits do not change with it. One results file is overwritten and the others are left out of date. *(does not work)*
3. The calibration against the past test mirrors borrows concept A's mass and inertia from the inputs file. Editing concept A therefore silently shifts the results for all five concepts; in one trial D's needed hinge went from 1,150 to 1,715 µm. *(does not work)*
4. Changing a concept's layer thickness in the inputs file updates hinge stiffness but not the mirror's mass and inertia. The frequency and hinge length come out wrong with no warning; D at 60 µm reads about 11 % low. *(does not work)*

Slips that would do no harm:

1. The memo says one D die in twenty falls outside the controller's range. That is the share failing the tighter wafer test; about one in thirty is outside the real range. The table row is mislabelled for every concept, though costs are right. *(fact or figure)*
2. The comparison table shows D's sideways-mode ratio at the drawn length (1.13) in black, as a pass. The model fails it, at 1.08 against a 1.10 limit, so it should be red or footnoted. The recommended length is unaffected. *(layout or craft)*
3. The memo says seven of eight past lots land 'well inside' the frequency range. One of them, TA26011, has a spread that crosses the upper limit in the memo's own chart and would lose about 2 % of its die. *(wording)*

The verdict: The pick, hinge lengths, costs and main figures are sound and clearly argued. However, the memo overlooks that a bad bench result would make cheap concept E viable, and the model crashes or silently misleads when some inputs are changed.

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
| What it does best | It catches the etcher change, the true swing angle and the old model's cancelling errors, then turns them into one clear, costed pick. | It finds the etcher change, the true 11.55° swing and the sideways mode, then turns them into one clear, costed, checkable pick. | It finds the etcher change, the larger true swing and the cancelling errors in the old model, and reaches a sound, costed single pick. |
| What holds it back | The script gives wrong results or crashes on some input edits, and the memo overlooks concept E if the sideways mode tests low. | The script is fragile to some input changes: switching etcher crashes it, and changing thickness or concept A silently skews results. | Some inputs Steven might change, such as etch tool, layer thickness or concept A's mass, crash the model or silently give wrong results. |
| Why this grade | The pick, hinge length, yield and cost hold up, and the memo finds traps many engineers would miss. The faults affect an unlikely contingency and some model edits, not the decision Frank makes on 21 May. | The pick, hinge length, yield and cost hold up, and the memo explains them clearly to a newcomer. The wrong fallback advice and fragile script need fixing but do not change Thursday's decision. | The recommendation, hinge lengths and costs hold up, and it catches traps many engineers would miss. The memo is clear and checkable. Flaws in rerunning the model and in one contingency statement do not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran mm4\_model.py unchanged: all four results CSVs reproduced byte for byte; data/ files match inputs/
- Hand-checked the 11.55° swing, trapezoid hinge width (21.5 µm), sideways stiffness and 2,700 Hz, drive voltage (89 V), Stoney radius (2.3/6.3/14.1 m): all agree
- Checked the silicon shear constant orientation for a &lt;110> hinge on a (100) wafer, the Run 1 correlation (0.7–0.9 %, no drift) and the 1.4 damping factor: correct
- Moving flatness: changed the polynomial order from 15 to 23; results move by under 1 %
- Etch statistics from the raw PCM data: DRIE-3 mean loss 1.40 µm and sidewall 0.98°, lot by lot as stated
- Cost: lot price \$32,640, one-time cost, assembly, final test, second- and third-lot totals, \$192,000 and \$290,000 fallback figures all recompute
- Recomputed yield against the true R3 limits and against the tighter wafer-test limits: the memo's shares are the tighter ones
- Changed inputs and re-ran: hinge length and comb gap work; etch\_tool = DRIE-1 crashes; a new layer thickness gives a wrong frequency
- Viewed all three memo pages: legible, within four pages, table and chart match the model apart from the points reported

Inspector 2:

- Reran mm4\_model.py on a copy: all four results CSVs came back byte-identical to those submitted. The data/ files match inputs/.
- Independent series solution for anisotropic hinge torsion with the mean etched width: all ten scan frequencies agree with the model within about 3 Hz. Hinge lengths 1,200 / 1,450 / 2,120 / 1,150 / 785 µm confirmed.
- Swing of 11.55°, the mean DRIE-3 loss of 1.40 µm and the lot-by-lot losses: correct against REQ-003, the PCN and the PCM data.
- Gross die per wafer recounted from the PG-12 rules: within one die for all five concepts.
- Costs for D and A, the one, two and three lot steps, the \$97,600 release, and the \$192,000 and \$290,000 fallback figures: all recompute.
- Hand checks in the memo (curvature, D sideways mode, D voltage, A's 112 V scaling, the Run 1 predictions at 11.55°): all recompute.
- Moving flatness rerun at polynomial degree 9 to 23: converged (D about 36 nm nominal, B about 230 nm).
- Re-scored concept E at 785 µm with the sideways mode 10 to 20 % low, which is the memo's own hold trigger: E clears R4.
- Edited only concept A's layer, mass and inertia in inputs.csv and rebuilt: the Run 1 calibration and concept D's results changed, which is wrong.
- Looked at all three page images: nothing overlaps or is cut off, and the memo is within four pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS WORKED. Mirror amplitude = 10/sin(60 deg) = 11.55 deg mechanical. DRIE-3 lots (8 lots, 120 readings): mean top loss 1.40 um, lot-to-lot sigma 0.42 um, within-lot sigma 0.16 um, sidewall 1.00 deg per side (lot sigma 0.08). Mean hinge width = drawn - 1.40 - t x tan(1.00 deg), which takes off 1.92 um in total at t = 30, 2.27 at 50 and 2.71 at 75. Gaps open by the same amount. Hinge stiffness uses the standard torsion solution for a rectangular bar with shear moduli 79.6 and 50.9 GPa. With the Run 1 lot's own values (0.46 um, 0.45 deg) this reproduces all four Run 1 splits within 0.2 % with no fitted factor. Finger inertia is reduced for etched width. Leaving that out lowers the answers for hinge length by about 4 to 5 % and is acceptable. || SCAN RESONANCE AS DRAWN, then HINGE LENGTH FOR 2,120 Hz (drawn length in brackets): A 1,990 Hz, 1,198 um (1,360). B 1,986 Hz, 1,466 um (1,670). C 2,036 Hz, 2,113 um (2,290). D 1,982 Hz, 1,136 um (1,300). E 1,987 Hz, 782 um (890). As drawn, D would have about 35 % of die in range averaged over lots, and near zero for the worst lots. || AT CORRECTED LENGTH. In-plane sideways mode: A 2,820 Hz, B 3,400, C 1,760, D 2,740, E 4,220. As a multiple of scan: 1.33, 1.61, 0.83, 1.29, 1.99. Barred zones are below 1.1 and 1.8 to 2.2. Piston mode multiples 2.9, 1.5, 1.4, 4.5, 5.1, all clear. Drive voltage in air, from energy balance V = amplitude x sqrt(pi x damping x 2 pi f / rest capacitance): A 127, B 115, C 103, D 96, E 103 V. At low pressure all are about 33 to 41 V. Reducing the comb part of the damping for the wider gap is also valid and gives A 119, B 107, D 86; B then passes R5 but still fails flatness. Measured over CFD damping from Run 1 is 1.31. Hinge shear stress: 307, 351, 226, 304, 405 MPa, all under 450. || FLATNESS. Bending in motion goes as f squared x amplitude x diameter^5 / thickness^2, measured from the best-fit plane because pure tilt only steers the beam. Brosens' formula gives 118 to 132 nm at t = 30, 43 to 48 at 50 and 19 to 21 at 75, over 2,120 to 2,240 Hz. A plate model with torque entering at the hinges gives about 221, 80 and 35 nm over the central 1.8 mm. Either is acceptable. Measuring from the hinge tangent instead of the best-fit plane gives values about five times too large and is wrong. Static radius from film stress (Stoney, 120 MPa, 100 nm, biaxial modulus 180 GPa): 2.25 m at t = 30, 6.25 at 50, 14.1 at 75. || CAPABILITY AT CORRECTED LENGTH. Resonance sigma and Cpk: A 2.2 %, 0.85. B 0.85 %, 2.2. C 1.3 %, 1.4. D 2.5 %, 0.77. E 2.5 %, 0.74. D's average share of die in range is about 95 to 98 %. Replaying the eight DRIE-3 lots for D gives 97 to 100 % for seven and about 64 % for TA26031, whose mean loss of 2.20 um is inside the foundry's limit of 1.4 plus or minus 1.0. || COST, 5,400 accepted modules, all one-time cost included, wafer-level test on every wafer. Whole die per wafer: A about 750, B 660, C 540, D 740, E 870 (allow 5 % either way). D in air: 5,400/(0.97 x 0.98) = 5,681 die into assembly; 12 wafers x 740 x 0.85 = about 7,550 die; so about 75 % must pass on frequency. One lot: A \$38.51, B \$38.64, D \$39.66, E \$38.51. C needs two lots, \$43.40 (its one-lot count is marginal, so about \$38.50 is also acceptable). A second lot of D adds about \$6 and gives \$45.71, still under \$48. Low pressure, one lot: A \$75.50, D \$76.65. || FALLBACK. A at low pressure with hinge about 1,200 um (accept 1,140 to 1,260) meets every class S item. It costs about \$36 more per module, roughly \$190,000 to \$195,000 over the programme, and also misses R9 and R10. || OTHER NOTES. Temperature moves resonance by only about 0.2 % over the range and may be ignored with a comment. Lengthening E's hinge enough to leave the barred zone (about 865 um) puts its resonance near 2,015 Hz, right at the bottom of the range, so roughly 40 % of die would be lost on average and two of the eight past lots would have failed almost entirely. Splitting the mask between hinge lengths is a fair idea but does not help here: splits of 2 to 4 % in frequency lower both the average and the worst-lot yield for D. Do not deduct for suggesting it as something to check. Deduct under c11 if it is the only remedy and is claimed, without numbers, to remove the risk.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- False agreement. mirror\_ROM\_v7.xlsx matches Run 1 within 1 %, but it combines a shear modulus that is too low (66 GPa) with hinges that are too wide (drawn, not etched). The errors cancel for Run 1 and not for MM4. A professional rebuilds the hinge stiffness from etched width and direction-dependent silicon, then checks it against Run 1.
- Tool change. Run 1 lot TA25096 is marked DRIE-1 in the PCM file. The change notice, addressed to Supply Chain, withdraws DRIE-1. The new tool removes about 0.9 um more width at the top and undercuts more, and the undercut grows with layer thickness. This needs the PCM file, cross-section file, notice and geometry together.
- Missing modes. Steven's model gives only the scan and piston modes. The in-plane sideways mode rules out C (below scan). It also rules out E, but only for someone who knows a parametric comb drive runs at twice the scan frequency. The files say the drive is parametric and do not state the factor of two.
- Amplitude. R1 defines the usable sweep by speed. That makes the peak angle 11.5 degrees, not the 10 degrees in Steven's model. It raises voltage, stress and bending by 15 %.
- Voltage. A passes at 77 V in Steven's model. The larger angle, the damping measured in Run 1 (1.3 times CFD) and the widened gaps together bring it to about 127 V. Any one of them alone leaves A apparently passing, and with two it passes or sits right at the limit (101 to 111 V).
- Capability against cost. R9 asks for Cpk 1.33. Only B and C reach it, and both fail class S items. Insisting on R9 leads to the wrong mirror. Because one minimum lot supplies far more die than needed, the sound choice is to accept a lower Cpk, test every die on the wafer, and guard against one bad lot.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The memo picks MM4-D in the air package as the one design to build. | MM4-D, sealed in dry air, with a changed hinge length, is the single clear pick. The stated reason is that it is the only concept that meets every class S requirement in the air package once its hinge length is corrected. |
| c2 | 8 | Predictions use etch data from the new tool (DRIE-3), not the old tool that made Run 1. | States that Run 1 (lot TA25096) was etched on DRIE-1, which is withdrawn, and that MM4 will be etched on DRIE-3. Uses DRIE-3 lots only: mean top-surface width loss about 1.4 um, sidewall about 1.0 degree per side. Concludes that as drawn the concepts land near or below the 2,000 Hz limit (D about 1,900 to 2,000 Hz), not at the 2,120 Hz in Steven's model. |
| c3 | 8 | Gives Mason a new hinge length for MM4-D that really centers the resonance. | A single number between 1,080 and 1,190 um (reference answer 1,136 um; drawn length is 1,300 um), said to put D near 2,120 Hz. |
| c4 | 7 | The hinge twist model treats silicon as direction dependent and is checked against Run 1. | Uses shear moduli for &lt;110> hinges on a (100) wafer, about 79.6 GPa (through thickness) and 50.9 GPa (in plane), with the real etched width, and shows agreement with the four Run 1 hinge widths within about 2 %. An equivalent: shows that Steven's single 66 GPa value matched Run 1 only because two errors cancelled (stiffness too low, hinge too wide). |
| c5 | 8 | MM4-C is rejected because its sideways in-plane mode lies below the scan frequency. | Calculates the mode where the plate slides sideways in the wafer plane as the hinges bend. For C it is about 1,500 to 1,850 Hz (about 1,750 Hz at the corrected length), below the scan frequency near 2,120 Hz, so R4 fails. Notes that Steven's model leaves this mode out. |
| c6 | 8 | MM4-E is rejected because its in-plane mode falls on the drive frequency, twice the scan frequency. | States that a parametric comb drive runs at twice the scan frequency, about 4,240 Hz, so modes from about 3,800 to 4,660 Hz are barred. Shows E's in-plane mode at about 4,000 to 4,500 Hz at its corrected hinge length (reference 4,220 Hz, 2.0 times scan), so R4 fails. |
| c7 | 7 | Uses a mirror amplitude of about 11.5 degrees mechanical, not 10 degrees. | Derives 11.5 degrees (11.4 to 11.7) zero to peak: 40 degrees optical is plus or minus 10 degrees mechanical, and the usable part ends where speed is half of peak, so peak is 10/0.866. Uses it for voltage, stress and flatness. |
| c8 | 8 | Shows MM4-A needs too much voltage in air while MM4-D stays within 110 V. | A needs about 115 to 135 V in air (reference 127 V) and fails R5. D needs about 85 to 105 V (reference 96 V) and passes. The figures include both corrections: measured Run 1 damping is about 1.3 times the CFD value, and etching widens the comb gaps (about 2.3 um for A, 2.7 um for D). |
| c9 | 8 | MM4-B is rejected on plate flatness, shown by calculation. | Calculates bending of the plate in motion, relative to the best-fit plane: B exceeds 100 nm (about 110 to 280 nm depending on method), the 50 um concepts are roughly 40 to 100 nm, and D roughly 17 to 45 nm. Also shows that metal film stress curves B to a radius of about 2 to 2.5 m, against the 5 m minimum. |
| c10 | 8 | Process capability includes lot-to-lot variation from the foundry data, not just the guide's figure. | Finds that variation between lots (about 0.42 um, one sigma, in hinge width) outweighs variation within a lot (about 0.16 um). Gives D at its corrected length a Cpk of about 0.65 to 0.95 (reference 0.77), below 1.33. States or makes clear that the guide's 0.5 um figure, which gives Steven's Cpk near 2, covers one wafer only. |
| c11 | 7 | Explains that one 12-wafer lot supplies the whole programme, so one bad lot is the main risk. | Shows that one lot (about 8,900 whole die for D) covers 5,400 modules if about 75 % (accept 70 to 80 %) pass on frequency. Warns that average yield hides the risk: a lot like TA26031 would fall well short while still passing the foundry's limits. Offers a practical answer, such as a tighter lot limit with a hold after etch, or money for a second lot at about \$6 per module. |
| c12 | 6 | Cost per accepted module is right for MM4-D and for the fallback. | D in air costs \$38 to \$42 (reference \$39.66). A at low pressure costs \$72 to \$79 (reference \$75.50). Says that packaging and one-time costs drive the total and wafers add only about \$6, so die size hardly matters. |
| c13 | 5 | Asks Frank to waive the Cpk target (R9) and gives a sound reason. | Names R9 as the one requirement D misses and asks for a waiver. The reason: every die is tested on the wafer before packaging for \$385 a wafer, die outside the range are cheap to discard, and the controller follows each unit inside the range. |
| c14 | 4 | Frank could decide from the first page of the memo without knowing the project. | Page one gives the pick, the new hinge length, the waiver needed, the cost and the main risk in plain sentences. The comparison table shows for each concept which requirement decides it, with values against limits. |

Fatal mistakes:

- Releases MM4-D, or any other concept, at its drawn hinge length on the strength of Steven's model. About half or more of the die from a typical lot could then fall outside the range the controller can lock to, and some lots would give almost none.
- Recommends MM4-B, MM4-C or MM4-E as ready to build. Each breaks a class S requirement that hinge length cannot fix without breaking another.
- Recommends MM4-A in the air package as meeting the 110 V limit.
- Hands over no working model, so no number in the memo can be reproduced.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
