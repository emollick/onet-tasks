# Write a hospital radio system acceptance test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 5355

> **O\*NET task:** Prepare necessary criteria, procedures, reports, or plans for successful conduct of the project with consideration given to site preparation, facility validation, installation, quality assurance, or testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete test procedure, with expected values, data sheets and marked plans, used to accept a new emergency responder radio system in a hospital tower. |
|:---|:---|
| Employer (invented) | Makana Pacific Health, Honolulu, HI |
| To hand over | Word acceptance test procedure with data sheets and marked floor plans |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 38) |
| Left for a person after the AI | **15 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Coleman, Director, Communications & Electronics Engineering, Makana Pacific Health  
> **To:** Jordan Arnold  
> **Date:** Wednesday, January 14, 2026, 8:12 AM  
> **Subject:** Fwd: East Tower ERCES, acceptance test procedure
>
> Good morning Jordan,
>
> I hope you had a restful New Year. Mark's note is below, and I would love for you to take this one. You did such careful work on the last tower.
>
> Please write the acceptance test procedure for the East Tower emergency responder radio system. It should be complete and ready to use, with expected values worked out, data sheets ready to print and fill in by hand, floor plans marked with the test areas, and a plan for the test days, including what time Zachary should start the battery test on the 10th. Follow our standard, CEE-STD-014, and issue it as Rev A for review.
>
> One Word file (.docx) is all I need, please. If I have it by Thursday, January 22, Bryan and I can review it and still get it to Opal Thompson at the Fire Prevention Bureau by the 27th.
>
> Everything I have is attached. Thank you so much, Jordan.
>
> Warmly,  
> Marilyn
>
> ---------- Forwarded message ----------  
> **From:** Mark Lucas, Facilities Development  
> **Date:** Tuesday, January 13, 2026, 4:37 PM  
> **To:** Marilyn Coleman  
> **Subject:** East Tower ERCES, acceptance test procedure
>
> Hi Marilyn,
>
> The East Tower radio system is in, and Hector's crew is ready to test. We have them February 3 to 5 for our own full run, and the Bureau comes to witness on Tuesday, February 10. What we don't have is the procedure. Could one of your engineers write it?
>
> I've attached the Bureau's conditions, the radio office's consent letter, Hector's drawings, data and status email, and the booster data sheet. Could you add your standard and the instrument list?
>
> Thank you, and please thank whoever takes it on. Staff move in March 2, so this one matters to a lot of people.
>
> Mark

Files that came with it ([all of them as text](inputs-as-text.md)):

- [25-0417\_ERCES\_AsInstalled\_Data\_RevC.xlsx](inputs/25-0417_ERCES_AsInstalled_Data_RevC.xlsx) · Excel workbook, 15 KB
- [25-0417\_ERCES\_AsInstalled\_Dwgs\_RevC.pdf](inputs/25-0417_ERCES_AsInstalled_Dwgs_RevC.pdf) · PDF, 78 KB
- [CEE-STD-014\_Acceptance\_Test\_Procedures\_Rev3.docx](inputs/CEE-STD-014_Acceptance_Test_Procedures_Rev3.docx) · Word document, 39 KB
- [CEE\_Instrument\_Register\_2026-01-05.xlsx](inputs/CEE_Instrument_Register_2026-01-05.xlsx) · Excel workbook, 7 KB
- [Corvane\_CV-8824\_DataSheet\_RevF.pdf](inputs/Corvane_CV-8824_DataSheet_RevF.pdf) · PDF, 42 KB
- [OFPB\_Acceptance\_Conditions\_ERCES-2025-0388.pdf](inputs/OFPB_Acceptance_Conditions_ERCES-2025-0388.pdf) · PDF, 66 KB
- [OPSRO\_Consent\_Letter\_C-0612.pdf](inputs/OPSRO_Consent_Letter_C-0612.pdf) · PDF, 42 KB
- [RE\_East\_Tower\_ERCES\_where\_we\_are\_and\_test\_weeks.eml](inputs/RE_East_Tower_ERCES_where_we_are_and_test_weeks.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ATP-25-0417-01\_RevA\_East\_Tower\_ERCES.docx](output/ATP-25-0417-01_RevA_East_Tower_ERCES.docx) · Word document, 1.3 MB

