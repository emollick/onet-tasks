# Review the ditch station guide before release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14647

> **O\*NET task:** Review software documentation to ensure technical accuracy, compliance, or completeness, or to mitigate risks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a draft configuration and Modbus guide for a ditch flow monitoring station against its new firmware, correct it in Word, and complete the company's review record. |
|:---|:---|
| Employer (invented) | Cabresto Telemetry, Inc., Questa, NM |
| To hand over | Marked-up Word guide and completed Excel review record |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **25 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 23 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Rojas, Quality Assurance Manager <jrojas@cabrestotelemetry.com>  
> **To:** Ama Wilson, QA Analyst <awilson@cabrestotelemetry.com>  
> **Cc:** Zachary Reed; Otis Stone  
> **Date:** Thursday, April 16, 2026, 8:14 AM  
> **Subject:** FW: UM-210-03 Rev F ready for QA review
>
> Ms. Wilson,
>
> Please carry out the QA documentation review of the draft guide below, in accordance with QP-07. Firmware 4.2 will be released on May 4, and the guide goes to the printer on April 27.
>
> Please return two files to Mr. Reed, with a copy to me, by the close of business on Tuesday, April 21:
>
> 1. The guide in Word (.docx), with your corrections as tracked changes and your comments in place.
> 2. The completed review record, form QF-07 (.xlsx), all four sheets. Ms. Weaver will rely on your disposition when she decides on release, so please leave only the release approval block blank.
>
> Everything you need is in the review folder. Mr. Johnston's bench session was run on the release candidate, so you need not repeat it.
>
> Thank you,  
> Judy Rojas
>
> ---------- Forwarded message ----------  
> **From:** Zachary Reed, Technical Writer <zreed@cabrestotelemetry.com>  
> **To:** Judy Rojas  
> **Date:** Wednesday, April 15, 2026, 4:02 PM  
> **Subject:** UM-210-03 Rev F ready for QA review
>
> Ms. Rojas,
>
> The draft of the CT-210 Configuration and Modbus Reference Guide, Rev F, is ready for review. I worked from the Rev E file and updated it for firmware 4.2. Mr. Arnold has checked the wiring and electrical details, and Mr. Stone is reading the descriptions of internal behavior separately.
>
> The folder also holds Mr. Stone's interface export and change request list for 4.2, and Mr. Johnston's bench session with the log file he exported on April 13.
>
> Respectfully,  
> Zachary Reed
>
> **Attachments:**  
> UM-210-03_RevF_draft.docx  
> CT210_4.2.0-rc3_interface_export.xlsx  
> CT210_4.2_change_requests.xlsx  
> CT210_rc3_bench_session.txt  
> 210-0417_20260413.csv  
> QP-07_documentation_review.pdf  
> QF-07_review_record_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [210-0417\_20260413.csv](inputs/210-0417_20260413.csv) · CSV table, 17 KB
- [CT210\_4.2.0-rc3\_interface\_export.xlsx](inputs/CT210_4.2.0-rc3_interface_export.xlsx) · Excel workbook, 19 KB
- [CT210\_4.2\_change\_requests.xlsx](inputs/CT210_4.2_change_requests.xlsx) · Excel workbook, 8 KB
- [CT210\_rc3\_bench\_session.txt](inputs/CT210_rc3_bench_session.txt) · text, 7 KB
- [QF-07\_review\_record\_blank.xlsx](inputs/QF-07_review_record_blank.xlsx) · Excel workbook, 11 KB
- [QP-07\_documentation\_review.pdf](inputs/QP-07_documentation_review.pdf) · PDF, 39 KB
- [UM-210-03\_RevF\_draft.docx](inputs/UM-210-03_RevF_draft.docx) · Word document, 163 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QF-07\_UM-210-03\_RevF.xlsx](output/QF-07_UM-210-03_RevF.xlsx) · Excel workbook, 21 KB
- [UM-210-03\_RevF\_draft\_QA\_review.docx](output/UM-210-03_RevF_draft_QA_review.docx) · Word document, 173 KB

