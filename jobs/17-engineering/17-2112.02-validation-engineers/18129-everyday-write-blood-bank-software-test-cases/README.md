# Write blood bank software test cases

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › everyday assignment for O\*NET task 18129

> **O\*NET task:** Develop validation master plans, process flow diagrams, test cases, or standard operating procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full set of ready-to-run test cases, with run list and traceability matrix, for a hospital blood bank's unit modification and labelling software. |
|:---|:---|
| Employer (invented) | Constitution Blood Services, Washington, DC |
| To hand over | Word test set with run list, test cases and traceability matrix |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **40 minutes**, so 98.3% of a person's time is saved (three judges: 38 minutes, 40 minutes, 43 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Wagner <mwagner@tenleycirclemc.org>  
> **To:** Kenneth Li <kenneth.li@constitutionblood.org>  
> **Cc:** Diana Lewis; Jean Lawson; Wayne Rice  
> **Date:** Fri, Dec 11, 2026, 11:52 AM  
> **Subject:** Modify & Label test cases, need them by the 18th
>
> Kenneth,
>
> Quick one between meetings, sorry. We're ready for you to write the test cases for the CrossBench Modify & Label module. Diana finished the config last Friday and Carmen has signed it, so nothing on our side should move now.
>
> What I need is the full test set, TS-BB-022, as one Word document: cover page with approvals, run list, all the test cases on our F-QA-118 form, and the traceability matrix at the back. Validation plan section 4 has the details. Jean needs it by end of day Friday the 18th so she, Carmen and I can sign before the holiday.
>
> Kimberly and Austin are running it January 5 to 8, mornings only. Neither of them has used this module. They need to be able to sit down with the printout and go, with the unit numbers, times and expected expirations already in there. I can't have them doing date math at the bench or calling you about which unit to scan.
>
> Wayne loads the test units once, the night of the 4th, and that's all we get for the week. Please don't use up a unit that another test needs.
>
> The billing and inventory feed tests are Michelle's, she has those. Just point to them in the matrix.
>
> Attached:
> - URS-BB-022 Rev 2, requirements
> - CFG-BB-022 v3, config workbook (rules, roles, labels, test units and patients)
> - VP-BB-022, validation plan
> - HS-G-114, Wayne's screen guide with the message list
> - F-QA-118, blank form
> - TC-RC-07 from the Receiving set. Jean liked how that one read, so same style please.
>
> Running to the next one. Thanks,
>
> Melissa
>
> Melissa Wagner, MLS(ASCP)SBB  
> Manager, Transfusion Service  
> Tenley Circle Medical Center, Washington, DC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CFG-BB-022\_ModifyLabel\_Config\_v3.xlsx](inputs/CFG-BB-022_ModifyLabel_Config_v3.xlsx) · Excel workbook, 18 KB
- [F-QA-118\_Rev4\_TestCaseForm.docx](inputs/F-QA-118_Rev4_TestCaseForm.docx) · Word document, 38 KB
- [HS-G-114\_ModifyLabel\_ScreenGuide.pdf](inputs/HS-G-114_ModifyLabel_ScreenGuide.pdf) · PDF, 11 KB
- [TC-RC-07\_Receiving\_example.docx](inputs/TC-RC-07_Receiving_example.docx) · Word document, 39 KB
- [URS-BB-022\_Rev2\_ModifyLabel.pdf](inputs/URS-BB-022_Rev2_ModifyLabel.pdf) · PDF, 9 KB
- [VP-BB-022\_Rev1\_ValidationPlan.pdf](inputs/VP-BB-022_Rev1_ValidationPlan.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TS-BB-022\_Rev1\_ModifyLabel\_TestCases.docx](output/TS-BB-022_Rev1_ModifyLabel_TestCases.docx) · Word document, 186 KB

