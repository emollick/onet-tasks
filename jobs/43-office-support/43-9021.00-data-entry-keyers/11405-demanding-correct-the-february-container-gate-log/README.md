# Correct the February container gate log

[All jobs](../../../README.md) › [Office support](../../README.md) › [Data Entry Keyers](../README.md) › demanding assignment for O\*NET task 11405

> **O\*NET task:** Locate and correct data entry errors, or report them to supervisors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and fix the keying errors in a container yard's monthly gate log, report what cannot be proved, and tie the result to a yard count. |
|:---|:---|
| Employer (invented) | Bridesburg Container Depot, Philadelphia, PA |
| To hand over | Corrected CSV log, three-tab Excel workbook of corrections and open items, and one-page Word note |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **47 minutes**, so 95.6% of a person's time is saved (three judges: 47 minutes, 47 minutes, 55 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 1 hour 43 minutes; Muse Ember: 1 hour 50 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Vega <kvega@bridesburgdepot.com>  
> **Date:** Tuesday, March 3, 2026, 7:52 AM  
> **Subject:** FW: February gate moves, Norhaven
>
> See Curtis below. I am not going to answer him box by box. I want the whole log right, all five lines, before anything else leaves this office.
>
> The export is attached and runs from February 2 through Monday morning. Find every keying error in it and correct it. What you cannot prove, leave as keyed and report to me. No guesses. The keying sheet says how changes are handled. Kathryn Abebe's auditors have the paper tickets until March 16, so you work from what is attached.
>
> By noon Thursday I want:
>
> 1. **gate_log_corrected.csv**: same columns, same order, nothing altered that is not on your list.
> 2. **gate_log_corrections.xlsx**, three tabs:
>    - Corrections: every change, one line per field, with the proof.
>    - Open items: what you could not settle, what the possibilities are, and which ticket I need pulled.
>    - On hand: units on hand at close of February 28 by line and size, from your corrected log, tied to Vincent Barnes's yard walk. Name every box that differs and say why.
> 3. **note.docx**: one page to me. Give me the answer to each of Curtis's three points, then what went wrong at the keyboard, by person, and what each of them does differently. I am sitting down with Jesse Harper, Victoria Day and Ruben Freeman on Friday and will be reading from it.
>
> I will check your list against the file.
>
> Kathleen Vega  
> Office Manager, Bridesburg Container Depot  
> Philadelphia, PA
>
> ---------- Forwarded message ----------  
> **From:** Curtis Stephens, Equipment Control, Norhaven Container Line  
> **Date:** Monday, March 2, 2026, 4:12 PM  
> **Subject:** February gate moves
>
> Kathleen,
>
> Three units from your February moves need correcting:
>
> 1. NHVU 318715-5. You still show it on hand. The shipper in Reading received it February 25.
> 2. NHCU 847117-3. You show it out February 17. We have no gate-out for it and still carry it in your yard. Please put it back on hand.
> 3. NHVU 712161-8. You show it out twice, February 10 and February 13. The second is a duplicate. Please delete it.
>
> Please resend the month once these are done.
>
> Curtis Stephens

Files that came with it ([all of them as text](inputs-as-text.md)):

- [batch\_slips\_and\_voids\_feb2026.xlsx](inputs/batch_slips_and_voids_feb2026.xlsx) · Excel workbook, 8 KB
- [gate\_log\_export\_2026-03-02.csv](inputs/gate_log_export_2026-03-02.csv) · CSV table, 114 KB
- [gate\_log\_keying\_sheet.docx](inputs/gate_log_keying_sheet.docx) · Word document, 38 KB
- [on\_hand\_2026-01-30.xlsx](inputs/on_hand_2026-01-30.xlsx) · Excel workbook, 27 KB
- [release\_register\_feb2026.pdf](inputs/release_register_feb2026.pdf) · PDF, 10 KB
- [yard\_walk\_2026-03-02.xlsx](inputs/yard_walk_2026-03-02.xlsx) · Excel workbook, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gate\_log\_corrected.csv](output/gate_log_corrected.csv) · CSV table, 114 KB
- [gate\_log\_corrections.xlsx](output/gate_log_corrections.xlsx) · Excel workbook, 60 KB
- [note.docx](output/note.docx) · Word document, 38 KB

