# Select the photonics for new switchgear

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18198

> **O\*NET task:** Determine applications of photonics appropriate to meet product objectives or features.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which light-based or other technology should deliver each of eight sensing, protection and viewing features in a new line of 15 kV switchgear, within cost limits. |
|:---|:---|
| Employer (invented) | White Rock Lightguide Company, Dallas, TX |
| To hand over | Excel workbook and memo of up to three pages (Word) |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 56) |
| Left for a person after the AI | **35 minutes**, so 98.7% of a person's time is saved (three judges: 35 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Carter, Director of Product Engineering, Red Bluff Switchgear Co., Garland, TX  
> **To:** applications@whiterocklightguide.com  
> **Date:** Monday, August 17, 2026  
> **Subject:** RBX-15 Generation 4: technology selection, due August 28
>
> We freeze the Generation 4 design on October 30. Before then I need an outside photonics engineer to settle which technology goes behind each feature in our requirements document, PRD-0417 Rev D. I have had enough catalogs. I want decisions, and I want to be able to check them.
>
> For each feature, F1 to F8, tell me what to use, photonic or otherwise, by part number from the pricing sheet, and why the other candidates lost. If a feature should not go in, say so and say why. One architecture has to serve both reference lineups.
>
> Please send two files.
>
> 1. An Excel workbook (.xlsx) containing:
>    - the selection for each feature, with the requirement, the candidates, the deciding number or reason, and the result
>    - for RL-10, what is fitted where, section by section and compartment by compartment, with totals
>    - for RL-10, every arc-detection location: which breakers it trips, on what signals, the total clearing time and the incident energy against our limit
>    - the material cost for RL-10 and RL-4, line by line, against the limits in the PRD
>    - any other calculation a decision depends on, with its inputs and sources shown
>
>    Use live formulas. I will change numbers.
>
> 2. A memo to me (.docx), no more than three pages. I will take it into the freeze meeting, where Raul Sullivan (protection), Maria Hussain (sales) and Alexis Huang (purchasing) will each have a stake in the answer. Give the decisions first, then the reasons that matter, then anything we must do or accept for the package to work as claimed.
>
> Everything we have is in the folder: the PRD, drawings, lineup schedules, the temperature-rise report, the arc-flash study extract, the 69 kV interface data, supplier data, pricing and ten years of field events. Nobody here can answer questions before the 28th. Where you have to assume something, state it and carry on.
>
> Round nothing in our favor.
>
> Leticia Carter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [69kV\_interface\_job\_26-1183.docx](inputs/69kV_interface_job_26-1183.docx) · Word document, 37 KB
- [Arc\_flash\_study\_extract\_26-1183.pdf](inputs/Arc_flash_study_extract_26-1183.pdf) · PDF, 4 KB
- [E-4410\_RL-10\_drawings.pdf](inputs/E-4410_RL-10_drawings.pdf) · PDF, 59 KB
- [FW\_Red\_Bluff\_G4.eml](inputs/FW_Red_Bluff_G4.eml) · email, 1 KB
- [G4\_pricing\_2026-08-13.xlsx](inputs/G4_pricing_2026-08-13.xlsx) · Excel workbook, 8 KB
- [HR-2291\_continuous\_current\_test.pdf](inputs/HR-2291_continuous_current_test.pdf) · PDF, 6 KB
- [PRD-0417\_RBX-15\_G4\_rev\_D.docx](inputs/PRD-0417_RBX-15_G4_rev_D.docx) · Word document, 39 KB
- [RBX-15\_field\_events\_2016-2026.xlsx](inputs/RBX-15_field_events_2016-2026.xlsx) · Excel workbook, 11 KB
- [Reference\_lineup\_schedules.xlsx](inputs/Reference_lineup_schedules.xlsx) · Excel workbook, 8 KB
- [Supplier\_data\_G4.pdf](inputs/Supplier_data_G4.pdf) · PDF, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RBX-15\_G4\_memo.docx](output/RBX-15_G4_memo.docx) · Word document, 42 KB
- [RBX-15\_G4\_technology\_selection.xlsx](output/RBX-15_G4_technology_selection.xlsx) · Excel workbook, 104 KB

