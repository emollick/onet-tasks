# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPC-4100\_SAS\_RevB\_review\_letter.docx

[Open the file](output/CPC-4100_SAS_RevB_review_letter.docx) · Word document, 39 KB

**Tillinghast Aerosystems**, Software Quality Assurance, Charleston, SC

14 July 2026

**To:** Heather Howard, Airborne Software Certification, Brantwood Aircraft Corporation, Savannah, GA  
**Cc:** Keith Schmidt; Marisol Espinoza  
**Subject:** CPC-4100 Software Accomplishment Summary, T4100-SAS-10 Rev B draft: not ready for signature

Dear Ms. Howard,

**The summary cannot be signed on 31 July.** The data supports 25 of the 44 statements, supports 3 in part (SAS-30, 34 and 37), and does not support 16. The earliest signature date I can stand behind is **Tuesday 18 August**, for parameter file T4100-PDI-101 (-101) only and on the conditions below. That is also the last day that meets the authority’s date. With T4100-PDI-102 (-102) included, the earliest date is Monday 31 August, nine working days too late. I recommend that you take -102 out of this submission.

##### Why it cannot be signed

1.  **An open safety problem is recorded as having no safety effect (SAS-41).** After a 28 VDC bus transfer, which your safety assessment counts as a normal event, the cabin altitude warning and the limit closure can both use a frozen altitude for up to 75 seconds, with no caution to the crew. PR-0412 and PR-0437 were assessed separately, and each assessment relies on something the other disproves. Together they contradict your assumption SA-03 and can lead to FC-04, Catastrophic. Both were found in build 2.3.0. The package does not say whether any aircraft is flying with this software. If one is, please tell its safety team now.

2.  **The monitor partition (MON) is at the wrong level (SAS-05, 08, 24, 35).** CR-118 moved the limit closure, a Level A function, into MON. MON was verified to Level B.

3.  **File -102 switches on code that the draft calls deactivated (SAS-13, 14, 20, 26).** The high-field landing function has 16 requirements and no tests.

4.  **There is less valid test evidence than the draft states (SAS-12, 16, 18, 22, 31).** Fifty test cases must be repeated. MC/DC is shown for 43 of 48 CTL decisions, not 48. Robustness of 26 requirements rests on Absolve, a static analysis tool that is not qualified for that use.

5.  **There are three undeclared deviations from the accepted PSAC (SAS-44).** The compliance statement, SAS-43, is therefore not true today for either file.

##### What has to be done, in order (-101 only)

| **Work**                                                                                                                        | **Staff h** | **Rig h** | **Dates**              |
|---------------------------------------------------------------------------------------------------------------------------------|-------------|-----------|------------------------|
| 1\. Your decisions, then PSAC Rev E to you for agreement with the authority                                                     | 24          | 0         | 17 July; 20 to 24 July |
| 2\. Correct PR-0437 in mon_sens.c and release a new build (development staff)                                                   | \-          | \-        | 20 to 27 July          |
| 3\. CTL: repeat 36 test cases, close 5 MC/DC decisions, write 17 robustness tests                                               | 151.6       | 35.75     | 20 to 31 July          |
| 4\. MON on the new build: repeat 79 test cases; new bus transfer, MC/DC and robustness tests; timing                            | 205.4       | 63        | 28 July to 13 August   |
| 5\. MON to Level A: object code analysis of 7 units, coupling analysis, independent reviews; deactivated code analysis for -101 | 242         | 1         | 20 July to 13 August   |
| 6\. Change impact analysis (first), configuration index, revised summary (last)                                                 | 30          | 0         | 20 July to 13 August   |
| 7\. Conformity review and signature (3 working days)                                                                            | \-          | \-        | 14 to 18 August        |
| **Total. Available to 13 August: 654 staff, 100.8 rig**                                                                         | **653**     | **99.75** |                        |

**This plan has no float.** One lost day misses the authority’s date. I can stand behind 18 August only if all four of these hold:

- The authority agrees PSAC Rev E before signature. The package gives no time for this, and PSAC 6.1 allows no credit without it.

- The correction stays inside mon_sens.c. The package does not show that the MON transducer gives valid data at once after a power interruption. If it does not, the change is larger.

- Tillinghast can show by 17 July that the April requirement changes were reviewed. The index has no such record. If the reviews were not held, they need up to 70 hours.

- The authority accepts a route to independence for 45 low-level test cases written by the author of the code. Rewriting them would need about 312 hours.

To give the plan some margin, I advise Tillinghast to release 65 more staff hours and 10 more rig hours before 13 August. That is for Tillinghast management to decide. If less than the planned 330 staff hours of work is complete on Friday 31 July, the authority should be told then that 18 August is at risk.

##### What I would give up, why, and what it costs

**Give up -102.** Aircraft with -101 are first delivered in October 2026; the BA-650HH, which needs -102, not before the second quarter of 2027. Removing -102 takes 289 staff hours out of the critical period. I would not give up the bus transfer correction or Level A for MON, because -101 needs both.

The cost to Brantwood is a second submission and a second authority review, whose date is not in the package. Until then the BA-650HH has no approved controller configuration and no approval for landing fields above 8,000 ft. The later work is 319 staff hours and 53 rig hours, 30 of the staff hours being the price of a separate release. If the same team starts on 19 August, the -102 summary can be signed on Thursday 3 September at the earliest. The package has no money rates, so I cannot give a price.

I checked two ways around the MON and Absolve work. Moving the limit closure back to CTL returns CTL to 9.31 ms against its 9.00 ms limit. Qualifying Absolve to TQL-4 takes until 27 October.

##### Decisions that are yours, not mine (needed by Friday 17 July)

1.  Whether -102 leaves this submission.

2.  Whether Brantwood will take the PSAC change to the authority: limit closure in MON, and MON at Level A.

3.  Whether your system safety group accepts PR-0412 staying open after MON is corrected. Automatic control would still use a frozen altitude for up to 90 seconds. There are not enough hours to correct it as well by 18 August.

4.  When and how to tell the authority about PR-0412 and PR-0437, and about the independence of the 45 test cases.

##### What I could not check

The package has no tool qualification records, no record of which parameter file was loaded for each test run, no configuration index for the OFP, and no stack or memory figures. Two words in both parameter files also need an explanation before signature. The workbook sheet “Gaps” has the full list. The workbook also gives the evidence and replacement wording for each statement, and the working for every figure in this letter.

Sincerely,

\[Name of reviewer\]  
Software Quality Assurance, Tillinghast Aerosystems

## CPC-4100\_SAS\_RevB\_statement\_check.xlsx

[Open the file](output/CPC-4100_SAS_RevB_statement_check.xlsx) · Excel workbook, 95 KB

**Sheet: Statements**

