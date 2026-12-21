# Revise the meter read validation test procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3477

> **O\*NET task:** Develop, document, and revise system design procedures, test procedures, and quality standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a gas utility's test procedure for meter read checks to match new software rules, and build the matching test data file. |
|:---|:---|
| Employer (invented) | Tiber Creek Gas Light Company, Washington, DC |
| To hand over | Revised test procedure (Word) and test read file (CSV) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **55 minutes**, so 93.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 55 minutes, 62 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Hall, Manager, Application Quality  
> **Date:** Friday, December 11, 2026, 2:47 PM  
> **Subject:** FW: 27.1 test readiness, MRV still at Rev C
>
> This one is yours. Revise TP-MRV-03 to Rev D for Release 27.1 and build the read file that goes with it.
>
> - Cover all five CRs in FS-214 v2.0 and keep the regression on everything that isn't changing. QS-07 applies.
> - It runs in QA2 now. Jerry has restored the meter test bed, so the Rev C reads and expected results are no good any more. Work new ones from his workbook.
> - Pick up Joshua's comments from the June run. They're in his log.
> - Linda Rodriguez is running it with Justin. She has never run MRV, and I'd like her to get through it without phoning anyone.
>
> Send me two files by noon Wednesday, December 16:
>
> 1. TP-MRV-03 Rev D, complete, as a Word document. Leave the signatures blank.
> 2. TP-MRV-03D_reads.csv, ready to drop in the folder.
>
> Delia
>
> ---
>
> **From:** Hector Crabtree, Release Manager <hcrabtree@tibercreekgas.com>  
> **To:** Delia Hall <dhall@tibercreekgas.com>  
> **Cc:** Carl Diaz; Svetlana Murray; Jerry Knight  
> **Date:** Friday, December 11, 2026, 1:58 PM  
> **Subject:** 27.1 test readiness, MRV still at Rev C
>
> Delia,
>
> Every 27.1 procedure is in except meter read validation. The library still has Rev C, written for 26.2. Svetlana signed Carl's spec on the 4th, so nothing is holding it up.
>
> MRV testing starts Tuesday, January 5. Install is January 16. I need Rev D to sign before people leave for the holidays.
>
> Hector
>
> **Attachments:** FS-214 v2.0, QS-07 Rev 4, TP-MRV-03 Rev C and its read file, June execution log, QA2 meter test bed

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-214\_Meter\_Read\_Validation\_v2.0.pdf](inputs/FS-214_Meter_Read_Validation_v2.0.pdf) · PDF, 145 KB
- [QA2\_meter\_test\_bed\_2026-11-20.xlsx](inputs/QA2_meter_test_bed_2026-11-20.xlsx) · Excel workbook, 14 KB
- [QS-07\_Test\_Procedure\_Standard\_Rev4.pdf](inputs/QS-07_Test_Procedure_Standard_Rev4.pdf) · PDF, 50 KB
- [TP-MRV-03C\_execution\_log\_June\_2026.xlsx](inputs/TP-MRV-03C_execution_log_June_2026.xlsx) · Excel workbook, 8 KB
- [TP-MRV-03C\_reads.csv](inputs/TP-MRV-03C_reads.csv) · CSV table, 1 KB
- [TP-MRV-03\_Rev\_C.docx](inputs/TP-MRV-03_Rev_C.docx) · Word document, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-MRV-03\_Rev\_D.docx](output/TP-MRV-03_Rev_D.docx) · Word document, 59 KB
- [TP-MRV-03D\_reads.csv](output/TP-MRV-03D_reads.csv) · CSV table, 2 KB

