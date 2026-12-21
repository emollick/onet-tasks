# Write a generator set factory test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › everyday assignment for O\*NET task 21911

> **O\*NET task:** Determine conditions under which tests are to be conducted, as well as sequences and phases of test operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the factory acceptance test procedure, with load settings, limits, timetable and blank record sheets, for two 300 kW ferry generator sets. |
|:---|:---|
| Employer (invented) | Florence Bend Power Systems, Inc., Omaha, NE |
| To hand over | Word test procedure with timetable and blank record sheets |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **58 minutes**, so 96% of a person's time is saved (three judges: 50 minutes, 58 minutes, 67 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-26-1187-hull247** | Tuesday, October 13, 2026
>
> **Carmen Harrison** 8:12 AM  
> Leilani at Ledge Harbor confirmed the week of Oct 26. Her email is in the folder. She and the ABS surveyor need our test procedure by end of day Friday. Truck is booked Monday Nov 2, so the test week can't slide.
>
> **Lucas Tesfaye** 8:20 AM  
> Can you write it? Factory acceptance test procedure for both 300 kW sets, DG1 and DG2. One Word file, numbered TP-0431 Rev 0, ready to send to Leilani and Christian for approval.
>
> Follow the layout of TP-0388, the tug set from May. That was one set at unity pf with no class, so the load table and sequence won't carry over.
>
> It needs:
> - test conditions and instruments
> - load settings for every point
> - the order of tests for each set and then the two together
> - pass limits as real numbers
> - witness and hold points
> - timetable, Monday rig-in through Friday
> - blank record sheets
>
> Spec 4.2 says what they expect to see.
>
> **Matthew Evans** 8:31 AM  
> My guys will run straight off this and fill in the sheets by hand, so give me what to dial in on LB-1 and LB-2, not just percent. Cell 2 sheet is current. Tell us what has to be set the night before too, and when to fill the day tank. I don't want to find out at 7 AM.
>
> **Carmen Harrison** 8:34 AM  
> Christian is only here Thursday, 9:00 to 3:30. Please make his part fit with some room.
>
> **Lucas Tesfaye** 8:36 AM  
> Put me down as checker and Albert Lane for quality, leave the signatures blank. Everything's in the folder: spec, our data sheet, setpoint list, Cell 2 sheet, Leilani's email, TP-0388.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-12\_Adams\_FAT\_attendance.eml](inputs/2026-10-12_Adams_FAT_attendance.eml) · email, 2 KB
- [247-312-01\_RevC\_SSDG\_purchase\_spec.pdf](inputs/247-312-01_RevC_SSDG_purchase_spec.pdf) · PDF, 10 KB
- [DS-FB300M-HX\_Rev3\_genset\_data\_sheet.pdf](inputs/DS-FB300M-HX_Rev3_genset_data_sheet.pdf) · PDF, 6 KB
- [SP-1187\_RevB\_alarm\_shutdown\_setpoints.xlsx](inputs/SP-1187_RevB_alarm_shutdown_setpoints.xlsx) · Excel workbook, 7 KB
- [TP-0388\_Rev1\_FB150M\_factory\_test\_procedure.docx](inputs/TP-0388_Rev1_FB150M_factory_test_procedure.docx) · Word document, 41 KB
- [Test\_Cell\_2\_capability\_and\_instruments.xlsx](inputs/Test_Cell_2_capability_and_instruments.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-0431\_Rev0\_Hull247\_factory\_acceptance\_test\_procedure.docx](output/TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx) · Word document, 75 KB

