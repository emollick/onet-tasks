# Check a fuel-oil invoice batch against rules

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14642

> **O\*NET task:** Identify, analyze, and document problems with program function, output, online screen, or content.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 61 test invoices from a heating-oil billing program against its written rules, then document each distinct problem, its cause and its dollar effect. |
|:---|:---|
| Employer (invented) | Pequonnock Dealer Systems, Bridgeport, CT |
| To hand over | Excel workbook with a problems tab and an invoice-by-invoice check |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7.5, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Herrera, QA Manager <hherrera@pequonnockdealer.com>  
> **To:** Miguel Lawrence  
> **Cc:** Lars Anderson  
> **Date:** Friday, December 11, 2026, 8:12 AM  
> **Subject:** 8.4.0-rc2 invoice output check
>
> Miguel,
>
> The invoice batch for the Dealer 014 test company ran on rc2 last night. 61 invoices, job finished clean. Now I need to know whether what came out is right.
>
> Check all of it against Martha's invoice rules: the amounts in the export and the printed invoices. Every invoice, not a sample.
>
> Send back one Excel workbook with two tabs:
>
> 1. **Problems.** One row per distinct problem, not per invoice. Give the rule it breaks, what the output shows and what it should show with a worked example, every invoice number affected, the dollar effect, and the cause as far as the files let you pin it down. Say what you saw that points there. Put them in the order you'd want them fixed.
> 2. **Invoice check.** All 61, one row each: billed total, correct total, difference, whether the print is right, and which problems apply.
>
> If one invoice has two things wrong, split the dollars between them so the problem totals add up to the overall difference.
>
> Lars and his developers will work from the Problems tab Monday morning, so it has to make sense without you in the room. Julia will do the tracker entries from it. Don't open any yourself.
>
> Attached:
> - BulkLedger_8.4_Invoice_Rules_v1.3.docx
> - dealer014_test_data.xlsx (settings, prices, accounts, contracts, tickets, as they stood before the batch)
> - invoice_export_8.4.0-rc2.csv
> - invoice_print_8.4.0-rc2.pdf
> - invbatch_20261210-01.log
> - release_notes_8.4.0-rc2.txt
>
> I need it by end of day.
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BulkLedger\_8.4\_Invoice\_Rules\_v1.3.docx](inputs/BulkLedger_8.4_Invoice_Rules_v1.3.docx) · Word document, 40 KB
- [dealer014\_test\_data.xlsx](inputs/dealer014_test_data.xlsx) · Excel workbook, 16 KB
- [invbatch\_20261210-01.log](inputs/invbatch_20261210-01.log) · log, 16 KB
- [invoice\_export\_8.4.0-rc2.csv](inputs/invoice_export_8.4.0-rc2.csv) · CSV table, 8 KB
- [invoice\_print\_8.4.0-rc2.pdf](inputs/invoice_print_8.4.0-rc2.pdf) · PDF, 95 KB
- [release\_notes\_8.4.0-rc2.txt](inputs/release_notes_8.4.0-rc2.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Invoice\_Check\_8.4.0-rc2\_Dealer014.xlsx](output/Invoice_Check_8.4.0-rc2_Dealer014.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> No, the rc2 output isn't right. 20 of the 61 invoices have the wrong total, and 53 of the 61 printed pages have something wrong on them. The workbook has the two tabs you asked for.
>
> The batch billed \$37,289.53 and should have billed \$37,172.25, so it is \$117.28 too high. That net figure hides more: 10 invoices are overbilled by \$196.25 and 10 are underbilled by \$78.97.
>
> There are eight problems, in the order I'd fix them:
>
> | No. | Problem | Invoices | Net effect |
> |---|---|---|---|
> | 1 | Late-posted tickets are priced from the posting date, not the delivery date | 11 | +\$28.03 |
> | 2 | Contract gallons aren't reduced between two tickets in the same batch | 2 | -\$26.43 |
> | 3 | Small delivery charge is added at exactly 100 gallons | 4 | +\$140.00 |
> | 4 | Sales tax leaves out the delivery and service charges | 4 | -\$24.32 |
> | 5 | Credit memos print as invoices asking for payment | 3 | none |
> | 6 | Due dates in January 2027 print as January 2026 | 42 | none |
> | 7 | Price-cap customers get the fixed-price message | 8 | none |
> | 8 | Service addresses are cut off at 30 characters | 7 | none |
>
> **For Lars on Monday**
> - **Stored contract balances (problem 2):** The job wrote balances back at the end, and the files don't show what values it wrote. If they are wrong, the next batch will be too. The correct figures are in the row.
> - **Fix 3 and 4 together:** Invoice 704138 has the right tax only because the two faults cancel out. Fixing 4 alone would make its tax wrong.
>
> **How I judged it**
> - **Causes:** They come from the output, the log and the release notes; I haven't seen the code. Recalculating the batch with only the first four faults reproduces all 61 export rows exactly, so nothing in the amounts is left unexplained.
> - **"Print right?":** I marked a page No if the form is wrong or if it carries a wrong amount from the export. Five pages are No for the amount alone.
> - **Split dollars:** Only 704132 has two amount errors. I put the price error and the tax on it under problem 1, and the tax missing from its charges under problem 4.
> - **Credit memos:** I kept these as one problem, but three things on the form need correcting: heading, parentheses and stub. Julia should close it only when all three are right.
>
> I haven't opened any tracker entries.
>
> Miguel
>
> Files are in /work/output:
> - Invoice_Check_8.4.0-rc2_Dealer014.xlsx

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

- **Nothing**. I recalculated all 61 invoices and they match the workbook to the cent. The print faults are correctly listed, the dollar split adds up, and each problem is explained clearly enough for developers to start Monday.
- **Nothing** (counts). I recalculated all 61 invoices and compared the printed pages. Every total, affected invoice and dollar split matched. Each problem has its rule, example, evidence and likely cause, so developers can start from it Monday.
- **Nothing**. All 61 correct totals match an independent recalculation, the printed-page faults check out, the dollar splits add up to \$117.28, and each problem has a worked example, evidence and likely cause that developers can act on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook finds all eight problems, lists every affected invoice correctly, and its dollar effects add up to the \$117.28 net overbilling. Causes are backed by the log and the printed pages, and developers could work from it as is. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds eight distinct faults, ties each to log evidence and a likely change, and splits the dollars so everything reconciles to \$117.28. | Finds eight distinct faults, ties every dollar to one of them, and backs each likely cause with specific evidence from the log. | It finds all eight distinct faults, splits the dollars so they tie to the \$117.28 difference, and backs each cause with log evidence. |
| What holds it back | The Problems tab is thirteen columns of dense small text, so developers must scroll and read hard to follow each row. | The Problems tab is thirteen columns of dense text, so developers must scroll and read closely to pull out each point. | The Problems tab packs thirteen columns of dense small text, so developers must scroll and read closely to find the essentials. |
| Why this grade | All 61 invoices are checked, the totals reconcile, and causes are backed by evidence without overclaiming. It also warns how fixes interact and what to retest, which most testers would leave out. | All 61 invoices are checked, the problem totals add up to the overall \$117.28 difference, and causes are separated from guesses. It also warns how fixes interact and what to retest, which most testers would miss. | Every invoice was checked, the totals reconcile, and causes are kept separate from guesses. It also warns that fixing the tax fault alone would break another invoice, which most testers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 61 invoices and compared the printed pages; every total, problem assignment and dollar split matched. Causes are well evidenced and marked as inferred. The developers can work from it Monday as it stands.
- **Nothing** (counts). I recalculated all 61 invoices and compared the printed pages. Every correct total and print fault matches, the dollars add up, and each problem is explained clearly enough for the developers to start Monday.
- **Nothing**. I recalculated all 61 invoices and compared the printed pages. The totals, affected invoice lists, dollar split and printing faults all agree. Each problem has a clear example and an evidenced cause, so developers can start from it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook checks all 61 invoices correctly, finds all eight faults, and splits the \$117.28 net overbilling so it adds up. Causes are backed by evidence and developers can act on them. Recalculating every invoice and checking the printed pages turned up no mistakes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all eight faults across every invoice, and the problem dollars add up exactly to the \$117.28 overall difference. | It finds eight distinct faults, and four of them together reproduce every billed amount, so no dollar difference is left unexplained. | It finds all eight distinct faults, ties every dollar to the overall difference, and backs each likely cause with specific evidence from the log. |
| What holds it back | The Problems tab is thirteen wide columns of dense small text, so developers must scroll and read closely to follow each row. | The Problems tab is thirteen columns of dense small text, so developers must read across a lot to get each fault. | The Problems tab is thirteen columns wide with dense text in each cell, so developers must scroll and read closely. |
| Why this grade | Every invoice was recalculated and every printed page checked. Causes are backed by log evidence and labelled as likely, not proven. It also warns that two faults hide each other on one invoice, which many testers would miss. | All 61 invoices were checked, the problem totals add up to the overall difference, and causes are backed by log evidence. It also warns that fixing one fault alone would break another invoice, which most testers would miss. | Every invoice was checked, the totals reconcile to the cent, and causes are evidenced without overclaiming. It also warns that fixing one fault alone breaks another invoice, which most testers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 61 invoices from the test data under the v1.3 rules in my own code: correct total \$37,172.25, billed \$37,289.53, difference \$117.28. All 61 rows match the workbook.
- Simulated the four amount faults together: this reproduces every export row and field exactly, as the work claims.
- Checked the split by problem (+28.03, -26.43, +140.00, -24.32): each row and the total add up, including the split on 704132.
- Compared the text of all 61 printed pages with the export, accounts, contracts and section 8 wording. The only form faults are credit memos (3), due-date year (42), cap message (8) and address cut-off (7), the same as reported.
- Compared the invoice lists and counts on the Problems tab with the Invoice check tab and my own results: all eight match. 53 pages marked No is right.
- Checked the log evidence (px\_date on 47 invoices, 15 late tickets, stale open\_bal pairs, taxable figures): all as stated.
- Checked the corrected contract balances (282.6, 0, 0, 284.0), the prompt-pay corrections, the 704138 tax interaction (\$32.89 against \$30.66) and the worked examples: all correct.
- Checked the summary figures in the message (20 wrong totals, 10 over by \$196.25, 10 under by \$78.97, five pages No for amount alone): all correct.
- Checked the workbook for the two requested tabs and columns, working formulas and readable page images: no fault found.

Inspector 2:

- Recalculated all 61 invoices from the test data and rules v1.3. Every correct total matches the submission: \$37,172.25 against \$37,289.53 billed, a difference of +\$117.28.
- Rebuilt the batch with only the four amount faults described. It reproduces all 61 export rows exactly, including tax, prompt-pay amounts and message codes, so that claim is true.
- Compared the text of all 61 printed pages with the export, accounts, contracts and approved wording. The only form faults are credit memos, the due-date year, the M3 text and the 30-character address cut, as reported.
- Built the invoice list for each of the 8 problems independently. All lists and counts match (11, 2, 4, 4, 3, 42, 8, 7).
- Checked the 'Print right?' and 'Problems that apply' columns for all 61 rows. No mismatches; 53 No and 8 Yes is right.
- Checked the dollar split: +28.03, -26.43, +140.00 and -24.32 sum to +117.28. The 704132 split (+5.85 and -11.05) and the 704138 tax note (\$30.66 and \$32.89) hold.
- Checked the overbilled (\$196.25, 10 invoices) and underbilled (\$78.97, 10 invoices) figures and the \$283.89 of credit memos. All correct.
- Checked the log evidence: px\_date equals POST\_DATE on all 47 posted-price lookups, 15 tickets were posted late, open\_bal repeats on the four two-ticket accounts, and taxable equals fuel only. All true.
- Recalculated the closing contract balances (C-2207 282.6, C-2215 0.0, C-2219 0.0, C-2222 284.0). Correct.
- Checked the release-note references (BL-3307, 3312, 3319, 3324, 3330), the rule numbers and the worked examples against the sources. Correct.
- Checked the workbook structure: two tabs, 61 rows, live totals and tie-outs working, and text readable in the page images I viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: 61 invoices billed 37,289.53 against a correct 37,172.25, net overbilling 117.28 (196.25 over, 78.97 under). 20 invoices have wrong totals. There are eight distinct problems, four in calculation and four on the printed form; 48 invoices have a print fault; 8 invoices are clean (704104, 704107, 704108, 704110, 704112, 704123, 704151, 704158).
   - The work **agrees**
2. Posted price looked up by POST\_DATE, not delivery date (R-201): 11 invoices, 704102, 704116, 704117, 704119, 704124, 704127, 704130, 704132, 704133, 704145, 704148; net about +28.03. Log px\_date equals POST\_DATE. Late tickets 704139, 704142, 704143, 704154 are not affected in amount. Linked to BL-3307.
   - The work **agrees**
3. Small delivery charge billed at exactly 100.0 gallons on will-call tickets (R-301 says less than 100): 704106, 704120, 704138, 704142; 4 x 35.00 = +140.00. Tickets of 90.0 and 110.0 are right, so the comparison includes the threshold. Linked to BL-3319.
   - The work **agrees**
4. Sales tax leaves out SDF, AHD and PRM (R-403): 704111, 704122, 704132, 704140; about -24.32. Log taxable amount equals fuel only. Linked to BL-3324. Invoice 704132 also has the price problem: about +5.84/+5.85 price and -11.04/-11.05 tax, net -5.20; a one-cent shift depends on the order of the split.
   - The work **agrees**
5. Contract gallons not reduced between two tickets in one batch (R-205): 704144 (should split 73.6 at 3.599 and 53.3 at 3.879, -14.93) and 704150 (100.0 at 3.649 and 50.0 at 3.879, -11.50); total -26.43. Log shows the same open\_bal on both tickets. Accounts 10501 and 10517 show the same stale balance but no wrong amount yet. Linked to the BL-3312 batch cache.
   - The work **agrees**
6. Printed due date shows 01/09/2026 where the export has 2027-01-09 (P-705): all 42 invoices with N30 terms and a due date, beside the total and on the stub. December due dates and 2027 contract dates in messages print correctly, so the fault is in the form's due date field taking the wrong year.
   - The work **agrees**
7. Credit memos 704121, 704141, 704157 print as invoices with positive amounts and AMOUNT DUE (P-701, P-706, P-707); the export is correct at -77.38, -146.07 and -60.44. Together 283.89 of credit is presented as money owed.
   - The work **agrees**
8. All eight price-cap invoices print the fixed-price wording (M2) in place of M3 (P-708): 704105, 704113, 704119, 704127, 704136, 704143, 704147, 704155. The export carries code M3, so the fault is in the form's message text. Service addresses are cut at 30 characters (P-702) on 704111, 704114, 704116, 704126, 704148, 704149, 704160.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