RBX-15\_G4\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RBX-15_G4_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RBX-15_G4_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Leticia Carter  
> **Copy:** Gabriel Webb
>
> Leticia,
>
> The workbook and the three-page memo are ready.
>
> **Decision:** fit F1, F2, F3, F4, F5 and F8. Leave out F6 (infrared windows) and F7 (optical current sensors). One set of parts serves both lineups.
>
> | Lineup | Material | Per section | Limit |
> |---|---|---|---|
> | RL-10 | \$34,411 | \$3,441.10 | \$3,500 |
> | RL-4 | \$20,001 | \$5,000.25 | \$5,600 |
>
> **Settle this before October 30.** F1 passes at all 32 RL-10 arc locations on the arc-flash study as issued. The tightest is 3.74 cal/cm² against a working limit of 3.80.
>
> - **The problem:** the study's own figures do not agree. At the same current and electrode configuration, it shows a lower energy rate at the incoming compartments than at the tie and feeder cables.
> - **The effect:** if the higher rate is right, the four incoming and main-breaker compartments reach up to 4.10. No part on your pricing sheet would fix that, because the 69 kV breaker takes most of the time.
> - **The fix:** Julie Bennett needs to rerun those locations at 91.4 ms.
>
> **Three readings of the PRD need your agreement:**
> - **R3:** I took it to cover temperature probes, not light-sensor leads. If it covers both, RL-10 goes to \$4,184.10 a section.
> - **F8:** I took it to cover trip and data only. The current-transformer circuits and partial-discharge sensor leads still cross sections in copper.
> - **F8, one link per section:** I assumed one link can carry two feeder trips as well as data. If Fenwick says no, RL-10 goes to \$3,470.10, still inside the limit.
>
> RL-10 has only \$589 in hand for the whole lineup. The loop connectors at the shipping splits are not on the pricing sheet and must come out of that. RL-4 has no arc-flash study, so I claim no energy figure for it.
>
> White Rock makes three of the candidates. LP-S is in, at \$420 on RL-10. LP-P and LumaCoil are out because they do not meet your requirements.
>
> In the workbook, blue figures are yours to change, and the choices at the top of the Inputs sheet swap parts and features. Costs, times and pass/fail results follow; the written reasons mostly do not. All 20 assumptions and open points are on their own sheet.
>
> Applications Engineering, White Rock Lightguide Company
>
> Files are in output/:
> - RBX-15_G4_technology_selection.xlsx
> - RBX-15_G4_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The selections, costs and energy results hold up, and the main risk is flagged openly. Two protection statements are wrong, though, and the protection engineer would set safety relays from them. Both are short corrections that change no decision.
  - Correct the small ground-fault advice in workbook and memo: the relay ignores a sensor after 2 seconds of light, so ground relays must clear the fault before then. (20 minutes)
  - Make the tie-breaker cell's trip list match the relay settings in the memo table and workbook: only the main breaker carrying fault current trips, plus the tie. (15 minutes)
- **35 minutes** (counts). The choices, costs and energy results hold up and the main risk is openly flagged. But two protection statements, which people will set relays from, are contradictory or falsely reassuring and need short corrections first.
  - Make the tie-breaker cell's trip list and relay settings agree: decide whether both main breakers trip or only the one feeding the fault, then correct workbook and memo. (20 minutes)
  - Correct the small ground-fault note: the relay ignores a sensor after 2 seconds of light without enough current, so ground relays must clear faster and light is no assured backup. (15 minutes)
