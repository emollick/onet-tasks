# Build the nurses' single wound log workbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › everyday assignment for O\*NET task 18093

> **O\*NET task:** Develop, implement, or evaluate health information technology applications, tools, processes, or structures to assist nurses with data management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel wound log that replaces two nurses' separate spreadsheets, carries over their records, and produces weekly facility reports, with a one-page instruction sheet. |
|:---|:---|
| Employer (invented) | Quiver River Wound Care, LLC, Ruleville, MS |
| To hand over | Excel workbook and one-page Word instruction sheet |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **25 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **QUIVER RIVER WOUND CARE, LLC: SERVICE REQUEST**
>
> **Ticket:** QR-2026-0071  
> **Submitted:** Friday, July 17, 2026, 9:12 a.m.  
> **Requested by:** Angela Simmons, RN, CWOCN, Clinical Director (asimmons@quiverriverwoundcare.com)  
> **Assigned to:** Clinical Informatics  
> **Subject:** Single wound log workbook for the rounding nurses  
> **Needed by:** Monday, July 20, 2026, start of rounds week
>
> Please build one Excel workbook to replace the two wound logs that Ann Cunningham and Selam Marquez now keep separately. Ann, Selam and Hassan Rose will use it from July 20, and Jorge Boyd will print the facility reports from it.
>
> The workbook is to provide:
>
> 1. Entry of new wounds and of weekly round findings, following WC-04 and the points agreed at the July 13 staff meeting.
> 2. Every entry from both logs since June 1, carried over and coded to WC-04. Where an old entry had to be corrected or was left out, please list it on its own sheet with the original entry, what was done and the reason. Simple rewording of abbreviations need not be listed.
> 3. Automatic calculation of area, reduction since baseline, PUSH score and the review criteria.
> 4. The weekly facility report, by facility and week, in the layout now sent to Sunflower Bend.
> 5. My Friday review list. Please leave the review date set to July 17, 2026.
>
> Please also prepare the one-page instruction sheet for the rounds binders, written for the nurses.
>
> **Deliver:** the workbook (.xlsx, no macros) and the instruction sheet (.docx).
>
> **Attachments**
>
> - Cunningham_wound_log_SFB.xlsx
> - Marquez_wound_log_CBN_LRC.xlsx
> - WC-04_Wound_Documentation_Standard.docx
> - WC-04A_Bedside_Round_Sheet.pdf
> - Weekly_Wound_Report_SFB_2026-07-06.pdf
> - Staff_meeting_notes_2026-07-13.docx
>
> Respectfully,  
> Angela Simmons

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cunningham\_wound\_log\_SFB.xlsx](inputs/Cunningham_wound_log_SFB.xlsx) · Excel workbook, 10 KB
- [Marquez\_wound\_log\_CBN\_LRC.xlsx](inputs/Marquez_wound_log_CBN_LRC.xlsx) · Excel workbook, 11 KB
- [Staff\_meeting\_notes\_2026-07-13.docx](inputs/Staff_meeting_notes_2026-07-13.docx) · Word document, 37 KB
- [WC-04A\_Bedside\_Round\_Sheet.pdf](inputs/WC-04A_Bedside_Round_Sheet.pdf) · PDF, 3 KB
- [WC-04\_Wound\_Documentation\_Standard.docx](inputs/WC-04_Wound_Documentation_Standard.docx) · Word document, 40 KB
- [Weekly\_Wound\_Report\_SFB\_2026-07-06.pdf](inputs/Weekly_Wound_Report_SFB_2026-07-06.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Quiver\_River\_Wound\_Log\_2026.xlsx](output/Quiver_River_Wound_Log_2026.xlsx) · Excel workbook, 879 KB
- [Wound\_Log\_Instruction\_Sheet.docx](output/Wound_Log_Instruction_Sheet.docx) · Word document, 38 KB

