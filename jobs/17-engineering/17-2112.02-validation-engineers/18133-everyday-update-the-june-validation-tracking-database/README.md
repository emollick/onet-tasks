# Update the June validation tracking database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › everyday assignment for O\*NET task 18133

> **O\*NET task:** Create, populate, or maintain databases for tracking validation activities, test results, or validated systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A tissue bank's validation engineer enters June's validation packets into the tracking workbook, makes due dates and status calculate, and reissues the list of work coming due. |
|:---|:---|
| Employer (invented) | Glassell Tissue Services, Los Angeles, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adaeze Carroll  
> **To:** Emma Torres  
> **Date:** Monday, July 6, 2026, 8:42 AM  
> **Subject:** FW: June packets for the validation database
>
> Emma,
>
> Please bring the Validation Tracking Database up to date as of June 30. Frank's note is below and everything he mentions is attached, along with the May 31 issue and QA-SOP-031. Please follow the SOP.
>
> One improvement this time. On the Systems tab we have been typing Last Qualified, Last Activity ID, Next Due and Status by hand every month. Please make those four columns formulas that run off the Activities tab and the as-of date on the Cover, so I can change the date and see the list roll forward. The status counts on the Cover should follow. The Due List can stay a plain list as of June 30.
>
> Keep the same tabs and columns. If you need helper columns, put them at the far right.
>
> Send me one Excel workbook, VTD-001_2026-06-30.xlsx, by end of day Wednesday. Peggy Tanaka is taking the Systems tab and Due List into the AATB pre-inspection meeting on Thursday, and Josiah will book third quarter work from the Due List.
>
> Thanks,  
> Adaeze
>
> ---
>
> **From:** Frank Dominguez  
> **To:** Adaeze Carroll  
> **Date:** Thursday, July 2, 2026, 3:15 PM  
> **Subject:** June packets for the validation database
>
> Adaeze,
>
> Here are the June validation packets (one PDF, summary pages, with the WSH-01 extension and Julie's deviation extract at the back) and Josiah's equipment change log.
>
> Not finished as of June 30: MST-01 is with Julie for review, DSE-03 is still incubating, and SLR-05 has IQ and OQ done but no PQ yet. I have nothing for INC-04.
>
> Two fixes to existing records:
>
> - VA-26-007 should show report VR-26-009. It was typed as VR-26-090.
> - REF-02 serial number should be 1048327. Josiah read it off the plate.
>
> Frank Dominguez  
> Document Control  
> Glassell Tissue Services  
> fdominguez@glasselltissue.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Equipment\_Change\_Log\_June\_2026.xlsx](inputs/Equipment_Change_Log_June_2026.xlsx) · Excel workbook, 7 KB
- [QA-SOP-031\_Validation\_Tracking\_Database\_Rev4.docx](inputs/QA-SOP-031_Validation_Tracking_Database_Rev4.docx) · Word document, 41 KB
- [VTD-001\_2026-05-31.xlsx](inputs/VTD-001_2026-05-31.xlsx) · Excel workbook, 61 KB
- [Validation\_Packets\_June\_2026.pdf](inputs/Validation_Packets_June_2026.pdf) · PDF, 106 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VTD-001\_2026-06-30.xlsx](output/VTD-001_2026-06-30.xlsx) · Excel workbook, 80 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Adaeze,
>
> VTD-001 is updated as of June 30 and ready for Julie's review. Reviewed by and Reviewed on are blank for her.
>
> | Status | Systems |
> |---|---|
> | Validated | 44 |
> | Due Soon | 15 |
> | Overdue | 1 |
> | Not Validated | 1 |
> | In Qualification | 1 |
> | Suspended | 1 |
> | Retired | 3 |
> | **Total** | **66** |
>
> **For Peggy, before Thursday**
> - **INC-04 is overdue.** It was due May 31, and there is no packet or extension for it.
> - **Three more systems go overdue on July 1.** They show as Due Soon on June 30, and none has an extension. If nothing closes first, four systems will be overdue at the meeting.
>   - **BSC-06:** missed on the June visit; the return visit is booked for July 8.
>   - **DSE-03:** incubating until July 7.
>   - **MST-01:** with Julie for review.
> - **FRZ-07 is Not Validated.** It failed mapping and the major deviation, DEV-26-028, is open. It is empty and tagged out, and the gasket is due July 10.
> - **SLR-05 is In Qualification.** Its PQ is planned for the week of July 13.
> - **WSH-01 runs on its extension to July 31.** Next Due still reads June 30, as the SOP requires.
>
> **For Josiah**
> - The Due List comments cover bookings, parts dates and conflicts. For example, FRZ-01 is holding FRZ-07's contents, and INC-03 and INC-04 are the only two 20-25 C incubators.
>
> **Formulas**
> - The four Systems columns and the Cover counts now follow the as-of date. Three helper columns sit at the far right of Systems, outside the print area.
> - With the date set to May 31, the formulas matched every typed May value. I also tested later dates through 2028.
> - I checked the file in LibreOffice, not Excel. It needs Excel 2019 or later.
> - Lifecycle and extensions are still typed, so change the date forward, not back.
>
> **Entries to know about**
> - The INC-02 and CLR-03 checks after changes were partial, so their due dates did not move.
> - Both of Frank's fixes are in.
> - I set FRZ-03's location to "-", like the other retired units.
> - I dated the issue and its log lines July 6. Change both if you issue on another day.
>
> **Question for you**
> - Is INC-04 still in use? If so, it needs a requalification date or a decision from you before Thursday.
>
> The file is `/work/output/VTD-001_2026-06-30.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The June reports, equipment changes and corrections are entered correctly. The new formulas give the right statuses and move when the date changes. The Due List is accurate and useful for booking work.
- **Nothing** (counts). Every June test packet, equipment change and correction is entered correctly. The new formulas give the right statuses and roll forward when the date changes. The Due List agrees with them and tells schedulers what matters.
- **Nothing**. All June records match the source reports, both corrections were made, and the list updates correctly when the date changes. The list of upcoming work is right and flags what schedulers need to know.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The June update is complete and matches the packets, equipment log and procedure. The new formulas gave correct dates and statuses at every as-of date tested, and the Due List comments give schedulers what they need. No mistakes were found.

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
| What it does best | Every June packet is entered correctly, and the four live formulas follow the procedure's status rules and roll properly when the as-of date changes. | All June records follow the procedure correctly, and the four formula columns and Cover counts roll forward properly when the date changes. | Every June record is entered to the SOP's rules, and the four formula columns roll forward correctly when the as-of date changes. |
| What holds it back | Lifecycle and extensions are still typed, so changing to an earlier date does not fully restore the past picture, and the formulas are long. | Changing to an earlier date does not restore typed fields such as lifecycle, and the Cover note only hints at this. | Lifecycle and extensions are still typed, so moving the date backward misstates a few systems; the Cover note only partly explains this. |
| Why this grade | I checked it against the packets, equipment log and procedure and found no errors. The traps were handled, the date-driven formulas work, and the Due List comments tell schedulers what to book and why. | Every packet, log change and correction I checked was entered correctly, including the tricky ones. The formulas worked when I changed the date, and the Due List comments tell schedulers what to book and why. | All the traps in the packets were handled correctly, the formulas work when the date is changed, changes are fully logged, and the Due List comments give schedulers practical warnings. Most professionals would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The June records match the packets and change log, and the formulas give correct results for June 30 and later dates. The one overstated test claim concerns going back to May, which the message already advises against.
- **Nothing** (counts). Every June record, date, status and count I checked matches the source packets and procedure, and the list rolls forward correctly when the date changes. The overstated May test claim affects no June figure or booking.
- **Nothing**. June records, test results, statuses and due dates match the source packets and the procedure, and the list rolls forward correctly when the date changes. The overstated May 31 check affects only backdating, which the message already warns against.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says that with the date set to May 31 the formulas matched every May value. In the delivered file two freezers, FRZ-03 and FRZ-07, do not match, because their typed June lifecycle entries remain. It should have named that condition. *(fact or figure)*

The verdict: The June update is complete and accurate: records, test results, due dates and status counts match the source packets and the procedure, and the new formulas roll forward correctly. The only slip is a slightly overstated sentence in the message about the May 31 check.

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
| What it does best | Every June packet, equipment change and correction is entered as the procedure requires, and the status formulas roll forward correctly when the date changes. | Every June packet, equipment change and SOP rule is entered correctly, and the status formulas roll forward properly when the date changes. | Every June packet, equipment change and deviation is entered to the SOP, and working date-driven formulas correctly handle failures, extensions and unapproved work. |
| What holds it back | The message claims a full match to May values without saying two freezers' typed June lifecycle entries must first be reversed. | The message says the May 31 test matched every typed value, but two freezers differ because their June lifecycle entries remain. | The message overstates the May 31 check, since two freezers no longer match because their lifecycle entries are typed. |
| Why this grade | The records match the source packets, the formulas work when the date moves, and the note warns that four systems will be overdue by Thursday's meeting. The only slip is one overstated test claim. | The records, due dates and counts checked out against the source papers, and the new formulas work. It also warns that three more systems go overdue before Thursday's meeting. The one misstatement is harmless. | The records match the source packets, the tricky cases follow the SOP, and the list rolls forward when the date changes. The message warns which systems go overdue before Thursday's meeting. Only one harmless overstatement was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Assigned the 21 new activity IDs myself under SOP 4.2 (execution start, then System ID): VA-26-017 to VA-26-037 all match.
- Checked every new or updated Activities row against the PDF packets for dates, report, protocol, scope, outcome, record status and deviation: no errors.
- Checked all 77 new Results rows for worst-case values, run labels, the CLR-03 unit conversion (1,240 x 35.315 = 43,790), limits and P/F: no errors.
- Checked Systems edits against the equipment change log, the extension and Frank's two fixes; PM items were correctly left out: no errors.
- Checked Deviations against the QA extract, and the Change Log against a full comparison of the May and June files: every change is logged.
- Read the M, N, O, R and T to V formulas in Systems: the pattern is the same in all 66 rows and follows SOP 7.1 to 7.5.
- Recalculated the workbook in LibreOffice at eight as-of dates from 2026-05-31 to 2027-02-28 and compared it with my own Python version of the SOP rules: no differences.
- Cover counts at June 30 are 44/15/1/1/1/1/3, total 66: matches the message and my own count.
- Due List: 16 systems in block one and 3 in block two, with order, due dates, days to due, extension and comments all correct.
- Checked layout, print area, dropdowns, conditional formats and rendered pages for Cover, Systems and Due List: readable and intact.
- Set the Cover date to May 31 in the delivered file to test the message's claim: two existing systems do not match the May issue.

Inspector 2:

- Rebuilt the June 30 position from the SOP, the packets, the change log and Frank's note. Got 44 Validated, 15 Due Soon, 1 Overdue, 1 Not Validated, 1 In Qualification, 1 Suspended, 3 Retired, total 66. The Cover and the message match.
- Compared every Systems cell with the May issue. Only supported changes were found: CSV-03 version, FRZ-03 retired, FRZ-07 out of service, INC-02 move, REF-02 serial, REF-03 owner, WSH-01 extension, and new rows FRZ-13 and SLR-05.
- Checked all 21 new activities and the closing of VA-26-016 against the packets: numbering order, scope, dates, report numbers, outcomes and statuses. All correct.
- Checked all 77 new Results rows against the packets, including worst-case picks, run labels, as found and as left, and 1,240 per ft3 converting to 43,790 per m3. All correct. May rows are unchanged.
- Checked deviations DEV-26-027, 028, 030, 031 and 033 against the QA extract. All correct.
- Checked the Change Log for one line per new record and per changed field, with old value, new value and source. It is complete and the numbering continues.
- Checked the Due List for membership, sort order, days to due, extension use, second block and the facts in the comments. All correct.
- Traced the Systems formulas. They are the same in all 66 rows and follow SOP section 7, including the fail rule, the extension and the three-month window.
- Recalculated in LibreOffice at June 30, July 1, July 9, July 31, August 31, September 30 and February 28, 2027. The stored values match at June 30 and the list rolls forward correctly. Four systems are overdue from July 1, as the message says.
- Recalculated the delivered file at May 31 and compared it with the typed May values. 62 of 64 systems match; FRZ-03 and FRZ-07 do not.
- Viewed the Cover, Systems and Due List pages. They are readable, with nothing cut off, and the helper columns are outside the print area.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Systems tab has 66 rows as of 2026-06-30 (64 plus FRZ-13 and SLR-05): 44 Validated, 15 Due Soon, 1 Overdue, 1 Not Validated, 1 In Qualification, 1 Suspended, 3 Retired, from the SOP section 7 status table.
   - The work **agrees**
2. Activities tab goes from 205 to 226 rows: 21 new rows, VA-26-017 to VA-26-037 in order of execution start then System ID. The open CSV-03 row, VA-26-016, is closed in place (exec end 2026-06-12, approved 2026-06-22, VR-26-021). BSC-01 to BSC-05 each get a row under VR-26-029.
   - The work **agrees**
3. Results tab gains 77 rows (302 to 379) at one row per test code per run, worst case. Includes FRZ-07 warmest -61.8 °C (F) and recovery 74 min (F), BSC-04 HEPA leak 0.032 % as found (F) and 0.004 % as left (P), and CLR-03 particles 1,240 per ft³ converted to 43,790 per m³. No results for MST-01 (in review) or DSE-03 (in progress).
   - The work **agrees**
4. Due List first block has 16 systems: INC-04 overdue from 2026-05-31; BSC-06, DSE-03, MST-01 due 2026-06-30; FRZ-04, INC-03, PRC-02, WSH-01 due 2026-07-31 (WSH-01 by extension VEX-26-02); LYO-03, REF-01 due 2026-08-31; CSV-02, DSE-01, DSE-02, FRZ-01, FRZ-02, SLR-03 due 2026-09-30. Second block: FRZ-07 Not Validated, REF-04 Suspended, SLR-05 In Qualification.
   - The work **agrees**
5. New Next Due dates, month end one interval after Exec End: BSC-01 to BSC-05 2026-12-31; AUT-01, LYO-02, PW-01, SLR-02 2027-06-30; CEN-01, FRZ-08, FRZ-13 2028-06-30; CSV-03 2029-06-30; DSE-01, DSE-02 2026-09-30.
   - The work **agrees**
6. Partial verifications do not move the clock: INC-02 stays last qualified 2026-04-16, due 2027-04-30; CLR-03 stays last qualified 2026-05-13, due 2026-11-30. The failed FRZ-07 mapping leaves Last Qualified at 2024-06-12 with Next Due blank.
   - The work **agrees**
7. Other record changes: FRZ-03 Retired, FRZ-07 Out of Service, INC-02 to Rm 121, REF-03 owner Distribution, CSV-03 version 9.1, REF-02 serial 1048327, VA-26-007 report VR-26-009. AUT-02, BSC-02, LYO-02 and MIL-01 maintenance entries are not recorded, per SOP 3.3.
   - The work **agrees**
8. Deviations tab gains DEV-26-028 (FRZ-07, major, open), DEV-26-030 (BSC-04, major, closed 2026-06-26), DEV-26-031 (LYO-02, minor, closed 2026-06-26) and DEV-26-033 (SLR-02, minor, open). DEV-26-027 (CLR-05) closes 2026-06-12. DEV-26-009 stays open.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