TP-MRV-03\_Rev\_D.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-MRV-03_Rev_D.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TP-MRV-03_Rev_D.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia,
>
> TP-MRV-03 Rev D and its read file are ready for you to review. Rev D covers all 18 requirements in FS-214 v2.0, including the five CRs, and all eight of Joshua's comments are in.
>
> The file has 55 records and covers every case in one run. The expected totals are 26 accepted, 2 estimated, 15 held and 12 rejected. I worked the expected results from FS-214 and Jerry's workbook and recalculated them separately, but nothing has been run in QA2.
>
> **Before January 5**
> - **Book QA2 for Linda.** The restore resets every meter on the test bed, including the four reserved for TP-BIL-02. It also clears the worklist and empties the input folder. Whoever is running billing needs to be clear of it each time Linda restores.
> - **Confirm the install and her access.** Build 3 and Linda's QA-MTR role are both due by January 4, the day before she starts. The entry criteria and early steps check for both. Jerry's extension is in the procedure only for a failed restore or an incomplete install.
>
> **Changes to know when you sign**
> - **TC-15 is retired.** It tested the 90% rollover rule, which CR-1204 removes. TC-36 to TC-40 now cover rollover.
> - **Three cases have a new expected code.** TC-12 is now H30, correcting the Rev C misprint. TC-17 is now A00 (CR-1210), and TC-18 is now H50 (CR-1199).
> - **TC-21 to TC-59 are new.** They cover the changed limits and the rules Rev C missed or only partly tested.
> - **The duplicate pair, TC-08 and TC-09, now has read dates a day apart.** With the same date, FS-214's processing order could give R03 instead of R02 on the second record.
> - **The case table follows the report's order, not case number order.** Linda can go straight down both together. Appendix A lists the cases by number.
>
> **One gap:** no test bed meter can show a rollover being accepted under the new 20 CCF cap. Section 2 says so. Closing it would need Jerry to add a low-usage meter close to rolling over.
>
> **For you to fill in:** I left the signatures and the "By" box for Rev D blank. I dated the revision December 11, so change that if you issue it on another day.
>
> Files are in output/:
> - TP-MRV-03_Rev_D.docx
> - TP-MRV-03D_reads.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 0 |
| Without it | 11 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 55 test records against the specification and every expected result matched. The steps are clear for a first-time tester. The blank author name and unexplained build number would not stop signing or testing.
- **11 minutes** (counts). The test data and all 55 expected report lines match the specification when recalculated, and the steps are clear. Only two small gaps remain: where to find the build number, and the missing author name.
  - Find out from the test environment team where the installed build number is shown, or who supplies it, and add that to the steps so the new tester need not phone. (10 minutes)
  - Fill in the author's name for Revision D in the revision history before the document goes out for signature. (1 minute)
- **11 minutes**. I recalculated all 55 test reads, and every expected result, account update and total was right. All five changes and the June comments are covered. Only a missing build-number source and a blank author name need filling in.
  - Find out where the tester can see the installed build number, or who will supply it, and add that to the entry checks and run record. (10 minutes)
  - Enter the author's name for Revision D in the revision history before it goes for signature. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. The tester must confirm that build 3 or later of the release is installed, and record the build, but no step says where to see it or who supplies it. A first-time tester would have to phone someone to find out. *(missing)*

Slips that would do no harm:

1. The revision history leaves the author of Revision D blank, with no note that it still needs filling in. Every earlier revision names its author, and only the approval signatures were meant to be blank. *(missing)*

The verdict: The test procedure and its read file are accurate and complete: all 55 expected results recalculate correctly and every rule is covered. The one practical gap is that the tester is never told how to confirm which software build is installed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every expected result for all 55 read records is correct, and each new or changed limit is tested below, at and above. | All 55 test reads give exactly the codes, usage, limits and account values the procedure predicts, with every changed limit tested below, at and above. | All 55 test records and their expected codes, usage and limits recompute correctly from the test bed, with every changed limit tested below, at and above. |
| What holds it back | It asks the tester to confirm and record the installed build but never says where to find it, so she may have to call someone. | It asks the tester to confirm and record the installed build but never says where to find it, so she may need to phone someone. | It asks the tester to confirm and record the release build but never says where to find it, so she may have to phone someone. |
| Why this grade | I recalculated all 55 expected results and they match. All five changes and all eight tester comments are handled, with clear steps and recovery advice. The missing build-number source and blank author name are quick fixes. | I recalculated every expected result and found no errors. All five changes and all of the earlier tester's comments are handled, and the steps suit a newcomer. The missing build lookup costs one quick question. | The read file and every expected result are right, all five changes and all eight tester comments are handled, and a newcomer can follow the steps. The missing build lookup and blank author name are quick fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated all 55 expected results and they match. The steps are clear for a first-time tester. The thin business-meter rollover check and the missing build-number source are small gaps that a manager would still sign off.
- **Nothing** (the middle answer). I recalculated all 55 expected results and the totals, and they match the specification. The steps are clear for a first-time tester. The thin business-meter rollover check and the unnamed build source are small gaps colleagues would accept.
- **Nothing**. I recalculated all 55 expected results and they match the specification and test data. The steps are clear for a first-time tester. General service limits are tested thoroughly elsewhere, and the manager is already told to confirm the build.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Change the two general service rollover reads to sit at the limit's edge, update the read file, expected results and coverage table, and disclose any edge case no meter can reach. (45 minutes)
  - Have QA Environments confirm the installed build in writing before testing starts, and say so in the entry conditions and beside the box where the tester records it. (10 minutes)
