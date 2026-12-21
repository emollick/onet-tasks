# Run the fall exam item analysis

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 9788 of [Statistical Assistants](../../../jobs/43-office-support/43-9111.00-statistical-assistants/README.md)

> **O\*NET task:** Compute and analyze data, using statistical formulas and computers or calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/43-office-support/43-9111.00-statistical-assistants/9788-everyday-run-the-fall-exam-item-analysis/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Compute item, form, domain and anchor statistics for a 120-question electrical maintenance certification exam and flag questions for an expert panel to review. |
|:---|:---|
| Employer (invented) | Great Lakes Skilled Trades Certification Board, Detroit, MI |
| To hand over | Excel workbook with five tabs |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Glenda, Ama,
>
> The F26 workbook is done: five tabs per PSY-07 Rev. 5, scored with the key exactly as it stands in the form map.
>
> **For the panel**
> - **23 of the 120 items are flagged.** The Flags tab prints landscape on two pages, with the codes explained under the table.
> - **Items 3 and 46 look miskeyed.** Both are keyed A, but most candidates chose C (82% and 71%), and they were the stronger candidates. Item 46 is pretest, so it doesn't affect scores.
> - **Items 32, 45 and 95 come next.** In each, an unkeyed answer is drawing stronger candidates.
> - **Item 77 (group lockout) is the anchor to look at.** It went from 38% right in April to 60% now. Four other anchors also flagged: 82, 93, 94 and 111.
>
> **Form results**
>
> | | Tested | Passing (preliminary) | Pass rate (preliminary) |
> |---|---|---|---|
> | First attempts | 563 | 325 | 57.7% |
> | Repeats | 138 | 50 | 36.2% |
> | All candidates | 701 | 375 | 53.5% |
>
> For first attempts, the mean is 68.35, the SD 13.32 and KR-20 is .905. The pass counts are marked preliminary on the Form Summary tab and in its print header.
>
> **Things to know**
> - **Item 3 affects pass/fail.** If the panel changed its key to C, passes would go from 375 to 388 overall: 16 candidates would move to passing and 3 to failing. This is a side calculation and isn't in the workbook.
> - **Two completed sessions were dropped for answering fewer than 60 items.** They are 5111905 (30 answered, 23 minutes) and 5126525 (47 answered, 25 minutes), both at DET1. They look like early crashes, but Walter's email doesn't mention them. He may want to check before scores go out.
> - **I didn't have the item text.** The notes say what the numbers show and what to check, not what the options say.
> - **The notes wrap.** Each is a short entry that runs to two printed lines, because one line couldn't hold both the finding and what to check.
> - **Ama, every tab but Form Summary shows keys.** The form map is marked not to go outside Psychometrics / Exam Development. If the panel only needs the flags, print just that tab, which also keeps the pass rates out of the packet.
>
> The file is `output/IEMT_F26_Item_Analysis.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the figures and flags from the raw data and they match. The notes are plain and point to the right checks. Item 24's loose remark about earlier forms leaves the panel's check unchanged.
- **Nothing** (counts). I recalculated the item, form and anchor figures from the raw data and all matched. The panel notes are clear and print cleanly. One note loosely calls an item's past results "low", but the panel would check the same thing.
- **Nothing**. I recalculated the main statistics, flags and pass counts, and they matched. The notes are clear and the panel sheet prints cleanly. Item 24's history is loosely worded, but the panel would still make the same check.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note on item 24 (panelboard load balancing) says its r, the measure of how well it separates strong from weak candidates, was low on earlier forms too. It was .16 to .21, above the sheet's .15 limit each time; this drop is new. *(fact or figure)*

The verdict: The workbook is accurate and ready for the panel: every statistic and flag matches a full recalculation, pass rates are marked preliminary, and the notes are plain and specific. One note, on item 24, wrongly describes the item's past results as low.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every statistic and flag I recomputed matches, and each flagged item has a plain-English note telling electricians what to check. | Every item figure and flag I recomputed matches, and the panel notes say in plain English what happened and what to check. | Every item statistic and flag matches an independent recalculation, and each flagged item gets a plain-English note telling electricians what to check. |
| What holds it back | Several notes run to two dense lines with small print on paper, and item 24's note wrongly says its earlier r was low too. | Notes run to three or four short sentences instead of one line each, and the item 24 note slightly misstates its history. | The note on item 24 wrongly suggests its weak separation is long-standing, and the Flags tab prints in fairly small type. |
| Why this grade | The right candidates were removed, the recomputed figures match exactly, and the panel's sheet says where to start and what to check. One harmless wording slip about an item's history is the only error found. | The right people were excluded, the numbers are correct, and all five tabs are there. The panel's page prints cleanly, says where to start and explains each problem in everyday words. The one slip is harmless. | The right people were excluded, the numbers are correct, and pass rates are marked preliminary. The panel's page says where to start and explains each problem plainly. One loosely worded note does no harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Filtering: rebuilt from the CSV. 745 sessions, 708 completed, minus 5 Flint holds, minus 2 with under 60 answered, leaves 701 (563 first attempts, 138 repeats). All match.
- Item Statistics: recomputed N reached, p, r, omit %, not-reached %, KR-20 if deleted and flags for all 120 items. No differences. Key, domain, topic, use and anchor also match the form map, including the A/C double key on item 38.
- Option Analysis: recomputed all option percentages and option r values. No differences. Key shading, stars, red marks and blanks for unchosen options are right on the pages viewed.
- Form Summary: mean 68.35, median 70, SD 13.32, KR-20 .905, SEM 4.11, K² .905, CSEM 4.69, mean p .686 and mean r .277 all reproduced. The six domain rows and the full score distribution match.
- Pass counts: 325/563, 50/138 and 375/701 at raw score 68 reproduced, and labelled preliminary.
- Anchor Check: the S26 rows were used for all 25 anchors. Deltas, D, median, IQR, z, correlation .946 and SD ratio .81 all match. The formulas trace correctly, and the five Z flags (77, 82, 93, 94, 111) are right.
- Flags tab: the 23 flagged items and their codes match an independent application of section 7 to unrounded values.
- Flags notes: checked the percentages, miss counts, option claims and earlier-form comparisons against the data and bank history. No wrong figures found.
- Print: Flags is landscape, fits the page width, repeats its header row and prints on two readable pages with no cut-off notes.
- Completeness: the file name, the five tabs, their required columns and the decimal places in the tables follow PSY-07 and the memo.

Inspector 2:

- Rebuilt the clean file from the raw CSV: 745 sessions, less 31 N, 3 I, 3 V, 5 Flint holds and 2 with under 60 answered, gives 701 (563 first attempts, 138 repeats). All match.
- Recomputed N reached, p, r, omit %, not-reached %, KR-20 if deleted and flags for all 120 items. Every value matches.
- Recomputed option % and option r for A-D on all 120 items. All match, the key marking is right (including A/C on item 38), and r is blank only where nobody chose the option.
- Recomputed the form statistics: mean 68.35, median 70, SD 13.32, KR-20 .905, SEM 4.11, K2 .905, CSEM 4.69, mean p .686, mean r .277. All match.
- Recomputed the six-domain table and the full score distribution (31-97, total 563). All match.
- Recomputed pass counts: 325/563, 50/138 and 375/701. They match and are labelled preliminary.
- Recomputed the anchor check against the S26 rows only: 25 anchors, median D 0.05, IQR 0.48, correlation .946, SD ratio .81. The Z flags on 77, 82, 93, 94 and 111 match.
- Applied the PSY-07 section 7 limits to unrounded values: 23 flagged items with the same codes as the Flags tab.
- Checked the percentages, counts and earlier-form comparisons in all 23 notes against the data. All hold except the remark on item 24's earlier r.
- Looked at all 10 printed pages: Flags is landscape, fits the page width and repeats its header row, with no clipped or overlapping text.
- Checked the required tabs, columns, decimals and file name against the brief and PSY-07 section 8. All are present.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
