# Specify the monthly imaging results transfer program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › everyday assignment for O\*NET task 16270

> **O\*NET task:** Develop technical specifications for data management programming and communicate needs to information technology staff.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the program specification a contract programmer will use to build a monthly transfer of eye-image grading results from a reading center to a trial's data managers. |
|:---|:---|
| Employer (invented) | Coral Way Retina Reading Center, LLC, Miami, FL |
| To hand over | Program specification (Word document) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Mendoza  
> **To:** Cheyenne Bell  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Program spec for the Halvorsen monthly transfer
>
> Cheyenne,
>
> Please write the program specification for the Halvorsen (HVO-214-201) monthly results transfer. Andre will build the program from it. He starts Monday, May 18, and the test file is due at Tidemark on May 29.
>
> The program takes final OCT and fundus photo results out of GradeTrack and writes the data file and control file Tidemark asks for. It also has to give you the list of changed records Fatima wants with each production file. It stops there. You will check the files and upload them yourself, as you do for the other studies.
>
> Use our template, CWR-FRM-012. The number is PS-031, version 1.0. Dr. Ward and I will sign it, so leave the approval lines blank.
>
> Andre is working from the spec alone, and his email says what he needs. Please put all the rules and code lists in the document and don't send him to the charter or the DTS for them. In the test section, give him the record counts he should get from Cynthia's May 8 extract with the April 30 cutoff, and enough worked examples to cover each rule.
>
> One rule from me: no partial files. If anything fails, the program writes no transfer file and tells us everything it found, so we can fix it all in one go.
>
> Send me one Word document (.docx) by end of day Thursday, May 14.
>
> In the folder:
> - Tidemark's transfer specification (DTS v1.0)
> - Fatima's answers to your questions, May 7
> - Andre's email, May 11
> - Imaging Charter section 7
> - GradeTrack data dictionary v3.4
> - GradeTrack extract for the study, May 8
> - Blank template CWR-FRM-012
>
> Thanks,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-07\_Berry\_OE\_transfer\_questions.eml](inputs/2026-05-07_Berry_OE_transfer_questions.eml) · email, 3 KB
- [2026-05-11\_Jensen\_what\_I\_need\_in\_the\_spec.eml](inputs/2026-05-11_Jensen_what_I_need_in_the_spec.eml) · email, 2 KB
- [CWR-FRM-012\_Program\_Specification\_template.docx](inputs/CWR-FRM-012_Program_Specification_template.docx) · Word document, 38 KB
- [GradeTrack\_Data\_Dictionary\_v3.4.xlsx](inputs/GradeTrack_Data_Dictionary_v3.4.xlsx) · Excel workbook, 12 KB
- [GradeTrack\_extract\_HVO201\_2026-05-08.xlsx](inputs/GradeTrack_extract_HVO201_2026-05-08.xlsx) · Excel workbook, 40 KB
- [HVO-214-201\_DTS\_OE\_v1.0.pdf](inputs/HVO-214-201_DTS_OE_v1.0.pdf) · PDF, 44 KB
- [HVO-214-201\_Imaging\_Charter\_v2.0\_Section\_7.pdf](inputs/HVO-214-201_Imaging_Charter_v2.0_Section_7.pdf) · PDF, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS-031\_v1.0\_HVO-214-201\_OE\_Transfer\_Program\_Specification.docx](output/PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx) · Word document, 67 KB

