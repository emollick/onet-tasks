# Write the HL-60 laser calibration procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Technicians](../README.md) › everyday assignment for O\*NET task 20385

> **O\*NET task:** Document procedures, such as calibration of optical or fiber optic equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - If the aiming spot is ragged, step 7.3.12 sends the technician to recut the fiber and view its tip under a microscope with the laser only in standby. It should first say to turn the key off and disconnect the fiber. *What could happen:* The technician could put a fiber still joined to a switched-on laser under a microscope; visible aiming light, or the invisible beam if triggered, could permanently damage the eye.

| What was asked | Write a calibration procedure and data sheet for a new model of surgical holmium laser from bench notes and trial data, and complete the record for one unit. |
|:---|:---|
| Employer (invented) | Wolf River Mobile Surgical, Inc., Memphis, TN |
| To hand over | Word calibration procedure (CP-031), blank Excel data sheet (CF-031-1) and a filled copy for SN 0412 |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **20 minutes**, so 97.4% of a person's time is saved (three judges: 16 minutes, 20 minutes, 24 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi Jacob,
>
> I'm off to the Nashville depot Monday and this one didn't get finished, sorry! We need a calibration procedure for the new HL-60 holmium lasers. Bernice can't release any of them until there's one on file, and the next four land August 24.
>
> I did the bench work and then ran out of week. My notes have the method in the order I want it, and the trial data workbook has the numbers. A couple of things I left for you: the warm-up time, and the uncertainty math. Both come out of the data.
>
> What I need from you:
>
> 1. **CP-031, HL-60 output calibration procedure**, Word, Rev A DRAFT. Follow QP-004 and use CP-014 (the CO2 one) as the pattern for layout. Don't carry its numbers over though, different laser, different sensor, different goggles. Put in a setup figure. My sketch is in the notes, but a cleaner one would be nice.
> 2. **CF-031-1, the data sheet that goes with it**, Excel, blank and ready to use.
> 3. **A second copy of CF-031-1 filled in with my August 11 run on SN 0412.** That proves the sheet works, and it's also the record that lets 0412 go out.
>
> Write it for Kavita. She starts on Bench 3 on the 31st, she's good, but she has never touched an HL-60 and I won't be there to ask. She should be able to go from a cold laser to a label on the cart with nothing but your document and the sheet.
>
> Send all three to Bernice (b.little@wolfrivermobile.com) by Friday the 21st. Sharon will read the safety part before it goes to Karen for release.
>
> Oh, and the PM-118 cert, the Corvane manual section and the equipment list are in the folder too. I think that's everything. Thanks, I owe you lunch.
>
> Nick  
> Friday, August 14, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF-014-1\_RevD\_data\_sheet.xlsx](inputs/CF-014-1_RevD_data_sheet.xlsx) · Excel workbook, 8 KB
- [CP-014\_RevD\_SC-40\_CO2\_output\_cal.docx](inputs/CP-014_RevD_SC-40_CO2_output_cal.docx) · Word document, 42 KB
- [Cal\_cert\_PM-118\_TLO-26-03817.pdf](inputs/Cal_cert_PM-118_TLO-26-03817.pdf) · PDF, 42 KB
- [Corvane\_HL-60\_Service\_Manual\_Section6.pdf](inputs/Corvane_HL-60_Service_Manual_Section6.pdf) · PDF, 51 KB
- [HL60\_bench\_notes.docx](inputs/HL60_bench_notes.docx) · Word document, 97 KB
- [HL60\_trial\_data.xlsx](inputs/HL60_trial_data.xlsx) · Excel workbook, 12 KB
- [QP-004\_RevF\_Calibration\_Procedures.pdf](inputs/QP-004_RevF_Calibration_Procedures.pdf) · PDF, 44 KB
- [Test\_equipment\_list\_2026-08-10.xlsx](inputs/Test_equipment_list_2026-08-10.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CF-031-1\_RevA\_DRAFT\_data\_sheet.xlsx](output/CF-031-1_RevA_DRAFT_data_sheet.xlsx) · Excel workbook, 13 KB
- [CF-031-1\_SN0412\_2026-08-11.xlsx](output/CF-031-1_SN0412_2026-08-11.xlsx) · Excel workbook, 13 KB
- [CP-031\_RevA\_DRAFT\_HL-60\_output\_cal.docx](output/CP-031_RevA_DRAFT_HL-60_output_cal.docx) · Word document, 258 KB

