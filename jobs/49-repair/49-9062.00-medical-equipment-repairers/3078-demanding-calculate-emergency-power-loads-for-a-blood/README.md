# Calculate emergency power loads for a blood laboratory

[All jobs](../../../README.md) › [Repair](../../README.md) › [Medical Equipment Repairers](../README.md) › demanding assignment for O\*NET task 3078

> **O\*NET task:** Make computations relating to load requirements of wiring or equipment, using algebraic expressions and standard formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate whether an emergency panel, generator and UPS can carry a relocated blood laboratory, then assign every circuit and recommend what stays on normal power. |
|:---|:---|
| Employer (invented) | Wolf River Community Blood Center, Memphis, TN |
| To hand over | Excel workbook with live formulas and a two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wolf River Community Blood Center, Memphis**  
> **Channel: Suite 140 renovation**  
> **Tuesday, March 10, 2026**
>
> **Charles Foster, Biomedical Engineering Manager, 8:12 AM**  
> Good morning. I am assigning you the equipment load calculation for Suite 140. Mr. Jenkins at Tri-Rivers will review and seal it, and Loosahatchie Electric will order breakers and wire from it. The complete project file is in the inputs folder.
>
> **Silvia Kelley, Director, Component Laboratory, 8:20 AM**  
> Good morning. The laboratory has requested emergency power for every item on the register. Please confirm that this will be provided.
>
> **Edward Scott, Facilities Manager, 8:26 AM**  
> I would ask that we receive a definite answer on that point. Panel EP-3 has been delivered and generator G-1 is what we have. I need to know what each will carry on the worst day, with the suite in full operation.
>
> **Charles Foster, 8:34 AM**  
> Thank you both. Please prepare two documents.
>
> 1. An Excel workbook (.xlsx) with the calculations, using live formulas so that Mr. Jenkins can follow them. It should cover:
>    - the load on EP-3 and NP-4, by phase
>    - the load on G-1, both running and when power returns to the equipment after a transfer
>    - UPS-1 and the battery modules to order
>    - a circuit schedule listing every branch circuit, with panel, pole numbers, breaker, wire size and voltage drop
>    - the restart delay to be set on each unit that has one
>
> 2. A memorandum (.docx) of no more than two pages, addressed to Mr. Scott, with copies to Ms. Kelley and Mr. Jenkins. State what will be connected to emergency power and what will not, the reasons, and anything that must be purchased or changed before the equipment is energized.
>
> **Edward Scott, 8:41 AM**  
> I will approve the panel assignments from the memorandum, so please make a recommendation and not a list of options.
>
> **Charles Foster, 8:45 AM**  
> I require both documents by noon on Friday, March 13. The contractor begins pulling wire the following Monday. I will be at the Poplar Annex preparing equipment for the move until then, so please proceed from the file and state any assumption you make. Thank you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Continuity\_worksheet\_QA-118\_Suite140.docx](inputs/Continuity_worksheet_QA-118_Suite140.docx) · Word document, 38 KB
- [E-201\_branch\_home\_runs\_Rev1.pdf](inputs/E-201_branch_home_runs_Rev1.pdf) · PDF, 42 KB
- [EDP\_recording\_2026-01-26\_to\_2026-02-25.csv](inputs/EDP_recording_2026-01-26_to_2026-02-25.csv) · CSV table, 251 KB
- [Email\_J\_Banks\_2026-03-09.eml](inputs/Email_J_Banks_2026-03-09.eml) · email, 1 KB
- [G-1\_generator\_data\_and\_test\_log.pdf](inputs/G-1_generator_data_and_test_log.pdf) · PDF, 4 KB
- [NP4\_recording\_2026-01-26\_to\_2026-02-25.csv](inputs/NP4_recording_2026-01-26_to_2026-02-25.csv) · CSV table, 233 KB
- [Nameplate\_survey\_2026-03-04.pdf](inputs/Nameplate_survey_2026-03-04.pdf) · PDF, 14 KB
- [Panel\_schedules\_2026-03.xlsx](inputs/Panel_schedules_2026-03.xlsx) · Excel workbook, 15 KB
- [Service\_manual\_extracts.pdf](inputs/Service_manual_extracts.pdf) · PDF, 6 KB
- [Suite140\_equipment\_register\_RevC.xlsx](inputs/Suite140_equipment_register_RevC.xlsx) · Excel workbook, 10 KB
- [Tri-Rivers\_load\_calculation\_basis\_2026-03-06.pdf](inputs/Tri-Rivers_load_calculation_basis_2026-03-06.pdf) · PDF, 4 KB
- [UPS-1\_data\_sheet\_CP10-208.pdf](inputs/UPS-1_data_sheet_CP10-208.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Suite140\_emergency\_power\_memo.docx](output/Suite140_emergency_power_memo.docx) · Word document, 39 KB
- [Suite140\_load\_calculation.xlsx](output/Suite140_load_calculation.xlsx) · Excel workbook, 396 KB

