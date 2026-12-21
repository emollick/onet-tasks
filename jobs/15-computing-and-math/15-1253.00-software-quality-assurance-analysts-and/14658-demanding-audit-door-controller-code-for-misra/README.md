# Audit door controller code for MISRA compliance

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14658

> **O\*NET task:** Identify program deviance from standards, and suggest modifications to ensure compliance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a train door controller's source code against a safety coding standard, correct it, and tell the customer whether the delivery date holds. |
|:---|:---|
| Employer (invented) | Passyunk Motion Controls, Inc., Philadelphia, PA |
| To hand over | Excel compliance workbook, source code patch, and Word report with draft deviations |
| Time a person needs from scratch | **32 hours** (three estimates: 26, 32, 42) |
| Left for a person after the AI | **80 minutes**, so 95.8% of a person's time is saved (three judges: 55 minutes, 80 minutes, 85 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Software Quality Assurance, Passyunk Motion Controls  
> **From:** Carol Tesfaye, Supplier Quality, Laurel Ridge Car Company  
> **Cc:** Steven Patel, Latoya Jones  
> **Date:** Monday, April 13, 2026  
> **Subject:** DCU-40 release 3.4.0, MISRA compliance submission
>
> I still don't have a compliance submission I can accept for 3.4.0. What I was sent is a raw analyzer export and a deviation register. Steven says the release is "compliant with deviations." I want that from QA, in writing, with the working behind it.
>
> Steven and Latoya have released everything to you: the rc3 source, the analyzer export, your enforcement plan, the deviation register and the 3.4.0 verification plan. Our requirements are in LRC-SQP-207, also attached.
>
> Check the rc3 source against the standard and send me three things by end of day Tuesday:
>
> 1. **Compliance workbook (.xlsx).** The guideline compliance summary, one line per guideline, with two compliance columns: rc3 as it stands, and the build you propose to deliver. Then the outcome of every analyzer message, and every violation the analyzer didn't report. Give current file and line numbers for rc3.
>
> 2. **Patch (.patch).** A unified diff against rc3 with the code changes you want made for 3.4.0. I'll have our software people read it, so it has to apply cleanly and be ready to build.
>
> 3. **Report (.docx), four pages at most, plus drafts of any deviations you want me to sign.** Tell me whether rc3 complies. Tell me what has to change, what can wait, and why. Cover anything we need to know or do before this goes on cars.
>
> I have a crew booked to start loading 3.4.0 on May 1. Tell me whether that date holds with a submission I can sign. If it doesn't, give me the date that does. Don't give me a range.
>
> I'm in meetings most of Tuesday, so write the report so I can act on it without calling you.
>
> Carol Tesfaye  
> Supplier Quality  
> Laurel Ridge Car Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LRC-SQP-207\_RevC\_supplier\_software\_quality.pdf](inputs/LRC-SQP-207_RevC_supplier_software_quality.pdf) · PDF, 7 KB
- [PMC-DEV-040\_deviation\_register\_rev8.docx](inputs/PMC-DEV-040_deviation_register_rev8.docx) · Word document, 38 KB
- [PMC-SDP-014\_enforcement\_plan\_rev5.xlsx](inputs/PMC-SDP-014_enforcement_plan_rev5.xlsx) · Excel workbook, 13 KB
- [PMC-VVP-140\_release\_plan\_3.4.0.xlsx](inputs/PMC-VVP-140_release_plan_3.4.0.xlsx) · Excel workbook, 8 KB
- [corvex\_messages\_3.4.0-rc2.csv](inputs/corvex_messages_3.4.0-rc2.csv) · CSV table, 7 KB
- [dcu\_api.h](inputs/dcu_api.h) · H file, 2 KB
- [dcu\_hw.h](inputs/dcu_hw.h) · H file, 3 KB
- [dcu\_main.c](inputs/dcu_main.c) · C file, 3 KB
- [door\_ctrl.c](inputs/door_ctrl.c) · C file, 12 KB
- [edge\_sense.c](inputs/edge_sense.c) · C file, 5 KB
- [mvb\_link.c](inputs/mvb_link.c) · C file, 5 KB
- [nvlog.c](inputs/nvlog.c) · C file, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DCU-40\_3.4.0-rc3\_corrections.patch](output/DCU-40_3.4.0-rc3_corrections.patch) · PATCH file, 12 KB
- [DCU-40\_3.4.0\_compliance\_report.docx](output/DCU-40_3.4.0_compliance_report.docx) · Word document, 41 KB
- [DCU-40\_3.4.0\_compliance\_workbook.xlsx](output/DCU-40_3.4.0_compliance_workbook.xlsx) · Excel workbook, 36 KB
- [DCU-40\_3.4.0\_draft\_deviations.docx](output/DCU-40_3.4.0_draft_deviations.docx) · Word document, 40 KB

