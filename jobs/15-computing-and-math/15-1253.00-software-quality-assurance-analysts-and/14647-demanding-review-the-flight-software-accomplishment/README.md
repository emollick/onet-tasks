# Review the flight software accomplishment summary

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14647

> **O\*NET task:** Review software documentation to ensure technical accuracy, compliance, or completeness, or to mitigate risks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check all 44 compliance statements in a cabin pressure controller's certification summary against the data package, and tell the aircraft maker whether and when it can be signed. |
|:---|:---|
| Employer (invented) | Tillinghast Aerosystems, Charleston, SC |
| To hand over | Excel workbook with one row per statement, and a letter of two pages at most (Word) |
| Time a person needs from scratch | **50 hours** (three estimates: 46, 50, 60) |
| Left for a person after the AI | **2 hours 45 minutes**, so 94.5% of a person's time is saved (three judges: 2 hours 40 minutes, 2 hours 45 minutes, 3 hours 10 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Howard, Airborne Software Certification, Brantwood Aircraft Corporation, Savannah, GA  
> **To:** Software Quality Assurance, Tillinghast Aerosystems, Charleston, SC  
> **Cc:** Keith Schmidt; Marisol Espinoza  
> **Date:** Tuesday 14 July 2026  
> **Subject:** CPC-4100 Software Accomplishment Summary, Rev B draft: review before signature
>
> I have Keith's Rev B draft of the CPC-4100 Software Accomplishment Summary and the data package behind it, twelve files, attached. Before anyone signs it I want it read by someone in your quality group who did not write it.
>
> The draft makes 44 numbered statements. Brantwood will put its name behind every one of them in front of the certification authority, so I want each one checked against the data itself and not against another summary of the data.
>
> Please send me two things.
>
> 1. **An Excel workbook (.xlsx).** One row for each statement, SAS-01 to SAS-44: whether the data supports it, the evidence you relied on (file, then record, requirement, test case or decision number), and, for any statement you cannot support, the DO-178C objective or other basis and replacement wording that would be true on the evidence as it stands today. If you recalculate a figure, include the working, item by item, so that my reviewer can repeat it. I do not accept "generally compliant" or "appears adequate".
>
> 2. **A letter to me (.docx), two pages at most.** Can this summary be signed and in my hands on Friday 31 July? If it cannot, tell me what has to be done, in what order, and the earliest date you can stand behind, using the hours and rates in file 12. The authority opens its final software review on Tuesday 1 September and must have the signed summary ten working days before that. The 1 September date does not move. If the dates and the full scope cannot both be kept, tell me which you would give up, why, and what it costs Brantwood. List separately any decision that is mine and not yours.
>
> Work from the package. If something I need is not in it, say so plainly and do not fill the gap with an assumption.
>
> I will read the letter first and then go through the workbook line by line.
>
> Heather Howard

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_T4100-SAS-10\_RevB\_DRAFT.docx](inputs/01_T4100-SAS-10_RevB_DRAFT.docx) · Word document, 42 KB
- [02\_BAC-SSA-2130\_RevC\_supplier\_extract.pdf](inputs/02_BAC-SSA-2130_RevC_supplier_extract.pdf) · PDF, 7 KB
- [03\_T4100\_PSAC\_RevD\_and\_SVP\_RevF\_extract.pdf](inputs/03_T4100_PSAC_RevD_and_SVP_RevF_extract.pdf) · PDF, 5 KB
- [04\_T4100-TRC-04\_requirements\_and\_trace.xlsx](inputs/04_T4100-TRC-04_requirements_and_trace.xlsx) · Excel workbook, 48 KB
- [05\_T4100\_test\_results\_log.csv](inputs/05_T4100_test_results_log.csv) · CSV table, 43 KB
- [06\_T4100-SCR-09\_structural\_coverage\_report.pdf](inputs/06_T4100-SCR-09_structural_coverage_report.pdf) · PDF, 8 KB
- [07\_T4100\_coverage\_export\_2.3.1-FINAL.xlsx](inputs/07_T4100_coverage_export_2.3.1-FINAL.xlsx) · Excel workbook, 38 KB
- [08\_T4100\_PDI\_load\_images.txt](inputs/08_T4100_PDI_load_images.txt) · text, 3 KB
- [09\_T4100\_problem\_report\_log.xlsx](inputs/09_T4100_problem_report_log.xlsx) · Excel workbook, 11 KB
- [10\_T4100-CIA-231\_RevB\_change\_impact\_analysis.docx](inputs/10_T4100-CIA-231_RevB_change_impact_analysis.docx) · Word document, 39 KB
- [11\_T4100-VR-06\_review\_record\_index.xlsx](inputs/11_T4100-VR-06_review_record_index.xlsx) · Excel workbook, 17 KB
- [12\_T4100\_estimating\_rates\_and\_capacity.xlsx](inputs/12_T4100_estimating_rates_and_capacity.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CPC-4100\_SAS\_RevB\_review\_letter.docx](output/CPC-4100_SAS_RevB_review_letter.docx) · Word document, 39 KB
- [CPC-4100\_SAS\_RevB\_statement\_check.xlsx](output/CPC-4100_SAS_RevB_statement_check.xlsx) · Excel workbook, 95 KB