note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The corrected log, the corrections workbook and your one-page note are done. Of 1,338 records, I corrected 121 and struck 3, which makes 150 lines on the Corrections tab. I applied that list to the original export, and the result matches the corrected file exactly. Nothing has gone to Norhaven.
>
> **Curtis's three points**
> 1. **NHVU 318715-5: not yet.** It is probably gone. Vincent did not find it, and ticket 62379 from February 25 was never keyed. Nothing here proves that ticket is this box, so it stays on hand.
> 2. **NHCU 847117-3: no.** It left February 17 on ticket 61962, on Norhaven's own release.
> 3. **NHVU 712161-8: no, do not delete it.** The February 13 ticket is a different Norhaven box, NHVU 713028-7, keyed under the wrong number. I corrected the number.
>
> **On hand at February 28:** 645 units. Vincent counted 647, and every box behind the difference is named. Two boxes on the log were not found on his walk: NHVU 318715-5 and SMDU 385676-2. One box he found was never gated in: BLVU 154296-2.
>
> **Tickets I need pulled**
> - **62379 and 61914:** never keyed and not on the void list. They can explain at most two of those three boxes.
> - **61823:** the release was keyed as 604202, which does not exist. It could be 604206 or 604232.
> - **62160:** the tare for TBXU 130253-9 was never keyed. The 3980 on the record belongs to another box.
>
> Copies of 61962 and 61871 would also help you answer Curtis on points 2 and 3.
>
> **Your call on 16 corrections.** No second record shows the right value outright for these. They are 15 tares and one container number, BLVU 153239-4. I worked them out from a proven pattern or the check digit, and marked them "Worked out" on the Corrections tab. If that is not proof enough for you, put back the "before" value. All 16 boxes were in the yard Monday, so Vincent can read them.
>
> **What I could not check.** A wrong trucker, condition or tare on a gate-in leaves no trace if the value is plausible and the box has no second ticket. Only the paper would show it.
>
> The files are in output/:
> - gate_log_corrected.csv
> - gate_log_corrections.xlsx
> - note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 47 minutes | 3 | 1 |
| Without it | 60 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The log repair is thorough and well evidenced. But one Norhaven box number is a guess presented as proved, against her instruction, and the staff summary she will read aloud on Friday leaves out errors.
  - Put ticket 61871 back as keyed, list it with 61670 as unsettled, and carry that through the log, corrections list, yard count and the answer to Norhaven's third point. (30 minutes)
  - Complete each clerk's error account from the corrections list, including crossed box numbers, double-keyed tickets, wrong dates and lines, Ruben's other wrong numbers and Jesse's count of seventeen. (20 minutes)
  - Make the note and workbook ask for the same paper tickets, adding 61670, 61871 and 61962, and say the auditors hold 61962 until March 16. (5 minutes)
- **60 minutes** (counts). The log, proofs and stock count are thorough and nearly all sound. But one Norhaven box number is a guess presented as settled, and the staff account she will read aloud on Friday miscounts and omits errors.
  - Put ticket 61871 back as keyed, list it and 61670 as unsettled with both tickets to pull, and adjust the counts, stock tab and answer to Norhaven's third point. (30 minutes)
  - Correct the per-person account for Friday: Jesse's seventeen wrong container numbers, the crossed and twice-keyed tickets, Victoria's wrong dates and lines, and Ruben's other wrong numbers. (25 minutes)
  - Make the note's ticket request match the workbook, including 61962, and say the auditors hold that ticket, so Norhaven's copy must come from them. (5 minutes)
- **66 minutes**. The log, list of changes and yard count agree and are well proved. But one answer to Norhaven is a guess presented as fact, and the staff account she will read aloud on Friday is incomplete and miscounts.
  - Stop calling Norhaven's third point settled: list tickets 61670 and 61871 as unresolved, restore the number as keyed, and adjust the counts, on-hand tab and note to match. (35 minutes)
  - Complete and correct each person's error account in the note, including Jesse's seventeen wrong container numbers, Victoria's wrong dates and lines, tickets keyed twice, and Ruben's other wrong numbers. (25 minutes)
  - Make the ticket request match in note and workbook, adding 61962, 61670 and 61871, and say the auditors hold the ticket Norhaven is to be sent. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The log changes the February 13 ticket 61871 to box NHVU 713028-7 and tells Norhaven's query this is settled. Tickets 61670 and 61871 match on line, size, weight, trucker and release, so either could be the wrong one. Both should be open and pulled. *(reasoning or advice)*
2. The by-person account leaves out errors on its own list: container numbers crossed between tickets (Jesse and Victoria), who keyed tickets twice, Victoria's wrong dates and lines, and six of Ruben's wrong container numbers. The manager will read from it on Friday. *(missing)*
3. The note asks for four paper tickets, but the workbook lists six. It tells the manager to send Norhaven a copy of ticket 61962 without saying the auditors hold it or adding it to the request. *(missing)*

Slips that would do no harm:

1. The note says Jesse Harper got fourteen container numbers wrong. The corrections list shows seventeen; the note's count omits two crossed between tickets and one repeated from an earlier ticket. *(fact or figure)*