ATP-25-0417-01\_RevA\_East\_Tower\_ERCES.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ATP-25-0417-01_RevA_East_Tower_ERCES.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ATP-25-0417-01_RevA_East_Tower_ERCES.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Marilyn,
>
> The East Tower acceptance test procedure is ready for you and Bryan to review: ATP-25-0417-01, Rev A, one Word file. It is 52 pages and includes the data sheets, calculations and marked-up plans.
>
> **Zachary should start the battery test at 12:30 AM on Tuesday, February 10.** The low battery signal is then due at 8:54 AM and the 12-hour voltage reading at 12:30 PM. Both fall while Opal is on site, with time left for the other six alarms. He should call Security at 10:45 PM Monday. The TR-4 key has to be picked up by 4:00 PM Monday.
>
> **Expected values to know**
> - **Booster gain:** 66 dB outbound and 62 dB inbound. The isolation between the roof and ceiling antennas must therefore be at least 86 dB.
> - **Low battery setpoint:** 33.6 Ah. This is 70 percent of the 48 Ah used in 12 hours, not of the 80 Ah battery rating. The field is still blank in the equipment.
>
> **Where I see risk**
> - **Isolation:** My rough estimate is 67 dB before counting the roof, so the roof has to supply about 19 dB. The booster stays muted until this passes.
> - **Inbound coverage:** The design leaves only 5 to 8 dB of margin inbound, against 18 to 21 dB outbound.
>
> **Questions to settle before Rev 0** (full list in section 3.2)
> 1. Who can be the night watch in TR-4 from 12:15 to 7:30 AM on February 10? I assumed someone from our group, so Zachary can rest before the witnessed test. If nobody can, section T11 has a fallback.
> 2. Can Bryan stay with me until 7:30 PM on February 5? The trial battery run ends after Hector's crew leaves at 4:30.
> 3. Will Elijah Perez approve three things: the low-power cable sweeps, his site keying the voice channels on February 4, and the booster being on the air overnight on February 10?
> 4. Will Opal accept a tolerance of 1.0 Ah on the low battery signal? Her letter gives none, so I proposed one.
> 5. Does Hector agree to Zachary's split shift on February 10?
>
> January 27 is the last day that gives Opal her 10 business days, so comments by Monday the 26th would help. Please also note that test set CEE-0118 goes out of calibration January 30. The procedure uses CEE-0131 instead.
>
> I checked the page layout in LibreOffice, not in Word. If the page numbers shift, right-click the contents list and choose Update Field.
>
> Jordan
>
> Files are in /work/output:
> - ATP-25-0417-01_RevA_East_Tower_ERCES.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 3 |
| Without it | 13 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The limits, calculations, schedule, forms and marked plans are sound and complete for a review issue. Two short gaps could stall the crew on test days, so fix those first. The other faults can stay.
  - Add a step saying how Zachary Harris gets the equipment room key on Monday before his 11:45 PM start, since the key office closes at 4:00 PM. (4 minutes)
  - Make the rule for starting the coverage survey agree with the output test, so logged weak channels do not leave the crew stuck. (6 minutes)
- **13 minutes** (counts). The calculations, limits, start time, data sheets and marked plans are sound and complete enough to review and send. Two short gaps could stall the crew on test days and should be closed first.
  - Add a step giving Zachary Harris the equipment room key on Monday before the key office closes, so he can start the overnight battery test. (5 minutes)
  - Reword the checkpoint before the coverage survey so it can go ahead when weaker channels are logged as minor failures, as the output test already says. (8 minutes)