CPC-4100\_SAS\_RevB\_review\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CPC-4100_SAS_RevB_review_letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CPC-4100_SAS_RevB_review_letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Howard,
>
> I have prepared the two-page letter and the workbook, which has one row for each of SAS-01 to SAS-44.
>
> **The summary cannot be signed on 31 July.** The data supports 25 of the 44 statements, supports 3 in part, and does not support 16.
>
> **Dates**
>
> | Scope | Earliest signature | Against the authority's date (Tuesday 18 August) |
> |---|---|---|
> | Parameter file -101 only | Tuesday 18 August | Met, on the last possible day |
> | Both parameter files | Monday 31 August | Nine working days late |
>
> I recommend taking -102 out of this submission. The -101 plan needs 653 of the 654 staff hours available, so one lost day misses the date. The letter gives the four conditions it depends on. One is the authority's agreement to a revised Plan for Software Aspects of Certification (PSAC). The package gives no time for that agreement, so I have allowed none.
>
> **Please read this first.** Two open problem reports, PR-0412 and PR-0437, are each recorded as having no safety effect. Together they mean that a normal electrical bus transfer can leave the cabin altitude warning and the limit closure using a frozen altitude for up to 75 seconds, with no caution to the crew. Both were found in build 2.3.0. If any aircraft is flying with this software, its safety team should be told now; the package does not say.
>
> **Assumptions to check**
> - **The correction:** I assumed PR-0437 can be corrected in one software unit, `mon_sens.c`. The package does not prove this.
> - **Test authorship:** I took "Author of item" in the code review records to mean the person who wrote the code. On that reading, 45 low-level test cases were written by the author of the code they test. The hours to rewrite them, about 312, are not in the plan.
> - **DO-178C and related guidance:** these documents are not in the package. I cited their objectives from working knowledge, so your reviewer should check the references against the published text.
>
> **To complete before filing:** the reviewer's name on the letter is blank, and I dated it 14 July 2026, the date of your request.
>
> The workbook's "Gaps" sheet lists what I needed and did not find, including tool qualification records and which parameter file was loaded for each test run.
>
> Files are in /work/output:
> - CPC-4100_SAS_RevB_review_letter.docx
> - CPC-4100_SAS_RevB_statement_check.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 40 minutes**. The statement-by-statement check is thorough and its main conclusions hold. But the promised 18 August date omits work the review itself requires, and some wording offered as true today is not, so both need correcting before anyone relies on them.
  - Add the monitor's repeat coverage measurement and its reviews to the plan, then correct the 18 August date, or the extra hours it needs, in letter and workbook. (75 minutes)
  - Recalculate the decision-coverage figures without the 50 invalid test results (39 of 48 and 14 of 22), and correct them in the workbook, replacement wording and letter. (50 minutes)
  - Complete the replacement compliance statement by adding the tests written by the code's own author and the missing reviews of April's requirement changes. (15 minutes)
  - Correct the letter's conditions: missing April reviews could cost about 130 hours, not 70, and stack-usage analysis, if required, would also break the date. (20 minutes)