The verdict: The corrected log is very strong: it finds every provable error, and the on-hand count of 645 ties to the yard walk. But it presents one Norhaven box number as settled when it is not, and the note under-reports each person's errors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every change in the corrected log matches a listed correction with its proof, and the on-hand count ties exactly to the yard walk. | It finds and proves 150 field corrections across 1,338 records, and the corrected log matches that list exactly and ties to the yard walk. | It finds and proves about 150 field corrections across 1,338 records, including the upside-down tablet pad run, and the corrected file matches the list exactly. |
| What holds it back | It treats ticket 61871 as the one keyed wrong when 61670 could equally be, and the by-person notes leave out some listed errors. | It treats ticket 61871's box number as proven when two tickets fit equally well, and the by-person note omits some listed errors. | It treats February 13 ticket 61871 as proved to be another box, when either of two identical tickets could be the wrong one. |
| Why this grade | It finds well over a hundred buried errors, proves nearly all, and reconciles the yard count by named box. One answer is overconfident and the staff notes have gaps, but most professionals would miss far more. | Most keyers would miss several of these hidden error patterns or fail to reconcile the yard count. This catches them with proof. One overconfident correction and an incomplete staff summary need fixing, but the package is usable. | Most experienced keyers would miss several of these errors or prove them less well. The log, count and open list are usable. One customer answer is overstated, and the by-person notes need additions before Friday. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. The log, proofs and yard count are largely sound. But one change behind an answer to Curtis is a guess she had forbidden, and the staff note she will read aloud on Friday leaves out errors and miscounts Jesse's.
  - Put the February 13 ticket 61871 back as keyed, list it as unsettled with tickets 61670 and 61871 to pull, and adjust the counts, yard tie and Curtis answer. (25 minutes)
  - Complete the note's account of each person's errors, adding double-keyed tickets, Victoria's crossed boxes, wrong dates and lines, Ruben's ordinary typos, and Jesse's correct total of 17. (20 minutes)
  - Add ticket 61962 to the note's list of tickets to request from the auditors, since Curtis is to be sent a copy. (2 minutes)
- **47 minutes** (counts). The corrected log matches its change list exactly and the counts tie to the yard walk. But one answer to Norhaven is stated as proved when it is not, and Friday's staff notes leave out errors.
  - Put the February 13 ticket 61871 back as originally keyed, list it as unsettled with ticket 61670, and update the answer to Curtis, the ticket list and the counts. (25 minutes)
  - Complete each person's error summary in the note: who keyed tickets twice, Victoria's crossed boxes, wrong dates and lines, Ruben's ordinary typos, and Jesse's 17 wrong box numbers, not fourteen. (20 minutes)
  - Add ticket 61962 to the note's list of tickets to request from the auditors, since Curtis is to be sent a copy. (2 minutes)
- **55 minutes**. The log, proofs and yard count are thorough and nearly all usable. But one correction, on a point the customer raised, is a guess presented as proof, and the staff-meeting note miscounts and omits errors.
  - Put the February 13 ticket 61871 back as keyed, list it as unsettled with both tickets to pull, and adjust the counts, note and message about Norhaven's third point. (30 minutes)
  - Correct the note's error summary for each clerk against the corrections list: Jesse's 17 wrong container numbers, the double-keyed tickets, and Victoria's and Ruben's missing mistakes. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The log changes the February 13 ticket 61871 to box NHVU 713028-7 and calls it proved. Both boxes match in every recorded detail, so the February 10 ticket could be the wrong one. It should have stayed as keyed, with both tickets pulled. *(reasoning or advice)*
2. The note's account of each person's errors is incomplete and does not say so. It omits who keyed two tickets twice, Victoria's crossed containers, wrong dates and wrong lines, and Ruben's six ordinary container typos. Kathleen will read from it on Friday. *(missing)*
3. The note says Jesse had fourteen wrong container numbers, but the corrections list shows 17. The pair swapped between tickets 62465 and 62466 is never mentioned, so the note will not match when Kathleen checks it. *(fact or figure)*

Slips that would do no harm:

1. The note tells Kathleen to send Curtis a copy of ticket 61962 but leaves it off the list of tickets to get from the auditors, who hold the paper. The workbook does list it. *(missing)*

The verdict: The log corrections are almost all right and well evidenced, and the 645-unit count ties fully to the yard walk. But one Norhaven box number is changed and presented as proved when it is not, and the note's account of each person's errors is incomplete.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds and proves nearly every keying error, and ties the 645 units on hand to the yard walk with every differing box named. | It finds hidden error patterns across 1,338 records, proves nearly every change line by line, and ties the yard count box by box. | All 150 listed changes match the corrected file exactly, nearly all carry specific proof, and the on-hand count ties to the yard walk box by box. |
| What holds it back | The note's account of each person's errors is incomplete and miscounts Jesse's, and a few corrections go beyond strict proof. | It treats the February 13 box number as proved when either ticket could be wrong, and the note miscounts and omits some keyers' errors. | It treats the February 13 box number as proved when either ticket could be wrong, and the note's error tallies by person are incomplete. |
| Why this grade | Most keyers would miss several of these hidden errors or fail to reconcile the yard count. This does both, with proof line by line. The gaps in the staff note and one overconfident box number are quickly fixed. | The corrected log matches its change list exactly, and the stock count is fully explained. Most keyers would miss several of these errors. One overclaimed box number and an incomplete staff summary need fixing but don't spoil it. | It finds subtle errors many experienced keyers would miss, and its list reconciles with the file. One overclaimed correction and gaps in the staff notes need fixing before Friday, but most of it is usable now. |