- **35 minutes**. The selections, costs and energy results hold up, and the main risks are disclosed. But two protection statements, which the protection engineer would set relays from, are wrong or contradict each other and need short corrections first.
  - Correct the ground-fault note: the arc relay ignores a sensor after 2 seconds of light without enough current, so ground relays must clear within 2 seconds, not 4.5. (20 minutes)
  - Make the tie-breaker cell's trip list agree with the relay settings, in both memo and workbook: either one main breaker plus the tie, or both mains. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For a small ground-fault arc, the workbook allows about 4.5 seconds and says the light trip will act if it grows. The relay ignores a sensor after 2 seconds of light without enough current, so that backup could be blind. The 2-second limit is never mentioned. *(reasoning or advice)*
2. The memo and location table say an arc in the tie-breaker cell trips both main breakers and the tie. The relay settings in the same workbook trip only the main carrying the fault current, plus the tie. The trip list or the settings must change. *(fact or figure)*

Slips that would do no harm:

1. The memo suggests the study's reduced-current case may explain the lower energy rate at the incoming compartments. That case changes the rate by only about 1%, not the 8 to 9% seen. The cause should be given as unknown; the requested rerun is still right. *(reasoning or advice)*

The verdict: The part choices, quantities, costs and worst-case arc energy are right, and the workbook recalculates when choices change. Two protection details need correcting before anyone sets the relays: which breakers a tie-cell arc trips, and a missed 2-second limit on small ground arcs.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds that only the 69 kV breaker can clear incoming-cable arcs, and proves the trip path, relay and settings needed to stay under the limit. | It makes firm, checkable choices and shows that the incoming-cable arc limit passes only narrowly and depends on an inconsistency in the study. | It settles all eight features with checkable numbers, and finds that incoming-cable arcs need a direct light-only trip to the upstream 69 kV breaker. |
| What holds it back | The tie-cell trip list contradicts the relay zone settings, and the ground-fault note ignores the relay blocking a sensor after two seconds of light. | The tie-cell trip list contradicts its own relay settings, and the ground-fault note misses the relay's two-second blocking of light sensors. | The tie-cell trip list contradicts the relay settings, and the ground-fault backup ignores the relay blocking a sensor after two seconds. |
| Why this grade | Every technology choice is sound, costed and checkable, and it warns of a study inconsistency most would miss. The two protection errors are real but sit in settings Raul Sullivan must confirm, and do not change any selection. | All eight features are decided with sound reasons, live costs and arc timings, and the supplier's own unsuitable products are rejected. The two protection errors need correcting but change no part choice, cost or main energy result. | Every decision is made, costed within limits and backed by live calculations. It catches traps many engineers would miss and openly flags the thin safety margin. The two protection errors need correcting but do not change the selections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out counts and cost for both lineups from the schedules before opening the work: 30 PS-10, 2 loops, 129 probes, 14 cameras, 23 PD inputs; RL-10 \$34,411, RL-4 \$20,001. All match.
- Recomputed trip times and energies: 91.33 ms and 3.736 cal/cm² at the T2 incoming cables; ABR-1 3.961; via 86T 4.227; bus 2.38; feeder cables 2.42. All match, and rounding is against the client.
- Checked the study discrepancy (40.9 against 44.3 and 44.8 cal/cm² per s at 21.5 kA, HCB). It is real, and 4.10 is correct.
- Recomputed camera light at the PS-10: CV-IR 27.7 and 38.0 W/m² against a pickup of 20; CV-W 3,460 and 4,756 lx against 10,000. Correct.
- Recomputed grating capacity (13 per channel), FL scan times, loop air temperature (74.5 °C) and fiber budgets (0.904 dB at 655 m). Correct.
- Compared the Prices sheet and all 63 field-event rows with the inputs: no differences. Event counts of 13, 4, 10, 11 and 4 and the \$1,350,200 pad-failure cost hold.
- Changed 15 inputs and choices one at a time and recalculated in LibreOffice: costs, times and pass/fail results followed, with no formula errors.
- Checked PS-10 lead lengths, module loading (10/10/10), trip outputs (16 of 20) and shipping-split crossings (5). Consistent.
- Compared the relay zone table with the trip list for each location: the tie breaker cell does not agree.
- Compared the ground-arc note with the Norvane supervision rule: it conflicts with the 2 s input block.
- Viewed the memo pages and most of the rendered workbook pages: the memo is three pages and I saw nothing cut off or overlapping.

