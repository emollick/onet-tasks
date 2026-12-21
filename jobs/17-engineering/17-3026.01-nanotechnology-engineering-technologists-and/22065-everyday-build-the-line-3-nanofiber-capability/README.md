# Build the Line 3 nanofiber capability package

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanotechnology Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22065

> **O\*NET task:** Prepare capability data, training materials, or other documentation for transfer of processes to production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn qualification-run, SEM and gauge data into a process capability workbook and a one-page operator posting for moving a nanofiber coating to production. |
|:---|:---|
| Employer (invented) | Tallahala Filter Media, Inc., Jackson, MS |
| To hand over | Excel workbook and one-page PDF line posting |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **12 minutes**, so 98.8% of a person's time is saved (three judges: 10 minutes, 12 minutes, 15 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 43 minutes; Muse Ember: 50 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#line3-transfer** | Thursday, December 10, 2026
>
> **Natalie Novak** 10:42 AM  
> between meetings so this will be choppy. gate review for the Line 3 nanofiber transfer is Tues 12/15 at 9 and Bernice won't open it without the capability package. can you build it?
>
> **Natalie Novak** 10:43 AM  
> all in the folder: transfer plan TP-26-011, Line 3 run log, lab results, SEM fiber export, the gauge studies, QP-0714 and the blank front page form. 30 rolls, Nov 9 to 18. night shift had the dehumidifier trip in there, it's in the log
>
> **Natalie Novak** 10:45 AM  
> do it the way QP-0714 says, all four CTQs. I haven't looked at the numbers yet, so fill in the disposition and the actions as you see them and I'll back you up at the gate
>
> **Bernice Mitchell** 10:51 AM  
> Package number is CDP-26-011. Excel, with live formulas please, I click through to the data. The gauge studies for SEM and air perm still need to be worked up, the lab only collected the data. Leave the signature boxes blank.
>
> **Walter Lindqvist** 11:08 AM  
> I need my one page for the line too. Limits for the SPC screen and what my people do when a point is out. Dylan and Ama will be reading it at the windup at 2 am so keep it plain. No Greek letters
>
> **Natalie Novak** 11:10 AM  
> yes, that's the line posting in QP-0714 section 9. PDF, one side of letter, so he can print and tape it up. date it 12/15
>
> **Natalie Novak** 11:11 AM  
> so two files: the workbook (.xlsx) and the posting (.pdf). end of day Monday works. back in a meeting, thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Lab\_results\_TP-26-011.xlsx](inputs/Lab_results_TP-26-011.xlsx) · Excel workbook, 22 KB
- [Line3\_run\_log\_TP-26-011.xlsx](inputs/Line3_run_log_TP-26-011.xlsx) · Excel workbook, 12 KB
- [MSA\_studies\_TP-26-011.xlsx](inputs/MSA_studies_TP-26-011.xlsx) · Excel workbook, 8 KB
- [QF-0714-1\_Rev\_D\_CDP\_front\_page.xlsx](inputs/QF-0714-1_Rev_D_CDP_front_page.xlsx) · Excel workbook, 7 KB
- [QP-0714\_Rev\_D.pdf](inputs/QP-0714_Rev_D.pdf) · PDF, 89 KB
- [SEM\_fiber\_diameters\_TP-26-011.csv](inputs/SEM_fiber_diameters_TP-26-011.csv) · CSV table, 467 KB
- [TP-26-011\_Transfer\_Plan\_Line3.docx](inputs/TP-26-011_Transfer_Plan_Line3.docx) · Word document, 70 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CDP-26-011\_Capability\_Data\_Package.xlsx](output/CDP-26-011_Capability_Data_Package.xlsx) · Excel workbook, 437 KB
- [CDP-26-011\_Line\_3\_Posting.pdf](output/CDP-26-011_Line_3_Posting.pdf) · PDF, 38 KB