UM-210-03\_RevF\_draft\_QA\_review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="UM-210-03_RevF_draft_QA_review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="UM-210-03_RevF_draft_QA_review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Zachary Reed  
> **Cc:** Judy Rojas; Otis Stone  
> **Subject:** RE: UM-210-03 Rev F, QA review: revise and resubmit
>
> Mr. Reed,
>
> The QA review of UM-210-03 Rev F is complete. The disposition is **Revise and resubmit**, with 5 Critical, 27 Major and 4 Minor findings. The guide must not go to the printer until a corrected draft has passed a second review.
>
> **Critical findings**
> - **5, Section 2.3:** The warning to remove the battery fuse comes after the wiring steps.
> - **19, Table 15:** The K value for the 9 in. flume should be 3.07, not 3.70. The printed value gives flow 21% too high.
> - **23, Section 7.2 and Tables 18 and 26:** The log holds 122,880 records, not 163,840. A reader who plans exports from the old figures will lose records.
> - **27, Table 20:** The running total register is now uint32 with a scale of 0.001, not float32.
> - **33, Section 10:** The guide says stored records are kept. The update erases them.
>
> **What you need to do**
> - The corrections are tracked changes, and each comment starts with its finding number. With all of them accepted, the settings, registers, bits and messages match the build.
> - Please check the new text in Sections 3.2, 10.1 and 10.2 most closely, because I wrote more there.
> - Update the Contents after you accept the changes.
> - The guide goes to the printer on Monday, April 27. A corrected draft by Thursday, April 23 would leave Friday for the second review.
>
> **Questions for Mr. Stone**
> 1. Is the build as intended for findings 15, 19, 28 and 29? No change request explains these differences. The bench results support the build on all but 15, the LVL.WARMUP default (3 s in the build, 5 s in the draft).
> 2. Does an updated station keep its old PWR.CUTOFF of 10.5 V? The bench output suggests that it does. If so, Section 10.2 needs one more line; the wording is in comment 34.
> 3. Can a settings file saved on 4.1 be loaded safely on 4.2? It holds ALM.DELAY in minutes.
>
> A few statements have no source that QA can check, such as recovery mode and the 6-minute export. They are listed under item 5.6 of the checklist for Mr. Stone.
>
> **For Mr. Arnold:** Finding 6 adds a step to refit the battery fuse. Please confirm the wording.
>
> **For Ms. Rojas**
> - I dated the review April 16 in the form and in the tracked changes. Please correct the form if your records differ.
> - The release approval block is blank.
> - The review holds for build 4.2.0-rc3. If the released build changes a setting, register, message or limit, the guide must be checked again.
>
> Ama Wilson
>
> **Files are in /work/output:**
> - UM-210-03_RevF_draft_QA_review.docx
> - QF-07_UM-210-03_RevF.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 1 |
| Without it | 23 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The corrections I checked match the test evidence, and the verdict to revise and review again is right. The two open questions are already written beside the relevant steps, so the writer will settle them before that second review.
- **Nothing** (the middle answer). The review finds the serious errors, gives exact corrections backed by evidence and rightly sends the guide back. The two loose questions are already put to the firmware engineer in comments, and a second review follows before printing.
- **Nothing**. The corrections match the software build and test records, and the verdict to revise and review again is right. The open questions are already put to the engineer in the guide's comments, so the small gaps change nothing.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Add a fifth release condition to the record's disposition: the firmware engineer confirms whether settings saved on 4.1, with alarm delay in minutes, load safely on 4.2. (7 minutes)
  - Tell readers in the guide's update list that stations keep their saved shutdown voltage and how to set 10.8 V; match the comment, finding 34 and coverage entry. (15 minutes)
- **23 minutes** (counts)
  - Add to the release conditions, and to finding 35, that the firmware engineer must confirm whether settings saved on 4.1 load safely on 4.2, or the guide must warn against it. (8 minutes)
  - Add to the guide's update effects that stations keep their saved shutdown voltage, with how to set 10.8 V; change the record to partly covered and update finding 34 and its comment. (15 minutes)
- **25 minutes**
  - Add a fifth release condition: the firmware engineer confirms whether settings saved on 4.1 load safely on 4.2. Flag it on finding 35 and in the guide comment. (10 minutes)
  - Change the shutdown-voltage entry to partly covered, linked to finding 34. State in that finding and the guide's update list that stations keep their saved value; reword the comment. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The release conditions list only four points for the firmware engineer to confirm. They omit the reviewer's own open question, left only in a guide comment: whether settings saved on firmware 4.1, with the alarm delay in minutes, load safely on 4.2. *(missing)*