- **30 minutes**. The calculations, limits, timetable, forms and marked plans are complete and match the source files. Three short corrections are needed because, as written, the crew could be stopped mid-test, locked out at night, or challenged on uncalibrated tools.
  - Settle whether coverage testing may start when some channels are slightly weak: the output test says carry on, but the next sign-off says stop. (10 minutes)
  - Add a step handing the equipment room key to Zachary on Monday before the key office closes, so he can start the battery test that night. (5 minutes)
  - Correct the statement that the stopwatch, thermometer and tape measure need no calibration, and list calibrated ones or an exception agreed with quality assurance. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plan has Jordan Arnold collect the equipment room key on Monday, but Zachary Harris needs it at 11:45 PM to start the battery test. No step hands it over, and the key office closes at 4:00 PM. *(missing)*
2. If channel strengths differ by more than 1 dB, which the expected range allows, the output test says log the weak ones and go on. The next hold point says coverage cannot start unless that test passes. The crew has no clear way forward. *(reasoning or advice)*

Slips that would do no harm:

1. The output level and battery tests put the booster on the air but lack the [RF] mark that prompts the required 30-minute call to the radio office. The planned days are covered by scheduled calls; a separate retest might not be. *(missing)*
2. The procedure says the stopwatch, thermometer and tape measure set no limit needing calibration. They decide the 200-second alarm, room temperature and antenna position limits, and the company standard requires every instrument to be in calibration. *(reasoning or advice)*
3. The starting conditions are supposed to be recorded on Sheet 0, but it has no line for battery float, low battery setpoint or keys. The setpoint is also required before testing starts, yet is only entered during the first test. *(missing)*
4. In the antenna isolation test, the figure shows the booster's ports open while the instructions say to cap them. They should be capped; the reading itself is not affected. *(layout or craft)*

The verdict: A thorough, well-organized test procedure with correct calculations, usable data sheets, marked plans and a sound 12:30 AM battery start. Before release it needs a key handover for the night start and a clear rule for when channel levels differ.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every limit and expected value is correctly worked out from the records, including the 12:30 AM battery start with its allowed window and reasons. | Every limit and expected value is correctly worked out from the installed record and carried into timed schedules, fill-in sheets and marked floor plans. | It correctly turns permit, license and standard limits into expected readings at each instrument, and justifies the 12:30 AM battery start with worked margins. |
| What holds it back | The plan never hands the equipment room key to Zachary for the night start, and uneven channel levels leave the crew stuck at a hold point. | The equipment room key never reaches the night technician on paper, and the output level test conflicts with the hold point before coverage. | Two gaps could stall the crew: no handover of the equipment room key for the midnight start, and contradictory instructions when channel levels differ. |
| Why this grade | It is a complete, usable procedure with correct calculations, printable sheets, marked plans and a workable test-day plan. The key handover and hold-point conflict are real, but review would catch them and each takes a line to fix. | The critical numbers, 12:30 AM start, test steps, forms and plans are right and nearly ready to use. The key handover and hold point conflict are real, but each is a one-line fix in this review draft. | Everything requested is here and usable: correct calculations, printable sheets, clear marked plans and a reasoned hour-by-hour schedule. The key handover and hold-point conflict are real, but each needs only a line or two during the planned review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It is complete, its calculations match the source records, and the forms and marked plans are ready. The remaining slips are small; the planned phone calls already cover the radio notices, and normal review will catch the rest.
- **Nothing** (the middle answer). It is complete, its numbers match the source records, and the start time works. The leftover gaps are small wording points. The planned review would settle them, and the schedule already covers the main radio office calls.
- **Nothing**. It is a complete review draft with sound figures, usable forms, marked plans and a workable battery start time. The remaining slips are small; the daily calls already cover most radio work, and normal review and briefing will settle the rest.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. State in the Monday and night-start schedule, and the keys condition, that Jordan hands Zachary the key in person Monday afternoon, or name an agreed after-hours pickup point.
- **15 minutes** (counts). Name who gives Zachary the room key on Monday, when and where, such as Jordan before leaving or the security desk, and add it to the checklist and both schedules.
- **15 minutes**. Name how Zachary gets the key, such as Jordan handing it over Monday or leaving it at the 24-hour security desk, and add this to the checklist and both day schedules.

### Confirmed mistakes

Mistakes that matter:

1. Jordan collects the equipment room key on Monday, but the plan never says how Zachary gets it before arriving alone at 11:45 PM. He could be locked out and miss the 12:30 AM battery start. It needs a named handover or a pickup point. *(missing)*

