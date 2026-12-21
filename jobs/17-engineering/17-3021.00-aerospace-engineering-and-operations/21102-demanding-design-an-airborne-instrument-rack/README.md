# Design an airborne instrument rack installation

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineering and Operations Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21102

> **O\*NET task:** Design electrical and mechanical systems for avionic instrumentation applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the power, wiring and mechanical layout of an instrument rack for a research aircraft, with drawings, calculations and a cover note. |
|:---|:---|
| Employer (invented) | Diablo Range Institute for Atmospheric Research, San Jose, CA |
| To hand over | PDF drawing set (11 x 17), Excel workbook and Word cover note of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 44) |
| Left for a person after the AI | **30 minutes**, so 98.8% of a person's time is saved (three judges: 20 minutes, 30 minutes, 30 minutes) |
| Judges from other companies say | Muse Ember: 60 minutes; GPT-6.1 Terra: 1 hour 35 minutes |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Douglas Hart  
> **To:** Adaeze Tanaka  
> **Date:** Monday, June 15, 2026, 8:50 AM  
> **Subject:** Rack 3 design package
>
> Morning Adaeze,
>
> Rack 3 for the August flights is yours. I'd like you to do the whole design, power and mechanical, so Anita can order parts and start building harnesses. Glenda Duncan has the airworthiness review Thursday morning, so get it to me by end of day Wednesday and I'll walk it over.
>
> Everything I have is in the folder: the handbook extract, Shirley's equipment list and vendor pages, the cabin plan, the vibration card Doris flew in May, and the email thread with Beatriz and the rest. The handbook is what Glenda will hold us to.
>
> Three things please:
>
> 1. **Drawing set, one PDF, 11 x 17.** Rack elevation with the mechanical details, power schematic, and signal interconnect pin to pin. Use the numbers in the handbook. Anita's crew should be able to build from it without coming to find you.
> 2. **Excel workbook.** Load analysis, wire list and breaker schedule, weight and hold-down, the sizing for anything you picked, and the parts list. Leave the formulas live so Glenda can poke at them.
> 3. **Cover note, Word, two pages tops.** Glenda reads it first and I'll forward it to Beatriz, so keep it plain. What you picked and why, the calls you had to make, what each person needs to do or know, and the power-up order for the operator.
>
> You pick the inverter, isolators, fan tray, wire, breakers and where things go. They're your calls, so give me one design and not a menu of options.
>
> We're past the point of changing instruments or the campaign dates, so work with what's on the list.
>
> Coffee's on me when it's done.
>
> Doug

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2600-10\_N917DR\_cabin\_plan\_rev\_C.dxf](inputs/2600-10_N917DR_cabin_plan_rev_C.dxf) · CAD drawing (DXF), 55 KB
- [2600-10\_N917DR\_cabin\_plan\_rev\_C.pdf](inputs/2600-10_N917DR_cabin_plan_rev_C.pdf) · PDF, 149 KB
- [RE\_Rack\_3\_for\_the\_August\_flights.eml](inputs/RE_Rack_3_for_the_August_flights.eml) · email, 4 KB
- [RIH-006\_Rev\_F\_installation\_handbook\_extract.pdf](inputs/RIH-006_Rev_F_installation_handbook_extract.pdf) · PDF, 13 KB
- [Rack3\_equipment\_and\_stock.xlsx](inputs/Rack3_equipment_and_stock.xlsx) · Excel workbook, 10 KB
- [Rack3\_vendor\_interface\_sheets.pdf](inputs/Rack3_vendor_interface_sheets.pdf) · PDF, 19 KB
- [card\_26-031\_rack3\_floor\_accel.csv](inputs/card_26-031_rack3_floor_accel.csv) · CSV table, 922 KB
- [card\_26-031\_run\_notes.txt](inputs/card_26-031_run_notes.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Rack3\_cover\_note.docx](output/Rack3_cover_note.docx) · Word document, 39 KB
- [Rack3\_design\_workbook\_revA.xlsx](output/Rack3_design_workbook_revA.xlsx) · Excel workbook, 55 KB
- [Rack3\_drawings\_2603-01\_to\_03\_revA.pdf](output/Rack3_drawings_2603-01_to_03_revA.pdf) · PDF, 61 KB