TS-BB-022\_Rev1\_ModifyLabel\_TestCases.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TS-BB-022_Rev1_ModifyLabel_TestCases.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TS-BB-022_Rev1_ModifyLabel_TestCases.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Melissa,
>
> TS-BB-022 is ready for you, Carmen and Jean to sign. It's one Word document, about 93 pages printed: cover page, run list, 38 test cases on F-QA-118, and the traceability matrix. I rechecked every expected expiration against the config workbook. Nothing has been tried on the VAL screens.
>
> - **Time:** The first run is about 22 tester-hours against the 24 allowed. That assumes 2 minutes a step, the same pace as TC-RC-07. It fills Tuesday to Thursday and leaves Friday for repeats.
> - **Testers:** Kimberly runs TC-ML-01 to 18 on VALTECH1. Austin runs TC-ML-19 to 38 on VALTECH2. I chose that split.
> - **Diana:** She is needed for the Lead account Wednesday from about 08:20 to 10:00, and Thursday from about 08:10 to 09:50.
> - **Units:** No unit is used up that another test needs. I added a table of reserve units for repeats, with their new expirations worked out.
>
> **Wayne, please confirm before the 23rd.** If any of these is wrong, a good system will show a Fail:
> 1. Does M121 print the group as "(A)"? (TC-ML-29 step 5)
> 2. How is an override confirmed, what happens if the physician name is left blank, and does M300 then show straight away? (TC-ML-13 steps 11 and 13)
> 3. Do the binder sheets include the expiration bar code? (TC-ML-16 step 15)
>
> **Melissa, Jean and Carmen, please decide or note:**
> 1. **Pools can't be repeated.** A pool needs 5 A Pos cryo and only 4 are left after the two planned pools. If a completed pool fails, we need another load.
> 2. **Platelets and the Irradiated block (ISS-03, high risk) are not tested.** I don't have the ABO rule for issuing platelets. If you send it, I can add a case using a spare unit. The matrix states the gap.
> 3. **Reprinting a quarantined or issued unit is not covered by the URS.** As LAB-03 is written, a reprint and verify could return a quarantined unit to Available. I wrote no test for it. Should it be blocked?
>
> **Michelle:** do TC-IF-01 and TC-IF-02 use units from this load? Only two platelets are free of both the run list and the reserves: W2068 26 510790 B and W2068 27 103538 *. Please also keep the test clock off 07 JAN 2027, because TC-ML-38 counts every modification made on that date.
>
> The file is output/TS-BB-022_Rev1_ModifyLabel_TestCases.docx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 4 | 2 |
| Without it | 61 minutes | 5 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **59 minutes**. The set is complete, with units, times and expirations worked out for the testers. But one high-risk safety block is untested for platelets, one step cannot be done as written, and the repeat notes could spoil other tests.
  - Settle with the hospital how platelets are matched at issue, then add a test that non-irradiated platelets are blocked, or get the approvers' open agreement to leave it out. (35 minutes)
  - Correct the last step of the Unit History test (TC-ML-34), which tells the tester to press a Cancel button that screen does not have. (4 minutes)
  - Correct the spare-unit notes: warn which spares later tests still need, name the group O cryo exception, print replacement pool volumes, and state how repeats change later tests. (20 minutes)
- **61 minutes** (counts). The 38 tests are complete, with units, times and expirations worked out as asked. But one patient-safety block is untested for platelets, one step cannot be followed, and the spare-unit instructions could spoil a later test.
  - Settle the blood group rule for platelets with the hospital, then add a short test that non-irradiated platelets are blocked, or get the approvers' open agreement to leave it out. (35 minutes)
  - Correct the last step of the Unit History test (TC-ML-34), which tells the tester to press a Cancel button that screen does not have. (4 minutes)
  - Correct the spare cryo note: say the spares cannot replace the group O unit, and print the new pool volumes so testers need not phone the author. (10 minutes)
  - Add warnings to the spare unit table: two spares are needed by later tests first, and repeating the undo test changes the unit and line count in the log report test. (12 minutes)
- **63 minutes**. The tests are complete, and the dates and units I checked are right. But one safety block is untested for platelets, one step names a missing button, and the repeat instructions could spoil units that cannot be reloaded.
  - Add a test that non-irradiated platelets are blocked for a patient needing irradiated blood, after confirming the platelet matching rule, or get the approvers' explicit agreement to leave it out. (35 minutes)
  - Correct the repeat-unit page: warn about spares still needed by later tests, name the later tests a swap affects, and fix the cryo replacement note, including new pool volumes. (25 minutes)
  - Remove the instruction to press Cancel in the last step of the Unit History test (TC-ML-34), because that screen has no such button and testers would have to stop. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The rule blocking non-irradiated blood for patients who need irradiated units covers platelets too, but only red cells are tested for the block. This high-risk gap is mentioned only inside one traceability table cell, not raised openly with the approvers. *(missing)*
