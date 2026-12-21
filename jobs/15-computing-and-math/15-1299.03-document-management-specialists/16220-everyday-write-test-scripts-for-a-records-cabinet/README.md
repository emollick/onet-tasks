# Write test scripts for a records cabinet

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16220

> **O\*NET task:** Write, review, or execute plans for testing new or established document management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step user test workbook, with requirement tracing and a week's schedule, for a valve maker's new quality records system. |
|:---|:---|
| Employer (invented) | Carthage Valve & Controls Co., Cincinnati, OH |
| To hand over | Excel workbook (test plan, scripts, traceability, schedule) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 35) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 34 minutes, 40 minutes, 40 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 60 minutes; Muse Ember: 85 minutes |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Abebe Friedman, Document Management Specialist  
> **From:** Katherine Jenkins, Records and Document Control Manager, Carthage Valve & Controls Co.  
> **Date:** Tuesday, April 14, 2026  
> **Re:** UAT scripts for the Quality Records cabinet
>
> Please write the user acceptance test workbook for the Quality Records cabinet. UAT is May 4 to 8 in Training Room B. Six people from Receiving, Quality, Purchasing and Customer Service will run the scripts from printed copies. None of them has used the new cabinet.
>
> Use our form, DC-40. Fill in these four tabs:
>
> - **Plan.** The top section. Leave the standard text alone.
> - **Scripts.** Every script, step by step, ready for a tester to run. Number them QR-UAT-01 and up.
> - **Traceability.** All 24 requirements, including the two that are not in this UAT, with the reason.
> - **Schedule.** Who runs which script, in which session, in what order, and at which station.
>
> Leave Defect Log empty and take out the Phase 1 example tab.
>
> Every requirement marked UAT needs a script. Use the documents in the pack and the records already loaded, and put the real values in the steps. For access, I want each of the six roles tested on what it can do and what it can't. Please follow the script rules at the end of the Phase 1 closeout. We wrote those for a reason.
>
> The folder has:
>
> - Requirements v1.2, approved March 20
> - Kai's export of the configuration and test data, April 10
> - The test document pack (PDF)
> - Kai's email about the test instance
> - Tester availability for the week
> - The Phase 1 closeout
> - The blank DC-40
>
> Send me one Excel file, QR_Phase2_UAT_Workbook.xlsx, by Thursday, April 23. Set the Scripts tab to print landscape on letter paper. Kai does his dry run from it on Monday, April 27.
>
> Katherine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC-40\_UAT\_Workbook\_Template.xlsx](inputs/DC-40_UAT_Workbook_Template.xlsx) · Excel workbook, 11 KB
- [Kai\_Singh\_test\_instance\_notes.eml](inputs/Kai_Singh_test_instance_notes.eml) · email, 2 KB
- [Phase\_1\_UAT\_Closeout.docx](inputs/Phase_1_UAT_Closeout.docx) · Word document, 38 KB
- [QR\_UAT\_Config\_and\_Data\_2026-04-10.xlsx](inputs/QR_UAT_Config_and_Data_2026-04-10.xlsx) · Excel workbook, 26 KB
- [QR\_UAT\_Document\_Pack.pdf](inputs/QR_UAT_Document_Pack.pdf) · PDF, 43 KB
- [Quality\_Records\_Requirements\_v1.2.docx](inputs/Quality_Records_Requirements_v1.2.docx) · Word document, 40 KB
- [UAT\_Tester\_Availability\_May\_4-8.xlsx](inputs/UAT_Tester_Availability_May_4-8.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QR\_Phase2\_UAT\_Workbook.xlsx](output/QR_Phase2_UAT_Workbook.xlsx) · Excel workbook, 55 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Katherine,
>
> The workbook for the Quality Records UAT is ready: `QR_Phase2_UAT_Workbook.xlsx`, on form DC-40. It has 40 scripts covering all 22 UAT requirements. None runs over 15 steps or 40 minutes. The minutes are my estimates, and the fullest session is 2 hours 15 minutes of its 3 hours. I worked the search counts and dates out from Kai's April 10 export; nothing has been run on the system yet.
>
> **For you to decide**
> 1. **Can supervisors release testers for Friday afternoon?** It is free for retests, but nobody is marked available then, and Samantha is out all day. The form says the same tester does the retest. The other choice is to retest in the spare time in each tester's own sessions.
> 2. **Can Kai keep the dry run going past Monday, April 27?**
>    - The overdue receipt (QR-UAT-33) and the ship date (QR-UAT-23) can't be checked in one day. If he files on Monday and enters the ship date that afternoon, he can check the ship date Tuesday and the overdue task after 5:15 pm Wednesday. He would then restore the instance before May 4.
>    - The scripts add up to about 19 hours at tester pace, so one day is tight in any case.
> 3. **Who is the test lead?** The form's standard text relies on one, and none of the papers name anyone.
>
> **What must hold during the week**
> - Nobody acts on the task for RIR-26-0229. It has to go overdue on Wednesday so Margaret can see it on Thursday.
> - Samantha files RIR-26-0221, not Malia. The returned task goes to whoever filed it, and Malia is not back after Tuesday morning.
> - Kai enters the SO-26140 ship date on Tuesday after 4:00.
> - QR-UAT-40 runs last. It destroys one record, QR-000102.
> - Three values are typed wrong on purpose, and the scripts say so. Two are corrected in later scripts.
>
> **For Kai to check in the dry run**
>
> The export doesn't cover these, so the expected results are my reading. They are marked "Dry run" on Traceability.
> - What is left in Pending after a duplicate is cancelled
> - Whether the import type list shows only the types a role can add
> - The message when a task is returned with no comment
> - Whether the certificate package adds a cover page
> - Where the destruction certificate opens, and how a destroyed record shows in search
> - Whether the next review date counts from the day of decline
>
> **Form changes**
> - I narrowed the Scripts columns so the printed pages are readable. Each script starts on a new page, and ten run to two pages.
> - I extended the Pass/Fail list because the scripts run past row 400.
> - I left the "Prepared by" date and the "Approved to start" line blank.
>
> Abebe

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 2 |
| Without it | 50 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 22 testable requirements have clear scripts with real values, and the expected results I checked match the source data. The schedule runs scripts in a workable order. The remaining slips are small, and the planned dry run would catch them.
- **Nothing** (the middle answer). All 22 requirements have runnable scripts with real values, refusal tests and a schedule that fits everyone's availability. The remaining gaps are small, matter only if things slip, and the planned dry run would catch them.
- **Nothing**. All 22 requirements are tested with exact values, and the counts, dates and tester schedule I checked hold up. The remaining gaps are small, testers can work around them, and the planned dry run comes before anyone relies on it.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **44 minutes**
  - Add QR-UAT-09 to the "must be done first" line of script QR-UAT-22, and to that script's "Must come after" entry on the Schedule. (4 minutes)
  - Rewrite the Plan's retest note to warn that -R files an extra record or task, listing which later scripts' counts change and when to restore the system instead. (20 minutes)
  - Add a search for the record before it is reopened in all three scripts, reordering steps to stay within the 15-step limit, then update step numbers on the Traceability tab. (20 minutes)