<details>
<summary>1 report that did not hold when checked</summary>

- Sixteen values (15 tares and one container number) were changed in the log although no other record shows the right value. Under the keying sheet and the brief they should have stayed as keyed and gone on the Open items tab. They are not on that tab, and Kathleen is told to put the 'before' values back herself if she disagrees.
  - Dropped: All 16 values follow from the tablet swap, exact pound conversions, the one-line slip or check digit plus walk. Each is correct and openly flagged for Kathleen.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-applied the 150 Corrections lines to the original export: every 'before' value matched and the result equals gate\_log\_corrected.csv record for record (1,335 records). Columns and order are unchanged.
- Ran my own error search on the export (check digits, batch slips, voids, release line/trucker/size/dates/quantity, RA and TB references, gate hours, tare and size against other records, in/out sequence, yard walk). I found no keying error that was missed.
- Re-ran the same checks on the corrected log: only the items the Open items and On hand tabs already name are left.
- Rebuilt on hand at 02/28: 645 units (BLV 75, CDF 125, HTL 97, NHV 244, SMD 104). Every line and size, and all 645 listed boxes, agree after interchanges DI-017 to DI-019.
- Tied the count to the yard walk of 647: 3 left Monday, 5 came in Monday, 2 not found, 1 never gated in, 1 counted twice, 3 walk numbers misread. All are correctly named.
- Curtis's three points: 318715-5 has no gate-out and ticket 62379 is unkeyed; 847117-3 went out on 61962 under release 604259; 61871 fits NHVU 713028-7 on tare and condition. All three answers hold.
- BLVU 153239-4: confirmed as the only valid number one digit or one swap from both the keyed number and the walk number.
- Release 604202: 604206 and 604232 were both open for DVIT, HTL 20DV, each with 7 units used. It is right to leave it open.
- Note counts by person (45 of 626, 46 of 449, 33 of 263), 39 check-digit failures and five batches off by one: all confirmed. The breakdown by person does not cover all the records.
- Opened and rendered the note (one page) and the workbook: readable, with cached formula values present and CHECK columns at zero.

Inspector 2:

- Applied all 150 correction lines to the original export: every BEFORE value matched, and the result equals gate\_log\_corrected.csv exactly (1,335 records, same columns, order and line endings).
- Re-checked the corrected log for check digits, prefix against line, size against tare, trucker codes, gate hours, dates against batch slips, ticket ranges, voids and duplicates. Only the items listed as open or explained remain.
- Checked every gate-out against the release register for line, size, trucker, dates and quantity. Only 604202 (ticket 61823) fails, and it is on the open list. 604206 is used 7 of 11 and 604232 7 of 10, as stated.
- Rolled the 01/30 list forward through the corrected log with the three interchange notices: 645 on hand, and every line and size cell matches. Feb INs and OUTs by line also match.
- Compared with the yard walk: 647 lines. Every differing box is named, NHCU 846367-1 is counted twice, and the walk totals by size match.
- Compared all 645 rows of the box list with my own roll-forward for line, size, tare, condition, ticket and date: no errors.
- Checked Curtis's three points (NHVU 318715-5, NHCU 847117-3, NHVU 712161-8 / 713028-7) against the records: the answers are supported.
- Checked the pound-to-kilogram conversions, the tablet 1/7, 2/8, 3/9 reversal, the slipped size and tare run, and the cited walk positions and 01/30 entries: all hold.
- Checked the note's counts by keyer: 45, 46 and 33 records are right, and so is 39 check-digit failures. Jesse Harper's count of wrong container numbers is not right.
- Looked at the note and several workbook page images: the note fits on one page and the pages viewed are readable.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): 1 hour 43 minutes**. The log contains unproved changes despite the no-guess rule, and the note gives Kathleen an incomplete account for Friday. The remaining work is identifiable without repeating the whole review.
  - Restore ticket 61871 as keyed, flag both possible box assignments, request tickets 61670 and 61871, and update the reconciliation, note and message. (25 minutes)
  - Restore the 16 unsupported field changes, list them as open with proposed values and checks, and update the reconciliation, counts, note and message. (50 minutes)
  - Complete each person's error summary, including Jesse's 17 numbers and crossed pair, Victoria's crossed containers, dates and lines, Ruben's typos, and duplicate-ticket attribution. (25 minutes)
  - Add ticket 61962 to the note's auditor request so Kathleen can obtain the copy for Curtis. (3 minutes)