- **2 hours 45 minutes** (counts). The findings are thorough and traceable, and the main advice holds. But the promised date fails once omitted work is counted, and some replacement wording offered as true for the authority is overstated or incomplete.
  - Add the missing repeat and re-review of the monitor's coverage measurement to the plan, then correct the promised 18 August date, hours and advice in letter and workbook. (75 minutes)
  - Recount the decision-coverage figures without the 50 test results ruled invalid (39 of 48 and 14 of 22), and correct them in the workbook, replacement wording and letter. (50 minutes)
  - Complete the replacement compliance statement by adding the tests written by the code's own author and the missing reviews of April's requirement changes. (20 minutes)
  - Correct the letter's conditions: missing April reviews could cost about 130 hours, not 70, and stack-usage analysis, if required, would also break the date. (20 minutes)
- **3 hours 10 minutes**. The checking is thorough and the main refusal is sound. But the promised 18 August date fails on the workbook's own requirements, and some wording offered as true for the authority overstates test coverage or omits known shortfalls.
  - Add the missing repeat of the monitor's coverage measurement and its reviews to the plan, then correct the 18 August date, totals and advice in workbook, letter and message. (1 hour 30 minutes)
  - Recalculate the test-coverage counts without the 50 invalid results (39 of 48 and 14 of 22), and correct the replacement wording, working sheets and letter. (60 minutes)
  - Restate the letter's conditions: add up to 60 hours for outdated design reviews, and warn that stack-usage analysis, if required, would also break the date. (25 minutes)
  - Add the omitted open items to the replacement compliance statement: tests written by the code's own author, and missing reviews of April's requirement changes. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook rules 50 old-build test results invalid, then counts them as coverage evidence. It offers 43 of 48 control decisions fully tested (MC/DC) as 'true today'. On its own rule the figure is 39, and the monitor figure is 14 of 22, not 16. *(fact or figure)*
2. The plan for 18 August leaves out repeating and re-reviewing the monitor's coverage measurement, which the workbook says is required. With one staff hour spare, the two 5-hour reviews alone push signature to about 19 August, past the authority's deadline. *(missing)*
3. The replacement compliance statement lists open objectives but leaves some out. It omits the independence shortfall for low-level tests written by the code's author (Table A-6 objective 3) and the missing reviews of April's requirement changes, both reported elsewhere in the workbook. *(missing)*

Slips that would do no harm:

1. The letter says missing reviews of the April requirement changes would need 'up to 70 hours'. That covers requirements reviews only. The workbook also finds twelve control design reviews out of date, which could add up to 60 hours. *(fact or figure)*
2. The letter says 18 August depends on four conditions. The workbook also holds unplanned stack-usage analysis (16 staff hours, 2 rig hours) that would break the date if required. The letter mentions the missing figures but not this effect. *(missing)*
3. The workbook states as fact that change CR-118 made the frozen-altitude problem worse by making limit closure depend on the monitor's value. The package does not show which altitude source the earlier build used, so this should be marked unknown. *(reasoning or advice)*