CP-031\_RevA\_DRAFT\_HL-60\_output\_cal.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CP-031_RevA_DRAFT_HL-60_output_cal.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CP-031_RevA_DRAFT_HL-60_output_cal.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nick,
>
> CP-031, the blank CF-031-1 and the filled SN 0412 sheet are done. **They have not gone to Bernice, because I can't send email from here.** Please forward all three to her by Friday the 21st.
>
> **What came out of your data**
> - **Warm-up:** 20 minutes from key on. The output stays within 1% of its final value from 16 minutes, and your rule rounds that up.
> - **Uncertainty:** 2.9% (k=2) at 1.0 J x 20 Hz. Against Corvane's 15% that is 5.2 to 1, so it clears the 4 to 1 minimum.
> - **SN 0412:** passes, next due 2027-02-28.
>
> | SN 0412 stage | Error | Result |
> |---|---|---|
> | As-found, five settings | -11.9 to -13.2% | Adjust; under the 20% line, so no QF-021 |
> | After new shield, 1.0 J x 20 Hz | -7.1% | Adjust |
> | As-left, five settings | -1.3 to +0.1% | Pass |
>
> The sheet works out a new gain of 1.007, the same as you entered.
>
> **Needed from you**
> 1. **Initial and date the 0412 sheet.** I left those blank, and Bernice needs them for the record.
> 2. **Fill in "Prepared by" and the revision history "By" in CP-031.** I left both blank.
> 3. **Confirm the FX-07 setup.** Your sketch looks like the tip sits flush with the front of the V-groove, so I wrote it that way. Your notes don't say how the fiber is held, so the step just says to secure it.
> 4. **Confirm the 20 minutes holds with the laser sitting in STANDBY.** Your trial fired every 2 minutes, which may have helped warm the coolant. It was also one laser on one morning. On the next cold start, take 1.0 J x 20 Hz at 20 and 30 minutes; they should agree within 1%.
>
> **Where I filled gaps**
> - **Fiber tip:** it is also checked before the as-found readings, as the manual asks. The laser itself stays untouched.
> - **Dust blown off the shield:** this counts as touching it, so as-left readings are needed.
> - **As-found over 20%:** Kavita opens the QF-021, then checks the shield and tip. If neither is at fault, the laser goes on HOLD with no gain change.
> - **As-left:** two runs at most, so never more than two gain changes.
> - **Meter warm-up:** you gave no time for the LM-2, so it warms up alongside the laser and is then zeroed.
> - **Release:** I wrote that a unit isn't released until Quality signs the sheet. Bernice should confirm that.
>
> **For Sharon**
> - The aiming check is done in READY with the footswitch moved out of reach. The manual doesn't say whether the aiming beam is on in STANDBY.
> - The L-1 room rules (interlock, warning sign, two people maximum) come from CP-014.
>
> SN 0398 still needs its own full run before it ships.
>
> Files are in /work/output:
> - CP-031_RevA_DRAFT_HL-60_output_cal.docx
> - CF-031-1_RevA_DRAFT_data_sheet.xlsx
> - CF-031-1_SN0412_2026-08-11.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 5 | 3 |
| Without it | 17 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. The method, limits, calculations and filled-in record match the source data. But the aiming check puts a new technician's hand in front of an armed, dangerous laser, and its centering fix does not work. Both are quick to correct.
  - Rewrite the aiming check so no hand is at the sensor while the laser is armed, and an off-center spot is fixed by shifting the sensor relative to the fiber holder. (12 minutes)
  - Put the author's name in the "Prepared by" line and the revision history, as company rules expect. (2 minutes)
- **17 minutes** (counts). The method, limits, uncertainty math and filled record match the source data. But the aiming step puts a hand in front of a dangerous laser and gives a centering fix that cannot work, and the newcomer has nobody to ask.
  - Rewrite the aiming check so no hand is near the beam path once the laser is ready, and so an off-center spot is fixed by shifting the sensor relative to the fiber holder. (12 minutes)
  - Tell the technician not to re-enter the first reading time during the final readings, so the original warm-up record is not overwritten. (3 minutes)
  - Fill in the author's name on the front page and in the revision history. (2 minutes)