Wound\_Log\_Instruction\_Sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Wound_Log_Instruction_Sheet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've built the workbook and the one-page instruction sheet for the rounds binders. I tested the workbook in LibreOffice, not in Excel itself. Please open it on one of the laptops before Monday, key one test line and delete it, and print one report.
>
> **Carry-over**
> - The old logs hold 136 entries. I carried over 135, for 25 wounds, and left out one exact duplicate (Ann's June 23 entry for SFB-0507-1).
> - Eight entries were corrected. They are on the sheet "Old log corrections" with the original entry, what was done and the reason.
> - Set to Sunflower Bend and the week of July 6, the report gives the same figures as the one you attached.
>
> **For you to check**
> - **CBN-0118-2 (R heel):** it was logged as Stage 2 on July 1 and July 8. I restored Stage 3, since WC-04 does not allow backward staging.
> - **LRC-0021-1 (sacrum):** the stage column was blank after the wound was staged 4 on June 25. I entered Stage 4 for July 2, 9 and 16.
> - **Reports already sent:** Cassidy Bayou and Lehrton Road reports for those weeks may show the old stages. I did not have copies to compare.
>
> **Your review list for July 17 has seven wounds**
>
> | Criterion | Wounds |
> |---|---|
> | Stalled | SFB-0388-1, SFB-0412-2, CBN-0130-1, CBN-0142-1 |
> | Stalled and larger | LRC-0034-1 (up 16%, purulent drainage; the log says the NP was called) |
> | Larger | SFB-0544-1 (up 28%) |
> | Not measured | SFB-0350-1 (in hospital, last measured June 30) |
>
> **Using it**
> - **One person at a time:** on the shared drive, only one person can key at once. Anyone else will see it as locked or read-only, so Ann and Selam should agree on times.
> - **Facility report:** Jorge picks the facility and the week, then prints. The sheet warns him about open wounds with no entry that week, incomplete lines, or more than 15 wounds. The footnote stays at the bottom of the page when fewer wounds are listed. The report date is that week's Friday unless he types another.
> - **Wound numbers:** Selam's log had none, so I assigned them by the WC-04 rule. These and the abbreviation coding are on the sheet "Old log coding".
> - **PUSH:** an open wound so small that its area rounds to 0.0 scores 1 for size. WC-04 does not cover this case, so tell me if you want it handled differently.
> - **Locked cells:** there is no password. Use Review > Unprotect Sheet.
>
> Files are in /work/output:
> - Quiver_River_Wound_Log_2026.xlsx
> - Wound_Log_Instruction_Sheet.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | 35 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All old entries are carried over, and trial entries gave correct scores, facility report and review list. The lingering size warning is rare, only a reminder, and blocks nothing. The abdomen wording slip changes no record.
- **Nothing** (the middle answer). The old entries are carried over, and the sample facility report comes out with matching figures. The lingering size warning is only a prompt to recheck: it changes no figures and does not stop printing.
- **Nothing**. Old entries are carried over, and the July 6 report matches the one already sent. The size warning that stays on is only a reminder to recheck; it changes no figures and does not stop printing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Add a "size rechecked" confirmation to each entry line that clears the warning and the report's count, then explain it in the message and the nurses' instruction sheet.
- **35 minutes** (counts). Let nurses confirm a rechecked size, for example with set words in the note, so the message clears on all 1,000 lines; add this to the instruction sheet and test.
- **35 minutes**. Let nurses mark a size as rechecked, so the message clears on that line and in the report count, then explain this in the message and instruction sheet and test it.

**Confirmed mistakes**

Mistakes that matter:

1. A wound that has truly more than doubled in size keeps a "Check the size" message that cannot be cleared. Nurses are told to fix every message, and the report says to correct it before printing. They need a way to confirm a rechecked size. *(reasoning or advice)*

Slips that would do no harm:

1. The sheet explaining how old entries were coded says the abdomen wound had no side in the old logs. Ann's log called it "mid abd". The value entered, Midline, is still correct. *(fact or figure)*

The verdict: The workbook carries over both logs accurately, and its scores, review list and weekly reports are correct. Its one real weakness is that a genuine sharp worsening stays flagged as an error, with no way for the nurse to confirm it.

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
| What it does best | All 135 valid old entries are carried over and coded correctly, and the July 6 report reproduces the figures already sent to Sunflower Bend. | All old entries are carried over correctly, and the weekly report reproduces last week's Sunflower Bend report figure for figure. | It carries over all old entries correctly, reproduces the existing Sunflower Bend report figure for figure, and catches keying errors line by line. |
| What holds it back | A wound that has truly more than doubled keeps a "Check the size" message that nurses are told to fix but cannot clear. | A wound that has truly more than doubled in size keeps a warning the nurse cannot clear, though the instructions say to fix every message. | A wound that has truly more than doubled keeps a "Check the size" message that nurses have no way to clear. |
| Why this grade | It works on day one: test entries flowed correctly to the report and review list, old-log errors were caught and explained, and the nurse sheet is plain. The one stuck warning is rare and changes no figures. | The workbook does everything requested, calculates correctly, catches the hidden errors in the old logs and suits nervous spreadsheet users. The one stuck warning is rare, does not change any figure and is easily explained. | Everything asked for is there and works: clean entry, 135 entries carried over with corrections explained, correct scores, a matching report and a correct review list. The stuck warning is a rare annoyance and blocks nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All old entries are carried over, the July 6 report matches the one sent, and test entries calculated correctly. The one missed warning needs an unlikely wrong pick from a list, and the nurse sees the last stage alongside.
- **Nothing** (the middle answer). Old entries carried over correctly, and the calculations, facility report and Friday list work as asked. The missed warning needs an unlikely keying mistake, affects no current entry, and the instructions already say to keep the stage.
- **Nothing**. Old entries carried over correctly, the sample report's figures are reproduced, and test entries calculated properly. The one gap needs an unlikely mis-pick, with the previous stage shown on the same line, so nurses can start Monday.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Extend the line check on all 1,000 entry rows to warn when DTPI follows an earlier Stage 3, Stage 4 or Unstageable, then test it and confirm valid old entries stay clear.
- **25 minutes** (counts). Extend the "Check this line" formula on all 1,000 Rounds lines to warn when a wound earlier recorded as Stage 3, 4 or Unstageable is entered as DTPI, then test each case.
- **25 minutes**. Extend the line check so DTPI after an earlier Stage 3, Stage 4 or Unstageable entry shows a warning, copy it to all 1,000 lines, and test allowed stage changes.

### Confirmed mistakes

Mistakes that matter:

1. The check against staging a pressure injury backward misses one case: a Stage 3, Stage 4 or Unstageable wound keyed as DTPI (deep tissue injury) shows no warning and loses its PUSH score. The instruction sheet tells nurses a blank check means the line is complete. *(does not work)*

The verdict: The workbook carries over both old logs accurately, and its scores, review list and facility reports are correct and ready to use. One safeguard has a gap: a serious pressure injury can be wrongly re-entered as a deep tissue injury without any warning.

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
| What it does best | Carries over all 135 valid old entries, finds the hidden log errors, and reproduces the attached facility report figure for figure. | Carries over all the old entries correctly, documents every correction, and reproduces the existing Sunflower Bend report figure for figure from a simple pick-and-print sheet. | All 136 old entries are accounted for, corrections are explained, and the report reproduces the attached July 6 Sunflower Bend figures exactly. |
| What holds it back | A Stage 3, 4 or Unstageable wound keyed as a deep tissue injury gets no warning and silently loses its PUSH score. | A Stage 3, 4 or Unstageable wound mistakenly keyed as deep tissue injury gets no warning and loses its PUSH score. | A Stage 3, 4 or Unstageable wound mistakenly keyed as deep tissue injury gets no warning and loses its PUSH score. |
| Why this grade | Everything requested is there and works: entry, carried-over records, calculations, facility report, review list and a clear one-page guide. One unusual mis-keyed stage slips past the checks, but most professionals would leave more gaps than that. | Everything requested is there and works when tested: entry, carry-over, calculations, facility report and review list. One unusual keying error slips past the checks, but few professionals would build such thorough checks or documentation. | Nurses could start using it Monday. The old records, calculations, report and review list hold up, and typing mistakes are mostly caught. One unusual staging slip goes unflagged, but it is rare and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-coded all 136 old entries from both logs independently in code and compared them with Rounds (date, initials, wound ID, size, depth, tissue, exudate, dressing): 135 carried, one exact duplicate left out, no differences.
- Corrections sheet: checked all 9 rows against the old logs (duplicate row 28, stage on the two not-seen lines, CBN-0118-2 Stage 2 to 3, the 2025 date, LRC-0021-1 Stage 4) and the row numbers; all correct.
- Old log coding sheet: recounted the stage, tissue, exudate and dressing wordings; the counts agree once the two stages removed from the not-seen lines are allowed for.
- Recalculated the workbook in LibreOffice: area, previous area, baseline, reduction and PUSH follow WC-04 sections 5 and 6.
- Review list for July 17: seven wounds, with the same criteria and figures I worked out myself and as given in the message.
- Weekly report set to SFB and the week of July 6: every figure, count and status matches the attached PDF.
- Weekly report for CBN and LRC, week of June 29: not-seen, refused and discharged wounds are handled as section 8 requires.
- Report filled with 15 wounds: prints on one landscape page with nothing cut off, in the Sunflower Bend layout.
- Keyed trial lines for new, reopened, healed, not-seen, deceased and backward-staged wounds: calculations, pick list, warnings and next-line link work, except one gap in the backward-staging check.
- Protection and capacity: only entry cells are unlocked, there is no password, formulas are filled for 1,000 entries and 150 wounds, and there are no macros.
- Entry column order matches form WC-04A on both the Rounds and Wounds sheets.
- Instruction sheet: one page, and its steps match the workbook.

Inspector 2:

- Carry-over: rebuilt all 136 old entries by code. 135 were carried and 1 exact duplicate was left out. Every date, size, depth and assessor matches.
- Coding: read stage, tissue, exudate, dressing, outcome and status against WC-04 line by line. No miscodes found, and the stage, tissue, exudate and dressing counts on 'Old log coding' all match.
- Corrections sheet: all 9 items are justified by WC-04, and the Rounds row references point to the right entries.
- Wounds: 25 wounds. IDs (including CBN-0118-1/-2 and LRC-0034-1/-2), side, type, acquired and onset agree with the logs.
- Area, previous area, baseline, reduction and PUSH: checked against WC-04 sections 5 and 6, with no differences.
- Review list for July 17, worked out separately: the same seven wounds and criteria as the workbook and message.
- Weekly report: recalculated all 3 facilities for 7 weeks and read six of them. SFB for the week of July 6 matches the PDF in every figure and prints on one landscape page.
- New entries tested: reopened wound, backward stage, missing not-seen reason, second healed entry, skipped wound number, tiny wound, gap in lines and 20 wounds in a week. Results and warnings were correct.
- Build: 1,000 entry lines and 150 wound lines are pre-filled with formulas. Calculated cells are locked with no password, there are no macros, and drop-downs match the WC-04 lists.
- Instruction sheet: one page, and its steps, link names and rules match the workbook and WC-04.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Carry-over: the two logs hold 136 dated entries (SFB 54, CBN 47, LRC 35). One is an exact repeat, so 135 load, for 25 wounds on 22 residents: SFB 10 wounds and 53 entries, CBN 8 and 47, LRC 7 and 35. Four of the 135 are not-seen entries (SFB-0350-1 on 7/7 and 7/14, CBN-0175-1 on 7/1, LRC-0058-1 on 7/2).
   - The work **agrees**
2. Corrections list: (1) SFB-0507-1 on 6/23/26 is typed twice with identical values, one left out; (2) CBN-0097-1 is dated 7/8/2025 between 7/1/2026 and 7/15/2026, corrected to 7/8/2026; (3) and (4) CBN-0118-2 is logged Stage 2 on 7/1 and 7/8, kept at Stage 3 because WC-04 section 4 does not allow backward staging and 7/1 was entered by the LPN.
   - The work **agrees**
3. Status at July 17, 2026: 19 wounds open, 5 healed (SFB-0279-1 on 6/30, SFB-0461-1 on 7/7, CBN-0163-1 on 7/8, LRC-0045-1 on 6/25, LRC-0052-1 on 7/16), 1 discharged (LRC-0058-1 on 7/2).
   - The work **agrees**
4. Review list at July 17, 2026 has 7 wounds. Stalled: SFB-0388-1 (25.8% reduction), SFB-0412-2 (10.2%), CBN-0130-1 (-8.3%), CBN-0142-1 (15.6%), LRC-0034-1 (19.8%), all at 42 days. Larger: SFB-0544-1 (3.00 to 3.84 cm2, up 28%) and LRC-0034-1 (25.96 to 30.08 cm2, up 15.9%), which meets both. Not measured: SFB-0350-1, last measured 6/30, 17 days.
   - The work **agrees**
5. Latest PUSH scores for open pressure injuries: SFB-0350-1 11 (from 6/30), SFB-0388-1 13, SFB-0412-1 10, SFB-0412-2 11, SFB-0533-1 10, SFB-0544-1 8, CBN-0118-1 13, CBN-0118-2 5, CBN-0175-1 8, CBN-0181-1 12, LRC-0021-1 12. No PUSH for LRC-0063-1 (Stage 1), for SFB-0412-2 while DTPI (6/2 and 6/9), or for wounds that are not pressure injuries.
   - The work **agrees**
6. The report sheet set to SFB, week of July 6, reproduces the supplied report: 9 listed, 1 new, 1 healed, 1 not seen; open pressure injuries Stage 2: 1, Stage 3: 3, Stage 4: 1, Unstageable: 1; 3 facility-acquired.
   - The work **agrees**
7. Week of July 13 reports. SFB: 8 listed, 0 new, 0 healed, 1 not seen; Stage 2: 1, Stage 3: 3, Stage 4: 1, Unstageable: 1; 3 facility-acquired. CBN: 7 listed, 0 new, 0 healed, 0 not seen; Stage 3: 3, Stage 4: 1; 1 facility-acquired. LRC: 5 listed, 0 new, 1 healed, 0 not seen; Stage 1: 1, Stage 4: 1; 1 facility-acquired.
   - The work **agrees**
8. Build requirements from the meeting notes: no macros, entry columns in WC-04A order, wound picked from a list with the last size shown, drop-downs for WC-04 lists, calculated cells locked with no password, no formulas to copy down, room for 1,000 entries and 150 wounds, and a one-page landscape report for up to 15 wounds.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [18093-everyday](../../../../grader-tests/18093-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