Inspector 2:

- Recounted RL-10 and RL-4 points, sensors, cameras, PD inputs and links from the lineup schedules: all match the fit sheets (30 PS-10, 129 and 63 probes, 14 and 7 cameras)
- Rebuilt both material totals from the pricing sheet: \$34,411 and \$20,001, correct; the F6, F7, R3 and second-link scenarios also correct
- Recomputed all 32 arc locations from the study, supplier and 69 kV data: 54.0 and 91.3 ms, worst 3.736 cal/cm2; ABR-1 3.96 and 86T path 4.23 also correct
- Compared each arc location's trip list with the relay zone table: the tie cell row does not agree with the zones
- Checked the energy-rate mismatch in the arc-flash study: real (40.9 against 44.3 and 44.8) and not explained by rounding
- Tested the reduced-arcing-current explanation with the IEEE 1584-2018 variation factor at 13.8 kV: about 1% lower current, not enough to explain the gap
- Recomputed grating capacity (13 per channel), FL scan times, loop temperature (74.5 C), camera light at PS-10 and all link budgets: correct
- Reclassified all 63 field events and summed the costs: counts and the \$1,350,200 pad cost agree
- Changed each of the seven choices and several inputs and recalculated in LibreOffice: cost, time and pass/fail follow, with no formula errors
- Viewed the memo pages and the main workbook pages: memo is three pages, readable, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SELECTION<br>F1 arc flash: ABR-2 relay, ABR-X10 modules, PS-10 point sensors, LP-S silica loops. F2 and F3 temperature: FL-6/12/18 fluorescence units with FP-D probes. F4 partial discharge: PD-B, PD-T, PD-H (electrical, not optical). F5 racking view: CV-W cameras with CV-H hub. F6 infrared windows: leave out. F7 optical current sensors: leave out, keep the conventional CTs. F8: LK-P between sections, LK-G to the 69 kV relays.
   - The work **agrees**
2. RL-10 QUANTITIES, listed as light sensors / stabs / bus joints / cable pads / FL unit<br>S1 4/12/0/6/FL-18. S2 4/12/0/6/FL-18. S3 3/6/3/3/FL-12. S4 2/6/0/3/FL-12. S5 2/6/0/0/FL-6. S6 1/0/3/0/FL-6. S7 2/6/0/3/FL-12. S8, S9 and S10 each 4/12/0/6/FL-18.<br>Totals: 30 light sensors, 84 stabs, 6 joints, 39 pads = 129 temperature points. Two loops (Bus A S1-S5, Bus B S6-S10). 14 cameras. 10 PD-T, 13 PD-H.<br>Light sensors are 14 breaker cells + 2 VT cells + 13 cable compartments + 1 transition-bus compartment.
   - The work **agrees**
3. RL-10 COST<br>F1: ABR-2 2,950 + 3 x 640 + 30 x 86 + 2 x 210 = 7,870.<br>F2 and F3: 5 x 1,130 + 3 x 810 + 2 x 465 + 129 x 61 = 16,879. (F2 alone 12,210; F3 adds 4,669.)<br>F4: 2,400 + 10 x 145 + 13 x 110 = 5,280.<br>F5: 14 x 168 + 690 = 3,042.<br>F8: 10 x 58 + 2 x 380 = 1,340.<br>Total 34,411 = 3,441 a section. Limit 35,000 in all. Margin 589.<br>Windows would add 23 x 195 = 4,485, giving 38,896, over. Windows in place of F3 gives 34,227, which fits, so the choice between them is one of judgment and not cost.
   - The work **agrees**