PS-031\_v1.0\_HVO-214-201\_OE\_Transfer\_Program\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> PS-031 v1.0 is ready for you and Dr. Ward to review and sign. It's an 18-page Word document on CWR-FRM-012. The approval lines are blank, and I dated it May 14.
>
> **Numbers Andre should get** (May 8 extract, April 30 cutoff): **615 records, 15 subjects, from 152 image sets.**
>
> | Test | Records |
> |---|---|
> | CST, TMV, IRF, SRF, EZINT | 105 each |
> | DRSSLV, DRSSTP | 43 each |
> | OCTALL | 3 |
> | CFPALL | 1 |
>
> I worked the file out twice, in two separate ways, and the results matched exactly. It also passes all of Tidemark's own checks. The test section has 30 worked sets from the extract, 17 made-up cases for what the extract doesn't cover, a change list test and a failure test. The failure test has seven planted faults, and the program must report them all in one run and write no file.
>
> **Please check these when you sign.** The source documents don't cover them, so I decided:
> - **Adjudicator calls a set ungradable when both readers could grade it:** the charter has no rule for this, so the program stops. This one is for Dr. Ward.
> - **Change list:** records are matched by accession number, following resubmissions to the new set, because visit numbers can change from month to month.
> - **First production file:** whoever runs the program has to say it is the first. Otherwise a missing last-month file stops the run.
> - **Two scheduled visits on the same day:** an unscheduled visit that follows takes the higher visit number.
> - **Program name:** I called it `hvo201_oe_transfer.py`.
>
> **Two open items, both needed by May 29.** Neither holds up Andre's start:
> 1. Fatima needs to say how to number unscheduled images taken before a subject's first scheduled visit. The extract has none. Until she answers, the program stops if it finds one.
> 2. Andre needs to set up the GradeTrack login so that Cheyenne and Cynthia can run the program.
>
> The real test file may have fewer than 615 records, because sets reopened or resubmitted since May 8 drop out. Any difference should be explained set by set before upload.
>
> The file is in output/:
> - PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I built the file from its rules using the May 8 data, and the result matched its expected totals and file fingerprints exactly. It answers all the programmer's questions, and its two open items do not delay the build.
- **Nothing** (counts). The programmer can build from this document alone. I rebuilt the output file from its rules, and it matched the stated 615 records and file fingerprints exactly. The approval lines are blank as asked, and the open questions don't hold up the build.
- **Nothing**. The programmer can build from it alone. A test program following its rules on the May 8 data gave exactly the 615 records and file fingerprints it promises. The two open questions do not hold up the build.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The specification gives the programmer every rule, code list and check he needs in one document. Rebuilding the file from the May 8 data gave exactly its 615 records, its totals and its file fingerprints. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every rule is numbered, sourced and tied to worked tests, and its expected counts and file fingerprints match an independent rebuild from the extract. | The rules are complete and exact: a program built only from them gives the stated 615 records and the same file fingerprint. | Every rule is numbered and tied to a worked example, and the expected 615-record file is exactly right, down to its checksum. |
| What holds it back | It is dense at 18 pages, and the many made-up, failure and change-list tests are a lot for a three-day build. | It is dense at 18 pages, with more checks and test cases than a programmer with three days can easily absorb. | At 18 dense pages, with elaborate change-list and failure tests, it is a lot to build and test in three days. |
| Why this grade | The programmer could build from this document alone. I rebuilt the file from the rules and got the same 615 records and identical fingerprints. It also covers awkward cases, failures and monthly changes more fully than most professionals would. | The programmer can build from this document alone. I rebuilt the file from its rules and matched its counts and fingerprint exactly. It covers awkward cases, the no-partial-files rule and the change list, beyond what most professionals deliver. | I rebuilt the file from the raw extract using these rules and matched its record counts, size and checksum exactly. The programmer can work from this document alone, and the no-partial-files rule is fully carried through. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The programmer can build from this document alone. I rebuilt the expected file from the raw data and matched it exactly, all 615 records. The rules follow the source documents, and the few undecided points are clearly flagged for sign-off.
- **Nothing** (counts). The specification holds every rule and code list the programmer needs. Rebuilding the file independently from the extract gave the same 615 records and matching file fingerprints. Its own decisions and open questions are clearly flagged and don't delay the build.
- **Nothing**. I rebuilt the expected file from the extract and it matched the specification exactly, down to its digital fingerprint. All rules and code lists are included, and gaps in the source documents are openly flagged for sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The specification gives the programmer every rule, code list and test he needs. Rebuilding the file independently from the source data gave the same 615 records and matching file fingerprints. No mistakes were found, and the writer's own decisions are openly flagged for sign-off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every rule is numbered, sourced and tied to a test, and the expected file reproduces exactly, down to its checksum. | The test section gives exact expected counts, worked cases for nearly every rule and a file fingerprint that proves the finished program right. | Expected results are exactly right and checkable: 615 records, worked examples for nearly every rule, and a file fingerprint that my own rebuild matched. |
| What holds it back | At 18 dense pages of tables with many extra checks and tests, it is a lot for a programmer with three days. | At 18 dense pages with many checks and tests, it asks a lot of a programmer who has three days. | It is dense at 18 pages, with extra checks and tests that are a lot to build in Andre's three days. |
| Why this grade | I rebuilt the expected file independently and matched all 615 records and the checksum. The programmer can build from this document alone, awkward cases are covered, and the author's own decisions are flagged for sign-off. | The programmer can build from this document alone. Rebuilding the test file from its rules gave exactly its 615 records and fingerprint. Gaps in the source rules are flagged for sign-off, and few professionals test this thoroughly. | The programmer can build from this document alone. Rules match the source documents, the expected counts proved correct when recalculated independently, gaps in the sources are flagged for sign-off, and tests go well beyond the usual. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the transfer independently from the 8 May extract, DTS, Berry email and charter: 615 records, 15 subjects, 152 sets (108 OCT, 44 CFP). Per-test and per-subject counts match the spec.
- Generated the full data file for run dates 18 to 22 May 2026: 116,955 bytes, and all five SHA-256 values match the spec exactly.
- Checked the content totals: CST sum 37,691, TMV sum 955.62, and the OEREASND, STUDYEYE, IRF, SRF, EZINT and DRSS distributions all match.
- Checked the selection waterfall in 11.2: every set ID listed under each status and the 9 sets after the cutoff match the extract.
- Traced worked examples T01 to T30 to the extract: reads, dates, statuses, rounding, adjudication and visit numbers are all correct.
- Checked the five full records in 11.5 and the sample line against my generated rows: they match.
- Worked through made-up cases M01 to M17 by hand against the rules: the expected results are right.
- Simulated the change list test in 11.7: the edited file has 611 records and gives 8 GONE and 17 CHANGED, as stated.
- Walked through the failure test in 11.8 against the extract: seven faults give 12 error lines, as stated.
- Reproduced the diagnostic figures in 11.10 (613, 648, 639, 625 with 5 duplicate keys, 588, CST 37,667, TMV 955.45): all correct.
- Compared the code lists, 23-column layout, file and control file format, Tidemark checks, devices, reasons and visit rules with the DTS, email, charter and data dictionary: complete and correct.
- Checked coverage of the brief and Andre's five questions: template sections, number, version, blank approval lines, no-partial-files rule, command line, null handling and rounding are all there.
- Rendered the document: 18 pages as the message says, with no clipped or overlapping content seen.
- Checked the message's claims (30 worked sets, 17 made-up cases, seven planted faults, decisions and open items) against the document: they agree.