2. The record marks the new 10.8 V shutdown default as fully covered. The bench log shows updated stations keep their saved value, so many stay at 10.5 V. The new list of update effects omits this, and it is raised only as a question. *(missing)*

Slips that would do no harm:

1. The checklist says the command that erases the log appears only in the command table and no procedure uses it. The guide's message table tells readers to enter it when the log is 90% full, after exporting. *(fact or figure)*

The verdict: A thorough, accurate review: it catches the dangerous errors, gives exact tracked corrections and rightly sends the guide back. Its weak point is the release summary, which leaves out two open questions about updated stations that the person approving release needs to see.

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
| What it does best | Finds 36 real faults, including log erasure, the wrong flume factor and swapped alarm bits, each with exact replacement text, source and tracked change. | It catches 36 real faults, each with exact replacement text, a named source, and a matching tracked change and numbered comment in the guide. | It finds 36 real faults, traces each to a source, and gives exact replacement text in both the guide and the record. |
| What holds it back | Two open questions for the firmware engineer, on old settings files and the kept shutdown voltage, sit in guide comments rather than the release conditions. | Two open questions about updated stations, old settings files and the kept shutdown voltage, sit in comments instead of the release conditions. | Two open firmware questions, on old saved settings and the kept shutdown voltage, sit in guide comments instead of the release conditions. |
| Why this grade | It checks the guide thoroughly against the build and bench results, fixes nearly every fault in place, and reaches the right decision. The two under-reported questions are still visible to the author, and a second review follows. | It finds the dangerous errors, such as the erased log, wrong flume factor and wrong total register, and fixes them ready to use. The disposition is right. The two under-reported questions are still visible to the author. | It catches the dangerous errors, including data loss, wrong flow and wrong totals, and fixes them in place with the correct disposition. The two under-reported questions are still raised with the engineer, and a second review is required anyway. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The review catches the serious errors, gives exact corrections and rightly stops printing. Both open questions already reach the writer and firmware engineer, and a second review follows, so the form's small gaps change nothing.
- **Nothing** (the middle answer). The review catches the dangerous errors, gives exact corrections and rightly blocks printing until a second review. The two open questions already reach the firmware engineer in the message and comments, so the small gaps in the form change nobody's next step.
- **Nothing**. The review catches the guide's serious errors, gives exact corrections and rightly sends it back for a second review. The two open questions are already put to the firmware engineer, so the small gaps in the form change nothing.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **23 minutes**
  - Add the unanswered question about loading settings saved on 4.1 to the form's list of items to settle before release, and to the related finding and checklist remark. (8 minutes)
  - Add a tracked line to the update section saying the saved shutdown voltage stays and how to set 10.8 V; then correct the form's coverage entry, finding, comment and message. (15 minutes)
- **25 minutes** (counts)
  - Add the open question about loading 4.1 settings files on 4.2 to the form: as a condition before release, in finding 35 marked for firmware confirmation, and in the procedures remark. (10 minutes)
  - Add a tracked line in Section 10.2 saying updated stations keep their saved shutdown voltage, normally 10.5 V, and how to set 10.8 V; then correct the form, comment and message to match. (15 minutes)
- **25 minutes**
  - Add the unanswered question about loading 4.1 settings files on 4.2 to the form's release conditions, checklist and finding 35, marked for the firmware engineer to confirm. (10 minutes)
  - Add a tracked line in Section 10.2 saying updated stations keep their saved shutdown voltage, then correct the form's coverage entry and finding 34, the comment and the message. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The review form never mentions an open safety question: whether settings saved on firmware 4.1 load correctly on 4.2, where the alarm delay changed from minutes to seconds. It appears only in a comment and the message, so the release manager relying on the form could miss it. *(missing)*
2. The form marks the new battery shutdown voltage as fully covered. The bench record shows updated stations keep their old value, normally 10.5 V rather than 10.8 V. The update section should say so, but the reviewer left it as a question. *(missing)*

Slips that would do no harm:

1. A checklist remark says the command that erases the log appears only in the command table. The guide's message table also tells readers to use it when the log is 90% full, after exporting. *(fact or figure)*

The verdict: A thorough, accurate review: it catches the serious errors, gives exact tracked corrections and rightly sends the guide back. Its weak spot is two firmware update points, the old shutdown voltage and reloading old settings files, which the sign-off form understates or omits.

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
| What it does best | It finds 36 well-sourced faults, including all the dangerous ones, and fixes each with exact wording as tracked changes tied to numbered comments. | It finds 36 sourced errors and fixes each in real tracked changes with exact replacement text, including the hidden ones no change request explains. | It catches nearly every mismatch between guide and build, with exact replacement text, named sources, tracked changes and numbered comments that match the form. |
| What holds it back | The form omits the open question about loading old settings files and marks the battery shutdown voltage change as covered when updated stations keep the old value. | The form omits the open question about loading old settings files, and marks the battery shutdown change covered although updated stations keep the old value. | The form the release manager relies on omits the open question about loading old saved settings, and marks the shutdown voltage change as fully covered. |
| Why this grade | The decision is right, the corrections match the product evidence, and the writer can use them directly. Most reviewers would miss several of these faults. The two gaps are raised in comments and the message, so little is lost. | It catches the dangerous errors, corrects them exactly, completes the form and rightly blocks printing. The two gaps are raised as questions in the comments and message, and a second review is already required. | It reaches the right decision, finds 36 well-evidenced faults including the dangerous ones, and fixes them in place. Two upgrade questions are underplayed in the form, but both are raised in the comments and message. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says "All 281 flows in 210-0417\_20260413.csv agree with 3.07." Only 264 rows test the K value. The other 17 are recorded as zero flow because head is below FLW.MIN\_HEAD.
  - Dropped: Recomputed all 281 rows by the guide's method, with zero flow below FLW.MIN\_HEAD: every one matches K 3.07. The statement holds.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reviewed the draft independently against the export, change requests, bench session and QP-07; every error I found is in the findings list.
- Rejecting all tracked changes gives back the original draft text; nothing was changed untracked.
- Accepted all changes and compared with the export: all 57 settings, 30 registers, 19 messages and 13 bits match.
- Recalculated the weir, flume and gpm examples, Table 18 days and the 21% error: all correct.
- Recalculated the Modbus check bytes for the 40010 request and response and the LEVEL example: all correct.
- Checked the log file: flows of 0.05 ft head and above fit K = 3.07; Alarm = 4 at 14:00 on April 12 is confirmed; 17 rows are zero flow.
- Finding counts (5 Critical, 27 Major, 4 Minor, 4 Confirm) agree across the form, the message and the comments.
- Page numbers in the findings match a rendering of the draft; both figures agree with their text and tables.
- All 16 user-visible change requests are on the CR coverage sheet; release approval is blank; form text and formulas are intact.
- Rendered the accepted guide: step numbers, caution, warning and lists in 2.3 and 10.2 read correctly.
- Traced the three questions to Mr. Stone into the form: the config load question is absent, and the PWR.CUTOFF question is only a remark.

Inspector 2:

- Compared every setting, register, bit, message, rating and log field in the build export with the guide as it reads once all changes are accepted: all match
- Rejected all tracked changes by script: the body text returns to the original draft exactly. The deleted row and deleted paragraphs are properly tracked
- Recalculated the worked examples: V-notch 0.492 cfs, rectangular weir 2.925 cfs, 9 in. flume 1.477 cfs. The corrections are right
- Recalculated days to fill for 122,880 records at 1, 5 and 15 minutes (85, 426, 1,280): correct
- Recalculated the Modbus check bytes for the level and alarm delay examples, and decoded the 3.47 float: all correct
- Checked the log file: 281 records. Flows follow K = 3.07 except where head is below 0.05 ft and flow is recorded as zero. The fast rise on 12 April gives Alarm = 4
- Compared regulatory statement A.1 with QP-07 Appendix A by script: word for word. A.2 was added correctly
- Counted findings by severity (5 Critical, 27 Major, 4 Minor, 4 to confirm with Firmware): the form, the formulas and the message agree
- Checked CR coverage: all 16 user-visible change requests are listed, including the deferred one
- Checked page and section references in the findings against the rendered 20-page draft: correct where checked
- Checked Figures 1 and 2 against the text and Table 2: they agree. All 26 tables and both figures are mentioned in the text
- Compared the form with the blank: no template text or formula was changed, and the release approval block is blank
- Compared the new update steps with the bench session: the order, the ERASE prompt and the Configure PIN prompt match

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Disposition is 'Revise and resubmit' (QP-07 Section 8: one or more Critical or Major findings). About 26 to 30 findings, depending on how causes are grouped.
   - The work **agrees**