- **18 minutes**. The method, limits, calculations and completed record are sound. But a newcomer working alone would follow the aiming step literally, and it puts her hand in front of an armed laser and gives a centering fix that does nothing.
  - Rewrite the aiming check so nobody holds a card by hand once the laser is armed, and so an off-center spot is fixed by moving the sensor relative to the fiber holder. (12 minutes)
  - Tell the technician not to re-enter the first-reading time during the final readings, so the original warm-up record is not overwritten. (4 minutes)
  - Fill in the author's name on the front page and in the revision history. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The aiming check has the technician hold a card at the sensor by hand after the Class 4 laser is set to READY, against the document's own hands-clear warning. The card should be fixed in place first, or the spot checked on the bare sensor. *(reasoning or advice)*
2. The procedure and sheet order a change to the laser's gain setting when any power level fails, even if the 20 W reading it is calculated from is fine. This can push the failing level further out. Gain should change only when 20 W is over 5% off. *(reasoning or advice)*
3. The data sheet's final result still shows PASS and a due date when the gain value typed in differs from the calculated one. The sheet's own line says CHECK, so the final result should block release too. *(does not work)*
4. To center an off-center aiming spot, the procedure says to move the sensor and fiber holder together. That leaves the spot where it was. One must be shifted relative to the other. *(reasoning or advice)*
5. The final readings reuse a step that records the time of the first reading. Followed literally, this overwrites the original time and can hide a warm-up that was too short. That step should be excluded from the final run. *(reasoning or advice)*

Slips that would do no harm:

1. Several numbered steps pack in multiple actions, such as turning off the key, removing both keys and unplugging. The company's writing rule requires one action per step. *(layout or craft)*
2. The "Prepared by" line and the revision history's "By" entry are blank, so the draft does not name its author. Company rules leave only the effective and signature dates blank at this stage. *(missing)*

The verdict: The calculations, limits and completed record for unit 0412 are correct, and the procedure is clear and thorough. Before release it needs fixes to an unsafe aiming check, a centering instruction that cannot work, unnecessary gain changes, and a sheet that can wrongly show PASS.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Takes a newcomer from cold laser to cart label, with warm-up, uncertainty, limits and stop rules all correctly drawn from the trial data. | Warm-up time, uncertainty, limits and correction factor are all right, and every result sends the technician to a stated next step. | Warm-up time, uncertainty, limits and gain are all worked out correctly, and the sheet tells a newcomer what to do after every result. |
| What holds it back | The aiming check has the technician hold a card at the sensor with the Class 4 laser in READY, against its own hands-clear warning. | The aiming check has a hand at the sensor while the Class 4 laser is at READY, and the off-center fix would not work. | The aiming check has a technician hold a card at the sensor by hand while the Class 4 laser is set to READY. |
| Why this grade | All three files are complete, the numbers check out, and the sheet guides each decision. The hand-held card and a few logic slips need fixing, but safety and quality review follow, and most professionals would leave more gaps. | All three documents are complete, the numbers check out against the source data, and the SN 0412 record is sound. A few steps need correcting in review, including one safety step, but most professionals would leave comparable gaps. | All three files are complete, the numbers are right, and the August 11 record is sound. A few steps, chiefly the hand-held card and when to change gain, need correcting in the planned safety and quality reviews. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The method, limits, calculations and completed record are sound and follow Nick's notes. But a newcomer following one step literally would handle and inspect a fiber still connected to a powered, hazardous laser, so that needs correcting first.
  - Rewrite the aiming check so the laser is switched off and the fiber disconnected before its tip is recut or inspected, and the white card is fixed in place before arming. (12 minutes)
  - Tell the technician to enter the first-reading time only once, during the initial readings, so the final readings do not overwrite the proof of warm-up. (4 minutes)
- **20 minutes** (counts). The method, limits, calculations and completed record are sound. But a newcomer working alone could follow the aiming check into an eye or hand hazard, and could overwrite a time the record needs. The fixes are short.
  - In the aiming check, add instructions to switch the laser off with the key and disconnect the fiber before recutting it or viewing its tip under the microscope. (10 minutes)
  - Rewrite the aiming check so the white card is fixed to the sensor before the laser is armed, keeping hands out of the beam path. (6 minutes)
  - State that the first-reading time is entered only once, for the initial readings, so the final readings do not overwrite the proof of warm-up. (4 minutes)
- **24 minutes**. The method, calculations and completed record are sound. But a newcomer working alone would follow the text literally, and it has her examine a fiber still connected to a switched-on laser. A few short text corrections fix that.
  - Rewrite the ragged-spot instruction so the laser is switched off and the fiber disconnected before anyone recuts it or views its tip under the microscope, then restarted properly. (12 minutes)
  - Change the aiming check so the white card is fixed to the sensor before the laser is armed, not held there by hand. (5 minutes)
  - Add the protective eyewear warning directly before the two later steps that switch the laser back on. (4 minutes)
  - Tell the technician to skip the first-reading time entry when repeating the readings at the end, so the original warm-up record is not overwritten. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the aiming spot is ragged, step 7.3.12 sends the technician to recut the fiber and view its tip under a microscope with the laser only in standby. It should first say to turn the key off and disconnect the fiber. *(reasoning or advice)*