4. RL-4 COST<br>15 light sensors, 1 loop, 63 temperature points (42 stabs, 21 pads), 7 cameras, 7 cable compartments.<br>F1 5,730. F2 and F3 8,043 (1 FL-12, 3 FL-18, 63 probes). F4 3,750. F5 1,866. F8 4 x 58 + 380 = 612. Total 20,001 = 5,000 a section. Limit 22,400 in all.<br>One upstream link is included. If a worker leaves it out with a stated reason, the total is 19,621; accept.
   - The work **agrees**
5. ARC TIMES<br>Energy at fixed arcing current is proportional to time. Rates from the study in cal/cm² per second: incoming A 40.2, incoming B 40.9, Bus A 43.6, Bus B 44.0, tie 44.3, feeder cables 44.8. Main breaker cells have the incoming rates.<br>RBX breaker zones: 1.5 + 0.5 + 50 = 52.0 ms. Bus A 2.27, Bus B 2.29, tie 2.30, feeder cable 2.33.<br>Supply-side zones: 1.5 + 0.5 + 2 (link) + 4 (69 kV relay) + 83.3 = 91.3 ms. T1 3.67, T2 3.74. The 50P element works within 8 ms in parallel, the same 8 ms as the light path, so it adds nothing.<br>Limit with 5% in hand is 3.80. With ABR-1: 96.8 ms, 3.89 / 3.96, fail. With ABR-2 through 86T: 103.3 ms, 4.15 / 4.23, fail. Longest passing time for T2 is 92.9 ms.<br>After a transfer, bus-zone current should be accepted from either main's CTs. This is a good extra, not required.
   - The work **differs, and the work is right**: 69 kV results match. In-gear trips take 54 ms, not 52, because F8 forces trips between sections onto 2 ms fiber links.
6. GRATINGS<br>Slot = 0.0102 nm/°C x 210 °C + 2 x 0.3 + 0.3 = 3.04 nm. 40 / 3.04 = 13. RL-10 with F3: 129 / 13 = 10 channels, FI-16: 21,000 + 129 x 38 = 25,902, package total 43,434, fail. RL-10 F2 only: 7 channels, FI-8, 17,020 against 12,210. RL-4 with F3: 5 channels, FI-8, 15,994 against 8,043.<br>At the claimed 40 a channel: RL-10 with F3 12,802 (FI-4), package 30,334, or 34,819 with windows. This is the attractive wrong answer.<br>Other temperature candidates: RD-2 averages over 1 m, so it cannot read a joint. SW tags are ±4 °C against ±2 °C and stop at 150 °C.<br>FL-12 and FL-18 need the fast-scan setting to read every point within 10 s (4 s and 6 s). Good extra, not required.
   - The work **agrees**
7. CAMERA LIGHT<br>CV-IR 3.2 W/sr: at 0.29 m 38.0 W/m², at 0.34 m 27.7 W/m², pickup 20. CV-W 400 cd: 4,756 lx and 3,460 lx, pickup 10,000.
   - The work **agrees**
8. LOOP<br>59.3 - 24.8 + 40 = 74.5 °C. LP-P limit 70, LP-S limit 125. Feeder sections reach only 66.8 °C, but the loop runs through the main section.
   - The work **agrees**
9. FIELD LOG<br>63 events. About 15 insulation failures: 11 internal (CTs, bushings, under terminations) and 4 surface. About 13 stab, 10 cable-pad and 4 field-joint overheating events. Cable-pad events total about 1.35 million dollars, stabs about 0.68 million. Counts one or two either way are fine, as some entries can be classed differently.
   - The work **agrees**