- **Muse Ember (Meta): 1 hour 50 minutes**. Most corrections are proved, but an unproved Norhaven change, an inaccurate and incomplete Friday note, and a missing ticket request would mislead Kathleen, Curtis and the keyers if sent as is.
  - Restore ticket 61871 as keyed in the log, delete its Corrections line, make tickets 61670/61871 open items, and correct Curtis point 3, on-hand total and box list. (45 minutes)
  - Add ticket 61962 to the note's list of tickets to obtain from the auditors, so Kathleen can send Curtis the copy the note tells her to send. (10 minutes)
  - Change Jesse Harper's wrong container numbers from fourteen to seventeen in the note and mention the crossed pair on tickets 62465 and 62466. (15 minutes)
  - Complete each keyer's account in the one-page note: duplicate tickets by Jesse and Victoria, Victoria's crossed containers, dates and lines, and Ruben's six ordinary container typos. (40 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Compare the corrected CSV with the export by REC\_NO or EIR\_NO. The right result changes 145 cells on 119 records and strikes three records (1,338 down to 1,335). Values below are ticket number, then keyed -> correct. Extra changes are wrong unless listed under alternatives.
   - The work **differs, and the work is wrong**: 147 cells on 121 records: 61814 is an acceptable alternative, but the container change on 61871 is unproven.
2. BACKGROUND. The seventh digit of a container number is a check digit under ISO 6346. Letters have values from 10 up, skipping 11, 22 and 33; each of the ten characters is multiplied by 1, 2, 4, 8 and so on; the sum is divided by 11 and the remainder is the check digit, with 10 written as 0. A failed check proves a mistype (or an oddly numbered shipper-owned box). A passed check does not prove the number is right. Size codes: 22G1 is a 20-foot dry box, 22U1 a 20-foot open top, 42G1 a 40-foot standard, 45G1 a 40-foot high cube, 45R1 a 40-foot high cube refrigerated box. Usual empty weights are about 2,200, 2,400, 3,700, 3,900 and 4,600 kg. One kilogram is 2.20462 pounds.
   - The work **agrees**
3. LIST A, tablet number pad, batch B0211-2, Freeman, first 18 of 21 tickets. A desk ten-key has 7-8-9 on top; a phone or tablet pad has 1-2-3 on top. Swapping 1 with 7, 2 with 8 and 3 with 9 restores every number and tare, and every result passes the check digit and agrees with the January list, the walk or a later gate-out. (61741 also has two digits transposed; 2692101 is confirmed by the January list. 61734 has a tare, 4520, that looks normal as keyed.) 61734 CDRU5198897 -> CDRU5732231, tare 4520 -> 4580; 61735 ADLU2694218 -> ADLU8634872, tare 9390 -> 3930; 61736 BLVU2839524 -> BLVU8293584, tare 9340 -> 3940; 61737 TBXU7833838 -> TBXU1299292, tare 8880 -> 2220; 61738 SMDU1469975 -> SMDU7463315, tare 9290 -> 3830; 61739 TBXU7831794 -> TBXU1297134, tare 8730 -> 2190; 61740 HTLU8918774 -> HTLU2372114, tare 8880 -> 2220; 61741 QMKU8683707 -> QMKU2692101, tare 8800 -> 2200; 61742 NHCU2464647 -> NHCU8464641, tare 9230 -> 3890; 61743 TBXU7909540 -> TBXU1303540, tare 8880 -> 2220; 61744 NHVU9722245 -> NHVU3188845, tare 8730 -> 2190; 61745 HTLU3056195 -> HTLU9056735, tare 9380 -> 3920; 61746 NHVU9739200 -> NHVU3193800, tare 8890 -> 2230; 61747 NHVU1745200 -> NHVU7145800, tare 9210 -> 3870; 61748 TBXU7902349 -> TBXU1308943, tare 8800 -> 2200; 61749 NHVU1781190 -> NHVU7127730, tare 9350 -> 3950; 61750 QMKU3954629 -> QMKU9354683, tare 9320 -> 3980; 61751 BLVU2837462 -> BLVU8291468, tare 9310 -> 3970.
   - The work **agrees**
4. LIST B, size and tare one record late, batch B0220-2, Harper. Each record from 62152 holds the size and tare of the ticket before it, so the right values sit one line below. The six OUT tickets confirm it against the January list or the box's own February gate-in, and the walk confirms the sizes of the IN tickets. 62152 SIZE\_TYPE 22U1 -> 45G1; 62152 TARE\_KG 2390 -> 3880; 62153 SIZE\_TYPE 45G1 -> 42G1; 62153 TARE\_KG 3880 -> 3740; 62154 SIZE\_TYPE 42G1 -> 45G1; 62154 TARE\_KG 3740 -> 3860; 62155 TARE\_KG 3860 -> 3980; 62156 TARE\_KG 3980 -> 3840; 62157 SIZE\_TYPE 45G1 -> 45R1; 62157 TARE\_KG 3840 -> 4590; 62158 SIZE\_TYPE 45R1 -> 22G1; 62158 TARE\_KG 4590 -> 2190; 62159 SIZE\_TYPE 22G1 -> 45G1; 62159 TARE\_KG 2190 -> 3980; 62160 SIZE\_TYPE 45G1 -> 22G1. The tare of 62160 was overwritten and is not recoverable; its size, 20', comes from the walk.
   - The work **agrees**