2. The aiming check has the technician arm the laser, then hold a white card against the sensor by hand. The warning just above says hands must be clear before arming. The card should be fixed in place first. *(reasoning or advice)*
3. When the shield and fiber are untouched and any setting is over 10% off, the sheet orders a gain change even if the 20 W reading is within 5%. Nick's rule is to change gain only beyond 5%; this can worsen the bad setting. *(reasoning or advice)*
4. The final readings repeat step 8.1.4, which enters the first-reading time. The sheet has one cell for it, so following the text overwrites the original time and loses proof that the laser was warm for the as-found readings. *(reasoning or advice)*
5. If the gain typed in differs from the calculated one, the sheet says CHECK but the final result still shows PASS with a due date. The procedure never says what to do about that message. *(does not work)*

Slips that would do no harm:

1. If the final result shows CHECK, for example for a short warm-up, step 8.7.9 says only to correct the item named. It should say to repeat the affected readings or stop, though earlier steps should normally catch these problems. *(missing)*
2. Steps 8.3.1 and 8.7.4 turn the laser back on with no eyewear warning directly before them, which the house rules require. The general safety section and the first start-up do carry the warning. *(missing)*
3. Several steps, such as 7.3.12, 8.2.14 and 8.8.2, pack in many actions. The house writing rule is one action per step. *(layout or craft)*

The verdict: The warm-up time, uncertainty, limits and SN 0412 results are all correct, and the procedure is thorough. Before release, fix the aiming check, which puts a hand in an armed laser's path and allows fiber cutting with the laser on, plus a few data sheet gaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gets the warm-up, uncertainty and gain figures right and turns them into a sheet that tells a newcomer what to do next. | Gets the warm-up time, uncertainty, gain and limits right, and gives a newcomer a clear next action for nearly every result. | It gets the warm-up time, uncertainty and gain right from raw data, and the sheet tells a newcomer what to do after each result. |
| What holds it back | The aiming check has the technician hold a card at the sensor by hand with the laser armed, and handle the fiber in standby. | The aiming check has a hand holding a card at the sensor with the laser armed, and allows fiber recutting with the laser only in standby. | The aiming check has hands at the sensor with the laser armed, and lets the fiber be recut and inspected with the laser only in standby. |
| Why this grade | All three files are complete, the numbers check against the bench data, and nearly every outcome has an action. The aiming-check safety wording needs fixing at the planned safety review, but most professionals would leave more gaps. | All three documents are complete, the numbers match the bench data, and the sheet guides the technician well. The aiming-check safety steps need fixing, but the planned laser safety review comes before release and the fixes are short. | All three documents are complete, the figures are correct, and a new technician could follow them. The aiming-check safety steps and a few data sheet gaps need fixing, which the planned safety and quality reviews should catch before release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Warm-up worked out from the Aug 10 data: last-five mean 17.204 W, stays within 1% from 16 min, rounds up to 20 min. Matches.
- Uncertainty recalculated by QP-004 Appendix B: 1.20, 0.58, 0.26, 0.13 and 0.46% combine to 1.44%, U = 2.9%, ratio 5.2 to 1. Matches.
- SN 0412 sheet: all raw readings, CF 1.018, corrected watts, errors, gain 1.007 and due date 2027-02-28 checked against the trial data and certificate. All correct.
- Table 1 limits at 10%, 5% and 20% for all five settings recalculated. Correct.
- Asset numbers, eyewear, hazard distance, OD, gain limits and fault codes checked against the equipment list and Corvane Section 6. Correct.
- Blank CF-031-1: no results or errors showing; yellow entry cells unlocked, formulas locked with no password; Letter size, two pages.
- Ran eight made-up cases through the sheet in LibreOffice (all pass, over 20%, shield change, second gain change, run 2 fail, gain over limit, and others). Seven gave the right direction; the case with 1.0 J x 20 Hz already in limits did not.
- Walked CP-031 step by step as a first-time user, following every cross-reference.
- Viewed the filled sheet, page 1 of the blank sheet, the setup figure and six of the ten procedure pages. Legible, and the figure agrees with the text and Nick's sketch.