Inspector 2:

- Built my own version of the transfer from the DTS, Fatima's email, the charter and the data dictionary before comparing: 615 records, 15 subjects, 152 image sets. Counts per test match.
- Generated the whole data file independently: 116,955 bytes, and all five SHA-256 values for run dates 18 to 22 May match the spec exactly.
- Section 11.3 totals (OEEVALID, OEREASND, STUDYEYE, CST sum 37,691, TMV sum 955.62, grade distributions, records per subject) all match.
- Section 11.2 selection steps and set numbers agree with the extract; checked by status, cutoff and training subject.
- Worked sets T01 to T30: compared the listed reads, final values, visit numbers and dates with the extract; no differences found.
- The five full records in 11.5 and the sample line agree with my output.
- Made-up cases M01 to M17 reasoned through against the charter, DTS and Fatima's answers; the expected results are right.
- Change list test: the edits give a 611-record old file and 25 lines (8 GONE, 17 CHANGED), as stated.
- Failure test: the seven faults lead to 12 error lines under the spec's report-once rule, as stated.
- Section 11.10 diagnostic figures (613, 648, 639, 625, 588, CST 37,667, TMV 955.45, float failure on A0048207) were recalculated or reasoned through and agree.
- Code lists, output layout, control file, file naming, sort order and vendor checks compared with the DTS and data dictionary; no errors or omissions found.
- Tidemark's own checks run on my matching file: no empty required values, duplicate keys, date faults or out-of-range values.
- Andre's five questions, Maxine's no-partial-files rule, the template sections, blank approval lines and version number are all covered.
- Rendered the document: 18 pages as the message says, with no overlapping or cut-off content seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Expected total from the 8 May extract with the 30 April cutoff: 615 data records for 15 subjects, from 152 image sets (108 OCT, 44 CFP). 105 gradable OCT sets x 5 + 43 gradable CFP sets x 2 + 4 ungradable sets x 1 = 525 + 86 + 4.
   - The work **agrees**