TP-0431\_Rev0\_Hull247\_factory\_acceptance\_test\_procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lucas, TP-0431 Rev 0 is written: one Word file, 28 pages, in the TP-0388 layout. The last 18 pages are the blank record sheets. You and Albert are in as checker and quality, with signatures blank. The "Prepared" line is empty and needs a name before it goes out Friday.
>
> **Carmen**
> - Christian's tests run Thursday 09:20 to 13:40, and he signs by 14:20. That leaves 70 minutes before 15:30 for a repeat.
> - Leilani flies home Friday morning, so she needs to sign the release Thursday afternoon.
> - Friday is rig-out only, with no room for repeat tests.
>
> **Matthew**
> - **Load settings:** the LB-1 and LB-2 dial settings are in 3.2 and 3.3 and printed on the load sheets.
> - **Night before:** the checklist is in 5.6. Keep both 120 V heater switches off from rig-in. DG1's goes on after its six starts Tuesday, DG2's after its six starts Wednesday. Don't preheat the raw water loop, because 85 deg F water could spoil the cold start.
> - **Day tank:** fill it Monday 15:45, Tuesday 15:35 and Wednesday 16:00. The two load runs use about 242 gal and the tank gives 240, so DG2 can't run on what DG1 leaves.
> - **Instruments:** use PA-3 and OT-2. PA-2 and OT-1 are out. You also need a continuity tester, which isn't on the cell list.
> - **Long days:** Tuesday and Wednesday can each take one extra hour at 100 percent, no more.
>
> **Lucas, please check these before it goes out. Most are listed in section 9 for Leilani and Christian to accept.**
> 1. The spec and SP-1187 give no tolerance on alarm setpoints, droop or raw water flow, so I set them.
> 2. The low power factor load is 85 kW / 212.5 kVAR. The exact 60 percent load comes out at 0.3999 pf, which leaves no margin under the 0.4 limit.
> 3. The "trip one set" test opens that set's breaker and leaves its engine running. The cell sheet shows no reverse power relay.
> 4. Overspeed is stopped by hand at 2,070 rpm, the spec limit, not the data sheet's 2,160.
> 5. Leilani sees most DG2 alarms after Wednesday's load run, because they don't fit before it. The crew checks them Tuesday.
>
> **Matthew, please confirm three things I assumed:**
> - Each position's 120 V switch feeds both the jacket water heater and the space heater.
> - The oil and raw water pressure sensors can be valved off for the hand pump, or fitted with a test tee.
> - Test switches can be wired into the load share line and the remote stop jumper.
>
> I checked the page layout in LibreOffice, not Word, so page through it once in Word before sending.
>
> The file is `output/TP-0431_Rev0_Hull247_factory_acceptance_test_procedure.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 58 minutes | 4 | 4 |
| Without it | 37 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **31 minutes**. The loads, limits, test order and record sheets are sound and match the specification. A few instructions would trip up the crew or have the customer sign for work not yet done, so fix those before sending.
  - Move refitting the sensors and tagging the stop jumper ahead of the customer's Thursday signature, or give those lines their own Friday sign-off on the release sheet. (15 minutes)
  - Add to the engine start step, for both sets, when to start the cooling water pump, open that set's valve and set 75 gallons a minute. (6 minutes)
  - Give the second set's alarm test a workable Thursday time if Wednesday's run is extended, because the fallback slot clashes with the customer's sign-off and draining. (10 minutes)
- **37 minutes** (counts). The loads, limits, test order and record sheets are sound and complete. A few instructions the crew and customer will follow literally are missing or conflict, and should be corrected before it goes out for approval.
  - Add to the start-test step and the Tuesday and Wednesday timetables when to start the cooling water pump, open that set's valve and set 75 gpm. (8 minutes)
  - Fix the release sheet so the Buyer does not sign Thursday for sensor refitting and jumper tagging done Friday: move that work earlier or add a separate Friday crew sign-off. (12 minutes)
  - Find a workable slot for the second set's alarm test if Wednesday's run is extended, because the Thursday 15:30 slot is already taken and too short. (12 minutes)
  - Make the overspeed limit agree everywhere, so a trip at exactly 2,070 rpm is a pass and only no trip by that speed is a failure. (5 minutes)
- **40 minutes**. The tests, load settings, limits and record sheets are complete and match the specification. But the crew works straight from this, and it omits turning on cooling water, has a sign-off before the work, and one fallback slot clashes.
  - Add to the Tuesday and Wednesday start-up steps: start the cooling water pump, open that set's valve and set 75 gallons a minute, since both are left off overnight. (10 minutes)
  - Fix the final release sheet so the customer does not sign Thursday for refitting and tagging done Friday: move that work earlier or add a separate Friday sign-off. (15 minutes)
  - Find a workable time for the second set's alarm test if Wednesday's full-load run is extended, because the Thursday 15:30 slot is already taken. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The crew is told to leave the cooling water pump off and valves shut overnight, but no step on Tuesday or Wednesday tells them to start the pump and open the valve. Step 6.2 should say so, with the 75 gpm flow. *(missing)*
2. The Buyer must sign the inspection and release sheet on Thursday, yet it covers sensors refitted and a jumper tagged, which the crew does on Friday after she leaves. That work should come first, or have a separate Friday sign-off. *(reasoning or advice)*
3. If Wednesday's full-load run is extended, the second set's alarm test moves to Thursday 15:30. That slot is already taken by the Buyer's sign-off, and the 50-minute test would overrun the 16:00 start of draining. It needs its own slot. *(reasoning or advice)*

Slips that would do no harm:

1. The synchronizing step lists four breaker closures but only one opening between them. It should also say to open DG2's breaker before the second closure and DG1's breaker before the fourth. *(missing)*
2. The overspeed limits contradict each other at exactly 2,070 rpm: the table and record sheet accept a trip there, while section 8 says the test has failed at that speed. The specification allows it. *(wording)*
3. The witness table says the first set's alarm tests are on Tuesday. Most are planned for Monday afternoon, with only three on Tuesday, so it should read Monday and Tuesday. *(fact or figure)*

The verdict: A thorough, usable test procedure: load settings, pass limits, witness points and record sheets match the specification, and the surveyor's Thursday visit fits with room. It omits turning on the cooling water, and has the Buyer sign off before Friday's refitting work is done.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | about the same |
| What it does best | Gives the crew exact load bank dial settings, instrument-readable limits, evening-before preparations and fuel fills, with all ABS hold points fitted inside Thursday's visit. | Gives the crew exact load bank dial settings, numeric pass limits, evening-before settings and fuel fills, all fitted around the ABS surveyor's short Thursday visit. | Gives the crew exact load bank dial settings, numeric pass limits and filled-out record sheets for every test, with the surveyor's hold points fitted comfortably into Thursday. |
| What holds it back | It never tells the crew to restart the cooling water pump and open the valve after the cold start, and Thursday's sign-off covers Friday work. | No step tells the crew to restart the cooling water pump and open the valve after the cold start, and the Buyer signs before Friday's refit work. | It never tells the crew to restart the cooling water pump after the overnight shutdown, and the Thursday sign-off covers work done on Friday. |
| Why this grade | It handles nearly every trap in the files: load bank steps, out-of-date instruments, cold starts, fuel and the surveyor's short visit. The missing pump step and sign-off clash are quick fixes during checking. | It covers everything requested, catches traps such as the fuel tank being too small for two runs, and supplies full record sheets. The missing pump step and sign-off timing need short fixes, not a rewrite. | It covers everything asked, catches traps such as fuel, heaters and out-of-date instruments, and its numbers match the source files. The missing pump step and sign-off timing need short fixes; most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The loads, limits, timetable and record sheets are thorough and largely sound. But the crew will follow it literally, and it misses starting the cooling water, turning heaters off and closing breakers before a safety check.
  - Add steps on Tuesday and Wednesday to open the running engine's cooling water valve and start the pump before it runs, without warming the cold-start engine. (10 minutes)
  - Tell the crew to switch each generator's heater off before its engine runs, including Thursday, and correct the step that turns it on after the six starts. (10 minutes)
  - Give Friday's sensor refitting, leak check and jumper tagging their own sign-off, and take those lines off what the Buyer signs on Thursday. (15 minutes)
  - State that both generator breakers must be closed before each emergency stop check, so the check proves they open. (5 minutes)
  - Show the 330 kW ceiling per generator in the full-load pass band, on both the load table and the parallel record sheet. (5 minutes)
  - Add a space for cooling water temperature to both shutdown record sheets, as the Buyer asked for Thursday's tests. (5 minutes)
- **58 minutes** (counts). The plan, load settings, limits and timetable are sound and thorough. But the crew works straight from it, and it misses turning on engine cooling water, leaves a heater on, and has one safety check that proves nothing.
  - Add steps on Tuesday and Wednesday to open the right cooling water valve and start the pump, timed so the cold start is not spoiled. (12 minutes)
  - Add steps to switch each generator's internal heater off before it runs, including Thursday morning, and back on after stopping; correct the instruction after the six starts. (12 minutes)
  - Give Friday's sensor refitting, leak check and jumper tagging its own sign-off, and remove those lines from what the Buyer signs on Thursday. (15 minutes)
  - Tell the crew to close both generator breakers before the emergency stop check, so it actually proves they open. (5 minutes)
  - Add a space on both shutdown record sheets for Thursday's cooling water temperature, which the Buyer asked to have written down. (4 minutes)
  - Show the 330 kW ceiling per generator at full combined load in the load table and on the parallel test sheet. (5 minutes)
  - Add somewhere on the parallel test sheet to write the adjusted load bank settings the crew is told to copy there. (5 minutes)
- **67 minutes**. The load settings, limits, test order and timetable are sound and fit the visitors' hours. But the crew follows it literally, and it misses starting the cooling water, leaves heaters on and cannot prove the emergency stop.
  - Add steps on Tuesday and Wednesday to open the cooling water valve and start the pump before the engine runs, keeping the first start cold. (12 minutes)
  - Add steps to switch each generator's heater off before running, including Thursday morning, and correct the instruction that turns it on after the six starts. (10 minutes)
  - Rewrite the emergency stop check so both generator breakers are safely closed first, then shown to open when each stop button is pressed. (8 minutes)
  - Separate Friday's sensor refitting, leak check and jumper tagging from the release the Buyer signs Thursday, and add a sheet to record that work. (20 minutes)
  - Show the 330 kW limit per generator at full combined load in the load table and on the parallel test record sheet. (5 minutes)
  - Add a space for cooling water temperature to both generators' shutdown sheets for Thursday's tests, as the Buyer asked. (5 minutes)
  - Give the parallel test sheet a place to write the adjusted load bank settings the crew is told to copy there. (5 minutes)
  - Enter the name of the person who prepared the procedure on the front page before it is sent for approval. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The crew is told to leave the cooling water pump off and valves shut overnight. No step on Tuesday or Wednesday tells them to open the valve and start the pump before running the engine, which has no radiator. *(missing)*
2. The heater switch goes on after the six starts and is never turned off, so the generator's internal heater stays on through the full load run. The maker's data sheet says it must be off when running. *(reasoning or advice)*
3. The Buyer signs the release sheet on Thursday, including lines for sensors refitted and jumper tagged. That work, and a leak check of the disturbed joints, happens on Friday after she leaves, with no sheet to record it. *(reasoning or advice)*
4. The emergency stop check must show both generator breakers opening, but the step before leaves them open and nothing says to close them first. As written, the check cannot prove that safety function. *(does not work)*

Slips that would do no harm:

1. At full combined load, the pass band on the load table and record sheet runs to 345 kW per set. The test step caps each set at 330 kW, its overload rating, and the sheet does not show that cap. *(fact or figure)*
2. The Buyer asked for cooling water temperature to be written down for Thursday's tests. The shutdown record sheets have no space for it, though the other Thursday sheets do. *(missing)*
3. The crew is told to copy the adjusted load bank settings onto the parallel test sheet, but that sheet has only pre-printed nominal settings and nowhere to write them. *(layout or craft)*
4. The witness table says DG1's alarm tests are on Tuesday. Most are scheduled for Monday, and only three are done on Tuesday. *(fact or figure)*

The verdict: A thorough test procedure with correct load settings, pass limits, fuel plan and a timetable that fits the surveyor's visit. Before the crew runs from it, it needs steps for cooling water, heater switch-off, the emergency stop check and Friday's sign-off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | better |
| What it does best | It turns the spec into exact dial settings, numeric pass limits and a workable week that fits the surveyor's short visit with room for repeats. | Turns the specification into exact load bank settings and instrument limits, inside a timetable that fits the surveyor's short Thursday visit with time for repeats. | It gives exact load bank settings, numeric pass limits and a workable five-day timetable that fits the ABS surveyor's short Thursday visit with 70 minutes spare. |
| What holds it back | A few operating steps are missing, chiefly opening the cooling water valve and starting the pump, and switching the heater off before running. | Some crew steps are missing, notably opening and starting cooling water, switching off heaters before running, and closing breakers before the emergency stop check. | Some crew steps are missing or wrong: opening cooling water before running, switching heaters off, and closing breakers before the emergency stop check. |
| Why this grade | It catches the traps most people would miss: out-of-date instruments, fuel tank size, cold-start timing and the surveyor's hours. The missing pump, heater and breaker steps are real but quick to add during the approval review. | It covers everything asked, with correct settings, limits, hold points and record sheets, and avoids most scheduling traps. Several missing switching steps and an early release signature need a short correction before the crew uses it. | It covers everything asked, avoids the traps in the files and is nearly ready to send. A few operating steps need correcting before the crew uses it, but those are short edits a checker could make. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every load setting in 3.2 and 3.3 (kVA, amps, pf, LB-1 5 kW steps, LB-2 6.25 kVAR steps, share bands): all correct
- Converted spec percentage limits to instrument values (468-492 V, 59.7-60.3 Hz, 408-576 V, 54-66 Hz, 465.6-494.4 V, 59.4-60.6 Hz, 62.4 Hz droop, 2,070 rpm, 21.5 gal/h, 150 deg C projected): all correct
- Checked low pf load 85 kW / 212.5 kVAR: 275 A, 61 percent, 0.371 pf: meets spec 4.10
- Recomputed fuel: 121 gal per load run, 242 gal for two against 240 usable; the nightly fill plan works
- Checked heat load and raw water at 600 kW: 434 kW against 500 kW, 150 gpm against 160 gpm: fits
- Checked all setpoints, delays and sensor tags against SP-1187 Rev B: match
- Checked instrument IDs, accuracy and calibration dates against the register; PA-2 and OT-1 correctly excluded
- Checked witness and hold points against spec 4.13 and the 12 Oct e-mail: match, except the day shown for DG1 alarms in Table 6C
- Added up the timetable against shop hours, noise limit, the 09:00-15:30 ABS window, 8 h heater-off and 15 min hot insulation: fits
- Rendered the Word file: 28 pages, last 18 are record sheets as the message says; no clipped or overlapping content seen
- Compared DG1 and DG2 record sheets line by line: serials, positions, analyzers, dates and plan times are right
- Traced heater and raw water instructions through 5.6, 6.2 and the timetable: found the problems listed

Inspector 2:

- Recalculated every load setting in 3.2 and 3.3 (kVA, amps, pf, 5 kW / 6.25 kVAR steps, sharing bands): all correct
- Low power factor point 85 kW / 212.5 kVAR: 228.9 kVA, 275 A, 0.371 pf, meets spec 4.10
- Voltage, frequency, transient, droop, fuel and winding limits checked against the spec and data sheet: correct
- All SP-1187 Rev B tags, setpoints and delays compared with table 6A and RS-2: all present and matching
- Instruments, accuracies and calibration dates compared with the register: correct, PA-2 and OT-1 rightly excluded
- Fuel use recalculated: 121 gal per load run, 242 gal for two, tank fills adequate
- Timetable checked against shop hours, noise limits, Adams' and Burton's attendance, and the 12 hour overload rule: fits
- Witness and hold table compared with spec 4.13: W, H and R codes match
- Followed the raw water valve and pump instructions from Monday evening to Wednesday evening: no step opens them
- Compared RS-7 items with the Thursday and Friday work: two items are signed before the work is done
- Rendered the file: 28 pages, 18 of them record sheets as the message says. Sheets viewed closely were legible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Single-set loads at 480 V, 0.8 pf (kW / kVAR / A): 25% 75/56.25/113; 50% 150/112.5/226; 75% 225/168.75/338; 100% 300/225/451; 110% 330/247.5/496. LB-1 dials these kW exactly. LB-2 in 6.25 kVAR steps gives all kVAR exactly except 110%, set 250 (pf 0.797) or 243.75 (pf 0.804), both within 0.80 +/-0.02.
   - The work **agrees**
2. Low power factor block (spec 4.10): 60% of 451 A = 271 A = 225 kVA; at 0.4 pf that is 90 kW and 206.2 kVAR. Set LB-1 90 kW, LB-2 206.25 kVAR, applied and removed on the one master contactor.
   - The work **differs, and the work is right**: 90/206.25 gives 0.3999 pf with no margin. 85/212.5 gives 275 A at 0.37 pf, meets the spec and is disclosed.
3. Parallel loads on a 600 kW / 750 kVA base: 20% 120 kW/90 kVAR/180 A (LB-2 at 87.5 or 93.75); 50% 300/225/451 A; 75% 450/337.5/677 A; 100% 600/450/902 A, rising then falling. Within LB-1 750 kW, LB-2 500 kVAR and the 1,200 A bus. Heat to raw water 2 x 217 = 434 kW, under the 500 kW tower; flow 2 x 75 = 150 gpm, under 160. Trip-one-set test at no more than 300 kW / 225 kVAR combined, done both ways, so the survivor goes from 50% to 100% at most.
   - The work **agrees**
4. Limits as readings: steady 468 to 492 V and 59.7 to 60.3 Hz; voltage adjuster reaches at least 456 to 504 V; droop 60.0 Hz at full load and 62.4 Hz at no load; transient 54 to 66 Hz, back to 59.4 to 60.6 Hz in 5 s; 408 to 576 V, back to 465.6 to 494.4 V in 1.5 s; overspeed set at 2,050 rpm and must trip at or below 2,070 rpm, 115% (hand stop at 2,160).
   - The work **agrees**
5. More limits: kW share within 45 kW and kVAR share within 22.5 kVAR of each set's proportion; winding rise 105 deg C max, so 150 deg C projected to 45 deg C air; vibration 20 mm/s rms; fuel at 100% load 20.5 x 1.05 = 21.5 gal/h; insulation 1 megohm at 500 V DC within 15 min of stopping; jacket water 200 deg F max, oil 50 psi min, exhaust 1,020 deg F max.
   - The work **agrees**
6. Order on each set's load day: cold insulation, six starts (first one cold, charger off), alarms and shop proof of all shutdowns including overspeed at no load, warm-up to 140 deg F, 25/50/75% at 30 min each, 100% for 4 h, straight to 110% for 1 h, 5 min cool-down, hot insulation within 15 min. Loaded time is 6.5 h, so one set per day: DG1 Tue Oct 27, DG2 Wed Oct 28 with the Buyer. It fits 07:00 to 17:30 and the 18:00 noise limit.
   - The work **agrees**
7. Thursday Oct 29, 09:00 to 15:30 (6.5 h), holds the ABS items: shutdowns, transients and low pf on each set, then parallel tests, with both engines warmed to at least 160 deg F. About 5 to 5.5 h including lunch, leaving about an hour spare. Friday morning to 11:30 is for contingency, draining and capping; truck Nov 2.
   - The work **agrees**
8. Night before and fuel: DG1 jacket heater off Monday night and DG2 off Tuesday night, at least 8 h, with jacket water at or below 80 deg F; heaters on for both Wednesday night. The load run burns 121 gal per set, 242 gal for two, over the 240 gal usable tank before starts and warm-up, so fill before Tuesday's run and again before Wednesday's, engines stopped (about 30 min). Use PA-1, PA-3 and OT-2; PA-2 and OT-1 are out of calibration in test week.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