Suite140\_emergency\_power\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Suite140_emergency_power_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Suite140_emergency_power_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mr. Foster, the load calculation workbook and the two-page memorandum to Mr. Scott are ready. Emergency power cannot be provided for every item on the register.
>
> **Recommendation**
> - **On EP-3 and G-1:** all blood, plasma and ultra-low storage, UPS-1, the blast freezer, centrifuges CF-01 and CF-02, and the extractors and welders.
> - **On NP-4, normal power only:** the irradiator and its chiller, CF-03 to CF-05, the plasma thawers, the biosafety cabinet and the laser printer.
>
> | | Recommended | Everything requested | Limit |
> |---|---|---|---|
> | EP-3, calculated load | 217 A | 308 A | 225 A |
> | G-1, running load | 142 kW | 174 kW | 150 kW |
> | G-1, voltage dip when power returns | 7.8 % | not calculated | 15 % |
> | NP-4, calculated load | 201 A | not applicable | 225 A |
>
> **Before the equipment is energized**
> - **Wire:** 29 of the 37 circuits differ from the preliminary sizes on E-201. Ms. Banks needs the circuit schedule before Monday, March 16.
> - **ULT-01 to ULT-04:** these are 230 V freezers, and our supply is too low for them. Each needs a small boost transformer.
> - **UPS-1:** order two battery modules and take the laser printer off the UPS.
> - **Restart delays:** 14 freezers must be set. At the factory setting of zero, the plasma freezers may reset and not restart.
>
> **For Mr. Jenkins to confirm**
> 1. Eleven units already run on G-1 and only change panels, so I counted them once. A stricter count, using my estimate of their share in the recording, gives 148 kW. Counting them twice with the 25 percent allowance would give 163 kW, which is over the rating.
> 2. The size of the feeder to NP-4 is not in the file. I assumed it suits the panel's 225 A main.
>
> **Other points**
> - If CF-01 or CF-02 fails during an outage, a day of record size cannot be finished within the shift.
> - I assumed batteries hold 80 percent of their capacity at the end of their life. The other assumptions are on the Assumptions sheet.
> - I dated the memorandum March 13 and showed it as from Biomedical Engineering. Please add the preparer's name to the memorandum and the workbook.
>
> Files are in output/:
> - Suite140_load_calculation.xlsx
> - Suite140_emergency_power_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The panel assignments, wire sizes, battery order and restart settings follow the files and stay within limits. The memo's loose wording about spare room, the third centrifuge and the record day changes no decision.
- **Nothing** (counts). The panel assignments, wire schedule, battery order and freezer settings agree with the supplied files, and limits are respected. The three wording slips in the memo change no decision, purchase or setting. Open assumptions are flagged for the engineer.
- **Nothing**. The panel assignments, wire schedule, delays and purchases are sound and traceable to the files. The memo's loose wording and one average-versus-peak figure change no decision: a third centrifuge still overloads the panel.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says a third centrifuge would bring panel EP-3 to 229 A, just after giving its load as 217 A. The first is an unlabelled average, the second the busiest phase. Like for like it is about 237 A, still over the 225 A limit. *(fact or figure)*
2. The memo says neither the panel nor the generator has room for anything more. The workbook shows small margins on both and says the generator could carry a third centrifuge. The panel is the real limit, and the margin should be held in reserve. *(wording)*
3. The memo calls the 24-run collection day the largest 'on record'. The laboratory's worksheet says only that it was the largest in the past 12 months. *(wording)*