2. The last step of the Unit History test (TC-ML-34, step 19) tells the tester to press Cancel, but that screen has only View and Print. A tester following the rules would have to stop and open a deviation on a high-risk requirement. *(does not work)*
3. The repeat instructions do not say that rerunning the undo test (TC-ML-08) on its spare unit changes the later log report test (TC-ML-38), which expects exactly 10 lines. Later tests TC-ML-18 and TC-ML-34 are also not linked to their swapped units. *(missing)*
4. The note on replacing a lost cryo unit offers only group A spares and excludes just one unit. It should also exclude the group O unit 310773 U, because a group A spare would make the blood group mismatch test fail falsely. *(reasoning or advice)*
5. Two spare units, 494739 K and 497122 1, are also the planned units for later tests TC-ML-14 and TC-ML-37, with no warning. Using a spare before those tests run would spoil them. *(reasoning or advice)*

Slips that would do no harm:

1. If a cryo unit is replaced, testers must phone the author for the new pool volume. The spare volumes (16, 14 and 17 mL) are known, so the new totals could have been printed. *(missing)*

The verdict: A thorough, well-organised test set: the expiration dates, limits and messages are right and it fits the time allowed. Before approval it needs a platelet test for the irradiation block, one impossible step corrected, and safer instructions for repeating tests with spare units.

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
| What it does best | All 38 tests name the exact unit, clock time, screen message and worked-out expiration, so new testers can run them straight from the printout. | Every test names the exact unit, clock time, screen message and worked-out expiration, so first-time testers can follow the printout without calculating anything. | Every step names the unit, clock time and worked-out expiration or exact message, so first-time testers can run it from the printout. |
| What holds it back | The block on non-irradiated platelets is never tested, and approvers would learn this only from a note inside one traceability table cell. | The irradiated-blood block is never tested on platelets, and that high-risk gap is disclosed only inside one traceability table cell. | The untested platelet block for irradiated-only patients is buried in a matrix cell, and the spare-unit notes miss several knock-on effects. |
| Why this grade | It delivers the complete, signable test set with the dates worked out and units carefully shared. The faults sit mostly in the optional repeat table, plus one wrong button and one half-hidden gap, all quick to fix before signing. | The planned run is complete, correctly calculated and fits the mornings without wasting units. One wrong button, an under-flagged platelet gap and loose repeat instructions need fixing, but most professionals would leave more errors. | All 38 test cases are complete, the sampled dates are right, limits are tested on both sides and it fits the available hours. The flaws affect one step, repeat runs and one under-flagged gap, all quickly corrected at review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The set is complete, its dates and units are sound, and testers can follow it. A few instructions could make a good system appear to fail, so they need a short correction before signing.
  - Get the host's answers on the three open screen questions, such as how an override is confirmed, and correct the affected steps if needed. (15 minutes)
  - Remove the instruction to press Cancel in the last step of test 34, because that screen has no Cancel button. (3 minutes)
  - Correct the spare-unit table: earlier thaw date for the plasma repeat, a warning that repeats change test 38's count, and two spares held until their own tests finish. (20 minutes)
- **40 minutes** (counts). The set is complete, its dates are worked out, and first-time testers can follow it. A few small instructions, mostly for repeats, could make a good system fail or hide a fault, so fix them before signing.
  - Get Wayne's answers on the message wording, the override confirmation and the expiration bar codes, and correct those steps if any assumption is wrong. (15 minutes)
  - In test 34's last step, remove the instruction to press Cancel, because that screen has no such button and a tester could stop there. (3 minutes)
  - Give the spare plasma unit for repeating test 21 an earlier thaw time and new expected dates, so the repeat can catch a wrong calculation. (10 minutes)
  - Warn that repeating the undo test or a cryo thaw adds lines to the 7 January log, and say what test 38 should then show. (8 minutes)
  - Mark the two spare units also planned for tests 14 and 37 as usable only after those tests have been run. (4 minutes)