CDP-26-011\_Line\_3\_Posting.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CDP-26-011_Line_3_Posting.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Natalie, I've built the capability workbook and Walter's one-page line posting. The process comes out **Conditional**, because air permeability and residual acid both fall short of the 1.33 Ppk needed for Release.
>
> | CTQ | Ppk | %GRR | Disposition |
> |---|---|---|---|
> | Fiber diameter | 1.57 | 22.5% (Usable) | Release |
> | Air permeability | 1.17 | 7.4% | Conditional |
> | Efficiency | 1.47 | 8.6% | Release |
> | Residual acid | 1.19 | 9.4% | Conditional |
>
> **What you may be asked at the gate**
> - **Roll 17 (the dehumidifier trip) is excluded.** It meets all three QP-0714 tests. With it left in, fiber drops to 1.19 and would be Conditional. The process is Conditional either way.
> - **Air permeability is a lane 5 problem.** On its own, lane 5 has a Ppk of 0.996. The operator-side exhaust ran 52 to 82 fpm faster than the drive side on every roll, though each side was inside its window. Balancing the damper should bring Ppk to about 1.7.
> - **Residual acid fails the normality test as measured**, so QP-0714 puts it on the log scale. The unlogged Ppk of 1.89 is not valid. No logged setting explains the scatter. Raising the oven to 99 °C gets only to about 1.2 to 1.3, so I added duplicate samples to find the cause.
> - **Fiber gauge:** J. Patel reads about 2.9 nm higher than the other two analysts and read every lane 5 image in the run. Fiber still passes if you allow for that.
>
> **Please confirm before Tuesday**
> 1. Are the owners and due dates on the front page right? They are my proposals, and nobody named has been asked.
> 2. Is roll 17 actually on HOLD? Its lane 1 fiber is 102.2 nm, below the 105 limit. The log says "tagged" but not HOLD.
> 3. Who takes process calls at night? The plan lists only your extension, 214. The posting tells operators to keep the roll on HOLD and leave a message.
> 4. Is Walter happy to be the "keep running or stop?" call? Neither document has a stop rule. "One step only, then wait" and "restart only when RH is 27 to 34%" are also my wording.
>
> **For Walter:** every roll waits on HOLD for its acid result, which comes the next working day, so check hold rack space. Don't tape the posting up until the gate is signed. It needs reissuing with new limits after the damper and oven changes.
>
> **For Bernice:** the formulas are live down to the single-fiber data. "Prepared by" and the signature boxes are blank. I checked the files in LibreOffice, not Excel, so please open the workbook once before the meeting.
>
> Files are in output/:
> - CDP-26-011_Capability_Data_Package.xlsx
> - CDP-26-011_Line_3_Posting.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 1 |
| Without it | 10 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The calculations, charts and verdict follow the company procedure and can go to the gate review. But night operators will follow the posted sheet literally, and one row lets them speed up the machine over a faulty part.
  - On the operator sheet, change the "Air perm high or efficiency low" row: if a module is arcing or an orifice is worn, change nothing and call Maintenance. (10 minutes)
- **10 minutes** (counts). The results checked against the lab data are right, and the conditional verdict follows the procedure. But one line on the operators' page lets night staff speed up a faulty machine, which could hide the fault.
  - On the operators' page, correct the high air permeability or low efficiency row: if a module is arcing or an orifice is worn, change nothing and call Maintenance. Reissue the PDF. (10 minutes)
- **12 minutes**. The calculations, exclusion, gauge studies and conditional verdict hold up and can go to the gate review. One row on the operators' sheet lets them adjust speed over a faulty machine part, so correct it before posting.
  - On the operator posting, change the "Air perm high or efficiency low" row: if a module is arcing or an orifice is worn, change nothing and call Maintenance. Then re-export the page. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. On the operator posting, the "Air perm high or efficiency low" row allows faster carriage speed even when a module is arcing or an orifice is worn. That could mask the fault and raise acid; it should say change nothing and call Maintenance. *(reasoning or advice)*
2. The front page says raising the oven to 99 °C should give an acid score of 1.2 to 1.3. The workbook's own low estimate is 1.18, slightly below today's 1.19, so the change may gain nothing. The page should say so. *(reasoning or advice)*

Slips that would do no harm:

1. The notes say one run of 25 rolls can close both the air permeability and acid conditions. The package itself expects a further acid fix after the oven change, and that would restart the acid count. *(reasoning or advice)*
2. The "Prepared by" box on the front page is empty. Only the signature boxes were to be left blank, so it should have been filled or raised as a question; the notes do mention the gap. *(missing)*