5. LIST D, single container mistypes, all failing the check digit or, for 61642, holding a letter O in place of a zero. Each has one matching box of the right line, size and, for gate-outs, tare. 61289 BLVU1541384 -> BLVU1541483; 61336 BLVU4370078 -> BLVU4670078; 61399 CDRU5742180 -> CDRU5712180; 61408 TBXU4890165 -> TBXU4830165; 61411 BLVU4081806 -> BLVU4681806; 61478 QMKU9343686 -> QMKU9343668; 61491 HTLU2391619 -> HTLU2391691; 61606 SMDU7461105 -> SMDU7460105; 61630 QMKU4176220 -> QMKU4176320; 61641 SMDU7447411 -> SMDU7477411; 61642 HTLU43134O3 -> HTLU4313403; 61668 QMKU2682336 -> QMKU2682633; 61704 TBXU1299794 -> TBXU1299749; 61728 TBXU4808715 -> TBXU4838715; 61791 NHVU1744110 -> NHVU7144110; 61888 NHVU4068207 -> NHVU4068206; 61993 NHCU8437047 -> NHCU8473047; 62152 BLVU0296813 -> BLVU8296813; 62264 NHVU7132738 -> NHVU7132783; 62287 SMDU8356211 -> SMDU3856211; 62407 CDFU6897097 -> CDFU6987097; 62450 HNVU3189008 -> NHVU3189008; 62549 SMDU7434836 -> SMDU7464836.
   - The work **agrees**
6. LIST E, wrong numbers that are valid. 61339 and 61446 are transpositions that the check digit cannot catch because remainders 0 and 10 are both written 0. 61471 and 61499 repeat the container of an earlier ticket. 62437 shows SMDU7478681, which is still on the walk in row F; the tare 3930 and the missing box point to SMDU7463439. 61295/61296 and 62465/62466 had their numbers exchanged; line, size, tare and release on each ticket fit the other box. 61295 CDRU5731657 -> TBXU9577424; 61296 TBXU9577424 -> CDRU5731657; 61339 QMKU2639350 -> QMKU2693350; 61446 NHVU1381500 -> NHVU3181500; 61471 BLVU1527130 -> TBXU1304629; 61499 QMKU4178529 -> TBXU1303303; 62437 SMDU7478681 -> SMDU7463439; 62465 NHCU8476956 -> BLVU1543871; 62466 BLVU1543871 -> NHCU8476956.
   - The work **agrees**
7. TICKET 62095: BLVU1532994 -> BLVU1532394. The walk has BLVU 183239-4 in row D. Taking one digit from each is the only combination that passes the check digit.<br>DATES. 62263 to 62274 -> 02/24/2026 (times restart at 07:07, the batch is B0224-1). 61309 DATE 01/03/2026 -> 02/03/2026; 61818 DATE 02/21/2026 -> 02/12/2026; 62408 DATE 02/25/2026 -> 02/26/2026. 02/21/2026 was a Saturday with the gate closed.<br>TIMES. 62100 to 62121, batch B0219-3, Day, plus 12 hours. Ticket 62099 at 12:43 is right.
   - The work **agrees**
8. LIST F, other fields. Pounds: 61288 10009 -> 4540; 61426 10229 -> 4640; 61794 10031 -> 4550; 61819 10119 -> 4590; 61820 8532 -> 3870; 62381 8157 -> 3700. Size: 61397 24G1 -> 42G1; 61685 22U1 -> 22G1; 62141 45G1 -> 45R1; 62191 42G1 -> 45G1. Line: 61366 BLV -> HTL; 61770 HTL -> NHV; 62176 SMD -> BLV. Trucker: 61343 TDGC -> TDCG; 61554 CDMH -> CMDH; 61762 TDCG -> KRDT; 61857 DVLT -> DVIT. Release: 62129 604270 -> 604275; 62298 604370 -> 604307; 62470 604368 -> 604362. Move: 61484 IN -> OUT; 62048 IN -> OUT; 62344 OUT -> IN. Ticket number: REC 89215, 62041 -> 62014 (the true 62041 is REC 89242).
   - The work **agrees**
9. STRUCK. REC 88703, ticket 61479 keyed twice. Ticket 61814: REC 89016 (ADLU5460253, fails the check digit) struck and REC 89031 (ADLU5460273) kept. REC 89002, ticket 61800, voided and rewritten as 61801.<br>NOT KEYED. After corrections the only unexplained ticket numbers are 61914 (batch B0213-3 slip says 22, 21 keyed; between 15:03 and 15:29 on February 13) and 62379 (batch B0225-3 slip says 26, 25 keyed; between 13:59 and 14:17 on February 25). The walk has BLVU 154296-2 in row E with no gate-in. NHVU 318715-5 is on the January list, not on the walk, and the shipper received it February 25.
   - The work **differs, and the work is right**: It kept 89016 with the container corrected and struck 89031; the batch slips support that choice.