Rack3\_drawings\_2603-01\_to\_03\_revA.pdf (the first 1 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rack3_drawings_2603-01_to_03_revA.pdf, page 1" width="420"></a>

Rack3\_cover\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Rack3_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Doug,
>
> The Rack 3 package is done: the drawing set (five 11 x 17 sheets), the workbook with live formulas, and the two-page cover note for Glenda and Beatriz.
>
> **The design:** All four instruments fly together on both generators. If we lose a generator, methane keeps recording with time and position all the way home. NOx, ozone and particles drop off.
>
> **Tell Beatriz before she reads it:** ozone can't stay on with one generator. Shirley counted amps at 28 V, but the bus can sag to 24 V on one generator. With ozone on, that feeder carries 31.5 A against a 28 A limit.
>
> **Where I went against the email thread**
> - **Pump:** it goes on FP-4, not FP-2. FP-2 is inside the right-hand exit keep-out on Anita's plan.
> - **Inverter:** we need the 1,000 VA unit. Methane and its pump together are 627 VA, so the 600 on the shelf is too small.
> - **Isolators:** we need four IM-25. One corner of the methane tray carries 22.4 lb, and the IM-15s are only good for 18.
> - **Fan tray:** we need the bigger one. The FT-245 in stock runs too warm at 14,500 ft.
>
> **What I need from you:** please release the \$4,988 parts order on Thursday, right after the review. The isolators take eight working days. If the 19th is a holiday, they land on July 1 with no slack. Some plugs aren't in Anita's stock count, so there may be a little more to buy.
>
> **Still open**
> - **Methane tray vibration:** it passes the basic check at 0.067 g against a 0.10 g limit. The load is off center, though, and my rough estimate with rocking is 0.11 to 0.20 g at a corner. That could cost methane precision; it isn't a safety problem. Doris should measure it on the check flight.
> - **Tight margins:** the floor fittings are at 1,730 lb of 1,850, and the Bus A feeder is at 26.8 A of 28 on one generator. The feeder figure includes my guess of 10 W for the contactor coil, so Anita should read the real number off the part.
> - **Not included:** sample and exhaust lines, because handbook section 9 wasn't in the folder.
>
> "Drawn by" says A. Tanaka. Checked and approved are blank for the review. Sheet 1, the rack elevation, is the one to show the reviewers on the 24th.
>
> Files are in output/:
> - Rack3_drawings_2603-01_to_03_revA.pdf
> - Rack3_design_workbook_revA.xlsx
> - Rack3_cover_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 2 |
| Without it | 45 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The design is sound and the parts choices hold up. But the builders' drawing puts about ten ground wires on one stud, breaking its own limit of four, and one in-flight instruction hides a serious data loss.
  - Redraw the power panel grounding with a ground bar or several studs, show which wire lands where, and add the hardware to the parts list. (25 minutes)
  - Tell the operator and lead scientist that restarting methane in flight stops recording from every instrument for about 40 minutes, so someone must decide whether it is worth it. (5 minutes)
- **45 minutes** (counts). The design is sound, meets the handbook limits and is nearly ready to build. The panel grounding cannot be built as drawn, and a few short instructions need completing before the review and parts order.
  - Add a ground bar or extra studs to the power panel drawing, assign each ground wire to one, and put the part on the parts list and order total. (30 minutes)
  - Add a step to the first-power checklist switching the rack back on before the 115 V readings, after the plugs have been checked. (5 minutes)
  - Add checking the AC rating of the two 115 V breakers to Anita's tasks in the cover note, since Glenda's approval waits on it. (5 minutes)
  - Say in the operator's instructions that restarting methane in flight stops recording from every instrument for about 40 minutes, so the crew can decide whether it is worth it. (5 minutes)
- **48 minutes**. The design is sound and its main sums meet the handbook limits. But the crew cannot build the panel grounding as drawn, one test sequence does not work, and two people lack something they need to know.
  - Draw a proper grounding bar or several studs in the power panel, assign each ground wire to one, and add the part to the parts list. (30 minutes)
  - Add the missing step to the first-power checklist that switches the rack back on before the 115-volt readings are taken. (5 minutes)
  - State in the cover note that restarting methane in flight stops recording from every instrument for about 40 minutes, and say who decides whether to do it. (10 minutes)
  - Add checking the breakers' rating for 115-volt AC use to Anita's task list, since Glenda's approval waits on it. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The power panel drawing sends about ten ground connections to a single stud, though the same drawing allows no more than four. It needs a ground bar or several studs, and none is drawn or on the parts list. *(does not work)*
2. The first-power checklist switches the rack off at step 5, then asks for 115 V readings at step 7. Nothing is live at that point. A step to switch the rack back on is missing. *(does not work)*
3. The estimate that the methane tray may shake at 0.11 to 0.20 g, above the maker's 0.10 g limit, is only typed in. The workbook has no calculation for it, so the reviewer cannot check the one figure that questions the chosen mounts. *(missing)*

Slips that would do no harm:

1. To restart methane in flight, the operator is told to shut down the data system until it is warm, about 40 minutes. The note never says this stops recording from every instrument, so nobody is prompted to weigh the cost. *(missing)*
2. Glenda is asked to approve the breakers on the 115 V circuits once Anita has checked their AC rating, but Anita's own task list leaves that check out. It should be added. *(missing)*
3. The note says one-generator current with ozone is 28.8 A "even without the display". That figure also leaves out the 10 W contactor coil; without the display alone it is 29.2 A. Both exceed the 28 A limit. *(fact or figure)*

The verdict: A thorough, sound design: equipment choices, electrical loads, hold-down and signal wiring all check out. Before building, the panel grounding and the first-power checklist need correcting, and the methane tray vibration estimate needs its calculation shown.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches nearly every hidden conflict in the files, such as low-voltage current, the exit keep-out, uneven isolator loads and crossed data pins, and resolves each into one design. | It finds the conflicts buried in the files, such as sagging voltage, uneven tray load, the exit keep-out and crossed serial pins, and designs around each. | It catches the folder's traps (low-voltage current, pump power factor, uneven isolator load, blocked floor plate, swapped pins) and settles on one buildable design. |
| What holds it back | The power panel drawing puts about ten ground wires on one stud against its own four-lug limit, and the first-power checklist omits switching the rack back on. | The power panel grounding is not buildable as drawn: about ten wires share one stud, against the drawing's own limit of four. | The panel lands about ten ground wires on one stud against its own four-lug rule, with no ground bar drawn or ordered. |
| Why this grade | The design works, meets the handbook limits with live calculations, and tells each person what to do. The grounding and checklist slips are quick fixes at review. Most experienced people would have missed at least one serious trap. | The drawings, live workbook and two-page note give one sound design that meets the handbook limits and avoids traps most would miss. The ground stud, checklist step and unshown vibration estimate are quick review fixes. | The whole design hangs together, meets the handbook limits with live sums, and tells each person what to do. The grounding stud, a missing switch-on step and an unsupported vibration estimate are quick fixes at review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The design is sound, parts can be ordered, and the limits are properly checked. But the crew builds from these sheets unaided, and one terminal block breaks the drawing's own rule and one safety check would wrongly fail.
  - Re-plan the Bus A return block so no stud holds more than four pieces, using the spare block in stock, and correct the drawing, wire list and parts count. (15 minutes)
  - Rewrite the first two pre-power checks to say the feeder return wires must be disconnected first; otherwise a good installation appears to fail. (5 minutes)
- **30 minutes** (counts). The design, parts choices and figures are sound and ready for review. But the crew builds straight from the drawings, and one sheet breaks its own wiring limit and gives a test that good wiring would fail.
  - On the power panel drawing, move wires off the overfilled Bus A return block so no stud holds more than four pieces, and update the matching lists. (20 minutes)
  - Correct the first two pre-power checks on the same drawing, telling the crew to disconnect the feeder return wires before testing for no connection. (10 minutes)
- **30 minutes**. The design is sound, meets the handbook limits and the parts can be ordered. Two details on one panel drawing would mislead the building crew: a test that fails on good wiring, and overfilled terminals.
  - Correct the first-power checks on the panel drawing: tell the crew to disconnect the feeder return wires before checking that the two return blocks are isolated. (10 minutes)
  - Rearrange the Bus A return wires so no terminal stud holds more than four pieces, using the spare block if needed, and update the drawing and lists. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pre-power checks tell the crew to expect no connection between the two return blocks, or from them to the chassis. With the feeder return wires attached, a good installation will show one. The step should say to disconnect those wires first. *(reasoning or advice)*
2. The terminal table puts four wires plus a joining link on each stud of the Bus A return block. That is five pieces, against the same sheet's limit of four per stud. One wire should move to another block. *(does not work)*

Slips that would do no harm:

1. The workbook says bus letters can be changed and the loads will follow. Moving ozone to Bus A makes the 'no ozone' row include it and the next row count it twice. The delivered figures are right. *(does not work)*
2. The cover note says Bus A with ozone is 28.8 A 'without the display'. That figure also leaves out a 10 W contactor coil. Removing only the display gives 29.2 A, still over the 28 A limit. *(fact or figure)*

The verdict: A thorough, well-reasoned rack design: the equipment choices, load limits, wiring pins and order dates hold up, and it rightly refuses ozone on one generator. Before building, fix the misleading pre-power resistance check and the overcrowded return terminal block.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the conflicts hidden in the files, such as ozone overloading the single-generator bus and FP-2 blocking an exit, and settles each with numbers. | It catches the traps in the email thread, such as ozone on one generator, the blocked floor plate and the undersized inverter, and proves each with live calculations. | It catches the traps in the source files, such as ozone overloading the single-generator bus and the blocked floor plate, and backs each choice with live calculations. |
| What holds it back | The power panel sheet has a pre-power check that a good installation would fail, and one return stud carries more wires than its own limit. | The pre-power return check will show a false fault unless the feeder returns are lifted, and one terminal stud is overloaded against the sheet's own limit. | The pre-power continuity check would fail on a good installation, and one terminal stud is loaded beyond the sheet's own limit. |
| Why this grade | It delivers one complete, buildable design and avoids the wrong shortcuts suggested in the emails. The two shop-floor errors are real, but a technician would catch and fix them in minutes without changing the design or parts order. | The design is complete, buildable and meets the handbook limits it could check. It corrects several wrong assumptions from colleagues and openly flags the vibration risk. The two wiring-sheet errors are quick fixes at review and don't alter the design. | A complete, buildable design that meets the handbook limits it could check and corrects colleagues' wrong assumptions. It is open about what still needs measuring. The two shop-floor errors are real but quickly fixed with a marked-up drawing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load analysis rebuilt for S1, S2 and S3 at 27.0/26.5/24.0 V less 1.0 V: 25.3, 23.7, 24.2, 26.8 A on Bus A and 26.2, 25.3, 22.3, 26.7 A on Bus B all agree. All-on at 31.3 A and ozone on one generator at 31.5 A also agree.
- Inverter: 510 W, 627 VA vector sum and 1,250 VA start confirmed. SI-600 fails and SI-1000 passes.
- Feeder route (240 in + 6 ft = 26 ft) and aux route (85 in + 6 ft = 13.1 ft) checked against the cabin plan: correct. FP-2 is inside the exit keep-out, so FP-4 is right.
- Wire gauges, ampacity, breaker limits, 80% rule, contact sizes and voltage drops checked against Table 2-3 and the vendor sheets: all pass and match.
- Weight, CG and hold-down recalculated: 300 lb contents, 358 lb at 26.14 in, 1,730 lb per fitting against 1,850. Correct.
- Vibration card reprocessed with a flat-top FFT: the tone amplitudes and the 0.067 g IM-25 result match. A six-degree-of-freedom model gave about 0.10 to 0.20 g, consistent with the stated rocking estimate.
- Isolator corner loads recalculated: 22.4 lb at rear right. IM-15 is overloaded, and IM-35 and IM-50 exceed 0.10 g. Correct.
- Cooling recalculated: FT-245 gives 11.9 C and FT-330 gives 9.0 C at 14,500 ft. Correct.
- Signal pins traced: RS-232 crossed for A1 and straight for A4, RS-422 A/B swap, 120 ohm termination, differential analog and 1PPS are all correct.
- Power pins traced, including the reversed OZ-9 contacts A and B: correct.
- Parts list, stock, \$4,988 total, lead times and the 18 June order date checked: correct.
- All five drawing sheets inspected at high resolution: legible, 11 x 17, scales measure correctly, title blocks complete.
- Workbook recalculated in LibreOffice: no differences from the saved values. Changing the ozone bus letter from B to A exposed a double count in the Loads comparison block.
- Cover note is two pages and its power-up timing fits the 40 and 75 minute warm-ups and the 90 minute ground cart.

Inspector 2:

- Bus loads for S1, S2 and S3 reworked from the vendor watts: Bus A 25.3 / 23.7 / 24.2 / 26.8 A and Bus B 26.2 / 25.3 / 22.3 / 26.7 A. All agree, and ozone on Bus A in S3 gives 31.5 A as stated.
- Inverter: vector sum is 627 VA with a 1,250 VA pump start. The SI-600 fails and the SI-1000 is right.
- Feeder route on the cabin plan is 240 in, plus 6 ft = 26 ft. Voltage drops, wire ampacity, breaker 80% rule and breaker-to-wire limits all check for W01 to W15.
- Cooling at 14,500 ft and 20 C: the FT-330 gives 9.0 C rise and the FT-245 gives 11.9 C. Agrees.
- Weight and hold-down: contents 300 lb, loaded rack 358 lb, CG 26.14 in, forward fitting load 1,730 lb, side 850, up 309, aft 288. All agree.
- Isolator corner loads: 22.4 lb maximum. Agrees.
- Spectra run on the accelerometer CSV: 0.30 g at 27.5 Hz on the survey legs. The IM-25 gives 0.067 g and the IM-35 gives 0.126 g. Agrees.
- Own six-degree-of-freedom rocking model with the measured phases gives 0.10 to 0.19 g on the survey legs, which supports the stated 0.11 to 0.20 g estimate.
- Pump location: FP-2 is inside the exit keep-out. FP-4 weight and CG limits are met, and the hose is 13.1 ft against a 14 ft limit.
- Signal pinout checked against the vendor sheets: RS-232 crossed and straight cables, RS-422 A/B reversal, 120 ohm termination, analog pairs and connector genders are all correct.
- Power connector pins, including the reversed A4 plug, are correct.
- Parts list checked against stock: quantities, lead times, order-by dates and the \$4,988 total are correct.
- Workbook recalculated in LibreOffice: every value matched the saved values, with no errors.
- Drawings: all five sheets viewed and scales spot-measured on sheet 1 and detail C. They are to scale and legible, and the title blocks are complete.
- Operator power-up timing checked against the warm-up times and the T-90 ground cart: consistent.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): 60 minutes**. The design, calculations and delivered figures are sound, but the crew cannot build the panel or pass the first-power isolation check as written; those two drawing corrections are needed before use.
  - Add to the first-power checks on drawing 2603-02 sheet 2 an instruction to disconnect the feeder return wires before the isolation tests and reconnect them after. (15 minutes)
  - Move one Bus A return wire from the overloaded TB3 stud to another Bus A block, updating the drawing terminal table, wire list and workbook Wires sheet. (45 minutes)