- **50 minutes** (counts)
  - Add QR-UAT-09 to the "Must be done first" note in script QR-UAT-22, saying it files report RT-26-0036, and to that script's "Must come after" cell in the Schedule. (5 minutes)
  - Rewrite the Plan's retest note to warn that -R files an extra record and sometimes a task, listing which later scripts' counts change and when to restore instead. (25 minutes)
  - Add a search before the record is reopened in all three scripts, keeping each within the 15-step limit, then renumber steps and correct the step references in Traceability. (20 minutes)
- **60 minutes**
  - Add QR-UAT-09 to the scripts that must be done first, both at the top of QR-UAT-22 and in its row on the Schedule. (5 minutes)
  - Rewrite the Plan's retest note to warn that -R adds a record and sometimes a task, and list which later scripts' expected counts change and by how much. (30 minutes)
  - In all three scripts, search again before reopening the record, or move those steps up beside the first search to stay within 15 steps; then update Traceability step numbers. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Script QR-UAT-22 expects a search to find a radiograph report that only QR-UAT-09 files, but neither the script nor the Schedule says QR-UAT-09 must come first. If that script slips or fails, the tester records a false failure. *(missing)*
2. The Plan tells testers to repeat a script by adding -R to the document number, without warning that this files an extra record and sometimes an extra task. Later scripts with fixed counts would then appear to fail. *(reasoning or advice)*
3. In QR-UAT-30, 32 and 36, testers are told to open a record that their last search no longer shows, with no step to find it again. First-time users would be stuck; a search step is needed. *(missing)*

Slips that would do no harm:

1. QR-UAT-30 step 12 and QR-UAT-36 step 13 pack opening the tool, typing the order, building the package and checking bookmarks into one step. The house rule is one action per step, so a failure can be located. *(layout or craft)*
2. After a wrong order number is refused, QR-UAT-04 and QR-UAT-11 (step 8) list what should still be on screen but leave out the order number field. The expected content of that field should be stated. *(missing)*
3. The Traceability note for QR-01 says "both stacks" include a two-page document, but the row lists three stacks. Only two of the three do; the QR-UAT-21 stack holds a one-page document. *(wording)*