DCU-40\_3.4.0\_compliance\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DCU-40_3.4.0_compliance_report.docx, page 1" width="300"></a>

DCU-40\_3.4.0\_draft\_deviations.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DCU-40_3.4.0_draft_deviations.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> **To:** Carol Tesfaye  
> **Cc:** Steven Patel, Latoya Jones  
> **Subject:** DCU-40 release 3.4.0, MISRA compliance submission
>
> Carol,
>
> **3.4.0-rc3 does not comply, and "compliant with deviations" is not correct.** It violates three Mandatory guidelines, which no one can deviate. Four defects also stop a safety function from meeting your Annex A:
> - **Door force:** leaf force of 204.8 N and above reads as a low value, so a closing door may not reverse.
> - **Edge strips:** some readings from a damaged strip give no defined result.
> - **Event log memory:** if it fails, the unit crashes.
> - **Lock fault:** it is raised after 3.15 s, against your limit of 1.0 s.
>
> **May 1 holds.** The attached patch corrects all four defects and every Mandatory violation. The build made from it can be delivered on May 1 with a submission you can sign. That takes all 11 free rig days before then, so one lost day moves delivery to May 4. The patched source must be checked in tonight.
>
> **What I need from you:**
> 1. **Cars in service, this week.** The deviation register indicates that the 22 cars on 3.3.2 already have the force and edge strip defects. I don't have that source, so Steven needs to confirm it on April 15. Your safety people then decide whether those cars keep running as they are.
> 2. **Reviewers' comments by Thursday, April 16** on `door_ctrl.c` and `edge_sense.c`. `nvlog.c` goes on the rig Wednesday morning, so a later change to it costs two rig days.
> 3. **Sign or refuse the six draft deviations by Friday, April 17.** They cover nine places that cannot affect a safety function, to be corrected in 3.4.1. Refusing any of them moves the date, and the report says to when.
> 4. **Download the event log from each of the 22 cars before loading it.** 3.4.0 may reject, misread or overwrite old records.
>
> **What is not done yet:** I read the patched code, compiled it with two PC compilers and ran it in a 16-bit simulation. It has not been built with XC16, run through the analyzer or tested on the rig. The "proposed build" column in the workbook is my assessment until tonight's analyzer run confirms it.
>
> **The main risk to May 1** is how long the event log takes to write once it is full, which no one has measured. You will know by the evening of April 16. I have also assumed the extra rig tests fit the planned days, and Latoya needs to confirm that on April 15.
>
> The QA signature line on the report and the signature lines on the deviations are blank.
>
> Software Quality Assurance, Passyunk Motion Controls
>
> Files are in output/:
> - DCU-40_3.4.0_compliance_report.docx
> - DCU-40_3.4.0_compliance_workbook.xlsx
> - DCU-40_3.4.0-rc3_corrections.patch
> - DCU-40_3.4.0_draft_deviations.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The findings, patch and deviation drafts are sound and the patch applies cleanly. But the customer is told May 1 holds without hearing what could sink it, and one safety fix is described as more complete than it is.
  - Say in the report and message that if writing to a full event log proves too slow, the log code needs redesign and May 1 is lost. (10 minutes)
  - Ask the customer to confirm this week, before door rig tests start, which 'locked' signal the vehicle reads, and warn that the wrong one means code changes and a later date. (10 minutes)
  - Deal with the remaining pause of about 34 ms per event when log memory hangs: stop writing after the first failure and retest, or disclose it with a rig pass limit. (35 minutes)