Slips that would do no harm:

1. The radio office must be called 30 minutes before steps marked [RF], but tests T7, T8 and T11 switch the booster on without that mark. The no-night-watch fallback also switches on at 7:45 AM, only 15 minutes after the morning call. *(reasoning or advice)*
2. If channel levels differ by more than 1 dB, test T8 says to log the weak ones and carry on. Hold point HP-4 says coverage testing cannot start until T8 passes. HP-4 should allow this exception. *(reasoning or advice)*
3. The first sign-off, HP-1, requires the low battery setting to be already entered, but the step that enters it (T1.7) comes after that sign-off. The setting should be checked at the next hold point instead. *(reasoning or advice)*

The verdict: A complete, well-organized test procedure: its calculated values, limits, data sheets, marked plans and 12:30 AM battery start are all correct. The main gap is that nobody is told how the night technician gets the equipment room key; a few sign-off and notice instructions also conflict.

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
| What it does best | Every expected value and converted limit is correctly worked from the as-installed record and carried through to print-ready data sheets and marked plans. | It works out every expected value, limit and start time correctly from the record, and ties them to usable steps and printable data sheets. | It works out every expected value and limit from the installed record, then ties them to a workable hour-by-hour plan and printable sheets. |
| What holds it back | The night plan never says how Zachary gets the equipment room key, which could delay the 12:30 AM battery start. | The night plan never says how Zachary gets the equipment room key, so he could be locked out before the 12:30 AM battery start. | The plan never says how Zachary gets the equipment room key before arriving alone at 11:45 PM to start the battery test. |
| Why this grade | It catches the traps, such as the correct low battery setting and the workable midnight start, and supplies usable sheets and plans. The missing key handover and small sequencing slips are quick fixes in a review draft. | The procedure is complete, with correct calculations, marked plans, fill-in sheets and a well-reasoned 12:30 AM start. The missing key handover matters but is a one-line fix during the review this draft was issued for. | Complete, correctly calculated and ready for review, with clear plans, forms and a sound 12:30 AM start. The missing key handover matters, but one added line fixes it during review. Most engineers would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated donor line (2.40 dB) and all 20 DAS-port-to-antenna losses from the as-installed workbook: all match Sheet 3, B.3 and plan C-1
- Recalculated donor level -46.0 dBm, gain 66 dB, isolation 86 dB and composite +27.8 dBm: correct
- Recalculated noise limit -50.6 dBm, expected -67.0 dBm, Palolo Ridge limit -60.6 dBm, the inbound coverage check and the RF safe distance: correct
- Recalculated full load 4.00 A, electronic load 1.20 A, 48 Ah, setpoint 33.6 Ah, and 8:54 AM / 12:30 PM from a 12:30 AM start: correct and inside Opal Thompson's 8:00 to 2:30 visit
- Re-ran the B.10 isolation estimate from plan positions: about 67 to 68 dB with no roof, agrees
- Checked instrument tags and calibration due dates against the register: correct, and CEE-0118 is properly excluded
- Checked alarm relays, delays, windows, panel addresses and messages against the data sheet and workbook: correct
- Checked the 19 critical areas, 100 test areas, coordinates, room names and Level 4's 32 ft grid against the drawings: correct
- Checked January 27 as 10 business days before February 10: correct
- Rendered the document: 52 pages. Sampled pages, figures and all marked-up plans are legible
- Traced keys, duty desk calls and hold points through the schedule and steps: gaps found

Inspector 2:

- Donor line and all 20 antenna losses, B.1 to B.3, recalculated from the line and component schedules: 2.4 dB and 14.5 to 21.7 dB, all match, pass ranges right
- Donor level -46.0 dBm, gains 66/62 dB, isolation 86 dB: match
- Noise limit -50.6 dBm at the donor port, inbound limit -60.6 dBm at Palolo Ridge, expected -67.0 and -66 dBm: match
- Battery: 4.00 A, 48 Ah, 33.6 Ah setpoint, 1.20 A added load, 80 Ah against 60 Ah needed: match
- 12:30 AM start: low battery 8:54 AM, 12 hours at 12:30 PM, both inside the 8:00 to 2:30 witness window; B.9 table correct
- Isolation estimate in B.10 recomputed at 67.4 dB without the roof: matches about 67 dB
- Ten business days before February 10 is January 27: correct
- Instruments, tags and calibration dates checked against the register: correct, CEE-0118 rightly excluded
- Channels, alarm relays, addresses, messages and delays checked against the inputs: correct
- 14 sweep segments step around all 12 channel frequencies: correct
- Plans C-1 to C-6 viewed: 20 equal areas on each level, 19 critical areas, points agree with Sheet 10
- Rendered in LibreOffice: 52 pages as stated, contents page numbers all land on the right pages, data sheets legible
- Day plans and access walked through step by step: gap found in the TR-4 key handover for the night start
- Hold points compared with test notes: HP-4 and the T8 note conflict

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Donor line loss is 2.4 dB (D-1 1.62 + 0.2 connectors, SA-1 0.2, D-2 0.18 + 0.2), limit 1.9 to 2.9 dB. Donor survey -43.6 dBm gives -46.0 dBm expected at the booster donor port, limit -49.0 to -43.0 dBm.
   - The work **agrees**
2. Outbound gain is 66 dB (+20 dBm per channel minus -46.0 dBm); inbound gain is 62 dB. DAS port level must read 19.0 to 20.0 dBm per channel (standard allows 1 dB, licensee caps at +20). Six carriers total +27.8 dBm, under the +30 dBm rating.
   - The work **agrees**
3. Required isolation is at least 86 dB (higher gain 66 + 20), measured at 859.9875 and 814.9875 MHz. With +10 dBm injected, the reading at the other port must be -76 dBm or lower. The booster stays muted until this passes and Elijah Perez releases it.
   - The work **agrees**
4. Expected loss in dB from DAS port to each antenna connector at 860 MHz, pass within 1.5 dB (shown to 0.01, round to 0.1): L4-1 20.08, L4-2 19.07, L4-3 20.75, L4-4 19.76, L3-1 20.92, L3-2 20.90, L3-3 21.62, L3-4 21.67, L2-1 18.89, L2-2 18.80, L2-3 19.92, L2-4 19.59, L1-1 19.55, L1-2 19.46, L1-3 20.22, L1-4 20.30, B1-1 14.64, B1-2 14.54, B1-3 15.36, B1-4 15.22. From line length x attenuation, 0.1 dB per connector, coupler and splitter losses.
   - The work **agrees**
5. Inbound noise limit at the booster donor port is -50.6 dBm in 10 kHz (-43 dBm ERP - 10.0 dBd + 2.4 dB line). Expected reading is about -67 dBm (-174 + 40 + 5 noise figure + 62 gain), uplink gate held open.
   - The work **agrees**
6. Battery: full load 4.00 A, idle 2.80 A, so about 1.2 A is added on TB3 at idle. 12 h uses 48 Ah; with the 1.25 factor 60 Ah is needed and 80 Ah is installed. End voltage 21.0 V or higher. BM-1 low battery setpoint is 33.6 Ah (70%), reached 8 h 24 min after start.
   - The work **agrees**
7. The battery start on February 10 must let Opal Thompson (8:00 to 14:30) see both the 8 h 24 min alarm and the 12 h reading: no earlier than 23:36 on February 9 and no later than 02:30. Leaving time for the six other alarms after hour 12, about 00:00 to 01:30 is right; a 01:00 start gives 09:24 and 13:00.
   - The work **agrees**
8. Coverage: 5 levels x 20 areas = 100, plus 19 critical areas = 119 points before the witnessed test. Bays are 40 x 30 ft on B1 to L3; Level 4 is 160 x 120 ft, so for example 32 x 30 ft. Witnessed points are 19 + 25 = 44. A level passes with 19 of 20 areas and all critical areas. Document number is ATP-25-0417-01 Rev A; CEE-0118 cannot be used (calibration due January 30), CEE-0131 replaces it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
