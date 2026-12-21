# Design the tray sealer PQ sampling plan

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › everyday assignment for O\*NET task 18128

> **O\*NET task:** Design validation study features, such as sampling, testing, or analytical methodologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the sampling and test plan, with pull sheets and lab hours, for qualifying a new sterile tray heat sealer at a medical kit maker. |
|:---|:---|
| Employer (invented) | Canyon Rim Medical Products, Inc., Amarillo, TX |
| To hand over | Excel workbook: sampling and test plan, sample size work, six pull sheets, lab hours |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 25 minutes; Muse Ember: 45 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order VAL-26-0021**  
> **Opened:** Mon 01/12/2026, 8:14 AM  
> **Requested by:** Peter Guzman, Validation (pguzman@canyonrimmedical.com)  
> **Assigned to:** Validation Engineering  
> **Due:** Fri 01/16/2026, end of day  
> **Asset:** SLR-07 tray sealer, tools TL-118 and TL-121  
> **Subject:** Sampling and test plan for the SLR-07 sealing PQ, PQ-26-003
>
> I am writing the PQ-26-003 protocol for the new tray sealer. I need the sampling and test plan to go in it as Attachment B. Please design it for both tools, three runs each.
>
> Put it in one Excel workbook with:
>
> 1. **The plan.** Every seal characteristic marked for the PQ in pFMEA-019, with what SOP-QA-0417 section 5.11 asks for.
> 2. **The sample size work** for seal strength, from the OQ-25-061 data, with live formulas so George Dean can check it when he approves the plan.
> 3. **A pull sheet for each of the six runs.** Scott Dubois will print these for the operators. List every tray to pull, with its sample number, cycle, cavity and the tests it goes to. Show roughly what time each pull comes up.
> 4. **Lab hours by run**, and whether the testing fits before the 03/06 due date. Amanda Tran will book her technician from this.
>
> The plan should also say what we do with a failing result, an invalid test, or seal strength data that are not normal. I will copy that wording into the protocol.
>
> The run dates, quantities and EO bookings are fixed. Try to stay inside the sample allowance on Scott's schedule. Aging and distribution testing are under DVP-26-002, so leave them out.
>
> Attached:
> - SOP-QA-0417 Rev F
> - pFMEA-019 Rev D
> - PKG-0554 and PKG-0975 tray specs
> - OQ-25-061 seal test data
> - PQ-26-003 run schedule
> - Package lab test methods
>
> Peter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OQ-25-061\_seal\_test\_data.xlsx](inputs/OQ-25-061_seal_test_data.xlsx) · Excel workbook, 18 KB
- [PKG-0554\_PKG-0975\_tray\_specs.pdf](inputs/PKG-0554_PKG-0975_tray_specs.pdf) · PDF, 8 KB
- [PQ-26-003\_run\_schedule.xlsx](inputs/PQ-26-003_run_schedule.xlsx) · Excel workbook, 7 KB
- [Package\_lab\_methods\_2026-01.xlsx](inputs/Package_lab_methods_2026-01.xlsx) · Excel workbook, 7 KB
- [SOP-QA-0417\_RevF\_sample\_size\_PV.pdf](inputs/SOP-QA-0417_RevF_sample_size_PV.pdf) · PDF, 88 KB
- [pFMEA-019\_RevD\_tray\_sealing.xlsx](inputs/pFMEA-019_RevD_tray_sealing.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PQ-26-003\_Attachment\_B\_sampling\_and\_test\_plan.xlsx](output/PQ-26-003_Attachment_B_sampling_and_test_plan.xlsx) · Excel workbook, 99 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Peter, Attachment B is ready as one Excel workbook. It stays inside Scott's sample allowance and the 03/06 due date. You and George have one decision to make before the first run on 01/26.
>
> | Each run | Seal strength | Dye (same trays get visual and width first) | Peel | Spares | Total pulled | Allowance | Bench hours |
> |---|---|---|---|---|---|---|---|
> | TL-118 | 16 | 64 | 32 | 16 | **128** | 152 | 10.9 |
> | TL-121 | 40 | 64 | 32 | 8 | **144** | 150 | 14.9 |
>
> - **Seal strength:** the sizes come from the OQ Nominal, 2X data, using the lowest strip per tray. The minimum limit is at 95/99 because of pFMEA line 81.
> - **Lab time:** the six runs need 77.2 hours of the 108 open. Testing finishes Friday 02/27. If the lab closes 02/16 for Presidents Day, it finishes 03/02.
> - **Pull order:** in A3 and B3 the planned stop comes before mid-run. There, P2 is the restart pull and P3 is the middle pull.
>
> **Decision for you and George: do you want more seal strength trays than the SOP minimum?**
> - **At the SOP sizes:** even if the process runs exactly as it did in the OQ, all six runs have only about a 1 in 3 chance of passing the minimum limit.
> - **With 32 trays on TL-118 and 48 on TL-121:** the chance rises to about 3 in 4. These are rough figures, because the OQ had only 16 trays per tool.
> - **What it costs:** pulls go to 144 and 150 per run, still inside the allowance. TL-121 drops to 6 spares. Lab time goes up 12 hours and finishes 03/03.
>
> I recommend the larger sizes, but I built the plan on the SOP numbers. If you agree, the pull sheets and some tray counts in the rules must be reissued before 01/26.
>
> **Please check these before you copy the wording:**
> - **Two rules go further than the SOP.** Any single strip outside 1.00 to 4.00 lbf/in fails the run, and so does a seal defect on any PQ tray, including spares.
> - **Recutting an invalid strip** follows what the OQ data sheet shows. I did not have the TM-031 text, so Amanda should confirm it is allowed.
> - **If TL-118 strength data are not normal** and a transformation does not fix it, 16 trays are too few to judge the run. It would have to be repeated.
> - **Delete section 5 of the Rules sheet before issue.** It holds open points for you and George, not protocol text.
>
> The prepared-by and approval lines are blank for you and George.
>
> Files are in /work/output:
> - PQ-26-003_Attachment_B_sampling_and_test_plan.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 35 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Sample sizes, pull sheets, rules and lab dates agree with the company's procedure, data and schedule. The finish dates are right at the stated six hours a day; only some side cases would not update if hours changed.
- **Nothing** (the middle answer). The sample sizes, pull sheets, rules and lab dates agree with the source files and company procedure. The finish dates are right at the lab's stated six hours a day; the weak spot only matters if those hours are cut.
- **Nothing**. Sample sizes follow the company procedure, pull sheets match the run schedule, and testing fits before the due date at the lab's stated hours. The fixed-hours shortcut only misleads if someone later cuts those hours.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Make all four finish dates follow the daily hours entered, show "not finished" when hours run out, turn the typed conclusion into a live check, and test with reduced hours.
- **35 minutes** (counts). Make all four finish dates follow the daily open hours table, flag testing that doesn't fit, replace the typed 'Every case finishes' with a live check, then test with reduced hours.
- **40 minutes**. Make all four finish dates follow the daily hours table, including when samples arrive, and replace the typed sentence with a formula that flags any case with testing unfinished by 03/06.