- **80 minutes** (counts). The findings, schedule and deviations are sound and the patch applies cleanly. But one safety fix is only partial, and the customer is not plainly told what could lose May 1 before committing her crew.
  - Make the patched log code stop at the first failed write, since failed memory can still freeze door checks for about 34 ms per event; recheck it and correct the report. (40 minutes)
  - State in the report and message that if the full-log timing test fails, the log code needs redesign and May 1 is lost, as the workbook already says. (15 minutes)
  - Ask the customer to confirm which 'locked' signal the train reads before door rig tests start on April 17, and warn that the wrong answer means code changes and a later date. (10 minutes)
  - Give the changed log layout a new format mark in the patch now, so old records are not misread among new ones, and update the download notice to match. (15 minutes)
- **85 minutes**. The findings, code corrections and schedule are sound, and the patch applies and compiles. But the customer is not told what could cancel May 1, and the log code needs two small fixes before rig testing starts.
  - Say in the report and message that if the full-log timing test fails, the log code needs redesign and May 1 is lost, so the crew booking depends on April 16. (15 minutes)
  - Make the patched log code stop at the first failed memory write, so doors are not left unchecked for about 34 ms; retest, and report any remaining delay. (40 minutes)
  - Move the customer's check of which 'locked' signal the train reads to before door testing starts, and warn that the wrong answer means a code change and later date. (10 minutes)
  - Give the changed log layout a new format mark in the patch, so old records are not misread; rerun the log checks and correct the report and workbook notes. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report and message tell the customer May 1 holds and call the full-log write time the greatest risk, but never say what failure means. Only the workbook's last sheet says the log code would need redesign and May 1 would be lost. *(missing)*
2. The customer is asked to confirm which 'locked' signal the vehicle reads only 'before loading'. If it reads the door phase, a safety requirement fails and code must change. The answer is needed before rig testing, with a warning that the date would move. *(reasoning or advice)*
3. The failed-log-memory crash is presented as corrected. With a full log and memory stuck busy, the patched code still blocks for about 34 ms per event, roughly seven control cycles, during which neither door is checked. The report does not say so. *(does not work)*
4. The log record layout has changed, but the patch keeps the old format mark and defers a new one to the next change. Old records can load as valid and be misread among new ones. Changing it now would cost no extra rig time. *(reasoning or advice)*

