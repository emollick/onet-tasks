# Verify December service sales warehouse load

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16121

> **O\*NET task:** Verify the structure, accuracy, or quality of warehouse data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a truck dealer's December repair-order warehouse table against the source system, explain every difference, and hand back a verification workbook with a release decision and row-level fixes. |
|:---|:---|
| Employer (invented) | Forest City Truck & Trailer Group, Rockford, IL |
| To hand over | Excel workbook (check results, branch tie-out, variance bridge, exceptions list) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Hayes <jhayes@forestcitytrucktrailer.com>  
> **To:** Homer Petrov <hpetrov@forestcitytrucktrailer.com>  
> **Cc:** Minh Morales <mmorales@forestcitytrucktrailer.com>  
> **Date:** Wednesday, January 7, 2026, 8:12 AM  
> **Subject:** December service sales verification
>
> Homer,
>
> December service is final-closed in DMS as of Monday night. Please run the month-end verification on FACT_REPAIR_ORDER and tell me whether we can release it. Donald Campbell's Service Scorecard refreshes off it Friday morning, so I need your workbook by noon tomorrow.
>
> Everything was pulled Tuesday morning and is attached:
>
> - DMS register for December, final, voids included
> - SVC-410 close control report
> - FACT_REPAIR_ORDER, December close dates
> - DIM_CUSTOMER and DIM_BRANCH, full tables
> - Nightly job log, December 1 through January 5
> - Table spec and the DW-QA-04 procedure
>
> Send back the one Excel workbook, laid out per section 4 of DW-QA-04. Three things I care about:
>
> 1. The bridge has to close. I want the whole difference between the register and the fact laid to a cause, in rows and in dollars, and the cause should be what actually happened in the load, not just "missing" or "mismatch."
> 2. Minh will make the fixes straight from your Exceptions tab. Every bad row gets its own line with the right value and what to do to it. If the order of the fixes matters, say so.
> 3. Show me the branch tie-out as it stands now and as it will look once the fixes are in.
>
> It was a messy month: Rochelle opened on the 8th, and the territory realignment took effect on the 15th. Don't fix anything in the tables yourself, just the workbook.
>
> Judith
>
> Judith Hayes  
> Data Warehouse Manager  
> Forest City Truck & Trailer Group, Rockford, IL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DIM\_BRANCH.csv](inputs/DIM_BRANCH.csv) · CSV table, 1 KB
- [DIM\_CUSTOMER.csv](inputs/DIM_CUSTOMER.csv) · CSV table, 120 KB
- [DMS\_RO\_register\_202512.csv](inputs/DMS_RO_register_202512.csv) · CSV table, 620 KB
- [DMS\_close\_control\_report\_202512.pdf](inputs/DMS_close_control_report_202512.pdf) · PDF, 6 KB
- [DW-QA-04\_month\_end\_verification.docx](inputs/DW-QA-04_month_end_verification.docx) · Word document, 38 KB
- [DW\_SVC\_RO\_NIGHTLY\_log.txt](inputs/DW_SVC_RO_NIGHTLY_log.txt) · text, 18 KB
- [DW\_SVC\_table\_spec.xlsx](inputs/DW_SVC_table_spec.xlsx) · Excel workbook, 10 KB
- [FACT\_REPAIR\_ORDER\_202512.csv](inputs/FACT_REPAIR_ORDER_202512.csv) · CSV table, 679 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DW-QA-04\_SVC\_202512.xlsx](output/DW-QA-04_SVC_202512.xlsx) · Excel workbook, 60 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Judith,
>
> December is a **HOLD**. Five of the seven Critical checks fail, so don't let the Service Scorecard refresh until Minh's fixes are in and the checks have been rerun. The register itself ties to SVC-410 exactly.
>
> **The bridge closes to zero.** The fact is over the register by 76 rows and \$75,170.12:
>
> | What happened in the load | Rows | Net sales |
> |---|---|---|
> | 12/11 job abended after committing 100 rows; the restart inserted them again | +100 | +105,745.00 |
> | 12/19 Joliet extract was missing; the branch was skipped and never picked up | −28 | −32,480.94 |
> | 12/22 customer extract was stale; lines for three new accounts were rejected | −7 | −6,760.36 |
> | Voids made in DMS 1/2 to 1/5, ignored because the job had moved to January close dates | +11 | +11,370.76 |
> | Corrections made in DMS 1/2 to 1/5, ignored for the same reason (34 rows) | 0 | −2,704.34 |
> | **Total** | **+76** | **+75,170.12** |
>
> **Rochelle and the realignment don't move the total:**
> - **Rochelle:** 10 lines (\$12,814.34) sit on the Unknown branch because its branch row was added two days after it opened.
> - **Realignment:** 26 lines closed 12/15 and 12/16 are still in the old territories.
>
> **Fixes:** Exceptions has 228 bad rows, one line each, with the fix order at the top. Minh has 219:
> 1. Close three old customer versions.
> 2. Delete the 100 second copies.
> 3. Reload 116 RO and pay type keys.
> 4. Clear the seven reloaded lines from the error queue, so they can't load a second time.
>
> **Tie-out:** Only Peoria ties today. I applied the listed fixes to a copy of the extracts, and every branch then ties to the penny. I changed nothing in the live tables.
>
> **Friday:** If the live rerun matches my copy, the status becomes RELEASE WITH EXCEPTIONS and the Scorecard can refresh.
>
> **Still open after the fixes:** Nine lines go to Kathryn Nelson, and they don't block release.
> - **Open dates:** Five lines have an open date after the close date. The register doesn't show the true date, so I left it for the branch to confirm.
> - **Labor hours:** Four lines look ten times too high, 130.5 hours in all. My corrected hours are estimates. Dollars aren't in question.
>
> If she corrects any of them, those lines need their own reload, because the nightly job now ignores December.
>
> The January cutoff will cause the same problem every month that DMS keeps correcting after the 1st. I'd have Minh keep the prior month in the nightly run until final close.
>
> The workbook is `output/DW-QA-04_SVC_202512.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The hold decision is clear, the whole difference is explained by cause, and every bad row has its fix in order. One summary remark omits a slightly short branch, but the branch table shows it correctly and no action changes.
- **Nothing** (counts). The hold decision, causes and fix list are right; applying the fixes to the data leaves no mismatches. One summary note omits Rockford as slightly short, but it points to the branch table, which shows it correctly.
- **Nothing**. I rechecked the bad rows against the source files and they match. The whole difference is explained and the fixes are clear. One summary note omits a slightly short branch, but the branch table shows it, so nothing changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Results summary says only Joliet and Rochelle are short of the register. Rockford Sales & Service is short too, by 1 row and \$2,528.16. The workbook's own branch tie-out shows this correctly. *(fact or figure)*

The verdict: The workbook correctly holds the release, explains the full \$75,170.12 difference by cause, and gives a correct, ordered fix for every bad row. Its only flaw is a summary sentence that omits Rockford Sales & Service from the branches running short.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every dollar and row of the difference is traced to a logged load failure, with 228 ready-to-run fix lines in a safe order. | The whole register-to-warehouse difference is traced to specific load failures, with job log evidence and a zero unexplained balance in rows and dollars. | Every dollar and row of the difference is traced to a logged load event, with 228 ready-to-run fix lines in a sensible order. |
| What holds it back | The Results note names only Joliet and Rochelle as short, missing Rockford Sales & Service, though the branch table shows it. | The Results note names only Joliet and Rochelle as short, missing Rockford Sales & Service, and the Exceptions tab is wide and dense. | The Results summary names only Joliet and Rochelle as short, leaving out Rockford Sales & Service, though the branch table shows it. |
| Why this grade | It gives the right hold decision, explains the whole difference to zero from the job log, and tells the fixer exactly what to change and in what order. The only slip is one harmless summary sentence. | The hold decision is right, every dollar of difference is explained, and all 228 bad rows have a value, fix and owner in a workable order. The one slip is a summary note the tie-out corrects. | It gives a clear HOLD decision, explains the full \$75,170.12 difference with nothing left over, and lists every bad row with its fix. The one slip is a summary remark that the workbook's own table corrects. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The hold decision is right, the whole difference is explained, and the repair list matched my own check of the source files exactly. The two slips are wording only; row numbers, run number and branch table are correct.
- **Nothing** (counts). The hold decision is right, the whole difference is explained, and the rows to delete or reload match the source files exactly. The two wording slips change no fix, figure or decision.
- **Nothing**. The hold decision is right, the whole difference is explained, and applying the listed fixes to the extracts made every record match. The two wording slips change no fix, total or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The 100 duplicate rows marked for deletion are called "second copies" from the December 11 restart. They are the first copies, left by the run that crashed. The row keys and run number given are correct, so the fix still works. *(wording)*
2. The Results tab says Joliet and Rochelle are the short branches. Rockford Sales & Service is short too, by 1 row and \$2,528.16, as the workbook's own branch tie-out shows. *(fact or figure)*

The verdict: The workbook correctly holds December, explains the whole \$75,170.12 difference by cause, and lists every bad row with a fix that works. Its only faults are two small wording slips: duplicates labelled the wrong way round, and one short branch left out of a note.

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
| What it does best | Every dollar and row of the difference is traced to a logged load event, with exact, correctly ordered fixes for each bad row. | Every dollar and row of the difference is traced to a logged load event, and the listed fixes bring every branch to an exact tie. | Every dollar and row of the difference is traced to a specific load failure, with 228 itemized exceptions Minh can act on in order. |
| What holds it back | Small wording slips: crashed-run rows are called second copies, and the Results note omits Rockford from the short branches. | Small wording slips: the crashed run's rows are called second copies, and the Results note omits Rockford from the short branches. | Small wording slips: it calls the crashed run's rows "second copies" and leaves Rockford Sales & Service out of the short branches. |
| Why this grade | It makes the right hold decision, explains the whole difference to zero, and lists 228 bad rows with usable fixes. It also proves the branches tie afterwards. The two slips are wording only and change no fix. | It makes the right hold decision, explains the whole difference by what happened in the load, and gives 228 ordered, usable fix lines. Applying those fixes to the files makes everything match. Only harmless wording slips remain. | It gives the right hold decision, explains the whole difference down to zero, and lists every bad row with its correct value and fix. Most professionals would miss a cause or a fix-order trap; its slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Register against SVC-410: 4,284 ROs, 5,114 lines, \$5,811,761.01, and 25 voided ROs (33 lines). Every branch I rebuilt agrees.
- Rebuilt all 13 checks from the CSVs. Failed counts match the workbook: V02 15, V03 100, V04 35, V05 11, V06 34, V08 10, V09 3, V10 29, V12 5, V13 4, with V01, V07 and V11 passing. Tested counts and dollars also match.
- Variance bridge: +100, -28, -7, +11 and 0 rows give +76 rows and \$75,170.12. Each cause matches the job log, and the 45 rows ignored in January equal 11 voids plus 34 corrections.
- Exceptions tab: all 228 lines compared by script with the register, fact and dimension files. RO, pay type, ro\_fact\_key, current values, right values, customer\_key version, branch\_key and net sales are all correct.
- The 100 duplicate pairs are identical apart from surrogate key and batch number. Batch 2025121101 holds exactly 100 rows, so the delete instruction is safe.
- Fix order: none of the step 3 reload keys bills to the three accounts with two open versions, as the workbook says. Minh's count of 219 lines and 116 reload keys is right.
- Tie-out: the as-loaded figures match my rebuild for all 15 branches and Unknown. The after-fixes figures tie to the register.
- Recalculated the workbook in LibreOffice: no cell changed and there were no formula errors.
- Page images: Results, Tie-out, Variance bridge and the sampled Exceptions pages are readable with no cut-off text.
- message.md: its figures, causes and release status agree with the workbook and the inputs.

Inspector 2:

- Register vs SVC-410: recomputed ROs, lines, hours and every amount for 15 branches and 3 pay types, plus 25 voided ROs / 33 lines. All tie, as V01 claims.
- Register vs fact: rebuilt independently. 5,114 vs 5,190 rows, \$5,811,761.01 vs \$5,886,931.13, difference +76 rows / +\$75,170.12. Matches.
- Bridge causes: 100 duplicates \$105,745.00; 28 Joliet lines \$32,480.94; 7 rejects \$6,760.36; 11 voids \$11,370.76; 34 corrections net -\$2,704.34. All match and the unexplained balance is zero.
- Job log evidence: timestamps, run numbers, counts and messages quoted on the bridge checked against the log. The 16+4+25=45 ignored rows equal 11 voids plus 34 corrections. Correct.
- V03 to V13 failed counts and dollars affected recomputed from the extracts. All match, including the 3 rows that fail both V06 and V10.
- Exceptions: all 225 fact lines checked by code for key, branch, close date, rows and net sales in warehouse and register. No mismatches.
- The 35 missing lines: every 'should have' value (customer key in effect, branch key, dates, VIN, odometer, hours, amounts) matches the register and DIM\_CUSTOMER.
- The 29 wrong-customer lines: the right customer\_key for the close date recomputed and compared. All correct.
- DIM\_CUSTOMER: 877 accounts tested for one current version, gaps and overlaps. Only 42376, 42436 and 43044 fail, and the stated repairs are right.
- V11 spec checks (blanks, lengths, codes, negative parts on W only) rerun on all three tables. No failures, as stated.
- Fixes simulated: deleted the 100 listed keys and reloaded the 116 listed keys. Result is 5,114 rows, \$5,811,761.01, every line and revision matching the register.
- Tie-out by branch, as loaded and after fixes, plus the cause-by-branch table. All figures match; only Peoria ties today.
- Release status against the section 3 rule: HOLD now, RELEASE WITH EXCEPTIONS after fixes. Correct.
- Page images of Results, Tie-out, Variance bridge and the first and last Exceptions pages viewed. Readable, no overlaps that hide content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Release status is HOLD. Critical checks V02, V03, V04, V05 and V06 fail; V01 and V07 pass. Major checks V08, V09 and V10 fail and V11 passes. Source checks V12 and V13 fail. The register ties exactly to SVC-410: 4,284 ROs, 5,114 non-void lines, 18,363.4 labor hours, net sales \$5,811,761.01 (plus 25 voided ROs, 33 lines).
   - The work **agrees**
2. Total difference: the fact holds 5,190 rows and \$5,886,931.13 against the register's 5,114 rows and \$5,811,761.01, so it is over by 76 rows and \$75,170.12.
   - The work **agrees**
3. Bridge, fact minus register: duplicates +100 rows, +\$105,745.00; Joliet Dec 19 not loaded -28 rows, -\$32,480.94; Dec 22 rejects -7 rows, -\$6,760.36; voids still held +11 rows, +\$11,370.76; stale corrections 0 rows, -\$2,704.34. Sum +76 rows, +\$75,170.12; unexplained 0 rows, \$0.00. The branch -1 and customer-version errors have no effect on the total.
   - The work **agrees**
4. Load causes from the job log: run 2025121101 committed 100 rows, hit a deadlock, and the restart (2025121102) loaded the whole day again, so one copy of each of the 100 rows should go; the Joliet extract for Dec 19 was not found and the branch was skipped; 7 lines on three new accounts (48372, 48378, 48386) were rejected on Dec 22 because the customer extract was stale, and were never reprocessed; from Jan 2 the close-date window moved to 2026-01-01, so 45 December changes posted Jan 2-5 were ignored (16 + 4 + 25 in the log).
   - The work **agrees**
5. Those 45 ignored changes are 34 corrected lines at an old src\_rev\_no and 11 voided lines (8 ROs). Of the 34, 31 have changed amounts and 3 are rebills to another account with no change in dollars: EL120639, MW60417 and MW60607. The 3 rebills fail both V06 and V10.
   - The work **agrees**
6. Rochelle: 10 rows closed Dec 8-9, \$12,814.34, sit on branch\_key -1 because RCH was not added to DIM\_BRANCH until the Dec 10 run. They should be branch\_key 16. Rochelle as loaded shows 90 rows and \$95,582.05 against 102 rows and \$110,939.32 in the register.
   - The work **agrees**
7. Customer dimension: V10 has 29 rows, made up of the 3 rebills and 26 rows closed Dec 15-16 (\$28,300.42, 12 accounts) that point to the pre-realignment version, because the customer step was skipped on Dec 15 and 16 and caught up on Dec 17. V09 has 3 accounts with two current versions, 42376, 42436 and 43044, from the Dec 4 expire timeout; keys 2171, 2673 and 2576 should end 2025-12-03 with is\_current N. This dimension repair should come before any reload, since reloads redo the customer lookup.
   - The work **agrees**
8. Source errors for Kathryn Nelson, no warehouse change: 5 ROs with open date after close date (BL70465, JL119110, ML91177, MW60430, RK148344) and 4 with labor rates far under \$60 an hour, where hours look ten times too high (BL70636 56.0, DK77215 23.0, FR62315 50.0, PE83482 16.0). After the warehouse fixes every branch ties to the register at 0 rows and \$0.00, with nothing left under Unknown. The December source errors would still leave the status at RELEASE WITH EXCEPTIONS until they are corrected in DMS.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