- **55 minutes** (counts)
  - Change the two general service rollover reads to sit at the limit and one unit off it, update every dependent table and total, and disclose the third case still missing. (45 minutes)
  - Have the test environment team confirm the installed build in writing before testing starts, and say so in the entry criteria, step 3 and the run record. (10 minutes)
- **62 minutes**
  - Re-set the two general service rollover reads to land at and just over the limit, update results and totals throughout, and disclose the missing just-below case. (50 minutes)
  - Ask QA Environments where the build number appears, or have them confirm it in writing, then say so in the entry criteria, step 3 and run record. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new rollover limit is tested at its boundary only for residential meters. General service has two mid-range cases that would pass even with the wrong percentage. The coverage table and message do not disclose this; boundary cases were possible and the standard requires them. *(missing)*
2. The tester must confirm build 3 or later is installed and record the build, but nothing says where to find it. The parameter check does not show the build. The procedure should name a source or have QA Environments confirm it. *(missing)*

The verdict: A thorough, clear procedure: all 55 expected results, the account values and the control totals are correct, and the read file matches. It misses boundary tests for general service meter rollovers without saying so, and never tells the tester how to confirm the software build.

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
| What it does best | All 55 expected results match an independent recalculation from the specification and meter workbook, and the steps can be followed by a first-time tester. | All 55 expected results match an independent recalculation from the specification and test bed, and the read file agrees with the procedure line for line. | All 55 expected results recalculate correctly from the spec and test bed, and the tester can follow steps, report and account checks line by line. |
| What holds it back | The new rollover limit is tested at its edge only for residential meters, and the coverage table does not disclose the general service gap. | Rollover for general service meters is never tested at its limit, the gap is not disclosed, and the tester isn't told where to find the build number. | The new rollover limit is tested at its edge only for residential meters, and the coverage table does not say general service lacks those cases. |
| Why this grade | Every expected result checked out, all five changes and all eight tester comments are handled, and a newcomer could run it. The missing general service rollover edge cases and build location are small, easily fixed gaps. | A first-time tester could run this almost unaided: exact expected figures, named screens and jobs, and recovery steps. Every result checked out. The two gaps are narrow and quickly fixed; most professionals would leave more errors. | Every expected result checked out, all five changes and all eight tester comments are handled, and a first-time tester could run it. The general service rollover gap and missing build check are small, quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent simulator of FS-214 v2.0 and ran all 55 file records against Jerry's workbook. Every code, usage, expected, low and high value in 7.2 matches.
- Control totals recalculated as read 55, accepted 26, estimated 2, held 15, rejected 12. They match section 4, TC-59 and the message.
- Post-run account state (read, date, type, estimate count) and WKLS items recalculated for every meter in 7.3. All match, and the 15 worklist items in TC-58 are right.
- Appendix A previous reads, days, degree days, unrounded values and limits recomputed. No differences.
- Read file checked: header QA2/20261118, sequence 0001-0055 with no gaps, trailer 0055, routes match the meters, no TP-BIL-02 meters used, CRLF line endings like Rev C, correct file name.
- Read file compared with the case table for sequence, meter, date, read and trouble code. All agree, and the table is in true meter/sequence order.
- QS-07 3.2 below/at/above triples checked for every new or changed limit (9 rows). Each case really sits one unit below, at or one unit above its limit.
- QS-07 section order, page header, numbering, retirement of TC-15, revision record, traceability of all 18 requirements and lettered conditions all checked. All in order.
- All eight of Joshua's comments traced to a change in the steps or cases. All are present.
- Job names, folders, return codes, screens, parameters and contact checked against the workbook and FS-214 section 6. All correct.
- Stated gap checked: the smallest rollover any active test bed meter can give is 38 CCF from its restored read, so no accepted rollover under the 20 CCF cap fits in one run. The disclosure is fair.
- All 13 pages reviewed as images. Nothing is clipped, overlapping or unreadable, and signatures are blank.

Inspector 2:

- Wrote an independent MRV simulator from FS-214 v2.0 and ran all 55 file records against the QA2 workbook: every code, usage, expected, low and high value in table 7.2 matched
- Control totals recalculated: read 55, accepted 26, estimated 2, held 15, rejected 12, which matches the procedure and the message
- Table 7.3 (52 meters): previous read, date, type, estimate count, worklist code and updated/no change status all matched the simulated end state
- Appendix A: class, status, dials, previous values, days, degree days, base load, heat factor, unrounded and rounded figures and limits all matched the workbook
- Read file: header, QA2 code, business date, sequence, routes, trailer count and manual source on trouble codes are correct; no TP-BIL-02 reserved meter is used
- Table 7.2 order is meter then file sequence, as MRV-15 sorts the report; 4115031 and 4199999 are the only repeated meters, as step 10 says
- Steps checked against Jerry's Environment sheet: restore job, folders, MRVN010, return codes, screens, role and MRVP values are all correct
- All eight of Joshua's comments are addressed
- QS-07 sections, numbering, retirement of TC-15, revision record, traceability for MRV-01 to MRV-18, and blank signatures and results are in order
- At, below and above cases checked for each limit in 9.2: the named cases sit exactly where stated, but the rollover limit is tested at its boundary for Residential only
- All 13 page images viewed: nothing clipped, overlapping or unreadable, and the header is on every page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Expected usage = base load x days + heat factor x degree days (day after previous read date through read date), rounded half up. On scheduled read dates the degree days are 427 over 32 days (route 0412), 435 over 32 days (route 0418) and 423 over 30 days (route 0533). Examples: 4116620 = 111 CCF, 4147589 = 96, 6276066 = 402, 6293619 = 803.
   - The work **agrees**
2. New limits are RES 200%/50% and GS 300%/40% of rounded expected usage, each rounded half up; equal passes. Examples: 4147589 high 192, low 48; 4161645 (expected 71) high 142, low 36; 6276066 high 1206, low 161. QS-07 3.2 needs at, one below and one above for RES high, RES low and GS high. GS low stays at 40%, so one passing and one failing case is the minimum.
   - The work **agrees**
3. Low-usage rule (CR-1195) applies when expected is under 10: cap 20, no low limit. Usage 19 and 20 accept (A00), 21 holds (H20). The threshold itself needs meters with expected 9, 10 and 11: 4170772 or 4189777 = 9; 4180540 or 4170282 = 10 (limits 5 and 20); 4162857 = 11 (limits 6 and 22). Usage of 4 accepts at expected 9 and holds H21 at 10 and 11.
   - The work **agrees**
4. Estimates: an account with 1 in a row gives E00 (4122704, 4142298 or 6271872), with 2 gives H50 (4176331, 4189372), with 3 gives H50 (4129917, 4135223). Rev C TC-18 (2 on file) therefore changes from E00 to H50. MTRI after an estimate shows type E and count up by 1.
   - The work **agrees**
5. Rollover now depends on the high limit, not 90% of dials. Examples: 4159516 (previous 9931, high limit 208): read 0139 gives usage 208, A05; read 0140 gives 209, H10 with usage printed as -9791. Meter 6293619 (previous 8716, 87% of dials, high limit 2409) can now roll over, which the old rule would have held.
   - The work **agrees**
6. Inactive accounts: usage 1 and 2 accept A00, 3 holds H40, read below previous holds H10; expected and limits are blank. Rev C TC-17 (1 CCF, inactive) changes from H40 to A00.
   - The work **agrees**
7. From the June log: TC-12 expected code corrected from H21 to H30; cases added for blank read with no trouble code (R04) and read date equal to previous read date (R03); file sequence shown for each case; control totals checked; MTRI fields named; restore (QA2MRVRS) before every run; room to write actual results; QA2 job, folder and report names in the steps.
   - The work **agrees**
8. Read file: header H,MRV-IN,QA2,20261118; D records numbered from 0001 with no gaps; trailer count equal to the D records; no meter reserved for TP-BIL-02; only the duplicate test repeats a meter unless the procedure restores between runs. Control totals in the procedure equal the file's count by disposition. New cases start at TC-21; Rev A to C revision entries are unchanged; all 18 requirements are in the traceability table.
   - The work **differs, and the work is right**: Unlisted meter 4199999 also repeats, for a rule-order case; it gives R01 either way. Everything else agrees.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