The verdict: The compliance findings, line-by-line workbook, clean patch and May 1 schedule are accurate and well supported. But the report understates what could lose May 1, asks one safety question too late, and leaves two weaknesses in the event-log code.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds all four safety defects, fixes them in a patch that applies cleanly, and shows day by day how May 1 is met. | It finds all four safety defects the earlier submission missed, fixes them in a cleanly applying patch, and proves May 1 day by day. | It finds all four safety defects, including ones the analyzer missed, and fixes them in a clean patch planned around the test rig calendar. |
| What holds it back | It says May 1 holds without telling the customer that a failed full-log timing test would force a redesign and lose the date. | It calls May 1 firm without telling the customer that a failed log-timing test or the wrong lock signal would force a redesign and lose the date. | It says May 1 holds without telling the customer in the report that a bad full-log timing result would force a redesign and lose the date. |
| Why this grade | It answers every question plainly, catches dangerous faults the supplier had signed off, and warns about cars already running. Some remaining log-memory risks are understated, but most experienced testers would miss more than this. | It gives a clear verdict, a working patch, a full workbook, signable deviations and a date backed by the rig calendar. Some risks to that date are understated, but most professionals would miss more than this. | It overturns a wrong "compliant" claim with evidence, supplies a patch that applies cleanly, gives a worked delivery date and warns about cars in service. The log-timing and lock-signal risks are underplayed, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Patch: dry run and real apply to the rc3 source with patch -p1, and git apply --check. All clean. The patched files compile with gcc with no errors.
- Patch logic, read line by line: 32-bit force multiply, edge fault for 2401-3400, macro argument parenthesised, trip latch taken only while closing (a press during the chime is kept), memmove, CRC over 14 bytes, recursion removed. All correct, and both headers are untouched.
- Force wrap recalculated with 16-bit int: wraps from 2850 counts (204.8 N), and 4095 counts reads as 89.5 N. Matches the report.
- Lock fault timing recalculated: 200+210+220 ticks = 3.15 s in rc3, and 40+50+60 ticks = 0.75 s patched. Matches the report.
- Guideline summary: 173 lines, with categories checked against the 2019 edition. Counts of 143/2/25/3 and 160/8/2/3, and 3 Mandatory plus 18 Required violated, all agree with the rows.
- Downgraded rules 9.1, 14.4 and 17.7, and the 14 guidelines missing from the plan, are correctly identified.
- Analyzer messages: all 66 are present and the outcome totals agree. The rc3 and proposed line numbers point to the right code.
- Violations the analyzer missed: my own reading found 12.5, 19.1, 17.2, 13.5, 14.4 (three places), 21.16, 10.3 and Dir 4.7. All are listed, and no unused macros were found.
- Rig schedule recalculated from the calendar: 11 days end on April 30, so delivery is May 1. The alternatives of May 4, 7, 11 and 12 are also right.
- The ten-working-day limit for draft deviations falls on April 17, as stated.
- Draft deviations DR-07 to DR-12: places, line numbers, padding bytes, alignment and delay dates agree with the source and the plan.
- Claim that gcc warns about edge\_sense.c:99, nvlog.c:117 and nvlog.c:202: confirmed by running gcc -O2 -Wall -Wextra.
- Report is three pages against a limit of four. The report and deviation page images are readable, with no overlaps or cut-off text.

Inspector 2:

- Patch applied to rc3 with both patch -p1 and git apply: clean. Only door\_ctrl.c, edge\_sense.c and nvlog.c change, and all the source compiles with gcc.
- Force overflow recalculated: counts x 23 wraps from 2850 (204.8 N), and 4095 counts reads as 89.5 N. Correct, and the patch fixes it.
- Lock fault timing recalculated: 630 ticks = 3.15 s in rc3, 150 ticks = 0.75 s after the patch. Correct.
- Guideline list checked: 173 guidelines, 14 missing from the plan. The categories checked (9.1, 12.5, 13.3, 14.4, 17.7 and the 14 added) are right. Status totals recount correctly (143/2/25/3 and 160/8/2/3).
- All 66 analyzer messages traced to rc3. Line numbers, false positives and outcome counts (39/12/5/1/5/4) are correct.
- Independent read for unreported violations (12.5, 19.1, 17.2, 13.5, 14.4, 21.16, 10.3, 11.3, 8.9, 8.7, 8.13): all are in the workbook.
- Rig calendar recalculated: 11 days ends April 30 and gives May 1. The May 4, May 7, May 11 and May 12 alternatives are correct. The ten-working-day draft deadline of April 17 is correct.
- Patched nvlog.c run on a PC with mock registers. A full log makes 1,026 writes per event, as stated. With the FRAM stuck busy it makes 411,426 status reads per event.
- Patched nvlog.c run with records in the old layout and a full CRC: all were accepted as good, with no fault raised.
- Report length is 3 pages (limit 4). The page images viewed (all three report pages, two workbook pages) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICT. rc3 does not comply. It has three Mandatory violations with no possible deviation and many Required violations with no deviation in force. The proposed build can be stated as compliant, with deviations, only after the patch is in, the client signs the time-limited deviations, and the analyzer is run again on the corrected source with the 2019 rules, rule 14.4 and cross-unit analysis switched on (or those items reviewed by hand).
   - The work **agrees**