2. Firmware update, Section 10 (the most serious finding, Critical): the draft says stored records are kept, but the update erases them (CR-0412, W05, bench session). A caution and a 'log export' step must come before 'update', and the typed ERASE confirmation and the new-PIN prompt must be added. Minimum supply is 12.0 V, not 11.5 V (10.1 and message E11). Direct update works only from 4.0.0 or later; 3.x stations go to 4.0.3 first (CR-0398).
   - The work **agrees**
3. Wrong water quantities (Critical): 9 in. Parshall K is 3.07, not 3.70 (export Ratings; the draft's own example and the bench 'calc flow' give 1.477 cfs at 0.62 ft). The rectangular weir example is 3.33 x 2.91 x 0.45^1.5 = 2.93 cfs, not 3.02 (end contractions were left out). TOTAL 30005-30006 is uint32 x 0.001 AF, not float32 (CR-0410).
   - The work **agrees**
4. Settings tables against the export: COM.BAUD default 19200 not 9600 (CR-0391; Section 8.1 already says 19200); ALM.DELAY 0 to 3600 s, default 120, not 0 to 60 min, default 2 (CR-0401; also 6.2 example becomes 600, Table 21 units, 8.6 example response 00 78); CEL.PROTO is HTTPS or SFTP, FTP and CEL.FTP\_PASV removed, also in 7.4 (CR-0388); FLW.TABLE\_N up to 50, also in 5.4 (CR-0396); LVL.WARMUP default 3 s not 5 (no CR, confirm with Firmware). Missing: SYS.LANG (CR-0394), COM.MB\_WRITE (CR-0407), SEC.LOCK\_N and SEC.LOCK\_T (CR-0405).
   - The work **agrees**
5. Security: default PINs 1000 and 2100 are printed in 3.2 and Table 13; 4.2 has no factory PINs, the user sets a 6 to 8 digit Configure PIN at first connection, and Operate access is off until its PIN is set (CR-0405, QP-07 item 5.9). Section 8.4 says Modbus writes are always accepted; they are refused with exception 01 unless COM.MB\_WRITE is ON (CR-0407).
   - The work **agrees**
6. Log: capacity is 122,880 records, not 163,840 (7.2, Table 18, Table 26), so days to fill are 85, 426, 1,280, 2,560 and 5,120 at 1, 5, 15, 30 and 60 min. Table 17 lacks DayTotal\_AF (column 5) and Qual (column 10), giving ten columns as in the sample CSV (CR-0412). 'LOG.INTERVAL' in 7.2 should be LOG.INT.
   - The work **agrees**
7. Modbus differences with no CR, to mark 'Confirm with Firmware': BATT scale is 0.01, not 0.1; alarm word bit 2 is rate of rise and bit 3 is low battery (draft has them reversed). The request address for 40010 is 0x0009, not 0x000A (request 01 03 00 09 00 01 54 08, response 01 03 02 00 78 B8 66). Messages E12, E14 and W05 are missing.
   - The work **agrees**
8. Completeness and compliance: Section 6.4 (text messages, ALM.SMS\_ settings) describes CR-0409, deferred to 4.3, and must come out; the footer says Rev E, Firmware 4.1, and the revision history has no Rev F entry; the 47 CFR 15.21 statement (QP-07 A.2) is missing; the battery fuse warning in 2.3 stands after the steps. Minor: 6.1 should cite Table 23; 7.4 should cite Section 4.3; 'the the' in 2.1; 'recieve' in 7.4. CR coverage has 16 user-visible CRs: 0385, 0399, 0403, 0415 and 0418 are covered, 0391 partly, the others not, and 0409 is deferred but described.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
