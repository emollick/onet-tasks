# Reconcile April counterparty credit data

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21625

> **O\*NET task:** Maintain input or data quality of risk management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a utility's credit risk system records against ratings, collateral and contract registers, then prepare the correction load file and reconciliation workbook. |
|:---|:---|
| Employer (invented) | Perkiomen Energy Corporation, Philadelphia, PA |
| To hand over | CSV correction load file and four-tab Excel reconciliation workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Wells, Manager, Credit Risk <hwells@perkiomenenergy.com>  
> **To:** Jason Walsh <jwalsh@perkiomenenergy.com>  
> **Date:** Monday, May 4, 2026, 8:47 AM  
> **Subject:** FW: April month-end: CRMS extracts and load window
>
> Jason,
>
> Bernice is on the internal audit this month, so the April static data reconciliation is yours. Please reconcile the CRMS counterparty and collateral extracts to the ratings feed, Arthur's collateral register and Angela's agreement register, following CR-DS-04.
>
> I need two files by noon Wednesday so I can review them before they go to Samir:
>
> 1. The correction load file, CRMS_STATIC_LOAD_20260430.csv.
> 2. The reconciliation workbook, CRMS_Static_Recon_202604.xlsx, with the same four tabs as March.
>
> Bernice's March workbook and load file are attached for the layout. Her six open items carry into April, so show where each one stands now.
>
> I'll be calling the trading desk from the Credit Effect tab on Wednesday afternoon. Put any name that ends up with negative available credit or callable margin at the top, with a short comment on what caused it.
>
> Thanks,  
> Helen
>
> ---------- Forwarded message ----------  
> **From:** Samir Alvarado, CRMS Support <salvarado@perkiomenenergy.com>  
> **To:** Helen Wells  
> **Date:** Friday, May 1, 2026, 4:12 PM  
> **Subject:** April month-end: CRMS extracts and load window
>
> Helen,
>
> The April 30 static and collateral extracts are on the share, along with the ratings feed. The preliminary exposure run is in the NET_EXP_USD column.
>
> The static load window opens Wednesday, May 6 at 5:00 PM and the final exposure run starts at 9:00 that night. I need the approved load file by 4:00 PM. One row was rejected last month because the old value did not match the extract, so please check those before sending.
>
> Samir

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-DS-04\_Counterparty\_Static\_Data\_Standard.docx](inputs/CR-DS-04_Counterparty_Static_Data_Standard.docx) · Word document, 41 KB
- [CRMS\_COLLATERAL\_20260430.csv](inputs/CRMS_COLLATERAL_20260430.csv) · CSV table, 6 KB
- [CRMS\_CPTY\_STATIC\_20260430.csv](inputs/CRMS_CPTY_STATIC_20260430.csv) · CSV table, 29 KB
- [CRMS\_STATIC\_LOAD\_20260331.csv](inputs/CRMS_STATIC_LOAD_20260331.csv) · CSV table, 2 KB
- [CRMS\_Static\_Recon\_202603.xlsx](inputs/CRMS_Static_Recon_202603.xlsx) · Excel workbook, 19 KB
- [Master\_Agreement\_Register\_20260430.xlsx](inputs/Master_Agreement_Register_20260430.xlsx) · Excel workbook, 23 KB
- [Ratings\_Feed\_20260430.csv](inputs/Ratings_Feed_20260430.csv) · CSV table, 12 KB
- [Treasury\_Collateral\_Register\_20260430.xlsx](inputs/Treasury_Collateral_Register_20260430.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CRMS\_STATIC\_LOAD\_20260430.csv](output/CRMS_STATIC_LOAD_20260430.csv) · CSV table, 5 KB
- [CRMS\_Static\_Recon\_202604.xlsx](output/CRMS_Static_Recon_202604.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Helen,
>
> The April load file and reconciliation workbook are ready for your review. I found 69 breaks: 67 are corrected in the load file (86 rows) and 2 are held. I checked every old value, including the row rejected last month, against the April 30 extract, and all of them match.
>
> **For your desk call** (top of the Credit Effect tab, on preliminary exposure)
>
> | Counterparty | Available credit | Margin callable | Cause |
> |---|---|---|---|
> | Kestrel Retail Energy | (\$4,318,220) | n/a | S&P cut Harcourt National Bank to BBB+ on 4/20, so its \$6.0M LC no longer counts |
> | Caldera Midstream | (\$2,641,380) | \$7,641,380 | S&P cut to BB+ on 4/17; limit falls to \$5.0M and CSA threshold to zero |
> | Stonecat Energy Trading | (\$1,934,600) | n/a | Rockhaven guaranty expired 4/24 with no renewal; limit is 0 |
> | Great Cypress Paper | (\$806,540) | n/a | Limit override expired 3/31; limit returns to \$12.0M |
> | Northfork Energy Marketing | \$2,881,550 | \$4,118,450 | Guarantor cut to BBB-/Baa3; threshold falls to \$5.0M |
>
> The margin figures follow the CR-DS-04 formula. Minimum transfer amounts are not on Angela's register, so check the CSAs before calling.
>
> **Please look at these before approving**
> - **Meridian Nitrogen:** the file cuts the limit from \$25M to \$20M. Your 4/16 review has it at Grade 3, but BBB+/Baa2 is Grade 4 under the weaker-rating rule, and there is no override on file. If \$25M was intended, it needs an override.
> - **Cedar Fork Municipal Gas:** its agreement has no close-out netting, but CRMS had it as netted. The \$3.34M exposure is therefore understated, and the final run will show the gross figure against a \$10M limit.
> - **Laurel Highlands (held):** it is set up twice, as C10471 and C11024. The combined limit is \$15M against a \$12M cap, and combined exposure is \$9.3M.
> - **Three Locks Storage (held):** it has an active agreement but no CRMS record. The register shows the onboarding form came to Credit on 4/28.
>
> **Bernice's six items**
> - **Closed:** Orchard Hill and Windgap.
> - **Close once the load is accepted:** Stonebridge, Falls Run and Lakota Plains. Lakota is resent with the correct old value, A1.
> - **Still open:** Stonecat.
>
> There are 12 new open items. The nearest deadline is Nittany Retail's \$1.5M LC, which expires 5/15 with no auto-extension. Cold Spring's \$2.0M LC follows on 5/29. Each would be over its limit without its LC.
>
> I dated the workbook and the new items 5/4 and assigned the owners myself, so please change any that are wrong.
>
> Jason
>
> Files are in output/:
> - CRMS_STATIC_LOAD_20260430.csv
> - CRMS_Static_Recon_202604.xlsx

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

- **Nothing**. I rebuilt the comparison from the source files. Every correction matches, old values agree with the system, and the five names needing calls are right and at the top. All six March items are updated.
- **Nothing** (counts). I rebuilt the corrections independently from the source registers and all 86 load rows agreed. The five names needing calls are correct and listed first, and last month's six open items are all accounted for.
- **Nothing**. I rebuilt the comparison from the source files. Every correction matched, every old value agrees with the system extract, and the five names to call are right and listed first. Helen can review it and send it on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The correction file matches an independent rebuild from the source records on all 86 rows. The workbook puts the five names needing a desk call at the top with correct figures and causes, and updates all six March items. No mistakes were found.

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
| What it does best | Every old value in the 86-row load file matches the extract, and the five names needing calls sit at the top with clear causes. | Every old value in the 86-row load file matches the extract, and the corrected grades and limits all agree with the policy standard. | Every old value in the 86-row load file matches the extract, and the hard cases are caught and correctly loaded or held. |
| What holds it back | The Open Items tab is dense, and urgent overages sit below closed March items with no target dates on most actions. | The Exceptions tab is long and dense, with mixed number and text alignment, so reviewing it line by line takes effort. | The workbook is dense, and the netting problem at Cedar Fork sits in a footnote below the Credit Effect table. |
| Why this grade | The corrections checked out against the source records, including the easily missed ones. The file should load without rejections, the manager can call the desk straight from the sheet, and all six old items are accounted for. | The load file should go through without rejections. The subtle traps were caught, the five problem names sit at the top with clear causes, and all six March items are resolved. Most professionals would miss something here. | The correction file should load without rejections. The five names needing a call are at the top with clear causes, and all six March items are resolved or updated. Most professionals would miss at least one trap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rebuilding the comparison from the source files gave exactly the same corrections, with every old value matching the extract. The names for the desk call, their amounts and the follow-up items are right and clearly explained.
- **Nothing** (counts). I rebuilt the corrections from the source files and got the same 86 rows. Every old value matches the extract. The five names for the desk call are the right ones, and judgement points are flagged for the manager.
- **Nothing**. I rebuilt the corrections independently from the source files and all 86 load rows matched. The names for the desk call are right, the earlier open items are followed up, and judgement points are clearly flagged for the manager.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work is accurate and ready for review. All 86 correction rows match the source records and the data standard, the five customers needing a call come first with clear causes, and last month's six open items are each accounted for. No mistakes were found.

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
| What it does best | Every correction, derived limit and old value matches an independent rebuild from the source registers, so the load file can go forward. | The load file catches every correction the standard requires, and every old value matches the April extract, so no row should be rejected. | Catches every planted data error, and all old values in the load file match the extract, so it can be loaded without rejections. |
| What holds it back | Some comments and open-item notes are dense, and the wide tabs print very small. | Some pages are dense in small type, and the dates and owners on new open items were assumed and need confirming. | Some table comments are terse, and the wide tabs print very small, so the desk-call sheet is easier to read on screen. |
| Why this grade | I rebuilt the reconciliation from the source files and found no errors. It catches the subtle traps, puts the five call names on top with clear causes, and flags the decisions the manager must make. | An independent rebuild of the reconciliation gave the same corrections and the same five names for the desk call. The message also flags the manager's own limit decision that breaks policy. Most professionals would miss something here. | Rechecking the data gave the same corrections, limits and problem names. The load file follows the rules exactly, the urgent calls sit at the top with causes, and doubtful items are flagged. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full reconciliation in code from the five April source files and CR-DS-04: 86 expected load changes. All 86 submitted rows match on key, field, old value and new value.
- Checked load file format: header, NULLs, dates, quoting, order, 10-row adds and single-row deletes all follow section 5.
- Checked LEI check digits: register LEIs all pass. CRMS is blank for C10013 and fails for C10129, and both are corrected.
- Checked every rating row's SOURCE\_REF date against the ratings feed. All agree, and Stonecat correctly cites the lapsed guaranty.
- Recomputed grades, caps (rated/internal, % of TNW, guaranty), overrides and CSA thresholds for all active names. All agree.
- Recomputed LC eligibility from bank ratings. Only the two Harcourt LCs change to N, and First Schuylkill correctly stays N.
- Recomputed available credit and callable margin for every active name. The five names at the top are the right ones with the right amounts, and no other name qualifies.
- Credit Effect tab: all 25 names with a limit, threshold or LC/cash change are present, and formulas and cached values are right.
- Summary counts (142/44/46/48/141 compared; 69 breaks, 67 loaded, 2 held) recounted and tie to the Exceptions tab and the 86 rows.
- Exceptions tab: each single-row load reference traced to the load file, and field, values, reason and source reference agree.
- Open Items: the six March items are shown with supportable status. Laurel Highlands totals, the limit reviews, the lapsed guaranty and the two LCs expiring within 30 days are all present and correct.
- message.md figures and claims checked against the workbook and inputs. All agree.
- Viewed the page images for the Summary, Credit Effect and Open Items tabs and the first Exceptions page: four tabs as in March, nothing missing or overlapping that affects use.

Inspector 2:

- Rebuilt the full reconciliation in code from the extracts, ratings feed, agreement register, CSA tables and Treasury register under CR-DS-04. All 51 counterparty field breaks match those handed in; none missed, none extra.
- Rebuilt the collateral reconciliation: 10 field updates, 2 adds (GTY-0263, LBB-26-00718) and 4 deletes. All agree.
- Checked every OLD\_VALUE for updates and deletes in the load file against the April 30 extracts: all match, including Lakota Plains at A1.
- Load file format: 86 rows, right columns, sort order, NULL handling, 10 rows per add and single-row deletes. Conforms to section 5.
- Grades, caps, TNW percentages, guaranty caps, overrides and CSA table thresholds recalculated for all active names: agree.
- LEI check digits: only C10129 fails in CRMS, and the replacement LEI passes. The Stonebridge LEI passes.
- Letter of credit eligibility by issuing bank: Harcourt (BBB+/A3) correctly moved to N. First Schuylkill is already N. The others are eligible.
- Credit Effect: all 25 names, exposures, limits and LC/cash before and after, and thresholds match my figures. Formulas are correct.
- Tested all active names for negative available credit or callable margin: only Kestrel, Caldera, Stonecat, Great Cypress and Northfork, with the amounts stated.
- Open items: all six March items are shown with correct status. Duplicate ID, missing record, limit reviews, lapsed guaranty and LCs expiring within 30 days are all listed.
- Laurel Highlands combined limit (\$15.0M), exposure (\$9,302,150) and headroom (\$2,697,850) agree.
- Summary counts (69 breaks, 67 loaded, 2 held) and the tie-out to 86 rows agree with the Exceptions tab and load file.
- Rating action dates quoted were checked against the feed: correct.
- Figures in the message agree with the workbook and the sources.
- Page images for Summary, Credit Effect, Open Items and the first Exceptions page are readable, and the four-tab layout follows March.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The load file has 86 data rows: 52 counterparty field updates on 23 counterparties, 10 collateral updates, 20 rows adding two instruments (GTY-0263 for C10374 and LC LBB-26-00718 for C10791), and 4 deletes (L20388 expired guaranty, L20397 returned LC, L20402 superseded guaranty, L20533 LC entered twice). Scope is 142 ACTIVE counterparties and 48 collateral records.
   - The work **agrees**
2. Nine limits are reduced and none raised: C10091 25M to 20M, C10126 6M to 5M, C10134 25M to 20M, C10178 15M to 12M (override expired 3/31/2026; OVR\_FLAG to N and OVR\_EXPIRY to NULL), C10230 15M to 12M, C10465 12M to 5M, C10567 6M to 0, C10741 1M to 0 (agreement terminated; STATUS to SUSPENDED), C10866 12M to 10M (guaranty cut to 10M).
   - The work **agrees**
3. Eight grades change, using the weaker of S&P and Moody's for the credit entity: C10091 3 to 4, C10126 5 to 6, C10134 3 to 4, C10201 4 to 3, C10230 4 to 5, C10465 5 to 6, C10567 4 to U, C10644 4 to 5.
   - The work **agrees**
4. Six thresholds change: C10181 NULL to 0, C10201 8M to 12M, C10230 10M to 5M, C10446 NULL to 2M, C10465 8M to 0, C10678 5M to 3M. The moves for C10201, C10230 and C10465 come from the CSA rating tables after April rating actions.
   - The work **agrees**
5. Four names have negative available credit after correction: Kestrel Retail Energy C10624 -4,318,220 (its 6M LC is ineligible after Harcourt National Bank fell to BBB+), Caldera Midstream C10465 -2,641,380 (downgrade to BB+), Stonecat C10567 -1,934,600 (Rockhaven guaranty lapsed 4/24/2026), Great Cypress Paper C10178 -806,540 (expired override).
   - The work **agrees**
6. Margin is callable after correction from two names: Caldera C10465, 7,641,380 (threshold now 0), and Northfork Energy Marketing C10230, 4,118,450 (9,118,450 exposure less the 5M threshold). Falls Run, Osprey Point Energy Services, Quarry Street and Ironwood show negative available credit on the uncorrected data and clear.
   - The work **agrees**
7. Held, not loaded: duplicate set-up of Laurel Highlands Gas Supply, C10471 and C11024, same LEI, combined limit 15M against a 12M cap and combined exposure 9,302,150; and Three Locks Storage, active agreement NAE-1185 with no CRMS record. Also listed as open: limit reviews for Juniata (grade 4 to 3) and Marlin Bay (guaranty 10M to 20M), LCs expiring 5/15 (Nittany, 1.5M) and 5/29 (Cold Spring, 2M), the lapsed Stonecat guaranty, and the four negative names.
   - The work **agrees**
8. March open items: 01 Stonebridge LEI now on register, loaded and closed; 02 Orchard Hill limit raised to 16M on 4/14, closed; 03 Stonecat guaranty lapsed 4/24 with no renewal, still open; 04 Windgap set up as C11021, closed; 05 Falls Run LC extended to 4/15/2027, loaded and closed; 06 Lakota Moody's rating resent with old value A1 and new value A3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