- **GPT-6.1 Terra (OpenAI): 1 hour 35 minutes**. The design is substantially complete, but the build and test instructions need correction, and the editable load analysis can mislead the reviewer.
  - Correct the pre-power checks to isolate and reconnect feeder returns, then set the switches and breakers correctly for the live checks. (20 minutes)
  - Redistribute the Bus A returns and panel ground connections so no stud exceeds four lugs, and update the drawings and parts list. (45 minutes)
  - Fix and test the workbook’s one-generator ozone comparisons when bus assignments are changed. (30 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. POWER (watts). Inverter input: warm-up (300 + 210)/0.86 = 593; running (130 + 210)/0.86 = 395. Data system 85, GPS 30, switch 18, FT-330 fan 55, drawer 24. Nitrogen oxides 370 warm-up, 280 running. Ozone 130, 108. Spectrometer 70. Sample pump 100.<br>Bus A with the drawer on Bus B: S1 all on 781 W; S1 with data system off 696 W; S2 and S3 583 W. Bus B: S1 694 W; S2 582 W; S3 zero.<br>AMPS, shown as watts over bus voltage, then allowing for 6 AWG feeder drop. Either is acceptable. Bus A S1 all on 28.9 / 29.7 (fails); S1 data system off 25.8 / 26.4; S2 22.0 / 22.5; S3 24.3 / 24.9; S3 with ozone 28.8 / 29.6 (fails); S3 with drawer 25.3 / 26.0. Bus B S1 25.7 / 26.3; S2 22.0 / 22.4. Limit is 0.8 x 35 = 28 A.
   - The work **differs, and the work is right**: Same loads and verdicts; amps run higher because it adds coil allowance and assumes the full 1 V drop.
2. POWER-UP. External power on, RACK OFF released. Fan, switch, GPS, inverter, then pump. Wait 2 min, then methane analyzer. Bus B loads can start at once. At about 42 min, with methane stable, data system on (4 min to log). Nitrogen oxides ready at 75 min. The same order applies if the analyzer is restarted in flight. Power-down: analyzer off before pump, data system shut down cleanly, fan last.
   - The work **agrees**
3. INVERTER. Pump 339 VA (210 W, 266 var). Analyzer warm-up 316 VA (300 W, 99 var). Together 510 W, 364 var, 627 VA. SI-1000.
   - The work **agrees**
4. WIRE. Feeder 240/12 + 6 = 26 ft. 6 AWG: 52 ft x 0.44/1000 = 0.0229 ohm. 8 AWG: 0.0364 ohm. Branch current, breaker, gauge and total drop from the mission power panel, with 6 AWG feeders:<br>Inverter, 4 ft, 22.5 A, 30 A breaker, 10 AWG, 0.83 V.<br>Nitrogen oxides, 6 ft, 14.0 A, 20 A, 12 AWG, 0.95 V (14 AWG gives 1.13 V; contacts accept only 14 or 12).<br>Ozone, 6 ft, 4.9 A, 7.5 A, 18 AWG 0.97 V or 16 AWG 0.89 V.<br>Sample pump, 7 ft, 3.8 A, 5 A, 18 AWG, 0.94 V.<br>Spectrometer, 7 ft, 2.7 A, 5 A, 20 AWG, 0.97 V.<br>Data system, 5 ft, 3.6 A, 5 A, 20 AWG, 0.93 V.<br>Fan, 6 ft, 2.35 A, 3 A, 20 AWG, 0.85 V.<br>GPS, 6 ft, 1.3 A, 2 A, 22 AWG, 0.82 V. Switch, 6 ft, 0.8 A, 1 or 2 A, 22 AWG. Drawer, 5 ft, 1.0 A, 2 A, 22 AWG.<br>AC: analyzer 2.75 A and pump 2.95 A running, 5 A breakers. The note that ozone connector pin A is the return and pin B is +28 V is easy to get backward. A worker who uses hot-wire resistance may choose larger wire; accept it where the connector takes it.
   - The work **differs, and the work is right**: Uses 4 AWG feeders, which the handbook permits; more voltage margin. Branch sizes and breakers meet every rule.
5. ISOLATORS. Supported weight 62 + 7 = 69 lb. Heaviest corner is right rear: 69 x (10.8/18) x (8.64/16) = 22.4 lb. Data peaks, vertical: climb 35.2 Hz 0.24 g; cruise 33.0 Hz 0.27 g; survey legs 27.5 Hz 0.30 g, 82.5 Hz 0.42 g. Natural frequency = 3.13 x square root of (4 x stiffness x 1.35 / 69). IM-15 9.2 Hz; IM-25 11.3 Hz; IM-35 14.7 Hz; IM-50 18.2 Hz. Level at the analyzer at 27.5 Hz with 10 percent damping: 0.044, 0.067, 0.126, 0.236 g. IM-35 on static stiffness looks like 12.6 Hz and 0.087 g, which is the trap. The 82.5 Hz line is far above resonance and passes.
   - The work **agrees**
6. COOLING. Heat in rack, running: 583 + 582 - 210 = 955 W. Flow = watts / (density x 1005 x 10 °C). Sea level 168 cfm. At 14,500 ft pressure is 0.576 of sea level: 292 cfm with the cabin at 20 °C, or about 263 cfm with standard-atmosphere density. Ground warm-up, all on: 1,265 W, about 222 cfm. FT-330.
   - The work **agrees**
7. SPACE. Fan 2, inverter 2, methane 6, nitrogen oxides 5, drawer 1, data system 2, GPS 1, switch 1, power panel 2, ozone 3, particles 3 = 28U exactly. The pump would add 4U. Contents are 300 lb with tray and harness; with the pump 338 lb.<br>EXAMPLE LAYOUT (bottom up): fan U1-2; inverter U3-4; methane U5-10; nitrogen oxides U11-15; drawer U16; data system U17-18; GPS U19; switch U20; power panel U21-22; ozone U23-25; particles U26-28. Total weight 358 lb, moment 9,672 in-lb, CG 27.0 in, tension 1,788 lb. The least possible with particles at the top is 1,786 lb. Other orders are acceptable if they meet the rules and the 1,850 lb limit. To check a layout, height of each item = 4.00 + 1.75 x (lowest U - 1) + its own CG height (fan 1.75, inverter 1.6, methane 6.0 above the bottom of its 6U, nitrogen oxides 4.0, drawer 0.9, data system 1.75, GPS 0.9, switch 0.9, power panel 1.75, ozone 2.6, particles 2.6). Add rack 58 lb at 25.0 in and harness 14 lb at 26 in.<br>Side case (3 g over 19 in) and up case (3 g over four fittings) are lower and do not govern.
   - The work **differs, and the work is right**: Methane takes 5U with 0.56 in clear (0.40 needed), so 27U plus a blank; 1,730 lb is within limit.
8. PUMP. FP-4, FS 329. 38 + 4 = 42 lb of 50 lb. Hose 85/12 + 6 = 13.1 ft, so 1/2 in (limit 14 ft). AC cable the same run.
   - The work **agrees**
9. SIGNALS. As in c12. A 120 ohm resistor is needed across Calder pins 7 and 8, since that receiver has none; the DL-16 already has one. Analog: Calder 1, 2, 3 to DL-16 1, 2, 3 and Calder 9, 10, 11 to DL-16 20, 21, 22. GPS pulse by coax to J6. Data system, GPS, spectrometer and drawer to the Ethernet switch.
   - The work **agrees**
10. PARTS TO ORDER, none or too few in stock: SI-1000 (7 working days), four IM-25 (8), FT-330 (6), 6 AWG wire (104 ft needed, 60 ft on hand, 5 days). With Anita's July 1 date, the isolators need ordering right after the June 18 review.
   - The work **differs, and the work is right**: Orders 120 ft of 4 AWG instead of 6 AWG, matching its feeder choice; other items and dates match.

</details>

<details>
<summary>Complications built into the files</summary>

- Low bus voltage. The vendor sheets say the equipment is regulated; the handbook gives 24.0 V on one generator. Shirley's email counts amps at 28 V and Beatriz relies on it to ask for ozone on one engine. A professional works at 24 V, finds about 29 to 30 A against 28 A, and turns ozone down. Dropping the GPS and switch instead is not open, because Beatriz needs time and position with methane.
- Warm-up overload. The loads that must be on Bus A exceed 28 A if all run during the methane warm-up. At 28 V the total looks just inside (27.9 A). The fix is a power-up order with the data system last, which still fits the 90 min of ground power.
- Inverter rating. Shirley's 510 W looks fine on the 600 VA unit in stock. The pump power factor of 0.62 takes the load to about 627 VA, and the 1,250 VA start exceeds the surge rating. The larger inverter takes another 1U and 13 lb, which tightens the layout.
- Soft mount. Anita offers IM-15 isolators on an average-load count. The off-center load overloads one corner. IM-35 is in stock and passes on static stiffness or on cruise data, but fails on dynamic stiffness at the survey-leg propeller speed. Only IM-25 works, and it has to be ordered.
- Rack space, hold-down and cooling interact. Isolator clearance makes the methane analyzer 6U, thin air at 14,500 ft forces the 2U fan tray, and the pump then cannot stay. With the particle inlet at the top, the fan must go at the bottom, and only layouts with the heavy items low pass the hold-down check. The near floor plate, FP-2, is inside the emergency exit keep-out on the cabin plan.
- RS-422 labels. The Calder sheet gives idle voltages with A high. The DL-16 sheet says A is negative when idle. A must be wired to B. The two RS-232 cables also differ: one crossed, one straight.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Load currents are worked from watts at the lowest bus voltage in each condition. | The workbook divides watts by the minimum voltage for each condition (27.0 V in S1, 26.5 V in S2, 24.0 V in S3), because regulated equipment draws more current as voltage falls. With the keyboard drawer on Bus B: Bus A in S2 about 22.0 to 22.5 A; Bus A in S3 about 24.3 to 24.9 A; Bus B in S1 about 25.7 to 26.3 A; Bus B in S2 about 22.0 to 22.4 A. If the drawer is on Bus A, move about 1 A from B to A. Inverter input is AC watts divided by 0.86. |
| c2 | 9 | Bus split keeps methane alive on one generator, and the ozone request is turned down with numbers. | Bus A carries the inverter (analyzer and pump), data system, GPS/time server, Ethernet switch and fan tray. Bus B carries nitrogen oxides, ozone, particle spectrometer and its pump. The keyboard drawer may be on either. The note tells Beatriz that ozone cannot ride through: adding it takes Bus A to about 28.8 to 29.7 A at 24 V against a 28 A limit (about 24 A only if 28 V is assumed). |
| c3 | 7 | Power-up order keeps Bus A at or below 28 A during ground warm-up. | Recognizes that everything on Bus A together in warm-up is about 781 W, or 28.9 to 29.7 A at 27 V, which is over 28 A. Holds a load off until the methane analyzer has warmed up (about 40 min). Expected: data system (85 W) last, giving about 25.8 to 26.4 A, or 26.7 to 27.3 A with the drawer on A. Any order with a shown total of 28 A or less counts. Pump starts about 2 min before the analyzer, and the rack is ready within 90 min. |
| c4 | 6 | Inverter is the SI-1000, chosen on volt-amperes and starting surge. | SI-1000. Warm-up load is 510 W but about 627 VA when real and reactive power are combined (about 655 VA if the two VA figures are simply added), over the 600 VA rating. Pump starting at 1,250 VA is also over the SI-600 surge rating of 1,200 VA. |
| c5 | 9 | Each bus feeder is 6 AWG or larger, from total drop over the full out-and-back length. | Feeder length 26 ft (240 in on the plan plus 3 ft at each end). Drop uses 52 ft of conductor, out and return. At 6 AWG the feeder loses about 0.60 V at 26 A. The branch drop is added and the total to each equipment connector is 1.0 V or less. 8 AWG loses about 0.96 V in the feeder alone, so it fails once any branch is added. 4 AWG is also acceptable. |
| c6 | 6 | Branch wires and breakers meet the 80 percent, wire protection and 1.0 V total-drop rules. | With 6 AWG feeders: inverter 30 A breaker and 10 AWG or larger (12 AWG with a 30 A breaker breaks the 25 A wire limit); nitrogen oxides 20 A and 12 AWG; ozone 7.5 A and 18 or 16 AWG; sample pump 5 A and 18 AWG or larger; data system 5 A and 20 AWG; spectrometer 5 A and 20 AWG or larger; fan 3 A and 20 AWG or larger. Larger breakers are fine if the wire table allows them. AC breakers about 5 A each. |
| c7 | 9 | Isolator is the IM-25, justified by corner load and by vibration on the survey legs. | IM-25. Shows (a) heaviest corner is about 22.4 lb, not 69/4 = 17.3 lb, so IM-15 (18 lb) is overloaded; (b) the flight data show 27.5 Hz at about 0.30 g on the survey legs; (c) natural frequency with the 1.35 dynamic factor is about 11.3 Hz, giving about 0.07 g at the analyzer against 0.10 g. IM-35 comes out at about 14.7 Hz and 0.13 g and fails. |
| c8 | 7 | Fan tray is the FT-330, sized for thin air at 14,500 ft. | FT-330. Heat inside the rack in steady running is about 955 W (pump heat is outside). A 10 °C rise needs about 168 cfm at sea level but about 260 to 295 cfm at 14,500 ft, because a fan moves the same volume but less mass of air. Ground warm-up needs about 220 to 235 cfm. FT-245 therefore passes on the ground and fails at altitude. |
| c9 | 7 | Vacuum pump is moved out of the rack to floor plate FP-4, not FP-2. | Pump with adapter plate (42 lb) on FP-4. Reasons shown: the pump in the rack needs 32U of 28U and puts contents at 338 lb against 320 lb. FP-2 is rejected because it lies in the emergency exit keep-out (FS 226 to 256). Vacuum hose is 1/2 in bore for about 13.1 ft (85 in plus 6 ft). |
| c10 | 7 | Rack elevation fits 28U and meets every placement rule. | All 28U accounted for with no overlap. Methane analyzer takes 6U: 1U for isolators, 4U, 1U clear above. Particle spectrometer is at the top, U26 to U28, with nothing over its inlet. The fan tray is therefore at the bottom, U1 to U2. Keyboard drawer is at U14, U15 or U16. Power panel is between 20 and 50 in above the floor (bottom edge U11 or higher). |
| c11 | 6 | Hold-down tension is calculated and passes for the layout actually drawn. | Loaded rack is about 358 lb. Aft fitting tension = 1.15 x 9 x weight x CG height / (2 x 28), and is 1,850 lb or less. Equivalent limit: CG height about 27.9 in, or total moment 10,010 in-lb. Good layouts give about 1,786 to 1,850 lb. Heavy items are low. Double-stud fittings (TF-220) specified. Heights in the table match the drawing. |
| c12 | 7 | Serial connections are right pin for pin, including the reversed A/B labels on the nitrogen oxides analyzer. | RS-422: Calder 2 to DL-16 4; Calder 3 to DL-16 3; DL-16 2 to Calder 7; DL-16 1 to Calder 8; 5 to 5. This joins Calder "A" to data system "B", because the two makers label polarity opposite ways. Methane analyzer to COM1 is crossed (2 to 3, 3 to 2, 5 to 5). Ozone to COM2 is straight (2 to 2, 3 to 3, 5 to 5). |
| c13 | 4 | Grounding avoids loops: analog wired as true differential, AC neutral bonded once. | Each Calder analog common goes only to the matching negative input (pins 20, 21, 22) and is not joined to analog ground at the data system; shields are grounded at one end only. Inverter neutral is bonded to chassis ground at one point, shown on the schematic. |
| c14 | 8 | A technician could build the rack from the drawings without asking questions. | Scaled elevation with dimensions and a detail of the isolated tray, showing the analyzer not bolted to the rack rails and flexible hoses and cable slack. Power schematic shows both feeders, separate returns, every breaker, gauge, wire number and pin, RACK OFF on both buses, and chassis bond. Text is legible at 11 x 17 with nothing overlapping. Designators and values agree with the workbook. Looks like professional work. |

Fatal mistakes:

- The methane analyzer, its pump (through the inverter) or the data system is powered from Bus B, so the methane record stops when a generator is lost.
- Equipment is mounted in the emergency exit keep-out, including the pump on FP-2.
- Bus A and Bus B are connected together at the rack.
- The drawing set is missing, or has no rack elevation or no power schematic.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