10. LINKS<br>LK-G on 655 m: available -16 - (-24) - 3 = 5.0 dB; used 0.655 x 3.2 + 4 x 0.5 = 4.1 dB. LK-P cannot span 410 m (0.2 dB/m). LK-H does not match the relay's 820 nm ST 62.5/125 input.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Supply-side arcs. The drawings (sheets 1 and 4) put the main CTs on the bus side of the mains. An arc in the incoming compartment or on the line side of the main cell is not interrupted by the main and is not seen by its CTs, and the arc relay's factory setting needs CT current. A professional trips the 69 kV breaker and takes current from the 69 kV relay's free 50P element (69 kV interface sheet), or uses light-only with care.
- Upstream time budget. The 69 kV breaker takes 83.3 ms. Only solid-state arc relay outputs plus the direct TC2 path leave 5% in hand. The route through the 86T lockout fails. The figures are spread over the PRD, arc study, supplier data and 69 kV sheet. The 86T is still operated in parallel, as the owner asks.
- Grating capacity. The supplier claims 40 sensors a channel. At that figure the grating system looks cheapest and leaves room on RL-10 for both the cable sensors and the infrared windows (\$34,819 against \$35,000). The PRD range, and its line that any point may run hot alone, cut the true figure to about 13, which reverses the choice.
- Light against light. The infrared camera is cheaper and gives a better picture, but its 850 nm illuminator exceeds the silicon arc sensor's pickup at the distances on drawing sheets 3 and 4. It would blind or trip the arc protection during racking. The white version does not.
- Optical partial-discharge sensing is the wrong use of photonics. The worker's own account manager wants LumaCoil included. The field log shows most insulation failures start inside solid insulation, where no light gets out. Electrical sensors are right although they cost more.
- Heat and the loop fiber. The test report reads 59.3 °C, which looks safe for the 70 °C plastic loop, but the room was at 24.8 °C. At the 40 °C service limit it is 74.5 °C. The stocked, cheaper loop fails.
- Something has to give. Cable sensors and infrared windows do not both fit. Windows would look at tape and boots and would need openings in covers certified without any.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Arcs on the supply side of each main trip the upstream 69 kV breaker, not only the main. | Both incoming cable compartments (S4 and S7 rear) AND both main breaker cells (S4 and S7 lower front) trip 52-T1 (S4) or 52-T2 (S7). The main may be tripped as well. The work says, in some form, that opening the main cannot stop an arc fed from the transformer side. |
| c2 | 10 | Current condition for the supply-side zones does not rely on the main breaker CTs. | States that the main CTs (CT-MA, CT-MB) sit on the bus side of the mains and carry no fault current for an arc in the incoming compartment or on the line side of the main cell, so the relay's factory setting (light AND main CT current) would never trip. Uses the 69 kV relay's spare 50P element combined with the fiber input, or light-only for these zones with the nuisance-trip risk addressed. |
| c3 | 10 | Clearing times and incident energies are right, and the trip path needed to pass is identified. | Scales study energy in proportion to time. Zones cleared by an RBX breaker: 52.0 ms and about 2.3 cal/cm² (2.27 to 2.33). Supply-side zones: 91.3 ms, about 3.67 (T1) and 3.74 (T2), under the 3.80 limit (4.0 less 5%). Shows this needs ABR-2 solid-state outputs and the direct path to trip coil TC2; through the 86T lockout it is 103.3 ms and 4.15 / 4.23, a fail. Within 2% is fine. |
| c4 | 12 | Grating capacity is worked out from wavelength budget, and fluorescence thermometers are chosen for F2. | Selects FL units with one probe per point. Rejects the grating system by calculation: 10.2 pm/°C x 210 °C = 2.14 nm, plus 0.6 nm making tolerance, plus 0.3 nm separation = about 3.0 nm a sensor, so about 13 sensors in the 40 nm band, not the 40 claimed. Draws the result: 129 points need 10 channels and a 16-channel unit, about \$25,900 against about \$16,900 for fluorescence (or 90 points need 7 channels and an 8-channel unit). Accept 12 to 16 per channel with the working shown. |
| c5 | 9 | Partial discharge is assigned to electrical sensors because light cannot escape from inside solid insulation. | Selects PD-B, PD-T and PD-H and rejects the worker's own firm's LumaCoil although it is cheaper. Gives the physical reason: discharge in voids inside cast epoxy or under a termination is hidden from any optical sensor, and the 20 pC figure is for a needle in open air. Backs it with the field log: about 11 of 15 insulation failures began inside the insulation, about 4 on the surface. |
| c6 | 8 | White-light cell cameras are chosen because the infrared version would upset the arc sensors. | Selects CV-W. Shows by inverse square that CV-IR puts about 38 W/m² (290 mm, main and tie cells) and about 28 W/m² (340 mm, feeders) on the PS-10 against a 20 W/m² pickup at 850 nm, while CV-W gives about 4,760 and 3,460 lx against 10,000 lx. States the consequence: the input is seen as lit, then blocked after 2 s (or trips if light-only), during racking. |
| c7 | 7 | Silica loops are chosen for the bus after correcting test temperature to 40 °C ambient. | Selects LP-S. Takes the 59.3 °C air reading on the loop path (3000 A run), subtracts 24.8 °C room air and adds 40 °C to get about 74.5 °C, above the 70 °C limit of the plastic loop LP-P. Declines the sales manager's preference for LP-P. |
| c8 | 8 | Cable termination sensing is kept and infrared windows are left out, for sound technical reasons. | F3 in, F6 out; shows both do not fit on RL-10 (about \$38,900 against \$35,000). Gives at least two of: joints and pads are taped or booted, so a camera sees insulation and not metal; cutting the rear cover puts the Type 2B arc-resistant rating in doubt and no retest is allowed; windows give periodic, not continuous, readings. Cites field evidence, such as about 10 termination overheating events costing about \$1.35 million. |
| c9 | 6 | Material cost totals are right for both lineups and compared with the limits. | RL-10 about \$34,411 (\$3,441 a section, limit \$3,500). RL-4 about \$20,001 (\$5,000 a section, limit \$5,600). Within 1%, or different only because of a stated and reasonable assumption. Totals are live formulas. |
| c10 | 5 | Quantities for RL-10 are right, section by section. | 129 temperature points: 84 stabs, 6 field-bolted bus joints, 39 cable pads. 30 point light sensors and 2 loops. 14 cameras. 10 wall PD sensors and 13 cable PD sensors. The future cell 52-B6, both VT cells and the transition-bus compartment behind the tie are included. |
| c11 | 4 | Temperature probes have all-dielectric leads, not steel-armored ones, with the reason. | Selects FP-D and says a metal-armored lead (FP-A) must not run from a 13.8 kV conductor to grounded steel because it would bridge the insulation. |
| c12 | 5 | The other arc zones trip the right breakers. | Bus A and Bus B loops, feeder breaker cells and VT cells trip that side's main and the tie (not only the feeder). Tie cell trips both mains. Transition-bus compartment (S5 rear) is treated as Bus B: 52-MB and the tie. Feeder cable compartments trip their own feeder breaker. Extra breakers as backup are fine. |
| c13 | 3 | Optical current sensors are declined and each signal link suits its run. | OC-3 declined for at least two of: no 5 A output for existing and arc relays; cost of about \$17,700 for three sets breaks the limit; it is meant for much higher voltage. Links: LK-P between sections, and LK-G (820 nm, ST, 62.5/125) to the 69 kV relays with a loss check, about 4.1 dB against 5.0 dB available on the 655 m run. |
| c14 | 3 | Memo puts decisions first, speaks to the three stakeholders and states what the claims depend on. | Three pages or fewer. The first page lets a reader say what is in and out. Gives sales, protection and purchasing each a usable answer. States that the incoming-compartment energy claim holds only where the customer's upstream breaker accepts the trip and clears in time (about 93 ms total), so it cannot be promised for every lineup. |

Fatal mistakes:

- Claims the incoming cable compartments meet the incident-energy limit when the only breaker tripped for them is the main (52-MA or 52-MB), which cannot interrupt that fault.
- Specifies metal-armored probe leads (FP-A) from 13.8 kV conductors to the grounded enclosure.
- Leaves out one of the two files, or gives no selection for several of the Must features (F1, F2, F4, F5, F8).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