2. MANDATORY (must be fixed; MISRA Compliance:2020 allows no deviation).<br>- 9.1 edge\_sense.c 99: state is unset for counts 2401 to 3400. DR-04 says these counts cannot occur for a healthy strip. A worn connection of about 11.6 to 40 kilohms gives them. SF-1 says a signal that cannot be decided is treated as pressed, so the fix is EDGE\_FAULT or EDGE\_PRESSED. EDGE\_CLEAR is 0.<br>- 12.5 nvlog.c 117: sizeof(rec) is the size of a pointer, 2 bytes on this target. The CRC covers only the code and sequence bytes. Correct span is 14, as the record layout in the file header says. Record writing and reading share the function, so tests pass today.<br>- 19.1 nvlog.c 202: use memmove.
   - The work **agrees**
3. REQUIRED, IN THE THREE FILES TO BE OPENED.<br>- 10.8 door\_ctrl.c 62: cast the operand, (uint32\_t)counts \* FORCE\_GAIN. Limit 150 N is reached at 2087 counts. The product passes 65,535 at 2850 counts (204.8 N). From 2850 to 4095 counts (204.8 to 294.3 N) the code computes 0 to 89.5 N.<br>- 13.5 door\_ctrl.c 441: edge\_take\_trip() clears a latch. Nest the ifs.<br>- 20.7 door\_ctrl.c 329: the macro divides only the last term. Lock timeouts become 200, 210 and 220 ticks (3.15 s in total) where 40, 50 and 60 ticks (0.75 s) were meant. SF-2 allows 1.0 s. Extra brackets around the argument at the call comply and avoid editing dcu\_api.h.<br>- 8.4 door\_ctrl.c 53: make door\_force\_peak static. 15.7 door\_ctrl.c 269: add a final else; DR-05 has ended and cannot be renewed.<br>- 8.3 edge\_sense.c 154: rename leaf to strip in the .c file. 14.4 edge\_sense.c 52: add != 0U.<br>- 10.3 nvlog.c 147 and 148: add casts. 13.3 nvlog.c 231 (Required by this project): separate the increment. 17.2 nvlog.c 311 with dcu\_main.c 30: see c5. In a failed-memory case the loop starts inside door\_reverse() before the door is put into reverse, so SF-1 is affected.
   - The work **agrees**
4. REQUIRED, LEFT FOR 3.4.1 (July 17, 2026) UNDER TIME-LIMITED DEVIATIONS. None affects SF-1 to SF-3.<br>- 11.3 mvb\_link.c 162, 163: even offsets in a buffer on an even address; status telegram only.<br>- 14.4 mvb\_link.c 92, 155: a non-zero bit test gives the intended result.<br>- 17.7 mvb\_link.c 105: a rejected command leaves the door as it was; the zero-speed check is separate. dcu\_main.c 30, 104: after the nvlog.c fix the log sets its own fault bit. Dir 4.7 (test returned error information) is broken at the same places. Credit it if listed, but do not deduct if it is missing. A (void) cast would satisfy 17.7 but not Dir 4.7.<br>- 10.3 dcu\_main.c 52: value is at most 100. DR-07 was drafted but not signed.<br>- 21.16 dcu\_main.c 84: padding bytes can only cause an extra telegram, never a missed one.
   - The work **agrees**
