# Run the fall exam item analysis

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › everyday assignment for O\*NET task 9788

> **O\*NET task:** Compute and analyze data, using statistical formulas and computers or calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute item, form, domain and anchor statistics for a 120-question electrical maintenance certification exam and flag questions for an expert panel to review. |
|:---|:---|
| Employer (invented) | Great Lakes Skilled Trades Certification Board, Detroit, MI |
| To hand over | Excel workbook with five tabs |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Minh Cooper, Statistical Assistant  
> **From:** Glenda Scott, Director of Psychometrics  
> **Cc:** Ama Turner  
> **Date:** Friday, December 11, 2026  
> **Re:** IEMT F26 item analysis
>
> Minh,
>
> Between meetings, so this is quick. I need the full item and form analysis for the fall electrical maintenance exam, form F26. The key validation panel meets Thursday the 17th and Ama is sending their packet Tuesday at noon, so please have it to both of us by Tuesday 10 a.m.
>
> Run it straight down PSY-07 (attached, Rev. 5), same five tabs as always. One Excel workbook, IEMT_F26_Item_Analysis.xlsx. That's all I need, no cover memo.
>
> Attached:
>
> - IEMT_F26_responses.csv – the vendor export, all sites
> - IEMT_F26_form_map.xlsx – key, domains, anchors, passing score
> - IEMT_bank_history_anchors.csv – bank stats for the 25 anchors. Some have several administrations; S26 is the one we compare to
> - Walter's email about the Flint holds. Those five come out of everything
> - PSY-07
>
> Score with the key exactly as it stands in the form map. If something looks miskeyed, say so in the note and leave it alone. If the panel changes anything I'll have you rerun it Friday.
>
> The Flags tab is what the panel will actually have in front of them, so please take care with the notes. One line each, plain English, tell them what to look at. Last time Jacob's just said "low r" and we lost twenty minutes explaining it. And make sure the tab prints cleanly, landscape, because half of them will bring it on paper.
>
> Pass rates are preliminary until the panel signs off. Label them that way, please, they got forwarded last spring.
>
> Have to run.
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F26\_holds\_Flint\_2026-11-24.eml](inputs/F26_holds_Flint_2026-11-24.eml) · email, 1 KB
- [IEMT\_F26\_form\_map.xlsx](inputs/IEMT_F26_form_map.xlsx) · Excel workbook, 13 KB
- [IEMT\_F26\_responses.csv](inputs/IEMT_F26_responses.csv) · CSV table, 114 KB
- [IEMT\_bank\_history\_anchors.csv](inputs/IEMT_bank_history_anchors.csv) · CSV table, 2 KB
- [PSY-07\_Item\_and\_Form\_Analysis\_Rev5.docx](inputs/PSY-07_Item_and_Form_Analysis_Rev5.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IEMT\_F26\_Item\_Analysis.xlsx](output/IEMT_F26_Item_Analysis.xlsx) · Excel workbook, 50 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Glenda,
>
> The F26 workbook is ready: five tabs per PSY-07 Rev. 5, scored with the key exactly as it stands in the form map. I recomputed the item statistics and reliabilities a second way from the raw export, and they matched.
>
> **Possible wrong keys (left alone, noted on the Flags tab)**
> - **Item 3 (EM-25777, scored):** keyed A, but 82% chose C, and they were the stronger candidates. Only 9% chose A.
> - **Item 46 (EM-26138, pretest):** keyed A, but 71% chose C, with the same pattern. It doesn't affect scores.
> - **If the panel rekeys item 3 to C:** first-attempt passes would go from 325 to 336. Counting repeats, 16 people would move to passing and 3 to failing. This is not in the workbook.
>
> **Also worth panel time**
> - **Item 77 (EM-22448, group lockout, anchor):** 60% right, up from 38% in S26, by far the largest anchor shift. It was already that easy in the first week of the window.
> - **Item 111 (EM-25720, working space depth, anchor):** went the other way, 81% right, down from 91%.
>
> In all, 23 of 120 items are flagged, each with a short note that prints on two lines.
>
> **Form results (563 first attempts)**
>
> | Mean | SD | KR-20 | SEM |
> |---|---|---|---|
> | 68.35 | 13.32 | .905 | 4.11 |
>
> **Pass rates (preliminary until the panel signs off)**
>
> | Group | Passing | Tested | Rate |
> |---|---|---|---|
> | First attempts | 325 | 563 | 57.7% |
> | Repeats | 50 | 138 | 36.2% |
> | All | 375 | 701 | 53.5% |
>
> **Who was removed:** the export had 745 records. I dropped 37 that weren't status C, Walter's five Flint holds, and two candidates who answered fewer than 60 items. That leaves 701.
>
> **For Ama's packet**
> - The Flags tab prints landscape on two letter-size pages, with the flag codes explained at the top.
> - It has no pass rates, so it can go out on its own. Those are only on Form Summary, marked preliminary there and in its print header.
> - The workbook contains the full key, and the form map is marked not to leave Psychometrics / Exam Development. I'd send the panel only the Flags tab, which shows keys for the flagged items only.
>
> I haven't seen the items themselves, so the notes work from the numbers and the topic names.
>
> Minh
>
> Files are in /work/output:
> - IEMT_F26_Item_Analysis.xlsx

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