**Confirmed mistakes**

Mistakes that matter:

1. The lab hours sheet invites the user to change daily open hours, but three of its four finish dates assume a fixed 6 hours a day, and 'Every case finishes' is typed text. If hours are cut, they can wrongly show testing done on time. *(does not work)*

The verdict: A sound, complete plan: sample sizes, pass limits, pull sheets and failure rules all match the company procedure and source data. The one fault is in the lab hours sheet, where the backup finish dates do not update when the lab's open hours are changed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Sample sizes follow the company procedure exactly, using the right earlier test data, and stay traceable by live formula through to printable tray-by-tray pull sheets. | Sample sizes follow the SOP from the right OQ data, and carry through to printable pull sheets listing every tray with number, cycle, cavity, test and time. | Sample sizes follow the procedure exactly, and the printable pull sheets list every tray correctly and stay inside the sample allowance. |
| What holds it back | Three lab finish dates assume six hours a day, so cutting the editable daily hours can still wrongly show testing finishing on time. | The lab hours summary assumes a fixed six-hour day in three of four cases, so cutting daily hours can still show testing finishing on time. | Three of four lab finish dates assume six hours a day, so cutting the open hours can wrongly show testing done on time. |
| Why this grade | Everything requested is present, correct on the given inputs and ready to use. It also warns that the minimum sample sizes may well fail. The lab-hours flaw only matters if someone changes the daily hours. | Everything requested is there, correct and ready to use, within the sample allowance. It also warns that minimum sample sizes carry a high risk of failing. The lab-hours flaw matters only if bench hours change. | Sample sizes, pull times, tray counts and failure rules are right and ready to use. It also warns that the minimum sizes risk a failed run. The lab-date flaw only matters if the hours change. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Sample sizes, pull sheets, rules and lab booking match the company procedure and source files. The two confirmed slips don't matter: the rules to be copied are correct, and testing still beats the due date.
- **Nothing** (the middle answer). Sample sizes, pull sheets, rules and lab hours follow the company procedure and fit the allowance and due date. The two confirmed slips change no action: the workbook's rules are right and testing still finishes on time.
- **Nothing**. The sample sizes, pull sheets, rules and lab booking follow the company procedure and match the source files. The two confirmed slips change no protocol wording, tray pull or due date. The larger-sample option is the requester's choice.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Rewrite the message's bullet on non-normal strength data to say either tool must repeat the run, because the minimum limit needs 299 trays, matching workbook rules 3.6 and 3.7.
- **5 minutes** (counts). Rewrite that one bullet in the message to say a run on either tool must be repeated, since the minimum-strength limit needs 299 trays, matching workbook rules 3.6 and 3.7.
- **5 minutes**. Rewrite the message's bullet on non-normal strength data to say either tool must repeat the run, because the minimum limit needs 299 trays; the workbook stays unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The message says only TL-118 must repeat a run if strength data stay non-normal. TL-121 must too: the minimum-strength limit would need 299 trays and it has 40. The workbook's own rules say this correctly. *(reasoning or advice)*