| T4100-SAS-10 Rev B draft: check of statements SAS-01 to SAS-44 against the data package |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| File numbers in the evidence column are the first two digits of the package file name (04 = T4100-TRC-04 requirements and trace). Evidence state: the package sent on 14 July 2026. Sheets W1 to W9 hold the working; P1 and P2 hold the estimate and dates; Gaps lists what the package does not contain. |   |   |   |   |   |   |   |
| SUPPORTED: the data shows the statement as written. SUPPORTED IN PART: one part is shown and one part is not; the finding says which. NOT SUPPORTED: the data contradicts the statement or does not carry it. Replacement wording is true on the evidence as it stands today. |   |   |   |   |   |   |   |
|   | Supported | 25 |   |   |   |   |   |
|   | Supported in part | 3 |   |   |   |   |   |
|   | Not supported | 16 |   |   |   |   |   |
| No. | Statement in the draft | Result | What the data shows | Evidence relied on (file: record) | Objective or other basis, if not supported | Replacement wording, true today | Working |
| SAS-01 | This summary covers Operational Flight Program T4100-SW-231, version 2.3.1, with parameter data item files T4100-PDI-101 and T4100-PDI-102. Both files are part of the configuration offered for approval. | SUPPORTED | The release listing gives both parameter files for use with OFP T4100-SW-231. PSAC 3.4 defines the configuration as the OFP together with each parameter file named in the summary. SSA section 1 says the -102 controller data is submitted with -101.<br>If you withdraw -102 from this submission, this … | 08: header and both FILE records. 03: PSAC 3.4. 02: section 1. | - | - | Gaps G-01 |
| SAS-02 | The released parameter files are T4100-PDI-101 Rev B, CRC-32 07B75118, and T4100-PDI-102 Rev A, CRC-32 4471F756.  \[PDI load images\] | SUPPORTED | CRC-32 recomputed over offsets 0000 to 004F of each printed image. Result: 07B75118 for -101 Rev B and 4471F756 for -102 Rev A. Both match the release listing and the draft. | 08: hex images of T4100-PDI-101 Rev B and T4100-PDI-102 Rev A. | - | - | W7 |
| SAS-03 | Version 2.3.1 differs from version 2.3.0 by change requests CR-118, CR-121 and CR-123 and by the corrections for PR-0394 and PR-0402.  \[CIA-231 section 2\] | SUPPORTED | The change list in the impact analysis is the same: CR-118, CR-121, CR-123, PR-0394 and PR-0402. The problem report log closes six reports in 2.3.1 and each belongs to one of these: PR-0382 and PR-0385 (CR-121), PR-0388 (CR-118), PR-0391 (CR-123), PR-0394, PR-0402. | 10: section 2. 09: PR-0382, 0385, 0388, 0391, 0394, 0402, column 'Closed in / action'. | - | - | - |
| SAS-04 | CTL is software Level A.  \[PSAC Table 2; SSA Table 2\] | SUPPORTED | CTL performs F-01, which the SSA assigns FDAL A. This remains true after CR-118: FC-01 is Hazardous by itself, but F-01 is Level A because an erroneous F-01 with loss of F-04 or F-05 leads to FC-04.<br>PSAC Table 2 still lists F-04 in CTL. That is no longer correct (see SAS-05 and SAS-44) but does … | 02: section 2, row F-01 and note 1. 03: PSAC Table 2. 04: sheet HLR, HLR-001 to HLR-022. | - | - | - |
| SAS-05 | MON is software Level B. The most severe failure condition to which MON can contribute is Hazardous.  \[PSAC Table 2; SSA Table 2\] | NOT SUPPORTED | CR-118 moved HLR-071 to HLR-076 into MON. All six trace to F-04, cabin altitude limit closure. The SSA classes loss of F-04 as FC-04, Catastrophic, FDAL A. The most severe failure condition to which MON can contribute is therefore Catastrophic, not Hazardous, and the partition must be Level … | 04: sheet HLR, HLR-071 to HLR-076 (Partition = MON, function = F-04, last change 2.3.1 CR-118). 02: section 2, row F-04 / FC-04. 10: section 2, CR-118. 03: PSAC 2.2 and Table 2. | DO-178C 2.3 (the most severe failure condition sets the software level). PSAC 2.2. | MON was developed and verified to software Level B. Since CR-118, MON performs F-04 (HLR-071 to HLR-076). The most severe failure condition to which MON can contribute is FC-04, Catastrophic, so Level A applies to MON. The additional Level A objectives are not yet satisfied for MON.  \[TRC-04, sheet … | W5, W2 |
| SAS-06 | MNT is software Level D. The most severe failure condition to which MNT can contribute is Minor.  \[PSAC Table 2; SSA Table 2\] | SUPPORTED | MNT performs F-10 only. FC-10 is Minor, FDAL D. All 14 MNT requirements trace to F-10. The data dictionary shows no item written by an MNT unit, so nothing passes from MNT to CTL or MON. | 02: section 2, row F-10. 03: PSAC Table 2. 04: sheet HLR, HLR-120 to HLR-133; sheet Data dictionary, column 'Written by'. | - | - | - |
| SAS-07 | Partitioning integrity between CTL, MON and MNT has been confirmed, with independence.  \[VR-06, objective A-4/13\] | SUPPORTED | One record covers SDD section 4 for all partitions: held 6 May 2026, author W. Knight, reviewer J. West, no findings, accepted. Objective A-4/13 needs independence at Level A and the record shows it. | 11: RR-1336. | - | - | - |
| SAS-08 | CR-118 re-allocated HLR-071 to HLR-076 from CTL to MON. The text of the requirements did not change, and the change has no effect on the software level of any partition.  \[CIA-231 section 4\] | NOT SUPPORTED | The first sentence is correct. For 'the text did not change' the only evidence is the statement in CIA-231 section 4; the earlier SRD text is not in the package.<br>The last part is wrong. Moving F-04 (FDAL A) into MON raises the level MON needs from B to A. CIA-231 compared the change with the … | 10: sections 2 and 4. 04: sheet HLR, HLR-071 to HLR-076. 02: section 2, row F-04. | DO-178C 2.3. PSAC 6.1: a change of functional allocation goes to the customer for agreement with the authority before credit is taken. | CR-118 re-allocated HLR-071 to HLR-076 (F-04, cabin altitude limit closure) from CTL to MON. CIA-231 records that the text of the requirements did not change. The change raises the software level required for MON from B to A. The levels of CTL and MNT do not change.  \[CIA-231 sections 2 and 4; SSA … | - |
| SAS-09 | The requirements baseline holds 95 active high-level requirements: 49 in CTL, 32 in MON and 14 in MNT. Two others, HLR-042 and HLR-089, are withdrawn.  \[TRC-04, sheet HLR\] | SUPPORTED | Recounted: 97 rows, 95 active (CTL 49, MON 32, MNT 14), two withdrawn (HLR-042, HLR-089). | 04: sheet HLR, rows 4 to 100, columns Partition and Status. | - | - | W1 |
| SAS-10 | The design holds 176 low-level requirements: 121 in CTL and 55 in MON. Each traces to a high-level requirement.  \[TRC-04, sheet LLR\] | SUPPORTED | Recounted: 176 rows, CTL 121, MON 55. Each names one high-level requirement, and every requirement named is active and in the same partition.<br>Two minor trace points are in Gaps O-06. | 04: sheet LLR, rows 2 to 177, column 'Traces to HLR'. | - | - | W1 |
| SAS-11 | Each active high-level requirement traces to a system function in the SSA or is marked as derived. The three derived requirements have been passed to system safety.  \[TRC-04; SA memo 26-014\] | SUPPORTED | 92 active requirements trace to F-01 to F-11, and each function exists in the SSA. Three are marked derived: HLR-026, HLR-058 and HLR-059, each with the entry SA memo 26-014.<br>The memo itself is not in the package. The second sentence rests on the TRC-04 entry alone. | 04: sheet HLR, columns 'System function' and 'Derived: passed to safety'. 02: section 2. | - | - | W1; Gaps G-02 |
| SAS-12 | All 354 test cases trace to one or more requirements.  \[TRC-04, sheet Test cases\] | NOT SUPPORTED | 345 of 354 test cases trace to a requirement. TC-0439 to TC-0447 have an empty 'Verifies' cell, and their expected results come from source listings, not from requirements. They were added on 11 and 12 June to complete coverage. | 04: sheet Test cases, rows 347 to 355 (TC-0439 to TC-0447). 10: section 5, last paragraph. 05: runs 31358 to 31366. | DO-178C 6.4 and 6.4.4.1 (tests are developed from requirements). Table A-7, objectives 3 and 4. | 345 of the 354 test cases trace to a requirement. TC-0439 to TC-0447 trace to no requirement and take their expected results from source listings. No verification credit is claimed for these nine.  \[TRC-04, sheet Test cases\] | W1, W3 |
| SAS-13 | Each of the 89 high-level requirements that applies to a certified configuration has at least one test case. HLR-050 to HLR-055 (Option H, high-field landing) do not apply to a certified configuration and have no test cases.  \[TRC-04\] | NOT SUPPORTED | The count is right for -101: 89 requirements, each with at least one test case.<br>The second sentence is wrong. T4100-PDI-102 sets HFM\_EN (word 07 = 00D1, bit 4 = 1), so HLR-050 to HLR-055 apply to it. They have no test cases. | 04: sheets HLR and Test cases. 08: T4100-PDI-102, offset 001E. 02: section 1 (-102, fields up to 13,600 ft) and section 2, row F-08. | DO-178C Table A-7, objective 3; Table A-6, objectives 1 and 2. | With T4100-PDI-101, 89 high-level requirements apply and each has at least one test case. HLR-050 to HLR-055 (Option H, high-field landing) apply to T4100-PDI-102, which sets HFM\_EN. They have no test cases.  \[TRC-04; PDI load images\] | W7, W9 |
| SAS-14 | Each of the 160 low-level requirements that applies to a certified configuration has at least one test case. The 10 low-level requirements of hi\_field.c (Option H) and the 6 of fact\_cal.c (factory use only) do not apply to a certified configuration.  \[TRC-04\] | NOT SUPPORTED | The count is right for -101: 160 low-level requirements, each with at least one test case. The six of fact\_cal.c are correctly excluded for both files (FCAL\_EN = 0).<br>The ten of hi\_field.c, LLR-0106 to LLR-0115, apply to -102 and have no test cases. | 04: sheets LLR and Test cases. 08: both files, word 07 (offset 001E) and word 03 (offset 0016). | DO-178C Table A-7, objective 4; Table A-6, objectives 3 and 4. | With T4100-PDI-101, 160 low-level requirements apply and each has at least one test case. The ten of hi\_field.c (LLR-0106 to LLR-0115, Option H) apply to T4100-PDI-102 and have no test cases. The six of fact\_cal.c (LLR-0116 to LLR-0121, factory use only) do not apply to a certified configuration.  … | W7, W9 |
| SAS-15 | 354 test cases have been run. On the latest run of each, 349 pass and 5 fail.  \[Test results log\] | SUPPORTED | 490 runs read: 327 on 2.3.0 and 163 on 2.3.1. Latest run of each of the 354 test cases: 349 PASS, 5 FAIL. By partition: CTL 223/0, MON 112/3, MNT 14/2, as in the table in section 4.<br>This is a count only. SAS-12 and SAS-16 explain why not all 349 passes can be used. | 05: all 490 runs, latest start\_local per test case. | - | - | W1 |
| SAS-16 | 163 test cases were run on build 2.3.1. The other 191 keep their build 2.3.0 result, because none of them exercises a unit affected by the changes.  \[CIA-231 section 5; test results log\] | NOT SUPPORTED | The counts are right (163 and 191). The reason given is wrong for 50 of the 191. The CIA selected a test only if its own unit was changed. It did not follow the data.<br>CR-121 changed the time constant and resolution of g\_cab\_alt\_filt. That item is read by sched\_climb.c, sched\_cruise.c, … | 04: sheet Data dictionary, rows g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault; sheet Test cases. 10: sections 3 and 5. 05: build of latest run. 03: SVP 5.1 and 5.6. | DO-178C 11.3 (reverification of affected areas of the software); Table A-6, objectives 1 to 4. | 163 test cases were run on build 2.3.1. The other 191 keep their build 2.3.0 result. For 50 of the 191 the unit under test reads a data item produced by a changed unit, so the 2.3.0 result is not valid for 2.3.1 and the test must be repeated. The data dictionary shows no changed input for the other … | W4 |
| SAS-17 | Each of the 5 failed test cases is covered by an open problem report listed in section 9.  \[Test results log; PR log\] | SUPPORTED | TC-0079 (run 31253) PR-0431; TC-0090 (run 30193) PR-0444; TC-0091 (run 30194) PR-0448; TC-0092 (run 31257) PR-0419; TC-0102 (run 30205) PR-0421. All five reports are open and listed in section 9. | 05: runs 30193, 30194, 30205, 31253, 31257. 09: PR-0419, 0421, 0431, 0444, 0448. | - | - | W1 |
| SAS-18 | The robustness objectives are satisfied for CTL and MON. For 78 low-level requirements robustness is shown by test. For 26 it is shown by Absolve static analysis, which takes the place of test cases for overflow, divide by zero and array bounds.  \[SVP section 6.4; TRC-04, sheet LLR\] | NOT SUPPORTED | The counts are right: 78 by test (CTL 55, MON 23) and 26 by Absolve (CTL 17, MON 9). The credit for the 26 is not valid.<br>PSAC Table 4 describes Absolve as an aid to the reviewer, criterion 3, TQL-5. SVP 6.4 uses its reports in place of robustness test cases. A tool whose output is used to reduce … | 04: sheet LLR, column 'Robustness shown by'. 03: PSAC Table 4, row Absolve 4.1; SVP 6.4. | DO-178C 6.4.2.2 and Table A-6, objective 4; DO-178C 12.2.2 and Table 12-1 (criterion 2, Levels A and B: TQL-4). | For 78 low-level requirements robustness is shown by test. For 26 (CTL 17, MON 9) the only evidence is Absolve static analysis. Absolve is not qualified to TQL-4, which that use requires, so robustness is not yet shown for these 26. The robustness objective for low-level requirements is not yet … | W6 |
| SAS-19 | All test cases were run on CPC-4100 target hardware, serial numbers Q03 and Q05, on rigs HIL-1 and HIL-2.  \[Test results log\] | SUPPORTED | All 490 runs are on HIL-1 with CPC4100-Q03 or HIL-2 with CPC4100-Q05. There is no other combination.<br>The log does not record which parameter file was loaded (Gaps G-03). | 05: columns rig and target\_sn, runs 30110 to 31366. | - | - | W1 |
| SAS-20 | For CTL, statement coverage and decision coverage are 100% after the justified exclusions J-01, J-03 and J-04, for both parameter files.  \[SCR-09 sections 3 and 5\] | NOT SUPPORTED | With -101 the figures hold after justification: statements 1,712 covered + 123 justified = 1,835; decisions 136 + 12 = 148.<br>With -102 they do not. J-03 says HFM\_EN 'is not set in the parameter file'. That was written on 18 November 2025, before -102 was released on 22 April 2026, and was carried … | 06: sections 3 and 5, J-03. 07: sheet Units, rows hi\_field.c and fact\_cal.c. 08: T4100-PDI-102, word 07. | DO-178C Table A-7, objectives 6 and 7; 6.4.4.3 (deactivated code). | With T4100-PDI-101, CTL statement coverage is 1,712 of 1,835 with 123 justified (J-01, J-03, J-04), and decision coverage is 136 of 148 with 12 justified (J-03, J-04). These figures include runs of TC-0439 to TC-0447, which trace to no requirement. With T4100-PDI-102, J-03 does not apply; 78 … | W1, W7 |
| SAS-21 | For MON, statement coverage and decision coverage are 100% after the justified exclusion J-02.  \[SCR-09 sections 3 and 5\] | SUPPORTED | Re-added from the export: statements 1,003 covered + 2 justified (J-02) = 1,005; decisions 80 of 80. Both outcomes were found in the logged vectors for all 22 multi-condition decisions. None of the nine untraced test cases runs a MON unit.<br>The measurement must be repeated when MON is changed for … | 06: sections 3 and 5, J-02. 07: sheet Units, MON rows; sheet Vectors. | - | - | W1, W2 |
| SAS-22 | For CTL, MC/DC is achieved for 48 of 48 applicable multi-condition decisions.  \[SCR-09 section 4\] | NOT SUPPORTED | Recalculated from the logged vectors. With every vector, 48 of 48 is correct, using the unique-cause and masking pairs that SVP 5.4 allows. But five of the 48 depend on TC-0439 to TC-0447, which are not requirements-based.<br>Without those nine: 43 of 48. Open: MODE\_LOGIC-D02 (man\_mode), … | 07: sheets Decisions and Vectors (rows cited per condition in W3). 04: TC-0439 to TC-0447. 06: section 4. 03: SVP 5.4. | DO-178C Table A-7, objective 5; 6.4.4.2 (coverage is measured from requirements-based tests). | With T4100-PDI-101, MC/DC is achieved by requirements-based tests for 43 of 48 applicable CTL decisions. It is not achieved for MODE\_LOGIC-D02, MODE\_LOGIC-D07, DP\_LIMIT-D02, OFV\_CMD-D02 and OFV\_CMD-D04. With T4100-PDI-102, HI\_FIELD-D01 to D03 also apply and have no coverage.  \[Coverage export, … | W2, W3 |
| SAS-23 | Exclusions J-01 and J-02 are default branches of switch statements kept as defensive code. They have been analysed and no input can reach them.  \[SCR-09 section 5\] | SUPPORTED | SCR-09 gives the analysis: J-01, six assignments; J-02, two assignments with literal values. This agrees with the data dictionary: g\_flt\_phase is written only by mode\_logic.c and g\_active\_ch only by chan\_sel.c. The coverage reviews that accepted the exclusions are RR-1369 and RR-1372.<br>The source … | 06: section 5, J-01 and J-02. 04: sheet Data dictionary, rows g\_flt\_phase and g\_active\_ch. 11: RR-1369, RR-1372. | - | - | - |
| SAS-24 | MC/DC and the additional object code analysis (Table A-7, objectives 5 and 9) are not required for MON.  \[DO-178C Annex A\] | NOT SUPPORTED | True for a Level B partition. MON performs F-04, so Level A applies and both objectives are required.<br>Neither has been done. From vectors already logged, 16 of 22 MON decisions have MC/DC. Open: MON\_SENS-D03, MON\_WARN-D04, CHAN\_SEL-D01, CHAN\_SEL-D03, CHAN\_HEALTH-D02, MON\_BIT-D02. No source to … | 07: sheet Decisions, MON rows ('MC/DC analysis not run'); sheet Vectors. 11: RR-1363 covers CTL only. 02: section 2, row F-04. | DO-178C Table A-7, objectives 5 and 9 at Level A; 6.4.4.2.b. | MC/DC and the additional object code analysis (Table A-7, objectives 5 and 9) are required for MON, because MON performs F-04, FDAL A. Neither analysis is complete for MON.  \[SSA section 2; coverage export; VR-06\] | W2, W3 |
| SAS-25 | Structural coverage is not required for MNT and was not measured.  \[DO-178C Annex A\] | SUPPORTED | MNT is Level D. Table A-7, objectives 5 to 8, do not apply at Level D. The export contains CTL and MON units only, which confirms that MNT was not measured. | 03: PSAC Table 2. 07: sheet Units. DO-178C Table A-7. | - | - | - |
| SAS-26 | Exclusion J-03, hi\_field.c, is deactivated code. It is not enabled in any certified configuration.  \[SCR-09 section 5; PDI load images\] | NOT SUPPORTED | hi\_field.c returns at once unless HFM\_EN, bit 4 of word 07, is set.<br>-101: word 07 = 00C1, bit 4 = 0. Deactivated.<br>-102: word 07 = 00D1, bit 4 = 1. Active.<br>SAS-01 offers -102 for approval, so the code is enabled in a certified configuration. The SSA confirms the intent: F-08 applies to … | 08: both files, offset 001E; bit map of word 07. 06: section 5, J-03. 02: sections 1 and 2, row F-08. | DO-178C 6.4.4.3 (deactivated code); 5.2.4. SVP 6.6. | With T4100-PDI-101, exclusion J-03, hi\_field.c, is deactivated code; HFM\_EN is clear. With T4100-PDI-102, HFM\_EN is set, hi\_field.c is active, and J-03 does not apply.  \[PDI load images, word 07; SCR-09 section 5\] | W7 |
| SAS-27 | Exclusion J-04, fact\_cal.c, is deactivated code. It is not enabled in any certified configuration.  \[SCR-09 section 5; PDI load images\] | SUPPORTED | FCAL\_EN is bit 9 of word 03. Word 03 = 0024 in both files (bits 2 and 5 set), so FCAL\_EN = 0. The shop connector is a second barrier (HLR-058, TC-0053 PASS) and calibration is ignored in flight (HLR-059, TC-0054 PASS).<br>Analysis DA-01 is cited but is not in the package. | 08: both files, offset 0016. 06: section 5, J-04. 05: run 30161 (TC-0053), run 31239 (TC-0054). | - | - | W7 |
| SAS-28 | The source to object code analysis for CTL is complete. No untraceable object code was found.  \[VR-06, objective A-7/9\] | SUPPORTED | One record for CTL on 2.3.1: 22 June 2026, analyst W. Knight, reviewer D. Carlson, no findings, accepted. Independence is shown.<br>The analysis is not in the package and the record does not list the units. | 11: RR-1363. | - | - | Gaps G-04 |
| SAS-29 | Data coupling and control coupling have been analysed for CTL and MON on build 2.3.1.  \[VR-06, objective A-7/8\] | SUPPORTED | Two records on 2.3.1, both 17 June 2026, analyst D. Carlson, reviewer B. Olson, no findings, accepted: RR-1359 for CTL, RR-1361 for MON.<br>They recorded no finding on the path from g\_cab\_alt\_raw (CTL) into mon\_sens.c, which is the subject of PR-0437. The MON analysis must be repeated after the … | 11: RR-1359, RR-1361. 04: sheet Data dictionary, rows g\_cab\_alt\_raw and g\_cab\_alt\_sts. | - | - | W8 |
| SAS-30 | CoverTrace and RigMaster are used under DO-330 criterion 3 and are qualified to TQL-5.  \[PSAC Table 4\] | SUPPORTED IN PART | Use, criterion and level agree with PSAC Table 4. 'Are qualified' is not shown. The PSAC is a plan made before the work; it states what qualification is intended. The package holds no tool qualification record for either tool. | 03: PSAC Table 4, rows CoverTrace 6.2 and RigMaster 11. | DO-178C 12.2 and DO-330 (a completed qualification needs its own data). DO-178C 11.20 (the summary reports tool qualification). | CoverTrace 6.2 and RigMaster 11 are used under DO-330 criterion 3. PSAC Table 4 assigns TQL-5 to both.  \[PSAC Table 4\]<br>(Restore 'and are qualified to TQL-5' when the qualification data reference can be cited.) | Gaps G-05 |
| SAS-31 | Absolve is used under DO-330 criterion 3 and is qualified to TQL-5. The qualification supports every credit taken from the tool.  \[PSAC Table 4; SVP section 6.4\] | NOT SUPPORTED | PSAC Table 4 does list Absolve as criterion 3, TQL-5, but for a different use: screening code before review. SVP 6.4 uses it to leave out robustness test cases for 26 low-level requirements. That is criterion 2 and needs TQL-4 at Levels A and B. TQL-5 does not support that credit. The package holds … | 03: PSAC Table 4, row Absolve 4.1; SVP 6.4. 04: sheet LLR, 26 rows marked 'Analysis (Absolve)'. | DO-178C 12.2.2 and Table 12-1. PSAC 6.1 (a change of tool use needs agreement before credit). | PSAC Table 4 assigns Absolve 4.1 criterion 3 and TQL-5, for screening source code before review. SVP section 6.4 uses its reports in place of robustness test cases for 26 low-level requirements. That use is criterion 2 and requires TQL-4, which Absolve does not have. No credit is taken from Absolve … | W6 |
| SAS-32 | ReqLink and the compiler are not qualified. The output of each is verified by review or by test.  \[PSAC Table 4\] | SUPPORTED | Agrees with PSAC Table 4. ReqLink output: trace reviews RR-1217, RR-1211, RR-1214 (A-3/6), RR-1235, RR-1348 (A-4/6). Compiler output: 354 test cases run on target, and object code analysis for CTL (RR-1363).<br>The object code analysis that PSAC Table 4 also names does not yet exist for MON; see … | 03: PSAC Table 4, rows ReqLink 8 and CC-PPC 5.8. 11: records named. 05: all runs on target. | - | - | - |
| SAS-33 | 193 review and analysis records are held under Tables A-3, A-4, A-5 and A-7. No finding is open.  \[VR-06\] | SUPPORTED | Recounted: 193 records with unique numbers: A-3, 17; A-4, 25; A-5, 130; A-7, 21. Findings open: 0 in every row. All accepted.<br>The count is right, but no SRD review is dated after the April 2026 requirement changes (Gaps O-01). | 11: RR-1180 to RR-1372, columns Objective and 'Findings open'. | - | - | W1, W5 |
| SAS-34 | For CTL, each objective that Annex A requires to be satisfied with independence at Level A has been reviewed by a person other than the author.  \[VR-06\] | SUPPORTED IN PART | For Tables A-3, A-4, A-5 and A-7 it is true: 61 CTL records cover objectives that need independence at Level A, and in all 61 the reviewer is not the author.<br>For Table A-6, objectives 3 and 4, it is not shown. VR-06 does not cover Table A-6. DO-178C 6.2 says the person who writes the low-level … | 11: 61 CTL records (listed in W5), column 'Author of item' against 'Reviewer / analyst'. 04: sheet Test cases, column Author. | DO-178C 6.2 and Table A-6, objectives 3 and 4, independence at Level A. | For CTL, each objective in Tables A-3, A-4, A-5 and A-7 that Annex A requires to be satisfied with independence at Level A has been reviewed by a person other than the author. For Table A-6, objectives 3 and 4, independence is not shown for 34 low-level test cases written by the author of the code. … | W5 |
| SAS-35 | For MON, each objective that Annex A requires to be satisfied with independence at the software level of the partition has been reviewed by a person other than the author.  \[VR-06\] | NOT SUPPORTED | At Level B the statement holds for the VR-06 tables: 16 of 16. But the level required for MON is A. 38 MON records cover objectives that need independence at Level A. In 17 the reviewer is the author:<br>A-4/9: RR-1324. A-5/2: RR-1209, 1242, 1261, 1278, 1291. A-5/6: RR-1201, 1210, 1253, 1271, 1295, … | 11: the 17 records named; all 38 are listed in W5. 04: sheet Test cases, column Author. | DO-178C Annex A, Level A independence: A-4/8, 9; A-5/2, 6; A-7/1 to 4, 5, 9. DO-178C 6.2 and Table A-6, objective 3 (independence also at Level B). | MON was reviewed to the independence required at Level B. Level A applies to MON. Of the 38 MON records for objectives that require independence at Level A, 21 show a reviewer other than the author and 17 do not. No MON record exists for Table A-7, objectives 5 and 9. Independence at Level A is not … | W5 |
| SAS-36 | Both parameter files have been verified for correctness and completeness, with independence.  \[VR-06, objectives A-5/8 and A-5/9\] | SUPPORTED | Four records, author B. Olson in each: -101 Rev B, RR-1227 (A-5/8, J. West) and RR-1218 (A-5/9, W. Knight); -102 Rev A, RR-1297 (A-5/8, J. Hughes) and RR-1289 (A-5/9, J. West). No findings.<br>The -102 file is right to set HFM\_EN; the summary is wrong to treat the code as deactivated. Two words in … | 11: RR-1218, RR-1227, RR-1289, RR-1297. 08: revisions of both files. | - | - | W7 |
| SAS-37 | The worst-case execution time of CTL is 8.41 ms, against a limit of 9.00 ms.  \[CIA-231 section 6\] | SUPPORTED IN PART | 8.41 ms and the 9.00 ms limit (HLR-026) are correct as reported: measured on Q03 on 10 June 2026, and TC-0032 passed on 2.3.1 (run 31224).<br>It is not shown for -102. That file activates hi\_field.c in CTL. No recorded run goes past the entry check of hi\_field.c (14 of 92 statements covered, no … | 10: section 6. 05: run 31224. 04: HLR-026. 07: sheet Units, row hi\_field.c. 08: T4100-PDI-102, word 07. | DO-178C 6.3.4.f and Table A-5, objective 6; HLR-026. | The worst-case execution time of CTL, measured on 10 June 2026 on target Q03, is 8.41 ms against a limit of 9.00 ms. The worst case with high-field mode active (T4100-PDI-102) has not been measured.  \[CIA-231 section 6; TC-0032\] | Gaps G-03 |
| SAS-38 | The worst-case execution time of MON is 12.16 ms, against a limit of 17.00 ms.  \[CIA-231 section 6\] | SUPPORTED | 12.16 ms measured on Q03 on 10 June 2026. The limit is 85% of the 20 ms frame = 17.00 ms.<br>The measurement must be repeated after the PR-0437 change to mon\_sens.c. | 10: section 6. 03: PSAC 5.3. | - | - | - |
| SAS-39 | 9 problem reports are open against version 2.3.1. All are listed in the table above.  \[PR log\] | SUPPORTED | Recounted: nine open reports: PR-0398, 0412, 0419, 0421, 0426, 0431, 0437, 0444, 0448. All nine are in the table, with the class shown in the log.<br>The findings in this review that are not yet in the log should be raised as reports, which will change the count. | 09: sheet PR log, Status = Open. | - | - | W1 |
| SAS-40 | The correction for PR-0388, CTL frame time, is verified on build 2.3.1.  \[Test results log; CIA-231 section 6\] | SUPPORTED | TC-0032 failed on 2.3.0 (run 30140, PR-0388) and passed on 2.3.1 (run 31224, 19 May 2026). Measured time fell from 9.31 ms to 8.41 ms against 9.00 ms.<br>The correction worked by moving F-04 to MON, which caused the level problem in SAS-05. | 05: runs 30140 and 31224. 10: section 6. 09: PR-0388. | - | - | - |
| SAS-41 | No open problem report is classed as Significant. The open reports, alone or together, have no effect on safety.  \[PR log, column Safety assessment\] | NOT SUPPORTED | The log contains no 'Significant' report, but two are wrongly classed. PR-0412 and PR-0437 were assessed separately, and each assessment relies on what the other one disproves.<br>PR-0412 says MON has its own transducer. PR-0437 shows MON uses the CTL value for 75 s after a warm restart. PR-0437 … | 09: PR-0412 and PR-0437, columns Description and Safety assessment. 02: SA-03, SA-05, note 1, FC-04. 04: HLR-073, HLR-085, HLR-086; LLR-0123, LLR-0130, LLR-0142; TC-0070; data dictionary row g\_mon\_cab\_alt. | AC 20-189 (Significant: may lead to a Catastrophic, Hazardous or Major failure condition), called up by PSAC 2.1. SSA SA-03. | PR-0412 and PR-0437 together are Significant. After a transfer of the 28 VDC essential bus, MON can use a frozen CTL cabin altitude that is marked VALID for up to 75 s. Cabin altitude warning and limit closure are then not available and no caution is posted. This contradicts SSA assumption SA-03 … | W8 |
| SAS-42 | 41 other reports from PR-0345 onwards are closed.  \[PR log\] | SUPPORTED | Recounted: 50 reports in the log, 9 open, 41 closed. The closed reports run from PR-0345 to PR-0402. The log heading explains the numbers not shown. | 09: sheet PR log, rows 4 to 53, column Status. | - | - | W1 |
| SAS-43 | The software life cycle data for version 2.3.1 satisfies the objectives of RTCA DO-178C for Level A (CTL), Level B (MON) and Level D (MNT), for both parameter files. | NOT SUPPORTED | Not true for either parameter file today. Objectives not satisfied:<br>CTL, Level A: A-6/4 (17 LLR); A-7/4 (nine untraced tests); A-7/5 (5 decisions); test results for 36 CTL test cases not valid for 2.3.1.<br>MON: required level is A, not B. A-6/4 (9 LLR); A-7/5 (6 decisions); A-7/9 (7 units); … | Rows SAS-05, 12, 13, 14, 16, 18, 20, 22, 24, 26, 31, 35 and 41 of this sheet. | DO-178C Annex A, Tables A-6 and A-7, and the independence columns of A-4, A-5 and A-7. DO-178C 11.20. | The software life cycle data for version 2.3.1 does not yet satisfy all objectives of RTCA DO-178C for either parameter file. CTL: Table A-6 objective 4 and Table A-7 objectives 4 and 5 are open. MON: Level A applies; Table A-6 objective 4, Table A-7 objectives 5 and 9, and independence for 17 … | All |
| SAS-44 | There are no deviations from PSAC T4100-PSAC-01 Rev D. | NOT SUPPORTED | The data shows three deviations from PSAC Rev D.<br>1. F-04 is in MON; Table 2 allocates it to CTL.<br>2. MON was verified to Level B although it performs an FDAL A function; PSAC 2.2 says levels follow from the functions allocated.<br>3. Absolve is used to replace robustness tests; Table 4 … | 03: PSAC 2.2, Table 2, Table 4, 6.1; SVP 6.4. 04: HLR-071 to HLR-076. 10: section 4. | DO-178C Table A-10, objectives 1 and 2; DO-178C 11.20 (the summary states deviations from the PSAC). PSAC 6.1. | There are three deviations from PSAC T4100-PSAC-01 Rev D: (1) F-04 is allocated to MON, not CTL; (2) MON was verified to Level B, although F-04 requires Level A; (3) Absolve reports are used in place of robustness test cases for 26 low-level requirements. The data package holds no record that the … | - |

**Sheet: W1 Counts**

| W1  Counts and totals recalculated from source data |   |   |   |   |
|---|---|---|---|---|
| Each figure was counted from the rows named in the last column. Blue-shaded rows differ from the draft. |   |   |   |   |
| Figure | Draft | Recalculated | SAS | How to repeat it |
| Active high-level requirements, total | 95 | 95 | 09 | 04 sheet HLR: Status = Active |
| Active high-level requirements, CTL | 49 | 49 | 09 | as above, Partition = CTL |
| Active high-level requirements, MON | 32 | 32 | 09 | as above, Partition = MON |
| Active high-level requirements, MNT | 14 | 14 | 09 | as above, Partition = MNT |
| Withdrawn high-level requirements | 2 | 2 | 09 | 04 sheet HLR: HLR-042, HLR-089 |
| Low-level requirements, CTL | 121 | 121 | 10 | 04 sheet LLR: Partition = CTL |
| Low-level requirements, MON | 55 | 55 | 10 | 04 sheet LLR: Partition = MON |
| Derived high-level requirements | 3 | 3 | 11 | 04 sheet HLR: System function = Derived |
| Test cases that trace to a requirement | 354 | 345 | 12 | 04 sheet Test cases: Verifies not blank. Blank: TC-0439 to TC-0447 |
| High-level requirements that apply, with a test case: -101 | 89 | 89 | 13 | 04 sheets HLR and Test cases: Option blank, number found in Verifies |
| High-level requirements that apply to -102 | 89 | 95 | 13 | all active, because HFM\_EN is set in -102 |
| ... of which have no test case | 0 | 6 | 13 | HLR-050 to HLR-055 |
| Low-level requirements that apply, with a test case: -101 | 160 | 160 | 14 | 04 sheets LLR and Test cases: Option blank |
| Low-level requirements that apply to -102 | 160 | 170 | 14 | Option blank or Option H |
| ... of which have no test case | 0 | 10 | 14 | LLR-0106 to LLR-0115 |
| Test cases run | 354 | 354 | 15 | 05: distinct test\_case |
| Latest run PASS | 349 | 349 | 15 | 05: latest start\_local per test case |
| Latest run FAIL | 5 | 5 | 15, 17 | TC-0079, 0090, 0091, 0092, 0102 |
| Latest run, CTL: pass / fail | 223 / 0 | 223 / 0 | 15 | partition taken from the requirement verified (from the unit for TC-0439 to TC-0447) |
| Latest run, MON: pass / fail | 112 / 3 | 112 / 3 | 15 | partition taken from the requirement verified (from the unit for TC-0439 to TC-0447) |
| Latest run, MNT: pass / fail | 14 / 2 | 14 / 2 | 15 | partition taken from the requirement verified (from the unit for TC-0439 to TC-0447) |
| Test cases whose latest run is on 2.3.1 | 163 | 163 | 16 | 05: build |
| Test cases that keep a 2.3.0 result | 191 | 191 | 16 | 05: build |
| ... of which read changed data | 0 | 50 | 16 | sheet W4 |
| Runs, all builds | - | 490 | 19 | 05: 327 on 2.3.0, 163 on 2.3.1; HIL-1 with Q03 and HIL-2 with Q05 only |
| CTL statements: total / covered / justified | - | 1835 / 1712 / 123 | 20 | 07 sheet Units, CTL rows. Justified 123 = J-01 3 + J-03 78 + J-04 42 |
| CTL decisions: total / justified | - | 148 / 12 | 20 | 07 sheet Units, CTL rows. Justified 12 = J-03 9 + J-04 3 |
| CTL statement coverage with -102 (J-03 not valid) | 100% | 0.9575 | 20 | covered 1,712 + J-01 3 + J-04 42, divided by 1,835 |
| CTL decision coverage with -102 (J-03 not valid) | 100% | 0.9392 | 20 | covered 136 + J-04 3, divided by 148 |
| MON statements: total / covered / justified | - | 1005 / 1003 / 2 | 21 | 07 sheet Units, MON rows. Justified 2 = J-02 |
| MON decisions: total / justified | - | 80 / 0 | 21 | 07 sheet Units, MON rows |
| CTL decisions with MC/DC from requirements-based tests | 48 | 43 | 22 | sheets W2 and W3 |
| Review records | 193 | 193 | 33 | 11: RR-1180 to RR-1372 |
| Review records, Table A-3 | - | 17 | 33 | 11: Objective begins A-3 |
| Review records, Table A-4 | - | 25 | 33 | 11: Objective begins A-4 |
| Review records, Table A-5 | - | 130 | 33 | 11: Objective begins A-5 |
| Review records, Table A-7 | - | 21 | 33 | 11: Objective begins A-7 |
| Findings open | 0 | 0 | 33 | 11: sum of Findings open |
| Open problem reports | 9 | 9 | 39 | 09: Status = Open |
| Closed problem reports from PR-0345 | 41 | 41 | 42 | 09: Status = Closed |

**Sheet: W2 MC-DC**

| W2  MC/DC by decision: recalculated from the logged vectors |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A condition counts as shown when the vectors contain a pair in which that condition alone decides the result. Unique-cause and masking pairs are both accepted, as SVP 5.4 allows. Pairs are listed condition by condition in W3. |   |   |   |   |   |   |
| Excluded: HI\_FIELD-D01 to D03 (J-03) and FACT\_CAL-D01 (J-04); no vector is logged for any of them. HI\_FIELD-D01 to D03 apply with T4100-PDI-102. |   |   |   |   |   |   |
| Partition | Decisions | Requirements-based tests only | All vectors | Open without TC-0439 to 0447 |   |   |
| CTL | 48 | 43 | 48 | 5 |   |   |
| MON | 22 | 16 | 16 | 6 |   |   |
| Decision | Partition | Conditions | Conditions shown, all vectors | Conditions shown, requirements-based tests | MC/DC from requirements-based tests | Condition not shown |
| CA\_FILTER-D01 | CTL | 2 | 2 | 2 | Yes | - |
| CA\_FILTER-D02 | CTL | 2 | 2 | 2 | Yes | - |
| CA\_FILTER-D03 | CTL | 3 | 3 | 3 | Yes | - |
| SENS\_VALID-D01 | CTL | 3 | 3 | 3 | Yes | - |
| SENS\_VALID-D02 | CTL | 3 | 3 | 3 | Yes | - |
| SENS\_VALID-D03 | CTL | 3 | 3 | 3 | Yes | - |
| SENS\_VALID-D04 | CTL | 2 | 2 | 2 | Yes | - |
| SENS\_VALID-D05 | CTL | 3 | 3 | 3 | Yes | - |
| SENS\_VALID-D06 | CTL | 4 | 4 | 4 | Yes | - |
| MODE\_LOGIC-D01 | CTL | 3 | 3 | 3 | Yes | - |
| MODE\_LOGIC-D02 | CTL | 3 | 3 | 2 | No | man\_mode |
| MODE\_LOGIC-D03 | CTL | 4 | 4 | 4 | Yes | - |
| MODE\_LOGIC-D04 | CTL | 3 | 3 | 3 | Yes | - |
| MODE\_LOGIC-D05 | CTL | 3 | 3 | 3 | Yes | - |
| MODE\_LOGIC-D06 | CTL | 3 | 3 | 3 | Yes | - |
| MODE\_LOGIC-D07 | CTL | 4 | 4 | 3 | No | adc1\_use |
| MODE\_LOGIC-D08 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_CLIMB-D01 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_CLIMB-D02 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_CLIMB-D03 | CTL | 2 | 2 | 2 | Yes | - |
| SCHED\_CLIMB-D04 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_CRUISE-D01 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_CRUISE-D02 | CTL | 2 | 2 | 2 | Yes | - |
| SCHED\_CRUISE-D03 | CTL | 2 | 2 | 2 | Yes | - |
| SCHED\_DESC-D01 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_DESC-D02 | CTL | 3 | 3 | 3 | Yes | - |
| SCHED\_DESC-D03 | CTL | 2 | 2 | 2 | Yes | - |
| SCHED\_DESC-D04 | CTL | 3 | 3 | 3 | Yes | - |
| RATE\_LIMIT-D01 | CTL | 2 | 2 | 2 | Yes | - |
| RATE\_LIMIT-D02 | CTL | 2 | 2 | 2 | Yes | - |
| RATE\_LIMIT-D03 | CTL | 4 | 4 | 4 | Yes | - |
| RATE\_LIMIT-D04 | CTL | 3 | 3 | 3 | Yes | - |
| DP\_LIMIT-D01 | CTL | 2 | 2 | 2 | Yes | - |
| DP\_LIMIT-D02 | CTL | 3 | 3 | 2 | No | gnd\_mode |
| DP\_LIMIT-D03 | CTL | 3 | 3 | 3 | Yes | - |
| DP\_LIMIT-D04 | CTL | 4 | 4 | 4 | Yes | - |
| OFV\_CMD-D01 | CTL | 3 | 3 | 3 | Yes | - |
| OFV\_CMD-D02 | CTL | 3 | 3 | 2 | No | door\_unlk\_gnd |
| OFV\_CMD-D03 | CTL | 3 | 3 | 3 | Yes | - |
| OFV\_CMD-D04 | CTL | 3 | 3 | 2 | No | stby\_ok |
| OFV\_CMD-D05 | CTL | 3 | 3 | 3 | Yes | - |
| GND\_DEPRESS-D01 | CTL | 3 | 3 | 3 | Yes | - |
| GND\_DEPRESS-D02 | CTL | 3 | 3 | 3 | Yes | - |
| GND\_DEPRESS-D03 | CTL | 3 | 3 | 3 | Yes | - |
| GND\_DEPRESS-D04 | CTL | 4 | 4 | 4 | Yes | - |
| DITCH-D01 | CTL | 3 | 3 | 3 | Yes | - |
| DITCH-D02 | CTL | 2 | 2 | 2 | Yes | - |
| DITCH-D03 | CTL | 4 | 4 | 4 | Yes | - |
| MON\_SENS-D01 | MON | 2 | 2 | 2 | Yes | - |
| MON\_SENS-D02 | MON | 3 | 3 | 3 | Yes | - |
| MON\_SENS-D03 | MON | 3 | 2 | 2 | No | cold\_start |
| MON\_SENS-D04 | MON | 3 | 3 | 3 | Yes | - |
| MON\_WARN-D01 | MON | 3 | 3 | 3 | Yes | - |

… (111 more rows in the original file)

**Sheet: W3 MC-DC pairs**

| W3  MC/DC pair for each condition |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each vector cell gives: test case, row in file 07 sheet Vectors, values of C1 to C5 in order, then the outcome. Values are as logged, before any ! in the expression. All 566 logged outcomes agree with the expressions. |   |   |   |   |   |   |   |   |   |   |
| Decision | Partition | Condition | Pos. | All vectors: type | Vector 1 | Vector 2 | Without TC-0439 to 0447: type | Vector 1 | Vector 2 | Shown by requirements-based tests |
| CA\_FILTER-D01 | CTL | cold\_start | C1 | Unique-cause | TC-0021 row 317: TT -&gt; T | TC-0048 row 386: FT -&gt; F | Unique-cause | TC-0021 row 317: TT -&gt; T | TC-0048 row 386: FT -&gt; F | Yes |
| CA\_FILTER-D01 | CTL | prev\_valid | C2 | Unique-cause | TC-0009 row 282: FF -&gt; T | TC-0048 row 386: FT -&gt; F | Unique-cause | TC-0009 row 282: FF -&gt; T | TC-0048 row 386: FT -&gt; F | Yes |
| CA\_FILTER-D02 | CTL | g\_cab\_alt\_sts == VALID | C1 | Unique-cause | TC-0048 row 382: FF -&gt; F | TC-0201 row 409: TF -&gt; T | Unique-cause | TC-0048 row 382: FF -&gt; F | TC-0201 row 409: TF -&gt; T | Yes |
| CA\_FILTER-D02 | CTL | filt\_hold | C2 | Unique-cause | TC-0008 row 281: TT -&gt; F | TC-0201 row 409: TF -&gt; T | Unique-cause | TC-0008 row 281: TT -&gt; F | TC-0201 row 409: TF -&gt; T | Yes |
| CA\_FILTER-D03 | CTL | g\_cab\_alt\_sts == VALID | C1 | Unique-cause | TC-0033 row 343: FTF -&gt; T | TC-0034 row 345: TTF -&gt; F | Unique-cause | TC-0033 row 343: FTF -&gt; T | TC-0034 row 345: TTF -&gt; F | Yes |
| CA\_FILTER-D03 | CTL | prev\_valid | C2 | Unique-cause | TC-0033 row 343: FTF -&gt; T | TC-0203 row 410: FFF -&gt; F | Unique-cause | TC-0033 row 343: FTF -&gt; T | TC-0203 row 410: FFF -&gt; F | Yes |
| CA\_FILTER-D03 | CTL | hold\_expired | C3 | Unique-cause | TC-0009 row 284: FTT -&gt; F | TC-0033 row 343: FTF -&gt; T | Unique-cause | TC-0009 row 284: FTT -&gt; F | TC-0033 row 343: FTF -&gt; T | Yes |
| SENS\_VALID-D01 | CTL | p\_cab &lt; P\_CAB\_MIN | C1 | Unique-cause | TC-0210 row 46: FFT -&gt; F | TC-0213 row 51: TFT -&gt; T | Unique-cause | TC-0210 row 46: FFT -&gt; F | TC-0213 row 51: TFT -&gt; T | Yes |
| SENS\_VALID-D01 | CTL | p\_cab &gt; P\_CAB\_MAX | C2 | Unique-cause | TC-0210 row 46: FFT -&gt; F | TC-0214 row 55: FTT -&gt; T | Unique-cause | TC-0210 row 46: FFT -&gt; F | TC-0214 row 55: FTT -&gt; T | Yes |
| SENS\_VALID-D01 | CTL | oor\_cnt &gt;= OOR\_N | C3 | Unique-cause | TC-0005 row 5: TFF -&gt; F | TC-0213 row 51: TFT -&gt; T | Unique-cause | TC-0005 row 5: TFF -&gt; F | TC-0213 row 51: TFT -&gt; T | Yes |
| SENS\_VALID-D02 | CTL | adc1\_ssm == SSM\_NO | C1 | Unique-cause | TC-0211 row 47: TTF -&gt; T | TC-0213 row 52: FTF -&gt; F | Unique-cause | TC-0211 row 47: TTF -&gt; T | TC-0213 row 52: FTF -&gt; F | Yes |
| SENS\_VALID-D02 | CTL | adc1\_fresh | C2 | Unique-cause | TC-0210 row 44: TFF -&gt; F | TC-0211 row 47: TTF -&gt; T | Unique-cause | TC-0210 row 44: TFF -&gt; F | TC-0211 row 47: TTF -&gt; T | Yes |
| SENS\_VALID-D02 | CTL | adc1\_par\_err | C3 | Unique-cause | TC-0211 row 47: TTF -&gt; T | TC-0213 row 53: TTT -&gt; F | Unique-cause | TC-0211 row 47: TTF -&gt; T | TC-0213 row 53: TTT -&gt; F | Yes |
| SENS\_VALID-D03 | CTL | adc2\_ssm == SSM\_NO | C1 | Unique-cause | TC-0216 row 60: TTF -&gt; T | TC-0230 row 83: FTF -&gt; F | Unique-cause | TC-0216 row 60: TTF -&gt; T | TC-0230 row 83: FTF -&gt; F | Yes |
| SENS\_VALID-D03 | CTL | adc2\_fresh | C2 | Unique-cause | TC-0006 row 7: TFF -&gt; F | TC-0216 row 60: TTF -&gt; T | Unique-cause | TC-0006 row 7: TFF -&gt; F | TC-0216 row 60: TTF -&gt; T | Yes |
| SENS\_VALID-D03 | CTL | adc2\_par\_err | C3 | Unique-cause | TC-0003 row 3: TTT -&gt; F | TC-0216 row 60: TTF -&gt; T | Unique-cause | TC-0003 row 3: TTT -&gt; F | TC-0216 row 60: TTF -&gt; T | Yes |
| SENS\_VALID-D04 | CTL | onside\_ok | C1 | Unique-cause | TC-0216 row 59: FT -&gt; T | TC-0217 row 61: TT -&gt; F | Unique-cause | TC-0216 row 59: FT -&gt; T | TC-0217 row 61: TT -&gt; F | Yes |
| SENS\_VALID-D04 | CTL | xside\_ok | C2 | Unique-cause | TC-0216 row 59: FT -&gt; T | TC-0219 row 67: FF -&gt; F | Unique-cause | TC-0216 row 59: FT -&gt; T | TC-0219 row 67: FF -&gt; F | Yes |
| SENS\_VALID-D05 | CTL | fms\_elev\_ssm == SSM\_NO | C1 | Unique-cause | TC-0002 row 2: TTF -&gt; T | TC-0220 row 71: FTF -&gt; F | Unique-cause | TC-0002 row 2: TTF -&gt; T | TC-0220 row 71: FTF -&gt; F | Yes |
| SENS\_VALID-D05 | CTL | fms\_elev\_fresh | C2 | Unique-cause | TC-0002 row 2: TTF -&gt; T | TC-0221 row 72: TFF -&gt; F | Unique-cause | TC-0002 row 2: TTF -&gt; T | TC-0221 row 72: TFF -&gt; F | Yes |
| SENS\_VALID-D05 | CTL | man\_elev\_set | C3 | Unique-cause | TC-0218 row 64: TFT -&gt; T | TC-0221 row 72: TFF -&gt; F | Unique-cause | TC-0218 row 64: TFT -&gt; T | TC-0221 row 72: TFF -&gt; F | Yes |
| SENS\_VALID-D06 | CTL | wow\_l | C1 | Unique-cause | TC-0209 row 43: FTFT -&gt; F | TC-0215 row 56: TTFT -&gt; T | Unique-cause | TC-0209 row 43: FTFT -&gt; F | TC-0215 row 56: TTFT -&gt; T | Yes |
| SENS\_VALID-D06 | CTL | wow\_r | C2 | Unique-cause | TC-0215 row 56: TTFT -&gt; T | TC-0216 row 58: TFFT -&gt; F | Unique-cause | TC-0215 row 56: TTFT -&gt; T | TC-0216 row 58: TFFT -&gt; F | Yes |
| SENS\_VALID-D06 | CTL | wow\_n | C3 | Unique-cause | TC-0209 row 43: FTFT -&gt; F | TC-0229 row 82: FTTT -&gt; T | Unique-cause | TC-0209 row 43: FTFT -&gt; F | TC-0229 row 82: FTTT -&gt; T | Yes |
| SENS\_VALID-D06 | CTL | gnd\_spd &lt; 40 | C4 | Unique-cause | TC-0210 row 45: FTTF -&gt; F | TC-0229 row 82: FTTT -&gt; T | Unique-cause | TC-0210 row 45: FTTF -&gt; F | TC-0229 row 82: FTTT -&gt; T | Yes |
| MODE\_LOGIC-D01 | CTL | g\_wow | C1 | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0251 row 122: FTT -&gt; F | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0251 row 122: FTT -&gt; F | Yes |
| MODE\_LOGIC-D01 | CTL | tla\_l &gt; TLA\_TO | C2 | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0252 row 126: TFT -&gt; F | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0252 row 126: TFT -&gt; F | Yes |
| MODE\_LOGIC-D01 | CTL | tla\_r &gt; TLA\_TO | C3 | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0251 row 120: TTF -&gt; F | Unique-cause | TC-0013 row 12: TTT -&gt; T | TC-0251 row 120: TTF -&gt; F | Yes |
| MODE\_LOGIC-D02 | CTL | g\_wow | C1 | Unique-cause | TC-0235 row 91: TTF -&gt; F | TC-0237 row 97: FTF -&gt; T | Unique-cause | TC-0235 row 91: TTF -&gt; F | TC-0237 row 97: FTF -&gt; T | Yes |
| MODE\_LOGIC-D02 | CTL | vs &gt; VS\_CLB | C2 | Unique-cause | TC-0237 row 97: FTF -&gt; T | TC-0239 row 100: FFF -&gt; F | Unique-cause | TC-0237 row 97: FTF -&gt; T | TC-0239 row 100: FFF -&gt; F | Yes |
| MODE\_LOGIC-D02 | CTL | man\_mode | C3 | Unique-cause | TC-0237 row 97: FTF -&gt; T | TC-0441 row 555: FTT -&gt; F | None | - | - | No |
| MODE\_LOGIC-D03 | CTL | lvl\_tmr &gt; T\_LVL | C1 | Unique-cause | TC-0235 row 94: TTFF -&gt; T | TC-0246 row 113: FTFF -&gt; F | Unique-cause | TC-0235 row 94: TTFF -&gt; T | TC-0246 row 113: FTFF -&gt; F | Yes |
| MODE\_LOGIC-D03 | CTL | vs\_abs &lt; VS\_LVL | C2 | Masking | TC-0232 row 87: TFFT -&gt; F | TC-0235 row 94: TTFF -&gt; T | Masking | TC-0232 row 87: TFFT -&gt; F | TC-0235 row 94: TTFF -&gt; T | Yes |
| MODE\_LOGIC-D03 | CTL | fms\_crz | C3 | Unique-cause | TC-0243 row 107: FTTT -&gt; T | TC-0255 row 137: FTFT -&gt; F | Unique-cause | TC-0243 row 107: FTTT -&gt; T | TC-0255 row 137: FTFT -&gt; F | Yes |
| MODE\_LOGIC-D03 | CTL | g\_ac\_alt &gt; ALT\_CRZ\_MIN | C4 | Unique-cause | TC-0243 row 107: FTTT -&gt; T | TC-0253 row 128: FTTF -&gt; F | Unique-cause | TC-0243 row 107: FTTT -&gt; T | TC-0253 row 128: FTTF -&gt; F | Yes |
| MODE\_LOGIC-D04 | CTL | vs &lt; VS\_DES | C1 | Unique-cause | TC-0235 row 92: TTF -&gt; T | TC-0047 row 377: FTF -&gt; F | Unique-cause | TC-0235 row 92: TTF -&gt; T | TC-0047 row 377: FTF -&gt; F | Yes |
| MODE\_LOGIC-D04 | CTL | des\_tmr &gt; T\_DES | C2 | Unique-cause | TC-0235 row 92: TTF -&gt; T | TC-0245 row 112: TFF -&gt; F | Unique-cause | TC-0235 row 92: TTF -&gt; T | TC-0245 row 112: TFF -&gt; F | Yes |
| MODE\_LOGIC-D04 | CTL | fms\_tod | C3 | Unique-cause | TC-0233 row 88: TFT -&gt; T | TC-0245 row 112: TFF -&gt; F | Unique-cause | TC-0233 row 88: TFT -&gt; T | TC-0245 row 112: TFF -&gt; F | Yes |
| MODE\_LOGIC-D05 | CTL | g\_wow | C1 | Unique-cause | TC-0011 row 10: FFT -&gt; F | TC-0241 row 102: TFT -&gt; T | Unique-cause | TC-0011 row 10: FFT -&gt; F | TC-0241 row 102: TFT -&gt; T | Yes |
| MODE\_LOGIC-D05 | CTL | prev\_wow | C2 | Unique-cause | TC-0241 row 102: TFT -&gt; T | TC-0247 row 116: TTT -&gt; F | Unique-cause | TC-0241 row 102: TFT -&gt; T | TC-0247 row 116: TTT -&gt; F | Yes |
| MODE\_LOGIC-D05 | CTL | ias &lt; V\_LAND | C3 | Unique-cause | TC-0239 row 101: TFF -&gt; F | TC-0241 row 102: TFT -&gt; T | Unique-cause | TC-0239 row 101: TFF -&gt; F | TC-0241 row 102: TFT -&gt; T | Yes |
| MODE\_LOGIC-D06 | CTL | sel\_man | C1 | Unique-cause | TC-0231 row 85: TFT -&gt; T | TC-0245 row 111: FFT -&gt; F | Unique-cause | TC-0231 row 85: TFT -&gt; T | TC-0245 row 111: FFT -&gt; F | Yes |
| MODE\_LOGIC-D06 | CTL | both\_ch\_fail | C2 | Unique-cause | TC-0245 row 111: FFT -&gt; F | TC-0247 row 117: FTT -&gt; T | Unique-cause | TC-0245 row 111: FFT -&gt; F | TC-0247 row 117: FTT -&gt; T | Yes |
| MODE\_LOGIC-D06 | CTL | man\_avail | C3 | Unique-cause | TC-0235 row 90: FTF -&gt; F | TC-0247 row 117: FTT -&gt; T | Unique-cause | TC-0235 row 90: FTF -&gt; F | TC-0247 row 117: FTT -&gt; T | Yes |
| MODE\_LOGIC-D07 | CTL | g\_cab\_alt\_sts == VALID | C1 | Unique-cause | TC-0254 row 130: FFTF -&gt; F | TC-0254 row 133: TFTF -&gt; T | Unique-cause | TC-0254 row 130: FFTF -&gt; F | TC-0254 row 133: TFTF -&gt; T | Yes |
| MODE\_LOGIC-D07 | CTL | adc1\_use | C2 | Unique-cause | TC-0236 row 95: TFFF -&gt; F | TC-0439 row 552: TTFF -&gt; T | None | - | - | No |
| MODE\_LOGIC-D07 | CTL | adc2\_use | C3 | Unique-cause | TC-0236 row 95: TFFF -&gt; F | TC-0254 row 133: TFTF -&gt; T | Unique-cause | TC-0236 row 95: TFFF -&gt; F | TC-0254 row 133: TFTF -&gt; T | Yes |
| MODE\_LOGIC-D07 | CTL | man\_mode | C4 | Unique-cause | TC-0010 row 8: TTTF -&gt; T | TC-0251 row 125: TTTT -&gt; F | Unique-cause | TC-0010 row 8: TTTF -&gt; T | TC-0251 row 125: TTTT -&gt; F | Yes |
| MODE\_LOGIC-D08 | CTL | adc\_lost | C1 | Unique-cause | TC-0013 row 13: FFF -&gt; F | TC-0231 row 84: TFF -&gt; T | Unique-cause | TC-0013 row 13: FFF -&gt; F | TC-0231 row 84: TFF -&gt; T | Yes |
| MODE\_LOGIC-D08 | CTL | g\_wow | C2 | Unique-cause | TC-0231 row 84: TFF -&gt; T | TC-0242 row 105: TTF -&gt; F | Unique-cause | TC-0231 row 84: TFF -&gt; T | TC-0242 row 105: TTF -&gt; F | Yes |
| MODE\_LOGIC-D08 | CTL | hold\_tmr\_exp | C3 | Unique-cause | TC-0231 row 84: TFF -&gt; T | TC-0251 row 123: TFT -&gt; F | Unique-cause | TC-0231 row 84: TFF -&gt; T | TC-0251 row 123: TFT -&gt; F | Yes |
| SCHED\_CLIMB-D01 | CTL | vs\_abs &lt; VS\_LVL | C1 | Unique-cause | TC-0260 row 142: FTF -&gt; F | TC-0015 row 294: TTF -&gt; T | Unique-cause | TC-0260 row 142: FTF -&gt; F | TC-0015 row 294: TTF -&gt; T | Yes |
| SCHED\_CLIMB-D01 | CTL | lvl\_tmr &gt; T\_LVL | C2 | Unique-cause | TC-0263 row 146: TFF -&gt; F | TC-0015 row 294: TTF -&gt; T | Unique-cause | TC-0263 row 146: TFF -&gt; F | TC-0015 row 294: TTF -&gt; T | Yes |
| SCHED\_CLIMB-D01 | CTL | at\_crz\_lvl | C3 | Unique-cause | TC-0258 row 140: TTT -&gt; F | TC-0015 row 294: TTF -&gt; T | Unique-cause | TC-0258 row 140: TTT -&gt; F | TC-0015 row 294: TTF -&gt; T | Yes |
| SCHED\_CLIMB-D02 | CTL | vs &lt; 0 | C1 | Unique-cause | TC-0261 row 145: TTT -&gt; T | TC-0017 row 304: FTT -&gt; F | Unique-cause | TC-0261 row 145: TTT -&gt; T | TC-0017 row 304: FTT -&gt; F | Yes |
| SCHED\_CLIMB-D02 | CTL | g\_ac\_alt &lt; 10000 | C2 | Unique-cause | TC-0261 row 143: TFT -&gt; F | TC-0261 row 145: TTT -&gt; T | Unique-cause | TC-0261 row 143: TFT -&gt; F | TC-0261 row 145: TTT -&gt; T | Yes |
| SCHED\_CLIMB-D02 | CTL | g\_flt\_phase == CLIMB | C3 | Unique-cause | TC-0261 row 145: TTT -&gt; T | TC-0014 row 288: TTF -&gt; F | Unique-cause | TC-0261 row 145: TTT -&gt; T | TC-0014 row 288: TTF -&gt; F | Yes |

… (145 more rows in the original file)

**Sheet: W4 Regression**

| W4  The 191 test cases that keep a build 2.3.0 result |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rule applied: the result is not valid for 2.3.1 if a unit under test reads an item in the data dictionary that is written by a unit changed in 2.3.1 (CIA-231 section 3). |   |   |   |   |   |   |   |
| Changed writers with readers outside the CIA list: ca\_filter.c writes g\_cab\_alt\_filt; rate\_limit.c writes g\_cab\_rate; chan\_health.c writes g\_ch\_fault. SVP 5.1 drives low-level inputs through the supplying units, so low-level tests are included. hi\_field.c also reads g\_cab\_alt\_filt but has no tests. |   |   |   |   |   |   |   |
| Summary | Test cases |   |   |   |   |   |   |
| Keep a 2.3.0 result | 191 |   |   |   |   |   |   |
| Must be repeated | 50 |   |   |   |   |   |   |
| ... of which CTL | 36 |   |   |   |   |   |   |
| ... of which MON | 14 |   |   |   |   |   |   |
| Result can be kept | 141 |   |   |   |   |   |   |
| Test case | Level | Verifies | Unit(s) under test | Partition | 2.3.0 run | Changed item read | Repeat |
| TC-0001 | HLR | HLR-001 | sens\_valid.c | CTL | 30110 | - | No |
| TC-0002 | HLR | HLR-002 | sens\_valid.c | CTL | 30111 | - | No |
| TC-0003 | HLR | HLR-002 | sens\_valid.c | CTL | 30112 | - | No |
| TC-0004 | HLR | HLR-003 | sens\_valid.c | CTL | 30113 | - | No |
| TC-0005 | HLR | HLR-004 | sens\_valid.c; mode\_logic.c | CTL | 30114 | - | No |
| TC-0006 | HLR | HLR-004 | sens\_valid.c; mode\_logic.c | CTL | 30115 | - | No |
| TC-0007 | HLR | HLR-005 | sens\_valid.c | CTL | 30116 | - | No |
| TC-0010 | HLR | HLR-008 | mode\_logic.c | CTL | 30119 | - | No |
| TC-0011 | HLR | HLR-009 | mode\_logic.c | CTL | 30120 | - | No |
| TC-0012 | HLR | HLR-010 | mode\_logic.c | CTL | 30121 | - | No |
| TC-0013 | HLR | HLR-011 | mode\_logic.c | CTL | 30122 | - | No |
| TC-0038 | HLR | HLR-031 | dp\_limit.c | CTL | 30146 | - | No |
| TC-0039 | HLR | HLR-031 | dp\_limit.c | CTL | 30147 | - | No |
| TC-0041 | HLR | HLR-033 | dp\_limit.c | CTL | 30149 | - | No |
| TC-0042 | HLR | HLR-034 | dp\_limit.c; sens\_valid.c | CTL | 30150 | - | No |
| TC-0051 | HLR | HLR-040 | ditch.c | CTL | 30159 | - | No |
| TC-0052 | HLR | HLR-041 | ditch.c | CTL | 30160 | - | No |
| TC-0053 | HLR | HLR-058 | fact\_cal.c | CTL | 30161 | - | No |
| TC-0062 | HLR | HLR-080 | mon\_warn.c | MON | 30165 | - | No |
| TC-0063 | HLR | HLR-080 | mon\_warn.c | MON | 30166 | - | No |
| TC-0064 | HLR | HLR-081 | mon\_warn.c | MON | 30167 | - | No |
| TC-0065 | HLR | HLR-082 | mon\_warn.c | MON | 30168 | - | No |
| TC-0066 | HLR | HLR-083 | mon\_sens.c | MON | 30169 | - | No |
| TC-0067 | HLR | HLR-083 | mon\_sens.c | MON | 30170 | - | No |
| TC-0068 | HLR | HLR-084 | mon\_sens.c | MON | 30171 | - | No |
| TC-0069 | HLR | HLR-085 | mon\_sens.c; mon\_bit.c | MON | 30172 | - | No |
| TC-0070 | HLR | HLR-086 | mon\_warn.c; mon\_sens.c | MON | 30173 | - | No |
| TC-0071 | HLR | HLR-087 | mon\_sens.c | MON | 30174 | - | No |
| TC-0072 | HLR | HLR-088 | mon\_warn.c | MON | 30175 | - | No |
| TC-0083 | HLR | HLR-100 | disp\_out.c | MON | 30186 | g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault | Yes |
| TC-0084 | HLR | HLR-101 | disp\_out.c | MON | 30187 | g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault | Yes |
| TC-0085 | HLR | HLR-102 | disp\_out.c | MON | 30188 | g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault | Yes |
| TC-0086 | HLR | HLR-103 | disp\_out.c | MON | 30189 | g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault | Yes |
| TC-0087 | HLR | HLR-104 | disp\_out.c | MON | 30190 | g\_cab\_alt\_filt, g\_cab\_rate, g\_ch\_fault | Yes |
| TC-0088 | HLR | HLR-106 | mon\_bit.c | MON | 30191 | - | No |
| TC-0089 | HLR | HLR-107 | mon\_bit.c | MON | 30192 | - | No |
| TC-0090 | HLR | HLR-108 | mon\_bit.c | MON | 30193 | - | No |
| TC-0091 | HLR | HLR-109 | mon\_bit.c | MON | 30194 | - | No |
| TC-0100 | HLR | HLR-127 | mnt\_dl.c | MNT | 30203 | - | No |
| TC-0101 | HLR | HLR-128 | mnt\_dl.c | MNT | 30204 | - | No |
| TC-0102 | HLR | HLR-129 | mnt\_dl.c | MNT | 30205 | - | No |
| TC-0107 | HLR | HLR-133 | mnt\_dl.c | MNT | 30210 | - | No |
| TC-0209 | LLR | LLR-0008 | sens\_valid.c | CTL | 30219 | - | No |
| TC-0210 | LLR | LLR-0009 | sens\_valid.c | CTL | 30220 | - | No |
| TC-0211 | LLR | LLR-0010 | sens\_valid.c | CTL | 30221 | - | No |
| TC-0212 | LLR | LLR-0011 | sens\_valid.c | CTL | 30222 | - | No |
| TC-0213 | LLR | LLR-0011 | sens\_valid.c | CTL | 30223 | - | No |
| TC-0214 | LLR | LLR-0012 | sens\_valid.c | CTL | 30224 | - | No |
| TC-0215 | LLR | LLR-0012 | sens\_valid.c | CTL | 30225 | - | No |
| TC-0216 | LLR | LLR-0013 | sens\_valid.c | CTL | 30226 | - | No |

… (141 more rows in the original file)

**Sheet: W5 Independence**

| W5  Independence of review and analysis |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All CTL and MON records in file 11 for objectives that DO-178C Annex A marks as needing independence at Level A: A-3/1, 2, 7; A-4/1, 2, 7, 8, 9; A-5/1, 2, 6; A-7/1 to 9. The partitioning record (RR-1336, A-4/13) and the four parameter file records (A-5/8, A-5/9) are covered at SAS-07 and SAS-36. |   |   |   |   |   |   |   |   |
| At Level B, independence is needed for A-3/1, 2, 7; A-4/1, 2, 7; A-5/1; A-7/6, 7, 8. |   |   |   |   |   |   |   |   |
| Summary | Records | Reviewer is not the author | Reviewer is the author |   |   |   |   |   |
| CTL at Level A | 61 | 61 | 0 |   |   |   |   |   |
| MON at Level A | 38 | 21 | 17 |   |   |   |   |   |
| MON at Level B | 16 | 16 | 0 |   |   |   |   |   |
| Record | Date held | Item | Partition | Objective and subject | Author of item | Reviewer / analyst | Also needed at Level B | Independent |
| RR-1201 | 2025-10-23 | mon\_bit.c | MON | A-5/6  Code accurate and consistent | B. Olson | B. Olson | No | No |
| RR-1209 | 2025-11-04 | mon\_bit.c | MON | A-5/2  Code complies with architecture | B. Olson | B. Olson | No | No |
| RR-1210 | 2025-11-05 | disp\_out.c | MON | A-5/6  Code accurate and consistent | B. Olson | B. Olson | No | No |
| RR-1242 | 2025-12-05 | mon\_warn.c | MON | A-5/2  Code complies with architecture | D. Carlson | D. Carlson | No | No |
| RR-1253 | 2025-12-18 | mon\_warn.c | MON | A-5/6  Code accurate and consistent | D. Carlson | D. Carlson | No | No |
| RR-1261 | 2025-12-31 | disp\_out.c | MON | A-5/2  Code complies with architecture | B. Olson | B. Olson | No | No |
| RR-1271 | 2026-01-16 | mon\_sens.c | MON | A-5/6  Code accurate and consistent | B. Olson | B. Olson | No | No |
| RR-1278 | 2026-01-23 | mon\_sens.c | MON | A-5/2  Code complies with architecture | B. Olson | B. Olson | No | No |
| RR-1291 | 2026-04-20 | chan\_health.c | MON | A-5/2  Code complies with architecture | D. Carlson | D. Carlson | No | No |
| RR-1292 | 2026-04-20 | Test procedures, HLR set | MON | A-7/1  Test procedures correct | J. Hughes | J. Hughes | No | No |
| RR-1295 | 2026-04-21 | chan\_sel.c | MON | A-5/6  Code accurate and consistent | B. Olson | B. Olson | No | No |
| RR-1313 | 2026-04-29 | chan\_health.c | MON | A-5/6  Code accurate and consistent | D. Carlson | D. Carlson | No | No |
| RR-1324 | 2026-05-05 | SDD T4100-SDD-02 | MON | A-4/9  Architecture consistent | B. Olson | B. Olson | No | No |
| RR-1328 | 2026-05-05 | Test procedures, LLR set | MON | A-7/1  Test procedures correct | D. Carlson | D. Carlson | No | No |
| RR-1358 | 2026-06-16 | Test results, HLR set | MON | A-7/2  Test results correct, discrepancies explained | J. Hughes | J. Hughes | No | No |
| RR-1360 | 2026-06-17 | LLR test coverage | MON | A-7/4  Test coverage of LLR | D. Carlson | D. Carlson | No | No |
| RR-1366 | 2026-06-25 | Test results, LLR set | MON | A-7/2  Test results correct, discrepancies explained | D. Carlson | D. Carlson | No | No |
| RR-1184 | 2025-10-09 | disp\_out.c | MON | A-5/1  Code complies with LLR | B. Olson | W. Knight | Yes | Yes |
| RR-1194 | 2025-10-20 | mon\_sens.c | MON | A-5/1  Code complies with LLR | B. Olson | J. Hughes | Yes | Yes |
| RR-1203 | 2025-10-29 | SRD T4100-SRD-01 | MON | A-3/1  HLR comply with system requirements | B. Olson | J. West | Yes | Yes |
| RR-1239 | 2025-12-04 | SRD T4100-SRD-01 | MON | A-3/2  HLR accurate and consistent | B. Olson | J. West | Yes | Yes |
| RR-1260 | 2025-12-31 | SRD T4100-SRD-01 | MON | A-3/7  Algorithms accurate | B. Olson | W. Knight | Yes | Yes |
| RR-1279 | 2026-01-23 | mon\_warn.c | MON | A-5/1  Code complies with LLR | D. Carlson | J. Hughes | Yes | Yes |
| RR-1283 | 2026-01-26 | mon\_bit.c | MON | A-5/1  Code complies with LLR | B. Olson | W. Knight | Yes | Yes |
| RR-1294 | 2026-04-21 | mon\_limit.c | MON | A-5/1  Code complies with LLR | W. Knight | J. West | Yes | Yes |
| RR-1301 | 2026-04-23 | chan\_sel.c | MON | A-5/1  Code complies with LLR | B. Olson | W. Knight | Yes | Yes |
| RR-1302 | 2026-04-23 | chan\_sel.c | MON | A-5/2  Code complies with architecture | B. Olson | D. Carlson | No | Yes |
| RR-1311 | 2026-04-28 | SDD T4100-SDD-02 | MON | A-4/7  Algorithms accurate | B. Olson | W. Knight | Yes | Yes |
| RR-1321 | 2026-05-04 | SDD T4100-SDD-02 | MON | A-4/8  Architecture compatible with HLR | B. Olson | D. Carlson | No | Yes |
| RR-1326 | 2026-05-05 | chan\_health.c | MON | A-5/1  Code complies with LLR | D. Carlson | W. Knight | Yes | Yes |
| RR-1334 | 2026-05-06 | mon\_limit.c | MON | A-5/6  Code accurate and consistent | W. Knight | J. West | No | Yes |
| RR-1351 | 2026-05-15 | SDD T4100-SDD-02 | MON | A-4/1  LLR comply with HLR | B. Olson | W. Knight | Yes | Yes |
| RR-1352 | 2026-05-15 | SDD T4100-SDD-02 | MON | A-4/2  LLR accurate and consistent | B. Olson | J. Hughes | Yes | Yes |
| RR-1355 | 2026-05-15 | mon\_limit.c | MON | A-5/2  Code complies with architecture | W. Knight | J. West | No | Yes |
| RR-1357 | 2026-06-15 | HLR test coverage | MON | A-7/3  Test coverage of HLR | D. Carlson | J. West | No | Yes |
| RR-1361 | 2026-06-17 | Data and control coupling | MON | A-7/8  Data and control coupling | D. Carlson | B. Olson | Yes | Yes |
| RR-1368 | 2026-07-07 | Structural coverage, decision | MON | A-7/6  Decision coverage | D. Carlson | B. Olson | Yes | Yes |
| RR-1369 | 2026-07-07 | Structural coverage, statement | MON | A-7/7  Statement coverage | D. Carlson | B. Olson | Yes | Yes |
| RR-1182 | 2025-10-08 | mode\_logic.c | CTL | A-5/2  Code complies with architecture | J. Hughes | B. Olson | No | Yes |
| RR-1183 | 2025-10-08 | fact\_cal.c | CTL | A-5/1  Code complies with LLR | J. Hughes | D. Carlson | Yes | Yes |
| RR-1185 | 2025-10-14 | sched\_cruise.c | CTL | A-5/6  Code accurate and consistent | W. Knight | J. West | No | Yes |
| RR-1186 | 2025-10-14 | ditch.c | CTL | A-5/2  Code complies with architecture | W. Knight | B. Olson | No | Yes |
| RR-1187 | 2025-10-15 | sched\_cruise.c | CTL | A-5/2  Code complies with architecture | W. Knight | J. West | No | Yes |
| RR-1189 | 2025-10-16 | gnd\_depress.c | CTL | A-5/1  Code complies with LLR | J. Hughes | J. West | Yes | Yes |
| RR-1196 | 2025-10-21 | SDD T4100-SDD-02 | CTL | A-4/1  LLR comply with HLR | W. Knight | J. West | Yes | Yes |
| RR-1204 | 2025-10-30 | hi\_field.c | CTL | A-5/6  Code accurate and consistent | W. Knight | J. Hughes | No | Yes |
| RR-1205 | 2025-10-31 | dp\_limit.c | CTL | A-5/6  Code accurate and consistent | W. Knight | J. Hughes | No | Yes |
| RR-1208 | 2025-11-04 | SDD T4100-SDD-02 | CTL | A-4/8  Architecture compatible with HLR | W. Knight | D. Carlson | No | Yes |
| RR-1213 | 2025-11-11 | gnd\_depress.c | CTL | A-5/2  Code complies with architecture | J. Hughes | B. Olson | No | Yes |
| RR-1215 | 2025-11-13 | SRD T4100-SRD-01 | CTL | A-3/1  HLR comply with system requirements | J. West | B. Olson | Yes | Yes |
| RR-1226 | 2025-11-21 | sched\_climb.c | CTL | A-5/2  Code complies with architecture | W. Knight | J. Hughes | No | Yes |
| RR-1229 | 2025-11-25 | sens\_valid.c | CTL | A-5/6  Code accurate and consistent | W. Knight | J. Hughes | No | Yes |

… (95 more rows in the original file)

**Sheet: W6 Robustness**

| W6  Low-level requirements whose robustness rests on Absolve alone |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: file 04, sheet LLR, "Robustness shown by" = Analysis (Absolve). None of the 26 has a test case of category Robustness. |   |   |   |   |   |
| LLR | Partition | Unit | Traces to | Requirement | Normal-range test case held |
| LLR-0002 | CTL | ca\_filter.c | HLR-007 | ca\_filter.c shall round the filter output to the nearest 1 ft before writing g\_cab\_alt\_filt. | TC-0202 |
| LLR-0004 | CTL | ca\_filter.c | HLR-006 | ca\_filter.c shall compute filt = filt + (raw - filt) \* DT / (TAU + DT) with TAU = K\_CA\_TAU. | TC-0205 |
| LLR-0008 | CTL | sens\_valid.c | HLR-001 | sens\_valid.c shall convert p\_cab to cabin altitude by linear interpolation in the 64-point ISA table. | TC-0209 |
| LLR-0010 | CTL | sens\_valid.c | HLR-034 | sens\_valid.c shall compute g\_dp = (p\_cab - p\_stat) in 0.01 psid. | TC-0211 |
| LLR-0016 | CTL | sens\_valid.c | HLR-001 | sens\_valid.c shall index the ISA table with a clamped index of 0 to 62. | TC-0221 |
| LLR-0036 | CTL | sched\_climb.c | HLR-012 | sched\_climb.c shall divide remaining cabin climb by remaining aircraft climb time, floor 1 s. | TC-0256 |
| LLR-0038 | CTL | sched\_climb.c | HLR-012 | sched\_climb.c shall interpolate the climb schedule table by aircraft altitude. | TC-0259 |
| LLR-0050 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall compute the cruise target from planned cruise level by table interpolation. | TC-0277 |
| LLR-0051 | CTL | sched\_cruise.c | HLR-016 | sched\_cruise.c shall limit the integrator term to ± 150 ft. | TC-0278 |
| LLR-0055 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall clamp time to go to 0 to 7,200 s. | TC-0285 |
| LLR-0059 | CTL | sched\_desc.c | HLR-019 | sched\_desc.c shall compute descent rate as (cabin altitude - target) / time to go, floor 30 s. | TC-0290 |
| LLR-0068 | CTL | rate\_limit.c | HLR-027 | rate\_limit.c shall compute cabin rate as the 1 s difference of g\_cab\_alt\_filt, scaled to slfpm. | TC-0303 |
| LLR-0073 | CTL | dp\_limit.c | HLR-031 | dp\_limit.c shall saturate proportional relief at 0 to 60 degrees. | TC-0310 |
| LLR-0074 | CTL | dp\_limit.c | HLR-031 | dp\_limit.c shall compute proportional relief = (g\_dp - DP\_POS\_MAX) \* K\_DP\_P. | TC-0311 |
| LLR-0081 | CTL | ofv\_cmd.c | HLR-022 | ofv\_cmd.c shall sum target, trim and override terms in 32-bit fixed point. | TC-0323 |
| LLR-0091 | CTL | gnd\_depress.c | HLR-035 | gnd\_depress.c shall compute depressurisation rate from residual differential pressure. | TC-0340 |
| LLR-0104 | CTL | chan\_out.c | HLR-024 | chan\_out.c shall convert g\_ofv\_cmd to a PWM count of 0 to 4,095. | TC-0358 |
| LLR-0128 | MON | mon\_sens.c | HLR-083 | mon\_sens.c shall convert the MON transducer count to cabin altitude. | TC-0370 |
| LLR-0129 | MON | mon\_sens.c | HLR-083 | mon\_sens.c shall average four samples per 20 ms frame. | TC-0371 |
| LLR-0131 | MON | mon\_warn.c | HLR-088 | mon\_warn.c shall compute MON cabin rate over a 1 s window. | TC-0374 |
| LLR-0159 | MON | chan\_health.c | HLR-091 | chan\_health.c shall compute ca\_diff as the absolute difference of CTL and MON cabin altitude. | TC-0415 |
| LLR-0161 | MON | chan\_health.c | HLR-090 | chan\_health.c shall compute pos\_err as the absolute difference of command and feedback in 0.1 degree. | TC-0417 |
| LLR-0163 | MON | disp\_out.c | HLR-102 | disp\_out.c shall scale g\_dp to a 0.1 psid LSB. | TC-0420 |
| LLR-0166 | MON | disp\_out.c | HLR-101 | disp\_out.c shall scale g\_cab\_rate to a 50 slfpm LSB for label 216. | TC-0424 |
| LLR-0167 | MON | disp\_out.c | HLR-100 | disp\_out.c shall scale g\_cab\_alt\_filt to a 50 ft LSB for label 215. | TC-0425 |
| LLR-0170 | MON | mon\_bit.c | HLR-109 | mon\_bit.c shall check program memory in 512-byte blocks. | TC-0429 |
| Total | CTL | MON |   | Robustness route, all 160 applicable low-level requirements |   |
| 26 | 17 | 9 |   | Analysis (Absolve): listed above |   |
| 78 | 55 | 23 |   | Test: one or more Robustness test cases held for each |   |
| 56 | 33 | 23 |   | n/a: no reason recorded in the package |   |

**Sheet: W7 PDI files**

| W7  Parameter files: CRC and word-by-word decode |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: file 08. Word n starts at offset 0010 + 2n (hex), most significant byte first. Shaded rows differ between the two files. CRC-32 (IEEE 802.3) computed over all 80 bytes. |   |   |   |   |   |   |
|   | File | Listed CRC | Computed CRC | Match |   |   |
|   | T4100-PDI-101 Rev B | 07B75118 | 07B75118 | Yes |   |   |
|   | T4100-PDI-102 Rev A | 4471F756 | 4471F756 | Yes |   |   |
| Word | Meaning (from the word map) | -101 hex | -101 decimal | -102 hex | -102 decimal | Reading |
| 0 | unit family code | 4100 | 16640 | 4100 | 16640 | - |
| 1 | file format revision | 0102 | 258 | 0101 | 257 | Differs between the files. Not explained in the package. |
| 2 | aircraft type code | 0017 | 23 | 0017 | 23 | - |
| 3 | factory word | 0024 | 36 | 0024 | 36 | Bits 2 and 5 set. FCAL\_EN, bit 9, = 0 in both files: fact\_cal.c is deactivated. |
| 4 | power-up delay, ms | 0BB8 | 3000 | 0BB8 | 3000 | - |
| 5 | cold-start BIT window, 0.1 s | 0168 | 360 | 0168 | 360 | 36.0 s in the units given. HLR-106 limits power-up BIT to 8 s. The package does not say whether the two are the same quantity (Gaps O-04). |
| 6 | maximum transfers/flight | 0003 | 3 | 0003 | 3 | - |
| 7 | option word B | 00C1 | 193 | 00D1 | 209 | -101: bits 0, 6, 7 set; HFM\_EN, bit 4, = 0. -102: bits 0, 4, 6, 7 set; HFM\_EN = 1: hi\_field.c is active. |
| 8 | DP\_POS\_MAX, 0.01 psid | 035C | 860 | 035C | 860 | 8.60 psid; agrees with HLR-031. |
| 9 | DP warning, 0.001 bar x10 | 0865 | 2149 | 0865 | 2149 | 2149 does not convert to the 8.65 psid of HLR-032 in the units printed. The hex digits read 0865 (Gaps O-04). |
| 10 | \|DP\_NEG\_MAX\|, 0.01 psid | 0019 | 25 | 0019 | 25 | - |
| 11 | rate limit up, slfpm | 01F4 | 500 | 01F4 | 500 | - |
| 12 | rate limit down, slfpm | 015E | 350 | 015E | 350 | 350 slfpm; agrees with HLR-028. |
| 13 | warning setpoint, ft | 2710 | 10000 | 2710 | 10000 | Agrees with HLR-080. |
| 14 | warning clear, ft | 251C | 9500 | 251C | 9500 | - |
| 15 | limit closure, ft | 38A4 | 14500 | 38A4 | 14500 | Agrees with HLR-071. |
| 16 | limit reset, ft | 34BC | 13500 | 34BC | 13500 | Agrees with HLR-074. |
| 17 | cruise cabin altitude max, ft | 1E78 | 7800 | 1E78 | 7800 | - |
| 18 | take-off gate, 0.1 deg | 00DC | 220 | 00DC | 220 | - |
| 19 | full-open delay, s | 003C | 60 | 003C | 60 | - |
| 20 | landing elevation max, ft | 1F40 | 8000 | 3520 | 13600 | 8,000 ft and 13,600 ft; agrees with SSA section 1. |
| 21 | HF warning setpoint max, ft | 0000 | 0 | 36B0 | 14000 | -102: 14,000 ft; agrees with HLR-053. |
| 22 | HF climb lead time, min | 0000 | 0 | 0014 | 20 | -102: 20 min; agrees with HLR-052. |
| 23 | excessive rate, slfpm | 07D0 | 2000 | 07D0 | 2000 | - |
| 24 | position miscompare, ms | 01F4 | 500 | 01F4 | 500 | - |
| 25 | cabin alt miscompare, ft | 0258 | 600 | 0258 | 600 | - |
| 26 | cabin alt miscompare, ms | 0BB8 | 3000 | 0BB8 | 3000 | - |
| 27 | self-test fail count | 0003 | 3 | 0003 | 3 | - |
| 28 | frame stall, ms | 0028 | 40 | 0028 | 40 | - |
| 29 | spare | 0000 | 0 | 0000 | 0 | - |
| 30 | spare | 0000 | 0 | 0000 | 0 | - |
| 31 | end marker | A55A | 42330 | A55A | 42330 | - |

**Sheet: W8 Cabin alt chain**

| W8  PR-0412 and PR-0437: one bus transfer removes the warning and the limit closure |   |   |   |
|---|---|---|---|
| Steps 1 to 8 are taken from the records cited. Step 9 is the conclusion. The combination has not been tested: TC-0070 interrupts MON power only, and TC-0069 (28 VDC interruption of 50, 120 and 200 ms) checks the restart, not the warning. |   |   |   |
| Step | Event | What the package records | Evidence |
| 1 | 28 VDC essential bus is transferred | Supply to both partitions is interrupted for 60 to 120 ms. It can occur in any flight phase and is a normal operating event. | 02: SA-05 |
| 2 | CTL altitude freezes and stays VALID | The CTL transducer re-initialises. Until it recovers, sens\_valid.c repeats the last cabin altitude in g\_cab\_alt\_raw and leaves g\_cab\_alt\_sts at VALID. Longest time seen: 90 s. | 09: PR-0412 (endurance run 30466) |
| 3 | MON restarts and tests its own transducer | An interruption of 50 to 200 ms causes a MON warm restart. The transducer self-test takes 75 s. | 04: HLR-085, LLR-0123. 09: PR-0437 |
| 4 | MON takes the frozen CTL value | During self-test, src\_ctl is TRUE when g\_cab\_alt\_sts is VALID, and mon\_sens.c loads g\_mon\_cab\_alt from g\_cab\_alt\_raw. | 04: LLR-0130; data dictionary rows g\_cab\_alt\_raw and g\_mon\_cab\_alt. 07: MON\_SENS-D02 |
| 5 | Warning (F-05) uses the frozen value | mon\_warn.c reads g\_mon\_cab\_alt. A rising cabin altitude does not reach the 10,000 ft setpoint. HLR-086 (warning available after a warm restart) is not met. | 04: LLR-0132, HLR-080, HLR-086 |
| 6 | Limit closure (F-04) uses the frozen value | mon\_limit.c uses g\_mon\_cab\_alt as its only altitude source. HLR-073 (a transducer other than the one used for automatic control) is not met. Before CR-118 this function was in CTL. | 04: LLR-0142, LLR-0144, HLR-073. 10: section 2, CR-118 |
| 7 | Automatic control (F-01) uses the frozen value | ca\_filter.c reads g\_cab\_alt\_raw. Cabin rate is also computed from the filtered value (LLR-0068), so it reads zero while the value is frozen. The statement in PR-0412 that the rate limit bounds the error is therefore not shown. | 04: LLR-0068; data dictionary rows g\_cab\_alt\_raw and g\_cab\_alt\_filt. 09: PR-0412 |
| 8 | Nothing warns the crew | CAB PRESS MON is posted only when no source is available (LLR-0126). The CTL/MON miscompare compares the value with itself. | 04: LLR-0126, LLR-0159, LLR-0162. 09: PR-0437 |
| 9 | Result | For up to 75 s after each transfer, F-01, F-04 and F-05 depend on one frozen value. SA-03 says no event may do this. Loss of F-04 with cabin altitude above 14,500 ft is FC-04, Catastrophic. | 02: SA-03, FC-04, note 1 |
| Correction assumed in the plan |   |   |   |
| - | Change mon\_sens.c only: remove the CTL substitute (LLR-0130) and let MON use its own transducer from the warm restart (LLR-0123), in all flight phases. This restores SA-03, HLR-073 and HLR-086. |   |   |
| - | Removing the substitute alone is not enough. MON would then have no altitude for the 75 s self-test, and warning and limit closure would still be unavailable. |   |   |
| - | Correcting sens\_valid.c alone (PR-0412) is not enough either. MON would lose its substitute source and have none for 75 s, and the dependence on CTL data would remain. |   |   |
| - | The package does not show that the MON transducer gives valid data immediately after a power interruption. If it does not, the change is larger than one unit and the dates in P2 do not hold. |   |   |
| - | PR-0412 stays open in the plan. With mon\_sens.c corrected, F-04 and F-05 no longer depend on the frozen value, but F-01 still does. Brantwood system safety must decide whether that can be accepted. |   |   |

**Sheet: W9 Option H**

| W9  Option H (high-field landing): requirements that apply to T4100-PDI-102 and have no test case |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: file 04, sheets HLR and LLR, Option = Option H. F-08 is Hazardous, FDAL B; the code is in CTL, Level A. |   |   |   |   |   |
| Requirement | Level | Unit | Text | Test cases held | Robustness entry |
| HLR-050 | High | hi\_field.c | When high-field mode is enabled, CTL shall accept a landing field elevation of up to 13,600 ft. | 0 | - |
| HLR-051 | High | hi\_field.c | When high-field mode is enabled and the landing field elevation is above 8,000 ft, CTL shall arm high-field mode on entering DESCENT. | 0 | - |
| HLR-052 | High | hi\_field.c; sched\_desc.c | In high-field mode, CTL shall schedule cabin altitude to landing field elevation no earlier than 20 minutes before planned touchdown. | 0 | - |
| HLR-053 | High | hi\_field.c; mon\_warn.c | In high-field mode, the cabin altitude warning setpoint shall be raised to landing field elevation plus 1,000 ft, not above 14,000 ft. | 0 | - |
| HLR-054 | High | hi\_field.c | CTL shall cancel high-field mode and restore the 10,000 ft warning setpoint when the aircraft climbs through 25,000 ft. | 0 | - |
| HLR-055 | High | hi\_field.c | CTL shall announce HI FIELD on the cabin pressure synoptic while high-field mode is active. | 0 | - |
| LLR-0106 | Low | hi\_field.c | hi\_field.c shall set hf\_arm TRUE when hfm\_en AND g\_land\_elev &gt; 8000 AND g\_flt\_phase == DESCENT, and FALSE otherwise. | 0 | n/a |
| LLR-0107 | Low | hi\_field.c | hi\_field.c shall read hfm\_en from parameter word 07 bit 4 at power-up. | 0 | n/a |
| LLR-0108 | Low | hi\_field.c | hi\_field.c shall restore the default setpoint in the frame in which hf\_cancel is TRUE. | 0 | n/a |
| LLR-0109 | Low | hi\_field.c | hi\_field.c shall compute the start of cabin climb from FMS time to go. | 0 | n/a |
| LLR-0110 | Low | hi\_field.c | hi\_field.c shall write the raised setpoint to MON through g\_hf\_active and g\_hf\_sp. | 0 | n/a |
| LLR-0111 | Low | hi\_field.c | hi\_field.c shall compute the raised warning setpoint as g\_land\_elev plus 1,000 ft, clipped at 14,000 ft. | 0 | n/a |
| LLR-0112 | Low | hi\_field.c | hi\_field.c shall limit accepted landing elevation to HF\_ELEV\_MAX when hfm\_en is TRUE. | 0 | n/a |
| LLR-0113 | Low | hi\_field.c | hi\_field.c shall set hf\_sched\_on TRUE when g\_hf\_active AND tgo &lt; HF\_TGO, and FALSE otherwise. | 0 | n/a |
| LLR-0114 | Low | hi\_field.c | hi\_field.c shall set the HI FIELD status bit. | 0 | n/a |
| LLR-0115 | Low | hi\_field.c | hi\_field.c shall set hf\_cancel TRUE when g\_hf\_active AND (g\_ac\_alt &gt; 25000 OR hfm\_drop), and FALSE otherwise. | 0 | n/a |
| HI\_FIELD-D01 | Decision | hi\_field.c | MC/DC applies: hfm\_en &amp;&amp; g\_land\_elev &gt; 8000 &amp;&amp; g\_flt\_phase == DESCENT | 0 | no vector logged |
| HI\_FIELD-D02 | Decision | hi\_field.c | MC/DC applies: g\_hf\_active &amp;&amp; (g\_ac\_alt &gt; 25000 \|\| hfm\_drop) | 0 | no vector logged |
| HI\_FIELD-D03 | Decision | hi\_field.c | MC/DC applies: g\_hf\_active &amp;&amp; tgo &lt; HF\_TGO | 0 | no vector logged |

**Sheet: P1 Effort**

| P1  Effort, from the rates in file 12 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hours = quantity x rate. Development staff are not drawn from these hours (file 12, sheets Rates and Elapsed times). |   |   |   |   |   |   |   |   |
| A.  -101 only: OFP with the PR-0437 correction (called 2.3.2 here), T4100-PDI-101, MON at Level A |   |   |   |   |   |   |   |   |
| Ref | Work | Quantity | Unit | Staff h each | Rig h each | Staff h | Rig h | Basis |
| A1 | PSAC Rev E: F-04 in MON, MON Level A, Absolve limited to review aid | 1 | revision | 24 | 0 | 24 | 0 | SAS-05, 08, 31, 44. PSAC 6.1. |
| A2 | Change impact analysis, configuration index and SAS update | 1 | release | 30 | 0 | 30 | 0 | Impact analysis by data flow (SAS-16). |
| A3 | Repeat test cases: CTL units that read changed data | 36 | test case | 0.6 | 0.5 | 21.6 | 18 | W4: 13 sched\_climb.c, 10 sched\_cruise.c, 13 gnd\_depress.c. These can run on 2.3.1 before the new build. |
| A4 | Repeat test cases: MON, on the new build | 79 | test case | 0.6 | 0.5 | 47.4 | 39.5 | 83 test cases have mon\_sens.c, or a reader of its outputs (mon\_warn.c, mon\_limit.c, chan\_health.c, disp\_out.c), under test. This includes the 14 disp\_out.c cases in W4. Less four replaced by A5 and A6: TC-0070, 0362, 0372, 0373. |
| A5 | New test: bus transfer with both partitions interrupted, warning and limit closure checked | 1 | HLR | 14 | 2 | 14 | 2 | HLR-086, with HLR-073 checked in the same test case. Replaces TC-0070. |
| A6a | New low-level tests, normal range: LLR-0123, LLR-0130 as revised | 2 | LLR | 8 | 1 | 16 | 2 | W8, correction. |
| A6b | New low-level robustness test: LLR-0130 as revised | 1 | LLR | 5 | 0.75 | 5 | 0.75 | LLR-0130 is marked Test in TRC-04. |
| A7 | Close CTL MC/DC with requirements-based tests | 5 | decision | 9 | 1 | 45 | 5 | W2: MODE\_LOGIC-D02, D07; DP\_LIMIT-D02; OFV\_CMD-D02, D04. |
| A8 | Close MON MC/DC with requirements-based tests | 6 | decision | 9 | 1 | 54 | 6 | W2: MON\_SENS-D03; MON\_WARN-D04; CHAN\_SEL-D01, D03; CHAN\_HEALTH-D02; MON\_BIT-D02. |
| A9a | Robustness test cases, CTL | 17 | LLR | 5 | 0.75 | 85 | 12.75 | W6. TQL-4 for Absolve is the alternative: 70 working days, see P2. |
| A9b | Robustness test cases, MON | 9 | LLR | 5 | 0.75 | 45 | 6.75 | W6. |
| A10 | Independent re-review of MON records | 17 | record | 5 | 0 | 85 | 0 | W5: the 17 records where the reviewer is the author. |

… (the rest is in the original file)