The verdict: The calculations, control limits and Conditional result are correct and traceable to the data. Before use, fix the operator sheet, which allows a speed change despite a module fault, and the front page, which oversells the oven change for acid.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | The capability numbers, gauge studies and roll exclusion follow the procedure correctly, with live formulas, and trace the air permeability problem to unbalanced exhaust. | The capability figures I recomputed from the raw data match, every procedure rule is followed, and the live formulas trace back to the source data. | Every capability figure and control limit I recalculated matched, and it traces the air permeability problem to unbalanced exhaust on the operator side. |
| What holds it back | The operator posting lets crews raise carriage speed even when a module is arcing or an orifice is worn, which could hide the fault. | The operator sheet lets the crew raise carriage speed even when a module is arcing or worn, which could hide the fault. | The operator posting permits a carriage speed increase even when a module is arcing or an orifice is worn, which could hide the fault. |
| Why this grade | The hard calculations and the conditional verdict are right, and the main cause is properly diagnosed. One posting row and one optimistic acid estimate need quick corrections, but most professionals would leave more to fix than this. | The disposition is right, the hard statistics are right, and the cause of the air permeability problem is well traced. One loose instruction on the operator sheet and one optimistic estimate need quick edits, not a redo. | The calculations, roll exclusion and Conditional verdict are right, follow the procedure and link to live data. One posting row and one optimistic acid estimate need quick corrections, but most professionals would leave more to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The workbook's results and Conditional verdict are sound and ready for the gate. The operators' sheet has one wrong instruction: it lets night crew adjust speed around a faulty module, so fix that before taping it up.
  - On the line posting, change the high air permeability or low efficiency row: if a module is arcing or worn, change nothing and call Maintenance; otherwise carriage speed may go up. (10 minutes)
- **12 minutes** (counts). The workbook's figures and its Conditional result are sound and ready for the review. The sheet for operators has one instruction that could let them mask a faulty machine part, so correct that before posting it.
  - On the operators' one-page sheet, say that if a coating module is arcing or worn, they change nothing and call Maintenance; only otherwise may they raise carriage speed. (12 minutes)
- **15 minutes**. The workbook's figures and its conditional verdict are sound and ready for the gate. One line on the operators' sheet lets them adjust speed around a faulty machine part, so fix it before it is posted.
  - On the one-page operator sheet, say that if a spinning module is arcing or worn, operators change nothing and call Maintenance, then re-export the page. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For high air permeability or low efficiency, the line posting lets operators raise carriage speed even if they find an arcing or worn module. That hides a one-lane fault and adds residual acid. It should say: if a module is faulty, change nothing and call Maintenance. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's 'In study?' Y/N column looks like a switch for leaving rolls out, but it changes only the roll counts. Roll 17 is left out by blanked cells, so changing the flag makes the front page count disagree with the results. Delivered figures are correct. *(does not work)*