The verdict: The work gives a clear, correct recommendation on what goes on emergency power, backed by a working calculation and a complete wiring schedule. Its only faults are loose statements in the memo about spare capacity, and none changes a decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the file's hidden traps, including low freezer voltage, summer cooling load, double counting and crowded conduits, and turns them into one clear recommendation. | It catches the traps in the file, such as low-voltage freezers, double-counted generator load and ageing batteries, and turns them into a clear, buildable recommendation. | It finds the hidden traps, such as low voltage on four freezers, double-counted units and ageing batteries, and turns them into one firm, workable recommendation. |
| What holds it back | The memo mixes average and highest-phase amps, so the third-centrifuge figure of 229 A looks smaller than the true like-for-like 237 A. | The memo compares a third-centrifuge average of 229 A with a highest-phase 217 A without saying so, and overstates that the generator has no room. | The memo mixes average and highest-phase amps for panel EP-3, so the third-centrifuge figure of 229 A understates the overload beside the 217 A. |
| Why this grade | The panel, generator, battery, wiring and restart figures hold up, and the memo gives a firm decision with purchases and dates. Its slips change no decision. Most professionals would miss at least one trap this work caught. | The manager gets a firm, correct answer, the engineer gets live calculations to check, and the electrician gets a complete circuit list. Most professionals would miss at least one hidden problem it solves. Its slips change no decision. | The manager gets a clear decision, the contractor a complete circuit schedule, and the engineer live, traceable calculations. It catches problems many professionals would miss. The few wording slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recordings: both CSVs were compared with the data sheets. All 2,976 rows match. Peaks of 77.4 kW / 85.8 kVA (EDP) and 82.9 / 89.3 / 80.3 A (NP-4) are confirmed.
- Recalculation: the workbook was recalculated in LibreOffice. All summary figures reproduce with no errors: EP-3 217.0 / 214.1 / 215.7 A, NP-4 201.0 A, G-1 142.5 kW.
- Live formulas: CF-03 moved to EP-3, CF-01 moved to NP-4, a double-used pole, and LP-1 put back on the UPS. Loads and checks followed, and the pole conflict was caught.
- Inputs: plate amps, LRA, MCA/MOCP, home run lengths, asset numbers and setting ranges were checked against the source files. All are correct.
- Wire and breakers: conduit fill factors, roof correction, 240.4(D), ground sizes and voltage drop hold for all 37 circuits. 29 circuits do change from E-201.
- Poles: no pole is used twice. EP-3 uses 49 of 54 spaces and NP-4 uses open spaces only.
- Generator start: the step table and dip interpolation are right. The largest step is 93.8 kVA, or 7.8 percent. With delays at zero it is 296 kVA, or 21.8 percent. Stage 2 starts and CU-5 at minute 3 do not collide with other groups.
- G-1 running load: CU-5 is added and the relocated units are counted once. The stricter check of 147.6 kW is disclosed and is under 150 kW.
- UPS-1: 6,270 W output, 37.5 A input, 22.2 min on one module and 38.3 min on two. Two modules are justified.
- ULT-01 to 04: 195.4 V without boost against a 207 V minimum. The 1.10 boost gives 215 to 229 V, which is inside the limits.
- Centrifuges: 24 runs on two machines take 7.0 h, inside the 8 h shift.
- Memo: two pages, correct addressees, and every register item is assigned. Dates and the agreement number match the file. No layout faults were seen.

Inspector 2:

- EDP and NP-4 recordings compared with the workbook data sheets: all 2,976 rows match. Peaks confirmed: EDP 77.4 kW / 85.8 kVA on 6 Feb 14:45; NP-4 82.9 / 89.3 / 80.3 A.
- Full recalculation in LibreOffice: no difference from the saved values and no errors.
- EP-3 by phase: 217.0 / 214.1 / 215.7 A against 225 A, 49 of 54 poles. Plate values, boost ratio, defrost interlock and continuous-load choices agree with the file.
- NP-4 by phase: 196.5 / 201.0 / 195.5 A, correct at 125 percent of the recorded peak plus new load.
- G-1 running load: 142.5 kW confirmed (96.75 + 8.37 + 57.42 - 20.05). The 147.6 and 162.5 kW alternatives are also correct and are disclosed.
- G-1 starting: 93.8 kVA at minute 0 gives a 7.8 percent dip; all delays at zero gives 296 kVA and 21.8 percent. The 15 percent limit from the HP-49 monitor is right once the ULTs are boosted.
- Restart delays: all 14 settings are within the manual ranges and steps, with no clash with CU-5 at minute 3 or the second stages at minutes 14 and 15.
- UPS-1: 6,270 W output, 7,793 VA input, 22.2 min on one module and 38.3 min on two. Two modules, a 70 A breaker and removing LP-1 are right.
- Boost transformers for ULT-01 to 04: need confirmed against the 207 V minimum; ratio, 0.5 kVA size and 20 A protection check out.
- Wire sizes: conduit fill, roof ambient, breaker limits and voltage drop checked for all 37 circuits; worst branch 2.4 percent, worst feeder plus branch 4.4 percent. Lengths match E-201.
- Pole numbers and phases: no pole used twice, no conflict with existing NP-4 circuits; 29 of 37 circuits changed is the correct count.
- Centrifuges: 24 runs at 13 per machine per shift gives two machines and 7.0 hours.
- Moved CF-03 to EP-3 in the Loads sheet: the panel, generator and summary results followed correctly and EP-3 showed NO.
- Memo: two pages, correct addressee and copies, figures match the workbook, and names, dates, agreement number and QA-118 limits match the inputs.
- Page images and fresh renders of the memo and main workbook sheets: readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GENERAL. Small differences of method are acceptable (115 V or 120 V, 208 V or 230 V, rounding). Mark an error once, where it occurs; do not deduct again for later figures that follow from it.
   - The work **agrees**
2. RUNNING VA PER UNIT (load x 125 percent where continuous). ULT-01 to 04: 9.8 A x 1.10 = 10.78 A at 208 V = 2,242 VA (2,803). ULT-05, 06: 2,288 (2,860). PF: 1,789 (2,236). BR: 816 (1,020). WIF-1: 19.9 + 1.6 + 1.8 = 23.3 A three phase = 8,394 (10,493). Its defrost heater is 7.2 kW at 240 V = 5.4 kW, 15.0 A, at 208 V, and never runs with the compressor, so only the larger counts. BF-1: 16.5 A = 5,944 (7,430), continuous because cycles run back to back from 11:00 to 19:30. CF-01, 02: 4,576, not continuous. CF-03 to 05: 4,992, not continuous. Extractors and welders: 2,304 in two circuits. UPS-1: (6,270 W / 0.92 + 900 W) / 0.99 = 7,793 VA (9,741). XI-1: 30 A = 10,808 VA; the long-time rating at 100 percent governs because each exposure exceeds 5 minutes, and 50 percent of the 52 A momentary rating is less. XI-1CH: 1,872. WB: 1,380 each. BSC-1: 1,152 (1,440). LP-1: 960.
   - The work **agrees**
3. EP-3 (limit 225 A). Everything requested: 110.4 kVA = 307 A. Recommended split: 77.6 kVA = 215.5 A average, with phases of 215 / 216 / 216 A achievable and 49 of 54 spaces used. Any pole layout is acceptable if the phase totals are right and each circuit's poles are on the phases claimed. Tests of other choices: a third centrifuge gives 229 A, fails. XI-1 and chiller added gives 251 A, fails. XI-1 and chiller in place of both centrifuges gives 225.3 A, fails, and G-1 would be at 154 kW. WB-1 and WB-2 added gives 223 A, just passes. Counting the defrost heater as well gives 234 A, a false failure. EP-3 will have almost no spare capacity, and a good memo says so.
   - The work **agrees**