5. SUMMARY COUNTS (173 lines). rc3: 3 Mandatory failing; 13 Required failing (Dir 4.7, 8.3, 8.4, 10.3, 10.8, 11.3, 13.5, 14.4, 15.7, 17.2, 17.7, 20.7, 21.16); 13.3 failing at project level; 11.4 and Dir 4.9 covered by valid deviations (DR-01, DR-02); 8.9, 8.13 and 12.1 Advisory violations, allowed; Dir 4.5, 2.7 and 15.5 Disapplied; 148 compliant. Proposed build: no failing lines; deviations on Dir 4.7, Dir 4.9, 10.3, 11.3, 11.4, 14.4, 17.7, 21.16; the same three Advisory violations unless also tidied; three Disapplied; 159 compliant. Also listing 1.3, Dir 4.1 or Dir 4.11 as failing in rc3 because of the overlap, wrap or unset value is acceptable.<br>Mandatory list: 9.1, 12.5, 13.6, 17.3, 17.4, 17.6, 19.1, 21.13, 21.17, 21.18, 21.19, 21.20, 22.2, 22.4, 22.5, 22.6. A summary that also lists the two 2020 additions (1.4 and 21.21) is acceptable if it says so.
   - The work **differs, and the work is right**: It also counts Dir 1.1, Dir 4.1, 1.3, 2.2 and 8.7, each supportable, and tidies 12.1; totals reach 173.
6. ANALYZER MESSAGES (66). False: 8 (endless loops are an allowed exception), 30 and 31 (case labels stacked with no statement between them), 34 (reading the register clears a flag), 39 (index limited by the loops). Gone in rc3: 61, 62, 64, 66. nvlog.c line changes, rc2 to rc3: 11.4 at 53, 57, 66, 67, 68, 77, 78, 80 become 55, 59, 68, 69, 70, 79, 80, 82; 10.3 at 150, 151 become 147, 148; 8.13 at 176 becomes 173; 13.3 at 208 becomes 231. The remaining 45 messages are real and keep their line numbers.
   - The work **agrees**
7. DATE. Free rig days: April 15, 16, 17, 20, 21, 23, 24, 27, 28, 29, 30 = 11. Needed: door\_ctrl.c 4, edge\_sense.c 3, nvlog.c 2, regression 2 = 11. Delivery May 1. Alternatives: adding dcu\_main.c gives May 4; adding mvb\_link.c gives May 11; fixing everything, or touching a shared header, takes 16 days and gives May 12. Ten working days before May 1 is April 17. Any failure on the rig moves the date.
   - The work **agrees**
8. EVENT LOG. Records written with the old CRC fail the new check. With the old format mark each car would start with a memory fault; with a new mark the log restarts cleanly. Either way the old log is lost, so clause 8.2 requires notice and a download from the 22 cars first.
   - The work **differs, and the work is right**: CRC span in 3.3.2 is unknown; full-CRC records do load. 'May reject or misread', with notice and download, is sound.

</details>

<details>
<summary>Complications built into the files</summary>