The verdict: The capability figures, control limits and Conditional result are correct and trace back to the raw data. The one fault to fix before posting is an operator instruction that allows a carriage speed increase even when a faulty module is the cause.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It follows the procedure correctly throughout, including the log-scale acid analysis, and traces the weak air permeability to unbalanced exhaust in lane 5. | It follows the procedure correctly through exclusion, log-scale acid and gauge studies, with live formulas back to raw data and well-reasoned actions. | Follows the quality procedure exactly, reaches the right Conditional result with live formulas, and traces the air problem to unbalanced exhaust on lane 5. |
| What holds it back | The posting lets operators raise carriage speed even when they find an arcing or worn module, which can hide a one-lane fault. | The operator posting permits a carriage speed increase even when a faulty module is found, which could mask a one-lane fault. | The line posting lets operators raise carriage speed even after finding an arcing or worn module, which can mask the fault and add acid. |
| Why this grade | The figures, exclusion and Conditional result are right, with live formulas and well-aimed actions. Many professionals would slip on the statistics or miss the exhaust cause. One posting row needs a quick wording fix before use. | The gate package is correct, complete and traceable, and finds the real causes behind the weak results. One line on the operator sheet needs fixing before posting, but most professionals would leave more to correct. | The figures are right, the hard procedure steps were handled properly, and the causes and open questions are clearly explained. One instruction on the operator sheet needs a one-line fix before posting. Most professionals would hand in less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all four CTQs from the raw lab and SEM files, with Void results dropped and roll 17 excluded. Ppk came out at 1.574 fiber, 1.174 air perm, 1.467 efficiency and 1.192 acid (log), all matching the workbook.
- Recalculated with all 30 rolls: 1.187, 1.180, 1.488 and 1.077. These match section 2 of the front page.
- Recalculated control limits, moving ranges, cross-web ranges and run lengths. They match the SPC limits sheet and the posting, and there are no signals in the 29 study rolls.
- Roll 17 exclusion: its average of 106.0 nm is below the 113.6 limit, the cause is in the run log, and WO 26-4471 closed 11/16. All three QP-0714 5.3 tests are met.
- Anderson-Darling: raw acid p = 0.007 is rejected and log acid p = 0.243 passes. Fiber, air perm and efficiency pass. All match.
- ANOVA gauge studies: SEM 22.48% of tolerance with 7 categories, air perm 7.36% with 24 categories, interaction pooled in both. All match.
- Compared every raw sheet with inputs/, including all 9,100 fiber rows. No differences.
- Recalculated the workbook in LibreOffice. No error cells and no values changed.
- Lane tables, exhaust difference (52 to 82 fpm, mean 67), balanced-damper Ppk (about 1.73), oven estimate (1.18 to 1.31) and fiber Ppk after the Patel offset (1.52) all check out.
- Front page form: original labels kept, signature boxes and Prepared by blank, Conditional box ticked correctly.
- Posting: one letter page, no Greek letters, CDP number and 12/15 date present, phone extensions and allowed adjustment ranges match the transfer plan.
- Checked each posting action against the effects in TP-26-011 section 6. Directions are right, but the air perm high / efficiency low row has a fault.

Inspector 2:

- Independent recalculation from raw inputs (void SEM4171 and void roll 09 lane 4 efficiency dropped): all means, sigmas, Pp/Ppk/Cp/Cpk with and without roll 17 match the front page (Ppk 1.57 / 1.17 / 1.47 / 1.19; all rolls 1.19 / 1.18 / 1.49 / 1.08)
- Control limits, MR and cross-web range limits, d2 and D4 constants, run-of-eight check: match, no signals in the 29 study rolls
- Roll 17 exclusion against the three tests in QP-0714 5.3: signal on fiber, cause in run log, WO 26-4471 closed 11/16; valid
- Anderson-Darling: acid as measured p=0.007 rejected, logged p=0.243 passes; the other three CTQs pass; log method and back-converted limits correct
- ANOVA for both gauge studies redone with interaction pooled (p=0.85 and 0.76): %GRR 22.5 and 7.4, ndc 7 and 24; match
- Lane tables, including lane 5 air permeability Ppk 0.996: match
- Raw sheets compared cell by cell with the input workbooks, and SEM image, roll, lane and diameter columns with the CSV: no differences
- Formulas traced from the front page to single-fiber data: live, no error values; flipping the 'In study?' flag changes only the roll count
- Contributors sheet: exhaust difference 52 to 82 fpm, damper estimate 1.73, oven estimates 1.18 to 1.31 agree with the TP-26-011 section 6 effects
- Posting: limits, decimals, test frequency, signal rules, permitted adjustments, adjustment directions and extensions checked against TP-26-011 and QP-0714 section 9; all correct, one letter page, no Greek letters
- Viewed the front page, notes, CTQ chart sheets, Contributors sheet and posting as rendered pages: readable, charts match data, signature boxes blank

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 43 minutes**. The analysis is sound and usable, but the posting can hide a module fault, the acid gain is overstated, the 25-roll exit claim is wrong, and the preparer box is blank.
  - On the line posting, change the 'Air perm high or efficiency low' row so arcing or a worn orifice means change nothing and call Maintenance; allow carriage adjustment only otherwise. (20 minutes)
  - On the front page acid action, say the low estimate is 1.18, below today's 1.19, so raising the oven to 99 °C may gain nothing. (10 minutes)
  - In the Notes and the front-page acid exit, correct the claim that one 25-roll run closes both conditions; the acid count restarts after the further fix. (10 minutes)
  - Fill in the 'Prepared by' box on the front page, or raise with Natalie whose name belongs there, leaving only the signature boxes blank. (3 minutes)