Slips that would do no harm:

1. The lab hours sheet says closing a day moves the booking, but two finish dates (all spares used, and the larger sample sizes) are fixed. With 02/16 closed they still show 03/03 instead of 03/04, though that still beats the 03/06 due date. *(does not work)*

The verdict: A sound, complete plan: sample sizes, pull sheets, failure rules and lab hours all check out against the source files. The covering message wrongly suggests only one tool risks a repeat run over non-normal strength data, and two alternative finish dates do not update.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | Sample sizes follow the procedure correctly from the right test data, and carry through to print-ready pull sheets listing every tray. | Sample sizes are correctly derived with live formulas and carried through to print-ready pull sheets that list every tray by cycle, cavity and test. | Sample sizes are correct and traceable, and it warns that the minimum sizes give only a one-in-three chance of passing all runs. |
| What holds it back | The covering message wrongly implies only TL-118 must repeat a run if strength data stay non-normal; the workbook's rules correctly include TL-121. | The message wrongly implies only TL-118 would need a repeat run if strength data stay non-normal, and the recommended larger sample sizes are not built in. | The cover message wrongly implies only one tool would need a repeat run if strength data stay non-normal; the workbook's rules have it right. |
| Why this grade | Everything requested is there, correct and usable, within the tray allowance and due date. It also warns that minimum sample sizes carry a high risk of failing. The one notable error is in the message, not the plan. | All four requested parts are there, correct and usable, and the plan warns that minimum sizes carry a high risk of failing. The one notable error is in the message; the rules to be copied are right. | Everything requested is there and usable: correct sample sizes, six printable pull sheets, lab booking and clear rules. It also flags a real risk of failing. The one notable error is in the message, not the plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the seal strength sample sizes from the OQ Nominal 2X data with non-central t k factors: n = 15 (A) and 36 (B), rounded to 16 and 40. Matches the workbook.
- Compared all 32 OQ trays copied into the workbook with the source file: no differences. Anderson-Darling A² values match my calculation.
- Checked Table 1 and Table 2 assignments for all 12 pFMEA lines marked Y: severity/occurrence, confidence/reliability and n (59 rounded to 64, 29 rounded to 32) are correct.
- Checked k for n = 35 to 40 at 99% and 90% reliability: the values in Rule 2.10 and the n = 35 note are correct.
- Recomputed the pass probabilities (51%, 64%, 33%, 74% and the 10% lower column): all match.
- Checked all six pull sheets by code: 128 or 144 unique sample numbers per run, correct cavities, an even split over pulls and cavities, and correct cycles and times. No errors.
- Checked P1 to P4 order and lid lots, including A3 and B3 where the restart pull comes before the middle pull: correct.
- Recomputed lab hours: 10.87 h and 14.87 h per run, 77.2 h total of 108 h open, finishing 02/27, 03/02 if closed 02/16, and 03/03 with the larger sizes. All match.
- Rendered the workbook to PDF (34 pages) and viewed the Plan, Rules, Sample size, OQ data, Pull schedule and Lab hours pages and one pull sheet page: readable, with no clipped text.
- Compared the statements in message.md with the Rules sheet: one does not match (the non-normal data point).

Inspector 2:

- I recomputed the seal strength sizes from the OQ Nominal 2X trays. Reduced ratios are 3.572 (A) and 2.991 (B), giving n = 15 and 36, rounded to 16 and 40. These match.
- I checked the k values against SOP Table 3 and the non-central t, including n = 35 to 40. They match.
- I recomputed the pass probabilities (51%, 64%, about 33% for all six runs, about 74% with the larger sizes). They match.
- I checked all 12 pFMEA lines marked Y, with their severity/occurrence, confidence/reliability, Table 2 sizes and test methods. All are present and correct.
- I recalculated the whole workbook. There were no errors and no difference from the saved values.
- I parsed all six pull sheets. They hold 128 (A) and 144 (B) unique sample numbers per run, in the right format, balanced by pull and cavity, with correct cycles, restart order, lid lots and times.
- I recomputed the lab hours as 10.87 h per A run, 14.87 h per B run and 77.2 h in total, finishing 02/27, or 03/02 if the lab closes 02/16. These match.
- I set 02/16 to 0 hours in the booking table. The plan-as-written row moved, but two of the scenario rows did not.
- I viewed the printed pages. The pull sheets print one pull per page and are readable.
- I compared the message with the Rules sheet. The non-normal data point is stated differently in the two.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 25 minutes**. Sample sizes, k values, tray counts, pull sheets and bench hours all tie to the SOP, pFMEA and OQ data. But the Lab hours sheet still reports testing on time when daily hours are cut, so Amanda Tran cannot book from it as it stands.
  - On the Lab hours sheet, make the three case finish dates in rows 7 to 9 and their days-left counts read the Hours open column instead of dividing by a fixed 6 hours, so cutting daily hours moves them. (15 minutes)
  - Let the booking run past 03/06 so a shortfall shows, and replace the typed 'Every case finishes before the 03/06 due date' line with a formula that names any case that does not fit. (10 minutes)
- **Muse Ember (Meta): 45 minutes**. Rest is ready to use; only top lab-hours dates stay fixed at six hours a day, so cut hours could falsely show on-time completion before booking.
  - Rework Lab hours summary so all finish dates follow the daily hours-open list and the 'every case finishes' line updates itself. (45 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Confidence/reliability from pFMEA-019 and SOP Table 1: weak seal 95/99 (S5, O3 on line 81 governs lines 80, 81, 82, 150); channels/unsealed, voids/wrinkles, contents on flange and warped flange 95/95; seal width 95/95 (S4, O2); seal too strong 95/90 (S3, O2); peel opening 95/90 (S3, O2); lid skew 95/90 (S2, O3).
   - The work **agrees**
2. Attribute sizes per run, accept on 0: dye penetration (TM-034, ASTM F1929), visual (TM-029) and seal width (TM-044) need at least 59; manual peel (TM-046) and lid position need at least 29. Even split over 4 pulls and all cavities gives 64 dye and 32 peel trays per run on both tools.
   - The work **agrees**
3. Seal strength minimum, tool A (OQ Nominal, 2X, lowest strip per tray, 16 trays): mean 2.209, s 0.305, ratio 3.97, reduced 3.57, so n = 15, rounded to 16 trays per run (4 per pull, 1 per cavity). Accept if mean - 3.464s >= 1.00 lbf/in.
   - The work **agrees**
4. Seal strength minimum, tool B (same basis): mean 2.069, s 0.322, ratio 3.32, reduced 2.99, so n = 36 (k 2.983), rounded to 40 trays per run (10 per pull, 5 per cavity). Accept if mean - 2.941s >= 1.00 lbf/in. Using 0X data or all strips as separate units gives a wrong, smaller n.
   - The work **agrees**
5. Seal strength maximum 4.00 lbf/in at 95/90, highest strip per tray: reduced ratios 5.48 (A) and 4.07 (B), so the 15-unit minimum applies and the same strength trays cover it. k = 2.033 for n = 16 and 1.697 for n = 40.
   - The work **agrees**
6. Trays tested per run: 112 on tool A (64 + 16 + 32) and 136 on tool B (64 + 40 + 32), since one tray cannot have two destructive tests. This is 7 cycles per pull on A and 17 on B before spares, inside allowances of 152 and 150. One spare cycle per pull gives 128 and 144.
   - The work **agrees**
7. Four pulls per run: start at cycle 1, middle near cycle 319 (A) or 288 (B), end at cycle 638 (A) or 575 (B), and restart at cycle 376 (A1), 451 (A2), 226 (A3), 361 (B1), 346 (B2), 201 (B3). In A3 and B3 the restart pull comes before the middle pull, so it is P2. Restart times are about 10:00, 19:00, 08:55, 10:30, 18:52 and 09:05.
   - The work **agrees**
8. Lab time with visual on all tested trays and width on the 64 dye trays: about 11.7 h per A run and 16.1 h per B run, 83.2 h in total (about 89 h if width is checked on every tray). At 6 h per working day from 02/11/2026 that is 14 to 15 working days, ending about 03/02 to 03/03, before the 03/06 due date.
   - The work **differs, and the work is right**: Visual is done only on the 64 dye trays, which meets the 59 needed; 77.2 hours, done 02/27, follows correctly.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