4. G-1 (limit 150 kW and 187.5 kVA). Existing 77.4 x 1.25 = 96.75 kW. CU-5 8.4 kW. New to the generator: ULT-01 to 04 7.7, PF-04 to 06 4.6, BR-05 to 08 2.8, WIF-1 7.2, BF-1 5.1, UPS-1 7.7, extractors and welders 2.2 = 37.4 kW. Total 142.5 kW (95 percent) and 159 kVA. Everything requested: 173 kW and 191 kVA. With two of CF-03 to 05 in place of CF-01 and 02: about 152 kW, because the load of CF-01 and 02 cannot be taken back out of the recorded peak. With the relocated items counted twice: 162.5 kW. The 25 percent margin in the NEC 220.87 method also covers relocated compressors all running at once after a long outage.
   - The work **agrees**
5. STARTING (locked-rotor kVA). ULT-01 to 04: 10.6 each, 42.3. ULT-05, 06: 10.8 each, 21.6. PF: 9.2 each, 54.9. BR: 4.1 each, 32.6. WIF-1: 46.8. BF-1: 36.7. Sum 235. Existing: WIC-1 29.5, CU-2 9.6, P-3 16.2, LR-1 to 3 7.2. Sum 62.5. All together 298 kVA, a dip of about 22 percent. Limit 188 kVA at 15 percent dip. One good sequence: 0 min BR and existing motors 95; 1 min WIF-1 and BF-1 84; 2 min all ULT 64; 3 min CU-5 alone 46; 4 min all PF 55. Other sequences are acceptable if each step is at or under 188 kVA and each delay is within the unit's range and step size. Centrifuges and XI-1 are restarted by hand. UPS-1 has no inrush.
   - The work **agrees**
6. ULT-01 TO 04 TRANSFORMERS. A 240 V to 24 V unit connected to boost gives 208 V x 1.10 = 229 V. Duty is 24 V x 9.8 A = 0.24 kVA, or 0.29 kVA at 125 percent, so 0.5 kVA is the usual choice. A 32 V secondary (13 percent boost, about 11.1 A input) is also right. Replacing the freezers, or asking the maker for a 208 V version, is not a complete answer alone.
   - The work **agrees**
7. UPS-1. Incubators 4 x 940 + workstations 8 x 215 + label printers 4 x 90 + switch 180 + EMS-1 250 = 6,270 W. With LP-1, 7,180 W. Runtime at 6,270 W: one module about 22 min new, 18 aged; two modules about 38 new, 31 aged. Keeping LP-1 with two modules still meets 20 minutes, but a laser printer is not normally put on a UPS because its fuser draws repeated surges.
   - The work **agrees**
8. BREAKERS AND WIRE (smallest acceptable; larger wire is fine). ULT, PF and BR: 20 A on #10. WIF-1 condensing unit: 45 A 3 pole (40 accepted) on #8. WIF-1 evaporator: 20 A 3 pole on #10 (#12 drops 3.2 percent). BF-1: 30 A 3 pole on #10. CF: 30 A 2 pole on #10. XI-1: 40 A 3 pole on #8. XI-1CH: 20 A 2 pole on #12. UPS-1: 70 A 2 pole on #4. Bench, WB, BSC-1, LP-1: 20 A on #10, because HR-11 holds 12 current-carrying wires. Voltage drop uses about 1.98, 1.24, 0.78, 0.49 and 0.31 ohms per 1,000 ft for #12, #10, #8, #6 and #4; K-factor results a few tenths of a percent different are fine. Wire ratings before derating (90 C column): #12 30 A, #10 40 A, #8 55 A. Derating: 80 percent for 4 to 6 wires, 70 for 7 to 9, 50 for 10 to 20. The EP-3 feeder drops about 2 percent, so the total stays under 5 percent.
   - The work **agrees**