The verdict: A thorough, accurate test workbook: all 22 requirements due for testing are covered, and the values, dates, counts and tester sessions check out. Before issue, it needs one missing prerequisite, safer retest advice and a few missing search steps.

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
| What it does best | Every script gives exact values, counts and messages, includes tries that should be refused, and runs in an order that fits testers, ship dates and overdue timing. | Forty scripts use real values, exact messages and correct counts, including refused attempts for every role, in an order that fits testers' availability. | Forty runnable scripts use exact values, counts and screen messages, with refused attempts for every role, sequenced correctly around tester availability and overnight system events. |
| What holds it back | A few hand-offs are loose: one missing prerequisite, retest advice that would upset later counts, and three scripts that skip a search step. | A few scripts miss a prerequisite or a repeat search step, and the retest advice could upset later counts. | A few scripts miss a search step or a stated prerequisite, and the retest advice could upset later record counts. |
| Why this grade | All 22 testable requirements are covered by 40 precise, well-sequenced scripts, and every role is tested on what it can and cannot do. The confirmed faults are few and easily fixed at the dry run. | It covers every requirement with precise, runnable scripts and a workable schedule, and it handles the timing traps. The gaps are few, quick to fix and likely to surface in the dry run; most professionals would leave more. | It covers all 22 testable requirements and all six roles with precise expected results and a workable schedule. The confirmed faults are few, quick to fix, and likely to surface in the planned dry run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 22 requirements are tested with real values, the schedule fits everyone's availability, and the counts and dates I checked match the system export. The remaining slips are small, and testers can work past them in the planned order.
- **Nothing** (the middle answer). All 22 requirements are tested with real values, and the counts, dates and tester bookings I checked hold up. The remaining slips are small, testers can recover from them, and the planned dry run comes first.
- **Nothing**. All 40 scripts are complete, and the values and counts I checked match the source files. The planned order works. The small gaps affect only retests or steps a tester can easily recover from, and a dry run comes first.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **34 minutes**
  - Trace which later search, task and package counts an extra -R record changes, then rewrite the Plan's retest note to list those scripts and steps, or require restoring the system first. (30 minutes)
  - Add QR-UAT-09 to the "must be done first" line of script QR-UAT-22, saying its report must already be filed, and to that script's "Must come after" cell in the Schedule. (4 minutes)
- **40 minutes** (counts)
  - Trace which later search and task counts an extra -R record changes, then rewrite the Plan's retest note to list those scripts and say when to restore instead. (35 minutes)
  - Add QR-UAT-09 to the "must be done first" note in script QR-UAT-22 and to its "Must come after" entry on the Schedule, then check the running order still works. (5 minutes)
- **40 minutes**
  - Trace which scripts' search, task and package counts an extra "-R" record would change, then rewrite the Plan's retest note to list them and say when to restore instead. (35 minutes)
  - Add QR-UAT-09 to the "Must be done first" note in script QR-UAT-22, saying its report must be filed, and to that script's "Must come after" cell in the Schedule. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Plan tells testers to add -R to a document number when retesting. That files an extra record, so fixed search and task counts in several scripts would no longer match. It should warn which counts change; as written, a working system could be marked Fail. *(reasoning or advice)*
2. Script QR-UAT-22 expects to find a report that is filed only in QR-UAT-09, but neither the script nor the Schedule lists QR-UAT-09 as having to come first. If that script fails or moves, the tester records a false failure. *(missing)*

Slips that would do no harm:

1. In QR-UAT-30, QR-UAT-32 and QR-UAT-36, testers are told to open a record that is no longer in their search results. A search step should come first. The record number is given, so they can recover. *(missing)*
2. In QR-UAT-30 and QR-UAT-36, one step covers opening the certificate package tool, entering the order, building the PDF and checking pages and bookmarks. The house rule is one action to a step, so a Fail would not show which part broke. *(layout or craft)*