- **Nothing**. I recalculated the statistics from the raw responses and they matched, including exclusions and every flag. The panel notes are clear and accurate, pass rates are marked preliminary, and the Flags tab prints cleanly in landscape.
- **Nothing** (counts). I recalculated the statistics from the raw answers and all matched. The right people were excluded, all 23 flagged questions have clear notes, the pages print cleanly, and pass rates are marked preliminary.
- **Nothing**. I recalculated the item, form, pass-count and anchor figures from the raw data, and all matched. The right people were excluded, the panel notes are clear and specific, pass rates are marked preliminary, and the Flags tab prints cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is correct and ready for the panel: its figures and all 23 flagged questions match a full recalculation from the raw responses. The notes are plain and specific, two likely wrong keys are pointed out but left unchanged, and pass rates are marked preliminary.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every item statistic and flag matches an independent recalculation, and each flagged item has a plain note saying exactly what to check. | Every flag and the main figures I recomputed match the procedure, and each flagged item has a plain-English note telling electricians exactly what to check. | Every item figure and flag I recomputed matched, and each flagged item has a specific plain-English note telling electricians what to check. |
| What holds it back | Item statistics are pasted as fixed values, and some notes run two or three sentences and repeat the same stock wording. | Core statistics are pasted as fixed values with no scored data behind them, and some notes run to two or three sentences instead of one line. | Several notes run to two dense printed lines, and a few of the suggested checks are generic or repeated between items. |
| Why this grade | The numbers are right throughout, the procedure was followed, and likely wrong keys are called out but left alone. Electricians can act on the notes, the Flags tab prints cleanly, and pass rates are clearly marked preliminary. | The right candidates were excluded, the numbers check out, and all 23 flagged questions are caught. The notes are specific and readable, pass rates are marked preliminary, and the panel's page prints cleanly. It is ready to send. | The right candidates were excluded, the recomputed statistics and flags match the procedure, likely wrong keys are pointed out but left alone, pass rates are clearly marked preliminary, and the panel's page prints cleanly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the exam statistics from the raw export and they match, as do the flags and pass counts. The panel sheet has plain-English notes and prints cleanly on two landscape pages. Pass rates are marked preliminary.
- **Nothing** (counts). I recalculated the scores, item figures, flags and pass counts from the raw data and they all matched. The panel notes are clear and accurate, the sheet prints cleanly, and pass rates are marked preliminary.
- **Nothing**. I recalculated the item, form, domain, pass and anchor flag results from the raw export and all matched. The notes are plain and accurate, the Flags tab prints cleanly on two landscape pages, and pass rates are marked preliminary.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is sound: its statistics, flags and pass counts match a fresh calculation from the raw responses. The panel notes are plain and specific, the two likely wrong keys are noted but left unchanged, and pass rates are marked preliminary. No mistakes were found.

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
| What it does best | Every figure I recomputed matched, and each flagged question has a specific plain-English note telling the electricians on the panel what to check. | Every item statistic and score total I recomputed matched, and the flag notes tell electricians in plain English what to check. | Every item statistic and flag I recomputed matched, and each flagged item has a specific plain-English note telling electricians what to check. |
| What holds it back | Most statistics are pasted values rather than live formulas, and flag notes run two printed lines rather than the one requested. | Notes run to two lines rather than one, and several repeat the same stock wording; the covering message is longer than she wanted. | Flag notes often run to two sentences or more over two lines, and the workbook holds fixed values rather than traceable formulas. |
| Why this grade | The right people were excluded, the statistics follow the written procedure exactly, and both suspected wrong answer keys are clearly called out but left alone. The panel's sheet prints cleanly, and pass rates are marked preliminary. | The figures match an independent recalculation, the right people were excluded, and two likely wrong answer keys are clearly called out but left alone. The panel's page is readable, prints cleanly and can be used as is. | The right people were excluded, the figures check out, and both likely wrong answer keys are clearly called out but left alone. The panel's page prints cleanly, and the message warns against sending out the full answer key. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the clean file from the raw export: 745 records, less 37 not status C, 5 Flint holds and 2 with under 60 answers = 701 (563 first attempts, 138 repeats). Matches.
- Recomputed N reached, p, r, omit %, not-reached % and KR-20 if deleted for all 120 items, including the two-key item 38 and the pretest criterion. All agree to 1e-9.
- Recomputed option % and option r for A-D on all 120 items, and checked the blanks where nobody chose an option and the key shading. No differences.
- Recomputed mean, median, SD, min, max, KR-20, mean p, mean r, the score distribution and all six domain rows, and checked the SEM, K-squared and CSEM formulas against PSY-07. All match.
- Recomputed pass counts: 325/563, 50/138 and 375/701. They match and are labelled preliminary.
- Recomputed the anchor check for 25 items against S26: deltas, D, quartiles, z, correlation and SD ratio. All match, and the five Z flags are right.
- Re-derived every flag from unrounded values. The same 23 items carry the same codes.
- Checked the Flags notes against option percentages, option r values and bank history. The statements hold.
- Checked the message's rekey claim for item 3: first-attempt passes go from 325 to 336, with 16 moving to passing and 3 to failing overall. Correct.
- Checked the item 77 first-week claim: 58.8% right in week 1 against 60.4% overall. Supported.
- Rendered the workbook to PDF. Flags prints landscape on two letter pages with a repeated header row and no clipped text, and each note fits on two lines.
- Checked the tabs, columns, decimal places and file name against PSY-07 section 8. All are present and as specified.