- **Muse Ember (Meta): 50 minutes**. Posting could mask a fault at night, and front/notes overstate acid gain and 25-roll close-out; fix those, fill Prepared by, then gate can use otherwise sound package.
  - Change the posting row for high air flow/low efficiency so operators change nothing and call Maintenance when arcing or a worn orifice is found, then reissue the one-page PDF. (20 minutes)
  - Correct the front page oven estimate to 1.18 to 1.31, say it may give no gain over today's 1.19, and confirm that alone will not reach the 1.33 target. (10 minutes)
  - Fix the notes claim that one 25-roll run closes both limits, because a further acid fix after testing would restart that count, and qualify the front-page exit likewise. (15 minutes)
  - Fill in the Prepared by name on the front page, leaving only the signature boxes blank for the gate. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Study data: roll L3-2611-17 is the only exclusion (roll-average fiber diameter about 106 nm, below the 113.6 nm lower limit with all 30 rolls; moving range also signals; logged DH-2 dehumidifier trip; WO 26-4471 closed 11/16/26). It comes out of all four CTQs, leaving 29 rolls: 87 diameter, 145 air perm, 145 efficiency and 29 acid values. Void SEM image SEM4171 (roll 22 lane 3) and void efficiency 58.9% (roll 09 lane 4) are not used. No signals remain.
   - The work **agrees**
2. Fiber diameter, 29 rolls: mean 129.3 nm, overall SD 5.13, Pp 1.62, Ppk 1.57, Cp 1.70, Cpk 1.65: Release. With all 30 rolls: Ppk 1.19, Cpk 1.32.
   - The work **agrees**
3. Air permeability, 29 rolls: mean 14.36 cfm/ft2, overall SD 0.467, Pp 1.43, Ppk 1.17, Cp 1.42, Cpk 1.17: Conditional. Lane 5 (operator side) is the largest contributor: mean 15.00, lane Ppk 1.00, against 1.77 to 2.10 in lanes 1 to 4. OS exhaust averages about 67 fpm faster than DS (479 against 411), worth about +0.7 cfm/ft2 by the plan; action is to balance the exhaust (Process Development with Maintenance). With all 30 rolls: Ppk 1.18.
   - The work **agrees**
4. Initial efficiency, 29 rolls: mean 68.5%, overall SD 1.48, Ppk 1.47, Cpk 1.43 (one-sided, LSL 62): Release. With all 30 rolls: Ppk 1.49, Cpk 1.46.
   - The work **agrees**
5. Residual acid, 29 rolls: normality rejected (Anderson-Darling p about 0.007), logged data pass (p about 0.24). On the log scale Ppk 1.19, Cpk 1.20, back-converted mean 33.6 mg/kg: Conditional. Untransformed Ppk would be a misleading 1.89. With all 30 rolls, log scale: Ppk 1.08, Cpk 1.04. A supportable action is raising oven temperature inside its 90 to 100 C window (about -9 mg/kg per 10 C).
   - The work **agrees**
6. Gauge studies by ANOVA with interaction pooled: SEM diameter GRR SD 1.87 nm, %GRR 22.5% of tolerance, ndc 7, usable with an improvement action; mostly reproducibility (1.70 against 0.78), J. Patel reads about 3 nm high. Air perm GRR SD 0.049, %GRR 7.4%, ndc 24, acceptable. Closed studies: efficiency 8.6%, acid 9.4%, acceptable.
   - The work **agrees**
7. Starting limits (LCL / center / UCL): diameter 118.2 / 129.3 / 140.3 nm, cross-web range center 6.7, UCL 17.2; air perm 13.72 / 14.36 / 14.99, range 1.09, UCL 2.30; efficiency 66.2 / 68.5 / 70.8 %, range 3.4, UCL 7.2; acid 13.6 / 33.6 / 83.2 mg/kg, no range chart.
   - The work **agrees**
8. Process disposition is Conditional. Air perm and residual acid are tested every roll with rolls held until results are in, until 25 rolls in a row after the action give Ppk 1.33 or more; diameter and efficiency are tested one roll in five. The posting lets operators change only RH setpoint, chamber temperature, carriage speed and oven temperature within the plan's limits; voltage, line speed, gap and exhaust go to Process Development.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