The verdict: A thorough, ready-to-run test workbook: all 22 requirements are covered, and the counts, dates and tester schedule match the source files. Its weak spots are retest advice that would upset later counts and one missing prerequisite, plus a few loosely written steps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every step gives exact values and an exact expected screen result, sequenced correctly around ship dates, overdue timing and tester availability. | Forty ready-to-run scripts give exact values, counts and messages, and test every role on both what it can do and what it must be refused. | Forty scripts give exact values and expected counts, include tries that should be refused, and follow an order that fits tester availability and overnight timing. |
| What holds it back | The retest advice to add -R creates extra records that would upset fixed counts in later scripts, with no warning given. | The retest advice to add -R to a document number creates extra records, which would throw off fixed counts in other scripts. | The retest advice to add -R to a document number creates extra records that would break fixed counts in other scripts, without warning. |
| Why this grade | All 22 testable requirements and six roles are covered with precise, checkable steps and refused attempts. Counts and dates I checked match the source data. The retest note and one missing prerequisite are quick fixes before the dry run. | It covers every requirement, fits each tester's availability, and handles timing traps such as the overdue task and ship date. The retest advice and one missing prerequisite need quick fixes, but most professionals would leave more gaps. | Every testable requirement is covered with real values, refusals and all six roles, in a workable schedule. The retest advice and one missing prerequisite need quick fixes, but most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every Index Search expected result from the 59 preloaded records, applying role rights: all preloaded counts and Doc IDs match.
- Checked searches for documents filed during UAT against script order: all counts hold when scripts run in scheduled order.
- Recalculated retention trigger and eligible dates, Disposition Review counts (18/17/16/17/18, then 17/16) and next review date: all correct.
- Compared typed values and dispositions with page images of D-01 to D-14: all match, apart from the three values declared wrong on purpose.
- Compared quoted on-screen messages, menu rights and access refusals with the Messages, Commands and Roles tabs: they match.
- Added up certificate package page counts for SO-25977 (15), SO-26118 (6) and SO-26011 (3): correct.
- Checked Schedule against tester availability, station and scanner use, and session totals: no clashes, longest session 135 minutes, total 19.4 hours.
- Cross-checked Traceability against Req IDs and step numbers in Scripts: all 24 requirements are present and no step reference is invalid.
- Checked that each script's 'Must be done first' matches Schedule and covers the records its steps expect: one gap, in QR-UAT-22.
- Rendered the workbook to PDF: Scripts prints landscape on letter, each script starts a new page, ten run to two pages, no clipped text seen on the script pages viewed closely.
- Compared the form with blank DC-40: standard text unchanged, Example tab removed, Defect Log empty.

Inspector 2:

- Recomputed the index-search counts in QR-UAT-05, 06, 14, 26-28, 30-32, 35 and 36 from the 59 preloaded records: all match.
- Recomputed Disposition Review counts (17, 16, 17, 18, then 17, 16) from eligible dates and holds: all match.
- Recomputed retention classes, trigger dates and eligible dates from the RS-04 table: all match.
- Rebuilt certificate packages for SO-25977 (15 pages, 9 bookmarks), SO-26118 (6, 4) and SO-26011 (3, 3): all match.
- Checked typed values against the document pack, including the Accept/Reject and Disposition tick boxes: they match, and the deliberate errors are declared.
- Compared on-screen messages, menus and role rights with the config export: they match.
- Checked the Schedule against tester availability, station clashes, session length (max 135 min) and total time (1,165 min, about 19 h): no faults.
- Cross-checked Scripts, Traceability and Schedule by code (Req IDs, step numbers, titles, testers, stations, prerequisites): consistent with each other.
- Checked script length: no script is over 15 steps or 40 minutes.
- Traced which earlier filings each expected result depends on: one prerequisite is not stated (QR-UAT-22).
- Worked through the Plan's retest advice (add -R to the key number) against the fixed counts in the scripts: several counts break.
- Compared the form with blank DC-40: standard text unchanged, example tab removed, Defect Log empty.
- Rendered all 58 pages: Scripts prints landscape on letter, with no cut-off text seen.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 60 minutes**. The workbook is otherwise complete and accurate against the requirements, pack, roles and availability, but three Thursday scripts leave a first-time tester unable to reach the record they must open, and five smaller instructions and notes need correcting before copies are printed.
  - In QR-UAT-30, 32 and 36 add the search step that brings back the record each then asks the tester to open, and renumber the steps that follow. (15 minutes)
  - Split the cert-package step in QR-UAT-30 and QR-UAT-36 into open tool, type order, build, check bookmarks, keeping each script within the 15-step rule. (30 minutes)
  - Add QR-UAT-09 to QR-UAT-22's 'Before you start' and to its 'Must come after' entry on the Schedule. (3 minutes)
  - Warn in the Plan that adding -R files an extra record, and for a rejected RIR an extra task, so later fixed counts can fail; recommend restoring instead. (5 minutes)
  - State the missing order-number values in the expected screens: QR-UAT-04 step 8 PO No. P-118999, QR-UAT-11 step 8 Sales Order No. SO-26999, with Supplier/Customer empty. (5 minutes)
  - Correct the QR-01 note on Traceability: two of the three stacks, not both, hold a two-page document; the QR-UAT-21 stack is one page. (2 minutes)
