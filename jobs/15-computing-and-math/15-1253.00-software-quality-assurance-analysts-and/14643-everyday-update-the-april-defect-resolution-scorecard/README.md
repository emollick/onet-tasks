# Update the April defect resolution scorecard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14643

> **O\*NET task:** Monitor bug resolution efforts and track successes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out April's bug-fix results from tracker exports, list every overdue defect with its next step, and update the monthly scorecard workbook for Thursday's meeting. |
|:---|:---|
| Employer (invented) | Town Creek Home Furnishings, Inc., Tupelo, MS |
| To hand over | Updated Excel scorecard workbook |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **4 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 4 minutes) |
| Judges from other companies say | Gemini 4 Hydrogen: nothing; GPT-6.1 Terra: 3 minutes; Kimi K3.1 Pro: 3 minutes; Muse Ember: 10 minutes; DeepSeek V4.1 Flash: 15 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-118264**  
> **Opened:** Mon 5/4/2026, 8:12 AM  
> **Requested by:** Judith Evans, Software Quality (judith.evans@towncreekhome.com)  
> **Assigned to:** Software QA  
> **Due:** Wed 5/6, end of day  
> **Subject:** April defect resolution scorecard
>
> Need April added to the scorecard. I go over it with Susan Perez and the dev leads Thursday morning and I'm in meetings most of the time until then, so please get it to where I can just open it and go.
>
> In Defect_Resolution_Scorecard_2026.xlsx:
>
> - Fill in the April column on Summary, By application and By severity. Some lines are formulas already, leave those alone.
> - Add a "Past target Apr" sheet, same layout as March. The hold-up, next step, who and by when come out of the comments. If nobody has given a date, put one in and mark it "proposed" so I can push on it Thursday. Keep it short, like I did for March. Outcome stays blank until next month.
> - Fill in the Outcome column on "Past target Mar" so we can show what happened to the 11 we said we'd chase.
> - Write the April note on Summary. It's the only part Susan reads before the meeting. What got better, what's stuck, and the one or two things she can actually unstick for us. She's Director of Applications, so think about what needs somebody at her level.
>
> Exports ran this morning: defects, status history, and comments (comments are only for what was open at some point since 4/1). There are a few May entries in there. Numbers stop at 4/30. If something on the past target list has moved since then, say so in the text.
>
> Counting rules are in SQA-STD-007. Same rules I used for Jan through Mar, so those columns are good to check your method against. Don't change them.
>
> Send back the one workbook, same file name.
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Defect\_Resolution\_Scorecard\_2026.xlsx](inputs/Defect_Resolution_Scorecard_2026.xlsx) · Excel workbook, 27 KB
- [SQA-STD-007\_Defect\_Resolution\_Targets.docx](inputs/SQA-STD-007_Defect_Resolution_Targets.docx) · Word document, 39 KB
- [comments\_2026-05-04.csv](inputs/comments_2026-05-04.csv) · CSV table, 17 KB
- [defects\_export\_2026-05-04.csv](inputs/defects_export_2026-05-04.csv) · CSV table, 28 KB
- [status\_history\_2026-05-04.csv](inputs/status_history_2026-05-04.csv) · CSV table, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Defect\_Resolution\_Scorecard\_2026.xlsx](output/Defect_Resolution_Scorecard_2026.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Judith,
>
> April is in `Defect_Resolution_Scorecard_2026.xlsx`, and you can open it and go. I ran the same method on January through March first. It matched your numbers and all three past target lists, and I didn't change those columns.
>
> **April**
>
> | | Mar | Apr |
> |---|---|---|
> | Fixed | 29 | 34 |
> | Fixed first time | 83% | 88% |
> | Fixed within target | 79% | 71% |
> | Open past target | 11 | 13 |
>
> - **The 11 from March:** six are fixed, CUT-1360 was closed as won't fix, and DLR-2240 is deferred. CUT-1364, LDB-956 and LSC-1647 are still open.
> - **Severity 2:** all six that were open at 4/30 are past target. LSC-1715 has since closed (5/1), and its row says so.
>
> **Before Thursday**
> - **The Finance Systems change board meets Wednesday 5/6, before Susan reads the note.** Her second ask (DLR-2323, credit holds) is written as "if they did not approve it." If they say yes, delete that part. If you want her help before the vote, call her by Wednesday.
> - **Three rows depend on things due after this morning's export.** These are the PDF license on TEST (DLR-2308), the CP 8.3.8 build (CUT-1388) and Betty's plaid style list (CUT-1364). Check them before you go in.
>
> **Dates I proposed, for you to push on**
>
> | Defect | What's due | Who | By |
> |---|---|---|---|
> | CUT-1378 | Agree that Harold takes it over | Gregory, Tunde | 5/7 |
> | CUT-1388 | Retest | Betty | 5/8 |
> | LDB-980 | Get an answer from Traffic | Sven | 5/8 |
> | LSC-1647 | Get a Plant 2 supervisor named | Albert | 5/12 |
> | LDB-975 | Put it in the 5/14 build | Sven | 5/14 |
>
> Two names are my call. I put Tammy on the DLR-2284 iPad retest because she did the earlier ones, and Albert on LSC-1647 because he has been chasing it.
>
> All five LoadBoard items past target are Sven's. The note tells Susan that, but I didn't make it an ask. If you want a second person on LoadBoard, add it there.
>
> The April note is longer than your earlier ones, so I made its row taller and trimmed the Summary print margins to keep it on page one.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. A recount from the raw exports matches every April figure, and the chase list follows the comments. The loose phrase "March leftovers" in the note changes no score, decision or request to Susan.
- **Nothing** (counts). Every April count matches the exports under the counting rules, and the past target list is complete and current. The "March leftovers" wording is slightly loose, but it follows a sentence about the March list and changes no decision.
- **Nothing**. April totals I recounted from the exports match, and the chase lists and requests to Susan fit the comments. The loosely worded "March leftovers" follows a sentence about the chased list and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The April note says 6 of the 10 late fixes were "March leftovers". Eight were still open when March ended; six is only the number on the March past target list. The wording should name that list, or the figure should be 8. *(wording)*

The verdict: The scorecard is ready to use: every April count, the 13-item past target list and the 11 March outcomes match the exports and counting rules. The note gives Susan two sound asks. Its one slip is a loosely worded count of late fixes left from March.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The April counts follow the standard's rules, and Susan gets two current asks that really need a director, not last month's stale ones. | April counts follow the standard's awkward counting rules correctly, and the two requests for Susan are ones that need a director. | Every April count follows the tricky working-day and status rules correctly, and each past-target row has a specific, true hold-up, next step, owner and date. |
| What holds it back | The April note is dense, and its "6 of the 10 late ones were March leftovers" is loosely worded, since eight were actually open at March end. | The April note runs longer and denser than earlier months, and its "March leftovers" figure is loosely worded. | The April note is dense and loosely says six late fixes were March leftovers, when eight were already open at March end. |
| Why this grade | Judith can open it and go. The numbers hold up, all 13 overdue defects have a reason, step, owner and date, and the March outcomes are filled in. Most professionals would slip on a count or an ask. | Every piece requested is there, with no mistake that matters in the figures. The chase list is short and specific, with dates marked proposed where needed. Judith could open it Thursday and use it; most professionals would slip on a count somewhere. | The requester can open it and run the meeting. The figures hold up, all 13 overdue defects are explained briefly, proposed dates are marked, and the two requests to the director suit her level. Only one phrase is loose. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every April count matches the raw records, and the late-defect list, outcomes and dates are sound. Two loose phrases in the note don't change what Susan would do, because the defect number and detail sheet identify the right file.
- **Nothing** (the middle answer). The April totals match the raw records, every late item has a cause, owner and date, and the director's note asks for the right help. Two loose phrases in that note would not change what anyone does.
- **Nothing**. I recounted every April figure and the late list from the exports, and all match. The note's two loose wordings don't change the requests to Susan: the defect number and the late list make clear which file is meant.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the April note on the Summary sheet, replace "the payment file" with the nightly receivables file that carries the credit hold status, to be sent after payments post at 8 pm.
- **4 minutes** (counts). In the April note on the Summary sheet, replace "the payment file" with the nightly customer accounts file carrying the credit hold flag, to be cut after payments post at 8 pm.
- **4 minutes**. In the April note on the Summary sheet, replace "the payment file" with the nightly accounts receivable file that carries the credit hold flag, checking the wording against Gregory's comments.

### Confirmed mistakes

Mistakes that matter:

1. The April note asks Susan to press Finance about sending "the payment file" after 8 pm. The file that needs to move is the nightly accounts receivable file carrying the credit hold flag; payments post separately at 8 pm. *(fact or figure)*

Slips that would do no harm:

1. The April note says 6 of the 10 late fixes were left over from March. Eight were already open at the end of March; six is only the number already past target then. The sentence's general point still holds. *(fact or figure)*

The verdict: The April counts, past target list and March outcomes are all correct, and the workbook is ready to open and use. The note Susan reads has two slips: it names the wrong file in one request and undercounts the late fixes carried over from March.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every April count I recomputed from the exports matches, including the tricky working-day counts and all 13 defects on the past target list. | April counts follow the tricky day-counting rules, and all 13 late defects get a short hold-up, next step, owner and date. | The April counts follow the standard, and all 13 overdue defects get a short, sourced hold-up, next step, owner and date. |
| What holds it back | The note to Susan names the wrong file in her Finance request, calling the nightly credit hold file "the payment file". | The note to Susan names the wrong file in the Finance request, in the one part she reads before the meeting. | The note to Susan names the wrong file in one of its two asks, saying payment file instead of the receivables file. |
| Why this grade | The numbers, the chase list and the March outcomes are right and ready to use, with helpful warnings about timing. One request in the director's note names the wrong file, which needs a quick wording fix before she reads it. | Everything requested is there, the numbers hold up and the chase list is ready to use. One of the director's two requests names the wrong file, but the detail sheet has it right and the fix takes seconds. | Everything requested is done, the figures hold up, and the message flags what could change before Thursday. One ask in the director's note names the wrong file, a quick fix since the detail sheet has it right. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the counting method from SQA-STD-007 using the status history. It reproduced every Jan, Feb and Mar Summary figure.
- Recalculated April on Summary: 36 reported, 2 reopened, 34 fixed, 3 closed other, 30 open, 4 deferred, 13 past target, 24 within target, 30 first time, 5 failed retests, median 9. All match.
- Recalculated April on By application and By severity, including medians. All match, and the check row is 0.
- Past target Apr: all 13 keys, severities, 4/30 statuses, working days, days over target and sort order match the history.
- Past target Apr hold-ups, next steps, owners and dates checked against the comments. They are supported, and the 5 dates nobody had given are marked proposed.
- Past target Mar outcomes: all 11 rows match the history and comments (6 fixed, 1 won't fix, 1 deferred, 3 still open at 39, 47 and 90 days).
- Compared the input and submitted workbooks cell by cell. Only April cells, the 11 March outcomes and the new sheet changed. Formulas, Jan-Mar columns and the chart are intact.
- May entries: LSC-1715 closing on 5/1 is kept out of the April numbers and mentioned in the text.
- April note: checked each figure. All hold except the count of late fixes left over from March.
- Page images: the Summary note, the Past target Mar and Apr sheets and the chart are readable, and the April note fits on page one.

Inspector 2:

- Recounted Jan to Mar from the status history under SQA-STD-007: every Summary total I recalculated matches Judith's columns, so the method is sound.
- Recounted April for Summary, By application and By severity (reported, reopened, fixed, other, deferred, past target, within target, first time, failed retests, medians): every filled cell matches.
- Compared the submitted workbook with the original cell by cell: existing formulas and Jan to Mar figures are unchanged, and the By application check row is 0.
- Rebuilt the April past target list: same 13 defects, same order, and the same working days, days past target and 4/30 status.
- Checked hold-up, next step, who and by on all 13 rows against the comments: all supported. The five dates with no source are marked proposed.
- Checked the 11 March outcomes against history and comments: closing dates, the won't fix, the deferral and the running day counts (39, 47, 90) are all right.
- Checked May activity: LSC-1715 is the only past target item that moved after 4/30, and the text says so. May entries are not in the April counts.
- Checked the claims in the April note: best and worst month, 8 of 11 off the list, three failed retests, and five LoadBoard items all with Sven are right. The count of March leftovers is not (see mistakes).
- Viewed the Summary and the March and April past target pages: no cut-off text, the April note fits on page one, the chart picks up April, and the layout matches March.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Kimi K3.1 Pro (Moonshot AI): 3 minutes**. The workbook is otherwise ready for the meeting, but the April note—the part Susan reads—misstates how many late fixes were still open when March ended.
  - In Summary!B25, change the March-leftover count from 6 to 8, or keep 6 and explicitly identify it as the March past-target list; save the workbook. (3 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 3 minutes**. The note otherwise directs Susan to pursue the wrong change with Finance.
  - Correct the April note to ask Finance to move the nightly accounts receivable file, not the payment file, to after 8 pm. (3 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 15 minutes**. All April counts, the 13-row past target list and the 11 March outcomes check out against the exports and the standard. Two statements in the note Susan reads are wrong and would send her after the wrong file and the wrong carried-over figure.
  - Correct the DLR-2323 ask in the April note: the file that has to move to after 8 pm is the nightly accounts receivable file that carries the credit hold flag; payments already post at 8 pm, so it is not "the payment file". (5 minutes)
  - Correct the April note's "6 of the 10 late ones were March leftovers": eight of the ten April fixes that missed target were already open at the end of March, and six of those were already past target then. (10 minutes)

After they looked for mistakes themselves:

- **Gemini 4 Hydrogen (Google): nothing**. All April counts match the defect exports and counting standard, existing formulas are intact, March outcomes and all 13 April past-target items are accurately documented from the comments, and the summary note highlights the right escalations.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 7 minutes**. The meeting note directs Susan to pursue the wrong file, and one action presents an unconfirmed retest date as committed.
  - Correct Susan’s April note to request moving the AR file with credit hold flags, not the payment file. (3 minutes)
  - Separate LDB-983’s 5/7 build date from its retest date, and mark a later retest date as proposed. (4 minutes)
  - It found 2 mistakes that matter.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. Every April count, formula, the new Past target Apr sheet and the March outcomes tie to the export under SQA-STD-007. Only the note's headline about old work is wrong and would mislead the meeting.
  - Correct the April note's claim that 6 of the 10 late fixes were March leftovers: 9 of the 10 were already open before April, 7 of them from March. (10 minutes)
  - It found one mistake that matters.
- **Muse Ember (Meta): 10 minutes**. Workbook is complete and numbers check, but its April note understates the carry-over backlog in the one place Susan reads, so that sentence must be corrected before the meeting.
  - Correct the April note on Summary to say 9 of the 10 late fixes were created before April, not 6 March leftovers (only LDB-978 was created in April). (10 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Kimi K3.1 Pro (Moonshot AI), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Kimi K3.1 Pro |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | The note says '(6 of the 10 late ones were March leftovers)'. 6 is the number of March past-target items that closed late in April, not the number of April's late fixes that were carried over from earlier. If 'March leftovers' is read the way Judith used 'left over from 2025' in the January note (B22, where 7 of the 8 late January fixes were created in 2025), the count is 9 of 10, or 7 of 10 if it means created in March. As written it understates how much of April's lateness was old work. | no | **confirmed**: Six late fixes were on the March past-target list, but eight were still open from March on 4/1. The count of nine or seven uses creation dates. | **confirmed**: Only six were on March’s past-target list; eight late fixes remained open at March 31 and nine predated April, so 'March leftovers' is wrong. |
| 2 | GPT-6.1 Terra | The 5/7 due date is presented for both the build and retest, without marking the retest date as proposed. Separate the planned build date from a proposed retest date. | yes | **not confirmed**: Sven gave 5/7 for the build. March rows also use one date for build and retest, and DLR-2284 is retested on its 5/7 build day. | **confirmed**: Sven committed only to the 5/7 build; no retest completion date was given, yet the combined next step shows an unqualified 5/7 By date. |
| 3 | GPT-6.1 Terra | The note asks Susan to pursue sending the payment file after 8 p.m. The file to reschedule is the AR file carrying hold flags, not the payment file. | yes | **confirmed**: Gregory's 4/20 and 4/23 comments say the AR hold-flag file, cut at 6 pm, must move. Payments post at 8. The note says "payment file". | **confirmed**: Gregory’s comments identify the 6 p.m. AR hold-flag file for rescheduling, not the payment file; the April sheet itself says AR. |
| 4 | An inspector of this study | The count of 6 covers only the late fixes that were on the March past target list. Taken as written, the number left over from March is 8 of 10 that were still open at 3/31, or 9 of 10 logged before April. It should say '6 of the 10 were on the March past target list', or use 8. | no | **confirmed**: Status history confirms it: eight of the ten late fixes were open at 3/31. Only six of those were on the March past-target list. | **confirmed**: Eight of the ten were open at March 31, nine were logged before April, and only six were on March’s past-target list. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. April Summary flow: open at start 29, reported 36, reopened after closing 2 (CUT-1365, DLR-2284), closed fixed 34, closed other reason 3, open at end 30 (29+36+2-34-3). Of the 30, 4 are deferred and 13 are past target. Counted from the status history cut off at 4/30, so LSC-1715 (closed 5/1) is still open and the three defects logged 5/1 are left out.
   - The work **agrees**
2. April fix results: 24 of 34 within target (71%, down from 79% in March, goal 85%); 30 of 34 fixed first time (88%, best of the year, goal 80%); 5 failed retests; median 9 working days. April 3 is a holiday and Waiting on Reporter, Deferred and Closed time is left out of the count. Six of the 10 late fixes were on the March past target list.
   - The work **agrees**
3. By application, April (start / reported / reopened / fixed / other / end / past target): DealerLink 9/9/1/11/1/7/3; CutPlan 8/8/1/9/2/6/3; LineScan 5/7/0/6/0/6/2; LoadBoard 7/12/0/8/0/11/5. The check row comes to 30 with a difference of 0.
   - The work **agrees**
4. By severity, April (fixed / within target / median / open at end / past target): Sev 1 0/0/none/0/0; Sev 2 10/6/4.5/6/6; Sev 3 17/11/9/11/6; Sev 4 7/7/16/13/1.
   - The work **agrees**
5. Past target Apr has 13 defects (working days, days over): Sev 2 CUT-1364 (39, 34), LDB-983 (16, 11), DLR-2323 (12, 7), LDB-993 (10, 5), LSC-1715 (8, 3), CUT-1388 (7, 2); Sev 3 LDB-956 (47, 32), DLR-2284 (27, 12), DLR-2308 (22, 7), LDB-975 (21, 6), CUT-1378 (20, 5), LDB-980 (16, 1); Sev 4 LSC-1647 (90, 50). LSC-1715's text should say it closed 5/1. LDB-975, LDB-980, LSC-1647 have no date in the comments, so those dates are marked proposed.
   - The work **agrees**
6. March list outcomes, 11 defects: 6 fixed (LSC-1699 4/2, LDB-968 4/8, DLR-2279 4/9, DLR-2292 4/9, LSC-1685 4/14, CUT-1359 4/16); 1 closed as won't fix (CUT-1360 4/10); 1 deferred (DLR-2240 4/14); 3 still open (CUT-1364 at 39 days after two more failed retests, LSC-1647 at 90 days, LDB-956 at 47 days).
   - The work **agrees**
7. April note: first-time fixes are up and 8 of the 11 March items are off the list, but past target rose from 11 to 13 and LoadBoard went from 7 to 11 open with 5 past target, all on Sven Wheeler, who was on the carrier EDI cutover through 4/24. Best asks for Susan: get Plant 2 to name a supervisor to check the last 14 Spanish labels (LSC-1647), and back the Finance change board request on 5/6 for the credit hold file (DLR-2323). Getting Sven help on LoadBoard is also a sound ask.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
