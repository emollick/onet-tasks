# Correct the March elevator maintenance pre-bill

[All jobs](../../../README.md) › [Office support](../../README.md) › [Billing and Posting Clerks](../README.md) › everyday assignment for O\*NET task 23238

> **O\*NET task:** Verify accuracy of billing data and revise any errors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check every line of an elevator company's monthly maintenance billing run against contracts and change notices, fix the errors, and log each correction. |
|:---|:---|
| Employer (invented) | Corlears Elevator Service Corp., New York, NY |
| To hand over | Excel workbook with corrected register, correction log and posted-invoice list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Webb <rwebb@corlearselevator.com>  
> **To:** Aisha Hughes <ahughes@corlearselevator.com>  
> **Date:** Tuesday, February 24, 2026, 10:52 AM  
> **Subject:** FW: March maintenance pre-bill, MNT-2603
>
> Aisha, between meetings so quick. March pre-bill is below and I need it checked and fixed before it posts. A temp keyed most of this month's change notices, so please go line by line, not just a spot check. Contract list plus Graciela's notices is what's right. If the register disagrees, the register is wrong.
>
> Send me back one Excel workbook:
>
> 1. The corrected register, same columns, all lines, ready to load
> 2. The correction log, tied from the old batch total to the new one
> 3. A list for Samir of anything where the same mistake already went out on a January or February invoice. Invoice no., what we billed, what it should have been, difference. Don't fix those through this run.
>
> BP-04 is in there for the rules. Jeremy's memo has this year's labor number.
>
> Need it by Thursday noon, invoices go out Friday. Going into another one now.
>
> Rachel
>
> ---------- Forwarded message ----------  
> **From:** Graciela Lucas <glucas@corlearselevator.com>  
> **To:** Rachel Webb <rwebb@corlearselevator.com>  
> **Date:** Tuesday, February 24, 2026, 9:17 AM  
> **Subject:** March maintenance pre-bill, MNT-2603
>
> Rachel,
>
> Register from last night's run is attached with my contract list. The list is as of 2/2. I haven't posted anything to it since, so use it together with change notices 021 to 038, which are all in the one PDF. That's everything through yesterday. January and February posted billing is the CSV.
>
> Graciela
>
> **Attachments:**  
> MNT-2603_prebill_register.xlsx  
> Contract_list_2026-02-02.xlsx  
> Change_notices_CCN-26-021_to_038.pdf  
> MNT_posted_JAN-FEB_2026.csv  
> BP-04_Maintenance_Billing_Procedure.docx  
> 2026_labor_adjustment_memo.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_labor\_adjustment\_memo.pdf](inputs/2026_labor_adjustment_memo.pdf) · PDF, 2 KB
- [BP-04\_Maintenance\_Billing\_Procedure.docx](inputs/BP-04_Maintenance_Billing_Procedure.docx) · Word document, 38 KB
- [Change\_notices\_CCN-26-021\_to\_038.pdf](inputs/Change_notices_CCN-26-021_to_038.pdf) · PDF, 13 KB
- [Contract\_list\_2026-02-02.xlsx](inputs/Contract_list_2026-02-02.xlsx) · Excel workbook, 48 KB
- [MNT-2603\_prebill\_register.xlsx](inputs/MNT-2603_prebill_register.xlsx) · Excel workbook, 30 KB
- [MNT\_posted\_JAN-FEB\_2026.csv](inputs/MNT_posted_JAN-FEB_2026.csv) · CSV table, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MNT-2603\_prebill\_corrected.xlsx](output/MNT-2603_prebill_corrected.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rachel, the March register is corrected and ready to load. I checked all 168 lines against the contract list and change notices 021 to 038. I also rebuilt the batch separately from those two sources, and it matches the corrected register on every line.
>
> | | Lines | Amount | Tax | Total |
> |---|---|---|---|---|
> | As run | 168 | 166,180.98 | 12,494.53 | 178,675.51 |
> | Net corrections | (1) | (2,238.84) | (309.47) | (2,548.31) |
> | **Corrected** | **167** | **163,942.14** | **12,185.06** | **176,127.20** |
>
> I changed 22 lines, removed 3 and added 2:
>
> - **Removed:**
>   - M-1294 was billed twice, under the old and new agent.
>   - M-1315 is quarterly and not due until April.
>   - M-1482 ended 2/28.
> - **Added:**
>   - M-1980 is a new contract that was never keyed.
>   - M-1112 needed a February charge for Car 3, which went back in service 2/17.
> - **Largest fix on a single line:** the M-1191 suspension credit was keyed as a charge, an \$813.10 swing.
>
> **It isn't only the temp's keying.** 13 of the 27 corrections trace to change notices. The other 14 are missed, early or over-cap increases, tax codes, a missing PO, a missing prepay discount, a transposed price and the off-cycle M-1315 line.
>
> **For Samir:** seven posted invoices have the same mistakes, a net \$233.23 under-billed. None of it goes through this run.
> - **M-1492:** January and February were billed at the old price.
> - **M-1560:** February was billed at the old price.
> - **M-1964:** January and February were billed with no tax.
> - **M-1973:** January and February were billed at the NYC rate instead of Westchester.
>
> Two things to act on:
> 1. **Check the billing system setup for those four contracts.** They were wrong in posted billing and again in March, so the setup itself looks wrong. If it isn't fixed, April will likely repeat them.
> 2. **M-1964 (Mott Haven Youth Alliance) will see sales tax for the first time, \$35.46.** Their exemption certificate was requested 1/6 but isn't in as of the 2/2 log, and no later notice shows it. The one on file belongs to the prior owner. You may want someone to call them before Friday.
>
> I also updated the batch control tab from the original file so it agrees with the new totals.
>
> The workbook is `output/MNT-2603_prebill_corrected.xlsx`.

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

- **Nothing**. I rebuilt every charge from the contract list, change notices and rules, and the corrected register matched. The log ties the old total to the new one, and the list of seven past invoices is complete and correct.
- **Nothing** (counts). I rebuilt the March billing from the contract list, change notices and rules. Every line matched, the log ties the old total to the new, and the seven past invoices listed for Samir are the right ones.
- **Nothing**. Every billing line agrees with the contract list and change notices. The log ties the old total to the new one to the cent, and the seven wrong past invoices are all listed with correct differences.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected register matches the contract list, change notices and billing rules on every line, and the log ties the old total of 178,675.51 to 176,127.20. The list of seven posted invoices is complete and correct. No mistakes found; it is ready to load.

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
| What it does best | Finds and correctly fixes every register error, with a log that ties the old batch total to the new one to the cent. | Every wrong register line was found and fixed correctly, and the log ties the old batch total to the new one to the cent. | It catches every keying error in the 168 lines, and the log ties the old batch total to the new one to the cent. |
| What holds it back | It has no short cover note giving Rachel the headline changes, and some register columns are cramped when printed. | The log packs several field changes into one cell, and the wide sheets print very small. | There is no short summary of the largest changes for a busy manager, and the log is wide and dense to read. |
| Why this grade | I rechecked every line against the contracts, notices and rules and found no errors left. All 27 corrections are explained and tied out, and all seven wrong past invoices are listed. Most clerks would miss one or two. | Rechecking all 167 lines against the contracts and notices turned up no errors. The totals reconcile, and the list of seven past invoices is exactly right. Most clerks would miss or miskey at least one item. | I rechecked every line against the contracts and change notices and found no missed or wrong correction. The seven past invoices listed are exactly the right ones. Most clerks would miss at least one or two items. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the batch from the contract list and change notices, and every line, total and tax figure agrees. The log ties out, and the seven already-sent invoices are the right ones. It can be loaded as it is.
- **Nothing** (counts). I rechecked every line against the contract list and change notices, and all corrections hold. The log ties the old total to the new one, and the seven past invoices for Samir are right and complete.
- **Nothing**. I rebuilt the March bills from the contract list and change notices, and every line agreed. The log ties the old total to the new one, and the seven wrongly posted January and February invoices are correctly listed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected March billing is right on every line, the log ties the old total to the new one to the cent, and the list of seven wrong January and February invoices is complete. Nothing in it needs fixing before it posts.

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
| What it does best | Every register line matches the contract list and change notices, and the log ties the old batch total to the new one to the cent. | Every billing error was found and correctly fixed, and the log ties the old batch total to the new one to the cent. | It finds every billing error, including the subtle ones, and ties the old batch total to the new one to the cent. |
| What holds it back | The log packs several field changes into single cells and prints very small, so checking it on paper takes some effort. | The correction log is wide and dense, with several changes stacked in one cell, so it is slow to read on paper. | The register prints very small, and corrected lines are not marked on it, so changes must be traced through the log. |
| Why this grade | I rebuilt the batch and found all 27 corrections right, none missed, and all seven wrong past invoices listed. Most clerks would miss one or two. It also warns about the system setup and a customer's surprise tax. | I rechecked the register against the contract list and notices and found no missed or wrong line. The seven past invoices are right, and the message flags the surprise tax charge. Most clerks would miss something. | All 27 corrections hold up, totals tie exactly, and the seven past invoices are right. Most experienced clerks would miss one or two. It also warns about faulty system setup and a customer newly charged tax. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the March batch in code from the contract list, CCN-26-021 to 038, BP-04 and the 2026 labor memo. Got 167 lines, 163,942.14 amount, 12,185.06 tax and 176,127.20 total, the same as the submission.
- Compared every register line field by field: customer, bill-to, c/o, premises, service, units, frequency, dates, increase %, rate, months/days, discount, tax code and rate, amounts, PO, terms and delivery. No differences.
- Compared the corrected register with the original. Only the 22 logged lines changed, 3 were removed and 2 added. Line numbers were kept, and new lines 169 and 170 sit with their contracts.
- Checked the part-month lines (M-1134 15/31, M-1191 20/28, M-1454 17/28, M-1112 12/28, M-1974 13/28, M-1977 6/28). Days, signs and tax are all right.
- Checked the March anniversary increases, including the 3% caps, the M-1198 waiver and the early M-1359 increase. All right.
- Checked the correction log's as-run, corrected and change figures against both registers. All 27 rows agree, and the tie-out from 178,675.51 to 176,127.20 has zero difference.
- Tested all 321 posted January and February invoices for rate, tax code, tax arithmetic, discount, cycle, customer and missing or duplicate billing. Only the seven listed invoices are wrong.
- Checked the AR list's invoice numbers, dates, billed figures and correct figures against the CSV. All match, and the net is 233.23.
- Checked the batch control by tax code. It agrees with the register, and there are no formula errors, missing cached values or hidden rows.
- Checked the message's counts (22/3/2, 13 of 27 from change notices, 14 others), its totals and its points on M-1964. They are supported by the files.

Inspector 2:

- Rebuilt the March batch in code from the contract list, unit schedule, BP-04, the labor memo and CCN-26-021 to 038. All 167 lines match the corrected register on every column. The one line my script had not modelled, the M-1134 part month to 3/15, checks by hand at 954.54 x 15/31 = 461.87.
- Compared the original register with the corrected one cell by cell. Only the 22 logged lines changed, 3 were removed and 2 added, and every difference is on the correction log. Kept lines hold their numbers, and the new lines are 169 and 170, placed with or in contract order.
- Part months: M-1191 20/28 credit, M-1454 17/28 credit, M-1112 12/28 charge, M-1974 13/28 and M-1977 6/28 are all right in amount, tax and sign.
- March increases (4.35% labor, 3% cap, fixed percentages), the waived M-1198 increase and the early M-1359 increase are all handled correctly.
- Tax codes checked against location and the exemption certificate log, including M-1441, M-1950, M-1964 and M-1973: all correct.
- PO numbers, bill-to names, c/o, customer numbers, terms and delivery checked against the contract list as amended: all agree.
- Log tie-out: 178,675.51 as run less 2,548.31 net corrections = 176,127.20. This agrees with the register sum, the batch control tab and the message.
- Tested every January and February posted invoice for price, frequency, cycle, discount, tax code, tax math, bill-to, duplicates and gaps. Exactly the same seven invoices are wrong, net 233.23 under-billed, as listed for AR.
- Message claims checked: 22 changed, 3 removed, 2 added; 13 corrections from change notices and 14 others; the \$813.10 swing on M-1191; \$35.46 tax on M-1964. All supported by the files.
- Checked stored formula values in the workbook and viewed page images of the register, log, AR list and batch control tabs. No errors, and nothing cut off or overlapping that would prevent use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch totals: as run 168 lines, amount 166,180.98, tax 12,494.53, total 178,675.51. Corrected 167 lines, amount 163,942.14, tax 12,185.06, total 176,127.20. Net change -2,238.84 amount, -309.47 tax, -2,548.31 total. Rebuilt independently from contract list, notices and BP-04.
   - The work **agrees**
2. Three lines come out: line 43 M-1294 (old managing agent account C3575, duplicate of line 44; CCN-022), line 48 M-1315 (quarterly on JAN-APR-JUL-OCT cycle, already billed January), line 78 M-1482 (terminated 2/28; CCN-025).
   - The work **agrees**
3. Two lines are added (nos. 169, 170): M-1112 ADJ Car 3 returned 2/17, 12/28 x 607.04 = 260.16 + tax 23.09 = 283.25 (CCN-035); M-1980 new Great Neck contract, 563.20 + 8.625% tax 48.58 = 611.78 (CCN-030).
   - The work **agrees**
4. Increase errors: 3% cap ignored on M-1264 (rate 1,341.88), M-1570 (1,570.65), M-1646 (284.90 x 3 = 854.70); M-1424 March 4.35% increase missed (1,878.11); M-1359 increased early, May anniversary (1,221.16); January increase not loaded on M-1492 (1,640.73); February increase not loaded on M-1560 (602.67).
   - The work **agrees**
5. Notice and rate errors: M-1134 ends 3/15, 15/31 = 461.87; M-1191 ADJ is a credit, -373.41 (-406.55 with tax); M-1386 is POG at 890.00; M-1536 is 3 units at 1,262.48; M-1697 is quarterly, 724.68, to 5/31; M-1974 stub is 13/28 = 585.06 (run used 30 days); M-1675 rate transposed, 1,418.37 not 1,481.37; M-1530 annual 3% prepay discount missed, 5,515.61.
   - The work **agrees**
6. Tax errors: M-1441 exempt, certificate on file (tax 0, was 109.36); M-1950 exempt from March (tax 0, was 32.62; CCN-028); M-1964 certificate only requested, so taxable (35.46); M-1973 is White Plains, WCH 8.375% (48.09, was 50.96).
   - The work **agrees**
7. No-dollar fixes: M-1377 PO becomes SCH-456553 (CCN-024); M-1608 PO KB26-1970 was blank; M-1748 bill-to becomes 572 Lexington Equities LLC (CCN-037).
   - The work **agrees**
8. Posted-invoice list, seven invoices, net 233.23 underbilled including tax: M-1492 nos. 88218 and 88412, +74.47 each; M-1560 no. 88421 (February only), +19.11; M-1964 nos. 88297 and 88497, +35.46 each; M-1973 nos. 88298 and 88498, -2.87 each.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