- **Muse Ember (Meta): 85 minutes**. Otherwise complete: 40 scripts, traceability and schedule meet brief; faults are local edits that would otherwise cause false failures or stuck first-time testers.
  - Add QR-UAT-09 as a prerequisite for QR-UAT-22 in its header and in Schedule, so its serial-number search finds RT-26-0036. (10 minutes)
  - Rewrite Plan retest note: warn -R files an extra record and sometimes an extra task, prefer restoring instance, and flag later fixed counts. (10 minutes)
  - Insert a search step before the open-record step in QR-UAT-30, QR-UAT-32 and QR-UAT-36, with exact search and expected result. (20 minutes)
  - Split QR-UAT-30 step 12 and QR-UAT-36 step 13 into one-action steps: open tool, type SO-26011, build, check bookmarks. (20 minutes)
  - State expected order field in QR-UAT-04 step 8 (PO No. P-118999) and QR-UAT-11 step 8 (Sales Order No. SO-26999). (5 minutes)
  - Correct Traceability QR-01 note: only QR-UAT-01 and QR-UAT-08 stacks include a two-page document; QR-UAT-21 is one page. (5 minutes)
  - Renumber following steps and update Traceability step references and Schedule times for QR-UAT-30, 32 and 36, checking 15-step limit. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 24 requirements traced. 22 (QR-01 to QR-22) are UAT and need at least one script. QR-23 (backup and restore) is Kai's IT test on April 21 and QR-24 (tablet capture) is deferred to Phase 3, so both are listed with the reason and no script.
   - The work **agrees**
2. Eligible dates (trigger plus years, carried to December 31): D-01, D-03 and D-11 MTR 12/31/2036; D-02 MTR dated 12/19/2025 12/31/2035; D-04, D-05, D-06 and D-13 RIR 12/31/2033; D-07, D-08 and D-09 on SO-26118, shipped 3/27/2026, 12/31/2036; D-10 NCR Pending event until approved during UAT, then 12/31/2033; D-14 NCR stays Pending event if it is returned.
   - The work **agrees**
3. Ship-date test: D-12 (SO-26140) shows Pending event if checked Monday or Tuesday. Kai enters ship date 5/5/2026 late Tuesday, the 1:00 am feed brings it over, and from Wednesday 5/6 the Retention tab shows 12/31/2036. The follow-up check must be Wednesday or later.
   - The work **agrees**
4. Role-dependent counts: for example, heat M57188 has 7 preloaded records (MTR, RIR, NCR, 2 NDE, 2 PTR). Records, Engineer and Manager see 7; CS-READER sees 5 (no RIR or NCR); QR-RECEIVING and PUR-READER see 2 (MTR, RIR). A direct link to its NCR-25-0041 gives 'Document not available.' to the three roles with no NCR access.
   - The work **agrees**
5. Disposition Review in UAT week: 21 preloaded records are past their eligible date and 3 of those are on hold (QR-000107, QR-000108, QR-000125), so 18 are listed. Placing a hold on a listed record makes it 17; releasing it makes it 18 again; releasing one of the three existing holds makes it 19. Only Margaret Murray can release, approve or decline. A decline on 5/7/2026 sets next review 5/7/2027.
   - The work **agrees**
6. Overdue receipt: a rejected RIR filed Monday 5/4 and left alone is due 5:00 pm Wednesday 5/6 and escalates at the 5:15 pm check, so Margaret checks it Thursday PM or Friday AM. Filed Tuesday, it escalates Thursday evening and can only be checked Friday AM. The RIR used for this (such as D-06) must not be one that Oscar acts on (such as D-05).
   - The work **agrees**
7. Cert package: SO-26118, once D-07, D-08 and D-09 are filed, has COC-26118 (1 page), HT-26-0093 (1), RT-26-0036 (2) and MTR 25-10688 for heat M58804 (2): 4 documents, 6 pages. Preloaded SO-25977 gives 9 documents, 15 pages (COC 2, three PTR 3, three NDE 6, two MTR 4). The COC comes first and the MTRs last.
   - The work **agrees**
8. Duplicate and version test: re-filing D-01, or filing D-03 (same supplier, heat 7K2214, cert TC-44871), gives the duplicate warning. Malia (QR-RECEIVING) is offered only Cancel. Samantha (QR-RECORDS) can file D-03 as version 2, dated 3/25/2026, with version 1 marked Superseded.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