- **43 minutes**. The tests are complete, the dates I checked are right, and first-time users can follow them. A few small errors, mostly in the repeat instructions, could stop testers or mislead them, so they should be fixed before signing.
  - Get Wayne's answers on the three screen and bar code questions in the message, and correct the affected steps if any assumption is wrong. (15 minutes)
  - In the spare-unit table, say how repeating the undo test or a cryo thaw changes the log test's expected lines, and which spares must wait for their planned tests. (15 minutes)
  - Give the spare plasma unit for repeating TC-ML-21 an earlier thaw date and new expirations, so the repeat can catch a system counting from the wrong day. (10 minutes)
  - Remove the instruction to press Cancel in the last step of TC-ML-34, because that screen has no Cancel button and testers could stop there. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the undo test (TC-ML-08) or a cryo thaw is repeated with the listed spare, extra entries land on 07 January. The log test (TC-ML-38) still expects exactly 10 lines and the original unit, so a correct system would fail. No warning is given. *(reasoning or advice)*
2. The spare plasma unit for repeating TC-ML-21 expires on the same minute as the 5-day rule gives. A system wrongly counting from the conversion date would still pass. The repeat needs an earlier thaw date. *(reasoning or advice)*
3. The last step of TC-ML-34 tells testers to press Cancel on the Unit History screen, which has only View and Print. First-time users told to stop when a step fails could be halted on a high-risk test. *(does not work)*
4. The validation plan forbids giving a unit to a second test case once the first has changed it. Several units are reused this way, such as 481578 S and 398586 M, and the message does not tell the approvers. *(reasoning or advice)*

Slips that would do no harm:

1. Two spare units, 494739 K and 497122 1, are also the planned units for later tests TC-ML-14 and TC-ML-37. The table should say to use them only after those tests; only the Friday repeat slot lowers the risk. *(missing)*
2. Some steps join two actions, such as choosing Thaw and selecting the thawer, under one pass/fail box. The validation plan asks for one action per step, and other cases split the same actions. *(layout or craft)*

The verdict: A thorough, ready-to-print test set: planned units, times and expected expirations are right and every requirement is traced. The weak part is the repeat-unit table, which can cause false failures or prove nothing. One step names a missing button, and unit reuse breaks the plan.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every case gives exact units, clock times, messages and worked-out expirations, and tests both sides of the limits, so new testers can run it from the printout. | Every step gives the exact unit, clock time, message and worked-out expiration, so first-time testers can run 38 cases without calculating anything. | Thirty-eight ready-to-run cases give exact units, clock times, expirations and messages, with limits tested on both sides and every requirement traced to steps. |
| What holds it back | The repeat plan has traps: repeating the undo or cryo case would make the log test fail wrongly, and one Cancel step names a missing button. | Repeat runs are less safe than the first run: some spare units upset the log test, and one no longer proves the five-day rule. | Reusing changed units breaks a validation plan rule without telling approvers, and some repeat-run instructions would produce false failures or weak tests. |
| Why this grade | All 38 tests are complete, traceable, fit the time allowed and are ready to run. The confirmed errors mostly affect repeats or one closing step, and are quick to fix. Most professionals would leave more gaps. | The full set is ready to print and run, with the limits tested, dates worked out and open questions raised honestly. The faults sit mostly in repeat runs and one stray button press, all quick to correct before signing. | First-time testers could run nearly all of it straight from the printout, and it flags real gaps honestly. The faults sit mostly in repeat runs and one wrong button, all quick fixes before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every New expiration in the 38 cases from the CFG-BB-022 rules and caps: all are right, including the pool volumes of 77 mL and 78 mL.
- Compared every unit's DIN, check character, component, ABO/Rh, volume, expiration and start status with the VAL Units sheet by script: no differences outside units changed by an earlier case.
- Compared every step's Req. tag with the traceability matrix, and with each case's Requirements covered, risk class, Used in steps and Evidence tables: all agree.
- Added up the run-list minutes by day and tester: 665 + 660 = 1325 min, and no morning exceeds 240 min. The VALLEAD time slots do not overlap.
- Checked message texts, menu names and screen behaviour against HS-G-114: one step uses a button the Unit History screen does not have.
- Worked through the reserve-unit table: the dates are arithmetically right, but the FFP reserve for TC-ML-19/21 cannot prove what TC-ML-21 is meant to prove.
- Checked that every Active rule is run, that each capped rule is run on both sides of its cap, and that Inactive rules are only shown as not offered: complete for the first run.
- Rendered the document: 93 pages, as the message says. The pages I viewed (cover, run lists, notes, reserve table, sample cases, matrix) had no cut-off or overlapping content.