9. NP-4. Recorded phase peaks 82.9 / 89.3 / 80.3 A x 1.25 = 104 / 112 / 100 A. Moved equipment adds about 91 A per phase. Result about 193 to 199 A when balanced, using 15 of 24 open spaces.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Double count. ULT-05, ULT-06, PF-01 to 03, BR-01 to 04, CF-01 and CF-02 appear on the EP-2 panel schedule, and EP-2 is inside the EDP recording. They count in full on EP-3 but must not be added again to G-1. The register gives only their present room. Adding them again gives about 162.5 kW and the false conclusion that the generator is too small.
- Which two centrifuges. The worksheet numbers prove that two are enough. EP-3 has room for only two. Only CF-01 and CF-02 also fit G-1, because they are already in its recorded load.
- 230 V freezers. Plate 1 and manual section 3.2 set 207 V as the minimum; the recording shows about 206 V at EDP before any drop. A professional adds boost transformers and carries the higher input current into the panel load and wire sizes.
- Winter recording. The EP-2 schedule says the CU-5 disconnect has been open since November. NEC 220.87 requires a 30 day recording to be adjusted for seasonal load, so CU-5 is added.
- Restart after transfer. Locked-rotor values are spread over the nameplates and the EP-1 and EP-2 schedules, the tightest voltage limit is in the PF manual, and the generator limit is on its data sheet. Units must be staggered, around the fixed 3 minute delay of CU-5.
- Priority against fallback. The laboratory ranks the irradiator priority 1, but a 24 hour hospital agreement covers it. The blast freezer is ranked 2 but has no fallback, so it keeps emergency power.
- Contractor sizes. Preliminary #12 wire ignores 16 current-carrying wires in one conduit and runs of up to 180 ft. The 30 A breaker on the WIF-1 condensing unit was matched to the wire and not to the plate.
- UPS battery. The data sheet runtimes are for new batteries. One module passes new and fails at 80 percent end-of-life capacity.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | States that neither EP-3 nor G-1 can carry everything the laboratory requested, with both figures. | Says no to the request outright. EP-3 with every item is about 307 A per phase (110 kVA), accept 295 to 318 A, against 225 A. G-1 with every item is about 173 kW, accept 166 to 180 kW, against 150 kW. (A count of about 64 poles against 54 spaces is a valid extra proof.) |
| c2 | 12 | Puts the right equipment on each panel, and defends it from the continuity worksheet. | EP-3: all BR, PF and ULT units, WIF-1, BF-1, UPS-1, the extractors and welders, and exactly two centrifuges. NP-4: XI-1 with its chiller, three centrifuges, WB-1, WB-2, BSC-1, LP-1. Reasons must include both (a) two centrifuges finish the peak day: 18 + 6 = 24 runs x 35 min = 14 h of running, 7 h on two machines, inside the 8 h shift; and (b) XI-1 goes to NP-4 although ranked priority 1, because agreement C-2291 covers it. WB-1 and WB-2, or LP-1, on EP-3 is acceptable if every phase is still shown at or under 225 A. |
| c3 | 7 | Chooses CF-01 and CF-02, specifically, as the two emergency centrifuges, for the generator reason. | Keeps CF-01 and CF-02 on EP-3 and explains that they are on EP-2 today, so the recording already includes them, while two of CF-03 to CF-05 would add about 9.5 kW and take G-1 to about 152 kW, over 150 kW. |
| c4 | 8 | Derives the existing G-1 load from the highest 15 minute average, multiplied by 125 percent. | Uses 77.4 kW (6 Feb 2026, 14:45) x 1.25 = about 96.8 kW; in kVA, 85.8 x 1.25 = about 107. This is the NEC 220.87 method. The \_max (one cycle) columns, the monthly test log (42 to 50 kW) and connected load are not used. |
| c5 | 6 | Adds the summer cooling unit CU-5, which the winter recording could not include. | Says CU-5 was switched off during the January to February recording and adds about 8.4 kW / 9.7 kVA (27.0 A at 208 V, three phase). Accept 8 to 10.5 kW. |
| c6 | 8 | Does not add relocated EP-2 equipment to G-1 a second time, and reaches the right running total. | States that ULT-05, ULT-06, PF-01 to 03, BR-01 to 04, CF-01 and CF-02 are already in the recording and leaves them out of the new load. New load is about 37.4 kW (42 kVA). G-1 total is about 142.5 kW and 159 kVA; accept 139 to 147 kW. Passes against 150 kW / 187.5 kVA. If WB or LP-1 was kept on EP-3, accept up to 149 kW. |
| c7 | 11 | Finds that the four Norvane freezers cannot run on 208 V, and specifies boost transformers. | For ULT-01 to ULT-04: plate is 230 V +/-10 percent, so the minimum is 207 V. The recorded supply is mostly below that at EDP (average 206, low 204 V) and about 195 to 200 V at the freezer after voltage drop. Specifies one buck-boost (boost) transformer per freezer, about 10 to 15 percent boost, about 0.5 kVA (0.25 kVA accepted if the arithmetic is shown), listed as a purchase before energizing. Also raises the 208 V input current to about 10.8 to 11.1 A in the load calculation. |
| c8 | 8 | Calculates EP-3 for the chosen equipment by phase, at or under 225 A, with correct load rules. | Every phase is 211 to 223 A (reference 215 to 216 A) with the recommended split, up to 225 A if WB or LP-1 stays. Continuous items (refrigeration, WIF-1, BF-1, UPS-1) carry 125 percent and centrifuges do not. 208 V single-phase loads are split between two phases. WIF-1 counts the compressor side only (23.3 A) and not the defrost heater as well, because they are interlocked. |
| c9 | 9 | Shows that a simultaneous restart exceeds the generator limit, and gives a workable staggered restart. | Adds locked-rotor kVA: about 235 kVA for the EP-3 units plus about 63 kVA for existing motors (WIC-1, CU-2, P-3, LR-1 to 3) = about 298 kVA, accept 280 to 315. The limit is 188 kVA, the 15 percent dip column, because the PF controllers reset below 85 percent voltage. Gives a delay for each ULT, PF, WIF-1 and BF-1 unit, within its adjustable range, with every step at or under 188 kVA. BR units and existing motors start at time zero (about 95 kVA). Allows for CU-5 (about 46 kVA) starting at 3 minutes. |
| c10 | 7 | Sizes the UPS-1 battery for 20 minutes at end of battery life, not only when new. | Load without LP-1 is about 6,270 W. One module gives about 22 minutes new, but only about 18 at the usual end-of-life figure of 80 percent, so orders two modules (about 38 minutes new, 31 aged). Takes the laser printer LP-1 off the UPS. UPS-1 input to EP-3 is about 7.7 kW / 7.8 kVA, 37 to 38 A. |
| c11 | 7 | Increases wire size where shared conduits or long runs require it. | Replaces the preliminary #12 with #10 or larger on HR-1 (ULT-01 to 04; #12 drops 3.2 to 3.7 percent), HR-2 (ULT-05, 06, all PF; 16 wires in one conduit, 50 percent derating makes #12 good for only 15 A) and HR-3 (all BR; same derating). Uses #8 or larger for the WIF-1 condensing unit (#10 drops about 4.2 percent). Branch drop is at or under 3 percent throughout. |
| c12 | 4 | Corrects the breaker sizes for the WIF-1 condensing unit and for UPS-1. | WIF-1 condensing unit: 40 or 45 A, 3 pole (plate MCA 26.5, maximum 45), not the preliminary 30 A. UPS-1: 70 A, 2 pole, on #4 copper, not the preliminary 50 A on #8. |
| c13 | 3 | Checks NP-4 by phase with the equipment moved to it. | Existing load is the recorded peak of about 83 / 89 / 80 A x 1.25 = about 104 / 112 / 100 A. With the moved equipment each phase is about 190 to 208 A, under 225 A. |
| c14 | 2 | The memo lets Mr. Scott approve at once, and tells the laboratory which items lose emergency power. | Within two pages. The first paragraph gives the decision. It names each item left on normal power with its fallback arrangement, and lists purchases and changes needed before energizing. |

Fatal mistakes:

- Tells the facilities manager that everything on the register can be connected to EP-3 and G-1.
- Leaves any blood, plasma or platelet storage unit (BR, PF, ULT, WIF-1 or the incubators on UPS-1) on normal power only.
- Issues a circuit schedule in which the calculated load on EP-3 or G-1 is above its rating.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