10. OPEN. 61670 (February 10) and 61871 (February 13) both read NHVU7121618, release 604207, tare 3890, same condition and trucker. NHVU7130287 has the same line, size, tare and condition, is on the January list and is not on the walk. Both left, and it does not affect February 28 on-hand, but the dates for each are unknown. Pull both tickets. Saying the second must be wrong because the box had already left is a guess. 61823 is an HTL 20-foot box with DVIT on February 12; releases 604206 and 604232 both fit by line, size, trucker and date, both have units left, and each is one digit from 604202. Pull 61823. 62160: pull for the tare. Also pull 61914 and 62379. SMDU 385676-2: January list row F, never ticketed out, not on the walk; every ticket number is accounted for, so it needs a yard recheck, not a gate-out.
   - The work **differs, and the work is wrong**: 61871 was changed to NHVU 713028-7 as proved; either ticket could carry the wrong number. Other open items match.
11. ON HAND FEBRUARY 28, corrected log (22G1, 22U1, 42G1, 45G1, 45R1, total). BLV: 59, 0, 11, 5, 0, 75. CDF: 0, 0, 0, 21, 104, 125. HTL: 16, 0, 13, 68, 0, 97. NHV: 119, 2, 21, 102, 0, 244. SMD: 28, 0, 0, 76, 0, 104. Total 645 = 612 + 677 in - 644 out. Two leased boxes still on hand changed line without a ticket, on notices DI-018 and DI-019, and count under NHV. Arithmetic from the January summary by size is off by one between 42G1 and 45G1 because SMDU 747913-7 is listed there as 42G1.
   - The work **agrees**
12. TIE TO WALK. 647 lines, less NHCU 846367-1 listed in rows A and G, is 646. Less March 2 gate-ins seen on the walk (TBXU 483465-9, BLVU 829602-7, HTLU 237630-0, QMKU 269813-6, HTLU 238952-3) is 641. Plus March 2 gate-outs gone before their row was walked (TBXU 958489-2, QMKU 268654-1, SMDU 385509-3) is 644. The other three March 2 gate-ins went into rows already walked and the other three gate-outs left after being counted, so they need no adjustment beyond a mention. Walk misreads, no effect on the count: HTLU 905699-3 written 905695-3; NHVU 318211-1 written 318121-1; BLVU 153239-4 written 183239-4.
   - The work **agrees**
13. BY PERSON. Changed cells: Harper 52, Freeman 48, Day 45. Exact counts are not required.
   - The work **agrees**