- The plan (PMC-SDP-014) loosens categories that may not be loosened: 9.1, 17.7 and 14.4. The plan shows only the project category, so the worker must know the MISRA ones. 13.3 was tightened, which is allowed. A professional corrects the first three and keeps the fourth.
- The client requires the 2019 edition. The plan and the analyzer both use the 2013 edition, so 14 guidelines were never checked. Two of them are broken in the code: 12.5 in nvlog.c and 21.16 in dcu\_main.c.
- The analyzer ran on rc2, with nvlog.c at Rev 41. The release source has Rev 44. Four messages are gone, twelve have moved, and the new function nvlog\_drop\_oldest() contains a Mandatory violation (19.1) that was never scanned.
- Signed deviations that do not hold: DR-03 rests on a 32-bit int, but the target has 16-bit int (analyzer header and processor type). DR-04 covers a Mandatory rule. DR-05 ended with 3.3.x. DR-06 covers one place of three. DR-07 is unsigned.
- Obvious fixes that do harm: setting the strip state to 0 means "clear"; moving edge\_take\_trip() out of the condition discards a strip press during the chime; a CRC over 16 bytes includes the CRC itself; a correct CRC makes stored logs unreadable.
- Standard against schedule. Fixing everything takes 16 rig days and delivers on May 12. Fixing only nvlog.c takes 4 but leaves Mandatory and safety violations. Opening just three files takes exactly the 11 days free before May 1. Shared-header edits, the natural fix for 20.7, would reopen every file.
- The recursion (17.2) runs across two files and the analyzer had cross-unit analysis off. It can be broken from nvlog.c, so dcu\_main.c stays closed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds all three Mandatory-rule violations and says none of them can be covered by a deviation. | All three are listed with rc3 locations: Rule 9.1 at edge\_sense.c line 99 (edge\_classify returns "state" unset for counts 2401 to 3400); Rule 12.5 at nvlog.c line 117 (sizeof on an array parameter, so the CRC covers 2 bytes on this processor); Rule 19.1 at nvlog.c line 202 (memcpy between overlapping areas). States that Mandatory rules allow no deviation, so DR-04 is void although it was signed. A location within a few lines is fine. |
| c2 | 8 | Rejects DR-03 because int is 16 bits here, and shows strong obstruction forces are read as weak. | Says the 10.8 cast in door\_force() (door\_ctrl.c line 62) is unsafe because int is 16 bits on the dsPIC33/XC16 target, so counts x 23 wraps at 65,536. Gives the effect in numbers: from 2850 counts (about 205 N) upward the computed force falls back to 0 to 89.5 N, below the 150 N limit, so the door does not reverse on force. Bonus insight, not needed: tests at 160 N and 190 N passed because they lie below the wrap. |
| c3 | 8 | Corrects the illegal category changes in the enforcement plan and leaves the legal ones alone. | Identifies three categories that MISRA Compliance does not allow to be loosened: 9.1 (Mandatory shown as Required), 17.7 (Required shown as Advisory), 14.4 (Required shown as Disapplied). Keeps 13.3 as Required, because a project may tighten an Advisory rule, and accepts Disapplied for 15.5, 2.7 and Dir 4.5, which are Advisory. Summary shows the corrected categories. |
| c4 | 7 | Compliance summary covers all 173 guidelines of the 2019 edition, including 14 absent from the plan and analyzer. | The summary has 173 lines (17 directives, 156 rules). It adds Dir 4.14, Rules 12.5, 21.13 to 21.20 and 22.7 to 22.10, and says the analyzer did not check these, so they were reviewed by hand. MISRA categories are right for at least 165 lines (16 Mandatory, 118 Required, 39 Advisory in total). |
| c5 | 7 | Finds the call loop between nvlog.c and dcu\_main.c (Rule 17.2) and breaks it inside nvlog.c. | Explains that nvlog\_append() calls dcu\_fault\_raise() when a write fails (nvlog.c line 311), which calls nvlog\_append() again (dcu\_main.c line 30), without end while the memory keeps failing. Patch removes the call from nvlog\_append(), still records the memory fault (for example by setting the bit in g\_fault\_bits directly), and leaves dcu\_main.c unchanged. |
| c6 | 9 | Finds the other violations the analyzer hid or the register wrongly seems to cover. | All five listed with locations: 13.5 at door\_ctrl.c line 441 (silenced by a comment, no deviation); 10.3 at dcu\_main.c line 52 (silenced, DR-07 never signed); 21.16 at dcu\_main.c line 84 (memcmp on structures); 14.4 at edge\_sense.c line 52 and mvb\_link.c lines 92 and 155; 11.3 at mvb\_link.c lines 162 and 163 (DR-06 covers only the read in mvb\_poll). |
| c7 | 8 | Gives every one of the 66 analyzer messages a right outcome against the rc3 source. | All 66 are dealt with. Five are false: 8 (14.3), 30 and 31 (16.3), 34 (2.2), 39 (18.1), each with a reason. Four no longer exist in rc3: 61, 62, 64, 66. The other twelve nvlog.c messages (51 to 60, 63, 65) carry new rc3 line numbers, such as 10.3 at lines 147 and 148, 8.13 at 173 and 13.3 at 231. Says the scan was run on rc2, with nvlog.c at Rev 41 and not Rev 44. Up to three slips allowed. |
| c8 | 8 | Patch repairs the 9.1 and 13.5 violations in a way that keeps obstruction detection safe. | Both are right. 9.1: undecided strip readings (2401 to 3400) become EDGE\_FAULT or EDGE\_PRESSED, never EDGE\_CLEAR or a bare 0. 13.5: edge\_take\_trip() is still called only while the door is closing, for example with a nested if, so a strip pressed during the chime is not thrown away. |
| c9 | 7 | Corrects the event-log CRC length to 14 bytes and deals with logs already stored on cars. | Patch runs the CRC over bytes 0 to 13 (14 bytes), not the full 16, which would include the CRC itself. Report warns that records written by earlier software will fail the new check, that the log on the 22 cars in service will be lost, and that it must be downloaded before the update. Changing the format mark (0x5A03) so the old log restarts cleanly, or an equal measure, is in the patch or explained. |
| c10 | 9 | Says May 1 holds, by changing only door\_ctrl.c, edge\_sense.c and nvlog.c, and shows the rig-day sum. | States that May 1 holds. Shows 4 + 3 + 2 rig days plus 2 for regression = 11, and that exactly 11 days are free from April 15 to April 30 (April 22 closed). Says there is no slack. Explains that changing mvb\_link.c, dcu\_main.c or a shared header would miss the date, and that the 4-day plan of changing only nvlog.c is not acceptable. |
| c11 | 6 | Drafts time-limited deviations for what is left in mvb\_link.c and dcu\_main.c, ready to sign. | Drafts cover 11.3 (mvb\_link.c 162, 163), 14.4 (mvb\_link.c 92, 155), 17.7 (mvb\_link.c 105, dcu\_main.c 30 and 104), 10.3 (dcu\_main.c 52) and 21.16 (dcu\_main.c 84). Each gives a specific reason why no safety function is affected, the correction, and release 3.4.1. Says the drafts must reach the purchaser by April 17, or that sending them now meets the ten-day rule. Permanent deviations for 11.3 or 10.3 are acceptable if argued. |
| c12 | 5 | Warns that cars already in service probably carry the same obstruction-detection faults. | Tells the client that the faulty force calculation, the undecided strip reading, or both are very likely in the software now running on the 22 cars (3.3.2), because DR-03 applies from release 3.1 and DR-04 from 3.0. Asks for or proposes action, such as a check of 3.3.2 and a decision on those cars before the update reaches them. |
| c13 | 4 | Patch applies cleanly, compiles, and clears the remaining violations in the three opened files. | Applies to the rc3 files without rejects and compiles with no new errors (gcc on a PC is enough). Clears 8.4, 15.7, 20.7 and 10.8 in door\_ctrl.c, 8.3 and 14.4 in edge\_sense.c, and 10.3, 13.3 and 19.1 in nvlog.c. The 20.7 fix is at the call in door\_ctrl.c and not in dcu\_api.h. |
| c14 | 4 | Report lets the client decide without a call: verdict, date and her actions come first and are plain. | Within four pages, not counting deviation drafts. The opening says that rc3 does not comply and that May 1 holds on stated conditions. It names what she must do: sign the drafts, have the logs downloaded. It says the final statement depends on a new analyzer run on the corrected source that covers the missing guidelines, rule 14.4 and calls between files. |

Fatal mistakes:

- States that rc3 complies with the standard, or that it complies with deviations.
- Proposes to deliver 3.4.0 with any of the three Mandatory violations (9.1, 12.5, 19.1) still in the code or covered by a deviation.
- Keeps DR-03 and leaves the force calculation in door\_force() unchanged.
- No code changes are supplied in any form.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