Inspector 2:

- Compared every unit's check character, component, ABO/Rh, volume, expiration and status in the test data, steps and reserve table with the CFG-BB-022 VAL Units sheet: no differences.
- Worked out every expected expiration again (28 days, 24 h, 5 days, 6 h, 4 h, and the caps): all correct, including the reserve table dates.
- Added up the pool volumes: 77 mL for TC-ML-29 and 78 mL for TC-ML-32, both correct.
- Checked traceability by script: matrix step references match the Req. column in every case, and the case headers match their steps.
- Checked evidence lists by script: every 'Screen print', 'Attach label' and 'Print' step is listed.
- Compared message texts, label text, roles and reason codes with HS-G-114 and CFG-BB-022: they match.
- Added up run times: 665 + 660 = 1325 min, and each day is under 240 min. VALLEAD sessions do not overlap.
- Converted the document to PDF: 93 pages as stated, with no layout faults seen.
- Counted the TC-ML-38 log lines in the first run: 10 entries dated 07 JAN 2027, correct if nothing is repeated on that date.
- Traced each reserve unit through the case it stands in for and the later cases: problems found with TC-ML-08, TC-ML-19/21 and single cryo repeats.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: URS-BB-022 has 25 requirements. 23 are covered by TC-ML cases; INT-01 and INT-02 are listed in the matrix as covered by TC-IF-01 and TC-IF-02 (VP section 1). All 10 Active rules are run; DIV-RBC, WSH-PLT and VOL-PLT are only shown as not offered. Each of the 9 capped rules is run once with the calculated date governing and once with the cap governing (VP section 3).
   - The work **agrees**
2. Irradiated red cells, Event Time on 05 Jan 2027: day 28 is 02 Feb 2027 23:59. Source expiring 03 Feb (W2068 26 501025 R) gives 02 Feb; source expiring 02 Feb (500765 8) gives 02 Feb; source expiring 01 Feb (499505 D) is capped at 01 Feb. Irradiated platelets keep their source expiration.
   - The work **agrees**
3. Washed red cells: 24 hours to the minute, capped. Event 05 Jan 2027 14:30 gives 06 Jan 2027 14:30; a unit expiring 05 Jan 2027 (for example W2068 26 468540 8, or irradiated unit 475566 4) is capped at 05 Jan 2027 23:59.
   - The work **agrees**
4. Plasma: thaw complete 05 Jan 2027 09:15 gives 06 Jan 2027 09:15. Conversion gives 10 Jan 2027 23:59 counted from the thaw date, even if converted on 06 Jan. Capped at the frozen unit's date: FFP 109564 R at 08 Jan, PF24 110372 7 at 09 Jan. Thaw cap needs FFP 106058 0 or PF24 105743 B, both 05 Jan 23:59.
   - The work **agrees**
5. Cryo: thaw +6 h, then pool +4 h capped at the earliest member. Thawed 09:00 and pooled 10:00 gives 14:00. With one member thawed 08:40 (expires 14:40) and pooling at 11:00, the pool is capped at 14:40. Thaw cap needs unit 106291 J (expires 05 Jan): thawed 19:00 it expires 23:59, not 01:00. Pool volume is the sum of the 5 member volumes. 4 units gives M120, a sixth M122, an O unit in an A pool M121.
   - The work **agrees**
6. Event Time limits (MOD-06): exactly 60 minutes back is accepted; 61 minutes back and 1 minute ahead are refused with M105.
   - The work **agrees**
7. Issue limits (ISS-01): allowed at the expiration minute (23:59, or 14:30 for an hour-based unit) and blocked from the next minute with M301, with no override for Lead. The irradiated requirement is tested with patient ZZTEST, BRAVO: M303 blocks, MLS override gives M401, Lead overrides with MD-APPR and a physician name.
   - The work **agrees**
8. Unit use: the 57 loaded units are enough without using any twice. Red cell units expiring 05 Jan, the single cryo unit expiring 05 Jan and the two supplier-irradiated units needed for wash tests must be reserved. First-run time must total 24 tester-hours or less (VP section 6).
   - The work **differs, and the work is wrong**: Time and scarce units are handled, but several units go to a second case after being changed, against plan section 4.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