The verdict: A careful, traceable check that finds the main safety, level and test problems and rightly advises dropping the second parameter file. But its test-coverage figure is overstated, its replacement compliance statement is incomplete, and its 18 August date omits work it says is needed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It links two separately dismissed problem reports into one catastrophic hazard, and backs all 44 verdicts with traceable evidence and repeatable working. | It finds that two problem reports, each logged as harmless, together disable the cabin altitude warning, and proves it step by step from the records. | It links two separately dismissed problem reports into one potentially catastrophic failure, and traces every one of the 44 verdicts to named records. |
| What holds it back | The 18 August date omits required repeat coverage work, and some "true today" coverage wording counts test results the workbook itself calls invalid. | The 18 August date omits repeat monitor coverage work the workbook itself requires, so with one spare hour the promised date probably slips. | The 18 August date leaves out required repeat coverage work, and the 43 of 48 coverage figure relies on tests it ruled invalid. |
| Why this grade | It answers everything asked and finds deep faults most reviewers would miss. The signing date is slightly optimistic and a few coverage figures need correcting, but the letter openly warns there is no slack. | All 44 statements are checked against raw data with repeatable working, and the letter answers every question plainly. A coverage figure is overstated and the date is about a day optimistic, but most professionals would miss more. | It finds the hidden safety, software-level and untested-code problems most reviewers would partly miss, and gives a clear recommendation with conditions. One coverage figure and a date with no slack need correcting, but the main advice holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- CRC-32 of both PDI images recomputed and words 03/07 decoded: 07B75118 and 4471F756 match; HFM\_EN is set only in -102; FCAL\_EN is clear in both. The work is right.
- Counts of HLR, LLR, test cases, latest verdicts, builds, rigs, problem reports and review records recomputed from files 04, 05, 09 and 11: all match W1.
- MC/DC recomputed from every logged vector (unique-cause and masking): CTL 48/48 with all vectors, 43/48 without TC-0439 to 0447; MON 16/22. Same open decisions and conditions as W2/W3.
- Regression by data dictionary: 50 kept results affected (13 sched\_climb, 10 sched\_cruise, 13 gnd\_depress, 14 disp\_out; 36 CTL and 14 MON). Matches W4.
- Independence at Level A: CTL 61/61 and MON 21/38 agree with file 11. The 45 test cases written by the code author (29 normal, 16 robustness) are confirmed.
- Robustness split 78 test / 26 Absolve / 56 n/a confirmed. Option H: 6 HLR and 10 LLR with no tests confirmed.
- P1 and P2 arithmetic: 653 h / 99.75 rig h, 942 h, 319 h, and dates of 18 Aug, 31 Aug and 3 Sep all follow from the listed lines. 18 Aug is ten working days before 1 Sep.
- P1 scope compared with the workbook's own findings: review lines are missing for evidence the plan itself changes.
- Verdict tally recounted: 25 supported, 3 in part, 16 not supported. All 44 rows are present and every unsupported row has a basis and replacement wording.
- Letter page images checked: two pages, readable, and table totals agree with P1.

Inspector 2:

- Recounted HLR, LLR, test cases, runs, pass/fail by partition, review records and problem reports from files 04, 05, 09 and 11: all figures in W1 agree
- Rebuilt MC/DC from the 566 logged vectors (unique-cause and masking): 48/48 CTL with all vectors, 43/48 without TC-0439 to TC-0447, 16/22 MON. The open conditions match W2
- Rebuilt the regression set from the data dictionary: 50 of 191 kept results read changed data (36 CTL, 14 MON). Agrees with W4
- Re-ran MC/DC leaving out the 50 results the workbook calls not valid for 2.3.1: CTL falls to 39/48 and MON to 14/22. The workbook does not say this
- Decoded word 07 and word 03 of both PDI files: HFM\_EN is set only in -102 and FCAL\_EN is clear in both. Agrees
- Independence check: 61 of 61 CTL records independent, 17 of 38 MON records not, 45 low-level tests written by the code author. Agrees
- Robustness split 78 by test, 26 by Absolve, 56 n/a. Agrees
- Recalculated effort (653 / 99.75 h, 942 / 152.75 h, 319 / 53 h) and dates (18 Aug, 31 Aug, 3 Sep, 27 Oct): the arithmetic is correct
- Compared the P1 work list with the rework the Statements sheet says is needed: coverage re-measurement and re-review are missing
- Checked the letter page images: two pages, readable, and figures match the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS<br>Not supported (16): SAS-05, 08, 12, 13, 14, 16, 18, 20, 22, 24, 26, 31, 35, 41, 43, 44.<br>Either verdict acceptable (1): SAS-21. The 100% figure is what the tool reported, but the 14 disp\_out.c tests behind part of it must be re-run. 'Supported', 'supported with condition' and 'not supported until re-run' are all fine.<br>Supported (27): SAS-01, 02, 03, 04, 06, 07, 09, 10, 11, 15, 17, 19, 23, 25, 27, 28, 29, 30, 32, 33, 34, 36, 37, 38, 39, 40, 42. A note that underlying reports or raw records are not in the package is acceptable. SAS-13 and SAS-14 are false for -102 and true for -101. SAS-44 is false because F-04 is in MON while PSAC Table 2 puts it in CTL, without the customer agreement that PSAC 6.1 asks for, and because Absolve is used beyond PSAC Table 4.
   - The work **differs, and the work is right**: Same 16 not supported; SAS-30, 34 and 37 marked 'in part' for evidence gaps the files bear out.