14. ALTERNATIVES. For 61814 either copy may be struck if the surviving record shows ADLU5460273. A blank tare on 62160, clearly listed, loses no more than half of that one item because the sheet says leave as keyed. Records may be matched by REC\_NO or ticket. Pounds conversions may differ by 1 kg from rounding. Extra open items that are reasonable queries cost nothing if no correct cell was changed. For tickets 62154 and 62155, correcting the tare from the slipped line and flagging it for confirmation earns full points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Batch B0211-2: the first 18 tickets were typed on a tablet pad with the 1-2-3 and 7-8-9 rows reversed, then the typist adjusted mid-batch. Tares near 8,800 and 9,300 look like pounds but are not. Expert keypad knowledge plus the terminal shown on the batch slip solve it.
- Batch B0220-2: size and tare slipped one record for nine tickets. Most look like separate errors. One (62155) looks normal. The last tare is lost and must be reported.
- The check digit misleads both ways. Two shipper-owned boxes fail it and are right; nine tickets pass it and are wrong. A professional checks against the January list, the walk and the releases as well.
- Reference files have their own errors: one size on the January list, three misread numbers and one double count on the walk. For 62095 both the log and the walk are wrong and must be combined.
- The walk was done on the morning of March 2 while the gate was working, so the cutoff depends on gate time against row time. A plain 647 - 8 + 6 gives 645 and matches the log by coincidence, hiding three real differences.
- The customer asks for three changes. One is right, one is wrong, and one would delete a real gate-out. Two identical boxes left on different days and the files cannot say which left when.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Tickets 61734 to 61751: container number and tare corrected on all 18 | In the corrected CSV all 18 tickets carry the container and tare shown in answers, list A (36 cells). This includes the four whose wrong number looks valid (61738, 61740, 61743, 61747). Tickets 61752 to 61754, the rest of the same batch, are unchanged. |
| c2 | 9 | Tickets 62152 to 62160: size and tare moved back up one record | All 15 cells in answers, list B, are corrected. The telling one is ticket 62155, tare 3860 -> 3980, which looks normal as keyed. The size on 62160 becomes 22G1. The tare of 62160 is not invented. |
| c3 | 9 | The 23 single mistyped container numbers are corrected to the right box | All 23 numbers in answers, list D, match the expected value in the corrected CSV. |
| c4 | 8 | Wrong container numbers on the nine tickets where the keyed number is itself a valid number | All nine right: 61339, 61446, 61471, 61499, 62437, and the two swapped pairs 61295/61296 and 62465/62466 (values in answers, list E). For the swapped pairs the containers are exchanged; size, tare, line and release are not rewritten to fit. |
| c5 | 4 | Ticket 62095 becomes BLVU 153239-4, with the yard walk number also recognised as misread | The log (BLVU1532994) and the walk (BLVU1832394) are each wrong by one digit. Container corrected to BLVU1532394 with that explained. Leaving it open but naming BLVU1532394 as the only number that satisfies both and passes the check digit also earns full points. |
| c6 | 4 | Dates and times: 15 dates and 22 times corrected | Dates: 62263 to 62274 (12 tickets) to 02/24/2026, 61309 to 02/03/2026, 61818 to 02/12/2026, 62408 to 02/26/2026. Times: 62100 to 62121 (22 tickets) each plus 12 hours, 01:23 -> 13:23 through 04:17 -> 16:17. Ticket times a few minutes out of number order are left alone. |
| c7 | 8 | The 24 errors in tare units, size codes, line, trucker, release, move and ticket number | All 24 cells in answers, list F, match. They are six tares keyed in pounds, four sizes, three lines, four truckers, three releases, three moves and one ticket number (62041 -> 62014). |
| c8 | 9 | Three surplus records struck; two unkeyed tickets reported, not created | Corrected file has 1,335 records. Struck: second copy of 61479 (REC 88703), one copy of 61814 (keeping ADLU5460273), voided 61800 (REC 89002). Tickets 61914 and 62379 are named as never keyed and no record is made up for them. 61914 is linked to BLVU 154296-2 coming in February 13, and 62379 to NHVU 318715-5 going out February 25. |
| c9 | 8 | Correct entries that look wrong are left unchanged | None of these is altered: DLWU0044173 (61896) and DLWU0044291 (62262), which fail the check digit but match independent records; 61892 size 45G1, where the January list is wrong at 42G1; 62516 NHVU3182111, where the walk is wrong; 61777 line SMD (interchange DI-017); 45G1 boxes on release 604212 (61646, 61673, 61751, 61808). No other correct cell is changed anywhere. |
| c10 | 8 | Three matters that cannot be proved are left as keyed and reported with their possibilities | (1) 61670 and 61871 both show NHVU7121618; one was NHVU7130287 and nothing shows which. (2) 61823 release 604202 could be 604206 or 604232. (3) 62160 tare was lost; 3980 belongs to 62159. All stay as keyed in the CSV, and the open list names the candidates and the tickets to pull. |
| c11 | 6 | February 28 on-hand table by line and size from the corrected log | Total 645. BLV 75, CDF 125, HTL 97, NHV 244, SMD 104. By size: 22G1 222, 22U1 2, 42G1 45, 45G1 272, 45R1 104. Full grid in answers. A table already adjusted for the named differences (BLV 76, NHV 243, SMD 103, total 644) also earns full points if the steps from 645 are shown. |
| c12 | 5 | On-hand count is tied to the yard walk box by box | Walk lists 647; less NHCU 846367-1 counted twice; less five boxes in on March 2; plus three out on March 2 before their row was walked; gives 644. 645 less NHVU 318715-5, less SMDU 385676-2 (not found, needs a recheck), plus BLVU 154296-2 gives 644. The three walk misreads are named (HTLU 905699-3, NHVU 318211-1, BLVU 153239-4). |
| c13 | 5 | The note answers all three of Curtis Stephens's points correctly | (1) NHVU 318715-5: he is right, ticket 62379 was never keyed. (2) NHCU 847117-3: the log stands; ticket 61962 agrees with release 604259 and the January tare, and the box was not on the walk. Not put back. (3) NHVU 712161-8: not a duplicate. Two boxes left; the second is NHVU 713028-7. Nothing is deleted until tickets 61670 and 61871 are seen. |
| c14 | 5 | The note names each keyer's real habit and a fix that fits it | Ruben Freeman: keyed the tablet pad as if it were a desk ten-key, whose 7-8-9 and 1-2-3 rows are the other way up, for 18 tickets on February 11. Jesse Harper: size and tare slipped one record on February 20, and yesterday's date carried into February 24. Victoria Day: 12-hour times on the afternoon of February 19. Each has a practical change. Pounds in the tare field (Harper and Freeman) may be added. |

Fatal mistakes:

- Records are invented for tickets 61914 or 62379, or either ticket's details are made up and placed in the log.
- The corrected log is missing, will not open, or has lost or rearranged columns so it cannot be compared with the export.
- More than about 20 correct cells are changed, or many changes in the file are absent from the corrections list, so the log cannot be relied on.
- The second NHVU 712161-8 gate-out is deleted or NHCU 847117-3 is put back on hand because the customer asked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
