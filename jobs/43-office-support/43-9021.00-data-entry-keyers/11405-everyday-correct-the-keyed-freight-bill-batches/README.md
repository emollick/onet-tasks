# Correct the keyed freight bill batches

[All jobs](../../../README.md) › [Office support](../../README.md) › [Data Entry Keyers](../README.md) › everyday assignment for O\*NET task 11405

> **O\*NET task:** Locate and correct data entry errors, or report them to supervisors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and correct keying errors in 18 batches of freight bills, hold what cannot be settled, and report every correction to the supervisor. |
|:---|:---|
| Employer (invented) | Old Portage Freight Lines, Fort Wayne, IN |
| To hand over | Corrected Excel load file and Excel correction report |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Reyes <creyes@oldportagefreight.com>  
> **To:** Wei Le <wle@oldportagefreight.com>  
> **Date:** Friday, January 16, 2026, 7:52 AM  
> **Subject:** Edit corrections, batches 3607-3624
>
> Morning Wei!
>
> Last night's edit ran on the paper freight bills we keyed Tuesday through Thursday, 18 batches, and it's a messier listing than usual. Two temps on the keys this week, so no big surprise. Can you take the whole set today and get it cleaned up for Rating? Alan Wang's group runs at 6 tonight and I'd love to have it by 4 so I can load it.
>
> The listing only gives you what the edit catches, and a lot of batches are out of balance too. Please go through all the bills, not just the E's. A handful of wrong accounts and classes got through to Rating last week and Alan was, well, Alan about it.
>
> Fix what BE-14 lets you fix. Anything you can't settle from the files, hold it and put it on the report for me. Nadia Dubois will pull those images Tuesday (we're closed Monday, don't forget!), so tell her what to look for on each one.
>
> What I need back, both Excel:
>
> 1. The corrected file, FBKEY_3607-3624_COR.xlsx, ready to load
> 2. The correction report, FBKEY_3607-3624_Corrections.xlsx, with the three tabs from BE-14 section 6
>
> Keep the operator code on every line of the report, please. I want to sit down with the temps next week and go over theirs.
>
> Attached: the keyed file, the edit listing, batch control, this month's tables, and BE-14 in case your copy is the old one.
>
> Oh, and there are donuts by the scanner. Adaeze brought them, so go early.
>
> Thanks!  
> Christina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BE-14\_Correcting\_Keyed\_Batches.docx](inputs/BE-14_Correcting_Keyed_Batches.docx) · Word document, 39 KB
- [Batch\_Control\_3607-3624.xlsx](inputs/Batch_Control_3607-3624.xlsx) · Excel workbook, 7 KB
- [Billing\_Tables\_Jan2026.xlsx](inputs/Billing_Tables_Jan2026.xlsx) · Excel workbook, 27 KB
- [FB210R1\_Edit\_Listing\_011526.txt](inputs/FB210R1_Edit_Listing_011526.txt) · text, 8 KB
- [FBKEY\_3607-3624.xlsx](inputs/FBKEY_3607-3624.xlsx) · Excel workbook, 102 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FBKEY\_3607-3624\_COR.xlsx](output/FBKEY_3607-3624_COR.xlsx) · Excel workbook, 102 KB
- [FBKEY\_3607-3624\_Corrections.xlsx](output/FBKEY_3607-3624_Corrections.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Christina,
>
> Batches 3607-3624 are done. The corrected file is ready to load, and the correction report has the three BE-14 tabs, with the operator code on every line.
>
> | | |
> |---|---|
> | Bills in the corrected file | 449 (451 keyed, less 2 duplicates deleted) |
> | Ready for Rating, STAT O | 440 |
> | Held, STAT H | 9 |
> | Corrections | 68 |
> | Referred to you | 10: the 9 held bills plus 1 that was never keyed |
> | Batches in balance | 16 of 18 |
>
> I checked every bill against the tables and batch control. 36 of the 68 corrections were on bills the edit had passed at O. Those include five accounts that were valid but belonged to another customer, and three wrong classes.
>
> **Still out of balance**
> - **3608:** the lines are 200 lb over. On SEQ 21 I can't tell which of the three weights is wrong.
> - **3615:** PRO 430562834 was never keyed. The batch is short 1 bill, 15 pieces and 2,802 lb.
>
> **For Nadia on Tuesday:** the REFERRED tab says what to look for on each of the 10.
>
> **Hazmat, please don't wait for Tuesday if you can help it:** BE-14 wants the hazmat desk to see these two, and the freight has already been picked up.
> - **3616 SEQ 9:** flammable adhesive keyed HM N.
> - **3623 SEQ 2:** cleaning compound keyed HM Y.
>
> **Please know before you load**
> - **SEQ gaps:** SEQ 6 is missing in 3612 and SEQ 1 in 3620. Those were the duplicates, and I did not renumber.
> - **3622 SEQ 8:** I changed the consignee state from OH to MI. The ZIP is Troy, Michigan, and DEST was keyed DET. There is also a Troy, Ohio, so this is the one correction I'd glance at if you have the image.
> - **Warnings:** I accepted four of the five because their batches balance with them. The fifth, a COD on 3611 SEQ 6, was a misplaced decimal: 27,798.90 is now 2,779.89.
> - **Edit not rerun:** I repeated the BE-14 checks on the corrected file, but I can't run FB210 from here.
>
> **For your talk with the temps:** I'm assuming T01 and T02 are theirs. Together they have 34 of the 78 lines on the report. Per 100 bills keyed, that is T02 24, AHU 19, AHA 17, T01 16 and CGA 12, so it isn't only the temps.
>
> Files are in output/:
> - FBKEY_3607-3624_COR.xlsx
> - FBKEY_3607-3624_Corrections.xlsx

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

- **Nothing**. Rechecking every bill against the customer, postcode, commodity and batch totals turned up no missed errors. The bills that cannot be settled are held with clear instructions, and the file is ready to load.
- **Nothing** (counts). I rechecked every bill against the tables and batch totals. All fixable errors were corrected, doubtful bills were held with clear instructions, the report matches the changes, and the file keeps its original layout for loading.
- **Nothing**. Every bill was rechecked against the tables and batch totals. All errors are fixed or properly held, the report matches the file exactly, and the two remaining imbalances are explained. The file can be loaded as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected file is ready to load: all 68 fixes follow the procedure and match the report, and 16 of 18 batches balance. The nine held bills and one never-keyed bill are clearly explained for follow-up. No mistakes were found.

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
| What it does best | It finds every error the edit listing missed, fixes only what the procedure allows, and leaves a file that loads as is. | It finds and correctly fixes the errors the nightly edit missed, and every correction is logged with a checkable reason. | It finds and correctly fixes the silent errors the edit listing missed, and every fix carries a checkable reason. |
| What holds it back | Some basis and referral notes are wordy, so the supervisor and image puller must read more than they strictly need. | The balance totals are typed values, and some basis notes are wordier than a supervisor needs. | Some basis and problem notes are wordy, and no short cover note flags the two batches still out of balance. |
| Why this grade | A full recheck of all 449 bills against the tables found no remaining errors except the nine properly held. Acceptable abbreviations were left alone, and each referral says exactly what to look for. Most keyers would miss a few. | I rechecked every bill against the tables and batch controls and found no missed or wrong correction. Ten unsettled problems are held with specific lookup instructions. Most experienced keyers would miss a few across 450 bills. | My own check of every bill against the tables and batch totals found no missed or wrong correction. Only unsettled bills are held, with exact instructions for checking the images. Most experienced clerks would miss a few. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked every bill against the tables and batch totals. All corrections hold, the unsettled bills are properly held with clear instructions, and the file keeps its original layout, so it can be loaded as it is.
- **Nothing** (counts). I rechecked every bill against the tables and batch totals. Every fixable error was corrected and logged, and the doubtful bills are held with clear instructions. The file keeps its original layout and can be loaded.
- **Nothing**. I rechecked every bill against the tables and batch totals. All fixable errors are corrected and logged, the unclear ones are properly held with clear instructions, and the file keeps its original layout, so it can be loaded.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected file is ready to load: all 68 fixes hold up against the tables and batch totals, and every change is logged. The ten unsettled bills are properly referred with clear instructions. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It found and correctly fixed every hidden error the edit missed, while holding only the bills the procedure says must be held. | It found and correctly fixed every error in the 18 batches, including many the edit missed, and held only what the procedure says to hold. | It found and correctly fixed every checkable error, including 36 on bills the edit had passed, and logged a specific basis for each. |
| What holds it back | The cover message is somewhat dense, and the edit program itself could not be rerun to confirm the file loads clean. | The cover message is dense, with operator error rates and side notes a busy supervisor must read through before loading. | The cover message is somewhat dense, with operator error rates and side notes the supervisor must read past before loading. |
| Why this grade | My own check of all 449 bills found no missed errors and no wrong changes. Unclear bills were held with precise instructions for checking the images. Most experienced keyers would miss or wrongly change a few. | Rechecking every bill against the tables and batch totals turned up no missed errors and no wrong fixes. The file loads as is, and the notes for pulling images are specific. Most experienced keyers would miss a few. | My own recheck of all 449 bills against the tables found no missed errors. Only the items the rules say to hold were held, each with clear instructions. Most experienced keyers would miss a few hidden errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran my own BE-14 checks on all 451 keyed bills: check digit, PRO order and range, voids, PU\_DT, accounts against name/city/state/ZIP, POINTS terminals, TERMS against BILL\_TO, line sums, COMMODITY, PKG and duplicates. Every exception found is either corrected or referred in the submission.
- Ran the same checks on the corrected file. Only the 9 held bills and the abbreviations BE-14 says to leave alone (FT WAYNE, AND, COMPANY, INC/CORP omitted) remain.
- Compared the keyed file with the COR file cell by cell. Tabs, columns, order and formats are unchanged, and every changed field is on the CORRECTED tab, with no unreported changes and no reported change missing.
- Checked both deleted duplicates (3612 SEQ 6 and 3620 SEQ 1). They match the earlier entries on every field and were removed from both tabs.
- Recalculated bills, pieces, weight and COD for all 18 batches. All BALANCE figures are right, and only 3608 (+200 lb) and 3615 (1 bill, 15 pieces, 2,802 lb short) remain out.
- Tested the judgement calls: 3611 COD decimal, 3616 COD transposition, 3617 SEQ 25 line 2 transposition, and 3608 SEQ 21 not settled by any single transposition or zero. All hold under BE-14 section 4.
- Checked the 10 REFERRED rows against the keyed file and tables. PRO, OPER, line, values and suggested readings are correct, and the 9 bills are at STAT H.
- Checked the counts in the message: 449 bills, 440 O, 9 H, 68 corrections, 36 on bills passed at O, five valid-but-wrong accounts, three wrong classes, and operator rates of 24/19/17/16/12. All are correct.
- Looked at report page images 1, 4 and 5. They are readable, with the three required tabs and the operator code on the lines.

Inspector 2:

- Field-by-field diff of the corrected file against the keyed file: same tabs, columns, order, data types and number formats. Only the 2 duplicates (3 detail lines) are gone, and SEQ was not renumbered.
- Every difference in the corrected file matches a row on CORRECTED. AS KEYED, CORRECTED TO, PRO and OPER are right on all 68 rows, and no change is unreported.
- Independent check of all 449 bills against CUSTOMER, POINTS, COMMODITY, PACKAGE and batch control. The only failures left are the 9 bills held at H; the other name differences are ordinary abbreviations that BE-14 says to leave.
- PRO check digits and sequence, less voids: all pass. The only gap is 430562834 in 3615, which is reported as never keyed.
- Batch balance recomputed for bills, pieces, weight and COD, header and detail: matches the BALANCE tab. Only 3608 (200 lb over in detail) and 3615 (short 1 bill, 15 pcs, 2,802 lb) are out.
- Duplicates 3612/6 and 3620/1 compared with 3612/5 and 3619/25: every field and line matches, so deleting them is right. 3611/17 is a different bill from 3611/16, so the PRO fix is right.
- Judgement calls tested against BE-14 section 4 (3608/21 weights, 3610/20 ZIP, 3612/3 and 3617/19 terms, 3612/7 commodity, 3617/15 bill-to, 3618/4 package, both HM bills, 3622/8 state, 3616/16 COD, 3617/25 weight): each was corrected or referred as the rule requires.
- Accounts, ZIPs, names and commodity facts quoted in the BASIS and REFERRED text looked up in the tables: all correct.
- Message figures recomputed (449 bills, 440 O, 9 H, 68 corrections, 36 on bills passed at O, 5 accounts, 3 classes, 34 of 78 lines, rates per 100 by operator): all correct.
- Viewed page images of the report's CORRECTED (first page), REFERRED and BALANCE tabs: readable, with no cut-off content that matters.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Kimi K3.1 Pro (Moonshot AI): nothing**. Both Excel files follow BE-14: corrections and deletions are documented, unresolved bills are held with image instructions, operator codes are present, and batch differences are reconciled or explained. They are ready to hand off and load.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The corrected file and report are usable as handed in; unresolved bills are held and referred as requested.
- **Muse Ember (Meta): nothing**. Independent recheck of all 449 bills against tables and batch control found no missed BE-14 errors; remaining anomalies are exactly the 9 held bills and 1 never-keyed bill, properly referred with instructions for Nadia and the hazmat desk.

After they looked for mistakes themselves:

- **GPT-6.1 Terra (OpenAI): nothing**. The corrected file and report are usable as delivered. Unresolved bills and the missing bill are identified for follow-up.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. The 68 report corrections reconcile exactly to the file changes, referred and held bills follow BE-14, balances tie to control except two explained differences, and formatting matches the original.
  - It found no mistake that matters.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 68 corrections in total under BE-14 (66 field corrections and 2 deleted duplicates). 37 of them are on bills the edit passed at STAT O or W rather than E, such as 3609/12 CNS\_ACCT 186501 to 186510, 3616/12 CNS\_ACCT 148029 to 148092 and 3621/23 SHP\_ACCT 157866 to 157686, where name, city and ZIP match a different account.
   - The work **agrees**
2. Corrected file holds 449 bills and 658 detail lines (from 451 and 661): 440 bills at STAT O, 9 at H, none at E or W. Deleted duplicates are 3612/006 (PRO 455301700, same as 3612/005) and 3620/001 (PRO 412832626, same as 3619/025).
   - The work **agrees**
3. 10 items referred. Nine held bills: 3608/021 detail weight 4,521 against header and control 4,321, line cannot be told; 3610/020 ZIP 48039 for Warren MI, several ZIPs; 3612/003 and 3617/019 TERMS COL with the shipper's account in BILL\_TO; 3612/007 line 1 code, description and class all disagree; 3616/009 and 3623/002 HM flag; 3617/015 third-party BILL\_TO 184468 not on file; 3618/004 package CT could be CTN or CRT. Tenth is the bill never keyed.
   - The work **agrees**
4. Bill never keyed: PRO 430562834 in batch 3615, inside the manifest range and not void. The batch is short 1 bill, 15 pieces, 2,802 lb and no COD.
   - The work **agrees**
5. PRO corrections from batch order, made on both tabs: 3609/011 430562951 to 430562591; 3616/013 426177470 to 426174770; 3611/017 441029061 (repeat of seq 016) to 441029072.
   - The work **agrees**
6. COD corrections from batch COD totals: 3611/006 27,798.90 to 2,779.89 (decimal slide, batch over by 25,019.01) and 3616/016 4,602.74 to 4,062.74 (transposition, over by 540.00). The 11,900.00 COD on 3620/005 and the weights over 15,000 lb on 3613/010, 3618/014 and 3623/020 balance and are accepted as keyed.
   - The work **agrees**
7. Header or line decided by batch control: TOT\_WT 3607/007 to 670, 3614/009 to 2,703, 3620/018 to 430; TOT\_PCS 3610/019 to 10, 3614/016 to 19; line WGT 3610/021 L1 to 690, 3612/009 to 1,080, 3616/003 to 7,860, 3617/025 L2 to 2,103; line PCS 3609/016 to 4, 3624/025 to 5.
   - The work **agrees**
8. After correction 16 of 18 batches balance to control on bills, pieces, weight and COD for header and detail. Left out: 3608 detail weight over by 200 lb (held bill 021) and 3615 short by the bill never keyed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