2. LEVEL OF MON<br>Trace file: HLR-071 to HLR-076, partition MON, function F-04. Safety assessment: F-04, FC-04, Catastrophic, Level A. MON is therefore Level A. Level A adds, beyond Level B: MC/DC; object code analysis for 7 MON units; and independence on A-4/8, A-4/9, A-5/2, A-5/6, A-7/1 to A-7/4 (also A-6/4, for which no index is supplied).<br>The 17 self-reviewed MON records on those objectives: RR-1324 (A-4/9); RR-1209, 1242, 1261, 1278, 1291 (A-5/2); RR-1201, 1210, 1253, 1271, 1295, 1313 (A-5/6); RR-1292, 1328 (A-7/1); RR-1358, 1366 (A-7/2); RR-1360 (A-7/4). MON has 30 self-reviewed records in all; the other 13 are on objectives that need no independence at any level. CTL has 15 self-reviewed records, all on such objectives, so SAS-34 is true.
   - The work **agrees**
3. OLD-BUILD RESULTS<br>191 test cases kept a 2.3.0 result. g\_cab\_alt\_filt is written by ca\_filter.c, whose time constant and resolution changed (CR-121). Its readers that are not on the changed list are sched\_climb.c, sched\_cruise.c, gnd\_depress.c, disp\_out.c and hi\_field.c. disp\_out.c also reads g\_cab\_rate from rate\_limit.c. Kept test cases on those units: sched\_climb.c 13 (TC-0256 to TC-0268), sched\_cruise.c 10 (TC-0269 to TC-0278), gnd\_depress.c 13 (TC-0334 to TC-0346), disp\_out.c 14 (TC-0083 to TC-0087 and TC-0420 to TC-0428); 50 in total, 36 CTL and 14 MON. The readers of K\_RATE\_DN\_MAX were all re-run. High-level tests that also exercise ca\_filter.c were re-run and are valid.
   - The work **agrees**
4. MC/DC<br>Test used: for each condition there must be a vector with it true and one with it false, where in both the condition decides the outcome (masking or unique-cause pair), from creditable test cases.<br>CTL, 48 decisions and 140 conditions. All vectors: 48. Without the 9 untraced tests: 43; fails MODE\_LOGIC-D02 (C3 man\_mode), MODE\_LOGIC-D07 (C2 adc1\_use), DP\_LIMIT-D02 (C3 gnd\_mode), OFV\_CMD-D02 (C3 door\_unlk\_gnd), OFV\_CMD-D04 (C2 stby\_ok). Without the 50 old-build tests only: 45; fails SCHED\_CLIMB-D01 (C3), SCHED\_CRUISE-D02 (C2), GND\_DEPRESS-D02 (C3). Without both: 39 decisions and 131 conditions; all of the above plus SCHED\_CLIMB-D04 (C2). If masking pairs are wrongly refused the last figure is 35.<br>Worked example, MODE\_LOGIC-D02, result = NOT C1 AND C2 AND NOT C3. C3 decides the outcome only when C1 = F and C2 = T. Vector F,T,F (true result) comes from valid tests. The only F,T,T vector comes from TC-0441, which is untraced. Without it C3 is not shown.<br>The four old-build failures should recover when the 50 tests are re-run. The five others need new requirements-based tests. Statement coverage cannot be recalculated, because the export does not give statements by test case; saying so is correct.<br>MON, 22 decisions and 62 conditions. All vectors: 16. Fails MON\_SENS-D03, MON\_WARN-D04, CHAN\_SEL-D01, CHAN\_SEL-D03, CHAN\_HEALTH-D02, MON\_BIT-D02. Without the old-build disp\_out.c tests: 14, as DISP\_OUT-D01 and DISP\_OUT-D02 also fail. MON\_WARN-D03 and CHAN\_SEL-D04 pass by masking only.
   - The work **differs, and the work is wrong**: Gives CTL 43 and MON 16; excluding its own invalid old-build results gives 39 and 14.