Inspector 2:

- Warm-up recomputed: last-five mean is 17.204 W and the 1% band is 17.03 to 17.38 W. Output stays inside from 16 min, which rounds to 20 min. Correct.
- QP-004 Appendix B uncertainty recomputed: 1.20, 0.58, 0.26, 0.13, 0.46 give 1.44% combined, 2.9% expanded, ratio 5.2 to 1. Correct.
- CF 1.018 at 2.10 um and the BB setting match the PM-118 certificate. Correct.
- All SN 0412 readings compared with the trial workbook: transcribed correctly. Means, corrected values, errors, gain 1.007 and due date 2027-02-28 are all correct.
- Table 1 limits recomputed at 10%, 5% and 20% for all five settings. Correct.
- Blank sheet run through 14 cases (pass, adjust, stop, fixed stop, second gain, run 2 fail, limits, missing QF-021, short warm-up). Routing is right. One gap: a mismatched gain entry still ends in PASS.
- Sheet checked for locked formulas, no password, yellow entry cells, two Letter pages and no results or errors when blank. Meets QP-004 section 5.
- CP-031 walked step by step through every branch against the manual, the bench notes and QP-004. Problems found in the aiming check and in close-out.
- Page images and the setup figure viewed: legible, no overlaps that hide content, figure matches Nick's sketch. Header carries company, title, number, revision and page x of y.
- PIN not printed, key holder named, CO2 goggle look-alike warning and 1.1 m hazard distance present. Correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Warm-up time is 20 minutes. Final value (mean of last five readings) is 17.20 W raw; 14 min is 1.5% low, 16 min is 0.7% low and all later readings stay within 1%, so 16 min rounds up to the next 5 min = 20 min.
   - The work **agrees**
2. Expanded uncertainty U (k=2) is 2.9% at 1.0 J x 20 Hz. Standard terms: sensor cert 2.4%/2 = 1.20%; drift 1.0%/1.732 = 0.58%; repeatability s 0.46%/1.732 = 0.26%; position over 55 to 65 mm 0.23%/1.732 = 0.13%; fiber 0.79%/1.732 = 0.46%; combined 1.44%. Ratio to Corvane's 15% spec is 5.2 to 1, which meets the 4 to 1 minimum.
   - The work **agrees**
3. Sensor correction factor is 1.018 (certificate TLO-26-03817, 2.10 um row, PM-118 with PM-117 console on the BB setting). Corrected power = raw x 1.018.
   - The work **agrees**
4. Limits in corrected watts for set powers 5, 10, 20, 35, 60 W: as-found 10% = 4.50-5.50, 9.00-11.00, 18.00-22.00, 31.50-38.50, 54.00-66.00; as-left 5% = 4.75-5.25, 9.50-10.50, 19.00-21.00, 33.25-36.75, 57.00-63.00; report 20% = 4.00-6.00, 8.00-12.00, 16.00-24.00, 28.00-42.00, 48.00-72.00.
   - The work **agrees**
5. SN 0412 as-found corrected power 4.37, 8.76, 17.50, 30.82, 52.09 W; errors -12.6, -12.4, -12.5, -11.9 (-11.95 unrounded), -13.2%. All are over 10% and under 20%: adjust, no QF-021.
   - The work **agrees**
6. SN 0412 after the new blast shield: 18.58 W corrected, error -7.1%, still over 5%. New MON GAIN = 1.084 x 18.58/20.0 = 1.007, matching what Nick entered (0.989 would mean the correction factor was left out). Change 0.077 is under the 0.150 limit and 1.007 is inside 0.850 to 1.200.
   - The work **agrees**
7. SN 0412 as-left corrected power 4.96, 9.99, 20.01, 34.68, 59.25 W; errors -0.8 or -0.9 (-0.85 unrounded), -0.1, +0.1 (0.05 unrounded), -0.9, -1.3%. All pass 5%. Next due 2027-02-28 (6 months from 2026-08-11, last day of month).
   - The work **agrees**
8. Order and safety content: as-found before any cleaning; shield and fiber tip inspected every time with key off and mains unplugged; three readings at 1.0 J x 20 Hz if either was changed; gain from that reading; restart to apply, 60 s firing, then five as-left points; stop and red HOLD tag after two gain passes. Eyewear EW-21 to EW-24 (OD 5+ at 2,100 nm), not the look-alike CO2 pair; hazard distance 1.1 m; PIN and service key held by Sharon Reyes, PIN not printed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