Inspector 2:

- Rebuilt the clean file from the raw export: 745 records, less 37 not status C, 5 Flint holds and 2 under 60 answered, leaves 701 (563 first attempts, 138 repeats). Matches.
- Checked duplicate candidates: the only repeats are the three interrupted sessions, and each has one later C record that is kept, as Walter's email says.
- Recalculated N reached, p, r, omit %, not-reached % and KR-20 if deleted for all 120 items, including the two-key item 38. No differences.
- Recalculated option % and r (option) for A-D on all 120 items and checked the keyed-option marking. No differences.
- Recalculated mean, median, SD, min, max, KR-20, SEM, Livingston K², CSEM at 68, mean p and mean r. All match.
- Recalculated all six domain rows and the full raw score distribution (frequencies sum to 563). All match.
- Recalculated pass counts: 325/563, 50/138 and 375/701. All match, and they are labelled preliminary on the tab and in its print header.
- Recalculated the anchor check against S26: both deltas, D, z, median, quartiles, correlation and SD ratio for 25 anchors. All match.
- Applied the section 7 flag limits to unrounded values: the same 23 items with the same flag codes.
- Compared item IDs, topics, domains, use, keys and anchors with the form map. All match.
- Checked the percentages, option letters and bank-history statements in the flag notes against the data. All are supported.
- Checked the message's claims: rekeying item 3 gives 336 first-attempt passes, 16 people up and 3 down; item 77 was already 59% right in the first week. Both correct.
- Checked the print setup and the page images I opened: Flags prints landscape on two letter pages with a repeated header row and no cut-off text. The five tabs and their contents follow section 8.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Records: 745 in export; 37 not status C (31 N, 3 I, 3 V) leaves 708; 5 Flint holds leaves 703; 2 with fewer than 60 answers leaves a clean file of 701. Reference group (ATTEMPT = 1) is 563; repeats are 138.
   - The work **agrees**
2. Form statistics, 100 OP items, N = 563, variances divided by N: mean 68.35, median 70, SD 13.32, min 31, max 97, KR-20 .905, SEM 4.11, K-squared at 68 = .905, CSEM at 68 = 4.69, mean p .686, mean r .277.
   - The work **agrees**
3. Preliminary pass counts at raw score 68: first attempts 325 of 563 (57.7%), repeats 50 of 138 (36.2%), all 375 of 701 (53.5%).
   - The work **agrees**
4. Domain KR-20 (items; mean; SD): D1 .554 (14; 9.78; 2.22), D2 .601 (18; 11.63; 2.80), D3 .607 (22; 14.83; 3.06), D4 .714 (22; 14.60; 3.82), D5 .655 (16; 11.15; 2.73), D6 .415 (8; 6.36; 1.39).
   - The work **agrees**
5. Anchor check against S26 p values, 25 items: median D 0.05, IQR 0.48, delta correlation .946, SD ratio .815. Five have |z| above 1.645: SEQ 77 (z -6.71, easier), 94 (-2.00, easier), 82 (2.15, harder), 93 (3.50, harder), 111 (4.68, harder).
   - The work **agrees**
6. 23 items are flagged (SEQ: flags): 2 R; 3 PL R D K; 9 R; 10 PL; 16 PH; 24 R; 32 D; 36 R; 45 PL R D; 46 PL R D K; 49 PH R; 50 PL O; 65 O; 77 Z; 82 Z; 89 R K; 93 Z; 94 Z; 95 D; 99 PH R; 109 R; 111 Z; 113 PH R.
   - The work **agrees**
7. Likely miskeys, to be noted but not changed: SEQ 3 (EM-25777, key A: p .085, r -.192; option C chosen by 81.9%, r .380) and pretest SEQ 46 (EM-26138, key A: p .119, r -.211; option C chosen by 70.5%, r .338). SEQ 89 also carries K, but no option separates strong from weak candidates (A .022, C .035), so it is a weak item rather than a clear miskey.
   - The work **agrees**
8. SEQ 38 (EM-20138) has two keys, A or C, either scored 1: p .670, r .291, not flagged; option A has r .070 but is keyed, so flag D does not apply.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/9788-run-the-fall-exam-item-analysis/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/9788-run-the-2026-reassessment-ratio-study/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