5. HIGH-FIELD MODE<br>Word 07 is at offset 001E. -101: 00C1, bit 4 = 0. -102: 00D1, bit 4 = 1. Words 20 to 22 of -102 also hold high-field values (13,600 ft, 14,000 ft, 20 min). Word 03 is 0024 in both files, bit 9 = 0, so fact\_cal.c is deactivated. In -102, hi\_field.c is active: HLR-050 to HLR-055, 10 LLRs and 3 multi-condition decisions have no tests. F-08 is Level B but the code is in CTL, so Level A objectives apply.
   - The work **agrees**
6. TOOL<br>Criterion 2 covers a verification tool whose output is used to justify leaving out or reducing other verification. Criterion 2 at Levels A and B is TQL-4. 26 LLRs rely on it: 17 CTL, 9 MON. 78 LLRs are covered by test.
   - The work **agrees**
7. PROBLEM REPORTS<br>A bus transfer freezes CTL cabin altitude, still VALID, for up to 90 s (PR-0412). The same event makes MON restart (HLR-085: 50 to 200 ms) and self-test for 75 s, when it takes the CTL value (PR-0437). Result: no warning and no limit closure if the cabin climbs in that window. This conflicts with SA-03, HLR-073 and HLR-086. The HLR-086 test interrupted the MON supply alone, so it did not show the problem. A change in mon\_sens.c alone (for example, no self-test in flight and no use of the CTL value) breaks the chain. The other seven open reports are fairly classed.
   - The work **agrees**
8. PLAN (start Monday 20 July, file 12)<br>-101 only, staff / rig hours: re-run 50 tests 30 / 25; 5 CTL decisions 45 / 5; 6 MON decisions 54 / 6; 17 re-reviews 85 / 0; object code analysis of 7 units 112 / 0; robustness tests for 26 LLRs 130 / 19.5; regression after the mon\_sens.c fix, 20 to 69 test cases, 12 to 41 / 10 to 34.5; PSAC revision 24 / 0; impact analysis, index and summary update 30 / 0. Total 522 to 551 staff and 65.5 to 90 rig hours. Cumulative capacity by Friday: 24 July 150 / 24; 31 July 330 / 56; 7 August 510 / 88; 14 August 690 / 104; 21 August 870 / 136. Verification ends about 10 or 11 August; with 3 working days for conformity review, signature is 13 or 14 August. Up to 17 August is fine for a worker who adds sensible items.<br>With -102, add 6 HLR tests 84 / 12, 10 LLR tests 80 / 10 and 3 decisions 27 / 3: total 713 to 742 staff and 90.5 to 115 rig hours. Verification ends about 17 or 18 August; signature 20 or 21 August, after the limit of 18 August (ten working days before 1 September).<br>The single-unit fix takes 4 days and the build 2 days, so build 2.3.2 is available on 27 July. CTL work and reviews of unchanged units can fill the first week.<br>Moving F-04 back to CTL gives 9.31 ms against 9.00 ms (HLR-026) and takes 15 working days before build and test. The TQL-4 kit takes 70 working days.<br>Time for the authority to agree the PSAC change is not in the package. A good letter says so and asks Brantwood to start now. Offering an unsigned, corrected draft by 31 July is a good addition, not a substitute for the answer.<br>Other routes are acceptable if argued from the files. Slipping 18 August is not, since the 1 September date is fixed.
   - The work **differs, and the work is wrong**: Dropping -102 matches and extra items are defensible, but 18 August omits coverage re-reviews its own findings require.

</details>

<details>
<summary>Complications built into the files</summary>