2. Expected count per test: CST, TMV, IRF, SRF and EZINT 105 each; DRSSLV 43; DRSSTP 43; OCTALL 3; CFPALL 1. 555 records are CONSENSUS and 60 ADJUDICATOR. 9 records are NOT DONE (4 whole sets, 5 single tests).
   - The work **agrees**
3. Selection: study\_cd HVO201, is\_test = N, set\_status = FINAL, final\_ts before 1 May 2026 00:00. Of 180 sets, 28 stay out: 6 final sets of training subject 999-001, 9 final after the cutoff (1-8 May), 2 superseded (A0048757, A0048867), 1 cancelled (A0048820), 1 QC hold, 4 in grading, 3 pending adjudication, 2 received. A0048908, final 30 Apr 16:41, goes in, so the cutoff must cover the whole day. Only LOCKED R1, R2 and ADJ reads are used; RPT, VOID and DRAFT reads are left out.
   - The work **agrees**
4. Final value: CST readers agree at a difference of 20 um or less and TMV at 0.30 mm3 or less, inclusive, compared in decimal arithmetic; final is the mean rounded half up. Otherwise the adjudicator's value, item by item. A0048170: 437/457 gives 447 CONSENSUS. A0048348: 428/407 differs by 21, gives 407 ADJUDICATOR with its TMV still CONSENSUS 10.00. A0048207: TMV 10.12/10.42 gives 10.27 CONSENSUS. A0048456: CST 288/289 gives 289, TMV 8.31/8.36 gives 8.34.
   - The work **agrees**
5. Gradability: both ungradable gives one OCTALL or CFPALL record with Reader 1's reason (A0048359: MEDIA OPACITY, though Reader 2 gave motion). Split gives the adjudicator's whole read: A0048680 is gradable, CST 413 and all five records ADJUDICATOR; A0048626 is OCTALL, PATIENT MOTION, ADJUDICATOR.
   - The work **agrees**
6. Single tests that cannot be graded are sent NOT DONE / CANNOT GRADE, never as -1, 8 or 90: A0048743 CST and TMV, A0048239 EZINT, A0048486 DRSSLV and DRSSTP. A0048784, where only Reader 2 recorded -1 for CST, gives the adjudicator's 383.
   - The work **agrees**
7. Unscheduled visits are numbered from all sets not cancelled, whatever their grading status: 011-001 on 2025-12-15 is 2.01 (OCT and CFP); 004-005 on 2026-02-17 is 3.01 and on 2026-02-25 is 3.02 (both eyes); 011-007 on 2026-03-27 is 4.02, because 2026-03-20 (A0048748, pending adjudication) holds 4.01 and is not sent.
   - The work **agrees**
8. Outputs and failure: pipe-delimited data file with 23 columns, six-line .ctl file with SHA-256, and from the second production file on a list of records gone or changed against the last PROD file in the sent folder. The list has to match on accession number and test, or an equivalent that can show a changed VISITNUM. Any failed check means no transfer file is written and all problems found are reported together.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
