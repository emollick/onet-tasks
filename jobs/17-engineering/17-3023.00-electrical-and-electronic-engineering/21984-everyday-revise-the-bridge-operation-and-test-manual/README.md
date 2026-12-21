# Revise the bridge operation and test manual

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21984

> **O\*NET task:** Maintain system logs or manuals to document testing or operation of equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a drawbridge's operation and test manual to Revision 4 after new position encoders, motor drives, span locks and a touchscreen were installed and tested. |
|:---|:---|
| Employer (invented) | Biscayne Movable Bridge Services, Inc., Miami, FL |
| To hand over | Revised operation and test manual, Word file and matching PDF |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-0163**  
> **Opened:** Tuesday, February 10, 2026  
> **From:** Tiffany Peters, Bridge Operations Manager  
> **Assigned to:** Gabriel Thomas, Electrical Technician  
> **Site:** Sabal Cut Causeway Bridge  
> **Subject:** Rev 4 of the operation and test manual  
> **Due:** Thursday, February 19
>
> Hi Gabriel,
>
> The new encoders, drives, span locks and touchscreen at Sabal Cut passed their acceptance test on January 28. The manual at the desk still describes the old gear. Can you bring it up to Rev 4?
>
> I need the whole manual, ready to print and put in the binders. Tenders will run the bridge from it, and you and Russell will test from it. I'm training the tenders on it Tuesday the 24th.
>
> Everything is attached:
>
> - Rev 3 of the manual, in Word
> - Ravi's completion summary for CM-25-03, which says how things work now
> - The as-left settings and acceptance test workbook
> - The alarm export from the PLC
> - The work order list since Rev 3 came out. A few other things changed in that time, so the change log in Appendix B needs to catch up too.
> - Russell's email with the markups from the floor
> - New versions of Figures 2-1 and 2-2 from Alice Cook. They're final, so just swap them in.
>
> Section 1.4 has our rules for revising the manual. The monthly test form in Appendix A needs to match the new tests. We'll use it for the February test.
>
> Date it February 19, 2026. Put yourself down as preparer, and keep Ravi and me where we are. Leave the signatures and sign-off dates blank.
>
> Please send back the Word file and a PDF of the same thing, named like the Rev 3 file but with Rev4.
>
> Thanks!  
> Tiffany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CM-25-03\_As-Left\_and\_SAT\_Results.xlsx](inputs/CM-25-03_As-Left_and_SAT_Results.xlsx) · Excel workbook, 14 KB
- [CM-25-03\_Completion\_Summary.pdf](inputs/CM-25-03_Completion_Summary.pdf) · PDF, 48 KB
- [PLC-1\_alarm\_export\_v4.1\_2026-01-28.csv](inputs/PLC-1_alarm_export_v4.1_2026-01-28.csv) · CSV table, 2 KB
- [RE\_OTM-01\_markups\_from\_the\_floor.eml](inputs/RE_OTM-01_markups_from_the_floor.eml) · email, 2 KB
- [SCB-FIG-2-1\_Rev3\_Control\_Block\_Diagram.png](inputs/SCB-FIG-2-1_Rev3_Control_Block_Diagram.png) · picture, 141 KB
- [SCB-FIG-2-2\_Rev3\_Span\_Position\_Points.png](inputs/SCB-FIG-2-2_Rev3_Span_Position_Points.png) · picture, 136 KB
- [SCB-OTM-01\_Rev3\_Operation\_and\_Test\_Manual.docx](inputs/SCB-OTM-01_Rev3_Operation_and_Test_Manual.docx) · Word document, 303 KB
- [SCB\_work\_orders\_2022-06\_to\_2026-02.csv](inputs/SCB_work_orders_2022-06_to_2026-02.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.docx](output/SCB-OTM-01_Rev4_Operation_and_Test_Manual.docx) · Word document, 310 KB
- [SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.pdf](output/SCB-OTM-01_Rev4_Operation_and_Test_Manual.pdf) · PDF, 684 KB

SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.pdf (the first 1 of 22 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCB-OTM-01_Rev4_Operation_and_Test_Manual.pdf, page 1" width="300"></a>

SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SCB-OTM-01_Rev4_Operation_and_Test_Manual.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Tiffany,
>
> Rev 4 of the manual is ready as a Word file and a matching 22-page PDF. It's dated February 19, 2026, with Gabriel as preparer and the signatures and dates blank. Please print from the PDF, because I checked the page layout there and not in Word itself.
>
> The rules in Section 1.4 are followed. The test form is now SCB-F-12 Rev D and fits on one page. February is an even month, so use the motor 2 rows.
>
> **Please have Ravi confirm these before he signs:**
> 1. **Approval for key BK-4 (5.4).** His summary can be read as the on-call electrician approving the key. Section 5.6 requires you or the on-call supervisor. I kept the 5.6 rule.
> 2. **Channel lights.** With a failed encoder, the tender stops the leaf at 70°, below full open. The lights may then stay red. Nothing I was given covers this, so the manual doesn't either. It needs an answer before training on the 24th.
> 3. **Wording I added where the sources were silent:**
>    - the technician checks for alarms A005, A121 and A122
>    - not starting an opening if an encoder tile isn't green or a leaf doesn't read zero (4.1)
>    - the BK-4 test setup: gates down, locks drawn, a second person on the walkway (6.9)
>    - standing clear once the inclinometer is set (6.4)
>
> **Please have Russell check:**
> - **East rack paint mark.** The east leaf now stops at 73.5°, not 74°. The painted full-open mark may still be at the old spot. I left that paragraph alone, as he asked.
> - **Navigation light alarm (A091).** I kept "check the transfer relay" from Rev 3. Is that relay still there with the LED units?
>
> **New baselines, worked out by the manual's own rules:**
> - **Motor current:** SM-E2 uses runs 1, 3 and 4. Run 2 was in an 18 mph gust.
> - **Run times:** a normal opening is now 95 seconds and a normal closing is 106.
> - **Insulation:** readings are corrected to 40 °C, so they're lower than the raw numbers in the workbook.
>
> **Also changed:**
> - I moved the warnings in 5.3, 5.6 and 6.2 ahead of their steps, as Section 1.3 requires.
> - Appendix B has seven new entries. Routine tests, adjustments and same-part repairs are left out, as its rule says.
>
> When the new binders go out, please pull all the Rev 3 copies. They still give a 5-minute drive wait, which is now 15, and the dead after-hours number.
>
> Files are in output/:
> - SCB-OTM-01_Rev4_Operation_and_Test_Manual.docx
> - SCB-OTM-01_Rev4_Operation_and_Test_Manual.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Settings, test limits, alarms, phone numbers and the change log match the source records, and the form fits one page. One step says "push" for a lever being pulled, but the meaning is clear and power is locked off.
- **Nothing** (counts). Settings, test limits, alarms, contacts and change log match the source records, and the form fits one page. One step says "push" for a lever being pulled, but its end position is clear and power is already locked off.
- **Nothing**. Settings, test limits, alarms, emergency steps, figures and change log match the source records, and the test form fits one page. One "push" should read "pull", but the sentence before it makes the direction clear.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Section 5.5, step 3 says to pull the lock's hand lever to HAND, then "Push it all the way to the stop." It should say to pull it all the way, as Section 6.6 does. *(wording)*

The verdict: The manual is complete and ready to print: settings, test limits, alarms, emergency steps, change log and one-page test form all match the source records. The only flaw found is a muddled pull-then-push instruction for the lock hand lever.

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
| What it does best | It carries every change from seven sources through all sections, with test baselines correctly recalculated and the gusty run left out. | Every setting, alarm, baseline and contact was carried through correctly from scattered sources, including discarding the gusty test run and temperature-correcting the insulation readings. | Every setting, alarm, phone number and test limit matches the source files, including baselines correctly recalculated with the gusty test run left out. |
| What holds it back | One hand-lever step in Section 5.5 says push where it should say pull, which Tiffany would need to correct by hand. | Section 5.5 tells the reader to pull the stiff hand lever, then "push" it to the stop, a small wording contradiction. | One hand-lock step says to pull the lever, then "push" it to the stop, which could briefly confuse someone working over water. |
| Why this grade | The whole manual is updated, follows the company's own revision rules, and its settings, alarms and test limits match the records. Most professionals would miss a few scattered changes; this has only one harmless wording slip. | The manual is complete, correct and ready to print. It follows the company's own revision rules, removes the old equipment and keeps the test form to one page. Most professionals would miss several of these details. | The manual is complete and ready to print. Old equipment is gone, new procedures and limits are right, the house revision rules are followed and the test form fits one page. Only a harmless wording slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The settings, alarms, test limits and recalculated baselines I checked match the source records, and the test form fits one page. One "push" that should say "pull" is clear from context, with power already locked out.
- **Nothing** (counts). Settings, alarms, tests, form and change log match the source records, and the new baselines check out. The one clumsy "push" follows a clear "pull from MOTOR to HAND", with power locked out, so nobody would be misled.
- **Nothing**. Settings, test limits, alarms, phone numbers and the change log match the source records, and the test form fits one page. The one clumsy "push" wording repeats the floor note, and the labelled lever makes the meaning plain.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Section 5.5, step 3 says to pull the hand lever to HAND, then says "Push it all the way to the stop." The directions clash. It should say pull it all the way, as Section 6.6 does. *(wording)*

The verdict: The manual is complete and ready to print. Its settings, test limits, alarms, change log and one-page form match the source records, and open safety questions are flagged for the engineer. The only flaw is one clumsy pull-then-push instruction for a hand lever.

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
| What it does best | Carries every setting, alarm, test limit and recalculated baseline correctly from six scattered sources into one consistent, usable manual that follows the house revision rules. | Every setting, baseline, alarm, procedure and log entry was carried through correctly from scattered sources, following the manual's own revision rules. | It carries every equipment, setting, alarm and contact change through the whole manual, with new baselines correctly calculated from the raw test data. |
| What holds it back | One hand-lever step says pull and then push, and the Word layout was not checked in Word itself. | One hand-lever step in Section 5.5 says pull, then push, which could briefly confuse someone moving a lock by hand. | The hand-lever step in Section 5.5 says pull, then push, and a few operating questions still need Ravi's answer before training. |
| Why this grade | The manual is complete, correct and ready to print. It avoids traps such as the windy test run and uncorrected readings, and flags real safety questions before training. Most technicians would miss some of these. | The manual is complete, printable and correct on safety waits, limits and recalculated baselines. The test form fits one page. The message flags real open questions, such as the channel lights, that most technicians would miss. | The manual is complete, follows the company's own revision rules and can be printed as is. Figures match the test records, the form fits one page, and real safety questions are flagged. Only a trivial wording slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated motor current baselines and ±15% bands from the acceptance runs (SM-E2 from runs 1, 3 and 4): all of Table 6-2 and the form limits match.
- Recalculated nominal run times over the 12 valid runs: 94.8 s and 106.1 s, so 95 and 106 s, with form bands 90 to 100 s and 101 to 111 s. Correct.
- Recalculated insulation baselines corrected to 40 °C (252, 221, 224, 353, 407, 382 MΩ) and their half values: Table 6-3 matches.
- Compared Tables 3-1, 3-2, 3-3 and 3-4 with the as-left workbook and completion summary: all values match, including the east leaf at 67.5/73.5/74.5°.
- Compared Table 7-1 with the PLC alarm export: every enabled alarm is present with the right class and setpoint, retired numbers are gone, and spares are left out.
- Compared Sections 5.3 to 5.10 and 6.3 to 6.9 with Ravi's summary and Russell's markups: steps, 85 turns, 7 s, 8 s, 3.4 A and 33 s all match.
- Filtered the work order list by the Appendix B rule: seven entries qualify, and the same seven are listed in order of completion.
- Searched for leftover Rev 3 items (cams, dials, AD-1, SS-W/E, Halden, the 0142 number, 40 mph, withdrawn vendor manuals): they remain only in the history and change log, where they belong.
- Compared change bars paragraph by paragraph with Rev 3: changed and new body text is barred, and old bars are gone except where the content changed again.
- Checked the figures by checksum: both embedded images are identical to Alice Cook's new files and agree with the text.
- Rendered the Word file and compared it with the PDF: both are 22 pages with identical text, the contents page numbers are right, and the test form fits on one page.
- Checked cover, footer, preparer, blank signatures, contacts, related document revisions and file names: all as asked.
- Checked the claims in the message against the files: no false statement found. The BK-4 approval conflict and the channel light gap are real and are flagged.

Inspector 2:

- Motor current baselines and ±15% bands recalculated for all four motors (SM-E2 from runs 1, 3 and 4, run 2 excluded for wind): Table 6-2 and the form all match.
- Nominal run times averaged from the 12 valid runs: 94.8 s opening and 106.1 s closing, so 95 s and 106 s are right. The form's ±5 s limits are right.
- Insulation readings corrected to 40 °C with the manual's formula: 252, 221, 224, 353, 407 and 382 MΩ. These and their half-value limits match Table 6-3.
- Tables 3-1 to 3-4 checked against the as-left workbook: all position settings, drive settings, timers and interlocks match. T-8 is 5 min per WO-23-0412.
- Table 7-1 checked line by line against the v4.1 alarm export: numbers, classes, setpoints and delays match. Retired A081 to A083 are out, spares are omitted and gaps are left.
- Sections 2, 4, 5 and 6 compared with Ravi's summary: the drive fault, comm loss, encoder fault/BK-4, disagree, HMI loss, hand crank and new test procedures are carried over correctly.
- Russell's markups all found: 7 s locks, 0177 number, 85 turns, inclinometer pad, HMI amps, clamp-on for locks, proximity connector unplugged, contacts, one-page form with both readings.
- Appendix B checked against the work order list: the seven new entries are the right ones, in order of completion, and routine and same-part jobs are left out.
- Section 1.4 rules checked: Rev 4 and date on the cover and in the footers, revision line added, change bars on changed text and titles, old bars on unchanged text removed, section numbers kept, form at Rev D.
- Figures 2-1 and 2-2 in the Word file are byte-identical to the new files supplied.
- Searched the Word file for old equipment names, the old phone number and the old drive wait: they remain only in historical log entries.
- All 22 PDF pages viewed: nothing clipped or overlapping, contents page numbers correct, test form on one page. A fresh conversion of the Word file gives the same text and 22 pages.
- Cover message claims checked: page count, seven log entries, moved warnings, motor 2 for February and the flagged open questions all hold up.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Motor current baselines (Table 6-2), average of three runs in wind of 10 mph or less, with ±15% band. SM-W1 open 24.6 A (20.9 to 28.3), close 22.1 (18.8 to 25.4). SM-W2 open 25.3 (21.5 to 29.1), close 22.6 (19.2 to 26.0). SM-E1 open 23.8 (20.2 to 27.4), close 21.6 (18.4 to 24.8). SM-E2 open 24.4 (20.7 to 28.1), close 22.1 (18.8 to 25.4), using runs 1, 3 and 4 because run 2 had 18 mph wind.
   - The work **agrees**
2. Insulation baselines at 40 °C (Table 6-3), R40 = Rt x 0.5^((40-T)/10): SM-W1 252 MΩ, SM-W2 221, SM-E1 224, SM-E2 353, SL-N 407, SL-S 382. Investigate below half: 126, 110.5 (or 111), 112, 176.5 (or 177), 203.5 (or 204), 191. The 5 MΩ floor stays.
   - The work **agrees**
3. Nominal times, average of the 12 valid runs: opening 94.8 s, so 95 s; closing 106.1 s, so 106 s. Form bands become 90 to 100 s and 101 to 111 s. The times also appear in Sections 4.2 and 4.3.
   - The work **agrees**
4. Position settings W / E: near closed 8.0 / 8.0°, near open 68.0 / 67.5°, full open 74.0 / 73.5°, soft overtravel 75.0 / 74.5° (new), OT switch 76° unchanged. Creep 15% (9.0 Hz), acceleration 8.0 s, deceleration 6.0 s, seating torque 35% for 3 s, T-3 12 s, T-5 140 s, new T-9 0.5 s, T-10 5 s, T-11 2 s. New interlocks I-8 (encoder healthy, bypass BK-4) and I-9 (motor change only when stopped with brakes set, no bypass).
   - The work **agrees**
5. DC bus wait goes from 5 to 15 minutes in Sections 2.3, 3.2 and 6.2 (6.7 refers to 6.2). The 50 V check stays.
   - The work **agrees**
6. Alarm table: remove A081, A082, A083. Add A005, A045, A046, A066, A067, A121 to A127 and A131 (13 numbers). Change A041 to A044 to 12 s, A071 and A072 to 140 s, A092 to 35 mph. Spares A025, A140 and A141 are disabled and stay out.
   - The work **agrees**
7. Appendix B gains seven entries in order of completion: WO-23-0118 (LED navigation lights), WO-23-0412 (generator cooldown 5 min), WO-23-0877 (3 kVA UPS, 45 min), WO-24-0277 (G3 fiberglass arm), WO-25-0093 (wind limit 35 mph), WO-25-1188 (CM-25-03) and WO-26-0071 (acceptance test). Routine tests and same-part repairs stay out. The first five also change Sections 2.2, 2.7, 2.8, 2.9, 3.3, 5.2, 5.7, 6.8, 7 and the form.
   - The work **agrees**
8. Lock figures: normal stroke about 7 s, test limit 8 s, current limit 3.4 A, hand crank 85 turns with the lever in HAND. After-hours number becomes 305-555-0177 in 5.1, 5.6 and Appendix C. Guadalupe Hicks is Lead Bridge Tender, and Brittany Bryant is added as weekday dispatcher at 305-555-0140. Form SCB-F-12 becomes Rev D on one page.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