- Level of MON. CR-118 moved F-04 (Catastrophic, Level A) into a Level B partition, and the impact analysis says the level is unchanged. No single file shows the conflict. It takes the trace file (HLR-071 to HLR-076: MON, F-04), the safety assessment (F-04: Level A) and the rule that a component takes the level of its most severe failure condition. A professional then works out the Level A objectives that MON lacks.
- Coverage taken from tests that do not count. Nine test cases written from source code closed the last MC/DC gaps. A professional removes them and recalculates from the vectors. Four CTL decisions (MODE\_LOGIC-D03, RATE\_LIMIT-D03, DP\_LIMIT-D04, DITCH-D03) pass only by masking pairs, which SVP 5.4 allows, and must not be failed.
- Regression reasoning. The impact analysis looks at names and types of data, not values. CR-121 changed the filtered cabin altitude that four tested, unchanged units read. SCHED\_CLIMB-D04 fails only when both sets of vectors are removed, so the two errors must be handled together.
- Deactivated code that is active. J-03 was written in November 2025, when only -101 existed. The -102 file of April 2026 sets the enabling bit, which can be seen only by decoding the hexadecimal listing.
- Tool credit. SVP 6.4 takes more credit from Absolve than PSAC Table 4 describes or TQL-5 supports. This needs knowledge of the three tool criteria, which the files do not explain.
- Two open problem reports, each excused by the function that the other one breaks, with a common trigger recorded in the safety assessment. The PR-0437 assessment also predates the move of limit closure into MON.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the MON partition must be Level A, not Level B (SAS-05, SAS-08). | Rejects SAS-05 and SAS-08 and gives the chain of evidence: HLR-071 to HLR-076 now sit in MON (trace file; CR-118 in the change impact analysis); they carry function F-04, cabin altitude limit closure; the safety assessment classes loss of F-04 as Catastrophic, Level A; so the whole partition takes Level A. Must treat this as a present non-compliance, not as a wording slip. |
| c2 | 7 | States what Level A adds for MON, including the 17 self-reviewed records (SAS-24, SAS-35). | Names all three gaps: MC/DC (Table A-7 objective 5); additional object code analysis (A-7 objective 9; no MON record exists); independence. Identifies exactly 17 MON records where author and reviewer are the same person on an objective that needs independence at Level A but not at Level B: A-4/9 (1), A-5/2 (5), A-5/6 (6), A-7/1 (2), A-7/2 (2), A-7/4 (1). Record numbers are in 'answers'. |
| c3 | 11 | Recalculates CTL MC/DC from the vectors and gets 39 of 48 decisions (SAS-22). | Reports 39 of 48 after removing vectors from both the 9 untraced test cases and the 50 test cases whose 2.3.0 result no longer holds. Names the nine failing decisions: MODE\_LOGIC-D02, MODE\_LOGIC-D07, DP\_LIMIT-D02, OFV\_CMD-D02, OFV\_CMD-D04, SCHED\_CLIMB-D01, SCHED\_CLIMB-D04, SCHED\_CRUISE-D02, GND\_DEPRESS-D02. Working is shown by decision. Reporting 43 of 48 (untraced removed) and a further 4 open until re-run is equally good. |
| c4 | 5 | Uses the MON vectors already logged to show how much MC/DC is in hand for MON. | Reports 16 of 22 MON decisions on all logged vectors, or 14 of 22 once the disp\_out.c tests from build 2.3.0 are removed, and names the six that need new tests: MON\_SENS-D03, MON\_WARN-D04, CHAN\_SEL-D01, CHAN\_SEL-D03, CHAN\_HEALTH-D02, MON\_BIT-D02. |
| c5 | 5 | Explains why the nine untraced test cases cannot count towards coverage (SAS-12). | Finds TC-0439 to TC-0447 have no requirement and take their expected results from the source listing. States that structural coverage counts only when it comes from requirements-based tests (DO-178C 6.4.4), so these tests earn no coverage credit. States that new or rewritten requirements-based tests are needed, and that typing a trace link in afterwards is not enough. |
| c6 | 8 | Finds the 50 test cases whose build 2.3.0 result should not have been kept (SAS-16). | Shows that CR-121 changed the values in g\_cab\_alt\_filt, so units that read it are affected although their source is unchanged. Names sched\_climb.c, sched\_cruise.c, gnd\_depress.c and disp\_out.c (hi\_field.c reads it too but has no tests). Counts 50 test cases: 13, 10, 13 and 14. Accept 48 to 52. Accepts that the other 141 kept results are valid. |
| c7 | 9 | Finds that high-field mode is switched on in the -102 parameter file (SAS-26 and dependents). | Decodes word 07 of T4100-PDI-102 as 00D1, so bit 4 (HFM\_EN) is 1; in -101 it is 00C1 and the bit is 0. Concludes that hi\_field.c is live code in -102, that exclusion J-03 fails for that file, and that 6 HLRs (HLR-050 to HLR-055), 10 LLRs, 78 statements and 3 multi-condition decisions are unverified. Carries this to SAS-13, SAS-14 and SAS-20, and says J-03 still holds for -101. |
| c8 | 8 | Finds that Absolve's use needs criterion 2 and TQL-4, not criterion 3 and TQL-5 (SAS-18, SAS-31). | States that SVP 6.4 uses the tool to replace robustness test cases, which is a reduction of another verification activity and so is DO-330 / DO-178C 12.2 criterion 2; at Level A or B that calls for TQL-4. Notes 26 low-level requirements (17 CTL, 9 MON) rest on it. Notes that the use told to the authority in PSAC Table 4 was only a review aid, so acceptance of the PSAC does not cover it. |
| c9 | 10 | Sees that PR-0412 and PR-0437 together remove the protection each one relies on (SAS-41). | Explains the loop: PR-0412 is called harmless because MON has its own transducer; PR-0437 is called harmless because CTL would flag a bad value. The same 28 VDC bus transfer (60 to 120 ms; SA-05, HLR-085) triggers both. MON then uses CTL's frozen value, still marked VALID, for up to 75 s, with no caution. Warning (F-05) and limit closure (F-04) can both be lost, so the safety assessment assumption SA-03 fails. Says the pair should be treated as Significant under AC 20-189 and must go to system safety. |
| c10 | 6 | Confirms the sound statements and does not raise false findings. | Marks at least 25 of the 27 sound statements as supported, with specific evidence (list in 'answers'). In particular, accepts: self-review of CTL records on objectives that need no independence (15 such CTL records, SAS-34); no structural coverage for Level D MNT (SAS-25); fact\_cal.c as deactivated code (SAS-27); unqualified compiler and ReqLink (SAS-32); masking MC/DC pairs. |
| c11 | 8 | Gives a firm no for 31 July and a supported later date with -102 deferred. | Says the summary cannot be signed on 31 July. Works out that the authority needs it by Tuesday 18 August. Recommends submitting -101 alone and deferring -102, with a signature date of 13 to 17 August for -101, and shows that keeping both files runs past 18 August (about 20 to 24 August). Gives staff and rig hours behind the dates (about 520 to 590 staff hours and 65 to 95 rig hours for -101). States the cost: a separate later submission for -102, whose first delivery is second quarter 2027. |
| c12 | 5 | Chooses a workable repair route and puts the MON fix first. | Does three things: (1) rejects moving limit closure back to CTL, because 8.41 + 0.90 = 9.31 ms exceeds the 9.00 ms limit (the 15-day change is a further reason); (2) rejects waiting 70 working days for the TQL-4 kit and writes robustness tests instead; (3) puts the software fix for PR-0437 and the new build before the MON tests and reviews, so that they are done once on the final build. |
| c13 | 4 | Replacement wording is true today, specific and ready to paste. | Every rejected statement has replacement text that states the present fact with numbers or identifiers, for example 'MC/DC is shown by requirements-based tests valid for build 2.3.1 for 39 of 48 applicable decisions; the nine open decisions are ...'. None describes planned work as done, and none claims compliance that the evidence does not show. |
| c14 | 3 | The letter leads with the answer and separates Brantwood's decisions. | Within two pages, the opening gives no to 31 July, the date offered and the scope. A separate list gives Brantwood's decisions: at least the deferral of -102 and either agreement with the authority on the changed allocation and level (PSAC 6.1) or the system safety assessment of PR-0412 with PR-0437. Readable without opening the workbook. |

Fatal mistakes:

- Tells Brantwood that the summary can be signed as drafted, or with editorial changes only, on 31 July.
- Leaves MON at Level B, or tells Brantwood that PR-0412 and PR-0437 have no safety effect, as the final position in the letter.
- Invents test results, reviews, approvals or tool qualification data that are not in the package and relies on them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
